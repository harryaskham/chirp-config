"""Synthetic scores: pairing and independent release, without a GL context."""

from unittest import TestCase

import numpy as np
from callbutton import RUNS, locate, passenger, project, verify
from dispatch import controls, phrase, viewpoint
from paternoster import Works


def line(notes):
    return [(k * 800, (k + d) * 800, p, 120) for k, d, p in notes]


def track(notes, auto):
    return {"score": " ".join("C4/1b@1" + note for note in notes), "auto": auto}


def route(n):
    lane = {"uncouple": {"points": [["0b", 1], ["345b", 0], ["345.5b", 1]]}}
    if n == 7:
        return {
            "collector": line([(8550, 4, 31), (8569, 4, 34), (8575, 4, 33)]),
            "drawbar": line(
                [(8600, 4, 31), (8600, 4, 38), (8613, 6, 38), (8613, 6, 45)]
            ),
            "dispatch": line([(8625, 8, 50), (8650, 5, 53), (8663, 9, 55)]),
            "wheel": line([(8400, 6, 32)]),
            "hammer": [],
            "piston": [],
            "boiler": [],
            "signal": [],
        }, {
            "collector": track(["^lurch=.2>0>-.05"] * 3, lane),
            "dispatch": track(["^wind=.86>.22^door=.6>.3^valve=.06>0"] * 3, lane),
        }
    lane = {"vent": {"points": [["0b", 0], ["162b", 1], ["163b", 0]]}}
    return {
        "reed": line([(4103, 68, 62), (4200, 4, 67), (4219, 4, 70)]),
        "quench": line(
            [
                (4003, 61, 62),
                (4141, 30, 50),
                (4225, 3, 45),
                (4250, 3, 43),
                (4263, 3, 38),
                (4300, 8, 62),
                (4325, 5, 65),
                (4337, 5, 67),
            ]
        ),
        "axle": line([(4000 + i * 16, 4, 29) for i in range(6)]),
        "shoe": [],
        "crack": [],
        "ram": [],
        "winch": [],
        "tubs": [],
        "filament": [],
    }, {
        "quench": track(["^bend=0>-7", "^bend=0>5", *[""] * 6], lane),
        "reed": track(["^bend=0>-7^air=.3>1", "", ""], lane),
    }


class Dispatch(TestCase):
    def test_split(self):
        for n, start, third in [(7, 8400, 0), (10, 3900, 1)]:
            events, tracks = route(n)
            notes, reply = phrase(n, events)
            a = controls(n, events, tracks)
            self.assertEqual(a[notes[2] - start, 2, 3], third)
            for j, k in enumerate(notes):
                self.assertGreater(a[k - start, j, 1], 0.99)
                self.assertLess(a[k - start - 1, j, 1], 0.1)
            for i, k in zip([4, 2, 0], reply, strict=True):
                self.assertGreaterEqual(a[k - start, i, 1], 1.0)

    def test_interval(self):
        e, _ = route(7)
        e["drawbar"].pop()
        with self.assertRaises(ValueError):
            phrase(7, e)
        e, _ = route(10)
        e["quench"][-1] = (4337 * 800, 4342 * 800, 65, 113)
        with self.assertRaises(ValueError):
            phrase(10, e)

    def test_vent_and_pitch(self):
        a = controls(10, *route(10))
        self.assertLess(a[160, 9, 0], -6.5)
        self.assertLess(a[268, 9, 2], -6.5)
        self.assertGreater(a[268, 9, 1], 4.0)
        self.assertGreater(a[150, 10, 1], 0.96)
        self.assertGreater(a[250, 10, 0], 0.74)
        self.assertEqual(a[301, 10, 1], 0.0)
        self.assertEqual(a[380, 10, 3], 5.0)
        self.assertEqual(a[299, 10, 3], 0.0)

    def test_riders(self):
        for mesh, counts in [
            (Works().bank, (241133, 207948)),
            (Works().windows, (5865, 10880)),
        ]:
            v, i = mesh()
            self.assertEqual((len(v), len(i) // 3), counts)
            self.assertTrue(np.isfinite(v).all() and i.max() < len(v))
            self.assertTrue(
                np.allclose(np.linalg.norm(v[:, 3:6], axis=1), 1.0, atol=1e-4)
            )

    def test_reach_does_not_move_the_hem(self):
        box = Works()
        box.riders()
        v, _ = box.finish()
        for j, (height, lean) in enumerate(
            zip(
                [1.04, 0.927, 1.125, 0.99, 1.018],
                [0.091, -0.05, 0.0, 0.078, -0.11],
                strict=True,
            )
        ):
            p = v[(v[:, 7] == 5 + j) & (v[:, 6] == 5)][: 25 * 53]
            h = (p[:, 1] + 0.535) / height - 0.464
            x = p[:, 0] - lean * (p[:, 1] + 0.48)
            self.assertLess(float(abs(x[h < -0.155]).max()), 0.18)

    def test_match(self):
        last = controls(7, *route(7))[-1]
        first = controls(10, *route(10))[0]
        np.testing.assert_array_equal(project(8849, last), project(3900, first))
        np.testing.assert_array_equal(
            project(3900, first)[:, 0], [100, 210, 320, 430, 540]
        )
        final = controls(10, *route(10))[-1]
        self.assertGreater(final[2, 0], 2.0)
        self.assertLess(final[0, 0], -2.0)
        self.assertEqual(final[11, 2], 1)
        for k in (3900, 4000, 4200, 4499):
            _, basis, _ = viewpoint(k, controls(10, *route(10))[k - 3900])
            np.testing.assert_allclose(basis.T @ basis, np.eye(3), atol=1e-6)

    def test_join_moves_in_the_picture(self):
        f = np.zeros((360, 640, 3), "u1")
        markers = np.array([[100, 101], [210, 101], [320, 101], [430, 101], [540, 101]])
        with self.assertRaises(ValueError):
            locate(f, markers)
        for x, y in markers:
            f[y - 4 : y + 5, x - 4 : x + 5] = [242, 100, 32]
        np.testing.assert_allclose(locate(f, markers), markers)
        np.testing.assert_allclose(
            locate(np.roll(f, 4, axis=1), markers), markers + [4, 0]
        )

    def test_reflection_ink(self):
        f = np.zeros((360, 640, 3), "u1")
        f[:] = [240, 170, 50]
        self.assertEqual(passenger(f), [0, None])
        f[235:245, 300:320] = [188, 42, 37]
        self.assertEqual(passenger(f), [200, 239.5])

    def test_reject_dark_lamp_or_stuck_reflection(self):
        n = sum(b - a for group in RUNS.values() for _, a, b in group)
        q = {
            "join": 0,
            "lamps": {i: [18, 70, 31] for i in range(16)},
            "scarlet": {
                4308: [0, None],
                4349: [61, 291],
                4355: [234, 267],
                4368: [900, 222],
                4498: [5000, 191],
            },
            "drift": [2.0] * n,
        }
        verify(q, True)
        for key, wrong in [
            ("lamps", {**q["lamps"], 11: [-1, 2, 0]}),
            ("lamps", {**q["lamps"], 11: [-152, 28, -128]}),
            ("lamps", {**q["lamps"], 11: [180, 0, 0]}),
            ("join", 8),
            ("scarlet", {**q["scarlet"], 4368: [510, 278]}),
            ("drift", [2.0] * (n - 1)),
        ]:
            with self.assertRaises(ValueError):
                verify({**q, key: wrong}, True)
