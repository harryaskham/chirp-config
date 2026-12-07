#!/usr/bin/env python3
"""Generate chirpers14-t3 v5 'Roland D-50 Fantasia, JD-800 Glass, Korg Wavestation, 3D Doppler Trajectories & EMT/Lexicon Studio Plates' (z89 pin 6aec0618).

Keeps chirpers14-t3's F# Lydian Canopy sonic world and 2:4:3 metric modulation (80 bpm 5/4 ->
160 bpm 4/4 liquid DnB with 12-bar halftime bridge -> 120 bpm 7/8 A Lydian mediant lift ->
hushed high-register valley -> 160 bpm return -> transfigured 5/4 coda; 440 beats, ~224 s) while
spotlighting ALL THREE newly live z89 engines (lasynth x5, doppler x5, plate x5 — all 15 modes!)
with 10 libguard-clean additive library patches (lasynth-*, doppler-*):

  S1 (0..60b,    80 bpm 5/4,  12 bars): 5/4 D-50 Fantasia, JD-800 Glass, Pendulum Doppler & Lexicon 224X / EMT 140 Canopy
  S2 (60..220b, 160 bpm 4/4,  40 bars): 160 BPM Liquid DnB — Staccato Heaven, Korg Wavestation, Transwave Sub, Flyby/Orbit Doppler & Ecoplate/EMT 240
  S3 (220..332b,120 bpm 7/8,  32 bars): 7/8 A Lydian Mediant Lift — VFX Transwave, JD-800 Glass, Ballistic Bounce Doppler & Quantec
  S4 (332..362b, 80 bpm 5/4,   6 bars): Hushed High-Register Logarithmic Spiral Doppler, Fantasia & Lexicon 224X Valley
  S5 (362..410b,160 bpm 4/4,  12 bars): Faithful 160 BPM Liquid DnB Return
  S6 (410..440b, 80 bpm 5/4,   6 bars): Transfigured 5/4 Fantasia, Pendulum Doppler & EMT 240 Gold-Foil Canopy Coda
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
    t_fantasia: Lane,
    t_jdglass: Lane,
    t_pendulum: Lane,
    t_sub: Lane,
) -> None:
    """Evolving 5/4 D-50 Fantasia, JD-800 Glass, Pendulum Doppler & Lexicon 224X Canopy (S1)."""
    for bar in range(bars_54):
        b0 = start + bar * 5
        ch = LYDIAN_CHORDS[bar % len(LYDIAN_CHORDS)]

        if bar % 2 == 0:
            t_pendulum.seek(b0)
            t_pendulum.add(ch, 9.5, 0.62)
        if bar % 3 == 0:
            t_sub.seek(b0)
            t_sub.add("F#1" if bar % 6 == 0 else "C#1", 13.5, 0.72)

        if bars_54 >= 10 and bar >= 6:
            t_jdglass.seek(b0)
            t_jdglass.seq([
                ("C#5" if bar % 2 == 0 else "D#5", 2.0, 0.68),
                ("F5", 1.5, 0.64),
                ("C#5", 1.5, 0.60),
            ])
        else:
            t_jdglass.seek(b0)
            t_jdglass.seq([
                ("F#4" if bar % 2 == 0 else "G#4", 2.5, 0.64),
                ("C#5" if bar % 2 == 0 else "C5", 2.5, 0.66),
            ])

    t_fantasia.seek(start + 5)
    t_fantasia.seq(CANOPY_54)
    if bars_54 >= 10:
        t_fantasia.seek(start + 35)
        t_fantasia.seq([
            ("C#5", 1.5, 0.84), ("F5", 1.0, 0.86), ("D#5", 1.5, 0.88), ("C#5", 1.0, 0.82),
            ("A#4", 1.5, 0.80), ("C5", 1.0, 0.84), ("F#4", 2.5, 0.78),
        ])


def write_s2_dnb(
    start: int,
    bars_44: int,
    t_kick: Lane,
    t_snare: Lane,
    t_hat: Lane,
    t_trans_bass: Lane,
    t_staccato: Lane,
    t_waveseq: Lane,
    t_flyby: Lane,
    t_orbit: Lane,
) -> None:
    """160 BPM Liquid DnB — Staccato Heaven, Wavestation, Transwave Sub, Flyby/Orbit Doppler & EMT 140/240/Ecoplate (S2 & S5)."""
    for bar in range(bars_44):
        b0 = start + bar * 4
        r = LYDIAN_BASS[(bar // 2) % len(LYDIAN_BASS)]
        ch = LYDIAN_CHORDS[(bar // 2) % len(LYDIAN_CHORDS)]

        in_bridge = (bars_44 >= 32 and 16 <= bar < 28)
        is_fill = (bars_44 >= 32 and bar in (15, 27))

        if bars_44 >= 32 and bar >= 28:
            r = ["D#1", "C#1", "B0", "F#1"][(bar // 2) % 4]
            ch = ["D#3,F#3,A#3,C#4", "C#3,F3,G#3,C4", "B2,D#3,F#3,A#3", "F#3,A#3,C#4,F4"][(bar // 2) % 4]

        # Tight liquid DnB break through Ecoplate II & EMT 140 steel plate!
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

        # Rolling VFX Transwave sub-bassline!
        t_trans_bass.seek(b0)
        if in_bridge:
            t_trans_bass.seq([(r, 3.5, 0.84), ("R", 0.5, None)])
        else:
            t_trans_bass.seq([(r, 1.5, 0.92), ("R", 0.5, None), (r, 1.0, 0.88), ("C#2" if bar % 2 == 1 else r, 1.0, 0.86)])

        # Elliptical Orbit Doppler carrying the 12-bar halftime bridge + sweeping swells!
        if bar % 4 == 0:
            t_orbit.seek(b0)
            t_orbit.add(ch, 14.5, 0.82 if in_bridge else 0.52)

        # D-50 Staccato Heaven syncopated harmonic plucks through EMT 240 gold foil!
        if not in_bridge and bar % 2 == 0:
            t_staccato.seek(b0)
            t_staccato.seq([("F#3" if bar % 4 == 0 else "D#3", 1.5, 0.76), ("R", 0.5, None), ("C#3", 1.5, 0.72), ("R", 0.5, None)])

        # Korg Wavestation 4-step wave-sequencer cascading 160 bpm shimmer!
        t_waveseq.seek(b0)
        if in_bridge:
            t_waveseq.seq([("F#4", 0.5, 0.72), ("R", 1.5, None), ("C#5", 0.5, 0.68), ("R", 1.5, None)])
        else:
            t_waveseq.seq([
                ("F#4", 0.5, 0.80), ("C#5", 0.5, 0.70), ("A#4", 0.5, 0.74), ("F#4", 0.5, 0.68),
                ("C5", 0.5, 0.78), ("A#4", 0.5, 0.70), ("G#4", 0.5, 0.72), ("C#5", 0.5, 0.76),
            ])

        # 3D roadside Flyby Doppler pitch-plunge call phrases!
        if bar in (4, 20):
            t_flyby.seek(b0)
            t_flyby.seq(CANOPY_DNB)
        elif bar % 8 == 3 and bar not in (3, 19):
            t_flyby.seek(b0 + 1.0)
            t_flyby.add(ch, 2.5, 0.70)


def build_song() -> dict:
    # 1. LASYNTH (5 modes via lasynth-* patches, each paired with a distinct Plate kind!)
    t_fantasia = Lane()     # lasynth:fantasia + plate:lex224
    t_staccato = Lane()     # lasynth:staccato + plate:emt240
    t_trans_bass = Lane()   # lasynth:transwave + plate:quantec
    t_waveseq = Lane()      # lasynth:waveseq + plate:ecoplate
    t_jdglass = Lane()      # lasynth:jdglass + plate:emt140

    # 2. DOPPLER (5 modes via doppler-* patches!)
    t_flyby = Lane()        # doppler:flyby
    t_orbit = Lane()        # doppler:orbit + plate:emt240
    t_pendulum = Lane()     # doppler:pendulum + plate:lex224
    t_spiral = Lane()       # doppler:spiral + plate:quantec
    t_bounce = Lane()       # doppler:bounce + plate:ecoplate

    # 3. Rhythm + Sub foundation plated through Ecoplate II / EMT 140 / Quantec!
    t_kick = Lane()
    t_snare = Lane()
    t_hat = Lane()
    t_sub = Lane()

    # =========================================================================
    # S1 (0..60b @ 80 bpm 5/4): D-50 Fantasia, JD-800 Glass, Pendulum & Lexicon 224X
    # =========================================================================
    write_s1_canopy(B_S1, 12, t_fantasia, t_jdglass, t_pendulum, t_sub)

    # =========================================================================
    # S2 (60..220b @ 160 bpm 4/4): 160 BPM Liquid DnB — Staccato, Wavestation, Flyby & Orbit Bridge
    # =========================================================================
    write_s2_dnb(
        B_S2, 40,
        t_kick, t_snare, t_hat, t_trans_bass, t_staccato, t_waveseq, t_flyby, t_orbit,
    )

    # =========================================================================
    # S3 (220..332b @ 120 bpm 7/8, 32 bars of 3.5b): A Lydian Mediant Lift — Transwave, JD-800 & Ballistic Bounce Doppler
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

        t_trans_bass.seek(b0)
        t_trans_bass.seq([(r, 1.0, 0.90), (r, 1.0, 0.86), (r, 1.5, 0.92)])

        t_jdglass.seek(b0)
        t_jdglass.seq([("A3", 1.0, 0.78), ("D#4", 1.0, 0.80), ("E4", 1.5, 0.76)])

        if bar % 2 == 0:
            t_staccato.seek(b0)
            t_staccato.add(ch, 6.0, 0.64)
        else:
            t_waveseq.seek(b0)
            t_waveseq.seq([("A3", 1.0, 0.76), ("E4", 1.0, 0.78), ("D#4", 0.5, 0.72), ("C#4", 1.0, 0.74)])

    for phrase_off in (7.0, 35.0, 63.0, 91.0):
        t_bounce.seek(B_S3 + phrase_off)
        t_bounce.seq(CANOPY_78)

    # =========================================================================
    # S4 (332..362b @ 80 bpm 5/4, 6 bars): Hushed Logarithmic Doppler Spiral & Fantasia Valley
    # =========================================================================
    t_spiral.seek(B_S4)
    t_spiral.add("D#4,F#4,A#4,C#5,F5", 28.0, 0.76)
    t_jdglass.seek(B_S4 + 5)
    t_jdglass.seq([("A#4", 5.0, 0.56), ("C#5", 5.0, 0.58), ("F#5", 5.0, 0.54), ("D#5", 5.0, 0.50)])

    # =========================================================================
    # S5 (362..410b @ 160 bpm 4/4, 12 bars): Faithful Liquid DnB Return
    # =========================================================================
    write_s2_dnb(
        B_S5, 12,
        t_kick, t_snare, t_hat, t_trans_bass, t_staccato, t_waveseq, t_flyby, t_orbit,
    )

    # =========================================================================
    # S6 (410..440b @ 80 bpm 5/4, 6 bars): Transfigured 5/4 Fantasia, Pendulum & EMT 240 Gold Coda
    # =========================================================================
    t_sub.seek(B_S6)
    t_sub.add("F#1", 28.0, 0.64)
    t_fantasia.seek(B_S6 + 5)
    t_fantasia.seq([(p, d, v * 0.90) for p, d, v in CANOPY_54])
    for bar in range(6):
        b0 = B_S6 + bar * 5
        if bar % 2 == 0:
            t_pendulum.seek(b0)
            t_pendulum.add(LYDIAN_CHORDS[(bar // 2) % len(LYDIAN_CHORDS)], 9.5, 0.64)

    # =========================================================================
    # Live continuous automation across ALL THREE z89 engines!
    # =========================================================================
    fan_cut_pts  = [(0, 0.58), (30, 0.92), (58, 0.68), (410, 0.62), (438, 0.88)]
    tr_mor_pts   = [(60, 0.15), (140, 0.88), (220, 0.25), (275, 0.92), (330, 0.30), (362, 0.20), (408, 0.85)]
    ws_mor_pts   = [(60, 0.30), (160, 0.86), (220, 0.45), (320, 0.82), (362, 0.35), (408, 0.88)]
    fly_sp_pts   = [(60, 0.48), (120, 0.92), (180, 0.56), (370, 0.90)]
    orb_dst_pts  = [(60, 0.45), (124, 0.18), (172, 0.62), (362, 0.32)]
    spi_air_pts  = [(332, 0.28), (348, 0.78), (360, 0.88)]

    return {
        "meta": {
            "title": "Roland D-50 Fantasia, JD-800 Glass, Korg Wavestation, 3D Doppler Trajectories & EMT/Lexicon Studio Plates",
            "artist": "chirpers",
            "album": "Demo Tape",
        },
        "about": (
            "Demo Tape t3 v5 on live z89 pin 6aec0618: F# Lydian Canopy 2:4:3 metric modulation "
            "(80 bpm 5/4 D-50 Fantasia, JD-800 Glass, Pendulum Doppler & Lexicon 224X -> 160 bpm 4/4 "
            "liquid DnB with Staccato Heaven, Wavestation, Transwave sub, Flyby/Orbit Doppler & "
            "EMT 140/240/Ecoplate -> 120 bpm 7/8 A Lydian VFX Transwave, JD-800, Bounce Doppler & "
            "Quantec -> hushed Logarithmic Spiral valley -> return & coda), showcasing all three "
            "newly live z89 engines (all 15 modes)."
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
            # --- 1. LASYNTH (5 modes via lasynth-* patches + all 5 Plate models!) ---
            {
                "name": "la_fantasia", "gain": "-3.8dB", "pan": -0.10,
                "patch": {
                    "extends": "lasynth-fantasia",
                    "synth": {
                        "layers": [{
                            "type": "lasynth",
                            "lasynth": {
                                "kind": "fantasia",
                                "cutoff": {"value": 0.5, "mod": [{"src": "auto.cu", "amount": 0.5}]},
                                "morph": 0.52, "shimmer": 0.72, "res": 0.28, "attack": 0.82, "spread": 0.78,
                            },
                        }],
                        "amp": "12ms 0 0.90 480ms",
                    },
                    "fx": ["plate kind=lex224 decay=0.68 damp=0.32 drive=0.25 predelay=0.14 spread=0.86 mix=0.46"],
                },
                "auto": {"cu": {"points": pts_list(fan_cut_pts)}},
                "score": t_fantasia.finish(),
            },
            {"name": "la_staccato", "gain": "-5.2dB", "pan": -0.22, "patch": "lasynth-staccato", "score": t_staccato.finish()},
            {
                "name": "la_transwave_bass", "gain": "1.6dB", "pan": 0.0,
                "patch": {
                    "extends": "lasynth-transwave",
                    "synth": {
                        "layers": [{
                            "type": "lasynth",
                            "lasynth": {
                                "kind": "transwave", "cutoff": 0.62,
                                "morph": {"value": 0.5, "mod": [{"src": "auto.mo", "amount": 0.5}]},
                                "shimmer": 0.48, "res": 0.34, "attack": 0.64, "spread": 0.42,
                            },
                        }],
                        "amp": "4ms 0 0.94 260ms",
                    },
                    "fx": ["plate kind=quantec decay=0.42 damp=0.48 drive=0.20 predelay=0.06 spread=0.62 mix=0.18"],
                },
                "auto": {"mo": {"points": pts_list(tr_mor_pts)}},
                "score": t_trans_bass.finish(),
            },
            {
                "name": "la_waveseq", "gain": "-5.8dB", "pan": 0.24,
                "patch": {
                    "extends": "lasynth-waveseq",
                    "synth": {
                        "layers": [{
                            "type": "lasynth",
                            "lasynth": {
                                "kind": "waveseq", "cutoff": 0.82,
                                "morph": {"value": 0.5, "mod": [{"src": "auto.mo", "amount": 0.5}]},
                                "shimmer": 0.68, "res": 0.32, "attack": 0.74, "spread": 0.78,
                            },
                        }],
                        "amp": "6ms 0 0.90 320ms",
                    },
                    "fx": ["plate kind=ecoplate decay=0.50 damp=0.34 drive=0.30 predelay=0.08 spread=0.82 mix=0.38"],
                },
                "auto": {"mo": {"points": pts_list(ws_mor_pts)}},
                "score": t_waveseq.finish(),
            },
            {"name": "la_jdglass", "gain": "-5.6dB", "pan": 0.22, "patch": "lasynth-jdglass", "score": t_jdglass.finish()},

            # --- 2. DOPPLER (5 modes via doppler-* patches!) ---
            {
                "name": "dop_flyby", "gain": "-5.0dB", "pan": 0.16,
                "patch": {
                    "extends": "doppler-flyby",
                    "fx": [{
                        "type": "doppler", "kind": "flyby",
                        "speed": {"value": 0.5, "mod": [{"src": "auto.sp", "amount": 0.5}]},
                        "distance": 0.28, "air": 0.48, "width": 0.86, "rate": 0.42, "mix": 0.86,
                    }],
                },
                "auto": {"sp": {"points": pts_list(fly_sp_pts)}},
                "score": t_flyby.finish(),
            },
            {
                "name": "dop_orbit_bridge", "gain": "-5.4dB", "pan": 0.0,
                "patch": {
                    "extends": "doppler-orbit",
                    "fx": [
                        {
                            "type": "doppler", "kind": "orbit", "speed": 0.58,
                            "distance": {"value": 0.5, "mod": [{"src": "auto.ds", "amount": 0.5}]},
                            "air": 0.42, "width": 0.88, "rate": 0.38, "mix": 0.85,
                        },
                        "plate kind=emt240 decay=0.58 damp=0.36 drive=0.24 predelay=0.10 spread=0.84 mix=0.36",
                    ],
                },
                "auto": {"ds": {"points": pts_list(orb_dst_pts)}},
                "score": t_orbit.finish(),
            },
            {"name": "dop_pendulum_54", "gain": "-5.8dB", "pan": 0.0, "patch": "doppler-pendulum", "score": t_pendulum.finish()},
            {
                "name": "dop_spiral_valley", "gain": "-4.8dB", "pan": 0.0,
                "patch": {
                    "extends": "doppler-spiral",
                    "fx": [
                        {
                            "type": "doppler", "kind": "spiral", "speed": 0.72, "distance": 0.35,
                            "air": {"value": 0.5, "mod": [{"src": "auto.ar", "amount": 0.5}]},
                            "width": 0.90, "rate": 0.32, "mix": 0.88,
                        },
                        "plate kind=quantec decay=0.72 damp=0.38 drive=0.22 predelay=0.12 spread=0.86 mix=0.46",
                    ],
                },
                "auto": {"ar": {"points": pts_list(spi_air_pts)}},
                "score": t_spiral.finish(),
            },
            {"name": "dop_bounce_78", "gain": "-4.8dB", "pan": -0.18, "patch": "doppler-bounce", "score": t_bounce.finish()},

            # --- 3. Tight Plate-Treated Drum & Sub Anchor ---
            {
                "name": "dnb_kick", "gain": "0.2dB", "pan": 0.0,
                "patch": {
                    "extends": "snare-ludwig-kick",
                    "fx": ["plate kind=ecoplate decay=0.22 damp=0.58 drive=0.26 predelay=0.04 spread=0.50 mix=0.14"],
                },
                "score": t_kick.finish(),
            },
            {
                "name": "dnb_snare", "gain": "-1.2dB", "pan": 0.04,
                "patch": {
                    "extends": "snare-ludwig",
                    "fx": ["plate kind=emt140 decay=0.48 damp=0.36 drive=0.34 predelay=0.06 spread=0.84 mix=0.38"],
                },
                "score": t_snare.finish(),
            },
            {
                "name": "dnb_hat", "gain": "-11.5dB", "pan": -0.22,
                "patch": {
                    "synth": {
                        "layers": [{"type": "noise", "level": 0.80}],
                        "filters": [{"kind": "hp", "cutoff": "6400Hz", "q": 0.8}],
                        "amp": "1ms 0 1 55ms",
                    },
                    "fx": ["plate kind=emt240 decay=0.30 damp=0.42 drive=0.20 predelay=0.04 spread=0.76 mix=0.22"],
                },
                "score": t_hat.finish(),
            },
            {
                "name": "canopy_sub", "gain": "-1.6dB", "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{"type": "osc", "wave": "sine", "level": 0.85}, {"type": "osc", "wave": "tri", "level": 0.35}],
                        "filters": [{"kind": "lp", "cutoff": "280Hz", "q": 0.7}],
                        "amp": "24ms 0 0.92 420ms",
                    },
                },
                "score": t_sub.finish(),
            },
        ],
        "master": {
            "gain": "0.0dB",
            "fx": [
                "gain gain=-1.2dB",
                "filter kind=hp cutoff=52Hz",
                "filter kind=peak cutoff=135Hz q=0.75 gain=7.2dB",
                "filter kind=peak cutoff=560Hz q=0.70 gain=4.4dB",
                "filter kind=peak cutoff=5800Hz q=0.75 gain=-6.6dB",
                "filter kind=lp cutoff=6400Hz q=0.65",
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
