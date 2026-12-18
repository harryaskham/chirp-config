#!/usr/bin/env python3
"""Composition mode (tools/chirpers.py, compscore.py, rate.py, climb.py's compose brief), against a scratch registry
(CLIMB_ROOT, no git): an album's empty tracks become compose climbs; the first agent names the album once; ratings
feed compscore's human term (a stale version's at half weight); a static loop scores low on structure and variety
while a sectioned piece does better; agents' measure plugins join the total.

  python3 tools/tests/test_compose.py      (from ~/.config/chirp; ~20 s)
"""
import contextlib
import io
import json
import os
import shutil
import sys
import tempfile
import unittest

import numpy as np

TOOLS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TMP = tempfile.mkdtemp(prefix="compose-test-")
os.environ["CLIMB_ROOT"] = TMP
os.environ.pop("PI_SESSION_ID", None)
os.environ.pop("CLIMB_AS", None)
sys.path.insert(0, TOOLS)
# modules read CLIMB_ROOT once, at import: a test file run earlier (test_compscore_*) that imported them bound them to
# the real config root, and Ratings then read the real ratings. Import fresh copies bound to TMP.
for _name in ("albumedges", "chirpers", "climb", "compscore", "drumpunch", "levels", "palette", "rate", "riffpunch",
              "sectionmap"):
    sys.modules.pop(_name, None)
import chirpers as CH  # noqa: E402
import compscore as CS  # noqa: E402
import likeness as L  # noqa: E402
import rate as RT  # noqa: E402

SPEC = {"artist": "Chirpers", "album": "Test Album (unnamed)", "year": 2026, "genre": "djent", "brief": "b",
        "bleed": True, "genre_refs": [], "weights": {"human": 0.3},
        "tracks": [{"n": 1, "role": "intro", "length": [100, 140], "brief": "open"},
                   {"n": 2, "role": "song", "length": [180, 240], "brief": "hit"},
                   {"n": 3, "role": "outro", "length": [450, 510], "brief": "close"}]}


def quiet(fn, *a):
    with contextlib.redirect_stdout(io.StringIO()):
        return fn(*a)


def setUpModule():
    os.makedirs(os.path.join(TMP, "songs"), exist_ok=True)
    with open(os.path.join(TMP, "climbs.json"), "w") as f:
        json.dump({"climbs": [{"id": "old-song", "song": "songs/old-song.yaml", "status": "active", "rounds": 3}]}, f)
    spec = os.path.join(TMP, "spec.json")
    with open(spec, "w") as f:
        json.dump(SPEC, f)
    quiet(CH.main, ["new", "alb", "--spec", spec, "--no-git", "--as", "chirp-eco"])


def tearDownModule():
    shutil.rmtree(TMP, ignore_errors=True)


def reg():
    with open(os.path.join(TMP, "climbs.json")) as f:
        return {c["id"]: c for c in json.load(f)["climbs"]}


class Album(unittest.TestCase):
    def test_new_tracks_are_compose_climbs(self):
        r = reg()
        self.assertIn("old-song", r)
        for n in (1, 2, 3):
            c = r[f"alb-t{n}"]
            self.assertEqual((c["mode"], c["album"], c["status"]), ("compose", "alb", "requested"))
            self.assertEqual(c["metric"], f"python3 tools/compscore.py alb-t{n} OUT.wav")
            self.assertEqual(c["meta"]["album"], CH.load_album("alb")["album"])   # tests run in any order
        self.assertTrue(os.path.exists(os.path.join(TMP, "compose", "alb", "motifs.md")))

    def test_name_once_then_title(self):
        quiet(CH.main, ["name", "alb", "Gravity Wells", "--no-git", "--as", "chirper-one"])
        self.assertTrue(all(c["meta"]["album"] == "Gravity Wells" for k, c in reg().items() if k.startswith("alb-")))
        self.assertEqual(CH.load_album("alb")["named_by"], "chirper-one")
        with self.assertRaises(SystemExit):
            quiet(CH.main, ["name", "alb", "Another Name", "--no-git"])
        quiet(CH.main, ["title", "alb-t2", "Lattice", "--no-git"])
        self.assertEqual(reg()["alb-t2"]["meta"]["title"], "Lattice")
        self.assertEqual([t.get("title") for t in CH.load_album("alb")["tracks"] if t["n"] == 2], ["Lattice"])

    def test_compose_brief(self):
        c = CH.C.find(CH.C.load(), "alb-t1")
        text = CH.C.brief(c, [])
        self.assertIn("SONGWRITING", text)
        self.assertIn("IN REAL TIME", text)
        self.assertIn("compose it from scratch", text)
        self.assertIn("neighbours: 2 alb-t2", text)


class RecordsRead(unittest.TestCase):
    """The brief says when a composed song was last read against the album's reference records (stembal --id)."""
    def setUp(self):
        self.path = os.path.join(TMP, "ref", "stembal", "reads.json")
        os.makedirs(os.path.dirname(self.path), exist_ok=True)
        self.addCleanup(lambda: os.path.exists(self.path) and os.remove(self.path))

    def stamp(self, reads):
        with open(self.path, "w") as f:
            json.dump(reads, f)

    def test_no_read_on_record_a_fresh_one_and_a_stale_one(self):
        C = CH.C
        c = {"id": "alb-t9", "status": "active", "best": {"version": "v8"}}
        self.assertIsNone(C.records_read("alb-t9"))
        line = C.records_line(c)
        self.assertTrue(line.startswith("  AGAINST THE RECORDS: no read of this song is on record."))
        self.assertIn("--id alb-t9", line)
        self.stamp({"alb-t9": {"at": "2026-11-14T22:40:00Z", "version": "v8", "windows": ["41-56"]}, "other": {"version": "v1"}})
        self.assertEqual(C.records_read("alb-t9")["version"], "v8")
        self.assertIsNone(C.records_line(c))                                     # read at this version: nothing to say
        self.assertIsNone(C.records_line(dict(c, best={"version": "v11"})))      # three versions on: still fresh
        line = C.records_line(dict(c, best={"version": "v12"}))
        self.assertEqual(line.split(": `")[0], "  AGAINST THE RECORDS: last read at v8 (2026-11-14T22:40), 4 kept versions ago")
        self.assertIsNone(C.records_line(dict(c, best={"version": "final"})))    # not a vN: no arithmetic, no line
        self.stamp({"alb-t9": {"at": "x", "version": None}})
        self.assertIsNone(C.records_line(c))                                     # stamped before any kept version

    def test_the_line_is_only_for_an_album_with_reference_records(self):
        c = CH.C.find(CH.C.load(), "alb-t1")
        text = "\n".join(CH.C.compose_brief(dict(c, status="active", best={"version": "v2"})))
        self.assertNotIn("AGAINST THE RECORDS", text)                            # the test album names no genre_refs


class Done(unittest.TestCase):
    def test_first_kept_version_activates_the_song_and_names_no_owner(self):
        with open(os.path.join(TMP, "songs", "alb-t3.yaml"), "w") as f:
            f.write("tempo: 120\n")
        quiet(CH.C.cmd_done, ["alb-t3", "--version", "v1", "--score", "70", "--note", "composed", "--no-git",
                              "--as", "chirper-two"])
        c = reg()["alb-t3"]
        self.assertEqual((c["status"], c.get("owner"), c["enabled"]), ("active", None, True))   # Harry, 18 Nov: no owners


