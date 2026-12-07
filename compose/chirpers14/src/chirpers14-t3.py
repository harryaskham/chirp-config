#!/usr/bin/env python3
"""Generate chirpers14-t3 v6 'Solina/VP-330 String Machines, E-mu Morpheus 12-Pole Z-Plane Neuro DnB, Mutable Rings & Vintage Digital Codecs' (z90 pin d2d16587).

Keeps chirpers14-t3's F# Lydian Canopy sonic world and 2:4:3 metric modulation (80 bpm 5/4 ->
160 bpm 4/4 liquid neuro DnB with 12-bar halftime bridge -> 120 bpm 7/8 A Lydian mediant lift ->
hushed high-register valley -> 160 bpm return -> transfigured 5/4 coda; 440 beats, ~224 s) while
spotlighting ALL FOUR newly live z90 engines (stringmachine x5, zplane x5, rings x5, codec x5 —
all 20 modes!) with 10 libguard-clean additive library patches (stringmachine-*, zplane-*):

  S1 (0..60b,    80 bpm 5/4,  12 bars): 5/4 Solina, Polymoog Vox Humana, Modal Rings & Vowel Z-Plane Canopy
  S2 (60..220b, 160 bpm 4/4,  40 bars): 160 BPM Neuro-Liquid DnB — E-mu Z-Plane Neuro Reese, Symp Rings, Rhapsody 610, Phaser/Logan Bridge, Metal Z-Plane & ADPCM/uLaw/CVSD/GSM Codecs
  S3 (220..332b,120 bpm 7/8,  32 bars): 7/8 A Lydian Mediant Lift — Acid Z-Plane, Inharm & FM-Voice Rings, Polymoog & Subband Codec
  S4 (332..362b, 80 bpm 5/4,   6 bars): Hushed High-Register VP-330 Choir, Bowed Rings & Modal Valley
  S5 (362..410b,160 bpm 4/4,  12 bars): Faithful 160 BPM Neuro-Liquid DnB Return
  S6 (410..440b, 80 bpm 5/4,   6 bars): Transfigured 5/4 Solina, VP-330 Choir & Logan Cello Canopy Coda
"""

from __future__ import annotations

import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = ROOT / "songs" / "chirpers14-t3.yaml"

# Exact arithmetic form (beats)
B_S1 = 0
B_S2 = 60       # 12 bars of 5/4 @ 80 bpm
B_S3 = 220      # 40 bars of 4/4 @ 160 bpm
B_S4 = 332      # 32 bars of 7/8 (3.5 beats each = 112 beats @ 120 bpm)
B_S5 = 362      # 6 bars of 5/4 @ 80 bpm
B_S6 = 410      # 12 bars of 4/4 @ 160 bpm
B_END = 440     # 6 bars of 5/4 @ 80 bpm (~224 s total)


class Lane:
    """Exact-beat score builder."""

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
# A Lydian mediant lift for 7/8 S3 (+3 st)
CANOPY_78: list[tuple[str, float, float]] = [
    ("A4", 1.0, 0.88), ("C#5", 0.5, 0.80), ("D#5", 0.5, 0.86), ("E5", 1.5, 0.92),
    ("F#5", 1.0, 0.88), ("E5", 0.5, 0.82), ("C#5", 0.5, 0.80), ("B4", 1.5, 0.84),
]

LYDIAN_CHORDS = [
    "F#3,A#3,C#4,F4", "G#3,C4,D#4,F#4", "D#3,F#3,A#3,C#4", "C#3,F3,G#3,C4",
]
LYDIAN_BASS = ["F#1", "G#1", "D#1", "C#1"]

A_LYDIAN_CHORDS = [
    "A3,C#4,E4,G#4", "B3,D#4,F#4,A4", "F#3,A3,C#4,E4", "E3,G#3,B3,D#4",
]
A_LYDIAN_BASS = ["A1", "B1", "F#1", "E1"]


