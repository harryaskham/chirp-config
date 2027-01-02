#!/usr/bin/env python3
"""listen.py: share hashes, byte ranges, the notes event log, snapshot reuse (an unchanged song file is linked, not
re-rendered) and the server's API (notes, ranged media, the chirp web redirect).

  python3 tools/tests/test_listen.py      (from ~/.config/chirp; a few seconds, renders nothing real)
"""
import json
import os
import re
import shutil
import struct
import subprocess
import sys
import tempfile
import time
import threading
import unittest
import urllib.request
import wave

TOOLS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, TOOLS)
import listen as L  # noqa: E402


def fake_render(pin, song, out):
    with wave.open(out, "w") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(48000)
        w.writeframes(struct.pack("<hh", 0, 0) * 4800)            # 0.1 s of silence
    fake_render.calls += 1


fake_render.calls = 0


class Pure(unittest.TestCase):
    def test_share_hash_roundtrip(self):
        text = json.dumps({"tempo": 100, "tracks": [{"name": "v", "patch": "voice-hook"}]})
        h = L.share_hash(text)
        self.assertTrue(h.startswith("#s=") and "=" not in h[3:] and "+" not in h and "/" not in h)
        self.assertEqual(L.from_hash(h), text)

    def test_byte_range(self):
        self.assertEqual(L.byte_range("bytes=0-99", 1000), (0, 99))
        self.assertEqual(L.byte_range("bytes=900-", 1000), (900, 999))
        self.assertEqual(L.byte_range("bytes=-100", 1000), (900, 999))
        self.assertEqual(L.byte_range("bytes=0-5000", 1000), (0, 999))
        self.assertIsNone(L.byte_range(None, 1000))
        self.assertIsNone(L.byte_range("bytes=2000-", 1000))

    def test_notes_event_log(self):
        ev = [{"op": "add", "id": "a", "at": "1", "n": 8, "t": 3.0, "text": "last chord!"},
              {"op": "add", "id": "b", "at": "2", "n": 1, "t": 9.0, "text": "too dense"},
              {"op": "reply", "id": "a", "at": "3", "by": "chirper-three", "text": "now D", "done": True},
              {"op": "delete", "id": "b", "at": "4"}, {"op": "reply", "id": "zz", "text": "orphan"}]
        ns = L.reduce_notes(ev)
        self.assertEqual([n["id"] for n in ns], ["a"])
        self.assertTrue(ns[0]["done"])
        self.assertEqual(ns[0]["replies"][0]["by"], "chirper-three")