class Rebaseline(unittest.TestCase):
    def test_apply_rescore_keeps_the_old_score_and_notes_it(self):
        c = {"id": "x", "rounds": 4, "best": {"score": 97.54, "version": "v2"}}
        h = CH.apply_rescore(c, {0: 95.6861, 11: 95.968}, "abc123", "chirp-eco", "2026-10-28T12:40:00Z")
        self.assertEqual(c["best"]["score"], 95.686)
        self.assertEqual(c["best"]["rescored"], {"compscore": "abc123", "seeds": {"0": 95.686, "11": 95.968},
                                                 "at": "2026-10-28T12:40:00Z", "was": 97.54})
        self.assertTrue(h["steer"])
        self.assertIn("v2 (the song file) scores 95.686/95.968 on seeds 0/11", h["note"])


class Keep(unittest.TestCase):
    def test_keep_records_a_judged_version_for_compositions_only(self):
        with open(os.path.join(TMP, "songs", "alb-t1.yaml"), "w") as f:
            f.write("tempo: 80\n")
        quiet(CH.C.cmd_done, ["alb-t1", "--version", "v1", "--score", "90", "--note", "v1", "--no-git", "--as", "c3"])
        quiet(CH.C.cmd_done, ["alb-t1", "--version", "v2", "--score", "89.9", "--note", "by ear", "--keep", "--no-git",
                              "--as", "c3"])
        b = reg()["alb-t1"]["best"]
        self.assertEqual((b["version"], b["score"], b.get("judged")), ("v2", 89.9, True))
        quiet(CH.C.cmd_done, ["alb-t1", "--version", "v3", "--score", "91", "--note", "wins", "--no-git", "--as", "c3"])
        self.assertNotIn("judged", reg()["alb-t1"]["best"])                 # a scored win clears the flag
        with self.assertRaises(SystemExit):
            quiet(CH.C.cmd_done, ["old-song", "--version", "v9", "--score", "1", "--note", "x", "--keep", "--no-git"])


class LatestRatings(unittest.TestCase):
    def test_a_note_after_a_score_keeps_the_score(self):
        # Harry, 30 Oct: "10.0/10" then a note "genuine banger" crashed chirpers.py status (KeyError: 'score')
        d = os.path.join(TMP, "compose", "lr")
        os.makedirs(d, exist_ok=True)
        rows = [{"id": "x", "who": "harry", "score": 10.0}, {"id": "x", "who": "harry", "note": "genuine banger"},
                {"id": "y", "who": "harry", "note": "too busy"}, {"id": "y", "who": "harry", "score": 4.0},
                {"id": "z", "who": "harry", "note": "only a note"}]
        with open(os.path.join(d, "ratings.jsonl"), "w") as f:
            f.write("".join(json.dumps(r) + "\n" for r in rows))
        rt = CH.latest_ratings("lr")
        self.assertEqual((rt["x"]["harry"]["score"], rt["x"]["harry"]["note"]), (10.0, "genuine banger"))
        self.assertEqual((rt["y"]["harry"]["score"], rt["y"]["harry"]["note"]), (4.0, "too busy"))
        self.assertNotIn("score", rt["z"]["harry"])


class ReleasePlan(unittest.TestCase):
    def test_tracks_meet_the_median_without_passing_minus_one_dbtp(self):
        rows = [{"lufs": -12.0, "true_peak_dbtp": -2.0}, {"lufs": -7.5, "true_peak_dbtp": -0.02},
                {"lufs": -13.0, "true_peak_dbtp": -1.5}]
        target, plan = CH.release_plan(rows)
        self.assertEqual(target, -12.0)                                     # the median
        self.assertEqual([p["gain_db"] for p in plan], [0.0, -4.5, 0.5])    # down 4.5; the third wants +1 but has
        self.assertEqual([p["capped"] for p in plan], [False, False, True]) # only 0.5 dB of room to -1 dBTP
        target, plan = CH.release_plan(rows, -10.0)
        self.assertEqual(plan[2]["gain_db"], 0.5)                           # wants +3, only 0.5 dB of TP room
        self.assertTrue(plan[2]["capped"])
        self.assertTrue(all(p["tp_out"] <= -1.0 + 1e-9 for p in plan))
        json.dumps(CH.release_plan([{"lufs": np.float64(-12.0), "true_peak_dbtp": np.float64(-0.5)}] * 3)[1])  # numpy in, JSON out

    def test_an_mp3_that_decodes_over_the_ceiling_is_trimmed_by_its_overshoot(self):
        self.assertEqual(CH.MP3_PEAK_MAX, -0.3)
        self.assertEqual(CH.mp3_trim(-0.9), 0.0)                            # under: left alone
        self.assertEqual(CH.mp3_trim(-0.3), 0.0)                            # at the ceiling: left alone
        self.assertEqual(CH.mp3_trim(0.38), 0.73)                           # Ring True v31: +0.38 dBFS -> -0.35
        self.assertEqual(CH.mp3_trim(np.float64(-0.2)), 0.15)


class RhythmTerm(unittest.TestCase):
    def _song(self, name, text):
        f = os.path.join(TMP, name)
        with open(f, "w") as h:
            h.write(text)
        return f

    def test_explicit_song_must_be_readable_before_scoring(self):
        missing = os.path.join(TMP, "absent-v5.yaml")
        with self.assertRaisesRegex(SystemExit, r"--song.*absent-v5\.yaml"):
            CS.main(["alb-t2", "unused.wav", "--song", missing, "--save"])
        # An implicit, not-yet-written score can still use the pulse estimate.
        self.assertIsNone(CS.declared_tempo(missing))

    def test_declared_tempo_reads_tempo_maps(self):
        self.assertEqual(CS.declared_tempo(self._song("a.yaml", "tempo: 122\nvoices: []\n")), 122.0)
        flow = 'tempo: [{"at": "0b", "bpm": 124}, {"at": "640b", "bpm": 124}, {"at": "768b", "bpm": 123, "ramp": true}]\nx: 1\n'
        self.assertEqual(CS.declared_tempo(self._song("b.yaml", flow)), 124.0)
        block = "tempo:\n  - at: 0b\n    bpm: 116\n  - at: 512b\n    bpm: 118\n    ramp: true\n  - at: 600b\n    bpm: 118\nvoices: []\n"
        self.assertEqual(CS.declared_tempo(self._song("c.yaml", block)), 118.0)
        js = json.dumps({"tempo": [{"at": "0b", "bpm": 119.5}, {"at": "576b", "bpm": 120, "ramp": True}], "voices": []})
        self.assertEqual(CS.declared_tempo(self._song("d.json", js)), 119.75)
        self.assertIsNone(CS.declared_tempo(self._song("e.yaml", "voices: []\n")))

    def _loop(self, swing):
        """20 s at 120 bpm: a kick on every beat, hats on every 16th, the off-16ths late by SWING (fraction of a 16th)."""
        sr, n = L.SR, 20 * L.SR
        x = np.zeros(n, dtype=np.float32)
        rng = np.random.default_rng(0)
        s16 = sr * 60 / 120 / 4
        for i in range(int(n / s16) - 1):
            at = int(i * s16 + (swing * s16 if i % 2 else 0))
            amp, ln = (1.0, 2000) if i % 4 == 0 else (0.3, 300)
            x[at:at + ln] += amp * rng.standard_normal(ln).astype(np.float32) * np.exp(-np.arange(ln) / (ln / 4))
        return np.stack([x, x], axis=1)

    def _share(self, x, rhythm=None):
        ctx = {"x": x, "F": L.Feat(x), "bpm": 120.0, "density": 8.0, "album": {"params": {"rhythm": rhythm} if rhythm else {}}}
        return CS.m_rhythm(ctx)[1]["offgrid_share"]

    def test_a_fine_16th_grid_hears_swing_and_not_straight_16ths(self):
        fine = {"hop": 256, "grid": 4}
        straight, swung, hard = (self._share(self._loop(sw), fine) for sw in (0.0, 0.33, 0.5))
        self.assertLess(straight, 0.02)                      # straight 16ths sit on the 16th grid
        self.assertGreater(swung, straight + 0.05)           # swing reads off it, more as it deepens
        self.assertGreaterEqual(hard, swung)
        self.assertGreater(self._share(self._loop(0.0)), 0.3)   # the default eighth grid counts straight 16ths off-grid

    def test_the_rhythm_band_is_the_albums(self):
        x = self._loop(0.33)
        ctx = {"x": x, "F": L.Feat(x), "bpm": 120.0, "density": 8.0, "album": {"params": {}}}
        base = CS.m_rhythm(ctx)[0]
        ctx["album"] = {"params": {"rhythm": {"band": [0.02, 0.2]}}}
        self.assertGreater(CS.m_rhythm(ctx)[0], base)


