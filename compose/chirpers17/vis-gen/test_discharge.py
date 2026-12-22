from unittest import TestCase

import numpy as np
from discharge import PICK, Storm, drives, insulators, leader


def phrase():
    events = {}
    tracks = {}
    for name, layout in PICK.items():
        strikes = []
        for slot, key in layout:
            frame = round(800 * (1600 + 6.25 * slot))
            strikes.append([frame, frame + 3500, key, 120])
        tracks[name] = {"score": "R/1b F2/0.2b^bend=0>4.1>-.3 " * len(strikes)}
        events[name] = strikes
    return events, tracks


class Discharges(TestCase):
    def test_reversal(self):
        motion, chimes = drives(*phrase())
        rise = np.diff(motion[:, :, :, 0], axis=0, prepend=0) > 0.5
        self.assertEqual(rise.sum(), 20)
        self.assertEqual(
            np.argwhere(rise[:100])[:, 1:].tolist(), [[0, 0], [0, 1], [0, 2], [0, 3]]
        )
        self.assertEqual(
            np.argwhere(rise[100:200])[:, 1:].tolist(), [[1, 0], [0, 1], [1, 2], [0, 3]]
        )
        self.assertEqual(
            np.argwhere(rise[200:300])[:, 1:].tolist(), [[0, 0], [0, 1], [0, 2]]
        )
        self.assertEqual(
            np.argwhere(rise[300:350])[:, 1:].tolist(), [[1, 0], [1, 1], [1, 2]]
        )
        self.assertEqual(np.argwhere(rise[350:])[:, 2].tolist(), list(range(6)))
        self.assertEqual((np.diff(chimes) > 0.6).sum(), 4)
        self.assertLess(
            len(insulators((381, motion[381], chimes[381]))), Storm.capacity - 4700
        )

    def test_wrong_score(self):
        events, tracks = phrase()
        events["recoil"][-1][2] += 1
        with self.assertRaisesRegex(ValueError, "wrong Piston"):
            drives(events, tracks)

    def test_arc(self):
        bolts = [
            np.concatenate(leader(-1.4, 0.93, 2.81, 0.89, -1, k)) for k in [32, 33, 34]
        ]
        self.assertTrue(np.isfinite(bolts).all())
        self.assertTrue((bolts[0][:, 3:6] > 0).all())
        np.testing.assert_array_equal(bolts[0], bolts[1])
        self.assertFalse(np.array_equal(bolts[1], bolts[2]))
        self.assertEqual(len(bolts[0]), 64 + 4 * 12)
