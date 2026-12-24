"""Score, seek, cause. Run after compiling flight.cpp; no music render required."""

import io
import json
import os
import subprocess as sp
import unittest
from pathlib import Path

from flight import PARTS, ROOT, YAML, score, setup, verify


class Photograph(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        song = Path(os.environ["SWIFTS_SCORE"])
        verify(song, YAML)
        cls.notes = list(score(json.loads(song.read_bytes())))

    def test_turn(self):
        # One pluck, one echo at the lower octave, not a shared visual trigger.
        def keys(name):
            return [
                e for e in self.notes if e[0] == PARTS.index(name) and 16 <= e[1] < 24
            ]

        self.assertEqual([e[4] for e in keys("wrist")], list(map(ord, "ACBE")))
        self.assertEqual(len(keys("iris")), 4)
        for source, answer in zip(keys("wrist"), keys("iris"), strict=True):
            self.assertEqual(source[4], answer[4])
            self.assertAlmostEqual(source[1] + source[2], answer[1], places=6)

    def frames(self, indices, mute=None):
        data = io.BytesIO()
        setup(data, [n for n in self.notes if PARTS[n[0]] != mute])
        buf = sp.check_output(
            [ROOT / "flight", "11.25", *map(str, indices)], input=data.getvalue()
        )
        size = 1280 * 720 * 3
        self.assertEqual(len(buf), size * len(indices))
        return [buf[i : i + size] for i in range(0, len(buf), size)]

    def test_seek_and_handoff(self):
        a, b, c, d, e = self.frames([225, 306, 334, 18, 334])
        self.assertEqual(c, e)
        x, y, z = self.frames([225, 306, 334], "thread")
        self.assertEqual(x, a)
        self.assertEqual(y, b)
        self.assertNotEqual(z, c)
        self.assertNotEqual(self.frames([225], "iris")[0], a)
        self.assertNotEqual(self.frames([18], "wrist")[0], d)


if __name__ == "__main__":
    unittest.main()
