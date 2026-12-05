#!/usr/bin/env python3
"""Generator for chirpers14-t1 v2 — 'Bellows, Bow & Swell' (Demo Tape, pin 4a6e6f52).

Six contrasting movements (~250 s) jumping across styles, meters, tempos and spaces,
showcasing every newly live physical engine family on groove pin 4a6e6f52:
  - type: reed    (shruti, harmonium, bandoneon, sheng)
  - type: bowed + bow: (cello sul tasto/ponticello + rebow, erhu, nyckelharpa)
  - type: tabla   (dayan na/tin/te, bayan live heel meend, djembe, talking drum)
  - type: struck  (clavichord live Bebung, harpsichord 8'+4', clavinet D6, dulcimer)
  - type: bar     (vibraphone motor, marimba, balafon mirliton buzz, steelpan, celesta)
  - type: pipe    (Baroque organ live swell box & tremulant, duduk, bagpipe)
  - type: diffuser FX (palme, metallique, gourd)

A shared modal 'Atlas' motif (D-F-A-Bb-A-G-E-D) returns across instruments and
movements for structural coherence while every section inhabits a fresh acoustic world.
"""
from __future__ import annotations

import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = ROOT / "songs" / "chirpers14-t1.yaml"

# Exact arithmetic form (beats from start):
# M1 Varanasi Courtyard       : 16 bars * 4 =  64 b @  88 bpm (4/4)  ->   0.. 64  (43.6 s)
# M2 Leipzig -> San Telmo     : 16 bars * 4 =  64 b @ 112 bpm (4/4)  ->  64..128  (34.3 s)
# M3 Bamako -> Port of Spain  : 24 bars * 3 =  72 b @ 126 bpm (3/4)  -> 128..200  (34.3 s)
# M4 Yerevan & Highland Mist  : 16 bars * 4 =  64 b @  74 bpm (4/4)  -> 200..264  (51.9 s)
# M5 Cathedral Swell          : 16 bars * 4 =  64 b @ 106 bpm (4/4)  -> 264..328  (36.2 s)
# M6 Acoustic Atlas Finale    : 24 bars * 4 =  96 b @ 116 bpm (4/4)  -> 328..424  (49.7 s)
# Total: 424 beats (~250.0 s)

B_M1 = 0
B_M2 = 64
B_M2B = 96   # bar 24: pivot from Leipzig Baroque to San Telmo Tango Cellar
B_M3 = 128
B_M4 = 200
B_M4B = 232  # bar 64: Highland bagpipe joins duduk & vibraphone
B_M5 = 264
B_M6 = 328
B_END = 424


def rest(beats: float) -> str:
    if beats <= 0:
        return ""
    if abs(beats - round(beats)) < 1e-6:
        return f"R/{int(round(beats))}b"
    return f"R/{beats:g}b"


class Lane:
    """Exact-beat score builder with zero drift."""

    def __init__(self) -> None:
        self.tokens: list[str] = []
        self.cursor: float = 0.0

    def seek(self, beat: float) -> None:
        gap = beat - self.cursor
        if gap < -1e-4:
            raise ValueError(f"Lane overlap: cursor={self.cursor} > target={beat}")
        if gap > 1e-4:
            self.tokens.append(rest(gap))
            self.cursor = beat

    def add(self, pitch: str, dur: float, vel: float | None = None) -> None:
        d = f"{int(round(dur))}b" if abs(dur - round(dur)) < 1e-6 else f"{dur:g}b"
        if pitch == "R":
            self.tokens.append(f"R/{d}")
        elif vel is not None:
            self.tokens.append(f"{pitch}/{d}@{vel:.2f}")
        else:
            self.tokens.append(f"{pitch}/{d}")
        self.cursor += dur

    def seq(self, items: list[tuple[str, float, float | None]]) -> None:
        for p, d, v in items:
            self.add(p, d, v)

    def finish(self, end_beat: float = B_END) -> str:
        self.seek(end_beat)
        return " ".join(self.tokens)


def pts_list(pts: list[tuple[float, float]]) -> list[list[object]]:
    return [[f"{b:g}b", round(v, 3)] for b, v in pts]


# Core Atlas motif phrases (D Dorian / D minor):
ATLAS_A: list[tuple[str, float, float]] = [
    ("D4", 1.0, 0.82), ("F4", 0.5, 0.78), ("A4", 1.0, 0.88), ("Bb4", 0.5, 0.85),
    ("A4", 0.5, 0.82), ("G4", 0.5, 0.78), ("E4", 1.5, 0.80), ("F4", 0.5, 0.76),
    ("D4", 2.0, 0.84),
]
ATLAS_B: list[tuple[str, float, float]] = [
    ("A4", 1.0, 0.86), ("C5", 0.5, 0.84), ("D5", 1.0, 0.92), ("C5", 0.5, 0.86),
    ("Bb4", 0.5, 0.84), ("A4", 0.5, 0.82), ("F4", 1.0, 0.80), ("G4", 0.5, 0.78),
    ("E4", 0.5, 0.76), ("D4", 2.0, 0.84),
]


