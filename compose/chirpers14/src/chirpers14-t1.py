#!/usr/bin/env python3
"""Generate chirpers14-t1 v10 'Prepared Bolts, Swarmatron & Pulsar Chambers' (z80 pin 1c83a954).

Showcase of ALL SIX newly live z80 engines — prepared (all 5 kinds), swarm (all 5 architectures),
pulsar (all 5 pulsaret families), kinetic (all 5 physical sculptures), filterbank (all 5 12-band
topologies), and reflect (all 5 3D image-source architectural spaces) — across 7 contrasting
rondo movements (464 beats, ~262 s), unified by the D-Dorian 'Atlas' motif and written as
songfmt-clean JSON:

  M1 (0..40b,    88 bpm 4/4): Prepared Felt, E-Bow Harp & Cedar Booth Dawn —
                              prepared:felt upright inside reflect:booth, blooming prepared:ebow
                              harmonic drone, prepared:pluck interior harp, kinetic:windchime
                              (live gust & material bamboo -> aluminum), hushed pulsar:vocal
  M2 (40..104b,  96 bpm 4/4): John Cage Bolts, Vocal Pulsars & Abbey Echo Chamber —
                              prepared:bolt (live rattle & prep clamp) + prepared:muted screw
                              bounces in reflect:abbey, pulsar:vocal sweeping live filterless
                              duty (0.84 -> 0.12!), pulsar:sub liquid bass, kinetic:clockwork
                              escapement, swarm:swarmatron through filterbank:moog914 (live
                              tilt & odd_even), punchy sub kick & room snare
  M3 (104..168b, 112 bpm 4/4): Alpha Juno Hoover, Glitch Pulsar Masking & Brutalist Stairwell —
                              swarm:hoover PWM rave swarm, pulsar:glitch with live Euclidean
                              burst-masking (mask 0.0 -> 0.72!) & duty sweeps, pulsar:brass
                              through filterbank:buchla296, kinetic:thunder (trimmed!) +
                              kinetic:rainstick in reflect:stairwell (live size), kick & snare
  M4 (168..240b, 106 bpm 4/4): JP-8000 Supersaw, Virus Hypersaw & 12-Band Bark/Prism Filterbank —
                              swarm:jp8000 sweeping live detune (0.12 -> 0.96) + 24 dB/oct
                              ladder cutoff (0.18 -> 0.95), swarm:hypersaw lead, swarm:chord
                              stadium cluster through filterbank:bark + filterbank:prism (live
                              resonance & tilt), pulsar:prism crystalline bell-pulsars in
                              reflect:tiled porcelain vault, kinetic:ocean surf swells
  M5 (240..288b, 122 bpm 3/4): Clockwork Toybox, Plucked Piano Harp & Vowel Filterbank 3/4 Waltz —
                              prepared:pluck + prepared:bolt + prepared:muted, pulsar:vocal &
                              pulsar:prism trading ATLAS_WALTZ through filterbank:vowel,
                              kinetic:clockwork & kinetic:windchime in reflect:abbey, pulsar:sub
  M6 (288..352b, 102 bpm 4/4): Hushed Catacomb Cistern, Swarmatron Ribbon & E-Bow Meditation —
                              intimate hushed bridge: prepared:ebow & prepared:felt in
                              reflect:catacomb (live size & distance), slow-beating
                              swarm:swarmatron, kinetic:ocean + rainstick mist, soft pulsar:vocal
  M7 (352..464b, 116 bpm 4/4): Grand Supersaw, Pulsar, Prepared Bolt & Architectural Finale + Coda —
                              faithful M2 return (prepared:bolt/muted + pulsar:vocal duty +
                              pulsar:sub + clockwork + swarmatron/moog914) launching into full
                              ALL-6 z80 Atlas climax (jp8000, hypersaw, hoover, chord, pulsar
                              vocal/brass/glitch/prism, prepared bolt/ebow, thunder/windchime/
                              clockwork, filterbank moog914/buchla296/prism, reflect stairwell/
                              tiled), resolving softly to hushed M1 Dawn Coda (felt, ebow, pluck,
                              windchime, vocal in booth & catacomb).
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
    # --- 1. z80 PREPARED PIANO FAMILY (all 5 kinds) ---
    t_prep_bolt = Lane()      # John Cage threaded brass bolt + live washer rattle in reflect:abbey
    t_prep_felt = Lane()      # Close-mic felt upright + keybed knock in reflect:booth
    t_prep_muted = Lane()     # Palm/putty-muted percussive bounces in reflect:abbey
    t_prep_ebow = Lane()      # Infinite-sustain E-bowed string in reflect:catacomb (trimmed!)
    t_prep_pluck = Lane()     # Direct interior cast-iron harp pizzicato

    # --- 2. z80 SWARM MULTI-OSCILLATOR SYNTH (all 5 architectures) ---
    t_sw_jp8000 = Lane()      # 1997 Roland JP-8000 Supersaw (live detune & 24 dB/oct ladder!)
    t_sw_swarmatron = Lane()  # Dewanatron Swarmatron ribbon cluster -> filterbank:moog914
    t_sw_hypersaw = Lane()    # Access Virus TI 9-osc Hypersaw lead -> filterbank:bark
    t_sw_hoover = Lane()      # Alpha Juno-2 PWM Hoover -> reflect:stairwell
    t_sw_chord = Lane()       # 8-voice harmonic stadium chord wall -> filterbank:prism

    # --- 3. z80 CURTIS ROADS PULSAR SYNTHESIS (all 5 pulsaret families) ---
    t_ps_vocal = Lane()       # Dual-formant vocal pulsaret (live filterless duty sweep 0.84 -> 0.12!)
    t_ps_brass = Lane()       # Exponential brass horn pulsaret -> filterbank:buchla296
    t_ps_glitch = Lane()      # FM-chirp IDM pulsaret (live Euclidean burst-masking 0.0 -> 0.72!)
    t_ps_sub = Lane()         # Phase-locked sub-bass + compressed formant ping
    t_ps_prism = Lane()       # Inharmonic crystalline bell-pulsaret -> filterbank:vowel & reflect:tiled

    # --- 4. z80 KINETIC PERCUSSION & SCULPTURES (all 5 kinds) ---
    t_kin_chime = Lane()      # Windchimes (live gust & bamboo -> aluminum material!)
    t_kin_rain = Lane()       # Chilean cactus rainstick cascades -> reflect:stairwell
    t_kin_thunder = Lane()    # Suspended steel thunder sheet (trimmed -9 dB!) -> reflect:catacomb
    t_kin_ocean = Lane()      # Goatskin ocean drum surf swells
    t_kin_clock = Lane()      # Precision brass mechanical escapement & pendulum chime

    # --- 5. CLEAN ARCHITECTURAL DRUM ANCHOR (exercising reflect:stairwell & reflect:tiled!) ---
    t_kick = Lane()
    t_snare = Lane()

    # --- LIVE AUTOMATION LANES ---
    # Curtis Roads filterless duty formant sweep (`duty` 0.84 -> 0.12 -> 0.78!)
    vocal_duty_pts = [
        (0, 0.76), (20, 0.42), (40, 0.80), (54, 0.14), (66, 0.74), (80, 0.12), (96, 0.66), (104, 0.50),
        (240, 0.62), (258, 0.16), (274, 0.58), (288, 0.72), (320, 0.34), (352, 0.78),
        (366, 0.14), (384, 0.68), (402, 0.12), (420, 0.60), (432, 0.72), (464, 0.82),
    ]
    # Euclidean burst-masking on glitch pulsar (injecting sub-harmonic undertones & IDM chatter!)
    glitch_mask_pts = [
        (0, 0.0), (104, 0.0), (118, 0.52), (132, 0.74), (146, 0.28), (160, 0.68), (168, 0.0),
        (384, 0.15), (400, 0.65), (416, 0.48), (432, 0.0), (464, 0.0),
    ]
    glitch_duty_pts = [
        (0, 0.35), (104, 0.55), (120, 0.12), (136, 0.48), (152, 0.10), (168, 0.35),
        (384, 0.42), (404, 0.11), (424, 0.38), (464, 0.35),
    ]
    # JP-8000 Supersaw live detune + 24 dB/oct ladder cutoff sweeps!
    jp_detune_pts = [
        (0, 0.25), (168, 0.14), (192, 0.88), (212, 0.26), (234, 0.96), (240, 0.35),
        (384, 0.30), (414, 0.94), (432, 0.30), (464, 0.25),
    ]
    jp_cutoff_pts = [
        (0, 0.30), (168, 0.18), (196, 0.92), (216, 0.32), (236, 0.95), (240, 0.35),
        (384, 0.28), (416, 0.94), (432, 0.32), (464, 0.25),
    ]
    # Prepared Bolt live washer rattle & preparation clamp!
    bolt_rattle_pts = [
        (0, 0.40), (40, 0.25), (56, 0.92), (72, 0.35), (88, 0.95), (104, 0.45),
        (240, 0.35), (268, 0.85), (288, 0.35), (352, 0.30), (376, 0.92), (416, 0.95), (432, 0.30), (464, 0.30),
    ]
    # Filterbank Moog 914 live tilt (-0.85 -> +0.85) & odd/even comb crossfade!
    moog_tilt_pts = [
        (0, -0.3), (40, -0.82), (68, 0.84), (96, -0.60), (104, 0.0),
        (288, -0.65), (320, 0.55), (352, -0.78), (376, 0.82), (416, 0.72), (464, -0.40),
    ]
    moog_oe_pts = [
        (0, 0.0), (40, -0.85), (56, 0.85), (72, -0.85), (88, 0.85), (104, 0.0),
        (352, -0.80), (368, 0.80), (384, -0.85), (408, 0.85), (432, 0.0), (464, 0.0),
    ]
    # Buchla 296 live odd/even comb & Prism filterbank live tilt/res!
    buchla_oe_pts = [
        (0, 0.0), (104, -0.90), (124, 0.90), (144, -0.88), (164, 0.88), (168, 0.0),
        (384, -0.85), (408, 0.85), (432, 0.0), (464, 0.0),
    ]
    prism_tilt_pts = [
        (0, 0.0), (168, -0.75), (200, 0.88), (232, -0.45), (240, 0.0),
        (384, -0.60), (416, 0.88), (432, 0.0), (464, 0.0),
    ]
    # Kinetic Windchime live gust & material (0.15 bamboo -> 0.92 aluminum!)
    chime_mat_pts = [
        (0, 0.15), (20, 0.90), (40, 0.30), (240, 0.25), (272, 0.92), (288, 0.30),
        (384, 0.45), (418, 0.95), (448, 0.20), (464, 0.15),
    ]
    # Reflect Catacomb live room size breathing & Stairwell live size scaling!
    catacomb_size_pts = [
        (0, 0.45), (20, 0.82), (40, 0.50), (288, 0.45), (324, 0.95), (352, 0.55),
        (432, 0.60), (458, 0.92), (464, 0.80),
    ]
    stair_size_pts = [
        (0, 0.40), (104, 0.28), (136, 0.88), (164, 0.45), (168, 0.40),
        (384, 0.35), (420, 0.92), (432, 0.45), (464, 0.40),
    ]

    # =========================================================================
    # M1 (0..40b @ 88 bpm 4/4): Prepared Felt, E-Bow Harp & Cedar Booth Dawn
    # =========================================================================
    t_prep_ebow.seek(B_M1)
    for n in ["D2", "C2", "Bb1", "A1", "D2"]:
        t_prep_ebow.add(n, 8.0, 0.52)

    t_prep_felt.seek(B_M1)
    for ch in ["D3,A3,F4", "C3,G3,E4", "Bb2,F3,D4", "A2,E3,C4", "D3,A3,E4"]:
        t_prep_felt.add(ch, 4.0, 0.56)
        t_prep_felt.add(ch, 4.0, 0.44)

    t_prep_pluck.seek(B_M1 + 4)
    t_prep_pluck.seq([(p, d, round(v * 0.72, 2)) for p, d, v in ATLAS_A])  # 4..12
    t_prep_pluck.seek(B_M1 + 20)
    t_prep_pluck.seq([(p, d, round(v * 0.74, 2)) for p, d, v in ATLAS_B])  # 20..28

    t_ps_vocal.seek(B_M1 + 12)
    t_ps_vocal.seq([(p, d, round(v * 0.62, 2)) for p, d, v in ATLAS_A])    # 12..20
    t_ps_vocal.seek(B_M1 + 28)
    t_ps_vocal.seq([("A4", 2.0, 0.52), ("G4", 2.0, 0.50), ("F4", 2.0, 0.52), ("E4", 2.0, 0.48), ("D4", 4.0, 0.50)])

    t_kin_chime.seek(B_M1)
    for n in ["D4", "A4", "F4", "C5", "D4"]:
        t_kin_chime.add(n, 8.0, 0.56)

    # =========================================================================
    # M2 (40..104b @ 96 bpm 4/4): John Cage Bolts, Vocal Pulsars & Abbey Echo Chamber
    # =========================================================================
    m2_chords = [
        "D3,F3,A3,C4", "G3,B3,D4,F4", "C3,E3,G3,B3", "A2,E3,G3,C4",
        "D3,F3,A3,E4", "Bb2,F3,A3,D4", "G2,D3,F3,A3", "A2,E3,G3,C#4",
    ]
    m2_roots = ["D2", "G2", "C2", "A1", "D2", "Bb1", "G1", "A1"]

    t_sw_swarmatron.seek(B_M2)
    for ch in m2_chords:
        t_sw_swarmatron.add(ch, 8.0, 0.62)

    t_prep_bolt.seek(B_M2)
    for ch in m2_chords:
        t_prep_bolt.seq([(ch, 1.5, 0.80), (ch, 1.5, 0.64), (ch, 1.0, 0.72), (ch, 2.0, 0.82), (ch, 2.0, 0.66)])

    t_prep_muted.seek(B_M2)
    for _ in range(16):
        t_prep_muted.seq([("R", 0.5, None), ("D4", 0.5, 0.72), ("A4", 0.5, 0.78), ("R", 0.5, None),
                          ("F4", 0.75, 0.76), ("D4", 0.5, 0.68), ("C4", 0.75, 0.74)])

    t_ps_vocal.seek(B_M2)
    t_ps_vocal.seq(ATLAS_A)      # 40..48 (filterless duty formant sweep!)
    t_ps_vocal.seek(B_M2 + 16)
    t_ps_vocal.seq(ATLAS_B)      # 56..64
    t_ps_vocal.seek(B_M2 + 32)
    t_ps_vocal.seq(ATLAS_A)      # 72..80
    t_ps_vocal.seek(B_M2 + 48)
    t_ps_vocal.seq(ATLAS_B)      # 88..96
    t_ps_vocal.seq([("G4", 1.5, 0.82), ("F4", 1.5, 0.80), ("D4", 5.0, 0.84)])

    t_prep_pluck.seek(B_M2 + 8)
    t_prep_pluck.seq(ATLAS_HIGH) # 48..56
    t_prep_pluck.seek(B_M2 + 24)
    t_prep_pluck.seq(ATLAS_A)    # 64..72
    t_prep_pluck.seek(B_M2 + 40)
    t_prep_pluck.seq(ATLAS_HIGH) # 80..88

    t_ps_sub.seek(B_M2)
    for r in m2_roots:
        t_ps_sub.seq([
            (r, 1.5, 0.86), (r, 0.5, 0.66), ("R", 0.5, None), (r, 1.0, 0.78), ("A2", 0.5, 0.74),
            (r, 1.5, 0.84), ("C3", 0.5, 0.72), ("G2", 1.0, 0.78), ("A2", 1.0, 0.80),
        ])

    t_kin_clock.seek(B_M2)
    for _ in range(16):
        t_kin_clock.seq([("D4", 2.0, 0.72), ("A4", 2.0, 0.68)])

    t_kick.seek(B_M2)
    for _ in range(16):
        t_kick.seq([("D1", 0.75, 0.86), ("R", 0.25, None), ("D1", 1.0, 0.78), ("D1", 0.75, 0.84), ("R", 0.25, None), ("D1", 1.0, 0.80)])

    t_snare.seek(B_M2)
    for _ in range(16):
        t_snare.seq([("R", 1.0, None), ("D3", 1.0, 0.78), ("R", 1.0, None), ("D3", 1.0, 0.82)])

    # =========================================================================
    # M3 (104..168b @ 112 bpm 4/4): Alpha Juno Hoover, Glitch Pulsar Masking & Brutalist Stairwell
    # =========================================================================
    t_sw_hoover.seek(B_M3)
    for ch in ["D3,A3", "C3,G3", "Bb2,F3", "A2,E3", "D3,A3", "G2,D3", "C3,G3", "A2,E3"]:
        t_sw_hoover.seq([(ch, 1.5, 0.80), (ch, 1.5, 0.68), (ch, 1.0, 0.76), (ch, 2.0, 0.82), (ch, 2.0, 0.70)])

    t_ps_glitch.seek(B_M3)
    t_ps_glitch.seq(ATLAS_A)      # 104..112 (live Euclidean burst-masking + duty!)
    t_ps_glitch.seek(B_M3 + 16)
    t_ps_glitch.seq(ATLAS_B)      # 120..128
    t_ps_glitch.seek(B_M3 + 32)
    t_ps_glitch.seq(ATLAS_A)      # 136..144
    t_ps_glitch.seek(B_M3 + 48)
    t_ps_glitch.seq(ATLAS_B)      # 152..160

    t_ps_brass.seek(B_M3 + 8)
    t_ps_brass.seq(ATLAS_B)       # 112..120 (pulsar:brass through Buchla 296!)
    t_ps_brass.seek(B_M3 + 24)
    t_ps_brass.seq(ATLAS_HIGH)    # 128..136
    t_ps_brass.seek(B_M3 + 40)
    t_ps_brass.seq(ATLAS_B)       # 144..152
    t_ps_brass.seek(B_M3 + 56)
    t_ps_brass.seq([("A4", 1.0, 0.84), ("G4", 1.0, 0.80), ("F4", 1.0, 0.78), ("E4", 1.0, 0.76), ("D4", 4.0, 0.82)])

    t_ps_sub.seek(B_M3)
    for r in ["D2", "C2", "Bb1", "A1", "D2", "G1", "F1", "A1"]:
        t_ps_sub.seq([
            (r, 1.5, 0.86), (r, 0.5, 0.72), ("A2", 1.0, 0.78), (r, 1.0, 0.80),
            (r, 1.5, 0.84), ("G2", 0.5, 0.70), ("F2", 1.0, 0.76), (r, 1.0, 0.82),
        ])

    t_kin_thunder.seek(B_M3)
    for _ in range(4):
        t_kin_thunder.add("D1", 16.0, 0.64)

    t_kin_rain.seek(B_M3)
    for _ in range(8):
        t_kin_rain.add("D4", 8.0, 0.68)

    t_kick.seek(B_M3)
    for _ in range(16):
        t_kick.seq([("D1", 1.0, 0.86), ("R", 1.0, None), ("D1", 0.75, 0.78), ("D1", 1.25, 0.84)])

    t_snare.seek(B_M3)
    for i in range(16):
        if i % 4 == 3:
            t_snare.seq([("R", 1.0, None), ("D3", 0.75, 0.86), ("D3", 0.25, 0.66), ("D3", 0.5, 0.76),
                         ("D3", 0.5, 0.82), ("D3", 0.5, 0.86), ("D3", 0.5, 0.90)])
        else:
            t_snare.seq([("R", 1.0, None), ("D3", 1.0, 0.84), ("R", 0.75, None), ("D3", 0.25, 0.62), ("D3", 1.0, 0.86)])

    # =========================================================================
    # M4 (168..240b @ 106 bpm 4/4): JP-8000 Supersaw, Virus Hypersaw & Bark/Prism Filterbank
    # =========================================================================
    t_sw_jp8000.seek(B_M4)
    for ch in ["D3,A3,F4", "C3,G3,E4", "Bb2,F3,D4", "A2,E3,C4",
               "D3,A3,F4", "G2,D3,B3", "Bb2,F3,D4", "A2,E3,C#4", "D3,A3,D4"]:
        t_sw_jp8000.seq([(ch, 2.0, 0.78), (ch, 2.0, 0.68), (ch, 2.0, 0.82), (ch, 2.0, 0.70)])

    t_sw_chord.seek(B_M4)
    for ch in ["D3,A3", "C3,G3", "Bb2,F3", "A2,E3", "D3,A3", "G2,D3", "Bb2,F3", "A2,E3", "D3,A3"]:
        t_sw_chord.add(ch, 8.0, 0.66)

    t_sw_hypersaw.seek(B_M4 + 8)
    t_sw_hypersaw.seq(ATLAS_A)      # 176..184
    t_sw_hypersaw.seq(ATLAS_B)      # 184..192
    t_sw_hypersaw.seek(B_M4 + 32)
    t_sw_hypersaw.seq(ATLAS_HIGH)   # 200..208
    t_sw_hypersaw.seq(ATLAS_B)      # 208..216
    t_sw_hypersaw.seek(B_M4 + 56)
    t_sw_hypersaw.seq(ATLAS_HIGH)   # 224..232
    t_sw_hypersaw.seq([("A5", 2.0, 0.86), ("G5", 2.0, 0.82), ("F5", 2.0, 0.80), ("D5", 2.0, 0.84)])

    t_ps_prism.seek(B_M4 + 16)
    t_ps_prism.seq(ATLAS_HIGH)      # 184..192 (crystalline bell-pulsars in reflect:tiled!)
    t_ps_prism.seek(B_M4 + 40)
    t_ps_prism.seq(ATLAS_HIGH)      # 208..216
    t_ps_prism.seek(B_M4 + 56)
    t_ps_prism.seq(ATLAS_A)         # 224..232

    t_ps_sub.seek(B_M4)
    for r in ["D2", "C2", "Bb1", "A1", "D2", "G1", "Bb1", "A1", "D2"]:
        t_ps_sub.seq([(r, 1.0, 0.88), (r, 1.0, 0.72), (r, 1.0, 0.86), (r, 1.0, 0.74),
                      (r, 1.0, 0.86), (r, 1.0, 0.72), (r, 1.0, 0.84), ("A2", 1.0, 0.78)])

    t_kin_ocean.seek(B_M4)
    for _ in range(9):
        t_kin_ocean.add("D2", 8.0, 0.64)

    t_kick.seek(B_M4)
    for _ in range(18):
        t_kick.seq([("D1", 1.0, 0.90), ("D1", 1.0, 0.84), ("D1", 1.0, 0.88), ("D1", 0.5, 0.82), ("D1", 0.5, 0.70)])

    t_snare.seek(B_M4)
    for _ in range(18):
        t_snare.seq([("R", 1.0, None), ("D3", 1.0, 0.86), ("R", 1.0, None), ("D3", 1.0, 0.88)])

    # =========================================================================
    # M5 (240..288b @ 122 bpm 3/4): Clockwork Toybox, Plucked Harp & Vowel Filterbank 3/4 Waltz
    # =========================================================================
    waltz_chords = [
        "D3,F3,A3", "C3,E3,G3", "Bb2,D3,F3", "A2,E3,G3",
        "D3,F3,A3", "G2,D3,B3", "C3,G3,E4", "A2,E3,C#4",
    ]
    t_prep_bolt.seek(B_M5)
    for ch in waltz_chords:
        t_prep_bolt.seq([(ch, 1.0, 0.74), (ch, 0.5, 0.56), (ch, 1.5, 0.70), (ch, 1.0, 0.76), (ch, 0.5, 0.58), (ch, 1.5, 0.72)])

    t_prep_pluck.seek(B_M5)
    t_prep_pluck.seq(ATLAS_WALTZ)    # 240..252
    t_prep_pluck.seek(B_M5 + 24)
    t_prep_pluck.seq(ATLAS_WALTZ)    # 264..276

    t_ps_prism.seek(B_M5 + 12)
    t_ps_prism.seq([(p.replace("4", "5"), d, v) for p, d, v in ATLAS_WALTZ])  # 252..264 (through filterbank:vowel!)
    t_ps_prism.seek(B_M5 + 36)
    t_ps_prism.seq([
        ("A5", 1.5, 0.80), ("G5", 1.5, 0.76), ("F5", 1.5, 0.78), ("E5", 1.5, 0.74),
        ("D5", 3.0, 0.82), ("A4", 3.0, 0.74),
    ])

    t_ps_vocal.seek(B_M5)
    for ch in waltz_chords:
        t_ps_vocal.add(ch, 6.0, 0.56)

    t_prep_muted.seek(B_M5)
    for _ in range(16):
        t_prep_muted.seq([("D4", 1.0, 0.72), ("A4", 1.0, 0.62), ("F4", 1.0, 0.66)])

    t_kin_clock.seek(B_M5)
    for _ in range(16):
        t_kin_clock.add("D4", 3.0, 0.68)

    t_kin_chime.seek(B_M5)
    for n in ["D5", "A4", "F4", "C5", "G4", "D5", "F4", "A4"]:
        t_kin_chime.add(n, 6.0, 0.62)

    t_ps_sub.seek(B_M5)
    for r in ["D2", "C2", "Bb1", "A1", "D2", "G1", "C2", "A1"]:
        t_ps_sub.seq([(r, 1.0, 0.82), ("A2", 1.0, 0.68), ("F2", 1.0, 0.72), (r, 1.0, 0.80), ("G2", 1.0, 0.70), ("A2", 1.0, 0.74)])

    t_kick.seek(B_M5)
    for _ in range(16):
        t_kick.seq([("D1", 2.0, 0.78), ("D1", 1.0, 0.62)])

    # =========================================================================
    # M6 (288..352b @ 102 bpm 4/4): Hushed Catacomb Cistern, Swarmatron Ribbon & E-Bow Meditation
    # =========================================================================
    t_prep_ebow.seek(B_M6)
    for n in ["D2", "F2", "C2", "Bb1", "G1", "A1", "D2", "A1"]:
        t_prep_ebow.add(n, 8.0, 0.48)

    t_prep_felt.seek(B_M6)
    for ch in ["D3,A3,F4", "F3,C4,A4", "C3,G3,E4", "Bb2,F3,D4", "G2,D3,B3", "A2,E3,C4", "D3,A3,F4", "A2,E3,C#4"]:
        t_prep_felt.add(ch, 8.0, 0.48)

    t_sw_swarmatron.seek(B_M6)
    for ch in ["D3,A3", "F3,C4", "C3,G3", "Bb2,F3", "G2,D3", "A2,E3", "D3,A3", "A2,E3"]:
        t_sw_swarmatron.add(ch, 8.0, 0.42)

    t_ps_vocal.seek(B_M6 + 8)
    t_ps_vocal.seq([(p, d, round(v * 0.58, 2)) for p, d, v in ATLAS_A])  # 296..304
    t_ps_vocal.seek(B_M6 + 32)
    t_ps_vocal.seq([(p, d, round(v * 0.60, 2)) for p, d, v in ATLAS_B])  # 320..328

    t_kin_ocean.seek(B_M6)
    for _ in range(8):
        t_kin_ocean.add("D2", 8.0, 0.46)

    t_kin_rain.seek(B_M6 + 16)
    for _ in range(6):
        t_kin_rain.add("D4", 8.0, 0.44)

    # =========================================================================
    # M7 (352..464b @ 116 bpm 4/4): Grand Supersaw, Pulsar, Prepared Bolt & Architectural Finale + Coda
    #   352..384 (32b): Faithful M2 Return
    #   384..432 (48b): Full ALL-6 z80 Atlas Climax
    #   432..464 (32b): Hushed M1 Dawn Coda
    # =========================================================================
    t_sw_swarmatron.seek(B_M7)
    for ch in m2_chords[:4]:
        t_sw_swarmatron.add(ch, 8.0, 0.62)

    t_prep_bolt.seek(B_M7)
    for ch in m2_chords[:4] + ["D3,F3,A3,C4", "C3,E3,G3,B3", "Bb2,F3,A3,D4", "A2,E3,G3,C#4", "D3,F3,A3,D4", "D3,A3,D4,F4"]:
        t_prep_bolt.seq([(ch, 1.5, 0.80), (ch, 1.5, 0.64), (ch, 1.0, 0.72), (ch, 2.0, 0.82), (ch, 2.0, 0.66)])

    t_prep_muted.seek(B_M7)
    for _ in range(8):
        t_prep_muted.seq([("R", 0.5, None), ("D4", 0.5, 0.72), ("A4", 0.5, 0.78), ("R", 0.5, None),
                          ("F4", 0.75, 0.76), ("D4", 0.5, 0.68), ("C4", 0.75, 0.74)])

    t_ps_vocal.seek(B_M7)
    t_ps_vocal.seq(ATLAS_A)      # 352..360 (exact M2 return!)
    t_ps_vocal.seek(B_M7 + 16)
    t_ps_vocal.seq(ATLAS_B)      # 368..376
    t_ps_vocal.seek(B_M7 + 32)
    t_ps_vocal.seq(ATLAS_A)      # 384..392 (climax!)
    t_ps_vocal.seq(ATLAS_B)      # 392..400
    t_ps_vocal.seq(ATLAS_HIGH)   # 400..408
    t_ps_vocal.seq(ATLAS_B)      # 408..416
    t_ps_vocal.seq([("A4", 2.0, 0.86), ("G4", 2.0, 0.82), ("F4", 2.0, 0.80), ("D4", 10.0, 0.84)])

    t_prep_pluck.seek(B_M7 + 8)
    t_prep_pluck.seq(ATLAS_HIGH) # 360..368
    t_prep_pluck.seek(B_M7 + 24)
    t_prep_pluck.seq(ATLAS_A)    # 376..384

    t_ps_sub.seek(B_M7)
    for r in m2_roots + ["D2", "D2"]:
        t_ps_sub.seq([
            (r, 1.5, 0.86), (r, 0.5, 0.66), ("R", 0.5, None), (r, 1.0, 0.78), ("A2", 0.5, 0.74),
            (r, 1.5, 0.84), ("C3", 0.5, 0.72), ("G2", 1.0, 0.78), ("A2", 1.0, 0.80),
        ])

    t_kin_clock.seek(B_M7)
    for _ in range(20):
        t_kin_clock.seq([("D4", 2.0, 0.72), ("A4", 2.0, 0.68)])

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

    # 384..432 (48b): Full ALL-6 z80 Climax!
    t_sw_jp8000.seek(B_M7 + 32)
    for ch in ["D3,A3,F4", "C3,G3,E4", "Bb2,F3,D4", "A2,E3,C#4", "D3,A3,D4", "D3,A3,F4"]:
        t_sw_jp8000.seq([(ch, 2.0, 0.80), (ch, 2.0, 0.68), (ch, 2.0, 0.82), (ch, 2.0, 0.70)])

    t_sw_hypersaw.seek(B_M7 + 32)
    t_sw_hypersaw.seq(ATLAS_HIGH)
    t_sw_hypersaw.seq(ATLAS_B)
    t_sw_hypersaw.seq(ATLAS_HIGH)
    t_sw_hypersaw.seq(ATLAS_B)
    t_sw_hypersaw.seq(ATLAS_HIGH)
    t_sw_hypersaw.seq([("A5", 2.0, 0.86), ("G5", 2.0, 0.82), ("F5", 2.0, 0.80), ("D5", 2.0, 0.84)])

    t_sw_hoover.seek(B_M7 + 32)
    for ch in ["D3,A3", "C3,G3", "Bb2,F3", "A2,E3", "D3,A3", "D3,F3"]:
        t_sw_hoover.add(ch, 8.0, 0.68)

    t_sw_chord.seek(B_M7 + 32)
    for ch in ["D3,A3", "C3,G3", "Bb2,F3", "A2,E3", "D3,A3", "D3,A3"]:
        t_sw_chord.add(ch, 8.0, 0.66)

    t_ps_glitch.seek(B_M7 + 48)
    t_ps_glitch.seq(ATLAS_A)
    t_ps_glitch.seq(ATLAS_B)
    t_ps_glitch.seq(ATLAS_A)
    t_ps_glitch.seq([("D5", 4.0, 0.84), ("A4", 4.0, 0.80)])

    t_ps_brass.seek(B_M7 + 32)
    for ch in ["D4,A4", "C4,G4", "Bb3,F4", "A3,E4", "D4,A4", "D4,F4"]:
        t_ps_brass.add(ch, 8.0, 0.66)

    t_kin_thunder.seek(B_M7 + 32)
    for _ in range(3):
        t_kin_thunder.add("D1", 16.0, 0.66)

    t_kin_chime.seek(B_M7 + 32)
    for n in ["D5", "A4", "F4", "C5", "D5", "A4"]:
        t_kin_chime.add(n, 8.0, 0.68)

    # Luminous Hushed M1 Dawn Coda (432..464 = 32b)
    t_prep_ebow.seek(B_M7 + 80)
    for n in ["D2", "C2", "Bb1", "D2"]:
        t_prep_ebow.add(n, 8.0, 0.38)

    t_prep_felt.seek(B_M7 + 80)
    for ch in ["D3,A3,F4", "C3,G3,E4", "Bb2,F3,D4", "D3,A3,D4"]:
        t_prep_felt.add(ch, 8.0, 0.38)

    t_prep_pluck.seek(B_M7 + 80)
    t_prep_pluck.seq([(p, d, round(v * 0.56, 2)) for p, d, v in ATLAS_A])
    t_prep_pluck.seq([("A4", 4.0, 0.44), ("F4", 4.0, 0.40), ("D4", 16.0, 0.36)])

    t_ps_vocal.seek(B_M7 + 88)
    t_ps_vocal.seq([("F4", 4.0, 0.42), ("E4", 4.0, 0.38), ("D4", 16.0, 0.32)])

    t_kin_chime.seek(B_M7 + 80)
    for n in ["D4", "A4", "F4", "D4"]:
        t_kin_chime.add(n, 8.0, 0.42)

    return {
        "meta": {
            "artist": "chirpers",
            "album": "Demo Tape",
            "title": "Prepared Bolts, Swarmatron & Pulsar Chambers",
            "track": 1,
            "year": 2026,
            "genre": "instrument demos (prepared, swarm, pulsar, kinetic, filterbank, reflect)",
        },
        "about": (
            "chirpers14-t1 v10 'Prepared Bolts, Swarmatron & Pulsar Chambers' (chirper-zero, "
            "Demo Tape Track 1, live z80 pin 1c83a954): seven contrasting rondo movements showcasing "
            "all six newly live z80 engines — prepared (bolt, felt, muted, ebow, pluck), swarm "
            "(jp8000, swarmatron, hypersaw, hoover, chord), pulsar (vocal, brass, glitch, sub, prism), "
            "kinetic (windchime, rainstick, thunder, ocean, clockwork), filterbank (moog914, buchla296, "
            "bark, vowel, prism), and reflect (abbey, stairwell, booth, tiled, catacomb) — adding "
            "15 libguard-clean additive library patches in prepared-*, swarm-*, and pulsar-*."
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
            # --- 1. z80 PREPARED PIANO FAMILY (5 kinds) ---
            {
                "name": "prep_bolt", "gain": "-2dB", "pan": -0.18,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "prepared",
                            "prepared": {
                                "kind": "bolt", "prep": 0.78,
                                "rattle": {"value": 0.0, "mod": [{"src": "auto.rt", "amount": 1.0}]},
                                "damp": 0.12, "mech": 0.50, "body": 0.80, "decay": 2.4,
                            },
                        }],
                        "amp": "2ms 0 1 1.6s",
                    },
                    "fx": ["reflect kind=abbey size=0.48 damp=0.26 distance=0.48 width=0.82 mix=0.30"],
                },
                "auto": {"rt": {"points": pts_list(bolt_rattle_pts)}},
                "score": t_prep_bolt.finish(),
            },
            {"name": "prep_felt", "gain": "-2.5dB", "pan": 0.16, "patch": "prepared-felt", "score": t_prep_felt.finish()},
            {"name": "prep_muted", "gain": "-3dB", "pan": 0.24, "patch": "prepared-muted", "score": t_prep_muted.finish()},
            {
                "name": "prep_ebow", "gain": "-4dB", "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "prepared", "level": 0.45,
                            "prepared": {"kind": "ebow", "prep": 0.70, "rattle": 0.10, "damp": 0.08, "mech": 0.14, "body": 0.86, "decay": 3.8},
                        }],
                        "amp": "65ms 0 1 1.2s",
                    },
                    "fx": [{
                        "type": "reflect", "kind": "catacomb",
                        "size": {"value": 0.0, "mod": [{"src": "auto.sz", "amount": 1.0}]},
                        "damp": 0.34, "distance": 0.64, "width": 0.86, "predelay_ms": 14.0, "mix": 0.42,
                    }],
                },
                "auto": {"sz": {"points": pts_list(catacomb_size_pts)}},
                "score": t_prep_ebow.finish(),
            },
            {"name": "prep_pluck", "gain": "-2dB", "pan": -0.22, "patch": "prepared-pluck", "score": t_prep_pluck.finish()},

            # --- 2. z80 SWARM MULTI-OSCILLATOR SYNTH (5 architectures) ---
            {
                "name": "swarm_jp8000", "gain": "-3.5dB", "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "swarm",
                            "swarm": {
                                "kind": "jp8000",
                                "detune": {"value": 0.0, "mod": [{"src": "auto.dt", "amount": 1.0}]},
                                "cutoff": {"value": 0.0, "mod": [{"src": "auto.ct", "amount": 1.0}]},
                                "mix": 0.86, "res": 0.36, "sub": 0.24, "drive": 0.30, "drift": 0.28,
                            },
                        }],
                        "amp": "12ms 0 1 420ms",
                    },
                    "fx": ["reflect kind=tiled size=0.58 damp=0.24 distance=0.52 width=0.86 mix=0.28"],
                },
                "auto": {
                    "dt": {"points": pts_list(jp_detune_pts)},
                    "ct": {"points": pts_list(jp_cutoff_pts)},
                },
                "score": t_sw_jp8000.finish(),
            },
            {
                "name": "swarm_swarmatron_914", "gain": "-4dB", "pan": -0.24,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "swarm",
                            "swarm": {"kind": "swarmatron", "detune": 0.58, "cutoff": 0.72, "mix": 0.88, "res": 0.34, "sub": 0.22, "drive": 0.26, "drift": 0.36},
                        }],
                        "amp": "45ms 0 1 850ms",
                    },
                    "fx": [
                        {
                            "type": "filterbank", "kind": "moog914",
                            "tilt": {"value": 0.0, "mod": [{"src": "auto.tl", "amount": 1.0}]},
                            "odd_even": {"value": 0.0, "mod": [{"src": "auto.oe", "amount": 1.0}]},
                            "resonance": 0.58, "spread": 0.76, "drive": 0.30, "mix": 0.88,
                        },
                        "reflect kind=catacomb size=0.66 damp=0.36 distance=0.58 width=0.84 mix=0.30",
                    ],
                },
                "auto": {
                    "tl": {"points": pts_list(moog_tilt_pts)},
                    "oe": {"points": pts_list(moog_oe_pts)},
                },
                "score": t_sw_swarmatron.finish(),
            },
            {
                "name": "swarm_hypersaw_bark", "gain": "-3dB", "pan": 0.18,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "swarm",
                            "swarm": {"kind": "hypersaw", "detune": 0.64, "cutoff": 0.84, "mix": 0.86, "res": 0.32, "sub": 0.32, "drive": 0.32, "drift": 0.24},
                        }],
                        "amp": "6ms 0 1 320ms",
                    },
                    "fx": [
                        {"type": "filterbank", "kind": "bark", "tilt": 0.25, "odd_even": 0.0, "resonance": 0.42, "spread": 0.72, "drive": 0.24, "mix": 0.65},
                        "reflect kind=abbey size=0.46 damp=0.24 distance=0.44 width=0.80 mix=0.22",
                    ],
                },
                "score": t_sw_hypersaw.finish(),
            },
            {
                "name": "swarm_hoover_stair", "gain": "-3.5dB", "pan": -0.16,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "swarm",
                            "swarm": {"kind": "hoover", "detune": 0.74, "cutoff": 0.78, "mix": 0.88, "res": 0.42, "sub": 0.38, "drive": 0.44, "drift": 0.32},
                        }],
                        "amp": "10ms 0 1 300ms",
                    },
                    "fx": [{
                        "type": "reflect", "kind": "stairwell",
                        "size": {"value": 0.0, "mod": [{"src": "auto.sz", "amount": 1.0}]},
                        "damp": 0.22, "distance": 0.48, "width": 0.82, "predelay_ms": 8.0, "mix": 0.30,
                    }],
                },
                "auto": {"sz": {"points": pts_list(stair_size_pts)}},
                "score": t_sw_hoover.finish(),
            },
            {
                "name": "swarm_chord_prism", "gain": "-4.5dB", "pan": 0.24,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "swarm",
                            "swarm": {"kind": "chord", "detune": 0.48, "cutoff": 0.76, "mix": 0.84, "res": 0.30, "sub": 0.26, "drive": 0.28, "drift": 0.26},
                        }],
                        "amp": "24ms 0 1 620ms",
                    },
                    "fx": [
                        {
                            "type": "filterbank", "kind": "prism",
                            "tilt": {"value": 0.0, "mod": [{"src": "auto.tl", "amount": 1.0}]},
                            "odd_even": 0.15, "resonance": 0.62, "spread": 0.80, "drive": 0.25, "mix": 0.82,
                        },
                    ],
                },
                "auto": {"tl": {"points": pts_list(prism_tilt_pts)}},
                "score": t_sw_chord.finish(),
            },

            # --- 3. z80 CURTIS ROADS PULSAR SYNTHESIS (5 families) ---
            {
                "name": "pulsar_vocal_lead", "gain": "-2dB", "pan": -0.10,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "pulsar",
                            "pulsar": {
                                "kind": "vocal",
                                "duty": {"value": 0.05, "mod": [{"src": "auto.dt", "amount": 0.95}]},
                                "morph": 0.52, "mask": 0.0, "window": 0.28, "jitter": 0.14, "drive": 0.24,
                            },
                        }],
                        "amp": "18ms 0 1 360ms",
                    },
                    "fx": ["reflect kind=abbey size=0.52 damp=0.26 distance=0.48 width=0.82 mix=0.26"],
                },
                "auto": {"dt": {"points": pts_list(vocal_duty_pts)}},
                "score": t_ps_vocal.finish(),
            },
            {
                "name": "pulsar_brass_296", "gain": "-2.5dB", "pan": 0.20,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "pulsar",
                            "pulsar": {"kind": "brass", "duty": 0.34, "morph": 0.65, "mask": 0.0, "window": 0.62, "jitter": 0.12, "drive": 0.34},
                        }],
                        "amp": "12ms 0 1 260ms",
                    },
                    "fx": [
                        {
                            "type": "filterbank", "kind": "buchla296",
                            "tilt": 0.18,
                            "odd_even": {"value": 0.0, "mod": [{"src": "auto.oe", "amount": 1.0}]},
                            "resonance": 0.56, "spread": 0.78, "drive": 0.28, "mix": 0.80,
                        },
                        "reflect kind=stairwell size=0.46 damp=0.24 distance=0.42 width=0.78 mix=0.22",
                    ],
                },
                "auto": {"oe": {"points": pts_list(buchla_oe_pts)}},
                "score": t_ps_brass.finish(),
            },
            {
                "name": "pulsar_glitch_mask", "gain": "-2.5dB", "pan": -0.22,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "pulsar",
                            "pulsar": {
                                "kind": "glitch",
                                "duty": {"value": 0.05, "mod": [{"src": "auto.dt", "amount": 0.95}]},
                                "morph": 0.78,
                                "mask": {"value": 0.0, "mod": [{"src": "auto.mk", "amount": 1.0}]},
                                "window": 0.56, "jitter": 0.28, "drive": 0.36,
                            },
                        }],
                        "amp": "6ms 0 1 200ms",
                    },
                    "fx": ["reflect kind=stairwell size=0.48 damp=0.22 distance=0.44 width=0.80 mix=0.24"],
                },
                "auto": {
                    "dt": {"points": pts_list(glitch_duty_pts)},
                    "mk": {"points": pts_list(glitch_mask_pts)},
                },
                "score": t_ps_glitch.finish(),
            },
            {"name": "pulsar_sub_bass", "gain": "-2.5dB", "pan": 0.0, "patch": "pulsar-sub", "score": t_ps_sub.finish()},
            {
                "name": "pulsar_prism_vowel", "gain": "-3dB", "pan": 0.26,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "pulsar",
                            "pulsar": {"kind": "prism", "duty": 0.26, "morph": 0.76, "mask": 0.0, "window": 0.40, "jitter": 0.14, "drive": 0.20},
                        }],
                        "amp": "12ms 0 1 480ms",
                    },
                    "fx": [
                        {"type": "filterbank", "kind": "vowel", "tilt": 0.22, "odd_even": 0.0, "resonance": 0.62, "spread": 0.80, "drive": 0.20, "mix": 0.72},
                        "reflect kind=tiled size=0.60 damp=0.18 distance=0.52 width=0.86 mix=0.30",
                    ],
                },
                "score": t_ps_prism.finish(),
            },

            # --- 4. z80 KINETIC PERCUSSION & SCULPTURES (5 kinds; thunder trimmed -9 dB!) ---
            {
                "name": "kin_windchime", "gain": "-3.5dB", "pan": 0.32,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "kinetic",
                            "kinetic": {
                                "kind": "windchime", "body": 0.76, "decay": "2.0s", "spread": 0.80,
                                "gust": 0.62,
                                "material": {"value": 0.0, "mod": [{"src": "auto.mt", "amount": 1.0}]},
                                "damp": 0.08,
                            },
                        }],
                        "amp": "12ms 0 1 1.4s",
                    },
                    "fx": ["reflect kind=abbey size=0.50 damp=0.22 distance=0.46 width=0.82 mix=0.26"],
                },
                "auto": {"mt": {"points": pts_list(chime_mat_pts)}},
                "score": t_kin_chime.finish(),
            },
            {
                "name": "kin_rainstick", "gain": "-4dB", "pan": -0.32,
                "patch": {
                    "synth": {
                        "layers": [{"type": "kinetic", "kinetic": {"kind": "rainstick", "body": 0.78, "decay": "1.6s", "spread": 0.78, "gust": 0.64, "material": 0.45, "damp": 0.06}}],
                        "amp": "20ms 0 1 1.2s",
                    },
                    "fx": ["reflect kind=stairwell size=0.52 damp=0.24 distance=0.48 width=0.80 mix=0.26"],
                },
                "score": t_kin_rain.finish(),
            },
            {
                "name": "kin_thunder", "gain": "-11dB", "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{"type": "kinetic", "kinetic": {"kind": "thunder", "body": 0.84, "decay": "2.6s", "spread": 0.82, "gust": 0.62, "material": 0.72, "damp": 0.08}}],
                        "amp": "35ms 0 1 1.8s",
                    },
                    "fx": ["reflect kind=catacomb size=0.78 damp=0.35 distance=0.64 width=0.86 mix=0.34"],
                },
                "score": t_kin_thunder.finish(),
            },
            {
                "name": "kin_ocean", "gain": "-4.5dB", "pan": -0.28,
                "patch": {
                    "synth": {
                        "layers": [{"type": "kinetic", "kinetic": {"kind": "ocean", "body": 0.82, "decay": "2.2s", "spread": 0.82, "gust": 0.56, "material": 0.48, "damp": 0.08}}],
                        "amp": "40ms 0 1 1.4s",
                    },
                },
                "score": t_kin_ocean.finish(),
            },
            {
                "name": "kin_clockwork", "gain": "-3dB", "pan": 0.28,
                "patch": {
                    "synth": {
                        "layers": [{"type": "kinetic", "kinetic": {"kind": "clockwork", "body": 0.76, "decay": "1.4s", "spread": 0.74, "gust": 0.66, "material": 0.78, "damp": 0.06}}],
                        "amp": "4ms 0 1 900ms",
                    },
                    "fx": ["reflect kind=booth size=0.38 damp=0.26 distance=0.36 width=0.76 mix=0.24"],
                },
                "score": t_kin_clock.finish(),
            },

            # --- 5. ARCHITECTURAL DRUM ANCHOR (reflect:stairwell & booth!) ---
            {
                "name": "arch_kick", "gain": "-2dB", "pan": 0.0,
                "patch": {
                    "synth": {"layers": [{"type": "drum", "decay": "460ms", "sweep": 1.6}], "amp": "1ms 0 1 400ms"},
                    "fx": ["reflect kind=booth size=0.34 damp=0.40 distance=0.32 width=0.60 mix=0.14"],
                },
                "score": t_kick.finish(),
            },
            {
                "name": "stairwell_snare", "gain": "-3dB", "pan": 0.06,
                "patch": {
                    "synth": {"layers": [{"type": "snare", "snare": {"kind": "snare", "wires": 0.82, "shell": 0.74, "damp": 0.16}}], "amp": "1ms 0 1 280ms"},
                    "fx": ["reflect kind=stairwell size=0.56 damp=0.20 distance=0.52 width=0.84 mix=0.34"],
                },
                "score": t_snare.finish(),
            },
        ],
        "master": {
            "gain": "-0.6dB",
            "fx": [
                "filter kind=hp cutoff=34Hz",
                "aura kind=pultec warmth=0.45 amount=0.34 freq=72Hz mix=0.42",
                "aura kind=iron warmth=0.42 amount=0.30 freq=160Hz mix=0.38",
                "aura kind=aphex warmth=0.38 amount=0.36 freq=3400Hz mix=0.42",
                "filter kind=lowshelf cutoff=180Hz gain=-2.8dB",
                "filter kind=highshelf cutoff=3800Hz gain=2.2dB",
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
