from unittest import TestCase

import numpy as np
from filament import aperture, excite, winding
from pylons import Capital, filament


class Filament(TestCase):
    def test_integral(self):
        # Two short ramps and a slot, all in the first 1/60 s.
        points = [("0b", 0), ("0.01b", 1), ("0.02b", 1), ("0.03b", 0)]
        np.testing.assert_allclose(aperture(points, 4), [0.5, 0, 0, 0])
        with self.assertRaises(ValueError):
            aperture(points[::-1], 4)

    def test_shutter(self):
        model = Capital()
        base = np.zeros((13200, 46), "f4")
        base[:, 0] = np.arange(13200) / 100
        self.assertIs(winding(None, {"events": {}}, base), base)

        def hit(k, note, length):
            return (k * 800, (k + length) * 800, note, 116)

        events = {
            "shutter": [hit(j, 54, 88) for j in (11500, 11900, 12300)],
            "field": [hit(11500, 42, 31)],
            "jawL": [hit(11906, 42, 15)],
            "ripcord": [hit(12306, 42, 10)],
            "striker": [
                hit(12444, 60, 5),
                hit(12569, 71, 6),
                hit(12644, 72, 4),
                hit(12663, 71, 6),
            ],
        }
        points = [
            ("0b", 0),
            ("460b", 0),
            ("460.02b", 0.8),
            ("460.03b", 0.8),
            ("460.04b", 0),
        ]
        x = np.column_stack((base, excite(events, points, len(base))))
        self.assertTrue(np.isfinite(x).all())
        self.assertFalse(x[:11479, 46:].any())
        self.assertFalse(x[12800:, 46:].any())
        self.assertGreater(x[11500, 49], 0.4)
        self.assertEqual(x[11501, 49], 0)
        self.assertLess(x[11510, 47], x[11916, 47])
        self.assertLess(x[11916, 47], x[12316, 47])
        self.assertGreater(x[12444, 51], 0)
        self.assertLess(x[12569, 51], 0)
        for k in [11523, 11915, 12303, 12444, 12650, 12673]:
            m = model.make(x[k])
            self.assertLessEqual(len(m), 6000)
            self.assertGreater(m[:, 3:6].min(), 0)
            self.assertEqual((m[:, 9] == 6).sum(), 288)
            for links in filament(x[k])[:3]:
                r = 0.5 * (links[:, 3] - 0.008)
                half = np.column_stack(
                    (r * np.cos(links[:, 6]), r * np.sin(links[:, 6]))
                )
                starts = links[:, :2] - half
                ends = links[:, :2] + half
                np.testing.assert_allclose(starts[1:], ends[:-1], atol=1e-6)
        for k in [0, 10441, 11400, 12800, 13100]:
            np.testing.assert_array_equal(model.make(base[k]), model.make(x[k]))
