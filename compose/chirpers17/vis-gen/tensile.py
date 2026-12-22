"""Where does the broken cable go? Measure the finished Corner / Anvil edit."""

import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from album import Reel
from capstan import camera
from drawing import RANGE, drive


def project(row, point):
    eye, axes, lens = camera(row)
    x, y, z = axes @ (point - eye)
    return np.rint([192 - 108 * lens * x / z, 108 + 108 * lens * y / z]).astype(int)


def fork(before, after, x, y):
    """Locate a cold frayed end in the very next hot picture using normalised correlation."""
    # Red carries both the dull copper under rain and the bright furnace wire.
    a = before[y - 17 : y + 17, x - 13 : x + 13, 0].astype(float)
    b = after[y - 27 : y + 27, x - 23 : x + 23, 0].astype(float)
    patches = np.lib.stride_tricks.sliding_window_view(b, a.shape)
    a -= a.mean()
    patches = patches - patches.mean(axis=(-2, -1), keepdims=True)
    similarity = np.sum(patches * a, axis=(-2, -1)) / np.maximum(
        1.0e-6, np.linalg.norm(a) * np.linalg.norm(patches, axis=(-2, -1))
    )
    j, i = np.unravel_index(similarity.argmax(), similarity.shape)
    return int(i) - 10, int(j) - 10, float(similarity[j, i])


def readout(movie, reel):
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
        "scale=384:216:flags=area",
        "-pix_fmt",
        "rgb24",
        "-f",
        "rawvideo",
        "-",
    ]
    # Request only pairs of small windows, not hundreds of full RGB frames.
    windows = {}
    checks = {}
    metrics = {}
    for n, name, key, offset in [(3, "burr", 42, 160), (10, "clapper", 59, 480)]:
        start, _ = RANGE[n]
        song = json.loads((reel.root / f"chirpers17-t{n}.yaml").read_bytes())
        _, bus = reel.bus(n)
        ev = bus["events"]
        controls = drive(n, ev, {t["name"]: t for t in song["tracks"]})
        strikes = [
            round(s / 800) - start
            for s, _, pitch, _ in ev[name]
            if pitch == key and start <= round(s / 800) < start + 300
        ]

        checks[n] = (name, start, offset, strikes)
        for k in strikes:
            x, y = project(controls[k], np.array([0.0, 0.0, 0.36]))
            windows[offset + k] = (x, y)
    boxes = {}
    with subprocess.Popen(cmd, stdout=subprocess.PIPE) as proc:
        prior = None
        for i in range(980):
            buf = proc.stdout.read(384 * 216 * 3)
            now = np.frombuffer(buf, "u1").reshape(216, 384, 3)
            if i == 480:
                metrics["seam"] = [
                    fork(prior, now, x, y) for x, y in [(102, 149), (256, 101)]
                ]
            if i in windows:
                # Compare identical crops, tracking the moving point of contact.
                x, y = windows[i]
                boxes[i] = np.stack(
                    [image[y - 25 : y + 25, x - 20 : x + 20] for image in (prior, now)]
                ).astype(float)
            prior = now
        if proc.stdout.read(1) or proc.wait():
            raise ValueError("wrong print length or corrupt stream")
    for name, start, offset, strikes in checks.values():
        metrics[name] = [
            (k + start, float(np.diff(boxes[offset + k], axis=0).mean()))
            for k in strikes
        ]
        if len(strikes) != 3 or min(delta for _, delta in metrics[name]) < 20:
            raise ValueError(f"missing {name} response in the print")
    if any(dx * dx + dy * dy > 16 or corr < 0.6 for dx, dy, corr in metrics["seam"]):
        raise ValueError("lost one of the torn ends at the edit")
    return metrics


if __name__ == "__main__":
    print(json.dumps(readout(Path(sys.argv[1]), Reel(Path(sys.argv[2]))), indent=2))
