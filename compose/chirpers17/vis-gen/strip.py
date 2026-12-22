#!/usr/bin/env python3
"""Compare both sides of nine film cuts against their source pictures, without AAC or seek preroll."""

import argparse
import json
import subprocess
from pathlib import Path

import numpy as np
from album import Reel
from check import inspect
from join import NAMES
from master import cuts
from PIL import Image
from print import digest

W, H = 256, 144


def pictures(path, start, count):
    # Seek slightly *before* the requested tick. An exact decimal approximation of
    # n/60 rounded up may otherwise cause a one-picture error on some timebases.
    seek = (start * 1000000) // 60
    pixels = subprocess.check_output(
        [
            "ffmpeg",
            "-v",
            "error",
            "-xerror",
            "-ss",
            f"{seek}us",
            "-threads",
            "2",
            "-i",
            str(path),
            "-map",
            "0:v:0",
            "-frames:v",
            str(count),
            "-vf",
            f"scale={W}:{H}:flags=area",
            "-pix_fmt",
            "rgb24",
            "-f",
            "rawvideo",
            "-",
        ]
    )
    return np.frombuffer(pixels, dtype=np.uint8).reshape(count, H, W, 3)


def compare(movie, paths, lengths, *, radius=12, limit=4.0):
    """Keep a quarter of a second or less either side of each entry, including the cut itself."""
    if len(paths) != len(lengths) or min(lengths) < radius or radius < 2:
        raise ValueError("insufficient pictures")
    sheet = Image.new("RGB", (4 * W + 12, (H + 4) * (len(paths) - 1) - 4), (8, 9, 12))
    edges = []
    edge = 0
    for i in range(1, len(paths)):
        n = lengths[i - 1]
        edge += n
        original = np.concatenate(
            [pictures(paths[i - 1], n - radius, radius), pictures(paths[i], 0, radius)]
        )
        printed = pictures(movie, edge - radius, 2 * radius)
        error = np.mean(np.abs(printed.astype("f4") - original), axis=(1, 2, 3))
        worst = int(error.argmax())
        mae = float(error[worst])
        if mae > limit:
            raise ValueError(
                f"cut {i} to {i + 1}: check picture {edge - radius + worst} (mean RGB error {mae:.2f})"
            )
        edges.append(
            {
                "track": i + 1,
                "at": edge,
                "peak_mean_error": round(mae, 4),
                "worst_offset": worst - radius,
            }
        )
        for col, k in enumerate([0, radius - 1, radius, 2 * radius - 1]):
            sheet.paste(Image.fromarray(printed[k]), (col * (W + 4), (i - 1) * (H + 4)))
    return sheet, edges


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder", type=Path)
    p.add_argument("movie", type=Path)
    a = p.parse_args()
    r = Reel(a.folder)
    inspect(r, a.movie, 60)
    data = json.loads(a.movie.with_suffix(".master.json").read_text())
    if data["config"] != r.cues["config_sha"] or data["movie"] != digest(a.movie):
        raise ValueError("wrong master")
    direct = "packets" in data
    paths = [
        a.movie.parent / f"song{i:02d}.mp4" if direct else r.root / (NAMES[i] + ".mp4")
        for i in range(1, len(r.tracks) + 1)
    ]
    for path, entry in zip(paths, data["sources"], strict=True):
        if digest(path) != entry["movie"]:
            raise ValueError(f"wrong source {path}")
    sheet, edges = compare(a.movie, paths, cuts(r), limit=0.0 if direct else 4.0)
    with a.movie.with_suffix(".cuts.jpg").open("xb") as f:
        sheet.save(f, format="JPEG", quality=94, subsampling=0)
    print(json.dumps(edges, indent=2))


if __name__ == "__main__":
    main()
