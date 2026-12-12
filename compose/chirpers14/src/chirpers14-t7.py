#!/usr/bin/env python3
"""Generator for chirpers14-t7 v25 (live z128 pin 9ab26083):
C-Minor Dub & 2-Step — Mordvin, Smyrna, Dabke & Baloch.

Keeps t7's unique 353-beat Kingston Roots-Dub / UK 2-Step / 11/8 Minimalism / Db-Phrygian Dub-Fog
world while wiring all 20/20 live z128 library patches via extends: mordvin-* x5, smyrna-* x5,
dabke-* x5, and baloch-* x5 (with SDE-3000 dub delay on smyrna-politiki) using non-max defaults.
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

    gaita_dub = [
        [(0.0, 1.5, 0.68), (2.25, 1.1, 0.62)],
        [(0.0, 1.25, 0.66), (1.75, 0.75, 0.60), (2.75, 0.9, 0.64)],
        [(0.5, 1.25, 0.64), (2.0, 1.4, 0.68)],
        [(0.0, 1.0, 0.68), (1.5, 1.0, 0.62), (2.75, 1.0, 0.66)],
    ]
    for bar in range(12):
        b0 = M1 + bar * 4
        r = ["C2,G2", "Ab2,Eb3", "F2,C3", "G2,D3"][(bar // 2) % 4]
        for off, d, v in gaita_dub[bar % 4]:
            t_konghou.seek(b0 + off)
            t_konghou.add(r, d, v)
    for bar in range(0, 12, 2):
        t_konghou.seek(M4 + bar * 3)
        t_konghou.add(["Db2,Ab2", "Cb2,Gb2", "Bb2,F3"][(bar // 2) % 3], 4.8, 0.22)
    for bar in range(9):
        b0 = M6 + bar * 4
        r = ["C2,G2", "Ab2,Eb3", "F2,C3", "G2,D3"][(bar // 2) % 4]
        fade = 1.0 - max(0, bar - 4) * 0.14
        for off, d, v in gaita_dub[(bar + 1) % 4]:
            t_konghou.seek(b0 + off)
            t_konghou.add(r, d, round(v * 0.85 * fade, 2))

    erke_m1 = [
        [(2.5, "G4", 0.75, 0.60), (3.5, "Eb4", 0.45, 0.54)],
        [(1.75, "Eb4", 0.90, 0.58), (3.0, "C4", 0.85, 0.62)],
        [(2.25, "F4", 0.75, 0.60), (3.25, "D4", 0.65, 0.58)],
        [(1.5, "G4", 0.80, 0.60), (2.75, "Bb4", 0.95, 0.64)],
    ]
    for idx, bar in enumerate(range(1, 12, 2)):
        b0 = M1 + bar * 4
        for off, p, d, v in erke_m1[idx % 4]:
            t_saung.seek(b0 + off)
            t_saung.add(p, d, v)
    erke_m3 = [
        [(1.5, "Eb4", 1.5, 0.60), (3.5, "G4", 1.6, 0.58)],
        [(2.0, "F4", 1.5, 0.58), (4.0, "Ab4", 1.2, 0.62)],
        [(1.0, "G4", 1.75, 0.60), (3.25, "Bb4", 1.75, 0.62)],
        [(2.0, "Ab4", 1.25, 0.60), (3.75, "Eb4", 1.4, 0.56)],
    ]
    for idx, bar in enumerate(range(0, 14, 2)):
        b0 = M3 + bar * 5.5
        for off, p, d, v in erke_m3[idx % 4]:
            t_saung.seek(b0 + off)
            t_saung.add(p, d, v)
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
    acc_11 = [(0, 3, 6, 9), (0, 2, 5, 8), (0, 3, 5, 8), (0, 2, 4, 7, 9)]
    for bar in range(14):
        b0 = M3 + bar * 5.5
        rot = bar % 11
        grp = acc_11[bar % 4]
        for k in range(11):
            if bar % 4 == 3 and k in (3, 8):
                continue
            p = cell_a[(k + rot) % 11]
            acc = 0.78 if k in grp else 0.56
            dur = 0.46 if k in grp else 0.36
            t_santur.seek(b0 + k * 0.5)
            t_santur.add(p, dur, acc)
    for bar in range(0, 12, 2):
        t_santur.seek(M4 + bar * 3)
        t_santur.add(["Db4,F4,Ab4", "Ebb4,Gb4,Bb4", "Cb4,Eb4,Gb4"][(bar // 2) % 3], 4.8, 0.22)

    frisc_2s = [
        [(0.5, "F5", 1.0, 0.62), (1.75, "G5", 0.50, 0.60), (2.5, "Ab5", 1.25, 0.66), (4.5, "G5", 0.75, 0.62), (5.75, "F5", 1.5, 0.60)],
        [(0.75, "G5", 1.0, 0.64), (2.0, "Bb5", 0.75, 0.66), (3.25, "Ab5", 1.25, 0.64), (5.0, "G5", 1.0, 0.62), (6.25, "Eb5", 1.0, 0.58)],
        [(0.5, "Eb5", 1.25, 0.62), (2.0, "F5", 0.75, 0.64), (3.0, "G5", 1.50, 0.66), (5.0, "F5", 0.75, 0.62), (6.0, "C5", 1.25, 0.58)],
        [(0.25, "C5", 1.0, 0.60), (1.5, "Eb5", 0.75, 0.64), (2.5, "G5", 1.25, 0.68), (4.25, "F5", 1.0, 0.64), (5.75, "D5", 1.5, 0.60)],
    ]
    for si, start in enumerate((M2, M5)):
        for bar in range(0, 18, 2):
            b0 = start + bar * 4
            for off, p, d, v in frisc_2s[(bar // 2 + si) % 4]:
                t_kamancheh.seek(b0 + off)
                t_kamancheh.add(p, d, v)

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

    cum_2s = [
        [(0.0, 0, 0.70), (1.0, 1, 0.66), (2.25, 2, 0.72), (3.25, 3, 0.68)],
        [(0.5, 1, 0.68), (1.5, 2, 0.72), (2.5, 0, 0.66), (3.5, 3, 0.70)],
        [(0.0, 2, 0.72), (0.75, 1, 0.64), (1.75, 3, 0.70), (2.75, 0, 0.68)],
        [(0.25, 0, 0.68), (1.25, 2, 0.70), (2.0, 3, 0.72), (3.0, 1, 0.68), (3.5, 2, 0.72)],
    ]
    for si, start in enumerate((M2, M5)):
        for bar in range(18):
            b0 = start + bar * 4
            notes = ["F4", "Ab4", "C5", "D5"]
            for off, idx, v in cum_2s[(bar + si) % 4]:
                t_cumbus.seek(b0 + off)
                t_cumbus.add(notes[(bar + idx) % 4], 0.32, v)

    # ------------------------------------------------------------------
    # 4. ALL 5 INLINE FRAMEPERC DRUMS (ghatam, tombak, riq, kanjira, pakhawaj)
    #    (Silent in M4 hushed Db-Phrygian Dub-Fog valley!)
    # ------------------------------------------------------------------
    t_ghatam = Lane()    # M1, M2, M5 & M6 roots-dub & 2-step terracotta clay pot
    t_tombak = Lane()    # M2 & M5 broken-beat goblet zarb accent
    t_riq = Lane()       # M1, M2, M5 & M6 hammered brass zill dub shimmer (live jingle)
    t_kanjira = Lane()   # M2 & M5 elastic gumki palm pitch-dip (live bend)
    t_pakhawaj = Lane()  # M1, M2, M5 & M6 Dhrupad barrel-drum dub anchor

    tam_dub = [
        [(0.0, "C4", 0.45, 0.68), (1.5, "G4", 0.35, 0.62), (2.25, "Eb4", 0.45, 0.70)],
        [(0.0, "Ab3", 0.45, 0.66), (1.25, "Eb4", 0.35, 0.64), (2.5, "G4", 0.40, 0.68), (3.5, "C4", 0.35, 0.62)],
        [(0.0, "F3", 0.45, 0.68), (1.75, "C4", 0.40, 0.66), (2.75, "Ab3", 0.40, 0.64)],
        [(0.0, "G3", 0.45, 0.68), (1.0, "D4", 0.35, 0.64), (2.0, "F4", 0.40, 0.70), (3.25, "D4", 0.35, 0.66)],
    ]
    for bar in range(12):
        b0 = M1 + bar * 4
        for off, p, d, v in tam_dub[bar % 4]:
            t_ghatam.seek(b0 + off)
            t_ghatam.add(p, d, v)
    tam_2s = [
        [(0.5, "F4", 0.38, 0.66), (1.75, "C5", 0.35, 0.64), (2.75, "Ab4", 0.40, 0.66)],
        [(0.25, "G4", 0.38, 0.64), (1.5, "D5", 0.35, 0.66), (2.5, "Bb4", 0.38, 0.64), (3.5, "G4", 0.32, 0.62)],
        [(0.5, "Eb4", 0.38, 0.66), (1.25, "Bb4", 0.35, 0.64), (2.5, "G4", 0.40, 0.68)],
        [(0.5, "C4", 0.38, 0.66), (1.75, "G4", 0.35, 0.66), (2.5, "Eb4", 0.35, 0.64), (3.25, "C5", 0.38, 0.68)],
    ]
    for si, start in enumerate((M2, M5)):
        for bar in range(18):
            b0 = start + bar * 4
            for off, p, d, v in tam_2s[(bar + si) % 4]:
                t_ghatam.seek(b0 + off)
                t_ghatam.add(p, d, v)
    for bar in range(9):
        b0 = M6 + bar * 4
        fade = 1.0 - max(0, bar - 4) * 0.14
        t_ghatam.seek(b0)
        t_ghatam.add(["C4", "Ab3", "F3", "G3"][(bar // 2) % 4], 0.55, round(0.64 * fade, 2))

    tomb_2s = [
        [(1.0, "C3", 0.68), (2.0, "F3", 0.70), (3.0, "Ab3", 0.68)],
        [(0.75, "C3", 0.66), (1.75, "Ab3", 0.70), (2.75, "F3", 0.68), (3.5, "C3", 0.66)],
        [(1.0, "F3", 0.70), (2.25, "Ab3", 0.72), (3.25, "C3", 0.68)],
        [(0.5, "C3", 0.66), (1.25, "F3", 0.70), (2.25, "Ab3", 0.72), (3.0, "F3", 0.70), (3.5, "G3", 0.72)],
    ]
    for si, start in enumerate((M2, M5)):
        for bar in range(18):
            b0 = start + bar * 4
            for off, p, v in tomb_2s[(bar + si) % 4]:
                t_tombak.seek(b0 + off)
                t_tombak.add(p, 0.24, v)

    riq_dub = [
        [(0.75, "G4", 0.60), (2.25, "C5", 0.64), (3.5, "Eb5", 0.62)],
        [(0.5, "C5", 0.62), (1.75, "Eb5", 0.64), (3.25, "G4", 0.62)],
        [(0.75, "Eb5", 0.62), (2.0, "G4", 0.60), (2.75, "C5", 0.66), (3.5, "Eb5", 0.64)],
        [(0.25, "G4", 0.60), (1.5, "C5", 0.64), (2.5, "Eb5", 0.66), (3.5, "G4", 0.64)],
    ]
    for bar in range(12):
        b0 = M1 + bar * 4
        for off, p, v in riq_dub[bar % 4]:
            t_riq.seek(b0 + off)
            t_riq.add(p, 0.18, v)
    riq_2s = [
        [(0.5, "F4", 0.62), (1.75, "C5", 0.66), (3.25, "Ab4", 0.64)],
        [(0.25, "C5", 0.64), (1.5, "Ab4", 0.64), (2.75, "F4", 0.66), (3.5, "C5", 0.66)],
        [(0.75, "Ab4", 0.64), (2.0, "C5", 0.68), (3.0, "F4", 0.64)],
        [(0.5, "F4", 0.64), (1.25, "Ab4", 0.62), (2.25, "C5", 0.68), (3.25, "Eb5", 0.68)],
    ]
    for si, start in enumerate((M2, M5)):
        for bar in range(18):
            b0 = start + bar * 4
            for off, p, v in riq_2s[(bar + si) % 4]:
                t_riq.seek(b0 + off)
                t_riq.add(p, 0.18, v)
    for bar in range(8):
        b0 = M6 + bar * 4
        fade = 1.0 - max(0, bar - 4) * 0.16
        t_riq.seek(b0 + (2.25 if bar % 2 == 0 else 1.75))
        t_riq.add("C5" if bar % 2 == 0 else "Eb5", 0.18, round(0.60 * fade, 2))

    kanj_2s = [
        [(0.75, "F2", 0.42, 0.72), (2.75, "C3", 0.38, 0.68)],
        [(0.5, "Ab2", 0.40, 0.70), (2.25, "F2", 0.42, 0.72), (3.25, "C3", 0.35, 0.68)],
        [(0.75, "F2", 0.42, 0.74), (1.75, "C3", 0.36, 0.68), (3.0, "G2", 0.38, 0.70)],
        [(0.25, "C3", 0.36, 0.68), (1.5, "F2", 0.42, 0.74), (2.75, "Ab2", 0.38, 0.72)],
    ]
    for si, start in enumerate((M2, M5)):
        for bar in range(18):
            b0 = start + bar * 4
            for off, p, d, v in kanj_2s[(bar + si) % 4]:
                t_kanjira.seek(b0 + off)
                t_kanjira.add(p, d, v)

    pakh_dub = [
        [(0.0, "C1", 0.90, 0.78)],
        [(0.0, "C1", 0.80, 0.78), (2.5, "G1", 0.65, 0.72)],
        [(0.0, "Ab1", 0.85, 0.76), (3.0, "G1", 0.55, 0.72)],
        [(0.0, "C1", 0.80, 0.80), (1.75, "F1", 0.55, 0.70), (3.0, "G1", 0.55, 0.74)],
    ]
    for bar in range(12):
        b0 = M1 + bar * 4
        for off, p, d, v in pakh_dub[bar % 4]:
            t_pakhawaj.seek(b0 + off)
            t_pakhawaj.add(p, d, v)
    pakh_2s = [
        [(0.0, "F1", 0.80, 0.78)],
        [(0.0, "F1", 0.75, 0.78), (2.25, "C2", 0.55, 0.72)],
        [(0.0, "Eb1", 0.80, 0.76), (2.75, "C2", 0.50, 0.72)],
        [(0.0, "F1", 0.75, 0.80), (1.5, "Ab1", 0.50, 0.72), (3.0, "C2", 0.55, 0.76)],
    ]
    for si, start in enumerate((M2, M5)):
        for bar in range(18):
            b0 = start + bar * 4
            for off, p, d, v in pakh_2s[(bar + si) % 4]:
                t_pakhawaj.seek(b0 + off)
                t_pakhawaj.add(p, d, v)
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
    for si, start in enumerate((M2, M5)):
        for bar in range(18):
            b0 = start + bar * 4
            r = ["F1", "G1", "Eb1", "C1"][(bar // 2) % 4]
            r_hi = ["F2", "G2", "Eb2", "C2"][(bar // 2) % 4]
            t_sub.seek(b0)
            t_sub.add(r, 0.75, 0.92)
            if bar % 4 == 3:
                t_sub.seek(b0 + 1.25)
                t_sub.add(r_hi, 0.65, 0.84)
                t_sub.seek(b0 + 2.25)
                t_sub.add(r, 0.75, 0.88)
                t_sub.seek(b0 + 3.25)
                t_sub.add("G1" if si == 0 else "Bb1", 0.55, 0.82)
            elif bar % 2 == 1:
                t_sub.seek(b0 + 1.75)
                t_sub.add(r, 0.90, 0.88)
                t_sub.seek(b0 + 3.0)
                t_sub.add(r_hi, 0.65, 0.80)
            else:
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

    dub_bars = [
        [(0.0, "F#4", 0.56), (0.5, "F#4", 0.42), (1.0, "F#4", 0.52), (2.0, "C2,D3", 0.96), (2.5, "F#4", 0.48), (3.0, "F#4", 0.54), (3.5, "C2", 0.72), (3.75, "A4", 0.50)],
        [(0.0, "F#4", 0.52), (0.75, "C2", 0.64), (1.25, "F#4", 0.46), (2.0, "C2,D3", 0.94), (2.75, "D3", 0.52), (3.25, "F#4", 0.56), (3.75, "A4", 0.54)],
        [(0.0, "C2,F#4", 0.82), (0.5, "F#4", 0.44), (1.5, "A4", 0.52), (2.0, "C2,D3", 0.98), (2.5, "F#4", 0.48), (3.0, "D3", 0.60), (3.5, "C2", 0.74)],
        [(0.0, "F#4", 0.54), (0.5, "D3", 0.48), (1.0, "F#4", 0.52), (1.75, "C2", 0.76), (2.0, "C2,D3", 0.96), (2.75, "F#4", 0.52), (3.25, "D3", 0.68), (3.5, "D3", 0.78), (3.75, "A4", 0.66)],
    ]
    for bar in range(12):
        b0 = M1 + bar * 4
        for off, p, v in dub_bars[bar % 4]:
            t_dubkit.seek(b0 + off)
            t_dubkit.add(p, 0.20, v)
    dub_coda = [
        [(0.0, "F#4", 0.54), (2.0, "C2,D3", 0.94), (3.0, "F#4", 0.50), (3.5, "C2", 0.68)],
        [(0.0, "C2", 0.78), (1.5, "F#4", 0.48), (2.0, "D3", 0.90), (3.25, "A4", 0.52)],
        [(0.0, "F#4", 0.52), (1.0, "C2", 0.66), (2.0, "C2,D3", 0.92), (3.5, "D3", 0.56)],
    ]
    for bar in range(9):
        b0 = M6 + bar * 4
        fade = 1.0 - max(0, bar - 4) * 0.14
        for off, p, v in dub_coda[bar % 3]:
            t_dubkit.seek(b0 + off)
            t_dubkit.add(p, 0.20, round(v * fade, 2))

    twostep_bars = [
        [(0.00, "C2", 0.98), (0.375, "F#4", 0.52), (0.75, "A4", 0.62), (1.00, "D3", 0.96), (1.375, "F#4", 0.50), (1.75, "C2", 0.78), (2.25, "F#4", 0.56), (2.50, "C2", 0.90), (3.00, "D3", 0.96), (3.375, "F#4", 0.52), (3.625, "D3", 0.48), (3.75, "A4", 0.64)],
        [(0.00, "C2", 0.96), (0.50, "F#4", 0.54), (1.00, "D3", 0.94), (1.25, "D3", 0.44), (1.625, "C2", 0.84), (2.00, "F#4", 0.50), (2.375, "A4", 0.60), (2.75, "C2", 0.86), (3.00, "D3", 0.96), (3.50, "F#4", 0.54), (3.75, "C2", 0.74)],
        [(0.00, "C2,F#4", 0.98), (0.375, "F#4", 0.48), (0.75, "C2", 0.80), (1.00, "D3", 0.96), (1.50, "A4", 0.64), (1.875, "D3", 0.46), (2.25, "C2", 0.88), (2.625, "F#4", 0.54), (3.00, "D3", 0.96), (3.375, "A4", 0.62), (3.75, "F#4", 0.50)],
        [(0.00, "C2", 0.98), (0.375, "D3", 0.48), (0.75, "A4", 0.64), (1.00, "D3", 0.96), (1.375, "C2", 0.80), (1.75, "F#4", 0.56), (2.25, "D3", 0.64), (2.50, "C2", 0.92), (2.875, "D3", 0.70), (3.00, "D3", 0.98), (3.375, "D3", 0.76), (3.625, "C2", 0.82), (3.75, "A4", 0.72)],
    ]
    for si, start in enumerate((M2, M5)):
        for bar in range(18):
            b0 = start + bar * 4
            pat = twostep_bars[(bar + si * 2) % 4]
            for off, p, v in pat:
                t_2stepkit.seek(b0 + off)
                t_2stepkit.add(p, 0.10, v)

    # ------------------------------------------------------------------
    # 6. COMPOSITIONAL FEATURE: SDE-3000 DUB ECHO SUROZ + SHABBABA COUNTER-VOICE
    #    M1/M6: spacious Kingston dub horn/bowed calls on off-beat echo pockets
    #    M2b/M5b: dotted-eighth (0.75b) UK 2-step syncopated counterpoint riff
    #    M3: 5-against-11 (2.5b) polyrhythmic phasing melody over 11/8 cells
    #    M4: hushed Db-Phrygian dub-fog reed sighs
    # ------------------------------------------------------------------
    t_dubecho = Lane()
    m1_calls = [
        [(1.5, "G4", 0.65, 0.72), (2.5, "Eb4", 0.55, 0.68), (3.5, "C4", 0.45, 0.70)],
        [(2.0, "Ab4", 0.75, 0.74), (3.25, "G4", 0.60, 0.70)],
        [(1.5, "F4", 0.60, 0.72), (2.75, "D4", 0.55, 0.68), (3.5, "G4", 0.45, 0.74)],
    ]
    for bar in range(0, 12, 2):
        b0 = M1 + bar * 4
        for off, p_n, d_n, v_n in m1_calls[(bar // 2) % 3]:
            t_dubecho.seek(b0 + off)
            t_dubecho.add(p_n, d_n, v_n)

    # M2b: UK 2-step dotted-eighth (0.75b) syncopated counterpoint
    twostep_notes = ["C5", "Bb4", "Ab4", "G4", "F4", "Ab4", "Bb4", "C5", "Eb5", "D5"]
    pos = M2 + 32.0
    idx = 0
    while pos + 0.55 <= M2 + 71.0:
        t_dubecho.seek(pos)
        t_dubecho.add(twostep_notes[idx % len(twostep_notes)], 0.52, 0.78 if idx % 3 == 0 else 0.70)
        pos += 0.75 if (idx % 4 != 3) else 1.25
        idx += 1

    # M3 (11/8): expanded 5-against-11 (2.5b) two-register call-and-response across bars 2..13
    m3_notes = [
        "Eb5", "G4", "C5", "Ab4", "F5", "Bb4", "D5", "G4",
        "Eb5", "C5", "Ab5", "F4", "G5", "D5", "C5", "Bb4",
    ]
    pos = M3 + 2 * 5.5
    idx = 0
    while pos + 1.4 <= M4 - 1.0:
        t_dubecho.seek(pos)
        dur = 1.45 if idx % 4 == 0 else (0.95 if idx % 4 == 2 else 1.20)
        vel = 0.80 if idx % 4 == 0 else (0.72 if idx % 2 == 0 else 0.64)
        t_dubecho.add(m3_notes[idx % len(m3_notes)], dur, vel)
        pos += 2.5
        idx += 1

    # M4: hushed Db-Phrygian dub-fog sighs
    for i, p_n in enumerate(["Ab4", "Gb4", "F4", "Db4"]):
        t_dubecho.seek(M4 + i * 9 + 2.0)
        t_dubecho.add(p_n, 3.2, 0.24)

    # M5b: climactic C-minor / harmonic-minor soaring SDE-3000 dub-solo cascade
    m5_climax = [
        "G5", "Eb5", "D5", "C5", "B4", "C5", "Eb5", "F5",
        "G5", "Ab5", "G5", "F5", "Eb5", "D5", "C5", "G4",
    ]
    pos = M5 + 24.0
    idx = 0
    while pos + 0.55 <= M5 + 71.0:
        t_dubecho.seek(pos)
        p_note = m5_climax[idx % len(m5_climax)]
        dur = 0.62 if idx % 4 == 0 else 0.44
        vel = 0.84 if idx % 4 == 0 else (0.76 if idx % 2 == 0 else 0.68)
        t_dubecho.add(p_note, dur, vel)
        pos += 0.75 if (idx % 5 != 4) else 1.00
        idx += 1

    # M6: fading dub echo calls stopping cleanly by beat 339
    for bar in range(0, 8, 2):
        b0 = M6 + bar * 4
        fade = max(0.36, 0.72 - bar * 0.06)
        for off, p_n, d_n, v_n in m1_calls[(bar // 2) % 3]:
            if b0 + off + d_n <= M6 + 34.0:
                t_dubecho.seek(b0 + off)
                t_dubecho.add(p_n, d_n, round(v_n * fade, 2))

    # 24th track: SDE-3000 tsonga-mbila + burma-pattala through-composed evolving dub/2-step counterpoint (M4 kept hushed)
    t_barvar = Lane()
    # M1 (0..48b, 4/4 @ 70 bpm): 12 non-repeating dub-skank & bell-wood stabs with rotating syncopations
    m1_pats = [
        [(0.75, "G4", 0.50, 0.78), (2.50, "Eb5", 0.75, 0.82)],
        [(0.25, "C5", 0.50, 0.76), (1.75, "Bb4", 0.50, 0.74), (3.25, "G4", 0.50, 0.80)],
        [(1.25, "Ab4", 0.75, 0.80), (2.75, "F5", 0.75, 0.84)],
        [(0.50, "D5", 0.50, 0.78), (2.00, "B4", 0.50, 0.74), (3.50, "G5", 0.40, 0.84)],
        [(1.50, "C5", 0.50, 0.82), (2.25, "Eb5", 0.50, 0.78), (3.00, "G5", 0.75, 0.86)],
        [(0.00, "F4", 0.75, 0.76), (1.75, "Ab4", 0.50, 0.78), (2.75, "C5", 0.75, 0.82)],
    ]
    for bar in range(12):
        b0 = M1 + bar * 4.0
        pat = m1_pats[bar % 6]
        shift = 0.25 if bar >= 6 else 0.0
        for off, pt, d, v in pat:
            t_barvar.seek(b0 + min(3.5, off + shift))
            t_barvar.add(pt, d, v if bar % 2 == 0 else v * 0.92)
    # M2 (48..120b, 4/4 @ 140 bpm): 18 bars of evolving UK 2-step kurumkuzhal+requinta fills with fifth dyads
    m2_scale = ["C5", "D5", "Eb5", "F5", "G5", "Ab5", "Bb5", "C6"]
    m2_dyads = ["C5,G5", "Eb5,Bb5", "F5,C6", "G5,D6", "Ab5,Eb6", "Bb5,F6"]
    m2_offs = [
        [0.50, 1.75, 3.25], [0.00, 1.25, 2.50, 3.50], [0.75, 2.25, 3.00],
        [0.25, 1.50, 2.75], [1.00, 2.00, 3.25], [0.50, 1.25, 2.75, 3.50],
    ]
    for bar in range(18):
        b0 = M2 + bar * 4.0
        offs = m2_offs[bar % 6]
        for j, off in enumerate(offs):
            t_barvar.seek(b0 + off)
            if j == 0 and bar >= 6 and bar % 2 == 0:
                pt = m2_dyads[(bar // 2) % len(m2_dyads)]
            else:
                pt = m2_scale[(bar * 3 + j * 2) % len(m2_scale)]
            t_barvar.add(pt, 0.42, 0.76 + 0.04 * ((bar + j) % 3))
    # M3 (120..197b, 11/8 @ 116 bpm, 14 bars x 5.5b): rotating 3+3+3+2 & 2+3+3+3 minimalist dyad counterpoint
    m3_scale = ["F4", "G4", "Ab4", "Bb4", "C5", "D5", "Eb5", "F5"]
    m3_dyads = ["F4,C5", "G4,D5", "Ab4,Eb5", "Bb4,F5", "C5,G5", "D5,Ab5", "Eb5,Bb5", "F5,C6"]
    for bar in range(14):
        b0 = M3 + bar * 5.5
        grid = [0.0, 1.5, 3.0, 4.5] if bar % 3 == 0 else ([0.5, 2.0, 3.5, 4.75] if bar % 3 == 1 else [1.0, 2.25, 3.75, 4.5])
        for j, off in enumerate(grid):
            t_barvar.seek(b0 + off)
            idx_m = (bar * 2 + j * 3) % len(m3_scale)
            note = m3_dyads[idx_m] if (j == 0 and bar >= 4) else m3_scale[idx_m]
            t_barvar.add(note, 0.52, 0.76 + 0.04 * (j % 3))
    # M4 (197..233b): SACRED HUSHED DUB-FOG (zero notes -> preserves 33.8 dB valley!)
    # M5 (233..305b, 4/4 @ 140 bpm): inverted & ascending UK 2-step garage turnaround + C-harmonic-minor stabs
    m5_stabs = ["B4,F5", "G5,D6", "Ab5,Eb6", "B5,D6"]
    for bar in range(18):
        b0 = M5 + bar * 4.0
        offs = m2_offs[(bar + 3) % 6]
        for j, off in enumerate(offs):
            t_barvar.seek(b0 + off)
            if j == len(offs) - 1 and bar % 3 == 2:
                pt = m5_stabs[(bar // 3) % len(m5_stabs)]
            else:
                pt = m2_scale[(len(m2_scale) - 1 - (bar * 2 + j)) % len(m2_scale)]
            t_barvar.add(pt, 0.45, 0.78 + 0.03 * ((bar + j) % 3))
    # M6 (305..353b, 4/4 @ 70 bpm): fading dub coda resolving cleanly by beat 341
    for bar in range(9):
        b0 = M6 + bar * 4.0
        pat = m1_pats[(bar + 2) % 6]
        fade = max(0.42, 0.80 - 0.04 * bar)
        for off, pt, d, _ in pat:
            if b0 + off + d > END - 11.0:
                break
            t_barvar.seek(b0 + off)
            t_barvar.add(pt, d, fade)

    return {
        "meta": {
            "title": "Lanna, Lozi, Toraja, Sami & Assam Dub — SDE-3000 Polyrhythm",
            "artist": "chirpers",
            "album": "Demo Tape",
            "track": 7,
        },
        "about": (
            "Demo Tape t7 v37 (live z135 pin a1b2c24f roll): C-Minor Kingston Dub, UK 2-Step & "
            "11/8 Minimalism across all 25/25 live z135 instruments (lanna, lozi, toraja, sami, "
            "assam via live library patch extends and paired acoustic layers; 0 legacy layers), "
            "pairing Lozi silimba + Sami fadno and Lanna pinpia + Assam pepa on SDE-3000 dub echoes."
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
            {
                "name": "dub-lanna-salo-toraja-gesok",
                "gain": "-4.6dB",
                "pan": -0.22,
                "auto": {"sw": {"points": pts_list([(0, 0.22), (96, 0.78), (192, 0.18), (288, 0.80), (353, 0.35)])}},
                "patch": {
                    "extends": "lanna-salo",
                    "synth": {
                        "layers": [
                            {"type": "lanna", "level": 0.60, "lanna": {"kind": "salo", "lanna": {"value": 0.46, "mod": [{"src": "auto.sw", "amount": 0.24}]}, "teak": 0.58, "bite": 0.50, "temple": 0.48, "sustain": 0.68, "spread": 0.52}},
                            {"type": "toraja", "level": 0.46, "toraja": {"kind": "gesok", "tongkonan": 0.44, "sustain": 0.66, "spread": 0.54, "rambu": 0.52, "bite": 0.48, "nangka": 0.58}},
                        ],
                        "amp": "a=6ms d=190ms s=0.76 r=175ms",
                    },
                },
                "score": t_g1.finish(),
            },
            {
                "name": "lead-lanna-seung-assam-tokari",
                "gain": "-3.2dB",
                "pan": 0.22,
                "auto": {"sw": {"points": pts_list([(0, 0.30), (104, 0.78), (200, 0.32), (296, 0.80), (353, 0.40)])}},
                "patch": {
                    "extends": "lanna-seung",
                    "synth": {
                        "layers": [
                            {"type": "lanna", "level": 0.60, "lanna": {"kind": "seung", "lanna": {"value": 0.46, "mod": [{"src": "auto.sw", "amount": 0.24}]}, "teak": 0.58, "bite": 0.52, "temple": 0.46, "sustain": 0.66, "spread": 0.54}},
                            {"type": "assam", "level": 0.46, "assam": {"kind": "tokari", "majuli": 0.44, "sustain": 0.64, "spread": 0.54, "bihu": 0.52, "bite": 0.50, "kansa": 0.56}},
                        ],
                        "amp": "a=4ms d=170ms s=0.76 r=160ms",
                    },
                },
                "score": t_g2.finish(),
            },
            {
                "name": "twostep-lanna-pijum-sami-fadno",
                "gain": "-3.0dB",
                "pan": -0.34,
                "patch": {
                    "extends": "lanna-pijum",
                    "synth": {
                        "layers": [
                            {"type": "lanna", "level": 0.58, "lanna": {"kind": "pijum", "lanna": 0.52, "teak": 0.56, "bite": 0.48, "temple": 0.48, "sustain": 0.68, "spread": 0.50}},
                            {"type": "sami", "level": 0.50, "sami": {"kind": "fadno", "vidda": 0.44, "sustain": 0.64, "spread": 0.54, "joik": 0.52, "bite": 0.48, "birch": 0.58}},
                        ],
                        "amp": "a=8ms d=175ms s=0.78 r=165ms",
                    },
                },
                "score": t_g3.finish(),
            },
            {
                "name": "phase-lozi-silimba-assam-pepa",
                "gain": "-3.0dB",
                "pan": 0.34,
                "patch": {
                    "extends": "lozi-silimba",
                    "synth": {
                        "layers": [
                            {"type": "lozi", "level": 0.58, "lozi": {"kind": "silimba", "lozi": 0.54, "calabash": 0.58, "bite": 0.50, "zambezi": 0.48, "sustain": 0.66, "spread": 0.54}},
                            {"type": "assam", "level": 0.48, "assam": {"kind": "pepa", "majuli": 0.44, "sustain": 0.64, "spread": 0.54, "bihu": 0.50, "bite": 0.48, "kansa": 0.56}},
                        ],
                        "amp": "a=6ms d=170ms s=0.76 r=160ms",
                    },
                },
                "score": t_g4.finish(),
            },
            {
                "name": "twostep-lanna-pinpia-sami-guovssahas",
                "gain": "-3.0dB",
                "pan": -0.26,
                "auto": {"sw": {"points": pts_list([(0, 0.30), (140, 0.78), (270, 0.76), (353, 0.40)])}},
                "patch": {
                    "extends": "lanna-pinpia",
                    "synth": {
                        "layers": [
                            {"type": "lanna", "level": 0.58, "lanna": {"kind": "pinpia", "lanna": {"value": 0.46, "mod": [{"src": "auto.sw", "amount": 0.24}]}, "teak": 0.58, "bite": 0.50, "temple": 0.48, "sustain": 0.68, "spread": 0.54}},
                            {"type": "sami", "level": 0.46, "sami": {"kind": "guovssahas", "vidda": 0.44, "sustain": 0.66, "spread": 0.56, "joik": 0.50, "bite": 0.46, "birch": 0.58}},
                        ],
                        "amp": "a=4ms d=170ms s=0.76 r=165ms",
                    },
                },
                "score": t_baroque.finish(),
            },
            {"name": "phase-lozi-kangombio-lead", "gain": "-1.2dB", "pan": -0.18, "patch": {"extends": "lozi-kangombio"}, "score": t_paraguay.finish()},
            {
                "name": "dub-toraja-pompang-lanna-pijum-chords",
                "gain": "-4.4dB",
                "pan": 0.0,
                "patch": {
                    "extends": "toraja-pompang",
                    "synth": {
                        "layers": [
                            {"type": "toraja", "level": 0.58, "toraja": {"kind": "pompang", "tongkonan": 0.46, "sustain": 0.68, "spread": 0.54, "rambu": 0.50, "bite": 0.44, "nangka": 0.58}},
                            {"type": "lanna", "level": 0.48, "lanna": {"kind": "pijum", "lanna": 0.50, "teak": 0.58, "bite": 0.44, "temple": 0.50, "sustain": 0.70, "spread": 0.52}},
                        ],
                        "amp": "a=12ms d=210ms s=0.80 r=190ms",
                    },
                },
                "score": t_konghou.finish(),
            },
            {
                "name": "dub-sami-boska-sde3000",
                "gain": "+0.8dB",
                "pan": 0.14,
                "patch": {
                    "extends": "sami-boska",
                    "fx": ["echobox kind=sde3000 time=0.38 feedback=0.44 mod_depth=0.30 tone=0.62 spread=0.72 mix=0.42"],
                },
                "score": t_saung.finish(),
            },
            {"name": "dub-toraja-lembang-pads", "gain": "-1.8dB", "pan": -0.20, "patch": {"extends": "toraja-lembang"}, "score": t_clarsach.finish()},
            {
                "name": "phase-lanna-pinpia-lozi-kangombio-cascade",
                "gain": "-1.4dB",
                "pan": 0.28,
                "auto": {"dr": {"points": pts_list([(0, 0.30), (140, 0.76), (250, 0.38), (320, 0.78), (353, 0.42)])}},
                "patch": {
                    "extends": "lanna-pinpia",
                    "synth": {
                        "layers": [
                            {"type": "lanna", "level": 0.58, "lanna": {"kind": "pinpia", "lanna": {"value": 0.46, "mod": [{"src": "auto.dr", "amount": 0.24}]}, "teak": 0.58, "bite": 0.50, "temple": 0.48, "sustain": 0.68, "spread": 0.56}},
                            {"type": "lozi", "level": 0.48, "lozi": {"kind": "kangombio", "lozi": 0.54, "calabash": 0.54, "bite": 0.50, "zambezi": 0.48, "sustain": 0.68, "spread": 0.54}},
                        ],
                        "amp": "a=3ms d=180ms s=0.74 r=170ms",
                    },
                },
                "score": t_santur.finish(),
            },
            {
                "name": "twostep-assam-xutuli-lanna-salo-solo",
                "gain": "-0.8dB",
                "pan": -0.32,
                "auto": {"pr": {"points": pts_list([(0, 0.25), (140, 0.76), (260, 0.74), (353, 0.40)])}},
                "patch": {
                    "extends": "assam-xutuli",
                    "synth": {
                        "layers": [
                            {"type": "assam", "level": 0.56, "assam": {"kind": "xutuli", "majuli": 0.44, "sustain": 0.66, "spread": 0.54, "bihu": {"value": 0.46, "mod": [{"src": "auto.pr", "amount": 0.24}]}, "bite": 0.48, "kansa": 0.56}},
                            {"type": "lanna", "level": 0.50, "lanna": {"kind": "salo", "lanna": 0.50, "teak": 0.58, "bite": 0.50, "temple": 0.48, "sustain": 0.68, "spread": 0.54}},
                        ],
                        "amp": "a=6ms d=175ms s=0.78 r=165ms",
                    },
                },
                "score": t_kamancheh.finish(),
            },
            {"name": "phase-sami-boska-drone", "gain": "+2.2dB", "pan": -0.14, "patch": {"extends": "sami-boska"}, "score": t_rebab.finish()},
            {"name": "valley-assam-pepa-counter", "gain": "+1.0dB", "pan": 0.18, "patch": {"extends": "assam-pepa"}, "score": t_tanbur.finish()},
            {"name": "twostep-lozi-ngongi-counter", "gain": "+0.6dB", "pan": -0.22, "patch": {"extends": "lozi-ngongi"}, "score": t_cumbus.finish()},
            {
                "name": "dub-lozi-namalwa-toraja-gandang",
                "gain": "-0.6dB",
                "pan": -0.36,
                "patch": {
                    "extends": "lozi-namalwa",
                    "synth": {
                        "layers": [
                            {"type": "lozi", "level": 0.60, "lozi": {"kind": "namalwa", "lozi": 0.56, "calabash": 0.58, "bite": 0.50, "zambezi": 0.48, "sustain": 0.64, "spread": 0.50}},
                            {"type": "toraja", "level": 0.50, "toraja": {"kind": "gandang", "tongkonan": 0.44, "sustain": 0.62, "spread": 0.50, "rambu": 0.52, "bite": 0.50, "nangka": 0.58}},
                        ],
                        "amp": "a=3ms d=175ms s=0.70 r=160ms",
                    },
                },
                "score": t_ghatam.finish(),
            },
            {
                "name": "twostep-lanna-klongsabat-sami-goavddis",
                "gain": "-3.2dB",
                "pan": 0.36,
                "auto": {"sw": {"points": pts_list([(0, 0.35), (140, 0.78), (260, 0.74), (353, 0.40)])}},
                "patch": {
                    "extends": "lanna-klongsabat",
                    "synth": {
                        "layers": [
                            {"type": "lanna", "level": 0.60, "lanna": {"kind": "klongsabat", "lanna": {"value": 0.46, "mod": [{"src": "auto.sw", "amount": 0.22}]}, "teak": 0.60, "bite": 0.54, "temple": 0.48, "sustain": 0.66, "spread": 0.52}},
                            {"type": "sami", "level": 0.48, "sami": {"kind": "goavddis", "vidda": 0.44, "sustain": 0.62, "spread": 0.52, "joik": 0.52, "bite": 0.50, "birch": 0.58}},
                        ],
                        "amp": "a=2ms d=170ms s=0.68 r=155ms",
                    },
                },
                "score": t_tombak.finish(),
            },
            {
                "name": "dub-sami-riemna-lozi-ngongi-bhortaal",
                "gain": "+3.0dB",
                "pan": -0.42,
                "patch": {
                    "extends": "sami-riemna",
                    "synth": {
                        "layers": [
                            {"type": "sami", "level": 0.56, "sami": {"kind": "riemna", "vidda": 0.44, "sustain": 0.62, "spread": 0.56, "joik": 0.52, "bite": 0.50, "birch": 0.56}},
                            {"type": "lozi", "level": 0.52, "lozi": {"kind": "ngongi", "lozi": 0.54, "calabash": 0.54, "bite": 0.50, "zambezi": 0.48, "sustain": 0.64, "spread": 0.56}},
                            {"type": "assam", "level": 0.36, "assam": {"kind": "bhortaal", "majuli": 0.44, "sustain": 0.60, "spread": 0.54, "bihu": 0.50, "bite": 0.48, "kansa": 0.54}},
                        ],
                        "amp": "a=2ms d=165ms s=0.66 r=155ms",
                    },
                },
                "score": t_riq.finish(),
            },
            {
                "name": "twostep-assam-bihudhol-lozi-namalwa-karombi",
                "gain": "-0.6dB",
                "pan": 0.42,
                "patch": {
                    "extends": "assam-bihudhol",
                    "synth": {
                        "layers": [
                            {"type": "assam", "level": 0.56, "assam": {"kind": "bihudhol", "majuli": 0.44, "sustain": 0.62, "spread": 0.54, "bihu": 0.52, "bite": 0.52, "kansa": 0.56}},
                            {"type": "lozi", "level": 0.50, "lozi": {"kind": "namalwa", "lozi": 0.54, "calabash": 0.56, "bite": 0.50, "zambezi": 0.48, "sustain": 0.64, "spread": 0.52}},
                            {"type": "toraja", "level": 0.38, "toraja": {"kind": "karombi", "tongkonan": 0.44, "sustain": 0.60, "spread": 0.54, "rambu": 0.50, "bite": 0.50, "nangka": 0.54}},
                        ],
                        "amp": "a=2ms d=165ms s=0.66 r=155ms",
                    },
                },
                "score": t_kanjira.finish(),
            },
            {
                "name": "dub-lozi-maoma-lanna-klongsabat-goavddis",
                "gain": "-4.6dB",
                "pan": 0.0,
                "patch": {
                    "extends": "lozi-maoma",
                    "synth": {
                        "layers": [
                            {"type": "lozi", "level": 0.62, "lozi": {"kind": "maoma", "lozi": 0.54, "calabash": 0.60, "bite": 0.52, "zambezi": 0.46, "sustain": 0.62, "spread": 0.46}},
                            {"type": "lanna", "level": 0.52, "lanna": {"kind": "klongsabat", "lanna": 0.52, "teak": 0.60, "bite": 0.52, "temple": 0.48, "sustain": 0.64, "spread": 0.46}},
                            {"type": "sami", "level": 0.38, "sami": {"kind": "goavddis", "vidda": 0.42, "sustain": 0.60, "spread": 0.48, "joik": 0.50, "bite": 0.48, "birch": 0.56}},
                        ],
                        "amp": "a=2ms d=180ms s=0.68 r=160ms",
                    },
                },
                "score": t_pakhawaj.finish(),
            },
            {
                "name": "sub-bass-lozi-maoma-assam-bihudhol",
                "gain": "-7.2dB",
                "pan": 0.0,
                "patch": {
                    "extends": "lozi-maoma",
                    "synth": {
                        "layers": [
                            {"type": "osc", "wave": "sine", "level": 0.70},
                            {"type": "ebass", "level": 0.45, "ebass": {"kind": "pbass", "tone": 0.34, "growl": 0.14}},
                            {"type": "lozi", "level": 0.34, "lozi": {"kind": "maoma", "lozi": 0.50, "calabash": 0.60, "bite": 0.48, "zambezi": 0.44, "sustain": 0.60, "spread": 0.34}},
                            {"type": "assam", "level": 0.34, "assam": {"kind": "bihudhol", "majuli": 0.40, "sustain": 0.60, "spread": 0.34, "bihu": 0.50, "bite": 0.48, "kansa": 0.56}},
                        ],
                        "amp": "a=3ms d=180ms s=0.72 r=150ms",
                    },
                },
                "score": t_sub.finish(),
            },
            {
                "name": "dub-sde3000-lozi-silimba-sami-fadno-echo",
                "gain": "-0.8dB",
                "pan": -0.28,
                "patch": {
                    "extends": "lozi-silimba",
                    "synth": {
                        "layers": [
                            {"type": "lozi", "level": 0.58, "lozi": {"kind": "silimba", "lozi": {"value": 0.44, "mod": [{"src": "auto.x", "amount": 0.26}]}, "calabash": 0.58, "bite": 0.50, "zambezi": 0.48, "sustain": 0.66, "spread": 0.56}},
                            {"type": "sami", "level": 0.52, "sami": {"kind": "fadno", "vidda": 0.44, "sustain": 0.64, "spread": 0.56, "joik": {"value": 0.46, "mod": [{"src": "auto.x", "amount": 0.24}]}, "bite": 0.48, "birch": 0.58}},
                        ],
                        "amp": "a=4ms d=170ms s=0.76 r=160ms",
                    },
                    "fx": ["echobox kind=sde3000 time=0.36 feedback=0.42 mod_depth=0.28 tone=0.64 spread=0.72 mix=0.40"],
                },
                "auto": {"x": {"points": pts_list([(0, 0.30), (80, 0.80), (155, 0.84), (210, 0.26), (270, 0.84), (353, 0.38)])}},
                "score": t_dubecho.finish(),
            },
            {"name": "dub-kit-tr808", "gain": "-2.4dB", "pan": 0.0, "patch": {"extends": "drumbox-tr808"}, "score": t_dubkit.finish()},
            {
                "name": "dub-lanna-pinpia-assam-pepa-barvar",
                "gain": "-1.2dB",
                "pan": -0.26,
                "auto": {"sw": {"points": pts_list([(0, 0.34), (48, 0.78), (120, 0.84), (197, 0.24), (233, 0.84), (305, 0.46), (353, 0.32)])}},
                "patch": {
                    "extends": "lanna-pinpia",
                    "synth": {
                        "layers": [
                            {"type": "lanna", "level": 0.58, "lanna": {"kind": "pinpia", "lanna": {"value": 0.44, "mod": [{"src": "auto.sw", "amount": 0.26}]}, "teak": 0.58, "bite": 0.50, "temple": 0.48, "sustain": 0.66, "spread": 0.56}},
                            {"type": "assam", "level": 0.52, "assam": {"kind": "pepa", "majuli": 0.44, "sustain": 0.64, "spread": 0.56, "bihu": {"value": 0.46, "mod": [{"src": "auto.sw", "amount": 0.24}]}, "bite": 0.50, "kansa": 0.56}},
                        ],
                        "amp": "a=3ms d=165ms s=0.72 r=155ms",
                    },
                    "fx": ["echobox kind=sde3000 time=0.32 feedback=0.38 mod_depth=0.26 tone=0.64 spread=0.72 mix=0.36"],
                },
                "score": t_barvar.finish(),
            },
            {"name": "twostep-kit-compex", "gain": "-2.4dB", "pan": 0.0, "patch": {"extends": "drumbox-tr909", "fx": ["limitbox kind=compex drive=0.70 release=0.42 tone=0.62 iron=0.74 spread=0.52 mix=0.84"]}, "score": t_2stepkit.finish()},
        ],
        "master": {
            "gain": "0.0dB",
            "fx": [
                "gain gain=-2.2dB",
                "filter kind=hp cutoff=30Hz",
                "filter kind=lowshelf cutoff=150Hz gain=+11.0dB",
                "filter kind=peak cutoff=245Hz q=1.15 gain=-3.2dB",
                "filter kind=peak cutoff=1250Hz q=0.70 gain=+1.6dB",
                "filter kind=highshelf cutoff=5400Hz gain=-6.8dB",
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
