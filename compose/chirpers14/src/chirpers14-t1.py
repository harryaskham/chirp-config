#!/usr/bin/env python3
"""Generate chirpers14-t1 v5 'Bellows, Dub Echoes & Silk Strings' (Demo Tape, z75 pin).

Sixteen-family physical acoustic, electromechanical & tape-dub showcase across 7 contrasting
movements (464 beats, ~264 s), unified by the D-Dorian 'Atlas' motif and written as
songfmt-clean JSON, spotlighting our newly live z75 `dub` (RE-201 Space Echo, Binson Echorec,
Fender 6G15 spring tank, King Tubby 24 dB/oct sweeping dub console) and `zither` (Nashville
pedal steel, Chinese Guzheng, Kyoto Koto, spun-aluminum Dobro, Autoharp) alongside all 14
earlier chirper-zero physical families:
  M1 (0..40b,    88 bpm 4/4): Varanasi Courtyard — reed, tabla, erhu
  M2 (40..104b,  96 bpm 4/4): Kingston Space Echo Lounge — Rhodes through RE-201 Space Echo,
                              King Tubby dub Harmon trumpet (live Doppler capstan rate +
                              feedback swells!), Wurlitzer, J-Bass, B20 rivet ride & live
                              foot-pedal hi-hat
  M3 (104..168b, 112 bpm 4/4): Nashville Pedal Steel & Echorec — NEW zither (Emmons pedalsteel
                              live Copedent +2 st bends & volume-pedal swell, spun-aluminum
                              Dobro, Appalachian Autoharp), Martin D-28, 5-string banjo, and
                              Dual-Pickup Electric Guitar soaring through Binson Echorec B2!
  M4 (168..240b, 106 bpm 4/4): Kyoto Silk Strings & West-Coast Buchla — NEW zither (21-string
                              Guzheng sweeping live yaozhi thumb tremolo + weeping pentatonic
                              bends, Kyoto silk-string Koto), Buchla 292c spring-tank bongo,
                              5-stage live wavefolder, Music Easel, Theremin, Armonica
  M5 (240..288b, 122 bpm 3/4): San Telmo & Bamako — bandoneon, harpsichord, balafon, steelpan,
                              djembe, talking drum
  M6 (288..352b, 102 bpm 4/4): Symphonic Tam-Tam, Opera Gong & Cathedral — 38" Chau tam-tam
                              Von Karman bloom + rim bow, Beijing opera gong, Baroque organ
                              Venetian swell, Vienna F-horn, Dresden timpani live pedal gliss
  M7 (352..464b, 116 bpm 4/4): 16-Family Grand Atlas Finale & Coda — 8 solo trade-offs
                              spotlighting Pedal Steel, Guzheng, King Tubby Trumpet, Echorec
                              Guitar, Rhodes Space Echo, Buchla, Banjo, Opera Gong, then full
                              climax & luminous coda (pedal steel + guzheng + Rhodes + tam-tam).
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
    t_timp = Lane()
    t_surdo = Lane()

    # z74 families (many now running through z75 dub units!)
    t_rhodes = Lane()
    t_wurli = Lane()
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

    # NEW z75 Zither showcase lanes!
    t_pedalsteel = Lane()
    t_dobro = Lane()
    t_autoharp = Lane()
    t_guzheng = Lane()
    t_koto = Lane()

    # =========================================================================
    # M1 — VARANASI COURTYARD (0..40b, 88 bpm 4/4)
    # =========================================================================
    t_shruti.add("D2,A2,D3", 40.0, 0.68)
    t_harm.seek(4)
    t_harm.seq([
        ("D3", 2.0, 0.76), ("F3", 1.0, 0.78), ("A3", 2.0, 0.84), ("G3", 1.0, 0.78), ("F3", 2.0, 0.76),
        ("E3", 1.0, 0.76), ("D3", 3.0, 0.80),
    ])
    t_harm.seq(ATLAS_A)
    t_harm.seq(ATLAS_B)
    t_harm.seq([("A4", 2.0, 0.86), ("G4", 1.0, 0.82), ("F4", 1.0, 0.80), ("E4", 1.0, 0.78), ("D4", 3.0, 0.82)])

    t_dayan.seek(8)
    t_bayan.seek(8)
    for _ in range(8):
        t_dayan.seq([
            ("D4", 0.5, 0.86), ("D4", 0.5, 0.66), ("D4", 0.5, 0.80), ("D4", 0.5, 0.62),
            ("D4", 0.5, 0.88), ("D4", 0.25, 0.70), ("D4", 0.25, 0.76), ("D4", 0.5, 0.84), ("D4", 0.5, 0.72),
        ])
        t_bayan.seq([("F2", 1.5, 0.88), ("F2", 1.0, 0.76), ("F2", 1.5, 0.86)])

    t_erhu.seek(16)
    t_erhu.seq(ATLAS_A)
    t_erhu.seq(ATLAS_B)
    t_erhu.seq([("D5", 2.0, 0.88), ("C5", 1.0, 0.84), ("A4", 1.0, 0.82), ("F4", 1.0, 0.80), ("D4", 3.0, 0.84)])

    # =========================================================================
    # M2 — KINGSTON SPACE ECHO LOUNGE (40..104b, 96 bpm 4/4, 64b)
    # NEW z75: Rhodes Suitcase through RE-201 Space Echo (live feedback + mix swells!)
    #          + Harmon Trumpet through King Tubby Dub Delay (live Doppler capstan rate!)
    # =========================================================================
    t_rhodes.seek(B_M2)
    rhodes_dub = [
        ("D3,F3,A3,C4", 1.5, 0.82), ("R", 2.5, None),
        ("C3,E3,G3,Bb3", 1.5, 0.86), ("R", 2.5, None),
        ("Bb2,D3,F3,A3", 1.5, 0.90), ("R", 2.5, None),
        ("A2,C#3,E3,G3", 1.5, 0.92), ("R", 2.5, None),
    ]
    for _ in range(4):
        t_rhodes.seq(rhodes_dub)  # staccato reggae/dub chords leave room for RE-201 tape cascades!

    t_jbass.seek(B_M2)
    jbass_bars = [
        [("D2", 1.0, 0.88), ("D2", 0.5, 0.74), ("F2", 0.5, 0.84), ("A2", 1.0, 0.92), ("G2", 0.5, 0.78), ("F2", 0.5, 0.80)],
        [("C2", 1.0, 0.86), ("C2", 0.5, 0.74), ("E2", 0.5, 0.82), ("G2", 1.0, 0.90), ("A2", 0.5, 0.86), ("G2", 0.5, 0.80)],
        [("Bb1", 1.0, 0.90), ("Bb1", 0.5, 0.76), ("D2", 0.5, 0.84), ("F2", 1.0, 0.92), ("G2", 0.5, 0.84), ("F2", 0.5, 0.82)],
        [("A1", 1.0, 0.90), ("E2", 0.5, 0.82), ("G2", 0.5, 0.88), ("A2", 1.0, 0.96), ("G2", 0.5, 0.84), ("E2", 0.5, 0.82)],
    ]
    for bar in range(16):
        t_jbass.seq(jbass_bars[bar % 4])

    t_ride.seek(B_M2)
    t_hihat.seek(B_M2)
    for bar in range(16):
        t_ride.seq([
            ("E4", 1.0, 0.82), ("E4", 0.75, 0.78), ("E4", 0.25, 0.70),
            ("E4", 1.0, 0.84), ("E4", 0.75, 0.78), ("E4", 0.25, 0.72),
        ])
        t_hihat.seq([("R", 1.0, None), ("A4", 1.0, 0.82), ("R", 1.0, None), ("A4", 1.0, 0.88)])

    t_wurli.seek(B_M2 + 8)
    t_wurli.seq(ATLAS_A)
    t_wurli.seq(ATLAS_B)
    t_wurli.seq([
        ("D4", 0.75, 0.90), ("F4", 0.75, 0.88), ("A4", 1.0, 0.94), ("C5", 1.5, 0.96),
        ("Bb4", 0.5, 0.90), ("A4", 1.0, 0.92), ("G4", 1.0, 0.86), ("D4", 1.5, 0.90),
    ])

    # King Tubby Dub Harmon Trumpet with dramatic space for 24 dB/oct sweeping dub echoes!
    t_trumpet.seek(B_M2 + 32)
    t_trumpet.seq([
        ("D4", 1.0, 0.88), ("F4", 0.5, 0.82), ("A4", 1.5, 0.94), ("R", 5.0, None),
        ("A4", 1.0, 0.88), ("C5", 0.5, 0.84), ("D5", 1.5, 0.96), ("R", 5.0, None),
        ("G4", 1.0, 0.86), ("F4", 1.0, 0.84), ("D4", 2.0, 0.90), ("R", 4.0, None),
        ("A4", 1.5, 0.92), ("G4", 0.5, 0.84), ("D4", 2.0, 0.88), ("R", 4.0, None),
    ])
    t_trombone.seek(B_M2 + 40)
    t_trombone.seq([
        ("D3", 1.5, 0.88), ("F3", 0.5, 0.86), ("A3", 2.0, 0.92), ("R", 12.0, None),
        ("A3", 1.5, 0.90), ("G3", 0.5, 0.86), ("F3", 1.0, 0.88), ("D3", 3.0, 0.90),
    ])

    # =========================================================================
    # M3 — NASHVILLE PEDAL STEEL, DOBRO & PINK FLOYD ECHOREC (104..168b, 112 bpm 4/4, 64b)
    # NEW z75: Emmons 10-string Pedal Steel (live Copedent +2 st bends + volume-pedal swell!),
    #          spun-aluminum Dobro resonator, Appalachian Autoharp, + Electric Guitar through
    #          Binson Echorec B2 4-head spinning magnetic drum!
    # =========================================================================
    # Emmons Nashville Pedal Steel singing weeping Copedent bends (104..140)
    t_pedalsteel.seek(B_M3)
    t_pedalsteel.seq([
        ("D4,F4,A4", 4.0, 0.88),  # swells in + Copedent pedal pulls F4->G4 & A4->B4!
        ("C4,E4,G4", 4.0, 0.86),
        ("Bb3,D4,F4", 4.0, 0.90),
        ("A3,C#4,E4", 4.0, 0.92),
        ("D4", 3.0, 0.90), ("F4", 1.0, 0.86), ("A4", 4.0, 0.94),
        ("G4", 2.0, 0.88), ("F4", 2.0, 0.86), ("D4", 4.0, 0.90),
        ("A4,D5", 4.0, 0.92), ("G4,C5", 4.0, 0.88),
    ])

    # Spun-aluminum Dobro resonator blues licks (104..136)
    t_dobro.seek(B_M3)
    dobro_bars = [
        [("D3", 1.0, 0.84), ("F3", 0.5, 0.80), ("A3", 1.0, 0.88), ("G3", 0.5, 0.80), ("F3", 1.0, 0.82)],
        [("C3", 1.0, 0.82), ("E3", 0.5, 0.78), ("G3", 1.0, 0.86), ("A3", 0.5, 0.84), ("G3", 1.0, 0.80)],
        [("Bb2", 1.0, 0.84), ("D3", 0.5, 0.80), ("F3", 1.0, 0.88), ("G3", 0.5, 0.82), ("F3", 1.0, 0.82)],
        [("A2", 1.0, 0.86), ("C#3", 0.5, 0.82), ("E3", 1.0, 0.90), ("G3", 0.5, 0.86), ("E3", 1.0, 0.84)],
    ]
    for bar in range(8):
        t_dobro.seq(dobro_bars[bar % 4])

    # Appalachian Parlor Autoharp + Martin D-28 + 5-string Banjo (112..144)
    t_autoharp.seek(B_M3 + 8)
    for bar in range(8):
        ch = ["D3,F3,A3,D4", "C3,E3,G3,C4", "Bb2,D3,F3,Bb3", "A2,C#3,E3,A3"][bar % 4]
        t_autoharp.seq([(ch, 2.0, 0.80), (ch, 1.0, 0.74), (ch, 1.0, 0.78)])

    t_steel.seek(B_M3 + 16)
    for bar in range(12):
        ch = ["D3,A3,D4,F4", "C3,G3,C4,E4", "Bb2,F3,Bb3,D4", "A2,E3,A3,C#4"][bar % 4]
        t_steel.seq([(ch, 1.0, 0.82), (ch, 0.5, 0.74), (ch, 0.5, 0.78), (ch, 1.0, 0.84), (ch, 0.5, 0.74), (ch, 0.5, 0.80)])

    banjo_roll = [
        ["D4", "A4", "D5", "F4", "A4", "D5", "F4", "A4"],
        ["C4", "G4", "C5", "E4", "G4", "C5", "E4", "G4"],
        ["Bb3", "F4", "Bb4", "D4", "F4", "Bb4", "D4", "F4"],
        ["A3", "E4", "A4", "C#4", "E4", "A4", "E4", "C#4"],
    ]
    t_banjo.seek(B_M3 + 24)
    for bar in range(4):
        for n in banjo_roll[bar]:
            t_banjo.add(n, 0.5, 0.82)

    # 1959 Dual-Pickup Electric Guitar soaring through Binson Echorec B2 4-head drum (136..168)!
    t_elec.seek(B_M3 + 32)
    t_elec.seq([
        ("D4", 3.0, 0.92), ("F4", 1.0, 0.88), ("A4", 4.0, 0.94),
        ("G4", 2.0, 0.90), ("F4", 2.0, 0.88), ("D4", 4.0, 0.92),
        ("A4", 3.0, 0.95), ("C5", 1.0, 0.90), ("D5", 4.0, 0.96),
        ("C5", 2.0, 0.90), ("A4", 2.0, 0.88), ("D4", 4.0, 0.92),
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
    # M4 — KYOTO SILK STRINGS & WEST-COAST BUCHLA (168..240b, 106 bpm 4/4, 72b)
    # NEW z75: 21-string Chinese Concert Guzheng (live yaozhi thumb tremolo + weeping bends!),
    #          13-string Kyoto Silk Koto, + Buchla 292c Fender 6G15 Spring-Tank Bongo!
    # =========================================================================
    # 21-string Chinese Concert Guzheng: pentatonic glissandi + weeping left-hand bends + yaozhi!
    t_guzheng.seek(B_M4)
    t_guzheng.seq([
        ("D4", 0.5, 0.82), ("E4", 0.5, 0.80), ("G4", 0.5, 0.84), ("A4", 0.5, 0.86),
        ("C5", 0.5, 0.88), ("D5", 1.5, 0.94), ("A4", 2.0, 0.90), ("G4", 2.0, 0.88),
        ("D5", 4.0, 0.94),  # intense yaozhi rapid thumb tremolo!
        ("C5", 2.0, 0.90), ("A4", 2.0, 0.92),  # weeping pentatonic left-hand press bend!
    ])  # 16b (168..184)
    t_guzheng.seq(ATLAS_A)  # 184..192
    t_guzheng.seq(ATLAS_B)  # 192..200
    t_guzheng.seq([("D5", 4.0, 0.92), ("A4", 4.0, 0.88)])  # 200..208

    # 13-string Kyoto Koto crisp ivory-tsume counterpoint (168..216)
    t_koto.seek(B_M4)
    koto_pat = ["D4", "A4", "D5", "G4", "F4", "A4", "C5", "A4"]
    for bar in range(12):
        for step, n in enumerate(koto_pat):
            t_koto.add(n, 0.5, 0.84 if step % 3 == 0 else 0.72)

    # Buchla 292c Fender 6G15 3-Spring Tank Bongo + 5-stage live Wavefolder (176..240)
    t_bongo.seek(B_M4 + 8)
    bongo_notes = ["D3", "A3", "F3", "C4", "G3", "D4", "A3", "E4"]
    for bar in range(16):
        for step in range(8):
            p = bongo_notes[(bar * 3 + step) % len(bongo_notes)]
            t_bongo.add(p, 0.5, 0.90 if step % 3 == 0 else 0.74)

    t_folder.seek(B_M4 + 8)
    for n in ["D2", "D2", "C2", "C2", "Bb1", "Bb1", "A1", "A1"]:
        t_folder.add(n, 8.0, 0.84)

    t_easel.seek(B_M4 + 32)
    t_easel.seq(ATLAS_A)
    t_easel.seq(ATLAS_B)

    t_serge.seek(B_M4 + 40)
    for _ in range(8):
        t_serge.seq([("A4", 0.75, 0.82), ("D5", 0.75, 0.84), ("F5", 1.0, 0.86), ("C5", 0.75, 0.80), ("G4", 0.75, 0.78)])

    t_armonica.seek(B_M4 + 40)
    for ch in ["D4,A4,F5", "C4,G4,E5", "Bb3,F4,D5", "A3,E4,C#5"]:
        t_armonica.add(ch, 8.0, 0.74)
    t_theremin.seek(B_M4 + 48)
    t_theremin.seq(ATLAS_HIGH)
    t_theremin.seq([("A5", 2.0, 0.86), ("C6", 1.0, 0.88), ("D6", 3.0, 0.90), ("C6", 2.0, 0.84),
                    ("A5", 2.0, 0.84), ("G5", 2.0, 0.82), ("F5", 2.0, 0.82), ("D5", 2.0, 0.86)])

    # =========================================================================
    # M5 — SAN TELMO & BAMAKO (240..288b, 122 bpm 3/4, 16 bars = 48b)
    # =========================================================================
    nylon_bars = [
        ["D3", "A3", "D4", "F4", "A4", "F4", "D4", "A3"],
        ["C3", "G3", "C4", "E4", "G4", "E4", "C4", "G3"],
        ["Bb2", "F3", "Bb3", "D4", "F4", "D4", "Bb3", "F3"],
        ["A2", "E3", "A3", "C#4", "E4", "C#4", "A3", "E3"],
    ]
    t_bando.seek(B_M5)
    t_balafon.seek(B_M5)
    t_djembe.seek(B_M5)
    t_talking.seek(B_M5 + 6)
    t_harpsi.seek(B_M5)
    for bar in range(16):
        ch = ["D3,F3,A3", "C3,E3,G3", "Bb2,D3,F3", "A2,C#3,E3"][bar % 4]
        t_bando.seq([(ch, 1.5, 0.88), (ch, 0.75, 0.82), (ch, 0.75, 0.86)])
        t_djembe.seq([("D3", 0.75, 0.86), ("D4", 0.75, 0.90), ("D3", 0.5, 0.76), ("D4", 0.5, 0.88), ("D3", 0.5, 0.80)])
        t_balafon.seq([("D4", 0.5, 0.84), ("F4", 0.5, 0.80), ("A4", 0.5, 0.88),
                       ("G4", 0.5, 0.78), ("F4", 0.5, 0.80), ("E4", 0.5, 0.76)])
        for n in nylon_bars[bar % 4][:6]:
            t_harpsi.add(n, 0.5, 0.80)
        if bar >= 2:
            t_talking.seq([("G3", 1.0, 0.86), ("A3", 0.5, 0.82), ("D4", 1.0, 0.90), ("A3", 0.5, 0.80)])

    t_steelpan.seek(B_M5 + 12)
    for _ in range(3):
        t_steelpan.seq([
            ("D5", 0.75, 0.88), ("F5", 0.75, 0.86), ("A5", 1.5, 0.92),
            ("G5", 0.75, 0.86), ("F5", 0.75, 0.84), ("E5", 0.75, 0.82), ("D5", 0.75, 0.86),
            ("C5", 0.75, 0.82), ("E5", 0.75, 0.84), ("G5", 1.5, 0.88),
            ("A5", 1.0, 0.92), ("G5", 0.5, 0.84), ("F5", 0.75, 0.86), ("D5", 0.75, 0.88),
        ])

    # =========================================================================
    # M6 — SYMPHONIC TAM-TAM, OPERA GONG & CATHEDRAL (288..352b, 102 bpm 4/4, 64b)
    # =========================================================================
    t_tamtam.seek(B_M6)
    t_tamtam.seq([("G2", 16.0, 0.94), ("G2", 16.0, 0.88), ("G2", 16.0, 0.96), ("G2", 16.0, 0.92)])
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
    t_horn.seq(ATLAS_A)
    t_horn.seq(ATLAS_B)
    t_horn.seq([
        ("D4", 2.0, 0.88), ("F4", 2.0, 0.90), ("A4", 2.0, 0.94), ("C5", 2.0, 0.94),
        ("D5", 4.0, 0.96), ("C#5", 2.0, 0.94), ("A4", 2.0, 0.92),
        ("D5", 4.0, 0.96), ("A4", 4.0, 0.94),
        ("F4", 2.0, 0.90), ("G4", 2.0, 0.92), ("A4", 4.0, 0.96),
        ("Bb4", 4.0, 0.96), ("A4", 4.0, 0.94),
    ])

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
    # M7 — 16-FAMILY GRAND ATLAS FINALE & CODA (352..464b, 116 bpm 4/4, 112b)
    # 352..416 (64b): 8 x 8b solo trade-offs spotlighting z75 dub + zither heroes!
    # 416..448 (32b): Full 16-family Grand Atlas Climax!
    # 448..464 (16b): Luminous Coda (pedal steel + guzheng + Rhodes Space Echo + harp + tam-tam)!
    # =========================================================================
    t_jbass.seek(B_M7)
    t_ride.seek(B_M7)
    t_hihat.seek(B_M7)
    t_timp.seek(B_M7)
    t_bongo.seek(B_M7)
    for bar in range(24):  # 352..448
        t_jbass.seq(jbass_bars[bar % 4])
        t_ride.seq([("E4", 1.0, 0.84), ("E4", 0.75, 0.78), ("E4", 0.25, 0.72),
                    ("E4", 1.0, 0.86), ("E4", 0.75, 0.80), ("E4", 0.25, 0.74)])
        t_hihat.seq([("R", 1.0, None), ("A4", 1.0, 0.84), ("R", 1.0, None), ("A4", 1.0, 0.88)])
        rt = ["D2", "C2", "Bb1", "A1"][bar % 4]
        t_timp.seq([(rt, 2.0, 0.90), (rt, 1.0, 0.84), (rt, 1.0, 0.88)])
        for step in range(4):
            t_bongo.add(bongo_notes[(bar * 2 + step) % len(bongo_notes)], 1.0, 0.78)

    # 8 x 8b Solo Trade-offs (352..416):
    # 1. Emmons Pedal Steel solo (352..360)
    t_pedalsteel.seek(B_M7)
    t_pedalsteel.seq([("D4", 2.0, 0.92), ("F4", 2.0, 0.90), ("A4", 2.0, 0.94), ("D5", 2.0, 0.96)])
    # 2. 21-string Concert Guzheng yaozhi burst (360..368)
    t_guzheng.seek(B_M7 + 8)
    t_guzheng.seq(ATLAS_B)
    # 3. King Tubby Dub Harmon Trumpet (368..376)
    t_trumpet.seek(B_M7 + 16)
    t_trumpet.seq([("D4", 1.0, 0.90), ("A4", 1.5, 0.94), ("R", 1.5, None), ("C5", 1.5, 0.94), ("D5", 2.5, 0.96)])
    # 4. Binson Echorec Electric Guitar solo (376..384)
    t_elec.seek(B_M7 + 24)
    t_elec.seq(ATLAS_A)
    # 5. RE-201 Space Echo Rhodes solo (384..392)
    t_rhodes.seek(B_M7 + 32)
    t_rhodes.seq(ATLAS_B)
    # 6. Spun-Aluminum Dobro + Banjo duet (392..400)
    t_dobro.seek(B_M7 + 40)
    t_dobro.seq(dobro_bars[0])
    t_dobro.seq(dobro_bars[3])
    t_banjo.seek(B_M7 + 40)
    for bar in range(2):
        for n in banjo_roll[bar]:
            t_banjo.add(n, 0.5, 0.86)
    # 7. Buchla Easel + Theremin duet (400..408)
    t_easel.seek(B_M7 + 48)
    t_easel.seq(ATLAS_A)
    t_theremin.seek(B_M7 + 48)
    t_theremin.seq(ATLAS_HIGH)
    # 8. Opera Gong + Bandoneon sprint (408..416)
    t_bando.seek(B_M7 + 56)
    t_bando.seq(ATLAS_B)
    t_opera.seek(B_M7 + 56)
    t_opera.add("A3", 8.0, 0.92)

    # Full 16-Family Grand Atlas Climax (416..448 = 32b)
    t_crash.seek(B_M7 + 64)
    t_crash.seq([("C4", 8.0, 0.94), ("C4", 8.0, 0.94), ("C4", 8.0, 0.94), ("C4", 8.0, 0.96)])
    t_organ.seek(B_M7 + 64)
    t_organ.seq([
        ("D2,D3,F3,A3,D4", 8.0, 0.90),
        ("C2,C3,E3,G3,C4", 8.0, 0.90),
        ("Bb1,Bb2,D3,F3,Bb3", 8.0, 0.92),
        ("A1,A2,C#3,E3,A3", 4.0, 0.94),
        ("D2,D3,F#3,A3,D4", 4.0, 0.96),
    ])
    t_horn.seek(B_M7 + 64)
    t_horn.seq(ATLAS_A)
    t_horn.seq(ATLAS_B)
    t_horn.seq(ATLAS_A)
    t_horn.seq([("A4", 2.0, 0.94), ("C#5", 2.0, 0.95), ("D5", 4.0, 0.96)])
    t_rhodes.seek(B_M7 + 64)
    t_rhodes.seq([
        ("D3,F3,A3,C4", 8.0, 0.90), ("C3,E3,G3,Bb3", 8.0, 0.90),
        ("Bb2,D3,F3,A3", 8.0, 0.92), ("A2,C#3,E3,G3", 4.0, 0.94), ("D3,F#3,A3,D4", 4.0, 0.96),
    ])
    t_elec.seek(B_M7 + 64)
    t_elec.seq(ATLAS_A)
    t_elec.seq(ATLAS_B)
    t_elec.seq(ATLAS_A)
    t_elec.add("D5", 8.0, 0.94)

    # Luminous 16b Coda (448..464): shruti + pedal steel + guzheng + Rhodes Space Echo + nylon + harp + tam-tam!
    t_shruti.seek(B_M7 + 96)
    t_shruti.add("D2,A2,D3", 16.0, 0.68)
    t_pedalsteel.seek(B_M7 + 96)
    t_pedalsteel.add("D4,F#4,A4,D5", 16.0, 0.84)
    t_guzheng.seek(B_M7 + 96)
    t_guzheng.seq([("D4", 1.0, 0.80), ("A4", 1.0, 0.82), ("D5", 2.0, 0.86), ("F#5", 4.0, 0.84), ("D5", 8.0, 0.78)])
    t_rhodes.seek(B_M7 + 96)
    t_rhodes.add("D3,F#3,A3,C#4,E4", 16.0, 0.76)
    t_nylon.seek(B_M7 + 96)
    t_nylon.seq([("D3", 1.0, 0.76), ("A3", 1.0, 0.78), ("D4", 2.0, 0.80), ("F#4", 4.0, 0.80), ("D4", 8.0, 0.74)])
    t_harp.seek(B_M7 + 96)
    t_harp.seq([
        ("D3", 0.5, 0.80), ("A3", 0.5, 0.80), ("D4", 0.5, 0.82), ("F#4", 0.5, 0.84),
        ("A4", 0.5, 0.84), ("D5", 0.5, 0.86), ("F#5", 1.0, 0.86), ("A5", 4.0, 0.82), ("D5", 8.0, 0.78),
    ])
    t_tamtam.seek(B_M7 + 96)
    t_tamtam.add("G2", 16.0, 0.78)

    # =========================================================================
    # LIVE AUTOMATION CURVES (showcasing z75's live dub & zither physics!)
    # =========================================================================
    harm_bel_pts = [(0, 0.55), (12, 0.86), (24, 0.68), (36, 0.88), (39, 0.48)]
    bayan_heel_pts = [(8, 0.12), (16, 0.65), (20, 0.14), (28, 0.74), (36, 0.68)]
    talking_heel_pts = [(246, 0.12), (256, 0.84), (264, 0.18), (274, 0.88), (284, 0.22)]
    trb_plg_pts = [(80, 0.80), (82, 0.10), (84, 0.82), (96, 0.78), (99, 0.10), (102, 0.80)]
    th_vib_pts = [(216, 0.18), (222, 0.66), (232, 0.76), (400, 0.35), (407, 0.78)]
    organ_swell_pts = [(288, 0.18), (304, 0.46), (320, 0.78), (340, 0.96), (416, 0.92), (446, 0.98)]
    horn_air_pts = [(296, 0.40), (312, 0.86), (332, 0.94), (350, 0.96), (416, 0.90), (446, 0.96)]
    timp_ped_pts = [(288, 0.50), (292, 0.24), (296, 0.82), (304, 0.84), (308, 0.26),
                    (320, 0.22), (326, 0.84), (340, 0.86), (348, 0.25), (352, 0.50), (440, 0.78), (447, 0.50)]
    hh_ped_pts = [(40, 0.04), (55, 0.48), (56, 0.05), (71, 0.88), (72, 0.05),
                  (84, 0.35), (102, 0.92), (352, 0.12), (384, 0.45), (414, 0.90), (447, 0.10)]
    buchla_fold_pts = [(176, 0.04), (192, 0.88), (204, 0.25), (220, 0.95), (239, 0.30)]
    tamtam_bow_pts = [(288, 0.0), (303, 0.0), (304, 0.88), (319, 0.82), (320, 0.0), (448, 0.75), (463, 0.40)]

    # NEW z75 LIVE AUTOMATIONS:
    # 1. Emmons Nashville Pedal Steel: live Copedent +2.0 st pedal bends & lush volume-pedal swells!
    ps_bend_pts = [(104, 0.0), (105.5, 2.0), (107.5, 2.0), (108, 0.0),
                   (112, 0.0), (113.5, 2.0), (115.5, 0.0),
                   (120, 0.0), (121.5, 1.5), (123, 0.0), (124, 0.0), (125.5, 2.0), (127.5, 0.0),
                   (352, 0.0), (354.5, 2.0), (357.5, 2.0), (359, 0.0),
                   (448, 0.0), (452, 2.0), (456, 0.0)]
    ps_swell_pts = [(104, 0.15), (106, 0.96), (108, 0.25), (110, 0.94),
                    (112, 0.20), (114, 0.98), (116, 0.30), (119, 0.95),
                    (120, 0.45), (128, 0.95), (138, 0.88),
                    (352, 0.35), (355, 0.98), (448, 0.18), (454, 0.92), (463, 0.55)]
    # 2. Chinese 21-string Concert Guzheng: weeping pentatonic left-hand press bends + yaozhi tremolo!
    gz_bend_pts = [(168, 0.0), (174, 0.0), (175, 1.8), (176, 0.0),
                   (181, 0.0), (182.5, 2.2), (183.5, 0.0),
                   (200, 0.0), (202, 2.0), (204, 0.0), (360, 0.0), (363, 1.8), (365, 0.0)]
    gz_trem_pts = [(168, 0.0), (175.5, 0.0), (176, 0.92), (179.8, 0.92), (180, 0.10),
                   (192, 0.55), (199, 0.15), (360, 0.78), (367, 0.20), (448, 0.35)]
    # 3. King Tubby Dub Harmon Trumpet: live capstan Doppler pitch warps (delta around 1.0) + dub swells!
    tubby_rate_pts = [(72, 0.0), (77, 0.0), (78.5, -0.28), (80, 0.0),
                      (85, 0.0), (86.5, 0.28), (88, 0.0),
                      (96, 0.0), (100, -0.22), (103, 0.0),
                      (368, 0.0), (373, -0.18), (375, 0.0)]
    tubby_fb_pts = [(72, 0.66), (78, 0.94), (80, 0.62), (86, 0.96), (88, 0.65),
                    (98, 0.98), (103, 0.58), (368, 0.76), (374, 0.95), (376, 0.60)]
    # 4. RE-201 Space Echo Rhodes live feedback swell!
    rhodes_fb_pts = [(40, 0.52), (56, 0.82), (72, 0.64), (92, 0.92), (103, 0.50),
                     (384, 0.86), (416, 0.55), (448, 0.72)]

    return {
        "meta": {
            "artist": "chirpers",
            "album": "Demo Tape",
            "title": "Bellows, Dub Echoes & Silk Strings",
            "track": 1,
            "year": 2026,
            "genre": "instrument demos (dub, zither, epiano, guitar, gong, buchla, reed, bow, tabla, struck, bar, pipe, ether, brass, harp, timpani)",
        },
        "about": (
            "chirpers14-t1 v5 'Bellows, Dub Echoes & Silk Strings' (chirper-zero, Demo Tape Track 1, "
            "z75 pin): seven contrasting movements showcasing sixteen live chirper-zero physical "
            "synthesis & analog-tape families, spotlighting newly landed z75 dub (RE-201 Space Echo, "
            "Binson Echorec, Fender 6G15 spring tank, King Tubby 24 dB/oct sweeping dub console) and "
            "zither (Emmons pedal steel, 21-string Guzheng, Kyoto Koto, spun-aluminum Dobro, Autoharp) "
            "with 9 newly added libguard-clean z75 library patches."
        ),
        "event_stable": True,
        "tempo": [
            {"at": "0b", "bpm": 88, "meter": "4/4"},
            {"at": "40b", "bpm": 96, "meter": "4/4"},
            {"at": "104b", "bpm": 112, "meter": "4/4"},
            {"at": "168b", "bpm": 106, "meter": "4/4"},
            {"at": "240b", "bpm": 122, "meter": "3/4"},
            {"at": "288b", "bpm": 102, "meter": "4/4"},
            {"at": "352b", "bpm": 116, "meter": "4/4"},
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
            # NEW z75: Harmon Trumpet through King Tubby Dub Console with live Doppler rate & feedback!
            {
                "name": "tubby_trumpet", "gain": "-1dB", "pan": 0.30,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "brass",
                            "brass": {
                                "kind": "trumpet", "mute": "harmon",
                                "air": 0.78, "lip": 0.62, "plunger": 0.14, "flare": 0.72, "growl": 0.08, "tongue": 0.64,
                            },
                        }],
                        "amp": "12ms 0 1 130ms",
                    },
                    "fx": [{
                        "type": "dub", "kind": "tubby", "time": "312ms", "heads": 5,
                        "feedback": {"value": 0.0, "mod": [{"src": "auto.fb", "amount": 1.0}]},
                        "rate": {"value": 1.0, "mod": [{"src": "auto.rt", "amount": 1.0}]},
                        "spring": 0.42, "wow": 0.30, "tone": 0.68, "drive": 0.52, "mix": 0.48,
                    }],
                },
                "auto": {
                    "rt": {"points": pts_list(tubby_rate_pts)},
                    "fb": {"points": pts_list(tubby_fb_pts)},
                },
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

            # NEW z75: Rhodes Suitcase through RE-201 Space Echo with live feedback swells!
            {
                "name": "space_rhodes", "gain": "-2dB", "pan": -0.28,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "epiano",
                            "epiano": {
                                "kind": "rhodes", "bark": 0.66, "bell": 0.58,
                                "trem": 0.38, "trem_rate": 4.6, "hammer": 0.54, "decay": 1.25,
                            },
                        }],
                        "amp": "2ms 0 1 1.4s",
                    },
                    "fx": [{
                        "type": "dub", "kind": "space", "time": "312ms", "heads": 7,
                        "feedback": {"value": 0.0, "mod": [{"src": "auto.fb", "amount": 1.0}]},
                        "rate": 1.0, "spring": 0.36, "wow": 0.34, "tone": 0.52, "drive": 0.48, "mix": 0.44,
                    }],
                },
                "auto": {"fb": {"points": pts_list(rhodes_fb_pts)}},
                "score": t_rhodes.finish(),
            },
            {"name": "wurli", "gain": "-2dB", "pan": 0.28, "patch": "epiano-wurli", "score": t_wurli.finish()},
            {"name": "jbass", "gain": "-1dB", "pan": 0.0, "patch": "guitar-jbass", "score": t_jbass.finish()},
            {"name": "nylon_guitar", "gain": "-3dB", "pan": -0.34, "patch": "guitar-nylon", "score": t_nylon.finish()},
            {"name": "steel_guitar", "gain": "-4dB", "pan": -0.38, "patch": "guitar-steel", "score": t_steel.finish()},
            {"name": "banjo", "gain": "-3dB", "pan": 0.42, "patch": "guitar-banjo", "score": t_banjo.finish()},
            # NEW z75: Dual-Pickup Electric Guitar through Binson Echorec B2 4-head drum!
            {"name": "echorec_guitar", "gain": "-1dB", "pan": 0.22, "patch": "dub-echorec-guitar", "score": t_elec.finish()},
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
            # NEW z75: Buchla 292c Bongo splashing through Fender 6G15 3-Spring Tank!
            {"name": "spring_bongo", "gain": "-3dB", "pan": -0.32, "patch": "dub-spring-bongo", "score": t_bongo.finish()},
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

            # --- NEW z75 ZITHER SHOWCASE TRACKS! ---
            {
                "name": "pedalsteel", "gain": "-1dB", "pan": -0.18,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "zither",
                            "zither": {
                                "kind": "pedalsteel",
                                "bend": {"value": 0.0, "mod": [{"src": "auto.bend", "amount": 1.0}]},
                                "swell": {"value": 0.0, "mod": [{"src": "auto.sw", "amount": 1.0}]},
                                "trem": 0.0, "pick": 0.36, "body": 0.78, "bright": 0.56, "decay": 1.65,
                            },
                        }],
                        "amp": "18ms 0 1 1.7s",
                    },
                    "fx": ["dub kind=spring time=160ms heads=1 feedback=0.22 spring=0.72 wow=0.10 tone=0.58 drive=0.22 mix=0.34"],
                },
                "auto": {
                    "bend": {"points": pts_list(ps_bend_pts)},
                    "sw": {"points": pts_list(ps_swell_pts)},
                },
                "score": t_pedalsteel.finish(),
            },
            {"name": "dobro", "gain": "-2dB", "pan": 0.34, "patch": "zither-dobro", "score": t_dobro.finish()},
            {"name": "autoharp", "gain": "-5dB", "pan": -0.46, "patch": "zither-autoharp", "score": t_autoharp.finish()},
            {
                "name": "guzheng", "gain": "-1dB", "pan": 0.24,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "zither",
                            "zither": {
                                "kind": "guzheng",
                                "bend": {"value": 0.0, "mod": [{"src": "auto.bend", "amount": 1.0}]},
                                "swell": 1.0,
                                "trem": {"value": 0.0, "mod": [{"src": "auto.trem", "amount": 1.0}]},
                                "pick": 0.68, "body": 0.82, "bright": 0.68, "decay": 1.40,
                            },
                        }],
                        "amp": "2ms 0 1 1.6s",
                    },
                    "fx": ["reverb kind=hall decay=2.2s mix=0.20 predelay=14ms"],
                },
                "auto": {
                    "bend": {"points": pts_list(gz_bend_pts)},
                    "trem": {"points": pts_list(gz_trem_pts)},
                },
                "score": t_guzheng.finish(),
            },
            {"name": "koto", "gain": "-3dB", "pan": -0.36, "patch": "zither-koto", "score": t_koto.finish()},
        ],
        "master": {
            "gain": "-1.5dB",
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
