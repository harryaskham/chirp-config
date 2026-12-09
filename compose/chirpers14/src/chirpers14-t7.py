#!/usr/bin/env python3
"""Generator for chirpers14-t7 v5 (live z112 pin 01b223ec):
C-Minor Dub Sound-System & Minimalist Glass-Phase — Ancient Horns, Soviet Synths, Island Resonators & Speaker Cabs.

Keeps t7's unique 353-beat (213.07 s) Kingston Roots-Dub / South-London UK 2-Step (locked at exact
2:1 double-time 140 bpm from 70 bpm) / 11/8 Reich-Glass Minimalism / Db-Phrygian Dub-Fog world
while showcasing ALL 25 newly live z112 modes:
  - `worldbrass-*` x5 (`shofar`, `conch`, `carnyx`, `ophicleide`, `lur`)
  - All 5 inline `cabsim` speaker cabinets (`greenback412`, `recto412`, `blue212`, `jensen112`,
    `ampeg810`) with live `mic_pos`/`cone_drive` automation alongside Memory Man / DM-2 / SDE-3000 dub echoes
  - All 5 inline `eastbloc` Soviet analog synths (`polivoks`, `aelita`, `ritm2`, `altair`, `yunost`)
  - All 5 inline `archipelago` island instruments (`sasando`, `kacapi`, `hasapi`, `trung`, `gambang`)
  - All 5 inline `panbox` rhythmic stereo panners & slicers (`pn2`, `sl20`, `seektrem`,
    `hummingbird`, `wobulator`)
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
    # 1. CABSIM x4 + PANBOX x4 ON DUB & 2-STEP GUITARS (ampeg810 on sub, wobulator on yunost)
    # ------------------------------------------------------------------
    t_jensen = Lane()     # M1 & M6 dub skanks + Memory Man echo + Jensen 1x12 + Seek-Trem
    t_greenback = Lane()  # M1 & M6 dub stabs + M2 & M5 2-step lead (Greenback 4x12 live mic_pos + PN-2 + DM-2)
    t_recto = Lane()      # M2 & M5 heavy UK 2-step chords (Recto 4x12 live cone_drive + Hummingbird)
    t_blue212 = Lane()    # M3 11/8 counter chords & M4 hushed dub-fog (Vox Blue 2x12 + SL-20 slicer)

    for bar in range(12):
        b0 = M1 + bar * 4
        ch = cm_dub[(bar // 2) % 4]
        for off, dur, vel in [(0.5, 0.22, 0.78), (1.5, 0.22, 0.86), (1.75, 0.16, 0.62), (2.5, 0.22, 0.76), (3.5, 0.24, 0.88)]:
            t_jensen.seek(b0 + off)
            t_jensen.add(ch, dur, vel)
    for bar in range(10):
        b0 = M6 + bar * 4
        ch = cm_dub[(bar // 2) % 4]
        fade = 1.0 - max(0, bar - 5) * 0.14
        hits = [(0.5, 0.22, 0.78), (1.5, 0.22, 0.84), (2.5, 0.22, 0.74), (3.5, 0.24, 0.84)] if bar < 8 else [(1.5, 0.22, 0.60), (3.5, 0.22, 0.48)]
        for off, dur, vel in hits:
            t_jensen.seek(b0 + off)
            t_jensen.add(ch, dur, round(vel * fade, 2))

    for bar in range(0, 12, 2):
        t_greenback.seek(M1 + bar * 4 + 2.5)
        t_greenback.add(cm_dub[(bar // 2) % 4], 0.45, 0.80)
    lead_2step = [
        ("F4", 0.75, 0.86), ("Ab4", 0.75, 0.82), ("C5", 1.0, 0.88), ("D5", 0.5, 0.82), ("C5", 1.0, 0.84),
        ("Bb4", 0.75, 0.82), ("Ab4", 0.75, 0.78), ("G4", 1.5, 0.84), ("F4", 1.0, 0.80),
        ("C5", 0.75, 0.86), ("Eb5", 0.75, 0.88), ("D5", 1.0, 0.84), ("C5", 0.75, 0.80), ("Ab4", 0.75, 0.78),
        ("G4", 1.0, 0.82), ("Ab4", 1.0, 0.84), ("F4", 2.0, 0.86),
    ]
    for rep in range(4):
        t_greenback.seek(M2 + rep * 16 + 4.0)
        for p, d, v in lead_2step:
            if t_greenback.beat + d <= M2 + 71.5:
                t_greenback.add(p, d, v)
    for rep in range(4):
        t_greenback.seek(M5 + rep * 16 + 4.0)
        for p, d, v in lead_2step:
            if t_greenback.beat + d <= M5 + 71.5:
                t_greenback.add(p, d, v)
    for bar in range(0, 8, 2):
        t_greenback.seek(M6 + bar * 4 + 2.5)
        t_greenback.add(cm_dub[(bar // 2) % 4], 0.45, 0.74 - bar * 0.05)

    for start in (M2, M5):
        for bar in range(18):
            b0 = start + bar * 4
            ch = fd_ch[(bar // 2) % 4]
            for off, dur, vel in [(0.0, 0.35, 0.78), (0.75, 0.30, 0.66), (1.5, 0.40, 0.82), (2.75, 0.35, 0.74), (3.5, 0.30, 0.70)]:
                t_recto.seek(b0 + off)
                t_recto.add(ch, dur, vel)

    for bar in range(0, 14, 2):
        t_blue212.seek(M3 + bar * 5.5)
        t_blue212.add(["Ab3,C4,Eb4", "Bb3,D4,F4", "Eb3,G3,Bb3", "Ab3,C4,G4"][(bar // 2) % 4], 9.0, 0.52)
    for bar in range(0, 12, 2):
        t_blue212.seek(M4 + bar * 3 + 0.5)
        t_blue212.add(["Db3,F3,Ab3", "Cb3,Eb3,Gb3", "Bb2,Db3,F3"][(bar // 2) % 3], 4.6, 0.20)

    # ------------------------------------------------------------------
    # 2. ALL 5 WORLDBRASS PATCHES (shofar, conch, carnyx, ophicleide, lur)
    # ------------------------------------------------------------------
    t_shofar = Lane()      # M2 & M5 2-step ceremonial brass hook + M3 lyric
    t_carnyx = Lane()      # M3 11/8 4+4+3 counter-phase war-horn pulse
    t_ophicleide = Lane()  # M1, M4 & M6 cavernous roots-dub keyed bass horn
    t_conch = Lane()       # M1, M4 dub-fog & M6 oceanic shell horn + SDE-3000 echo
    t_lur = Lane()         # M1, M3, M4 & M6 Nordic bronze dub-chord swell

    for bar in range(0, 18, 4):
        b0 = M2 + bar * 4
        if b0 + 7.5 <= M2 + 71.5:
            t_shofar.seek(b0 + 2.0)
            for p, d, v in [("F4", 0.75, 0.72), ("Ab4", 0.75, 0.74), ("C5", 1.5, 0.78), ("Bb4", 1.0, 0.72), ("G4", 1.5, 0.70)]:
                t_shofar.add(p, d, v)
    for bar in range(1, 14, 2):
        b0 = M3 + bar * 5.5
        t_shofar.seek(b0 + 1.5)
        t_shofar.add(["C5", "D5", "Eb5", "G5", "F5", "Eb5", "C5"][bar // 2], 3.5, 0.62)
    for bar in range(0, 18, 4):
        b0 = M5 + bar * 4
        if b0 + 7.5 <= M5 + 71.5:
            t_shofar.seek(b0 + 2.0)
            for p, d, v in [("F4", 0.75, 0.72), ("Ab4", 0.75, 0.74), ("C5", 1.5, 0.78), ("Bb4", 1.0, 0.72), ("G4", 1.5, 0.70)]:
                t_shofar.add(p, d, v)

    cell_b = ["Eb3", "G3", "Ab3", "C4", "D4", "C4", "Ab3", "G3", "F3", "G3", "Ab3"]
    for bar in range(14):
        b0 = M3 + bar * 5.5
        for idx, k in enumerate([0, 2, 4, 6, 8, 10]):
            t_carnyx.seek(b0 + k * 0.5)
            t_carnyx.add(cell_b[(idx + bar) % 11], 0.85 if k < 10 else 0.42, 0.66 if k in (0, 4, 8) else 0.54)

    for bar in range(12):
        t_ophicleide.seek(M1 + bar * 4)
        t_ophicleide.add(["C2", "Ab2", "F2", "G2"][(bar // 2) % 4], 3.4, 0.68)
    for bar in range(0, 12, 2):
        t_ophicleide.seek(M4 + bar * 3)
        t_ophicleide.add(["Db2", "Cb2", "Bb2"][(bar // 2) % 3], 4.8, 0.22)
    for bar in range(9):
        t_ophicleide.seek(M6 + bar * 4)
        t_ophicleide.add(["C2", "Ab2", "F2", "G2"][(bar // 2) % 4], 3.0, 0.58 - max(0, bar - 4) * 0.08)

    for bar in range(1, 12, 2):
        t_conch.seek(M1 + bar * 4 + 3.0)
        t_conch.add(["G4", "Eb4", "C4", "D4", "F4", "G4"][(bar // 2) % 6], 0.90, 0.58)
    for bar in range(0, 14, 2):
        t_conch.seek(M3 + bar * 5.5 + 2.0)
        t_conch.add(["Eb4", "F4", "G4", "Ab4", "G4", "F4", "Eb4"][bar // 2], 2.8, 0.58)
    for bar in range(1, 12, 3):
        t_conch.seek(M4 + bar * 3)
        t_conch.add(["Ab3", "Gb3", "F3", "Db3"][bar // 3], 6.5, 0.20)
    for bar in range(1, 9, 2):
        t_conch.seek(M6 + bar * 4 + 3.0)
        t_conch.add(["G4", "Eb4", "C4", "G4"][(bar // 2) % 4], 0.90, 0.50 - bar * 0.04)

    for bar in range(0, 12, 4):
        t_lur.seek(M1 + bar * 4)
        t_lur.add(["C3,G3", "F3,C4", "G3,D4"][bar // 4], 14.0, 0.50)
    for bar in range(0, 14, 4):
        t_lur.seek(M3 + bar * 5.5)
        dur = min(20.0, M4 - (M3 + bar * 5.5) - 0.5)
        t_lur.add(["Ab3,Eb4", "Bb3,F4", "Eb3,Bb3", "Ab3,Eb4"][bar // 4], dur, 0.50)
    for bar in range(0, 12, 6):
        t_lur.seek(M4 + bar * 3)
        t_lur.add(["Db3,Ab3", "Cb3,Gb3"][bar // 6], 16.0, 0.20)
    for bar in range(0, 8, 4):
        t_lur.seek(M6 + bar * 4)
        t_lur.add(["C3,G3", "Ab2,Eb3"][bar // 4], 14.0, 0.44 - bar * 0.04)

    # ------------------------------------------------------------------
    # 3. ALL 5 INLINE EASTBLOC SOVIET SYNTHS (polivoks, aelita, ritm2, altair, yunost)
    # ------------------------------------------------------------------
    t_polivoks = Lane()  # M2 & M5 2-step op-amp snarl undercurrent (live cutoff)
    t_aelita = Lane()    # M2 & M5 2-step broken-beat 3-VCO brass stabs
    t_ritm2 = Lane()     # M1, M4 valley & M6 deep Soviet analog bass-pad
    t_altair = Lane()    # M3 11/8 & M4 hushed Db-Phrygian sanctuary prog-synth pad
    t_yunost = Lane()    # M3 11/8 upper cosmic cloud & M4 valley + Wobulator

    for start in (M2, M5):
        for bar in range(0, 18, 2):
            t_polivoks.seek(start + bar * 4)
            t_polivoks.add(["F3,Eb4", "G3,F4", "Eb3,D4", "C3,Bb3"][(bar // 2) % 4], 7.2, 0.54)

    for start in (M2, M5):
        for bar in range(18):
            b0 = start + bar * 4
            for off, p, v in [(1.0, "C4", 0.68), (2.0, "F4", 0.70), (3.0, "Ab4", 0.70)]:
                t_aelita.seek(b0 + off)
                t_aelita.add(p, 0.26, v)

    for bar in range(12):
        t_ritm2.seek(M1 + bar * 4)
        t_ritm2.add(["C2", "Ab1", "F1", "G1"][(bar // 2) % 4], 3.2, 0.64)
    for bar in range(0, 12, 2):
        t_ritm2.seek(M4 + bar * 3)
        t_ritm2.add(["Db2", "Cb2", "Bb1"][(bar // 2) % 3], 4.8, 0.20)
    for bar in range(9):
        t_ritm2.seek(M6 + bar * 4)
        t_ritm2.add(["C2", "Ab1", "F1", "G1"][(bar // 2) % 4], 3.0, 0.56 - max(0, bar - 4) * 0.08)

    for bar in range(0, 14, 4):
        t_altair.seek(M3 + bar * 5.5 + 1.0)
        dur = min(18.0, M4 - (M3 + bar * 5.5 + 1.0) - 0.5)
        t_altair.add(["Ab4,C5", "Bb4,D5", "Eb4,G4", "Ab4,Eb5"][bar // 4], dur, 0.46)
    t_altair.seek(M4)
    t_altair.add("Db4,F4,Ab4", 33.0, 0.20)

    for bar in range(0, 14, 2):
        t_yunost.seek(M3 + bar * 5.5 + 2.0)
        t_yunost.add(["Eb5,G5", "F5,Ab5", "G5,Bb5", "Ab5,C6", "G5,Bb5", "F5,Ab5", "Eb5,G5"][bar // 2], 3.0, 0.44)
    for bar in range(0, 12, 4):
        t_yunost.seek(M4 + bar * 3 + 1.0)
        t_yunost.add(["Ab4,Db5", "Gb4,Cb5", "F4,Bb4"][bar // 4], 9.5, 0.20)

    # ------------------------------------------------------------------
    # 4. ALL 5 INLINE ARCHIPELAGO ISLAND INSTRUMENTS (sasando, kacapi, hasapi, trung, gambang)
    # ------------------------------------------------------------------
    t_sasando = Lane()  # M3 11/8 Glass phase 3+3+3+2 & M4 hushed valley
    t_kacapi = Lane()   # M1, M4 dub-fog & M6 echoes
    t_hasapi = Lane()   # M2 & M5 2-step syncopations + M3 upper accent
    t_trung = Lane()    # M1, M2, M5 & M6 bright bamboo dub/2-step tuned accents
    t_gambang = Lane()  # M2 & M5 2-step teak-wood xylophone offbeat groove

    cell_a = ["Ab4", "C5", "Eb5", "G5", "Bb5", "G5", "Eb5", "C5", "D5", "Eb5", "C5"]
    for bar in range(14):
        b0 = M3 + bar * 5.5
        rot = bar % 11
        for k in range(11):
            p = cell_a[(k + rot) % 11]
            acc = 0.76 if k in (0, 3, 6, 9) else 0.58
            t_sasando.seek(b0 + k * 0.5)
            t_sasando.add(p, 0.42, acc)
    for bar in range(0, 12, 2):
        t_sasando.seek(M4 + bar * 3)
        t_sasando.add(["Db4,F4,Ab4", "Ebb4,Gb4,Bb4", "Cb4,Eb4,Gb4"][(bar // 2) % 3], 4.8, 0.22)

    for bar in range(1, 12, 2):
        t_kacapi.seek(M1 + bar * 4 + 1.0)
        t_kacapi.add(["G3", "Eb3", "F3", "D3", "C3", "G3"][(bar // 2) % 6], 2.8, 0.54)
    for bar in range(1, 12, 3):
        t_kacapi.seek(M4 + bar * 3)
        t_kacapi.add(["Ab3", "Gb3", "F3", "Db3"][bar // 3], 6.5, 0.20)
    for bar in range(1, 9, 2):
        t_kacapi.seek(M6 + bar * 4 + 1.0)
        t_kacapi.add(["G3", "Eb3", "F3", "C3"][(bar // 2) % 4], 2.6, 0.48 - bar * 0.04)

    for bar in range(18):
        b0 = M2 + bar * 4
        notes = ["F4", "Ab4", "C5", "D5"]
        for i, off in enumerate([0.0, 1.0, 2.0, 3.0]):
            t_hasapi.seek(b0 + off)
            t_hasapi.add(notes[(bar + i) % 4], 0.35, 0.70)
    for bar in range(2, 14, 2):
        b0 = M3 + bar * 5.5
        t_hasapi.seek(b0)
        t_hasapi.add(["Ab4", "C5", "D5", "Eb5"][bar % 4], 2.5, 0.52)
    for bar in range(18):
        b0 = M5 + bar * 4
        notes = ["F4", "Ab4", "C5", "D5"]
        for i, off in enumerate([0.0, 1.0, 2.0, 3.0]):
            t_hasapi.seek(b0 + off)
            t_hasapi.add(notes[(bar + i) % 4], 0.35, 0.70)

    for bar in range(12):
        b0 = M1 + bar * 4
        t_trung.seek(b0)
        t_trung.add(["C4", "Ab3", "F3", "G3"][(bar // 2) % 4], 0.65, 0.68)
        t_trung.seek(b0 + 2.0)
        t_trung.add(["G4", "Eb4", "C4", "D4"][(bar // 2) % 4], 0.65, 0.70)
    for start in (M2, M5):
        for bar in range(18):
            b0 = start + bar * 4
            t_trung.seek(b0)
            t_trung.add(["F4", "G4", "Eb4", "C4"][(bar // 2) % 4], 0.55, 0.66)
            t_trung.seek(b0 + 2.0)
            t_trung.add(["C5", "D5", "Bb4", "G4"][(bar // 2) % 4], 0.55, 0.62)
    for bar in range(9):
        b0 = M6 + bar * 4
        fade = 1.0 - max(0, bar - 4) * 0.14
        t_trung.seek(b0)
        t_trung.add(["C4", "Ab3", "F3", "G3"][(bar // 2) % 4], 0.65, round(0.66 * fade, 2))
        t_trung.seek(b0 + 2.0)
        t_trung.add(["G4", "Eb4", "C4", "D4"][(bar // 2) % 4], 0.65, round(0.64 * fade, 2))

    for start in (M2, M5):
        for bar in range(18):
            b0 = start + bar * 4
            for off, p in [(0.5, "C5"), (1.75, "Ab4"), (2.5, "F4"), (3.25, "Eb5")]:
                t_gambang.seek(b0 + off)
                t_gambang.add(p, 0.30, 0.66)

    # ------------------------------------------------------------------
    # 5. SUB-BASS (5TH CABSIM AMPEG810) & DUB / 2-STEP DRUMS (SILENT IN M3 & M4!)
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
            "title": "C-Minor Dub Sound-System & Minimalist Glass-Phase — Ancient Horns, Soviet Synths, Island Resonators & Speaker Cabs",
            "artist": "chirpers",
            "album": "Demo Tape",
            "track": 7,
        },
        "about": (
            "Demo Tape t7 v5 (live z112 pin 01b223ec): keeps t7's unique 353-beat (213.07 s) "
            "Kingston Roots-Dub / South-London 140 bpm UK 2-Step / 11/8 Reich-Glass Minimalism / "
            "Db-Phrygian Dub-Fog world while showcasing all 25 newly live z112 modes: worldbrass-* x5, "
            "cabsim x5 with live mic_pos/cone_drive automation & Memory Man / DM-2 / SDE-3000 dub "
            "echoes, eastbloc x5 with live cutoff automation, archipelago x5, and panbox x5."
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
            # --- 1. CABSIM x4 + PANBOX x4 + DUB ECHOES ---
            {
                "name": "dub-skank-jensen112-seektrem",
                "gain": "-4.8dB",
                "pan": -0.24,
                "patch": {
                    "extends": "eguitar-lespaul",
                    "fx": [
                        "cabsim kind=jensen112 mic_pos=0.60 cone_drive=0.44 air=0.48 res=0.60 spread=0.68 mix=0.92",
                        "panbox kind=seektrem rate=0.46 depth=0.62 tone=0.62 shape=0.56 spread=0.76 mix=0.70",
                        "echobox kind=memoryman time=0.46 feedback=0.44 mod_depth=0.48 tone=0.58 spread=0.74 mix=0.38",
                    ],
                },
                "score": t_jensen.finish(),
            },
            {
                "name": "lead-greenback412-pn2",
                "gain": "-4.6dB",
                "pan": 0.16,
                "auto": {"mic": {"points": pts_list([(48, 0.30), (84, 0.86), (233, 0.40), (272, 0.90)])}},
                "patch": {
                    "extends": "eguitar-strat",
                    "fx": [
                        {
                            "type": "cabsim", "kind": "greenback412",
                            "mic_pos": {"value": 0.34, "mod": [{"src": "auto.mic", "amount": 0.56}]},
                            "cone_drive": 0.54, "air": 0.44, "res": 0.64, "spread": 0.70, "mix": 0.92,
                        },
                        "panbox kind=pn2 rate=0.44 depth=0.64 tone=0.66 shape=0.52 spread=0.78 mix=0.72",
                        "echobox kind=dm2 time=0.34 feedback=0.36 mod_depth=0.18 tone=0.54 spread=0.62 mix=0.26",
                    ],
                },
                "score": t_greenback.finish(),
            },
            {
                "name": "twostep-recto412-hummingbird",
                "gain": "-5.2dB",
                "pan": 0.22,
                "auto": {"drv": {"points": pts_list([(48, 0.36), (96, 0.84), (233, 0.44), (288, 0.86)])}},
                "patch": {
                    "extends": "eguitar-es335",
                    "fx": [
                        {
                            "type": "cabsim", "kind": "recto412",
                            "mic_pos": 0.68,
                            "cone_drive": {"value": 0.36, "mod": [{"src": "auto.drv", "amount": 0.50}]},
                            "air": 0.38, "res": 0.66, "spread": 0.72, "mix": 0.92,
                        },
                        "panbox kind=hummingbird rate=0.48 depth=0.60 tone=0.64 shape=0.64 spread=0.74 mix=0.66",
                    ],
                },
                "score": t_recto.finish(),
            },
            {
                "name": "phase-blue212-sl20",
                "gain": "-5.4dB",
                "pan": -0.22,
                "patch": {
                    "extends": "eguitar-tele",
                    "fx": [
                        "cabsim kind=blue212 mic_pos=0.70 cone_drive=0.44 air=0.46 res=0.62 spread=0.70 mix=0.92",
                        "panbox kind=sl20 rate=0.52 depth=0.68 tone=0.68 shape=0.66 spread=0.80 mix=0.72",
                    ],
                },
                "score": t_blue212.finish(),
            },

            # --- 2. WORLDBRASS x5 ---
            {"name": "twostep-worldbrass-shofar", "gain": "-5.0dB", "pan": 0.16, "patch": {"extends": "worldbrass-shofar"}, "score": t_shofar.finish()},
            {"name": "phase-worldbrass-carnyx", "gain": "-5.2dB", "pan": -0.18, "patch": {"extends": "worldbrass-carnyx"}, "score": t_carnyx.finish()},
            {"name": "dub-worldbrass-ophicleide", "gain": "-4.6dB", "pan": 0.0, "patch": {"extends": "worldbrass-ophicleide"}, "score": t_ophicleide.finish()},
            {
                "name": "dub-worldbrass-conch",
                "gain": "-5.4dB",
                "pan": 0.22,
                "patch": {
                    "extends": "worldbrass-conch",
                    "fx": ["echobox kind=sde3000 time=0.40 feedback=0.40 mod_depth=0.20 tone=0.62 spread=0.72 mix=0.34"],
                },
                "score": t_conch.finish(),
            },
            {"name": "dub-worldbrass-lur", "gain": "-5.8dB", "pan": -0.20, "patch": {"extends": "worldbrass-lur"}, "score": t_lur.finish()},

            # --- 3. EASTBLOC x5 (+ 5TH PANBOX WOBULATOR) ---
            {
                "name": "twostep-eastbloc-polivoks",
                "gain": "-5.8dB",
                "pan": -0.16,
                "auto": {"cut": {"points": pts_list([(48, 0.34), (96, 0.86), (233, 0.40), (288, 0.88)])}},
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "eastbloc",
                            "eastbloc": {
                                "kind": "polivoks", "detune": 0.62, "sub": 0.50, "spread": 0.72,
                                "cutoff": {"value": 0.36, "mod": [{"src": "auto.cut", "amount": 0.48}]},
                                "res": 0.54, "grit": 0.62,
                            },
                        }],
                        "amp": "a=8ms d=180ms s=0.86 r=140ms",
                    },
                },
                "score": t_polivoks.finish(),
            },
            {"name": "twostep-eastbloc-aelita", "gain": "-5.4dB", "pan": 0.18, "patch": {"synth": {"layers": [{"type": "eastbloc", "eastbloc": {"kind": "aelita", "detune": 0.66, "sub": 0.52, "spread": 0.74, "cutoff": 0.64, "res": 0.42, "grit": 0.48}}], "amp": "a=6ms d=160ms s=0.84 r=130ms"}}, "score": t_aelita.finish()},
            {"name": "dub-eastbloc-ritm2", "gain": "-5.0dB", "pan": 0.06, "patch": {"synth": {"layers": [{"type": "eastbloc", "eastbloc": {"kind": "ritm2", "detune": 0.48, "sub": 0.58, "spread": 0.68, "cutoff": 0.62, "res": 0.40, "grit": 0.44}}], "amp": "a=8ms d=180ms s=0.86 r=150ms"}}, "score": t_ritm2.finish()},
            {"name": "valley-eastbloc-altair", "gain": "-5.8dB", "pan": 0.12, "patch": {"synth": {"layers": [{"type": "eastbloc", "eastbloc": {"kind": "altair", "detune": 0.64, "sub": 0.44, "spread": 0.76, "cutoff": 0.60, "res": 0.44, "grit": 0.46}}], "amp": "a=18ms d=220ms s=0.88 r=220ms"}}, "score": t_altair.finish()},
            {
                "name": "phase-eastbloc-yunost-wobulator",
                "gain": "-6.2dB",
                "pan": -0.12,
                "patch": {
                    "synth": {"layers": [{"type": "eastbloc", "eastbloc": {"kind": "yunost", "detune": 0.58, "sub": 0.34, "spread": 0.78, "cutoff": 0.68, "res": 0.36, "grit": 0.36}}], "amp": "a=24ms d=240ms s=0.88 r=240ms"},
                    "fx": ["panbox kind=wobulator rate=0.36 depth=0.64 tone=0.66 shape=0.46 spread=0.82 mix=0.76"],
                },
                "score": t_yunost.finish(),
            },

            # --- 4. ARCHIPELAGO x5 ---
            {"name": "phase-archipelago-sasando", "gain": "-5.2dB", "pan": 0.24, "patch": {"synth": {"layers": [{"type": "archipelago", "archipelago": {"kind": "sasando", "sustain": 0.80, "hall": 0.48, "spread": 0.74, "pluck": 0.68, "body": 0.74, "shimmer": 0.72}}], "amp": "a=2ms d=200ms s=0.86 r=180ms"}}, "score": t_sasando.finish()},
            {"name": "dubfog-archipelago-kacapi", "gain": "-5.8dB", "pan": 0.20, "patch": {"synth": {"layers": [{"type": "archipelago", "archipelago": {"kind": "kacapi", "sustain": 0.82, "hall": 0.50, "spread": 0.72, "pluck": 0.62, "body": 0.76, "shimmer": 0.68}}], "amp": "a=3ms d=220ms s=0.88 r=200ms"}}, "score": t_kacapi.finish()},
            {"name": "twostep-archipelago-hasapi", "gain": "-5.4dB", "pan": -0.24, "patch": {"synth": {"layers": [{"type": "archipelago", "archipelago": {"kind": "hasapi", "sustain": 0.72, "hall": 0.44, "spread": 0.68, "pluck": 0.70, "body": 0.70, "shimmer": 0.60}}], "amp": "a=2ms d=180ms s=0.84 r=160ms"}}, "score": t_hasapi.finish()},
            {"name": "dub-archipelago-trung", "gain": "-5.2dB", "pan": -0.18, "patch": {"synth": {"layers": [{"type": "archipelago", "archipelago": {"kind": "trung", "sustain": 0.66, "hall": 0.46, "spread": 0.72, "pluck": 0.74, "body": 0.72, "shimmer": 0.64}}], "amp": "a=2ms d=160ms s=0.82 r=140ms"}}, "score": t_trung.finish()},
            {"name": "twostep-archipelago-gambang", "gain": "-5.6dB", "pan": -0.20, "patch": {"synth": {"layers": [{"type": "archipelago", "archipelago": {"kind": "gambang", "sustain": 0.62, "hall": 0.44, "spread": 0.70, "pluck": 0.66, "body": 0.74, "shimmer": 0.58}}], "amp": "a=2ms d=150ms s=0.80 r=130ms"}}, "score": t_gambang.finish()},

            # --- 5. FOUNDATION (5TH CABSIM AMPEG810 ON SUB + TR-808 & TR-909 KITS) ---
            {
                "name": "sub-bass-ampeg810",
                "gain": "-2.2dB",
                "pan": 0.0,
                "patch": {
                    "extends": "bassamp-acoustic360",
                    "fx": ["cabsim kind=ampeg810 mic_pos=0.58 cone_drive=0.46 air=0.34 res=0.68 spread=0.38 mix=0.88"],
                },
                "score": t_sub.finish(),
            },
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
