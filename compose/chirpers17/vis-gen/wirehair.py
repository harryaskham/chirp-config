"""A ceremonial sighthound. All dimensions are in the hinge's coordinate system."""

import numpy as np
from capstan import TAU, Foundry, X, Z, unit
from scipy.interpolate import PchipInterpolator

SEED = 30727
EYE = np.array([0.506, 0.228, 0.552])


def spline(points, count):
    return PchipInterpolator(np.linspace(0, 1, len(points)), points)(
        np.linspace(0, 1, count)
    )


def signpow(v, p):
    return np.sign(v) * abs(v) ** p


class Dog(Foundry):
    def patch(self, p, material, seed=0.0, flip=1):
        n = unit(flip * np.cross(np.gradient(p, axis=1), np.gradient(p, axis=0)))
        self.grid(p, n, material, seed)

    def oval(self, c, r, m, seed=0.0, angle=0.0, count=14, sides=24):
        u = np.linspace(-1.569, 1.569, count)[:, None]
        v = np.linspace(0, TAU, sides + 1)[None, :]
        x = r[0] * np.cos(u) * np.cos(v)
        y = r[1] * np.sin(u) + v * 0
        z = r[2] * np.cos(u) * np.sin(v)
        a, b = np.cos(angle), np.sin(angle)
        self.patch(
            c + np.stack((x * a - y * b, y * a + x * b, z), axis=-1), m, seed, -1
        )

    def carve(
        self, profile, material, seed=0.0, flute=0.0, rows=63, sides=84, offset=0.0
    ):
        z, y, w, h, ex = spline(profile, rows).T
        a = np.linspace(0, TAU, sides + 1)
        x = signpow(np.cos(a), ex[:, None]) * w[:, None]
        v = signpow(np.sin(a), ex[:, None]) * h[:, None]
        rake = (
            flute
            * np.cos(17 * a + 4 * z[:, None])
            * np.sin(np.linspace(0, np.pi, rows))[:, None]
        )
        p = np.stack(
            (
                x * (1.0 + rake) + offset,
                y[:, None] + v * (1 + rake),
                z[:, None] + 0 * x,
            ),
            axis=-1,
        )
        self.patch(p, material, seed)

    def head(self):
        self.part = 0
        # Taper the zygomatic arch before the bridge of the nose. Broad plane
        # under the lower eyelid, flat undersurface along the tooth row.
        self.carve(
            [
                (-0.94, 0.00, 0.102, 0.12, 1.0),
                (-0.73, 0.099, 0.54, 0.55, 1.0),
                (-0.39, 0.134, 0.738, 0.719, 0.88),
                (-0.04, 0.125, 0.767, 0.692, 0.84),
                (0.246, 0.122, 0.702, 0.616, 0.82),
                (0.485, 0.064, 0.542, 0.496, 0.84),
                (0.62, -0.014, 0.434, 0.354, 0.84),
                (0.79, -0.055, 0.354, 0.253, 0.72),
                (1.18, -0.058, 0.312, 0.217, 0.7),
                (1.45, -0.069, 0.286, 0.202, 0.65),
                (1.61, -0.093, 0.245, 0.168, 0.77),
                (1.688, -0.11, 0.032, 0.034, 0.99),
            ],
            1,
            flute=0.005,
            rows=104,
            sides=104,
        )
        self.carve(
            [
                (0.39, 0.492, 0.14, 0.023, 0.9),
                (0.49, 0.366, 0.173, 0.104, 0.82),
                (0.63, 0.224, 0.21, 0.114, 0.8),
                (0.91, 0.17, 0.153, 0.064, 0.73),
                (1.19, 0.134, 0.16, 0.047, 0.66),
                (1.52, 0.098, 0.171, 0.027, 0.61),
            ],
            2,
            flute=0.02,
            rows=33,
            sides=48,
        )
        self.carve(
            [
                (1.386, 0.108, 0.079, 0.042, 0.74),
                (1.47, 0.108, 0.261, 0.146, 0.77),
                (1.6, 0.078, 0.285, 0.147, 0.77),
                (1.725, 0.041, 0.21, 0.085, 0.82),
                (1.758, 0.059, 0.018, 0.014, 0.72),
            ],
            3,
            rows=36,
            sides=64,
        )
        self.tube(
            np.array(
                [
                    [0.0, 0.097, 1.753],
                    [0.0, 0.028, 1.746],
                    [0.0, -0.141, 1.68],
                    [0.0, -0.24, 1.61],
                ]
            ),
            0.009,
            0,
        )
        for s in [-1, 1]:
            self.oval([0.145 * s, 0.062, 1.704], [0.078, 0.046, 0.034], 0, s, 0.4 * s)
            self.oval([0.202 * s, 0.095, 1.687], [0.065, 0.021, 0.019], 4, s, 0.44 * s)
            self.oval([0.226 * s, -0.155, 1.37], [0.126, 0.126, 0.294], 1, s)
            self.tube(
                spline(
                    [
                        [0.283 * s, -0.21, 1.55],
                        [0.319 * s, -0.203, 1.4],
                        [0.317 * s, -0.172, 1.19],
                        [0.351 * s, -0.173, 0.89],
                        [0.43 * s, -0.199, 0.674],
                        [0.63 * s, -0.117, 0.376],
                    ],
                    40,
                ),
                0.022,
                0,
            )
            self.tube(
                spline(
                    [
                        [0.671 * s, -0.041, 0.33],
                        [0.731 * s, -0.179, 0.191],
                        [0.759 * s, -0.058, -0.04],
                        [0.736 * s, 0.148, -0.186],
                    ],
                    25,
                ),
                np.linspace(0.027, 0.069, 25),
                2,
                s,
                12,
            )
            self.face(s)
            self.ear(s)
        self.oval([0.0, -0.354, 0.612], [0.339, 0.104, 0.74], 0)
        self.oval([0.0, -0.194, 0.134], [0.692, 0.379, 0.585], 0)
        self.carve(
            [
                (-1.62, -1.48, 0.55, 0.065, 0.76),
                (-1.34, -1.33, 0.97, 0.76, 0.81),
                (-0.86, -1.04, 0.94, 0.861, 0.97),
                (-0.32, -0.79, 0.73, 0.736, 1.0),
                (0.08, -0.75, 0.54, 0.476, 1.0),
                (0.26, -0.51, 0.154, 0.146, 1.0),
            ],
            5,
            rows=27,
            sides=48,
        )

    def face(self, s):
        c = EYE * [s, 1, 1]
        self.oval(c - [0, 0, 0.104], [0.246, 0.174, 0.142], 0, s, 0.347 * s)
        # The glass eye sits in a black almond, not a hinged spherical bead.
        u = np.linspace(-1, 1, 51)[None, :]
        v = np.linspace(-1, 1, 21)[:, None]
        for part, scale in [(0, 1.16), (6, 1.0)]:
            x = 0.184 * u * scale + v * 0
            y = 0.096 * scale * (1.0 - 0.864 * u * u) * v + 0.074 * u
            z = (
                0.083 * (1.0 - u * u) * (1.0 - 0.72 * v * v)
                - 0.35 * x
                + 0.008
                - 0.025 * (part == 0)
            )
            self.patch(c + np.stack([s * x, y, z], axis=-1), part, s, s)
        for side in [-1, 1]:
            p = np.linspace(-1, 1, 41)
            path = c + np.stack(
                [
                    s * 0.201 * p,
                    0.079 * p + side * 0.12 * (1.0 - 0.89 * p * p),
                    0.019 - 0.085 * p - 0.021 * p * p,
                ],
                axis=-1,
            )
            self.tube(
                path,
                0.009 + (0.032 if side > 0 else 0.014) * (1 - p * p),
                2 if side > 0 else 0,
                s,
                10,
            )
        for i in range(3):
            tip = 0.841 + 0.146 * i
            path = spline(
                [
                    [0.308 * s, 0.227, 0.641],
                    [0.457 * s, 0.381, 0.587],
                    [0.621 * s, 0.448 + 0.061 * i, 0.45],
                    [tip * s, 0.606 + 0.044 * i, 0.132 - 0.17 * i],
                ],
                32,
            )
            self.tube(
                path,
                0.003 + np.sin(np.linspace(0, np.pi, 32)) ** 0.9 * (0.116 - 0.024 * i),
                1 if i < 2 else 2,
                s,
                14,
            )
        for i in range(4):
            path = spline(
                [
                    [0.402 * s, 0.074 - 0.019 * i, 0.596],
                    [0.59 * s, 0.02 - 0.065 * i, 0.498 - 0.035 * i],
                    [0.757 * s, 0.087 - 0.092 * i, 0.21],
                    [s * (0.974 + 0.053 * i), 0.117 - 0.127 * i, -0.288],
                ],
                32,
            )
            self.tube(
                path,
                0.006 + np.sin(np.linspace(0, np.pi, 32)) * 0.062,
                1 if i % 2 == 0 else 2,
                s,
                10,
            )
        # Hinge drum, enamel washers and wire hooks.
        for r, x, d, m, b in [
            (0.224, 0.742, 0.14, 4, 0.0),
            (0.199, 0.841, 0.091, 2, 0.09),
            (0.153, 0.905, 0.021, 0, 0.0),
            (0.129, 0.92, 0.042, 8, 0.0),
            (0.076, 0.95, 0.016, 4, 0.0),
        ]:
            self.collar([s * x, -0.221, 0.076], s * X, r, d, m, 32, s, bore=b)
        for j in range(9):
            a = j * TAU / 9
            self.collar(
                [s * 0.897, -0.221 + 0.174 * np.cos(a), 0.076 + 0.174 * np.sin(a)],
                s * X,
                0.018,
                0.025,
                4,
                6,
                s,
            )

    def ear(self, s):
        self.part = 2 if s < 0 else 3
        y = np.linspace(0, 0.992, 41)[:, None]
        x = np.linspace(-1, 1, 21)[None, :]
        w = (0.267 + 0.141 * np.sin(y * 3.99)) * (1.0 - y) ** 0.657
        r = x * w
        p = np.stack(
            [
                s * (0.52 + 0.47 * y + r),
                0.399 + 0.988 * y - 0.116 * x * (1.0 - y),
                -0.145 - 0.054 * y + 0.212 * x * x * (1 - y) - 0.132 * y**4,
            ],
            axis=-1,
        )
        self.patch(p, 5, s, s)
        self.patch(p - 0.073 * (1.0 - y[:, :, None]) * Z, 1, s, -s)
        for k in [0, -1]:
            self.tube(p[:, k], np.linspace(0.072, 0.003, len(y)), 1, s, 10)
        for j in range(3, 20, 3):
            self.tube(
                p[:26, j] + 0.011 * Z,
                np.linspace(0.016, 0.001, 26),
                2 if j in (3, 18) else 0,
                s,
                6,
            )
        self.part = 0

    def jaw(self):
        self.part = 1
        self.carve(
            [
                (0.034, -0.238, 0.35, 0.112, 0.84),
                (0.208, -0.278, 0.537, 0.184, 0.73),
                (0.471, -0.401, 0.446, 0.173, 0.86),
                (0.711, -0.489, 0.312, 0.131, 0.66),
                (1.031, -0.522, 0.244, 0.102, 0.66),
                (1.431, -0.489, 0.207, 0.107, 0.83),
                (1.574, -0.46, 0.06, 0.051, 0.9),
                (1.591, -0.46, 0.001, 0.001, 0.95),
            ],
            1,
            flute=0.021,
            rows=38,
            sides=48,
        )
        for side in [-1, 1]:
            for j in range(3):
                x = side * (0.035 + 0.058 * j)
                self.tube(
                    np.array(
                        [
                            [x, -0.457, 1.542 - j * 0.025],
                            [x, -0.388, 1.572 - j * 0.024],
                            [x, -0.329, 1.57 - j * 0.024],
                        ]
                    ),
                    np.array([0.031, 0.026, 0.012]),
                    9,
                    1,
                    9,
                )
        self.oval([0.0, -0.413, 1.024], [0.194, 0.045, 0.441], 7)
        for s in [-1, 1]:
            guide = spline(
                [
                    [0.169 * s, -0.49, 1.411],
                    [0.258 * s, -0.532, 1.018],
                    [0.39 * s, -0.447, 0.61],
                    [0.511 * s, -0.361, 0.28],
                    [0.746 * s, -0.213, 0.06],
                ],
                30,
            )
            self.tube(guide, 0.028, 2, s, 10)
        for bottom in [0, 1]:
            self.part = bottom
            for s in [-1, 1]:
                for i in range(11):
                    fang = i == (7 if bottom else 8)
                    z = 0.47 + i * 0.111 - bottom * 0.02
                    x = (
                        0.233
                        + 0.20 * (1 - i / 11) ** 3
                        + 0.057 * fang
                        - 0.06 * max(0, i - 8)
                        - bottom * 0.081
                    )
                    y = (-0.242 if not bottom else -0.424) + 0.024 * np.cos(i * 0.64)
                    length = (0.358 if fang else 0.129 + 0.039 * np.sin(i * 4.1)) * (
                        1.0 - 0.315 * bottom
                    )
                    thick = 0.032 + 0.031 * fang
                    u = np.linspace(0, 1, 13)
                    curve = np.stack(
                        [
                            s * (x + 0.038 * u**1.5),
                            y + length * u * (2 * bottom - 1),
                            z + 0.048 * u - (0.116 if fang else 0.08) * u * u,
                        ],
                        axis=-1,
                    )
                    self.tube(curve, 0.0019 + thick * (1.0 - u**1.4), 9, i, 10)
        self.part = 0

    def harness(self):
        # Barrel reaching into the lower black. Overlapping rows of burnished
        # lamellae on the nape. Displace the upper row with the swallowing motion.
        self.part = 7
        y = np.linspace(0.0, 1.0, 24)[:, None]
        a = np.linspace(0, TAU, 61)[None, :]
        r = 0.71 + 0.75 * y + 0.046 * np.sin(6.0 * a)
        self.patch(
            np.stack(
                [
                    r * np.sin(a),
                    -0.55 - 2.72 * y + 0 * a,
                    -0.69 - 0.17 * y + 0.83 * r * np.cos(a),
                ],
                axis=-1,
            ),
            5,
            -1.0,
            -1,
        )
        for j in range(6):
            for l in range(23):
                theta = (l - 11 + 0.5 * (j % 2)) * 0.179
                radius = 0.85 + 0.131 * j
                u = np.linspace(0, 1, 10)[:, None]
                v = np.linspace(-1, 1, 8)[None, :]
                p = theta + (0.132 - 0.116 * u**3) * v + 0.16 * u * np.sin(theta)
                length = 0.769 + 0.104 * np.cos(11 * theta + 1.83 * j)
                r = (
                    radius
                    + u * 0.293
                    + 0.097 * (1.0 - abs(v))
                    + 0.076 * np.sin(np.pi * u)
                )
                row = np.stack(
                    [
                        r * np.sin(p),
                        -0.371
                        - 0.292 * j
                        - length * u
                        + 0.143 * np.cos(2 * theta)
                        + 0.038 * v * v,
                        -0.71 + r * 0.853 * np.cos(p),
                    ],
                    axis=-1,
                )
                self.patch(row, 10, float(j * 23 + l), -1)
                self.tube(
                    row[:, 0],
                    np.linspace(0.012, 0.003, 10),
                    2 if j == 1 else 4,
                    sides=5,
                )
                if j < 3:
                    self.tube(
                        (row[:, 3] + row[:, 4]) * 0.5,
                        np.linspace(0.009, 0.003, 10),
                        8 if j == 0 else 2,
                        sides=5,
                    )
        for j, r in enumerate([1.0, 1.036, 1.071]):
            a = np.linspace(0, TAU, 126)
            path = np.stack(
                [
                    r * np.sin(a),
                    -1.127 - 0.068 * j + 0.263 * np.sin(a) ** 2,
                    -0.674 + 0.86 * r * np.cos(a),
                ],
                axis=-1,
            )
            self.tube(path, 0.027 if j != 1 else 0.041, 2 if j != 1 else 0, sides=10)
        self.collar([0, -1.21, 0.29], Z, 0.206, 0.106, 2, 36, bore=0.138)
        self.collar([0, -1.21, 0.298], Z, 0.142, 0.107, 8, 36)
        for side in (-1, 1):
            # Braided cords between upper and lower hooks, not rigid fangs.
            self.part = 8
            for j in range(6):
                u = np.linspace(0, 1, 17)
                z = 0.49 + 0.047 * j
                path = np.stack(
                    [
                        side * (0.381 - 0.017 * j + 0.008 * np.sin(TAU * u * 2.0)),
                        -0.192 - u * 0.314,
                        z - 0.056 * np.sin(u * np.pi),
                    ],
                    axis=-1,
                )
                self.tube(path, 0.007 if j % 2 else 0.011, 4 if j != 3 else 8, j, 6)
        self.part = 0
        for s in [-1, 1]:
            # Bronze staples follow the bridge below the flame-shaped brows.
            for j in range(6):
                z = 0.754 + 0.114 * j
                x = (0.362 - 0.0085 * j) * s
                self.collar([x, -0.079, z], X * s, 0.037 - 0.002 * j, 0.047, 0, 14)
                self.collar([x + s * 0.024, -0.079, z], X * s, 0.021, 0.021, 2, 10)
            p = spline(
                [
                    [s * 0.023, 0.779, -0.029],
                    [s * 0.119, 0.752, 0.19],
                    [s * 0.177, 0.576, 0.414],
                    [s * 0.166, 0.372, 0.546],
                    [s * 0.116, 0.271, 0.663],
                    [s * 0.071, 0.222, 0.776],
                ],
                51,
            )
            self.tube(p, np.linspace(0.017, 0.005, 51), 2, s, 8)
        self.collar([0, 0.573, 0.486], Z, 0.091, 0.054, 2, 26, bore=0.058)
        self.oval([0, 0.574, 0.52], [0.061, 0.057, 0.029], 8)

    def coat(self):
        rng = np.random.default_rng(SEED)
        # Tapered blade ribbons hugging the cheeks, sweeping off the neck.
        count = 11940
        t = rng.uniform(-0.84, 1.34, count)
        v = rng.uniform(-0.42, 1.07, count)
        s = rng.choice([-1.0, 1.0], count)
        x = (0.725 - 0.091 * v) * np.cos(t)
        y = (0.81 + 0.21 * v) * np.sin(t) - 0.32 * v
        z = -v * 0.97 - 0.109
        root = np.stack([x * s, y, z], axis=-1)
        length = rng.uniform(0.074, 0.52, count) * (1.0 + 0.69 * v)
        f = rng.normal(0.0, 0.162, (count, 3))
        along = unit(
            np.stack([s * 0.67, np.sin(t) * 0.77 - 0.35, -0.79 + 0 * t], axis=-1) + f
        )
        across = unit(
            np.cross(
                along,
                np.stack([x * s, 0.86 * np.sin(t), np.ones(count) * 0.31], axis=-1),
            )
        )
        width = rng.uniform(0.004, 0.032, count)
        width[:1500] *= 2.48
        q = np.array([0.0, 0.29, 0.61, 1.0])[None, :, None]
        bend = 0.33 * q * q * np.array([0.0, -0.87, -0.52])
        spine = (
            root[:, None, :] + (q * along[:, None, :] + bend) * length[:, None, None]
        )
        side = (1.0 - q**1.27) * width[:, None, None] * across[:, None, :]
        p = np.stack([spine - side, spine + side], axis=2)
        n = unit(np.cross(across, along))
        ids = rng.random(count)
        meta = np.stack([np.where(ids > 0.85, 1, 5), np.full(count, 4.0), ids], axis=-1)
        verts = np.concatenate(
            [
                p,
                np.broadcast_to(n[:, None, None, :], p.shape),
                np.broadcast_to(meta[:, None, None, :], p.shape),
            ],
            axis=-1,
        )
        self.points.append(verts.reshape(-1, 9))
        quads = (
            self.offset
            + np.arange(count)[:, None, None] * 8
            + np.array([0, 2, 4])[None, :, None]
            + np.array([0, 1, 2, 2, 1, 3])
        )
        self.tris.append(quads.ravel())
        self.offset += count * 8
        for s in [-1, 1]:
            for j in range(22):
                a = rng.uniform(1.03, 1.54)
                h = rng.uniform(-0.188, -0.072)
                p = spline(
                    [
                        [s * 0.307, h, a],
                        [s * 0.508, h + 0.056, a - 0.028],
                        [
                            s * rng.uniform(0.662, 1.069),
                            h + rng.uniform(-0.32, 0.22),
                            a - rng.uniform(0.23, 0.64),
                        ],
                    ],
                    13,
                )
                self.tube(p, np.linspace(0.005, 0.0004, 13), 4 if j % 4 else 1, s, 5)

    def chains(self):
        for s in [-1, 1]:
            self.part = 5 if s < 0 else 6
            for j in range(46):
                u = np.linspace(0.0, TAU, 23)
                p = np.stack(
                    [
                        s * (0.938 + j * 0.162 + 0.123 * np.cos(u) + 0.023 * np.sin(u)),
                        -0.211 - 0.084 * j - 0.056 * np.cos(u) + 0.061 * np.sin(u),
                        0.062
                        - 0.046 * j
                        - 0.032 * np.cos(u)
                        + 0.059 * (-1) ** j * np.sin(u),
                    ],
                    axis=-1,
                )
                self.tube(p, 0.022, 4 if j % 4 else 2, j, 7)

    def build(self):
        self.head()
        self.jaw()
        self.harness()
        self.coat()
        self.chains()
        return np.concatenate(self.points).astype("f4"), np.concatenate(
            self.tris
        ).astype("u4")
