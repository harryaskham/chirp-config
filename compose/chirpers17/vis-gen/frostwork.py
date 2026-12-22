"""Sixfold ice habits on a cold pane. Local units: half the short field."""

from math import cos, pi, sin

import numpy as np

# Nucleation sites, in score order. Leave a lane to see the passenger.
SITES = [
    (-0.92, -0.31, 0.91),
    (1.32, 0.56, 0.95),
    (-0.64, 0.87, 0.66),
    (0.97, -0.74, 0.86),
    (-1.49, 0.37, 0.64),
    (0.43, 0.91, 0.53),
    (-0.39, -0.84, 0.61),
    (0.69, 0.12, 0.49),
    (-1.36, -0.75, 0.73),
    (-0.57, 0.27, 0.39),
    (1.44, -0.22, 0.64),
    (-0.07, 0.93, 0.49),
    (1.71, 0.87, 0.52),
    (-1.57, 0.97, 0.51),
    (0.19, -0.96, 0.69),
    (-0.8, -0.67, 0.49),
    (1.28, 0.08, 0.52),
    (-0.19, 0.42, 0.33),
    (0.24, 0.35, 0.38),
    (-0.38, -0.06, 0.37),
    (0.34, -0.33, 0.43),
    (-0.14, -0.46, 0.56),
    (0.1, 0.17, 0.36),
]


def fern(events):
    """Each segment carries its own two growth times, in pictures after the gong."""
    rng = np.random.default_rng(816438)
    rand = rng.uniform
    pieces = []

    def axis(x, y, a, length, thick, born, life, order):
        end = born + life
        pieces.append((x, y, a, length, thick, born, end, rand(0.53, 1)))
        if not order:
            return
        count = (0, 5, 9, 16)[order]
        for j in range(1, count + 1):
            u = (j + rand(-0.19, 0.19)) / (count + 1)
            s = length * u
            # Paired vanes advance along two of the other four a-axis directions.
            l = length * (1 - u**1.7) * rand(0.19, 0.53) * (0.7 + 0.3 * sin(pi * u))
            for side in (-1, 1):
                if rand() < 0.22:
                    continue
                v = l * rand(0.61, 1.11)
                if v < 0.009:
                    continue
                axis(
                    x + cos(a) * s,
                    y + sin(a) * s,
                    a + side * (pi / 3 + rand(-0.037, 0.037)),
                    v,
                    max(0.00067, thick * rand(0.32, 0.59)),
                    born + life * u,
                    life * (v / length) ** 0.72,
                    order - 1,
                )

    for (s, _, pitch, vel), (x, y, r) in zip(events, SITES, strict=True):
        tilt = rand(0, pi / 3) + 0.098 * (pitch - 60)
        for j in range(6):
            a = tilt + pi * j / 3
            span = r * rand(0.68, 1.2)
            axis(
                x,
                y,
                a,
                span,
                0.016 * r + 0.0029,
                (s / 800 - 5268),
                span * rand(171, 264) * 100 / vel,
                3 if span > 0.36 else 2,
            )
    return np.array(pieces, dtype="f4")


def faults(hits):
    """Brittle breaks laid from each palm contact. A line has no front before the stab."""
    rng = np.random.default_rng(882)
    pieces = []

    def split(x, y, a, r, t, w, depth):
        step = 0.038
        for i in range(round(r / step)):
            turn = a + rng.uniform(-0.24, 0.24)
            pieces.append(
                (x, y, turn, step * 1.13, w, t, t + 0.19, rng.uniform(0.64, 1))
            )
            x += cos(turn) * step
            y += sin(turn) * step
            t += 0.19
            if depth and i > 1 and rng.random() < 0.105:
                split(
                    x,
                    y,
                    a + rng.choice((-1, 1)) * rng.uniform(0.48, 1.32),
                    r * rng.uniform(0.13, 0.53),
                    t,
                    w * 0.57,
                    depth - 1,
                )

    for j, (s, *_) in enumerate(hits):
        for a in range(7):
            split(
                -0.212 + 0.52 * j,
                0.41 - 0.64 * j,
                a * 2 * pi / 7 + rng.uniform(-0.18, 0.18),
                rng.uniform(0.81, 2.1),
                s / 800 - 5268,
                0.0031,
                2,
            )
    return np.array(pieces, dtype="f4")
