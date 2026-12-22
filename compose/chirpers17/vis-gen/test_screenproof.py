"""Verify a one-frame slip, altered grade and bad crop cannot masquerade as a still."""

import unittest

import numpy as np
from screenproof import H, W, compare, verify


class TestProjectedFrames(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        rng = np.random.default_rng(101)
        cls.ref = (
            rng.integers(30, 216, (H // 8, W // 8, 3), dtype="u1")
            .repeat(8, axis=0)
            .repeat(8, axis=1)
        )
        cls.strip = np.stack([np.roll(cls.ref, i * 4, axis=1) for i in range(-2, 3)])

    def test_shutter_clock(self):
        from pressures import exposures

        for lead in (3, 5):
            run = exposures(1, 2883, lead=lead)
            self.assertEqual((run.start, run[-1]), (2827, 2883))
            self.assertLess(0.91 ** (len(run) - 1), 0.006)
            self.assertEqual(len(exposures(10, 6016, lead=lead)), lead + 1)
            self.assertEqual(list(exposures(1, 1, lead=lead)), [0, 1])

    def test_exact(self):
        q = compare(self.ref, self.strip)
        verify(q)
        self.assertEqual((q["mae"], q["closest"], q["pixel_offset"]), (0, 0, [0, 0]))

    def test_substitutions(self):
        for wrong in (
            np.roll(self.strip, 1, axis=0),
            np.roll(self.strip, 4, axis=1),
            self.strip + 12,
        ):
            with self.assertRaises(ValueError):
                verify(compare(self.ref, wrong))

    def test_slow_shot(self):
        held = np.repeat(self.ref[None], 5, axis=0)
        verify(compare(self.ref, held + 1))
