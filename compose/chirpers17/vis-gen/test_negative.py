"""Clock and AVC-copy regressions. No GL device, published inputs or music required."""

import shutil
import subprocess
import tempfile
import unittest
import wave
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from master import chapters, verify_entries
from negative import clock, copy_video, exact, require_new, video
from reprise import crush, ring


class Printing(unittest.TestCase):
    def test_fall(self):
        # The two bright banks do not move together until the later bend.
        events = {
            name: []
            for name in ("ballast", "crosscut", "ratchetbar", "keyway", "broach")
        }
        events["crosscut"] = [(5600 * 800, 5607 * 800, 41, 127)]
        events["ballast"] = [(6000 * 800, 6010 * 800, 29, 127)]
        s = crush(np.zeros((6600, 52)), events)
        self.assertEqual(s[5599, 5], 0)
        self.assertAlmostEqual(s[5600, 5], 0.85)
        self.assertEqual(s[5600, 4], 0)
        self.assertEqual(s[5588, 22], s[5600, 5])
        self.assertLess(s[6000, 2], -0.5)
        self.assertEqual(s[5988, 20], s[6000, 2])
        self.assertEqual(s[6000, 20], s[6012, 2])
        self.assertEqual(np.count_nonzero(s[:5588]), 0)

    def test_exposure(self):
        a = ring([(32 * 800 + 410, 27410, 40, 127)], 36, 4)
        self.assertEqual(a[32], 0)
        self.assertEqual(a[33], 1)
        self.assertGreater(a[34], a[35])

    def test_boundaries(self):
        steps = [
            9340541,
            9452308,
            8960000,
            9600000,
            9304615,
            9487059,
            9360000,
            11379512,
            10080000,
            10560000,
        ]
        reel = SimpleNamespace(
            step=800,
            cues={"live_frames": sum(steps)},
            tracks=[
                {"album_start": sum(steps[:i]), "frames": n}
                for i, n in enumerate(steps)
            ],
        )
        self.assertEqual(clock(reel, 2), (11815, 11816))
        self.assertEqual(clock(reel, 8), (14224, 14225))
        self.assertEqual(clock(reel, 10), (13201, 13200))
        self.assertEqual(sum(clock(reel, i)[0] for i in range(1, 11)), 121906)

    def test_volatile_sections(self):
        import json

        from projection import Review, measure, runs

        cues = json.loads(Path(__file__).with_name("r05.json").read_bytes())
        screen = Review(SimpleNamespace(cues=cues, tracks=cues["tracks"], step=800))
        self.assertEqual(len(screen.probes), 120)
        self.assertEqual(len(set(screen.probes.values())), 120)
        width, height = screen.sheet.size
        self.assertTrue(
            all(
                x + 224 <= width and y + 126 <= height
                for x, y in screen.probes.values()
            )
        )
        self.assertEqual(runs([True, True, False, True]), [[0, 2], [3, 4]])
        self.assertEqual(runs([False, False]), [])
        self.assertEqual(measure(np.full((126, 224, 3), 255, "u1")).min(), 255)

    def test_visor(self):
        from projection import check_visor, last_light

        pcm = np.zeros((11770 * 800 + 1, 2), "f4")
        pcm[-1, :] = 1.0
        x = np.zeros((11859, 4, 4), "u1")
        x[11770] = 27
        x[11787, 1, 1] = 117
        x[11818] = 4
        check_visor(last_light(pcm, x))
        x[11787, 1, 1] = 0
        with self.assertRaises(ValueError):
            check_visor(last_light(pcm, x))

    def test_motion_lag(self):
        from register import check, match

        x = np.random.default_rng(21).integers(0, 130, (61, 18, 32), dtype="u1")
        check(match(x, x + 22))
        for shift in (-2, -1, 1, 2):
            q = match(x, np.roll(x, shift, axis=0))
            self.assertEqual(q["lag"], -shift)
            with self.assertRaises(ValueError):
                check(q)
        with self.assertRaises(ValueError):
            check(match(x, np.zeros_like(x)))

    def test_protect(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "new"
            require_new(p)
            p.symlink_to("absent")
            with self.assertRaises(ValueError):
                require_new(p)

    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "ffmpeg")
    def test_copy(self):
        with tempfile.TemporaryDirectory() as d:
            demo(Path(d), [53, 121, 123, 67])


def demo(root, lengths):
    paths = []
    tracks = []
    start = 0
    for i, n in enumerate(lengths):
        path = root / f"song{i:02d}.mp4"
        paths.append(path)
        tracks.append(
            {"title": f"Test {i}", "album_start": start, "album_end": start + 800 * n}
        )
        start += 800 * n
        with video(subprocess.PIPE, 64, 36, path) as proc:
            for k in range(n):
                proc.stdin.write(bytes([i * 7, k % 255, 128]) * 64 * 36)
        if proc.returncode:
            raise RuntimeError("ffmpeg")
    meta = root / "chapters.ffmeta"
    wav = root / "audio.wav"
    out = root / "copy.mp4"
    chapters(SimpleNamespace(tracks=tracks), meta)
    with wave.open(str(wav), "wb") as dest:
        dest.setparams((2, 2, 48000, 0, "NONE", ""))
        for n in lengths:
            dest.writeframesraw(bytes(n * 800 * 4))
    copy_video(paths, wav, meta, out)
    verify_entries(out, lengths)
    exact(paths, lengths, out)
    with unittest.TestCase().assertRaises(ValueError):
        exact(paths[::-1], lengths[::-1], out)
