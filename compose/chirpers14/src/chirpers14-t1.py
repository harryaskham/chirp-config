#!/usr/bin/env python3
"""Generate chirpers14-t1 v22 — D-Dorian Atlas Rondo (live z111 pin 6a40a223: dronesynth, modernfm, distbox, andean).

Keeps t1's 6-movement 364-beat (208.4 s) A - B - C - D - B' - A' D-Dorian Atlas Rondo form
(108 bpm 4/4 D Dorian -> 108 bpm 7/8 A Aeolian drumless chamber fugue -> 126 bpm 4/4 D Mixolydian
scherzo -> 76 bpm 3/4 hushed F-Lydian sanctuary -> 108 bpm 7/8 faithful B' return -> 108 bpm 4/4
grand Atlas finale) while showcasing ALL 20 newly live z111 modes:
  - `dronesynth-*` x5 (`lyra8`, `strega`, `solar42`, `elmyra`, `hydrasynth`)
  - `modernfm-*` x5 (`digitone`, `opsix`, `monomachine`, `op1`, `medusa`)
  - All 5 inline `distbox` 1978-1995 distortion stompboxes (`ds1`, `guvnor`, `mt2`, `shredmaster`,
    `bd2`) with live `gain`/`tone` automation
  - All 5 inline `andean` Altiplano bamboo & carved-wood winds (`siku`, `tarka`, `moxeno`,
    `pinkillo`, `rondador`)
"""
from __future__ import annotations

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "songs/chirpers14-t1.yaml"

S1, S2, S3, S4, S5, S6, END = 0, 64, 120, 184, 232, 288, 364


def fmt(x: float) -> str:
    s = f"{x:.4f}".rstrip("0").rstrip(".")
    return s if s else "0"


def pts_list(pairs: list[tuple[float, float]]) -> list[list]:
    return [[f"{fmt(b)}b", round(v, 4)] for b, v in pairs]


class Lane:
    def __init__(self) -> None:
        self.t = 0.0
        self.toks: list[str] = []

    def seek(self, b: float) -> None:
        d = round(b - self.t, 6)
        if d < -1e-6:
            raise ValueError(f"backward seek {self.t} -> {b}")
        if d > 1e-6:
            self.toks.append(f"R/{fmt(d)}b")
            self.t = round(self.t + d, 6)

    def add(self, pitch: str, dur: float, vel: float) -> None:
        self.toks.append(f"{pitch}/{fmt(dur)}b@{vel:.2f}")
        self.t = round(self.t + dur, 6)

    def text(self, end_beat: float = END) -> str:
        if end_beat > self.t + 1e-6:
            self.seek(end_beat)
        return " ".join(self.toks)


