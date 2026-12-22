from unittest import TestCase

import numpy as np
from actinic import LAND, LOCK, SHEAR, TRILL, impulses, lens
from bombyx import lace, specimen, wings
from flight import RUNS, check, flight, halves, stock


def source():
    def note(k, p=30, v=127, d=10):
        return (800 * k, 800 * (k + d), p, v)

    events = {
        key: []
        for key in ["shearL", "shearR", "strut", "deadrise", "snare", "kick", "freight"]
    }
    events["windlass"] = [note(k) for k in range(9600, 9968, 23)]
    events["coupler"] = list(events["windlass"])
    events["swarf"] = [note(9629, 48)]
    events["recoilSaw"] = [note(10004, 28)]
    events["arc"] = [
        note(k, p)
        for k, p in zip(
            [10015, 10033, 10050, 10194, 10212, 10229],
            [57, 56, 52, 47, 45, 42],
            strict=True,
        )
    ]
    events["hookline"] = [note(10310, 81), note(10321, 80), note(10327, 76)]
    tracks = {
        "coupler": {"score": "R/1b " + "F#1/.4b@1^rakefall=.8>0>-.35 " * 16},
        "swarf": {"score": "C3/.5b@1^rakefall=.72>.06>0>-.09^burr=.31>.97>.72>.23"},
        "recoilSaw": {
            "score": "E1/.5b@1^rakefall=12>11.84>4.21>0>-.24^burr=.91>.52>.16"
        },
    }
    return events, tracks