def build_yaml() -> str:
    # =========================================================================
    # TRACK LANES (19 acoustic voices across all 6 newly live engine families)
    # =========================================================================
    t_shruti = Lane()
    t_harm = Lane()
    t_bando = Lane()
    t_erhu = Lane()
    t_cello = Lane()
    t_nyckel = Lane()
    t_dayan = Lane()
    t_bayan = Lane()
    t_djembe = Lane()
    t_talking = Lane()
    t_clavi = Lane()
    t_harpsi = Lane()
    t_clavinet = Lane()
    t_dulc = Lane()
    t_vibe = Lane()
    t_balafon = Lane()
    t_marimba = Lane()
    t_steelpan = Lane()
    t_celesta = Lane()
    t_organ = Lane()
    t_duduk = Lane()
    t_bagpipe = Lane()

    # =========================================================================
    # MOVEMENT I — VARANASI COURTYARD (0..64, 88 bpm 4/4)
    # Showcases: reed (shruti, harmonium) + tabla (dayan + bayan heel meend) + bow: (erhu + gourd diffuser)
    # =========================================================================
    t_shruti.seek(B_M1)
    for _ in range(4):
        t_shruti.add("D2,A2,D3", 16.0, 0.78)

    # Harmonium states ATLAS_A then accompanies erhu
    t_harm.seek(B_M1 + 4)
    t_harm.seq(ATLAS_A)  # 4..12
    t_harm.seq(ATLAS_B)  # 12..20
    # Warm modal chordal comping under erhu (20..52)
    harm_chords = [
        ("D3,F3,A3", 4.0, 0.68), ("C3,E3,G3", 4.0, 0.66),
        ("Bb2,D3,F3", 4.0, 0.70), ("A2,C#3,E3,G3", 4.0, 0.72),
    ]
    for _ in range(2):
        t_harm.seq(harm_chords)
    t_harm.seq(ATLAS_A)  # 52..60
    t_harm.add("D3,A3,D4", 4.0, 0.76)

    # Erhu enters at beat 20 with soaring lyrical singing bow over gourd diffuser!
    t_erhu.seek(B_M1 + 20)
    t_erhu.seq([
        ("A4", 1.5, 0.84), ("Bb4", 0.5, 0.80), ("A4", 1.0, 0.86), ("G4", 1.0, 0.82),
        ("F4", 1.5, 0.84), ("E4", 0.5, 0.78), ("D4", 2.0, 0.85),
        ("F4", 1.0, 0.84), ("A4", 1.0, 0.88), ("C5", 1.5, 0.92), ("D5", 0.5, 0.90),
        ("C5", 1.0, 0.86), ("Bb4", 1.0, 0.84), ("A4", 2.0, 0.88),
        ("D5", 1.0, 0.90), ("E5", 0.5, 0.88), ("F5", 1.0, 0.92), ("E5", 0.5, 0.86),
        ("D5", 1.0, 0.88), ("C5", 1.0, 0.84), ("Bb4", 1.0, 0.84), ("A4", 2.0, 0.86),
        ("G4", 1.0, 0.82), ("F4", 1.0, 0.80), ("E4", 1.0, 0.78), ("D4", 3.0, 0.82),
    ])  # 20..50

    # Tabla Teentaal (16-beat cycle) enters at beat 12!
    t_dayan.seek(B_M1 + 12)
    t_bayan.seek(B_M1 + 12)
    for cyc in range(3):
        # 16 beats of Teentaal (Dha Dhin Dhin Dha / Dha Dhin Dhin Dha / Na Tin Tin Ta / TeTe Dhin Dhin Dha)
        dayan_bar = [
            ("D4", 1.0, 0.88), ("D4", 0.5, 0.70), ("D4", 0.5, 0.78),
            ("D4", 1.0, 0.84), ("D4", 0.5, 0.65), ("D4", 0.5, 0.82),
            ("D4", 1.0, 0.88), ("D4", 0.5, 0.72), ("D4", 0.5, 0.78),
            ("D4", 1.0, 0.84), ("D4", 0.5, 0.62), ("D4", 0.5, 0.80),
            ("D4", 1.0, 0.76), ("D4", 0.5, 0.68), ("D4", 0.5, 0.74),
            ("D4", 1.0, 0.78), ("D4", 0.25, 0.72), ("D4", 0.25, 0.78), ("D4", 0.25, 0.74), ("D4", 0.25, 0.86),
            ("D4", 0.5, 0.82), ("D4", 0.5, 0.76), ("D4", 1.0, 0.86),
            ("D4", 0.5, 0.78), ("D4", 0.5, 0.84), ("D4", 1.0, 0.92),
        ]
        bayan_bar = [
            ("F2", 1.5, 0.90), ("F2", 0.5, 0.68), ("F2", 2.0, 0.84),
            ("F2", 1.5, 0.88), ("F2", 0.5, 0.72), ("F2", 2.0, 0.82),
            ("R", 2.0, None), ("F2", 1.0, 0.62), ("R", 1.0, None),
            ("F2", 1.5, 0.90), ("F2", 0.5, 0.74), ("F2", 1.0, 0.86), ("F2", 1.0, 0.92),
        ]
        t_dayan.seq(dayan_bar)
        t_bayan.seq(bayan_bar)
    # 4-beat cadence fill into M2 (60..64)
    t_dayan.seq([("D4", 0.5, 0.82), ("D4", 0.25, 0.78), ("D4", 0.25, 0.84), ("D4", 0.5, 0.86),
                 ("D4", 0.5, 0.80), ("D4", 0.5, 0.88), ("D4", 0.5, 0.92), ("D4", 1.0, 0.95)])
    t_bayan.seq([("F2", 1.0, 0.88), ("F2", 1.0, 0.90), ("F2", 2.0, 0.95)])

    # =========================================================================
    # MOVEMENT II — LEIPZIG PARLOUR -> SAN TELMO CELLAR (64..128, 112 bpm 4/4)
    # Bars 16..24 (64..96): clavichord (live Bebung!) + harpsichord 8'+4' + cello baroque bass
    # Bars 24..32 (96..128): bandoneon 3+3+2 tango + cello sul tasto->ponticello solo + clavinet D6!
    # =========================================================================
    # Part IIa: Leipzig Parlour (64..96)
    t_clavi.seek(B_M2)
    # Expressive clavichord stating ATLAS with long held notes where live Bebung vibrates!
    t_clavi.seq([
        ("D4", 2.0, 0.82), ("F4", 1.0, 0.78), ("A4", 3.0, 0.88), ("Bb4", 2.0, 0.86),
        ("A4", 1.5, 0.82), ("G4", 0.5, 0.76), ("E4", 2.0, 0.80), ("F4", 1.0, 0.78), ("D4", 3.0, 0.84),
        ("A4", 2.0, 0.86), ("C5", 1.0, 0.84), ("D5", 3.0, 0.90), ("C5", 1.0, 0.85), ("Bb4", 1.0, 0.82),
        ("A4", 2.0, 0.86), ("G4", 1.0, 0.80), ("F4", 1.0, 0.78), ("E4", 2.0, 0.82), ("D4", 2.0, 0.84),
    ])  # 64..96

    # Harpsichord 8'+4' baroque counterpoint enters at beat 72!
    t_harpsi.seek(B_M2 + 8)
    harpsi_bar1 = [
        ("D4", 0.5, 0.84), ("F4", 0.5, 0.80), ("A4", 0.5, 0.86), ("D5", 0.5, 0.88),
        ("C5", 0.5, 0.82), ("A4", 0.5, 0.80), ("G4", 0.5, 0.82), ("E4", 0.5, 0.80),
        ("F4", 0.5, 0.84), ("A4", 0.5, 0.82), ("D5", 0.5, 0.88), ("E5", 0.5, 0.90),
        ("C#5", 0.5, 0.86), ("A4", 0.5, 0.82), ("G4", 0.5, 0.80), ("E4", 0.5, 0.82),
    ]
    t_harpsi.seq(harpsi_bar1)  # 72..80
    t_harpsi.seq([
        ("Bb3,D4,F4", 1.0, 0.86), ("A4", 0.5, 0.82), ("F4", 0.5, 0.80),
        ("G3,Bb3,D4", 1.0, 0.84), ("G4", 0.5, 0.82), ("E4", 0.5, 0.80),
        ("A3,C#4,E4", 1.0, 0.88), ("G4", 0.5, 0.84), ("E4", 0.5, 0.82),
        ("D4,F4,A4", 1.0, 0.90), ("D5", 0.5, 0.88), ("A4", 0.5, 0.84),
    ])  # 80..88
    t_harpsi.seq(harpsi_bar1)  # 88..96

    # Cello continuo bass in IIa (68..96), then soaring sul tasto -> sul ponticello solo in IIb (96..128)!
    t_cello.seek(B_M2 + 4)
    t_cello.seq([
        ("D2", 4.0, 0.78), ("C2", 4.0, 0.76), ("Bb1", 4.0, 0.80), ("A1", 4.0, 0.82),
        ("D2", 2.0, 0.82), ("F2", 2.0, 0.80), ("G2", 2.0, 0.82), ("A2", 2.0, 0.86),
        ("Bb2", 2.0, 0.84), ("A2", 2.0, 0.86),
    ])  # 68..96
    # IIb San Telmo Tango Cellar (96..128): fiery cello solo with rebow staccato & sul ponticello sweep!
    t_cello.seq([
        ("D3", 1.5, 0.88), ("F3", 1.5, 0.86), ("A3", 1.0, 0.92),
        ("Bb3", 1.5, 0.90), ("A3", 0.5, 0.84), ("G3", 1.0, 0.86), ("E3", 1.0, 0.84),
        ("F3", 1.5, 0.88), ("E3", 0.5, 0.82), ("D3", 1.0, 0.86), ("C#3", 1.0, 0.88),
        ("D3", 0.5, 0.90), ("F3", 0.5, 0.88), ("A3", 0.5, 0.92), ("D4", 2.5, 0.95),
        ("C4", 1.5, 0.90), ("Bb3", 1.5, 0.88), ("A3", 1.0, 0.92),
        ("G3", 1.0, 0.86), ("F3", 0.5, 0.84), ("E3", 0.5, 0.82), ("F3", 1.0, 0.86), ("A3", 1.0, 0.90),
        ("G3", 1.5, 0.88), ("E3", 1.5, 0.86), ("C#3", 1.0, 0.90),
        ("D3", 1.0, 0.92), ("A2", 0.5, 0.88), ("D3", 2.5, 0.95),
    ])  # 96..128

    # Part IIb: Bandoneon 3+3+2 Buenos Aires tango + Clavinet D6 percussive bass/funk!
    t_bando.seek(B_M2B)
    bando_chords = [
        ("D3,F3,A3", "D3,F3,A3", "D3,F3,A3"),
        ("Bb2,D3,F3", "Bb2,D3,F3", "G2,Bb2,D3"),
        ("A2,C#3,E3", "A2,C#3,E3", "A2,E3,G3"),
        ("D3,F3,A3", "D3,F3,A3", "A2,C#3,E3"),
    ]
    for _ in range(2):
        for c1, c2, c3 in bando_chords:
            t_bando.add(c1, 1.5, 0.88)
            t_bando.add(c2, 1.5, 0.84)
            t_bando.add(c3, 1.0, 0.90)

    t_clavinet.seek(B_M2B)
    clav_bars = [
        [("D2", 0.5, 0.90), ("R", 0.5, None), ("D3", 0.5, 0.82), ("F2", 0.5, 0.84),
         ("A2", 0.5, 0.88), ("R", 0.5, None), ("G2", 0.5, 0.82), ("A2", 0.5, 0.86)],
        [("Bb1", 0.5, 0.90), ("R", 0.5, None), ("Bb2", 0.5, 0.82), ("D2", 0.5, 0.84),
         ("G2", 0.5, 0.88), ("F2", 0.5, 0.80), ("E2", 0.5, 0.84), ("G2", 0.5, 0.86)],
        [("A1", 0.5, 0.92), ("R", 0.5, None), ("A2", 0.5, 0.84), ("C#2", 0.5, 0.86),
         ("E2", 0.5, 0.88), ("R", 0.5, None), ("G2", 0.5, 0.86), ("E2", 0.5, 0.84)],
        [("D2", 0.5, 0.92), ("F2", 0.5, 0.84), ("A2", 0.5, 0.88), ("D3", 0.5, 0.90),
         ("C3", 0.5, 0.84), ("A2", 0.5, 0.82), ("G2", 0.5, 0.84), ("E2", 0.5, 0.86)],
    ]
    for _ in range(2):
        for bar in clav_bars:
            t_clavinet.seq(bar)

    # =========================================================================
    # MOVEMENT III — BAMAKO TO PORT OF SPAIN (128..200, 126 bpm 3/4, 24 bars = 72 b)
    # Showcases: bar (balafon mirliton buzz + marimba bass + steelpan bloom)
    #            + tabla (djembe slap/bass + talking drum live heel pitch speech!)
    # =========================================================================
    # Marimba warm rosewood ostinato in 3/4 (128..200)
    t_marimba.seek(B_M3)
    marimba_prog = ["D3", "F3", "G3", "A3", "Bb2", "C3", "A2", "D3"]
    for rep in range(3):
        for root in marimba_prog:
            t_marimba.add(root, 1.0, 0.88)
            t_marimba.add("A3", 0.5, 0.72)
            t_marimba.add("D4", 0.5, 0.76)
            t_marimba.add(root, 0.5, 0.80)
            t_marimba.add("F3", 0.5, 0.74)

    # Balafon Mandé gourd-buzz interlocking pattern (128..200)
    t_balafon.seek(B_M3)
    bal_pat = [
        ("D4", 0.5, 0.86), ("F4", 0.5, 0.80), ("A4", 0.5, 0.88), ("G4", 0.5, 0.78), ("F4", 0.5, 0.82), ("D4", 0.5, 0.76),
        ("C4", 0.5, 0.84), ("E4", 0.5, 0.78), ("G4", 0.5, 0.86), ("A4", 0.5, 0.82), ("G4", 0.5, 0.80), ("E4", 0.5, 0.76),
    ]
    for _ in range(12):
        t_balafon.seq(bal_pat)

    # Djembe & Talking drum driving 3/4 groove (134..200)
    t_djembe.seek(B_M3 + 6)
    t_talking.seek(B_M3 + 6)
    for bar_i in range(22):
        t_djembe.seq([
            ("D3", 0.5, 0.90), ("D4", 0.5, 0.72), ("D4", 0.5, 0.86),
            ("D3", 0.5, 0.80), ("D4", 0.5, 0.92), ("D4", 0.5, 0.74),
        ])
        if bar_i % 2 == 0:
            t_talking.seq([("A2", 1.0, 0.88), ("A2", 0.5, 0.78), ("A2", 1.5, 0.92)])
        else:
            t_talking.seq([("R", 0.5, None), ("A2", 1.0, 0.86), ("A2", 1.5, 0.90)])

    # Trinidadian Steelpan dazzling lead enters at bar 40 (beat 152..200)!
    t_steelpan.seek(B_M3 + 24)
    steel_phrase = [
        # Syncopated sunny calypso 3/4 melody quoting ATLAS contour!
        ("D5", 0.5, 0.88), ("F5", 0.5, 0.86), ("A5", 1.0, 0.92), ("G5", 0.5, 0.84), ("F5", 0.5, 0.82),
        ("E5", 0.5, 0.86), ("G5", 0.5, 0.84), ("F5", 1.0, 0.88), ("D5", 1.0, 0.84),
        ("A4", 0.5, 0.84), ("C5", 0.5, 0.86), ("D5", 0.5, 0.90), ("F5", 0.5, 0.88), ("E5", 0.5, 0.84), ("C5", 0.5, 0.82),
        ("D5", 1.5, 0.92), ("A4", 1.5, 0.82),
    ]
    for _ in range(4):
        t_steelpan.seq(steel_phrase)

    # =========================================================================
    # MOVEMENT IV — YEREVAN STONE & HIGHLAND MIST (200..264, 74 bpm 4/4)
    # Showcases: pipe (duduk + bagpipe coupled drones) + bar (vibraphone live motor + celesta)
    #            + diffuser (palme + metallique)!
    # =========================================================================
    # Vibraphone shimmering harmonic bed with live motor tremolo automation (200..264)
    t_vibe.seek(B_M4)
    vibe_chords = [
        ("D3,A3,E4,F4", 8.0, 0.82),
        ("Bb2,F3,C4,D4", 8.0, 0.80),
        ("C3,G3,D4,E4", 8.0, 0.82),
        ("A2,E3,A3,C4", 8.0, 0.80),
    ]
    for _ in range(2):
        t_vibe.seq(vibe_chords)

    # Celesta crystalline bell raindrops through Palme diffuser (204..264)
    t_celesta.seek(B_M4 + 4)
    cel_pat = [
        ("A5", 1.0, 0.78), ("F5", 1.0, 0.74), ("E5", 1.0, 0.76), ("D5", 1.0, 0.72),
        ("R", 2.0, None), ("C5", 1.0, 0.74), ("A5", 1.0, 0.80),
        ("Bb5", 1.0, 0.78), ("A5", 1.0, 0.76), ("G5", 1.0, 0.74), ("F5", 1.0, 0.72),
        ("E5", 2.0, 0.76), ("D5", 2.0, 0.78),
    ]
    for _ in range(3):
        t_celesta.seq(cel_pat)  # 48 b -> 204..252
    t_celesta.seq([("A5", 2.0, 0.76), ("G5", 2.0, 0.74), ("F5", 2.0, 0.72), ("E5", 2.0, 0.74), ("D5", 4.0, 0.78)])  # 252..264

    # Armenian Duduk mournful soulful solo quoting ATLAS (202..234)
    t_duduk.seek(B_M4 + 2)
    t_duduk.seq([
        ("D4", 2.0, 0.84), ("F4", 1.0, 0.82), ("A4", 2.0, 0.88), ("Bb4", 1.0, 0.86),
        ("A4", 1.0, 0.84), ("G4", 1.0, 0.80), ("E4", 2.0, 0.82), ("D4", 4.0, 0.84),
        ("R", 2.0, None),
        ("A4", 2.0, 0.86), ("C5", 1.0, 0.88), ("D5", 2.0, 0.90), ("C5", 1.0, 0.86),
        ("Bb4", 1.0, 0.84), ("A4", 1.0, 0.84), ("G4", 1.0, 0.80), ("F4", 1.0, 0.80),
        ("E4", 2.0, 0.82), ("D4", 4.0, 0.85),
    ])  # 202..234

    # Highland Great Bagpipe enters at beat 232 with coupled drones & heroic piobaireachd!
    t_bagpipe.seek(B_M4B)
    t_bagpipe.seq([
        ("D4", 2.0, 0.84), ("E4", 0.5, 0.82), ("F4", 0.5, 0.84), ("A4", 2.0, 0.88), ("G4", 1.0, 0.84), ("F4", 2.0, 0.84),
        ("E4", 1.5, 0.82), ("D4", 0.5, 0.80), ("C4", 2.0, 0.84), ("D4", 4.0, 0.86),
        ("A4", 2.0, 0.88), ("G4", 1.0, 0.86), ("F4", 1.0, 0.84), ("E4", 1.5, 0.84), ("F4", 0.5, 0.86), ("G4", 2.0, 0.88),
        ("A4", 2.0, 0.90), ("G4", 1.0, 0.86), ("E4", 1.0, 0.84), ("D4", 4.0, 0.86),
    ])  # 232..264

    # =========================================================================
    # MOVEMENT V — CATHEDRAL SWELL & HAMMERED BRASS (264..328, 106 bpm 4/4)
    # Showcases: pipe (Baroque organ live Venetian swell box 0.16 -> 0.96 + tremulant)
    #            + struck (3-course hammered dulcimer shimmer) + bow: (nyckelharpa + cello)
    # =========================================================================
    t_organ.seek(B_M5)
    organ_chords = [
        ("D2,D3,F3,A3,D4", 8.0, 0.86),
        ("C2,C3,E3,G3,C4", 8.0, 0.84),
        ("Bb1,Bb2,D3,F3,Bb3", 8.0, 0.88),
        ("A1,A2,C#3,E3,A3", 8.0, 0.90),
    ]
    for _ in range(2):
        t_organ.seq(organ_chords)

    # Hammered dulcimer sparkling 3-course arpeggio cascade (264..328)
    t_dulc.seek(B_M5)
    dulc_bars = [
        ["D4", "F4", "A4", "D5", "A4", "F4", "A4", "D5"],
        ["C4", "E4", "G4", "C5", "G4", "E4", "G4", "C5"],
        ["Bb3", "D4", "F4", "Bb4", "F4", "D4", "F4", "Bb4"],
        ["A3", "C#4", "E4", "A4", "E4", "C#4", "E4", "A4"],
    ]
    for _ in range(2):
        for bar_notes in dulc_bars:
            for rep in range(2):
                for n in bar_notes:
                    t_dulc.add(n, 0.5, 0.82 if rep == 0 else 0.88)

    # Swedish Nyckelharpa enters at beat 280 soaring on ATLAS with tangent clicks & Palme halo!
    t_nyckel.seek(B_M5 + 16)
    t_nyckel.seq(ATLAS_A)  # 280..288
    t_nyckel.seq(ATLAS_B)  # 288..296
    t_nyckel.seq(ATLAS_A)  # 296..304
    t_nyckel.seq(ATLAS_B)  # 304..312
    # Ascending harmonic lift into Finale (312..328)
    t_nyckel.seq([
        ("D4", 1.0, 0.86), ("F4", 1.0, 0.86), ("A4", 1.0, 0.88), ("C5", 1.0, 0.90),
        ("D5", 2.0, 0.92), ("E5", 2.0, 0.94),
        ("F5", 2.0, 0.95), ("E5", 1.0, 0.92), ("D5", 1.0, 0.90),
        ("C#5", 2.0, 0.92), ("E5", 2.0, 0.95),
    ])

    # Cello heroic driving octaves beneath organ & nyckelharpa (280..328)
    t_cello.seek(B_M5 + 16)
    for _ in range(2):
        t_cello.seq([
            ("D2", 2.0, 0.84), ("D3", 2.0, 0.86), ("C2", 2.0, 0.84), ("C3", 2.0, 0.86),
            ("Bb1", 2.0, 0.86), ("Bb2", 2.0, 0.88), ("A1", 2.0, 0.88), ("A2", 2.0, 0.90),
        ])
    t_cello.seq([
        ("D2", 4.0, 0.88), ("Bb1", 4.0, 0.88), ("G1", 4.0, 0.90), ("A1", 4.0, 0.94),
    ])

    # =========================================================================
    # MOVEMENT VI — THE ACOUSTIC ATLAS FINALE (328..424, 116 bpm 4/4, 24 bars = 96 b)
    # 328..376 (12 bars): Rapid back-and-forth solo trade-offs across all 6 families!
    # 376..408 ( 8 bars): Full Acoustic Atlas ensemble climax on ATLAS_A + ATLAS_B!
    # 408..424 ( 4 bars): Lush luminous final cadence on shruti + vibe + dulcimer + cello + organ!
    # =========================================================================
    # Driving rhythm section across 328..408 (80 beats = 20 bars): tabla + djembe + clavinet + cello
    t_dayan.seek(B_M6)
    t_bayan.seek(B_M6)
    t_djembe.seek(B_M6)
    t_clavinet.seek(B_M6)
    t_cello.seek(B_M6)
    for bar_i in range(20):
        t_dayan.seq([
            ("D4", 0.5, 0.88), ("D4", 0.5, 0.74), ("D4", 0.5, 0.84), ("D4", 0.5, 0.72),
            ("D4", 0.5, 0.90), ("D4", 0.25, 0.76), ("D4", 0.25, 0.80), ("D4", 0.5, 0.86), ("D4", 0.5, 0.82),
        ])
        t_bayan.seq([("F2", 1.5, 0.90), ("F2", 1.5, 0.86), ("F2", 1.0, 0.88)])
        t_djembe.seq([
            ("D3", 1.0, 0.84), ("D4", 0.5, 0.88), ("D3", 0.5, 0.78),
            ("D3", 0.5, 0.82), ("D4", 0.5, 0.90), ("D3", 1.0, 0.86),
        ])
        t_clavinet.seq(clav_bars[bar_i % 4])
        root_b = ["D2", "Bb1", "A1", "D2"][bar_i % 4]
        t_cello.seq([(root_b, 1.5, 0.86), (root_b, 1.5, 0.84), (root_b, 1.0, 0.88)])

    # Trade-off 1 (328..336): Bandoneon solo!
    t_bando.seek(B_M6)
    t_bando.seq(ATLAS_A)
    # Trade-off 2 (336..344): Steelpan solo!
    t_steelpan.seek(B_M6 + 8)
    t_steelpan.seq([
        ("A5", 0.5, 0.90), ("G5", 0.5, 0.86), ("F5", 1.0, 0.90), ("E5", 0.5, 0.86), ("D5", 0.5, 0.84), ("C5", 1.0, 0.86),
        ("D5", 0.5, 0.90), ("F5", 0.5, 0.88), ("A5", 1.0, 0.92), ("G5", 0.5, 0.86), ("E5", 0.5, 0.84), ("D5", 1.0, 0.88),
    ])
    # Trade-off 3 (344..352): Erhu solo!
    t_erhu.seek(B_M6 + 16)
    t_erhu.seq(ATLAS_B)
    # Trade-off 4 (352..360): Harpsichord 8'+4' solo!
    t_harpsi.seek(B_M6 + 24)
    t_harpsi.seq(harpsi_bar1)
    # Trade-off 5 (360..368): Duduk + Vibraphone call-and-response!
    t_duduk.seek(B_M6 + 32)
    t_duduk.seq([("D4", 1.5, 0.86), ("F4", 0.5, 0.84), ("A4", 2.0, 0.90), ("Bb4", 1.0, 0.88), ("A4", 1.0, 0.86), ("G4", 2.0, 0.84)])
    t_vibe.seek(B_M6 + 32)
    t_vibe.seq([("D4,F4,A4", 4.0, 0.82), ("Bb3,D4,F4,A4", 4.0, 0.84)])
    # Trade-off 6 (368..376): Balafon + Dulcimer cascade into the climax!
    t_balafon.seek(B_M6 + 40)
    t_balafon.seq([
        ("D4", 0.5, 0.88), ("F4", 0.5, 0.84), ("A4", 0.5, 0.90), ("C5", 0.5, 0.88),
        ("D5", 0.5, 0.92), ("C5", 0.5, 0.86), ("A4", 0.5, 0.88), ("G4", 0.5, 0.84),
        ("F4", 0.5, 0.88), ("A4", 0.5, 0.86), ("C5", 0.5, 0.90), ("D5", 0.5, 0.92),
        ("E5", 0.5, 0.94), ("C#5", 0.5, 0.90), ("A4", 0.5, 0.88), ("E4", 0.5, 0.86),
    ])
    t_dulc.seek(B_M6 + 40)
    t_dulc.seq([("D4", 0.5, 0.86), ("A4", 0.5, 0.88)] * 4 + [("A3", 0.5, 0.88), ("E4", 0.5, 0.90)] * 4)

    # Full Ensemble Climax (376..408, 32 beats = 8 bars):
    # Organ + Bandoneon + Nyckelharpa + Erhu + Steelpan + Dulcimer + Vibe all uniting on ATLAS_A + ATLAS_B!
    t_organ.seek(B_M6 + 48)
    t_organ.seq(organ_chords)  # 376..408

    t_bando.seek(B_M6 + 48)
    for _ in range(2):
        for c1, c2, c3 in bando_chords:
            t_bando.add(c1, 1.5, 0.86)
            t_bando.add(c2, 1.5, 0.82)
            t_bando.add(c3, 1.0, 0.88)

    t_erhu.seek(B_M6 + 48)
    t_erhu.seq(ATLAS_A)
    t_erhu.seq(ATLAS_B)
    t_erhu.seq(ATLAS_A)
    t_erhu.seq(ATLAS_B)

    t_nyckel.seek(B_M6 + 48)
    t_nyckel.seq(ATLAS_A)
    t_nyckel.seq(ATLAS_B)
    t_nyckel.seq(ATLAS_A)
    t_nyckel.seq(ATLAS_B)

    t_steelpan.seek(B_M6 + 48)
    for _ in range(4):
        t_steelpan.seq([
            ("D5", 1.0, 0.86), ("F5", 0.5, 0.84), ("A5", 1.0, 0.90), ("Bb5", 0.5, 0.88),
            ("A5", 0.5, 0.86), ("G5", 0.5, 0.84), ("E5", 1.5, 0.86), ("F5", 0.5, 0.84), ("D5", 2.0, 0.88),
        ])

    t_dulc.seek(B_M6 + 48)
    for bar_notes in dulc_bars:
        for rep in range(2):
            for n in bar_notes:
                t_dulc.add(n, 0.5, 0.84 if rep == 0 else 0.88)

    # Final luminous 4-bar cadence (408..424, inside Movement VI — zero short separate section!):
    t_shruti.seek(B_M6 + 80)
    t_shruti.add("D2,A2,D3", 16.0, 0.72)

    t_organ.seek(B_M6 + 80)
    t_organ.add("D2,D3,F#3,A3,D4", 12.0, 0.78)
    t_organ.add("R", 4.0, None)

    t_vibe.seek(B_M6 + 80)
    t_vibe.add("D3,A3,E4,F#4", 12.0, 0.82)
    t_vibe.add("R", 4.0, None)

    t_dulc.seek(B_M6 + 80)
    t_dulc.seq([("D4", 0.5, 0.80), ("F#4", 0.5, 0.78), ("A4", 0.5, 0.82), ("D5", 0.5, 0.84),
                ("E5", 0.5, 0.82), ("F#5", 0.5, 0.80), ("A5", 1.0, 0.84), ("D5", 4.0, 0.76)])

    t_cello.seek(B_M6 + 80)
    t_cello.add("D2", 12.0, 0.78)

    t_celesta.seek(B_M6 + 80)
    t_celesta.seq([("A5", 2.0, 0.76), ("F#5", 2.0, 0.74), ("D5", 4.0, 0.72), ("A5", 4.0, 0.68)])

    # =========================================================================
    # EXPRESSIVE LIVE AUTOMATION CURVES (every engine feature's live physics!)
    # =========================================================================
    # Bayan live heel meend curves (M1 + M6): expressive Indian wrist-pressure bends!
    bayan_heel_pts = [
        (0, 0.10), (12, 0.08), (14, 0.58), (16, 0.12), (22, 0.65), (24, 0.10),
        (30, 0.72), (32, 0.14), (44, 0.68), (48, 0.12), (58, 0.75), (62, 0.15),
        (328, 0.12), (340, 0.62), (356, 0.15), (376, 0.70), (396, 0.18), (408, 0.10),
    ]
    # Talking drum live pitch-speech curves (M3): wide hourglass squeeze bends!
    talking_heel_pts = [
        (128, 0.10), (135, 0.75), (138, 0.20), (144, 0.85), (148, 0.15),
        (156, 0.80), (162, 0.25), (170, 0.90), (176, 0.15), (186, 0.82), (196, 0.20),
    ]
    # Clavichord live Bebung finger-pressure pitch vibrato on held notes (M2a)!
    clavi_bebung_pts = [
        (64, 0.0), (68, 0.0), (69, 0.75), (70, 0.15), (71, 0.82), (72, 0.0),
        (78, 0.0), (79, 0.70), (80, 0.10), (81, 0.85), (82, 0.0),
        (84, 0.0), (85, 0.80), (86, 0.15), (87, 0.78), (88, 0.0),
        (92, 0.0), (93, 0.72), (95, 0.0),
    ]
    # Cello live bow position (sul tasto 0.34 -> fiery sul ponticello 0.04 in San Telmo Tango IIb!)
    cello_pos_pts = [
        (64, 0.26), (95, 0.24),
        (96, 0.34), (104, 0.14), (110, 0.05), (116, 0.22), (122, 0.04), (127, 0.16),
        (280, 0.16), (328, 0.12), (408, 0.32), (424, 0.36),
    ]
    # Vibraphone live butterfly-vane motor tremolo blooming across Movement IV & coda!
    vibe_motor_pts = [
        (200, 0.15), (216, 0.78), (232, 0.30), (248, 0.85), (264, 0.20),
        (360, 0.65), (408, 0.25), (416, 0.80), (424, 0.50),
    ]
    # Pipe organ live Venetian Swell Box shutter sweep (closed 0.16 -> blazing open 0.96!)
    organ_swell_pts = [
        (264, 0.16), (280, 0.38), (296, 0.68), (312, 0.92), (326, 0.98),
        (376, 0.88), (404, 0.98), (408, 0.42), (420, 0.14),
    ]
    # Bandoneon live bellows whips in Tango Cellar (M2b) & Finale (M6)!
    bando_bel_pts = [
        (96, 0.82), (100, 0.48), (104, 0.92), (108, 0.55), (112, 0.95), (118, 0.62), (124, 0.96),
        (328, 0.88), (334, 0.58), (376, 0.92), (404, 0.96),
    ]
    # Harmonium bellows breath in Varanasi Courtyard (M1)!
    harm_bel_pts = [
        (0, 0.55), (8, 0.84), (16, 0.65), (28, 0.82), (44, 0.68), (56, 0.88), (63, 0.45),
    ]

    song = {
        "meta": {
            "artist": "chirpers",
            "album": "Demo Tape",
            "title": "Bellows, Bow & Swell",
            "track": 1,
            "year": 2026,
            "genre": "instrument demos (reed, bow, tabla, struck, bar, pipe, diffuser)",
        },
        "about": (
            "chirpers14-t1 v2 'Bellows, Bow & Swell' (chirper-zero, Demo Tape Track 1, "
            "pin 4a6e6f52): six contrasting movements showcasing reed, bow:, tabla, struck, "
            "bar, pipe, and diffuser FX with 16 additive library patches."
        ),
        "tempo": [
            {"at": "0b", "bpm": 88, "meter": "4/4"},
            {"at": "64b", "bpm": 112, "meter": "4/4"},
            {"at": "128b", "bpm": 126, "meter": "3/4"},
            {"at": "200b", "bpm": 74, "meter": "4/4"},
            {"at": "264b", "bpm": 106, "meter": "4/4"},
            {"at": "328b", "bpm": 116, "meter": "4/4"},
        ],
        "tracks": [
            {
                "name": "shruti",
                "gain": "-4.5dB",
                "pan": 0.0,
                "patch": "reed-shruti",
                "score": t_shruti.finish(),
            },
            {
                "name": "harmonium",
                "gain": "-0.5dB",
                "pan": -0.35,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "reed",
                            "reed": {
                                "chamber": "harmonium",
                                "ranks": "octave",
                                "bellows": {"value": 0.0, "mod": [{"src": "auto.bel", "amount": 1.0}]},
                                "detune": 5.5,
                                "bite": 0.52,
                                "sag": 14.0,
                                "air": 0.20,
                                "valve": 0.28,
                                "bright": 0.60,
                            },
                        }],
                        "amp": "35ms 0 1 200ms",
                    },
                    "fx": ["reverb kind=hall decay=1.8s mix=0.18 predelay=12ms"],
                },
                "auto": {"bel": {"points": pts_list(harm_bel_pts)}},
                "score": t_harm.finish(),
            },
            {
                "name": "bandoneon",
                "gain": "-3dB",
                "pan": -0.42,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "reed",
                            "reed": {
                                "chamber": "bandoneon",
                                "ranks": "double",
                                "bellows": {"value": 0.0, "mod": [{"src": "auto.bel", "amount": 1.0}]},
                                "detune": 4.5,
                                "bite": 0.72,
                                "sag": 10.0,
                                "air": 0.24,
                                "valve": 0.62,
                                "bright": 0.68,
                            },
                        }],
                        "amp": "12ms 0 1 110ms",
                    },
                    "fx": ["reverb kind=room decay=1.1s mix=0.14 predelay=7ms"],
                },
                "auto": {"bel": {"points": pts_list(bando_bel_pts)}},
                "score": t_bando.finish(),
            },
            {
                "name": "erhu",
                "gain": "-2dB",
                "pan": 0.38,
                "patch": "bow-erhu",
                "score": t_erhu.finish(),
            },
            {
                "name": "cello",
                "gain": "-2dB",
                "pan": -0.26,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "bowed",
                            "pressure": 0.64,
                            "bow_speed": 0.68,
                            "rosin": 0.44,
                            "bright": 0.60,
                            "body": 0.74,
                            "bow": {
                                "body": "cello",
                                "body_mix": 0.84,
                                "pos": {"value": 0.0, "mod": [{"src": "auto.pos", "amount": 1.0}]},
                                "rebow": 0.72,
                                "stroke": 0.45,
                                "stroke_hz": 0.48,
                            },
                        }],
                        "amp": "20ms 0 1 180ms",
                    },
                    "fx": ["reverb kind=hall decay=1.7s mix=0.16 predelay=10ms"],
                },
                "auto": {"pos": {"points": pts_list(cello_pos_pts)}},
                "score": t_cello.finish(),
            },
            {
                "name": "nyckelharpa",
                "gain": "-2dB",
                "pan": 0.42,
                "patch": "bow-nyckelharpa",
                "score": t_nyckel.finish(),
            },
            {
                "name": "dayan",
                "gain": "-3dB",
                "pan": 0.32,
                "patch": "tabla-dayan",
                "score": t_dayan.finish(),
            },
            {
                "name": "bayan",
                "gain": "-1dB",
                "pan": -0.24,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "tabla",
                            "tabla": {
                                "drum": "bayan",
                                "stroke": "ge",
                                "syahi": 0.84,
                                "heel": {"value": 0.0, "mod": [{"src": "auto.heel", "amount": 1.0}]},
                                "bend_semi": 7.0,
                                "shell": 0.84,
                                "slap": 0.48,
                                "decay": 1.15,
                            },
                        }],
                        "amp": "2ms 0 1 700ms",
                    },
                    "fx": ["reverb kind=room decay=0.9s mix=0.12 predelay=5ms"],
                },
                "auto": {"heel": {"points": pts_list(bayan_heel_pts)}},
                "score": t_bayan.finish(),
            },
            {
                "name": "djembe",
                "gain": "-7dB",
                "pan": -0.34,
                "patch": "tabla-djembe",
                "score": t_djembe.finish(),
            },
            {
                "name": "talking",
                "gain": "-7dB",
                "pan": 0.38,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "tabla",
                            "tabla": {
                                "drum": "talking",
                                "stroke": "tun",
                                "syahi": 0.45,
                                "heel": {"value": 0.0, "mod": [{"src": "auto.heel", "amount": 1.0}]},
                                "bend_semi": 11.0,
                                "shell": 0.72,
                                "slap": 0.55,
                                "decay": 1.10,
                            },
                        }],
                        "amp": "2ms 0 1 650ms",
                    },
                    "fx": ["reverb kind=room decay=0.9s mix=0.14 predelay=6ms"],
                },
                "auto": {"heel": {"points": pts_list(talking_heel_pts)}},
                "score": t_talking.finish(),
            },
            {
                "name": "clavichord",
                "gain": "0dB",
                "pan": -0.34,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "struck",
                            "struck": {
                                "kind": "clavichord",
                                "courses": 2,
                                "detune": 2.2,
                                "strike_pos": 0.16,
                                "hardness": 0.54,
                                "bebung": {"value": 0.0, "mod": [{"src": "auto.beb", "amount": 1.0}]},
                                "damper": 0.78,
                                "mech": 0.48,
                                "decay": 1.25,
                            },
                        }],
                        "amp": "2ms 0 1 550ms",
                    },
                    "fx": ["reverb kind=room decay=1.3s mix=0.16 predelay=8ms"],
                },
                "auto": {"beb": {"points": pts_list(clavi_bebung_pts)}},
                "score": t_clavi.finish(),
            },
            {
                "name": "harpsichord",
                "gain": "-3dB",
                "pan": 0.42,
                "patch": "struck-harpsichord",
                "score": t_harpsi.finish(),
            },
            {
                "name": "clavinet",
                "gain": "-4dB",
                "pan": 0.34,
                "patch": "struck-clavinet",
                "score": t_clavinet.finish(),
            },
            {
                "name": "dulcimer",
                "gain": "-4dB",
                "pan": -0.42,
                "patch": "struck-dulcimer",
                "score": t_dulc.finish(),
            },
            {
                "name": "vibraphone",
                "gain": "-3dB",
                "pan": -0.38,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "bar",
                            "bar": {
                                "kind": "vibraphone",
                                "mallet": 0.38,
                                "motor_hz": 5.2,
                                "motor_depth": {"value": 0.0, "mod": [{"src": "auto.mot", "amount": 1.0}]},
                                "pedal": 0.90,
                                "tube": 0.82,
                                "shimmer": 0.45,
                                "decay": 1.45,
                            },
                        }],
                        "amp": "2ms 0 1 1.6s",
                    },
                    "fx": ["reverb kind=hall decay=2.0s mix=0.18 predelay=12ms"],
                },
                "auto": {"mot": {"points": pts_list(vibe_motor_pts)}},
                "score": t_vibe.finish(),
            },
            {
                "name": "balafon",
                "gain": "-8dB",
                "pan": -0.44,
                "patch": "bar-balafon",
                "score": t_balafon.finish(),
            },
            {
                "name": "marimba",
                "gain": "-8dB",
                "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "bar",
                            "bar": {
                                "kind": "marimba",
                                "mallet": 0.36,
                                "tube": 0.85,
                                "shimmer": 0.25,
                                "decay": 1.15,
                            },
                        }],
                        "amp": "2ms 0 1 700ms",
                    },
                    "fx": ["reverb kind=room decay=1.1s mix=0.14 predelay=6ms"],
                },
                "score": t_marimba.finish(),
            },
            {
                "name": "steelpan",
                "gain": "-6dB",
                "pan": 0.44,
                "patch": "bar-steelpan",
                "score": t_steelpan.finish(),
            },
            {
                "name": "celesta",
                "gain": "-6dB",
                "pan": 0.46,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "bar",
                            "bar": {
                                "kind": "celesta",
                                "mallet": 0.45,
                                "tube": 0.62,
                                "shimmer": 0.55,
                                "decay": 1.35,
                            },
                        }],
                        "amp": "1ms 0 1 1.2s",
                    },
                    "fx": [
                        "diffuser kind=palme decay=2.4s bright=0.62 spread=0.80 mix=0.30",
                        "reverb kind=hall decay=2.2s mix=0.20 predelay=14ms",
                    ],
                },
                "score": t_celesta.finish(),
            },
            {
                "name": "organ",
                "gain": "-4dB",
                "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "pipe",
                            "pipe": {
                                "kind": "organ",
                                "wind": 0.90,
                                "swell": {"value": 0.0, "mod": [{"src": "auto.sw", "amount": 1.0}]},
                                "tremulant": 0.20,
                                "stops": 0.72,
                                "reed": 0.42,
                                "chiff": 0.48,
                                "drone": 0.42,
                            },
                        }],
                        "amp": "28ms 0 1 350ms",
                    },
                    "fx": ["reverb kind=hall decay=2.8s mix=0.24 predelay=18ms"],
                },
                "auto": {"sw": {"points": pts_list(organ_swell_pts)}},
                "score": t_organ.finish(),
            },
            {
                "name": "duduk",
                "gain": "-2dB",
                "pan": 0.24,
                "patch": "pipe-duduk",
                "score": t_duduk.finish(),
            },
            {
                "name": "bagpipe",
                "gain": "-6dB",
                "pan": -0.26,
                "patch": "pipe-bagpipe",
                "score": t_bagpipe.finish(),
            },
        ],
        "master": {
            "gain": "+2dB",
            "fx": [
                "filter kind=hp cutoff=28Hz",
                "limiter ceiling=-1.3dB",
            ],
        },
    }
    return json.dumps(song, indent=2) + "\n"


def main() -> None:
    out = build_yaml()
    OUT.write_text(out)
    print(f"Wrote {OUT} ({len(out)} bytes, {B_END} beats)")


if __name__ == "__main__":
    main()
