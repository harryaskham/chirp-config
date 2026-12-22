from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch

import numpy as np
from album import Reel
from ignition import performance
from print import label
from rough import plates


class Ignition(TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name)
        (self.path / "cues.json").write_bytes(
            Path(__file__).with_name("r03.json").read_bytes()
        )
        self.reel = Reel(self.path)
        self.meta = {
            "plan": self.reel.tracks[0]["plan"],
            "audio_sha256": "mix",
            "seed": 0,
            "frames": 11676,
            "samples": 9340541,
        }

    def test_coast(self):
        class Bus(dict):
            def __getitem__(self, key):
                return np.zeros(11676)

        voices = Bus()
        (self.path / "wheel").mkdir()
        f = self.path / "wheel" / "rig.npz"
        with (
            patch.object(
                self.reel, "bus", return_value=(self.path / "bus1", self.meta)
            ),
            patch("ignition.signals", return_value=voices),
            patch("ignition.coast", return_value=np.zeros((779, 3, 4))),
        ):
            for frames in [1557, 11676]:
                np.savez(
                    f,
                    plan=self.meta["plan"],
                    audio="mix",
                    fps=60,
                    models=np.zeros((frames, 12, 4, 4), "f4"),
                    mix=np.zeros((frames, 12)),
                )
                if frames == 1557:
                    with self.assertRaisesRegex(ValueError, "120 bars"):
                        performance(self.reel)
                else:
                    states = performance(self.reel)
                    self.assertEqual(states.shape, (11676, 36))
                    self.assertFalse(states[:, 32:].any())
                    voices["track.brush.pulse"] = np.ones(len(states))
                    voices["track.brush.count"] = np.where(
                        np.arange(len(states)) < 11092, 3, 4
                    )
                    new = performance(self.reel)
                    np.testing.assert_array_equal(new[[10971, 11092], 32], [1.0, -1.0])
                    np.testing.assert_array_equal(
                        states[[6615, 6616, 7394, 7395], 20], [-1, 0, 0, -1]
                    )

    def test_single_full_print(self):
        with patch.object(self.reel, "bus", return_value=(self.path, self.meta)):
            for name in ["ignition-01", "coast-01"]:
                path = self.path / (name + ".mp4")
                path.write_bytes(b"partial")
                label(path, [self.meta])
            self.assertEqual(len(list(plates(self.reel, self.path))), 2)
            full = self.path / "mill-01.mp4"
            full.write_bytes(b"full")
            label(full, [self.meta])
            self.assertEqual(list(plates(self.reel, self.path)), [(0, 5838, full)])
            full.write_bytes(b"no")
            with self.assertRaisesRegex(ValueError, "stale shot mill"):
                list(plates(self.reel, self.path))
