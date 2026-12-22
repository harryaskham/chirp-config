"""Hand-cut ornament for Effigy. World coordinates, y up, like the die."""

from math import cos, pi, sin

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

TAU = 2 * pi


def engrave(w=3072, h=1920):
    rng = np.random.default_rng(41738)
    faces = [Image.new("L", (w, h)) for _ in range(4)]
    draws = [ImageDraw.Draw(f) for f in faces]
    unit = w / 5.6

    def line(q, thick=1, value=255, layer=0):
        draws[layer].line(
            [(round(x * unit + w / 2), round(y * unit + h / 2)) for x, y in q],
            value,
            max(1, round(thick * w / 3072)),
        )

    def stud(x, y, r, layer=0):
        a, b = x * unit + w / 2, y * unit + h / 2
        draws[layer].ellipse(
            (a - r * unit, b - r * unit, a + r * unit, b + r * unit), fill=255
        )

    def split(a, b, d, amp):
        if d == 0:
            return [a, b]
        v = b - a
        m = (a + b) * 0.5 + np.array([-v[1], v[0]]) * rng.normal(0, amp)
        return split(a, m, d - 1, amp)[:-1] + split(m, b, d - 1, amp)

    def craze(start, angle, length, width, depth):
        end = start + length * np.array([cos(angle), sin(angle)])
        points = split(start, end, 5, 0.173)
        line(points, width, 255, 2)
        if depth > 0:
            for j in [8, 20, 29]:
                craze(
                    points[j],
                    angle + rng.choice([-1, 1]) * rng.uniform(0.44, 1.32),
                    length * rng.uniform(0.18, 0.59),
                    width * 0.53,
                    depth - 1,
                )

    for i in range(15):
        a = (i + 0.33) * TAU / 15
        craze(
            np.array([0.065 * cos(a), 0.11 * sin(a) - 0.063]),
            a,
            rng.uniform(0.41, 1.43),
            rng.uniform(1.4, 3.8),
            2,
        )
    for s in [-1, 1]:
        # Acanthus spirals on the two shoulders and the outer field.
        for z in [-1, 1]:
            for i in range(6):
                x = 0.43 + 0.329 * i
                y = 0.871 + 0.091 * sin(i * 2.1)
                r = 0.114 + 0.081 * (i % 2)
                t = np.linspace(0, 1, 144)
                a = TAU * 1.89 * t + pi * 0.25
                rad = r * (1.0 - 0.94 * t)
                for j in range(3):
                    q = np.column_stack(
                        [
                            s * (x + (rad + j * 0.008) * np.cos(a)),
                            z * (y + (rad + j * 0.008) * np.sin(a)),
                        ]
                    )
                    line(
                        q,
                        2 if j == 0 else 1,
                        217 if j == 0 else 154,
                        0 if j != 1 else 1,
                    )
                stud(x * s, y * z, 0.012, 3)
                for j in range(11):
                    u = j * 0.412 + 0.57
                    rho = r * (1.0 - 0.94 * (u - 0.57) / 12.0)
                    for k in range(3):
                        a = u + 0.41 * t
                        v = rho + 0.072 * t + 0.024 * np.sin(pi * t) * (k - 1)
                        line(
                            np.column_stack(
                                [s * (x + v * np.cos(a)), z * (y + v * np.sin(a))]
                            ),
                            1,
                            177,
                        )
            # Woven ribbons on the outside edge.
            t = np.linspace(0.0, 2.79, 1700)
            for j in range(5):
                line(
                    np.column_stack(
                        [s * t, z * (1.208 + 0.032 * np.sin(t * 37.0 + TAU * j / 5))]
                    ),
                    1,
                    179,
                )
        # Pierced, stepped cathedral minarets on the two sides.
        for j in range(33):
            x = 0.69 + 0.046 * j
            y = -1.083 + 0.137 * cos(j * 1.88)
            top = min(
                0.93,
                y
                + rng.uniform(0.039, 0.354)
                + 0.231 * (j % 5 == 0)
                + max(0, x - 1.42) * 1.54,
            )
            size = 0.014 + 0.019 * (j % 5 == 0)
            line(
                [
                    (s * (x - size), y),
                    (s * (x - size), top),
                    (s * x, top + size * 4),
                    (s * (x + size), top),
                    (s * (x + size), y),
                ],
                2,
                236,
                1,
            )
            line([(s * x, y), (s * x, top + size * 4)], 1, 203)
            for k in range(int((top - y) * 25)):
                stud((x - 0.006) * s, y + 0.04 * k, 0.004)
            stud(s * x, top + size * 4, 0.007)
        # Gold tears, forehead settings, a bead chain on each side.
        for i in range(76):
            t = i / 75.0
            x = 0.556 + 0.056 * sin(9.81 * t) + 0.039 * cos(t * 19.0)
            y = 0.54 - t * 1.32
            stud(x * s, y, 0.012 if i % 4 == 0 else 0.007, 3)
            stud(x * s, y, 0.006 if i % 4 == 0 else 0.004)
        for i in range(21):
            a = pi * (i / 21 - 0.5)
            r = 0.219 - 0.04 * abs(cos(a))
            q = [(s * x * cos(a), 0.561 + x * sin(a)) for x in [0.156, r]]
            line(q, 1, 189)
            stud(*q[-1], 0.006 if i % 2 else 0.004)
        for i in range(9):
            t = np.linspace(0, 1, 43)
            x = 0.031 + i * 0.043 + 0.023 * np.sin(6.28 * t)
            line(
                np.column_stack([s * x, 0.784 - 0.36 * t + 0.151 * t * i / 9]),
                1,
                146,
                1,
            )
    faces[2] = faces[2].filter(ImageFilter.GaussianBlur(0.69))
    faces[3] = faces[3].filter(ImageFilter.GaussianBlur(1.54))
    return Image.merge("RGBA", faces)


def mesh(nx=700, ny=438):
    y, x = np.mgrid[: ny + 1, : nx + 1]
    points = np.stack([x / nx, y / ny], axis=-1).reshape(-1, 2).astype("f4")
    idx = (x + y * (nx + 1))[:-1, :-1].ravel()
    tris = idx[:, None] + np.array([0, 1, nx + 1, 1, nx + 2, nx + 1])
    return points, tris.astype("u4").ravel()
