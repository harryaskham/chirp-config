"""Cross-song timing and geometry. No graphics context or album render needed."""

import json
import unittest
from pathlib import Path

import numpy as np
from casting import CAST, Mould
from daily import span
from fold import Paper
from foundry import SHOTS, camera
from knife import CUTS, exposure_clock, pose, with_reflection


class Daily(unittest.TestCase):
    def test_edges(self):
        album = json.loads(Path(__file__).with_name("r02.json").read_text())
        for song, (frames, pcm) in enumerate(
            ((11200, 8960000), (12000, 9600000), (11631, 9304615)), 3
        ):
            track = album["tracks"][song - 1]
            self.assertEqual(span(track, 0, track["bars"]), (0, frames, pcm))
            stop = 0
            for k in range(track["bars"]):
                start, end, _ = span(track, k, k + 1)
                self.assertEqual(start, stop)
                self.assertLessEqual(
                    abs(start - k * 60 * 60 * track["beats_per_bar"] / track["bpm"]),
                    0.51,
                )
                stop = end
            self.assertEqual(stop, frames)
            # Album inserts get their own boundaries; a fractional frame stays local.
            needed = round(track["album_end"] / 1600) - round(
                track["album_start"] / 1600
            )
            self.assertLessEqual(needed, (frames + 1) // 2)

    def test_foundry(self):
        v, ix = Mould().build()
        self.assertTrue(np.isfinite(v).all())
        self.assertEqual(len(ix), 156828 * 3)
        self.assertLess(ix.max(), len(v))
        self.assertGreaterEqual(ix.min(), 0)
        triangles = v[ix].reshape(-1, 3, 11)
        cast = triangles[triangles[:, 0, 7] == CAST]
        self.assertGreater(len(cast), 10000)
        np.testing.assert_allclose(
            cast[:, 0, 8:], cast[:, :, :3].mean(axis=1), atol=1e-6
        )
        np.testing.assert_array_equal(cast[:, 0, 8:], cast[:, 2, 8:])
        np.testing.assert_allclose(np.linalg.norm(v[:, 3:6], axis=1), 1, atol=1e-6)

    def test_sync_with_louder_neighbour(self):
        from inspect_cut import lag

        x = np.random.default_rng(45).normal(size=2400)
        for shift in (-220, 0, 76):
            region = np.zeros(8400)
            offset = 3000 + shift
            region[offset : offset + len(x)] = x
            # A louder, distorted echo would win an unnormalised dot product.
            region[:2400] = 9 * np.tanh(x)
            delta, score = lag(x, region)
            self.assertEqual(delta, shift)
            self.assertAlmostEqual(score, 1.0)

    def test_feathers(self):
        v = Paper().build().reshape(-1, 3, 11)
        self.assertEqual(len(v), 596)
        np.testing.assert_array_equal(
            v[:, :, 3:6], np.broadcast_to(np.eye(3), v[:, :, 3:6].shape)
        )
        self.assertEqual(set(v[:, 0, 7]), set(range(-17, 18)) - {0})
        for tag in range(4, 18):
            for side in (-1, 1):
                shaft = v[v[:, 0, 7] == side * tag, :, 8:]
                self.assertEqual(shaft.shape, (6, 3, 3))
                np.testing.assert_allclose(shaft[0, 0], 0, atol=1e-6)
                np.testing.assert_allclose(shaft[1, 2, [0, 2]], [1, 0], atol=1e-6)
        self.assertTrue(np.isfinite(v).all())

    def test_broken_wing(self):
        from plummet import unpin

        base = np.zeros((11631, 33), dtype="f4")
        base[:, 0] = exposure_clock(len(base))
        self.assertIs(unpin(base, {}), base)
        picks = [
            (k * 800 + 211, k * 800 + 3800, key, 119)
            for k, key in [(4766, 71), (4800, 67), (4835, 62), (4870, 55)]
        ]
        table = unpin(
            base,
            {
                "plummet": [(3795519, 3906288, 74, 123)],
                "barb": picks,
                "counterweight": [
                    (3947423, 3955269, 35, 121),
                    (3947538, 3955269, 42, 121),
                ],
            },
        )
        for j, (sample, _, key, _) in enumerate(picks):
            k = round(sample / 800)
            self.assertLess(table[k - 1, 33 + j], 0)
            self.assertEqual(table[k, 33 + j], 0)
            self.assertAlmostEqual(table[k, 38], (74 - key) / 19, places=5)
        self.assertFalse(table[:4744, 37:].any())
        self.assertFalse(table[base[:, 0] >= 36, 37:].any())
        self.assertTrue(np.all(table[4955, 39:] == 1))

    def test_knife_edit(self):
        track = json.loads(Path(__file__).with_name("r04.json").read_text())["tracks"][
            4
        ]
        bars = exposure_clock(11631).astype("f4")
        for i, cut in enumerate(CUTS):
            first = span(track, cut[0], 84)[0]
            self.assertEqual(np.searchsorted(bars, cut[0]), first)
            self.assertEqual(pose(np.r_[bars[first], np.zeros(19)])[2][3], i)

    def test_water_clock(self):
        src = np.zeros((11631, 20), dtype="f4")
        src[:, 1] = np.arange(len(src))
        src[:, 0] = src[:, 1] * 104 / 14400
        water = with_reflection(src)
        np.testing.assert_array_equal(water[:, :20], src)
        for bar, delta, lost in [
            (14, -17, 0),
            (27, 0, 1),
            (42, 17, 0),
            (48, 35, 1),
            (54, 35, 0),
            (66, 0, 1),
        ]:
            i = round((bar + 0.4) * 14400 / 104)
            self.assertEqual(pose(water[i])[2][1], 5)
            self.assertEqual(water[i, 32], lost)
            np.testing.assert_array_equal(water[i, 20:32], src[i + delta, :12])
        self.assertEqual(water[0, 21], 0)

    def test_lenses(self):
        for cuts, total, lens in [(SHOTS, 100, camera), (CUTS, 84, pose)]:
            edges = [c[0] for c in cuts] + [total]
            self.assertEqual(edges[0], 0)
            self.assertTrue(np.all((np.diff(edges) > 0) & (np.diff(edges) <= 4)))
            for bar in edges[:-1]:
                for s in (0.0, 0.999):
                    position, orientation, *_ = lens(np.array([bar + s] + [s] * 23))
                    self.assertTrue(np.isfinite(position).all())
                    np.testing.assert_allclose(
                        orientation @ orientation.T, np.eye(3), atol=1.0e-6
                    )


if __name__ == "__main__":
    unittest.main()
