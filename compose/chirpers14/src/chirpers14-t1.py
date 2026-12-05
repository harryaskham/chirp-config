#!/usr/bin/env python3
"""Generate chirpers14-t1 v3 'Bellows, Brass & Ether' (Demo Tape, pin 388d563b).

Ten-family physical acoustic showcase across 8 contrasting movements (480 beats,
~288.7 s), unified by the D-Dorian 'Atlas' motif and written as songfmt-clean JSON:
  M1 (0..48b,   88 bpm 4/4): Varanasi Courtyard — reed (shruti, harmonium bellows),
                             tabla (dayan, bayan heel meend), bow: (erhu gourd)
  M2 (48..104b, 112 bpm 4/4): Leipzig & San Telmo — struck (clavichord Bebung,
                             harpsichord, clavinet), reed (bandoneon whips), bow: (cello pos)
  M3 (104..152b, 126 bpm 3/4): Bamako & Port of Spain — bar (balafon buzz, marimba,
                             steelpan bloom), tabla (djembe, talking drum speech)
  M4 (152..208b, 76 bpm 4/4): Alpine Mist & Wire Strings — brass (alphorn), harp
                             (celtic wire, aeolian wind), pipe (duduk, bagpipe), bar (vibe)
  M5 (208..272b, 104 bpm 4/4): Midnight Brass Club — brass (Harmon trumpet live air,
                             plunger trombone live wah, Kaiser tuba), timpani (surdo, roto),
                             bar (vibraphone), struck (clavinet)
  M6 (272..336b, 84 bpm 4/4): Glass & Ether Laboratory — ether (theremin live vibrato,
                             glass armonica, Trautonium subharmonics, musical saw),
                             harp (concert live position, laser AirHarp)
  M7 (336..400b, 108 bpm 4/4): Cathedral Swell & Dresden Thunder — pipe (Baroque organ
                             Venetian swell), brass (Vienna F-horn live cuivre air),
                             timpani (Dresden kettle live pedal glissando), struck (dulcimer),
                             bow: (nyckelharpa)
  M8 (400..480b, 118 bpm 4/4): Grand 10-Family Acoustic Atlas Finale — solo trade-offs,
                             full-atlas D-Dorian climax, and luminous acoustic coda.
"""

from __future__ import annotations

import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = ROOT / "songs" / "chirpers14-t1.yaml"

# Exact arithmetic form (beats)
B_M1 = 0
B_M2 = 48
B_M2B = 76
B_M3 = 104
B_M4 = 152
B_M5 = 208
B_M6 = 272
B_M7 = 336
B_M8 = 400
B_END = 480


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


# Unified D-Dorian "Atlas" motif (M1a + M1b = 16 beats)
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


