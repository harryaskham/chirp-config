from unittest import TestCase

import numpy as np
from nodes import LENGTH, STARTS, octahedron, partials, settle


class Nodes(TestCase):
    def test_metal(self):
        corners = octahedron().reshape(-1, 3, 6)
        self.assertEqual(len(corners), 8)
        points = corners[:, :, :3]
        normals = corners[:, :, 3:]
        np.testing.assert_array_equal(np.sum(points * normals, axis=2), np.ones((8, 3)))

    def test_nodes(self):
        w = np.zeros((LENGTH, 5), "f4")
        w[:, 0] = 0.7
        a = list(settle(w, 1024))
        b = list(settle(w, 1024))
        np.testing.assert_array_equal(a, b)
        self.assertTrue(np.isfinite(a).all())

        def displacement(s):
            x, y = s[:, :2].T
            return np.mean(
                np.square(np.cos(12 * x) * np.sin(2 * np.pi * (y - 1.91) / 1.04))
            )

        self.assertLess(displacement(a[-1]), 0.1 * displacement(a[0]))
        self.assertTrue(
            np.all((np.asarray(a)[:, :, 1] >= 1.91) & (np.asarray(a)[:, :, 1] <= 2.95))
        )

    def test_bronze_answers(self):
        events = {"flame": [], "bronze": []}
        for k, key in zip(STARTS, [60, 66], strict=True):
            events["bronze"].append((800 * k, 800 * (k + 20), key, 107))
            for j, pitch in enumerate((64, 67, 71, 69)):
                events["flame"].append(
                    (800 * (k + 50 * j), 800 * (k + 50 * j + 35), pitch, 120)
                )
        a, b = [partials(events, k) for k in STARTS]
        np.testing.assert_array_equal(a[:, :4], b[:, :4])
        self.assertFalse(np.array_equal(a[:, 4], b[:, 4]))
