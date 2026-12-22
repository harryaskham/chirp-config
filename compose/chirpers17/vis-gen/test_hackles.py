"""Music, movement and negative controls for the Hounds portrait."""

import unittest
from unittest.mock import patch

import numpy as np
from hackles import CUTS, HERE, IN, OUT, camera, growl, snarl, turn
from pawlcheck import RUNS, blade, compare, verify
from wildwood import coppice
from wirehair import Dog


def quartet():
    # Independent clock and expression curves: preserve the actual gestures,
    # but put the high point on knot two to catch a simple note-on proxy.
    tracks = {}
    events = {}

    def add(name, series, token):
        events[name] = [[k * 800, (k + 12) * 800, p, 102] for k, p in series]
        tracks[name] = {"score": " ".join([token] * len(series)), "auto": {}}

    add(
        "pack",
        [(5840 + j * 160, [57, 52][j % 2]) for j in range(6)],
        "A3/1^mouth=.1>.97>.16^fall=-.5>0>0",
    )
    add(
        "knuckle", [(5921 + j * 15, 42) for j in range(15)], "F#2/1^recoil=13>0^hit=1>0"
    )
    add(
        "breath",
        [(5778 + j * 19, 45) for j in range(15)],
        "A2/1^grit=.1>.86>0^scoop=1.8>0",
    )
    add(
        "snap",
        [(k, 54) for k in [*range(6400, 6560, 10), *range(6560, 6670, 5)]],
        "F#3/1",
    )
    add("chain", [(5760, 42), (6035, 49)], "F#2/1")
    add("padlock", [(5950, 31)], "G1/1^snarl=.1>.79>0^slip=4>0>-2")
    add("drag", [(6054, 57)], "A3/1^slack=1>0^slide=1>0")
    add("throat", [(6135, 45)], "A2/1^grit=.93>0^scoop=-2.6>0")
    for key, lane in [("breath", "muzzle"), ("padlock", "near"), ("throat", "lips")]:
        tracks[key]["auto"][lane] = {"points": [["288b", 0.0], ["336b", 1.0]]}
    return events, tracks


