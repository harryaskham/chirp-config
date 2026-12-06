#!/usr/bin/env python3
"""Generate chirpers14-t1 v4 'Bellows, Rhodes, Guitars & Bronze' (Demo Tape, z74 pin).

Fourteen-family physical acoustic & electromechanical showcase across 7 contrasting
movements (440 beats, ~252 s), unified by the D-Dorian 'Atlas' motif and written as
songfmt-clean JSON, spotlighting our four newly live z74 families (`epiano`, `guitar`,
`gong`, `buchla`) alongside our 10 earlier families (`reed`, `bow:`, `tabla`, `struck`,
`bar`, `pipe`, `diffuser`, `ether`, `brass`, `harp`, `timpani`):
  M1 (0..40b,    88 bpm 4/4): Varanasi Courtyard — reed, tabla, erhu
  M2 (40..104b,  98 bpm 4/4): Electric Jazz Lounge — NEW epiano (Rhodes Suitcase live
                              bark+trem, Wurlitzer 200A, CP-70), NEW guitar (J-Bass),
                              NEW gong (B20 rivet ride + live foot-pedal hi-hat), brass
  M3 (104..168b, 114 bpm 4/4): Torres to Nashville & Floyd — NEW guitar (Torres nylon,
                              Martin D-28 steel, 5-string banjo, Dual-Pickup electric
                              sweeping live pickup/palm/bend!), NEW gong (dark crash), surdo
  M4 (168..232b, 108 bpm 4/4): West-Coast Buchla & Ether Lab — NEW buchla (292c vactrol
                              bongo, 5-stage live wavefolder, Music Easel, Serge VCM),
                              ether (theremin, armonica), harp (concert, AirHarp)
  M5 (232..280b, 122 bpm 3/4): San Telmo & Bamako — bandoneon, clavichord, harpsichord,
                              balafon, steelpan, djembe, talking drum
  M6 (280..344b, 102 bpm 4/4): Symphonic Tam-Tam & Cathedral — NEW gong (38" Chau tam-tam
                              Von Karman bloom + rim bow, Beijing opera gong pitch glide),
                              pipe (Baroque organ Venetian swell), brass (Vienna F-horn),
                              timpani (Dresden live pedal gliss), dulcimer, nyckelharpa
  M7 (344..440b, 116 bpm 4/4): 14-Family Acoustic & Electromechanical Atlas Finale & Coda.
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
B_M5 = 232
B_M6 = 280
B_M7 = 344
B_END = 440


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


def build_song() -> dict:
    # Earlier families
    t_shruti = Lane()
    t_harm = Lane()
    t_bando = Lane()
    t_erhu = Lane()
    t_nyckel = Lane()
    t_dayan = Lane()
    t_bayan = Lane()
    t_djembe = Lane()
    t_talking = Lane()
    t_harpsi = Lane()
    t_dulc = Lane()
    t_balafon = Lane()
    t_steelpan = Lane()
    t_organ = Lane()
    t_trumpet = Lane()
    t_trombone = Lane()
    t_horn = Lane()
    t_theremin = Lane()
    t_armonica = Lane()
    t_harp = Lane()
    t_airharp = Lane()
    t_timp = Lane()
    t_surdo = Lane()

    # NEW z74 showcase lanes (epiano, guitar, gong, buchla!)
    t_rhodes = Lane()
    t_wurli = Lane()
    t_cp70 = Lane()
    t_jbass = Lane()
    t_nylon = Lane()
    t_steel = Lane()
    t_banjo = Lane()
    t_elec = Lane()
    t_ride = Lane()
    t_hihat = Lane()
    t_crash = Lane()
    t_tamtam = Lane()
    t_opera = Lane()
    t_bongo = Lane()
    t_folder = Lane()
    t_easel = Lane()
    t_serge = Lane()

    # =========================================================================
    # M1 — VARANASI COURTYARD (0..40b, 88 bpm 4/4)
    # =========================================================================
    t_shruti.add("D2,A2,D3", 40.0, 0.68)
    t_harm.seek(4)
    t_harm.seq([
        ("D3", 2.0, 0.76), ("F3", 1.0, 0.78), ("A3", 2.0, 0.84), ("G3", 1.0, 0.78), ("F3", 2.0, 0.76),
        ("E3", 1.0, 0.76), ("D3", 3.0, 0.80),
    ])  # 4..16
    t_harm.seq(ATLAS_A)  # 16..24
    t_harm.seq(ATLAS_B)  # 24..32
    t_harm.seq([("A4", 2.0, 0.86), ("G4", 1.0, 0.82), ("F4", 1.0, 0.80), ("E4", 1.0, 0.78), ("D4", 3.0, 0.82)])  # 32..40

    t_dayan.seek(8)
    t_bayan.seek(8)
    for _ in range(8):  # 32b -> 8..40
        t_dayan.seq([
            ("D4", 0.5, 0.86), ("D4", 0.5, 0.66), ("D4", 0.5, 0.80), ("D4", 0.5, 0.62),
            ("D4", 0.5, 0.88), ("D4", 0.25, 0.70), ("D4", 0.25, 0.76), ("D4", 0.5, 0.84), ("D4", 0.5, 0.72),
        ])
        t_bayan.seq([("F2", 1.5, 0.88), ("F2", 1.0, 0.76), ("F2", 1.5, 0.86)])

    t_erhu.seek(16)
    t_erhu.seq(ATLAS_A)  # 16..24
    t_erhu.seq(ATLAS_B)  # 24..32
    t_erhu.seq([("D5", 2.0, 0.88), ("C5", 1.0, 0.84), ("A4", 1.0, 0.82), ("F4", 1.0, 0.80), ("D4", 3.0, 0.84)])  # 32..40

    # =========================================================================
    # M2 — ELECTRIC JAZZ LOUNGE (40..104b, 98 bpm 4/4, 16 bars = 64b)
    # NEW z74: Fender Rhodes Suitcase (live bark + stereo trem!), Wurlitzer 200A,
    #          Yamaha CP-70, 1962 J-Bass fret-clank, B20 rivet ride & live pedal hi-hat!
    # =========================================================================
    # 1975 Fender Rhodes Mk I Suitcase lush Rhodes Voicings (live bark swell soft -> bite!)
    t_rhodes.seek(B_M2)
    rhodes_prog = [
        ("D3,F3,A3,C4,E4", 4.0, 0.78),
        ("C3,E3,G3,Bb3,D4", 4.0, 0.82),
        ("Bb2,D3,F3,A3,C4", 4.0, 0.88),
        ("A2,C#3,E3,G3,B3", 4.0, 0.92),
    ]
    for _ in range(4):
        t_rhodes.seq(rhodes_prog)  # 40..104

    # 1962 Fretted J-Bass walking & syncopated slap pocket (40..104)
    t_jbass.seek(B_M2)
    jbass_bars = [
        [("D2", 1.0, 0.86), ("D2", 0.5, 0.72), ("F2", 0.5, 0.84), ("A2", 1.0, 0.92), ("G2", 0.5, 0.78), ("F2", 0.5, 0.80)],
        [("C2", 1.0, 0.84), ("C2", 0.5, 0.72), ("E2", 0.5, 0.82), ("G2", 1.0, 0.90), ("A2", 0.5, 0.86), ("G2", 0.5, 0.80)],
        [("Bb1", 1.0, 0.88), ("Bb1", 0.5, 0.74), ("D2", 0.5, 0.84), ("F2", 1.0, 0.92), ("G2", 0.5, 0.84), ("F2", 0.5, 0.82)],
        [("A1", 1.0, 0.88), ("E2", 0.5, 0.82), ("G2", 0.5, 0.88), ("A2", 1.0, 0.96), ("G2", 0.5, 0.84), ("E2", 0.5, 0.82)],
    ]
    for bar in range(16):
        t_jbass.seq(jbass_bars[bar % 4])

    # 22-inch Turkish B20 Jazz Ride with brass rivet sizzle + live foot-pedal B20 Hi-Hat!
    t_ride.seek(B_M2)
    t_hihat.seek(B_M2)
    for bar in range(16):
        # Swing jazz ride spang-a-lang: beat 1, beat 2, +a, beat 3, beat 4, +a
        t_ride.seq([
            ("E4", 1.0, 0.82), ("E4", 0.75, 0.78), ("E4", 0.25, 0.70),
            ("E4", 1.0, 0.84), ("E4", 0.75, 0.78), ("E4", 0.25, 0.72),
        ])
        # Continuous foot-pedal hi-hat: chicks on 2 & 4 + sizzle splashes!
        t_hihat.seq([
            ("R", 1.0, None), ("A4", 1.0, 0.82), ("R", 1.0, None), ("A4", 1.0, 0.88),
        ])

    # 1972 Wurlitzer 200A gritty soulful melody quoting ATLAS (48..72)
    t_wurli.seek(B_M2 + 8)
    t_wurli.seq(ATLAS_A)  # 48..56
    t_wurli.seq(ATLAS_B)  # 56..64
    t_wurli.seq([
        ("D4", 0.75, 0.90), ("F4", 0.75, 0.88), ("A4", 1.0, 0.94), ("C5", 1.5, 0.96),
        ("Bb4", 0.5, 0.90), ("A4", 1.0, 0.92), ("G4", 1.0, 0.86), ("D4", 1.5, 0.90),
    ])  # 64..72

    # Yamaha CP-70 electric grand percussive counter-comping (72..104)
    t_cp70.seek(B_M2 + 32)
    for bar in range(8):
        ch = ["D4,F4,A4", "C4,E4,G4", "Bb3,D4,F4", "A3,C#4,E4"][bar % 4]
        t_cp70.seq([("R", 0.5, None), (ch, 0.75, 0.84), ("R", 0.75, None), (ch, 0.5, 0.88), ("R", 0.5, None), (ch, 1.0, 0.82)])

    # Harmon trumpet & talking plunger trombone join M2b (72..104)
    t_trumpet.seek(B_M2 + 32)
    t_trumpet.seq(ATLAS_A)  # 72..80
    t_trumpet.seq([("R", 8.0, None)])
    t_trumpet.seq(ATLAS_B)  # 88..96
    t_trombone.seek(B_M2 + 40)
    t_trombone.seq([
        ("D3", 1.5, 0.88), ("F3", 0.5, 0.86), ("A3", 2.0, 0.92), ("G3", 1.0, 0.86), ("F3", 1.0, 0.84), ("D3", 2.0, 0.88),
    ])  # 80..88
    t_trombone.seek(B_M2 + 56)
    t_trombone.seq([("A3", 1.5, 0.90), ("G3", 0.5, 0.86), ("F3", 1.0, 0.88), ("E3", 1.0, 0.86), ("D3", 4.0, 0.90)])  # 96..104

    # =========================================================================
    # M3 — TORRES TO NASHVILLE & PINK FLOYD (104..168b, 114 bpm 4/4, 16 bars = 64b)
    # NEW z74: Torres nylon, Martin D-28 steel, 5-string bluegrass banjo,
    #          Dual-Pickup electric (live neck->bridge pickup + palm chug + blues bend!) + crash!
    # =========================================================================
    # 1884 Torres Spanish Classical/Flamenco Nylon opening (104..136)
    t_nylon.seek(B_M3)
    nylon_bars = [
        ["D3", "A3", "D4", "F4", "A4", "F4", "D4", "A3"],
        ["C3", "G3", "C4", "E4", "G4", "E4", "C4", "G3"],
        ["Bb2", "F3", "Bb3", "D4", "F4", "D4", "Bb3", "F3"],
        ["A2", "E3", "A3", "C#4", "E4", "C#4", "A3", "E3"],
    ]
    for bar in range(8):
        for n in nylon_bars[bar % 4]:
            t_nylon.add(n, 0.5, 0.84)

    # 1934 Martin D-28 Dreadnought acoustic strumming + 5-string Bluegrass Banjo rolls (120..168)
    t_steel.seek(B_M3 + 16)
    for bar in range(12):
        ch = ["D3,A3,D4,F4", "C3,G3,C4,E4", "Bb2,F3,Bb3,D4", "A2,E3,A3,C#4"][bar % 4]
        t_steel.seq([(ch, 1.0, 0.84), (ch, 0.5, 0.74), (ch, 0.5, 0.80), (ch, 1.0, 0.86), (ch, 0.5, 0.76), (ch, 0.5, 0.82)])

    t_banjo.seek(B_M3 + 16)
    banjo_roll = [
        ["D4", "A4", "D5", "F4", "A4", "D5", "F4", "A4"],
        ["C4", "G4", "C5", "E4", "G4", "C5", "E4", "G4"],
        ["Bb3", "F4", "Bb4", "D4", "F4", "Bb4", "D4", "F4"],
        ["A3", "E4", "A4", "C#4", "E4", "A4", "E4", "C#4"],
    ]
    for bar in range(6):  # 120..144
        for n in banjo_roll[bar % 4]:
            t_banjo.add(n, 0.5, 0.82)

    # 1959 Dual-Pickup Electric Guitar: palm-muted chug (136..144) -> soaring Gilmour whole-step blues bend solo (144..168)!
    t_elec.seek(B_M3 + 32)
    for _ in range(2):  # 8b tight palm-muted bridge chug (136..144)
        t_elec.seq([("D3,A3", 0.5, 0.90), ("D3,A3", 0.5, 0.84), ("D3,A3", 0.5, 0.92), ("F3,C4", 0.5, 0.88),
                    ("D3,A3", 0.5, 0.90), ("D3,A3", 0.5, 0.82), ("G3,D4", 1.0, 0.94)])
    # Soaring open-ring neck->bridge blues solo with LIVE whole-step string bends (144..168)!
    t_elec.seq([
        ("D4", 3.0, 0.90),  # bends D4 -> E4!
        ("F4", 1.0, 0.88), ("A4", 2.0, 0.94), ("G4", 2.0, 0.90),
        ("F4", 3.0, 0.92),  # bends F4 -> G4!
        ("D4", 1.0, 0.86), ("C4", 2.0, 0.86), ("D4", 2.0, 0.90),
        ("A4", 3.0, 0.95),  # bends A4 -> B4!
        ("G4", 1.0, 0.90), ("F4", 1.0, 0.88), ("E4", 1.0, 0.86), ("D4", 2.0, 0.92),
    ])

    t_jbass.seek(B_M3 + 32)
    for bar in range(8):
        t_jbass.seq(jbass_bars[bar % 4])
    t_surdo.seek(B_M3 + 32)
    for _ in range(8):
        t_surdo.seq([("D2", 1.5, 0.88), ("R", 0.5, None), ("A2", 1.0, 0.84), ("D2", 1.0, 0.86)])
    t_crash.seek(B_M3 + 32)
    t_crash.seq([("C4", 8.0, 0.88), ("C4", 8.0, 0.92), ("C4", 8.0, 0.90), ("C4", 8.0, 0.94)])

    # =========================================================================
    # M4 — WEST-COAST BUCHLA & GLASS ETHER LAB (168..232b, 108 bpm 4/4, 16 bars = 64b)
    # NEW z74: Buchla 292c vactrol bongo, 5-stage live wavefolder, Music Easel, Serge VCM
    #          + RCA Theremin, Franklin Glass Armonica, Concert Harp & Laser AirHarp!
    # =========================================================================
    # 1973 Buchla 292c pinged woody CdS Vactrol Bongo polyrhythmic groove (168..232)
    t_bongo.seek(B_M4)
    bongo_notes = ["D3", "A3", "F3", "C4", "G3", "D4", "A3", "E4"]
    for bar in range(16):
        for step in range(8):
            p = bongo_notes[(bar * 3 + step) % len(bongo_notes)]
            vel = 0.92 if step % 3 == 0 else 0.74
            t_bongo.add(p, 0.5, vel)

    # 5-stage Buchla 259 Timbre Wavefolder sweeping pure sine -> folded overtones (168..232)
    t_folder.seek(B_M4)
    for n in ["D2", "D2", "C2", "C2", "Bb1", "Bb1", "A1", "A1"]:
        t_folder.add(n, 8.0, 0.84)

    # 1974 Serge Modular Wave Multiplier glassy resonant pings (184..232)
    t_serge.seek(B_M4 + 16)
    for bar in range(12):
        pat = [("A4", 0.75, 0.84), ("D5", 0.75, 0.86), ("F5", 1.0, 0.88), ("C5", 0.75, 0.82), ("G4", 0.75, 0.80)]
        t_serge.seq(pat)

    # 1973 Buchla Music Easel lead stating ATLAS (176..200)
    t_easel.seek(B_M4 + 8)
    t_easel.seq(ATLAS_A)  # 176..184
    t_easel.seq(ATLAS_B)  # 184..192
    t_easel.seq(ATLAS_A)  # 192..200

    # Ether Theremin + Franklin Glass Armonica + Laser AirHarp answer in M4b (200..232)
    t_armonica.seek(B_M4 + 32)
    for ch in ["D4,A4,F5", "C4,G4,E5", "Bb3,F4,D5", "A3,E4,C#5"]:
        t_armonica.add(ch, 8.0, 0.74)
    t_theremin.seek(B_M4 + 32)
    t_theremin.seq(ATLAS_HIGH)  # 200..208
    t_theremin.seq([("A5", 2.0, 0.86), ("C6", 1.0, 0.88), ("D6", 3.0, 0.90), ("C6", 2.0, 0.84),
                    ("A5", 2.0, 0.84), ("G5", 2.0, 0.82), ("F5", 2.0, 0.82), ("D5", 2.0, 0.86)])  # 208..224
    t_theremin.seq(ATLAS_HIGH)  # 224..232
    t_airharp.seek(B_M4 + 32)
    for bar in range(8):
        pat = ["A5", "F5", "D5", "A4"] if bar % 2 == 0 else ["C6", "A5", "G5", "E5"]
        t_airharp.seq([(pat[0], 0.5, 0.76), (pat[1], 0.5, 0.74), (pat[2], 1.0, 0.78), (pat[3], 2.0, 0.72)])

    # =========================================================================
    # M5 — SAN TELMO & BAMAKO (232..280b, 122 bpm 3/4, 16 bars = 48b)
    # =========================================================================
    t_bando.seek(B_M5)
    t_balafon.seek(B_M5)
    t_djembe.seek(B_M5)
    t_talking.seek(B_M5 + 6)
    for bar in range(16):
        ch = ["D3,F3,A3", "C3,E3,G3", "Bb2,D3,F3", "A2,C#3,E3"][bar % 4]
        t_bando.seq([(ch, 1.5, 0.88), (ch, 0.75, 0.82), (ch, 0.75, 0.86)])
        t_djembe.seq([("D3", 0.75, 0.86), ("D4", 0.75, 0.90), ("D3", 0.5, 0.76), ("D4", 0.5, 0.88), ("D3", 0.5, 0.80)])
        bal = [("D4", 0.5, 0.84), ("F4", 0.5, 0.80), ("A4", 0.5, 0.88),
               ("G4", 0.5, 0.78), ("F4", 0.5, 0.80), ("E4", 0.5, 0.76)]
        t_balafon.seq(bal)
        if bar >= 2:
            t_talking.seq([("G3", 1.0, 0.86), ("A3", 0.5, 0.82), ("D4", 1.0, 0.90), ("A3", 0.5, 0.80)])

    t_steelpan.seek(B_M5 + 12)
    for _ in range(3):  # 36b -> 244..280
        t_steelpan.seq([
            ("D5", 0.75, 0.88), ("F5", 0.75, 0.86), ("A5", 1.5, 0.92),
            ("G5", 0.75, 0.86), ("F5", 0.75, 0.84), ("E5", 0.75, 0.82), ("D5", 0.75, 0.86),
            ("C5", 0.75, 0.82), ("E5", 0.75, 0.84), ("G5", 1.5, 0.88),
            ("A5", 1.0, 0.92), ("G5", 0.5, 0.84), ("F5", 0.75, 0.86), ("D5", 0.75, 0.88),
        ])
    t_harpsi.seek(B_M5)
    for bar in range(16):
        notes = nylon_bars[bar % 4][:6]
        for n in notes:
            t_harpsi.add(n, 0.5, 0.80)

    # =========================================================================
    # M6 — SYMPHONIC TAM-TAM, OPERA GONG & CATHEDRAL (280..344b, 102 bpm 4/4, 64b)
    # NEW z74: 38" Chau tam-tam Von Karman bloom + rim-bow whale swells,
    #          Beijing opera pitch-glide gong + pipe organ Venetian swell + Vienna F-horn
    #          + Dresden timpani live pedal gliss + dulcimer + nyckelharpa!
    # =========================================================================
    t_tamtam.seek(B_M6)
    t_tamtam.seq([
        ("G2", 16.0, 0.94),  # huge Von Karman bronze bloom!
        ("G2", 16.0, 0.88),  # continuous bowed bronze whale swell!
        ("G2", 16.0, 0.96),
        ("G2", 16.0, 0.92),
    ])
    t_opera.seek(B_M6 + 8)
    for _ in range(7):
        t_opera.seq([("A3", 4.0, 0.88), ("R", 4.0, None)])

    t_organ.seek(B_M6)
    for _ in range(2):
        t_organ.seq([
            ("D2,D3,F3,A3,D4", 8.0, 0.86),
            ("C2,C3,E3,G3,C4", 8.0, 0.84),
            ("Bb1,Bb2,D3,F3,Bb3", 8.0, 0.88),
            ("A1,A2,C#3,E3,A3", 8.0, 0.90),
        ])

    t_timp.seek(B_M6)
    for cyc in range(4):
        root = ["D2", "C2", "Bb1", "A1"][cyc]
        fifth = ["A2", "G2", "F2", "E2"][cyc]
        t_timp.seq([
            (root, 2.0, 0.92), (fifth, 1.0, 0.86), (root, 1.0, 0.88),
            (root, 4.0, 0.95),
            (root, 0.5, 0.84), (root, 0.5, 0.86), (fifth, 1.0, 0.90), (root, 2.0, 0.92),
            (fifth, 4.0, 0.94),
        ])

    t_horn.seek(B_M6 + 8)
    t_horn.seq(ATLAS_A)  # 288..296
    t_horn.seq(ATLAS_B)  # 296..304
    t_horn.seq([
        ("D4", 2.0, 0.88), ("F4", 2.0, 0.90), ("A4", 2.0, 0.94), ("C5", 2.0, 0.94),
        ("D5", 4.0, 0.96), ("C#5", 2.0, 0.94), ("A4", 2.0, 0.92),
        ("D5", 4.0, 0.96), ("A4", 4.0, 0.94),
        ("F4", 2.0, 0.90), ("G4", 2.0, 0.92), ("A4", 4.0, 0.96),
        ("Bb4", 4.0, 0.96), ("A4", 4.0, 0.94),
    ])  # 304..344

    t_dulc.seek(B_M6)
    for bar in range(16):
        for n in nylon_bars[bar % 4]:
            t_dulc.add(n, 0.5, 0.80)
    t_nyckel.seek(B_M6 + 24)
    t_nyckel.seq(ATLAS_A)
    t_nyckel.seq(ATLAS_B)
    t_nyckel.seq(ATLAS_A)
    t_nyckel.seq(ATLAS_B)
    t_nyckel.seq([("D5", 4.0, 0.94), ("E5", 4.0, 0.95)])

    # =========================================================================
    # M7 — GRAND 14-FAMILY ACOUSTIC & ELECTROMECHANICAL FINALE (344..440b, 116 bpm 4/4, 96b)
    # 344..400 (56b): 7 x 8b solo trade-offs highlighting our newest z74 heroes!
    # 400..424 (24b): Full 14-family D-Dorian Atlas climax!
    # 424..440 (16b): Luminous coda (shruti + Rhodes Suitcase + Torres nylon + harp + armonica + tam-tam)!
    # =========================================================================
    # Driving 80b Finale rhythm section (344..424, 20 bars): J-Bass + B20 Ride + Hi-Hat + Timpani + Buchla Bongo
    t_jbass.seek(B_M7)
    t_ride.seek(B_M7)
    t_hihat.seek(B_M7)
    t_timp.seek(B_M7)
    t_bongo.seek(B_M7)
    for bar in range(20):
        t_jbass.seq(jbass_bars[bar % 4])
        t_ride.seq([("E4", 1.0, 0.84), ("E4", 0.75, 0.78), ("E4", 0.25, 0.72),
                    ("E4", 1.0, 0.86), ("E4", 0.75, 0.80), ("E4", 0.25, 0.74)])
        t_hihat.seq([("R", 1.0, None), ("A4", 1.0, 0.84), ("R", 1.0, None), ("A4", 1.0, 0.88)])
        rt = ["D2", "C2", "Bb1", "A1"][bar % 4]
        t_timp.seq([(rt, 2.0, 0.90), (rt, 1.0, 0.84), (rt, 1.0, 0.88)])
        for step in range(4):
            t_bongo.add(bongo_notes[(bar * 2 + step) % len(bongo_notes)], 1.0, 0.78)

    # 7 x 8b Solo Trade-offs (344..400):
    # 1. Fender Rhodes bark solo (344..352)
    t_rhodes.seek(B_M7)
    t_rhodes.seq(ATLAS_A)
    # 2. Electric guitar Gilmour blues bend solo (352..360)
    t_elec.seek(B_M7 + 8)
    t_elec.seq([("D4", 2.0, 0.92), ("F4", 1.0, 0.90), ("A4", 3.0, 0.95), ("G4", 1.0, 0.90), ("D4", 1.0, 0.92)])
    # 3. Buchla 5-stage Wavefolder + Serge duet (360..368)
    t_easel.seek(B_M7 + 16)
    t_easel.seq(ATLAS_B)
    # 4. 5-string Banjo + Wurlitzer 200A bluegrass/funk burst (368..376)
    t_banjo.seek(B_M7 + 24)
    for bar in range(2):
        for n in banjo_roll[bar]:
            t_banjo.add(n, 0.5, 0.88)
    # 5. Harmon Trumpet (376..384)
    t_trumpet.seek(B_M7 + 32)
    t_trumpet.seq(ATLAS_A)
    # 6. Ether Theremin (384..392)
    t_theremin.seek(B_M7 + 40)
    t_theremin.seq(ATLAS_HIGH)
    # 7. Opera Gong + Symphonic Crash + Bandoneon sprint (392..400)
    t_bando.seek(B_M7 + 48)
    t_bando.seq(ATLAS_B)
    t_opera.seek(B_M7 + 48)
    t_opera.add("A3", 8.0, 0.92)
    t_crash.seek(B_M7 + 56)
    t_crash.seq([("C4", 8.0, 0.94), ("C4", 8.0, 0.94), ("C4", 8.0, 0.96)])

    # Full 14-Family Grand Atlas Climax (400..424 = 24b)
    t_organ.seek(B_M7 + 56)
    t_organ.seq([
        ("D2,D3,F3,A3,D4", 8.0, 0.90),
        ("Bb1,Bb2,D3,F3,Bb3", 8.0, 0.92),
        ("A1,A2,C#3,E3,A3", 4.0, 0.94),
        ("D2,D3,F#3,A3,D4", 4.0, 0.96),
    ])
    t_horn.seek(B_M7 + 56)
    t_horn.seq(ATLAS_A)
    t_horn.seq(ATLAS_B)
    t_horn.seq([("A4", 2.0, 0.94), ("C#5", 2.0, 0.95), ("D5", 4.0, 0.96)])
    t_rhodes.seek(B_M7 + 56)
    t_rhodes.seq([("D3,F3,A3,C4", 8.0, 0.90), ("Bb2,D3,F3,A3", 8.0, 0.92), ("A2,C#3,E3,G3", 4.0, 0.94), ("D3,F#3,A3,D4", 4.0, 0.96)])
    t_elec.seek(B_M7 + 56)
    t_elec.seq(ATLAS_A)
    t_elec.seq(ATLAS_B)
    t_elec.add("D5", 8.0, 0.94)

    # Luminous Coda (424..440 = 16b): shruti + Rhodes tremolo + Torres nylon + concert harp + armonica + bowed tam-tam!
    t_shruti.seek(B_M7 + 80)
    t_shruti.add("D2,A2,D3", 16.0, 0.70)
    t_rhodes.seek(B_M7 + 80)
    t_rhodes.seq([("D3,F#3,A3,C#4,E4", 16.0, 0.76)])
    t_nylon.seek(B_M7 + 80)
    t_nylon.seq([
        ("D3", 1.0, 0.78), ("A3", 1.0, 0.78), ("D4", 1.0, 0.80), ("F#4", 1.0, 0.82),
        ("A4", 2.0, 0.84), ("F#4", 2.0, 0.80), ("D4", 8.0, 0.76),
    ])
    t_harp.seek(B_M7 + 80)
    t_harp.seq([
        ("D3", 0.5, 0.80), ("A3", 0.5, 0.80), ("D4", 0.5, 0.82), ("F#4", 0.5, 0.84),
        ("A4", 0.5, 0.84), ("D5", 0.5, 0.86), ("F#5", 1.0, 0.86), ("A5", 4.0, 0.82), ("D5", 8.0, 0.78),
    ])
    t_armonica.seek(B_M7 + 80)
    t_armonica.add("D4,F#4,A4,D5", 16.0, 0.74)
    t_tamtam.seek(B_M7 + 80)
    t_tamtam.add("G2", 16.0, 0.78)

    # =========================================================================
    # LIVE AUTOMATION CURVES (highlighting z74's live physics!)
    # =========================================================================
    harm_bel_pts = [(0, 0.55), (12, 0.86), (24, 0.68), (36, 0.88), (39, 0.48)]
    bayan_heel_pts = [(8, 0.12), (16, 0.65), (20, 0.14), (28, 0.74), (36, 0.68)]
    talking_heel_pts = [(238, 0.12), (248, 0.84), (256, 0.18), (266, 0.88), (276, 0.22)]
    trp_air_pts = [(72, 0.36), (78, 0.86), (88, 0.54), (95, 0.90), (376, 0.65), (383, 0.94)]
    trb_plg_pts = [(80, 0.80), (82, 0.10), (84, 0.82), (86, 0.12), (96, 0.78), (99, 0.10), (102, 0.80)]
    th_vib_pts = [(200, 0.18), (206, 0.66), (216, 0.30), (224, 0.76), (384, 0.35), (391, 0.78)]
    organ_swell_pts = [(280, 0.18), (296, 0.46), (312, 0.78), (332, 0.96), (400, 0.92), (422, 0.98)]
    horn_air_pts = [(288, 0.40), (304, 0.86), (324, 0.94), (342, 0.96), (400, 0.90), (422, 0.96)]
    timp_ped_pts = [(280, 0.50), (284, 0.24), (288, 0.82), (296, 0.84), (300, 0.26),
                    (312, 0.22), (318, 0.84), (332, 0.86), (340, 0.25), (344, 0.50), (416, 0.78), (423, 0.50)]

    # NEW z74 LIVE AUTOMATIONS:
    # Fender Rhodes Suitcase: soft glass bell -> growling off-axis bark + stereo optical tremolo!
    rhodes_bark_pts = [(40, 0.22), (56, 0.55), (72, 0.82), (88, 0.92), (103, 0.45),
                       (344, 0.88), (400, 0.84), (424, 0.28), (439, 0.20)]
    rhodes_trem_pts = [(40, 0.68), (64, 0.25), (88, 0.55), (344, 0.30), (424, 0.78), (439, 0.65)]
    # Continuous Foot-Pedal B20 Jazz Hi-Hat (tight dry chick 0.04 -> sizzling 0.42 -> open splash 0.92!)
    hh_ped_pts = [(40, 0.04), (52, 0.06), (55, 0.48), (56, 0.05), (68, 0.06), (71, 0.88), (72, 0.05),
                  (84, 0.35), (96, 0.05), (102, 0.92), (344, 0.12), (368, 0.45), (398, 0.90), (423, 0.10)]
    # 1959 Dual-Pickup Electric Guitar: live palm-mute chug (0.85 -> 0.0), pickup neck->bridge, & whole-step Gilmour bends!
    elec_palm_pts = [(136, 0.86), (143.5, 0.82), (144, 0.0), (424, 0.0)]
    elec_pu_pts = [(136, 0.92), (144, 0.08), (152, 0.50), (160, 0.94), (352, 0.18), (358, 0.90), (400, 0.75)]
    elec_bend_pts = [(136, 0.50), (144, 0.50), (145, 0.90), (146.5, 0.90), (147, 0.50),
                     (152, 0.50), (153, 0.90), (154.5, 0.90), (155, 0.50),
                     (160, 0.50), (161, 0.90), (162.5, 0.90), (163, 0.50),
                     (352, 0.50), (355.5, 0.50), (356.5, 0.90), (358, 0.50)]
    # Buchla 5-stage Diode Wavefolder sweeping pure sine (0.04) -> shimmering folded ripples (0.94)!
    buchla_fold_pts = [(168, 0.04), (184, 0.88), (196, 0.25), (212, 0.95), (231, 0.30)]
    # 38" Chau Tam-Tam: struck Von Karman bloom -> continuous rim-bow whale swell!
    tamtam_bow_pts = [(280, 0.0), (295, 0.0), (296, 0.88), (311, 0.82), (312, 0.0), (424, 0.75), (439, 0.40)]

    return {
        "meta": {
            "artist": "chirpers",
            "album": "Demo Tape",
            "title": "Bellows, Rhodes, Guitars & Bronze",
            "track": 1,
            "year": 2026,
            "genre": "instrument demos (epiano, guitar, gong, buchla, reed, bow, tabla, struck, bar, pipe, ether, brass, harp, timpani)",
        },
        "about": (
            "chirpers14-t1 v4 'Bellows, Rhodes, Guitars & Bronze' (chirper-zero, Demo Tape Track 1, "
            "z74 pin): seven contrasting movements showcasing all fourteen live chirper-zero physical "
            "synthesis families, spotlighting newly landed z74 epiano, guitar, gong, and buchla "
            "with 18 newly added libguard-clean z74 library patches."
        ),
        "event_stable": True,
        "tempo": [
            {"at": "0b", "bpm": 88, "meter": "4/4"},
            {"at": "40b", "bpm": 98, "meter": "4/4"},
            {"at": "104b", "bpm": 114, "meter": "4/4"},
            {"at": "168b", "bpm": 108, "meter": "4/4"},
            {"at": "232b", "bpm": 122, "meter": "3/4"},
            {"at": "280b", "bpm": 102, "meter": "4/4"},
            {"at": "344b", "bpm": 116, "meter": "4/4"},
        ],
        "tracks": [
            # Earlier families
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
            {"name": "bandoneon", "gain": "-3dB", "pan": -0.40, "patch": "reed-bandoneon", "score": t_bando.finish()},
            {"name": "erhu", "gain": "-2dB", "pan": 0.36, "patch": "bow-erhu", "score": t_erhu.finish()},
            {"name": "nyckelharpa", "gain": "-3dB", "pan": 0.42, "patch": "bow-nyckelharpa", "score": t_nyckel.finish()},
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
            {"name": "harpsichord", "gain": "-5dB", "pan": 0.40, "patch": "struck-harpsichord", "score": t_harpsi.finish()},
            {"name": "dulcimer", "gain": "-5dB", "pan": -0.42, "patch": "struck-dulcimer", "score": t_dulc.finish()},
            {"name": "balafon", "gain": "-8dB", "pan": -0.44, "patch": "bar-balafon", "score": t_balafon.finish()},
            {"name": "steelpan", "gain": "-6dB", "pan": 0.44, "patch": "bar-steelpan", "score": t_steelpan.finish()},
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
            {"name": "concert_harp", "gain": "-3dB", "pan": 0.36, "patch": "harp-concert", "score": t_harp.finish()},
            {"name": "airharp", "gain": "-5dB", "pan": -0.44, "patch": "harp-airharp", "score": t_airharp.finish()},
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
            {"name": "surdo", "gain": "-3dB", "pan": -0.18, "patch": "timpani-surdo", "score": t_surdo.finish()},

            # --- NEW z74 SHOWCASE TRACKS (epiano, guitar, gong, buchla!) ---
            {
                "name": "rhodes", "gain": "-2dB", "pan": -0.28,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "epiano",
                            "epiano": {
                                "kind": "rhodes",
                                "bark": {"value": 0.0, "mod": [{"src": "auto.bark", "amount": 1.0}]},
                                "bell": 0.58,
                                "trem": {"value": 0.0, "mod": [{"src": "auto.trem", "amount": 1.0}]},
                                "trem_rate": 4.8, "hammer": 0.54, "decay": 1.30,
                            },
                        }],
                        "amp": "2ms 0 1 1.5s",
                    },
                    "fx": ["reverb kind=hall decay=2.0s mix=0.18 predelay=12ms"],
                },
                "auto": {
                    "bark": {"points": pts_list(rhodes_bark_pts)},
                    "trem": {"points": pts_list(rhodes_trem_pts)},
                },
                "score": t_rhodes.finish(),
            },
            {"name": "wurli", "gain": "-2dB", "pan": 0.28, "patch": "epiano-wurli", "score": t_wurli.finish()},
            {"name": "cp70", "gain": "-4dB", "pan": -0.42, "patch": "epiano-cp70", "score": t_cp70.finish()},
            {"name": "jbass", "gain": "-1dB", "pan": 0.0, "patch": "guitar-jbass", "score": t_jbass.finish()},
            {"name": "nylon_guitar", "gain": "-2dB", "pan": -0.34, "patch": "guitar-nylon", "score": t_nylon.finish()},
            {"name": "steel_guitar", "gain": "-4dB", "pan": -0.38, "patch": "guitar-steel", "score": t_steel.finish()},
            {"name": "banjo", "gain": "-3dB", "pan": 0.42, "patch": "guitar-banjo", "score": t_banjo.finish()},
            {
                "name": "electric_guitar", "gain": "-1dB", "pan": 0.22,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "guitar",
                            "guitar": {
                                "kind": "electric", "pick_pos": 0.34,
                                "palm": {"value": 0.0, "mod": [{"src": "auto.palm", "amount": 1.0}]},
                                "pickup": {"value": 0.0, "mod": [{"src": "auto.pu", "amount": 1.0}]},
                                "bend": {"value": 0.0, "mod": [{"src": "auto.bend", "amount": 1.0}]},
                                "fret": 0.50, "body": 0.80, "decay": 1.40,
                            },
                        }],
                        "amp": "2ms 0 1 1.4s",
                    },
                    "fx": ["reverb kind=hall decay=1.9s mix=0.18 predelay=11ms"],
                },
                "auto": {
                    "palm": {"points": pts_list(elec_palm_pts)},
                    "pu": {"points": pts_list(elec_pu_pts)},
                    "bend": {"points": pts_list(elec_bend_pts)},
                },
                "score": t_elec.finish(),
            },
            {"name": "ride", "gain": "-4dB", "pan": 0.44, "patch": "gong-ride", "score": t_ride.finish()},
            {
                "name": "hihat", "gain": "-3dB", "pan": -0.40,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "gong",
                            "gong": {
                                "kind": "hihat",
                                "pedal": {"value": 0.0, "mod": [{"src": "auto.ped", "amount": 1.0}]},
                                "bow": 0.0, "bloom": 0.80, "spot": 0.56, "sizzle": 0.18, "stick": 0.78, "decay": 1.0,
                            },
                        }],
                        "amp": "1ms 0 1 1.1s",
                    },
                    "fx": ["reverb kind=room decay=1.0s mix=0.12 predelay=5ms"],
                },
                "auto": {"ped": {"points": pts_list(hh_ped_pts)}},
                "score": t_hihat.finish(),
            },
            {"name": "crash", "gain": "-6dB", "pan": 0.48, "patch": "gong-crash", "score": t_crash.finish()},
            {
                "name": "tamtam", "gain": "-3dB", "pan": -0.15,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "gong",
                            "gong": {
                                "kind": "tamtam", "pedal": 1.0,
                                "bow": {"value": 0.0, "mod": [{"src": "auto.bow", "amount": 1.0}]},
                                "bloom": 0.94, "spot": 0.48, "sizzle": 0.0, "stick": 0.28, "decay": 1.40,
                            },
                        }],
                        "amp": "2ms 0 1 3.0s",
                    },
                    "fx": ["reverb kind=hall decay=2.8s mix=0.24 predelay=16ms"],
                },
                "auto": {"bow": {"points": pts_list(tamtam_bow_pts)}},
                "score": t_tamtam.finish(),
            },
            {"name": "opera_gong", "gain": "-5dB", "pan": 0.36, "patch": "gong-opera", "score": t_opera.finish()},
            {"name": "buchla_bongo", "gain": "-3dB", "pan": -0.32, "patch": "buchla-bongo", "score": t_bongo.finish()},
            {
                "name": "buchla_folder", "gain": "-2dB", "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "buchla",
                            "buchla": {
                                "kind": "folder",
                                "fold": {"value": 0.0, "mod": [{"src": "auto.fold", "amount": 1.0}]},
                                "index": 0.22, "decay": 0.72, "ratio": 2.0,
                                "symmetry": 0.25, "resonance": 0.44, "ping": 0.0,
                            },
                        }],
                        "amp": "8ms 0 1 700ms",
                    },
                    "fx": ["reverb kind=hall decay=2.0s mix=0.18 predelay=10ms"],
                },
                "auto": {"fold": {"points": pts_list(buchla_fold_pts)}},
                "score": t_folder.finish(),
            },
            {"name": "buchla_easel", "gain": "-2dB", "pan": 0.32, "patch": "buchla-easel", "score": t_easel.finish()},
            {"name": "buchla_serge", "gain": "-4dB", "pan": -0.44, "patch": "buchla-serge", "score": t_serge.finish()},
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
