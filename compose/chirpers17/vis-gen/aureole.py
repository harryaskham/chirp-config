"""The Last Machine: a ring of paired guillotines driven by the wire from Anvil."""

from math import cos, sin

import numpy as np
from capstan import TAU, Foundry, X, Y, Z, spin, unit


class Ore(Foundry):
    def rim(self):
        self.part = 1
        # Bore, flange and counter-rotating stator.
        for r, depth, z, material, d in [
            (3.31, 0.39, -0.26, 0, 0.41),
            (3.38, 0.083, 0.029, 1, 0.053),
            (3.13, 0.082, 0.083, 2, 0.034),
            (2.88, 0.107, -0.29, 3, 0.095),
            (2.76, 0.041, -0.32, 2, 0.047),
            (3.565, 0.084, -0.16, 1, 0.032),
            (3.69, 0.022, -0.27, 2, 0.026),
        ]:
            self.collar(z * Z, Z, r, depth, material, 216, bore=r - d)
        for j in range(120):
            a = j * TAU / 120
            line = spin(a) @ X
            self.bar(
                line * 3.35 + 0.061 * Z,
                (0.377 if j % 3 else 0.52, 0.097, 0.106),
                a,
                j % 3,
            )
            if j % 4 == 0:
                self.collar(line * 3.28 + 0.123 * Z, Z, 0.046, 0.087, 1, 6)
        # A cable carried through the whole ring: three strands are
        # displaced along the local radial and binormal in the vertex stage.
        self.part = 2
        a = np.linspace(0, TAU, 1441)
        for j in range(3):
            phi = 97 * a + TAU * j / 3
            r = 2.197 + 0.044 * np.cos(phi)
            path = np.column_stack(
                (r * np.cos(a), r * np.sin(a), 0.61 + 0.044 * np.sin(phi))
            )
            self.tube(path, 0.044, 3 if j == 1 else 1, j, 8)
        self.part = 3
        for j in range(66):
            a = TAU * j / 66
            arm = spin(a) @ X
            self.bar(
                arm * (2.64 + 0.053 * cos(6 * a)) - 0.56 * Z,
                (0.83 + 0.18 * sin(6 * a), 0.143, 0.15),
                a,
                0,
            )
            self.bar(
                arm * 2.309 - 0.451 * Z, (0.167, 0.081, 0.077), a, 2 if j % 11 else 4
            )
        self.collar(-0.66 * Z, Z, 2.654, 0.256, 1, 192, bore=2.54)

    def knife(self, j):
        self.part = 10 + j
        # Point the moving members along +X. The shader seats them on
        # their own radii in both colour and light space.
        self.bar(2.37 * X + 0.292 * Z, (1.18, 0.371, 0.25), 0, 0)
        for sign in (-1, 1):
            self.bar(2.49 * X + 0.46 * Z + sign * 0.169 * Y, (1.39, 0.043, 0.085), 0, 1)
        blade = np.array(
            [
                (1.38, 0.005, 0.38),
                (1.846, 0.217, 0.38),
                (2.56, 0.144, 0.38),
                (2.56, -0.144, 0.38),
                (1.846, -0.217, 0.38),
                (1.38, 0.005, 0.38),
            ]
        )
        middle = 1.987 * X + 0.38 * Z
        for k, (scale, z, h) in enumerate(
            [
                (0.8, -0.127, 0.0),
                (1.0, 0.0, 0.018),
                (0.895, 0.018, 0.097),
                (0.286, 0.097, 0.13),
            ]
        ):
            ring = middle + (blade - middle) * scale + z * Z
            top = middle + (blade - middle) * ([1.0, 0.895, 0.286, 0.001][k]) + h * Z
            for i in range(5):
                p = np.array([ring[i : i + 2], top[i : i + 2]])
                n = unit(np.cross(top[i] - ring[i], ring[i + 1] - ring[i]))
                self.grid(
                    p,
                    np.broadcast_to(n, p.shape),
                    [0, 1, 2 if i == 0 or i == 4 else 1, 3][k],
                    i,
                )
        self.collar(2.17 * X + 0.542 * Z, Z, 0.111, 0.068, 1, 24, bore=0.05)
        self.collar(2.17 * X + 0.541 * Z, Z, 0.047, 0.062, 4, 12)
        self.part = 30 + j
        # A reaction mass, twin rams, seventeen fins and the side conduit.
        self.bar(3.39 * X + 0.215 * Z, (0.68, 0.671, 0.63), 0, 0)
        self.collar(3.29 * X + 0.559 * Z, Z, 0.233, 0.14, 1, 28, bore=0.145)
        self.collar(3.29 * X + 0.615 * Z, Z, 0.129, 0.069, 3, 24)
        for s in (-1, 1):
            mount = 0.237 * s * Y + 0.326 * Z
            self.collar(3.947 * X + mount, X, 0.112, 1.11, 1, 12)
            self.collar(4.625 * X + mount, X, 0.162, 0.92, 0, 12)
            self.collar(4.227 * X + mount, X, 0.18, 0.066, 2, 12)
            self.collar(3.14 * X + mount + 0.235 * Z, Z, 0.06, 0.107, 1, 6)
            u = np.linspace(0, 1, 39)[:, None]
            self.tube(
                (3.47 + 1.68 * u) * X
                + s * (0.27 + 0.342 * np.sin(u * 3.14)) * Y
                + (0.363 + 0.17 * np.cos(6.28 * u)) * Z,
                0.034,
                1,
            )
        for i in range(17):
            self.bar(
                (3.83 + 0.097 * i) * X + 0.16 * Z,
                (0.044, 0.298, 0.413),
                0,
                2 if i % 4 == 0 else 0,
            )
        self.bar(5.92 * X + 0.16 * Z, (3.13, 0.23, 0.278), 0, 0)
        self.bar(5.58 * X + 0.313 * Z, (2.41, 0.057, 0.047), 0, 3)

    def hall(self):
        rng = np.random.default_rng(36010)
        self.part = 0
        for side in (-1, 1):
            for j in range(53):
                z = rng.uniform(-23, -3.21)
                x = side * rng.uniform(3.31, 13.58)
                h = rng.uniform(4.86, 18.0)
                r = rng.uniform(0.097, 0.44)
                y = -7.5 + 0.5 * h
                h += 8.0
                self.bar(x * X + y * Y + z * Z, (r * 2, h, r * 2), 0, 0)
                self.bar(
                    x * X + (y + 0.2) * Y + (z + r) * Z,
                    (r * 0.38, h * 0.92, r * 0.2),
                    0,
                    3 if j % 8 == 0 else 1,
                )
            for j in range(25):
                line = rng.uniform(2.52, 9.62) * side * X + rng.uniform(-4.7, 1.7) * Z
                self.bar(line + 3.0 * Y, (0.019, 15.0, 0.02), 0, 1)
                self.bar(line + rng.uniform(1.4, 4.7) * Y, (0.086, 0.51, 0.117), 0, 0)
        # Repeated arches give depth to the final run through the bore.
        for i in range(6):
            hub = -(4.3 + 3.67 * i) * Z
            self.collar(hub, Z, 3.627, 0.243, 0, 120, bore=3.48)
            self.collar(hub + 0.036 * Z, Z, 3.48, 0.097, 3, 96, bore=3.433)
            for j in range(24):
                a = TAU * j / 24
                self.bar(hub + 3.28 * (spin(a) @ X), (0.78, 0.11, 0.49), a, 0)

    def traveller(self):
        self.part = 5
        # Mantle with stitched flutes. Wind and lift deform it after assembly.
        t = np.linspace(0, 1, 25)[:, None]
        a = np.linspace(0, TAU, 53)[None, :]
        r = (
            0.064
            + 0.078 * t**4
            + 0.039 * np.sin(np.pi * t * 1.17)
            + 0.011 * t * np.cos(12 * a + 0.47 * np.sin(6 * t))
        )
        p = np.stack(
            (
                r * np.cos(a),
                0.184
                - 0.383 * t
                + t**6 * (0.019 * np.sin(6 * a + 1.0) + 0.047 * np.cos(a)),
                r * 0.64 * np.sin(a),
            ),
            axis=-1,
        )
        n = unit(np.cross(np.gradient(p, axis=1), np.gradient(p, axis=0)))
        self.grid(p, n, 5, 0.0)
        # Draw the cowl forward and down over the face, pin its seam behind.
        u = np.linspace(-np.pi / 2, np.pi / 2, 21)[:, None]
        r = 0.073 * np.cos(u) * (0.98 + 0.024 * np.cos(7 * a + u))
        q = np.stack(
            (
                r * np.cos(a) + 0.009 * np.sin(u),
                np.broadcast_to(0.241 + 0.093 * np.sin(u), r.shape),
                r * 1.22 * np.sin(a) + 0.021 * np.cos(u),
            ),
            axis=-1,
        )
        self.grid(q, unit(q - 0.241 * Y), 5, 1.0)
        self.lathe(
            0.188 * Y,
            Y,
            [(-0.071, 0.061), (-0.047, 0.089), (-0.015, 0.076), (0.019, 0.059)],
            5,
            24,
        )
        self.collar(0.265 * Y, Y, 0.08, 0.007, 6, 24)
        self.collar(0.173 * Y, Y, 0.093, 0.021, 4, 32)
        for s in (-1, 1):
            ankle = np.array([0.063 * s, -0.383 + 0.039 * s, 0.042 * s])
            self.tube(
                np.array(
                    [
                        [s * 0.048, -0.093, 0.0],
                        [s * 0.06, -0.175, 0.0],
                        [s * 0.043, -0.242, 0.051],
                        [s * 0.052, -0.263, 0.04],
                        ankle,
                    ]
                ),
                [0.048, 0.041, 0.032, 0.034, 0.023],
                5,
                s,
                16,
            )
            self.collar(ankle + 0.033 * Y, Y, 0.032, 0.081, 5, 12)
            self.bar(ankle - 0.013 * Y + 0.02 * Z, (0.049, 0.051, 0.109), 0.21 * s, 5)
            self.bar(ankle - 0.038 * Y + 0.023 * Z, (0.052, 0.01, 0.115), 0.21 * s, 6)
            cuff = np.array([-0.151, -0.054, 0.017] if s < 0 else [0.282, 0.19, 0.01])
            hand = cuff + ([0.0, -0.039, 0.0] if s < 0 else [0.027, 0.034, 0.0])
            elbow = np.array([-0.136, 0.024, 0.03] if s < 0 else [0.184, 0.044, 0.025])
            self.tube(
                np.array(
                    [
                        [0.039 * s, 0.109, 0.0],
                        [0.086 * s, 0.119, 0.0],
                        elbow,
                        elbow * 0.54 + cuff * 0.46,
                        cuff,
                        hand,
                    ]
                ),
                [0.041, 0.035, 0.03, 0.032, 0.02, 0.016],
                5,
                s,
                16,
            )
            self.collar(cuff, unit(hand - cuff), 0.026, 0.016, 6, 16)
            for i in range(4):
                root = hand + (i - 1.5) * X * 0.0067
                self.tube(
                    np.array(
                        [root, root + 0.011 * Y * s, root + 0.026 * Y * s + 0.005 * Z]
                    ),
                    [0.004, 0.0035, 0.002],
                    5,
                    s,
                    6,
                )
        self.bar(-0.159 * X - 0.133 * Y, (0.134, 0.096, 0.072), 0, 5)
        self.collar(-0.159 * X - 0.079 * Y, Z, 0.036, 0.027, 1, 12, bore=0.026)
        self.part = 6
        a = np.linspace(0, 1, 151)
        v = np.linspace(-1, 1, 9)[None, :]
        u = a[:, None]
        edge = 1.37 * u - 0.13 * u**6 * (1.0 - abs(v))
        q = np.stack(
            [
                edge,
                0.171 + 0.029 * np.sin(9 * u) + v * (0.026 - 0.009 * u),
                0.036 * u + 0.009 * np.sin(6 * v + 19 * u),
            ],
            axis=-1,
        )
        self.grid(
            q, unit(np.cross(np.gradient(q, axis=0), np.gradient(q, axis=1))), 7, 0.0
        )
        self.tube(q[:, 0, :], 0.0024, 4, 0.0, 5)

    def assemble(self):
        self.traveller()
        self.rim()
        for j in range(10):
            self.knife(j)
        self.hall()
        return np.concatenate(self.points).astype("f4"), np.concatenate(
            self.tris
        ).astype("u4")