class Questions(unittest.TestCase):
    ASK = {"op": "ask", "id": "q1", "at": "2026-11-14T09:00:00Z", "by": "chirper-zero", "n": 2, "track_title": "Odd Sympathy",
           "version": "v5", "key": "words", "title": "Can you make out the words?", "choices": ["Yes", "Some", "No"], "media": []}

    def test_the_event_log_folds_into_questions(self):
        ev = [self.ASK,
              {"op": "answer", "id": "q1", "at": "2026-11-14T10:00:00Z", "by": "Harry", "choice": "Some", "text": ""},
              {"op": "answer", "id": "q1", "at": "2026-11-14T10:01:00Z", "by": "alex", "choice": "", "text": "only the first line"},
              {"op": "answer", "id": "q1", "at": "2026-11-14T10:02:00Z", "by": "harry", "choice": "No", "text": "the band covers them"},
              {"op": "answer", "id": "nope", "at": "2026-11-14T10:03:00Z", "by": "harry", "choice": "Yes"},
              {"op": "told", "at": "2026-11-14T10:04:00Z", "answers": [["q1", "alex", "2026-11-14T10:01:00Z"],
                                                                         ["q1", "harry", "2026-11-14T10:00:00Z"]]}]
        (q,) = L.reduce_questions(ev)
        self.assertEqual(sorted(q["answers"]), ["alex", "harry"])                     # each person's latest, whatever the case
        self.assertEqual((q["answers"]["harry"]["choice"], q["answers"]["harry"]["text"]), ("No", "the band covers them"))
        self.assertTrue(q["answers"]["alex"]["told"])
        self.assertFalse(q["answers"]["harry"]["told"])                               # he changed it after that one was sent
        self.assertEqual([(x["id"], a["by"]) for x, a in L.untold([q])], [("q1", "harry")])
        self.assertIsNone(q["retired"])

    def test_what_was_built_on_an_answer_is_said_beside_it(self):
        """chirper-zero, 19 Nov: Harry said "I can't hear the bow", the next version gave it one, and the page could not
        say so. `built` is an event on the question: it changes no answer and retires nothing."""
        ans = {"op": "answer", "id": "q1", "at": "2026-11-14T10:00:00Z", "by": "harry", "choice": "No", "text": "the band covers them"}
        ev = [self.ASK, ans,
              {"op": "built", "id": "q1", "at": "2026-11-14T11:00:00Z", "by": "chirper-two", "version": "v6",
               "text": "the band ducks under them, 1:10"},
              {"op": "built", "id": "nope", "at": "2026-11-14T11:01:00Z", "by": "chirper-two", "version": "v6", "text": "lost"}]
        (q,) = L.reduce_questions(ev)
        self.assertEqual(q["built"], [{"by": "chirper-two", "at": "2026-11-14T11:00:00Z", "version": "v6",
                                       "text": "the band ducks under them, 1:10"}])
        self.assertEqual(q["answers"]["harry"]["choice"], "No")
        self.assertIsNone(q["retired"])
        self.assertNotIn("built", L.reduce_questions([self.ASK, ans])[0])              # nothing built: the key is not there

    def test_built_finds_the_card_by_its_key_and_wants_an_answer(self):
        d = tempfile.mkdtemp(prefix="listen-built-")
        self.addCleanup(shutil.rmtree, d, True)
        old = L.album_dir
        L.album_dir = lambda album: os.path.join(d, album)
        self.addCleanup(setattr, L, "album_dir", old)
        L.question_event("alb", self.ASK)
        with self.assertRaises(ValueError) as e:
            L.built("alb", "words", "done", version="v6", by="chirper-two")
        self.assertIn("no question 'words'", str(e.exception))                         # a key finds only an ANSWERED card
        with self.assertRaises(ValueError) as e:
            L.built("alb", "q1", "done", version="v6", by="chirper-two")
        self.assertIn("no answer yet", str(e.exception))
        L.question_event("alb", {"op": "answer", "id": "q1", "at": "2026-11-14T10:00:00Z", "by": "harry", "choice": "No"})
        # the card is asked again on its key (q1 is retired by it) and that one is not answered: the key still finds q1
        L.question_event("alb", {**self.ASK, "id": "q2", "at": "2026-11-14T10:30:00Z", "version": "v6"})
        with self.assertRaises(ValueError):
            L.built("alb", "words", "  ", version="v6", by="chirper-two")
        self.assertEqual(L.built("alb", "words", "the band ducks under them", version="v6", by="chirper-two")["id"], "q1")
        got = {q["id"]: q for q in L.questions("alb")}
        self.assertEqual([(b["by"], b["version"], b["text"]) for b in got["q1"]["built"]],
                         [("chirper-two", "v6", "the band ducks under them")])
        self.assertNotIn("built", got["q2"])

    def test_a_new_version_of_the_same_passage_replaces_the_question(self):
        newer = {**self.ASK, "id": "q2", "at": "2026-11-14T11:00:00Z", "version": "v7"}
        other = {**self.ASK, "id": "q3", "at": "2026-11-14T11:30:00Z", "key": "", "title": "Another"}
        qs = L.reduce_questions([self.ASK, newer, other, {"op": "retire", "id": "q3", "at": "2026-11-14T12:00:00Z", "reason": "moot"}])
        self.assertEqual([(q["id"], (q["retired"] or {}).get("reason")) for q in qs],
                         [("q1", "replaced by q2"), ("q2", None), ("q3", "moot")])

    def test_the_digest_carries_every_answer_verbatim(self):
        q = L.reduce_questions([self.ASK, {"op": "answer", "id": "q1", "at": "2026-11-14T10:00:00Z", "by": "harry", "choice": "Some",
                                           "text": "first line yes; \"between us moves\" is lost"}])[0]
        text = L.digest_text("chirpers10", L.untold([q]), public="http://x/")
        self.assertIn("HARRY ANSWERED 1 QUESTION on the review page (chirpers10)", text)
        self.assertIn("1. [Odd Sympathy v5] Can you make out the words?   (asked by chirper-zero, id q1)", text)
        self.assertIn("   harry chose: Some", text)
        self.assertIn('   harry wrote: first line yes; "between us moves" is lost', text)
        self.assertIn("http://x/#a=chirpers10&v=questions", text)

    def test_a_question_that_names_its_parts_says_where_else_they_play(self):
        # tempo 120: a bar is two seconds. The ride bell plays bars 1-4 and 26-28; the question is about 0:50 (bar 26)
        canon = {"tempo": 120, "tracks": [
            {"name": "ride", "notes": [{"at": float(b), "len": 0.5, "pitch": "rb"}
                                       for b in list(range(0, 16, 2)) + list(range(100, 112, 2))]
             + [{"at": float(b), "len": 0.5, "pitch": "rd"} for b in range(40, 80)]},
            {"name": "hat", "notes": [{"at": float(b), "len": 0.5, "pitch": "h"} for b in range(100, 108)]}]}
        q = {**self.ASK, "track": "chirpers10-t2", "t": 50.0, "parts": ["ride:rb", "hat", "gone"]}
        got = L.parts_play(q, canon)
        self.assertEqual(got, {"ride:rb": [(1, 4, False), (26, 28, True)], "hat": [(26, 27, True)], "gone": None})
        line = L.parts_line(q, play=lambda q: got)
        self.assertEqual(line, "WHERE ITS PARTS PLAY NOW (ride:rb: bars 1-4, 26-28*; hat: bars 26-27*; gone: not in the song now; "
                               "* = where this question is). An answer about one place may be an answer about the device.")
        self.assertEqual(L.parts_play({**self.ASK, "track": "chirpers10-t2"}), {})          # it names none: nothing is planned
        # a tempo MAP (bd-10e881): 120 for 80 beats (40 s), then 60. A question at 0:45 covers 0:45-0:57: beats 90-114 at
        # one tempo (bar 26 is in it), beats 85-97 on the map (it is not); 1:02 on the map is beat 102
        mapped = dict(canon, tempo=[{"at": 0, "bpm": 120}, {"at": "80b", "bpm": 60}])
        self.assertEqual(L.parts_play({**q, "t": 45.0}, canon)["hat"], [(26, 27, True)])
        self.assertEqual(L.parts_play({**q, "t": 45.0}, mapped),
                         {"ride:rb": [(1, 4, False), (26, 28, False)], "hat": [(26, 27, False)], "gone": None})
        self.assertEqual(L.parts_play({**q, "t": 62.0}, mapped)["hat"], [(26, 27, True)])
        self.assertIsNone(L.parts_line({**self.ASK, "track": "chirpers10-t2"}))

        self.assertIn("No need to ask again", L.parts_hint(line))                            # a part not in songs/ yet
        self.assertIsNone(L.parts_hint("WHERE ITS PARTS PLAY NOW (hat: bars 26-27*)."))
        self.assertIsNone(L.parts_hint(None))

        def broken(q):
            raise OSError("no pin")
        self.assertIsNone(L.parts_line(q, play=broken))                                     # the answer still goes
        qa = L.reduce_questions([{**q, "op": "ask"}, {"op": "answer", "id": "q1", "at": "2026-11-14T10:00:00Z", "by": "harry",
                                                     "choice": "Sounds like a click track"}])
        text = L.digest_text("chirpers10", L.untold(qa), public="http://x/", also=lambda q: L.parts_line(q, play=lambda q: got))
        lines = text.splitlines()
        i = lines.index("   harry chose: Sounds like a click track")
        self.assertTrue(lines[i + 1].startswith("   WHERE ITS PARTS PLAY NOW (ride:rb: bars 1-4, 26-28*; hat"))
        self.assertNotIn("WHERE ITS PARTS", L.digest_text("chirpers10", L.untold(qa), public="http://x/"))   # as before without it

    def test_where_a_file_of_takes_is_cut(self):
        # two takes of 18.9 s with 0.8 s between; a breath inside the first take is not the boundary
        self.assertEqual(L.split_points([(7.0, 7.4), (18.9, 19.7)], 38.6, 2), [(0.0, 18.9), (19.7, 38.6)])
        self.assertEqual(L.split_points([(6.5, 7.2), (13.7, 14.4)], 20.9, 3), [(0.0, 6.5), (7.2, 13.7), (14.4, 20.9)])
        # the silence a file closes (or opens) with is no take's: "record, then ours" with 0.7 s after each
        self.assertEqual(L.split_points([(6.5, 7.2), (13.7, 14.4)], 14.4, 2), [(0.0, 6.5), (7.2, 13.7)])
        self.assertEqual(L.split_points([(0.0, 1.0), (9.0, 9.8), (17.8, 18.6)], 18.6, 2), [(1.0, 9.0), (9.8, 17.8)])
        self.assertIsNone(L.split_points([(3.0, 4.4), (7.6, 8.6), (30.0, 31.0)], 49.7, 2))    # nothing near the middle
        self.assertIsNone(L.split_points([], 30.0, 2))
        made = []

        def run(cmd, check):
            made.append((cmd[cmd.index("-ss") + 1], cmd[cmd.index("-t") + 1], cmd[-1]))
        lens = L.cut_parts("ab.mp3", ["a.mp3", "b.mp3"], probe=lambda p: (38.6, [(18.9, 19.7)]), run=run)
        self.assertEqual(lens, [18.9, 18.9])
        self.assertEqual(made, [("0.000", "18.900", "a.mp3"), ("19.700", "18.900", "b.mp3")])
        self.assertIsNone(L.cut_parts("x.mp3", ["a.mp3", "b.mp3"], probe=lambda p: (30.0, []), run=run))

    def test_ask_keeps_its_own_copies_of_the_clips(self):
        d = tempfile.mkdtemp()
        old, L.DATA = L.DATA, d
        self.addCleanup(setattr, L, "DATA", old)
        clip = os.path.join(d, "voice alone.mp3")
        with open(clip, "wb") as f:
            f.write(b"ID3clip")

        def cut(path, outs):
            for o in outs:
                with open(o, "wb") as f:
                    f.write(b"part")
            return [18.9, 18.95]
        q = L.ask("chirpers9", 2, " Does it lift? ", "the key change", "v4", "lift", [("v3 | v4", clip)], [("the voice alone", clip)],
                  ["Yes", "", "No"], 61.24, by="chirper-zero", cut=cut)
        self.assertEqual((q["title"], q["n"], q["track"], q["choices"], q["t"], q["by"]),
                         ("Does it lift?", 2, "chirpers9-t2", ["Yes", "No"], 61.2, "chirper-zero"))
        self.assertTrue(q["track_title"])
        pair, single = q["media"]
        self.assertEqual((pair["sync"], [i["label"] for i in pair["items"]], [i["secs"] for i in pair["items"]]),
                         (True, ["v3", "v4"], [18.9, 18.95]))
        self.assertEqual((single["sync"], single["items"][0]["label"]), (False, "the voice alone"))
        for g in q["media"]:
            for it in g["items"]:
                self.assertRegex(it["src"], r"^q[0-9a-f]{7}-\w+\.mp3$")
                self.assertTrue(os.path.exists(os.path.join(d, "chirpers9", "questions", it["src"])))
        self.assertEqual([x["id"] for x in L.questions("chirpers9")], [q["id"]])
        uneven = L.ask("chirpers9", 0, "And the album?", abs_=[("a|b", clip)], cut=lambda p, o: [10.0, 14.0], by="chirp-eco")
        self.assertEqual((uneven["n"], uneven["track"], uneven["media"][0]["sync"]), (0, None, False))
        for kw, said in (({"title": " "}, "needs a title"), ({"n": 99}, "has no track 99"),
                         ({"clips": [("x", "/nonexistent.mp3")]}, "no clip"), ({"abs_": [("only one", clip)]}, "--ab wants"),
                         ({"abs_": [("a|b", clip)], "cut": lambda p, o: None}, "no silence where 2 takes")):
            with self.assertRaises(ValueError) as e:
                L.ask(**{"album": "chirpers9", "n": 1, "title": "t", **kw})
            self.assertIn(said, str(e.exception))

    def test_answers_go_out_once_as_one_message_each(self):
        d = tempfile.mkdtemp()
        old, L.DATA = L.DATA, d
        self.addCleanup(setattr, L, "DATA", old)
        a = L.ask("chirpers9", 1, "First?", by="chirper-zero", choices=["Yes", "No"])
        b = L.ask("chirpers9", 2, "Second?", by="chirper-zero")
        c = L.ask("chirpers9", 3, "Third?", by="chirp-eco")
        for q, choice, text in ((a, "Yes", ""), (b, "", "a hole"), (c, "", "fine")):
            L.question_event("chirpers9", {"op": "answer", "id": q["id"], "at": L.now_iso(), "by": "harry", "choice": choice,
                                           "text": text})
        sent = []

        def send(target, body):
            sent.append((target, body))
            return target != "broken", "ok"
        self.assertEqual(L.send_digest("chirpers9", send), 3)
        zero, eco = L.AGENTS["chirper-zero"], L.AGENTS["chirp-eco"]
        self.assertEqual([t for t, _ in sent], [zero, eco])                           # one each; eco's own question rides in its copy
        self.assertIn("ANSWERED 2 QUESTIONS", sent[0][1])
        self.assertIn("harry wrote: a hole", sent[0][1])
        self.assertNotIn("Third?", sent[0][1])
        self.assertIn("ANSWERED 3 QUESTIONS", sent[1][1])
        self.assertEqual(L.send_digest("chirpers9", send), 0)                         # nothing is sent twice
        self.assertEqual(len(sent), 2)
        L.question_event("chirpers9", {"op": "answer", "id": a["id"], "at": "2026-11-14T23:59:59Z", "by": "harry", "choice": "No",
                                       "text": ""})
        with open(os.path.join(d, "agents.json"), "w") as f:
            json.dump({"chirper-zero": "broken"}, f)
        self.assertEqual(L.send_digest("chirpers9", send), 0)                         # the asker's message failed: it stays owed
        self.assertEqual([(q["id"], x["choice"]) for q, x in L.untold(L.questions("chirpers9"))], [(a["id"], "No")])


