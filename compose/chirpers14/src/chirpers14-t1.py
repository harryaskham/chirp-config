#!/usr/bin/env python3
"""Generate chirpers14-t1 v13 'Speak-&-Spell Formants, Battle Scratches, Simmons Toms & Binaural Headspace' (z83 pin 818eadf0).

Showcase of ALL FOUR newly live z83 engines — phoneme (all 5 classic vocal-tract & chip speech
synthesizers), scratch (all 5 physical vinyl turntable & battle-mixer grooves), edrum (all 5
1970s-1980s analog electronic drums & Buchla LPG percussion), and binaural (all 5 3D HRTF
Woodworth/pinna spatializer profiles) — across 7 contrasting rondo movements (464 beats,
~273 s), unified by the D-Dorian 'Atlas' motif and written as songfmt-clean JSON:

  M1 (0..32b,    88 bpm 4/4): Hushed Klatt Cathedral, Dusty Rhodes Vinyl & Binaural Overhead Dawn
  M2 (32..96b,   96 bpm 4/4): 1983 Battle-Record Funk — 'Ahh/Fresh', Talkbox & Simmons SDS-V
  M3 (96..160b, 112 bpm 4/4): Kraftwerk Votrax, Speak-&-Spell Glitch, Synare UFOs & 3D Orbit
  M4 (160..232b,106 bpm 4/4): Cosmic Dub Siren Spin-Stop, Robot Vocoder Choir & Headphone HRTF
  M5 (232..280b,122 bpm 3/4): Dusty Rhodes Backspin, Klatt Vocal & Buchla LPG Bongo 3/4 Waltz
  M6 (280..336b, 96 bpm 4/4): Whisper-Hushed Klatt Choir, Vinyl Crackle & Binaural Overhead Bridge
  M7 (336..464b, 96->112->88): Faithful M2 Funk Return (336..384), Grand All-4 z83 Climax
                              (384..432), and Faithful Hushed M1 Dawn Coda (432..464)
"""

from __future__ import annotations

import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = ROOT / "songs" / "chirpers14-t1.yaml"

# Exact arithmetic form (beats)
B_M1 = 0
B_M2 = 32
B_M3 = 96
B_M4 = 160
B_M5 = 232
B_M6 = 280
B_M7_RET = 336
B_M7_CLX = 384
B_M7_CODA = 432
B_END = 464


class Lane:
    """Exact-beat score builder (notes, chords, rests, dynamics)."""

    def __init__(self) -> None:
        self.toks: list[str] = []
        self.beat: float = 0.0

    def _fmt(self, b: float) -> str:
        s = f"{b:.4f}".rstrip("0").rstrip(".")
        return s or "0"

    def rest(self, dur: float) -> None:
        if dur > 1e-6:
            self.toks.append(f"R/{self._fmt(dur)}b")
            self.beat += dur

    def seek(self, target: float) -> None:
        d = target - self.beat
        if d < -1e-5:
            raise ValueError(f"Lane backward seek: {self.beat:.4f} -> {target:.4f}")
        self.rest(d)

    def add(self, pitch: str, dur: float, vel: float | None = None) -> None:
        if pitch in ("_", "R"):
            self.rest(dur)
            return
        d = self._fmt(dur)
        if vel is not None:
            self.toks.append(f"{pitch}/{d}b@{vel:.2f}")
        else:
            self.toks.append(f"{pitch}/{d}b")
        self.beat += dur

    def seq(self, items: list[tuple[str, float, float | None]]) -> None:
        for p, d, v in items:
            self.add(p, d, v)

    def finish(self, end: float = B_END) -> str:
        self.seek(end)
        return " ".join(self.toks)


def pts_list(pts: list[tuple[float, float]]) -> list[list[object]]:
    return [[f"{b:g}b", round(float(v), 3)] for b, v in pts]


