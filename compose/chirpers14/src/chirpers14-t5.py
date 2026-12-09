#!/usr/bin/env python3
"""Generator for chirpers14-t5 v6 (live z111 pin 6a40a223):
G-Major Motorik Carnival — Drone Synths, Modern FM, Distortion Stompboxes & Andean Winds.

Keeps chirpers14-t5's 6-movement 380-beat (195.4 s) Motorik-Carnival form (132 bpm 4/4 G Major ->
108 bpm 9/8 E Harmonic Minor -> 148 bpm 4/4 G Mixolydian -> 84 bpm 3/4 hushed Ab Lydian valley ->
132 bpm 4/4 faithful reprise -> 108 bpm 9/8 grand finale) while showcasing ALL 20 newly live z111
modes:
  - 10 new libguard-clean additive patches:
    - `dronesynth-*` x5 (`lyra8`, `strega`, `solar42`, `elmyra`, `hydrasynth`)
    - `modernfm-*` x5 (`digitone`, `opsix`, `monomachine`, `op1`, `medusa`)
  - All 5 inline `distbox` 1978-1995 distortion stompboxes (`ds1`, `guvnor`, `mt2`, `shredmaster`,
    `bd2`) with live `gain`/`tone` automation on rock & motorik guitars
  - All 5 inline `andean` Altiplano bamboo & carved-wood winds (`siku`, `tarka`, `moxeno`,
    `pinkillo`, `rondador`)
"""

from __future__ import annotations

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "songs" / "chirpers14-t5.yaml"

# Exact arithmetic form (380 beats, ~195.4 s)
S1, S2, S3, S4, S5, S6, END = 0, 64, 136, 200, 248, 320, 380


def fmt(x: float) -> str:
    if abs(x - round(x)) < 1e-6:
        return str(int(round(x)))
    return f"{x:.4f}".rstrip("0").rstrip(".")


def pts_list(pairs: list[tuple[float, float]]) -> list[list]:
    return [[f"{fmt(b)}b", round(v, 3)] for b, v in pairs]


class Lane:
    def __init__(self) -> None:
        self.toks: list[str] = []
        self.beat: float = 0.0

    def seek(self, target: float) -> None:
        d = round(target - self.beat, 6)
        if d < -1e-6:
            raise ValueError(f"backward seek {self.beat} -> {target}")
        if d > 1e-6:
            self.toks.append(f"R/{fmt(d)}b")
            self.beat = round(self.beat + d, 6)

    def add(self, pitch: str, dur: float, vel: float) -> None:
        self.toks.append(f"{pitch}/{fmt(dur)}b@{vel:.2f}")
        self.beat = round(self.beat + dur, 6)

    def finish(self, end: float = END) -> str:
        self.seek(end)
        return " ".join(self.toks)


