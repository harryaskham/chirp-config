from unittest import TestCase

import numpy as np
from contact_ice import check
from frostwork import SITES, faults, fern
from hoarfrost import CHAIN, GONG, cues, passage, track


def hit(k, pitch=48, n=20):
    return [round(k * 800), round((k + n) * 800), pitch, 127]


def example():
    return {
        "gong": [hit(GONG, 29)],
        "intake": [hit(5290), hit(6256)],
        "wire": [hit(5620 + 88 * j, pitch) for j, pitch in enumerate([60, 63, 56, 55])],
        "glass": [hit(GONG + 12 * j, 60 + j % 12) for j in range(23)],
        "clean": [hit(5355.7), hit(5450)],
        "clutch": [hit(5971)],
        "toms": [hit(5971, 41), hit(6069.69, 50)],
        "kick": [hit(6234.15, 33), hit(6239.73, 33), hit(6321.95, 33)],
        "swarf": [hit(k) for k in (5971, 6059, 6146)],
    }


class Rime(TestCase):
    def test_only_no_air(self):
        events = passage(example())
        self.assertEqual(len(events["kick"]), 2)
        s = cues(events)
        self.assertEqual(s.shape, (CHAIN - GONG, 24))
        self.assertTrue(np.isfinite(s).all())
        for i, frame in [
            (3, 5356),
            (4, 5290),
            (8, 5971),
            (10, 5971),
            (11, 6070),
            (12, 6234),
            (13, 6240),
            (14, 6234),
            (15, 6257),
            (16, 5620),
            (19, 5884),
        ]:
            self.assertEqual(np.flatnonzero(s[:, i] > 0)[0] + GONG, frame)
        np.testing.assert_array_equal(s[5969 - GONG, 16:20], 1)
        self.assertEqual(s[5969 - GONG, 9], 0)
        self.assertEqual(s[6233 - GONG, 9], 1)
        self.assertEqual(s[6233 - GONG, 14], 0)
        self.assertEqual(s[-1, 15], 1)
        for row in s[::37]:
            (_, basis, lens, _), plane = track(row)
            np.testing.assert_allclose(basis @ basis.T, np.eye(3), atol=1e-6)
            self.assertGreater(lens, 1)
            self.assertGreater(plane[2], 0.5)
        events["wire"][2][2] = 54
        with self.assertRaisesRegex(ValueError, "wire notes"):
            cues(events)

    def test_flat_flash_is_not_an_answer(self):
        report = {
            "black": 0.01,
            "repeats": 0,
            "pads": [[90, 130, 169], [140, 90, 78], [91, 105, 125]],
            "strikes": [[55, 40], [15, 59]],
            "hold": 0.9,
            "return_cut": 34,
        }
        check(report)
        with self.assertRaisesRegex(ValueError, "opposed"):
            check({**report, "strikes": [[55, 55], [59, 59]]})
        with self.assertRaisesRegex(ValueError, "pause"):
            check({**report, "hold": 6.0})

    def test_habit(self):
        e = example()["glass"]
        a = fern(e)
        self.assertTrue(np.isfinite(a).all())
        self.assertTrue((a[:, 6] > a[:, 5]).all())
        self.assertTrue((a[:, 3:5] > 0).all())
        self.assertEqual(a.shape[1], 8)
        self.assertGreater(len(a), 50000)
        np.testing.assert_array_equal(a, fern(e))
        for j, (x, y, _) in enumerate(SITES):
            axes = a[(a[:, 0] == x) & (a[:, 1] == y)]
            self.assertEqual(len(axes), 6)
            np.testing.assert_allclose(np.diff(axes[:, 2]), np.pi / 3, atol=1.0e-6)
            np.testing.assert_array_equal(axes[:, 5], 12 * j)
        with self.assertRaises(ValueError):
            fern(e[:-1])

    def test_two_impacts(self):
        e = passage(example())["kick"]
        s = faults(e)
        self.assertTrue((s[:, 6] > s[:, 5]).all())
        np.testing.assert_array_equal(s, faults(e))
        for i, stroke in enumerate(e):
            start = stroke[0] / 800 - GONG
            roots = s[(s[:, 0] == -0.212 + 0.52 * i) & (s[:, 1] == 0.41 - 0.64 * i)]
            self.assertEqual(len(roots), 7)
            np.testing.assert_allclose(roots[:, 5], start, atol=0.0001)