ATLAS_A: list[tuple[str, float, float]] = [
    ("D4", 1.5, 0.84), ("F4", 0.5, 0.78), ("A4", 1.5, 0.90), ("G4", 0.5, 0.80),
    ("E4", 1.0, 0.82), ("F4", 0.5, 0.76), ("D4", 1.5, 0.78), ("C4", 1.0, 0.74),
]
ATLAS_B: list[tuple[str, float, float]] = [
    ("A4", 1.0, 0.88), ("C5", 1.0, 0.92), ("B4", 0.5, 0.82), ("A4", 1.5, 0.86),
    ("G4", 1.0, 0.82), ("F4", 0.5, 0.78), ("E4", 1.0, 0.80), ("D4", 1.5, 0.84),
]
ATLAS_HIGH: list[tuple[str, float, float]] = [
    ("D5", 1.5, 0.90), ("C5", 0.5, 0.82), ("A4", 1.0, 0.86), ("G4", 1.0, 0.82),
    ("F4", 1.0, 0.80), ("A4", 1.0, 0.88), ("E4", 1.0, 0.78), ("D4", 1.0, 0.82),
]
ATLAS_WALTZ: list[tuple[str, float, float]] = [
    ("D4", 1.5, 0.84), ("F4", 0.75, 0.78), ("A4", 0.75, 0.88),
    ("G4", 1.5, 0.82), ("E4", 1.5, 0.78),
    ("A4", 1.5, 0.88), ("C5", 0.75, 0.90), ("B4", 0.75, 0.84),
    ("A4", 2.0, 0.86), ("D4", 1.0, 0.76),
]

CHORDS_4 = [
    "D3,F3,A3,C4", "C3,E3,G3,B3", "B2,D3,F3,A3", "A2,C3,E3,G3",
    "G2,B2,D3,F3", "A2,C3,E3,A3", "C3,E3,G3,A3", "D3,F3,A3,D4",
]
BASS_ROOTS = ["D2", "C2", "B1", "A1", "G1", "A1", "C2", "D2"]


def write_dawn_coda(
    start: int,
    t_ph_klatt: Lane,
    t_sc_rhodes: Lane,
    t_ed_lpg: Lane,
) -> None:
    """Faithful 8-bar (32-beat) hushed Klatt + dusty Rhodes vinyl + LPG bongo dawn/coda."""
    t_ph_klatt.seek(start)
    for ch, d in [("D4,A4", 8.0), ("C4,G4", 8.0), ("B3,F4", 8.0), ("D4,A4", 8.0)]:
        t_ph_klatt.add(ch, d, 0.44)

    for b_off, p in [(0, "D3"), (8, "C3"), (16, "B2"), (24, "D3")]:
        t_sc_rhodes.seek(start + b_off)
        t_sc_rhodes.add(p, 6.0, 0.48)

    for b_off, p in [(2, "D4"), (6, "A3"), (10, "F3"), (14, "G3"), (18, "A3"), (22, "F3"), (26, "D3")]:
        t_ed_lpg.seek(start + b_off)
        t_ed_lpg.add(p, 1.5, 0.46)


def write_m2_groove(
    start: int,
    bars: int,
    t_bass: Lane,
    t_sc_fresh: Lane,
    t_sc_horn: Lane,
    t_ed_simmons: Lane,
    t_ed_syndrum: Lane,
    t_kick: Lane,
    t_snare: Lane,
    t_ph_talkbox: Lane,
    t_ph_tms: Lane,
) -> None:
    """Faithful 1983 Turntablist Funk + Talkbox + Simmons SDS-V section (M2 & M7 return)."""
    for bar in range(bars):
        b0 = start + bar * 4
        r = BASS_ROOTS[bar % len(BASS_ROOTS)]

        t_bass.seek(b0)
        t_bass.seq([
            (r, 0.75, 0.90), ("R", 0.25, None), (r, 0.5, 0.80), ("A2" if bar % 2 == 0 else "G2", 0.5, 0.84),
            ("R", 0.5, None), (r, 0.75, 0.86), ("C3" if bar % 4 == 3 else "F2", 0.75, 0.82),
        ])

        # scratch:fresh baby/chirp battle-record scrubbing on beats 1 & 3
        t_sc_fresh.seek(b0)
        t_sc_fresh.add("D3" if bar % 2 == 0 else "A2", 1.5, 0.84)
        t_sc_fresh.rest(0.5)
        t_sc_fresh.add("F3" if bar % 2 == 0 else "C3", 1.5, 0.82)

        # scratch:horn crab-cut brass stabs on offbeats
        t_sc_horn.seek(b0 + 1.5)
        t_sc_horn.add("D3", 0.5, 0.86)
        if bar % 2 == 1:
            t_sc_horn.seek(b0 + 3.25)
            t_sc_horn.add("A2", 0.75, 0.84)

        # edrum:simmons SDS-V hexagonal electronic tom fills
        t_ed_simmons.seek(b0 + 1.0)
        t_ed_simmons.add("D3" if bar % 2 == 0 else "A2", 0.5, 0.84)
        t_ed_simmons.seek(b0 + 2.5)
        t_ed_simmons.add("G2" if bar % 2 == 0 else "F2", 0.5, 0.80)
        if bar % 4 == 3:
            t_ed_simmons.seek(b0 + 3.0)
            t_ed_simmons.seq([("A3", 0.25, 0.86), ("F3", 0.25, 0.84), ("D3", 0.25, 0.86), ("A2", 0.25, 0.88)])

        # edrum:syndrum rubbery disco tom accents
        if bar % 2 == 0:
            t_ed_syndrum.seek(b0 + 3.5)
            t_ed_syndrum.add("D3", 0.5, 0.80)

        t_kick.seek(b0)
        t_kick.seq([("C2", 0.5, 0.94), ("R", 1.0, None), ("C2", 0.5, 0.86), ("R", 0.5, None), ("C2", 0.5, 0.90), ("R", 1.0, None)])
        t_snare.seek(b0)
        t_snare.seq([("R", 1.0, None), ("D3", 0.5, 0.86), ("R", 1.5, None), ("D3", 0.5, 0.88), ("R", 0.5, None)])

    t_ph_talkbox.seek(start + 8)
    t_ph_talkbox.seq(ATLAS_A)
    t_ph_tms.seek(start + 24)
    t_ph_tms.seq(ATLAS_B)
    if bars >= 12:
        t_ph_talkbox.seek(start + 36)
        t_ph_talkbox.seq(ATLAS_A)
    if bars >= 16:
        t_ph_tms.seek(start + 52)
        t_ph_tms.seq(ATLAS_HIGH)


