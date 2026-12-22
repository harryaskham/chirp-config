"""Read Dispatch back off the AVC. Check the call lamps, the cut and the rider in the water."""

import argparse
import json
import subprocess
from pathlib import Path

import numpy as np

RUNS = {
    7: ((8542, 8549, 8554), (8840, 8845, 8850)),
    10: (
        (3900, 3900, 3905),
        (3991, 3999, 4003),
        (4192, 4199, 4204),
        (4355, 4362, 4367),
        (4488, 4495, 4500),
    ),
}


def project(k, a):
    """Locate all five lamp lenses on the developed 640x360 plate."""
    from dispatch import PITCH, viewpoint

    eye, axes, lens = viewpoint(k, a)
    p = np.zeros((5, 3))
    p[:, 0] = (np.arange(5) - 2) * PITCH
    p[:, 1] = a[:5, 0] - 0.069 * a[:5, 2] + 0.016 * a[8, 1] + 0.762
    if not a[7, 1]:
        p[:, 1] += (0.066 * a[9, 1] - 0.183 * a[9, 2]) * np.sin(
            (np.arange(5) - 2) * 1.57
        )
    p[:, 2] = 0.23
    v = (p - eye) @ axes.T
    return np.rint([320, 180] + v[:, :2] * [360, -360] * lens / -v[:, 2:]).astype(int)


def read_lamps(frame, points):
    patches = np.array(
        [frame[y - 6 : y + 6, x - 6 : x + 6] for x, y in points], dtype=float
    )
    return patches.mean((1, 2))


def locate(frame, points):
    """Refine each projected centre with the actual disc of amber dye."""
    centres = []
    y, x = np.mgrid[-11:12, -11:12]
    for px, py in points:
        r, _, b = (
            frame[py - 11 : py + 12, px - 11 : px + 12].astype(float).transpose(2, 0, 1)
        )
        w = np.maximum(r - b - 101.0, 0)
        if w.sum() < 3600:
            raise ValueError("no amber lens")
        centres.append([px + (w * x).sum() / w.sum(), py + (w * y).sum() / w.sum()])
    return np.array(centres)


def passenger(frame):
    r, g, b = frame[108:343, 248:392].astype("i2").transpose(2, 0, 1)
    y, _ = np.where((r - g > 75) & (r - b > 62) & (r > 118) & (g < 78))
    return [len(y), round(float(y.mean() + 108), 1) if len(y) else None]


def expose(sequence, cls, runs):
    from types import SimpleNamespace

    from PIL import Image
    from print import open_context

    ctx, _ = open_context(SimpleNamespace(software=True, guard=None))
    try:
        cam = cls(ctx, 1280, 720, 1)
        refs = {}
        for start, keep, stop in runs:
            for k in range(start, stop):
                raw = cam.draw(k, sequence[k])
                if ctx.error != "GL_NO_ERROR":
                    raise ValueError(f"graphics error at {k}")
                if k < keep:
                    continue
                if k == keep:
                    for tex in (cam.hist[k % 2][0], cam.raw, cam.glass):
                        if not np.isfinite(np.frombuffer(tex.read(), "f2")).all():
                            raise ValueError(f"bad half float at {k}")
                thumb = Image.frombytes("RGB", (1280, 720), raw).resize(
                    (320, 180), Image.Resampling.BOX
                )
                refs[k] = np.asarray(thumb, dtype="i2")[::-1]
        return refs
    finally:
        ctx.release()


def measure(movie, folder, reprint=False):
    from album import Reel
    from dispatch import PROGRAM, RANGE, phrase

    reel = Reel(folder)
    drift = []
    lamps = {}
    scarlet = {}
    centres = []
    seqs = {}
    refs = {}
    marks = {}
    for n, _, _, build, cls in PROGRAM:
        seqs[n] = build(reel)
        first, last = phrase(n, reel.bus(n)[1]["events"])
        marks[n] = dict(zip(first + last, [0, 1, 2, 3, 4, 4, 2, 0], strict=True))
        if reprint:
            refs.update(expose(seqs[n], cls, RUNS[n]))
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
        for n, sequence in seqs.items():
            previous = None
            for k in range(*RANGE[n]):
                im = np.frombuffer(p.stdout.read(640 * 360 * 3), "u1").reshape(
                    360, 640, 3
                )
                if k in refs:
                    err = im.reshape(180, 2, 320, 2, 3).mean((1, 3)) - refs[k]
                    drift.append(round(float(np.abs(err).mean()), 3))
                if k in marks[n]:
                    j = marks[n][k]
                    q = read_lamps(im, project(k, sequence[k][1]))
                    # At the hard cut the previous view isn't comparable. Use
                    # the four unlit neighbours on that same exposure instead.
                    baseline = (
                        np.median(q[1:], axis=0)
                        if k == 4200
                        else read_lamps(previous, project(k - 1, sequence[k - 1][1]))[j]
                    )
                    lamps[k] = np.round(q[j] - baseline, 2).tolist()
                if k in (8849, 3900):
                    points = project(k, sequence[k][1])
                    centres.append(locate(im, points))
                    lamps_at_cut = read_lamps(im, points)
                    if np.any(lamps_at_cut[:, 0] - lamps_at_cut[:, 2] < 40):
                        raise ValueError("lost the amber row at the join")
                if k in (4308, 4331, 4337, 4343, 4349, 4355, 4368, 4414, 4498):
                    scarlet[k] = passenger(im)
                previous = im
        if p.stdout.read(1) or p.wait():
            raise ValueError("wrong number of frames")
    return {
        "lamps": lamps,
        "join": round(float(np.abs(centres[0] - centres[1]).max()), 3),
        "scarlet": scarlet,
        "drift": drift,
    }


def verify(q, reprint=False):
    if q["join"] > 2:
        raise ValueError("bank moved at cut")
    # 8625 re-strikes the same lamp after only 12 frames: its blue is
    # still above 220. Require a positive rise across the colour channels.
    if len(q["lamps"]) != 16 or any(
        g < 25 or np.linalg.norm(np.maximum([r, g, b], 0)) < 45
        for r, g, b in q["lamps"].values()
    ):
        raise ValueError("missed a call")
    s = q["scarlet"]
    if (
        s[4308][0] > 100
        or s[4368][0] < 250
        or s[4498][0] < 2600
        # The first scarlet folds appear after the dark, edge-on turn.
        # Follow the rise before the dolly changes the size of the image.
        or not 30 <= s[4349][0] < s[4355][0] < s[4368][0]
        or s[4349][1] < s[4355][1] + 6
        or s[4355][1] < s[4368][1] + 6
        or s[4349][1] < s[4368][1] + 23
    ):
        raise ValueError("reflection stayed underwater")
    if reprint and (
        len(q["drift"]) != sum(b - a for runs in RUNS.values() for _, a, b in runs)
        or not np.all(np.array(q["drift"]) < 6)
    ):
        raise ValueError("camera mismatch")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("movie", type=Path)
    p.add_argument("folder", type=Path)
    p.add_argument("--reprint", action="store_true")
    args = p.parse_args()
    result = measure(args.movie, args.folder, args.reprint)
    print(json.dumps(result), flush=True)
    verify(result, args.reprint)
