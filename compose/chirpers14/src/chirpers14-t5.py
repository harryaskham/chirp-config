#!/usr/bin/env python3
"""Generator for chirpers14-t5 v2 (live z100 pin ce5ea7ae):
G Major / E Harmonic Minor / Ab Lydian Motorik Analog Polysynths,
Solo Concert Strings, Physical Oil-Can Echoes & Acoustic Amp Feedback.

Keeps chirpers14-t5's 6-movement Motorik-Carnival 380-beat form (132 bpm 4/4 ->
108 bpm 9/8 -> 148 bpm 4/4 -> 84 bpm 3/4 hushed Ab Lydian valley -> 132 bpm 4/4
reprise -> 108 bpm 9/8 finale; ~195.3 s) while showcasing ALL 4 newly live z100
engines (all 20 modes):
- oilcan (x5 via 5 new libguard-clean oilcan-*.yaml patches): telray, cooper, wire, tube, mercury
- polysynth (x5): jupiter8, memorymoog, polysix, chroma, matrix12
- solostrings (x5): strad, viola, cello, spiccato, collegno
- freqout (x5): natural, sub, fifth, second, bossdf2
"""

from __future__ import annotations

from fractions import Fraction
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
DEFAULT_OUT = ROOT / "songs" / "chirpers14-t5.yaml"


def fmt_dur(f: Fraction) -> str:
    if f.denominator == 1:
        return f"{f.numerator}b"
    val = f.numerator / f.denominator
    s = f"{val:.6f}".rstrip("0").rstrip(".")
    return f"{s}b"


def q16(x) -> Fraction:
    if isinstance(x, Fraction):
        return x
    return Fraction(round(float(x) * 16), 16)


class Lane:
    def __init__(self) -> None:
        self.pos = Fraction(0)
        self.toks: list[str] = []

    def seek(self, target) -> None:
        t = q16(target)
        if t < self.pos:
            raise ValueError(f"backward seek {t} < {self.pos}")
        if t > self.pos:
            self.toks.append(f"R/{fmt_dur(t - self.pos)}")
            self.pos = t

    def note(self, pitch: str, dur, vel: float | None = None) -> None:
        d = q16(dur)
        if d <= 0:
            raise ValueError(f"non-positive dur {d}")
        v = f"@{vel:.2f}" if vel is not None else ""
        self.toks.append(f"{pitch}/{fmt_dur(d)}{v}")
        self.pos += d

    def rest(self, dur) -> None:
        d = q16(dur)
        if d > 0:
            self.toks.append(f"R/{fmt_dur(d)}")
            self.pos += d

    def chord(self, pitches: list[str], dur, vel: float | None = None) -> None:
        d = q16(dur)
        v = f"@{vel:.2f}" if vel is not None else ""
        body = ",".join(pitches)
        self.toks.append(f"{body}/{fmt_dur(d)}{v}")
        self.pos += d

    def score(self, end_beat) -> str:
        self.seek(end_beat)
        return " ".join(self.toks)


def pts_list(pairs: list[tuple[float, float]]) -> list[list]:
    return [[f"{b:g}b", round(float(v), 3)] for b, v in pairs]