class Moved(unittest.TestCase):
    """Has the passage a question is about moved since its clips were cut?"""

    def setUp(self):
        self.d = tempfile.mkdtemp()
        old, L.DATA = L.DATA, self.d
        self.addCleanup(setattr, L, "DATA", old)
        self.addCleanup(shutil.rmtree, self.d, True)

    def snap(self, sid, tracks):
        d = os.path.join(self.d, "chirpers9", "snapshots", sid)
        os.makedirs(d)
        with open(os.path.join(d, "snapshot.json"), "w") as f:
            json.dump({"id": sid, "tracks": [{"n": n, "version": v, "sha": sha} for n, v, sha in tracks]}, f)
        for n, _, _ in tracks:
            open(os.path.join(d, f"t{n:02d}.mp3"), "wb").close()

    def test_the_measure(self):
        try:
            import numpy as np
        except ImportError:
            self.skipTest("numpy")
        sr = 22050
        t = np.arange(8 * sr) / sr
        hits = (np.sin(2 * np.pi * 2 * t) > 0.95) * np.sin(2 * np.pi * 3000 * t)             # a tick twice a second
        a = 0.3 * np.sin(2 * np.pi * 110 * t) + 0.1 * np.sin(2 * np.pi * 900 * t) + 0.2 * hits
        self.assertEqual(L.envelope_diff(a, a), 0.0)
        self.assertEqual(L.envelope_diff(a, 0.5 * a), 0.0)                                   # the same audio, turned down
        trim = 0.3 * np.sin(2 * np.pi * 110 * t) + 0.1 * np.sin(2 * np.pi * 900 * t) + 0.2 * 10 ** (-1.25 / 20) * hits
        little = L.envelope_diff(a, trim)                                                    # the tick 1.25 dB down: a mix move
        self.assertTrue(L.MOVED_LITTLE <= little < L.MOVED, little)
        other = 0.3 * np.sin(2 * np.pi * 110 * t) + 0.1 * np.sin(2 * np.pi * 2500 * t)        # a part swapped, the tick gone
        self.assertGreaterEqual(L.envelope_diff(a, other), L.MOVED)
        self.assertIsNone(L.envelope_diff(a[:100], a[:100]))                                 # too short to say
        self.assertIsNone(L.envelope_diff(a, np.zeros(len(a))))

    def test_only_what_is_due_is_measured_and_the_page_gets_it(self):
        q1 = L.ask("chirpers9", 1, "The break?", version="v3", at=30.0, by="chirper-zero")
        q2 = L.ask("chirpers9", 2, "The words?", version="v5", at=10.0, by="chirper-zero")
        q3 = L.ask("chirpers9", 2, "No place in the song", version="v5", by="chirper-zero")
        q4 = L.ask("chirpers9", 3, "A version never cut", version="v9", at=5.0, by="chirper-zero")
        gone = L.ask("chirpers9", 1, "Retired", version="v3", at=30.0, by="chirper-zero")
        L.question_event("chirpers9", {"op": "retire", "id": gone["id"], "at": L.now_iso(), "reason": "moot"})
        self.snap("s1", [(1, "v3", "aaa"), (2, "v5", "bbb"), (3, "v1", "ccc")])
        self.snap("s2", [(1, "v4", "ddd"), (2, "v5", "bbb"), (3, "v2", "eee")])
        calls = []

        def decode(path, t, dur):
            calls.append((os.path.relpath(path, self.d), t, dur))
            return [0.0]
        old = L.envelope_diff
        L.envelope_diff = lambda a, b: 0.8
        self.addCleanup(setattr, L, "envelope_diff", old)
        self.assertEqual(L.refresh_moved("chirpers9", decode=decode), 2)
        self.assertEqual(calls, [("chirpers9/snapshots/s1/t01.mp3", 30.0, 12.0), ("chirpers9/snapshots/s2/t01.mp3", 30.0, 12.0)])
        self.assertEqual(L.read_moved("chirpers9"), {f"{q1['id']}|aaa|ddd": 0.8, f"{q2['id']}|bbb|bbb": 0.0})   # same text: no decode
        self.assertEqual(L.refresh_moved("chirpers9", decode=decode), 0)                     # nothing is due
        self.snap("s3", [(1, "v4", "ddd"), (2, "v6", "fff"), (3, "v2", "eee")])
        self.assertEqual(L.refresh_moved("chirpers9", decode=decode), 1)                     # only track 2 moved: only its
        self.assertEqual(calls[2:], [("chirpers9/snapshots/s1/t02.mp3", 10.0, 12.0),         # question is measured again
                                     ("chirpers9/snapshots/s3/t02.mp3", 10.0, 12.0)])
        got = {q["id"]: q for q in L.with_now(L.questions("chirpers9"), {1: "v4", 2: "v6", 3: "v2"}, L.snapshots("chirpers9"),
                                              L.read_moved("chirpers9"))}
        self.assertEqual([(got[q["id"]]["now"], got[q["id"]]["behind"], got[q["id"]]["moved"]) for q in (q1, q2, q3, q4)],
                         [("v4", 1, 0.8), ("v6", 1, 0.8), ("v6", 1, None), ("v2", 0, None)])
        self.assertEqual(sorted(L.read_moved("chirpers9")), sorted([f"{q1['id']}|aaa|ddd", f"{q2['id']}|bbb|fff"]))   # old keys go

    def test_the_window_is_the_first_cut_clips_length(self):
        self.assertEqual(L.passage_window({"t": 53, "media": []}), (53.0, 12.0))
        self.assertEqual(L.passage_window({"t": 5, "media": [{"items": [{"label": "A", "secs": 17.5}, {"label": "B", "secs": 17.5}]}]}),
                         (5.0, 17.5))
        self.assertEqual(L.passage_window({"t": 5, "media": [{"items": [{"secs": 2.0}]}]})[1], 6.0)
        self.assertEqual(L.passage_window({"t": 5, "media": [{"items": [{"secs": 80}]}]})[1], 30.0)
        self.assertIsNone(L.moved_key({"id": "q", "n": 1, "version": "v3", "t": None}, []))

    def test_a_label_that_ran_ahead_of_the_song_is_not_the_versions_snapshot(self):
        """chirper-alpha, 18 Nov: Plain Hunt's first snapshot labelled v22 still held v21's text and audio."""
        def snap(sid, version, sha):
            return {"id": sid, "tracks": [{"n": 3, "version": version, "sha": sha}, {"n": 4, "version": "v1", "sha": "zzz"}]}
        q = {"id": "q", "n": 3, "version": "v22", "t": 136}
        snaps = [snap("0943", "v21", "old"), snap("1428", "v22", "old"), snap("1432", "v22", "new"), snap("1811", "v25", "now")]
        self.assertEqual(L.moved_key(q, snaps), ("q|new|now", "1432", "1811", False))        # not 1428, which is v21
        self.assertEqual(L.moved_key(q, snaps[:3]), ("q|new|new", "1432", "1432", True))
        self.assertEqual(L.moved_key(q, snaps[:2]), ("q|old|old", "1428", "1428", True))     # only the early one yet
        same = [snap("0943", "v21", "old"), snap("1428", "v22", "old"), snap("1811", "v23", "now")]
        self.assertEqual(L.moved_key(q, same), ("q|old|now", "1428", "1811", False))         # a version that changed no text
        first = [snap("1432", "v22", "new"), snap("1500", "v22", "wip"), snap("1811", "v25", "now")]
        self.assertEqual(L.moved_key(q, first), ("q|new|now", "1432", "1811", False))        # no snapshot before: the first
        later = [snap("0943", "v21", "old"), snap("1432", "v22", "new"), snap("1500", "v22", "wip"), snap("1811", "v25", "now")]
        self.assertEqual(L.moved_key(q, later)[1], "1432")                                   # the first that differs


class Focus(unittest.TestCase):
    """The few seconds of an A/B a card plays first (Harry, 15 Nov: "shorter more focused examples")."""

    def setUp(self):
        self.d = tempfile.mkdtemp()
        old, L.DATA = L.DATA, self.d
        self.addCleanup(setattr, L, "DATA", old)
        self.addCleanup(shutil.rmtree, self.d, True)

    def takes(self, seconds=16.0):
        try:
            import numpy as np
        except ImportError:
            self.skipTest("numpy")
        sr = 22050
        t = np.arange(int(seconds * sr)) / sr
        rng = np.random.default_rng(7)
        hit = np.exp(-((t * 2) % 1.0) * 14) * rng.standard_normal(len(t)) * 0.4          # a drum twice a second
        return np, sr, t, hit + 0.1 * np.sin(2 * np.pi * 110 * t)

    def test_it_opens_before_the_takes_part_and_closes_after(self):
        np, sr, t, a = self.takes()
        b = a + ((t >= 9.0) & (t < 11.0)) * 0.5 * np.sin(2 * np.pi * 1500 * t)           # two seconds of something new
        start, end = L.focus_window([a, b], sr)
        self.assertTrue(6.9 <= start <= 7.7, start)                                    # a second and a half of lead-in
        self.assertTrue(11.7 <= end <= 12.3, end)                                      # and a second past the change
        self.assertEqual(L.focus_window([b, a], sr), (start, end))                     # whichever take is first
        # a change that runs on: the longest stretch a card plays, from just before it
        c = a + (t >= 4.0) * 0.5 * np.sin(2 * np.pi * 1500 * t)
        start, end = L.focus_window([a, c], sr)
        self.assertTrue(1.9 <= start <= 2.7 and abs(end - start - L.FOCUS_S) < 0.05, (start, end))
        # takes that differ from their first second open at the top; near the end, the window takes the end in
        self.assertEqual(L.focus_window([a, a + 0.5 * np.sin(2 * np.pi * 1500 * t)], sr), (0.0, L.FOCUS_S))
        late = a + (t >= 13.5) * 0.5 * np.sin(2 * np.pi * 1500 * t)
        self.assertEqual(L.focus_window([a, late], sr)[1], 16.0)

    def test_short_or_identical_takes_play_whole(self):
        np, sr, t, a = self.takes(9.0)
        self.assertIsNone(L.focus_window([a, a + 0.5 * np.sin(2 * np.pi * 1500 * t)], sr))   # 9 s: short enough already
        np, sr, t, a = self.takes()
        self.assertIsNone(L.focus_window([a, a.copy()], sr))                           # nothing to tell apart
        self.assertIsNone(L.focus_window([a], sr))
        self.assertIsNone(L.focus_window([], sr))

    def test_the_file_the_api_and_the_askers_own(self):
        qs = [{"op": "ask", "id": "q1", "at": "2026-11-15T01:00:00Z", "by": "chirper-zero", "n": 3, "title": "A or B?", "key": "",
               "media": [{"sync": True, "items": [{"label": "v8", "src": "q1-0a.mp3", "secs": 16.0},
                                                  {"label": "v9", "src": "q1-0b.mp3", "secs": 16.0}]},
                         {"sync": False, "items": [{"label": "the kit alone", "src": "q1-c0.mp3"}]},
                         {"sync": True, "items": [{"label": "x", "src": "q1-2a.mp3", "secs": 9.0},
                                                  {"label": "y", "src": "q1-2b.mp3", "secs": 9.0}]}]},
              {"op": "ask", "id": "q2", "at": "2026-11-15T01:10:00Z", "by": "chirper-zero", "n": 3, "title": "Mine?", "key": "",
               "focus": [4.0, 11.0], "media": [{"sync": True, "items": [{"label": "a", "src": "q2-0a.mp3", "secs": 20.0},
                                                                         {"label": "b", "src": "q2-0b.mp3", "secs": 20.0}]}]}]
        for q in qs:
            L.question_event("chirpers9", q)
        d = os.path.join(self.d, "chirpers9", "questions")
        os.makedirs(d, exist_ok=True)
        for name in ("q1-0a", "q1-0b", "q1-2a", "q1-2b", "q2-0a", "q2-0b"):
            open(os.path.join(d, name + ".mp3"), "wb").close()
        np, sr, t, a = self.takes()
        b = a + ((t >= 9.0) & (t < 11.0)) * 0.5 * np.sin(2 * np.pi * 1500 * t)
        calls = []

        def decode(path):
            calls.append(os.path.basename(path))
            short = "-2" in path
            x = b if path.endswith("b.mp3") else a
            return x[:9 * sr] if short else x
        self.assertEqual(L.refresh_focus("chirpers9", decode=decode), 3)               # three groups of takes side by side
        got = L.read_focus("chirpers9")
        self.assertEqual(sorted(got), ["q1|0", "q1|2", "q2|0"])
        self.assertTrue(6.9 <= got["q1|0"][0] <= 7.7 and got["q1|2"] is None)
        self.assertEqual(L.refresh_focus("chirpers9", decode=decode), 0)               # measured once
        self.assertEqual(len(calls), 6)
        out = {q["id"]: q for q in L.with_focus(L.questions("chirpers9"), got)}
        self.assertEqual(out["q1"]["media"][0]["focus"], got["q1|0"])
        self.assertNotIn("focus", out["q1"]["media"][1])                               # a lone clip has none
        self.assertNotIn("focus", out["q1"]["media"][2])                               # short takes play whole
        self.assertEqual(out["q2"]["media"][0]["focus"], [4.0, 11.0])                  # the asker's own before the measured
        self.assertNotIn("focus", L.questions("chirpers9")[0]["media"][0])             # the log itself is untouched
        notes = L.card_notes(out["q1"])
        self.assertTrue(notes[0].startswith("the takes (16 s) open on ") and "where they differ" in notes[0])
        self.assertEqual(notes[1], "the takes (9 s) play whole")
        self.assertEqual(L.card_notes(out["q2"]), ["the takes (20 s) open on 4 to 11 s (yours)"])
        long = L.card_notes({"title": "x" * 150, "media": []})
        self.assertTrue(long[0].startswith("the title is 150 characters."))
        with self.assertRaises(ValueError):
            L.ask("chirpers9", 0, "Backwards?", focus=(9, 4))


