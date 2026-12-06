#!/usr/bin/env python3
"""Generate chirpers14-t1 v12 'Subharmonic Springs, Mu-Tron Wah & H3000 Crystals' (z82 pin 848b7cb4).

Showcase of ALL FOUR newly live z82 engines — subharm (all 5 Just-Intonation subharmonic &
polyrhythmic ladder modes), envfilter (all 5 optical vactrol auto-wah, Bassballs, S&H &
vowel-envelope filters), harmony (all 5 Eventide H3000 WSOLA dual-voice harmonizers &
Crystals), and spring (all 5 physical helical-waveguide spring reverb tanks) — across 7
contrasting rondo movements (464 beats, ~265 s), unified by the D-Dorian 'Atlas' motif and
written as songfmt-clean JSON:

  M1 (0..32b,    88 bpm 4/4): Hushed Partch Undertone Dawn, Fender 6G15 Surf Drip & Crystals
  M2 (32..96b,   96 bpm 4/4): Mu-Tron III Funk Clavi, Bassballs & Subacid Pocket
  M3 (96..160b, 112 bpm 4/4): Polyclock 3:4:5:7, Oberheim Step-Filter & H3000 Twin-Lead
  M4 (160..232b,106 bpm 4/4): King Tubby Dub Springs, Talking Vowel-Wah & Quartal Shimmer
  M5 (232..280b,122 bpm 3/4): Mixtur Choral Stack, Vermona Spring-Crash & MicroPitch Waltz
  M6 (280..336b, 96 bpm 4/4): Hushed Undertone Cathedral, Quartal Mist & Crystal Meditation
  M7 (336..464b, 96->112->88): Faithful M2 Funk Return (336..384), Grand All-4 z82 Climax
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
    t_sub_undertone: Lane,
    t_spr_fender: Lane,
    t_harm_crystal: Lane,
) -> None:
    """Exact 8-bar (32-beat) hushed Partch undertone + Fender 6G15 + Crystal motif (M1 & Coda)."""
    t_sub_undertone.seek(start)
    for ch, d in [("D4,A4", 8.0), ("C4,G4", 8.0), ("B3,F4", 8.0), ("D4,A4", 8.0)]:
        t_sub_undertone.add(ch, d, 0.44)

    for b_off, p in [
        (0, "D4"), (4, "F4"), (8, "A4"), (12, "G4"), (16, "E4"),
        (20, "A4"), (24, "G4"), (28, "D4"),
    ]:
        t_spr_fender.seek(start + b_off)
        t_spr_fender.add(p, 2.0, 0.56)

    for b_off, p in [(2, "A4"), (12, "C5"), (22, "D5")]:
        t_harm_crystal.seek(start + b_off)
        t_harm_crystal.add(p, 5.0, 0.50)


def write_m2_groove(
    start: int,
    bars: int,
    t_sub_subacid: Lane,
    t_ef_mutron: Lane,
    t_ef_bassball: Lane,
    t_spr_accutronics: Lane,
    t_kick: Lane,
    t_snare: Lane,
    t_ef_vowelenv: Lane,
    t_harm_micro: Lane,
) -> None:
    """Faithful Mu-Tron III / Bassballs / Subacid funk section used in both M2 and M7 return."""
    for bar in range(bars):
        b0 = start + bar * 4
        r = BASS_ROOTS[bar % len(BASS_ROOTS)]
        ch = CHORDS_4[bar % len(CHORDS_4)]

        t_sub_subacid.seek(b0)
        t_sub_subacid.seq([
            (r, 0.75, 0.90), ("_", 0.25, None), (r, 0.5, 0.78), ("A2" if bar % 2 == 0 else "G2", 0.5, 0.82),
            ("_", 0.5, None), (r, 0.75, 0.86), ("C3" if bar % 4 == 3 else "F2", 0.75, 0.84),
        ])

        t_ef_mutron.seek(b0)
        t_ef_mutron.seq([
            (ch, 0.5, 0.88), ("_", 0.5, None), (ch, 0.25, 0.78), ("_", 0.25, None),
            (ch, 0.5, 0.86), ("_", 0.5, None), (ch, 0.5, 0.82), ("_", 0.25, None), (ch, 0.75, 0.90),
        ])

        t_ef_bassball.seek(b0 + 0.5)
        t_ef_bassball.seq([
            (r, 0.5, 0.84), ("_", 1.0, None), ("D3" if bar % 2 == 0 else "C3", 0.5, 0.86),
            ("_", 0.75, None), (r, 0.75, 0.80),
        ])

        t_spr_accutronics.seek(b0 + 1.0)
        t_spr_accutronics.add(ch, 0.75, 0.74)
        t_spr_accutronics.seek(b0 + 3.0)
        t_spr_accutronics.add(ch, 0.75, 0.76)

        t_kick.seek(b0)
        t_kick.seq([("C2", 0.5, 0.92), ("_", 1.0, None), ("C2", 0.5, 0.84), ("_", 0.5, None), ("C2", 0.5, 0.88), ("_", 1.0, None)])
        t_snare.seek(b0)
        t_snare.seq([("_", 1.0, None), ("D3", 0.5, 0.86), ("_", 1.5, None), ("D3", 0.5, 0.88), ("_", 0.5, None)])

    t_ef_vowelenv.seek(start + 8)
    t_ef_vowelenv.seq(ATLAS_A)
    t_harm_micro.seek(start + 24)
    t_harm_micro.seq(ATLAS_B)
    if bars >= 12:
        t_ef_vowelenv.seek(start + 36)
        t_ef_vowelenv.seq(ATLAS_A)
    if bars >= 16:
        t_harm_micro.seek(start + 52)
        t_harm_micro.seq(ATLAS_HIGH)


def write_m3_twin(
    start: int,
    bars: int,
    t_sub_polyclock: Lane,
    t_sub_subacid: Lane,
    t_ef_stepfilter: Lane,
    t_spr_spaceecho: Lane,
    t_kick: Lane,
    t_snare: Lane,
    t_harm_fifth: Lane,
    t_harm_third: Lane,
) -> None:
    """Polyclock 3:4:5:7 + Step-Filter + H3000 Twin-Lead section used in M3 and M7 Climax."""
    for bar in range(bars):
        b0 = start + bar * 4
        r = BASS_ROOTS[bar % len(BASS_ROOTS)]

        t_sub_polyclock.seek(b0)
        t_sub_polyclock.add(r.replace("1", "3").replace("2", "3"), 4.0, 0.86)

        t_sub_subacid.seek(b0)
        for step in range(4):
            t_sub_subacid.add(r, 0.5, 0.90 if step % 2 == 0 else 0.78)
            t_sub_subacid.rest(0.5)

        arp = ["D4", "F4", "A4", "C5", "G4", "A4", "F4", "E4"]
        t_ef_stepfilter.seek(b0)
        for k in range(8):
            t_ef_stepfilter.add(arp[(k + bar) % len(arp)], 0.5, 0.82 if k % 2 == 0 else 0.70)

        if bar % 2 == 1:
            t_spr_spaceecho.seek(b0 + 1.5)
            t_spr_spaceecho.add("E3", 0.5, 0.88)
            t_spr_spaceecho.seek(b0 + 3.5)
            t_spr_spaceecho.add("E3", 0.5, 0.84)

        t_kick.seek(b0)
        t_kick.seq([("C2", 0.5, 0.96), ("_", 0.5, None), ("C2", 0.5, 0.84), ("_", 1.0, None), ("C2", 0.5, 0.92), ("_", 1.0, None)])
        t_snare.seek(b0)
        t_snare.seq([("_", 1.0, None), ("D3", 0.5, 0.92), ("_", 1.5, None), ("D3", 0.5, 0.94), ("_", 0.5, None)])

    t_harm_fifth.seek(start + 4)
    t_harm_fifth.seq(ATLAS_A)
    t_harm_third.seek(start + 12)
    t_harm_third.seq(ATLAS_B)
    t_harm_fifth.seek(start + 24)
    t_harm_fifth.seq(ATLAS_HIGH)
    t_harm_third.seek(start + 32)
    t_harm_third.seq(ATLAS_A)
    if bars >= 16:
        t_harm_fifth.seek(start + 44)
        t_harm_fifth.seq(ATLAS_B)
        t_harm_third.seek(start + 52)
        t_harm_third.seq(ATLAS_HIGH)


def build_song() -> dict:
    # 1. subharm (5 tracks — all 5 modes)
    t_sub_undertone = Lane()
    t_sub_subacid = Lane()
    t_sub_polyclock = Lane()
    t_sub_subharm = Lane()
    t_sub_mixtur = Lane()

    # 2. envfilter (5 tracks — all 5 modes)
    t_ef_mutron = Lane()
    t_ef_bassball = Lane()
    t_ef_stepfilter = Lane()
    t_ef_qtron = Lane()
    t_ef_vowelenv = Lane()

    # 3. harmony (5 tracks — all 5 modes)
    t_harm_crystal = Lane()
    t_harm_fifth = Lane()
    t_harm_third = Lane()
    t_harm_fourth = Lane()
    t_harm_micro = Lane()

    # 4. spring (5 tracks — all 5 modes)
    t_spr_fender = Lane()
    t_spr_accutronics = Lane()
    t_spr_spaceecho = Lane()
    t_spr_tubby = Lane()
    t_spr_vermona = Lane()

    # 5. Clean drum anchor (2 tracks)
    t_kick = Lane()
    t_snare = Lane()

    # =========================================================================
    # M1 (0..32b @ 88): Hushed Partch Undertone Dawn, Fender 6G15 & Crystals
    # =========================================================================
    write_dawn_coda(B_M1, t_sub_undertone, t_spr_fender, t_harm_crystal)

    # =========================================================================
    # M2 (32..96b @ 96): Mu-Tron III Funk Clavi, Bassballs & Subacid Pocket
    # =========================================================================
    write_m2_groove(
        B_M2, 16,
        t_sub_subacid, t_ef_mutron, t_ef_bassball, t_spr_accutronics,
        t_kick, t_snare, t_ef_vowelenv, t_harm_micro,
    )

    # =========================================================================
    # M3 (96..160b @ 112): Polyclock 3:4:5:7, Step-Filter & H3000 Twin-Lead
    # =========================================================================
    write_m3_twin(
        B_M3, 16,
        t_sub_polyclock, t_sub_subacid, t_ef_stepfilter, t_spr_spaceecho,
        t_kick, t_snare, t_harm_fifth, t_harm_third,
    )

    # =========================================================================
    # M4 (160..232b @ 106): King Tubby Dub Springs, Talking Vowel-Wah & Quartal
    # =========================================================================
    for bar in range(18):
        b0 = B_M4 + bar * 4
        r = BASS_ROOTS[bar % len(BASS_ROOTS)]
        ch = CHORDS_4[bar % len(CHORDS_4)]

        t_sub_subharm.seek(b0)
        t_sub_subharm.add(r.replace("1", "2").replace("2", "3"), 2.0, 0.84)
        t_sub_subharm.rest(0.5)
        t_sub_subharm.add(r.replace("1", "2").replace("2", "3"), 1.5, 0.78)

        t_spr_tubby.seek(b0 + 0.5)
        t_spr_tubby.add(ch, 0.5, 0.84)
        if bar % 2 == 0:
            t_spr_tubby.seek(b0 + 2.5)
            t_spr_tubby.add(ch, 0.5, 0.80)

        if bar % 2 == 0:
            t_harm_fourth.seek(b0)
            t_harm_fourth.add(ch, 6.0, 0.70)

        if bar % 3 == 2:
            t_spr_spaceecho.seek(b0 + 2.0)
            t_spr_spaceecho.add("E3", 0.5, 0.82)

        t_kick.seek(b0)
        t_kick.seq([("C2", 0.5, 0.88), ("_", 1.5, None), ("C2", 0.5, 0.90), ("_", 1.5, None)])
        t_snare.seek(b0)
        t_snare.seq([("_", 2.0, None), ("D3", 0.5, 0.84), ("_", 1.5, None)])

    t_ef_qtron.seek(B_M4 + 4)
    t_ef_qtron.seq(ATLAS_A)
    t_ef_vowelenv.seek(B_M4 + 16)
    t_ef_vowelenv.seq(ATLAS_B)
    t_ef_qtron.seek(B_M4 + 32)
    t_ef_qtron.seq(ATLAS_HIGH)
    t_ef_vowelenv.seek(B_M4 + 44)
    t_ef_vowelenv.seq(ATLAS_A)
    t_ef_qtron.seek(B_M4 + 56)
    t_ef_qtron.seq(ATLAS_B)

    # =========================================================================
    # M5 (232..280b @ 122, 3/4 Waltz): Mixtur Choral Stack, Vermona & MicroPitch
    # =========================================================================
    for wbar in range(16):
        b0 = B_M5 + wbar * 3
        r = BASS_ROOTS[wbar % len(BASS_ROOTS)]
        ch = CHORDS_4[wbar % len(CHORDS_4)]

        t_sub_mixtur.seek(b0)
        t_sub_mixtur.add(ch, 3.0, 0.80)

        t_spr_accutronics.seek(b0 + 1.0)
        t_spr_accutronics.add(ch, 0.75, 0.72)
        t_spr_accutronics.seek(b0 + 2.0)
        t_spr_accutronics.add(ch, 0.75, 0.68)

        if wbar % 2 == 0:
            t_spr_vermona.seek(b0)
            t_spr_vermona.add("G2", 0.5, 0.88)
        if wbar % 4 == 3:
            t_spr_vermona.seek(b0 + 2.0)
            t_spr_vermona.add("D3", 0.5, 0.90)

        t_sub_subacid.seek(b0)
        t_sub_subacid.add(r, 1.5, 0.84)
        t_kick.seek(b0)
        t_kick.add("C2", 0.5, 0.86)
        t_snare.seek(b0 + 2.0)
        t_snare.add("D3", 0.5, 0.76)

    t_harm_micro.seek(B_M5 + 0)
    t_harm_micro.seq(ATLAS_WALTZ)
    t_ef_vowelenv.seek(B_M5 + 12)
    t_ef_vowelenv.seq(ATLAS_WALTZ)
    t_harm_micro.seek(B_M5 + 24)
    t_harm_micro.seq(ATLAS_WALTZ)
    t_harm_third.seek(B_M5 + 36)
    t_harm_third.seq(ATLAS_WALTZ)

    # =========================================================================
    # M6 (280..336b @ 96): Whisper-Hushed Undertone Cathedral & Crystal Bridge
    # =========================================================================
    t_sub_undertone.seek(B_M6 + 1.0)
    for ch, d in [
        ("D4,A4", 15.0), ("C4,G4", 16.0), ("B3,F4", 12.0), ("A3,E4", 11.0),
    ]:
        t_sub_undertone.add(ch, d, 0.24)

    for b_off, p in [(4, "A4"), (18, "C5"), (32, "G4"), (44, "D5")]:
        t_harm_crystal.seek(B_M6 + b_off)
        t_harm_crystal.add(p, 4.0, 0.28)

    for b_off, p in [(10, "F4"), (24, "E4"), (38, "A4")]:
        t_spr_fender.seek(B_M6 + b_off)
        t_spr_fender.add(p, 1.5, 0.30)

    # =========================================================================
    # M7 (336..464b):
    #   Part A (336..384 @ 96): Faithful 12-bar M2 Funk Return
    #   Part B (384..432 @ 112): Faithful 12-bar M3 Twin-Lead + All-4 z82 Climax
    #   Part C (432..464 @ 88): Faithful 8-bar M1 Dawn Coda
    # =========================================================================
    write_m2_groove(
        B_M7_RET, 12,
        t_sub_subacid, t_ef_mutron, t_ef_bassball, t_spr_accutronics,
        t_kick, t_snare, t_ef_vowelenv, t_harm_micro,
    )

    write_m3_twin(
        B_M7_CLX, 12,
        t_sub_polyclock, t_sub_subacid, t_ef_stepfilter, t_spr_spaceecho,
        t_kick, t_snare, t_harm_fifth, t_harm_third,
    )
    # Climax crowning accents (clean M3 twin-lead core + Vermona crash + Crystal spark)
    for bar in range(12):
        b0 = B_M7_CLX + bar * 4
        if bar % 4 == 0:
            t_spr_vermona.seek(b0)
            t_spr_vermona.add("G2", 0.5, 0.80)
            t_harm_crystal.seek(b0 + 2)
            t_harm_crystal.add("D5" if bar >= 8 else "A4", 3.0, 0.62)

    write_dawn_coda(B_M7_CODA, t_sub_undertone, t_spr_fender, t_harm_crystal)

    # =========================================================================
    # Live continuous automation curves across the 4 live z82 engines!
    # =========================================================================
    undertone_div_pts = [(0, 0.24), (16, 0.62), (32, 0.36), (280, 0.28), (312, 0.74), (336, 0.42), (432, 0.24), (448, 0.62), (464, 0.36)]
    undertone_cut_pts = [(0, 0.38), (18, 0.68), (32, 0.46), (280, 0.38), (316, 0.72), (336, 0.44), (432, 0.38), (450, 0.68), (464, 0.46)]
    polyclock_pls_pts = [(96, 0.32), (128, 0.88), (160, 0.58), (384, 0.32), (416, 0.88), (432, 0.58)]
    polyclock_div_pts = [(96, 0.22), (132, 0.80), (160, 0.42), (384, 0.22), (420, 0.80), (432, 0.42)]
    mutron_sens_pts = [(32, 0.64), (64, 0.90), (96, 0.72), (336, 0.64), (368, 0.90), (384, 0.72)]
    mutron_peak_pts = [(32, 0.56), (68, 0.80), (96, 0.62), (336, 0.56), (372, 0.80), (384, 0.62)]
    crystal_fb_pts = [(0, 0.32), (24, 0.52), (280, 0.30), (324, 0.60), (384, 0.44), (420, 0.60), (432, 0.32), (456, 0.52)]
    fender_drip_pts = [(0, 0.68), (20, 0.94), (32, 0.78), (280, 0.74), (320, 0.92), (432, 0.68), (452, 0.94)]
    tubby_dwell_pts = [(160, 0.55), (196, 0.88), (232, 0.65)]

    return {
        "meta": {
            "title": "Subharmonic Springs, Mu-Tron Wah & H3000 Crystals",
            "artist": "chirpers",
            "album": "Demo Tape",
        },
        "about": (
            "Demo Tape t1 v12 on live z82 pin 848b7cb4: showcases all four newly live z82 "
            "engines (subharm x5, envfilter x5, harmony x5, spring x5 — 20 modes) across "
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
            # --- 1. SUBHARM (5 modes inline) ---
            {
                "name": "sub_undertone", "gain": "-6.5dB", "pan": -0.18,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "subharm",
                            "subharm": {
                                "kind": "undertone", "res": 0.34, "spread": 0.82,
                                "divide": {"value": 0.0, "mod": [{"src": "auto.div", "amount": 1.0}]},
                                "cutoff": {"value": 0.0, "mod": [{"src": "auto.cut", "amount": 1.0}]},
                                "pulse": 0.12,
                            },
                        }],
                        "amp": "120ms 0 0.90 700ms",
                    },
                },
                "auto": {
                    "div": {"points": pts_list(undertone_div_pts)},
                    "cut": {"points": pts_list(undertone_cut_pts)},
                },
                "score": t_sub_undertone.finish(),
            },
            {
                "name": "sub_subacid", "gain": "-2.0dB", "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "subharm",
                            "subharm": {"kind": "subacid", "res": 0.50, "spread": 0.25, "divide": 0.35, "cutoff": 0.50, "pulse": 0.28},
                        }],
                        "amp": "6ms 0 0.94 150ms",
                    },
                },
                "score": t_sub_subacid.finish(),
            },
            {
                "name": "sub_polyclock", "gain": "-4.5dB", "pan": 0.28,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "subharm",
                            "subharm": {
                                "kind": "polyclock", "res": 0.46, "spread": 0.86,
                                "divide": {"value": 0.0, "mod": [{"src": "auto.div", "amount": 1.0}]},
                                "cutoff": 0.56,
                                "pulse": {"value": 0.0, "mod": [{"src": "auto.pls", "amount": 1.0}]},
                            },
                        }],
                        "amp": "18ms 0 0.88 260ms",
                    },
                },
                "auto": {
                    "div": {"points": pts_list(polyclock_div_pts)},
                    "pls": {"points": pts_list(polyclock_pls_pts)},
                },
                "score": t_sub_polyclock.finish(),
            },
            {
                "name": "sub_subharm", "gain": "-2.5dB", "pan": -0.14,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "subharm",
                            "subharm": {"kind": "subharm", "res": 0.44, "spread": 0.62, "divide": 0.48, "cutoff": 0.48, "pulse": 0.42},
                        }],
                        "amp": "10ms 0 0.92 220ms",
                    },
                },
                "score": t_sub_subharm.finish(),
            },
            {
                "name": "sub_mixtur", "gain": "-5.5dB", "pan": 0.16,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "subharm",
                            "subharm": {"kind": "mixtur", "res": 0.36, "spread": 0.88, "divide": 0.52, "cutoff": 0.54, "pulse": 0.20},
                        }],
                        "amp": "45ms 0 0.88 420ms",
                    },
                },
                "score": t_sub_mixtur.finish(),
            },

            # --- 2. ENVFILTER (5 modes inline — warm LP-tamed saw sources) ---
            {
                "name": "ef_mutron_clav", "gain": "-5.0dB", "pan": -0.34,
                "patch": {
                    "synth": {
                        "layers": [
                            {"type": "osc", "wave": "saw", "level": 0.62},
                            {"type": "osc", "wave": "square", "detune": "4c", "level": 0.32},
                        ],
                        "filters": [{"kind": "lp", "cutoff": "2400Hz", "q": 0.8}],
                        "amp": "3ms 0 0.88 120ms",
                    },
                    "fx": [{
                        "type": "envfilter", "kind": "mutron3",
                        "sens": {"value": 0.0, "mod": [{"src": "auto.sens", "amount": 1.0}]},
                        "peak": {"value": 0.0, "mod": [{"src": "auto.peak", "amount": 1.0}]},
                        "decay": 0.38, "range": 0.76, "drive": 0.32, "spread": 0.64, "mix": 0.90,
                    }],
                },
                "auto": {
                    "sens": {"points": pts_list(mutron_sens_pts)},
                    "peak": {"points": pts_list(mutron_peak_pts)},
                },
                "score": t_ef_mutron.finish(),
            },
            {
                "name": "ef_bassball_funk", "gain": "-4.5dB", "pan": 0.24,
                "patch": {
                    "synth": {
                        "layers": [
                            {"type": "osc", "wave": "saw", "level": 0.68},
                            {"type": "osc", "wave": "tri", "level": 0.34},
                        ],
                        "filters": [{"kind": "lp", "cutoff": "2000Hz", "q": 0.8}],
                        "amp": "4ms 0 0.90 160ms",
                    },
                    "fx": ["envfilter kind=bassball sens=0.82 peak=0.68 decay=0.42 range=0.72 drive=0.45 spread=0.60 mix=0.88"],
                },
                "score": t_ef_bassball.finish(),
            },
            {
                "name": "ef_stepfilter_arp", "gain": "-7.5dB", "pan": -0.44,
                "patch": {
                    "synth": {
                        "layers": [{"type": "osc", "wave": "saw", "level": 0.70}],
                        "filters": [{"kind": "lp", "cutoff": "2200Hz", "q": 0.8}],
                        "amp": "4ms 0 0.84 110ms",
                    },
                    "fx": ["envfilter kind=stepfilter sens=0.84 peak=0.68 decay=0.36 range=0.74 drive=0.25 spread=0.74 mix=0.88"],
                },
                "score": t_ef_stepfilter.finish(),
            },
            {
                "name": "ef_qtron_lead", "gain": "-4.5dB", "pan": 0.14,
                "patch": {
                    "synth": {
                        "layers": [
                            {"type": "osc", "wave": "saw", "level": 0.60},
                            {"type": "osc", "wave": "square", "detune": "-5c", "level": 0.32},
                        ],
                        "filters": [{"kind": "lp", "cutoff": "2400Hz", "q": 0.9}],
                        "amp": "8ms 0 0.90 220ms",
                    },
                    "fx": ["envfilter kind=qtron sens=0.80 peak=0.66 decay=0.44 range=0.74 drive=0.28 spread=0.58 mix=0.88"],
                },
                "score": t_ef_qtron.finish(),
            },
            {
                "name": "ef_vowelenv_voice", "gain": "-4.5dB", "pan": -0.22,
                "patch": {
                    "synth": {
                        "layers": [
                            {"type": "osc", "wave": "saw", "level": 0.66},
                            {"type": "osc", "wave": "tri", "detune": "6c", "level": 0.30},
                        ],
                        "filters": [{"kind": "lp", "cutoff": "2400Hz", "q": 0.8}],
                        "amp": "12ms 0 0.88 260ms",
                    },
                    "fx": ["envfilter kind=vowelenv sens=0.84 peak=0.70 decay=0.46 range=0.76 drive=0.24 spread=0.62 mix=0.92"],
                },
                "score": t_ef_vowelenv.finish(),
            },

            # --- 3. HARMONY (5 modes via library patches & live automation) ---
            {
                "name": "harm_crystal_halo", "gain": "-8.0dB", "pan": 0.0,
                "patch": {
                    "extends": "harmony-crystal",
                    "fx": [{
                        "type": "harmony", "kind": "crystal", "shift": 0.0,
                        "feedback": {"value": 0.0, "mod": [{"src": "auto.fb", "amount": 1.0}]},
                        "tone": 0.68, "delay_ms": 165.0, "spread": 0.92, "mix": 0.62,
                    }],
                },
                "auto": {"fb": {"points": pts_list(crystal_fb_pts)}},
                "score": t_harm_crystal.finish(),
            },
            {
                "name": "harm_fifth_lead", "gain": "-4.8dB", "pan": -0.18,
                "patch": "harmony-fifth",
                "score": t_harm_fifth.finish(),
            },
            {
                "name": "harm_third_twin", "gain": "-5.2dB", "pan": 0.22,
                "patch": "harmony-third",
                "score": t_harm_third.finish(),
            },
            {
                "name": "harm_fourth_ep", "gain": "-6.5dB", "pan": -0.26,
                "patch": "harmony-fourth",
                "score": t_harm_fourth.finish(),
            },
            {
                "name": "harm_micro_waltz", "gain": "-4.8dB", "pan": 0.12,
                "patch": "harmony-micropitch",
                "score": t_harm_micro.finish(),
            },

            # --- 4. SPRING (5 modes via library patches & live automation) ---
            {
                "name": "spr_fender_surf", "gain": "-7.0dB", "pan": 0.30,
                "patch": {
                    "extends": "spring-fender6g15",
                    "fx": [{
                        "type": "spring", "kind": "fender6g15", "dwell": 0.68,
                        "drip": {"value": 0.0, "mod": [{"src": "auto.drip", "amount": 1.0}]},
                        "tone": 0.62, "decay": 2.8, "shake": 0.0, "mix": 0.56,
                    }],
                },
                "auto": {"drip": {"points": pts_list(fender_drip_pts)}},
                "score": t_spr_fender.finish(),
            },
            {
                "name": "spr_accutronics_comp", "gain": "-6.0dB", "pan": 0.36,
                "patch": "spring-accutronics",
                "score": t_spr_accutronics.finish(),
            },
            {
                "name": "spr_spaceecho_dub", "gain": "-6.0dB", "pan": -0.38,
                "patch": "spring-spaceecho",
                "score": t_spr_spaceecho.finish(),
            },
            {
                "name": "spr_tubby_wash", "gain": "-6.0dB", "pan": 0.34,
                "patch": {
                    "extends": "spring-tubby",
                    "fx": [{
                        "type": "spring", "kind": "tubby",
                        "dwell": {"value": 0.0, "mod": [{"src": "auto.dwell", "amount": 1.0}]},
                        "drip": 0.80, "tone": 0.56, "decay": 3.2, "shake": 0.22, "mix": 0.62,
                    }],
                },
                "auto": {"dwell": {"points": pts_list(tubby_dwell_pts)}},
                "score": t_spr_tubby.finish(),
            },
            {
                "name": "spr_vermona_crash", "gain": "-5.5dB", "pan": -0.28,
                "patch": "spring-vermona",
                "score": t_spr_vermona.finish(),
            },

            # --- 5. CLEAN DRUM ANCHOR ---
            {
                "name": "kick", "gain": "-0.5dB", "pan": 0.0,
                "patch": {"synth": {"layers": [{"type": "drum", "decay": "480ms", "sweep": 1.7}], "amp": "1ms 0 1 420ms"}},
                "score": t_kick.finish(),
            },
            {
                "name": "snare", "gain": "-4.0dB", "pan": 0.06,
                "patch": {
                    "synth": {"layers": [{"type": "snare", "snare": {"kind": "snare", "wires": 0.72, "shell": 0.78, "damp": 0.20}}], "amp": "1ms 0 1 240ms"},
                    "fx": ["spring kind=accutronics dwell=0.42 drip=0.44 tone=0.58 decay=1.3 shake=0.0 mix=0.20"],
                },
                "score": t_snare.finish(),
            },
        ],
        "master": {
            "gain": "0.0dB",
            "fx": [
                "filter kind=hp cutoff=34Hz",
                "aura kind=pultec warmth=0.48 amount=0.40 freq=80Hz mix=0.46",
                "aura kind=iron warmth=0.44 amount=0.34 freq=160Hz mix=0.40",
                "filter kind=lowshelf cutoff=280Hz gain=3.4dB",
                "filter kind=highshelf cutoff=2600Hz gain=-4.0dB",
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