class Hackles(unittest.TestCase):
    def setUp(self):
        self.events, self.tracks = quartet()
        self.rows = snarl(self.events, self.tracks)

    def test_pawls(self):
        roll = self.rows[:, 7, 0]
        self.assertEqual(
            np.flatnonzero(np.diff(roll)).tolist(),
            [v - IN - 1 for v in [*range(6400, 6560, 10), *range(6560, 6670, 5)]],
        )
        self.assertEqual(self.rows[-1, 5, 0], 38)
        self.assertTrue(np.all(self.rows[6666 - IN :, 8] == 0))
        self.assertEqual(self.rows[6665 - IN, 6, 3], 0)
        self.assertEqual(self.rows[6686 - IN, 6, 3], 1)

    def test_mistimed_roll(self):
        self.events["snap"][23][0] += 800
        with self.assertRaises(ValueError):
            snarl(self.events, self.tracks)

    def test_wrong_call(self):
        self.events["pack"][1][2] = 57
        with self.assertRaises(ValueError):
            snarl(self.events, self.tracks)

    def test_expressions(self):
        a = self.rows
        self.assertEqual(a[17, 0, 1], 0)
        self.assertGreater(a[18, 0, 2], 1.6)
        self.assertGreater(a[85, 1, 0], a[80, 1, 0] + 0.45)
        self.assertGreater(a[85, 8, 0], a[80, 8, 0] + 0.25)
        self.assertAlmostEqual(a[0, 6, 1], 0.5 / 960, places=6)
        self.assertGreater(a[0, 4, 2], 0.79)
        self.assertEqual(a[0, 4, 3], 0)
        self.assertGreater(a[6035 - IN, 4, 3], 0.79)
        self.assertGreater(a[5921 - IN, 2, 0], 0.79)
        self.assertGreater(a[5936 - IN, 2, 1], 0.79)

    def test_framing(self):
        self.assertEqual(self.rows.shape, (OUT - IN, 9, 4))
        self.assertEqual(
            [IN, *list(np.flatnonzero(np.diff(self.rows[:, 7, 3])) + IN + 1)],
            list(CUTS),
        )
        for k in [*CUTS, OUT - 1, 6658, 6200]:
            a = self.rows[k - IN]
            eye, axis, l = camera(k, a)
            self.assertTrue(np.isfinite(eye).all())
            self.assertGreater(l, 1.2)
            for mat in (axis, turn(a)):
                np.testing.assert_allclose(mat @ mat.T, np.eye(3), atol=2e-6)

    def test_parent_splice(self):
        parent = [object() for _ in range(11200)]
        with (
            patch("hackles.corner", return_value=parent),
            patch("hackles.json.loads", return_value={"tracks": []}),
            patch("hackles.snarl", return_value=self.rows),
            patch("pathlib.Path.read_bytes", return_value=b""),
        ):

            class Stub:
                root = HERE

                def bus(self, _):
                    return None, {"events": {}}

            seq = growl(Stub())
        for k, (raw, extra) in enumerate(seq):
            self.assertIs(raw, parent[k])
            self.assertEqual(extra is not None, IN <= k < OUT)

    def test_mask(self):
        v, i = Dog().build()
        self.assertEqual((len(v), len(i) // 3), (207752, 256670))
        self.assertTrue(np.isfinite(v).all())
        self.assertLess(i.max(), len(v))
        np.testing.assert_allclose(np.linalg.norm(v[:, 3:6], axis=1), 1, atol=1e-5)
        self.assertEqual(set(v[:, 7]), set(range(9)))
        np.testing.assert_array_equal(np.unique(v[v[:, 6] == 6, 8]), [-1, 1])
        self.assertGreaterEqual(abs(v[v[:, 7] == 5, 0]).max(), 8)
        self.assertEqual(np.unique(v[v[:, 7] == 6, 8]).size, 46)

    def test_planes(self):
        tree = coppice()
        self.assertEqual(tree.size, (3200, 1536))
        self.assertEqual(tree.getextrema(), ((0, 255),) * 3)
        m = np.asarray(tree)
        self.assertFalse(np.array_equal(m[:, :, 0], m[:, :, 2]))

    def test_blade_banks(self):
        im = np.zeros((360, 640, 3), "u1")
        im[352:358, :, 0] = 205
        self.assertGreater(blade(0, im), 180)
        self.assertEqual(blade(1, im), 0)
        self.assertEqual(blade(2, im), 0)

    def test_jam(self):
        a = np.zeros((32, 32, 3), "i2")
        b = a.copy()
        b[12:24, 12:24] = 178
        self.assertEqual(compare(a, b, b), [144, 178.0, 0.0])
        with self.assertRaises(ValueError):
            compare(a, a, b)

    def test_delivery(self):
        q = {
            "iron": [
                [k, 112, 93] for k in [*range(6400, 6560, 10), *range(6560, 6670, 5)]
            ],
            "eye": {
                6666: [25] * 4,
                6695: [212, 215, 77, 213],
                6718: [214, 218, 72, 202],
            },
            "drift": dict.fromkeys(
                range(4 + sum(end - keep for _, keep, end in RUNS)), 2.9
            ),
            "jaw": {key: [502, 5.0, 71.0] for key in range(4)},
        }
        verify(q, True)
        for name, bad in [
            ("iron", q["iron"][:-1]),
            ("iron", [[6400, 122, -36], *q["iron"][1:]]),
            ("eye", {**q["eye"], 6695: [213] * 4}),
            ("eye", {**q["eye"], 6666: q["eye"][6718]}),
            ("jaw", {**q["jaw"], 3: [233, 67.0, 3.0]}),
            ("drift", {**q["drift"], 12: 7.0}),
        ]:
            with self.assertRaises(ValueError):
                verify({**q, name: bad}, True)
