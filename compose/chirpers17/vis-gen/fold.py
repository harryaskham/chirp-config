"""Gravity Knife: a swallow folded from indigo paper. +X nose; Y up; Z near wing."""

from math import cos, pi, sin

import numpy as np


class Paper:
    def __init__(self):
        self.paper = []
        self.side = 0
        self.spine = None

    def tri(self, ink, *pts):
        p = np.array(pts, dtype="f4")
        for i in range(1, len(p) - 1):
            vertices = p[[0, i, i + 1]]
            shaft = np.zeros_like(vertices)
            if self.spine is not None:
                root, axis = self.spine
                # Store normalized distance along the folded spine, and the
                # height and lateral offsets. The detached blades keep their relief.
                v = vertices - root
                shaft[:, 0] = v[:, [0, 2]] @ axis / (axis @ axis)
                shaft[:, 1] = v[:, 1]
                shaft[:, 2] = (
                    v[:, [0, 2]] @ np.array([-axis[1], axis[0]]) / np.linalg.norm(axis)
                )
            self.paper.append(
                np.column_stack(
                    [vertices, np.eye(3), np.tile([ink, self.side], (3, 1)), shaft]
                )
            )

    def face(self):
        s = self.side
        back = (-0.47, 0.04, 0.0)
        chest = (0.13, -0.173, 0)
        brow = (0.267, 0.196, 0.0)
        keel = (0.412, -0.038, 0.0)
        cheek = (0.325, 0.041, s * 0.134)
        root = (0.018, 0.109, 0.191 * s)
        rump = (-0.397, -0.042, 0.067 * s)
        self.tri(1, brow, root, back)
        self.tri(0, back, root, rump)
        self.tri(2, rump, root, chest)
        self.tri(4, chest, root, cheek)
        self.tri(0, root, brow, cheek)
        self.tri(3, chest, cheek, keel)
        self.tri(1, cheek, brow, (0.446, 0.11, 0), keel)
        self.tri(0, keel, (0.447, 0.113, 0.0), (0.576, 0.041, 0))
        self.tri(5, cheek, (0.463, 0.075, 0), (0.58, 0.04, 0))
        # The warm eye is a hole in a second dark facet, not paint on the screen.
        for pen, r, depth in [(0, 0.049, 0.151), (4, 0.022, 0.154), (5, 0.009, 0.157)]:
            self.tri(
                pen,
                *[
                    (
                        0.337 + r * cos(t),
                        0.094 + 0.71 * r * sin(t),
                        s * (depth - 0.55 * r * cos(t)),
                    )
                    for t in np.arange(12) * pi / 6
                ],
            )
        self.tri(
            1,
            (-0.331, 0.013, 0.041 * s),
            (-0.427, 0.064, 0.133 * s),
            (-1.25, 0.13, 0.462 * s),
        )
        self.tri(
            0,
            (-0.331, 0.03, 0.041 * s),
            (-1.25, 0.13, 0.462 * s),
            (-0.747, 0.027, 0.052 * s),
        )
        self.tri(
            4,
            (-0.426, 0.07, 0.139 * s),
            (-0.775, 0.106, 0.294 * s),
            (-1.375, 0.16, 0.481 * s),
        )
        for i in range(4):
            self.tri(
                i % 2,
                (-0.34, 0.012, 0.087 * s),
                (-0.735 - 0.073 * i, 0.024, 0.031 * s * i),
                (-0.764 - 0.081 * i, 0.064, 0.031 * s * (i + 1)),
            )

    def wing(self):
        s = self.side
        leading = (0.217, 0.074, s * 0.114)
        wrist = (0.327, 0.119, s * 0.665)
        base = (-0.264, 0.015, s * 0.09)
        hinge = (-0.061, 0.201, s * 0.492)
        self.tri(0, leading, wrist, hinge)
        self.tri(2, leading, hinge, base)
        self.tri(1, base, hinge, (-0.538, 0.071, s * 0.793))
        for i in range(14):
            self.side = (s // 2) * (4 + i)
            f = i / 13
            # Bowed fan of primaries with a knife-like apex and a score down each spine.
            root = np.array(
                [0.274 - 0.58 * f, 0.102 + 0.092 * sin(pi * f), s * (0.583 - 0.475 * f)]
            )
            tip = np.array(
                [
                    0.028 - 1.14 * f + 0.38 * f * f,
                    0.14 + 0.055 * sin(f * 9.0),
                    s * (1.73 - 1.431 * f + 0.06 * sin(pi * f)),
                ]
            )
            if i == 0:
                tip += np.array([-0.043, 0.01, s * 0.141])
            span = tip - root
            self.spine = root, span[[0, 2]]
            perp = np.array([-0.073, -0.016, s * 0.053]) * (1.16 - f * 0.29)
            high = root + span * 0.421 + np.array([0, 0.072, 0])
            near = root + span * 0.44 + perp * 1.22
            far = root + span * 0.44 - perp
            self.tri(0 if i % 3 else 1, root, near, high)
            self.tri(2, high, near, tip)
            self.tri(1, root, high, far)
            self.tri(3 if i not in (1, 7) else 4, high, tip, far)
            self.tri(5, high, tip, high - perp * 0.067 + np.array([0, 0.002, 0]))
            self.tri(
                4 if i % 4 == 1 else 0,
                near,
                high,
                tip * 0.34 + high * 0.66 + np.array([0.0, 0.009, 0.0]),
            )
        self.spine = None
        self.side = s
        self.tri(5, leading, wrist, (0.278, 0.151, s * 0.641))
        self.tri(1, wrist, (0.073, 0.095, s * 1.69), (0.249, 0.099, s * 0.841))

    def build(self):
        for sign in [-1, 1]:
            self.side = sign
            self.face()
            self.side = sign * 2
            self.wing()
        # Paired streamers make the velocities visible when the view flips edge-on.
        for sign in [-1, 1]:
            self.side = sign * 3
            for i in range(81):
                a = i / 81
                b = (i + 1) / 81

                def point(t, k, sign=sign):
                    return (
                        -0.26 - t * 3.4,
                        -0.046 + k * (0.013 + 0.013 * t) * (1.0 - t * 0.7),
                        sign * (0.089 + 0.159 * t),
                    )

                self.tri(4, point(a, -1), point(b, -1), point(b, 1), point(a, 1))
        return np.concatenate(self.paper).astype("f4")
