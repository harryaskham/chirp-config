"""Measure motion vs PCM by bar for review; deliberate inversions are not errors."""

import argparse
import subprocess
import wave
from itertools import pairwise
from pathlib import Path

import numpy as np
from album import Reel
from join import NAMES
from master import cuts, entries


def review(r, i, master, report):
    full = master is not None
    t = r.tracks[i - 1]
    folder, meta = r.bus(i)
    movie = master if full else r.root / (NAMES[i] + ".mp4")
    with wave.open(str(folder / "mix.wav")) as w:
        samples = (
            np.frombuffer(w.readframes(t["frames"]), dtype="<i2")
            .reshape(-1, 2)
            .astype("f4")
            / 32768
        )
    frames = cuts(r)[i - 1] if full else meta["frames"]
    offset = entries(cuts(r))[i - 1] if full else 0
    raw = subprocess.check_output(
        [
            "ffmpeg",
            "-v",
            "error",
            "-xerror",
            "-threads",
            "3",
            "-filter_threads",
            "2",
            "-ss",
            f"{offset * 1000000 // 60}us",
            "-i",
            str(movie),
            "-an",
            "-frames:v",
            str(frames),
            "-vf",
            "scale=96:54:flags=area",
            "-pix_fmt",
            "gray",
            "-f",
            "rawvideo",
            "-",
        ]
    )
    pixels = np.frombuffer(raw, "u1").reshape(frames, 54, 96)
    x = by_bar(pixels, samples, t["bars"])
    med = np.median(x[:, 3])
    n = max(1, len(x) // 6)
    order = np.argsort(x[:, 2])
    quiet, loud = order[:n], order[-n:]
    print(
        t["title"],
        "motion median quiet/all/loud",
        np.round([np.median(x[quiet, 3]), med, np.median(x[loud, 3])], 2),
        "biggest quiet-bar movement:",
        np.round(x[quiet][x[quiet, 3].argmax()], 2),
        "lowest loud-bar movement:",
        np.round(x[loud][x[loud, 3].argmin()], 2),
        flush=True,
    )
    with report.open("x") as f:
        np.savetxt(
            f,
            x,
            fmt="%.5f",
            delimiter=",",
            header="bar,seconds,dBFS,motion,peak",
            comments="",
        )


def by_bar(pixels, samples, bars):
    """Constant tempo, 48 kHz stereo float PCM, 60 Hz 8-bit luma; skip cuts at bar lines."""
    if (
        bars < 1
        or len(samples) < 800 * 10 * bars
        or abs(len(pixels) * 800 - len(samples)) > 800
    ):
        raise ValueError("expected a contiguous 60 Hz film with constant-tempo bars")
    frames = len(pixels)
    motion = np.zeros(frames)
    for j in range(1, frames, 300):
        part = pixels[j - 1 : j + 300].astype("i2")
        motion[j : j + 300] = np.abs(np.diff(part, axis=0)).mean(axis=(1, 2))
    bounds = np.rint(np.linspace(0, len(samples), bars + 1)).astype(int)
    cells = []
    for b, (lo, hi) in enumerate(pairwise(bounds)):
        start, end = round(lo / 800), round(hi / 800)
        body = motion[start + 4 : end - 3]
        level = 10 * np.log10(max(1e-12, np.mean(samples[lo:hi] ** 2)))
        cells.append([b + 1, lo / 48000, level, float(body.mean()), float(body.max())])
    return np.array(cells)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder", type=Path)
    p.add_argument("output", type=Path)
    p.add_argument(
        "--tracks",
        type=int,
        nargs="+",
        choices=range(1, 11),
        default=list(range(1, 11)),
    )
    p.add_argument("--master", type=Path)
    args = p.parse_args()
    reel = Reel(args.folder)
    args.output.mkdir(exist_ok=True)
    for song in args.tracks:
        review(reel, song, args.master, args.output / f"pacing-{song}.csv")
