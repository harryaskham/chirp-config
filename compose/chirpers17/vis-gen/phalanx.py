"""A hand, relay and carbon arc built from overlapping radiographic volumes.

Each row is a tapered capsule: endpoints, radii, plate (bone, soft tissue,
brass, discharge or shadow) and opacity. Coordinates are in centimetres.
"""

import itertools
from math import cos, pi, sin

import numpy as np


class Film:
    def __init__(self, shafts=None):
        self.rows = []
        self.shafts = shafts

    def line(self, a, b, r, m, d=1.0, tip=None):
        self.rows.append((*a, r, *b, r if tip is None else tip, m, d))

    def string(self, path, r, m, d=1.0):
        for a, b in itertools.pairwise(path):
            self.line(a, b, r, m, d)

    def ring(self, c, r, t, m, d=1.0, axis=0, n=36):
        pts = []
        for j in range(n + 1):
            a = j * 2 * pi / n
            p = list(c)
            p[(axis + 1) % 3] += r * cos(a)
            p[(axis + 2) % 3] += r * sin(a)
            pts.append(p)
        self.string(pts, t, m, d)


def bone(f, p, q, r, shadow):
    if not shadow and f.shafts is not None:
        f.shafts.append((*p, r, *q))
        return
    m = 4 if shadow else 0
    a = np.array(p)
    b = np.array(q)
    v = b - a
    f.line(a + 0.08 * v, b - 0.085 * v, r, m, 0.93, 0.74 * r)
    f.line(a + 0.085 * v, a + 0.19 * v, 1.29 * r, m, 0.62, r)
    f.line(b - 0.13 * v, b - 0.082 * v, 1.16 * r, m, 0.69, 1.27 * r)
    f.line(a + 0.12 * v, b - 0.14 * v, r * 0.23, m, 0.31, 0.12 * r)