def write_m3_electro(
    start: int,
    bars: int,
    t_bass: Lane,
    t_sc_break: Lane,
    t_ed_synare: Lane,
    t_ed_metal: Lane,
    t_kick: Lane,
    t_snare: Lane,
    t_ph_votrax: Lane,
    t_ph_tms: Lane,
) -> None:
    """Kraftwerk Votrax + Speak-&-Spell + Synare UFOs + Flare Break + Orbit3D (M3 & M7 climax)."""
    for bar in range(bars):
        b0 = start + bar * 4
        r = BASS_ROOTS[bar % len(BASS_ROOTS)]

        t_bass.seek(b0)
        for s in range(4):
            t_bass.add(r, 0.5, 0.90 if s % 2 == 0 else 0.78)
            t_bass.rest(0.5)

        # scratch:break funky drum-break flare scratches
        t_sc_break.seek(b0)
        t_sc_break.add("D3", 2.0, 0.82)
        t_sc_break.add("A2", 2.0, 0.78)

        # edrum:synare 1978 UFO laser wobble space drum
        if bar % 2 == 0:
            t_ed_synare.seek(b0 + 0.5)
            t_ed_synare.add("A3" if bar % 4 == 0 else "G3", 1.0, 0.86)
        else:
            t_ed_synare.seek(b0 + 2.5)
            t_ed_synare.add("D4", 1.0, 0.84)

        # edrum:metalperc 6-osc metallic electronic cowbell/clang syncopation
        t_ed_metal.seek(b0)
        t_ed_metal.seq([("A4", 0.25, 0.76), ("R", 0.5, None), ("D5", 0.25, 0.72), ("R", 0.5, None), ("A4", 0.25, 0.78), ("R", 0.75, None), ("C5", 0.25, 0.74), ("R", 1.25, None)])

        t_kick.seek(b0)
        t_kick.seq([("C2", 0.5, 0.96), ("R", 0.5, None), ("C2", 0.5, 0.84), ("R", 1.0, None), ("C2", 0.5, 0.92), ("R", 1.0, None)])
        t_snare.seek(b0)
        t_snare.seq([("R", 1.0, None), ("D3", 0.5, 0.90), ("R", 1.5, None), ("D3", 0.5, 0.92), ("R", 0.5, None)])

    t_ph_votrax.seek(start + 4)
    t_ph_votrax.seq(ATLAS_A)
    t_ph_tms.seek(start + 12)
    t_ph_tms.seq(ATLAS_B)
    t_ph_votrax.seek(start + 24)
    t_ph_votrax.seq(ATLAS_HIGH)
    t_ph_tms.seek(start + 32)
    t_ph_tms.seq(ATLAS_A)
    if bars >= 16:
        t_ph_votrax.seek(start + 44)
        t_ph_votrax.seq(ATLAS_B)
        t_ph_tms.seek(start + 52)
        t_ph_tms.seq(ATLAS_HIGH)