class SeamTempo(unittest.TestCase):
    def test_tempo_maps_step_and_ramp(self):
        f = CH.tempo_fn([{"at": "0b", "bpm": 120}, {"at": "64b", "bpm": 120}, {"at": "128b", "bpm": 124, "ramp": True},
                         {"at": "200b", "bpm": 110}])
        self.assertEqual((f(0), f(63.9), f(96), f(150), f(250)), (120, 120, 122, 124, 110))

    def test_beats_at_a_steady_tempo_take_their_time(self):
        t = CH.beat_times(CH.tempo_fn([{"at": "0b", "bpm": 120}]), 0, 64)
        self.assertAlmostEqual(t[-1], 32.0, places=6)              # 64 beats at 120 bpm = 32 s

    def test_a_seam_starts_on_the_outgoing_bar_line(self):
        bpm = CH.tempo_fn([{"at": "0b", "bpm": 120}])
        times = CH.beat_times(bpm, 0, 41)                           # 40 beats = 10 bars; the music ends at beat 40
        tl = {"bpm": bpm, "secs": 20.1, "times": times, "end_beat": 40}
        self.assertAlmostEqual(CH.seam_start(tl, 4), 12.0, places=6)    # 4 bars before the last bar line (beat 24)

    def test_a_ramp_under_a_fixed_tempo_drifts(self):
        out = CH.tempo_fn([{"at": "0b", "bpm": 122}, {"at": "64b", "bpm": 123, "ramp": True}])
        fixed = CH.tempo_fn([{"at": "0b", "bpm": 123}])
        a, b = CH.beat_times(out, 0, 64), CH.beat_times(fixed, 0, 64)
        self.assertGreater(1000 * (a[-1] - b[-1]), 50)               # 16 bars gliding 122 -> 123 under 123: ~60 ms


class RingFeedback(unittest.TestCase):
    IDS = {"alb-t1", "alb-t2", "alb-t3"}

    def status(self, label, pos, cur):
        return {"label": label, "position": pos,
                "playlist": {"current": cur, "entries": [{"label": i} for i in ("alb-t1", "alb-t2", "alb-t3")]}}

    def test_feedback_lands_on_the_track_that_was_playing_lag_seconds_ago(self):
        self.assertEqual(RT.resolve_at(self.status("alb-t2", 200.0, 1), self.IDS, 45), ("alb-t2", 155.0, "playing"))

    def test_a_lag_past_the_tracks_start_goes_to_the_one_before(self):
        # 20 s into t2 (or 20 s into a DJ seam), 45 s ago t1 was ending or blending out
        self.assertEqual(RT.resolve_at(self.status("alb-t2", 20.0, 1), self.IDS, 45), ("alb-t1", None, "previous"))
        self.assertEqual(RT.resolve_at(self.status("alb-t1", 20.0, 0), self.IDS, 45), ("alb-t3", None, "previous"))

    def test_a_queued_song_or_unknown_playlist_falls_back_to_the_current_track(self):
        st = {"label": "alb-t3", "position": 10.0, "playlist": {"current": None, "entries": []}}
        self.assertEqual(RT.resolve_at(st, self.IDS, 45), ("alb-t3", 0.0, "playing"))
        with self.assertRaises(SystemExit):
            RT.resolve_at({"label": "C4/1", "position": 5.0}, self.IDS, 45)

    def test_a_spoken_rating_becomes_the_score_and_bare_numbers_do_not(self):
        # Harry, 1 Nov 10:04: "Chirp feedback, the accelerando-decelerando on the current track is really good. Rate it a 9."
        self.assertEqual(RT.spoken_score("the accelerando-decelerando on the current track is really good. Rate it a 9."), 9.0)
        for text, want in (("give it an 8.5", 8.5), ("score it 7", 7.0), ("honestly 9/10", 9.0),
                           ("nine out of ten", 9.0), ("rate this one a six", 6.0), ("rate it 10", 10.0)):
            self.assertEqual(RT.spoken_score(text), want, text)
        for text in ("the 9th bar is muddy", "four bars in the hats go wrong", "rate it 11", "too loud at 3:20",
                     "the riser at 2 minutes"):
            self.assertIsNone(RT.spoken_score(text), text)


