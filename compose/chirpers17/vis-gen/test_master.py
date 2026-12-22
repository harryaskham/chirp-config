import json
import shutil
import subprocess
import wave
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase, skipUnless

import numpy as np
from album import Reel
from check import inspect
from inspect_cut import alignment
from master import chapters, cuts, encode, sound, verify_entries
from strip import compare


class AlbumClock(TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.cues = json.loads(Path(__file__).with_name("r04.json").read_text())

    def reel(self):
        (self.root / "cues.json").write_text(json.dumps(self.cues))
        return Reel(self.root)

    def test_release_inputs(self):
        root = Path(__file__).parent
        release = json.loads((root / "r04-master.json").read_text())
        inputs = json.loads((root / "r04-inputs.json").read_text())
        self.assertEqual(release["config"], self.cues["config_sha"])
        self.assertEqual(inputs["config"], release["config"])
        self.assertEqual(release["pictures"], sum(cuts(self.reel())))
        self.assertEqual(
            release["chapter_pictures"],
            [round(t["album_start"] / 800) for t in self.cues["tracks"]],
        )
        for i, (plate, size) in enumerate(
            zip(release["sources"], cuts(self.reel()), strict=True)
        ):
            # The machine carries the last four bars of Teeth in its controls.
            signals = inputs["signals"][8:10] if i == 9 else [inputs["signals"][i]]
            self.assertEqual(plate["seed"], 0)
            self.assertEqual(plate["plans"], [s["plan"] for s in signals])
            self.assertEqual(plate["audio"], [s["audio"] for s in signals])
            self.assertEqual(plate["frames"], size)

    def test_real_positions(self):
        actual = cuts(self.reel())
        self.assertEqual(
            actual,
            [11676, 11815, 11200, 12000, 11631, 11859, 11700, 14224, 12600, 13201],
        )
        self.assertEqual(sum(actual), 121906)
        self.assertEqual(sum(actual[:-1]), round(86964035 / 800))

    @skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "media tools")
    def test_native_join(self):
        # 10 different cut residues and two source sizes. The last 35 samples
        # demand a partial picture. The test videos have no audio tracks.
        offset = 0
        paths = []
        sections = []
        for i, t in enumerate(self.cues["tracks"], 1):
            size = (t["frames"] - 1) % 800 + 1 + 60 * 800
            t.update(
                frames=size,
                album_start=offset,
                album_end=offset + size,
                sections=[
                    {
                        "start": 0,
                        "end": size,
                        "album_start": offset,
                        "album_end": offset + size,
                    }
                ],
            )
            sections.append({"name": t["title"], "start": offset, "end": offset + size})
            source = self.root / f"bus{i}"
            source.mkdir()
            samples = np.arange(size)
            tone = np.sin(samples * 0.071 + samples * samples * 0.000013) * 11000
            with wave.open(str(source / "mix.wav"), "wb") as w:
                w.setparams((2, 2, 48000, 0, "NONE", ""))
                w.writeframes(np.repeat(tone.astype("<i2"), 2).tobytes())
            offset += size
            path = self.root / f"v{i}.mp4"
            paths.append(path)
            dims = "128x72" if i == 5 else "160x90"
            subprocess.run(
                [
                    "ffmpeg",
                    "-v",
                    "error",
                    "-f",
                    "lavfi",
                    "-i",
                    f"color=c=0x{i * 23:02x}0000:s={dims}:r=60",
                    "-frames:v",
                    "61",
                    "-threads",
                    "1",
                    "-c:v",
                    "libx264",
                    str(path),
                ],
                check=True,
            )
        self.cues["live_frames"] = offset
        reel = self.reel()
        mix = self.root / "mix.wav"
        meta = self.root / "chapters.ffmeta"
        movie = self.root / "master.mp4"
        sound(reel, mix)
        chapters(reel, meta)
        encode(paths, cuts(reel), mix, meta, movie, 160, 16)
        self.assertEqual(inspect(reel, movie, 60)[0], sum(cuts(reel)))
        self.assertEqual(
            verify_entries(movie, cuts(reel)),
            [round(t["album_start"] / 800) for t in reel.tracks],
        )
        self.assertEqual(alignment(movie, mix, sections)["max_lag_samples"], 0)
        _, edges = compare(movie, paths, cuts(reel))
        self.assertEqual([x["at"] for x in edges], list(np.cumsum(cuts(reel))[:-1]))
        slipped = cuts(reel)
        slipped[0] -= 1
        slipped[1] += 1
        with self.assertRaisesRegex(ValueError, "cut 1 to 2"):
            compare(movie, paths, slipped)
        raw = subprocess.check_output(
            [
                "ffmpeg",
                "-v",
                "error",
                "-threads",
                "1",
                "-i",
                str(movie),
                "-map",
                "0:v:0",
                "-vf",
                "scale=2:2",
                "-pix_fmt",
                "rgb24",
                "-f",
                "rawvideo",
                "-",
            ]
        )
        red = np.frombuffer(raw, dtype="u1")[::12]
        np.testing.assert_allclose(
            red, np.repeat(23 * np.arange(1, 11), cuts(reel)), atol=5
        )
