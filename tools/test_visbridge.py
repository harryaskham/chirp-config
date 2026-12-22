"""Small synthetic fixtures; no live song, engine, GPU or Blender required."""

import csv
import json
import tempfile
import unittest
from pathlib import Path

import numpy as np
from scipy.io import wavfile
from visbridge import RATE, bake, digest, notes


class TestBridge(unittest.TestCase):
    def test_boundary_chord_and_staccato(self):
        starts = np.arange(0, 3200, 800)
        rows = notes(
            [
                [799, 800, 50, 127],
                [800, 810, 47, 100],
                [800, 1601, 60, 98],
                [3200, 3250, 52, 99],
            ],
            starts,
            starts + 800,
        )
        np.testing.assert_allclose(rows["hit"] * 127, [127, 100, 0, 0])
        np.testing.assert_allclose(rows["gate"] * 127, [127, 100, 98, 0])
        np.testing.assert_array_equal(rows["count"], [1, 3, 3, 3])
        np.testing.assert_array_equal(rows["key"], [50, 60, 60, 60])
        self.assertGreater(rows["pulse"][2], rows["pulse"][3])

    def test_trim_tempo_tail_pan_silence(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            wav = root / "input.wav"
            pcm = np.zeros((34000, 2), dtype=np.int16)
            pcm[24000:24001, 1] = 16384
            pcm[24801:, :] = 32767
            wavfile.write(wav, RATE, pcm)
            meta = {
                "samples": 24801,
                "tempo": [[0, 0, 0.5], [1, 0.5, 0.25]],
                "beats_per_bar": 3,
                "events": {"jaw": [[23999, 24001, 29, 127]]},
            }
            bake(meta, wav, root, 60)
            with (root / "frames.csv").open() as f:
                rows = list(csv.DictReader(f))
            self.assertEqual(len(rows), 32)
            self.assertEqual(rows[0]["frame"], "1")
            self.assertEqual(rows[0]["sample"], "0")
            self.assertEqual(rows[-1]["sample"], "24800")
            self.assertAlmostEqual(float(rows[30]["bar"]), 1 / 3)
            self.assertAlmostEqual(float(rows[31]["beat"]), 1 + 1 / 15)
            self.assertGreater(float(rows[30]["audio.pan"]), 0.9)
            self.assertEqual(float(rows[30]["audio.peak"]), 0.5)
            self.assertEqual(float(rows[31]["audio.peak"]), 0)
            self.assertEqual(float(rows[0]["audio.sub"]), 0)
            self.assertEqual(float(rows[29]["track.jaw.hit"]), 1)
            self.assertEqual(float(rows[30]["track.jaw.gate"]), 1)
            self.assertEqual(
                json.loads((root / "bus.json").read_text())["audio_sha256"],
                digest(root / "mix.wav"),
            )
            np.testing.assert_array_equal(
                wavfile.read(root / "mix.wav")[1], pcm[:24801]
            )
            with self.assertRaises(ValueError):
                bake({**meta, "samples": 34001}, wav, root, 60)


if __name__ == "__main__":
    unittest.main()
