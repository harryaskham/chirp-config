#!/usr/bin/env python3
"""tools/stembal.py: a mix's nine bands beside reference records' separated stems (chirper-zero, Common Time).

Hermetic: synthetic stems (one sine each), and a stand-in engine that "renders" a sine per soloed track, so the numbers
are known: three parts of equal level, one in each of three bands.

  python3 tools/tests/test_stembal.py      (from ~/.config/chirp; a few seconds; needs ffmpeg, as the tool does)
"""
import contextlib
import io
import json
import math
import os
import shutil
import stat
import struct
import sys
import tempfile
import unittest
import wave

TOOLS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, TOOLS)
import stembal as S  # noqa: E402

FREQ = {"kick": 50.0, "bass": 100.0, "gl": 1500.0, "pad": 6000.0}     # bands 0 (<60), 1 (-120), 5 (-2k), 7 (-8k)
ENGINE = r'''#!/usr/bin/env python3
import json, math, struct, sys, wave
FREQ = %r
a = sys.argv[1:]
if "plan" in a:
    print(json.dumps({"data": {"canonical": {"tracks": [{"name": "kick", "patch": "metal-kit"}, {"name": "bass", "patch": "ct-bass"},
                                                       {"name": "gl", "patch": "ct-chug-l"}, {"name": "pad", "patch": "juno"}]}}}))
    sys.exit(0)
solo = [a[i + 1] for i, x in enumerate(a) if x == "--solo"]
for t in solo:
    if t not in FREQ:
        print(json.dumps({"status": "error", "error": "no track named " + t}))
        sys.exit(2)
parts = solo or ["kick", "bass", "gl"]
n = 44100 * 2
with wave.open(a[a.index("-o") + 1], "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(44100)
    w.writeframes(b"".join(struct.pack("<h", int(8000 * sum(math.sin(2 * math.pi * FREQ[p] * i / 44100) for p in parts)))
                           for i in range(n)))
''' % (FREQ,)


# A second stand-in that keeps time: tempo 120 in 4/4, --from/--to honoured (bars, beats, seconds), a bass that changes
# band at six seconds and a level that rises, so windows differ; every sample depends only on its place in the song, as
# the engine's do, so a window render and a cut from a longer render are the same samples. It logs every render.
TIMED = r'''#!/usr/bin/env python3
import json, math, os, struct, sys, wave
a = sys.argv[1:]
META = %s
if "plan" in a:
    print(json.dumps({"data": {"canonical": dict(META, tracks=[{"name": "kick", "patch": "metal-kit"},
                                                                {"name": "bass", "patch": "ct-bass"},
                                                                {"name": "gl", "patch": "ct-chug-l"}])}}))
    sys.exit(0)
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "calls.log"), "a") as f:
    f.write(" ".join(a) + "\n")
def secs(tok):
    if tok.endswith("s"): return float(tok[:-1])
    if tok.endswith("b"): return float(tok[:-1]) * 0.5
    return (float(tok) - 1) * 4 * 0.5
sr = 48000
f0 = round(secs(a[a.index("--from") + 1]) * sr) if "--from" in a else 0
f1 = round(secs(a[a.index("--to") + 1]) * sr)
solo = [a[i + 1] for i, x in enumerate(a) if x == "--solo"] or ["kick", "bass", "gl"]
def freq(p, t):
    return {"kick": 50.0, "gl": 1500.0, "bass": 100.0 if t < 6 else 200.0}[p]
with wave.open(a[a.index("-o") + 1], "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
    w.writeframes(b"".join(struct.pack("<h", int(3000 * (1 + i / sr / 10) * sum(math.sin(2 * math.pi * freq(p, i / sr) * i / sr)
                                                                                  for p in solo))) for i in range(f0, f1)))
'''


# A third stand-in: three instruments throughout and a voice (700 Hz) that sings only from eight seconds on; tempo 120.
VOXED = r'''#!/usr/bin/env python3
import json, math, os, struct, sys, wave
a = sys.argv[1:]
if "plan" in a:
    print(json.dumps({"data": {"canonical": {"tempo": 120.0, "tracks": [{"name": "kick", "patch": "metal-kit"},
                                                                        {"name": "bass", "patch": "ct-bass"},
                                                                        {"name": "gl", "patch": "ct-chug-l"},
                                                                        {"name": "vox", "patch": "kidman"}]}}}))
    sys.exit(0)
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "calls.log"), "a") as f:
    f.write(" ".join(a) + "\n")
def secs(tok):
    if tok.endswith("s"): return float(tok[:-1])
    if tok.endswith("b"): return float(tok[:-1]) * 0.5
    return (float(tok) - 1) * 4 * 0.5
sr = 44100
f0 = round(secs(a[a.index("--from") + 1]) * sr) if "--from" in a else 0
f1 = round(secs(a[a.index("--to") + 1]) * sr)
solo = [a[i + 1] for i, x in enumerate(a) if x == "--solo"] or ["kick", "bass", "gl", "vox"]
FREQ = {"kick": 50.0, "bass": 100.0, "gl": 1500.0, "vox": 700.0}
def part(p, i):
    if p == "vox" and i < 8 * sr: return 0.0
    return math.sin(2 * math.pi * FREQ[p] * i / sr)
with wave.open(a[a.index("-o") + 1], "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
    w.writeframes(b"".join(struct.pack("<h", int(6000 * sum(part(p, i) for p in solo))) for i in range(f0, f1)))
'''


