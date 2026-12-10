#!/usr/bin/env python3
"""Generator for chirpers14-t7 v7 (live z114 pin fe006e7a):
C-Minor Dub Sound-System & Minimalist Glass-Phase — Folk Harps, Cathedral Shimmer, Silk Road & Frame Drums.

Keeps t7's unique 353-beat (213.07 s) Kingston Roots-Dub / South-London UK 2-Step (locked at exact
2:1 double-time 140 bpm from 70 bpm) / 11/8 Reich-Glass Minimalism / Db-Phrygian Dub-Fog world
while showcasing ALL 20 newly live z114 modes:
  - `folkharp-*` x5 (`clarsach`, `paraguayan`, `konghou`, `saung`, `baroqueharp`)
  - All 5 inline `shimmerbox` cathedral shimmer pedals (`bigsky` live `shimmer`, `mercury7` live
    `decay`, `polara`, `slo`, `afterneath`) paired with Memory Man / DM-2 / SDE-3000 dub echoes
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
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "songs" / "chirpers14-t7.yaml"

M1 = 0          # 12 bars of 4/4 @ 70 bpm (48b)
M2 = 48         # 18 bars of 4/4 @ 140 bpm (72b)
M3 = 120        # 14 bars of 11/8 (5.5b each = 77b @ 116 bpm)
M4 = 197        # 12 bars of 3/4 (36b @ 74 bpm)
M5 = 233        # 18 bars of 4/4 @ 140 bpm (72b)
M6 = 305        # 12 bars of 4/4 @ 70 bpm (48b; last note <= 344b)
END = 353


def fmt(x: float) -> str:
    if abs(x - round(x)) < 1e-6:
        return str(int(round(x)))
    return f"{x:.4f}".rstrip("0").rstrip(".")


def pts_list(pairs: list[tuple[float, float]]) -> list[list]:
    return [[f"{fmt(b)}b", round(v, 3)] for b, v in pairs]


class Lane:
    def __init__(self) -> None:
        self.toks: list[str] = []
        self.beat: float = 0.0

    def seek(self, target: float) -> None:
        d = round(target - self.beat, 6)
        if d < -1e-6:
            raise ValueError(f"backward seek {self.beat} -> {target}")
        if d > 1e-6:
            self.toks.append(f"R/{fmt(d)}b")
            self.beat = round(self.beat + d, 6)

    def add(self, pitch: str, dur: float, vel: float) -> None:
        self.toks.append(f"{pitch}/{fmt(dur)}b@{vel:.2f}")
        self.beat = round(self.beat + dur, 6)

    def finish(self, end: float = END) -> str:
        self.seek(end)
        return " ".join(self.toks)


def build_song() -> dict:
    cm_dub = ["C4,Eb4,G4", "Ab3,C4,Eb4", "F3,Ab3,C4", "G3,B3,D4"]
    fd_ch = ["F3,Ab3,C4,Eb4", "G3,Bb3,D4,F4", "Eb3,G3,Bb3,D4", "C3,Eb3,G3,Bb3"]

    # ------------------------------------------------------------------
    # 1. SHIMMERBOX x4 + DUB ECHOES (5th shimmerbox afterneath rides on folkharp-saung!)
    # ------------------------------------------------------------------
    t_g1 = Lane()  # M1 & M6 dub skanks (Mercury7 live decay + Memory Man echo)
    t_g2 = Lane()  # M1 & M6 dub stabs + M2 & M5 2-step lead (BigSky live shimmer + DM-2)
    t_g3 = Lane()  # M2 & M5 heavy UK 2-step chords (Slo Dark/Dream)
    t_g4 = Lane()  # M3 11/8 counter chords & M4 hushed dub-fog (Polara Halo)

    for bar in range(12):
        b0 = M1 + bar * 4
        ch = cm_dub[(bar // 2) % 4]
        for off, dur, vel in [(0.5, 0.22, 0.78), (1.5, 0.22, 0.86), (1.75, 0.16, 0.62), (2.5, 0.22, 0.76), (3.5, 0.24, 0.88)]:
            t_g1.seek(b0 + off)
            t_g1.add(ch, dur, vel)
    for bar in range(10):
        b0 = M6 + bar * 4
        ch = cm_dub[(bar // 2) % 4]
        fade = 1.0 - max(0, bar - 5) * 0.14
        hits = [(0.5, 0.22, 0.78), (1.5, 0.22, 0.84), (2.5, 0.22, 0.74), (3.5, 0.24, 0.84)] if bar < 8 else [(1.5, 0.22, 0.60), (3.5, 0.22, 0.48)]
        for off, dur, vel in hits:
            t_g1.seek(b0 + off)
            t_g1.add(ch, dur, round(vel * fade, 2))

    for bar in range(0, 12, 2):
        t_g2.seek(M1 + bar * 4 + 2.5)
        t_g2.add(cm_dub[(bar // 2) % 4], 0.45, 0.80)
    lead_2step = [
        ("F4", 0.75, 0.86), ("Ab4", 0.75, 0.82), ("C5", 1.0, 0.88), ("D5", 0.5, 0.82), ("C5", 1.0, 0.84),
        ("Bb4", 0.75, 0.82), ("Ab4", 0.75, 0.78), ("G4", 1.5, 0.84), ("F4", 1.0, 0.80),
        ("C5", 0.75, 0.86), ("Eb5", 0.75, 0.88), ("D5", 1.0, 0.84), ("C5", 0.75, 0.80), ("Ab4", 0.75, 0.78),
        ("G4", 1.0, 0.82), ("Ab4", 1.0, 0.84), ("F4", 2.0, 0.86),
    ]
    for rep in range(4):
        t_g2.seek(M2 + rep * 16 + 4.0)
        for p, d, v in lead_2step:
            if t_g2.beat + d <= M2 + 71.5:
                t_g2.add(p, d, v)
    for rep in range(4):
        t_g2.seek(M5 + rep * 16 + 4.0)
        for p, d, v in lead_2step:
            if t_g2.beat + d <= M5 + 71.5:
                t_g2.add(p, d, v)
    for bar in range(0, 8, 2):
        t_g2.seek(M6 + bar * 4 + 2.5)
        t_g2.add(cm_dub[(bar // 2) % 4], 0.45, 0.74 - bar * 0.05)

    for start in (M2, M5):
        for bar in range(18):
            b0 = start + bar * 4
            ch = fd_ch[(bar // 2) % 4]
            for off, dur, vel in [(0.0, 0.35, 0.78), (0.75, 0.30, 0.66), (1.5, 0.40, 0.82), (2.75, 0.35, 0.74), (3.5, 0.30, 0.70)]:
                t_g3.seek(b0 + off)
                t_g3.add(ch, dur, vel)

    for bar in range(0, 14, 2):
        t_g4.seek(M3 + bar * 5.5)
        t_g4.add(["Ab3,C4,Eb4", "Bb3,D4,F4", "Eb3,G3,Bb3", "Ab3,C4,G4"][(bar // 2) % 4], 9.0, 0.52)
    for bar in range(0, 12, 2):
        t_g4.seek(M4 + bar * 3 + 0.5)
        t_g4.add(["Db3,F3,Ab3", "Cb3,Eb3,Gb3", "Bb2,Db3,F3"][(bar // 2) % 3], 4.6, 0.20)

    # ------------------------------------------------------------------
    # 2. ALL 5 FOLKHARP PATCHES (+ 5TH SHIMMERBOX AFTERNEATH & SDE-3000 DUB ECHO ON SAUNG)
    # ------------------------------------------------------------------
    t_baroque = Lane()   # M2 & M5 2-step treble harp hook + M3 lyric
    t_paraguay = Lane()  # M3 11/8 4+4+3 counter-phase harp pulse
    t_konghou = Lane()   # M1, M4 & M6 cavernous roots-dub arched-bridge bass harp
    t_saung = Lane()     # M1, M3, M4 dub-fog & M6 + Afterneath + SDE-3000 dub echo
    t_clarsach = Lane()  # M1, M3, M4 & M6 Celtic brass-wire open-fifth swell

    for bar in range(0, 18, 4):
        b0 = M2 + bar * 4
        if b0 + 7.5 <= M2 + 71.5:
            t_baroque.seek(b0 + 2.0)
            for p, d, v in [("F4", 0.75, 0.72), ("Ab4", 0.75, 0.74), ("C5", 1.5, 0.78), ("Bb4", 1.0, 0.72), ("G4", 1.5, 0.70)]:
                t_baroque.add(p, d, v)
    for bar in range(1, 14, 2):
        b0 = M3 + bar * 5.5
        t_baroque.seek(b0 + 1.5)
        t_baroque.add(["C5", "D5", "Eb5", "G5", "F5", "Eb5", "C5"][bar // 2], 3.5, 0.62)
    for bar in range(0, 18, 4):
        b0 = M5 + bar * 4
        if b0 + 7.5 <= M5 + 71.5:
            t_baroque.seek(b0 + 2.0)
            for p, d, v in [("F4", 0.75, 0.72), ("Ab4", 0.75, 0.74), ("C5", 1.5, 0.78), ("Bb4", 1.0, 0.72), ("G4", 1.5, 0.70)]:
                t_baroque.add(p, d, v)

    cell_b = ["Eb3", "G3", "Ab3", "C4", "D4", "C4", "Ab3", "G3", "F3", "G3", "Ab3"]
    for bar in range(14):
        b0 = M3 + bar * 5.5
        for idx, k in enumerate([0, 2, 4, 6, 8, 10]):
            t_paraguay.seek(b0 + k * 0.5)
            t_paraguay.add(cell_b[(idx + bar) % 11], 0.85 if k < 10 else 0.42, 0.66 if k in (0, 4, 8) else 0.54)

    for bar in range(12):
        t_konghou.seek(M1 + bar * 4)
        t_konghou.add(["C2,G2", "Ab2,Eb3", "F2,C3", "G2,D3"][(bar // 2) % 4], 3.4, 0.66)
    for bar in range(0, 12, 2):
        t_konghou.seek(M4 + bar * 3)
        t_konghou.add(["Db2,Ab2", "Cb2,Gb2", "Bb2,F3"][(bar // 2) % 3], 4.8, 0.22)
    for bar in range(9):
        t_konghou.seek(M6 + bar * 4)
        t_konghou.add(["C2,G2", "Ab2,Eb3", "F2,C3", "G2,D3"][(bar // 2) % 4], 3.0, 0.56 - max(0, bar - 4) * 0.08)

    for bar in range(1, 12, 2):
        t_saung.seek(M1 + bar * 4 + 3.0)
        t_saung.add(["G4", "Eb4", "C4", "D4", "F4", "G4"][(bar // 2) % 6], 0.90, 0.58)
    for bar in range(0, 14, 2):
        t_saung.seek(M3 + bar * 5.5 + 2.0)
        t_saung.add(["Eb4", "F4", "G4", "Ab4", "G4", "F4", "Eb4"][bar // 2], 2.8, 0.58)
    for bar in range(1, 12, 3):
        t_saung.seek(M4 + bar * 3)
        t_saung.add(["Ab4", "Gb4", "F4", "Db4"][bar // 3], 6.5, 0.22)
    for bar in range(1, 9, 2):
        t_saung.seek(M6 + bar * 4 + 3.0)
        t_saung.add(["G4", "Eb4", "C4", "G4"][(bar // 2) % 4], 0.90, 0.50 - bar * 0.04)

    for bar in range(0, 12, 4):
        t_clarsach.seek(M1 + bar * 4)
        t_clarsach.add(["C3,G3,C4", "F3,C4,Ab4", "G3,D4,B4"][bar // 4], 14.0, 0.52)
    for bar in range(0, 14, 4):
        t_clarsach.seek(M3 + bar * 5.5)
        dur = min(20.0, M4 - (M3 + bar * 5.5) - 0.5)
        t_clarsach.add(["Ab3,Eb4", "Bb3,F4", "Eb3,Bb3", "Ab3,Eb4"][bar // 4], dur, 0.52)
    for bar in range(0, 12, 6):
        t_clarsach.seek(M4 + bar * 3)
        t_clarsach.add(["Db3,Ab3", "Cb3,Gb3"][bar // 6], 16.0, 0.20)
    for bar in range(0, 8, 4):
        t_clarsach.seek(M6 + bar * 4)
        t_clarsach.add(["C3,G3", "Ab2,Eb3"][bar // 4], 14.0, 0.44 - bar * 0.04)

    # ------------------------------------------------------------------
    # 3. ALL 5 INLINE SILKROAD STRINGS (santur, kamancheh, rebab, tanbur, cumbus)
    # ------------------------------------------------------------------
    t_santur = Lane()     # M3 11/8 Reich-Glass phasing cell & M4 valley (live attack)
    t_kamancheh = Lane()  # M2 & M5 2-step bowed spike-fiddle undercurrent (live ornament)
    t_rebab = Lane()      # M3 upper sigh & M4 Db-Phrygian dub-fog voice
    t_tanbur = Lane()     # M3 11/8 & M4 sacred fifth drone pad
    t_cumbus = Lane()     # M2 & M5 2-step crisp aluminum-resonator chops

    cell_a = ["Ab4", "C5", "Eb5", "G5", "Bb5", "G5", "Eb5", "C5", "D5", "Eb5", "C5"]
    for bar in range(14):
        b0 = M3 + bar * 5.5
        rot = bar % 11
        for k in range(11):
            p = cell_a[(k + rot) % 11]
            acc = 0.76 if k in (0, 3, 6, 9) else 0.58
            t_santur.seek(b0 + k * 0.5)
            t_santur.add(p, 0.42, acc)
    for bar in range(0, 12, 2):
        t_santur.seek(M4 + bar * 3)
        t_santur.add(["Db4,F4,Ab4", "Ebb4,Gb4,Bb4", "Cb4,Eb4,Gb4"][(bar // 2) % 3], 4.8, 0.22)

    for start in (M2, M5):
        for bar in range(0, 18, 2):
            t_kamancheh.seek(start + bar * 4)
            t_kamancheh.add(["F4", "G4", "Eb4", "C4"][(bar // 2) % 4], 7.2, 0.56)

    for bar in range(0, 14, 2):
        t_rebab.seek(M3 + bar * 5.5 + 2.0)
        t_rebab.add(["Eb5", "F5", "G5", "Ab5", "G5", "F5", "Eb5"][bar // 2], 3.0, 0.46)
    for bar in range(0, 12, 4):
        t_rebab.seek(M4 + bar * 3 + 1.0)
        t_rebab.add(["Ab4", "Gb4", "F4"][bar // 4], 9.5, 0.22)

    for bar in range(0, 14, 4):
        t_tanbur.seek(M3 + bar * 5.5 + 1.0)
        dur = min(18.0, M4 - (M3 + bar * 5.5 + 1.0) - 0.5)
        t_tanbur.add(["Ab4,C5", "Bb4,D5", "Eb4,G4", "Ab4,Eb5"][bar // 4], dur, 0.46)
    t_tanbur.seek(M4)
    t_tanbur.add("Db4,F4,Ab4", 33.0, 0.20)

    for start in (M2, M5):
        for bar in range(18):
            b0 = start + bar * 4
            notes = ["F4", "Ab4", "C5", "D5"]
            for i, off in enumerate([0.0, 1.0, 2.0, 3.0]):
                t_cumbus.seek(b0 + off)
                t_cumbus.add(notes[(bar + i) % 4], 0.35, 0.70)

    # ------------------------------------------------------------------
    # 4. ALL 5 INLINE FRAMEPERC DRUMS (ghatam, tombak, riq, kanjira, pakhawaj)
    #    (Silent in M4 hushed Db-Phrygian Dub-Fog valley!)
    # ------------------------------------------------------------------
    t_ghatam = Lane()    # M1, M2, M5 & M6 roots-dub & 2-step terracotta clay pot
    t_tombak = Lane()    # M2 & M5 broken-beat goblet zarb accent
    t_riq = Lane()       # M1, M2, M5 & M6 hammered brass zill dub shimmer (live jingle)
    t_kanjira = Lane()   # M2 & M5 elastic gumki palm pitch-dip (live bend)
    t_pakhawaj = Lane()  # M1, M2, M5 & M6 Dhrupad barrel-drum dub anchor

    for bar in range(12):
        b0 = M1 + bar * 4
        t_ghatam.seek(b0)
        t_ghatam.add(["C4", "Ab3", "F3", "G3"][(bar // 2) % 4], 0.55, 0.66)
        t_ghatam.seek(b0 + 2.0)
        t_ghatam.add(["G4", "Eb4", "C4", "D4"][(bar // 2) % 4], 0.55, 0.68)
    for start in (M2, M5):
        for bar in range(18):
            b0 = start + bar * 4
            t_ghatam.seek(b0 + 0.5)
            t_ghatam.add(["F4", "G4", "Eb4", "C4"][(bar // 2) % 4], 0.45, 0.64)
            t_ghatam.seek(b0 + 2.5)
            t_ghatam.add(["C5", "D5", "Bb4", "G4"][(bar // 2) % 4], 0.45, 0.62)
    for bar in range(9):
        b0 = M6 + bar * 4
        fade = 1.0 - max(0, bar - 4) * 0.14
        t_ghatam.seek(b0)
        t_ghatam.add(["C4", "Ab3", "F3", "G3"][(bar // 2) % 4], 0.55, round(0.64 * fade, 2))

    for start in (M2, M5):
        for bar in range(18):
            b0 = start + bar * 4
            for off, p, v in [(1.0, "C3", 0.68), (2.0, "F3", 0.70), (3.0, "Ab3", 0.68)]:
                t_tombak.seek(b0 + off)
                t_tombak.add(p, 0.28, v)

    for bar in range(12):
        b0 = M1 + bar * 4
        for off, p, v in [(0.75, "G4", 0.60), (2.25, "C5", 0.64), (3.5, "Eb5", 0.62)]:
            t_riq.seek(b0 + off)
            t_riq.add(p, 0.20, v)
    for start in (M2, M5):
        for bar in range(18):
            b0 = start + bar * 4
            for off, p, v in [(0.5, "F4", 0.62), (1.75, "C5", 0.66), (3.25, "Ab4", 0.64)]:
                t_riq.seek(b0 + off)
                t_riq.add(p, 0.20, v)
    for bar in range(8):
        b0 = M6 + bar * 4
        fade = 1.0 - max(0, bar - 4) * 0.16
        t_riq.seek(b0 + 2.25)
        t_riq.add("C5", 0.20, round(0.60 * fade, 2))

    for start in (M2, M5):
        for bar in range(18):
            b0 = start + bar * 4
            t_kanjira.seek(b0 + 0.75)
            t_kanjira.add("F2", 0.42, 0.72)
            t_kanjira.seek(b0 + 2.75)
            t_kanjira.add("C3", 0.38, 0.68)

    for bar in range(12):
        t_pakhawaj.seek(M1 + bar * 4)
        t_pakhawaj.add("C1", 0.90, 0.78)
    for start in (M2, M5):
        for bar in range(18):
            t_pakhawaj.seek(start + bar * 4)
            t_pakhawaj.add("F1", 0.80, 0.78)
    for bar in range(8):
        fade = 1.0 - max(0, bar - 4) * 0.16
        t_pakhawaj.seek(M6 + bar * 4)
        t_pakhawaj.add("C1", 0.85, round(0.74 * fade, 2))

    # ------------------------------------------------------------------
    # 5. SUB-BASS & DUB / 2-STEP DRUMS (SILENT IN M3 & M4)
    # ------------------------------------------------------------------
    t_sub = Lane()
    t_dubkit = Lane()
    t_2stepkit = Lane()

    for bar in range(12):
        b0 = M1 + bar * 4
        r = ["C1", "Ab1", "F1", "G1"][(bar // 2) % 4]
        t_sub.seek(b0)
        t_sub.add(r, 1.5, 0.92)
        t_sub.seek(b0 + 2.25)
        t_sub.add(r, 1.25, 0.86)
    for start in (M2, M5):
        for bar in range(18):
            b0 = start + bar * 4
            r = ["F1", "G1", "Eb1", "C1"][(bar // 2) % 4]
            t_sub.seek(b0)
            t_sub.add(r, 0.75, 0.92)
            t_sub.seek(b0 + 1.5)
            t_sub.add(r, 1.0, 0.88)
            t_sub.seek(b0 + 3.0)
            t_sub.add(r, 0.75, 0.84)
    for bar in range(9):
        b0 = M6 + bar * 4
        r = ["C1", "Ab1", "F1", "G1"][(bar // 2) % 4]
        fade = 1.0 - max(0, bar - 4) * 0.14
        t_sub.seek(b0)
        t_sub.add(r, 1.5, round(0.90 * fade, 2))
        t_sub.seek(b0 + 2.25)
        t_sub.add(r, 1.25, round(0.82 * fade, 2))

    for bar in range(12):
        b0 = M1 + bar * 4
        for off, p, v in [(0.0, "F#4", 0.56), (0.5, "F#4", 0.44), (1.0, "F#4", 0.52), (2.0, "C2,D3", 0.96), (2.5, "F#4", 0.48), (3.0, "F#4", 0.54), (3.5, "C2", 0.72), (3.75, "A4", 0.50)]:
            t_dubkit.seek(b0 + off)
            t_dubkit.add(p, 0.20, v)
    for bar in range(9):
        b0 = M6 + bar * 4
        fade = 1.0 - max(0, bar - 4) * 0.14
        for off, p, v in [(0.0, "F#4", 0.54), (2.0, "C2,D3", 0.94), (3.0, "F#4", 0.50), (3.5, "C2", 0.68)]:
            t_dubkit.seek(b0 + off)
            t_dubkit.add(p, 0.20, round(v * fade, 2))

    for start in (M2, M5):
        for bar in range(18):
            b0 = start + bar * 4
            for off, p, v in [
                (0.00, "C2", 0.98), (0.375, "F#4", 0.52), (0.75, "A4", 0.62),
                (1.00, "D3", 0.96), (1.375, "F#4", 0.50), (1.75, "C2", 0.78),
                (2.25, "F#4", 0.56), (2.50, "C2", 0.90), (3.00, "D3", 0.96),
                (3.375, "F#4", 0.52), (3.625, "D3", 0.48), (3.75, "A4", 0.64),
            ]:
                t_2stepkit.seek(b0 + off)
                t_2stepkit.add(p, 0.10, v)

    return {
        "meta": {
            "title": "C-Minor Dub Sound-System & Minimalist Glass-Phase — Early Keyboards, Mediterranean Lutes, Limiters & Studio DIs",
            "artist": "chirpers",
            "album": "Demo Tape",
            "track": 7,
        },
        "about": (
            "Demo Tape t7 v8 (live z115 pin efd14ad5): keeps t7's unique 353-beat (213.07 s) "
            "Kingston Roots-Dub / South-London 140 bpm UK 2-Step / 11/8 Reich-Glass Minimalism / "
            "Db-Phrygian Dub-Fog world while showcasing all 20 newly live z115 modes: earlykeys-* x5 "
            "patches, inline medstring x5 with live pick/course/tremolo, inline limitbox x5 with "
            "live drive/release, and inline dibox x5 studio DIs alongside Memory Man / DM-2 / SDE-3000 dub echoes."
        ),
        "event_stable": True,
        "tempo": [
            {"at": f"{M1}b", "bpm": 70,  "meter": "4/4"},
            {"at": f"{M2}b", "bpm": 140, "meter": "4/4"},
            {"at": f"{M3}b", "bpm": 116, "meter": "11/8"},
            {"at": f"{M4}b", "bpm": 74,  "meter": "3/4"},
            {"at": f"{M5}b", "bpm": 140, "meter": "4/4"},
            {"at": f"{M6}b", "bpm": 70,  "meter": "4/4"},
        ],
        "tracks": [
            # --- 1. DIBOX x3 + LIMITBOX x4 + DUB ECHOES (5TH COMPEX ON 909, REDDI ON 360 SUB, NOBLE ON LAUD) ---
            {
                "name": "dub-skank-radialj48-altec436",
                "gain": "-5.0dB",
                "pan": -0.24,
                "auto": {"rel": {"points": pts_list([(0, 0.40), (32, 0.84), (305, 0.88)])}},
                "patch": {
                    "extends": "eguitar-lespaul",
                    "fx": [
                        "dibox kind=radialj48 drive=0.54 body=0.66 air=0.68 pad=0.12 spread=0.74 mix=0.90",
                        {
                            "type": "limitbox", "kind": "altec436",
                            "drive": 0.64,
                            "release": {"value": 0.38, "mod": [{"src": "auto.rel", "amount": 0.48}]},
                            "tone": 0.58, "iron": 0.74, "spread": 0.76, "mix": 0.86,
                        },
                        "echobox kind=memoryman time=0.46 feedback=0.44 mod_depth=0.48 tone=0.58 spread=0.74 mix=0.38",
                    ],
                },
                "score": t_g1.finish(),
            },
            {
                "name": "lead-countryman-rs124-dm2",
                "gain": "-4.8dB",
                "pan": 0.16,
                "auto": {"drv": {"points": pts_list([(48, 0.28), (84, 0.84), (233, 0.38), (272, 0.90)])}},
                "patch": {
                    "extends": "eguitar-strat",
                    "fx": [
                        "dibox kind=countryman drive=0.58 body=0.62 air=0.72 pad=0.10 spread=0.72 mix=0.92",
                        {
                            "type": "limitbox", "kind": "rs124",
                            "drive": {"value": 0.40, "mod": [{"src": "auto.drv", "amount": 0.48}]},
                            "release": 0.54, "tone": 0.62, "iron": 0.76, "spread": 0.74, "mix": 0.88,
                        },
                        "echobox kind=dm2 time=0.34 feedback=0.36 mod_depth=0.18 tone=0.54 spread=0.62 mix=0.26",
                    ],
                },
                "score": t_g2.finish(),
            },
            {
                "name": "twostep-la3a-dub",
                "gain": "-5.4dB",
                "pan": 0.22,
                "patch": {
                    "extends": "eguitar-es335",
                    "fx": ["limitbox kind=la3a drive=0.68 release=0.46 tone=0.66 iron=0.68 spread=0.72 mix=0.88"],
                },
                "score": t_g3.finish(),
            },
            {
                "name": "phase-fishman-stalevel",
                "gain": "-5.6dB",
                "pan": -0.22,
                "patch": {
                    "extends": "eguitar-tele",
                    "fx": [
                        "dibox kind=fishman drive=0.54 body=0.72 air=0.66 pad=0.10 spread=0.74 mix=0.92",
                        "limitbox kind=stalevel drive=0.66 release=0.56 tone=0.60 iron=0.78 spread=0.74 mix=0.86",
                    ],
                },
                "score": t_g4.finish(),
            },

            # --- 2. EARLYKEYS x5 (REUSING LIBGUARD-CLEAN PATCHES + SDE-3000 DUB ECHO ON CLAVICYTHERIUM) ---
            {"name": "twostep-earlykeys-tangentpiano", "gain": "-5.2dB", "pan": 0.16, "patch": {"extends": "earlykeys-tangentpiano"}, "score": t_baroque.finish()},
            {"name": "phase-earlykeys-virginal", "gain": "-5.4dB", "pan": -0.18, "patch": {"extends": "earlykeys-virginal"}, "score": t_paraguay.finish()},
            {"name": "dub-earlykeys-lautenwerck", "gain": "-4.8dB", "pan": 0.0, "patch": {"extends": "earlykeys-lautenwerck"}, "score": t_konghou.finish()},
            {
                "name": "dub-earlykeys-clavicytherium-sde3000",
                "gain": "-5.4dB",
                "pan": 0.22,
                "patch": {
                    "extends": "earlykeys-clavicytherium",
                    "fx": [
                        "shimmerbox kind=afterneath shimmer=0.66 decay=0.72 tone=0.72 mod_rate=0.50 spread=0.82 mix=0.54",
                        "echobox kind=sde3000 time=0.40 feedback=0.40 mod_depth=0.20 tone=0.62 spread=0.72 mix=0.34",
                    ],
                },
                "score": t_saung.finish(),
            },
            {"name": "dub-earlykeys-muselar", "gain": "-5.6dB", "pan": -0.20, "patch": {"extends": "earlykeys-muselar"}, "score": t_clarsach.finish()},

            # --- 3. MEDSTRING x5 (INLINE WITH LIVE PICK, COURSE & TREMOLO AUTOMATION + NOBLE DI) ---
            {
                "name": "phase-medstring-portuguesa",
                "gain": "-5.4dB",
                "pan": 0.24,
                "auto": {"trm": {"points": pts_list([(120, 0.30), (164, 0.88), (197, 0.50)])}},
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "medstring",
                            "medstring": {
                                "kind": "portuguesa", "wood": 0.74, "sustain": 0.78, "spread": 0.74,
                                "pick": 0.68, "course": 0.72,
                                "tremolo": {"value": 0.28, "mod": [{"src": "auto.trm", "amount": 0.54}]},
                            },
                        }],
                        "amp": "a=2ms d=200ms s=0.84 r=160ms",
                    },
                },
                "score": t_santur.finish(),
            },
            {
                "name": "twostep-medstring-laud-noble",
                "gain": "-5.8dB",
                "pan": -0.16,
                "auto": {"crs": {"points": pts_list([(48, 0.42), (96, 0.86), (233, 0.44), (288, 0.88)])}},
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "medstring",
                            "medstring": {
                                "kind": "laud", "wood": 0.78, "sustain": 0.82, "spread": 0.72,
                                "pick": 0.62,
                                "course": {"value": 0.40, "mod": [{"src": "auto.crs", "amount": 0.48}]},
                                "tremolo": 0.36,
                            },
                        }],
                        "amp": "a=6ms d=200ms s=0.86 r=180ms",
                    },
                    "fx": ["dibox kind=noble drive=0.62 body=0.76 air=0.58 pad=0.10 spread=0.72 mix=0.92"],
                },
                "score": t_kamancheh.finish(),
            },
            {"name": "phase-medstring-lavta", "gain": "-5.8dB", "pan": -0.12, "patch": {"synth": {"layers": [{"type": "medstring", "medstring": {"kind": "lavta", "wood": 0.76, "sustain": 0.84, "spread": 0.72, "pick": 0.56, "course": 0.68, "tremolo": 0.40}}], "amp": "a=18ms d=220ms s=0.88 r=220ms"}}, "score": t_rebab.finish()},
            {"name": "valley-medstring-battente", "gain": "-6.0dB", "pan": 0.12, "patch": {"synth": {"layers": [{"type": "medstring", "medstring": {"kind": "battente", "wood": 0.74, "sustain": 0.80, "spread": 0.72, "pick": 0.64, "course": 0.74, "tremolo": 0.34}}], "amp": "a=18ms d=220ms s=0.88 r=220ms"}}, "score": t_tanbur.finish()},
            {
                "name": "twostep-medstring-tzouras",
                "gain": "-5.6dB",
                "pan": -0.24,
                "auto": {"pck": {"points": pts_list([(48, 0.44), (96, 0.90), (268, 0.84)])}},
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "medstring",
                            "medstring": {
                                "kind": "tzouras", "wood": 0.70, "sustain": 0.72, "spread": 0.70,
                                "pick": {"value": 0.42, "mod": [{"src": "auto.pck", "amount": 0.48}]},
                                "course": 0.70, "tremolo": 0.40,
                            },
                        }],
                        "amp": "a=2ms d=160ms s=0.82 r=140ms",
                    },
                },
                "score": t_cumbus.finish(),
            },

            # --- 4. FRAMEPERC x5 (LIVE JINGLE & BEND AUTOMATION) ---
            {"name": "dub-frameperc-ghatam", "gain": "-5.4dB", "pan": -0.18, "patch": {"synth": {"layers": [{"type": "frameperc", "frameperc": {"kind": "ghatam", "cavity": 0.74, "damp": 0.22, "spread": 0.70, "strike": 0.64, "jingle": 0.48, "bend": 0.42}}], "amp": "a=2ms d=160ms s=0.76 r=140ms"}}, "score": t_ghatam.finish()},
            {"name": "twostep-frameperc-tombak", "gain": "-5.6dB", "pan": 0.18, "patch": {"synth": {"layers": [{"type": "frameperc", "frameperc": {"kind": "tombak", "cavity": 0.72, "damp": 0.24, "spread": 0.68, "strike": 0.62, "jingle": 0.36, "bend": 0.48}}], "amp": "a=2ms d=160ms s=0.74 r=140ms"}}, "score": t_tombak.finish()},
            {
                "name": "dub-frameperc-riq",
                "gain": "-6.2dB",
                "pan": 0.24,
                "auto": {"jng": {"points": pts_list([(0, 0.36), (84, 0.88), (272, 0.90)])}},
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "frameperc",
                            "frameperc": {
                                "kind": "riq", "cavity": 0.68, "damp": 0.26, "spread": 0.76,
                                "strike": 0.66,
                                "jingle": {"value": 0.34, "mod": [{"src": "auto.jng", "amount": 0.56}]},
                                "bend": 0.28,
                            },
                        }],
                        "amp": "a=2ms d=140ms s=0.72 r=120ms",
                    },
                },
                "score": t_riq.finish(),
            },
            {
                "name": "twostep-frameperc-kanjira",
                "gain": "-5.8dB",
                "pan": -0.20,
                "auto": {"bnd": {"points": pts_list([(48, 0.30), (96, 0.88), (268, 0.86)])}},
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "frameperc",
                            "frameperc": {
                                "kind": "kanjira", "cavity": 0.74, "damp": 0.22, "spread": 0.70,
                                "strike": 0.60, "jingle": 0.52,
                                "bend": {"value": 0.30, "mod": [{"src": "auto.bnd", "amount": 0.58}]},
                            },
                        }],
                        "amp": "a=2ms d=160ms s=0.76 r=140ms",
                    },
                },
                "score": t_kanjira.finish(),
            },
            {"name": "dub-frameperc-pakhawaj", "gain": "-5.2dB", "pan": 0.0, "patch": {"synth": {"layers": [{"type": "frameperc", "frameperc": {"kind": "pakhawaj", "cavity": 0.78, "damp": 0.18, "spread": 0.56, "strike": 0.56, "jingle": 0.34, "bend": 0.44}}], "amp": "a=2ms d=200ms s=0.80 r=180ms"}}, "score": t_pakhawaj.finish()},

            # --- 5. FOUNDATION (ACOUSTIC 360 SUB + TR-808 & TR-909 KITS) ---
            {"name": "sub-bass-360-reddi", "gain": "-2.2dB", "pan": 0.0, "patch": {"extends": "bassamp-acoustic360", "fx": ["dibox kind=reddi drive=0.64 body=0.74 air=0.52 pad=0.08 spread=0.40 mix=0.92"]}, "score": t_sub.finish()},
            {"name": "dub-kit-tr808", "gain": "-2.4dB", "pan": 0.0, "patch": {"extends": "drumbox-tr808"}, "score": t_dubkit.finish()},
            {"name": "twostep-kit-compex", "gain": "-2.4dB", "pan": 0.0, "patch": {"extends": "drumbox-tr909", "fx": ["limitbox kind=compex drive=0.70 release=0.42 tone=0.62 iron=0.74 spread=0.52 mix=0.84"]}, "score": t_2stepkit.finish()},
        ],
        "master": {
            "gain": "0.0dB",
            "fx": [
                "gain gain=-3.0dB",
                "filter kind=hp cutoff=28Hz",
                "filter kind=lowshelf cutoff=280Hz gain=5.2dB",
                "filter kind=peak cutoff=2600Hz q=0.65 gain=-3.4dB",
                "filter kind=highshelf cutoff=5400Hz gain=-5.0dB",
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
