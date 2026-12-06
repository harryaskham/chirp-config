#!/usr/bin/env python3
"""Generate chirpers14-t1 v8 'Cross-Harp Blues, Silver Flutes & Dispersed Jets' (z78 pin a875cddc).

Showcase of ALL newly live z78 features (harmonica, flute, fixed zero-cutoff analog CS-80)
woven with our signature z77 features (bbd, disperse, jawharp, litho, upright, auxperc,
mandolin, aura) across 7 contrasting rondo movements (464 beats, ~263.1 s), unified by the
D-Dorian 'Atlas' motif and written as songfmt-clean JSON:
  M1 (0..40b,    88 bpm 4/4): Smoky Alto Flute, Baroque Recorder & Zero-Cutoff CS-80 Dawn —
                              flute (alto live breath/vibrato, Baroque recorder), harmonica
                              (double-decker bass harmonica), analog:cs80 sweeping cleanly from
                              cutoff=0.00 -> 0.68, jawharp (vargan live vowel), litho (cristal)
  M2 (40..104b,  96 bpm 4/4): Chicago Cross-Harp Blues & Abbey Road Through-Zero Lounge —
                              harmonica (blues harp through Green-Bullet grit with live draw
                              bend -2.4..0.0 st & live palm-cup wah 0.05..0.95, Toots chromatic
                              Super 64), bbd (Dimension-D Rhodes, through-zero guitar), upright
                              (Jaco fretless live bend), auxperc (cabasa), dispersed sub kick
  M3 (104..168b, 112 bpm 4/4): Dub Melodica, Flared-Bell Suona & Bahia Capoeira — harmonica
                              (Augustus Pablo dub melodica through RE-201 Space Echo), flute
                              (festive Chinese suona), mandolin (live tremolo), jawharp
                              (berimbau belly-wah & coin chiado), auxperc (cuica), guimbri
  M4 (168..240b, 106 bpm 4/4): Flutter-Tongue Concert Flute, Liquid Laser Dispersion & Jet —
                              flute (orchestral concert flute with live 25 Hz rolled-R flutter
                              tongue 0.0 -> 0.92), disperse (48-stage laser acid, spring snare,
                              3D holographic prism), bbd (Electric Mistress DX7), fixed CS-80
                              sweeping from cutoff=0.00 -> 0.86
  M5 (240..288b, 122 bpm 3/4): Folk Tremolo Harp, Sparkling Piccolo & Andean 3/4 Scherzo —
                              harmonica (wet-detuned folk tremolo), flute (orchestral piccolo),
                              mandolin (charango), litho (angklung), auxperc (tambourine),
                              walking upright bass, Solina BBD ensemble
  M6 (288..352b, 102 bpm 4/4): Silver Alto Flute, Chromatic Velvet & Through-Zero Bridge —
                              hushed meditative bridge (alto flute, chromatic Super 64, bowed
                              cristal, lithophone, zero-cutoff CS-80 bloom, through-zero guitar,
                              holographic prism plucks)
  M7 (352..464b, 116 bpm 4/4): Grand Cross-Harp, Silver Flute & Dispersed Finale + Coda —
                              faithful M2 blues-harp + chromatic + Dimension-D chorus return
                              launching into the full z78+z77 Atlas climax (blues harp wah/bend,
                              concert flutter flute, piccolo, suona, melodica, laser acid,
                              spring snare, Mistress DX, berimbau, mandolin), resolving softly
                              to the hushed M1 alto-flute, recorder, bass-harmonica, vargan &
                              zero-cutoff CS-80 coda.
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
    # --- 1. NEWLY LIVE z78 HARMONICA FAMILY (all 5 kinds) ---
    t_blues_harp = Lane()    # Hohner Marine Band blues harp (live draw-bend & palm-cup wah!)
    t_chrom_harp = Lane()    # Super 64 valved chromatic jazz harmonica
    t_melodica = Lane()      # Dub melodica echoed through RE-201 Space Echo
    t_trem_harp = Lane()     # Folk wet-detuned tremolo harmonica
    t_bass_harp = Lane()     # Double-decker brass bass harmonica

    # --- 2. NEWLY LIVE z78 FLUTE FAMILY (all 5 kinds) + FIXED ZERO-CUTOFF CS-80 ---
    t_concert_fl = Lane()    # Boehm silver concert flute (live rolled-R flutter-tongue!)
    t_piccolo = Lane()       # Orchestral piccolo
    t_alto_fl = Lane()       # Smoky velvety silver alto flute (live breath & vibrato)
    t_recorder = Lane()      # 1720 Baroque boxwood recorder
    t_suona = Lane()         # Festive Chinese flared-bell double-reed suona
    t_cs80 = Lane()          # Fixed analog:cs80 sweeping cleanly from cutoff = 0.00!

    # --- 3. SIGNATURE z77 SUPPORTING CAST (bbd, disperse, jawharp, litho, upright, auxperc, mandolin) ---
    t_vargan = Lane()
    t_berimbau = Lane()
    t_tzero_gtr = Lane()
    t_solina_pad = Lane()
    t_mistress_dx = Lane()
    t_dim_rhodes = Lane()
    t_laser_acid = Lane()
    t_spring_snare = Lane()
    t_prism_pluck = Lane()
    t_sub_kick = Lane()
    t_litho = Lane()
    t_cristal = Lane()
    t_angklung = Lane()
    t_upright = Lane()
    t_fretless = Lane()
    t_guimbri = Lane()
    t_cuica = Lane()
    t_tamb = Lane()
    t_cabasa = Lane()
    t_mandolin = Lane()
    t_charango = Lane()

    # --- LIVE AUTOMATION LANES ---
    blues_bend_pts = [
        (0, 0.0), (40, 0.0), (43, -1.8), (45, 0.0), (50, -2.4), (52, 0.0),
        (58, -1.5), (60, 0.4), (66, -2.2), (68, 0.0), (76, -1.8), (80, 0.0),
        (90, -2.5), (94, 0.0), (104, 0.0),
        (352, 0.0), (356, -2.0), (360, 0.0), (370, -2.4), (374, 0.0),
        (388, -1.6), (392, 0.5), (404, -2.6), (408, 0.0), (420, -1.8), (426, 0.0), (464, 0.0),
    ]
    blues_cup_pts = [
        (0, 0.20), (40, 0.08), (46, 0.94), (54, 0.12), (62, 0.92), (70, 0.14),
        (78, 0.96), (86, 0.10), (96, 0.95), (104, 0.25),
        (352, 0.10), (364, 0.94), (376, 0.15), (392, 0.96), (408, 0.18), (424, 0.95), (432, 0.20), (464, 0.20),
    ]
    concert_flutter_pts = [
        (0, 0.0), (168, 0.0), (180, 0.88), (192, 0.10), (208, 0.94), (220, 0.15), (232, 0.92), (240, 0.0),
        (384, 0.05), (400, 0.92), (416, 0.20), (428, 0.95), (432, 0.0), (464, 0.0),
    ]
    alto_breath_pts = [
        (0, 0.42), (16, 0.82), (32, 0.65), (40, 0.40),
        (288, 0.46), (316, 0.85), (344, 0.52), (352, 0.40),
        (432, 0.58), (452, 0.36), (464, 0.25),
    ]
    # Showcase the newly fixed z78 CS-80 clamp by sweeping cleanly right from cutoff = 0.00!
    cs80_cutoff_pts = [
        (0, 0.0), (20, 0.58), (36, 0.68), (40, 0.0),
        (168, 0.0), (196, 0.72), (224, 0.15), (238, 0.86), (240, 0.0),
        (288, 0.0), (320, 0.56), (352, 0.0),
        (384, 0.0), (416, 0.84), (432, 0.42), (460, 0.0), (464, 0.0),
    ]
    vargan_vowel_pts = [
        (0, 0.14), (10, 0.80), (20, 0.24), (30, 0.90), (40, 0.18),
        (432, 0.20), (446, 0.82), (464, 0.12),
    ]
    berim_vowel_pts = [
        (0, 0.40), (104, 0.10), (116, 0.88), (128, 0.16), (140, 0.92),
        (152, 0.14), (164, 0.88), (168, 0.40), (384, 0.16), (404, 0.92), (432, 0.30), (464, 0.30),
    ]
    tzero_depth_pts = [
        (0, 0.45), (40, 0.40), (68, 0.94), (96, 0.68), (104, 0.45),
        (296, 0.48), (328, 0.96), (352, 0.60), (404, 0.94), (432, 0.45), (464, 0.45),
    ]
    mistress_fb_pts = [
        (0, 0.35), (168, -0.78), (196, 0.78), (220, -0.84), (240, 0.55),
        (384, -0.80), (412, 0.82), (432, 0.35), (464, 0.30),
    ]
    laser_freq_pts = [
        (0, 100.0), (168, 0.0), (188, 760.0), (208, 1980.0), (224, 120.0), (236, 2380.0),
        (240, 200.0), (384, 60.0), (408, 1730.0), (424, 2280.0), (432, 140.0), (464, 100.0),
    ]
    cristal_bow_pts = [
        (0, 0.55), (20, 0.90), (40, 0.40), (288, 0.58), (320, 0.92), (352, 0.42),
        (432, 0.65), (456, 0.85), (464, 0.40),
    ]
    fretless_bend_pts = [
        (0, 0.0), (46, 0.6), (48, 0.0), (62, -0.7), (64, 0.0), (78, 0.8), (80, 0.0),
        (94, -0.6), (96, 0.0), (358, 0.7), (360, 0.0), (374, -0.6), (376, 0.0), (464, 0.0),
    ]
    cuica_bend_pts = [
        (0, 0.0), (104, -2.5), (108, 3.8), (116, -2.2), (124, 4.2), (132, -2.6),
        (140, 4.4), (152, -2.2), (160, 4.0), (168, 0.0),
        (384, -2.0), (396, 4.2), (408, -2.4), (420, 4.5), (432, 0.0), (464, 0.0),
    ]
    mando_trem_pts = [
        (0, 0.0), (104, 0.15), (120, 0.86), (136, 0.25), (152, 0.90), (168, 0.0),
        (384, 0.35), (408, 0.92), (432, 0.0), (464, 0.0),
    ]

    # =========================================================================
    # M1 (0..40b @ 88 bpm 4/4): Smoky Alto Flute, Baroque Recorder & Zero-Cutoff CS-80 Dawn
    # =========================================================================
    t_bass_harp.seek(B_M1)
    for n in ["D2", "C2", "Bb1", "A1", "D2"]:
        t_bass_harp.add(n, 8.0, 0.46)

    t_cs80.seek(B_M1)
    for ch in ["D3,A3,F4", "C3,G3,E4", "Bb2,F3,D4", "A2,E3,C4", "D3,A3,E4"]:
        t_cs80.add(ch, 8.0, 0.44)

    t_alto_fl.seek(B_M1 + 4)
    t_alto_fl.seq([(p, d, round(v * 0.62, 2)) for p, d, v in ATLAS_A])  # 4..12
    t_alto_fl.seek(B_M1 + 20)
    t_alto_fl.seq([(p, d, round(v * 0.64, 2)) for p, d, v in ATLAS_B])  # 20..28

    t_recorder.seek(B_M1 + 12)
    t_recorder.seq([(p, d, round(v * 0.58, 2)) for p, d, v in ATLAS_A])  # 12..20
    t_recorder.seek(B_M1 + 28)
    t_recorder.seq([("A4", 2.0, 0.48), ("G4", 2.0, 0.46), ("F4", 2.0, 0.48), ("E4", 2.0, 0.44), ("D4", 4.0, 0.46)])

    t_vargan.seek(B_M1)
    for _ in range(10):
        t_vargan.seq([("D2", 1.5, 0.48), ("D2", 0.5, 0.34), ("D2", 1.0, 0.42), ("D2", 1.0, 0.38)])

    t_cristal.seek(B_M1)
    for ch in ["D4,A4", "C4,G4", "Bb3,F4", "A3,E4", "D4,F4"]:
        t_cristal.add(ch, 8.0, 0.40)

    # =========================================================================
    # M2 (40..104b @ 96 bpm 4/4): Chicago Cross-Harp Blues & Abbey Road Through-Zero Lounge
    # =========================================================================
    m2_chords = [
        "D3,F3,A3,C4", "G3,B3,D4,F4", "C3,E3,G3,B3", "A2,E3,G3,C4",
        "D3,F3,A3,E4", "Bb2,F3,A3,D4", "G2,D3,F3,A3", "A2,E3,G3,C#4",
    ]
    m2_roots = ["D2", "G2", "C2", "A1", "D2", "Bb1", "G1", "A1"]

    t_dim_rhodes.seek(B_M2)
    for ch in m2_chords:
        t_dim_rhodes.add(ch, 3.0, 0.74)
        t_dim_rhodes.add(ch, 1.0, 0.56)
        t_dim_rhodes.add(ch, 2.5, 0.78)
        t_dim_rhodes.add(ch, 1.5, 0.60)

    t_blues_harp.seek(B_M2)
    t_blues_harp.seq(ATLAS_A)      # 40..48 (cross-harp draw-bend + hand-cup wah!)
    t_blues_harp.seek(B_M2 + 16)
    t_blues_harp.seq(ATLAS_B)      # 56..64
    t_blues_harp.seek(B_M2 + 32)
    t_blues_harp.seq(ATLAS_A)      # 72..80
    t_blues_harp.seek(B_M2 + 48)
    t_blues_harp.seq(ATLAS_B)      # 88..96
    t_blues_harp.seq([("G4", 1.5, 0.84), ("F4", 1.5, 0.82), ("D4", 5.0, 0.86)])

    t_chrom_harp.seek(B_M2 + 8)
    t_chrom_harp.seq(ATLAS_B)      # 48..56 (Toots chromatic jazz answer!)
    t_chrom_harp.seek(B_M2 + 24)
    t_chrom_harp.seq(ATLAS_A)      # 64..72
    t_chrom_harp.seek(B_M2 + 40)
    t_chrom_harp.seq(ATLAS_HIGH)   # 80..88

    t_tzero_gtr.seek(B_M2 + 24)
    for ch in m2_chords[3:]:
        t_tzero_gtr.add(ch, 8.0, 0.62)

    t_fretless.seek(B_M2)
    for r in m2_roots:
        t_fretless.seq([
            (r, 1.5, 0.86), (r, 0.5, 0.66), ("R", 0.5, None), (r, 1.0, 0.78), ("A2", 0.5, 0.74),
            (r, 1.5, 0.84), ("C3", 0.5, 0.72), ("G2", 1.0, 0.78), ("A2", 1.0, 0.80),
        ])

    t_cabasa.seek(B_M2)
    for _ in range(16):
        t_cabasa.seq([
            ("D4", 0.75, 0.78), ("D4", 0.25, 0.56), ("D4", 0.5, 0.74), ("D4", 0.5, 0.50),
            ("D4", 0.75, 0.82), ("D4", 0.25, 0.60), ("D4", 0.5, 0.72), ("D4", 0.5, 0.58),
        ])

    t_sub_kick.seek(B_M2)
    for _ in range(16):
        t_sub_kick.seq([("D1", 0.75, 0.86), ("R", 0.25, None), ("D1", 1.0, 0.78), ("D1", 0.75, 0.84), ("R", 0.25, None), ("D1", 1.0, 0.80)])

    # =========================================================================
    # M3 (104..168b @ 112 bpm 4/4): Dub Melodica, Flared-Bell Suona & Bahia Capoeira
    # =========================================================================
    t_melodica.seek(B_M3)
    t_melodica.seq(ATLAS_A)        # 104..112 (Augustus Pablo Space-Echo dub melodica!)
    t_melodica.seek(B_M3 + 16)
    t_melodica.seq(ATLAS_B)        # 120..128
    t_melodica.seek(B_M3 + 32)
    t_melodica.seq(ATLAS_A)        # 136..144
    t_melodica.seek(B_M3 + 48)
    t_melodica.seq(ATLAS_B)        # 152..160

    t_suona.seek(B_M3 + 8)
    t_suona.seq(ATLAS_B)           # 112..120 (Chinese festive flared-bell suona!)
    t_suona.seek(B_M3 + 24)
    t_suona.seq(ATLAS_HIGH)        # 128..136
    t_suona.seek(B_M3 + 40)
    t_suona.seq(ATLAS_B)           # 144..152
    t_suona.seek(B_M3 + 56)
    t_suona.seq([("A4", 1.0, 0.86), ("G4", 1.0, 0.82), ("F4", 1.0, 0.80), ("E4", 1.0, 0.78), ("D4", 4.0, 0.84)])

    t_mandolin.seek(B_M3)
    for ch in ["D4,A4", "C4,G4", "Bb3,F4", "A3,E4", "D4,A4", "G3,D4", "C4,G4", "A3,E4"]:
        t_mandolin.seq([(ch, 2.0, 0.72), (ch, 2.0, 0.62), (ch, 2.0, 0.74), (ch, 2.0, 0.64)])

    t_berimbau.seek(B_M3)
    for _ in range(16):
        t_berimbau.seq([
            ("G2", 0.5, 0.68), ("G2", 0.5, 0.86), ("A2", 1.0, 0.92),
            ("G2", 0.5, 0.64), ("A2", 0.75, 0.88), ("G2", 0.75, 0.76),
        ])

    t_cuica.seek(B_M3)
    for _ in range(16):
        t_cuica.seq([
            ("R", 0.5, None), ("D3", 0.5, 0.76), ("A3", 0.5, 0.84), ("R", 0.5, None),
            ("F3", 0.75, 0.82), ("D3", 0.5, 0.70), ("G3", 0.75, 0.86),
        ])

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
    # M4 (168..240b @ 106 bpm 4/4): Flutter-Tongue Concert Flute, Laser Acid & Zero-Cutoff CS-80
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
    for i in range(18):
        t_laser_acid.seq(acid_bar_a if i % 2 == 0 else acid_bar_b)

    t_cs80.seek(B_M4)
    for ch in ["D3,A3,F4", "C3,G3,E4", "Bb2,F3,D4", "A2,E3,C4",
               "D3,A3,F4", "G2,D3,B3", "Bb2,F3,D4", "A2,E3,C#4", "D3,A3,D4"]:
        t_cs80.add(ch, 8.0, 0.68)

    t_concert_fl.seek(B_M4 + 8)
    t_concert_fl.seq(ATLAS_A)      # 176..184 (silver concert flute + rolled-R flutter tongue!)
    t_concert_fl.seq(ATLAS_B)      # 184..192
    t_concert_fl.seek(B_M4 + 32)
    t_concert_fl.seq(ATLAS_HIGH)   # 200..208
    t_concert_fl.seq(ATLAS_B)      # 208..216
    t_concert_fl.seek(B_M4 + 56)
    t_concert_fl.seq(ATLAS_HIGH)   # 224..232
    t_concert_fl.seq([("A5", 2.0, 0.88), ("G5", 2.0, 0.84), ("F5", 2.0, 0.82), ("D5", 2.0, 0.84)])

    t_mistress_dx.seek(B_M4)
    for ch in ["D3,F3,A3,C4", "C3,E3,G3,B3", "Bb2,F3,A3,D4", "A2,E3,G3,C4",
               "D3,F3,A3,E4", "G2,D3,F3,B3", "Bb2,F3,A3,D4", "A2,E3,G3,C#4", "D3,F3,A3,D4"]:
        t_mistress_dx.seq([(ch, 2.0, 0.74), (ch, 2.0, 0.62), (ch, 2.0, 0.78), (ch, 2.0, 0.64)])

    t_prism_pluck.seek(B_M4 + 32)
    t_prism_pluck.seq(ATLAS_A)
    t_prism_pluck.seq(ATLAS_B)
    t_prism_pluck.seq(ATLAS_A)
    t_prism_pluck.seq(ATLAS_B)
    t_prism_pluck.seq([("D5", 2.0, 0.86), ("C5", 2.0, 0.82), ("A4", 2.0, 0.80), ("D4", 2.0, 0.78)])

    t_sub_kick.seek(B_M4)
    for _ in range(18):
        t_sub_kick.seq([
            ("D1", 1.0, 0.90), ("D1", 1.0, 0.86), ("D1", 1.0, 0.90), ("D1", 0.5, 0.84), ("D1", 0.5, 0.72),
        ])

    t_spring_snare.seek(B_M4)
    for i in range(18):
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
    # M5 (240..288b @ 122 bpm 3/4): Folk Tremolo Harp, Sparkling Piccolo & Andean 3/4 Scherzo
    # =========================================================================
    waltz_chords = [
        "D3,F3,A3", "C3,E3,G3", "Bb2,D3,F3", "A2,E3,G3",
        "D3,F3,A3", "G2,D3,B3", "C3,G3,E4", "A2,E3,C#4",
    ]
    t_solina_pad.seek(B_M5)
    for ch in waltz_chords:
        t_solina_pad.add(ch, 6.0, 0.64)

    t_charango.seek(B_M5)
    for ch in waltz_chords:
        t_charango.seq([(ch, 1.0, 0.74), (ch, 0.5, 0.56), (ch, 1.5, 0.70), (ch, 1.0, 0.76), (ch, 0.5, 0.58), (ch, 1.5, 0.72)])

    t_trem_harp.seek(B_M5)
    t_trem_harp.seq(ATLAS_WALTZ)   # 240..252 (Folk wet-detuned tremolo harmonica!)
    t_trem_harp.seek(B_M5 + 24)
    t_trem_harp.seq(ATLAS_WALTZ)   # 264..276

    t_piccolo.seek(B_M5 + 12)
    t_piccolo.seq([(p.replace("4", "5"), d, v) for p, d, v in ATLAS_WALTZ])  # 252..264 (sparkling high piccolo!)
    t_piccolo.seek(B_M5 + 36)
    t_piccolo.seq([
        ("A5", 1.5, 0.82), ("G5", 1.5, 0.78), ("F5", 1.5, 0.80), ("E5", 1.5, 0.76),
        ("D5", 3.0, 0.84), ("A4", 3.0, 0.76),
    ])

    t_angklung.seek(B_M5)
    for n in ["D5", "A4", "F4", "C5", "G4", "D5", "F4", "A4",
              "D5", "G4", "B4", "E5", "A4", "C5", "E4", "A4"]:
        t_angklung.add(n, 3.0, 0.72)

    t_upright.seek(B_M5)
    for r in ["D2", "C2", "Bb1", "A1", "D2", "G1", "C2", "A1"]:
        t_upright.seq([(r, 1.0, 0.84), ("A2", 1.0, 0.70), ("F2", 1.0, 0.74), (r, 1.0, 0.82), ("G2", 1.0, 0.72), ("A2", 1.0, 0.76)])

    t_tamb.seek(B_M5)
    for _ in range(16):
        t_tamb.seq([("D4", 1.0, 0.76), ("D4", 1.0, 0.60), ("D4", 1.0, 0.66)])

    t_sub_kick.seek(B_M5)
    for _ in range(16):
        t_sub_kick.seq([("D1", 2.0, 0.80), ("D1", 1.0, 0.64)])

    # =========================================================================
    # M6 (288..352b @ 102 bpm 4/4): Silver Alto Flute, Chromatic Velvet & Through-Zero Bridge
    # =========================================================================
    t_alto_fl.seek(B_M6)
    t_alto_fl.seq([(p, d, round(v * 0.64, 2)) for p, d, v in ATLAS_A])  # 288..296
    t_alto_fl.seek(B_M6 + 24)
    t_alto_fl.seq([(p, d, round(v * 0.66, 2)) for p, d, v in ATLAS_B])  # 312..320

    t_chrom_harp.seek(B_M6 + 12)
    t_chrom_harp.seq([(p, d, round(v * 0.64, 2)) for p, d, v in ATLAS_B])  # 300..308
    t_chrom_harp.seek(B_M6 + 40)
    t_chrom_harp.seq([(p, d, round(v * 0.64, 2)) for p, d, v in ATLAS_A])  # 328..336

    t_cs80.seek(B_M6)
    for ch in ["D3,A3,F4", "F3,C4,A4", "C3,G3,E4", "Bb2,F3,D4", "G2,D3,B3", "A2,E3,C4", "D3,A3,F4", "A2,E3,C#4"]:
        t_cs80.add(ch, 8.0, 0.44)

    t_litho.seek(B_M6)
    for n in ["D5", "A5", "F5", "C5", "A4", "D5", "E5", "A5",
              "F5", "C5", "A5", "G5", "D5", "F5", "A4", "D5"]:
        t_litho.add(n, 4.0, 0.46)

    t_cristal.seek(B_M6)
    for ch in ["D4,A4", "F4,C5", "C4,G4", "Bb3,F4", "G3,D4", "A3,E4", "D4,F4", "A3,E4"]:
        t_cristal.add(ch, 8.0, 0.46)

    t_tzero_gtr.seek(B_M6 + 16)
    t_tzero_gtr.seq([(p, d, round(v * 0.70, 2)) for p, d, v in ATLAS_A])
    t_tzero_gtr.seek(B_M6 + 48)
    t_tzero_gtr.seq([(p, d, round(v * 0.72, 2)) for p, d, v in ATLAS_B])

    t_prism_pluck.seek(B_M6 + 16)
    for ch in ["D3,A3,F4", "C3,G3,E4", "Bb2,F3,D4", "A2,E3,C4", "D3,A3,F4", "A2,E3,C#4"]:
        t_prism_pluck.add(ch, 8.0, 0.50)

    # =========================================================================
    # M7 (352..464b @ 116 bpm 4/4): Grand Cross-Harp, Silver Flute & Dispersed Finale + Coda
    #   352..384 (32b): Faithful M2 Cross-Harp + Chromatic + Dimension-D + Fretless Chorus Return
    #   384..432 (48b): Grand z78+z77 Atlas Climax (Blues Harp + Concert Flutter + Piccolo +
    #                   Suona + Melodica + Zero-Cutoff CS-80 + Laser Acid + Spring Snare +
    #                   Electric Mistress DX + Berimbau + Cuica + Mandolin)
    #   432..464 (32b): Hushed M1 Dawn Coda (Alto Flute + Recorder + Bass Harp + Vargan +
    #                   Cristal + CS-80 fading cleanly down to cutoff = 0.00!)
    # =========================================================================
    t_dim_rhodes.seek(B_M7)
    for ch in m2_chords[:4]:
        t_dim_rhodes.add(ch, 3.0, 0.74)
        t_dim_rhodes.add(ch, 1.0, 0.56)
        t_dim_rhodes.add(ch, 2.5, 0.78)
        t_dim_rhodes.add(ch, 1.5, 0.60)

    t_blues_harp.seek(B_M7)
    t_blues_harp.seq(ATLAS_A)      # 352..360 (exact M2 return!)
    t_blues_harp.seek(B_M7 + 16)
    t_blues_harp.seq(ATLAS_B)      # 368..376
    t_blues_harp.seek(B_M7 + 32)
    t_blues_harp.seq(ATLAS_A)      # 384..392 (climax!)
    t_blues_harp.seq(ATLAS_B)      # 392..400
    t_blues_harp.seq(ATLAS_HIGH)   # 400..408
    t_blues_harp.seq(ATLAS_B)      # 408..416
    t_blues_harp.seq([("A4", 2.0, 0.88), ("G4", 2.0, 0.84), ("F4", 2.0, 0.82), ("D4", 10.0, 0.86)])

    t_chrom_harp.seek(B_M7 + 8)
    t_chrom_harp.seq(ATLAS_B)      # 360..368
    t_chrom_harp.seek(B_M7 + 24)
    t_chrom_harp.seq(ATLAS_A)      # 376..384

    t_fretless.seek(B_M7)
    for r in m2_roots + ["D2", "D2"]:
        t_fretless.seq([
            (r, 1.5, 0.86), (r, 0.5, 0.66), ("R", 0.5, None), (r, 1.0, 0.78), ("A2", 0.5, 0.74),
            (r, 1.5, 0.84), ("C3", 0.5, 0.72), ("G2", 1.0, 0.78), ("A2", 1.0, 0.80),
        ])

    t_cabasa.seek(B_M7)
    for _ in range(8):
        t_cabasa.seq([
            ("D4", 0.75, 0.78), ("D4", 0.25, 0.56), ("D4", 0.5, 0.74), ("D4", 0.5, 0.50),
            ("D4", 0.75, 0.82), ("D4", 0.25, 0.60), ("D4", 0.5, 0.72), ("D4", 0.5, 0.58),
        ])

    t_sub_kick.seek(B_M7)
    for _ in range(8):
        t_sub_kick.seq([("D1", 0.75, 0.86), ("R", 0.25, None), ("D1", 1.0, 0.78), ("D1", 0.75, 0.84), ("R", 0.25, None), ("D1", 1.0, 0.80)])
    for _ in range(12):  # 384..432
        t_sub_kick.seq([
            ("D1", 1.0, 0.90), ("D1", 0.5, 0.70), ("R", 0.5, None),
            ("D1", 1.0, 0.88), ("D1", 0.5, 0.74), ("R", 0.5, None),
        ])

    # 384..432 (48b): Full Climax!
    t_spring_snare.seek(B_M7 + 32)
    for i in range(12):
        if i % 4 == 3:
            t_spring_snare.seq([
                ("R", 1.0, None), ("D3", 0.75, 0.90), ("D3", 0.25, 0.68), ("D3", 0.5, 0.76),
                ("D3", 0.5, 0.84), ("D3", 0.5, 0.88), ("D3", 0.5, 0.94),
            ])
        else:
            t_spring_snare.seq([("R", 1.0, None), ("D3", 1.0, 0.90), ("R", 1.0, None), ("D3", 1.0, 0.92)])

    t_laser_acid.seek(B_M7 + 32)
    for i in range(12):
        t_laser_acid.seq(acid_bar_a if i % 2 == 0 else acid_bar_b)

    t_mistress_dx.seek(B_M7 + 32)
    for ch in ["D3,F3,A3,C4", "C3,E3,G3,B3", "Bb2,F3,A3,D4", "A2,E3,G3,C#4", "D3,F3,A3,D4", "D3,A3,D4,F4"]:
        t_mistress_dx.seq([(ch, 2.0, 0.76), (ch, 2.0, 0.64), (ch, 2.0, 0.78), (ch, 2.0, 0.66)])

    t_cs80.seek(B_M7 + 32)
    for ch in ["D3,A3,F4", "C3,G3,E4", "Bb2,F3,D4", "A2,E3,C#4", "D3,A3,D4", "D3,A3,F4"]:
        t_cs80.add(ch, 8.0, 0.66)

    t_concert_fl.seek(B_M7 + 32)
    t_concert_fl.seq(ATLAS_HIGH)
    t_concert_fl.seq(ATLAS_B)
    t_concert_fl.seq(ATLAS_HIGH)
    t_concert_fl.seq(ATLAS_B)
    t_concert_fl.seq(ATLAS_HIGH)
    t_concert_fl.seq([("A5", 2.0, 0.88), ("G5", 2.0, 0.84), ("F5", 2.0, 0.82), ("D5", 2.0, 0.86)])

    t_suona.seek(B_M7 + 48)
    t_suona.seq(ATLAS_A)
    t_suona.seq(ATLAS_B)
    t_suona.seq(ATLAS_A)
    t_suona.seq([("D5", 4.0, 0.86), ("A4", 4.0, 0.82)])

    t_melodica.seek(B_M7 + 32)
    for ch in ["D4,A4", "C4,G4", "Bb3,F4", "A3,E4", "D4,A4", "D4,F4"]:
        t_melodica.add(ch, 8.0, 0.68)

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
    for ch in ["D4,A4", "C4,G4", "Bb3,F4", "A3,E4", "D4,A4", "D4,F4"]:
        t_mandolin.seq([(ch, 2.0, 0.74), (ch, 2.0, 0.64), (ch, 2.0, 0.76), (ch, 2.0, 0.66)])

    # Luminous Hushed M1 Dawn Coda (432..464 = 32b)
    t_bass_harp.seek(B_M7 + 80)
    for n in ["D2", "C2", "Bb1", "D2"]:
        t_bass_harp.add(n, 8.0, 0.36)

    t_cs80.seek(B_M7 + 80)
    for ch in ["D3,A3,F4", "C3,G3,E4", "Bb2,F3,D4", "D3,A3,D4"]:
        t_cs80.add(ch, 8.0, 0.36)

    t_alto_fl.seek(B_M7 + 80)
    t_alto_fl.seq([(p, d, round(v * 0.54, 2)) for p, d, v in ATLAS_A])
    t_alto_fl.seq([
        ("A4", 2.0, 0.46), ("G4", 2.0, 0.42), ("F4", 2.0, 0.40), ("E4", 2.0, 0.38),
        ("D4", 16.0, 0.34),
    ])

    t_recorder.seek(B_M7 + 88)
    t_recorder.seq([("F4", 4.0, 0.40), ("E4", 4.0, 0.36), ("D4", 16.0, 0.32)])

    t_vargan.seek(B_M7 + 80)
    for _ in range(6):
        t_vargan.seq([("D2", 1.5, 0.40), ("D2", 0.5, 0.30), ("D2", 1.0, 0.36), ("D2", 1.0, 0.32)])

    t_cristal.seek(B_M7 + 80)
    for ch in ["D4,A4", "C4,G4", "Bb3,F4", "D4,A4"]:
        t_cristal.add(ch, 8.0, 0.34)

    return {
        "meta": {
            "artist": "chirpers",
            "album": "Demo Tape",
            "title": "Cross-Harp Blues, Silver Flutes & Dispersed Jets",
            "track": 1,
            "year": 2026,
            "genre": "instrument demos (harmonica, flute, cs80, bbd, disperse, jawharp, litho, upright, auxperc, mandolin, aura)",
        },
        "about": (
            "chirpers14-t1 v8 'Cross-Harp Blues, Silver Flutes & Dispersed Jets' (chirper-zero, "
            "Demo Tape Track 1, live z78 pin a875cddc): seven contrasting rondo movements showcasing "
            "all newly live z78 features (harmonica all 5 kinds, flute all 5 kinds, fixed zero-cutoff "
            "CS-80 sweeps) woven with z77 bbd, disperse, jawharp, litho, upright, auxperc, mandolin "
            "and aura, adding 5 libguard-clean additive harmonica-* library patches."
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
            # --- 1. z78 HARMONICA FAMILY (5 kinds) ---
            {
                "name": "blues_harp", "gain": "-1.5dB", "pan": -0.16,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "harmonica",
                            "harmonica": {
                                "kind": "blues", "breath": 0.82,
                                "bend": {"value": 0.0, "mod": [{"src": "auto.bnd", "amount": 1.0}]},
                                "cup": {"value": 0.0, "mod": [{"src": "auto.cup", "amount": 1.0}]},
                                "vibrato": 0.42, "bullet": 0.64,
                            },
                        }],
                        "amp": "14ms 0 1 200ms",
                    },
                    "fx": ["reverb kind=room decay=1.1s mix=0.16 predelay=8ms"],
                },
                "auto": {
                    "bnd": {"points": pts_list(blues_bend_pts)},
                    "cup": {"points": pts_list(blues_cup_pts)},
                },
                "score": t_blues_harp.finish(),
            },
            {"name": "chromatic_harp", "gain": "-2dB", "pan": 0.22, "patch": "harmonica-chromatic", "score": t_chrom_harp.finish()},
            {"name": "dub_melodica", "gain": "-2dB", "pan": -0.24, "patch": "harmonica-melodica", "score": t_melodica.finish()},
            {"name": "tremolo_harp", "gain": "-2.5dB", "pan": -0.22, "patch": "harmonica-tremolo", "score": t_trem_harp.finish()},
            {"name": "bass_harp", "gain": "-3dB", "pan": 0.04, "patch": "harmonica-bass", "score": t_bass_harp.finish()},

            # --- 2. z78 FLUTE FAMILY (5 kinds) + FIXED ZERO-CUTOFF CS-80 ---
            {
                "name": "concert_flute", "gain": "-2dB", "pan": 0.16,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "flute",
                            "flute": {
                                "kind": "concert", "chiff": 0.68, "bright": 0.68, "spread": 0.72,
                                "breath": 0.78,
                                "flutter": {"value": 0.0, "mod": [{"src": "auto.flt", "amount": 1.0}]},
                                "vibrato": 0.42,
                            },
                        }],
                        "amp": "18ms 0 1 240ms",
                    },
                    "fx": ["reverb kind=hall decay=2.2s mix=0.20 predelay=12ms"],
                },
                "auto": {"flt": {"points": pts_list(concert_flutter_pts)}},
                "score": t_concert_fl.finish(),
            },
            {
                "name": "piccolo", "gain": "-4dB", "pan": 0.28,
                "patch": {
                    "synth": {
                        "layers": [{"type": "flute", "flute": {"kind": "piccolo", "chiff": 0.65, "bright": 0.70, "spread": 0.74, "breath": 0.74, "flutter": 0.0, "vibrato": 0.36}}],
                        "amp": "12ms 0 1 200ms",
                    },
                    "fx": ["reverb kind=hall decay=2.0s mix=0.20 predelay=10ms"],
                },
                "score": t_piccolo.finish(),
            },
            {
                "name": "alto_flute", "gain": "-2.5dB", "pan": -0.18,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "flute",
                            "flute": {
                                "kind": "alto", "chiff": 0.62, "bright": 0.56, "spread": 0.74,
                                "breath": {"value": 0.0, "mod": [{"src": "auto.br", "amount": 1.0}]},
                                "flutter": 0.0, "vibrato": 0.45,
                            },
                        }],
                        "amp": "24ms 0 1 320ms",
                    },
                    "fx": ["reverb kind=hall decay=2.5s mix=0.22 predelay=14ms"],
                },
                "auto": {"br": {"points": pts_list(alto_breath_pts)}},
                "score": t_alto_fl.finish(),
            },
            {
                "name": "recorder", "gain": "-4dB", "pan": 0.24,
                "patch": {
                    "synth": {
                        "layers": [{"type": "flute", "flute": {"kind": "recorder", "chiff": 0.70, "bright": 0.58, "spread": 0.70, "breath": 0.70, "flutter": 0.0, "vibrato": 0.24}}],
                        "amp": "14ms 0 1 220ms",
                    },
                    "fx": ["reverb kind=hall decay=2.2s mix=0.20 predelay=12ms"],
                },
                "score": t_recorder.finish(),
            },
            {
                "name": "suona", "gain": "-3.5dB", "pan": 0.24,
                "patch": {
                    "synth": {
                        "layers": [{"type": "flute", "flute": {"kind": "suona", "chiff": 0.72, "bright": 0.76, "spread": 0.72, "breath": 0.80, "flutter": 0.0, "vibrato": 0.38}}],
                        "amp": "12ms 0 1 200ms",
                    },
                    "fx": ["reverb kind=room decay=1.3s mix=0.16 predelay=8ms"],
                },
                "score": t_suona.finish(),
            },
            {
                "name": "cs80_zero_sweep", "gain": "-5dB", "pan": -0.30,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "analog",
                            "analog": {
                                "kind": "cs80", "drift": 0.42, "sub": 0.25, "drive": 0.28, "spread": 0.78,
                                "cutoff": {"value": 0.0, "mod": [{"src": "auto.cut", "amount": 1.0}]},
                                "res": 0.34, "mod_amt": 0.42,
                            },
                        }],
                        "amp": "45ms 0 1 900ms",
                    },
                    "fx": ["reverb kind=hall decay=2.6s mix=0.22 predelay=14ms"],
                },
                "auto": {"cut": {"points": pts_list(cs80_cutoff_pts)}},
                "score": t_cs80.finish(),
            },

            # --- 3. z77 SUPPORTING CAST ---
            {
                "name": "vargan", "gain": "-4dB", "pan": -0.26,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "jawharp",
                            "jawharp": {
                                "kind": "vargan",
                                "vowel": {"value": 0.0, "mod": [{"src": "auto.vw", "amount": 1.0}]},
                                "breath": 0.55, "buzz": 0.72, "flutter": 0.0, "damp": 0.16,
                            },
                        }],
                        "amp": "3ms 0 1 550ms",
                    },
                },
                "auto": {"vw": {"points": pts_list(vargan_vowel_pts)}},
                "score": t_vargan.finish(),
            },
            {
                "name": "berimbau", "gain": "-3dB", "pan": -0.26,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "jawharp",
                            "jawharp": {
                                "kind": "berimbau",
                                "vowel": {"value": 0.0, "mod": [{"src": "auto.vw", "amount": 1.0}]},
                                "breath": 0.10, "buzz": 0.64, "flutter": 0.0, "damp": 0.22,
                            },
                        }],
                        "amp": "2ms 0 1 480ms",
                    },
                },
                "auto": {"vw": {"points": pts_list(berim_vowel_pts)}},
                "score": t_berimbau.finish(),
            },
            {
                "name": "bbd_tzero_gtr", "gain": "-3dB", "pan": -0.14,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "guitar",
                            "guitar": {"kind": "electric", "pick_pos": 0.34, "palm": 0.08, "pickup": 0.68, "bend": 0.50, "fret": 0.48, "body": 0.72, "decay": 1.4},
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
            {"name": "bbd_solina", "gain": "-5.5dB", "pan": 0.30, "patch": "bbd-solina-pad", "score": t_solina_pad.finish()},
            {
                "name": "bbd_mistress_dx", "gain": "-3.5dB", "pan": -0.24,
                "patch": {
                    "synth": {
                        "layers": [{"type": "dx", "dx": {"kind": "epiano", "index": 0.68, "feedback": 0.44, "detune": 0.42, "decay": 0.62, "grit": 0.16}}],
                        "amp": "4ms 0 1 1.0s",
                    },
                    "fx": [
                        {
                            "type": "bbd", "kind": "mistress", "rate": 0.42, "depth": 0.82,
                            "feedback": {"value": 0.0, "mod": [{"src": "auto.fb", "amount": 1.0}]},
                            "manual": 0.44, "warmth": 0.50, "mix": 0.78,
                        },
                    ],
                },
                "auto": {"fb": {"points": pts_list(mistress_fb_pts)}},
                "score": t_mistress_dx.finish(),
            },
            {"name": "bbd_dim_rhodes", "gain": "-3dB", "pan": -0.22, "patch": "bbd-dimension-rhodes", "score": t_dim_rhodes.finish()},
            {
                "name": "disperse_laser", "gain": "-3.5dB", "pan": -0.12,
                "patch": {
                    "synth": {
                        "layers": [{"type": "acid", "acid": {"kind": "tb303", "cutoff": 0.42, "res": 0.76, "env_mod": 0.76, "decay": 0.46, "accent": 0.86, "drive": 0.48}}],
                        "amp": "2ms 0 1 180ms",
                    },
                    "fx": [{
                        "type": "disperse", "kind": "laser",
                        "freq": {"value": 220.0, "mod": [{"src": "auto.frq", "amount": 1.0}]},
                        "pinch": 0.84, "amount": 0.92, "spread": 0.58, "mix": 0.88,
                    }],
                },
                "auto": {"frq": {"points": pts_list(laser_freq_pts)}},
                "score": t_laser_acid.finish(),
            },
            {"name": "disperse_spring", "gain": "-2.5dB", "pan": -0.06, "patch": "disperse-spring-snare", "score": t_spring_snare.finish()},
            {"name": "disperse_prism", "gain": "-2.5dB", "pan": 0.20, "patch": "disperse-prism-pluck", "score": t_prism_pluck.finish()},
            {
                "name": "disperse_sub_kick", "gain": "-4dB", "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{"type": "snare", "snare": {"kind": "kick", "wires": 0.0, "swirl": 0.0, "damp": 0.24, "rim": 0.12, "shell": 0.82, "beater": 0.54, "decay": 0.95}}],
                        "amp": "1ms 0 1 550ms",
                    },
                    "fx": [
                        "disperse kind=sub freq=92 pinch=0.78 amount=0.85 spread=0.20 mix=0.82",
                        "aura kind=dbx120 warmth=0.40 amount=0.45 freq=85Hz mix=0.45",
                    ],
                },
                "score": t_sub_kick.finish(),
            },
            {
                "name": "lithophone", "gain": "-3.5dB", "pan": -0.34,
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
                },
                "score": t_angklung.finish(),
            },
            {
                "name": "upright_bass", "gain": "-3.5dB", "pan": 0.04,
                "patch": {
                    "synth": {
                        "layers": [{"type": "upright", "upright": {"kind": "upright", "body": 0.78, "bright": 0.52, "sustain": 0.74, "spread": 0.60, "slap": 0.24, "bend": 0.0, "bow": 0.0}}],
                        "amp": "8ms 0 1 900ms",
                    },
                },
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
                "name": "samba_cuica", "gain": "-4.5dB", "pan": 0.30,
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
                },
                "auto": {"bend": {"points": pts_list(cuica_bend_pts)}},
                "score": t_cuica.finish(),
            },
            {
                "name": "tambourine", "gain": "-5dB", "pan": 0.34,
                "patch": {
                    "synth": {
                        "layers": [{"type": "auxperc", "auxperc": {"kind": "tambourine", "bright": 0.74, "decay": "1.0s", "spread": 0.76, "scrape": 0.62}}],
                        "amp": "2ms 0 1 450ms",
                    },
                },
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
                "name": "f5_mandolin", "gain": "-3dB", "pan": -0.18,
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
                },
                "auto": {"trm": {"points": pts_list(mando_trem_pts)}},
                "score": t_mandolin.finish(),
            },
            {
                "name": "charango", "gain": "-4dB", "pan": 0.34,
                "patch": {
                    "synth": {
                        "layers": [{"type": "mandolin", "mandolin": {"kind": "charango", "body": 0.72, "course": 0.84, "bright": 0.74, "spread": 0.76, "tremolo": 0.30, "pick": 0.68}}],
                        "amp": "2ms 0 1 900ms",
                    },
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
