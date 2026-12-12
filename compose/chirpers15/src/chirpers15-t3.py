#!/usr/bin/env python3
"""Generator for chirpers15-t3 v1 (live z115 pin efd14ad5):
"Moth-Eaten Velvet" — Instrumental Wonky UK Hip-Hop (High Focus / GhostTown style, NO VOCALS).

6-movement 272-beat (~205 s) syrupy cellar-swamp UK boom-bap centerpiece for "Crooked Wax":
  S1 (0..30,   78 bpm 5/4, B Dorian):         Dusty Swamp Prelude — warped clarsach harp, creaky
                                              talharpa drone & bamboo suling mist
  S2 (30..94,  78 bpm 4/4, B Dorian):         Swamp-Hop Pocket (A) — syrupy 78 bpm off-grid TR-808/909
                                              + Compex/SP-303 drums, B15/REDDI tube bass, haunted
                                              talharpa & muselar chops, hypnotic pungi reed stabs
  S3 (94..136, 78 bpm 6/4, G# Melodic Minor): Velvet Haze Interlude — lopsided 6/4 hypnotic drift
                                              with suling bamboo flute, clavicytherium & kanjira
  S4 (136..196,86 bpm 4/4, E Lydian-Dom):     Alleyway Beat-Switch (B) — crunchy 86 bpm halftime
                                              pocket, medstring portuguesa quoting t1's b2 Cobweb cell
                                              in B Phrygian, laud + Fishman DI & paraguayan harp chops
  S5 (196..244,78 bpm 4/4, B Dorian):         Full Swamp Reprise (A') — talharpa, muselar, pungi &
                                              portuguesa stacked over heavy drunk boom-bap
  S6 (244..272,74 bpm 5/4, B Dorian):         Slow-Down Tape Coda — drums fade out by beat 262 for
                                              clean digital silence tail
"""

from __future__ import annotations

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "songs" / "chirpers15-t3.yaml"