def build_song() -> dict:
    # Exact arithmetic form (380 beats total, ~195.38 s):
    # S1: 0..64b    (16 bars 4/4 @ 132 bpm) G Major Motorik Jupiter-8 / Spiccato / Tel-Ray Ignition
    # S2: 64..136b  (16 bars 9/8 [4.5b/bar] @ 108 bpm) E Harmonic Minor Stradivarius / Memorymoog / Wire Echo
    # S3: 136..200b (16 bars 4/4 @ 148 bpm) G Mixolydian Chroma / Boss DF-2 / Cooper Time Cube / Col Legno
    # S4: 200..248b (16 bars 3/4 @ 84 bpm)  Ab Lydian Hushed Goffriller Cello / Viola / Tube / Mercury Sanctuary
    # S5: 248..320b (18 bars 4/4 @ 132 bpm) G Major Motorik Full Polysynth & Solo Strings Reprise
    # S6: 320..380b (12 bars 9/8 + 6b cadence/silent tail @ 108 bpm) G Major Finale & Clean Decay
    S1, S2, S3, S4, S5, S6, END = 0, 64, 136, 200, 248, 320, 380

    # --- 1. Jupiter-8 Motorik Theme + Natural FreqOut (S1, S5, S6) ---
    l_jup8 = Lane()
    g_theme_a = [
        ("G4", 0.5, 0.84), ("B4", 0.5, 0.78), ("D5", 1.0, 0.88), ("E5", 0.5, 0.82), ("F#5", 0.5, 0.86), ("G5", 1.0, 0.90),
        ("D5", 0.5, 0.80), ("B4", 0.5, 0.76), ("C5", 1.0, 0.84), ("A4", 0.5, 0.78), ("B4", 0.5, 0.82), ("G4", 1.0, 0.86),
    ]
    g_theme_b = [
        ("A4", 0.5, 0.82), ("C5", 0.5, 0.80), ("E5", 1.0, 0.88), ("D5", 0.5, 0.84), ("C5", 0.5, 0.78), ("B4", 1.0, 0.86),
        ("D5", 0.5, 0.84), ("F#5", 0.5, 0.88), ("E5", 0.5, 0.82), ("D5", 0.5, 0.80), ("B4", 1.0, 0.84), ("G4", 1.0, 0.80),
    ]
    for rep in range(4):
        seq = g_theme_a if rep % 2 == 0 else g_theme_b
        l_jup8.seek(S1 + rep * 16)
        for p, d, v in seq:
            l_jup8.note(p, d, min(0.94, v * (0.86 + 0.04 * rep)))
    for rep in range(4):
        seq = g_theme_a if rep % 2 == 0 else g_theme_b
        l_jup8.seek(S5 + rep * 16)
        for p, d, v in seq:
            l_jup8.note(p, d, min(0.94, v * (0.92 + 0.02 * rep)))
    l_jup8.seek(S6 + 27)
    for p, d, v in [("G4", 1.0, 0.82), ("B4", 0.5, 0.80), ("D5", 1.0, 0.86), ("F#5", 1.0, 0.84), ("G5", 1.0, 0.88)]:
        l_jup8.note(p, d, v)
    l_jup8.seek(S6 + 45)
    l_jup8.chord(["G4", "B4", "D5"], 3.5, 0.68)

    # --- 2. Oilcan-Telray (Polysix BBD + 1960 Tel-Ray Oil-Can Echo): S1, S5 & S6 ---
    l_telray = Lane()
    g_chords = [
        ["G3", "B3", "D4", "F#4"], ["C3", "E3", "G3", "D4"],
        ["D3", "F#3", "A3", "E4"], ["E3", "G3", "B3", "D4"],
    ]
    for bar in range(16):
        l_telray.seek(S1 + bar * 4)
        ch = g_chords[(bar // 2) % 4]
        l_telray.chord(ch, 1.5, 0.72)
        l_telray.seek(S1 + bar * 4 + 2.0)
        l_telray.chord(ch, 1.5, 0.66)
    for bar in range(18):
        l_telray.seek(S5 + bar * 4)
        ch = g_chords[(bar // 2) % 4]
        l_telray.chord(ch, 1.5, 0.76)
        l_telray.seek(S5 + bar * 4 + 2.0)
        l_telray.chord(ch, 1.5, 0.70)
    for bar in range(8):
        l_telray.seek(S6 + Fraction(9, 2) * bar)
        l_telray.chord(g_chords[(bar // 2) % 4], 2.5, 0.72 if bar < 6 else 0.58)

    # --- 3. Spiccato Solo Violin Motorik Ostinato: S1, S3 & S5 ---
    l_spic = Lane()
    spic_g = ["G4", "D5", "B4", "G4", "E5", "D5", "B4", "A4"]
    for bar in range(12):
        b0 = S1 + 16 + bar * 4
        l_spic.seek(b0)
        for k in range(8):
            l_spic.note(spic_g[(k + bar) % 8], 0.42, 0.76 if k % 3 == 0 else 0.54)
            l_spic.rest(0.08)
    for bar in range(18):
        b0 = S5 + bar * 4
        l_spic.seek(b0)
        for k in range(8):
            l_spic.note(spic_g[(k + bar) % 8], 0.42, 0.80 if k % 3 == 0 else 0.56)
            l_spic.rest(0.08)

    # --- 4. Memorymoog Plus 3-VCO Monster Bass (all driving sections: S1, S2, S3, S5, S6) ---
    l_mmoog = Lane()
    for bar in range(16):
        b0 = S1 + bar * 4
        r = ["G1", "G1", "C2", "C2", "D2", "D2", "E1", "E1"][bar % 8]
        l_mmoog.seek(b0)
        for k in range(8):
            l_mmoog.note(r, 0.42, 0.86 if k % 2 == 0 else 0.68)
            l_mmoog.rest(0.08)
    # S2 9/8 E Harmonic Minor aksak bass
    for bar in range(16):
        b0 = S2 + Fraction(9, 2) * bar
        r = ["E1", "E1", "C2", "B1"][(bar // 2) % 4]
        l_mmoog.seek(b0)
        l_mmoog.note(r, 1.0, 0.88)
        l_mmoog.note(r, 1.0, 0.80)
        l_mmoog.note(r, 1.0, 0.84)
        l_mmoog.note(r, 1.4, 0.86)
    # S3 148 bpm G Mixolydian driving 8th-note bass
    for bar in range(16):
        b0 = S3 + bar * 4
        r = ["G1", "F1", "C2", "D2"][(bar // 4) % 4]
        l_mmoog.seek(b0)
        for k in range(8):
            l_mmoog.note(r, 0.44, 0.88 if k in (0, 3, 6) else 0.72)
            l_mmoog.rest(0.06)
    # S5 reprise
    for bar in range(18):
        b0 = S5 + bar * 4
        r = ["G1", "G1", "C2", "C2", "D2", "D2", "E1", "E1"][bar % 8]
        l_mmoog.seek(b0)
        for k in range(8):
            l_mmoog.note(r, 0.42, 0.88 if k % 2 == 0 else 0.70)
            l_mmoog.rest(0.08)
    # S6 Finale: bars 0..5 echo S2 E-minor 9/8 Balkan return, bars 6..10 pivot home to G major before 370b!
    for bar in range(6):
        b0 = S6 + Fraction(9, 2) * bar
        r = ["E1", "E1", "C2", "B1"][(bar // 2) % 4]
        l_mmoog.seek(b0)
        l_mmoog.note(r, 1.0, 0.86)
        l_mmoog.note(r, 1.0, 0.78)
        l_mmoog.note(r, 1.0, 0.82)
        l_mmoog.note(r, 1.4, 0.84)
    for bar in range(6, 11):
        b0 = S6 + Fraction(9, 2) * bar
        r = ["G1", "C2", "D2", "G1"][bar % 4]
        l_mmoog.seek(b0)
        l_mmoog.note(r, 2.0, 0.82 if bar < 9 else 0.64)
        l_mmoog.note(r, 2.2, 0.74 if bar < 9 else 0.48)

    # --- 5. Stradivarius Solo Violin + Fifth FreqOut (+19 st): S2 E Harmonic Minor Balkan & S5/S6 ---
    l_strad = Lane()
    balkan_a = [
        ("E4", 1.0, 0.84), ("F#4", 0.5, 0.78), ("G4", 0.5, 0.82), ("B4", 1.0, 0.88), ("C5", 0.5, 0.84), ("D#5", 1.0, 0.90),
        ("E5", 1.0, 0.92), ("D#5", 0.5, 0.84), ("C5", 0.5, 0.82), ("B4", 1.0, 0.86), ("A4", 0.5, 0.80), ("G4", 1.0, 0.84),
    ]
    balkan_b = [
        ("G4", 1.0, 0.82), ("A4", 0.5, 0.80), ("B4", 0.5, 0.86), ("C5", 1.0, 0.88), ("B4", 0.5, 0.84), ("A4", 1.0, 0.82),
        ("G4", 1.0, 0.80), ("F#4", 0.5, 0.78), ("D#4", 0.5, 0.82), ("E4", 2.5, 0.86),
    ]
    for rep in range(8):
        l_strad.seek(S2 + Fraction(9, 2) * (rep * 2))
        seq = balkan_a if rep % 2 == 0 else balkan_b
        for p, d, v in seq:
            l_strad.note(p, d, v)
    l_strad.seek(S5 + 32)
    for rep in range(2):
        for p, d, v in [
            ("G5", 1.5, 0.84), ("F#5", 0.5, 0.80), ("E5", 1.0, 0.84), ("D5", 1.0, 0.82),
            ("B4", 1.5, 0.80), ("C5", 0.5, 0.78), ("D5", 2.0, 0.86),
            ("E5", 1.5, 0.86), ("D5", 0.5, 0.82), ("C5", 1.0, 0.80), ("B4", 1.0, 0.78),
            ("A4", 1.5, 0.78), ("B4", 0.5, 0.80), ("G4", 2.0, 0.84),
        ]:
            l_strad.note(p, d, v)
    for rep in range(2):
        l_strad.seek(S6 + Fraction(9, 2) * (rep * 4))
        for p, d, v in balkan_a:
            l_strad.note(p, d, v * 0.82)

    # --- 6. Oilcan-Wire (Alto Viola + 1949 Stainless Steel-Wire Echo): S2 & S4 ---
    l_wire = Lane()
    for bar in range(16):
        b0 = S2 + Fraction(9, 2) * bar
        ch = [["E3", "G3", "B3"], ["C3", "E3", "A3"], ["B2", "D#3", "F#3"], ["E3", "B3", "D#4"]][(bar // 2) % 4]
        l_wire.seek(b0)
        l_wire.chord(ch, 2.0, 0.70)
        l_wire.seek(b0 + 3.0)
        l_wire.chord(ch, 1.3, 0.64)
    # S4 hushed Ab Lydian alto viola singing melody (sparse, airy valley for deep density_cv contrast)
    s4_viola = [
        ("Eb4", 3.0, 0.34), ("C4", 3.0, 0.32), ("Bb3", 3.0, 0.30), ("C4", 3.0, 0.34),
        ("F4", 3.0, 0.36), ("D4", 3.0, 0.32), ("Bb3", 3.0, 0.30), ("D4", 3.0, 0.34),
    ]
    l_wire.seek(S4 + 12)
    for p, d, v in s4_viola:
        l_wire.note(p, d, v)
    # Echo S2 wire viola chords in S6 bars 0..5 for crisp S2<->S6 recurrence!
    for bar in range(6):
        b0 = S6 + Fraction(9, 2) * bar
        ch = [["E3", "G3", "B3"], ["C3", "E3", "A3"], ["B2", "D#3", "F#3"], ["E3", "B3", "D#4"]][(bar // 2) % 4]
        l_wire.seek(b0)
        l_wire.chord(ch, 2.0, 0.68)
        l_wire.seek(b0 + 3.0)
        l_wire.chord(ch, 1.3, 0.62)

    # --- 7. Oilcan-Cooper (Rhodes Chroma Brass + 1971 UREI Cooper Time Cube + Boss DF-2 FreqOut): S3 ---
    l_cooper = Lane()
    s3_riffs = [
        [("G3", 0.5), ("G4", 0.5), ("F4", 0.5), ("D4", 0.5), ("C4", 1.0), ("B3", 1.0)],
        [("F3", 0.5), ("F4", 0.5), ("D4", 0.5), ("C4", 0.5), ("G4", 1.0), ("F4", 1.0)],
        [("C4", 0.5), ("E4", 0.5), ("G4", 0.5), ("F4", 0.5), ("D4", 1.0), ("C4", 1.0)],
        [("D4", 0.5), ("F#4", 0.5), ("A4", 0.5), ("G4", 0.5), ("F4", 1.0), ("D4", 1.0)],
    ]
    for bar in range(16):
        l_cooper.seek(S3 + bar * 4)
        for p, d in s3_riffs[(bar // 2) % 4]:
            l_cooper.note(p, d * 0.88, 0.80)
            l_cooper.rest(d * 0.12)

    # --- 8. Col Legno Wood-Stick String Percussion: S2 accents & S3 driving syncopation ---
    l_collegno = Lane()
    for bar in range(16):
        b0 = S3 + bar * 4
        l_collegno.seek(b0)
        for k in range(8):
            p = ["G4", "D5", "F4", "C5", "G4", "B4", "F4", "D5"][(k + bar) % 8]
            l_collegno.note(p, 0.35, 0.80 if k in (0, 3, 6) else 0.58)
            l_collegno.rest(0.15)
    for bar in range(8):
        b0 = S6 + Fraction(9, 2) * bar
        l_collegno.seek(b0)
        for off, p in [(0, "G4"), (1.5, "D5"), (3.0, "B4")]:
            l_collegno.seek(b0 + Fraction(off).limit_denominator(4))
            l_collegno.note(p, 0.35, 0.72)

    # --- 9. Oilcan-Tube (1700 Goffriller Solo Cello + 1956 Coiled Acoustic-Pipe + Sub FreqOut): S4 Sanctuary & S6 Coda ---
    l_tube = Lane()
    ab_bass = ["Ab2", "Bb2", "G2", "C3", "Db2", "Eb2", "F2", "G2"]
    for bar in range(16):
        if bar % 2 == 0:
            l_tube.seek(S4 + bar * 3)
            l_tube.note(ab_bass[(bar // 2) % 8], 5.4, 0.36)
    l_tube.seek(S6 + 36)
    l_tube.note("G2", 4.5, 0.62)
    l_tube.note("D2", 4.5, 0.56)
    l_tube.note("G2", 4.0, 0.48)

    # --- 10. Oilcan-Mercury (Oberheim Matrix-12 + 1951 Ultrasonic Mercury Echo + Second FreqOut +28 st): S3, S4 & S6 ---
    l_mercury = Lane()
    for bar in range(0, 16, 2):
        l_mercury.seek(S3 + bar * 4)
        ch = [["G3", "B3", "D4", "F4"], ["F3", "A3", "C4", "E4"], ["C3", "E3", "G3", "Bb3"], ["D3", "F#3", "A3", "C4"]][(bar // 2) % 4]
        l_mercury.chord(ch, 7.2, 0.68)
    ab_chords = [
        ["Ab3", "C4", "Eb4", "G4"], ["Bb3", "D4", "F4", "Ab4"],
        ["G3", "Bb3", "D4", "F4"], ["C4", "Eb4", "G4", "Bb4"],
        ["Db3", "F3", "Ab3", "C4"], ["Eb3", "G3", "Bb3", "D4"],
        ["F3", "Ab3", "C4", "Eb4"], ["G3", "B3", "D4", "G4"],
    ]
    for bar in range(0, 16, 4):
        l_mercury.seek(S4 + bar * 3)
        l_mercury.chord(ab_chords[(bar // 2) % 8], 10.5, 0.30)
    l_mercury.seek(S6 + 40)
    l_mercury.chord(["G3", "B3", "D4", "F#4"], 4.5, 0.54)
    l_mercury.chord(["G3", "B3", "D4", "G4"], 4.0, 0.44)

    # --- 11. Five EPROM Drum Tracks (keeping t5's signature Motorik / 9/8 Aksak / Garage-rock pulse) ---
    l_linn = Lane()
    l_tr707 = Lane()
    l_sp12 = Lane()
    l_dmx = Lane()
    l_dtraks = Lane()

    for bar in range(16):
        base = S1 + bar * 4
        for off, p, v in [(0.0, "C2", 0.90), (0.5, "C2", 0.74), (1.0, "D2", 0.88), (1.5, "C2", 0.78),
                          (2.0, "C2", 0.86), (2.5, "C2", 0.76), (3.0, "D2", 0.90), (3.5, "C2", 0.78)]:
            l_linn.seek(base + off)
            l_linn.note(p, 0.25, v if bar > 0 else v * 0.85)
        for step in range(8):
            gstep = bar * 8 + step
            l_tr707.seek(base + step * 0.5)
            is_poly = (gstep % 3 == 0)
            l_tr707.note("C#4" if is_poly else "F#3", 0.20, 0.82 if is_poly else 0.50)

    for bar in range(16):
        base = S2 + Fraction(9, 2) * bar
        for off, p, v in [(0, "C2", 0.90), (1.0, "D2", 0.84), (2.0, "C2", 0.88), (3.0, "D2", 0.90), (4.0, "E2", 0.80)]:
            l_sp12.seek(base + Fraction(off).limit_denominator(4))
            l_sp12.note(p, 0.25, v)
        for off, p, v in [(0, "C2", 0.86), (1.5, "G2", 0.72), (3.0, "C2", 0.88), (3.5, "A2", 0.76)]:
            l_dmx.seek(base + Fraction(off).limit_denominator(4))
            l_dmx.note(p, 0.30, v)

    for bar in range(16):
        base = S3 + bar * 4
        for off, p, v in [(0.0, "C2", 0.92), (1.0, "D2", 0.90), (2.0, "C2", 0.88), (2.5, "C2", 0.80), (3.0, "D2", 0.92)]:
            l_dtraks.seek(base + off)
            l_dtraks.note(p, 0.25, v)
        for step in range(8):
            gstep = bar * 8 + step
            l_tr707.seek(base + step * 0.5)
            is_poly = (gstep % 3 == 0)
            l_tr707.note("C#4" if is_poly else "F#3", 0.20, 0.78 if is_poly else 0.48)

    for bar in range(18):
        base = S5 + bar * 4
        for off, p, v in [(0.0, "C2", 0.92), (0.5, "C2", 0.76), (1.0, "D2", 0.90), (1.5, "C2", 0.80),
                          (2.0, "C2", 0.88), (2.5, "C2", 0.78), (3.0, "D2", 0.92), (3.5, "C2", 0.80)]:
            l_linn.seek(base + off)
            l_linn.note(p, 0.25, v)
        for step in range(8):
            gstep = bar * 8 + step
            l_tr707.seek(base + step * 0.5)
            is_poly = (gstep % 3 == 0)
            l_tr707.note("C#4" if is_poly else "F#3", 0.20, 0.84 if is_poly else 0.52)

    for bar in range(10):
        base = S6 + Fraction(9, 2) * bar
        for off, p, v in [(0, "C2", 0.88), (1.0, "D2", 0.84), (2.0, "C2", 0.86), (3.0, "D2", 0.88), (4.0, "E2", 0.78)]:
            l_sp12.seek(base + Fraction(off).limit_denominator(4))
            l_sp12.note(p, 0.25, v if bar < 8 else v * 0.75)
        for off, p, v in [(0, "C2", 0.84), (3.0, "C2", 0.84)]:
            l_dmx.seek(base + Fraction(off).limit_denominator(4))
            l_dmx.note(p, 0.30, v if bar < 8 else v * 0.72)

    tracks = [
        # --- 1. POLYSYNTH (Jupiter-8) + FREQOUT (natural) ---
        {
            "name": "polysynth-jupiter8-natural",
            "gain": "-4.8dB",
            "pan": -0.14,
            "auto": {
                "cut": {"points": pts_list([(0, 0.45), (56, 0.88), (248, 0.52), (312, 0.92), (366, 0.42)])},
            },
            "patch": {
                "synth": {
                    "layers": [{"type": "polysynth", "polysynth": {
                        "kind": "jupiter8", "detune": 0.48, "env_amt": 0.48, "spread": 0.76,
                        "res": 0.36, "xmod": 0.46,
                        "cutoff": {"value": 0.38, "mod": [{"src": "auto.cut", "amount": 0.54}]},
                    }}],
                    "amp": "a=5ms d=180ms s=0.78 r=260ms",
                },
                "fx": ["freqout kind=natural gain=0.66 onset=0.40 tone=0.72 drive=0.32 spread=0.74 mix=0.42"],
            },
            "score": l_jup8.score(END),
        },
        # --- 2. OILCAN-TELRAY (Polysix BBD + Tel-Ray Oil-Can Echo patch) ---
        {
            "name": "oilcan-telray-polysix",
            "gain": "-5.4dB",
            "pan": 0.20,
            "patch": {"extends": "oilcan-telray"},
            "score": l_telray.score(END),
        },
        # --- 3. SOLOSTINGS SPICCATO ---
        {
            "name": "solostrings-spiccato-motorik",
            "gain": "-5.6dB",
            "pan": -0.26,
            "patch": {
                "synth": {
                    "layers": [{"type": "solostrings", "solostrings": {
                        "kind": "spiccato", "rosin": 0.56, "room": 0.44, "spread": 0.70,
                        "pressure": 0.76, "position": 0.52, "vibrato": 0.28,
                    }}],
                    "amp": "a=4ms d=120ms s=0.68 r=160ms",
                },
            },
            "score": l_spic.score(END),
        },
        # --- 4. POLYSYNTH (Memorymoog 3-VCO Bass) ---
        {
            "name": "polysynth-memorymoog-bass",
            "gain": "-2.8dB",
            "pan": 0.0,
            "auto": {
                "cut": {"points": pts_list([(0, 0.36), (64, 0.62), (136, 0.74), (248, 0.54), (320, 0.68)])},
            },
            "patch": {
                "synth": {
                    "layers": [{"type": "polysynth", "polysynth": {
                        "kind": "memorymoog", "detune": 0.42, "env_amt": 0.58, "spread": 0.36,
                        "res": 0.34, "xmod": 0.52,
                        "cutoff": {"value": 0.30, "mod": [{"src": "auto.cut", "amount": 0.48}]},
                    }}],
                    "amp": "a=2ms d=160ms s=0.78 r=180ms",
                },
            },
            "score": l_mmoog.score(END),
        },
        # --- 5. SOLOSTRINGS STRADIVARIUS + FREQOUT (fifth, +19 st) ---
        {
            "name": "solostrings-strad-fifth",
            "gain": "-4.6dB",
            "pan": 0.16,
            "auto": {
                "vib": {"points": pts_list([(64, 0.38), (112, 0.74), (280, 0.68), (350, 0.44)])},
            },
            "patch": {
                "synth": {
                    "layers": [{"type": "solostrings", "solostrings": {
                        "kind": "strad", "rosin": 0.52, "room": 0.50, "spread": 0.72,
                        "pressure": 0.78, "position": 0.54,
                        "vibrato": {"value": 0.34, "mod": [{"src": "auto.vib", "amount": 0.46}]},
                    }}],
                    "amp": "a=16ms d=180ms s=0.82 r=260ms",
                },
                "fx": ["freqout kind=fifth gain=0.64 onset=0.44 tone=0.74 drive=0.34 spread=0.76 mix=0.38"],
            },
            "score": l_strad.score(END),
        },
        # --- 6. OILCAN-WIRE (Venetian Alto Viola + Steel-Wire Echo patch) ---
        {
            "name": "oilcan-wire-viola",
            "gain": "-5.2dB",
            "pan": -0.22,
            "patch": {"extends": "oilcan-wire"},
            "score": l_wire.score(END),
        },
        # --- 7. OILCAN-COOPER (Rhodes Chroma + Cooper Time Cube patch) + FREQOUT (bossdf2) ---
        {
            "name": "oilcan-cooper-chroma-df2",
            "gain": "-4.8dB",
            "pan": 0.22,
            "patch": {
                "extends": "oilcan-cooper",
                "fx": [
                    "freqout kind=bossdf2 gain=0.74 onset=0.32 tone=0.72 drive=0.58 spread=0.74 mix=0.44",
                    "oilcan kind=cooper time_ms=42 feedback=0.28 wobble=0.32 tone=0.66 spread=0.82 mix=0.46",
                ],
            },
            "score": l_cooper.score(END),
        },
        # --- 8. SOLOSTRINGS COL LEGNO ---
        {
            "name": "solostrings-collegno-perc",
            "gain": "-5.8dB",
            "pan": -0.30,
            "patch": {
                "synth": {
                    "layers": [{"type": "solostrings", "solostrings": {
                        "kind": "collegno", "rosin": 0.64, "room": 0.46, "spread": 0.74,
                        "pressure": 0.80, "position": 0.74, "vibrato": 0.14,
                    }}],
                    "amp": "a=2ms d=90ms s=0.52 r=120ms",
                },
            },
            "score": l_collegno.score(END),
        },
        # --- 9. OILCAN-TUBE (Goffriller Solo Cello + Coiled Pipe Echo patch) + FREQOUT (sub) ---
        {
            "name": "oilcan-tube-cello-sub",
            "gain": "-4.4dB",
            "pan": -0.10,
            "patch": {
                "extends": "oilcan-tube",
                "fx": [
                    "freqout kind=sub gain=0.60 onset=0.52 tone=0.56 drive=0.24 spread=0.68 mix=0.38",
                    "oilcan kind=tube time_ms=118 feedback=0.38 wobble=0.36 tone=0.52 spread=0.78 mix=0.42",
                ],
            },
            "score": l_tube.score(END),
        },
        # --- 10. OILCAN-MERCURY (Matrix-12 + Mercury Waveguide Echo patch) + FREQOUT (second, +28 st) ---
        {
            "name": "oilcan-mercury-matrix12-halo",
            "gain": "-5.4dB",
            "pan": 0.14,
            "patch": {
                "extends": "oilcan-mercury",
                "fx": [
                    "freqout kind=second gain=0.58 onset=0.56 tone=0.76 drive=0.26 spread=0.80 mix=0.36",
                    "oilcan kind=mercury time_ms=188 feedback=0.40 wobble=0.46 tone=0.68 spread=0.84 mix=0.44",
                ],
            },
            "score": l_mercury.score(END),
        },
        # --- 11. FIVE EPROM DRUM TRACKS ---
        {
            "name": "eprom-linndrum",
            "gain": "-1.6dB",
            "pan": 0.0,
            "patch": {
                "synth": {
                    "layers": [{"type": "eprom", "eprom": {"kind": "linndrum", "tune": 0.50, "grit": 0.42, "snap": 0.78, "spread": 0.34}}],
                    "amp": "a=1ms d=180ms s=0.60 r=120ms",
                },
            },
            "score": l_linn.score(END),
        },
        {
            "name": "eprom-tr707",
            "gain": "-6.2dB",
            "pan": 0.24,
            "patch": {
                "synth": {
                    "layers": [{"type": "eprom", "eprom": {"kind": "tr707", "tune": 0.56, "grit": 0.38, "snap": 0.68, "spread": 0.54}}],
                    "amp": "a=1ms d=110ms s=0.40 r=80ms",
                },
            },
            "score": l_tr707.score(END),
        },
        {
            "name": "eprom-sp12",
            "gain": "-2.0dB",
            "pan": 0.0,
            "patch": {
                "synth": {
                    "layers": [{"type": "eprom", "eprom": {"kind": "sp12", "tune": 0.46, "grit": 0.58, "snap": 0.76, "spread": 0.40}}],
                    "amp": "a=1ms d=160ms s=0.58 r=120ms",
                },
            },
            "score": l_sp12.score(END),
        },
        {
            "name": "eprom-dmx",
            "gain": "-2.2dB",
            "pan": -0.06,
            "patch": {
                "synth": {
                    "layers": [{"type": "eprom", "eprom": {"kind": "dmx", "tune": 0.44, "grit": 0.48, "snap": 0.80, "spread": 0.38}}],
                    "amp": "a=1ms d=200ms s=0.62 r=140ms",
                },
            },
            "score": l_dmx.score(END),
        },
        {
            "name": "eprom-drumtraks",
            "gain": "-2.0dB",
            "pan": 0.04,
            "patch": {
                "synth": {
                    "layers": [{"type": "eprom", "eprom": {"kind": "drumtraks", "tune": 0.52, "grit": 0.54, "snap": 0.78, "spread": 0.44}}],
                    "amp": "a=1ms d=160ms s=0.58 r=110ms",
                },
            },
            "score": l_dtraks.score(END),
        },
    ]

    return {
        "meta": {
            "title": "G-Major Motorik — Analog Polysynths, Solo Concert Strings, Physical Oil-Can Echoes & Acoustic Amp Feedback",
            "artist": "chirpers",
            "album": "Demo Tape",
            "track": 5,
        },
        "about": (
            "Demo Tape t5 v2 (live z100 pin ce5ea7ae): keeps t5's G Major / E Harmonic Minor / Ab "
            "Lydian 6-movement Motorik-Carnival form (380 beats, ~195.4 s) while showcasing all 4 "
            "newly live z100 engines and all 20 modes: 5 new libguard-clean oilcan-* patches "
            "(telray, cooper, wire, tube, mercury) plus all 5 polysynth models (jupiter8, "
            "memorymoog, polysix, chroma, matrix12), all 5 solostrings models (strad, viola, "
            "cello, spiccato, collegno), and all 5 freqout modes (natural, sub, fifth, second, bossdf2)."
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
        "tracks": tracks,
        "master": {
            "fx": [
                "gain gain=2.4dB",
                "filter kind=hp cutoff=52Hz",
                "filter kind=lowshelf cutoff=200Hz gain=-7.6dB",
                "filter kind=peak cutoff=750Hz q=0.7 gain=2.6dB",
                "filter kind=highshelf cutoff=5200Hz gain=6.8dB",
                "limiter ceiling=-1.2dB",
            ],
        },
    }


def main() -> None:
    out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_OUT
    song = build_song()
    text = json.dumps(song, indent=2) + "\n"
    out.write_text(text)
    print(f"Wrote {out} ({len(text)} bytes, 380 beats, {len(song['tracks'])} tracks)")


if __name__ == "__main__":
    main()
