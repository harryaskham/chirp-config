import json
from pathlib import Path
from unittest import TestCase

import numpy as np
from antiphon import PROGRAM
from clerestory import Clerestory, Furnace, along, linkage, rams
from contact_print import check_contacts, check_gold, contacts, project
from counterpoint import WINDOWS, draw_bow, engine, hammer, order, strings
from daily import span
from machine import camera
from psaltery import section, sight


def performance():
    # Deliberately spell out the attacks (sixteenth offsets), not just their count.
    events = {}

    def add(name, base, offsets, keys):
        notes = events.setdefault(name, [])
        for when, key in zip(offsets, keys, strict=True):
            k = base * 800 + round(5000 * when)
            notes.append((k, k + 4000, key, 103))

    add(
        "grip",
        8000,
        [34, 46, 54, 73, 92, 96, 102, 106],
        [53, 54, 53, 41, 52, 41, 42, 41],
    )
    add(
        "slip",
        8000,
        [40, 50, 60, 66, 78, 86, 99, 104, 110],
        [53, 60, 64, 41, 42, 41, 41, 48, 52],
    )
    add("bow", 8000, [11, 27, 43, 75, 91, 107], [71, 66, 64, 65, 59, 54])
    add(
        "spline",
        9600,
        [0, 6, 19, 20.25, 32, 70, 74, 83, 102, 106],
        [40, 48, 59, 59, 64, 52, 59, 59, 52, 59],
    )
    add(
        "detent",
        9600,
        [2, 16, 34, 67, 77, 86, 90, 93, 99, 109],
        [47, 52, 71, 59, 66, 52, 59, 66, 59, 66],
    )
    add("halo", 9600, [36, 57, 64, 72, 80, 96, 104], [72, 71, 64, 72, 64, 64, 72])
    for frame in (10000, 10100, 10200):
        add("axle", frame, [0, 3, 6, 8, 10, 13], [28, 29, 36, 30, 29, 41])
    lane = {"points": [["0b", 0], ["393b", 1], ["393.5b", 1], ["394b", 0]]}
    tracks = {
        "halo": {"auto": {"glass": lane}},
        "jawR": {"auto": {"crossing": lane}},
        "bow": {"score": "R/1b B4/1b^draw=0>1>0^bite=.5>1>0 " * 6},
    }
    return events, tracks


