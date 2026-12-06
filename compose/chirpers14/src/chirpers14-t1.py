#!/usr/bin/env python3
"""Generate chirpers14-t1 v11 'Daxophones, Spectral Echoes & Bent Octavers' (z81 pin a20ac1ed).

Showcase of ALL FOUR newly live z81 engines — friction (all 5 bowed idiophones), specdelay
(all 5 12-band frequency-dispersive spectral delay profiles), circuit (all 5 circuit-bent /
CMOS / R-2R hardware synths), and octaver (all 5 analog & polyphonic octave generators) —
across 7 contrasting rondo movements (464 beats, ~263 s), unified by the D-Dorian 'Atlas'
motif and written as songfmt-clean JSON:

  M1 (0..40b,    88 bpm 4/4): Bowed Nail Violin, Bronze Rim Halo & Spectral Smear Dawn —
                              friction:nailviolin singing through specdelay:smear mist,
                              friction:bowcymbal bronze halo, friction:apprehension dark
                              bowed steel rulers, warm circuit:r2r stepped-DAC chords
  M2 (40..104b,  96 bpm 4/4): Talking Daxophone, Spectral Rainbow & Boss OC-2 Sub-Groove —
                              friction:daxophone singing Atlas with live dax-block pitch
                              bend (-3..+4 st) & talking vowel formant (0.15 -> 0.88),
                              specdelay:rise & specdelay:fall (live time_ms & tilt),
                              octaver:oc2 -1/-2 sub bass, circuit:r2r comping, kick & snare
  M3 (104..168b, 112 bpm 4/4): Atari Punk Console, CMOS Lunetta, Octavia Fuzz & Spring-Drum Riot —
                              circuit:apc (live bend & starve) + circuit:lunetta XOR logic
                              blasted through octaver:octavia +1 rectifier fuzz, circuit:bent
                              ROM shards, friction:springdrum scraped spring percussion
                              through specdelay:prism ping-pong dispersion, punchy drums
  M4 (168..240b, 106 bpm 4/4): POG Polyphonic Cathedral, Mu-Tron Octave Divider & Spectral Bounce —
                              octaver:pog clean polyphonic -12/+12 st (live sub & up sweeps),
                              octaver:suborgan wide 12-string/organ stack, friction:daxophone
                              + nailviolin through specdelay:bounce & rise, octaver:mutron
                              funk sub+ringer bass, singing circuit:speak speech-chip formants
  M5 (240..288b, 122 bpm 3/4): Nail Violin, Circuit Speak & Spectral Prism 3/4 Waltz —
                              friction:nailviolin, daxophone & circuit:speak trading
                              ATLAS_WALTZ inside specdelay:prism L/R band cascades, supported
                              by octaver:pog chimes, circuit:r2r comping & octaver:oc2 bass
  M6 (288..352b, 102 bpm 4/4): Hushed Apprehension Engine, Bowed Cymbal & Spectral Smear Meditation —
                              intimate hushed bridge: friction:apprehension, bowcymbal & soft
                              springdrum floating through specdelay:smear & fall tails with
                              whisper-soft octaver:suborgan cathedral drone
  M7 (352..464b, 116 bpm 4/4): Grand Daxophone, Spectral Cascade, Circuit & Octaver Finale + Coda —
                              faithful M2 return (daxophone live bend/formant + specdelay
                              rise/fall + octaver:oc2 + circuit:r2r) launching into full
                              ALL-4 z81 Atlas climax (all 4 engines / 20 modes), resolving to
                              the hushed M1 Dawn Coda (nailviolin, bowcymbal, apprehension,
                              specdelay:smear, soft circuit:r2r).
"""

from __future__ import annotations

import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = ROOT / "songs" / "chirpers14-t1.yaml"

# Exact arithmetic form (beats)
B_M1 = 0
B_M2 = 40
B_M3 = 104
B_M4 = 168
B_M5 = 240
B_M6 = 288
B_M7 = 352
B_END = 464


class Lane:
    """Exact-beat score builder (notes, chords, rests, dynamics)."""

    def __init__(self) -> None:
        self.pos = 0.0
        self.toks: list[str] = []

    def seek(self, beat: float) -> None:
        gap = round(beat - self.pos, 6)
        if gap < -1e-6:
            raise ValueError(f"backward seek from {self.pos} to {beat}")
        if gap > 1e-6:
            self.toks.append(f"R/{gap:g}b")
            self.pos = beat

    def add(self, pitch: str, dur: float, vel: float | None = None) -> None:
        if pitch == "R":
            self.toks.append(f"R/{dur:g}b")
        elif vel is None:
            self.toks.append(f"{pitch}/{dur:g}b")
        else:
            self.toks.append(f"{pitch}/{dur:g}b@{vel:.2f}")
        self.pos = round(self.pos + dur, 6)

    def seq(self, items: list[tuple[str, float, float | None]]) -> None:
        for p, d, v in items:
            self.add(p, d, v)

    def finish(self) -> str:
        self.seek(B_END)
        return " ".join(self.toks)


def pts_list(pts: list[tuple[float, float]]) -> list[list[object]]:
    return [[f"{b:g}b", round(v, 3)] for b, v in pts]