class Links(unittest.TestCase):
    """compose/ALBUM/links.json: a composer's own pages, in the page's bar."""

    def setUp(self):
        self.d = tempfile.mkdtemp()
        old, L.ROOT = L.ROOT, self.d
        self.addCleanup(setattr, L, "ROOT", old)
        self.addCleanup(shutil.rmtree, self.d, True)
        os.makedirs(os.path.join(self.d, "compose", "chirpers10"))

    def write(self, text):
        with open(os.path.join(self.d, "compose", "chirpers10", "links.json"), "w") as f:
            f.write(text)

    def test_only_titled_http_links_are_passed_on(self):
        self.assertEqual(L.album_links("chirpers10"), [])                              # no file
        self.write(json.dumps([{"title": "While you were away", "url": "http://pocket4:8790/clips/night.html", "by": "chirper-zero"},
                               {"title": "script", "url": "javascript:alert(1)"}, {"title": "", "url": "http://x/y"},
                               {"title": "x" * 61, "url": "http://x/y"}, {"url": "http://x/y"}, "http://x/y",
                               {"title": "quoted", "url": "http://x/y\" onmouseover=\"z"},
                               {"title": " Listening order ", "url": "https://example.org/a?b=1&c=2"}]))
        self.assertEqual(L.album_links("chirpers10"),
                         [{"title": "While you were away", "url": "http://pocket4:8790/clips/night.html", "by": "chirper-zero"},
                          {"title": "Listening order", "url": "https://example.org/a?b=1&c=2", "by": ""}])
        self.write("{not json")
        self.assertEqual(L.album_links("chirpers10"), [])
        self.write(json.dumps({"title": "one", "url": "http://x/y"}))                  # not a list
        self.assertEqual(L.album_links("chirpers10"), [])
        self.write(json.dumps([{"title": f"t{i}", "url": "http://x/y"} for i in range(9)]))
        self.assertEqual(len(L.album_links("chirpers10")), 6)                          # the bar has room for six

    def test_the_page_puts_them_after_its_views(self):
        with open(os.path.join(TOOLS, "listen.html")) as f:
            page = f.read()
        self.assertIn("(D.links||[]).map(l=>`<a class=lk href=\"${esc(l.url)}\" target=_blank rel=noopener", page)
        self.assertIn(".tabs a.lk{", page)


class Page(unittest.TestCase):
    """Run the page's own helpers in node when available."""

    def run_js(self, expr, start='const qSents=', end='let qf='):
        node = shutil.which("node")
        if not node:
            self.skipTest("node")
        with open(os.path.join(TOOLS, "listen.html")) as f:
            m = re.search(r"\n(" + re.escape(start) + r".*?)\n" + re.escape(end), f.read(), re.S)
        self.assertIsNotNone(m, start)
        js = m.group(1) + "\nconsole.log(JSON.stringify(" + expr + "));"
        r = subprocess.run([node, "-e", js], capture_output=True, text=True, timeout=60)
        self.assertEqual(r.returncode, 0, r.stderr[-400:])
        return json.loads(r.stdout)

    def test_track_film_requires_matching_album_take_and_full_cut(self):
        name = 'c19-04-marver-full-track-1080p-v1.mp4'
        files = {'take1': {'4': name}}
        cases = [[files, 'chirpers19', 'take1', 4], [files, 'chirpers18', 'take1', 4],
                 [files, 'chirpers19', 'take2', 4], [None, 'chirpers19', 'take1', 4]]
        for bad in [name.replace('-04-', '-03-'), name.replace('full-track', 'preview'),
                    '../' + name, 'https://example.org/' + name, [name], None]:
            cases.append([{'take1': {'4': bad}}, 'chirpers19', 'take1', 4])
        urls = self.run_js(json.dumps(cases) + '.map(args=>trackFilmUrl(...args))',
                           'function trackFilmUrl(', 'function linkTrackFilms(')
        self.assertEqual(urls, ['/studio/proto/' + name] + [None] * (len(cases) - 1))

    def split(self, titles):
        return self.run_js(json.dumps(titles) + ".map(qSplit)")

    def test_a_short_title_is_the_question_and_the_notes_open_it(self):
        cards = [["A riff that grows by a note each time: a hook, or an exercise?",
                  "Running Total, the new fourth song (a skeleton). The riff is never played whole at first: one note, then two, "
                  "then three, each time from the top, until it is complete at 1:04. A marimba counts where the band does not. "
                  "Measured, not heard."],
                 ["The machine approaches (0:57): the guitars come nearer. An approach, or a fade?", "The guitars' gain rides a lane."],
                 ["Louder?", ""],
                 ["Louder?", "x" * 320 + ". And more."]]
        got = self.run_js(json.dumps(cards) + ".map(([t,c])=>{const s=qSplit(t);return [s,qLead(c,s)];})")
        self.assertEqual(got[0][0]["ask"], cards[0][0])                               # short: the whole title is the question
        self.assertEqual(got[0][1]["lead"], "Running Total, the new fourth song (a skeleton). The riff is never played whole at "
                                            "first: one note, then two, then three, each time from the top, until it is complete "
                                            "at 1:04.")                    # a short opener takes the next sentence with it
        self.assertEqual(got[0][1]["rest"], "A marimba counts where the band does not. Measured, not heard.")
        self.assertEqual(got[1][1], {"lead": "The machine approaches (0:57): the guitars come nearer.",    # the title's own lead:
                                     "rest": "The guitars' gain rides a lane."})                         # the notes stay folded
        self.assertEqual(got[2][1], {"lead": "", "rest": ""})
        self.assertEqual(got[3][1]["lead"], "")                                       # an opening too long to be a lead stays folded

    def test_a_title_is_split_into_what_changed_and_the_question(self):
        got = self.split([
            "The machine approaches (0:57): the guitars come nearer over five bars and the band lands at 1:06. An approach "
            "and a landing, or do you miss the guitars slamming in at 0:57?",
            "Can you make out the spoken words now?",
            "Odd Sympathy's words, five voices, alone: which should say them? (You said: 'more realistic and in some kindof tune'.)",
            "Common Time at 6:42: the spoken lines are now said by the GUITARS (you said: 'the voice needs work... voice is "
            "weak'). A stronger voice, or a gimmick?",
            "When eleven arrives (1:44) the china goes with its chords: do the chords hit harder, or does it read as a drummer "
            "off the beat? Can you still feel the bar?",
            "The snare is 2.6 dB up at v42. Too much?",
            "A statement with no question at all."])
        self.assertEqual(got[0], {"lead": "The machine approaches (0:57): the guitars come nearer over five bars and the band lands "
                                          "at 1:06.", "ask": "An approach and a landing, or do you miss the guitars slamming in at 0:57?",
                                  "said": ""})
        self.assertEqual(got[1], {"lead": "", "ask": "Can you make out the spoken words now?", "said": ""})
        self.assertEqual(got[2], {"lead": "", "ask": "Odd Sympathy's words, five voices, alone: which should say them?",
                                  "said": "more realistic and in some kindof tune"})        # short: no split at the colon
        self.assertEqual(got[3], {"lead": "Common Time at 6:42: the spoken lines are now said by the GUITARS.",
                                  "ask": "A stronger voice, or a gimmick?", "said": "the voice needs work... voice is weak"})
        self.assertEqual(got[4]["lead"], "When eleven arrives (1:44) the china goes with its chords.")
        self.assertEqual(got[4]["ask"], "Do the chords hit harder, or does it read as a drummer off the beat? Can you still feel the bar?")
        self.assertEqual(got[5], {"lead": "The snare is 2.6 dB up at v42.", "ask": "Too much?", "said": ""})   # 2.6 is not a sentence
        self.assertEqual(got[6], {"lead": "", "ask": "A statement with no question at all.", "said": ""})


