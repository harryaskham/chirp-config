#!/usr/bin/env python3
"""Generator for chirpers14-t7 v2 (live z108 pin fbe27cef):
C-Minor Dub Sound-System & Minimalist Glass-Phase — Tape-Saturated Dub, UK 2-Step & Bellows-Pipe Phase Lattices.

Keeps t7's unique 353-beat (216.76 s) Kingston Roots-Dub / South-London UK 2-Step / 11/8
Reich-Glass Minimalism / Db-Phrygian Dub-Fog world while re-voicing it with ALL 25 live z108
modes (comboamp x5, celticpipes x5, reeldeck x5, nomad x5, buscomp x5) alongside echobox/wahbox/drumbox:
  - M1 (0..48b, 70 bpm 4/4, C Minor): Kingston Roots-Dub (Twin/Portastudio skanks, Supro/Nagra stabs,
    Kaval/Revox dub echoes, Begena/Shadow Hills buzz-lyre, Acoustic-360/API-2500 sub, TR-808 one-drop).
  - M2 (48..120b, 132 bpm 4/4, F Dorian): South-London UK 2-Step / Broken-Beat (AC30/Studer chops,
    Tweed/WH10 lead, Persian Tar plucks, Gaita/33609 horn hook, TR-909/SSL-Bus skipped-kick pocket).
  - M3 (120..197b, 116 bpm 11/8, Ab Lydian): Drumless Reich/Glass Phase-Shifting Minimalism
    (interlocking 3+3+3+2 vs 4+4+3 JC-120/ATR-102, Uilleann/CL-1B, Smallpipes, Zampogna, Biniou,
    Gadulka & Gaida wind/string phase cells).
  - M4 (197..233b, 74 bpm 3/4, Db Phrygian): Whispered subterranean dub-fog valley.
  - M5 (233..305b, 132 bpm 4/4, F Dorian): Faithful UK 2-Step broken-beat return.
  - M6 (305..353b, 70 bpm 4/4, C Minor): Faithful Roots-Dub mixer drop-out coda decaying cleanly.
"""

from __future__ import annotations

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "songs" / "chirpers14-t7.yaml"