ATLAS_A = [
    ("D4", 1.0, 0.84), ("F4", 0.5, 0.78), ("A4", 1.5, 0.90), ("G4", 1.0, 0.82),
    ("F4", 0.5, 0.78), ("E4", 0.5, 0.76), ("D4", 2.0, 0.84), ("C4", 1.0, 0.74),
]  # 8b
ATLAS_B = [
    ("A4", 1.0, 0.86), ("C5", 0.5, 0.82), ("D5", 1.5, 0.92), ("C5", 1.0, 0.84),
    ("A4", 0.5, 0.80), ("G4", 0.5, 0.78), ("F4", 1.0, 0.80), ("E4", 0.5, 0.76), ("D4", 1.5, 0.86),
]  # 8b
ATLAS_HIGH = [
    ("D5", 1.0, 0.84), ("F5", 0.5, 0.78), ("A5", 1.5, 0.88), ("G5", 1.0, 0.82),
    ("F5", 0.5, 0.78), ("E5", 0.5, 0.76), ("D5", 2.0, 0.84), ("C5", 1.0, 0.74),
]
ATLAS_WALTZ = [
    ("D4", 1.0, 0.84), ("F4", 0.5, 0.78), ("A4", 1.5, 0.90),
    ("G4", 1.0, 0.82), ("F4", 1.0, 0.78), ("E4", 1.0, 0.76),
    ("D4", 2.0, 0.84), ("C4", 1.0, 0.74),
    ("A4", 1.5, 0.88), ("G4", 0.5, 0.80), ("F4", 1.0, 0.82),
]  # 12b


