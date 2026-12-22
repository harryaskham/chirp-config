"""Ivories: locate both keyboards on the moving print; jam a fingertip, not a light."""

import argparse
import json
import subprocess
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import numpy as np
from album import Reel
from ivories import Concert, camera, play, press
from marquetry import joints, keyx, wrap
from pawlcheck import compare
from studies import check_signals

# End on the new side of each cut, including the two original song cameras.
STRIPS = (
    8798,
    8824,
    9062,
    9198,
    9329,
    9498,
    9661,
    9698,
    9937,
    9954,
    10062,
    10098,
    10242,
    10498,
    10561,
    10598,
)
MISSED = {9050, 9950}
JAM = (8825, 8931, 9063, 9138, 9725, 9788, 9938, 10063)


def centre(k, row, i):
    eye, axis, lens = camera(k, row)
    q = axis @ (wrap([keyx(i), 0.614, 0.193 - 0.256 * row[i, 0]]) - eye)
    if q[2] >= 0:
        raise ValueError("behind lens")
    return np.rint([320, 180] - np.array([360, -360]) * lens * q[:2] / q[2]).astype(int)


def sample(im, xy):
    x, y = xy
    if not 6 < x < 634 or not 24 < y < 336:
        raise ValueError("key out of view")
    return float(im[y - 3 : y + 4, x - 3 : x + 4].mean())


def prints(seq, marks):
    from PIL import Image
    from print import open_context

    ctx, _ = open_context(SimpleNamespace(software=True, guard=None))
    refs = {}
    locked = {}
    try:
        cam = Concert(ctx, 1280, 720, 1)

        def draw(k):
            data = cam.draw(k, seq[k])
            if ctx.error != "GL_NO_ERROR":
                raise ValueError(f"GL failure at {k}")
            im = Image.frombytes("RGB", (1280, 720), data).resize(
                (320, 180), Image.Resampling.BOX
            )
            return np.asarray(im, dtype="i2")[::-1]

        for first in STRIPS:
            for k in range(first - 5, first + 4):
                pic = draw(k)
                if k >= first:
                    refs[k] = pic
                if k == first + 2 and seq[k][1] is not None:
                    for tex in (cam.raw, cam.hist[k % 2][0]):
                        if not np.isfinite(np.frombuffer(tex.read(), "f2")).all():
                            raise ValueError(f"nonfinite plate {k}")
        for k in JAM:
            i = marks[k]

            def jam(row, i=i):
                pos = row.copy()
                pos[i, :2] = 0
                return joints(pos)

            # Leave every seat, blade, light and camera exactly as played. In
            # the negative only the three bones of the named finger can differ.
            for solver, dest in ((joints, refs), (jam, locked)):
                cam.last = -2
                with patch("ivories.joints", solver):
                    for f in range(k - 5, k + 1):
                        pic = draw(f)
                dest[k] = pic
    finally:
        ctx.release()
    return refs, locked


def measure(movie, folder, reprint=False):
    reel = Reel(folder)
    check_signals(reel, "ivories-ece9a92b5-inputs.json", {9})
    seq = play(reel)
    marks = dict(press(reel.bus(9)[1]["events"]))
    refs, locked = prints(seq, marks) if reprint else ({}, {})
    hits = []
    rests = []
    err = {}
    jam = {}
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
    with subprocess.Popen(cmd, stdout=subprocess.PIPE) as proc:
        for k in range(8600, 10700):
            im = np.frombuffer(proc.stdout.read(640 * 360 * 3), "u1").reshape(
                360, 640, 3
            )
            if k in marks or k in MISSED:

                def stops(f, image):
                    return np.array(
                        [sample(image, centre(f, seq[f][1], j)) for j in range(10)]
                    )

                val = stops(k, im)
                delta = val - stops(k - 1, prev)
                if k in marks:
                    i = marks[k]
                    hits.append(
                        [
                            k,
                            i,
                            round(float(delta[i]), 2),
                            round(float(val[i] - np.delete(val, i).max()), 2),
                        ]
                    )
                else:
                    rests.append(
                        [k, round(float(delta.max()), 2), round(float(val.max()), 2)]
                    )
            if k in refs:
                pic = im.reshape(180, 2, 320, 2, 3).mean((1, 3))
                err[k] = round(float(np.abs(pic - refs[k]).mean()), 3)
                if k in locked:
                    jam[k] = compare(refs[k], locked[k], pic)
            prev = im
        if proc.stdout.read(1) or proc.wait():
            raise ValueError("extra frame or failed decode")
    return {"strokes": hits, "gaps": rests, "mae": err, "jammed": jam}


def verify(q, reprint=False):
    if (
        len({row[0] for row in q["strokes"]}) != 23
        or len(q["strokes"]) != 23
        or any(rise < 60 or edge < 30 for k, i, rise, edge in q["strokes"])
    ):
        raise ValueError("missed or ambiguous stroke")
    if (
        len(q["gaps"]) != 2
        or {v[0] for v in q["gaps"]} != MISSED
        or any(delta > 45 or light > 120 for k, delta, light in q["gaps"])
    ):
        raise ValueError("played through the fourth")
    if reprint:
        if (
            set(q["mae"]) != {k for a in STRIPS for k in range(a, a + 4)}.union(JAM)
            or max(q["mae"].values()) > 6
        ):
            raise ValueError("nonrepeatable shot")
        if set(q["jammed"]) != set(JAM) or any(
            n < 8 or good > bad * 0.4 for n, good, bad in q["jammed"].values()
        ):
            raise ValueError("finger never arrived")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("movie", type=Path)
    p.add_argument("folder", type=Path)
    p.add_argument("--reprint", action="store_true")
    args = p.parse_args()
    report = measure(args.movie, args.folder, args.reprint)
    print(json.dumps(report), flush=True)
    verify(report, args.reprint)
