#!/usr/bin/env python3
"""Generator for chirpers14-t5 (Demo Tape Track 5):
G Major / E Harmonic Minor / Ab Lydian Krautrock-Motorik Electro-Carnival,
Big-Band Brass, Virtual-Acoustic Synths & MuRF Filter Funk.

Showcases all 8 newest live z96 + z97 engines (40 modes):
- carousel (5 patches): gavioli, draaiorgel, ampico, orchestrion, bandorgan
- fuzz (5 patches): fuzzface, tonebender, superfuzz, maestro, velcro
- vam (5 patches): vl1, prophecy, wsa1, vsynth, nordg2
- bigband (5 inline): stax, saxsoli, fanfare, filmbrass, balkan
- murf (5 inline): moog105, seekwah, obiwah, adrenalinn, slicer
- eprom (5 inline): linndrum, dmx, sp12, tr707, drumtraks
- lpg (5 inline): buchla292, optomix, qpas, sergeres, vactrolcomb
- swell (5 inline): slowgear, violinswell, crystallo, tapebloom, duckbloom
"""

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
    # Form as exact arithmetic (380 beats total, ~195.3 s):
    # S1: 0..64b    (16 bars 4/4 @ 132 bpm = 29.09 s) G Major Motorik Fairground Ignition
    # S2: 64..136b  (16 bars 9/8 [4.5b/bar] @ 108 bpm = 40.00 s) E Harmonic Minor Balkan-Carnival Fuzz Funk
    # S3: 136..200b (16 bars 4/4 @ 148 bpm = 25.95 s) G Mixolydian Garage-Fuzz & Latin Trumpet Fanfare
    # S4: 200..248b (16 bars 3/4 @ 84 bpm  = 34.29 s) Ab Lydian Floating VariPhrase / Swell Sanctuary
    # S5: 248..320b (18 bars 4/4 @ 132 bpm = 32.73 s) G Major Motorik Brass-Funk Reprise
    # S6: 320..380b (12 bars 9/8 + 6b cadence/tail @ 108 bpm = 33.33 s) G Major Fairground-Brass Finale
    S1, S2, S3, S4, S5, S6, END = 0, 64, 136, 200, 248, 320, 380

    # --- 1. Motorik / Fairground Gavioli Organ (S1, S5, S6) ---
    l_gavioli = Lane()
    # Signature joyful G-major jumping theme (8-beat phrases)
    g_theme_a = [
        ("G4", 0.5, 0.86), ("B4", 0.5, 0.80), ("D5", 1.0, 0.90), ("E5", 0.5, 0.84), ("F#5", 0.5, 0.88), ("G5", 1.0, 0.92),
        ("D5", 0.5, 0.82), ("B4", 0.5, 0.78), ("C5", 1.0, 0.86), ("A4", 0.5, 0.80), ("B4", 0.5, 0.84), ("G4", 1.0, 0.88),
    ]
    g_theme_b = [
        ("A4", 0.5, 0.84), ("C5", 0.5, 0.82), ("E5", 1.0, 0.90), ("D5", 0.5, 0.85), ("C5", 0.5, 0.80), ("B4", 1.0, 0.88),
        ("D5", 0.5, 0.86), ("F#5", 0.5, 0.90), ("E5", 0.5, 0.84), ("D5", 0.5, 0.82), ("B4", 1.0, 0.86), ("G4", 1.0, 0.82),
    ]
    for rep in range(4):
        seq = g_theme_a if rep % 2 == 0 else g_theme_b
        for k, (p, d, v) in enumerate(seq):
            if rep == 0 and k < 2:
                l_gavioli.note(p, d, v * 0.82)
            else:
                l_gavioli.note(p, d, min(0.95, v * (0.90 + 0.04 * rep)))
        l_gavioli.rest(8)
    # S5 reprise (248..320): bars 0..7 pure S1 return, bars 8..17 full counter-arpeggio + MuRF lift
    l_gavioli.seek(S5)
    for rep in range(4):
        seq = g_theme_a if rep % 2 == 0 else g_theme_b
        for p, d, v in seq:
            l_gavioli.note(p, d, min(0.95, v * (0.94 + 0.02 * rep)))
        if rep < 2:
            l_gavioli.rest(8)
        elif rep == 2:
            for p, d in [("G4", 0.5), ("D5", 0.5), ("B4", 0.5), ("G5", 0.5), ("F#5", 0.5), ("D5", 0.5), ("E5", 1.0),
                         ("C5", 0.5), ("G4", 0.5), ("A4", 0.5), ("D5", 0.5), ("B4", 1.0), ("G4", 1.0)]:
                l_gavioli.note(p, d, 0.78)
    # S6 bars 0..5 return S2 (Draaiorgel/Balkan/Superfuzz); bars 6..11 Gavioli leads joyous G-major finale!
    l_gavioli.seek(S6 + 27)
    aksak_g = [
        [("G4", 1.0), ("B4", 0.5), ("D5", 0.5), ("E5", 1.0), ("F#5", 0.5), ("G5", 1.0)],
        [("D5", 1.0), ("C5", 0.5), ("B4", 0.5), ("A4", 1.0), ("B4", 0.5), ("G4", 1.0)],
        [("C5", 1.0), ("E5", 0.5), ("G5", 0.5), ("F#5", 1.0), ("D5", 0.5), ("B4", 1.0)],
        [("A4", 1.0), ("D5", 0.5), ("F#5", 0.5), ("E5", 1.0), ("D5", 0.5), ("G4", 1.0)],
    ]
    for bar in range(6, 11):
        for p, d in aksak_g[bar % 4]:
            vel = 0.88 if bar < 9 else 0.76
            l_gavioli.note(p, d, vel)
    l_gavioli.chord(["G4", "B4", "D5", "G5"], 3.0, 0.84)

    # --- 2. VL1 Virtual-Acoustic Reed/Brass Lead (S1, S5, S6) ---
    l_vl1 = Lane()
    l_vl1.seek(S1 + 8)
    vl1_phrases = [
        [("D5", 1.5), ("E5", 0.5), ("G5", 1.0), ("F#5", 0.5), ("D5", 0.5), ("B4", 2.0), ("A4", 1.0), ("G4", 1.0)],
        [("C5", 1.0), ("D5", 0.5), ("E5", 0.5), ("G5", 1.5), ("A5", 0.5), ("F#5", 2.0), ("D5", 1.5), ("B4", 0.5)],
    ]
    for i in range(3):
        l_vl1.seek(S1 + 8 + i * 16)
        for p, d in vl1_phrases[i % 2]:
            l_vl1.note(p, d, 0.86 + 0.03 * i)
    # S5 energetic call-and-response with Gavioli + Stax horns (matches S1 phrasing on bars 0..7)
    for i in range(4):
        l_vl1.seek(S5 + 8 + i * 16)
        for p, d in vl1_phrases[i % 2]:
            l_vl1.note(p, d, 0.88)
    # S6 soaring coda melody (bars 6..11 after S2 return)
    l_vl1.seek(S6 + 27)
    for bar in range(5):
        pat = [("G5", 1.5), ("F#5", 0.5), ("E5", 1.0), ("D5", 1.5)] if bar % 2 == 0 else [("E5", 1.0), ("D5", 1.0), ("B4", 1.0), ("G4", 1.5)]
        for p, d in pat:
            l_vl1.note(p, d, 0.84 if bar < 4 else 0.74)
    l_vl1.seek(S6 + 52)
    l_vl1.note("G5", 2.5, 0.80)

    # --- 3. Stax Soul-Funk Brass + MuRF Moog105 (S1, S5) ---
    l_stax = Lane()
    stax_hits = [
        (0, ["G3", "B3", "D4", "F#4"], 0.75), (1.5, ["G3", "B3", "D4"], 0.5), (3.0, ["A3", "C4", "E4"], 0.75),
        (4.0, ["B3", "D4", "G4"], 0.75), (6.5, ["C4", "E4", "G4"], 0.5), (7.5, ["D4", "F#4", "A4"], 0.5),
    ]
    for start in [S1 + 16, S1 + 32, S1 + 48, S5, S5 + 16, S5 + 32, S5 + 48, S5 + 56]:
        for off, ch, d in stax_hits:
            if start + off + d <= END - 6:
                l_stax.seek(start + off)
                l_stax.chord(ch, d, 0.88)

    # --- 4. Fuzz Face Motorik Bass + LPG Optomix (S1, S3, S5, S6) ---
    l_fuzzbass = Lane()
    # Driving 8th-note Krautrock motorik pulse (G - D - C - D)
    s1_roots = ["G2", "G2", "D2", "D2", "C2", "C2", "D2", "E2",
                "G2", "B2", "C2", "A2", "D2", "F#2", "G2", "D2"]
    for bar, r in enumerate(s1_roots):
        base = S1 + bar * 4
        for step in range(8):
            l_fuzzbass.seek(base + step * 0.5)
            p = r if step not in (3, 7) else (r[0] + "3" if len(r) == 2 else r[:2] + "3")
            l_fuzzbass.note(p, 0.45, 0.84 if step % 2 == 0 else 0.72)
    # S3 148 bpm fuzz-garage punk bass
    s3_roots = ["G2", "F2", "C2", "D2", "G2", "F2", "C2", "Eb2",
                "G2", "F2", "C2", "D2", "Eb2", "F2", "G2", "D2"]
    for bar, r in enumerate(s3_roots):
        base = S3 + bar * 4
        for step in range(8):
            l_fuzzbass.seek(base + step * 0.5)
            l_fuzzbass.note(r, 0.42, 0.90 if step in (0, 3, 6) else 0.76)
    # S5 motorik return
    for bar in range(18):
        r = s1_roots[bar % len(s1_roots)]
        base = S5 + bar * 4
        for step in range(8):
            l_fuzzbass.seek(base + step * 0.5)
            p = r if step != 7 else "D3"
            l_fuzzbass.note(p, 0.45, 0.86 if step % 2 == 0 else 0.74)
    # S6 9/8 bass (bars 6..10 G-major finale after S2 return)
    s6_roots = ["G2", "D2", "C2", "D2", "E2", "C2", "A2", "D2", "G2", "C2", "D2"]
    for bar in range(6, 11):
        r = s6_roots[bar]
        base = S6 + Fraction(9, 2) * bar
        for off, d, v in [(0, 1.0, 0.90), (1.0, 0.5, 0.75), (1.5, 0.5, 0.80), (2.0, 1.0, 0.86), (3.0, 0.5, 0.76), (3.5, 1.0, 0.88)]:
            l_fuzzbass.seek(base + Fraction(off).limit_denominator(4))
            l_fuzzbass.note(r, d * 0.9, v)
    l_fuzzbass.seek(S6 + Fraction(99, 2))
    l_fuzzbass.note("G2", 3.5, 0.84)

    # --- 5. Draaiorgel Street Organ + Balkan Brass Fanfare (S2 9/8 Aksak + S6 Finale) ---
    l_draai = Lane()
    l_balkan = Lane()
    # E Harmonic Minor aksak 9/8 (2+2+2+3 eighths = 1 + 1 + 1 + 1.5 beats = 4.5b)
    e_aksak = [
        [("E4", 1.0), ("F#4", 0.5), ("G4", 0.5), ("B4", 1.0), ("C5", 0.5), ("B4", 1.0)],
        [("A4", 1.0), ("G4", 0.5), ("F#4", 0.5), ("E4", 1.0), ("D#4", 0.5), ("E4", 1.0)],
        [("B4", 1.0), ("C5", 0.5), ("D#5", 0.5), ("E5", 1.0), ("C5", 0.5), ("B4", 1.0)],
        [("A4", 1.0), ("B4", 0.5), ("G4", 0.5), ("F#4", 1.0), ("D#4", 0.5), ("E4", 1.0)],
    ]
    balkan_chords = [
        (["E3", "G3", "B3", "E4"], ["B3", "D#4", "F#4"]),
        (["A3", "C4", "E4"], ["E3", "G3", "B3"]),
        (["C4", "E4", "G4"], ["B3", "D#4", "F#4", "A4"]),
        (["A3", "C4", "F#4"], ["B3", "D#4", "F#4"]),
    ]
    for bar in range(16):
        base = S2 + Fraction(9, 2) * bar
        l_draai.seek(base)
        for p, d in e_aksak[bar % 4]:
            l_draai.note(p, d * 0.92, 0.86 if bar >= 4 else 0.78)
        c1, c2 = balkan_chords[bar % 4]
        l_balkan.seek(base)
        l_balkan.chord(c1, 1.0, 0.90)
        l_balkan.seek(base + 2)
        l_balkan.chord(c1, 0.75, 0.82)
        l_balkan.seek(base + Fraction(3, 1))
        l_balkan.chord(c2, 1.25, 0.92)
    # S6 bars 0..5: return S2's 9/8 Draaiorgel + Balkan + Superfuzz aksak texture, then bars 6..11 G-major finale!
    for bar in range(6):
        base = S6 + Fraction(9, 2) * bar
        l_draai.seek(base)
        for p, d in e_aksak[bar % 4]:
            l_draai.note(p, d * 0.92, 0.86)
        c1, c2 = balkan_chords[bar % 4]
        l_balkan.seek(base)
        l_balkan.chord(c1, 1.0, 0.90)
        l_balkan.seek(base + 2)
        l_balkan.chord(c1, 0.75, 0.82)
        l_balkan.seek(base + Fraction(3, 1))
        l_balkan.chord(c2, 1.25, 0.90)
    s6_balkan = [
        (["G3", "B3", "D4", "G4"], ["D3", "F#3", "A3", "D4"]),
        (["C3", "E3", "G3", "C4"], ["G3", "B3", "D4"]),
        (["E3", "G3", "B3", "E4"], ["A3", "C4", "E4"]),
        (["D3", "F#3", "A3", "C4"], ["G3", "B3", "D4"]),
    ]
    for bar in range(6, 11):
        base = S6 + Fraction(9, 2) * bar
        c1, c2 = s6_balkan[bar % 4]
        l_balkan.seek(base)
        l_balkan.chord(c1, 1.0, 0.90 if bar < 9 else 0.80)
        l_balkan.seek(base + Fraction(3, 1))
        l_balkan.chord(c2, 1.25, 0.88 if bar < 9 else 0.78)
    l_balkan.seek(S6 + Fraction(99, 2))
    l_balkan.chord(["G3", "B3", "D4", "G4"], 3.0, 0.86)

    # --- 6. Orchestrion + Super-Fuzz Riff + QPAS (S2 9/8 + S6 bars 0..5 return) ---
    l_orch = Lane()
    l_superfuzz = Lane()
    sf_riffs = [
        [("E2", 1.0), ("E3", 0.5), ("G2", 0.5), ("B2", 1.0), ("C3", 0.5), ("B2", 1.0)],
        [("A2", 1.0), ("G2", 0.5), ("F#2", 0.5), ("E2", 1.0), ("D#2", 0.5), ("E2", 1.0)],
    ]
    for bar in range(16):
        base = S2 + Fraction(9, 2) * bar
        l_superfuzz.seek(base)
        for p, d in sf_riffs[bar % 2]:
            l_superfuzz.note(p, d * 0.88, 0.88)
        if bar % 2 == 1:
            l_orch.seek(base)
            for p, d in [("E4", 0.5), ("B4", 0.5), ("G4", 0.5), ("E5", 0.5), ("D#5", 1.0), ("B4", 0.5), ("E4", 1.0)]:
                l_orch.note(p, d * 0.90, 0.82)
    for bar in range(6):
        base = S6 + Fraction(9, 2) * bar
        l_superfuzz.seek(base)
        for p, d in sf_riffs[bar % 2]:
            l_superfuzz.note(p, d * 0.88, 0.86)
        if bar % 2 == 1:
            l_orch.seek(base)
            for p, d in [("E4", 0.5), ("B4", 0.5), ("G4", 0.5), ("E5", 0.5), ("D#5", 1.0), ("B4", 0.5), ("E4", 1.0)]:
                l_orch.note(p, d * 0.90, 0.82)

    # --- 7. Korg Prophecy VPM Lead + MuRF Seekwah (S2) ---
    l_proph = Lane()
    proph_lines = [
        [("E5", 1.0), ("D#5", 0.5), ("C5", 0.5), ("B4", 1.0), ("G4", 0.5), ("A4", 1.0)],
        [("B4", 1.0), ("C5", 0.5), ("E5", 0.5), ("F#5", 1.0), ("G5", 0.5), ("E5", 1.0)],
    ]
    for bar in range(2, 16, 2):
        l_proph.seek(S2 + Fraction(9, 2) * bar)
        for p, d in proph_lines[(bar // 2) % 2]:
            l_proph.note(p, d * 0.92, 0.88)

    # --- 8. S3 148 bpm Bandorgan + Latin Fanfare + Tonebender + Maestro + Velcro + Nord G2 ---
    l_bandorg = Lane()
    l_fanfare = Lane()
    l_tbender = Lane()
    l_maestro = Lane()
    l_velcro = Lane()
    l_nordg2 = Lane()

    s3_chords = [
        ["G4", "B4", "D5"], ["F4", "A4", "C5"], ["C4", "E4", "G4"], ["D4", "F#4", "A4"],
    ]
    for bar in range(16):
        base = S3 + bar * 4
        ch = s3_chords[bar % 4]
        # Wurlitzer Bandorgan bright fairground-garage pump
        l_bandorg.seek(base)
        l_bandorg.chord(ch, 1.5, 0.84)
        l_bandorg.seek(base + 2.0)
        l_bandorg.chord(ch, 0.75, 0.80)
        l_bandorg.seek(base + 3.0)
        l_bandorg.chord(ch, 0.75, 0.86)

        # Mariachi/Latin Trumpet Fanfare bursts on alternating bars
        if bar in (0, 2, 4, 6, 8, 10, 12, 14):
            l_fanfare.seek(base)
            mel = [("G4", 0.5), ("B4", 0.5), ("D5", 0.5), ("F5", 1.0), ("E5", 0.5), ("D5", 1.0)] if bar % 4 == 0 else [
                ("C5", 0.5), ("D5", 0.5), ("E5", 0.5), ("G5", 1.0), ("F#5", 0.5), ("D5", 1.0)
            ]
            for p, d in mel:
                l_fanfare.note(p, d * 0.90, 0.90)

        # Tone Bender singing lead (bars 0..7) -> Maestro buzzsaw (bars 8..15)
        if bar < 8:
            l_tbender.seek(base + 0.5)
            for p, d in [("G4", 0.5), ("F4", 0.5), ("G4", 1.0), ("B4", 0.5), ("D5", 1.0)]:
                l_tbender.note(p, d * 0.88, 0.86)
        else:
            l_maestro.seek(base)
            for p, d in [("D5", 0.5), ("C5", 0.5), ("B4", 0.5), ("A4", 0.5), ("G4", 1.0), ("F4", 0.5), ("G4", 0.5)]:
                l_maestro.note(p, d * 0.85, 0.88)

        # Velcro gated fuzz + Sergeres syncopated stabs
        l_velcro.seek(base + 1.5)
        l_velcro.note("G3" if bar % 2 == 0 else "C3", 0.5, 0.90)
        l_velcro.seek(base + 3.5)
        l_velcro.note("D3" if bar % 2 == 0 else "F3", 0.45, 0.88)

        # Nord G2 + Obiwah stepped cybernetic arpeggio
        l_nordg2.seek(base)
        arp = ["G4", "D5", "F5", "B4", "C5", "G5", "A4", "D5"] if bar % 2 == 0 else ["C5", "G5", "E5", "A4", "D5", "F#5", "A5", "G5"]
        for k, p in enumerate(arp):
            l_nordg2.note(p, 0.375, 0.80)
            l_nordg2.rest(0.125)

    # S6 Finale Trumpet Fanfare celebration!
    for bar in [4, 6, 8, 10]:
        base = S6 + Fraction(9, 2) * bar
        l_fanfare.seek(base)
        for p, d in [("G5", 1.0), ("F#5", 0.5), ("E5", 0.5), ("D5", 1.0), ("B4", 0.5), ("G5", 1.0)]:
            l_fanfare.note(p, d * 0.90, 0.88 if bar < 10 else 0.78)

    # --- 9. S4 84 bpm 3/4 Floating Ab Lydian Glass-Pavilion Sanctuary (200..248b) ---
    # Deep dynamic valley (~ -25 dB) showcasing all 5 Swell modes + Ampico + V-Synth + WSA1 + Filmbrass + Saxsoli + Buchla292 + Vactrolcomb!
    l_ampico = Lane()     # + swell: tapebloom
    l_vsynth = Lane()     # + swell: crystallo
    l_wsa1 = Lane()       # + swell: violinswell
    l_filmbrass = Lane()  # + swell: slowgear
    l_saxsoli = Lane()    # + swell: duckbloom
    l_buchla = Lane()     # + lpg: buchla292 & vactrolcomb

    ab_lyd_chords = [
        ["Ab3", "C4", "Eb4", "G4"],
        ["Bb3", "D4", "F4", "Ab4"],
        ["G3", "Bb3", "D4", "F4"],
        ["C4", "Eb4", "G4", "Bb4"],
        ["Db3", "F3", "Ab3", "C4"],
        ["Eb3", "G3", "Bb3", "D4"],
        ["F3", "Ab3", "C4", "Eb4"],
        ["G3", "B3", "D4", "G4"],  # pivot back to G major!
    ]
    for bar in range(16):
        base = S4 + bar * 3
        ch = ab_lyd_chords[(bar // 2) % len(ab_lyd_chords)]
        # Ampico gentle 3/4 player-piano waltz droplets
        l_ampico.seek(base)
        l_ampico.note(ch[0], 1.0, 0.54)
        l_ampico.note(ch[2], 1.0, 0.50)
        l_ampico.note(ch[3], 0.9, 0.52)

        # V-Synth shimmering swell every 2 bars
        if bar % 2 == 0:
            l_vsynth.seek(base)
            l_vsynth.chord(ch[1:], 5.4, 0.56)
            # WSA1 warm acoustic resonator swells on bars 4..15
            if bar >= 4:
                l_wsa1.seek(base + 1)
                l_wsa1.chord([ch[0], ch[2]], 4.5, 0.54)
            # Filmbrass soft pp->mf velvet low-brass chorale
            l_filmbrass.seek(base)
            l_filmbrass.chord([ch[0].replace("3", "2").replace("4", "3"), ch[1]], 5.5, 0.58)
        # Saxsoli lyrical jazz countermelody in second half of valley (bars 6..15)
        if bar >= 6:
            l_saxsoli.seek(base)
            mel = [("G4", 1.5), ("F4", 0.5), ("Eb4", 0.9)] if bar % 2 == 0 else [("D4", 1.0), ("C4", 1.0), ("Bb3", 0.9)]
            for p, d in mel:
                l_saxsoli.note(p, d, 0.58)
        # Buchla 292e / Vactrolcomb woody pings
        if bar % 2 == 1:
            l_buchla.seek(base + 0.5)
            l_buchla.note(ch[3], 0.5, 0.55)
            l_buchla.seek(base + 2.0)
            l_buchla.note(ch[1], 0.5, 0.50)

    # S6 Finale: warm Filmbrass + Saxsoli + Ampico + V-Synth unifying cadence (bars 6..11 after S2 return)
    for bar in [6, 8]:
        base = S6 + Fraction(9, 2) * bar
        l_filmbrass.seek(base)
        l_filmbrass.chord(["G2", "D3", "B3"] if bar == 6 else ["C2", "G2", "E3"], 4.0, 0.82)
        l_saxsoli.seek(base + 1)
        l_saxsoli.chord(["B3", "D4", "G4"] if bar == 6 else ["C4", "E4", "A4"], 3.0, 0.80)
        l_vsynth.seek(base)
        l_vsynth.chord(["G4", "B4", "D5"] if bar == 6 else ["C4", "E4", "G4"], 4.2, 0.64)
    l_ampico.seek(S6 + Fraction(90, 2))
    for p, d in [("G4", 1.0), ("B4", 0.5), ("D5", 0.5), ("G5", 1.0), ("D5", 0.5), ("B4", 1.0)]:
        l_ampico.note(p, d, 0.72)
    l_ampico.chord(["G3", "B3", "D4", "G4"], 3.0, 0.76)
    l_filmbrass.seek(S6 + Fraction(99, 2))
    l_filmbrass.chord(["G2", "D3", "G3", "B3"], 3.0, 0.80)

    # --- 10. S5 Extra MuRF Showcase: AdrenaLinn & Boss SL-20 Slicer (enters bars 8..17 after pure S1 return!) ---
    l_adrena = Lane()
    l_slicer = Lane()
    for bar in range(8, 18):
        base = S5 + bar * 4
        if bar % 2 == 0:
            l_adrena.seek(base)
            l_adrena.chord(["G3", "B3", "D4", "A4"] if bar % 4 == 0 else ["C3", "E3", "G3", "D4"], 3.6, 0.78)
        else:
            l_slicer.seek(base)
            l_slicer.chord(["D3", "F#3", "A3", "E4"] if bar % 4 == 1 else ["E3", "G3", "B3", "F#4"], 3.6, 0.78)

    # --- 11. Five EPROM Drum Machine Tracks (linndrum, tr707, sp12, dmx, drumtraks) ---
    l_linn = Lane()   # Motorik kick/snare (S1, S5, S6)
    l_tr707 = Lane()  # Crisp hi-hat/rimshot/clap motorik shimmer + 3-over-4 polyrhythm (S1, S3, S5)
    l_sp12 = Lane()   # 9/8 Aksak funky breakbeat (S2, S6)
    l_dmx = Lane()    # Booming low punch & toms (S2, S5, S6)
    l_dtraks = Lane() # 148 bpm Garage-punk snare/kick/crash battery (S3)

    # S1 132 bpm Neu!/Motorik beat (bars 0..15) with crisp 3-eighth cross-accent polyrhythm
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
            l_tr707.note("C#4" if is_poly else "F#3", 0.20, 0.84 if is_poly else 0.52)

    # S2 9/8 Aksak Balkan-Funk groove (SP-12 + DMX, 16 bars * 4.5b)
    for bar in range(16):
        base = S2 + Fraction(9, 2) * bar
        for off, p, v in [(0, "C2", 0.90), (1.0, "D2", 0.84), (2.0, "C2", 0.88), (3.0, "D2", 0.90), (4.0, "E2", 0.80)]:
            l_sp12.seek(base + Fraction(off).limit_denominator(4))
            l_sp12.note(p, 0.25, v)
        for off, p, v in [(0, "C2", 0.86), (1.5, "G2", 0.72), (3.0, "C2", 0.88), (3.5, "A2", 0.76)]:
            l_dmx.seek(base + Fraction(off).limit_denominator(4))
            l_dmx.note(p, 0.30, v)

    # S3 148 bpm Garage-Fuzz Punk drive (Drumtraks + TR-707 3-over-4 shimmer)
    for bar in range(16):
        base = S3 + bar * 4
        for off, p, v in [(0.0, "C2", 0.92), (1.0, "D2", 0.90), (1.5, "C2", 0.82),
                          (2.0, "C2", 0.90), (2.5, "C2", 0.80), (3.0, "D2", 0.92), (3.5, "D2", 0.76)]:
            l_dtraks.seek(base + off)
            l_dtraks.note(p, 0.22, v)
        for step in range(8):
            gstep = bar * 8 + step
            l_tr707.seek(base + step * 0.5)
            is_poly = (gstep % 3 == 0)
            l_tr707.note("C#4" if is_poly else "F#3", 0.18, 0.82 if is_poly else 0.54)

    # S5 132 bpm Motorik Brass-Funk Reprise (bars 0..7 pure S1 return, bars 8..17 DMX+MuRF lift!)
    for bar in range(18):
        base = S5 + bar * 4
        for off, p, v in [(0.0, "C2", 0.92), (0.5, "C2", 0.76), (1.0, "D2", 0.90), (1.5, "C2", 0.80),
                          (2.0, "C2", 0.88), (2.5, "C2", 0.78), (3.0, "D2", 0.92), (3.5, "C2", 0.82)]:
            l_linn.seek(base + off)
            l_linn.note(p, 0.25, v)
        for step in range(8):
            gstep = bar * 8 + step
            l_tr707.seek(base + step * 0.5)
            is_poly = (gstep % 3 == 0)
            l_tr707.note("C#4" if is_poly else "F#3", 0.20, 0.84 if is_poly else 0.54)
        if bar >= 8 and bar % 2 == 0:
            l_dmx.seek(base)
            l_dmx.note("C2", 0.35, 0.84)
            l_dmx.seek(base + 2.5)
            l_dmx.note("G2", 0.30, 0.76)

    # S6 9/8 S2 Return (bars 0..5) + Grand Fairground Finale (bars 6..10) + clean final hit at 370b
    for bar in range(11):
        base = S6 + Fraction(9, 2) * bar
        for off, p, v in [(0, "C2", 0.88), (1.0, "D2", 0.84), (2.0, "C2", 0.86), (3.0, "D2", 0.88), (4.0, "E2", 0.78)]:
            l_sp12.seek(base + Fraction(off).limit_denominator(4))
            l_sp12.note(p, 0.25, v if bar < 9 else v * 0.82)
        if bar < 6:
            for off, p, v in [(0, "C2", 0.86), (1.5, "G2", 0.72), (3.0, "C2", 0.88), (3.5, "A2", 0.76)]:
                l_dmx.seek(base + Fraction(off).limit_denominator(4))
                l_dmx.note(p, 0.30, v)
        else:
            l_dmx.seek(base)
            l_dmx.note("C2", 0.30, 0.82 if bar < 9 else 0.72)
    l_linn.seek(S6 + Fraction(99, 2))
    l_linn.note("C2", 0.35, 0.86)

    tracks = [
        {
            "name": "gavioli_carousel",
            "patch": {"extends": "carousel-gavioli"},
            "gain": "-4.8dB",
            "pan": -0.26,
            "score": l_gavioli.score(END),
        },
        {
            "name": "vl1_reed_lead",
            "patch": {"extends": "vam-vl1"},
            "gain": "-4.6dB",
            "pan": 0.22,
            "score": l_vl1.score(END),
        },
        {
            "name": "stax_moog105",
            "patch": {
                "synth": {
                    "layers": [{
                        "type": "bigband",
                        "bigband": {
                            "kind": "stax", "tight": 0.78, "room": 0.38, "spread": 0.78,
                            "swell": {"value": 0.76, "mod": [{"src": "auto.sw", "amount": 0.20}]},
                            "shake": 0.26, "bite": 0.68,
                        },
                        "level": 0.78,
                    }],
                    "amp": "a=8ms d=90ms s=0.86 r=140ms",
                },
                "fx": [
                    "murf kind=moog105 rate=0.45 res=0.64 shape=0.58 pattern=0.22 spread=0.76 mix=0.42",
                    "chamber kind=capitol decay=0.36 damp=0.44 spin=0.20 predelay=0.16 spread=0.68 mix=0.22",
                ],
            },
            "auto": {"sw": {"points": pts_list([(0, 0.0), (16, 0.4), (56, 0.9), (248, 0.3), (308, 1.0), (380, 0.0)])}},
            "gain": "-5.2dB",
            "pan": 0.14,
            "score": l_stax.score(END),
        },
        {
            "name": "fuzzface_optomix_bass",
            "patch": {
                "extends": "fuzz-fuzzface",
                "fx": [
                    "fuzz kind=fuzzface fuzz=0.72 bias=0.58 tone=0.50 sag=0.38 spread=0.42 mix=0.86",
                    "lpg kind=optomix strike=0.74 damp=0.34 res=0.44 ring=0.52 spread=0.38 mix=0.62",
                    "filter kind=lp cutoff=6200Hz",
                ],
            },
            "gain": "-4.4dB",
            "pan": 0.0,
            "score": l_fuzzbass.score(END),
        },
        {
            "name": "draaiorgel_street",
            "patch": {"extends": "carousel-draaiorgel"},
            "gain": "-5.2dB",
            "pan": -0.34,
            "score": l_draai.score(END),
        },
        {
            "name": "balkan_brass",
            "patch": {
                "synth": {
                    "layers": [{
                        "type": "bigband",
                        "bigband": {"kind": "balkan", "tight": 0.68, "room": 0.44, "spread": 0.80, "swell": 0.82, "shake": 0.40, "bite": 0.72},
                        "level": 0.78,
                    }],
                    "amp": "a=8ms d=100ms s=0.86 r=150ms",
                },
                "fx": ["chamber kind=goldstar decay=0.40 damp=0.42 spin=0.24 predelay=0.18 spread=0.70 mix=0.24"],
            },
            "gain": "-4.8dB",
            "pan": 0.28,
            "score": l_balkan.score(END),
        },
        {
            "name": "orchestrion_parlor",
            "patch": {"extends": "carousel-orchestrion"},
            "gain": "-5.6dB",
            "pan": 0.36,
            "score": l_orch.score(END),
        },
        {
            "name": "superfuzz_qpas",
            "patch": {
                "extends": "fuzz-superfuzz",
                "fx": [
                    "fuzz kind=superfuzz fuzz=0.80 bias=0.50 tone=0.64 sag=0.36 spread=0.52 mix=0.88",
                    "lpg kind=qpas strike=0.68 damp=0.42 res=0.54 ring=0.58 spread=0.78 mix=0.52",
                    "filter kind=lp cutoff=7500Hz",
                ],
            },
            "gain": "-5.4dB",
            "pan": -0.18,
            "score": l_superfuzz.score(END),
        },
        {
            "name": "prophecy_seekwah",
            "patch": {
                "extends": "vam-prophecy",
                "fx": [
                    "murf kind=seekwah rate=0.52 res=0.68 shape=0.62 pattern=0.35 spread=0.76 mix=0.55",
                    "chamber kind=emt250 decay=0.38 damp=0.44 spin=0.20 predelay=0.16 spread=0.68 mix=0.22",
                ],
            },
            "gain": "-5.0dB",
            "pan": 0.10,
            "score": l_proph.score(END),
        },
        {
            "name": "bandorgan_garage",
            "patch": {"extends": "carousel-bandorgan"},
            "gain": "-5.2dB",
            "pan": -0.30,
            "score": l_bandorg.score(END),
        },
        {
            "name": "latin_fanfare",
            "patch": {
                "synth": {
                    "layers": [{
                        "type": "bigband",
                        "bigband": {"kind": "fanfare", "tight": 0.74, "room": 0.42, "spread": 0.80, "swell": 0.84, "shake": 0.34, "bite": 0.76},
                        "level": 0.78,
                    }],
                    "amp": "a=6ms d=90ms s=0.86 r=140ms",
                },
                "fx": ["chamber kind=capitol decay=0.38 damp=0.40 spin=0.20 predelay=0.16 spread=0.72 mix=0.24"],
            },
            "gain": "-4.8dB",
            "pan": 0.30,
            "score": l_fanfare.score(END),
        },
        {
            "name": "tonebender_lead",
            "patch": {"extends": "fuzz-tonebender"},
            "gain": "-5.4dB",
            "pan": -0.22,
            "score": l_tbender.score(END),
        },
        {
            "name": "maestro_buzzsaw",
            "patch": {"extends": "fuzz-maestro"},
            "gain": "-5.6dB",
            "pan": 0.24,
            "score": l_maestro.score(END),
        },
        {
            "name": "velcro_sergeres",
            "patch": {
                "extends": "fuzz-velcro",
                "fx": [
                    "fuzz kind=velcro fuzz=0.82 bias=0.28 tone=0.60 sag=0.48 spread=0.56 mix=0.88",
                    "lpg kind=sergeres strike=0.76 damp=0.32 res=0.58 ring=0.60 spread=0.70 mix=0.56",
                    "filter kind=lp cutoff=7200Hz",
                ],
            },
            "gain": "-5.4dB",
            "pan": 0.0,
            "score": l_velcro.score(END),
        },
        {
            "name": "nordg2_obiwah",
            "patch": {
                "extends": "vam-nordg2",
                "fx": [
                    "murf kind=obiwah rate=0.60 res=0.66 shape=0.64 pattern=0.48 spread=0.78 mix=0.52",
                    "chamber kind=goldstar decay=0.36 damp=0.42 spin=0.22 predelay=0.16 spread=0.68 mix=0.20",
                ],
            },
            "gain": "-5.6dB",
            "pan": 0.18,
            "score": l_nordg2.score(END),
        },
        {
            "name": "ampico_tapebloom",
            "patch": {
                "extends": "carousel-ampico",
                "fx": [
                    "swell kind=tapebloom rise=0.48 sens=0.65 bloom=0.56 tone=0.66 spread=0.74 mix=0.58",
                    "chamber kind=musikverein decay=0.52 damp=0.38 spin=0.24 predelay=0.20 spread=0.74 mix=0.28",
                ],
            },
            "gain": "-6.2dB",
            "pan": -0.24,
            "score": l_ampico.score(END),
        },
        {
            "name": "vsynth_crystallo",
            "patch": {
                "extends": "vam-vsynth",
                "fx": [
                    "swell kind=crystallo rise=0.58 sens=0.62 bloom=0.64 tone=0.74 spread=0.82 mix=0.62",
                    "chamber kind=lex480 decay=0.56 damp=0.36 spin=0.32 predelay=0.22 spread=0.80 mix=0.30",
                ],
            },
            "gain": "-6.8dB",
            "pan": 0.28,
            "score": l_vsynth.score(END),
        },
        {
            "name": "wsa1_violinswell",
            "patch": {
                "extends": "vam-wsa1",
                "fx": [
                    "swell kind=violinswell rise=0.55 sens=0.60 bloom=0.58 tone=0.64 spread=0.76 mix=0.64",
                    "chamber kind=musikverein decay=0.50 damp=0.40 spin=0.22 predelay=0.20 spread=0.74 mix=0.26",
                ],
            },
            "gain": "-7.2dB",
            "pan": -0.32,
            "score": l_wsa1.score(END),
        },
        {
            "name": "filmbrass_slowgear",
            "patch": {
                "synth": {
                    "layers": [{
                        "type": "bigband",
                        "bigband": {"kind": "filmbrass", "tight": 0.72, "room": 0.54, "spread": 0.80, "swell": 0.52, "shake": 0.18, "bite": 0.36},
                        "level": 0.76,
                    }],
                    "amp": "a=40ms d=180ms s=0.86 r=320ms",
                },
                "fx": [
                    "swell kind=slowgear rise=0.52 sens=0.64 bloom=0.46 tone=0.62 spread=0.70 mix=0.54",
                    "chamber kind=musikverein decay=0.54 damp=0.40 spin=0.22 predelay=0.22 spread=0.76 mix=0.28",
                ],
            },
            "gain": "-6.4dB",
            "pan": 0.0,
            "score": l_filmbrass.score(END),
        },
        {
            "name": "saxsoli_duckbloom",
            "patch": {
                "synth": {
                    "layers": [{
                        "type": "bigband",
                        "bigband": {"kind": "saxsoli", "tight": 0.70, "room": 0.48, "spread": 0.78, "swell": 0.62, "shake": 0.30, "bite": 0.42},
                        "level": 0.76,
                    }],
                    "amp": "a=18ms d=140ms s=0.84 r=240ms",
                },
                "fx": [
                    "swell kind=duckbloom rise=0.50 sens=0.66 bloom=0.60 tone=0.68 spread=0.78 mix=0.56",
                    "chamber kind=goldstar decay=0.46 damp=0.40 spin=0.24 predelay=0.18 spread=0.74 mix=0.26",
                ],
            },
            "gain": "-6.4dB",
            "pan": 0.22,
            "score": l_saxsoli.score(END),
        },
        {
            "name": "buchla_vactrol_pings",
            "patch": {
                "synth": {
                    "layers": [{"type": "osc", "wave": "sine", "level": 0.65}, {"type": "osc", "wave": "triangle", "semi": 12, "level": 0.35}],
                    "amp": "a=2ms d=180ms s=0.0 r=220ms",
                },
                "fx": [
                    "lpg kind=buchla292 strike=0.78 damp=0.28 res=0.52 ring=0.70 spread=0.74 mix=0.80",
                    "lpg kind=vactrolcomb strike=0.70 damp=0.34 res=0.56 ring=0.66 spread=0.78 mix=0.58",
                ],
            },
            "gain": "-7.4dB",
            "pan": -0.14,
            "score": l_buchla.score(END),
        },
        {
            "name": "adrenalinn_murf_arp",
            "patch": {
                "synth": {
                    "layers": [{"type": "osc", "wave": "saw", "detune": -5, "level": 0.55}, {"type": "osc", "wave": "saw", "detune": 5, "level": 0.55}],
                    "amp": "a=8ms d=140ms s=0.84 r=160ms",
                },
                "fx": ["murf kind=adrenalinn rate=0.54 res=0.70 shape=0.66 pattern=0.40 spread=0.80 mix=0.86"],
            },
            "gain": "-6.0dB",
            "pan": -0.30,
            "score": l_adrena.score(END),
        },
        {
            "name": "slicer_murf_chops",
            "patch": {
                "synth": {
                    "layers": [{"type": "osc", "wave": "pulse", "width": 0.42, "level": 0.60}, {"type": "osc", "wave": "saw", "semi": 12, "level": 0.40}],
                    "amp": "a=6ms d=120ms s=0.86 r=140ms",
                },
                "fx": ["murf kind=slicer rate=0.58 res=0.68 shape=0.74 pattern=0.62 spread=0.84 mix=0.86"],
            },
            "gain": "-5.6dB",
            "pan": 0.30,
            "score": l_slicer.score(END),
        },
        {
            "name": "eprom_linndrum",
            "patch": {
                "synth": {
                    "layers": [{"type": "eprom", "eprom": {"kind": "linndrum", "decay": "0.28s", "grit": 0.56, "spread": 0.45, "tune": 0.52, "filter": 0.78, "snap": 0.72}, "level": 0.84}],
                    "amp": "a=1ms d=220ms s=0.0 r=80ms",
                },
            },
            "gain": "-3.8dB",
            "pan": 0.0,
            "score": l_linn.score(END),
        },
        {
            "name": "eprom_tr707",
            "patch": {
                "synth": {
                    "layers": [{"type": "eprom", "eprom": {"kind": "tr707", "decay": "0.14s", "grit": 0.48, "spread": 0.55, "tune": 0.56, "filter": 0.84, "snap": 0.78}, "level": 0.74}],
                    "amp": "a=1ms d=110ms s=0.0 r=50ms",
                },
            },
            "gain": "-4.6dB",
            "pan": 0.18,
            "score": l_tr707.score(END),
        },
        {
            "name": "eprom_sp12",
            "patch": {
                "synth": {
                    "layers": [{"type": "eprom", "eprom": {"kind": "sp12", "decay": "0.26s", "grit": 0.68, "spread": 0.52, "tune": 0.46, "filter": 0.74, "snap": 0.70}, "level": 0.84}],
                    "amp": "a=1ms d=200ms s=0.0 r=80ms",
                },
            },
            "gain": "-4.2dB",
            "pan": -0.10,
            "score": l_sp12.score(END),
        },
        {
            "name": "eprom_dmx",
            "patch": {
                "synth": {
                    "layers": [{"type": "eprom", "eprom": {"kind": "dmx", "decay": "0.34s", "grit": 0.62, "spread": 0.48, "tune": 0.44, "filter": 0.70, "snap": 0.66}, "level": 0.82}],
                    "amp": "a=1ms d=260ms s=0.0 r=90ms",
                },
            },
            "gain": "-4.6dB",
            "pan": 0.0,
            "score": l_dmx.score(END),
        },
        {
            "name": "eprom_drumtraks",
            "patch": {
                "synth": {
                    "layers": [{"type": "eprom", "eprom": {"kind": "drumtraks", "decay": "0.26s", "grit": 0.60, "spread": 0.54, "tune": 0.54, "filter": 0.76, "snap": 0.74}, "level": 0.84}],
                    "amp": "a=1ms d=200ms s=0.0 r=80ms",
                },
            },
            "gain": "-4.0dB",
            "pan": 0.0,
            "score": l_dtraks.score(END),
        },
    ]

    return {
        "meta": {
            "artist": "chirpers",
            "album": "Demo Tape",
            "title": "G Major Motorik Carnival — Big-Band Brass, Virtual-Acoustic Synths, MuRF Funk & Fuzz",
            "track": 5,
            "year": 2026,
            "genre": "motorik carnival brass-funk",
        },
        "about": (
            "Demo Tape Track 5 (chirper-zero): G Major / E Harmonic Minor / Ab Lydian Krautrock-Motorik "
            "electro-carnival, 9/8 Aksak Balkan brass-fuzz funk, 148 bpm garage-fuzz & Latin fanfare, "
            "and 3/4 floating VariPhrase/Swell sanctuary showcasing all 40 live z96 + z97 modes."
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
                "gain gain=3.0dB",
                "filter kind=hp cutoff=55Hz",
                "filter kind=lowshelf cutoff=210Hz gain=-5.8dB",
                "filter kind=highshelf cutoff=3600Hz gain=7.4dB",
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