def build_song() -> dict:
    dd_ch = ["D3,F3,A3,C4", "G3,B3,D4,F4", "A3,C4,E4,G4", "C3,E3,G3,B3"]
    am_ch = ["A3,C4,E4,G4", "F3,A3,C4,E4", "D3,F3,A3,C4", "E3,G3,B3,D4"]
    dm_ch = ["D3,F#3,A3,C4", "C3,E3,G3,B3", "G3,B3,D4,F4", "A3,C#4,E4,G4"]
    fl_ch = ["F3,A3,C4,E4", "G3,B3,D4,F#4", "D3,F3,A3,C4", "C3,E3,G3,B3"]

    # ------------------------------------------------------------------
    # 1. ALL 5 INLINE DISTBOX DISTORTION STOMPBOXES (ds1, guvnor, bd2, shredmaster, mt2)
    # ------------------------------------------------------------------
    t_ds1 = Lane()          # S1 & S6 Atlas theme lead (live gain automation)
    t_guvnor = Lane()       # S1 & S6 warm British rock bed & S4 F-Lydian swell
    t_bd2 = Lane()          # S3 D-Mixolydian funky blues-driver comp
    t_shredmaster = Lane()  # S3 scherzo syncopated shoegaze stabs & S6 coda lift
    t_mt2 = Lane()          # S3 scherzo tight Metal-Zone lead (live tone automation)

    atlas_theme = [
        ("D4", 1.5, 0.84), ("F4", 0.5, 0.78), ("A4", 1.5, 0.88), ("B4", 0.5, 0.82),
        ("C5", 1.5, 0.86), ("A4", 0.5, 0.80), ("G4", 2.0, 0.82),
        ("F4", 1.5, 0.80), ("G4", 0.5, 0.78), ("A4", 1.5, 0.86), ("C5", 0.5, 0.84),
        ("B4", 1.5, 0.84), ("A4", 0.5, 0.80), ("D4", 2.0, 0.82),
    ]
    for start in (S1, S1 + 16, S1 + 32, S1 + 48, S6, S6 + 16, S6 + 32):
        t_ds1.seek(start)
        for p, d, v in atlas_theme:
            t_ds1.add(p, d, v)
    t_ds1.seek(S6 + 48)
    for p, d, v in [
        ("D4", 1.5, 0.84), ("F4", 0.5, 0.78), ("A4", 1.5, 0.88), ("B4", 0.5, 0.82),
        ("C5", 1.5, 0.86), ("A4", 0.5, 0.80), ("G4", 2.0, 0.82), ("D4", 4.0, 0.78),
    ]:
        t_ds1.add(p, d, v)

    for bar in range(16):
        t_guvnor.seek(S1 + bar * 4)
        t_guvnor.add(dd_ch[(bar // 2) % 4], 3.7, 0.64)
    t_guvnor.seek(S4)
    t_guvnor.add("F3,A3,C4,E4", 47.2, 0.15)
    for bar in range(15):
        t_guvnor.seek(S6 + bar * 4)
        t_guvnor.add(dd_ch[(bar // 2) % 4], 3.7, 0.66 if bar < 13 else 0.56)

    for bar in range(16):
        b0 = S3 + bar * 4
        ch = dm_ch[(bar // 2) % 4]
        for off, d in [(0.0, 0.45), (0.75, 0.40), (1.5, 0.45), (2.5, 0.45), (3.25, 0.45)]:
            t_bd2.seek(b0 + off)
            t_bd2.add(ch, d, 0.74)

    for bar in range(16):
        b0 = S3 + bar * 4
        for off in (0.5, 2.25, 3.5):
            t_shredmaster.seek(b0 + off)
            t_shredmaster.add(dm_ch[(bar // 2) % 4], 0.35, 0.72)
    for bar in range(15):
        b0 = S6 + bar * 4
        for off in (1.5, 3.25):
            t_shredmaster.seek(b0 + off)
            t_shredmaster.add(dd_ch[(bar // 2) % 4], 0.40, 0.68)

    scherzo_lead = [
        ("D5", 0.75, 0.86), ("C5", 0.75, 0.80), ("A4", 1.0, 0.84), ("F#4", 0.5, 0.78), ("G4", 1.0, 0.82),
        ("A4", 0.75, 0.84), ("B4", 0.75, 0.82), ("C5", 1.0, 0.86), ("D5", 1.5, 0.88),
    ]
    for rep in range(8):
        t_mt2.seek(S3 + rep * 8)
        for p, d, v in scherzo_lead:
            t_mt2.add(p, d, v)

    # ------------------------------------------------------------------
    # 2. ALL 5 MODERNFM PATCHES (digitone, opsix, monomachine, op1, medusa)
    # ------------------------------------------------------------------
    t_digitone = Lane()     # S1 & S6 Atlas counterpoint + S2 & S5 7/8 chamber fugue voice
    t_opsix = Lane()        # S1, S3 & S6 Altered-FM interlocking polyrhythm
    t_monomachine = Lane()  # S2 & S5 7/8 metallic 12-bit FM+ fugue pulse
    t_op1 = Lane()          # S2 & S5 7/8 sparkling fugue subject
    t_medusa = Lane()       # S2, S4 hushed sanctuary & S5 dark hybrid FM pedal

    for bar in range(16):
        b0 = S1 + bar * 4
        sc = ["D4", "F4", "A4", "B4", "C5"]
        for k in range(4):
            t_digitone.seek(b0 + k + 0.25)
            t_digitone.add(sc[(bar + k * 2) % 5], 0.35, 0.68)
    for bar in range(16):
        b0 = S2 + bar * 3.5
        notes = ["A4", "C5", "E5", "G5", "E5", "D5", "C5"]
        for k in range(7):
            t_digitone.seek(b0 + k * 0.5)
            t_digitone.add(notes[(k + bar) % 7], 0.40, 0.68 if k in (0, 2, 4) else 0.56)
    for bar in range(16):
        b0 = S5 + bar * 3.5
        notes = ["A4", "C5", "E5", "G5", "E5", "D5", "C5"]
        for k in range(7):
            t_digitone.seek(b0 + k * 0.5)
            t_digitone.add(notes[(k + bar) % 7], 0.40, 0.68 if k in (0, 2, 4) else 0.56)
    for bar in range(15):
        b0 = S6 + bar * 4
        sc = ["D4", "F4", "A4", "B4", "C5"]
        for k in range(4):
            t_digitone.seek(b0 + k + 0.25)
            t_digitone.add(sc[(bar + k * 2) % 5], 0.35, 0.68)

    for start, bars in [(S1, 16), (S3, 16), (S6, 15)]:
        for bar in range(bars):
            b0 = start + bar * 4
            sc = ["D3", "F3", "G3", "A3", "C4"] if start != S3 else ["D3", "F#3", "G3", "A3", "C4"]
            for off, idx in [(0.0, 0), (0.75, 2), (1.5, 1), (2.25, 3), (3.0, 4)]:
                t_opsix.seek(b0 + off)
                t_opsix.add(sc[(idx + bar) % 5], 0.35, 0.70)

    for start in (S2, S5):
        for bar in range(16):
            b0 = start + bar * 3.5
            for off, p in [(0.0, "A3"), (0.375, "C4"), (0.75, "E4"), (1.375, "A3"), (2.0, "C4"), (2.625, "E4"), (3.125, "G4")]:
                t_monomachine.seek(b0 + off)
                t_monomachine.add(p, 0.32, 0.68)

    fugue_78 = [
        ("A4", 0.75, 0.76), ("B4", 0.75, 0.74), ("C5", 1.0, 0.80), ("E5", 1.0, 0.82),
        ("D5", 0.75, 0.76), ("C5", 0.75, 0.74), ("B4", 1.0, 0.76), ("G4", 1.0, 0.74),
        ("A4", 0.75, 0.78), ("C5", 0.75, 0.76), ("D5", 1.0, 0.80), ("F5", 1.0, 0.82),
        ("E5", 0.75, 0.78), ("C5", 0.75, 0.74), ("A4", 2.0, 0.78),
    ]
    for start in (S2, S5):
        for rep in range(4):
            t_op1.seek(start + rep * 14.0)
            for p, d, v in fugue_78:
                t_op1.add(p, d, v)

    for bar in range(16):
        t_medusa.seek(S2 + bar * 3.5)
        t_medusa.add(["A2", "F2", "D2", "E2"][(bar // 2) % 4], 3.2, 0.64)
    t_medusa.seek(S4)
    t_medusa.add("F2", 47.2, 0.17)
    for bar in range(16):
        t_medusa.seek(S5 + bar * 3.5)
        t_medusa.add(["A2", "F2", "D2", "E2"][(bar // 2) % 4], 3.2, 0.64)

    # ------------------------------------------------------------------
    # 3. ALL 5 DRONESYNTH PATCHES (lyra8, strega, solar42, elmyra, hydrasynth)
    # ------------------------------------------------------------------
    t_lyra8 = Lane()       # S1, S4 hushed sanctuary & S6 organismic Atlas swell
    t_strega = Lane()      # S2 & S5 7/8 murky chamber drone undercurrent
    t_solar42 = Lane()     # S4 hushed F-Lydian cathedral sanctuary & S6 warm glow
    t_elmyra = Lane()      # S3 D-Mixolydian industrial wavefold drive
    t_hydrasynth = Lane()  # S1, S2, S5 & S6 WaveScan crystalline upper halo

    for bar in range(0, 16, 4):
        t_lyra8.seek(S1 + bar * 4)
        t_lyra8.add(["D3,A3", "G3,D4", "A3,E4", "C3,G3"][bar // 4], 14.5, 0.54)
    t_lyra8.seek(S4)
    t_lyra8.add("F3,C4,G4", 47.2, 0.16)
    for bar in range(0, 12, 4):
        t_lyra8.seek(S6 + bar * 4)
        t_lyra8.add(["D3,A3", "G3,D4", "A3,E4"][bar // 4], 14.5, 0.56)
    t_lyra8.seek(S6 + 48)
    t_lyra8.add("D3,A3", 10.5, 0.52)

    for start in (S2, S5):
        for bar in range(0, 16, 2):
            t_strega.seek(start + bar * 3.5)
            t_strega.add(am_ch[(bar // 2) % 4], 6.4, 0.54)

    t_solar42.seek(S4)
    t_solar42.add("F4,A4,B4", 47.2, 0.18)
    for bar in range(0, 12, 4):
        t_solar42.seek(S6 + bar * 4 + 2.0)
        t_solar42.add(["D4,F4", "G4,B4", "A4,C5"][bar // 4], 12.5, 0.52)
    t_solar42.seek(S6 + 48)
    t_solar42.add("D4,A4", 10.5, 0.48)

    for bar in range(0, 16, 2):
        t_elmyra.seek(S3 + bar * 4)
        t_elmyra.add(["D3,C4", "C3,B3", "G3,F4", "A3,G4"][(bar // 2) % 4], 7.4, 0.62)

    for bar in range(0, 16, 4):
        t_hydrasynth.seek(S1 + bar * 4 + 2.0)
        t_hydrasynth.add(["F4,A4", "B4,D5", "C5,E5", "E4,G4"][bar // 4], 12.0, 0.46)
    for start in (S2, S5):
        for bar in range(0, 16, 4):
            t_hydrasynth.seek(start + bar * 3.5 + 1.5)
            t_hydrasynth.add(["A4,C5", "F4,A4", "D4,F4", "E4,G4"][bar // 4], 11.0, 0.46)
    for bar in range(0, 12, 4):
        t_hydrasynth.seek(S6 + bar * 4 + 2.0)
        t_hydrasynth.add(["F4,A4", "B4,D5", "C5,E5"][bar // 4], 12.0, 0.48)
    t_hydrasynth.seek(S6 + 48)
    t_hydrasynth.add("D4,F4,A4", 10.5, 0.44)

    # ------------------------------------------------------------------
    # 4. ALL 5 INLINE ANDEAN ALTIPLANO WINDS (siku, tarka, moxeno, pinkillo, rondador)
    # ------------------------------------------------------------------
    t_siku = Lane()      # S2 & S5 7/8 singing zampona chamber lead
    t_tarka = Lane()     # S1 & S6 Atlas counter-horn with raw tara split-tone
    t_moxeno = Lane()    # S3 D-Mixolydian cavernous bass flute & S4 valley anchor
    t_pinkillo = Lane()  # S1 & S6 crisp high festival cane flourish
    t_rondador = Lane()  # S4 hushed F-Lydian chordal panpipe & S6 glow

    for start in (S2, S5):
        for rep in range(4):
            t_siku.seek(start + rep * 14.0)
            for p, d in [
                ("A4", 2.0), ("C5", 1.5), ("D5", 2.0), ("C5", 1.5),
                ("E5", 2.0), ("D5", 1.5), ("C5", 1.5), ("A4", 2.0),
            ]:
                t_siku.add(p, d, 0.68)

    for start in (S1, S6):
        for bar in range(0, 12 if start == S6 else 16, 4):
            t_tarka.seek(start + bar * 4 + 4.0)
            for p, d in [("A4", 1.5), ("B4", 1.5), ("C5", 2.0), ("A4", 1.5), ("G4", 1.5)]:
                t_tarka.add(p, d, 0.72)
    t_tarka.seek(S6 + 48)
    t_tarka.add("D5", 6.0, 0.64)

    for bar in range(16):
        b0 = S3 + bar * 4
        r = ["D2", "C2", "G2", "A2"][(bar // 2) % 4]
        t_moxeno.seek(b0)
        t_moxeno.add(r, 1.5, 0.80)
        t_moxeno.seek(b0 + 2.0)
        t_moxeno.add(r, 1.5, 0.76)
    t_moxeno.seek(S4)
    t_moxeno.add("F2", 47.2, 0.18)

    for start, bars in [(S1, 16), (S6, 15)]:
        for bar in range(0, bars, 2):
            b0 = start + bar * 4
            for i, off in enumerate([0.0, 1.5, 3.0, 4.5, 6.0]):
                if b0 + off + 0.8 <= (S1 + 64 if start == S1 else S6 + 60):
                    t_pinkillo.seek(b0 + off)
                    t_pinkillo.add(["D5", "A5", "C5", "B5", "A5"][i], 0.65, 0.58)

    t_rondador.seek(S4)
    t_rondador.add("C5,E5", 47.2, 0.18)
    for bar in range(0, 15, 2):
        t_rondador.seek(S6 + bar * 4)
        t_rondador.add(["D4,F4", "G4,B4", "A4,C5", "C4,E4"][(bar // 2) % 4], 3.4, 0.56)

    # ------------------------------------------------------------------
    # 5. FOUNDATION: BASS & DRUMS (SILENT IN S2, S4, S5!)
    # ------------------------------------------------------------------
    t_bass = Lane()
    t_kit = Lane()

    for start, bars, roots in [
        (S1, 16, ["D1", "G1", "A1", "C2"]),
        (S3, 16, ["D1", "C2", "G1", "A1"]),
        (S6, 15, ["D1", "G1", "A1", "C2"]),
    ]:
        for bar in range(bars):
            b0 = start + bar * 4
            r = roots[(bar // 2) % 4]
            t_bass.seek(b0)
            t_bass.add(r, 1.5, 0.88)
            t_bass.seek(b0 + 2.0)
            t_bass.add(r, 1.25, 0.82)
            t_bass.seek(b0 + 3.5)
            t_bass.add(r, 0.40, 0.76)

    for start, bars in [(S1, 16), (S3, 16), (S6, 15)]:
        for bar in range(bars):
            b0 = start + bar * 4
            hits = (
                [
                    (0.0, "C2", 0.94), (0.25, "F#4", 0.54), (0.625, "C2", 0.72),
                    (1.0, "D3", 0.92), (1.375, "F#4", 0.56), (1.75, "C2", 0.80),
                    (2.125, "F#4", 0.58), (2.5, "C2", 0.88), (3.0, "D3", 0.94),
                    (3.375, "A4", 0.64), (3.75, "D3", 0.54),
                ]
                if start != S3
                else [
                    (0.0, "C2", 0.96), (0.375, "F#4", 0.50), (0.5, "F#4", 0.56),
                    (0.75, "C2", 0.74), (1.0, "D3", 0.94), (1.5, "F#4", 0.56),
                    (1.75, "D3", 0.48), (2.0, "C2", 0.92), (2.5, "F#4", 0.54),
                    (3.0, "D3", 0.96), (3.5, "A4", 0.64), (3.75, "D3", 0.52),
                ]
            )
            for off, p, v in hits:
                t_kit.seek(b0 + off)
                t_kit.add(p, 0.10, v)

    return {
        "meta": {
            "title": "D-Dorian Atlas Rondo — Drone Synths, Modern FM, Distortion Stompboxes & Andean Winds",
            "artist": "chirpers",
            "album": "Demo Tape",
            "track": 1,
        },
        "about": (
            "Demo Tape t1 v22 (live z111 pin 6a40a223): keeps t1's 6-movement 364-beat (208.4 s) "
            "D-Dorian Atlas Rondo (A-B-C-D-B'-A': 108 bpm 4/4 D Dorian -> 108 bpm 7/8 A Aeolian "
            "drumless FM/Andean chamber fugue -> 126 bpm 4/4 D Mixolydian scherzo -> 76 bpm 3/4 "
            "hushed F-Lydian sanctuary -> 7/8 B' return -> grand finale) showcasing all 20 newly live "
            "z111 modes (dronesynth x5, modernfm x5, distbox x5 with live automation, andean x5)."
        ),
        "event_stable": True,
        "tempo": [
            {"at": f"{S1}b", "bpm": 108, "meter": "4/4"},
            {"at": f"{S2}b", "bpm": 108, "meter": "7/8"},
            {"at": f"{S3}b", "bpm": 126, "meter": "4/4"},
            {"at": f"{S4}b", "bpm": 76,  "meter": "3/4"},
            {"at": f"{S5}b", "bpm": 108, "meter": "7/8"},
            {"at": f"{S6}b", "bpm": 108, "meter": "4/4"},
        ],
        "tracks": [
            # --- 1. DISTBOX x5 (INLINE WITH LIVE AUTOMATION) ---
            {
                "name": "atlas-distbox-ds1",
                "gain": "-5.0dB",
                "pan": -0.18,
                "auto": {"drv": {"points": pts_list([(0, 0.36), (56, 0.78), (288, 0.44), (344, 0.84)])}},
                "patch": {
                    "extends": "eguitar-strat",
                    "fx": [{
                        "type": "distbox", "kind": "ds1",
                        "gain": {"value": 0.42, "mod": [{"src": "auto.drv", "amount": 0.44}]},
                        "tone": 0.62, "mid": 0.56, "tight": 0.58, "spread": 0.66, "mix": 0.90,
                    }],
                },
                "score": t_ds1.text(),
            },
            {
                "name": "atlas-distbox-guvnor",
                "gain": "-5.4dB",
                "pan": 0.20,
                "patch": {
                    "extends": "eguitar-lespaul",
                    "fx": ["distbox kind=guvnor gain=0.58 tone=0.58 mid=0.60 tight=0.52 spread=0.64 mix=0.88"],
                },
                "score": t_guvnor.text(),
            },
            {
                "name": "scherzo-distbox-bd2",
                "gain": "-5.4dB",
                "pan": -0.22,
                "patch": {
                    "extends": "eguitar-tele",
                    "fx": ["distbox kind=bd2 gain=0.54 tone=0.64 mid=0.54 tight=0.56 spread=0.66 mix=0.88"],
                },
                "score": t_bd2.text(),
            },
            {
                "name": "scherzo-distbox-shredmaster",
                "gain": "-5.4dB",
                "pan": 0.24,
                "patch": {
                    "extends": "eguitar-es335",
                    "fx": ["distbox kind=shredmaster gain=0.64 tone=0.56 mid=0.52 tight=0.48 spread=0.68 mix=0.90"],
                },
                "score": t_shredmaster.text(),
            },
            {
                "name": "scherzo-distbox-mt2",
                "gain": "-5.0dB",
                "pan": 0.16,
                "auto": {"tn": {"points": pts_list([(120, 0.44), (152, 0.78), (184, 0.56)])}},
                "patch": {
                    "extends": "eguitar-lespaul",
                    "fx": [{
                        "type": "distbox", "kind": "mt2",
                        "gain": 0.70,
                        "tone": {"value": 0.46, "mod": [{"src": "auto.tn", "amount": 0.36}]},
                        "mid": 0.44, "tight": 0.72, "spread": 0.68, "mix": 0.92,
                    }],
                },
                "score": t_mt2.text(),
            },

            # --- 2. MODERNFM x5 (REUSING LIBGUARD-CLEAN PATCHES) ---
            {"name": "atlas-modernfm-digitone", "gain": "-5.6dB", "pan": -0.26, "patch": {"extends": "modernfm-digitone"}, "score": t_digitone.text()},
            {"name": "atlas-modernfm-opsix", "gain": "-5.8dB", "pan": 0.26, "patch": {"extends": "modernfm-opsix"}, "score": t_opsix.text()},
            {"name": "fugue-modernfm-monomachine", "gain": "-5.6dB", "pan": -0.22, "patch": {"extends": "modernfm-monomachine"}, "score": t_monomachine.text()},
            {"name": "fugue-modernfm-op1", "gain": "-5.2dB", "pan": 0.16, "patch": {"extends": "modernfm-op1"}, "score": t_op1.text()},
            {"name": "fugue-modernfm-medusa", "gain": "-5.2dB", "pan": -0.14, "patch": {"extends": "modernfm-medusa"}, "score": t_medusa.text()},

            # --- 3. DRONESYNTH x5 (REUSING LIBGUARD-CLEAN PATCHES) ---
            {"name": "atlas-dronesynth-lyra8", "gain": "-6.0dB", "pan": 0.20, "patch": {"extends": "dronesynth-lyra8"}, "score": t_lyra8.text()},
            {"name": "fugue-dronesynth-strega", "gain": "-5.8dB", "pan": -0.20, "patch": {"extends": "dronesynth-strega"}, "score": t_strega.text()},
            {"name": "sanctuary-dronesynth-solar42", "gain": "-5.8dB", "pan": 0.12, "patch": {"extends": "dronesynth-solar42"}, "score": t_solar42.text()},
            {"name": "scherzo-dronesynth-elmyra", "gain": "-5.8dB", "pan": -0.18, "patch": {"extends": "dronesynth-elmyra"}, "score": t_elmyra.text()},
            {"name": "atlas-dronesynth-hydrasynth", "gain": "-6.2dB", "pan": -0.12, "patch": {"extends": "dronesynth-hydrasynth"}, "score": t_hydrasynth.text()},

            # --- 4. ANDEAN x5 (INLINE) ---
            {"name": "fugue-andean-siku", "gain": "-5.2dB", "pan": 0.20, "patch": {"synth": {"layers": [{"type": "andean", "andean": {"kind": "siku", "bamboo": 0.74, "hall": 0.48, "spread": 0.72, "breath": 0.48, "tara": 0.44, "vib": 0.46}}], "amp": "a=18ms d=180ms s=0.88 r=180ms"}}, "score": t_siku.text()},
            {"name": "atlas-andean-tarka", "gain": "-5.4dB", "pan": -0.16, "patch": {"synth": {"layers": [{"type": "andean", "andean": {"kind": "tarka", "bamboo": 0.72, "hall": 0.44, "spread": 0.68, "breath": 0.44, "tara": 0.76, "vib": 0.40}}], "amp": "a=16ms d=180ms s=0.88 r=180ms"}}, "score": t_tarka.text()},
            {"name": "scherzo-andean-moxeno", "gain": "-4.6dB", "pan": 0.0, "patch": {"synth": {"layers": [{"type": "andean", "andean": {"kind": "moxeno", "bamboo": 0.78, "hall": 0.50, "spread": 0.52, "breath": 0.52, "tara": 0.48, "vib": 0.38}}], "amp": "a=24ms d=220ms s=0.88 r=220ms"}}, "score": t_moxeno.text()},
            {"name": "atlas-andean-pinkillo", "gain": "-6.2dB", "pan": 0.24, "patch": {"synth": {"layers": [{"type": "andean", "andean": {"kind": "pinkillo", "bamboo": 0.70, "hall": 0.46, "spread": 0.70, "breath": 0.46, "tara": 0.42, "vib": 0.48}}], "amp": "a=12ms d=160ms s=0.84 r=160ms"}}, "score": t_pinkillo.text()},
            {"name": "sanctuary-andean-rondador", "gain": "-5.4dB", "pan": -0.18, "patch": {"synth": {"layers": [{"type": "andean", "andean": {"kind": "rondador", "bamboo": 0.74, "hall": 0.52, "spread": 0.74, "breath": 0.46, "tara": 0.68, "vib": 0.44}}], "amp": "a=22ms d=200ms s=0.88 r=220ms"}}, "score": t_rondador.text()},

            # --- 5. FOUNDATION ---
            {"name": "atlas-bass-svt", "gain": "-2.6dB", "pan": 0.0, "patch": {"extends": "bassamp-svt"}, "score": t_bass.text()},
            {"name": "atlas-kit-tr909", "gain": "-2.4dB", "pan": 0.0, "patch": {"extends": "drumbox-tr909"}, "score": t_kit.text()},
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
