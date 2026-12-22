"""Ten finger mechanisms, a thousand sounding steps and a central well."""

from math import cos, pi, sin

import numpy as np
from capstan import TAU, Foundry, X, Y, Z, unit

COUNT = 1000
PITCH = 0.72
PER = 80
R = PITCH * PER / TAU
FALL = 7.4
LIFT = 0.235


def wrap(p):
    x, y, z = np.moveaxis(np.asarray(p), -1, 0)
    ang = x / R
    return np.stack(
        [(R - y) * np.sin(ang), R - (R - y) * np.cos(ang), z - ang * FALL / TAU],
        axis=-1,
    )


def keyx(i):
    return (i - 4.5) * PITCH


def wrist(i):
    # Thumbs on the two innermost naturals. Shorter reach, further back.
    j = min(i, 9 - i)
    side = -1 if i < 5 else 1
    return np.array(
        [
            side * (1.86 + 0.534 * (2 - j)),
            -2.812 + 0.126 * sin(j * 0.84) - 0.255 * (j == 4),
            1.303 - 0.101 * abs(j - 2),
        ]
    )


def knuckles(i, dip, bend, pressure):
    root = wrist(i)
    j = min(i, 9 - i)
    root[2] += pressure
    tip = np.array(
        [
            keyx(i),
            -0.81 + 0.129 * sin(j * 0.92) - 0.46 * (j == 4),
            0.253 + LIFT * (1.0 - bend) - 0.256 * dip,
        ]
    )
    lead = unit(tip - root)
    up = unit(Z - lead[2] * lead)
    a = root + (tip - root) * 0.37 + (0.41 + 0.184 * bend) * up
    b = root + (tip - root) * 0.784 + (0.49 + 0.141 * bend) * up
    return np.array([root, a, b, tip])


def joints(notes):
    # Local longitudinal coordinate +Y is 0..1 in every moving link.
    out = []
    for i in range(10):
        dip, bend = notes[i, :2]
        side = i // 5
        chain = knuckles(i, dip, bend, notes[10 + side, 0])
        d = np.diff(chain, axis=0)
        ex = unit(np.cross(d, Z))
        ez = unit(np.cross(ex, d))
        out.extend(np.stack([ex, d, ez, chain[:-1]], axis=1))
    return np.asarray(out, "f4")


