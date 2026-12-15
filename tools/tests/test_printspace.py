import sys
from pathlib import Path
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import printspace as ps  # noqa: E402


class TestSpace(unittest.TestCase):
    def test_side_mid_and_timing(self):
        t = np.arange(ps.WINDOW) / ps.SR
        mid = 0.25 * np.sin(2 * np.pi * 440 * t)
        side = 0.125 * np.sin(2 * np.pi * 880 * t)
        stereo = np.column_stack([mid + side, mid - side])
        wide = ps.window_metrics(stereo)
        row = ps.describe([wide])
        self.assertAlmostEqual(row['body'], -6.02, places=2)
        self.assertAlmostEqual(row['width'], -6.02, places=2)
        self.assertEqual(row['motion'], 0)
        quiet = ps.window_metrics(stereo * 0.001)
        narrow = ps.window_metrics(np.column_stack([mid + side / 2, mid - side / 2]))
        both = ps.describe([quiet, wide, narrow])
        self.assertEqual((both['active'], both['wide_s'], both['narrow_s']), (2, 3, 6))
        self.assertAlmostEqual(both['motion'], 0.8 * 6.02, places=2)

    def test_contrast_and_crest_ignore_gain(self):
        t = np.arange(ps.WINDOW) / ps.SR
        x = np.column_stack([np.sin(2 * np.pi * 60 * t), np.sin(2 * np.pi * 90 * t)])
        row = ps.describe([ps.window_metrics(x), ps.window_metrics(x / 2)])
        self.assertAlmostEqual(row['contrast'], 0.8 * 6.02, places=2)
        self.assertAlmostEqual(row['attack'], 3.01, places=2)
        self.assertAlmostEqual(row['bass'], 0, places=2)
        with self.assertRaisesRegex(ValueError, 'no active'):
            ps.describe([ps.window_metrics(x * 0)])
