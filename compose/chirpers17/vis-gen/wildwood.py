"""Three hand-cut planes for the parallax behind the chained hound."""

from math import cos, pi, sin

import numpy as np
from PIL import Image, ImageDraw


def coppice(seed=34403):
    rng = np.random.default_rng(seed)
    w, h = 3200, 1536
    layers = []
    for i in range(3):
        im = Image.new("L", (w, h))
        ink = ImageDraw.Draw(im)

        def thorn(x, y, angle, length, r, depth, ink=ink):
            # Fork the dry stalk into a bent spine and a thinner offshoot.
            if depth == 0 or length < 1.5:
                return
            a = angle + rng.uniform(-0.27, 0.27)
            b = a + rng.uniform(-0.39, 0.39)
            p = x + 0.43 * length * cos(a), y - 0.43 * length * sin(a)
            q = p[0] + 0.57 * length * cos(b), p[1] - 0.57 * length * sin(b)
            ink.line([(x, y), p, q], fill=255, width=max(1, int(r)))
            thorn(*q, b * 0.79 + 0.33, length * 0.79, r * 0.64, depth - 1)
            if rng.random() < 0.93:
                thorn(
                    *p,
                    a + rng.choice([-1.0, 1.0]) * rng.uniform(0.46, 0.93),
                    length * rng.uniform(0.49, 0.83),
                    r * 0.49,
                    depth - 1,
                )

        if i < 2:
            x = np.arange(w)
            step = (
                1140
                + i * 221
                + 123 * np.cos(0.005 * x)
                + 46 * np.sin(0.015 * x + 1.4 * i)
            )
            step += rng.normal(0.0, 4.0, w)
            ink.polygon(
                [(0, h), *zip(x.tolist(), step.tolist(), strict=True), (w, h)], fill=255
            )
            for j in range(550):
                xx = rng.integers(w)
                y = step[xx] + 26
                length = rng.uniform(42.0, 274.0)
                ink.polygon(
                    [(xx - 11, y), (xx + 6, y - length), (xx + 12, y)], fill=255
                )
                for m in range(11):
                    v = m / 11.0
                    lift = length * (1 - v)
                    ink.line(
                        [
                            (xx, y - lift),
                            (
                                xx + rng.uniform(-1, 1) * length * v * 0.21,
                                y - lift + length * 0.121,
                            ),
                        ],
                        fill=255,
                        width=3,
                    )
            for x in (185, 473, 878, 2217, 2560, 2981):
                thorn(
                    x,
                    step[x] + 37,
                    pi * 0.5,
                    rng.uniform(154, 312),
                    rng.uniform(14, 28),
                    9,
                )
        if i == 0:
            for j in range(49):
                x, y = rng.normal([1741, 357], [447, 107])
                l = rng.uniform(4, 22)
                d = rng.uniform(-1.3, 1.3)
                for s in [-1, 1]:
                    ink.polygon(
                        [
                            (x, y),
                            (x + s * l * 0.48, y - l * d),
                            (x + s * l, y - l * d * 0.86),
                            (x + s * l * 0.51, y - l * d + l * 0.19),
                            (x, y + l * 0.14),
                        ],
                        fill=255,
                    )
        elif i == 1:
            for x in [398, 2694]:
                for j in range(2):
                    z = 25 * j
                    y = 748 + z
                    ink.polygon(
                        [
                            (x - 247 + z, y - 45),
                            (x - 142, y - 1),
                            (x + 142, y - 1),
                            (x + 247 - z, y - 45),
                            (x + 170, y + 24),
                            (x - 170, y + 24),
                        ],
                        fill=255,
                    )
                for s in [-1, 1]:
                    ink.line(
                        [(x + s * 123, 751), (x + s * 149, 1410)], fill=255, width=29
                    )
                ink.line([(x - 197, 862), (x + 197, 862)], fill=255, width=21)
                for j in range(9):
                    u = j / 8
                    y = 877 + 41 * sin(u * pi)
                    w0 = x - 123 + 246 * u
                    ink.line(
                        [(w0, y), (w0 - 4, y + 24), (w0 + 4, y + 33), (w0, y + 54)],
                        width=5,
                        fill=255,
                    )
        else:
            for j in range(73):
                x = rng.choice([0, w]) + rng.normal(0, 297)
                thorn(
                    x,
                    h + 74,
                    1.57 + rng.uniform(-0.38, 0.38),
                    rng.uniform(73, 525),
                    rng.uniform(5, 28),
                    7,
                )
            for j in range(620):
                x = rng.integers(w)
                l = rng.uniform(9, 189)
                ink.line(
                    [(x, h), (x + 14, h - l * 0.74), (x + 34, h - l)], width=4, fill=255
                )
        layers.append(im)
    return Image.merge("RGB", layers)
