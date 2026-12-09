#!/usr/bin/env python3
"""Generate chirpers14-t3 v16 — F# Lydian Canopy (live z111 pin 6a40a223: dronesynth, modernfm, distbox, andean).

Keeps chirpers14-t3's 440-beat (224.0 s) F# Lydian Canopy 2:4:3 metric-modulation form
(80 bpm 5/4 -> 160 bpm 4/4 DnB with 12-bar halftime bridge -> 120 bpm 7/8 A Lydian ->
hushed 5/4 valley -> 160 bpm 4/4 faithful return -> transfigured 5/4 coda) while showcasing
ALL 20 newly live z111 modes:
  - `dronesynth-*` x5 (`lyra8`, `strega`, `solar42`, `elmyra`, `hydrasynth`)
  - `modernfm-*` x5 (`digitone`, `opsix`, `monomachine`, `op1`, `medusa`)
  - All 5 inline `distbox` 1978-1995 distortion stompboxes (`ds1`, `guvnor`, `mt2`, `shredmaster`,
    `bd2`) with live `gain`/`tone` automation
  - All 5 inline `andean` Altiplano bamboo & carved-wood winds (`siku`, `tarka`, `moxeno`,
    `pinkillo`, `rondador`)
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
B_END = 440     # 6 bars of 5/4 @ 80 bpm (coda; last note <= 430b)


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
    # 1. ALL 5 INLINE DISTBOX DISTORTION STOMPBOXES (ds1, guvnor, bd2, shredmaster, mt2)
    # ------------------------------------------------------------------
    t_guvnor = Lane()       # S1 5/4 canopy chords, S4 hushed valley & S6 coda
    t_shredmaster = Lane()  # S2 160 bpm DnB wall chords & S5 faithful return
    t_ds1 = Lane()          # S2 DnB lead hook & S5 return (live gain automation)
    t_bd2 = Lane()          # S2 halftime bridge, S3 7/8 & S4 valley warm breakup
    t_mt2 = Lane()          # S2 DnB tight metal-zone accents & S3 7/8 (live tone automation)

    for bar in range(12):
        b0 = B_S1 + bar * 5
        t_guvnor.seek(b0)
        t_guvnor.add(lyd_ch[bar % 4], 3.0, 0.72 if bar < 6 else 0.78)
        t_guvnor.seek(b0 + 3.25)
        t_guvnor.add(lyd_ch[bar % 4], 1.5, 0.58)
    for bar in range(6):
        t_guvnor.seek(B_S4 + bar * 5)
        t_guvnor.add(lyd_ch[bar % 4], 4.2, 0.24)
    for bar in range(4):
        t_guvnor.seek(B_S6 + bar * 5)
        t_guvnor.add(lyd_ch[bar % 4] if bar < 3 else "F#3,A#3,C#4,E#4", 4.0 if bar < 3 else 3.2, 0.50 - bar * 0.08)

    for bar in range(40):
        b0 = B_S2 + bar * 4
        ch = lyd_ch[(bar // 2) % 4]
        t_shredmaster.seek(b0)
        if 18 <= bar < 30:
            t_shredmaster.add(ch, 3.6, 0.58)
        else:
            t_shredmaster.add(ch, 1.5, 0.76)
            t_shredmaster.seek(b0 + 2.25)
            t_shredmaster.add(ch, 1.25, 0.68)
    for bar in range(12):
        b0 = B_S5 + bar * 4
        ch = lyd_ch[(bar // 2) % 4]
        t_shredmaster.seek(b0)
        t_shredmaster.add(ch, 1.5, 0.78)
        t_shredmaster.seek(b0 + 2.25)
        t_shredmaster.add(ch, 1.25, 0.70)

    dnb_lead = [
        ("C#5", 1.25, 0.86), ("D#5", 0.75, 0.80), ("F#5", 1.50, 0.88), ("E#5", 0.50, 0.78),
        ("C#5", 1.25, 0.84), ("B#4", 0.75, 0.78), ("A#4", 2.00, 0.82),
        ("G#4", 1.25, 0.84), ("A#4", 0.75, 0.78), ("C#5", 1.50, 0.88), ("D#5", 0.50, 0.82),
        ("C#5", 1.25, 0.86), ("A#4", 0.75, 0.80), ("F#4", 2.00, 0.84),
    ]
    for rep in range(4):
        t_ds1.seek(B_S2 + rep * 16)
        for p, d, v in dnb_lead:
            t_ds1.add(p, d, v)
    for rep in range(2):
        t_ds1.seek(B_S2 + 120 + rep * 16)
        for p, d, v in dnb_lead:
            t_ds1.add(p, d, v)
    for rep in range(3):
        t_ds1.seek(B_S5 + rep * 16)
        for p, d, v in dnb_lead:
            t_ds1.add(p, d, v)

    for bar in range(18, 30):
        b0 = B_S2 + bar * 4
        t_bd2.seek(b0)
        t_bd2.add(lyd_ch[(bar // 2) % 4], 1.75, 0.74)
        t_bd2.seek(b0 + 2.5)
        t_bd2.add(lyd_ch[(bar // 2) % 4], 1.25, 0.66)
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        t_bd2.seek(b0)
        t_bd2.add(alyd_ch[(bar // 2) % 4], 1.5, 0.72)
        t_bd2.seek(b0 + 2.0)
        t_bd2.add(alyd_ch[(bar // 2) % 4], 1.25, 0.64)
    for bar in range(0, 6, 2):
        t_bd2.seek(B_S4 + bar * 5)
        t_bd2.add(lyd_ch[bar % 4], 8.0, 0.22)

    for bar in range(40):
        if 18 <= bar < 30:
            continue
        b0 = B_S2 + bar * 4
        r = ["F#2,C#3", "G#2,D#3", "D#2,A#2", "C#2,G#2"][(bar // 2) % 4]
        for off, v in [(0.0, 0.80), (1.5, 0.74), (2.5, 0.78)]:
            t_mt2.seek(b0 + off)
            t_mt2.add(r, 0.45, v)
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        r = ["A2,E3", "B2,F#3", "F#2,C#3", "E2,B2"][(bar // 2) % 4]
        t_mt2.seek(b0 + 0.75)
        t_mt2.add(r, 0.50, 0.72)
        t_mt2.seek(b0 + 2.25)
        t_mt2.add(r, 0.50, 0.68)
    for bar in range(12):
        b0 = B_S5 + bar * 4
        r = ["F#2,C#3", "G#2,D#3", "D#2,A#2", "C#2,G#2"][(bar // 2) % 4]
        for off, v in [(0.0, 0.82), (1.5, 0.76), (2.5, 0.80)]:
            t_mt2.seek(b0 + off)
            t_mt2.add(r, 0.45, v)

    # ------------------------------------------------------------------
    # 2. ALL 5 MODERNFM PATCHES (digitone, opsix, monomachine, op1, medusa)
    # ------------------------------------------------------------------
    t_digitone = Lane()     # S1 5/4 & S3 7/8 crystalline 4-op FM arps
    t_opsix = Lane()        # S2 DnB, S3 7/8 & S5 Altered-FM sparkle
    t_monomachine = Lane()  # S2 DnB, S3 7/8 & S5 metallic 12-bit FM+ rhythm
    t_op1 = Lane()          # S1 5/4, S3 7/8 & S6 bell counter-melody
    t_medusa = Lane()       # S2 halftime bridge & S5 dark hybrid bass/pad

    for bar in range(12):
        b0 = B_S1 + bar * 5
        arp = [
            ["F#4", "A#4", "C#5", "E#5", "C#5"],
            ["G#4", "B#4", "D#5", "F#5", "D#5"],
            ["D#4", "F#4", "A#4", "C#5", "A#4"],
            ["C#4", "E#4", "G#4", "B#4", "G#4"],
        ][bar % 4]
        for i, p in enumerate(arp):
            t_digitone.seek(b0 + i)
            t_digitone.add(p, 0.85, 0.68 if i == 0 else 0.58)
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        arp = [
            ["A4", "C#5", "E5", "G#5"],
            ["B4", "D#5", "F#5", "A5"],
            ["F#4", "A4", "C#5", "E5"],
            ["E4", "G#4", "B4", "D#5"],
        ][(bar // 2) % 4]
        for i, off in enumerate([0.0, 0.75, 1.75, 2.50]):
            t_digitone.seek(b0 + off)
            t_digitone.add(arp[i], 0.65, 0.70 if i == 0 else 0.60)

    for bar in range(40):
        if 18 <= bar < 30:
            continue
        b0 = B_S2 + bar * 4
        notes = ["F#4", "A#4", "C#5", "D#5"]
        for i, off in enumerate([0.25, 1.25, 2.0, 3.25]):
            t_opsix.seek(b0 + off)
            t_opsix.add(notes[(bar + i) % 4], 0.35, 0.70)
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        notes = ["A4", "C#5", "D#5", "E5"]
        for i, off in enumerate([0.5, 1.25, 2.25]):
            t_opsix.seek(b0 + off)
            t_opsix.add(notes[(bar + i) % 4], 0.35, 0.68)
    for bar in range(12):
        b0 = B_S5 + bar * 4
        notes = ["F#4", "A#4", "C#5", "D#5"]
        for i, off in enumerate([0.25, 1.25, 2.0, 3.25]):
            t_opsix.seek(b0 + off)
            t_opsix.add(notes[(bar + i) % 4], 0.35, 0.72)

    for bar in range(40):
        if 18 <= bar < 30:
            continue
        b0 = B_S2 + bar * 4
        for off, p, v in [(0.5, "C#4", 0.66), (1.75, "F#4", 0.72), (2.75, "D#4", 0.62), (3.5, "G#4", 0.74)]:
            t_monomachine.seek(b0 + off)
            t_monomachine.add(p, 0.22, v)
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        for off, p, v in [(0.75, "E4", 0.66), (1.75, "A4", 0.70), (2.75, "C#4", 0.62)]:
            t_monomachine.seek(b0 + off)
            t_monomachine.add(p, 0.22, v)
    for bar in range(12):
        b0 = B_S5 + bar * 4
        for off, p, v in [(0.5, "C#4", 0.68), (1.75, "F#4", 0.74), (2.75, "D#4", 0.64), (3.5, "G#4", 0.76)]:
            t_monomachine.seek(b0 + off)
            t_monomachine.add(p, 0.22, v)

    for bar in range(12):
        b0 = B_S1 + bar * 5
        seq = [["C#4", "F#4", "A#4"], ["D#4", "G#4", "B#4"], ["A#3", "D#4", "F#4"], ["G#3", "C#4", "E#4"]][bar % 4]
        for i, off in enumerate([0.5, 2.0, 3.75]):
            t_op1.seek(b0 + off)
            t_op1.add(seq[i], 0.55, 0.64)
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        seq = ["A3", "C#4", "E4", "F#4"]
        t_op1.seek(b0 + 0.5)
        t_op1.add(seq[bar % 4], 0.45, 0.64)
        t_op1.seek(b0 + 2.25)
        t_op1.add(seq[(bar + 2) % 4], 0.45, 0.60)
    for bar in range(4):
        b0 = B_S6 + bar * 5
        t_op1.seek(b0 + 1.0)
        t_op1.add(["F#4", "A#4", "C#5", "F#4"][bar], 0.8, 0.46 - bar * 0.08)

    for bar in range(18, 30):
        b0 = B_S2 + bar * 4
        r = ["F#2", "G#2", "D#2", "C#2"][(bar // 2) % 4]
        t_medusa.seek(b0)
        t_medusa.add(r, 1.8, 0.78)
        t_medusa.seek(b0 + 2.0)
        t_medusa.add("C#3", 1.4, 0.72)
    for bar in range(12):
        b0 = B_S5 + bar * 4
        t_medusa.seek(b0 + 2.0)
        t_medusa.add("C#3", 0.5, 0.68)

    # ------------------------------------------------------------------
    # 3. ALL 5 DRONESYNTH PATCHES (lyra8, strega, solar42, elmyra, hydrasynth)
    # ------------------------------------------------------------------
    t_lyra8 = Lane()       # S1 5/4 drone, S4 hushed valley & S6 coda
    t_strega = Lane()      # S2 halftime bridge occult murky undercurrent
    t_solar42 = Lane()     # S4 hushed valley cathedral bloom & S6 coda
    t_elmyra = Lane()      # S2 DnB & S5 wavefold industrial drive
    t_hydrasynth = Lane()  # S1 5/4 & S3 7/8 WaveScan upper shimmer

    for bar in range(0, 12, 2):
        t_lyra8.seek(B_S1 + bar * 5)
        t_lyra8.add(["F#3,C#4", "G#3,D#4", "D#3,A#3", "C#3,G#3"][(bar // 2) % 4], 8.8, 0.52)
    for bar in range(0, 6, 3):
        t_lyra8.seek(B_S4 + bar * 5)
        t_lyra8.add(["F#3,C#4", "D#3,A#3"][bar // 3], 14.0, 0.22)
    t_lyra8.seek(B_S6)
    t_lyra8.add("F#3,C#4", 16.0, 0.36)

    for bar in range(18, 30, 2):
        t_strega.seek(B_S2 + bar * 4)
        t_strega.add(["F#2,C#3", "G#2,D#3", "D#2,A#2", "C#2,G#2"][((bar - 18) // 2) % 4], 7.4, 0.60)

    for bar in range(0, 6, 3):
        t_solar42.seek(B_S4 + bar * 5 + 1.0)
        t_solar42.add(["A#4,E#5", "G#4,C#5"][bar // 3], 13.0, 0.22)
    t_solar42.seek(B_S6 + 2.0)
    t_solar42.add("F#4,A#4,C#5", 14.0, 0.34)

    for bar in range(0, 40, 2):
        if 18 <= bar < 30:
            continue
        t_elmyra.seek(B_S2 + bar * 4)
        t_elmyra.add(["F#3,E#4", "G#3,F#4", "D#3,C#4", "C#3,B#3"][(bar // 2) % 4], 7.2, 0.56)
    for bar in range(0, 12, 2):
        t_elmyra.seek(B_S5 + bar * 4)
        t_elmyra.add(["F#3,E#4", "G#3,F#4", "D#3,C#4", "C#3,B#3"][(bar // 2) % 4], 7.2, 0.58)

    for bar in range(0, 12, 4):
        t_hydrasynth.seek(B_S1 + bar * 5 + 1.0)
        t_hydrasynth.add(["A#4,C#5", "B#4,D#5", "F#4,A#4"][bar // 4], 16.0, 0.44)
    for bar in range(0, 32, 4):
        t_hydrasynth.seek(B_S3 + bar * 3.5)
        t_hydrasynth.add(["C#5,E5", "D#5,F#5", "A4,C#5", "G#4,B4"][(bar // 4) % 4], 12.5, 0.46)

    # ------------------------------------------------------------------
    # 4. ALL 5 INLINE ANDEAN WINDS (siku, tarka, moxeno, pinkillo, rondador)
    # ------------------------------------------------------------------
    t_siku = Lane()      # S1 5/4 canopy theme & S6 coda
    t_tarka = Lane()     # S3 7/8 A-Lydian galloping tara buzz dance
    t_moxeno = Lane()    # S1, S4 valley & S6 cavernous bass bamboo drone
    t_pinkillo = Lane()  # S3 7/8 & S5 high festival cane flourish
    t_rondador = Lane()  # S2 halftime bridge, S3 7/8 & S5 chordal panpipe

    canopy_phrase = [
        ("F#4", 2.0, 0.72), ("A#4", 1.5, 0.74), ("C#5", 1.5, 0.78),
        ("B#4", 2.0, 0.72), ("A#4", 1.5, 0.70), ("G#4", 1.5, 0.68),
        ("F#4", 2.5, 0.74), ("E#4", 1.0, 0.66), ("C#4", 1.5, 0.68),
        ("D#4", 2.0, 0.70), ("F#4", 3.0, 0.74),
    ]
    for rep in range(3):
        t_siku.seek(B_S1 + rep * 20)
        for p, d, v in canopy_phrase:
            t_siku.add(p, d, v)
    t_siku.seek(B_S6)
    for p, d, v in [("F#4", 3.0, 0.56), ("A#4", 2.0, 0.52), ("C#5", 4.0, 0.48), ("A#4", 3.0, 0.42), ("F#4", 5.5, 0.34)]:
        t_siku.add(p, d, v)

    tarka_78 = [
        ("A4", 0.75, 0.78), ("B4", 0.75, 0.74), ("C#5", 1.0, 0.82), ("D#5", 1.0, 0.84),
        ("E5", 0.75, 0.82), ("D#5", 0.75, 0.76), ("C#5", 1.0, 0.78), ("A4", 1.0, 0.74),
        ("B4", 0.75, 0.76), ("C#5", 0.75, 0.78), ("E5", 1.0, 0.84), ("F#5", 1.0, 0.86),
        ("E5", 0.75, 0.80), ("C#5", 0.75, 0.76), ("A4", 2.0, 0.78),
    ]
    for rep in range(8):
        t_tarka.seek(B_S3 + rep * 14)
        for p, d, v in tarka_78:
            t_tarka.add(p, d, v)

    for bar in range(12):
        t_moxeno.seek(B_S1 + bar * 5)
        t_moxeno.add(["F#2", "G#2", "D#2", "C#2"][bar % 4], 4.2, 0.62)
    for bar in range(6):
        t_moxeno.seek(B_S4 + bar * 5)
        t_moxeno.add(["F#2", "G#2", "D#2", "C#2"][bar % 4], 4.4, 0.22)
    for bar in range(4):
        t_moxeno.seek(B_S6 + bar * 5)
        t_moxeno.add(["F#2", "G#2", "D#2", "F#2"][bar], 4.0, 0.44 - bar * 0.08)

    for bar in range(1, 32, 2):
        b0 = B_S3 + bar * 3.5
        t_pinkillo.seek(b0 + 0.75)
        t_pinkillo.add(["E5", "F#5", "A5", "G#5"][(bar // 2) % 4], 0.80, 0.56)
    for rep in range(3):
        t_pinkillo.seek(B_S5 + rep * 16 + 8.0)
        for p, d, v in [("C#5", 1.0, 0.60), ("D#5", 1.0, 0.62), ("F#5", 2.0, 0.64), ("C#5", 2.0, 0.56)]:
            t_pinkillo.add(p, d, v)

    for bar in range(18, 30, 2):
        t_rondador.seek(B_S2 + bar * 4)
        for p, d, v in [("F#4", 2.0, 0.64), ("A#4", 2.0, 0.66), ("C#5", 2.0, 0.68), ("G#4", 2.0, 0.62)]:
            t_rondador.add(p, d, v)
    for bar in range(1, 32, 4):
        b0 = B_S3 + bar * 3.5
        t_rondador.seek(b0)
        for p, d, v in [("E4", 1.0, 0.64), ("F#4", 0.75, 0.66), ("A4", 1.75, 0.70), ("G#4", 1.5, 0.64), ("E4", 2.0, 0.62)]:
            t_rondador.add(p, d, v)
    for bar in range(0, 6, 2):
        t_rondador.seek(B_S4 + bar * 5 + 1.5)
        t_rondador.add(["C#5", "A#4", "F#4"][bar // 2], 7.5, 0.22)

    # ------------------------------------------------------------------
    # 5. FOUNDATION: BASSAMP-B15 + DRUMBOX-TR909 (SILENT IN S1, S4, S6!)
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
            "title": "F# Lydian Canopy — Drone Synths, Modern FM, Distortion Stompboxes & Andean Winds",
            "artist": "chirpers",
            "album": "Demo Tape",
            "track": 3,
        },
        "about": (
            "Demo Tape t3 v16 (live z111 pin 6a40a223): keeps t3's 440-beat (224.0 s) F# Lydian "
            "Canopy 2:4:3 metric-modulation form (80 bpm 5/4 -> 160 bpm 4/4 DnB + halftime bridge -> "
            "120 bpm 7/8 A Lydian -> hushed 5/4 valley -> 160 bpm 4/4 return -> 5/4 coda) while "
            "showcasing all 20 newly live z111 modes (dronesynth-* x5, modernfm-* x5, inline "
            "distbox x5 with live automation, and inline andean x5)."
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
            # --- 1. ALL 5 INLINE DISTBOX DISTORTION STOMPBOXES ---
            {
                "name": "canopy-distbox-guvnor",
                "gain": "-5.2dB",
                "pan": -0.22,
                "patch": {
                    "extends": "eguitar-lespaul",
                    "fx": ["distbox kind=guvnor gain=0.56 tone=0.58 mid=0.60 tight=0.52 spread=0.66 mix=0.88"],
                },
                "score": t_guvnor.finish(),
            },
            {
                "name": "dnb-distbox-shredmaster",
                "gain": "-5.4dB",
                "pan": 0.22,
                "patch": {
                    "extends": "eguitar-es335",
                    "fx": ["distbox kind=shredmaster gain=0.64 tone=0.56 mid=0.52 tight=0.50 spread=0.68 mix=0.90"],
                },
                "score": t_shredmaster.finish(),
            },
            {
                "name": "dnb-distbox-ds1",
                "gain": "-4.8dB",
                "pan": -0.14,
                "auto": {"drv": {"points": pts_list([(60, 0.38), (132, 0.80), (220, 0.46), (362, 0.84)])}},
                "patch": {
                    "extends": "eguitar-strat",
                    "fx": [{
                        "type": "distbox", "kind": "ds1",
                        "gain": {"value": 0.40, "mod": [{"src": "auto.drv", "amount": 0.46}]},
                        "tone": 0.64, "mid": 0.56, "tight": 0.58, "spread": 0.66, "mix": 0.90,
                    }],
                },
                "score": t_ds1.finish(),
            },
            {
                "name": "bridge-distbox-bd2",
                "gain": "-5.2dB",
                "pan": -0.24,
                "patch": {
                    "extends": "eguitar-tele",
                    "fx": ["distbox kind=bd2 gain=0.52 tone=0.62 mid=0.54 tight=0.56 spread=0.66 mix=0.88"],
                },
                "score": t_bd2.finish(),
            },
            {
                "name": "dnb-distbox-mt2",
                "gain": "-5.2dB",
                "pan": 0.20,
                "auto": {"tn": {"points": pts_list([(60, 0.42), (180, 0.78), (332, 0.54)])}},
                "patch": {
                    "extends": "eguitar-lespaul",
                    "fx": [{
                        "type": "distbox", "kind": "mt2",
                        "gain": 0.72,
                        "tone": {"value": 0.44, "mod": [{"src": "auto.tn", "amount": 0.38}]},
                        "mid": 0.42, "tight": 0.74, "spread": 0.68, "mix": 0.92,
                    }],
                },
                "score": t_mt2.finish(),
            },

            # --- 2. ALL 5 MODERNFM PATCHES ---
            {"name": "canopy-modernfm-digitone", "gain": "-5.4dB", "pan": 0.24, "patch": {"extends": "modernfm-digitone"}, "score": t_digitone.finish()},
            {"name": "dnb-modernfm-opsix", "gain": "-5.6dB", "pan": -0.24, "patch": {"extends": "modernfm-opsix"}, "score": t_opsix.finish()},
            {"name": "dnb-modernfm-monomachine", "gain": "-5.6dB", "pan": 0.18, "patch": {"extends": "modernfm-monomachine"}, "score": t_monomachine.finish()},
            {"name": "canopy-modernfm-op1", "gain": "-5.4dB", "pan": -0.18, "patch": {"extends": "modernfm-op1"}, "score": t_op1.finish()},
            {"name": "bridge-modernfm-medusa", "gain": "-5.2dB", "pan": 0.06, "patch": {"extends": "modernfm-medusa"}, "score": t_medusa.finish()},

            # --- 3. ALL 5 DRONESYNTH PATCHES ---
            {"name": "canopy-dronesynth-lyra8", "gain": "-5.8dB", "pan": -0.20, "patch": {"extends": "dronesynth-lyra8"}, "score": t_lyra8.finish()},
            {"name": "bridge-dronesynth-strega", "gain": "-5.8dB", "pan": 0.20, "patch": {"extends": "dronesynth-strega"}, "score": t_strega.finish()},
            {"name": "valley-dronesynth-solar42", "gain": "-5.8dB", "pan": 0.12, "patch": {"extends": "dronesynth-solar42"}, "score": t_solar42.finish()},
            {"name": "dnb-dronesynth-elmyra", "gain": "-6.0dB", "pan": -0.16, "patch": {"extends": "dronesynth-elmyra"}, "score": t_elmyra.finish()},
            {"name": "canopy-dronesynth-hydrasynth", "gain": "-6.2dB", "pan": -0.12, "patch": {"extends": "dronesynth-hydrasynth"}, "score": t_hydrasynth.finish()},

            # --- 4. ALL 5 INLINE ANDEAN WINDS ---
            {"name": "canopy-andean-siku", "gain": "-4.8dB", "pan": 0.16, "patch": {"synth": {"layers": [{"type": "andean", "andean": {"kind": "siku", "bamboo": 0.74, "hall": 0.48, "spread": 0.72, "breath": 0.48, "tara": 0.44, "vib": 0.46}}], "amp": "a=18ms d=180ms s=0.88 r=180ms"}}, "score": t_siku.finish()},
            {"name": "gallop-andean-tarka", "gain": "-5.0dB", "pan": -0.18, "patch": {"synth": {"layers": [{"type": "andean", "andean": {"kind": "tarka", "bamboo": 0.72, "hall": 0.44, "spread": 0.68, "breath": 0.44, "tara": 0.76, "vib": 0.40}}], "amp": "a=16ms d=180ms s=0.88 r=180ms"}}, "score": t_tarka.finish()},
            {"name": "canopy-andean-moxeno", "gain": "-4.6dB", "pan": 0.0, "patch": {"synth": {"layers": [{"type": "andean", "andean": {"kind": "moxeno", "bamboo": 0.78, "hall": 0.50, "spread": 0.52, "breath": 0.52, "tara": 0.48, "vib": 0.38}}], "amp": "a=24ms d=220ms s=0.88 r=220ms"}}, "score": t_moxeno.finish()},
            {"name": "dance-andean-pinkillo", "gain": "-6.0dB", "pan": 0.24, "patch": {"synth": {"layers": [{"type": "andean", "andean": {"kind": "pinkillo", "bamboo": 0.70, "hall": 0.46, "spread": 0.70, "breath": 0.46, "tara": 0.42, "vib": 0.48}}], "amp": "a=12ms d=160ms s=0.84 r=160ms"}}, "score": t_pinkillo.finish()},
            {"name": "bridge-andean-rondador", "gain": "-5.2dB", "pan": -0.12, "patch": {"synth": {"layers": [{"type": "andean", "andean": {"kind": "rondador", "bamboo": 0.74, "hall": 0.52, "spread": 0.74, "breath": 0.46, "tara": 0.68, "vib": 0.44}}], "amp": "a=22ms d=200ms s=0.88 r=220ms"}}, "score": t_rondador.finish()},

            # --- 5. FOUNDATION ---
            {"name": "canopy-bass-b15", "gain": "-2.6dB", "pan": 0.0, "patch": {"extends": "bassamp-b15"}, "score": t_bass.finish()},
            {"name": "canopy-kit-tr909", "gain": "-2.4dB", "pan": 0.0, "patch": {"extends": "drumbox-tr909"}, "score": t_kit.finish()},
        ],
        "master": {
            "gain": "0.0dB",
            "fx": [
                "gain gain=-3.0dB",
                "filter kind=hp cutoff=28Hz",
                "filter kind=lowshelf cutoff=280Hz gain=5.0dB",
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
    print(f"Wrote {OUT} ({len(text)} bytes, {B_END} beats, {len(song['tracks'])} tracks)")


if __name__ == "__main__":
    main()
