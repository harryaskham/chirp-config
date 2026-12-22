from unittest import TestCase

import numpy as np
from undertread import Cistern, drops, response


class Ripples(TestCase):
    def test_pitch_banks_and_double_taps(self):
        events = {
            "shell": [
                (800 * k, 0, p, 81) for k, p in enumerate([38, 41, 41, 41] * 4, 200)
            ],
            "finger": [
                (800 * (i * 15 + j), 0, 71, 121) for i in range(8) for j in (0, 6)
            ],
        }
        marks = list(drops(events, 0, 390))
        self.assertEqual([m[1] for m in marks[:16]], [0, 1] * 8)
        self.assertEqual(
            [m[2] < 0 for m in marks[16:]], [True, False, False, False] * 4
        )
        events["finger"][1] = (11000, 0, 71, 123)
        with self.assertRaisesRegex(ValueError, "Finger"):
            list(drops(events, 0, 390))

    def test_dispersion(self):
        h = response(2)[..., 0]
        self.assertFalse(h[-1].any())
        self.assertTrue(np.isfinite(h).all())
        self.assertLess(abs(h[:, 0]).max(), 1e-7)
        z, x = np.indices(h.shape[1:]) - h.shape[1] // 2
        r = np.hypot(x, z)

        def front(k):
            return np.average(r, weights=h[k] ** 2)

        self.assertGreater(front(71), 2 * front(15))

    def test_time_direction_and_seek(self):
        pool = Cistern([(160, 2, 0, 1, 0.9), (260, 0, -1, 0, 1.0)])
        self.assertFalse(pool.plate(61).any())
        self.assertFalse(pool.plate(167).any())
        peak = pool.plate(160)
        self.assertLess(pool.plate(130)[..., 0].max(), abs(peak[..., 0].min()))
        self.assertFalse(pool.plate(259).any())
        self.assertTrue(pool.plate(260).any())
        np.testing.assert_array_equal(pool.plate(160), peak)
