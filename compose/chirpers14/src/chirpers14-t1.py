#!/usr/bin/env python3
"""Generate chirpers14-t1 v21 — D-Dorian Atlas Rondo (live z109 pin e31c1553: worldmallet, latinstring, stompcomp, saxfamily, preamp, archtop).

Keeps t1's 6-movement 364-beat (208.4 s) A - B - C - D - B' - A' D-Dorian Atlas Rondo form
(108 bpm 4/4 D Dorian -> 108 bpm 7/8 A Aeolian drumless chamber fugue -> 126 bpm 4/4 D Mixolydian
scherzo -> 76 bpm 3/4 hushed F-Lydian sanctuary -> 108 bpm 7/8 faithful B' return -> 108 bpm 4/4
grand Atlas finale) while showcasing ALL 30 newly live z109 modes:
  - `worldmallet-*` x5 (`ranat`, `amadinda`, `txalaparta`, `kulintang`, `bianzhong`)
  - `latinstring-*` x5 (`cuatro`, `cavaquinho`, `bandurria`, `caipira`, `requinto`)
  - `stompcomp-*` x5 (`dynacomp`, `ross`, `cs2`, `squeezer`, `cali76`) paired with all 5 inline `preamp`
    tube studio preamplifiers (`redd47`, `v76`, `portico`, `ua610`, `avalon737`)
  - All 5 inline `saxfamily` horns (`soprano`, `alto`, `tenor`, `baritone`, `basssax`)
  - All 5 inline `archtop` guitars (`gibsonl5`, `whitefalcon`, `tricone`, `weissenborn`, `fryingpan`)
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
    # 1. STOMPCOMP x5 + PREAMP x5
    # ------------------------------------------------------------------
    t_dyna = Lane()      # S1 & S6 Atlas theme lead
    t_ross = Lane()      # S1 & S6 warm chord bed & S4 F-Lydian sanctuary
    t_cs2 = Lane()       # S3 D-Mixolydian funky scherzo comp
    t_squeezer = Lane()  # S3 scherzo syncopated stabs & S6 coda lift
    t_cali76 = Lane()    # S3 scherzo lead & S6 harmony

    atlas_theme = [
        ("D4", 1.5, 0.84), ("F4", 0.5, 0.78), ("A4", 1.5, 0.88), ("B4", 0.5, 0.82),
        ("C5", 1.5, 0.86), ("A4", 0.5, 0.80), ("G4", 2.0, 0.82),
        ("F4", 1.5, 0.80), ("G4", 0.5, 0.78), ("A4", 1.5, 0.86), ("C5", 0.5, 0.84),
        ("B4", 1.5, 0.84), ("A4", 0.5, 0.80), ("D4", 2.0, 0.82),
    ]
    for start in (S1, S1 + 16, S1 + 32, S1 + 48, S6, S6 + 16, S6 + 32):
        t_dyna.seek(start)
        for p, d, v in atlas_theme:
            t_dyna.add(p, d, v)
    t_dyna.seek(S6 + 48)
    for p, d, v in [("D4", 1.5, 0.84), ("F4", 0.5, 0.78), ("A4", 1.5, 0.88), ("B4", 0.5, 0.82), ("C5", 1.5, 0.86), ("A4", 0.5, 0.80), ("G4", 2.0, 0.82), ("D4", 4.0, 0.78)]:
        t_dyna.add(p, d, v)

    for bar in range(16):
        t_ross.seek(S1 + bar * 4)
        t_ross.add(dd_ch[(bar // 2) % 4], 3.7, 0.64)
    for bar in range(0, 16, 2):
        t_ross.seek(S4 + bar * 3)
        t_ross.add(fl_ch[(bar // 2) % 4], 5.6, 0.18)
    for bar in range(15):
        t_ross.seek(S6 + bar * 4)
        t_ross.add(dd_ch[(bar // 2) % 4], 3.7, 0.66 if bar < 13 else 0.54)

    for bar in range(16):
        b0 = S3 + bar * 4
        ch = dm_ch[(bar // 2) % 4]
        for off, d in [(0.0, 0.45), (0.75, 0.40), (1.5, 0.45), (2.5, 0.45), (3.25, 0.45)]:
            t_cs2.seek(b0 + off)
            t_cs2.add(ch, d, 0.74)

    for bar in range(16):
        b0 = S3 + bar * 4
        for off in (0.5, 2.25, 3.5):
            t_squeezer.seek(b0 + off)
            t_squeezer.add(dm_ch[(bar // 2) % 4], 0.35, 0.72)
    for bar in range(14):
        b0 = S6 + bar * 4
        for off in (1.5, 3.25):
            t_squeezer.seek(b0 + off)
            t_squeezer.add(dd_ch[(bar // 2) % 4], 0.40, 0.68)

    scherzo_lead = [
        ("D5", 0.75, 0.86), ("C5", 0.75, 0.80), ("A4", 1.0, 0.84), ("F#4", 0.5, 0.78), ("G4", 1.0, 0.82),
        ("A4", 0.75, 0.84), ("B4", 0.75, 0.82), ("C5", 1.0, 0.86), ("D5", 1.5, 0.88),
    ]
    for rep in range(8):
        t_cali76.seek(S3 + rep * 8)
        for p, d, v in scherzo_lead:
            t_cali76.add(p, d, v)

    # ------------------------------------------------------------------
    # 2. WORLDMALLET x5 (ranat, amadinda, txalaparta, kulintang, bianzhong)
    # ------------------------------------------------------------------
    t_ranat = Lane()       # S1 & S6 crisp hardwood Atlas counterpoint
    t_amadinda = Lane()    # S1, S3 & S6 interlocking royal log polyrhythm
    t_txalaparta = Lane()  # S2 & S5 7/8 Basque dual-plank chamber pulse
    t_kulintang = Lane()   # S1 & S6 bronze kettle-gong fanfare
    t_bianzhong = Lane()   # S1, S4 hushed sanctuary & S6 imperial bell cadence

    for start, bars in [(S1, 16), (S6, 15)]:
        for bar in range(bars):
            b0 = start + bar * 4
            sc = ["D4", "F4", "A4", "B4", "C5"]
            for k in range(4):
                t_ranat.seek(b0 + k + 0.25)
                t_ranat.add(sc[(bar + k * 2) % 5], 0.35, 0.68)

    for start, bars in [(S1, 16), (S3, 16), (S6, 15)]:
        for bar in range(bars):
            b0 = start + bar * 4
            sc = ["D3", "F3", "G3", "A3", "C4"] if start != S3 else ["D3", "F#3", "G3", "A3", "C4"]
            for off, idx in [(0.0, 0), (0.75, 2), (1.5, 1), (2.25, 3), (3.0, 4)]:
                t_amadinda.seek(b0 + off)
                t_amadinda.add(sc[(idx + bar) % 5], 0.35, 0.70)

    for start in (S2, S5):
        for bar in range(16):  # 16 bars of 7/8 (3.5b each = 56b)
            b0 = start + bar * 3.5
            for off, p in [(0.0, "A3"), (0.75, "E4"), (1.5, "A3"), (2.0, "C4"), (2.75, "E4")]:
                t_txalaparta.seek(b0 + off)
                t_txalaparta.add(p, 0.32, 0.68)

    for start, bars in [(S1, 16), (S6, 15)]:
        for bar in range(0, bars, 2):
            b0 = start + bar * 4
            for i, off in enumerate([0.0, 1.5, 3.0, 4.5, 6.0]):
                t_kulintang.seek(b0 + off)
                t_kulintang.add(["D4", "A4", "C5", "B4", "A4"][i], 0.75, 0.70)

    for bar in range(0, 16, 4):
        t_bianzhong.seek(S1 + bar * 4)
        t_bianzhong.add(["D4", "G4", "A4", "C4"][bar // 4], 7.0, 0.60)
    for bar in range(0, 16, 4):
        t_bianzhong.seek(S4 + bar * 3)
        t_bianzhong.add(["F4", "G4", "A4", "C5"][bar // 4], 9.5, 0.20)
    for bar in range(0, 12, 4):
        t_bianzhong.seek(S6 + bar * 4)
        t_bianzhong.add(["D4", "G4", "A4"][bar // 4], 6.5, 0.62)
    t_bianzhong.seek(S6 + 44)
    t_bianzhong.add("D4", 4.0, 0.56)

    # ------------------------------------------------------------------
    # 3. LATINSTRING x5 (S2 & S5 7/8 A-AEOLIAN DRUMLESS CHAMBER FUGUE!)
    # ------------------------------------------------------------------
    t_cuatro = Lane()     # S2 & S5 7/8 re-entrant rhythmic drive
    t_cavaq = Lane()      # S2 & S5 7/8 high counterpoint
    t_bandurria = Lane()  # S2 & S5 7/8 12-string shimmering fugue subject
    t_caipira = Lane()    # S2 & S5 7/8 10-string octave bass-tenor bed
    t_requinto = Lane()   # S2 & S5 7/8 romantic answer & S4 F-Lydian sanctuary

    for start in (S2, S5):
        for bar in range(16):
            b0 = start + bar * 3.5
            ch = am_ch[(bar // 2) % 4]
            for off in (0.0, 1.0, 2.0, 2.75):
                t_cuatro.seek(b0 + off)
                t_cuatro.add(ch, 0.45, 0.68)

    for start in (S2, S5):
        for bar in range(16):
            b0 = start + bar * 3.5
            notes = ["A4", "C5", "E5", "G5", "E5", "D5", "C5"]
            for k in range(7):
                t_cavaq.seek(b0 + k * 0.5)
                t_cavaq.add(notes[(k + bar) % 7], 0.40, 0.68 if k in (0, 2, 4) else 0.56)

    fugue_78 = [
        ("A4", 0.75, 0.76), ("B4", 0.75, 0.74), ("C5", 1.0, 0.80), ("E5", 1.0, 0.82),
        ("D5", 0.75, 0.76), ("C5", 0.75, 0.74), ("B4", 1.0, 0.76), ("G4", 1.0, 0.74),
        ("A4", 0.75, 0.78), ("C5", 0.75, 0.76), ("D5", 1.0, 0.80), ("F5", 1.0, 0.82),
        ("E5", 0.75, 0.78), ("C5", 0.75, 0.74), ("A4", 2.0, 0.78),
    ]
    for start in (S2, S5):
        for rep in range(4):
            t_bandurria.seek(start + rep * 14.0)
            for p, d, v in fugue_78:
                t_bandurria.add(p, d, v)

    for start in (S2, S5):
        for bar in range(16):
            b0 = start + bar * 3.5
            t_caipira.seek(b0)
            t_caipira.add(am_ch[(bar // 2) % 4], 3.2, 0.66)

    for bar in range(1, 16, 2):
        b0 = S2 + bar * 3.5
        t_requinto.seek(b0 + 0.5)
        for p, d in [("E4", 1.0), ("G4", 1.0), ("A4", 1.0)]:
            t_requinto.add(p, d, 0.68)
    for bar in range(0, 16, 4):
        t_requinto.seek(S4 + bar * 3 + 1.5)
        t_requinto.add(["C5", "B4", "A4", "F4"][bar // 4], 8.0, 0.18)
    for bar in range(1, 16, 2):
        b0 = S5 + bar * 3.5
        t_requinto.seek(b0 + 0.5)
        for p, d in [("E4", 1.0), ("G4", 1.0), ("A4", 1.0)]:
            t_requinto.add(p, d, 0.68)

    # ------------------------------------------------------------------
    # 4. SAXFAMILY x5 (soprano, alto, tenor, baritone, basssax)
    # ------------------------------------------------------------------
    t_soprano = Lane()   # S2 & S5 7/8 singing soprano sax chamber lead
    t_alto = Lane()      # S1 & S6 Atlas theme counter-horn
    t_tenor = Lane()     # S1, S4 hushed subtone sanctuary & S6 finale
    t_bari = Lane()      # S1 & S6 muscular D-Dorian baritone horn anchor
    t_basssax = Lane()   # S3 D-Mixolydian cavernous bass-sax groove

    for start in (S2, S5):
        for rep in range(4):
            t_soprano.seek(start + rep * 14.0)
            for p, d in [("A4", 2.0), ("C5", 1.5), ("D5", 2.0), ("C5", 1.5), ("E5", 2.0), ("D5", 1.5), ("C5", 1.5), ("A4", 2.0)]:
                t_soprano.add(p, d, 0.68)

    for start in (S1, S6):
        for bar in range(0, 16, 4):
            t_alto.seek(start + bar * 4 + 4.0)
            for p, d in [("A4", 1.5), ("B4", 1.5), ("C5", 2.0), ("A4", 1.5), ("G4", 1.5)]:
                t_alto.add(p, d, 0.74)

    for bar in range(0, 16, 4):
        t_tenor.seek(S1 + bar * 4)
        t_tenor.add(["D4", "G4", "A4", "F4"][bar // 4], 3.5, 0.66)
    for bar in range(0, 16, 4):
        t_tenor.seek(S4 + bar * 3 + 0.5)
        t_tenor.add(["A4", "G4", "F4", "E4"][bar // 4], 9.0, 0.20)
    for bar in range(0, 14, 2):
        t_tenor.seek(S6 + bar * 4)
        t_tenor.add(["D4", "F4", "G4", "A4", "C5", "A4", "D4"][bar // 2], 3.5, 0.68)

    for start, bars in [(S1, 16), (S6, 15)]:
        for bar in range(bars):
            b0 = start + bar * 4
            r = ["D2", "G2", "A2", "C2"][(bar // 2) % 4]
            t_bari.seek(b0)
            t_bari.add(r, 1.75, 0.80)
            t_bari.seek(b0 + 2.0)
            t_bari.add(r, 1.60, 0.74)

    for bar in range(16):
        b0 = S3 + bar * 4
        r = ["D1", "C2", "G1", "A1"][(bar // 2) % 4]
        t_basssax.seek(b0)
        t_basssax.add(r, 1.5, 0.84)
        t_basssax.seek(b0 + 2.0)
        t_basssax.add(r, 1.5, 0.80)

    # ------------------------------------------------------------------
    # 5. ARCHTOP x5 (gibsonl5, whitefalcon, tricone, weissenborn, fryingpan)
    # ------------------------------------------------------------------
    t_l5 = Lane()       # S1 & S6 warm carved jazz comp & S4 sanctuary
    t_falcon = Lane()   # S1 & S6 Bigsby chord bloom
    t_tricone = Lane()  # S3 D-Mixolydian German-silver metallic stabs
    t_weiss = Lane()    # S4 hushed F-Lydian Hawaiian koa lap-steel glide
    t_fpan = Lane()     # S3 Rickenbacker aluminum horseshoe steel solo

    for bar in range(0, 16, 2):
        t_l5.seek(S1 + bar * 4)
        t_l5.add(dd_ch[(bar // 2) % 4], 3.6, 0.64)
    for bar in range(0, 16, 4):
        t_l5.seek(S4 + bar * 3)
        t_l5.add(fl_ch[bar // 4], 9.0, 0.17)
    for bar in range(0, 14, 2):
        t_l5.seek(S6 + bar * 4)
        t_l5.add(dd_ch[(bar // 2) % 4], 3.6, 0.64)

    for start in (S1, S6):
        for bar in range(1, 15, 2):
            t_falcon.seek(start + bar * 4)
            t_falcon.add(dd_ch[(bar // 2) % 4], 3.4, 0.66)

    for bar in range(16):
        b0 = S3 + bar * 4
        t_tricone.seek(b0 + 1.5)
        t_tricone.add(dm_ch[(bar // 2) % 4], 1.25, 0.68)

    for bar in range(0, 16, 4):
        t_weiss.seek(S4 + bar * 3 + 3.0)
        t_weiss.add(["C5", "B4", "A4", "F4"][bar // 4], 7.5, 0.20)

    for rep in range(4):
        t_fpan.seek(S3 + rep * 16 + 8.0)
        for p, d in [("D5", 1.5), ("F#5", 1.5), ("E5", 1.5), ("D5", 1.5), ("A4", 2.0)]:
            t_fpan.add(p, d, 0.78)

    # ------------------------------------------------------------------
    # 6. FOUNDATION: BASS & DRUMS (SILENT IN S2, S4, S5!)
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
                [(0.0, "C2", 0.94), (0.375, "F#4", 0.48), (0.5, "F#4", 0.54), (1.0, "D3", 0.92), (1.625, "F#4", 0.46), (1.75, "C2", 0.76), (2.0, "F#4", 0.56), (2.5, "C2", 0.88), (3.0, "D3", 0.94), (3.5, "A4", 0.62), (3.75, "D3", 0.48)]
                if start != S3
                else [(0.0, "C2", 0.96), (0.375, "F#4", 0.50), (0.5, "F#4", 0.56), (0.75, "C2", 0.74), (1.0, "D3", 0.94), (1.5, "F#4", 0.56), (1.75, "D3", 0.48), (2.0, "C2", 0.92), (2.5, "F#4", 0.54), (3.0, "D3", 0.96), (3.5, "A4", 0.64), (3.75, "D3", 0.52)]
            )
            for off, p, v in hits:
                t_kit.seek(b0 + off)
                t_kit.add(p, 0.10, v)

    return {
        "meta": {
            "title": "D-Dorian Atlas Rondo — World Mallets, Latin Strings, Stompbox Compressors, Saxophones, Archtops & Tube Preamps",
            "artist": "chirpers",
            "album": "Demo Tape",
            "track": 1,
        },
        "about": (
            "Demo Tape t1 v21 (live z109 pin e31c1553): keeps t1's 6-movement 364-beat (208.4 s) "
            "D-Dorian Atlas Rondo (A-B-C-D-B'-A': 108 bpm 4/4 D Dorian -> 108 bpm 7/8 A Aeolian "
            "drumless Latin-string chamber fugue -> 126 bpm 4/4 D Mixolydian scherzo -> 76 bpm 3/4 "
            "hushed F-Lydian sanctuary -> 7/8 return -> grand finale) showcasing all 30 newly live "
            "z109 modes (worldmallet x5, latinstring x5, stompcomp x5, preamp x5, saxfamily x5, archtop x5)."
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
            # --- 1. STOMPCOMP x5 + PREAMP x5 ---
            {
                "name": "atlas-dynacomp-redd47",
                "gain": "-4.8dB",
                "pan": -0.18,
                "auto": {"sus": {"points": pts_list([(0, 0.54), (56, 0.86), (288, 0.62), (344, 0.88)])}},
                "patch": {
                    "extends": "stompcomp-dynacomp",
                    "fx": [
                        {
                            "type": "stompcomp", "kind": "dynacomp",
                            "sustain": {"value": 0.50, "mod": [{"src": "auto.sus", "amount": 0.42}]},
                            "attack": 0.36, "tone": 0.68, "grit": 0.46, "spread": 0.68, "mix": 0.92,
                        },
                        "preamp kind=redd47 gain=0.58 silk=0.60 air=0.60 hpf=0.22 spread=0.46 mix=0.90",
                    ],
                },
                "score": t_dyna.text(),
            },
            {
                "name": "atlas-ross-v76",
                "gain": "-5.4dB",
                "pan": 0.20,
                "patch": {
                    "extends": "stompcomp-ross",
                    "fx": [
                        "stompcomp kind=ross sustain=0.72 attack=0.40 tone=0.70 grit=0.40 spread=0.68 mix=0.92",
                        "preamp kind=v76 gain=0.52 silk=0.58 air=0.62 hpf=0.20 spread=0.48 mix=0.90",
                    ],
                },
                "score": t_ross.text(),
            },
            {
                "name": "scherzo-cs2-portico",
                "gain": "-5.2dB",
                "pan": -0.22,
                "patch": {
                    "extends": "stompcomp-cs2",
                    "fx": [
                        "stompcomp kind=cs2 sustain=0.64 attack=0.56 tone=0.76 grit=0.36 spread=0.70 mix=0.92",
                        "preamp kind=portico gain=0.54 silk=0.64 air=0.64 hpf=0.24 spread=0.48 mix=0.90",
                    ],
                },
                "score": t_cs2.text(),
            },
            {
                "name": "scherzo-squeezer-ua610",
                "gain": "-5.4dB",
                "pan": 0.24,
                "patch": {
                    "extends": "stompcomp-squeezer",
                    "fx": [
                        "stompcomp kind=squeezer sustain=0.68 attack=0.32 tone=0.62 grit=0.54 spread=0.66 mix=0.92",
                        "preamp kind=ua610 gain=0.60 silk=0.62 air=0.52 hpf=0.22 spread=0.46 mix=0.90",
                    ],
                },
                "score": t_squeezer.text(),
            },
            {
                "name": "scherzo-cali76-avalon737",
                "gain": "-4.8dB",
                "pan": 0.16,
                "patch": {
                    "extends": "stompcomp-cali76",
                    "fx": [
                        "stompcomp kind=cali76 sustain=0.68 attack=0.48 tone=0.74 grit=0.42 spread=0.70 mix=0.92",
                        "preamp kind=avalon737 gain=0.52 silk=0.56 air=0.72 hpf=0.24 spread=0.50 mix=0.90",
                    ],
                },
                "score": t_cali76.text(),
            },

            # --- 2. WORLDMALLET x5 ---
            {"name": "atlas-ranat", "gain": "-5.8dB", "pan": -0.26, "patch": {"extends": "worldmallet-ranat"}, "score": t_ranat.text()},
            {"name": "atlas-amadinda", "gain": "-5.6dB", "pan": 0.26, "patch": {"extends": "worldmallet-amadinda"}, "score": t_amadinda.text()},
            {"name": "fugue-txalaparta", "gain": "-5.6dB", "pan": -0.22, "patch": {"extends": "worldmallet-txalaparta"}, "score": t_txalaparta.text()},
            {"name": "atlas-kulintang", "gain": "-5.6dB", "pan": 0.22, "patch": {"extends": "worldmallet-kulintang"}, "score": t_kulintang.text()},
            {"name": "sanctuary-bianzhong", "gain": "-5.6dB", "pan": 0.08, "patch": {"extends": "worldmallet-bianzhong"}, "score": t_bianzhong.text()},

            # --- 3. LATINSTRING x5 (7/8 CHAMBER FUGUE) ---
            {"name": "fugue-cuatro", "gain": "-5.6dB", "pan": 0.26, "patch": {"extends": "latinstring-cuatro"}, "score": t_cuatro.text()},
            {"name": "fugue-cavaquinho", "gain": "-5.8dB", "pan": -0.26, "patch": {"extends": "latinstring-cavaquinho"}, "score": t_cavaq.text()},
            {"name": "fugue-bandurria", "gain": "-5.2dB", "pan": 0.16, "patch": {"extends": "latinstring-bandurria"}, "score": t_bandurria.text()},
            {"name": "fugue-caipira", "gain": "-5.2dB", "pan": -0.18, "patch": {"extends": "latinstring-caipira"}, "score": t_caipira.text()},
            {"name": "fugue-requinto", "gain": "-5.4dB", "pan": -0.12, "patch": {"extends": "latinstring-requinto"}, "score": t_requinto.text()},

            # --- 4. SAXFAMILY x5 ---
            {"name": "fugue-soprano-sax", "gain": "-5.4dB", "pan": 0.20, "patch": {"synth": {"layers": [{"type": "saxfamily", "saxfamily": {"kind": "soprano", "bell": 0.72, "reed": 0.64, "spread": 0.68, "air": 0.34, "bite": 0.64, "growl": 0.24}}], "amp": "a=16ms d=200ms s=0.88 r=200ms"}}, "score": t_soprano.text()},
            {"name": "atlas-alto-sax", "gain": "-5.4dB", "pan": -0.16, "patch": {"synth": {"layers": [{"type": "saxfamily", "saxfamily": {"kind": "alto", "bell": 0.72, "reed": 0.62, "spread": 0.68, "air": 0.36, "bite": 0.64, "growl": 0.28}}], "amp": "a=18ms d=200ms s=0.88 r=200ms"}}, "score": t_alto.text()},
            {"name": "sanctuary-tenor-sax", "gain": "-5.2dB", "pan": 0.12, "patch": {"synth": {"layers": [{"type": "saxfamily", "saxfamily": {"kind": "tenor", "bell": 0.74, "reed": 0.60, "spread": 0.68, "air": 0.44, "bite": 0.56, "growl": 0.24}}], "amp": "a=24ms d=220ms s=0.88 r=240ms"}}, "score": t_tenor.text()},
            {"name": "atlas-baritone-sax", "gain": "-4.6dB", "pan": -0.10, "patch": {"synth": {"layers": [{"type": "saxfamily", "saxfamily": {"kind": "baritone", "bell": 0.76, "reed": 0.62, "spread": 0.64, "air": 0.34, "bite": 0.68, "growl": 0.34}}], "amp": "a=14ms d=200ms s=0.86 r=180ms"}}, "score": t_bari.text()},
            {"name": "scherzo-basssax", "gain": "-4.2dB", "pan": 0.0, "patch": {"synth": {"layers": [{"type": "saxfamily", "saxfamily": {"kind": "basssax", "bell": 0.78, "reed": 0.58, "spread": 0.48, "air": 0.32, "bite": 0.64, "growl": 0.34}}], "amp": "a=16ms d=220ms s=0.88 r=200ms"}}, "score": t_basssax.text()},

            # --- 5. ARCHTOP x5 ---
            {"name": "atlas-gibsonl5", "gain": "-5.6dB", "pan": -0.22, "patch": {"synth": {"layers": [{"type": "archtop", "archtop": {"kind": "gibsonl5", "chamber": 0.74, "sustain": 0.76, "spread": 0.70, "glide": 0.32, "tone": 0.58, "pick": 0.52}}], "amp": "a=4ms d=220ms s=0.84 r=220ms"}}, "score": t_l5.text()},
            {"name": "atlas-whitefalcon", "gain": "-5.6dB", "pan": 0.22, "patch": {"synth": {"layers": [{"type": "archtop", "archtop": {"kind": "whitefalcon", "chamber": 0.72, "sustain": 0.78, "spread": 0.72, "glide": 0.46, "tone": 0.70, "pick": 0.62}}], "amp": "a=4ms d=220ms s=0.84 r=220ms"}}, "score": t_falcon.text()},
            {"name": "scherzo-tricone", "gain": "-5.6dB", "pan": -0.24, "patch": {"synth": {"layers": [{"type": "archtop", "archtop": {"kind": "tricone", "chamber": 0.76, "sustain": 0.78, "spread": 0.70, "glide": 0.48, "tone": 0.72, "pick": 0.66}}], "amp": "a=3ms d=220ms s=0.84 r=200ms"}}, "score": t_tricone.text()},
            {"name": "sanctuary-weissenborn", "gain": "-5.4dB", "pan": 0.18, "patch": {"synth": {"layers": [{"type": "archtop", "archtop": {"kind": "weissenborn", "chamber": 0.78, "sustain": 0.84, "spread": 0.72, "glide": 0.64, "tone": 0.60, "pick": 0.54}}], "amp": "a=10ms d=240ms s=0.86 r=260ms"}}, "score": t_weiss.text()},
            {"name": "scherzo-fryingpan", "gain": "-5.0dB", "pan": -0.14, "patch": {"synth": {"layers": [{"type": "archtop", "archtop": {"kind": "fryingpan", "chamber": 0.66, "sustain": 0.82, "spread": 0.70, "glide": 0.58, "tone": 0.72, "pick": 0.66}}], "amp": "a=4ms d=220ms s=0.86 r=220ms"}}, "score": t_fpan.text()},

            # --- 6. FOUNDATION ---
            {"name": "atlas-bass-svt", "gain": "-2.6dB", "pan": 0.0, "patch": {"extends": "bassamp-svt"}, "score": t_bass.text()},
            {"name": "atlas-kit-tr909", "gain": "-2.4dB", "pan": 0.0, "patch": {"extends": "drumbox-tr909"}, "score": t_kit.text()},
        ],
        "master": {
            "gain": "0.0dB",
            "fx": [
                "gain gain=-3.0dB",
                "filter kind=hp cutoff=28Hz",
                "filter kind=lowshelf cutoff=280Hz gain=5.4dB",
                "filter kind=peak cutoff=2600Hz q=0.65 gain=-3.6dB",
                "filter kind=highshelf cutoff=5400Hz gain=-5.4dB",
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
