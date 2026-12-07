#!/usr/bin/env python3
"""Generate chirpers14-t3 v1 'Canopy Microsound, Liquid Jungle Bronze & Through-Zero Arcade' (z85 pin c90ada0c).

A completely different musical world from chirpers14-t1 (per Harry's 02:40 GMT direction):
F# Lydian tonality (luminous #4 C-natural / B# shimmer), 5/4 nocturnal bio-acoustic spectral
canopy -> 160 bpm 4/4 liquid drum-&-bass with live foot-pedal B20 bronze cymbals & through-zero
tape flanging -> 116 bpm 7/8 arcade FM chip math-funk -> hushed hearth whisper valley and
faithful returns (~236 s, 440 beats), showcasing ALL EIGHT newly live z85 engines (bio x5,
microsound x5, cymbal x5, fmchip x5, stepgate x5, flanger x5, spectra x5, ensemble x5 — all 40
modes!) with 20 libguard-clean additive library patches in microsound-*, cymbal-*, flanger-*,
and spectra-*:

  S1 (0..60b,    72 bpm 5/4,  12 bars): Nocturnal 5/4 Submarine Canopy & STFT Spectral Rain
  S2 (60..220b, 160 bpm 4/4,  40 bars): 160 BPM Liquid Jungle — Live Hi-Hat, TZF Flanger & YM2612
  S3 (220..332b,116 bpm 7/8,  32 bars): 7/8 Arcade Math-Funk — YM2151/OPL2/OPNA, Mistress & STFT Sieve
  S4 (332..362b, 72 bpm 5/4,   6 bars): Hushed Hearth, Granular Choir & STFT Contrast Whisper Valley
  S5 (362..410b,160 bpm 4/4,  12 bars): Faithful 160 BPM Liquid Jungle Canopy Return (All-8 Summit)
  S6 (410..440b, 72 bpm 5/4,   6 bars): Faithful 5/4 Submarine & Glass Canopy Coda
"""

from __future__ import annotations

import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = ROOT / "songs" / "chirpers14-t3.yaml"

# Exact arithmetic form (beats)
B_S1 = 0
B_S2 = 60       # 12 bars of 5/4
B_S3 = 220      # 40 bars of 4/4 @ 160 bpm (60 s)
B_S4 = 332      # 32 bars of 7/8 (3.5 beats each = 112 beats @ 116 bpm = 58 s)
B_S5 = 362      # 6 bars of 5/4 @ 72 bpm (25 s)
B_S6 = 410      # 12 bars of 4/4 @ 160 bpm (18 s)
B_END = 440     # 6 bars of 5/4 @ 72 bpm (25 s) -> ~236 s total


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


# F# Lydian 'Canopy' signature motifs (F# G# A# C C# D# F)
CANOPY_54: list[tuple[str, float, float]] = [
    ("F#4", 1.5, 0.84), ("A#4", 1.0, 0.86), ("C#5", 1.5, 0.90), ("C5", 1.0, 0.82),
    ("G#4", 1.5, 0.80), ("A#4", 1.0, 0.84), ("F#4", 2.5, 0.78),
]
CANOPY_DNB: list[tuple[str, float, float]] = [
    ("F#4", 1.5, 0.88), ("C#5", 1.5, 0.92), ("C5", 1.0, 0.84),
    ("A#4", 1.5, 0.86), ("G#4", 1.0, 0.82), ("F#4", 1.5, 0.84),
]
CANOPY_78: list[tuple[str, float, float]] = [
    ("F#4", 1.0, 0.88), ("A#4", 0.5, 0.80), ("C5", 0.5, 0.86), ("C#5", 1.5, 0.92),
    ("D#5", 1.0, 0.88), ("C#5", 0.5, 0.82), ("A#4", 0.5, 0.80), ("G#4", 1.5, 0.84),
]

LYDIAN_CHORDS = [
    "F#3,A#3,C#4,F4", "G#3,C4,D#4,F#4", "D#3,F#3,A#3,C#4", "C#3,F3,G#3,C4",
]
LYDIAN_BASS = ["F#1", "G#1", "D#1", "C#1"]


