#!/usr/bin/env python3
"""Generator for chirpers14-t5 v29 (live z128 pin 9ab26083):
Motorik 9/8 Carnival — Mordvin, Smyrna, Dabke & Baloch.

Keeps chirpers14-t5's 6-movement 380-beat Motorik-Carnival form while wiring all 20/20 live z128
library patches via extends: mordvin-* x5, smyrna-* x5, dabke-* x5, and baloch-* x5 with non-max
defaults and live expressive automation.
"""

from __future__ import annotations

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "songs" / "chirpers14-t5.yaml"

S1, S2, S3, S4, S5, S6, END = 0, 64, 136, 200, 248, 320, 374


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


def glassharp_patch(kind: str, extra_fx: list | None = None) -> dict:
    p: dict = {"extends": f"glassharp-{kind}"}
    if extra_fx:
        p["fx"] = extra_fx
    return p


def build_song() -> dict:
    # ------------------------------------------------------------------
    # 1. GUITARS WITH SHIMMERBOX x4 (bigsky, mercury7, polara, slo)
    #    (5th shimmerbox afterneath rides on folkharp-saung in S4 & S6!)
    # ------------------------------------------------------------------
    t_g1 = Lane()  # S1, S5 & S6 Strat lead through BigSky Cloud/Shimmer (live shimmer sweep)
    t_g2 = Lane()  # S2 9/8 chords & S4 Ab Lydian swell through Mercury7 Cathedra (live decay)
    t_g3 = Lane()  # S2 9/8 arps & S5 counter-chops through Polara Halo
    t_g4 = Lane()  # S1, S3 & S5 driving chords through Slo Dark/Dream sub-octave wash

    g_theme = [
        ("G4", 1.25, 0.84), ("B4", 0.75, 0.78), ("D5", 1.0, 0.86), ("E5", 1.0, 0.84),
        ("F#5", 1.25, 0.88), ("D5", 0.75, 0.78), ("B4", 2.0, 0.80),
        ("A4", 1.25, 0.80), ("B4", 0.75, 0.76), ("C5", 1.0, 0.82), ("E5", 1.0, 0.86),
        ("D5", 1.0, 0.84), ("B4", 1.0, 0.80), ("G4", 2.0, 0.80),
    ]
    for start in [S1, S1 + 16, S1 + 32, S1 + 48, S5, S5 + 16, S5 + 32, S5 + 48]:
        t_g1.seek(start)
        for p, d, v in g_theme:
            t_g1.add(p, d, v)
    s6_fanfare = [
        [("G4", 1.0, 0.80), ("B4", 1.0, 0.82), ("D5", 1.0, 0.84), ("E5", 1.5, 0.86)],
        [("F#5", 1.0, 0.86), ("E5", 1.0, 0.82), ("D5", 1.0, 0.80), ("B4", 1.5, 0.78)],
        [("C5", 1.0, 0.82), ("E5", 1.0, 0.84), ("G5", 1.0, 0.88), ("F#5", 1.5, 0.84)],
        [("E5", 1.0, 0.84), ("D5", 1.0, 0.80), ("B4", 1.0, 0.78), ("A4", 1.5, 0.76)],
    ]
    for bar in range(5, 9):
        t_g1.seek(S6 + bar * 4.5)
        for p_n, d_n, v_n in s6_fanfare[(bar - 5) % 4]:
            t_g1.add(p_n, d_n, v_n)
    t_g1.seek(S6 + 9 * 4.5)
    t_g1.add("E5", 1.5, 0.78)
    t_g1.add("B4", 1.5, 0.76)
    t_g1.add("G4", 1.5, 0.74)
    t_g1.add("G4,B4,D5", 3.8, 0.66)

    em_ch = ["E3,G3,B3,D#4", "C3,E3,G3,B3", "A2,C3,E3,G3", "B2,D#3,F#3,A3"]
    for bar in range(16):
        t_g2.seek(S2 + bar * 4.5)
        t_g2.add(em_ch[bar % 4], 4.0, 0.64)
    ab_ch = ["Ab3,C4,Eb4,G4", "Bb3,D4,F4,Ab4", "F3,Ab3,C4,Eb4", "Eb3,G3,Bb3,D4"]
    for i in range(4):
        t_g2.seek(S4 + i * 12)
        t_g2.add(ab_ch[i], 10.6, 0.22)
    for bar in range(10):
        t_g2.seek(S6 + bar * 4.5)
        t_g2.add(em_ch[bar % 4], 4.0, 0.66)
    t_g2.seek(S6 + 45.0)
    t_g2.add("G3,B3,D4", 3.8, 0.56)

    for bar in range(16):
        b0 = S2 + bar * 4.5
        arp = [
            ["E4", "G4", "B4", "D#5"],
            ["C4", "E4", "G4", "B4"],
            ["A4", "C5", "E5", "G5"],
            ["B4", "D#5", "F#5", "A5"],
        ][bar % 4]
        for i, off in enumerate([0.0, 1.0, 2.0, 3.5]):
            t_g3.seek(b0 + off)
            t_g3.add(arp[i], 0.75, 0.72)
    for bar in range(16):
        b0 = S5 + bar * 4
        for off in (0.5, 2.5):
            t_g3.seek(b0 + off)
            t_g3.add(["G4,B4", "A4,C5", "B4,D5", "C5,E5"][bar % 4], 0.45, 0.70)
    for bar in range(10):
        b0 = S6 + bar * 4.5
        arp = [
            ["E4", "G4", "B4", "D#5"],
            ["C4", "E4", "G4", "B4"],
            ["A4", "C5", "E5", "G5"],
            ["B4", "D#5", "F#5", "A5"],
        ][bar % 4]
        for i, off in enumerate([0.0, 1.0, 2.0, 3.5]):
            t_g3.seek(b0 + off)
            t_g3.add(arp[i], 0.75, 0.72)

    g_ch = ["G3,B3,D4", "C4,E4,G4", "D4,F#4,A4", "E3,G3,B3"]
    gmix_ch = ["G3,B3,D4,F4", "F3,A3,C4,E4", "C3,E3,G3,Bb3", "D3,F#3,A3,C4"]
    for bar in range(16):
        b0 = S1 + bar * 4
        ch = g_ch[(bar // 2) % 4]
        for off, d in [(0.0, 0.45), (0.75, 0.40), (1.5, 0.45), (2.5, 0.45), (3.25, 0.45)]:
            t_g4.seek(b0 + off)
            t_g4.add(ch, d, 0.72)
    for bar in range(16):
        b0 = S3 + bar * 4
        ch = gmix_ch[(bar // 2) % 4]
        for off, d in [(0.0, 0.65), (1.0, 0.50), (1.75, 0.50), (2.75, 0.60), (3.5, 0.40)]:
            t_g4.seek(b0 + off)
            t_g4.add(ch, d, 0.78)
    for bar in range(16):
        b0 = S5 + bar * 4
        ch = g_ch[(bar // 2) % 4]
        for off, d in [(0.0, 0.45), (0.75, 0.40), (1.5, 0.45), (2.5, 0.45), (3.25, 0.45)]:
            t_g4.seek(b0 + off)
            t_g4.add(ch, d, 0.72)

    # ------------------------------------------------------------------
    # 2. ALL 5 NEW FOLKHARP PATCHES (clarsach, paraguayan, konghou, saung, baroqueharp)
    # ------------------------------------------------------------------
    t_clarsach = Lane()    # S1, S4 & S5 Celtic brass-wire open-fifth harp bed
    t_paraguay = Lane()    # S1, S3 & S5 bright Paraguayan fingernail arpeggio cascade
    t_konghou = Lane()     # S2 9/8, S3 & S6 Tang-dynasty arched-bridge bass/baritone harp
    t_baroque = Lane()     # S2 9/8 & S6 triple-strung gut treble dance melody
    t_saung = Lane()       # S4 hushed Ab-Lydian sanctuary & S6 finale (+ 5th shimmerbox Afterneath)

    for bar in range(0, 16, 4):
        t_clarsach.seek(S1 + bar * 4)
        t_clarsach.add(["G3,D4,G4", "C3,G3,E4", "D3,A3,F#4", "E3,B3,G4"][bar // 4], 14.5, 0.58)
    for i in range(4):
        t_clarsach.seek(S4 + i * 12)
        t_clarsach.add(["Ab3,Eb4,C5", "Bb3,F4,D5", "F3,C4,Ab4", "Eb3,Bb3,G4"][i], 10.5, 0.24)
    for bar in range(0, 16, 4):
        t_clarsach.seek(S5 + bar * 4)
        t_clarsach.add(["G3,D4,G4", "C3,G3,E4", "D3,A3,F#4", "E3,B3,G4"][bar // 4], 14.5, 0.58)

    gome_s1 = [
        [("B4", 1.5, 0.74), ("D5", 1.5, 0.72), ("E5", 2.0, 0.78), ("D5", 1.5, 0.74), ("B4", 1.5, 0.72)],
        [("C5", 1.25, 0.74), ("E5", 1.25, 0.76), ("G5", 2.0, 0.80), ("E5", 1.5, 0.74), ("C5", 2.0, 0.72)],
        [("A4", 1.5, 0.74), ("D5", 1.0, 0.72), ("F#5", 2.0, 0.78), ("E5", 1.5, 0.74), ("D5", 2.0, 0.72)],
        [("B4", 1.0, 0.74), ("E5", 1.5, 0.78), ("G5", 1.5, 0.80), ("F#5", 1.5, 0.76), ("D5", 2.5, 0.74)],
    ]
    for bar in range(0, 16, 4):
        t_paraguay.seek(S1 + bar * 4 + 8.0)
        for p, d, v in gome_s1[bar // 4]:
            t_paraguay.add(p, d, v)
    uh_s3 = [
        [(0.0, "G4", 1.25, 0.74), (1.5, "A4", 0.50, 0.70), (2.25, "B4", 1.25, 0.76), (4.0, "D5", 2.0, 0.74)],
        [(0.0, "F4", 1.25, 0.72), (1.5, "G4", 0.50, 0.70), (2.25, "A4", 1.25, 0.74), (4.0, "C5", 2.0, 0.76)],
        [(0.0, "C5", 1.00, 0.74), (1.25, "Bb4", 0.75, 0.70), (2.25, "G4", 1.25, 0.72), (4.0, "A4", 2.0, 0.74)],
        [(0.0, "D5", 1.25, 0.76), (1.5, "C5", 0.50, 0.72), (2.25, "A4", 1.25, 0.74), (4.0, "G4", 2.0, 0.74)],
    ]
    for bar in range(0, 16, 2):
        b0 = S3 + bar * 4
        for off, p, d, v in uh_s3[(bar // 2) % 4]:
            t_paraguay.seek(b0 + off)
            t_paraguay.add(p, d, v)
    for bar in range(0, 16, 4):
        t_paraguay.seek(S5 + bar * 4 + 8.0)
        for p, d, v in gome_s1[(bar // 4 + 2) % 4]:
            t_paraguay.add(p, d, min(0.82, v + 0.02))

    for bar in range(16):
        t_konghou.seek(S2 + bar * 4.5)
        t_konghou.add(["E2,B2", "C2,G2", "A1,E2", "B1,F#2"][bar % 4], 3.8, 0.74)
    gaita_s3 = [
        [(0.0, 1.25, 0.78), (1.75, 1.0, 0.72), (3.0, 0.75, 0.70)],
        [(0.0, 1.50, 0.76), (2.25, 1.25, 0.74)],
        [(0.25, 1.0, 0.74), (1.50, 1.0, 0.76), (2.75, 1.0, 0.72)],
        [(0.0, 1.25, 0.78), (1.50, 0.75, 0.72), (2.50, 1.25, 0.76)],
    ]
    for bar in range(16):
        b0 = S3 + bar * 4
        r = ["G2,D3", "F2,C3", "C3,G3", "D3,A3"][(bar // 2) % 4]
        for off, d, v in gaita_s3[bar % 4]:
            t_konghou.seek(b0 + off)
            t_konghou.add(r, d, v)
    for bar in range(11):
        t_konghou.seek(S6 + bar * 4.5)
        t_konghou.add(["G2,D3", "C2,G2", "D2,A2", "E2,B2"][bar % 4], 3.8, 0.74)

    pifano_98 = [
        [("E5", 1.5, 0.76), ("F#5", 1.0, 0.72), ("G5", 2.0, 0.80), ("F#5", 1.5, 0.74), ("E5", 1.5, 0.76), ("D#5", 1.5, 0.78)],
        [("G5", 1.0, 0.78), ("A5", 1.5, 0.76), ("B5", 2.0, 0.82), ("A5", 1.0, 0.74), ("G5", 1.5, 0.76), ("F#5", 2.0, 0.78)],
        [("B5", 1.5, 0.80), ("A5", 1.0, 0.74), ("G5", 1.0, 0.76), ("F#5", 1.0, 0.74), ("E5", 1.5, 0.78), ("G5", 1.5, 0.80), ("F#5", 1.5, 0.76)],
        [("E5", 1.0, 0.76), ("G5", 1.0, 0.78), ("B5", 1.5, 0.82), ("C6", 1.0, 0.84), ("B5", 1.5, 0.80), ("A5", 1.5, 0.76), ("F#5", 1.5, 0.78)],
    ]
    for rep in range(8):
        t_baroque.seek(S2 + rep * 9.0)
        for p, d, v in pifano_98[rep % 4]:
            t_baroque.add(p, d, v)
    for rep in range(5):
        t_baroque.seek(S6 + rep * 9.0)
        for p, d, v in pifano_98[(rep + 1) % 4]:
            t_baroque.add(p, d, v)
    t_baroque.seek(S6 + 45.0)
    t_baroque.add("G5", 3.6, 0.68)

    for i in range(4):
        t_saung.seek(S4 + i * 12 + 1.5)
        t_saung.add(["Ab4", "Bb4", "F4", "Eb4"][i], 8.8, 0.26)
    for bar in range(0, 10, 2):
        t_saung.seek(S6 + bar * 4.5)
        t_saung.add(["G4", "C5", "D5", "F4", "G4"][bar // 2], 8.0, 0.58)
    t_saung.seek(S6 + 45.0)
    t_saung.add("G4", 3.8, 0.54)

    # ------------------------------------------------------------------
    # 3. ALL 5 INLINE SILKROAD STRINGS (santur, kamancheh, rebab, tanbur, cumbus)
    # ------------------------------------------------------------------
    t_santur = Lane()     # S1, S3 & S5 Persian 72-string hammered dulcimer sparkle (live attack)
    t_kamancheh = Lane()  # S2 9/8 & S6 Azerbaijani bowed spike fiddle melody (live ornament)
    t_rebab = Lane()      # S4 hushed Ab-Lydian sanctuary & S6 coconut-shell bowed sigh
    t_tanbur = Lane()     # S1, S4 & S5 Kurdish/Persian mystical fifth drone lute
    t_cumbus = Lane()     # S2 9/8 & S3 148 bpm Turkish aluminum-resonator banjo-oud riff

    zeze_maj = [
        [(0.25, "G4", 0.45, 0.68), (1.0, "B4", 0.40, 0.64), (1.75, "D5", 0.45, 0.72), (2.75, "E5", 0.45, 0.70), (3.5, "D5", 0.35, 0.62)],
        [(0.0, "A4", 0.45, 0.68), (0.75, "C5", 0.40, 0.64), (1.5, "D5", 0.45, 0.70), (2.5, "G5", 0.45, 0.74), (3.25, "E5", 0.45, 0.66)],
        [(0.25, "B4", 0.45, 0.70), (1.25, "A4", 0.40, 0.64), (2.0, "G4", 0.45, 0.68), (2.75, "D5", 0.45, 0.72), (3.5, "C5", 0.35, 0.64)],
        [(0.0, "E5", 0.45, 0.72), (0.75, "D5", 0.40, 0.66), (1.5, "B4", 0.45, 0.68), (2.25, "A4", 0.45, 0.64), (3.0, "G4", 0.50, 0.70)],
    ]
    zeze_mix = [
        [(0.25, "G4", 0.40, 0.72), (1.0, "F4", 0.40, 0.66), (1.75, "C5", 0.42, 0.74), (2.75, "D5", 0.42, 0.72), (3.5, "Bb4", 0.35, 0.64)],
        [(0.0, "C5", 0.42, 0.72), (0.75, "Bb4", 0.40, 0.66), (1.5, "G4", 0.42, 0.70), (2.5, "F4", 0.42, 0.68), (3.25, "D5", 0.45, 0.74)],
        [(0.25, "D5", 0.42, 0.74), (1.25, "C5", 0.40, 0.68), (2.0, "Bb4", 0.42, 0.70), (2.75, "G4", 0.42, 0.72), (3.5, "F4", 0.35, 0.66)],
        [(0.0, "F5", 0.42, 0.74), (0.75, "D5", 0.40, 0.70), (1.5, "C5", 0.42, 0.68), (2.25, "Bb4", 0.42, 0.70), (3.0, "G4", 0.48, 0.72)],
    ]
    for bar in range(16):
        b0 = S1 + bar * 4
        for off, p, d, v in zeze_maj[bar % 4]:
            t_santur.seek(b0 + off)
            t_santur.add(p, d, v)
    oct_up = {"F4": "F5", "G4": "G5", "Bb4": "Bb5", "C5": "C6", "D5": "D6", "F5": "F6"}
    for bar in range(16):
        b0 = S3 + bar * 4
        for off, p, d, v in zeze_mix[bar % 4]:
            t_santur.seek(b0 + off)
            t_santur.add(oct_up[p] if bar >= 8 else p, d, v + (0.06 if bar >= 8 else 0.0))
    for bar in range(16):
        b0 = S5 + bar * 4
        for off, p, d, v in zeze_maj[bar % 4]:
            t_santur.seek(b0 + off)
            t_santur.add(p, d, v)

    kam_98_pats = [
        [(0.0, "E4", 0.48, 0.70), (0.75, "B4", 0.44, 0.66), (1.5, "E4", 0.46, 0.68), (2.5, "G4", 0.48, 0.68), (3.25, "B4", 0.50, 0.70)],
        [(0.0, "G4", 0.48, 0.70), (1.0, "F#4", 0.44, 0.66), (1.75, "E4", 0.48, 0.68), (2.75, "D#5", 0.50, 0.72), (3.5, "B4", 0.52, 0.68)],
        [(0.0, "A4", 0.48, 0.68), (0.75, "G4", 0.44, 0.66), (1.5, "F#4", 0.48, 0.68), (2.25, "G4", 0.46, 0.70), (3.0, "B4", 0.55, 0.72)],
        [(0.0, "B4", 0.46, 0.72), (0.75, "A4", 0.44, 0.68), (1.5, "G4", 0.46, 0.68), (2.5, "F#4", 0.50, 0.70), (3.25, "D#4", 0.55, 0.72)],
    ]
    s3_muk = [
        [(0.0, "G4", 0.55, 0.80), (1.0, "F4", 0.45, 0.74), (2.0, "C5", 0.60, 0.82), (3.0, "Bb4", 0.50, 0.78)],
        [(0.5, "D5", 0.55, 0.82), (1.5, "C5", 0.45, 0.76), (2.5, "G4", 0.55, 0.78), (3.25, "F4", 0.50, 0.76)],
    ]
    for bar in range(16):
        b0 = S2 + bar * 4.5
        for off, p, d, v in kam_98_pats[bar % 4]:
            t_kamancheh.seek(b0 + off)
            t_kamancheh.add(p, d, v)
    for bar in range(8, 16):
        b0 = S3 + bar * 4
        for off, p, d, v in s3_muk[bar % 2]:
            t_kamancheh.seek(b0 + off)
            t_kamancheh.add(p, d, v)
    for bar in range(11):
        b0 = S6 + bar * 4.5
        for off, p, d, v in kam_98_pats[(bar + 1) % 4]:
            t_kamancheh.seek(b0 + off)
            t_kamancheh.add(p, d, v)

    for i in range(4):
        t_rebab.seek(S4 + i * 12 + 2.0)
        t_rebab.add(["Ab4", "Bb4", "F4", "Eb4"][i], 8.6, 0.24)
    t_rebab.seek(S6 + 40.5)
    t_rebab.add("F#4", 4.2, 0.46)
    t_rebab.seek(S6 + 45.0)
    t_rebab.add("G4", 3.8, 0.48)

    for bar in range(0, 16, 4):
        t_tanbur.seek(S1 + bar * 4 + 2.0)
        t_tanbur.add(["G3,D4", "C3,G3", "D3,A3", "E3,B3"][bar // 4], 12.0, 0.48)
    for i in (1, 3):
        t_tanbur.seek(S4 + i * 12 + 3.0)
        t_tanbur.add(["Bb3,F4", "Eb3,Bb3"][i // 2], 8.0, 0.20)
    for bar in range(0, 16, 4):
        t_tanbur.seek(S5 + bar * 4 + 2.0)
        t_tanbur.add(["G3,D4", "C3,G3", "D3,A3", "E3,B3"][bar // 4], 12.0, 0.48)

    cum_98_mels = [
        (["E4", "G4", "B4", "C5", "B4"],   [0.0, 0.75, 1.5, 2.25, 3.25]),
        (["D#5", "B4", "A4", "G4", "E4"],  [0.0, 0.75, 1.5, 2.50, 3.25]),
        (["G4", "B4", "D5", "C5", "A4"],   [0.0, 1.00, 1.75, 2.50, 3.25]),
        (["F#4", "A4", "B4", "D#5", "E5"], [0.0, 0.75, 1.5, 2.25, 3.00]),
    ]
    for bar in range(16):
        b0 = S2 + bar * 4.5
        mel, offs = cum_98_mels[bar % 4]
        for i, off in enumerate(offs):
            t_cumbus.seek(b0 + off)
            t_cumbus.add(mel[i], 0.48, 0.70)
    for bar in range(16):
        b0 = S3 + bar * 4
        for off, idx in [(0.0, 0), (0.5, 2), (1.5, 1), (2.0, 3), (3.0, 4)]:
            t_cumbus.seek(b0 + off)
            t_cumbus.add(["G3", "F3", "C4", "D4", "Bb3"][(idx + bar) % 5], 0.38, 0.68)
    for bar in range(10):
        b0 = S6 + bar * 4.5
        mel, offs = cum_98_mels[(bar + 1) % 4]
        for i, off in enumerate(offs):
            t_cumbus.seek(b0 + off)
            t_cumbus.add(mel[i], 0.48, 0.70)

    # ------------------------------------------------------------------
    # 4. ALL 5 INLINE FRAMEPERC DRUMS (ghatam, tombak, riq, kanjira, pakhawaj)
    #    (Silent in S4 hushed valley to preserve wide dynamic contrast!)
    # ------------------------------------------------------------------
    t_ghatam = Lane()    # S1, S3 & S5 South Indian terracotta clay pot syncopation
    t_tombak = Lane()    # S2 9/8 & S6 Persian goblet zarb carnival pulse
    t_riq = Lane()       # S1, S2, S5 & S6 Arabic tambourine hammered brass zill shimmer (live jingle)
    t_kanjira = Lane()   # S3 148 bpm & S5 jackfruit frame drum elastic gumki pitch-dip (live bend)
    t_pakhawaj = Lane()  # S1, S2, S3, S5 & S6 Dhrupad booming barrel-drum anchors

    # S1, S3 & S5: 5-against-4 (2.5-beat cycle) accented percussion locking with t_duel polymeter
    ghatam_pitches = ["G3", "D4", "B3", "E4", "A3"]
    for si, (start, seg_len) in enumerate([(S1, 64.0), (S3, 64.0), (S5, 64.0)]):
        pos = start
        cyc = 0
        while pos + 0.5 <= start + seg_len - 0.25:
            t_ghatam.seek(pos)
            t_ghatam.add(ghatam_pitches[(cyc + si) % 5], 0.34, 0.88 if cyc % 2 == 0 else 0.80)
            if pos + 1.0 <= start + seg_len - 0.25:
                t_ghatam.seek(pos + 1.0)
                t_ghatam.add(ghatam_pitches[(cyc + 2 + si) % 5], 0.26, 0.64)
            if pos + 1.5 <= start + seg_len - 0.25 and cyc % 3 != 2:
                t_ghatam.seek(pos + 1.5)
                t_ghatam.add(ghatam_pitches[(cyc + 4 + si) % 5], 0.26, 0.70)
            pos += 2.5
            cyc += 1

    tombak_pats = [
        [(0.0, "E2", 0.80), (1.0, "B2", 0.68), (2.0, "E3", 0.74), (3.25, "B2", 0.72), (4.0, "E2", 0.66)],
        [(0.0, "E2", 0.82), (1.5, "E3", 0.72), (2.5, "B2", 0.68), (3.5, "E3", 0.76), (4.0, "B2", 0.66)],
        [(0.0, "B1", 0.78), (1.0, "E2", 0.74), (2.0, "B2", 0.70), (3.0, "E3", 0.76), (3.75, "B2", 0.70)],
        [(0.0, "E2", 0.84), (0.75, "B2", 0.66), (1.5, "E3", 0.74), (2.5, "B2", 0.70), (3.25, "E3", 0.78), (4.0, "E2", 0.72)],
    ]
    for si, (start, bars) in enumerate([(S2, 16), (S6, 11)]):
        for bar in range(bars):
            b0 = start + bar * 4.5
            for off, p, v in tombak_pats[(bar + si) % 4]:
                t_tombak.seek(b0 + off)
                t_tombak.add(p, 0.34, v)

    riq_4 = [
        [(0.25, "D4", 0.62), (1.5, "G4", 0.68), (2.75, "D4", 0.64), (3.75, "A4", 0.66)],
        [(0.5, "G4", 0.66), (1.75, "A4", 0.68), (2.5, "D4", 0.62), (3.5, "G4", 0.68)],
        [(0.25, "A4", 0.64), (1.25, "D4", 0.66), (2.25, "G4", 0.70), (3.5, "D4", 0.64)],
        [(0.25, "D4", 0.66), (1.0, "G4", 0.64), (2.0, "A4", 0.70), (3.0, "G4", 0.66), (3.75, "A4", 0.70)],
    ]
    riq_9 = [
        [(0.75, "E4", 0.64), (2.25, "B4", 0.66), (3.75, "G4", 0.68)],
        [(0.5, "G4", 0.64), (1.75, "E4", 0.68), (3.25, "B4", 0.68)],
        [(0.75, "B4", 0.66), (2.0, "G4", 0.64), (3.5, "E4", 0.70)],
    ]
    # S1: 5-against-4 (2.5b) metallic ferrinhos/tsenatsil polymeter shimmer
    riq_notes = ["D4", "G4", "A4", "E4", "B4"]
    def add_riq_poly54(start: float, seg_len: float, si: int) -> None:
        pos = start
        cyc = 0
        while pos + 0.3 <= start + seg_len - 0.25:
            t_riq.seek(pos)
            t_riq.add(riq_notes[(cyc + si) % 5], 0.24, 0.84 if cyc % 2 == 0 else 0.74)
            if pos + 1.25 <= start + seg_len - 0.25:
                t_riq.seek(pos + 1.25)
                t_riq.add(riq_notes[(cyc + 3 + si) % 5], 0.20, 0.58)
            pos += 2.5
            cyc += 1
    add_riq_poly54(S1, 64.0, 0)
    # S2: 7-eighth (3.5b) polymetric bell pulse crossing 9/8 (4.5b) bars
    pos = S2
    cyc = 0
    while pos + 0.3 <= S2 + 72.0 - 0.25:
        t_riq.seek(pos)
        t_riq.add(["E4", "B4", "G4", "D5"][cyc % 4], 0.26, 0.82 if cyc % 2 == 0 else 0.72)
        if pos + 1.5 <= S2 + 72.0 - 0.25:
            t_riq.seek(pos + 1.5)
            t_riq.add(["G4", "E4", "B4", "A4"][cyc % 4], 0.22, 0.58)
        pos += 3.5
        cyc += 1
    add_riq_poly54(S5, 64.0, 1)
    for bar in range(11):
        b0 = S6 + bar * 4.5
        for off, p, v in riq_9[(bar + 1) % 3]:
            t_riq.seek(b0 + off)
            t_riq.add(p, 0.24, v)

    for si, start in enumerate((S3, S5)):
        for bar in range(16):
            b0 = start + bar * 4
            pat = [(0.75, "G2", 0.74), (1.75, "D3", 0.68), (3.0, "G2", 0.76)] if (bar + si) % 2 == 0 else [(0.5, "D3", 0.70), (2.0, "G2", 0.76), (3.25, "D3", 0.72)]
            for off, p, v in pat:
                t_kanjira.seek(b0 + off)
                t_kanjira.add(p, 0.36, v)

    for kind, start, bars, r0, r1 in [
        ("4", S1, 16, "G1", "D2"),
        ("9", S2, 16, "E1", "B1"),
        ("4", S3, 16, "G1", "D2"),
        ("4", S5, 16, "G1", "D2"),
        ("9", S6, 11, "G1", "D2"),
    ]:
        for bar in range(bars):
            if kind == "4":
                b0 = start + bar * 4
                if bar % 2 == 0:
                    t_pakhawaj.seek(b0); t_pakhawaj.add(r0, 0.85, 0.82)
                    t_pakhawaj.seek(b0 + 2.0); t_pakhawaj.add(r1, 0.75, 0.76)
                else:
                    t_pakhawaj.seek(b0); t_pakhawaj.add(r0, 0.75, 0.80)
                    t_pakhawaj.seek(b0 + 1.5); t_pakhawaj.add("C2", 0.65, 0.72)
                    t_pakhawaj.seek(b0 + 2.75); t_pakhawaj.add(r1, 0.70, 0.76)
            else:
                b0 = start + bar * 4.5
                t_pakhawaj.seek(b0); t_pakhawaj.add(r0, 0.90, 0.80)
                t_pakhawaj.seek(b0 + (2.5 if bar % 2 == 0 else 2.25)); t_pakhawaj.add(r1, 0.80, 0.74)

    # ------------------------------------------------------------------
    # 5. FOUNDATION: EVOLVING 4-BAR MOTORIK BASS & TR-909 KIT (SILENT IN S4)
    # ------------------------------------------------------------------
    t_bass = Lane()
    t_kit = Lane()

    hi_b = {"G1": "G2", "C2": "C3", "D2": "D3", "E1": "E2", "F1": "F2"}
    fifth_b = {"G1": "D2", "C2": "G2", "D2": "A2", "E1": "B1", "F1": "C2"}
    for bar in range(16):
        b0 = S1 + bar * 4
        r = ["G1", "C2", "D2", "E1"][(bar // 2) % 4]
        rh, r5 = hi_b[r], fifth_b[r]
        m = bar % 4
        for k in range(8):
            p = rh if (m == 1 and k in (3, 7)) else (r5 if (m == 2 and k in (4, 6)) else ((rh if k != 5 else r5) if (m == 3 and k in (2, 5, 7)) else r))
            t_bass.seek(b0 + k * 0.5)
            t_bass.add(p, 0.42, 0.88 if k % 2 == 0 else 0.74)
    for bar in range(8):
        b0 = S3 + bar * 4
        r = ["G1", "F1", "C2", "D2"][(bar // 2) % 4]
        rh, r5 = hi_b[r], fifth_b[r]
        seq = [r, r, r, r] if bar % 4 == 0 else ([r, r5, r, rh] if bar % 4 == 1 else ([r, r, rh, r5] if bar % 4 == 2 else [r, r5, rh, r5]))
        for k, p in enumerate(seq):
            t_bass.seek(b0 + k)
            t_bass.add(p, 0.82, 0.86)
    for bar in range(16):
        b0 = S5 + bar * 4
        r = ["G1", "C2", "D2", "E1"][(bar // 2) % 4]
        rh, r5 = hi_b[r], fifth_b[r]
        m = (bar + 1) % 4
        for k in range(8):
            p = rh if (m == 1 and k in (3, 7)) else (r5 if (m == 2 and k in (4, 6)) else ((rh if k != 5 else r5) if (m == 3 and k in (2, 5, 7)) else r))
            t_bass.seek(b0 + k * 0.5)
            t_bass.add(p, 0.42, 0.88 if k % 2 == 0 else 0.74)

    def add_motorik(start: float, bars: int = 16) -> None:
        pats = [
            [(0.0, "C2", 0.96), (0.5, "C2,F#4", 0.76), (1.0, "D3", 0.94), (1.5, "C2,F#4", 0.80), (2.0, "C2", 0.94), (2.75, "C2", 0.74), (3.0, "D3", 0.96), (3.5, "A4", 0.66)],
            [(0.0, "C2", 0.94), (0.5, "F#4", 0.64), (1.0, "D3,F#4", 0.92), (1.5, "C2", 0.80), (2.0, "C2,F#4", 0.94), (2.5, "F#4", 0.60), (3.0, "D3", 0.96), (3.5, "C2,F#4", 0.72)],
            [(0.0, "C2,A4", 0.98), (0.75, "C2", 0.70), (1.0, "D3", 0.94), (1.5, "C2,F#4", 0.84), (2.0, "C2", 0.92), (2.5, "A4", 0.66), (2.75, "C2", 0.78), (3.0, "D3", 0.96)],
            [(0.0, "C2", 0.96), (0.5, "C2,F#4", 0.78), (1.0, "D3", 0.96), (1.5, "C2,F#4", 0.82), (2.0, "C2", 0.94), (2.5, "D3", 0.74), (3.0, "D3,A4", 0.98), (3.5, "D3", 0.80), (3.75, "C2", 0.70)],
        ]
        for bar in range(bars):
            b0 = start + bar * 4
            for off, p, v in pats[bar % 4]:
                t_kit.seek(b0 + off)
                t_kit.add(p, 0.16, v)

    def add_carnival(start: float, bars: int) -> None:
        cpats = [
            [(0.0, "C2", 0.94), (0.75, "F#4", 0.54), (1.5, "D3", 0.90), (2.25, "F#4", 0.52), (3.0, "C2", 0.88), (3.5, "D3", 0.84), (4.0, "A4", 0.60)],
            [(0.0, "C2,A4", 0.96), (1.0, "F#4", 0.58), (1.5, "D3", 0.92), (2.5, "C2", 0.76), (3.0, "C2,F#4", 0.88), (3.5, "D3", 0.86)],
            [(0.0, "C2", 0.94), (0.5, "F#4", 0.54), (1.5, "D3,F#4", 0.90), (2.25, "A4", 0.60), (3.0, "C2", 0.90), (3.5, "D3", 0.82), (4.0, "C2", 0.70)],
            [(0.0, "C2", 0.96), (0.75, "F#4", 0.56), (1.5, "D3", 0.92), (2.25, "D3", 0.68), (3.0, "C2", 0.90), (3.5, "D3,A4", 0.90), (4.0, "D3", 0.74)],
        ]
        for bar in range(bars):
            b0 = start + bar * 4.5
            for off, p, v in cpats[bar % 4]:
                t_kit.seek(b0 + off)
                t_kit.add(p, 0.16, v)

    add_motorik(S1)
    add_carnival(S2, 16)
    add_motorik(S3, 8)
    add_motorik(S5)
    add_carnival(S6, 11)

    # ------------------------------------------------------------------
    # 6. COMPOSITIONAL FEATURE: MORDVIN GARZI + DABKE BUZUQ DUEL & HEMIOLA
    #    S2b: 9/8 (2+2+2+3) call-and-response ornaments
    #    S3b: 3-against-4 dotted-quarter (1.5b) cross-rhythm fanfare over 4/4
    #    S4:  hushed Ab-Lydian sanctuary upper-register answers
    #    S6:  canon finale converging into the final G-major cadence
    # ------------------------------------------------------------------
    t_duel = Lane()
    def add_poly54(
        seg_start: float,
        seg_len: float,
        notes: list[str],
        dyads: list[str] | None = None,
    ) -> None:
        pos = seg_start
        idx = 0
        while pos + 1.5 <= seg_start + seg_len - 0.25:
            bar_i = int((pos - seg_start) // 4.0)
            vel_hi = 0.94 if (bar_i % 3 != 2) else 0.84
            dur_hi = 0.62 if (idx % 3 == 0) else 0.92
            t_duel.seek(pos)
            if dyads and idx % 4 == 0:
                t_duel.add(dyads[(idx // 4 + bar_i) % len(dyads)], dur_hi, min(0.96, vel_hi + 0.02))
            else:
                t_duel.add(notes[(idx + bar_i) % len(notes)], dur_hi, vel_hi if idx % 2 == 0 else vel_hi - 0.12)
            if (idx + bar_i) % 4 != 3:
                t_duel.seek(pos + 1.25)
                t_duel.add(notes[(idx + 3 + bar_i) % len(notes)], 0.45, 0.66)
                if idx % 5 == 2 and pos + 2.15 <= seg_start + seg_len - 0.25:
                    t_duel.seek(pos + 1.75)
                    t_duel.add(notes[(idx + 5 + bar_i) % len(notes)], 0.35, 0.60)
            pos += 2.5
            idx += 1

    # S1: 5-against-4 (2.5-beat) polymeter cycle with open fifths
    add_poly54(
        S1, 64.0,
        ["G5", "D5", "E5", "B4", "F#5", "D5", "A4", "B4"],
        dyads=["G5,D6", "D5,A5", "E5,B5", "B4,F#5"],
    )

    duel_98 = [
        [(0.0, "B4", 0.50, 0.76), (0.5, "D#5", 0.50, 0.78), (1.0, "E5", 1.0, 0.82), (2.25, "G5", 0.75, 0.80), (3.0, "F#5", 0.75, 0.76), (3.75, "E5", 0.65, 0.78)],
        [(0.0, "C5", 0.50, 0.76), (0.5, "E5", 0.50, 0.78), (1.0, "G5", 1.0, 0.84), (2.25, "F#5", 0.75, 0.78), (3.0, "E5", 0.75, 0.76), (3.75, "D#5", 0.65, 0.80)],
        [(0.0, "A4", 0.50, 0.74), (0.5, "C5", 0.50, 0.76), (1.0, "E5", 1.0, 0.82), (2.0, "G5", 1.0, 0.84), (3.0, "F#5", 1.25, 0.80)],
        [(0.0, "B4", 0.50, 0.78), (0.5, "D#5", 0.50, 0.80), (1.0, "F#5", 1.0, 0.84), (2.25, "A5", 0.75, 0.86), (3.0, "G5", 0.75, 0.82), (3.75, "F#5", 0.65, 0.78)],
    ]
    # S2 bars 0..7: 7-eighth (3.5b) polymetric cross-pulse over 9/8 carnival before S2b ornament duel
    s2_poly_notes = ["E5,B5", "G5", "F#5", "D#5,B5", "E5", "C5", "B4,F#5", "A4"]
    pos = S2
    cyc = 0
    while pos + 1.0 <= S2 + 36.0 - 0.25:
        t_duel.seek(pos)
        t_duel.add(s2_poly_notes[cyc % len(s2_poly_notes)], 0.72, 0.86 if cyc % 2 == 0 else 0.76)
        if pos + 1.5 <= S2 + 36.0 - 0.25 and cyc % 3 != 2:
            t_duel.seek(pos + 1.5)
            t_duel.add(["B4", "G5", "E5", "F#5"][cyc % 4], 0.45, 0.66)
        pos += 3.5
        cyc += 1
    for bar in range(8, 16):
        b0 = S2 + bar * 4.5
        for off, p_n, d_n, v_n in duel_98[(bar - 8) % 4]:
            t_duel.seek(b0 + off)
            t_duel.add(p_n, d_n, v_n)

    # S3: 5-against-4 (2.5-beat / 10-sixteenth) kurumkuzhal+requinta polymeter with fifth dyads
    add_poly54(
        S3, 64.0,
        ["G5", "F5", "D5", "C5", "Bb4", "C5", "D5", "F5"],
        dyads=["G5,D6", "F5,C6", "D5,A5", "C5,G5"],
    )

    # S4 hushed Ab-Lydian sanctuary answers (quiet upper-register #4/9th bell pairs)
    for i, p_n in enumerate(["C5,G5", "D5,A5", "Ab4,Eb5", "Bb4,F5"]):
        t_duel.seek(S4 + i * 12 + 6.0)
        t_duel.add(p_n, 4.2, 0.26)

    # S5: 5-against-4 (2.5-beat) climactic reprise with fifth dyads
    add_poly54(
        S5, 64.0,
        ["G5", "E5", "D5", "B4", "F#5", "E5", "C5", "B4"],
        dyads=["G5,D6", "E5,B5", "D5,A5", "C5,G5"],
    )

    # S6 bars 4..10 canon finale + G-major unison close
    for bar in range(4, 10):
        b0 = S6 + bar * 4.5
        for off, p_n, d_n, v_n in duel_98[(bar - 4 + 2) % 4]:
            t_duel.seek(b0 + off)
            t_duel.add(p_n, d_n, min(0.86, v_n + 0.02))
    t_duel.seek(S6 + 45.0)
    t_duel.add("B4,D5,G5", 3.8, 0.68)

    # 23rd track: SDE-3000 burma-hne + tsonga-xipendana hemiola & fanfare voice (S2 2:3 hemiola, S3b fanfare, S6 coda; S4 stays hushed)
    t_sde = Lane()
    # S1 second half (32..62b, 4/4): 5-against-4 (2.5b) antiphonal SDE-3000 echo pulse answering t_duel
    s1_sde = ["D5,A5", "G5", "E5,B5", "F#5", "D5", "B4,F#5", "A4", "G5,D6"]
    pos_s1 = S1 + 32.0
    k_s1 = 0
    while pos_s1 + 0.75 <= S2 - 1.5:
        t_sde.seek(pos_s1)
        t_sde.add(s1_sde[k_s1 % len(s1_sde)], 0.65, 0.78 if k_s1 % 2 == 0 else 0.68)
        pos_s1 += 2.5
        k_s1 += 1
    # S2 (64..136b, 9/8, 16 bars x 4.5b): evolving 2:3 hemiola with dyads & syncopated pickup ornaments
    s2_hemi = [("G5", "D5"), ("F#5", "B4"), ("E5", "C5"), ("D5", "A4")]
    s2_dyads = [("G5,D6", "D5,A5"), ("F#5,C#6", "B4,F#5"), ("E5,B5", "C5,G5"), ("D5,A5", "A4,E5")]
    s2_pick = ["B5", "A5", "G5", "F#5", "E5", "D5"]
    for bar in range(16):
        b0 = S2 + bar * 4.5
        hi, lo = s2_dyads[bar % 4] if bar >= 8 else s2_hemi[bar % 4]
        t_sde.seek(b0)
        t_sde.add(hi, 0.75, 0.84 if bar % 2 == 0 else 0.76)
        if bar % 3 == 1:
            t_sde.seek(b0 + 1.50)
            t_sde.add(s2_pick[bar % len(s2_pick)], 0.45, 0.68)
        t_sde.seek(b0 + 2.25)
        t_sde.add(lo, 0.75, 0.80 if bar % 2 == 0 else 0.72)
        if bar % 4 == 3:
            t_sde.seek(b0 + 3.50)
            t_sde.add(s2_pick[(bar + 2) % len(s2_pick)], 0.50, 0.72)
    # S3b (168..200b, 4/4): bold E-Dorian / Bb-tritone chromatic reed fanfare differentiating S3b
    s3_fan = [("E5,B5", 0.75, 0.90), ("G5,D6", 0.50, 0.86), ("A#5,E6", 0.75, 0.92), ("B5,F#6", 1.00, 0.90),
              ("A5,D6", 0.50, 0.84), ("G5,C#6", 0.75, 0.86), ("F#5,B5", 1.00, 0.82)]
    for bar in range(8, 16):
        t_sde.seek(S3 + bar * 4 + (0.25 if bar % 2 == 0 else 0.75))
        for pt, d, v in s3_fan[:5 if bar % 2 == 1 else 7]:
            t_sde.add(pt, d * 0.75, v)
    # S5b (288..318b, 4/4): 5-against-4 (2.5b) SDE-3000 echo pulse building into S6 carnival coda
    s5_sde = ["G5,D6", "E5", "F#5,C#6", "D5", "C5,G5", "B4", "D5,A5", "G5"]
    pos_s5 = S5 + 32.0
    k_s5 = 0
    while pos_s5 + 0.75 <= S6 - 1.5:
        t_sde.seek(pos_s5)
        t_sde.add(s5_sde[k_s5 % len(s5_sde)], 0.70, 0.82 if k_s5 % 2 == 0 else 0.72)
        pos_s5 += 2.5
        k_s5 += 1
    # S6 (320..374b, 9/8 coda): closing 2:3 hemiola echo cadence resolving by 361b
    for bar in range(2, 9):
        b0 = S6 + bar * 4.5
        hi, lo = s2_hemi[bar % 4]
        v = max(0.46, 0.80 - 0.04 * (bar - 2))
        t_sde.seek(b0)
        t_sde.add(hi, 0.75, v)
        t_sde.seek(b0 + 2.25)
        t_sde.add(lo, 0.75, v * 0.88)

    return {
        "meta": {
            "title": "Motorik 9/8 Carnival — Lanna, Lozi, Toraja, Sami & Assam",
            "artist": "chirpers",
            "album": "Demo Tape",
            "track": 5,
        },
        "about": (
            "Demo Tape t5 v44 (live z135 pin a1b2c24f roll): Motorik 9/8 Carnival across all 25/25 "
            "live z135 instruments (lanna, lozi, toraja, sami, assam via live library patch extends "
            "and paired acoustic layers; 0 legacy layers), pairing Lanna pijum and Assam pepa in "
            "the 5:4/7:9 polymetric duel and Lanna pinpia with Toraja gesok in the SDE-3000 hemiola."
        ),
        "event_stable": True,
        "tempo": [
            {"at": f"{S1}b", "bpm": 132, "meter": "4/4"},
            {"at": f"{S2}b", "bpm": 108, "meter": "9/8"},
            {"at": f"{S3}b", "bpm": 148, "meter": "4/4"},
            {"at": f"{S4}b", "bpm": 84,  "meter": "3/4"},
            {"at": f"{S5}b", "bpm": 132, "meter": "4/4"},
            {"at": f"{S6}b", "bpm": 108, "meter": "9/8"},
        ],
        "tracks": [
            {
                "name": "lanna-salo-toraja-gesok-lead",
                "gain": "-4.8dB",
                "pan": -0.22,
                "auto": {"sw": {"points": pts_list([(0, 0.20), (112, 0.80), (220, 0.18), (320, 0.82), (374, 0.35)])}},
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
                "name": "lanna-seung-assam-tokari-lead",
                "gain": "-3.2dB",
                "pan": 0.22,
                "auto": {"sw": {"points": pts_list([(0, 0.30), (120, 0.78), (228, 0.32), (320, 0.80), (374, 0.40)])}},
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
                "name": "lanna-pijum-sami-fadno",
                "gain": "-3.2dB",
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
                "name": "lozi-silimba-assam-pepa",
                "gain": "-3.2dB",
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
            {"name": "toraja-lembang-pads", "gain": "-1.8dB", "pan": -0.20, "patch": {"extends": "toraja-lembang"}, "score": t_clarsach.finish()},
            {"name": "lozi-kangombio-carnival", "gain": "-1.2dB", "pan": -0.20, "patch": {"extends": "lozi-kangombio"}, "score": t_paraguay.finish()},
            {
                "name": "toraja-pompang-lanna-pijum-chords",
                "gain": "-4.8dB",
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
            {"name": "sami-guovssahas-motorik", "gain": "-2.6dB", "pan": 0.16, "patch": {"extends": "sami-guovssahas"}, "score": t_baroque.finish()},
            {"name": "sami-boska-bridge", "gain": "-1.0dB", "pan": -0.14, "patch": {"extends": "sami-boska"}, "score": t_saung.finish()},
            {
                "name": "lanna-pinpia-lozi-kangombio-cascade",
                "gain": "-1.4dB",
                "pan": 0.28,
                "auto": {"dr": {"points": pts_list([(0, 0.30), (140, 0.76), (250, 0.38), (330, 0.78), (374, 0.42)])}},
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
                "name": "assam-xutuli-lanna-salo-solo",
                "gain": "-0.8dB",
                "pan": -0.32,
                "auto": {"pr": {"points": pts_list([(0, 0.25), (140, 0.76), (260, 0.74), (374, 0.40)])}},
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
            {"name": "sami-boska-drone", "gain": "+2.2dB", "pan": -0.14, "patch": {"extends": "sami-boska"}, "score": t_rebab.finish()},
            {"name": "assam-pepa-counter", "gain": "+1.6dB", "pan": 0.18, "patch": {"extends": "assam-pepa"}, "score": t_tanbur.finish()},
            {"name": "lozi-ngongi-bhortaal-counter", "gain": "+1.6dB", "pan": -0.18, "patch": {"extends": "lozi-ngongi"}, "score": t_cumbus.finish()},
            {
                "name": "lozi-namalwa-toraja-gandang",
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
                "name": "lanna-klongsabat-sami-goavddis",
                "gain": "-3.2dB",
                "pan": 0.36,
                "auto": {"sw": {"points": pts_list([(0, 0.35), (140, 0.78), (260, 0.74), (374, 0.40)])}},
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
                "name": "sami-riemna-lozi-ngongi-bhortaal",
                "gain": "+3.2dB",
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
                "name": "assam-bihudhol-lozi-namalwa-karombi",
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
                "name": "lozi-maoma-lanna-klongsabat-goavddis",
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
                "name": "motorik-bass-lozi-maoma-assam-bihudhol",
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
                "score": t_bass.finish(),
            },
            {
                "name": "lanna-pijum-assam-pepa-duel",
                "gain": "+1.4dB",
                "pan": 0.26,
                "patch": {
                    "extends": "lanna-pijum",
                    "synth": {
                        "layers": [
                            {"type": "lanna", "level": 0.58, "lanna": {"kind": "pijum", "lanna": 0.54, "teak": 0.56, "bite": 0.50, "temple": 0.48, "sustain": 0.66, "spread": 0.56}},
                            {"type": "assam", "level": 0.52, "assam": {"kind": "pepa", "majuli": 0.44, "sustain": 0.64, "spread": 0.56, "bihu": 0.52, "bite": 0.50, "kansa": 0.56}},
                        ],
                        "amp": "a=4ms d=170ms s=0.76 r=160ms",
                    },
                },
                "score": t_duel.finish(),
            },
            {
                "name": "carnival-lanna-pinpia-toraja-gesok-sde3000",
                "gain": "+0.6dB",
                "pan": 0.26,
                "auto": {"sw": {"points": pts_list([(0, 0.20), (88, 0.78), (160, 0.84), (240, 0.20), (288, 0.82), (374, 0.35)])}},
                "patch": {
                    "extends": "lanna-pinpia",
                    "synth": {
                        "layers": [
                            {"type": "lanna", "level": 0.58, "lanna": {"kind": "pinpia", "lanna": {"value": 0.44, "mod": [{"src": "auto.sw", "amount": 0.26}]}, "teak": 0.58, "bite": 0.50, "temple": 0.48, "sustain": 0.66, "spread": 0.56}},
                            {"type": "toraja", "level": 0.52, "toraja": {"kind": "gesok", "tongkonan": 0.44, "sustain": 0.64, "spread": 0.56, "rambu": {"value": 0.46, "mod": [{"src": "auto.sw", "amount": 0.24}]}, "bite": 0.50, "nangka": 0.58}},
                        ],
                        "amp": "a=4ms d=165ms s=0.76 r=160ms",
                    },
                    "fx": ["echobox kind=sde3000 time=0.34 feedback=0.40 mod_depth=0.28 tone=0.64 spread=0.72 mix=0.38"],
                },
                "score": t_sde.finish(),
            },
            {
                "name": "motorik-kit-compex",
                "gain": "-3.2dB",
                "pan": 0.0,
                "patch": {
                    "extends": "drumbox-tr909",
                    "fx": ["limitbox kind=compex drive=0.62 release=0.52 tone=0.66 iron=0.64 spread=0.46 mix=0.76"],
                },
                "score": t_kit.finish(),
            },
        ],
        "master": {
            "gain": "0.0dB",
            "fx": [
                "gain gain=-2.2dB",
                "filter kind=hp cutoff=26Hz",
                "filter kind=lowshelf cutoff=155Hz gain=+12.0dB",
                "filter kind=peak cutoff=71Hz q=1.80 gain=-6.5dB",
                "filter kind=peak cutoff=265Hz q=1.10 gain=-3.2dB",
                "filter kind=peak cutoff=1200Hz q=0.60 gain=+2.4dB",
                "filter kind=highshelf cutoff=5400Hz gain=-7.2dB",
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