class Table(Foundry):
    def strap(self, centres, radius, width, material, seed=0.0, sides=10):
        c = np.array(centres)
        a = np.linspace(0, TAU, sides + 1)[None, :, None]
        d = np.gradient(c, axis=0)
        right = unit(np.cross(d, Z))
        up = unit(np.cross(right, d))
        side = np.cos(a) * right[:, None, :]
        top = np.sin(a) * up[:, None, :]
        p = (
            c[:, None, :]
            + side * np.array(radius)[:, None, None]
            + top * np.array(width)[:, None, None]
        )
        self.grid(p, unit(side + top * 1.15), material, seed)

    def finger(self, i):
        j = min(i, 9 - i)
        scale = [0.89, 0.979, 1.0, 1.03, 1.17][j]
        gold = 2 if i < 5 else 3
        for bone in range(3):
            self.part = 1 + i * 3 + bone
            r = (0.176 - 0.015 * bone) * scale
            self.lathe(
                np.zeros(3),
                Y,
                [
                    (0.068, r * 0.4),
                    (0.123, r * 0.67),
                    (0.31, r * 0.76),
                    (0.67, r * 0.581),
                    (0.84, 0.9 * r),
                    (0.933, 0.51 * r),
                ],
                4,
                16,
                i,
            )
            self.collar([0.0, 0.0, 0.0], X, r, 2.31 * r, gold, 16, i, bore=r * 0.493)
            self.collar([0.0, 0.0, 0.0], X, r * 0.674, 2.484 * r, 4, 14, i)
            for side in (-1, 1):
                self.collar(side * 1.284 * r * X, X, 0.459 * r, 0.024, 8, 8, i)
                p = np.array(
                    [
                        [0.66, 0.02, 0.37],
                        [0.985, 0.21, 0.51],
                        [0.766, 0.47, 0.58],
                        [0.47, 0.77, 0.36],
                        [0.53, 1.0, 0.0],
                    ]
                )
                p[:, 0] *= side * r
                p[:, 2] *= r
                self.tube(p, 0.025, 2, i, 6)
            u = np.linspace(0.04, 0.89, 10)
            path = np.stack([u * 0, u, 0.132 + np.sin(3.21 * u) * 0.059], axis=-1)
            self.strap(
                path,
                r * (0.357 + 0.51 * np.sin(3.142 * (u - 0.025))),
                0.034 + 0.029 * np.sin(u * 2.71),
                1 if bone != 1 else gold,
                i,
                10,
            )
            self.tube(path + Z * 0.068, 0.012, 5, i, 6)
            if bone == 2:
                self.collar(Y, X, 0.165, 0.237, 4, 19, i)
                self.collar(Y, X, 0.1, 0.244, 2, 16, i)
                self.collar(Y, X, 0.073, 0.251, 8, 12, i)
                self.strap(
                    [
                        [0.0, 0.638, 0.188],
                        [0.0, 0.976, 0.181],
                        [0.0, 1.076, 0.087],
                        [0.0, 1.103, -0.02],
                    ],
                    [0.085, 0.149, 0.09, 0.003],
                    [0.03, 0.049, 0.041, 0.002],
                    gold,
                    i,
                    12,
                )
            elif bone == 0:
                self.collar(0.43 * Y, Y, 0.222, 0.068, gold, 18, i, bore=0.169)
                self.collar([0, 0.43, 0.232], Z, 0.076, 0.045, 6, 10, i)

    def palm(self, side):
        self.part = 31 + side
        hand = 1 if side else -1
        cuff = np.array([hand * 2.177, -4.684, 0.95])
        for j in range(5):
            i = j + 5 * side
            p = wrist(i)
            d = cuff + np.array([0.201 * (j - 2), 0.038, 0.021])
            u = np.linspace(0.0, 1.0, 19)[:, None]
            centres = p * (1 - u) + d * u + Z * 0.205 * np.sin(pi * u)
            self.strap(
                centres,
                0.21 + 0.101 * np.sin(pi * u[:, 0]),
                0.129 + 0.061 * np.sin(2.0 * u[:, 0]),
                2 if not side else 3,
                i,
            )
            self.tube(centres + 0.151 * Z, 0.041, 5, i, 8)
            for f in [-1, 1]:
                self.tube(centres + 0.193 * Z + f * 0.077 * X, 0.023, 4, i, 6)
            self.collar(
                p * 0.7 + d * 0.3 + 0.343 * Z, Z, 0.111, 0.091, 3, 10, i, bore=0.058
            )
        for step in range(6):
            self.collar(
                cuff + step * (-0.19 * Y),
                Y,
                0.752 - 0.031 * step,
                0.159,
                2 if step % 2 else 4,
                32,
                step,
                bore=0.491,
            )
        for i in range(9):
            a = TAU * i / 9
            self.tube(
                np.array(
                    [
                        cuff
                        - v * Y
                        + (0.57 + 0.115 * v)
                        * (cos(a + 0.57 * v) * X + sin(a + 0.57 * v) * Z)
                        for v in np.linspace(0.0, 4.3, 25)
                    ]
                ),
                0.072,
                4 if i % 2 else 2,
                i,
                8,
            )
        c = cuff + Y * 0.898 + Z * 0.556
        self.collar(c, Z, 0.561, 0.116, 4, 36, bore=0.337)
        for r, m in [(0.514, 2), (0.381, 3), (0.25, 5)]:
            self.collar(c + 0.069 * Z, Z, r, 0.048, m, 40, bore=r - 0.026)
        self.collar(c, Z, 0.217, 0.297, 6, 20)
        for j in range(22):
            a = TAU * j / 22
            v = sin(a) * X + cos(a) * Y
            self.bar(c + 0.43 * v + 0.103 * Z, [0.027, 0.197, 0.046], -a, 2)

    def finish(self):
        return np.concatenate(self.points).astype("f4"), np.concatenate(
            self.tris
        ).astype("u4")

    def hands(self):
        for side in range(2):
            self.palm(side)
        for i in range(10):
            self.finger(i)
        return self.finish()

    def key(self, detail):
        # Black-lacquer front, top, flared scallop. A brass cradle underneath.
        self.part = 40
        self.bar([0.0, 0.01, -0.194], [0.693, 4.16, 0.34], 0.0, 4)
        self.bar([0.0, -0.083, 0.017], [0.673, 3.956, 0.167], 0.0, 1)
        if detail:
            self.bar([0.0, 0.013, -0.347], [0.29, 4.59, 0.151], 0.0, 2)
            self.bar([0.0, -2.087, -0.339], [0.626, 0.13, 0.459], 0.0, 2)
            for y in (-1.847, 1.346):
                self.bar([0.0, y, 0.105], [0.619, 0.029, 0.013], 0.0, 2)
            for s in [-1, 1]:
                self.bar([s * 0.284, -0.281, 0.104], [0.015, 3.168, 0.018], 0.0, 2)
            self.collar([0.0, 1.68, 0.141], Z, 0.222, 0.136, 2, 16, bore=0.117)
            self.collar([0.0, 1.68, 0.151], Z, 0.136, 0.123, 5, 14)
            self.collar([0.0, 0.614, 0.121], Z, 0.25, 0.082, 4, 16)
            self.collar([0.0, 0.614, 0.164], Z, 0.232, 0.054, 2, 16, bore=0.197)
            self.collar([0.0, 0.614, 0.166], Z, 0.193, 0.054, 6, 14)
            self.collar([0.0, -2.103, -0.259], Y, 0.136, 0.151, 5, 12)
            self.bar([0.0, 1.906, -1.362], [0.312, 0.363, 2.17], 0.0, 4)
            for j in range(4):
                self.collar([0.0, 1.906, -0.67 - 0.193 * j], Z, 0.289, 0.076, 2, 12)
        return self.finish()

    def buttress(self):
        self.part = 41
        # One bay in the ramp, spanning a whole octave. The upper register
        # repeats below the foot of each arch 80 keys later.
        for s in [-1, 1]:
            self.bar([0.0, 2.04 * s, -3.879], [0.286, 0.249, 6.631], 0.0, 4)
            for z in [-0.6, -1.14, -6.292]:
                self.collar([0.0, 2.04 * s, z], Z, 0.25, 0.23, 2, 10)
            a = np.linspace(0, pi, 27)
            p = np.stack(
                [2.88 + 2.88 * np.cos(a), s * 2.04 + 0 * a, np.sin(a) * 3.92 - 4.69],
                axis=-1,
            )
            self.tube(p, 0.103, 2, sides=6)
            self.tube(p - 0.19 * Z, 0.067, 3, sides=5)
        return self.finish()
