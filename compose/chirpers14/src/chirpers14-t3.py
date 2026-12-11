#!/usr/bin/env python3
"""Generate chirpers14-t3 v36 — F# Lydian Canopy (live z127 pin b98914a7: ainu, punjab, bomba, taarab).

Keeps chirpers14-t3's 440-beat F# Lydian Canopy 2:4:3 metric-modulation form while showcasing all
20/20 live z127 modes: ainu (tonkori, mukkuri, kaco, pararayki, pehkutu via deployed library
patches), punjab (bugchu, dhadd, algoza, tumbi, chimta), bomba (buleador, subidor, pandereta, cua,
guicharo), and taarab (vumi, chapuo, zumari, upatu, kayamba) with non-max defaults.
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

    gallop_78_bank = [
        [
            ("A3", 0.75, 0.76), ("B3", 0.75, 0.72), ("C#4", 1.0, 0.80), ("D#4", 1.0, 0.82),
            ("E4", 0.75, 0.80), ("D#4", 0.75, 0.74), ("C#4", 1.0, 0.76), ("A3", 1.0, 0.72),
            ("B3", 0.75, 0.74), ("C#4", 0.75, 0.76), ("E4", 1.0, 0.82), ("F#4", 1.0, 0.84),
            ("E4", 0.75, 0.78), ("C#4", 0.75, 0.74), ("A3", 2.0, 0.76),
        ],
        [
            ("A3", 1.0, 0.78), ("C#4", 0.50, 0.72), ("E4", 1.0, 0.82), ("F#4", 1.0, 0.84),
            ("E4", 0.50, 0.76), ("D#4", 1.0, 0.78), ("B3", 1.0, 0.74), ("C#4", 1.0, 0.76),
            ("E4", 0.75, 0.80), ("F#4", 0.75, 0.82), ("G#4", 1.0, 0.84), ("E4", 1.0, 0.80),
            ("D#4", 0.75, 0.76), ("B3", 0.75, 0.74), ("A3", 2.0, 0.78),
        ],
        [
            ("F#3", 0.75, 0.76), ("A3", 0.75, 0.74), ("B3", 1.0, 0.78), ("C#4", 1.0, 0.80),
            ("E4", 1.0, 0.82), ("C#4", 0.50, 0.74), ("B3", 1.0, 0.76), ("A3", 1.0, 0.74),
            ("C#4", 0.75, 0.78), ("D#4", 0.75, 0.80), ("F#4", 1.0, 0.84), ("E4", 1.0, 0.80),
            ("C#4", 1.0, 0.76), ("B3", 0.50, 0.74), ("A3", 2.0, 0.78),
        ],
        [
            ("A3", 0.50, 0.76), ("B3", 1.0, 0.78), ("C#4", 1.0, 0.80), ("E4", 1.0, 0.84),
            ("F#4", 0.75, 0.84), ("G#4", 0.75, 0.86), ("E4", 1.0, 0.80), ("D#4", 1.0, 0.78),
            ("C#4", 0.75, 0.76), ("E4", 0.75, 0.82), ("F#4", 1.0, 0.84), ("D#4", 1.0, 0.80),
            ("C#4", 0.75, 0.76), ("B3", 0.75, 0.74), ("A3", 2.0, 0.80),
        ],
    ]
    for rep in range(8):
        t_paraguay.seek(B_S3 + rep * 14)
        for p, d, v in gallop_78_bank[rep % 4]:
            t_paraguay.add(p, d, v)

    for bar in range(0, 12, 2):
        t_konghou.seek(B_S1 + bar * 5)
        t_konghou.add(["F#2,C#3", "G#2,D#3", "D#2,A#2", "C#2,G#2"][(bar // 2) % 4], 9.2, 0.66)
    for bar in range(6):
        t_konghou.seek(B_S4 + bar * 5)
        t_konghou.add(["F#2,C#3", "G#2,D#3", "D#2,A#2", "C#2,G#2"][bar % 4], 4.4, 0.22)
    t_konghou.seek(B_S6)
    t_konghou.add("F#2,C#3", 25.0, 0.42)

    saung_ht = [
        [("F#4", 2.0, 0.64), ("A#4", 2.0, 0.66), ("C#5", 2.0, 0.68), ("G#4", 2.0, 0.62)],
        [("B#4", 1.5, 0.68), ("C#5", 2.0, 0.70), ("D#5", 2.5, 0.68), ("A#4", 2.0, 0.64)],
        [("G#4", 2.0, 0.64), ("A#4", 1.5, 0.66), ("B#4", 2.5, 0.70), ("F#4", 2.0, 0.62)],
    ]
    for idx, bar in enumerate(range(18, 30, 2)):
        t_saung.seek(B_S2 + bar * 4)
        for p, d, v in saung_ht[idx % 3]:
            t_saung.add(p, d, v)
    saung_78 = [
        [("E4", 1.0, 0.64), ("F#4", 0.75, 0.66), ("A4", 1.75, 0.70), ("G#4", 1.5, 0.64), ("E4", 2.0, 0.62)],
        [("A4", 1.0, 0.66), ("B4", 0.75, 0.68), ("C#5", 1.75, 0.72), ("B4", 1.5, 0.66), ("F#4", 2.0, 0.64)],
    ]
    for idx, bar in enumerate(range(1, 32, 4)):
        b0 = B_S3 + bar * 3.5
        t_saung.seek(b0)
        for p, d, v in saung_78[idx % 2]:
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
    sep_offs = [
        [(0.0, 0, 0.62, 0.70), (0.75, 1, 0.58, 0.58), (1.75, 2, 0.62, 0.64), (2.50, 3, 0.68, 0.62)],
        [(0.0, 0, 0.46, 0.68), (0.50, 2, 0.50, 0.60), (1.25, 1, 0.55, 0.60), (2.00, 3, 0.60, 0.66), (2.75, 2, 0.55, 0.60)],
        [(0.25, 1, 0.55, 0.64), (1.00, 2, 0.60, 0.66), (1.75, 3, 0.60, 0.68), (2.50, 0, 0.68, 0.64)],
        [(0.0, 3, 0.55, 0.70), (0.75, 2, 0.55, 0.62), (1.50, 1, 0.55, 0.62), (2.25, 2, 0.50, 0.64), (2.75, 3, 0.60, 0.68)],
    ]
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        arp = [
            ["A4", "C#5", "E5", "G#5"],
            ["B4", "D#5", "F#5", "A5"],
            ["F#4", "A4", "C#5", "E5"],
            ["E4", "G#4", "B4", "D#5"],
        ][(bar // 2) % 4]
        for off, idx, d, v in sep_offs[bar % 4]:
            t_santur.seek(b0 + off)
            t_santur.add(arp[idx], d, v)
    # S4 hushed 5/4 F# Lydian canopy bell counter-dialogue on taarab-upatu (bars 0..5)
    s4_bells = [
        [(1.5, "C#5", 0.70, 0.42), (3.5, "B#4", 0.90, 0.44)],
        [(2.0, "A#4", 0.75, 0.40), (4.0, "F#5", 0.85, 0.44)],
        [(1.5, "G#4", 0.70, 0.42), (3.0, "D#5", 0.95, 0.44)],
    ]
    for bar in range(6):
        b0 = B_S4 + bar * 5
        for off, p, d, v in s4_bells[bar % 3]:
            t_santur.seek(b0 + off)
            t_santur.add(p, d, v)

    frisc_dnb = [
        [(0.0, "F#5", 1.5, 0.66), (1.75, "G#5", 0.50, 0.62), (2.5, "A#5", 1.25, 0.70), (4.0, "B#5", 1.50, 0.72), (5.75, "C#6", 1.50, 0.68)],
        [(0.0, "G#5", 1.25, 0.66), (1.5, "A#5", 0.75, 0.64), (2.5, "B#5", 1.50, 0.70), (4.25, "A#5", 1.00, 0.66), (5.5, "F#5", 1.75, 0.64)],
        [(0.0, "D#5", 1.50, 0.64), (1.75, "F#5", 0.75, 0.68), (2.75, "A#5", 1.25, 0.70), (4.25, "G#5", 1.25, 0.66), (5.75, "D#5", 1.50, 0.62)],
        [(0.0, "C#5", 1.25, 0.66), (1.5, "E#5", 0.75, 0.68), (2.5, "G#5", 1.50, 0.72), (4.25, "F#5", 1.25, 0.68), (5.75, "C#5", 1.50, 0.64)],
    ]
    for bar in range(0, 40, 2):
        if 18 <= bar < 30:
            continue
        b0 = B_S2 + bar * 4
        for off, p, d, v in frisc_dnb[(bar // 2) % 4]:
            t_kamancheh.seek(b0 + off)
            t_kamancheh.add(p, d, v)
    s5_lift = [
        [(0.0, "A#5", 1.25, 0.72), (1.5, "B#5", 0.75, 0.70), (2.5, "C#6", 1.50, 0.74), (4.25, "D#6", 1.25, 0.72), (5.75, "C#6", 1.50, 0.70)],
        [(0.0, "B#5", 1.25, 0.70), (1.5, "A#5", 0.75, 0.68), (2.5, "G#5", 1.50, 0.72), (4.25, "F#5", 1.50, 0.70), (6.0, "A#5", 1.25, 0.68)],
    ]
    for bar in range(0, 12, 2):
        b0 = B_S5 + bar * 4
        phrase = s5_lift[(bar - 8) // 2] if bar >= 8 else frisc_dnb[(bar // 2) % 4]
        for off, p, d, v in phrase:
            t_kamancheh.seek(b0 + off)
            t_kamancheh.add(p, d, min(0.76, v + 0.03))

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

    jarana_4 = [
        [(0.25, "F#4", 0.35, 0.68), (1.25, "A#4", 0.35, 0.66), (2.0, "C#5", 0.40, 0.72), (3.25, "B#4", 0.35, 0.66)],
        [(0.0, "G#4", 0.35, 0.68), (0.75, "B#4", 0.35, 0.66), (1.75, "D#5", 0.40, 0.72), (2.75, "C#5", 0.35, 0.68), (3.5, "A#4", 0.30, 0.64)],
        [(0.25, "D#4", 0.35, 0.68), (1.0, "F#4", 0.35, 0.66), (2.25, "A#4", 0.40, 0.70), (3.0, "C#5", 0.40, 0.72)],
        [(0.0, "C#4", 0.35, 0.68), (0.75, "E#4", 0.35, 0.66), (1.5, "G#4", 0.35, 0.68), (2.5, "B#4", 0.35, 0.70), (3.25, "C#5", 0.40, 0.74)],
    ]
    for bar in range(40):
        if 18 <= bar < 30:
            continue
        b0 = B_S2 + bar * 4
        for off, p, d, v in jarana_4[bar % 4]:
            t_cumbus.seek(b0 + off)
            t_cumbus.add(p, d, v)
    cana_78 = [
        [(0.50, 0, 0.36, 0.66), (1.25, 1, 0.34, 0.64), (2.25, 2, 0.38, 0.68)],
        [(0.25, 1, 0.36, 0.66), (1.00, 3, 0.38, 0.68), (2.00, 2, 0.36, 0.64), (2.75, 0, 0.34, 0.66)],
        [(0.50, 2, 0.38, 0.68), (1.50, 3, 0.36, 0.66), (2.50, 1, 0.38, 0.68)],
        [(0.25, 3, 0.36, 0.68), (1.00, 2, 0.34, 0.64), (1.75, 1, 0.36, 0.66), (2.75, 3, 0.40, 0.70)],
    ]
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        notes = ["A4", "C#5", "D#5", "E5"]
        for off, idx, d, v in cana_78[bar % 4]:
            t_cumbus.seek(b0 + off)
            t_cumbus.add(notes[(bar // 2 + idx) % 4], d, v)
    for bar in range(12):
        b0 = B_S5 + bar * 4
        for off, p, d, v in jarana_4[(bar + 2) % 4]:
            t_cumbus.seek(b0 + off)
            t_cumbus.add(p, d, min(0.76, v + 0.03))

    # ------------------------------------------------------------------
    # 4. ALL 5 INLINE FRAMEPERC DRUMS (ghatam, tombak, riq, kanjira, pakhawaj)
    #    (Silent in S4 hushed valley & S6 coda to preserve dynamic contrast!)
    # ------------------------------------------------------------------
    t_ghatam = Lane()    # S2 DnB, S3 7/8 & S5 terracotta clay pot syncopation
    t_tombak = Lane()    # S2 halftime bridge & S3 7/8 Persian goblet zarb pulse
    t_riq = Lane()       # S2 DnB, S3 7/8 & S5 brass zill shimmer (live jingle)
    t_kanjira = Lane()   # S2 DnB & S5 elastic gumki pitch-dip (live bend)
    t_pakhawaj = Lane()  # S2 halftime, S3 7/8 & S5 Dhrupad barrel drum anchor

    ghat_4 = [
        [(0.5, "C#4", 0.64), (1.75, "F#4", 0.70), (2.75, "D#4", 0.60), (3.5, "G#4", 0.72)],
        [(0.25, "F#4", 0.66), (1.25, "C#4", 0.64), (2.25, "G#4", 0.68), (3.25, "D#4", 0.66)],
        [(0.5, "D#4", 0.66), (1.5, "G#4", 0.70), (2.5, "C#4", 0.64), (3.5, "F#4", 0.72)],
        [(0.25, "C#4", 0.66), (1.0, "F#4", 0.68), (1.75, "G#4", 0.70), (2.75, "D#4", 0.66), (3.5, "F#4", 0.74)],
    ]
    for bar in range(40):
        if 18 <= bar < 30:
            continue
        b0 = B_S2 + bar * 4
        for off, p, v in ghat_4[bar % 4]:
            t_ghatam.seek(b0 + off)
            t_ghatam.add(p, 0.22, v)
    ghat_78 = [
        [(0.75, "E4", 0.64), (1.75, "A4", 0.68), (2.75, "C#4", 0.60)],
        [(0.25, "A4", 0.66), (1.25, "E4", 0.64), (2.25, "F#4", 0.68), (3.0, "C#4", 0.64)],
        [(0.5, "C#4", 0.64), (1.5, "A4", 0.70), (2.5, "E4", 0.66)],
        [(0.25, "E4", 0.66), (1.0, "F#4", 0.66), (2.0, "A4", 0.70), (2.75, "E4", 0.68)],
    ]
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        for off, p, v in ghat_78[bar % 4]:
            t_ghatam.seek(b0 + off)
            t_ghatam.add(p, 0.22, v)
    for bar in range(12):
        b0 = B_S5 + bar * 4
        for off, p, v in ghat_4[(bar + 1) % 4]:
            t_ghatam.seek(b0 + off)
            t_ghatam.add(p, 0.22, min(0.76, v + 0.02))

    tomb_ht = [
        [(0.0, "F#2", 0.60, 0.74), (2.0, "C#3", 0.50, 0.68)],
        [(0.0, "F#2", 0.55, 0.74), (1.5, "A#2", 0.45, 0.66), (2.75, "C#3", 0.50, 0.70)],
        [(0.0, "G#2", 0.55, 0.72), (2.0, "C#3", 0.45, 0.68), (3.25, "F#2", 0.40, 0.70)],
        [(0.0, "F#2", 0.55, 0.76), (1.25, "C#3", 0.40, 0.68), (2.25, "D#3", 0.45, 0.70), (3.25, "C#3", 0.45, 0.72)],
    ]
    for bar in range(18, 30):
        b0 = B_S2 + bar * 4
        for off, p, d, v in tomb_ht[(bar - 18) % 4]:
            t_tombak.seek(b0 + off)
            t_tombak.add(p, d, v)
    tomb_78 = [
        [(0.0, "A2", 0.45, 0.70), (1.5, "E3", 0.40, 0.66)],
        [(0.0, "A2", 0.42, 0.70), (1.0, "B2", 0.35, 0.64), (2.25, "E3", 0.42, 0.68)],
        [(0.0, "F#2", 0.45, 0.72), (1.75, "C#3", 0.40, 0.68), (2.75, "E3", 0.38, 0.66)],
        [(0.0, "A2", 0.45, 0.72), (1.25, "E3", 0.38, 0.68), (2.0, "C#3", 0.38, 0.66), (2.75, "A2", 0.40, 0.72)],
    ]
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        for off, p, d, v in tomb_78[bar % 4]:
            t_tombak.seek(b0 + off)
            t_tombak.add(p, d, v)

    riq_4 = [
        [(0.25, "F#4", 0.60), (1.5, "C#5", 0.66), (2.75, "A#4", 0.62)],
        [(0.5, "A#4", 0.62), (1.75, "F#4", 0.64), (3.0, "C#5", 0.68)],
        [(0.25, "C#5", 0.64), (1.25, "A#4", 0.62), (2.25, "F#4", 0.66), (3.5, "C#5", 0.66)],
        [(0.25, "F#4", 0.64), (1.0, "A#4", 0.62), (2.0, "C#5", 0.68), (3.25, "A#4", 0.66)],
    ]
    for bar in range(40):
        if 18 <= bar < 30:
            continue
        b0 = B_S2 + bar * 4
        for off, p, v in riq_4[bar % 4]:
            t_riq.seek(b0 + off)
            t_riq.add(p, 0.18, v)
    riq_78 = [
        [(0.5, "A4", 0.62), (2.25, "E5", 0.66)],
        [(0.25, "E5", 0.64), (1.5, "A4", 0.64), (2.75, "C#5", 0.66)],
        [(0.75, "C#5", 0.62), (2.0, "E5", 0.68)],
        [(0.25, "A4", 0.64), (1.25, "C#5", 0.64), (2.5, "E5", 0.68)],
    ]
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        for off, p, v in riq_78[bar % 4]:
            t_riq.seek(b0 + off)
            t_riq.add(p, 0.20, v)
    for bar in range(12):
        b0 = B_S5 + bar * 4
        for off, p, v in riq_4[(bar + 2) % 4]:
            t_riq.seek(b0 + off)
            t_riq.add(p, 0.18, min(0.72, v + 0.03))

    kanj_4 = [
        [(1.0, "F#2", 0.45, 0.72), (3.0, "C#3", 0.40, 0.68)],
        [(0.75, "G#2", 0.42, 0.70), (2.5, "C#3", 0.45, 0.72)],
        [(1.0, "F#2", 0.45, 0.74), (2.25, "D#2", 0.40, 0.68), (3.25, "C#3", 0.40, 0.70)],
        [(0.5, "C#3", 0.40, 0.70), (1.75, "F#2", 0.45, 0.74), (3.0, "G#2", 0.42, 0.72)],
    ]
    for bar in range(0, 40, 2):
        if 18 <= bar < 30:
            continue
        b0 = B_S2 + bar * 4
        for off, p, d, v in kanj_4[(bar // 2) % 4]:
            t_kanjira.seek(b0 + off)
            t_kanjira.add(p, d, v)
    for bar in range(12):
        b0 = B_S5 + bar * 4
        for off, p, d, v in kanj_4[bar % 4]:
            t_kanjira.seek(b0 + off)
            t_kanjira.add(p, d, min(0.76, v + 0.02))

    pakh_ht = [
        [(0.0, "F#1", 0.90, 0.80)],
        [(0.0, "F#1", 0.80, 0.80), (2.5, "C#2", 0.65, 0.72)],
        [(0.0, "G#1", 0.85, 0.78), (3.0, "C#2", 0.55, 0.74)],
        [(0.0, "F#1", 0.80, 0.82), (1.75, "D#2", 0.55, 0.72), (3.0, "C#2", 0.60, 0.76)],
    ]
    for bar in range(18, 30):
        b0 = B_S2 + bar * 4
        for off, p, d, v in pakh_ht[(bar - 18) % 4]:
            t_pakhawaj.seek(b0 + off)
            t_pakhawaj.add(p, d, v)
    pakh_78 = [
        [(0.0, "A1", 0.80, 0.76)],
        [(0.0, "A1", 0.70, 0.76), (2.0, "E2", 0.55, 0.70)],
        [(0.0, "F#1", 0.75, 0.78), (2.25, "C#2", 0.55, 0.72)],
        [(0.0, "A1", 0.70, 0.78), (1.75, "E2", 0.50, 0.72), (2.75, "A1", 0.50, 0.74)],
    ]
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        for off, p, d, v in pakh_78[bar % 4]:
            t_pakhawaj.seek(b0 + off)
            t_pakhawaj.add(p, d, v)
    for bar in range(12):
        b0 = B_S5 + bar * 4
        for off, p, d, v in pakh_ht[bar % 4]:
            t_pakhawaj.seek(b0 + off)
            t_pakhawaj.add(p, d, v)

    # ------------------------------------------------------------------
    # 5. FOUNDATION: CANOPY BASS + TR-909 KIT (SILENT IN S1, S4, S6)
    # ------------------------------------------------------------------
    t_bass = Lane()
    t_kit = Lane()

    hi_b = {"F#1": "F#2", "G#1": "G#2", "D#1": "D#2", "C#1": "C#2", "A1": "A2", "B1": "B2", "E1": "E2"}
    fifth_b = {"F#1": "C#2", "G#1": "D#2", "D#1": "A#1", "C#1": "G#1", "A1": "E2", "B1": "F#2", "E1": "B1"}
    for bar in range(40):
        b0 = B_S2 + bar * 4
        r = ["F#1", "G#1", "D#1", "C#1"][(bar // 2) % 4]
        rh, r5 = hi_b[r], fifth_b[r]
        t_bass.seek(b0)
        if 18 <= bar < 30:
            if bar % 2 == 0:
                t_bass.add(r, 3.6, 0.86)
            else:
                t_bass.add(r, 2.4, 0.86)
                t_bass.add(r5, 1.2, 0.80)
        else:
            m4 = bar % 4
            if m4 == 0:
                seq = [(r, 1.25, 0.90), (r, 0.75, 0.80), (r, 1.25, 0.88), (r, 0.65, 0.82)]
            elif m4 == 1:
                seq = [(r, 1.25, 0.90), (r5, 0.75, 0.82), (r, 1.00, 0.88), (rh, 0.90, 0.84)]
            elif m4 == 2:
                seq = [(r, 1.50, 0.92), (r, 0.50, 0.80), (r5, 1.25, 0.86), (r, 0.65, 0.84)]
            else:
                seq = [(r, 1.00, 0.90), (r5, 0.75, 0.84), (rh, 0.75, 0.86), (r5, 0.75, 0.82), (r, 0.65, 0.86)]
            for p, d, v in seq:
                t_bass.add(p, d, v)
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        r = ["A1", "B1", "F#1", "E1"][(bar // 2) % 4]
        rh, r5 = hi_b[r], fifth_b[r]
        t_bass.seek(b0)
        m4 = bar % 4
        if m4 == 0:
            seq = [(r, 1.25, 0.82), (r, 1.25, 0.76), (r, 0.90, 0.74)]
        elif m4 == 1:
            seq = [(r, 1.25, 0.82), (r5, 1.25, 0.78), (rh, 0.90, 0.76)]
        elif m4 == 2:
            seq = [(r, 1.50, 0.84), (r5, 1.00, 0.76), (r, 0.90, 0.76)]
        else:
            seq = [(r, 1.00, 0.82), (r5, 0.75, 0.78), (rh, 0.75, 0.78), (r5, 0.90, 0.76)]
        for p, d, v in seq:
            t_bass.add(p, d, v)
    for bar in range(12):
        b0 = B_S5 + bar * 4
        r = ["F#1", "G#1", "D#1", "C#1"][(bar // 2) % 4]
        rh, r5 = hi_b[r], fifth_b[r]
        t_bass.seek(b0)
        m4 = (bar + 1) % 4
        if m4 == 0:
            seq = [(r, 1.25, 0.92), (r, 0.75, 0.82), (r, 1.25, 0.90), (r, 0.65, 0.84)]
        elif m4 == 1:
            seq = [(r, 1.25, 0.92), (r5, 0.75, 0.84), (r, 1.00, 0.90), (rh, 0.90, 0.86)]
        elif m4 == 2:
            seq = [(r, 1.50, 0.94), (r, 0.50, 0.82), (r5, 1.25, 0.88), (r, 0.65, 0.86)]
        else:
            seq = [(r, 1.00, 0.92), (r5, 0.75, 0.86), (rh, 0.75, 0.88), (r5, 0.75, 0.84), (r, 0.65, 0.88)]
        for p, d, v in seq:
            t_bass.add(p, d, v)

    dnb_kits = [
        [(0.00, "C2", 0.98), (0.50, "F#4", 0.56), (1.00, "D3", 0.94), (1.50, "F#4", 0.52), (1.75, "D3", 0.52), (2.25, "F#4", 0.56), (2.50, "C2", 0.92), (3.00, "D3", 0.96), (3.50, "A4", 0.64), (3.75, "F#4", 0.48)],
        [(0.00, "C2", 0.96), (0.50, "F#4", 0.54), (1.00, "D3", 0.94), (1.50, "C2", 0.74), (1.75, "D3", 0.56), (2.25, "F#4", 0.56), (2.50, "C2", 0.92), (2.75, "C2", 0.70), (3.00, "D3", 0.96), (3.50, "F#4", 0.56), (3.75, "D3", 0.54)],
        [(0.00, "C2", 0.98), (0.25, "F#4", 0.46), (0.75, "F#4", 0.54), (1.00, "D3", 0.96), (1.50, "F#4", 0.52), (2.00, "C2", 0.84), (2.25, "D3", 0.54), (2.50, "C2", 0.90), (3.00, "D3", 0.96), (3.50, "A4", 0.66)],
        [(0.00, "C2", 0.98), (0.50, "F#4", 0.58), (1.00, "D3", 0.96), (1.50, "D3", 0.56), (1.75, "C2", 0.78), (2.25, "D3", 0.60), (2.50, "C2", 0.94), (3.00, "D3", 0.98), (3.25, "D3", 0.64), (3.50, "D3,A4", 0.80), (3.75, "C2", 0.76)],
    ]
    half_kits = [
        [(0.0, "C2", 0.94), (1.0, "F#4", 0.52), (2.0, "D3", 0.92), (3.0, "F#4", 0.56), (3.5, "C2", 0.74)],
        [(0.0, "C2", 0.94), (0.75, "F#4", 0.48), (1.5, "C2", 0.70), (2.0, "D3", 0.94), (3.0, "A4", 0.60), (3.5, "D3", 0.56)],
    ]
    kit_78 = [
        [(0.0, "C2", 0.86), (0.75, "F#4", 0.54), (1.50, "D3", 0.82), (2.25, "F#4", 0.52), (2.75, "C2", 0.74), (3.00, "A4", 0.58)],
        [(0.0, "C2", 0.88), (0.50, "F#4", 0.50), (1.00, "C2", 0.72), (1.50, "D3", 0.84), (2.00, "F#4", 0.54), (2.50, "D3", 0.76), (3.00, "F#4", 0.58)],
        [(0.0, "C2", 0.86), (0.75, "A4", 0.58), (1.50, "D3", 0.86), (2.25, "C2", 0.76), (2.75, "D3", 0.64), (3.25, "F#4", 0.52)],
        [(0.0, "C2", 0.90), (0.75, "F#4", 0.56), (1.50, "D3", 0.86), (2.00, "D3", 0.62), (2.50, "C2", 0.80), (3.00, "D3,A4", 0.78)],
    ]
    for bar in range(40):
        b0 = B_S2 + bar * 4
        hits = half_kits[bar % 2] if (18 <= bar < 30) else dnb_kits[bar % 4]
        for off, p, v in hits:
            t_kit.seek(b0 + off)
            t_kit.add(p, 0.20, v)
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        for off, p, v in kit_78[bar % 4]:
            t_kit.seek(b0 + off)
            t_kit.add(p, 0.20, v)
    for bar in range(12):
        b0 = B_S5 + bar * 4
        for off, p, v in dnb_kits[(bar + 1) % 4]:
            t_kit.seek(b0 + off)
            t_kit.add(p, 0.20, v)

    return {
        "meta": {
            "title": "F# Lydian Canopy — Ainu, Punjab, Bomba & Taarab",
            "artist": "chirpers",
            "album": "Demo Tape",
            "track": 3,
        },
        "about": (
            "Demo Tape t3 v37 (adds S4 hushed 5/4 F# Lydian taarab-upatu bell dialogue, S5 upper-register ainu-mukkuri turnaround, and re-balanced master EQ against the all-z127 Demo Tape album; evolved from v36) (live z127 pin b98914a7): showcases all 20/20 live z127 modes across all four "
            "freshly landed engines — ainu-* x5 (tonkori, mukkuri, kaco, pararayki, pehkutu via extends), "
            "punjab (bugchu, dhadd, algoza, tumbi, chimta), bomba (buleador, subidor, pandereta, cua, guicharo), "
            "and taarab (vumi, chapuo, zumari, upatu, kayamba) with non-max defaults and live expressive automation "
            "over the 440-beat F# Lydian Canopy (5/4 canopy -> 4/4 Liquid DnB -> 7/8 A-Major gallop -> valley -> return)."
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
            {
                "name": "canopy-ainu-tonkori",
                "gain": "-4.8dB",
                "pan": -0.22,
                "auto": {"sw": {"points": pts_list([(0, 0.22), (80, 0.74), (160, 0.28), (240, 0.76), (320, 0.58)])}},
                "patch": {
                    "extends": "ainu-tonkori",
                    "synth": {
                        "layers": [{
                            "type": "ainu",
                            "ainu": {"kind": "tonkori", "spirit": {"value": 0.48, "mod": [{"src": "auto.sw", "amount": 0.22}]}, "reed": 0.44, "bite": 0.50, "cedar": 0.58, "sustain": 0.56, "spread": 0.54},
                        }],
                        "amp": "a=4ms d=170ms s=0.76 r=185ms",
                    },
                },
                "score": t_g1.finish(),
            },
            {
                "name": "bridge-punjab-tumbi",
                "gain": "-4.8dB",
                "pan": 0.22,
                "auto": {"sw": {"points": pts_list([(0, 0.20), (88, 0.74), (168, 0.24), (240, 0.76), (320, 0.56)])}},
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "punjab",
                            "punjab": {"kind": "tumbi", "courtyard": 0.42, "sustain": 0.60, "spread": 0.56, "bhangra": {"value": 0.46, "mod": [{"src": "auto.sw", "amount": 0.22}]}, "bite": 0.56, "sheesham": 0.56},
                        }],
                        "amp": "a=3ms d=165ms s=0.74 r=160ms",
                    },
                },
                "score": t_g2.finish(),
            },
            {
                "name": "dnb-ainu-pehkutu-punjab-algoza",
                "gain": "-4.6dB",
                "pan": -0.34,
                "patch": {
                    "extends": "ainu-pehkutu",
                    "synth": {
                        "layers": [
                            {"type": "ainu", "level": 0.64, "ainu": {"kind": "pehkutu", "spirit": 0.56, "reed": 0.54, "bite": 0.50, "cedar": 0.50, "sustain": 0.56, "spread": 0.54}},
                            {"type": "punjab", "level": 0.54, "punjab": {"kind": "algoza", "courtyard": 0.44, "sustain": 0.62, "spread": 0.56, "bhangra": 0.54, "bite": 0.52, "sheesham": 0.56}},
                        ],
                        "amp": "a=8ms d=170ms s=0.78 r=160ms",
                    },
                },
                "score": t_g3.finish(),
            },
            {
                "name": "dnb-taarab-zumari-ainu-mukkuri",
                "gain": "-4.8dB",
                "pan": 0.34,
                "patch": {
                    "extends": "ainu-mukkuri",
                    "synth": {
                        "layers": [
                            {"type": "taarab", "level": 0.64, "taarab": {"kind": "zumari", "zanzibar": 0.44, "sustain": 0.60, "spread": 0.56, "ngoma": 0.54, "bite": 0.52, "brass": 0.54}},
                            {"type": "ainu", "level": 0.54, "ainu": {"kind": "mukkuri", "spirit": 0.54, "reed": 0.60, "bite": 0.52, "cedar": 0.48, "sustain": 0.52, "spread": 0.54}},
                        ],
                        "amp": "a=6ms d=165ms s=0.76 r=155ms",
                    },
                },
                "score": t_g4.finish(),
            },
            {
                "name": "canopy-ainu-pararayki",
                "gain": "-5.6dB",
                "pan": -0.26,
                "auto": {"dr": {"points": pts_list([(0, 0.25), (120, 0.74), (196, 0.32), (280, 0.72)])}},
                "patch": {
                    "extends": "ainu-pararayki",
                    "synth": {
                        "layers": [{
                            "type": "ainu",
                            "ainu": {"kind": "pararayki", "spirit": {"value": 0.46, "mod": [{"src": "auto.dr", "amount": 0.22}]}, "reed": 0.48, "bite": 0.54, "cedar": 0.52, "sustain": 0.52, "spread": 0.54},
                        }],
                        "amp": "a=4ms d=160ms s=0.72 r=165ms",
                    },
                },
                "score": t_baroque.finish(),
            },
            {
                "name": "gallop-punjab-algoza-lead",
                "gain": "-5.4dB",
                "pan": -0.18,
                "patch": {
                    "synth": {
                        "layers": [{"type": "punjab", "punjab": {"kind": "algoza", "courtyard": 0.44, "sustain": 0.62, "spread": 0.56, "bhangra": 0.54, "bite": 0.52, "sheesham": 0.56}}],
                        "amp": "a=6ms d=160ms s=0.78 r=155ms",
                    },
                },
                "score": t_paraguay.finish(),
            },
            {
                "name": "canopy-ainu-tonkori-pehkutu",
                "gain": "-7.2dB",
                "pan": 0.26,
                "auto": {"bw": {"points": pts_list([(0, 0.24), (104, 0.72), (208, 0.32), (312, 0.68)])}},
                "patch": {
                    "extends": "ainu-tonkori",
                    "synth": {
                        "layers": [
                            {"type": "ainu", "level": 0.66, "ainu": {"kind": "tonkori", "spirit": {"value": 0.48, "mod": [{"src": "auto.bw", "amount": 0.22}]}, "reed": 0.44, "bite": 0.48, "cedar": 0.58, "sustain": 0.56, "spread": 0.54}},
                            {"type": "ainu", "level": 0.48, "ainu": {"kind": "pehkutu", "spirit": 0.54, "reed": 0.54, "bite": 0.48, "cedar": 0.50, "sustain": 0.56, "spread": 0.52}},
                        ],
                        "amp": "a=10ms d=175ms s=0.78 r=180ms",
                    },
                },
                "score": t_konghou.finish(),
            },
            {
                "name": "bridge-taarab-zumari",
                "gain": "-6.4dB",
                "pan": 0.14,
                "patch": {
                    "synth": {
                        "layers": [{"type": "taarab", "taarab": {"kind": "zumari", "zanzibar": 0.44, "sustain": 0.62, "spread": 0.56, "ngoma": 0.52, "bite": 0.50, "brass": 0.56}}],
                        "amp": "a=8ms d=175ms s=0.78 r=160ms",
                    },
                },
                "score": t_saung.finish(),
            },
            {
                "name": "canopy-ainu-pararayki-pads",
                "gain": "-6.6dB",
                "pan": -0.20,
                "patch": {"extends": "ainu-pararayki"},
                "score": t_clarsach.finish(),
            },
            {
                "name": "canopy-taarab-upatu-cascade",
                "gain": "-5.2dB",
                "pan": 0.28,
                "auto": {"dr": {"points": pts_list([(0, 0.25), (96, 0.74), (192, 0.30), (288, 0.72)])}},
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "taarab",
                            "taarab": {"kind": "upatu", "zanzibar": 0.44, "sustain": 0.62, "spread": 0.58, "ngoma": {"value": 0.48, "mod": [{"src": "auto.dr", "amount": 0.22}]}, "bite": 0.52, "brass": 0.56},
                        }],
                        "amp": "a=4ms d=165ms s=0.76 r=165ms",
                    },
                },
                "score": t_santur.finish(),
            },
            {
                "name": "dnb-ainu-mukkuri-solo",
                "gain": "-4.8dB",
                "pan": -0.32,
                "auto": {"pr": {"points": pts_list([(0, 0.28), (108, 0.74), (216, 0.26), (324, 0.70)])}},
                "patch": {
                    "extends": "ainu-mukkuri",
                    "synth": {
                        "layers": [{
                            "type": "ainu",
                            "ainu": {"kind": "mukkuri", "spirit": 0.54, "reed": {"value": 0.50, "mod": [{"src": "auto.pr", "amount": 0.24}]}, "bite": 0.54, "cedar": 0.48, "sustain": 0.52, "spread": 0.54},
                        }],
                        "amp": "a=4ms d=165ms s=0.76 r=160ms",
                    },
                },
                "score": t_kamancheh.finish(),
            },
            {
                "name": "valley-punjab-bugchu-drone",
                "gain": "-7.2dB",
                "pan": -0.16,
                "patch": {
                    "synth": {
                        "layers": [{"type": "punjab", "punjab": {"kind": "bugchu", "courtyard": 0.44, "sustain": 0.64, "spread": 0.56, "bhangra": 0.52, "bite": 0.50, "sheesham": 0.58}}],
                        "amp": "a=6ms d=175ms s=0.78 r=165ms",
                    },
                },
                "score": t_rebab.finish(),
            },
            {
                "name": "canopy-punjab-tumbi-counter",
                "gain": "-5.6dB",
                "pan": 0.18,
                "patch": {
                    "synth": {
                        "layers": [{"type": "punjab", "punjab": {"kind": "tumbi", "courtyard": 0.42, "sustain": 0.58, "spread": 0.56, "bhangra": 0.54, "bite": 0.56, "sheesham": 0.56}}],
                        "amp": "a=3ms d=160ms s=0.74 r=150ms",
                    },
                },
                "score": t_tanbur.finish(),
            },
            {
                "name": "gallop-ainu-pehkutu-counter",
                "gain": "-6.4dB",
                "pan": -0.14,
                "patch": {"extends": "ainu-pehkutu"},
                "score": t_cumbus.finish(),
            },
            {
                "name": "dnb-ainu-kaco-bomba-subidor",
                "gain": "-5.4dB",
                "pan": -0.22,
                "patch": {
                    "extends": "ainu-kaco",
                    "synth": {
                        "layers": [
                            {"type": "ainu", "level": 0.66, "ainu": {"kind": "kaco", "spirit": 0.54, "reed": 0.46, "bite": 0.54, "cedar": 0.56, "sustain": 0.48, "spread": 0.52}},
                            {"type": "bomba", "level": 0.54, "bomba": {"kind": "subidor", "batey": 0.42, "sustain": 0.58, "spread": 0.56, "sica": 0.56, "bite": 0.56, "roble": 0.56}},
                        ],
                        "amp": "a=2ms d=145ms s=0.68 r=135ms",
                    },
                },
                "score": t_ghatam.finish(),
            },
            {
                "name": "bridge-punjab-dhadd-bomba-pandereta",
                "gain": "-5.6dB",
                "pan": 0.24,
                "auto": {"sw": {"points": pts_list([(0, 0.26), (112, 0.74), (224, 0.30), (312, 0.72)])}},
                "patch": {
                    "synth": {
                        "layers": [
                            {"type": "punjab", "level": 0.66, "punjab": {"kind": "dhadd", "courtyard": 0.42, "sustain": 0.58, "spread": 0.58, "bhangra": {"value": 0.48, "mod": [{"src": "auto.sw", "amount": 0.22}]}, "bite": 0.56, "sheesham": 0.56}},
                            {"type": "bomba", "level": 0.54, "bomba": {"kind": "pandereta", "batey": 0.42, "sustain": 0.56, "spread": 0.58, "sica": 0.54, "bite": 0.56, "roble": 0.56}},
                        ],
                        "amp": "a=2ms d=135ms s=0.68 r=130ms",
                    },
                },
                "score": t_tombak.finish(),
            },
            {
                "name": "dnb-bomba-cua-taarab-kayamba",
                "gain": "-2.5dB",
                "pan": -0.36,
                "patch": {
                    "synth": {
                        "layers": [
                            {"type": "bomba", "level": 0.64, "bomba": {"kind": "cua", "batey": 0.42, "sustain": 0.54, "spread": 0.58, "sica": 0.54, "bite": 0.54, "roble": 0.54}},
                            {"type": "taarab", "level": 0.54, "taarab": {"kind": "kayamba", "zanzibar": 0.42, "sustain": 0.54, "spread": 0.58, "ngoma": 0.54, "bite": 0.52, "brass": 0.54}},
                        ],
                        "amp": "a=2ms d=130ms s=0.66 r=125ms",
                    },
                },
                "score": t_riq.finish(),
            },
            {
                "name": "dnb-bomba-guicharo-punjab-chimta",
                "gain": "0.0dB",
                "pan": 0.36,
                "patch": {
                    "synth": {
                        "layers": [
                            {"type": "bomba", "level": 0.64, "bomba": {"kind": "guicharo", "batey": 0.42, "sustain": 0.54, "spread": 0.58, "sica": 0.54, "bite": 0.52, "roble": 0.54}},
                            {"type": "punjab", "level": 0.54, "punjab": {"kind": "chimta", "courtyard": 0.42, "sustain": 0.54, "spread": 0.58, "bhangra": 0.54, "bite": 0.50, "sheesham": 0.54}},
                        ],
                        "amp": "a=2ms d=130ms s=0.66 r=125ms",
                    },
                },
                "score": t_kanjira.finish(),
            },
            {
                "name": "canopy-bomba-buleador-taarab-chapuo-vumi",
                "gain": "-6.2dB",
                "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [
                            {"type": "bomba", "level": 0.60, "bomba": {"kind": "buleador", "batey": 0.42, "sustain": 0.58, "spread": 0.52, "sica": 0.54, "bite": 0.54, "roble": 0.56}},
                            {"type": "taarab", "level": 0.52, "taarab": {"kind": "chapuo", "zanzibar": 0.42, "sustain": 0.58, "spread": 0.54, "ngoma": 0.54, "bite": 0.54, "brass": 0.56}},
                            {"type": "taarab", "level": 0.50, "taarab": {"kind": "vumi", "zanzibar": 0.42, "sustain": 0.58, "spread": 0.52, "ngoma": 0.54, "bite": 0.52, "brass": 0.56}},
                        ],
                        "amp": "a=2ms d=145ms s=0.68 r=135ms",
                    },
                },
                "score": t_pakhawaj.finish(),
            },
            {
                "name": "canopy-bass-taarab-vumi-punjab-bugchu",
                "gain": "-5.2dB",
                "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [
                            {"type": "osc", "wave": "sine", "level": 0.85},
                            {"type": "ebass", "ebass": {"kind": "pbass", "attack": 0.62, "body": 0.78, "spread": 0.0, "tone": 0.52, "growl": 0.40, "mute": 0.14}},
                            {"type": "taarab", "level": 0.50, "taarab": {"kind": "vumi", "zanzibar": 0.40, "sustain": 0.58, "spread": 0.44, "ngoma": 0.54, "bite": 0.52, "brass": 0.56}},
                            {"type": "punjab", "level": 0.44, "punjab": {"kind": "bugchu", "courtyard": 0.40, "sustain": 0.58, "spread": 0.44, "bhangra": 0.54, "bite": 0.52, "sheesham": 0.56}},
                        ],
                        "amp": "a=4ms d=170ms s=0.78 r=155ms",
                    },
                },
                "score": t_bass.finish(),
            },
            {"name": "canopy-kit-compex", "gain": "-3.2dB", "pan": 0.0, "patch": {"extends": "drumbox-tr909", "fx": ["limitbox kind=compex drive=0.68 release=0.45 tone=0.64 iron=0.70 spread=0.50 mix=0.82"]}, "score": t_kit.finish()},
        ],
        "master": {
            "gain": "0.0dB",
            "fx": [
                "gain gain=+2.6dB",
                "filter kind=hp cutoff=26Hz",
                "filter kind=lowshelf cutoff=220Hz gain=+2.4dB",
                "filter kind=peak cutoff=95Hz q=1.15 gain=-5.2dB",
                "filter kind=peak cutoff=720Hz q=0.85 gain=+1.6dB",
                "filter kind=highshelf cutoff=2400Hz gain=-6.2dB",
                "filter kind=highshelf cutoff=5600Hz gain=-2.8dB",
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