def sine(path, freq, seconds=3.0, amp=8000):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(44100)
        w.writeframes(b"".join(struct.pack("<h", int(amp * math.sin(2 * math.pi * freq * i / 44100)))
                               for i in range(int(44100 * seconds))))


@unittest.skipUnless(shutil.which("ffmpeg"), "ffmpeg")
class Stembal(unittest.TestCase):
    def setUp(self):
        self.root = tempfile.mkdtemp(prefix="stembal-test-")
        self.addCleanup(shutil.rmtree, self.root, True)
        self.old = S.ROOT
        S.ROOT = self.root
        self.addCleanup(lambda: setattr(S, "ROOT", self.old))
        for rec in ("recA", "recB"):
            for stem, f in (("drums", 50.0), ("bass", 100.0), ("guitar", 1500.0)):
                sine(os.path.join(self.root, "ref", "stems", "bs_roformer_sw", rec, stem + ".wav"), f)
        os.makedirs(os.path.join(self.root, "tools"))
        self.engine = os.path.join(self.root, "fake-chirp")
        with open(self.engine, "w") as f:
            f.write(ENGINE)
        os.chmod(self.engine, os.stat(self.engine).st_mode | stat.S_IXUSR)
        with open(os.path.join(self.root, "tools", "groove-pin"), "w") as f:
            f.write(self.engine + "\n")
        self.song = os.path.join(self.root, "song.yaml")
        open(self.song, "w").close()

    def run_tool(self, *argv):
        out = io.StringIO()
        old = sys.argv
        sys.argv = ["stembal.py", *argv]
        try:
            with contextlib.redirect_stdout(out):
                S.main()
        finally:
            sys.argv = old
        return out.getvalue()

    def row(self, text, name):
        line = next(ln for ln in text.splitlines() if ln.startswith(name))
        return [float(x) for x in line[22:].split()[:9]]

    def test_a_read_is_stamped_with_the_climbs_kept_version(self):
        root = tempfile.mkdtemp(prefix="stembal-stamp-")
        self.addCleanup(shutil.rmtree, root, True)
        with open(os.path.join(root, "climbs.json"), "w") as f:
            json.dump({"climbs": [{"id": "alb-t3", "best": {"version": "v8"}}, {"id": "alb-t1"}]}, f)
        got = S.stamp_read("alb-t3", ["41-56:riffA", "390-401"], root=root, now="2026-11-14T22:40:00Z")
        self.assertEqual(got, {"at": "2026-11-14T22:40:00Z", "version": "v8", "windows": ["41-56:riffA", "390-401"]})
        S.stamp_read("alb-t1", [], root=root, now="2026-11-14T23:00:00Z")        # a song with no kept version yet
        with open(os.path.join(root, "ref", "stembal", "reads.json")) as f:
            reads = json.load(f)
        self.assertEqual(sorted(reads), ["alb-t1", "alb-t3"])                     # the earlier stamp is kept
        self.assertIsNone(reads["alb-t1"]["version"])
        S.stamp_read("alb-t3", ["1-2"], root=root, now="2026-11-15T00:00:00Z")   # a later read replaces the song's own
        with open(os.path.join(root, "ref", "stembal", "reads.json")) as f:
            self.assertEqual(json.load(f)["alb-t3"]["windows"], ["1-2"])

    def test_a_sine_lands_in_its_band(self):
        for freq, band in ((50.0, 0), (100.0, 1), (1500.0, 5), (3000.0, 6)):
            p = os.path.join(self.root, f"s{int(freq)}.wav")
            sine(p, freq)
            v = S.bands(S.load(p))
            self.assertEqual(int(v.argmax()), band, freq)
            self.assertGreater(v[band] / v.sum(), 0.99)

    def test_the_references_whole_mix_is_the_sum_of_their_stems(self):
        text = self.run_tool("refs", "--refs", "recA,recB", "--from", "0", "--dur", "2")
        med = self.row(text, "median")
        for band in (0, 1, 5):                                   # three stems of equal level: a third each, -4.8 dB
            self.assertAlmostEqual(med[band], 10 * math.log10(1 / 3), delta=0.3)
        self.assertLess(max(med[b] for b in (2, 3, 4, 6, 7, 8)), -40)
        cache = os.listdir(os.path.join(self.root, "ref", "stembal"))
        self.assertEqual(len(cache), 1)
        shutil.rmtree(os.path.join(self.root, "ref", "stems", "bs_roformer_sw", "recB"))
        with self.assertRaises(SystemExit):                      # the record list is checked before the cache is read
            self.run_tool("refs", "--refs", "recA,recB", "--from", "0", "--dur", "2")

    def test_refs_are_named_or_listed(self):
        with self.assertRaises(SystemExit) as e:
            self.run_tool("refs")
        self.assertIn("recA, recB", str(e.exception))
        with self.assertRaises(SystemExit) as e:
            self.run_tool("refs", "--refs", "recA,nope")
        self.assertIn("no stems for nope", str(e.exception))
        text = self.run_tool("refs", "--refs", "all", "--from", "0", "--dur", "2")
        self.assertIn("recA", text)
        self.assertIn("recB", text)

    def test_groups_are_guessed_from_track_and_patch_names(self):
        self.assertEqual(S.guess_groups(self.engine, self.song, dict(os.environ)),
                         {"drums": ["kick"], "bass": ["bass"], "guitar": ["gl"]})

    def test_a_guitar_is_known_by_its_chain_and_a_track_in_no_group_is_named(self):
        """chirper-zero, 19 Nov, Still Owing: riff guitars on tracks `left` and `right`; `right` passed for a guitar by the
        letters "rig", `left` was in no group, and the read by part was of one guitar."""
        twin = {"synth": {"layers": [{"type": "pluck"}, {"type": "noise"}]},
                "fx": [{"type": "compressor"}, {"type": "amp"}, {"type": "cab"}]}
        can = {"tracks": [{"name": "left", "patch": "ct-twin fx.2.cone=81"}, {"name": "right", "patch": "ct-twin"},
                          {"name": "kick", "patch": "ct-kit"}, {"name": "rule", "patch": "piano-additive"},
                          {"name": "low", "patch": "ct-bass"}, {"name": "tally", "patch": "owing-key"}],
               "patches": {"ct-twin fx.2.cone=81": twin, "ct-twin": twin,
                           "piano-additive": {"synth": {"layers": [{"type": "additive"}]}, "fx": [{"type": "reverb"}]},
                           "owing-key": {"synth": {"layers": [{"type": "pluck"}]}, "fx": ["reverb mix=0.2"]}}}
        old = S.canonical
        S.canonical = lambda pin, song, env: can
        self.addCleanup(setattr, S, "canonical", old)
        notes = []
        self.assertEqual(S.guess_groups("pin", "song", {}, notes), {"guitar": ["left", "right"], "drums": ["kick"], "bass": ["low"]})
        self.assertIn("left counted with the guitars by the chain", notes[0])
        self.assertNotIn("right", notes[0])                                 # its name placed it (by luck, as before)
        self.assertIn("in NO group, so read only in the whole mix: rule (piano-additive), tally (owing-key)", notes[1])
        self.assertEqual(S.guess_groups("pin", "song", {}), {"guitar": ["left", "right"], "drums": ["kick"], "bass": ["low"]})
        self.assertFalse(S.strung_and_amped(None))
        self.assertFalse(S.strung_and_amped({"synth": {"layers": [{"type": "pluck"}]}}))     # a string and no amp: a harp

    def test_a_by_part_excess_in_a_band_the_part_barely_holds_is_not_the_mixes(self):
        """chirper-one, 20 Nov, So Far v21: the bass read +5.7 dB over the records' basses at 250-500 Hz and was 3% of
        the mix's band there."""
        diff = [12.5, -1.0, 0.5, 5.7, 3.9, 0.0, -2.0, 0.0, 0.0]
        share = [0.80, 0.50, 0.20, 0.03, 0.09, 0.01, 0.0, 0.0, 0.0]
        got = S.not_the_mixes(diff, share)
        self.assertEqual([(n, round(d, 1), round(sh, 2)) for n, d, sh in got], [("250-500 Hz", 5.7, 0.03), ("500 Hz-1 kHz", 3.9, 0.09)])
        self.assertEqual(S.not_the_mixes(diff, [0.5] * 9), [])                 # it holds the band: the excess may be the mix's
        self.assertEqual(S.not_the_mixes([2.9] * 9, [0.01] * 9), [])           # under 3 dB over: not called
        lines = S.share_lines("bass", diff, share)
        self.assertTrue(lines[0].startswith("share of OUR mix band     80%    50%    20%     3%     9%     1%     0%     0%     0%"))
        self.assertIn("NOT THE MIX'S: 250-500 Hz +5.7 dB over the records' bass, 3% of our mix's band, 500 Hz-1 kHz +3.9 dB", lines[1])
        self.assertIn("taking the bass out there altogether would not move the mix's band half a dB", lines[1])
        self.assertEqual(len(S.share_lines("bass", [0.0] * 9, share)), 1)
        text = self.run_tool("song", self.song, "--refs", "recA,recB", "--from", "0", "--dur", "2", "--windows", "1-4:all",
                             "--out", self.root)
        self.assertEqual(text.count("share of OUR mix band"), text.count(": ours (mean of the windows)"))
        self.assertGreaterEqual(text.count("share of OUR mix band"), 1)

    def test_a_band_held_outside_the_groups_is_named(self):
        """chirper-zero, 19 Nov, Plain Hunt v32: one bell in no group held half of the mix's 500 Hz-1 kHz."""
        mix = [0, 10, 10, 10, 10, 10, 0.001, 0, 0]
        drums, bass, guitar = [0, 4, 1, 1, 1, 0, 0, 0, 0], [0, 5, 2, 0, 0, 0, 0, 0, 0], [0, 1, 7, 6, 4, 0, 0.0001, 0, 0]
        got = S.outside(mix, [drums, bass, guitar])
        self.assertEqual([n for n, _ in got], ["-1k", "-2k"])               # 500 Hz-1 kHz half outside; 1-2 kHz all of it
        self.assertAlmostEqual(got[0][1], 0.5)
        self.assertAlmostEqual(got[1][1], 1.0)                              # ... and 2-4 kHz is too quiet to judge
        self.assertEqual(S.outside(mix, [drums, bass, guitar], least=0.25), [("-500", 0.30000000000000004), *got])
        self.assertEqual(S.outside(mix, [[0, 6, 6, 6, 6, 6, 0, 0, 0], [0, 6, 6, 6, 6, 6, 0, 0, 0]]), [])   # solos over the mix
        self.assertEqual([n for n, _ in S.outside(mix, [])], ["-120", "-250", "-500", "-1k", "-2k"])
        text = self.run_tool("song", self.song, "--refs", "recA,recB", "--from", "0", "--dur", "2", "--windows", "1-4:all",
                             "--out", self.root)
        self.assertNotIn("OUTSIDE THE GROUPS", text)                         # the stand-in's three parts ARE its mix
        text = self.run_tool("song", self.song, "--refs", "recA,recB", "--from", "0", "--dur", "2", "--windows", "1-4:all",
                             "--groups", "drums=kick", "bass=bass", "--out", self.root)
        # the guitar (1500 Hz) is in no group now
        self.assertIn("OUTSIDE THE GROUPS: 1-2 kHz 100% of the mix's own band is in NO group's tracks", text)

    def test_a_song_like_the_references_reads_level_with_them(self):
        text = self.run_tool("song", self.song, "--refs", "recA,recB", "--from", "0", "--dur", "2", "--windows", "1-4:all",
                             "--out", self.root)
        self.assertIn("groups: drums = kick; bass = bass; guitar = gl", text)
        diff = self.row(text, "OURS - REFS (mean)")
        for band in (0, 1, 5):
            self.assertAlmostEqual(diff[band], 0.0, delta=0.5)
        bass = [ln for ln in text.splitlines() if ln.startswith("bass")][0]
        v = [float(x) for x in bass[22:].split()]
        self.assertEqual(max(range(9), key=lambda i: v[i]), 1)   # the bass group's energy is in 60-120 Hz
        self.assertAlmostEqual(v[9], 10 * math.log10(1 / 3), delta=0.5)   # ... and it is a third of the mix
        self.assertEqual([f for f in os.listdir(self.root) if f.startswith("sb-")], [])   # the short renders are removed

    def test_mix_only_renders_once_a_window_and_a_heavier_bass_shows(self):
        text = self.run_tool("song", self.song, "--refs", "recA,recB", "--from", "0", "--dur", "2", "--windows", "1-4",
                             "--groups", "bass=bass", "--mix-only", "--out", self.root)
        self.assertNotIn("groups:", text)
        self.assertIn("OURS - REFS (mean)", text)
        # under the table: what the rows are read from (a double panned inside reads higher here than its power)
        lines = text.splitlines()
        at = [i for i, ln in enumerate(lines) if ln.startswith("OURS - REFS (mean)")][0]
        self.assertTrue(lines[at + 1].startswith("(every row is read from the MONO SUM"))

    def test_a_group_naming_no_track_stops_with_the_engines_words(self):
        with self.assertRaises(SystemExit) as e:
            self.run_tool("song", self.song, "--refs", "recA", "--from", "0", "--dur", "2", "--windows", "1-4",
                          "--groups", "bass=nosuch", "--out", self.root)
        self.assertIn("render failed for bass", str(e.exception))
        self.assertIn("no track named nosuch", str(e.exception))

    def test_voice_reads_every_window_against_passages_without_a_voice_and_with_one(self):
        """Two records whose fourth stem, a voice at 700 Hz, sings for twelve of their twenty-four seconds. Ours is their
        three instruments and no voice: level with their passages WITHOUT a voice, and 1.25 dB over each band of those
        WITH one (three parts against four)."""
        import numpy as np
        for rec in ("recV", "recW"):
            for stem, f, until in (("drums", 50.0, 24.0), ("bass", 100.0, 24.0), ("guitar", 1500.0, 24.0), ("vocals", 700.0, 12.0)):
                path = os.path.join(self.root, "ref", "stems", "bs_roformer_sw", rec, stem + ".wav")
                os.makedirs(os.path.dirname(path), exist_ok=True)
                t = np.arange(24 * 44100) / 44100
                with wave.open(path, "wb") as w:
                    w.setnchannels(1)
                    w.setsampwidth(2)
                    w.setframerate(44100)
                    w.writeframes((6000 * np.sin(2 * np.pi * f * t) * (t < until)).astype("<i2").tobytes())
        args = ("song", self.song, "--refs", "recV,recW", "--from", "0", "--dur", "20", "--windows", "1-4:all", "--mix-only",
                "--out", self.root)
        plain = self.run_tool(*args)
        # chirper-zero, 19 Nov: the plain table said nothing of the records' voice, and Common Time carried a false
        # hollow at 500 Hz-1 kHz for five versions. Plain now ends with the caution; the split is never made by it.
        head, caution = plain.split("(the records' median has a VOICE", 1)
        self.assertIn("read against their passages WITHOUT one", caution)
        self.assertNotIn("voice", head)                                    # no rows yet: the records' split is not on disk
        self.assertNotIn("blend", plain)
        text = self.run_tool(*args, "--voice")
        self.assertTrue(text.startswith(head))                             # the block is added under what was there
        self.assertNotIn("(the records' median has a VOICE", text)
        again = self.run_tool(*args)                                       # the split is on disk now: two rows, for nothing
        self.assertTrue(again.startswith(head))
        rows = {ln[:22].strip(): [float(x) for x in ln[22:].split("|")[0].split()] for ln in again[len(head):].splitlines()
                if ln[:22].strip() in ("no voice - all", "OURS - REFS, no voice")}
        self.assertLess(rows["no voice - all"][4], -50.0)                  # the voice's band, 500 Hz-1 kHz
        for band in (0, 1, 5):
            self.assertAlmostEqual(rows["OURS - REFS, no voice"][band], 0.0, delta=0.2)   # level with their passages without one
        self.assertIn("== each window against the records' passages WITHOUT a voice and WITH one", text)
        self.assertIn("2 and 2 records", text)
        self.assertAlmostEqual(self.row(text, "voice - all")[4], 1.76, delta=0.1)      # the voice's band, 500 Hz-1 kHz
        self.assertLess(self.row(text, "no voice - all")[4], -50.0)
        for band in (0, 1, 5):
            self.assertAlmostEqual(self.row(text, "no voice - all")[band], 0.79, delta=0.1)
            self.assertAlmostEqual(self.row(text, "all, no voice")[band], 0.0, delta=0.15)
            self.assertAlmostEqual(self.row(text, "all, voice")[band], 1.25, delta=0.15)
        refs = self.run_tool("refs", "--refs", "recV,recW", "--from", "0", "--dur", "20", "--voice")
        self.assertIn("references, their loud passages with the voice and without it", refs)
        self.assertIn("WITHOUT minus ALL", refs)

    def test_voice_tracks_blend_a_window_by_the_share_of_it_the_voice_fills(self):
        """Ours: three instruments, and a voice from eight seconds on. A window before it reads as its "no voice" row, one
        after it as its "voice" row, and one across the entry halfway between the two; the voice's tracks cost one more
        render, and nothing else in the output moves."""
        import numpy as np
        for rec in ("recV", "recW"):
            for stem, f, until in (("drums", 50.0, 24.0), ("bass", 100.0, 24.0), ("guitar", 1500.0, 24.0), ("vocals", 700.0, 12.0)):
                path = os.path.join(self.root, "ref", "stems", "bs_roformer_sw", rec, stem + ".wav")
                os.makedirs(os.path.dirname(path), exist_ok=True)
                t = np.arange(24 * 44100) / 44100
                with wave.open(path, "wb") as w:
                    w.setnchannels(1)
                    w.setsampwidth(2)
                    w.setframerate(44100)
                    w.writeframes((6000 * np.sin(2 * np.pi * f * t) * (t < until)).astype("<i2").tobytes())
        with open(self.engine, "w") as f:
            f.write(VOXED)
        log = os.path.join(self.root, "calls.log")
        args = ("song", self.song, "--refs", "recV,recW", "--from", "0", "--dur", "20", "--windows", "0s-8s:inst", "8s-16s:sung",
                "4s-12s:half", "--mix-only", "--voice", "--out", self.root)
        plain = self.run_tool(*args)
        with open(log) as f:
            self.assertEqual(len(f.read().splitlines()), 1)                # the mix, once
        os.remove(log)
        text = self.run_tool(*args, "--voice-tracks", "vox")
        with open(log) as f:
            calls = f.read().splitlines()
        self.assertEqual(len(calls), 2)                                    # ... and the voice's tracks alone, once
        self.assertTrue(any("--solo vox" in c for c in calls))
        kept = [ln for ln in text.splitlines() if "blend" not in ln]
        self.assertEqual(kept, plain.splitlines())                         # nothing else moved
        self.assertIn("inst, blend 0%", text)
        self.assertIn("sung, blend 100%", text)
        self.assertIn("half, blend 50%", text)
        for band in (0, 1, 4, 5):
            self.assertAlmostEqual(self.row(text, "inst, blend")[band], self.row(text, "inst, no voice")[band], delta=0.11)
            self.assertAlmostEqual(self.row(text, "sung, blend")[band], self.row(text, "sung, voice")[band], delta=0.11)
            self.assertAlmostEqual(self.row(text, "half, blend")[band],
                                   (self.row(text, "half, no voice")[band] + self.row(text, "half, voice")[band]) / 2, delta=0.11)
        self.assertEqual([f for f in os.listdir(self.root) if f.startswith("sb-")], [])
        self.assertNotIn("blend", self.run_tool(*[x for x in args if x != "--voice"], "--voice-tracks", "vox"))   # only with --voice

    def test_the_voices_share_of_a_window(self):
        import numpy as np
        mix = np.array([-10.0, -10.0, -10.0, -10.0])
        # the records' voices are 9 dB under their mixes: as loud counts whole, louder no more, 3 dB less half, silence nothing
        self.assertAlmostEqual(S.voice_share(mix, np.array([-19.0, -15.0, -22.0, -120.0]), 9.0), (1 + 1 + 0.501 + 0) / 4, places=3)
        self.assertAlmostEqual(S.voice_share(mix, np.array([-25.0, -25.0, -25.0, -25.0]), 9.0), 0.251, places=3)   # 6 dB less: a quarter
        self.assertEqual(S.voice_share(mix, np.array([]), 9.0), 0.0)
        self.assertEqual(len(S.frame_levels(np.ones(44100 * 9))), 2)       # whole 4 s frames only
        self.assertEqual(len(S.frame_levels(np.ones(44100))), 1)           # a window shorter than a frame is one frame

    def test_voice_needs_a_vocals_stem(self):
        with self.assertRaises(SystemExit) as e:
            self.run_tool("song", self.song, "--refs", "recA,recB", "--from", "0", "--dur", "2", "--windows", "1-4:all",
                          "--mix-only", "--voice", "--out", self.root)
        self.assertIn("no vocals stem (WAV) for recA", str(e.exception))

    def record(self, name, parts):
        """ref/NAME.wav: one second a part, each a list of (frequency, amplitude)."""
        path = os.path.join(self.root, "ref", name + ".wav")
        with wave.open(path, "wb") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(44100)
            for part in parts:
                w.writeframes(b"".join(struct.pack("<h", int(sum(a * math.sin(2 * math.pi * f * i / 44100) for f, a in part)))
                                       for i in range(44100)))

    def test_spread_is_what_a_record_moves_between_its_own_loud_passages(self):
        """Two loud seconds, the second with its 1.5 kHz part at half the amplitude, then a quiet one that does not count:
        60-120 Hz moves between -3.0 and -1.0 dB of the whole (std 1.0), 1-2 kHz between -3.0 and -7.0 (std 2.0)."""
        loud, thin, quiet = [(100, 8000), (1500, 8000)], [(100, 8000), (1500, 4000)], [(100, 80), (1500, 80)]
        for rec in ("recA", "recB"):
            self.record(rec, [loud, thin, quiet])
        text = self.run_tool("refs", "--refs", "recA,recB", "--from", "0", "--dur", "2", "--spread", "--win", "1")
        sd = self.row(text, "MEDIAN spread (std)")
        self.assertAlmostEqual(sd[1], 1.0, delta=0.1)
        self.assertAlmostEqual(sd[5], 2.0, delta=0.1)
        rng = self.row(text, "MEDIAN 10-90% range")
        self.assertAlmostEqual(rng[5], 0.8 * 4.0, delta=0.2)
        self.assertIn("recA n=2", text)                              # the quiet second is not a loud passage
        plain = self.run_tool("refs", "--refs", "recA,recB", "--from", "0", "--dur", "2")
        self.assertNotIn("spread", plain)                            # only when asked for
        self.assertTrue(text.startswith(plain))                      # ... and it only adds to the table
        song = self.run_tool("song", self.song, "--refs", "recA,recB", "--from", "0", "--dur", "2", "--windows", "1-4",
                             "--mix-only", "--spread", "--win", "1", "--out", self.root)
        self.assertAlmostEqual(self.row(song, "refs own spread (std)")[5], 2.0, delta=0.1)
        self.assertLess(song.index("OURS - REFS (mean)"), song.index("refs own spread (std)"))

    def test_spread_without_the_record_reads_the_sum_of_its_stems(self):
        text = self.run_tool("refs", "--refs", "recA,recB", "--from", "0", "--dur", "2", "--spread", "--win", "1")
        sd = self.row(text, "MEDIAN spread (std)")                   # steady sines: nothing moves
        self.assertLess(max(sd[b] for b in (0, 1, 5)), 0.05)
        with self.assertRaises(SystemExit) as e:                     # three seconds of stems hold no two 20 s windows
            self.run_tool("refs", "--refs", "recA,recB", "--from", "0", "--dur", "2", "--spread")
        self.assertIn("shorter --win", str(e.exception))

    def timed(self, meta='{"tempo": 120.0}'):
        with open(self.engine, "w") as f:
            f.write(TIMED % meta)
        log = os.path.join(self.root, "calls.log")
        if os.path.exists(log):
            os.remove(log)
        return log

    def test_one_render_a_group_gives_the_same_numbers_as_a_render_a_window(self):
        log = self.timed()
        args = ("song", self.song, "--refs", "recA,recB", "--from", "0", "--dur", "2", "--windows", "1-3:early", "5b-11b",
                "7s-10.5s:late", "--out", self.root)
        once = self.run_tool(*args)
        with open(log) as f:
            calls = f.read().splitlines()
        self.assertEqual(len(calls), 4)                                    # three groups and the mix, once each
        self.assertTrue(all("--from" not in c and "--to 10.5s" in c for c in calls))   # to the end of the last window
        os.remove(log)
        each = self.run_tool(*args, "--per-window")
        with open(log) as f:
            self.assertEqual(len(f.read().splitlines()), 12)               # as before: every window, every group
        self.assertEqual(once, each)                                       # the same text, digit for digit
        self.assertIn("== ours, late (7s-10.5s; dB re the whole mix)", once)
        early = [ln for ln in once.splitlines() if ln.startswith("bass")][0]
        late = [ln for ln in once.splitlines() if ln.startswith("bass")][2]
        self.assertNotEqual(early, late)                                   # the bass moved band: the windows are not one
        self.assertEqual([f for f in os.listdir(self.root) if f.startswith("sb-")], [])

    def test_fixed_six_eight_seconds_share_a_render(self):
        log = self.timed('{"tempo": 144, "meter": "6/8"}')
        args = ("song", self.song, "--refs", "recA", "--from", "0", "--dur", "2", "--windows",
                "3.125s-5s:late", "0s-2.5s:early", "--mix-only", "--out", self.root)
        once = self.run_tool(*args)
        with open(log) as f:
            calls = f.read().splitlines()
        self.assertEqual(len(calls), 1)
        self.assertIn("--to 5s", calls[0])
        self.assertEqual(once, self.run_tool(*args, "--per-window"))

    def test_seconds_do_not_enable_bar_math_outside_four(self):
        canon = {"tracks": [], "meter": "7/8"}
        self.assertEqual(S.window_seconds(canon, ["0s-1.25s:hit"]), [(0.0, 1.25)])
        for bad in ("1-2s", "1s-2", "1b-2s", "1s-2b", "1s-2ss", "2s-1s"):
            self.assertIsNone(S.window_seconds(canon, ["0s-1s", bad]), bad)
        for meta in ({"tempo": [{"at": 0, "bpm": 144}]}, {"songs": {"unused": {}}}):
            self.assertIsNone(S.window_seconds({**canon, **meta}, ["0s-1s"]))

    def test_a_song_the_cutter_cannot_place_is_rendered_window_by_window(self):
        for meta in ('{"tempo": [[0, 120], [8, 90]]}', '{"tempo": 120.0, "meter": "7/8"}', '{"tempo": 120.0, "songs": {"a": {}}}'):
            log = self.timed(meta)
            self.run_tool("song", self.song, "--refs", "recA", "--from", "0", "--dur", "2", "--windows", "1-3", "3-5",
                          "--mix-only", "--out", self.root)
            with open(log) as f:
                calls = f.read().splitlines()
            self.assertEqual(len(calls), 2, meta)
            self.assertTrue(all("--from" in c for c in calls), meta)

    def test_embedded_songs_only_as_sampler_layers_are_cut(self):
        layer = {"synth": {"layers": [{"type": "sampler", "song": "tape"}]}}
        canon = {"tracks": [{"name": "t", "patch": "p"}], "tempo": 120.0, "songs": {"tape": {"tempo": 60.0}},
                 "patches": {"p": layer}}
        self.assertEqual(S.window_seconds(canon, ["1-3"]), [(0.0, 4.0)])
        inline = {"tracks": [{"name": "t", "patch": layer}], "tempo": 120.0, "songs": {"tape": {}}}
        self.assertEqual(S.window_seconds(inline, ["1-3"]), [(0.0, 4.0)])
        noted = dict(canon, tracks=[{"name": "t", "notes": [{"song": "tape", "at": 0}]}])
        self.assertIsNone(S.window_seconds(noted, ["1-3"]))                          # placed as a note
        scored = dict(canon, tracks=[{"name": "t", "patch": "p", "score": "@tape c4"}])
        self.assertIsNone(S.window_seconds(scored, ["1-3"]))                         # named in a score
        unused = dict(canon, songs={"tape": {}, "other": {}})
        self.assertIsNone(S.window_seconds(unused, ["1-3"]))                         # one not referenced at all

    def test_positions_as_the_engine_reads_them(self):
        self.assertAlmostEqual(S.position("41", 126.0), 40 * 4 * 60 / 126.0)       # a bar, 1-indexed, in four
        self.assertAlmostEqual(S.position("12b", 120.0), 6.0)
        self.assertEqual(S.position("30s", 97.0), 30.0)
        self.assertEqual(S.position("1", 120.0), 0.0)
        for bad in ("0", "1:30", "riffA", "-4", "", "12bars"):
            self.assertIsNone(S.position(bad, 120.0), bad)
        self.assertEqual(S.window_seconds({"tracks": [], "tempo": 120.0}, ["1-3:a", "5b-11b"]), [(0.0, 4.0), (2.5, 5.5)])
        self.assertIsNone(S.window_seconds({"tracks": [], "tempo": 120.0}, ["3-1"]))   # backwards
        self.assertIsNone(S.window_seconds({}, ["1-3"]))                           # no plan read: do not guess
        self.assertEqual(S.window_seconds({"tracks": []}, ["1-3"]), [(0.0, 4.0)])  # the plan leaves out a tempo of 120
        self.assertIsNone(S.window_seconds({"tracks": [], "tempo": [[0, 120]]}, ["1-3"]))
        # a tempo MAP placed in beats is followed (bd-10e881): 120 for 80 beats (40 s), then 60
        gear = [{"at": 0, "bpm": 120, "meter": None, "ramp": False}, {"at": "80b", "bpm": 60, "meter": None, "ramp": False}]
        self.assertEqual(S.position("21", gear), 40.0)                             # bar 21 is beat 80
        self.assertEqual(S.position("22", gear), 44.0)                             # ... and a bar is four seconds after it
        self.assertEqual(S.position("84b", gear), 44.0)
        self.assertEqual(S.position("50s", gear), 50.0)
        self.assertEqual(S.window_seconds({"tracks": [], "tempo": gear}, ["20-22:turn", "78b-82b", "30s-50s"]),
                         [(38.0, 44.0), (39.0, 42.0), (30.0, 50.0)])
        for cannot in ([{"at": 0, "bpm": 120}, {"at": "80b", "bpm": 60, "meter": "3/4"}],       # the bars are not fours
                       [{"at": 0, "bpm": 120}, {"at": "20bars", "bpm": 60}], []):                # placed in bars; no map
            self.assertIsNone(S.window_seconds({"tracks": [], "tempo": cannot}, ["1-3"]), cannot)
            self.assertIsNone(S.position("3", cannot))
        self.assertIsNone(S.position("3", True))

    def test_a_cut_is_the_frames_a_window_render_gives(self):
        src, dst = os.path.join(self.root, "ramp.wav"), os.path.join(self.root, "cut.wav")
        with wave.open(src, "wb") as w:
            w.setnchannels(2)
            w.setsampwidth(2)
            w.setframerate(48000)
            w.writeframes(b"".join(struct.pack("<hh", i % 30000, -(i % 30000)) for i in range(48000 * 3)))
        s0, s1 = 40 * 4 * 60 / 126.0 / 100, 55 * 4 * 60 / 126.0 / 100              # 0.7619... to 1.0476... s: between frames
        S.cut(src, dst, s0, s1)
        with wave.open(dst, "rb") as w:
            self.assertEqual((w.getnchannels(), w.getsampwidth(), w.getframerate()), (2, 2, 48000))
            self.assertEqual(w.getnframes(), round(s1 * 48000) - round(s0 * 48000))
            first = struct.unpack("<hh", w.readframes(1))
        self.assertEqual(first, (round(s0 * 48000) % 30000, -(round(s0 * 48000) % 30000)))

    def test_a_hit_counts_the_same_wherever_it_falls_in_a_frame(self):
        # 20 ms bursts of 3 kHz every three frames exactly (108 bpm is 2.99): once on the frames' edges, once on their
        # middles. Read in frames that do not overlap, the first all but vanished and the second counted 2.7 times.
        import numpy as np
        n, every, length = 8192, 3 * 8192, 882
        tone = np.sin(2 * np.pi * 3000 * np.arange(length) / 44100)
        got = []
        for offset in (0, n // 2, n // 3):
            x = np.zeros(40 * every)
            for k in range(1, 39):
                x[k * every + offset - length // 2:k * every + offset - length // 2 + length] = tone
            got.append(S.bands(x)[6])
        steady = S.bands(math.sqrt(length / every) * np.sin(2 * np.pi * 3000 * np.arange(40 * every) / 44100))[6]
        for g in got:                                             # the same mean power as a steady tone of that power
            self.assertAlmostEqual(10 * math.log10(g / steady), 10 * math.log10(38 / 40), delta=0.15)
        self.assertEqual(S.bands(np.zeros(100)).tolist(), [0.0] * 9)

    def test_parts_say_whose_band_it_is(self):
        text = self.run_tool("song", self.song, "--refs", "recA,recB", "--from", "0", "--dur", "2", "--windows", "1-4:all",
                             "--mix-only", "--parts", "low=kick,bass", "gtr=gl", "--out", self.root)
        lines = text.splitlines()
        i = next(k for k, ln in enumerate(lines) if ln.startswith("== whose band is it, all (1-4)"))
        self.assertIn("dB under the mix's OWN band", lines[i])
        cells = {ln[:22].strip(): ln[22:].split() for ln in lines[i + 2:i + 7]}
        self.assertEqual(cells["low"][:2], ["0.0", "0.0"])        # the kick's and the bass's bands are theirs alone
        self.assertEqual(cells["low"][5], "-")                    # ... and they hold nothing of the guitar's
        self.assertEqual((cells["gtr"][0], cells["gtr"][5]), ("-", "0.0"))
        self.assertEqual([cells["the parts together"][b] for b in (0, 1, 5)], ["0.0", "0.0", "0.0"])
        self.assertEqual([cells["most of it is"][b] for b in (0, 1, 5)], ["low", "low", "gtr"])
        self.assertEqual([cells["its share"][b] for b in (0, 1, 5)], ["100%", "100%", "100%"])
        self.assertEqual(cells["most of it is"][8], "-")          # a band the mix has nothing in is nobody's
        self.assertNotIn("groups:", text)
        self.assertEqual([f for f in os.listdir(self.root) if f.startswith("sb-")], [])
        for bad, said in ((["--parts", "gtr"], "--parts NAME=track,track"), (["--parts", "x=nosuch"], "render failed for part-x")):
            with self.assertRaises(SystemExit) as e:
                self.run_tool("song", self.song, "--refs", "recA", "--from", "0", "--dur", "2", "--windows", "1-4", "--mix-only",
                              *bad, "--out", self.root)
            self.assertIn(said, str(e.exception))

    def test_whose_reads_each_part_under_the_mixes_own_band(self):
        import numpy as np
        mix = np.array([4.0, 2.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1e-9])
        a = np.array([2.0, 0.2, 0.5, 0.0, 0.0, 0.0, 0.0, 0.0, 1e-9])
        b = np.array([2.0, 1.8, 0.25, 1.0, 1.0, 1.0, 1.0, 1.0, 1e-12])
        rows = {ln[:22].strip(): ln[22:].split() for ln in S.whose(mix, [("kick", a), ("guitars-left", b)])}
        self.assertEqual(rows["kick"][:4], ["-3.0", "-10.0", "-3.0", "-"])
        self.assertEqual(rows["guitars-left"][:3], ["-3.0", "-0.5", "-6.0"])
        self.assertEqual(rows["the parts together"][:3], ["0.0", "0.0", "-1.2"])
        self.assertEqual(rows["most of it is"][:4], ["kick", "guitar", "kick", "guitar"])     # a tie goes to the first named
        self.assertEqual(rows["its share"][:4], ["50%", "90%", "50%", "100%"])
        self.assertEqual({r[8] for r in rows.values() if len(r) == 9 and r[0] != "<60"}, {"-"})   # 96 dB under the mix: nobody's

    def test_windows_are_required(self):
        with self.assertRaises(SystemExit) as e:
            self.run_tool("song", self.song, "--refs", "recA", "--from", "0", "--dur", "2")
        self.assertIn("--windows", str(e.exception))


if __name__ == "__main__":
    unittest.main()
