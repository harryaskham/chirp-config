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

    zeze_4bar = [
        [(0.25, "D4", 0.45, 0.66), (1.0, "F4", 0.40, 0.62), (1.75, "A4", 0.50, 0.70), (2.75, "C5", 0.45, 0.68), (3.5, "B4", 0.35, 0.60)],
        [(0.0, "A4", 0.50, 0.68), (0.75, "G4", 0.40, 0.62), (1.5, "F4", 0.45, 0.64), (2.25, "A4", 0.50, 0.70), (3.25, "D5", 0.55, 0.72)],
        [(0.25, "C5", 0.45, 0.68), (1.25, "B4", 0.45, 0.64), (2.0, "A4", 0.40, 0.66), (2.5, "F4", 0.45, 0.62), (3.25, "G4", 0.50, 0.68)],
        [(0.0, "D5", 0.50, 0.72), (0.75, "C5", 0.40, 0.66), (1.5, "B4", 0.40, 0.64), (2.25, "A4", 0.55, 0.70), (3.0, "F4", 0.50, 0.66), (3.5, "E4", 0.40, 0.60)],
    ]
    for bar in range(8, 16):
        b0 = S1 + bar * 4
        for off, p, d, v in zeze_4bar[bar % 4]:
            t_santur.seek(b0 + off)
            t_santur.add(p, d, v)
    seprewa_78 = [
        [(0.0, "A4", 0.45, 0.70), (0.5, "C5", 0.35, 0.56), (1.0, "E5", 0.45, 0.68), (1.5, "G5", 0.40, 0.60), (2.0, "E5", 0.45, 0.68), (2.75, "D5", 0.24, 0.58), (3.0, "C5", 0.40, 0.62)],
        [(0.0, "G4", 0.45, 0.68), (0.75, "B4", 0.24, 0.58), (1.0, "D5", 0.45, 0.68), (1.75, "F5", 0.40, 0.62), (2.25, "E5", 0.40, 0.64), (2.75, "C5", 0.24, 0.56), (3.0, "A4", 0.42, 0.64)],
        [(0.0, "A4", 0.42, 0.70), (0.5, "D5", 0.40, 0.62), (1.0, "F5", 0.45, 0.70), (1.5, "E5", 0.35, 0.58), (2.0, "C5", 0.45, 0.66), (2.5, "D5", 0.40, 0.62), (3.0, "E5", 0.42, 0.66)],
        [(0.0, "G5", 0.45, 0.72), (0.5, "E5", 0.38, 0.60), (1.0, "D5", 0.42, 0.68), (1.5, "C5", 0.38, 0.60), (2.0, "A4", 0.45, 0.66), (2.5, "B4", 0.35, 0.58), (3.0, "C5", 0.42, 0.64)],
    ]
    for bar in range(16):
        b0 = S2 + bar * 3.5
        for off, p, d, v in seprewa_78[bar % 4]:
            t_santur.seek(b0 + off)
            t_santur.add(p, d, v)
    for bar in range(12):
        b0 = S6 + bar * 4
        for off, p, d, v in zeze_4bar[bar % 4]:
            t_santur.seek(b0 + off)
            t_santur.add(p, d, v)

    frisc_s3 = [
        [(0.0, "D5", 1.25, 0.68), (1.5, "E5", 0.45, 0.64), (2.0, "F#5", 1.50, 0.72), (3.75, "E5", 0.45, 0.62), (4.5, "D5", 2.5, 0.66)],
        [(0.0, "C5", 1.50, 0.66), (1.75, "D5", 0.45, 0.64), (2.5, "E5", 1.25, 0.70), (4.0, "D5", 0.75, 0.64), (5.0, "C5", 2.2, 0.66)],
        [(0.0, "G4", 1.25, 0.66), (1.5, "A4", 0.50, 0.64), (2.25, "B4", 1.25, 0.70), (3.75, "D5", 1.50, 0.72), (5.5, "B4", 1.8, 0.64)],
        [(0.0, "A4", 1.00, 0.68), (1.25, "C5", 0.50, 0.66), (2.0, "D5", 1.50, 0.72), (3.75, "E5", 0.75, 0.70), (4.75, "A4", 2.4, 0.66)],
    ]
    for bar in range(0, 16, 2):
        b0 = S3 + bar * 4
        for off, p, d, v in frisc_s3[(bar // 2) % 4]:
            t_kamancheh.seek(b0 + off)
            t_kamancheh.add(p, d, v)
    s5_kam_phrases = [
        [(0.0, "E5", 0.55, 0.66), (1.0, "D5", 0.50, 0.62), (2.0, "C5", 0.55, 0.64), (3.0, "A4", 0.45, 0.60)],
        [(0.0, "G5", 0.50, 0.68), (0.75, "E5", 0.45, 0.62), (1.5, "D5", 0.55, 0.64), (2.5, "C5", 0.60, 0.66)],
        [(0.0, "A4", 0.60, 0.62), (1.0, "C5", 0.50, 0.65), (1.75, "D5", 0.45, 0.66), (2.5, "E5", 0.50, 0.68), (3.0, "F5", 0.45, 0.64)],
        [(0.0, "E5", 0.45, 0.68), (0.5, "D5", 0.45, 0.64), (1.5, "B4", 0.55, 0.62), (2.25, "C5", 0.45, 0.64), (2.75, "A4", 0.65, 0.68)],
    ]
    for bar in range(16):
        b0 = S5 + bar * 3.5
        for off, p, d, v in s5_kam_phrases[bar % 4]:
            t_kamancheh.seek(b0 + off)
            t_kamancheh.add(p, d, v)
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

    cana_s3 = [
        [(0.0, 0, 0.38, 0.68), (0.5, 2, 0.34, 0.62), (1.25, 3, 0.38, 0.66), (2.0, 4, 0.40, 0.70), (2.75, 2, 0.34, 0.62), (3.25, 1, 0.36, 0.64)],
        [(0.25, 1, 0.36, 0.64), (1.0, 3, 0.40, 0.68), (1.5, 4, 0.34, 0.64), (2.25, 2, 0.38, 0.66), (3.0, 0, 0.40, 0.68), (3.5, 3, 0.34, 0.62)],
        [(0.0, 2, 0.40, 0.68), (0.75, 4, 0.36, 0.66), (1.5, 3, 0.38, 0.68), (2.0, 1, 0.34, 0.62), (2.5, 2, 0.38, 0.66), (3.25, 4, 0.36, 0.66)],
        [(0.0, 3, 0.36, 0.66), (0.5, 4, 0.38, 0.70), (1.25, 2, 0.36, 0.64), (1.75, 1, 0.34, 0.62), (2.5, 0, 0.40, 0.68), (3.25, 2, 0.38, 0.64)],
    ]
    cana_44 = [
        [(0.0, 0, 0.42, 0.66), (0.75, 2, 0.38, 0.64), (1.5, 1, 0.36, 0.62), (2.25, 3, 0.42, 0.68), (3.25, 4, 0.38, 0.64)],
        [(0.25, 2, 0.38, 0.64), (1.0, 3, 0.42, 0.68), (1.75, 4, 0.38, 0.66), (2.5, 2, 0.40, 0.64), (3.25, 1, 0.38, 0.62)],
        [(0.0, 1, 0.40, 0.66), (0.75, 3, 0.40, 0.68), (1.5, 4, 0.38, 0.66), (2.25, 2, 0.38, 0.64), (3.0, 0, 0.42, 0.66)],
        [(0.0, 3, 0.40, 0.68), (0.75, 4, 0.38, 0.66), (1.75, 2, 0.40, 0.64), (2.5, 1, 0.38, 0.64), (3.25, 3, 0.40, 0.68)],
    ]
    for start, bars in [(S1 + 32, 8), (S3, 16), (S6, 12)]:
        for bar in range(bars):
            b0 = start + bar * 4
            sc = ["D3", "F3", "G3", "A3", "C4"] if start != S3 else ["D3", "F#3", "G3", "A3", "C4"]
            pat = cana_s3[bar % 4] if start == S3 else cana_44[bar % 4]
            for off, idx, d, v in pat:
                t_cumbus.seek(b0 + off)
                t_cumbus.add(sc[(idx + (bar // 2)) % 5], d, v)

    # ------------------------------------------------------------------
    # 4. ALL 5 INLINE FRAMEPERC DRUMS (ghatam, tombak, riq, kanjira, pakhawaj)
    #    (Silent in S1 prelude, S4 sanctuary, and S6 coda to preserve rondo dynamic contrast!)
    # ------------------------------------------------------------------
    t_ghatam = Lane()    # S3 scherzo & S5 7/8 terracotta clay pot syncopation
    t_tombak = Lane()    # S2 & S5 7/8 chamber goblet zarb pulse (soft chamber percussion!)
    t_riq = Lane()       # S1 (from beat 32), S3 & S6 brass zill shimmer (live jingle)
    t_kanjira = Lane()   # S3 scherzo & S6 finale elastic gumki palm pitch-dip (live bend)
    t_pakhawaj = Lane()  # S1 (from beat 32), S3 & S6 Dhrupad booming barrel anchors

    ghat_s3 = [
        [(0.25, "A3", 0.66), (0.75, "D4", 0.68), (1.5, "F#3", 0.64), (2.25, "C4", 0.66), (3.25, "F#3", 0.64)],
        [(0.25, "A3", 0.64), (1.0, "D4", 0.70), (1.75, "A3", 0.66), (2.5, "C4", 0.68), (3.0, "D4", 0.64), (3.75, "C4", 0.68)],
        [(0.0, "F#3", 0.68), (0.75, "C4", 0.64), (1.25, "D4", 0.68), (2.0, "A3", 0.66), (2.75, "D4", 0.68), (3.5, "A3", 0.64)],
        [(0.25, "A3", 0.66), (0.75, "D4", 0.68), (1.25, "F#3", 0.66), (1.75, "A3", 0.68), (2.25, "C4", 0.70), (2.75, "D4", 0.72), (3.25, "F#3", 0.68), (3.75, "C4", 0.72)],
    ]
    for bar in range(16):
        b0 = S3 + bar * 4
        for off, p, v in ghat_s3[bar % 4]:
            t_ghatam.seek(b0 + off)
            t_ghatam.add(p, 0.22, v)
    ghat_s5 = [
        [(0.25, "E4", 0.64), (1.25, "C4", 0.62), (2.25, "A3", 0.64), (3.0, "G3", 0.60)],
        [(0.0, "A3", 0.64), (0.75, "E4", 0.66), (1.75, "D4", 0.62), (2.75, "C4", 0.64)],
        [(0.25, "C4", 0.62), (1.0, "E4", 0.66), (2.0, "A3", 0.64), (2.5, "G3", 0.62), (3.0, "A3", 0.66)],
        [(0.25, "E4", 0.68), (0.75, "D4", 0.64), (1.5, "C4", 0.66), (2.25, "A3", 0.66), (3.0, "G3", 0.68)],
    ]
    for bar in range(16):
        b0 = S5 + bar * 3.5
        for off, p, v in ghat_s5[bar % 4]:
            t_ghatam.seek(b0 + off)
            t_ghatam.add(p, 0.30, v)

    tomb_s2 = [
        [(0.0, "A2", 0.58), (0.75, "E3", 0.54), (1.5, "A2", 0.56), (2.5, "C3", 0.56)],
        [(0.0, "A2", 0.56), (1.0, "E3", 0.58), (1.75, "C3", 0.54), (2.75, "E3", 0.58)],
        [(0.0, "E3", 0.58), (0.75, "A2", 0.56), (1.5, "D3", 0.58), (2.25, "C3", 0.54), (3.0, "A2", 0.56)],
        [(0.0, "A2", 0.60), (0.5, "C3", 0.54), (1.25, "E3", 0.58), (2.0, "A2", 0.58), (2.75, "D3", 0.60)],
    ]
    for bar in range(16):
        b0 = S2 + bar * 3.5
        for off, p, v in tomb_s2[bar % 4]:
            t_tombak.seek(b0 + off)
            t_tombak.add(p, 0.30, v)
    tomb_s5 = [
        [(0.0, "E3", 0.60), (0.75, "A2", 0.58), (1.75, "D3", 0.60), (2.75, "C3", 0.58)],
        [(0.0, "A2", 0.60), (1.0, "D3", 0.62), (1.5, "E3", 0.58), (2.5, "A2", 0.60)],
        [(0.0, "E3", 0.62), (0.75, "C3", 0.58), (1.5, "A2", 0.60), (2.25, "D3", 0.62), (3.0, "E3", 0.58)],
        [(0.0, "A2", 0.64), (0.5, "E3", 0.60), (1.25, "D3", 0.62), (2.0, "C3", 0.60), (2.75, "A2", 0.64)],
    ]
    for bar in range(16):
        b0 = S5 + bar * 3.5
        for off, p, v in tomb_s5[bar % 4]:
            t_tombak.seek(b0 + off)
            t_tombak.add(p, 0.32, v)

    riq_pats = [
        [(0.25, "D4", 0.62), (1.5, "A4", 0.66), (2.75, "F4", 0.64), (3.75, "C5", 0.66)],
        [(0.5, "F4", 0.64), (1.25, "A4", 0.66), (2.25, "D4", 0.62), (3.5, "C5", 0.68)],
        [(0.25, "D4", 0.64), (1.0, "F4", 0.62), (1.75, "A4", 0.68), (2.75, "C5", 0.66), (3.5, "F4", 0.64)],
        [(0.0, "A4", 0.66), (0.75, "D4", 0.64), (1.5, "F4", 0.66), (2.25, "A4", 0.68), (3.0, "C5", 0.70), (3.75, "D4", 0.68)],
    ]
    for si, (start, bars) in enumerate([(S1 + 32, 8), (S3, 16), (S6, 12)]):
        for bar in range(bars):
            b0 = start + bar * 4
            for off, p, v in riq_pats[(bar + si) % 4]:
                t_riq.seek(b0 + off)
                t_riq.add(p, 0.18, v)

    kanj_pats = [
        [(0.75, "D2", 0.72), (1.75, "A2", 0.68), (3.0, "D2", 0.74)],
        [(0.5, "G2", 0.70), (1.5, "D2", 0.74), (2.75, "A2", 0.70), (3.5, "C2", 0.68)],
        [(0.75, "D2", 0.74), (2.0, "C2", 0.70), (2.5, "A2", 0.68), (3.25, "D2", 0.74)],
        [(0.25, "A2", 0.70), (1.25, "D2", 0.74), (2.25, "G2", 0.72), (3.0, "A2", 0.72), (3.75, "D2", 0.76)],
    ]
    for si, (start, bars) in enumerate([(S3, 16), (S6, 12)]):
        for bar in range(bars):
            b0 = start + bar * 4
            for off, p, v in kanj_pats[(bar + si) % 4]:
                t_kanjira.seek(b0 + off)
                t_kanjira.add(p, 0.34, v)

    anchor_pats = [
        [(0.0, "D1", 0.85, 0.80), (2.0, "A1", 0.75, 0.74)],
        [(0.0, "D1", 0.75, 0.78), (1.5, "G1", 0.60, 0.68), (2.5, "A1", 0.75, 0.74)],
        [(0.0, "D1", 0.85, 0.82), (2.0, "C2", 0.70, 0.72), (3.25, "A1", 0.55, 0.70)],
        [(0.0, "G1", 0.75, 0.78), (1.75, "A1", 0.65, 0.74), (2.75, "C2", 0.55, 0.72), (3.5, "D1", 0.40, 0.78)],
    ]
    for si, (start, bars) in enumerate([(S1 + 32, 8), (S3, 16), (S6, 12)]):
        for bar in range(bars):
            b0 = start + bar * 4
            for off, p, d, v in anchor_pats[(bar + si) % 4]:
                t_pakhawaj.seek(b0 + off)
                t_pakhawaj.add(p, d, v)

    # ------------------------------------------------------------------
    # 5. FOUNDATION: EVOLVING 4-BAR ATLAS BASS & TR-909 DRUMS
    # ------------------------------------------------------------------
    t_bass = Lane()
    t_kit = Lane()

    hi_map = {"D1": "D2", "G1": "G2", "A1": "A2", "C2": "C3"}
    pass_map = {"D1": "F1", "G1": "A1", "A1": "C2", "C2": "A1"}
    for si, (start, bars, roots) in enumerate([
        (S1 + 32, 8, ["D1", "G1", "A1", "C2"]),
        (S3, 16, ["D1", "C2", "G1", "A1"]),
        (S6, 12, ["D1", "G1", "A1", "C2"]),
    ]):
        for bar in range(bars):
            b0 = start + bar * 4
            r = roots[(bar // 2) % 4]
            rh = hi_map[r]
            rp = pass_map[r]
            m = (bar + si) % 4
            if m == 0:
                notes = [(0.0, r, 1.5, 0.88), (2.0, r, 1.25, 0.82), (3.5, rp, 0.40, 0.76)]
            elif m == 1:
                notes = [(0.0, r, 1.0, 0.88), (1.5, rp, 0.85, 0.80), (2.5, r, 0.90, 0.84), (3.5, rh, 0.40, 0.78)]
            elif m == 2:
                notes = [(0.0, r, 1.25, 0.90), (1.75, rh, 0.75, 0.80), (2.75, r, 0.80, 0.84)]
            else:
                notes = [(0.0, r, 0.90, 0.90), (1.25, rp, 0.65, 0.82), (2.25, rh, 0.65, 0.84), (3.25, rp, 0.60, 0.80)]
            for off, p, d, v in notes:
                t_bass.seek(b0 + off)
                t_bass.add(p, d, v)

    atlas_kit = [
        [(0.0, "C2", 0.94), (0.25, "F#4", 0.54), (0.625, "C2", 0.72), (1.0, "D3", 0.92), (1.375, "F#4", 0.56), (1.75, "C2", 0.80), (2.125, "F#4", 0.58), (2.5, "C2", 0.88), (3.0, "D3", 0.94), (3.375, "A4", 0.64), (3.75, "D3", 0.54)],
        [(0.0, "C2", 0.94), (0.50, "F#4", 0.52), (1.0, "D3", 0.92), (1.25, "D3", 0.44), (1.625, "C2", 0.82), (2.0, "F#4", 0.54), (2.5, "C2", 0.88), (2.875, "A4", 0.62), (3.0, "D3", 0.94), (3.5, "F#4", 0.56), (3.75, "C2", 0.76)],
        [(0.0, "C2,F#4", 0.96), (0.375, "F#4", 0.50), (0.75, "C2", 0.78), (1.0, "D3", 0.92), (1.5, "A4", 0.60), (2.0, "C2", 0.90), (2.375, "F#4", 0.54), (2.75, "D3", 0.50), (3.0, "D3", 0.94), (3.375, "F#4", 0.52), (3.75, "A4", 0.66)],
        [(0.0, "C2", 0.96), (0.25, "F#4", 0.52), (0.75, "D3", 0.48), (1.0, "D3", 0.94), (1.5, "C2", 0.82), (2.0, "C2,A4", 0.90), (2.5, "D3", 0.64), (2.875, "C2", 0.80), (3.0, "D3", 0.96), (3.375, "D3", 0.76), (3.625, "D3", 0.80), (3.875, "A4", 0.70)],
    ]
    scherzo_kit = [
        [(0.0, "C2", 0.96), (0.375, "F#4", 0.50), (0.5, "F#4", 0.56), (0.75, "C2", 0.74), (1.0, "D3", 0.94), (1.5, "F#4", 0.56), (1.75, "D3", 0.48), (2.0, "C2", 0.92), (2.5, "F#4", 0.54), (3.0, "D3", 0.96), (3.5, "A4", 0.64), (3.75, "D3", 0.52)],
        [(0.0, "C2", 0.96), (0.5, "A4", 0.58), (0.875, "C2", 0.76), (1.0, "D3", 0.94), (1.375, "F#4", 0.54), (1.75, "C2", 0.82), (2.25, "D3", 0.52), (2.5, "C2", 0.90), (3.0, "D3", 0.96), (3.375, "F#4", 0.54), (3.75, "C2", 0.78)],
        [(0.0, "C2,F#4", 0.98), (0.375, "C2", 0.72), (0.75, "F#4", 0.52), (1.0, "D3", 0.94), (1.5, "D3", 0.50), (1.875, "C2", 0.80), (2.25, "A4", 0.62), (2.625, "C2", 0.88), (3.0, "D3", 0.96), (3.5, "F#4", 0.56), (3.75, "A4", 0.66)],
        [(0.0, "C2", 0.96), (0.375, "D3", 0.48), (0.75, "C2", 0.80), (1.0, "D3", 0.96), (1.375, "F#4", 0.54), (1.75, "C2", 0.84), (2.0, "C2", 0.92), (2.5, "D3", 0.68), (2.875, "D3", 0.72), (3.0, "D3", 0.98), (3.375, "D3", 0.78), (3.75, "A4", 0.72)],
    ]
    for si, (start, bars) in enumerate([(S1 + 32, 8), (S3, 16), (S6, 12)]):
        bank = scherzo_kit if start == S3 else atlas_kit
        for bar in range(bars):
            b0 = start + bar * 4
            for off, p, v in bank[(bar + si) % 4]:
                t_kit.seek(b0 + off)
                t_kit.add(p, 0.10, v)

    return {
        "meta": {
            "title": "D-Dorian Atlas — Mapuche, Cumbia, Palmwine & Forro",
            "artist": "chirpers",
            "album": "Demo Tape",
            "track": 1,
        },
        "about": (
            "Demo Tape t1 v39 (live z124 pin 64679dba): wires all 20/20 live z124 library patches (mapuche-* x5, cumbia-* x5, palmwine-* x5, forro-* x5 via extends) + upgrades S2 7/8 palmwine-seprewa and S1/S3/S6 cumbia-canademillo to evolving 4-bar call-and-response phrasing; showcases all 20/20 newly live z124 modes across all four "
            "freshly landed engines — deploying all 5 mapuche-* library patches (trutruka, kultrun, pifilka, erke, kaskawilla) "
            "plus cumbia (tambora, alegre, gaitahembra, canademillo, guache), palmwine (gome, atumpan, seprewa, algaita, axatse), "
            "and forro (zabumba, sanfona, rabeca, pifano, triangulo) with musical non-max defaults and live expressive automation; "
            "six-section D-Dorian rondo-atlas (104/126/71 bpm, 4/4, 7/8 & 3/4)."
        ),
        "event_stable": True,
        "tempo": [
            {"at": f"{S1}b", "bpm": 104, "meter": "4/4"},
            {"at": f"{S2}b", "bpm": 104, "meter": "7/8"},
            {"at": f"{S3}b", "bpm": 126, "meter": "4/4"},
            {"at": f"{S4}b", "bpm": 71,  "meter": "3/4"},
            {"at": f"{S5}b", "bpm": 104, "meter": "7/8"},
            {"at": f"{S6}b", "bpm": 104, "meter": "4/4"},
        ],
        "tracks": [
            {
                "name": "atlas-mapuche-trutruka",
                "gain": "-5.6dB",
                "pan": -0.22,
                "auto": {"sw": {"points": pts_list([(0, 0.56), (96, 0.56), (170, 0.42), (272, 0.84), (364, 0.54)])}},
                "patch": {
                    "extends": "mapuche-trutruka",
                    "synth": {
                        "layers": [{
                            "type": "mapuche",
                            "mapuche": {"kind": "trutruka", "breath": {"value": 0.52, "mod": [{"src": "auto.sw", "amount": 0.24}]}, "tremor": 0.46, "grit": 0.48, "andes": 0.58, "sustain": 0.74, "spread": 0.62},
                        }],
                        "amp": "a=12ms d=180ms s=0.84 r=170ms",
                    },
                },
                "score": t_g1.text(),
            },
            {
                "name": "atlas-forro-sanfona",
                "gain": "-5.6dB",
                "pan": 0.22,
                "auto": {"sw": {"points": pts_list([(0, 0.46), (104, 0.52), (186, 0.36), (272, 0.82), (364, 0.50)])}},
                "patch": {
                    "extends": "forro-sanfona",
                    "synth": {
                        "layers": [{
                            "type": "forro",
                            "forro": {"kind": "sanfona", "baiao": {"value": 0.52, "mod": [{"src": "auto.sw", "amount": 0.24}]}, "bite": 0.56, "cedar": 0.58, "sertao": 0.56, "sustain": 0.72, "spread": 0.62},
                        }],
                        "amp": "a=10ms d=180ms s=0.84 r=170ms",
                    },
                },
                "score": t_g2.text(),
            },
            {
                "name": "scherzo-forro-rabeca-cumbia-gaita",
                "gain": "-6.2dB",
                "pan": -0.18,
                "patch": {
                    "extends": "forro-rabeca",
                    "synth": {
                        "layers": [
                            {"type": "forro", "level": 0.70, "forro": {"kind": "rabeca", "baiao": 0.60, "bite": 0.56, "cedar": 0.58, "sertao": 0.54, "sustain": 0.70, "spread": 0.60}},
                            {"type": "cumbia", "level": 0.54, "cumbia": {"kind": "gaitahembra", "cadence": 0.60, "bite": 0.54, "cedar": 0.58, "plaza": 0.56, "sustain": 0.72, "spread": 0.60}},
                        ],
                        "amp": "a=6ms d=170ms s=0.82 r=160ms",
                    },
                },
                "score": t_g3.text(),
            },
            {
                "name": "scherzo-palmwine-seprewa-algaita",
                "gain": "-6.0dB",
                "pan": 0.18,
                "patch": {
                    "extends": "palmwine-seprewa",
                    "synth": {
                        "layers": [
                            {"type": "palmwine", "level": 0.70, "palmwine": {"kind": "seprewa", "lilt": 0.62, "bite": 0.56, "mahogany": 0.60, "verandah": 0.56, "sustain": 0.72, "spread": 0.62}},
                            {"type": "palmwine", "level": 0.50, "palmwine": {"kind": "algaita", "lilt": 0.58, "bite": 0.54, "mahogany": 0.56, "verandah": 0.56, "sustain": 0.72, "spread": 0.60}},
                        ],
                        "amp": "a=8ms d=180ms s=0.84 r=160ms",
                    },
                },
                "score": t_g4.text(),
            },
            {
                "name": "fugue-forro-pifano",
                "gain": "-7.2dB",
                "pan": 0.16,
                "auto": {"dr": {"points": pts_list([(0, 0.54), (96, 0.54), (170, 0.38), (272, 0.84), (364, 0.48)])}},
                "patch": {
                    "extends": "forro-pifano",
                    "synth": {
                        "layers": [{
                            "type": "forro",
                            "forro": {"kind": "pifano", "baiao": {"value": 0.50, "mod": [{"src": "auto.dr", "amount": 0.24}]}, "bite": 0.54, "cedar": 0.56, "sertao": 0.56, "sustain": 0.70, "spread": 0.60},
                        }],
                        "amp": "a=8ms d=170ms s=0.82 r=160ms",
                    },
                },
                "score": t_baroque.text(),
            },
            {
                "name": "sanctuary-mapuche-erke",
                "gain": "-5.6dB",
                "pan": -0.14,
                "auto": {"bw": {"points": pts_list([(0, 0.35), (170, 0.84), (272, 0.60), (364, 0.44)])}},
                "patch": {
                    "extends": "mapuche-erke",
                    "synth": {
                        "layers": [{
                            "type": "mapuche",
                            "mapuche": {"kind": "erke", "breath": {"value": 0.52, "mod": [{"src": "auto.bw", "amount": 0.22}]}, "tremor": 0.46, "grit": 0.44, "andes": 0.58, "sustain": 0.70, "spread": 0.56},
                        }],
                        "amp": "a=14ms d=180ms s=0.84 r=170ms",
                    },
                },
                "score": t_saung.text(),
            },
            {
                "name": "atlas-palmwine-gome",
                "gain": "-5.8dB",
                "pan": -0.16,
                "patch": {
                    "extends": "palmwine-gome",
                    "synth": {
                        "layers": [{"type": "palmwine", "palmwine": {"kind": "gome", "lilt": 0.60, "bite": 0.56, "mahogany": 0.60, "verandah": 0.54, "sustain": 0.66, "spread": 0.58}}],
                        "amp": "a=3ms d=150ms s=0.76 r=140ms",
                    },
                },
                "score": t_paraguay.text(),
            },
            {
                "name": "scherzo-cumbia-gaitahembra-chords",
                "gain": "-6.0dB",
                "pan": 0.0,
                "patch": {
                    "extends": "cumbia-gaitahembra",
                    "synth": {
                        "layers": [{"type": "cumbia", "cumbia": {"kind": "gaitahembra", "cadence": 0.56, "bite": 0.48, "cedar": 0.60, "plaza": 0.56, "sustain": 0.74, "spread": 0.60}}],
                        "amp": "a=8ms d=170ms s=0.82 r=160ms",
                    },
                },
                "score": t_konghou.text(),
            },
            {
                "name": "atlas-forro-sanfona-pads",
                "gain": "-7.6dB",
                "pan": 0.20,
                "patch": {
                    "extends": "forro-sanfona",
                    "synth": {
                        "layers": [{"type": "forro", "forro": {"kind": "sanfona", "baiao": 0.54, "bite": 0.46, "cedar": 0.62, "sertao": 0.56, "sustain": 0.74, "spread": 0.60}}],
                        "amp": "a=10ms d=180ms s=0.84 r=170ms",
                    },
                },
                "score": t_clarsach.text(),
            },
            {
                "name": "atlas-palmwine-seprewa",
                "gain": "-5.6dB",
                "pan": -0.18,
                "auto": {"dr": {"points": pts_list([(0, 0.30), (140, 0.85), (272, 0.85), (364, 0.45)])}},
                "patch": {
                    "extends": "palmwine-seprewa",
                    "synth": {
                        "layers": [{
                            "type": "palmwine",
                            "palmwine": {"kind": "seprewa", "lilt": {"value": 0.50, "mod": [{"src": "auto.dr", "amount": 0.24}]}, "bite": 0.58, "mahogany": 0.60, "verandah": 0.56, "sustain": 0.72, "spread": 0.64},
                        }],
                        "amp": "a=3ms d=155ms s=0.80 r=150ms",
                    },
                },
                "score": t_santur.text(),
            },
            {
                "name": "scherzo-mapuche-pifilka",
                "gain": "-5.8dB",
                "pan": 0.20,
                "auto": {"pr": {"points": pts_list([(0, 0.25), (140, 0.82), (272, 0.78), (364, 0.40)])}},
                "patch": {
                    "extends": "mapuche-pifilka",
                    "synth": {
                        "layers": [{
                            "type": "mapuche",
                            "mapuche": {"kind": "pifilka", "breath": {"value": 0.52, "mod": [{"src": "auto.pr", "amount": 0.22}]}, "tremor": 0.44, "grit": 0.46, "andes": 0.58, "sustain": 0.70, "spread": 0.58},
                        }],
                        "amp": "a=10ms d=160ms s=0.82 r=150ms",
                    },
                },
                "score": t_kamancheh.text(),
            },
            {
                "name": "sanctuary-palmwine-algaita",
                "gain": "-5.8dB",
                "pan": -0.18,
                "patch": {
                    "extends": "palmwine-algaita",
                    "synth": {
                        "layers": [{"type": "palmwine", "palmwine": {"kind": "algaita", "lilt": 0.58, "bite": 0.54, "mahogany": 0.58, "verandah": 0.56, "sustain": 0.72, "spread": 0.60}}],
                        "amp": "a=10ms d=170ms s=0.84 r=160ms",
                    },
                },
                "score": t_rebab.text(),
            },
            {
                "name": "fugue-palmwine-atumpan",
                "gain": "-5.8dB",
                "pan": 0.18,
                "patch": {
                    "extends": "palmwine-atumpan",
                    "synth": {
                        "layers": [{"type": "palmwine", "palmwine": {"kind": "atumpan", "lilt": 0.60, "bite": 0.58, "mahogany": 0.60, "verandah": 0.56, "sustain": 0.68, "spread": 0.62}}],
                        "amp": "a=2ms d=145ms s=0.74 r=140ms",
                    },
                },
                "score": t_tanbur.text(),
            },
            {
                "name": "atlas-cumbia-canademillo",
                "gain": "-7.2dB",
                "pan": -0.16,
                "patch": {
                    "extends": "cumbia-canademillo",
                    "synth": {
                        "layers": [{"type": "cumbia", "cumbia": {"kind": "canademillo", "cadence": 0.62, "bite": 0.56, "cedar": 0.56, "plaza": 0.56, "sustain": 0.70, "spread": 0.62}}],
                        "amp": "a=8ms d=160ms s=0.82 r=150ms",
                    },
                },
                "score": t_cumbus.text(),
            },
            {
                "name": "scherzo-cumbia-tambora",
                "gain": "-6.2dB",
                "pan": -0.22,
                "patch": {
                    "extends": "cumbia-tambora",
                    "synth": {
                        "layers": [{"type": "cumbia", "cumbia": {"kind": "tambora", "cadence": 0.62, "bite": 0.58, "cedar": 0.58, "plaza": 0.54, "sustain": 0.66, "spread": 0.60}}],
                        "amp": "a=2ms d=145ms s=0.74 r=135ms",
                    },
                },
                "score": t_ghatam.text(),
            },
            {
                "name": "fugue-cumbia-alegre",
                "gain": "-6.0dB",
                "pan": 0.16,
                "auto": {"sw": {"points": pts_list([(0, 0.35), (96, 0.82), (210, 0.45), (272, 0.86), (364, 0.42)])}},
                "patch": {
                    "extends": "cumbia-alegre",
                    "synth": {
                        "layers": [{"type": "cumbia", "cumbia": {"kind": "alegre", "cadence": {"value": 0.52, "mod": [{"src": "auto.sw", "amount": 0.24}]}, "bite": 0.60, "cedar": 0.58, "plaza": 0.54, "sustain": 0.66, "spread": 0.62}}],
                        "amp": "a=2ms d=140ms s=0.74 r=135ms",
                    },
                },
                "score": t_tombak.text(),
            },
            {
                "name": "atlas-mapuche-kaskawilla-guache",
                "gain": "-10.8dB",
                "pan": -0.22,
                "patch": {
                    "extends": "mapuche-kaskawilla",
                    "synth": {
                        "layers": [
                            {"type": "mapuche", "level": 0.68, "mapuche": {"kind": "kaskawilla", "breath": 0.56, "tremor": 0.50, "grit": 0.48, "andes": 0.56, "sustain": 0.62, "spread": 0.64}},
                            {"type": "cumbia", "level": 0.54, "cumbia": {"kind": "guache", "cadence": 0.58, "bite": 0.46, "cedar": 0.54, "plaza": 0.54, "sustain": 0.60, "spread": 0.64}},
                        ],
                        "amp": "a=2ms d=135ms s=0.70 r=130ms",
                    },
                    "fx": ["filter kind=lp cutoff=6200Hz"],
                },
                "score": t_riq.text(),
            },
            {
                "name": "scherzo-forro-triangulo-axatse",
                "gain": "-10.8dB",
                "pan": 0.20,
                "patch": {
                    "extends": "forro-triangulo",
                    "synth": {
                        "layers": [
                            {"type": "forro", "level": 0.64, "forro": {"kind": "triangulo", "baiao": 0.58, "bite": 0.46, "cedar": 0.52, "sertao": 0.54, "sustain": 0.58, "spread": 0.66}},
                            {"type": "palmwine", "level": 0.56, "palmwine": {"kind": "axatse", "lilt": 0.58, "bite": 0.46, "mahogany": 0.54, "verandah": 0.54, "sustain": 0.60, "spread": 0.64}},
                        ],
                        "amp": "a=2ms d=135ms s=0.70 r=130ms",
                    },
                    "fx": ["filter kind=lp cutoff=6200Hz"],
                },
                "score": t_kanjira.text(),
            },
            {"name": "atlas-mapuche-kultrun-anchor", "gain": "-6.8dB", "pan": 0.0, "patch": {"extends": "mapuche-kultrun"}, "score": t_pakhawaj.text()},
            {
                "name": "atlas-bass-forro-zabumba",
                "gain": "-0.8dB",
                "pan": 0.0,
                "patch": {
                    "extends": "forro-zabumba",
                    "synth": {
                        "layers": [
                            {"type": "osc", "wave": "sine", "level": 0.82},
                            {"type": "ebass", "ebass": {"kind": "pbass", "attack": 0.62, "body": 0.78, "spread": 0.0, "tone": 0.52, "growl": 0.40, "mute": 0.14}},
                            {"type": "forro", "level": 0.60, "forro": {"kind": "zabumba", "baiao": 0.60, "bite": 0.56, "cedar": 0.62, "sertao": 0.52, "sustain": 0.66, "spread": 0.44}},
                        ],
                        "amp": "a=4ms d=180ms s=0.86 r=140ms",
                    },
                },
                "score": t_bass.text(),
            },
            {
                "name": "atlas-kit-compex",
                "gain": "-3.2dB",
                "pan": 0.0,
                "patch": {
                    "extends": "drumbox-tr909",
                    "fx": ["limitbox kind=compex drive=0.64 release=0.46 tone=0.66 iron=0.68 spread=0.46 mix=0.78"],
                },
                "score": t_kit.text(),
            },
        ],
        "master": {
            "gain": "0.0dB",
            "fx": [
                "gain gain=+0.4dB",
                "filter kind=hp cutoff=24Hz",
                "filter kind=peak cutoff=62Hz q=0.80 gain=7.2dB",
                "filter kind=lowshelf cutoff=135Hz gain=5.6dB",
                "filter kind=peak cutoff=680Hz q=0.75 gain=-4.6dB",
                "filter kind=peak cutoff=2500Hz q=0.95 gain=-2.4dB",
                "filter kind=highshelf cutoff=5200Hz gain=-8.8dB",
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