def build_song() -> dict:
    # --- 1. z81 FRICTION BOWED IDIOPHONES (all 5 kinds) ---
    t_fr_daxo = Lane()       # Hans Reichel Daxophone (live dax bend + talking formant!) -> specdelay:rise
    t_fr_appr = Lane()       # Mark Korven Apprehension Engine -> specdelay:smear
    t_fr_cymb = Lane()       # Bowed B20 bronze cymbal rim halo
    t_fr_sprd = Lane()       # Bowed/scraped helical tension spring-drum -> specdelay:prism
    t_fr_nail = Lane()       # 1740 Johann Wilde Nail Violin -> specdelay:bounce

    # --- 2. z81 SPECDELAY DEDICATED PLUCK/PING SHOWCASES (rise/fall/prism/smear/bounce) ---
    t_sd_rise = Lane()       # specdelay-rise ascending 12-band rainbow pings
    t_sd_fall = Lane()       # specdelay-fall descending sparkling cascades
    t_sd_prism = Lane()      # specdelay-prism L/R golden-ratio ping-pong

    # --- 3. z81 CIRCUIT HARDWARE SYNTHS (all 5 topologies) ---
    t_ci_apc = Lane()        # 1980 Atari Punk Console dual-555 stepped-tone (live bend + starve!)
    t_ci_lunetta = Lane()    # CMOS XOR Lunetta -> octaver:octavia +1 rectifier fuzz!
    t_ci_bent = Lane()       # Battery-starved toy ROM shards
    t_ci_speak = Lane()      # Bent 1978 speech-chip formants (live vowel bend + starve!)
    t_ci_r2r = Lane()        # Warm vintage 5-bit R-2R resistor-ladder DAC chords

    # --- 4. z81 OCTAVER PEDAL SHOWCASES (all 5 topologies) ---
    t_oc_oc2 = Lane()        # 1982 Boss OC-2 -1/-2 analog sub-bass (live sub!)
    t_oc_mutron = Lane()     # 1972 Mu-Tron Octave Divider funk bass (sub + Ringer +1!)
    t_oc_pog = Lane()        # Clean polyphonic POG -12/+12 st chimes (live up & sub!)
    t_oc_suborgan = Lane()   # Stereo 12-string / pipe-organ stack cathedral drone & wall

    # --- 5. CLEAN PUNCHY DRUM ANCHOR ---
    t_kick = Lane()
    t_snare = Lane()

    # --- LIVE AUTOMATION LANES ---
    # Daxophone expressive curved-wood dax pitch bend (-3..+4 st) & talking vowel formant!
    daxo_bend_pts = [
        (0, 0.0), (40, 0.0), (48, 2.5), (56, -2.0), (68, 3.5), (80, -1.5), (96, 0.0),
        (168, 0.0), (192, 2.0), (216, -1.8), (240, 0.0), (264, 2.5), (288, 0.0),
        (352, 0.0), (368, 2.5), (384, -2.0), (408, 3.8), (432, 0.0), (464, 0.0),
    ]
    daxo_form_pts = [
        (0, 0.45), (40, 0.18), (56, 0.88), (72, 0.22), (90, 0.86), (104, 0.50),
        (168, 0.25), (204, 0.85), (240, 0.30), (272, 0.82), (288, 0.45),
        (352, 0.20), (376, 0.86), (404, 0.22), (424, 0.88), (464, 0.45),
    ]
    # Specdelay live time_ms (110..620 ms) & spectral tilt (-0.75..+0.80)!
    sd_time_pts = [
        (0, 245.0), (40, 125.0), (72, 565.0), (104, 205.0), (168, 165.0),
        (208, 545.0), (240, 225.0), (288, 405.0), (352, 145.0), (416, 585.0), (464, 305.0),
    ]
    sd_tilt_pts = [
        (0, -0.2), (40, -0.70), (68, 0.78), (96, -0.50), (168, -0.60),
        (204, 0.75), (240, 0.20), (288, -0.55), (352, -0.68), (412, 0.80), (464, -0.35),
    ]
    # Circuit APC/Speak live bend & battery-starve sag!
    apc_bend_pts = [
        (0, 0.35), (104, 0.18), (124, 0.86), (144, 0.26), (164, 0.90), (168, 0.35),
        (384, 0.22), (414, 0.88), (432, 0.35), (464, 0.35),
    ]
    apc_starve_pts = [
        (0, 0.10), (104, 0.08), (132, 0.62), (156, 0.18), (168, 0.10),
        (384, 0.12), (418, 0.58), (432, 0.10), (464, 0.10),
    ]
    speak_bend_pts = [
        (0, 0.40), (168, 0.15), (196, 0.85), (224, 0.22), (240, 0.18),
        (264, 0.86), (288, 0.40), (384, 0.20), (416, 0.88), (464, 0.40),
    ]
    # POG live upper-octave shimmer & sub-octave swell!
    pog_up_pts = [
        (0, 0.30), (168, 0.12), (198, 0.94), (222, 0.25), (240, 0.72),
        (272, 0.90), (288, 0.30), (384, 0.25), (416, 0.95), (464, 0.30),
    ]

    # =========================================================================
    # M1 (0..40b @ 88 bpm 4/4): Bowed Nail Violin, Bronze Rim Halo & Spectral Smear Dawn
    # =========================================================================
    t_fr_appr.seek(B_M1)
    for n in ["D2", "C2", "Bb1", "A1", "D2"]:
        t_fr_appr.add(n, 8.0, 0.52)

    t_fr_cymb.seek(B_M1)
    for n in ["D4", "A4", "F4", "C5", "D4"]:
        t_fr_cymb.add(n, 8.0, 0.50)

    t_ci_r2r.seek(B_M1)
    for ch in ["D3,A3,F4", "C3,G3,E4", "Bb2,F3,D4", "A2,E3,C4", "D3,A3,E4"]:
        t_ci_r2r.add(ch, 8.0, 0.52)

    t_fr_nail.seek(B_M1 + 4)
    t_fr_nail.seq([(p, d, round(v * 0.74, 2)) for p, d, v in ATLAS_A])  # 4..12
    t_fr_nail.seek(B_M1 + 20)
    t_fr_nail.seq([(p, d, round(v * 0.76, 2)) for p, d, v in ATLAS_B])  # 20..28

    t_sd_fall.seek(B_M1 + 12)
    t_sd_fall.seq([("A4", 2.0, 0.62), ("F4", 2.0, 0.56), ("D4", 4.0, 0.58)])
    t_sd_fall.seek(B_M1 + 28)
    t_sd_fall.seq([("A4", 2.0, 0.60), ("G4", 2.0, 0.56), ("F4", 2.0, 0.54), ("E4", 2.0, 0.50), ("D4", 4.0, 0.54)])

    # =========================================================================
    # M2 (40..104b @ 96 bpm 4/4): Talking Daxophone, Spectral Rainbow & Boss OC-2 Sub-Groove
    # =========================================================================
    m2_chords = [
        "D3,F3,A3,C4", "G3,B3,D4,F4", "C3,E3,G3,B3", "A2,E3,G3,C4",
        "D3,F3,A3,E4", "Bb2,F3,A3,D4", "G2,D3,F3,A3", "A2,E3,G3,C#4",
    ]
    m2_roots = ["D2", "G2", "C2", "A1", "D2", "Bb1", "G1", "A1"]

    t_ci_r2r.seek(B_M2)
    for ch in m2_chords:
        t_ci_r2r.seq([(ch, 1.5, 0.72), (ch, 1.5, 0.58), (ch, 1.0, 0.68), (ch, 2.0, 0.74), (ch, 2.0, 0.60)])

    t_fr_daxo.seek(B_M2)
    t_fr_daxo.seq(ATLAS_A)      # 40..48 (live curved-wood dax bend & talking formant!)
    t_fr_daxo.seek(B_M2 + 16)
    t_fr_daxo.seq(ATLAS_B)      # 56..64
    t_fr_daxo.seek(B_M2 + 32)
    t_fr_daxo.seq(ATLAS_A)      # 72..80
    t_fr_daxo.seek(B_M2 + 48)
    t_fr_daxo.seq(ATLAS_B)      # 88..96
    t_fr_daxo.seq([("G4", 1.5, 0.80), ("F4", 1.5, 0.78), ("D4", 5.0, 0.82)])

    t_sd_rise.seek(B_M2 + 8)
    t_sd_rise.seq(ATLAS_HIGH)   # 48..56 (ascending 12-band rainbow echoes!)
    t_sd_rise.seek(B_M2 + 24)
    t_sd_rise.seq(ATLAS_A)      # 64..72
    t_sd_rise.seek(B_M2 + 40)
    t_sd_rise.seq(ATLAS_HIGH)   # 80..88

    t_sd_fall.seek(B_M2)
    for _ in range(16):
        t_sd_fall.seq([("R", 1.0, None), ("D5", 0.5, 0.66), ("R", 1.5, None), ("A4", 0.5, 0.64), ("R", 0.5, None)])

    t_oc_oc2.seek(B_M2)
    for r in m2_roots:
        t_oc_oc2.seq([
            (r, 1.5, 0.88), (r, 0.5, 0.68), ("R", 0.5, None), (r, 1.0, 0.80), ("A2", 0.5, 0.74),
            (r, 1.5, 0.86), ("C3", 0.5, 0.72), ("G2", 1.0, 0.80), ("A2", 1.0, 0.82),
        ])

    t_kick.seek(B_M2)
    for _ in range(16):
        t_kick.seq([("D1", 0.75, 0.86), ("R", 0.25, None), ("D1", 1.0, 0.78), ("D1", 0.75, 0.84), ("R", 0.25, None), ("D1", 1.0, 0.80)])

    t_snare.seek(B_M2)
    for _ in range(16):
        t_snare.seq([("R", 1.0, None), ("D3", 1.0, 0.78), ("R", 1.0, None), ("D3", 1.0, 0.82)])

    # =========================================================================
    # M3 (104..168b @ 112 bpm 4/4): Atari Punk Console, CMOS Lunetta, Octavia Fuzz & Spring-Drum Riot
    # =========================================================================
    t_ci_apc.seek(B_M3)
    for ch in ["D3,A3", "C3,G3", "Bb2,F3", "A2,E3", "D3,A3", "G2,D3", "C3,G3", "A2,E3"]:
        t_ci_apc.seq([(ch, 1.5, 0.78), (ch, 1.5, 0.66), (ch, 1.0, 0.74), (ch, 2.0, 0.80), (ch, 2.0, 0.68)])

    t_ci_lunetta.seek(B_M3)
    t_ci_lunetta.seq(ATLAS_A)      # 104..112 (CMOS XOR -> Roger Mayer Octavia +1 fuzz!)
    t_ci_lunetta.seek(B_M3 + 16)
    t_ci_lunetta.seq(ATLAS_B)      # 120..128
    t_ci_lunetta.seek(B_M3 + 32)
    t_ci_lunetta.seq(ATLAS_A)      # 136..144
    t_ci_lunetta.seek(B_M3 + 48)
    t_ci_lunetta.seq(ATLAS_B)      # 152..160

    t_ci_bent.seek(B_M3 + 8)
    t_ci_bent.seq(ATLAS_B)         # 112..120 (battery-starved toy ROM shards!)
    t_ci_bent.seek(B_M3 + 24)
    t_ci_bent.seq(ATLAS_HIGH)      # 128..136
    t_ci_bent.seek(B_M3 + 40)
    t_ci_bent.seq(ATLAS_B)         # 144..152
    t_ci_bent.seek(B_M3 + 56)
    t_ci_bent.seq([("A4", 1.0, 0.82), ("G4", 1.0, 0.78), ("F4", 1.0, 0.76), ("E4", 1.0, 0.74), ("D4", 4.0, 0.80)])

    t_fr_sprd.seek(B_M3)
    for _ in range(16):
        t_fr_sprd.seq([("D2", 1.5, 0.76), ("A2", 1.0, 0.68), ("F2", 1.5, 0.74)])

    t_oc_mutron.seek(B_M3)
    for r in ["D2", "C2", "Bb1", "A1", "D2", "G1", "F1", "A1"]:
        t_oc_mutron.seq([
            (r, 1.5, 0.86), (r, 0.5, 0.72), ("A2", 1.0, 0.78), (r, 1.0, 0.80),
            (r, 1.5, 0.84), ("G2", 0.5, 0.70), ("F2", 1.0, 0.76), (r, 1.0, 0.82),
        ])

    t_kick.seek(B_M3)
    for _ in range(16):
        t_kick.seq([("D1", 1.0, 0.88), ("R", 1.0, None), ("D1", 0.75, 0.80), ("D1", 1.25, 0.86)])

    t_snare.seek(B_M3)
    for i in range(16):
        if i % 4 == 3:
            t_snare.seq([("R", 1.0, None), ("D3", 0.75, 0.86), ("D3", 0.25, 0.66), ("D3", 0.5, 0.76),
                         ("D3", 0.5, 0.82), ("D3", 0.5, 0.86), ("D3", 0.5, 0.90)])
        else:
            t_snare.seq([("R", 1.0, None), ("D3", 1.0, 0.84), ("R", 0.75, None), ("D3", 0.25, 0.62), ("D3", 1.0, 0.86)])

    # =========================================================================
    # M4 (168..240b @ 106 bpm 4/4): POG Polyphonic Cathedral, Mu-Tron Divider & Spectral Bounce
    # =========================================================================
    t_oc_pog.seek(B_M4)
    for ch in ["D3,A3,F4", "C3,G3,E4", "Bb2,F3,D4", "A2,E3,C4",
               "D3,A3,F4", "G2,D3,B3", "Bb2,F3,D4", "A2,E3,C#4", "D3,A3,D4"]:
        t_oc_pog.seq([(ch, 2.0, 0.78), (ch, 2.0, 0.68), (ch, 2.0, 0.82), (ch, 2.0, 0.70)])

    t_oc_suborgan.seek(B_M4)
    for ch in ["D3,A3", "C3,G3", "Bb2,F3", "A2,E3", "D3,A3", "G2,D3", "Bb2,F3", "A2,E3", "D3,A3"]:
        t_oc_suborgan.add(ch, 8.0, 0.64)

    t_fr_nail.seek(B_M4 + 8)
    t_fr_nail.seq(ATLAS_A)        # 176..184 (nailviolin through specdelay:bounce!)
    t_fr_nail.seq(ATLAS_B)        # 184..192
    t_fr_nail.seek(B_M4 + 32)
    t_fr_nail.seq(ATLAS_HIGH)     # 200..208
    t_fr_nail.seq(ATLAS_B)        # 208..216
    t_fr_nail.seek(B_M4 + 56)
    t_fr_nail.seq(ATLAS_HIGH)     # 224..232
    t_fr_nail.seq([("A5", 2.0, 0.84), ("G5", 2.0, 0.80), ("F5", 2.0, 0.78), ("D5", 2.0, 0.82)])

    t_ci_speak.seek(B_M4 + 16)
    t_ci_speak.seq(ATLAS_A)       # 184..192 (bent 1978 speech-chip formants!)
    t_ci_speak.seek(B_M4 + 40)
    t_ci_speak.seq(ATLAS_B)       # 208..216
    t_ci_speak.seek(B_M4 + 56)
    t_ci_speak.seq(ATLAS_A)       # 224..232

    t_oc_mutron.seek(B_M4)
    for r in ["D2", "C2", "Bb1", "A1", "D2", "G1", "Bb1", "A1", "D2"]:
        t_oc_mutron.seq([(r, 1.0, 0.86), (r, 1.0, 0.70), (r, 1.0, 0.84), (r, 1.0, 0.72),
                         (r, 1.0, 0.84), (r, 1.0, 0.70), (r, 1.0, 0.82), ("A2", 1.0, 0.76)])

    t_kick.seek(B_M4)
    for _ in range(18):
        t_kick.seq([("D1", 1.0, 0.90), ("D1", 1.0, 0.84), ("D1", 1.0, 0.88), ("D1", 0.5, 0.82), ("D1", 0.5, 0.70)])

    t_snare.seek(B_M4)
    for _ in range(18):
        t_snare.seq([("R", 1.0, None), ("D3", 1.0, 0.86), ("R", 1.0, None), ("D3", 1.0, 0.88)])

    # =========================================================================
    # M5 (240..288b @ 122 bpm 3/4): Nail Violin, Circuit Speak & Spectral Prism 3/4 Waltz
    # =========================================================================
    waltz_chords = [
        "D3,F3,A3", "C3,E3,G3", "Bb2,D3,F3", "A2,E3,G3",
        "D3,F3,A3", "G2,D3,B3", "C3,G3,E4", "A2,E3,C#4",
    ]
    t_ci_r2r.seek(B_M5)
    for ch in waltz_chords:
        t_ci_r2r.seq([(ch, 1.0, 0.70), (ch, 0.5, 0.54), (ch, 1.5, 0.66), (ch, 1.0, 0.72), (ch, 0.5, 0.56), (ch, 1.5, 0.68)])

    t_fr_nail.seek(B_M5)
    t_fr_nail.seq(ATLAS_WALTZ)      # 240..252
    t_fr_nail.seek(B_M5 + 24)
    t_fr_nail.seq(ATLAS_WALTZ)      # 264..276

    t_ci_speak.seek(B_M5 + 12)
    t_ci_speak.seq(ATLAS_WALTZ)     # 252..264
    t_ci_speak.seek(B_M5 + 36)
    t_ci_speak.seq([
        ("A4", 1.5, 0.80), ("G4", 1.5, 0.76), ("F4", 1.5, 0.78), ("E4", 1.5, 0.74),
        ("D4", 3.0, 0.82), ("A3", 3.0, 0.74),
    ])

    t_sd_prism.seek(B_M5)
    for _ in range(16):
        t_sd_prism.seq([("D5", 1.0, 0.70), ("A4", 1.0, 0.60), ("F4", 1.0, 0.64)])

    t_oc_pog.seek(B_M5)
    for ch in waltz_chords:
        t_oc_pog.add(ch, 6.0, 0.56)

    t_oc_oc2.seek(B_M5)
    for r in ["D2", "C2", "Bb1", "A1", "D2", "G1", "C2", "A1"]:
        t_oc_oc2.seq([(r, 1.0, 0.82), ("A2", 1.0, 0.68), ("F2", 1.0, 0.72), (r, 1.0, 0.80), ("G2", 1.0, 0.70), ("A2", 1.0, 0.74)])

    t_kick.seek(B_M5)
    for _ in range(16):
        t_kick.seq([("D1", 2.0, 0.78), ("D1", 1.0, 0.62)])

    # =========================================================================
    # M6 (288..352b @ 102 bpm 4/4): Hushed Apprehension Engine, Bowed Cymbal & Spectral Smear Meditation
    # =========================================================================
    t_fr_appr.seek(B_M6)
    for n in ["D2", "F2", "C2", "Bb1", "G1", "A1", "D2", "A1"]:
        t_fr_appr.add(n, 8.0, 0.48)

    t_fr_cymb.seek(B_M6)
    for n in ["D4", "A4", "G4", "F4", "E4", "A4", "D4", "C4"]:
        t_fr_cymb.add(n, 8.0, 0.46)

    t_oc_suborgan.seek(B_M6)
    for ch in ["D3,A3", "F3,C4", "C3,G3", "Bb2,F3", "G2,D3", "A2,E3", "D3,A3", "A2,E3"]:
        t_oc_suborgan.add(ch, 8.0, 0.40)

    t_fr_daxo.seek(B_M6 + 8)
    t_fr_daxo.seq([(p, d, round(v * 0.58, 2)) for p, d, v in ATLAS_A])  # 296..304
    t_fr_daxo.seek(B_M6 + 32)
    t_fr_daxo.seq([(p, d, round(v * 0.60, 2)) for p, d, v in ATLAS_B])  # 320..328

    t_fr_sprd.seek(B_M6 + 16)
    for n in ["D2", "A1", "G1", "D2", "A1", "D2"]:
        t_fr_sprd.add(n, 8.0, 0.42)

    # =========================================================================
    # M7 (352..464b @ 116 bpm 4/4): Grand Daxophone, Spectral Cascade, Circuit & Octaver Finale + Coda
    #   352..384 (32b): Faithful M2 Return
    #   384..432 (48b): Full ALL-4 z81 Atlas Climax
    #   432..464 (32b): Hushed M1 Dawn Coda
    # =========================================================================
    t_ci_r2r.seek(B_M7)
    for ch in m2_chords[:4] + ["D3,F3,A3,C4", "C3,E3,G3,B3", "Bb2,F3,A3,D4", "A2,E3,G3,C#4", "D3,F3,A3,D4", "D3,A3,D4,F4"]:
        t_ci_r2r.seq([(ch, 1.5, 0.72), (ch, 1.5, 0.58), (ch, 1.0, 0.68), (ch, 2.0, 0.74), (ch, 2.0, 0.60)])

    t_fr_daxo.seek(B_M7)
    t_fr_daxo.seq(ATLAS_A)       # 352..360 (exact M2 return!)
    t_fr_daxo.seek(B_M7 + 16)
    t_fr_daxo.seq(ATLAS_B)       # 368..376
    t_fr_daxo.seek(B_M7 + 32)
    t_fr_daxo.seq(ATLAS_A)       # 384..392 (climax!)
    t_fr_daxo.seq(ATLAS_B)       # 392..400
    t_fr_daxo.seq(ATLAS_HIGH)    # 400..408
    t_fr_daxo.seq(ATLAS_B)       # 408..416
    t_fr_daxo.seq([("A4", 2.0, 0.86), ("G4", 2.0, 0.82), ("F4", 2.0, 0.80), ("D4", 10.0, 0.84)])

    t_sd_rise.seek(B_M7 + 8)
    t_sd_rise.seq(ATLAS_HIGH)    # 360..368
    t_sd_rise.seek(B_M7 + 24)
    t_sd_rise.seq(ATLAS_A)       # 376..384

    t_oc_oc2.seek(B_M7)
    for r in m2_roots + ["D2", "D2"]:
        t_oc_oc2.seq([
            (r, 1.5, 0.88), (r, 0.5, 0.68), ("R", 0.5, None), (r, 1.0, 0.80), ("A2", 0.5, 0.74),
            (r, 1.5, 0.86), ("C3", 0.5, 0.72), ("G2", 1.0, 0.80), ("A2", 1.0, 0.82),
        ])

    t_kick.seek(B_M7)
    for _ in range(8):
        t_kick.seq([("D1", 0.75, 0.86), ("R", 0.25, None), ("D1", 1.0, 0.78), ("D1", 0.75, 0.84), ("R", 0.25, None), ("D1", 1.0, 0.80)])
    for _ in range(12):  # 384..432
        t_kick.seq([("D1", 1.0, 0.90), ("D1", 0.5, 0.72), ("R", 0.5, None), ("D1", 1.0, 0.88), ("D1", 0.5, 0.74), ("R", 0.5, None)])

    t_snare.seek(B_M7)
    for i in range(20):
        if i % 4 == 3:
            t_snare.seq([("R", 1.0, None), ("D3", 0.75, 0.88), ("D3", 0.25, 0.68), ("D3", 0.5, 0.76),
                         ("D3", 0.5, 0.84), ("D3", 0.5, 0.88), ("D3", 0.5, 0.92)])
        else:
            t_snare.seq([("R", 1.0, None), ("D3", 1.0, 0.86), ("R", 1.0, None), ("D3", 1.0, 0.88)])

    # 384..432 (48b): Full ALL-4 z81 Atlas Climax!
    t_oc_pog.seek(B_M7 + 32)
    for ch in ["D3,A3,F4", "C3,G3,E4", "Bb2,F3,D4", "A2,E3,C#4", "D3,A3,D4", "D3,A3,F4"]:
        t_oc_pog.seq([(ch, 2.0, 0.78), (ch, 2.0, 0.68), (ch, 2.0, 0.82), (ch, 2.0, 0.70)])

    t_oc_suborgan.seek(B_M7 + 32)
    for ch in ["D3,A3", "C3,G3", "Bb2,F3", "A2,E3", "D3,A3", "D3,A3"]:
        t_oc_suborgan.add(ch, 8.0, 0.64)

    t_ci_apc.seek(B_M7 + 32)
    for ch in ["D3,A3", "C3,G3", "Bb2,F3", "A2,E3", "D3,A3", "D3,F3"]:
        t_ci_apc.add(ch, 8.0, 0.64)

    t_ci_lunetta.seek(B_M7 + 48)
    t_ci_lunetta.seq(ATLAS_A)
    t_ci_lunetta.seq(ATLAS_B)
    t_ci_lunetta.seq(ATLAS_A)
    t_ci_lunetta.seq([("D5", 4.0, 0.82), ("A4", 4.0, 0.78)])

    t_ci_speak.seek(B_M7 + 32)
    t_ci_speak.seq(ATLAS_A)
    t_ci_speak.seq(ATLAS_B)
    t_ci_speak.seq(ATLAS_HIGH)
    t_ci_speak.seq(ATLAS_B)
    t_ci_speak.seq([("A4", 4.0, 0.82), ("F4", 4.0, 0.78), ("D4", 8.0, 0.80)])

    t_fr_sprd.seek(B_M7 + 32)
    for _ in range(12):
        t_fr_sprd.seq([("D2", 2.0, 0.72), ("A2", 2.0, 0.68)])

    t_sd_prism.seek(B_M7 + 32)
    for _ in range(12):
        t_sd_prism.seq([("D5", 1.0, 0.72), ("A4", 1.0, 0.64), ("F4", 1.0, 0.68), ("C5", 1.0, 0.66)])

    # Luminous Hushed M1 Dawn Coda (432..464 = 32b)
    t_fr_appr.seek(B_M7 + 80)
    for n in ["D2", "C2", "Bb1", "D2"]:
        t_fr_appr.add(n, 8.0, 0.36)

    t_fr_cymb.seek(B_M7 + 80)
    for n in ["D4", "A4", "F4", "D4"]:
        t_fr_cymb.add(n, 8.0, 0.38)

    t_fr_nail.seek(B_M7 + 80)
    t_fr_nail.seq([(p, d, round(v * 0.56, 2)) for p, d, v in ATLAS_A])
    t_fr_nail.seq([("A4", 4.0, 0.44), ("F4", 4.0, 0.40), ("D4", 16.0, 0.36)])

    t_ci_r2r.seek(B_M7 + 80)
    for ch in ["D3,A3,F4", "C3,G3,E4", "Bb2,F3,D4", "D3,A3,D4"]:
        t_ci_r2r.add(ch, 8.0, 0.38)

    return {
        "meta": {
            "artist": "chirpers",
            "album": "Demo Tape",
            "title": "Daxophones, Spectral Echoes & Bent Octavers",
            "track": 1,
            "year": 2026,
            "genre": "instrument demos (friction, specdelay, circuit, octaver)",
        },
        "about": (
            "chirpers14-t1 v11 'Daxophones, Spectral Echoes & Bent Octavers' (chirper-zero, "
            "Demo Tape Track 1, live z81 pin a20ac1ed): seven contrasting rondo movements showcasing "
            "all four newly live z81 engines — friction (daxophone, apprehension, bowcymbal, "
            "springdrum, nailviolin), specdelay (rise, fall, prism, smear, bounce), circuit "
            "(apc, lunetta, bent, speak, r2r), and octaver (oc2, octavia, mutron, pog, suborgan) — "
            "adding 10 libguard-clean additive library patches in friction-* and specdelay-*."
        ),
        "event_stable": True,
        "tempo": [
            {"at": f"{B_M1}b", "bpm": 88, "meter": "4/4"},
            {"at": f"{B_M2}b", "bpm": 96, "meter": "4/4"},
            {"at": f"{B_M3}b", "bpm": 112, "meter": "4/4"},
            {"at": f"{B_M4}b", "bpm": 106, "meter": "4/4"},
            {"at": f"{B_M5}b", "bpm": 122, "meter": "3/4"},
            {"at": f"{B_M6}b", "bpm": 102, "meter": "4/4"},
            {"at": f"{B_M7}b", "bpm": 116, "meter": "4/4"},
        ],
        "tracks": [
            # --- 1. z81 FRICTION BOWED IDIOPHONES (5 kinds; rosin kept warm 0.28..0.38!) ---
            {
                "name": "fric_daxophone_rise", "gain": "-2.5dB", "pan": -0.10,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "friction",
                            "friction": {
                                "kind": "daxophone", "bow": 0.68,
                                "bend": {"value": 0.0, "mod": [{"src": "auto.bn", "amount": 1.0}]},
                                "formant": {"value": 0.0, "mod": [{"src": "auto.fm", "amount": 1.0}]},
                                "rosin": 0.34, "body": 0.84, "decay": 0.68,
                            },
                        }],
                        "amp": "22ms 0 1 320ms",
                    },
                    "fx": [{
                        "type": "specdelay", "kind": "rise",
                        "time_ms": {"value": 15.0, "mod": [{"src": "auto.tm", "amount": 1.0}]},
                        "feedback": 0.54,
                        "tilt": {"value": 0.0, "mod": [{"src": "auto.tl", "amount": 1.0}]},
                        "spread": 0.82, "mix": 0.42,
                    }],
                },
                "auto": {
                    "bn": {"points": pts_list(daxo_bend_pts)},
                    "fm": {"points": pts_list(daxo_form_pts)},
                    "tm": {"points": pts_list(sd_time_pts)},
                    "tl": {"points": pts_list(sd_tilt_pts)},
                },
                "score": t_fr_daxo.finish(),
            },
            {
                "name": "fric_apprehension_smear", "gain": "-4dB", "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{"type": "friction", "friction": {"kind": "apprehension", "bow": 0.56, "bend": 0.0, "formant": 0.38, "rosin": 0.34, "body": 0.88, "decay": 0.84}}],
                        "amp": "65ms 0 1 1.2s",
                    },
                    "fx": ["specdelay kind=smear time_ms=340 feedback=0.62 tilt=-0.20 spread=0.84 mix=0.52"],
                },
                "score": t_fr_appr.finish(),
            },
            {"name": "fric_bowcymbal", "gain": "-5dB", "pan": 0.28, "patch": "friction-bowcymbal", "score": t_fr_cymb.finish()},
            {
                "name": "fric_springdrum_prism", "gain": "-3.5dB", "pan": -0.26,
                "patch": {
                    "synth": {
                        "layers": [{"type": "friction", "friction": {"kind": "springdrum", "bow": 0.70, "bend": 0.0, "formant": 0.46, "rosin": 0.36, "body": 0.86, "decay": 0.74}}],
                        "amp": "14ms 0 1 680ms",
                    },
                    "fx": ["specdelay kind=prism time_ms=280 feedback=0.56 tilt=0.05 spread=0.88 mix=0.46"],
                },
                "score": t_fr_sprd.finish(),
            },
            {
                "name": "fric_nailviolin_bounce", "gain": "-2.5dB", "pan": 0.16,
                "patch": {
                    "synth": {
                        "layers": [{"type": "friction", "friction": {"kind": "nailviolin", "bow": 0.64, "bend": 0.0, "formant": 0.58, "rosin": 0.28, "body": 0.82, "decay": 0.72}}],
                        "amp": "20ms 0 1 420ms",
                    },
                    "fx": ["specdelay kind=bounce time_ms=310 feedback=0.54 tilt=0.12 spread=0.84 mix=0.44"],
                },
                "score": t_fr_nail.finish(),
            },

            # --- 2. z81 SPECDELAY DEDICATED SHOWCASE PINGS ---
            {"name": "sd_rise_ping", "gain": "-3dB", "pan": -0.22, "patch": "specdelay-rise", "score": t_sd_rise.finish()},
            {"name": "sd_fall_ping", "gain": "-3.5dB", "pan": 0.24, "patch": "specdelay-fall", "score": t_sd_fall.finish()},
            {"name": "sd_prism_ping", "gain": "-3.5dB", "pan": -0.24, "patch": "specdelay-prism", "score": t_sd_prism.finish()},

            # --- 3. z81 CIRCUIT HARDWARE SYNTHS (5 topologies) ---
            {
                "name": "circ_apc", "gain": "-4.5dB", "pan": -0.20,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "circuit",
                            "circuit": {
                                "kind": "apc", "grit": 0.42, "spread": 0.74,
                                "bend": {"value": 0.0, "mod": [{"src": "auto.bn", "amount": 1.0}]},
                                "starve": {"value": 0.0, "mod": [{"src": "auto.st", "amount": 1.0}]},
                                "tone": 0.62,
                            },
                        }],
                        "amp": "6ms 0 1 260ms",
                    },
                },
                "auto": {
                    "bn": {"points": pts_list(apc_bend_pts)},
                    "st": {"points": pts_list(apc_starve_pts)},
                },
                "score": t_ci_apc.finish(),
            },
            {
                "name": "circ_lunetta_octavia", "gain": "-4dB", "pan": 0.22,
                "patch": {
                    "synth": {
                        "layers": [{"type": "circuit", "circuit": {"kind": "lunetta", "grit": 0.40, "spread": 0.68, "bend": 0.48, "starve": 0.14, "tone": 0.60}}],
                        "amp": "6ms 0 1 220ms",
                    },
                    "fx": ["octaver kind=octavia sub=0.20 up=0.82 tone=0.66 spread=0.74 mix=0.64"],
                },
                "score": t_ci_lunetta.finish(),
            },
            {
                "name": "circ_bent", "gain": "-5dB", "pan": -0.28,
                "patch": {
                    "synth": {
                        "layers": [{"type": "circuit", "circuit": {"kind": "bent", "grit": 0.48, "spread": 0.78, "bend": 0.52, "starve": 0.28, "tone": 0.58}}],
                        "amp": "8ms 0 1 280ms",
                    },
                    "fx": ["specdelay kind=fall time_ms=260 feedback=0.48 tilt=-0.10 spread=0.80 mix=0.40"],
                },
                "score": t_ci_bent.finish(),
            },
            {
                "name": "circ_speak", "gain": "-3dB", "pan": 0.14,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "circuit",
                            "circuit": {
                                "kind": "speak", "grit": 0.34, "spread": 0.66,
                                "bend": {"value": 0.0, "mod": [{"src": "auto.bn", "amount": 1.0}]},
                                "starve": 0.12, "tone": 0.70,
                            },
                        }],
                        "amp": "14ms 0 1 300ms",
                    },
                    "fx": ["specdelay kind=prism time_ms=240 feedback=0.46 tilt=0.10 spread=0.80 mix=0.34"],
                },
                "auto": {"bn": {"points": pts_list(speak_bend_pts)}},
                "score": t_ci_speak.finish(),
            },
            {
                "name": "circ_r2r", "gain": "-4dB", "pan": -0.18,
                "patch": {
                    "synth": {
                        "layers": [{"type": "circuit", "circuit": {"kind": "r2r", "grit": 0.28, "spread": 0.72, "bend": 0.36, "starve": 0.08, "tone": 0.64}}],
                        "amp": "12ms 0 1 520ms",
                    },
                    "fx": ["specdelay kind=smear time_ms=220 feedback=0.44 tilt=-0.15 spread=0.78 mix=0.32"],
                },
                "score": t_ci_r2r.finish(),
            },

            # --- 4. z81 OCTAVER PEDALS (oc2, mutron, pog, suborgan; octavia on lunetta above!) ---
            {
                "name": "oct_oc2_bass", "gain": "-2.5dB", "pan": 0.0,
                "patch": {
                    "synth": {"layers": [{"type": "osc", "wave": "saw", "level": 0.75}], "filters": [{"kind": "lp", "cutoff": "950Hz", "q": 1.1}], "amp": "6ms 0 1 280ms"},
                    "fx": ["octaver kind=oc2 sub=0.86 up=0.0 tone=0.58 sub2=0.34 spread=0.55 mix=0.72"],
                },
                "score": t_oc_oc2.finish(),
            },
            {
                "name": "oct_mutron_bass", "gain": "-2.5dB", "pan": 0.0,
                "patch": {
                    "synth": {"layers": [{"type": "osc", "wave": "saw", "level": 0.72}], "filters": [{"kind": "lp", "cutoff": "1200Hz", "q": 1.3}], "amp": "5ms 0 1 260ms"},
                    "fx": ["octaver kind=mutron sub=0.82 up=0.52 tone=0.66 sub2=0.28 spread=0.66 mix=0.70"],
                },
                "score": t_oc_mutron.finish(),
            },
            {
                "name": "oct_pog_chimes", "gain": "-3.5dB", "pan": 0.18,
                "patch": {
                    "synth": {"layers": [{"type": "pluck", "decay": "1.6s", "bright": 0.66}], "amp": "4ms 0 1 650ms"},
                    "fx": [
                        {
                            "type": "octaver", "kind": "pog", "sub": 0.68,
                            "up": {"value": 0.0, "mod": [{"src": "auto.up", "amount": 1.0}]},
                            "tone": 0.74, "sub2": 0.15, "spread": 0.84, "mix": 0.74,
                        },
                        "specdelay kind=bounce time_ms=280 feedback=0.46 tilt=0.15 spread=0.82 mix=0.36",
                    ],
                },
                "auto": {"up": {"points": pts_list(pog_up_pts)}},
                "score": t_oc_pog.finish(),
            },
            {
                "name": "oct_suborgan_wall", "gain": "-4.5dB", "pan": 0.0,
                "patch": {
                    "synth": {"layers": [{"type": "osc", "wave": "tri", "level": 0.70}], "amp": "45ms 0 1 900ms"},
                    "fx": ["octaver kind=suborgan sub=0.78 up=0.72 tone=0.68 sub2=0.38 spread=0.88 mix=0.78"],
                },
                "score": t_oc_suborgan.finish(),
            },

            # --- 5. CLEAN DRUM ANCHOR ---
            {
                "name": "kick", "gain": "-2dB", "pan": 0.0,
                "patch": {"synth": {"layers": [{"type": "drum", "decay": "460ms", "sweep": 1.6}], "amp": "1ms 0 1 400ms"}},
                "score": t_kick.finish(),
            },
            {
                "name": "snare", "gain": "-3dB", "pan": 0.06,
                "patch": {
                    "synth": {"layers": [{"type": "snare", "snare": {"kind": "snare", "wires": 0.82, "shell": 0.74, "damp": 0.16}}], "amp": "1ms 0 1 280ms"},
                    "fx": ["specdelay kind=smear time_ms=95 feedback=0.32 tilt=-0.10 spread=0.72 mix=0.22"],
                },
                "score": t_snare.finish(),
            },
        ],
        "master": {
            "gain": "-0.5dB",
            "fx": [
                "filter kind=hp cutoff=34Hz",
                "aura kind=pultec warmth=0.45 amount=0.34 freq=72Hz mix=0.42",
                "aura kind=iron warmth=0.42 amount=0.30 freq=160Hz mix=0.38",
                "aura kind=aphex warmth=0.38 amount=0.34 freq=3400Hz mix=0.40",
                "filter kind=lowshelf cutoff=180Hz gain=-2.6dB",
                "filter kind=highshelf cutoff=3800Hz gain=1.6dB",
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
