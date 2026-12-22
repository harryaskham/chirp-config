"""The Minefield company. A faceted mirror helmet, flared manganese suit and glass heels.

One unit = one metre. +Y up, +Z downstage. The limbs are modelled along local -Y.
"""

from math import cos, sin, sqrt

import numpy as np
from casting import TAU, Mould, X, Y, Z, norm

PELVIS, CHEST, HEAD, LEFT, RIGHT, JOINTS = 0, 1, 2, 3, 9, 15
SUIT, MIRROR, STRIP, PEARL, GLASS, SOCKET, GLINT, SEQUIN, EBONY = range(9)


class Costume(Mould):
    def silk(self, profile, material, sides=16):
        # Noncircular sections, smooth along the warp. A forward offset shapes the sole and the lapel.
        r, y, d, z = np.array(profile).T
        theta = np.linspace(0, TAU, sides + 1)
        u = np.cos(theta)[None, :]
        v = np.sin(theta)[None, :]
        p = (
            r[:, None, None] * u[:, :, None] * X
            + y[:, None, None] * Y
            + (d[:, None] * v + z[:, None])[:, :, None] * Z
        )
        n = norm(
            np.cross(
                np.gradient(p, axis=0),
                -r[:, None, None] * v[:, :, None] * X
                + d[:, None, None] * u[:, :, None] * Z,
            )
        )
        self.grid(p, n, material)

    def joint(self, origin, r, material=SOCKET):
        self.turn(
            [(r * cos(t), r * sin(t)) for t in np.linspace(-1.55, 1.55, 7)],
            material,
            origin,
            sides=10,
        )

    def body(self):
        self.group = PELVIS
        self.silk(
            [
                (0.03, -0.096, 0.058, 0),
                (0.142, -0.064, 0.097, -0.006),
                (0.185, 0.015, 0.124, -0.004),
                (0.158, 0.084, 0.11, 0.0),
                (0.129, 0.151, 0.092, 0),
                (0.117, 0.194, 0.091, 0),
            ],
            SUIT,
        )
        for h in [0.072, 0.11, 0.148]:
            self.silk(
                [
                    (0.168 - h * 0.21, h, 0.124 - h * 0.15, 0.0),
                    (0.166 - h * 0.21, h + 0.018, 0.122 - h * 0.15, 0.0),
                ],
                MIRROR,
            )
        self.block(Y * 0.111 + Z * 0.119, X * 0.049, Y * 0.039, Z * 0.009, SOCKET)
        self.bead(Y * 0.111 + Z * 0.134, 0.022, 0.004, STRIP, 12, 4, Z)
        self.group = CHEST
        self.silk(
            [
                (0.115, -0.062, 0.089, 0),
                (0.124, 0.0, 0.087, 0),
                (0.141, 0.076, 0.102, 0.004),
                (0.185, 0.135, 0.123, 0.002),
                (0.199, 0.228, 0.132, 0.0),
                (0.176, 0.284, 0.119, -0.004),
                (0.115, 0.333, 0.093, 0.0),
                (0.06, 0.349, 0.063, 0.0),
            ],
            SEQUIN,
            20,
        )
        # A dark vee with piping; a spine of nine bright catches on the reverse.
        for s in [-1, 1]:
            a = s * 0.149 * X + Y * 0.307 + Z * 0.062
            b = s * 0.041 * X + Y * 0.09 + Z * 0.114
            self.pin(a, b, 0.023, EBONY, 0.007, 8)
            self.pin(a + Z * 0.015, b + Z * 0.012, 0.008, STRIP, 0.003, 6)
            self.block(
                s * X * 0.179 + Y * 0.255, X * 0.087, Y * 0.016, Z * 0.102, MIRROR
            )
            for j in range(4):
                base = s * X * (0.148 + j * 0.021) + Y * 0.26
                self.pin(
                    base - Z * 0.07,
                    base
                    + Y * (0.126 - j * 0.021)
                    + X * s * (0.062 + 0.02 * j)
                    - Z * 0.118,
                    0.021,
                    PEARL,
                    0.003,
                    6,
                )
        for j in range(7):
            self.block(
                Y * (j * 0.035 + 0.069) - Z * (0.112 + 0.021 * sin(j * 0.41)),
                X * 0.022,
                Y * 0.008,
                Z * 0.007,
                GLINT,
            )
        self.pin(Y * 0.25, Y * 0.438, 0.066, EBONY, 0.051, 14)
        for j in range(4):
            self.bead(
                Y * (0.316 + 0.023 * j),
                0.076 - 0.003 * j,
                0.008,
                PEARL if j < 3 else STRIP,
                16,
                4,
            )
        self.group = HEAD
        # A whole discotheque for a head. A ribbon of black glass is let into the sphere.
        self.turn(
            [
                (0.066, -0.16),
                (0.111, -0.121),
                (0.145, -0.083),
                (0.156, -0.043),
                (0.16, -0.003),
            ],
            MIRROR,
            sides=24,
        )
        self.turn(
            [
                (0.16, -0.001),
                (0.161, 0.025),
                (0.15, 0.081),
                (0.12, 0.118),
                (0.065, 0.152),
                (0.001, 0.163),
            ],
            MIRROR,
            sides=24,
        )
        self.turn([(0.154, -0.059), (0.166, -0.041), (0.169, -0.003)], GLASS, sides=28)
        self.turn(
            [(0.169, -0.001), (0.169, 0.014), (0.163, 0.036), (0.153, 0.057)],
            GLASS,
            sides=28,
        )
        for h in [-0.051, 0.034]:
            self.bead(Y * h, 0.161, 0.004, GLINT, 24, 4)
        self.joint(Y * 0.0, 0.105, EBONY)
        # Black optics in the core; the mask comes away from these in the second act.
        self.bead(Z * 0.104, 0.053, 0.003, GLINT, 28, 5, Z)
        self.bead(Z * 0.107, 0.026, 0.003, STRIP, 20, 5, Z)
        for s in [-1, 1]:
            self.pin(
                X * s * 0.003 + Z * 0.169 - Y * 0.005,
                X * s * 0.101 + Z * 0.139 - Y * 0.005,
                0.004,
                STRIP,
                0.002,
                8,
            )
            self.pin(X * s * 0.145, X * s * 0.184, 0.062, SOCKET, 0.042, 16)
            self.bead(s * X * 0.176, 0.048, 0.008, STRIP, 16, 5, X)
            self.bead(s * X * 0.186, 0.025, 0.007, PEARL, 12, 5, X)
            # Swept, tuning-fork aerials.
            self.pin(
                X * 0.146 * s + Y * 0.038,
                X * 0.205 * s + Y * 0.214 - Z * 0.18,
                0.027,
                PEARL,
                0.003,
                8,
            )
            self.pin(
                X * 0.146 * s + Y * 0.038,
                X * 0.186 * s + Y * 0.171 - Z * 0.042,
                0.012,
                STRIP,
                0.002,
                6,
            )

    def side(self, s):
        start = LEFT if s < 0 else RIGHT
        self.group = start
        self.joint(Y * 0.0, 0.085)
        self.silk(
            [
                (0.048, -0.345, 0.056, 0),
                (0.069, -0.23, 0.056, 0.003),
                (0.071, -0.149, 0.072, -0.006),
                (0.093, -0.061, 0.093, 0),
                (0.082, 0.031, 0.082, 0.0),
            ],
            SUIT,
            12,
        )
        self.pin(
            -Y * 0.085 + X * 0.082 * s,
            -Y * 0.275 + X * 0.066 * s,
            0.01,
            GLINT,
            0.006,
            6,
        )
        self.bead(-Y * 0.091, 0.09, 0.009, MIRROR, 14, 4)
        self.group = start + 1
        self.joint(0.0 * Y, 0.065)
        self.silk(
            [
                (0.042, -0.304, 0.046, 0),
                (0.046, -0.27, 0.041, 0),
                (0.077, -0.13, 0.063, -0.013),
                (0.07, -0.061, 0.067, 0),
                (0.052, 0.0, 0.051, 0),
            ],
            MIRROR,
            12,
        )
        for j in range(3):
            self.bead(
                -Y * (0.271 - 0.022 * j),
                0.056,
                0.009,
                STRIP if j == 1 else EBONY,
                16,
                5,
            )
        self.group = start + 2
        self.silk(
            [
                (0.047, -0.108, 0.022, 0),
                (0.056, -0.062, 0.032, 0),
                (0.032, 0.016, 0.029, 0.0),
            ],
            EBONY,
            10,
        )
        for j in range(5):
            x = (j - 2) * 0.023 * s
            a = X * x - Y * (0.069 if j == 0 else 0.101)
            b = (
                a
                + X * x * (0.81 if j == 0 else 0.39)
                - Y * (0.037 + 0.024 * cos(j - 2.0))
            )
            self.pin(a, b, 0.012, PEARL, 0.009, 7)
            self.pin(
                b, b + X * x * 0.37 - Y * 0.043 + Z * 0.014, 0.009, STRIP, 0.002, 6
            )
        self.group = start + 3
        self.joint(0.0 * Y, 0.087)
        self.silk(
            [
                (0.062, -0.452, 0.056, 0.0),
                (0.077, -0.345, 0.083, 0.0),
                (0.093, -0.197, 0.094, 0.011),
                (0.106, -0.116, 0.112, -0.003),
                (0.086, 0.008, 0.087, 0.0),
            ],
            SUIT,
            14,
        )
        self.pin(
            X * s * 0.1 - Y * 0.103, X * s * 0.073 - Y * 0.379, 0.008, PEARL, 0.003, 6
        )
        self.bead(-Y * 0.274, 0.093, 0.008, GLINT, 16, 4)
        self.group = start + 4
        self.joint(0.0 * Y, 0.074)
        self.silk(
            [
                (0.079, -0.451, 0.086, 0),
                (0.073, -0.422, 0.085, 0.0),
                (0.055, -0.312, 0.064, -0.009),
                (0.076, -0.161, 0.082, -0.014),
                (0.079, -0.091, 0.075, -0.006),
                (0.06, 0.0, 0.06, 0.0),
            ],
            SEQUIN,
            12,
        )
        self.pin(Y * -0.12 + Z * 0.073, Y * -0.429 + Z * 0.086, 0.007, STRIP, 0.003, 6)
        self.bead(-Y * 0.38, 0.078, 0.011, MIRROR, 14, 4)
        self.group = start + 5
        self.silk(
            [
                (0.004, -0.119, 0.004, 0.06),
                (0.071, -0.117, 0.156, 0.067),
                (0.084, -0.081, 0.167, 0.069),
                (0.077, -0.045, 0.16, 0.067),
                (0.069, 0.004, 0.1, 0.015),
                (0.064, 0.064, 0.071, -0.006),
            ],
            EBONY,
            16,
        )
        self.silk(
            [(0.082, -0.094, 0.169, 0.068), (0.086, -0.075, 0.17, 0.068)], STRIP, 16
        )
        self.silk(
            [(0.083, -0.072, 0.164, 0.071), (0.074, -0.044, 0.165, 0.069)], MIRROR, 16
        )

    def build(self):
        self.body()
        self.side(-1)
        self.side(1)
        return np.concatenate(self.xyz), np.concatenate(self.tris)


