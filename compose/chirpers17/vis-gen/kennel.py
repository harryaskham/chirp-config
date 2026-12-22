"""The Hounds Are In. A jointed sculpture in local space, metres, Y up, nose +X.
All sections are drawn in the joint's own coordinate system. No downloaded models.
"""

from math import cos, pi, sin

import numpy as np

IRON, BONE, BRASS, RUBY, CORE, INK, CLOTH, EDGE = range(8)
CHEST, HIP, COLLAR, SKULL, JAW = range(5)
TAIL = 5
LEGS = 12
PARTS = 28


def unit(a):
    return a / np.linalg.norm(a)


class Cast:
    def __init__(self):
        self.rows = []
        self.part = CHEST

    def face(self, a, b, c, surface):
        a, b, c = np.array([a, b, c], dtype=float)
        n = np.cross(b - a, c - a)
        if np.linalg.norm(n) < 1e-9:
            return
        n = unit(n)
        self.rows.extend([(*v, *n, surface, self.part) for v in [a, b, c]])

    def quad(self, a, b, c, d, surface):
        self.face(a, b, c, surface)
        self.face(c, d, a, surface)

    def shell(self, sections, surface, sides=10):
        """Section: station, elevation, half-height, half-width, optional offset."""
        rings = []
        for x, y, h, w, *z in sections:
            rings.append(
                [
                    (
                        x,
                        y + h * cos(2 * pi * j / sides),
                        (z[0] if z else 0) + w * sin(2 * pi * j / sides),
                    )
                    for j in range(sides)
                ]
            )
        self.close(rings, surface)

    def close(self, rings, surface):
        for i, ring in enumerate(rings):
            for j in range(len(ring)):
                if i:
                    self.quad(
                        rings[i - 1][j - 1],
                        rings[i - 1][j],
                        ring[j],
                        ring[j - 1],
                        surface,
                    )
                if i in (0, len(rings) - 1) and j > 1:
                    self.face(ring[0], ring[j - 1], ring[j], surface)

    def tube(self, a, b, r, surface, end=None, sides=8):
        a, b = np.array(a), np.array(b)
        n = unit(b - a)
        t = unit(np.cross(n, (0, 0, 1) if abs(n[2]) < 0.9 else (0, 1, 0)))
        m = np.cross(n, t)
        ring = [
            cos(2 * pi * j / sides) * t + sin(2 * pi * j / sides) * m
            for j in range(sides)
        ]
        self.close(
            [
                [p + v * radius for v in ring]
                for p, radius in [(a, r), (b, end if end is not None else r)]
            ],
            surface,
        )

    def scale(self, points, z, thickness, surface):
        self.close(
            [[(x, y, t) for x, y in points] for t in (z, z + thickness)], surface
        )

    def pivot(self, x, y, z, r):
        sign = np.sign(z)
        for delta, thick, radius, m in [
            (0, 0.049, 1.0, IRON),
            (0.049, 0.023, 0.86, BRASS),
            (0.072, 0.013, 0.66, INK),
            (0.085, 0.012, 0.36, EDGE),
            (0.097, 0.006, 0.19, RUBY),
        ]:
            self.tube(
                (x, y, z + sign * delta),
                (x, y, z + sign * (delta + thick)),
                r * radius,
                m,
                sides=12,
            )

    def build(self):
        # Long, deep chest and narrow waist. Leave daylight through the ribs.
        self.shell(
            [
                (-0.84, 0.12, 0.096, 0.095),
                (-0.48, 0.04, 0.165, 0.128),
                (-0.12, -0.06, 0.43, 0.27),
                (0.18, -0.043, 0.39, 0.25),
                (0.34, 0.04, 0.22, 0.18),
            ],
            IRON,
        )
        self.shell(
            [
                (-1.62, 0.092, 0.033, 0.042),
                (-0.9, 0.19, 0.096, 0.077),
                (-0.11, 0.273, 0.112, 0.16),
                (0.12, 0.17, 0.15, 0.2),
            ],
            INK,
        )
        for i in range(11):
            x = -0.21 - i * 0.114
            y = 0.39 - 0.118 * i / 10
            self.shell(
                [
                    (x - 0.085, y, 0.025, 0.068),
                    (x - 0.015, y - 0.029, 0.064, 0.074),
                    (x + 0.026, y - 0.041, 0.027, 0.054),
                ],
                BRASS if i % 3 == 0 else BONE,
                6,
            )
        for side in [-1, 1]:
            for i in range(7):
                x = -0.15 - 0.125 * i
                y = 0.27 - 0.014 * i
                z = side * (0.276 - 0.018 * i)
                h = 0.68 - 0.058 * i
                self.scale(
                    [
                        (x, y),
                        (x - 0.12, y + 0.009),
                        (x - 0.22, y - 0.38 * h),
                        (x - 0.16, y - 0.97 * h),
                        (x - 0.063, y - 0.66 * h),
                    ],
                    z,
                    0.052 * side,
                    BONE if i % 3 != 2 else IRON,
                )
                self.tube(
                    (x - 0.086, y - 0.026, z * 1.16),
                    (x - 0.174, y - 0.38 * h, z * 1.16),
                    0.012,
                    RUBY,
                )
            self.tube(
                (-0.08, 0.19, 0.171 * side), (-1.49, 0.1, 0.132 * side), 0.028, RUBY
            )
            self.tube(
                (-0.07, -0.02, 0.158 * side), (-1.46, -0.027, 0.14 * side), 0.018, BRASS
            )
        self.part = HIP
        self.shell(
            [
                (-0.38, 0.08, 0.058, 0.07),
                (-0.23, 0.034, 0.24, 0.23),
                (0.01, 0.02, 0.32, 0.28),
                (0.36, 0.01, 0.185, 0.16),
            ],
            IRON,
        )
        for side in [-1, 1]:
            self.scale(
                [
                    (-0.31, 0.27),
                    (0.31, 0.28),
                    (0.16, -0.07),
                    (-0.24, -0.2),
                    (-0.34, 0.05),
                ],
                side * 0.23,
                side * 0.028,
                BONE,
            )
            self.pivot(-0.012, 0.01, side * 0.26, 0.13)
        self.part = COLLAR
        self.shell(
            [
                (-0.07, -0.06, 0.312, 0.25),
                (0.24, 0.14, 0.37, 0.25),
                (0.6, 0.23, 0.25, 0.156),
            ],
            INK,
        )
        for i in range(4):
            x = 0.08 + i * 0.105
            self.shell(
                [
                    (x, 0.51 * x, 0.385 - i * 0.025, 0.267 - i * 0.016),
                    (x + 0.049, 0.51 * x + 0.04, 0.39 - i * 0.028, 0.283 - i * 0.016),
                ],
                BRASS if i != 2 else RUBY,
                12,
            )
        for s in [-1, 1]:
            # Layered ceramic hackles; narrow black recesses separate the vanes.
            for i in range(7):
                x = 0.41 - 0.095 * i
                y = 0.39 - 0.037 * i
                z = s * (0.118 + 0.025 * i)
                self.scale(
                    [
                        (x + 0.093, y),
                        (x - 0.176, y + 0.214),
                        (x - 0.54 - 0.04 * i, y + 0.15),
                        (x - 0.123, y - 0.06),
                    ],
                    z,
                    0.038 * s,
                    [BONE, IRON, EDGE][i % 3],
                )
                self.tube(
                    (x + 0.052, y, z + s * 0.041),
                    (x - 0.43, y + 0.15, z + s * 0.041),
                    0.01,
                    BRASS,
                    0.002,
                )
        self.part = SKULL
        self.shell(
            [
                (-0.25, 0.032, 0.14, 0.149),
                (-0.06, 0.061, 0.256, 0.232),
                (0.21, 0.048, 0.205, 0.218),
                (0.41, -0.011, 0.122, 0.137),
                (0.742, -0.087, 0.086, 0.113),
            ],
            INK,
        )
        self.shell(
            [
                (-0.19, 0.148, 0.063, 0.174),
                (0.06, 0.195, 0.136, 0.231),
                (0.229, 0.171, 0.105, 0.19),
                (0.445, 0.054, 0.062, 0.088),
                (0.64, 0.005, 0.041, 0.076),
            ],
            BONE,
            8,
        )
        self.shell(
            [
                (0.242, 0.057, 0.08, 0.112),
                (0.61, -0.044, 0.099, 0.144),
                (0.746, -0.059, 0.067, 0.125),
            ],
            BONE,
            8,
        )
        self.shell(
            [
                (0.65, -0.043, 0.103, 0.14),
                (0.773, -0.05, 0.088, 0.133),
                (0.824, -0.02, 0.054, 0.107),
            ],
            IRON,
        )
        for s in [-1, 1]:
            self.scale(
                [(-0.15, 0.176), (-0.26, 0.626), (0.084, 0.305), (0.11, 0.144)],
                0.133 * s,
                0.077 * s,
                IRON,
            )
            self.scale(
                [(-0.124, 0.226), (-0.221, 0.556), (0.057, 0.274)],
                0.211 * s,
                0.013 * s,
                BONE,
            )
            self.scale(
                [(-0.09, 0.237), (-0.185, 0.459), (0.016, 0.264)],
                0.226 * s,
                0.004 * s,
                INK,
            )
            self.scale(
                [
                    (-0.297, 0.194),
                    (-0.09, 0.28),
                    (0.244, 0.252),
                    (0.389, 0.091),
                    (0.264, 0.101),
                    (-0.06, 0.19),
                ],
                s * 0.214,
                0.031 * s,
                BONE,
            )
            self.scale(
                [
                    (-0.238, 0.111),
                    (0.154, 0.025),
                    (0.332, 0.038),
                    (0.116, -0.117),
                    (-0.22, -0.207),
                    (-0.104, -0.011),
                ],
                s * 0.213,
                0.044 * s,
                BONE,
            )
            self.scale(
                [(0.035, 0.16), (0.295, 0.1), (0.24, 0.035), (0.099, 0.054)],
                s * 0.229,
                0.02 * s,
                RUBY,
            )
            self.scale(
                [(0.09, 0.129), (0.31, 0.095), (0.19, 0.079)],
                s * 0.251,
                0.004 * s,
                CORE,
            )
            self.tube((0.66, -0.074, s * 0.133), (0.78, -0.052, s * 0.109), 0.018, INK)
            for i in range(8):
                x = 0.235 + i * 0.064
                y = -0.076 - x * 0.088
                self.tube(
                    (x, y, 0.106 * s),
                    (x - 0.033, y - (0.164 if i == 6 else 0.074), 0.109 * s),
                    0.033,
                    EDGE,
                    0.002,
                    6,
                )
            self.pivot(-0.082, -0.024, s * 0.244, 0.075)
        self.part = JAW
        self.shell(
            [
                (-0.086, 0.014, 0.068, 0.115),
                (0.103, -0.074, 0.068, 0.173),
                (0.316, -0.11, 0.055, 0.099),
                (0.72, -0.119, 0.037, 0.108),
            ],
            IRON,
            8,
        )
        for s in [-1, 1]:
            self.scale(
                [
                    (0.047, -0.058),
                    (0.279, -0.114),
                    (0.704, -0.119),
                    (0.598, -0.18),
                    (0.163, -0.188),
                ],
                s * 0.117,
                0.026 * s,
                BONE,
            )
            for i in range(6):
                x = 0.21 + i * 0.083
                self.tube(
                    (x, -0.098, 0.092 * s),
                    (x - 0.028, -0.098 + (0.126 if i == 5 else 0.077), 0.096 * s),
                    0.029,
                    BONE,
                    0.003,
                    5,
                )
        for i in range(7):
            self.part = TAIL + i
            rad = 0.098 - 0.0098 * i
            self.tube(
                (0, 0, 0), (-0.246, 0, 0), rad, IRON if i % 3 == 0 else BONE, rad * 0.61
            )
            self.tube((-0.053, 0, 0), (-0.077, 0, 0), rad * 1.1, RUBY)
            self.tube((-0.031, 0.042, 0), (-0.304, 0.112, 0), rad * 0.68, INK, 0.006, 5)
        for leg in range(4):
            front = leg < 2
            s = (-1) ** leg
            for j, length in enumerate(
                [0.646 if front else 0.712, 0.579 if front else 0.623, 0.34]
            ):
                self.part = LEGS + leg * 4 + j
                r = [0.159, 0.087, 0.056][j]
                self.tube((0, 0.028, 0), (0, -length, 0), r, IRON, r * 0.41)
                self.tube(
                    (-0.76 * r, -0.023, 0.58 * r * s),
                    (-0.65 * r, -length + 0.025, 0.44 * r * s),
                    0.027,
                    BRASS,
                    0.014,
                )
                self.tube(
                    (0.58 * r, -0.052, r * 0.85 * s),
                    (0.58 * r, -length + 0.061, r * 0.72 * s),
                    0.016,
                    RUBY,
                )
                self.scale(
                    [
                        (-r, 0.088),
                        (r * 0.63, 0.04),
                        (r * 1.2, -length * 0.39),
                        (0.18 * r, -length + 0.03),
                        (-r * 0.64, -length * 0.52),
                    ],
                    s * r,
                    0.027 * s,
                    BONE,
                )
                self.pivot(0, 0, s * r, r * 0.91)
                if not j:
                    self.scale(
                        [
                            (-0.182, 0.028),
                            (-0.107, 0.238),
                            (0.13, 0.144),
                            (0.256, -0.113),
                            (0.138, -0.304),
                        ],
                        0.184 * s,
                        0.042 * s,
                        EDGE,
                    )
                    self.pivot(0.017, 0.0, s * 0.218, 0.108)
            self.part += 1
            self.shell(
                [
                    (-0.087, 0, 0.032, 0.053),
                    (0.056, -0.042, 0.068, 0.097),
                    (0.185, -0.068, 0.044, 0.08),
                ],
                IRON,
            )
            for i in [-1, 0, 1]:
                self.tube(
                    (0.098, -0.046, 0.048 * i),
                    (0.264 - 0.026 * abs(i), -0.106, 0.057 * i),
                    0.041,
                    EDGE,
                    0.006,
                    5,
                )
        return np.asarray(self.rows, dtype="f4")
