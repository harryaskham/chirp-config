#!/usr/bin/env python3
"""Generate chirpers14-t1 v7 'Through-Zero Jets, Dispersed Berimbau & Stone Chimes' (z77 pin 495976da).

Showcase of all eight newly live z77 features (bbd, disperse, jawharp, litho, upright, auxperc,
mandolin, aura) across 7 contrasting rondo movements (464 beats, ~263.5 s), unified by the
D-Dorian 'Atlas' motif and written as songfmt-clean JSON:
  M1 (0..40b,    88 bpm 4/4): Yakut Steppe & Crystal Stone — jawharp (vargan live vowel overtone
                              sweeps + breath, khomus 8.5 Hz flutter drone, danmoi brass shimmer),
                              litho (stone lithophone + Baschet cristal live wet-finger bow),
                              upright double bass (live pizz -> arco bow)
  M2 (40..104b,  96 bpm 4/4): Abbey Road Through-Zero & Dimension-D Lounge — bbd (1979 Dimension-D
                              Rhodes, 1974 ARP Solina 3-phase ensemble, 1966 Abbey Road through-zero
                              negative tape flanger on guitar), upright (Jaco fretless live bend &
                              mwah), auxperc (cabasa) + jazz brush & dispersed sub kick
  M3 (104..168b, 112 bpm 4/4): Bahia Capoeira & Neapolitan Tremolo — jawharp (berimbau live belly
                              gourd vowel wah + dobrão coin chiado buzz, mouthbow), auxperc (Samba
                              cuica live thumb bend whoops, guiro live notch scrape), mandolin
                              (Gibson F-5 live alternating tremolo, Greek bouzouki), upright guimbri
  M4 (168..240b, 106 bpm 4/4): Liquid Laser Dispersion & Electric Mistress Jet — disperse (48-stage
                              laser all-pass on TB-303 sweeping live freq/pinch, helical spring
                              snare chirps, 3D holographic prism steel-guitar plucks, sub kick),
                              bbd (1976 Electric Mistress bipolar jet flanger on DX7, Juno BBD bass),
                              aura (dbx120 subharmonic chest bass)
  M5 (240..288b, 122 bpm 3/4): Mediterranean & Andean 3/4 Scherzo — mandolin (charango + F-5),
                              litho (angklung live bamboo shake + crotales), auxperc (tambourine
                              live thumb-roll scrape), upright walking bass, danmoi, Solina BBD pad
  M6 (288..352b, 102 bpm 4/4): Yakut Steppe Return & Through-Zero Dream — faithful M1 return
                              (vargan, khomus, danmoi, lithophone, bowed cristal, upright) flowing
                              into through-zero tape-flanged guitar & holographic prism plucks
  M7 (352..464b, 116 bpm 4/4): 8-Feature Grand Atlas Finale & Coda — faithful M2 Dimension-D +
                              Solina + Fretless chorus return launching into the full 8-feature
                              Atlas climax (laser acid, spring snare, Electric Mistress DX,
                              berimbau, cuica, mandolin tremolo, lithophone, fretless), resolving
                              softly to the M1 vargan, khomus, danmoi & bowed cristal coda.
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
    # --- 1. JAWHARP FAMILY (5 kinds) ---
    t_vargan = Lane()        # Siberian forged-steel vargan (live vowel + breath!)
    t_khomus = Lane()        # Yakut 8.5 Hz flutter-tongue bass drone
    t_danmoi = Lane()        # Vietnamese hammered-brass split-reed lip harp
    t_berimbau = Lane()      # Brazilian Capoeira wire & gourd bow (live belly wah + coin chiado!)
    t_mouthbow = Lane()      # Mouth-resonated wooden bow

    # --- 2. BBD THROUGH-ZERO & ANALOG ENSEMBLE FAMILY (5 modes) ---
    t_tzero_gtr = Lane()     # Abbey Road through-zero negative tape flanger (live depth/fb!)
    t_solina_pad = Lane()    # 1974 ARP Solina 3-phase triple-BBD ensemble
    t_mistress_dx = Lane()   # 1976 Electric Mistress bipolar jet flanger on DX7 (live feedback!)
    t_dim_rhodes = Lane()    # 1979 Roland Dimension-D SDD-320 Rhodes
    t_juno_bass = Lane()     # 1982 Roland Juno-60 / CE-1 anti-phase BBD bass

    # --- 3. DISPERSE 48-STAGE WAVE-DISPERSION FAMILY (4 modes) ---
    t_laser_acid = Lane()    # TB-303 through disperse:laser (live freq 220..2400 Hz + pinch!)
    t_spring_snare = Lane()  # Supraphonic snare through disperse:spring chirps
    t_prism_pluck = Lane()   # Steel guitar burst through disperse:prism 3D stereo
    t_sub_kick = Lane()      # Maple kick through disperse:sub + aura:dbx120 chest sub

    # --- 4. CHIRPER-ONE z77 FAMILIES (litho, upright, auxperc, mandolin, aura) ---
    t_litho = Lane()         # Dan da stone lithophone
    t_cristal = Lane()       # Baschet Cristal (live wet-finger bow!)
    t_angklung = Lane()      # Sundanese bamboo angklung (live shake!)
    t_upright = Lane()       # Double bass (live pizz -> bow arco!)
    t_fretless = Lane()      # Jaco fretless bass (live mwah + bend!)
    t_guimbri = Lane()       # Moroccan Gnawa camel-skin bass
    t_cuica = Lane()         # Brazilian Samba cuica (live thumb bend whoops!)
    t_guiro = Lane()         # Cuban notched gourd guiro (live scrape!)
    t_tamb = Lane()          # Tambourine (live thumb-roll scrape!)
    t_cabasa = Lane()        # Afuche steel-bead cabasa
    t_mandolin = Lane()      # Gibson F-5 mandolin (live alternating tremolo!)
    t_bouzouki = Lane()      # Greek pear-body octave bouzouki
    t_charango = Lane()      # Andean 10-string charango

    # --- LIVE AUTOMATION LANES ---
    vargan_vowel_pts = [
        (0, 0.12), (8, 0.78), (16, 0.25), (24, 0.92), (32, 0.35), (40, 0.18),
        (288, 0.15), (296, 0.84), (304, 0.30), (312, 0.94), (320, 0.28),
        (432, 0.22), (444, 0.82), (456, 0.18), (464, 0.12),
    ]
    vargan_breath_pts = [
        (0, 0.35), (12, 0.76), (24, 0.45), (36, 0.82), (40, 0.30),
        (288, 0.40), (308, 0.80), (320, 0.35), (432, 0.45), (452, 0.70), (464, 0.25),
    ]
    berim_vowel_pts = [
        (0, 0.40), (104, 0.10), (112, 0.88), (120, 0.14), (128, 0.92),
        (136, 0.18), (144, 0.90), (152, 0.12), (160, 0.86), (168, 0.40),
        (384, 0.16), (396, 0.90), (408, 0.20), (420, 0.94), (432, 0.30), (464, 0.30),
    ]
    berim_buzz_pts = [
        (0, 0.50), (104, 0.18), (116, 0.86), (128, 0.22), (140, 0.92),
        (152, 0.20), (164, 0.88), (168, 0.50), (384, 0.30), (408, 0.92), (432, 0.40), (464, 0.40),
    ]
    tzero_depth_pts = [
        (0, 0.50), (40, 0.40), (64, 0.94), (88, 0.72), (104, 0.50),
        (320, 0.45), (336, 0.96), (352, 0.65), (400, 0.94), (432, 0.50), (464, 0.45),
    ]
    mistress_fb_pts = [
        (0, 0.40), (168, -0.78), (196, 0.78), (220, -0.84), (240, 0.60),
        (384, -0.80), (408, 0.82), (432, 0.35), (464, 0.30),
    ]
    laser_freq_pts = [
        (0, 100.0), (168, 0.0), (188, 760.0), (208, 1980.0), (224, 120.0), (236, 2380.0),
        (240, 200.0), (384, 60.0), (408, 1730.0), (424, 2280.0), (432, 140.0), (464, 100.0),
    ]
    laser_pinch_pts = [
        (0, 0.70), (168, 0.68), (200, 0.92), (232, 0.94), (240, 0.70),
        (384, 0.78), (416, 0.94), (464, 0.70),
    ]
    cristal_bow_pts = [
        (0, 0.55), (20, 0.92), (40, 0.40), (288, 0.60), (316, 0.94), (352, 0.45),
        (432, 0.68), (456, 0.88), (464, 0.40),
    ]
    upright_bow_pts = [
        (0, 0.72), (24, 0.88), (40, 0.0), (240, 0.0), (288, 0.74), (320, 0.86),
        (352, 0.0), (432, 0.78), (464, 0.60),
    ]
    fretless_bend_pts = [
        (0, 0.0), (46, 0.6), (48, 0.0), (62, -0.7), (64, 0.0), (78, 0.8), (80, 0.0),
        (94, -0.6), (96, 0.0), (358, 0.7), (360, 0.0), (374, -0.6), (376, 0.0),
        (406, 0.8), (408, 0.0), (464, 0.0),
    ]
    cuica_bend_pts = [
        (0, 0.0), (104, -2.5), (108, 3.8), (112, -2.0), (116, 4.2), (120, -2.8),
        (124, 3.5), (128, -1.5), (136, 4.5), (144, -2.5), (152, 4.0), (160, -2.0), (168, 0.0),
        (384, -2.0), (392, 4.2), (400, -2.4), (408, 4.6), (416, -2.0), (424, 3.8), (432, 0.0), (464, 0.0),
    ]
    mando_trem_pts = [
        (0, 0.0), (104, 0.15), (120, 0.86), (136, 0.25), (152, 0.90), (168, 0.0),
        (240, 0.35), (264, 0.88), (288, 0.0), (384, 0.40), (408, 0.92), (432, 0.0), (464, 0.0),
    ]
    tamb_scrape_pts = [
        (0, 0.15), (240, 0.20), (256, 0.88), (272, 0.30), (284, 0.92), (288, 0.15), (464, 0.15),
    ]

    # =========================================================================
    # M1 (0..40b @ 88 bpm 4/4): Yakut Steppe & Crystal Stone (intimate dynamic hush!)
    # =========================================================================
    t_khomus.seek(B_M1)
    for n in ["D2", "D2", "C2", "A1", "D2"]:
        t_khomus.add(n, 8.0, 0.44)

    t_vargan.seek(B_M1)
    for _ in range(10):  # 40b gentle Siberian jaw-harp pulse with sweeping vowel overtones
        t_vargan.seq([("D2", 1.5, 0.52), ("D2", 0.5, 0.38), ("D2", 1.0, 0.46), ("D2", 1.0, 0.42)])

    t_danmoi.seek(B_M1 + 8)
    t_danmoi.seq([(p, d, round(v * 0.62, 2)) for p, d, v in ATLAS_A])  # 8..16
    t_danmoi.seek(B_M1 + 20)
    t_danmoi.seq([(p, d, round(v * 0.62, 2)) for p, d, v in ATLAS_B])  # 20..28
    t_danmoi.seek(B_M1 + 32)
    t_danmoi.seq([("A4", 2.0, 0.48), ("G4", 2.0, 0.44), ("F4", 2.0, 0.46), ("D4", 2.0, 0.42)])

    t_litho.seek(B_M1 + 4)
    for n in ["D5", "A5", "F5", "C5", "A4", "D5", "E5", "A5", "D5"]:
        t_litho.add(n, 4.0, 0.46)

    t_cristal.seek(B_M1)
    for ch in ["D4,A4", "C4,G4", "Bb3,F4", "A3,E4", "D4,F4"]:
        t_cristal.add(ch, 8.0, 0.42)

    t_upright.seek(B_M1)
    for n in ["D2", "C2", "Bb1", "A1", "D2"]:
        t_upright.add(n, 8.0, 0.46)

    # =========================================================================
    # M2 (40..104b @ 96 bpm 4/4): Abbey Road Through-Zero & Dimension-D Lounge
    # =========================================================================
    m2_chords = [
        "D3,F3,A3,C4", "G3,B3,D4,F4", "C3,E3,G3,B3", "A2,E3,G3,C4",
        "D3,F3,A3,E4", "Bb2,F3,A3,D4", "G2,D3,F3,A3", "A2,E3,G3,C#4",
    ]
    m2_roots = ["D2", "G2", "C2", "A1", "D2", "Bb1", "G1", "A1"]

    t_dim_rhodes.seek(B_M2)
    for ch in m2_chords:
        t_dim_rhodes.add(ch, 3.0, 0.76)
        t_dim_rhodes.add(ch, 1.0, 0.58)
        t_dim_rhodes.add(ch, 2.5, 0.80)
        t_dim_rhodes.add(ch, 1.5, 0.62)

    t_solina_pad.seek(B_M2 + 8)
    for ch in m2_chords[1:]:
        t_solina_pad.add(ch, 8.0, 0.68)

    t_tzero_gtr.seek(B_M2 + 16)
    t_tzero_gtr.seq(ATLAS_A)  # 56..64 (Through-zero tape flange jet sweep!)
    t_tzero_gtr.seek(B_M2 + 32)
    t_tzero_gtr.seq(ATLAS_B)  # 72..80
    t_tzero_gtr.seek(B_M2 + 48)
    t_tzero_gtr.seq(ATLAS_A)  # 88..96

    t_fretless.seek(B_M2)
    for r in m2_roots:
        t_fretless.seq([
            (r, 1.5, 0.86), (r, 0.5, 0.66), ("R", 0.5, None), (r, 1.0, 0.78), ("A2", 0.5, 0.74),
            (r, 1.5, 0.84), ("C3", 0.5, 0.72), ("G2", 1.0, 0.78), ("A2", 1.0, 0.80),
        ])

    t_cabasa.seek(B_M2)
    for _ in range(16):  # 64b crisp syncopated Afuche 16th groove
        t_cabasa.seq([
            ("D4", 0.75, 0.78), ("D4", 0.25, 0.56), ("D4", 0.5, 0.74), ("D4", 0.5, 0.50),
            ("D4", 0.75, 0.82), ("D4", 0.25, 0.60), ("D4", 0.5, 0.72), ("D4", 0.5, 0.58),
        ])

    t_sub_kick.seek(B_M2)
    for _ in range(16):
        t_sub_kick.seq([("D1", 0.75, 0.86), ("R", 0.25, None), ("D1", 1.0, 0.78), ("D1", 0.75, 0.84), ("R", 0.25, None), ("D1", 1.0, 0.80)])

    # =========================================================================
    # M3 (104..168b @ 112 bpm 4/4): Bahia Capoeira & Neapolitan Tremolo
    # =========================================================================
    t_berimbau.seek(B_M3)
    for _ in range(16):  # 64b authentic Toque de Angola Capoeira pattern!
        t_berimbau.seq([
            ("G2", 0.5, 0.68), ("G2", 0.5, 0.86), ("A2", 1.0, 0.92),
            ("G2", 0.5, 0.64), ("A2", 0.75, 0.88), ("G2", 0.75, 0.76),
        ])

    t_mouthbow.seek(B_M3 + 16)
    for _ in range(12):  # 48b counter-rhythm mouthbow
        t_mouthbow.seq([("D2", 1.0, 0.76), ("R", 0.5, None), ("A2", 1.0, 0.72), ("F2", 1.5, 0.74)])

    t_cuica.seek(B_M3)
    for _ in range(16):  # 64b singing Samba cuica whoops!
        t_cuica.seq([
            ("R", 0.5, None), ("D3", 0.5, 0.76), ("A3", 0.5, 0.84), ("R", 0.5, None),
            ("F3", 0.75, 0.82), ("D3", 0.5, 0.70), ("G3", 0.75, 0.86),
        ])

    t_guiro.seek(B_M3)
    for _ in range(16):
        t_guiro.seq([("D4", 1.0, 0.72), ("D4", 0.5, 0.58), ("D4", 0.5, 0.66), ("D4", 1.0, 0.76), ("R", 1.0, None)])

    t_mandolin.seek(B_M3)
    t_mandolin.seq(ATLAS_A)      # 104..112
    t_mandolin.seek(B_M3 + 16)
    t_mandolin.seq(ATLAS_B)      # 120..128 (tremolo bloom!)
    t_mandolin.seek(B_M3 + 32)
    t_mandolin.seq(ATLAS_HIGH)   # 136..144
    t_mandolin.seek(B_M3 + 48)
    t_mandolin.seq(ATLAS_B)      # 152..160
    t_mandolin.seq([("G4", 1.0, 0.82), ("F4", 1.0, 0.80), ("E4", 1.0, 0.78), ("D4", 5.0, 0.84)])

    t_bouzouki.seek(B_M3 + 8)
    t_bouzouki.seq(ATLAS_B)  # 112..120 (answering F-5!)
    t_bouzouki.seek(B_M3 + 24)
    t_bouzouki.seq(ATLAS_A)  # 128..136
    t_bouzouki.seek(B_M3 + 40)
    t_bouzouki.seq(ATLAS_A)  # 144..152
    t_bouzouki.seek(B_M3 + 56)
    t_bouzouki.seq([("D4", 1.0, 0.84), ("A4", 1.0, 0.86), ("F4", 1.0, 0.82), ("E4", 1.0, 0.78), ("D4", 4.0, 0.84)])

    t_guimbri.seek(B_M3)
    for r in ["D2", "C2", "Bb1", "A1", "D2", "G1", "F1", "A1"]:
        t_guimbri.seq([
            (r, 1.5, 0.86), (r, 0.5, 0.72), ("A2", 1.0, 0.78), (r, 1.0, 0.80),
            (r, 1.5, 0.84), ("G2", 0.5, 0.70), ("F2", 1.0, 0.76), (r, 1.0, 0.82),
        ])

    t_sub_kick.seek(B_M3)
    for _ in range(16):
        t_sub_kick.seq([("D1", 1.0, 0.82), ("R", 1.0, None), ("D1", 0.75, 0.74), ("D1", 1.25, 0.80)])

    # =========================================================================
    # M4 (168..240b @ 106 bpm 4/4): Liquid Laser Dispersion & Electric Mistress Jet
    #   Clean 2-half build (168..200 + 200..240) so structure stays crisp!
    # =========================================================================
    acid_bar_a = [
        ("D2", 0.5, 0.90), ("D2", 0.25, 0.52), ("D3", 0.5, 0.86), ("F2", 0.25, 0.50),
        ("A2", 0.5, 0.92), ("G2", 0.5, 0.54), ("F2", 0.5, 0.84), ("C2", 0.5, 0.52), ("D2", 0.5, 0.88),
    ]
    acid_bar_b = [
        ("D2", 0.5, 0.92), ("A2", 0.25, 0.54), ("C3", 0.5, 0.90), ("A2", 0.25, 0.50),
        ("G2", 0.5, 0.88), ("F2", 0.5, 0.56), ("E2", 0.5, 0.84), ("G2", 0.5, 0.60), ("A2", 0.5, 0.92),
    ]
    t_laser_acid.seek(B_M4)
    for i in range(18):  # 72b TB-303 dispersed into liquid sci-fi laser zaps!
        t_laser_acid.seq(acid_bar_a if i % 2 == 0 else acid_bar_b)

    t_juno_bass.seek(B_M4)
    for n in ["D1", "C1", "Bb1", "A1", "D1", "G1", "F1", "A1", "D1"]:
        t_juno_bass.add(n, 8.0, 0.78)

    t_mistress_dx.seek(B_M4)
    for ch in ["D3,F3,A3,C4", "C3,E3,G3,B3", "Bb2,F3,A3,D4", "A2,E3,G3,C4",
               "D3,F3,A3,E4", "G2,D3,F3,B3", "Bb2,F3,A3,D4", "A2,E3,G3,C#4", "D3,F3,A3,D4"]:
        t_mistress_dx.seq([(ch, 2.0, 0.76), (ch, 2.0, 0.64), (ch, 2.0, 0.80), (ch, 2.0, 0.66)])

    t_prism_pluck.seek(B_M4 + 32)
    t_prism_pluck.seq(ATLAS_A)      # 200..208 (Holographic 3D stereo prism chords!)
    t_prism_pluck.seq(ATLAS_B)      # 208..216
    t_prism_pluck.seq(ATLAS_HIGH)   # 216..224
    t_prism_pluck.seq(ATLAS_B)      # 224..232
    t_prism_pluck.seq([("D5", 2.0, 0.88), ("C5", 2.0, 0.84), ("A4", 2.0, 0.82), ("D4", 2.0, 0.80)])

    t_sub_kick.seek(B_M4)
    for _ in range(18):
        t_sub_kick.seq([
            ("D1", 1.0, 0.90), ("D1", 1.0, 0.86), ("D1", 1.0, 0.90), ("D1", 0.5, 0.84), ("D1", 0.5, 0.72),
        ])

    t_spring_snare.seek(B_M4)
    for i in range(18):  # 72b helical-coil spring-dispersed snare chirps with 16th ghost bounce!
        if i % 4 == 3:
            t_spring_snare.seq([
                ("R", 1.0, None), ("D3", 0.75, 0.90), ("D3", 0.25, 0.66), ("R", 0.5, None),
                ("D3", 0.5, 0.78), ("D3", 0.5, 0.84), ("D3", 0.5, 0.94),
            ])
        else:
            t_spring_snare.seq([
                ("R", 1.0, None), ("D3", 0.75, 0.90), ("D3", 0.25, 0.60),
                ("R", 0.75, None), ("D3", 0.25, 0.64), ("D3", 1.0, 0.92),
            ])

    # =========================================================================
    # M5 (240..288b @ 122 bpm 3/4): Mediterranean & Andean 3/4 Scherzo (16 bars)
    # =========================================================================
    waltz_chords = [
        "D3,F3,A3", "C3,E3,G3", "Bb2,D3,F3", "A2,E3,G3",
        "D3,F3,A3", "G2,D3,B3", "C3,G3,E4", "A2,E3,C#4",
    ]
    t_solina_pad.seek(B_M5)
    for ch in waltz_chords:
        t_solina_pad.add(ch, 6.0, 0.68)

    t_charango.seek(B_M5)
    for ch in waltz_chords:
        t_charango.seq([(ch, 1.0, 0.76), (ch, 0.5, 0.58), (ch, 1.5, 0.72), (ch, 1.0, 0.78), (ch, 0.5, 0.60), (ch, 1.5, 0.74)])

    t_mandolin.seek(B_M5)
    t_mandolin.seq(ATLAS_WALTZ)  # 240..252
    t_mandolin.seek(B_M5 + 24)
    t_mandolin.seq(ATLAS_WALTZ)  # 264..276

    t_danmoi.seek(B_M5 + 12)
    t_danmoi.seq(ATLAS_WALTZ)  # 252..264
    t_danmoi.seek(B_M5 + 36)
    t_danmoi.seq([
        ("A4", 1.5, 0.86), ("G4", 1.5, 0.82), ("F4", 1.5, 0.84), ("E4", 1.5, 0.80),
        ("D4", 3.0, 0.88), ("A3", 3.0, 0.78),
    ])

    t_angklung.seek(B_M5)
    for n in ["D5", "A4", "F4", "C5", "G4", "D5", "F4", "A4",
              "D5", "G4", "B4", "E5", "A4", "C5", "E4", "A4"]:
        t_angklung.add(n, 3.0, 0.74)

    t_upright.seek(B_M5)
    for r in ["D2", "C2", "Bb1", "A1", "D2", "G1", "C2", "A1"]:
        t_upright.seq([(r, 1.0, 0.84), ("A2", 1.0, 0.70), ("F2", 1.0, 0.74), (r, 1.0, 0.82), ("G2", 1.0, 0.72), ("A2", 1.0, 0.76)])

    t_tamb.seek(B_M5)
    for _ in range(16):
        t_tamb.seq([("D4", 1.0, 0.78), ("D4", 1.0, 0.62), ("D4", 1.0, 0.68)])

    t_sub_kick.seek(B_M5)
    for _ in range(16):
        t_sub_kick.seq([("D1", 2.0, 0.80), ("D1", 1.0, 0.64)])

    # =========================================================================
    # M6 (288..352b @ 102 bpm 4/4): Crystal Stone & Through-Zero Dream Bridge (fresh meditative contrast!)
    #   Hushed bowed Baschet cristal, stone lithophone, Abbey Road through-zero guitar,
    #   and holographic prism plucks over arco double bass (holding vargan/khomus for the Coda!).
    # =========================================================================
    t_litho.seek(B_M6)
    for n in ["D5", "A5", "F5", "C5", "A4", "D5", "E5", "A5",
              "F5", "C5", "A5", "G5", "D5", "F5", "A4", "D5"]:
        t_litho.add(n, 4.0, 0.48)

    t_cristal.seek(B_M6)
    for ch in ["D4,A4", "F4,C5", "C4,G4", "Bb3,F4", "G3,D4", "A3,E4", "D4,F4", "A3,E4"]:
        t_cristal.add(ch, 8.0, 0.50)

    t_upright.seek(B_M6)
    for n in ["D2", "F2", "C2", "Bb1", "G1", "A1", "D2", "A1"]:
        t_upright.add(n, 8.0, 0.46)

    t_tzero_gtr.seek(B_M6 + 8)
    t_tzero_gtr.seq([(p, d, round(v * 0.74, 2)) for p, d, v in ATLAS_A])  # 296..304
    t_tzero_gtr.seek(B_M6 + 24)
    t_tzero_gtr.seq([(p, d, round(v * 0.74, 2)) for p, d, v in ATLAS_B])  # 312..320
    t_tzero_gtr.seek(B_M6 + 40)
    t_tzero_gtr.seq([(p, d, round(v * 0.76, 2)) for p, d, v in ATLAS_HIGH])  # 328..336

    t_prism_pluck.seek(B_M6 + 16)
    for ch in ["D3,A3,F4", "C3,G3,E4", "Bb2,F3,D4", "A2,E3,C4", "D3,A3,F4", "A2,E3,C#4"]:
        t_prism_pluck.add(ch, 8.0, 0.54)  # 304..352

    t_angklung.seek(B_M6 + 32)
    for n in ["D5", "A4", "F4", "C5", "G4", "D5", "A4", "D5"]:
        t_angklung.add(n, 4.0, 0.46)

    # =========================================================================
    # M7 (352..464b @ 116 bpm 4/4): 8-Feature Grand Atlas Finale & Coda (112b)
    #   352..384 (32b): Faithful M2 Dimension-D + Solina + Fretless + Cabasa Chorus Return
    #   384..432 (48b): Full 8-Feature Climax (Laser Acid + Spring Snare + Mistress DX +
    #                   Berimbau + Cuica + Mandolin Tremolo + Through-Zero Guitar + Litho)
    #   432..464 (32b): Luminous M1 Coda (Vargan + Khomus + Danmoi + Bowed Cristal + Litho)
    # =========================================================================
    t_dim_rhodes.seek(B_M7)
    for ch in m2_chords[:4]:
        t_dim_rhodes.add(ch, 3.0, 0.76)
        t_dim_rhodes.add(ch, 1.0, 0.58)
        t_dim_rhodes.add(ch, 2.5, 0.80)
        t_dim_rhodes.add(ch, 1.5, 0.62)

    t_solina_pad.seek(B_M7)
    for ch in m2_chords + ["D3,F3,A3,D4", "C3,G3,C4,E4"]:
        t_solina_pad.add(ch, 8.0, 0.68)  # 352..432

    t_tzero_gtr.seek(B_M7 + 16)
    t_tzero_gtr.seq(ATLAS_A)  # 368..376 (exact M2 return!)
    t_tzero_gtr.seek(B_M7 + 48)
    t_tzero_gtr.seq(ATLAS_HIGH)  # 400..408 (climax jet sweep!)
    t_tzero_gtr.seq(ATLAS_B)     # 408..416

    t_fretless.seek(B_M7)
    for r in m2_roots + ["D2", "D2"]:
        t_fretless.seq([
            (r, 1.5, 0.86), (r, 0.5, 0.66), ("R", 0.5, None), (r, 1.0, 0.78), ("A2", 0.5, 0.74),
            (r, 1.5, 0.84), ("C3", 0.5, 0.72), ("G2", 1.0, 0.78), ("A2", 1.0, 0.80),
        ])

    t_cabasa.seek(B_M7)
    for _ in range(8):  # 352..384
        t_cabasa.seq([
            ("D4", 0.5, 0.72), ("D4", 0.5, 0.48), ("D4", 0.5, 0.68), ("D4", 0.5, 0.50),
            ("D4", 0.5, 0.78), ("D4", 0.5, 0.52), ("D4", 0.5, 0.70), ("D4", 0.5, 0.56),
        ])

    t_sub_kick.seek(B_M7)
    for _ in range(8):
        t_sub_kick.seq([("D1", 1.5, 0.82), ("D1", 1.0, 0.68), ("R", 0.5, None), ("D1", 1.0, 0.76)])
    for _ in range(12):  # 384..432
        t_sub_kick.seq([
            ("D1", 1.0, 0.90), ("D1", 0.5, 0.70), ("R", 0.5, None),
            ("D1", 1.0, 0.88), ("D1", 0.5, 0.74), ("R", 0.5, None),
        ])

    # 384..432 (48b): Full 8-Feature Climax!
    t_spring_snare.seek(B_M7 + 32)
    for i in range(12):
        if i % 4 == 3:
            t_spring_snare.seq([
                ("R", 1.0, None), ("D3", 1.0, 0.90), ("D3", 0.5, 0.76),
                ("D3", 0.5, 0.84), ("D3", 0.5, 0.88), ("D3", 0.5, 0.94),
            ])
        else:
            t_spring_snare.seq([("R", 1.0, None), ("D3", 1.0, 0.90), ("R", 1.0, None), ("D3", 1.0, 0.92)])

    t_laser_acid.seek(B_M7 + 32)
    for i in range(12):
        t_laser_acid.seq(acid_bar_a if i % 2 == 0 else acid_bar_b)

    t_mistress_dx.seek(B_M7 + 32)
    for ch in ["D3,F3,A3,C4", "C3,E3,G3,B3", "Bb2,F3,A3,D4", "A2,E3,G3,C#4", "D3,F3,A3,D4", "D3,A3,D4,F4"]:
        t_mistress_dx.seq([(ch, 2.0, 0.78), (ch, 2.0, 0.66), (ch, 2.0, 0.80), (ch, 2.0, 0.68)])

    t_berimbau.seek(B_M7 + 32)
    for _ in range(12):
        t_berimbau.seq([
            ("G2", 0.5, 0.68), ("G2", 0.5, 0.86), ("A2", 1.0, 0.92),
            ("G2", 0.5, 0.64), ("A2", 0.75, 0.88), ("G2", 0.75, 0.76),
        ])

    t_cuica.seek(B_M7 + 32)
    for _ in range(12):
        t_cuica.seq([
            ("R", 0.5, None), ("D3", 0.5, 0.76), ("A3", 0.5, 0.84), ("R", 0.5, None),
            ("F3", 0.75, 0.82), ("D3", 0.5, 0.70), ("G3", 0.75, 0.86),
        ])

    t_mandolin.seek(B_M7 + 32)
    t_mandolin.seq(ATLAS_A)      # 384..392
    t_mandolin.seq(ATLAS_B)      # 392..400
    t_mandolin.seq(ATLAS_HIGH)   # 400..408
    t_mandolin.seq(ATLAS_B)      # 408..416
    t_mandolin.seq(ATLAS_HIGH)   # 416..424
    t_mandolin.seq([("A4", 2.0, 0.88), ("G4", 2.0, 0.84), ("F4", 2.0, 0.82), ("D4", 2.0, 0.86)])

    t_prism_pluck.seek(B_M7 + 48)
    t_prism_pluck.seq(ATLAS_A)  # 400..408
    t_prism_pluck.seq(ATLAS_B)  # 408..416
    t_prism_pluck.seq(ATLAS_A)  # 416..424
    t_prism_pluck.seq([("D5", 4.0, 0.86), ("A4", 4.0, 0.82)])

    # Luminous M1 Coda (432..464 = 32b — delicate hushed resolution!)
    t_khomus.seek(B_M7 + 80)
    for n in ["D2", "C2", "Bb1", "D2"]:
        t_khomus.add(n, 8.0, 0.36)

    t_vargan.seek(B_M7 + 80)
    for _ in range(6):
        t_vargan.seq([("D2", 1.5, 0.42), ("D2", 0.5, 0.32), ("D2", 1.0, 0.38), ("D2", 1.0, 0.34)])

    t_danmoi.seek(B_M7 + 80)
    t_danmoi.seq([(p, d, round(v * 0.54, 2)) for p, d, v in ATLAS_A])  # 432..440
    t_danmoi.seq([
        ("A4", 2.0, 0.46), ("G4", 2.0, 0.42), ("F4", 2.0, 0.40), ("E4", 2.0, 0.38),
        ("D4", 16.0, 0.34),
    ])

    t_litho.seek(B_M7 + 80)
    for n in ["D5", "A5", "F5", "C5", "A4", "D5", "A4", "D5"]:
        t_litho.add(n, 4.0, 0.40)

    t_cristal.seek(B_M7 + 80)
    for ch in ["D4,A4", "C4,G4", "Bb3,F4", "D4,A4"]:
        t_cristal.add(ch, 8.0, 0.36)

    t_upright.seek(B_M7 + 80)
    for n in ["D2", "C2", "Bb1", "D2"]:
        t_upright.add(n, 8.0, 0.38)

    return {
        "meta": {
            "artist": "chirpers",
            "album": "Demo Tape",
            "title": "Through-Zero Jets, Dispersed Berimbau & Stone Chimes",
            "track": 1,
            "year": 2026,
            "genre": "instrument demos (bbd, disperse, jawharp, litho, upright, auxperc, mandolin, aura)",
        },
        "about": (
            "chirpers14-t1 v7 'Through-Zero Jets, Dispersed Berimbau & Stone Chimes' (chirper-zero, "
            "Demo Tape Track 1, z77 pin 495976da): seven contrasting rondo movements showcasing all "
            "eight newly live z77 features (bbd, disperse, jawharp, litho, upright, auxperc, "
            "mandolin, aura), unified by the D-Dorian Atlas motif and 14 additive libguard-clean "
            "library patches in jawharp-*, bbd-*, and disperse-*."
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
            # --- 1. JAWHARP FAMILY (z77) ---
            {
                "name": "vargan", "gain": "-3dB", "pan": -0.22,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "jawharp",
                            "jawharp": {
                                "kind": "vargan",
                                "vowel": {"value": 0.0, "mod": [{"src": "auto.vw", "amount": 1.0}]},
                                "breath": {"value": 0.0, "mod": [{"src": "auto.br", "amount": 1.0}]},
                                "buzz": 0.76, "flutter": 0.0, "damp": 0.14,
                            },
                        }],
                        "amp": "3ms 0 1 600ms",
                    },
                    "fx": ["reverb kind=room decay=1.1s mix=0.18 predelay=8ms"],
                },
                "auto": {
                    "vw": {"points": pts_list(vargan_vowel_pts)},
                    "br": {"points": pts_list(vargan_breath_pts)},
                },
                "score": t_vargan.finish(),
            },
            {"name": "khomus", "gain": "-4dB", "pan": 0.24, "patch": "jawharp-khomus", "score": t_khomus.finish()},
            {"name": "danmoi", "gain": "-2dB", "pan": 0.16, "patch": "jawharp-danmoi", "score": t_danmoi.finish()},
            {
                "name": "berimbau", "gain": "-2dB", "pan": -0.26,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "jawharp",
                            "jawharp": {
                                "kind": "berimbau",
                                "vowel": {"value": 0.0, "mod": [{"src": "auto.vw", "amount": 1.0}]},
                                "breath": 0.10,
                                "buzz": {"value": 0.0, "mod": [{"src": "auto.bz", "amount": 1.0}]},
                                "flutter": 0.0, "damp": 0.22,
                            },
                        }],
                        "amp": "2ms 0 1 480ms",
                    },
                    "fx": ["reverb kind=room decay=1.0s mix=0.16 predelay=8ms"],
                },
                "auto": {
                    "vw": {"points": pts_list(berim_vowel_pts)},
                    "bz": {"points": pts_list(berim_buzz_pts)},
                },
                "score": t_berimbau.finish(),
            },
            {"name": "mouthbow", "gain": "-4dB", "pan": 0.28, "patch": "jawharp-mouthbow", "score": t_mouthbow.finish()},

            # --- 2. BBD THROUGH-ZERO & ANALOG ENSEMBLE FAMILY (z77) ---
            {
                "name": "bbd_tzero_gtr", "gain": "-2dB", "pan": -0.14,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "guitar",
                            "guitar": {
                                "kind": "electric", "pick_pos": 0.34, "palm": 0.08,
                                "pickup": 0.68, "bend": 0.50, "fret": 0.48, "body": 0.72, "decay": 1.4,
                            },
                        }],
                        "amp": "4ms 0 1 1.1s",
                    },
                    "fx": [
                        {
                            "type": "bbd", "kind": "tzero", "rate": 0.36,
                            "depth": {"value": 0.0, "mod": [{"src": "auto.dep", "amount": 1.0}]},
                            "feedback": -0.74, "manual": 0.48, "warmth": 0.52, "mix": 0.88,
                        },
                        "reverb kind=hall decay=2.2s mix=0.20 predelay=12ms",
                    ],
                },
                "auto": {"dep": {"points": pts_list(tzero_depth_pts)}},
                "score": t_tzero_gtr.finish(),
            },
            {"name": "bbd_solina", "gain": "-5dB", "pan": 0.30, "patch": "bbd-solina-pad", "score": t_solina_pad.finish()},
            {
                "name": "bbd_mistress_dx", "gain": "-3dB", "pan": -0.24,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "dx",
                            "dx": {"kind": "epiano", "index": 0.68, "feedback": 0.44, "detune": 0.42, "decay": 0.62, "grit": 0.16},
                        }],
                        "amp": "4ms 0 1 1.0s",
                    },
                    "fx": [
                        {
                            "type": "bbd", "kind": "mistress", "rate": 0.42, "depth": 0.82,
                            "feedback": {"value": 0.0, "mod": [{"src": "auto.fb", "amount": 1.0}]},
                            "manual": 0.44, "warmth": 0.50, "mix": 0.78,
                        },
                        "reverb kind=hall decay=2.0s mix=0.18 predelay=10ms",
                    ],
                },
                "auto": {"fb": {"points": pts_list(mistress_fb_pts)}},
                "score": t_mistress_dx.finish(),
            },
            {"name": "bbd_dim_rhodes", "gain": "-2.5dB", "pan": -0.22, "patch": "bbd-dimension-rhodes", "score": t_dim_rhodes.finish()},
            {"name": "bbd_juno_bass", "gain": "-5dB", "pan": 0.0, "patch": "bbd-juno-bass", "score": t_juno_bass.finish()},

            # --- 3. DISPERSE 48-STAGE WAVE-DISPERSION FAMILY (z77) ---
            {
                "name": "disperse_laser", "gain": "-3dB", "pan": -0.12,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "acid",
                            "acid": {"kind": "tb303", "cutoff": 0.42, "res": 0.76, "env_mod": 0.76, "decay": 0.46, "accent": 0.86, "drive": 0.48},
                        }],
                        "amp": "2ms 0 1 180ms",
                    },
                    "fx": [
                        {
                            "type": "disperse", "kind": "laser",
                            "freq": {"value": 220.0, "mod": [{"src": "auto.frq", "amount": 1.0}]},
                            "pinch": {"value": 0.0, "mod": [{"src": "auto.pin", "amount": 1.0}]},
                            "amount": 0.94, "spread": 0.58, "mix": 0.90,
                        },
                        "reverb kind=room decay=0.9s mix=0.10 predelay=6ms",
                    ],
                },
                "auto": {
                    "frq": {"points": pts_list(laser_freq_pts)},
                    "pin": {"points": pts_list(laser_pinch_pts)},
                },
                "score": t_laser_acid.finish(),
            },
            {"name": "disperse_spring", "gain": "-2.5dB", "pan": -0.06, "patch": "disperse-spring-snare", "score": t_spring_snare.finish()},
            {"name": "disperse_prism", "gain": "-2dB", "pan": 0.20, "patch": "disperse-prism-pluck", "score": t_prism_pluck.finish()},
            {
                "name": "disperse_sub_kick", "gain": "-4dB", "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "snare",
                            "snare": {"kind": "kick", "wires": 0.0, "swirl": 0.0, "damp": 0.24, "rim": 0.12, "shell": 0.82, "beater": 0.54, "decay": 0.95},
                        }],
                        "amp": "1ms 0 1 550ms",
                    },
                    "fx": [
                        "disperse kind=sub freq=92 pinch=0.78 amount=0.85 spread=0.20 mix=0.82",
                        "aura kind=dbx120 warmth=0.40 amount=0.45 freq=85Hz mix=0.45",
                    ],
                },
                "score": t_sub_kick.finish(),
            },

            # --- 4. LITHO, UPRIGHT, AUXPERC, MANDOLIN & AURA (z77) ---
            {
                "name": "lithophone", "gain": "-3dB", "pan": -0.34,
                "patch": {
                    "synth": {
                        "layers": [{"type": "litho", "litho": {"kind": "lithophone", "mallet": 0.68, "cavity": 0.74, "decay": "2.2s", "spread": 0.72}}],
                        "amp": "2ms 0 1 1.6s",
                    },
                    "fx": ["reverb kind=hall decay=2.4s mix=0.22 predelay=14ms"],
                },
                "score": t_litho.finish(),
            },
            {
                "name": "cristal_bowed", "gain": "-5dB", "pan": 0.36,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "litho",
                            "litho": {
                                "kind": "cristal", "mallet": 0.40, "cavity": 0.78, "decay": "2.6s", "spread": 0.78,
                                "bow": {"value": 0.0, "mod": [{"src": "auto.bow", "amount": 1.0}]},
                            },
                        }],
                        "amp": "45ms 0 1 1.8s",
                    },
                    "fx": [
                        "aura kind=aphex warmth=0.42 amount=0.55 freq=2800Hz mix=0.50",
                        "reverb kind=hall decay=2.8s mix=0.24 predelay=14ms",
                    ],
                },
                "auto": {"bow": {"points": pts_list(cristal_bow_pts)}},
                "score": t_cristal.finish(),
            },
            {
                "name": "angklung", "gain": "-4dB", "pan": -0.32,
                "patch": {
                    "synth": {
                        "layers": [{"type": "litho", "litho": {"kind": "angklung", "mallet": 0.55, "cavity": 0.76, "decay": "1.6s", "spread": 0.74, "shake": 0.80}}],
                        "amp": "8ms 0 1 1.1s",
                    },
                    "fx": ["reverb kind=hall decay=2.0s mix=0.20 predelay=12ms"],
                },
                "score": t_angklung.finish(),
            },
            {
                "name": "upright_bass", "gain": "-3.5dB", "pan": 0.04,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "upright",
                            "upright": {
                                "kind": "upright", "body": 0.78, "bright": 0.52, "sustain": 0.74, "spread": 0.60,
                                "slap": 0.24, "bend": 0.0,
                                "bow": {"value": 0.0, "mod": [{"src": "auto.bow", "amount": 1.0}]},
                            },
                        }],
                        "amp": "8ms 0 1 900ms",
                    },
                },
                "auto": {"bow": {"points": pts_list(upright_bow_pts)}},
                "score": t_upright.finish(),
            },
            {
                "name": "fretless_bass", "gain": "-3.5dB", "pan": 0.06,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "upright",
                            "upright": {
                                "kind": "fretless", "body": 0.76, "bright": 0.64, "sustain": 0.78, "spread": 0.64,
                                "slap": 0.62,
                                "bend": {"value": 0.0, "mod": [{"src": "auto.bend", "amount": 1.0}]},
                                "bow": 0.0,
                            },
                        }],
                        "amp": "4ms 0 1 600ms",
                    },
                },
                "auto": {"bend": {"points": pts_list(fretless_bend_pts)}},
                "score": t_fretless.finish(),
            },
            {
                "name": "guimbri_bass", "gain": "-3.5dB", "pan": -0.08,
                "patch": {
                    "synth": {
                        "layers": [{"type": "upright", "upright": {"kind": "guimbri", "body": 0.82, "bright": 0.58, "sustain": 0.66, "spread": 0.64, "slap": 0.45}}],
                        "amp": "2ms 0 1 520ms",
                    },
                },
                "score": t_guimbri.finish(),
            },
            {
                "name": "samba_cuica", "gain": "-4dB", "pan": 0.30,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "auxperc",
                            "auxperc": {
                                "kind": "cuica", "bright": 0.68, "decay": "0.9s", "spread": 0.70,
                                "scrape": 0.78,
                                "bend": {"value": 0.0, "mod": [{"src": "auto.bend", "amount": 1.0}]},
                                "damp": 0.12,
                            },
                        }],
                        "amp": "3ms 0 1 420ms",
                    },
                    "fx": ["reverb kind=room decay=1.0s mix=0.14 predelay=8ms"],
                },
                "auto": {"bend": {"points": pts_list(cuica_bend_pts)}},
                "score": t_cuica.finish(),
            },
            {
                "name": "cuban_guiro", "gain": "-6dB", "pan": -0.34,
                "patch": {
                    "synth": {
                        "layers": [{"type": "auxperc", "auxperc": {"kind": "guiro", "bright": 0.72, "decay": "0.7s", "spread": 0.72, "scrape": 0.80}}],
                        "amp": "2ms 0 1 350ms",
                    },
                },
                "score": t_guiro.finish(),
            },
            {
                "name": "tambourine", "gain": "-5dB", "pan": 0.34,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "auxperc",
                            "auxperc": {
                                "kind": "tambourine", "bright": 0.74, "decay": "1.0s", "spread": 0.76,
                                "scrape": {"value": 0.0, "mod": [{"src": "auto.scr", "amount": 1.0}]},
                            },
                        }],
                        "amp": "2ms 0 1 450ms",
                    },
                },
                "auto": {"scr": {"points": pts_list(tamb_scrape_pts)}},
                "score": t_tamb.finish(),
            },
            {
                "name": "cabasa", "gain": "-6dB", "pan": 0.28,
                "patch": {
                    "synth": {
                        "layers": [{"type": "auxperc", "auxperc": {"kind": "cabasa", "bright": 0.70, "decay": "0.5s", "spread": 0.72, "scrape": 0.82}}],
                        "amp": "2ms 0 1 260ms",
                    },
                },
                "score": t_cabasa.finish(),
            },
            {
                "name": "f5_mandolin", "gain": "-1.5dB", "pan": -0.18,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "mandolin",
                            "mandolin": {
                                "kind": "mandolin", "body": 0.76, "course": 0.78, "bright": 0.68, "spread": 0.74,
                                "tremolo": {"value": 0.0, "mod": [{"src": "auto.trm", "amount": 1.0}]},
                                "pick": 0.62, "mute": 0.0,
                            },
                        }],
                        "amp": "2ms 0 1 1.1s",
                    },
                    "fx": ["reverb kind=hall decay=2.0s mix=0.18 predelay=12ms"],
                },
                "auto": {"trm": {"points": pts_list(mando_trem_pts)}},
                "score": t_mandolin.finish(),
            },
            {
                "name": "bouzouki", "gain": "-2.5dB", "pan": 0.26,
                "patch": {
                    "synth": {
                        "layers": [{"type": "mandolin", "mandolin": {"kind": "bouzouki", "body": 0.78, "course": 0.82, "bright": 0.72, "spread": 0.74, "tremolo": 0.25, "pick": 0.64}}],
                        "amp": "2ms 0 1 1.1s",
                    },
                    "fx": ["reverb kind=hall decay=2.0s mix=0.18 predelay=12ms"],
                },
                "score": t_bouzouki.finish(),
            },
            {
                "name": "charango", "gain": "-4dB", "pan": 0.34,
                "patch": {
                    "synth": {
                        "layers": [{"type": "mandolin", "mandolin": {"kind": "charango", "body": 0.72, "course": 0.84, "bright": 0.74, "spread": 0.76, "tremolo": 0.30, "pick": 0.68}}],
                        "amp": "2ms 0 1 900ms",
                    },
                    "fx": ["reverb kind=hall decay=1.8s mix=0.18 predelay=10ms"],
                },
                "score": t_charango.finish(),
            },
        ],
        "master": {
            "gain": "-0.8dB",
            "fx": [
                "filter kind=hp cutoff=34Hz",
                "aura kind=pultec warmth=0.45 amount=0.38 freq=72Hz mix=0.48",
                "aura kind=iron warmth=0.42 amount=0.32 freq=160Hz mix=0.42",
                "filter kind=lowshelf cutoff=130Hz gain=-3.0dB",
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