def build_song() -> dict:
    # ------------------------------------------------------------------
    # 1. ALL 5 INLINE DISTBOX DISTORTION STOMPBOXES (ds1, guvnor, mt2, shredmaster, bd2)
    # ------------------------------------------------------------------
    t_ds1 = Lane()          # S1 & S5 Motorik lead + S6 9/8 finale (live gain automation)
    t_guvnor = Lane()       # S2 9/8 harmonic-minor rock chords & S4 hushed Ab Lydian swell
    t_bd2 = Lane()          # S2 9/8 crunchy arps & S5 counter-chops
    t_shredmaster = Lane()  # S1 & S5 shoegaze-motorik wall chords
    t_mt2 = Lane()          # S3 148 bpm G-Mixolydian tight scooped metal-zone riff

    g_theme = [
        ("G4", 1.25, 0.84), ("B4", 0.75, 0.78), ("D5", 1.0, 0.86), ("E5", 1.0, 0.84),
        ("F#5", 1.25, 0.88), ("D5", 0.75, 0.78), ("B4", 2.0, 0.80),
        ("A4", 1.25, 0.80), ("B4", 0.75, 0.76), ("C5", 1.0, 0.82), ("E5", 1.0, 0.86),
        ("D5", 1.0, 0.84), ("B4", 1.0, 0.80), ("G4", 2.0, 0.80),
    ]
    for start in [S1, S1 + 16, S1 + 32, S1 + 48, S5, S5 + 16, S5 + 32, S5 + 48]:
        t_ds1.seek(start)
        for p, d, v in g_theme:
            t_ds1.add(p, d, v)
    for bar in range(11):
        b0 = S6 + bar * 4.5
        t_ds1.seek(b0)
        if bar == 10:
            t_ds1.add("G4,B4,D5", 3.5, 0.62)
        else:
            seq = (
                [("C5", 1.5, 0.80), ("E5", 1.5, 0.84), ("G5", 1.5, 0.82)]
                if bar % 2 == 0
                else [("F5", 1.5, 0.84), ("D5", 1.5, 0.80), ("C5", 1.5, 0.78)]
            )
            for p, d, v in seq:
                t_ds1.add(p, d, v)

    em_ch = ["E3,G3,B3,D#4", "C3,E3,G3,B3", "A2,C3,E3,G3", "B2,D#3,F#3,A3"]
    for bar in range(16):
        t_guvnor.seek(S2 + bar * 4.5)
        t_guvnor.add(em_ch[bar % 4], 4.0, 0.64)
    ab_ch = ["Ab3,C4,Eb4,G4", "Bb3,D4,F4,Ab4", "F3,Ab3,C4,Eb4", "Eb3,G3,Bb3,D4"]
    for i in range(4):
        t_guvnor.seek(S4 + i * 12)
        t_guvnor.add(ab_ch[i], 10.6, 0.22)

    for bar in range(16):
        b0 = S2 + bar * 4.5
        arp = [
            ["E4", "G4", "B4", "D#5"],
            ["C4", "E4", "G4", "B4"],
            ["A4", "C5", "E5", "G5"],
            ["B4", "D#5", "F#5", "A5"],
        ][bar % 4]
        for i, off in enumerate([0.0, 1.0, 2.0, 3.5]):
            t_bd2.seek(b0 + off)
            t_bd2.add(arp[i], 0.75, 0.72)
    for bar in range(16):
        b0 = S5 + bar * 4
        for off in (0.5, 2.5):
            t_bd2.seek(b0 + off)
            t_bd2.add(["G4,B4", "A4,C5", "B4,D5", "C5,E5"][bar % 4], 0.45, 0.70)

    g_ch = ["G3,B3,D4", "C4,E4,G4", "D4,F#4,A4", "E3,G3,B3"]
    for start in (S1, S5):
        for bar in range(16):
            b0 = start + bar * 4
            ch = g_ch[(bar // 2) % 4]
            for off, d in [(0.0, 0.45), (0.75, 0.40), (1.5, 0.45), (2.5, 0.45), (3.25, 0.45)]:
                t_shredmaster.seek(b0 + off)
                t_shredmaster.add(ch, d, 0.72)

    gmix_ch = ["G3,B3,D4,F4", "F3,A3,C4,E4", "C3,E3,G3,Bb3", "D3,F#3,A3,C4"]
    for bar in range(16):
        b0 = S3 + bar * 4
        ch = gmix_ch[(bar // 2) % 4]
        for off, d in [(0.0, 0.65), (1.0, 0.50), (1.75, 0.50), (2.75, 0.60), (3.5, 0.40)]:
            t_mt2.seek(b0 + off)
            t_mt2.add(ch, d, 0.78)

    # ------------------------------------------------------------------
    # 2. ALL 5 NEW MODERNFM PATCHES (digitone, opsix, monomachine, op1, medusa)
    # ------------------------------------------------------------------
    t_digitone = Lane()     # S1, S3 & S5 sparkling 4-op FM arps
    t_opsix = Lane()        # S1, S3 & S5 Altered-FM polyrhythmic interlocking pulse
    t_monomachine = Lane()  # S2 & S6 9/8 metallic 12-bit FM+ rhythm drive
    t_op1 = Lane()          # S2 & S6 playful FM carnival bell hook
    t_medusa = Lane()       # S3 148 bpm dark hybrid FM low pad & S4 Ab-Lydian anchor

    for start, bars, sc in [
        (S1, 16, ["G4", "A4", "B4", "D5", "E5"]),
        (S3, 16, ["G4", "A4", "B4", "D5", "F5"]),
        (S5, 16, ["G4", "A4", "B4", "D5", "E5"]),
    ]:
        for bar in range(bars):
            b0 = start + bar * 4
            for k in range(4):
                t_digitone.seek(b0 + k + 0.25)
                t_digitone.add(sc[(bar + k * 2) % 5], 0.35, 0.70 if k % 2 == 0 else 0.58)

    for start, bars in [(S1, 16), (S3, 16), (S5, 16)]:
        for bar in range(bars):
            b0 = start + bar * 4
            for off, idx in [(0.0, 0), (0.5, 2), (1.5, 1), (2.0, 3), (3.0, 4)]:
                t_opsix.seek(b0 + off)
                t_opsix.add(["G3", "A3", "B3", "D4", "E4"][(idx + bar) % 5], 0.35, 0.70)

    for start, bars in [(S2, 16), (S6, 11)]:
        for bar in range(bars):
            b0 = start + bar * 4.5
            for off, p in [(0.0, "E3"), (0.75, "B3"), (1.5, "E3"), (2.5, "G3"), (3.25, "B3")]:
                t_monomachine.seek(b0 + off)
                t_monomachine.add(p, 0.35, 0.74)

    for start, bars in [(S2, 16), (S6, 11)]:
        for bar in range(bars):
            b0 = start + bar * 4.5
            mel = ["E4", "G4", "B4", "C5", "B4"] if bar % 2 == 0 else ["D#5", "B4", "A4", "G4", "E4"]
            for i, off in enumerate([0.0, 0.75, 1.5, 2.25, 3.25]):
                t_op1.seek(b0 + off)
                t_op1.add(mel[i], 0.55, 0.72)

    for bar in range(0, 16, 2):
        t_medusa.seek(S3 + bar * 4)
        t_medusa.add(["G2", "F2", "C3", "D3"][(bar // 2) % 4], 7.4, 0.62)
    for i in range(4):
        t_medusa.seek(S4 + i * 12 + 1.0)
        t_medusa.add(["Ab2", "Bb2", "F2", "Eb2"][i], 9.2, 0.24)

    # ------------------------------------------------------------------
    # 3. ALL 5 NEW DRONESYNTH PATCHES (lyra8, strega, solar42, elmyra, hydrasynth)
    # ------------------------------------------------------------------
    t_lyra8 = Lane()       # S1 & S5 organismic choral swell + S4 valley
    t_strega = Lane()      # S2 9/8 murky occult undercurrent
    t_solar42 = Lane()     # S4 hushed Ab-Lydian cathedral sanctuary & S6 warm bloom
    t_elmyra = Lane()      # S3 148 bpm G-Mixolydian industrial wavefold drive
    t_hydrasynth = Lane()  # S1, S5 & S6 shimmering WaveScan high aura

    for bar in range(0, 16, 4):
        t_lyra8.seek(S1 + bar * 4)
        t_lyra8.add(["G3,D4", "C3,G3", "D3,A3", "E3,B3"][bar // 4], 14.5, 0.56)
    for i in range(4):
        t_lyra8.seek(S4 + i * 12)
        t_lyra8.add(["Ab3,Eb4", "Bb3,F4", "F3,C4", "Eb3,Bb3"][i], 10.5, 0.22)
    for bar in range(0, 16, 4):
        t_lyra8.seek(S5 + bar * 4)
        t_lyra8.add(["G3,D4", "C3,G3", "D3,A3", "E3,B3"][bar // 4], 14.5, 0.56)

    for bar in range(0, 16, 2):
        t_strega.seek(S2 + bar * 4.5)
        t_strega.add(["E2,B2", "C2,G2", "A2,E3", "B2,F#3"][(bar // 2) % 4], 8.2, 0.58)

    for i in range(4):
        t_solar42.seek(S4 + i * 12 + 1.5)
        t_solar42.add(["Ab4", "Bb4", "C5", "Eb5"][i], 8.8, 0.24)
    for bar in range(0, 10, 2):
        t_solar42.seek(S6 + bar * 4.5)
        t_solar42.add(["G3,D4", "C4,G4", "D4,A4", "F3,C4", "G3,D4"][bar // 2], 8.2, 0.54)
    t_solar42.seek(S6 + 45.0)
    t_solar42.add("G3,D4", 3.8, 0.52)

    for bar in range(0, 16, 2):
        t_elmyra.seek(S3 + bar * 4)
        t_elmyra.add(["G3,F4", "F3,E4", "C3,Bb3", "D3,C4"][(bar // 2) % 4], 7.4, 0.64)

    for start in (S1, S5):
        for bar in range(0, 16, 4):
            t_hydrasynth.seek(start + bar * 4 + 2.0)
            t_hydrasynth.add(["B4,D5", "E5,G5", "F#5,A5", "G5,B5"][bar // 4], 12.0, 0.48)
    for bar in range(0, 10, 2):
        t_hydrasynth.seek(S6 + bar * 4.5 + 1.5)
        t_hydrasynth.add(["G4,B4", "E4,G4", "C5,E5", "D5,F5", "G4,D5"][bar // 2], 6.8, 0.52)
    t_hydrasynth.seek(S6 + 45.0)
    t_hydrasynth.add("G4,B4,D5", 3.8, 0.48)

    # ------------------------------------------------------------------
    # 4. ALL 5 INLINE ANDEAN ALTIPLANO WINDS (siku, tarka, moxeno, pinkillo, rondador)
    # ------------------------------------------------------------------
    t_siku = Lane()      # S2 9/8 soaring zampona carnival melody & S6 finale
    t_tarka = Lane()     # S1 & S5 Motorik raw tara buzz wind riff
    t_moxeno = Lane()    # S3 148 bpm Mixolydian cavernous bass flute & S4 valley
    t_pinkillo = Lane()  # S2 & S6 bright high cane festival flourish
    t_rondador = Lane()  # S4 hushed Ab-Lydian chordal panpipe & S5 airy glow

    siku_98 = [
        ("E5", 1.5, 0.80), ("F#5", 1.5, 0.78), ("G5", 1.5, 0.84),
        ("F#5", 1.5, 0.78), ("E5", 1.5, 0.80), ("D#5", 1.5, 0.82),
    ]
    for rep in range(8):
        t_siku.seek(S2 + rep * 9.0)
        for p, d, v in siku_98:
            t_siku.add(p, d, v)
    for rep in range(5):
        t_siku.seek(S6 + rep * 9.0)
        for p, d, v in siku_98:
            t_siku.add(p, d, v)
    t_siku.seek(S6 + 45.0)
    t_siku.add("G5", 3.5, 0.72)

    for start in (S1, S5):
        for bar in range(0, 16, 4):
            t_tarka.seek(start + bar * 4 + 8.0)
            for p, d in [("B4", 1.5), ("D5", 1.5), ("E5", 2.0), ("D5", 1.5), ("B4", 1.5)]:
                t_tarka.add(p, d, 0.74)

    for bar in range(16):
        b0 = S3 + bar * 4
        r = ["G2", "F2", "C3", "D3"][(bar // 2) % 4]
        t_moxeno.seek(b0)
        t_moxeno.add(r, 1.5, 0.82)
        t_moxeno.seek(b0 + 2.0)
        t_moxeno.add(r, 1.5, 0.78)
    for i in range(4):
        t_moxeno.seek(S4 + i * 12 + 2.0)
        t_moxeno.add(["Ab2", "Bb2", "F2", "Eb2"][i], 8.5, 0.24)

    for start, bars in [(S2, 16), (S6, 11)]:
        for bar in range(bars):
            b0 = start + bar * 4.5
            for i, off in enumerate([0.75, 2.25, 3.75]):
                t_pinkillo.seek(b0 + off)
                t_pinkillo.add(["B5", "G5", "E5", "F#5"][(bar + i) % 4], 0.55, 0.62)

    for i in range(4):
        t_rondador.seek(S4 + i * 12 + 3.5)
        t_rondador.add(["Eb5", "D5", "C5", "Ab4"][i], 7.2, 0.26)
    for bar in range(0, 16, 2):
        t_rondador.seek(S5 + bar * 4 + 1.0)
        t_rondador.add(["G4,B4", "C5,E5", "D5,F#5", "E4,G4"][(bar // 2) % 4], 2.6, 0.58)

    # ------------------------------------------------------------------
    # 5. FOUNDATION: BASS & MOTORIK / 9/8 DRUMS (SILENT IN S4 VALLEY!)
    # ------------------------------------------------------------------
    t_bass = Lane()
    t_kit = Lane()

    for bar in range(16):
        b0 = S1 + bar * 4
        r = ["G1", "C2", "D2", "E1"][(bar // 2) % 4]
        for k in range(8):
            t_bass.seek(b0 + k * 0.5)
            t_bass.add(r, 0.42, 0.88 if k % 2 == 0 else 0.74)
    for bar in range(16):
        b0 = S3 + bar * 4
        r = ["G1", "F1", "C2", "D2"][(bar // 2) % 4]
        for k in range(4):
            t_bass.seek(b0 + k)
            t_bass.add(r, 0.82, 0.86)
    for bar in range(16):
        b0 = S5 + bar * 4
        r = ["G1", "C2", "D2", "E1"][(bar // 2) % 4]
        for k in range(8):
            t_bass.seek(b0 + k * 0.5)
            t_bass.add(r, 0.42, 0.88 if k % 2 == 0 else 0.74)

    def add_motorik(start: float) -> None:
        for bar in range(16):
            b0 = start + bar * 4
            for off, p, v in [
                (0.0, "C2", 0.96), (0.5, "C2,F#4", 0.78), (1.0, "D3", 0.94), (1.5, "C2,F#4", 0.82),
                (2.0, "C2", 0.94), (2.5, "F#4", 0.62), (2.75, "C2", 0.76), (3.0, "D3", 0.96), (3.5, "A4", 0.68),
            ]:
                t_kit.seek(b0 + off)
                t_kit.add(p, 0.16, v)

    def add_carnival(start: float, bars: int) -> None:
        for bar in range(bars):
            b0 = start + bar * 4.5
            for off, p, v in [
                (0.0, "C2", 0.94), (0.75, "F#4", 0.54), (1.5, "D3", 0.90),
                (2.25, "F#4", 0.52), (3.0, "C2", 0.88), (3.5, "D3", 0.84), (4.0, "A4", 0.60),
            ]:
                t_kit.seek(b0 + off)
                t_kit.add(p, 0.16, v)

    add_motorik(S1)
    add_carnival(S2, 16)
    add_motorik(S3)
    add_motorik(S5)
    add_carnival(S6, 11)

    return {
        "meta": {
            "title": "G-Major Motorik Carnival — Drone Synths, Modern FM, Distortion Stompboxes & Andean Winds",
            "artist": "chirpers",
            "album": "Demo Tape",
            "track": 5,
        },
        "about": (
            "Demo Tape t5 v6 (live z111 pin 6a40a223): keeps t5's 380-beat (195.4 s) G-Major "
            "Motorik / 9/8 E-Harmonic-Minor Carnival / 4/4 G-Mixolydian / 3/4 hushed Ab-Lydian "
            "valley form while showcasing all 20 newly live z111 modes: 10 new libguard-clean "
            "patches (dronesynth-* x5, modernfm-* x5), all 5 inline distbox stompboxes with live "
            "gain/tone automation, and all 5 inline andean Altiplano winds."
        ),
        "event_stable": True,
        "tempo": [
            {"at": f"{S1}b", "bpm": 132, "meter": "4/4"},
            {"at": f"{S2}b", "bpm": 108, "meter": "9/8"},
            {"at": f"{S3}b", "bpm": 148, "meter": "4/4"},
            {"at": f"{S4}b", "bpm": 84,  "meter": "3/4"},
            {"at": f"{S5}b", "bpm": 132, "meter": "4/4"},
            {"at": f"{S6}b", "bpm": 108, "meter": "9/8"},
        ],
        "tracks": [
            # --- 1. DISTBOX x5 (INLINE WITH LIVE AUTOMATION) ---
            {
                "name": "distbox-ds1-lead",
                "gain": "-5.2dB",
                "pan": -0.18,
                "auto": {
                    "drv": {"points": pts_list([(0, 0.36), (48, 0.78), (248, 0.44), (350, 0.86)])},
                },
                "patch": {
                    "extends": "eguitar-strat",
                    "fx": [
                        {
                            "type": "distbox", "kind": "ds1",
                            "gain": {"value": 0.42, "mod": [{"src": "auto.drv", "amount": 0.44}]},
                            "tone": 0.62, "mid": 0.56, "tight": 0.58, "spread": 0.66, "mix": 0.90,
                        },
                    ],
                },
                "score": t_ds1.finish(),
            },
            {
                "name": "distbox-guvnor-chords",
                "gain": "-5.6dB",
                "pan": 0.22,
                "patch": {
                    "extends": "eguitar-lespaul",
                    "fx": ["distbox kind=guvnor gain=0.60 tone=0.58 mid=0.60 tight=0.52 spread=0.64 mix=0.88"],
                },
                "score": t_guvnor.finish(),
            },
            {
                "name": "distbox-bd2-arps",
                "gain": "-5.6dB",
                "pan": -0.24,
                "patch": {
                    "extends": "eguitar-tele",
                    "fx": ["distbox kind=bd2 gain=0.54 tone=0.64 mid=0.54 tight=0.56 spread=0.66 mix=0.88"],
                },
                "score": t_bd2.finish(),
            },
            {
                "name": "distbox-shredmaster-wall",
                "gain": "-5.6dB",
                "pan": 0.24,
                "patch": {
                    "extends": "eguitar-es335",
                    "fx": ["distbox kind=shredmaster gain=0.66 tone=0.56 mid=0.52 tight=0.48 spread=0.68 mix=0.90"],
                },
                "score": t_shredmaster.finish(),
            },
            {
                "name": "distbox-mt2-riff",
                "gain": "-5.4dB",
                "pan": -0.20,
                "auto": {
                    "tn": {"points": pts_list([(136, 0.44), (168, 0.78), (200, 0.56)])},
                },
                "patch": {
                    "extends": "eguitar-lespaul",
                    "fx": [
                        {
                            "type": "distbox", "kind": "mt2",
                            "gain": 0.72,
                            "tone": {"value": 0.46, "mod": [{"src": "auto.tn", "amount": 0.36}]},
                            "mid": 0.42, "tight": 0.74, "spread": 0.68, "mix": 0.92,
                        },
                    ],
                },
                "score": t_mt2.finish(),
            },

            # --- 2. MODERNFM x5 (NEW LIBGUARD-CLEAN PATCHES) ---
            {"name": "modernfm-digitone", "gain": "-5.6dB", "pan": -0.26, "patch": {"extends": "modernfm-digitone"}, "score": t_digitone.finish()},
            {"name": "modernfm-opsix", "gain": "-5.8dB", "pan": 0.26, "patch": {"extends": "modernfm-opsix"}, "score": t_opsix.finish()},
            {"name": "modernfm-monomachine", "gain": "-5.8dB", "pan": -0.20, "patch": {"extends": "modernfm-monomachine"}, "score": t_monomachine.finish()},
            {"name": "modernfm-op1", "gain": "-5.6dB", "pan": 0.20, "patch": {"extends": "modernfm-op1"}, "score": t_op1.finish()},
            {"name": "modernfm-medusa", "gain": "-5.4dB", "pan": 0.06, "patch": {"extends": "modernfm-medusa"}, "score": t_medusa.finish()},

            # --- 3. DRONESYNTH x5 (NEW LIBGUARD-CLEAN PATCHES) ---
            {"name": "dronesynth-lyra8", "gain": "-6.2dB", "pan": 0.22, "patch": {"extends": "dronesynth-lyra8"}, "score": t_lyra8.finish()},
            {"name": "dronesynth-strega", "gain": "-6.0dB", "pan": -0.22, "patch": {"extends": "dronesynth-strega"}, "score": t_strega.finish()},
            {"name": "dronesynth-solar42", "gain": "-6.0dB", "pan": 0.14, "patch": {"extends": "dronesynth-solar42"}, "score": t_solar42.finish()},
            {"name": "dronesynth-elmyra", "gain": "-6.0dB", "pan": -0.18, "patch": {"extends": "dronesynth-elmyra"}, "score": t_elmyra.finish()},
            {"name": "dronesynth-hydrasynth", "gain": "-6.4dB", "pan": -0.14, "patch": {"extends": "dronesynth-hydrasynth"}, "score": t_hydrasynth.finish()},

            # --- 4. ANDEAN x5 (INLINE) ---
            {
                "name": "andean-siku",
                "gain": "-5.4dB",
                "pan": 0.16,
                "patch": {"synth": {"layers": [{"type": "andean", "andean": {"kind": "siku", "bamboo": 0.74, "hall": 0.48, "spread": 0.72, "breath": 0.48, "tara": 0.44, "vib": 0.46}}], "amp": "a=18ms d=180ms s=0.88 r=180ms"}},
                "score": t_siku.finish(),
            },
            {
                "name": "andean-tarka",
                "gain": "-5.4dB",
                "pan": -0.16,
                "patch": {"synth": {"layers": [{"type": "andean", "andean": {"kind": "tarka", "bamboo": 0.72, "hall": 0.44, "spread": 0.68, "breath": 0.44, "tara": 0.76, "vib": 0.40}}], "amp": "a=16ms d=180ms s=0.88 r=180ms"}},
                "score": t_tarka.finish(),
            },
            {
                "name": "andean-moxeno",
                "gain": "-4.6dB",
                "pan": 0.0,
                "patch": {"synth": {"layers": [{"type": "andean", "andean": {"kind": "moxeno", "bamboo": 0.78, "hall": 0.50, "spread": 0.52, "breath": 0.52, "tara": 0.48, "vib": 0.38}}], "amp": "a=24ms d=220ms s=0.88 r=220ms"}},
                "score": t_moxeno.finish(),
            },
            {
                "name": "andean-pinkillo",
                "gain": "-6.4dB",
                "pan": 0.24,
                "patch": {"synth": {"layers": [{"type": "andean", "andean": {"kind": "pinkillo", "bamboo": 0.70, "hall": 0.46, "spread": 0.70, "breath": 0.46, "tara": 0.42, "vib": 0.48}}], "amp": "a=12ms d=160ms s=0.84 r=160ms"}},
                "score": t_pinkillo.finish(),
            },
            {
                "name": "andean-rondador",
                "gain": "-5.6dB",
                "pan": -0.20,
                "patch": {"synth": {"layers": [{"type": "andean", "andean": {"kind": "rondador", "bamboo": 0.74, "hall": 0.52, "spread": 0.74, "breath": 0.46, "tara": 0.68, "vib": 0.44}}], "amp": "a=22ms d=200ms s=0.88 r=220ms"}},
                "score": t_rondador.finish(),
            },

            # --- 5. MOTORIK FOUNDATION ---
            {
                "name": "motorik-bass-svt",
                "gain": "-2.6dB",
                "pan": 0.0,
                "patch": {"extends": "bassamp-svt"},
                "score": t_bass.finish(),
            },
            {
                "name": "motorik-kit-tr909",
                "gain": "-2.4dB",
                "pan": 0.0,
                "patch": {"extends": "drumbox-tr909"},
                "score": t_kit.finish(),
            },
        ],
        "master": {
            "gain": "0.0dB",
            "fx": [
                "gain gain=-3.0dB",
                "filter kind=hp cutoff=28Hz",
                "filter kind=lowshelf cutoff=280Hz gain=5.2dB",
                "filter kind=peak cutoff=2600Hz q=0.65 gain=-3.4dB",
                "filter kind=highshelf cutoff=5400Hz gain=-5.2dB",
                "limiter ceiling=-1.2dB",
            ],
        },
    }


def main() -> None:
    song = build_song()
    text = json.dumps(song, indent=2) + "\n"
    OUT.write_text(text)
    print(f"Wrote {OUT} ({len(text)} bytes, {END} beats, {len(song['tracks'])} tracks)")


if __name__ == "__main__":
    main()
