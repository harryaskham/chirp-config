#!/usr/bin/env python3
"""Generate chirpers14-t1 v9 'Silk Fiddles, Taiko Thunder & Spiral Resonators' (z79 pin cde02779).

Showcase of ALL SIX newly live z79 engines — fiddle (all 5 kinds), resonator (all 5 kinds),
freqshift (all 5 topologies), taiko (all 5 kinds), consort (all 5 kinds), and curio (all 5
kinds) — woven with crisp z78/z77 anchors across 7 contrasting rondo movements (464 beats,
~263 s), unified by the D-Dorian 'Atlas' motif and written as songfmt-clean JSON:

  M1 (0..40b,    88 bpm 4/4): Silk Road Steppe Dawn —
                              fiddle:morinkhuur drone + fiddle:erhu (live crying slide meend
                              & bow swell) + fiddle:sarangi (tarab shimmer) + consort:viol +
                              consort:serpent bass + resonator:tube harmonic cloud
  M2 (40..104b,  96 bpm 4/4): O-Daiko Thunder, Hardingfele & Marimba Chord Resonator —
                              taiko:taiko (live center don -> wooden ka rim & roll crescendos)
                              + taiko:grancassa + taiko:bendir buzz frame drum + fiddle:hardanger
                              + resonator:marimba (live tune chord changes 0/+5/-2/+7 st!) +
                              curio:toypiano + freqshift:dual wide counter-shifted Rhodes +
                              Jaco fretless bass
  M3 (104..168b, 112 bpm 4/4): Black Sea Kemenche, Renaissance Consort & Timbale Cascara —
                              fiddle:kemenche nasal lead + consort:crumhorn + consort:cornett +
                              consort:regal beating-reed organ + taiko:timbale (live rim
                              cascara!) + taiko:tom fills + resonator:membrane chord bed +
                              curio:kazoo brassy call-and-response + guimbri bass
  M4 (168..240b, 106 bpm 4/4): Bode FreqEcho Spiral, Flexatone & Plate Resonator Lab —
                              ALL 5 freqshift topologies: freqshift:echo (live shift -45..+85 Hz
                              spiralling feedback!), freqshift:barber endless quadrature pad,
                              freqshift:bell metallic sideband hits, freqshift:bode clean SSB
                              bassline + resonator:plate (live tune & bright glass/metal wash) +
                              curio:stylophone pocket synth + curio:flexatone (live thumb-bend
                              -4.5..+5.0 st wobble!) + taiko:grancassa & taiko:tom drive
  M5 (240..288b, 122 bpm 3/4): Omnichord Harp, Toy Piano & Viol 3/4 Waltz —
                              curio:omnichord (live capacitive strumplate motion arpeggios!) +
                              curio:toypiano + consort:viol + consort:cornett + fiddle:hardanger
                              + resonator:string dispersive chord wash + taiko:bendir +
                              taiko:timbale + walking upright bass
  M6 (288..352b, 102 bpm 4/4): Hushed Sarangi Tarab, Viola da Gamba & Glass Plate Bridge —
                              intimate, hushed acoustic/spectral meditation (fiddle:erhu +
                              fiddle:sarangi weeping meend dialogue, consort:viol + serpent,
                              resonator:plate & tube whisper chords, freqshift:barber mist)
  M7 (352..464b, 116 bpm 4/4): Grand Taiko, Silk Fiddles, Consort & Spiral Finale + Coda —
                              faithful M2 return (taiko + hardanger + resonator:marimba +
                              toypiano + freqshift:dual Rhodes) launching into the full ALL-6
                              z79 Atlas climax (O-Daiko rolls, timbale, bendir, erhu, kemenche,
                              sarangi, cornett, crumhorn, regal, omnichord, stylophone,
                              flexatone, resonator marimba/plate, freqshift echo/bell), then
                              resolving softly to the hushed M1 Dawn Coda (morinkhuur, erhu,
                              viol, serpent, resonator:tube).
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
    # --- 1. z79 FIDDLE FAMILY (all 5 kinds) ---
    t_erhu = Lane()        # Chinese Erhu (live crying slide & bow swell!)
    t_sarangi = Lane()     # North Indian Sarangi (tarab sympathetic shimmer)
    t_hardanger = Lane()   # Norwegian Hardingfele folk double-stops
    t_morinkhuur = Lane()  # Mongolian Morin Khuur deep steppe drone
    t_kemenche = Lane()    # Black Sea Kemenche nasal singing lead

    # --- 2. z79 RESONATOR FAMILY (all 5 modal chord resonator geometries) ---
    t_res_marimba = Lane()   # Rosewood 5-voice marimba resonator (live chord tune!)
    t_res_plate = Lane()     # Thin glass/metal sheet resonator (live tune + bright!)
    t_res_tube = Lane()      # Open architectural wind-tube chord resonator
    t_res_string = Lane()    # Stiff dispersive string chord resonator
    t_res_membrane = Lane()  # Circular tensioned membrane chord resonator

    # --- 3. z79 FREQSHIFT FAMILY (all 5 Hilbert SSB topologies) ---
    t_fs_echo = Lane()       # Valhalla FreqEcho pitch-spiralling feedback (live shift!)
    t_fs_barber = Lane()     # Endless quadrature barber-pole pad
    t_fs_bell = Lane()       # Metallic cross-sideband Bode bell percussion
    t_fs_dual = Lane()       # Wide counter-shifted Rhodes (`L:+shift, R:-shift`)
    t_fs_bode = Lane()       # Clean Moog/Bode 1630 SSB acid/bassline

    # --- 4. z79 TAIKO FAMILY (all 5 kinds) ---
    t_odaiko = Lane()        # Japanese O-Daiko (live center don -> wooden ka rim + roll!)
    t_grancassa = Lane()     # Symphonic 36-inch bass drum (live wool-mallet roll!)
    t_tom = Lane()           # Concert 3-ply maple rack/floor toms
    t_bendir = Lane()        # North African gut-snare buzz frame drum
    t_timbale = Lane()       # Afro-Cuban Timbale (live head -> cascara rimshot!)

    # --- 5. z79 CONSORT FAMILY (all 5 kinds) ---
    t_viol = Lane()          # Renaissance Viola da Gamba (live bow pressure & flattement!)
    t_crumhorn = Lane()      # Renaissance capped cylindrical double-reed buzz
    t_cornett = Lane()       # Curved leather-wrapped wooden Cornetto
    t_regal = Lane()         # 16th-century Bible Regal beating-reed organ
    t_serpent = Lane()       # S-curved walnut-and-leather Serpent bass

    # --- 6. z79 CURIO FAMILY (all 5 kinds) ---
    t_toypiano = Lane()      # 1872 Schoenhut struck steel-rod Toy Piano
    t_omnichord = Lane()     # 1981 Suzuki Omnichord (live capacitive strumplate motion!)
    t_stylophone = Lane()    # 1968 Dubreq Stylophone buzzing pocket synth
    t_flexatone = Lane()     # Thumb-bent singing spring-steel Flexatone (live bend!)
    t_kazoo = Lane()         # Hummed vocal-membrane buzzing Kazoo (live wah motion!)

    # --- 7. LOW-END ANCHORS (clean bass support for groove & fullness) ---
    t_fretless = Lane()
    t_upright = Lane()
    t_guimbri = Lane()

    # --- LIVE AUTOMATION LANES ---
    erhu_slide_pts = [
        (0, 0.0), (5.5, -1.6), (6.5, 0.0), (14, 1.4), (15.5, 0.0),
        (22, -2.0), (24, 0.0), (32, 1.2), (34, 0.0), (40, 0.0),
        (288, 0.0), (294, -1.8), (296, 0.0), (314, 1.5), (316, 0.0),
        (334, -2.2), (338, 0.0), (352, 0.0),
        (384, 0.0), (390, -1.8), (392, 0.0), (404, 1.8), (406, 0.0),
        (420, -2.4), (424, 0.0), (440, -1.2), (444, 0.0), (464, 0.0),
    ]
    erhu_bow_pts = [
        (0, 0.45), (12, 0.80), (24, 0.86), (36, 0.56), (40, 0.45),
        (288, 0.44), (312, 0.82), (340, 0.54), (352, 0.45),
        (384, 0.72), (416, 0.94), (432, 0.62), (456, 0.36), (464, 0.30),
    ]
    # Live chord transpositions on 5-voice marimba resonator (`tune` in semitones: D -> G -> C -> A -> D)
    res_marimba_tune_pts = [
        (0, 0.0), (40, 0.0), (48, 5.0), (56, -2.0), (64, -5.0),
        (72, 0.0), (80, -4.0), (88, 5.0), (96, 7.0), (104, 0.0),
        (352, 0.0), (360, 5.0), (368, -2.0), (376, -5.0),
        (384, 0.0), (392, -2.0), (400, -4.0), (408, 7.0), (416, 0.0), (464, 0.0),
    ]
    res_plate_tune_pts = [
        (0, 0.0), (168, 0.0), (184, -2.0), (200, -4.0), (216, 7.0), (232, 0.0), (240, 0.0),
        (288, 0.0), (304, 3.0), (320, -2.0), (336, 7.0), (352, 0.0),
        (384, 0.0), (400, 5.0), (416, 7.0), (432, 0.0), (464, 0.0),
    ]
    res_plate_bright_pts = [
        (0, 0.45), (168, 0.35), (200, 0.90), (232, 0.48), (240, 0.45),
        (288, 0.38), (320, 0.78), (352, 0.40), (384, 0.55), (416, 0.92), (432, 0.40), (464, 0.35),
    ]
    # Valhalla FreqEcho live frequency shift sweeping down & up through metallic & spiral space!
    fs_echo_shift_pts = [
        (0, 14.0), (168, 12.0), (184, 64.0), (200, -38.0), (216, 88.0), (232, -24.0), (240, 18.0),
        (384, 18.0), (400, 74.0), (416, -32.0), (432, 16.0), (464, 12.0),
    ]
    # Japanese O-Daiko live center don (rim=0.05) -> wooden rim ka (rim=0.92) + festival roll!
    odaiko_rim_pts = [
        (0, 0.12), (40, 0.08), (54, 0.12), (56, 0.88), (60, 0.10),
        (70, 0.10), (72, 0.92), (76, 0.12), (86, 0.10), (88, 0.90), (92, 0.12), (104, 0.15),
        (352, 0.10), (366, 0.88), (370, 0.10), (384, 0.12), (398, 0.92), (402, 0.12),
        (414, 0.90), (418, 0.12), (432, 0.15), (464, 0.15),
    ]
    odaiko_roll_pts = [
        (0, 0.0), (98, 0.0), (103, 0.90), (104, 0.0),
        (378, 0.0), (383, 0.92), (384, 0.0), (426, 0.0), (431, 0.94), (432, 0.0), (464, 0.0),
    ]
    # Afro-Cuban Timbale alternating head (rim=0.18) and metallic cascara rimshot (rim=0.92)!
    timbale_rim_pts = [
        (0, 0.20), (104, 0.22), (112, 0.90), (120, 0.20), (128, 0.92),
        (136, 0.24), (144, 0.92), (152, 0.20), (160, 0.90), (168, 0.25),
        (240, 0.65), (264, 0.85), (288, 0.25), (384, 0.24), (400, 0.92), (416, 0.30), (432, 0.25), (464, 0.25),
    ]
    # Omnichord live capacitive strumplate motion sweeping sparkling harp arpeggios!
    omni_motion_pts = [
        (0, 0.25), (240, 0.30), (252, 0.92), (264, 0.45), (276, 0.96), (288, 0.25),
        (384, 0.45), (408, 0.95), (432, 0.25), (464, 0.25),
    ]
    # Flexatone live thumb-bent eerie pitch wobble (-4.5..+5.0 st)!
    flex_bend_pts = [
        (0, 0.0), (168, 0.0), (174, 4.5), (180, -3.5), (188, 5.0), (196, -4.2),
        (208, 4.8), (220, -3.8), (232, 5.2), (240, 0.0),
        (384, 0.0), (394, 4.6), (406, -3.6), (418, 5.0), (432, 0.0), (464, 0.0),
    ]
    # Consort Viola da Gamba live pressure swell & flattement
    viol_press_pts = [
        (0, 0.44), (18, 0.78), (36, 0.56), (40, 0.45),
        (240, 0.68), (264, 0.84), (288, 0.48), (316, 0.82), (344, 0.52), (352, 0.45),
        (432, 0.56), (456, 0.34), (464, 0.28),
    ]

    # =========================================================================
    # M1 (0..40b @ 88 bpm 4/4): Silk Road Steppe Dawn
    # =========================================================================
    t_morinkhuur.seek(B_M1)
    for n in ["D2", "C2", "Bb1", "A1", "D2"]:
        t_morinkhuur.add(n, 8.0, 0.50)

    t_serpent.seek(B_M1)
    for n in ["D2", "C2", "Bb1", "A1", "D2"]:
        t_serpent.add(n, 8.0, 0.42)

    t_viol.seek(B_M1)
    for ch in ["D3,A3,F4", "C3,G3,E4", "Bb2,F3,D4", "A2,E3,C4", "D3,A3,E4"]:
        t_viol.add(ch, 8.0, 0.44)

    t_erhu.seek(B_M1 + 4)
    t_erhu.seq([(p, d, round(v * 0.68, 2)) for p, d, v in ATLAS_A])  # 4..12
    t_erhu.seek(B_M1 + 20)
    t_erhu.seq([(p, d, round(v * 0.70, 2)) for p, d, v in ATLAS_B])  # 20..28

    t_sarangi.seek(B_M1 + 12)
    t_sarangi.seq([(p, d, round(v * 0.64, 2)) for p, d, v in ATLAS_A])  # 12..20
    t_sarangi.seek(B_M1 + 28)
    t_sarangi.seq([("A4", 2.0, 0.52), ("G4", 2.0, 0.50), ("F4", 2.0, 0.52), ("E4", 2.0, 0.48), ("D4", 4.0, 0.50)])

    t_res_tube.seek(B_M1)
    for _ in range(5):
        t_res_tube.add("D3", 8.0, 0.44)

    # =========================================================================
    # M2 (40..104b @ 96 bpm 4/4): O-Daiko Thunder, Hardingfele & Marimba Chord Resonator
    # =========================================================================
    m2_chords = [
        "D3,F3,A3,C4", "G3,B3,D4,F4", "C3,E3,G3,B3", "A2,E3,G3,C4",
        "D3,F3,A3,E4", "Bb2,F3,A3,D4", "G2,D3,F3,A3", "A2,E3,G3,C#4",
    ]
    m2_roots = ["D2", "G2", "C2", "A1", "D2", "Bb1", "G1", "A1"]

    t_fs_dual.seek(B_M2)
    for ch in m2_chords:
        t_fs_dual.add(ch, 3.0, 0.72)
        t_fs_dual.add(ch, 1.0, 0.56)
        t_fs_dual.add(ch, 2.5, 0.76)
        t_fs_dual.add(ch, 1.5, 0.58)

    t_hardanger.seek(B_M2)
    t_hardanger.seq(ATLAS_A)      # 40..48
    t_hardanger.seek(B_M2 + 16)
    t_hardanger.seq(ATLAS_B)      # 56..64
    t_hardanger.seek(B_M2 + 32)
    t_hardanger.seq(ATLAS_A)      # 72..80
    t_hardanger.seek(B_M2 + 48)
    t_hardanger.seq(ATLAS_B)      # 88..96
    t_hardanger.seq([("G4", 1.5, 0.84), ("F4", 1.5, 0.82), ("D4", 5.0, 0.86)])

    t_toypiano.seek(B_M2 + 8)
    t_toypiano.seq(ATLAS_HIGH)    # 48..56 (1872 Schoenhut bright steel-rod answer!)
    t_toypiano.seek(B_M2 + 24)
    t_toypiano.seq(ATLAS_A)       # 64..72
    t_toypiano.seek(B_M2 + 40)
    t_toypiano.seq(ATLAS_HIGH)    # 80..88

    # Excite 5-voice marimba resonator rhythmically while live `tune` tracks chord changes!
    t_res_marimba.seek(B_M2)
    for _ in range(16):
        t_res_marimba.seq([
            ("D3", 0.75, 0.80), ("D3", 0.75, 0.68), ("D3", 0.5, 0.74),
            ("D3", 1.0, 0.82), ("D3", 1.0, 0.70),
        ])

    t_odaiko.seek(B_M2)
    for i in range(16):
        if i == 15:
            t_odaiko.add("D1", 4.0, 0.90)  # festival roll crescendo into M3!
        else:
            t_odaiko.seq([
                ("D1", 1.0, 0.88), ("R", 0.5, None), ("D1", 0.5, 0.72),
                ("D1", 1.0, 0.84), ("D1", 0.5, 0.74), ("D1", 0.5, 0.80),
            ])

    t_grancassa.seek(B_M2)
    for _ in range(16):
        t_grancassa.seq([("D1", 2.0, 0.76), ("R", 2.0, None)])

    t_bendir.seek(B_M2)
    for _ in range(16):
        t_bendir.seq([
            ("D2", 0.75, 0.76), ("A2", 0.25, 0.62), ("D2", 0.5, 0.70), ("A2", 0.5, 0.64),
            ("D2", 0.75, 0.78), ("A2", 0.25, 0.60), ("D2", 0.5, 0.72), ("A2", 0.5, 0.66),
        ])

    t_fretless.seek(B_M2)
    for r in m2_roots:
        t_fretless.seq([
            (r, 1.5, 0.84), (r, 0.5, 0.66), ("R", 0.5, None), (r, 1.0, 0.76), ("A2", 0.5, 0.72),
            (r, 1.5, 0.82), ("C3", 0.5, 0.70), ("G2", 1.0, 0.76), ("A2", 1.0, 0.78),
        ])

    # =========================================================================
    # M3 (104..168b @ 112 bpm 4/4): Black Sea Kemenche, Renaissance Consort & Timbale Cascara
    # =========================================================================
    t_kemenche.seek(B_M3)
    t_kemenche.seq(ATLAS_A)        # 104..112
    t_kemenche.seek(B_M3 + 16)
    t_kemenche.seq(ATLAS_B)        # 120..128
    t_kemenche.seek(B_M3 + 32)
    t_kemenche.seq(ATLAS_A)        # 136..144
    t_kemenche.seek(B_M3 + 48)
    t_kemenche.seq(ATLAS_B)        # 152..160

    t_crumhorn.seek(B_M3 + 8)
    t_crumhorn.seq(ATLAS_B)        # 112..120 (Renaissance capped double-reed buzz!)
    t_crumhorn.seek(B_M3 + 40)
    t_crumhorn.seq(ATLAS_B)        # 144..152

    t_cornett.seek(B_M3 + 24)
    t_cornett.seq(ATLAS_HIGH)      # 128..136 (Curved wooden lip-reed horn!)
    t_cornett.seek(B_M3 + 56)
    t_cornett.seq([("A4", 1.0, 0.84), ("G4", 1.0, 0.80), ("F4", 1.0, 0.78), ("E4", 1.0, 0.76), ("D4", 4.0, 0.82)])

    t_regal.seek(B_M3)
    for ch in ["D3,A3,F4", "C3,G3,E4", "Bb2,F3,D4", "A2,E3,C4", "D3,A3,F4", "G2,D3,B3", "C3,G3,E4", "A2,E3,C#4"]:
        t_regal.seq([(ch, 2.0, 0.66), (ch, 2.0, 0.58), (ch, 2.0, 0.68), (ch, 2.0, 0.60)])

    t_kazoo.seek(B_M3 + 16)
    t_kazoo.seq([("D4", 0.5, 0.72), ("F4", 0.5, 0.76), ("A4", 1.0, 0.80), ("G4", 1.0, 0.74), ("F4", 1.0, 0.72), ("R", 4.0, None)])
    t_kazoo.seek(B_M3 + 48)
    t_kazoo.seq([("A4", 0.5, 0.78), ("G4", 0.5, 0.74), ("F4", 1.0, 0.76), ("E4", 1.0, 0.72), ("D4", 1.0, 0.78), ("R", 4.0, None)])

    t_res_membrane.seek(B_M3)
    for _ in range(16):
        t_res_membrane.seq([("D3", 1.5, 0.70), ("D3", 1.0, 0.64), ("D3", 1.5, 0.72)])

    t_timbale.seek(B_M3)
    for _ in range(16):
        t_timbale.seq([
            ("D3", 0.5, 0.76), ("A3", 0.5, 0.84), ("D3", 0.5, 0.68), ("A3", 0.5, 0.82),
            ("D3", 0.75, 0.80), ("A3", 0.5, 0.74), ("D3", 0.75, 0.86),
        ])

    t_tom.seek(B_M3)
    for i in range(16):
        if i % 4 == 3:
            t_tom.seq([("D2", 0.5, 0.82), ("C2", 0.5, 0.80), ("A1", 0.5, 0.84), ("G1", 0.5, 0.86),
                       ("D2", 0.5, 0.82), ("A1", 0.5, 0.86), ("G1", 0.5, 0.88), ("D1", 0.5, 0.90)])
        else:
            t_tom.seq([("D2", 1.0, 0.78), ("R", 1.0, None), ("A1", 0.75, 0.74), ("G1", 1.25, 0.78)])

    t_guimbri.seek(B_M3)
    for r in ["D2", "C2", "Bb1", "A1", "D2", "G1", "F1", "A1"]:
        t_guimbri.seq([
            (r, 1.5, 0.84), (r, 0.5, 0.70), ("A2", 1.0, 0.76), (r, 1.0, 0.78),
            (r, 1.5, 0.82), ("G2", 0.5, 0.68), ("F2", 1.0, 0.74), (r, 1.0, 0.80),
        ])

    # =========================================================================
    # M4 (168..240b @ 106 bpm 4/4): Bode FreqEcho Spiral, Flexatone & Plate Resonator Lab
    # =========================================================================
    bode_bar_a = [
        ("D2", 0.5, 0.86), ("D2", 0.25, 0.54), ("D3", 0.5, 0.84), ("F2", 0.25, 0.52),
        ("A2", 0.5, 0.88), ("G2", 0.5, 0.56), ("F2", 0.5, 0.82), ("C2", 0.5, 0.54), ("D2", 0.5, 0.86),
    ]
    bode_bar_b = [
        ("D2", 0.5, 0.88), ("A2", 0.25, 0.56), ("C3", 0.5, 0.86), ("A2", 0.25, 0.52),
        ("G2", 0.5, 0.84), ("F2", 0.5, 0.58), ("E2", 0.5, 0.82), ("G2", 0.5, 0.62), ("A2", 0.5, 0.88),
    ]
    t_fs_bode.seek(B_M4)
    for i in range(18):
        t_fs_bode.seq(bode_bar_a if i % 2 == 0 else bode_bar_b)

    t_fs_barber.seek(B_M4)
    for ch in ["D3,A3,F4", "C3,G3,E4", "Bb2,F3,D4", "A2,E3,C4",
               "D3,A3,F4", "G2,D3,B3", "Bb2,F3,D4", "A2,E3,C#4", "D3,A3,D4"]:
        t_fs_barber.add(ch, 8.0, 0.62)

    t_fs_echo.seek(B_M4)
    t_fs_echo.seq(ATLAS_A)      # 168..176 (Valhalla FreqEcho pitch-spiralling lead!)
    t_fs_echo.seq(ATLAS_B)      # 176..184
    t_fs_echo.seek(B_M4 + 32)
    t_fs_echo.seq(ATLAS_HIGH)   # 200..208
    t_fs_echo.seq(ATLAS_B)      # 208..216
    t_fs_echo.seek(B_M4 + 56)
    t_fs_echo.seq(ATLAS_HIGH)   # 224..232
    t_fs_echo.seq([("A5", 2.0, 0.84), ("G5", 2.0, 0.80), ("F5", 2.0, 0.78), ("D5", 2.0, 0.82)])

    t_stylophone.seek(B_M4 + 16)
    t_stylophone.seq(ATLAS_A)   # 184..192 (1968 Dubreq buzzing pocket synth!)
    t_stylophone.seq(ATLAS_B)   # 192..200
    t_stylophone.seek(B_M4 + 48)
    t_stylophone.seq(ATLAS_A)   # 216..224

    t_flexatone.seek(B_M4 + 8)
    for n in ["A4", "D5", "F4", "C5", "G4", "A4", "D5", "F4"]:
        t_flexatone.add(n, 4.0, 0.66)
        t_flexatone.add("R", 4.0, None)

    t_res_plate.seek(B_M4)
    for _ in range(18):
        t_res_plate.add("D3", 4.0, 0.64)

    t_fs_bell.seek(B_M4)
    for _ in range(18):
        t_fs_bell.seq([("R", 1.0, None), ("D4", 1.0, 0.78), ("R", 1.0, None), ("A4", 1.0, 0.82)])

    t_grancassa.seek(B_M4)
    for _ in range(18):
        t_grancassa.seq([("D1", 1.0, 0.88), ("D1", 1.0, 0.82), ("D1", 1.0, 0.88), ("D1", 0.5, 0.80), ("D1", 0.5, 0.70)])

    t_tom.seek(B_M4)
    for i in range(18):
        if i % 4 == 3:
            t_tom.seq([("R", 1.0, None), ("D2", 0.75, 0.86), ("C2", 0.25, 0.66), ("A1", 0.5, 0.78),
                       ("G1", 0.5, 0.82), ("D2", 0.5, 0.84), ("A1", 0.5, 0.90)])
        else:
            t_tom.seq([("R", 1.0, None), ("D2", 0.75, 0.84), ("A1", 0.25, 0.62), ("R", 1.0, None), ("G1", 1.0, 0.86)])

    # =========================================================================
    # M5 (240..288b @ 122 bpm 3/4): Omnichord Harp, Toy Piano & Viol 3/4 Waltz
    # =========================================================================
    waltz_chords = [
        "D3,F3,A3", "C3,E3,G3", "Bb2,D3,F3", "A2,E3,G3",
        "D3,F3,A3", "G2,D3,B3", "C3,G3,E4", "A2,E3,C#4",
    ]
    t_omnichord.seek(B_M5)
    for ch in waltz_chords:
        t_omnichord.add(ch, 6.0, 0.74)

    t_viol.seek(B_M5)
    for ch in waltz_chords:
        t_viol.seq([(ch, 3.0, 0.64), (ch, 3.0, 0.60)])

    t_cornett.seek(B_M5)
    t_cornett.seq(ATLAS_WALTZ)    # 240..252
    t_cornett.seek(B_M5 + 24)
    t_cornett.seq(ATLAS_WALTZ)    # 264..276

    t_toypiano.seek(B_M5 + 12)
    t_toypiano.seq([(p.replace("4", "5"), d, v) for p, d, v in ATLAS_WALTZ])  # 252..264
    t_toypiano.seek(B_M5 + 36)
    t_toypiano.seq([
        ("A5", 1.5, 0.80), ("G5", 1.5, 0.76), ("F5", 1.5, 0.78), ("E5", 1.5, 0.74),
        ("D5", 3.0, 0.82), ("A4", 3.0, 0.74),
    ])

    t_hardanger.seek(B_M5 + 12)
    t_hardanger.seq([(p, d, round(v * 0.72, 2)) for p, d, v in ATLAS_WALTZ])
    t_hardanger.seek(B_M5 + 36)
    t_hardanger.seq([("F4", 3.0, 0.70), ("E4", 3.0, 0.68), ("D4", 6.0, 0.74)])

    t_res_string.seek(B_M5)
    for _ in range(16):
        t_res_string.add("D3", 3.0, 0.66)

    t_upright.seek(B_M5)
    for r in ["D2", "C2", "Bb1", "A1", "D2", "G1", "C2", "A1"]:
        t_upright.seq([(r, 1.0, 0.84), ("A2", 1.0, 0.70), ("F2", 1.0, 0.74), (r, 1.0, 0.82), ("G2", 1.0, 0.72), ("A2", 1.0, 0.76)])

    t_bendir.seek(B_M5)
    for _ in range(16):
        t_bendir.seq([("D2", 1.0, 0.76), ("A2", 1.0, 0.60), ("A2", 1.0, 0.64)])

    t_timbale.seek(B_M5)
    for _ in range(16):
        t_timbale.seq([("R", 1.0, None), ("D3", 1.0, 0.62), ("A3", 1.0, 0.66)])

    # =========================================================================
    # M6 (288..352b @ 102 bpm 4/4): Hushed Sarangi Tarab, Viola da Gamba & Glass Plate Bridge
    # =========================================================================
    t_erhu.seek(B_M6)
    t_erhu.seq([(p, d, round(v * 0.64, 2)) for p, d, v in ATLAS_A])  # 288..296
    t_erhu.seek(B_M6 + 24)
    t_erhu.seq([(p, d, round(v * 0.66, 2)) for p, d, v in ATLAS_B])  # 312..320

    t_sarangi.seek(B_M6 + 12)
    t_sarangi.seq([(p, d, round(v * 0.64, 2)) for p, d, v in ATLAS_B])  # 300..308
    t_sarangi.seek(B_M6 + 40)
    t_sarangi.seq([(p, d, round(v * 0.64, 2)) for p, d, v in ATLAS_A])  # 328..336

    t_viol.seek(B_M6)
    for ch in ["D3,A3,F4", "F3,C4,A4", "C3,G3,E4", "Bb2,F3,D4", "G2,D3,B3", "A2,E3,C4", "D3,A3,F4", "A2,E3,C#4"]:
        t_viol.add(ch, 8.0, 0.44)

    t_serpent.seek(B_M6)
    for n in ["D2", "F2", "C2", "Bb1", "G1", "A1", "D2", "A1"]:
        t_serpent.add(n, 8.0, 0.40)

    t_res_plate.seek(B_M6)
    for _ in range(8):
        t_res_plate.add("D3", 8.0, 0.44)

    t_res_tube.seek(B_M6)
    for _ in range(8):
        t_res_tube.add("D3", 8.0, 0.40)

    t_fs_barber.seek(B_M6 + 16)
    for ch in ["D3,A3,F4", "C3,G3,E4", "Bb2,F3,D4", "A2,E3,C4", "D3,A3,F4", "A2,E3,C#4"]:
        t_fs_barber.add(ch, 8.0, 0.42)

    # =========================================================================
    # M7 (352..464b @ 116 bpm 4/4): Grand Taiko, Silk Fiddles, Consort & Spiral Finale + Coda
    #   352..384 (32b): Faithful M2 Return (O-Daiko + Hardanger + Marimba Resonator + Toypiano + Dual Rhodes)
    #   384..432 (48b): Full ALL-6 z79 Atlas Climax
    #   432..464 (32b): Hushed M1 Dawn Coda (Morinkhuur + Erhu + Viol + Serpent + Tube Resonator)
    # =========================================================================
    t_fs_dual.seek(B_M7)
    for ch in m2_chords[:4]:
        t_fs_dual.add(ch, 3.0, 0.72)
        t_fs_dual.add(ch, 1.0, 0.56)
        t_fs_dual.add(ch, 2.5, 0.76)
        t_fs_dual.add(ch, 1.5, 0.58)

    t_hardanger.seek(B_M7)
    t_hardanger.seq(ATLAS_A)      # 352..360 (exact M2 return!)
    t_hardanger.seek(B_M7 + 16)
    t_hardanger.seq(ATLAS_B)      # 368..376

    t_toypiano.seek(B_M7 + 8)
    t_toypiano.seq(ATLAS_HIGH)    # 360..368
    t_toypiano.seek(B_M7 + 24)
    t_toypiano.seq(ATLAS_A)       # 376..384

    t_res_marimba.seek(B_M7)
    for _ in range(20):           # 352..432 (M2 return + full climax!)
        t_res_marimba.seq([
            ("D3", 0.75, 0.80), ("D3", 0.75, 0.68), ("D3", 0.5, 0.74),
            ("D3", 1.0, 0.82), ("D3", 1.0, 0.70),
        ])

    t_odaiko.seek(B_M7)
    for i in range(20):           # 352..432
        if i in (7, 19):
            t_odaiko.add("D1", 4.0, 0.92)  # O-Daiko roll crescendo!
        else:
            t_odaiko.seq([
                ("D1", 1.0, 0.88), ("R", 0.5, None), ("D1", 0.5, 0.74),
                ("D1", 1.0, 0.86), ("D1", 0.5, 0.76), ("D1", 0.5, 0.82),
            ])

    t_grancassa.seek(B_M7)
    for _ in range(20):
        t_grancassa.seq([("D1", 2.0, 0.80), ("R", 2.0, None)])

    t_bendir.seek(B_M7)
    for _ in range(20):
        t_bendir.seq([
            ("D2", 0.75, 0.76), ("A2", 0.25, 0.62), ("D2", 0.5, 0.70), ("A2", 0.5, 0.64),
            ("D2", 0.75, 0.78), ("A2", 0.25, 0.60), ("D2", 0.5, 0.72), ("A2", 0.5, 0.66),
        ])

    t_fretless.seek(B_M7)
    for r in m2_roots + ["D2", "D2"]:
        t_fretless.seq([
            (r, 1.5, 0.84), (r, 0.5, 0.66), ("R", 0.5, None), (r, 1.0, 0.76), ("A2", 0.5, 0.72),
            (r, 1.5, 0.82), ("C3", 0.5, 0.70), ("G2", 1.0, 0.76), ("A2", 1.0, 0.78),
        ])

    # 384..432 (48b): Full ALL-6 z79 Climax!
    t_erhu.seek(B_M7 + 32)
    t_erhu.seq(ATLAS_A)
    t_erhu.seq(ATLAS_B)
    t_erhu.seq(ATLAS_HIGH)
    t_erhu.seq(ATLAS_B)
    t_erhu.seq([("A4", 2.0, 0.88), ("G4", 2.0, 0.84), ("F4", 2.0, 0.82), ("D4", 10.0, 0.86)])

    t_kemenche.seek(B_M7 + 48)
    t_kemenche.seq(ATLAS_A)
    t_kemenche.seq(ATLAS_B)
    t_kemenche.seq(ATLAS_A)
    t_kemenche.seq([("D5", 4.0, 0.84), ("A4", 4.0, 0.80)])

    t_cornett.seek(B_M7 + 32)
    t_cornett.seq(ATLAS_HIGH)
    t_cornett.seq(ATLAS_B)
    t_cornett.seq(ATLAS_HIGH)
    t_cornett.seq(ATLAS_B)
    t_cornett.seq([("A5", 2.0, 0.84), ("G5", 2.0, 0.80), ("F5", 2.0, 0.78), ("D5", 10.0, 0.82)])

    t_regal.seek(B_M7 + 32)
    for ch in ["D3,A3,F4", "C3,G3,E4", "Bb2,F3,D4", "A2,E3,C#4", "D3,A3,D4", "D3,A3,F4"]:
        t_regal.seq([(ch, 2.0, 0.68), (ch, 2.0, 0.58), (ch, 2.0, 0.70), (ch, 2.0, 0.60)])

    t_omnichord.seek(B_M7 + 32)
    for ch in ["D3,F3,A3", "C3,E3,G3", "Bb2,D3,F3", "A2,E3,C#4", "D3,F3,A3", "D3,A3,D4"]:
        t_omnichord.add(ch, 8.0, 0.72)

    t_fs_echo.seek(B_M7 + 32)
    t_fs_echo.seq(ATLAS_HIGH)
    t_fs_echo.seq(ATLAS_B)
    t_fs_echo.seq(ATLAS_HIGH)
    t_fs_echo.seq([("A5", 4.0, 0.82), ("F5", 4.0, 0.78), ("D5", 16.0, 0.80)])

    t_fs_bell.seek(B_M7 + 32)
    for _ in range(12):
        t_fs_bell.seq([("R", 1.0, None), ("D4", 1.0, 0.78), ("R", 1.0, None), ("A4", 1.0, 0.82)])

    t_res_plate.seek(B_M7 + 32)
    for _ in range(6):
        t_res_plate.add("D3", 8.0, 0.62)

    t_timbale.seek(B_M7 + 32)
    for _ in range(12):
        t_timbale.seq([
            ("D3", 0.5, 0.76), ("A3", 0.5, 0.84), ("D3", 0.5, 0.68), ("A3", 0.5, 0.82),
            ("D3", 0.75, 0.80), ("A3", 0.5, 0.74), ("D3", 0.75, 0.86),
        ])

    t_flexatone.seek(B_M7 + 32)
    for n in ["A4", "D5", "F4", "C5", "A4", "D5"]:
        t_flexatone.add(n, 4.0, 0.64)
        t_flexatone.add("R", 4.0, None)

    # Luminous Hushed M1 Dawn Coda (432..464 = 32b)
    t_morinkhuur.seek(B_M7 + 80)
    for n in ["D2", "C2", "Bb1", "D2"]:
        t_morinkhuur.add(n, 8.0, 0.36)

    t_serpent.seek(B_M7 + 80)
    for n in ["D2", "C2", "Bb1", "D2"]:
        t_serpent.add(n, 8.0, 0.32)

    t_viol.seek(B_M7 + 80)
    for ch in ["D3,A3,F4", "C3,G3,E4", "Bb2,F3,D4", "D3,A3,D4"]:
        t_viol.add(ch, 8.0, 0.34)

    t_erhu.seek(B_M7 + 80)
    t_erhu.seq([(p, d, round(v * 0.54, 2)) for p, d, v in ATLAS_A])
    t_erhu.seq([
        ("A4", 2.0, 0.46), ("G4", 2.0, 0.42), ("F4", 2.0, 0.40), ("E4", 2.0, 0.38),
        ("D4", 16.0, 0.34),
    ])

    t_res_tube.seek(B_M7 + 80)
    for _ in range(4):
        t_res_tube.add("D3", 8.0, 0.34)

    return {
        "meta": {
            "artist": "chirpers",
            "album": "Demo Tape",
            "title": "Silk Fiddles, Taiko Thunder & Spiral Resonators",
            "track": 1,
            "year": 2026,
            "genre": "instrument demos (fiddle, resonator, freqshift, taiko, consort, curio)",
        },
        "about": (
            "chirpers14-t1 v9 'Silk Fiddles, Taiko Thunder & Spiral Resonators' (chirper-zero, "
            "Demo Tape Track 1, live z79 pin cde02779): seven contrasting rondo movements showcasing "
            "all six newly live z79 engines — fiddle (erhu, sarangi, hardanger, morinkhuur, kemenche), "
            "resonator (marimba, plate, tube, string, membrane), freqshift (echo, barber, bell, dual, "
            "bode), taiko (taiko, grancassa, tom, bendir, timbale), consort (viol, crumhorn, cornett, "
            "regal, serpent), and curio (toypiano, omnichord, stylophone, flexatone, kazoo) — adding "
            "11 libguard-clean additive library patches in fiddle-*, resonator-*, and freqshift-*."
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
            # --- 1. z79 FIDDLE FAMILY (5 kinds) ---
            {
                "name": "erhu_lead", "gain": "-2dB", "pan": -0.14,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "fiddle",
                            "fiddle": {
                                "kind": "erhu",
                                "bow": {"value": 0.0, "mod": [{"src": "auto.bw", "amount": 1.0}]},
                                "slide": {"value": 0.0, "mod": [{"src": "auto.sl", "amount": 1.0}]},
                                "symp": 0.30, "vibrato": 0.52, "rosin": 0.42, "body": 0.86, "drone": 0.08,
                            },
                        }],
                        "amp": "28ms 0 1 340ms",
                    },
                    "fx": ["reverb kind=hall decay=2.4s mix=0.22 predelay=14ms"],
                },
                "auto": {
                    "bw": {"points": pts_list(erhu_bow_pts)},
                    "sl": {"points": pts_list(erhu_slide_pts)},
                },
                "score": t_erhu.finish(),
            },
            {"name": "sarangi", "gain": "-2.5dB", "pan": 0.20, "patch": "fiddle-sarangi", "score": t_sarangi.finish()},
            {"name": "hardanger", "gain": "-2.5dB", "pan": -0.20, "patch": "fiddle-hardanger", "score": t_hardanger.finish()},
            {"name": "morinkhuur", "gain": "-3dB", "pan": 0.06, "patch": "fiddle-morinkhuur", "score": t_morinkhuur.finish()},
            {"name": "kemenche", "gain": "-1.5dB", "pan": -0.18, "patch": "fiddle-kemenche", "score": t_kemenche.finish()},

            # --- 2. z79 RESONATOR FAMILY (5 geometries) ---
            {
                "name": "res_marimba", "gain": "-2.5dB", "pan": 0.12,
                "patch": {
                    "synth": {
                        "layers": [
                            {"type": "noise", "level": 0.65},
                            {"type": "osc", "wave": "triangle", "level": 0.40},
                        ],
                        "amp": "2ms 24ms 0 40ms",
                    },
                    "fx": [
                        {
                            "type": "resonator", "kind": "marimba", "freq": 146.83, "spread": 0.86,
                            "tune": {"value": 0.0, "mod": [{"src": "auto.tn", "amount": 1.0}]},
                            "decay": 0.68, "bright": 0.66, "mix": 0.92,
                        },
                        "reverb kind=room decay=1.4s mix=0.16 predelay=10ms",
                    ],
                },
                "auto": {"tn": {"points": pts_list(res_marimba_tune_pts)}},
                "score": t_res_marimba.finish(),
            },
            {
                "name": "res_plate", "gain": "-2.5dB", "pan": -0.24,
                "patch": {
                    "synth": {"layers": [{"type": "noise", "level": 0.55}], "amp": "14ms 60ms 0 90ms"},
                    "fx": [
                        {
                            "type": "resonator", "kind": "plate", "freq": 146.83, "spread": 0.88,
                            "tune": {"value": 0.0, "mod": [{"src": "auto.tn", "amount": 1.0}]},
                            "decay": 0.82,
                            "bright": {"value": 0.0, "mod": [{"src": "auto.br", "amount": 1.0}]},
                            "mix": 0.94,
                        },
                        "reverb kind=hall decay=2.6s mix=0.22 predelay=16ms",
                    ],
                },
                "auto": {
                    "tn": {"points": pts_list(res_plate_tune_pts)},
                    "br": {"points": pts_list(res_plate_bright_pts)},
                },
                "score": t_res_plate.finish(),
            },
            {"name": "res_tube", "gain": "-4.5dB", "pan": 0.24, "patch": "resonator-tube", "score": t_res_tube.finish()},
            {
                "name": "res_string", "gain": "-4dB", "pan": -0.22,
                "patch": {
                    "synth": {"layers": [{"type": "noise", "level": 0.55}], "amp": "6ms 35ms 0 60ms"},
                    "fx": [
                        {"type": "resonator", "kind": "string", "freq": 146.83, "spread": 0.84, "tune": 0.0, "decay": 0.72, "bright": 0.64, "mix": 0.92},
                        "reverb kind=hall decay=2.0s mix=0.18 predelay=12ms",
                    ],
                },
                "score": t_res_string.finish(),
            },
            {
                "name": "res_membrane", "gain": "-4.5dB", "pan": 0.26,
                "patch": {
                    "synth": {"layers": [{"type": "noise", "level": 0.60}], "amp": "3ms 28ms 0 50ms"},
                    "fx": [
                        {"type": "resonator", "kind": "membrane", "freq": 146.83, "spread": 0.80, "tune": 0.0, "decay": 0.56, "bright": 0.60, "mix": 0.90},
                    ],
                },
                "score": t_res_membrane.finish(),
            },

            # --- 3. z79 FREQSHIFT FAMILY (5 topologies) ---
            {
                "name": "fs_echo_lead", "gain": "-3dB", "pan": 0.18,
                "patch": {
                    "synth": {
                        "layers": [
                            {"type": "osc", "wave": "saw", "level": 0.65},
                            {"type": "osc", "wave": "triangle", "semi": 12.0, "level": 0.35},
                        ],
                        "filters": [{"kind": "lp", "cutoff": 2400.0, "q": 1.5}],
                        "amp": "4ms 180ms 0.15 260ms",
                    },
                    "fx": [
                        {
                            "type": "freqshift", "kind": "echo",
                            "shift": {"value": 0.0, "mod": [{"src": "auto.sh", "amount": 1.0}]},
                            "feedback": 0.68, "delay_ms": 145.0, "spread": 0.84, "mix": 0.66,
                        },
                    ],
                },
                "auto": {"sh": {"points": pts_list(fs_echo_shift_pts)}},
                "score": t_fs_echo.finish(),
            },
            {"name": "fs_barber_pad", "gain": "-5dB", "pan": -0.28, "patch": "freqshift-barber", "score": t_fs_barber.finish()},
            {"name": "fs_bell_perc", "gain": "-2.5dB", "pan": 0.32, "patch": "freqshift-bell", "score": t_fs_bell.finish()},
            {
                "name": "fs_dual_rhodes", "gain": "-3.5dB", "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{"type": "epiano", "epiano": {"kind": "rhodes", "bark": 0.38, "bell": 0.56, "hammer": 0.50}}],
                        "amp": "2ms 0 1 1.4s",
                    },
                    "fx": [
                        {"type": "freqshift", "kind": "dual", "shift": 2.4, "feedback": 0.0, "delay_ms": 20.0, "spread": 0.90, "mix": 0.58},
                        "reverb kind=room decay=1.4s mix=0.16 predelay=10ms",
                    ],
                },
                "score": t_fs_dual.finish(),
            },
            {
                "name": "fs_bode_bass", "gain": "-3dB", "pan": -0.06,
                "patch": {
                    "synth": {
                        "layers": [{"type": "acid", "acid": {"kind": "tb303", "cutoff": 0.52, "res": 0.62, "env_mod": 0.65, "accent": 0.55, "drive": 0.32}}],
                        "amp": "2ms 0 1 180ms",
                    },
                    "fx": [
                        {"type": "freqshift", "kind": "bode", "shift": 3.5, "feedback": 0.0, "delay_ms": 20.0, "spread": 0.65, "mix": 0.34},
                    ],
                },
                "score": t_fs_bode.finish(),
            },

            # --- 4. z79 TAIKO FAMILY (5 kinds) ---
            {
                "name": "odaiko", "gain": "-2dB", "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "taiko",
                            "taiko": {
                                "kind": "taiko", "shell": 0.86, "tension": 0.66, "decay": "1.6s", "spread": 0.74,
                                "rim": {"value": 0.0, "mod": [{"src": "auto.rm", "amount": 1.0}]},
                                "roll": {"value": 0.0, "mod": [{"src": "auto.rl", "amount": 1.0}]},
                                "damp": 0.08,
                            },
                        }],
                        "amp": "2ms 0 1 1.4s",
                    },
                    "fx": ["reverb kind=hall decay=1.8s mix=0.16 predelay=10ms"],
                },
                "auto": {
                    "rm": {"points": pts_list(odaiko_rim_pts)},
                    "rl": {"points": pts_list(odaiko_roll_pts)},
                },
                "score": t_odaiko.finish(),
            },
            {
                "name": "grancassa", "gain": "-3dB", "pan": 0.04,
                "patch": {
                    "synth": {
                        "layers": [{"type": "taiko", "taiko": {"kind": "grancassa", "shell": 0.90, "tension": 0.54, "decay": "2.0s", "spread": 0.70, "rim": 0.08, "roll": 0.0, "damp": 0.10}}],
                        "amp": "2ms 0 1 1.6s",
                    },
                },
                "score": t_grancassa.finish(),
            },
            {
                "name": "concert_tom", "gain": "-3dB", "pan": -0.18,
                "patch": {
                    "synth": {
                        "layers": [{"type": "taiko", "taiko": {"kind": "tom", "shell": 0.78, "tension": 0.68, "decay": "1.1s", "spread": 0.72, "rim": 0.20, "roll": 0.0, "damp": 0.14}}],
                        "amp": "2ms 0 1 950ms",
                    },
                    "fx": ["reverb kind=room decay=1.2s mix=0.14 predelay=8ms"],
                },
                "score": t_tom.finish(),
            },
            {
                "name": "bendir", "gain": "-4dB", "pan": 0.24,
                "patch": {
                    "synth": {
                        "layers": [{"type": "taiko", "taiko": {"kind": "bendir", "shell": 0.80, "tension": 0.62, "decay": "1.2s", "spread": 0.72, "rim": 0.30, "roll": 0.0, "damp": 0.10}}],
                        "amp": "2ms 0 1 900ms",
                    },
                },
                "score": t_bendir.finish(),
            },
            {
                "name": "timbale", "gain": "-2.5dB", "pan": 0.30,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "taiko",
                            "taiko": {
                                "kind": "timbale", "shell": 0.74, "tension": 0.76, "decay": "0.9s", "spread": 0.76,
                                "rim": {"value": 0.0, "mod": [{"src": "auto.rm", "amount": 1.0}]},
                                "roll": 0.0, "damp": 0.08,
                            },
                        }],
                        "amp": "2ms 0 1 750ms",
                    },
                    "fx": ["reverb kind=room decay=1.1s mix=0.14 predelay=8ms"],
                },
                "auto": {"rm": {"points": pts_list(timbale_rim_pts)}},
                "score": t_timbale.finish(),
            },

            # --- 5. z79 CONSORT FAMILY (5 kinds) ---
            {
                "name": "consort_viol", "gain": "-4dB", "pan": -0.26,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "consort",
                            "consort": {
                                "kind": "viol", "body": 0.84, "air": 0.32, "spread": 0.74,
                                "pressure": {"value": 0.0, "mod": [{"src": "auto.pr", "amount": 1.0}]},
                                "ornament": 0.34, "reed": 0.48,
                            },
                        }],
                        "amp": "32ms 0 1 520ms",
                    },
                    "fx": ["reverb kind=hall decay=2.4s mix=0.22 predelay=14ms"],
                },
                "auto": {"pr": {"points": pts_list(viol_press_pts)}},
                "score": t_viol.finish(),
            },
            {
                "name": "consort_crumhorn", "gain": "-3.5dB", "pan": 0.22,
                "patch": {
                    "synth": {
                        "layers": [{"type": "consort", "consort": {"kind": "crumhorn", "body": 0.80, "air": 0.36, "spread": 0.68, "pressure": 0.74, "ornament": 0.28, "reed": 0.76}}],
                        "amp": "14ms 0 1 220ms",
                    },
                    "fx": ["reverb kind=room decay=1.4s mix=0.16 predelay=8ms"],
                },
                "score": t_crumhorn.finish(),
            },
            {
                "name": "consort_cornett", "gain": "-3dB", "pan": 0.16,
                "patch": {
                    "synth": {
                        "layers": [{"type": "consort", "consort": {"kind": "cornett", "body": 0.80, "air": 0.38, "spread": 0.72, "pressure": 0.74, "ornament": 0.38, "reed": 0.54}}],
                        "amp": "16ms 0 1 260ms",
                    },
                    "fx": ["reverb kind=hall decay=2.0s mix=0.18 predelay=12ms"],
                },
                "score": t_cornett.finish(),
            },
            {
                "name": "consort_regal", "gain": "-4.5dB", "pan": -0.28,
                "patch": {
                    "synth": {
                        "layers": [{"type": "consort", "consort": {"kind": "regal", "body": 0.76, "air": 0.40, "spread": 0.72, "pressure": 0.68, "ornament": 0.16, "reed": 0.78}}],
                        "amp": "12ms 0 1 240ms",
                    },
                    "fx": ["reverb kind=hall decay=1.8s mix=0.18 predelay=10ms"],
                },
                "score": t_regal.finish(),
            },
            {
                "name": "consort_serpent", "gain": "-4dB", "pan": -0.06,
                "patch": {
                    "synth": {
                        "layers": [{"type": "consort", "consort": {"kind": "serpent", "body": 0.86, "air": 0.34, "spread": 0.66, "pressure": 0.66, "ornament": 0.20, "reed": 0.44}}],
                        "amp": "30ms 0 1 450ms",
                    },
                    "fx": ["reverb kind=hall decay=2.2s mix=0.18 predelay=12ms"],
                },
                "score": t_serpent.finish(),
            },

            # --- 6. z79 CURIO FAMILY (5 kinds) ---
            {
                "name": "toypiano", "gain": "-2dB", "pan": 0.26,
                "patch": {
                    "synth": {
                        "layers": [{"type": "curio", "curio": {"kind": "toypiano", "body": 0.80, "decay": "1.3s", "spread": 0.74, "motion": 0.45, "bend": 0.0, "grit": 0.52}}],
                        "amp": "2ms 0 1 1.1s",
                    },
                    "fx": ["reverb kind=room decay=1.5s mix=0.18 predelay=10ms"],
                },
                "score": t_toypiano.finish(),
            },
            {
                "name": "omnichord", "gain": "-2dB", "pan": -0.18,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "curio",
                            "curio": {
                                "kind": "omnichord", "body": 0.76, "decay": "1.6s", "spread": 0.80,
                                "motion": {"value": 0.0, "mod": [{"src": "auto.mt", "amount": 1.0}]},
                                "bend": 0.0, "grit": 0.38,
                            },
                        }],
                        "amp": "12ms 0 1 1.2s",
                    },
                    "fx": ["reverb kind=hall decay=2.0s mix=0.18 predelay=12ms"],
                },
                "auto": {"mt": {"points": pts_list(omni_motion_pts)}},
                "score": t_omnichord.finish(),
            },
            {
                "name": "stylophone", "gain": "-4dB", "pan": -0.22,
                "patch": {
                    "synth": {
                        "layers": [{"type": "curio", "curio": {"kind": "stylophone", "body": 0.82, "decay": "0.9s", "spread": 0.68, "motion": 0.58, "bend": 0.0, "grit": 0.62}}],
                        "amp": "4ms 0 1 220ms",
                    },
                    "fx": ["reverb kind=room decay=1.2s mix=0.14 predelay=8ms"],
                },
                "score": t_stylophone.finish(),
            },
            {
                "name": "flexatone", "gain": "-5dB", "pan": 0.34,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "curio",
                            "curio": {
                                "kind": "flexatone", "body": 0.74, "decay": "1.5s", "spread": 0.78,
                                "motion": 0.78,
                                "bend": {"value": 0.0, "mod": [{"src": "auto.bn", "amount": 1.0}]},
                                "grit": 0.48,
                            },
                        }],
                        "amp": "4ms 0 1 1.2s",
                    },
                    "fx": ["reverb kind=hall decay=2.2s mix=0.22 predelay=12ms"],
                },
                "auto": {"bn": {"points": pts_list(flex_bend_pts)}},
                "score": t_flexatone.finish(),
            },
            {
                "name": "kazoo", "gain": "-5dB", "pan": 0.28,
                "patch": {
                    "synth": {
                        "layers": [{"type": "curio", "curio": {"kind": "kazoo", "body": 0.76, "decay": "0.8s", "spread": 0.64, "motion": 0.62, "bend": 0.0, "grit": 0.68}}],
                        "amp": "10ms 0 1 180ms",
                    },
                    "fx": ["reverb kind=room decay=1.1s mix=0.14 predelay=8ms"],
                },
                "score": t_kazoo.finish(),
            },

            # --- 7. LOW-END ANCHORS ---
            {
                "name": "jaco_fretless", "gain": "-2.5dB", "pan": -0.04,
                "patch": {
                    "synth": {
                        "layers": [{"type": "upright", "upright": {"kind": "fretless", "body": 0.72, "bright": 0.62, "sustain": 0.78, "spread": 0.56, "slap": 0.25}}],
                        "amp": "3ms 0 1 700ms",
                    },
                },
                "score": t_fretless.finish(),
            },
            {
                "name": "upright_bass", "gain": "-2.5dB", "pan": 0.04,
                "patch": {
                    "synth": {
                        "layers": [{"type": "upright", "upright": {"kind": "upright", "body": 0.80, "bright": 0.52, "sustain": 0.68, "spread": 0.56, "slap": 0.22}}],
                        "amp": "3ms 0 1 650ms",
                    },
                },
                "score": t_upright.finish(),
            },
            {
                "name": "guimbri_bass", "gain": "-2.5dB", "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{"type": "upright", "upright": {"kind": "guimbri", "body": 0.82, "bright": 0.58, "sustain": 0.66, "spread": 0.64, "slap": 0.45}}],
                        "amp": "2ms 0 1 520ms",
                    },
                },
                "score": t_guimbri.finish(),
            },
        ],
        "master": {
            "gain": "-0.3dB",
            "fx": [
                "filter kind=hp cutoff=34Hz",
                "aura kind=pultec warmth=0.45 amount=0.32 freq=72Hz mix=0.40",
                "aura kind=iron warmth=0.42 amount=0.30 freq=160Hz mix=0.38",
                "aura kind=aphex warmth=0.40 amount=0.52 freq=3200Hz mix=0.56",
                "aura kind=dolbya warmth=0.38 amount=0.48 freq=4800Hz mix=0.50",
                "filter kind=lowshelf cutoff=280Hz gain=-3.8dB",
                "filter kind=highshelf cutoff=3800Hz gain=4.8dB",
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
