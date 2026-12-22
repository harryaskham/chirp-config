#!/usr/bin/env python3
"""Glass / Return: did the missing upper strike survive the shutter and encode?"""

import argparse
import json
import subprocess
from pathlib import Path

import numpy as np
from clerestory import CENTRES, along
from counterpoint import order
from PIL import Image
from print import digest


def project(frame, xyz):
    """Project a stationary strike target through the nominal take, including barrel distortion.

    The sample box absorbs the small recoil in the original shot. Crucially,
    do not use the current activation of either register to position the box.
    """
    bar = (frame - 800 + 9600) / 100
    if not 100 <= bar < 103:
        raise ValueError("profile only")
    eye, axis, (focal, *_) = along(np.array([bar, 0.0, 0.0, 0.0]))
    x, y, z = axis @ (np.asarray(xyz) - eye)
    if z >= 0:
        raise ValueError("behind camera")
    flat = np.array([x, y]) * focal / (-2 * z)
    pos = flat
    for _ in range(5):
        pos = flat / (0.966 + 0.086 * np.dot(pos, pos))
    return 0.5 + pos * np.array([9 / 16, -1.0])


def contacts(im, k):
    """Strongest light at the two contact faces, not average brightness of the whole station."""
    w, h = im.size
    # Same spot on the road in all three turns, even if the upper jaw stays up.
    # The two boxes must be separated and must fit within the exposed frame.
    readings = []
    for x, y in [(1.089, 1.55), (2.052, 0.42)]:
        cx, cy = project(k, [x, y, CENTRES[3]])
        left, top = round(cx * w), round(cy * h)
        r = round(0.037 * h)
        box = im.crop((left - r, top - r, left + r, top + r))
        # Require white-hot metal: green windows behind an empty contact
        # are bright too, but not in all three channels at once.
        floor = np.min(np.asarray(box.convert("RGB")), axis=2)
        readings.append(round(float(np.percentile(floor, 94)), 2))
    return readings


def gold(movie, events):
    """Integrate excess red over blue in the outer lobes, away from the gold spindle."""
    cmd = [
        "ffmpeg",
        "-v",
        "error",
        "-xerror",
        "-threads",
        "2",
        "-filter_threads",
        "1",
        "-i",
        str(movie),
        "-an",
        "-frames:v",
        "800",
        "-vf",
        "scale=384:216:flags=area",
        "-pix_fmt",
        "rgb24",
        "-f",
        "rawvideo",
        "-",
    ]
    warmth = []
    with subprocess.Popen(cmd, stdout=subprocess.PIPE) as proc:
        for _ in range(800):
            frame = (
                np.frombuffer(proc.stdout.read(384 * 216 * 3), "u1")
                .reshape(216, 384, 3)
                .astype("i2")
            )
            v = np.maximum(0, frame[:, :, 0] - frame[:, :, 2] - 12)
            warmth.append(v[:, 6:116].mean(1).sum() + v[:, 268:378].mean(1).sum())
        if proc.wait():
            raise ValueError("wing decode failed")
    wanted = [round(s.at) - 8000 for s in order(events, 9)]
    check_gold(np.asarray(warmth), wanted)
    print("Gold attacks at", wanted)


def check_gold(warmth, wanted):
    # Look for the rising edge, not the peak (the shutter takes another frame to settle).
    for k in wanted:
        delta = np.diff(warmth[k - 3 : k + 6])
        if delta.argmax() != 2 or delta[2] < 70:
            raise ValueError(f"gold attack absent or displaced at {k}")
    if np.diff(warmth[510:519]).max() > 35:
        raise ValueError("unexpected fourth string in second answer")


def compare(movie, folder):
    rec = json.loads(movie.with_suffix(".studies.json").read_bytes())
    if (
        rec["movie"] != digest(movie)
        or rec["chapter_pictures"] != [0, 800]
        or rec["config"] != "d419064e13e5a9908adfbbb059934bdbaf9ab097"
    ):
        raise ValueError("expected the Glass / Return proof")
    w = rec["width"]
    h = w * 9 // 16
    turns = [1250, 1350, 1450]
    indices = [j + i for j in turns for i in range(4)]
    select = "+".join(f"eq(n\\,{i})" for i in indices)
    cmd = [
        "ffmpeg",
        "-v",
        "error",
        "-xerror",
        "-threads",
        "2",
        "-filter_threads",
        "1",
        "-i",
        str(movie),
        "-an",
        "-vf",
        "select=" + select,
        "-fps_mode",
        "passthrough",
        "-pix_fmt",
        "rgb24",
        "-f",
        "rawvideo",
        "-",
    ]
    images = subprocess.check_output(cmd)
    stride = w * h * 3
    if len(images) != stride * len(indices):
        raise ValueError("missing contact frames")
    values = []
    for i, j in enumerate(indices):
        im = Image.frombytes("RGB", (w, h), images[stride * i : stride * (i + 1)])
        values.append(contacts(im, j))
    peaks = np.array(values).reshape(3, 4, 2).max(axis=1)
    print(dict(zip(turns, peaks.tolist(), strict=True)))
    check_contacts(peaks)
    events = json.loads((folder / "bus9" / "bus.json").read_bytes())["events"]
    gold(movie, events)
    return peaks


def check_contacts(peaks):
    if min(peaks[0, 0], peaks[2, 0]) - peaks[1, 0] < 35:
        raise ValueError("upper gap lost")
    if peaks[:, 1].min() < 140:
        raise ValueError("a lower anvil disappeared")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("movie", type=Path)
    p.add_argument("folder", type=Path, help="source signal snapshot")
    args = p.parse_args()
    compare(args.movie, args.folder)
