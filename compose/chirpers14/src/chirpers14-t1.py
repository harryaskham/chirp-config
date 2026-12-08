#!/usr/bin/env python3
"""Generate chirpers14-t1 v18 'D-Dorian Atlas Rondo — Hex Guitar Synths, Analog Drum Machines, Orchestral Brass & SP-404 DJ FX' (live z101 pin 2476b4a2).

Keeps t1's 7-movement D-Dorian Atlas Rondo form (464 beats, ~281.5 s: 88 bpm M1 Dawn ->
96 bpm M2 Atlas Theme -> 112 bpm M3 Drive -> 96 bpm M4 Noir Groove -> 122 bpm 3/4 M5 Waltz ->
96 bpm M6 Hushed Valley -> 96->88 bpm M7 Return, Grand Climax & Coda) while spotlighting ALL
FOUR newly live z101 engines (all 20 modes):
  - drumbox (x5 via 5 new libguard-clean drumbox-*.yaml patches): tr808, tr909, cr78, minipops, dr110
  - guitarsynth (x5 via 5 new libguard-clean guitarsynth-*.yaml patches): gr300, gr500, gr700, synthaxe, vg8
  - orchbrass (x5 inline): horns6, lowbrass, wagnertuba, harmonmute, flugelchoir
  - djfx (x5 inline): vinylsim, isolator, spiral, jet, cassette404
"""

