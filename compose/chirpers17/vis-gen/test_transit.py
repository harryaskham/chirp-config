import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import numpy as np
from daily import signals, span
from plates import negatives
from transit import SHOTS, camera, score


class Railway(unittest.TestCase):
    def test_sample_grid(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "frames.csv"
            head = "frame,sample,audio.sub\n1,0,0.75\n"
            for row in ["", "2,799,.5", "2,800,nan", "2,800,.5\n3,1600,.4", "1,800,.2"]:
                p.write_text(head + row)
                with self.assertRaises(ValueError):
                    signals(p.parent, {"frames": 2})
            p.write_text(head + "2,800,.25")
            np.testing.assert_array_equal(
                signals(p.parent, {"frames": 2})["audio.sub"], [0.75, 0.25]
            )

    def test_plates(self):
        for name, make in negatives().items():
            image = make()
            self.assertEqual(image.mode, "RGBA", name)
            self.assertEqual(image.getextrema()[3], (0, 255), name)
            self.assertLessEqual(max(image.size), 4096, name)

    def test_waltz(self):
        track = json.loads(Path(__file__).with_name("r03.json").read_text())["tracks"][
            6
        ]
        self.assertEqual(span(track, 0, 156), (0, 11700, 9360000))
        self.assertTrue(np.all(np.diff([s[0] for s in SHOTS]) > 0))
        self.assertEqual(set(range(9)), {s[6] for s in SHOTS})
        for s in SHOTS:
            state = np.zeros(20)
            state[0] = s[0]
            (x, y, h, a), (scene, bath, mask, t) = camera(state)
            self.assertTrue(np.isfinite([x, y, h, a]).all() and h > 0)
            self.assertEqual((scene, bath, mask, t), (*s[6:], 0))

    def test_brakes(self):
        class Reel:
            def bus(self, n):
                return None, {"beats_per_bar": 3, "frames": 11700}

        class Quiet:
            def __getitem__(self, key):
                return np.zeros(11700)

        with patch("transit.signals", return_value=Quiet()):
            states = score(Reel())
        self.assertTrue(np.all(np.diff(states[:, 1]) >= 0))
        for i, j in [(56, 62), (100, 111), (148, 156)]:
            self.assertEqual(states[i * 75, 1], states[j * 75 - 1, 1])
        for bar in (25, 72, 97, 112, 136):
            self.assertGreater(states[bar * 75, 1], states[bar * 75 - 1, 1])
