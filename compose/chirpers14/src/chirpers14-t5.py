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
    for bar in range(11):
        b0 = S6 + bar * 4.5
        t_g1.seek(b0)
        if bar == 10:
            t_g1.add("G4,B4,D5", 3.5, 0.62)
        else:
            seq = (
                [("C5", 1.5, 0.80), ("E5", 1.5, 0.84), ("G5", 1.5, 0.82)]
                if bar % 2 == 0
                else [("F5", 1.5, 0.84), ("D5", 1.5, 0.80), ("C5", 1.5, 0.78)]
            )
            for p, d, v in seq:
                t_g1.add(p, d, v)

    em_ch = ["E3,G3,B3,D#4", "C3,E3,G3,B3", "A2,C3,E3,G3", "B2,D#3,F#3,A3"]
    for bar in range(16):
        t_g2.seek(S2 + bar * 4.5)
        t_g2.add(em_ch[bar % 4], 4.0, 0.64)
    ab_ch = ["Ab3,C4,Eb4,G4", "Bb3,D4,F4,Ab4", "F3,Ab3,C4,Eb4", "Eb3,G3,Bb3,D4"]
    for i in range(4):
        t_g2.seek(S4 + i * 12)
        t_g2.add(ab_ch[i], 10.6, 0.22)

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

    for bar in range(0, 16, 4):
        t_paraguay.seek(S1 + bar * 4 + 8.0)
        for p, d in [("B4", 1.5), ("D5", 1.5), ("E5", 2.0), ("D5", 1.5), ("B4", 1.5)]:
            t_paraguay.add(p, d, 0.74)
    for bar in range(0, 16, 2):
        t_paraguay.seek(S3 + bar * 4)
        t_paraguay.add(["G4", "F4", "C5", "D5"][(bar // 2) % 4], 3.4, 0.74)
    for bar in range(0, 16, 4):
        t_paraguay.seek(S5 + bar * 4 + 8.0)
        for p, d in [("B4", 1.5), ("D5", 1.5), ("E5", 2.0), ("D5", 1.5), ("B4", 1.5)]:
            t_paraguay.add(p, d, 0.74)

    for bar in range(16):
        t_konghou.seek(S2 + bar * 4.5)
        t_konghou.add(["E2,B2", "C2,G2", "A1,E2", "B1,F#2"][bar % 4], 3.8, 0.74)
    for bar in range(16):
        b0 = S3 + bar * 4
        r = ["G2,D3", "F2,C3", "C3,G3", "D3,A3"][(bar // 2) % 4]
        t_konghou.seek(b0)
        t_konghou.add(r, 1.5, 0.76)
        t_konghou.seek(b0 + 2.0)
        t_konghou.add(r, 1.5, 0.72)
    for bar in range(11):
        t_konghou.seek(S6 + bar * 4.5)
        t_konghou.add(["G2,D3", "C2,G2", "D2,A2", "E2,B2"][bar % 4], 3.8, 0.74)

    baroque_98 = [
        ("E5", 1.5, 0.76), ("F#5", 1.5, 0.74), ("G5", 1.5, 0.80),
        ("F#5", 1.5, 0.74), ("E5", 1.5, 0.76), ("D#5", 1.5, 0.78),
    ]
    for rep in range(8):
        t_baroque.seek(S2 + rep * 9.0)
        for p, d, v in baroque_98:
            t_baroque.add(p, d, v)
    for rep in range(5):
        t_baroque.seek(S6 + rep * 9.0)
        for p, d, v in baroque_98:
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

    for bar in range(16):
        b0 = S1 + bar * 4
        sc = ["G4", "A4", "B4", "D5", "E5"]
        for k in range(4):
            t_santur.seek(b0 + k + 0.25)
            t_santur.add(sc[(bar + k * 2) % 5], 0.52, 0.68 if k % 2 == 0 else 0.56)
    for bar in range(16):
        b0 = S3 + bar * 4
        sc = ["G4", "F4", "C5", "D5", "Bb4"]
        for k in range(4):
            t_santur.seek(b0 + k + 0.25)
            t_santur.add(sc[(bar + k * 2) % 5], 0.42, 0.72 if k % 2 == 0 else 0.60)
    for bar in range(16):
        b0 = S5 + bar * 4
        sc = ["G4", "A4", "B4", "D5", "E5"]
        for k in range(4):
            t_santur.seek(b0 + k + 0.25)
            t_santur.add(sc[(bar + k * 2) % 5], 0.52, 0.68 if k % 2 == 0 else 0.56)

    for start, bars in [(S2, 16), (S6, 11)]:
        for bar in range(bars):
            b0 = start + bar * 4.5
            for off, p in [(0.0, "E4"), (0.75, "B4"), (1.5, "E4"), (2.5, "G4"), (3.25, "B4")]:
                t_kamancheh.seek(b0 + off)
                t_kamancheh.add(p, 0.42, 0.68)

    for i in range(4):
        t_rebab.seek(S4 + i * 12 + 2.0)
        t_rebab.add(["Ab4", "Bb4", "F4", "Eb4"][i], 8.6, 0.24)
    for bar in range(0, 10, 2):
        t_rebab.seek(S6 + bar * 4.5 + 1.5)
        t_rebab.add(["G4", "E4", "C5", "D5", "G4"][bar // 2], 6.8, 0.52)
    t_rebab.seek(S6 + 45.0)
    t_rebab.add("G4", 3.8, 0.48)

    for bar in range(0, 16, 4):
        t_tanbur.seek(S1 + bar * 4 + 2.0)
        t_tanbur.add(["G3,D4", "C3,G3", "D3,A3", "E3,B3"][bar // 4], 12.0, 0.48)
    for i in range(4):
        t_tanbur.seek(S4 + i * 12 + 3.0)
        t_tanbur.add(["Ab3,Eb4", "Bb3,F4", "F3,C4", "Eb3,Bb3"][i], 7.8, 0.22)
    for bar in range(0, 16, 4):
        t_tanbur.seek(S5 + bar * 4 + 2.0)
        t_tanbur.add(["G3,D4", "C3,G3", "D3,A3", "E3,B3"][bar // 4], 12.0, 0.48)

    for bar in range(16):
        b0 = S2 + bar * 4.5
        mel = ["E4", "G4", "B4", "C5", "B4"] if bar % 2 == 0 else ["D#5", "B4", "A4", "G4", "E4"]
        for i, off in enumerate([0.0, 0.75, 1.5, 2.25, 3.25]):
            t_cumbus.seek(b0 + off)
            t_cumbus.add(mel[i], 0.50, 0.70)
    for bar in range(16):
        b0 = S3 + bar * 4
        for off, idx in [(0.0, 0), (0.5, 2), (1.5, 1), (2.0, 3), (3.0, 4)]:
            t_cumbus.seek(b0 + off)
            t_cumbus.add(["G3", "F3", "C4", "D4", "Bb3"][(idx + bar) % 5], 0.38, 0.68)

    # ------------------------------------------------------------------
    # 4. ALL 5 INLINE FRAMEPERC DRUMS (ghatam, tombak, riq, kanjira, pakhawaj)
    #    (Silent in S4 hushed valley to preserve wide dynamic contrast!)
    # ------------------------------------------------------------------
    t_ghatam = Lane()    # S1, S3 & S5 South Indian terracotta clay pot syncopation
    t_tombak = Lane()    # S2 9/8 & S6 Persian goblet zarb carnival pulse
    t_riq = Lane()       # S1, S2, S5 & S6 Arabic tambourine hammered brass zill shimmer (live jingle)
    t_kanjira = Lane()   # S3 148 bpm & S5 jackfruit frame drum elastic gumki pitch-dip (live bend)
    t_pakhawaj = Lane()  # S1, S2, S3, S5 & S6 Dhrupad booming barrel-drum anchors

    for start, bars in [(S1, 16), (S3, 16), (S5, 16)]:
        for bar in range(bars):
            b0 = start + bar * 4
            for off, p, v in [(0.5, "G3", 0.66), (1.25, "D4", 0.70), (2.25, "B3", 0.64), (3.5, "E4", 0.68)]:
                t_ghatam.seek(b0 + off)
                t_ghatam.add(p, 0.30, v)

    for start, bars in [(S2, 16), (S6, 11)]:
        for bar in range(bars):
            b0 = start + bar * 4.5
            for off, p, v in [(0.0, "E2", 0.80), (1.0, "B2", 0.68), (2.0, "E3", 0.74), (3.25, "B2", 0.72), (4.0, "E2", 0.66)]:
                t_tombak.seek(b0 + off)
                t_tombak.add(p, 0.34, v)

    for bar in range(16):
        b0 = S1 + bar * 4
        for off, p, v in [(0.25, "D4", 0.62), (1.5, "G4", 0.68), (2.75, "D4", 0.64), (3.75, "A4", 0.66)]:
            t_riq.seek(b0 + off)
            t_riq.add(p, 0.22, v)
    for bar in range(16):
        b0 = S2 + bar * 4.5
        for off, p, v in [(0.75, "E4", 0.64), (2.25, "B4", 0.66), (3.75, "G4", 0.68)]:
            t_riq.seek(b0 + off)
            t_riq.add(p, 0.24, v)
    for bar in range(16):
        b0 = S5 + bar * 4
        for off, p, v in [(0.25, "D4", 0.62), (1.5, "G4", 0.68), (2.75, "D4", 0.64), (3.75, "A4", 0.66)]:
            t_riq.seek(b0 + off)
            t_riq.add(p, 0.22, v)
    for bar in range(11):
        b0 = S6 + bar * 4.5
        for off, p, v in [(0.75, "E4", 0.64), (2.25, "B4", 0.66), (3.75, "G4", 0.68)]:
            t_riq.seek(b0 + off)
            t_riq.add(p, 0.24, v)

    for start in (S3, S5):
        for bar in range(16):
            b0 = start + bar * 4
            for off, p, v in [(0.75, "G2", 0.74), (1.75, "D3", 0.68), (3.0, "G2", 0.76)]:
                t_kanjira.seek(b0 + off)
                t_kanjira.add(p, 0.36, v)

    for bar in range(16):
        b0 = S1 + bar * 4
        t_pakhawaj.seek(b0)
        t_pakhawaj.add("G1", 0.85, 0.82)
        t_pakhawaj.seek(b0 + 2.0)
        t_pakhawaj.add("D2", 0.75, 0.76)
    for bar in range(16):
        b0 = S2 + bar * 4.5
        t_pakhawaj.seek(b0)
        t_pakhawaj.add("E1", 0.90, 0.80)
        t_pakhawaj.seek(b0 + 2.5)
        t_pakhawaj.add("B1", 0.80, 0.74)
    for bar in range(16):
        b0 = S3 + bar * 4
        t_pakhawaj.seek(b0)
        t_pakhawaj.add("G1", 0.85, 0.82)
        t_pakhawaj.seek(b0 + 2.0)
        t_pakhawaj.add("D2", 0.75, 0.76)
    for bar in range(16):
        b0 = S5 + bar * 4
        t_pakhawaj.seek(b0)
        t_pakhawaj.add("G1", 0.85, 0.82)
        t_pakhawaj.seek(b0 + 2.0)
        t_pakhawaj.add("D2", 0.75, 0.76)
    for bar in range(11):
        b0 = S6 + bar * 4.5
        t_pakhawaj.seek(b0)
        t_pakhawaj.add("G1", 0.90, 0.80)
        t_pakhawaj.seek(b0 + 2.5)
        t_pakhawaj.add("D2", 0.80, 0.74)

    # ------------------------------------------------------------------
    # 5. FOUNDATION: MOTORIK BASS & TR-909 KIT (SILENT IN S4)
    # ------------------------------------------------------------------
    t_bass = Lane()
    t_kit = Lane()

    for bar in range(16):
        b0 = S1 + bar * 4
        r = ["G1", "C2", "D2", "E1"][(bar // 2) % 4]
        for k in range(8):
            t_bass.seek(b0 + k * 0.5)
            t_bass.add(r, 0.42, 0.88 if k % 2 == 0 else 0.74)
    for bar in range(16):
        b0 = S3 + bar * 4
        r = ["G1", "F1", "C2", "D2"][(bar // 2) % 4]
        for k in range(4):
            t_bass.seek(b0 + k)
            t_bass.add(r, 0.82, 0.86)
    for bar in range(16):
        b0 = S5 + bar * 4
        r = ["G1", "C2", "D2", "E1"][(bar // 2) % 4]
        for k in range(8):
            t_bass.seek(b0 + k * 0.5)
            t_bass.add(r, 0.42, 0.88 if k % 2 == 0 else 0.74)

    def add_motorik(start: float) -> None:
        for bar in range(16):
            b0 = start + bar * 4
            for off, p, v in [
                (0.0, "C2", 0.96), (0.5, "C2,F#4", 0.78), (1.0, "D3", 0.94), (1.5, "C2,F#4", 0.82),
                (2.0, "C2", 0.94), (2.5, "F#4", 0.62), (2.75, "C2", 0.76), (3.0, "D3", 0.96), (3.5, "A4", 0.68),
            ]:
                t_kit.seek(b0 + off)
                t_kit.add(p, 0.16, v)

    def add_carnival(start: float, bars: int) -> None:
        for bar in range(bars):
            b0 = start + bar * 4.5
            for off, p, v in [
                (0.0, "C2", 0.94), (0.75, "F#4", 0.54), (1.5, "D3", 0.90),
                (2.25, "F#4", 0.52), (3.0, "C2", 0.88), (3.5, "D3", 0.84), (4.0, "A4", 0.60),
            ]:
                t_kit.seek(b0 + off)
                t_kit.add(p, 0.16, v)

    add_motorik(S1)
    add_carnival(S2, 16)
    add_motorik(S3)
    add_motorik(S5)
    add_carnival(S6, 11)

    return {
        "meta": {
            "title": "Motorik 9/8 Carnival — Talking Drums, Dub Preamps, Sound-System FX, British Folk & Library Cuts",
            "artist": "chirpers",
            "album": "Demo Tape",
            "track": 5,
        },
        "about": (
            "Demo Tape t5 v11 (live z116 pin 68a98dc2): keeps t5's 380-beat (195.4 s) G-Major "
            "Motorik / 9/8 E-Harmonic-Minor Carnival / 4/4 G-Mixolydian / 3/4 hushed Ab-Lydian "
            "valley form while showcasing all 15 newly live z116 modes: 5 new libguard-clean "
            "glassharp-* patches (glassharp, verrophone, glassmarimba, icebell, pyrophone), all 5 "
            "inline polynesia Pacific flutes & slit-drums (putorino, koauau, noseflute, toere, pate) "
            "with live breath/wood/vibrato automation, and all 5 inline synthpedal stompboxes "
            "(microsynth, bluebox, bitcommander, syb3, datacorrupter) with live sub/fuzz/filter."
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
            # --- 1. ALL 5 SOUNDSYS + ALL 5 INLINE DUBPRE HARDWARE PREAMPS (LAYERED ON GUITARS & SVT BASS) ---
            {
                "name": "guitar-dubchord-tubbyhp",
                "gain": "-5.2dB",
                "pan": -0.20,
                "auto": {"swp": {"points": pts_list([(0, 0.36), (96, 0.84), (174, 0.44), (282, 0.86), (346, 0.52)])}},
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
                "score": t_g1.finish(),
            },
            {
                "name": "guitar-spacehorn-rotaryiso",
                "gain": "-5.4dB",
                "pan": 0.22,
                "auto": {"dr": {"points": pts_list([(32, 0.36), (144, 0.80), (240, 0.44), (320, 0.82)])}},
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
                "score": t_g2.finish(),
            },
            {
                "name": "guitar-dubsiren-tubepre",
                "gain": "-5.6dB",
                "pan": -0.24,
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
                "score": t_g3.finish(),
            },
            {
                "name": "guitar-springslap-ukstepper",
                "gain": "-5.4dB",
                "pan": 0.24,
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
                "score": t_g4.finish(),
            },

            # --- 2. CHORDORGAN FAMILY x5 (magnus, bontempi, estey, chordette, clavietta; live z119 patches) ---
            {
                "name": "chordorgan-magnus",
                "auto": {"swp": {"points": pts_list([(0, 0.15), (96, 0.85), (192, 0.30), (288, 0.90), (380, 0.25)])}},
                "gain": "-6.2dB",
                "pan": 0.22,
                "patch": {
                    "extends": "chordorgan-magnus",
                    "synth": {
                        "layers": [{
                            "type": "chordorgan",
                            "chordorgan": {
                                "kind": "magnus",
                                "bellows": {"value": 0.64, "mod": [{"src": "auto.swp", "amount": 0.28}]},
                                "swell": {"value": 0.56, "mod": [{"src": "auto.swp", "amount": 0.34}]},
                                "tremulant": 0.28, "blower": 0.54, "coupler": 0.34, "spread": 0.64,
                            },
                        }],
                        "amp": "a=10ms d=160ms s=0.90 r=120ms",
                    },
                },
                "score": t_clarsach.finish(),
            },
            {"name": "chordorgan-bontempi", "gain": "-6.4dB", "pan": -0.20, "patch": {"extends": "chordorgan-bontempi"}, "score": t_paraguay.finish()},
            {
                "name": "chordorgan-estey",
                "auto": {"swp": {"points": pts_list([(0, 0.15), (96, 0.85), (192, 0.30), (288, 0.90), (380, 0.25)])}},
                "gain": "-5.6dB",
                "pan": 0.0,
                "patch": {
                    "extends": "chordorgan-estey",
                    "synth": {
                        "layers": [{
                            "type": "chordorgan",
                            "chordorgan": {
                                "kind": "estey",
                                "bellows": 0.76,
                                "swell": {"value": 0.46, "mod": [{"src": "auto.swp", "amount": 0.44}]},
                                "tremulant": 0.44, "blower": 0.34, "coupler": 0.54, "spread": 0.68,
                            },
                        }],
                        "amp": "a=18ms d=210ms s=0.92 r=170ms",
                    },
                },
                "score": t_konghou.finish(),
            },
            {"name": "chordorgan-chordette", "gain": "-6.2dB", "pan": 0.16, "patch": {"extends": "chordorgan-chordette"}, "score": t_baroque.finish()},
            {"name": "chordorgan-clavietta", "gain": "-6.0dB", "pan": -0.14, "patch": {"extends": "chordorgan-clavietta"}, "score": t_saung.finish()},
            # --- 3. KOREAN GUGAK x4 MELODIC + CAUCASUS KAMANCHA (live z119) ---
            {
                "name": "gugak-geomungo",
                "auto": {"swp": {"points": pts_list([(0, 0.15), (96, 0.85), (192, 0.30), (288, 0.90), (380, 0.25)])}},
                "gain": "-5.8dB",
                "pan": 0.24,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "gugak",
                            "gugak": {
                                "kind": "geomungo", "hall": 0.56, "sustain": 0.78, "spread": 0.72,
                                "nonghyeon": {"value": 0.44, "mod": [{"src": "auto.swp", "amount": 0.38}]},
                                "strike": 0.70, "wood": 0.72,
                            },
                        }],
                        "amp": "a=4ms d=180ms s=0.84 r=160ms",
                    },
                },
                "score": t_santur.finish(),
            },
            {
                "name": "gugak-haegeum",
                "auto": {"swp": {"points": pts_list([(0, 0.15), (96, 0.85), (192, 0.30), (288, 0.90), (380, 0.25)])}},
                "gain": "-5.8dB",
                "pan": -0.22,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "gugak",
                            "gugak": {
                                "kind": "haegeum", "hall": 0.56, "sustain": 0.78, "spread": 0.70,
                                "nonghyeon": {"value": 0.52, "mod": [{"src": "auto.swp", "amount": 0.36}]},
                                "strike": 0.68, "wood": 0.70,
                            },
                        }],
                        "amp": "a=14ms d=190ms s=0.86 r=160ms",
                    },
                },
                "score": t_kamancheh.finish(),
            },
            {
                "name": "gugak-piri",
                "gain": "-6.0dB",
                "pan": -0.18,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "gugak",
                            "gugak": {"kind": "piri", "hall": 0.54, "sustain": 0.74, "spread": 0.68, "nonghyeon": 0.56, "strike": 0.66, "wood": 0.70},
                        }],
                        "amp": "a=10ms d=180ms s=0.84 r=150ms",
                    },
                },
                "score": t_rebab.finish(),
            },
            {
                "name": "gugak-daegeum",
                "auto": {"swp": {"points": pts_list([(0, 0.15), (96, 0.85), (192, 0.30), (288, 0.90), (380, 0.25)])}},
                "gain": "-5.8dB",
                "pan": 0.20,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "gugak",
                            "gugak": {
                                "kind": "daegeum", "hall": 0.58, "sustain": 0.78, "spread": 0.72,
                                "nonghyeon": 0.58,
                                "strike": {"value": 0.50, "mod": [{"src": "auto.swp", "amount": 0.36}]},
                                "wood": 0.72,
                            },
                        }],
                        "amp": "a=12ms d=190ms s=0.86 r=160ms",
                    },
                },
                "score": t_tanbur.finish(),
            },
            {
                "name": "caucasus-kamancha",
                "auto": {"swp": {"points": pts_list([(0, 0.15), (96, 0.85), (192, 0.30), (288, 0.90), (380, 0.25)])}},
                "gain": "-5.8dB",
                "pan": -0.16,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "caucasus",
                            "caucasus": {
                                "kind": "kamancha", "gorge": 0.56, "sustain": 0.78, "spread": 0.72,
                                "mugham": {"value": 0.48, "mod": [{"src": "auto.swp", "amount": 0.38}]},
                                "bite": 0.68, "wood": 0.72,
                            },
                        }],
                        "amp": "a=12ms d=190ms s=0.86 r=160ms",
                    },
                },
                "score": t_cumbus.finish(),
            },
            # --- 4. GUGAK JANGGU + CAUCASUS DHOL, PANDURI, CHONGURI & BALABAN (live z119) ---
            {
                "name": "gugak-janggu",
                "auto": {"swp": {"points": pts_list([(0, 0.15), (96, 0.85), (192, 0.30), (288, 0.90), (380, 0.25)])}},
                "gain": "-4.6dB",
                "pan": -0.16,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "gugak",
                            "gugak": {
                                "kind": "janggu", "hall": 0.52, "sustain": 0.70, "spread": 0.68,
                                "nonghyeon": 0.50,
                                "strike": {"value": 0.56, "mod": [{"src": "auto.swp", "amount": 0.34}]},
                                "wood": 0.72,
                            },
                        }],
                        "amp": "a=2ms d=160ms s=0.80 r=130ms",
                    },
                },
                "score": t_ghatam.finish(),
            },
            {
                "name": "caucasus-dhol",
                "gain": "-4.8dB",
                "pan": 0.16,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "caucasus",
                            "caucasus": {"kind": "dhol", "gorge": 0.52, "sustain": 0.70, "spread": 0.68, "mugham": 0.46, "bite": 0.70, "wood": 0.74},
                        }],
                        "amp": "a=2ms d=160ms s=0.80 r=130ms",
                    },
                },
                "score": t_tombak.finish(),
            },
            {
                "name": "caucasus-panduri",
                "gain": "-5.6dB",
                "pan": -0.22,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "caucasus",
                            "caucasus": {"kind": "panduri", "gorge": 0.54, "sustain": 0.74, "spread": 0.70, "mugham": 0.52, "bite": 0.68, "wood": 0.70},
                        }],
                        "amp": "a=4ms d=170ms s=0.82 r=140ms",
                    },
                },
                "score": t_riq.finish(),
            },
            {
                "name": "caucasus-chonguri",
                "gain": "-6.4dB",
                "pan": 0.22,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "caucasus",
                            "caucasus": {"kind": "chonguri", "gorge": 0.54, "sustain": 0.74, "spread": 0.70, "mugham": 0.54, "bite": 0.66, "wood": 0.70},
                        }],
                        "amp": "a=4ms d=170ms s=0.82 r=140ms",
                    },
                },
                "score": t_kanjira.finish(),
            },
            {
                "name": "caucasus-balaban",
                "auto": {"swp": {"points": pts_list([(0, 0.15), (96, 0.85), (192, 0.30), (288, 0.90), (380, 0.25)])}},
                "gain": "-6.2dB",
                "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "caucasus",
                            "caucasus": {
                                "kind": "balaban", "gorge": 0.58, "sustain": 0.78, "spread": 0.68,
                                "mugham": {"value": 0.48, "mod": [{"src": "auto.swp", "amount": 0.36}]},
                                "bite": 0.62, "wood": 0.76,
                            },
                        }],
                        "amp": "a=14ms d=190ms s=0.86 r=160ms",
                    },
                },
                "score": t_pakhawaj.finish(),
            },
            # --- 5. MOTORIK FOUNDATION: PBASS + SOUNDSYS SUBDROP + DUBPRE SHAKASCOOP + TR909 COMPEX ---
            {
                "name": "motorik-bass-subdrop-shakascoop",
                "gain": "-4.0dB",
                "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [
                            {"type": "ebass", "ebass": {"kind": "pbass", "attack": 0.58, "body": 0.62, "spread": 0.28, "tone": 0.56, "growl": 0.42, "mute": 0.18}},
                            {"type": "soundsys", "level": 0.34, "soundsys": {"kind": "subdrop", "tank": 0.54, "sustain": 0.54, "spread": 0.20, "sweep": 0.42, "rate": 0.36, "grit": 0.42}},
                        ],
                        "amp": "a=4ms d=180ms s=0.86 r=140ms",
                    },
                    "fx": [
                        "dubpre kind=shakascoop sub=0.72 mid=0.52 high=0.54 drive=0.48 sweep=0.50 spread=0.30 mix=0.52",
                        "dibox kind=reddi drive=0.64 body=0.74 air=0.52 pad=0.08 spread=0.40 mix=0.92",
                    ],
                },
                "score": t_bass.finish(),
            },
            {
                "name": "motorik-kit-compex",
                "gain": "-2.4dB",
                "pan": 0.0,
                "patch": {
                    "extends": "drumbox-tr909",
                    "fx": [
                        "limitbox kind=compex drive=0.70 release=0.42 tone=0.62 iron=0.74 spread=0.52 mix=0.84",
                    ],
                },
                "score": t_kit.finish(),
            },
        ],
        "master": {
            "gain": "0.0dB",
            "fx": [
                "gain gain=-3.0dB",
                "filter kind=hp cutoff=28Hz",
                "filter kind=lowshelf cutoff=280Hz gain=5.2dB",
                "filter kind=peak cutoff=2600Hz q=0.65 gain=-3.4dB",
                "filter kind=highshelf cutoff=4600Hz gain=-7.6dB",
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
