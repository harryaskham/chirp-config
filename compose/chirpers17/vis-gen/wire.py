#!/usr/bin/env python3
"""Inspect every low-motion interval in r04 against the isolated Gravity Knife print."""

import argparse
import json
import subprocess
from pathlib import Path

import numpy as np

# The 224x126 scan reports in seconds to 2 decimals; these are the exposure
# numbers recovered at 60 Hz. Half-open. Do not use these for a different cut.
FLAGS = (
    (54445, 29),
    (54474, 40),
    (54514, 39),
    (54553, 30),
    (54583, 28),
    (54638, 28),
    (54666, 29),
    (54722, 28),
    (54800, 35),
    (54861, 35),
)


def measure(raw_frames, pixels, spans):
    """Compare full YUV pictures, but measure large changes on Y alone."""
    start = spans[0][0]
    stop = sum(spans[-1])
    beginnings = dict(spans)
    previous = None
    first = None
    differences = {}
    for i in range(start, stop):
        raw = raw_frames.read(pixels * 3 // 2)
        if len(raw) != pixels * 3 // 2:
            raise ValueError(f"short decode at {i}")
        if raw == previous:
            raise ValueError(f"repeated exposure at {i}")
        previous = raw
        if i in beginnings:
            k = i
            first = np.frombuffer(raw, np.uint8, pixels).astype("i2")
        if i == k + beginnings[k] - 1:
            differences[k] = np.frombuffer(raw, np.uint8, pixels).astype("i2") - first
    return differences


def decode(path, chapter):
    first = FLAGS[0][0]
    frames = sum(FLAGS[-1]) - first
    cmd = [
        "ffmpeg",
        "-v",
        "error",
        "-xerror",
        "-threads",
        "2",
        "-filter_threads",
        "1",
        "-ss",
        f"{(first - chapter) * 1000000 // 60}us",
        "-i",
        str(path),
        "-an",
        "-frames:v",
        str(frames),
        "-pix_fmt",
        "yuv420p",
        "-f",
        "rawvideo",
        "-",
    ]
    with subprocess.Popen(cmd, stdout=subprocess.PIPE) as proc:
        try:
            diffs = measure(proc.stdout, 1280 * 720, FLAGS)
        except BaseException:
            proc.kill()
            raise
        if proc.wait():
            raise RuntimeError(f"decode failed: {path}")
    return diffs


def compare(before, after):
    region = np.abs(before) > 12
    if not region.any():
        raise ValueError("no significant source movement")
    # The sign describes darkening vs brightening, not optical flow direction.
    same = np.sign(before[region]) == np.sign(after[region])
    return float(same.mean()), int((np.abs(after) > 12).sum())


def main(album, knife):
    release = json.loads(Path(__file__).with_name("r04-master.json").read_bytes())
    camera = decode(knife, release["chapter_pictures"][4])
    master = decode(album, 0)
    for k, n in FLAGS:
        agreement, large = compare(camera[k], master[k])
        print(k, n, f"{agreement:.5f}", large)
        if agreement < 0.90 or large < 200:
            raise ValueError(f"inspect exposure {k} in the master")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("album", type=Path)
    p.add_argument("knife", type=Path)
    a = p.parse_args()
    main(a.album, a.knife)
