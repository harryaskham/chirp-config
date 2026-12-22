"""Read the stereo responses from the encoded Restart study itself."""

import subprocess
import sys
from pathlib import Path

import numpy as np


def portrait(movie):
    w, h = 384, 216
    data = subprocess.check_output(
        [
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
            "rgb24",
            "-f",
            "rawvideo",
            "-",
        ]
    )
    film = np.frombuffer(data, np.uint8).reshape(-1, h, w, 3)
    if len(film) != 583:
        raise ValueError("expected Restart, 583 pictures")
    # Coil colour alone is ambiguous on the right: its winding is copper too.
    # Take warm and cold channels of the two faceplates separately.
    red = film[:, 70:146, 74:161, 0].mean((1, 2))
    blue = film[:, 70:146, 223:310, 2].mean((1, 2))
    # Screen centre, away from either coil: high-energy highlights in the neck.
    core = film[:, 86:130, 184:200].min(axis=3).mean((1, 2))
    return np.array([red, blue, core]).T


if __name__ == "__main__":
    p = portrait(Path(sys.argv[1]))
    # L, R, simultaneous, absent fourth, three links, simultaneous, R.
    for k, signature in zip(
        (7590, 7602, 7620, 7651, 7687, 7699, 7717, 7748, 7752),
        ("L", "R", "link", "rest", "link", "link", "link", "link", "R"),
        strict=True,
    ):
        i = k - 7395
        left, right, neck = p[i] - p[i - 1]
        if not {
            "L": left > 30 and abs(right) < 10,
            "R": right > 18 and left < 10,
            "link": min(left, right) > 30 and neck > 14,
            "rest": max(abs(left), abs(right), abs(neck)) < 9,
        }[signature]:
            raise ValueError(f"expected {signature} at {k}")
        print(
            k,
            signature,
            np.rint(p[i - 1 : i + 2]).astype(int).tolist(),
            "rise",
            np.rint(p[i] - p[i - 1]),
        )
