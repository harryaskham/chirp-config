#!/usr/bin/env python3
"""Read the closing iron, reflected traveller and jaw directly from the 03v27 film."""

import argparse
import json
import subprocess
from pathlib import Path
from types import SimpleNamespace

import numpy as np

# Reprint through the real cuts and the first two speeds of the same roll.
# (shutter pre-roll, first kept, end)
RUNS = (
    (5753, 5758, 5763),
    (5914, 5919, 5924),
    (6155, 6159, 6163),
    (6393, 6399, 6403),
    (6552, 6559, 6564),
    (6658, 6664, 6669),
    (6712, 6718, 6723),
)


def blade(i, im):
    """Read only the hot ends; the face crosses the centre during the push."""
    row = i // 2
    if i % 2 == 0:
        row = 37 - row
    y = round((row + 0.5) * 360 / 38 - 0.5)
    band = im[y - 2 : y + 3, np.r_[18:81, 559:622]].astype("f4")
    return float(np.mean(band[:, :, 0] - 0.3 * band[:, :, 2]))


def pupil(im):
    """Red light either side of the coat, and empty sky *above* the head."""
    r = im[:, :, 0].astype(float)
    return [
        round(float(region.mean()), 2)
        for region in (
            r[148:162, 303:333],
            r[181:197, 286:301],
            r[181:197, 310:317],
            r[171:185, 332:340],
        )
    ]


def compare(opened, pinned, delivery):
    # Use only pixels that discriminate this jaw from the same face with
    # the pivot jammed. Borders, grain, the second camera and light all match.
    area = np.abs(opened - pinned).mean(2) > 36
    if not np.any(area):
        raise ValueError("no articulated pixels")

    def error(expected):
        return round(float(np.abs(expected - delivery)[area].mean()), 2)

    return [int(area.sum()), error(opened), error(pinned)]


def reprint(seq, events):
    from hackles import IN, OUT, Mask
    from PIL import Image
    from print import open_context

    voices = [
        round(s / 800) for s, _, _, _ in events["pack"] if IN <= round(s / 800) < OUT
    ]
    peaks = [max(range(b, b + 46), key=lambda k: seq[k][1][8, 0]) for b in voices[:4]]
    ctx, _ = open_context(SimpleNamespace(software=True, guard=None))
    refs = {}
    locked = {}
    try:
        cam = Mask(ctx, 1280, 720, 1)

        def draw(k, pin=False):
            base, row = seq[k]
            if pin:
                row = row.copy()
                row[8, 0] = 0.127
            data = cam.draw(k, (base, row))
            if ctx.error != "GL_NO_ERROR":
                raise ValueError(f"graphics fault at {k}")
            im = Image.frombytes("RGB", (1280, 720), data).resize(
                (320, 180), Image.Resampling.BOX
            )
            return np.asarray(im, dtype="i2")[::-1]

        for start, keep, end in RUNS:
            for k in range(start, end):
                pic = draw(k)
                if k >= keep:
                    refs[k] = pic
                if k == keep + 1 and IN <= k < OUT:
                    for tex in [cam.raw, cam.hist[k % 2][0]]:
                        if not np.isfinite(np.frombuffer(tex.read(), "f2")).all():
                            raise ValueError(f"bad print at {k}")
        for k in peaks:
            # Two independent sequences. A jam cannot inherit the correct jaw.
            for pin in [False, True]:
                cam.last = -2
                for f in range(k - 4, k + 1):
                    pic = draw(f, pin)
                (locked if pin else refs)[k] = pic
    finally:
        ctx.release()
    return refs, locked


def scan(movie, folder, rebuild=False):
    from album import Reel
    from hackles import beats, growl
    from studies import check_signals

    reel = Reel(folder)
    check_signals(reel, "drawing-526175fa2-inputs.json", {3})
    seq = growl(reel)
    events = reel.bus(3)[1]["events"]
    roll = beats(events)
    marks = {k: i for i, k in enumerate(roll)}
    refs, pinned = reprint(seq, events) if rebuild else ({}, {})
    drift = {}
    jaw = {}
    iron = []
    eye = {}
    prev = None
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
    with subprocess.Popen(cmd, stdout=subprocess.PIPE) as p:
        for k in range(5680, 6880):
            frame = np.frombuffer(p.stdout.read(640 * 360 * 3), "u1").reshape(
                360, 640, 3
            )
            if k in marks:
                j = marks[k]
                value = blade(j, frame)
                iron.append(
                    [
                        k,
                        round(value - blade(j, prev), 2),
                        round(value - blade(j ^ 1, frame), 2),
                    ]
                )
            if k in (6666, 6674, 6695, 6718):
                eye[k] = pupil(frame)
            if k in refs:
                got = frame.reshape(180, 2, 320, 2, 3).mean((1, 3))
                drift[k] = round(float(np.abs(got - refs[k]).mean()), 3)
                if k in pinned:
                    jaw[k] = compare(refs[k], pinned[k], got)
            prev = frame
        if p.stdout.read(1) or p.wait():
            raise ValueError("wrong delivery length")
    return {"iron": iron, "eye": eye, "drift": drift, "jaw": jaw}


def verify(q, rebuild=False):
    iron = q["iron"]
    if [k for k, _, _ in iron] != list(range(6400, 6560, 10)) + list(
        range(6560, 6670, 5)
    ) or any(rise < 43 or opposite < 39 for _, rise, opposite in iron):
        raise ValueError("late or inverted blade")
    eye = q["eye"]
    if max(eye[6666]) > 92:
        raise ValueError("premature reflection")
    for k in [6695, 6718]:
        sky, l, body, r = eye[k]
        if min(l, sky, r) < 135 or min(l, sky, r) - body < 75:
            raise ValueError("lost traveller")
    if rebuild:
        if len(q["drift"]) != 4 + sum(end - keep for _, keep, end in RUNS) or not all(
            0 <= x < 6 for x in q["drift"].values()
        ):
            raise ValueError("shutter mismatch")
        if len(q["jaw"]) != 4 or any(
            n < 78 or not 0 <= live < 0.42 * jammed
            for n, live, jammed in q["jaw"].values()
        ):
            raise ValueError("locked jaw")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("film", type=Path)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--reprint", action="store_true")
    args = parser.parse_args()
    data = scan(args.film, args.folder, args.reprint)
    print(json.dumps(data), flush=True)
    verify(data, args.reprint)
