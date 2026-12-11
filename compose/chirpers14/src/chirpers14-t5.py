#!/usr/bin/env python3
"""Generator for chirpers14-t5 v10 (live z115 pin efd14ad5):
G-Major Motorik Carnival — Early Keyboards, Mediterranean Lutes, Vintage Limiters & Studio DI Boxes.

Keeps chirpers14-t5's 6-movement 380-beat (195.4 s) Motorik-Carnival form (132 bpm 4/4 G Major ->
108 bpm 9/8 E Harmonic Minor -> 148 bpm 4/4 G Mixolydian -> 84 bpm 3/4 hushed Ab Lydian valley ->
132 bpm 4/4 faithful reprise -> 108 bpm 9/8 grand finale) while showcasing ALL 20 newly live z114
modes:
  - All 5 `folkharp` world harps (`clarsach`, `paraguayan`, `konghou`, `saung`, `baroqueharp`;
    backed by 5 new libguard-clean `folkharp-*` patches)
  - All 5 inline `shimmerbox` cathedral shimmer reverbs (`bigsky`, `mercury7`, `polara`, `slo`,
    `afterneath`) with live `shimmer`/`decay`/`tone` automation
  - All 5 inline `silkroad` Persian/Turkish/Arab strings (`santur`, `kamancheh`, `rebab`, `tanbur`,
    `cumbus`) with live `attack`/`ornament` automation
  - All 5 inline `frameperc` Carnatic/Persian/Arabic drums (`ghatam`, `tombak`, `riq`, `kanjira`,
    `pakhawaj`) with live `jingle`/`bend` automation
"""

from __future__ import annotations

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "songs" / "chirpers14-t5.yaml"

