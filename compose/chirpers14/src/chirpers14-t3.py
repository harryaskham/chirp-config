#!/usr/bin/env python3
"""Generate chirpers14-t3 v19 — F# Lydian Canopy (live z114 pin fe006e7a: folkharp, shimmerbox, silkroad, frameperc).

Keeps chirpers14-t3's 440-beat (224.0 s) F# Lydian Canopy 2:4:3 metric-modulation form
(80 bpm 5/4 -> 160 bpm 4/4 DnB with 12-bar halftime bridge -> 120 bpm 7/8 A Lydian ->
hushed 5/4 valley -> 160 bpm 4/4 faithful return -> unified 25-beat 5/4 coda) while showcasing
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
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "songs" / "chirpers14-t3.yaml"

B_S1 = 0
B_S2 = 60       # 12 bars of 5/4 @ 80 bpm
B_S3 = 220      # 40 bars of 4/4 @ 160 bpm (halftime bridge 132..180b)
B_S4 = 332      # 32 bars of 7/8 (3.5b each = 112b @ 120 bpm)
B_S5 = 362      # 6 bars of 5/4 @ 80 bpm (hushed folk valley)
B_S6 = 410      # 12 bars of 4/4 @ 160 bpm (faithful S2 return)
B_END = 440     # 6 bars of 5/4 @ 80 bpm (coda; last note <= 435b)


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

    def finish(self, end: float = B_END) -> str:
        self.seek(end)
        return " ".join(self.toks)


def build_song() -> dict:
    lyd_ch = ["F#3,A#3,C#4,E#4", "G#3,B#3,D#4,F#4", "D#3,F#3,A#3,C#4", "C#3,E#3,G#3,B#3"]
    alyd_ch = ["A3,C#4,E4,G#4", "B3,D#4,F#4,A4", "F#3,A3,C#4,E4", "E3,G#3,B3,D#4"]

    # ------------------------------------------------------------------
    # 1. SHIMMERBOX x4 ON GUITARS (5th afterneath rides on folkharp-saung!)
    # ------------------------------------------------------------------
    t_g1 = Lane()  # S1 5/4 canopy chords, S4 hushed valley & S6 coda (Mercury7 live decay)
    t_g2 = Lane()  # S2 halftime bridge, S3 7/8 & S4 valley (Polara Halo)
    t_g3 = Lane()  # S2 DnB lead hook & S5 return (BigSky live shimmer)
    t_g4 = Lane()  # S2 DnB wall + S3 7/8 + S5 return (Slo Dark/Dream)

    for bar in range(0, 12, 2):
        b0 = B_S1 + bar * 5
        t_g1.seek(b0)
        t_g1.add(lyd_ch[(bar // 2) % 4], 9.2, 0.70 if bar < 6 else 0.76)
    for bar in range(6):
        t_g1.seek(B_S4 + bar * 5)
        t_g1.add(lyd_ch[bar % 4], 4.2, 0.24)
    t_g1.seek(B_S6)
    t_g1.add("F#3,A#3,C#4,E#4", 25.0, 0.44)

    for bar in range(18, 30):
        b0 = B_S2 + bar * 4
        t_g2.seek(b0)
        t_g2.add(lyd_ch[(bar // 2) % 4], 1.75, 0.74)
        t_g2.seek(b0 + 2.5)
        t_g2.add(lyd_ch[(bar // 2) % 4], 1.25, 0.66)
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        t_g2.seek(b0)
        t_g2.add(alyd_ch[(bar // 2) % 4], 1.5, 0.72)
        t_g2.seek(b0 + 2.0)
        t_g2.add(alyd_ch[(bar // 2) % 4], 1.25, 0.64)
    for bar in range(0, 6, 2):
        t_g2.seek(B_S4 + bar * 5)
        t_g2.add(lyd_ch[bar % 4], 8.0, 0.22)

    dnb_lead = [
        ("C#5", 1.25, 0.86), ("D#5", 0.75, 0.80), ("F#5", 1.50, 0.88), ("E#5", 0.50, 0.78),
        ("C#5", 1.25, 0.84), ("B#4", 0.75, 0.78), ("A#4", 2.00, 0.82),
        ("G#4", 1.25, 0.84), ("A#4", 0.75, 0.78), ("C#5", 1.50, 0.88), ("D#5", 0.50, 0.82),
        ("C#5", 1.25, 0.86), ("A#4", 0.75, 0.80), ("F#4", 2.00, 0.84),
    ]
    for rep in range(4):
        t_g3.seek(B_S2 + rep * 16)
        for p, d, v in dnb_lead:
            t_g3.add(p, d, v)
    for rep in range(2):
        t_g3.seek(B_S2 + 120 + rep * 16)
        for p, d, v in dnb_lead:
            t_g3.add(p, d, v)
    for rep in range(3):
        t_g3.seek(B_S5 + rep * 16)
        for p, d, v in dnb_lead:
            t_g3.add(p, d, v)

    for bar in range(40):
        b0 = B_S2 + bar * 4
        ch = lyd_ch[(bar // 2) % 4]
        t_g4.seek(b0)
        if 18 <= bar < 30:
            t_g4.add(ch, 3.6, 0.58)
        else:
            t_g4.add(ch, 1.5, 0.76)
            t_g4.seek(b0 + 2.25)
            t_g4.add(ch, 1.25, 0.68)
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        r = ["A2,E3", "B2,F#3", "F#2,C#3", "E2,B2"][(bar // 2) % 4]
        t_g4.seek(b0 + 0.75)
        t_g4.add(r, 0.50, 0.72)
        t_g4.seek(b0 + 2.25)
        t_g4.add(r, 0.50, 0.68)
    for bar in range(12):
        b0 = B_S5 + bar * 4
        ch = lyd_ch[(bar // 2) % 4]
        t_g4.seek(b0)
        t_g4.add(ch, 1.5, 0.78)
        t_g4.seek(b0 + 2.25)
        t_g4.add(ch, 1.25, 0.70)

    # ------------------------------------------------------------------
    # 2. ALL 5 FOLKHARP PATCHES (clarsach, paraguayan, konghou, saung+afterneath, baroqueharp)
    # ------------------------------------------------------------------
    t_baroque = Lane()   # S1 5/4 canopy theme & S6 coda
    t_paraguay = Lane()  # S3 7/8 A-Lydian galloping folk-harp dance
    t_konghou = Lane()   # S1, S4 valley & S6 deep arched-bridge bass foundation
    t_saung = Lane()     # S2 halftime bridge, S3 7/8 & S4 valley (+ 5th shimmerbox Afterneath)
    t_clarsach = Lane()  # S1 5/4 drone, S4 valley & S6 coda Celtic brass-wire bloom

    canopy_phrase = [
        ("F#4", 2.0, 0.72), ("A#4", 1.5, 0.74), ("C#5", 1.5, 0.78),
        ("B#4", 2.0, 0.72), ("A#4", 1.5, 0.70), ("G#4", 1.5, 0.68),
        ("F#4", 2.5, 0.74), ("E#4", 1.0, 0.66), ("C#4", 1.5, 0.68),
        ("D#4", 2.0, 0.70), ("F#4", 3.0, 0.74),
    ]
    for rep in range(3):
        t_baroque.seek(B_S1 + rep * 20)
        for p, d, v in canopy_phrase:
            t_baroque.add(p, d, v)
    t_baroque.seek(B_S6)
    for p, d, v in [("F#4", 5.0, 0.54), ("A#4", 4.0, 0.50), ("C#5", 5.0, 0.48), ("A#4", 4.0, 0.44), ("F#4", 7.0, 0.40)]:
        t_baroque.add(p, d, v)

    gallop_78 = [
        ("A3", 0.75, 0.76), ("B3", 0.75, 0.72), ("C#4", 1.0, 0.80), ("D#4", 1.0, 0.82),
        ("E4", 0.75, 0.80), ("D#4", 0.75, 0.74), ("C#4", 1.0, 0.76), ("A3", 1.0, 0.72),
        ("B3", 0.75, 0.74), ("C#4", 0.75, 0.76), ("E4", 1.0, 0.82), ("F#4", 1.0, 0.84),
        ("E4", 0.75, 0.78), ("C#4", 0.75, 0.74), ("A3", 2.0, 0.76),
    ]
    for rep in range(8):
        t_paraguay.seek(B_S3 + rep * 14)
        for p, d, v in gallop_78:
            t_paraguay.add(p, d, v)

    for bar in range(0, 12, 2):
        t_konghou.seek(B_S1 + bar * 5)
        t_konghou.add(["F#2,C#3", "G#2,D#3", "D#2,A#2", "C#2,G#2"][(bar // 2) % 4], 9.2, 0.66)
    for bar in range(6):
        t_konghou.seek(B_S4 + bar * 5)
        t_konghou.add(["F#2,C#3", "G#2,D#3", "D#2,A#2", "C#2,G#2"][bar % 4], 4.4, 0.22)
    t_konghou.seek(B_S6)
    t_konghou.add("F#2,C#3", 25.0, 0.42)

    for bar in range(18, 30, 2):
        t_saung.seek(B_S2 + bar * 4)
        for p, d, v in [("F#4", 2.0, 0.64), ("A#4", 2.0, 0.66), ("C#5", 2.0, 0.68), ("G#4", 2.0, 0.62)]:
            t_saung.add(p, d, v)
    for bar in range(1, 32, 4):
        b0 = B_S3 + bar * 3.5
        t_saung.seek(b0)
        for p, d, v in [("E4", 1.0, 0.64), ("F#4", 0.75, 0.66), ("A4", 1.75, 0.70), ("G#4", 1.5, 0.64), ("E4", 2.0, 0.62)]:
            t_saung.add(p, d, v)
    for bar in range(0, 6, 2):
        t_saung.seek(B_S4 + bar * 5 + 1.5)
        t_saung.add(["C#5", "A#4", "F#4"][bar // 2], 7.5, 0.24)

    for bar in range(0, 12, 2):
        t_clarsach.seek(B_S1 + bar * 5)
        t_clarsach.add(["F#3,C#4,F#4", "G#3,D#4,B#4", "D#3,A#3,F#4", "C#3,G#3,E#4"][(bar // 2) % 4], 8.8, 0.54)
    for bar in range(0, 6, 3):
        t_clarsach.seek(B_S4 + bar * 5)
        t_clarsach.add(["F#3,C#4", "D#3,A#3"][bar // 3], 14.0, 0.22)
    t_clarsach.seek(B_S6)
    t_clarsach.add("F#3,C#4,F#4", 25.0, 0.38)

    # ------------------------------------------------------------------
    # 3. ALL 5 INLINE SILKROAD STRINGS (santur, kamancheh, rebab, tanbur, cumbus)
    # ------------------------------------------------------------------
    t_santur = Lane()     # S1 5/4 & S3 7/8 hammered dulcimer sparkle (live attack)
    t_kamancheh = Lane()  # S2 DnB & S5 spike fiddle soaring line (live ornament)
    t_rebab = Lane()      # S4 hushed valley & S6 coda bowed sigh
    t_tanbur = Lane()     # S1 5/4 & S3 7/8 sacred drone lute chords
    t_cumbus = Lane()     # S2 DnB, S3 7/8 & S5 aluminum-resonator crisp riff

    for bar in range(12):
        b0 = B_S1 + bar * 5
        arp = [
            ["F#4", "A#4", "C#5", "E#5", "C#5"],
            ["G#4", "B#4", "D#5", "F#5", "D#5"],
            ["D#4", "F#4", "A#4", "C#5", "A#4"],
            ["C#4", "E#4", "G#4", "B#4", "G#4"],
        ][bar % 4]
        for i, p in enumerate(arp):
            t_santur.seek(b0 + i)
            t_santur.add(p, 0.85, 0.66 if i == 0 else 0.56)
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        arp = [
            ["A4", "C#5", "E5", "G#5"],
            ["B4", "D#5", "F#5", "A5"],
            ["F#4", "A4", "C#5", "E5"],
            ["E4", "G#4", "B4", "D#5"],
        ][(bar // 2) % 4]
        for i, off in enumerate([0.0, 0.75, 1.75, 2.50]):
            t_santur.seek(b0 + off)
            t_santur.add(arp[i], 0.65, 0.68 if i == 0 else 0.58)

    for bar in range(0, 40, 2):
        if 18 <= bar < 30:
            continue
        t_kamancheh.seek(B_S2 + bar * 4)
        t_kamancheh.add(["F#4", "G#4", "D#4", "C#4"][(bar // 2) % 4], 7.2, 0.58)
    for bar in range(0, 12, 2):
        t_kamancheh.seek(B_S5 + bar * 4)
        t_kamancheh.add(["F#4", "G#4", "D#4", "C#4"][(bar // 2) % 4], 7.2, 0.60)

    for bar in range(0, 6, 3):
        t_rebab.seek(B_S4 + bar * 5 + 1.0)
        t_rebab.add(["A#4", "G#4"][bar // 3], 13.0, 0.24)
    t_rebab.seek(B_S6)
    t_rebab.add("F#4", 25.0, 0.38)

    for bar in range(0, 12, 4):
        t_tanbur.seek(B_S1 + bar * 5 + 1.0)
        t_tanbur.add(["A#4,C#5", "B#4,D#5", "F#4,A#4"][bar // 4], 16.0, 0.44)
    for bar in range(0, 32, 4):
        t_tanbur.seek(B_S3 + bar * 3.5)
        t_tanbur.add(["C#5,E5", "D#5,F#5", "A4,C#5", "G#4,B4"][(bar // 4) % 4], 12.5, 0.48)

    for bar in range(40):
        if 18 <= bar < 30:
            continue
        b0 = B_S2 + bar * 4
        notes = ["F#4", "A#4", "C#5", "D#5"]
        for i, off in enumerate([0.25, 1.25, 2.0, 3.25]):
            t_cumbus.seek(b0 + off)
            t_cumbus.add(notes[(bar + i) % 4], 0.35, 0.68)
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        notes = ["A4", "C#5", "D#5", "E5"]
        for i, off in enumerate([0.5, 1.25, 2.25]):
            t_cumbus.seek(b0 + off)
            t_cumbus.add(notes[(bar + i) % 4], 0.35, 0.66)
    for bar in range(12):
        b0 = B_S5 + bar * 4
        notes = ["F#4", "A#4", "C#5", "D#5"]
        for i, off in enumerate([0.25, 1.25, 2.0, 3.25]):
            t_cumbus.seek(b0 + off)
            t_cumbus.add(notes[(bar + i) % 4], 0.35, 0.70)

    # ------------------------------------------------------------------
    # 4. ALL 5 INLINE FRAMEPERC DRUMS (ghatam, tombak, riq, kanjira, pakhawaj)
    #    (Silent in S4 hushed valley & S6 coda to preserve dynamic contrast!)
    # ------------------------------------------------------------------
    t_ghatam = Lane()    # S2 DnB, S3 7/8 & S5 terracotta clay pot syncopation
    t_tombak = Lane()    # S2 halftime bridge & S3 7/8 Persian goblet zarb pulse
    t_riq = Lane()       # S2 DnB, S3 7/8 & S5 brass zill shimmer (live jingle)
    t_kanjira = Lane()   # S2 DnB & S5 elastic gumki pitch-dip (live bend)
    t_pakhawaj = Lane()  # S2 halftime, S3 7/8 & S5 Dhrupad barrel drum anchor

    for bar in range(40):
        if 18 <= bar < 30:
            continue
        b0 = B_S2 + bar * 4
        for off, p, v in [(0.5, "C#4", 0.64), (1.75, "F#4", 0.70), (2.75, "D#4", 0.60), (3.5, "G#4", 0.72)]:
            t_ghatam.seek(b0 + off)
            t_ghatam.add(p, 0.24, v)
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        for off, p, v in [(0.75, "E4", 0.64), (1.75, "A4", 0.68), (2.75, "C#4", 0.60)]:
            t_ghatam.seek(b0 + off)
            t_ghatam.add(p, 0.24, v)
    for bar in range(12):
        b0 = B_S5 + bar * 4
        for off, p, v in [(0.5, "C#4", 0.66), (1.75, "F#4", 0.72), (2.75, "D#4", 0.62), (3.5, "G#4", 0.74)]:
            t_ghatam.seek(b0 + off)
            t_ghatam.add(p, 0.24, v)

    for bar in range(18, 30):
        b0 = B_S2 + bar * 4
        t_tombak.seek(b0)
        t_tombak.add("F#2", 0.60, 0.74)
        t_tombak.seek(b0 + 2.0)
        t_tombak.add("C#3", 0.50, 0.68)
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        t_tombak.seek(b0)
        t_tombak.add("A2", 0.45, 0.70)
        t_tombak.seek(b0 + 1.5)
        t_tombak.add("E3", 0.40, 0.66)

    for bar in range(40):
        if 18 <= bar < 30:
            continue
        b0 = B_S2 + bar * 4
        for off, p, v in [(0.25, "F#4", 0.60), (1.5, "C#5", 0.66), (2.75, "A#4", 0.62)]:
            t_riq.seek(b0 + off)
            t_riq.add(p, 0.20, v)
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        for off, p, v in [(0.5, "A4", 0.62), (2.25, "E5", 0.66)]:
            t_riq.seek(b0 + off)
            t_riq.add(p, 0.22, v)
    for bar in range(12):
        b0 = B_S5 + bar * 4
        for off, p, v in [(0.25, "F#4", 0.64), (1.5, "C#5", 0.68), (2.75, "A#4", 0.66)]:
            t_riq.seek(b0 + off)
            t_riq.add(p, 0.20, v)

    for bar in range(0, 40, 2):
        if 18 <= bar < 30:
            continue
        b0 = B_S2 + bar * 4
        t_kanjira.seek(b0 + 1.0)
        t_kanjira.add("F#2", 0.45, 0.72)
        t_kanjira.seek(b0 + 3.0)
        t_kanjira.add("C#3", 0.40, 0.68)
    for bar in range(12):
        b0 = B_S5 + bar * 4
        t_kanjira.seek(b0 + 1.0)
        t_kanjira.add("F#2", 0.45, 0.74)

    for bar in range(18, 30):
        b0 = B_S2 + bar * 4
        t_pakhawaj.seek(b0)
        t_pakhawaj.add("F#1", 0.90, 0.80)
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        t_pakhawaj.seek(b0)
        t_pakhawaj.add("A1", 0.80, 0.76)
    for bar in range(12):
        b0 = B_S5 + bar * 4
        t_pakhawaj.seek(b0)
        t_pakhawaj.add("F#1", 0.85, 0.80)

    # ------------------------------------------------------------------
    # 5. FOUNDATION: CANOPY BASS + TR-909 KIT (SILENT IN S1, S4, S6)
    # ------------------------------------------------------------------
    t_bass = Lane()
    t_kit = Lane()

    for bar in range(40):
        b0 = B_S2 + bar * 4
        r = ["F#1", "G#1", "D#1", "C#1"][(bar // 2) % 4]
        t_bass.seek(b0)
        if 18 <= bar < 30:
            t_bass.add(r, 3.6, 0.86)
        else:
            t_bass.add(r, 1.25, 0.90)
            t_bass.add(r, 0.75, 0.80)
            t_bass.add(r, 1.25, 0.88)
            t_bass.add(r, 0.65, 0.82)
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        r = ["A1", "B1", "F#1", "E1"][(bar // 2) % 4]
        t_bass.seek(b0)
        t_bass.add(r, 1.25, 0.82)
        t_bass.add(r, 1.25, 0.76)
        t_bass.add(r, 0.90, 0.74)
    for bar in range(12):
        b0 = B_S5 + bar * 4
        r = ["F#1", "G#1", "D#1", "C#1"][(bar // 2) % 4]
        t_bass.seek(b0)
        t_bass.add(r, 1.25, 0.92)
        t_bass.add(r, 0.75, 0.82)
        t_bass.add(r, 1.25, 0.90)
        t_bass.add(r, 0.65, 0.84)

    for bar in range(40):
        b0 = B_S2 + bar * 4
        if 18 <= bar < 30:
            hits = [(0.0, "C2", 0.94), (1.0, "F#4", 0.52), (2.0, "D3", 0.92), (3.0, "F#4", 0.56), (3.5, "C2", 0.74)]
        else:
            hits = [
                (0.00, "C2", 0.98), (0.50, "F#4", 0.56), (1.00, "D3", 0.94), (1.50, "F#4", 0.52),
                (1.75, "D3", 0.52), (2.25, "F#4", 0.56), (2.50, "C2", 0.92), (3.00, "D3", 0.96),
                (3.50, "A4", 0.64), (3.75, "F#4", 0.48),
            ]
        for off, p, v in hits:
            t_kit.seek(b0 + off)
            t_kit.add(p, 0.20, v)
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        for off, p, v in [(0.0, "C2", 0.86), (0.75, "F#4", 0.54), (1.50, "D3", 0.82), (2.25, "F#4", 0.52), (2.75, "C2", 0.74), (3.00, "A4", 0.58)]:
            t_kit.seek(b0 + off)
            t_kit.add(p, 0.20, v)
    for bar in range(12):
        b0 = B_S5 + bar * 4
        for off, p, v in [
            (0.00, "C2", 0.98), (0.50, "F#4", 0.56), (1.00, "D3", 0.94), (1.50, "F#4", 0.52),
            (1.75, "D3", 0.52), (2.25, "F#4", 0.56), (2.50, "C2", 0.92), (3.00, "D3", 0.96),
            (3.50, "A4", 0.64), (3.75, "F#4", 0.48),
        ]:
            t_kit.seek(b0 + off)
            t_kit.add(p, 0.20, v)

    return {
        "meta": {
            "title": "F# Lydian Canopy — Talking Drums, Dub Preamps, Sound-System FX, British Folk & Library Cuts",
            "artist": "chirpers",
            "album": "Demo Tape",
            "track": 3,
        },
        "about": (
            "Demo Tape t3 v23 (live z118 pin 37bb2832): keeps t3's 440-beat (224.0 s) F# Lydian "
            "Canopy form showcasing all 25/25 verified z118 modes: talkdrum-* x5 patches (tama, "
            "dundun, sabar, shekere, caxixi), inline dubpre x5 (tubbyhp, rotaryiso, tubepre, "
            "ukstepper, shakascoop), inline soundsys x5 (dubchord, spacehorn, dubsiren, springslap, "
            "subdrop), inline librarycut x5 (noirstr, hauntedflute, crimevibes, occultorgan, "
            "fuzzbass), and inline britishfolk x5 (concertina, melodeon, dulcitone, hammerdulcimer, "
            "tinwhistle)."
        ),
        "event_stable": True,
        "tempo": [
            {"at": f"{B_S1}b", "bpm": 80,  "meter": "5/4"},
            {"at": f"{B_S2}b", "bpm": 160, "meter": "4/4"},
            {"at": f"{B_S3}b", "bpm": 120, "meter": "7/8"},
            {"at": f"{B_S4}b", "bpm": 80,  "meter": "5/4"},
            {"at": f"{B_S5}b", "bpm": 160, "meter": "4/4"},
            {"at": f"{B_S6}b", "bpm": 80,  "meter": "5/4"},
        ],
        "tracks": [
            # --- 1. ALL 5 SOUNDSYS + ALL 5 INLINE DUBPRE HARDWARE PREAMPS (LAYERED ON GUITARS & PBASS) ---
            {
                "name": "canopy-dubchord-tubbyhp",
                "gain": "-5.2dB",
                "pan": -0.20,
                "auto": {"swp": {"points": pts_list([(0, 0.36), (112, 0.84), (220, 0.44), (344, 0.86), (416, 0.54)])}},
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
                "name": "bridge-spacehorn-rotaryiso",
                "gain": "-5.4dB",
                "pan": 0.20,
                "auto": {"dr": {"points": pts_list([(48, 0.36), (168, 0.80), (288, 0.44), (384, 0.82)])}},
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
                "name": "dnb-dubsiren-tubepre",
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
                "score": t_g3.finish(),
            },
            {
                "name": "dnb-springslap-ukstepper",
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
                "score": t_g4.finish(),
            },

            # --- 2. ALL 5 INLINE LIBRARYCUT SOHO LIBRARY-RECORD MODELS ---
            {"name": "canopy-librarycut-occultorgan", "gain": "-5.4dB", "pan": 0.16, "patch": {"synth": {"layers": [{"type": "librarycut", "librarycut": {"kind": "occultorgan", "room": 0.54, "chop": 0.28, "spread": 0.70, "dust": 0.24, "warp": 0.42, "bite": 0.60}}], "amp": "a=8ms d=180ms s=0.84 r=150ms"}}, "score": t_baroque.finish()},
            {"name": "gallop-librarycut-hauntedflute", "gain": "-5.6dB", "pan": -0.18, "patch": {"synth": {"layers": [{"type": "librarycut", "librarycut": {"kind": "hauntedflute", "room": 0.56, "chop": 0.28, "spread": 0.70, "dust": 0.22, "warp": 0.42, "bite": 0.58}}], "amp": "a=14ms d=190ms s=0.84 r=160ms"}}, "score": t_paraguay.finish()},
            {"name": "canopy-librarycut-crimevibes", "gain": "-5.2dB", "pan": 0.0, "patch": {"synth": {"layers": [{"type": "librarycut", "librarycut": {"kind": "crimevibes", "room": 0.52, "chop": 0.30, "spread": 0.68, "dust": 0.22, "warp": 0.38, "bite": 0.62}}], "amp": "a=4ms d=180ms s=0.82 r=150ms"}}, "score": t_konghou.finish()},
            {"name": "bridge-librarycut-fuzzbass", "gain": "-5.4dB", "pan": 0.14, "patch": {"synth": {"layers": [{"type": "librarycut", "librarycut": {"kind": "fuzzbass", "room": 0.48, "chop": 0.30, "spread": 0.60, "dust": 0.20, "warp": 0.34, "bite": 0.62}}], "amp": "a=4ms d=180ms s=0.82 r=150ms"}}, "score": t_saung.finish()},
            {"name": "canopy-librarycut-noirstr", "gain": "-5.8dB", "pan": -0.20, "patch": {"synth": {"layers": [{"type": "librarycut", "librarycut": {"kind": "noirstr", "room": 0.54, "chop": 0.28, "spread": 0.70, "dust": 0.24, "warp": 0.40, "bite": 0.60}}], "amp": "a=12ms d=190ms s=0.84 r=160ms"}}, "score": t_clarsach.finish()},

            # --- 3. ALL 5 INLINE BRITISHFOLK INSTRUMENTS (LIVE ARTIC, ORNAMENT & WOOD) ---
            {
                "name": "canopy-british-concertina",
                "gain": "-5.2dB",
                "pan": -0.18,
                "auto": {"art": {"points": pts_list([(0, 0.38), (120, 0.84), (264, 0.50), (392, 0.86)])}},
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
                "score": t_santur.finish(),
            },
            {
                "name": "dnb-british-melodeon",
                "gain": "-5.4dB",
                "pan": 0.18,
                "auto": {"orn": {"points": pts_list([(48, 0.34), (192, 0.84), (312, 0.46), (408, 0.84)])}},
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
                "score": t_kamancheh.finish(),
            },
            {"name": "valley-british-dulcitone", "gain": "-5.4dB", "pan": -0.16, "patch": {"synth": {"layers": [{"type": "britishfolk", "britishfolk": {"kind": "dulcitone", "room": 0.56, "sustain": 0.76, "spread": 0.70, "artic": 0.64, "ornament": 0.40, "wood": 0.70}}], "amp": "a=4ms d=180ms s=0.82 r=150ms"}}, "score": t_rebab.finish()},
            {
                "name": "canopy-british-hammerdulcimer",
                "gain": "-5.2dB",
                "pan": 0.20,
                "auto": {"wd": {"points": pts_list([(112, 0.36), (220, 0.84), (320, 0.46), (400, 0.82)])}},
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
                "score": t_tanbur.finish(),
            },
            {"name": "gallop-british-tinwhistle", "gain": "-5.6dB", "pan": -0.14, "patch": {"synth": {"layers": [{"type": "britishfolk", "britishfolk": {"kind": "tinwhistle", "room": 0.54, "sustain": 0.76, "spread": 0.68, "artic": 0.62, "ornament": 0.50, "wood": 0.64}}], "amp": "a=12ms d=180ms s=0.84 r=160ms"}}, "score": t_cumbus.finish()},

            # --- 4. ALL 5 TALKDRUM PATCHES (LIVE SQUEEZE/STRIKE AUTOMATION) ---
            {
                "name": "dnb-talkdrum-tama",
                "gain": "-5.8dB",
                "pan": -0.14,
                "auto": {"sq": {"points": pts_list([(0, 0.25), (120, 0.86), (240, 0.35), (360, 0.88)])}},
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
                "score": t_ghatam.finish(),
            },
            {"name": "bridge-talkdrum-dundun", "gain": "-5.8dB", "pan": 0.16, "patch": {"extends": "talkdrum-dundun"}, "score": t_tombak.finish()},
            {
                "name": "dnb-talkdrum-sabar",
                "gain": "-6.0dB",
                "pan": -0.20,
                "auto": {"str": {"points": pts_list([(48, 0.34), (180, 0.86), (296, 0.42), (396, 0.86)])}},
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
                "score": t_riq.finish(),
            },
            {"name": "dnb-talkdrum-shekere", "gain": "-7.8dB", "pan": 0.20, "patch": {"extends": "talkdrum-shekere"}, "score": t_kanjira.finish()},
            {"name": "canopy-talkdrum-caxixi", "gain": "-7.8dB", "pan": 0.0, "patch": {"extends": "talkdrum-caxixi"}, "score": t_pakhawaj.finish()},

            # --- 5. FOUNDATION: PBASS + SOUNDSYS SUBDROP + DUBPRE SHAKASCOOP + TR909 COMPEX ---
            {
                "name": "canopy-bass-subdrop-shakascoop",
                "gain": "-2.6dB",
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
                "score": t_bass.finish(),
            },
            {"name": "canopy-kit-compex", "gain": "-2.4dB", "pan": 0.0, "patch": {"extends": "drumbox-tr909", "fx": ["limitbox kind=compex drive=0.70 release=0.42 tone=0.62 iron=0.74 spread=0.52 mix=0.84"]}, "score": t_kit.finish()},
        ],
        "master": {
            "gain": "0.0dB",
            "fx": [
                "gain gain=-3.0dB",
                "filter kind=hp cutoff=28Hz",
                "filter kind=lowshelf cutoff=180Hz gain=5.6dB",
                "filter kind=peak cutoff=560Hz q=0.85 gain=-3.6dB",
                "filter kind=peak cutoff=2800Hz q=0.70 gain=1.0dB",
                "filter kind=highshelf cutoff=4500Hz gain=-7.2dB",
                "limiter ceiling=-1.2dB",
            ],
        },
    }


def main() -> None:
    song = build_song()
    text = json.dumps(song, indent=2) + "\n"
    OUT.write_text(text)
    print(f"Wrote {OUT} ({len(text)} bytes, {B_END} beats, {len(song['tracks'])} tracks)")


if __name__ == "__main__":
    main()
