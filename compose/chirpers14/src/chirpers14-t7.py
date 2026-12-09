#!/usr/bin/env python3
"""Generator for chirpers14-t7 v3 (live z110 pin cfeff1e9):
C-Minor Dub Sound-System & Minimalist Glass-Phase — Synth Drums, Steppe Lute Phase Lattices & Rotary Dub Keys.

Keeps t7's unique 353-beat (216.76 s) Kingston Roots-Dub / South-London UK 2-Step / 11/8
Reich-Glass Minimalism / Db-Phrygian Dub-Fog world while showcasing ALL 15 newly live z110
modes (synthdrum-* x5 patches + inline steppe x5 + inline keyamp x5 with live automation)
alongside echobox/wahbox/drumbox:
  - M1 (0..48b, 70 bpm 4/4, C Minor): Kingston Roots-Dub (Leslie 122 live-rotor dub skanks +
    Memory Man echo, Wurlitzer 200A echo stabs, Borneo Sape dub echoes, SOMA Pulsar-23 sub-perc,
    Acoustic-360 sub, TR-808 one-drop).
  - M2 (48..120b, 140 bpm 4/4, F Dorian): South-London UK 2-Step / Broken-Beat (Leslie 147
    live-drive chops, Wurlitzer 200A/WH10 wah lead, Moog DFAM cross-FM broken bass, Elektron
    Machinedrum 12-bit IDM perc, DSI Tempest ghost accents, Chinese Yueqin syncopations, TR-909).
  - M3 (120..197b, 116 bpm 11/8, Ab Lydian): Drumless Reich/Glass Phase-Shifting Minimalism
    (interlocking 3+3+3+2 vs 4+4+3 Roland KC-550, Polytone Mini-Brute IV, Kazakh Dombra,
    Kyrgyz Komuz, Borneo Sape, Okinawan Sanshin, Clavia Nord Drum phase cells).
  - M4 (197..233b, 74 bpm 3/4, Db Phrygian): Whispered subterranean dub-fog valley.
  - M5 (233..305b, 140 bpm 4/4, F Dorian): Faithful UK 2-Step broken-beat return.
  - M6 (305..353b, 70 bpm 4/4, C Minor): Faithful Roots-Dub mixer drop-out coda decaying cleanly.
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
    # 1. ALL 5 INLINE KEYAMP KEYBOARD / ORGAN / JAZZ-BOX AMPLIFIERS
    # ------------------------------------------------------------------
    t_les122 = Lane()   # Philicorda -> keyamp leslie122 + memoryman (M1 & M6 dub skanks)
    t_wurli = Lane()    # Hohner -> keyamp wurli200 + dm2 (M1 & M6 dub stabs + M2 & M5 lead)
    t_les147 = Lane()   # Yamaha YC -> keyamp leslie147 (M2 & M5 UK 2-step chops)
    t_rkc = Lane()      # Nord Lead -> keyamp rolandkc (M3 11/8 Glass phase 3+3+3+2 & M4 valley)
    t_poly = Lane()     # Gibson L-5 -> keyamp polytone (M3 11/8 counter & M4 hushed dub-fog)

    for bar in range(12):
        b0 = M1 + bar * 4
        ch = cm_dub[(bar // 2) % 4]
        for off, dur, vel in [(0.5, 0.22, 0.78), (1.5, 0.22, 0.86), (1.75, 0.16, 0.62), (2.5, 0.22, 0.76), (3.5, 0.24, 0.88)]:
            t_les122.seek(b0 + off)
            t_les122.add(ch, dur, vel)
    for bar in range(10):
        b0 = M6 + bar * 4
        ch = cm_dub[(bar // 2) % 4]
        fade = 1.0 - max(0, bar - 5) * 0.14
        hits = [(0.5, 0.22, 0.78), (1.5, 0.22, 0.84), (2.5, 0.22, 0.74), (3.5, 0.24, 0.84)] if bar < 8 else [(1.5, 0.22, 0.60), (3.5, 0.22, 0.48)]
        for off, dur, vel in hits:
            t_les122.seek(b0 + off)
            t_les122.add(ch, dur, round(vel * fade, 2))

    # Chronological t_wurli: M1 dub stabs -> M2 2-step lead -> M5 2-step lead -> M6 dub stabs
    for bar in range(0, 12, 2):
        t_wurli.seek(M1 + bar * 4 + 2.5)
        t_wurli.add(cm_dub[(bar // 2) % 4], 0.45, 0.80)
    lead_2step = [
        ("F4", 0.75, 0.86), ("Ab4", 0.75, 0.82), ("C5", 1.0, 0.88), ("D5", 0.5, 0.82), ("C5", 1.0, 0.84),
        ("Bb4", 0.75, 0.82), ("Ab4", 0.75, 0.78), ("G4", 1.5, 0.84), ("F4", 1.0, 0.80),
        ("C5", 0.75, 0.86), ("Eb5", 0.75, 0.88), ("D5", 1.0, 0.84), ("C5", 0.75, 0.80), ("Ab4", 0.75, 0.78),
        ("G4", 1.0, 0.82), ("Ab4", 1.0, 0.84), ("F4", 2.0, 0.86),
    ]
    for rep in range(4):
        t_wurli.seek(M2 + rep * 16 + 4.0)
        for p, d, v in lead_2step:
            if t_wurli.beat + d <= M2 + 71.5:
                t_wurli.add(p, d, v)
    for rep in range(4):
        t_wurli.seek(M5 + rep * 16 + 4.0)
        for p, d, v in lead_2step:
            if t_wurli.beat + d <= M5 + 71.5:
                t_wurli.add(p, d, v)
    for bar in range(0, 8, 2):
        t_wurli.seek(M6 + bar * 4 + 2.5)
        t_wurli.add(cm_dub[(bar // 2) % 4], 0.45, 0.74 - bar * 0.05)

    for start in (M2, M5):
        for bar in range(18):
            b0 = start + bar * 4
            ch = fd_ch[(bar // 2) % 4]
            for off, dur, vel in [(0.0, 0.35, 0.80), (0.75, 0.30, 0.68), (1.5, 0.40, 0.84), (2.75, 0.35, 0.76), (3.5, 0.30, 0.72)]:
                t_les147.seek(b0 + off)
                t_les147.add(ch, dur, vel)

    cell_a = ["Ab4", "C5", "Eb5", "G5", "Bb5", "G5", "Eb5", "C5", "D5", "Eb5", "C5"]
    for bar in range(14):
        b0 = M3 + bar * 5.5
        rot = bar % 11
        for k in range(11):
            p = cell_a[(k + rot) % 11]
            acc = 0.76 if k in (0, 3, 6, 9) else 0.58
            t_rkc.seek(b0 + k * 0.5)
            t_rkc.add(p, 0.42, acc)
    for bar in range(0, 12, 2):
        t_rkc.seek(M4 + bar * 3)
        t_rkc.add(["Db4,F4,Ab4", "Ebb4,Gb4,Bb4", "Cb4,Eb4,Gb4"][(bar // 2) % 3], 4.8, 0.26)

    for bar in range(0, 14, 2):
        t_poly.seek(M3 + bar * 5.5)
        t_poly.add(["Ab3,C4,Eb4", "Bb3,D4,F4", "Eb3,G3,Bb3", "Ab3,C4,G4"][(bar // 2) % 4], 9.0, 0.54)
    for bar in range(0, 12, 2):
        t_poly.seek(M4 + bar * 3 + 0.5)
        t_poly.add(["Db3,F3,Ab3", "Cb3,Eb3,Gb3", "Bb2,Db3,F3"][(bar // 2) % 3], 4.6, 0.24)

    # ------------------------------------------------------------------
    # 2. ALL 5 INLINE STEPPE LUTES (dombra, komuz, sape, yueqin, sanshin)
    # ------------------------------------------------------------------
    t_dombra = Lane()   # M3 11/8 4+4+3 counter-phase gallop
    t_komuz = Lane()    # M2 & M5 2-step fretless hook + M3 lyric
    t_sape = Lane()     # M1 & M6 dub echoes + M3 drone + M4 hushed valley
    t_yueqin = Lane()   # M2 & M5 2-step syncopations + M3 upper accent
    t_sanshin = Lane()  # M1, M4 & M6 rhythmic membrane anchor + M3 lower phase

    cell_b = ["Eb4", "G4", "Ab4", "C5", "D5", "C5", "Ab4", "G4", "F4", "G4", "Ab4"]
    for bar in range(14):
        b0 = M3 + bar * 5.5
        for idx, k in enumerate([0, 2, 4, 6, 8, 10]):
            t_dombra.seek(b0 + k * 0.5)
            t_dombra.add(cell_b[(idx + bar) % 11], 0.85 if k < 10 else 0.42, 0.68 if k in (0, 4, 8) else 0.56)

    # Chronological t_komuz: M2 -> M3 -> M5
    for bar in range(0, 18, 4):
        b0 = M2 + bar * 4
        if b0 + 7.5 <= M2 + 71.5:
            t_komuz.seek(b0 + 2.0)
            for p, d, v in [("F4", 0.75, 0.72), ("Ab4", 0.75, 0.74), ("C5", 1.5, 0.78), ("Bb4", 1.0, 0.72), ("G4", 1.5, 0.70)]:
                t_komuz.add(p, d, v)
    for bar in range(1, 14, 2):
        b0 = M3 + bar * 5.5
        t_komuz.seek(b0 + 1.5)
        t_komuz.add(["C5", "D5", "Eb5", "G5", "F5", "Eb5", "C5"][bar // 2], 3.5, 0.64)
    for bar in range(0, 18, 4):
        b0 = M5 + bar * 4
        if b0 + 7.5 <= M5 + 71.5:
            t_komuz.seek(b0 + 2.0)
            for p, d, v in [("F4", 0.75, 0.72), ("Ab4", 0.75, 0.74), ("C5", 1.5, 0.78), ("Bb4", 1.0, 0.72), ("G4", 1.5, 0.70)]:
                t_komuz.add(p, d, v)

    # Chronological t_sape: M1 dub echoes -> M3 sustained drone -> M4 valley -> M6 dub echoes
    for bar in range(1, 12, 2):
        t_sape.seek(M1 + bar * 4 + 1.0)
        t_sape.add(["G4", "Eb4", "F4", "D4", "C4", "G4"][(bar // 2) % 6], 2.8, 0.66)
    for bar in range(0, 14, 4):
        t_sape.seek(M3 + bar * 5.5)
        dur = min(20.0, M4 - (M3 + bar * 5.5) - 0.5)
        t_sape.add(["Ab3", "Bb3", "Eb3", "Ab3"][bar // 4], dur, 0.54)
    for bar in range(1, 12, 3):
        t_sape.seek(M4 + bar * 3)
        t_sape.add(["Ab4", "Gb4", "F4", "Db4"][bar // 3], 6.5, 0.24)
    for bar in range(1, 9, 2):
        t_sape.seek(M6 + bar * 4 + 1.0)
        t_sape.add(["G4", "Eb4", "F4", "C4"][(bar // 2) % 4], 2.6, 0.56 - bar * 0.04)

    # Chronological t_yueqin: M2 -> M3 -> M5
    for bar in range(18):
        b0 = M2 + bar * 4
        notes = ["F4", "Ab4", "C5", "D5"]
        for i, off in enumerate([0.0, 1.0, 2.0, 3.0]):
            t_yueqin.seek(b0 + off)
            t_yueqin.add(notes[(bar + i) % 4], 0.35, 0.72)
    for bar in range(2, 14, 2):
        b0 = M3 + bar * 5.5
        t_yueqin.seek(b0)
        t_yueqin.add(["Ab4", "C5", "D5", "Eb5"][bar % 4], 2.5, 0.54)
    for bar in range(18):
        b0 = M5 + bar * 4
        notes = ["F4", "Ab4", "C5", "D5"]
        for i, off in enumerate([0.0, 1.0, 2.0, 3.0]):
            t_yueqin.seek(b0 + off)
            t_yueqin.add(notes[(bar + i) % 4], 0.35, 0.72)

    # Chronological t_sanshin: M1 -> M3 -> M4 -> M6
    for bar in range(12):
        t_sanshin.seek(M1 + bar * 4)
        t_sanshin.add(["C3", "Ab2", "F2", "G2"][(bar // 2) % 4], 3.2, 0.68)
    for bar in range(0, 14, 2):
        b0 = M3 + bar * 5.5
        t_sanshin.seek(b0 + 2.0)
        t_sanshin.add(["Eb4", "F4", "G4", "Ab4", "G4", "F4", "Eb4"][bar // 2], 2.8, 0.60)
    for bar in range(0, 12, 2):
        t_sanshin.seek(M4 + bar * 3)
        t_sanshin.add(["Db3", "Cb3", "Bb2"][(bar // 2) % 3], 4.8, 0.24)
    for bar in range(9):
        t_sanshin.seek(M6 + bar * 4)
        t_sanshin.add(["C3", "Ab2", "F2", "G2"][(bar // 2) % 4], 3.0, 0.60 - max(0, bar - 4) * 0.08)

    # ------------------------------------------------------------------
    # 3. ALL 5 SYNTHDRUM-* LIBRARY PATCHES (dfam, machinedrum, norddrum, tempest, pulsar23)
    # ------------------------------------------------------------------
    t_dfam = Lane()    # M2 & M5 UK 2-step broken analog bass-perc
    t_md = Lane()      # M2 & M5 12-bit IDM micro-snare/perc
    t_nord = Lane()    # M3 11/8 Glass phase tuned percussion
    t_temp = Lane()    # M1 & M6 dub accent tom + M2/M5 ghost beat
    t_puls = Lane()    # M1, M4 valley & M6 deep diode sub-perc

    for start in (M2, M5):
        for bar in range(18):
            b0 = start + bar * 4
            r = ["F2", "G2", "Eb2", "C2"][(bar // 2) % 4]
            for off, v in [(0.0, 0.88), (1.0, 0.72), (2.0, 0.84), (3.0, 0.76)]:
                t_dfam.seek(b0 + off)
                t_dfam.add(r, 0.40, v)

    for start in (M2, M5):
        for bar in range(18):
            b0 = start + bar * 4
            for off, p, v in [(1.0, "C4", 0.70), (2.0, "F4", 0.72), (3.0, "Ab4", 0.72)]:
                t_md.seek(b0 + off)
                t_md.add(p, 0.22, v)

    # Chronological t_nord: M1 dub tuned perc -> M2 2-step tuned accents -> M5 -> M6 dub coda
    for bar in range(12):
        b0 = M1 + bar * 4
        t_nord.seek(b0)
        t_nord.add(["C4", "Ab3", "F3", "G3"][(bar // 2) % 4], 0.65, 0.70)
        t_nord.seek(b0 + 2.0)
        t_nord.add(["G4", "Eb4", "C4", "D4"][(bar // 2) % 4], 0.65, 0.72)
    for bar in range(18):
        b0 = M2 + bar * 4
        t_nord.seek(b0)
        t_nord.add(["F4", "G4", "Eb4", "C4"][(bar // 2) % 4], 0.55, 0.68)
        t_nord.seek(b0 + 2.0)
        t_nord.add(["C5", "D5", "Bb4", "G4"][(bar // 2) % 4], 0.55, 0.64)
    for bar in range(18):
        b0 = M5 + bar * 4
        t_nord.seek(b0)
        t_nord.add(["F4", "G4", "Eb4", "C4"][(bar // 2) % 4], 0.55, 0.68)
        t_nord.seek(b0 + 2.0)
        t_nord.add(["C5", "D5", "Bb4", "G4"][(bar // 2) % 4], 0.55, 0.64)
    for bar in range(9):
        b0 = M6 + bar * 4
        fade = 1.0 - max(0, bar - 4) * 0.14
        t_nord.seek(b0)
        t_nord.add(["C4", "Ab3", "F3", "G3"][(bar // 2) % 4], 0.65, round(0.68 * fade, 2))
        t_nord.seek(b0 + 2.0)
        t_nord.add(["G4", "Eb4", "C4", "D4"][(bar // 2) % 4], 0.65, round(0.66 * fade, 2))

    # Chronological t_temp: M1 -> M2 -> M5 -> M6
    for bar in range(12):
        t_temp.seek(M1 + bar * 4 + 3.0)
        t_temp.add("G2", 0.45, 0.72)
    for bar in range(18):
        t_temp.seek(M2 + bar * 4 + 1.5)
        t_temp.add("C3", 0.35, 0.68)
    for bar in range(18):
        t_temp.seek(M5 + bar * 4 + 1.5)
        t_temp.add("C3", 0.35, 0.68)
    for bar in range(8):
        t_temp.seek(M6 + bar * 4 + 3.0)
        t_temp.add("G2", 0.45, 0.66 - max(0, bar - 4) * 0.10)

    # Chronological t_puls: M1 -> M4 -> M6
    for bar in range(12):
        t_puls.seek(M1 + bar * 4)
        t_puls.add(["C2", "Ab1", "F1", "G1"][(bar // 2) % 4], 1.2, 0.68)
    for bar in range(0, 12, 2):
        t_puls.seek(M4 + bar * 3)
        t_puls.add(["Db2", "Cb2", "Bb1"][(bar // 2) % 3], 1.4, 0.22)
    for bar in range(9):
        t_puls.seek(M6 + bar * 4)
        t_puls.add(["C2", "Ab1", "F1", "G1"][(bar // 2) % 4], 1.2, 0.60 - max(0, bar - 4) * 0.08)

    # ------------------------------------------------------------------
    # 4. SUB-BASS & DUB / 2-STEP DRUMS (SILENT IN M3 11/8 & M4 VALLEY!)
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
            "title": "C-Minor Dub Sound-System & Minimalist Glass-Phase — Synth Drums, Steppe Lute Phase Lattices & Rotary Dub Keys",
            "artist": "chirpers",
            "album": "Demo Tape",
            "track": 7,
        },
        "about": (
            "Demo Tape t7 v3 (live z110 pin cfeff1e9): keeps t7's unique 353-beat (213.07 s) "
            "Kingston Roots-Dub / South-London UK 2-Step / 11/8 Reich-Glass Minimalism / "
            "Db-Phrygian Dub-Fog world while re-voicing it with all 15 newly live z110 modes: "
            "synthdrum-* x5 (dfam with live fm_grit, machinedrum, norddrum, tempest, pulsar23), "
            "inline steppe x5 (dombra, komuz, sape, yueqin, sanshin), and inline keyamp x5 "
            "(leslie122 with live rotor motion, leslie147 with live drive, wurli200, polytone, rolandkc)."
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
            # --- 1. KEYAMP x5 ---
            {
                "name": "dub-skank-leslie122-memoryman",
                "gain": "-4.4dB",
                "pan": -0.24,
                "auto": {
                    "rot": {"points": pts_list([(0, 0.14), (36, 0.46), (305, 0.18), (344, 0.44)])},
                },
                "patch": {
                    "synth": {
                        "layers": [{"type": "comboorgan", "comboorgan": {"kind": "philicorda", "drawbar": 0.64, "vibrato": 0.14, "swell": 0.80, "perc": 0.36, "drive": 0.26, "spread": 0.32}}],
                        "amp": "a=4ms d=160ms s=0.84 r=140ms",
                    },
                    "fx": [
                        {
                            "type": "keyamp", "kind": "leslie122",
                            "drive": 0.44,
                            "motion": {"value": 0.14, "mod": [{"src": "auto.rot", "amount": 0.36}]},
                            "tone": 0.66, "cab": 0.84, "spread": 0.76, "mix": 0.94,
                        },
                        "echobox kind=memoryman time=0.46 feedback=0.44 mod_depth=0.48 tone=0.58 spread=0.74 mix=0.38",
                    ],
                },
                "score": t_les122.finish(),
            },
            {
                "name": "lead-wurli200-wh10",
                "gain": "-4.4dB",
                "pan": 0.16,
                "auto": {
                    "wah": {"points": pts_list([(48, 0.24), (84, 0.82), (118, 0.40), (233, 0.32), (272, 0.86)])},
                },
                "patch": {
                    "synth": {
                        "layers": [{"type": "electra", "electra": {"kind": "hohnert", "bark": 0.58, "tone": 0.72, "trem": 0.22, "decay": 0.66, "mech": 0.32, "spread": 0.30}}],
                        "amp": "a=2ms d=240ms s=0.72 r=180ms",
                    },
                    "fx": [
                        "keyamp kind=wurli200 drive=0.60 motion=0.24 tone=0.70 cab=0.84 spread=0.72 mix=0.94",
                        {
                            "type": "wahbox", "kind": "wh10",
                            "pedal": {"value": 0.24, "mod": [{"src": "auto.wah", "amount": 0.62}]},
                            "q": 0.56, "drive": 0.42, "range": 0.76, "spread": 0.62, "mix": 0.58,
                        },
                        "echobox kind=dm2 time=0.40 feedback=0.34 mod_depth=0.20 tone=0.60 spread=0.68 mix=0.28",
                    ],
                },
                "score": t_wurli.finish(),
            },
            {
                "name": "twostep-leslie147",
                "gain": "-4.6dB",
                "pan": -0.20,
                "auto": {
                    "drv": {"points": pts_list([(48, 0.38), (112, 0.84), (233, 0.44), (298, 0.86)])},
                },
                "patch": {
                    "synth": {
                        "layers": [{"type": "comboorgan", "comboorgan": {"kind": "yamahayc", "drawbar": 0.68, "vibrato": 0.18, "swell": 0.82, "perc": 0.42, "drive": 0.32, "spread": 0.32}}],
                        "amp": "a=4ms d=160ms s=0.84 r=140ms",
                    },
                    "fx": [{
                        "type": "keyamp", "kind": "leslie147",
                        "drive": {"value": 0.34, "mod": [{"src": "auto.drv", "amount": 0.54}]},
                        "motion": 0.28, "tone": 0.72, "cab": 0.82, "spread": 0.74, "mix": 0.94,
                    }],
                },
                "score": t_les147.finish(),
            },
            {
                "name": "glass-phase-rolandkc",
                "gain": "-4.6dB",
                "pan": -0.26,
                "patch": {
                    "synth": {
                        "layers": [{"type": "vasynth", "vasynth": {"kind": "nordlead", "cutoff": 0.72, "res": 0.34, "mod_amt": 0.36, "detune": 0.30, "drive": 0.24, "spread": 0.40}}],
                        "amp": "a=3ms d=180ms s=0.72 r=160ms",
                    },
                    "fx": ["keyamp kind=rolandkc drive=0.28 motion=0.28 tone=0.74 cab=0.78 spread=0.76 mix=0.92"],
                },
                "score": t_rkc.finish(),
            },
            {
                "name": "phase-valley-polytone",
                "gain": "-5.0dB",
                "pan": 0.16,
                "patch": {
                    "synth": {
                        "layers": [{"type": "archtop", "archtop": {"kind": "gibsonl5", "glide": 0.18, "tone": 0.54, "pick": 0.44, "chamber": 0.74, "sustain": 0.72, "spread": 0.28}}],
                        "amp": "a=4ms d=260ms s=0.74 r=220ms",
                    },
                    "fx": ["keyamp kind=polytone drive=0.30 motion=0.20 tone=0.44 cab=0.86 spread=0.68 mix=0.94"],
                },
                "score": t_poly.finish(),
            },

            # --- 2. STEPPE x5 ---
            {
                "name": "phase-steppe-dombra",
                "gain": "-4.8dB",
                "pan": 0.26,
                "patch": {
                    "synth": {
                        "layers": [{"type": "steppe", "steppe": {
                            "kind": "dombra", "body": 0.72, "sustain": 0.74, "spread": 0.72,
                            "strum": 0.56, "bright": 0.64, "drone": 0.54,
                        }}],
                        "amp": "a=24ms d=220ms s=0.80 r=200ms",
                    },
                },
                "score": t_dombra.finish(),
            },
            {
                "name": "steppe-komuz-hook",
                "gain": "-4.8dB",
                "pan": -0.22,
                "patch": {
                    "synth": {
                        "layers": [{"type": "steppe", "steppe": {
                            "kind": "komuz", "body": 0.74, "sustain": 0.76, "spread": 0.72,
                            "strum": 0.60, "bright": 0.66, "drone": 0.46,
                        }}],
                        "amp": "a=2ms d=220ms s=0.78 r=200ms",
                    },
                },
                "score": t_komuz.finish(),
            },
            {
                "name": "dub-steppe-sape-sde3000",
                "gain": "-4.8dB",
                "pan": 0.18,
                "patch": {
                    "synth": {
                        "layers": [{"type": "steppe", "steppe": {
                            "kind": "sape", "body": 0.78, "sustain": 0.88, "spread": 0.76,
                            "strum": 0.46, "bright": 0.58, "drone": 0.66,
                        }}],
                        "amp": "a=4ms d=260ms s=0.84 r=240ms",
                    },
                    "fx": ["echobox kind=sde3000 time=0.48 feedback=0.42 mod_depth=0.34 tone=0.56 spread=0.76 mix=0.32"],
                },
                "score": t_sape.finish(),
            },
            {
                "name": "steppe-yueqin-syncopation",
                "gain": "-5.0dB",
                "pan": 0.24,
                "patch": {
                    "synth": {
                        "layers": [{"type": "steppe", "steppe": {
                            "kind": "yueqin", "body": 0.68, "sustain": 0.62, "spread": 0.72,
                            "strum": 0.76, "bright": 0.78, "drone": 0.34,
                        }}],
                        "amp": "a=1ms d=160ms s=0.70 r=140ms",
                    },
                },
                "score": t_yueqin.finish(),
            },
            {
                "name": "dub-steppe-sanshin",
                "gain": "-4.6dB",
                "pan": -0.10,
                "patch": {
                    "synth": {
                        "layers": [{"type": "steppe", "steppe": {
                            "kind": "sanshin", "body": 0.76, "sustain": 0.74, "spread": 0.68,
                            "strum": 0.62, "bright": 0.64, "drone": 0.44,
                        }}],
                        "amp": "a=2ms d=200ms s=0.78 r=180ms",
                    },
                },
                "score": t_sanshin.finish(),
            },

            # --- 3. SYNTHDRUM-* x5 ---
            {
                "name": "twostep-synthdrum-dfam",
                "gain": "-6.2dB",
                "pan": -0.14,
                "auto": {
                    "grt": {"points": pts_list([(48, 0.34), (112, 0.88), (233, 0.38), (298, 0.86)])},
                },
                "patch": {
                    "extends": "synthdrum-dfam",
                    "synth": {
                        "layers": [{
                            "type": "synthdrum",
                            "synthdrum": {
                                "kind": "dfam", "pitch_env": 0.68,
                                "fm_grit": {"value": 0.30, "mod": [{"src": "auto.grt", "amount": 0.60}]},
                                "decay": 0.58, "snap": 0.64, "drive": 0.58, "spread": 0.68,
                            },
                        }],
                        "amp": "a=1ms d=220ms s=0.18 r=140ms",
                    },
                },
                "score": t_dfam.finish(),
            },
            {
                "name": "twostep-synthdrum-machinedrum",
                "gain": "-6.8dB",
                "pan": 0.20,
                "patch": {"extends": "synthdrum-machinedrum"},
                "score": t_md.finish(),
            },
            {
                "name": "phase-synthdrum-norddrum",
                "gain": "-6.0dB",
                "pan": -0.18,
                "patch": {"extends": "synthdrum-norddrum"},
                "score": t_nord.finish(),
            },
            {
                "name": "dub-synthdrum-tempest",
                "gain": "-4.8dB",
                "pan": 0.14,
                "patch": {"extends": "synthdrum-tempest"},
                "score": t_temp.finish(),
            },
            {
                "name": "dub-synthdrum-pulsar23",
                "gain": "-4.6dB",
                "pan": 0.06,
                "patch": {"extends": "synthdrum-pulsar23"},
                "score": t_puls.finish(),
            },

            # --- 4. SUB-BASS & DUB / 2-STEP DRUMS ---
            {
                "name": "sub-ac360",
                "gain": "-2.0dB",
                "pan": 0.0,
                "patch": {
                    "extends": "bassamp-acoustic360",
                    "fx": [
                        "bassamp kind=acoustic360 drive=0.38 tone=0.44 punch=0.64 cab=0.86 spread=0.14 mix=0.94",
                    ],
                },
                "score": t_sub.finish(),
            },
            {
                "name": "dub-onedrop-tr808",
                "gain": "-2.0dB",
                "pan": 0.0,
                "patch": {"extends": "drumbox-tr808"},
                "score": t_dubkit.finish(),
            },
            {
                "name": "twostep-garage-tr909",
                "gain": "-2.2dB",
                "pan": 0.0,
                "patch": {"extends": "drumbox-tr909"},
                "score": t_2stepkit.finish(),
            },
        ],
        "master": {
            "gain": "0.0dB",
            "fx": [
                "gain gain=-2.6dB",
                "filter kind=hp cutoff=28Hz",
                "filter kind=lowshelf cutoff=280Hz gain=5.4dB",
                "filter kind=peak cutoff=2600Hz q=0.65 gain=-3.2dB",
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
