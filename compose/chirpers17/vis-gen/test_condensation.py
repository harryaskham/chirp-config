from unittest import TestCase

import numpy as np
from condensation import BEGIN, END, drops, seeds, travel


class Condensation(TestCase):
    def setUp(self):
        self.notes = [
            [(BEGIN + i * 75) * 800, (BEGIN + i * 75) * 800 + 54750, key, 76 + 3 * i]
            for i, key in enumerate([55, 58, 57, 62])
        ]

    def test_four_stops(self):
        s = travel(self.notes)
        self.assertEqual(s.shape, (END - BEGIN, 5))
        self.assertTrue(np.isfinite(s).all())
        self.assertTrue(np.all(s[:75, 1] < 0))
        self.assertTrue(np.all(s[:75, 3] == 0))
        self.assertTrue(np.all(s[:225, 4] == 0))
        self.assertLess(abs(s[224, 1]), 0.01)
        self.assertEqual(s[224, 3], 1.0)
        self.assertTrue(np.all(np.diff(s[225:, 4]) > 0))
        self.assertGreater(s[-1, 4], 120)
        # A quieter last fifth cannot lift the traveller through the lintel as quickly.
        self.notes[-1][3] //= 2
        q = travel(self.notes)
        np.testing.assert_array_equal(q[:225], s[:225])
        self.assertLess(q[-1, 4], s[-1, 4] * 0.54)

    def test_timing_guard(self):
        with self.assertRaises(ValueError):
            travel(self.notes[:-1])
        self.notes[2][2] += 1
        with self.assertRaises(ValueError):
            travel(self.notes)

    def test_seek(self):
        s = travel(self.notes)
        a = seeds()
        b = seeds()
        positions = drops(a, s[144])
        for index in [1, 283, 207, 0]:
            other = drops(b, s[index])
            self.assertTrue(np.all(other[:, 2:] > 0))
            self.assertEqual(other.shape, positions.shape)
            self.assertEqual(other.dtype, np.float32)
        np.testing.assert_array_equal(drops(b, s[144]), positions)
        np.testing.assert_array_equal(a, b)
