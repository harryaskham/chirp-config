#!/usr/bin/env python3
"""Generate chirpers14-t1 v14 'Cher Hardtune, Fibonacci Multitaps, SP-1200 Crunch & Brownface Tremolo' (z84 pin d88545a8).

Showcase of ALL FOUR newly live z84 effects — hardtune (all 5 real-time YIN+WSOLA scale-locked
pitch-correction modes), multitap (all 5 geometric & windowed-reverse 8-tap stereo delay
matrices), dac (all 5 1980s hardware sampler converter & analog filter circuits), and harmtrem
(all 5 1957-1972 tube harmonic tremolo, Magnatone varistor vibrato & Rhodes suitcase pendulum
circuits) — across 7 contrasting rondo movements (464 beats, ~273 s), unified by the D-Dorian
'Atlas' motif and written as songfmt-clean JSON:

  M1 (0..32b,    88 bpm 4/4): Hushed Rhodes Suitcase Pendulum, Golden Fibonacci Multitap & Magnatone Dawn
  M2 (32..96b,   96 bpm 4/4): 1987 SP-1200 Boom-Bap, Dorian Hardtune, Brownface Tremolo & Bounce Taps
  M3 (96..160b, 112 bpm 4/4): Cher Chromatic Hardtune, 3:4:5:7 Polyrhythm Multitaps, S950 & Optotrem
  M4 (160..232b,106 bpm 4/4): 8-Bit Mirage, Reverse Multitap Halo, Casio SK-1 & Tweed Bias-Tremolo
  M5 (232..280b,122 bpm 3/4): Magnatone Varistor, Golden/Decel Multitap & Dorian Hardtune 3/4 Waltz
  M6 (280..336b, 96 bpm 4/4): Whisper-Hushed Reverse Multitap Cathedral & Rhodes Suitcase Valley
  M7 (336..464b, 96->112->88): Faithful M2 SP-1200 Return (336..384), Grand All-4 z84 Climax
                              (384..432), and Faithful Hushed M1 Suitcase/Golden Dawn Coda (432..464)
"""

from __future__ import annotations

import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = ROOT / "songs" / "chirpers14-t1.yaml"

# Exact arithmetic form (beats)
B_M1 = 0
B_M2 = 32
B_M3 = 96
B_M4 = 160
B_M5 = 232
B_M6 = 280
B_M7_RET = 336
B_M7_CLX = 384
B_M7_CODA = 432
B_END = 464


class Lane:
    """Exact-beat score builder (notes, chords, rests, dynamics)."""

    def __init__(self) -> None:
        self.toks: list[str] = []
        self.beat: float = 0.0

    def _fmt(self, b: float) -> str:
        s = f"{b:.4f}".rstrip("0").rstrip(".")
        return s or "0"

    def rest(self, dur: float) -> None:
        if dur > 1e-6:
            self.toks.append(f"R/{self._fmt(dur)}b")
            self.beat += dur

    def seek(self, target: float) -> None:
        d = target - self.beat
        if d < -1e-5:
            raise ValueError(f"Lane backward seek: {self.beat:.4f} -> {target:.4f}")
        self.rest(d)

    def add(self, pitch: str, dur: float, vel: float | None = None) -> None:
        if pitch in ("_", "R"):
            self.rest(dur)
            return
        d = self._fmt(dur)
        if vel is not None:
            self.toks.append(f"{pitch}/{d}b@{vel:.2f}")
        else:
            self.toks.append(f"{pitch}/{d}b")
        self.beat += dur

    def seq(self, items: list[tuple[str, float, float | None]]) -> None:
        for p, d, v in items:
            self.add(p, d, v)

    def finish(self, end: float = B_END) -> str:
        self.seek(end)
        return " ".join(self.toks)


def pts_list(pts: list[tuple[float, float]]) -> list[list[object]]:
    return [[f"{b:g}b", round(float(v), 3)] for b, v in pts]


ATLAS_A: list[tuple[str, float, float]] = [
    ("D4", 1.5, 0.86), ("F4", 0.5, 0.80), ("A4", 1.5, 0.90), ("G4", 0.5, 0.82),
    ("E4", 1.0, 0.84), ("F4", 0.5, 0.78), ("D4", 1.5, 0.80), ("C4", 1.0, 0.76),
]
ATLAS_B: list[tuple[str, float, float]] = [
    ("A4", 1.0, 0.88), ("C5", 1.0, 0.92), ("B4", 0.5, 0.84), ("A4", 1.5, 0.88),
    ("G4", 1.0, 0.84), ("F4", 0.5, 0.80), ("E4", 1.0, 0.82), ("D4", 1.5, 0.86),
]
ATLAS_HIGH: list[tuple[str, float, float]] = [
    ("D5", 1.5, 0.90), ("C5", 0.5, 0.84), ("A4", 1.0, 0.88), ("G4", 1.0, 0.84),
    ("F4", 1.0, 0.82), ("A4", 1.0, 0.88), ("E4", 1.0, 0.80), ("D4", 1.0, 0.84),
]
ATLAS_WALTZ: list[tuple[str, float, float]] = [
    ("D4", 1.5, 0.84), ("F4", 0.75, 0.80), ("A4", 0.75, 0.88),
    ("G4", 1.5, 0.82), ("E4", 1.5, 0.78),
    ("A4", 1.5, 0.88), ("C5", 0.75, 0.90), ("B4", 0.75, 0.84),
    ("A4", 2.0, 0.86), ("D4", 1.0, 0.78),
]