def build_song() -> dict:
    # 1. phoneme (5 modes via library patches + live binaural HRTF!)
    t_ph_klatt = Lane()
    t_ph_talkbox = Lane()
    t_ph_tms = Lane()
    t_ph_votrax = Lane()
    t_ph_robot = Lane()

    # 2. scratch (5 modes via library patches + live platter/fader automation!)
    t_sc_rhodes = Lane()
    t_sc_fresh = Lane()
    t_sc_horn = Lane()
    t_sc_break = Lane()
    t_sc_siren = Lane()

    # 3. edrum (5 modes inline + live sweep/snap/tone automation!)
    t_ed_simmons = Lane()
    t_ed_synare = Lane()
    t_ed_syndrum = Lane()
    t_ed_lpg = Lane()
    t_ed_metal = Lane()

    # 4. Clean warm analog bass & drum anchor (3 tracks)
    t_bass = Lane()
    t_kick = Lane()
    t_snare = Lane()

    # =========================================================================
    # M1 (0..32b @ 88): Hushed Klatt Cathedral, Dusty Rhodes Vinyl & Overhead Dawn
    # =========================================================================
    write_dawn_coda(B_M1, t_ph_klatt, t_sc_rhodes, t_ed_lpg)

    # =========================================================================
    # M2 (32..96b @ 96): 1983 Battle-Record Funk, Talkbox & Simmons SDS-V
    # =========================================================================
    write_m2_groove(
        B_M2, 16,
        t_bass, t_sc_fresh, t_sc_horn, t_ed_simmons, t_ed_syndrum,
        t_kick, t_snare, t_ph_talkbox, t_ph_tms,
    )

    # =========================================================================
    # M3 (96..160b @ 112): Kraftwerk Votrax, Speak-&-Spell, Synare & 3D Orbit
    # =========================================================================
    write_m3_electro(
        B_M3, 16,
        t_bass, t_sc_break, t_ed_synare, t_ed_metal,
        t_kick, t_snare, t_ph_votrax, t_ph_tms,
    )

    # =========================================================================
    # M4 (160..232b @ 106): Cosmic Dub Siren Spin-Stop, Robot Choir & Headphone HRTF
    # =========================================================================
    for bar in range(18):
        b0 = B_M4 + bar * 4
        r = BASS_ROOTS[bar % len(BASS_ROOTS)]
        ch = CHORDS_4[bar % len(CHORDS_4)]

        t_bass.seek(b0)
        t_bass.add(r, 2.0, 0.88)
        t_bass.rest(0.5)
        t_bass.add(r, 1.5, 0.82)

        # phoneme:robot poly-carrier vocoder chords sweeping around the head in binaural:headphone!
        if bar % 2 == 0:
            t_ph_robot.seek(b0)
            t_ph_robot.add(ch, 6.0, 0.76)

        # scratch:siren SL-1200 motor-off dub spin-stop every 2 bars!
        if bar % 2 == 1:
            t_sc_siren.seek(b0 + 0.5)
            t_sc_siren.add("D3" if bar % 4 == 1 else "A2", 2.5, 0.84)

        # edrum:lpgbongo & syndrum dub poly-percussion
        t_ed_lpg.seek(b0 + 0.5)
        t_ed_lpg.seq([("A3", 0.5, 0.78), ("R", 0.5, None), ("F3", 0.5, 0.74), ("D3", 0.5, 0.80)])
        if bar % 3 == 2:
            t_ed_syndrum.seek(b0 + 2.0)
            t_ed_syndrum.add("G2", 0.75, 0.84)

        t_kick.seek(b0)
        t_kick.seq([("C2", 0.5, 0.88), ("R", 1.5, None), ("C2", 0.5, 0.90), ("R", 1.5, None)])
        t_snare.seek(b0)
        t_snare.seq([("R", 2.0, None), ("D3", 0.5, 0.84), ("R", 1.5, None)])

    t_ph_talkbox.seek(B_M4 + 4)
    t_ph_talkbox.seq(ATLAS_A)
    t_ph_klatt.seek(B_M4 + 16)
    t_ph_klatt.seq(ATLAS_B)
    t_ph_talkbox.seek(B_M4 + 32)
    t_ph_talkbox.seq(ATLAS_HIGH)
    t_ph_klatt.seek(B_M4 + 44)
    t_ph_klatt.seq(ATLAS_A)
    t_ph_talkbox.seek(B_M4 + 56)
    t_ph_talkbox.seq(ATLAS_B)

    # =========================================================================
    # M5 (232..280b @ 122, 3/4 Waltz): Dusty Rhodes Backspin, Klatt & LPG Bongo
    # =========================================================================
    for wbar in range(16):
        b0 = B_M5 + wbar * 3
        r = BASS_ROOTS[wbar % len(BASS_ROOTS)]

        t_bass.seek(b0)
        t_bass.add(r, 1.5, 0.84)

        # scratch:rhodes warm dusty jazz-hop waltz chords in binaural:speaker
        t_sc_rhodes.seek(b0)
        t_sc_rhodes.add(r.replace("1", "3").replace("2", "3"), 2.5, 0.78)

        # edrum:lpgbongo & metalperc waltz pulse on beats 2 & 3
        t_ed_lpg.seek(b0 + 1.0)
        t_ed_lpg.add("A3", 0.5, 0.76)
        t_ed_lpg.seek(b0 + 2.0)
        t_ed_lpg.add("F3", 0.5, 0.72)
        if wbar % 2 == 0:
            t_ed_metal.seek(b0 + 1.5)
            t_ed_metal.add("D5", 0.25, 0.74)
        if wbar % 4 == 3:
            t_sc_horn.seek(b0 + 2.0)
            t_sc_horn.add("D3", 0.75, 0.82)

        t_kick.seek(b0)
        t_kick.add("C2", 0.5, 0.86)
        t_snare.seek(b0 + 2.0)
        t_snare.add("D3", 0.5, 0.76)

    t_ph_klatt.seek(B_M5 + 0)
    t_ph_klatt.seq(ATLAS_WALTZ)
    t_ph_votrax.seek(B_M5 + 12)
    t_ph_votrax.seq(ATLAS_WALTZ)
    t_ph_klatt.seek(B_M5 + 24)
    t_ph_klatt.seq(ATLAS_WALTZ)
    t_ph_talkbox.seek(B_M5 + 36)
    t_ph_talkbox.seq(ATLAS_WALTZ)

    # =========================================================================
    # M6 (280..336b @ 96): Whisper-Hushed Klatt Choir & Binaural Overhead Valley
    # =========================================================================
    t_ph_klatt.seek(B_M6 + 1.0)
    for ch, d in [("D4,A4", 15.0), ("C4,G4", 16.0), ("B3,F4", 12.0), ("A3,E4", 11.0)]:
        t_ph_klatt.add(ch, d, 0.24)

    for b_off, p in [(4, "D3"), (20, "C3"), (36, "B2")]:
        t_sc_rhodes.seek(B_M6 + b_off)
        t_sc_rhodes.add(p, 8.0, 0.28)

    for b_off, ch in [(8, "D3,F3,A3"), (28, "C3,E3,G3")]:
        t_ph_robot.seek(B_M6 + b_off)
        t_ph_robot.add(ch, 8.0, 0.26)

    # =========================================================================
    # M7 (336..464b):
    #   Part A (336..384 @ 96): Faithful 12-bar M2 Funk Return
    #   Part B (384..432 @ 112): Faithful 12-bar M3 Electro + All-4 z83 Summit
    #   Part C (432..464 @ 88): Faithful 8-bar M1 Dawn Coda
    # =========================================================================
    write_m2_groove(
        B_M7_RET, 12,
        t_bass, t_sc_fresh, t_sc_horn, t_ed_simmons, t_ed_syndrum,
        t_kick, t_snare, t_ph_talkbox, t_ph_tms,
    )

    write_m3_electro(
        B_M7_CLX, 12,
        t_bass, t_sc_break, t_ed_synare, t_ed_metal,
        t_kick, t_snare, t_ph_votrax, t_ph_tms,
    )
    for bar in range(12):
        b0 = B_M7_CLX + bar * 4
        if bar % 4 == 0:
            t_sc_siren.seek(b0)
            t_sc_siren.add("D3", 2.0, 0.80)
            t_ph_robot.seek(b0)
            t_ph_robot.add(CHORDS_4[bar % len(CHORDS_4)], 4.0, 0.66)

    write_dawn_coda(B_M7_CODA, t_ph_klatt, t_sc_rhodes, t_ed_lpg)

    # =========================================================================
    # Live continuous automation curves across all 4 live z83 engines!
    # =========================================================================
    klatt_vow_pts = [(0, 0.20), (16, 0.78), (32, 0.45), (176, 0.25), (210, 0.85), (280, 0.15), (316, 0.80), (432, 0.20), (448, 0.78), (464, 0.45)]
    klatt_gen_pts = [(0, -0.30), (20, 0.35), (32, 0.05), (280, -0.25), (320, 0.45), (432, -0.30), (452, 0.35)]
    talk_vow_pts = [(32, 0.12), (56, 0.90), (80, 0.28), (164, 0.85), (204, 0.15), (268, 0.88), (336, 0.12), (360, 0.90), (384, 0.35)]
    tms_bend_pts = [(48, 0.15), (84, 0.68), (96, 0.18), (132, 0.86), (160, 0.32), (384, 0.20), (420, 0.88), (432, 0.40)]
    fresh_plt_pts = [(32, 1.0), (48, -1.2), (52, 1.5), (72, 0.8), (88, -1.4), (96, 1.0), (336, 1.0), (352, -1.2), (356, 1.5), (376, -1.3), (384, 1.0)]
    siren_plt_pts = [(160, 1.1), (176, 0.15), (184, -1.3), (200, 1.2), (216, 0.05), (224, -1.4), (384, 1.2), (404, 0.10), (416, -1.3)]
    synare_swp_pts = [(96, 0.35), (128, 0.96), (160, 0.55), (384, 0.40), (420, 0.98), (432, 0.60)]
    robot_az_pts = [(160, -95.0), (196, 95.0), (232, -65.0), (280, 0.0), (312, 55.0), (384, -110.0), (428, 110.0)]
    votrax_az_pts = [(96, -120.0), (128, 120.0), (160, -40.0), (244, 65.0), (384, -120.0), (424, 120.0)]

    return {
        "meta": {
            "title": "Speak-&-Spell Formants, Battle Scratches, Simmons Toms & Binaural Headspace",
            "artist": "chirpers",
            "album": "Demo Tape",
        },
        "about": (
            "Demo Tape t1 v13 on live z83 pin 818eadf0: showcases all four newly live z83 "
            "engines (phoneme x5, scratch x5, edrum x5, binaural x5 — 20 modes) across "
            "a 7-movement D-Dorian Atlas rondo."
        ),
        "event_stable": True,
        "tempo": [
            {"at": f"{B_M1}b", "bpm": 88, "meter": "4/4"},
            {"at": f"{B_M2}b", "bpm": 96, "meter": "4/4"},
            {"at": f"{B_M3}b", "bpm": 112, "meter": "4/4"},
            {"at": f"{B_M4}b", "bpm": 106, "meter": "4/4"},
            {"at": f"{B_M5}b", "bpm": 122, "meter": "3/4"},
            {"at": f"{B_M6}b", "bpm": 96, "meter": "4/4"},
            {"at": f"{B_M7_RET}b", "bpm": 96, "meter": "4/4"},
            {"at": f"{B_M7_CLX}b", "bpm": 112, "meter": "4/4"},
            {"at": f"{B_M7_CODA}b", "bpm": 88, "meter": "4/4"},
        ],
        "tracks": [
            # --- 1. PHONEME (5 modes via library patches) + BINAURAL HRTF (all 5 modes!) ---
            {
                "name": "ph_klatt_overhead", "gain": "-5.5dB", "pan": 0.0,
                "patch": {
                    "extends": "phoneme-klatt",
                    "synth": {
                        "layers": [{
                            "type": "phoneme",
                            "phoneme": {
                                "kind": "klatt",
                                "vowel": {"value": 0.0, "mod": [{"src": "auto.vow", "amount": 1.0}]},
                                "gender": {"value": 0.0, "mod": [{"src": "auto.gen", "amount": 1.0}]},
                                "bend": 0.22, "breath": 0.18, "vibrato": 0.32, "drive": 0.18,
                            },
                        }],
                        "amp": "45ms 0 0.88 520ms",
                    },
                    "fx": ["binaural kind=overhead azimuth=18 elevation=68 distance=0.45 width=0.72 crossfeed=0.28 mix=0.90"],
                },
                "auto": {
                    "vow": {"points": pts_list(klatt_vow_pts)},
                    "gen": {"points": pts_list(klatt_gen_pts)},
                },
                "score": t_ph_klatt.finish(),
            },
            {
                "name": "ph_talkbox_studio", "gain": "-3.5dB", "pan": 0.0,
                "patch": {
                    "extends": "phoneme-talkbox",
                    "synth": {
                        "layers": [{
                            "type": "phoneme",
                            "phoneme": {
                                "kind": "talkbox",
                                "vowel": {"value": 0.0, "mod": [{"src": "auto.vow", "amount": 1.0}]},
                                "gender": -0.05, "bend": 0.48, "breath": 0.10, "vibrato": 0.26, "drive": 0.46,
                            },
                        }],
                        "amp": "8ms 0 0.92 240ms",
                    },
                    "fx": ["binaural kind=studio azimuth=-28 elevation=10 distance=0.28 width=0.65 crossfeed=0.32 mix=0.88"],
                },
                "auto": {"vow": {"points": pts_list(talk_vow_pts)}},
                "score": t_ph_talkbox.finish(),
            },
            {
                "name": "ph_tms5220_glitch", "gain": "-4.0dB", "pan": 0.0,
                "patch": {
                    "extends": "phoneme-tms5220",
                    "synth": {
                        "layers": [{
                            "type": "phoneme",
                            "phoneme": {
                                "kind": "tms5220", "vowel": 0.46, "gender": 0.08,
                                "bend": {"value": 0.0, "mod": [{"src": "auto.bend", "amount": 1.0}]},
                                "breath": 0.14, "vibrato": 0.16, "drive": 0.30,
                            },
                        }],
                        "amp": "10ms 0 0.90 220ms",
                    },
                    "fx": ["binaural kind=studio azimuth=36 elevation=16 distance=0.32 width=0.68 crossfeed=0.30 mix=0.86"],
                },
                "auto": {"bend": {"points": pts_list(tms_bend_pts)}},
                "score": t_ph_tms.finish(),
            },
            {
                "name": "ph_votrax_orbit3d", "gain": "-3.8dB", "pan": 0.0,
                "patch": {
                    "extends": "phoneme-votrax",
                    "fx": [{
                        "type": "binaural", "kind": "orbit3d",
                        "azimuth": {"value": 0.0, "mod": [{"src": "auto.az", "amount": 1.0}]},
                        "elevation": 26.0, "distance": 0.34, "width": 0.72, "crossfeed": 0.28, "mix": 0.92,
                    }],
                },
                "auto": {"az": {"points": pts_list(votrax_az_pts)}},
                "score": t_ph_votrax.finish(),
            },
            {
                "name": "ph_robot_headphone", "gain": "-5.5dB", "pan": 0.0,
                "patch": {
                    "extends": "phoneme-robot",
                    "fx": [{
                        "type": "binaural", "kind": "headphone",
                        "azimuth": {"value": 0.0, "mod": [{"src": "auto.az", "amount": 1.0}]},
                        "elevation": 18.0, "distance": 0.42, "width": 0.78, "crossfeed": 0.22, "mix": 0.92,
                    }],
                },
                "auto": {"az": {"points": pts_list(robot_az_pts)}},
                "score": t_ph_robot.finish(),
            },

            # --- 2. SCRATCH (5 modes via library patches + live platter/binaural!) ---
            {
                "name": "sc_rhodes_speaker", "gain": "-5.5dB", "pan": 0.0,
                "patch": {
                    "extends": "scratch-rhodes",
                    "fx": ["binaural kind=speaker azimuth=-34 elevation=8 distance=0.36 width=0.70 crossfeed=0.42 mix=0.85"],
                },
                "score": t_sc_rhodes.finish(),
            },
            {
                "name": "sc_fresh_cuts", "gain": "-4.5dB", "pan": -0.30,
                "patch": {
                    "extends": "scratch-fresh",
                    "synth": {
                        "layers": [{
                            "type": "scratch",
                            "scratch": {
                                "kind": "fresh",
                                "platter": {"value": 0.0, "mod": [{"src": "auto.plt", "amount": 1.0}]},
                                "fader": 1.0, "crackle": 0.18, "torque": 0.74, "cartridge": 0.68, "pattern": 0.84,
                            },
                        }],
                        "amp": "4ms 0 0.90 140ms",
                    },
                },
                "auto": {"plt": {"points": pts_list(fresh_plt_pts)}},
                "score": t_sc_fresh.finish(),
            },
            {
                "name": "sc_horn_crab", "gain": "-5.0dB", "pan": 0.34,
                "patch": "scratch-horn",
                "score": t_sc_horn.finish(),
            },
            {
                "name": "sc_break_flare", "gain": "-6.0dB", "pan": -0.22,
                "patch": "scratch-break",
                "score": t_sc_break.finish(),
            },
            {
                "name": "sc_siren_spinstop", "gain": "-5.0dB", "pan": 0.0,
                "patch": {
                    "extends": "scratch-siren",
                    "synth": {
                        "layers": [{
                            "type": "scratch",
                            "scratch": {
                                "kind": "siren",
                                "platter": {"value": 0.0, "mod": [{"src": "auto.plt", "amount": 1.0}]},
                                "fader": 1.0, "crackle": 0.18, "torque": 0.34, "cartridge": 0.66, "pattern": 0.82,
                            },
                        }],
                        "amp": "6ms 0 0.88 260ms",
                    },
                    "fx": ["binaural kind=orbit3d azimuth=45 elevation=42 distance=0.40 width=0.75 crossfeed=0.25 mix=0.90"],
                },
                "auto": {"plt": {"points": pts_list(siren_plt_pts)}},
                "score": t_sc_siren.finish(),
            },

            # --- 3. EDRUM (5 modes inline + live sweep automation!) ---
            {
                "name": "ed_simmons_sdsv", "gain": "-3.5dB", "pan": 0.24,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "edrum",
                            "edrum": {"kind": "simmons", "decay": "0.42s", "spread": 0.68, "sweep": 0.68, "snap": 0.62, "tone": 0.64},
                        }],
                        "amp": "1ms 0 1 320ms",
                    },
                },
                "score": t_ed_simmons.finish(),
            },
            {
                "name": "ed_synare_ufo", "gain": "-4.5dB", "pan": -0.32,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "edrum",
                            "edrum": {
                                "kind": "synare", "decay": "0.75s", "spread": 0.78,
                                "sweep": {"value": 0.0, "mod": [{"src": "auto.swp", "amount": 1.0}]},
                                "snap": 0.50, "tone": 0.66,
                            },
                        }],
                        "amp": "1ms 0 1 560ms",
                    },
                },
                "auto": {"swp": {"points": pts_list(synare_swp_pts)}},
                "score": t_ed_synare.finish(),
            },
            {
                "name": "ed_syndrum_tom", "gain": "-4.0dB", "pan": -0.18,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "edrum",
                            "edrum": {"kind": "syndrum", "decay": "0.48s", "spread": 0.60, "sweep": 0.74, "snap": 0.42, "tone": 0.58},
                        }],
                        "amp": "1ms 0 1 380ms",
                    },
                },
                "score": t_ed_syndrum.finish(),
            },
            {
                "name": "ed_lpgbongo_292", "gain": "-5.0dB", "pan": 0.28,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "edrum",
                            "edrum": {"kind": "lpgbongo", "decay": "0.34s", "spread": 0.64, "sweep": 0.42, "snap": 0.56, "tone": 0.62},
                        }],
                        "amp": "1ms 0 1 280ms",
                    },
                },
                "score": t_ed_lpg.finish(),
            },
            {
                "name": "ed_metalperc_clang", "gain": "-5.5dB", "pan": -0.40,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "edrum",
                            "edrum": {"kind": "metalperc", "decay": "0.28s", "spread": 0.80, "sweep": 0.35, "snap": 0.70, "tone": 0.68},
                        }],
                        "amp": "1ms 0 1 220ms",
                    },
                },
                "score": t_ed_metal.finish(),
            },

            # --- 4. CLEAN WARM BASS & DRUM ANCHOR ---
            {
                "name": "warm_bass", "gain": "-1.5dB", "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [
                            {"type": "osc", "wave": "saw", "level": 0.62},
                            {"type": "osc", "wave": "sine", "ratio": 0.5, "level": 0.52},
                        ],
                        "filters": [{"kind": "lp", "cutoff": "680Hz", "q": 1.1}],
                        "amp": "6ms 0 0.92 160ms",
                    },
                },
                "score": t_bass.finish(),
            },
            {
                "name": "kick", "gain": "-0.8dB", "pan": 0.0,
                "patch": {"synth": {"layers": [{"type": "drum", "decay": "460ms", "sweep": 1.7}], "amp": "1ms 0 1 400ms"}},
                "score": t_kick.finish(),
            },
            {
                "name": "snare", "gain": "-3.8dB", "pan": 0.06,
                "patch": {
                    "synth": {"layers": [{"type": "snare", "snare": {"kind": "snare", "wires": 0.74, "shell": 0.76, "damp": 0.18}}], "amp": "1ms 0 1 240ms"},
                    "fx": ["binaural kind=studio azimuth=8 elevation=6 distance=0.22 width=0.55 crossfeed=0.35 mix=0.65"],
                },
                "score": t_snare.finish(),
            },
        ],
        "master": {
            "gain": "-0.5dB",
            "fx": [
                "filter kind=hp cutoff=34Hz",
                "aura kind=pultec warmth=0.48 amount=0.38 freq=80Hz mix=0.45",
                "aura kind=iron warmth=0.42 amount=0.32 freq=160Hz mix=0.38",
                "filter kind=lowshelf cutoff=260Hz gain=2.6dB",
                "filter kind=highshelf cutoff=2800Hz gain=-3.2dB",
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