class DistributionKit(unittest.TestCase):
    def test_upload_sheet_lists_every_field_and_track(self):
        meta = {"album": "Soft Concrete", "artist": "chirpers", "year": 2026, "genres": ["Electronic", "Drum & Bass"],
                "cover": "cover-3000.jpg", "songwriter": "A Person", "ai_disclosure": "AI-assisted composition",
                "explicit": False, "tracks": [{"n": 1, "title": "First Light", "file": "01 - First Light.wav",
                                               "seconds": 179.6, "sha256": "ab" * 32, "verified": True},
                                              {"n": 2, "title": "Last Night Bus", "file": None, "seconds": 157.3,
                                               "sha256": None, "verified": False}]}
        sheet = CH.upload_sheet(meta, {"distributor": "DistroKid", "language": "instrumental"})
        for want in ("Artist name: **chirpers**", "Primary genre: Electronic; secondary: Drum & Bass", "cover-3000.jpg",
                     "Songwriter / composer (every track): **A Person**", "AI disclosure: AI-assisted composition",
                     "| 1 | First Light | `01 - First Light.wav` | 3:00 | abababababab | yes |", "| 2 | Last Night Bus |"):
            self.assertIn(want, sheet)
        self.assertIn("| NO |", sheet)
        self.assertTrue(CH.master_verified("cut from the continuous mix, verified identical to the released mix"))
        self.assertFalse(CH.master_verified("from the released MP3 (lossy source): no render reproduces the release"))
        self.assertFalse(CH.master_verified("near: lossless render, corr 0.99981"))

    def test_mp3_equivalence_accepts_an_offset_encode_and_rejects_different_music(self):
        import subprocess
        d = tempfile.mkdtemp()
        try:
            sr = 48000
            t = np.arange(sr * 4) / sr
            x = (0.3 * np.sin(2 * np.pi * 220 * t) * (1 + 0.5 * np.sin(2 * np.pi * 1.5 * t))).astype(np.float32)
            y = (0.3 * np.sin(2 * np.pi * 233 * t) * (1 + 0.5 * np.sin(2 * np.pi * 1.1 * t))).astype(np.float32)
            for name, sig in (("a", x), ("b", y)):
                subprocess.run(["ffmpeg", "-loglevel", "error", "-f", "f32le", "-ar", str(sr), "-ac", "1", "-i", "-",
                                os.path.join(d, name + ".wav")], input=sig.tobytes(), check=True)
            # the 'release': a's MP3 with 177 extra samples of silence at the start (an older encoder's padding)
            pad = np.concatenate([np.zeros(177, np.float32), x])
            subprocess.run(["ffmpeg", "-loglevel", "error", "-f", "f32le", "-ar", str(sr), "-ac", "1", "-i", "-", "-c:a",
                            "libmp3lame", "-q:a", "0", os.path.join(d, "rel.mp3")], input=pad.tobytes(), check=True)
            same = CH.mp3_equivalent(os.path.join(d, "rel.mp3"), os.path.join(d, "a.wav"), 0.0)
            other = CH.mp3_equivalent(os.path.join(d, "rel.mp3"), os.path.join(d, "b.wav"), 0.0)
            self.assertTrue(same["ok"], same)
            self.assertFalse(other["ok"], other)
        finally:
            shutil.rmtree(d, ignore_errors=True)


class Coverage(unittest.TestCase):
    def test_song_features_reads_the_plan_and_the_score(self):
        canon = {"tempo": [{"at": "0b", "bpm": 120}, {"at": "64b", "bpm": 124, "ramp": True}],
                 "tuning": {"edo": 19, "ramp": "8bar"}, "vars": {"storm": {"system": {"type": "lorenz"}}},
                 "patches": {"g": {"synth": {"layers": [{"type": "pluck"}, {"type": "osc", "wave": "saw"}]},
                                   "fx": [{"type": "amp"}, {"type": "cab"}]}},
                 "tracks": [{"name": "a", "auto": [{"x": 1}], "fx": [{"type": "filter", "cutoff": 900}, {"type": "morph"},
                                                                    {"type": "filter", "kind": "ladder"}],
                             "notes": [{"at": 0, "pitch": "C4", "ph": "k", "glide": 0.1}]}]}
        raw = 'score: "k(3,8)/16 (C|E)/8 F1/16?0.6"\ngen: [{"type": "ca", "rule": 30}]'
        got = CH.song_features(canon, raw)
        for want in ("tempo map", "tuning", "tuning:edo", "tuning:ramp", "vars", "var system", "pluck", "wave:saw", "amp", "cab",
                     "guitar", "auto", "kind:lp", "morph", "ladder", "voice (tts)", "glide", "euclid", "choices", "chance", "gen:ca"):
            self.assertIn(want, got)
        self.assertNotIn("wave:sine", got)
        self.assertNotIn("gen:lorenz", got)       # a var system, not a track gen (that's 'var system')
        self.assertNotIn("meter change", got)

    def test_bytebeat_is_a_feature_and_its_formula_is_not_score_syntax(self):
        # engine 709cf900 (wM, bd-e999ad): `type: bytebeat`. Its C formula's `|` and `?` must not read as choices or chance
        canon = {"patches": {"bb": {"synth": {"layers": [{"type": "bytebeat",
                                                         "bytebeat": {"formula": "t*(t>>9|t>>13)&t>>6"}}]}}}}
        got = CH.song_features(canon, 'bytebeat: {formula: "t*(t>>9|t>>13)&t>>6", clock: 8000}\n'
                                      "other: {formula: 't>5?(t|3):t'}")
        self.assertIn("bytebeat", got)
        self.assertNotIn("choices", got)
        self.assertNotIn("chance", got)
        self.assertIn("bytebeat", CH.COVERAGE_CATALOGUE["synthesis"])
        # engine 6014b933 (wM, bd-aa2cda): Xenakis's GENDYN
        self.assertIn("gendyn", CH.song_features({"patches": {"g": {"synth": {"layers": [{"type": "gendyn"}]}}}}, ""))
        self.assertIn("gendyn", CH.COVERAGE_CATALOGUE["synthesis"])
        # engine 1a5a0572 (wM, bd-d036e1): VOSIM pulse trains
        self.assertIn("vosim", CH.song_features({"patches": {"v": {"synth": {"layers": [{"type": "vosim"}]}}}}, ""))
        self.assertIn("vosim", CH.COVERAGE_CATALOGUE["synthesis"])
        # engine 758ba1dc (wM, bd-83b17b): wave terrain synthesis
        self.assertIn("terrain", CH.song_features({"patches": {"w": {"synth": {"layers": [{"type": "terrain"}]}}}}, ""))
        self.assertIn("terrain", CH.COVERAGE_CATALOGUE["synthesis"])
        # engine f6713421 (wM, bd-db5db5): Casio CZ phase distortion
        self.assertIn("pd", CH.song_features({"patches": {"c": {"synth": {"layers": [{"type": "pd"}]}}}}, ""))
        self.assertIn("pd", CH.COVERAGE_CATALOGUE["synthesis"])
        # engine f3872739 (wM, bd-1d50cb): audio-rate strange attractors
        self.assertIn("chaos", CH.song_features({"patches": {"r": {"synth": {"layers": [{"type": "chaos"}]}}}}, ""))
        self.assertIn("chaos", CH.COVERAGE_CATALOGUE["synthesis"])
        # engine 8f150090 (wM, bd-7680b6): Karplus-Strong as published
        self.assertIn("ks", CH.song_features({"patches": {"k": {"synth": {"layers": [{"type": "ks"}]}}}}, ""))
        self.assertIn("ks", CH.COVERAGE_CATALOGUE["synthesis"])
        # engine ee46ab71 (wM, bd-ebc329): scanned synthesis (Verplank, Mathews, Shaw 2000)
        self.assertIn("scanned", CH.song_features({"patches": {"s": {"synth": {"layers": [{"type": "scanned"}]}}}}, ""))
        self.assertIn("scanned", CH.COVERAGE_CATALOGUE["synthesis"])
        # engine 817a5de6 (wM, bd-5bfd0c): Chebyshev waveshaping layer; not the fx-style `shape: fold` strings
        got = CH.song_features({"patches": {"c": {"synth": {"layers": [{"type": "shaper", "shaper": {"harmonics": [1, 0.5]}}]}}}}, "")
        self.assertIn("shaper", got)
        self.assertFalse(any(f.startswith("shape:") for f in got))
        self.assertIn("shaper", CH.COVERAGE_CATALOGUE["synthesis"])
        # engine 91b04b25 (wM, bd-cdab5e): FOF / CHANT formant-grain singing
        self.assertIn("fof", CH.song_features({"patches": {"f": {"synth": {"layers": [{"type": "fof"}]}}}}, ""))
        self.assertIn("fof", CH.COVERAGE_CATALOGUE["synthesis"])
        self.assertIn("kuramoto", CH.song_features({"patches": {"k": {"synth": {"layers": [{"type": "kuramoto", "coupling": 1.5}]}}}}, ""))
        self.assertIn("kuramoto", CH.COVERAGE_CATALOGUE["synthesis"])
        # engine c7606671 (wM, bd-4f38a2): Chowning-style moving sources, canonical {"type": "orbit", ...}
        self.assertIn("orbit", CH.song_features({"tracks": [{"fx": [{"type": "orbit", "rate": "1/2", "radius": 3.0}]}]}, ""))
        self.assertIn("orbit", CH.COVERAGE_CATALOGUE["fx"])
        # engine 78e838c5 (wM, bd-8ec8ed): LPC-10 speech resynthesis
        self.assertIn("lpc", CH.song_features({"tracks": [{"fx": [{"type": "lpc", "bits": 5}]}]}, ""))
        self.assertIn("lpc", CH.COVERAGE_CATALOGUE["fx"])
        self.assertIn("waveset", CH.song_features({"tracks": [{"fx": [{"type": "waveset", "mode": "reverse"}]}]}, ""))
        self.assertIn("waveset", CH.COVERAGE_CATALOGUE["fx"])
        self.assertIn("pvoc", CH.song_features({"tracks": [{"fx": [{"type": "pvoc", "mode": "robot", "pitch": "D3"}]}]}, ""))
        self.assertIn("pvoc", CH.COVERAGE_CATALOGUE["fx"])
        self.assertIn("choices", CH.song_features({}, "score: (C4|E4|G4)/4"))

    def test_life_henon_and_walk_systems_are_features(self):
        # engine ade7b930 (wM, bd-752bf7): three more gen/var systems
        raw = "gen: {type: life, width: 16, height: 8}\nvars: {x: {type: henon, axis: x}, y: {type: 'walk', step: 2}}"
        got = CH.song_features({}, raw)
        self.assertTrue({"gen:life", "gen:henon", "gen:walk"} <= got)
        self.assertTrue({"gen:life", "gen:henon", "gen:walk"} <= set(CH.COVERAGE_CATALOGUE["systems"]))

    def test_a_default_oscillator_layer_is_a_sine(self):
        # the canonical plan prunes the default wave, so an oscillator at its defaults is `{}` (t12's `partial`)
        got = CH.song_features({"patches": {"partial": {"synth": {"layers": [{}]}}}}, "")
        self.assertIn("wave:sine", got)
        got = CH.song_features({"patches": {"p": {"synth": {"layers": [{"wave": "saw"}, {"type": "modal"}]}}}}, "")
        self.assertNotIn("wave:sine", got)

    def test_physical_sub_kinds_are_read_from_exciter_and_modes(self):
        canon = {"patches": {"p": {"synth": {"layers": [{"type": "wind", "exciter": "lips"}, {"type": "wind"},
                                                        {"type": "modal", "modes": "gong"}, {"type": "modal"}]}}}}
        got = CH.song_features(canon, "")
        for want in ("lips", "reed", "gong", "membrane", "modal"):     # reed and membrane are the defaults
            self.assertIn(want, got)
        self.assertNotIn("jet", got)
        cat = {f for fs in CH.COVERAGE_CATALOGUE.values() for f in fs}
        self.assertTrue({"reed", "jet", "lips", "sax", "membrane", "plate", "cymbal", "gong", "bar", "vibes", "glock",
                         "bell"} <= cat)

    def test_meter_changes_on_tempo_map_points(self):
        def mc(tempo, meter=None):
            canon = {"tempo": tempo, **({"meter": meter} if meter else {})}
            return "meter change" in CH.song_features(canon, "")
        self.assertTrue(mc([{"at": "0b", "bpm": 120}, {"at": "64b", "bpm": 120, "meter": "7/8"}]))   # one point off 4/4
        self.assertTrue(mc([{"at": "0b", "bpm": 140, "meter": "4/4"}, {"at": "80b", "bpm": 140, "meter": "7/8"},
                            {"at": "136b", "bpm": 140, "meter": "4/4"}]))
        self.assertFalse(mc([{"at": "0b", "bpm": 120, "meter": "7/8"}, {"at": "64b", "bpm": 124}]))  # 7/8 throughout
        self.assertFalse(mc([{"at": "0b", "bpm": 120}, {"at": "64b", "bpm": 120, "meter": "3/4"}], meter="3/4"))
        self.assertTrue(mc([{"at": 0, "bpm": 120}, {"at": 32, "bpm": 120, "meter": "5/4"}], meter="3/4"))


