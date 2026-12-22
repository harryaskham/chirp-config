import json
import unittest
from pathlib import Path

import numpy as np
from daily import span
from phalanx import Film, expose, hand
from relay import SETUPS, camera


class Radiograph(unittest.TestCase):
    def test_contacts(self):
        def gap(bar):
            row = np.zeros(20)
            row[0] = bar
            return np.array([hand(Film(), row.tolist(), a)[0] for a in [False, True]])

        self.assertAlmostEqual(*gap(40))
        self.assertGreater(gap(60)[0] - gap(60)[1], 3.0)
        self.assertLess(max(gap(66.5)), 3.0)
        self.assertGreater(gap(68)[0] - gap(68)[1], 3.0)
        self.assertAlmostEqual(*gap(125))

    def test_volume_budget(self):
        for bar in (0.0, 62.0, 66.5, 127.99):
            s = np.ones(20)
            s[0] = bar
            v = expose(s)
            self.assertLessEqual(len(v), 4096)
            self.assertEqual(v.shape[1], 10)
            self.assertEqual(v.dtype, np.float32)
            self.assertTrue(np.isfinite(v).all())
            self.assertEqual(set(v[:, 8]), set(range(5)))
            self.assertGreater(v[:, [3, 7, 9]].min(), 0.0)
            np.testing.assert_array_equal(v, expose(s))

    def test_partial(self):
        track = json.loads(Path(__file__).with_name("r03.json").read_text())["tracks"][
            1
        ]
        self.assertEqual(span(track, 0, 128), (0, 11816, 9452308))
        for bar, shot, gel, _, _, _, _ in SETUPS:
            first = span(track, bar, 128)[0]
            row = np.zeros(20, dtype="f4")
            row[0] = first * 156 / 14400
            basis, aim, width, cue = camera(row)
            self.assertEqual(cue[:2], (shot, gel))
            self.assertTrue(np.isfinite(aim).all())
            self.assertGreater(width, 0.0)
            np.testing.assert_allclose(basis @ basis.T, np.eye(3), atol=0.00001)