S1, S2, S3, S4, S5, S6, END = 0, 30, 94, 136, 196, 244, 272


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
    # 1. SWAMP SUB & AMPEG B-15 FLIPTOP TUBE BASS
    # ------------------------------------------------------------------
    t_sub = Lane()
    t_bass = Lane()

    # S1: 6 bars of 5/4 (30 beats), sub enters bars 3..5
    for bar in range(3, 6):
        b0 = S1 + bar * 5
        r = ["B1", "A1", "G1"][bar - 3]
        t_sub.seek(b0)
        t_sub.add(r, 0.65, 0.56)

    # S2 (A, 78 bpm 4/4, 16 bars, B Dorian: Bm9 - E13 - Gmaj7 - F#7#9)
    a_sub = ["B1", "B1", "E1", "E1", "G1", "A1", "F#1", "F#1"]
    a_bs = ["B2", "B2", "E2", "E2", "G2", "A2", "F#2", "F#2"]
    for bar in range(16):
        b0 = S2 + bar * 4
        r = a_sub[bar % 8]
        rb = a_bs[bar % 8]
        if bar == 15:
            for off, d, v in [(0.0, 0.38, 0.92), (1.72, 0.30, 0.84)]:
                t_sub.seek(b0 + off)
                t_sub.add(r, d, v)
                t_bass.seek(b0 + off)
                t_bass.add(rb, 0.11, v * 0.84)
        else:
            m4 = bar % 4
            lr = a_sub[(bar + 1) % 8]
            lrb = a_bs[(bar + 1) % 8]
            if m4 == 0:
                seq = [(0.0, r, rb, 1.25, 0.96), (1.56, r, rb, 0.50, 0.78), (2.34, r, rb, 0.62, 0.90), (3.18, r, rb, 0.64, 0.82)]
            elif m4 == 1:
                seq = [(0.0, r, rb, 1.05, 0.94), (1.40, r, rb, 0.52, 0.80), (2.34, r, rb, 0.64, 0.90), (3.42, lr, lrb, 0.46, 0.84)]
            elif m4 == 2:
                seq = [(0.0, r, rb, 1.42, 0.98), (1.82, r, rb, 0.46, 0.82), (2.52, r, rb, 0.54, 0.88), (3.22, r, rb, 0.62, 0.86)]
            else:
                seq = [(0.0, r, rb, 0.92, 0.96), (1.22, r, rb, 0.44, 0.80), (2.08, r, rb, 0.58, 0.90), (2.86, lr, lrb, 0.46, 0.84), (3.46, r, rb, 0.40, 0.82)]
            for idx_n, (off, sr, srb, d, v) in enumerate(seq):
                if idx_n not in (0, 2, 3):
                    continue
                t_sub.seek(b0 + off)
                t_sub.add(sr, round(min(0.50, d * 0.44), 3), v)
                t_bass.seek(b0 + off)
                t_bass.add(srb, round(min(0.11, d * 0.12), 3), v * 0.82)

    # S3 (6/4 Velvet Haze, 7 bars = 42 beats, G# Melodic Minor)
    for bar in range(7):
        b0 = S3 + bar * 6
        r = ["G#1", "C#1", "E1", "D#1", "G#1", "F#1", "D#1"][bar]
        rb = ["G#2", "C#2", "E2", "D#2", "G#2", "F#2", "D#2"][bar]
        t_sub.seek(b0)
        t_sub.add(r, 0.42, 0.52)
        if bar % 2 == 1:
            t_bass.seek(b0 + 0.06)
            t_bass.add(rb, 0.14, 0.42)
            t_sub.seek(b0 + 3.84)
            t_sub.add(r, 0.34, 0.48)

    # S4 (B beat-switch, 86 bpm 4/4, 15 bars, E Lydian-Dominant / B Phrygian)
    b_sub = ["E1", "E1", "F#1", "D1", "C1", "B1", "A1", "B1"]
    b_bs = ["E2", "E2", "F#2", "D2", "C2", "B2", "A2", "B2"]
    for bar in range(15):
        b0 = S4 + bar * 4
        r = b_sub[bar % 8]
        rb = b_bs[bar % 8]
        if bar == 14:
            t_sub.seek(b0)
            t_sub.add("F#1", 0.38, 0.82)
        else:
            m4 = bar % 4
            lr = b_sub[(bar + 1) % 8]
            lrb = b_bs[(bar + 1) % 8]
            if m4 == 0:
                seq = [(0.0, r, rb, 0.86, 0.96), (1.08, r, rb, 0.44, 0.82), (1.84, r, rb, 0.66, 0.90), (2.78, r, rb, 0.44, 0.82), (3.38, r, rb, 0.48, 0.86)]
            elif m4 == 1:
                seq = [(0.0, r, rb, 1.12, 0.96), (1.50, r, rb, 0.50, 0.84), (2.38, r, rb, 0.62, 0.90), (3.34, lr, lrb, 0.50, 0.84)]
            elif m4 == 2:
                seq = [(0.0, r, rb, 0.80, 0.98), (1.02, r, rb, 0.44, 0.82), (1.84, r, rb, 0.74, 0.92), (2.88, r, rb, 0.68, 0.86)]
            else:
                seq = [(0.0, r, rb, 0.86, 0.96), (1.14, r, rb, 0.46, 0.84), (1.94, lr, lrb, 0.56, 0.88), (2.76, r, rb, 0.48, 0.86), (3.42, lr, lrb, 0.44, 0.86)]
            for idx_n, (off, sr, srb, d, v) in enumerate(seq):
                if idx_n not in (0, 2, 3):
                    continue
                t_sub.seek(b0 + off)
                t_sub.add(sr, round(min(0.50, d * 0.44), 3), v)
                t_bass.seek(b0 + off)
                t_bass.add(srb, round(min(0.11, d * 0.12), 3), v * 0.82)

    # S5 (A' full swamp reprise, 78 bpm 4/4, 12 bars, B Dorian)
    for bar in range(12):
        b0 = S5 + bar * 4
        r = a_sub[bar % 8]
        rb = a_bs[bar % 8]
        m4 = (bar + 2) % 4
        lr = a_sub[(bar + 1) % 8]
        lrb = a_bs[(bar + 1) % 8]
        if m4 == 0:
            seq = [(0.0, r, rb, 1.25, 0.96), (1.56, r, rb, 0.50, 0.80), (2.34, r, rb, 0.62, 0.92), (3.18, r, rb, 0.64, 0.84)]
        elif m4 == 1:
            seq = [(0.0, r, rb, 1.04, 0.96), (1.38, r, rb, 0.52, 0.82), (2.34, r, rb, 0.64, 0.92), (3.40, lr, lrb, 0.46, 0.86)]
        elif m4 == 2:
            seq = [(0.0, r, rb, 1.40, 0.98), (1.82, r, rb, 0.46, 0.84), (2.52, r, rb, 0.54, 0.90), (3.22, r, rb, 0.60, 0.86)]
        else:
            seq = [(0.0, r, rb, 0.92, 0.96), (1.22, r, rb, 0.44, 0.82), (2.10, r, rb, 0.56, 0.92), (2.88, lr, lrb, 0.44, 0.86), (3.48, r, rb, 0.40, 0.84)]
        for idx_n, (off, sr, srb, d, v) in enumerate(seq):
            if idx_n not in (0, 2, 3):
                continue
            t_sub.seek(b0 + off)
            t_sub.add(sr, round(min(0.50, d * 0.44), 3), v)
            t_bass.seek(b0 + off)
            t_bass.add(srb, round(min(0.11, d * 0.12), 3), v * 0.84)

    # S6 (74 bpm 5/4 fade-out coda, 28 beats; silent after beat 262!)
    for bar in range(3):
        b0 = S6 + bar * 5
        t_sub.seek(b0)
        t_sub.add(["B1", "A1", "B1"][bar], 0.52, 0.48 - bar * 0.10)

    # ------------------------------------------------------------------
    # 2. WONKY SWAMP-HOP DRUMS (808 + 909 + KANJIRA/RIQ GHOST PERCUSSION)
    # ------------------------------------------------------------------
    t_808 = Lane()
    t_909 = Lane()
    t_perc = Lane()

    # S1: sparse 5/4 rim/kick heartbeat in bars 4..5
    for bar in range(4, 6):
        b0 = S1 + bar * 5
        for off, note, v in [(0.0, "C2", 0.64), (2.06, "D3", 0.56), (3.44, "C2", 0.58), (4.06, "D3", 0.64)]:
            t_808.seek(b0 + off)
            t_808.add(note, 0.25, v)

    # S2 (A): heavy lazy 78 bpm swamp boom-bap (dragged +0.045b snare, off-grid double kicks & riq ticks)
    for bar in range(16):
        b0 = S2 + bar * 4
        if bar == 15:
            for off, note, v in [(0.0, "C2", 0.94), (1.05, "D3", 0.90), (2.38, "C2", 0.80), (3.44, "D3", 0.84)]:
                t_808.seek(b0 + off)
                t_808.add(note, 0.24, v)
            for off, note, v in [(0.0, "F#4", 0.66), (1.05, "D3,F#4", 0.90), (3.44, "D3,A4", 0.84)]:
                t_909.seek(b0 + off)
                t_909.add(note, 0.20, v)
        else:
            m4 = bar % 4
            if m4 == 0:
                k_hits = [(0.0, "C2", 0.96), (1.05, "D3", 0.78), (1.56, "C2", 0.74), (2.34, "C2", 0.92), (3.05, "D3", 0.82)]
                h_hits = [(0.0, "F#4", 0.70), (0.58, "F#4", 0.46), (1.05, "D3,F#4", 0.94), (1.60, "F#4", 0.50), (2.03, "F#4", 0.68), (2.56, "F#4", 0.44), (3.05, "D3,F#4", 0.96), (3.62, "A4", 0.58)]
                p_hits = [(0.34, "D4", 0.56), (0.79, "G3", 0.58), (1.74, "D4", 0.62), (2.38, "G3", 0.56), (3.37, "G3", 0.60), (3.73, "D4", 0.54)]
            elif m4 == 1:
                k_hits = [(0.0, "C2", 0.94), (0.78, "C2", 0.66), (1.05, "D3", 0.78), (1.56, "C2", 0.74), (2.34, "C2", 0.90), (2.82, "C2", 0.70), (3.05, "D3", 0.84)]
                h_hits = [(0.0, "F#4", 0.68), (1.05, "D3,F#4", 0.94), (1.42, "D3", 0.44), (2.03, "F#4", 0.66), (2.60, "A4", 0.54), (3.05, "D3,F#4", 0.96), (3.66, "F#4", 0.48)]
                p_hits = [(0.54, "G3", 0.58), (1.74, "D4", 0.64), (2.78, "G3", 0.58), (3.37, "D4", 0.60)]
            elif m4 == 2:
                k_hits = [(0.0, "C2", 0.98), (1.05, "D3", 0.80), (1.84, "C2", 0.76), (2.34, "C2", 0.92), (3.05, "D3", 0.84), (3.72, "C2", 0.68)]
                h_hits = [(0.0, "F#4", 0.72), (0.36, "F#4", 0.42), (1.05, "D3,F#4", 0.94), (1.60, "F#4", 0.52), (2.03, "A4", 0.58), (3.05, "D3,F#4", 0.96), (3.62, "F#4", 0.50)]
                p_hits = [(0.34, "D4", 0.60), (0.79, "G3", 0.56), (2.38, "G3", 0.62), (3.37, "G3", 0.58), (3.73, "D4", 0.56)]
            else:
                k_hits = [(0.0, "C2", 0.96), (1.05, "D3", 0.82), (1.56, "C2", 0.76), (2.34, "C2", 0.90), (2.82, "C2", 0.72), (3.05, "D3", 0.88), (3.56, "D3", 0.68)]
                h_hits = [(0.0, "F#4", 0.70), (0.58, "F#4", 0.48), (1.05, "D3,F#4", 0.96), (1.60, "F#4", 0.52), (2.03, "F#4", 0.70), (2.78, "F#4", 0.52), (3.05, "D3,F#4", 0.96), (3.62, "A4", 0.64)]
                p_hits = [(0.34, "D4", 0.58), (1.36, "G3", 0.58), (1.74, "D4", 0.62), (2.38, "G3", 0.60), (3.37, "G3", 0.64), (3.73, "D4", 0.58)]
            for off, note, v in k_hits:
                if off not in (0.0, 1.05, 2.34, 3.05):
                    continue
                t_808.seek(b0 + off)
                t_808.add(note, 0.16, v)
            for off, note, v in [x for x in h_hits if "D3" in x[1] or x[0] in (0.0, 2.03, 3.62)]:
                t_909.seek(b0 + off)
                t_909.add(note, 0.09, v)
            for off, p, v in p_hits[:1]:
                t_perc.seek(b0 + off)
                t_perc.add(p, 0.14, v)

    # S3 (6/4 Velvet Haze, 7 bars): hypnotic lopsided 6/4 sway
    for bar in range(7):
        b0 = S3 + bar * 6
        if bar % 2 == 0:
            t_808.seek(b0)
            t_808.add("C2", 0.22, 0.52)
        else:
            for off, note, v in [(0.0, "C2", 0.58), (2.06, "D3", 0.50), (3.84, "C2", 0.54)]:
                t_808.seek(b0 + off)
                t_808.add(note, 0.22, v)
            for off, note, v in [(2.06, "D3,F#4", 0.56), (5.06, "D3,A4", 0.52)]:
                t_909.seek(b0 + off)
                t_909.add(note, 0.16, v)
            for off, p, v in [(0.68, "G3", 0.44), (4.42, "G3", 0.46)]:
                t_perc.seek(b0 + off)
                t_perc.add(p, 0.18, v)

    # S4 (B beat-switch, 86 bpm 4/4, 15 bars): 4-bar wonky GhostTown pocket + bar-7 drop
    s4_808 = [
        [(0.0, "C2", 0.96), (1.05, "D3", 0.80), (1.84, "C2", 0.92), (3.05, "D3", 0.84)],
        [(0.0, "C2", 0.94), (1.08, "D3", 0.82), (2.26, "C2", 0.90), (3.08, "D3", 0.86)],
        [(0.36, "C2", 0.96), (1.10, "D3", 0.80), (1.88, "C2", 0.88), (3.05, "D3", 0.84)],
        [(0.0, "C2", 0.96), (1.05, "D3", 0.82), (1.52, "C2", 0.82), (3.05, "D3", 0.88), (3.64, "D3", 0.70)],
    ]
    s4_909 = [
        [(0.0, "F#4", 0.70), (1.05, "D3,F#4", 0.94), (2.03, "F#4", 0.66), (3.05, "D3,F#4", 0.96), (3.58, "A4", 0.56)],
        [(0.0, "F#4", 0.68), (1.08, "D3,F#4", 0.94), (2.56, "A4", 0.58), (3.08, "D3,F#4", 0.96)],
        [(0.36, "F#4", 0.66), (1.10, "D3,F#4", 0.92), (2.06, "F#4", 0.64), (3.05, "D3,F#4", 0.96), (3.62, "F#4", 0.50)],
        [(0.0, "F#4", 0.70), (1.05, "D3,F#4", 0.96), (2.03, "A4", 0.62), (3.05, "D3,F#4", 0.96), (3.64, "D3", 0.72)],
    ]
    s4_perc = [(0.64, "D4", 0.58), (2.56, "G3", 0.60), (1.44, "D4", 0.56), (3.40, "G3", 0.62)]
    for bar in range(15):
        b0 = S4 + bar * 4
        if bar == 14:
            for off, note, v in [(0.0, "C2", 0.94), (1.05, "D3", 0.90), (2.04, "C2", 0.84)]:
                t_808.seek(b0 + off)
                t_808.add(note, 0.22, v)
        elif bar == 7:
            t_808.seek(b0)
            t_808.add("C2", 0.20, 0.92)
            t_909.seek(b0 + 3.08)
            t_909.add("D3,A4", 0.14, 0.90)
        else:
            m4 = bar % 4
            for off, note, v in s4_808[m4]:
                t_808.seek(b0 + off)
                t_808.add(note, 0.16, v)
            for off, note, v in s4_909[m4]:
                t_909.seek(b0 + off)
                t_909.add(note, 0.09, v)
            poff, pn, pv = s4_perc[m4]
            t_perc.seek(b0 + poff)
            t_perc.add(pn, 0.14, pv)

    # S5 (A' full reprise, 78 bpm 4/4, 12 bars): 4-bar drunk boom-bap evolution + bar-7 vacuum drop
    s5_808 = [
        [(0.0, "C2", 0.96), (1.05, "D3", 0.80), (2.34, "C2", 0.94), (3.05, "D3", 0.84)],
        [(0.0, "C2", 0.94), (1.08, "D3", 0.82), (2.68, "C2", 0.88), (3.10, "D3", 0.86)],
        [(0.32, "C2", 0.96), (1.06, "D3", 0.80), (2.34, "C2", 0.92), (3.05, "D3", 0.86)],
        [(0.0, "C2", 0.96), (1.05, "D3", 0.82), (2.06, "C2", 0.86), (3.05, "D3", 0.88), (3.62, "D3", 0.72)],
    ]
    s5_909 = [
        [(0.0, "F#4", 0.66), (1.05, "D3,F#4", 0.94), (2.03, "F#4", 0.64), (3.05, "D3,F#4", 0.96), (3.62, "A4", 0.54)],
        [(0.0, "F#4", 0.66), (1.08, "D3,F#4", 0.94), (2.52, "A4", 0.58), (3.10, "D3,F#4", 0.96)],
        [(0.32, "F#4", 0.64), (1.06, "D3,F#4", 0.94), (2.03, "F#4", 0.62), (3.05, "D3,F#4", 0.96), (3.64, "F#4", 0.52)],
        [(0.0, "F#4", 0.68), (1.05, "D3,F#4", 0.96), (2.03, "A4", 0.60), (3.05, "D3,F#4", 0.96), (3.62, "D3", 0.74)],
    ]
    s5_perc = [(1.74, "D4", 0.60), (0.68, "G3", 0.58), (2.74, "D4", 0.62), (3.44, "G3", 0.64)]
    for bar in range(12):
        b0 = S5 + bar * 4
        if bar == 7:
            t_808.seek(b0)
            t_808.add("C2", 0.20, 0.94)
            t_909.seek(b0 + 3.06)
            t_909.add("D3,A4", 0.14, 0.92)
        else:
            m4 = bar % 4
            for off, note, v in s5_808[m4]:
                t_808.seek(b0 + off)
                t_808.add(note, 0.16, v)
            for off, note, v in s5_909[m4]:
                t_909.seek(b0 + off)
                t_909.add(note, 0.09, v)
            poff, pn, pv = s5_perc[m4]
            t_perc.seek(b0 + poff)
            t_perc.add(pn, 0.14, pv)

    # S6 (74 bpm 5/4 slow-down coda — bars 0..2 only!)
    for bar in range(3):
        b0 = S6 + bar * 5
        t_808.seek(b0)
        t_808.add("C2", 0.26, 0.72 - bar * 0.18)
        if bar < 2:
            t_909.seek(b0 + 2.06)
            t_909.add("D3", 0.20, 0.58 - bar * 0.18)

    # ------------------------------------------------------------------
    # 3. SWAMP-PSYCHEDELIC MELODIC PALETTE (talharpa, clarsach, muselar, pungi, suling, portuguesa, laud, clavicytherium)
    # ------------------------------------------------------------------
    t_talharpa = Lane()  # Signature creaky bowed cellar-fiddle riff (S1, S2, S5, S6)
    t_clarsach = Lane()  # Warped fairy-tale Celtic brass-wire harp chops (S1, S2, S5, S6)
    t_muselar = Lane()   # Hollow Flemish Ruckers muselar chords (S2, S5)
    t_pungi = Lane()     # Hypnotic snake-charmer bottle-gourd double-pipe accent (S2, S5)
    t_suling = Lane()    # Smoky Balinese bamboo flute drift (S1, S3, S6)
    t_clav = Lane()      # Upright Gothic clavicytherium tower chime (S3, S4)
    t_port = Lane()      # 12-string Portuguese Fado melody — quotes t1 Cobweb cell in S4!
    t_laud = Lane()      # Spanish/Cuban 12-string wooden laud chops (S4, S5)
    t_dobro = Lane()     # Weeping spun-aluminum Dobro slide sighs (S1, S3 6/4 haze, S6 coda)
    t_ondio = Lane()     # 1941 French Ondioline vacuum-tube counter-melody (S2, S5 odd bars)
    t_gharp = Lane()     # Live z116 glassharp-glassharp eerie wineglass halo (S3 6/4 haze, S6 coda)
    t_putor = Lane()     # Live z116 polynesia-putorino ghostly wooden flute (S1 5/4, S3 6/4, S6 coda)
    t_bclar = Lane()     # Cavernous grenadilla bass clarinet through Binson Echorec (S2, S3, S5)

    # S1 (5/4 Prelude, 6 bars)
    s1_ch = ["B3,D4,F#4,A4", "A3,C#4,E4,G#4", "G3,B3,D4,F#4", "F#3,A3,C#4,E4", "B3,D4,F#4,A4", "E3,G#3,B3,D4"]
    for bar in range(6):
        t_clarsach.seek(S1 + bar * 5)
        t_clarsach.add(s1_ch[bar], 0.95, 0.52)
    for bar in range(0, 6, 2):
        t_talharpa.seek(S1 + bar * 5 + 0.5)
        t_talharpa.add(["B3", "G3", "F#3"][bar // 2], 1.4, 0.52)
    for bar in (1, 3, 5):
        t_suling.seek(S1 + bar * 5 + 1.0)
        t_suling.add(["F#5", "G#5", "E5"][(bar - 1) // 2], 3.2, 0.54)

    # S2 (A, 78 bpm 4/4, 16 bars, B Dorian): crooked creaky talharpa hook + muselar chords + pungi stabs!
    swamp_hook = [
        (0.0, "B4", 0.52, 0.80), (0.58, "D5", 0.44, 0.74), (1.12, "F#5", 0.68, 0.84),
        (1.94, "G#4", 0.56, 0.78), (2.64, "A4", 0.46, 0.74), (3.24, "F#4", 0.62, 0.78),
        (4.0, "B4", 0.48, 0.78), (4.62, "E5", 0.64, 0.84), (5.42, "D5", 0.48, 0.78),
        (6.08, "C#5", 0.46, 0.74), (6.74, "A4", 0.44, 0.72), (7.30, "F#4", 0.52, 0.76),
    ]
    swamp_hook_alt = [
        (0.0, "B4", 0.48, 0.80), (0.60, "E5", 0.46, 0.76), (1.18, "G#5", 0.66, 0.86),
        (1.98, "F#5", 0.54, 0.80), (2.66, "D5", 0.46, 0.76), (3.24, "C#5", 0.60, 0.78),
        (4.0, "E5", 0.48, 0.78), (4.62, "D5", 0.62, 0.82), (5.42, "B4", 0.50, 0.78),
        (6.08, "A4", 0.46, 0.74), (6.74, "G#4", 0.46, 0.74), (7.30, "F#4", 0.52, 0.78),
    ]
    for rep in range(8):
        b0 = S2 + rep * 8
        cell = swamp_hook if rep % 2 == 0 else swamp_hook_alt
        for off, p, d, v in cell:
            if rep % 2 == 1 and off >= 4.0 and off < 7.2:
                continue
            if rep == 7 and off >= 6.0:
                continue
            t_talharpa.seek(b0 + off)
            t_talharpa.add(p, round(d * 0.24, 3), v)
    mus_ch = ["B3,D4,F#4,A4", "E3,G#3,B3,D4", "G3,B3,D4,F#4", "F#3,A#3,C#4,E4"]
    mus_chop = [
        [(0.0, 0.40, 0.66), (4.0, 0.36, 0.62)],
        [(0.0, 0.38, 0.64), (2.82, 0.30, 0.58), (4.0, 0.42, 0.66)],
        [(0.0, 0.42, 0.66), (4.24, 0.36, 0.60)],
        [(0.0, 0.36, 0.64), (2.58, 0.30, 0.58), (4.0, 0.42, 0.68)],
    ]
    for rep in range(8):
        b0 = S2 + rep * 8
        ch = mus_ch[rep % 4]
        for off, d, v in mus_chop[rep % 4]:
            t_muselar.seek(b0 + off)
            t_muselar.add(ch, d, v)
    for bar in range(1, 16, 2):
        b0 = S2 + bar * 4
        t_pungi.seek(b0 + 1.56)
        t_pungi.add(["F#4", "G#4", "D4", "C#4"][(bar // 2) % 4], 0.52, 0.64)
    for bar in range(0, 16, 4):
        b0 = S2 + bar * 4
        t_clarsach.seek(b0 + 2.5)
        t_clarsach.add("F#4,B4" if (bar // 4) % 2 == 0 else "E4,A4", 0.42, 0.66)
        t_clarsach.seek(b0 + 6.5)
        t_clarsach.add("D4,G#4" if (bar // 4) % 2 == 0 else "C#4,F#4", 0.36, 0.62)

    # S3 (6/4 Velvet Haze, 7 bars, G# Melodic Minor): suling bamboo melody + Gothic clavicytherium + clarsach!
    s3_ch = ["G#3,B3,D#4,F#4", "C#3,E#3,G#3,B3", "E3,G#3,B3,D#4", "D#3,F##3,A#3,C#4"]
    for bar in range(7):
        b0 = S3 + bar * 6
        t_clav.seek(b0)
        t_clav.add(s3_ch[bar % 4], 1.8, 0.64)
        if bar in (2, 4, 6):
            t_clav.seek(b0 + 4.42)
            t_clav.add(["D#5,G#5", "B4,F#5", "A#4,D#5"][(bar - 2) // 2], 0.42, 0.52)
        notes = [("G#5", 1.3), ("B5", 1.1), ("A#5", 1.2), ("F#5", 1.4)] if bar % 2 == 0 else [("D#5", 1.2), ("E#5", 1.2), ("G#5", 1.3), ("B4", 1.3)]
        pos = b0 + 0.4
        for p, d in notes:
            t_suling.seek(pos)
            t_suling.add(p, round(d * 0.64, 3), 0.68)
            pos += d

    # S4 (B beat-switch, 86 bpm 4/4, 15 bars): portuguesa quotes t1's b2 Cobweb hook transposed to B Phrygian + laud + clav!
    cobweb_b = [
        (0.0, "B4", 0.48, 0.80), (0.56, "D5", 0.42, 0.74), (1.06, "F#5", 0.64, 0.82),
        (1.82, "C5", 0.56, 0.78), (2.56, "A#4", 0.44, 0.74), (3.12, "B4", 0.68, 0.78),
    ]
    b_ch = ["E3,G#3,B3,D4", "F#3,A#3,C#4,E4", "C3,E3,G3,B3", "B2,D3,F#3,A3"]
    for bar in range(15):
        b0 = S4 + bar * 4
        if bar < 14:
            if bar % 2 == 0:
                for off, p, d, v in cobweb_b:
                    t_port.seek(b0 + off)
                    t_port.add(p, round(d * 0.24, 3), v)
            else:
                for k, off in enumerate([0.28, 1.08, 1.84, 2.78, 3.38]):
                    t_port.seek(b0 + off)
                    t_port.add(["F#5", "E5", "D5", "C5", "B4"][k], 0.22, 0.74)
            laud_pats = [
                [(0.0, 0.32, 0.78), (2.58, 0.32, 0.76)],
                [(0.0, 0.30, 0.76), (2.28, 0.30, 0.78)],
                [(0.28, 0.28, 0.76), (2.84, 0.34, 0.78)],
                [(0.0, 0.30, 0.80), (2.12, 0.26, 0.74), (3.08, 0.32, 0.80)],
            ]
            for off, d, v in laud_pats[bar % 4]:
                t_laud.seek(b0 + off)
                t_laud.add(b_ch[bar % 4], d, v)
        if bar % 2 == 0:
            t_clav.seek(b0 + 0.5)
            t_clav.add(["E4,B4", "F#4,C#5", "C4,G4", "B3,F#4"][(bar // 2) % 4], 0.44, 0.60)

    # S5 (A' full swamp reprise, 78 bpm 4/4, 12 bars): stacked talharpa, muselar, pungi & laud!
    for rep in range(6):
        b0 = S5 + rep * 8
        cell = swamp_hook if rep % 2 == 0 else swamp_hook_alt
        for off, p, d, v in cell:
            if rep % 2 == 1 and off >= 4.0 and off < 7.2:
                continue
            if rep == 5 and off >= 6.0:
                continue
            t_talharpa.seek(b0 + off)
            t_talharpa.add(p, round(d * 0.24, 3), v)
    for rep in range(6):
        b0 = S5 + rep * 8
        ch = mus_ch[rep % 4]
        for off, d, v in mus_chop[(rep + 1) % 4]:
            t_muselar.seek(b0 + off)
            t_muselar.add(ch, d, v + 0.02)
    for bar in range(1, 12, 2):
        b0 = S5 + bar * 4
        idx5 = (bar // 2) % 6
        t_pungi.seek(b0 + (1.56 if bar < 7 else 2.24))
        t_pungi.add(["F#4", "G#4", "D4", "C#4", "A#4", "F#4"][idx5], 0.48, 0.68)
        t_laud.seek(b0 + (0.5 if bar < 7 else 1.42))
        t_laud.add(["B4", "E5", "D5", "F#5", "C#5", "B4"][idx5], 0.36, 0.70)

    # S6 (74 bpm 5/4 slow-down coda, 28 beats — ends by beat 262 for silent tail!)
    for bar in range(3):
        b0 = S6 + bar * 5
        t_clarsach.seek(b0)
        t_clarsach.add(s1_ch[bar], 1.10, 0.46 - bar * 0.10)
        t_suling.seek(b0 + 1.0)
        t_suling.add(["F#5", "D5", "B4"][bar], 3.0, 0.50 - bar * 0.14)
    t_talharpa.seek(S6 + 5)
    t_talharpa.add("B3", 1.8, 0.40)

    # New v2 swamp-noir crate-digging textures (zero vocals):
    # 1. Weeping Dobro steel-bar slide sighs (S1 5/4 prelude, S3 6/4 haze, S6 5/4 coda)
    for bar, p in [(0, "F#4"), (2, "D4"), (4, "A4")]:
        t_dobro.seek(S1 + bar * 5 + 1.5)
        t_dobro.add(p, 2.4, 0.54)
    for bar, p in [(0, "D#4"), (2, "G#4"), (4, "B4"), (6, "F#4")]:
        t_dobro.seek(S3 + bar * 6 + 0.8)
        t_dobro.add(p, 2.2, 0.56)
    t_dobro.seek(S6 + 2.0)
    t_dobro.add("F#4", 2.2, 0.40)

    # 2. 1941 French Ondioline vacuum-tube counter-melody answering odd 2-bar phrases in S2 & S5
    ond_cell = [(0.75, "F#5", 1.1, 0.58), (2.25, "G#5", 0.9, 0.56), (3.5, "D5", 1.2, 0.54), (5.25, "C#5", 1.1, 0.56)]
    for rep in range(1, 8, 2):
        b0 = S2 + rep * 8
        for off, p, d, v in ond_cell:
            if rep == 7 and off >= 5.0:
                continue
            t_ondio.seek(b0 + off)
            t_ondio.add(p, round(d * 0.24, 3), v)
    for rep in range(1, 6, 2):
        b0 = S5 + rep * 8
        for off, p, d, v in ond_cell:
            if rep == 5 and off >= 5.0:
                continue
            t_ondio.seek(b0 + off)
            t_ondio.add(p, round(d * 0.24, 3), v * 1.04)

    # Live z116 layers (strictly zero vocals, B-Dorian / G#-Melodic-Minor):
    # 1. glassharp-glassharp haunted wineglass halos across S3 6/4 haze (7 bars of 6) & S6 5/4 coda
    for bar, ch in [(0, "B4,F#5"), (2, "C#5,G#5"), (4, "A4,E5"), (6, "B4,D5")]:
        t_gharp.seek(S3 + bar * 6)
        t_gharp.add(ch, 3.0 if bar < 6 else 2.6, 0.46)
    t_gharp.seek(S6)
    t_gharp.add("B4,F#5", 7.5, 0.22)

    # 2. polynesia-putorino breathy Maori flute drifts in S1 5/4, S3 6/4 haze & S6 5/4 coda
    for bar, p in [(0, "F#5"), (3, "C#5")]:
        t_putor.seek(S1 + bar * 5)
        t_putor.add(p, 2.2, 0.46)
    for bar, p in [(0, "G#4"), (3, "E5")]:
        t_putor.seek(S3 + bar * 6)
        t_putor.add(p, 2.4, 0.46)
    t_putor.seek(S6)
    t_putor.add("D5", 6.5, 0.20)

    # Cavernous wooden bass-clarinet cellar responses (S2, S3 6/4 haze, S5) through Binson Echorec
    for bar, p1, p2 in [(1, "B2", "Bb2"), (3, "C#3", "C3"), (5, "D3", "C#3"), (7, "A2", "G#2"), (9, "B2", "Bb2"), (11, "G#2", "G2"), (13, "F#2", "F2"), (15, "A2", "G#2")]:
        t_bclar.seek(S2 + bar * 4 + 1.25)
        t_bclar.add(p1, 0.46, 0.62)
        t_bclar.seek(S2 + bar * 4 + 2.75)
        t_bclar.add(p2, 0.38, 0.52)
    for bar, p in [(1, "G#2"), (3, "B2"), (5, "F#2")]:
        t_bclar.seek(S3 + bar * 6 + 2.0)
        t_bclar.add(p, 0.85, 0.48)
    for bar, p1, p2 in [(1, "B2", "Bb2"), (3, "D3", "C#3"), (5, "C#3", "C3"), (7, "G#2", "G2"), (9, "F#2", "F2"), (11, "B2", "A2")]:
        t_bclar.seek(S5 + bar * 4 + 1.25)
        t_bclar.add(p1, 0.46, 0.62)
        t_bclar.seek(S5 + bar * 4 + 2.75)
        t_bclar.add(p2, 0.38, 0.52)

    t_vbed = Lane()
    for b_pos in range(S1, S6 + 20, 16):
        t_vbed.seek(b_pos)
        t_vbed.add("C3", min(15.8, S6 + 20 - b_pos), 0.25 if (b_pos < S2 or b_pos >= S6) else (0.30 if S3 <= b_pos < S4 else 0.60))

    def to_crate(s: str) -> str:
        return s.replace("D3", "D2").replace("F#4", "F#2").replace("A4", "A#2")

    # 20th track: dark gated burma-kyiwaing + tsonga-mbila swamp-chop dialogue (sparse MPC chops, 920 Hz cellar LP)
    t_swampchop = Lane()
    # S1 (0..30b, 5/4 B Dorian): 2 misty dusty gong-wood knocks answering the swamp prelude
    t_swampchop.seek(S1 + 11.5)
    t_swampchop.add("B3,F#4", 0.28, 0.62)
    t_swampchop.seek(S1 + 23.5)
    t_swampchop.add("A3,E4", 0.26, 0.58)
    # S2 (30..94b, 4/4 B Dorian, 78 bpm): sparse odd-bar drunk-pocket swamp-hop answers
    s2_stabs = [
        [(1.38, "D4,F#4", 0.24, 0.78), (3.62, "C#4", 0.22, 0.72)],
        [(1.62, "B3,G#4", 0.24, 0.80), (3.38, "A3", 0.22, 0.70)],
        [(0.88, "E4", 0.22, 0.74), (2.62, "D4,B3", 0.26, 0.82)],
        [(1.38, "C#4,F#4", 0.24, 0.78), (3.55, "B3", 0.22, 0.74)],
    ]
    for bar in range(1, 16, 2):
        b0 = S2 + bar * 4.0
        for off, pt, d, v in s2_stabs[(bar // 2) % 4]:
            t_swampchop.seek(b0 + off)
            t_swampchop.add(pt, d, v)
    # S3 (94..136b, 6/4 G# Melodic Minor, 7 bars x 6b): sparse 4-against-6 hypnotic gong-calabash knocks
    s3_notes = ["G#3", "B3", "D#4", "F#4", "E#4", "C#4", "A#3", "B3"]
    for k in range(10):
        b0 = S3 + 2.0 + k * 4.0
        if b0 + 0.35 > S4 - 1.5:
            break
        t_swampchop.seek(b0)
        t_swampchop.add(s3_notes[k % len(s3_notes)], 0.26, 0.70 if k % 2 == 0 else 0.60)
    # S4 (136..196b, 4/4 E Lydian-Dom beat-switch, 86 bpm): odd-bar chops quoting t1's b2 Cobweb cell
    s4_chops = [
        [(1.50, "B3,C4", 0.24, 0.82), (3.25, "G3", 0.22, 0.76)],
        [(0.75, "E3,A#3", 0.24, 0.78), (2.75, "D4", 0.24, 0.74)],
        [(1.25, "F#3,B3", 0.24, 0.84), (3.50, "E3", 0.22, 0.78)],
    ]
    for bar in range(0, 14, 2):
        b0 = S4 + bar * 4.0
        for off, pt, d, v in s4_chops[(bar // 2) % 3]:
            t_swampchop.seek(b0 + off)
            t_swampchop.add(pt, d, v)
    # S5 (196..244b, 4/4 B Dorian reprise): sparse odd-bar swamp reprise echoes
    for bar in range(1, 12, 2):
        b0 = S5 + bar * 4.0
        for off, pt, d, v in s2_stabs[(bar // 2 + 2) % 4]:
            t_swampchop.seek(b0 + off)
            t_swampchop.add(pt, d, v * 0.94)
    # S6 (244..272b, 5/4 slow-down coda): 2 fading knocks, clean silence well before END
    t_swampchop.seek(S6 + 3.5)
    t_swampchop.add("B3,F#4", 0.28, 0.54)
    t_swampchop.seek(S6 + 12.0)
    t_swampchop.add("A3,D4", 0.26, 0.40)

    return {
        "meta": {
            "artist": "The Chirpers",
            "album": "Crooked Wax",
            "title": "Moth-Eaten Velvet",
            "track": 3,
            "year": 2026,
            "genre": "Instrumental Wonky UK Hip-Hop",
        },
        "about": (
            "chirpers15-t3 v25 ('Moth-Eaten Velvet') on live z130 pin 78263c37 (rolled all 6 swamp-chop voices onto all 5 live z130 engines via extends: uyghur, khmer, chuvash, rara, luzon; strictly instrumental, 7/7 GhostTown dynamics) (prior v24 on z129: (compositional upgrade adding 20th dark gated burma-kyiwaing + tsonga-mbila swamp-chop dialogue across S1-S6 through warpedvinyl + 920 Hz LP cellar filter; strictly instrumental, GhostTown 7/7 dynamics) (rolled onto all 15/15 live z129 modes via extends across tsonga x5, nubia x5, burma x5 in 5 dark gated vinyl/mediumwave/dubcast chops; strictly instrumental, GhostTown 7/7 dynamics) — built from v17 (call-and-response GhostTown mid-band unlock: staccato bass-clarinet & S5 laud/clarsach/clav/suling/gharp chops, S5 odd-rep talharpa breathing windows, swung odd-bar drum-pocket hi-hat thinning & 2.5 kHz dark cellar shelf) (deep GhostTown MPC-gate & dark-cellar overhaul: 0.46x/0.42x sub/bass pockets, 0.38x talharpa chops with odd-rep breathing pockets, hushed S3 6/4 haze, staccato pifilka/rabeca/portuguesa/pungi answers, and dark master high-shelf rolloff) (weaves all 4 newly live z124 engines: mapuche pifilka/erke/kultrun, cumbia alegre/tambora, palmwine seprewa, forro rabeca/zabumba via library patches over the 78 bpm B-Dorian cellar swamp) (MPC note-gate phrasing overhaul + presence lift on calascione & ondioline above -20 dB + maloya-piker library patch) (darker gated GhostTown cellar dynamics pass + all 3 live z123 engines: taranta friscalettu/calascione/tammorra, greatlakes adungu/endingidi, maloya piker/rouler): strictly instrumental wonky UK swamp-hop upgrading talharpa hook into alternating A/B Dorian phrases, syncopated 4-bar carpathia-fujara/vinylradio chops & jarocho-marimbol/dubcast S4 beat-switch figures, and lifting dobro/wineglass above -19 dB alongside carpathia gardon, nile-kawala, klezmer fidl & jugband stovepipe; deeper GhostTown sub/dust balance + bass-clarinet Binson Echorec counter-lines + cassette404 warp; weaves all three live z116 engines into instrumental "
            "wonky UK swamp-hop in the High Focus / GhostTown vein (zero vocals). 78/86/74 bpm "
            "5/4-4/4-6/4-4/4-5/4 B-Dorian & G#-Melodic-Minor cellar pocket with bowed talharpa, "
            "warped clarsach harp, Flemish muselar, snake-charmer pungi, Balinese suling flute, "
            "medstring portuguesa quoting t1's Cobweb motif in S4, weeping Dobro cone slide sighs, 1941 Ondioline counter-lines, bowed glassharp wineglass halos, breathy polynesia putorino flutes, bitcommander synthpedal grit, and Compex/SP-303/REDDI punch."
        ),
        "event_stable": True,
        "tempo": [
            {"at": f"{S1}b", "bpm": 78, "meter": "5/4"},
            {"at": f"{S2}b", "bpm": 78, "meter": "4/4"},
            {"at": f"{S3}b", "bpm": 78, "meter": "6/4"},
            {"at": f"{S4}b", "bpm": 86, "meter": "4/4"},
            {"at": f"{S5}b", "bpm": 78, "meter": "4/4"},
            {"at": f"{S6}b", "bpm": 74, "meter": "5/4"},
        ],
        "tracks": [
            # --- 1. SWAMP SUB & B-15 FLIPTOP TUBE BASS ---
            {
                "name": "swamp-sub-808",
                "gain": "-2.0dB",
                "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [
                            {"type": "osc", "wave": "sine", "level": 0.90},
                            {"type": "osc", "wave": "triangle", "level": 0.24},
                        ],
                        "amp": "a=4ms d=82ms s=0.68 r=20ms",
                    },
                    "fx": [
                        "filter kind=hp cutoff=40Hz",
                        "filter kind=lp cutoff=84Hz",
                        "dibox kind=reddi drive=0.56 body=0.70 air=0.14 pad=0.08 spread=0.0 mix=0.80",
                    ],
                },
                "score": t_sub.finish(),
            },
            {
                "name": "velvet-bass-b15",
                "gain": "-10.2dB",
                "pan": 0.0,
                "patch": {
                    "extends": "bassamp-b15",
                    "fx": [
                        "filter kind=lp cutoff=680Hz",
                        "filter kind=peak cutoff=235Hz q=0.58 gain=-14.5dB",
                        "dubpre kind=shakascoop sub=0.72 mid=0.50 high=0.48 drive=0.46 sweep=0.48 spread=0.18 mix=0.38",
                        "heatbox kind=analogheat drive=0.44 cutoff=0.58 env_amt=0.38 res=0.34 spread=0.16 mix=0.34",
                        "dibox kind=noble drive=0.62 body=0.72 air=0.40 pad=0.08 spread=0.14 mix=0.86",
                        "limitbox kind=rs124 drive=0.56 release=0.14 tone=0.54 iron=0.72 spread=0.12 mix=0.46",
                    ],
                },
                "score": t_bass.finish(),
            },

            # --- 2. WONKY SWAMP-HOP DRUMS ---
            {
                "name": "swamp-crate-asr10-otoboum",
                "gain": "-2.8dB",
                "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "cratekit",
                            "cratekit": {"kind": "asr10", "room": 0.16, "sub": 0.84, "spread": 0.24, "grit": 0.14, "tune": 0.42, "snap": 0.72},
                        }],
                        "amp": "a=1ms d=36ms s=0.12 r=10ms",
                    },
                    "fx": [
                        "heatbox kind=otoboum drive=0.48 cutoff=0.62 env_amt=0.42 res=0.34 spread=0.22 mix=0.42",
                        "limitbox kind=compex drive=0.64 release=0.14 tone=0.66 iron=0.70 spread=0.18 mix=0.52",
                        "filter kind=peak cutoff=220Hz q=0.65 gain=-11.5dB",
                    ],
                },
                "score": to_crate(t_808.finish()),
            },
            {
                "name": "swamp-crate-jazzbrush-mutator",
                "gain": "-1.8dB",
                "pan": 0.04,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "cratekit",
                            "cratekit": {"kind": "jazzbrush", "room": 0.16, "sub": 0.62, "spread": 0.34, "grit": 0.14, "tune": 0.50, "snap": 0.76},
                        }],
                        "amp": "a=1ms d=32ms s=0.10 r=10ms",
                    },
                    "fx": [
                        "heatbox kind=mutator drive=0.44 cutoff=0.68 env_amt=0.42 res=0.36 spread=0.28 mix=0.40",
                        "lofibox kind=sp303 wobble=0.16 age=0.44 tone=0.76 noise=0.0 spread=0.30 mix=0.44",
                        "limitbox kind=la3a drive=0.60 release=0.14 tone=0.74 iron=0.64 spread=0.26 mix=0.50",
                        "filter kind=peak cutoff=185Hz q=0.65 gain=-7.5dB",
                    ],
                },
                "score": to_crate(t_909.finish()),
            },
            {
                "name": "swamp-talkdrum-dundun-caxixi",
                "gain": "-1.2dB",
                "pan": -0.22,
                "patch": {
                    "synth": {
                        "layers": [
                            {"type": "talkdrum", "talkdrum": {"kind": "dundun", "squeeze": 0.56, "strike": 0.80, "rattle": 0.72, "cavity": 0.70, "damp": 0.20, "spread": 0.66}},
                            {"type": "talkdrum", "level": 0.56, "talkdrum": {"kind": "caxixi", "squeeze": 0.50, "strike": 0.84, "rattle": 0.88, "cavity": 0.58, "damp": 0.18, "spread": 0.68}},
                            {"type": "smyrna", "level": 0.38, "smyrna": {"kind": "toumbeleki", "cafe": 0.22, "sustain": 0.32, "spread": 0.52, "taxim": 0.52, "bite": 0.52, "cedar": 0.54}},
                            {"type": "dabke", "level": 0.36, "dabke": {"kind": "tablbaladi", "levant": 0.22, "sustain": 0.32, "spread": 0.52, "maqam": 0.52, "bite": 0.52, "cane": 0.54}},
                            {"type": "baloch", "level": 0.36, "baloch": {"kind": "dohel", "makran": 0.22, "sustain": 0.32, "spread": 0.52, "zahirok": 0.52, "bite": 0.52, "mulberry": 0.54}},
                            {"type": "smyrna", "level": 0.30, "smyrna": {"kind": "zilia", "cafe": 0.22, "sustain": 0.28, "spread": 0.54, "taxim": 0.50, "bite": 0.50, "cedar": 0.54}},
                        ],
                        "amp": "a=1ms d=48ms s=0.20 r=14ms",
                    },
                    "fx": ["filter kind=hp cutoff=380Hz", "filter kind=lp cutoff=5600Hz"],
                },
                "score": t_perc.finish(),
            },

            # --- 3. SWAMP-PSYCHEDELIC MELODIC PALETTE ---
            {
                "name": "cellar-talharpa-warped",
                "gain": "-8.2dB",
                "pan": -0.20,
                "auto": {"bw": {"points": pts_list([(30, 0.46), (94, 0.84), (196, 0.56), (236, 0.88)])}},
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "bowedlyre",
                            "bowedlyre": {
                                "kind": "talharpa", "wood": 0.74, "hall": 0.44, "spread": 0.64,
                                "bow": {"value": 0.44, "mod": [{"src": "auto.bw", "amount": 0.44}]},
                                "drone": 0.46, "ornament": 0.42,
                            },
                        }],
                        "amp": "a=10ms d=135ms s=0.84 r=34ms",
                    },
                    "fx": [
                        "dubpre kind=rotaryiso sub=0.58 mid=0.60 high=0.56 drive=0.42 sweep=0.52 spread=0.54 mix=0.40",
                        "djfx kind=cassette404 depth=0.42 rate=0.36 tone=0.56 drive=0.30 spread=0.44 mix=0.36",
                        "filter kind=lp cutoff=5000Hz",
                        "lofibox kind=warpedvinyl wobble=0.72 age=0.54 tone=0.58 noise=0.0 spread=0.54 mix=0.64",
                                            "filter kind=hp cutoff=440Hz",
                    ],
                },
                "score": t_talharpa.finish(),
            },
            {
                "name": "warped-clarsach-harp",
                "gain": "-8.2dB",
                "pan": 0.20,
                "patch": {
                    "extends": "folkharp-clarsach",
                    "fx": [
                        "lofibox kind=shallowwater wobble=0.40 age=0.42 tone=0.74 noise=0.0 spread=0.56 mix=0.56",
                        "filter kind=lp cutoff=5200Hz",
                                            "filter kind=hp cutoff=460Hz",
                        "filter kind=hp cutoff=460Hz",
                    ],
                },
                "score": t_clarsach.finish(),
            },
            {
                "name": "velvet-uyghur-dutar-vinylradio",
                "gain": "-9.4dB",
                "pan": 0.18,
                "patch": {
                    "extends": "uyghur-dutar",
                    "synth": {
                        "layers": [
                            {"type": "uyghur", "level": 0.64, "uyghur": {"kind": "dutar", "muqam": 0.46, "silk": 0.46, "bite": 0.44, "mulberry": 0.52, "sustain": 0.40, "spread": 0.52}},
                            {"type": "uyghur", "level": 0.42, "uyghur": {"kind": "rawap", "muqam": 0.46, "silk": 0.44, "bite": 0.44, "mulberry": 0.52, "sustain": 0.40, "spread": 0.52}},
                            {"type": "uyghur", "level": 0.34, "uyghur": {"kind": "satar", "muqam": 0.44, "silk": 0.44, "bite": 0.44, "mulberry": 0.52, "sustain": 0.40, "spread": 0.52}},
                        ],
                        "amp": "a=4ms d=115ms s=0.68 r=125ms",
                    },
                    "fx": [
                        "broadcast kind=vinylradio band=0.56 spread=0.58 drive=0.54 tune=0.56 squelch=0.28 mix=0.62",
                        "lofibox kind=warpedvinyl wobble=0.72 age=0.54 tone=0.42 noise=0.0 spread=0.52 mix=0.62",
                        "filter kind=hp cutoff=420Hz",
                        "filter kind=lp cutoff=2750Hz",
                    ],
                },
                "score": t_muselar.finish(),
            },
            {
                "name": "hypnotic-pungi-reed",
                "gain": "-6.2dB",
                "pan": -0.26,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "templereed",
                            "templereed": {"kind": "pungi", "bore": 0.74, "hall": 0.48, "spread": 0.62, "breath": 0.50, "bite": 0.64, "drone": 0.52},
                        }],
                        "amp": "a=8ms d=120ms s=0.84 r=18ms",
                    },
                    "fx": ["limitbox kind=altec436 drive=0.62 release=0.54 tone=0.64 iron=0.72 spread=0.46 mix=0.76", "filter kind=hp cutoff=420Hz"],
                },
                "score": t_pungi.finish(),
            },
            {
                "name": "velvet-khmer-krapeu-chop",
                "gain": "-8.4dB",
                "pan": 0.26,
                "patch": {
                    "extends": "khmer-krapeu",
                    "synth": {
                        "layers": [
                            {"type": "khmer", "level": 0.64, "khmer": {"kind": "krapeu", "angkor": 0.24, "sustain": 0.42, "spread": 0.54, "pinpeat": 0.48, "bite": 0.46, "rosewood": 0.54}},
                            {"type": "khmer", "level": 0.42, "khmer": {"kind": "sralai", "angkor": 0.24, "sustain": 0.40, "spread": 0.54, "pinpeat": 0.46, "bite": 0.44, "rosewood": 0.54}},
                            {"type": "khmer", "level": 0.36, "khmer": {"kind": "roneat", "angkor": 0.24, "sustain": 0.40, "spread": 0.54, "pinpeat": 0.46, "bite": 0.44, "rosewood": 0.54}},
                        ],
                        "amp": "a=4ms d=115ms s=0.68 r=125ms",
                    },
                    "fx": [
                        "lofibox kind=warpedvinyl wobble=0.74 age=0.52 tone=0.40 noise=0.0 spread=0.56 mix=0.62",
                        "filter kind=hp cutoff=420Hz",
                        "filter kind=lp cutoff=2750Hz",
                    ],
                },
                "score": t_suling.finish(),
            },
            {
                "name": "velvet-chuvash-shapar-mediumwave",
                "gain": "-10.8dB",
                "pan": -0.16,
                "patch": {
                    "extends": "chuvash-shapar",
                    "synth": {
                        "layers": [
                            {"type": "chuvash", "level": 0.62, "chuvash": {"kind": "shapar", "volga": 0.46, "reed": 0.46, "bite": 0.44, "birch": 0.54, "sustain": 0.40, "spread": 0.52}},
                            {"type": "chuvash", "level": 0.40, "chuvash": {"kind": "kesle", "volga": 0.46, "reed": 0.46, "bite": 0.44, "birch": 0.54, "sustain": 0.38, "spread": 0.52}},
                            {"type": "chuvash", "level": 0.32, "chuvash": {"kind": "sarnai", "volga": 0.46, "reed": 0.46, "bite": 0.44, "birch": 0.54, "sustain": 0.38, "spread": 0.52}},
                        ],
                        "amp": "a=4ms d=115ms s=0.68 r=120ms",
                    },
                    "fx": [
                        "broadcast kind=mediumwave band=0.56 spread=0.58 drive=0.54 tune=0.56 squelch=0.30 mix=0.62",
                        "lofibox kind=genloss wobble=0.68 age=0.52 tone=0.42 noise=0.0 spread=0.54 mix=0.58",
                        "filter kind=hp cutoff=440Hz",
                        "filter kind=peak cutoff=1520Hz q=1.10 gain=-9.5dB",
                        "filter kind=lp cutoff=2650Hz",
                    ],
                },
                "score": t_clav.finish(),
            },
            {
                "name": "fado-portuguesa-quote",
                "gain": "-8.4dB",
                "pan": -0.22,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "medstring",
                            "medstring": {"kind": "portuguesa", "wood": 0.74, "sustain": 0.78, "spread": 0.64, "pick": 0.78, "course": 0.76, "tremolo": 0.46},
                        }],
                        "amp": "a=2ms d=110ms s=0.84 r=14ms",
                    },
                    "fx": ["dibox kind=fishman drive=0.56 body=0.64 air=0.76 pad=0.10 spread=0.50 mix=0.86", "filter kind=hp cutoff=420Hz"],
                },
                "score": t_port.finish(),
            },
            {
                "name": "velvet-rara-vaksin-dubcast",
                "gain": "-9.4dB",
                "pan": 0.22,
                "patch": {
                    "extends": "rara-vaksin",
                    "synth": {
                        "layers": [
                            {"type": "rara", "level": 0.60, "rara": {"kind": "vaksin", "lakou": 0.24, "sustain": 0.40, "spread": 0.54, "rada": 0.48, "bite": 0.46, "iron": 0.54}},
                            {"type": "rara", "level": 0.40, "rara": {"kind": "manman", "lakou": 0.24, "sustain": 0.38, "spread": 0.54, "rada": 0.46, "bite": 0.46, "iron": 0.54}},
                            {"type": "rara", "level": 0.36, "rara": {"kind": "segon", "lakou": 0.24, "sustain": 0.38, "spread": 0.54, "rada": 0.46, "bite": 0.46, "iron": 0.54}},
                            {"type": "rara", "level": 0.32, "rara": {"kind": "boula", "lakou": 0.24, "sustain": 0.38, "spread": 0.54, "rada": 0.46, "bite": 0.44, "iron": 0.54}},
                            {"type": "rara", "level": 0.30, "rara": {"kind": "ogan", "lakou": 0.24, "sustain": 0.38, "spread": 0.54, "rada": 0.46, "bite": 0.44, "iron": 0.54}},
                        ],
                        "amp": "a=4ms d=115ms s=0.68 r=125ms",
                    },
                    "fx": [
                        "broadcast kind=dubcast band=0.56 spread=0.54 drive=0.54 tune=0.56 squelch=0.28 mix=0.64",
                        "filter kind=hp cutoff=420Hz",
                        "filter kind=lp cutoff=2750Hz",
                    ],
                },
                "score": t_laud.finish(),
            },
            {
                "name": "swamp-dobro-slide",
                "gain": "-7.2dB",
                "pan": -0.28,
                "auto": {"sld": {"points": pts_list([(0, -1.5), (12, 1.5), (94, -1.8), (118, 2.0), (244, -1.2), (256, 0.5)])}},
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "zither",
                            "zither": {
                                "kind": "dobro", "pick": 0.42, "body": 0.84, "bright": 0.56, "decay": 1.6,
                                "bend": {"value": 0.0, "mod": [{"src": "auto.sld", "amount": 1.0}]},
                                "swell": 0.88, "trem": 0.0,
                            },
                        }],
                        "amp": "a=30ms d=180ms s=0.84 r=90ms",
                    },
                    "fx": [
                        "lofibox kind=warpedvinyl wobble=0.40 age=0.42 tone=0.70 noise=0.0 spread=0.60 mix=0.50",
                        "filter kind=lp cutoff=4800Hz",
                                            "filter kind=hp cutoff=460Hz",
                        "filter kind=hp cutoff=460Hz",
                    ],
                },
                "score": t_dobro.finish(),
            },
            {
                "name": "french-ondioline-lead",
                "gain": "-8.2dB",
                "pan": 0.28,
                "auto": {"vib": {"points": pts_list([(30, 0.38), (90, 0.82), (196, 0.48), (236, 0.86)])}},
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "pioneer",
                            "pioneer": {
                                "kind": "ondioline", "age": 0.46, "spread": 0.68,
                                "resonator": 0.64,
                                "vibrato": {"value": 0.34, "mod": [{"src": "auto.vib", "amount": 0.48}]},
                                "tube": 0.58,
                            },
                        }],
                        "amp": "a=10ms d=140ms s=0.84 r=36ms",
                    },
                    "fx": [
                        "filter kind=lp cutoff=4800Hz",
                        "lofibox kind=warpedvinyl wobble=0.66 age=0.50 tone=0.56 noise=0.0 spread=0.56 mix=0.54",
                                            "filter kind=hp cutoff=420Hz",
                    ],
                },
                "score": t_ondio.finish(),
            },
            {
                "name": "haze-glassharp-wineglass",
                "gain": "-6.4dB",
                "pan": -0.26,
                "patch": {
                    "extends": "glassharp-glassharp",
                    "fx": [
                        "lofibox kind=warpedvinyl wobble=0.40 age=0.44 tone=0.66 noise=0.0 spread=0.58 mix=0.46",
                        "filter kind=lp cutoff=5000Hz",
                                                                    "filter kind=hp cutoff=460Hz",
                        "filter kind=hp cutoff=460Hz",
                    ],
                },
                "score": t_gharp.finish(),
            },
            {
                "name": "velvet-luzon-kudyapi-chop",
                "gain": "-5.6dB",
                "pan": 0.24,
                "patch": {
                    "extends": "luzon-kudyapi",
                    "synth": {
                        "layers": [
                            {"type": "luzon", "level": 0.62, "luzon": {"kind": "kudyapi", "cordillera": 0.24, "sustain": 0.40, "spread": 0.54, "kalinga": 0.48, "bite": 0.46, "bamboo": 0.54}},
                            {"type": "luzon", "level": 0.44, "luzon": {"kind": "tongali", "cordillera": 0.24, "sustain": 0.40, "spread": 0.52, "kalinga": 0.46, "bite": 0.44, "bamboo": 0.54}},
                            {"type": "luzon", "level": 0.34, "luzon": {"kind": "balingbing", "cordillera": 0.24, "sustain": 0.40, "spread": 0.52, "kalinga": 0.46, "bite": 0.44, "bamboo": 0.54}},
                        ],
                        "amp": "a=6ms d=110ms s=0.68 r=115ms",
                    },
                    "fx": [
                        "lofibox kind=warpedvinyl wobble=0.70 age=0.52 tone=0.40 noise=0.0 spread=0.54 mix=0.60",
                        "filter kind=hp cutoff=420Hz",
                        "filter kind=peak cutoff=1530Hz q=1.10 gain=-4.0dB",
                        "filter kind=lp cutoff=2650Hz",
                    ],
                },
                "score": t_putor.finish(),
            },
            {
                "name": "swamp-bassclarinet-echorec",
                "gain": "-7.8dB",
                "pan": -0.22,
                "patch": {
                    "synth": {
                        "layers": [
                            {
                                "type": "woodwind",
                                "woodwind": {
                                    "kind": "bassclarinet", "reed": 0.60, "keyclick": 0.44,
                                    "spread": 0.48, "breath": 0.68, "growl": 0.22, "vibrato": 0.34,
                                },
                            },
                            {
                                "type": "soundsys",
                                "level": 0.36,
                                "soundsys": {"kind": "springslap", "tank": 0.54, "sustain": 0.52, "spread": 0.62, "sweep": 0.46, "rate": 0.44, "grit": 0.42},
                            },
                        ],
                        "amp": "a=8ms d=130ms s=0.84 r=24ms",
                    },
                    "fx": [
                        "dubpre kind=tubepre sub=0.60 mid=0.58 high=0.56 drive=0.44 sweep=0.52 spread=0.54 mix=0.42",
                        "filter kind=lp cutoff=4200Hz",
                                            "filter kind=hp cutoff=420Hz",
                    ],
                },
                "score": t_bclar.finish(),
            },
            {
                "name": "velvet-chuvash-palnai-uyghur-ghijak-swampchop",
                "gain": "-5.0dB",
                "pan": 0.24,
                "auto": {"sw": {"points": pts_list([(0, 0.24), (30, 0.62), (94, 0.68), (136, 0.78), (196, 0.66), (244, 0.30), (272, 0.20)])}},
                "patch": {
                    "extends": "chuvash-palnai",
                    "synth": {
                        "layers": [
                            {"type": "chuvash", "level": 0.58, "chuvash": {"kind": "palnai", "volga": {"value": 0.36, "mod": [{"src": "auto.sw", "amount": 0.20}]}, "reed": 0.44, "bite": 0.42, "birch": 0.56, "sustain": 0.38, "spread": 0.46}},
                            {"type": "uyghur", "level": 0.48, "uyghur": {"kind": "ghijak", "muqam": {"value": 0.36, "mod": [{"src": "auto.sw", "amount": 0.18}]}, "silk": 0.44, "bite": 0.42, "mulberry": 0.56, "sustain": 0.38, "spread": 0.44}},
                            {"type": "khmer", "level": 0.36, "khmer": {"kind": "skor", "angkor": 0.26, "sustain": 0.38, "spread": 0.44, "pinpeat": 0.44, "bite": 0.42, "rosewood": 0.54}},
                            {"type": "luzon", "level": 0.34, "luzon": {"kind": "dabakan", "cordillera": 0.26, "sustain": 0.38, "spread": 0.44, "kalinga": 0.44, "bite": 0.42, "bamboo": 0.54}},
                        ],
                        "amp": "a=2ms d=95ms s=0.35 r=80ms",
                    },
                    "fx": [
                        "lofibox kind=warpedvinyl wobble=0.52 age=0.54 tone=0.34 noise=0.0 spread=0.40 mix=0.42",
                        "filter kind=hp cutoff=130Hz",
                        "filter kind=lp cutoff=920Hz",
                    ],
                },
                "score": t_swampchop.finish(),
            },
            {
                "name": "velvet-vinyl-bed",
                "gain": "-11.4dB",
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
            "gain": "0.0dB",
            "fx": [
                "filter kind=hp cutoff=52Hz",
                "filter kind=peak cutoff=38Hz q=1.30 gain=-7.2dB",
                "filter kind=peak cutoff=72Hz q=1.25 gain=-5.6dB",
                "filter kind=peak cutoff=165Hz q=0.90 gain=-4.8dB",
                "filter kind=peak cutoff=342Hz q=1.20 gain=-11.2dB",
                "filter kind=peak cutoff=740Hz q=0.85 gain=-11.2dB",
                "filter kind=peak cutoff=1250Hz q=1.00 gain=-8.2dB",
                "filter kind=peak cutoff=3400Hz q=0.90 gain=-14.2dB",
                "filter kind=highshelf cutoff=2800Hz gain=-7.2dB",
                "filter kind=highshelf cutoff=10200Hz gain=+2.2dB",
                "gain gain=+33.6dB",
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
