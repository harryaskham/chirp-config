from unittest import TestCase

import numpy as np
from capstan import Foundry, camera
from drawing import drive, lane
from tensile import fork


def note(k, pitch=42, span=8):
    return [int(800 * k), int(800 * (k + span)), pitch, 127]


def contour(name, controls):
    return {"score": " ".join(f"R/1b F#2/1b^{name}={s}" for s in controls)}


def clutch(changes):
    return {"auto": {"letgo": {"points": [(f"{k / 20}b", v) for k, v in changes]}}}


class Drawing(TestCase):
    def test_match_cut(self):
        a = np.random.default_rng(103).integers(0, 110, size=(90, 120, 3), dtype="u1")
        b = np.roll(a * 2 + 12, (3, -2), axis=(0, 1))
        dx, dy, peak = fork(a, b, 60, 45)
        self.assertEqual((dx, dy), (-2, 3))
        self.assertAlmostEqual(peak, 1)
        self.assertLess(fork(a, np.zeros_like(b), 60, 45)[2], 0.01)

    def test_hardware(self):
        for hot, counts in [(False, (103076, 133488)), (True, (197138, 165640))]:
            p, ix = Foundry().build(hot)
            self.assertEqual((len(p), len(ix) // 3), counts)
            self.assertTrue(np.isfinite(p).all())
            self.assertEqual(set(p[:, 7]), {0, 3, 4, 6, 7} if hot else {0, 1, 2, 6, 7})
            np.testing.assert_allclose(np.linalg.norm(p[:, 3:6], axis=1), 1, atol=1e-5)
            a, b, c = p[ix, :3].reshape(-1, 3, 3).transpose(1, 0, 2)
            self.assertGreater(np.linalg.norm(np.cross(b - a, c - a), axis=1).min(), 0)
            for part in (6, 7):
                skin = p[(p[:, 7] == part) & (p[:, 6] < 1.5)]
                self.assertEqual(len(set(skin[:, 8])), 6)
                # Core and barbs have the copper material; only the core runs to the seam.
                core = p[(p[:, 7] == part) & (p[:, 6] == 2)]
                self.assertLess(np.abs(core[:, 0]).min(), 0.001)
                self.assertGreater(np.abs(core[:, 0]).max(), 4.8)

    def test_corner(self):
        tracks = {
            "burr": contour("grit=0>1^snag", ["7>0", "-2>7", "12>-1"]),
            "wire": clutch([(5440, 0), (5474, 0), (5475, 1)]),
            "fence": clutch([(5440, 1), (5474, 1), (5475, 0)]),
        }
        e = {
            "fence": [note(5440), note(5475)],
            "wire": [note(5440), note(5475)],
            "snap": [note(5460)],
            "burr": [note(5477.5 + 80 * i) for i in range(3)],
        }
        d = drive(3, e, tracks)
        self.assertEqual(d.shape, (320, 16))
        np.testing.assert_array_equal(d[0, 4:6], [0, 1])
        self.assertGreater(d[35, 4], 0.99)
        self.assertEqual(d[35, 5], 0)
        self.assertAlmostEqual(lane(tracks["wire"], np.array([5474]))[0], 0.5)
        self.assertEqual(np.flatnonzero(d[:, 2] > 0.99).tolist(), [38, 118, 198])
        self.assertGreater(d[38, 6], d[44, 6])
        self.assertLess(d[118, 6], d[124, 6])
        self.assertEqual(d[201, 8], 0)
        self.assertEqual(d[222, 8], 1)
        self.assertTrue((np.diff(d[:, 8]) >= 0).all())
        self.assertAlmostEqual(d[-1, 7], 1.55, places=6)
        e["burr"][1][2] = 41
        with self.assertRaisesRegex(ValueError, "three catches"):
            drive(3, e, tracks)

    def test_exchange(self):
        e = {
            "clapper": [note(2446.875 + 100 * i, 59) for i in range(3)],
            "quench": [],
            "press": [],
            "pawl": [note(2563.39)],
        }
        for i in range(3):
            for j, n in enumerate([42, 42, 41]):
                e[("quench", "press")[(i + j) % 2]].append(
                    note(2400 + 100 * i + j * 18.75, n)
                )
        tracks = {
            k: contour("thrust=1>.1^bend", ["0>1"] * len(v)) for k, v in e.items()
        }
        d = drive(10, e, tracks)
        self.assertEqual(d.shape, (400, 16))
        self.assertEqual(np.flatnonzero(d[:, 2] > 0.99).tolist(), [47, 147, 247])
        self.assertEqual(np.flatnonzero(d[:, 11] > 0.99).tolist(), [163])
        self.assertGreater(d[0, 8], 0.99)
        self.assertEqual(d[44, 8], 0)
        self.assertTrue((np.diff(d[:, 7]) >= 0).all())
        for row in d[::19]:
            _, basis, lens = camera(row)
            self.assertGreater(lens, 1)
            np.testing.assert_allclose(basis @ basis.T, np.eye(3), atol=1e-6)
        e["quench"][1][2] = 42
        with self.assertRaisesRegex(ValueError, "press exchange"):
            drive(10, e, tracks)
