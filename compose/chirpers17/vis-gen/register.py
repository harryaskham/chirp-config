#!/usr/bin/env python3
"""Register the finished insertions against their released camera tests, ignoring handles and audio."""

import argparse
import json
import subprocess
from pathlib import Path

import numpy as np
from print import digest

# title, song, reference origin in the song's coordinate system, first and last
# exposures (exclusive stop). Negative offsets in a paired study count backwards
# to picture 0 of its *first* excerpt, not the beginning of its second chapter.
SCENES = [
    ("restart-c3eed8107", 1, 7395, 7572, 7784),
    ("actinic-1492a0979", 2, 9415, 9600, 10338),
    ("hackles-526175fa2", 3, 5680, 5760, 6720),
    ("effigy-1492a0979", 4, 6960, 7200, 7920),
    ("pleat-bbad94915", 5, 4708, 4985, 5538),
    ("moulting-1492a0979", 6, 9741, 9953, 10800),
    ("dispatch-2100aa2c6", 7, 8400, 8400, 8850),
    ("rime-1492a0979", 8, 5093, 5268, 6322),
    ("ivories-ece9a92b5", 9, 8600, 8800, 10600),
    ("piston-2f62fd834", 10, 1500, 1600, 2000),
    ("diadem-3d2858e22", 10, 2400, 2400, 3200),
    ("dispatch-2100aa2c6", 10, 3900 - 450, 3900, 4500),
    ("glass-d419064e1", 10, 9600 - 800, 9600, 10400),
]


def luma(path, start, n):
    raw = subprocess.check_output(
        [
            "ffmpeg",
            "-v",
            "error",
            "-xerror",
            "-ss",
            f"{start * 1000000 // 60}us",
            "-threads",
            "2",
            "-filter_threads",
            "1",
            "-i",
            path,
            "-map",
            "0:v:0",
            "-frames:v",
            str(n),
            "-vf",
            "scale=128:72:flags=area",
            "-pix_fmt",
            "gray",
            "-f",
            "rawvideo",
            "-",
        ]
    )
    return np.frombuffer(raw, dtype="u1").reshape(n, 72, 128)


def match(ref, film):
    """Use motion to distinguish temporal displacement from a new exposure or grade."""
    if len(ref) < 12 or ref.shape != film.shape:
        raise ValueError("not enough frames")
    x = np.diff(ref.astype("f4"), axis=0)
    y = np.diff(film.astype("f4"), axis=0)
    roi = y[3:-3].reshape(-1)
    scores = []
    for d in range(-2, 3):
        v = x[3 + d : len(x) - 3 + d].reshape(-1)
        scores.append(
            round(float(v @ roi / max(1.0, np.linalg.norm(v) * np.linalg.norm(roi))), 6)
        )
    return {
        "frames": len(film),
        "lag": int(np.argmax(scores)) - 2,
        "correlation": scores,
        "mae": round(float(np.mean(np.abs(ref.astype("i2") - film))), 4),
    }


def check(q):
    if q["lag"] or q["correlation"][2] < 0.55:
        raise ValueError(f"check motion {q}")


def review(movie, references):
    record = json.loads(movie.with_suffix(".master.json").read_bytes())
    if record["movie"] != digest(movie):
        raise ValueError("wrong master")
    out = []
    for name, n, origin, a, b in SCENES:
        path = references / (name + ".mp4")
        if (
            digest(path)
            != json.loads(path.with_suffix(".studies.json").read_bytes())["movie"]
        ):
            raise ValueError(f"wrong reference {path}")
        x = luma(path, a - origin, b - a)
        y = luma(movie, record["chapter_pictures"][n - 1] + a, b - a)
        q = {"study": name, "track": n, **match(x, y)}
        print(q, flush=True)
        out.append(q)
    for q in out:
        check(q)
    return out


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("movie", type=Path)
    p.add_argument("references", type=Path)
    a = p.parse_args()
    result = review(a.movie, a.references)
    with a.movie.with_suffix(".motion.json").open("x") as f:
        json.dump(result, f, indent=2)
        f.write("\n")
