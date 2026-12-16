"""A known exponential, an abrupt echo and wet-only input validation."""
from pathlib import Path
import sys
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import returnbench as r  # noqa: E402


class TestReturns(unittest.TestCase):
    def test_decay_and_fold(self):
        sr = 24000
        mono = np.random.default_rng(71).normal(size=sr * 3) * 10 ** (-3 * np.arange(sr * 3) / sr / 1.5)
        h = np.column_stack([mono, mono])
        m = r.measure(np.pad(h, ((sr // 40, 0), (0, 0))), sr)
        self.assertAlmostEqual(m['arrival_ms'], 25, delta=.1)
        self.assertEqual(m['fold_db'], 0)
        self.assertAlmostEqual(m['density'], 1, delta=.08)
        for fit in m['t20'].values():
            self.assertAlmostEqual(fit['seconds'], 1.5, delta=.12)
            self.assertGreater(fit['r2'], .97)
        h[:, 1] *= -1
        self.assertLess(r.measure(h, sr)['fold_db'], -100)

    def test_no_tail_and_incomplete(self):
        x = np.zeros((24000, 2))
        with self.assertRaises(ValueError):
            r.measure(x, 24000)
        x[0] = 1
        m = r.measure(x, 24000)
        for field in ('c80_db', 'fold_db', 'density'):
            self.assertIsNone(m[field])
        self.assertIsNone(r.t20(x, 24000))
        self.assertIsNone(r.t20(np.ones_like(x), 24000))

    def test_reject_dry_path(self):
        for text in ('plate', 'plate mix=0', 'plate mix=.99', '{"type":"plate","mix":0.4}'):
            with self.assertRaises(ValueError):
                r.wet(text)
        self.assertEqual(r.wet('plate mix=1.0'), 'plate mix=1.0')
        self.assertEqual(r.wet('{"type":"plate","mix":1}')['type'], 'plate')


if __name__ == '__main__':
    unittest.main()
