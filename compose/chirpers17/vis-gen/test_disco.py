import json
import unittest
from pathlib import Path
from unittest.mock import patch

import numpy as np
from daily import span
from disco import SHOTS, shot
from masque import JOINTS, Costume, X, Y, Z, solve
from steps import dancer, sequence


class Choreography(unittest.TestCase):
    def test_wardrobe(self):
        p, i = Costume().build()
        self.assertEqual(set(p[:, 7]), set(range(JOINTS)))
        self.assertLess(i.max(), len(p))
        self.assertGreaterEqual(i.min(), 0)
        self.assertEqual(len(i) % 3, 0)
        self.assertTrue(np.isfinite(p).all())
        np.testing.assert_allclose(np.linalg.norm(p[:, 3:6], axis=1), 1.0, atol=0.0001)

    def test_bones_do_not_stretch(self):
        for to, pole in [(Z, Z), (X, X), (-Y, Z), (2 * Z, Y), (0.0 * X, Y)]:
            joint, end = solve(X, X + to, pole, 0.345, 0.304)
            self.assertAlmostEqual(np.linalg.norm(joint - X), 0.345)
            self.assertAlmostEqual(np.linalg.norm(end - joint), 0.304)

    def test_setups(self):
        self.assertEqual(SHOTS[0][0], 0)
        self.assertTrue(np.all(np.diff([shot[0] for shot in SHOTS]) > 0))
        for i, s in enumerate(SHOTS):
            state = np.zeros(20)
            state[0] = s[0] + 0.18
            pose = dancer(state)
            np.testing.assert_allclose(
                pose[:, :3, :3] @ pose[:, :3, :3].transpose(0, 2, 1),
                np.broadcast_to(np.eye(3), (JOINTS, 3, 3)),
                atol=0.0001,
            )
            eye, basis, f, players, cue = shot(state, pose, pose)
            self.assertTrue(np.isfinite(eye).all())
            np.testing.assert_allclose(basis @ basis.T, np.eye(3), atol=0.0001)
            self.assertGreater(f, 0.0)
            self.assertEqual(cue[3], i)
            self.assertIn(players, [1, 3, 5, 7])

    def test_underground(self):
        track = json.loads(Path(__file__).with_name("r03.json").read_text())["tracks"][
            5
        ]
        lo, hi, end = span(track, 0, 112)
        self.assertEqual((lo, hi, end), (0, 11859, 9487059))
        score = np.zeros((hi, 20))
        score[:, 0] = np.arange(hi) * 136 / 14400

        class Fake:
            def bus(self, n):
                return None, {
                    "events": {
                        name: [[800, 0, 36, 120]]
                        for name in [
                            "crash",
                            "heel",
                            "shunt",
                            "toe",
                            "toms",
                            "kick",
                            "rim",
                            "thumb",
                        ]
                    }
                }

        with patch("steps.controls", return_value=score):
            frames = sequence(Fake())
        k = round(48 * 14400 / 136)
        self.assertEqual(frames[k + 33][1][0], frames[k + 196][1][0])
        self.assertNotEqual(frames[k + 33][2][0], frames[k + 196][2][0])
        k = round(56 * 14400 / 136) + 1
        np.testing.assert_array_equal(frames[k][1], frames[k][2])
        self.assertAlmostEqual(
            frames[-321][2][0] - frames[-321][1][0], 1.0, delta=0.005
        )
        self.assertTrue((frames[0][3][:, 3] == 0).all())
        self.assertGreater(frames[2][3][:, 3].max(), 0.0)
