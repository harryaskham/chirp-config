import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import wave

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import revisionmap as rm  # noqa: E402


class TestRevisions(unittest.TestCase):
    def test_span_edges_stereo_tail_and_silence(self):
        a = np.ones((63, 2)) * .25
        a[20:30] = 0
        b = a.copy()
        b[:10, 1] *= -1
        b[50:60] *= .999
        r = rm.compare(a, b[:62], 10)
        self.assertEqual(r['lengths_s'], [6.3, 6.2])
        self.assertEqual(r['active_s'], 5)
        self.assertEqual(r['identical_s'], 3)
        self.assertEqual(r['longest_identical'], [3, 5])
        self.assertEqual(r['changed'], [[0, 1], [5, 6]])
        self.assertEqual(r['below_minus40_s'], 4)
        self.assertEqual(r['at_least_minus20'], [[0, 1]])

    def test_added_or_removed_sound_is_a_change_both_ways(self):
        a = np.ones((10, 2)) * .1
        b = a * 0
        self.assertEqual(rm.compare(a, b, 5), rm.compare(b, a, 5))
        self.assertEqual(rm.compare(a, b, 5)['at_least_minus20_s'], 2)
        self.assertIsNone(rm.compare(a, b, 5)['longest_identical'])
        self.assertEqual(rm.compare(a, a, 5)['changed'], [])

    def test_reject_empty_nonfinite_and_channel_changes(self):
        a = np.zeros((10, 2))
        for b in (a, a[:3], a[:, :1], a + np.nan):
            with self.assertRaises(ValueError):
                rm.compare(a, b, 5)

    def test_score_text_is_not_the_performance(self):
        a = {'tempo': 120, 'tracks': [{'name': 'x', 'score': 'A3'}, {'name': 'y', 'gen': 'walk'}]}
        b = {'tempo': 90, 'tracks': [{'name': 'x', 'score': 'A3', 'gain': '-3dB'}, {'name': 'z', 'score': 'C4'}]}
        self.assertEqual(rm.scores(a, b), dict(identical_scores=1, old_scores=1, removed=['y'], added=['z'], same_tempo_map=False))

    def test_two_seeds_checked_against_source_pcm(self):
        with tempfile.TemporaryDirectory() as td:
            d = Path(td)
            (d / 'song.yaml').write_text(json.dumps({'meta': {'title': 'Song'}, 'tracks': []}))
            for seed, name in [(0, 's0'), (11, 'Song')]:
                pcm = np.full(8000, 500 + seed, dtype='<i2').tobytes()
                with wave.open(str(d / 'tmp.wav'), 'wb') as w:
                    w.setparams((1, 2, 8000, 0, 'NONE', ''))
                    w.writeframes(pcm)
                subprocess.run(['ffmpeg', '-v', 'error', '-i', d / 'tmp.wav', d / (name + '.flac')], check=True)
                (d / f's{seed}.wav.hash').write_text('SHA256=' + hashlib.sha256(pcm).hexdigest())
            self.assertEqual(rm.report(d, d)['prints']['seed 11']['identical_s'], 1)
            self.assertEqual(rm.report(d / 's0.flac', d / 'Song.flac')['prints']['audio']['identical_s'], 0)
            (d / 's11.wav.hash').write_text((d / 's0.wav.hash').read_text())
            with self.assertRaisesRegex(ValueError, 's11.wav.hash'):
                rm.report(d, d)
