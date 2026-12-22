from unittest import TestCase

import numpy as np
from assay import check, project, thread
from burin import engrave, mesh
from effigy import CHORD, ENTER, EXIT, REVERSE, camera, tools


def performance():
    def event(t, n=33, d=14):
        return (round((ENTER + t) * 800), round((ENTER + t + d) * 800), n, 127)

    e = {name: [] for name in ["wire", "flame", "keel", "stepper", "snare", "teeth"]}
    e.update(
        bronze=[event(30 * i, CHORD[(i + i // 4) % 4]) for i in range(24)],
        kick=[event(i) for i in range(0, 480, 60)],
        bellplate=[event(0), event(480)],
        weight=[event(i) for i in range(480, 720, 30)],
        taper=[event(i) for i in (240, 260, 270, 300, 320, 330)],
        bowedrim=[event(360, 59, 48)],
        clapperhead=[event(330.15)],
    )
    t = {
        "taper": {"score": " ".join(["R/1b B1/.5b^curl=-2.14>-.82>.23>0>-.28"] * 6)},
        "bowedrim": {
            "score": "B3/1.66b^push=.06>.44>.99>.89>.12^lift=-.28>0>.13>0>-.02"
        },
    }
    return e, t


class Effigy(TestCase):
    def test_press_in_four_quarters(self):
        a = tools(*performance())
        self.assertEqual(a.shape, (EXIT - ENTER, 8, 4))
        self.assertTrue(np.isfinite(a).all())
        self.assertEqual(
            a[::30, 1].argmax(axis=1).tolist(),
            [0, 1, 2, 3, 1, 2, 3, 0, 2, 3, 0, 1, 3, 0, 1, 2, 0, 1, 2, 3, 1, 2, 3, 0],
        )
        self.assertTrue((np.diff(a[:, 2], axis=0) >= 0).all())
        for i in range(4):
            np.testing.assert_array_equal(
                a[119 + i * 120, 2], np.full(4, (i + 1) * 0.25)
            )
        np.testing.assert_array_equal(a[REVERSE - ENTER :, 2], 1)
        self.assertEqual(np.flatnonzero(np.diff(a[:, 0, 3])).tolist(), [479])
        self.assertGreater(a[480, 7, 0], 0)
        self.assertEqual(a[513, 7, 0], 1)
        self.assertEqual(a[-1, 6, 2], 1)

    def test_one_blow(self):
        a = tools(*performance())
        self.assertEqual(a[239, 5, 0], 0)
        self.assertLess(a[240, 5, 0], -1.8)
        self.assertAlmostEqual(a[298, 5, 2], 0.5)
        self.assertEqual(a[337, 5, 2], 1)
        self.assertEqual(a[329, 5, 3], 0)
        self.assertEqual(a[330, 5, 3], 1)
        self.assertLess(a[360, 6, 1], -0.2)
        self.assertGreater(a[384, 6, 0], 0.94)
        self.assertLess(a[410, 6, 0], 0.09)

    def test_cannot_swap_notes(self):
        for name in ["bronze", "clapperhead", "taper"]:
            e, t = performance()
            e[name].pop()
            with self.assertRaises(ValueError):
                tools(e, t)
        e, t = performance()
        e["bronze"][4] = e["bronze"][0]
        with self.assertRaisesRegex(ValueError, "cantus"):
            tools(e, t)

    def test_lights_in_frame(self):
        a = tools(*performance())
        for row in a[120:480:30]:
            j = row[1].argmax()
            eye, basis, lens = camera(row)
            np.testing.assert_allclose(basis @ basis.T, np.eye(3), atol=1e-6)
            self.assertGreater(eye[2], 2)
            self.assertGreater(lens, 1)
            x, y = project(
                row, -0.937 if j < 2 else 0.937, 0.469 if j % 2 == 0 else -0.469, 0.13
            )
            self.assertTrue(20 < x < 620 and 20 < y < 340)

    def test_plate(self):
        v, i = mesh(496, 310)
        self.assertEqual(v.shape, (497 * 311, 2))
        self.assertEqual(len(i) // 3, 307520)
        a, b, c = v[i].reshape(-1, 3, 2).transpose(1, 0, 2)
        ab = b - a
        ac = c - a
        area = (ab[:, 0] * ac[:, 1] - ab[:, 1] * ac[:, 0]) / 2
        self.assertGreater(area.min(), 0)
        self.assertAlmostEqual(area.sum(dtype=float), 1, places=6)
        x = np.asarray(engrave(768, 480))
        y = np.asarray(engrave(768, 480))
        np.testing.assert_array_equal(x, y)
        self.assertTrue((x.max((0, 1)) > 90).all())
        self.assertGreater(np.count_nonzero(x[:, :, 2]), 500)

    def test_follow_tear_not_rim(self):
        plate = np.zeros((100, 56), bool)
        plate[3:7, :] = True
        plate[21, 26:31] = True
        self.assertEqual(thread(plate), 0.0)
        plate[37:96, 19:22] = True
        plate[66:69] = False
        self.assertEqual(thread(plate), 0.63)

    def test_read_the_cast(self):
        good = {
            "seals": [33] * 12,
            "cracks": [370, 2100, 610],
            "sockets": [[15, 4], [220, 224], [260, 251]],
            "tears": [[0, 0], [0.28, 0.29], [0.61, 0.71]],
        }
        check(good)
        check({**good, "drift": [1.87] * 28})
        for bad in [[0.0] * 27, [2.0] * 27 + [6.91], [2.0] * 27 + [float("nan")]]:
            with self.assertRaisesRegex(ValueError, "drift"):
                check({**good, "drift": bad})
        for key, value in [
            ("seals", [64] * 11),
            ("cracks", [530, 540, 570]),
            ("sockets", [[0, 0], [230, 11], [310, 310]]),
            ("tears", [[0, 0], [0.5, 0.6], [0.4, 0.3]]),
        ]:
            with self.assertRaises(ValueError):
                check({**good, key: value})