class Who(unittest.TestCase):
    def test_reply_is_signed_by_the_caco_agent_not_the_unix_user(self):
        env = dict(os.environ)
        try:
            for k in ("CHIRP_LISTEN_AUTHOR", "CACOPHONY_ACTOR"):
                os.environ.pop(k, None)
            os.environ["USER"] = "harry"
            os.environ["CACO_AGENT_ID"] = L.AGENTS["chirper-one"]
            self.assertEqual(L.whoami(), "chirper-one")
            os.environ["CACO_AGENT_ID"] = "visiting-unknown"
            self.assertEqual(L.whoami(), "visiting-unknown")
            os.environ["CHIRP_LISTEN_AUTHOR"] = "wM"
            self.assertEqual(L.whoami(), "wM")
        finally:
            os.environ.clear()
            os.environ.update(env)


class Snapshots(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        L.DATA = self.d
        fake_render.calls = 0

    def test_second_cut_links_unchanged_tracks(self):
        a = L.cut("chirpers9", "first", render=fake_render, canonical=lambda p, s: '{"tempo":1}', log=lambda *x: None)
        n = len(a["tracks"])
        self.assertGreater(n, 0)
        self.assertEqual(fake_render.calls, n)
        b = L.cut("chirpers9", "second", render=fake_render, canonical=lambda p, s: '{"tempo":1}', log=lambda *x: None)
        self.assertEqual(fake_render.calls, n)                    # nothing re-rendered
        self.assertEqual(b["changed"], 0)
        self.assertEqual(b["prev"], a["id"])
        p = lambda s: os.path.join(self.d, "chirpers9", "snapshots", s, "t01.mp3")   # noqa: E731
        self.assertEqual(os.stat(p(a["id"])).st_ino, os.stat(p(b["id"])).st_ino)
        self.assertEqual([s["id"] for s in L.snapshots("chirpers9")], [a["id"], b["id"]])
        self.assertEqual(os.stat(p(a["id"])[:-3] + "song").st_ino, os.stat(p(b["id"])[:-3] + "song").st_ino)

    def test_look_args_programme_per_track(self):
        d = tempfile.mkdtemp()
        open(os.path.join(d, "chirpers9-t2.yaml"), "w").write("scenes: []")
        self.assertEqual(L.look_args(None, "chirpers9-t2", d), [])
        self.assertEqual(L.look_args("accretion3d", "chirpers9-t2", d), ["--look", "accretion3d"])   # unchanged
        self.assertEqual(L.look_args("{id}|accretion3d", "chirpers9-t2", d), ["--vis", os.path.join(d, "chirpers9-t2.yaml")])
        self.assertEqual(L.look_args("{id}|accretion3d", "chirpers9-t3", d), ["--look", "accretion3d"])
        self.assertEqual(L.look_args("{id}", "chirpers9-t3", d), [])                                 # engine default

    def test_programme_mtime_follows_kits(self):
        d = tempfile.mkdtemp()
        for name, text, t in (("chirpers9-t2", "scenes: [{use: kit-a}]", 100), ("kit-a", "layers: [{use: 'kit-b'}]", 200),
                              ("kit-b", "layers: []", 300), ("kit-c", "layers: []", 900)):
            p = os.path.join(d, name + ".yaml")
            open(p, "w").write(text)
            os.utime(p, (t, t))
        self.assertEqual(L.programme_mtime("{id}|accretion3d", "chirpers9-t2", d), 300)   # kit-b, not the unused kit-c
        self.assertIsNone(L.programme_mtime("{id}|accretion3d", "chirpers9-t3", d))       # no programme file
        self.assertIsNone(L.programme_mtime("accretion3d", "chirpers9-t2", d))

    def test_stale_redoes_only_previews_older_than_their_programme(self):
        a = L.cut("chirpers9", "", render=fake_render, canonical=lambda p, s: '{"tempo":1}', log=lambda *x: None)
        d = os.path.join(self.d, "chirpers9", "snapshots", a["id"])
        calls = []

        def run(cmd, **kw):
            calls.append(cmd)
            open(cmd[-1], "wb").write(b"mp4")
            return type("R", (), {"returncode": 0, "stderr": ""})()
        quiet = lambda *x: None   # noqa: E731
        t0 = time.time()
        L.videos("chirpers9", a["id"], {1}, "{id}|accretion3d", log=quiet, run=run)
        made = os.path.getmtime(os.path.join(d, "t01.mp4"))
        self.assertLessEqual(made, t0 + 1)                                                    # stamped at its start
        orig = L.programme_mtime
        try:
            L.programme_mtime = lambda look, tid: made - 100                                 # programme older: kept
            L.videos("chirpers9", a["id"], {1}, "{id}|accretion3d", log=quiet, run=run, stale=True)
            self.assertEqual(len(calls), 1)
            L.programme_mtime = lambda look, tid: made + 100                                 # programme newer: redone
            L.videos("chirpers9", a["id"], {1}, "{id}|accretion3d", log=quiet, run=run, stale=True)
            self.assertEqual(len(calls), 2)
            L.programme_mtime = lambda look, tid: None                                       # no programme: kept
            L.videos("chirpers9", a["id"], {1}, "{id}|accretion3d", log=quiet, run=run, stale=True)
            self.assertEqual(len(calls), 2)
        finally:
            L.programme_mtime = orig

    def test_each_track_renders_on_the_pin_of_its_start(self):
        a = L.cut("chirpers9", "", render=fake_render, canonical=lambda p, s: '{"tempo":1}', log=lambda *x: None)
        pins = []

        def run(cmd, **kw):
            pins.append(cmd[3])
            open(cmd[-1], "wb").write(b"mp4")
            return type("R", (), {"returncode": 0, "stderr": ""})()
        orig, n = L.read_text, iter(range(100))
        try:
            L.read_text = lambda p: f"/pins/chirp-{next(n)}" if p.endswith("groove-pin") else orig(p)  # adopted mid-run
            L.videos("chirpers9", a["id"], {1, 2}, "accretion", log=lambda *x: None, run=run)
        finally:
            L.read_text = orig
        self.assertEqual(pins, ["/pins/chirp-0", "/pins/chirp-1"])

    def test_lod_is_opt_in_and_probed_on_the_pin(self):
        """chirp-video's batch 49: `chirp video --lod` draws a 480p preview at 480p detail (not the film's look), so
        previews ask for it only with videos(lod=True) / --lod, and only when the pin's help has it."""
        d = tempfile.mkdtemp()
        for name, text in (("old", "Usage: chirp video [OPTIONS]\n      --size <WxH>\n"),
                           ("new", "Usage: chirp video [OPTIONS]\n      --lod   Detail follows the picture's size\n")):
            p = os.path.join(d, name)
            with open(p, "w") as f:
                f.write("#!/bin/sh\ncat <<'X'\n" + text + "X\n")
            os.chmod(p, 0o755)
        L._LOD.clear()
        self.assertEqual(L.lod_args(os.path.join(d, "old")), [])
        self.assertEqual(L.lod_args(os.path.join(d, "new")), ["--lod"])
        self.assertEqual(L.lod_args(os.path.join(d, "missing")), [])
        snap = L.cut("chirpers9", "", render=fake_render, canonical=lambda p, s: '{"tempo":1}', log=lambda *x: None)
        calls = []

        def run(cmd, **kw):
            calls.append(cmd)
            open(cmd[-1], "wb").write(b"mp4")
            return type("R", (), {"returncode": 0, "stderr": ""})()
        orig = L.read_text
        try:
            L.read_text = lambda p: os.path.join(d, "new") if p.endswith("groove-pin") else orig(p)
            L.videos("chirpers9", snap["id"], {1}, "accretion", log=lambda *x: None, run=run)             # the film's detail
            L.videos("chirpers9", snap["id"], {1}, "accretion", log=lambda *x: None, run=run, redo=True, lod=True)
        finally:
            L.read_text = orig
        self.assertEqual(["--lod" in c for c in calls], [False, True])

    def test_video_renders_the_snapshots_own_song_text(self):
        a = L.cut("chirpers9", "", render=fake_render, canonical=lambda p, s: '{"tempo":1}', log=lambda *x: None)
        d = os.path.join(self.d, "chirpers9", "snapshots", a["id"])
        with open(os.path.join(d, "t01.song"), "w") as f:
            f.write("SNAPSHOT TEXT")                          # differs from songs/ now: the copy must win
        seen = []

        def run(cmd, **kw):
            seen.append(open(cmd[cmd.index("-f") + 1]).read())
            open(cmd[-1], "wb").write(b"mp4")
            return type("R", (), {"returncode": 0, "stderr": ""})()
        L.videos("chirpers9", a["id"], {1}, "accretion", log=lambda *x: None, run=run)
        self.assertEqual(seen, ["SNAPSHOT TEXT"])
        self.assertTrue(os.path.exists(os.path.join(d, "t01.mp4")))
        self.assertTrue(L.snapshots("chirpers9")[-1]["tracks"][0]["video"])
        self.assertFalse([f for f in os.listdir(os.path.join(L.ROOT, "songs")) if f.startswith(f".listen-{os.getpid()}")])
        L.videos("chirpers9", a["id"], {1}, "accretion", log=lambda *x: None, run=run)            # exists: skipped
        self.assertEqual(len(seen), 1)
        L.videos("chirpers9", a["id"], {1}, "accretion", log=lambda *x: None, run=run, redo=True)  # --redo
        self.assertEqual(len(seen), 2)


class Committed(unittest.TestCase):
    def test_cut_snapshots_the_committed_song_not_the_working_file(self):
        L.DATA = tempfile.mkdtemp()
        seen = []

        def render(pin, song, out):
            seen.append((os.path.basename(song), open(song, "rb").read()))
            fake_render(pin, song, out)
        snap = L.cut("chirpers9", "", render=render, canonical=lambda p, s: '{"tempo":1}', log=lambda *x: None)
        head = L.committed_text("songs/chirpers9-t1.yaml")
        self.assertTrue(seen[0][0].startswith(".listen-"))      # a temporary copy beside its includes
        self.assertEqual(seen[0][1], head)
        d = os.path.join(L.DATA, "chirpers9", "snapshots", snap["id"])
        self.assertEqual(open(os.path.join(d, "t01.song"), "rb").read(), head)
        self.assertFalse([f for f in os.listdir(os.path.join(L.ROOT, "songs")) if f.startswith(f".listen-{os.getpid()}")])


class FirstVersion(unittest.TestCase):
    def test_a_first_version_still_being_written_is_left_out_of_a_cut(self):
        self.assertTrue(L.at_head("songs/chirpers9-t1.yaml"))
        self.assertFalse(L.at_head("songs/no-such-song-in-head.yaml"))
        kept = [{"kept": True, "version": "v1"}]
        self.assertTrue(L.first_version_pending("songs/no-such-song-in-head.yaml", []))      # untracked, never kept
        self.assertFalse(L.first_version_pending("songs/no-such-song-in-head.yaml", kept))   # kept once: its text is cut
        self.assertFalse(L.first_version_pending("songs/chirpers9-t1.yaml", []))             # committed: HEAD's text is cut
        self.assertTrue(L.first_version_pending("x", [], tracked=False))
        self.assertFalse(L.first_version_pending("x", [], tracked=True))


class Studio(unittest.TestCase):
    """The file server that was on :8790, inside the app (Harry, 22 Nov)."""

    def setUp(self):
        self.d = tempfile.mkdtemp()
        self.root = os.path.join(self.d, "review")
        self.data = os.path.join(self.d, "listen")
        os.makedirs(os.path.join(self.root, "clips"))
        os.makedirs(os.path.join(self.data, "chirpers9", "joins"))
        os.makedirs(os.path.join(self.d, "private"))
        for name, text in (("clips/a-ab.mp3", "x" * 2000), ("clips/a-ab.txt", "the riff, before and after"),
                           ("clips/b.mp3", "y"), ("clips/.hidden", "h"), ("clips/night.html", "<p>hi"),
                           ("../listen/chirpers9/joins/j.mp3", "j"), ("../private/secret.txt", "s")):
            with open(os.path.join(self.root, name), "w") as f:
                f.write(text)
        os.utime(os.path.join(self.root, "clips", "b.mp3"), (1_000_000, 1_000_000))
        os.symlink(os.path.join(self.data, "chirpers9", "joins"), os.path.join(self.root, "clips", "joins"))
        os.symlink(os.path.join(self.d, "private"), os.path.join(self.root, "out"))
        os.symlink(os.path.join(self.d, "nowhere"), os.path.join(self.root, "dead"))

    def path(self, *parts):
        return L.studio_path(parts, self.root, [self.data])

    def test_a_path_stays_inside_the_studio(self):
        self.assertEqual(self.path("clips", "a-ab.mp3"), os.path.realpath(os.path.join(self.root, "clips", "a-ab.mp3")))
        self.assertEqual(self.path(), os.path.realpath(self.root))
        self.assertEqual(self.path("clips", "a%2Dab.mp3"), self.path("clips", "a-ab.mp3"))          # a quoted name
        for bad in (("..", "private", "secret.txt"), ("clips", "..", "..", "private", "secret.txt"), ("clips", ".hidden"),
                    ("%2e%2e", "private", "secret.txt"), ("clips", "..%2F..%2Fprivate%2Fsecret.txt"), ("clips", "a\\b"),
                    ("clips", ""), ("clips", "no-such-file")):
            self.assertIsNone(self.path(*bad), bad)

    def test_a_link_may_lead_only_into_the_apps_own_data(self):
        self.assertTrue(self.path("clips", "joins", "j.mp3").endswith("j.mp3"))          # the snapshots' joins
        self.assertIsNone(self.path("out", "secret.txt"))                                 # anywhere else: no
        self.assertIsNone(self.path("dead"))

    def test_old_links_are_pointed_here(self):
        page = (b'<a href="http://pocket4:8790/clips/a.mp3">a</a> <a href="http://pocket4:8791/#a=chirpers10&v=questions">q</a> '
                b'<a href="https://pocket4.miku-owl.ts.net:8790/proto/">p</a> <a href="http://example.org:8790/x">x</a>')
        self.assertEqual(L.studio_rewrite(page),
                         b'<a href="/studio/clips/a.mp3">a</a> <a href="/#a=chirpers10&v=questions">q</a> '
                         b'<a href="/studio/proto/">p</a> <a href="http://example.org:8790/x">x</a>')
        self.assertEqual(L.studio_href("http://pocket4:8790/common-time/"), "/studio/common-time/")
        self.assertEqual(L.studio_href("https://example.org/a"), "https://example.org/a")

    def test_a_folder_is_grouped_newest_first_with_its_notes(self):
        roots = L.studio_roots(self.root, [self.data])
        self.assertEqual(sorted(e["name"] for e in L.studio_entries(self.root, roots)), ["clips"])   # not `out`, not `dead`
        d = os.path.join(self.root, "clips")
        entries = L.studio_entries(d, roots)
        self.assertEqual(sorted(e["name"] for e in entries), ["a-ab.mp3", "a-ab.txt", "b.mp3", "joins", "night.html"])
        dirs, groups = L.studio_groups(entries, d)
        self.assertEqual([e["name"] for e in dirs], ["joins"])
        self.assertEqual(groups[-1]["stem"], "b")                                       # the oldest is last
        a = next(g for g in groups if g["stem"] == "a-ab")
        self.assertEqual(([e["name"] for e in a["files"]], a["note"], a["size"]),
                         (["a-ab.mp3", "a-ab.txt"], "the riff, before and after", 2026))
        self.assertEqual([g["stem"] for g in L.studio_groups(entries, d, q="RIFF")[1]], ["a-ab"])      # found by its note
        self.assertEqual([g["stem"] for g in L.studio_groups(entries, d, order="name")[1]], ["a-ab", "b", "night"])

    def test_the_page(self):
        roots = L.studio_roots(self.root, [self.data])
        page = L.studio_page("clips", os.path.join(self.root, "clips"), {}, roots)
        self.assertIn('<audio controls preload=none src="/studio/clips/a-ab.mp3">', page)
        self.assertIn("the riff, before and after", page)
        self.assertIn('<a href="/studio/clips/joins/">joins/</a>', page)
        self.assertIn('href="/studio/clips/" class=on>Clips</a>', page)
        self.assertNotIn(".hidden", page)
        top = L.studio_page("", self.root, {}, roots)
        self.assertIn('<a href="/studio/clips/"><b>Clips</b>', top)
        self.assertNotIn("dead", top)
        self.assertNotIn("/studio/out", top)
        old, L.STUDIO_PER_PAGE = L.STUDIO_PER_PAGE, 1
        try:
            second = L.studio_page("clips", os.path.join(self.root, "clips"), {"p": ["2"], "s": ["name"]})
        finally:
            L.STUDIO_PER_PAGE = old
        self.assertIn("page 2 of 3", second)
        self.assertIn('href="?p=1&s=name"', second)
        self.assertIn('href="?p=3&s=name"', second)
        self.assertIn("<b>b</b>", second)                                               # by name: a-ab, b, night
        self.assertNotIn("<b>a-ab</b>", second)
        hostile = L.studio_page("clips", os.path.join(self.root, "clips"), {"q": ['"><script>']})
        self.assertNotIn("<script>", hostile)

    def test_a_notes_links_are_live_and_come_here(self):
        got = L.studio_links("on its page (http://pocket4:8790/common-time/), <b> & see https://example.org/a?b=1&c=2.")
        self.assertEqual(got, 'on its page (<a href="/studio/common-time/">http://pocket4:8790/common-time/</a>), &lt;b&gt; &amp; see '
                              '<a href="https://example.org/a?b=1&amp;c=2">https://example.org/a?b=1&amp;c=2</a>.')

    def test_sizes(self):
        self.assertEqual([L.human_size(n) for n in (12, 2048, 5 << 20, 1237946771)], ["12 B", "2.0 kB", "5.0 MB", "1.2 GB"])


class TailnetStudio(unittest.TestCase):
    dns = "studio.example.ts.net"

    def test_direct_and_proxied_origins_are_not_interchangeable(self):
        from email.message import Message
        headers = Message()
        headers["Host"] = "studio:8791"
        direct = ("100.64.0.1", 8791)
        local = ("127.0.0.1", 8791)
        self.assertEqual(L.studio_origin(self.dns, direct, "100.64.0.2", headers), "http://studio:8791")
        headers["X-Forwarded-For"] = "100.64.0.2"
        self.assertIsNone(L.studio_origin(self.dns, direct, "192.0.2.1", headers))
        self.assertIsNone(L.studio_origin(self.dns, local, "127.0.0.1", headers))
        headers.replace_header("Host", self.dns + ":58791")
        headers.replace_header("X-Forwarded-For", "fd7a:115c:a1e0::1")
        self.assertEqual(L.studio_origin(self.dns, local, "127.0.0.1", headers), "https://" + self.dns + ":58791")
        headers["X-Forwarded-For"] = "100.64.0.2"
        self.assertIsNone(L.studio_origin(self.dns, local, "127.0.0.1", headers))

    def test_serve_page_api_and_notes_require_the_tailnet_and_writes_require_origin(self):
        handler = type("TestStudio", (L.Handler,), {"tailnet_dns": self.dns})
        with L.http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler) as srv:
            threading.Thread(target=srv.serve_forever, daemon=True).start()
            try:
                url = f"http://127.0.0.1:{srv.server_port}/"

                def request(path, headers, data=None):
                    try:
                        with urllib.request.urlopen(urllib.request.Request(url + path, headers=headers, data=data)) as r:
                            return r.status, r.read()
                    except urllib.error.HTTPError as exc:
                        return exc.code, None

                via = {"Host": self.dns, "X-Forwarded-For": "100.64.0.3"}
                self.assertIn(b"id=gate data-tailnet", request("", via)[1])
                self.assertEqual(request("api/albums", via)[0], 200)
                for extra in [{"Tailscale-Funnel-Request": "1"}, {"Host": "other.example"},
                              {"X-Forwarded-For": "192.0.2.1"}, {"X-Forwarded-For": "100.64.0.3, 192.0.2.1"}]:
                    self.assertEqual(request("api/albums", via | extra)[0], 403)
                self.assertEqual(request("", {"Host": self.dns})[0], 403)
                # An empty note exercises validation without writing or notifying anyone.
                for origin, expected in [(None, 403), ("null", 403), ("https://elsewhere.example", 403),
                                         ("https://" + self.dns + ":58791", 403), ("https://" + self.dns, 400)]:
                    headers = via | ({"Origin": origin} if origin is not None else {})
                    self.assertEqual(request("api/chirpers9/notes", headers, b"{}")[0], expected)
            finally:
                srv.shutdown()