class RoundTypes(unittest.TestCase):
    def test_round_type_is_opt_in_reproducible_and_overridable(self):
        d = os.path.join(TMP, "compose", "rt")
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "album.json"), "w") as f:
            json.dump({"id": "rt", "params": {"rounds": {"whole": 0.4, "section": 0.4, "palette": 0.2}}}, f)
        c = {"id": "rt-t1", "mode": "compose", "album": "rt", "rounds": 7}
        t = CH.C.round_type(c)
        self.assertIn(t, ("whole", "section", "palette"))
        self.assertEqual(t, CH.C.round_type(dict(c)))                     # same song, same round: the same type
        seen = {CH.C.round_type({**c, "rounds": r}) for r in range(40)}
        self.assertEqual(seen, {"whole", "section", "palette"})          # every type comes up across rounds
        self.assertEqual(CH.C.round_type(c, "palette"), "palette")       # next --type overrides
        before = [CH.C.round_type({**c, "rounds": r}) for r in range(40)]
        album = {"id": "rt", "params": {"rounds": {"whole": 0.4, "section": 0.4, "palette": 0.2}},
                 "tracks": [{"n": 1, "id": "rt-t1", "rounds": {"whole": 0.4, "section": 0.6}}, {"n": 2, "id": "rt-t2"}]}
        with open(os.path.join(d, "album.json"), "w") as f:
            json.dump(album, f)
        own = {CH.C.round_type({**c, "rounds": r}) for r in range(40)}
        self.assertEqual(own, {"whole", "section"})                       # a song's own weights: its palette is settled
        other = [CH.C.round_type({**c, "id": "rt-t2", "rounds": r}) for r in range(40)]
        self.assertIn("palette", other)                                   # the album's weights for every other song,
        album["tracks"][0].pop("rounds")
        with open(os.path.join(d, "album.json"), "w") as f:
            json.dump(album, f)
        self.assertEqual([CH.C.round_type({**c, "rounds": r}) for r in range(40)], before)   # and the same draws without them
        with open(os.path.join(d, "album.json"), "w") as f:
            json.dump({"id": "rt", "tracks": [{"n": 1, "id": "rt-t1", "rounds": {"whole": 1}}]}, f)
        self.assertIsNone(CH.C.round_type(c))                             # no params.rounds: no type line, whatever a track says
        with open(os.path.join(d, "album.json"), "w") as f:
            json.dump({"id": "rt"}, f)
        self.assertIsNone(CH.C.round_type(c))
        self.assertIsNone(CH.C.round_type({"id": "x", "mode": "climb"}))

    def test_the_section_ledger_records_who_focused_which_window(self):
        import sectionmap as SM
        quiet(SM.main, ["alb-t3", "--mark", "2", "--note", "the bridge, thinned", "--as", "chirper-x", "--no-git"])
        last = SM.read_ledger("alb-t3")[-1]
        self.assertEqual((last["who"], last["window"], last["note"]), ("chirper-x", 2, "the bridge, thinned"))


