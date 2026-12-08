#!/usr/bin/env python3
"""Generate chirpers14-t3 v11 'F# Lydian Canopy — Chapman Stick, Casio Phase-Distortion, Vintage Electric Basses & Abbey Road ADT' (z99 pin 10bfe694).

Keeps chirpers14-t3's F# Lydian Canopy sonic world and 2:4:3 metric modulation (80 bpm 5/4 ->
160 bpm 4/4 DnB with 12-bar halftime bridge -> 120 bpm 7/8 A Lydian -> hushed 5/4 valley ->
160 bpm 4/4 full return -> transfigured 5/4 coda; 440 beats, ~224 s) while spotlighting ALL FOUR
newly live z99 engines (all 20 modes):
  - tapstick (x5 via 5 new libguard-clean tapstick-*.yaml patches): chapman, rick12, bassvi, coralsitar, sustainer
  - czsynth (x5 via 5 new libguard-clean czsynth-*.yaml patches): cz101, czres, czring, vz1, ht700
  - ebass (x5 inline): pbass, stingray, rick4001, hofner, walbass
  - adt (x5 inline): abbey, quad, sunslap, overdub, tight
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
B_END = 440     # 6 bars of 5/4 @ 80 bpm (~224 s total)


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
    # 1. TAPSTICK (5 new chirper-zero patches: chapman, rick12, bassvi, coralsitar, sustainer)
    # ------------------------------------------------------------------
    t_chapman = Lane()
    t_rick12 = Lane()
    t_bassvi = Lane()
    t_coralsitar = Lane()
    t_sustainer = Lane()

    # Chapman Stick: signature F# Lydian Canopy tapped motif in S1, S5 return & S6 coda
    canopy_s1 = [
        ("F#4", 1.5, 0.62), ("A#4", 1.0, 0.66), ("C#5", 1.0, 0.70), ("C5", 1.5, 0.68),
        ("G#4", 1.5, 0.62), ("A#4", 1.5, 0.64), ("F#4", 2.0, 0.60),
        ("D#4", 1.5, 0.58), ("F#4", 1.0, 0.64), ("C#5", 1.0, 0.68), ("C5", 1.5, 0.70),
        ("A#4", 1.5, 0.64), ("G#4", 1.5, 0.60), ("F#4", 2.0, 0.66),
    ]
    for rep in range(3):
        t_chapman.seek(rep * 20.0)
        sc = [0.78, 0.94, 1.08][rep]
        for p, d, v in canopy_s1:
            t_chapman.add(p, d, min(0.92, v * sc))
    t_chapman.seek(B_S5)
    for rep in range(2):
        t_chapman.seek(B_S5 + rep * 24.0)
        for p, d, v in [
            ("F#4", 2.0, 0.80), ("A#4", 2.0, 0.82), ("C#5", 2.0, 0.86), ("C5", 2.0, 0.84),
            ("G#4", 2.0, 0.78), ("A#4", 2.0, 0.80), ("F#4", 4.0, 0.82),
            ("D#4", 2.0, 0.76), ("F#4", 2.0, 0.80), ("C#5", 2.0, 0.84), ("A#4", 2.0, 0.78),
        ]:
            t_chapman.add(p, d, v)
    t_chapman.seek(B_S6)
    for p, d, v in canopy_s1:
        t_chapman.add(p, d, v * 0.68)
    t_chapman.add("F#4", 4.0, 0.40)

    # Rickenbacker 360/12 jangle (+ Abbey Road ADT): S1 shimmer, S2 chops, S3 7/8 & S5
    t_rick12.seek(20.0)
    for ch in ["F#3,C#4,A#4", "G#3,D#4,C5", "D#3,A#3,F#4", "C#3,G#3,F4"]:
        t_rick12.add(ch, 10.0, 0.56)
    sm_ch = ["F#3,C#4,F#4", "G#3,D#4,G#4", "D#3,A#3,D#4", "C#3,G#3,C#4"]
    for bar in range(18):
        b0 = B_S2 + bar * 4.0
        ch = sm_ch[(bar // 2) % 4]
        t_rick12.seek(b0)
        t_rick12.add(ch, 1.5, 0.70)
        t_rick12.add(ch, 1.0, 0.56)
        t_rick12.add(ch, 1.5, 0.66)
    for bar in range(10):
        b0 = 180.0 + bar * 4.0
        ch = sm_ch[(bar // 2) % 4]
        t_rick12.seek(b0)
        t_rick12.add(ch, 1.5, 0.72)
        t_rick12.add(ch, 1.0, 0.58)
        t_rick12.add(ch, 1.5, 0.68)
    for cyc in range(2):
        t_rick12.seek(B_S3 + cyc * 28.0)
        for ch in ["A3,C#4,E4,D#5", "B3,D#4,F#4,C#5", "F#3,A3,C#4,E4", "E3,G#3,B3,D#4"]:
            t_rick12.add(ch, 7.0, 0.64)
    for bar in range(12):
        b0 = B_S5 + bar * 4.0
        ch = sm_ch[(bar // 2) % 4]
        t_rick12.seek(b0)
        t_rick12.add(ch, 1.5, 0.74)
        t_rick12.add(ch, 1.0, 0.60)
        t_rick12.add(ch, 1.5, 0.70)

    # Fender Bass VI baritone tic-tac (+ Sun Studio Slapback ADT): S2 halftime bridge & S3 7/8
    for bar in range(12):
        t_bassvi.seek(132.0 + bar * 4.0)
        for k, n in enumerate(["F#2", "C#3", "A#2", "G#2"]):
            t_bassvi.add(n, 1.0, 0.74 if k % 2 == 0 else 0.58)
    for bar in range(16):
        t_bassvi.seek(B_S3 + bar * 3.5)
        for k in range(7):
            p = ["A2", "E3", "D#3", "C#3", "A2", "B2", "E2"][(k + bar) % 7]
            t_bassvi.add(p, 0.5, 0.70 if k in (0, 3, 5) else 0.50)

    # Coral Electric Sitar jawari drone: S3 7/8 A-Lydian raga lead & hushed S4 valley
    sitar_s3 = [
        ("A4", 1.5, 0.76), ("C#5", 1.0, 0.80), ("E5", 1.0, 0.82),
        ("D#5", 1.5, 0.84), ("C#5", 1.0, 0.78), ("B4", 1.0, 0.76),
        ("A4", 1.5, 0.78), ("F#4", 1.0, 0.74), ("G#4", 1.0, 0.76),
        ("A4", 2.0, 0.80), ("E4", 1.5, 0.72),
    ]
    for rep in range(4):
        t_coralsitar.seek(B_S3 + rep * 14.0)
        for p, d, v in sitar_s3:
            t_coralsitar.add(p, d, v)
    t_coralsitar.seek(B_S4 + 5.0)
    t_coralsitar.add("F#3,C4,F#4", 10.0, 0.36)
    t_coralsitar.add("G#3,C#4,A#4", 10.0, 0.34)
    t_coralsitar.seek(B_S5 + 16.0)
    for p, d, v in [
        ("F#4", 1.5, 0.78), ("A#4", 1.5, 0.80), ("C#5", 1.0, 0.84),
        ("C5", 2.0, 0.82), ("A#4", 1.0, 0.78), ("G#4", 1.0, 0.76),
        ("F#4", 2.0, 0.78), ("C#5", 2.0, 0.82), ("F#5", 4.0, 0.84),
    ]:
        t_coralsitar.add(p, d, v)

    # Fernandes Sustainer / EBow infinite bloom: S1 soaring counter, hushed S4 valley, S5 & S6 coda
    t_sustainer.seek(20.0)
    for p, d, v in [
        ("C#5", 5.0, 0.56), ("C5", 5.0, 0.60), ("A#4", 5.0, 0.58), ("F#4", 5.0, 0.54),
        ("D#5", 5.0, 0.64), ("C#5", 5.0, 0.62), ("C5", 5.0, 0.60), ("A#4", 5.0, 0.58),
    ]:
        t_sustainer.add(p, d, v)
    t_sustainer.seek(B_S4)
    for p, d, v in [("F#4", 10.0, 0.36), ("C5", 10.0, 0.34), ("A#4", 10.0, 0.32)]:
        t_sustainer.add(p, d, v)
    t_sustainer.seek(B_S5 + 8.0)
    for p, d, v in [
        ("F#5", 4.0, 0.72), ("C#5", 4.0, 0.74), ("C5", 4.0, 0.76), ("A#4", 4.0, 0.70),
        ("G#4", 4.0, 0.68), ("A#4", 4.0, 0.72), ("C#5", 4.0, 0.76), ("F#5", 4.0, 0.74),
    ]:
        t_sustainer.add(p, d, v)
    t_sustainer.seek(B_S6)
    t_sustainer.add("C#5", 10.0, 0.40)
    t_sustainer.add("F#4", 10.0, 0.30)

    # ------------------------------------------------------------------
    # 2. CZSYNTH (5 new chirper-zero patches: cz101, czres, czring, vz1, ht700)
    # ------------------------------------------------------------------
    t_cz101 = Lane()
    t_czres = Lane()
    t_czring = Lane()
    t_vz1 = Lane()
    t_ht700 = Lane()

    # CZ-101 dual-line PD (+ Quad Wall-of-Sound ADT): S2 fast DnB & S5 return (silent in halftime bridge)
    cz_ch = ["F#3,A#3,C#4", "G#3,C4,D#4", "D#3,F#3,A#3", "C#3,F3,G#3"]
    for bar in range(40):
        b0 = B_S2 + bar * 4.0
        if 132.0 <= b0 < 180.0:
            continue
        r = cz_ch[(bar // 2) % 4]
        t_cz101.seek(b0)
        t_cz101.add(r, 0.75, 0.76)
        t_cz101.seek(b0 + 1.5)
        t_cz101.add(r, 0.5, 0.70)
        t_cz101.seek(b0 + 2.75)
        t_cz101.add(r, 0.75, 0.74)
    for bar in range(12):
        b0 = B_S5 + bar * 4.0
        r = cz_ch[(bar // 2) % 4]
        t_cz101.seek(b0)
        t_cz101.add(r, 0.75, 0.80)
        t_cz101.seek(b0 + 1.5)
        t_cz101.add(r, 0.5, 0.74)
        t_cz101.seek(b0 + 2.75)
        t_cz101.add(r, 0.75, 0.78)

    # CZ-5000 filterless resonant-window PD: sparkling 8th-note runs in S2 & S5 (live dcw)
    res_notes = ["F#3", "C#4", "A#3", "G#3", "D#4", "C4", "F#3", "C#4"]
    for bar in range(18):
        b0 = B_S2 + bar * 4.0
        t_czres.seek(b0)
        for k in range(8):
            t_czres.add(res_notes[(k + bar) % len(res_notes)], 0.5, 0.72 if k % 2 == 0 else 0.52)
    for bar in range(10):
        b0 = 180.0 + bar * 4.0
        t_czres.seek(b0)
        for k in range(8):
            t_czres.add(res_notes[(k + bar) % len(res_notes)], 0.5, 0.74 if k % 2 == 0 else 0.54)
    for bar in range(16):
        b0 = B_S3 + 56.0 + bar * 3.5
        t_czres.seek(b0)
        for k in range(7):
            p = ["B3", "F#4", "F4", "D#4", "B4", "C#4", "F#4"][(k + bar) % 7]
            t_czres.add(p, 0.5, 0.76 if k in (0, 3, 5) else 0.54)
    for bar in range(12):
        b0 = B_S5 + bar * 4.0
        t_czres.seek(b0)
        for k in range(8):
            t_czres.add(res_notes[(k + bar) % len(res_notes)], 0.5, 0.76 if k % 2 == 0 else 0.56)

    # CZ-1 ring-modulated glassy PD bells: S1 chamber pulse -> arps, S3 7/8 chime, S4 valley, S6 coda
    ring_notes = ["F#4", "C#5", "F#5", "A#4", "C5", "A#4", "F#4", "C#4", "G#4", "D#5"]
    for bar in range(12):
        t_czring.seek(bar * 5.0)
        if bar < 4:
            t_czring.add("F#4,C#5", 2.5, 0.42)
            t_czring.add("C#4,C5", 2.5, 0.36)
        else:
            for k in range(10):
                t_czring.add(ring_notes[(k + bar) % len(ring_notes)], 0.5, 0.52 if k % 5 == 0 else 0.38)
    for cyc in range(4):
        t_czring.seek(B_S3 + cyc * 28.0 + 3.5)
        t_czring.add("A4,D#5", 7.0, 0.56)
        t_czring.seek(B_S3 + cyc * 28.0 + 17.5)
        t_czring.add("F#4,C#5", 7.0, 0.54)
    for bar in range(6):
        t_czring.seek(B_S4 + bar * 5.0)
        t_czring.add("F#4,C#5" if bar % 2 == 0 else "G#4,D#5", 5.0, 0.30)
    for bar in range(4):
        t_czring.seek(B_S6 + bar * 5.0)
        t_czring.add("F#4,A#4,C#5" if bar % 2 == 0 else "D#4,A#4,C5", 5.0, 0.34)

    # Casio VZ-1 2-module iPD (+ Overdub humanizer ADT): halftime bridge solo & S3 7/8 second-half lead
    t_vz1.seek(132.0)
    for p, d, v in [
        ("F#4", 3.0, 0.72), ("A#4", 1.0, 0.68), ("C#5", 2.0, 0.76), ("C5", 2.0, 0.74),
        ("A#4", 2.0, 0.70), ("G#4", 2.0, 0.68), ("F#4", 4.0, 0.72),
    ] * 3:
        t_vz1.add(p, d, v)
    for rep in range(4):
        t_vz1.seek(B_S3 + 56.0 + rep * 14.0)
        for p, d, v in [
            ("F#5", 2.0, 0.74), ("F5", 1.5, 0.78), ("D#5", 1.5, 0.76), ("C#5", 2.0, 0.72),
            ("B4", 1.5, 0.74), ("C#5", 1.0, 0.76), ("D#5", 1.0, 0.78),
            ("F5", 2.0, 0.80), ("D#5", 1.5, 0.74),
        ]:
            t_vz1.add(p, d, v)

    # Casio HT-700 Spectrum-Dynamic + 4-pole analog VCF pads: S1, halftime bridge, S4 valley, S5 & S6 coda
    for p, d, v in [("F#3,A#3,C#4", 15.0, 0.44), ("G#3,C4,D#4", 15.0, 0.52),
                    ("D#3,F#3,A#3", 15.0, 0.58), ("C#3,F#3,A#3", 15.0, 0.64)]:
        t_ht700.add(p, d, v)
    t_ht700.seek(132.0)
    for p in ["F#3,A#3,C#4", "G#3,C4,D#4", "D#3,F#3,A#3", "C#3,F#3,A#3"]:
        t_ht700.add(p, 12.0, 0.62)
    t_ht700.seek(B_S4)
    for p in ["F#3,A#3,C#4", "G#3,C4,D#4", "F#3,A#3,C#4"]:
        t_ht700.add(p, 10.0, 0.34)
    t_ht700.seek(B_S5)
    for p in ["F#3,A#3,C#4", "G#3,C4,D#4", "D#3,F#3,A#3", "C#3,F#3,A#3"]:
        t_ht700.add(p, 12.0, 0.72)
    t_ht700.seek(B_S6)
    t_ht700.add("F#3,A#3,C#4,C5", 12.0, 0.42)
    t_ht700.add("F#3,A#3,C#4,F#4", 10.0, 0.30)

    # ------------------------------------------------------------------
    # 3. NEW z99 EBASS (ALL 5 MODELS INLINE: pbass, stingray, rick4001, hofner, walbass)
    # ------------------------------------------------------------------
    t_pbass = Lane()
    t_stingray = Lane()
    t_rick4001 = Lane()
    t_hofner = Lane()
    t_walbass = Lane()

    # 1957 Fender P-Bass flatwound foundation: S1 & S6 coda
    t_pbass.seek(20.0)
    for p in ["D#2", "C#2", "F#2", "G#2"]:
        t_pbass.add(p, 10.0, 0.72)
    t_pbass.seek(B_S6)
    for p, d in [("F#2", 10.0), ("D#2", 8.0), ("F#2", 4.0)]:
        t_pbass.add(p, d, 0.48)

    # 1976 Music Man StingRay (+ Tight ADT phase-safe stereo double): S2 fast DnB & S5
    rb_roots = ["F#1", "F#1", "G#1", "D#1", "C#1", "C#1", "F#1", "G#1"]
    for bar in range(18):
        b0 = B_S2 + bar * 4.0
        r = rb_roots[bar % len(rb_roots)]
        t_stingray.seek(b0)
        t_stingray.add(r, 1.5, 0.88)
        t_stingray.add(r, 1.0, 0.80)
        t_stingray.add(r, 1.5, 0.86)
    for bar in range(10):
        b0 = 180.0 + bar * 4.0
        r = rb_roots[bar % len(rb_roots)]
        t_stingray.seek(b0)
        t_stingray.add(r, 1.5, 0.88)
        t_stingray.add(r, 1.0, 0.80)
        t_stingray.add(r, 1.5, 0.86)

    # 1961 Hofner 500/1 Violin Bass hollow thump: S2 halftime bridge & hushed S4 valley
    for bar in range(12):
        b0 = 132.0 + bar * 4.0
        r = rb_roots[bar % len(rb_roots)]
        t_hofner.seek(b0)
        t_hofner.add(r, 2.0, 0.76)
        t_hofner.add(r, 2.0, 0.70)
    t_hofner.seek(B_S4)
    for p in ["F#2", "G#2", "F#2"]:
        t_hofner.add(p, 10.0, 0.42)

    # 1973 Rickenbacker 4001 stereo Rick-O-Sound clank: S3 7/8 A-Lydian -> B-Lydian lift
    for bar in range(16):
        b0 = B_S3 + bar * 3.5
        r = ["A1", "B1", "F#1", "E1"][(bar // 4) % 4]
        t_rick4001.seek(b0)
        t_rick4001.add(r, 1.5, 0.86)
        t_rick4001.add(r, 2.0, 0.82)
    for bar in range(16):
        b0 = B_S3 + 56.0 + bar * 3.5
        r = ["B1", "C#2", "G#1", "F#1"][(bar // 4) % 4]
        t_rick4001.seek(b0)
        t_rick4001.add(r, 3.5, 0.82)

    # 1982 Wal Mk1 resonant active studio filter growl: S5 climax return
    for bar in range(12):
        b0 = B_S5 + bar * 4.0
        r = rb_roots[bar % len(rb_roots)]
        t_walbass.seek(b0)
        t_walbass.add(r, 1.5, 0.90)
        t_walbass.add(r, 1.0, 0.82)
        t_walbass.add(r, 1.5, 0.88)

    # ------------------------------------------------------------------
    # 4. DRUMS (DnB + halftime bridge + 7/8 groove)
    # ------------------------------------------------------------------
    t_kick = Lane()
    t_snare = Lane()
    t_hat = Lane()
    t_bridge_kit = Lane()

    def add_dnb_bars(start_b: float, n_bars: int) -> None:
        for bar in range(n_bars):
            b0 = start_b + bar * 4.0
            t_kick.seek(b0)
            t_kick.add("C2", 0.5, 0.96)
            t_kick.seek(b0 + 2.5)
            t_kick.add("C2", 0.5, 0.90)
            if bar % 4 == 3:
                t_kick.seek(b0 + 3.5)
                t_kick.add("C2", 0.5, 0.78)
            t_snare.seek(b0 + 1.0)
            t_snare.add("D2", 0.5, 0.92)
            t_snare.seek(b0 + 3.0)
            t_snare.add("D2", 0.5, 0.94)
            t_hat.seek(b0)
            for k in range(8):
                t_hat.add("F#4", 0.5, 0.60 if k % 2 == 0 else 0.38)

    add_dnb_bars(B_S2, 18)

    for bar in range(12):
        b0 = 132.0 + bar * 4.0
        t_bridge_kit.seek(b0)
        t_bridge_kit.add("C2", 0.5, 0.90)
        t_bridge_kit.seek(b0 + 1.5)
        t_bridge_kit.add("C2", 0.5, 0.76)
        t_bridge_kit.seek(b0 + 2.0)
        t_bridge_kit.add("D2", 0.5, 0.88)
        t_bridge_kit.seek(b0 + 3.5)
        t_bridge_kit.add("D2", 0.5, 0.72)

    add_dnb_bars(180.0, 10)

    for bar in range(16):
        b0 = B_S3 + bar * 3.5
        t_kick.seek(b0)
        t_kick.add("C2", 0.5, 0.88)
        t_kick.seek(b0 + 2.0)
        t_kick.add("C2", 0.5, 0.82)
        t_snare.seek(b0 + 1.0)
        t_snare.add("D2", 0.5, 0.84)
        t_snare.seek(b0 + 2.5)
        t_snare.add("D2", 0.5, 0.80)
        t_hat.seek(b0)
        for k in range(7):
            t_hat.add("F#4", 0.5, 0.54 if k in (0, 2, 5) else 0.32)

    # S3 second half (B Lydian lift): open sparse 7/8 pulse without hi-hat
    for bar in range(16):
        b0 = B_S3 + 56.0 + bar * 3.5
        t_kick.seek(b0)
        t_kick.add("C2", 0.5, 0.82)
        t_snare.seek(b0 + 2.0)
        t_snare.add("D2", 0.5, 0.78)

    add_dnb_bars(B_S5, 12)

    return {
        "meta": {
            "title": "F# Lydian Canopy — Chapman Stick, Casio Phase-Distortion, Vintage Electric Basses & Abbey Road ADT",
            "artist": "chirpers",
            "album": "Demo Tape",
            "track": 3,
        },
        "about": (
            "Demo Tape t3 v11 (z99 pin 10bfe694): showcases all four newly live z99 engines and "
            "all 20 modes (10 new libguard-clean tapstick-* and czsynth-* patches plus inline "
            "ebass x5 and adt x5) in t3's F# Lydian Canopy 2:4:3 metric modulation (80 bpm 5/4 -> "
            "160 bpm 4/4 DnB & Hofner/Bass VI/Sunslap halftime bridge -> 120 bpm 7/8 A Lydian -> "
            "hushed Coral Sitar/Sustainer/HT-700 valley -> 160 bpm Wal/Quad return -> 5/4 coda)."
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
            # --- 1. TAPSTICK (5 new chirper-zero patches) + ADT (abbey, sunslap) ---
            {
                "name": "tapstick-chapman-canopy",
                "gain": "-4.6dB",
                "pan": -0.14,
                "auto": {
                    "pk": {"points": pts_list([(0, 0.35), (45, 0.78), (380, 0.84), (432, 0.38)])},
                },
                "patch": {
                    "extends": "tapstick-chapman",
                    "synth": {
                        "layers": [{"type": "tapstick", "tapstick": {
                            "kind": "chapman", "tap": 0.74, "sustain": 0.16,
                            "decay": 0.68, "bite": 0.56, "spread": 0.72,
                            "pickup": {"value": 0.32, "mod": [{"src": "auto.pk", "amount": 0.56}]},
                        }}],
                        "amp": "a=3ms d=180ms s=0.72 r=260ms",
                    },
                },
                "score": t_chapman.finish(),
            },
            {
                "name": "tapstick-rick12-abbey",
                "gain": "-5.6dB",
                "pan": 0.18,
                "patch": {
                    "extends": "tapstick-rick12",
                    "fx": [
                        "adt kind=abbey delay=0.42 drift=0.52 tone=0.72 drive=0.34 spread=0.84 mix=0.68",
                        "chamber kind=goldstar decay=0.40 damp=0.46 spin=0.26 predelay=0.10 spread=0.72 mix=0.18",
                    ],
                },
                "score": t_rick12.finish(),
            },
            {
                "name": "tapstick-bassvi-sunslap",
                "gain": "-5.2dB",
                "pan": -0.22,
                "patch": {
                    "extends": "tapstick-bassvi",
                    "fx": [
                        "adt kind=sunslap delay=0.48 drift=0.44 tone=0.64 drive=0.38 spread=0.76 mix=0.62",
                    ],
                },
                "score": t_bassvi.finish(),
            },
            {
                "name": "tapstick-coralsitar-raga",
                "gain": "-5.4dB",
                "pan": 0.24,
                "patch": {"extends": "tapstick-coralsitar"},
                "score": t_coralsitar.finish(),
            },
            {
                "name": "tapstick-sustainer-bloom",
                "gain": "-6.0dB",
                "pan": -0.18,
                "auto": {
                    "sus": {"points": pts_list([(20, 0.52), (55, 0.88), (345, 0.42), (390, 0.90), (432, 0.35)])},
                },
                "patch": {
                    "extends": "tapstick-sustainer",
                    "synth": {
                        "layers": [{"type": "tapstick", "tapstick": {
                            "kind": "sustainer", "tap": 0.42, "pickup": 0.62,
                            "decay": 0.78, "bite": 0.44, "spread": 0.82,
                            "sustain": {"value": 0.35, "mod": [{"src": "auto.sus", "amount": 0.58}]},
                        }}],
                        "amp": "a=55ms d=220ms s=0.84 r=380ms",
                    },
                },
                "score": t_sustainer.finish(),
            },

            # --- 2. CZSYNTH (5 new chirper-zero patches) + ADT (quad, overdub) ---
            {
                "name": "czsynth-cz101-quad",
                "gain": "-5.6dB",
                "pan": 0.14,
                "auto": {
                    "dcw": {"points": pts_list([(60, 0.45), (120, 0.88), (156, 0.38), (395, 0.92)])},
                },
                "patch": {
                    "extends": "czsynth-cz101",
                    "synth": {
                        "layers": [{"type": "czsynth", "czsynth": {
                            "kind": "cz101", "detune": 0.44, "env_amt": 0.52,
                            "wave": 0.22, "ring": 0.34, "spread": 0.74,
                            "dcw": {"value": 0.34, "mod": [{"src": "auto.dcw", "amount": 0.58}]},
                        }}],
                        "amp": "a=6ms d=180ms s=0.78 r=240ms",
                    },
                    "fx": [
                        "adt kind=quad delay=0.52 drift=0.54 tone=0.70 drive=0.32 spread=0.88 mix=0.66",
                    ],
                },
                "score": t_cz101.finish(),
            },
            {
                "name": "czsynth-czres-sweep",
                "gain": "-5.8dB",
                "pan": -0.24,
                "auto": {
                    "dcw": {"points": pts_list([(60, 0.25), (124, 0.92), (200, 0.84), (400, 0.94)])},
                },
                "patch": {
                    "extends": "czsynth-czres",
                    "synth": {
                        "layers": [{"type": "czsynth", "czsynth": {
                            "kind": "czres", "detune": 0.46, "env_amt": 0.56,
                            "wave": 0.28, "ring": 0.40, "spread": 0.76,
                            "dcw": {"value": 0.24, "mod": [{"src": "auto.dcw", "amount": 0.70}]},
                        }}],
                        "amp": "a=4ms d=140ms s=0.72 r=220ms",
                    },
                },
                "score": t_czres.finish(),
            },
            {
                "name": "czsynth-czring-bells",
                "gain": "-6.4dB",
                "pan": 0.22,
                "patch": {"extends": "czsynth-czring"},
                "score": t_czring.finish(),
            },
            {
                "name": "czsynth-vz1-overdub",
                "gain": "-5.6dB",
                "pan": -0.16,
                "patch": {
                    "extends": "czsynth-vz1",
                    "fx": [
                        "adt kind=overdub delay=0.50 drift=0.60 tone=0.72 drive=0.30 spread=0.82 mix=0.64",
                    ],
                },
                "score": t_vz1.finish(),
            },
            {
                "name": "czsynth-ht700-pad",
                "gain": "-5.4dB",
                "pan": 0.0,
                "auto": {
                    "dcw": {"points": pts_list([(0, 0.28), (55, 0.68), (156, 0.48), (345, 0.24), (392, 0.78), (432, 0.26)])},
                },
                "patch": {
                    "extends": "czsynth-ht700",
                    "synth": {
                        "layers": [{"type": "czsynth", "czsynth": {
                            "kind": "ht700", "detune": 0.46, "env_amt": 0.44,
                            "wave": 0.26, "ring": 0.56, "spread": 0.78,
                            "dcw": {"value": 0.24, "mod": [{"src": "auto.dcw", "amount": 0.56}]},
                        }}],
                        "amp": "a=35ms d=260ms s=0.82 r=380ms",
                    },
                },
                "score": t_ht700.finish(),
            },

            # --- 3. NEW z99 EBASS (ALL 5 MODELS INLINE) + ADT (tight) ---
            {
                "name": "ebass-pbass-canopy",
                "gain": "-3.8dB",
                "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{"type": "ebass", "ebass": {
                            "kind": "pbass", "attack": 0.58, "body": 0.62, "spread": 0.32,
                            "tone": 0.58, "growl": 0.30, "mute": 0.24,
                        }}],
                        "amp": "a=3ms d=220ms s=0.82 r=260ms",
                    },
                },
                "score": t_pbass.finish(),
            },
            {
                "name": "ebass-stingray-tight",
                "gain": "-2.8dB",
                "pan": 0.0,
                "auto": {
                    "grw": {"points": pts_list([(60, 0.32), (110, 0.74), (195, 0.78)])},
                },
                "patch": {
                    "synth": {
                        "layers": [{"type": "ebass", "ebass": {
                            "kind": "stingray", "attack": 0.78, "body": 0.56, "spread": 0.48,
                            "tone": 0.70, "mute": 0.18,
                            "growl": {"value": 0.28, "mod": [{"src": "auto.grw", "amount": 0.52}]},
                        }}],
                        "amp": "a=2ms d=180ms s=0.82 r=200ms",
                    },
                    "fx": ["adt kind=tight delay=0.40 drift=0.34 tone=0.72 drive=0.28 spread=0.72 mix=0.56"],
                },
                "score": t_stingray.finish(),
            },
            {
                "name": "ebass-hofner-bridge",
                "gain": "-3.4dB",
                "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{"type": "ebass", "ebass": {
                            "kind": "hofner", "attack": 0.48, "body": 0.72, "spread": 0.36,
                            "tone": 0.50, "growl": 0.22, "mute": 0.30,
                        }}],
                        "amp": "a=4ms d=240ms s=0.80 r=240ms",
                    },
                },
                "score": t_hofner.finish(),
            },
            {
                "name": "ebass-rick4001-78",
                "gain": "-3.0dB",
                "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{"type": "ebass", "ebass": {
                            "kind": "rick4001", "attack": 0.80, "body": 0.54, "spread": 0.62,
                            "tone": 0.74, "growl": 0.48, "mute": 0.16,
                        }}],
                        "amp": "a=2ms d=180ms s=0.82 r=200ms",
                    },
                },
                "score": t_rick4001.finish(),
            },
            {
                "name": "ebass-walbass-climax",
                "gain": "-2.6dB",
                "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{"type": "ebass", "ebass": {
                            "kind": "walbass", "attack": 0.74, "body": 0.60, "spread": 0.56,
                            "tone": 0.72, "growl": 0.54, "mute": 0.16,
                        }}],
                        "amp": "a=2ms d=190ms s=0.84 r=220ms",
                    },
                },
                "score": t_walbass.finish(),
            },

            # --- 4. DRUMS ---
            {
                "name": "kick-canopy",
                "gain": "-0.8dB",
                "pan": 0.0,
                "patch": {"extends": "snare-ludwig-kick"},
                "score": t_kick.finish(),
            },
            {
                "name": "snare-canopy",
                "gain": "-2.8dB",
                "pan": 0.0,
                "patch": {
                    "extends": "snare-ludwig",
                    "fx": [
                        "mic kind=sm57 proximity=0.44 axis=0.86 tube=0.34 hpf=0.20 spread=0.28 mix=0.60",
                        "chamber kind=capitol decay=0.32 damp=0.48 spin=0.20 predelay=0.06 spread=0.56 mix=0.16",
                    ],
                },
                "score": t_snare.finish(),
            },
            {
                "name": "bridge-goldstar",
                "gain": "-2.4dB",
                "pan": 0.0,
                "patch": {
                    "extends": "snare-ludwig",
                    "fx": ["chamber kind=goldstar decay=0.44 damp=0.44 spin=0.26 predelay=0.08 spread=0.70 mix=0.24"],
                },
                "score": t_bridge_kit.finish(),
            },
            {
                "name": "hat-air",
                "gain": "-13.6dB",
                "pan": 0.22,
                "patch": {
                    "synth": {
                        "layers": [{"type": "noise", "level": 0.72}],
                        "filters": [{"kind": "hp", "cutoff": "5800Hz", "q": 0.8}],
                        "amp": "1ms 0 1 48ms",
                    },
                },
                "score": t_hat.finish(),
            },
        ],
        "master": {
            "gain": "0.0dB",
            "fx": [
                "gain gain=0.6dB",
                "filter kind=hp cutoff=30Hz",
                "filter kind=lowshelf cutoff=200Hz gain=6.8dB",
                "filter kind=peak cutoff=620Hz q=0.65 gain=-2.8dB",
                "filter kind=highshelf cutoff=7500Hz gain=-3.8dB",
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