CHORDS_4 = [
    "D3,F3,A3,C4", "C3,E3,G3,B3", "B2,D3,F3,A3", "A2,C3,E3,G3",
    "G2,B2,D3,F3", "A2,C3,E3,A3", "C3,E3,G3,A3", "D3,F3,A3,D4",
]
BASS_ROOTS = ["D2", "C2", "B1", "A1", "G1", "A1", "C2", "D2"]


def write_dawn_coda(
    start: int,
    t_ht_suit: Lane,
    t_mt_gold: Lane,
    t_ht_mag: Lane,
) -> None:
    """Faithful 8-bar (32-beat) hushed Rhodes Suitcase + Golden Fibonacci Multitap + Magnatone dawn/coda."""
    t_ht_suit.seek(start)
    for ch, d in [("D3,F3,A3,C4", 8.0), ("C3,E3,G3,B3", 8.0), ("B2,D3,F3,A3", 8.0), ("D3,F3,A3,C4", 8.0)]:
        t_ht_suit.add(ch, d, 0.44)

    for b_off, p in [(2, "A4"), (6, "F4"), (10, "G4"), (14, "E4"), (18, "A4"), (22, "C5"), (26, "D4")]:
        t_mt_gold.seek(start + b_off)
        t_mt_gold.add(p, 1.5, 0.46)

    for b_off, ch in [(0, "D4,A4"), (16, "C4,G4")]:
        t_ht_mag.seek(start + b_off)
        t_ht_mag.add(ch, 12.0, 0.36)


def write_m2_boombap(
    start: int,
    bars: int,
    t_bass_sp: Lane,
    t_kick_sp: Lane,
    t_snare_mpc: Lane,
    t_ht_brown: Lane,
    t_mt_bounce: Lane,
    t_tu_dorian: Lane,
    t_tu_penta: Lane,
) -> None:
    """Faithful 1987 SP-1200 + Brownface Tremolo + Bounce Multitap + Dorian/Penta Hardtune (M2 & M7)."""
    for bar in range(bars):
        b0 = start + bar * 4
        r = BASS_ROOTS[bar % len(BASS_ROOTS)]
        ch = CHORDS_4[bar % len(CHORDS_4)]

        t_bass_sp.seek(b0)
        t_bass_sp.seq([
            (r, 0.75, 0.90), ("R", 0.25, None), (r, 0.5, 0.80), ("A2" if bar % 2 == 0 else "G2", 0.5, 0.84),
            ("R", 0.5, None), (r, 0.75, 0.86), ("C3" if bar % 4 == 3 else "F2", 0.75, 0.82),
        ])

        # harmtrem:brownface 1961 Fender 2-way crossover groove chords
        t_ht_brown.seek(b0)
        t_ht_brown.add(ch, 3.25, 0.76)

        # multitap:bounce accelerating gravity pluck accents
        t_mt_bounce.seek(b0 + 1.5)
        t_mt_bounce.add("A4" if bar % 2 == 0 else "F4", 0.5, 0.82)
        if bar % 2 == 1:
            t_mt_bounce.seek(b0 + 3.5)
            t_mt_bounce.add("D5", 0.5, 0.80)

        t_kick_sp.seek(b0)
        t_kick_sp.seq([("C2", 0.5, 0.94), ("R", 1.0, None), ("C2", 0.5, 0.86), ("R", 0.5, None), ("C2", 0.5, 0.90), ("R", 1.0, None)])
        t_snare_mpc.seek(b0)
        t_snare_mpc.seq([("R", 1.0, None), ("D3", 0.5, 0.88), ("R", 1.5, None), ("D3", 0.5, 0.90), ("R", 0.5, None)])

    t_tu_dorian.seek(start + 8)
    t_tu_dorian.seq(ATLAS_A)
    t_tu_penta.seek(start + 24)
    t_tu_penta.seq(ATLAS_B)
    if bars >= 12:
        t_tu_dorian.seek(start + 36)
        t_tu_dorian.seq(ATLAS_A)
    if bars >= 16:
        t_tu_penta.seek(start + 52)
        t_tu_penta.seq(ATLAS_HIGH)


