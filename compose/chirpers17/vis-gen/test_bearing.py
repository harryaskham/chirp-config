from unittest import TestCase

import numpy as np
from bearing import BACK, END, IN, OUT, OVER, insert, strain


class Bearing(TestCase):
    def test_cut_points(self):
        self.assertEqual((IN, OUT, BACK, OVER, END), (8429, 8605, 8780, 8956, 9132))
        for start, stop, shot in [(IN, OUT, 1), (BACK, OVER, 2), (OVER, END, 3)]:
            self.assertEqual(insert(start), (shot, 0))
            self.assertNotEqual(insert(start - 1)[0], shot)
            self.assertTrue(0 < insert(stop - 1)[1] < 1)
            self.assertNotEqual(insert(stop)[0], shot)
        for k in [IN - 1, OUT, BACK - 1, END, 14224]:
            self.assertEqual(insert(k)[0], 0)

    def test_memory(self):
        def hit(k, key=63):
            return [800 * k, 800 * (k + 6), key, 112]

        strikes = [hit(8913 + j * 30, 48 + j) for j in range(6)]
        ev = {
            "arc": [hit(IN + 1)],
            "wedge": [hit(BACK + 2)],
            "spatter": [hit(BACK + 9)],
            "needlepoint": strikes,
        }
        state = strain(ev, 14225)
        self.assertEqual(state.shape, (14225, 14))
        self.assertTrue(np.isfinite(state).all())
        self.assertTrue(np.all(state[: IN + 1, :2] == 0))
        self.assertTrue(np.all(state[BACK : BACK + 2, 1] == 0))
        self.assertNotEqual(state[BACK + 2, 1], 0)
        for j, (s, _, _, _) in enumerate(strikes):
            cut = state[:, 2 + j * 2]
            self.assertTrue(np.all(cut[: s // 800] == 0))
            self.assertTrue(np.all(np.diff(cut) >= 0))
            self.assertGreater(cut[END - 1], 0.9)
        with self.assertRaises(ValueError):
            strain(dict(ev, needlepoint=strikes[:-1]), 14225)