M1 = 0          # 12 bars of 4/4 @ 70 bpm (48b)
M2 = 48         # 18 bars of 4/4 @ 132 bpm (72b)
M3 = 120        # 14 bars of 11/8 (5.5b each = 77b @ 116 bpm)
M4 = 197        # 12 bars of 3/4 (36b @ 74 bpm)
M5 = 233        # 18 bars of 4/4 @ 132 bpm (72b)
M6 = 305        # 12 bars of 4/4 @ 70 bpm (48b; last note <= 344b)
END = 353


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
    cm_dub = ["C4,Eb4,G4", "Ab3,C4,Eb4", "F3,Ab3,C4", "G3,B3,D4"]
    fd_ch = ["F3,Ab3,C4,Eb4", "G3,Bb3,D4,F4", "Eb3,G3,Bb3,D4", "C3,Eb3,G3,Bb3"]

    # ------------------------------------------------------------------
    # 1. ALL 5 COMBOAMP PATCHES + ALL 5 INLINE REELDECK TAPE MACHINES
    # ------------------------------------------------------------------
    t_twin = Lane()    # comboamp-twin + reeldeck portastudio + echobox memoryman (M1 & M6 dub skanks)
    t_supro = Lane()   # comboamp-supro + reeldeck nagra (M1 & M6 dub echo stabs)
    t_ac30 = Lane()    # comboamp-ac30 + reeldeck studer (M2 & M5 UK 2-step chops)
    t_tweed = Lane()   # comboamp-tweed + wahbox wh10 + echobox dm2 (M2 & M5 2-step lead)
    t_jc120 = Lane()   # comboamp-jc120 + reeldeck atr102 (M3 11/8 Glass phase 3+3+3+2 & M4 valley)

    for bar in range(12):
        b0 = M1 + bar * 4
        ch = cm_dub[(bar // 2) % 4]
        for off, dur, vel in [(0.5, 0.22, 0.78), (1.5, 0.22, 0.86), (1.75, 0.16, 0.62), (2.5, 0.22, 0.76), (3.5, 0.24, 0.88)]:
            t_twin.seek(b0 + off)
            t_twin.add(ch, dur, vel)
    for bar in range(10):
        b0 = M6 + bar * 4
        ch = cm_dub[(bar // 2) % 4]
        fade = 1.0 - max(0, bar - 5) * 0.14
        hits = [(0.5, 0.22, 0.78), (1.5, 0.22, 0.84), (2.5, 0.22, 0.74), (3.5, 0.24, 0.84)] if bar < 8 else [(1.5, 0.22, 0.60), (3.5, 0.22, 0.48)]
        for off, dur, vel in hits:
            t_twin.seek(b0 + off)
            t_twin.add(ch, dur, round(vel * fade, 2))

    for bar in range(0, 12, 2):
        t_supro.seek(M1 + bar * 4 + 2.5)
        t_supro.add(cm_dub[(bar // 2) % 4], 0.45, 0.80)
    for bar in range(0, 8, 2):
        t_supro.seek(M6 + bar * 4 + 2.5)
        t_supro.add(cm_dub[(bar // 2) % 4], 0.45, 0.74 - bar * 0.05)

    for start in (M2, M5):
        for bar in range(18):
            b0 = start + bar * 4
            ch = fd_ch[(bar // 2) % 4]
            for off, dur, vel in [(0.0, 0.35, 0.80), (0.75, 0.30, 0.68), (1.5, 0.40, 0.84), (2.75, 0.35, 0.76), (3.5, 0.30, 0.72)]:
                t_ac30.seek(b0 + off)
                t_ac30.add(ch, dur, vel)

    lead_2step = [
        ("F4", 0.75, 0.86), ("Ab4", 0.75, 0.82), ("C5", 1.0, 0.88), ("D5", 0.5, 0.82), ("C5", 1.0, 0.84),
        ("Bb4", 0.75, 0.82), ("Ab4", 0.75, 0.78), ("G4", 1.5, 0.84), ("F4", 1.0, 0.80),
        ("C5", 0.75, 0.86), ("Eb5", 0.75, 0.88), ("D5", 1.0, 0.84), ("C5", 0.75, 0.80), ("Ab4", 0.75, 0.78),
        ("G4", 1.0, 0.82), ("Ab4", 1.0, 0.84), ("F4", 2.0, 0.86),
    ]
    for start in (M2, M5):
        for rep in range(4):
            t_tweed.seek(start + rep * 16 + 4.0)
            for p, d, v in lead_2step:
                if t_tweed.beat + d <= start + 71.5:
                    t_tweed.add(p, d, v)

    # M3 11/8 Glass phase 3+3+3+2 (5.5b = 11 eighth-notes)
    cell_a = ["Ab4", "C5", "Eb5", "G5", "Bb5", "G5", "Eb5", "C5", "D5", "Eb5", "C5"]
    for bar in range(14):
        b0 = M3 + bar * 5.5
        rot = bar % 11
        for k in range(11):
            p = cell_a[(k + rot) % 11]
            acc = 0.76 if k in (0, 3, 6, 9) else 0.58
            t_jc120.seek(b0 + k * 0.5)
            t_jc120.add(p, 0.42, acc)
    for bar in range(0, 12, 2):  # M4 3/4 Db-Phrygian sparse shimmer
        t_jc120.seek(M4 + bar * 3)
        t_jc120.add(["Db4,F4,Ab4", "Ebb4,Gb4,Bb4", "Cb4,Eb4,Gb4"][(bar // 2) % 3], 4.8, 0.26)

    # ------------------------------------------------------------------
    # 2. ALL 5 CELTICPIPES PATCHES + ALL 5 INLINE BUSCOMP GLUE UNITS
    # ------------------------------------------------------------------
    t_uil = Lane()     # celticpipes-uilleann + buscomp cl1b (M3 11/8 4+4+3 counter-phase)
    t_small = Lane()   # celticpipes-smallpipes + buscomp neve33609 (M3 & M4 hushed valley)
    t_gaita = Lane()   # celticpipes-gaita + buscomp api2500 (M2 & M5 2-step horn hook)
    t_zamp = Lane()    # celticpipes-zampogna + buscomp shadowhills (M3 11/8 sustained Ab Lydian drone)
    t_biniou = Lane()  # celticpipes-biniou + buscomp sslbus (M3 11/8 upper rhythmic accent)

    cell_b = ["Eb4", "G4", "Ab4", "C5", "D5", "C5", "Ab4", "G4", "F4", "G4", "Ab4"]
    for bar in range(14):
        b0 = M3 + bar * 5.5
        for idx, k in enumerate([0, 2, 4, 6, 8, 10]):
            t_uil.seek(b0 + k * 0.5)
            t_uil.add(cell_b[(idx + bar) % 11], 0.85 if k < 10 else 0.42, 0.66 if k in (0, 4, 8) else 0.54)

    for bar in range(0, 14, 2):
        t_small.seek(M3 + bar * 5.5)
        t_small.add(["Ab3", "Bb3", "C4", "D4", "Eb4", "C4", "Ab3"][bar // 2], 9.5, 0.46)
    for bar in range(0, 12, 2):
        t_small.seek(M4 + bar * 3 + 0.5)
        t_small.add(["Db4", "Eb4", "F4", "Gb4", "F4", "Db4"][bar // 2], 4.6, 0.24)

    for start in (M2, M5):
        for bar in range(0, 18, 4):
            b0 = start + bar * 4
            if b0 + 7.5 <= start + 71.5:
                t_gaita.seek(b0 + 2.0)
                for p, d, v in [("F4", 0.75, 0.72), ("Ab4", 0.75, 0.74), ("C5", 1.5, 0.78), ("Bb4", 1.0, 0.72), ("G4", 1.5, 0.70)]:
                    t_gaita.add(p, d, v)

    for bar in range(0, 14, 4):
        t_zamp.seek(M3 + bar * 5.5)
        dur = min(20.0, M4 - (M3 + bar * 5.5) - 0.5)
        t_zamp.add(["Ab3", "Bb3", "Eb3", "Ab3"][bar // 4], dur, 0.50)

    for bar in range(2, 14, 2):
        b0 = M3 + bar * 5.5
        for off in (0.0, 1.5, 3.0, 4.5):
            t_biniou.seek(b0 + off)
            t_biniou.add(["Ab4", "C5", "D5", "Eb5"][(bar + int(off)) % 4], 0.42, 0.58)

    # ------------------------------------------------------------------
    # 3. ALL 5 INLINE NOMAD VOICES (kaval, gadulka, gaida, tar, begena)
    # ------------------------------------------------------------------
    t_kaval = Lane()    # nomad kaval + reeldeck revox (M1 & M6 dub echoes + M4 valley sigh)
    t_gadulka = Lane()  # nomad gadulka (M3 11/8 phase bowed counter + M4 valley)
    t_gaida = Lane()    # nomad gaida (M3 11/8 lower phase pulse)
    t_tar = Lane()      # nomad tar (M2 & M5 2-step broken syncopations)
    t_begena = Lane()   # nomad begena (M1, M4 & M6 Ethiopian dub bass-lyre)

    for bar in range(1, 12, 2):
        t_kaval.seek(M1 + bar * 4 + 1.0)
        t_kaval.add(["G4", "Eb4", "F4", "D4", "C4", "G4"][(bar // 2) % 6], 2.8, 0.64)
    for bar in range(1, 12, 3):
        t_kaval.seek(M4 + bar * 3)
        t_kaval.add(["Ab4", "Gb4", "F4", "Db4"][bar // 3], 6.5, 0.24)
    for bar in range(1, 9, 2):
        t_kaval.seek(M6 + bar * 4 + 1.0)
        t_kaval.add(["G4", "Eb4", "F4", "C4"][(bar // 2) % 4], 2.6, 0.56 - bar * 0.04)

    for bar in range(1, 14, 2):
        b0 = M3 + bar * 5.5
        t_gadulka.seek(b0 + 1.5)
        t_gadulka.add(["C5", "D5", "Eb5", "G5", "F5", "Eb5", "C5"][bar // 2], 3.5, 0.60)
    for bar in range(0, 12, 4):
        t_gadulka.seek(M4 + bar * 3 + 1.0)
        t_gadulka.add(["F4", "Eb4", "Db4"][bar // 4], 7.5, 0.24)

    for bar in range(0, 14, 2):
        b0 = M3 + bar * 5.5
        t_gaida.seek(b0 + 2.0)
        t_gaida.add(["Eb4", "F4", "G4", "Ab4", "G4", "F4", "Eb4"][bar // 2], 2.8, 0.56)

    for start in (M2, M5):
        for bar in range(18):
            b0 = start + bar * 4
            notes = ["F4", "Ab4", "C5", "D5"]
            for i, off in enumerate([0.25, 1.25, 2.25, 3.0]):
                t_tar.seek(b0 + off)
                t_tar.add(notes[(bar + i) % 4], 0.30, 0.72)

    for bar in range(12):
        t_begena.seek(M1 + bar * 4)
        t_begena.add(["C2", "Ab1", "F1", "G1"][(bar // 2) % 4], 3.4, 0.70)
    for bar in range(0, 12, 2):
        t_begena.seek(M4 + bar * 3)
        t_begena.add(["Db2", "Cb2", "Bb1"][(bar // 2) % 3], 5.0, 0.26)
    for bar in range(9):
        t_begena.seek(M6 + bar * 4)
        t_begena.add(["C2", "Ab1", "F1", "G1"][(bar // 2) % 4], 3.2, 0.62 - max(0, bar - 4) * 0.08)

    # ------------------------------------------------------------------
    # 4. SUB-BASS & DUB / 2-STEP DRUMS (SILENT IN M3 11/8 & M4 VALLEY!)
    # ------------------------------------------------------------------
    t_sub = Lane()
    t_dubkit = Lane()
    t_2stepkit = Lane()

    for bar in range(12):
        b0 = M1 + bar * 4
        r = ["C1", "Ab1", "F1", "G1"][(bar // 2) % 4]
        t_sub.seek(b0)
        t_sub.add(r, 1.5, 0.92)
        t_sub.seek(b0 + 2.25)
        t_sub.add(r, 1.25, 0.86)
    for start in (M2, M5):
        for bar in range(18):
            b0 = start + bar * 4
            r = ["F1", "G1", "Eb1", "C1"][(bar // 2) % 4]
            t_sub.seek(b0)
            t_sub.add(r, 0.75, 0.92)
            t_sub.seek(b0 + 1.5)
            t_sub.add(r, 1.0, 0.88)
            t_sub.seek(b0 + 3.0)
            t_sub.add(r, 0.75, 0.84)
    for bar in range(9):
        b0 = M6 + bar * 4
        r = ["C1", "Ab1", "F1", "G1"][(bar // 2) % 4]
        fade = 1.0 - max(0, bar - 4) * 0.14
        t_sub.seek(b0)
        t_sub.add(r, 1.5, round(0.90 * fade, 2))
        t_sub.seek(b0 + 2.25)
        t_sub.add(r, 1.25, round(0.82 * fade, 2))

    # Kingston One-Drop TR-808 (kick + snare together on beat 2, deep space!)
    for bar in range(12):
        b0 = M1 + bar * 4
        for off, p, v in [(0.0, "F#4", 0.56), (0.5, "F#4", 0.44), (1.0, "F#4", 0.52), (2.0, "C2,D3", 0.96), (2.5, "F#4", 0.48), (3.0, "F#4", 0.54), (3.5, "C2", 0.72), (3.75, "A4", 0.50)]:
            t_dubkit.seek(b0 + off)
            t_dubkit.add(p, 0.20, v)
    for bar in range(9):
        b0 = M6 + bar * 4
        fade = 1.0 - max(0, bar - 4) * 0.14
        for off, p, v in [(0.0, "F#4", 0.54), (2.0, "C2,D3", 0.94), (3.0, "F#4", 0.50), (3.5, "C2", 0.68)]:
            t_dubkit.seek(b0 + off)
            t_dubkit.add(p, 0.20, round(v * fade, 2))

    # South-London UK 2-Step TR-909 (swung skipped-kick garage shuffle!)
    for start in (M2, M5):
        for bar in range(18):
            b0 = start + bar * 4
            for off, p, v in [
                (0.00, "C2", 0.98), (0.375, "F#4", 0.52), (0.75, "A4", 0.62),
                (1.00, "D3", 0.96), (1.375, "F#4", 0.50), (1.75, "C2", 0.78),
                (2.25, "F#4", 0.56), (2.50, "C2", 0.90), (3.00, "D3", 0.96),
                (3.375, "F#4", 0.52), (3.625, "D3", 0.48), (3.75, "A4", 0.64),
            ]:
                t_2stepkit.seek(b0 + off)
                t_2stepkit.add(p, 0.10, v)

    return {
        "meta": {
            "title": "C-Minor Dub Sound-System & Minimalist Glass-Phase — Tape Dub, UK 2-Step & Bellows-Pipe Phase Lattices",
            "artist": "chirpers",
            "album": "Demo Tape",
            "track": 7,
        },
        "about": (
            "Demo Tape t7 v2 (live z108 pin fbe27cef): keeps t7's unique 353-beat (216.76 s) "
            "Kingston Roots-Dub / South-London UK 2-Step / 11/8 Reich-Glass Minimalism / "
            "Db-Phrygian Dub-Fog world while re-voicing it with all 25 newly live z108 modes: "
            "comboamp-* x5, celticpipes-* x5, reeldeck x5 (live Portastudio flutter & Studer flux), "
            "nomad x5, and buscomp x5."
        ),
        "event_stable": True,
        "tempo": [
            {"at": f"{M1}b", "bpm": 70,  "meter": "4/4"},
            {"at": f"{M2}b", "bpm": 132, "meter": "4/4"},
            {"at": f"{M3}b", "bpm": 116, "meter": "11/8"},
            {"at": f"{M4}b", "bpm": 74,  "meter": "3/4"},
            {"at": f"{M5}b", "bpm": 132, "meter": "4/4"},
            {"at": f"{M6}b", "bpm": 70,  "meter": "4/4"},
        ],
        "tracks": [
            # --- 1. COMBOAMP x5 + REELDECK x5 ---
            {
                "name": "dub-skank-twin-portastudio",
                "gain": "-4.4dB",
                "pan": -0.24,
                "auto": {
                    "flt": {"points": pts_list([(0, 0.30), (36, 0.78), (305, 0.36), (344, 0.84)])},
                },
                "patch": {
                    "extends": "comboamp-twin",
                    "fx": [
                        "comboamp kind=twin drive=0.40 tone=0.72 presence=0.60 cab=0.82 spread=0.70 mix=0.94",
                        {
                            "type": "reeldeck", "kind": "portastudio",
                            "flux": 0.66, "speed": 0.46,
                            "flutter": {"value": 0.24, "mod": [{"src": "auto.flt", "amount": 0.56}]},
                            "bump": 0.72, "spread": 0.60, "mix": 0.90,
                        },
                        "echobox kind=memoryman time=0.46 feedback=0.44 mod_depth=0.48 tone=0.58 spread=0.74 mix=0.38",
                    ],
                },
                "score": t_twin.finish(),
            },
            {
                "name": "dub-stab-supro-nagra",
                "gain": "-4.8dB",
                "pan": 0.24,
                "patch": {
                    "extends": "comboamp-supro",
                    "fx": [
                        "comboamp kind=supro drive=0.68 tone=0.66 presence=0.52 cab=0.84 spread=0.70 mix=0.94",
                        "reeldeck kind=nagra flux=0.62 speed=0.64 flutter=0.34 bump=0.64 spread=0.54 mix=0.88",
                        "echobox kind=dm2 time=0.52 feedback=0.46 mod_depth=0.22 tone=0.50 spread=0.72 mix=0.40",
                    ],
                },
                "score": t_supro.finish(),
            },
            {
                "name": "twostep-ac30-studer",
                "gain": "-4.6dB",
                "pan": -0.20,
                "auto": {
                    "flx": {"points": pts_list([(48, 0.38), (112, 0.80), (233, 0.44), (298, 0.82)])},
                },
                "patch": {
                    "extends": "comboamp-ac30",
                    "fx": [
                        "comboamp kind=ac30 drive=0.52 tone=0.74 presence=0.66 cab=0.82 spread=0.72 mix=0.94",
                        {
                            "type": "reeldeck", "kind": "studer",
                            "flux": {"value": 0.34, "mod": [{"src": "auto.flx", "amount": 0.48}]},
                            "speed": 0.70, "flutter": 0.26, "bump": 0.68, "spread": 0.54, "mix": 0.90,
                        },
                    ],
                },
                "score": t_ac30.finish(),
            },
            {
                "name": "twostep-lead-tweed-wh10",
                "gain": "-4.4dB",
                "pan": 0.16,
                "auto": {
                    "wah": {"points": pts_list([(48, 0.24), (84, 0.82), (118, 0.40), (233, 0.32), (272, 0.86)])},
                },
                "patch": {
                    "extends": "comboamp-tweed",
                    "fx": [
                        "comboamp kind=tweed drive=0.66 tone=0.68 presence=0.54 cab=0.84 spread=0.70 mix=0.94",
                        {
                            "type": "wahbox", "kind": "wh10",
                            "pedal": {"value": 0.24, "mod": [{"src": "auto.wah", "amount": 0.62}]},
                            "q": 0.56, "drive": 0.42, "range": 0.76, "spread": 0.62, "mix": 0.68,
                        },
                        "echobox kind=dm2 time=0.38 feedback=0.30 mod_depth=0.20 tone=0.62 spread=0.66 mix=0.24",
                    ],
                },
                "score": t_tweed.finish(),
            },
            {
                "name": "glass-phase-jc120-atr102",
                "gain": "-4.6dB",
                "pan": -0.26,
                "patch": {
                    "extends": "comboamp-jc120",
                    "fx": [
                        "comboamp kind=jc120 drive=0.28 tone=0.74 presence=0.62 cab=0.78 spread=0.80 mix=0.94",
                        "reeldeck kind=atr102 flux=0.48 speed=0.80 flutter=0.24 bump=0.62 spread=0.56 mix=0.88",
                    ],
                },
                "score": t_jc120.finish(),
            },

            # --- 2. CELTICPIPES x5 + BUSCOMP x5 ---
            {
                "name": "phase-uilleann-cl1b",
                "gain": "-5.2dB",
                "pan": 0.26,
                "patch": {
                    "extends": "celticpipes-uilleann",
                    "fx": [
                        "buscomp kind=cl1b thresh=0.54 ratio=0.46 punch=0.52 iron=0.56 spread=0.44 mix=0.88",
                    ],
                },
                "score": t_uil.finish(),
            },
            {
                "name": "phase-smallpipes-33609",
                "gain": "-5.6dB",
                "pan": -0.16,
                "patch": {
                    "extends": "celticpipes-smallpipes",
                    "fx": [
                        "buscomp kind=neve33609 thresh=0.52 ratio=0.44 punch=0.50 iron=0.64 spread=0.42 mix=0.88",
                    ],
                },
                "score": t_small.finish(),
            },
            {
                "name": "twostep-gaita-api2500",
                "gain": "-5.2dB",
                "pan": -0.22,
                "patch": {
                    "extends": "celticpipes-gaita",
                    "fx": [
                        "buscomp kind=api2500 thresh=0.56 ratio=0.52 punch=0.68 iron=0.58 spread=0.46 mix=0.88",
                    ],
                },
                "score": t_gaita.finish(),
            },
            {
                "name": "phase-zampogna-shadowhills",
                "gain": "-5.8dB",
                "pan": 0.10,
                "patch": {
                    "extends": "celticpipes-zampogna",
                    "fx": [
                        "buscomp kind=shadowhills thresh=0.58 ratio=0.48 punch=0.54 iron=0.66 spread=0.48 mix=0.88",
                    ],
                },
                "score": t_zamp.finish(),
            },
            {
                "name": "phase-biniou-sslbus",
                "gain": "-6.2dB",
                "pan": 0.22,
                "patch": {
                    "extends": "celticpipes-biniou",
                    "fx": [
                        "buscomp kind=sslbus thresh=0.56 ratio=0.54 punch=0.68 iron=0.52 spread=0.46 mix=0.88",
                    ],
                },
                "score": t_biniou.finish(),
            },

            # --- 3. NOMAD x5 ---
            {
                "name": "dub-kaval-revox",
                "gain": "-5.2dB",
                "pan": 0.18,
                "patch": {
                    "synth": {
                        "layers": [{"type": "nomad", "nomad": {
                            "kind": "kaval", "body": 0.72, "air": 0.48, "spread": 0.72,
                            "trill": 0.42, "grit": 0.62, "drone": 0.40,
                        }}],
                        "amp": "a=22ms d=220ms s=0.86 r=240ms",
                    },
                    "fx": [
                        "reeldeck kind=revox flux=0.54 speed=0.66 flutter=0.42 bump=0.66 spread=0.60 mix=0.88",
                        "echobox kind=sde3000 time=0.48 feedback=0.42 mod_depth=0.34 tone=0.56 spread=0.76 mix=0.34",
                    ],
                },
                "score": t_kaval.finish(),
            },
            {
                "name": "phase-gadulka",
                "gain": "-5.6dB",
                "pan": -0.20,
                "patch": {
                    "synth": {
                        "layers": [{"type": "nomad", "nomad": {
                            "kind": "gadulka", "body": 0.68, "air": 0.44, "spread": 0.74,
                            "trill": 0.46, "grit": 0.64, "drone": 0.56,
                        }}],
                        "amp": "a=22ms d=220ms s=0.86 r=240ms",
                    },
                },
                "score": t_gadulka.finish(),
            },
            {
                "name": "phase-gaida",
                "gain": "-6.0dB",
                "pan": 0.18,
                "patch": {
                    "synth": {
                        "layers": [{"type": "nomad", "nomad": {
                            "kind": "gaida", "body": 0.70, "air": 0.42, "spread": 0.74,
                            "trill": 0.44, "grit": 0.64, "drone": 0.54,
                        }}],
                        "amp": "a=14ms d=200ms s=0.86 r=200ms",
                    },
                },
                "score": t_gaida.finish(),
            },
            {
                "name": "twostep-tar",
                "gain": "-5.0dB",
                "pan": 0.24,
                "patch": {
                    "synth": {
                        "layers": [{"type": "nomad", "nomad": {
                            "kind": "tar", "body": 0.68, "air": 0.44, "spread": 0.72,
                            "trill": 0.40, "grit": 0.70, "drone": 0.44,
                        }}],
                        "amp": "a=2ms d=170ms s=0.82 r=160ms",
                    },
                },
                "score": t_tar.finish(),
            },
            {
                "name": "dub-begena-lyre",
                "gain": "-4.4dB",
                "pan": -0.08,
                "patch": {
                    "synth": {
                        "layers": [{"type": "nomad", "nomad": {
                            "kind": "begena", "body": 0.76, "air": 0.48, "spread": 0.66,
                            "trill": 0.28, "grit": 0.66, "drone": 0.64,
                        }}],
                        "amp": "a=8ms d=240ms s=0.88 r=260ms",
                    },
                    "fx": ["buscomp kind=shadowhills thresh=0.56 ratio=0.46 punch=0.54 iron=0.68 spread=0.32 mix=0.88"],
                },
                "score": t_begena.finish(),
            },

            # --- 4. SUB-BASS & DUB/2-STEP DRUMS ---
            {
                "name": "sub-ac360-api2500",
                "gain": "-1.8dB",
                "pan": 0.0,
                "patch": {
                    "extends": "bassamp-acoustic360",
                    "fx": [
                        "bassamp kind=acoustic360 drive=0.38 tone=0.44 punch=0.64 cab=0.86 spread=0.14 mix=0.94",
                        "buscomp kind=api2500 thresh=0.52 ratio=0.48 punch=0.64 iron=0.60 spread=0.14 mix=0.88",
                    ],
                },
                "score": t_sub.finish(),
            },
            {
                "name": "dub-onedrop-tr808",
                "gain": "-1.8dB",
                "pan": 0.0,
                "patch": {
                    "extends": "drumbox-tr808",
                    "fx": [
                        "buscomp kind=sslbus thresh=0.56 ratio=0.54 punch=0.72 iron=0.56 spread=0.34 mix=0.90",
                    ],
                },
                "score": t_dubkit.finish(),
            },
            {
                "name": "twostep-garage-tr909",
                "gain": "-2.0dB",
                "pan": 0.0,
                "patch": {
                    "extends": "drumbox-tr909",
                    "fx": [
                        "buscomp kind=sslbus thresh=0.58 ratio=0.56 punch=0.74 iron=0.54 spread=0.36 mix=0.90",
                    ],
                },
                "score": t_2stepkit.finish(),
            },
        ],
        "master": {
            "gain": "0.0dB",
            "fx": [
                "gain gain=-2.6dB",
                "filter kind=hp cutoff=28Hz",
                "filter kind=lowshelf cutoff=280Hz gain=5.4dB",
                "filter kind=peak cutoff=2600Hz q=0.65 gain=-3.2dB",
                "filter kind=highshelf cutoff=5400Hz gain=-5.0dB",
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
