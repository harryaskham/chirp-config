import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
from unittest.mock import patch

import numpy as np
from scipy.io import wavfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import takepair as tp  # noqa: E402


class TestPair(unittest.TestCase):
    def setUp(self):
        wave = 0.3 * np.sin(2 * np.pi * 110 * np.arange(tp.SR) / tp.SR)
        self.x = np.column_stack([wave, wave])

    def test_level_not_shape_and_no_mono_rescue(self):
        y = self.x * [2, -2]
        views, rows = tp.match(self.x, y)
        self.assertAlmostEqual(rows[1]['trim_db'], -6.0206, places=3)
        self.assertLess(abs(rows[0]['matched_lufs'] - rows[1]['matched_lufs']), 0.01)
        self.assertEqual(rows[0]['mono_fold_db'], 0)
        self.assertLess(rows[1]['below_120hz_fold_db'], -90)
        self.assertFalse(views[1]['mono'].any())
        self.assertFalse(views[1]['small'].any())
        np.testing.assert_array_equal(views[0]['stereo'][:, 0], views[1]['stereo'][:, 0])

    def test_true_peak_controls_both(self):
        hot = self.x.copy()
        hot[100:102] = 1
        views, rows = tp.match(hot, self.x)
        self.assertTrue(all(r['trim_db'] < 0 for r in rows))
        for v in views:
            for audio in v.values():
                self.assertLess(tp.levels.true_peak(audio.astype(float) / 32768), 10 ** (-1 / 20))

    def test_silence_and_mismatched_lengths(self):
        with self.assertRaisesRegex(ValueError, 'programme'):
            tp.match(self.x, self.x * 0)
        with self.assertRaisesRegex(ValueError, 'equal-length'):
            tp.match(self.x[:-1], self.x)

    @unittest.skipUnless(shutil.which('ffmpeg'), 'needs ffmpeg')
    def test_blind_cue_and_receipt(self):
        with tempfile.TemporaryDirectory() as tmp:
            a, b, out = [Path(tmp) / s for s in ('a.wav', 'b.wav', 'pair')]
            wavfile.write(a, tp.SR, self.x.astype('f4'))
            wavfile.write(b, tp.SR, np.vstack([self.x * 0, self.x * 2]).astype('f4'))
            with patch.object(tp.secrets, 'randbelow', return_value=1):
                tp.make([a, b], [0, 1], 1, out)
            key = json.loads((out / 'key.json').read_text())
            self.assertEqual(key['A']['source'], str(b.resolve()))
            self.assertEqual(key['A']['at'], 1)
            rate, y = wavfile.read(out / 'stereo.wav')
            self.assertEqual(y.shape, (2 * rate + tp.GAP, 2))
            self.assertFalse(y[rate:-rate].any())
            np.testing.assert_allclose(y[:rate], y[-rate:], atol=1)
            with self.assertRaisesRegex(ValueError, 'fresh directory'):
                tp.make([a, b], [0, 1], 1, out)
            with self.assertRaisesRegex(ValueError, 'incomplete'):
                tp.excerpt(a, 0.5, 1)
