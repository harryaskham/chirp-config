from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch

import numpy as np
from album import Reel
from machine import SHOTS, camera, score
from print import label
from pylons import Capital, casting, walker
from rough import plates


class Machine(TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name)
        (self.path / "cues.json").write_bytes(
            Path(__file__).with_name("r03.json").read_bytes()
        )
        self.reel = Reel(self.path)

    def test_stops(self):
        class Bus:
            def __getitem__(self, key):
                return (
                    np.arange(13200, dtype="f8") / 13200.0
                    if key == "track.viceL.pulse"
                    else np.zeros(13200)
                )

        detents = [
            12799.844,
            12818.75,
            12837.7,
            12849.844,
            12900.05,
            12918.6,
            12937.39,
            13000,
            13018.96,
            13100.1,
        ]
        meta = {
            "frames": 13200,
            "samples": 10560000,
            "seed": 0,
            "events": {"viceL": [[round(j * 800)] for j in detents]},
        }
        handoff = np.arange(800 * 12).reshape(800, 3, 4)
        with (
            patch.object(self.reel, "bus", return_value=(None, meta)),
            patch("machine.signals", return_value=Bus()),
            patch("machine.performance", return_value=handoff),
        ):
            s = score(self.reel)
            self.assertFalse(s[:, 44].any())
            meta["events"]["pinion"] = [
                [10519 * 800, 10522 * 800, 35, 75],
                [10900 * 800, 10912 * 800, 64, 121],
            ]
            new = score(self.reel)
            np.testing.assert_array_equal(new[:, :42], s[:, :42])
            np.testing.assert_array_equal(new[[10519, 10900], 43], [0.0, 1.0])
            self.assertGreater(new[10523, 44], 0.0)
            self.assertEqual(new[10600, 44], 0.0)
        np.testing.assert_array_equal(s[:400, 28:40], handoff[400:].reshape(400, 12))
        np.testing.assert_array_equal(
            s[[12799, 12899, 12999, 13099, 13100], 40], [0, 4, 7, 9, 10]
        )
        self.assertEqual(s[13007, 21], s[13032, 4])
        self.assertEqual(s[600, 21], s[600, 4])
        self.assertEqual(s[-1, 21], s[-1, 4])
        self.assertTrue(np.isfinite(s).all())

    def test_cameras(self):
        capital = Capital()
        vertices, tri = casting()
        self.assertEqual(len(tri), 44 * 3)
        self.assertLess(tri.max(), len(vertices))
        self.assertLess(walker(88, 1, 1)[:, 1].max(), 0.0)
        self.assertGreater(walker(88, 0, 1)[:, 1].min(), 0.0)
        self.assertEqual(SHOTS[0][0], 4)
        for j, shot in enumerate(SHOTS):
            t = shot[0]
            if j:
                self.assertLess(SHOTS[j - 1][0], t)
            row = np.ones(46)
            row[0] = t
            row[40] = 10 if t >= 131 else 0
            eye, basis, key = camera(row)
            self.assertTrue(np.isfinite(eye).all())
            self.assertEqual(key[-1], t)
            np.testing.assert_allclose(basis.T @ basis, np.eye(3), atol=1e-6)
            model = capital.make(row)
            self.assertTrue(np.isfinite(model).all())
            self.assertGreater(model[:, 3:6].min(), 0)
            self.assertLessEqual(len(model), 6000)
            self.assertEqual(model.shape[1], 12)

    def test_bridge_or_standalone(self):
        def bus(n):
            return self.path, {
                "plan": self.reel.tracks[n - 1]["plan"],
                "seed": 0,
                "audio_sha256": str(n),
            }

        def movie(name, ns):
            path = self.path / (name + ".mp4")
            path.write_bytes(b"movie")
            label(path, [bus(n)[1] for n in ns])
            return path

        cut = round(self.reel.tracks[-1]["album_start"] / 1600)
        with patch.object(self.reel, "bus", side_effect=bus):
            fang = movie("fang-01", [9])
            city = movie("machine-01", [9, 10])
            self.assertEqual(
                list(plates(self.reel, self.path)),
                [(cut - 6300, cut, fang), (cut, cut + 6600, city)],
            )
            bridge = movie("teeth-01", [9, 10])
            self.assertEqual(
                list(plates(self.reel, self.path)),
                [
                    (cut - 6300, cut - 200, fang),
                    (cut - 200, cut + 200, bridge),
                    (cut + 200, cut + 6600, city),
                ],
            )
            movie("machine-01", [10])
            with self.assertRaisesRegex(ValueError, "stale shot machine"):
                list(plates(self.reel, self.path))
