"""Read the four hallmarks, the strike and the gold tears from an Effigy print."""

import argparse
import json
import subprocess
from pathlib import Path

import numpy as np


def project(row, x, y, z):
    from effigy import camera

    eye, basis, lens = camera(row)
    a, b, d = basis @ (np.array([x, y, z]) - eye)
    q = np.array([a, b]) * lens / -d
    q /= 0.975 + 0.023 * (q @ q)
    return round(320 + q[0] * 360), round(180 - q[1] * 360)


WINDOWS = ((7188, 7205), (7518, 7534), (7668, 7686), (7908, 7925))


def repunch(seq):
    """Make short independent prints with ten exposures of shutter run-in."""
    from types import SimpleNamespace

    from effigy import Wax
    from PIL import Image
    from print import open_context

    ctx, _ = open_context(SimpleNamespace(software=True, guard=None))
    try:
        camera = Wax(ctx, 1280, 720, 1)
        reference = {}
        for start, stop in WINDOWS:
            for k in range(start, stop):
                data = camera.draw(k, seq[k])
                if ctx.error != "GL_NO_ERROR":
                    raise ValueError(f"GL failure at {k}")
                if k < start + 10:
                    continue
                if 7200 <= k < 7920:
                    for tx in (camera.hdr, camera.past[k % 2]):
                        if not np.isfinite(np.frombuffer(tx.read(), "f2")).all():
                            raise ValueError(f"non-finite light at {k}")
                picture = Image.frombytes("RGB", (1280, 720), data)
                reference[k] = np.asarray(
                    picture.resize((320, 180), Image.Resampling.BOX), dtype="i2"
                )[::-1]
        return reference
    finally:
        ctx.release()


def thread(mask):
    """Follow a narrow gold run up from a lid. Never jump to the gilt rim."""
    last = -1
    x = mask.shape[1] // 2
    for i, line in enumerate(mask[::-1]):
        if (last < 0 and i > 16) or (last >= 0 and i - last > 6):
            break
        hits = np.flatnonzero(line)
        nearby = hits[np.abs(hits - x) < (21 if last < 0 else 5)]
        if 0 < len(nearby) <= 9:
            last = i
            x = int(np.median(nearby))
    return round((last + 1) / len(mask), 3)


def assay(movie, folder, *, reprint=False):
    from album import Reel
    from effigy import CHORD, press

    reel = Reel(folder)
    seq = press(reel)
    reference = repunch(seq) if reprint else {}
    drift = []
    events = reel.bus(4)[1]["events"]
    # The opening sweep clips two corners, and after the reverse the
    # dolly takes us inside them. Keep three full rotations in the wide.
    strikes = {
        round(s / 800): CHORD.index(n)
        for s, _, n, _ in events["bronze"]
        if 7320 <= round(s / 800) < 7680
    }
    (hammer,) = [
        round(s / 800)
        for s, *_ in events["clapperhead"]
        if 7200 <= round(s / 800) < 7680
    ]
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
    light = []
    core = []
    eyes = []
    height = []
    last = None
    with subprocess.Popen(cmd, stdout=subprocess.PIPE) as proc:
        for k in range(6960, 8160):
            im = np.frombuffer(proc.stdout.read(640 * 360 * 3), "u1").reshape(
                360, 640, 3
            )
            if k in reference:
                reduced = im.reshape(180, 2, 320, 2, 3).mean((1, 3))
                drift.append(round(float(np.abs(reduced - reference[k]).mean()), 3))
            row = seq[k][1]
            if k in strikes:
                j = strikes[k]
                x, y = project(
                    row,
                    (-0.937 if j < 2 else 0.937),
                    (0.469 if j % 2 == 0 else -0.469),
                    0.13,
                )
                if not (10 <= x <= 630 and 10 <= y <= 350):
                    raise ValueError("hallmark out of frame")
                patch = np.s_[y - 9 : y + 9, x - 9 : x + 9]
                light.append(round(float(im[patch].mean() - last[patch].mean()), 2))
            if k in (hammer - 1, hammer, hammer + 28):
                r, g, b = im[64:290, 224:416].astype("i2").transpose(2, 0, 1)
                core.append(int(((r > 214) & (g > 122) & (r - b > 60)).sum()))
            if k in (7680, 7716, 7817):
                pupils = []
                tears = []
                for sign in [-1, 1]:
                    x, y = project(row, sign * 0.229, 0.132, -0.22)
                    box = im[y - 14 : y + 14, x - 21 : x + 21]
                    pupils.append(int((box.mean(2) < 50).sum()))
                    r, g, b = (
                        im[y - 150 if y > 150 else 0 : y - 14, x - 31 : x + 31]
                        .astype("i2")
                        .transpose(2, 0, 1)
                    )
                    tears.append(thread((r > 177) & (r - b > 51) & (g > 101)))
                eyes.append(pupils)
                height.append(tears)
            last = im
        if proc.stdout.read(1) or proc.wait():
            raise ValueError("picture count or decode error")
    result = {"seals": light, "cracks": core, "sockets": eyes, "tears": height}
    if reprint:
        result["drift"] = drift
    return result


def check(result):
    if "drift" in result:
        d = result["drift"]
        if len(d) != sum(b - a - 10 for a, b in WINDOWS) or not np.all(
            np.asarray(d) < 6
        ):
            raise ValueError("reprint drift")
    if len(result["seals"]) != 12 or min(result["seals"]) < 21:
        raise ValueError("lost a Bronze stroke")
    a, b, c = result["cracks"]
    if b < 2 * max(a, c) + 200:
        raise ValueError("missed the hammer")
    shut, wake, stare = result["sockets"]
    if min(wake + stare) < max(shut) + 80:
        raise ValueError("the casting cannot see")
    _, begin, end = result["tears"]
    if min(end) < max(begin) + 0.14:
        raise ValueError("no rising tears")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("movie", type=Path)
    p.add_argument("folder", type=Path)
    p.add_argument(
        "--reprint",
        action="store_true",
        help="rebuild 28 frames at 720p with software EGL and compare to the decode",
    )
    args = p.parse_args()
    result = assay(args.movie, args.folder, reprint=args.reprint)
    print(json.dumps(result, indent=2))
    check(result)
