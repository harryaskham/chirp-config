"""Measure Piston at the moving seats on the print, not the raw vertex controls."""

import subprocess
import sys
from pathlib import Path

import numpy as np
from album import Reel
from discharge import START, STOP, X, cue, traverse


def readout(movie, reel):
    w, h = 384, 216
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
        f"scale={w}:{h}:flags=area",
        "-pix_fmt",
        "gray",
        "-f",
        "rawvideo",
        "-",
    ]
    plate = np.frombuffer(subprocess.check_output(cmd), dtype=np.uint8).reshape(
        600, h, w
    )
    score = cue(reel)
    last = np.zeros((2, 6))
    results = []
    for k in range(START, STOP):
        s, (_, hands, _) = score[k]
        light = hands[:, :, 0]
        for row, site in np.argwhere(light - last > 0.5):
            eye, axis, (lens, *_) = traverse(s)
            # Track the entire crooked leader, not a single hot pixel. Subtract
            # the same region from the preceding print even while the view moves.
            p = np.array([X[site], 2.26, -2.0])
            x, y, z = axis @ (p - eye)
            u, v = np.rint(
                [w * 0.5 - x * lens * h * 0.5 / z, h * 0.5 + y * lens * h * 0.5 / z]
            ).astype(int)
            window = plate[
                k - 1501 : k - 1497, v - 31 : v + 31, u - 17 : u + 17
            ].astype(float)
            diff = window[1:] - window[0]
            delta = np.maximum(0, diff).mean(axis=(1, 2))
            results.append((k, int(row), int(site), delta))
        last = light
    if len(results) != 20 or min(rise[0] for _, _, _, rise in results) < 15:
        raise ValueError("missing discharge in the delivered picture")
    return results


if __name__ == "__main__":
    for k, row, site, rise in readout(Path(sys.argv[1]), Reel(Path(sys.argv[2]))):
        print(k, row, site, np.round(rise, 1))
