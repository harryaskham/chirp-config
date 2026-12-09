#!/usr/bin/env python3
"""Generator for chirpers14-t5 v4 (live z106 pin ef7deec9):
G-Major Motorik — Concert Cimbaloms, Classic Wah Pedals, Transient Shapers & Mastering EQs.

Keeps chirpers14-t5's 6-movement Motorik-Carnival 380-beat form (132 bpm 4/4 G Major ->
108 bpm 9/8 E Harmonic Minor -> 148 bpm 4/4 G Mixolydian -> 84 bpm 3/4 hushed Ab Lydian
valley -> 132 bpm 4/4 faithful reprise -> 108 bpm 9/8 finale; ~195.4 s) while showcasing
ALL 4 newly live z106 engines (all 20 modes):
- wahbox (x5 via 5 new libguard-clean wahbox-*.yaml patches): crybaby, vox846, wh10, morley, qzone
- cimbalom (x5 inline): cimbalom, yangqin, bandura, kantele, psaltery
- transbox (x5 inline): spl, listenmic, nycomp, drawmer, envelope
- mastereq (x5 inline): maag, massive, baxandall, sonicmax, gml8200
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
    """Exact-beat score builder."""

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

    def add(self, pitch: str, dur: float, vel: float | None = None) -> None:
        tok = f"{pitch}/{fmt(dur)}b"
        if vel is not None:
            tok += f"@{vel:.2f}"
        self.toks.append(tok)
        self.beat = round(self.beat + dur, 6)

    def finish(self, end: float = END) -> str:
        self.seek(end)
        return " ".join(self.toks)


def build_song() -> dict:
    # ------------------------------------------------------------------
    # 1. WAHBOX (5 NEW libguard-CLEAN PATCHES) + MASTEREQ (sonicmax, massive) + TRANSBOX (drawmer)
    # ------------------------------------------------------------------
    t_crybaby = Lane()
    t_vox846 = Lane()
    t_wh10 = Lane()
    t_morley = Lane()
    t_qzone = Lane()

    # Crybaby Red Fasel (+ BBE Sonic Maximizer): S1 G-Major Motorik theme, S5 reprise & S6 9/8 finale
    g_theme = [
        ("G4", 1.25, 0.82), ("B4", 0.75, 0.76), ("D5", 1.0, 0.86), ("E5", 1.0, 0.84),
        ("F#5", 1.25, 0.88), ("D5", 0.75, 0.78), ("B4", 2.0, 0.80),
        ("A4", 1.25, 0.78), ("B4", 0.75, 0.76), ("C5", 1.0, 0.82), ("E5", 1.0, 0.86),
        ("D5", 1.0, 0.84), ("B4", 1.0, 0.80), ("G4", 2.0, 0.78),
    ]
    for start in [S1, S1 + 16, S1 + 32, S1 + 48, S5, S5 + 16, S5 + 32, S5 + 48]:
        t_crybaby.seek(start)
        for p, d, v in g_theme:
            t_crybaby.add(p, d, v)
    for bar in range(11):
        b0 = S6 + bar * 4.5
        t_crybaby.seek(b0)
        seq = (
            [("C5", 1.5, 0.80), ("E5", 1.5, 0.84), ("G5", 1.5, 0.82)]
            if bar % 2 == 0
            else [("F5", 1.5, 0.84), ("D5", 1.5, 0.80), ("C5", 1.5, 0.78)]
        )
        if bar == 10:
            t_crybaby.add("G4,B4,D5", 3.5, 0.64)
        else:
            for p, d, v in seq:
                t_crybaby.add(p, d, v)

    # Vox V846 Halo (+ Manley Massive Passive): S2 E-Harmonic-Minor 9/8 chords & S4 hushed Ab Lydian valley
    em_ch = ["E3,G3,B3,D#4", "C3,E3,G3,B3", "A2,C3,E3,G3", "B2,D#3,F#3,A3"]
    for bar in range(16):
        t_vox846.seek(S2 + bar * 4.5)
        t_vox846.add(em_ch[bar % 4], 4.2, 0.66)
    ab_ch = ["Ab3,C4,Eb4,G4", "Bb3,D4,F4,Ab4", "F3,Ab3,C4,Eb4", "Eb3,G3,Bb3,D4"]
    for i in range(4):
        t_vox846.seek(S4 + i * 12)
        t_vox846.add(ab_ch[i], 11.2, 0.28)

    # Ibanez WH10 wide-throw screaming wah: S2 9/8 soaring lead & S5 counter-melody
    em_mel = [
        ("E4", 1.5, 0.82), ("G4", 1.5, 0.80), ("B4", 1.5, 0.86),
        ("C5", 1.5, 0.84), ("B4", 1.5, 0.80), ("A4", 1.5, 0.82),
        ("G4", 1.5, 0.80), ("F#4", 1.5, 0.78), ("D#4", 1.5, 0.84),
        ("E4", 1.5, 0.82), ("B4", 1.5, 0.86), ("E5", 1.5, 0.88),
    ]
    for rep in range(4):
        t_wh10.seek(S2 + rep * 18)
        for p, d, v in em_mel:
            t_wh10.add(p, d, v)
    t_wh10.seek(S5)
    for rep in range(4):
        for p, d, v in [
            ("D5", 2.0, 0.82), ("E5", 1.0, 0.86), ("F#5", 1.0, 0.88), ("G5", 2.0, 0.90), ("E5", 2.0, 0.84),
            ("D5", 1.5, 0.82), ("C5", 0.5, 0.78), ("B4", 2.0, 0.82), ("A4", 2.0, 0.78), ("G4", 2.0, 0.80),
        ]:
            t_wh10.add(p, d, v)

    # Morley Power Wah optical clean shimmer: S1, S3, S4 hushed valley & S6
    for bar in range(16):
        t_morley.seek(S1 + bar * 4)
        t_morley.add(["D5", "F#5", "E5", "B4"][bar % 4], 3.6, 0.54)
    for bar in range(16):
        t_morley.seek(S3 + bar * 4)
        t_morley.add(["F5", "D5", "C5", "G5"][bar % 4], 3.6, 0.60)
    for i in range(4):
        t_morley.seek(S4 + i * 12 + 4.0)
        t_morley.add(["Eb5", "D5", "C5", "Ab4"][i], 5.8, 0.24)
    for bar in range(10):
        t_morley.seek(S6 + bar * 4.5)
        t_morley.add(["G5", "F#5", "D5", "B4"][bar % 4], 4.0, 0.54)

    # Cocked-wah Q-Zone (+ Drawmer DS201 tightener): S3 148 bpm G-Mixolydian kinetic drive & S6
    mixo_riff = [
        ("G3", 0.75, 0.88), ("G3", 0.75, 0.76), ("B3", 0.5, 0.82), ("C4", 1.0, 0.86), ("D4", 1.0, 0.90),
        ("F4", 0.75, 0.88), ("E4", 0.75, 0.80), ("D4", 0.5, 0.84), ("C4", 1.0, 0.86), ("B3", 1.0, 0.80),
    ]
    for rep in range(8):
        t_qzone.seek(S3 + rep * 8)
        for p, d, v in mixo_riff:
            t_qzone.add(p, d, v)
    for bar in range(10):
        b0 = S6 + bar * 4.5
        t_qzone.seek(b0)
        t_qzone.add(["G3,D4", "F3,C4", "C3,G3", "D3,A3"][bar % 4], 4.0, 0.78)

    # ------------------------------------------------------------------
    # 2. CIMBALOM (ALL 5 INLINE) + TRANSBOX (envelope) + MASTEREQ (maag, gml8200)
    # ------------------------------------------------------------------
    t_cimbalom = Lane()
    t_yangqin = Lane()
    t_bandura = Lane()
    t_kantele = Lane()
    t_psaltery = Lane()

    # Hungarian Schunda Concert Cimbalom (+ Transbox Envelope): S1, S3, S5 & S6 motorik arpeggios
    for start_b, n_bars in [(S1, 16), (S5, 18)]:
        for bar in range(n_bars):
            b0 = start_b + bar * 4
            arp = [["G4", "B4", "D5", "F#5"], ["D4", "F#4", "A4", "C#5"],
                   ["E4", "G4", "B4", "D5"], ["C4", "E4", "G4", "B4"]][bar % 4]
            for i, off in enumerate([0.0, 0.75, 1.5, 2.0, 2.75, 3.5]):
                t_cimbalom.seek(b0 + off)
                t_cimbalom.add(arp[i % 4], 0.45, 0.78 if i in (0, 3) else 0.64)
    for bar in range(10):
        b0 = S6 + bar * 4.5
        arp = ["G4", "B4", "D5", "F#5", "D5", "B4"]
        for i, off in enumerate([0.0, 0.75, 1.5, 2.25, 3.0, 3.75]):
            t_cimbalom.seek(b0 + off)
            t_cimbalom.add(arp[i], 0.60, 0.76 if i in (0, 3) else 0.62)

    # Chinese Bamboo-Beater Yangqin (+ Maag EQ4 Air Band): S2 9/8 E-Harmonic-Minor & S3 148 bpm sparkle
    for bar in range(16):
        b0 = S2 + bar * 4.5
        seq = [["E5", "G5", "B5", "D#5", "B4", "G4"], ["C5", "E5", "G5", "B4", "G4", "E4"],
               ["A4", "C5", "E5", "G5", "E5", "C5"], ["B4", "D#5", "F#5", "A5", "F#5", "D#5"]][bar % 4]
        for i, p in enumerate(seq):
            t_yangqin.seek(b0 + i * 0.75)
            t_yangqin.add(p, 0.60, 0.74 if i in (0, 3) else 0.60)
    for bar in range(16):
        b0 = S3 + bar * 4
        seq = [["G5", "F5", "D5", "B4"], ["F5", "E5", "C5", "A4"],
               ["E5", "D5", "B4", "G4"], ["F#5", "D5", "C5", "A4"]][bar % 4]
        for i, off in enumerate([0.0, 1.0, 1.75, 2.75]):
            t_yangqin.seek(b0 + off)
            t_yangqin.add(seq[i], 0.65, 0.74)

    # Ukrainian 65-String Concert Bandura (+ GML 8200 mastering EQ): S1, S2, S4 valley, S5 & S6 harp chords
    g_ch = ["G3,B3,D4,F#4", "D3,F#3,A3,C#4", "E3,G3,B3,D4", "C3,E3,G3,B3"]
    mixo_ch = ["G3,B3,D4,F4", "F3,A3,C4,E4", "C3,E3,G3,B3", "D3,F#3,A3,C4"]
    for bar in range(16):
        t_bandura.seek(S1 + bar * 4)
        t_bandura.add(g_ch[bar % 4], 3.6, 0.72)
    for bar in range(16):
        t_bandura.seek(S2 + bar * 4.5)
        t_bandura.add(em_ch[bar % 4], 4.0, 0.68)
    for bar in range(16):
        b0 = S3 + bar * 4
        t_bandura.seek(b0)
        t_bandura.add(mixo_ch[bar % 4], 1.75, 0.74)
        t_bandura.seek(b0 + 2.0)
        t_bandura.add(mixo_ch[bar % 4], 1.75, 0.68)
    for i in range(4):
        t_bandura.seek(S4 + i * 12)
        t_bandura.add(ab_ch[i], 10.8, 0.26)
    for bar in range(18):
        t_bandura.seek(S5 + bar * 4)
        t_bandura.add(g_ch[bar % 4], 3.6, 0.74)
    for bar in range(10):
        t_bandura.seek(S6 + bar * 4.5)
        t_bandura.add(["C3,E3,G3,B3", "F3,A3,C4,E4", "D3,F#3,A3,C4", "G3,B3,D4,F#4"][bar % 4], 4.0, 0.72)

    # Finnish Concert Kantele: luminous birch shimmer in S1, S4 hushed valley & S6 coda
    for bar in range(0, 16, 2):
        t_kantele.seek(S1 + bar * 4 + 1.5)
        t_kantele.add(["F#5", "D5", "B5", "G5"][(bar // 2) % 4], 5.0, 0.56)
    for i in range(4):
        b0 = S4 + i * 12
        for j, p in enumerate(["Eb5", "G5", "C5", "Bb4"]):
            t_kantele.seek(b0 + j * 2.5)
            t_kantele.add(p, 2.2, 0.24)
    for bar in range(10):
        t_kantele.seek(S6 + bar * 4.5 + 1.5)
        t_kantele.add(["D5", "F#5", "G5", "B4"][bar % 4], 2.6, 0.54)

    # Medieval Spruce Psaltery: crisp triple-wire rhythmic filigree in S2 9/8, S3 & S5
    for bar in range(16):
        b0 = S2 + bar * 4.5
        for off, p, v in [(0.0, "E5", 0.72), (1.5, "B4", 0.66), (3.0, "G5", 0.74)]:
            t_psaltery.seek(b0 + off)
            t_psaltery.add(p, 0.80, v)
    for bar in range(16):
        b0 = S3 + bar * 4
        for off, p, v in [(0.5, "D5", 0.74), (1.5, "F5", 0.76), (2.5, "C5", 0.70), (3.25, "G5", 0.74)]:
            t_psaltery.seek(b0 + off)
            t_psaltery.add(p, 0.55, v)
    for bar in range(18):
        b0 = S5 + bar * 4
        for off, p, v in [(0.5, "D5", 0.74), (2.0, "F#5", 0.78), (3.25, "B4", 0.70)]:
            t_psaltery.seek(b0 + off)
            t_psaltery.add(p, 0.65, v)

    # ------------------------------------------------------------------
    # 3. FOUNDATION: EBASS (+ BAXANDALL + NYCOMP), DRUMBOX (+ SPL) & ROOM PERC (+ LISTENMIC)
    # ------------------------------------------------------------------
    t_bass = Lane()
    t_kit = Lane()
    t_room = Lane()

    for bar in range(16):
        b0 = S1 + bar * 4
        r = ["G1", "D2", "E1", "C2"][bar % 4]
        t_bass.seek(b0)
        t_bass.add(r, 1.5, 0.90)
        t_bass.add(r, 1.0, 0.82)
        t_bass.add(r, 1.5, 0.88)
    for bar in range(16):
        b0 = S2 + bar * 4.5
        r = ["E1", "C2", "A1", "B1"][bar % 4]
        t_bass.seek(b0)
        t_bass.add(r, 1.5, 0.88)
        t_bass.add(r, 1.5, 0.82)
        t_bass.add(r, 1.4, 0.86)
    for bar in range(16):
        b0 = S3 + bar * 4
        r = ["G1", "F1", "C2", "D2"][bar % 4]
        t_bass.seek(b0)
        t_bass.add(r, 1.5, 0.90)
        t_bass.add(r, 1.0, 0.82)
        t_bass.add(r, 1.5, 0.88)
    for bar in range(18):
        b0 = S5 + bar * 4
        r = ["G1", "D2", "E1", "C2"][bar % 4]
        t_bass.seek(b0)
        t_bass.add(r, 1.5, 0.90)
        t_bass.add(r, 1.0, 0.82)
        t_bass.add(r, 1.5, 0.88)
    for bar in range(10):
        b0 = S6 + bar * 4.5
        r = ["G1", "F1", "C2", "D2"][bar % 4]
        t_bass.seek(b0)
        t_bass.add(r, 1.5, 0.88)
        t_bass.add(r, 1.5, 0.82)
        t_bass.add(r, 1.4, 0.84)
    t_bass.seek(S6 + 45.0)
    t_bass.add("G1", 3.5, 0.64)

    # Drumbox TR-909 (+ SPL Transient Designer live attack): S1, S3, S5 (rests in S2 9/8, S4 valley & S6 acoustic 9/8 finale)
    for start_b, n_bars in [(S1, 16), (S3, 16), (S5, 18)]:
        for bar in range(n_bars):
            b0 = start_b + bar * 4
            for off, p, v in [(0.0, "C2", 0.96), (0.5, "F#4", 0.58), (1.0, "D3", 0.92), (1.5, "F#4", 0.54),
                              (1.75, "F#4", 0.44), (2.0, "C2", 0.94), (2.5, "F#4", 0.60), (3.0, "D3", 0.94), (3.5, "A4", 0.64)]:
                t_kit.seek(b0 + off)
                t_kit.add(p, 0.20, v)

    # Secondary room kit (+ 1979 SSL 4000E Listen-Mic room-exploder): S2 9/8 & S3/S5/S6 syncopated accents
    for bar in range(16):
        b0 = S2 + bar * 4.5
        for off, p, v in [(0.0, "C2", 0.78), (1.5, "D3", 0.74), (2.75, "F#4", 0.52), (3.0, "C2", 0.76), (4.0, "D3", 0.70)]:
            t_room.seek(b0 + off)
            t_room.add(p, 0.20, v)
    for start_b, n_bars in [(S3, 16), (S5, 18)]:
        for bar in range(n_bars):
            b0 = start_b + bar * 4
            for off, p, v in [(0.75, "D3", 0.58), (2.75, "D3", 0.62), (3.75, "A4", 0.56)]:
                t_room.seek(b0 + off)
                t_room.add(p, 0.20, v)
    for bar in range(10):
        b0 = S6 + bar * 4.5
        for off, p, v in [(0.0, "C2", 0.80), (1.5, "D3", 0.78), (3.0, "C2", 0.76), (3.75, "A4", 0.64)]:
            t_room.seek(b0 + off)
            t_room.add(p, 0.20, v)

    return {
        "meta": {
            "title": "G-Major Motorik — Concert Cimbaloms, Classic Wah Pedals, Transient Shapers & Mastering EQs",
            "artist": "chirpers",
            "album": "Demo Tape",
            "track": 5,
        },
        "about": (
            "Demo Tape t5 v4 (live z106 pin ef7deec9): keeps t5's 6-movement Motorik-Carnival "
            "380-beat form (132 bpm 4/4 G Major -> 108 bpm 9/8 E Harmonic Minor -> 148 bpm 4/4 "
            "G Mixolydian -> 84 bpm 3/4 hushed Ab Lydian valley -> 132 bpm 4/4 reprise -> "
            "108 bpm 9/8 finale; ~195.4 s) while showcasing all 4 newly live z106 engines and "
            "all 20 modes: 5 new libguard-clean wahbox-* patches (crybaby, vox846, wh10, morley, "
            "qzone), all 5 inline cimbalom instruments (cimbalom, yangqin, bandura, kantele, "
            "psaltery), all 5 inline transbox processors (spl, listenmic, nycomp, drawmer, "
            "envelope), and all 5 inline mastereq units (maag, massive, baxandall, sonicmax, gml8200)."
        ),
        "event_stable": True,
        "tempo": [
            {"at": "0b", "bpm": 132, "meter": "4/4"},
            {"at": f"{S2}b", "bpm": 108, "meter": "9/8"},
            {"at": f"{S3}b", "bpm": 148, "meter": "4/4"},
            {"at": f"{S4}b", "bpm": 84, "meter": "3/4"},
            {"at": f"{S5}b", "bpm": 132, "meter": "4/4"},
            {"at": f"{S6}b", "bpm": 108, "meter": "9/8"},
        ],
        "tracks": [
            # --- 1. WAHBOX (5 NEW libguard-CLEAN PATCHES) + MASTEREQ (sonicmax, massive) + TRANSBOX (drawmer) ---
            {
                "name": "wahbox-crybaby-sonicmax",
                "gain": "-4.6dB",
                "pan": -0.16,
                "auto": {
                    "ped": {"points": pts_list([(0, 0.25), (32, 0.88), (60, 0.35), (256, 0.30), (296, 0.90), (355, 0.45)])},
                },
                "patch": {
                    "extends": "wahbox-crybaby",
                    "fx": [
                        {
                            "type": "wahbox", "kind": "crybaby",
                            "pedal": {"value": 0.18, "mod": [{"src": "auto.ped", "amount": 0.72}]},
                            "q": 0.68, "drive": 0.44, "range": 0.78, "spread": 0.68, "mix": 0.92,
                        },
                        "mastereq kind=sonicmax low=0.58 mid=0.52 air=0.70 drive=0.30 spread=0.46 mix=0.86",
                    ],
                },
                "score": t_crybaby.finish(),
            },
            {
                "name": "wahbox-vox846-massive",
                "gain": "-5.0dB",
                "pan": 0.18,
                "patch": {
                    "extends": "wahbox-vox846",
                    "fx": [
                        "wahbox kind=vox846 pedal=0.50 q=0.58 drive=0.34 range=0.68 spread=0.70 mix=0.88",
                        "mastereq kind=massive low=0.62 mid=0.54 air=0.68 drive=0.44 spread=0.52 mix=0.88",
                        "chamber kind=musikverein decay=0.44 damp=0.46 spin=0.22 predelay=0.14 spread=0.72 mix=0.18",
                    ],
                },
                "score": t_vox846.finish(),
            },
            {
                "name": "wahbox-wh10-solo",
                "gain": "-4.6dB",
                "pan": 0.20,
                "auto": {
                    "ped": {"points": pts_list([(64, 0.28), (108, 0.92), (132, 0.40), (264, 0.35), (312, 0.92)])},
                },
                "patch": {
                    "extends": "wahbox-wh10",
                    "fx": [
                        {
                            "type": "wahbox", "kind": "wh10",
                            "pedal": {"value": 0.20, "mod": [{"src": "auto.ped", "amount": 0.74}]},
                            "q": 0.76, "drive": 0.56, "range": 0.86, "spread": 0.68, "mix": 0.94,
                        },
                        "chamber kind=goldstar decay=0.38 damp=0.46 spin=0.20 predelay=0.10 spread=0.66 mix=0.16",
                    ],
                },
                "score": t_wh10.finish(),
            },
            {
                "name": "wahbox-morley-shimmer",
                "gain": "-5.6dB",
                "pan": -0.24,
                "patch": {"extends": "wahbox-morley"},
                "score": t_morley.finish(),
            },
            {
                "name": "wahbox-qzone-drawmer",
                "gain": "-4.8dB",
                "pan": -0.18,
                "patch": {
                    "extends": "wahbox-qzone",
                    "fx": [
                        "wahbox kind=qzone pedal=0.64 q=0.72 drive=0.48 range=0.80 spread=0.68 mix=0.94",
                        "transbox kind=drawmer attack=0.74 sustain=0.36 tone=0.72 drive=0.38 spread=0.50 mix=0.86",
                    ],
                },
                "score": t_qzone.finish(),
            },

            # --- 2. CIMBALOM (ALL 5 INLINE) + TRANSBOX (envelope) + MASTEREQ (maag, gml8200) ---
            {
                "name": "cimbalom-concert-envelope",
                "gain": "-4.6dB",
                "pan": 0.14,
                "auto": {
                    "hm": {"points": pts_list([(0, 0.42), (48, 0.86), (288, 0.90), (355, 0.48)])},
                },
                "patch": {
                    "synth": {
                        "layers": [{"type": "cimbalom", "cimbalom": {
                            "kind": "cimbalom", "courses": 0.72, "body": 0.68, "spread": 0.76,
                            "damp": 0.16, "shimmer": 0.72,
                            "hammer": {"value": 0.36, "mod": [{"src": "auto.hm", "amount": 0.56}]},
                        }}],
                        "amp": "a=2ms d=200ms s=0.86 r=220ms",
                    },
                    "fx": [
                        "transbox kind=envelope attack=0.76 sustain=0.52 tone=0.74 drive=0.32 spread=0.54 mix=0.88",
                    ],
                },
                "score": t_cimbalom.finish(),
            },
            {
                "name": "cimbalom-yangqin-maag",
                "gain": "-4.8dB",
                "pan": -0.22,
                "patch": {
                    "synth": {
                        "layers": [{"type": "cimbalom", "cimbalom": {
                            "kind": "yangqin", "courses": 0.74, "body": 0.64, "spread": 0.78,
                            "hammer": 0.76, "damp": 0.14, "shimmer": 0.78,
                        }}],
                        "amp": "a=1.5ms d=190ms s=0.84 r=200ms",
                    },
                    "fx": [
                        "mastereq kind=maag low=0.52 mid=0.50 air=0.80 drive=0.28 spread=0.50 mix=0.90",
                    ],
                },
                "score": t_yangqin.finish(),
            },
            {
                "name": "cimbalom-bandura-gml8200",
                "gain": "-4.8dB",
                "pan": -0.12,
                "patch": {
                    "synth": {
                        "layers": [{"type": "cimbalom", "cimbalom": {
                            "kind": "bandura", "courses": 0.66, "body": 0.74, "spread": 0.74,
                            "hammer": 0.56, "damp": 0.14, "shimmer": 0.64,
                        }}],
                        "amp": "a=4ms d=220ms s=0.88 r=240ms",
                    },
                    "fx": [
                        "mastereq kind=gml8200 low=0.58 mid=0.48 air=0.68 drive=0.24 spread=0.46 mix=0.88",
                    ],
                },
                "score": t_bandura.finish(),
            },
            {
                "name": "cimbalom-kantele-shimmer",
                "gain": "-5.6dB",
                "pan": 0.26,
                "patch": {
                    "synth": {
                        "layers": [{"type": "cimbalom", "cimbalom": {
                            "kind": "kantele", "courses": 0.68, "body": 0.66, "spread": 0.78,
                            "hammer": 0.52, "damp": 0.10, "shimmer": 0.80,
                        }}],
                        "amp": "a=3ms d=240ms s=0.86 r=260ms",
                    },
                    "fx": [
                        "chamber kind=capitol decay=0.44 damp=0.44 spin=0.24 predelay=0.12 spread=0.74 mix=0.20",
                    ],
                },
                "score": t_kantele.finish(),
            },
            {
                "name": "cimbalom-psaltery-filigree",
                "gain": "-5.2dB",
                "pan": 0.24,
                "patch": {
                    "synth": {
                        "layers": [{"type": "cimbalom", "cimbalom": {
                            "kind": "psaltery", "courses": 0.76, "body": 0.62, "spread": 0.74,
                            "hammer": 0.78, "damp": 0.18, "shimmer": 0.76,
                        }}],
                        "amp": "a=1.5ms d=180ms s=0.82 r=190ms",
                    },
                },
                "score": t_psaltery.finish(),
            },

            # --- 3. FOUNDATION: EBASS (+ BAXANDALL + NYCOMP), DRUMBOX (+ SPL) & ROOM PERC (+ LISTENMIC) ---
            {
                "name": "ebass-baxandall-nycomp",
                "gain": "-1.6dB",
                "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{"type": "ebass", "ebass": {
                            "kind": "pbass", "attack": 0.60, "body": 0.68, "spread": 0.22,
                            "tone": 0.56, "growl": 0.36, "mute": 0.10,
                        }}],
                        "amp": "a=3ms d=180ms s=0.86 r=160ms",
                    },
                    "fx": [
                        "mastereq kind=baxandall low=0.66 mid=0.50 air=0.48 drive=0.30 spread=0.24 mix=0.86",
                        "transbox kind=nycomp attack=0.68 sustain=0.56 tone=0.58 drive=0.42 spread=0.28 mix=0.84",
                    ],
                },
                "score": t_bass.finish(),
            },
            {
                "name": "drumbox-tr909-spl",
                "gain": "-0.6dB",
                "pan": 0.0,
                "auto": {
                    "atk": {"points": pts_list([(0, 0.64), (160, 0.86), (280, 0.88), (350, 0.68)])},
                },
                "patch": {
                    "extends": "drumbox-tr909",
                    "fx": [
                        {
                            "type": "transbox", "kind": "spl",
                            "attack": {"value": 0.54, "mod": [{"src": "auto.atk", "amount": 0.36}]},
                            "sustain": 0.52, "tone": 0.72, "drive": 0.36, "spread": 0.44, "mix": 0.86,
                        },
                    ],
                },
                "score": t_kit.finish(),
            },
            {
                "name": "drumbox-tr808-listenmic",
                "gain": "-5.2dB",
                "pan": 0.08,
                "patch": {
                    "extends": "drumbox-tr808",
                    "fx": [
                        "transbox kind=listenmic attack=0.78 sustain=0.72 tone=0.68 drive=0.52 spread=0.62 mix=0.86",
                    ],
                },
                "score": t_room.finish(),
            },
        ],
        "master": {
            "gain": "0.0dB",
            "fx": [
                "gain gain=-2.6dB",
                "filter kind=hp cutoff=26Hz",
                "filter kind=lowshelf cutoff=155Hz gain=7.2dB",
                "filter kind=peak cutoff=860Hz q=0.55 gain=-4.4dB",
                "filter kind=highshelf cutoff=5200Hz gain=1.8dB",
                "limiter ceiling=-1.2dB",
            ],
        },
    }


def main() -> None:
    song = build_song()
    out = json.dumps(song, indent=2) + "\n"
    OUT.write_text(out)
    print(f"Wrote {OUT} ({len(out)} bytes, {END} beats, {len(song['tracks'])} tracks)")


if __name__ == "__main__":
    main()
