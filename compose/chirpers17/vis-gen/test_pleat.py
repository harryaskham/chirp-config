from unittest import TestCase

import numpy as np
from fanleaf import mesh
from pivot_check import check
from pleat import ENTRY, FLY, OPEN, OUT, TURN, gestures

TAPS = (5124, 5141, 5167, 5176, 5211, 5262, 5279, 5306, 5314, 5349)
BIRDS = (5145, 5178, 5266, 5308, 5354)


def fixture():
    def notes(ks, pitches):
        return [
            [k * 800, k * 800 + 6200, p, 110] for k, p in zip(ks, pitches, strict=True)
        ]

    events = {
        "detent": notes(TAPS, [28, 29, 34, 35, 23] * 2),
        "splinter": notes(BIRDS, [65, 71, 65, 71, 66]),
        "boot": notes([4985, 5002, 5028, 5037, 5071], [33] * 5),
        "crack": notes([5461, 5470, 5513, 5522, 5530], [55, 55, 52, 48, 41]),
    }
    tracks = {}
    for name, lane in [
        ("spring", "holster"),
        ("edge", "holster"),
        ("detent", "socket"),
        ("splinter", "splintercut"),
    ]:
        tracks[name] = {"auto": {lane: {"points": [["0b", 0], ["165b", 1]]}}}
    tracks["detent"]["score"] = "R/2b E1/1b^wrench=.4>0^catch=.9>0 " * 10
    tracks["splinter"]["score"] = "F4/1b^lift=0>1 " * 2 + "B4/1b^lift=1>0 " * 3
    return events, tracks


class Pleat(TestCase):
    def test_exposure_response(self):
        self.assertEqual((ENTRY, OPEN, TURN, FLY, OUT), (4985, 5123, 5262, 5400, 5538))
        r = gestures(*fixture())
        self.assertEqual(r.shape, (553, 13, 4))
        self.assertTrue(np.isfinite(r).all())
        for j, k in enumerate(TAPS):
            hinge = r[:, j % 5 + 2, j // 5]
            self.assertEqual(ENTRY + np.flatnonzero(hinge)[0], k)
            self.assertEqual(hinge[-1], 1.0)
            self.assertGreater(r[k - ENTRY, j % 5 + 2, 2], 0.5)
        for j, (seat, k) in enumerate(zip([1, 3, 0, 2, 4], BIRDS, strict=True)):
            bird = r[:, 7 + seat]
            self.assertEqual(np.flatnonzero(bird[:, 1])[0], k - ENTRY)
            self.assertGreater(bird[k - ENTRY + 6, 2] * (1 if j < 2 else -1), 0.5)
        self.assertEqual(r[-1, 12, 3], 1.0)

    def test_no_spare_answer(self):
        events, tracks = fixture()
        events["splinter"][3][0] += 18 * 800
        with self.assertRaisesRegex(ValueError, "catch"):
            gestures(events, tracks)
        events, tracks = fixture()
        events["detent"][4][2] = 35
        with self.assertRaisesRegex(ValueError, "octave"):
            gestures(events, tracks)

    def test_pivot_proof(self):
        report = {"taps": [60.0] * 10, "turn": [46.0] * 5, "rips": [0, 2000]}
        check(report)
        for key, value in [
            ("taps", [60.0] * 9 + [3.0]),
            ("turn", [46.0] * 4 + [-4.0]),
            ("rips", [1000, 2000]),
        ]:
            with self.assertRaises(ValueError):
                check({**report, key: value})

    def test_printing_block(self):
        a, b = mesh()
        self.assertEqual(a.shape, (15769, 6))
        self.assertEqual(len(b), 25390 * 3)
        self.assertTrue(np.isfinite(a).all())
        self.assertLess(b.max(), len(a))
        ids = a[b, 5].reshape(-1, 3)
        self.assertTrue((ids == ids[:, :1]).all())
        self.assertEqual(set(ids.ravel()), set(range(15)))
        self.assertEqual((ids[:, 0] >= 9).sum(), 596)
