#!/usr/bin/env python3
"""Generator for chirpers15-t5 v1 (live z115 pin efd14ad5):
"Bramble & Brass" — Instrumental Wonky UK Hip-Hop (High Focus / GhostTown style, NO VOCALS).

6-movement 298-beat (~205 s) swaggering Brighton jazz-brass & Soviet-synth UK boom-bap for "Crooked Wax":
  S1 (0..32,   92 bpm 4/4, D Hungarian Minor): Dusty Brass & Polivoks Crate Intro
  S2 (32..96,  92 bpm 4/4, D Hungarian Minor): Head-Snap Boom-Bap (A) — Acoustic360/REDDI bass,
                                               Compex/SP-303 808+909 pocket, snarling ophicleide &
                                               carnyx horn stabs, Soviet Yunost vibrato chords &
                                               kulintang bronze kettle-gong chops
  S3 (96..138, 80 bpm 7/4, Bb Lydian-Aug):     Crooked 7/4 Kettle-Gong Breakdown — amadinda/ranat
                                               hardwood interlocks, lur bronze drone & santur mist
  S4 (138..202,92 bpm 4/4, G Minor-9th):       High Focus Beat-Switch (B) — snarling Polivoks synth
                                               riff, cumbus aluminum banjo-oud chops, tangentpiano
                                               quoting t3's Velvet Swamp motif transposed to D Dorian
  S5 (202..266,92 bpm 4/4, D Hungarian Minor): Full Brass & Synth Reprise (A')
  S6 (266..298,69 bpm 4/4, D Hungarian Minor): Half-Speed Tape-Drag Coda — clean digital silence tail
"""

from __future__ import annotations

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "songs" / "chirpers15-t5.yaml"

