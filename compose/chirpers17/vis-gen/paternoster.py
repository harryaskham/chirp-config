"""A bank of five lifts. In the second room they are organ pipes."""

from math import cos, sin

import numpy as np
from aureole import Ore
from capstan import X, Y, Z, unit

PITCH = 1.182


class Works(Ore):
    def riders(self):
        master = Ore()
        master.traveller()
        body = np.concatenate(master.points)
        idx = np.concatenate(master.tris)
        for j in range(5):
            v = body.copy()
            silk = v[:, 7] == 6
            v[:, 7] = np.where(silk, 10 + j, 5 + j)
            v[silk, 0] *= 0.211
            v[silk, 1] = 0.17 + (v[silk, 1] - 0.17) * 0.72
            # Handed, but with the same battered case. Different heights,
            # postures and hat bands make it possible to follow one rider.
            hand = [-1, 1, 1, -1, 1][j]
            # A different angle of reach on each raised arm.
            take = (v[:, 0] > 0.126) & (v[:, 1] > -0.026) & ~silk
            bend = [-0.81, 0.43, 0.093, -0.36, 0.78][j]
            rot = np.array([[cos(bend), sin(bend)], [-sin(bend), cos(bend)]])
            hinge = [0.165, 0.048]
            v[take, :2] = (v[take, :2] - hinge) @ rot + hinge
            v[take, 3:5] = v[take, 3:5] @ rot
            v[:, [0, 3]] *= hand
            v[:, 1] = (v[:, 1] + 0.464) * [1.04, 0.927, 1.125, 0.99, 1.018][j] - 0.535
            v[:, 0] += (v[:, 1] + 0.48) * [0.091, -0.05, 0.0, 0.078, -0.11][j]
            self.points.append(v)
            self.tris.append(idx + self.offset)
            self.offset += len(v)
            self.part = 5 + j
            if j in (0, 3):
                at = ([0.063, 0, 0, 0.052, 0][j]) * X + [0.239, 0, 0, 0.205, 0][j] * Y
                self.collar(at, Y, 0.112, 0.012, 5, 24)
                self.collar(at + 0.042 * Y, Y, 0.078, 0.084, 5, 24)
                self.collar(at + 0.023 * Y, Y, 0.081, 0.013, 7, 24)
            if j == 4:
                self.collar(-0.174 * X + 0.09 * Y, Y, 0.006, 0.48, 5, 10)
                self.bar([-0.213, 0.284, 0.012], (0.092, 0.142, 0.026), -0.14, 7)

    def cabin(self, j):
        self.part = j
        # A fluted rear shell, open in front. Glass is a separate curved draw.
        a = np.linspace(-1.62, 1.62, 65)[None, :]
        y = np.linspace(-0.548, 0.54, 3)[:, None]
        r = 0.411 + 0.008 * np.cos(28 * a)
        shell = np.stack(np.broadcast_arrays(r * np.sin(a), y, -r * np.cos(a)), axis=-1)
        self.grid(shell, unit(shell - y[..., None] * Y), 9, j)
        for side in [-1, 1]:
            self.collar(0.56 * side * Y, Y, 0.427, 0.063, 0, 48)
            self.collar(0.526 * side * Y, Y, 0.435, 0.017, 1, 48)
            self.collar(0.612 * side * Y, Y, 0.366, 0.054, 1, 40)
            self.collar(0.654 * side * Y, Y, 0.293, 0.035, 2, 40)
            self.lathe(
                0.673 * side * Y,
                side * Y,
                [(0, 0.236), (0.041, 0.221), (0.103, 0.105), (0.121, 0.101)],
                1,
                36,
            )
            self.collar(0.596 * side * Y, Y, 0.402, 0.015, 4, 44)
            for x in [0.351, 0.397]:
                self.collar(side * x * X, Y, 0.014, 1.087, 1, 8)
            for q in range(13):
                angle = (q - 6) * 0.211
                p = 0.425 * (X * sin(angle) + Z * cos(angle))
                self.collar(p + 0.562 * Y * side, unit(p), 0.012, 0.021, 8, 6)
        for x in [-0.3, -0.21, 0, 0.21, 0.3]:
            self.collar(x * X - 0.237 * Z, Y, 0.014 if x else 0.026, 1.08, 3, 10)
        # Beaded lifting wire; the section outside the carriage scrolls with it.
        self.collar(0.944 * Y, Y, 0.048, 0.387, 12, 12)
        self.collar(2.78 * Y, Y, 0.019, 3.4, 12, 8)
        self.collar(-2.32 * Y, Y, 0.023, 3.1, 12, 8)
        self.collar(0.762 * Y + 0.14 * Z, Z, 0.135, 0.091, 0, 28)
        self.collar(0.762 * Y + 0.202 * Z, Z, 0.131, 0.046, 1, 32, bore=0.105)
        self.collar(0.762 * Y + 0.21 * Z, Z, 0.102, 0.041, 4, 32)
        for t in [-1, 1]:
            b = np.linspace(0, 1, 25)
            arc = (
                (t * (0.403 - 0.31 * b**1.8))[:, None] * X
                + (0.595 + 0.226 * b)[:, None] * Y
                + 0.048 * Z
            )
            self.tube(arc, 0.012, 1, sides=7)
        self.part = 15 + j
        for s in [-1, 1]:
            x = s * 0.468
            self.collar(x * X - 0.071 * Z, Y, 0.035, 8.1, 0, 10)
            self.collar(x * X - 0.035 * Z, Y, 0.009, 8.0, 8, 6)
        # Nested pipes recede into the shaft, each with its own mouth and heel.
        for i in range(-2, 3):
            at = i * 0.178 * X - 0.77 * Z
            self.collar(at, Y, 0.081, 7.4, 8, 12)
            for q in (-1, 1):
                height = q * (1.021 + 0.119 * abs(i) + 0.093 * abs(j - 2))
                self.collar(at + height * Y, Y, 0.086, 0.083, 0, 12)
                self.collar(at + (height + q * 0.048) * Y, Y, 0.088, 0.018, 1, 12)
                self.bar(at + height * Y + 0.074 * Z, (0.091, 0.043, 0.025), 0, 11)
        self.part = 26 + j
        for q in [-1, 1]:
            self.collar(2.42 * Y * q - 0.322 * Z, Y, 0.278, 1.94, 0, 26)
            self.collar(1.49 * Y * q - 0.322 * Z, Y, 0.302, 0.066, 1, 24)
            self.collar(1.41 * Y * q - 0.322 * Z, Y, 0.238, 0.101, 3, 24)
        self.part = 31 + j
        self.collar(2.314 * Y - 0.56 * Z, Y, 0.112, 3.6, 10, 24)

    def separator(self, j):
        self.part = 20 + j
        self.bar([0, 0, -0.333], (0.17, 9, 0.285), 0, 0)
        for s in [-1, 1]:
            self.bar([s * 0.062, 0, -0.175], (0.019, 9, 0.021), 0, 1)
            self.bar([0, 2.87 * s, -0.096], (0.083, 4, 0.156), 0, 8)
            for i in range(3):
                a = np.linspace(0, 1.21, 27)
                spine = np.stack(
                    [
                        s * (0.43 + 0.03 * i) * (1 - np.cos(a)),
                        0.77 + 0.07 * i + 0.55 * np.sin(a),
                        np.full(len(a), -0.178),
                    ],
                    axis=1,
                )
                self.tube(spine, 0.013, 1 if i != 1 else 3, sides=6)
        self.collar(-0.125 * Z, Z, 0.115, 0.134, 1, 24)
        self.collar(-0.041 * Z, Z, 0.079, 0.038, 11, 20)
        for q in [-1, 1]:
            for n in range(7):
                self.bar(
                    [0, q * (0.198 + 0.1 * n), -0.149],
                    (0.06 - 0.003 * n, 0.024, 0.06),
                    q * 0.37,
                    2,
                )

    def hall(self):
        self.part = 36
        for i in range(5):
            at = -(1.3 + i * 1.38) * Z
            for s in [-1, 1]:
                self.bar(at + 3.34 * s * X, (0.27, 9, 0.52), 0, 0)
                self.bar(at + 3.16 * s * X, (0.042, 9, 0.06), 0, 3)
                for k in range(3):
                    self.bar(
                        at + Y * s * (1.96 + 0.181 * k),
                        (8, 0.129, 0.24),
                        0,
                        8 if k != 1 else 0,
                    )
                for j in range(15):
                    self.bar(
                        at + Y * s * 1.831 + (j - 7) * X * 0.45,
                        (0.133, 0.117, 0.29),
                        0,
                        11,
                    )
            for j in range(3):
                a = np.linspace(0, np.pi, 71)
                arc = at + np.column_stack(
                    [
                        (3.3 - j * 0.065) * np.cos(a),
                        1.07 + (1.67 - j * 0.06) * np.sin(a),
                        0 * a,
                    ]
                )
                self.tube(arc, 0.028, 1 if j == 1 else 0)
        for side in [-1, 1]:
            for i in range(5):
                x = 3.318 + 0.143 * i
                a = np.linspace(0, np.pi / 2, 21)
                pipe = np.vstack(
                    [
                        np.array([[x, -3, 0]]),
                        np.stack(
                            [
                                x + 0.57 * (1 - np.cos(a)),
                                0.5 - 0.104 * i + 0.57 * np.sin(a),
                                0 * a,
                            ],
                            axis=1,
                        ),
                        np.array([[6, 1.07 - 0.104 * i, 0]]),
                    ]
                )
                self.tube(pipe * np.array([side, 1, 1]), 0.061, 8, sides=10)

    def bank(self):
        self.riders()
        for j in range(5):
            self.cabin(j)
        for j in range(6):
            self.separator(j)
        self.hall()
        return self.finish()

    def windows(self):
        for j in range(5):
            self.part = j
            a = np.linspace(-1.41, 1.41, 69)[None, :]
            y = np.linspace(-0.527, 0.527, 17)[:, None]
            r = 0.393 - 0.027 * y**4
            p = np.stack(np.broadcast_arrays(r * np.sin(a), y, r * np.cos(a)), axis=-1)
            self.grid(p, unit(p - y[..., None] * Y), 13, j)
        return self.finish()

    def finish(self):
        return np.concatenate(self.points).astype("f4"), np.concatenate(
            self.tris
        ).astype("u4")
