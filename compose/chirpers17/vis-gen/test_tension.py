"""The two edited rig passages. Synthetic scores, no GL or external files."""

import unittest

import numpy as np
from tension import cables, film, fronts


class Cues(unittest.TestCase):
    def test_gates(self):
        names = ("swage", "mandrel", "relief")
        events = {name: [] for name in names}
        t = {
            name: {"score": "", "auto": {"choke": {"points": [["0b", 1], ["115b", 1]]}}}
            for name in names
        }
        events["swage"] = [(2755 * 800, 2764 * 800, 42, 127)]
        t["swage"]["score"] = "F#2/9^pm=.19^draw=0>0>6"
        a = film(events, t, 11676)
        self.assertFalse(a[:2755].any() or a[2785:].any() or a[:, 1:].any())
        self.assertTrue(a[2763, 0, 2] > 4)
        self.assertTrue(a[2755, 0, 0] > a[2773, 0, 0] > 0.0)
        t["swage"]["auto"]["choke"]["points"] = [["0b", 0], ["115b", 0]]
        b = film(events, t, 11676)
        self.assertGreater(b[2755, 0, 0], a[2755, 0, 0])
        np.testing.assert_array_equal(a[:, 0, 1:], b[:, 0, 1:])

    def test_pressure(self):
        names = ("ballast", "shiver", "broach", "wreck")
        events = {name: [] for name in names}
        t = {name: {"score": ""} for name in names}
        t["ballast"]["score"] = "F1/8^bend=14>3>0"
        events["ballast"] = [(6000 * 800, 6008 * 800, 29, 127)]
        f = fronts(events, t, 13200)
        np.testing.assert_array_equal(f[12:, 0], f[:-12, 1])
        self.assertEqual(f[5987, 1, 1], 0.0)
        self.assertEqual(f[5988, 0, 1], 0.0)
        self.assertGreater(f[5988, 1, 1], 1.0)
        self.assertFalse(f[6400:].any())
        self.assertTrue(np.all(np.diff(f[6000:6048, 0, 0]) > 0))

    def test_breath(self):
        from pressures import measure, verify

        a = np.zeros((40, 40, 3), "f4")
        verify(measure(10, 6084, a, a, a))
        with self.assertRaises(ValueError):
            measure(10, 6084, a, a + 30, a)
        with self.assertRaises(ValueError):
            measure(10, 6100, a, a, a)

    def test_substitution(self):
        from pressures import match, verify

        a = np.zeros((20, 20, 3), dtype="f4")
        b = a.copy()
        b[:5, :, 1] = 44
        verify(match(b, a, b + 1))
        with self.assertRaises(ValueError):
            verify(match(b, a, a))
        with self.assertRaises(ValueError):
            match(a, a, a)

    def test_tangent(self):
        rng = np.random.default_rng(0)
        a = rng.uniform(-0.5, 0.5, (18, 3))
        a[:, 0] += np.tile([7.0, -7.0], 9)
        a[:, 2] = 7.5 - (np.arange(18) // 2) * 5.2
        for side in [1, -1]:
            wire, joints = cables(a, side, [8.0, 1.0, 0.5, 1.0], 2.0)
            static, pins = cables(a, side, [0.0, 0.0, 0.5, 1.0], 2.0)
            np.testing.assert_array_equal(pins, joints)
            self.assertGreater(np.max(np.abs(wire[:, :3] - static[:, :3])), 0.1)
            angle, tilt = wire[:, 7:9].T
            axis = np.column_stack(
                (
                    -np.sin(angle) * np.cos(tilt),
                    -np.sin(tilt),
                    np.cos(angle) * np.cos(tilt),
                )
            )
            radius = axis * (wire[:, 5:6] - 0.031) * 0.5
            first = (wire[:, :3] + radius).reshape(16, 12, 3, 3)
            last = (wire[:, :3] - radius).reshape(16, 12, 3, 3)
            np.testing.assert_allclose(last[:, :-1], first[:, 1:], atol=1e-6)
            for x, p in ((first[:, 0], pins[:-2, :3]), (last[:, -1], pins[2:, :3])):
                np.testing.assert_allclose(
                    np.linalg.norm(x - p[:, None, :], axis=2), 0.073, atol=1e-6
                )
