from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase

from album import Reel
from materials import PROGRAM
from studies import check_signals, section


class Materials(TestCase):
    def test_cuts_on_the_frozen_album(self):
        with TemporaryDirectory() as folder:
            p = Path(folder)
            (p / "cues.json").write_bytes(
                Path(__file__).with_name("r04.json").read_bytes()
            )
            reel = Reel(p)
            scenes = [section(reel, n, a, b) for n, a, b, *_ in PROGRAM]
            self.assertEqual([s["start"] for s in scenes], [2880, 4871, 7500, 8429])
            self.assertEqual([s["stop"] for s in scenes], [3360, 5506, 7875, 9132])
            self.assertEqual(sum(s["stop"] - s["start"] for s in scenes), 2193)
            with self.assertRaisesRegex(ValueError, "wrong study snapshot"):
                check_signals(reel)
            with self.assertRaisesRegex(ValueError, "incomplete performances"):
                check_signals(reel, "r04-inputs.json", {11})
