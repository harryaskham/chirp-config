import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import numpy as np
from album import Reel
from daily import span
from fang import SHOTS, camera, score
from print import label
from quill import Rookery, quill
from rough import plates


class Flock(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)
        cues = Path(__file__).with_name("r03.json").read_text()
        (self.folder / "cues.json").write_text(cues)
        self.reel = Reel(self.folder)

    def test_forms(self):
        vertices, tri = quill()
        self.assertEqual(vertices.shape[1], 9)
        self.assertEqual(tri.size % 3, 0)
        self.assertLess(tri.max(), len(vertices))
        self.assertTrue(np.all(np.isfinite(vertices)))
        engine = Rookery()
        for bar, mode, *_ in SHOTS:
            s = np.ones(32)
            s[0] = bar
            _, _, cue = camera(s)
            self.assertEqual(cue[0], mode)
            pose = engine.pose(s, mode)
            self.assertEqual(pose.shape, (1000, 8))
            self.assertTrue(np.isfinite(pose).all())
            self.assertGreater(pose[:, 3].min(), 0.0)

    def test_distance(self):
        track = self.reel.tracks[8]
        self.assertEqual(span(track, 122, 126), (12200, 12600, 10080000))

        class Voices:
            def __getitem__(self, key):
                return np.full(
                    12600,
                    {
                        "track.upper.pulse": 0.47,
                        "track.boot.pulse": 0.16,
                        "audio.sub": 0.37,
                    }.get(key, 0.0),
                )

        meta = {"samples": 10080000, "frames": 12600, "seed": 0}
        with (
            patch.object(self.reel, "bus", return_value=(None, meta)),
            patch("fang.signals", return_value=Voices()),
        ):
            states = score(self.reel)
        self.assertEqual(states[12200, 20], -4.0)
        dx = (2.65 + 3.5 * 0.47 + 2.5 * 0.16 + 1.1 * 0.37) / 60
        np.testing.assert_allclose(
            states[12200:, 21], np.arange(1, 401) * dx, rtol=1e-7
        )

    def test_handoff(self):
        def bus(n):
            return self.folder, {
                "plan": self.reel.tracks[n - 1]["plan"],
                "seed": 0,
                "audio_sha256": str(n),
            }

        cut = self.reel.tracks[8]["album_end"]
        with patch.object(self.reel, "bus", side_effect=bus):
            fang = self.folder / "fang-01.mp4"
            fang.write_bytes(b"fang")
            label(fang, [bus(9)[1]])
            self.assertEqual(
                next(iter(plates(self.reel, self.folder)))[1], round(cut / 1600)
            )
            bridge = self.folder / "teeth-01.mp4"
            bridge.write_bytes(b"teeth")
            label(bridge, [bus(9)[1], bus(10)[1]])
            first, second = list(plates(self.reel, self.folder))
            self.assertEqual(first[1], second[0])
            self.assertEqual(first[1], round(cut / 1600) - 200)
            self.assertEqual(second[1] - second[0], 400)
            bridge.write_bytes(b"changed")
            with self.assertRaises(ValueError):
                list(plates(self.reel, self.folder))
