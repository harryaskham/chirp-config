"""Follow the moving brass pin in a decoded print, independently of the renderer."""

import json
import subprocess
import sys
from pathlib import Path

import numpy as np

FIRST = 4708


def locate(rows):
    # Reduced 640 by 360 raster. Reconstruct only the position of the pin.
    t, fan, back, exit_ = rows[0]
    x = (
        (-1.16 + 0.46 * rows[12, 1]) * (1 - fan)
        + 0.072 * np.sin(t * 1.03)
        + 0.42 * exit_
    )
    y = (
        -0.464 * fan
        + 0.056 * (1 - fan)
        + 0.036 * rows[1, 2]
        + 0.061 * back
        - 1.31 * exit_
        - 0.047 * fan * (rows[1, 0] - rows[1, 1])
    )
    return round(320 + 180 * x), round(180 - 180 * y)


def screen(movie, folder):
    from album import Reel
    from pleat import fan

    reel = Reel(folder)
    seq = fan(reel)
    events = reel.bus(5)[1]["events"]
    attacks = [round(i / 800) for i, *_ in events["detent"]]
    keys = {ks for k in attacks for ks in (k - 1, k)}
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
    seat = {}
    white = {}
    cuts = {}
    step = 640 * 360 * 3
    with subprocess.Popen(cmd, stdout=subprocess.PIPE) as proc:
        for k in range(FIRST, 5815):
            data = proc.stdout.read(step)
            im = np.frombuffer(data, "u1").reshape(360, 640, 3)
            if k in keys:
                x, y = locate(seq[k][1])
                q = im[y - 11 : y + 11, x - 11 : x + 11]
                seat[k] = float(q.mean())
            if k in (5234, 5381):
                # One point per spread leaf on the black and pale sides.
                x, y = locate(seq[k][1])
                white[k] = []
                for j in range(-2, 3):
                    a = j * 0.561
                    s, t = x + round(120 * np.sin(a)), y - round(120 * np.cos(a))
                    white[k].append(
                        round(float(im[t - 19 : t + 19, s - 19 : s + 19].mean()), 2)
                    )
            if k in (5459, 5537):
                q = im[50:260, 8:150].astype("i2")
                r, g, b = q.transpose(2, 0, 1)
                cuts[k] = int(((r - g > 94) & (r - b > 87)).sum())
        if proc.stdout.read(1) or proc.wait():
            raise ValueError("bad film length or decode")
    return {
        "taps": [round(seat[i] - seat[i - 1], 2) for i in attacks],
        "turn": [round(y - x, 2) for x, y in zip(*white.values(), strict=True)],
        "rips": list(cuts.values()),
    }


def check(result):
    if len(result["taps"]) != 10 or min(result["taps"]) < 25:
        raise ValueError("lost a strike on the pivot")
    if len(result["turn"]) != 5 or min(result["turn"]) < 20:
        raise ValueError("a leaf failed to turn over")
    before, after = result["rips"]
    if before > 120 or after < 950:
        raise ValueError("missing final slashes or early tear")


if __name__ == "__main__":
    result = screen(Path(sys.argv[1]), Path(sys.argv[2]))
    print(json.dumps(result, indent=2))
    check(result)
