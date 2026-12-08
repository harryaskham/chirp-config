#!/usr/bin/env python3
"""Generator for chirpers14-t5 v3 (live z103 pin a75d439a):
G-Major Motorik — Afro-Cuban & Brazilian Percussion, Boutique Micro-Loopers & Studio Tube Saturators.

Keeps chirpers14-t5's 6-movement Motorik-Carnival 380-beat form (132 bpm 4/4 ->
108 bpm 9/8 -> 148 bpm 4/4 -> 84 bpm 3/4 hushed Ab Lydian valley -> 132 bpm 4/4
reprise -> 108 bpm 9/8 finale; ~195.4 s) while showcasing ALL 3 newly live z103
engines (all 15 modes):
- glitchbox (x5 via 5 new libguard-clean glitchbox-*.yaml patches): microcosm, mood, tensor, countto5, kaoss
- latinperc (x5 inline): timbales, agogo, pandeiro, bata, claves
- tubebox (x5 inline): vulture, distressor, fatso, overstayer, ampex351
"""

from __future__ import annotations

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "songs" / "chirpers14-t5.yaml"

# Exact arithmetic form (380 beats, ~195.4 s)
S1, S2, S3, S4, S5, S6, END = 0, 64, 136, 200, 248, 320, 380


def fmt(x: float) -> str:
    if abs(x - round(x)) < 1e-6:
        return str(int(round(x)))
    return f"{x:.4f}".rstrip("0").rstrip(".")


def pts_list(pairs: list[tuple[float, float]]) -> list[list]:
    return [[f"{fmt(b)}b", round(v, 3)] for b, v in pairs]


class Lane:
    """Exact-beat score builder."""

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

    def add(self, pitch: str, dur: float, vel: float | None = None) -> None:
        tok = f"{pitch}/{fmt(dur)}b"
        if vel is not None:
            tok += f"@{vel:.2f}"
        self.toks.append(tok)
        self.beat = round(self.beat + dur, 6)

    def finish(self, end: float = END) -> str:
        self.seek(end)
        return " ".join(self.toks)