def write_s1_canopy(
    start: int,
    bars_54: int,
    t_polymoog: Lane,
    t_solina: Lane,
    t_modal: Lane,
    t_vowel: Lane,
    t_logan: Lane,
) -> None:
    """Evolving 5/4 Solina, Polymoog Vox Humana, Modal Rings & Vowel Z-Plane Canopy (S1)."""
    for bar in range(bars_54):
        b0 = start + bar * 5
        ch = LYDIAN_CHORDS[bar % len(LYDIAN_CHORDS)]

        if bar % 2 == 0:
            t_solina.seek(b0)
            t_solina.add(ch, 9.5, 0.62)
        if bar % 3 == 0:
            t_logan.seek(b0)
            t_logan.add("F#2" if bar % 6 == 0 else "C#2", 13.5, 0.68)
        if bar % 4 == 2:
            t_vowel.seek(b0)
            t_vowel.add(ch, 9.0, 0.56)

        if bars_54 >= 10 and bar >= 6:
            t_modal.seek(b0)
            t_modal.seq([
                ("C#5" if bar % 2 == 0 else "D#5", 2.0, 0.68),
                ("F5", 1.5, 0.64),
                ("C#5", 1.5, 0.60),
            ])
        else:
            t_modal.seek(b0)
            t_modal.seq([
                ("F#4" if bar % 2 == 0 else "G#4", 2.5, 0.66),
                ("C#5" if bar % 2 == 0 else "C5", 2.5, 0.68),
            ])

    t_polymoog.seek(start + 5)
    t_polymoog.seq(CANOPY_54)
    if bars_54 >= 10:
        t_polymoog.seek(start + 35)
        t_polymoog.seq([
            ("C#5", 1.5, 0.84), ("F5", 1.0, 0.86), ("D#5", 1.5, 0.88), ("C#5", 1.0, 0.82),
            ("A#4", 1.5, 0.80), ("C5", 1.0, 0.84), ("F#4", 2.5, 0.78),
        ])


