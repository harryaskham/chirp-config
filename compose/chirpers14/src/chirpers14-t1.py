#!/usr/bin/env python3
"""Generate chirpers14-t1 v24 — D-Dorian Atlas Rondo (live z113 pin 6ae9031b: bowedlyre, lofibox, chorusbox, boostbox, templereed).

Keeps t1's 6-movement 364-beat (208.4 s) A - B - C - D - B' - A' D-Dorian Atlas Rondo form
(108 bpm 4/4 D Dorian with 32-beat acoustic prelude -> 108 bpm 7/8 A Aeolian drumless chamber
fugue -> 126 bpm 4/4 D Mixolydian scherzo -> 76 bpm 3/4 unbroken F-Lydian sanctuary -> 108 bpm
7/8 varied B' return -> 108 bpm 4/4 grand Atlas finale) while showcasing ALL 25 newly live z113
modes:
  - `bowedlyre-*` x5 (`talharpa`, `jouhikko`, `crwth`, `rebec`, `cretanlyra`)
  - All 5 inline `lofibox` tape/vinyl processors (`shallowwater`, `genloss`, `warpedvinyl`, `deco`,
    `sp303`) with live `wobble`/`age` automation
  - All 5 inline `chorusbox` vintage BBD stereo choruses (`ce2`, `dc2`, `smallclone`, `polychorus`,
    `sch1`)
  - All 5 inline `boostbox` clean boosts & EQ pedals (`lpb1`, `microamp`, `fa1`, `ge7`, `superhardon`)
  - All 5 inline `templereed` sacred double-reed, triple-pipe & bamboo winds (`nadaswaram`,
    `launeddas`, `pungi`, `taepyeongso`, `suling`) with live `bite` automation
"""
from __future__ import annotations

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "songs/chirpers14-t1.yaml"

S1, S2, S3, S4, S5, S6, END = 0, 64, 120, 184, 232, 288, 364


def fmt(x: float) -> str:
    s = f"{x:.4f}".rstrip("0").rstrip(".")
    return s if s else "0"


def pts_list(pairs: list[tuple[float, float]]) -> list[list]:
    return [[f"{fmt(b)}b", round(v, 4)] for b, v in pairs]


class Lane:
    def __init__(self) -> None:
        self.t = 0.0
        self.toks: list[str] = []

    def seek(self, b: float) -> None:
        d = round(b - self.t, 6)
        if d < -1e-6:
            raise ValueError(f"backward seek {self.t} -> {b}")
        if d > 1e-6:
            self.toks.append(f"R/{fmt(d)}b")
            self.t = round(self.t + d, 6)

    def add(self, pitch: str, dur: float, vel: float) -> None:
        self.toks.append(f"{pitch}/{fmt(dur)}b@{vel:.2f}")
        self.t = round(self.t + dur, 6)

    def text(self, end_beat: float = END) -> str:
        if end_beat > self.t + 1e-6:
            self.seek(end_beat)
        return " ".join(self.toks)


