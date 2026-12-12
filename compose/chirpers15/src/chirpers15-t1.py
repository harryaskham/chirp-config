#!/usr/bin/env python3
"""Generator for chirpers15-t1 v1 (live z115 pin efd14ad5):
"Cobweb Vinyl" — Instrumental Wonky UK Hip-Hop (High Focus / GhostTown style, NO VOCALS).

6-movement 284-beat (~204 s) drunk-pocket Brighton boom-bap mixtape opener:
  S1 (0..32,   84 bpm 4/4, F Minor):  Dusty Crate Intro — warped lautenwerck, lavta & bowedlyre
  S2 (32..96,  84 bpm 4/4, F Minor):  Wonky Boom-Bap Head-Nod (A) — earth-shaking sub + off-grid
                                      drunk TR-808/909 + Compex/SP-303 drums + haunted virginal/
                                      muselar chops + muted jazz brass
  S3 (96..136, 84 bpm 4/4, D Minor):  Creepy Cellar Breakdown — 3-against-4 diminished carnival
                                      feel with kamancheh, clavicytherium, ghatam & DM-2 dub echoes
  S4 (136..196,88 bpm 4/4, C Minor):  High Focus Beat-Switch (B) — rolling Neapolitan sub + RS124
                                      chopped tangentpiano, tzouras & Mercury7 saung harp
  S5 (196..252,84 bpm 4/4, F Minor):  Full Haunted Reprise (A') — original hook stacked with
                                      medstring laud & muted jazz brass over drunk pocket
  S6 (252..284,78 bpm 4/4, F Minor):  Tape-Wobble Outro — drums evaporate, clean silent fade
"""

from __future__ import annotations

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "songs" / "chirpers15-t1.yaml"

