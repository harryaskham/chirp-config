"""Track both knives in a decoded Diadem. No colour or depth buffers from GL."""

import json
import subprocess
import sys
from math import cos, sin
from pathlib import Path

import numpy as np


def blows(events):
    # 29: two interruptions on Axle. 30: three from Mandrel. The end of
    # slot ten is on opposite sides of picture 2962 in the two voices.
    def voice(name, a, b):
        return [round(s / 800) for s, *_ in events[name] if a <= round(s / 800) < b]

    hits = (
        voice("axle", 2800, 2875)[1:4:2]
        + voice("mandrel", 2900, 3000)
        + voice("axle", 3000, 3100)
    )
    return dict(zip(hits, [1, 3, 0, 2, 4, 0, 1, 2, 3, 4], strict=True))


def sights(row, j):
    from diadem import shot

    eye, basis, focal = shot(row)
    drum = float(row[2, 0])
    stroke = float(row[4 + j, 1])
    lift = float(row[4 + j, 2])
    turn = float(row[9, 3])
    for sign in [1, -1]:
        theta = (j - 2) * np.pi / 5 + np.pi / 2 - 0.086 + 0.092 * turn
        tilt = 0.16 * sign * (0.4 + stroke) + 0.52 * lift
        # Probe the flat of the blade between the ferrule and the point.
        x = 2.41 - 0.78 * stroke - 0.21 * drum - 0.413 * cos(tilt)
        y = -0.413 * sin(tilt)
        p = (
            sign * (x * cos(theta) - y * sin(theta)),
            sign * (y * cos(theta) + x * sin(theta)),
            0.49 + 0.113 * sign * row[3, 3] + 0.08 * stroke,
        )
        u, v, z = basis @ (p - eye)
        plane = np.array([u, v]) * focal / -z
        plane /= 1 + 0.031 * np.dot(plane, plane)
        yield round(320 + 360 * plane[0]), round(180 - 360 * plane[1])


def lobes(im):
    # Find the cyan wire in polar coordinates at 1/2 scale. Fit angular modes
    # simultaneously to ignore the centre shift, tilt and eccentricity.
    rad = np.arange(54, 117, 0.5)[:, None]
    a = np.arange(240) * (np.pi / 120)
    x = np.rint(320 + rad * np.cos(a)).astype(int)
    y = np.rint(174 - rad * np.sin(a)).astype(int)
    r, g, b = im[y, x].astype(float).transpose(2, 0, 1)
    picks = (b - r > 64) & (b > 151) & (g > 123)
    valid = picks.sum(0) >= 5
    if valid.sum() < 120:
        raise ValueError("not enough wire visible")
    d = (rad * picks).sum(0)[valid] / picks.sum(0)[valid]
    h = a[valid, None] * np.arange(1, 13)
    basis = np.column_stack((np.ones(len(h)), np.cos(h), np.sin(h)))
    c = np.linalg.lstsq(basis, d, rcond=None)[0]
    return round(float(np.hypot(c[6], c[18])), 2)


def screen(movie, folder):
    from album import Reel
    from diadem import conduct

    reel = Reel(folder)
    seq = conduct(reel)
    hits = blows(reel.bus(10)[1]["events"])
    # Compare the exact same patch of *screen* before and at the attack.
    # Moving the sample with the dart would lose the change of silhouette.
    probes = {i: tuple(sights(seq[i][1], j)) for i, j in hits.items()}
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
    result = []
    bands = []
    trail = []
    wire = []
    last = None
    with subprocess.Popen(cmd, stdout=subprocess.PIPE) as proc:
        for k in range(2400, 3400):
            im = np.frombuffer(proc.stdout.read(640 * 360 * 3), "u1").reshape(
                360, 640, 3
            )
            if k in probes:
                pair = []
                for x, y in probes[k]:
                    if not (7 < x < 633 and 7 < y < 353):
                        raise ValueError("blade outside picture")
                    patch = np.s_[y - 6 : y + 7, x - 6 : x + 7]
                    pair.append(round(float(im[patch].mean() - last[patch].mean()), 2))
                result.append(pair)
            if k in (2807, 2821, 2927, 2939, 3110):
                r, g, b = im.astype("i2").transpose(2, 0, 1)
                bands.append(
                    [
                        int(((r - b > 112) & (g > 90)).sum()),
                        int(((b - r > 105) & (g > 127)).sum()),
                    ]
                )
            if k in (2949, 2951, 2953, 2972, 2973, 2974):
                wire.append(lobes(im))
            if k in (3155, 3199):
                # The collar is brighter than the trailing cloth. Select
                # saturated red in the bore, not orange lights or highlights.
                r, g, b = im[126:290, 190:450].astype("i2").transpose(2, 0, 1)
                _, xs = np.where((r > 80) & (r > 2.5 * g) & (r > 1.65 * b))
                if len(xs) < 40:
                    raise ValueError("lost the red thread")
                trail.append(round(float(np.median(xs)) - 130, 1))
            last = im
        if proc.stdout.read(1) or proc.wait():
            raise ValueError("bad decode length")
    return {"rises": result, "bands": bands, "thread": trail, "sixth": wire}


def check(result):
    rises = np.array(result["rises"])
    if rises.shape != (10, 2) or not np.all(rises > 20):
        raise ValueError("missing opposed strike")
    amber, dark, ice, black, return_ = result["bands"]
    if min(amber[0], return_[0]) < dark[0] * 1.38 or ice[1] < black[1] * 1.46:
        raise ValueError("a wire did not quench")
    bend, release = np.median(np.reshape(result["sixth"], (2, 3)), axis=1)
    if not bend > release + 4:
        raise ValueError("the six lobes lost the pitch bend")
    before, after = result["thread"]
    if before < 24 or after > -8:
        raise ValueError("passenger did not invert")


if __name__ == "__main__":
    result = screen(Path(sys.argv[1]), Path(sys.argv[2]))
    print(json.dumps(result, indent=2))
    check(result)