def build_song() -> dict:
    # ------------------------------------------------------------------
    # 1. GLITCHBOX (5 NEW libguard-CLEAN PATCHES) + TUBEBOX (vulture, ampex351)
    # ------------------------------------------------------------------
    t_micro = Lane()
    t_mood = Lane()
    t_tensor = Lane()
    t_ct5 = Lane()
    t_kaoss = Lane()

    # Hologram Microcosm: S1 G-Major Motorik theme, S5 reprise & S6 9/8 finale
    g_theme = [
        ("G4", 1.5, 0.80), ("B4", 0.5, 0.74), ("D5", 1.0, 0.84), ("E5", 1.0, 0.82),
        ("F#5", 1.5, 0.86), ("D5", 0.5, 0.76), ("B4", 2.0, 0.78),
        ("A4", 1.5, 0.76), ("B4", 0.5, 0.74), ("C5", 1.0, 0.80), ("E5", 1.0, 0.84),
        ("D5", 1.0, 0.82), ("B4", 1.0, 0.78), ("G4", 2.0, 0.76),
    ]
    for start in [S1, S1 + 16, S1 + 32, S1 + 48, S5, S5 + 16, S5 + 32, S5 + 48]:
        t_micro.seek(start)
        for p, d, v in g_theme:
            t_micro.add(p, d, v)
    for bar in range(12):
        b0 = S6 + bar * 4.5
        t_micro.seek(b0)
        seq = [("G4", 1.5, 0.80), ("B4", 1.5, 0.84), ("D5", 1.5, 0.82)] if bar % 2 == 0 else [("F#5", 1.5, 0.84), ("D5", 1.5, 0.80), ("B4", 1.5, 0.78)]
        if bar == 11:
            t_micro.add("G4,B4,D5", 3.5, 0.62)
        else:
            for p, d, v in seq:
                t_micro.add(p, d, v)

    # Chase Bliss MOOD: S2 E-Harmonic-Minor 9/8 shimmer (steady), S4 hushed Ab Lydian valley
    em_ch = ["E3,G3,B3,D#4", "C3,E3,G3,B3", "A2,C3,E3,G3", "B2,D#3,F#3,A3"]
    for bar in range(16):
        t_mood.seek(S2 + bar * 4.5)
        t_mood.add(em_ch[bar % 4], 4.5, 0.62)
    ab_ch = ["Ab3,C4,Eb4,G4", "Bb3,D4,F4,Ab4", "F3,Ab3,C4,Eb4", "Eb3,G3,Bb3,D4"]
    for i in range(4):
        t_mood.seek(S4 + i * 12)
        t_mood.add(ab_ch[i], 11.4, 0.24)

    # Red Panda Tensor (+ Culture Vulture tube saturator): S2 9/8 lead & S5 full reprise
    em_mel = [
        ("E4", 1.5, 0.80), ("G4", 1.5, 0.78), ("B4", 1.5, 0.84),
        ("C5", 1.5, 0.82), ("B4", 1.5, 0.78), ("A4", 1.5, 0.80),
        ("G4", 1.5, 0.78), ("F#4", 1.5, 0.76), ("D#4", 1.5, 0.82),
        ("E4", 1.5, 0.80), ("B4", 1.5, 0.84), ("E5", 1.5, 0.86),
    ]
    for rep in range(4):
        t_tensor.seek(S2 + rep * 18)
        for p, d, v in em_mel:
            t_tensor.add(p, d, v)
    t_tensor.seek(S5)
    for rep in range(4):
        for p, d, v in [
            ("D5", 2.0, 0.80), ("E5", 1.0, 0.84), ("F#5", 1.0, 0.86), ("G5", 2.0, 0.88), ("E5", 2.0, 0.82),
            ("D5", 1.5, 0.80), ("C5", 0.5, 0.76), ("B4", 2.0, 0.80), ("A4", 2.0, 0.76), ("G4", 2.0, 0.78),
        ]:
            t_tensor.add(p, d, v)

    # Montreal Assembly Count to 5: steady shimmering arches across full S1, S3, S4 valley & S6
    for bar in range(16):
        t_ct5.seek(S1 + bar * 4)
        t_ct5.add(["D5", "F#5", "E5", "B4"][bar % 4], 3.8, 0.48)
    for bar in range(16):
        t_ct5.seek(S3 + bar * 4)
        t_ct5.add(["F5", "D5", "C5", "G5"][bar % 4], 3.8, 0.54)
    for i in range(4):
        t_ct5.seek(S4 + i * 12 + 4.0)
        t_ct5.add(["Eb5", "D5", "C5", "Ab4"][i], 6.0, 0.20)
    for bar in range(11):
        t_ct5.seek(S6 + bar * 4.5)
        t_ct5.add(["G5", "F#5", "D5", "B4"][bar % 4], 4.2, 0.48)

    # Korg Kaoss Pad KP3 (+ Ampex 351 tube tape preamp): S3 148 bpm G-Mixolydian kinetic drive & S6 finale
    mixo_riff = [
        ("G3", 0.75, 0.86), ("G3", 0.75, 0.74), ("B3", 0.5, 0.80), ("C4", 1.0, 0.84), ("D4", 1.0, 0.88),
        ("F4", 0.75, 0.86), ("E4", 0.75, 0.78), ("D4", 0.5, 0.82), ("C4", 1.0, 0.84), ("B3", 1.0, 0.78),
    ]
    for rep in range(8):
        t_kaoss.seek(S3 + rep * 8)
        for p, d, v in mixo_riff:
            t_kaoss.add(p, d, v)
    for bar in range(11):
        b0 = S6 + bar * 4.5
        t_kaoss.seek(b0)
        t_kaoss.add(["G3,D4", "F3,C4", "C3,G3", "D3,A3"][bar % 4], 4.2, 0.76)

    # ------------------------------------------------------------------
    # 2. LATINPERC (ALL 5 AFRO-CUBAN & BRAZILIAN INSTRUMENTS INLINE)
    # ------------------------------------------------------------------
    t_timbales = Lane()
    t_agogo = Lane()
    t_pandeiro = Lane()
    t_bata = Lane()
    t_claves = Lane()

    # Timbales (Salsa cascara + bright rimshots): steady full S1, S3, S5 & S6
    for start_b, n_bars in [(S1, 16), (S3, 16), (S5, 18)]:
        for bar in range(n_bars):
            b0 = start_b + bar * 4
            for off, p, v in [(0.0, "G3", 0.86), (0.75, "D4", 0.72), (1.0, "C4", 0.82), (1.75, "D4", 0.68),
                              (2.0, "G3", 0.84), (2.75, "C4", 0.78), (3.0, "D4", 0.88), (3.5, "G3", 0.76)]:
                t_timbales.seek(b0 + off)
                t_timbales.add(p, 0.25, v)
    for bar in range(11):
        b0 = S6 + bar * 4.5
        for off, p, v in [(0.0, "G3", 0.88), (1.0, "D4", 0.74), (1.5, "C4", 0.84), (2.5, "D4", 0.76), (3.0, "G3", 0.86), (4.0, "C4", 0.78)]:
            t_timbales.seek(b0 + off)
            t_timbales.add(p, 0.25, v)

    # Agogo double iron bells: S2 9/8, S3 & S6 9/8 finale
    for bar in range(16):
        b0 = S2 + bar * 4.5
        for off, p, v in [(0.0, "E5", 0.80), (0.5, "B4", 0.68), (1.5, "E5", 0.84), (2.5, "B4", 0.70), (3.0, "E5", 0.82), (4.0, "B4", 0.72)]:
            t_agogo.seek(b0 + off)
            t_agogo.add(p, 0.30, v)
    for bar in range(16):
        b0 = S3 + bar * 4
        for off, p, v in [(0.0, "G5", 0.82), (0.75, "D5", 0.70), (1.5, "G5", 0.84), (2.5, "D5", 0.72), (3.25, "G5", 0.80)]:
            t_agogo.seek(b0 + off)
            t_agogo.add(p, 0.25, v)
    for bar in range(11):
        b0 = S6 + bar * 4.5
        for off, p, v in [(0.0, "G5", 0.84), (1.0, "D5", 0.72), (1.5, "G5", 0.86), (3.0, "D5", 0.74), (3.5, "G5", 0.80)]:
            t_agogo.seek(b0 + off)
            t_agogo.add(p, 0.30, v)

    # Pandeiro Samba frame drum + platinela jingles: steady S1, S2, S5 & S6
    for bar in range(16):
        b0 = S1 + bar * 4
        for off, p, v in [(0.0, "G2", 0.86), (0.5, "D3", 0.62), (1.0, "G2", 0.76), (1.5, "E3", 0.70),
                          (2.0, "G2", 0.84), (2.5, "D3", 0.64), (3.0, "E3", 0.78), (3.5, "D3", 0.66)]:
            t_pandeiro.seek(b0 + off)
            t_pandeiro.add(p, 0.25, v)
    for bar in range(16):
        b0 = S2 + bar * 4.5
        for off, p, v in [(0.0, "E2", 0.84), (0.5, "B2", 0.64), (1.5, "E2", 0.80), (2.0, "B2", 0.66), (3.0, "E2", 0.84), (3.5, "B2", 0.68)]:
            t_pandeiro.seek(b0 + off)
            t_pandeiro.add(p, 0.25, v)
    for bar in range(18):
        b0 = S5 + bar * 4
        for off, p, v in [(0.0, "G2", 0.86), (0.5, "D3", 0.62), (1.0, "G2", 0.76), (1.5, "E3", 0.70),
                          (2.0, "G2", 0.84), (2.5, "D3", 0.64), (3.0, "E3", 0.78), (3.5, "D3", 0.66)]:
            t_pandeiro.seek(b0 + off)
            t_pandeiro.add(p, 0.25, v)
    for bar in range(11):
        b0 = S6 + bar * 4.5
        for off, p, v in [(0.0, "G2", 0.86), (0.5, "D3", 0.64), (1.5, "G2", 0.82), (2.0, "D3", 0.68), (3.0, "G2", 0.86), (3.5, "D3", 0.70)]:
            t_pandeiro.seek(b0 + off)
            t_pandeiro.add(p, 0.25, v)

    # Bata Yoruba hourglass talking drum: steady S2, S3 & S5
    for bar in range(16):
        b0 = S2 + bar * 4.5
        for off, p, v in [(0.0, "E2", 0.88), (1.5, "B2", 0.82), (2.5, "E2", 0.78), (3.0, "C3", 0.84), (4.0, "B2", 0.76)]:
            t_bata.seek(b0 + off)
            t_bata.add(p, 0.35, v)
    for start_b, n_bars in [(S3, 16), (S5, 18)]:
        for bar in range(n_bars):
            b0 = start_b + bar * 4
            for off, p, v in [(0.0, "G2", 0.90), (1.25, "D3", 0.80), (2.0, "G2", 0.84), (2.75, "C3", 0.78), (3.0, "D3", 0.86)]:
                t_bata.seek(b0 + off)
                t_bata.add(p, 0.25, v)

    # Cuban grenadilla rosewood Claves (classic 3-2 Son clave): S1, S3, S5 & S6
    for start_b, n_bars in [(S1, 16), (S3, 16), (S5, 18)]:
        for bar in range(0, n_bars, 2):
            b0 = start_b + bar * 4
            for off in [0.0, 1.5, 3.0, 5.0, 6.0]:
                t_claves.seek(b0 + off)
                t_claves.add("D5", 0.25, 0.86)
    for bar in range(11):
        b0 = S6 + bar * 4.5
        for off in [0.0, 1.5, 3.0]:
            t_claves.seek(b0 + off)
            t_claves.add("D5", 0.25, 0.82)

    # ------------------------------------------------------------------
    # 3. TUBEBOX STUDIO RIGS (fatso, overstayer, distressor) ON BASS, ORGAN & KICK/SNARE
    # ------------------------------------------------------------------
    t_bass = Lane()
    t_organ = Lane()
    t_kit = Lane()

    # Electric Bass (+ FATSO Sr. tape/transformer chest warmth): chronological S1, S2, S3, S5, S6
    for bar in range(16):
        b0 = S1 + bar * 4
        r = ["G1", "D2", "E1", "C2"][bar % 4]
        t_bass.seek(b0)
        t_bass.add(r, 1.5, 0.88)
        t_bass.add(r, 1.0, 0.80)
        t_bass.add(r, 1.5, 0.86)
    for bar in range(16):
        b0 = S2 + bar * 4.5
        r = ["E1", "C2", "A1", "B1"][bar % 4]
        t_bass.seek(b0)
        t_bass.add(r, 1.5, 0.86)
        t_bass.add(r, 1.5, 0.80)
        t_bass.add(r, 1.4, 0.84)
    for bar in range(16):
        b0 = S3 + bar * 4
        r = ["G1", "F1", "C2", "D2"][bar % 4]
        t_bass.seek(b0)
        t_bass.add(r, 1.5, 0.88)
        t_bass.add(r, 1.0, 0.80)
        t_bass.add(r, 1.5, 0.86)
    for bar in range(18):
        b0 = S5 + bar * 4
        r = ["G1", "D2", "E1", "C2"][bar % 4]
        t_bass.seek(b0)
        t_bass.add(r, 1.5, 0.88)
        t_bass.add(r, 1.0, 0.80)
        t_bass.add(r, 1.5, 0.86)
    for bar in range(11):
        b0 = S6 + bar * 4.5
        r = ["G1", "F1", "C2", "D2"][bar % 4]
        t_bass.seek(b0)
        t_bass.add(r, 1.5, 0.88)
        t_bass.add(r, 1.5, 0.80)
        t_bass.add(r, 1.4, 0.84)
    t_bass.seek(S6 + 49.5)
    t_bass.add("G1", 3.5, 0.66)

    # Combo Organ (+ Overstayer M-A-S discrete harmonic tilt): steady per-bar pads
    g_ch = ["G3,B3,D4,F#4", "D3,F#3,A3,C#4", "E3,G3,B3,D4", "C3,E3,G3,B3"]
    mixo_ch = ["G3,B3,D4,F4", "F3,A3,C4,E4", "C3,E3,G3,B3", "D3,F#3,A3,C4"]
    for bar in range(16):
        t_organ.seek(S1 + bar * 4)
        t_organ.add(g_ch[bar % 4], 3.8, 0.64)
    for bar in range(16):
        b0 = S3 + bar * 4
        ch = mixo_ch[bar % 4]
        t_organ.seek(b0)
        t_organ.add(ch, 1.5, 0.70)
        t_organ.seek(b0 + 2.0)
        t_organ.add(ch, 1.5, 0.64)
    for i in range(4):
        t_organ.seek(S4 + i * 12)
        t_organ.add(ab_ch[i], 11.2, 0.16)
    for bar in range(18):
        t_organ.seek(S5 + bar * 4)
        t_organ.add(g_ch[bar % 4], 3.8, 0.68)
    for bar in range(11):
        t_organ.seek(S6 + bar * 4.5)
        t_organ.add(g_ch[bar % 4], 4.2, 0.68)

    # Drumbox TR-808 (+ EL8 Distressor smash): S1, S3, S5, S6 (rests in S2 pure-Latin 9/8 & S4 hushed valley)
    for bar in range(16):
        b0 = S1 + bar * 4
        for off, p, v in [(0.0, "C2", 0.96), (0.5, "F#4", 0.56), (1.0, "D3", 0.92), (1.5, "F#4", 0.52),
                          (2.0, "C2", 0.94), (2.5, "F#4", 0.58), (3.0, "D3", 0.94), (3.5, "A4", 0.62)]:
            t_kit.seek(b0 + off)
            t_kit.add(p, 0.25, v)
    for bar in range(16):
        b0 = S3 + bar * 4
        for off, p, v in [(0.0, "C2", 0.96), (0.5, "F#4", 0.56), (1.0, "D3", 0.92), (1.5, "F#4", 0.52),
                          (2.0, "C2", 0.94), (2.5, "F#4", 0.58), (3.0, "D3", 0.94), (3.5, "A4", 0.62)]:
            t_kit.seek(b0 + off)
            t_kit.add(p, 0.25, v)
    for bar in range(18):
        b0 = S5 + bar * 4
        for off, p, v in [(0.0, "C2", 0.96), (0.5, "F#4", 0.56), (1.0, "D3", 0.92), (1.5, "F#4", 0.52),
                          (2.0, "C2", 0.94), (2.5, "F#4", 0.58), (3.0, "D3", 0.94), (3.5, "A4", 0.62)]:
            t_kit.seek(b0 + off)
            t_kit.add(p, 0.25, v)
    for bar in range(11):
        b0 = S6 + bar * 4.5
        for off, p, v in [(0.0, "C2", 0.92), (1.0, "F#4", 0.54), (1.5, "D3", 0.88), (2.5, "F#4", 0.52),
                          (3.0, "C2", 0.90), (3.5, "D3", 0.84), (4.0, "A4", 0.58)]:
            t_kit.seek(b0 + off)
            t_kit.add(p, 0.25, v)

    return {
        "meta": {
            "title": "G-Major Motorik — Afro-Cuban & Brazilian Percussion, Boutique Micro-Loopers & Studio Tube Saturators",
            "artist": "chirpers",
            "album": "Demo Tape",
            "track": 5,
        },
        "about": (
            "Demo Tape t5 v3 (live z103 pin a75d439a): keeps t5's 6-movement Motorik-Carnival "
            "380-beat form (132 bpm 4/4 G Major -> 108 bpm 9/8 E Harmonic Minor -> 148 bpm 4/4 "
            "G Mixolydian -> 84 bpm 3/4 hushed Ab Lydian valley -> 132 bpm 4/4 reprise -> "
            "108 bpm 9/8 finale; ~195.4 s) while showcasing all 3 newly live z103 engines and "
            "all 15 modes: 5 new libguard-clean glitchbox-* patches (microcosm, mood, tensor, "
            "countto5, kaoss) plus inline latinperc x5 (timbales, agogo, pandeiro, bata, claves) "
            "and inline tubebox x5 (vulture, distressor, fatso, overstayer, ampex351)."
        ),
        "event_stable": True,
        "tempo": [
            {"at": "0b", "bpm": 132, "meter": "4/4"},
            {"at": f"{S2}b", "bpm": 108, "meter": "9/8"},
            {"at": f"{S3}b", "bpm": 148, "meter": "4/4"},
            {"at": f"{S4}b", "bpm": 84, "meter": "3/4"},
            {"at": f"{S5}b", "bpm": 132, "meter": "4/4"},
            {"at": f"{S6}b", "bpm": 108, "meter": "9/8"},
        ],
        "tracks": [
            # --- 1. GLITCHBOX (5 NEW libguard-CLEAN PATCHES) + TUBEBOX (vulture, ampex351) ---
            {
                "name": "glitchbox-microcosm-motorik",
                "gain": "-4.6dB",
                "pan": -0.14,
                "auto": {
                    "act": {"points": pts_list([(0, 0.44), (48, 0.78), (280, 0.84), (355, 0.36)])},
                },
                "patch": {
                    "extends": "glitchbox-microcosm",
                    "fx": [{
                        "type": "glitchbox", "kind": "microcosm",
                        "activity": {"value": 0.38, "mod": [{"src": "auto.act", "amount": 0.46}]},
                        "size": 0.46, "tone": 0.78, "pitch": 0.78, "spread": 0.80, "mix": 0.58,
                    }],
                },
                "score": t_micro.finish(),
            },
            {
                "name": "glitchbox-mood-sanctuary",
                "gain": "-5.2dB",
                "pan": 0.16,
                "patch": {"extends": "glitchbox-mood"},
                "score": t_mood.finish(),
            },
            {
                "name": "glitchbox-tensor-vulture",
                "gain": "-4.8dB",
                "pan": 0.20,
                "auto": {
                    "drv": {"points": pts_list([(64, 0.42), (120, 0.84), (275, 0.88)])},
                },
                "patch": {
                    "extends": "glitchbox-tensor",
                    "fx": [
                        "glitchbox kind=tensor activity=0.66 size=0.44 tone=0.76 pitch=0.74 spread=0.78 mix=0.56",
                        {
                            "type": "tubebox", "kind": "vulture",
                            "drive": {"value": 0.36, "mod": [{"src": "auto.drv", "amount": 0.54}]},
                            "bias": 0.58, "tone": 0.72, "lowcut": 0.22, "spread": 0.58, "mix": 0.88,
                        },
                    ],
                },
                "score": t_tensor.finish(),
            },
            {
                "name": "glitchbox-countto5-halo",
                "gain": "-6.0dB",
                "pan": -0.24,
                "patch": {"extends": "glitchbox-countto5"},
                "score": t_ct5.finish(),
            },
            {
                "name": "glitchbox-kaoss-ampex351",
                "gain": "-5.0dB",
                "pan": -0.18,
                "patch": {
                    "extends": "glitchbox-kaoss",
                    "fx": [
                        "glitchbox kind=kaoss activity=0.72 size=0.40 tone=0.78 pitch=0.68 spread=0.78 mix=0.56",
                        "tubebox kind=ampex351 drive=0.64 bias=0.48 tone=0.70 lowcut=0.16 spread=0.54 mix=0.90",
                    ],
                },
                "score": t_kaoss.finish(),
            },

            # --- 2. LATINPERC (ALL 5 AFRO-CUBAN & BRAZILIAN INSTRUMENTS INLINE) ---
            {
                "name": "latinperc-timbales-drive",
                "gain": "-3.2dB",
                "pan": -0.22,
                "auto": {
                    "stk": {"points": pts_list([(0, 0.34), (56, 0.82), (168, 0.88), (340, 0.76)])},
                },
                "patch": {
                    "synth": {
                        "layers": [{"type": "latinperc", "latinperc": {
                            "kind": "timbales", "rim": 0.76, "room": 0.36, "spread": 0.72,
                            "stroke": {"value": 0.30, "mod": [{"src": "auto.stk", "amount": 0.60}]},
                            "tone": 0.72, "damp": 0.14,
                        }}],
                        "amp": "a=1ms d=180ms s=0.55 r=120ms",
                    },
                },
                "score": t_timbales.finish(),
            },
            {
                "name": "latinperc-agogo-bells",
                "gain": "-4.6dB",
                "pan": 0.26,
                "patch": {
                    "synth": {
                        "layers": [{"type": "latinperc", "latinperc": {
                            "kind": "agogo", "rim": 0.78, "room": 0.34, "spread": 0.74,
                            "stroke": 0.56, "tone": 0.78, "damp": 0.12,
                        }}],
                        "amp": "a=1ms d=200ms s=0.55 r=140ms",
                    },
                },
                "score": t_agogo.finish(),
            },
            {
                "name": "latinperc-pandeiro-samba",
                "gain": "-3.6dB",
                "pan": 0.18,
                "patch": {
                    "synth": {
                        "layers": [{"type": "latinperc", "latinperc": {
                            "kind": "pandeiro", "rim": 0.74, "room": 0.32, "spread": 0.70,
                            "stroke": 0.52, "tone": 0.74, "damp": 0.16,
                        }}],
                        "amp": "a=1ms d=170ms s=0.52 r=110ms",
                    },
                },
                "score": t_pandeiro.finish(),
            },
            {
                "name": "latinperc-bata-talking",
                "gain": "-3.4dB",
                "pan": -0.16,
                "patch": {
                    "synth": {
                        "layers": [{"type": "latinperc", "latinperc": {
                            "kind": "bata", "rim": 0.68, "room": 0.38, "spread": 0.68,
                            "stroke": 0.48, "tone": 0.66, "damp": 0.14,
                        }}],
                        "amp": "a=1ms d=200ms s=0.56 r=140ms",
                    },
                },
                "score": t_bata.finish(),
            },
            {
                "name": "latinperc-claves-son",
                "gain": "-4.8dB",
                "pan": 0.22,
                "patch": {
                    "synth": {
                        "layers": [{"type": "latinperc", "latinperc": {
                            "kind": "claves", "rim": 0.72, "room": 0.36, "spread": 0.70,
                            "stroke": 0.58, "tone": 0.80, "damp": 0.10,
                        }}],
                        "amp": "a=1ms d=140ms s=0.45 r=90ms",
                    },
                },
                "score": t_claves.finish(),
            },

            # --- 3. TUBEBOX STUDIO RIGS (fatso, overstayer, distressor) ---
            {
                "name": "ebass-fatso-foundation",
                "gain": "-2.6dB",
                "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{"type": "ebass", "ebass": {
                            "kind": "pbass", "attack": 0.54, "body": 0.68, "spread": 0.22,
                            "tone": 0.62, "growl": 0.36, "mute": 0.10,
                        }}],
                        "amp": "a=4ms d=180ms s=0.84 r=160ms",
                    },
                    "fx": ["tubebox kind=fatso drive=0.62 bias=0.46 tone=0.64 lowcut=0.08 spread=0.34 mix=0.88"],
                },
                "score": t_bass.finish(),
            },
            {
                "name": "comboorgan-overstayer-chords",
                "gain": "-5.4dB",
                "pan": 0.12,
                "patch": {
                    "synth": {
                        "layers": [{"type": "comboorgan", "comboorgan": {
                            "kind": "philicorda", "perc": 0.46, "drive": 0.34, "spread": 0.74,
                            "drawbar": 0.66, "vibrato": 0.42, "swell": 0.76,
                        }}],
                        "amp": "a=10ms d=200ms s=0.82 r=240ms",
                    },
                    "fx": ["tubebox kind=overstayer drive=0.60 bias=0.52 tone=0.72 lowcut=0.20 spread=0.56 mix=0.86"],
                },
                "score": t_organ.finish(),
            },
            {
                "name": "drumbox-distressor-motorik",
                "gain": "-1.6dB",
                "pan": 0.0,
                "patch": {
                    "extends": "drumbox-tr808",
                    "fx": ["tubebox kind=distressor drive=0.68 bias=0.56 tone=0.70 lowcut=0.14 spread=0.48 mix=0.84"],
                },
                "score": t_kit.finish(),
            },
        ],
        "master": {
            "gain": "0.0dB",
            "fx": [
                "gain gain=-1.2dB",
                "filter kind=hp cutoff=30Hz",
                "filter kind=lowshelf cutoff=180Hz gain=3.0dB",
                "filter kind=peak cutoff=850Hz q=0.6 gain=-2.6dB",
                "filter kind=highshelf cutoff=5400Hz gain=-1.8dB",
                "limiter ceiling=-1.2dB",
            ],
        },
    }


def main() -> None:
    song = build_song()
    out = json.dumps(song, indent=2) + "\n"
    OUT.write_text(out)
    print(f"Wrote {OUT} ({len(out)} bytes, {END} beats, {len(song['tracks'])} tracks)")


if __name__ == "__main__":
    main()