def write_s1_canopy(
    start: int,
    bars_54: int,
    t_bio_brook: Lane,
    t_bio_whale: Lane,
    t_bio_bird: Lane,
    t_sp_blur: Lane,
    t_ms_cello: Lane,
    t_en_solina: Lane,
    t_en_dimd: Lane,
) -> None:
    """Faithful 5/4 Nocturnal Submarine Canopy & STFT Spectral Rain (S1 & S6 coda)."""
    for bar in range(bars_54):
        b0 = start + bar * 5
        ch = LYDIAN_CHORDS[bar % len(LYDIAN_CHORDS)]

        if bar % 2 == 0:
            t_sp_blur.seek(b0)
            t_sp_blur.add(ch, 9.5, 0.54)
            t_en_solina.seek(b0)
            t_en_solina.add(ch, 9.5, 0.44)
        if bar % 3 == 0:
            t_bio_whale.seek(b0)
            t_bio_whale.add("F#2" if bar % 6 == 0 else "C#2", 14.0, 0.52)
        if bar % 2 == 1:
            t_bio_brook.seek(b0)
            t_bio_brook.add("C#4" if bar % 4 == 1 else "F#4", 4.5, 0.50)
            t_bio_bird.seek(b0 + 1.5)
            t_bio_bird.add("A#5" if bar % 4 == 1 else "C#6", 2.0, 0.42)

        t_en_dimd.seek(b0 + 0.5)
        t_en_dimd.add("F#4" if bar % 2 == 0 else "C5", 2.0, 0.48)

    t_ms_cello.seek(start + 5)
    t_ms_cello.seq(CANOPY_54)
    if bars_54 >= 10:
        t_ms_cello.seek(start + 30)
        t_ms_cello.seq(CANOPY_54)


