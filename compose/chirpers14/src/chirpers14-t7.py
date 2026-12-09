#!/usr/bin/env python3
"""Generator for chirpers14-t7 v6 (live z113 pin 6ae9031b):
C-Minor Dub Sound-System & Minimalist Glass-Phase — Bowed Lyres, Temple Reeds, Lo-Fi Tape & BBD Choruses.

Keeps t7's unique 353-beat (213.07 s) Kingston Roots-Dub / South-London UK 2-Step (locked at exact
2:1 double-time 140 bpm from 70 bpm) / 11/8 Reich-Glass Minimalism / Db-Phrygian Dub-Fog world
while showcasing ALL 25 newly live z113 modes:
  - `bowedlyre-*` x5 (`talharpa`, `jouhikko`, `crwth`, `rebec`, `cretanlyra`)
  - All 5 inline `lofibox` tape/vinyl processors (`shallowwater`, `genloss`, `warpedvinyl`, `deco`,
    `sp303`) with live `wobble`/`age` automation alongside Memory Man / DM-2 / SDE-3000 dub echoes
  - All 5 inline `chorusbox` BBD stereo choruses (`ce2`, `dc2`, `smallclone`, `polychorus`, `sch1`)
  - All 5 inline `boostbox` clean boosts & EQ pedals (`lpb1`, `microamp`, `fa1`, `ge7`, `superhardon`)
  - All 5 inline `templereed` sacred double-reed, triple-pipe & bamboo winds (`nadaswaram`,
    `launeddas`, `pungi`, `taepyeongso`, `suling`) with live `bite` automation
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
    # 1. LOFIBOX x4 + CHORUSBOX x4 + BOOSTBOX x4 + DUB ECHOES
    #    (5th lofibox sp303 on yunost; 5th chorusbox sch1 on cretanlyra; 5th boostbox lpb1 on sub)
    # ------------------------------------------------------------------
    t_g1 = Lane()  # M1 & M6 dub skanks (Gen Loss + DC-2 + FA-1 + Memory Man echo)
    t_g2 = Lane()  # M1 & M6 dub stabs + M2 & M5 2-step lead (Shallow Water live wobble + CE-2 + SHO + DM-2)
    t_g3 = Lane()  # M2 & M5 heavy UK 2-step chords (Deco live age + Polychorus + GE-7)
    t_g4 = Lane()  # M3 11/8 counter chords & M4 hushed dub-fog (Warped Vinyl + Small Clone + Micro Amp)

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
    # 2. ALL 5 BOWEDLYRE PATCHES (+ 5TH CHORUSBOX SCH-1 & SDE-3000 DUB ECHO ON CRETANLYRA)
    # ------------------------------------------------------------------
    t_rebec = Lane()     # M2 & M5 2-step treble bowed hook + M3 lyric
    t_jouhikko = Lane()  # M3 11/8 4+4+3 counter-phase bowed pulse
    t_crwth = Lane()     # M1, M4 & M6 cavernous roots-dub flat-bridge bass
    t_cretan = Lane()    # M1, M3, M4 dub-fog & M6 Aegean lyra + SCH-1 + SDE-3000 echo
    t_talharpa = Lane()  # M1, M3, M4 & M6 Nordic horsehair open-fifth swell

    for bar in range(0, 18, 4):
        b0 = M2 + bar * 4
        if b0 + 7.5 <= M2 + 71.5:
            t_rebec.seek(b0 + 2.0)
            for p, d, v in [("F4", 0.75, 0.72), ("Ab4", 0.75, 0.74), ("C5", 1.5, 0.78), ("Bb4", 1.0, 0.72), ("G4", 1.5, 0.70)]:
                t_rebec.add(p, d, v)
    for bar in range(1, 14, 2):
        b0 = M3 + bar * 5.5
        t_rebec.seek(b0 + 1.5)
        t_rebec.add(["C5", "D5", "Eb5", "G5", "F5", "Eb5", "C5"][bar // 2], 3.5, 0.62)
    for bar in range(0, 18, 4):
        b0 = M5 + bar * 4
        if b0 + 7.5 <= M5 + 71.5:
            t_rebec.seek(b0 + 2.0)
            for p, d, v in [("F4", 0.75, 0.72), ("Ab4", 0.75, 0.74), ("C5", 1.5, 0.78), ("Bb4", 1.0, 0.72), ("G4", 1.5, 0.70)]:
                t_rebec.add(p, d, v)

    cell_b = ["Eb3", "G3", "Ab3", "C4", "D4", "C4", "Ab3", "G3", "F3", "G3", "Ab3"]
    for bar in range(14):
        b0 = M3 + bar * 5.5
        for idx, k in enumerate([0, 2, 4, 6, 8, 10]):
            t_jouhikko.seek(b0 + k * 0.5)
            t_jouhikko.add(cell_b[(idx + bar) % 11], 0.85 if k < 10 else 0.42, 0.66 if k in (0, 4, 8) else 0.54)

    for bar in range(12):
        t_crwth.seek(M1 + bar * 4)
        t_crwth.add(["C2", "Ab2", "F2", "G2"][(bar // 2) % 4], 3.4, 0.68)
    for bar in range(0, 12, 2):
        t_crwth.seek(M4 + bar * 3)
        t_crwth.add(["Db2", "Cb2", "Bb2"][(bar // 2) % 3], 4.8, 0.22)
    for bar in range(9):
        t_crwth.seek(M6 + bar * 4)
        t_crwth.add(["C2", "Ab2", "F2", "G2"][(bar // 2) % 4], 3.0, 0.58 - max(0, bar - 4) * 0.08)

    for bar in range(1, 12, 2):
        t_cretan.seek(M1 + bar * 4 + 3.0)
        t_cretan.add(["G4", "Eb4", "C4", "D4", "F4", "G4"][(bar // 2) % 6], 0.90, 0.58)
    for bar in range(0, 14, 2):
        t_cretan.seek(M3 + bar * 5.5 + 2.0)
        t_cretan.add(["Eb4", "F4", "G4", "Ab4", "G4", "F4", "Eb4"][bar // 2], 2.8, 0.58)
    for bar in range(1, 12, 3):
        t_cretan.seek(M4 + bar * 3)
        t_cretan.add(["Ab4", "Gb4", "F4", "Db4"][bar // 3], 6.5, 0.20)
    for bar in range(1, 9, 2):
        t_cretan.seek(M6 + bar * 4 + 3.0)
        t_cretan.add(["G4", "Eb4", "C4", "G4"][(bar // 2) % 4], 0.90, 0.50 - bar * 0.04)

    for bar in range(0, 12, 4):
        t_talharpa.seek(M1 + bar * 4)
        t_talharpa.add(["C3,G3", "F3,C4", "G3,D4"][bar // 4], 14.0, 0.50)
    for bar in range(0, 14, 4):
        t_talharpa.seek(M3 + bar * 5.5)
        dur = min(20.0, M4 - (M3 + bar * 5.5) - 0.5)
        t_talharpa.add(["Ab3,Eb4", "Bb3,F4", "Eb3,Bb3", "Ab3,Eb4"][bar // 4], dur, 0.50)
    for bar in range(0, 12, 6):
        t_talharpa.seek(M4 + bar * 3)
        t_talharpa.add(["Db3,Ab3", "Cb3,Gb3"][bar // 6], 16.0, 0.20)
    for bar in range(0, 8, 4):
        t_talharpa.seek(M6 + bar * 4)
        t_talharpa.add(["C3,G3", "Ab2,Eb3"][bar // 4], 14.0, 0.44 - bar * 0.04)

    # ------------------------------------------------------------------
    # 3. ALL 5 INLINE TEMPLEREED WINDS (nadaswaram, launeddas, pungi, taepyeongso, suling)
    # ------------------------------------------------------------------
    t_nadas = Lane()   # M2 & M5 2-step Carnatic double-reed undercurrent (live bite)
    t_laune = Lane()   # M2 & M5 2-step broken-beat triple-pipe stabs
    t_pungi = Lane()   # M1, M4 valley & M6 deep gourd-reed drone pad
    t_taepy = Lane()   # M3 11/8 & M4 hushed Db-Phrygian conical temple pad
    t_suling = Lane()  # M3 11/8 upper bamboo cloud & M4 valley

    for start in (M2, M5):
        for bar in range(0, 18, 2):
            t_nadas.seek(start + bar * 4)
            t_nadas.add(["F4", "G4", "Eb4", "C4"][(bar // 2) % 4], 7.2, 0.54)

    for start in (M2, M5):
        for bar in range(18):
            b0 = start + bar * 4
            for off, p, v in [(1.0, "C4", 0.66), (2.0, "F4", 0.68), (3.0, "Ab4", 0.68)]:
                t_laune.seek(b0 + off)
                t_laune.add(p, 0.26, v)

    for bar in range(12):
        t_pungi.seek(M1 + bar * 4)
        t_pungi.add(["C3", "Ab2", "F2", "G2"][(bar // 2) % 4], 3.2, 0.62)
    for bar in range(0, 12, 2):
        t_pungi.seek(M4 + bar * 3)
        t_pungi.add(["Db3", "Cb3", "Bb2"][(bar // 2) % 3], 4.8, 0.20)
    for bar in range(9):
        t_pungi.seek(M6 + bar * 4)
        t_pungi.add(["C3", "Ab2", "F2", "G2"][(bar // 2) % 4], 3.0, 0.54 - max(0, bar - 4) * 0.08)

    for bar in range(0, 14, 4):
        t_taepy.seek(M3 + bar * 5.5 + 1.0)
        dur = min(18.0, M4 - (M3 + bar * 5.5 + 1.0) - 0.5)
        t_taepy.add(["Ab4,C5", "Bb4,D5", "Eb4,G4", "Ab4,Eb5"][bar // 4], dur, 0.46)
    t_taepy.seek(M4)
    t_taepy.add("Db4,F4,Ab4", 33.0, 0.20)

    for bar in range(0, 14, 2):
        t_suling.seek(M3 + bar * 5.5 + 2.0)
        t_suling.add(["Eb5", "F5", "G5", "Ab5", "G5", "F5", "Eb5"][bar // 2], 3.0, 0.44)
    for bar in range(0, 12, 4):
        t_suling.seek(M4 + bar * 3 + 1.0)
        t_suling.add(["Ab4", "Gb4", "F4"][bar // 4], 9.5, 0.22)

    # ------------------------------------------------------------------
    # 4. PLUCK & SYNTH COLOR (ARCHIPELAGO x4 + YUNOST WITH 5TH LOFIBOX SP303)
    # ------------------------------------------------------------------
    t_sasando = Lane()
    t_kacapi = Lane()
    t_hasapi = Lane()
    t_trung = Lane()
    t_yunost = Lane()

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

    for bar in range(0, 14, 2):
        t_yunost.seek(M3 + bar * 5.5 + 2.0)
        t_yunost.add(["Eb5,G5", "F5,Ab5", "G5,Bb5", "Ab5,C6", "G5,Bb5", "F5,Ab5", "Eb5,G5"][bar // 2], 3.0, 0.44)
    for bar in range(0, 12, 4):
        t_yunost.seek(M4 + bar * 3 + 1.0)
        t_yunost.add(["Ab4,Db5", "Gb4,Cb5", "F4,Bb4"][bar // 4], 9.5, 0.20)

    # ------------------------------------------------------------------
    # 5. SUB-BASS (+ 5TH BOOSTBOX LPB-1) & DUB / 2-STEP DRUMS (SILENT IN M3 & M4)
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
            "title": "C-Minor Dub Sound-System & Minimalist Glass-Phase — Bowed Lyres, Temple Reeds, Lo-Fi Tape & BBD Choruses",
            "artist": "chirpers",
            "album": "Demo Tape",
            "track": 7,
        },
        "about": (
            "Demo Tape t7 v6 (live z113 pin 6ae9031b): keeps t7's unique 353-beat (213.07 s) "
            "Kingston Roots-Dub / South-London 140 bpm UK 2-Step / 11/8 Reich-Glass Minimalism / "
            "Db-Phrygian Dub-Fog world while showcasing all 25 newly live z113 modes: bowedlyre-* x5, "
            "lofibox x5 with live wobble/age automation & Memory Man / DM-2 / SDE-3000 dub echoes, "
            "chorusbox x5, boostbox x5, and templereed x5 with live bite automation."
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
            # --- 1. LOFIBOX x4 + CHORUSBOX x4 + BOOSTBOX x4 + DUB ECHOES ---
            {
                "name": "dub-skank-genloss-dc2-fa1",
                "gain": "-5.0dB",
                "pan": -0.24,
                "patch": {
                    "extends": "eguitar-lespaul",
                    "fx": [
                        "boostbox kind=fa1 boost=0.48 mid=0.52 treble=0.66 lowcut=0.30 spread=0.66 mix=0.84",
                        "chorusbox kind=dc2 rate=0.38 depth=0.70 tone=0.66 color=0.44 spread=0.84 mix=0.76",
                        "lofibox kind=genloss wobble=0.54 age=0.50 tone=0.64 noise=0.14 spread=0.74 mix=0.80",
                        "echobox kind=memoryman time=0.46 feedback=0.44 mod_depth=0.48 tone=0.58 spread=0.74 mix=0.38",
                    ],
                },
                "score": t_g1.finish(),
            },
            {
                "name": "lead-shallowwater-ce2-sho",
                "gain": "-4.8dB",
                "pan": 0.16,
                "auto": {"wob": {"points": pts_list([(48, 0.30), (84, 0.80), (233, 0.38), (272, 0.86)])}},
                "patch": {
                    "extends": "eguitar-strat",
                    "fx": [
                        "boostbox kind=superhardon boost=0.52 mid=0.56 treble=0.68 lowcut=0.26 spread=0.64 mix=0.86",
                        "chorusbox kind=ce2 rate=0.42 depth=0.64 tone=0.64 color=0.46 spread=0.80 mix=0.74",
                        {
                            "type": "lofibox", "kind": "shallowwater",
                            "wobble": {"value": 0.32, "mod": [{"src": "auto.wob", "amount": 0.50}]},
                            "age": 0.48, "tone": 0.70, "noise": 0.14, "spread": 0.72, "mix": 0.82,
                        },
                        "echobox kind=dm2 time=0.34 feedback=0.36 mod_depth=0.18 tone=0.54 spread=0.62 mix=0.26",
                    ],
                },
                "score": t_g2.finish(),
            },
            {
                "name": "twostep-deco-polychorus-ge7",
                "gain": "-5.4dB",
                "pan": 0.22,
                "auto": {"age": {"points": pts_list([(48, 0.34), (96, 0.82), (233, 0.42), (288, 0.84)])}},
                "patch": {
                    "extends": "eguitar-es335",
                    "fx": [
                        "boostbox kind=ge7 boost=0.54 mid=0.62 treble=0.60 lowcut=0.28 spread=0.62 mix=0.86",
                        "chorusbox kind=polychorus rate=0.50 depth=0.68 tone=0.64 color=0.52 spread=0.82 mix=0.72",
                        {
                            "type": "lofibox", "kind": "deco",
                            "wobble": 0.48,
                            "age": {"value": 0.36, "mod": [{"src": "auto.age", "amount": 0.46}]},
                            "tone": 0.72, "noise": 0.12, "spread": 0.74, "mix": 0.84,
                        },
                    ],
                },
                "score": t_g3.finish(),
            },
            {
                "name": "phase-warpedvinyl-smallclone-microamp",
                "gain": "-5.6dB",
                "pan": -0.22,
                "patch": {
                    "extends": "eguitar-tele",
                    "fx": [
                        "boostbox kind=microamp boost=0.50 mid=0.54 treble=0.64 lowcut=0.24 spread=0.64 mix=0.84",
                        "chorusbox kind=smallclone rate=0.46 depth=0.72 tone=0.62 color=0.48 spread=0.80 mix=0.74",
                        "lofibox kind=warpedvinyl wobble=0.58 age=0.46 tone=0.68 noise=0.12 spread=0.72 mix=0.80",
                    ],
                },
                "score": t_g4.finish(),
            },

            # --- 2. BOWEDLYRE x5 (+ 5TH CHORUSBOX SCH-1 + SDE-3000 DUB ECHO) ---
            {"name": "twostep-bowedlyre-rebec", "gain": "-5.2dB", "pan": 0.16, "patch": {"extends": "bowedlyre-rebec"}, "score": t_rebec.finish()},
            {"name": "phase-bowedlyre-jouhikko", "gain": "-5.4dB", "pan": -0.18, "patch": {"extends": "bowedlyre-jouhikko"}, "score": t_jouhikko.finish()},
            {"name": "dub-bowedlyre-crwth", "gain": "-4.8dB", "pan": 0.0, "patch": {"extends": "bowedlyre-crwth"}, "score": t_crwth.finish()},
            {
                "name": "dub-bowedlyre-cretanlyra-sch1",
                "gain": "-5.4dB",
                "pan": 0.22,
                "patch": {
                    "extends": "bowedlyre-cretanlyra",
                    "fx": [
                        "chorusbox kind=sch1 rate=0.40 depth=0.66 tone=0.68 color=0.46 spread=0.82 mix=0.74",
                        "echobox kind=sde3000 time=0.40 feedback=0.40 mod_depth=0.20 tone=0.62 spread=0.72 mix=0.34",
                    ],
                },
                "score": t_cretan.finish(),
            },
            {"name": "dub-bowedlyre-talharpa", "gain": "-5.8dB", "pan": -0.20, "patch": {"extends": "bowedlyre-talharpa"}, "score": t_talharpa.finish()},

            # --- 3. TEMPLEREED x5 (INLINE WITH LIVE BITE AUTOMATION) ---
            {
                "name": "twostep-templereed-nadaswaram",
                "gain": "-6.0dB",
                "pan": -0.16,
                "auto": {"bt": {"points": pts_list([(48, 0.34), (96, 0.86), (233, 0.40), (288, 0.88)])}},
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "templereed",
                            "templereed": {
                                "kind": "nadaswaram", "bore": 0.72, "hall": 0.46, "spread": 0.70,
                                "breath": 0.44,
                                "bite": {"value": 0.38, "mod": [{"src": "auto.bt", "amount": 0.48}]},
                                "drone": 0.48,
                            },
                        }],
                        "amp": "a=10ms d=160ms s=0.86 r=140ms",
                    },
                },
                "score": t_nadas.finish(),
            },
            {"name": "twostep-templereed-launeddas", "gain": "-5.6dB", "pan": 0.18, "patch": {"synth": {"layers": [{"type": "templereed", "templereed": {"kind": "launeddas", "bore": 0.70, "hall": 0.46, "spread": 0.74, "breath": 0.42, "bite": 0.58, "drone": 0.56}}], "amp": "a=10ms d=150ms s=0.86 r=130ms"}}, "score": t_laune.finish()},
            {"name": "dub-templereed-pungi", "gain": "-5.4dB", "pan": 0.06, "patch": {"synth": {"layers": [{"type": "templereed", "templereed": {"kind": "pungi", "bore": 0.74, "hall": 0.44, "spread": 0.68, "breath": 0.46, "bite": 0.56, "drone": 0.60}}], "amp": "a=10ms d=160ms s=0.86 r=150ms"}}, "score": t_pungi.finish()},
            {"name": "valley-templereed-taepyeongso", "gain": "-6.0dB", "pan": 0.12, "patch": {"synth": {"layers": [{"type": "templereed", "templereed": {"kind": "taepyeongso", "bore": 0.72, "hall": 0.48, "spread": 0.72, "breath": 0.48, "bite": 0.62, "drone": 0.40}}], "amp": "a=18ms d=220ms s=0.88 r=220ms"}}, "score": t_taepy.finish()},
            {"name": "phase-templereed-suling", "gain": "-6.0dB", "pan": -0.12, "patch": {"synth": {"layers": [{"type": "templereed", "templereed": {"kind": "suling", "bore": 0.68, "hall": 0.52, "spread": 0.72, "breath": 0.52, "bite": 0.44, "drone": 0.34}}], "amp": "a=18ms d=220ms s=0.88 r=220ms"}}, "score": t_suling.finish()},

            # --- 4. PLUCK & SYNTH COLOR (ARCHIPELAGO x4 + YUNOST WITH 5TH LOFIBOX SP303) ---
            {"name": "phase-archipelago-sasando", "gain": "-5.4dB", "pan": 0.24, "patch": {"synth": {"layers": [{"type": "archipelago", "archipelago": {"kind": "sasando", "sustain": 0.80, "hall": 0.48, "spread": 0.74, "pluck": 0.68, "body": 0.74, "shimmer": 0.72}}], "amp": "a=2ms d=200ms s=0.86 r=180ms"}}, "score": t_sasando.finish()},
            {"name": "dubfog-archipelago-kacapi", "gain": "-5.8dB", "pan": 0.20, "patch": {"synth": {"layers": [{"type": "archipelago", "archipelago": {"kind": "kacapi", "sustain": 0.82, "hall": 0.50, "spread": 0.72, "pluck": 0.62, "body": 0.76, "shimmer": 0.68}}], "amp": "a=3ms d=220ms s=0.88 r=200ms"}}, "score": t_kacapi.finish()},
            {"name": "twostep-archipelago-hasapi", "gain": "-5.6dB", "pan": -0.24, "patch": {"synth": {"layers": [{"type": "archipelago", "archipelago": {"kind": "hasapi", "sustain": 0.72, "hall": 0.44, "spread": 0.68, "pluck": 0.70, "body": 0.70, "shimmer": 0.60}}], "amp": "a=2ms d=180ms s=0.84 r=160ms"}}, "score": t_hasapi.finish()},
            {"name": "dub-archipelago-trung", "gain": "-5.4dB", "pan": -0.18, "patch": {"synth": {"layers": [{"type": "archipelago", "archipelago": {"kind": "trung", "sustain": 0.66, "hall": 0.46, "spread": 0.72, "pluck": 0.74, "body": 0.72, "shimmer": 0.64}}], "amp": "a=2ms d=160ms s=0.82 r=140ms"}}, "score": t_trung.finish()},
            {
                "name": "phase-eastbloc-yunost-sp303",
                "gain": "-6.2dB",
                "pan": -0.12,
                "patch": {
                    "synth": {"layers": [{"type": "eastbloc", "eastbloc": {"kind": "yunost", "detune": 0.58, "sub": 0.34, "spread": 0.78, "cutoff": 0.68, "res": 0.36, "grit": 0.36}}], "amp": "a=24ms d=240ms s=0.88 r=240ms"},
                    "fx": ["lofibox kind=sp303 wobble=0.44 age=0.58 tone=0.68 noise=0.14 spread=0.76 mix=0.84"],
                },
                "score": t_yunost.finish(),
            },

            # --- 5. FOUNDATION (5TH BOOSTBOX LPB-1 ON SUB + TR-808 & TR-909 KITS) ---
            {
                "name": "sub-bass-lpb1",
                "gain": "-2.2dB",
                "pan": 0.0,
                "patch": {
                    "extends": "bassamp-acoustic360",
                    "fx": ["boostbox kind=lpb1 boost=0.52 mid=0.50 treble=0.48 lowcut=0.12 spread=0.24 mix=0.84"],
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
                "filter kind=lowshelf cutoff=280Hz gain=5.2dB",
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