def build_song() -> dict:
    # Existing 6-family lanes (1..16) + 4 brand-new z73 families (17..29)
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
    # Brand-new z73 showcase lanes!
    t_alphorn = Lane()
    t_celtic = Lane()
    t_aeolian = Lane()
    t_trumpet = Lane()
    t_trombone = Lane()
    t_tuba = Lane()
    t_surdo = Lane()
    t_roto = Lane()
    t_theremin = Lane()
    t_armonica = Lane()
    t_traut = Lane()
    t_saw = Lane()
    t_harp = Lane()
    t_airharp = Lane()
    t_horn = Lane()
    t_timp = Lane()

    # =========================================================================
    # M1 — VARANASI COURTYARD (0..48b, 88 bpm 4/4)
    # =========================================================================
    t_shruti.add("D2,A2,D3", 48.0, 0.68)

    t_harm.seek(4)
    t_harm.seq([
        ("D3", 2.0, 0.76), ("F3", 1.0, 0.78), ("A3", 2.0, 0.84), ("G3", 1.0, 0.78), ("F3", 2.0, 0.76),
        ("E3", 1.0, 0.76), ("D3", 3.0, 0.80),
    ])  # 4..16
    t_harm.seq(ATLAS_A)  # 16..24
    t_harm.seq(ATLAS_B)  # 24..32
    t_harm.seq([
        ("D4", 1.0, 0.84), ("E4", 0.5, 0.80), ("F4", 0.5, 0.82), ("A4", 2.0, 0.88),
        ("Bb4", 1.0, 0.86), ("A4", 1.0, 0.84), ("G4", 1.0, 0.80), ("F4", 1.0, 0.78),
        ("E4", 1.0, 0.78), ("D4", 1.0, 0.82), ("C4", 2.0, 0.76), ("D4", 4.0, 0.82),
    ])  # 32..48

    t_dayan.seek(8)
    t_bayan.seek(8)
    for _ in range(10):  # 40b -> 8..48
        t_dayan.seq([
            ("D4", 0.5, 0.86), ("D4", 0.5, 0.66), ("D4", 0.5, 0.80), ("D4", 0.5, 0.62),
            ("D4", 0.5, 0.88), ("D4", 0.25, 0.70), ("D4", 0.25, 0.76), ("D4", 0.5, 0.84), ("D4", 0.5, 0.72),
        ])
        t_bayan.seq([("F2", 1.5, 0.88), ("F2", 1.0, 0.76), ("F2", 1.5, 0.86)])

    t_erhu.seek(16)
    t_erhu.seq([
        ("A4", 1.5, 0.82), ("G4", 0.5, 0.78), ("F4", 1.0, 0.80), ("E4", 1.0, 0.76),
        ("D4", 2.0, 0.84), ("R", 2.0, None),
        ("D5", 1.5, 0.88), ("C5", 0.5, 0.82), ("A4", 1.0, 0.84), ("G4", 1.0, 0.80),
        ("F4", 1.5, 0.82), ("E4", 0.5, 0.78), ("D4", 2.0, 0.84),
    ])  # 16..32
    t_erhu.seq(ATLAS_A)  # 32..40
    t_erhu.seq([
        ("A4", 1.0, 0.86), ("C5", 1.0, 0.88), ("D5", 2.0, 0.90),
        ("C5", 1.0, 0.84), ("A4", 1.0, 0.82), ("D4", 2.0, 0.84),
    ])  # 40..48

    # =========================================================================
    # M2 — LEIPZIG & SAN TELMO (48..104b, 112 bpm 4/4)
    # =========================================================================
    t_clavi.seek(B_M2)
    t_clavi.seq([
        ("D4", 1.0, 0.80), ("F4", 0.5, 0.76), ("A4", 1.5, 0.86), ("G4", 1.0, 0.80),
        ("F4", 2.0, 0.84), ("E4", 2.0, 0.82),
        ("D4", 1.0, 0.80), ("A4", 1.0, 0.84), ("C5", 1.0, 0.88), ("Bb4", 1.0, 0.84),
        ("A4", 2.0, 0.86), ("D4", 2.0, 0.80),
        ("D4", 0.5, 0.82), ("E4", 0.5, 0.78), ("F4", 0.5, 0.80), ("G4", 0.5, 0.82),
        ("A4", 1.0, 0.86), ("D5", 1.0, 0.90), ("C5", 1.0, 0.84), ("A4", 1.0, 0.82),
        ("G4", 1.0, 0.80), ("F4", 1.0, 0.80), ("E4", 2.0, 0.82), ("D4", 2.0, 0.84),
    ])  # 48..76 (28b)

    t_harpsi.seek(B_M2 + 8)
    for notes in [
        ["D3", "A3", "D4", "F4", "A4", "F4", "D4", "A3"],
        ["C3", "G3", "C4", "E4", "G4", "E4", "C4", "G3"],
        ["Bb2", "F3", "Bb3", "D4", "F4", "D4", "Bb3", "F3"],
        ["A2", "E3", "A3", "C#4", "E4", "C#4", "A3", "E3"],
        ["D3", "F3", "A3", "D4", "F4", "D4", "A3", "F3"],
    ]:
        for n in notes:
            t_harpsi.add(n, 0.5, 0.84)  # 20b -> 56..76

    t_cello.seek(B_M2)
    t_cello.seq([
        ("D2", 4.0, 0.80), ("C2", 4.0, 0.78), ("Bb1", 4.0, 0.80), ("A1", 4.0, 0.82),
        ("D2", 2.0, 0.82), ("F2", 2.0, 0.82), ("G2", 2.0, 0.84), ("A2", 2.0, 0.86),
        ("Bb2", 2.0, 0.86), ("A2", 2.0, 0.88),
    ])  # 48..76

    # M2b: San Telmo Tango Cellar (76..104b, 28 beats = 7 bars)
    t_bando.seek(B_M2B)
    for bar in range(7):
        ch = ["D3,F3,A3", "A3,C#4,E4", "G3,Bb3,D4", "A3,C#4,E4"][bar % 4]
        t_bando.seq([(ch, 1.5, 0.90), (ch, 1.5, 0.86), (ch, 1.0, 0.92)])
    t_cello.seek(B_M2B)
    t_cello.seq(ATLAS_A)  # 76..84
    t_cello.seq(ATLAS_B)  # 84..92
    t_cello.seq([
        ("D3", 1.5, 0.88), ("F3", 1.5, 0.88), ("A3", 1.0, 0.92),
        ("Bb3", 1.5, 0.92), ("A3", 1.5, 0.88), ("G3", 1.0, 0.86),
        ("F3", 1.5, 0.88), ("E3", 1.5, 0.86), ("D3", 1.0, 0.90),
    ])  # 92..104

    clav_bars = [
        [("D3", 0.5, 0.88), ("R", 0.25, None), ("D3", 0.25, 0.76), ("F3", 0.5, 0.86), ("G3", 0.5, 0.84),
         ("A3", 0.5, 0.90), ("R", 0.25, None), ("G3", 0.25, 0.78), ("F3", 0.5, 0.84), ("D3", 0.5, 0.86)],
        [("C3", 0.5, 0.86), ("R", 0.25, None), ("C3", 0.25, 0.74), ("E3", 0.5, 0.84), ("G3", 0.5, 0.86),
         ("A3", 0.5, 0.88), ("G3", 0.5, 0.82), ("E3", 0.5, 0.82), ("C3", 0.5, 0.84)],
    ]
    t_clavinet.seek(B_M2B + 4)
    for b in range(6):
        t_clavinet.seq(clav_bars[b % 2])  # 80..104

    # =========================================================================
    # M3 — BAMAKO & PORT OF SPAIN (104..152b, 126 bpm 3/4, 16 bars = 48b)
    # =========================================================================
    t_balafon.seek(B_M3)
    t_marimba.seek(B_M3)
    t_djembe.seek(B_M3)
    t_talking.seek(B_M3 + 6)
    for bar in range(16):
        root = ["D3", "D3", "C3", "A2"][bar % 4]
        t_marimba.seq([(root, 1.0, 0.84), (root, 0.5, 0.72), (root, 1.0, 0.82), (root, 0.5, 0.76)])
        t_djembe.seq([("D3", 0.75, 0.86), ("D4", 0.75, 0.90), ("D3", 0.5, 0.76), ("D4", 0.5, 0.88), ("D3", 0.5, 0.80)])
        bal = [
            ("D4", 0.5, 0.86), ("F4", 0.5, 0.82), ("A4", 0.5, 0.90),
            ("G4", 0.5, 0.80), ("F4", 0.5, 0.82), ("E4", 0.5, 0.78),
        ] if bar % 2 == 0 else [
            ("A4", 0.5, 0.88), ("C5", 0.5, 0.84), ("D5", 0.5, 0.92),
            ("C5", 0.5, 0.82), ("A4", 0.5, 0.84), ("G4", 0.5, 0.80),
        ]
        t_balafon.seq(bal)
        if bar >= 2:
            t_talking.seq([("G3", 1.0, 0.86), ("A3", 0.5, 0.82), ("D4", 1.0, 0.90), ("A3", 0.5, 0.80)])

    t_steelpan.seek(B_M3 + 12)
    for _ in range(3):  # 36b -> 116..152
        t_steelpan.seq([
            ("D5", 0.75, 0.88), ("F5", 0.75, 0.86), ("A5", 1.5, 0.92),
            ("G5", 0.75, 0.86), ("F5", 0.75, 0.84), ("E5", 0.75, 0.82), ("D5", 0.75, 0.86),
            ("C5", 0.75, 0.82), ("E5", 0.75, 0.84), ("G5", 1.5, 0.88),
            ("A5", 1.0, 0.92), ("G5", 0.5, 0.84), ("F5", 0.75, 0.86), ("D5", 0.75, 0.88),
        ])

    # =========================================================================
    # M4 — ALPINE MIST & WIRE STRINGS (152..208b, 76 bpm 4/4, 14 bars = 56b)
    # NEW z73: brass-alphorn + harp-celtic + harp-aeolian + pipe duduk/bagpipe + vibe
    # =========================================================================
    t_aeolian.seek(B_M4)
    for ch in ["D3,A3,E4", "C3,G3,D4", "Bb2,F3,C4", "A2,E3,A3", "D3,A3,E4", "G3,D4,A4", "A2,E3,A3"]:
        t_aeolian.add(ch, 8.0, 0.66)  # 56b

    t_vibe.seek(B_M4)
    for ch in ["D3,F3,A3,C4", "C3,E3,G3,Bb3", "Bb2,D3,F3,A3", "A2,C3,E3,G3",
               "D3,F3,A3,C4", "G3,Bb3,D4,F4", "A2,C#3,E3,A3"]:
        t_vibe.add(ch, 8.0, 0.74)

    # Wire-strung Irish Clarsach harp sparkling modal filigree (152..208)
    t_celtic.seek(B_M4)
    celtic_bars = [
        ["D4", "A4", "D5", "E5", "F5", "E5", "D5", "A4"],
        ["C4", "G4", "C5", "D5", "E5", "D5", "C5", "G4"],
        ["Bb3", "F4", "Bb4", "C5", "D5", "C5", "Bb4", "F4"],
        ["A3", "E4", "A4", "B4", "C5", "B4", "A4", "E4"],
    ]
    for bar in range(14):
        for n in celtic_bars[bar % 4]:
            t_celtic.add(n, 0.5, 0.78)

    # 12-ft Alpine Spruce Alphorn echoing natural mountain calls (154..178)
    t_alphorn.seek(B_M4 + 2)
    t_alphorn.seq([
        ("D3", 2.0, 0.82), ("A3", 1.5, 0.86), ("D4", 2.5, 0.90), ("F#4", 2.0, 0.88),
        ("E4", 1.5, 0.84), ("D4", 2.5, 0.86), ("A3", 4.0, 0.82),
        ("D3", 1.5, 0.82), ("A3", 1.5, 0.86), ("F#4", 2.0, 0.90), ("A4", 1.5, 0.92), ("D4", 1.5, 0.86),
    ])  # 24b

    # Armenian Duduk mournful reply (176..192)
    t_duduk.seek(B_M4 + 24)
    t_duduk.seq(ATLAS_A)  # 176..184
    t_duduk.seq(ATLAS_B)  # 184..192

    # Highland Great Bagpipe heroic lift (192..208)
    t_bagpipe.seek(B_M4 + 40)
    t_bagpipe.seq([
        ("D4", 1.5, 0.84), ("E4", 0.5, 0.82), ("F4", 1.0, 0.86), ("A4", 2.0, 0.90),
        ("G4", 1.0, 0.86), ("F4", 1.0, 0.84), ("E4", 1.0, 0.82),
        ("D4", 1.0, 0.84), ("F4", 1.0, 0.86), ("A4", 2.0, 0.90), ("G4", 1.0, 0.86), ("E4", 1.0, 0.84), ("D4", 2.0, 0.88),
    ])  # 16b

    # =========================================================================
    # M5 — MIDNIGHT BRASS CLUB (208..272b, 104 bpm 4/4, 16 bars = 64b)
    # NEW z73: Harmon-muted trumpet (live air), plunger trombone (live wah),
    #          Kaiser tuba walking bass, surdo & rototom rhythm + vibe/clavinet
    # =========================================================================
    t_tuba.seek(B_M5)
    t_surdo.seek(B_M5)
    t_roto.seek(B_M5)
    tuba_walk = [
        [("D2", 1.0, 0.86), ("F2", 1.0, 0.82), ("A2", 1.0, 0.84), ("G2", 1.0, 0.82)],
        [("C2", 1.0, 0.84), ("E2", 1.0, 0.80), ("G2", 1.0, 0.84), ("A2", 1.0, 0.86)],
        [("Bb1", 1.0, 0.86), ("D2", 1.0, 0.82), ("F2", 1.0, 0.84), ("G2", 1.0, 0.84)],
        [("A1", 1.0, 0.86), ("C#2", 1.0, 0.82), ("E2", 1.0, 0.84), ("G2", 1.0, 0.88)],
    ]
    for bar in range(16):
        t_tuba.seq(tuba_walk[bar % 4])
        t_surdo.seq([("D2", 1.5, 0.86), ("R", 0.5, None), ("A2", 1.0, 0.82), ("D2", 1.0, 0.84)])
        t_roto.seq([
            ("R", 0.5, None), ("D4", 0.5, 0.78), ("A3", 0.5, 0.82), ("R", 0.5, None),
            ("F4", 0.5, 0.84), ("D4", 0.5, 0.76), ("A3", 0.5, 0.80), ("G3", 0.5, 0.82),
        ])

    # Miles-style Harmon-muted trumpet (208..232, then trading 256..272)
    t_trumpet.seek(B_M5)
    t_trumpet.seq([
        ("R", 2.0, None), ("A4", 1.5, 0.78), ("C5", 0.5, 0.82), ("D5", 2.0, 0.88), ("C5", 1.0, 0.82), ("A4", 1.0, 0.80),
        ("G4", 1.5, 0.78), ("F4", 0.5, 0.76), ("E4", 2.0, 0.80), ("D4", 2.0, 0.82), ("R", 2.0, None),
    ])  # 208..224
    t_trumpet.seq(ATLAS_A)  # 224..232

    # Duke-style talking rubber-plunger trombone solo (232..256)
    t_trombone.seek(B_M5 + 24)
    t_trombone.seq([
        ("D3", 1.5, 0.86), ("F3", 0.5, 0.84), ("A3", 2.0, 0.92), ("Bb3", 1.0, 0.90), ("A3", 1.0, 0.86), ("G3", 2.0, 0.84),
        ("F3", 1.5, 0.86), ("E3", 0.5, 0.82), ("D3", 2.0, 0.88), ("C3", 1.5, 0.84), ("D3", 2.5, 0.90),
        ("A3", 1.5, 0.90), ("C4", 0.5, 0.88), ("D4", 2.0, 0.94), ("C4", 1.0, 0.88), ("A3", 1.0, 0.86), ("G3", 1.0, 0.84), ("F3", 1.0, 0.86),
    ])  # 232..256

    # Trumpet & Trombone hot call-and-response brass duel (256..272)
    t_trumpet.seek(B_M5 + 48)
    t_trumpet.seq([
        ("D5", 0.75, 0.88), ("C5", 0.75, 0.86), ("A4", 1.5, 0.90), ("G4", 1.0, 0.86),
        ("R", 4.0, None),
        ("F5", 1.0, 0.92), ("E5", 0.5, 0.88), ("D5", 1.5, 0.92), ("C5", 1.0, 0.88), ("A4", 4.0, 0.90),
    ])
    t_trombone.seek(B_M5 + 52)
    t_trombone.seq([
        ("F3", 0.75, 0.88), ("G3", 0.75, 0.88), ("A3", 1.5, 0.92), ("D3", 1.0, 0.88),
        ("R", 4.0, None),
        ("A3", 1.5, 0.90), ("G3", 0.5, 0.86), ("E3", 1.0, 0.88), ("D3", 1.0, 0.90),
    ])

    t_vibe.seek(B_M5 + 8)
    for bar in range(14):
        ch = ["D4,F4,A4,C5", "C4,E4,G4,Bb4", "Bb3,D4,F4,A4", "A3,C#4,E4,G4"][bar % 4]
        t_vibe.seq([("R", 1.0, None), (ch, 1.5, 0.72), ("R", 0.5, None), (ch, 1.0, 0.70)])

    # =========================================================================
    # M6 — GLASS & ETHER LABORATORY (272..336b, 84 bpm 4/4, 16 bars = 64b)
    # NEW z73: theremin (live vibrato/formant), glass armonica, Trautonium sub,
    #          bowed musical saw, 47-string concert harp (live pos), laser AirHarp!
    # =========================================================================
    # 1930 Mixture-Trautonium deep subharmonic foundation (272..336)
    t_traut.seek(B_M6)
    for n in ["D2", "C2", "Bb1", "A1", "D2", "G1", "Bb1", "A1"]:
        t_traut.add(n, 8.0, 0.80)

    # 1761 Benjamin Franklin Glass Armonica shimmering wet glass chords (272..336)
    t_armonica.seek(B_M6)
    for ch in ["D4,A4,F5", "C4,G4,E5", "Bb3,F4,D5", "A3,E4,C#5",
               "D4,A4,F5", "G4,D5,Bb5", "Bb3,F4,D5", "A3,E4,A4"]:
        t_armonica.add(ch, 8.0, 0.74)

    # 47-string Concert Pedal Harp sweeping arpeggios (live gut -> pres de la table!)
    t_harp.seek(B_M6)
    harp_arps = [
        ["D3", "A3", "D4", "F4", "A4", "D5", "A4", "F4"],
        ["C3", "G3", "C4", "E4", "G4", "C5", "G4", "E4"],
        ["Bb2", "F3", "Bb3", "D4", "F4", "Bb4", "F4", "D4"],
        ["A2", "E3", "A3", "C#4", "E4", "A4", "E4", "C#4"],
    ]
    for bar in range(16):
        for n in harp_arps[bar % 4]:
            t_harp.add(n, 0.5, 0.80)

    # Laser AirHarp crystalline counter-cascades (288..336)
    t_airharp.seek(B_M6 + 16)
    for bar in range(12):
        pat = ["A5", "F5", "D5", "A4"] if bar % 2 == 0 else ["C6", "A5", "G5", "E5"]
        t_airharp.seq([(pat[0], 0.5, 0.76), (pat[1], 0.5, 0.74), (pat[2], 1.0, 0.78), (pat[3], 2.0, 0.72)])

    # 1920 RCA Ether-Wave Theremin soaring Atlas solo (276..308)
    t_theremin.seek(B_M6 + 4)
    t_theremin.seq(ATLAS_HIGH)  # 276..284
    t_theremin.seq([
        ("A5", 1.5, 0.86), ("C6", 0.5, 0.84), ("D6", 2.0, 0.90), ("C6", 1.0, 0.86),
        ("A5", 1.0, 0.84), ("G5", 1.0, 0.82), ("F5", 1.0, 0.82),
        ("E5", 2.0, 0.84), ("D5", 2.0, 0.86), ("F5", 2.0, 0.84), ("A5", 2.0, 0.88),
        ("G5", 1.5, 0.84), ("F5", 0.5, 0.80), ("E5", 2.0, 0.82), ("D5", 4.0, 0.86),
    ])  # 284..308

    # Bowed Carpenter's Musical Saw ethereal vocal bend duet (308..336)
    t_saw.seek(B_M6 + 36)
    t_saw.seq([
        ("D5", 2.0, 0.82), ("F5", 2.0, 0.84), ("A5", 3.0, 0.88), ("G5", 1.0, 0.84),
        ("F5", 2.0, 0.84), ("E5", 2.0, 0.82), ("D5", 4.0, 0.86),
        ("A5", 2.0, 0.88), ("Bb5", 2.0, 0.90), ("A5", 2.0, 0.86), ("G5", 2.0, 0.84),
        ("E5", 2.0, 0.84), ("D5", 2.0, 0.86),
    ])  # 28b

    # =========================================================================
    # M7 — CATHEDRAL SWELL & DRESDEN THUNDER (336..400b, 108 bpm 4/4, 16 bars = 64b)
    # NEW z73: Dresden timpani LIVE PEDAL GLISSANDO + Vienna F-Horn LIVE CUIVRE
    #          + Baroque Pipe Organ live Venetian swell + Dulcimer + Nyckelharpa!
    # =========================================================================
    t_organ.seek(B_M7)
    for _ in range(2):
        t_organ.seq([
            ("D2,D3,F3,A3,D4", 8.0, 0.86),
            ("C2,C3,E3,G3,C4", 8.0, 0.84),
            ("Bb1,Bb2,D3,F3,Bb3", 8.0, 0.88),
            ("A1,A2,C#3,E3,A3", 8.0, 0.90),
        ])

    # 32-inch Dresden Copper Timpani with dramatic LIVE PEDAL GLISSANDOS!
    t_timp.seek(B_M7)
    for cyc in range(4):
        root = ["D2", "C2", "Bb1", "A1"][cyc]
        fifth = ["A2", "G2", "F2", "E2"][cyc]
        t_timp.seq([
            (root, 2.0, 0.92), (fifth, 1.0, 0.86), (root, 1.0, 0.88),
            (root, 4.0, 0.95),  # long struck pedal-glissando swell!
            (root, 0.5, 0.84), (root, 0.5, 0.86), (fifth, 1.0, 0.90), (root, 2.0, 0.92),
            (fifth, 4.0, 0.94),  # second live pedal glissando!
        ])  # 16b * 4 = 64b

    # Vienna F-Horn heroic cuivré fanfare (live air swell pp -> blazing ff!)
    t_horn.seek(B_M7 + 8)
    t_horn.seq([
        ("D4", 2.0, 0.84), ("A4", 2.0, 0.90), ("F4", 1.5, 0.86), ("G4", 0.5, 0.86), ("A4", 2.0, 0.92),
        ("Bb4", 2.0, 0.92), ("A4", 1.0, 0.88), ("G4", 1.0, 0.86), ("E4", 4.0, 0.90),
    ])  # 344..360
    t_horn.seq(ATLAS_A)  # 360..368
    t_horn.seq(ATLAS_B)  # 368..376
    t_horn.seq([
        ("D4", 2.0, 0.88), ("F4", 2.0, 0.90), ("A4", 2.0, 0.94), ("C5", 2.0, 0.94),
        ("D5", 4.0, 0.96), ("C#5", 2.0, 0.94), ("A4", 2.0, 0.92),
        ("D5", 4.0, 0.96), ("A4", 4.0, 0.94),
    ])  # 376..400

    # Hammered dulcimer sparkling arpeggios + Swedish Nyckelharpa soaring counter-melody
    t_dulc.seek(B_M7)
    for bar in range(16):
        notes = harp_arps[bar % 4]
        for n in notes:
            t_dulc.add(n, 0.5, 0.82)

    t_nyckel.seek(B_M7 + 24)
    t_nyckel.seq(ATLAS_A)  # 360..368
    t_nyckel.seq(ATLAS_B)  # 368..376
    t_nyckel.seq([
        ("D5", 2.0, 0.90), ("C5", 1.0, 0.88), ("A4", 1.0, 0.86),
        ("Bb4", 2.0, 0.90), ("A4", 2.0, 0.88),
        ("G4", 2.0, 0.86), ("F4", 1.0, 0.86), ("E4", 1.0, 0.86),
        ("D4", 2.0, 0.90), ("A4", 2.0, 0.92),
        ("D5", 4.0, 0.94), ("E5", 4.0, 0.95),
    ])  # 376..400

    # =========================================================================
    # M8 — GRAND 10-FAMILY ACOUSTIC ATLAS FINALE (400..480b, 118 bpm 4/4, 80b)
    # 400..448 (48b): Rapid 8-beat solo trade-offs across old & new families!
    # 448..468 (20b): Full 10-Family Acoustic Atlas Climax on ATLAS!
    # 468..480 (12b): Luminous final cadence (shruti + harp + armonica + horn + celesta)!
    # =========================================================================
    # Driving 68b rhythm section (400..468, 17 bars): tabla + timpani + surdo + tuba + clavinet
    t_dayan.seek(B_M8)
    t_bayan.seek(B_M8)
    t_timp.seek(B_M8)
    t_tuba.seek(B_M8)
    t_clavinet.seek(B_M8)
    for bar in range(17):
        t_dayan.seq([
            ("D4", 0.5, 0.88), ("D4", 0.5, 0.72), ("D4", 0.5, 0.84), ("D4", 0.5, 0.70),
            ("D4", 0.5, 0.90), ("D4", 0.5, 0.76), ("D4", 0.5, 0.86), ("D4", 0.5, 0.80),
        ])
        t_bayan.seq([("F2", 1.5, 0.88), ("F2", 1.5, 0.84), ("F2", 1.0, 0.86)])
        rt = ["D2", "C2", "Bb1", "A1"][bar % 4]
        t_timp.seq([(rt, 2.0, 0.90), (rt, 1.0, 0.84), (rt, 1.0, 0.88)])
        t_tuba.seq(tuba_walk[bar % 4])
        t_clavinet.seq(clav_bars[bar % 2])

    # Solo trade-offs (400..448, 6 x 8b):
    # 1. Bandoneon (400..408)
    t_bando.seek(B_M8)
    t_bando.seq(ATLAS_A)
    # 2. Harmon Trumpet (408..416)
    t_trumpet.seek(B_M8 + 8)
    t_trumpet.seq(ATLAS_B)
    # 3. Trinidadian Steelpan (416..424)
    t_steelpan.seek(B_M8 + 16)
    t_steelpan.seq(ATLAS_HIGH)
    # 4. Ether Theremin (424..432)
    t_theremin.seek(B_M8 + 24)
    t_theremin.seq(ATLAS_HIGH)
    # 5. Plunger Trombone (432..440)
    t_trombone.seek(B_M8 + 32)
    t_trombone.seq([
        ("D3", 1.0, 0.90), ("F3", 0.5, 0.88), ("A3", 1.5, 0.94), ("G3", 1.0, 0.88),
        ("F3", 0.5, 0.86), ("E3", 0.5, 0.84), ("D3", 2.0, 0.92), ("A3", 1.0, 0.90),
    ])
    # 6. Concert Pedal Harp + Erhu unison sprint (440..448)
    t_harp.seek(B_M8 + 40)
    t_erhu.seek(B_M8 + 40)
    t_erhu.seq(ATLAS_B)
    for bar in range(2):
        for n in harp_arps[bar]:
            t_harp.add(n, 0.5, 0.86)

    # Full 10-Family Acoustic Atlas Climax (448..468 = 20b)
    t_organ.seek(B_M8 + 48)
    t_organ.seq([
        ("D2,D3,F3,A3,D4", 8.0, 0.90),
        ("Bb1,Bb2,D3,F3,Bb3", 4.0, 0.92),
        ("A1,A2,C#3,E3,A3", 4.0, 0.94),
        ("D2,D3,F#3,A3,D4", 4.0, 0.96),
    ])
    t_horn.seek(B_M8 + 48)
    t_horn.seq(ATLAS_A)
    t_horn.seq(ATLAS_B)
    t_horn.add("D5", 4.0, 0.96)

    t_nyckel.seek(B_M8 + 48)
    t_nyckel.seq(ATLAS_A)
    t_nyckel.seq(ATLAS_B)
    t_nyckel.add("D5", 4.0, 0.94)

    t_theremin.seek(B_M8 + 56)
    t_theremin.seq(ATLAS_HIGH)
    t_theremin.add("D6", 4.0, 0.90)

    # Luminous Final Cadence (468..480 = 12b)
    t_shruti.seek(B_M8 + 68)
    t_shruti.add("D2,A2,D3", 12.0, 0.72)
    t_armonica.seek(B_M8 + 68)
    t_armonica.add("D4,F#4,A4,D5", 12.0, 0.76)
    t_harp.seek(B_M8 + 68)
    t_harp.seq([
        ("D3", 0.5, 0.80), ("A3", 0.5, 0.80), ("D4", 0.5, 0.82), ("F#4", 0.5, 0.84),
        ("A4", 0.5, 0.84), ("D5", 0.5, 0.86), ("F#5", 1.0, 0.86), ("A5", 2.0, 0.82), ("D5", 6.0, 0.78),
    ])
    t_horn.seek(B_M8 + 68)
    t_horn.add("D4", 12.0, 0.76)
    t_celesta.seek(B_M8 + 68)
    t_celesta.seq([("A5", 2.0, 0.78), ("F#5", 2.0, 0.76), ("D5", 8.0, 0.74)])

    # =========================================================================
    # EXPRESSIVE LIVE AUTOMATION CURVES ACROSS ALL 10 PHYSICAL FAMILIES!
    # =========================================================================
    harm_bel_pts = [(0, 0.55), (12, 0.86), (24, 0.68), (36, 0.88), (47, 0.45)]
    bando_bel_pts = [(76, 0.82), (82, 0.50), (88, 0.94), (94, 0.58), (102, 0.96), (400, 0.92), (407, 0.60)]
    bayan_heel_pts = [(8, 0.12), (16, 0.65), (20, 0.14), (28, 0.74), (36, 0.16), (44, 0.72),
                      (400, 0.14), (424, 0.68), (448, 0.74), (466, 0.16)]
    talking_heel_pts = [(110, 0.12), (118, 0.82), (124, 0.20), (132, 0.88), (140, 0.18), (148, 0.84)]
    clavi_bebung_pts = [(48, 0.0), (52, 0.78), (55, 0.12), (60, 0.84), (63, 0.0), (72, 0.76), (75, 0.0)]
    cello_pos_pts = [(48, 0.28), (76, 0.34), (84, 0.06), (92, 0.24), (98, 0.04), (104, 0.20)]
    vibe_motor_pts = [(152, 0.18), (172, 0.82), (192, 0.30), (208, 0.22), (240, 0.75), (272, 0.25)]
    # NEW z73 LIVE AUTOMATION CURVES:
    # Harmon trumpet live air (pp whisper -> bright Miles bite!)
    trp_air_pts = [(208, 0.34), (216, 0.82), (224, 0.52), (231, 0.88),
                   (256, 0.84), (264, 0.92), (408, 0.65), (415, 0.94)]
    # Plunger trombone live talking rubber-plunger "wah-wah" vowels!
    trb_plg_pts = [(232, 0.78), (234, 0.10), (236, 0.82), (238, 0.14), (240, 0.75),
                   (243, 0.08), (246, 0.85), (250, 0.12), (254, 0.76),
                   (260, 0.10), (266, 0.80), (432, 0.78), (435, 0.08), (438, 0.82)]
    # Theremin live hand vibrato & vocal formant bloom!
    th_vib_pts = [(276, 0.15), (282, 0.62), (290, 0.28), (298, 0.74), (306, 0.40),
                  (424, 0.30), (430, 0.78), (456, 0.68), (466, 0.35)]
    # Concert harp live pluck position (warm gut 0.16 -> pres de la table 0.82!)
    harp_pos_pts = [(272, 0.16), (296, 0.78), (316, 0.22), (332, 0.82), (440, 0.45), (468, 0.18)]
    # Pipe organ live Venetian swell box (closed 0.18 -> blazing open 0.98!)
    organ_swell_pts = [(336, 0.18), (352, 0.45), (368, 0.76), (388, 0.96), (399, 0.98),
                       (448, 0.90), (466, 0.98)]
    # Vienna F-Horn live cuivré brass bloom (pp velvet 0.36 -> blazing heroic ff 0.96!)
    horn_air_pts = [(344, 0.38), (356, 0.84), (368, 0.62), (384, 0.94), (398, 0.96),
                    (448, 0.88), (466, 0.96), (468, 0.42), (479, 0.30)]
    # 32-inch Dresden Timpani LIVE FOOT-PEDAL GLISSANDO! (0.50 = 0 st, 0.18..0.85 dramatic kettle pitch sweeps!)
    timp_ped_pts = [(336, 0.50), (340, 0.24), (344, 0.82), (348, 0.50), (352, 0.84), (356, 0.26),
                    (360, 0.50), (366, 0.22), (370, 0.84), (376, 0.50), (382, 0.86), (388, 0.25),
                    (396, 0.82), (400, 0.50), (448, 0.50), (462, 0.78), (467, 0.50)]

    return {
        "meta": {
            "artist": "chirpers",
            "album": "Demo Tape",
            "title": "Bellows, Brass & Ether",
            "track": 1,
            "year": 2026,
            "genre": "instrument demos (reed, bow, tabla, struck, bar, pipe, diffuser, ether, brass, harp, timpani)",
        },
        "about": (
            "chirpers14-t1 v3 'Bellows, Brass & Ether' (chirper-zero, Demo Tape Track 1, "
            "live groove pin 388d563b): eight contrasting movements showcasing all ten live "
            "chirper-zero physical synthesis families (reed, bow:, tabla, struck, bar, pipe, "
            "diffuser FX, and NEW z73 ether, brass, harp, timpani) with 16 newly added "
            "libguard-clean z73 library patches."
        ),
        "event_stable": True,
        "tempo": [
            {"at": "0b", "bpm": 88, "meter": "4/4"},
            {"at": "48b", "bpm": 112, "meter": "4/4"},
            {"at": "104b", "bpm": 126, "meter": "3/4"},
            {"at": "152b", "bpm": 76, "meter": "4/4"},
            {"at": "208b", "bpm": 104, "meter": "4/4"},
            {"at": "272b", "bpm": 84, "meter": "4/4"},
            {"at": "336b", "bpm": 108, "meter": "4/4"},
            {"at": "400b", "bpm": 118, "meter": "4/4"},
        ],
        "tracks": [
            {"name": "shruti", "gain": "-5dB", "pan": 0.0, "patch": "reed-shruti", "score": t_shruti.finish()},
            {
                "name": "harmonium", "gain": "-1dB", "pan": -0.35,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "reed",
                            "reed": {
                                "chamber": "harmonium", "ranks": "octave",
                                "bellows": {"value": 0.0, "mod": [{"src": "auto.bel", "amount": 1.0}]},
                                "detune": 5.5, "bite": 0.52, "sag": 14.0, "air": 0.20, "valve": 0.28, "bright": 0.60,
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
                "name": "bandoneon", "gain": "-3dB", "pan": -0.42,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "reed",
                            "reed": {
                                "chamber": "bandoneon", "ranks": "double",
                                "bellows": {"value": 0.0, "mod": [{"src": "auto.bel", "amount": 1.0}]},
                                "detune": 4.5, "bite": 0.72, "sag": 10.0, "air": 0.24, "valve": 0.62, "bright": 0.68,
                            },
                        }],
                        "amp": "12ms 0 1 110ms",
                    },
                    "fx": ["reverb kind=room decay=1.1s mix=0.14 predelay=7ms"],
                },
                "auto": {"bel": {"points": pts_list(bando_bel_pts)}},
                "score": t_bando.finish(),
            },
            {"name": "erhu", "gain": "-2dB", "pan": 0.38, "patch": "bow-erhu", "score": t_erhu.finish()},
            {
                "name": "cello", "gain": "-2dB", "pan": -0.26,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "bowed", "pressure": 0.64, "bow_speed": 0.68, "rosin": 0.44, "bright": 0.60, "body": 0.74,
                            "bow": {
                                "body": "cello", "body_mix": 0.84,
                                "pos": {"value": 0.0, "mod": [{"src": "auto.pos", "amount": 1.0}]},
                                "rebow": 0.72, "stroke": 0.45, "stroke_hz": 0.48,
                            },
                        }],
                        "amp": "20ms 0 1 180ms",
                    },
                    "fx": ["reverb kind=hall decay=1.7s mix=0.16 predelay=10ms"],
                },
                "auto": {"pos": {"points": pts_list(cello_pos_pts)}},
                "score": t_cello.finish(),
            },
            {"name": "nyckelharpa", "gain": "-2dB", "pan": 0.42, "patch": "bow-nyckelharpa", "score": t_nyckel.finish()},
            {"name": "dayan", "gain": "-3dB", "pan": 0.32, "patch": "tabla-dayan", "score": t_dayan.finish()},
            {
                "name": "bayan", "gain": "-1dB", "pan": -0.24,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "tabla",
                            "tabla": {
                                "drum": "bayan", "stroke": "ge", "syahi": 0.84,
                                "heel": {"value": 0.0, "mod": [{"src": "auto.heel", "amount": 1.0}]},
                                "bend_semi": 7.0, "shell": 0.84, "slap": 0.48, "decay": 1.15,
                            },
                        }],
                        "amp": "2ms 0 1 700ms",
                    },
                    "fx": ["reverb kind=room decay=0.9s mix=0.12 predelay=5ms"],
                },
                "auto": {"heel": {"points": pts_list(bayan_heel_pts)}},
                "score": t_bayan.finish(),
            },
            {"name": "djembe", "gain": "-7dB", "pan": -0.34, "patch": "tabla-djembe", "score": t_djembe.finish()},
            {
                "name": "talking", "gain": "-7dB", "pan": 0.38,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "tabla",
                            "tabla": {
                                "drum": "talking", "stroke": "tun", "syahi": 0.45,
                                "heel": {"value": 0.0, "mod": [{"src": "auto.heel", "amount": 1.0}]},
                                "bend_semi": 11.0, "shell": 0.72, "slap": 0.55, "decay": 1.10,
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
                "name": "clavichord", "gain": "0dB", "pan": -0.34,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "struck",
                            "struck": {
                                "kind": "clavichord", "courses": 2, "detune": 2.2, "strike_pos": 0.16,
                                "hardness": 0.54,
                                "bebung": {"value": 0.0, "mod": [{"src": "auto.beb", "amount": 1.0}]},
                                "damper": 0.78, "mech": 0.48, "decay": 1.25,
                            },
                        }],
                        "amp": "2ms 0 1 550ms",
                    },
                    "fx": ["reverb kind=room decay=1.3s mix=0.16 predelay=8ms"],
                },
                "auto": {"beb": {"points": pts_list(clavi_bebung_pts)}},
                "score": t_clavi.finish(),
            },
            {"name": "harpsichord", "gain": "-3dB", "pan": 0.42, "patch": "struck-harpsichord", "score": t_harpsi.finish()},
            {"name": "clavinet", "gain": "-4dB", "pan": 0.34, "patch": "struck-clavinet", "score": t_clavinet.finish()},
            {"name": "dulcimer", "gain": "-5dB", "pan": -0.42, "patch": "struck-dulcimer", "score": t_dulc.finish()},
            {
                "name": "vibraphone", "gain": "-3dB", "pan": -0.38,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "bar",
                            "bar": {
                                "kind": "vibraphone", "mallet": 0.38, "motor_hz": 5.2,
                                "motor_depth": {"value": 0.0, "mod": [{"src": "auto.mot", "amount": 1.0}]},
                                "pedal": 0.90, "tube": 0.82, "shimmer": 0.45, "decay": 1.45,
                            },
                        }],
                        "amp": "2ms 0 1 1.6s",
                    },
                    "fx": ["reverb kind=hall decay=2.0s mix=0.18 predelay=12ms"],
                },
                "auto": {"mot": {"points": pts_list(vibe_motor_pts)}},
                "score": t_vibe.finish(),
            },
            {"name": "balafon", "gain": "-8dB", "pan": -0.44, "patch": "bar-balafon", "score": t_balafon.finish()},
            {
                "name": "marimba", "gain": "-8dB", "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{"type": "bar", "bar": {"kind": "marimba", "mallet": 0.36, "tube": 0.85, "shimmer": 0.25, "decay": 1.15}}],
                        "amp": "2ms 0 1 700ms",
                    },
                    "fx": ["reverb kind=room decay=1.1s mix=0.14 predelay=6ms"],
                },
                "score": t_marimba.finish(),
            },
            {"name": "steelpan", "gain": "-6dB", "pan": 0.44, "patch": "bar-steelpan", "score": t_steelpan.finish()},
            {
                "name": "celesta", "gain": "-5dB", "pan": 0.44,
                "patch": {
                    "synth": {
                        "layers": [{"type": "bar", "bar": {"kind": "celesta", "mallet": 0.45, "tube": 0.62, "shimmer": 0.55, "decay": 1.35}}],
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
                "name": "organ", "gain": "-4dB", "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "pipe",
                            "pipe": {
                                "kind": "organ", "wind": 0.90,
                                "swell": {"value": 0.0, "mod": [{"src": "auto.sw", "amount": 1.0}]},
                                "tremulant": 0.20, "stops": 0.72, "reed": 0.42, "chiff": 0.48, "drone": 0.42,
                            },
                        }],
                        "amp": "28ms 0 1 350ms",
                    },
                    "fx": ["reverb kind=hall decay=2.8s mix=0.24 predelay=18ms"],
                },
                "auto": {"sw": {"points": pts_list(organ_swell_pts)}},
                "score": t_organ.finish(),
            },
            {"name": "duduk", "gain": "-2dB", "pan": 0.24, "patch": "pipe-duduk", "score": t_duduk.finish()},
            {"name": "bagpipe", "gain": "-6dB", "pan": -0.26, "patch": "pipe-bagpipe", "score": t_bagpipe.finish()},
            # --- NEW z73 SHOWCASE TRACKS (brass, harp, ether, timpani) ---
            {"name": "alphorn", "gain": "-1dB", "pan": -0.32, "patch": "brass-alphorn", "score": t_alphorn.finish()},
            {"name": "celtic_harp", "gain": "-4dB", "pan": 0.40, "patch": "harp-celtic", "score": t_celtic.finish()},
            {"name": "aeolian", "gain": "-7dB", "pan": -0.45, "patch": "harp-aeolian", "score": t_aeolian.finish()},
            {
                "name": "trumpet", "gain": "-1dB", "pan": 0.30,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "brass",
                            "brass": {
                                "kind": "trumpet", "mute": "harmon",
                                "air": {"value": 0.0, "mod": [{"src": "auto.air", "amount": 1.0}]},
                                "lip": 0.62, "plunger": 0.16, "flare": 0.72, "growl": 0.08, "tongue": 0.64,
                            },
                        }],
                        "amp": "12ms 0 1 120ms",
                    },
                    "fx": ["reverb kind=room decay=1.4s mix=0.18 predelay=8ms"],
                },
                "auto": {"air": {"points": pts_list(trp_air_pts)}},
                "score": t_trumpet.finish(),
            },
            {
                "name": "trombone", "gain": "-1dB", "pan": -0.32,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "brass",
                            "brass": {
                                "kind": "trombone", "mute": "plunger",
                                "air": 0.82, "lip": 0.56,
                                "plunger": {"value": 0.0, "mod": [{"src": "auto.plg", "amount": 1.0}]},
                                "flare": 0.80, "growl": 0.24, "tongue": 0.58,
                            },
                        }],
                        "amp": "16ms 0 1 140ms",
                    },
                    "fx": ["reverb kind=room decay=1.3s mix=0.16 predelay=7ms"],
                },
                "auto": {"plg": {"points": pts_list(trb_plg_pts)}},
                "score": t_trombone.finish(),
            },
            {"name": "tuba", "gain": "-2dB", "pan": 0.0, "patch": "brass-tuba", "score": t_tuba.finish()},
            {"name": "surdo", "gain": "-3dB", "pan": -0.20, "patch": "timpani-surdo", "score": t_surdo.finish()},
            {"name": "rototom", "gain": "-5dB", "pan": 0.36, "patch": "timpani-roto", "score": t_roto.finish()},
            {
                "name": "theremin", "gain": "-2dB", "pan": 0.22,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "ether",
                            "ether": {
                                "kind": "theremin", "pressure": 0.82,
                                "vibrato": {"value": 0.0, "mod": [{"src": "auto.vib", "amount": 1.0}]},
                                "vib_hz": 5.6, "formant": 0.60, "warmth": 0.64,
                            },
                        }],
                        "amp": "42ms 0 1 260ms",
                    },
                    "fx": ["reverb kind=hall decay=2.4s mix=0.22 predelay=14ms"],
                },
                "auto": {"vib": {"points": pts_list(th_vib_pts)}},
                "score": t_theremin.finish(),
            },
            {"name": "armonica", "gain": "-4dB", "pan": -0.36, "patch": "ether-armonica", "score": t_armonica.finish()},
            {"name": "trautonium", "gain": "-3dB", "pan": 0.0, "patch": "ether-trautonium", "score": t_traut.finish()},
            {"name": "saw", "gain": "-2dB", "pan": -0.26, "patch": "ether-saw", "score": t_saw.finish()},
            {
                "name": "concert_harp", "gain": "-3dB", "pan": 0.38,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "harp",
                            "harp": {
                                "kind": "concert",
                                "position": {"value": 0.0, "mod": [{"src": "auto.pos", "amount": 1.0}]},
                                "damp": 0.0, "symp": 0.60, "body": 0.78, "flesh": 0.62, "decay": 1.40,
                            },
                        }],
                        "amp": "2ms 0 1 1.6s",
                    },
                    "fx": ["reverb kind=hall decay=2.2s mix=0.20 predelay=12ms"],
                },
                "auto": {"pos": {"points": pts_list(harp_pos_pts)}},
                "score": t_harp.finish(),
            },
            {"name": "airharp", "gain": "-5dB", "pan": -0.44, "patch": "harp-airharp", "score": t_airharp.finish()},
            {
                "name": "horn", "gain": "-1dB", "pan": -0.24,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "brass",
                            "brass": {
                                "kind": "horn", "mute": "open",
                                "air": {"value": 0.0, "mod": [{"src": "auto.air", "amount": 1.0}]},
                                "lip": 0.54, "plunger": 0.0, "flare": 0.78, "growl": 0.0, "tongue": 0.44,
                            },
                        }],
                        "amp": "26ms 0 1 200ms",
                    },
                    "fx": ["reverb kind=hall decay=2.4s mix=0.22 predelay=14ms"],
                },
                "auto": {"air": {"points": pts_list(horn_air_pts)}},
                "score": t_horn.finish(),
            },
            {
                "name": "timpani", "gain": "-1dB", "pan": 0.18,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "timpani",
                            "timpani": {
                                "kind": "dresden",
                                "pedal": {"value": 0.0, "mod": [{"src": "auto.ped", "amount": 1.0}]},
                                "damp": 0.0, "mallet": 0.42, "spot": 0.36, "kettle": 0.86, "decay": 1.30,
                            },
                        }],
                        "amp": "2ms 0 1 1.5s",
                    },
                    "fx": ["reverb kind=hall decay=2.2s mix=0.18 predelay=12ms"],
                },
                "auto": {"ped": {"points": pts_list(timp_ped_pts)}},
                "score": t_timp.finish(),
            },
        ],
        "master": {
            "gain": "+1.5dB",
            "fx": [
                "filter kind=hp cutoff=28Hz",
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