def write_s2_dnb(
    start: int,
    bars_44: int,
    t_kick: Lane,
    t_snare: Lane,
    t_cy_hihat: Lane,
    t_cy_ride: Lane,
    t_cy_crash: Lane,
    t_cy_china: Lane,
    t_cy_splash: Lane,
    t_fm_ym2612: Lane,
    t_fm_opz: Lane,
    t_fl_tzf: Lane,
    t_fl_jet: Lane,
    t_sg_trance: Lane,
    t_sg_poly: Lane,
    t_en_juno: Lane,
) -> None:
    """Faithful 160 BPM Liquid Drum-&-Bass (S2 & S5 return)."""
    for bar in range(bars_44):
        b0 = start + bar * 4
        r = LYDIAN_BASS[(bar // 2) % len(LYDIAN_BASS)]
        ch = LYDIAN_CHORDS[(bar // 2) % len(LYDIAN_CHORDS)]

        # Classic 160 bpm two-step / Amen liquid DnB kick & snare
        t_kick.seek(b0)
        t_kick.seq([("F#1", 0.5, 0.94), ("R", 2.0, None), ("F#1", 0.5, 0.90), ("R", 1.0, None)])
        t_snare.seek(b0)
        t_snare.seq([("R", 1.0, None), ("C#3", 0.5, 0.90), ("R", 1.5, None), ("C#3", 0.5, 0.86), ("C#3", 0.5, 0.62 if bar % 2 == 1 else 0.0)])

        # Live foot-pedal B20 bronze hi-hat 8th/16th groove
        t_cy_hihat.seek(b0)
        for s in range(8):
            t_cy_hihat.add("A3", 0.5, 0.84 if s in (0, 2, 4, 6) else 0.66)

        # 22" Turkish jazz ride bell/edge on alternate 4-bar phrases
        if (bar // 4) % 2 == 1:
            t_cy_ride.seek(b0)
            t_cy_ride.seq([("A3", 1.0, 0.78), ("A3", 0.5, 0.64), ("A3", 1.0, 0.76), ("A3", 0.5, 0.62), ("A3", 1.0, 0.74)])

        # Crash / China / Splash punctuation at phrase heads
        if bar % 8 == 0:
            t_cy_crash.seek(b0)
            t_cy_crash.add("A3", 2.0, 0.86)
        if bar % 8 == 4:
            t_cy_splash.seek(b0)
            t_cy_splash.add("A3", 1.0, 0.80)
        if bar % 16 == 15:
            t_cy_china.seek(b0 + 3.0)
            t_cy_china.add("A3", 1.0, 0.84)

        # Sega Genesis YM2612 snarling DnB FM bassline
        t_fm_ym2612.seek(b0)
        t_fm_ym2612.seq([(r, 1.5, 0.90), ("R", 0.5, None), (r, 1.0, 0.84), ("C#2" if bar % 2 == 1 else r, 1.0, 0.82)])

        # Through-zero tape flanged liquid chords (4-bar swells)
        if bar % 4 == 0:
            t_fl_tzf.seek(b0)
            t_fl_tzf.add(ch, 15.0, 0.66)
            t_sg_trance.seek(b0)
            t_sg_trance.add(ch, 15.0, 0.62)
            t_en_juno.seek(b0)
            t_en_juno.add(ch, 15.0, 0.56)
        if bar % 8 == 4:
            t_fl_jet.seek(b0)
            t_fl_jet.add(ch, 14.0, 0.58)
            t_sg_poly.seek(b0)
            t_sg_poly.add(ch, 14.0, 0.58)

    # OPZ TX81Z singing Canopy lead soaring over the 160 bpm liquid break
    t_fm_opz.seek(start + 16)
    t_fm_opz.seq(CANOPY_DNB)
    if bars_44 >= 24:
        t_fm_opz.seek(start + 48)
        t_fm_opz.seq(CANOPY_DNB)
        t_fm_opz.seek(start + 88)
        t_fm_opz.seq(CANOPY_DNB)
    if bars_44 >= 36:
        t_fm_opz.seek(start + 128)
        t_fm_opz.seq(CANOPY_DNB)


def build_song() -> dict:
    # 1. BIO (5 modes inline)
    t_bio_brook = Lane()
    t_bio_whale = Lane()
    t_bio_bird = Lane()
    t_bio_cicada = Lane()
    t_bio_hearth = Lane()

    # 2. MICROSOUND (5 modes via patches microsound-*)
    t_ms_cello = Lane()
    t_ms_choir = Lane()
    t_ms_tape = Lane()
    t_ms_metal = Lane()

    # 3. CYMBAL (5 modes via patches cymbal-*)
    t_cy_hihat = Lane()
    t_cy_ride = Lane()
    t_cy_crash = Lane()
    t_cy_china = Lane()
    t_cy_splash = Lane()

    # 4. FMCHIP (5 modes inline: ym2612, opz, ym2151, opl2, opna)
    t_fm_ym2612 = Lane()
    t_fm_opz = Lane()
    t_fm_ym2151 = Lane()
    t_fm_opl2 = Lane()
    t_fm_opna = Lane()

    # 5. FLANGER (5 modes via patches flanger-*)
    t_fl_tzf = Lane()
    t_fl_jet = Lane()
    t_fl_mistress = Lane()
    t_fl_ada = Lane()
    t_fl_chord = Lane()

    # 6. SPECTRA (5 modes via patches spectra-*, spectra-blur also uses microsound-glass!)
    t_sp_blur = Lane()
    t_sp_sieve = Lane()
    t_sp_robot = Lane()
    t_sp_contrast = Lane()
    t_sp_stretch = Lane()

    # 7. STEPGATE (5 modes inline)
    t_sg_trance = Lane()
    t_sg_poly = Lane()
    t_sg_chop = Lane()
    t_sg_dub = Lane()
    t_sg_shim = Lane()

    # 8. ENSEMBLE (5 modes inline: solina, dimd, juno, ce1, trichorus)
    t_en_solina = Lane()
    t_en_dimd = Lane()
    t_en_juno = Lane()
    t_en_ce1 = Lane()
    t_en_tri = Lane()

    # Clean DnB & 7/8 kick/snare anchor
    t_kick = Lane()
    t_snare = Lane()

    # =========================================================================
    # S1 (0..60b @ 72 bpm 5/4): Nocturnal 5/4 Submarine Canopy & STFT Spectral Rain
    # =========================================================================
    write_s1_canopy(B_S1, 12, t_bio_brook, t_bio_whale, t_bio_bird, t_sp_blur, t_ms_cello, t_en_solina, t_en_dimd)

    # =========================================================================
    # S2 (60..220b @ 160 bpm 4/4): 160 BPM Liquid Jungle Bronze & Through-Zero Flanger
    # =========================================================================
    write_s2_dnb(
        B_S2, 40,
        t_kick, t_snare, t_cy_hihat, t_cy_ride, t_cy_crash, t_cy_china, t_cy_splash,
        t_fm_ym2612, t_fm_opz, t_fl_tzf, t_fl_jet, t_sg_trance, t_sg_poly, t_en_juno,
    )

    # =========================================================================
    # S3 (220..332b @ 116 bpm 7/8, 32 bars of 3.5b): Arcade Math-Funk & STFT Sieve
    # =========================================================================
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        r = LYDIAN_BASS[bar % len(LYDIAN_BASS)]
        ch = LYDIAN_CHORDS[bar % len(LYDIAN_CHORDS)]

        # 7/8 (2 + 2 + 3 eighths) crisp arcade math-rock drum & YM2612 groove
        t_kick.seek(b0)
        t_kick.seq([("F#1", 0.5, 0.92), ("R", 1.5, None), ("F#1", 0.5, 0.88), ("R", 1.0, None)])
        t_snare.seek(b0)
        t_snare.seq([("R", 1.0, None), ("C#3", 0.5, 0.88), ("R", 1.0, None), ("C#3", 0.5, 0.86), ("R", 0.5, None)])
        t_cy_hihat.seek(b0)
        for s in range(7):
            t_cy_hihat.add("A3", 0.5, 0.80 if s in (0, 2, 4) else 0.62)

        t_fm_ym2612.seek(b0)
        t_fm_ym2612.seq([(r, 1.0, 0.86), (r, 1.0, 0.82), (r, 1.5, 0.88)])

        # Electric Mistress & A/DA hollow jet + Flanger Chord metallic accents
        t_fl_mistress.seek(b0)
        t_fl_mistress.add(ch, 3.0, 0.68)
        if bar % 2 == 1:
            t_fl_ada.seek(b0)
            t_fl_ada.add("F#3,C#4", 3.0, 0.64)
            t_fl_chord.seek(b0 + 2.0)
            t_fl_chord.add("C#4", 1.0, 0.66)

        # Arcade OPL2 & OPNA arps + Stepgate Chopper/Dub + CE-1/Trichorus
        t_fm_opl2.seek(b0)
        t_fm_opl2.seq([("F#4", 0.5, 0.72), ("A#4", 0.5, 0.68), ("C5", 0.5, 0.76), ("C#5", 0.5, 0.72), ("A#4", 0.5, 0.70), ("G#4", 0.5, 0.68), ("F#4", 0.5, 0.70)])
        if bar % 2 == 0:
            t_fm_opna.seek(b0)
            t_fm_opna.add(ch, 3.0, 0.62)
            t_sg_chop.seek(b0)
            t_sg_chop.add(ch, 3.0, 0.60)
            t_en_ce1.seek(b0)
            t_en_ce1.add(ch, 3.0, 0.56)
        else:
            t_sg_dub.seek(b0)
            t_sg_dub.add(ch, 3.0, 0.60)
            t_en_tri.seek(b0)
            t_en_tri.add(ch, 3.0, 0.56)

        # STFT Spectra Sieve, Robot & Stretch + Metallic Microsound + Bio Cicada pulse
        if bar % 4 == 0:
            t_sp_sieve.seek(b0)
            t_sp_sieve.add("F#3,C#4", 6.5, 0.66)
            t_bio_cicada.seek(b0)
            t_bio_cicada.add("F#5", 3.0, 0.42)
        if bar % 4 == 2:
            t_sp_robot.seek(b0)
            t_sp_robot.add("F#3,A#3", 3.0, 0.64)
            t_sp_stretch.seek(b0 + 3.5)
            t_sp_stretch.add("C#4,F#4", 3.0, 0.66)
            t_ms_metal.seek(b0)
            t_ms_metal.add("A#4", 2.5, 0.58)

    # YM2151 arcade stereo lead playing Canopy 7/8 phrases
    for phrase_off in (7.0, 35.0, 63.0, 91.0):
        t_fm_ym2151.seek(B_S3 + phrase_off)
        t_fm_ym2151.seq(CANOPY_78)

    # =========================================================================
    # S4 (332..362b @ 72 bpm 5/4, 6 bars): Hushed Hearth, Granular Choir & STFT Whisper
    # =========================================================================
    t_bio_hearth.seek(B_S4)
    t_bio_hearth.add("F#2", 29.0, 0.42)
    for bar in range(6):
        b0 = B_S4 + bar * 5
        ch = LYDIAN_CHORDS[bar % len(LYDIAN_CHORDS)]
        if bar % 2 == 0:
            t_ms_choir.seek(b0)
            t_ms_choir.add(ch, 9.5, 0.34)
            t_sp_contrast.seek(b0)
            t_sp_contrast.add(ch, 9.5, 0.36)
        else:
            t_ms_tape.seek(b0)
            t_ms_tape.add(ch, 4.5, 0.34)
            t_sg_shim.seek(b0)
            t_sg_shim.add(ch, 4.5, 0.32)

    # =========================================================================
    # S5 (362..410b @ 160 bpm 4/4, 12 bars): Faithful Liquid Jungle Return
    # =========================================================================
    write_s2_dnb(
        B_S5, 12,
        t_kick, t_snare, t_cy_hihat, t_cy_ride, t_cy_crash, t_cy_china, t_cy_splash,
        t_fm_ym2612, t_fm_opz, t_fl_tzf, t_fl_jet, t_sg_trance, t_sg_poly, t_en_juno,
    )

    # =========================================================================
    # S6 (410..440b @ 72 bpm 5/4, 6 bars): Faithful 5/4 Submarine & Glass Canopy Coda
    # =========================================================================
    write_s1_canopy(B_S6, 6, t_bio_brook, t_bio_whale, t_bio_bird, t_sp_blur, t_ms_cello, t_en_solina, t_en_dimd)

    # =========================================================================
    # Live continuous automation curves across ALL EIGHT live z85 engines!
    # =========================================================================
    hh_open_pts = [(60, 0.05), (92, 0.78), (96, 0.06), (140, 0.88), (144, 0.08), (188, 0.82), (220, 0.12), (276, 0.55), (362, 0.08), (394, 0.86), (408, 0.10)]
    ride_pos_pts = [(76, 0.05), (108, 0.92), (140, 0.10), (172, 0.94), (378, 0.08), (404, 0.92)]
    tzf_man_pts = [(60, 0.18), (92, 0.82), (124, 0.15), (156, 0.85), (188, 0.22), (362, 0.18), (388, 0.82), (408, 0.45)]
    blur_amt_pts = [(0, 0.48), (30, 0.90), (60, 0.65), (410, 0.55), (435, 0.92)]
    ym_idx_pts = [(60, 0.35), (120, 0.88), (180, 0.48), (220, 0.82), (290, 0.45), (362, 0.42), (400, 0.92)]
    sg_gate_pts = [(60, 0.30), (124, 0.82), (188, 0.38), (362, 0.35), (400, 0.85)]
    bio_act_pts = [(0, 0.32), (35, 0.82), (60, 0.45), (410, 0.35), (435, 0.78)]

    return {
        "meta": {
            "title": "Canopy Microsound, Liquid Jungle Bronze & Through-Zero Arcade",
            "artist": "chirpers",
            "album": "Demo Tape",
        },
        "about": (
            "Demo Tape t3 v1 on live z85 pin c90ada0c: F# Lydian 5/4 submarine canopy -> "
            "160 bpm liquid drum-&-bass -> 7/8 arcade math-funk -> hushed hearth valley, "
            "showcasing all eight newly live z85 engines (bio, microsound, cymbal, fmchip, "
            "stepgate, flanger, spectra, ensemble — 40 modes)."
        ),
        "event_stable": True,
        "tempo": [
            {"at": f"{B_S1}b", "bpm": 72, "meter": "5/4"},
            {"at": f"{B_S2}b", "bpm": 160, "meter": "4/4"},
            {"at": f"{B_S3}b", "bpm": 116, "meter": "7/8"},
            {"at": f"{B_S4}b", "bpm": 72, "meter": "5/4"},
            {"at": f"{B_S5}b", "bpm": 160, "meter": "4/4"},
            {"at": f"{B_S6}b", "bpm": 72, "meter": "5/4"},
        ],
        "tracks": [
            # --- 1. BIO (5 modes inline) ---
            {
                "name": "bio_brook", "gain": "-7.5dB", "pan": -0.35,
                "patch": {"synth": {"layers": [{"type": "bio", "bio": {"kind": "brook", "density": 0.72, "spread": 0.80, "activity": {"value": 0.0, "mod": [{"src": "auto.act", "amount": 1.0}]}, "timbre": 0.62, "motion": 0.68}}], "amp": "80ms 0 0.85 600ms"}},
                "auto": {"act": {"points": pts_list(bio_act_pts)}},
                "score": t_bio_brook.finish(),
            },
            {
                "name": "bio_whale", "gain": "-6.5dB", "pan": 0.0,
                "patch": {"synth": {"layers": [{"type": "bio", "bio": {"kind": "whale", "density": 0.55, "spread": 0.78, "activity": 0.58, "timbre": 0.50, "motion": 0.76}}], "amp": "220ms 0 0.86 1200ms"}},
                "score": t_bio_whale.finish(),
            },
            {
                "name": "bio_birdsong", "gain": "-9.0dB", "pan": 0.42,
                "patch": {"synth": {"layers": [{"type": "bio", "bio": {"kind": "birdsong", "density": 0.60, "spread": 0.75, "activity": 0.65, "timbre": 0.68, "motion": 0.74}}], "amp": "20ms 0 0.84 320ms"}},
                "score": t_bio_bird.finish(),
            },
            {
                "name": "bio_cicada", "gain": "-10.5dB", "pan": -0.45,
                "patch": {"synth": {"layers": [{"type": "bio", "bio": {"kind": "cicada", "density": 0.72, "spread": 0.82, "activity": 0.76, "timbre": 0.60, "motion": 0.55}}], "amp": "40ms 0 0.82 320ms"}},
                "score": t_bio_cicada.finish(),
            },
            {
                "name": "bio_hearth", "gain": "-9.5dB", "pan": 0.0,
                "patch": {"synth": {"layers": [{"type": "bio", "bio": {"kind": "hearth", "density": 0.64, "spread": 0.74, "activity": 0.56, "timbre": 0.52, "motion": 0.48}}], "amp": "180ms 0 0.84 900ms"}},
                "score": t_bio_hearth.finish(),
            },

            # --- 2. MICROSOUND (4 dedicated tracks + glass via spectra-blur!) ---
            {"name": "ms_cello", "gain": "-5.5dB", "pan": -0.18, "patch": "microsound-cello", "score": t_ms_cello.finish()},
            {"name": "ms_choir", "gain": "-7.5dB", "pan": 0.0, "patch": "microsound-choir", "score": t_ms_choir.finish()},
            {"name": "ms_tape", "gain": "-8.0dB", "pan": 0.24, "patch": "microsound-tape", "score": t_ms_tape.finish()},
            {"name": "ms_metal", "gain": "-8.0dB", "pan": -0.32, "patch": "microsound-metal", "score": t_ms_metal.finish()},

            # --- 3. CYMBAL (5 modes via library patches cymbal-*) ---
            {
                "name": "cy_hihat_pedal", "gain": "-6.2dB", "pan": -0.26,
                "patch": {
                    "extends": "cymbal-hihat",
                    "synth": {
                        "layers": [{
                            "type": "cymbal",
                            "cymbal": {
                                "kind": "hihat",
                                "open": {"value": 0.0, "mod": [{"src": "auto.op", "amount": 1.0}]},
                                "pos": 0.55, "shimmer": 0.58, "size": 0.44, "stick": 0.74, "trash": 0.24,
                            },
                        }],
                        "amp": "1ms 0 1 560ms",
                    },
                },
                "auto": {"op": {"points": pts_list(hh_open_pts)}},
                "score": t_cy_hihat.finish(),
            },
            {
                "name": "cy_ride_sizzle", "gain": "-7.0dB", "pan": 0.34,
                "patch": {
                    "extends": "cymbal-ride",
                    "synth": {
                        "layers": [{
                            "type": "cymbal",
                            "cymbal": {
                                "kind": "ride", "open": 0.90,
                                "pos": {"value": 0.0, "mod": [{"src": "auto.pos", "amount": 1.0}]},
                                "shimmer": 0.72, "size": 0.66, "stick": 0.78, "trash": 0.26,
                            },
                        }],
                        "amp": "1ms 0 1 950ms",
                    },
                },
                "auto": {"pos": {"points": pts_list(ride_pos_pts)}},
                "score": t_cy_ride.finish(),
            },
            {"name": "cy_crash", "gain": "-7.5dB", "pan": -0.38, "patch": "cymbal-crash", "score": t_cy_crash.finish()},
            {"name": "cy_china", "gain": "-8.0dB", "pan": 0.42, "patch": "cymbal-china", "score": t_cy_china.finish()},
            {"name": "cy_splash", "gain": "-8.0dB", "pan": 0.22, "patch": "cymbal-splash", "score": t_cy_splash.finish()},

            # --- 4. FMCHIP (5 modes inline) ---
            {
                "name": "fm_ym2612_bass", "gain": "-2.5dB", "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "fmchip",
                            "fmchip": {
                                "kind": "ym2612", "dac_grit": 0.48, "spread": 0.25,
                                "index": {"value": 0.0, "mod": [{"src": "auto.idx", "amount": 1.0}]},
                                "feedback": 0.58, "morph": 0.45,
                            },
                        }],
                        "amp": "3ms 0 0.92 140ms",
                    },
                },
                "auto": {"idx": {"points": pts_list(ym_idx_pts)}},
                "score": t_fm_ym2612.finish(),
            },
            {
                "name": "fm_opz_lead", "gain": "-4.5dB", "pan": 0.14,
                "patch": {"synth": {"layers": [{"type": "fmchip", "fmchip": {"kind": "opz", "dac_grit": 0.35, "spread": 0.72, "index": 0.68, "feedback": 0.46, "morph": 0.56}}], "amp": "8ms 0 0.90 280ms"}},
                "score": t_fm_opz.finish(),
            },
            {
                "name": "fm_ym2151_arcade", "gain": "-4.8dB", "pan": -0.18,
                "patch": {"synth": {"layers": [{"type": "fmchip", "fmchip": {"kind": "ym2151", "dac_grit": 0.32, "spread": 0.80, "index": 0.72, "feedback": 0.52, "morph": 0.64}}], "amp": "6ms 0 0.90 240ms"}},
                "score": t_fm_ym2151.finish(),
            },
            {
                "name": "fm_opl2_dos", "gain": "-6.0dB", "pan": 0.32,
                "patch": {"synth": {"layers": [{"type": "fmchip", "fmchip": {"kind": "opl2", "dac_grit": 0.40, "spread": 0.65, "index": 0.66, "feedback": 0.48, "morph": 0.52}}], "amp": "3ms 0 0.88 120ms"}},
                "score": t_fm_opl2.finish(),
            },
            {
                "name": "fm_opna_pc98", "gain": "-7.2dB", "pan": -0.30,
                "patch": {"synth": {"layers": [{"type": "fmchip", "fmchip": {"kind": "opna", "dac_grit": 0.42, "spread": 0.74, "index": 0.58, "feedback": 0.42, "morph": 0.60}}], "amp": "10ms 0 0.86 240ms"}},
                "score": t_fm_opna.finish(),
            },

            # --- 5. FLANGER (5 modes via library patches flanger-*) ---
            {
                "name": "fl_tzf_pad", "gain": "-6.8dB", "pan": 0.0,
                "patch": {
                    "extends": "flanger-tzf",
                    "fx": [{
                        "type": "flanger", "kind": "tzf", "rate": 0.20, "depth": 0.35,
                        "manual": {"value": 0.0, "mod": [{"src": "auto.man", "amount": 1.0}]},
                        "feedback": 0.56, "spread": 0.78, "warmth": 0.38, "mix": 0.90,
                    }],
                },
                "auto": {"man": {"points": pts_list(tzf_man_pts)}},
                "score": t_fl_tzf.finish(),
            },
            {"name": "fl_jet_swoop", "gain": "-7.8dB", "pan": 0.0, "patch": "flanger-jet", "score": t_fl_jet.finish()},
            {"name": "fl_mistress", "gain": "-7.2dB", "pan": -0.24, "patch": "flanger-mistress", "score": t_fl_mistress.finish()},
            {"name": "fl_ada_hollow", "gain": "-7.8dB", "pan": 0.28, "patch": "flanger-ada", "score": t_fl_ada.finish()},
            {"name": "fl_chord_comb", "gain": "-7.8dB", "pan": -0.34, "patch": "flanger-chord", "score": t_fl_chord.finish()},

            # --- 6. SPECTRA (5 modes via library patches spectra-*) ---
            {
                "name": "sp_blur_glass", "gain": "-5.2dB", "pan": 0.0,
                "patch": {
                    "extends": "spectra-blur",
                    "fx": [{
                        "type": "spectra", "kind": "blur",
                        "amount": {"value": 0.0, "mod": [{"src": "auto.amt", "amount": 1.0}]},
                        "tune": 0.55, "tilt": 0.18, "spread": 0.84, "feedback": 0.72, "mix": 0.94,
                    }],
                },
                "auto": {"amt": {"points": pts_list(blur_amt_pts)}},
                "score": t_sp_blur.finish(),
            },
            {"name": "sp_sieve_bell", "gain": "-7.2dB", "pan": 0.26, "patch": "spectra-sieve", "score": t_sp_sieve.finish()},
            {"name": "sp_robot_glass", "gain": "-7.5dB", "pan": -0.28, "patch": "spectra-robot", "score": t_sp_robot.finish()},
            {"name": "sp_contrast_whisp", "gain": "-7.2dB", "pan": 0.0, "patch": "spectra-contrast", "score": t_sp_contrast.finish()},
            {"name": "sp_stretch_warp", "gain": "-7.2dB", "pan": 0.30, "patch": "spectra-stretch", "score": t_sp_stretch.finish()},

            # --- 7. STEPGATE (5 modes inline) ---
            {
                "name": "sg_trance_dnb", "gain": "-7.2dB", "pan": 0.0,
                "patch": {
                    "synth": {"layers": [{"type": "osc", "wave": "saw", "level": 0.60}], "filters": [{"kind": "lp", "cutoff": "2800Hz", "q": 1.2}], "amp": "20ms 0 0.86 300ms"},
                    "fx": [{"type": "stepgate", "kind": "trance", "rate": 0.58, "gate": {"value": 0.0, "mod": [{"src": "auto.gt", "amount": 1.0}]}, "filter": 0.65, "swing": 0.12, "spread": 0.84, "mix": 0.90}],
                },
                "auto": {"gt": {"points": pts_list(sg_gate_pts)}},
                "score": t_sg_trance.finish(),
            },
            {
                "name": "sg_poly_dnb", "gain": "-7.8dB", "pan": 0.0,
                "patch": {
                    "synth": {"layers": [{"type": "osc", "wave": "saw", "level": 0.56}], "filters": [{"kind": "lp", "cutoff": "2400Hz", "q": 1.4}], "amp": "20ms 0 0.86 300ms"},
                    "fx": ["stepgate kind=polyrhythm rate=0.62 gate=0.55 filter=0.60 swing=0.10 spread=0.88 mix=0.90"],
                },
                "score": t_sg_poly.finish(),
            },
            {
                "name": "sg_chopper_78", "gain": "-8.0dB", "pan": 0.0,
                "patch": {
                    "synth": {"layers": [{"type": "osc", "wave": "saw", "level": 0.56}], "filters": [{"kind": "lp", "cutoff": "2200Hz", "q": 1.3}], "amp": "10ms 0 0.86 220ms"},
                    "fx": ["stepgate kind=chopper rate=0.52 gate=0.45 filter=0.62 swing=0.05 spread=0.78 mix=0.88"],
                },
                "score": t_sg_chop.finish(),
            },
            {
                "name": "sg_dub_78", "gain": "-8.0dB", "pan": 0.0,
                "patch": {
                    "synth": {"layers": [{"type": "epiano", "epiano": {"kind": "rhodes", "bark": 0.32, "bell": 0.55, "trem": 0.0}}], "amp": "12ms 0 0.86 260ms"},
                    "fx": ["stepgate kind=dub rate=0.46 gate=0.52 filter=0.68 swing=0.22 spread=0.80 mix=0.88"],
                },
                "score": t_sg_dub.finish(),
            },
            {
                "name": "sg_shimmer_val", "gain": "-8.5dB", "pan": 0.0,
                "patch": {
                    "synth": {"layers": [{"type": "osc", "wave": "tri", "level": 0.62}], "amp": "40ms 0 0.86 420ms"},
                    "fx": ["stepgate kind=shimmer rate=0.32 gate=0.75 filter=0.55 swing=0.10 spread=0.85 mix=0.90"],
                },
                "score": t_sg_shim.finish(),
            },

            # --- 8. ENSEMBLE (5 modes inline: solina, dimd, juno, ce1, trichorus) ---
            {
                "name": "en_solina_pad", "gain": "-7.2dB", "pan": 0.0,
                "patch": {
                    "synth": {"layers": [{"type": "osc", "wave": "saw", "level": 0.55}], "filters": [{"kind": "lp", "cutoff": "2200Hz", "q": 1.0}], "amp": "90ms 0 0.86 680ms"},
                    "fx": ["ensemble kind=solina rate=0.44 depth=0.76 tone=0.70 spread=0.88 warmth=0.42 mix=0.88"],
                },
                "score": t_en_solina.finish(),
            },
            {
                "name": "en_dimd_bell", "gain": "-7.0dB", "pan": 0.0,
                "patch": {
                    "synth": {"layers": [{"type": "epiano", "epiano": {"kind": "rhodes", "bark": 0.18, "bell": 0.68, "trem": 0.0}}], "amp": "16ms 0 0.86 460ms"},
                    "fx": ["ensemble kind=dimd rate=0.38 depth=0.68 tone=0.78 spread=0.92 warmth=0.32 mix=0.84"],
                },
                "score": t_en_dimd.finish(),
            },
            {
                "name": "en_juno_dnb", "gain": "-7.8dB", "pan": 0.0,
                "patch": {
                    "synth": {"layers": [{"type": "osc", "wave": "saw", "level": 0.56}], "filters": [{"kind": "lp", "cutoff": "2600Hz", "q": 1.1}], "amp": "25ms 0 0.86 360ms"},
                    "fx": ["ensemble kind=juno rate=0.48 depth=0.74 tone=0.72 spread=0.86 warmth=0.38 mix=0.86"],
                },
                "score": t_en_juno.finish(),
            },
            {
                "name": "en_ce1_78", "gain": "-8.0dB", "pan": 0.0,
                "patch": {
                    "synth": {"layers": [{"type": "epiano", "epiano": {"kind": "wurli", "bark": 0.36, "bell": 0.48, "trem": 0.0}}], "amp": "10ms 0 0.86 240ms"},
                    "fx": ["ensemble kind=ce1 rate=0.42 depth=0.72 tone=0.68 spread=0.82 warmth=0.48 mix=0.86"],
                },
                "score": t_en_ce1.finish(),
            },
            {
                "name": "en_trichorus_78", "gain": "-8.0dB", "pan": 0.0,
                "patch": {
                    "synth": {"layers": [{"type": "pluck", "decay": "1.2s", "bright": 0.68}], "amp": "6ms 0 0.86 280ms"},
                    "fx": ["ensemble kind=trichorus rate=0.46 depth=0.74 tone=0.74 spread=0.90 warmth=0.36 mix=0.86"],
                },
                "score": t_en_tri.finish(),
            },

            # --- CLEAN 160 BPM DNB & 7/8 KICK/SNARE ANCHOR ---
            {
                "name": "kick", "gain": "-1.5dB", "pan": 0.0,
                "patch": {"synth": {"layers": [{"type": "drum", "decay": "360ms", "sweep": 1.9}], "amp": "1ms 0 1 320ms"}},
                "score": t_kick.finish(),
            },
            {
                "name": "snare", "gain": "-4.0dB", "pan": 0.04,
                "patch": {"synth": {"layers": [{"type": "snare", "snare": {"kind": "snare", "wires": 0.80, "shell": 0.72, "damp": 0.24}}], "amp": "1ms 0 1 200ms"}},
                "score": t_snare.finish(),
            },
        ],
        "master": {
            "gain": "0.0dB",
            "fx": [
                "gain gain=-4.0dB",
                "filter kind=hp cutoff=32Hz",
                "aura kind=pultec warmth=0.46 amount=0.36 freq=80Hz mix=0.44",
                "aura kind=iron warmth=0.40 amount=0.30 freq=160Hz mix=0.36",
                "filter kind=lowshelf cutoff=260Hz gain=2.4dB",
                "filter kind=highshelf cutoff=2800Hz gain=-4.2dB",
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