class Actinic(TestCase):
    def test_two_performances(self):
        a = impulses(*source())
        self.assertEqual(a.shape, (LAND - LOCK, 8, 4))
        self.assertTrue(np.isfinite(a).all())
        np.testing.assert_array_equal(a[:368:23, 1, :2].argmax(1), np.arange(16) % 2)
        self.assertEqual(a[0, 1, 1], 0)
        self.assertAlmostEqual(a[0, 1, 2], 0.72, places=6)
        self.assertLess(a[9, 1, 2], -0.3)
        self.assertTrue(np.all(np.diff(a[:, 1, 3]) >= 0))
        self.assertAlmostEqual(a[SHEAR - LOCK, 1, 3], 1)
        self.assertEqual(a[28, 2, 0], 0)
        self.assertGreater(a[30, 2, 0], 0.5)
        self.assertEqual(a[403, 2, 3], 0)
        self.assertGreater(a[404, 2, 3], 11)
        self.assertLess(a[413, 2, 3], -0.1)

    def test_fuse_then_escape(self):
        q = impulses(*source())
        for j, k in enumerate((10015, 10033, 10050, 10194, 10212, 10229)):
            i = k - LOCK
            self.assertGreater(q[i, 4, j // 3] - q[i - 1, 4, j // 3], 0.9)
            self.assertAlmostEqual(q[i + 13, 4, 2], (j + 1) / 6)
        self.assertEqual(q[TRILL - LOCK - 1, 0, 3], 0)
        self.assertEqual(q[TRILL - LOCK - 1, 6, 0], 0)
        self.assertEqual(q[-1, 0, 3], 1)
        self.assertEqual(q[-1, 6, 0], 1)
        self.assertEqual(
            np.flatnonzero(np.diff(q[:, 6, 1]) > 0.7).tolist(), [709, 720, 726]
        )
        self.assertLess(q[10123 - LOCK, 7, 2], 1)
        self.assertEqual(q[10125 - LOCK, 7, 2], 1)
        self.assertEqual(q[10194 - LOCK, 7, 2], 0)

    def test_do_not_float_on_a_new_riff(self):
        for voice in ["windlass", "coupler", "arc", "hookline"]:
            e, t = source()
            e[voice].pop()
            with self.assertRaises(ValueError):
                impulses(e, t)
        e, t = source()
        e["swarf"].append(e["swarf"][0])
        with self.assertRaises(ValueError):
            impulses(e, t)

    def test_macroscope(self):
        state = impulses(*source())
        field = np.asarray([lens(k, row)[0] for k, row in enumerate(state, LOCK)])
        self.assertGreater(field[:, 0].min(), 2)
        self.assertGreater(field[365, 0], 5)
        self.assertEqual(
            (np.flatnonzero(abs(np.diff(field[:, 0])) > 0.5) + LOCK + 1).tolist(),
            [9969, 10154],
        )

    def test_independent_membranes(self):
        v, idx = wings()
        self.assertEqual(v.shape, (89916, 7))
        self.assertEqual(len(idx), 177408 * 3)
        self.assertEqual(idx.max(), len(v) - 1)
        self.assertTrue(np.isfinite(v).all())
        np.testing.assert_array_equal(np.ptp(v[idx.reshape(-1, 3), 5:], axis=1), 0)
        for back in (0, 1):
            block = v[v[:, 6] == back]
            l = block[block[:, 5] < 0]
            r = block[block[:, 5] > 0]
            np.testing.assert_allclose(l[:, :3] * [-1, 1, 1], r[:, :3])
            self.assertGreater(np.ptp(r[:, 2]), 0.05)
        self.assertLess(v[:, 1].min(), -1.1)

    def test_guard_hairs(self):
        v, idx = specimen()
        self.assertEqual(v.shape, (29934, 9))
        self.assertEqual(len(idx), 43500 * 3)
        self.assertTrue(np.isfinite(v).all())
        np.testing.assert_allclose(np.linalg.norm(v[:, 3:6], axis=1), 1, atol=1e-6)
        self.assertEqual(np.count_nonzero(v[:, 7] == 7), 2100 * 6)
        np.testing.assert_array_equal(np.ptp(v[idx.reshape(-1, 3), 7], axis=1), 0)
        a = np.asarray(lace(512, 384))
        np.testing.assert_array_equal(a, np.asarray(lace(512, 384)))
        self.assertTrue((a.max((0, 1)) > 100).all())

    def test_sided_densitometry(self):
        frame = np.zeros((360, 640, 3), "u1")
        frame[90:290, 410:615] = [224, 69, 14]
        left, right = halves(frame)
        self.assertEqual(left, 0)
        self.assertGreater(right, 100)
        np.testing.assert_allclose(halves(frame[:, ::-1]), [right, left], atol=5)
        a, b, c = flight(frame)
        self.assertGreater(a, 500)
        self.assertGreater(b, a)
        self.assertEqual(c, 0)
        frame[:, :, 1:] = 179
        self.assertEqual(flight(frame)[0], 0)

    def test_warm_throughout_not_single_spot(self):
        frame = np.empty((360, 640, 3), "u1")
        for color in [(172, 198, 201), (254, 121, 58), (205, 205, 205), (61, 52, 27)]:
            frame[:] = color
            self.assertEqual(stock(frame), 0.0)
        frame[:, :320] = [194, 167, 123]
        self.assertEqual(stock(frame), 0.5)

    def test_wrong_side_and_cut(self):
        q = {
            "arc": [[12, 1]] * 6,
            "coupler": [[4, 1]] * 8,
            "paper": [0.01, 0.31, 0.02],
            "trill": [10310, 10321, 10327],
            "departure": {
                10309: [111, 550, 25],
                10321: [4100, 8110, 223],
                10337: [34, 280, 1993],
            },
            "drift": [1.2] * sum(b - a for _, a, b in RUNS),
        }
        check(q, True)
        for key, value in [
            ("arc", [[12, 2]] * 5 + [[4, 8]]),
            ("coupler", [[4, 1]] * 7 + [[0, 1]]),
            ("drift", [0.1]),
            ("paper", [1, 1, 1]),
            ("departure", {key: [100, 200, 900] for key in q["departure"]}),
        ]:
            with self.assertRaises(ValueError):
                check({**q, key: value}, True)
