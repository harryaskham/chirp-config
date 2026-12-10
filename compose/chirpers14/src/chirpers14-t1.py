#!/usr/bin/env python3
"""Generate chirpers14-t1 v25 — D-Dorian Atlas Rondo (live z114 pin fe006e7a: folkharp, shimmerbox, silkroad, frameperc).

Keeps t1's 6-movement 364-beat (208.4 s) A - B - C - D - B' - A' D-Dorian Atlas Rondo form
(108 bpm 4/4 D Dorian with 32-beat acoustic prelude -> 108 bpm 7/8 A Aeolian drumless chamber
fugue -> 126 bpm 4/4 D Mixolydian scherzo -> 76 bpm 3/4 unbroken F-Lydian sanctuary -> 108 bpm
7/8 varied B' return -> 108 bpm 4/4 grand Atlas finale & 22-beat acoustic coda) while showcasing
ALL 20 newly live z114 modes:
  - `folkharp-*` x5 (`clarsach`, `paraguayan`, `konghou`, `saung`, `baroqueharp`)
  - All 5 inline `shimmerbox` cathedral shimmer pedals (`bigsky` live `shimmer`, `mercury7` live
    `decay`, `polara`, `slo`, `afterneath`)
  - All 5 inline `silkroad` strings (`santur` live `attack`, `kamancheh` live `ornament`, `rebab`,
    `tanbur`, `cumbus`)
  - All 5 inline `frameperc` drums (`ghatam`, `tombak`, `riq` live `jingle`, `kanjira` live `bend`,
    `pakhawaj`)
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
    # 1. SHIMMERBOX x4 ON ATLAS & SCHERZO GUITARS (5th afterneath on folkharp-saung)
    # ------------------------------------------------------------------
    t_g1 = Lane()  # S1 (from beat 32) & S6 Atlas theme lead (BigSky live shimmer)
    t_g2 = Lane()  # S1 & S6 warm bed + S4 unbroken F-Lydian sanctuary (Mercury7 live decay)
    t_g3 = Lane()  # S3 D-Mixolydian funky comp (Polara Halo)
    t_g4 = Lane()  # S3 scherzo lead + S6 coda lift (Slo Dark/Dream)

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
    t_g1.add("D4,A4", 22.0, 0.56)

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
    # 2. ALL 5 FOLKHARP PATCHES (clarsach, paraguayan, konghou, saung+afterneath, baroqueharp)
    # ------------------------------------------------------------------
    t_baroque = Lane()   # S2 & S5 7/8 chamber fugue treble gut harp
    t_saung = Lane()     # S4 unbroken F-Lydian sanctuary & S6 coda (+ 5th shimmerbox Afterneath)
    t_paraguay = Lane()  # S1 & S6 Atlas fingernail harp counter-melody
    t_konghou = Lane()   # S2, S3, S4 & S5 bass/baritone arched-bridge silk harp foundation
    t_clarsach = Lane()  # S1 32-beat prelude, S4 & S6 Celtic brass-wire open-fifth harp

    for rep in range(4):
        t_baroque.seek(S2 + rep * 14.0)
        for p, d in [
            ("A4", 2.0), ("C5", 1.5), ("D5", 2.0), ("C5", 1.5),
            ("E5", 2.0), ("D5", 1.5), ("C5", 1.5), ("A4", 2.0),
        ]:
            t_baroque.add(p, d, 0.70)
    for rep in range(4):
        t_baroque.seek(S5 + rep * 14.0)
        for p, d in [
            ("E5", 2.0), ("G5", 1.5), ("F5", 2.0), ("E5", 1.5),
            ("D5", 2.0), ("C5", 1.5), ("B4", 1.5), ("A4", 2.0),
        ]:
            t_baroque.add(p, d, 0.74)
    for bar in range(8, 15):
        t_baroque.seek(S6 + bar * 4)
        t_baroque.add(["A4", "B4", "C5", "D5", "E5", "C5", "D5"][bar - 8], 3.4, 0.74)

    t_saung.seek(S4)
    t_saung.add("F4,C5", 47.2, 0.20)
    for rep in range(4):
        t_saung.seek(S5 + rep * 14.0)
        for p, d in [
            ("E5", 2.0), ("G5", 1.5), ("F5", 2.0), ("E5", 1.5),
            ("D5", 2.0), ("C5", 1.5), ("B4", 1.5), ("A4", 2.0),
        ]:
            t_saung.add(p, d, 0.70)
    for bar in range(0, 12, 4):
        t_saung.seek(S6 + bar * 4 + 2.0)
        t_saung.add(["D4", "G4", "A4"][bar // 4], 12.5, 0.56)
    t_saung.seek(S6 + 48)
    t_saung.add("D4,A4", 22.0, 0.44)

    for start in (S1 + 32, S6):
        for bar in range(0, 12 if start == S6 else 8, 4):
            t_paraguay.seek(start + bar * 4 + 4.0)
            for p, d in [("A4", 1.5), ("B4", 1.5), ("C5", 2.0), ("A4", 1.5), ("G4", 1.5)]:
                t_paraguay.add(p, d, 0.72)
    t_paraguay.seek(S6 + 48)
    t_paraguay.add("D5", 22.0, 0.44)

    for bar in range(16):
        t_konghou.seek(S2 + bar * 3.5)
        t_konghou.add(["A1,E2", "F1,C2", "D2,A2", "E2,B2"][(bar // 2) % 4], 3.2, 0.68)
    for bar in range(16):
        b0 = S3 + bar * 4
        r = ["D2,A2", "C2,G2", "G2,D3", "A2,E3"][(bar // 2) % 4]
        t_konghou.seek(b0)
        t_konghou.add(r, 1.5, 0.78)
        t_konghou.seek(b0 + 2.0)
        t_konghou.add(r, 1.5, 0.74)
    t_konghou.seek(S4)
    t_konghou.add("F2,C3", 47.2, 0.18)
    for bar in range(0, 16, 2):
        t_konghou.seek(S5 + bar * 3.5)
        t_konghou.add(["A1,E2", "F1,C2", "D2,A2", "E2,B2"][(bar // 2) % 4], 6.4, 0.56)

    for bar in range(0, 8, 4):
        t_clarsach.seek(S1 + bar * 4)
        t_clarsach.add(["D3,A3,D4", "G3,D4,B4"][bar // 4], 15.5, 0.54)
    for bar in range(8, 16, 4):
        t_clarsach.seek(S1 + bar * 4)
        t_clarsach.add(["A3,E4,C5", "C3,G3,E4"][(bar - 8) // 4], 15.0, 0.56)
    t_clarsach.seek(S4)
    t_clarsach.add("F3,C4,G4", 47.2, 0.17)
    for bar in range(0, 12, 4):
        t_clarsach.seek(S6 + bar * 4)
        t_clarsach.add(["D3,A3,D4", "G3,D4,B4", "A3,E4,C5"][bar // 4], 14.5, 0.58)
    t_clarsach.seek(S6 + 48)
    t_clarsach.add("D3,A3,D4", 22.0, 0.46)

    # ------------------------------------------------------------------
    # 3. ALL 5 INLINE SILKROAD STRINGS (santur, kamancheh, rebab, tanbur, cumbus)
    # ------------------------------------------------------------------
    t_santur = Lane()     # S1 (from beat 32), S2 & S6 Persian hammered dulcimer sparkle (live attack)
    t_kamancheh = Lane()  # S3, S5 & S6 Azerbaijani bowed spike fiddle drive (live ornament)
    t_rebab = Lane()      # S1 prelude, S4 unbroken sanctuary & S6 coconut-shell bowed sigh
    t_tanbur = Lane()     # S2, S5 & S6 Kurdish/Persian sacred drone lute chords
    t_cumbus = Lane()     # S1 (from beat 32), S3 & S6 Turkish aluminum-resonator rhythmic hook

    for bar in range(8, 16):
        b0 = S1 + bar * 4
        sc = ["D4", "F4", "A4", "B4", "C5"]
        for k in range(4):
            t_santur.seek(b0 + k + 0.25)
            t_santur.add(sc[(bar + k * 2) % 5], 0.45, 0.66)
    for bar in range(16):
        b0 = S2 + bar * 3.5
        notes = ["A4", "C5", "E5", "G5", "E5", "D5", "C5"]
        for k in range(7):
            t_santur.seek(b0 + k * 0.5)
            t_santur.add(notes[(k + bar) % 7], 0.40, 0.66 if k in (0, 2, 4) else 0.54)
    for bar in range(12):
        b0 = S6 + bar * 4
        sc = ["D4", "F4", "A4", "B4", "C5"]
        for k in range(4):
            t_santur.seek(b0 + k + 0.25)
            t_santur.add(sc[(bar + k * 2) % 5], 0.45, 0.66)

    for bar in range(0, 16, 2):
        t_kamancheh.seek(S3 + bar * 4)
        t_kamancheh.add(["D4", "C4", "G4", "A4"][(bar // 2) % 4], 7.4, 0.62)
    for bar in range(16):
        b0 = S5 + bar * 3.5
        for off, p in [(0.0, "E5"), (1.0, "D5"), (2.0, "C5"), (3.0, "A4")]:
            t_kamancheh.seek(b0 + off)
            t_kamancheh.add(p, 0.45, 0.64)
    for bar in range(8, 12):
        t_kamancheh.seek(S6 + bar * 4)
        t_kamancheh.add(["D4", "F4", "G4", "A4"][bar - 8], 3.4, 0.68)

    t_rebab.seek(S1)
    t_rebab.add("F4", 31.2, 0.44)
    for bar in range(8, 16, 4):
        t_rebab.seek(S1 + bar * 4 + 2.0)
        t_rebab.add(["C5", "E4"][(bar - 8) // 4], 12.0, 0.46)
    t_rebab.seek(S4)
    t_rebab.add("F4", 47.2, 0.20)
    for bar in range(0, 12, 2):
        t_rebab.seek(S6 + bar * 4)
        t_rebab.add(["D4", "G4", "A4", "C5"][(bar // 2) % 4], 3.4, 0.52)
    t_rebab.seek(S6 + 48)
    t_rebab.add("D4", 22.0, 0.42)

    for start in (S2, S5):
        for bar in range(0, 16, 2):
            t_tanbur.seek(start + bar * 3.5)
            t_tanbur.add(am_ch[(bar // 2) % 4], 6.4, 0.54)
    for bar in range(0, 12, 4):
        t_tanbur.seek(S6 + bar * 4 + 2.0)
        t_tanbur.add(["F4,A4", "B4,D5", "C5,E5"][bar // 4], 12.0, 0.48)
    t_tanbur.seek(S6 + 48)
    t_tanbur.add("D4,F4,A4", 22.0, 0.42)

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
                t_cumbus.seek(b0 + off)
                t_cumbus.add(sc[(idx + bar) % 5], 0.35, 0.66)

    # ------------------------------------------------------------------
    # 4. ALL 5 INLINE FRAMEPERC DRUMS (ghatam, tombak, riq, kanjira, pakhawaj)
    #    (Silent in S1 prelude, S4 sanctuary, and S6 coda to preserve rondo dynamic contrast!)
    # ------------------------------------------------------------------
    t_ghatam = Lane()    # S3 scherzo & S5 7/8 terracotta clay pot syncopation
    t_tombak = Lane()    # S2 & S5 7/8 chamber goblet zarb pulse (soft chamber percussion!)
    t_riq = Lane()       # S1 (from beat 32), S3 & S6 brass zill shimmer (live jingle)
    t_kanjira = Lane()   # S3 scherzo & S6 finale elastic gumki palm pitch-dip (live bend)
    t_pakhawaj = Lane()  # S1 (from beat 32), S3 & S6 Dhrupad booming barrel anchors

    for bar in range(16):
        b0 = S3 + bar * 4
        for off, p in [(0.25, "A3"), (0.75, "D4"), (1.25, "F#3"), (1.75, "A3"), (2.25, "C4"), (2.75, "D4"), (3.25, "F#3"), (3.75, "C4")]:
            t_ghatam.seek(b0 + off)
            t_ghatam.add(p, 0.28, 0.66)
    for bar in range(16):
        b0 = S5 + bar * 3.5
        for off, p in [(0.25, "E4"), (1.25, "C4"), (2.25, "A3"), (3.0, "G3")]:
            t_ghatam.seek(b0 + off)
            t_ghatam.add(p, 0.30, 0.62)

    for bar in range(16):
        b0 = S2 + bar * 3.5
        for off, p in [(0.0, "A2"), (0.75, "E3"), (1.5, "A2"), (2.5, "C3")]:
            t_tombak.seek(b0 + off)
            t_tombak.add(p, 0.30, 0.56)
    for bar in range(16):
        b0 = S5 + bar * 3.5
        for off, p in [(0.0, "E3"), (0.75, "A2"), (1.75, "D3"), (2.75, "C3")]:
            t_tombak.seek(b0 + off)
            t_tombak.add(p, 0.32, 0.60)

    for start, bars in [(S1 + 32, 8), (S3, 16), (S6, 12)]:
        for bar in range(bars):
            b0 = start + bar * 4
            for off, p, v in [(0.25, "D4", 0.62), (1.5, "A4", 0.66), (2.75, "F4", 0.64), (3.75, "C5", 0.66)]:
                t_riq.seek(b0 + off)
                t_riq.add(p, 0.20, v)

    for start, bars in [(S3, 16), (S6, 12)]:
        for bar in range(bars):
            b0 = start + bar * 4
            for off, p, v in [(0.75, "D2", 0.72), (1.75, "A2", 0.68), (3.0, "D2", 0.74)]:
                t_kanjira.seek(b0 + off)
                t_kanjira.add(p, 0.34, v)

    for start, bars in [(S1 + 32, 8), (S3, 16), (S6, 12)]:
        for bar in range(bars):
            b0 = start + bar * 4
            t_pakhawaj.seek(b0)
            t_pakhawaj.add("D1", 0.85, 0.80)
            t_pakhawaj.seek(b0 + 2.0)
            t_pakhawaj.add("A1", 0.75, 0.74)

    # ------------------------------------------------------------------
    # 5. FOUNDATION: ATLAS BASS & TR-909 DRUMS (SILENT IN S1 PRELUDE, S2, S4, S5 & CODA)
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
            "title": "D-Dorian Atlas Rondo — Talking Drums, Dub Preamps, Sound-System FX, British Folk & Library Cuts",
            "artist": "chirpers",
            "album": "Demo Tape",
            "track": 1,
        },
        "about": (
            "Demo Tape t1 v29 (live z118 pin 37bb2832): keeps t1's 6-movement 364-beat (208.4 s) "
            "D-Dorian Atlas Rondo (A-B-C-D-B'-A') showcasing all 25 newly live z118 modes: "
            "talkdrum-* x5 patches (tama, dundun, sabar, shekere, caxixi), inline dubpre x5 "
            "(tubbyhp, rotaryiso, tubepre, ukstepper, shakascoop), inline soundsys x5 (dubchord, "
            "spacehorn, dubsiren, springslap, subdrop), inline librarycut x5 (noirstr, "
            "hauntedflute, crimevibes, occultorgan, fuzzbass), and inline britishfolk x5 "
            "(concertina, melodeon, dulcitone, hammerdulcimer, tinwhistle)."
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
            # --- 1. ALL 5 SOUNDSYS + ALL 5 INLINE DUBPRE HARDWARE PREAMPS (LAYERED ON GUITARS & SVT BASS) ---
            {
                "name": "atlas-dubchord-tubbyhp",
                "gain": "-5.2dB",
                "pan": -0.18,
                "auto": {"swp": {"points": pts_list([(0, 0.36), (72, 0.84), (160, 0.44), (264, 0.86), (340, 0.54)])}},
                "patch": {
                    "synth": {
                        "layers": [
                            {"type": "eguitar", "eguitar": {"kind": "strat", "pick": 0.66, "tone": 0.68, "sustain": 0.60, "spread": 0.60}},
                            {"type": "soundsys", "level": 0.34, "soundsys": {"kind": "dubchord", "tank": 0.56, "sustain": 0.54, "spread": 0.68, "sweep": {"value": 0.36, "mod": [{"src": "auto.swp", "amount": 0.46}]}, "rate": 0.48, "grit": 0.48}},
                        ],
                        "amp": "a=4ms d=180ms s=0.82 r=150ms",
                    },
                    "fx": [{
                        "type": "dubpre", "kind": "tubbyhp",
                        "sub": 0.64, "mid": 0.56, "high": 0.58, "drive": 0.46,
                        "sweep": 0.50, "spread": 0.64, "mix": 0.48,
                    }],
                },
                "score": t_g1.text(),
            },
            {
                "name": "atlas-spacehorn-rotaryiso",
                "gain": "-5.4dB",
                "pan": 0.20,
                "auto": {"dr": {"points": pts_list([(32, 0.36), (128, 0.80), (220, 0.44), (312, 0.82)])}},
                "patch": {
                    "synth": {
                        "layers": [
                            {"type": "eguitar", "eguitar": {"kind": "lespaul", "pick": 0.64, "tone": 0.64, "sustain": 0.66, "spread": 0.60}},
                            {"type": "soundsys", "level": 0.32, "soundsys": {"kind": "spacehorn", "tank": 0.54, "sustain": 0.54, "spread": 0.66, "sweep": 0.52, "rate": 0.46, "grit": 0.46}},
                        ],
                        "amp": "a=4ms d=180ms s=0.82 r=150ms",
                    },
                    "fx": [{
                        "type": "dubpre", "kind": "rotaryiso",
                        "sub": 0.60, "mid": 0.58, "high": 0.56,
                        "drive": {"value": 0.32, "mod": [{"src": "auto.dr", "amount": 0.40}]},
                        "sweep": 0.52, "spread": 0.64, "mix": 0.48,
                    }],
                },
                "score": t_g2.text(),
            },
            {
                "name": "scherzo-dubsiren-tubepre",
                "gain": "-5.6dB",
                "pan": -0.22,
                "patch": {
                    "synth": {
                        "layers": [
                            {"type": "eguitar", "eguitar": {"kind": "tele", "pick": 0.68, "tone": 0.66, "sustain": 0.58, "spread": 0.60}},
                            {"type": "soundsys", "level": 0.26, "soundsys": {"kind": "dubsiren", "tank": 0.52, "sustain": 0.50, "spread": 0.64, "sweep": 0.42, "rate": 0.42, "grit": 0.42}},
                        ],
                        "amp": "a=4ms d=170ms s=0.80 r=140ms",
                    },
                    "fx": ["dubpre kind=tubepre sub=0.62 mid=0.56 high=0.56 drive=0.46 sweep=0.52 spread=0.64 mix=0.48"],
                },
                "score": t_g3.text(),
            },
            {
                "name": "scherzo-springslap-ukstepper",
                "gain": "-5.4dB",
                "pan": 0.22,
                "patch": {
                    "synth": {
                        "layers": [
                            {"type": "eguitar", "eguitar": {"kind": "es335", "pick": 0.64, "tone": 0.64, "sustain": 0.66, "spread": 0.60}},
                            {"type": "soundsys", "level": 0.30, "soundsys": {"kind": "springslap", "tank": 0.54, "sustain": 0.52, "spread": 0.66, "sweep": 0.48, "rate": 0.46, "grit": 0.44}},
                        ],
                        "amp": "a=4ms d=170ms s=0.80 r=140ms",
                    },
                    "fx": ["dubpre kind=ukstepper sub=0.64 mid=0.56 high=0.58 drive=0.46 sweep=0.52 spread=0.64 mix=0.48"],
                },
                "score": t_g4.text(),
            },

            # --- 2. ALL 5 INLINE LIBRARYCUT SOHO LIBRARY-RECORD MODELS ---
            {"name": "fugue-librarycut-occultorgan", "gain": "-5.8dB", "pan": 0.20, "patch": {"synth": {"layers": [{"type": "librarycut", "librarycut": {"kind": "occultorgan", "room": 0.54, "chop": 0.28, "spread": 0.70, "dust": 0.24, "warp": 0.42, "bite": 0.60}}], "amp": "a=8ms d=180ms s=0.84 r=150ms"}}, "score": t_baroque.text()},
            {"name": "sanctuary-librarycut-fuzzbass", "gain": "-5.6dB", "pan": -0.14, "patch": {"synth": {"layers": [{"type": "librarycut", "librarycut": {"kind": "fuzzbass", "room": 0.48, "chop": 0.30, "spread": 0.60, "dust": 0.20, "warp": 0.34, "bite": 0.62}}], "amp": "a=4ms d=180ms s=0.82 r=150ms"}}, "score": t_saung.text()},
            {"name": "atlas-librarycut-hauntedflute", "gain": "-5.8dB", "pan": -0.16, "patch": {"synth": {"layers": [{"type": "librarycut", "librarycut": {"kind": "hauntedflute", "room": 0.56, "chop": 0.28, "spread": 0.70, "dust": 0.22, "warp": 0.42, "bite": 0.58}}], "amp": "a=14ms d=190ms s=0.84 r=160ms"}}, "score": t_paraguay.text()},
            {"name": "scherzo-librarycut-crimevibes", "gain": "-5.4dB", "pan": 0.0, "patch": {"synth": {"layers": [{"type": "librarycut", "librarycut": {"kind": "crimevibes", "room": 0.52, "chop": 0.30, "spread": 0.68, "dust": 0.22, "warp": 0.38, "bite": 0.62}}], "amp": "a=4ms d=180ms s=0.82 r=150ms"}}, "score": t_konghou.text()},
            {"name": "atlas-librarycut-noirstr", "gain": "-6.4dB", "pan": 0.20, "patch": {"synth": {"layers": [{"type": "librarycut", "librarycut": {"kind": "noirstr", "room": 0.54, "chop": 0.28, "spread": 0.70, "dust": 0.24, "warp": 0.40, "bite": 0.60}}], "amp": "a=12ms d=190ms s=0.84 r=160ms"}}, "score": t_clarsach.text()},

            # --- 3. ALL 5 INLINE BRITISHFOLK INSTRUMENTS (LIVE ARTIC, ORNAMENT & WOOD) ---
            {
                "name": "atlas-british-concertina",
                "gain": "-5.4dB",
                "pan": -0.20,
                "auto": {"art": {"points": pts_list([(0, 0.38), (96, 0.84), (216, 0.50), (324, 0.86)])}},
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "britishfolk",
                            "britishfolk": {
                                "kind": "concertina", "room": 0.54, "sustain": 0.74, "spread": 0.70,
                                "artic": {"value": 0.36, "mod": [{"src": "auto.art", "amount": 0.48}]},
                                "ornament": 0.44, "wood": 0.68,
                            },
                        }],
                        "amp": "a=10ms d=190ms s=0.84 r=160ms",
                    },
                },
                "score": t_santur.text(),
            },
            {
                "name": "scherzo-british-melodeon",
                "gain": "-5.6dB",
                "pan": 0.18,
                "auto": {"orn": {"points": pts_list([(32, 0.34), (160, 0.84), (264, 0.46), (340, 0.84)])}},
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "britishfolk",
                            "britishfolk": {
                                "kind": "melodeon", "room": 0.54, "sustain": 0.74, "spread": 0.70,
                                "artic": 0.64,
                                "ornament": {"value": 0.30, "mod": [{"src": "auto.orn", "amount": 0.50}]},
                                "wood": 0.68,
                            },
                        }],
                        "amp": "a=10ms d=190ms s=0.84 r=160ms",
                    },
                },
                "score": t_kamancheh.text(),
            },
            {"name": "sanctuary-british-dulcitone", "gain": "-5.6dB", "pan": -0.18, "patch": {"synth": {"layers": [{"type": "britishfolk", "britishfolk": {"kind": "dulcitone", "room": 0.56, "sustain": 0.76, "spread": 0.70, "artic": 0.64, "ornament": 0.40, "wood": 0.70}}], "amp": "a=4ms d=180ms s=0.82 r=150ms"}}, "score": t_rebab.text()},
            {
                "name": "fugue-british-hammerdulcimer",
                "gain": "-5.4dB",
                "pan": 0.20,
                "auto": {"wd": {"points": pts_list([(96, 0.36), (174, 0.84), (240, 0.46), (320, 0.82)])}},
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "britishfolk",
                            "britishfolk": {
                                "kind": "hammerdulcimer", "room": 0.56, "sustain": 0.76, "spread": 0.70,
                                "artic": 0.66, "ornament": 0.42,
                                "wood": {"value": 0.36, "mod": [{"src": "auto.wd", "amount": 0.48}]},
                            },
                        }],
                        "amp": "a=3ms d=180ms s=0.80 r=150ms",
                    },
                },
                "score": t_tanbur.text(),
            },
            {"name": "atlas-british-tinwhistle", "gain": "-5.6dB", "pan": -0.16, "patch": {"synth": {"layers": [{"type": "britishfolk", "britishfolk": {"kind": "tinwhistle", "room": 0.54, "sustain": 0.76, "spread": 0.68, "artic": 0.62, "ornament": 0.50, "wood": 0.64}}], "amp": "a=12ms d=180ms s=0.84 r=160ms"}}, "score": t_cumbus.text()},

            # --- 4. ALL 5 TALKDRUM PATCHES (LIVE SQUEEZE/STRIKE AUTOMATION) ---
            {
                "name": "scherzo-talkdrum-tama",
                "gain": "-5.8dB",
                "pan": -0.14,
                "auto": {"sq": {"points": pts_list([(0, 0.25), (96, 0.86), (174, 0.35), (282, 0.88)])}},
                "patch": {
                    "extends": "talkdrum-tama",
                    "synth": {
                        "layers": [{
                            "type": "talkdrum",
                            "talkdrum": {
                                "kind": "tama", "cavity": 0.68, "damp": 0.22, "spread": 0.68,
                                "squeeze": {"value": 0.24, "mod": [{"src": "auto.sq", "amount": 0.60}]},
                                "strike": 0.70, "rattle": 0.42,
                            },
                        }],
                        "amp": "a=2ms d=180ms s=0.74 r=140ms",
                    },
                },
                "score": t_ghatam.text(),
            },
            {"name": "fugue-talkdrum-dundun", "gain": "-5.8dB", "pan": 0.16, "patch": {"extends": "talkdrum-dundun"}, "score": t_tombak.text()},
            {
                "name": "atlas-talkdrum-sabar",
                "gain": "-6.0dB",
                "pan": -0.20,
                "auto": {"str": {"points": pts_list([(32, 0.34), (144, 0.86), (240, 0.42), (336, 0.86)])}},
                "patch": {
                    "extends": "talkdrum-sabar",
                    "synth": {
                        "layers": [{
                            "type": "talkdrum",
                            "talkdrum": {
                                "kind": "sabar", "cavity": 0.62, "damp": 0.20, "spread": 0.66,
                                "squeeze": 0.44,
                                "strike": {"value": 0.34, "mod": [{"src": "auto.str", "amount": 0.52}]},
                                "rattle": 0.36,
                            },
                        }],
                        "amp": "a=2ms d=180ms s=0.74 r=140ms",
                    },
                },
                "score": t_riq.text(),
            },
            {"name": "scherzo-talkdrum-shekere", "gain": "-7.8dB", "pan": 0.20, "patch": {"extends": "talkdrum-shekere"}, "score": t_kanjira.text()},
            {"name": "atlas-talkdrum-caxixi", "gain": "-7.8dB", "pan": 0.0, "patch": {"extends": "talkdrum-caxixi"}, "score": t_pakhawaj.text()},

            # --- 5. FOUNDATION: SVT BASS + SOUNDSYS SUBDROP + DUBPRE SHAKASCOOP + TR909 COMPEX ---
            {
                "name": "atlas-bass-subdrop-shakascoop",
                "gain": "-2.8dB",
                "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [
                            {"type": "ebass", "ebass": {"kind": "pbass", "attack": 0.58, "body": 0.62, "spread": 0.28, "tone": 0.56, "growl": 0.42, "mute": 0.18}},
                            {"type": "soundsys", "level": 0.34, "soundsys": {"kind": "subdrop", "tank": 0.54, "sustain": 0.54, "spread": 0.20, "sweep": 0.42, "rate": 0.36, "grit": 0.42}},
                        ],
                        "amp": "a=4ms d=180ms s=0.86 r=140ms",
                    },
                    "fx": ["dubpre kind=shakascoop sub=0.72 mid=0.52 high=0.54 drive=0.48 sweep=0.50 spread=0.30 mix=0.52", "dibox kind=reddi drive=0.64 body=0.74 air=0.52 pad=0.08 spread=0.40 mix=0.92"],
                },
                "score": t_bass.text(),
            },
            {"name": "atlas-kit-compex", "gain": "-2.4dB", "pan": 0.0, "patch": {"extends": "drumbox-tr909", "fx": ["limitbox kind=compex drive=0.70 release=0.42 tone=0.62 iron=0.74 spread=0.52 mix=0.84"]}, "score": t_kit.text()},
        ],
        "master": {
            "gain": "0.0dB",
            "fx": [
                "gain gain=-3.0dB",
                "filter kind=hp cutoff=28Hz",
                "filter kind=lowshelf cutoff=170Hz gain=6.2dB",
                "filter kind=peak cutoff=560Hz q=0.85 gain=-4.2dB",
                "filter kind=peak cutoff=2800Hz q=0.70 gain=1.6dB",
                "filter kind=highshelf cutoff=4500Hz gain=-7.2dB",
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
