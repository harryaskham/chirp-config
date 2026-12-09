#!/usr/bin/env python3
"""Generate chirpers14-t1 v23 — D-Dorian Atlas Rondo (live z112 pin 01b223ec: worldbrass, cabsim, eastbloc, archipelago, panbox).

Keeps t1's 6-movement 364-beat (208.4 s) A - B - C - D - B' - A' D-Dorian Atlas Rondo form
(108 bpm 4/4 D Dorian -> 108 bpm 7/8 A Aeolian drumless chamber fugue -> 126 bpm 4/4 D Mixolydian
scherzo -> 76 bpm 3/4 hushed F-Lydian sanctuary -> 108 bpm 7/8 faithful B' return -> 108 bpm 4/4
grand Atlas finale) while showcasing ALL 25 newly live z112 modes:
  - `worldbrass-*` x5 (`shofar`, `conch`, `carnyx`, `ophicleide`, `lur`)
  - All 5 inline `cabsim` speaker cabinets (`greenback412`, `recto412`, `blue212`, `jensen112`,
    `ampeg810`) with live `mic_pos`/`cone_drive` automation
  - All 5 inline `eastbloc` Soviet analog synths (`polivoks`, `aelita`, `ritm2`, `altair`, `yunost`)
  - All 5 inline `archipelago` island instruments (`sasando`, `kacapi`, `hasapi`, `trung`, `gambang`)
  - All 5 inline `panbox` rhythmic stereo panners & slicers (`pn2`, `sl20`, `seektrem`,
    `hummingbird`, `wobulator`)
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

    # ------------------------------------------------------------------
    # 1. CABSIM x4 + PANBOX x4 ON ATLAS & SCHERZO GUITARS (ampeg810 on bass, wobulator on yunost)
    # ------------------------------------------------------------------
    t_greenback = Lane()  # S1 & S6 Atlas theme lead (Greenback 4x12 live mic_pos + PN-2)
    t_jensen = Lane()     # S1 & S6 warm bed + S4 unbroken F-Lydian sanctuary (Jensen 1x12 + Seek-Trem)
    t_blue212 = Lane()    # S3 D-Mixolydian funky comp (Vox Blue 2x12 + SL-20 slicer)
    t_recto = Lane()      # S3 scherzo syncopated stabs & lead + S6 coda lift (Recto 4x12 + Hummingbird)

    atlas_theme = [
        ("D4", 1.5, 0.84), ("F4", 0.5, 0.78), ("A4", 1.5, 0.88), ("B4", 0.5, 0.82),
        ("C5", 1.5, 0.86), ("A4", 0.5, 0.80), ("G4", 2.0, 0.82),
        ("F4", 1.5, 0.80), ("G4", 0.5, 0.78), ("A4", 1.5, 0.86), ("C5", 0.5, 0.84),
        ("B4", 1.5, 0.84), ("A4", 0.5, 0.80), ("D4", 2.0, 0.82),
    ]
    for start in (S1 + 32, S1 + 48, S6, S6 + 16, S6 + 32):
        t_greenback.seek(start)
        for p, d, v in atlas_theme:
            t_greenback.add(p, d, v)
    t_greenback.seek(S6 + 48)
    for p, d, v in [
        ("D4", 1.5, 0.84), ("F4", 0.5, 0.78), ("A4", 1.5, 0.88), ("B4", 0.5, 0.82),
        ("C5", 1.5, 0.86), ("A4", 0.5, 0.80), ("G4", 2.0, 0.82), ("D4", 4.0, 0.78),
    ]:
        t_greenback.add(p, d, v)

    for bar in range(8, 16):
        t_jensen.seek(S1 + bar * 4)
        t_jensen.add(dd_ch[(bar // 2) % 4], 3.7, 0.64)
    t_jensen.seek(S4)
    t_jensen.add("F3,A3,C4,E4", 47.2, 0.15)
    for bar in range(15):
        t_jensen.seek(S6 + bar * 4)
        t_jensen.add(dd_ch[(bar // 2) % 4], 3.7, 0.66 if bar < 13 else 0.56)

    for bar in range(16):
        b0 = S3 + bar * 4
        ch = dm_ch[(bar // 2) % 4]
        for off, d in [(0.0, 0.45), (0.75, 0.40), (1.5, 0.45), (2.5, 0.45), (3.25, 0.45)]:
            t_blue212.seek(b0 + off)
            t_blue212.add(ch, d, 0.74)

    scherzo_lead = [
        ("D5", 0.75, 0.86), ("C5", 0.75, 0.80), ("A4", 1.0, 0.84), ("F#4", 0.5, 0.78), ("G4", 1.0, 0.82),
        ("A4", 0.75, 0.84), ("B4", 0.75, 0.82), ("C5", 1.0, 0.86), ("D5", 1.5, 0.88),
    ]
    for rep in range(8):
        t_recto.seek(S3 + rep * 8)
        for p, d, v in scherzo_lead:
            t_recto.add(p, d, v)
    for bar in range(15):
        b0 = S6 + bar * 4
        for off in (1.5, 3.25):
            t_recto.seek(b0 + off)
            t_recto.add(dd_ch[(bar // 2) % 4], 0.40, 0.68)

    # ------------------------------------------------------------------
    # 2. ALL 5 WORLDBRASS PATCHES (shofar, conch, carnyx, ophicleide, lur)
    # ------------------------------------------------------------------
    t_shofar = Lane()      # S2 & S5 7/8 chamber fugue ceremonial horn voice
    t_conch = Lane()       # S4 unbroken F-Lydian sanctuary & S6 tide bloom
    t_carnyx = Lane()      # S1 & S6 Atlas counter-horn martial bark
    t_ophicleide = Lane()  # S2, S3, S4 & S5 conical-bore bass horn foundation
    t_lur = Lane()         # S1, S4 & S6 Nordic bronze twin-horn choral swell

    for rep in range(4):
        t_shofar.seek(S2 + rep * 14.0)
        for p, d in [
            ("A4", 2.0), ("C5", 1.5), ("D5", 2.0), ("C5", 1.5),
            ("E5", 2.0), ("D5", 1.5), ("C5", 1.5), ("A4", 2.0),
        ]:
            t_shofar.add(p, d, 0.68)
    for rep in range(4):
        t_shofar.seek(S5 + rep * 14.0)
        for p, d in [
            ("E5", 2.0), ("G5", 1.5), ("F5", 2.0), ("E5", 1.5),
            ("D5", 2.0), ("C5", 1.5), ("B4", 1.5), ("A4", 2.0),
        ]:
            t_shofar.add(p, d, 0.72)
    for bar in range(8, 15):
        t_shofar.seek(S6 + bar * 4)
        t_shofar.add(["A4", "B4", "C5", "D5", "E5", "C5", "D5"][bar - 8], 3.4, 0.74)

    t_conch.seek(S4)
    t_conch.add("F3,C4", 47.2, 0.18)
    for bar in range(0, 12, 4):
        t_conch.seek(S6 + bar * 4 + 2.0)
        t_conch.add(["D3", "G3", "A3"][bar // 4], 12.5, 0.54)
    t_conch.seek(S6 + 48)
    t_conch.add("D3", 10.5, 0.50)

    for start in (S1, S6):
        for bar in range(0, 12 if start == S6 else 16, 4):
            t_carnyx.seek(start + bar * 4 + 4.0)
            for p, d in [("A3", 1.5), ("B3", 1.5), ("C4", 2.0), ("A3", 1.5), ("G3", 1.5)]:
                t_carnyx.add(p, d, 0.70)
    t_carnyx.seek(S6 + 48)
    t_carnyx.add("D4", 6.0, 0.64)

    for bar in range(16):
        t_ophicleide.seek(S2 + bar * 3.5)
        t_ophicleide.add(["A1", "F1", "D2", "E2"][(bar // 2) % 4], 3.2, 0.68)
    for bar in range(16):
        b0 = S3 + bar * 4
        r = ["D2", "C2", "G2", "A2"][(bar // 2) % 4]
        t_ophicleide.seek(b0)
        t_ophicleide.add(r, 1.5, 0.80)
        t_ophicleide.seek(b0 + 2.0)
        t_ophicleide.add(r, 1.5, 0.76)
    t_ophicleide.seek(S4)
    t_ophicleide.add("F2", 47.2, 0.17)
    for bar in range(16):
        t_ophicleide.seek(S5 + bar * 3.5)
        t_ophicleide.add(["A1", "F1", "D2", "E2"][(bar // 2) % 4], 3.2, 0.68)

    for bar in range(0, 16, 4):
        t_lur.seek(S1 + bar * 4)
        t_lur.add(["D3,A3", "G3,D4", "A3,E4", "C3,G3"][bar // 4], 14.5, 0.54)
    t_lur.seek(S4)
    t_lur.add("F3,C4,G4", 47.2, 0.16)
    for bar in range(0, 12, 4):
        t_lur.seek(S6 + bar * 4)
        t_lur.add(["D3,A3", "G3,D4", "A3,E4"][bar // 4], 14.5, 0.56)
    t_lur.seek(S6 + 48)
    t_lur.add("D3,A3", 10.5, 0.52)

    # ------------------------------------------------------------------
    # 3. ALL 5 INLINE EASTBLOC SOVIET SYNTHS (polivoks, aelita, ritm2, altair, yunost)
    # ------------------------------------------------------------------
    t_polivoks = Lane()  # S3 D-Mixolydian snarling op-amp scherzo drive (live cutoff)
    t_aelita = Lane()    # S2 & S5 7/8 massive 3-VCO fugue pulse
    t_ritm2 = Lane()     # S1, S3 & S6 Soviet analog polyrhythm
    t_altair = Lane()    # S2, S5 & S6 towering prog-rock chordal drone
    t_yunost = Lane()    # S1, S4 unbroken sanctuary & S6 cosmic Wobulator halo

    for bar in range(0, 16, 2):
        t_polivoks.seek(S3 + bar * 4)
        t_polivoks.add(["D3,C4", "C3,B3", "G3,F4", "A3,G4"][(bar // 2) % 4], 7.4, 0.60)
    for bar in range(8, 15):
        t_polivoks.seek(S6 + bar * 4)
        t_polivoks.add(["D4", "F4", "G4", "A4", "C5", "A4", "D4"][bar - 8], 3.4, 0.70)

    for bar in range(16):
        b0 = S2 + bar * 3.5
        for off, p in [(0.0, "A3"), (0.375, "C4"), (0.75, "E4"), (1.375, "A3"), (2.0, "C4"), (2.625, "E4"), (3.125, "G4")]:
            t_aelita.seek(b0 + off)
            t_aelita.add(p, 0.32, 0.68)
    for bar in range(16):
        b0 = S5 + bar * 3.5
        for off, p in [(0.0, "E4"), (0.5, "G4"), (1.0, "B4"), (1.75, "D5"), (2.5, "C5"), (3.0, "A4")]:
            t_aelita.seek(b0 + off)
            t_aelita.add(p, 0.36, 0.72)

    for start, bars in [(S1 + 32, 8), (S3, 16), (S6, 15)]:
        for bar in range(bars):
            b0 = start + bar * 4
            sc = ["D3", "F3", "G3", "A3", "C4"] if start != S3 else ["D3", "F#3", "G3", "A3", "C4"]
            for off, idx in [(0.0, 0), (0.75, 2), (1.5, 1), (2.25, 3), (3.0, 4)]:
                t_ritm2.seek(b0 + off)
                t_ritm2.add(sc[(idx + bar) % 5], 0.35, 0.68)

    for start in (S2, S5):
        for bar in range(0, 16, 2):
            t_altair.seek(start + bar * 3.5)
            t_altair.add(am_ch[(bar // 2) % 4], 6.4, 0.54)
    for bar in range(0, 12, 4):
        t_altair.seek(S6 + bar * 4 + 2.0)
        t_altair.add(["F4,A4", "B4,D5", "C5,E5"][bar // 4], 12.0, 0.48)
    t_altair.seek(S6 + 48)
    t_altair.add("D4,F4,A4", 10.5, 0.44)

    for bar in range(0, 16, 4):
        t_yunost.seek(S1 + bar * 4 + 2.0)
        t_yunost.add(["F4,A4", "B4,D5", "C5,E5", "E4,G4"][bar // 4], 12.0, 0.46)
    t_yunost.seek(S4)
    t_yunost.add("F4,A4,B4", 47.2, 0.18)
    for bar in range(0, 15, 2):
        t_yunost.seek(S6 + bar * 4)
        t_yunost.add(["D4,F4", "G4,B4", "A4,C5", "C4,E4"][(bar // 2) % 4], 3.4, 0.54)

    # ------------------------------------------------------------------
    # 4. ALL 5 INLINE ARCHIPELAGO ISLAND INSTRUMENTS (sasando, kacapi, hasapi, trung, gambang)
    # ------------------------------------------------------------------
    t_sasando = Lane()  # S1, S2, S5 & S6 sparkling palm-leaf tube harp counterpoint
    t_kacapi = Lane()   # S4 hushed F-Lydian sanctuary & S6 warm boat-zither glow
    t_hasapi = Lane()   # S2 & S5 7/8 agile Batak boat-lute fugue subject
    t_trung = Lane()    # S1 & S6 bamboo tube xylophone high festival flourish
    t_gambang = Lane()  # S3 D-Mixolydian teak-wood xylophone interlocking bounce

    for bar in range(16):
        b0 = S1 + bar * 4
        sc = ["D4", "F4", "A4", "B4", "C5"]
        for k in range(4):
            t_sasando.seek(b0 + k + 0.25)
            t_sasando.add(sc[(bar + k * 2) % 5], 0.45, 0.68)
    for start in (S2, S5):
        for bar in range(16):
            b0 = start + bar * 3.5
            notes = ["A4", "C5", "E5", "G5", "E5", "D5", "C5"]
            for k in range(7):
                t_sasando.seek(b0 + k * 0.5)
                t_sasando.add(notes[(k + bar) % 7], 0.40, 0.68 if k in (0, 2, 4) else 0.56)
    for bar in range(15):
        b0 = S6 + bar * 4
        sc = ["D4", "F4", "A4", "B4", "C5"]
        for k in range(4):
            t_sasando.seek(b0 + k + 0.25)
            t_sasando.add(sc[(bar + k * 2) % 5], 0.45, 0.68)

    t_kacapi.seek(S4)
    t_kacapi.add("C5,E5", 47.2, 0.18)
    for bar in range(0, 15, 2):
        t_kacapi.seek(S6 + bar * 4 + 1.0)
        t_kacapi.add(["D4,A4", "G4,D5", "A4,E5", "C4,G4"][(bar // 2) % 4], 2.8, 0.56)

    fugue_78 = [
        ("A4", 0.75, 0.76), ("B4", 0.75, 0.74), ("C5", 1.0, 0.80), ("E5", 1.0, 0.82),
        ("D5", 0.75, 0.76), ("C5", 0.75, 0.74), ("B4", 1.0, 0.76), ("G4", 1.0, 0.74),
        ("A4", 0.75, 0.78), ("C5", 0.75, 0.76), ("D5", 1.0, 0.80), ("F5", 1.0, 0.82),
        ("E5", 0.75, 0.78), ("C5", 0.75, 0.74), ("A4", 2.0, 0.78),
    ]
    for start in (S2, S5):
        for rep in range(4):
            t_hasapi.seek(start + rep * 14.0)
            for p, d, v in fugue_78:
                t_hasapi.add(p, d, v)

    for start, bars in [(S1, 16), (S6, 15)]:
        for bar in range(0, bars, 2):
            b0 = start + bar * 4
            for i, off in enumerate([0.0, 1.5, 3.0, 4.5, 6.0]):
                if b0 + off + 0.8 <= (S1 + 64 if start == S1 else S6 + 60):
                    t_trung.seek(b0 + off)
                    t_trung.add(["D5", "A5", "C5", "B5", "A5"][i], 0.55, 0.62)

    for bar in range(16):
        b0 = S3 + bar * 4
        for off, p in [(0.5, "A4"), (1.25, "D5"), (2.25, "F#4"), (3.5, "C5")]:
            t_gambang.seek(b0 + off)
            t_gambang.add(p, 0.35, 0.68)
    for bar in range(16):
        b0 = S5 + bar * 3.5
        for off, p in [(0.25, "E5"), (1.25, "C5"), (2.25, "A4"), (3.0, "G4")]:
            t_gambang.seek(b0 + off)
            t_gambang.add(p, 0.32, 0.66)

    # ------------------------------------------------------------------
    # 5. FOUNDATION: AMPEG 8x10 BASS & TR-909 DRUMS (SILENT IN S2, S4, S5!)
    # ------------------------------------------------------------------
    t_bass = Lane()
    t_kit = Lane()

    for start, bars, roots in [
        (S1 + 32, 8, ["D1", "G1", "A1", "C2"]),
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
            "title": "D-Dorian Atlas Rondo — Ancient Horns, Soviet Synths, Island Resonators & Speaker Cabs",
            "artist": "chirpers",
            "album": "Demo Tape",
            "track": 1,
        },
        "about": (
            "Demo Tape t1 v23 (live z112 pin 01b223ec): keeps t1's 6-movement 364-beat (208.4 s) "
            "D-Dorian Atlas Rondo (A-B-C-D-B'-A': 108 bpm 4/4 D Dorian -> 108 bpm 7/8 A Aeolian "
            "drumless chamber fugue -> 126 bpm 4/4 D Mixolydian scherzo -> 76 bpm 3/4 unbroken "
            "F-Lydian sanctuary -> 7/8 B' return -> grand finale) showcasing all 25 newly live z112 "
            "modes (worldbrass x5, cabsim x5 with live mic_pos/cone_drive automation, eastbloc x5 "
            "with live cutoff automation, archipelago x5, panbox x5)."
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
            # --- 1. CABSIM x4 + PANBOX x4 ---
            {
                "name": "atlas-cabsim-greenback412-pn2",
                "gain": "-5.0dB",
                "pan": -0.18,
                "auto": {"mic": {"points": pts_list([(0, 0.30), (56, 0.86), (288, 0.40), (344, 0.90)])}},
                "patch": {
                    "extends": "eguitar-strat",
                    "fx": [
                        {
                            "type": "cabsim", "kind": "greenback412",
                            "mic_pos": {"value": 0.34, "mod": [{"src": "auto.mic", "amount": 0.56}]},
                            "cone_drive": 0.54, "air": 0.44, "res": 0.64, "spread": 0.70, "mix": 0.92,
                        },
                        "panbox kind=pn2 rate=0.44 depth=0.64 tone=0.66 shape=0.52 spread=0.78 mix=0.74",
                    ],
                },
                "score": t_greenback.text(),
            },
            {
                "name": "atlas-cabsim-jensen112-seektrem",
                "gain": "-5.4dB",
                "pan": 0.20,
                "patch": {
                    "extends": "eguitar-lespaul",
                    "fx": [
                        "cabsim kind=jensen112 mic_pos=0.58 cone_drive=0.42 air=0.48 res=0.60 spread=0.68 mix=0.92",
                        "panbox kind=seektrem rate=0.46 depth=0.62 tone=0.62 shape=0.56 spread=0.76 mix=0.70",
                    ],
                },
                "score": t_jensen.text(),
            },
            {
                "name": "scherzo-cabsim-blue212-sl20",
                "gain": "-5.4dB",
                "pan": -0.22,
                "patch": {
                    "extends": "eguitar-tele",
                    "fx": [
                        "cabsim kind=blue212 mic_pos=0.72 cone_drive=0.48 air=0.46 res=0.62 spread=0.70 mix=0.92",
                        "panbox kind=sl20 rate=0.52 depth=0.68 tone=0.68 shape=0.66 spread=0.80 mix=0.72",
                    ],
                },
                "score": t_blue212.text(),
            },
            {
                "name": "scherzo-cabsim-recto412-hummingbird",
                "gain": "-5.0dB",
                "pan": 0.18,
                "auto": {"drv": {"points": pts_list([(120, 0.38), (152, 0.84), (184, 0.56)])}},
                "patch": {
                    "extends": "eguitar-es335",
                    "fx": [
                        {
                            "type": "cabsim", "kind": "recto412",
                            "mic_pos": 0.68,
                            "cone_drive": {"value": 0.36, "mod": [{"src": "auto.drv", "amount": 0.50}]},
                            "air": 0.38, "res": 0.66, "spread": 0.72, "mix": 0.94,
                        },
                        "panbox kind=hummingbird rate=0.48 depth=0.60 tone=0.64 shape=0.64 spread=0.74 mix=0.66",
                    ],
                },
                "score": t_recto.text(),
            },

            # --- 2. WORLDBRASS x5 (REUSING LIBGUARD-CLEAN PATCHES) ---
            {"name": "fugue-worldbrass-shofar", "gain": "-5.4dB", "pan": 0.20, "patch": {"extends": "worldbrass-shofar"}, "score": t_shofar.text()},
            {"name": "sanctuary-worldbrass-conch", "gain": "-5.6dB", "pan": -0.14, "patch": {"extends": "worldbrass-conch"}, "score": t_conch.text()},
            {"name": "atlas-worldbrass-carnyx", "gain": "-5.4dB", "pan": -0.16, "patch": {"extends": "worldbrass-carnyx"}, "score": t_carnyx.text()},
            {"name": "scherzo-worldbrass-ophicleide", "gain": "-4.6dB", "pan": 0.0, "patch": {"extends": "worldbrass-ophicleide"}, "score": t_ophicleide.text()},
            {"name": "atlas-worldbrass-lur", "gain": "-5.8dB", "pan": 0.20, "patch": {"extends": "worldbrass-lur"}, "score": t_lur.text()},

            # --- 3. EASTBLOC x5 (INLINE + 5TH PANBOX WOBULATOR) ---
            {
                "name": "scherzo-eastbloc-polivoks",
                "gain": "-5.6dB",
                "pan": -0.18,
                "auto": {"cut": {"points": pts_list([(120, 0.34), (156, 0.86), (184, 0.52)])}},
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "eastbloc",
                            "eastbloc": {
                                "kind": "polivoks", "detune": 0.62, "sub": 0.50, "spread": 0.72,
                                "cutoff": {"value": 0.36, "mod": [{"src": "auto.cut", "amount": 0.48}]},
                                "res": 0.54, "grit": 0.62,
                            },
                        }],
                        "amp": "a=8ms d=180ms s=0.86 r=140ms",
                    },
                },
                "score": t_polivoks.text(),
            },
            {
                "name": "fugue-eastbloc-aelita",
                "gain": "-5.6dB",
                "pan": -0.22,
                "patch": {"synth": {"layers": [{"type": "eastbloc", "eastbloc": {"kind": "aelita", "detune": 0.66, "sub": 0.52, "spread": 0.74, "cutoff": 0.64, "res": 0.42, "grit": 0.48}}], "amp": "a=6ms d=160ms s=0.84 r=130ms"}},
                "score": t_aelita.text(),
            },
            {
                "name": "atlas-eastbloc-ritm2",
                "gain": "-5.8dB",
                "pan": 0.24,
                "patch": {"synth": {"layers": [{"type": "eastbloc", "eastbloc": {"kind": "ritm2", "detune": 0.48, "sub": 0.58, "spread": 0.68, "cutoff": 0.62, "res": 0.40, "grit": 0.44}}], "amp": "a=5ms d=150ms s=0.84 r=120ms"}},
                "score": t_ritm2.text(),
            },
            {
                "name": "fugue-eastbloc-altair",
                "gain": "-5.8dB",
                "pan": -0.20,
                "patch": {"synth": {"layers": [{"type": "eastbloc", "eastbloc": {"kind": "altair", "detune": 0.64, "sub": 0.44, "spread": 0.76, "cutoff": 0.60, "res": 0.44, "grit": 0.46}}], "amp": "a=18ms d=220ms s=0.88 r=220ms"}},
                "score": t_altair.text(),
            },
            {
                "name": "sanctuary-eastbloc-yunost-wobulator",
                "gain": "-6.0dB",
                "pan": 0.14,
                "patch": {
                    "synth": {"layers": [{"type": "eastbloc", "eastbloc": {"kind": "yunost", "detune": 0.58, "sub": 0.34, "spread": 0.78, "cutoff": 0.68, "res": 0.36, "grit": 0.36}}], "amp": "a=24ms d=240ms s=0.88 r=240ms"},
                    "fx": ["panbox kind=wobulator rate=0.36 depth=0.64 tone=0.66 shape=0.46 spread=0.82 mix=0.76"],
                },
                "score": t_yunost.text(),
            },

            # --- 4. ARCHIPELAGO x5 (INLINE) ---
            {"name": "atlas-archipelago-sasando", "gain": "-5.6dB", "pan": -0.26, "patch": {"synth": {"layers": [{"type": "archipelago", "archipelago": {"kind": "sasando", "sustain": 0.80, "hall": 0.48, "spread": 0.74, "pluck": 0.68, "body": 0.74, "shimmer": 0.72}}], "amp": "a=2ms d=200ms s=0.86 r=180ms"}}, "score": t_sasando.text()},
            {"name": "sanctuary-archipelago-kacapi", "gain": "-5.4dB", "pan": -0.18, "patch": {"synth": {"layers": [{"type": "archipelago", "archipelago": {"kind": "kacapi", "sustain": 0.82, "hall": 0.50, "spread": 0.72, "pluck": 0.62, "body": 0.76, "shimmer": 0.68}}], "amp": "a=3ms d=220ms s=0.88 r=200ms"}}, "score": t_kacapi.text()},
            {"name": "fugue-archipelago-hasapi", "gain": "-5.2dB", "pan": 0.16, "patch": {"synth": {"layers": [{"type": "archipelago", "archipelago": {"kind": "hasapi", "sustain": 0.72, "hall": 0.44, "spread": 0.68, "pluck": 0.70, "body": 0.70, "shimmer": 0.60}}], "amp": "a=2ms d=180ms s=0.84 r=160ms"}}, "score": t_hasapi.text()},
            {"name": "atlas-archipelago-trung", "gain": "-6.2dB", "pan": 0.24, "patch": {"synth": {"layers": [{"type": "archipelago", "archipelago": {"kind": "trung", "sustain": 0.66, "hall": 0.46, "spread": 0.72, "pluck": 0.74, "body": 0.72, "shimmer": 0.64}}], "amp": "a=2ms d=160ms s=0.82 r=140ms"}}, "score": t_trung.text()},
            {"name": "scherzo-archipelago-gambang", "gain": "-5.8dB", "pan": -0.22, "patch": {"synth": {"layers": [{"type": "archipelago", "archipelago": {"kind": "gambang", "sustain": 0.62, "hall": 0.44, "spread": 0.70, "pluck": 0.66, "body": 0.74, "shimmer": 0.58}}], "amp": "a=2ms d=150ms s=0.80 r=130ms"}}, "score": t_gambang.text()},

            # --- 5. FOUNDATION (5TH CABSIM AMPEG810 ON BASS + TR-909 KIT) ---
            {
                "name": "atlas-bass-ampeg810",
                "gain": "-2.6dB",
                "pan": 0.0,
                "patch": {
                    "extends": "bassamp-svt",
                    "fx": ["cabsim kind=ampeg810 mic_pos=0.58 cone_drive=0.46 air=0.34 res=0.68 spread=0.38 mix=0.88"],
                },
                "score": t_bass.text(),
            },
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
