"""Check the impression, two opposed fractures and withheld cut in the actual Rime print."""

import json
import subprocess
import sys
from pathlib import Path

import numpy as np

FIRST = 5093
COUNT = 1405


def screen(movie):
    cmd = [
        "ffmpeg",
        "-v",
        "error",
        "-xerror",
        "-threads",
        "1",
        "-filter_threads",
        "1",
        "-i",
        str(movie),
        "-an",
        "-vf",
        "scale=320:180:flags=area",
        "-pix_fmt",
        "rgb24",
        "-f",
        "rawvideo",
        "-",
    ]
    motion = []
    black = []
    probe = {}
    with subprocess.Popen(cmd, stdout=subprocess.PIPE) as proc:
        old = None
        for k in range(FIRST, FIRST + COUNT):
            data = proc.stdout.read(320 * 180 * 3)
            im = np.frombuffer(data, "u1").reshape(180, 320, 3).astype("i2")
            motion.append(float(np.abs(im - old).mean()) if old is not None else 0.0)
            if 5268 <= k < 6322:
                # The unmasked centre of the pane must not drop large black tiles.
                black.append(float(np.mean(np.max(im[32:141, 116:205], axis=-1) < 4)))
            if k in (5929, 6032, 6168, 6233, 6234, 6239, 6240, 6307, 6321):
                probe[k] = im
            old = im
        if proc.stdout.read(1) or proc.wait():
            raise ValueError("incorrect length or damaged film")

    # Sample the central three pads well inside their outlines.
    def pads(k):
        return probe[k][46:66, 133:198].mean(axis=(0, 1)).round(2).tolist()

    def change(k, box):
        a, b, c, d = box
        return float((probe[k] - probe[k - 1])[a:b, c:d].mean())

    # Blue at the fourth finger; amber at the heel. Compare the other
    # side at the same instant so a full-field flash can't pass.
    left = (47, 88, 117, 159)
    right = (92, 134, 159, 199)
    strikes = [[round(change(k, b), 2) for b in [left, right]] for k in (6234, 6240)]
    return {
        "pads": [pads(k) for k in (5929, 6168, 6307)],
        "strikes": strikes,
        "black": max(black),
        "hold": float(np.median(motion[6304 - FIRST : 6322 - FIRST])),
        "return_cut": motion[6322 - FIRST],
        "repeats": motion[1:].count(0),
    }


def check(report):
    if report["black"] > 0.05 or report["repeats"]:
        raise ValueError("dropout in the pane")
    before, touch, after = report["pads"]
    if min(before[2] - before[0], touch[0] - touch[2], after[2] - after[0]) < 12:
        raise ValueError("expected a cold print on either side of warm contact")
    (a, b), (c, d) = report["strikes"]
    if min(a, d) < 25 or min(a - b, d - c) < 6:
        raise ValueError("missing opposed fracture")
    if report["hold"] > 2 or report["return_cut"] < 25:
        raise ValueError("missed the pause or release")


if __name__ == "__main__":
    result = screen(Path(sys.argv[1]))
    print(json.dumps(result, indent=2))
    check(result)
