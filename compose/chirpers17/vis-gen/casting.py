"""The Bell Foundry. Indexed lathe, pierced crown, anvils, vaulted housing and inverted model city.
Y is up, the mouth of the bell is at Y=0; one unit is one metre outside, one street inside.
"""

from math import cos, pi, sin

import numpy as np

TAU = 2 * pi
# Material index and rigid transform are independent: a band follows the bell, not the hall.
BRONZE, GILT, BLACK, ENAMEL, GLASS, FLAME, STONE, SLATE, ROOF, CHAIN, CUT, POOL = range(
    12
)
HALL, CAST, BOB, WEST, EAST, TOWN, GEAR, HIGH, LOW, WITNESS = range(10)
Y = np.array([0.0, 1.0, 0.0])
X = np.array([1.0, 0.0, 0.0])
Z = np.array([0.0, 0.0, 1.0])


def norm(v):
    return v / np.linalg.norm(v, axis=-1, keepdims=True).clip(1e-9)


def radial(a):
    return X * cos(a) + Z * sin(a)


class Mould:
    def __init__(self):
        self.xyz = []
        self.tris = []
        self.count = 0
        self.group = HALL
        self.rng = np.random.default_rng(404)

    def grid(self, p, n, metal):
        h, w = p.shape[:2]
        tag = np.empty((h, w, 2), "f4")
        tag[:] = (metal, self.group)
        self.xyz.append(np.concatenate([p, n, tag], axis=2).reshape(-1, 8).astype("f4"))
        a = (
            np.arange(h * w, dtype="i4").reshape(h, w)[:-1, :-1].reshape(-1, 1)
            + self.count
        )
        a = a[
            (
                np.linalg.norm(p[:-1, :-1] - p[1:, :-1], axis=2)
                * np.linalg.norm(p[:-1, :-1] - p[:-1, 1:], axis=2)
            ).ravel()
            > 1.0e-10
        ]
        self.tris.append((a + np.array([0, 1, w, w, 1, w + 1], "i4")).ravel())
        self.count += w * h

    def turn(self, profile, metal, origin=(0, 0, 0), axis=Y, sides=32, flat=False):
        """Rows run up the section; duplicate rim vertices for the facet normals."""
        up = norm(np.array(axis, dtype=float))
        u = norm(np.cross(up, Z if abs(up[2]) < 0.9 else X))
        v = np.cross(u, up)
        angles = np.linspace(0.0, TAU, sides + 1)[:, None]
        rays = np.cos(angles) * u + np.sin(angles) * v
        r, y = np.array(profile, dtype=float).T
        p = origin + y[:, None, None] * up + r[:, None, None] * rays
        tangent = norm(np.diff(np.array(profile), axis=0))
        # Constant along each conic; bevels have their own ring rather than smoothed corners.
        m = tangent[:, 1, None, None] * rays - tangent[:, 0, None, None] * up
        if flat:
            n = norm(m[:, 1:] + m[:, :-1]).repeat(2, axis=1)
            p = p[
                :,
                np.arange(sides * 2).reshape(-1, 1).ravel() // 2
                + np.arange(sides * 2) % 2,
            ]
            m = n
        p = p[np.repeat(np.arange(len(profile)), 2)[1:-1]]
        self.grid(p, m.repeat(2, axis=0), metal)

    def pin(self, a, b, r, metal, end=None, sides=10):
        axis = np.subtract(b, a)
        h = np.linalg.norm(axis)
        self.turn([(r, 0), (r if end is None else end, h)], metal, a, axis, sides)

    def bead(self, centre, radius, wire, metal, sides=56, count=8, axis=Y):
        self.turn(
            [
                (radius + wire * cos(t), wire * sin(t))
                for t in np.linspace(0, TAU, count + 1)
            ],
            metal,
            centre,
            axis,
            sides,
        )

    def block(self, centre, rx, ry, rz, metal):
        c = np.array(centre)
        for a, b, d in ((rx, ry, rz), (rz, rx, ry), (ry, rz, rx)):
            for sign in [-1, 1]:
                tip = c + sign * d
                p = np.array([[tip - a - b, tip + a - b], [tip - a + b, tip + a + b]])
                self.grid(p, np.broadcast_to(norm(d) * sign, p.shape), metal)

    def bell(self):
        self.group = CAST
        profile = [
            (2.51, -0.028),
            (2.55, -0.013),
            (2.57, 0.036),
            (2.55, 0.08),
            (2.38, 0.174),
            (2.33, 0.213),
            (2.312, 0.31),
            (2.21, 0.424),
            (2.16, 0.5),
            (2.14, 0.506),
            (2.09, 0.57),
        ]
        for i in range(1, 27):
            t = i / 26
            profile.append((1.238 + 0.852 * (1 - t) ** 3.45, 0.57 + 2.76 * t))
        profile.extend(
            [
                (1.234, 3.43),
                (1.195, 3.49),
                (1.185, 3.565),
                (1.02, 3.741),
                (0.71, 3.851),
                (0.442, 3.87),
                (0.384, 3.985),
                (0.035, 3.994),
                (0.001, 3.74),
                (0.892, 3.592),
                (1.067, 3.432),
            ]
        )
        for i in range(27):
            t = 1 - i / 26
            profile.append((1.072 + 0.84 * (1 - t) ** 3.33, 0.57 + 2.76 * t))
        profile.extend(
            [
                (1.946, 0.457),
                (1.99, 0.347),
                (2.073, 0.203),
                (2.234, 0.031),
                (2.283, -0.02),
                (2.51, -0.028),
            ]
        )
        self.turn(profile, BRONZE, sides=176)
        for h, r, b in [
            (0.041, 2.554, 0.028),
            (0.206, 2.344, 0.026),
            (0.277, 2.317, 0.012),
            (0.307, 2.304, 0.013),
            (0.504, 2.15, 0.028),
            (0.59, 2.062, 0.015),
            (0.95, 1.775, 0.028),
            (1.06, 1.67, 0.047),
            (1.149, 1.625, 0.019),
            (1.81, 1.345, 0.018),
            (1.886, 1.331, 0.023),
            (2.963, 1.238, 0.028),
            (3.071, 1.238, 0.012),
            (3.216, 1.242, 0.038),
            (3.374, 1.241, 0.026),
            (3.47, 1.201, 0.012),
            (3.843, 0.73, 0.02),
        ]:
            self.bead(Y * h, r, b, GILT, 104, 6)
        # Crown loops on a six-point star. A captured axle and two sets of timber cheeks.
        for j in range(6):
            u = radial(TAU * j / 6)
            self.bead(Y * 4.047 + u * 0.329, 0.301, 0.073, GILT, 20, 6, np.cross(u, Y))
        self.pin(-Z * 1.81 + Y * 4.354, Z * 1.81 + Y * 4.354, 0.149, BLACK, sides=28)
        self.block(Y * 4.38, X * 0.76, Y * 0.163, Z * 0.326, ENAMEL)
        for i in [-1, 1]:
            self.pin(Y * 4.31 + Z * i * 1.65, Y * 12.0 + Z * i * 2.38, 0.052, CHAIN)
            self.bead(Y * 4.37 + Z * i * 1.55, 0.194, 0.065, GILT, 24, 8, Z)
        for j in range(32):
            u = radial(TAU * j / 32)
            self.pin(
                Y * 0.391 + u * 2.223, Y * 0.391 + u * 2.302, 0.036, GILT, 0.015, 6
            )
        # Chasing hammers approach from opposite sides of the mouth.
        for i in [-1, 1]:
            self.group = WEST if i == -1 else EAST
            self.turn(
                [
                    (0.003, 0),
                    (0.21, 0),
                    (0.261, 0.028),
                    (0.255, 0.15),
                    (0.24, 0.191),
                    (0.254, 0.265),
                    (0.313, 0.32),
                    (0.313, 0.531),
                    (0.27, 0.57),
                    (0.14, 0.584),
                    (0.101, 0.73),
                    (0.083, 1.206),
                    (0.142, 1.25),
                    (0.143, 1.351),
                    (0.031, 1.42),
                    (0.029, 3.6),
                ],
                BLACK,
                origin=(2.43 * i, 0.31, 0),
                axis=i * X,
                sides=28,
            )
            for t in [0.04, 0.113, 0.342, 0.485, 0.55, 0.68, 1.266]:
                self.bead(
                    Y * 0.31 + X * i * (2.43 + t),
                    0.254 if t < 0.3 else (0.31 if t < 0.56 else 0.135),
                    0.019,
                    GILT,
                    24,
                    6,
                    X,
                )
            self.pin(Y * 0.31 + X * i * 3.61, Y * 6.0 + X * i * 5.81, 0.066, CHAIN)
        self.group = BOB
        self.turn(
            [
                (0.015, -0.613),
                (0.114, -0.575),
                (0.144, -0.546),
                (0.154, -0.481),
                (0.091, -0.366),
                (0.093, -0.169),
                (0.302, -0.101),
                (0.366, 0.021),
                (0.41, 0.183),
                (0.383, 0.31),
                (0.316, 0.406),
                (0.14, 0.51),
                (0.096, 0.676),
                (0.072, 3.611),
            ],
            GILT,
            sides=56,
        )
        self.bead(Y * 0.237, 0.402, 0.018, FLAME, 48)
        for i in range(18):
            self.bead(Y * (0.77 + i * 0.145), 0.083, 0.014, BLACK, 10, 4)

    def hall(self):
        self.group = HALL
        self.turn([(0.06, -4.66), (18.0, -4.66)], POOL, sides=72)
        for i, r in enumerate([3.05, 3.66, 4.217, 6.43, 9.56, 12.02]):
            self.turn(
                [
                    (r + 0.13, -4.61),
                    (r, -4.61),
                    (r, -3.71 - i * 0.06),
                    (r + 0.035, -3.661 - i * 0.06),
                    (r + 0.46, -3.66 - i * 0.06),
                ],
                BLACK,
                sides=90,
            )
            self.bead(Y * (-3.7 - i * 0.06), r, 0.031, GILT, 72, 5)
        for j in range(18):
            a = TAU * (j + 0.26) / 18
            u = radial(a)
            v = np.cross(u, Y)
            base = u * 10.23
            self.turn(
                [
                    (0.787, -5.0),
                    (0.787, -2.45),
                    (0.612, -2.31),
                    (0.485, -2.1),
                    (0.473, 5.5),
                    (0.551, 5.61),
                    (0.56, 5.92),
                    (0.781, 6.072),
                    (0.75, 6.46),
                    (0.541, 6.591),
                    (0.376, 12.0),
                ],
                STONE,
                base,
                sides=12,
                flat=True,
            )
            for k in [-1, 1]:
                self.pin(
                    base + v * k * 0.52 - Y * 2.8,
                    base + v * k * 0.52 + Y * 5.87,
                    0.094,
                    GILT,
                )
                self.pin(
                    base - u * 0.478 + v * 0.134 * k - Y * 2.18,
                    base - u * 0.478 + v * 0.134 * k + Y * 5.93,
                    0.033,
                    GLASS,
                )
            for k in range(10):
                t, t2 = k * pi / 20, (k + 1) * pi / 20
                self.pin(
                    base * cos(t) + Y * (6.22 + 6.37 * sin(t)),
                    base * cos(t2) + Y * (6.22 + 6.37 * sin(t2)),
                    0.113,
                    STONE,
                )
            if j % 3 == 0:
                self.pin(u * 6.73 - Y * 3.0, u * 6.73 + Y * 13.0, 0.034, CHAIN)
                for k in range(10):
                    self.bead(
                        u * 6.73 + Y * (3.93 + 0.36 * k),
                        0.123,
                        0.039,
                        BLACK,
                        10,
                        4,
                        v if k % 2 else u,
                    )
        # The teeth of the great overhead wheels pass the slits in the vaulted roof.
        for group, y, r in [(HIGH, 8.0, 4.32), (LOW, -2.81, 3.77)]:
            self.group = group
            for k in range(3):
                self.bead(
                    Y * (y + 0.106 * k),
                    r + k * 0.104,
                    0.073,
                    [GILT, BLACK, GILT][k],
                    96,
                    6,
                )
            for j in range(48):
                u = radial(TAU * j / 48)
                v = np.cross(u, Y)
                self.block(
                    Y * y + u * r,
                    u * 0.26,
                    Y * 0.12,
                    v * 0.081,
                    BLACK if j % 3 else GILT,
                )
                if j % 4 == 0:
                    self.pin(Y * y + u * r, Y * (y - 0.51) + u * r * 0.4, 0.027, GILT)

    def city(self):
        # Every tower is modelled, including its negative cuts and lit windows in the shader.
        self.group = TOWN
        rng = self.rng
        for row, (r, count) in enumerate(
            [(1.56, 15), (2.73, 23), (4.43, 31), (7.33, 40)]
        ):
            for j in range(count):
                u = radial(TAU * (j + rng.uniform(-0.21, 0.21)) / count)
                base = r * (1.0 + rng.uniform(-0.09, 0.09)) * u
                width = rng.uniform(0.135, 0.264) * (1.0 + 0.115 * row)
                h = rng.uniform(1.09, 2.7) + 0.76 * row
                sides = [6, 8, 12][j % 3]
                self.turn(
                    [
                        (width * 1.38, -1.0),
                        (width * 1.28, 0.17),
                        (width * 0.94, 0.349),
                        (width, h - 0.18),
                        (width * 1.14, h - 0.13),
                        (width * 1.14, h - 0.07),
                        (width, h),
                    ],
                    SLATE,
                    base,
                    sides=sides,
                    flat=True,
                )
                self.turn(
                    [
                        (width * 1.09, h - 0.097),
                        (width * 1.14, h - 0.067),
                        (width, h - 0.043),
                    ],
                    GILT,
                    base,
                    sides=sides,
                )
                if j % 4 == 0:
                    self.turn(
                        [
                            (width * 1.079 * cos(t), h + width * 1.62 * sin(t))
                            for t in np.linspace(0, 1.54, 7)
                        ],
                        ROOF,
                        base,
                        sides=16,
                    )
                else:
                    self.turn(
                        [
                            (width * 1.32, h - 0.013),
                            (width * 1.33, h + 0.038),
                            (width * 0.58, h + 0.24),
                            (width * 0.12, h + 0.639),
                        ],
                        ROOF,
                        base,
                        sides=sides,
                        flat=True,
                    )
                self.pin(
                    base + Y * (h + 0.18), base + Y * (h + 0.98), 0.023, GILT, 0.004, 6
                )
                if j % 3 == 0:
                    self.pin(
                        base + Y * (h + 0.92),
                        base + Y * (h + 0.985),
                        0.029,
                        FLAME,
                        0.01,
                        6,
                    )
            self.bead(Y * 0.18, r, 0.22, STONE, 72, 6)
        self.group = WITNESS
        # A footbridge under the lowest circle. In the last city shot it loses its second passenger.
        self.block(Y * 0.165 + Z * 1.11, X * 1.1, Y * 0.018, Z * 0.038, BLACK)
        for side in [-1, 1]:
            self.pin(
                X * side * 0.904 + Y * 0.18 + Z * 1.11,
                X * side * 0.904 + Y * 0.94 + Z * 1.11,
                0.021,
                GILT,
            )
            self.bead(
                X * side * 0.904 + Y * 0.913 + Z * 1.11, 0.056, 0.011, FLAME, 12, 4, Z
            )
            for j in range(12):
                x0 = j / 12
                x1 = (j + 1) / 12

                def cable(x, side=side):
                    return X * (x * side * 0.91) + Y * (0.316 + 0.56 * x * x) + Z * 1.11

                self.pin(cable(x0), cable(x1), 0.006, GILT, sides=5)
                self.pin(
                    cable(x1),
                    X * side * 0.91 * x1 + Y * 0.18 + Z * 1.11,
                    0.0027,
                    BLACK,
                    sides=4,
                )
        # Chased cloaks and a carrying pole cut through the skyline as two dark points.
        for i, size in enumerate([0.235, 0.168]):
            self.group = 12 + i
            base = np.array([0.12 * i - 0.08, 0.19, 1.11])
            self.turn(
                [
                    (a * size, b * size)
                    for a, b in [
                        (0.032, 0),
                        (0.061, 0.097),
                        (0.157, 0.173),
                        (0.09, 0.54),
                        (0.108, 0.634),
                        (0.147, 0.733),
                        (0.041, 0.817),
                        (0.083, 0.903),
                        (0.071, 0.963),
                        (0.016, 0.995),
                        (0.001, 1.0),
                    ]
                ],
                BLACK,
                base,
                sides=10,
            )

            for side in [-1, 1]:
                self.pin(
                    base + size * (Y * 0.71 + X * 0.11 * side),
                    base + size * (Y * 0.455 + X * 0.143 * side - Z * 0.057),
                    size * 0.035,
                    BLACK,
                    size * 0.023,
                    7,
                )
                self.pin(
                    base + size * (Y * 0.455 + X * 0.143 * side - Z * 0.057),
                    base + size * (Y * 0.41 + X * 0.117 * side - Z * 0.193),
                    size * 0.023,
                    BLACK,
                    size * 0.019,
                    7,
                )
                self.pin(
                    base + size * (Y * 0.194 + X * 0.046 * side),
                    base + size * (X * 0.043 * side + Z * 0.087 * side),
                    size * 0.037,
                    BLACK,
                    size * 0.024,
                    7,
                )
            self.bead(base + Y * size * 0.77, 0.114 * size, 0.013 * size, GILT, 14, 5)
            if not i:
                self.pin(
                    base + size * (Y * 1.21 - X * 0.171 - Z * 0.22),
                    base - size * (X * 0.103 + Z * 0.17),
                    0.0018,
                    GILT,
                    sides=6,
                )
            for j in range(11):
                u = radial(TAU * j / 11)
                self.pin(
                    base + size * (Y * 0.192 + u * 0.151),
                    base + size * (Y * 0.714 + u * 0.108),
                    0.0018,
                    ENAMEL,
                    sides=4,
                )

    def pour(self):
        self.group = 10
        for i in range(12):
            a = TAU * (i + 0.473) / 12
            # A Bezier ladle lip, falling ribbons with a contracting bore, splash basin.
            h = np.linspace(0.0, 1.0, 86)[:, None, None]
            ring = np.linspace(0.0, TAU, 14)[None, :, None]
            r = radial(a)
            f = np.cross(r, Y)
            path = (4.78 - 1.36 * h - 0.26 * h * h) * r + Y * (
                6.11 + 0.62 * h - 10.34 * h * h
            )
            n = np.cos(ring) * r + np.sin(ring) * f
            tube = path + (0.026 + 0.137 / (1.0 + 6.0 * h)) * n
            self.grid(tube, np.broadcast_to(n, tube.shape), 12)
            self.turn(
                [
                    (0.037, 0),
                    (0.176, 0),
                    (0.219, 0.04),
                    (0.226, 0.19),
                    (0.254, 0.37),
                    (0.32, 0.39),
                    (0.32, 0.43),
                    (0.248, 0.47),
                    (0.196, 1.24),
                ],
                BLACK,
                r * 4.78 + Y * 6.11,
                r - 0.11 * Y,
                16,
            )
            self.bead(r * 4.78 + Y * 6.11, 0.182, 0.022, FLAME, 16, 6, r)
        self.group = 11
        # An asymmetric drilled token rides the bell swing. The two opposite bites are real holes.
        for side in [-1, 1]:
            self.block(
                X * side * 0.07 + Y * 0.12, X * 0.028, Y * 0.22, Z * 0.033, BLACK
            )
        self.block(-Y * 0.155, X * 0.087, Y * 0.058, Z * 0.034, GILT)
        self.bead(Y * 0.36, 0.086, 0.035, GILT, 24, 6, Z)
        self.pin(Y * 0.46, Y * 1.53, 0.005, CHAIN, sides=6)

    def build(self):
        self.bell()
        self.hall()
        self.city()
        self.pour()
        v = np.concatenate(self.xyz)
        ix = np.concatenate(self.tris).reshape(-1, 3)
        # Only disconnect cast triangles. Shared vertices elsewhere save upload and transform work.
        mask = v[ix[:, 0], 7] == CAST
        loose = v[ix[mask].ravel()]
        centre = loose[:, :3].reshape(-1, 3, 3).mean(axis=1).repeat(3, axis=0)
        points = np.concatenate(
            (np.column_stack((v, v[:, :3])), np.column_stack((loose, centre)))
        )
        triangles = np.concatenate(
            (ix[~mask].ravel(), len(v) + np.arange(len(loose), dtype="i4"))
        )
        return points, triangles
