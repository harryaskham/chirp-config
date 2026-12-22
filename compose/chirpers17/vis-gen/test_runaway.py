import json
from pathlib import Path
from unittest import TestCase

import numpy as np
from daily import span
from runaway import PROGRAM, wind


def fare():
    def events(steps, pitches):
        return [
            (round(20000 * t), round(20000 * (t + 0.195)), key, 110)
            for t, key in zip(steps, pitches, strict=True)
        ]

    pattern = np.array([0.57, 4.07, 6.82, 8.82, 10.07]) / 4 + 297
    notes = {
        "stepper": events(pattern, [31, 34, 33, 31, 38]),
        "flyback": events(pattern + 0.008, [43, 46, 45, 43, 50]),
        "relief": events([289.02325, 292.52325, 295.02325, 299.5175], [69, 68, 65, 62]),
    }
    tracks = {}
    points = [["0b", 0]]
    for beat in pattern:
        points.extend(
            [
                [f"{beat - 0.02}b", 0],
                [f"{beat}b", 1],
                [f"{beat + 0.047}b", 1],
                [f"{beat + 0.065}b", 0],
            ]
        )
    for name in ["stepper", "flyback"]:
        tracks[name] = {"auto": {name + "stop": {"points": points}}}
    tracks["relief"] = {"score": "D4/.195b^valve=0>0>.5>2.9>5>5"}
    tracks["flyback"]["score"] = "D3/.195b^haul=0>0>-.8>-4.6>-7>-7"
    return notes, tracks


class Fare(TestCase):
    def test_handoff(self):
        cues = json.loads(Path(__file__).with_name("glass-d419064e1.json").read_text())
        ((i, start, stop, _, _),) = PROGRAM
        self.assertEqual(i, 7)
        song = cues["tracks"][i - 1]
        self.assertEqual(song["plan"], "af80cefd35e49ab3")
        self.assertEqual(span(song, start, stop)[:2], (7125, 7875))
        self.assertEqual(span(song, 99, 100)[:2], (7425, 7500))
        air = next(s for s in song["sections"] if s["name"] == "air")
        self.assertEqual(air["start"] // 800, 7500)

    def test_clock(self):
        notes, tracks = fare()
        x = wind(notes, tracks)
        self.assertEqual(x.shape, (300, 8))
        np.testing.assert_array_equal(x[0], np.zeros(8))
        np.testing.assert_array_equal(x[-1, [0, 2, 3, 4, 5, 7]], [3, 4, 5, 0, 0, 1])
        self.assertTrue(np.isfinite(x).all())
        self.assertTrue((np.diff(x[:, [0, 2, 3, 7]], axis=0) >= 0).all())
        self.assertEqual(np.flatnonzero(np.diff(x[:, 3] > 0.5)).tolist(), [228])
        self.assertEqual(np.flatnonzero(np.diff(x[:, 3] > 4.5)).tolist(), [287])
        self.assertEqual(np.count_nonzero(np.diff((x[:, 4] > 0.25).astype(int)) > 0), 5)
        self.assertFalse(x[:287, 7].any())

    def test_reject_misregistered_print(self):
        notes, tracks = fare()
        notes["flyback"][1] = notes["flyback"][0]
        with self.assertRaisesRegex(ValueError, "misaligned"):
            wind(notes, tracks)
        notes, tracks = fare()
        for name in ["stepper", "flyback"]:
            a, b, p, v = notes[name][2]
            notes[name][2] = a + 9000, b + 9000, p, v
        with self.assertRaisesRegex(ValueError, "accelerating"):
            wind(notes, tracks)
