#!/usr/bin/env python3
"""Generator for chirpers14-t1: 'Bellows & Air' (chirper-zero, Demo Tape Track 1).

Showcases only the newly landed `type: reed` physical free-reed engine (pin 30347648)
across all five chambers (`shruti`, `harmonium`, `bandoneon`, `accordion` musette, `sheng`)
and all four rank modes (`single`, `double`, `octave`, `musette`), using the five additive
library patches (`reed-shruti`, `reed-harmonium`, `reed-bandoneon`, `reed-musette`,
`reed-sheng`) with live continuous `auto` bellows expression, audible pressure-coupled pitch
sag on exhales, and mechanical valve transients.

Form (exact beat arithmetic):
  S1 Varanasi Dusk      :   0.. 64b (16 bars of 4/4 @  84 bpm, 45.7 s) — D Dorian / Raga Kafi
  S2 San Telmo Midnight :  64..136b (18 bars of 4/4 @ 112 bpm, 38.6 s) — D Harmonic Minor tango
  S3 Montmartre Waltz   : 136..220b (28 bars of 3/4 @ 138 bpm, 36.5 s) — G Major / E Minor 3/4 musette
  S4 Bamboo Pavilion    : 220..276b (14 bars of 4/4 @  72 bpm, 46.7 s) — D Pentatonic quartal sheng
  S5 Five Chambers      : 276..364b (22 bars of 4/4 @ 108 bpm, 48.9 s) — D Dorian back-and-forth finale
Total: 364 beats = 216.4 s (+ 4.0 s tail = 220.4 s).
"""

import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / "songs" / "chirpers14-t1.yaml"

# Exact section boundaries in absolute song beats.
S1_START, S1_BEATS = 0, 64      # 16 bars x 4b @ 84 bpm
S2_START, S2_BEATS = 64, 72     # 18 bars x 4b @ 112 bpm
S3_START, S3_BEATS = 136, 84    # 28 bars x 3b @ 138 bpm (3/4)
S4_START, S4_BEATS = 220, 56    # 14 bars x 4b @ 72 bpm
S5_START, S5_BEATS = 276, 88    # 22 bars x 4b @ 108 bpm
TOTAL_BEATS = S5_START + S5_BEATS


def fmt_b(b: float) -> str:
    if abs(b - round(b)) < 1e-6:
        return f"{int(round(b))}b"
    return f"{b:.3f}".rstrip("0").rstrip(".") + "b"


def wave_points(start_b: float, end_b: float, period_b: float, lo: float, hi: float,
                phase: float = 0.0, step_b: float = 1.0) -> list[list]:
    """Generate smooth sinusoidal bellows automation points across [start_b, end_b]."""
    pts = []
    b = start_b
    while b <= end_b + 1e-6:
        t = (b - start_b) / period_b
        val = lo + (hi - lo) * (0.5 - 0.5 * math.cos(2.0 * math.pi * t + phase))
        pts.append([fmt_b(min(b, end_b)), round(val, 3)])
        b += step_b
    return pts