class IllusionPresence(unittest.TestCase):
    def test_a_buried_half_and_a_present_half(self):
        sr, n = 48000, 48000 * 40
        tt = np.arange(n) / sr
        bed = (0.3 * np.sin(2 * np.pi * 220 * tt)).astype(np.float32)
        ill = np.where(tt < 20, 0.003, 0.3).astype(np.float32) * np.sin(2 * np.pi * 330 * tt).astype(np.float32)
        full = np.stack([bed + ill] * 2, axis=1)
        lu, share, gap, near = CH.illusion_presence(full, np.stack([ill] * 2, axis=1), sr)
        self.assertAlmostEqual(share, 0.5, delta=0.12)      # buried 40 dB for the first 20 s, level after
        self.assertGreaterEqual(gap, 15)
        self.assertLess(lu, 0)


class Mixtape(unittest.TestCase):
    def test_seams_overlap_with_a_linear_crossfade_that_cannot_clip(self):
        a = np.full((100, 2), 0.9, dtype=np.float32)
        b = np.full((80, 2), -0.9, dtype=np.float32)
        c = np.full((50, 2), 0.5, dtype=np.float32)
        out = []
        CH.mix_stream(iter([(a, 0), (b, 20), (c, 10)]), out.append)
        y = np.concatenate(out)
        self.assertEqual(len(y), 100 + 80 + 50 - 20 - 10)
        self.assertLessEqual(float(np.abs(y).max()), 0.9 + 1e-6)          # never past the louder input
        self.assertAlmostEqual(float(y[80, 0]), 0.9, places=5)            # crossfade starts on the outgoing track
        self.assertLess(float(y[99, 0]), -0.8)                            # ...and ends on the incoming one
        self.assertAlmostEqual(float(y[-1, 0]), 0.5, places=5)

    def test_a_bass_swap_hands_the_lows_over_at_its_bar_and_fades_the_highs(self):
        sr, n = 48000, 48000 * 4
        tt = np.arange(n) / sr
        tone = lambda f, a: np.stack([a * np.sin(2 * np.pi * f * tt)] * 2, axis=1).astype(np.float32)  # noqa: E731
        out, inn = tone(50, 0.5) + tone(2000, 0.3), tone(70, 0.5) + tone(3000, 0.3)
        y = CH.bass_swap(out, inn, n // 2, sr // 4, sr)

        def amp(sig, f, a, b):                       # the amplitude of F in sig[a:b] (projection onto the tone)
            seg, ts = sig[a:b, 0], tt[a:b]
            return 2 * abs(np.mean(seg * np.exp(-2j * np.pi * f * ts)))
        q = n // 8
        self.assertGreater(amp(y, 50, q, 3 * q), 0.4)            # first half: the outgoing bass, full
        self.assertLess(amp(y, 70, q, 3 * q), 0.05)              # ...and none of the incoming's
        self.assertLess(amp(y, 50, 5 * q, 7 * q), 0.05)          # second half: the incoming bass only
        self.assertGreater(amp(y, 70, 5 * q, 7 * q), 0.4)
        self.assertAlmostEqual(amp(y, 2000, 0, q // 2), 0.3 * (1 - 1 / 32), delta=0.02)   # highs: a linear fade
        self.assertAlmostEqual(amp(y, 3000, n - q // 2, n), 0.3 * (1 - 1 / 32), delta=0.02)
        self.assertLessEqual(float(np.abs(y).max()), float(max(np.abs(out).max(), np.abs(inn).max())) + 1e-6)

    def test_mix_stream_passes_a_swap_through(self):
        a = np.zeros((1000, 2), dtype=np.float32)
        out = []
        CH.mix_stream(iter([(a, 0, None), (a, 200, (100, 10))]), out.append)
        self.assertEqual(len(np.concatenate(out)), 1800)

    def test_seam_swaps_read_the_mixplan(self):
        d = os.path.join(TMP, "compose", "sw")
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "mixplan.md"), "w") as f:
            f.write("| seam | overlap (bars) | swap |\n|---|---|---|\n| t1 -> t2 | 16 | 9 |\n| t2 -> t3 | 16 | mid |\n"
                    "| t3 -> t4 | 16 | no |\n| t4 -> t5 | 16 | |\n")
        self.assertEqual(CH.seam_swaps("sw"), {(1, 2): 9.0, (2, 3): "mid", (3, 4): None})

    def test_only_a_swap_cells_leading_token_counts(self):
        # the composers write their measurements after the keyword (31 Oct: 'no (... 3.3 dB ...)' played as 3.3 bars in)
        d = os.path.join(TMP, "compose", "sw2")
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "mixplan.md"), "w") as f:
            f.write("| seam | overlap (bars) | swap |\n|---|---|---|\n"
                    "| t2 -> t3 | 16 | mid (measured with chirpers.py seam 2: linear sub range 6.2 dB) |\n"
                    "| t11 -> t12 | 16 | no (measured: the linear crossfade's sub range 3.3 dB) |\n"
                    "| t12 -> t13 | 16 | 9 (where t13's kick lands; 4.4 dB) |\n| t13 -> t14 | 16 | maybe later |\n")
        self.assertEqual(CH.seam_swaps("sw2"), {(2, 3): "mid", (11, 12): None, (12, 13): 9.0})

    def test_seam_overlaps_read_the_mixplan(self):
        d = os.path.join(TMP, "compose", "mx")
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "mixplan.md"), "w") as f:
            f.write("| seam | out | in | tempo at seam | key | overlap (bars) | handover |\n|---|---|---|---|---|---|---|\n"
                    "| t1 -> t2 | x | y | 122 | 8A | 32 bars | hats |\n| t2 -> t3 | | | | | | |\n")
        seams, default = CH.seam_overlaps("mx", 16)
        self.assertEqual((seams, default), ({(1, 2): 32.0}, 16))


class RebaselineRace(unittest.TestCase):
    def test_a_round_landing_mid_run_changes_the_snapshot(self):
        before = {"rounds": 12, "best": {"version": "v8", "score": 97.735}}
        self.assertEqual(CH.snapshot(before), (12, "v8"))
        after = {"rounds": 13, "best": {"version": "v9", "score": 98.003}}   # Thirteen Teeth, 28 Oct 23:09
        self.assertNotEqual(CH.snapshot(before), CH.snapshot(after))


