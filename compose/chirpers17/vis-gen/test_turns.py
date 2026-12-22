import json
import unittest
from pathlib import Path
from unittest.mock import patch

import numpy as np
from daily import span
from turns import BREAKS, lens, score


class Chamber(unittest.TestCase):
    def test_lenses(self):
        self.assertEqual({s[1] for s in BREAKS}, set(range(13)))
        self.assertEqual(BREAKS[0][0], 0)
        self.assertTrue(np.all(np.diff([v[0] for v in BREAKS]) > 0))
        for i, (start, cam, bath, _, _) in enumerate(BREAKS):
            end = BREAKS[i + 1][0] if i + 1 < len(BREAKS) else 162
            for fraction in [0, 0.5, 0.999]:
                for impulse in [-1.0, 1.0]:
                    row = np.ones(20)
                    row[2:4] = impulse
                    row[0] = start + fraction * (end - start)
                    eye, axis, focal, cue = lens(row)
                    self.assertEqual(cue[:2], (cam, bath))
                    self.assertGreater(eye[1], 0.0)
                    self.assertGreater(eye[2], 1.43)
                    self.assertGreater(focal, 0.0)
                    self.assertGreater(cue[2], 0.0)
                    np.testing.assert_allclose(axis @ axis.T, np.eye(3), atol=0.00001)

    def test_noair(self):
        track = json.loads(Path(__file__).with_name("r03.json").read_text())["tracks"][
            7
        ]
        lo, hi, end = span(track, 0, 162)
        self.assertEqual((lo, hi, end), (0, 14225, 11379512))
        window = next(s for s in track["sections"] if s["name"] == "noair")
        self.assertEqual(
            (round(window["start"] / 800), round(window["end"] / 800)),
            span(track, 60, 72)[:2],
        )

        class Reel:
            def bus(self, n):
                return None, {"samples": end, "frames": hi, "seed": 0}

        class Quiet:
            def __getitem__(self, key):
                return np.zeros(hi)

        with patch("turns.signals", return_value=Quiet()):
            states = score(Reel())
        self.assertEqual(states.shape, (hi, 20))
        self.assertTrue(np.all(np.diff(states[:, 1]) > 0.0))
        self.assertLess(states[-1, 0], 162.0)
        self.assertAlmostEqual(states[3600, 0], 41.0)