def write_m3_polytap(
    start: int,
    bars: int,
    t_bass_sp: Lane,
    t_kick_sp: Lane,
    t_snare_mpc: Lane,
    t_mt_poly: Lane,
    t_mt_decel: Lane,
    t_dac_s950: Lane,
    t_ht_opto: Lane,
    t_tu_chrom: Lane,
    t_tu_dorian: Lane,
) -> None:
    """Cher Chromatic Hardtune + 3:4:5:7 Polyrhythm Multitap + S950 + Optotrem (M3 & M7 climax)."""
    for bar in range(bars):
        b0 = start + bar * 4
        r = BASS_ROOTS[bar % len(BASS_ROOTS)]
        ch = CHORDS_4[bar % len(CHORDS_4)]

        t_bass_sp.seek(b0)
        for s in range(4):
            t_bass_sp.add(r, 0.5, 0.90 if s % 2 == 0 else 0.78)
            t_bass_sp.rest(0.5)

        # multitap:polyrhythm 3:4:5:7 interlocking stereo synth stabs
        t_mt_poly.seek(b0)
        t_mt_poly.add("D4" if bar % 2 == 0 else "A3", 0.5, 0.84)
        t_mt_poly.seek(b0 + 2.0)
        t_mt_poly.add("F4" if bar % 2 == 0 else "C4", 0.5, 0.82)

        # multitap:decel elastic comet chimes every 2 bars
        if bar % 2 == 1:
            t_mt_decel.seek(b0 + 1.0)
            t_mt_decel.add("A4", 1.0, 0.80)

        # dac:s950 punchy 12-bit variable-bandwidth synth arps
        t_dac_s950.seek(b0)
        t_dac_s950.seq([("D4", 0.5, 0.78), ("F4", 0.5, 0.74), ("A4", 0.5, 0.82), ("C5", 0.5, 0.76), ("A4", 0.5, 0.74), ("G4", 0.5, 0.72), ("F4", 0.5, 0.76), ("E4", 0.5, 0.72)])

        # harmtrem:optotrem Blackface CdS choppy rhythm pad
        t_ht_opto.seek(b0)
        t_ht_opto.add(ch, 3.5, 0.74)

        t_kick_sp.seek(b0)
        t_kick_sp.seq([("C2", 0.5, 0.96), ("R", 0.5, None), ("C2", 0.5, 0.84), ("R", 1.0, None), ("C2", 0.5, 0.92), ("R", 1.0, None)])
        t_snare_mpc.seek(b0)
        t_snare_mpc.seq([("R", 1.0, None), ("D3", 0.5, 0.90), ("R", 1.5, None), ("D3", 0.5, 0.92), ("R", 0.5, None)])

    t_tu_chrom.seek(start + 4)
    t_tu_chrom.seq(ATLAS_A)
    t_tu_dorian.seek(start + 12)
    t_tu_dorian.seq(ATLAS_B)
    t_tu_chrom.seek(start + 24)
    t_tu_chrom.seq(ATLAS_HIGH)
    t_tu_dorian.seek(start + 32)
    t_tu_dorian.seq(ATLAS_A)
    if bars >= 16:
        t_tu_chrom.seek(start + 44)
        t_tu_chrom.seq(ATLAS_B)
        t_tu_dorian.seek(start + 52)
        t_tu_dorian.seq(ATLAS_HIGH)


