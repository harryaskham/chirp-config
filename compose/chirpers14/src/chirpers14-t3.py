#!/usr/bin/env python3
"""Generate chirpers14-t3 v12 'F# Lydian Canopy — Theater & Combo Organs, Diode Ring Modulators & Boutique Overdrives' (live z102 pin d87d09b1).

Keeps chirpers14-t3's F# Lydian Canopy sonic world and 2:4:3 metric modulation (80 bpm 5/4 ->
160 bpm 4/4 DnB with 12-bar halftime bridge -> 120 bpm 7/8 A Lydian -> hushed 5/4 valley ->
160 bpm 4/4 full return -> transfigured 5/4 coda; 440 beats, 224.0 s) while spotlighting ALL
THREE newly live z102 engines (all 15 modes):
  - ringbank (x5 via 5 new libguard-clean ringbank-*.yaml patches): moog102, gonkulator, ehxring, ringstinger, dalek
  - comboorgan (x5 inline): tibia, lowrey, philicorda, gibson101, yamahayc
  - overdrive (x5 inline): klon, rangemaster, ep3, bluesbreaker, zendrive
"""

from __future__ import annotations

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "songs" / "chirpers14-t3.yaml"

# Exact arithmetic form (beats)
B_S1 = 0
B_S2 = 60       # 12 bars of 5/4 @ 80 bpm
B_S3 = 220      # 40 bars of 4/4 @ 160 bpm (halftime bridge 132..180b)
B_S4 = 332      # 32 bars of 7/8 (3.5 beats each = 112 beats @ 120 bpm)
B_S5 = 362      # 6 bars of 5/4 @ 80 bpm
B_S6 = 410      # 12 bars of 4/4 @ 160 bpm
B_END = 440     # 6 bars of 5/4 @ 80 bpm (224.0 s total)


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

    def finish(self, end: float = B_END) -> str:
        self.seek(end)
        return " ".join(self.toks)


