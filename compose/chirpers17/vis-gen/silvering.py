"""Read Moulting back from the 60 Hz release, independent of the latch uniforms."""

import subprocess
import sys
from pathlib import Path

import numpy as np
from album import Reel
from moulting import BURST, ENTRY, OUT, RETURN, STEP

FIRST = round(92 * 14400 / 136)


def readout(movie, reel):
    _, bus = reel.bus(6)
    if bus["plan"] != "f1d8919572b96597":
        raise ValueError("expected 06v38")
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
        "scale=320:180:flags=area",
        "-pix_fmt",
        "gray",
        "-f",
        "rawvideo",
        "-",
    ]
    plate = np.frombuffer(subprocess.check_output(cmd), dtype=np.uint8).reshape(
        OUT - FIRST, 180, 320
    )

    def strikes(name, start, end):
        return [
            round(a / 800)
            for a, *_ in bus["events"][name]
            if start <= round(a / 800) < end
        ]

    def rise(k, crop):
        i = k - FIRST
        box = plate[i - 1 : i + 1][(slice(None), *crop)].astype(float)
        return float((box[1] - box[0]).mean())

    floor = np.s_[12:168, 76:244]
    crown = np.s_[24:58, 141:179]

    # Light floods both walls. Use new *edges* just outside the resting
    # radius to determine which flank actually opened on each Sidekick.
    def edges(k, crop):
        patch = plate[k - FIRST][crop].astype(float)
        return float(np.abs(np.diff(patch, axis=1)).mean())

    left = np.s_[30:105, 86:104]
    right = np.s_[30:105, 216:234]
    answer = np.s_[24:119, 96:224]
    metrics = {}
    for name in ("click", "toms"):
        metrics[name] = [rise(k, floor) for k in strikes(name, ENTRY, STEP)]
    metrics["beam"] = [rise(k, answer) for k in strikes("beam", STEP, BURST)]
    metrics["checks"] = [
        [edges(k, side) - edges(k - 1, side) for side in [left, right]]
        for k in strikes("sidekick", STEP, BURST)
    ]
    metrics["crown"] = [
        float(plate[k - FIRST][crown].mean()) for k in (STEP + 4, STEP + 130)
    ]
    # After the inversion, measure the cut glass on either side of the
    # reflected lead and the two unoccupied strips just outside the ball.
    metrics["return"] = [
        float(
            np.mean(
                [edges(k, np.s_[119:146, x : x + 12]) for k in range(OUT - 30, OUT)]
            )
        )
        for x in (107, 129, 179, 201)
    ]
    metrics["cuts"] = [
        float(np.abs(plate[k - FIRST].astype(float) - plate[k - FIRST - 1]).mean())
        for k in (ENTRY, STEP, BURST, RETURN)
    ]
    for name, count, minimum in [("click", 10, 2), ("toms", 5, 3), ("beam", 4, 10)]:
        if len(metrics[name]) != count or min(metrics[name]) < minimum:
            raise ValueError(f"missing {name} light on the print: {metrics[name]}")
    (ll, lr), (rl, rr) = metrics["checks"]
    if ll < lr + 3 or rr < rl + 3:
        raise ValueError("wrong side of the globe opened")
    lo, hi = metrics["crown"]
    a, b, c, d = metrics["return"]
    if hi - lo < 30 or min(b, c) < max(a, d) + 5 or min(metrics["cuts"]) < 10:
        raise ValueError("missing closure, inversion or cut")
    return metrics


if __name__ == "__main__":
    for key, values in readout(Path(sys.argv[1]), Reel(Path(sys.argv[2]))).items():
        print(key, np.round(values, 2))
