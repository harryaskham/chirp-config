import wave
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase

from album import Reel
from crossings import program
from daily import span
from master import entries
from parallax import START, STOP
from print import digest
from studies import section, soundtrack


class Crossings(TestCase):
    def test_bookends(self):
        with TemporaryDirectory() as folder:
            p = Path(folder)
            (p / "cues.json").write_bytes(
                Path(__file__).with_name("r04.json").read_bytes()
            )
            reel = Reel(p)
            shots = program(p)
            scenes = [section(reel, n, a, b) for n, a, b, *_ in shots]
            self.assertEqual([s["start"] for s in scenes], [6616, 8400])
            self.assertEqual([s["stop"] for s in scenes], [7492, 8900])
            self.assertEqual(shots[0][-1].keywords["rig"], p / "wheel" / "rig.npz")
            lengths = [s["stop"] - s["start"] for s in scenes]
            self.assertEqual(entries(lengths), [0, 876])
            self.assertEqual(sum(lengths), 1376)
            restart = span(reel.tracks[0], 68, 76)[1]
            self.assertEqual(restart - scenes[0]["start"], 779)
            self.assertEqual(
                [876 + v - scenes[1]["start"] for v in [START, STOP]], [1076, 1276]
            )

    def test_audio_is_ordered_unmodified_frames(self):
        # A different arbitrary L/R word per song and markers at both boundaries.
        with TemporaryDirectory() as folder:
            root = Path(folder)
            paths = {}
            for i in [1, 9]:
                d = root / f"bus{i}"
                d.mkdir()
                src = d / "mix.wav"
                with wave.open(str(src), "wb") as out:
                    out.setparams((2, 2, 48000, 0, "NONE", ""))
                    out.writeframes(
                        b"".join(bytes([k, i, k + 32, i + 8]) * 800 for k in range(6))
                    )
                paths[i] = (d, {"seed": 0, "audio_sha256": digest(src)})

            class Mock:
                def bus(self, i):
                    return paths[i]

            scenes = [
                {"track": i, "title": str(i), "start": a, "stop": b}
                for i, a, b in [(1, 2, 4), (9, 3, 6)]
            ]
            wav = root / "cross.wav"
            parts = soundtrack(Mock(), scenes, wav, root / "test.meta")
            self.assertEqual(parts[1]["album_start"], 1600)
            with wave.open(str(wav), "rb") as recording:
                self.assertEqual(recording.getnframes(), 4000)
                for i, k in [(1, 2), (1, 3), (9, 3), (9, 4), (9, 5)]:
                    self.assertEqual(
                        recording.readframes(800), bytes([k, i, k + 32, i + 8]) * 800
                    )