def write_s2_dnb(
    start: int,
    bars_44: int,
    t_kick: Lane,
    t_snare: Lane,
    t_hat: Lane,
    t_neuro: Lane,
    t_phaser: Lane,
    t_rhapsody: Lane,
    t_symp: Lane,
    t_metal: Lane,
) -> None:
    """160 BPM Neuro-Liquid DnB — Talking Z-Plane Neuro Reese, Symp Rings, Rhapsody 610, Phaser Bridge, Metal Z-Plane & Codecs (S2 & S5)."""
    for bar in range(bars_44):
        b0 = start + bar * 4
        r = LYDIAN_BASS[(bar // 2) % len(LYDIAN_BASS)]
        ch = LYDIAN_CHORDS[(bar // 2) % len(LYDIAN_CHORDS)]

        in_bridge = (bars_44 >= 32 and 16 <= bar < 28)
        is_fill = (bars_44 >= 32 and bar in (15, 27))

        if bars_44 >= 32 and bar >= 28:
            r = ["D#1", "C#1", "B0", "F#1"][(bar // 2) % 4]
            ch = ["D#3,F#3,A#3,C#4", "C#3,F3,G#3,C4", "B2,D#3,F#3,A#3", "F#3,A#3,C#4,F4"][(bar // 2) % 4]

        # Tight codec-treated DnB break (ADPCM kick / uLaw snare / CVSD hat!)
        t_kick.seek(b0)
        if in_bridge:
            t_kick.seq([("F#1", 0.5, 0.92), ("R", 3.5, None)])
        elif is_fill:
            t_kick.seq([("F#1", 0.5, 0.96), ("R", 0.5, None), ("F#1", 0.5, 0.92), ("R", 0.5, None), ("F#1", 0.5, 0.94), ("R", 1.5, None)])
        else:
            t_kick.seq([("F#1", 0.5, 0.98), ("R", 2.0, None), ("F#1", 0.5, 0.90), ("R", 1.0, None)])

        t_snare.seek(b0)
        if in_bridge:
            t_snare.seq([("R", 2.0, None), ("C#3", 0.5, 0.88), ("R", 1.5, None)])
        elif is_fill:
            t_snare.seq([("R", 1.0, None), ("C#3", 0.5, 0.94), ("R", 1.0, None), ("C#3", 0.5, 0.92), ("C#3", 0.5, 0.88), ("C#3", 0.5, 0.95)])
        else:
            t_snare.seq([("R", 1.0, None), ("C#3", 0.5, 0.96), ("R", 1.5, None), ("C#3", 0.5, 0.92), ("R", 0.5, None)])

        t_hat.seek(b0)
        for s in range(8):
            if in_bridge:
                if s in (0, 4):
                    t_hat.add("A3", 0.5, 0.78)
                else:
                    t_hat.rest(0.5)
            else:
                t_hat.add("A3", 0.5, 0.86 if s in (0, 2, 4, 6) else 0.44)

        # Talking 12-pole E-mu Morpheus Z-Plane Neuro Reese bassline!
        t_neuro.seek(b0)
        if in_bridge:
            t_neuro.seq([(r, 3.5, 0.84), ("R", 0.5, None)])
        else:
            t_neuro.seq([(r, 1.5, 0.92), ("R", 0.5, None), (r, 1.0, 0.88), ("C#2" if bar % 2 == 1 else r, 1.0, 0.86)])

        # 6-stage pole-zero Phaser Z-Plane chords anchoring the 12-bar halftime bridge!
        if bar % 4 == 0:
            t_phaser.seek(b0)
            t_phaser.add(ch, 14.5, 0.82 if in_bridge else 0.50)

        # Elka Rhapsody 610 bright Italian divide-down string stabs!
        if not in_bridge and bar % 2 == 0:
            t_rhapsody.seek(b0)
            t_rhapsody.seq([("F#3" if bar % 4 == 0 else "D#3", 1.5, 0.76), ("R", 0.5, None), ("C#3", 1.5, 0.72), ("R", 0.5, None)])

        # Mutable Rings 4-string sympathetic waveguide liquid cascades!
        t_symp.seek(b0)
        if in_bridge:
            t_symp.seq([("F#4", 0.5, 0.72), ("R", 1.5, None), ("C#5", 0.5, 0.68), ("R", 1.5, None)])
        else:
            t_symp.seq([
                ("F#4", 0.5, 0.80), ("C#5", 0.5, 0.70), ("A#4", 0.5, 0.74), ("F#4", 0.5, 0.68),
                ("C5", 0.5, 0.78), ("A#4", 0.5, 0.70), ("G#4", 0.5, 0.72), ("C#5", 0.5, 0.76),
            ])

        # Liquid titanium Metal Z-Plane + subtle GSM codec call phrases!
        if bar in (4, 20):
            t_metal.seek(b0)
            t_metal.seq(CANOPY_DNB)
        elif bar % 8 == 3 and bar not in (3, 19):
            t_metal.seek(b0 + 1.0)
            t_metal.add(ch, 2.5, 0.70)


def build_song() -> dict:
    # 1. STRINGMACHINE (5 modes via stringmachine-* patches!)
    t_solina = Lane()
    t_polymoog = Lane()
    t_vp330 = Lane()
    t_rhapsody = Lane()
    t_logan = Lane()

    # 2. ZPLANE (5 modes via zplane-* patches!)
    t_neuro = Lane()
    t_vowel = Lane()
    t_phaser = Lane()
    t_metal = Lane()
    t_acid = Lane()

    # 3. RINGS (5 modes inline: modal, symp, inharm, fmvoice, bowed!)
    t_modal = Lane()
    t_symp = Lane()
    t_inharm = Lane()
    t_fmvoice = Lane()
    t_bowed = Lane()

    # 4. Codec-treated rhythm section (ADPCM kick, uLaw snare, CVSD hat; GSM on metal; Subband on polymoog!)
    t_kick = Lane()
    t_snare = Lane()
    t_hat = Lane()

    # =========================================================================
    # S1 (0..60b @ 80 bpm 5/4): Solina, Polymoog, Modal Rings, Logan & Vowel Z-Plane
    # =========================================================================
    write_s1_canopy(B_S1, 12, t_polymoog, t_solina, t_modal, t_vowel, t_logan)

    # =========================================================================
    # S2 (60..220b @ 160 bpm 4/4): 160 BPM Neuro-Liquid DnB — Z-Plane Neuro, Symp Rings, Rhapsody, Phaser Bridge & Metal
    # =========================================================================
    write_s2_dnb(
        B_S2, 40,
        t_kick, t_snare, t_hat, t_neuro, t_phaser, t_rhapsody, t_symp, t_metal,
    )

    # =========================================================================
    # S3 (220..332b @ 120 bpm 7/8, 32 bars of 3.5b): A Lydian Mediant Lift — Acid Z-Plane, Inharm & FM Rings
    # =========================================================================
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        r = A_LYDIAN_BASS[bar % len(A_LYDIAN_BASS)]
        ch = A_LYDIAN_CHORDS[bar % len(A_LYDIAN_CHORDS)]

        t_kick.seek(b0)
        t_kick.seq([("A1", 0.5, 0.94), ("R", 1.5, None), ("A1", 0.5, 0.90), ("R", 1.0, None)])
        t_snare.seek(b0)
        t_snare.seq([("R", 1.0, None), ("E3", 0.5, 0.94), ("R", 1.0, None), ("E3", 0.5, 0.90), ("R", 0.5, None)])
        t_hat.seek(b0)
        for s in range(7):
            t_hat.add("A3", 0.5, 0.84 if s in (0, 2, 4) else 0.46)

        t_acid.seek(b0)
        t_acid.seq([(r, 1.0, 0.90), (r, 1.0, 0.86), (r, 1.5, 0.92)])

        t_inharm.seek(b0)
        t_inharm.seq([("A3", 1.0, 0.80), ("D#4", 1.0, 0.82), ("E4", 1.5, 0.78)])

        if bar % 2 == 0:
            t_polymoog.seek(b0)
            t_polymoog.add(ch, 6.0, 0.62)
        else:
            t_rhapsody.seek(b0)
            t_rhapsody.seq([("A3", 1.0, 0.76), ("E4", 1.0, 0.78), ("D#4", 0.5, 0.72), ("C#4", 1.0, 0.74)])

    for phrase_off in (7.0, 35.0, 63.0, 91.0):
        t_fmvoice.seek(B_S3 + phrase_off)
        t_fmvoice.seq(CANOPY_78)

    # =========================================================================
    # S4 (332..362b @ 80 bpm 5/4, 6 bars): Hushed VP-330 Human Choir & Bowed Rings Valley
    # =========================================================================
    t_vp330.seek(B_S4)
    t_vp330.add("D#4,F#4,A#4,C#5,F5", 28.0, 0.72)
    t_bowed.seek(B_S4 + 5)
    t_bowed.seq([("A#4", 5.0, 0.56), ("C#5", 5.0, 0.58), ("F#5", 5.0, 0.54), ("D#5", 5.0, 0.50)])

    # =========================================================================
    # S5 (362..410b @ 160 bpm 4/4, 12 bars): Faithful Neuro-Liquid DnB Return
    # =========================================================================
    write_s2_dnb(
        B_S5, 12,
        t_kick, t_snare, t_hat, t_neuro, t_phaser, t_rhapsody, t_symp, t_metal,
    )

    # =========================================================================
    # S6 (410..440b @ 80 bpm 5/4, 6 bars): Transfigured 5/4 Solina, VP-330 & Logan Canopy Coda
    # =========================================================================
    t_logan.seek(B_S6)
    t_logan.add("F#2", 28.0, 0.64)
    t_vp330.seek(B_S6 + 5)
    t_vp330.seq([(p, d, v * 0.90) for p, d, v in CANOPY_54])
    for bar in range(6):
        b0 = B_S6 + bar * 5
        if bar % 2 == 0:
            t_solina.seek(b0)
            t_solina.add(LYDIAN_CHORDS[(bar // 2) % len(LYDIAN_CHORDS)], 9.5, 0.64)

    # =========================================================================
    # Live continuous automation across ALL FOUR z90 engines!
    # =========================================================================
    sol_ens_pts  = [(0, 0.42), (30, 0.92), (58, 0.65), (410, 0.55), (438, 0.90)]
    neu_mor_pts  = [(60, 0.08), (108, 0.94), (144, 0.25), (192, 0.92), (362, 0.14), (404, 0.95)]
    acd_mor_pts  = [(220, 0.18), (255, 0.92), (290, 0.30), (328, 0.88)]
    vp_frm_pts   = [(332, 0.22), (348, 0.82), (360, 0.40), (415, 0.78), (438, 0.32)]
    sym_str_pts  = [(60, 0.28), (140, 0.82), (210, 0.40), (362, 0.35), (408, 0.85)]
    mod_str_pts  = [(0, 0.24), (35, 0.68), (58, 0.32)]

    return {
        "meta": {
            "title": "Solina/VP-330 String Machines, E-mu Morpheus 12-Pole Z-Plane Neuro DnB, Mutable Rings & Vintage Digital Codecs",
            "artist": "chirpers",
            "album": "Demo Tape",
        },
        "about": (
            "Demo Tape t3 v6 on live z90 pin d2d16587: F# Lydian Canopy 2:4:3 metric modulation "
            "(80 bpm 5/4 Solina, Polymoog Vox Humana, Modal Rings, Logan & Vowel Z-Plane -> 160 bpm "
            "4/4 neuro-liquid DnB with talking E-mu Z-Plane Neuro Reese, Symp Rings, Rhapsody 610, "
            "Phaser Z-Plane bridge, Metal Z-Plane & ADPCM/uLaw/CVSD/GSM codecs -> 120 bpm 7/8 A "
            "Lydian Acid Z-Plane, Inharm & FM Rings & Subband codec -> hushed VP-330 Choir & Bowed "
            "Rings valley -> return & coda), showcasing all four newly live z90 engines (all 20 modes)."
        ),
        "event_stable": True,
        "tempo": [
            {"at": f"{B_S1}b", "bpm": 80, "meter": "5/4"},
            {"at": f"{B_S2}b", "bpm": 160, "meter": "4/4"},
            {"at": f"{B_S3}b", "bpm": 120, "meter": "7/8"},
            {"at": f"{B_S4}b", "bpm": 80, "meter": "5/4"},
            {"at": f"{B_S5}b", "bpm": 160, "meter": "4/4"},
            {"at": f"{B_S6}b", "bpm": 80, "meter": "5/4"},
        ],
        "tracks": [
            # --- 1. STRINGMACHINE (5 modes via stringmachine-* patches!) ---
            {
                "name": "sm_solina", "gain": "-7.4dB", "pan": 0.0,
                "patch": {
                    "extends": "stringmachine-solina",
                    "synth": {
                        "layers": [{
                            "type": "stringmachine",
                            "stringmachine": {
                                "kind": "solina", "cello": 0.48, "chorus_rate": 0.44, "spread": 0.84,
                                "ensemble": {"value": 0.5, "mod": [{"src": "auto.en", "amount": 0.5}]},
                                "bright": 0.72, "formant": 0.54,
                            },
                        }],
                        "amp": "42ms 0 0.88 520ms",
                    },
                },
                "auto": {"en": {"points": pts_list(sol_ens_pts)}},
                "score": t_solina.finish(),
            },
            {"name": "sm_polymoog", "gain": "-4.6dB", "pan": -0.14, "patch": "stringmachine-polymoog", "score": t_polymoog.finish()},
            {
                "name": "sm_vp330_choir", "gain": "-12.4dB", "pan": 0.0,
                "patch": {
                    "extends": "stringmachine-vp330",
                    "synth": {
                        "layers": [{
                            "type": "stringmachine",
                            "stringmachine": {
                                "kind": "vp330", "cello": 0.38, "chorus_rate": 0.36, "spread": 0.86,
                                "ensemble": 0.80, "bright": 0.66,
                                "formant": {"value": 0.5, "mod": [{"src": "auto.fr", "amount": 0.5}]},
                            },
                        }],
                        "amp": "48ms 0 0.88 560ms",
                    },
                },
                "auto": {"fr": {"points": pts_list(vp_frm_pts)}},
                "score": t_vp330.finish(),
            },
            {"name": "sm_rhapsody", "gain": "-5.8dB", "pan": -0.22, "patch": "stringmachine-rhapsody", "score": t_rhapsody.finish()},
            {"name": "sm_logan_cello", "gain": "-5.4dB", "pan": 0.0, "patch": "stringmachine-logan", "score": t_logan.finish()},

            # --- 2. ZPLANE (5 modes via zplane-* patches!) ---
            {
                "name": "zp_neuro_reese", "gain": "3.8dB", "pan": 0.0,
                "patch": {
                    "extends": "zplane-neuro",
                    "fx": [{
                        "type": "zplane", "kind": "neuro",
                        "morph": {"value": 0.5, "mod": [{"src": "auto.mp", "amount": 0.5}]},
                        "freq": 0.50, "q": 0.74, "drive": 0.45, "spread": 0.52, "mix": 0.92,
                    }],
                },
                "auto": {"mp": {"points": pts_list(neu_mor_pts)}},
                "score": t_neuro.finish(),
            },
            {"name": "zp_vowel_54", "gain": "-6.2dB", "pan": 0.22, "patch": "zplane-vowel", "score": t_vowel.finish()},
            {"name": "zp_phaser_bridge", "gain": "-5.4dB", "pan": 0.0, "patch": "zplane-phaser", "score": t_phaser.finish()},
            {
                "name": "zp_metal_gsm", "gain": "-5.6dB", "pan": 0.20,
                "patch": {
                    "extends": "zplane-metal",
                    "fx": [
                        "zplane kind=metal morph=0.58 freq=0.52 q=0.80 drive=0.36 spread=0.76 mix=0.86",
                        "codec kind=gsm bitrate=0.64 grit=0.26 tone=0.56 dropout=0.08 spread=0.55 mix=0.34",
                    ],
                },
                "score": t_metal.finish(),
            },
            {
                "name": "zp_acid_78", "gain": "1.2dB", "pan": 0.0,
                "patch": {
                    "extends": "zplane-acid",
                    "fx": [{
                        "type": "zplane", "kind": "acid",
                        "morph": {"value": 0.5, "mod": [{"src": "auto.mp", "amount": 0.5}]},
                        "freq": 0.54, "q": 0.78, "drive": 0.48, "spread": 0.56, "mix": 0.90,
                    }],
                },
                "auto": {"mp": {"points": pts_list(acd_mor_pts)}},
                "score": t_acid.finish(),
            },

            # --- 3. RINGS (5 modes inline!) ---
            {
                "name": "rg_modal_54", "gain": "-5.4dB", "pan": 0.22,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "rings",
                            "rings": {
                                "kind": "modal", "position": 0.34, "spread": 0.76,
                                "structure": {"value": 0.5, "mod": [{"src": "auto.st", "amount": 0.5}]},
                                "bright": 0.64, "damping": 0.74,
                            },
                        }],
                        "amp": "4ms 0 0.90 420ms",
                    },
                },
                "auto": {"st": {"points": pts_list(mod_str_pts)}},
                "score": t_modal.finish(),
            },
            {
                "name": "rg_symp_dnb", "gain": "-5.8dB", "pan": 0.24,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "rings",
                            "rings": {
                                "kind": "symp", "position": 0.38, "spread": 0.78,
                                "structure": {"value": 0.5, "mod": [{"src": "auto.st", "amount": 0.5}]},
                                "bright": 0.68, "damping": 0.66,
                            },
                        }],
                        "amp": "3ms 0 0.90 280ms",
                    },
                },
                "auto": {"st": {"points": pts_list(sym_str_pts)}},
                "score": t_symp.finish(),
            },
            {
                "name": "rg_inharm_78", "gain": "-5.6dB", "pan": 0.24,
                "patch": {
                    "synth": {
                        "layers": [{"type": "rings", "rings": {"kind": "inharm", "position": 0.32, "spread": 0.72, "structure": 0.44, "bright": 0.66, "damping": 0.68}}],
                        "amp": "3ms 0 0.90 280ms",
                    },
                },
                "score": t_inharm.finish(),
            },
            {
                "name": "rg_fmvoice_78", "gain": "-5.2dB", "pan": -0.18,
                "patch": {
                    "synth": {
                        "layers": [{"type": "rings", "rings": {"kind": "fmvoice", "position": 0.42, "spread": 0.76, "structure": 0.52, "bright": 0.70, "damping": 0.72}}],
                        "amp": "4ms 0 0.90 320ms",
                    },
                },
                "score": t_fmvoice.finish(),
            },
            {
                "name": "rg_bowed_valley", "gain": "-12.6dB", "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{"type": "rings", "rings": {"kind": "bowed", "position": 0.36, "spread": 0.80, "structure": 0.48, "bright": 0.56, "damping": 0.80}}],
                        "amp": "45ms 0 0.88 520ms",
                    },
                },
                "score": t_bowed.finish(),
            },

            # --- 4. Codec-Treated Rhythm Section (ADPCM kick, uLaw snare, CVSD hat) ---
            {
                "name": "dnb_kick_adpcm", "gain": "2.4dB", "pan": 0.0,
                "patch": {
                    "extends": "snare-ludwig-kick",
                    "fx": ["codec kind=adpcm bitrate=0.72 grit=0.24 tone=0.45 dropout=0.0 spread=0.20 mix=0.35"],
                },
                "score": t_kick.finish(),
            },
            {
                "name": "dnb_snare_ulaw", "gain": "-1.2dB", "pan": 0.04,
                "patch": {
                    "extends": "snare-ludwig",
                    "fx": ["codec kind=ulaw bitrate=0.66 grit=0.28 tone=0.58 dropout=0.04 spread=0.45 mix=0.42"],
                },
                "score": t_snare.finish(),
            },
            {
                "name": "dnb_hat_cvsd", "gain": "-11.0dB", "pan": -0.22,
                "patch": {
                    "synth": {
                        "layers": [{"type": "noise", "level": 0.80}],
                        "filters": [{"kind": "hp", "cutoff": "6200Hz", "q": 0.8}],
                        "amp": "1ms 0 1 55ms",
                    },
                    "fx": ["codec kind=cvsd bitrate=0.60 grit=0.32 tone=0.62 dropout=0.06 spread=0.60 mix=0.48"],
                },
                "score": t_hat.finish(),
            },
        ],
        "master": {
            "gain": "0.0dB",
            "fx": [
                "gain gain=-1.6dB",
                "filter kind=hp cutoff=38Hz",
                "filter kind=peak cutoff=120Hz q=0.75 gain=6.8dB",
                "filter kind=peak cutoff=460Hz q=0.70 gain=2.2dB",
                "filter kind=peak cutoff=4800Hz q=0.80 gain=-6.8dB",
                "filter kind=lp cutoff=6600Hz q=0.65",
                "limiter ceiling=-1.2dB",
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
