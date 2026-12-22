"""Press and its response; check the step, not a periodic pulse."""

from unittest import TestCase

import numpy as np
from ivories import CUTS, camera, music, press
from marquetry import FALL, PER, PITCH, Table, joints, keyx, knuckles, wrap
from touchstone import JAM, STRIPS, centre, sample, verify

LEFT = [
    (8825, 42),
    (8982, 47),
    (9019, 42),
    (9038, 42),
    (9119, 47),
    (9788, 47),
    (9831, 42),
    (9938, 42),
    (9982, 47),
    (10019, 47),
    (10063, 40),
]
RIGHT = [
    (8888, 47),
    (8931, 42),
    (9063, 47),
    (9082, 47),
    (9100, 48),
    (9138, 40),
    (9725, 42),
    (9882, 47),
    (9919, 42),
    (9963, 47),
    (10000, 48),
    (10050, 42),
]


def piece():
    events = {}
    tracks = {}

    def add(name, series, token="A2/1"):
        events[name] = [[k * 800, (k + 12) * 800, p, 123] for k, p in series]
        tracks[name] = {
            "score": " ".join([token] * len(series)),
            "auto": {"jaw": {"points": [["0b", 0], ["500b", 0]]}},
        }

    for name in ("boot", "snap", "link", "drum", "motor", "edge", "plate", "choir"):
        add(name, [(9050, 57)])
    add("punch", LEFT, "A2/1^throw=.3>0>-.1^up=1^pm=.11")
    add("die", RIGHT, "A2/1^throw=.3>0>-.1^up=0^pm=.61")
    add("upper", [(8800, 29), (8838, 36), (8838, 43), (9050, 29)])
    add("lower", [(8801, 29)])
    add("wrench", [(9662, 41)], "F2/1^steel=.92>.62>.37^bend=0>-7>-12")
    add("vent", [(9938, 66)], "F#4/1^lift=0>1>5^breath=.54>.17>.92")
    return events, tracks