class Server(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = tempfile.mkdtemp()
        L.DATA = cls.d
        cls.snap = L.cut("chirpers9", "", render=fake_render, canonical=lambda p, s: '{"tempo":1}', log=lambda *x: None)
        cls.sent = []
        L.CODE = "solofury"
        L.notify = lambda album, note, track: cls.sent.append((note["n"], (track or {}).get("owner")))
        cls.srv = L.http.server.ThreadingHTTPServer(("127.0.0.1", 0), L.Handler)
        threading.Thread(target=cls.srv.serve_forever, daemon=True).start()
        cls.base = f"http://127.0.0.1:{cls.srv.server_address[1]}/"

    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown()
        cls.srv.server_close()

    def get(self, path, headers=None, code=True):
        h = {**({"X-Listen-Code": "solofury"} if code else {}), **(headers or {})}
        return urllib.request.urlopen(urllib.request.Request(self.base + path, headers=h))

    def post(self, path, body):
        req = urllib.request.Request(self.base + path, method="POST", data=json.dumps(body).encode(),
                                     headers={"X-Listen-Code": "solofury"})
        return json.load(urllib.request.urlopen(req))

    def test_text_bodies_are_gzipped_for_a_client_that_takes_them(self):
        import gzip
        plain = self.get("api/albums")
        raw = plain.read()
        self.assertEqual((plain.headers.get("Content-Encoding"), plain.headers["Vary"]), (None, "Accept-Encoding"))
        z = self.get("api/albums", {"Accept-Encoding": "gzip, deflate, br"})
        body = z.read()
        self.assertEqual((z.headers["Content-Encoding"], int(z.headers["Content-Length"])), ("gzip", len(body)))
        self.assertEqual(json.loads(gzip.decompress(body)), json.loads(raw))
        self.assertLess(len(body), len(raw) / 2)
        page = self.get("", {"Accept-Encoding": "gzip"}, code=False)
        self.assertEqual(page.headers["Content-Encoding"], "gzip")
        self.assertIn(b"chirpers studio", gzip.decompress(page.read()))
        old, L.GZIP_LEAST = L.GZIP_LEAST, 10 ** 9                                     # a short body is sent as it is
        try:
            self.assertIsNone(self.get("api/albums", {"Accept-Encoding": "gzip"}).headers.get("Content-Encoding"))
        finally:
            L.GZIP_LEAST = old
        r = self.get(f"media/chirpers9/{self.snap['id']}/t01.mp3", {"Range": "bytes=0-9", "Accept-Encoding": "gzip"})
        self.assertEqual((r.status, len(r.read()), r.headers.get("Content-Encoding")), (206, 10, None))   # audio is left alone

    def test_studio_catalogue_and_review(self):
        from pathlib import Path
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as tmp, patch.dict(os.environ):
            os.environ.pop("CHIRP_LISTEN_ALBUMS", None)
            root = Path(tmp)
            proto = root / "review" / "proto"
            proto.mkdir(parents=True)
            (proto / "c20-final.mp4").write_bytes(b"film")
            (proto / "c20-study.mp4").write_bytes(b"study")
            (proto / "c20-study.txt").write_text("agent's caption")
            album = root / "compose" / "chirpers20"
            album.mkdir(parents=True)
            (album / "album.json").write_text('{"album":"Twenty"}')
            (album / "films.json").write_text(json.dumps([
                {"id": "a", "file": "c20-final.mp4", "starts": [0]},
                {"id": "b", "file": "missing.mp4", "starts": [0]},
                {"id": "c", "file": "c20-study.mp4", "starts": [2]},
                {"id": "d", "external": True, "youtube": "not a film"},
            ]))
            (root / "climbs.json").write_text(json.dumps([{"album": "chirpers20", "id": "chirpers20-t1",
                                                         "meta": {"track": 1, "title": "One"}}]))
            clips = root / "review" / "clips"
            clips.mkdir()
            (clips / "before.mp3").write_bytes(b"before")
            older = root / "compose" / "chirpers9"
            older.mkdir()
            (older / "album.json").write_text("{}")
            with patch.multiple(L, ROOT=tmp, STUDIO=str(root / "review"), DATA=str(root / "listen"),
                                notify=lambda *args: None):
                albums = json.load(self.get("api/albums"))
                self.assertEqual([a["id"] for a in albums], ["chirpers20", "chirpers9"])
                self.assertEqual([f["id"] for f in albums[0]["films"]], ["film-a"])
                self.assertEqual(albums[0]["films"][0]["chapters"], [{"t": 0, "title": "One"}])
                shares = {s["title"]: s for s in json.load(self.get("api/studio/shares"))}
                self.assertEqual(shares["c20-study"]["note"], "agent's caption")
                self.assertEqual(shares["before"]["kind"], "audio")
                for path in ("api/studio/shares", "media/chirpers20/cover"):
                    with self.assertRaises(urllib.error.HTTPError) as err:
                        self.get(path, code=False)
                    self.assertEqual(err.exception.code, 401)
                data = {"snap": "film-a", "n": 1, "t": 1.25, "text": "Here"}
                self.assertTrue(self.post("api/chirpers20/notes", data)["ok"])
                note, = json.load(self.get("api/chirpers20"))["notes"]
                self.assertEqual((note["snap"], note["n"], note["track"]), ("film-a", 1, "chirpers20-t1"))
                with self.assertRaises(urllib.error.HTTPError):
                    self.post("api/chirpers20/notes", dict(data, snap="film-b"))
                (album / "films.json").write_text("not ready")
                self.assertEqual(json.load(self.get("api/albums"))[0]["films"], [])
                os.environ["CHIRP_LISTEN_ALBUMS"] = "chirpers9"
                self.assertEqual([a["id"] for a in json.load(self.get("api/albums"))], ["chirpers9"])

    def test_the_studio_is_behind_the_same_code(self):
        root = os.path.join(self.d, "review")
        os.makedirs(os.path.join(root, "clips"), exist_ok=True)
        os.makedirs(os.path.join(root, "film"), exist_ok=True)
        for name, text in (("clips/a.mp3", "0123456789" * 10), ("clips/a.txt", "a note"),
                           ("film/index.html", '<video src="latest.mp4"></video><a href="http://pocket4:8790/clips/a.mp3">a</a>')):
            with open(os.path.join(root, name), "w") as f:
                f.write(text)
        old, L.STUDIO = L.STUDIO, root
        try:
            class NoRedirect(urllib.request.HTTPRedirectHandler):
                def redirect_request(self, *a, **k):
                    return None
            opener = urllib.request.build_opener(NoRedirect)

            def status(path, headers):
                try:
                    return opener.open(urllib.request.Request(self.base + path, headers=headers)).status, None
                except urllib.error.HTTPError as e:
                    return e.code, e.headers.get("Location")
            self.assertEqual(status("studio/clips/a.mp3", {}), (401, None))                       # a file without the code
            self.assertEqual(status("studio/clips/?q=a", {"Accept": "text/html"}),                # a page: sign in, come back
                             (302, "/#next=%2Fstudio%2Fclips%2F%3Fq%3Da"))
            self.assertEqual(status("studio/clips", {"X-Listen-Code": "solofury"}), (301, "/studio/clips/"))
            self.assertEqual(status("studio/clips/../../x", {"X-Listen-Code": "solofury"})[0], 404)
            page = self.get("studio/clips/", {"Cookie": "listen_code=solofury"}, code=False).read().decode()   # the cookie
            self.assertIn('<audio controls preload=none src="/studio/clips/a.mp3">', page)
            self.assertIn("a note", page)
            self.assertIn("Agent shares", self.get("studio/").read().decode())
            self.assertIn("<b>Clips</b>", self.get("studio/?list").read().decode())
            film = self.get("studio/film/").read()                                                # its own page, links here
            self.assertIn(b'<a href="/studio/clips/a.mp3">a</a>', film)
            self.assertIn(b"chirpers studio</a>", film)
            self.assertIn(b"index.html", self.get("studio/film/?list").read())                    # and its files
            r = self.get("studio/clips/a.mp3", {"Range": "bytes=10-19"})
            self.assertEqual((r.status, r.read(), r.headers["Content-Type"], r.headers["Content-Range"]),
                             (206, b"0123456789", "audio/mpeg", "bytes 10-19/100"))
            whole = self.get("studio/clips/a.mp3")
            self.assertEqual(status("studio/clips/a.mp3", {"X-Listen-Code": "solofury",
                                                           "If-Modified-Since": whole.headers["Last-Modified"]})[0], 304)
            self.assertEqual(self.get("studio/clips/a.txt").headers["Content-Type"], "text/plain; charset=utf-8")
        finally:
            L.STUDIO = old

    def test_the_old_port_redirects_into_the_studio(self):
        srv = L.http.server.ThreadingHTTPServer(("127.0.0.1", 0), type("Old", (L.OldPort,), {"app_port": 8791}))
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        try:
            class NoRedirect(urllib.request.HTTPRedirectHandler):
                def redirect_request(self, *a, **k):
                    return None
            for path, to in (("/clips/a-ab.mp3", "/studio/clips/a-ab.mp3"), ("/", "/studio/"),
                             ("/common-time/?w19", "/studio/common-time/?w19")):
                try:
                    urllib.request.build_opener(NoRedirect).open(urllib.request.Request(
                        f"http://127.0.0.1:{srv.server_address[1]}{path}", headers={"Host": "pocket4:8790"}))
                    self.fail("expected a redirect")
                except urllib.error.HTTPError as e:
                    self.assertEqual((e.code, e.headers["Location"]), (302, "http://pocket4:8791" + to))
        finally:
            srv.shutdown()
            srv.server_close()

    def test_an_albums_links_to_the_old_port_come_here(self):
        root = os.path.join(self.d, "compose-root")
        os.makedirs(os.path.join(root, "compose", "chirpers9"), exist_ok=True)
        with open(os.path.join(root, "compose", "chirpers9", "links.json"), "w") as f:
            json.dump([{"title": "The film", "url": "http://pocket4:8790/common-time/", "by": "chirp-video"}], f)
        old, L.ROOT = L.ROOT, root
        try:
            self.assertEqual(json.load(self.get("api/chirpers9"))["links"],
                             [{"title": "The film", "url": "/studio/common-time/", "by": "chirp-video"}])
        finally:
            L.ROOT = old

    def test_app_api_notes_media_web(self):
        self.assertIn(b"chirpers studio", self.get("", code=False).read())          # the page itself needs no code
        albums = json.load(self.get("api/albums"))
        self.assertIn("chirpers9", [a["id"] for a in albums])
        self.assertEqual(len(next(a for a in albums if a["id"] == "chirpers9")["tracks"]), 8)
        t = self.snap["tracks"][-1]
        self.assertTrue(self.post("api/chirpers9/notes", {"snap": self.snap["id"], "n": t["n"], "t": 12.34,
                                                          "text": "the last chord", "by": "alex"})["ok"])
        d = json.load(self.get("api/chirpers9"))
        self.assertEqual([(n["n"], n["t"], n["text"], n["by"]) for n in d["notes"]], [(t["n"], 12.3, "the last chord", "alex")])
        self.assertEqual(self.sent[0], (t["n"], t["owner"]))
        r = self.get(f"media/chirpers9/{self.snap['id']}/t01.mp3", {"Range": "bytes=0-9"})
        self.assertEqual((r.status, len(r.read()), r.headers["Accept-Ranges"]), (206, 10, "bytes"))

        class NoRedirect(urllib.request.HTTPRedirectHandler):
            def redirect_request(self, *a, **k):
                return None
        try:
            urllib.request.build_opener(NoRedirect).open(urllib.request.Request(
                self.base + f"web/chirpers9/{self.snap['id']}/1", headers={"X-Listen-Code": "solofury"}))
            self.fail("expected a redirect")
        except urllib.error.HTTPError as e:
            self.assertEqual(e.code, 302)
            self.assertEqual(L.from_hash(e.headers["Location"].split("#", 1)[1].join(["#", ""])), '{"tempo":1}')

    def test_access_code(self):
        for path in ("api/albums", "api/chirpers9", f"media/chirpers9/{self.snap['id']}/t01.mp3"):
            with self.assertRaises(urllib.error.HTTPError) as e:
                self.get(path, code=False)
            self.assertEqual(e.exception.code, 401)
        self.assertEqual(self.get("api/albums", {"Cookie": "a=b; listen_code=solofury"}, code=False).status, 200)
        with self.assertRaises(urllib.error.HTTPError):
            self.get("api/albums", {"Cookie": "listen_code=nope"}, code=False)

    def test_general_feedback_and_a_web_reply(self):
        r = self.post("api/chirpers9/notes", {"n": 0, "text": "the album breathes", "by": "Alex <b>"})
        self.post(f"api/chirpers9/notes/{r['id']}/reply", {"text": "thank you", "by": "harry"})
        n = next(x for x in json.load(self.get("api/chirpers9"))["notes"] if x["id"] == r["id"])
        self.assertEqual((n["n"], n["track"], n["by"], [(x["by"], x["text"]) for x in n["replies"]]),
                         (0, None, "Alex b", [("harry", "thank you")]))
        with self.assertRaises(urllib.error.HTTPError):
            self.post("api/chirpers9/notes/nonexistent/reply", {"text": "x"})

    def test_questions_are_asked_answered_and_served(self):
        clip = os.path.join(self.d, "c.mp3")
        with open(clip, "wb") as f:
            f.write(b"0123456789abcdef")
        scheduled = []
        old = L.schedule_digest
        L.schedule_digest = lambda album, quiet=None: scheduled.append(album)
        self.addCleanup(setattr, L, "schedule_digest", old)
        q = L.ask("chirpers9", 1, "A breath or a hole?", clips=[("the break", clip)], choices=["A breath", "A hole"], by="chirper-zero")
        gone = L.ask("chirpers9", 1, "Old one", by="chirper-zero")
        L.question_event("chirpers9", {"op": "retire", "id": gone["id"], "at": L.now_iso(), "reason": "moot"})
        src = q["media"][0]["items"][0]["src"]
        r = self.get(f"media/chirpers9/q/{src}", {"Range": "bytes=4-7"})
        self.assertEqual((r.status, r.read(), r.headers["Content-Type"]), (206, b"4567", "audio/mpeg"))
        with self.assertRaises(urllib.error.HTTPError) as e:
            self.get(f"media/chirpers9/q/{src}", code=False)
        self.assertEqual(e.exception.code, 401)
        self.assertTrue(self.post(f"api/chirpers9/questions/{q['id']}/answer", {"choice": "A breath", "by": "Harry"})["ok"])
        self.assertTrue(self.post(f"api/chirpers9/questions/{q['id']}/answer",
                                  {"choice": "A hole", "text": "it drops out", "by": "Harry"})["ok"])
        self.assertTrue(self.post(f"api/chirpers9/questions/{q['id']}/answer", {"text": "a breath for me", "by": "Alex"})["ok"])
        self.assertEqual(scheduled, ["chirpers9"] * 3)
        got = {x["id"]: x for x in json.load(self.get("api/chirpers9"))["questions"]}
        self.assertEqual({k: (v["choice"], v["text"]) for k, v in got[q["id"]]["answers"].items()},
                         {"harry": ("A hole", "it drops out"), "alex": ("", "a breath for me")})
        self.assertEqual(got[gone["id"]]["retired"]["reason"], "moot")
        self.assertEqual((got[q["id"]]["now"], got[q["id"]]["moved"]), (L.current_versions("chirpers9").get(1), None))
        for path, body in ((f"api/chirpers9/questions/{q['id']}/answer", {"choice": "Neither"}),
                           (f"api/chirpers9/questions/{q['id']}/answer", {"choice": "", "text": " "}),
                           (f"api/chirpers9/questions/{gone['id']}/answer", {"text": "x"}),
                           ("api/chirpers9/questions/qnone/answer", {"text": "x"})):
            with self.assertRaises(urllib.error.HTTPError) as e:
                self.post(path, body)
            self.assertEqual(e.exception.code, 400)

    def test_the_question_commands(self):
        import contextlib
        import io
        clip = os.path.join(self.d, "k.mp3")
        with open(clip, "wb") as f:
            f.write(b"x")
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            L.main(["ask", "chirpers9", "--track", "3", "--title", "Thrill or mistake?", "--version", "v8", "--key", "slip", "--at", "53",
                    "--clip", f"the slip={clip}", "--choice", "A thrill", "--choice", "A mistake", "--by", "chirper-zero"])
        qid = out.getvalue().split("question ")[1].split()[0]
        self.assertIn(f"#a=chirpers9&v=questions&q={qid}", out.getvalue())
        q = next(x for x in L.questions("chirpers9") if x["id"] == qid)
        self.assertEqual((q["n"], q["version"], q["key"], q["t"], q["choices"], q["media"][0]["items"][0]["label"]),
                         (3, "v8", "slip", 53.0, ["A thrill", "A mistake"], "the slip"))
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            L.main(["questions", "chirpers9", "--track", "3", "--open"])
        self.assertIn(f"[{qid}] t3 v8 (chirper-zero,", out.getvalue())
        self.assertIn("OPEN\n    Thrill or mistake?", out.getvalue())
        with contextlib.redirect_stdout(io.StringIO()):
            L.main(["retire", "chirpers9", qid, "--reason", "rewritten"])
        self.assertEqual(next(x for x in L.questions("chirpers9") if x["id"] == qid)["retired"]["reason"], "rewritten")
        for argv, said in ((["retire", "chirpers9", qid], "no open question"),
                           (["ask", "chirpers9", "--title", "t", "--clip", "nolabel"], "wants LABEL=FILE"),
                           (["ask", "chirpers9", "--title", "t", "--track", "77"], "has no track 77")):
            with self.assertRaises(SystemExit) as e:
                L.main(argv)
            self.assertIn(said, str(e.exception))

    def test_worklog(self):
        w = json.load(self.get("api/chirpers9/log"))
        self.assertEqual(len(w["tracks"]), 8)
        self.assertTrue(all(isinstance(t["log"], list) and isinstance(t["sections"], list) for t in w["tracks"]))
        self.assertTrue(w["features"] and all(f["pin"] for f in w["features"]))
        self.assertEqual([s["id"] for s in w["snapshots"]], [self.snap["id"]])


if __name__ == "__main__":
    unittest.main()