class Counterpoint(TestCase):
    def test_pinned_marks(self):
        cues = json.loads(Path(__file__).with_name("glass-d419064e1.json").read_text())
        self.assertEqual(cues["config_sha"], "d419064e13e5a9908adfbbb059934bdbaf9ab097")
        for number, a, b, *_ in PROGRAM:
            self.assertEqual(
                span(cues["tracks"][number - 1], a, b)[:2], WINDOWS[number]
            )

    def test_the_dropped_stroke_is_not_a_rest(self):
        events, tracks = performance()
        for n in (9, 10):
            hits = order(events, n)
            self.assertEqual(
                [h.slot for h in hits],
                [0, 1, 2, 3, 4, 5, 0, 1, 2, 4, 5, 0, 1, 2, 3, 4, 5],
            )
            self.assertEqual(
                [round(h.at) for h in hits if h.slot == 3],
                [8312, 8650] if n == 9 else [10050, 10250],
            )
        high, low, glass, pull = engine(events, tracks)
        self.assertEqual(high[550, 3, 1], 0)
        self.assertGreater(low[550, 3, 1], 0.8)
        self.assertGreater(high[450, 3, 0], 0.8)
        self.assertGreater(high[650, 3, 0], 0.8)
        self.assertGreater(high[127, 3, 1], high[126, 3, 1])
        self.assertGreater(glass.max(), 0.99)
        self.assertGreater(pull.max(), 0.99)
        events["halo"].append((10150 * 800, 10155 * 800, 72, 127))
        with self.assertRaisesRegex(ValueError, "phrase"):
            order(events, 10)

    def test_voices_and_expression(self):
        events, tracks = performance()
        picks, hand, bow = strings(events, tracks)
        self.assertGreater(picks[213, 0, 0], 0)
        self.assertLess(hand[214, 0], 0)
        self.assertGreater(hand[252, 1], 0)
        self.assertEqual(picks[512, 3, 1], 0)
        self.assertGreater(bow[71, 0], 0.7)
        self.assertLess(bow[120, 0], 0.001)
        with self.assertRaisesRegex(ValueError, "Bow"):
            draw_bow([], "", np.arange(5))
        with self.assertRaisesRegex(ValueError, "outside"):
            hammer(order(events, 9), 0, 1)
        events["slip"][1] = (8300 * 800, 8305 * 800, 60, 127)
        with self.assertRaisesRegex(ValueError, "seat"):
            order(events, 9)

    def test_mechanics(self):
        motion = engine(*performance())
        rig = Furnace()
        for k in [0, 127, 225, 346, 450, 550, 650, 799]:
            cues = tuple(x[k] for x in motion)
            top, bottom, x, y = linkage(*cues[:2])
            np.testing.assert_allclose(np.hypot(x - 2.24, y - 4.01), 1.61, atol=1e-6)
            np.testing.assert_allclose(
                np.hypot(x - 0.71, y - top - 0.06), 1.61, atol=1e-6
            )
            self.assertGreater((top - bottom).min(), 1.26)
            rods = rams(*cues)
            self.assertTrue(np.isfinite(rods).all())
            self.assertGreater(rods[:, 3:6].min(), 0)
            row = np.zeros(52)
            row[0] = 96 + k / 100
            rig.current = cues
            self.assertLessEqual(len(rig.make(row)), Clerestory.capacity)
            eye, axis, _ = along(row)
            self.assertTrue(np.isfinite(eye).all())
            np.testing.assert_allclose(axis @ axis.T, np.eye(3), atol=1e-6)
        row[0] = 104
        for a, b in zip(camera(row), along(row), strict=True):
            np.testing.assert_array_equal(a, b)

    def test_attack_not_peak(self):
        gold = np.zeros(800)
        gold[313:316] = [180, 215, 195]
        check_gold(gold, [313])
        with self.assertRaisesRegex(ValueError, "displaced"):
            check_gold(gold, [314])
        gold[513] = 181
        with self.assertRaisesRegex(ValueError, "unexpected"):
            check_gold(gold, [313])

    def test_contact_discrimination(self):
        from PIL import Image

        for k in [1250, 1350, 1450]:
            a, b = [project(k, p) for p in [(1.089, 1.55, -4.1), (2.052, 0.42, -4.1)]]
            self.assertGreater(b[1] - a[1], 0.074)
            self.assertGreater(a[0], 0.5)
            self.assertLess(b[0], 0.75)
            self.assertEqual(
                contacts(Image.new("RGB", (640, 360), (4, 221, 186)), k), [4, 4]
            )
        check_contacts(np.array([[214, 182], [61, 207], [204, 221]]))
        with self.assertRaisesRegex(ValueError, "upper gap"):
            check_contacts(np.full((3, 2), 211))
        with self.assertRaisesRegex(ValueError, "lower anvil"):
            check_contacts(np.array([[214, 182], [61, 37], [204, 221]]))

    def test_ferrules_and_sightlines(self):
        for count, sides in [(72, 12), (96, 8), (12, 6), (10, 8)]:
            v, i = section(count, sides)
            self.assertEqual(i.size, 6 * count * sides)
            self.assertLess(i.max(), len(v))
            a = v.reshape(count + 1, sides + 1, 3)
            np.testing.assert_allclose(a[:, 0], a[:, -1], atol=1e-6)
        for k in [8000, 8399, 8400, 8512, 8799]:
            eye, basis, d = sight(k, np.zeros(4))
            np.testing.assert_allclose(basis @ eye, [0, 0, d], atol=1e-6)