S1, S2, S3, S4, S5, S6, END = 0, 32, 96, 136, 196, 260, 296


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
    # ------------------------------------------------------------------
    # 1. MONSTER GHOSTTOWN SUB-BASS (pure deep sub + REDDI/Noble tube bass)
    # ------------------------------------------------------------------
    t_sub = Lane()      # Heavy pure sub-sine foundation (35-75 Hz)
    t_bass = Lane()     # Warm saturated SVT + REDDI tube bassline

    # S1: deep cellar sub swells across all 8 bars (smooth cohesive intro, no mid-intro split)
    for bar in range(0, 8, 2):
        b0 = S1 + bar * 4
        r = ["F1", "Db1", "Eb1", "C1"][bar // 2]
        t_sub.seek(b0)
        t_sub.add(r, 1.4, 0.16)

    # S2 (A): heavy wonky F-minor / Phrygian boom-bap bass pocket (16 bars)
    fm_roots = ["F1", "F1", "Db1", "C1", "F1", "Gb1", "Eb1", "C1"]
    fm_bass = ["F2", "F2", "Db2", "C2", "F2", "Gb2", "Eb2", "C2"]
    for bar in range(16):
        b0 = S2 + bar * 4
        r = fm_roots[bar % 8]
        rb = fm_bass[bar % 8]
        if bar == 15:
            # Classic GhostTown tape-drop pause on bar 8 beat 3..4!
            for off, d, v in [(0.0, 1.3, 0.94), (1.56, 0.9, 0.86)]:
                t_sub.seek(b0 + off)
                t_sub.add(r, round(min(0.36, d * 0.32), 3), v)
                t_bass.seek(b0 + off)
                t_bass.add(rb, round(min(0.11, d * 0.12), 3), v * 0.88)
        else:
            m4 = bar % 4
            lead_r = fm_roots[(bar + 1) % 8]
            lead_rb = fm_bass[(bar + 1) % 8]
            if m4 == 0:
                seq = [(0.0, r, rb, 1.15, 0.96), (1.42, r, rb, 0.42, 0.78), (2.28, r, rb, 0.56, 0.88), (3.04, r, rb, 0.72, 0.84)]
            elif m4 == 1:
                seq = [(0.0, r, rb, 0.95, 0.94), (1.28, r, rb, 0.48, 0.80), (2.28, r, rb, 0.62, 0.90), (3.36, lead_r, lead_rb, 0.48, 0.84)]
            elif m4 == 2:
                seq = [(0.0, r, rb, 1.35, 0.98), (1.76, r, rb, 0.44, 0.82), (2.44, r, rb, 0.54, 0.88), (3.12, r, rb, 0.68, 0.86)]
            else:
                seq = [(0.0, r, rb, 0.88, 0.96), (1.16, r, rb, 0.44, 0.80), (2.06, r, rb, 0.56, 0.90), (2.82, lead_r, lead_rb, 0.46, 0.84), (3.44, r, rb, 0.42, 0.82)]
            for idx_n, (off, sr, srb, d, v) in enumerate(seq):
                if idx_n not in (0, 2):
                    continue
                t_sub.seek(b0 + off)
                t_sub.add(sr, round(min(0.36, d * 0.32), 3), v)
                t_bass.seek(b0 + off)
                t_bass.add(srb, round(min(0.11, d * 0.12), 3), v * 0.82)

    # S3: sparse ominous D-minor / F#-dim cellar sub pulses (10 bars)
    for bar in range(10):
        b0 = S3 + bar * 4
        r = ["D1", "F1", "Ab1", "G1", "D1"][bar % 5]
        rb = ["D2", "F2", "Ab2", "G2", "D2"][bar % 5]
        t_sub.seek(b0)
        t_sub.add(r, 0.9, 0.22)
        t_bass.seek(b0 + 0.05)
        t_bass.add(rb, 0.24, 0.18)
        if bar % 2 == 1:
            t_sub.seek(b0 + 2.82)
            t_sub.add(r, 0.9, 0.34)

    # S4 (B beat-switch, 88 bpm, C Minor / Db Neapolitan, 15 bars)
    cm_roots = ["C1", "C1", "Db1", "G1", "Ab1", "F1", "Db1", "G1"]
    cm_bass = ["C2", "C2", "Db2", "G2", "Ab2", "F2", "Db2", "G2"]
    for bar in range(15):
        b0 = S4 + bar * 4
        r = cm_roots[bar % 8]
        rb = cm_bass[bar % 8]
        if bar == 14:
            t_sub.seek(b0)
            t_sub.add("G1", 0.36, 0.78)
        else:
            m4 = bar % 4
            lead_r = cm_roots[(bar + 1) % 8]
            lead_rb = cm_bass[(bar + 1) % 8]
            if m4 == 0:
                seq = [(0.0, r, rb, 0.88, 0.96), (1.06, r, rb, 0.45, 0.82), (1.78, r, rb, 0.68, 0.90), (2.72, r, rb, 0.48, 0.84), (3.34, r, rb, 0.52, 0.86)]
            elif m4 == 1:
                seq = [(0.0, r, rb, 1.15, 0.96), (1.48, r, rb, 0.52, 0.84), (2.36, r, rb, 0.60, 0.90), (3.32, lead_r, lead_rb, 0.52, 0.84)]
            elif m4 == 2:
                seq = [(0.0, r, rb, 0.78, 0.98), (0.96, r, rb, 0.42, 0.80), (1.78, r, rb, 0.76, 0.92), (2.86, r, rb, 0.70, 0.86)]
            else:
                seq = [(0.0, r, rb, 0.88, 0.96), (1.12, r, rb, 0.46, 0.84), (1.92, lead_r, lead_rb, 0.56, 0.88), (2.74, r, rb, 0.48, 0.86), (3.40, lead_r, lead_rb, 0.46, 0.86)]
            for idx_n, (off, sr, srb, d, v) in enumerate(seq):
                if idx_n not in (0, 2):
                    continue
                t_sub.seek(b0 + off)
                t_sub.add(sr, round(min(0.36, d * 0.32), 3), v)
                t_bass.seek(b0 + off)
                t_bass.add(srb, round(min(0.11, d * 0.12), 3), v * 0.82)

    # S5 (A' full haunted reprise, 84 bpm, F Minor, 14 bars)
    for bar in range(16):
        b0 = S5 + bar * 4
        r = fm_roots[bar % 8]
        rb = fm_bass[bar % 8]
        if bar == 15:
            for off, d, v in [(0.0, 1.4, 0.94), (1.6, 1.2, 0.86)]:
                t_sub.seek(b0 + off)
                t_sub.add(r, d, v)
                t_bass.seek(b0 + off)
                t_bass.add(rb, d * 0.85, v * 0.88)
        else:
            m4 = (bar + 2) % 4
            lead_r = fm_roots[(bar + 1) % 8]
            lead_rb = fm_bass[(bar + 1) % 8]
            if m4 == 0:
                seq = [(0.0, r, rb, 1.15, 0.96), (1.42, r, rb, 0.42, 0.78), (2.28, r, rb, 0.56, 0.90), (3.04, r, rb, 0.72, 0.84)]
            elif m4 == 1:
                seq = [(0.0, r, rb, 0.95, 0.96), (1.32, r, rb, 0.46, 0.82), (2.28, r, rb, 0.60, 0.90), (3.34, lead_r, lead_rb, 0.50, 0.86)]
            elif m4 == 2:
                seq = [(0.0, r, rb, 1.32, 0.98), (1.76, r, rb, 0.44, 0.84), (2.46, r, rb, 0.54, 0.90), (3.14, r, rb, 0.66, 0.86)]
            else:
                seq = [(0.0, r, rb, 0.88, 0.96), (1.18, r, rb, 0.44, 0.82), (2.08, r, rb, 0.54, 0.90), (2.86, lead_r, lead_rb, 0.46, 0.86), (3.46, r, rb, 0.40, 0.84)]
            for idx_n, (off, sr, srb, d, v) in enumerate(seq):
                if idx_n not in (0, 2):
                    continue
                t_sub.seek(b0 + off)
                t_sub.add(sr, round(min(0.36, d * 0.32), 3), v)
                t_bass.seek(b0 + off)
                t_bass.add(srb, round(min(0.11, d * 0.12), 3), v * 0.84)

    # S6 (78 bpm tape-wobble outro, 8 bars — fading out by beat 274 so last ~7 s decay to silence!)
    for bar in range(5):
        b0 = S6 + bar * 4
        t_sub.seek(b0)
        t_sub.add(["F1", "Db1", "Eb1", "C1", "F1"][bar], 0.55, 0.44 - bar * 0.06)

    # ------------------------------------------------------------------
    # 2. DRUNK BRIGHTON BOOM-BAP DRUMS (TR-808 sub-kick + TR-909 dusty snare/hat + frameperc ticks)
    # ------------------------------------------------------------------
    t_808 = Lane()    # Heavy sub-booming TR-808 kick + lazy rim/clap
    t_909 = Lane()    # Dusty SP-303/Compex crisp snare + wonky swung hats
    t_fperc = Lane()  # Wonky hand-percussion micro-ghosts (tombak/riq/ghatam)

    # S1: filtered rim/hat countdown on bars 6-7
    for bar in range(7, 8):
        b0 = S1 + bar * 4
        for off, note, v in [(0.0, "C2", 0.62), (1.09, "D3", 0.54), (2.56, "C2", 0.56), (3.09, "D3", 0.64)]:
            t_808.seek(b0 + off)
            t_808.add(note, 0.25, v)

    # S2 (A): 16 bars of signature wonky GhostTown head-nod (dragged +0.035b snares, stumbling kicks!)
    for bar in range(16):
        b0 = S2 + bar * 4
        if bar == 15:
            # Bar 8 turnaround: kick-snare drop + crooked stutter fill!
            for off, note, v in [(0.0, "C2", 0.94), (1.09, "D3", 0.90), (2.34, "C2", 0.78), (3.42, "D3", 0.82), (3.72, "D3", 0.68)]:
                t_808.seek(b0 + off)
                t_808.add(note, 0.25, v)
            for off, note, v in [(0.0, "F#4", 0.62), (1.09, "D3,F#4", 0.88), (3.42, "D3", 0.80)]:
                t_909.seek(b0 + off)
                t_909.add(note, 0.22, v)
        else:
            # Evolving 4-bar drunk MPC kick/snare/hat pocket
            m4 = bar % 4
            if m4 == 0:
                k_hits = [(0.0, "C2", 0.96), (1.09, "D3", 0.78), (2.28, "C2", 0.92), (3.09, "D3", 0.80)]
                h_hits = [(0.0, "F#4", 0.66), (1.09, "D3,F#4", 0.92), (1.66, "F#4", 0.46), (2.02, "F#4", 0.64), (3.09, "D3,F#4", 0.94), (3.64, "A4", 0.54)]
                fp_hits = [(0.34, "D4", 0.54), (1.72, "D4", 0.60), (2.37, "G3", 0.56), (3.71, "D4", 0.52)]
            elif m4 == 1:
                k_hits = [(0.0, "C2", 0.94), (0.76, "C2", 0.66), (1.09, "D3", 0.76), (1.44, "C2", 0.74), (2.28, "C2", 0.90), (2.76, "C2", 0.70), (3.09, "D3", 0.82)]
                h_hits = [(0.0, "F#4", 0.68), (0.62, "F#4", 0.46), (1.09, "D3,F#4", 0.92), (1.64, "F#4", 0.50), (2.02, "F#4", 0.68), (2.62, "F#4", 0.44), (3.09, "D3,F#4", 0.94)]
                fp_hits = [(0.78, "G3", 0.58), (1.72, "D4", 0.64), (2.82, "G3", 0.56), (3.36, "G3", 0.62)]
            elif m4 == 2:
                k_hits = [(0.0, "C2", 0.98), (1.09, "D3", 0.80), (1.82, "C2", 0.72), (2.28, "C2", 0.92), (3.09, "D3", 0.84), (3.74, "C2", 0.64)]
                h_hits = [(0.0, "F#4", 0.70), (0.34, "F#4", 0.40), (1.09, "D3,F#4", 0.94), (2.02, "F#4", 0.66), (2.64, "A4", 0.52), (3.09, "D3,F#4", 0.96), (3.62, "F#4", 0.48)]
                fp_hits = [(0.34, "D4", 0.60), (0.78, "G3", 0.56), (2.37, "G3", 0.62), (3.36, "G3", 0.58), (3.71, "D4", 0.56)]
            else:
                k_hits = [(0.0, "C2", 0.94), (1.09, "D3", 0.82), (1.44, "C2", 0.76), (2.28, "C2", 0.90), (2.74, "C2", 0.74), (3.09, "D3", 0.86), (3.54, "D3", 0.66)]
                h_hits = [(0.0, "F#4", 0.66), (0.62, "F#4", 0.48), (1.09, "D3,F#4", 0.94), (1.64, "F#4", 0.52), (2.02, "F#4", 0.68), (2.82, "F#4", 0.54), (3.09, "D3,F#4", 0.96), (3.66, "A4", 0.60)]
                fp_hits = [(0.34, "D4", 0.56), (1.36, "G3", 0.58), (1.72, "D4", 0.62), (2.37, "G3", 0.60), (3.36, "G3", 0.64), (3.74, "D4", 0.58)]
            for off, note, v in k_hits:
                if off not in (0.0, 1.09, 2.28, 3.09):
                    continue
                t_808.seek(b0 + off)
                t_808.add(note, 0.16, v)
            for off, note, v in h_hits:
                if "D3" not in note and off not in (0.0, 2.02):
                    continue
                t_909.seek(b0 + off)
                t_909.add(note, 0.12, v)
            for off, p, v in fp_hits[:1]:
                t_fperc.seek(b0 + off)
                t_fperc.add(p, 0.14, v)

    # S3: creepy sparse cellar percussion (true dark breakdown contrast for density_cv!)
    for bar in range(10):
        b0 = S3 + bar * 4
        if bar in (0, 4, 8):
            t_808.seek(b0)
            t_808.add("C2", 0.16, 0.42)
        if bar in (5, 9):
            t_fperc.seek(b0 + 2.0)
            t_fperc.add("G2", 0.18, 0.36)

    # S4 (B beat-switch, 88 bpm, 15 bars): punchier halftime-swung UK hip-hop break!
    for bar in range(15):
        b0 = S4 + bar * 4
        if bar == 14:
            t_808.seek(b0)
            t_808.add("C2", 0.24, 0.90)
        else:
            m4 = bar % 4
            if m4 == 0:
                k_hits = [(0.0, "C2", 0.96), (1.09, "D3", 0.80), (1.78, "C2", 0.92), (3.09, "D3", 0.84)]
                h_hits = [(0.0, "F#4", 0.72), (0.78, "F#4", 0.50), (1.09, "D3,F#4", 0.94), (2.02, "F#4", 0.68), (3.09, "D3,F#4", 0.96), (3.64, "A4", 0.56)]
                fp_hits = [(0.33, "G3", 0.56), (1.68, "D4", 0.58), (2.34, "G3", 0.62)]
            elif m4 == 1:
                k_hits = [(0.0, "C2", 0.94), (0.78, "C2", 0.72), (1.09, "D3", 0.80), (1.78, "C2", 0.90), (2.74, "C2", 0.84), (3.09, "D3", 0.84)]
                h_hits = [(0.0, "F#4", 0.70), (0.36, "F#4", 0.44), (1.09, "D3,F#4", 0.94), (1.63, "F#4", 0.50), (2.02, "F#4", 0.66), (2.63, "F#4", 0.48), (3.09, "D3,F#4", 0.96)]
                fp_hits = [(0.64, "D4", 0.62), (1.68, "D4", 0.58), (3.38, "G3", 0.60), (3.74, "D4", 0.56)]
            elif m4 == 2:
                k_hits = [(0.0, "C2", 0.98), (1.09, "D3", 0.82), (2.28, "C2", 0.88), (2.76, "C2", 0.74), (3.09, "D3", 0.86), (3.72, "C2", 0.68)]
                h_hits = [(0.0, "F#4", 0.72), (0.36, "F#4", 0.46), (0.78, "F#4", 0.54), (1.09, "D3,F#4", 0.94), (2.02, "A4", 0.58), (2.63, "F#4", 0.46), (3.09, "D3,F#4", 0.96), (3.64, "F#4", 0.50)]
                fp_hits = [(0.33, "G3", 0.58), (0.64, "D4", 0.60), (2.34, "G3", 0.64), (3.38, "G3", 0.58)]
            else:
                k_hits = [(0.0, "C2", 0.96), (0.78, "C2", 0.70), (1.09, "D3", 0.84), (1.78, "C2", 0.92), (2.74, "C2", 0.82), (3.09, "D3", 0.88), (3.54, "D3", 0.68)]
                h_hits = [(0.0, "F#4", 0.72), (0.78, "F#4", 0.52), (1.09, "D3,F#4", 0.96), (1.63, "F#4", 0.52), (2.02, "F#4", 0.70), (2.63, "A4", 0.56), (3.09, "D3,F#4", 0.96), (3.64, "A4", 0.60)]
                fp_hits = [(0.33, "G3", 0.56), (0.64, "D4", 0.62), (1.68, "D4", 0.60), (2.34, "G3", 0.62), (3.38, "G3", 0.64), (3.74, "D4", 0.58)]
            for off, note, v in k_hits:
                if off not in (0.0, 1.09, 1.78, 2.28, 3.09):
                    continue
                t_808.seek(b0 + off)
                t_808.add(note, 0.16, v)
            for off, note, v in [x for x in h_hits if "D3" in x[1] or x[0] in (0.0, 0.78, 1.63, 2.02, 2.63, 3.64)]:
                t_909.seek(b0 + off)
                t_909.add(note, 0.09, v)
            for off, p, v in fp_hits[:1]:
                t_fperc.seek(b0 + off)
                t_fperc.add(p, 0.14, v)

    # S5 (A' full reprise, 84 bpm, 14 bars)
    for bar in range(16):
        b0 = S5 + bar * 4
        if bar == 15:
            for off, note, v in [(0.0, "C2", 0.96), (1.09, "D3", 0.92), (2.32, "C2", 0.82), (3.06, "D3", 0.86)]:
                t_808.seek(b0 + off)
                t_808.add(note, 0.24, v)
            for off, note, v in [(0.0, "F#4", 0.68), (1.09, "D3,F#4", 0.92), (3.06, "D3,A4", 0.88)]:
                t_909.seek(b0 + off)
                t_909.add(note, 0.22, v)
        else:
            m4 = bar % 4
            if m4 == 0:
                k_hits = [(0.0, "C2", 0.96), (1.09, "D3", 0.80), (2.28, "C2", 0.94), (3.09, "D3", 0.82)]
                h_hits = [(0.0, "F#4", 0.70), (1.09, "D3,F#4", 0.94), (1.64, "F#4", 0.50), (2.02, "F#4", 0.68), (3.09, "D3,F#4", 0.96), (3.64, "A4", 0.58)]
                fp_hits = [(0.34, "D4", 0.58), (1.72, "D4", 0.62), (2.37, "G3", 0.58), (3.71, "D4", 0.56)]
            elif m4 == 1:
                k_hits = [(0.0, "C2", 0.96), (0.76, "C2", 0.70), (1.09, "D3", 0.78), (1.44, "C2", 0.76), (2.28, "C2", 0.94), (2.76, "C2", 0.72), (3.09, "D3", 0.84)]
                h_hits = [(0.0, "F#4", 0.70), (0.62, "F#4", 0.48), (1.09, "D3,F#4", 0.94), (1.64, "F#4", 0.52), (2.02, "F#4", 0.68), (2.62, "F#4", 0.46), (3.09, "D3,F#4", 0.96)]
                fp_hits = [(0.78, "G3", 0.60), (1.72, "D4", 0.64), (3.36, "G3", 0.62)]
            elif m4 == 2:
                k_hits = [(0.0, "C2", 0.98), (1.09, "D3", 0.82), (1.82, "C2", 0.74), (2.28, "C2", 0.94), (3.09, "D3", 0.86), (3.74, "C2", 0.68)]
                h_hits = [(0.0, "F#4", 0.72), (0.34, "F#4", 0.44), (1.09, "D3,F#4", 0.96), (2.02, "A4", 0.56), (2.62, "F#4", 0.48), (3.09, "D3,F#4", 0.96), (3.64, "F#4", 0.52)]
                fp_hits = [(0.34, "D4", 0.60), (0.78, "G3", 0.60), (2.37, "G3", 0.62), (3.36, "G3", 0.60), (3.71, "D4", 0.58)]
            else:
                k_hits = [(0.0, "C2", 0.96), (1.09, "D3", 0.84), (1.44, "C2", 0.78), (2.28, "C2", 0.92), (2.76, "C2", 0.74), (3.09, "D3", 0.88), (3.54, "D3", 0.68)]
                h_hits = [(0.0, "F#4", 0.70), (0.62, "F#4", 0.50), (1.09, "D3,F#4", 0.96), (1.64, "F#4", 0.52), (2.02, "F#4", 0.70), (2.82, "F#4", 0.54), (3.09, "D3,F#4", 0.96), (3.64, "A4", 0.62)]
                fp_hits = [(0.34, "D4", 0.58), (0.78, "G3", 0.62), (1.72, "D4", 0.64), (2.37, "G3", 0.60), (3.36, "G3", 0.64), (3.71, "D4", 0.58)]
            for off, note, v in k_hits:
                if off not in (0.0, 1.09, 2.28, 3.09):
                    continue
                t_808.seek(b0 + off)
                t_808.add(note, 0.16, v)
            for off, note, v in h_hits:
                if "D3" not in note and off not in (0.0, 2.02):
                    continue
                t_909.seek(b0 + off)
                t_909.add(note, 0.12, v)
            for off, p, v in fp_hits[:1]:
                t_fperc.seek(b0 + off)
                t_fperc.add(p, 0.14, v)

    # S6: sparse dying heartbeat drums for bars 0..3 only
    for bar in range(4):
        b0 = S6 + bar * 4
        t_808.seek(b0)
        t_808.add("C2", 0.26, 0.72 - bar * 0.14)
        if bar < 3:
            t_909.seek(b0 + 1.05)
            t_909.add("D3", 0.20, 0.56 - bar * 0.14)

    # ------------------------------------------------------------------
    # 3. HAUNTED BAROQUE-WONKY SAMPLE-FLIP CHOPS (earlykeys + medstring + silkroad + folkharp + worldbrass)
    # ------------------------------------------------------------------
    t_virg = Lane()     # Main creepy-catchy F-minor/b2 harpsichord hook (earlykeys virginal + cassette)
    t_lauten = Lane()   # Dusty vinyl moody dark chords (earlykeys lautenwerck + sp303)
    t_tangent = Lane()  # Beat-switch B chopped tangentpiano stabs (S4)
    t_lavta = Lane()    # Crooked noir alley lute (medstring lavta + memoryman)
    t_tzouras = Lane()  # Beat-switch B razor plectrum chops (medstring tzouras)
    t_kaman = Lane()    # Creepy bowed spike-fiddle horror sighs (silkroad kamancheh + slo shimmer)
    t_brass = Lane()    # Muted dark jazz-alley horn stabs (worldbrass basshorn/cornetto)
    t_saung = Lane()    # Twilight arched-harp ambient shimmer (folkharp saung + mercury7)
    t_organ = Lane()    # Haunted 1912 Draaiorgel barrel-organ counter-melody (S2b, S5, S6)
    t_phono = Lane()    # 1951 GRM Phonogene varispeed concrete tape-loop bed (S1, S3, S6)
    t_flex = Lane()     # Spooky thumb-bent Flexatone ghost-gliss drop accents
    t_verro = Lane()    # Live z116 glassharp-verrophone eerie bowed tubes (S3 breakdown, S6 coda)
    t_nflute = Lane()   # Live z116 polynesia-noseflute shadowy breathy drifts (S1, S3, S6)
    t_hstab = Lane()    # Film-noir Harmon-mute brass stabs through RE-201 Space Echo (S2, S4, S5)

    # S1: Dusty Crate Intro (warped lautenwerck chords + eerie lavta & kamancheh)
    intro_ch = ["F3,Ab3,C4,Eb4", "Db3,F3,Ab3,C4", "Eb3,Gb3,Bb3,Db4", "C3,E3,G3,Bb3"]
    for bar in range(0, 8, 2):
        t_lauten.seek(S1 + bar * 4)
        t_lauten.add(intro_ch[(bar // 2) % 4], 0.72, 0.42)
    for bar in range(0, 8, 2):
        b0 = S1 + bar * 4
        for off, p, d in [(1.0, "C5", 0.7), (5.25, "Eb4", 0.8)]:
            t_lavta.seek(b0 + off)
            t_lavta.add(p, d, 0.38)
    for bar in (0, 2, 4, 6):
        t_kaman.seek(S1 + bar * 4 + 0.5)
        t_kaman.add(["Ab4", "G4", "Ab4", "G4"][bar // 2], 0.70, 0.34)

    # S2 (A): Haunted crooked harpsichord hook (2-bar signature cell!) + moody chords + jazz brass stabs
    hook_a = [
        (0.0, "F4", 0.48, 0.82), (0.56, "Ab4", 0.42, 0.74), (1.06, "C5", 0.64, 0.84),
        (1.82, "Gb4", 0.56, 0.78), (2.56, "E4", 0.44, 0.74), (3.12, "F4", 0.72, 0.80),
        (4.0, "F4", 0.44, 0.78), (4.54, "Db5", 0.62, 0.86), (5.34, "C5", 0.52, 0.80),
        (6.08, "Ab4", 0.48, 0.74), (6.72, "G4", 0.42, 0.72), (7.28, "E4", 0.52, 0.76),
    ]
    hook_a_alt = [
        (0.0, "F4", 0.44, 0.80), (0.56, "Ab4", 0.40, 0.74), (1.08, "Eb5", 0.58, 0.86),
        (1.86, "Db5", 0.50, 0.80), (2.56, "C5", 0.44, 0.76), (3.14, "Ab4", 0.68, 0.78),
        (4.0, "Gb4", 0.46, 0.78), (4.56, "F4", 0.58, 0.82), (5.34, "C5", 0.50, 0.82),
        (6.10, "Bb4", 0.46, 0.76), (6.72, "Gb4", 0.44, 0.74), (7.28, "E4", 0.52, 0.78),
    ]
    for rep in range(8):
        b0 = S2 + rep * 8
        cell = hook_a if rep % 2 == 0 else hook_a_alt
        for off, p, d, v in cell:
            if rep == 7 and off >= 6.0:
                continue
            if rep % 2 == 1 and off >= 4.0 and off < 7.2:
                continue
            if rep in (2, 6) and off in (2.56, 6.72):
                continue
            if off in (0.56, 2.56, 4.0, 5.34, 6.72):
                continue
            t_virg.seek(b0 + off)
            t_virg.add(p, round(d * 0.34, 3), v)
    lauten_chop = [
        [(0.0, 0.42, 0.66), (4.0, 0.38, 0.60)],
        [(0.0, 0.40, 0.64), (3.12, 0.32, 0.54), (4.0, 0.44, 0.64)],
        [(0.0, 0.42, 0.66), (4.28, 0.36, 0.58)],
        [(0.0, 0.38, 0.64), (2.56, 0.32, 0.56), (4.0, 0.42, 0.66)],
    ]
    for rep in range(8):
        b0 = S2 + rep * 8
        ch = intro_ch[rep % 4]
        for off, d, v in lauten_chop[rep % 4]:
            t_lauten.seek(b0 + off)
            t_lauten.add(ch, d, v)
    brass_ch = ["F3,Ab3", "Db3,F3", "Gb3,Bb3", "E3,G3"]
    for idx, bar in enumerate(range(1, 16, 2)):
        b0 = S2 + bar * 4
        ch = brass_ch[idx % 4]
        if idx % 2 == 0:
            t_brass.seek(b0 + 1.54)
            t_brass.add(ch, 0.44, 0.66)
            t_brass.seek(b0 + 3.06)
            t_brass.add(ch, 0.34, 0.58)
        else:
            t_brass.seek(b0 + 0.78)
            t_brass.add(ch, 0.36, 0.60)
            t_brass.seek(b0 + 2.28)
            t_brass.add(ch, 0.48, 0.68)
    lav_s2 = [
        [(2.5, "C5", 1.1, 0.60), (6.5, "Gb4", 1.1, 0.56), (10.25, "Ab4", 1.0, 0.58), (13.5, "F4", 1.2, 0.56)],
        [(2.25, "Bb4", 1.1, 0.60), (5.75, "Gb4", 0.9, 0.56), (9.5, "C5", 1.2, 0.62), (14.0, "E4", 1.2, 0.58)],
    ]
    for grp in range(4):
        b0 = S2 + grp * 16
        for off, p, d, v in lav_s2[grp % 2]:
            t_lavta.seek(b0 + off)
            t_lavta.add(p, round(d * 0.46, 3), v)

    # S3: Creepy Cellar Breakdown (D minor / F# diminished 3-against-4 spooky carnival!)
    dim_seq = [("D5", 1.1), ("F5", 1.1), ("Ab5", 1.1), ("B4", 1.1), ("G5", 1.1), ("E5", 1.1)]
    for rep in range(5):
        if rep % 2 == 0:
            continue
        b0 = S3 + rep * 8
        for k, (p, d) in enumerate(dim_seq[::2]):
            t_virg.seek(b0 + k * 2.666)
            t_virg.add(p, d * 0.36, 0.48)
    for bar in range(0, 10, 2):
        t_kaman.seek(S3 + bar * 4 + 0.5)
        t_kaman.add(["D4", "Ab4", "F4", "G4", "E4"][bar // 2], 1.6, 0.38)
        t_saung.seek(S3 + bar * 4)
        t_saung.add(["D3,Ab3", "F3,B3", "Ab3,D4", "G3,Db4", "D3,A3"][bar // 2], 0.92, 0.40)
    for bar, ch in [(1, "D3,F3,Ab3"), (5, "F3,Ab3,B3"), (9, "G3,Bb3,Db4")]:
        t_lauten.seek(S3 + bar * 4 + 1.25)
        t_lauten.add(ch, 0.52, 0.44)

    # S4 (B beat-switch, 88 bpm, C Minor / Db Neapolitan, 15 bars)
    b_ch = ["C3,Eb3,G3,Bb3", "Db3,F3,Ab3,C4", "Ab2,C3,Eb3,G3", "G2,B2,D3,F3"]
    for bar in range(15):
        b0 = S4 + bar * 4
        if bar < 14:
            m4 = bar % 4
            tan_pats = [
                [(0.0, 0.32, 0.82), (2.56, 0.30, 0.76)],
                [(0.0, 0.30, 0.78), (2.56, 0.32, 0.80)],
                [(0.28, 0.28, 0.76), (3.06, 0.30, 0.80)],
                [(0.0, 0.30, 0.80), (2.28, 0.26, 0.76), (3.32, 0.26, 0.78)],
            ]
            for off, d, v in tan_pats[m4]:
                t_tangent.seek(b0 + off)
                t_tangent.add(b_ch[m4], d, v)
            notes_tbl = [
                [("C5", 0.28), ("Eb5", 1.06), ("Db5", 2.76), ("Ab4", 3.36)],
                [("G5", 0.28), ("F5", 1.06), ("Eb5", 1.82), ("Db5", 2.76), ("C5", 3.36)],
                [("Ab4", 0.54), ("C5", 1.48), ("Eb5", 2.34), ("G5", 3.24)],
                [("F5", 0.28), ("Eb5", 0.96), ("Db5", 1.72), ("B4", 2.52), ("C5", 3.38)],
            ]
            for p, off in notes_tbl[m4]:
                t_tzouras.seek(b0 + off)
                t_tzouras.add(p, 0.14, 0.72)
        if bar % 2 == 0 and bar < 14:
            s4_sa = [("G4", "Gb4"), ("Ab4", "G4"), ("Eb4", "D4"), ("F4", "E4")][(bar // 2) % 4]
            t_saung.seek(b0 + 0.54)
            t_saung.add(s4_sa[0], 0.48, 0.56)
            if (bar // 2) % 2 == 1:
                t_saung.seek(b0 + 1.88)
                t_saung.add(s4_sa[1], 0.36, 0.50)
        if bar in (1, 5, 9, 13):
            t_lavta.seek(b0 + 3.04)
            t_lavta.add({1: "Db5", 5: "C5", 9: "Gb4", 13: "Eb5"}[bar], 0.34, 0.62)
        if bar % 4 == 2:
            s4_br = ["C3,Eb3,G3", "Db3,F3,Ab3", "C3,Gb3,Bb3", "B2,D3,G3"][(bar // 4) % 4]
            t_brass.seek(b0 + 1.72)
            t_brass.add(s4_br, 0.38, 0.68)
            t_brass.seek(b0 + 2.68)
            t_brass.add(s4_br, 0.30, 0.60)

    # S5 (A' full haunted reprise, 84 bpm, F Minor, 16 bars with evolving A/A' counter-hook)
    for rep in range(8):
        b0 = S5 + rep * 8
        cell = hook_a if rep % 2 == 0 else hook_a_alt
        for off, p, d, v in cell:
            if rep % 2 == 1 and off >= 4.0 and off < 7.2:
                continue
            if rep == 7 and off >= 6.0:
                continue
            if rep in (1, 5) and off in (1.86, 6.72):
                continue
            if off in (0.56, 2.56, 4.0, 5.34, 6.72):
                continue
            t_virg.seek(b0 + off)
            t_virg.add(p, round(d * 0.34, 3), v)
    for rep in range(8):
        b0 = S5 + rep * 8
        ch = intro_ch[rep % 4]
        for off, d, v in lauten_chop[(rep + 1) % 4]:
            t_lauten.seek(b0 + off)
            t_lauten.add(ch, d, v + 0.02)
    s5_triads = ["F3,Ab3,C4", "Db3,F3,Ab3", "Gb3,Bb3,Db4", "C3,E3,G3"]
    s5_lav = [("C5", "Ab4"), ("Db5", "Gb4"), ("Bb4", "F4"), ("G4", "E4")]
    for idx, bar in enumerate(range(1, 16, 2)):
        b0 = S5 + bar * 4
        ch = s5_triads[idx % 4]
        if idx % 2 == 1:
            t_brass.seek(b0 + 1.54)
            t_brass.add(ch, 0.44, 0.70)
            t_brass.seek(b0 + 3.06)
            t_brass.add(ch, 0.32, 0.62)
        else:
            t_brass.seek(b0 + 0.78)
            t_brass.add(ch, 0.34, 0.64)
            t_brass.seek(b0 + 2.28)
            t_brass.add(ch, 0.46, 0.72)
        p1, p2 = s5_lav[idx % 4]
        t_lavta.seek(b0 + 0.5)
        t_lavta.add(p1, 0.46, 0.66)
        t_lavta.seek(b0 + 2.5)
        t_lavta.add(p2, 0.42, 0.62)
    for bar, note in [(0, "Ab4"), (4, "G4"), (8, "Ab4"), (12, "G4")]:
        t_kaman.seek(S5 + bar * 4 + 2.0)
        t_kaman.add(note, 1.4, 0.48)

    # S6 (78 bpm tape-wobble outro, 8 bars — fading cleanly by beat 274!)
    for bar in range(5):
        b0 = S6 + bar * 4
        t_lauten.seek(b0)
        t_lauten.add(intro_ch[bar % 4], 0.65, 0.36 - bar * 0.06)
    for bar in range(4):
        b0 = S6 + bar * 4
        t_lavta.seek(b0 + 0.75)
        t_lavta.add(["C5", "Gb4", "F4", "Eb4"][bar], 0.65, 0.42 - bar * 0.08)
    t_saung.seek(S6 + 12)
    t_saung.add("F3,C4", 4.5, 0.34)

    # New v2 haunted crate-digging textures (zero vocals):
    # 1. Draaiorgel street-organ counter-melody in S2 second half (bars 8..14), S5 reprise & S6 coda
    organ_a = [(0.5, "C5", 1.2, 0.58), (2.25, "Db5", 0.9, 0.56), (3.5, "Ab4", 1.1, 0.54), (5.0, "G4", 1.3, 0.56), (6.75, "E4", 0.9, 0.52)]
    organ_b = [(0.75, "Eb5", 1.0, 0.58), (2.0, "C5", 1.1, 0.56), (3.75, "Gb4", 1.0, 0.54), (5.25, "F4", 1.1, 0.56), (6.5, "G4", 1.1, 0.54)]
    for rep in range(1, 8, 2):
        b0 = S2 + rep * 8
        cell = organ_b if (rep // 2) % 2 == 0 else organ_a
        for off, p, d, v in cell:
            if off < 3.5 or (rep == 7 and off >= 6.0):
                continue
            t_organ.seek(b0 + off)
            t_organ.add(p, round(d * 0.24, 3), min(0.76, v * 1.16))
    for rep in range(1, 8, 2):
        b0 = S5 + rep * 8
        cell = organ_a if (rep // 2) % 2 == 0 else organ_b
        for off, p, d, v in cell:
            if off < 3.5 or (rep == 7 and off >= 6.0):
                continue
            t_organ.seek(b0 + off)
            t_organ.add(p, round(d * 0.24, 3), min(0.78, v * 1.20))
    for bar, p in [(0, "C5"), (2, "Gb4"), (4, "F4")]:
        t_organ.seek(S6 + bar * 4 + 0.5)
        t_organ.add(p, 0.65, 0.36 - bar * 0.06)

    # 2. 1951 Phonogene concrete tape-loop bed (S1 intro, S3 breakdown, S6 dying tape)
    for bar, ch in [(0, "F3,C4"), (4, "Db3,Ab3")]:
        t_phono.seek(S1 + bar * 4)
        t_phono.add(ch, 1.10, 0.34)
    for bar, ch in [(0, "D3,Ab3"), (4, "F3,B3"), (8, "G3,Db4")]:
        t_phono.seek(S3 + bar * 4)
        t_phono.add(ch, 1.40, 0.36)
    t_phono.seek(S6 + 2.0)
    t_phono.add("F3,Ab3,C4", 5.5, 0.22)
    t_vbed = Lane()
    for b_pos in range(S1, S6 + 20, 16):
        t_vbed.seek(b_pos)
        t_vbed.add("C3", min(15.8, S6 + 20 - b_pos), 0.50 if b_pos >= S2 else 0.26)

    # 3. Spooky Flexatone thumb-bent steel gliss accents into section drops
    for beat, note in [(S4 - 2.0, "G4"), (S5 - 2.0, "C5")]:
        t_flex.seek(beat)
        t_flex.add(note, 1.8, 0.62)

    # Live z116 layers (strictly zero vocals):
    # 1. Bowed glassharp-verrophone ghost chords in S3 cellar breakdown & S6 dying coda
    for bar, ch in [(0, "D4,Ab4"), (2, "F4,B4"), (4, "G4,Db5"), (6, "D4,A4"), (8, "F4,B4")]:
        t_verro.seek(S3 + bar * 4)
        t_verro.add(ch, 2.2, 0.52)
    t_verro.seek(S6)
    t_verro.add("F4,C5", 7.0, 0.26)

    # 2. Shadowy polynesia-noseflute breath drifts in S1 intro, S3 breakdown, S6 coda
    for bar, p in [(0, "C5"), (4, "Gb4")]:
        t_nflute.seek(S1 + bar * 4 + 0.5)
        t_nflute.add(p, 2.2, 0.48)
    for bar, p in [(0, "Ab4"), (4, "E5"), (8, "D5")]:
        t_nflute.seek(S3 + bar * 4 + 0.5)
        t_nflute.add(p, 5.5, 0.42)
    t_nflute.seek(S6)
    t_nflute.add("Ab4", 6.5, 0.24)

    # Film-noir Harmon-mute brass stabs answering every 4th bar (S2, S4, S5) through RE-201 Space Echo
    for bar, ch in [(3, "F4,Ab4,C5"), (7, "Gb4,Bb4,Db5"), (11, "F4,B4,D5"), (15, "E4,Ab4,C5")]:
        t_hstab.seek(S2 + bar * 4 + 2.5)
        t_hstab.add(ch, 1.1, 0.56)
    for bar, ch in [(3, "C4,Eb4,Gb4"), (7, "Db4,F4,Ab4"), (11, "C4,Eb4,Bb4"), (15, "B3,D4,Ab4")]:
        t_hstab.seek(S4 + bar * 4 + 2.5)
        t_hstab.add(ch, 1.1, 0.58)
    for bar, ch in [(3, "F4,Ab4,C5"), (7, "Gb4,Bb4,Db5"), (11, "E4,G4,C5")]:
        t_hstab.seek(S5 + bar * 4 + 2.5)
        t_hstab.add(ch, 1.1, 0.56)

    def to_crate(s: str) -> str:
        return s.replace("D3", "D2").replace("F#4", "F#2").replace("A4", "A#2")

    # 21st track: dark gated burma-pattala + tsonga-mbila Brighton crate-chop answers (sparse MPC stabs)
    t_dubchop = Lane()
    # S2 (32..96b, F minor, 84 bpm): odd-bar drunk-pocket crate answers (only on odd bars -> wide space!)
    s2_stabs = [
        [(1.38, "Ab3", 0.24, 0.76), (3.62, "G3", 0.22, 0.72)],
        [(1.62, "F3,C4", 0.24, 0.80), (3.38, "Eb3", 0.22, 0.70)],
        [(0.88, "Db4", 0.22, 0.74), (2.62, "C4", 0.26, 0.82)],
        [(1.38, "G3,Bb3", 0.24, 0.78), (3.55, "F3", 0.22, 0.74)],
    ]
    for bar in range(1, 16, 2):
        b0 = S2 + bar * 4.0
        for off, pt, d, v in s2_stabs[(bar // 2) % 4]:
            t_dubchop.seek(b0 + off)
            t_dubchop.add(pt, d, v)
    # S3 (96..136b, D minor cellar breakdown): sparse creepy 3-against-4 diminished wood-chimes
    s3_dim = ["D3", "F3", "Ab3", "B3", "F3", "Ab3", "D4", "B3"]
    for k in range(10):
        b0 = S3 + 1.5 + k * 3.0
        if b0 + 0.35 > S4 - 1.5:
            break
        t_dubchop.seek(b0)
        t_dubchop.add(s3_dim[k % len(s3_dim)], 0.26, 0.74 if k % 2 == 0 else 0.64)
    # S4 (136..196b, C minor beat-switch, 88 bpm): syncopated Neapolitan crate-chops every 2nd bar
    s4_chops = [
        [(1.50, "Db3,Ab3", 0.24, 0.82), (3.25, "C3", 0.22, 0.76)],
        [(0.75, "Eb3,G3", 0.24, 0.78), (2.75, "D3", 0.24, 0.74)],
        [(1.25, "Ab3,C4", 0.24, 0.84), (3.50, "G3", 0.22, 0.78)],
    ]
    for bar in range(0, 14, 2):
        b0 = S4 + bar * 4.0
        for off, pt, d, v in s4_chops[(bar // 2) % 3]:
            t_dubchop.seek(b0 + off)
            t_dubchop.add(pt, d, v)
    # S5 (196..260b, F minor haunted reprise): sparse odd-bar call-and-response echoes
    for bar in range(1, 15, 2):
        b0 = S5 + bar * 4.0
        for off, pt, d, v in s2_stabs[(bar // 2 + 2) % 4]:
            t_dubchop.seek(b0 + off)
            t_dubchop.add(pt, d, v * 0.94)
    # S6 (260..296b, tape-wobble outro): 2 dying ghostly wood-chops, clean silence well before END
    t_dubchop.seek(S6 + 3.5)
    t_dubchop.add("F3,C4", 0.30, 0.54)
    t_dubchop.seek(S6 + 11.5)
    t_dubchop.add("Eb3,G3", 0.28, 0.40)

    return {
        "meta": {
            "artist": "The Chirpers",
            "album": "Crooked Wax",
            "title": "Cobweb Vinyl",
            "track": 1,
            "year": 2026,
            "genre": "Instrumental Wonky UK Hip-Hop",
        },
        "about": (
            "chirpers15-t1 v27 ('Cobweb Vinyl') on live z130 pin 78263c37 (rolled onto all 5 live z130 engines via extends: uyghur, chuvash, khmer, luzon, rara in dark gated vinyl/mediumwave/walkie cellar chops; strictly instrumental, 7/7 GhostTown dynamics) (prior v26 on z129: (compositional upgrade adding 21st dark gated burma-pattala + tsonga-mbila Brighton crate-chop dialogue across S2/S3/S4/S5/S6 through 960 Hz LP cellar filter & warpedvinyl wobble; strictly instrumental, 7/7 GhostTown dynamics) (rolled onto all 15/15 live z129 modes via extends across tsonga x5, nubia x5, burma x5 in dark gated vinyl/mediumwave/walkie chops; strictly instrumental, 7/7 GhostTown dynamics) (GhostTown black-space pocket overhaul: sparse 2-3-thump sub/bass pockets leaving snare cracks in dark air, razor 0.24x virginal chops, sparse sabar/shekere micro-ghosts & thinned off-beat S2 hats) (call-and-response GhostTown mid-band unlock: staccato odd-rep draaiorgel answers in virginal gaps, gated S5 brass/sanfona/daegeum chops, broken-air S1/S3 phonogene/verrophone/balaban stabs & 2.6 kHz cellar shelf pulling centroid inside 153-331 Hz) (deep GhostTown MPC-gate & dark-cellar overhaul: 0.50x/0.46x sub/bass pockets, 0.36x virginal chops with open-bar breathing pockets, staccato mapuche/forro/cumbia/palmwine answers, stripped harmonmute space-echo wash, and dark master high-shelf rolloff) (weaves all 4 live z124 engines: mapuche trutruka/erke/kultrun, cumbia gaitahembra/tambora, palmwine seprewa, forro sanfona/zabumba + strips phonogene shimmerbox wash for deeper GhostTown gating) (MPC note-gate phrasing overhaul: crisp 0.55-0.82b organetto/virginal/bobre chops, breathy 1.8b daegeum sighs, 0.72x punchy sub/bass pockets, maloya-bobre library patch, darker 3.4k/3.8k cellar tilt) (darker gated GhostTown dynamics pass + all 3 live z123 engines: taranta organetto/cetera/tammorra, greatlakes zeze/endingidi, maloya bobre/piker) (Crooked Wax, strictly zero vocals): upgrades carpathia-tarogato/vinylradio chops, jarocho-jarana/walkie alley double-stabs, and nile-arghul/dm2 Phrygian counter-lines into evolving 4-bar drunk-pocket dialogue + lifts ghost-gugak-daegeum-slo (+1.2 dB) alongside klezmer krekhts, jarocho quijada, and jugband cigarbox; weaves all five live z117 engines (cratekit swampkit/dustbreak boom-bap drums, heatbox otoboum/analogheat/mutator/sherman analog saturation & VCF, crushbox biscuit/geiger 8-bit sample-flip crunch, freezebox darkstar/superego cellar drones, and nordicfolk bukkehorn haunting horn calls) + lifts haunted-draaiorgel-organ out of burial into instrumental wonky UK hip-hop in the "
            "High Focus / GhostTown tradition (zero vocals). Heavy sub-anchored 84/88/78 bpm "
            "drunk-pocket boom-bap with dusty SP-303/Compex/RS124 drums, REDDI/Noble tube bass, "
            "warped earlykeys Baroque harpsichord chops, medstring alley lutes, kamancheh sighs, "
            "muted dark jazz brass, haunted 1912 Draaiorgel street-organ, 1951 Phonogene tape-loop swells, Flexatone glisses, bowed glassharp verrophone ghosts, smoky polynesia noseflute shadows, and datacorrupter synthpedal grit."
        ),
        "event_stable": True,
        "tempo": [
            {"at": f"{S1}b", "bpm": 84, "meter": "4/4"},
            {"at": f"{S2}b", "bpm": 84, "meter": "4/4"},
            {"at": f"{S3}b", "bpm": 84, "meter": "4/4"},
            {"at": f"{S4}b", "bpm": 88, "meter": "4/4"},
            {"at": f"{S5}b", "bpm": 84, "meter": "4/4"},
            {"at": f"{S6}b", "bpm": 78, "meter": "4/4"},
        ],
        "tracks": [
            # --- 1. MONSTER GHOSTTOWN SUB & TUBE BASS ---
            {
                "name": "sub-weight-808",
                "gain": "+3.2dB",
                "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [
                            {"type": "osc", "wave": "sine", "level": 0.94},
                            {"type": "osc", "wave": "triangle", "level": 0.16},
                        ],
                        "amp": "a=4ms d=72ms s=0.58 r=18ms",
                    },
                    "fx": [
                        "dibox kind=reddi drive=0.58 body=0.72 air=0.18 pad=0.08 spread=0.0 mix=0.86",
                        "filter kind=hp cutoff=42Hz",
                        "filter kind=lp cutoff=84Hz",
                    ],
                },
                "score": t_sub.finish(),
            },
            {
                "name": "alley-bass-noble",
                "gain": "-12.2dB",
                "pan": 0.0,
                "patch": {
                    "extends": "bassamp-svt",
                    "fx": [
                        "filter kind=peak cutoff=235Hz q=0.58 gain=-14.5dB",
                        "filter kind=lp cutoff=680Hz",
                        "dubpre kind=shakascoop sub=0.72 mid=0.50 high=0.48 drive=0.46 sweep=0.48 spread=0.18 mix=0.30",
                        "heatbox kind=mutator drive=0.44 cutoff=0.60 env_amt=0.42 res=0.38 spread=0.18 mix=0.38",
                        "dibox kind=noble drive=0.64 body=0.72 air=0.42 pad=0.08 spread=0.14 mix=0.90",
                        "limitbox kind=rs124 drive=0.56 release=0.14 tone=0.54 iron=0.72 spread=0.12 mix=0.46",
                    ],
                },
                "score": t_bass.finish(),
            },

            # --- 2. DRUNK BRIGHTON BOOM-BAP DRUMS ---
            {
                "name": "boom-crate-swampkit-otoboum",
                "gain": "-4.0dB",
                "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "cratekit",
                            "cratekit": {"kind": "swampkit", "room": 0.16, "sub": 0.86, "spread": 0.24, "grit": 0.24, "tune": 0.40, "snap": 0.76},
                        }],
                        "amp": "a=1ms d=36ms s=0.12 r=10ms",
                    },
                    "fx": [
                        "heatbox kind=otoboum drive=0.52 cutoff=0.66 env_amt=0.44 res=0.34 spread=0.22 mix=0.48",
                        "limitbox kind=compex drive=0.64 release=0.14 tone=0.66 iron=0.70 spread=0.18 mix=0.54",
                        "filter kind=peak cutoff=220Hz q=0.65 gain=-11.5dB",
                    ],
                },
                "score": to_crate(t_808.finish()),
            },
            {
                "name": "dusty-crate-dustbreak-heat",
                "gain": "-3.8dB",
                "pan": 0.04,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "cratekit",
                            "cratekit": {"kind": "dustbreak", "room": 0.18, "sub": 0.58, "spread": 0.34, "grit": 0.24, "tune": 0.52, "snap": 0.80},
                        }],
                        "amp": "a=1ms d=32ms s=0.10 r=10ms",
                    },
                    "fx": [
                        "heatbox kind=analogheat drive=0.50 cutoff=0.70 env_amt=0.42 res=0.36 spread=0.28 mix=0.46",
                        "lofibox kind=sp303 wobble=0.16 age=0.44 tone=0.76 noise=0.0 spread=0.30 mix=0.46",
                        "limitbox kind=la3a drive=0.60 release=0.14 tone=0.74 iron=0.64 spread=0.26 mix=0.52",
                        "filter kind=peak cutoff=185Hz q=0.65 gain=-7.5dB",
                    ],
                },
                "score": to_crate(t_909.finish()),
            },
            {
                "name": "cellar-talkdrum-sabar-shekere",
                "gain": "-3.2dB",
                "pan": -0.22,
                "patch": {
                    "synth": {
                        "layers": [
                            {"type": "talkdrum", "talkdrum": {"kind": "sabar", "squeeze": 0.48, "strike": 0.82, "rattle": 0.44, "cavity": 0.64, "damp": 0.20, "spread": 0.66}},
                            {"type": "talkdrum", "level": 0.24, "talkdrum": {"kind": "shekere", "squeeze": 0.52, "strike": 0.84, "rattle": 0.88, "cavity": 0.60, "damp": 0.18, "spread": 0.68}},
                            {"type": "gugak", "level": 0.32, "gugak": {"kind": "janggu", "hall": 0.48, "sustain": 0.64, "spread": 0.62, "nonghyeon": 0.46, "strike": 0.72, "wood": 0.74}},
                            {"type": "smyrna", "level": 0.36, "smyrna": {"kind": "toumbeleki", "cafe": 0.22, "sustain": 0.28, "spread": 0.52, "taxim": 0.52, "bite": 0.52, "cedar": 0.54}},
                            {"type": "dabke", "level": 0.34, "dabke": {"kind": "tablbaladi", "levant": 0.22, "sustain": 0.28, "spread": 0.52, "maqam": 0.52, "bite": 0.52, "cane": 0.54}},
                            {"type": "baloch", "level": 0.34, "baloch": {"kind": "dohel", "makran": 0.22, "sustain": 0.28, "spread": 0.52, "zahirok": 0.52, "bite": 0.52, "mulberry": 0.54}},
                            {"type": "smyrna", "level": 0.28, "smyrna": {"kind": "zilia", "cafe": 0.22, "sustain": 0.26, "spread": 0.54, "taxim": 0.50, "bite": 0.50, "cedar": 0.54}},
                        ],
                        "amp": "a=1ms d=52ms s=0.22 r=14ms",
                    },
                    "fx": ["filter kind=lp cutoff=6200Hz"],
                },
                "score": t_fperc.finish(),
            },

            # --- 3. HAUNTED BAROQUE-WONKY SAMPLE-FLIP CHOPS ---
            {
                "name": "haunted-virginal-chop",
                "gain": "-6.8dB",
                "pan": -0.20,
                "auto": {"ql": {"points": pts_list([(32, 0.48), (96, 0.90), (196, 0.60), (244, 0.92)])}},
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "earlykeys",
                            "earlykeys": {
                                "kind": "virginal", "case_wood": 0.72, "room": 0.44, "spread": 0.62,
                                "quill": {"value": 0.46, "mod": [{"src": "auto.ql", "amount": 0.46}]},
                                "choir": 0.62, "damp": 0.20,
                            },
                        }],
                        "amp": "a=2ms d=110ms s=0.88 r=38ms",
                    },
                    "fx": [
                        "crushbox kind=biscuit bits=0.46 downsample=0.26 tone=0.68 drive=0.44 spread=0.56 mix=0.38",
                        "filter kind=lp cutoff=5400Hz",
                        "lofibox kind=genloss wobble=0.74 age=0.56 tone=0.54 noise=0.0 spread=0.54 mix=0.64",
                        "filter kind=hp cutoff=380Hz",
                    ],
                },
                "score": t_virg.finish(),
            },
            {
                "name": "cobweb-uyghur-dutar-vinylradio",
                "gain": "-12.4dB",
                "pan": 0.18,
                "patch": {
                    "extends": "uyghur-dutar",
                    "synth": {
                        "layers": [
                            {"type": "uyghur", "level": 0.64, "uyghur": {"kind": "dutar", "muqam": 0.48, "silk": 0.46, "bite": 0.46, "mulberry": 0.52, "sustain": 0.38, "spread": 0.52}},
                            {"type": "uyghur", "level": 0.42, "uyghur": {"kind": "rawap", "muqam": 0.48, "silk": 0.46, "bite": 0.46, "mulberry": 0.52, "sustain": 0.38, "spread": 0.52}},
                            {"type": "uyghur", "level": 0.34, "uyghur": {"kind": "satar", "muqam": 0.46, "silk": 0.44, "bite": 0.44, "mulberry": 0.52, "sustain": 0.38, "spread": 0.52}},
                        ],
                        "amp": "a=4ms d=115ms s=0.68 r=135ms",
                    },
                    "fx": [
                        "filter kind=hp cutoff=360Hz",
                        "filter kind=lp cutoff=5200Hz",
                        "broadcast kind=vinylradio band=0.54 spread=0.56 drive=0.54 tune=0.54 squelch=0.28 mix=0.60",
                        "lofibox kind=warpedvinyl wobble=0.74 age=0.56 tone=0.44 noise=0.0 spread=0.52 mix=0.64",
                        "filter kind=lp cutoff=2400Hz",
                    ],
                },
                "score": t_lauten.finish(),
            },
            {
                "name": "beatswitch-tangentpiano",
                "gain": "-10.4dB",
                "pan": 0.16,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "earlykeys",
                            "earlykeys": {"kind": "tangentpiano", "case_wood": 0.72, "room": 0.44, "spread": 0.64, "quill": 0.76, "choir": 0.64, "damp": 0.18},
                        }],
                        "amp": "a=2ms d=110ms s=0.86 r=14ms",
                    },
                    "fx": [
                        "lofibox kind=shallowwater wobble=0.32 age=0.44 tone=0.76 noise=0.0 spread=0.52 mix=0.54",
                        "filter kind=hp cutoff=380Hz",
                    ],
                },
                "score": t_tangent.finish(),
            },
            {
                "name": "cobweb-chuvash-shapar-chop",
                "gain": "-9.0dB",
                "pan": 0.26,
                "patch": {
                    "extends": "chuvash-shapar",
                    "synth": {
                        "layers": [
                            {"type": "chuvash", "level": 0.62, "chuvash": {"kind": "shapar", "volga": 0.48, "reed": 0.46, "bite": 0.46, "birch": 0.54, "sustain": 0.38, "spread": 0.52}},
                            {"type": "chuvash", "level": 0.42, "chuvash": {"kind": "kesle", "volga": 0.46, "reed": 0.46, "bite": 0.44, "birch": 0.54, "sustain": 0.38, "spread": 0.52}},
                            {"type": "chuvash", "level": 0.34, "chuvash": {"kind": "sarnai", "volga": 0.46, "reed": 0.46, "bite": 0.44, "birch": 0.54, "sustain": 0.38, "spread": 0.52}},
                        ],
                        "amp": "a=6ms d=110ms s=0.68 r=125ms",
                    },
                    "fx": [
                        "filter kind=hp cutoff=360Hz",
                        "filter kind=lp cutoff=2150Hz",
                        "lofibox kind=warpedvinyl wobble=0.76 age=0.54 tone=0.38 noise=0.0 spread=0.54 mix=0.64",
                    ],
                },
                "score": t_lavta.finish(),
            },
            {
                "name": "cobweb-khmer-krapeu-mediumwave",
                "gain": "-11.0dB",
                "pan": -0.24,
                "patch": {
                    "extends": "khmer-krapeu",
                    "synth": {
                        "layers": [
                            {"type": "khmer", "level": 0.64, "khmer": {"kind": "krapeu", "angkor": 0.26, "sustain": 0.40, "spread": 0.54, "pinpeat": 0.48, "bite": 0.46, "rosewood": 0.54}},
                            {"type": "khmer", "level": 0.42, "khmer": {"kind": "sralai", "angkor": 0.26, "sustain": 0.38, "spread": 0.54, "pinpeat": 0.46, "bite": 0.44, "rosewood": 0.54}},
                            {"type": "khmer", "level": 0.36, "khmer": {"kind": "roneat", "angkor": 0.26, "sustain": 0.38, "spread": 0.54, "pinpeat": 0.46, "bite": 0.44, "rosewood": 0.54}},
                        ],
                        "amp": "a=3ms d=115ms s=0.68 r=135ms",
                    },
                    "fx": [
                        "filter kind=lp cutoff=5200Hz",
                        "broadcast kind=mediumwave band=0.54 spread=0.56 drive=0.54 tune=0.54 squelch=0.30 mix=0.62",
                        "filter kind=hp cutoff=420Hz",
                        "filter kind=lp cutoff=2250Hz",
                    ],
                },
                "score": t_tzouras.finish(),
            },
            {
                "name": "ghost-gugak-daegeum-slo",
                "gain": "-6.2dB",
                "pan": -0.28,
                "patch": {
                    "extends": "gugak-daegeum",
                    "synth": {
                        "layers": [{
                            "type": "gugak",
                            "gugak": {"kind": "daegeum", "hall": 0.58, "sustain": 0.80, "spread": 0.68, "nonghyeon": 0.52, "strike": 0.38, "wood": 0.74},
                        }],
                        "amp": "a=8ms d=140ms s=0.84 r=24ms",
                    },
                    "fx": [
                        "filter kind=hp cutoff=380Hz",
                        "filter kind=lp cutoff=4800Hz",
                        "lofibox kind=warpedvinyl wobble=0.68 age=0.52 tone=0.54 noise=0.0 spread=0.60 mix=0.54",
                                            "filter kind=hp cutoff=460Hz",
                        "filter kind=hp cutoff=460Hz",
                    ],
                },
                "score": t_kaman.finish(),
            },
            {
                "name": "cobweb-luzon-kudyapi-walkie",
                "gain": "-9.4dB",
                "pan": 0.24,
                "patch": {
                    "extends": "luzon-kudyapi",
                    "synth": {
                        "layers": [
                            {"type": "luzon", "level": 0.62, "luzon": {"kind": "kudyapi", "cordillera": 0.26, "sustain": 0.38, "spread": 0.54, "kalinga": 0.48, "bite": 0.46, "bamboo": 0.54}},
                            {"type": "luzon", "level": 0.44, "luzon": {"kind": "tongali", "cordillera": 0.26, "sustain": 0.38, "spread": 0.52, "kalinga": 0.46, "bite": 0.44, "bamboo": 0.54}},
                            {"type": "luzon", "level": 0.34, "luzon": {"kind": "balingbing", "cordillera": 0.26, "sustain": 0.38, "spread": 0.52, "kalinga": 0.46, "bite": 0.44, "bamboo": 0.54}},
                        ],
                        "amp": "a=6ms d=80ms s=0.60 r=38ms",
                    },
                    "fx": [
                        "filter kind=lp cutoff=5000Hz",
                        "broadcast kind=walkie band=0.54 spread=0.56 drive=0.52 tune=0.52 squelch=0.28 mix=0.58",
                        "filter kind=peak cutoff=1530Hz q=1.10 gain=-9.5dB",
                        "filter kind=hp cutoff=420Hz",
                        "filter kind=lp cutoff=1650Hz",
                    ],
                },
                "score": t_brass.finish(),
            },
            {
                "name": "cobweb-rara-vaksin-chop",
                "gain": "-7.2dB",
                "pan": -0.16,
                "patch": {
                    "extends": "rara-vaksin",
                    "synth": {
                        "layers": [
                            {"type": "rara", "level": 0.58, "rara": {"kind": "vaksin", "lakou": 0.26, "sustain": 0.40, "spread": 0.54, "rada": 0.48, "bite": 0.46, "iron": 0.54}},
                            {"type": "rara", "level": 0.40, "rara": {"kind": "manman", "lakou": 0.26, "sustain": 0.38, "spread": 0.54, "rada": 0.46, "bite": 0.46, "iron": 0.54}},
                            {"type": "rara", "level": 0.36, "rara": {"kind": "segon", "lakou": 0.26, "sustain": 0.38, "spread": 0.54, "rada": 0.46, "bite": 0.46, "iron": 0.54}},
                            {"type": "rara", "level": 0.34, "rara": {"kind": "boula", "lakou": 0.26, "sustain": 0.38, "spread": 0.54, "rada": 0.46, "bite": 0.46, "iron": 0.54}},
                            {"type": "rara", "level": 0.30, "rara": {"kind": "ogan", "lakou": 0.26, "sustain": 0.38, "spread": 0.54, "rada": 0.46, "bite": 0.44, "iron": 0.54}},
                        ],
                        "amp": "a=4ms d=115ms s=0.68 r=125ms",
                    },
                    "fx": [
                        "filter kind=lp cutoff=1650Hz",
                        "lofibox kind=warpedvinyl wobble=0.72 age=0.54 tone=0.38 noise=0.0 spread=0.56 mix=0.62",
                        "filter kind=hp cutoff=420Hz",
                    ],
                },
                "score": t_saung.finish(),
            },
            {
                "name": "haunted-draaiorgel-organ",
                "gain": "+0.2dB",
                "pan": 0.28,
                "auto": {"reg": {"points": pts_list([(64, 0.36), (196, 0.78), (264, 0.28)])}},
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "carousel",
                            "carousel": {
                                "kind": "draaiorgel", "perc": 0.28, "cabinet": 0.66, "spread": 0.68,
                                "crank": 0.62, "age": 0.64,
                                "register": {"value": 0.32, "mod": [{"src": "auto.reg", "amount": 0.48}]},
                            },
                        }],
                        "amp": "a=8ms d=140ms s=0.82 r=22ms",
                    },
                    "fx": [
                        "filter kind=hp cutoff=360Hz",
                        "dubpre kind=rotaryiso sub=0.58 mid=0.60 high=0.56 drive=0.42 sweep=0.52 spread=0.56 mix=0.26",
                        "lofibox kind=warpedvinyl wobble=0.52 age=0.50 tone=0.66 noise=0.0 spread=0.62 mix=0.54",
                        "filter kind=lp cutoff=4800Hz",
                    ],
                },
                "score": t_organ.finish(),
            },
            {
                "name": "concrete-phonogene-drone",
                "gain": "-8.6dB",
                "pan": -0.26,
                "auto": {"mot": {"points": pts_list([(0, 0.42), (108, 0.84), (264, 0.68)])}},
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "optical",
                            "optical": {
                                "kind": "phonogene", "grain": 0.42, "warmth": 0.68, "spread": 0.72,
                                "motor": {"value": 0.38, "mod": [{"src": "auto.mot", "amount": 0.46}]},
                                "tone": 0.52, "splice": 0.54,
                            },
                        }],
                        "amp": "a=24ms d=140ms s=0.85 r=42ms",
                    },
                    "fx": [
                        "filter kind=hp cutoff=380Hz",
                        "filter kind=lp cutoff=2200Hz",
                        "filter kind=lp cutoff=4000Hz",
                                            "filter kind=hp cutoff=460Hz",
                        "filter kind=hp cutoff=460Hz",
                    ],
                },
                "score": t_phono.finish(),
            },
            {
                "name": "cellar-flexatone-gliss",
                "gain": "-8.2dB",
                "pan": 0.30,
                "auto": {"bnd": {"points": pts_list([(29, -4.0), (31.5, 5.0), (93, 4.0), (95.5, -5.0), (133, -3.5), (135.5, 5.5), (193, 3.5), (195.5, -4.5)])}},
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "curio",
                            "curio": {
                                "kind": "flexatone", "body": 0.72, "decay": "1.1s", "spread": 0.68,
                                "motion": 0.74, "grit": 0.42,
                                "bend": {"value": 0.0, "mod": [{"src": "auto.bnd", "amount": 1.0}]},
                            },
                        }],
                        "amp": "a=18ms d=180ms s=0.82 r=220ms",
                    },
                    "fx": ["echobox kind=dm2 time=0.38 feedback=0.36 mod_depth=0.28 tone=0.66 spread=0.68 mix=0.40", "filter kind=hp cutoff=380Hz"],
                },
                "score": t_flex.finish(),
            },
            {
                "name": "cellar-glassharp-verrophone",
                "gain": "-6.8dB",
                "pan": -0.24,
                "patch": {
                    "extends": "glassharp-verrophone",
                    "fx": [
                        "lofibox kind=warpedvinyl wobble=0.42 age=0.44 tone=0.68 noise=0.0 spread=0.60 mix=0.48",
                        "filter kind=hp cutoff=380Hz",
                        "filter kind=lp cutoff=5200Hz",
                                            "filter kind=hp cutoff=460Hz",
                        "filter kind=hp cutoff=460Hz",
                    ],
                },
                "score": t_verro.finish(),
            },
            {
                "name": "shadow-caucasus-balaban-freeze",
                "gain": "-6.4dB",
                "pan": 0.22,
                "patch": {
                    "extends": "caucasus-balaban",
                    "synth": {
                        "layers": [{
                            "type": "caucasus",
                            "caucasus": {"kind": "balaban", "gorge": 0.58, "sustain": 0.84, "spread": 0.64, "mugham": 0.50, "bite": 0.36, "wood": 0.78},
                        }],
                        "amp": "a=8ms d=140ms s=0.82 r=24ms",
                    },
                    "fx": [
                        "filter kind=hp cutoff=380Hz",
                        "filter kind=lp cutoff=4800Hz",
                        "lofibox kind=genloss wobble=0.64 age=0.50 tone=0.54 noise=0.0 spread=0.58 mix=0.52",
                                            "filter kind=hp cutoff=460Hz",
                        "filter kind=hp cutoff=460Hz",
                    ],
                },
                "score": t_nflute.finish(),
            },
            {
                "name": "noir-harmonmute-stabs",
                "gain": "-10.8dB",
                "pan": -0.22,
                "patch": {
                    "synth": {
                        "layers": [
                            {
                                "type": "orchbrass",
                                "orchbrass": {
                                    "kind": "harmonmute", "mute": 0.82, "dynamics": 0.68,
                                    "vibrato": 0.34, "ensemble": 0.62, "hall": 0.42, "spread": 0.56,
                                },
                            },
                            {
                                "type": "soundsys",
                                "level": 0.24,
                                "soundsys": {"kind": "spacehorn", "tank": 0.54, "sustain": 0.54, "spread": 0.64, "sweep": 0.48, "rate": 0.44, "grit": 0.44},
                            },
                        ],
                        "amp": "a=6ms d=110ms s=0.76 r=22ms",
                    },
                    "fx": [
                        "dubpre kind=tubepre sub=0.60 mid=0.58 high=0.56 drive=0.44 sweep=0.52 spread=0.54 mix=0.42",
                        "filter kind=hp cutoff=380Hz",
                        "filter kind=lp cutoff=3800Hz",
                    ],
                },
                "score": t_hstab.finish(),
            },
            {
                "name": "cobweb-chuvash-palnai-uyghur-ghijak-dubchop",
                "gain": "-6.2dB",
                "pan": -0.26,
                "auto": {"sw": {"points": pts_list([(0, 0.26), (32, 0.62), (96, 0.72), (136, 0.78), (196, 0.66), (260, 0.30), (296, 0.20)])}},
                "patch": {
                    "extends": "chuvash-palnai",
                    "synth": {
                        "layers": [
                            {"type": "chuvash", "level": 0.58, "chuvash": {"kind": "palnai", "volga": {"value": 0.36, "mod": [{"src": "auto.sw", "amount": 0.20}]}, "reed": 0.44, "bite": 0.42, "birch": 0.56, "sustain": 0.38, "spread": 0.46}},
                            {"type": "uyghur", "level": 0.48, "uyghur": {"kind": "ghijak", "muqam": {"value": 0.36, "mod": [{"src": "auto.sw", "amount": 0.18}]}, "silk": 0.44, "bite": 0.42, "mulberry": 0.56, "sustain": 0.38, "spread": 0.44}},
                            {"type": "khmer", "level": 0.36, "khmer": {"kind": "skor", "angkor": 0.28, "sustain": 0.38, "spread": 0.44, "pinpeat": 0.44, "bite": 0.42, "rosewood": 0.54}},
                            {"type": "luzon", "level": 0.34, "luzon": {"kind": "dabakan", "cordillera": 0.28, "sustain": 0.38, "spread": 0.44, "kalinga": 0.44, "bite": 0.42, "bamboo": 0.54}},
                        ],
                        "amp": "a=2ms d=95ms s=0.35 r=80ms",
                    },
                    "fx": [
                        "lofibox kind=warpedvinyl wobble=0.52 age=0.54 tone=0.36 noise=0.0 spread=0.40 mix=0.42",
                        "filter kind=hp cutoff=140Hz",
                        "filter kind=lp cutoff=960Hz",
                    ],
                },
                "score": t_dubchop.finish(),
            },
            {
                "name": "cellar-vinyl-bed",
                "gain": "-12.4dB",
                "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{"type": "noise", "color": "pink", "level": 0.90}],
                        "amp": "a=120ms d=180ms s=0.85 r=140ms",
                    },
                    "fx": [
                        "lofibox kind=warpedvinyl wobble=0.60 age=0.62 tone=0.40 noise=0.0 spread=0.44 mix=0.50",
                        "filter kind=hp cutoff=55Hz",
                        "filter kind=lp cutoff=960Hz",
                        "filter kind=peak cutoff=250Hz q=0.50 gain=-22.0dB",
                    ],
                },
                "score": t_vbed.finish(),
            },
        ],
        "master": {
            "gain": "+0.5dB",
            "fx": [
                "filter kind=hp cutoff=54Hz",
                "filter kind=peak cutoff=38Hz q=1.40 gain=-9.0dB",
                "filter kind=peak cutoff=72Hz q=1.50 gain=-3.8dB",
                "filter kind=peak cutoff=165Hz q=0.90 gain=-5.6dB",
                "filter kind=peak cutoff=342Hz q=1.20 gain=-11.6dB",
                "filter kind=peak cutoff=740Hz q=0.85 gain=-12.2dB",
                "filter kind=peak cutoff=1250Hz q=1.00 gain=-9.0dB",
                "filter kind=peak cutoff=1850Hz q=1.00 gain=-5.2dB",
                "filter kind=peak cutoff=3400Hz q=0.90 gain=-13.0dB",
                "filter kind=highshelf cutoff=2800Hz gain=-8.8dB",
                "filter kind=highshelf cutoff=10200Hz gain=+3.6dB",
                "gain gain=+35.1dB",
                "limiter ceiling=-1.0dB",
            ],
        },
    }


def main() -> None:
    song = build_song()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(song, indent=2) + "\n")
    print(f"Wrote {OUT} ({len(song['tracks'])} tracks)")


if __name__ == "__main__":
    main()
