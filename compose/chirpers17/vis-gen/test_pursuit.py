import unittest

import numpy as np
from hunt import pose
from kennel import LEGS, PARTS
from pursuit import current, score, with_trail


def phrase():
    # Return of the high note at exposure 2081. The voices enter at distinct samples.
    picks = [
        (k * 800 - 370, k * 800 + 1500, key, 121)
        for k, key in [
            (2006, 61),
            (2021, 57),
            (2031, 56),
            (2041, 54),
            (2061, 57),
            (2066, 56),
            (2081, 61),
            (2091, 57),
            (2111, 56),
            (2116, 54),
            (2131, 52),
            (2141, 54),
        ]
    ]
    return {
        "spoor": picks,
        "scent": [[2130 * 800, 2215 * 800, 54, 116]],
        "tendon": [[2141 * 800, 2214 * 800, 49, 126]],
    }


class Pursuit(unittest.TestCase):
    def setUp(self):
        self.base = np.zeros((2400, 16))
        self.base[:, 0] = np.arange(2400) / 80.0
        self.base[:, 1] = np.arange(2400) * 0.023
        self.base[:, 2] = 1

    def test_old_take_and_exit(self):
        self.assertIs(with_trail(self.base, {}, pose), self.base)
        x = with_trail(self.base, phrase(), pose)
        np.testing.assert_array_equal(x[:, :16], self.base)
        self.assertFalse(x[2240:, 16:].any())
        self.assertFalse(x[:1996, 16:].any())
        for k in [1960, 2240]:
            for a, b in zip(pose(self.base[k]), pose(x[k]), strict=True):
                np.testing.assert_array_equal(a, b)

    def test_no_reset_or_teleport(self):
        x, starts = score(phrase(), len(self.base))
        self.assertEqual(starts[0], 2006)
        self.assertEqual(x[2006, 1], 1)
        self.assertEqual(x[2131, 1], 0)
        self.assertEqual(x[2131, 3], 0)
        self.assertEqual(x[2214, 3], 1)
        self.assertTrue((np.diff(x[2141:2240, 3]) >= 0).all())
        self.assertEqual(x[2215, 2], 0)
        self.assertLess(x[2063, 6], 0.01)
        self.assertGreater(x[2108, 6], 0.99)
        self.assertEqual(x[2240, 6], 0)

    def test_pack_and_paws(self):
        x = with_trail(self.base, phrase(), pose)
        for j, (sample, *_) in enumerate(phrase()["spoor"]):
            k = round(sample / 800)
            pack = pose(x[k])[3].reshape(-1, PARTS, 4, 4)
            under = current(pack, x[k, 16:24])
            np.testing.assert_array_equal(under[1:], pack[1:])
            if j > 0:
                self.assertFalse(np.array_equal(pack[0], under[0]))

            def lengths(dog):
                return np.linalg.norm(np.diff(dog[:, :3, 3], axis=0), axis=1)

            np.testing.assert_allclose(lengths(under[0]), lengths(pack[0]), atol=1e-6)
            pads = under[0, LEGS + 3 :: 4, :3, 3]
            nearest = pads[pads[:, 1].argmin()]
            ripple = x[:, 24:].reshape(len(x), 4, 4)[:, j % 4, :]
            np.testing.assert_allclose(
                ripple[k, :3], [nearest[0], nearest[2], 0], atol=1e-6
            )
            np.testing.assert_allclose(
                ripple[k + 1, :3],
                [nearest[0] - 4.68 * 0.023, nearest[2], 1 / 60],
                atol=1e-6,
            )