class Ratings(unittest.TestCase):
    def test_harry_rating_feeds_human_with_stale_half_weight(self):
        quiet(RT.main, ["alb-t2", "7.5", "--note", "great intro riff", "--no-git"])
        quiet(RT.main, ["alb-t2", "6", "--who", "chirper-two", "--no-git"])
        rs = [r for r in CS.ratings("alb") if r["id"] == "alb-t2"]   # the album file also holds other tracks' ratings
        self.assertEqual([(r["who"], r["score"]) for r in rs], [("harry", 7.5), ("chirper-two", 6.0)])
        ctx = {"id": "alb-t2", "ratings": rs, "version": None, "owner": "chirper-one"}
        s, d = CS.m_human(ctx)
        self.assertEqual((s, d["weight_scale"]), (75.0, 1.0))
        ctx["version"] = "v3"
        rs[0]["version"] = "v1"
        self.assertEqual(CS.m_human(ctx)[1]["weight_scale"], 0.5)          # rated an older version
        self.assertEqual(CS.m_peer(ctx)[0], 60.0)                           # chirper-two, not the owner
        rs += [{"id": "alb-t2", "who": "harry", "note": "a note, no score"}, {"id": "alb-t2", "who": "chirper-zero", "note": "n"}]
        self.assertEqual((CS.m_human(ctx)[0], CS.m_peer(ctx)[0]), (75.0, 60.0))   # note-only entries never crash or count
        with self.assertRaises(SystemExit):
            quiet(RT.main, ["old-song", "5", "--no-git"])                   # only compositions are rated

    def test_a_rating_makes_the_best_stale_until_it_is_re_measured(self):
        # chirper-three, 29 Oct: Harry rated Hail on a Music Box v3 8.0; like for like v3 fell 98.15 -> 92.50, and v4's
        # 92.58 was logged as not kept against the stored pre-rating 98.15
        with open(os.path.join(TMP, "songs", "alb-t3.yaml"), "w") as f:
            f.write("tempo: 86\n")
        quiet(CH.C.cmd_done, ["alb-t3", "--version", "v3", "--score", "98.15", "--note", "v3", "--no-git", "--as", "chirper-two"])
        quiet(RT.main, ["alb-t3", "6", "--who", "chirper-two", "--no-git"])           # the owner's own rating: not a term
        self.assertNotIn("stale", reg()["alb-t3"]["best"])
        quiet(RT.main, ["alb-t3", "8", "--note", "glitch resample", "--no-git"])
        st = reg()["alb-t3"]["best"]["stale"]
        self.assertEqual((st["who"], st["rating"], st["version"], st["score"]), ("harry", 8.0, "v3", 98.15))
        self.assertIn("BEST IS STALE: 98.15 (v3)", "\n".join(CH.C.compose_brief(reg()["alb-t3"])))
        rounds = reg()["alb-t3"]["rounds"]
        with self.assertRaises(SystemExit):                                  # refuses an unfair comparison, records nothing
            quiet(CH.C.cmd_done, ["alb-t3", "--version", "v4", "--score", "92.58", "--note", "v4", "--no-git", "--as", "chirper-two"])
        self.assertEqual(reg()["alb-t3"]["rounds"], rounds)
        quiet(CH.C.cmd_done, ["alb-t3", "--version", "v4", "--score", "92.58", "--best-now", "92.50", "--note", "v4",
                              "--no-git", "--as", "chirper-two"])
        b = reg()["alb-t3"]["best"]
        self.assertEqual((b["version"], b["score"]), ("v4", 92.58))          # kept like for like
        self.assertNotIn("stale", b)
        quiet(CH.C.cmd_done, ["alb-t3", "--version", "v5", "--score", "92.0", "--note", "worse", "--no-git", "--as", "chirper-two"])
        self.assertEqual(reg()["alb-t3"]["best"]["version"], "v4")          # an ordinary loss records as before
        c = {"best": {"score": 92.58, "version": "v4", "stale": {"since": "x"}}, "rounds": 3}
        CH.apply_rescore(c, {0: 92.4}, "r", "eco", "t")
        self.assertNotIn("stale", c["best"])                                # a rebaseline clears it too

    def test_now_resolves_the_playing_climb(self):
        ids = {"alb-t1", "alb-t3"}
        self.assertEqual(RT.resolve_now({"label": "alb-t3"}, ids), "alb-t3")
        entries = [{"label": "alb-t1"}, {"label": "alb-t3"}]
        self.assertEqual(RT.resolve_now({"label": "F2,C3/1+1", "playlist": {"current": 0, "entries": entries}}, ids), "alb-t1")
        self.assertEqual(RT.resolve_now({"label": "x", "playlist": {"current": {"label": "alb-t3"}}}, ids), "alb-t3")
        with self.assertRaises(SystemExit) as e:
            RT.resolve_now({"label": "F2,C3/1+1+1", "playlist": {"current": None, "entries": entries}}, ids)
        self.assertIn("rate it by id", str(e.exception))


def piece(sections, sr=L.SR):
    """Concatenated synthetic sections: (seconds, root Hz, pulse period s, level)."""
    out = []
    rng = np.random.default_rng(0)
    for sec, f0, period, lvl in sections:
        t = np.arange(int(sec * sr)) / sr
        x = lvl * 0.25 * (np.sin(2 * np.pi * f0 * t) + 0.5 * np.sin(2 * np.pi * 1.5 * f0 * t))
        for k in np.arange(0, sec, period):
            i, n = int(k * sr), int(0.05 * sr)
            x[i:i + n] += lvl * 0.6 * rng.standard_normal(min(n, len(x) - i)) * np.exp(-np.arange(min(n, len(x) - i)) / (0.008 * sr))
        out.append(x)
    x = np.concatenate(out)
    return np.stack([x, x], 1).astype(np.float32)


def ctx_of(x, album=None, others=None):
    F = L.Feat(x)
    dur = len(x) / L.SR
    X = CS.frames(F)
    secs = CS.section_feats(F, x, CS.section_bounds(F, dur, X), X)
    me = CS.features(x, F, dur)
    return {"id": "p", "x": x, "F": F, "dur": dur, "album": album or {"tracks": []}, "slot": {"length": [60, 90]},
            "sections": secs, "me": me, "density": me["density"], "others": others or {}, "ratings": [],
            "owner": None, "version": None, "envelope": None}


