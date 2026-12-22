from collections import Counter
from math import pi, sin
from unittest import TestCase

import numpy as np
from disco import shot
from moulting import (
    BURST,
    COUNT,
    ENTRY,
    OUT,
    RETURN,
    STEP,
    cells,
    cut,
    latches,
    portrait,
)


def attacks():
    def row(times, keys):
        return [
            (800 * t - 31, 800 * t + 6400, key, 107)
            for t, key in zip(times, keys, strict=True)
        ]

    return {
        "click": row(
            [9953, 9979, 9992, 10006, 10033, 10046, 10059, 10085, 10098, 10112],
            [33] * 10,
        ),
        "toms": row([10118, 10125, 10145, 10151, 10158], [54, 50, 45, 41, 37]),
        "neon": row(
            [10165, 10191, 10218, 10244, 10271, 10324, 10403, 10456, 10482, 10509],
            [57, 60, 59, 64, 57, 59, 60, 64, 57, 60],
        ),
        "beam": row([10390, 10416, 10443, 10469], [69, 72, 71, 76]),
        "sidekick": row([10429, 10535, 10588], [33] * 3),
        "spring": row(
            [10588, 10628, 10648, 10694, 10734, 10754, 10787],
            [35, 38, 37, 35, 38, 37, 33],
        ),
        "thumb": row([10178, 10205], [45, 48]),
    }


class Parquet(TestCase):
    def test_partition(self):
        area = 0
        for c, poly in cells(COUNT):
            delta = poly - c
            a, b = delta.T
            wedges = a * np.roll(b, -1) - b * np.roll(a, -1)
            self.assertTrue((wedges > 0).all())
            area += wedges.sum() / 2
            x, y = (np.roll(poly, -1, axis=0) - poly).T
            self.assertTrue((x * np.roll(y, -1) - y * np.roll(x, -1) > 0).all())
        self.assertAlmostEqual(area, 72 * sin(pi / 72), places=11)

    def test_solid(self):
        verts, sites = cut()
        self.assertTrue(np.isfinite(verts).all())
        self.assertEqual(sites.shape, (1224, 3))
        self.assertEqual(len(verts), 3 * 44280)
        self.assertTrue(np.all(np.linalg.norm(sites[:, :2], axis=1) > 0))
        triangles = verts.reshape(-1, 3, 8)
        a, b, c = triangles[:, :, 3:6].transpose(1, 0, 2)
        self.assertTrue((np.linalg.norm(np.cross(b - a, c - a), axis=1) > 0).all())
        self.assertEqual(set(verts[:, 7]), {0, 1, 2, 3})
        # Each physical edge has two opposite uses, including the back.
        self.assertTrue(np.all(triangles[:, :, :3] == triangles[:, :1, :3]))
        points = verts[:, :6].copy().view("V24").reshape(-1, 3).tolist()
        edges = Counter((p[j - 1], p[j]) for p in points for j in range(3))
        self.assertTrue(all(n == 1 and edges[b, a] == 1 for (a, b), n in edges.items()))

    def test_score(self):
        self.assertEqual(
            (ENTRY, STEP, BURST, RETURN, OUT), (9953, 10165, 10588, 10694, 10800)
        )
        e = attacks()
        p = latches(e)
        self.assertEqual(p.shape, (847, 20))
        self.assertTrue(np.isfinite(p).all())
        for voice, cols in [
            ("click", [2] * 10),
            ("toms", range(4, 9)),
            ("beam", [19] * 4),
            ("thumb", [13] * 2),
            ("spring", [18] * 7),
            ("sidekick", [14, 15, 16]),
        ]:
            for (a, *_), i in zip(e[voice], cols, strict=True):
                j = round(a / 800) - ENTRY
                self.assertGreater(p[j, i], p[j - 1, i])
        for i in [1, 4, 5, 6, 7, 8, 9, 10, 12, 17]:
            self.assertTrue((np.diff(p[:, i]) >= 0).all())
        self.assertLess(p[10286 - ENTRY, 9], 1)
        self.assertEqual(p[10287 - ENTRY, 9], 1)
        self.assertEqual(p[10587 - ENTRY, 17], 0)
        self.assertGreater(p[10588 - ENTRY, 17], 0)
        e["neon"].pop()
        with self.assertRaises(ValueError):
            latches(e)

    def test_cameras(self):
        s = np.zeros(20)
        for k in (ENTRY - 1, OUT):
            s[0] = k * 136 / 14400
            for a, b in zip(
                portrait(k, s, None, None), shot(s, None, None), strict=True
            ):
                np.testing.assert_array_equal(a, b)
        for k, count in [
            (ENTRY, 3),
            (STEP, 1),
            (BURST - 1, 1),
            (BURST, 5),
            (RETURN, 3),
        ]:
            _, cam, _, n, _ = portrait(k, s, None, None)
            self.assertEqual(n, count)
            np.testing.assert_allclose(cam @ cam.T, np.eye(3), atol=1e-6)