def build_song() -> dict:
    # ------------------------------------------------------------------
    # 1. COMBOORGAN (ALL 5 1927-1970 ORGANS INLINE) + OVERDRIVE (klon, rangemaster, ep3)
    # ------------------------------------------------------------------
    t_tibia = Lane()
    t_lowrey = Lane()
    t_philicorda = Lane()
    t_gibson = Lane()
    t_yamahayc = Lane()

    # S1 (0..60b, 5/4 F# Lydian): Wurlitzer Tibia Clausa cinema canopy swells + hushed S4 valley + S6 coda
    lyd_ch = ["F#3,A#3,C#4,E#4", "G#3,B#3,D#4,F#4", "D#3,F#3,A#3,C#4", "C#3,E#3,G#3,B#3"]
    for bar in range(12):
        t_tibia.seek(B_S1 + bar * 5)
        t_tibia.add(lyd_ch[bar % 4], 4.6, 0.56 if bar < 6 else 0.64)
    for bar in range(6):
        t_tibia.seek(B_S4 + bar * 5)
        t_tibia.add(lyd_ch[bar % 4], 4.6, 0.28)
    for bar in range(5):
        t_tibia.seek(B_S6 + bar * 5)
        t_tibia.add(lyd_ch[bar % 4] if bar < 4 else "F#3,A#3,C#4,E#4", 4.4 if bar < 4 else 4.0, 0.44 - bar * 0.06)

    # Lowrey Berkshire marimba-repeat pulse: S1 5/4 canopy & S3 7/8 A Lydian dance
    for bar in range(12):
        b0 = B_S1 + bar * 5
        arp = [["F#4", "A#4", "C#5", "E#5", "C#5"], ["G#4", "C5", "D#5", "F#5", "D#5"],
               ["D#4", "F#4", "A#4", "C#5", "A#4"], ["C#4", "E#4", "G#4", "C5", "G#4"]][bar % 4]
        for i, p in enumerate(arp):
            t_lowrey.seek(b0 + i * 1.0)
            t_lowrey.add(p, 0.85, 0.62)
    a_lyd_arps = [
        ["A4", "C#5", "E5", "G#5", "D#5", "C#5", "B4"],
        ["B4", "D#5", "F#5", "A5", "E5", "D#5", "C#5"],
        ["F#4", "A4", "C#5", "E5", "D#5", "C#5", "A4"],
        ["E4", "G#4", "B4", "D#5", "C#5", "B4", "G#4"],
    ]
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        seq = a_lyd_arps[bar % 4]
        for i, p in enumerate(seq):
            t_lowrey.seek(b0 + i * 0.5)
            t_lowrey.add(p, 0.42, 0.68 if i in (0, 3, 5) else 0.54)

    # Philips Philicorda (+ EP-3 JFET preamp): S2 160 bpm 4/4 chords, halftime bridge & S5 return
    for bar in range(40):
        b0 = B_S2 + bar * 4
        ch = lyd_ch[(bar // 2) % 4]
        t_philicorda.seek(b0)
        if 18 <= bar < 30:  # halftime bridge (132..180b)
            t_philicorda.add(ch, 3.6, 0.52)
        else:
            t_philicorda.add(ch, 1.5, 0.68)
            t_philicorda.seek(b0 + 2.25)
            t_philicorda.add(ch, 1.25, 0.60)
    for bar in range(12):
        b0 = B_S5 + bar * 4
        ch = lyd_ch[(bar // 2) % 4]
        t_philicorda.seek(b0)
        t_philicorda.add(ch, 1.5, 0.72)
        t_philicorda.seek(b0 + 2.25)
        t_philicorda.add(ch, 1.25, 0.66)

    # Gibson Kalamazoo G-101 (+ Klon Centaur OD): S2 DnB canopy riff & S5 climactic return
    gib_riff = [
        ("F#4", 1.5, 0.84), ("A#4", 1.0, 0.78), ("C#5", 1.5, 0.88),
        ("E#5", 1.0, 0.86), ("D#5", 1.5, 0.84), ("C#5", 1.5, 0.80),
        ("B#4", 1.5, 0.82), ("A#4", 1.0, 0.76), ("G#4", 1.5, 0.82),
        ("A#4", 1.0, 0.78), ("C#5", 1.5, 0.86), ("F#4", 1.5, 0.76),
    ]
    for start in [B_S2, B_S2 + 16, B_S2 + 32, B_S2 + 48, B_S2 + 120, B_S2 + 136, B_S5, B_S5 + 16, B_S5 + 32]:
        t_gibson.seek(start)
        for p, d, v in gib_riff:
            t_gibson.add(p, d, v)

    # Yamaha YC-45D (+ Dallas Rangemaster treble boost): S3 7/8 A-Lydian lead & S5 climax
    a_lyd_mel = [
        ("A4", 1.0, 0.80), ("C#5", 0.5, 0.76), ("D#5", 1.0, 0.84), ("E5", 1.0, 0.86),
        ("F#5", 1.0, 0.88), ("E5", 0.5, 0.78), ("D#5", 1.0, 0.82), ("C#5", 1.0, 0.80),
        ("B4", 1.0, 0.78), ("D#5", 0.5, 0.80), ("E5", 1.0, 0.84), ("G#5", 1.0, 0.88),
        ("F#5", 1.5, 0.86), ("E5", 1.0, 0.80), ("C#5", 1.0, 0.78),
    ]
    for rep in range(7):
        t_yamahayc.seek(B_S3 + 7 + rep * 14)
        for p, d, v in a_lyd_mel:
            t_yamahayc.add(p, d, v)
    t_yamahayc.seek(B_S5 + 16)
    for rep in range(2):
        for p, d, v in gib_riff:
            t_yamahayc.add(p, d, v * 0.94)

    # ------------------------------------------------------------------
    # 2. RINGBANK (5 NEW libguard-CLEAN PATCHES: moog102, gonkulator, ehxring, ringstinger, dalek)
    # ------------------------------------------------------------------
    t_moog102 = Lane()
    t_gonk = Lane()
    t_ehx = Lane()
    t_stinger = Lane()
    t_dalek = Lane()

    # Moogerfooger MF-102: S1 canopy answer melody, S2 halftime bridge, S4 valley, S6 coda
    for bar in range(6):
        t_moog102.seek(B_S1 + 10 + bar * 5)
        for p, d, v in [("C#5", 1.5, 0.70), ("E#5", 1.5, 0.74), ("D#5", 2.0, 0.68)]:
            t_moog102.add(p, d, v)
    for rep in range(3):
        t_moog102.seek(B_S2 + 72 + rep * 16)  # halftime bridge 132..180b
        for p, d, v in [("F#4", 4.0, 0.66), ("A#4", 4.0, 0.70), ("C#5", 4.0, 0.72), ("B#4", 4.0, 0.66)]:
            t_moog102.add(p, d, v)
    t_moog102.seek(B_S4 + 5)
    for p, d, v in [("C#5", 5.0, 0.34), ("A#4", 5.0, 0.30), ("G#4", 5.0, 0.28), ("F#4", 5.0, 0.26)]:
        t_moog102.add(p, d, v)
    t_moog102.seek(B_S6 + 5)
    for p, d, v in [("C#5", 5.0, 0.42), ("A#4", 5.0, 0.36), ("F#4", 5.0, 0.30)]:
        t_moog102.add(p, d, v)

    # DOD Gonkulator: S2 DnB metallic riff & S5 climax drive
    for start in [B_S2 + 32, B_S2 + 48, B_S2 + 120, B_S2 + 136, B_S5, B_S5 + 16, B_S5 + 32]:
        t_gonk.seek(start)
        for p, d, v in [
            ("F#3", 1.5, 0.80), ("F#3", 0.5, 0.70), ("C#4", 1.0, 0.84), ("B#3", 1.0, 0.78),
            ("A#3", 1.5, 0.82), ("G#3", 0.5, 0.72), ("F#3", 2.0, 0.78),
            ("G#3", 1.5, 0.80), ("B#3", 0.5, 0.72), ("D#4", 1.0, 0.84), ("C#4", 1.0, 0.80),
            ("A#3", 2.0, 0.78), ("F#3", 2.0, 0.74),
        ]:
            t_gonk.add(p, d, v)

    # EHX Frequency Analyzer bell chimes: S1, S3 7/8 accents, S4 valley, S6 coda
    for bar in range(12):
        t_ehx.seek(B_S1 + bar * 5 + 2.5)
        t_ehx.add(["E#5", "F#5", "C#5", "B#4"][bar % 4], 2.0, 0.54)
    for bar in range(0, 32, 2):
        t_ehx.seek(B_S3 + bar * 3.5)
        t_ehx.add(["A5", "D#5", "E5", "G#5"][(bar // 2) % 4], 3.0, 0.56)
    for bar in range(5):
        t_ehx.seek(B_S4 + bar * 5)
        t_ehx.add(["F#5", "C#5", "A#4", "G#4", "F#4"][bar], 4.2, 0.28)
    for bar in range(4):
        t_ehx.seek(B_S6 + bar * 5)
        t_ehx.add(["E#5", "C#5", "A#4", "F#4"][bar], 4.0, 0.36 - bar * 0.05)

    # Lovetone Ring Stinger octave-fuzz VCO solo: S3 7/8 second half & S5 grand return
    for rep in range(4):
        t_stinger.seek(B_S3 + 49 + rep * 14)
        for p, d, v in [
            ("D#5", 1.5, 0.82), ("E5", 1.0, 0.86), ("G#5", 1.0, 0.88),
            ("F#5", 1.5, 0.84), ("D#5", 1.0, 0.80), ("C#5", 1.0, 0.78),
            ("A4", 1.5, 0.80), ("B4", 1.0, 0.82), ("D#5", 1.0, 0.86),
            ("C#5", 2.0, 0.82), ("A4", 1.5, 0.76),
        ]:
            t_stinger.add(p, d, v)
    t_stinger.seek(B_S5 + 16)
    for rep in range(2):
        for p, d, v in [
            ("F#5", 2.0, 0.86), ("E#5", 1.0, 0.84), ("D#5", 1.0, 0.82),
            ("C#5", 2.0, 0.86), ("A#4", 2.0, 0.80),
            ("B#4", 2.0, 0.84), ("C#5", 2.0, 0.86), ("F#5", 4.0, 0.88),
        ]:
            t_stinger.add(p, d, v)

    # BBC Radiophonic Workshop Dalek: S2 halftime bridge spectral texture & S3 7/8 rhythmic stabs
    for rep in range(3):
        t_dalek.seek(B_S2 + 72 + rep * 16)
        for p, d, v in [("F#3,C#4", 3.5, 0.60), ("G#3,D#4", 3.5, 0.62), ("D#3,A#3", 3.5, 0.58), ("C#3,G#3", 3.5, 0.58)]:
            t_dalek.add(p, d, v)
    for bar in range(16):
        b0 = B_S3 + bar * 7.0
        t_dalek.seek(b0 + 2.0)
        t_dalek.add(["A3,E4", "B3,F#4", "F#3,C#4", "E3,B3"][bar % 4], 1.25, 0.64)

    # ------------------------------------------------------------------
    # 3. OVERDRIVE SHOWCASE LEADS/BASS (bluesbreaker + zendrive) & DRUMBOX PULSE
    # ------------------------------------------------------------------
    t_bass = Lane()
    t_zen = Lane()
    t_drums = Lane()

    # Electric Bass (+ Marshall Bluesbreaker OD): anchors all 6 sections (except hushed valley)
    for bar in range(12):
        b0 = B_S1 + bar * 5
        r = ["F#1", "G#1", "D#2", "C#2"][bar % 4]
        t_bass.seek(b0)
        t_bass.add(r, 2.5, 0.82)
        t_bass.add(r, 2.0, 0.72)
    for bar in range(40):
        b0 = B_S2 + bar * 4
        r = ["F#1", "G#1", "D#2", "C#2"][(bar // 2) % 4]
        t_bass.seek(b0)
        if 18 <= bar < 30:
            t_bass.add(r, 3.6, 0.74)
        else:
            t_bass.add(r, 1.25, 0.88)
            t_bass.add(r, 1.25, 0.80)
            t_bass.add(r, 1.5, 0.84)
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        r = ["A1", "B1", "F#1", "E1"][bar % 4]
        t_bass.seek(b0)
        t_bass.add(r, 1.5, 0.86)
        t_bass.add(r, 1.0, 0.78)
        t_bass.add(r, 0.9, 0.82)
    for bar in range(12):
        b0 = B_S5 + bar * 4
        r = ["F#1", "G#1", "D#2", "C#2"][(bar // 2) % 4]
        t_bass.seek(b0)
        t_bass.add(r, 1.25, 0.90)
        t_bass.add(r, 1.25, 0.82)
        t_bass.add(r, 1.5, 0.86)
    for bar in range(4):
        t_bass.seek(B_S6 + bar * 5)
        t_bass.add(["F#1", "G#1", "D#2", "F#1"][bar], 4.2, 0.56 - bar * 0.08)

    # Hermida Zendrive / Dumble ODS singing fusion lead (over SynthAxe): S2 bridge & S5 soaring climax
    for rep in range(2):
        t_zen.seek(B_S2 + 76 + rep * 20)
        for p, d, v in [
            ("A#4", 2.0, 0.76), ("C#5", 2.0, 0.80), ("E#5", 3.0, 0.84), ("D#5", 1.0, 0.78),
            ("C#5", 2.0, 0.80), ("B#4", 2.0, 0.78), ("A#4", 4.0, 0.82),
        ]:
            t_zen.add(p, d, v)
    t_zen.seek(B_S5)
    for rep in range(3):
        for p, d, v in [
            ("F#4", 1.5, 0.80), ("A#4", 1.5, 0.84), ("C#5", 1.0, 0.86), ("E#5", 2.0, 0.90),
            ("D#5", 1.5, 0.84), ("C#5", 1.5, 0.82), ("B#4", 1.0, 0.80), ("A#4", 2.0, 0.84),
            ("C#5", 2.0, 0.86), ("F#5", 2.0, 0.88),
        ]:
            t_zen.add(p, d, v)

    # Drumbox TR-909 + TR-808 register-mapped 2:4:3 pulse (5/4 S1 light -> 160 bpm DnB S2 -> 7/8 S3 -> silent S4 valley -> 160 bpm S5)
    for bar in range(4, 12):
        b0 = B_S1 + bar * 5
        for off, p, v in [(0.0, "C2", 0.76), (1.5, "F#4", 0.46), (2.0, "D3", 0.68), (3.0, "C2", 0.72), (3.5, "F#4", 0.50), (4.0, "D3", 0.70)]:
            t_drums.seek(b0 + off)
            t_drums.add(p, 0.30, v)
    for bar in range(40):
        b0 = B_S2 + bar * 4
        if 18 <= bar < 30:  # halftime bridge
            for off, p, v in [(0.0, "C2", 0.86), (1.0, "F#4", 0.48), (2.0, "D3", 0.82), (3.0, "F#4", 0.52), (3.5, "C2", 0.70)]:
                t_drums.seek(b0 + off)
                t_drums.add(p, 0.30, v)
        else:  # crisp 160 bpm DnB two-step with 16th ghosts
            for off, p, v in [(0.0, "C2", 0.96), (0.5, "F#4", 0.56), (1.0, "D3", 0.92), (1.5, "F#4", 0.52),
                              (2.0, "F#4", 0.58), (2.5, "C2", 0.90), (3.0, "D3", 0.94), (3.5, "A4", 0.64)]:
                t_drums.seek(b0 + off)
                t_drums.add(p, 0.25, v)
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        for off, p, v in [(0.0, "C2", 0.90), (0.5, "F#4", 0.52), (1.0, "D3", 0.84), (1.5, "C2", 0.82),
                          (2.0, "F#4", 0.56), (2.5, "D3", 0.86), (3.0, "A4", 0.60)]:
            t_drums.seek(b0 + off)
            t_drums.add(p, 0.25, v)
    for bar in range(12):
        b0 = B_S5 + bar * 4
        for off, p, v in [(0.0, "C2", 0.98), (0.5, "F#4", 0.58), (1.0, "D3", 0.94), (1.5, "F#4", 0.54),
                          (2.0, "F#4", 0.60), (2.5, "C2", 0.92), (3.0, "D3", 0.96), (3.5, "A4", 0.66)]:
            t_drums.seek(b0 + off)
            t_drums.add(p, 0.25, v)

    return {
        "meta": {
            "title": "F# Lydian Canopy — Theater & Combo Organs, Diode Ring Modulators & Boutique Overdrives",
            "artist": "chirpers",
            "album": "Demo Tape",
            "track": 3,
        },
        "about": (
            "Demo Tape t3 v12 (live z102 pin d87d09b1): keeps t3's F# Lydian Canopy 2:4:3 "
            "metric modulation (80 bpm 5/4 -> 160 bpm 4/4 DnB & halftime bridge -> 120 bpm 7/8 "
            "A Lydian -> hushed 5/4 valley -> 160 bpm return -> 5/4 coda; 440 beats, 224.0 s) "
            "while showcasing all 3 newly live z102 engines and all 15 modes: 5 new libguard-clean "
            "ringbank-* patches (moog102, gonkulator, ehxring, ringstinger, dalek) plus inline "
            "comboorgan x5 (tibia, lowrey, philicorda, gibson101, yamahayc) and inline overdrive x5 "
            "(klon, rangemaster, ep3, bluesbreaker, zendrive)."
        ),
        "event_stable": True,
        "tempo": [
            {"at": "0b", "bpm": 80, "meter": "5/4"},
            {"at": f"{B_S2}b", "bpm": 160, "meter": "4/4"},
            {"at": f"{B_S3}b", "bpm": 120, "meter": "7/8"},
            {"at": f"{B_S4}b", "bpm": 80, "meter": "5/4"},
            {"at": f"{B_S5}b", "bpm": 160, "meter": "4/4"},
            {"at": f"{B_S6}b", "bpm": 80, "meter": "5/4"},
        ],
        "tracks": [
            # --- 1. COMBOORGAN (ALL 5 INLINE) + OVERDRIVE (ep3, klon, rangemaster) ---
            {
                "name": "comboorgan-tibia-canopy",
                "gain": "-5.2dB",
                "pan": -0.14,
                "auto": {
                    "sw": {"points": pts_list([(0, 0.36), (55, 0.84), (340, 0.30), (420, 0.52), (436, 0.25)])},
                },
                "patch": {
                    "synth": {
                        "layers": [{"type": "comboorgan", "comboorgan": {
                            "kind": "tibia", "perc": 0.42, "drive": 0.24, "spread": 0.78,
                            "drawbar": 0.62, "vibrato": 0.56,
                            "swell": {"value": 0.32, "mod": [{"src": "auto.sw", "amount": 0.56}]},
                        }}],
                        "amp": "a=24ms d=220ms s=0.86 r=320ms",
                    },
                    "fx": ["chamber kind=musikverein decay=0.52 damp=0.42 spin=0.28 predelay=0.12 spread=0.76 mix=0.22"],
                },
                "score": t_tibia.finish(),
            },
            {
                "name": "comboorgan-lowrey-pulse",
                "gain": "-5.8dB",
                "pan": 0.20,
                "patch": {
                    "synth": {
                        "layers": [{"type": "comboorgan", "comboorgan": {
                            "kind": "lowrey", "perc": 0.68, "drive": 0.28, "spread": 0.72,
                            "drawbar": 0.68, "vibrato": 0.52, "swell": 0.76,
                        }}],
                        "amp": "a=6ms d=180ms s=0.78 r=220ms",
                    },
                },
                "score": t_lowrey.finish(),
            },
            {
                "name": "comboorgan-philicorda-ep3",
                "gain": "-5.4dB",
                "pan": -0.22,
                "auto": {
                    "dr": {"points": pts_list([(60, 0.42), (124, 0.80), (156, 0.36), (390, 0.86)])},
                },
                "patch": {
                    "synth": {
                        "layers": [{"type": "comboorgan", "comboorgan": {
                            "kind": "philicorda", "perc": 0.44, "drive": 0.36, "spread": 0.74,
                            "vibrato": 0.42, "swell": 0.74,
                            "drawbar": {"value": 0.34, "mod": [{"src": "auto.dr", "amount": 0.54}]},
                        }}],
                        "amp": "a=10ms d=200ms s=0.82 r=240ms",
                    },
                    "fx": ["overdrive kind=ep3 gain=0.58 tone=0.66 voice=0.54 headroom=0.72 spread=0.58 mix=0.86"],
                },
                "score": t_philicorda.finish(),
            },
            {
                "name": "comboorgan-gibson101-klon",
                "gain": "-4.8dB",
                "pan": 0.16,
                "patch": {
                    "synth": {
                        "layers": [{"type": "comboorgan", "comboorgan": {
                            "kind": "gibson101", "perc": 0.62, "drive": 0.44, "spread": 0.70,
                            "drawbar": 0.76, "vibrato": 0.38, "swell": 0.82,
                        }}],
                        "amp": "a=4ms d=160ms s=0.80 r=180ms",
                    },
                    "fx": ["overdrive kind=klon gain=0.64 tone=0.68 voice=0.66 headroom=0.82 spread=0.52 mix=0.92"],
                },
                "score": t_gibson.finish(),
            },
            {
                "name": "comboorgan-yamahayc-rangemaster",
                "gain": "-5.0dB",
                "pan": -0.18,
                "patch": {
                    "synth": {
                        "layers": [{"type": "comboorgan", "comboorgan": {
                            "kind": "yamahayc", "perc": 0.58, "drive": 0.48, "spread": 0.74,
                            "drawbar": 0.80, "vibrato": 0.48, "swell": 0.84,
                        }}],
                        "amp": "a=5ms d=180ms s=0.82 r=200ms",
                    },
                    "fx": ["overdrive kind=rangemaster gain=0.62 tone=0.64 voice=0.60 headroom=0.60 spread=0.54 mix=0.88"],
                },
                "score": t_yamahayc.finish(),
            },

            # --- 2. RINGBANK (5 NEW libguard-CLEAN PATCHES) ---
            {
                "name": "ringbank-moog102-canopy",
                "gain": "-5.0dB",
                "pan": 0.14,
                "auto": {
                    "fr": {"points": pts_list([(10, 0.34), (55, 0.72), (160, 0.54), (350, 0.30), (420, 0.46)])},
                },
                "patch": {
                    "extends": "ringbank-moog102",
                    "fx": [
                        {
                            "type": "ringbank", "kind": "moog102",
                            "freq": {"value": 0.28, "mod": [{"src": "auto.fr", "amount": 0.52}]},
                            "lfo": 0.36, "tone": 0.72, "drive": 0.42, "spread": 0.76, "mix": 0.62,
                        },
                        "chamber kind=capitol decay=0.44 damp=0.46 spin=0.22 predelay=0.10 spread=0.72 mix=0.20",
                    ],
                },
                "score": t_moog102.finish(),
            },
            {
                "name": "ringbank-gonkulator-riff",
                "gain": "-6.2dB",
                "pan": -0.24,
                "patch": {"extends": "ringbank-gonkulator"},
                "score": t_gonk.finish(),
            },
            {
                "name": "ringbank-ehxring-bells",
                "gain": "-6.0dB",
                "pan": 0.26,
                "patch": {"extends": "ringbank-ehxring"},
                "score": t_ehx.finish(),
            },
            {
                "name": "ringbank-ringstinger-solo",
                "gain": "-5.4dB",
                "pan": 0.18,
                "patch": {"extends": "ringbank-ringstinger"},
                "score": t_stinger.finish(),
            },
            {
                "name": "ringbank-dalek-texture",
                "gain": "-6.4dB",
                "pan": -0.26,
                "patch": {"extends": "ringbank-dalek"},
                "score": t_dalek.finish(),
            },

            # --- 3. OVERDRIVE (bluesbreaker, zendrive) + DRUMBOX 2:4:3 PULSE ---
            {
                "name": "ebass-bluesbreaker-foundation",
                "gain": "-2.6dB",
                "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{"type": "ebass", "ebass": {
                            "kind": "stingray", "attack": 0.58, "body": 0.62, "spread": 0.22,
                            "tone": 0.62, "growl": 0.42, "mute": 0.12,
                        }}],
                        "amp": "a=4ms d=180ms s=0.84 r=160ms",
                    },
                    "fx": ["overdrive kind=bluesbreaker gain=0.52 tone=0.58 voice=0.48 headroom=0.76 spread=0.32 mix=0.78"],
                },
                "score": t_bass.finish(),
            },
            {
                "name": "synthaxe-zendrive-lead",
                "gain": "-4.6dB",
                "pan": -0.10,
                "patch": {
                    "extends": "guitarsynth-synthaxe",
                    "fx": [
                        "overdrive kind=zendrive gain=0.68 tone=0.66 voice=0.72 headroom=0.68 spread=0.62 mix=0.90",
                        "chamber kind=goldstar decay=0.46 damp=0.44 spin=0.24 predelay=0.10 spread=0.72 mix=0.20",
                    ],
                },
                "score": t_zen.finish(),
            },
            {
                "name": "drumbox-tr909-canopy",
                "gain": "-1.2dB",
                "pan": 0.0,
                "patch": {"extends": "drumbox-tr909"},
                "score": t_drums.finish(),
            },
        ],
        "master": {
            "gain": "0.0dB",
            "fx": [
                "gain gain=-0.4dB",
                "filter kind=hp cutoff=26Hz",
                "filter kind=lowshelf cutoff=165Hz gain=7.2dB",
                "filter kind=peak cutoff=850Hz q=0.55 gain=-4.4dB",
                "filter kind=highshelf cutoff=5200Hz gain=1.6dB",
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