def build_song() -> dict:
    dd_ch = ["D3,F3,A3,C4", "G3,B3,D4,F4", "A3,C4,E4,G4", "C3,E3,G3,B3"]
    am_ch = ["A3,C4,E4,G4", "F3,A3,C4,E4", "D3,F3,A3,C4", "E3,G3,B3,D4"]
    dm_ch = ["D3,F#3,A3,C4", "C3,E3,G3,B3", "G3,B3,D4,F4", "A3,C#4,E4,G4"]

    # ------------------------------------------------------------------
    # 1. LOFIBOX x4 + CHORUSBOX x4 + BOOSTBOX x4 ON ATLAS & SCHERZO GUITARS
    #    (5th lofibox sp303 on yunost; 5th chorusbox sch1 on cretanlyra; 5th boostbox lpb1 on bass)
    # ------------------------------------------------------------------
    t_g1 = Lane()  # S1 (from beat 32) & S6 Atlas theme lead (Shallow Water + CE-2 + Super Hard On)
    t_g2 = Lane()  # S1 & S6 warm bed + S4 unbroken F-Lydian sanctuary (Gen Loss + DC-2 + FA-1)
    t_g3 = Lane()  # S3 D-Mixolydian funky comp (Warped Vinyl + Small Clone + Micro Amp)
    t_g4 = Lane()  # S3 scherzo lead + S6 coda lift (Deco + Polychorus + GE-7)

    atlas_theme = [
        ("D4", 1.5, 0.84), ("F4", 0.5, 0.78), ("A4", 1.5, 0.88), ("B4", 0.5, 0.82),
        ("C5", 1.5, 0.86), ("A4", 0.5, 0.80), ("G4", 2.0, 0.82),
        ("F4", 1.5, 0.80), ("G4", 0.5, 0.78), ("A4", 1.5, 0.86), ("C5", 0.5, 0.84),
        ("B4", 1.5, 0.84), ("A4", 0.5, 0.80), ("D4", 2.0, 0.82),
    ]
    for start in (S1 + 32, S1 + 48, S6, S6 + 16, S6 + 32):
        t_g1.seek(start)
        for p, d, v in atlas_theme:
            t_g1.add(p, d, v)
    t_g1.seek(S6 + 48)
    t_g1.add("D4,A4", 22.0, 0.58)

    for bar in range(8, 16):
        t_g2.seek(S1 + bar * 4)
        t_g2.add(dd_ch[(bar // 2) % 4], 3.7, 0.64)
    t_g2.seek(S4)
    t_g2.add("F3,A3,C4,E4", 47.2, 0.15)
    for bar in range(12):
        t_g2.seek(S6 + bar * 4)
        t_g2.add(dd_ch[(bar // 2) % 4], 3.7, 0.66)

    for bar in range(16):
        b0 = S3 + bar * 4
        ch = dm_ch[(bar // 2) % 4]
        for off, d in [(0.0, 0.45), (0.75, 0.40), (1.5, 0.45), (2.5, 0.45), (3.25, 0.45)]:
            t_g3.seek(b0 + off)
            t_g3.add(ch, d, 0.74)

    scherzo_lead = [
        ("D5", 0.75, 0.86), ("C5", 0.75, 0.80), ("A4", 1.0, 0.84), ("F#4", 0.5, 0.78), ("G4", 1.0, 0.82),
        ("A4", 0.75, 0.84), ("B4", 0.75, 0.82), ("C5", 1.0, 0.86), ("D5", 1.5, 0.88),
    ]
    for rep in range(8):
        t_g4.seek(S3 + rep * 8)
        for p, d, v in scherzo_lead:
            t_g4.add(p, d, v)
    for bar in range(15):
        b0 = S6 + bar * 4
        for off in (1.5, 3.25):
            t_g4.seek(b0 + off)
            t_g4.add(dd_ch[(bar // 2) % 4], 0.40, 0.68)

    # ------------------------------------------------------------------
    # 2. ALL 5 BOWEDLYRE PATCHES (talharpa, jouhikko, crwth, rebec, cretanlyra + SCH-1)
    # ------------------------------------------------------------------
    t_rebec = Lane()     # S2 & S5 7/8 chamber fugue treble bowed voice
    t_cretan = Lane()    # S4 unbroken F-Lydian sanctuary & S6 Aegean tide bloom (+ SCH-1)
    t_jouhikko = Lane()  # S1 & S6 Atlas counter-melody
    t_crwth = Lane()     # S2, S3, S4 & S5 flat-bridge bass drone foundation
    t_talharpa = Lane()  # S1, S4 & S6 Nordic open-fifth horsehair swell

    for rep in range(4):
        t_rebec.seek(S2 + rep * 14.0)
        for p, d in [
            ("A4", 2.0), ("C5", 1.5), ("D5", 2.0), ("C5", 1.5),
            ("E5", 2.0), ("D5", 1.5), ("C5", 1.5), ("A4", 2.0),
        ]:
            t_rebec.add(p, d, 0.68)
    for rep in range(4):
        t_rebec.seek(S5 + rep * 14.0)
        for p, d in [
            ("E5", 2.0), ("G5", 1.5), ("F5", 2.0), ("E5", 1.5),
            ("D5", 2.0), ("C5", 1.5), ("B4", 1.5), ("A4", 2.0),
        ]:
            t_rebec.add(p, d, 0.72)
    for bar in range(8, 15):
        t_rebec.seek(S6 + bar * 4)
        t_rebec.add(["A4", "B4", "C5", "D5", "E5", "C5", "D5"][bar - 8], 3.4, 0.74)

    t_cretan.seek(S4)
    t_cretan.add("F4,C5", 47.2, 0.18)
    for rep in range(4):
        t_cretan.seek(S5 + rep * 14.0)
        for p, d in [
            ("E5", 2.0), ("G5", 1.5), ("F5", 2.0), ("E5", 1.5),
            ("D5", 2.0), ("C5", 1.5), ("B4", 1.5), ("A4", 2.0),
        ]:
            t_cretan.add(p, d, 0.70)
    for bar in range(0, 12, 4):
        t_cretan.seek(S6 + bar * 4 + 2.0)
        t_cretan.add(["D4", "G4", "A4"][bar // 4], 12.5, 0.54)
    t_cretan.seek(S6 + 48)
    t_cretan.add("D4,A4", 22.0, 0.44)

    for start in (S1 + 32, S6):
        for bar in range(0, 12 if start == S6 else 8, 4):
            t_jouhikko.seek(start + bar * 4 + 4.0)
            for p, d in [("A3", 1.5), ("B3", 1.5), ("C4", 2.0), ("A3", 1.5), ("G3", 1.5)]:
                t_jouhikko.add(p, d, 0.70)
    t_jouhikko.seek(S6 + 48)
    t_jouhikko.add("D4", 22.0, 0.46)

    for bar in range(16):
        t_crwth.seek(S2 + bar * 3.5)
        t_crwth.add(["A1", "F1", "D2", "E2"][(bar // 2) % 4], 3.2, 0.68)
    for bar in range(16):
        b0 = S3 + bar * 4
        r = ["D2", "C2", "G2", "A2"][(bar // 2) % 4]
        t_crwth.seek(b0)
        t_crwth.add(r, 1.5, 0.80)
        t_crwth.seek(b0 + 2.0)
        t_crwth.add(r, 1.5, 0.76)
    t_crwth.seek(S4)
    t_crwth.add("F2", 47.2, 0.17)
    for bar in range(0, 16, 2):
        t_crwth.seek(S5 + bar * 3.5)
        t_crwth.add(["A1", "F1", "D2", "E2"][(bar // 2) % 4], 6.4, 0.54)

    for bar in range(0, 8, 4):
        t_talharpa.seek(S1 + bar * 4)
        t_talharpa.add(["D3,A3", "G3,D4"][bar // 4], 15.5, 0.52)
    for bar in range(8, 16, 4):
        t_talharpa.seek(S1 + bar * 4)
        t_talharpa.add(["A3,E4", "C3,G3"][(bar - 8) // 4], 15.0, 0.54)
    t_talharpa.seek(S4)
    t_talharpa.add("F3,C4,G4", 47.2, 0.16)
    for bar in range(0, 12, 4):
        t_talharpa.seek(S6 + bar * 4)
        t_talharpa.add(["D3,A3", "G3,D4", "A3,E4"][bar // 4], 14.5, 0.56)
    t_talharpa.seek(S6 + 48)
    t_talharpa.add("D3,A3", 22.0, 0.46)

    # ------------------------------------------------------------------
    # 3. ALL 5 INLINE TEMPLEREED WINDS (nadaswaram, launeddas, pungi, taepyeongso, suling)
    # ------------------------------------------------------------------
    t_nadas = Lane()   # S3 D-Mixolydian Carnatic double-reed scherzo drive (live bite)
    t_laune = Lane()   # S2 & S5 7/8 Sardinian triple-pipe fugue pulse (varied in S5)
    t_pungi = Lane()   # S1 (from beat 32), S3 & S6 gourd-reed polyrhythm
    t_taepy = Lane()   # S2, S5 & S6 conical temple reed choral drone
    t_suling = Lane()  # S1, S4 unbroken sanctuary & S6 airy bamboo halo

    for bar in range(0, 16, 2):
        t_nadas.seek(S3 + bar * 4)
        t_nadas.add(["D4", "C4", "G4", "A4"][(bar // 2) % 4], 7.4, 0.62)
    for bar in range(16):
        b0 = S5 + bar * 3.5
        for off, p in [(0.0, "E5"), (1.0, "D5"), (2.0, "C5"), (3.0, "A4")]:
            t_nadas.seek(b0 + off)
            t_nadas.add(p, 0.45, 0.64)
    for bar in range(8, 12):
        t_nadas.seek(S6 + bar * 4)
        t_nadas.add(["D4", "F4", "G4", "A4"][bar - 8], 3.4, 0.68)

    for bar in range(16):
        b0 = S2 + bar * 3.5
        for off, p in [(0.0, "A3"), (0.375, "C4"), (0.75, "E4"), (1.375, "A3"), (2.0, "C4"), (2.625, "E4"), (3.125, "G4")]:
            t_laune.seek(b0 + off)
            t_laune.add(p, 0.32, 0.66)
    for bar in range(16):
        b0 = S5 + bar * 3.5
        for off, p in [(0.0, "E4"), (0.5, "G4"), (1.0, "B4"), (1.75, "D5"), (2.5, "C5"), (3.0, "A4")]:
            t_laune.seek(b0 + off)
            t_laune.add(p, 0.36, 0.70)

    for start, bars in [(S1 + 32, 8), (S3, 16), (S6, 12)]:
        for bar in range(bars):
            b0 = start + bar * 4
            sc = ["D3", "F3", "G3", "A3", "C4"] if start != S3 else ["D3", "F#3", "G3", "A3", "C4"]
            pat = (
                [(0.0, 0), (0.5, 1), (1.0, 2), (1.5, 3), (2.0, 4), (2.5, 2), (3.0, 3), (3.5, 1)]
                if start == S3
                else [(0.0, 0), (0.75, 2), (1.5, 1), (2.25, 3), (3.0, 4)]
            )
            for off, idx in pat:
                t_pungi.seek(b0 + off)
                t_pungi.add(sc[(idx + bar) % 5], 0.35, 0.66)

    for start in (S2, S5):
        for bar in range(0, 16, 2):
            t_taepy.seek(start + bar * 3.5)
            t_taepy.add(am_ch[(bar // 2) % 4], 6.4, 0.52)
    for bar in range(0, 12, 4):
        t_taepy.seek(S6 + bar * 4 + 2.0)
        t_taepy.add(["F4,A4", "B4,D5", "C5,E5"][bar // 4], 12.0, 0.46)
    t_taepy.seek(S6 + 48)
    t_taepy.add("D4,F4,A4", 22.0, 0.42)

    t_suling.seek(S1)
    t_suling.add("F4", 31.2, 0.44)
    for bar in range(8, 16, 4):
        t_suling.seek(S1 + bar * 4 + 2.0)
        t_suling.add(["C5", "E4"][(bar - 8) // 4], 12.0, 0.46)
    t_suling.seek(S4)
    t_suling.add("F4", 47.2, 0.20)
    for bar in range(0, 12, 2):
        t_suling.seek(S6 + bar * 4)
        t_suling.add(["D4", "G4", "A4", "C5"][(bar // 2) % 4], 3.4, 0.52)
    t_suling.seek(S6 + 48)
    t_suling.add("D4", 22.0, 0.42)

    # ------------------------------------------------------------------
    # 4. SUPPORTING PLUCK & SYNTH TEXTURE (ARCHIPELAGO x4 + YUNOST WITH 5TH LOFIBOX SP303)
    # ------------------------------------------------------------------
    t_sasando = Lane()
    t_kacapi = Lane()
    t_hasapi = Lane()
    t_gambang = Lane()
    t_yunost = Lane()

    for bar in range(8, 16):
        b0 = S1 + bar * 4
        sc = ["D4", "F4", "A4", "B4", "C5"]
        for k in range(4):
            t_sasando.seek(b0 + k + 0.25)
            t_sasando.add(sc[(bar + k * 2) % 5], 0.45, 0.66)
    for bar in range(16):
        b0 = S2 + bar * 3.5
        notes = ["A4", "C5", "E5", "G5", "E5", "D5", "C5"]
        for k in range(7):
            t_sasando.seek(b0 + k * 0.5)
            t_sasando.add(notes[(k + bar) % 7], 0.40, 0.66 if k in (0, 2, 4) else 0.54)
    for bar in range(12):
        b0 = S6 + bar * 4
        sc = ["D4", "F4", "A4", "B4", "C5"]
        for k in range(4):
            t_sasando.seek(b0 + k + 0.25)
            t_sasando.add(sc[(bar + k * 2) % 5], 0.45, 0.66)

    t_kacapi.seek(S4)
    t_kacapi.add("C5,E5", 47.2, 0.18)
    for bar in range(0, 12, 2):
        t_kacapi.seek(S6 + bar * 4 + 1.0)
        t_kacapi.add(["D4,A4", "G4,D5", "A4,E5", "C4,G4"][(bar // 2) % 4], 2.8, 0.56)
    t_kacapi.seek(S6 + 48)
    t_kacapi.add("D5,A5", 22.0, 0.40)

    fugue_78 = [
        ("A4", 0.75, 0.74), ("B4", 0.75, 0.72), ("C5", 1.0, 0.78), ("E5", 1.0, 0.80),
        ("D5", 0.75, 0.74), ("C5", 0.75, 0.72), ("B4", 1.0, 0.74), ("G4", 1.0, 0.72),
        ("A4", 0.75, 0.76), ("C5", 0.75, 0.74), ("D5", 1.0, 0.78), ("F5", 1.0, 0.80),
        ("E5", 0.75, 0.76), ("C5", 0.75, 0.72), ("A4", 2.0, 0.76),
    ]
    for rep in range(4):
        t_hasapi.seek(S2 + rep * 14.0)
        for p, d, v in fugue_78:
            t_hasapi.add(p, d, v)

    for bar in range(16):
        b0 = S3 + bar * 4
        for off, p in [(0.25, "A4"), (0.75, "D5"), (1.25, "F#4"), (1.75, "A4"), (2.25, "C5"), (2.75, "D5"), (3.25, "F#4"), (3.75, "C5")]:
            t_gambang.seek(b0 + off)
            t_gambang.add(p, 0.30, 0.66)
    for bar in range(16):
        b0 = S5 + bar * 3.5
        for off, p in [(0.25, "E5"), (1.25, "C5"), (2.25, "A4"), (3.0, "G4")]:
            t_gambang.seek(b0 + off)
            t_gambang.add(p, 0.32, 0.64)

    t_yunost.seek(S1)
    t_yunost.add("D4,F4,A4", 31.2, 0.40)
    for bar in range(8, 16, 4):
        t_yunost.seek(S1 + bar * 4 + 2.0)
        t_yunost.add(["C5,E5", "E4,G4"][(bar - 8) // 4], 12.0, 0.44)
    t_yunost.seek(S4)
    t_yunost.add("F4,A4,B4", 47.2, 0.18)
    for bar in range(0, 12, 2):
        t_yunost.seek(S6 + bar * 4)
        t_yunost.add(["D4,F4", "G4,B4", "A4,C5", "C4,E4"][(bar // 2) % 4], 3.4, 0.52)
    t_yunost.seek(S6 + 48)
    t_yunost.add("D4,F4,A4", 22.0, 0.36)

    # ------------------------------------------------------------------
    # 5. FOUNDATION: ATLAS BASS (+ 5TH BOOSTBOX LPB-1) & TR-909 DRUMS (SILENT IN S2, S4, S5 & CODA)
    # ------------------------------------------------------------------
    t_bass = Lane()
    t_kit = Lane()

    for start, bars, roots in [
        (S1 + 32, 8, ["D1", "G1", "A1", "C2"]),
        (S3, 16, ["D1", "C2", "G1", "A1"]),
        (S6, 12, ["D1", "G1", "A1", "C2"]),
    ]:
        for bar in range(bars):
            b0 = start + bar * 4
            r = roots[(bar // 2) % 4]
            t_bass.seek(b0)
            t_bass.add(r, 1.5, 0.88)
            t_bass.seek(b0 + 2.0)
            t_bass.add(r, 1.25, 0.82)
            t_bass.seek(b0 + 3.5)
            t_bass.add(r, 0.40, 0.76)

    for start, bars in [(S1 + 32, 8), (S3, 16), (S6, 12)]:
        for bar in range(bars):
            b0 = start + bar * 4
            hits = (
                [
                    (0.0, "C2", 0.94), (0.25, "F#4", 0.54), (0.625, "C2", 0.72),
                    (1.0, "D3", 0.92), (1.375, "F#4", 0.56), (1.75, "C2", 0.80),
                    (2.125, "F#4", 0.58), (2.5, "C2", 0.88), (3.0, "D3", 0.94),
                    (3.375, "A4", 0.64), (3.75, "D3", 0.54),
                ]
                if start != S3
                else [
                    (0.0, "C2", 0.96), (0.375, "F#4", 0.50), (0.5, "F#4", 0.56),
                    (0.75, "C2", 0.74), (1.0, "D3", 0.94), (1.5, "F#4", 0.56),
                    (1.75, "D3", 0.48), (2.0, "C2", 0.92), (2.5, "F#4", 0.54),
                    (3.0, "D3", 0.96), (3.5, "A4", 0.64), (3.75, "D3", 0.52),
                ]
            )
            for off, p, v in hits:
                t_kit.seek(b0 + off)
                t_kit.add(p, 0.10, v)

    return {
        "meta": {
            "title": "D-Dorian Atlas Rondo — Bowed Lyres, Temple Reeds, Lo-Fi Tape & BBD Choruses",
            "artist": "chirpers",
            "album": "Demo Tape",
            "track": 1,
        },
        "about": (
            "Demo Tape t1 v24 (live z113 pin 6ae9031b): keeps t1's 6-movement 364-beat (208.4 s) "
            "D-Dorian Atlas Rondo (A-B-C-D-B'-A': 32-beat acoustic prelude into full Atlas band -> "
            "108 bpm 7/8 A Aeolian drumless chamber fugue -> 126 bpm 4/4 D Mixolydian scherzo -> "
            "76 bpm 3/4 unbroken F-Lydian sanctuary -> varied 7/8 B' -> grand finale) showcasing "
            "all 25 newly live z113 modes (bowedlyre-* x5, lofibox x5 with live wobble/age "
            "automation, chorusbox x5, boostbox x5, templereed x5 with live bite automation)."
        ),
        "event_stable": True,
        "tempo": [
            {"at": f"{S1}b", "bpm": 108, "meter": "4/4"},
            {"at": f"{S2}b", "bpm": 108, "meter": "7/8"},
            {"at": f"{S3}b", "bpm": 126, "meter": "4/4"},
            {"at": f"{S4}b", "bpm": 76,  "meter": "3/4"},
            {"at": f"{S5}b", "bpm": 108, "meter": "7/8"},
            {"at": f"{S6}b", "bpm": 108, "meter": "4/4"},
        ],
        "tracks": [
            # --- 1. LOFIBOX x4 + CHORUSBOX x4 + BOOSTBOX x4 ---
            {
                "name": "atlas-shallowwater-ce2-sho",
                "gain": "-5.2dB",
                "pan": -0.18,
                "auto": {"wob": {"points": pts_list([(32, 0.30), (56, 0.80), (288, 0.36), (344, 0.86)])}},
                "patch": {
                    "extends": "eguitar-strat",
                    "fx": [
                        "boostbox kind=superhardon boost=0.52 mid=0.56 treble=0.68 lowcut=0.26 spread=0.64 mix=0.86",
                        "chorusbox kind=ce2 rate=0.42 depth=0.64 tone=0.64 color=0.46 spread=0.80 mix=0.76",
                        {
                            "type": "lofibox", "kind": "shallowwater",
                            "wobble": {"value": 0.32, "mod": [{"src": "auto.wob", "amount": 0.50}]},
                            "age": 0.48, "tone": 0.70, "noise": 0.14, "spread": 0.72, "mix": 0.82,
                        },
                    ],
                },
                "score": t_g1.text(),
            },
            {
                "name": "atlas-genloss-dc2-fa1",
                "gain": "-5.6dB",
                "pan": 0.20,
                "patch": {
                    "extends": "eguitar-lespaul",
                    "fx": [
                        "boostbox kind=fa1 boost=0.48 mid=0.52 treble=0.66 lowcut=0.30 spread=0.66 mix=0.84",
                        "chorusbox kind=dc2 rate=0.38 depth=0.70 tone=0.66 color=0.44 spread=0.84 mix=0.78",
                        "lofibox kind=genloss wobble=0.54 age=0.50 tone=0.64 noise=0.14 spread=0.74 mix=0.80",
                    ],
                },
                "score": t_g2.text(),
            },
            {
                "name": "scherzo-warpedvinyl-smallclone-microamp",
                "gain": "-5.6dB",
                "pan": -0.22,
                "patch": {
                    "extends": "eguitar-tele",
                    "fx": [
                        "boostbox kind=microamp boost=0.50 mid=0.54 treble=0.64 lowcut=0.24 spread=0.64 mix=0.84",
                        "chorusbox kind=smallclone rate=0.46 depth=0.72 tone=0.62 color=0.48 spread=0.80 mix=0.76",
                        "lofibox kind=warpedvinyl wobble=0.58 age=0.46 tone=0.68 noise=0.12 spread=0.72 mix=0.80",
                    ],
                },
                "score": t_g3.text(),
            },
            {
                "name": "scherzo-deco-polychorus-ge7",
                "gain": "-5.2dB",
                "pan": 0.18,
                "auto": {"age": {"points": pts_list([(120, 0.34), (156, 0.82), (184, 0.52)])}},
                "patch": {
                    "extends": "eguitar-es335",
                    "fx": [
                        "boostbox kind=ge7 boost=0.54 mid=0.62 treble=0.60 lowcut=0.28 spread=0.62 mix=0.86",
                        "chorusbox kind=polychorus rate=0.50 depth=0.68 tone=0.64 color=0.52 spread=0.82 mix=0.74",
                        {
                            "type": "lofibox", "kind": "deco",
                            "wobble": 0.48,
                            "age": {"value": 0.36, "mod": [{"src": "auto.age", "amount": 0.46}]},
                            "tone": 0.72, "noise": 0.12, "spread": 0.74, "mix": 0.84,
                        },
                    ],
                },
                "score": t_g4.text(),
            },

            # --- 2. BOWEDLYRE x5 (REUSING LIBGUARD-CLEAN PATCHES + 5TH CHORUSBOX SCH-1) ---
            {"name": "fugue-bowedlyre-rebec", "gain": "-5.6dB", "pan": 0.20, "patch": {"extends": "bowedlyre-rebec"}, "score": t_rebec.text()},
            {
                "name": "sanctuary-bowedlyre-cretanlyra-sch1",
                "gain": "-5.6dB",
                "pan": -0.14,
                "patch": {
                    "extends": "bowedlyre-cretanlyra",
                    "fx": ["chorusbox kind=sch1 rate=0.40 depth=0.66 tone=0.68 color=0.46 spread=0.82 mix=0.76"],
                },
                "score": t_cretan.text(),
            },
            {"name": "atlas-bowedlyre-jouhikko", "gain": "-5.6dB", "pan": -0.16, "patch": {"extends": "bowedlyre-jouhikko"}, "score": t_jouhikko.text()},
            {"name": "scherzo-bowedlyre-crwth", "gain": "-4.8dB", "pan": 0.0, "patch": {"extends": "bowedlyre-crwth"}, "score": t_crwth.text()},
            {"name": "atlas-bowedlyre-talharpa", "gain": "-5.8dB", "pan": 0.20, "patch": {"extends": "bowedlyre-talharpa"}, "score": t_talharpa.text()},

            # --- 3. TEMPLEREED x5 (INLINE WITH LIVE BITE AUTOMATION) ---
            {
                "name": "scherzo-templereed-nadaswaram",
                "gain": "-6.0dB",
                "pan": -0.18,
                "auto": {"bt": {"points": pts_list([(120, 0.36), (156, 0.86), (184, 0.54)])}},
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "templereed",
                            "templereed": {
                                "kind": "nadaswaram", "bore": 0.72, "hall": 0.46, "spread": 0.70,
                                "breath": 0.44,
                                "bite": {"value": 0.38, "mod": [{"src": "auto.bt", "amount": 0.48}]},
                                "drone": 0.48,
                            },
                        }],
                        "amp": "a=10ms d=160ms s=0.86 r=140ms",
                    },
                },
                "score": t_nadas.text(),
            },
            {
                "name": "fugue-templereed-launeddas",
                "gain": "-5.8dB",
                "pan": -0.22,
                "patch": {"synth": {"layers": [{"type": "templereed", "templereed": {"kind": "launeddas", "bore": 0.70, "hall": 0.46, "spread": 0.74, "breath": 0.42, "bite": 0.58, "drone": 0.56}}], "amp": "a=10ms d=150ms s=0.86 r=130ms"}},
                "score": t_laune.text(),
            },
            {
                "name": "atlas-templereed-pungi",
                "gain": "-6.0dB",
                "pan": 0.24,
                "patch": {"synth": {"layers": [{"type": "templereed", "templereed": {"kind": "pungi", "bore": 0.74, "hall": 0.44, "spread": 0.68, "breath": 0.46, "bite": 0.56, "drone": 0.60}}], "amp": "a=10ms d=150ms s=0.84 r=130ms"}},
                "score": t_pungi.text(),
            },
            {
                "name": "fugue-templereed-taepyeongso",
                "gain": "-6.2dB",
                "pan": -0.20,
                "patch": {"synth": {"layers": [{"type": "templereed", "templereed": {"kind": "taepyeongso", "bore": 0.72, "hall": 0.48, "spread": 0.72, "breath": 0.48, "bite": 0.62, "drone": 0.40}}], "amp": "a=14ms d=180ms s=0.88 r=180ms"}},
                "score": t_taepy.text(),
            },
            {
                "name": "sanctuary-templereed-suling",
                "gain": "-5.8dB",
                "pan": 0.14,
                "patch": {"synth": {"layers": [{"type": "templereed", "templereed": {"kind": "suling", "bore": 0.68, "hall": 0.52, "spread": 0.72, "breath": 0.52, "bite": 0.44, "drone": 0.34}}], "amp": "a=18ms d=220ms s=0.88 r=220ms"}},
                "score": t_suling.text(),
            },

            # --- 4. PLUCK & SYNTH COLOR (ARCHIPELAGO x4 + YUNOST WITH 5TH LOFIBOX SP303) ---
            {"name": "atlas-archipelago-sasando", "gain": "-5.8dB", "pan": -0.26, "patch": {"synth": {"layers": [{"type": "archipelago", "archipelago": {"kind": "sasando", "sustain": 0.80, "hall": 0.48, "spread": 0.74, "pluck": 0.68, "body": 0.74, "shimmer": 0.72}}], "amp": "a=2ms d=200ms s=0.86 r=180ms"}}, "score": t_sasando.text()},
            {"name": "sanctuary-archipelago-kacapi", "gain": "-5.6dB", "pan": -0.18, "patch": {"synth": {"layers": [{"type": "archipelago", "archipelago": {"kind": "kacapi", "sustain": 0.82, "hall": 0.50, "spread": 0.72, "pluck": 0.62, "body": 0.76, "shimmer": 0.68}}], "amp": "a=3ms d=220ms s=0.88 r=200ms"}}, "score": t_kacapi.text()},
            {"name": "fugue-archipelago-hasapi", "gain": "-5.4dB", "pan": 0.16, "patch": {"synth": {"layers": [{"type": "archipelago", "archipelago": {"kind": "hasapi", "sustain": 0.72, "hall": 0.44, "spread": 0.68, "pluck": 0.70, "body": 0.70, "shimmer": 0.60}}], "amp": "a=2ms d=180ms s=0.84 r=160ms"}}, "score": t_hasapi.text()},
            {"name": "scherzo-archipelago-gambang", "gain": "-5.8dB", "pan": -0.22, "patch": {"synth": {"layers": [{"type": "archipelago", "archipelago": {"kind": "gambang", "sustain": 0.62, "hall": 0.44, "spread": 0.70, "pluck": 0.66, "body": 0.74, "shimmer": 0.58}}], "amp": "a=2ms d=150ms s=0.80 r=130ms"}}, "score": t_gambang.text()},
            {
                "name": "sanctuary-eastbloc-yunost-sp303",
                "gain": "-6.0dB",
                "pan": 0.14,
                "patch": {
                    "synth": {"layers": [{"type": "eastbloc", "eastbloc": {"kind": "yunost", "detune": 0.58, "sub": 0.34, "spread": 0.78, "cutoff": 0.68, "res": 0.36, "grit": 0.36}}], "amp": "a=24ms d=240ms s=0.88 r=240ms"},
                    "fx": ["lofibox kind=sp303 wobble=0.44 age=0.58 tone=0.68 noise=0.14 spread=0.76 mix=0.84"],
                },
                "score": t_yunost.text(),
            },

            # --- 5. FOUNDATION (5TH BOOSTBOX LPB-1 ON BASS + TR-909 KIT) ---
            {
                "name": "atlas-bass-lpb1",
                "gain": "-2.6dB",
                "pan": 0.0,
                "patch": {
                    "extends": "bassamp-svt",
                    "fx": ["boostbox kind=lpb1 boost=0.52 mid=0.50 treble=0.48 lowcut=0.12 spread=0.24 mix=0.84"],
                },
                "score": t_bass.text(),
            },
            {"name": "atlas-kit-tr909", "gain": "-2.4dB", "pan": 0.0, "patch": {"extends": "drumbox-tr909"}, "score": t_kit.text()},
        ],
        "master": {
            "gain": "0.0dB",
            "fx": [
                "gain gain=-3.0dB",
                "filter kind=hp cutoff=28Hz",
                "filter kind=lowshelf cutoff=280Hz gain=6.0dB",
                "filter kind=peak cutoff=2600Hz q=0.65 gain=-3.4dB",
                "filter kind=highshelf cutoff=5400Hz gain=-5.2dB",
                "limiter ceiling=-1.2dB",
            ],
        },
    }


def main() -> None:
    song = build_song()
    text = json.dumps(song, indent=2) + "\n"
    OUT.write_text(text)
    print(f"Wrote {OUT} ({len(text)} bytes, {END} beats, {len(song['tracks'])} tracks)")


if __name__ == "__main__":
    main()