from __future__ import annotations

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else (ROOT / "songs" / "chirpers14-t1.yaml")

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
    # 1. GUITARSYNTH (5 new libguard-clean patches: gr300, gr500, gr700, synthaxe, vg8)
    # ------------------------------------------------------------------
    t_gr300 = Lane()
    t_gr500 = Lane()
    t_gr700 = Lane()
    t_synthaxe = Lane()
    t_vg8 = Lane()

    # GR-300 (Pat Metheny / Fripp): M1 Dawn Atlas melody, M2 theme, M7 return, climax & coda
    atlas_m1 = [
        ("A4", 2.0, 0.56), ("D5", 2.0, 0.62), ("C5", 2.0, 0.58), ("B4", 2.0, 0.60),
        ("A4", 1.5, 0.58), ("G4", 1.5, 0.54), ("F4", 2.0, 0.56), ("E4", 3.0, 0.52),
        ("D4", 2.0, 0.54), ("F4", 2.0, 0.58), ("A4", 2.0, 0.64), ("B4", 2.0, 0.62),
        ("C5", 2.0, 0.60), ("A4", 2.0, 0.58), ("G4", 2.0, 0.54), ("A4", 2.0, 0.50),
    ]
    for p, d, v in atlas_m1:
        t_gr300.add(p, d, v)
    atlas_theme = [
        ("D4", 1.5, 0.78), ("F4", 0.5, 0.72), ("A4", 1.0, 0.84), ("B4", 1.0, 0.80),
        ("C5", 1.5, 0.86), ("A4", 0.5, 0.76), ("G4", 2.0, 0.78),
        ("F4", 1.5, 0.76), ("G4", 0.5, 0.72), ("A4", 1.0, 0.82), ("D5", 1.0, 0.86),
        ("C5", 1.0, 0.82), ("B4", 1.0, 0.78), ("A4", 2.0, 0.80),
    ]
    for start in [B_M2, B_M2 + 16, B_M2 + 32, B_M2 + 48, B_M7_RET, B_M7_RET + 16, B_M7_RET + 32, B_M7_CLX, B_M7_CLX + 16, B_M7_CLX + 32]:
        t_gr300.seek(start)
        for p, d, v in atlas_theme:
            t_gr300.add(p, d, v)
    t_gr300.seek(B_M7_CODA)
    for p, d, v in atlas_m1[:10]:
        t_gr300.add(p, d, v * 0.72)
    t_gr300.add("D4", 4.0, 0.36)

    # GR-500 (+ DJFX Jet Flanger): M3 fierce F-Lydian drive & M7 grand D-Dorian climax
    gr500_m3 = [
        ("F3", 0.75, 0.88), ("F3", 0.75, 0.76), ("A3", 0.5, 0.82), ("B3", 1.0, 0.86), ("C4", 1.0, 0.90),
        ("E4", 0.75, 0.88), ("D4", 0.75, 0.80), ("C4", 0.5, 0.82), ("B3", 1.0, 0.84), ("A3", 1.0, 0.80),
    ]
    gr500_m7 = [
        ("D3", 0.75, 0.86), ("D3", 0.75, 0.74), ("F3", 0.5, 0.80), ("G3", 1.0, 0.84), ("A3", 1.0, 0.88),
        ("C4", 0.75, 0.86), ("B3", 0.75, 0.78), ("A3", 0.5, 0.80), ("G3", 1.0, 0.82), ("F3", 1.0, 0.78),
    ]
    for rep in range(8):
        t_gr500.seek(B_M3 + rep * 8)
        for p, d, v in gr500_m3:
            t_gr500.add(p, d, v)
    for rep in range(6):
        t_gr500.seek(B_M7_CLX + rep * 8)
        for p, d, v in gr500_m7:
            t_gr500.add(p, d, v * 0.96)

    # GR-700 dual-DCO stereo chords: M2 D-Dorian, M4 G-Dorian noir, M7 return/climax
    dor_ch = ["D3,F3,A3,C4", "G3,B3,D4,F4", "C3,E3,G3,B3", "A2,C3,E3,G3"]
    gm_ch = ["G3,Bb3,D4,F4", "C3,E3,G3,Bb3", "F3,A3,C4,E4", "D3,F3,A3,C4"]
    for bar in range(16):
        t_gr700.seek(B_M2 + bar * 4)
        t_gr700.add(dor_ch[(bar // 2) % 4], 3.5, 0.68)
    for bar in range(18):
        t_gr700.seek(B_M4 + bar * 4)
        ch = gm_ch[(bar // 2) % 4]
        t_gr700.add(ch, 1.25, 0.66)
        t_gr700.seek(B_M4 + bar * 4 + 1.75)
        t_gr700.add(ch, 1.5, 0.60)
    for bar in range(24):
        t_gr700.seek(B_M7_RET + bar * 4)
        t_gr700.add(dor_ch[(bar // 2) % 4], 3.5, 0.72)

    # SynthAxe (+ DJFX Spiral Echo): M2 counter-solo, M4 G-Dorian fusion lead & M7 climax soaring line
    t_synthaxe.seek(B_M2 + 32)
    for rep in range(2):
        for p, d, v in [
            ("A4", 2.0, 0.76), ("B4", 1.0, 0.78), ("C5", 1.0, 0.80), ("E5", 2.0, 0.84), ("D5", 2.0, 0.82),
            ("C5", 1.5, 0.78), ("B4", 0.5, 0.74), ("A4", 2.0, 0.76), ("G4", 2.0, 0.74), ("A4", 2.0, 0.76),
        ]:
            t_synthaxe.add(p, d, v)
    t_synthaxe.seek(B_M4 + 8)
    for rep in range(4):
        for p, d, v in [
            ("G5", 1.75, 0.76), ("F5", 1.25, 0.74), ("E5", 1.0, 0.72), ("D5", 2.0, 0.76), ("C5", 2.0, 0.70),
            ("Bb4", 1.75, 0.72), ("D5", 1.25, 0.78), ("E5", 2.0, 0.76), ("D5", 3.0, 0.74),
        ]:
            t_synthaxe.add(p, d, v)
    t_synthaxe.seek(B_M7_CLX)
    for rep in range(3):
        for p, d, v in [
            ("D5", 2.0, 0.82), ("E5", 1.0, 0.84), ("F5", 1.0, 0.86), ("E5", 2.0, 0.82), ("D5", 2.0, 0.80),
            ("C5", 2.0, 0.80), ("B4", 2.0, 0.78), ("A4", 4.0, 0.82),
        ]:
            t_synthaxe.add(p, d, v)

    # Roland VG-8 COSM V-Guitar: M1 dawn arps, M5 3/4 waltz harp-guitar, M6 hushed valley, M7 coda
    for bar in range(8):
        t_vg8.seek(B_M1 + bar * 4)
        t_vg8.add(dor_ch[bar % 4], 3.8, 0.44)
    waltz_ch = ["D3,A3,F4", "G3,B3,D4", "C3,G3,E4", "A2,E3,C4"]
    for bar in range(16):
        b0 = B_M5 + bar * 3
        ch = waltz_ch[bar % 4]
        t_vg8.seek(b0)
        t_vg8.add(ch, 1.0, 0.64)
        t_vg8.add(ch, 1.0, 0.52)
        t_vg8.add(ch, 0.9, 0.56)
    for bar in range(7):
        t_vg8.seek(B_M6 + bar * 8)
        t_vg8.add(dor_ch[bar % 4], 7.4, 0.30)
    t_vg8.seek(B_M7_CODA)
    t_vg8.add("D3,A3,D4,F4", 10.0, 0.36)
    t_vg8.add("D3,A3,D4", 10.0, 0.26)

    # ------------------------------------------------------------------
    # 2. NEW z101 ORCHBRASS (ALL 5 SYMPHONIC ENSEMBLES INLINE)
    # ------------------------------------------------------------------
    t_horns6 = Lane()
    t_lowbrass = Lane()
    t_wagnertuba = Lane()
    t_harmonmute = Lane()
    t_flugel = Lane()

    # 6-player French Horns: heroic M2 theme doubling, M5 waltz counterline, M7 return & grand climax
    horn_atlas = [
        ("D4", 2.0, 0.78), ("A4", 2.0, 0.84), ("B4", 2.0, 0.82), ("C5", 2.0, 0.86),
        ("A4", 2.0, 0.80), ("G4", 2.0, 0.76), ("F4", 2.0, 0.78), ("A4", 2.0, 0.82),
    ]
    for start in [B_M2 + 16, B_M2 + 48]:
        t_horns6.seek(start)
        for p, d, v in horn_atlas:
            t_horns6.add(p, d, v)
    t_horns6.seek(B_M5 + 12)
    for rep in range(3):
        for p, d, v in [("A4", 3.0, 0.72), ("B4", 3.0, 0.76), ("C5", 3.0, 0.78), ("A4", 3.0, 0.74)]:
            t_horns6.add(p, d, v)
    for start in [B_M7_RET + 16, B_M7_CLX, B_M7_CLX + 16, B_M7_CLX + 32]:
        t_horns6.seek(start)
        for p, d, v in horn_atlas:
            t_horns6.add(p, d, v)

    # Symphonic Low Brass: M2 D-Dorian, M3 F-Lydian, M4 G-Dorian noir, M7 D-Dorian foundation
    bass_roots = ["D2", "G1", "C2", "A1"]
    m3_roots = ["F1", "G1", "C2", "A1"]
    m4_roots = ["G1", "C2", "F1", "D2"]
    for bar in range(16):
        t_lowbrass.seek(B_M2 + bar * 4)
        t_lowbrass.add(bass_roots[(bar // 2) % 4], 3.8, 0.78)
    for bar in range(16):
        t_lowbrass.seek(B_M3 + bar * 4)
        r = m3_roots[(bar // 2) % 4]
        t_lowbrass.add(r, 1.25, 0.84)
        t_lowbrass.add(r, 1.5, 0.78)
        t_lowbrass.add(r, 1.25, 0.82)
    for bar in range(18):
        t_lowbrass.seek(B_M4 + bar * 4)
        t_lowbrass.add(m4_roots[(bar // 2) % 4], 3.6, 0.72)
    for bar in range(24):
        t_lowbrass.seek(B_M7_RET + bar * 4)
        t_lowbrass.add(bass_roots[(bar // 2) % 4], 3.8, 0.82)

    # 4-player Wagner Tuba quartet: brooding noble chorale in M1 Dawn, M6 hushed valley & M7 coda
    for bar in range(4):
        t_wagnertuba.seek(B_M1 + bar * 8)
        t_wagnertuba.add(["D3,A3", "G2,D3", "C3,G3", "A2,E3"][bar], 7.5, 0.44)
    for bar in range(7):
        t_wagnertuba.seek(B_M6 + bar * 8)
        t_wagnertuba.add(["D3,A3", "G2,D3", "C3,G3", "A2,E3"][bar % 4], 7.4, 0.30)
    t_wagnertuba.seek(B_M7_CODA)
    t_wagnertuba.add("D3,A3", 10.0, 0.38)
    t_wagnertuba.add("D2,A2", 10.0, 0.28)

    # Harmon-Mute Brass Choir (Miles / Gil Evans noir): M4 G-Dorian noir syncopation & M5 3/4 waltz
    for bar in range(18):
        b0 = B_M4 + bar * 4
        ch = ["Bb4,D5,F5", "G4,Bb4,E5", "A4,C5,E5", "F4,A4,C5"][(bar // 2) % 4]
        t_harmonmute.seek(b0 + 0.75)
        t_harmonmute.add(ch, 1.0, 0.72)
        t_harmonmute.seek(b0 + 2.25)
        t_harmonmute.add(ch, 1.25, 0.66)
    for bar in range(16):
        b0 = B_M5 + bar * 3
        t_harmonmute.seek(b0 + 1.0)
        t_harmonmute.add(["F4,A4", "G4,B4", "E4,G4", "E4,A4"][bar % 4], 1.5, 0.62)

    # British Flugelhorn / Euphonium Velvet Choir: M1, M5 waltz melody, M6 hushed valley & M7 coda
    t_flugel.seek(B_M1 + 16)
    for p, d, v in [("F4", 4.0, 0.42), ("G4", 4.0, 0.44), ("A4", 4.0, 0.46), ("E4", 4.0, 0.40)]:
        t_flugel.add(p, d, v)
    waltz_mel = [
        ("D4", 2.0, 0.72), ("F4", 1.0, 0.68), ("A4", 2.0, 0.76), ("G4", 1.0, 0.70),
        ("B4", 2.0, 0.78), ("A4", 1.0, 0.72), ("G4", 2.0, 0.74), ("F4", 1.0, 0.68),
        ("E4", 2.0, 0.70), ("G4", 1.0, 0.68), ("C5", 2.0, 0.78), ("B4", 1.0, 0.72),
        ("A4", 2.0, 0.74), ("G4", 1.0, 0.70), ("E4", 3.0, 0.68),
    ]
    for rep in range(2):
        t_flugel.seek(B_M5 + rep * 24)
        for p, d, v in waltz_mel:
            t_flugel.add(p, d, v)
    t_flugel.seek(B_M6 + 16)
    for p, d, v in [("A4", 8.0, 0.30), ("G4", 8.0, 0.28), ("F4", 8.0, 0.30), ("E4", 8.0, 0.26)]:
        t_flugel.add(p, d, v)
    t_flugel.seek(B_M7_CODA + 4)
    t_flugel.add("F4,A4", 8.0, 0.34)
    t_flugel.add("D4,A4", 8.0, 0.26)

    # ------------------------------------------------------------------
    # 3. DRUMBOX (5 new libguard-clean patches: tr808, tr909, cr78, minipops, dr110)
    #    Register-mapped: <100 Hz (C2) kick, 100..310 Hz (D3) snare/clap/bongo, >=310 Hz (F#4/A4) metallic
    # ------------------------------------------------------------------
    t_808 = Lane()
    t_909 = Lane()
    t_cr78 = Lane()
    t_minipops = Lane()
    t_dr110 = Lane()

    # TR-808: M2 Atlas pocket & M7 return (strong 96 bpm pulse + 16th syncopations for lively offgrid_share)
    for start_b, n_bars in [(B_M2, 16), (B_M7_RET, 12)]:
        for bar in range(n_bars):
            b0 = start_b + bar * 4
            for off, p, v in [(0.0, "C2", 0.96), (0.75, "F#4", 0.56), (1.0, "D3", 0.88), (1.75, "C2", 0.72),
                              (2.0, "F#4", 0.60), (2.75, "C2", 0.88), (3.0, "D3", 0.92), (3.75, "A4", 0.64)]:
                t_808.seek(b0 + off)
                t_808.add(p, 0.25, v)

    # TR-909 (+ DJFX Vinylsim SP-404 pump): M3 F-Lydian drive & M7 grand climax (strong 1-2-3-4 96 bpm anchor + 16th ghosts)
    for start_b, n_bars in [(B_M3, 16), (B_M7_CLX, 12)]:
        for bar in range(n_bars):
            b0 = start_b + bar * 4
            for off, p, v in [(0.0, "C2", 0.98), (0.75, "F#4", 0.58), (1.0, "D3", 0.92), (1.75, "C2", 0.80),
                              (2.0, "C2", 0.94), (2.75, "F#4", 0.62), (3.0, "D3", 0.94), (3.25, "C2", 0.74), (3.75, "A4", 0.66)]:
                t_909.seek(b0 + off)
                t_909.add(p, 0.25, v)

    # CR-78 (+ DJFX Isolator rotary sweeps): M4 G-Dorian noir electro-jazz groove
    for bar in range(18):
        b0 = B_M4 + bar * 4
        for off, p, v in [(0.0, "C2", 0.88), (0.75, "F#4", 0.54), (1.0, "D3", 0.80), (1.75, "F#4", 0.50),
                          (2.0, "C2", 0.84), (2.75, "D3", 0.76), (3.0, "F#4", 0.56), (3.75, "A4", 0.62)]:
            t_cr78.seek(b0 + off)
            t_cr78.add(p, 0.25, v)

    # Mini-Pops 7: M5 122 bpm 3/4 waltz pulse
    for bar in range(16):
        b0 = B_M5 + bar * 3
        for off, p, v in [(0.0, "C2", 0.86), (1.0, "D3", 0.76), (1.5, "F#4", 0.48), (2.0, "D3", 0.72), (2.5, "A4", 0.56)]:
            t_minipops.seek(b0 + off)
            t_minipops.add(p, 0.35, v)

    # Boss DR-110 (+ DJFX Cassette404 crunchy tape comp): M3 syncopated clap/hat accent & M7 climax
    for start_b, n_bars in [(B_M3, 16), (B_M7_CLX, 12)]:
        for bar in range(n_bars):
            b0 = start_b + bar * 4
            for off, p, v in [(0.75, "A4", 0.54), (1.0, "D3", 0.82), (2.75, "F#4", 0.58), (3.0, "D3", 0.86)]:
                t_dr110.seek(b0 + off)
                t_dr110.add(p, 0.25, v)

    return {
        "meta": {
            "title": "D-Dorian Atlas Rondo — Hex Guitar Synths, Analog Drum Machines, Orchestral Brass & SP-404 DJ FX",
            "artist": "chirpers",
            "album": "Demo Tape",
            "track": 1,
        },
        "about": (
            "Demo Tape t1 v18 (live z101 pin 2476b4a2): keeps t1's 7-movement D-Dorian Atlas "
            "Rondo (464 beats, ~281.5 s) while showcasing all 4 newly live z101 engines and all "
            "20 modes: 10 new libguard-clean drumbox-* and guitarsynth-* patches (tr808, tr909, "
            "cr78, minipops, dr110; gr300, gr500, gr700, synthaxe, vg8) plus inline orchbrass x5 "
            "(horns6, lowbrass, wagnertuba, harmonmute, flugelchoir) and inline djfx x5 "
            "(vinylsim, isolator, spiral, jet, cassette404)."
        ),
        "event_stable": True,
        "tempo": [
            {"at": "0b", "bpm": 96, "meter": "4/4"},
            {"at": f"{B_M5}b", "bpm": 122, "meter": "3/4"},
            {"at": f"{B_M6}b", "bpm": 96, "meter": "4/4"},
        ],
        "tracks": [
            # --- 1. GUITARSYNTH (5 new patches) + DJFX (jet, spiral) ---
            {
                "name": "guitarsynth-gr300-atlas",
                "gain": "-4.6dB",
                "pan": -0.14,
                "auto": {
                    "cut": {"points": pts_list([(0, 0.36), (64, 0.84), (350, 0.86), (416, 0.92), (452, 0.34)])},
                },
                "patch": {
                    "extends": "guitarsynth-gr300",
                    "synth": {
                        "layers": [{"type": "guitarsynth", "guitarsynth": {
                            "kind": "gr300", "hex": 0.88, "sweep": 0.48,
                            "res": 0.44, "glide": 0.42, "spread": 0.74,
                            "cutoff": {"value": 0.32, "mod": [{"src": "auto.cut", "amount": 0.60}]},
                        }}],
                        "amp": "a=5ms d=180ms s=0.80 r=260ms",
                    },
                },
                "score": t_gr300.finish(),
            },
            {
                "name": "guitarsynth-gr500-jet",
                "gain": "-5.2dB",
                "pan": 0.22,
                "patch": {
                    "extends": "guitarsynth-gr500",
                    "fx": [
                        "djfx kind=jet depth=0.62 rate=0.42 tone=0.72 drive=0.34 spread=0.78 mix=0.46",
                    ],
                },
                "score": t_gr500.finish(),
            },
            {
                "name": "guitarsynth-gr700-chords",
                "gain": "-5.8dB",
                "pan": 0.16,
                "patch": {"extends": "guitarsynth-gr700"},
                "score": t_gr700.finish(),
            },
            {
                "name": "guitarsynth-synthaxe-spiral",
                "gain": "-4.8dB",
                "pan": -0.20,
                "patch": {
                    "extends": "guitarsynth-synthaxe",
                    "fx": [
                        "djfx kind=spiral depth=0.48 rate=0.46 tone=0.72 drive=0.28 spread=0.80 mix=0.38",
                    ],
                },
                "score": t_synthaxe.finish(),
            },
            {
                "name": "guitarsynth-vg8-waltz-dawn",
                "gain": "-5.6dB",
                "pan": 0.12,
                "patch": {"extends": "guitarsynth-vg8"},
                "score": t_vg8.finish(),
            },

            # --- 2. ORCHBRASS (5 symphonic ensembles inline) ---
            {
                "name": "orchbrass-horns6-atlas",
                "gain": "-4.6dB",
                "pan": -0.16,
                "auto": {
                    "dyn": {"points": pts_list([(48, 0.56), (92, 0.88), (260, 0.70), (416, 0.94)])},
                },
                "patch": {
                    "synth": {
                        "layers": [{"type": "orchbrass", "orchbrass": {
                            "kind": "horns6", "ensemble": 0.54, "hall": 0.52, "spread": 0.76,
                            "mute": 0.12, "vibrato": 0.34,
                            "dynamics": {"value": 0.42, "mod": [{"src": "auto.dyn", "amount": 0.52}]},
                        }}],
                        "amp": "a=24ms d=220ms s=0.86 r=320ms",
                    },
                },
                "score": t_horns6.finish(),
            },
            {
                "name": "orchbrass-lowbrass-slab",
                "gain": "-3.8dB",
                "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{"type": "orchbrass", "orchbrass": {
                            "kind": "lowbrass", "ensemble": 0.48, "hall": 0.48, "spread": 0.56,
                            "dynamics": 0.74, "mute": 0.10, "vibrato": 0.24,
                        }}],
                        "amp": "a=22ms d=240ms s=0.86 r=280ms",
                    },
                },
                "score": t_lowbrass.finish(),
            },
            {
                "name": "orchbrass-wagnertuba-chorale",
                "gain": "-4.8dB",
                "pan": 0.08,
                "patch": {
                    "synth": {
                        "layers": [{"type": "orchbrass", "orchbrass": {
                            "kind": "wagnertuba", "ensemble": 0.56, "hall": 0.58, "spread": 0.74,
                            "dynamics": 0.56, "mute": 0.10, "vibrato": 0.28,
                        }}],
                        "amp": "a=42ms d=280ms s=0.86 r=400ms",
                    },
                },
                "score": t_wagnertuba.finish(),
            },
            {
                "name": "orchbrass-harmonmute-noir",
                "gain": "-5.2dB",
                "pan": 0.24,
                "patch": {
                    "synth": {
                        "layers": [{"type": "orchbrass", "orchbrass": {
                            "kind": "harmonmute", "ensemble": 0.44, "hall": 0.46, "spread": 0.74,
                            "dynamics": 0.72, "mute": 0.78, "vibrato": 0.36,
                        }}],
                        "amp": "a=12ms d=180ms s=0.82 r=240ms",
                    },
                },
                "score": t_harmonmute.finish(),
            },
            {
                "name": "orchbrass-flugelchoir-velvet",
                "gain": "-5.0dB",
                "pan": -0.22,
                "patch": {
                    "synth": {
                        "layers": [{"type": "orchbrass", "orchbrass": {
                            "kind": "flugelchoir", "ensemble": 0.52, "hall": 0.54, "spread": 0.76,
                            "dynamics": 0.66, "mute": 0.12, "vibrato": 0.40,
                        }}],
                        "amp": "a=24ms d=220ms s=0.84 r=320ms",
                    },
                },
                "score": t_flugel.finish(),
            },

            # --- 3. DRUMBOX (5 new patches) + DJFX (vinylsim, isolator, cassette404) ---
            {
                "name": "drumbox-tr808-atlas",
                "gain": "-1.6dB",
                "pan": 0.0,
                "patch": {"extends": "drumbox-tr808"},
                "score": t_808.finish(),
            },
            {
                "name": "drumbox-tr909-vinylsim",
                "gain": "-1.2dB",
                "pan": 0.0,
                "patch": {
                    "extends": "drumbox-tr909",
                    "fx": ["djfx kind=vinylsim depth=0.58 rate=0.44 tone=0.68 drive=0.38 spread=0.62 mix=0.72"],
                },
                "score": t_909.finish(),
            },
            {
                "name": "drumbox-cr78-isolator",
                "gain": "-2.0dB",
                "pan": 0.0,
                "auto": {
                    "iso": {"points": pts_list([(160, 0.25), (192, 0.78), (216, 0.42), (228, 0.86)])},
                },
                "patch": {
                    "extends": "drumbox-cr78",
                    "fx": [{
                        "type": "djfx", "kind": "isolator",
                        "depth": {"value": 0.25, "mod": [{"src": "auto.iso", "amount": 0.65}]},
                        "rate": 0.40, "tone": 0.66, "drive": 0.34, "spread": 0.68, "mix": 0.78,
                    }],
                },
                "score": t_cr78.finish(),
            },
            {
                "name": "drumbox-minipops-waltz",
                "gain": "-2.4dB",
                "pan": 0.04,
                "patch": {"extends": "drumbox-minipops"},
                "score": t_minipops.finish(),
            },
            {
                "name": "drumbox-dr110-cassette404",
                "gain": "-3.2dB",
                "pan": -0.14,
                "patch": {
                    "extends": "drumbox-dr110",
                    "fx": ["djfx kind=cassette404 depth=0.60 rate=0.48 tone=0.64 drive=0.44 spread=0.70 mix=0.72"],
                },
                "score": t_dr110.finish(),
            },
        ],
        "master": {
            "gain": "0.0dB",
            "fx": [
                "gain gain=1.8dB",
                "filter kind=hp cutoff=34Hz",
                "filter kind=lowshelf cutoff=200Hz gain=1.6dB",
                "filter kind=highshelf cutoff=5200Hz gain=-2.0dB",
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
