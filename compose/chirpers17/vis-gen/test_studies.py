import shutil
import wave
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase, skipUnless

import numpy as np
from album import Reel
from print import digest
from studies import PROGRAM, encode, section, soundtrack, verify


class Studies(TestCase):
    def test_original_clock(self):
        with TemporaryDirectory() as folder:
            p = Path(folder)
            (p / "cues.json").write_bytes(
                Path(__file__).with_name("study-9dbde65b5.json").read_bytes()
            )
            r = Reel(p)
            scenes = [section(r, i, a, b) for i, a, b, *_ in PROGRAM]
            self.assertEqual([s["start"] for s in scenes], [4800, 2000, 4708, 11400])
            self.assertEqual([s["stop"] for s in scenes], [6092, 2240, 4985, 12800])

    @skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "needs ffmpeg")
    def test_four_miniatures(self):
        rng = np.random.default_rng(97)
        with TemporaryDirectory() as folder:
            p = Path(folder)
            src = (
                rng.integers(-14000, 14000, size=75 * 800, dtype="<i2")
                .repeat(2)
                .tobytes()
            )
            with wave.open(str(p / "mix.wav"), "wb") as w:
                w.setparams((2, 2, 48000, 0, "NONE", ""))
                w.writeframes(src)

            class Bus:
                def bus(self, n):
                    return p, {"seed": 0, "audio_sha256": digest(p / "mix.wav")}

            # Same fractional milliseconds as the actual chapters and final sample.
            lengths = [62, 60, 61, 62]
            scenes = [
                {"track": i, "start": a, "stop": a + lengths[i], "title": str(i)}
                for i, a in enumerate([2, 5, 11, 1])
            ]
            wav = p / "proof.wav"
            meta = p / "proof.ffmeta"
            vid = p / "proof.mp4"
            parts = soundtrack(Bus(), scenes, wav, meta)
            with wave.open(str(wav), "rb") as w:
                for s, length in zip(scenes, lengths, strict=True):
                    self.assertEqual(
                        w.readframes(length * 800),
                        src[s["start"] * 3200 : s["stop"] * 3200],
                    )
            encode(
                (bytes([j % 256]) * 64 * 36 * 3 for j in range(sum(lengths))),
                64,
                wav,
                meta,
                lengths,
                vid,
            )
            data = verify(vid, parts, wav)
            self.assertEqual(data["chapter_pictures"], [0, 62, 122, 183])
            self.assertEqual(data["alignment"]["max_lag_samples"], 0)