S1, S2, S3, S4, S5, S6, END = 0, 32, 96, 138, 202, 266, 298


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
    # 1. SUB & ACOUSTIC-360 FUNKY SOLID-STATE BASS
    # ------------------------------------------------------------------
    t_sub = Lane()
    t_bass = Lane()

    # S1 (4/4, 8 bars = 32 beats)
    for bar in range(4, 8):
        b0 = S1 + bar * 4
        r = ["D1", "Bb1", "G#1", "A1"][bar - 4]
        t_sub.seek(b0)
        t_sub.add(r, 0.58, 0.56)

    # S2 (A, 92 bpm 4/4, 16 bars, D Hungarian Minor: D - F - G# - A - Bb - C#)
    a_sub = ["D1", "D1", "Bb1", "A1", "D1", "G#1", "Bb1", "A1"]
    a_bs = ["D2", "D2", "Bb2", "A2", "D2", "G#2", "Bb2", "A2"]
    for bar in range(16):
        b0 = S2 + bar * 4
        r = a_sub[bar % 8]
        rb = a_bs[bar % 8]
        if bar == 15:
            for off, d, v in [(0.0, 0.38, 0.94), (1.66, 0.30, 0.86)]:
                t_sub.seek(b0 + off)
                t_sub.add(r, d, v)
                t_bass.seek(b0 + off)
                t_bass.add(rb, 0.11, v * 0.84)
        else:
            m4 = bar % 4
            lr = a_sub[(bar + 1) % 8]
            lrb = a_bs[(bar + 1) % 8]
            if m4 == 0:
                seq = [(0.0, r, rb, 1.05, 0.96), (1.36, r, rb, 0.42, 0.80), (2.26, r, rb, 0.58, 0.90), (3.12, r, rb, 0.64, 0.84)]
            elif m4 == 1:
                seq = [(0.0, r, rb, 0.94, 0.94), (1.28, r, rb, 0.48, 0.82), (2.26, r, rb, 0.62, 0.90), (3.36, lr, lrb, 0.48, 0.84)]
            elif m4 == 2:
                seq = [(0.0, r, rb, 1.28, 0.98), (1.72, r, rb, 0.44, 0.82), (2.44, r, rb, 0.54, 0.88), (3.16, r, rb, 0.62, 0.86)]
            else:
                seq = [(0.0, r, rb, 0.88, 0.96), (1.18, r, rb, 0.44, 0.80), (2.06, r, rb, 0.56, 0.90), (2.84, lr, lrb, 0.46, 0.84), (3.44, r, rb, 0.42, 0.82)]
            for idx_n, (off, sr, srb, d, v) in enumerate(seq):
                if idx_n not in (0, 2, 3):
                    continue
                t_sub.seek(b0 + off)
                t_sub.add(sr, round(min(0.62, d * 0.56), 3), v)
                t_bass.seek(b0 + off)
                t_bass.add(srb, round(min(0.11, d * 0.12), 3), v * 0.82)

    # S3 (7/4 Crooked Kettle-Gong Breakdown, 80 bpm, 6 bars = 42 beats, hushed spooky contrast!)
    for bar in range(6):
        b0 = S3 + bar * 7
        r = ["Bb1", "C1", "E1", "F#1", "Bb1", "A1"][bar]
        rb = ["Bb2", "C2", "E2", "F#2", "Bb2", "A2"][bar]
        t_sub.seek(b0)
        t_sub.add(r, 0.45, 0.36)
        t_bass.seek(b0 + 0.05)
        t_bass.add(rb, 0.14, 0.30)

    # S4 (B beat-switch, 92 bpm 4/4, 16 bars, G Minor-9th)
    b_sub = ["G1", "G1", "Eb1", "D1", "C1", "F1", "Eb1", "D1"]
    b_bs = ["G2", "G2", "Eb2", "D2", "C2", "F2", "Eb2", "D2"]
    for bar in range(16):
        b0 = S4 + bar * 4
        r = b_sub[bar % 8]
        rb = b_bs[bar % 8]
        if bar == 15:
            t_sub.seek(b0)
            t_sub.add("A1", 0.38, 0.82)
        else:
            m4 = bar % 4
            lr = b_sub[(bar + 1) % 8]
            lrb = b_bs[(bar + 1) % 8]
            if m4 == 0:
                seq = [(0.0, r, rb, 0.84, 0.96), (1.06, r, rb, 0.42, 0.82), (1.76, r, rb, 0.64, 0.90), (2.72, r, rb, 0.46, 0.84), (3.36, r, rb, 0.48, 0.86)]
            elif m4 == 1:
                seq = [(0.0, r, rb, 1.10, 0.96), (1.46, r, rb, 0.50, 0.84), (2.34, r, rb, 0.62, 0.90), (3.34, lr, lrb, 0.48, 0.84)]
            elif m4 == 2:
                seq = [(0.0, r, rb, 0.78, 0.98), (0.98, r, rb, 0.42, 0.80), (1.78, r, rb, 0.74, 0.92), (2.86, r, rb, 0.68, 0.86)]
            else:
                seq = [(0.0, r, rb, 0.86, 0.96), (1.12, r, rb, 0.46, 0.84), (1.92, lr, lrb, 0.56, 0.88), (2.74, r, rb, 0.48, 0.86), (3.40, lr, lrb, 0.44, 0.86)]
            for idx_n, (off, sr, srb, d, v) in enumerate(seq):
                if idx_n not in (0, 2, 3):
                    continue
                t_sub.seek(b0 + off)
                t_sub.add(sr, round(min(0.62, d * 0.56), 3), v)
                t_bass.seek(b0 + off)
                t_bass.add(srb, round(min(0.11, d * 0.12), 3), v * 0.82)

    # S5 (A' full brass & synth reprise, 92 bpm 4/4, 16 bars)
    for bar in range(16):
        b0 = S5 + bar * 4
        r = a_sub[bar % 8]
        rb = a_bs[bar % 8]
        m4 = (bar + 2) % 4
        lr = a_sub[(bar + 1) % 8]
        lrb = a_bs[(bar + 1) % 8]
        if m4 == 0:
            seq = [(0.0, r, rb, 1.05, 0.96), (1.36, r, rb, 0.42, 0.80), (2.26, r, rb, 0.58, 0.92), (3.12, r, rb, 0.64, 0.84)]
        elif m4 == 1:
            seq = [(0.0, r, rb, 0.94, 0.96), (1.28, r, rb, 0.48, 0.82), (2.26, r, rb, 0.62, 0.92), (3.36, lr, lrb, 0.48, 0.86)]
        elif m4 == 2:
            seq = [(0.0, r, rb, 1.28, 0.98), (1.72, r, rb, 0.44, 0.84), (2.44, r, rb, 0.54, 0.90), (3.16, r, rb, 0.62, 0.86)]
        else:
            seq = [(0.0, r, rb, 0.88, 0.96), (1.18, r, rb, 0.44, 0.82), (2.06, r, rb, 0.56, 0.92), (2.84, lr, lrb, 0.46, 0.86), (3.44, r, rb, 0.42, 0.84)]
        for idx_n, (off, sr, srb, d, v) in enumerate(seq):
            if idx_n not in (0, 2, 3):
                continue
            t_sub.seek(b0 + off)
            t_sub.add(sr, round(min(0.62, d * 0.56), 3), v)
            t_bass.seek(b0 + off)
            t_bass.add(srb, round(min(0.11, d * 0.12), 3), v * 0.84)

    # S6 (69 bpm half-speed drag coda, 8 bars = 32 beats — ends by beat 286 for silent tail!)
    for bar in range(4):
        b0 = S6 + bar * 4
        t_sub.seek(b0)
        t_sub.add(["D1", "Bb1", "A1", "D1"][bar], 0.50, 0.48 - bar * 0.08)

    # ------------------------------------------------------------------
    # 2. SWAGGERING 92 BPM BRIGHTON BOOM-BAP DRUMS + CLAY-POT GHOSTS
    # ------------------------------------------------------------------
    t_808 = Lane()
    t_909 = Lane()
    t_perc = Lane()

    for bar in range(6, 8):
        b0 = S1 + bar * 4
        for off, note, v in [(0.0, "C2", 0.64), (1.05, "D3", 0.56), (2.60, "C2", 0.58), (3.05, "D3", 0.66)]:
            t_808.seek(b0 + off)
            t_808.add(note, 0.22, v)

    for bar in range(16):
        b0 = S2 + bar * 4
        if bar == 15:
            for off, note, v in [(0.0, "C2", 0.94), (1.08, "D3", 0.90), (2.34, "C2", 0.80), (3.40, "D3", 0.84)]:
                t_808.seek(b0 + off)
                t_808.add(note, 0.20, v)
            for off, note, v in [(0.0, "F#4", 0.68), (1.08, "D3,F#4", 0.90), (3.40, "D3,A4", 0.84)]:
                t_909.seek(b0 + off)
                t_909.add(note, 0.20, v)
        else:
            m4 = bar % 4
            if m4 == 0:
                k_hits = [(0.0, "C2", 0.96), (1.08, "D3", 0.78), (1.36, "C2", 0.76), (2.26, "C2", 0.92), (3.08, "D3", 0.82)]
                h_hits = [(0.0, "F#4", 0.70), (0.60, "F#4", 0.46), (1.08, "D3,F#4", 0.94), (1.62, "F#4", 0.50), (2.02, "F#4", 0.68), (2.60, "F#4", 0.44), (3.08, "D3,F#4", 0.96), (3.64, "A4", 0.58)]
                p_hits = [(0.34, "D4", 0.56), (0.78, "G3", 0.58), (1.72, "D4", 0.62), (2.37, "G3", 0.56), (3.36, "G3", 0.60), (3.72, "D4", 0.54)]
            elif m4 == 1:
                k_hits = [(0.0, "C2", 0.94), (0.76, "C2", 0.68), (1.08, "D3", 0.78), (1.36, "C2", 0.76), (2.26, "C2", 0.90), (2.76, "C2", 0.72), (3.08, "D3", 0.84)]
                h_hits = [(0.0, "F#4", 0.68), (1.08, "D3,F#4", 0.94), (1.42, "D3", 0.44), (2.02, "F#4", 0.66), (2.62, "A4", 0.54), (3.08, "D3,F#4", 0.96), (3.64, "F#4", 0.48)]
                p_hits = [(0.52, "G3", 0.58), (1.72, "D4", 0.64), (2.78, "G3", 0.58), (3.36, "D4", 0.60)]
            elif m4 == 2:
                k_hits = [(0.0, "C2", 0.98), (1.08, "D3", 0.80), (1.82, "C2", 0.74), (2.26, "C2", 0.92), (3.08, "D3", 0.84), (3.72, "C2", 0.68)]
                h_hits = [(0.0, "F#4", 0.72), (0.36, "F#4", 0.42), (1.08, "D3,F#4", 0.94), (1.62, "F#4", 0.52), (2.02, "A4", 0.58), (3.08, "D3,F#4", 0.96), (3.62, "F#4", 0.50)]
                p_hits = [(0.34, "D4", 0.60), (0.78, "G3", 0.56), (2.37, "G3", 0.62), (3.36, "G3", 0.58), (3.72, "D4", 0.56)]
            else:
                k_hits = [(0.0, "C2", 0.96), (1.08, "D3", 0.82), (1.36, "C2", 0.76), (2.26, "C2", 0.90), (2.76, "C2", 0.72), (3.08, "D3", 0.88), (3.54, "D3", 0.68)]
                h_hits = [(0.0, "F#4", 0.70), (0.60, "F#4", 0.48), (1.08, "D3,F#4", 0.96), (1.62, "F#4", 0.52), (2.02, "F#4", 0.70), (2.78, "F#4", 0.52), (3.08, "D3,F#4", 0.96), (3.64, "A4", 0.64)]
                p_hits = [(0.34, "D4", 0.58), (1.36, "G3", 0.58), (1.72, "D4", 0.62), (2.37, "G3", 0.60), (3.36, "G3", 0.64), (3.72, "D4", 0.58)]
            for off, note, v in k_hits:
                if off not in (0.0, 1.08, 2.26, 3.08):
                    continue
                t_808.seek(b0 + off)
                t_808.add(note, 0.16, v)
            for off, note, v in [x for x in h_hits if "D3" in x[1] or x[0] in (0.0, 2.02, 3.64)]:
                t_909.seek(b0 + off)
                t_909.add(note, 0.09, v)
            for off, p, v in p_hits[:1]:
                t_perc.seek(b0 + off)
                t_perc.add(p, 0.14, v)

    # S3 (7/4 Hushed Breakdown, 6 bars: sparse whisper rims & ghost clicks!)
    for bar in range(6):
        b0 = S3 + bar * 7
        t_808.seek(b0)
        t_808.add("C2", 0.22, 0.24)
        t_909.seek(b0 + 2.06)
        t_909.add("D3", 0.18, 0.22)
        for off, p, v in [(0.68, "G3", 0.34), (3.44, "D4", 0.38), (5.42, "G3", 0.34)]:
            t_perc.seek(b0 + off)
            t_perc.add(p, 0.20, v)

    # S4 (B beat-switch, 92 bpm 4/4, 16 bars)
    for bar in range(16):
        b0 = S4 + bar * 4
        if bar == 15:
            for off, note, v in [(0.0, "C2", 0.94), (1.08, "D3", 0.90), (2.02, "C2", 0.84)]:
                t_808.seek(b0 + off)
                t_808.add(note, 0.20, v)
        else:
            for off, note, v in [(0.0, "C2", 0.96), (1.08, "D3", 0.80), (1.76, "C2", 0.92), (3.08, "D3", 0.84)]:
                t_808.seek(b0 + off)
                t_808.add(note, 0.16, v)
            for off, note, v in [(0.0, "F#4", 0.70), (1.08, "D3,F#4", 0.94), (2.02, "F#4", 0.66), (3.08, "D3,F#4", 0.96), (3.58, "A4", 0.56)]:
                t_909.seek(b0 + off)
                t_909.add(note, 0.09, v)
            t_perc.seek(b0 + 0.64)
            t_perc.add("D4", 0.14, 0.58)

    # S5 (A' full reprise, 92 bpm 4/4, 16 bars)
    for bar in range(16):
        b0 = S5 + bar * 4
        for off, note, v in [(0.0, "C2", 0.96), (1.08, "D3", 0.80), (2.26, "C2", 0.94), (3.08, "D3", 0.84)]:
            t_808.seek(b0 + off)
            t_808.add(note, 0.16, v)
        for off, note, v in [(0.0, "F#4", 0.68), (1.08, "D3,F#4", 0.94), (2.02, "F#4", 0.66), (3.08, "D3,F#4", 0.96), (3.64, "A4", 0.56)]:
            t_909.seek(b0 + off)
            t_909.add(note, 0.09, v)
        t_perc.seek(b0 + 1.72)
        t_perc.add("D4", 0.14, 0.60)

    # S6 (69 bpm half-speed coda, bars 0..3 only!)
    for bar in range(4):
        b0 = S6 + bar * 4
        t_808.seek(b0)
        t_808.add("C2", 0.24, 0.72 - bar * 0.14)
        if bar < 3:
            t_909.seek(b0 + 1.06)
            t_909.add("D3", 0.20, 0.58 - bar * 0.14)

    # ------------------------------------------------------------------
    # 3. BRASS, SOVIET SYNTH & BRONZE KETTLE-GONG PALETTE
    # ------------------------------------------------------------------
    t_brass = Lane()    # Signature dark ophicleide + carnyx horn riff (S1, S2, S5, S6)
    t_yunost = Lane()   # 1981 Soviet Yunost vibrato poly chords (S1, S2, S5, S6)
    t_kulin = Lane()    # Mindanao bossed bronze kulintang gong chops (S2, S3, S5)
    t_ranat = Lane()    # Thai hardwood ranat interlocking 7/4 breakdown (S3, S4)
    t_lur = Lane()      # Nordic bronze lur low-brass drone swells (S3, S6)
    t_poli = Lane()     # 1982 Formanta Polivoks snarling analog beat-switch lead (S4, S5)
    t_cumbus = Lane()   # Turkish aluminum banjo-oud choppy break (S4, S5)
    t_tang = Lane()     # Tangentpiano quoting t3's Velvet Swamp motif in D Dorian (S4)
    t_ans = Lane()      # 1958 Photo-ANS Russian optical glass-plate spectral swell (S1, S3, S6)
    t_ampico = Lane()   # 1922 Ampico tack-felt honky-tonk offbeat chops (S2, S5)
    t_pyro = Lane()     # Live z116 glassharp-pyrophone singing-flame organ pipes (S3 7/4, S6 coda)
    t_koau = Lane()     # Live z116 polynesia-koauau breathy wooden flute (S1, S3 7/4, S6 coda)
    t_melo = Lane()     # Haunting dub melodica through King Tubby spring-dub echo (S2, S3 7/4, S5)

    # S1 (4/4 Intro, 8 bars)
    s1_ch = ["D3,F3,A3,C#4", "Bb2,D3,F3,A3", "G#2,B2,D3,F3", "A2,C#3,E3,G3"]
    for bar in range(8):
        t_yunost.seek(S1 + bar * 4)
        t_yunost.add(s1_ch[bar % 4], 1.2, 0.34)
    for bar in (0, 2, 4, 6):
        t_brass.seek(S1 + bar * 4 + 0.5)
        t_brass.add(["D3,A3", "Bb2,F3", "G#2,D3", "A2,E3"][bar // 2], 0.90, 0.42)

    # S2 (A, 92 bpm 4/4, 16 bars): crooked Hungarian-minor brass hook + Yunost chords + kulintang chops!
    brass_hook = [
        (0.0, "D4", 0.52, 0.84), (0.60, "F4", 0.44, 0.76), (1.10, "G#4", 0.66, 0.86),
        (1.88, "A4", 0.56, 0.80), (2.60, "Bb4", 0.44, 0.76), (3.18, "A4", 0.64, 0.80),
        (4.0, "D4", 0.46, 0.80), (4.58, "C#5", 0.62, 0.86), (5.36, "Bb4", 0.48, 0.80),
        (6.06, "A4", 0.46, 0.76), (6.72, "G#4", 0.44, 0.74), (7.28, "F4", 0.52, 0.78),
    ]
    brass_answer = [
        (0.0, "D4", 0.52, 0.84), (0.60, "E4", 0.42, 0.74), (1.10, "F4", 0.50, 0.80),
        (1.72, "G#4", 0.68, 0.86), (2.56, "A4", 0.54, 0.82), (3.22, "G#4", 0.58, 0.78),
        (4.0, "F4", 0.48, 0.80), (4.60, "A4", 0.56, 0.84), (5.32, "C#5", 0.52, 0.86),
        (6.02, "Bb4", 0.46, 0.78), (6.68, "G#4", 0.46, 0.76), (7.28, "E4", 0.50, 0.76),
    ]
    for rep in range(8):
        b0 = S2 + rep * 8
        phrase = brass_answer if rep in (3, 7) else brass_hook
        for off, p, d, v in phrase:
            if rep % 2 == 1 and off >= 4.0 and off < 7.2:
                continue
            if rep == 7 and off >= 6.0:
                continue
            t_brass.seek(b0 + off)
            t_brass.add(p, round(d * 0.24, 3), v)
    yun_chop = [
        [(0.0, 0.40, 0.66), (4.0, 0.36, 0.60)],
        [(0.0, 0.38, 0.64), (2.86, 0.30, 0.58), (4.0, 0.42, 0.64)],
        [(0.0, 0.42, 0.66), (4.24, 0.36, 0.60)],
        [(0.0, 0.36, 0.64), (2.56, 0.30, 0.60), (4.0, 0.42, 0.66)],
    ]
    for rep in range(8):
        b0 = S2 + rep * 8
        ch = s1_ch[rep % 4]
        for off, d, v in yun_chop[rep % 4]:
            t_yunost.seek(b0 + off)
            t_yunost.add(ch, d, v)
    kul_pats = [
        [(0.5, 0), (1.56, 1), (2.74, 2)],
        [(0.28, 1), (1.32, 2), (2.28, 3), (3.34, 0)],
        [(0.62, 2), (1.84, 0), (3.06, 3)],
        [(0.28, 0), (1.08, 3), (2.06, 2), (3.12, 1)],
    ]
    for bar in range(16):
        b0 = S2 + bar * 4
        if bar % 2 == 1:
            for off, idx in kul_pats[(bar // 2) % 4]:
                t_kulin.seek(b0 + off)
                t_kulin.add(["A4", "Bb4", "D5", "G#4"][(idx + bar) % 4], 0.26, 0.70)

    # S3 (7/4 Hushed Kettle-Gong Breakdown, 80 bpm, 6 bars, Bb Lydian-Aug)
    for bar in range(6):
        b0 = S3 + bar * 7
        t_lur.seek(b0)
        t_lur.add(["Bb3,F4", "C4,G4", "E3,B3", "F#3,C#4", "Bb3,F4", "A3,E4"][bar], 1.2, 0.36)
        seq = [("Bb4", 0.9), ("D5", 0.9), ("F#5", 0.9), ("E5", 0.9), ("C5", 0.9), ("A4", 0.9), ("F#4", 0.9)]
        for k, (p, d) in enumerate(seq):
            t_ranat.seek(b0 + k * 0.96)
            t_ranat.add(p, d * 0.55, 0.30 if k % 2 == 0 else 0.22)
        for off, p in [(0.0, "Bb4"), (2.33, "E5"), (4.66, "F#5")]:
            t_kulin.seek(b0 + off)
            t_kulin.add(p, 0.8, 0.26)

    # S4 (B beat-switch, 92 bpm 4/4, 16 bars, G Minor-9th): Polivoks + cumbus + tangentpiano quoting t3's Swamp Hook in D Dorian!
    swamp_quote = [
        (0.0, "D5", 0.48, 0.80), (0.58, "F5", 0.42, 0.74), (1.10, "A5", 0.62, 0.82),
        (1.90, "B4", 0.54, 0.78), (2.60, "C5", 0.44, 0.74), (3.18, "A4", 0.62, 0.78),
    ]
    g_ch = ["G3,Bb3,D4,F4", "Eb3,G3,Bb3,D4", "C3,Eb3,G3,Bb3", "D3,F#3,A3,C4"]
    for bar in range(16):
        b0 = S4 + bar * 4
        if bar < 15:
            if bar % 2 == 0:
                for off, p, d, v in swamp_quote:
                    t_tang.seek(b0 + off)
                    t_tang.add(p, round(d * 0.24, 3), v)
            else:
                for off, d, v in [(0.0, 0.30, 0.78), (2.56, 0.30, 0.78)]:
                    t_tang.seek(b0 + off)
                    t_tang.add(g_ch[bar % 4], d, v)
            if bar % 2 == 1:
                for k, off in enumerate([0.56, 1.84, 3.10]):
                    t_cumbus.seek(b0 + off)
                    t_cumbus.add(["G4", "Bb4", "D5", "F5", "C5"][(k + bar) % 5], 0.34, 0.76)
            if bar % 2 == 0:
                t_poli.seek(b0)
                t_poli.add(["G3", "Eb3", "C3", "D3"][(bar // 2) % 4], 0.56, 0.76)
                t_poli.seek(b0 + 2.2)
                t_poli.add(["Bb3", "G3", "F3", "A3"][(bar // 2) % 4], 0.52, 0.74)
            else:
                t_ranat.seek(b0 + 1.5)
                t_ranat.add("G5", 0.6, 0.62)

    # S5 (A' full reprise, 92 bpm 4/4, 16 bars)
    for rep in range(8):
        b0 = S5 + rep * 8
        phrase = brass_answer if rep % 2 == 1 else brass_hook
        for off, p, d, v in phrase:
            if rep % 2 == 1 and off >= 4.0 and off < 7.2:
                continue
            if rep == 7 and off >= 6.0:
                continue
            t_brass.seek(b0 + off)
            t_brass.add(p, round(d * 0.24, 3), v)
    for rep in range(8):
        b0 = S5 + rep * 8
        ch = s1_ch[rep % 4]
        for off, d, v in yun_chop[(rep + 1) % 4]:
            t_yunost.seek(b0 + off)
            t_yunost.add(ch, d, v + 0.02)
    for bar in range(1, 16, 2):
        b0 = S5 + bar * 4
        t_poli.seek(b0 + 1.56)
        t_poli.add(["D4", "Bb3", "G#3", "A3"][(bar // 2) % 4], 0.54, 0.70)
        t_cumbus.seek(b0 + 0.5)
        t_cumbus.add(["A4", "Bb4", "D5", "F4"][(bar // 2) % 4], 0.48, 0.68)
        t_kulin.seek(b0 + 2.74)
        t_kulin.add("D5", 0.6, 0.66)

    # S6 (69 bpm half-speed coda — silent after beat 286!)
    for bar in range(4):
        b0 = S6 + bar * 4
        t_yunost.seek(b0)
        t_yunost.add(s1_ch[bar], 0.95, 0.46 - bar * 0.08)
        if bar < 3:
            t_brass.seek(b0 + 0.75)
            t_brass.add(["D4", "Bb3", "A3"][bar], 0.80, 0.48 - bar * 0.10)
    t_lur.seek(S6 + 8)
    t_lur.add("D3,A3", 1.2, 0.36)

    # New v2 cellar library-record layers (zero vocals):
    # 1. 1958 Photo-ANS spectral glass-plate swells (S1, S3 7/4 breakdown, S6 coda)
    for bar, ch in [(0, "D3,A3"), (4, "G#2,D3")]:
        t_ans.seek(S1 + bar * 4)
        t_ans.add(ch, 2.4, 0.34)
    for bar, ch in [(0, "Bb2,F#3"), (2, "E2,B2"), (4, "Bb2,E3")]:
        t_ans.seek(S3 + bar * 7)
        t_ans.add(ch, 3.6, 0.22)
    t_ans.seek(S6 + 2.0)
    t_ans.add("D3,F3,A3", 3.0, 0.32)

    # 2. 1922 Ampico pneumatic tack-felt player piano answering odd bars in S2 & S5
    for start in (S2, S5):
        for bar in range(1, 16, 2):
            b0 = start + bar * 4
            ch = s1_ch[(bar // 2) % 4]
            for off, d, v in [(0.60, 0.24, 0.64), (3.12, 0.28, 0.66)]:
                t_ampico.seek(b0 + off)
                t_ampico.add(ch, d, v)

    # Live z116 layers (strictly zero vocals, D Hungarian Minor / Bb Lydian-Aug 7/4):
    # 1. glassharp-pyrophone singing-flame chords across S3 7/4 breakdown (6 bars of 7) & S6 coda
    for bar, ch in [(0, "Bb4,F#5"), (2, "D5,A5"), (4, "C5,G#5")]:
        t_pyro.seek(S3 + bar * 7)
        t_pyro.add(ch, 3.4, 0.26)
    t_pyro.seek(S6)
    t_pyro.add("D4,A4", 2.6, 0.22)

    # 2. polynesia-koauau breathy Maori flute drifts in S1, S3 7/4 & S6 coda
    for bar, p in [(0, "A4"), (4, "G#4")]:
        t_koau.seek(S1 + bar * 4)
        t_koau.add(p, 2.2, 0.30)
    for bar, p in [(0, "F#5"), (3, "C#5")]:
        t_koau.seek(S3 + bar * 7)
        t_koau.add(p, 2.8, 0.26)
    t_koau.seek(S6)
    t_koau.add("F4", 2.2, 0.22)

    # Haunting dub melodica phrases answering every 4th bar (S2, S5) and S3 7/4 breakdown
    for bar, seq in [
        (3, [(1.62, "A4", 0.9), (2.66, "G#4", 0.6), (3.32, "F4", 0.8)]),
        (7, [(1.62, "C#5", 0.9), (2.66, "Bb4", 0.6), (3.32, "A4", 0.8)]),
        (11, [(1.62, "G#4", 0.9), (2.66, "F4", 0.6), (3.32, "D4", 0.8)]),
        (15, [(1.62, "Bb4", 0.9), (2.66, "A4", 0.6), (3.32, "G#4", 0.8)]),
    ]:
        for off, p, d in seq:
            t_melo.seek(S2 + bar * 4 + off)
            t_melo.add(p, round(d * 0.52, 3), 0.60)
    for bar, p in [(1, "F#4"), (3, "Bb4"), (5, "C5")]:
        t_melo.seek(S3 + bar * 7 + 3.35)
        t_melo.add(p, 0.85, 0.48)
    for bar, seq in [
        (3, [(1.62, "A4", 0.9), (2.66, "G#4", 0.6), (3.32, "F4", 0.8)]),
        (7, [(1.62, "D5", 0.9), (2.66, "C#5", 0.6), (3.32, "A4", 0.8)]),
        (11, [(1.62, "Bb4", 0.9), (2.66, "G#4", 0.6), (3.32, "F4", 0.8)]),
    ]:
        for off, p, d in seq:
            t_melo.seek(S5 + bar * 4 + off)
            t_melo.add(p, round(d * 0.52, 3), 0.60)

    t_vbed = Lane()
    for b_pos in range(S1, S6 + 22, 16):
        t_vbed.seek(b_pos)
        t_vbed.add("C3", min(15.8, S6 + 22 - b_pos), 0.24 if (b_pos < S2 or b_pos >= S6) else (0.26 if S3 <= b_pos < S4 else 0.62))

    def to_crate(s: str) -> str:
        return s.replace("D3", "D2").replace("F#4", "F#2").replace("A4", "A#2")

    # 20th track: dark gated burma-pattala + tsonga-mbila crate-chop voice (900 Hz cellar LP, S3 3:7 interlock)
    t_brasschop = Lane()
    # S1 (0..32b, D Hungarian Minor): 2 dusty brass-crate knocks
    t_brasschop.seek(S1 + 11.5)
    t_brasschop.add("D3,A3", 0.28, 0.64)
    t_brasschop.seek(S1 + 27.5)
    t_brasschop.add("G#3,C#4", 0.26, 0.60)
    # S2 (32..96b, 4/4 D Hungarian Minor, 92 bpm): sparse odd-bar head-snap answers
    s2_stabs = [
        [(1.38, "F3,G#3", 0.24, 0.78), (3.62, "E3", 0.22, 0.72)],
        [(1.62, "D3,A3", 0.24, 0.80), (3.38, "C#4", 0.22, 0.72)],
        [(0.88, "Bb3", 0.22, 0.74), (2.62, "A3,D4", 0.26, 0.82)],
        [(1.38, "G#3,C#4", 0.24, 0.78), (3.55, "D3", 0.22, 0.74)],
    ]
    for bar in range(1, 16, 2):
        b0 = S2 + bar * 4.0
        for off, pt, d, v in s2_stabs[(bar // 2) % 4]:
            t_brasschop.seek(b0 + off)
            t_brasschop.add(pt, d, v)
    # S3 (96..138b, 7/4 Bb Lydian-Aug, 6 bars x 7b = 42b): crisp 3-against-7 hardwood interlock
    s3_notes = ["Bb3", "D4", "F#4", "A4", "E4", "C4", "G#3", "D4", "F#4", "Bb3", "E4", "C4"]
    for k in range(12):
        b0 = S3 + 1.5 + k * 3.0
        if b0 + 0.35 > S4 - 1.5:
            break
        t_brasschop.seek(b0)
        t_brasschop.add(s3_notes[k % len(s3_notes)], 0.26, 0.72 if k % 2 == 0 else 0.62)
    # S4 (138..202b, 4/4 G Minor-9th beat-switch): odd-bar syncopated chops answering tangentpiano
    s4_chops = [
        [(1.50, "G3,A3", 0.24, 0.82), (3.25, "F3", 0.22, 0.76)],
        [(0.75, "Bb3,D4", 0.24, 0.78), (2.75, "C4", 0.24, 0.74)],
        [(1.25, "Eb3,A3", 0.24, 0.84), (3.50, "D3", 0.22, 0.78)],
    ]
    for bar in range(1, 16, 2):
        b0 = S4 + bar * 4.0
        for off, pt, d, v in s4_chops[(bar // 2) % 3]:
            t_brasschop.seek(b0 + off)
            t_brasschop.add(pt, d, v)
    # S5 (202..266b, 4/4 D Hungarian Minor reprise): sparse odd-bar answers
    for bar in range(1, 16, 2):
        b0 = S5 + bar * 4.0
        for off, pt, d, v in s2_stabs[(bar // 2 + 2) % 4]:
            t_brasschop.seek(b0 + off)
            t_brasschop.add(pt, d, v * 0.94)
    # S6 (266..298b, half-speed tape-drag coda): 2 dying knocks, clean silence well before END
    t_brasschop.seek(S6 + 3.5)
    t_brasschop.add("D3,A3", 0.28, 0.54)
    t_brasschop.seek(S6 + 13.5)
    t_brasschop.add("F3,G#3", 0.26, 0.40)

    return {
        "meta": {
            "artist": "The Chirpers",
            "album": "Crooked Wax",
            "title": "Bramble & Brass",
            "track": 5,
            "year": 2026,
            "genre": "Instrumental Wonky UK Hip-Hop",
        },
        "about": (
            "chirpers15-t5 v25 ('Bramble & Brass') on live z130 pin 78263c37 (rolled all 6 crate-chop tracks onto all 5 live z130 engines via extends: uyghur, rara, chuvash, khmer, luzon; strictly instrumental, 7/7 GhostTown dynamics) (prior v24 on z129: (compositional upgrade adding 20th dark gated burma-pattala + tsonga-mbila crate-chop dialogue with S3 3:7 Bb-Lydian-Aug interlock through warpedvinyl + 900 Hz LP cellar filter & lifting photoans floor; strictly instrumental, GhostTown 7/7 dynamics) (rolled onto all 15/15 live z129 modes via extends across tsonga x5, nubia x5, burma x5 in 5 dark gated piratefm/walkie/dubcast chops; strictly instrumental, GhostTown 7/7 dynamics) — built from v18 (call-and-response GhostTown mid-band unlock: S4 odd-bar cumbia-canademillo answering even-bar tangentpiano quote, S5 odd-rep brass breathing windows, staccato dub-melodica sighs & 2.5 kHz dark cellar shelf pulling >3k, mid_hold & mid_cuts into GhostTown range) (deep GhostTown MPC-gate & dark-cellar overhaul: 0.46x/0.42x sub/bass pockets, 0.38x ophicleide brass chops with odd-rep breathing pockets, staccato mapuche/palmwine/polivoks/tangentpiano/ampico answers, and darker master high-shelf rolloff) (weaves all 4 newly live z124 engines: mapuche trutruka/erke/kultrun, cumbia gaitahembra/tambora, palmwine gome, forro sanfona/zabumba via library patches while preserving GhostTown cellar dynamics) (MPC note-gate phrasing overhaul: crisp 0.64-0.78b organetto chops, 0.66x brass stabs, 0.72x sub/bass pockets, hushed S3 7/4 cellar valley, stripped shimmerbox/freezebox washes, maloya-bobre library patch, darker 3.8 kHz tilt) (darker gated GhostTown dynamics pass + all 3 live z123 engines: taranta organetto/cetera/tammorra, greatlakes marovany/uhadi, maloya bobre/rouler): strictly instrumental Brighton boom-bap weaving live z121 iberia-dulzaina/rabel, arctic-topshur/chatkhan/qilaut, cajun cajunfiddle, and broadcast piratefm/walkie/dubcast into the GhostTown alley pocket; weaves all five newly live z117 engines (cratekit mpc3000/dustbreak drums, heatbox otoboum/analogheat/sherman/mutator/frostwave saturation & VCF, crushbox bugcrusher/biscuit 8-bit crunch, freezebox infinite/superego held sustain, and nordicfolk hummel zither) + lifts tack-ampico-chops (+6.5 dB) out of burial into swaggering "
            "92/80/92/69 bpm High Focus / GhostTown instrumental UK hip-hop (zero vocals). "
            "D Hungarian Minor & Bb Lydian-Augmented 4/4-7/4-4/4 pocket with dark worldbrass "
            "(ophicleide & lur), Soviet eastbloc synths (Polivoks & Yunost), bronze kulintang & "
            "Thai ranat mallets, cumbus banjo-oud, tangentpiano quoting t3's Velvet Swamp motif "
            "in S4, 1958 Photo-ANS glass-plate swells, 1922 Ampico tack-felt chops, singing-flame glassharp pyrophone pipes, Maori polynesia koauau flutes, microsynth synthpedal grit, and Acoustic-360 / REDDI / Compex / SP-303 crunch."
        ),
        "event_stable": True,
        "tempo": [
            {"at": f"{S1}b", "bpm": 92, "meter": "4/4"},
            {"at": f"{S2}b", "bpm": 92, "meter": "4/4"},
            {"at": f"{S3}b", "bpm": 80, "meter": "7/4"},
            {"at": f"{S4}b", "bpm": 92, "meter": "4/4"},
            {"at": f"{S5}b", "bpm": 92, "meter": "4/4"},
            {"at": f"{S6}b", "bpm": 69, "meter": "4/4"},
        ],
        "tracks": [
            # --- 1. SUB & ACOUSTIC-360 BASS ---
            {
                "name": "bramble-sub-808",
                "gain": "-1.0dB",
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
                "name": "bramble-bass-a360",
                "gain": "-10.2dB",
                "pan": 0.0,
                "patch": {
                    "extends": "bassamp-acoustic360",
                    "fx": [
                        "filter kind=lp cutoff=680Hz",
                        "filter kind=peak cutoff=235Hz q=0.58 gain=-14.5dB",
                        "dubpre kind=shakascoop sub=0.72 mid=0.50 high=0.48 drive=0.46 sweep=0.48 spread=0.18 mix=0.38",
                        "heatbox kind=sherman drive=0.44 cutoff=0.58 env_amt=0.38 res=0.34 spread=0.16 mix=0.34",
                        "dibox kind=noble drive=0.62 body=0.72 air=0.40 pad=0.08 spread=0.14 mix=0.86",
                        "limitbox kind=rs124 drive=0.56 release=0.14 tone=0.54 iron=0.72 spread=0.12 mix=0.46",
                    ],
                },
                "score": t_bass.finish(),
            },

            # --- 2. 92 BPM BRIGHTON BOOM-BAP DRUMS ---
            {
                "name": "bramble-crate-mpc3000-otoboum",
                "gain": "-3.6dB",
                "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "cratekit",
                            "cratekit": {"kind": "mpc3000", "room": 0.16, "sub": 0.84, "spread": 0.24, "grit": 0.14, "tune": 0.46, "snap": 0.74},
                        }],
                        "amp": "a=1ms d=36ms s=0.12 r=10ms",
                    },
                    "fx": [
                        "heatbox kind=otoboum drive=0.48 cutoff=0.64 env_amt=0.42 res=0.34 spread=0.22 mix=0.42",
                        "limitbox kind=compex drive=0.64 release=0.14 tone=0.66 iron=0.70 spread=0.18 mix=0.52",
                        "filter kind=peak cutoff=220Hz q=0.65 gain=-11.5dB",
                    ],
                },
                "score": to_crate(t_808.finish()),
            },
            {
                "name": "bramble-crate-dustbreak-heat",
                "gain": "-1.8dB",
                "pan": 0.04,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "cratekit",
                            "cratekit": {"kind": "dustbreak", "room": 0.16, "sub": 0.62, "spread": 0.34, "grit": 0.14, "tune": 0.52, "snap": 0.84},
                        }],
                        "amp": "a=1ms d=32ms s=0.10 r=10ms",
                    },
                    "fx": [
                        "heatbox kind=analogheat drive=0.44 cutoff=0.68 env_amt=0.40 res=0.34 spread=0.28 mix=0.40",
                        "lofibox kind=sp303 wobble=0.16 age=0.44 tone=0.76 noise=0.0 spread=0.30 mix=0.44",
                        "limitbox kind=la3a drive=0.60 release=0.14 tone=0.74 iron=0.64 spread=0.26 mix=0.50",
                        "filter kind=peak cutoff=185Hz q=0.65 gain=-7.5dB",
                    ],
                },
                "score": to_crate(t_909.finish()),
            },
            {
                "name": "bramble-talkdrum-tama",
                "gain": "+0.2dB",
                "pan": -0.22,
                "patch": {
                    "extends": "talkdrum-tama",
                    "synth": {
                        "layers": [
                            {"type": "talkdrum", "talkdrum": {"kind": "tama", "squeeze": 0.62, "strike": 0.86, "rattle": 0.56, "cavity": 0.68, "damp": 0.18, "spread": 0.66}},
                            {"type": "talkdrum", "level": 0.48, "talkdrum": {"kind": "shekere", "squeeze": 0.56, "strike": 0.88, "rattle": 0.90, "cavity": 0.60, "damp": 0.18, "spread": 0.68}},
                            {"type": "caucasus", "level": 0.34, "caucasus": {"kind": "dhol", "gorge": 0.48, "sustain": 0.62, "spread": 0.60, "mugham": 0.42, "bite": 0.72, "wood": 0.76}},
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

            # --- 3. DARK BRASS, SOVIET SYNTH & BRONZE MALLETS ---
            {
                "name": "alley-ophicleide-rs124",
                "gain": "-8.2dB",
                "pan": -0.20,
                "auto": {"ob": {"points": pts_list([(32, 0.44), (96, 0.86), (202, 0.54), (258, 0.90)])}},
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "worldbrass",
                            "worldbrass": {
                                "kind": "ophicleide", "bell": 0.64, "hall": 0.46, "spread": 0.62,
                                "overblow": {"value": 0.42, "mod": [{"src": "auto.ob", "amount": 0.44}]},
                                "breath": 0.46, "buzz": 0.44,
                            },
                        }],
                        "amp": "a=8ms d=120ms s=0.84 r=22ms",
                    },
                    "fx": [
                        "dubpre kind=rotaryiso sub=0.58 mid=0.62 high=0.56 drive=0.42 sweep=0.52 spread=0.56 mix=0.40",
                        "filter kind=lp cutoff=4800Hz",
                        "lofibox kind=genloss wobble=0.68 age=0.52 tone=0.58 noise=0.0 spread=0.54 mix=0.60",
                        "filter kind=hp cutoff=440Hz",
                    ],
                },
                "score": t_brass.finish(),
            },
            {
                "name": "bramble-uyghur-dutar-piratefm",
                "gain": "-9.8dB",
                "pan": 0.20,
                "patch": {
                    "extends": "uyghur-dutar",
                    "synth": {
                        "layers": [
                            {"type": "uyghur", "level": 0.64, "uyghur": {"kind": "dutar", "muqam": 0.46, "silk": 0.46, "bite": 0.44, "mulberry": 0.52, "sustain": 0.40, "spread": 0.52}},
                            {"type": "uyghur", "level": 0.42, "uyghur": {"kind": "rawap", "muqam": 0.46, "silk": 0.44, "bite": 0.44, "mulberry": 0.52, "sustain": 0.40, "spread": 0.52}},
                            {"type": "uyghur", "level": 0.34, "uyghur": {"kind": "satar", "muqam": 0.44, "silk": 0.44, "bite": 0.44, "mulberry": 0.52, "sustain": 0.40, "spread": 0.52}},
                        ],
                        "amp": "a=6ms d=115ms s=0.68 r=120ms",
                    },
                    "fx": [
                        "broadcast kind=piratefm band=0.56 spread=0.58 drive=0.54 tune=0.56 squelch=0.28 mix=0.62",
                        "lofibox kind=warpedvinyl wobble=0.72 age=0.54 tone=0.44 noise=0.0 spread=0.52 mix=0.62",
                        "filter kind=hp cutoff=440Hz",
                        "filter kind=lp cutoff=2650Hz",
                    ],
                },
                "score": t_yunost.finish(),
            },
            {
                "name": "bramble-rara-vaksin-walkie",
                "gain": "-9.0dB",
                "pan": -0.24,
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
                        "amp": "a=4ms d=115ms s=0.68 r=120ms",
                    },
                    "fx": [
                        "broadcast kind=walkie band=0.56 spread=0.56 drive=0.54 tune=0.56 squelch=0.28 mix=0.62",
                        "lofibox kind=shallowwater wobble=0.54 age=0.48 tone=0.44 noise=0.0 spread=0.54 mix=0.56",
                        "filter kind=hp cutoff=440Hz",
                        "filter kind=lp cutoff=2650Hz",
                    ],
                },
                "score": t_kulin.finish(),
            },
            {
                "name": "bramble-chuvash-shapar-chop",
                "gain": "-9.4dB",
                "pan": 0.24,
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
                        "lofibox kind=warpedvinyl wobble=0.72 age=0.52 tone=0.44 noise=0.0 spread=0.58 mix=0.60",
                        "filter kind=hp cutoff=440Hz",
                        "filter kind=lp cutoff=2650Hz",
                    ],
                },
                "score": t_ranat.finish(),
            },
            {
                "name": "bramble-khmer-krapeu-chop",
                "gain": "+1.0dB",
                "pan": -0.16,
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
                        "lofibox kind=warpedvinyl wobble=0.70 age=0.52 tone=0.44 noise=0.0 spread=0.56 mix=0.56",
                        "filter kind=hp cutoff=240Hz",
                        "filter kind=lp cutoff=2550Hz",
                    ],
                },
                "score": t_lur.finish(),
            },
            {
                "name": "soviet-polivoks-snarl",
                "gain": "-8.8dB",
                "pan": 0.18,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "eastbloc",
                            "eastbloc": {"kind": "polivoks", "detune": 0.56, "sub": 0.44, "spread": 0.60, "cutoff": 0.72, "res": 0.62, "grit": 0.64},
                        }],
                        "amp": "a=3ms d=115ms s=0.86 r=16ms",
                    },
                    "fx": ["crushbox kind=bugcrusher bits=0.46 downsample=0.24 tone=0.68 drive=0.44 spread=0.46 mix=0.36", "heatbox kind=frostwave drive=0.44 cutoff=0.66 env_amt=0.42 res=0.40 spread=0.46 mix=0.36", "limitbox kind=altec436 drive=0.64 release=0.50 tone=0.68 iron=0.72 spread=0.48 mix=0.74", "filter kind=hp cutoff=440Hz"],
                },
                "score": t_poli.finish(),
            },
            {
                "name": "bramble-gugak-haegeum-ukstepper",
                "gain": "-8.2dB",
                "pan": -0.22,
                "patch": {
                    "extends": "gugak-haegeum",
                    "synth": {
                        "layers": [{
                            "type": "gugak",
                            "gugak": {"kind": "haegeum", "hall": 0.56, "sustain": 0.78, "spread": 0.66, "nonghyeon": 0.62, "strike": 0.64, "wood": 0.72},
                        }],
                        "amp": "a=6ms d=120ms s=0.84 r=20ms",
                    },
                    "fx": ["dubpre kind=ukstepper sub=0.60 mid=0.60 high=0.58 drive=0.44 sweep=0.52 spread=0.50 mix=0.44", "heatbox kind=mutator drive=0.42 cutoff=0.68 env_amt=0.40 res=0.38 spread=0.46 mix=0.32", "dibox kind=countryman drive=0.56 body=0.64 air=0.74 pad=0.10 spread=0.46 mix=0.84", "filter kind=hp cutoff=440Hz"],
                },
                "score": t_cumbus.finish(),
            },
            {
                "name": "tangentpiano-swamp-quote",
                "gain": "-8.4dB",
                "pan": 0.22,
                "patch": {
                    "extends": "earlykeys-tangentpiano",
                    "fx": ["dibox kind=fishman drive=0.56 body=0.66 air=0.74 pad=0.10 spread=0.50 mix=0.86", "filter kind=hp cutoff=440Hz"],
                },
                "score": t_tang.finish(),
            },
            {
                "name": "soviet-photoans-glass",
                "gain": "-5.2dB",
                "pan": -0.28,
                "auto": {"res": {"points": pts_list([(0, 0.42), (112, 0.86), (274, 0.50)])}},
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "pioneer",
                            "pioneer": {
                                "kind": "photoans", "age": 0.48, "spread": 0.76,
                                "resonator": {"value": 0.40, "mod": [{"src": "auto.res", "amount": 0.48}]},
                                "vibrato": 0.46, "tube": 0.56,
                            },
                        }],
                        "amp": "a=24ms d=160ms s=0.84 r=45ms",
                    },
                    "fx": [
                        "filter kind=hp cutoff=460Hz",
                        "filter kind=hp cutoff=460Hz",
                        "filter kind=lp cutoff=4200Hz",
                    ],
                },
                "score": t_ans.finish(),
            },
            {
                "name": "tack-ampico-chops",
                "gain": "-2.4dB",
                "pan": 0.28,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "carousel",
                            "carousel": {
                                "kind": "ampico", "perc": 0.66, "cabinet": 0.60, "spread": 0.66,
                                "crank": 0.54, "register": 0.62, "age": 0.68,
                            },
                        }],
                        "amp": "a=2ms d=110ms s=0.84 r=14ms",
                    },
                    "fx": [
                        "djfx kind=vinylsim depth=0.40 rate=0.36 tone=0.68 drive=0.32 spread=0.44 mix=0.38",
                        "lofibox kind=genloss wobble=0.46 age=0.46 tone=0.78 noise=0.0 spread=0.58 mix=0.54",
                        "filter kind=hp cutoff=440Hz",
                        "filter kind=lp cutoff=5200Hz",
                    ],
                },
                "score": t_ampico.finish(),
            },
            {
                "name": "bramble-glassharp-pyrophone",
                "gain": "-5.4dB",
                "pan": -0.26,
                "patch": {
                    "extends": "glassharp-pyrophone",
                    "fx": [
                        "lofibox kind=warpedvinyl wobble=0.40 age=0.44 tone=0.66 noise=0.0 spread=0.58 mix=0.46",
                        "filter kind=hp cutoff=460Hz",
                        "filter kind=hp cutoff=460Hz",
                        "filter kind=lp cutoff=5000Hz",
                                            ],
                },
                "score": t_pyro.finish(),
            },
            {
                "name": "bramble-luzon-kudyapi-dubcast",
                "gain": "-3.2dB",
                "pan": 0.24,
                "patch": {
                    "extends": "luzon-kudyapi",
                    "synth": {
                        "layers": [
                            {"type": "luzon", "level": 0.62, "luzon": {"kind": "kudyapi", "cordillera": 0.24, "sustain": 0.40, "spread": 0.54, "kalinga": 0.48, "bite": 0.46, "bamboo": 0.54}},
                            {"type": "luzon", "level": 0.44, "luzon": {"kind": "tongali", "cordillera": 0.24, "sustain": 0.40, "spread": 0.52, "kalinga": 0.46, "bite": 0.44, "bamboo": 0.54}},
                            {"type": "luzon", "level": 0.34, "luzon": {"kind": "balingbing", "cordillera": 0.24, "sustain": 0.40, "spread": 0.52, "kalinga": 0.46, "bite": 0.44, "bamboo": 0.54}},
                        ],
                        "amp": "a=5ms d=110ms s=0.68 r=115ms",
                    },
                    "fx": [
                        "broadcast kind=dubcast band=0.56 spread=0.56 drive=0.52 tune=0.56 squelch=0.28 mix=0.60",
                        "lofibox kind=warpedvinyl wobble=0.70 age=0.52 tone=0.42 noise=0.0 spread=0.54 mix=0.58",
                        "filter kind=hp cutoff=440Hz",
                        "filter kind=peak cutoff=1530Hz q=1.10 gain=-4.0dB",
                        "filter kind=lp cutoff=2550Hz",
                    ],
                },
                "score": t_koau.finish(),
            },
            {
                "name": "bramble-dub-melodica",
                "gain": "-8.4dB",
                "pan": 0.22,
                "auto": {"cup": {"points": pts_list([(32, 0.35), (96, 0.78), (202, 0.42), (254, 0.84)])}},
                "patch": {
                    "synth": {
                        "layers": [
                            {
                                "type": "harmonica",
                                "harmonica": {
                                    "kind": "melodica", "breath": 0.72, "bend": 0.0,
                                    "cup": {"value": 0.35, "mod": [{"src": "auto.cup", "amount": 0.50}]},
                                    "vibrato": 0.36, "bullet": 0.22,
                                },
                            },
                            {
                                "type": "soundsys",
                                "level": 0.42,
                                "soundsys": {"kind": "dubchord", "tank": 0.54, "sustain": 0.54, "spread": 0.64, "sweep": 0.48, "rate": 0.44, "grit": 0.44},
                            },
                        ],
                        "amp": "a=8ms d=125ms s=0.82 r=26ms",
                    },
                    "fx": [
                        "dubpre kind=tubepre sub=0.60 mid=0.58 high=0.58 drive=0.44 sweep=0.52 spread=0.56 mix=0.42",
                        "filter kind=hp cutoff=440Hz",
                        "filter kind=lp cutoff=4600Hz",
                    ],
                },
                "score": t_melo.finish(),
            },
            {
                "name": "bramble-chuvash-palnai-uyghur-ghijak-brasschop",
                "gain": "-5.4dB",
                "pan": -0.24,
                "auto": {"sw": {"points": pts_list([(0, 0.24), (32, 0.62), (96, 0.72), (138, 0.78), (202, 0.66), (266, 0.30), (298, 0.20)])}},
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
                        "filter kind=lp cutoff=900Hz",
                    ],
                },
                "score": t_brasschop.finish(),
            },
            {
                "name": "bramble-vinyl-bed",
                "gain": "-10.6dB",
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
                "width width=0.74 mono_below=140Hz",
                "filter kind=hp cutoff=52Hz",
                "filter kind=peak cutoff=38Hz q=1.30 gain=-8.6dB",
                "filter kind=peak cutoff=72Hz q=1.25 gain=-7.3dB",
                "filter kind=peak cutoff=165Hz q=0.90 gain=-5.4dB",
                "filter kind=peak cutoff=342Hz q=1.20 gain=-11.8dB",
                "filter kind=peak cutoff=740Hz q=0.85 gain=-11.6dB",
                "filter kind=peak cutoff=1250Hz q=0.95 gain=-9.0dB",
                "filter kind=peak cutoff=2100Hz q=0.95 gain=-3.4dB",
                "filter kind=peak cutoff=3400Hz q=0.90 gain=-14.0dB",
                "filter kind=highshelf cutoff=2800Hz gain=-9.2dB",
                "filter kind=highshelf cutoff=10200Hz gain=+0.6dB",
                "gain gain=+34.6dB",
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