S1, S2, S3, S4, S5, S6, END = 0, 64, 136, 200, 248, 320, 380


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
    t_g1.seek(S6 + 9 * 4.5)
    t_g1.add("E5", 1.5, 0.74)
    t_g1.add("B4", 1.5, 0.72)
    t_g1.add("G4", 1.5, 0.70)
    t_g1.add("G4,B4,D5", 3.5, 0.62)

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
    for bar in range(16):
        b0 = S3 + bar * 4
        for off, p, d, v in zeze_mix[bar % 4]:
            t_santur.seek(b0 + off)
            t_santur.add(p, d, v)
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
    for si, (start, bars) in enumerate([(S2, 16), (S6, 11)]):
        for bar in range(bars):
            b0 = start + bar * 4.5
            for off, p, d, v in kam_98_pats[(bar + si) % 4]:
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

    ghatam_pats = [
        [(0.5, "G3", 0.66), (1.25, "D4", 0.70), (2.25, "B3", 0.64), (3.5, "E4", 0.68)],
        [(0.25, "G3", 0.64), (1.5, "E4", 0.70), (2.75, "D4", 0.66), (3.5, "B3", 0.68)],
        [(0.5, "D4", 0.68), (1.25, "B3", 0.64), (2.0, "G3", 0.72), (3.25, "E4", 0.68)],
        [(0.5, "G3", 0.68), (1.0, "B3", 0.62), (1.75, "D4", 0.72), (2.75, "E4", 0.68), (3.5, "D4", 0.70)],
    ]
    for si, (start, bars) in enumerate([(S1, 16), (S3, 16), (S5, 16)]):
        for bar in range(bars):
            b0 = start + bar * 4
            for off, p, v in ghatam_pats[(bar + si) % 4]:
                t_ghatam.seek(b0 + off)
                t_ghatam.add(p, 0.30, v)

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
    for bar in range(16):
        b0 = S1 + bar * 4
        for off, p, v in riq_4[bar % 4]:
            t_riq.seek(b0 + off)
            t_riq.add(p, 0.22, v)
    for bar in range(16):
        b0 = S2 + bar * 4.5
        for off, p, v in riq_9[bar % 3]:
            t_riq.seek(b0 + off)
            t_riq.add(p, 0.24, v)
    for bar in range(16):
        b0 = S5 + bar * 4
        for off, p, v in riq_4[(bar + 2) % 4]:
            t_riq.seek(b0 + off)
            t_riq.add(p, 0.22, v)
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
    for bar in range(16):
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

    def add_motorik(start: float) -> None:
        pats = [
            [(0.0, "C2", 0.96), (0.5, "C2,F#4", 0.76), (1.0, "D3", 0.94), (1.5, "C2,F#4", 0.80), (2.0, "C2", 0.94), (2.75, "C2", 0.74), (3.0, "D3", 0.96), (3.5, "A4", 0.66)],
            [(0.0, "C2", 0.94), (0.5, "F#4", 0.64), (1.0, "D3,F#4", 0.92), (1.5, "C2", 0.80), (2.0, "C2,F#4", 0.94), (2.5, "F#4", 0.60), (3.0, "D3", 0.96), (3.5, "C2,F#4", 0.72)],
            [(0.0, "C2,A4", 0.98), (0.75, "C2", 0.70), (1.0, "D3", 0.94), (1.5, "C2,F#4", 0.84), (2.0, "C2", 0.92), (2.5, "A4", 0.66), (2.75, "C2", 0.78), (3.0, "D3", 0.96)],
            [(0.0, "C2", 0.96), (0.5, "C2,F#4", 0.78), (1.0, "D3", 0.96), (1.5, "C2,F#4", 0.82), (2.0, "C2", 0.94), (2.5, "D3", 0.74), (3.0, "D3,A4", 0.98), (3.5, "D3", 0.80), (3.75, "C2", 0.70)],
        ]
        for bar in range(16):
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
    add_motorik(S3)
    add_motorik(S5)
    add_carnival(S6, 11)

    return {
        "meta": {
            "title": "Motorik 9/8 Carnival — Himalaya, Sahara, Kandy & Candombe",
            "artist": "chirpers",
            "album": "Demo Tape",
            "track": 5,
        },
        "about": (
            "Demo Tape t5 v25 (live z124 pin 64679dba, evolving 4-phrase S2/S6 9/8 forro-pifano, S1/S5 palmwine-gome & S3 cumbia-gaitahembra call-and-response): showcases all 20/20 newly live z124 modes across all four "
            "freshly landed engines — mapuche-* x5 (trutruka, kultrun, pifilka, erke, kaskawilla), cumbia-* x5 "
            "(tambora, alegre, gaitahembra, canademillo, guache), palmwine-* x5 (gome, atumpan, seprewa, algaita, axatse), "
            "and forro-* x5 (zabumba, sanfona, rabeca, pifano, triangulo) with musical non-max defaults and live expressive "
            "automation over the 380-beat G-Major Motorik & 9/8 Carnival."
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
                "name": "himalaya-dramyin-lead",
                "gain": "-4.6dB",
                "pan": -0.22,
                "patch": {
                    "extends": "himalaya-dramyin",
                    "synth": {
                        "layers": [{
                            "type": "himalaya",
                            "himalaya": {"kind": "dramyin", "breath": {"value": 0.52, "mod": [{"src": "auto.x", "amount": 0.24}]}, "ornament": 0.46, "bite": 0.52, "ridge": 0.56, "sustain": 0.70, "spread": 0.60},
                        }],
                        "amp": "a=4ms d=170ms s=0.80 r=155ms",
                    },
                },
                "auto": {"x": {"points": pts_list([(0, 0.2), (64, 0.9), (136, 0.5), (200, 0.85), (248, 0.3), (320, 0.9), (380, 0.4)])}},
                "score": t_g1.finish(),
            },
            {
                "name": "sahara-tehardent-lead",
                "gain": "-4.8dB",
                "pan": 0.22,
                "patch": {
                    "extends": "sahara-tehardent",
                    "synth": {
                        "layers": [{
                            "type": "sahara",
                            "sahara": {"kind": "tehardent", "sand": {"value": 0.52, "mod": [{"src": "auto.x", "amount": 0.24}]}, "slide": 0.50, "bite": 0.54, "dunes": 0.56, "sustain": 0.70, "spread": 0.60},
                        }],
                        "amp": "a=3ms d=165ms s=0.80 r=150ms",
                    },
                },
                "auto": {"x": {"points": pts_list([(0, 0.3), (136, 0.85), (248, 0.4), (320, 0.9), (380, 0.5)])}},
                "score": t_g2.finish(),
            },
            {
                "name": "himalaya-piwang-gyaling",
                "gain": "-5.2dB",
                "pan": -0.34,
                "patch": {
                    "extends": "himalaya-piwang",
                    "synth": {
                        "layers": [
                            {"type": "himalaya", "level": 0.70, "himalaya": {"kind": "piwang", "breath": 0.64, "ornament": 0.52, "bite": 0.48, "ridge": 0.58, "sustain": 0.72, "spread": 0.60}},
                            {"type": "himalaya", "level": 0.50, "himalaya": {"kind": "gyaling", "breath": 0.62, "ornament": 0.48, "bite": 0.52, "ridge": 0.56, "sustain": 0.70, "spread": 0.60}},
                        ],
                        "amp": "a=10ms d=175ms s=0.84 r=160ms",
                    },
                },
                "score": t_g3.finish(),
            },
            {
                "name": "sahara-tidinit-ardin",
                "gain": "-5.2dB",
                "pan": 0.34,
                "patch": {
                    "extends": "sahara-tidinit",
                    "synth": {
                        "layers": [
                            {"type": "sahara", "level": 0.70, "sahara": {"kind": "tidinit", "sand": 0.60, "slide": 0.46, "bite": 0.50, "dunes": 0.54, "sustain": 0.68, "spread": 0.60}},
                            {"type": "sahara", "level": 0.52, "sahara": {"kind": "ardin", "sand": 0.56, "slide": 0.44, "bite": 0.48, "dunes": 0.54, "sustain": 0.68, "spread": 0.60}},
                        ],
                        "amp": "a=4ms d=165ms s=0.78 r=155ms",
                    },
                },
                "score": t_g4.finish(),
            },
            {
                "name": "sahara-tidinit-pads",
                "gain": "-6.4dB",
                "pan": -0.18,
                "patch": {
                    "extends": "sahara-tidinit",
                    "synth": {
                        "layers": [{
                            "type": "sahara",
                            "sahara": {"kind": "tidinit", "sand": {"value": 0.48, "mod": [{"src": "auto.x", "amount": 0.24}]}, "slide": 0.44, "bite": 0.46, "dunes": 0.56, "sustain": 0.70, "spread": 0.60},
                        }],
                        "amp": "a=6ms d=175ms s=0.80 r=160ms",
                    },
                },
                "auto": {"x": {"points": pts_list([(0, 0.3), (136, 0.85), (248, 0.4), (380, 0.8)])}},
                "score": t_clarsach.finish(),
            },
            {"name": "himalaya-dramyin-carnival", "gain": "-5.8dB", "pan": -0.20, "patch": {"extends": "himalaya-dramyin"}, "score": t_paraguay.finish()},
            {
                "name": "himalaya-gyaling-chords",
                "gain": "-6.0dB",
                "pan": 0.24,
                "patch": {
                    "extends": "himalaya-gyaling",
                    "synth": {
                        "layers": [{
                            "type": "himalaya",
                            "himalaya": {"kind": "gyaling", "breath": {"value": 0.52, "mod": [{"src": "auto.x", "amount": 0.22}]}, "ornament": 0.46, "bite": 0.48, "ridge": 0.56, "sustain": 0.72, "spread": 0.60},
                        }],
                        "amp": "a=12ms d=175ms s=0.84 r=160ms",
                    },
                },
                "auto": {"x": {"points": pts_list([(0, 0.3), (136, 0.9), (320, 0.85), (380, 0.4)])}},
                "score": t_konghou.finish(),
            },
            {"name": "kandy-horanawa-lead", "gain": "-6.8dB", "pan": 0.16, "patch": {"extends": "kandy-horanawa"}, "score": t_baroque.finish()},
            {"name": "sahara-ardin-bridge", "gain": "-6.2dB", "pan": -0.14, "patch": {"extends": "sahara-ardin"}, "score": t_saung.finish()},
            {
                "name": "sahara-ardin-cascade",
                "gain": "-5.2dB",
                "pan": 0.28,
                "patch": {
                    "extends": "sahara-ardin",
                    "synth": {
                        "layers": [{
                            "type": "sahara",
                            "sahara": {"kind": "ardin", "sand": {"value": 0.50, "mod": [{"src": "auto.x", "amount": 0.22}]}, "slide": 0.46, "bite": 0.50, "dunes": 0.56, "sustain": 0.68, "spread": 0.62},
                        }],
                        "amp": "a=4ms d=165ms s=0.78 r=155ms",
                    },
                },
                "auto": {"x": {"points": pts_list([(0, 0.25), (136, 0.85), (248, 0.35), (380, 0.85)])}},
                "score": t_santur.finish(),
            },
            {
                "name": "himalaya-piwang-solo",
                "gain": "-5.6dB",
                "pan": -0.32,
                "patch": {
                    "extends": "himalaya-piwang",
                    "synth": {
                        "layers": [{
                            "type": "himalaya",
                            "himalaya": {"kind": "piwang", "breath": {"value": 0.52, "mod": [{"src": "auto.x", "amount": 0.22}]}, "ornament": 0.50, "bite": 0.48, "ridge": 0.58, "sustain": 0.72, "spread": 0.58},
                        }],
                        "amp": "a=12ms d=175ms s=0.84 r=160ms",
                    },
                },
                "auto": {"x": {"points": pts_list([(0, 0.2), (136, 0.9), (320, 0.8), (380, 0.4)])}},
                "score": t_kamancheh.finish(),
            },
            {"name": "himalaya-gyaling-drone", "gain": "-6.4dB", "pan": -0.14, "patch": {"extends": "himalaya-gyaling"}, "score": t_rebab.finish()},
            {"name": "sahara-tehardent-counter", "gain": "-6.0dB", "pan": 0.18, "patch": {"extends": "sahara-tehardent"}, "score": t_tanbur.finish()},
            {"name": "kandy-horanawa-counter", "gain": "-7.0dB", "pan": -0.18, "patch": {"extends": "kandy-horanawa"}, "score": t_cumbus.finish()},
            {
                "name": "himalaya-madal-kandy-yakbera",
                "gain": "-6.2dB",
                "pan": -0.22,
                "patch": {
                    "extends": "himalaya-madal",
                    "synth": {
                        "layers": [
                            {"type": "himalaya", "level": 0.68, "himalaya": {"kind": "madal", "breath": 0.62, "ornament": 0.46, "bite": 0.52, "ridge": 0.52, "sustain": 0.58, "spread": 0.56}},
                            {"type": "kandy", "level": 0.54, "kandy": {"kind": "yakbera", "tala": 0.60, "bite": 0.54, "kohomba": 0.58, "perahera": 0.54, "sustain": 0.60, "spread": 0.58}},
                        ],
                        "amp": "a=2ms d=145ms s=0.72 r=135ms",
                    },
                },
                "score": t_ghatam.finish(),
            },
            {
                "name": "candombe-repique-kandy-getabera",
                "gain": "-6.0dB",
                "pan": 0.24,
                "auto": {"sw": {"points": pts_list([(0, 0.35), (136, 0.86), (248, 0.45), (360, 0.84)])}},
                "patch": {
                    "extends": "candombe-repique",
                    "synth": {
                        "layers": [
                            {"type": "candombe", "level": 0.68, "candombe": {"kind": "repique", "llamada": {"value": 0.52, "mod": [{"src": "auto.sw", "amount": 0.24}]}, "bite": 0.58, "ceibo": 0.56, "barrio": 0.54, "sustain": 0.60, "spread": 0.62}},
                            {"type": "kandy", "level": 0.52, "kandy": {"kind": "getabera", "tala": 0.60, "bite": 0.56, "kohomba": 0.56, "perahera": 0.56, "sustain": 0.60, "spread": 0.60}},
                        ],
                        "amp": "a=2ms d=135ms s=0.70 r=130ms",
                    },
                },
                "score": t_tombak.finish(),
            },
            {
                "name": "himalaya-damphu-kandy-thalampata",
                "gain": "-6.4dB",
                "pan": -0.36,
                "patch": {
                    "extends": "himalaya-damphu",
                    "synth": {
                        "layers": [
                            {"type": "himalaya", "level": 0.68, "himalaya": {"kind": "damphu", "breath": 0.60, "ornament": 0.48, "bite": 0.54, "ridge": 0.54, "sustain": 0.58, "spread": 0.62}},
                            {"type": "kandy", "level": 0.52, "kandy": {"kind": "thalampata", "tala": 0.58, "bite": 0.46, "kohomba": 0.54, "perahera": 0.54, "sustain": 0.56, "spread": 0.64}},
                        ],
                        "amp": "a=2ms d=130ms s=0.68 r=125ms",
                    },
                },
                "score": t_riq.finish(),
            },
            {
                "name": "candombe-chajchas-tamborchico",
                "gain": "-6.4dB",
                "pan": 0.36,
                "patch": {
                    "extends": "candombe-chajchas",
                    "synth": {
                        "layers": [
                            {"type": "candombe", "level": 0.64, "candombe": {"kind": "chajchas", "llamada": 0.58, "bite": 0.46, "ceibo": 0.52, "barrio": 0.54, "sustain": 0.56, "spread": 0.64}},
                            {"type": "candombe", "level": 0.56, "candombe": {"kind": "tamborchico", "llamada": 0.60, "bite": 0.50, "ceibo": 0.54, "barrio": 0.54, "sustain": 0.58, "spread": 0.64}},
                        ],
                        "amp": "a=2ms d=130ms s=0.68 r=125ms",
                    },
                },
                "score": t_kanjira.finish(),
            },
            {
                "name": "sahara-tinde-tbal-candombe-piano",
                "gain": "-6.4dB",
                "pan": 0.0,
                "patch": {
                    "extends": "sahara-tinde",
                    "synth": {
                        "layers": [
                            {"type": "sahara", "level": 0.64, "sahara": {"kind": "tinde", "sand": 0.60, "slide": 0.44, "bite": 0.50, "dunes": 0.52, "sustain": 0.58, "spread": 0.54}},
                            {"type": "sahara", "level": 0.52, "sahara": {"kind": "tbal", "sand": 0.60, "slide": 0.46, "bite": 0.54, "dunes": 0.54, "sustain": 0.60, "spread": 0.56}},
                            {"type": "candombe", "level": 0.50, "candombe": {"kind": "tamborpiano", "llamada": 0.60, "bite": 0.54, "ceibo": 0.58, "barrio": 0.54, "sustain": 0.60, "spread": 0.54}},
                        ],
                        "amp": "a=2ms d=145ms s=0.70 r=135ms",
                    },
                },
                "score": t_pakhawaj.finish(),
            },
            {
                "name": "motorik-bass-candombe-bombo-kandy-thammattama",
                "gain": "-5.2dB",
                "pan": 0.0,
                "patch": {
                    "extends": "candombe-bomboleguero",
                    "synth": {
                        "layers": [
                            {"type": "osc", "wave": "sine", "level": 0.85},
                            {"type": "ebass", "ebass": {"kind": "pbass", "attack": 0.62, "body": 0.74, "spread": 0.0, "tone": 0.56, "growl": 0.44, "mute": 0.16}},
                            {"type": "candombe", "level": 0.54, "candombe": {"kind": "bomboleguero", "llamada": 0.60, "bite": 0.52, "ceibo": 0.60, "barrio": 0.52, "sustain": 0.62, "spread": 0.44}},
                            {"type": "kandy", "level": 0.42, "kandy": {"kind": "thammattama", "tala": 0.58, "bite": 0.50, "kohomba": 0.56, "perahera": 0.52, "sustain": 0.58, "spread": 0.44}},
                        ],
                        "amp": "a=4ms d=170ms s=0.80 r=155ms",
                    },
                },
                "score": t_bass.finish(),
            },
            {
                "name": "motorik-kit-compex",
                "gain": "-3.2dB",
                "pan": 0.0,
                "patch": {
                    "extends": "drumbox-tr909",
                    "fx": ["limitbox kind=compex drive=0.62 release=0.52 tone=0.66 iron=0.64 spread=0.46 mix=0.74"],
                },
                "score": t_kit.finish(),
            },
        ],
        "master": {
            "gain": "0.0dB",
            "fx": [
                "gain gain=-3.2dB",
                "filter kind=hp cutoff=26Hz",
                "filter kind=peak cutoff=54Hz q=0.80 gain=7.2dB",
                "filter kind=lowshelf cutoff=140Hz gain=5.0dB",
                "filter kind=peak cutoff=820Hz q=0.80 gain=-0.4dB",
                "filter kind=peak cutoff=2600Hz q=1.00 gain=-4.6dB",
                "filter kind=highshelf cutoff=3400Hz gain=-12.6dB",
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