class Measures(unittest.TestCase):
    def test_loop_scores_below_a_sectioned_piece(self):
        loop = ctx_of(piece([(64, 110, 0.5, 1.0)]))
        song = ctx_of(piece([(16, 110, 0.5, 1.0), (16, 147, 0.375, 0.4), (16, 110, 0.5, 1.0), (16, 98, 0.3, 0.7)]))
        self.assertLess(len(loop["sections"]), len(song["sections"]))
        self.assertLess(CS.m_variety(loop)[0], CS.m_variety(song)[0])
        self.assertLess(CS.score(loop)["total"], CS.score(song)["total"])

    def test_plugin_and_weights(self):
        c = ctx_of(piece([(30, 110, 0.5, 1.0), (30, 147, 0.4, 0.5)]), album={"tracks": [], "weights": {"mine": 0.5}})
        base = CS.score(c)
        with_plugin = CS.score(c, {"mine": lambda ctx: (100.0, {"why": "test"})})
        self.assertIn("mine", with_plugin["terms"])
        self.assertGreater(with_plugin["total"], base["total"])
        self.assertNotIn("human", base["terms"])                          # no rating: the term is skipped, not 0

    def test_fft_autocorr_and_tempo_match_the_direct_forms(self):
        o = np.random.default_rng(3).standard_normal(4000)
        self.assertLess(float(np.abs(CS.autocorr(o, 500) - np.correlate(o, o, "full")[3999:4499]).max()), 1e-9)
        F = L.Feat(piece([(20, 110, 0.4, 1.0)]))
        self.assertAlmostEqual(CS.tempo(F.onset), L.tempo(F.onset), places=6)

    def test_spectrum_tolerates_a_clean_track(self):
        c = ctx_of(piece([(30, 110, 0.5, 1.0), (30, 147, 0.4, 0.5)]))
        c["envelope"] = CS.profile(c["F"]) + np.where(np.arange(40) % 2, 5.0, -5.0)     # 5 dB off in every band
        self.assertEqual(CS.m_spectrum(c)[0], 100.0)                                     # within the 6 dB default
        c["album"] = {"tracks": [], "spectrum_tolerance_db": 3.0}
        self.assertLess(CS.m_spectrum(c)[0], 60.0)

    def test_declared_tempo_sets_the_rhythm_grid(self):
        d = tempfile.mkdtemp(dir=TMP)
        for name, text in (("a.yaml", "about: x\ntempo: 96  # bpm\ntracks:\n  - name: g\n"), ("b.json", '{"tempo": 128}'),
                           ("c.yaml", "about: none\n")):
            with open(os.path.join(d, name), "w") as f:
                f.write(text)
        self.assertEqual([CS.declared_tempo(os.path.join(d, n)) for n in ("a.yaml", "b.json", "c.yaml", "missing")],
                         [96.0, 128.0, None, None])
        c = ctx_of(piece([(30, 110, 0.5, 1.0), (30, 147, 0.375, 0.6)]))
        est = CS.m_rhythm(c)[1]
        self.assertFalse(est["declared"])
        c["bpm"] = 120.0
        dec = CS.m_rhythm(c)[1]
        self.assertEqual((dec["declared"], dec["tempo"], dec["pulse_estimate"]), (True, 120.0, est["pulse_estimate"]))

    def test_recurrence_is_continuous_at_the_old_threshold(self):
        def ctx(sim):
            v0, v1 = np.array([1.0, 0.0]), np.array([0.0, 1.0])
            v3 = np.array([sim, np.sqrt(1 - sim * sim)])
            return {"sections": [{"vec": v} for v in (v0, v1, v1 * -1, v3)]}
        lo, hi = CS.m_recurrence(ctx(0.598))[0], CS.m_recurrence(ctx(0.62))[0]
        self.assertLess(abs(hi - lo), 5.0)                     # was 18.9 vs 57.4 across a hard 0.6 cut

    def test_profile_ignores_bands_with_no_fft_bins(self):
        # chirper-zero, 30 Oct: bands 0 (30-35 Hz) and 3 (48-56 Hz) hold no bins at NFFT 4096 / 48 kHz
        self.assertEqual([i for i in range(40) if not CS.LIVE[i]], [0, 3])

        class F:
            logb = np.full((40, 4), -30.0)
        F.logb[[0, 3]] = -100.0                                   # the empty bands' floor
        F.logb[10] = -20.0
        p = CS.profile(F)
        self.assertEqual((p[0], p[3]), (0.0, 0.0))
        self.assertAlmostEqual(float(p[CS.LIVE].mean()), 0.0)    # normalised over live bands only
        self.assertAlmostEqual(float(p[10] - p[11]), 10.0)

    def test_recurrence_band_is_the_albums_to_tune(self):
        # chirper-two, 30 Oct: a slow post-rock crescendo reads as too repetitive under the fixed 0.25-0.7 band
        v = [np.array([1.0, 0.0])] * 6                          # every section returns: share 1.0
        c = {"sections": [{"vec": x} for x in v]}
        base = CS.m_recurrence(c)[0]
        self.assertEqual(base, CS.m_recurrence({**c, "album": {"weights": {}}})[0])   # no params: unchanged
        tuned = CS.m_recurrence({**c, "album": {"params": {"recurrence": {"band": [0.25, 1.0]}}}})[0]
        self.assertGreater(tuned, base)

    def test_structure_tolerates_record_like_section_lengths(self):
        def ctx(lens):
            t, secs = 0.0, []
            for n in lens:
                secs.append({"a": t, "b": t + n})
                t += n
            return {"sections": secs, "dur": t}
        a = CS.m_structure(ctx([61, 10, 10, 10, 11, 20, 19, 62, 61, 81, 41, 51, 20, 36]))[0]   # cv .66
        b = CS.m_structure(ctx([61, 10, 10, 10, 11, 20, 19, 123, 81, 41, 51, 20, 36]))[0]      # one merge: cv .86
        self.assertEqual((a, b), (100.0, 100.0))

    def test_flow_grades_large_joins(self):
        def flow(jump):
            me = {"head": {"level": -20.0, "profile": [0.0] * 40}, "tail": {"level": -20.0, "profile": [0.0] * 40}}
            nb = {"head": {"level": -20.0, "profile": [0.0] * 40}, "tail": {"level": -20.0 - jump, "profile": [0.0] * 40}}
            ctx = {"others": {"a": nb}, "slot": {"n": 2}, "album": {"tracks": [{"n": 1, "id": "a"}, {"n": 2, "id": "p"}]},
                   "me": me}
            return CS.m_flow(ctx)[0]
        self.assertEqual(flow(4.0), 100.0)
        wb = CS.worst_bands([0.0] * 39 + [12.0], [0.0] * 39 + [-6.0], n=1)
        self.assertEqual(wb, [(14792, 18.0)])                 # the top band (centre ~14.8 kHz) sticks out by 18 dB
        self.assertGreater(flow(14.0) - flow(23.0), 10.0)     # was 6.8 vs 0.7 of a 50-point half: no gradient

    def test_music_end_ignores_a_dead_stop_s_silence(self):
        # chirper-zero, 29 Oct: a tapestop on the last bar leaves seconds of digital silence that section_bounds read as
        # a section of its own (Window Seat: total 92.25 -> 96.65); sections now end where the music does
        sr = 48000
        t = np.arange(10 * sr) / sr
        x = np.stack([0.3 * np.sin(2 * np.pi * 220 * t)] * 2, 1)
        x[7 * sr:] = 0.0                                                     # the deck stops at 7 s
        x[int(6.9 * sr):7 * sr] *= np.linspace(1, 0.0005, int(0.1 * sr))[:, None]
        self.assertAlmostEqual(CS.music_end(x, sr), 7.0, places=1)
        self.assertAlmostEqual(CS.music_end(x[:7 * sr], sr), 7.0, places=1)   # no tail: unchanged
        x[int(8.5 * sr):int(8.6 * sr)] = 1e-4                                # -80 dBFS hiss is still silence
        self.assertAlmostEqual(CS.music_end(x, sr), 7.0, places=1)
        self.assertEqual(CS.music_end(np.zeros((sr, 2)), sr), 1.0)          # all silent: the whole length

    def test_flow_and_distinct_need_neighbours(self):
        x = piece([(30, 110, 0.5, 1.0), (30, 147, 0.4, 0.5)])
        c = ctx_of(x)
        self.assertEqual(CS.m_flow(c)[0], None)
        twin = dict(c["me"])
        c2 = ctx_of(x, album={"tracks": [{"n": 1, "id": "a"}, {"n": 2, "id": "p"}]}, others={"a": twin})
        c2["slot"] = {"n": 2, "length": [60, 90]}
        self.assertLess(CS.m_distinct(c2)[0], 10.0)                          # an identical twin is not distinct
        self.assertIsNotNone(CS.m_flow(c2)[0])


if __name__ == "__main__":
    unittest.main()