class Ivories(TestCase):
    def setUp(self):
        self.e, self.t = piece()

    def test_switch_and_answer(self):
        marks = press(self.e)
        self.assertEqual(len(marks), 23)
        self.assertEqual(marks[:3], [(8825, 2), (8888, 8), (8931, 7)])
        self.assertEqual(marks[11:14], [(9725, 7), (9788, 3), (9831, 2)])
        self.assertEqual(marks[-4:], [(10000, 9), (10019, 3), (10050, 7), (10063, 0)])

    def test_wrong_hand(self):
        self.e["die"].append(self.e["punch"].pop(0))
        with self.assertRaisesRegex(ValueError, "wrist"):
            press(self.e)

    def test_not_an_octave(self):
        self.e["die"][2][2] += 12
        with self.assertRaisesRegex(ValueError, "pitch"):
            press(self.e)

    def test_no_extra_stroke(self):
        self.e["punch"].append([9050 * 800, 9051 * 800, 42, 123])
        with self.assertRaisesRegex(ValueError, "incomplete"):
            press(self.e)

    def test_gaps_and_curves(self):
        a = music(self.e, self.t)
        self.assertEqual(a.shape, (1800, 18, 4))
        self.assertTrue(np.isfinite(a).all())
        self.assertGreater(a[250, 14, 1], 0.9)
        self.assertGreater(a[250, 1, 2], 0.9)
        for k in (9050, 9950):
            self.assertLess(a[k - 8800, :10, 3].max(), 0.05)
        self.assertGreater(a[1149, 12, 0], 0.9)
        self.assertLess(a[1138, 12, 0], 0.05)
        self.assertLess(a[873, 13, 0], -2.2)
        self.assertLess(a[25, 10, 1], -0.2)
        self.assertGreater(a[88, 11, 1], 0.2)
        self.assertEqual(a[38, 4, 2] > 0, True)
        self.assertEqual(np.count_nonzero(a[38, :5, 2] > 0.01), 1)
        self.assertTrue((a[[898, 1798], 16, 3] == 1).all())
        self.assertEqual(a[900, 16, 3], 0)

    def test_follow_the_cabinet_cut(self):
        before = music(self.e, self.t)
        self.t["upper"]["auto"]["jaw"]["points"] = [["0b", -12], ["500b", -12]]
        after = music(self.e, self.t)
        self.assertAlmostEqual(
            float(after[0, 1, 2] / before[0, 1, 2]), 10 ** (-12 / 20), places=6
        )
        np.testing.assert_array_equal(before[:, 5:10], after[:, 5:10])

    def test_screw(self):
        p = np.array([keyx(4), 0.614, 0.19])
        q = p + [PER * PITCH, 0.0, FALL]
        np.testing.assert_allclose(wrap(p), wrap(q), atol=1e-6)
        self.assertAlmostEqual(wrap(p)[2] - wrap(p + [PITCH, 0, 0])[2], FALL / PER)

    def test_touch(self):
        a = music(self.e, self.t)
        for k, j in press(self.e):
            row = a[k - 8800]
            x, y = centre(k, row, j)
            self.assertTrue(32 < x < 608 and 32 < y < 328)
            b = joints(row).reshape(10, 3, 4, 3)[j]
            np.testing.assert_allclose(b[:-1, 3] + b[:-1, 1], b[1:, 3], atol=1e-6)
            p = b[2, 3] + b[2, 1]
            self.assertAlmostEqual(float(p[0]), keyx(j), places=5)
            self.assertAlmostEqual(float(p[2]), 0.253 - 0.256 * row[j, 0], places=5)
            self.assertGreater(knuckles(j, 0.0, 0.0, 0.0)[-1, 2] - p[2], 0.26)

    def test_camera(self):
        a = music(self.e, self.t)
        for j, k in enumerate(CUTS):
            self.assertEqual(a[k - 8800, 16, 1], j)
        for k in range(8800, 10600, 9):
            eye, axes, lens = camera(k, a[k - 8800])
            self.assertGreater(lens, 0.82)
            self.assertTrue(np.isfinite(eye).all())
            np.testing.assert_allclose(axes @ axes.T, np.eye(3), atol=1e-5)
            self.assertAlmostEqual(np.linalg.det(axes), 1.0, places=5)

    def test_mesh(self):
        for (v, i), count in [
            (Table().hands(), 73864),
            (Table().key(True), 2352),
            (Table().key(False), 160),
            (Table().buttress(), 2024),
        ]:
            self.assertEqual(len(i), count * 3)
            self.assertLess(int(i.max()), len(v))
            self.assertTrue(np.isfinite(v).all())
            self.assertGreater(np.linalg.norm(v[:, 3:6], axis=1).min(), 0.8)

    def test_sample(self):
        img = np.zeros((360, 640, 3), "u1")
        img[147:154, 297:304] = 201
        self.assertEqual(sample(img, (300, 150)), 201)
        with self.assertRaisesRegex(ValueError, "view"):
            sample(img, (2, 150))

    def test_negatives(self):
        q = {
            "strokes": [[k, i, 68, 90] for k, i in press(self.e)],
            "gaps": [[9050, 5, 32], [9950, 3, 28]],
            "mae": {k: 2.33 for a in STRIPS for k in range(a, a + 4)}
            | dict.fromkeys(JAM, 1.87),
            "jammed": {k: [73, 3.0, 61.0] for k in JAM},
        }
        verify(q, True)
        for name, key, wrong in [
            ("strokes", 2, [8931, 7, 0, 73]),
            ("strokes", 3, [8982, 3, 120, -7]),
            ("gaps", 0, [9050, 201, 212]),
            ("mae", 8798, 18),
            ("jammed", 8825, [73, 40, 16]),
        ]:
            old = q[name][key]
            q[name][key] = wrong
            with self.assertRaises(ValueError):
                verify(q, True)
            q[name][key] = old
