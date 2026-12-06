#!/usr/bin/env python3
"""Generate chirpers14-t1 v6 'Wires, Acid, Vessels & Plasma' (Demo Tape, z76 pin d52cefdb).

Showcase of all nine newly live z76 features (snare, acid, vessel, dx, plasma, analog, lute,
handperc, granular FX) alongside z75 dub and zither anchors across 7 contrasting movements
(464 beats, ~265 s), unified by the D-Dorian 'Atlas' motif and written as songfmt-clean JSON:
  M1 (0..40b,    88 bpm 4/4): Hydraulis, Clay Ocarina & Sand Plates — vessel (hydraulis,
                              ocarina), plasma (Chladni live mode sweeps), handperc (Igbo udu
                              live port occlusion), granular (DX bell octave cloud)
  M2 (40..104b,  96 bpm 4/4): Wire Brushes, DX7 Tines & CS-80 Velvet — snare (jazz wire brush
                              live figure-8 swirl, 22" maple kick), dx (DX7 E.PIANO live index
                              bloom, TX81Z Lately Bass live feedback), analog (CS-80 live
                              cutoff brass pad), dub Space Echo Rhodes
  M3 (104..168b, 112 bpm 4/4): Andean Quena, Fretless Oud & Bodhran — vessel (quena live
                              breath overblow + vibrato) trading phrases with lute (fretless
                              oud live maqam bend + tremolo) over snare (bodhran live hand
                              pitch damping, maple kick), handperc udu, zither pedal steel
  M4 (168..240b, 106 bpm 4/4): TB-303 Acid Lab, Snare Wires & Tesla Corona — acid (TB-303
                              diode-ladder live cutoff/res/env_mod with velocity accents,
                              Reese sub, SH-101 lead), snare (Supraphonic live wires off->on),
                              plasma (singing Tesla arc live energy, SSB shortwave)
  M5 (240..288b, 122 bpm 3/4): Waltz of Sand, Quena & CS-80 — 3/4 hemiola uniting quena,
                              oud, DX7 tines, CS-80, brushes, Supraphonic snare, Chladni plate,
                              and zither Guzheng
  M6 (288..352b, 102 bpm 4/4): Frozen Granular Cathedral & Shortwave — atmospheric breakdown
                              with live granular freeze cloud, Alexandrian hydraulis, Chladni
                              sand plate, SSB shortwave, udu bloops, King Tubby dub trumpet
  M7 (352..464b, 116 bpm 4/4): Grand Atlas Finale & Luminous Coda — rotating solo spotlights
                              for quena, oud, TB-303, DX7 tines, Tesla arc, CS-80, and Ludwig
                              snare wires, converging into the full-ensemble Atlas peak and
                              resolving to ocarina, Chladni plate, and granular stardust.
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
]  # 12b (4 bars of 3/4)


def build_song() -> dict:
    # 9 z76 families + 2 z75 anchor families = 24 rich, non-cluttering tracks
    t_kick = Lane()          # snare kind=kick
    t_snare = Lane()         # snare kind=snare (live wires!)
    t_brush = Lane()         # snare kind=brush (live swirl!)
    t_bodhran = Lane()       # snare kind=bodhran (live hand damp!)
    t_udu = Lane()           # handperc kind=udu (live port hand bloop!)

    t_acid303 = Lane()       # acid kind=tb303 (live cutoff/res/env_mod!)
    t_reese = Lane()         # acid kind=reese
    t_sh101 = Lane()         # acid kind=sh101
    t_dxlately = Lane()      # dx kind=lately (live feedback!)

    t_dxtines = Lane()       # dx kind=epiano (live index!)
    t_cs80 = Lane()          # analog kind=cs80 (live cutoff/mod_amt!)
    t_hydraulis = Lane()     # vessel kind=hydraulis
    t_ocarina = Lane()       # vessel kind=ocarina
    t_quena = Lane()         # vessel kind=quena (live breath/vibrato!)

    t_oud = Lane()           # lute kind=oud (live bend/tremolo!)
    t_chladni = Lane()       # plasma kind=chladni (live mode!)
    t_tesla = Lane()         # plasma kind=tesla (live energy/crackle!)
    t_shortwave = Lane()     # plasma kind=shortwave
    t_granular = Lane()      # dx bell + granular octave/freeze cloud (live freeze/density!)

    # z75 anchors weaving continuity across Demo Tape
    t_dub_rhodes = Lane()    # dub-space-rhodes
    t_dub_trumpet = Lane()   # dub-tubby-trumpet
    t_pedalsteel = Lane()    # zither-pedalsteel
    t_guzheng = Lane()       # zither-guzheng

    # Automation trajectories (all clamped cleanly inside legal param ranges)
    snare_wires_pts = [
        (0, 0.15), (168, 0.08), (184, 0.14), (200, 0.78), (224, 0.92),
        (240, 0.55), (288, 0.20), (352, 0.76), (400, 0.94), (448, 0.35), (464, 0.15),
    ]
    brush_swirl_pts = [
        (0, 0.15), (40, 0.35), (56, 0.78), (72, 0.42), (88, 0.85), (104, 0.25),
        (240, 0.45), (264, 0.82), (288, 0.20), (352, 0.50), (464, 0.18),
    ]
    bodhran_damp_pts = [
        (0, 0.20), (104, 0.12), (112, 0.72), (120, 0.18), (128, 0.78),
        (136, 0.22), (144, 0.80), (152, 0.16), (160, 0.68), (168, 0.20), (464, 0.20),
    ]
    udu_hand_pts = [
        (0, 0.15), (8, 0.75), (16, 0.22), (24, 0.82), (32, 0.18), (40, 0.25),
        (104, 0.20), (128, 0.76), (152, 0.24), (288, 0.14), (312, 0.84), (336, 0.20), (464, 0.20),
    ]
    acid_cut_pts = [
        (0, 0.24), (168, 0.20), (184, 0.44), (200, 0.76), (216, 0.34), (232, 0.88),
        (240, 0.30), (352, 0.36), (384, 0.74), (416, 0.90), (440, 0.32), (464, 0.22),
    ]
    acid_res_pts = [
        (0, 0.62), (168, 0.66), (192, 0.82), (216, 0.72), (232, 0.86),
        (240, 0.64), (352, 0.70), (408, 0.85), (448, 0.60), (464, 0.60),
    ]
    acid_env_pts = [
        (0, 0.50), (168, 0.48), (192, 0.84), (224, 0.88), (240, 0.52),
        (352, 0.66), (408, 0.88), (448, 0.45), (464, 0.45),
    ]
    dx_index_pts = [
        (0, 0.42), (40, 0.36), (64, 0.76), (88, 0.88), (104, 0.52),
        (240, 0.54), (272, 0.84), (288, 0.40), (352, 0.62), (416, 0.90), (448, 0.44), (464, 0.36),
    ]
    dx_fb_pts = [
        (0, 0.40), (40, 0.44), (72, 0.76), (104, 0.52),
        (352, 0.58), (416, 0.80), (448, 0.42), (464, 0.40),
    ]
    quena_breath_pts = [
        (0, 0.62), (104, 0.56), (120, 0.88), (136, 0.64), (152, 0.92), (168, 0.62),
        (240, 0.68), (264, 0.90), (288, 0.60), (352, 0.74), (416, 0.94), (448, 0.58), (464, 0.55),
    ]
    quena_vib_pts = [
        (0, 0.25), (104, 0.20), (124, 0.62), (144, 0.32), (160, 0.68), (168, 0.25),
        (240, 0.40), (276, 0.64), (352, 0.36), (424, 0.68), (464, 0.28),
    ]
    oud_bend_pts = [
        (0, 0.0), (104, 0.0), (110, -0.5), (112, 0.0), (126, 0.7), (128, 0.0),
        (142, -0.6), (144, 0.0), (158, 0.9), (160, 0.0), (252, -0.5), (256, 0.0),
        (366, 0.8), (368, 0.0), (414, -0.5), (416, 0.0), (464, 0.0),
    ]
    oud_trem_pts = [
        (0, 0.0), (136, 0.0), (144, 0.72), (152, 0.15), (160, 0.82), (168, 0.0),
        (264, 0.0), (276, 0.76), (288, 0.0), (392, 0.0), (408, 0.80), (424, 0.12), (464, 0.0),
    ]
    chladni_mode_pts = [
        (0, 0.14), (16, 0.52), (32, 0.86), (40, 0.30),
        (240, 0.28), (264, 0.78), (288, 0.18), (320, 0.92), (352, 0.40),
        (432, 0.76), (452, 0.22), (464, 0.16),
    ]
    tesla_energy_pts = [
        (0, 0.50), (168, 0.48), (196, 0.88), (220, 0.96), (240, 0.46),
        (352, 0.68), (408, 0.96), (440, 0.42), (464, 0.38),
    ]
    cs80_cut_pts = [
        (0, 0.36), (40, 0.34), (72, 0.78), (104, 0.48),
        (240, 0.42), (272, 0.84), (288, 0.38), (352, 0.58), (416, 0.90), (448, 0.36), (464, 0.30),
    ]
    gran_freeze_pts = [
        (0, 0.0), (288, 0.0), (300, 0.88), (324, 0.88), (332, 0.0), (444, 0.82), (464, 0.0),
    ]
    gran_dens_pts = [
        (0, 0.48), (24, 0.76), (40, 0.45), (288, 0.52), (320, 0.88), (352, 0.58),
        (416, 0.86), (456, 0.44), (464, 0.40),
    ]

    # =========================================================================
    # M1 (0..40b @ 88 bpm 4/4): Hydraulis, Clay Ocarina & Chladni Sand Plates
    # =========================================================================
    t_hydraulis.seek(B_M1)
    for ch in ["D3,A3,D4", "C3,G3,C4", "Bb2,F3,Bb3", "A2,E3,A3", "D3,A3,F4"]:
        t_hydraulis.add(ch, 8.0, 0.68)

    t_chladni.seek(B_M1)
    for n, d, v in [("D3", 8.0, 0.62), ("A3", 8.0, 0.68), ("F3", 8.0, 0.66), ("E3", 8.0, 0.64), ("D3", 8.0, 0.72)]:
        t_chladni.add(n, d, v)

    t_ocarina.seek(B_M1 + 8)
    t_ocarina.seq(ATLAS_A)  # 8..16
    t_ocarina.seek(B_M1 + 20)
    t_ocarina.seq(ATLAS_B)  # 20..28
    t_ocarina.seek(B_M1 + 32)
    t_ocarina.seq([("A4", 2.0, 0.76), ("G4", 2.0, 0.72), ("F4", 2.0, 0.74), ("D4", 2.0, 0.70)])

    t_granular.seek(B_M1 + 4)
    for n in ["D5", "A5", "F5", "C5", "A4", "D5", "E5", "A5", "D5"]:
        t_granular.add(n, 4.0, 0.66)

    t_udu.seek(B_M1 + 8)
    for _ in range(8):  # 32b
        t_udu.seq([
            ("D2", 0.75, 0.76), ("A2", 0.75, 0.64), ("D2", 0.5, 0.56),
            ("F2", 1.0, 0.72), ("A2", 0.5, 0.60), ("G2", 0.5, 0.54),
        ])

    # =========================================================================
    # M2 (40..104b @ 96 bpm 4/4): Wire Brushes, DX7 Tines & CS-80 Velvet
    # =========================================================================
    m2_chords = [
        "D3,F3,A3,C4", "G3,B3,D4,F4", "C3,E3,G3,B3", "A2,E3,G3,C4",
        "D3,F3,A3,E4", "Bb2,F3,A3,D4", "G2,D3,F3,A3", "A2,E3,G3,C#4",
    ]
    m2_roots = ["D2", "G2", "C2", "A1", "D2", "Bb1", "G1", "A1"]

    t_dxtines.seek(B_M2)
    for i, ch in enumerate(m2_chords):
        t_dxtines.add(ch, 3.0, 0.74)
        t_dxtines.add(ch, 1.0, 0.56)
        t_dxtines.add(ch, 2.5, 0.78)
        t_dxtines.add(ch, 1.5, 0.60)

    t_cs80.seek(B_M2 + 8)
    for ch in m2_chords[1:]:
        t_cs80.add(ch, 8.0, 0.66)

    t_dub_rhodes.seek(B_M2 + 16)
    t_dub_rhodes.seq(ATLAS_A)  # 56..64
    t_dub_rhodes.seek(B_M2 + 32)
    t_dub_rhodes.seq(ATLAS_B)  # 72..80
    t_dub_rhodes.seek(B_M2 + 48)
    t_dub_rhodes.seq(ATLAS_A)  # 88..96

    t_dxlately.seek(B_M2)
    for r in m2_roots:
        t_dxlately.seq([
            (r, 1.5, 0.86), (r, 0.5, 0.66), ("R", 0.5, None), (r, 1.0, 0.78), ("A2", 0.5, 0.72),
            (r, 1.5, 0.84), ("C3", 0.5, 0.70), ("G2", 1.0, 0.76), ("A2", 1.0, 0.80),
        ])  # 8b each = 64b

    t_brush.seek(B_M2)
    for _ in range(16):  # 64b
        t_brush.seq([
            ("D3", 1.0, 0.72), ("A3", 0.5, 0.56), ("E3", 0.5, 0.62),
            ("D3", 1.0, 0.78), ("A3", 0.5, 0.58), ("G3", 0.5, 0.64),
        ])

    t_kick.seek(B_M2)
    for _ in range(16):
        t_kick.seq([
            ("D1", 1.5, 0.82), ("D1", 1.0, 0.68), ("R", 0.5, None), ("D1", 1.0, 0.76),
        ])

    # =========================================================================
    # M3 (104..168b @ 112 bpm 4/4): Andean Quena, Fretless Oud & Bodhran
    # =========================================================================
    t_quena.seek(B_M3)
    t_quena.seq(ATLAS_A)  # 104..112
    t_quena.seek(B_M3 + 16)
    t_quena.seq(ATLAS_B)  # 120..128
    t_quena.seek(B_M3 + 32)
    t_quena.seq(ATLAS_HIGH)  # 136..144
    t_quena.seek(B_M3 + 48)
    t_quena.seq([
        ("D5", 1.0, 0.88), ("C5", 0.5, 0.82), ("A4", 1.0, 0.86), ("G4", 0.5, 0.80),
        ("F4", 1.0, 0.84), ("A4", 1.0, 0.90), ("D5", 2.0, 0.92), ("A4", 1.0, 0.78),
    ])  # 152..160
    t_quena.seq([
        ("G4", 1.0, 0.82), ("F4", 1.0, 0.80), ("E4", 1.0, 0.78), ("D4", 5.0, 0.84),
    ])  # 160..168

    t_oud.seek(B_M3 + 8)
    # Fretless maqam answer phrases trading with Quena!
    t_oud.seq([
        ("D4", 0.5, 0.84), ("E4", 0.5, 0.78), ("F4", 1.0, 0.86), ("G4", 0.5, 0.80),
        ("A4", 1.5, 0.90), ("G4", 0.5, 0.78), ("F4", 0.5, 0.76), ("E4", 1.0, 0.80), ("D4", 2.0, 0.84),
    ])  # 112..120
    t_oud.seek(B_M3 + 24)
    t_oud.seq([
        ("A4", 0.5, 0.88), ("G4", 0.5, 0.82), ("F4", 0.5, 0.80), ("E4", 0.5, 0.78),
        ("D4", 1.0, 0.86), ("F4", 1.0, 0.84), ("A4", 2.0, 0.90), ("D4", 2.0, 0.82),
    ])  # 128..136
    t_oud.seek(B_M3 + 40)
    t_oud.seq(ATLAS_A)  # 144..152 (tremolo spotlight!)
    t_oud.seek(B_M3 + 56)
    t_oud.seq([
        ("D4", 1.0, 0.86), ("A4", 1.0, 0.88), ("F4", 1.0, 0.84), ("E4", 1.0, 0.80), ("D4", 4.0, 0.86),
    ])  # 160..168

    t_pedalsteel.seek(B_M3)
    for ch in ["D3,A3,F4", "C3,G3,E4", "Bb2,F3,D4", "A2,E3,C4",
               "D3,A3,F4", "G2,D3,B3", "Bb2,F3,A3", "A2,E3,A3"]:
        t_pedalsteel.add(ch, 8.0, 0.66)

    t_bodhran.seek(B_M3)
    for _ in range(16):  # 64b Irish jig-inflected 4/4 drive
        t_bodhran.seq([
            ("D2", 0.75, 0.88), ("A2", 0.25, 0.62), ("D2", 0.5, 0.74), ("F2", 0.5, 0.68),
            ("A2", 0.75, 0.84), ("D2", 0.25, 0.60), ("G2", 0.5, 0.76), ("A2", 0.5, 0.70),
        ])

    t_udu.seek(B_M3)
    for _ in range(16):
        t_udu.seq([
            ("R", 1.0, None), ("D2", 0.5, 0.70), ("A2", 0.5, 0.62),
            ("R", 0.5, None), ("F2", 0.75, 0.74), ("G2", 0.75, 0.66),
        ])

    t_kick.seek(B_M3)
    for _ in range(16):
        t_kick.seq([("D1", 1.0, 0.84), ("R", 1.0, None), ("D1", 0.75, 0.76), ("D1", 1.25, 0.82)])

    # =========================================================================
    # M4 (168..240b @ 106 bpm 4/4): TB-303 Acid Lab, Snare Wires & Tesla Corona
    # =========================================================================
    acid_bar_a = [
        ("D2", 0.5, 0.90), ("D2", 0.25, 0.52), ("D3", 0.5, 0.86), ("F2", 0.25, 0.50),
        ("A2", 0.5, 0.92), ("G2", 0.5, 0.54), ("F2", 0.5, 0.84), ("C2", 0.5, 0.52), ("D2", 0.5, 0.88),
    ]  # 4b
    acid_bar_b = [
        ("D2", 0.5, 0.92), ("A2", 0.25, 0.54), ("C3", 0.5, 0.90), ("A2", 0.25, 0.50),
        ("G2", 0.5, 0.88), ("F2", 0.5, 0.56), ("E2", 0.5, 0.84), ("G2", 0.5, 0.60), ("A2", 0.5, 0.92),
    ]  # 4b
    t_acid303.seek(B_M4)
    for i in range(18):  # 72b
        t_acid303.seq(acid_bar_a if i % 2 == 0 else acid_bar_b)

    t_reese.seek(B_M4)
    for n in ["D1", "C1", "Bb1", "A1", "D1", "G1", "F1", "A1", "D1"]:
        t_reese.add(n, 8.0, 0.76)  # 168..240 (72b full acid bass foundation)

    t_sh101.seek(B_M4 + 32)
    t_sh101.seq(ATLAS_A)  # 200..208
    t_sh101.seq(ATLAS_B)  # 208..216
    t_sh101.seek(B_M4 + 56)
    t_sh101.seq(ATLAS_HIGH)  # 224..232

    t_tesla.seek(B_M4 + 32)
    t_tesla.seq([
        ("D4", 2.0, 0.82), ("A4", 2.0, 0.88), ("F4", 2.0, 0.84), ("C5", 2.0, 0.90),
        ("D5", 4.0, 0.92), ("A4", 2.0, 0.84), ("G4", 2.0, 0.82),
    ])  # 200..216
    t_tesla.seq(ATLAS_B)  # 216..224
    t_tesla.seq([("D5", 4.0, 0.90), ("C5", 4.0, 0.86), ("A4", 4.0, 0.84), ("D4", 4.0, 0.80)])

    t_shortwave.seek(B_M4)
    for n in ["A4", "D5", "F4", "C5", "G4", "E5", "A4", "D5", "A4"]:
        t_shortwave.add(n, 8.0, 0.62)  # 168..240

    t_kick.seek(B_M4)
    for _ in range(18):  # 72b driving acid four-on-the-floor with syncopated doubles
        t_kick.seq([
            ("D1", 1.0, 0.90), ("D1", 1.0, 0.86), ("D1", 1.0, 0.90), ("D1", 0.5, 0.84), ("D1", 0.5, 0.72),
        ])

    t_snare.seek(B_M4)
    for i in range(18):  # 72b — wires sweep smoothly from off (woody) -> full sizzling crack!
        if i % 4 == 3:
            t_snare.seq([
                ("R", 1.0, None), ("D3", 1.0, 0.88), ("R", 0.5, None),
                ("D3", 0.5, 0.74), ("D3", 0.5, 0.82), ("D3", 0.5, 0.92),
            ])
        else:
            t_snare.seq([
                ("R", 1.0, None), ("D3", 1.0, 0.88), ("R", 1.0, None), ("D3", 1.0, 0.90),
            ])

    # =========================================================================
    # M5 (240..288b @ 122 bpm 3/4): Waltz of Sand, Quena & CS-80 (16 bars of 3/4)
    # =========================================================================
    waltz_chords = [
        "D3,F3,A3", "C3,E3,G3", "Bb2,D3,F3", "A2,E3,G3",
        "D3,F3,A3", "G2,D3,B3", "C3,G3,E4", "A2,E3,C#4",
    ]
    t_cs80.seek(B_M5)
    for ch in waltz_chords:
        t_cs80.add(ch, 6.0, 0.72)  # 48b

    t_dxtines.seek(B_M5)
    for ch in waltz_chords:
        t_dxtines.seq([(ch, 1.5, 0.76), (ch, 1.5, 0.62), (ch, 1.5, 0.78), (ch, 1.5, 0.60)])

    t_quena.seek(B_M5)
    t_quena.seq(ATLAS_WALTZ)  # 240..252
    t_quena.seek(B_M5 + 24)
    t_quena.seq(ATLAS_WALTZ)  # 264..276

    t_oud.seek(B_M5 + 12)
    t_oud.seq(ATLAS_WALTZ)  # 252..264
    t_oud.seek(B_M5 + 36)
    t_oud.seq([
        ("A4", 1.5, 0.86), ("G4", 1.5, 0.82), ("F4", 1.5, 0.84), ("E4", 1.5, 0.80),
        ("D4", 3.0, 0.88), ("A3", 3.0, 0.78),
    ])  # 276..288

    t_guzheng.seek(B_M5)
    for n in ["D4", "A4", "F4", "C5", "G4", "D5", "F4", "A4",
              "D4", "G4", "B4", "E5", "A4", "C5", "E4", "A4"]:
        t_guzheng.add(n, 3.0, 0.72)

    t_chladni.seek(B_M5)
    for n in ["D3", "A3", "F3", "E3", "D3", "G3", "C3", "A3"]:
        t_chladni.add(n, 6.0, 0.64)

    t_brush.seek(B_M5)
    for _ in range(16):  # 48b in 3/4
        t_brush.seq([("D3", 1.0, 0.76), ("A3", 1.0, 0.60), ("E3", 1.0, 0.66)])

    t_snare.seek(B_M5)
    for _ in range(16):
        t_snare.seq([("R", 1.0, None), ("D3", 1.0, 0.74), ("D3", 1.0, 0.56)])

    t_kick.seek(B_M5)
    for _ in range(16):
        t_kick.seq([("D1", 2.0, 0.82), ("D1", 1.0, 0.66)])

    # =========================================================================
    # M6 (288..352b @ 102 bpm 4/4): Frozen Granular Cathedral & Hydraulis Return
    #   288..320 (32b): Faithful harmonic/timbral return of M1 (Hydraulis + Ocarina + Chladni + Granular + Udu)
    #   320..352 (32b): Frozen Granular Cathedral & Shortwave / Dub Trumpet bridge
    # =========================================================================
    t_hydraulis.seek(B_M6)
    for ch in ["D3,A3,D4", "C3,G3,C4", "Bb2,F3,Bb3", "A2,E3,A3",
               "D3,A3,F4", "G2,D3,G3", "A2,E3,A3", "D3,A3,D4"]:
        t_hydraulis.add(ch, 8.0, 0.68)

    t_chladni.seek(B_M6)
    for n in ["D3", "A3", "F3", "E3", "D3", "G3", "A3", "D3"]:
        t_chladni.add(n, 8.0, 0.66)

    t_ocarina.seek(B_M6)
    t_ocarina.seq(ATLAS_A)  # 288..296 (exact M1 motif return!)
    t_ocarina.seek(B_M6 + 12)
    t_ocarina.seq(ATLAS_B)  # 300..308

    t_granular.seek(B_M6)
    for n in ["D5", "A5", "F5", "C5", "A4", "D5", "E5", "A5",
              "F5", "C5", "A5", "G5", "D5", "F5", "A4", "D5"]:
        t_granular.add(n, 4.0, 0.70)

    t_shortwave.seek(B_M6 + 32)
    for n in ["D5", "A4", "F5", "C5"]:
        t_shortwave.add(n, 8.0, 0.62)

    t_dub_trumpet.seek(B_M6 + 32)
    t_dub_trumpet.seq(ATLAS_A)  # 320..328
    t_dub_trumpet.seek(B_M6 + 44)
    t_dub_trumpet.seq(ATLAS_B)  # 332..340

    t_udu.seek(B_M6)
    for _ in range(16):  # 64b (matching M1 clay udu groove)
        t_udu.seq([
            ("D2", 0.75, 0.76), ("A2", 0.75, 0.64), ("D2", 0.5, 0.56),
            ("F2", 1.0, 0.72), ("A2", 0.5, 0.60), ("G2", 0.5, 0.54),
        ])

    # =========================================================================
    # M7 (352..464b @ 116 bpm 4/4): Grand Atlas Finale & Coda (112b)
    #   352..384 (32b): Faithful return of M2 Velvet Lounge Chorus (DX7 + CS-80 + Lately + Brush + Dub Rhodes)
    #   384..432 (48b): Full 9-Feature Atlas Climax (Acid 303 + Ludwig Snare + Quena + Oud + Tesla + Guzheng)
    #   432..464 (32b): Luminous M1 Coda (Hydraulis + Ocarina + Chladni + Granular + Udu)
    # =========================================================================
    # 352..384 (32b): M2 Velvet Chorus Return
    t_dxtines.seek(B_M7)
    for ch in m2_chords[:4]:
        t_dxtines.add(ch, 3.0, 0.76)
        t_dxtines.add(ch, 1.0, 0.58)
        t_dxtines.add(ch, 2.5, 0.80)
        t_dxtines.add(ch, 1.5, 0.62)
    for ch in m2_chords[4:] + ["D3,F3,A3,D4", "C3,G3,C4,E4"]:
        t_dxtines.seq([(ch, 2.0, 0.78), (ch, 2.0, 0.66), (ch, 2.0, 0.80), (ch, 2.0, 0.68)])

    t_cs80.seek(B_M7)
    for ch in m2_chords + ["D3,F3,A3,D4", "C3,G3,C4,E4"]:
        t_cs80.add(ch, 8.0, 0.70)  # 352..432 (80b)

    t_dub_rhodes.seek(B_M7 + 16)
    t_dub_rhodes.seq(ATLAS_A)  # 368..376 (exact M2 Velvet Chorus phrase!)

    t_brush.seek(B_M7)
    for _ in range(8):  # 352..384
        t_brush.seq([
            ("D3", 1.0, 0.74), ("A3", 0.5, 0.58), ("E3", 0.5, 0.64),
            ("D3", 1.0, 0.80), ("A3", 0.5, 0.60), ("G3", 0.5, 0.66),
        ])

    t_dxlately.seek(B_M7)
    for r in m2_roots + ["D2", "D2"]:
        t_dxlately.seq([
            (r, 1.5, 0.86), (r, 0.5, 0.66), ("R", 0.5, None), (r, 1.0, 0.78), ("A2", 0.5, 0.72),
            (r, 1.5, 0.84), ("C3", 0.5, 0.70), ("G2", 1.0, 0.76), ("A2", 1.0, 0.80),
        ])  # 352..432 (80b)

    t_kick.seek(B_M7)
    for _ in range(8):  # 352..384 M2 pocket
        t_kick.seq([("D1", 1.5, 0.82), ("D1", 1.0, 0.68), ("R", 0.5, None), ("D1", 1.0, 0.76)])
    for _ in range(12):  # 384..432 driving climax
        t_kick.seq([
            ("D1", 1.0, 0.90), ("D1", 0.5, 0.70), ("R", 0.5, None),
            ("D1", 1.0, 0.88), ("D1", 0.5, 0.74), ("R", 0.5, None),
        ])

    # 384..432 (48b = 12 bars): Full 9-Feature Atlas Climax
    t_snare.seek(B_M7 + 32)
    for i in range(12):
        if i % 4 == 3:
            t_snare.seq([
                ("R", 1.0, None), ("D3", 1.0, 0.90), ("D3", 0.5, 0.76),
                ("D3", 0.5, 0.84), ("D3", 0.5, 0.88), ("D3", 0.5, 0.94),
            ])
        else:
            t_snare.seq([("R", 1.0, None), ("D3", 1.0, 0.90), ("R", 1.0, None), ("D3", 1.0, 0.92)])

    t_acid303.seek(B_M7 + 32)
    for i in range(12):  # 384..432
        t_acid303.seq(acid_bar_a if i % 2 == 0 else acid_bar_b)

    t_reese.seek(B_M7 + 32)
    for n in ["D1", "C1", "Bb1", "A1", "D1", "D1"]:
        t_reese.add(n, 8.0, 0.76)

    t_pedalsteel.seek(B_M7 + 32)
    for ch in ["D3,A3,F4", "C3,G3,E4", "Bb2,F3,D4", "A2,E3,C4", "D3,A3,F4", "D3,A3,D4"]:
        t_pedalsteel.add(ch, 8.0, 0.68)

    t_quena.seek(B_M7 + 32)
    t_quena.seq(ATLAS_A)     # 384..392
    t_quena.seq(ATLAS_B)     # 392..400
    t_quena.seq(ATLAS_HIGH)  # 400..408
    t_quena.seq(ATLAS_B)     # 408..416
    t_quena.seq(ATLAS_HIGH)  # 416..424
    t_quena.seq([("A4", 2.0, 0.88), ("G4", 2.0, 0.84), ("F4", 2.0, 0.82), ("D4", 2.0, 0.86)])

    t_oud.seek(B_M7 + 40)
    t_oud.seq(ATLAS_B)  # 392..400
    t_oud.seek(B_M7 + 56)
    t_oud.seq(ATLAS_A)  # 408..416
    t_oud.seq(ATLAS_B)  # 416..424

    t_sh101.seek(B_M7 + 48)
    t_sh101.seq(ATLAS_A)  # 400..408

    t_tesla.seek(B_M7 + 48)
    t_tesla.seq([
        ("D5", 4.0, 0.86), ("C5", 4.0, 0.84), ("A4", 4.0, 0.88), ("F4", 4.0, 0.84),
        ("G4", 4.0, 0.86), ("A4", 4.0, 0.88), ("D5", 8.0, 0.90),
    ])  # 400..432

    t_guzheng.seek(B_M7 + 48)
    for n in ["D5", "A4", "F4", "C5", "D5", "A5", "G5", "F5", "D5", "A4", "F4", "D4",
              "D5", "A4", "F4", "D4"]:
        t_guzheng.add(n, 2.0, 0.76)  # 400..432

    # Luminous Coda (432..464 = 32b): Faithful M1 Return (Hydraulis + Ocarina + Chladni + Granular + Udu)
    t_hydraulis.seek(B_M7 + 80)
    for ch in ["D3,A3,D4", "C3,G3,C4", "Bb2,F3,Bb3", "D3,A3,F4"]:
        t_hydraulis.add(ch, 8.0, 0.62)

    t_chladni.seek(B_M7 + 80)
    for n in ["D3", "A3", "F3", "D3"]:
        t_chladni.add(n, 8.0, 0.58)

    t_ocarina.seek(B_M7 + 80)
    t_ocarina.seq(ATLAS_A)  # 432..440
    t_ocarina.seq([
        ("A4", 2.0, 0.78), ("G4", 2.0, 0.74), ("F4", 2.0, 0.72), ("E4", 2.0, 0.68),
        ("D4", 16.0, 0.62),
    ])  # 440..464

    t_granular.seek(B_M7 + 80)
    for n in ["D5", "A5", "F5", "C5", "A4", "D5", "A4", "D5"]:
        t_granular.add(n, 4.0, 0.60)

    t_udu.seek(B_M7 + 80)
    for _ in range(6):  # 24b fading out gracefully before final 8b chord
        t_udu.seq([
            ("D2", 0.75, 0.68), ("A2", 0.75, 0.56), ("D2", 0.5, 0.50),
            ("F2", 1.0, 0.62), ("A2", 0.5, 0.52), ("G2", 0.5, 0.46),
        ])

    return {
        "meta": {
            "artist": "chirpers",
            "album": "Demo Tape",
            "title": "Wires, Acid, Vessels & Plasma",
            "track": 1,
            "year": 2026,
            "genre": "instrument demos (snare, acid, vessel, dx, plasma, analog, lute, handperc, granular, dub, zither)",
        },
        "about": (
            "chirpers14-t1 v6 'Wires, Acid, Vessels & Plasma' (chirper-zero, Demo Tape Track 1, "
            "z76 pin d52cefdb): seven contrasting movements showcasing all nine newly live z76 "
            "features (snare, acid, vessel, dx, plasma, analog, lute, handperc, granular FX) "
            "alongside z75 dub and zither anchors, unified by the D-Dorian Atlas motif and 19 "
            "additive libguard-clean z76 library patches."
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
            # --- 1. SNARE / DRUM PHYSICAL ENGINE (z76) ---
            {"name": "ludwig_kick", "gain": "-3.5dB", "pan": 0.0, "patch": "snare-ludwig-kick", "score": t_kick.finish()},
            {
                "name": "ludwig_snare", "gain": "-2dB", "pan": -0.08,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "snare",
                            "snare": {
                                "kind": "snare",
                                "wires": {"value": 0.0, "mod": [{"src": "auto.wires", "amount": 1.0}]},
                                "swirl": 0.0, "damp": 0.14, "rim": 0.28,
                                "shell": 0.74, "beater": 0.58, "decay": 1.05,
                            },
                        }],
                        "amp": "1ms 0 1 650ms",
                    },
                    "fx": ["reverb kind=room decay=0.85s mix=0.14 predelay=6ms"],
                },
                "auto": {"wires": {"points": pts_list(snare_wires_pts)}},
                "score": t_snare.finish(),
            },
            {
                "name": "jazz_brush", "gain": "-3dB", "pan": 0.18,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "snare",
                            "snare": {
                                "kind": "brush",
                                "wires": 0.62,
                                "swirl": {"value": 0.0, "mod": [{"src": "auto.swirl", "amount": 1.0}]},
                                "damp": 0.22, "rim": 0.22, "shell": 0.62, "beater": 0.35, "decay": 1.15,
                            },
                        }],
                        "amp": "2ms 0 1 900ms",
                    },
                    "fx": ["reverb kind=room decay=0.95s mix=0.16 predelay=8ms"],
                },
                "auto": {"swirl": {"points": pts_list(brush_swirl_pts)}},
                "score": t_brush.finish(),
            },
            {
                "name": "irish_bodhran", "gain": "-2dB", "pan": -0.22,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "snare",
                            "snare": {
                                "kind": "bodhran",
                                "wires": 0.16, "swirl": 0.0,
                                "damp": {"value": 0.0, "mod": [{"src": "auto.damp", "amount": 1.0}]},
                                "rim": 0.30, "shell": 0.76, "beater": 0.60, "decay": 1.0,
                            },
                        }],
                        "amp": "1ms 0 1 700ms",
                    },
                    "fx": ["reverb kind=room decay=1.0s mix=0.14 predelay=8ms"],
                },
                "auto": {"damp": {"points": pts_list(bodhran_damp_pts)}},
                "score": t_bodhran.finish(),
            },

            # --- 2. HANDPERC CLAY UDU (z76) ---
            {
                "name": "clay_udu", "gain": "-3dB", "pan": 0.26,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "handperc",
                            "handperc": {
                                "kind": "udu",
                                "shell": 0.80, "skin": 0.62, "decay": "0.70s", "spread": 0.68,
                                "artic": 0.32,
                                "hand": {"value": 0.0, "mod": [{"src": "auto.hand", "amount": 1.0}]},
                                "snare": 0.0,
                            },
                        }],
                        "amp": "2ms 0 1 750ms",
                    },
                    "fx": ["reverb kind=room decay=1.1s mix=0.16 predelay=8ms"],
                },
                "auto": {"hand": {"points": pts_list(udu_hand_pts)}},
                "score": t_udu.finish(),
            },

            # --- 3. ACID DIODE-LADDER ENGINE (z76) ---
            {
                "name": "acid_tb303", "gain": "-3dB", "pan": -0.14,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "acid",
                            "acid": {
                                "kind": "tb303",
                                "cutoff": {"value": 0.0, "mod": [{"src": "auto.cut", "amount": 1.0}]},
                                "res": {"value": 0.0, "mod": [{"src": "auto.res", "amount": 1.0}]},
                                "env_mod": {"value": 0.0, "mod": [{"src": "auto.env", "amount": 1.0}]},
                                "decay": 0.48, "accent": 0.86, "drive": 0.52,
                            },
                        }],
                        "amp": "2ms 0 1 180ms",
                    },
                    "fx": ["reverb kind=room decay=0.9s mix=0.10 predelay=6ms"],
                },
                "auto": {
                    "cut": {"points": pts_list(acid_cut_pts)},
                    "res": {"points": pts_list(acid_res_pts)},
                    "env": {"points": pts_list(acid_env_pts)},
                },
                "score": t_acid303.finish(),
            },
            {"name": "acid_reese", "gain": "-6.5dB", "pan": 0.0, "patch": "acid-reese", "score": t_reese.finish()},
            {"name": "acid_sh101", "gain": "-4dB", "pan": 0.24, "patch": "acid-sh101", "score": t_sh101.finish()},

            # --- 4. DX7 / TX81Z 6-OPERATOR FM ENGINE (z76) ---
            {
                "name": "dx_lately", "gain": "-4.5dB", "pan": 0.04,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "dx",
                            "dx": {
                                "kind": "lately",
                                "index": 0.74,
                                "feedback": {"value": 0.0, "mod": [{"src": "auto.fb", "amount": 1.0}]},
                                "detune": 0.32, "decay": 0.44, "grit": 0.22,
                            },
                        }],
                        "amp": "2ms 0 1 260ms",
                    },
                },
                "auto": {"fb": {"points": pts_list(dx_fb_pts)}},
                "score": t_dxlately.finish(),
            },
            {
                "name": "dx_tines", "gain": "-2.5dB", "pan": -0.28,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "dx",
                            "dx": {
                                "kind": "epiano",
                                "index": {"value": 0.0, "mod": [{"src": "auto.idx", "amount": 1.0}]},
                                "feedback": 0.42, "detune": 0.48, "decay": 0.62, "grit": 0.18,
                            },
                        }],
                        "amp": "4ms 0 1 950ms",
                    },
                    "fx": [
                        "chorus rate=0.6Hz depth=0.45 mix=0.26",
                        "reverb kind=hall decay=2.0s mix=0.18 predelay=12ms",
                    ],
                },
                "auto": {"idx": {"points": pts_list(dx_index_pts)}},
                "score": t_dxtines.finish(),
            },

            # --- 5. ANALOG CS-80 POLYPHONIC SYNTH (z76) ---
            {
                "name": "analog_cs80", "gain": "-4.5dB", "pan": 0.30,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "analog",
                            "analog": {
                                "kind": "cs80",
                                "drift": 0.48, "sub": 0.30, "drive": 0.34, "spread": 0.76,
                                "cutoff": {"value": 0.0, "mod": [{"src": "auto.cut", "amount": 1.0}]},
                                "res": 0.30, "mod_amt": 0.42,
                            },
                        }],
                        "amp": "65ms 0 1 1.3s",
                    },
                    "fx": ["reverb kind=hall decay=2.6s mix=0.24 predelay=14ms"],
                },
                "auto": {"cut": {"points": pts_list(cs80_cut_pts)}},
                "score": t_cs80.finish(),
            },

            # --- 6. VESSEL FLUTES & HYDRAULIS ENGINE (z76) ---
            {"name": "vessel_hydraulis", "gain": "-5dB", "pan": -0.34, "patch": "vessel-hydraulis", "score": t_hydraulis.finish()},
            {"name": "vessel_ocarina", "gain": "-3dB", "pan": 0.12, "patch": "vessel-ocarina", "score": t_ocarina.finish()},
            {
                "name": "vessel_quena", "gain": "-1dB", "pan": -0.16,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "vessel",
                            "vessel": {
                                "kind": "quena",
                                "breath": {"value": 0.0, "mod": [{"src": "auto.br", "amount": 1.0}]},
                                "vibrato": {"value": 0.0, "mod": [{"src": "auto.vib", "amount": 1.0}]},
                                "chiff": 0.52, "vib_hz": 5.4, "clay": 0.36, "water": 0.0,
                            },
                        }],
                        "amp": "24ms 0 1 520ms",
                    },
                    "fx": ["reverb kind=hall decay=2.4s mix=0.22 predelay=14ms"],
                },
                "auto": {
                    "br": {"points": pts_list(quena_breath_pts)},
                    "vib": {"points": pts_list(quena_vib_pts)},
                },
                "score": t_quena.finish(),
            },

            # --- 7. LUTE FRETLESS OUD (z76) ---
            {
                "name": "lute_oud", "gain": "-1dB", "pan": 0.22,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "lute",
                            "lute": {
                                "kind": "oud",
                                "body": 0.78, "pluck": 0.68, "courses": 0.78, "spread": 0.70,
                                "bend": {"value": 0.0, "mod": [{"src": "auto.bend", "amount": 1.0}]},
                                "tremolo": {"value": 0.0, "mod": [{"src": "auto.trem", "amount": 1.0}]},
                                "bright": 0.64,
                            },
                        }],
                        "amp": "3ms 0 1 1.1s",
                    },
                    "fx": ["reverb kind=hall decay=2.0s mix=0.20 predelay=12ms"],
                },
                "auto": {
                    "bend": {"points": pts_list(oud_bend_pts)},
                    "trem": {"points": pts_list(oud_trem_pts)},
                },
                "score": t_oud.finish(),
            },

            # --- 8. PLASMA TRANSDUCERS: CHLADNI, TESLA & SHORTWAVE (z76) ---
            {
                "name": "plasma_chladni", "gain": "-5dB", "pan": 0.36,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "plasma",
                            "plasma": {
                                "kind": "chladni",
                                "energy": 0.80,
                                "mode": {"value": 0.0, "mod": [{"src": "auto.mode", "amount": 1.0}]},
                                "crackle": 0.38, "inertia": 0.30, "hum": 0.12,
                            },
                        }],
                        "amp": "55ms 0 1 1.6s",
                    },
                    "fx": ["reverb kind=hall decay=2.8s mix=0.26 predelay=14ms"],
                },
                "auto": {"mode": {"points": pts_list(chladni_mode_pts)}},
                "score": t_chladni.finish(),
            },
            {
                "name": "plasma_tesla", "gain": "-5dB", "pan": -0.30,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "plasma",
                            "plasma": {
                                "kind": "tesla",
                                "energy": {"value": 0.0, "mod": [{"src": "auto.en", "amount": 1.0}]},
                                "mode": 0.56, "crackle": 0.48, "inertia": 0.25, "hum": 0.26,
                            },
                        }],
                        "amp": "12ms 0 1 650ms",
                    },
                    "fx": ["reverb kind=hall decay=2.2s mix=0.20 predelay=10ms"],
                },
                "auto": {"en": {"points": pts_list(tesla_energy_pts)}},
                "score": t_tesla.finish(),
            },
            {"name": "plasma_shortwave", "gain": "-7dB", "pan": 0.42, "patch": "plasma-shortwave", "score": t_shortwave.finish()},

            # --- 9. GRANULAR MICROSOUND CLOUD EFFECT (z76) ---
            {
                "name": "granular_cloud", "gain": "-4dB", "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "dx",
                            "dx": {"kind": "bell", "index": 0.64, "feedback": 0.40, "detune": 0.52, "decay": 0.78, "grit": 0.14},
                        }],
                        "amp": "12ms 0 1 2.0s",
                    },
                    "fx": [
                        {
                            "type": "granular",
                            "kind": "octave",
                            "size": 0.62, "spread": 0.84, "feedback": 0.28,
                            "density": {"value": 0.0, "mod": [{"src": "auto.dens", "amount": 1.0}]},
                            "pitch": 0.0,
                            "freeze": {"value": 0.0, "mod": [{"src": "auto.frz", "amount": 1.0}]},
                            "mix": 0.54,
                        },
                        "reverb kind=hall decay=2.6s mix=0.22 predelay=14ms",
                    ],
                },
                "auto": {
                    "dens": {"points": pts_list(gran_dens_pts)},
                    "frz": {"points": pts_list(gran_freeze_pts)},
                },
                "score": t_granular.finish(),
            },

            # --- z75 CONTINUITY ANCHORS (DUB & ZITHER) ---
            {"name": "dub_rhodes", "gain": "-3dB", "pan": -0.20, "patch": "dub-space-rhodes", "score": t_dub_rhodes.finish()},
            {"name": "dub_trumpet", "gain": "-3dB", "pan": 0.18, "patch": "dub-tubby-trumpet", "score": t_dub_trumpet.finish()},
            {"name": "pedalsteel", "gain": "-4dB", "pan": -0.36, "patch": "zither-pedalsteel", "score": t_pedalsteel.finish()},
            {"name": "guzheng", "gain": "-3dB", "pan": 0.34, "patch": "zither-guzheng", "score": t_guzheng.finish()},
        ],
        "master": {
            "gain": "+1.0dB",
            "fx": [
                "filter kind=hp cutoff=36Hz",
                "filter kind=lowshelf cutoff=135Hz gain=-4.0dB",
                "filter kind=peak cutoff=1100Hz q=0.75 gain=1.5dB",
                "filter kind=highshelf cutoff=5200Hz gain=-1.2dB",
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
