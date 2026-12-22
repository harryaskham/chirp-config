import json
from pathlib import Path
from unittest import TestCase

from conform import plan


def sheet(name="glass-d419064e1"):
    return json.loads(Path(__file__).with_name(name + ".json").read_bytes())


class Conform(TestCase):
    def test_same_clock_different_cut(self):
        draft = plan(sheet())
        base = plan(sheet("r04"))
        self.assertEqual(draft["pictures"], 121906)
        self.assertEqual(draft["live_samples"], 97524035)
        self.assertEqual(
            [t["track"] for t in draft["tracks"] if t["changed_from_r04"]],
            [3, 5, 7, 9, 10],
        )
        for before, after in zip(base["tracks"], draft["tracks"], strict=True):
            self.assertEqual(before["chapter_picture"], after["chapter_picture"])
            self.assertFalse(before["review"] or after["review"])
            self.assertTrue(Path(__file__).with_name(after["camera"] + ".py").exists())
        self.assertEqual(base["tracks"][8]["camera"], "parallax")
        self.assertEqual(draft["tracks"][8]["camera"], "psaltery")
        self.assertEqual(draft["tracks"][8]["screen_album"][-1], (108305, 108705))
        self.assertEqual(draft["tracks"][9]["screen_album"][0], (108705, 109105))

    def test_one_room_two_mirrors(self):
        q = sheet("r04")
        room = plan(q)["tracks"][5]
        self.assertEqual(room["camera"], "moulting")
        self.assertEqual(room["screen_album"], [(63193, 63828), (68063, 69122)])
        q["tracks"][5]["score_sha256"] = "0" * 64
        unknown = plan(q)["tracks"][5]
        self.assertIsNone(unknown["camera"])
        self.assertEqual(unknown["screen_album"], [])

    def test_revision_not_in_the_room(self):
        q = sheet()
        for i in (0, 8):
            q["tracks"][i]["score_sha256"] = "f" * 64
        out = plan(q)["tracks"]
        self.assertIsNone(out[0]["camera"])
        self.assertIsNone(out[8]["camera"])
        self.assertIn("rebake", out[0]["review"][1])
        self.assertIn("bridge", out[9]["review"][0])
        self.assertFalse(out[7]["review"])
        q = sheet()
        q["tracks"][9]["version"] = "v34"
        out = plan(q)["tracks"]
        self.assertIsNone(out[9]["camera"])
        self.assertFalse(out[8]["review"])

    def test_paired_exchange(self):
        first = plan(sheet("restart-c3eed8107"))["tracks"]
        self.assertEqual(first[0]["camera"], "flux")
        self.assertIn("rebake", first[0]["review"][0])
        self.assertEqual(first[0]["screen_album"][-1], (7395, 7978))
        self.assertEqual(first[9]["camera"], "clerestory")
        q = sheet("piston-2f62fd834")
        out = plan(q)["tracks"]
        self.assertEqual(out[0], first[0])
        self.assertEqual(out[9]["camera"], "discharge")
        self.assertEqual(out[9]["screen_album"][1], (110205, 110805))
        self.assertIn("Return", out[9]["review"][0])
        q["tracks"][8] = sheet("r04")["tracks"][8]
        self.assertIn("bridge", plan(q)["tracks"][9]["review"][-1])
        q["tracks"][9]["score_sha256"] = "0" * 64
        self.assertIsNone(plan(q)["tracks"][9]["camera"])

    def test_silver_and_actinic(self):
        q = sheet("r04")
        t = plan(q)["tracks"][1]
        self.assertEqual(t["camera"], "actinic")
        self.assertEqual(t["screen_album"], [(16476, 17768), (21091, 22199)])
        q["tracks"][1]["version"] = "v40"
        self.assertIsNone(plan(q)["tracks"][1]["camera"])

    def test_bronze_keeps_both_anthems(self):
        q = sheet("diadem-3d2858e22")
        t = plan(q)["tracks"][3]
        self.assertEqual(t["camera"], "effigy")
        self.assertEqual(
            t["screen_album"], [(37571, 38051), (41651, 42851), (42971, 43331)]
        )
        q["tracks"][3]["score_sha256"] = "a" * 64
        self.assertIsNone(plan(q)["tracks"][3]["camera"])

    def test_both_ends_of_the_wire(self):
        q = sheet("drawing-526175fa2")
        r = plan(q)["tracks"]
        self.assertEqual((r[2]["camera"], r[9]["camera"]), ("hackles", "drawing"))
        self.assertEqual(r[2]["screen_album"][1], (28771, 29251))
        self.assertEqual(r[9]["screen_album"][2], (111105, 111605))
        self.assertIn("Piston", r[9]["review"][0])
        q["tracks"][9] = sheet("piston-2f62fd834")["tracks"][9]
        self.assertEqual(plan(q)["tracks"][9]["camera"], "discharge")
        q["tracks"][2]["score_sha256"] = "a" * 64
        self.assertIsNone(plan(q)["tracks"][2]["camera"])

    def test_mask_after_the_fence(self):
        q = sheet("dispatch-2100aa2c6")
        row = plan(q)["tracks"][2]
        self.assertEqual(row["camera"], "hackles")
        self.assertEqual(
            row["screen_local"], [(2000, 2240), (5280, 5760), (5680, 6880)]
        )
        self.assertEqual(row["screen_album"][-1], (29171, 30371))
        self.assertIn("Pursuit", row["review"][0])
        self.assertNotEqual(plan(sheet())["tracks"][2]["camera"], "hackles")

    def test_glass_and_jewel(self):
        q = sheet("drawing-526175fa2")
        r = plan(q)["tracks"][7]
        self.assertEqual(r["camera"], "hoarfrost")
        self.assertEqual(r["screen_album"], [(86974, 88379), (90310, 91013)])
        q["tracks"][7]["plan"] = "bad"
        self.assertIsNone(plan(q)["tracks"][7]["camera"])

    def test_sky_into_flick(self):
        q = sheet("pleat-bbad94915")
        r = plan(q)["tracks"][4]
        self.assertEqual(r["camera"], "pleat")
        self.assertEqual(r["screen_album"], [(51399, 52506)])
        q["tracks"][4] = sheet()["tracks"][4]
        self.assertEqual(plan(q)["tracks"][4]["camera"], "knife")
        q["tracks"][4]["version"] = "v27"
        self.assertIsNone(plan(q)["tracks"][4]["camera"])

    def test_continuous_anvil_crown(self):
        q = sheet("diadem-3d2858e22")
        r = plan(q)["tracks"]
        self.assertEqual((r[4]["camera"], r[9]["camera"]), ("pleat", "diadem"))
        self.assertEqual(r[9]["screen_local"][2], (2400, 3400))
        self.assertEqual(r[9]["screen_album"][2], (111105, 112105))
        self.assertIn("station tail", r[9]["review"][0])
        q["tracks"][8] = sheet("r04")["tracks"][8]
        self.assertIn("bridge", plan(q)["tracks"][9]["review"][-1])
        q["tracks"][9]["score_sha256"] = "0" * 64
        self.assertIsNone(plan(q)["tracks"][9]["camera"])

    def test_ignition_into_stall(self):
        q = sheet("dispatch-2100aa2c6")
        r = plan(q)["tracks"]
        self.assertEqual([r[j]["camera"] for j in (6, 9)], ["dispatch", "dispatch"])
        self.assertEqual(r[6]["screen_album"][-1], (78581, 79031))
        self.assertEqual(r[9]["screen_album"][3], (112605, 113205))
        q["tracks"][8] = sheet("r04")["tracks"][8]
        self.assertIn("bridge", plan(q)["tracks"][9]["review"][-1])
        q["tracks"][6]["plan"] = "bad"
        self.assertIsNone(plan(q)["tracks"][6]["camera"])

    def test_press_on_its_own_bus(self):
        q = sheet("ivories-ece9a92b5")
        nine, ten = plan(q)["tracks"][8:]
        self.assertEqual(nine["camera"], "ivories")
        self.assertEqual(
            nine["screen_album"], [(104105, 104905), (104705, 106805), (108305, 108705)]
        )
        self.assertIn("Glass", nine["review"][0])
        self.assertEqual(ten["camera"], "dispatch")
        self.assertIn("bridge", ten["review"][-1])
        q["tracks"][8]["score_sha256"] = "a" * 64
        self.assertIsNone(plan(q)["tracks"][8]["camera"])

    def test_never_slide_an_edit(self):
        q = sheet()
        q["tracks"][4]["sections"][3]["start"] += 1
        with self.assertRaisesRegex(ValueError, "recut"):
            plan(q)
