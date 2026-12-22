from unittest import TestCase

import numpy as np
from pacing import by_bar


class Pacing(TestCase):
    def test_cut_and_moving_bar(self):
        pixels = np.zeros((360, 2, 3), dtype="u1")
        pixels[120:240] = 255  # Large cut, no movement on either side.
        pixels[240::2] = 12
        pcm = np.zeros((360 * 800, 2), "f4")
        pcm[120 * 800 : 240 * 800] = (0.5, -0.5)  # Do not cancel out-of-phase channels.
        pcm[240 * 800 :] = 1
        summary = by_bar(pixels, pcm, 3)
        np.testing.assert_array_equal(summary[:, :2], [[1, 0], [2, 2], [3, 4]])
        np.testing.assert_allclose(summary[:, 2], [-120, -6.0206, 0], atol=0.0001)
        np.testing.assert_allclose(summary[:, 3:], [[0, 0], [0, 0], [12, 12]])
        with self.assertRaises(ValueError):
            by_bar(pixels[:-2], pcm, 3)
