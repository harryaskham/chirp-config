from unittest import TestCase

import numpy as np
from aureole import Ore
from diadem import FIVE, phase, shot
from strike_check import blows, check, lobes, sights


def notes():
    def note(i, n, d=7):
        return [round(800 * i), round(800 * (i + d)), n, 125]

    events = {
        "mandrel": [
            note(2800, 65, 87.5),
            note(2900, 41),
            note(2937.55, 54),
            note(2962.34, 65),
            note(3012.4, 65),
            note(3037.6, 71),
            note(3100, 53, 87.5),
        ],
        "recoil": [note(2900, 53, 87.5)],
        "ripcord": [note(3175, 42, 18)],
        "tubs": [note(3175 + i * 6.25, 50) for i in range(4)],
        "axle": [note(2800 + i, 29) for i in (0, 18.75, 37.5, 50, 62.5)]
        + [
            note(3000 + i, n)
            for i, n in zip((0, 12.5, 31.25, 37.5, 62.5), FIVE, strict=True)
        ],
        "throat": [note(2850.521, 48)],
        "shoe": [],
        "crack": [],
        "ratchet": [],
        "tine": [],
    }
    tracks = {}
    for name in ["mandrel", "recoil", "ripcord"]:
        tracks[name] = {
            "score": " ".join(
                "R/1b E1/1b^bend="
                + (
                    "0>-.81>1>7>0>-1"
                    if b - a > 56000
                    else "0>-12"
                    if name == "ripcord"
                    else "1>0"
                )
                + "^coil=.1>.9"
                for a, b, _, _ in events[name]
            ),
            "auto": {
                "flick": {"points": [["0b", 1]]},
                "lean": {"points": [["112b", 0], ["116b", 1]]},
            },
        }
    return events, tracks


class Diadem(TestCase):
    def test_opposed(self):
        events, tracks = notes()
        rows = phase(events, tracks)
        self.assertEqual(rows.shape, (400, 10, 4))
        self.assertTrue(np.isfinite(rows).all())
        attacks = blows(events)
        self.assertEqual(
            list(attacks), [2819, 2850, 2900, 2938, 2962, 3000, 3012, 3031, 3038, 3062]
        )
        for i, j in attacks.items():
            k = i - 2800
            self.assertAlmostEqual(rows[k, 4 + j, 0], 1, places=4)
            self.assertLess(rows[k - 1, 4 + j, 0], 0.01)
            for x, y in sights(rows[k], j):
                self.assertTrue(96 < x < 544 and 32 < y < 328)
        self.assertEqual(
            np.flatnonzero(rows[:, 9, 1] > 0.99).tolist(), [375, 381, 388, 394]
        )
        self.assertAlmostEqual(rows[-1, 9, 2], 1)
        self.assertAlmostEqual(rows[-1, 9, 0], np.exp(-6 / 6), places=5)

    def test_bend_keeps_going(self):
        events, tracks = notes()
        rows = phase(events, tracks)
        self.assertGreater(rows[52, 1, 0], 0.98)
        self.assertLess(rows[17, 1, 0], -0.09)
        self.assertEqual(rows[50, 3, 0], 1)
        self.assertAlmostEqual(rows[50, 3, 2], 0.505)
        self.assertGreater(rows[160, 1, 1], rows[101, 1, 1])
        self.assertLess(rows[105, 1, 1], 1)
        self.assertEqual(rows[150, 1, 2], 1)
        for i in (0, 170, 215, 340, 399):
            eye, axis, lens = shot(rows[i])
            self.assertGreater(eye[2], 2)
            self.assertGreater(lens, 0.8)
            np.testing.assert_allclose(axis @ axis.T, np.eye(3), atol=1e-6)

    def test_wrong_gate_or_voice(self):
        events, tracks = notes()
        tracks["recoil"]["auto"]["flick"]["points"][0][1] = 0
        with self.assertRaisesRegex(ValueError, "post-distortion"):
            phase(events, tracks)
        events["axle"][-1][2] += 12
        with self.assertRaisesRegex(ValueError, "octave"):
            phase(events, tracks)

    def test_loop(self):
        points, indices = Ore().assemble()
        self.assertEqual((len(points), len(indices) // 3), (340854, 226796))
        self.assertLess(indices.max(), len(points))
        self.assertTrue(np.isfinite(points).all())
        np.testing.assert_allclose(np.linalg.norm(points[:, 3:6], axis=1), 1, atol=1e-6)
        wire = points[points[:, 7] == 2]
        self.assertEqual(set(wire[:, 8]), {0, 1, 2})
        for j in range(3):
            w = wire[wire[:, 8] == j, :3].reshape(-1, 9, 3)
            # Ring centrelines join even though the end tangents are one-sided.
            np.testing.assert_allclose(
                w[0, :8].mean(axis=0), w[-1, :8].mean(axis=0), atol=0.00001
            )
        self.assertEqual(len(set(points[points[:, 7] >= 10, 7])), 20)

    def test_six_not_twelve(self):
        y, x = np.indices((360, 640))
        a = np.arctan2(y - 174, x - 320)
        for frequency, expected in [(6, 10.0), (12, 0.0)]:
            radius = 83 + 10 * np.sin(a * frequency) + 5 * np.sin(a * 2)
            wire = np.abs(np.hypot(x - 320, y - 174) - radius) < 3.2
            im = np.zeros((360, 640, 3), "u1")
            im[wire] = [26, 190, 248]
            self.assertAlmostEqual(lobes(im), expected, delta=0.25)
        with self.assertRaisesRegex(ValueError, "enough wire"):
            lobes(np.zeros_like(im))

    def test_lost_one_knife(self):
        result = {
            "rises": [[42, 38] for _ in range(10)],
            "bands": [[2000, 10], [500, 10], [2, 1000], [0, 22], [1900, 0]],
            "thread": [41, -27],
            "sixth": [9, 10, 10, 2, 3, 3],
        }
        check(result)
        result["rises"][8][1] = 0
        with self.assertRaisesRegex(ValueError, "strike"):
            check(result)
