from unittest import TestCase

import numpy as np
from parallax import START, STOP, Orbit, loupe
from quill import Rookery


class Parallax(TestCase):
    def test_pitches(self):
        events = {}
        for name, starts, notes in [
            ("pin", [6.25, 43.75, 68.75, 106.25, 143.75], [54, 60, 71, 54, 60]),
            ("drum", [153.8, 160, 166.1, 170.3, 174.5], [54, 50, 54, 50, 45]),
        ]:
            events[name] = [
                (int(800 * (START + k)), 0, p, 112)
                for k, p in zip(starts, notes, strict=True)
            ]
        s = loupe(events)
        self.assertEqual(s.shape, (STOP - START, 4))
        self.assertFalse(s[:6].any())
        np.testing.assert_allclose(
            s[[26, 64, 84, 126, 165], 0], [0, 6 / 17, 1, 0, 6 / 17]
        )
        self.assertFalse(s[:154, 2:].any())
        self.assertTrue(np.all(np.diff(s[:, 2]) >= 0))
        self.assertEqual(s[-1, 2], 1)
        events["pin"].pop()
        with self.assertRaisesRegex(ValueError, "Pin"):
            loupe(events)

    def test_one_pivot_only(self):
        scope = Orbit.__new__(Orbit)
        scope.stock = Rookery()
        s = np.zeros(32)
        s[0] = 86.5
        stock = scope.stock.pose(s, 4)
        scope.detail = None
        np.testing.assert_array_equal(scope.cast(s, 4), stock)
        scope.detail = np.ones(4)
        changed = scope.cast(s, 4)
        self.assertEqual(changed[0, 3], 0)
        np.testing.assert_array_equal(changed[1:], stock[1:])
