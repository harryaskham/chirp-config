#!/usr/bin/env python3
"""Generator for chirpers14-t7 v4 (live z111 pin 6a40a223):
C-Minor Dub Sound-System & Minimalist Glass-Phase — Drone Synths, Modern FM, Distortion Stompboxes & Andean Winds.

Keeps t7's unique 353-beat (213.07 s) Kingston Roots-Dub / South-London UK 2-Step (locked at exact
2:1 double-time 140 bpm from 70 bpm) / 11/8 Reich-Glass Minimalism / Db-Phrygian Dub-Fog world
while showcasing ALL 20 newly live z111 modes:
  - `dronesynth-*` x5 (`lyra8`, `strega`, `solar42`, `elmyra`, `hydrasynth`)
  - `modernfm-*` x5 (`digitone`, `opsix`, `monomachine`, `op1`, `medusa`)
  - All 5 inline `distbox` 1978-1995 distortion stompboxes (`ds1`, `guvnor`, `mt2`, `shredmaster`,
    `bd2`) with live `gain`/`tone` automation alongside Memory Man / DM-2 dub echoes
  - All 5 inline `andean` Altiplano bamboo & carved-wood winds (`siku`, `tarka`, `moxeno`,
    `pinkillo`, `rondador`)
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
    # 1. ALL 5 INLINE DISTBOX DISTORTION STOMPBOXES (guvnor, ds1, bd2, shredmaster, mt2)
    # ------------------------------------------------------------------
    t_guvnor = Lane()       # M1 & M6 dub skanks + Memory Man echo
    t_ds1 = Lane()          # M1 & M6 dub stabs + M2 & M5 2-step lead (live gain automation)
    t_shredmaster = Lane()  # M2 & M5 UK 2-step heavy chords
    t_bd2 = Lane()          # M3 11/8 counter chords & M4 hushed dub-fog
    t_mt2 = Lane()          # M2 & M5 tight scooped 2-step riff accents (live tone automation)

    for bar in range(12):
        b0 = M1 + bar * 4
        ch = cm_dub[(bar // 2) % 4]
        for off, dur, vel in [(0.5, 0.22, 0.78), (1.5, 0.22, 0.86), (1.75, 0.16, 0.62), (2.5, 0.22, 0.76), (3.5, 0.24, 0.88)]:
            t_guvnor.seek(b0 + off)
            t_guvnor.add(ch, dur, vel)
    for bar in range(10):
        b0 = M6 + bar * 4
        ch = cm_dub[(bar // 2) % 4]
        fade = 1.0 - max(0, bar - 5) * 0.14
        hits = [(0.5, 0.22, 0.78), (1.5, 0.22, 0.84), (2.5, 0.22, 0.74), (3.5, 0.24, 0.84)] if bar < 8 else [(1.5, 0.22, 0.60), (3.5, 0.22, 0.48)]
        for off, dur, vel in hits:
            t_guvnor.seek(b0 + off)
            t_guvnor.add(ch, dur, round(vel * fade, 2))

    for bar in range(0, 12, 2):
        t_ds1.seek(M1 + bar * 4 + 2.5)
        t_ds1.add(cm_dub[(bar // 2) % 4], 0.45, 0.80)
    lead_2step = [
        ("F4", 0.75, 0.86), ("Ab4", 0.75, 0.82), ("C5", 1.0, 0.88), ("D5", 0.5, 0.82), ("C5", 1.0, 0.84),
        ("Bb4", 0.75, 0.82), ("Ab4", 0.75, 0.78), ("G4", 1.5, 0.84), ("F4", 1.0, 0.80),
        ("C5", 0.75, 0.86), ("Eb5", 0.75, 0.88), ("D5", 1.0, 0.84), ("C5", 0.75, 0.80), ("Ab4", 0.75, 0.78),
        ("G4", 1.0, 0.82), ("Ab4", 1.0, 0.84), ("F4", 2.0, 0.86),
    ]
    for rep in range(4):
        t_ds1.seek(M2 + rep * 16 + 4.0)
        for p, d, v in lead_2step:
            if t_ds1.beat + d <= M2 + 71.5:
                t_ds1.add(p, d, v)
    for rep in range(4):
        t_ds1.seek(M5 + rep * 16 + 4.0)
        for p, d, v in lead_2step:
            if t_ds1.beat + d <= M5 + 71.5:
                t_ds1.add(p, d, v)
    for bar in range(0, 8, 2):
        t_ds1.seek(M6 + bar * 4 + 2.5)
        t_ds1.add(cm_dub[(bar // 2) % 4], 0.45, 0.74 - bar * 0.05)

    for start in (M2, M5):
        for bar in range(18):
            b0 = start + bar * 4
            ch = fd_ch[(bar // 2) % 4]
            for off, dur, vel in [(0.0, 0.35, 0.78), (0.75, 0.30, 0.66), (1.5, 0.40, 0.82), (2.75, 0.35, 0.74), (3.5, 0.30, 0.70)]:
                t_shredmaster.seek(b0 + off)
                t_shredmaster.add(ch, dur, vel)

    for bar in range(0, 14, 2):
        t_bd2.seek(M3 + bar * 5.5)
        t_bd2.add(["Ab3,C4,Eb4", "Bb3,D4,F4", "Eb3,G3,Bb3", "Ab3,C4,G4"][(bar // 2) % 4], 9.0, 0.52)
    for bar in range(0, 12, 2):
        t_bd2.seek(M4 + bar * 3 + 0.5)
        t_bd2.add(["Db3,F3,Ab3", "Cb3,Eb3,Gb3", "Bb2,Db3,F3"][(bar // 2) % 3], 4.6, 0.20)

    for start in (M2, M5):
        for bar in range(18):
            b0 = start + bar * 4
            r = ["F2,C3", "G2,D3", "Eb2,Bb2", "C2,G2"][(bar // 2) % 4]
            for off, v in [(0.0, 0.82), (2.0, 0.78)]:
                t_mt2.seek(b0 + off)
                t_mt2.add(r, 0.45, v)

    # ------------------------------------------------------------------
    # 2. ALL 5 MODERNFM PATCHES (digitone, opsix, monomachine, op1, medusa)
    # ------------------------------------------------------------------
    t_digitone = Lane()     # M3 11/8 Glass phase 3+3+3+2 & M4 hushed valley
    t_opsix = Lane()        # M2 & M5 2-step Altered-FM syncopations + M3 upper accent
    t_monomachine = Lane()  # M2 & M5 12-bit FM+ broken beat perc
    t_op1 = Lane()          # M1, M2, M5 & M6 playful dub/2-step tuned accents
    t_medusa = Lane()       # M1, M4 valley & M6 deep hybrid analog-FM bass-pad

    cell_a = ["Ab4", "C5", "Eb5", "G5", "Bb5", "G5", "Eb5", "C5", "D5", "Eb5", "C5"]
    for bar in range(14):
        b0 = M3 + bar * 5.5
        rot = bar % 11
        for k in range(11):
            p = cell_a[(k + rot) % 11]
            acc = 0.76 if k in (0, 3, 6, 9) else 0.58
            t_digitone.seek(b0 + k * 0.5)
            t_digitone.add(p, 0.42, acc)
    for bar in range(0, 12, 2):
        t_digitone.seek(M4 + bar * 3)
        t_digitone.add(["Db4,F4,Ab4", "Ebb4,Gb4,Bb4", "Cb4,Eb4,Gb4"][(bar // 2) % 3], 4.8, 0.22)

    for bar in range(18):
        b0 = M2 + bar * 4
        notes = ["F4", "Ab4", "C5", "D5"]
        for i, off in enumerate([0.0, 1.0, 2.0, 3.0]):
            t_opsix.seek(b0 + off)
            t_opsix.add(notes[(bar + i) % 4], 0.35, 0.70)
    for bar in range(2, 14, 2):
        b0 = M3 + bar * 5.5
        t_opsix.seek(b0)
        t_opsix.add(["Ab4", "C5", "D5", "Eb5"][bar % 4], 2.5, 0.52)
    for bar in range(18):
        b0 = M5 + bar * 4
        notes = ["F4", "Ab4", "C5", "D5"]
        for i, off in enumerate([0.0, 1.0, 2.0, 3.0]):
            t_opsix.seek(b0 + off)
            t_opsix.add(notes[(bar + i) % 4], 0.35, 0.70)

    for start in (M2, M5):
        for bar in range(18):
            b0 = start + bar * 4
            for off, p, v in [(1.0, "C4", 0.68), (2.0, "F4", 0.70), (3.0, "Ab4", 0.70)]:
                t_monomachine.seek(b0 + off)
                t_monomachine.add(p, 0.22, v)

    for bar in range(12):
        b0 = M1 + bar * 4
        t_op1.seek(b0)
        t_op1.add(["C4", "Ab3", "F3", "G3"][(bar // 2) % 4], 0.65, 0.68)
        t_op1.seek(b0 + 2.0)
        t_op1.add(["G4", "Eb4", "C4", "D4"][(bar // 2) % 4], 0.65, 0.70)
    for bar in range(18):
        b0 = M2 + bar * 4
        t_op1.seek(b0)
        t_op1.add(["F4", "G4", "Eb4", "C4"][(bar // 2) % 4], 0.55, 0.66)
        t_op1.seek(b0 + 2.0)
        t_op1.add(["C5", "D5", "Bb4", "G4"][(bar // 2) % 4], 0.55, 0.62)
    for bar in range(18):
        b0 = M5 + bar * 4
        t_op1.seek(b0)
        t_op1.add(["F4", "G4", "Eb4", "C4"][(bar // 2) % 4], 0.55, 0.66)
        t_op1.seek(b0 + 2.0)
        t_op1.add(["C5", "D5", "Bb4", "G4"][(bar // 2) % 4], 0.55, 0.62)
    for bar in range(9):
        b0 = M6 + bar * 4
        fade = 1.0 - max(0, bar - 4) * 0.14
        t_op1.seek(b0)
        t_op1.add(["C4", "Ab3", "F3", "G3"][(bar // 2) % 4], 0.65, round(0.66 * fade, 2))
        t_op1.seek(b0 + 2.0)
        t_op1.add(["G4", "Eb4", "C4", "D4"][(bar // 2) % 4], 0.65, round(0.64 * fade, 2))

    for bar in range(12):
        t_medusa.seek(M1 + bar * 4)
        t_medusa.add(["C2", "Ab1", "F1", "G1"][(bar // 2) % 4], 3.2, 0.64)
    for bar in range(0, 12, 2):
        t_medusa.seek(M4 + bar * 3)
        t_medusa.add(["Db2", "Cb2", "Bb1"][(bar // 2) % 3], 4.8, 0.20)
    for bar in range(9):
        t_medusa.seek(M6 + bar * 4)
        t_medusa.add(["C2", "Ab1", "F1", "G1"][(bar // 2) % 4], 3.0, 0.56 - max(0, bar - 4) * 0.08)

    # ------------------------------------------------------------------
    # 3. ALL 5 DRONESYNTH PATCHES (lyra8, strega, solar42, elmyra, hydrasynth)
    # ------------------------------------------------------------------
    t_lyra8 = Lane()       # M1 dub swell, M3 drone, M4 valley & M6 coda
    t_strega = Lane()      # M1 & M6 murky dub-fog echoes + M4 subterranean haze
    t_solar42 = Lane()     # M4 hushed Db-Phrygian sanctuary & M3 warm fifths
    t_elmyra = Lane()      # M2 & M5 2-step wavefold industrial undercurrent
    t_hydrasynth = Lane()  # M3 11/8 shimmering upper cloud & M4 valley

    for bar in range(0, 12, 4):
        t_lyra8.seek(M1 + bar * 4)
        t_lyra8.add(["C3,G3", "F3,C4", "G3,D4"][bar // 4], 14.0, 0.50)
    for bar in range(0, 14, 4):
        t_lyra8.seek(M3 + bar * 5.5)
        dur = min(20.0, M4 - (M3 + bar * 5.5) - 0.5)
        t_lyra8.add(["Ab3,Eb4", "Bb3,F4", "Eb3,Bb3", "Ab3,Eb4"][bar // 4], dur, 0.50)
    for bar in range(0, 12, 6):
        t_lyra8.seek(M4 + bar * 3)
        t_lyra8.add(["Db3,Ab3", "Cb3,Gb3"][bar // 6], 16.0, 0.20)
    for bar in range(0, 8, 4):
        t_lyra8.seek(M6 + bar * 4)
        t_lyra8.add(["C3,G3", "Ab2,Eb3"][bar // 4], 14.0, 0.44 - bar * 0.04)

    for bar in range(1, 12, 2):
        t_strega.seek(M1 + bar * 4 + 1.0)
        t_strega.add(["G3", "Eb3", "F3", "D3", "C3", "G3"][(bar // 2) % 6], 2.8, 0.54)
    for bar in range(1, 12, 3):
        t_strega.seek(M4 + bar * 3)
        t_strega.add(["Ab3", "Gb3", "F3", "Db3"][bar // 3], 6.5, 0.20)
    for bar in range(1, 9, 2):
        t_strega.seek(M6 + bar * 4 + 1.0)
        t_strega.add(["G3", "Eb3", "F3", "C3"][(bar // 2) % 4], 2.6, 0.48 - bar * 0.04)

    for bar in range(0, 14, 4):
        t_solar42.seek(M3 + bar * 5.5 + 1.0)
        dur = min(18.0, M4 - (M3 + bar * 5.5 + 1.0) - 0.5)
        t_solar42.add(["Ab4,C5", "Bb4,D5", "Eb4,G4", "Ab4,Eb5"][bar // 4], dur, 0.46)
    t_solar42.seek(M4)
    t_solar42.add("Db4,F4,Ab4", 33.0, 0.20)

    for start in (M2, M5):
        for bar in range(0, 18, 2):
            t_elmyra.seek(start + bar * 4)
            t_elmyra.add(["F3,Eb4", "G3,F4", "Eb3,D4", "C3,Bb3"][(bar // 2) % 4], 7.2, 0.54)

    for bar in range(0, 14, 2):
        t_hydrasynth.seek(M3 + bar * 5.5 + 2.0)
        t_hydrasynth.add(["Eb5,G5", "F5,Ab5", "G5,Bb5", "Ab5,C6", "G5,Bb5", "F5,Ab5", "Eb5,G5"][bar // 2], 3.0, 0.44)
    for bar in range(0, 12, 4):
        t_hydrasynth.seek(M4 + bar * 3 + 1.0)
        t_hydrasynth.add(["Ab4,Db5", "Gb4,Cb5", "F4,Bb4"][bar // 4], 9.5, 0.20)

    # ------------------------------------------------------------------
    # 4. ALL 5 INLINE ANDEAN WINDS (siku, tarka, moxeno, pinkillo, rondador)
    # ------------------------------------------------------------------
    t_siku = Lane()      # M2 & M5 2-step hook + M3 lyric
    t_tarka = Lane()     # M3 11/8 4+4+3 counter-phase pulse
    t_moxeno = Lane()    # M1, M4 & M6 cavernous roots-dub bamboo drone
    t_pinkillo = Lane()  # M1 & M6 dub echoes + M3 high sparkle
    t_rondador = Lane()  # M3 11/8 chordal panpipe + M4 hushed dub-fog

    cell_b = ["Eb4", "G4", "Ab4", "C5", "D5", "C5", "Ab4", "G4", "F4", "G4", "Ab4"]
    for bar in range(14):
        b0 = M3 + bar * 5.5
        for idx, k in enumerate([0, 2, 4, 6, 8, 10]):
            t_tarka.seek(b0 + k * 0.5)
            t_tarka.add(cell_b[(idx + bar) % 11], 0.85 if k < 10 else 0.42, 0.66 if k in (0, 4, 8) else 0.54)

    for bar in range(0, 18, 4):
        b0 = M2 + bar * 4
        if b0 + 7.5 <= M2 + 71.5:
            t_siku.seek(b0 + 2.0)
            for p, d, v in [("F4", 0.75, 0.72), ("Ab4", 0.75, 0.74), ("C5", 1.5, 0.78), ("Bb4", 1.0, 0.72), ("G4", 1.5, 0.70)]:
                t_siku.add(p, d, v)
    for bar in range(1, 14, 2):
        b0 = M3 + bar * 5.5
        t_siku.seek(b0 + 1.5)
        t_siku.add(["C5", "D5", "Eb5", "G5", "F5", "Eb5", "C5"][bar // 2], 3.5, 0.62)
    for bar in range(0, 18, 4):
        b0 = M5 + bar * 4
        if b0 + 7.5 <= M5 + 71.5:
            t_siku.seek(b0 + 2.0)
            for p, d, v in [("F4", 0.75, 0.72), ("Ab4", 0.75, 0.74), ("C5", 1.5, 0.78), ("Bb4", 1.0, 0.72), ("G4", 1.5, 0.70)]:
                t_siku.add(p, d, v)

    for bar in range(12):
        t_moxeno.seek(M1 + bar * 4)
        t_moxeno.add(["C2", "Ab2", "F2", "G2"][(bar // 2) % 4], 3.4, 0.66)
    for bar in range(0, 12, 2):
        t_moxeno.seek(M4 + bar * 3)
        t_moxeno.add(["Db2", "Cb2", "Bb2"][(bar // 2) % 3], 4.8, 0.22)
    for bar in range(9):
        t_moxeno.seek(M6 + bar * 4)
        t_moxeno.add(["C2", "Ab2", "F2", "G2"][(bar // 2) % 4], 3.0, 0.58 - max(0, bar - 4) * 0.08)

    for bar in range(1, 12, 2):
        t_pinkillo.seek(M1 + bar * 4 + 3.0)
        t_pinkillo.add(["G5", "Eb5", "C5", "D5", "F5", "G5"][(bar // 2) % 6], 0.80, 0.56)
    for bar in range(0, 14, 2):
        t_pinkillo.seek(M3 + bar * 5.5 + 3.5)
        t_pinkillo.add(["Eb5", "G5", "Ab5", "Bb5"][(bar // 2) % 4], 1.2, 0.54)
    for bar in range(1, 9, 2):
        t_pinkillo.seek(M6 + bar * 4 + 3.0)
        t_pinkillo.add(["G5", "Eb5", "C5", "G5"][(bar // 2) % 4], 0.80, 0.48 - bar * 0.04)

    for bar in range(0, 14, 2):
        t_rondador.seek(M3 + bar * 5.5 + 2.0)
        t_rondador.add(["Eb4", "F4", "G4", "Ab4", "G4", "F4", "Eb4"][bar // 2], 2.8, 0.58)
    for bar in range(1, 12, 3):
        t_rondador.seek(M4 + bar * 3)
        t_rondador.add(["Ab4", "Gb4", "F4", "Db4"][bar // 3], 6.5, 0.20)

    # ------------------------------------------------------------------
    # 5. SUB-BASS & DUB / 2-STEP DRUMS (SILENT IN M3 11/8 & M4 VALLEY!)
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
    for bar in range(18):
        b0 = M2 + bar * 4
        r = ["F1", "G1", "Eb1", "C1"][(bar // 2) % 4]
        t_sub.seek(b0)
        t_sub.add(r, 0.75, 0.92)
        t_sub.seek(b0 + 1.5)
        t_sub.add(r, 1.0, 0.88)
        t_sub.seek(b0 + 3.0)
        t_sub.add(r, 0.75, 0.84)
    for bar in range(18):
        b0 = M5 + bar * 4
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
            "title": "C-Minor Dub Sound-System & Minimalist Glass-Phase — Drone Synths, Modern FM, Distortion Stompboxes & Andean Winds",
            "artist": "chirpers",
            "album": "Demo Tape",
            "track": 7,
        },
        "about": (
            "Demo Tape t7 v4 (live z111 pin 6a40a223): keeps t7's unique 353-beat (213.07 s) "
            "Kingston Roots-Dub / South-London 140 bpm UK 2-Step / 11/8 Reich-Glass Minimalism / "
            "Db-Phrygian Dub-Fog world while re-voicing it with all 20 newly live z111 modes: "
            "dronesynth-* x5, modernfm-* x5, inline distbox x5 with live gain/tone automation & "
            "Memory Man / DM-2 dub echoes, and inline andean x5."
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
            # --- 1. DISTBOX x5 (INLINE WITH LIVE AUTOMATION + DUB ECHOES) ---
            {
                "name": "dub-skank-distbox-guvnor",
                "gain": "-4.8dB",
                "pan": -0.24,
                "patch": {
                    "extends": "eguitar-lespaul",
                    "fx": [
                        "distbox kind=guvnor gain=0.56 tone=0.58 mid=0.60 tight=0.52 spread=0.66 mix=0.88",
                        "echobox kind=memoryman time=0.46 feedback=0.44 mod_depth=0.48 tone=0.58 spread=0.74 mix=0.38",
                    ],
                },
                "score": t_guvnor.finish(),
            },
            {
                "name": "lead-distbox-ds1",
                "gain": "-4.6dB",
                "pan": 0.16,
                "auto": {"drv": {"points": pts_list([(48, 0.36), (84, 0.82), (233, 0.42), (272, 0.86)])}},
                "patch": {
                    "extends": "eguitar-strat",
                    "fx": [
                        {
                            "type": "distbox", "kind": "ds1",
                            "gain": {"value": 0.40, "mod": [{"src": "auto.drv", "amount": 0.46}]},
                            "tone": 0.64, "mid": 0.56, "tight": 0.58, "spread": 0.66, "mix": 0.90,
                        },
                        "echobox kind=dm2 time=0.34 feedback=0.36 mod_depth=0.18 tone=0.54 spread=0.62 mix=0.26",
                    ],
                },
                "score": t_ds1.finish(),
            },
            {
                "name": "twostep-distbox-shredmaster",
                "gain": "-5.2dB",
                "pan": 0.22,
                "patch": {
                    "extends": "eguitar-es335",
                    "fx": ["distbox kind=shredmaster gain=0.62 tone=0.56 mid=0.52 tight=0.50 spread=0.68 mix=0.88"],
                },
                "score": t_shredmaster.finish(),
            },
            {
                "name": "phase-distbox-bd2",
                "gain": "-5.4dB",
                "pan": -0.22,
                "patch": {
                    "extends": "eguitar-tele",
                    "fx": ["distbox kind=bd2 gain=0.48 tone=0.60 mid=0.54 tight=0.54 spread=0.66 mix=0.86"],
                },
                "score": t_bd2.finish(),
            },
            {
                "name": "twostep-distbox-mt2",
                "gain": "-5.0dB",
                "pan": -0.16,
                "auto": {"tn": {"points": pts_list([(48, 0.44), (96, 0.78), (233, 0.48), (288, 0.82)])}},
                "patch": {
                    "extends": "eguitar-lespaul",
                    "fx": [{
                        "type": "distbox", "kind": "mt2",
                        "gain": 0.70,
                        "tone": {"value": 0.44, "mod": [{"src": "auto.tn", "amount": 0.36}]},
                        "mid": 0.42, "tight": 0.74, "spread": 0.68, "mix": 0.90,
                    }],
                },
                "score": t_mt2.finish(),
            },

            # --- 2. MODERNFM x5 ---
            {"name": "phase-modernfm-digitone", "gain": "-5.2dB", "pan": 0.24, "patch": {"extends": "modernfm-digitone"}, "score": t_digitone.finish()},
            {"name": "twostep-modernfm-opsix", "gain": "-5.4dB", "pan": -0.24, "patch": {"extends": "modernfm-opsix"}, "score": t_opsix.finish()},
            {"name": "twostep-modernfm-monomachine", "gain": "-5.4dB", "pan": 0.18, "patch": {"extends": "modernfm-monomachine"}, "score": t_monomachine.finish()},
            {"name": "dub-modernfm-op1", "gain": "-5.2dB", "pan": -0.18, "patch": {"extends": "modernfm-op1"}, "score": t_op1.finish()},
            {"name": "dub-modernfm-medusa", "gain": "-5.0dB", "pan": 0.06, "patch": {"extends": "modernfm-medusa"}, "score": t_medusa.finish()},

            # --- 3. DRONESYNTH x5 ---
            {"name": "dub-dronesynth-lyra8", "gain": "-5.8dB", "pan": -0.20, "patch": {"extends": "dronesynth-lyra8"}, "score": t_lyra8.finish()},
            {"name": "dubfog-dronesynth-strega", "gain": "-5.8dB", "pan": 0.20, "patch": {"extends": "dronesynth-strega"}, "score": t_strega.finish()},
            {"name": "valley-dronesynth-solar42", "gain": "-5.8dB", "pan": 0.12, "patch": {"extends": "dronesynth-solar42"}, "score": t_solar42.finish()},
            {"name": "twostep-dronesynth-elmyra", "gain": "-5.8dB", "pan": -0.16, "patch": {"extends": "dronesynth-elmyra"}, "score": t_elmyra.finish()},
            {"name": "phase-dronesynth-hydrasynth", "gain": "-6.2dB", "pan": -0.12, "patch": {"extends": "dronesynth-hydrasynth"}, "score": t_hydrasynth.finish()},

            # --- 4. ANDEAN x5 (INLINE) ---
            {"name": "twostep-andean-siku", "gain": "-5.0dB", "pan": 0.16, "patch": {"synth": {"layers": [{"type": "andean", "andean": {"kind": "siku", "bamboo": 0.74, "hall": 0.48, "spread": 0.72, "breath": 0.48, "tara": 0.44, "vib": 0.46}}], "amp": "a=18ms d=180ms s=0.88 r=180ms"}}, "score": t_siku.finish()},
            {"name": "phase-andean-tarka", "gain": "-5.2dB", "pan": -0.18, "patch": {"synth": {"layers": [{"type": "andean", "andean": {"kind": "tarka", "bamboo": 0.72, "hall": 0.44, "spread": 0.68, "breath": 0.44, "tara": 0.76, "vib": 0.40}}], "amp": "a=16ms d=180ms s=0.88 r=180ms"}}, "score": t_tarka.finish()},
            {"name": "dub-andean-moxeno", "gain": "-4.6dB", "pan": 0.0, "patch": {"synth": {"layers": [{"type": "andean", "andean": {"kind": "moxeno", "bamboo": 0.78, "hall": 0.50, "spread": 0.52, "breath": 0.52, "tara": 0.48, "vib": 0.38}}], "amp": "a=24ms d=220ms s=0.88 r=220ms"}}, "score": t_moxeno.finish()},
            {"name": "dub-andean-pinkillo", "gain": "-6.0dB", "pan": 0.24, "patch": {"synth": {"layers": [{"type": "andean", "andean": {"kind": "pinkillo", "bamboo": 0.70, "hall": 0.46, "spread": 0.70, "breath": 0.46, "tara": 0.42, "vib": 0.48}}], "amp": "a=12ms d=160ms s=0.84 r=160ms"}, "fx": ["echobox kind=sde3000 time=0.40 feedback=0.40 mod_depth=0.20 tone=0.62 spread=0.72 mix=0.34"]}, "score": t_pinkillo.finish()},
            {"name": "valley-andean-rondador", "gain": "-5.2dB", "pan": -0.14, "patch": {"synth": {"layers": [{"type": "andean", "andean": {"kind": "rondador", "bamboo": 0.74, "hall": 0.52, "spread": 0.74, "breath": 0.46, "tara": 0.68, "vib": 0.44}}], "amp": "a=22ms d=200ms s=0.88 r=220ms"}}, "score": t_rondador.finish()},

            # --- 5. FOUNDATION ---
            {"name": "sub-bass-acoustic360", "gain": "-2.2dB", "pan": 0.0, "patch": {"extends": "bassamp-acoustic360"}, "score": t_sub.finish()},
            {"name": "dub-kit-tr808", "gain": "-2.4dB", "pan": 0.0, "patch": {"extends": "drumbox-tr808"}, "score": t_dubkit.finish()},
            {"name": "twostep-kit-tr909", "gain": "-2.4dB", "pan": 0.0, "patch": {"extends": "drumbox-tr909"}, "score": t_2stepkit.finish()},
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
    print(f"Wrote {OUT} ({len(text)} bytes, {END} beats, {len(song['tracks'])} tracks)")


if __name__ == "__main__":
    main()