def hand(f, s, shadow=False):
    (
        bar,
        _,
        bounce,
        ring,
        kick,
        snare,
        left,
        right,
        clock,
        alarm,
        _arc,
        _coil,
        lead,
        _bypass,
        motor,
        _,
        _sub,
        _body,
        _bite,
        _air,
    ) = s
    t = bar * 240 / 156
    if shadow:
        # The second exposure is already letting go before the hand releases the contacts.
        release = min(1.0, max(0.0, (bar - 53.0) / 6.0)) * (
            1.0 - min(1.0, max(0.0, (bar - 110.0) / 12.0))
        )
    else:
        release = min(1.0, max(0.0, (bar - 61.5) / 5.0)) * (
            1.0 - min(1.0, max(0.0, (bar - 66.5) / 1.5))
        )
    shift = release * 2.53 + 0.27 * kick - 0.14 * bounce
    curl = release * 0.72
    tremor = 0.17 * bounce + 0.11 * ring
    seize = sin(pi * min(1.0, max(0.0, (bar - 68.0) / 16.0)))
    if bar > 124.0:
        shift += 2.01 * (bar - 124.0) / 4.0
        curl += 0.63 * (bar - 124.0) / 4.0

    def pt(x, y, z):
        return (
            x - shift - 0.08 * alarm,
            y + tremor + 0.009 * (x + 2.0) * sin(t * 7.0),
            z,
        )

    # The two forearm bones, triangular fibrocartilage, eight carpals.
    for sign in [-1, 1]:
        bone(
            f,
            pt(-26, sign * 2.52, -0.21 * sign),
            pt(-10.52, sign * 1.19, 0.0),
            0.88 if sign == 1 else 0.67,
            shadow,
        )
    if not shadow:
        f.line(pt(-24, 0, 0), pt(-10.2, 0, 0), 3.99, 1, 0.66, 2.54)
        f.line(pt(-10.25, 0.0, 0.0), pt(-5.36, 0.25, 0.0), 2.51, 1, 0.61, 3.67)
        f.line(pt(-8.65, 1.41, 0.33), pt(-5.09, 2.13, 0.19), 1.85, 1, 0.35, 1.62)
        for j in range(9):
            k = (j - 4) * 0.39
            f.string(
                [
                    pt(-19.0, k, -0.91),
                    pt(-13.0, k + 0.55, -0.71),
                    pt(-10.0, k + 0.12, -0.83),
                    pt(-7.0, k * 1.31, -1.01),
                    pt(-4.0, k * 1.66, -0.7),
                ],
                0.031,
                0,
                0.31,
            )
        for j in range(4):
            f.string(
                [
                    pt(-6.01 + 0.21 * j + 0.17 * u + 0.041 * u * u, u * 0.61, -1.1)
                    for u in range(-5, 5)
                ],
                0.029,
                1,
                0.71,
            )
    for j in range(2):
        for i in range(4):
            x = -10.12 + j * 1.03 + 0.23 * sin(i * 5.0)
            y = (i - 1.5) * 1.05 + 0.14 * j
            f.line(
                pt(x, y, 0.17 * cos(i)),
                pt(x + 0.39, y + 0.11, 0.12),
                0.512,
                4 if shadow else 0,
                0.67,
            )
    digits = []
    for i in range(4):
        bend = [kick, left, right, motor][i]
        if i > 0:
            bend += seize * (0.62 + 0.43 * sin(6.0 * t - i)) + 0.28 * lead * sin(
                7.1 * t + 2.0 * i
            )
        base = pt(-8.57, 1.71 - i * 1.19, 0.14 * cos(i * 1.24))
        knuckle = pt(
            [-2.18, -1.98, -2.33, -3.15][i], 2.93 - i * 1.98, 0.18 * sin(i * 1.47)
        )
        bone(f, base, knuckle, 0.458 - 0.023 * i, shadow)
        if not shadow:
            f.line(base, knuckle, 1.29, 1, 0.24, 1.09)
            f.line(pt(-10.0, 1.76 - i * 1.12, 0.0), knuckle, 0.93, 1, 0.18, 1.14)
        chain = [knuckle]
        x, y, z = knuckle
        for j, length in enumerate(
            [
                (3.9, 2.37, 1.62),
                (4.44, 2.75, 1.83),
                (4.12, 2.57, 1.67),
                (3.26, 1.96, 1.42),
            ][i]
        ):
            angle = [0.098, -0.004, -0.163, -0.32][i] + [0.051, -0.11, -0.29][j]
            if i == 0:
                angle += 0.058 * kick + (0.17 + 0.021 * ring) * release
            else:
                angle -= 0.138 * bend + 0.091 * sin(t * 3.1 - i) + 0.047 * snare
            flex = (
                0.054
                + 0.18 * i
                + (0.19 + 0.092 * i) * bend
                + 0.17 * sin(t * 2.7 + i)
                + curl
            ) * [
                0.48,
                1.08,
                1.83,
            ][j]
            x += length * cos(flex) * cos(angle)
            y += length * cos(flex) * sin(angle)
            z += length * sin(flex)
            nxt = (x, y, z)
            prev = chain[-1]
            chain.append(nxt)
            r = 0.421 - 0.057 * j - 0.022 * i
            bone(f, prev, nxt, r, shadow)
            if not shadow:
                f.line(prev, nxt, r * 2.03, 1, 0.48, r * 1.73)
                f.line(
                    (prev[0], prev[1] + 0.37, prev[2] - 0.24),
                    (x, y + 0.31, z - 0.19),
                    0.057,
                    0,
                    0.43,
                )
        digits.append(chain)
    thumb = [
        pt(-9.3, 0.92, 0.46),
        pt(-6.71, 3.69, 1.19),
        pt(-4.36, 5.48, 1.38 + 0.27 * snare),
        pt(-2.11, 6.39 + 0.34 * clock, 1.62),
    ]
    for j, (a, b) in enumerate(itertools.pairwise(thumb)):
        bone(f, a, b, 0.51 - 0.051 * j, shadow)
        if not shadow:
            f.line(a, b, 1.23 - 0.135 * j, 1, 0.54)
    if not shadow:
        for i, chain in enumerate(digits):
            # Interleaved filaments run back to the flexor cuff. Keep them outside the marrow.
            pts = [
                (-20, 1.9 - i * 1.14, -0.62),
                pt(-11, 1.86 - i * 1.17, -0.66),
            ] + chain
            for colour in [-1, 1]:
                for j, (a, b) in enumerate(itertools.pairwise(pts)):
                    q = []
                    for h in range(9):
                        u = h / 8
                        angle = (j + u) * pi * 2 - 0.47 * t + i
                        q.append(
                            (
                                a[0] + u * (b[0] - a[0]),
                                a[1]
                                + u * (b[1] - a[1])
                                + 0.43 * colour
                                + 0.086 * sin(angle * 1.6),
                                a[2] + u * (b[2] - a[2]) + 0.481 * cos(angle),
                            )
                        )
                    current = [left, right, lead, kick][i]
                    f.string(q, 0.034, 3, 0.24 + 0.92 * current)
                    if j >= 2 and current > 0.04:
                        for h in (2, 5):
                            x, y, z = q[h]
                            f.string(
                                [
                                    (x, y, z),
                                    (x + 0.09, y + 0.21 * colour, z - 0.06),
                                    (x + 0.41, y + 0.32 * colour, z - 0.12),
                                ],
                                0.026,
                                3,
                                0.71 * current,
                            )
            if i == 0:
                tip = chain[-1]
                f.ring(tip, 0.54, 0.061, 2, 0.92)
        for i in range(9):
            f.ring(
                pt(-12.43 - 0.266 * i, 0.0, 0.0), 2.92 + 0.13 * cos(i), 0.089, 2, 0.67
            )
    return digits[0][-1]