def build_song() -> dict:
    # 1. HARDTUNE (5 modes via library patches hardtune-*)
    t_tu_chrom = Lane()
    t_tu_major = Lane()
    t_tu_minor = Lane()
    t_tu_dorian = Lane()
    t_tu_penta = Lane()

    # 2. MULTITAP (5 modes; reverse halo uses feedback=0.18 to eliminate 417 Hz feedback runaway)
    t_mt_bounce = Lane()
    t_mt_decel = Lane()
    t_mt_poly = Lane()
    t_mt_gold = Lane()
    t_mt_rev = Lane()

    # 2b. z92 enrichment voices (resynth-k5000 & soundboard-grand chamber answers)
    t_z92_k5 = Lane()
    t_z92_grand = Lane()
    t_z92_grand.seek(B_M1 + 8.0)
    for p in ["D4", "A4", "G4", "F4", "C5", "A4", "E4", "D4"]:
        t_z92_grand.add(p, 3.0, 0.42)
    t_z92_k5.seek(B_M4 + 4.0)
    for p, d in [("D4,A4,C5", 16.0), ("C4,G4,B4", 16.0), ("B3,F4,A4", 16.0), ("A3,E4,G4", 16.0)]:
        t_z92_k5.add(p, d, 0.46)
    t_z92_grand.seek(B_M5 + 3.0)
    for p in ["D4,A4", "F4,C5", "G4,D5", "E4,B4", "F4,A4", "C4,G4", "D4,A4", "A3,E4"]:
        t_z92_grand.add(p, 5.25, 0.48)
    t_z92_k5.seek(B_M6 + 4.0)
    for p, d in [("D4,F4,A4,C5", 16.0), ("C4,E4,G4,B4", 16.0), ("D4,F4,A4,E5", 16.0)]:
        t_z92_k5.add(p, d, 0.34)
    t_z92_grand.seek(B_M7_CLX)
    for p in ["D4,A4,D5", "C4,G4,C5", "B3,F4,B4", "A3,E4,A4", "D4,A4,C5", "C4,G4,B4"]:
        t_z92_grand.add(p, 8.0, 0.56)
    t_z92_k5.seek(B_M7_CLX)
    for p in ["D4,F4,A4,C5", "C4,E4,G4,B4", "B3,D4,F4,A4", "A3,C4,E4,G4"]:
        t_z92_k5.add(p, 12.0, 0.54)
    t_z92_grand.seek(B_M7_CODA)
    for p in ["D4,A4", "C4,G4", "B3,F4", "D4,A4"]:
        t_z92_grand.add(p, 8.0, 0.34)

    # 3. DAC (5 modes inline: sp1200, mpc60, mirage, s950, sk1)
    t_bass_sp = Lane()
    t_kick_sp = Lane()
    t_snare_mpc = Lane()
    t_dac_mirage = Lane()
    t_dac_s950 = Lane()
    t_dac_sk1 = Lane()

    # 4. HARMTREM (5 modes inline: brownface, magnatone, optotrem, suitcase, biastrem)
    t_ht_brown = Lane()
    t_ht_mag = Lane()
    t_ht_opto = Lane()
    t_ht_suit = Lane()
    t_ht_bias = Lane()

    # =========================================================================
    # M1 (0..32b @ 88): Hushed Rhodes Suitcase, Golden Multitap & Magnatone Dawn
    # =========================================================================
    write_dawn_coda(B_M1, t_ht_suit, t_mt_gold, t_ht_mag)

    # =========================================================================
    # M2 (32..96b @ 96): 1987 SP-1200 Boom-Bap, Brownface, Bounce & Dorian Hardtune
    # =========================================================================
    write_m2_boombap(
        B_M2, 16,
        t_bass_sp, t_kick_sp, t_snare_mpc, t_ht_brown, t_mt_bounce, t_tu_dorian, t_tu_penta,
    )

    # =========================================================================
    # M3 (96..160b @ 112): Cher Chromatic, 3:4:5:7 Polyrhythm Multitap, S950 & Optotrem
    # =========================================================================
    write_m3_polytap(
        B_M3, 16,
        t_bass_sp, t_kick_sp, t_snare_mpc, t_mt_poly, t_mt_decel, t_dac_s950, t_ht_opto,
        t_tu_chrom, t_tu_dorian,
    )

    # =========================================================================
    # M4 (160..232b @ 106): 8-Bit Mirage, Reverse Multitap Halo, Casio SK-1 & Bias-Trem
    # =========================================================================
    for bar in range(18):
        b0 = B_M4 + bar * 4
        r = BASS_ROOTS[bar % len(BASS_ROOTS)]
        ch = CHORDS_4[bar % len(CHORDS_4)]

        t_bass_sp.seek(b0)
        t_bass_sp.add(r, 2.0, 0.88)
        t_bass_sp.rest(0.5)
        t_bass_sp.add(r, 1.5, 0.82)

        # dac:mirage 8-bit mu-law + resonant Curtis CEM3328 warm chord bed
        if bar % 2 == 0:
            t_dac_mirage.seek(b0)
            t_dac_mirage.add(ch, 6.0, 0.78)

        # multitap:reverse 8-tap Hann-windowed reverse echo halo
        if bar % 2 == 1:
            t_mt_rev.seek(b0 + 0.5)
            t_mt_rev.add("A4,D5" if bar % 4 == 1 else "G4,C5", 2.0, 0.78)

        # dac:sk1 crunchy 9.38 kHz Casio SK-1 percussive counter-rhythm
        t_dac_sk1.seek(b0 + 0.5)
        t_dac_sk1.seq([("A4", 0.25, 0.74), ("R", 0.75, None), ("F4", 0.25, 0.72), ("R", 0.75, None), ("D4", 0.25, 0.76), ("R", 1.25, None)])

        # harmtrem:biastrem 1959 Tweed power-tube sag rhythm guitar
        t_ht_bias.seek(b0)
        t_ht_bias.add(ch, 3.0, 0.76)

        t_kick_sp.seek(b0)
        t_kick_sp.seq([("C2", 0.5, 0.88), ("R", 1.5, None), ("C2", 0.5, 0.90), ("R", 1.5, None)])
        t_snare_mpc.seek(b0)
        t_snare_mpc.seq([("R", 2.0, None), ("D3", 0.5, 0.84), ("R", 1.5, None)])

    t_tu_minor.seek(B_M4 + 4)
    t_tu_minor.seq(ATLAS_A)
    t_tu_major.seek(B_M4 + 16)
    t_tu_major.seq(ATLAS_B)
    t_tu_minor.seek(B_M4 + 32)
    t_tu_minor.seq(ATLAS_HIGH)
    t_tu_major.seek(B_M4 + 44)
    t_tu_major.seq(ATLAS_A)
    t_tu_minor.seek(B_M4 + 56)
    t_tu_minor.seq(ATLAS_B)

    # =========================================================================
    # M5 (232..280b @ 122, 3/4 Waltz): Magnatone Varistor, Golden/Decel & Hardtune Waltz
    # =========================================================================
    for wbar in range(16):
        b0 = B_M5 + wbar * 3
        r = BASS_ROOTS[wbar % len(BASS_ROOTS)]
        ch = CHORDS_4[wbar % len(CHORDS_4)]

        t_bass_sp.seek(b0)
        t_bass_sp.add(r, 1.5, 0.84)

        t_ht_mag.seek(b0)
        t_ht_mag.add(ch, 2.5, 0.76)

        t_mt_gold.seek(b0 + 1.0)
        t_mt_gold.add("A4" if wbar % 2 == 0 else "F4", 0.5, 0.78)
        if wbar % 2 == 1:
            t_mt_decel.seek(b0 + 2.0)
            t_mt_decel.add("D5", 0.5, 0.76)

        t_kick_sp.seek(b0)
        t_kick_sp.add("C2", 0.5, 0.86)
        t_snare_mpc.seek(b0 + 2.0)
        t_snare_mpc.add("D3", 0.5, 0.78)

    t_tu_dorian.seek(B_M5 + 0)
    t_tu_dorian.seq(ATLAS_WALTZ)
    t_tu_penta.seek(B_M5 + 12)
    t_tu_penta.seq(ATLAS_WALTZ)
    t_tu_chrom.seek(B_M5 + 24)
    t_tu_chrom.seq(ATLAS_WALTZ)
    t_tu_dorian.seek(B_M5 + 36)
    t_tu_dorian.seq(ATLAS_WALTZ)

    # =========================================================================
    # M6 (280..336b @ 96): Whisper-Hushed Reverse Multitap & Rhodes Suitcase Valley
    # =========================================================================
    t_ht_suit.seek(B_M6 + 1.0)
    for ch, d in [("D3,F3,A3,C4", 15.0), ("C3,E3,G3,B3", 16.0), ("B2,D3,F3,A3", 12.0), ("A2,C3,E3,G3", 11.0)]:
        t_ht_suit.add(ch, d, 0.25)

    for b_off, p in [(4, "A4,D5"), (20, "G4,C5"), (36, "F4,A4")]:
        t_mt_rev.seek(B_M6 + b_off)
        t_mt_rev.add(p, 6.0, 0.28)

    for b_off, p in [(10, "D4"), (26, "A4"), (42, "F4")]:
        t_mt_gold.seek(B_M6 + b_off)
        t_mt_gold.add(p, 3.0, 0.26)

    # =========================================================================
    # M7 (336..464b):
    #   Part A (336..384 @ 96): Faithful 12-bar M2 SP-1200 & Brownface Return
    #   Part B (384..432 @ 112): Faithful 12-bar M3 Polytap + All-4 z84 Summit
    #   Part C (432..464 @ 88): Faithful 8-bar M1 Suitcase/Golden Dawn Coda
    # =========================================================================
    write_m2_boombap(
        B_M7_RET, 12,
        t_bass_sp, t_kick_sp, t_snare_mpc, t_ht_brown, t_mt_bounce, t_tu_dorian, t_tu_penta,
    )

    write_m3_polytap(
        B_M7_CLX, 12,
        t_bass_sp, t_kick_sp, t_snare_mpc, t_mt_poly, t_mt_decel, t_dac_s950, t_ht_opto,
        t_tu_chrom, t_tu_dorian,
    )
    for bar in range(12):
        b0 = B_M7_CLX + bar * 4
        if bar % 4 == 0:
            t_mt_rev.seek(b0)
            t_mt_rev.add("D5,A4", 2.0, 0.72)
            t_dac_mirage.seek(b0)
            t_dac_mirage.add(CHORDS_4[bar % len(CHORDS_4)], 4.0, 0.66)

    write_dawn_coda(B_M7_CODA, t_ht_suit, t_mt_gold, t_ht_mag)

    # =========================================================================
    # Live continuous automation curves across all 4 newly live z84 effects!
    # =========================================================================
    sp_clk_pts = [(32, 0.85), (64, 0.35), (96, 0.88), (128, 0.42), (160, 0.80), (336, 0.85), (364, 0.35), (416, 0.90)]
    mir_flt_pts = [(160, 0.28), (196, 0.88), (232, 0.40), (384, 0.35), (420, 0.92)]
    tu_spd_pts = [(32, 0.45), (64, 1.00), (96, 0.98), (140, 0.50), (336, 0.45), (368, 1.00), (420, 0.98)]
    tu_fmt_pts = [(32, -2.5), (68, 3.0), (96, 0.0), (132, -3.0), (256, 2.5), (336, -2.0), (380, 3.0)]
    poly_ms_pts = [(96, 0.0), (128, 380.0), (160, 120.0), (384, 0.0), (416, 420.0), (432, 160.0)]
    suit_rt_pts = [(0, 0.22), (24, 0.52), (280, 0.20), (316, 0.56), (432, 0.22), (456, 0.52)]
    brn_xov_pts = [(32, 0.22), (64, 0.78), (96, 0.35), (336, 0.22), (368, 0.80)]

    return {
        "meta": {
            "title": "Cher Hardtune, Fibonacci Multitaps, SP-1200 Crunch & Brownface Tremolo",
            "artist": "chirpers",
            "album": "Demo Tape",
        },
        "about": (
            "Demo Tape t1 v14 on live z84 pin d88545a8: showcases all four newly live z84 "
            "effects (hardtune x5, multitap x5, dac x5, harmtrem x5 — 20 modes) across "
            "a 7-movement D-Dorian Atlas rondo."
        ),
        "event_stable": True,
        "tempo": [
            {"at": f"{B_M1}b", "bpm": 88, "meter": "4/4"},
            {"at": f"{B_M2}b", "bpm": 96, "meter": "4/4"},
            {"at": f"{B_M3}b", "bpm": 112, "meter": "4/4"},
            {"at": f"{B_M4}b", "bpm": 106, "meter": "4/4"},
            {"at": f"{B_M5}b", "bpm": 122, "meter": "3/4"},
            {"at": f"{B_M6}b", "bpm": 96, "meter": "4/4"},
            {"at": f"{B_M7_RET}b", "bpm": 96, "meter": "4/4"},
            {"at": f"{B_M7_CLX}b", "bpm": 112, "meter": "4/4"},
            {"at": f"{B_M7_CODA}b", "bpm": 88, "meter": "4/4"},
        ],
        "tracks": [
            # --- 1. HARDTUNE (5 modes via library patches hardtune-*) ---
            {
                "name": "tu_dorian_live", "gain": "-3.2dB", "pan": -0.14,
                "patch": {
                    "extends": "hardtune-dorian",
                    "fx": [{
                        "type": "hardtune", "kind": "dorian",
                        "speed": {"value": 0.0, "mod": [{"src": "auto.spd", "amount": 1.0}]},
                        "amount": 0.98,
                        "formant": {"value": 0.0, "mod": [{"src": "auto.fmt", "amount": 1.0}]},
                        "root": 2, "humanize": 0.10, "mix": 1.0,
                    }],
                },
                "auto": {
                    "spd": {"points": pts_list(tu_spd_pts)},
                    "fmt": {"points": pts_list(tu_fmt_pts)},
                },
                "score": t_tu_dorian.finish(),
            },
            {
                "name": "tu_chromatic_cher", "gain": "-3.5dB", "pan": 0.16,
                "patch": "hardtune-chromatic",
                "score": t_tu_chrom.finish(),
            },
            {
                "name": "tu_pentatonic", "gain": "-3.8dB", "pan": 0.22,
                "patch": "hardtune-pentatonic",
                "score": t_tu_penta.finish(),
            },
            {
                "name": "tu_minor", "gain": "-4.0dB", "pan": -0.22,
                "patch": "hardtune-minor",
                "score": t_tu_minor.finish(),
            },
            {
                "name": "tu_major", "gain": "-4.2dB", "pan": 0.24,
                "patch": "hardtune-major",
                "score": t_tu_major.finish(),
            },

            # --- 2. MULTITAP (5 modes via library patches multitap-*) ---
            {
                "name": "mt_golden_fib", "gain": "-4.8dB", "pan": 0.0,
                "patch": "multitap-golden",
                "score": t_mt_gold.finish(),
            },
            {
                "name": "mt_bounce_grav", "gain": "-4.8dB", "pan": -0.28,
                "patch": "multitap-bounce",
                "score": t_mt_bounce.finish(),
            },
            {
                "name": "mt_polyrhythm", "gain": "-4.5dB", "pan": 0.0,
                "patch": {
                    "extends": "multitap-polyrhythm",
                    "fx": [{
                        "type": "multitap", "kind": "polyrhythm",
                        "time_ms": {"value": 300.0, "mod": [{"src": "auto.tms", "amount": 1.0}]},
                        "feedback": 0.54, "tone": 0.74, "spread": 0.92, "tilt": -0.10, "mix": 0.64,
                    }],
                },
                "auto": {"tms": {"points": pts_list(poly_ms_pts)}},
                "score": t_mt_poly.finish(),
            },
            {
                "name": "mt_decel_comet", "gain": "-5.0dB", "pan": 0.26,
                "patch": "multitap-decel",
                "score": t_mt_decel.finish(),
            },
            {
                "name": "mt_reverse_halo", "gain": "-5.8dB", "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [
                            {"type": "osc", "wave": "tri", "level": 0.72},
                            {"type": "osc", "wave": "sine", "ratio": 2.0, "level": 0.28},
                        ],
                        "amp": "30ms 0 0.86 460ms",
                    },
                    "fx": [
                        "multitap kind=reverse time_ms=640 feedback=0.18 tone=0.66 spread=0.92 tilt=0.22 mix=0.68"
                    ],
                },
                "score": t_mt_rev.finish(),
            },
            {
                "name": "z92_k5000_answer", "gain": "-7.5dB", "pan": -0.28,
                "patch": {"extends": "resynth-k5000"},
                "score": t_z92_k5.finish(),
            },
            {
                "name": "z92_grand_soundboard", "gain": "-7.2dB", "pan": 0.30,
                "patch": {"extends": "soundboard-grand"},
                "score": t_z92_grand.finish(),
            },

            # --- 3. DAC (5 modes inline: sp1200, mpc60, mirage, s950, sk1) ---
            {
                "name": "bass_sp1200", "gain": "-1.6dB", "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [
                            {"type": "osc", "wave": "saw", "level": 0.64},
                            {"type": "osc", "wave": "sine", "ratio": 0.5, "level": 0.54},
                        ],
                        "filters": [{"kind": "lp", "cutoff": "720Hz", "q": 1.1}],
                        "amp": "6ms 0 0.92 160ms",
                    },
                    "fx": [{
                        "type": "dac", "kind": "sp1200",
                        "clock": {"value": 0.0, "mod": [{"src": "auto.clk", "amount": 1.0}]},
                        "filter": 0.78, "grit": 0.42, "res": 0.28, "stereo": 0.20, "mix": 0.78,
                    }],
                },
                "auto": {"clk": {"points": pts_list(sp_clk_pts)}},
                "score": t_bass_sp.finish(),
            },
            {
                "name": "kick_sp1200", "gain": "-0.8dB", "pan": 0.0,
                "patch": {
                    "synth": {"layers": [{"type": "drum", "decay": "460ms", "sweep": 1.7}], "amp": "1ms 0 1 400ms"},
                    "fx": ["dac kind=sp1200 clock=0.68 filter=0.80 grit=0.45 res=0.25 stereo=0.0 mix=0.72"],
                },
                "score": t_kick_sp.finish(),
            },
            {
                "name": "snare_mpc60", "gain": "-3.5dB", "pan": 0.06,
                "patch": {
                    "synth": {"layers": [{"type": "snare", "snare": {"kind": "snare", "wires": 0.74, "shell": 0.76, "damp": 0.18}}], "amp": "1ms 0 1 240ms"},
                    "fx": ["dac kind=mpc60 clock=0.76 filter=0.82 grit=0.40 res=0.22 stereo=0.30 mix=0.82"],
                },
                "score": t_snare_mpc.finish(),
            },
            {
                "name": "pad_mirage_8bit", "gain": "-5.2dB", "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{"type": "strings", "strings": {"kind": "solina", "ensemble": 0.72, "swell": 0.35}}],
                        "amp": "60ms 0 0.86 480ms",
                    },
                    "fx": [{
                        "type": "dac", "kind": "mirage", "clock": 0.62,
                        "filter": {"value": 0.0, "mod": [{"src": "auto.flt", "amount": 1.0}]},
                        "grit": 0.48, "res": 0.58, "stereo": 0.60, "mix": 0.88,
                    }],
                },
                "auto": {"flt": {"points": pts_list(mir_flt_pts)}},
                "score": t_dac_mirage.finish(),
            },
            {
                "name": "arp_s950_12bit", "gain": "-5.5dB", "pan": -0.34,
                "patch": {
                    "synth": {
                        "layers": [{"type": "osc", "wave": "saw", "level": 0.62}],
                        "filters": [{"kind": "lp", "cutoff": "2800Hz", "q": 1.5}],
                        "amp": "3ms 0 0.88 150ms",
                    },
                    "fx": ["dac kind=s950 clock=0.58 filter=0.68 grit=0.42 res=0.35 stereo=0.55 mix=0.86"],
                },
                "score": t_dac_s950.finish(),
            },
            {
                "name": "perc_sk1_lofi", "gain": "-6.2dB", "pan": 0.38,
                "patch": {
                    "synth": {"layers": [{"type": "pluck", "decay": "0.5s", "bright": 0.75}], "amp": "2ms 0 0.90 120ms"},
                    "fx": ["dac kind=sk1 clock=0.52 filter=0.70 grit=0.58 res=0.30 stereo=0.65 mix=0.90"],
                },
                "score": t_dac_sk1.finish(),
            },

            # --- 4. HARMTREM (5 modes inline: suitcase, brownface, magnatone, optotrem, biastrem) ---
            {
                "name": "ht_suitcase_rhodes", "gain": "-4.8dB", "pan": 0.0,
                "patch": {
                    "synth": {"layers": [{"type": "epiano", "epiano": {"kind": "rhodes", "bark": 0.28, "bell": 0.55, "trem": 0.0}}], "amp": "25ms 0 0.88 520ms"},
                    "fx": [{
                        "type": "harmtrem", "kind": "suitcase",
                        "rate": {"value": 0.0, "mod": [{"src": "auto.rt", "amount": 1.0}]},
                        "depth": 0.86, "xover": 0.45, "bias": 0.32, "spread": 0.92, "mix": 0.92,
                    }],
                },
                "auto": {"rt": {"points": pts_list(suit_rt_pts)}},
                "score": t_ht_suit.finish(),
            },
            {
                "name": "ht_brownface_gtr", "gain": "-5.0dB", "pan": 0.0,
                "patch": {
                    "synth": {"layers": [{"type": "epiano", "epiano": {"kind": "wurli", "bark": 0.45, "bell": 0.45, "trem": 0.0}}], "amp": "12ms 0 0.86 320ms"},
                    "fx": [{
                        "type": "harmtrem", "kind": "brownface", "rate": 0.50, "depth": 0.84,
                        "xover": {"value": 0.0, "mod": [{"src": "auto.xov", "amount": 1.0}]},
                        "bias": 0.42, "spread": 0.75, "mix": 0.90,
                    }],
                },
                "auto": {"xov": {"points": pts_list(brn_xov_pts)}},
                "score": t_ht_brown.finish(),
            },
            {
                "name": "ht_magnatone_vib", "gain": "-5.5dB", "pan": 0.0,
                "patch": {
                    "synth": {"layers": [{"type": "epiano", "epiano": {"kind": "rhodes", "bark": 0.22, "bell": 0.60, "trem": 0.0}}], "amp": "30ms 0 0.86 460ms"},
                    "fx": ["harmtrem kind=magnatone rate=0.44 depth=0.86 xover=0.48 bias=0.38 spread=0.78 mix=0.92"],
                },
                "score": t_ht_mag.finish(),
            },
            {
                "name": "ht_optotrem_pad", "gain": "-5.5dB", "pan": 0.0,
                "patch": {
                    "synth": {"layers": [{"type": "osc", "wave": "saw", "level": 0.58}], "filters": [{"kind": "lp", "cutoff": "1900Hz", "q": 1.2}], "amp": "14ms 0 0.86 280ms"},
                    "fx": ["harmtrem kind=optotrem rate=0.62 depth=0.88 xover=0.42 bias=0.34 spread=0.72 mix=0.90"],
                },
                "score": t_ht_opto.finish(),
            },
            {
                "name": "ht_biastrem_tweed", "gain": "-5.2dB", "pan": 0.0,
                "patch": {
                    "synth": {"layers": [{"type": "epiano", "epiano": {"kind": "wurli", "bark": 0.50, "bell": 0.42, "trem": 0.0}}], "amp": "12ms 0 0.86 300ms"},
                    "fx": ["harmtrem kind=biastrem rate=0.48 depth=0.82 xover=0.40 bias=0.58 spread=0.70 mix=0.90"],
                },
                "score": t_ht_bias.finish(),
            },
        ],
        "master": {
            "gain": "0.0dB",
            "fx": [
                "gain gain=-2.6dB",
                "filter kind=hp cutoff=46Hz",
                "aura kind=pultec warmth=0.35 amount=0.22 freq=80Hz mix=0.30",
                "aura kind=iron warmth=0.32 amount=0.25 freq=160Hz mix=0.30",
                "filter kind=peak cutoff=420Hz q=0.70 gain=-4.0dB",
                "filter kind=highshelf cutoff=2400Hz gain=5.8dB",
                "limiter ceiling=-1.3dB",
            ],
        },
    }


def main() -> None:
    song = build_song()
    out = json.dumps(song, indent=2) + "\n"
    OUT.write_text(out)
    print(f"Wrote {OUT} ({len(out)} bytes, {B_END} beats, {len(song['tracks'])} tracks)")


if __name__ == "__main__":
    main()
