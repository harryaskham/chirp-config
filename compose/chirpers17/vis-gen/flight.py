"""Photometry on the two emulsions of the Actinic study."""

import argparse
import json
import subprocess
from pathlib import Path

import numpy as np

# Strike, change of angle, second angle, then the complete high answer and exit.
RUNS = (
    (9600, 9600, 9605),
    (9959, 9967, 9974),
    (10144, 10152, 10159),
    (10301, 10309, 10343),
)


def contact_strip(seq):
    """Re-expose with the software camera; keep actual shutter history over the escape."""
    from types import SimpleNamespace

    from actinic import Carbon
    from PIL import Image
    from print import open_context

    ctx, _ = open_context(SimpleNamespace(software=True, guard=None))
    try:
        c = Carbon(ctx, 1280, 720, 1)
        refs = {}
        for start, keep, end in RUNS:
            for k in range(start, end):
                frame = c.draw(k, seq[k])
                if ctx.error != "GL_NO_ERROR":
                    raise ValueError(f"GL error at {k}")
                if k < keep:
                    continue
                if k in (9600, 9969, 10154, 10309, 10321, 10337):
                    for tex in [c.hist[k % 2], c.dose, *(q for q, _ in c.baths)]:
                        if not np.isfinite(np.frombuffer(tex.read(), "f2")).all():
                            raise ValueError(f"non-finite plate at {k}")
                thumb = Image.frombytes("RGB", (1280, 720), frame).resize(
                    (320, 180), Image.Resampling.BOX
                )
                refs[k] = np.asarray(thumb, dtype="i2")[::-1]
        return refs
    finally:
        ctx.release()


def halves(frame):
    """A red point with a white core counts too. Skip body, borders and combs."""
    r, _g, b = frame[61:301].astype("i2").transpose(2, 0, 1)
    bright = np.maximum(0, r - 118) + np.maximum(0, r - b - 42)
    return np.array([bright[:, x : x + 202].mean() for x in (60, 378)])


def stock(frame):
    """Fraction of warm paper across the print, excluding cold silver and red sparks."""
    r, g, b = frame[28:332, 32:608].astype("i2").transpose(2, 0, 1)
    warm = (r > g) & (g > 93) & (g - b > 16) & (r - g < 44)
    return round(float(warm.mean()), 4)


def flight(frame):
    r, g, b = frame[26:332, 25:615].astype("i2").transpose(2, 0, 1)
    # Only count the hot, displaced print outside the body of the pinned one.
    ember = (r > 108) & (r - g > 76) & (r - b > 70)
    xray = (g > 96) & (b - r > 14)
    return [
        int(ember[:, :167].sum() + ember[:, -167:].sum()),
        int(ember.sum()),
        int(xray.sum()),
    ]


def measure(movie, folder, reprint=False):
    from actinic import pin
    from album import Reel

    reel = Reel(folder)
    seq = pin(reel)
    references = contact_strip(seq) if reprint else {}

    def onsets(name, lo, hi):
        return [
            round(s / 800)
            for s, *_ in reel.bus(2)[1]["events"][name]
            if lo <= round(s / 800) < hi
        ]

    cable = onsets("coupler", 9785, 9969)
    six = onsets("arc", 9969, 10338)
    high = onsets("hookline", 10310, 10338)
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
        "scale=640:360:flags=area",
        "-pix_fmt",
        "rgb24",
        "-f",
        "rawvideo",
        "-",
    ]
    energy = {}
    sep = {}
    drift = {}
    paper = []
    with subprocess.Popen(cmd, stdout=subprocess.PIPE) as p:
        for k in range(9415, 10523):
            im = np.frombuffer(p.stdout.read(640 * 360 * 3), "u1").reshape(360, 640, 3)
            if k in references:
                residual = im.reshape(180, 2, 320, 2, 3).mean((1, 3)) - references[k]
                drift[k] = round(float(np.abs(residual).mean()), 3)
            if 9784 <= k < 10230:
                energy[k] = halves(im)
            if 10309 <= k < 10338:
                sep[k] = flight(im)
            if k in (10085, 10123, 10159):
                paper.append(stock(im))
        if p.stdout.read(1) or p.wait():
            raise ValueError("expected 1108 pictures")

    def change(k, side):
        d = energy[k] - energy[k - 1]
        return [round(float(d[side]), 2), round(float(d[1 - side]), 2)]

    return {
        "coupler": [change(k, i % 2) for i, k in enumerate(cable)],
        "arc": [change(k, i // 3) for i, k in enumerate(six)],
        "paper": paper,
        "trill": high,
        "departure": {k: sep[k] for k in (10309, 10315, 10321, 10327, 10332, 10337)},
        "drift": list(drift.values()),
    }


def check(q, reprint=False):
    if reprint and (
        len(q["drift"]) != sum(b - a for _, a, b in RUNS)
        or not np.all(np.asarray(q["drift"]) < 6)
    ):
        raise ValueError("motion mismatch")
    if len(q["coupler"]) != 8 or any(a <= max(b, 1.0) for a, b in q["coupler"]):
        raise ValueError("winding order")
    if len(q["arc"]) != 6 or any(a < 4 or a < b + 2 for a, b in q["arc"]):
        raise ValueError("lost a fuse")
    a, b, c = q["paper"]
    if b < max(a, c) + 0.20 or max(a, c) > 0.05:
        raise ValueError("lost the paper print")
    d = q["departure"]
    if q["trill"] != [10310, 10321, 10327]:
        raise ValueError("trill")
    if (
        d[10321][0] < max(d[10309][0], d[10337][0]) * 3 + 500
        or d[10321][1] < 2 * d[10337][1]
        or d[10337][2] < 500
    ):
        raise ValueError("lost the rising double or the pinned moth")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("movie", type=Path)
    p.add_argument("folder", type=Path)
    p.add_argument("--reprint", action="store_true")
    args = p.parse_args()
    q = measure(args.movie, args.folder, args.reprint)
    print(json.dumps(q))
    check(q, args.reprint)