def relay(f, s, tip):
    (
        bar,
        _travel,
        _bounce,
        _ring,
        kick,
        _snare,
        _left,
        _right,
        _clock,
        alarm,
        arc,
        coil,
        _lead,
        bypass,
        _motor,
        _,
        _sub,
        _body,
        _bite,
        _air,
    ) = s
    t = bar * 240 / 156
    gap = 0.211 + min(4.0, max(0.0, 5.23 - tip[0]))
    y = tip[1] - 0.18
    # Spring-loaded contact. Follow the index until the spring reaches its stop.
    x = max(tip[0] + 0.63, 5.97)
    sy = min(y, 3.3)
    f.line((x, sy - 1.49, 0), (x, sy + 1.49, 0), 0.182, 2, 0.91)
    f.line((x, sy, 0), (10.41, sy, 0), 0.166, 2, 0.78)
    # Return spring inside a socket. A captive shuttle follows the coil, distinct from the hammer.
    stroke = 11.91 - 0.51 * coil - 0.371 * kick + 0.21 * sin(1.7 * _travel)
    f.line((10.28, sy, 0.0), (stroke, sy, 0.0), 0.31, 2, 0.52)
    f.line((stroke, sy, 0.0), (14.59, sy, 0.0), 0.097, 2, 0.71)
    for i in (-1, 1):
        for z in (-0.81, 0.81):
            f.string(
                [
                    (10.21, sy + i * 0.84, z),
                    (11.14, sy + i * 1.11, z),
                    (14.41, sy + i * 1.11, z),
                    (15.29, sy + i * 0.19, z),
                ],
                0.049,
                2,
                0.57,
            )
        f.line(
            (stroke, sy + i * 0.18, 0.0), (stroke, sy + i * 1.31, 0.0), 0.119, 2, 1.0
        )
        f.ring((stroke, sy + i * 1.29, 0.0), 0.24, 0.054, 2, 0.97, axis=2, n=20)
    for k in range(13):
        a = x + 0.143 + (10.19 - x) * k / 13
        f.ring((a, sy, 0), 0.88 + 0.046 * coil, 0.063, 2, 0.68, n=22)
    for i in (-1, 1):
        h = sy + i * 1.51
        f.line((x + gap, h, 0), (12.31, h, 0), 0.174, 2, 0.91)
        f.ring((x + gap + 0.27, h, 0), 0.28, 0.078, 2, 0.64, axis=2, n=18)
        for k in range(6):
            z = -0.39 + k * 0.14
            f.string(
                [
                    (11.68, h, z),
                    (12.87, h + i * 1.19, z),
                    (12.87, sy + i * 4.38, z),
                    (10.7, sy + i * 6.55, z),
                    (10.7, sy + i * 9.6, z),
                ],
                0.044,
                2,
                0.39,
            )
        f.line((10.39, h, 0), (10.39, h + i * 4.12, 0), 0.49, 2, 0.32)
        for k in range(7):
            f.ring(
                (10.39, h + i * (0.55 + k * 0.56), 0),
                0.89,
                0.079,
                2,
                0.49,
                axis=1,
                n=18,
            )
    # A knife switch in a sealed glass bulb; the two arms are wired in opposition.
    f.line((10.11, sy, 0), (15.6, sy, 0), 1.88, 1, 0.61, 1.81)
    for i in range(19):
        a = 2 * pi * i / 19
        f.line(
            (10.22, sy + 1.77 * sin(a), 1.77 * cos(a)),
            (15.44, sy + 1.77 * sin(a), 1.77 * cos(a)),
            0.018,
            1,
            0.51,
        )
    for i in range(4):
        f.ring((14.4 + i * 0.29, sy, 0), 1.79, 0.086, 2, 0.91)
    if arc > 0.01 or alarm > 0.21 or kick > 0.29 or bypass > 0.01 or _lead > 0.19:
        for j in range(3):
            pts = []
            voltage = max(arc, bypass, alarm, 0.64 * kick, 0.66 * _lead)
            for k in range(28):
                u = k / 27
                zig = sin(k * 3.44 + j * 81.0 + floor_time(t) * 6.472) + 0.71 * sin(
                    k * 94.1 + 2.0 * j + t * 31.0
                )
                amp = voltage * sin(u * pi)
                pts.append(
                    (
                        (1.0 - u) * tip[0] + u * (x + gap) + amp * 0.141 * zig,
                        (1.0 - u) * tip[1]
                        + u * (sy + 1.51 * (j - 1))
                        + amp * zig * 0.39,
                        (1.0 - u) * tip[2] + amp * 0.36 * cos(k * 1.3 + t),
                    )
                )
            f.string(
                pts,
                0.021 + 0.059 * voltage,
                3,
                (0.51 + 1.51 * voltage) * (1.0 - 0.26 * j),
            )
            if voltage > 0.24:
                for seed in range(4):
                    start = pts[4 + seed * 6]
                    angle = seed * 7.83 + j * 2.1 + 0.32 * sin(t * 7.0)
                    leader(
                        f,
                        start,
                        angle,
                        0.22 + 0.49 * voltage,
                        voltage,
                        2,
                        floor_time(t) * 0.21 + j * 17.0 + seed * 3.7,
                    )


def leader(f, p, angle, length, charge, depth, seed):
    # Fork the discharge, shortening subsequent paths and tapering their hot cores.
    for i in range(4):
        u = angle + 0.71 * sin(seed + i * 43.41)
        q = (
            p[0] + length * cos(u),
            p[1] + length * sin(u),
            p[2] + 0.47 * length * cos(seed * 8.0),
        )
        f.line(p, q, 0.009 + 0.011 * depth, 3, charge, 0.006 + 0.009 * depth)
        if depth and i in (1, 3):
            leader(
                f,
                q,
                u + sin(seed * 1.91) * 1.16,
                length * 0.53,
                charge * 0.76,
                depth - 1,
                seed * 1.82 + i,
            )
        p = q


def floor_time(t):
    return int(t * 22.0)


def expose(state, shafts=None):
    s = state[:20].tolist()
    f = Film(shafts)
    tip = hand(f, s)
    relay(f, s, tip)
    hand(f, s, True)
    return np.asarray(f.rows, dtype="f4")