def spin(axis, t):
    a, b, c = norm(np.asarray(axis, dtype=float))
    k = np.array([[0.0, -c, b], [c, 0.0, -a], [-b, a, 0.0]])
    return np.eye(3) + sin(t) * k + (1.0 - cos(t)) * (k @ k)


def transform(point, frame):
    m = np.eye(4)
    m[:3, :3] = frame
    m[:3, 3] = point
    return m


def limb(a, b, forward):
    y = norm(a - b)
    x = norm(np.cross(y, forward))
    if np.dot(x, x) < 0.5:
        x = norm(np.cross(y, X if abs(y[0]) < 0.91 else Y))
    return transform(a, np.column_stack([x, y, np.cross(x, y)]))


def solve(root, end, pole, l1, l2):
    delta = end - root
    d = np.linalg.norm(delta)
    direction = delta / d if d > 1.0e-6 else -Y
    axis = pole - direction * np.dot(direction, pole)
    if np.linalg.norm(axis) < 1.0e-6:
        axis = np.cross(direction, X if abs(direction[0]) < 0.9 else Y)
    d = max(abs(l1 - l2) + 0.001, min(l1 + l2 - 0.001, d))
    first = (l1 * l1 - l2 * l2 + d * d) / (2.0 * d)
    joint = (
        root + first * direction + sqrt(max(0.0, l1 * l1 - first * first)) * norm(axis)
    )
    return joint, root + d * direction