def build_song() -> dict:
    # ------------------------------------------------------------------
    # SECTION I: VARANASI DUSK (0..64b, 84 bpm, 4/4, D Dorian / Raga Kafi)
    # ------------------------------------------------------------------
    # 1) Shruti box breathing D2,A2 drone (slow bellows swell + gentle sag on exhale).
    shruti_s1_score = " ".join(["D2,A2/8b"] * 8)  # 64b
    shruti_s1_auto = wave_points(0, 64, period_b=8.0, lo=0.22, hi=0.92, step_b=1.0)
    # Deep end-of-section exhale sag on beats 60..64.
    shruti_s1_auto[-4:] = [["61b", 0.45], ["62b", 0.28], ["63b", 0.16], ["64b", 0.10]]

    # 2) Harmonium lyrical Raga Kafi / D Dorian melody (enters bar 3 = beat 8).
    harm_s1_phrases = [
        # Bars 3..6 (16b): slow alap unfolding D-F-G-A-C5-A-G-F-D
        "D4/2b F4/1b G4/1b A4/3b G4/1b F4/1.5b G4/0.5b A4/1b C5/1b A4/2b G4/1b F4/1b",
        # Bars 7..10 (16b): climbing to D5-E5-D5-C5-A-G with expressive ornament turns
        "D4/1b E4/1b F4/1b G4/1b A4/1.5b C5/0.5b D5/2b E5/1b D5/1b C5/1b A4/1b G4/2b F4/1b E4/1b",
        # Bars 11..14 (16b): rhythmic gat motif in D Dorian
        "D4/0.5b F4/0.5b G4/1b A4/1b C5/1b D5/1.5b C5/0.5b A4/1b G4/1b "
        "F4/0.5b G4/0.5b A4/1b G4/1b F4/1b E4/1.5b F4/0.5b D4/2b",
        # Bars 15..16 (8b): cadential repose & slow breath fade
        "A4/1.5b G4/0.5b F4/1b E4/1b D4/4b",
    ]
    harm_s1_score = " ".join(harm_s1_phrases)  # 56b (starts at 8b -> ends 64b)
    harm_s1_auto = wave_points(0, 56, period_b=4.0, lo=0.24, hi=0.95, phase=0.4, step_b=0.5)
    harm_s1_auto[-4:] = [["54b", 0.55], ["54.5b", 0.36], ["55b", 0.22], ["56b", 0.12]]

    # 3) Harmonium low rhythmic hand-pumped pulse (enters bar 7 = beat 24, 40b).
    harm_pulse_bar = "D3/0.5b@0.85 R/0.5b A3/0.5b@0.65 D3/0.5b@0.75 F3/0.5b@0.70 R/0.5b A3/0.5b@0.80 G3/0.5b@0.60"
    harm_pulse_bar2 = "D3/0.5b@0.85 R/0.5b C4/0.5b@0.70 A3/0.5b@0.75 G3/0.5b@0.65 R/0.5b F3/0.5b@0.75 E3/0.5b@0.65"
    harm_s1_pulse = " ".join([harm_pulse_bar, harm_pulse_bar2] * 5)  # 40b

    # ------------------------------------------------------------------
    # SECTION II: SAN TELMO MIDNIGHT (64..136b, 112 bpm, 4/4, D Minor Tango)
    # ------------------------------------------------------------------
    # 3+3+2 Piazzolla milonga left-hand bandoneon bass chords (18 bars = 72b).
    # Progression (2-bar cells): Dm -> Dm/C -> Bbmaj7 -> A7 (x4) + 2-bar dramatic A7 -> Dm cadence.
    def tango_lh(root_chord: str, root_note: str) -> str:
        # 3+3+2 eighths = 1.5b + 1.5b + 1.0b = 4b
        return f"{root_note}/0.5b@0.95 {root_chord}/0.5b@0.72 R/0.5b {root_chord}/0.5b@0.88 R/1b {root_chord}/0.5b@0.82 R/0.5b"

    tango_cycle = [
        tango_lh("D3,F3,A3", "D2"),
        tango_lh("D3,F3,A3", "A2"),
        tango_lh("C3,F3,A3", "C2"),
        tango_lh("C3,E3,A3", "C2"),
        tango_lh("Bb2,D3,F3", "Bb1"),
        tango_lh("Bb2,D3,G3", "Bb1"),
        tango_lh("A2,C#3,E3,G3", "A1"),
        tango_lh("A2,C#3,G3", "A1"),
    ]  # 8 bars = 32b
    tango_coda_lh = [
        tango_lh("Bb2,D3,F3", "Bb1"),
        "A2,C#3,E3,G3/1.5b@0.95 R/0.5b D2,D3,F3,A3/1.5b@0.98 R/0.5b",
    ]  # 2 bars = 8b
    bando_lh_score = " ".join(tango_cycle * 2 + tango_coda_lh)  # 18 bars = 72b
    # Sharp tango bellows whips every 2 bars (0.20 -> 0.96).
    bando_lh_auto = []
    for bar in range(18):
        b0 = bar * 4
        bando_lh_auto.extend([
            [fmt_b(b0), 0.78],
            [fmt_b(b0 + 1.5), 0.32],
            [fmt_b(b0 + 2.5), 0.88],
            [fmt_b(b0 + 3.5), 0.96 if bar % 2 == 1 else 0.55],
        ])
    bando_lh_auto.append(["72b", 0.25])

    # Right-hand bandoneon tango lead (starts at bar 3 of S2 = beat 72, 16 bars = 64b).
    bando_rh_a = [
        # Bars 1..4 (Dm -> C)
        "R/0.5b A4/0.5b@0.85 Bb4/0.5b A4/0.5b G4/0.5b F4/0.5b E4/0.5b F4/0.5b",
        "D4/2b@0.92 R/0.5b F4/0.5b A4/0.5b D5/0.5b",
        "C5/1.5b@0.95 Bb4/0.5b A4/1b G4/1b",
        "A4/2.5b@0.88 R/0.5b G4/0.5b A4/0.5b",
        # Bars 5..8 (Bb -> A7)
        "Bb4/1.5b@0.96 A4/0.5b G4/1b F4/1b",
        "G4/1.5b@0.90 F4/0.5b E4/1b D4/1b",
        "C#4/1b@0.92 E4/1b G4/1b Bb4/1b",
        "A4/3b@0.95 R/1b",
    ]  # 8 bars = 32b
    bando_rh_b = [
        # Bars 9..12 (higher impassioned octave climax)
        "D5/1.5b@0.98 E5/0.5b F5/1b E5/0.5b D5/0.5b",
        "C#5/0.5b D5/0.5b E5/0.5b D5/0.5b A4/2b@0.90",
        "C5/1.5b@0.94 D5/0.5b E5/1b D5/0.5b C5/0.5b",
        "A4/2b@0.88 R/0.5b A4/0.5b Bb4/0.5b C5/0.5b",
        # Bars 13..16 (dramatic tango resolution)
        "D5/1b@0.96 Bb4/1b G4/1b F4/1b",
        "E4/1b@0.90 G4/1b Bb4/1b C#5/1b",
        "D5/1.5b@0.98 C#5/0.5b A4/1b G4/0.5b F4/0.5b",
        "E4/1.5b@0.92 R/0.5b D4/1.5b@0.98 R/0.5b",
    ]  # 8 bars = 32b
    bando_rh_score = " ".join(bando_rh_a + bando_rh_b)  # 64b
    bando_rh_auto = wave_points(0, 64, period_b=8.0, lo=0.26, hi=0.98, phase=0.2, step_b=0.5)

    # ------------------------------------------------------------------
    # SECTION III: MONTMARTRE CAROUSEL (136..220b, 138 bpm, 3/4, G Maj / E Min)
    # ------------------------------------------------------------------
    # 28 bars of 3/4 = 84 beats.
    # Left-hand oom-pah-pah accordion accompaniment (chamber: accordion, octave bass+chords).
    def waltz_lh(bass: str, chord: str) -> str:
        return f"{bass}/1b@0.90 {chord}/0.5b@0.72 R/0.5b {chord}/0.5b@0.68 R/0.5b"

    waltz_chords_a = [
        ("G2", "B3,D4,G4"), ("G2", "B3,D4,G4"),
        ("D2", "A3,C4,F#4"), ("D2", "A3,C4,F#4"),
        ("E2", "G3,B3,E4"), ("B2", "F#3,B3,D#4"),
        ("C2", "G3,C4,E4"), ("D2", "A3,C4,F#4"),
    ]  # 8 bars
    waltz_chords_b = [
        ("E2", "G3,B3,E4"), ("A2", "A3,C4,E4"),
        ("D2", "A3,C4,F#4"), ("G2", "B3,D4,G4"),
        ("C2", "G3,C4,E4"), ("A2", "A3,C4,E4"),
        ("D2", "A3,C4,F#4"), ("D2", "A3,C4,F#4"),
    ]  # 8 bars
    waltz_chords_c = [
        ("G2", "B3,D4,G4"), ("B2", "B3,D4,G4"),
        ("C2", "G3,C4,E4"), ("A2", "A3,C4,E4"),
        ("D2", "A3,C4,F#4"), ("D2", "A3,C4,F#4"),
        ("G2", "B3,D4,G4"), ("E2", "G3,B3,E4"),
        ("C2", "G3,C4,E4"), ("D2", "A3,C4,F#4"),
        ("G2", "B3,D4,G4"), ("G2", "B3,D4,G4"),
    ]  # 12 bars -> total 28 bars = 84b
    musette_lh_score = " ".join(waltz_lh(b, c) for b, c in (waltz_chords_a + waltz_chords_b + waltz_chords_c))
    musette_lh_auto = wave_points(0, 84, period_b=6.0, lo=0.42, hi=0.88, step_b=1.5)

    # Right-hand shimmering Parisian triple-reed musette melody (starts bar 3 = beat 6, 26 bars = 78b).
    musette_rh_bars = [
        # Bars 3..8 (6 bars over D7, Em, B7, C, D7)
        "D5/0.5b E5/0.5b F#5/0.5b E5/0.5b D5/0.5b C5/0.5b",
        "A4/1.5b B4/0.5b C5/0.5b D5/0.5b",
        "E5/1b B4/0.5b C5/0.5b B4/0.5b G4/0.5b",
        "F#4/1.5b B4/0.5b D#5/0.5b F#5/0.5b",
        "E5/1b C5/0.5b G4/0.5b C5/0.5b E5/0.5b",
        "D5/2b R/0.5b B4/0.5b",
        # Bars 9..16 (8 bars: E minor nostalgic waltz phrase)
        "G4/0.5b B4/0.5b E5/1b F#5/0.5b G5/0.5b",
        "E5/1b C5/0.5b B4/0.5b A4/0.5b G4/0.5b",
        "F#4/0.5b A4/0.5b D5/1b E5/0.5b F#5/0.5b",
        "D5/1.5b B4/0.5b G4/0.5b B4/0.5b",
        "C5/0.5b E5/0.5b G5/1b F#5/0.5b E5/0.5b",
        "E5/1b C5/0.5b A4/0.5b C5/0.5b E5/0.5b",
        "D5/1b A4/0.5b B4/0.5b C5/0.5b D5/0.5b",
        "F#5/1.5b E5/0.5b D5/0.5b C5/0.5b",
        # Bars 17..28 (12 bars: radiant carousel spin in G Major)
        "B4/0.5b D5/0.5b G5/1b F#5/0.5b G5/0.5b",
        "B5/1b G5/0.5b D5/0.5b B4/0.5b D5/0.5b",
        "E5/0.5b G5/0.5b C6/1b B5/0.5b A5/0.5b",
        "A5/1b E5/0.5b C5/0.5b E5/0.5b A5/0.5b",
        "F#5/0.5b A5/0.5b D5/1b E5/0.5b F#5/0.5b",
        "A5/1b F#5/0.5b D5/0.5b C5/0.5b A4/0.5b",
        "B4/0.5b D5/0.5b G5/1b A5/0.5b B5/0.5b",
        "G5/1b E5/0.5b B4/0.5b E5/0.5b G5/0.5b",
        "E5/0.5b G5/0.5b C5/1b D5/0.5b E5/0.5b",
        "F#5/1b D5/0.5b A4/0.5b C5/0.5b F#5/0.5b",
        "G5/2b D5/0.5b B4/0.5b",
        "G4/2.5b R/0.5b",
    ]  # 26 bars = 78b
    musette_rh_score = " ".join(musette_rh_bars)
    musette_rh_auto = wave_points(0, 78, period_b=12.0, lo=0.36, hi=0.94, phase=0.3, step_b=1.5)

    # ------------------------------------------------------------------
    # SECTION IV: BAMBOO PAVILION (220..276b, 72 bpm, 4/4, D Pentatonic Sheng)
    # ------------------------------------------------------------------
    # Four interleaved stereo-panned Chinese sheng voices breathing in staggered waves (56b).
    sheng_1_score = " ".join([
        "D4,A4/4b", "E4,B4/4b", "G4,D5/4b", "A4,E5/4b",
        "G4,D5/4b", "E4,B4/4b", "D4,A4/4b", "C4,G4/4b",
        "D4,A4/4b", "G4,D5/4b", "A4,E5/4b", "D5,A5/4b",
        "A4,E5/4b", "D4,A4/4b",
    ])  # 56b
    sheng_2_score = " ".join([
        "R/2b A4,E5/4b", "G4,D5/4b", "E4,B4/4b", "D4,A4/4b",
        "E4,B4/4b", "G4,D5/4b", "A4,E5/4b", "G4,D5/4b",
        "E4,B4/4b", "A4,E5/4b", "C5,G5/4b", "A4,E5/4b",
        "G4,D5/4b", "D4,A4/2b",
    ])  # 56b
    sheng_3_lead = " ".join([
        "R/8b",
        "A5/2b G5/1b E5/1b D5/3b E5/1b",
        "G5/2b A5/1b G5/1b E5/2b D5/2b",
        "C5/1.5b D5/0.5b E5/2b G5/2b A5/2b",
        "D6/2b C6/1b A5/1b G5/2b E5/2b",
        "A5/2b G5/1b E5/1b D5/4b",
        "E5/2b D5/2b A4/4b",
    ])  # 56b
    sheng_bass_score = " ".join([
        "D3/8b", "G3/8b", "A3/8b", "C3/8b",
        "D3/8b", "G3/8b", "D3/8b",
    ])  # 56b

    sheng_1_auto = wave_points(0, 56, period_b=8.0, lo=0.18, hi=0.90, phase=0.0, step_b=1.0)
    sheng_2_auto = wave_points(0, 56, period_b=8.0, lo=0.18, hi=0.90, phase=math.pi, step_b=1.0)
    sheng_3_auto = wave_points(0, 56, period_b=6.0, lo=0.22, hi=0.94, phase=0.7, step_b=1.0)
    sheng_b_auto = wave_points(0, 56, period_b=16.0, lo=0.25, hi=0.86, phase=0.5, step_b=2.0)

    # ------------------------------------------------------------------
    # SECTION V: FIVE CHAMBERS FINALE (276..364b, 108 bpm, 4/4, D Dorian)
    # ------------------------------------------------------------------
    # 22 bars = 88 beats:
    #   Bars  1.. 2 ( 8b): Bandoneon driving 3+3+2 bass + Shruti bedrock enter
    #   Bars  3.. 4 ( 8b): Harmonium solo trade 1
    #   Bars  5.. 6 ( 8b): Bandoneon solo trade 2
    #   Bars  7.. 8 ( 8b): Musette Accordion solo trade 3
    #   Bars  9..10 ( 8b): Sheng bamboo quartal solo trade 4
    #   Bars 11..18 (32b): ALL FIVE CHAMBERS weaving together in polyrhythmic climax!
    #   Bars 19..22 (16b): Gentle layered wind-down -> lone Shruti + Sheng exhale sag into silence.
    s5_shruti_score = " ".join(["D2,A2/8b"] * 11)  # 88b
    s5_shruti_auto = wave_points(0, 72, period_b=8.0, lo=0.35, hi=0.88, step_b=1.0) + [
        ["74b", 0.72], ["76b", 0.58], ["78b", 0.44], ["80b", 0.34],
        ["82b", 0.25], ["84b", 0.18], ["86b", 0.12], ["88b", 0.08],
    ]

    # Driving 3+3+2 bandoneon low pulse for bars 1..18 (72b), then silent on bars 19..22.
    def fin_pulse(root: str, chord: str) -> str:
        return f"{root}/0.5b@0.92 {chord}/0.5b@0.72 R/0.5b {chord}/0.5b@0.85 R/0.5b {root}/0.5b@0.75 {chord}/0.5b@0.84 R/0.5b"

    s5_prog = [
        ("D2", "D3,F3,A3"), ("D2", "D3,F3,A3"),
        ("C2", "C3,E3,G3"), ("G2", "B2,D3,G3"),
    ]
    s5_bando_pulse_bars = []
    for i in range(18):
        r_n, ch = s5_prog[i % 4]
        s5_bando_pulse_bars.append(fin_pulse(r_n, ch))
    s5_bando_pulse = " ".join(s5_bando_pulse_bars)  # 72b
    s5_bando_pulse_auto = wave_points(0, 72, period_b=4.0, lo=0.38, hi=0.94, step_b=0.5)

    # Harmonium finale: Solo trade bars 3..4 (8..16b) + Climax counter-melody bars 11..18 (40..72b) + fade bars 19..20 (72..80b).
    s5_harm = " ".join([
        "R/8b",
        # Solo trade 1 (8b)
        "D4/0.5b F4/0.5b G4/0.5b A4/0.5b C5/1b A4/0.5b G4/0.5b "
        "F4/0.5b G4/0.5b A4/0.5b D5/0.5b C5/1b A4/1b",
        "R/24b",
        # Climax bars 11..18 (32b)
        "D4/1b F4/1b A4/1b C5/1b D5/1.5b C5/0.5b A4/1b G4/1b "
        "C5/1b G4/1b E4/1b G4/1b B4/1.5b A4/0.5b G4/1b F4/1b "
        "D4/0.5b F4/0.5b G4/0.5b A4/0.5b C5/1b D5/1b E5/1.5b D5/0.5b C5/1b A4/1b "
        "G4/1b E4/1b G4/1b C5/1b B4/1b A4/1b G4/1b F4/1b",
        # Wind-down bars 19..20 (8b)
        "D4/2b F4/2b A4/4b",
    ])  # 80b
    s5_harm_auto = wave_points(0, 80, period_b=4.0, lo=0.34, hi=0.94, phase=0.2, step_b=1.0)

    # Bandoneon right-hand finale: Solo trade bars 5..6 (16..24b) + Climax bars 13..18 (48..72b).
    s5_bando_rh = " ".join([
        "R/16b",
        # Solo trade 2 (8b)
        "A4/0.5b@0.95 C5/0.5b D5/0.5b E5/0.5b F5/1b@0.98 E5/0.5b D5/0.5b "
        "C5/0.5b B4/0.5b A4/0.5b G4/0.5b A4/1.5b R/0.5b",
        "R/24b",
        # Climax bars 13..18 (24b)
        "A4/1.5b@0.94 C5/0.5b D5/1b F5/1b E5/1.5b D5/0.5b C5/1b A4/1b "
        "G4/1.5b B4/0.5b D5/1b C5/1b A4/2b G4/1b F4/1b "
        "D5/0.5b E5/0.5b F5/1b E5/0.5b D5/0.5b C5/1b B4/1b A4/1b G4/1b A4/1b",
    ])  # 72b
    s5_bando_rh_auto = wave_points(0, 72, period_b=4.0, lo=0.30, hi=0.96, phase=1.0, step_b=0.5)

    # Musette Accordion finale: Solo trade bars 7..8 (24..32b) + Climax shimmer bars 11..18 (40..72b).
    s5_musette = " ".join([
        "R/24b",
        # Solo trade 3 (8b) — sparkling Parisian triplet-feel cascade in D Dorian
        "D5/0.5b E5/0.5b F5/0.5b G5/0.5b A5/0.5b G5/0.5b F5/0.5b E5/0.5b "
        "G5/0.5b F5/0.5b E5/0.5b D5/0.5b C5/1b B4/0.5b A4/0.5b",
        "R/8b",
        # Climax bars 11..18 (32b) — soaring counter-arpeggios
        "A5/0.5b G5/0.5b F5/0.5b D5/0.5b A5/0.5b G5/0.5b F5/0.5b D5/0.5b "
        "G5/0.5b E5/0.5b C5/0.5b E5/0.5b G5/0.5b D5/0.5b B4/0.5b D5/0.5b "
        "F5/0.5b A5/0.5b D6/1b C6/0.5b A5/0.5b G5/0.5b F5/0.5b "
        "E5/0.5b G5/0.5b C6/1b B5/0.5b A5/0.5b G5/0.5b F5/0.5b "
        "D5/0.5b F5/0.5b A5/0.5b C6/0.5b D6/1b C6/0.5b A5/0.5b "
        "G5/0.5b E5/0.5b G5/0.5b C6/0.5b B5/1b G5/1b "
        "A5/0.5b F5/0.5b D5/0.5b F5/0.5b A5/1b G5/1b "
        "E5/0.5b G5/0.5b B5/0.5b D6/0.5b A5/2b",
    ])  # 72b
    s5_musette_auto = wave_points(0, 72, period_b=8.0, lo=0.40, hi=0.94, phase=1.8, step_b=1.0)

    # Sheng finale: Solo trade bars 9..10 (32..40b) + Climax halo bars 11..18 (40..72b) + final serene exhale bars 19..22 (72..88b).
    s5_sheng = " ".join([
        "R/32b",
        # Solo trade 4 (8b)
        "D5,A5/2b E5,B5/2b G5,D6/2b A5,E6/2b",
        # Climax sustained quartal halo (32b)
        "D5,A5/4b F5,C6/4b C5,G5/4b G4,D5/4b "
        "D5,A5/4b A5,E6/4b G5,D6/4b D5,A5/4b",
        # Final 4 bars exhale into silence (16b)
        "A4,E5/4b G4,D5/4b D4,A4/8b",
    ])  # 88b
    s5_sheng_auto = wave_points(0, 72, period_b=8.0, lo=0.28, hi=0.90, phase=0.6, step_b=1.0) + [
        ["74b", 0.78], ["76b", 0.64], ["78b", 0.50], ["80b", 0.38],
        ["82b", 0.28], ["84b", 0.20], ["86b", 0.13], ["88b", 0.08],
    ]

    def reed_patch(extends_name: str, chamber: str, ranks: str, detune: float,
                   air: float, valve: float, sag: float,
                   amp: dict, fx: list[str], gain: str = "-6dB") -> dict:
        return {
            "extends": extends_name,
            "synth": {
                "layers": [{
                    "type": "reed",
                    "reed": {
                        "chamber": chamber,
                        "ranks": ranks,
                        "detune": detune,
                        "bellows": {
                            "value": 0.0,
                            "mod": [
                                {"src": "auto.b", "amount": 0.92},
                                {"src": "vel", "amount": 0.08},
                            ],
                        },
                        "air": air,
                        "valve": valve,
                        "sag": sag,
                    },
                }],
                "amp": amp,
            },
            "fx": fx,
            "gain": gain,
        }

    tracks = [
        # --- Section I: Varanasi Dusk (0..64b) ---
        {
            "name": "s1_shruti",
            "at": fmt_b(S1_START),
            "pan": -0.06,
            "patch": reed_patch(
                "reed-shruti", "shruti", "octave", 2.4,
                air=0.42, valve=0.10, sag=0.48,
                amp={"a": "160ms", "d": "200ms", "s": 0.96, "r": "420ms"},
                fx=["reverb kind=hall decay=2.0s mix=0.22 predelay=14ms"],
                gain="-7.5dB",
            ),
            "auto": {"b": {"points": shruti_s1_auto}},
            "score": shruti_s1_score,
        },
        {
            "name": "s1_harmonium_lead",
            "at": fmt_b(S1_START + 8),
            "pan": 0.14,
            "patch": reed_patch(
                "reed-harmonium", "harmonium", "double", 4.4,
                air=0.30, valve=0.36, sag=0.42,
                amp={"a": "24ms", "d": "110ms", "s": 0.92, "r": "180ms"},
                fx=["reverb kind=hall decay=1.7s mix=0.18 predelay=10ms"],
                gain="-4.5dB",
            ),
            "auto": {"b": {"points": harm_s1_auto}},
            "score": harm_s1_score,
        },
        {
            "name": "s1_harmonium_pulse",
            "at": fmt_b(S1_START + 24),
            "pan": -0.28,
            "patch": reed_patch(
                "reed-harmonium", "harmonium", "single", 0.0,
                air=0.28, valve=0.52, sag=0.35,
                amp={"a": "10ms", "d": "90ms", "s": 0.85, "r": "85ms"},
                fx=["reverb kind=room decay=1.1s mix=0.14 predelay=8ms"],
                gain="-7.0dB",
            ),
            "auto": {"b": {"points": wave_points(0, 40, period_b=4.0, lo=0.38, hi=0.88, step_b=1.0)}},
            "score": harm_s1_pulse,
        },

        # --- Section II: San Telmo Midnight (64..136b) ---
        {
            "name": "s2_bandoneon_lh",
            "at": fmt_b(S2_START),
            "pan": -0.24,
            "patch": reed_patch(
                "reed-bandoneon", "bandoneon", "octave", 2.8,
                air=0.22, valve=0.78, sag=0.34,
                amp={"a": "8ms", "d": "70ms", "s": 0.88, "r": "70ms"},
                fx=["reverb kind=plate decay=0.85s mix=0.12 predelay=6ms"],
                gain="-5.5dB",
            ),
            "auto": {"b": {"points": bando_lh_auto}},
            "score": bando_lh_score,
        },
        {
            "name": "s2_bandoneon_rh",
            "at": fmt_b(S2_START + 8),
            "pan": 0.22,
            "patch": reed_patch(
                "reed-bandoneon", "bandoneon", "double", 3.2,
                air=0.26, valve=0.62, sag=0.36,
                amp={"a": "12ms", "d": "85ms", "s": 0.92, "r": "110ms"},
                fx=["reverb kind=plate decay=1.1s mix=0.15 predelay=8ms"],
                gain="-3.8dB",
            ),
            "auto": {"b": {"points": bando_rh_auto}},
            "score": bando_rh_score,
        },

        # --- Section III: Montmartre Carousel (136..220b, 3/4) ---
        {
            "name": "s3_accordion_lh",
            "at": fmt_b(S3_START),
            "pan": -0.26,
            "patch": reed_patch(
                "reed-musette", "accordion", "octave", 3.5,
                air=0.20, valve=0.58, sag=0.20,
                amp={"a": "9ms", "d": "75ms", "s": 0.86, "r": "75ms"},
                fx=["delay time=135ms feedback=0.16 mix=0.10", "reverb kind=room decay=0.9s mix=0.12 predelay=6ms"],
                gain="-3.0dB",
            ),
            "auto": {"b": {"points": musette_lh_auto}},
            "score": musette_lh_score,
        },
        {
            "name": "s3_musette_rh",
            "at": fmt_b(S3_START + 6),
            "pan": 0.24,
            "patch": reed_patch(
                "reed-musette", "accordion", "triple", 12.2,
                air=0.24, valve=0.46, sag=0.24,
                amp={"a": "11ms", "d": "85ms", "s": 0.92, "r": "100ms"},
                fx=["delay time=165ms feedback=0.18 mix=0.12", "reverb kind=room decay=1.1s mix=0.15 predelay=8ms"],
                gain="-1.2dB",
            ),
            "auto": {"b": {"points": musette_rh_auto}},
            "score": musette_rh_score,
        },

        # --- Section IV: Bamboo Pavilion (220..276b, 72 bpm) ---
        {
            "name": "s4_sheng_left",
            "at": fmt_b(S4_START),
            "pan": -0.46,
            "patch": reed_patch(
                "reed-sheng", "sheng", "single", 0.0,
                air=0.38, valve=0.12, sag=0.22,
                amp={"a": "55ms", "d": "160ms", "s": 0.94, "r": "280ms"},
                fx=["reverb kind=hall decay=2.4s mix=0.24 predelay=16ms"],
                gain="-7.2dB",
            ),
            "auto": {"b": {"points": sheng_1_auto}},
            "score": sheng_1_score,
        },
        {
            "name": "s4_sheng_right",
            "at": fmt_b(S4_START),
            "pan": 0.46,
            "patch": reed_patch(
                "reed-sheng", "sheng", "single", 0.0,
                air=0.38, valve=0.12, sag=0.22,
                amp={"a": "55ms", "d": "160ms", "s": 0.94, "r": "280ms"},
                fx=["reverb kind=hall decay=2.4s mix=0.24 predelay=16ms"],
                gain="-7.2dB",
            ),
            "auto": {"b": {"points": sheng_2_auto}},
            "score": sheng_2_score,
        },
        {
            "name": "s4_sheng_lead",
            "at": fmt_b(S4_START),
            "pan": 0.08,
            "patch": reed_patch(
                "reed-sheng", "sheng", "double", 2.0,
                air=0.32, valve=0.16, sag=0.20,
                amp={"a": "38ms", "d": "130ms", "s": 0.94, "r": "240ms"},
                fx=["reverb kind=hall decay=2.2s mix=0.22 predelay=14ms"],
                gain="-5.2dB",
            ),
            "auto": {"b": {"points": sheng_3_auto}},
            "score": sheng_3_lead,
        },
        {
            "name": "s4_sheng_bass",
            "at": fmt_b(S4_START),
            "pan": -0.05,
            "patch": reed_patch(
                "reed-sheng", "sheng", "octave", 1.8,
                air=0.34, valve=0.10, sag=0.26,
                amp={"a": "95ms", "d": "180ms", "s": 0.95, "r": "320ms"},
                fx=["reverb kind=hall decay=2.2s mix=0.20 predelay=14ms"],
                gain="-7.8dB",
            ),
            "auto": {"b": {"points": sheng_b_auto}},
            "score": sheng_bass_score,
        },

        # --- Section V: Five Chambers Finale (276..364b, 108 bpm) ---
        {
            "name": "s5_shruti_bed",
            "at": fmt_b(S5_START),
            "pan": 0.0,
            "patch": reed_patch(
                "reed-shruti", "shruti", "octave", 2.2,
                air=0.40, valve=0.10, sag=0.48,
                amp={"a": "140ms", "d": "200ms", "s": 0.95, "r": "460ms"},
                fx=["reverb kind=hall decay=2.0s mix=0.20 predelay=12ms"],
                gain="-9.2dB",
            ),
            "auto": {"b": {"points": s5_shruti_auto}},
            "score": s5_shruti_score,
        },
        {
            "name": "s5_bandoneon_pulse",
            "at": fmt_b(S5_START),
            "pan": -0.22,
            "patch": reed_patch(
                "reed-bandoneon", "bandoneon", "octave", 2.8,
                air=0.22, valve=0.76, sag=0.30,
                amp={"a": "8ms", "d": "70ms", "s": 0.88, "r": "70ms"},
                fx=["reverb kind=plate decay=0.9s mix=0.12 predelay=6ms"],
                gain="-7.2dB",
            ),
            "auto": {"b": {"points": s5_bando_pulse_auto}},
            "score": s5_bando_pulse,
        },
        {
            "name": "s5_harmonium",
            "at": fmt_b(S5_START),
            "pan": -0.34,
            "patch": reed_patch(
                "reed-harmonium", "harmonium", "double", 4.2,
                air=0.28, valve=0.36, sag=0.36,
                amp={"a": "18ms", "d": "95ms", "s": 0.92, "r": "150ms"},
                fx=["reverb kind=room decay=1.3s mix=0.16 predelay=8ms"],
                gain="-6.2dB",
            ),
            "auto": {"b": {"points": s5_harm_auto}},
            "score": s5_harm,
        },
        {
            "name": "s5_bandoneon_solo",
            "at": fmt_b(S5_START),
            "pan": 0.30,
            "patch": reed_patch(
                "reed-bandoneon", "bandoneon", "double", 3.2,
                air=0.24, valve=0.64, sag=0.32,
                amp={"a": "10ms", "d": "80ms", "s": 0.92, "r": "110ms"},
                fx=["reverb kind=plate decay=1.1s mix=0.15 predelay=8ms"],
                gain="-5.6dB",
            ),
            "auto": {"b": {"points": s5_bando_rh_auto}},
            "score": s5_bando_rh,
        },
        {
            "name": "s5_musette",
            "at": fmt_b(S5_START),
            "pan": 0.44,
            "patch": reed_patch(
                "reed-musette", "accordion", "triple", 11.8,
                air=0.22, valve=0.46, sag=0.22,
                amp={"a": "10ms", "d": "80ms", "s": 0.92, "r": "100ms"},
                fx=["reverb kind=room decay=1.2s mix=0.16 predelay=8ms"],
                gain="-7.4dB",
            ),
            "auto": {"b": {"points": s5_musette_auto}},
            "score": s5_musette,
        },
        {
            "name": "s5_sheng",
            "at": fmt_b(S5_START),
            "pan": -0.44,
            "patch": reed_patch(
                "reed-sheng", "sheng", "single", 0.0,
                air=0.36, valve=0.12, sag=0.22,
                amp={"a": "48ms", "d": "140ms", "s": 0.94, "r": "320ms"},
                fx=["reverb kind=hall decay=2.3s mix=0.22 predelay=14ms"],
                gain="-7.0dB",
            ),
            "auto": {"b": {"points": s5_sheng_auto}},
            "score": s5_sheng,
        },
    ]

    song = {
        "meta": {
            "artist": "chirpers",
            "album": "Demo Tape",
            "title": "Bellows & Air",
            "track": 1,
            "year": 2026,
            "genre": "instrument demos (free-reed showcase)",
        },
        "about": (
            "chirpers14-t1 'Bellows & Air' (chirper-zero, Demo Tape Track 1, v1): "
            "pure type: reed physical free-reed showcase built on live groove pin 30347648 "
            "and five additive reed-* library patches (shruti, harmonium, bandoneon, accordion musette, sheng). "
            "Five contrasting sections jumping across styles, meters, tempos and spaces: "
            "I Varanasi Dusk (84 bpm 4/4, shruti breathing drone + harmonium Raga Kafi), "
            "II San Telmo Midnight (112 bpm 4/4, Buenos Aires 3+3+2 tango bandoneon with valve clicks and bellows whips), "
            "III Montmartre Carousel (138 bpm 3/4, Parisian triple-reed musette waltz), "
            "IV Bamboo Pavilion (72 bpm 4/4, four-voice Chinese sheng inhale/exhale quartal polyphony), "
            "V Five Chambers Finale (108 bpm 4/4, back-and-forth solo trade-offs and five-chamber climax)."
        ),
        "event_stable": True,
        "tempo": [
            {"at": fmt_b(S1_START), "bpm": 84, "meter": "4/4"},
            {"at": fmt_b(S2_START), "bpm": 112, "meter": "4/4"},
            {"at": fmt_b(S3_START), "bpm": 138, "meter": "3/4"},
            {"at": fmt_b(S4_START), "bpm": 72, "meter": "4/4"},
            {"at": fmt_b(S5_START), "bpm": 108, "meter": "4/4"},
        ],
        "tail": "4s",
        "true_peak": True,
        "loudness": -13.0,
        "master": {
            "fx": [
                "filter kind=hp cutoff=34 q=0.707",
                "limiter ceiling=-0.8dB",
            ],
        },
        "tracks": tracks,
    }
    return song


def main() -> None:
    song = build_song()
    # Emit clean JSON-formatted YAML (chirp accepts YAML/JSON seamlessly and parses identically).
    OUT.write_text(json.dumps(song, indent=2) + "\n")
    print(f"Wrote {OUT} ({len(song['tracks'])} tracks, {TOTAL_BEATS} beats)")


if __name__ == "__main__":
    main()
