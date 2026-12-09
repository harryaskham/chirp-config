#!/usr/bin/env python3
"""Generate chirpers14-t3 v14 — F# Lydian Canopy (live z108 pin fbe27cef: comboamp, celticpipes, reeldeck, nomad, buscomp).

Keeps chirpers14-t3's 440-beat (224.0 s) F# Lydian Canopy 2:4:3 metric-modulation form
(80 bpm 5/4 -> 160 bpm 4/4 DnB with 12-bar halftime bridge -> 120 bpm 7/8 A Lydian ->
hushed 5/4 valley -> 160 bpm 4/4 faithful return -> transfigured 5/4 coda) while showcasing
ALL 25 newly live z108 modes:
  - 5 new libguard-clean `comboamp-*` patches (twin, ac30, tweed, jc120, supro) paired with
    all 5 inline `reeldeck` magnetic tape decks (atr102, studer, nagra, revox, portastudio)
  - 5 new libguard-clean `celticpipes-*` patches (uilleann, smallpipes, gaita, zampogna, biniou)
    paired with all 5 inline `buscomp` stereo glue compressors (cl1b, neve33609, api2500, shadowhills, sslbus)
  - All 5 inline `nomad` folk instruments (kaval, gadulka, gaida, tar, begena)
"""

from __future__ import annotations

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "songs" / "chirpers14-t3.yaml"

B_S1 = 0
B_S2 = 60       # 12 bars of 5/4 @ 80 bpm
B_S3 = 220      # 40 bars of 4/4 @ 160 bpm (halftime bridge 132..180b)
B_S4 = 332      # 32 bars of 7/8 (3.5b each = 112b @ 120 bpm)
B_S5 = 362      # 6 bars of 5/4 @ 80 bpm (hushed folk valley)
B_S6 = 410      # 12 bars of 4/4 @ 160 bpm (faithful S2 return)
B_END = 440     # 6 bars of 5/4 @ 80 bpm (coda; last note <= 430b)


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

    def finish(self, end: float = B_END) -> str:
        self.seek(end)
        return " ".join(self.toks)


def build_song() -> dict:
    lyd_ch = ["F#3,A#3,C#4,E#4", "G#3,B#3,D#4,F#4", "D#3,F#3,A#3,C#4", "C#3,E#3,G#3,B#3"]
    alyd_ch = ["A3,C#4,E4,G#4", "B3,D#4,F#4,A4", "F#3,A3,C#4,E4", "E3,G#3,B3,D#4"]

    # ------------------------------------------------------------------
    # 1. ALL 5 NEW COMBOAMP PATCHES + ALL 5 INLINE REELDECK TAPE DECKS
    # ------------------------------------------------------------------
    t_twin = Lane()    # comboamp-twin + reeldeck atr102 (S1 5/4 canopy, S4 valley, S6 coda)
    t_ac30 = Lane()    # comboamp-ac30 + reeldeck studer (S2 DnB chords & S5 faithful return)
    t_tweed = Lane()   # comboamp-tweed + reeldeck nagra (S2 DnB lead hook & S5 return)
    t_jc120 = Lane()   # comboamp-jc120 + reeldeck revox (S1 5/4 & S3 7/8 stereo BBD arps)
    t_supro = Lane()   # comboamp-supro + reeldeck portastudio (S2 halftime & S3 7/8 crunch)

    for bar in range(12):
        b0 = B_S1 + bar * 5
        t_twin.seek(b0)
        t_twin.add(lyd_ch[bar % 4], 3.0, 0.72 if bar < 6 else 0.78)
        t_twin.seek(b0 + 3.25)
        t_twin.add(lyd_ch[bar % 4], 1.5, 0.58)
    for bar in range(6):
        t_twin.seek(B_S4 + bar * 5)
        t_twin.add(lyd_ch[bar % 4], 4.2, 0.28)
    for bar in range(4):
        t_twin.seek(B_S6 + bar * 5)
        t_twin.add(lyd_ch[bar % 4] if bar < 3 else "F#3,A#3,C#4,E#4", 4.0 if bar < 3 else 3.2, 0.50 - bar * 0.08)

    for bar in range(40):
        b0 = B_S2 + bar * 4
        ch = lyd_ch[(bar // 2) % 4]
        t_ac30.seek(b0)
        if 18 <= bar < 30:
            t_ac30.add(ch, 3.6, 0.62)
        else:
            t_ac30.add(ch, 1.5, 0.78)
            t_ac30.seek(b0 + 2.25)
            t_ac30.add(ch, 1.25, 0.70)
    for bar in range(12):
        b0 = B_S5 + bar * 4
        ch = lyd_ch[(bar // 2) % 4]
        t_ac30.seek(b0)
        t_ac30.add(ch, 1.5, 0.80)
        t_ac30.seek(b0 + 2.25)
        t_ac30.add(ch, 1.25, 0.72)

    dnb_lead = [
        ("C#5", 1.25, 0.86), ("D#5", 0.75, 0.80), ("F#5", 1.50, 0.88), ("E#5", 0.50, 0.78),
        ("C#5", 1.25, 0.84), ("B#4", 0.75, 0.78), ("A#4", 2.00, 0.82),
        ("G#4", 1.25, 0.84), ("A#4", 0.75, 0.78), ("C#5", 1.50, 0.88), ("D#5", 0.50, 0.82),
        ("C#5", 1.25, 0.86), ("A#4", 0.75, 0.80), ("F#4", 2.00, 0.84),
    ]
    for rep in range(4):
        t_tweed.seek(B_S2 + rep * 16)
        for p, d, v in dnb_lead:
            t_tweed.add(p, d, v)
    for rep in range(2):
        t_tweed.seek(B_S2 + 120 + rep * 16)
        for p, d, v in dnb_lead:
            t_tweed.add(p, d, v)
    for rep in range(3):
        t_tweed.seek(B_S5 + rep * 16)
        for p, d, v in dnb_lead:
            t_tweed.add(p, d, v)

    for bar in range(12):
        b0 = B_S1 + bar * 5
        arp = [["F#4", "A#4", "C#5", "E#5", "C#5"], ["G#4", "B#4", "D#5", "F#5", "D#5"],
               ["D#4", "F#4", "A#4", "C#5", "A#4"], ["C#4", "E#4", "G#4", "B#4", "G#4"]][bar % 4]
        for i, p in enumerate(arp):
            t_jc120.seek(b0 + i)
            t_jc120.add(p, 0.85, 0.68 if i == 0 else 0.58)
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        arp = [["A4", "C#5", "E5", "G#5"], ["B4", "D#5", "F#5", "A5"],
               ["F#4", "A4", "C#5", "E5"], ["E4", "G#4", "B4", "D#5"]][(bar // 2) % 4]
        for i, off in enumerate([0.0, 0.75, 1.75, 2.50]):
            t_jc120.seek(b0 + off)
            t_jc120.add(arp[i], 0.65, 0.70 if i == 0 else 0.60)

    for bar in range(18, 30):  # halftime bridge crunch
        b0 = B_S2 + bar * 4
        t_supro.seek(b0)
        t_supro.add(lyd_ch[(bar // 2) % 4], 1.75, 0.78)
        t_supro.seek(b0 + 2.5)
        t_supro.add(lyd_ch[(bar // 2) % 4], 1.25, 0.70)
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        t_supro.seek(b0)
        t_supro.add(alyd_ch[(bar // 2) % 4], 1.5, 0.74)
        t_supro.seek(b0 + 2.0)
        t_supro.add(alyd_ch[(bar // 2) % 4], 1.25, 0.66)

    # ------------------------------------------------------------------
    # 2. ALL 5 NEW CELTICPIPES PATCHES + ALL 5 INLINE BUSCOMP GLUE UNITS
    # ------------------------------------------------------------------
    t_uilleann = Lane()   # celticpipes-uilleann + buscomp cl1b (S1 5/4 theme & S6 coda)
    t_small = Lane()      # celticpipes-smallpipes + buscomp neve33609 (S4 hushed valley & S1 counter)
    t_gaita = Lane()      # celticpipes-gaita + buscomp api2500 (S3 7/8 A-Lydian Celtic dance)
    t_zampogna = Lane()   # celticpipes-zampogna + buscomp shadowhills (S1, S2 halftime & S6 pastoral drone)
    t_biniou = Lane()     # celticpipes-biniou + buscomp sslbus (S3 7/8 high festival flourish & S5 climax)

    uil_phrase = [
        ("F#4", 2.0, 0.68), ("A#4", 1.5, 0.72), ("C#5", 1.5, 0.76),
        ("B#4", 2.0, 0.70), ("A#4", 1.5, 0.68), ("G#4", 1.5, 0.66),
        ("F#4", 2.5, 0.72), ("E#4", 1.0, 0.64), ("C#4", 1.5, 0.66),
        ("D#4", 2.0, 0.68), ("F#4", 3.0, 0.72),
    ]
    for rep in range(3):
        t_uilleann.seek(B_S1 + rep * 20)
        for p, d, v in uil_phrase:
            t_uilleann.add(p, d, v)
    t_uilleann.seek(B_S6)
    for p, d, v in [("F#4", 3.0, 0.60), ("A#4", 2.0, 0.56), ("C#5", 4.0, 0.52), ("A#4", 3.0, 0.44), ("F#4", 6.0, 0.36)]:
        t_uilleann.add(p, d, v)

    for bar in range(0, 12, 2):
        t_small.seek(B_S1 + bar * 5)
        t_small.add(["C#4", "D#4", "A#3", "G#3"][(bar // 2) % 4], 8.5, 0.44)
    for bar in range(6):
        t_small.seek(B_S4 + bar * 5)
        t_small.add(["F#4", "E#4", "C#4", "D#4", "A#3", "F#3"][bar], 4.2, 0.28)

    gaita_78 = [
        ("A4", 0.75, 0.78), ("B4", 0.75, 0.74), ("C#5", 1.0, 0.82), ("D#5", 1.0, 0.84),
        ("E5", 0.75, 0.82), ("D#5", 0.75, 0.76), ("C#5", 1.0, 0.78), ("A4", 1.0, 0.74),
        ("B4", 0.75, 0.76), ("C#5", 0.75, 0.78), ("E5", 1.0, 0.84), ("F#5", 1.0, 0.86),
        ("E5", 0.75, 0.80), ("C#5", 0.75, 0.76), ("A4", 2.0, 0.78),
    ]
    for rep in range(8):
        t_gaita.seek(B_S3 + rep * 14)
        for p, d, v in gaita_78:
            t_gaita.add(p, d, v)

    for bar in range(0, 12, 4):
        t_zampogna.seek(B_S1 + bar * 5)
        t_zampogna.add(["F#3", "G#3", "D#3"][bar // 4], 16.0, 0.46)
    for bar in range(18, 30, 2):
        t_zampogna.seek(B_S2 + bar * 4)
        t_zampogna.add(["F#3", "G#3", "D#3", "C#3"][((bar - 18) // 2) % 4], 7.0, 0.54)
    t_zampogna.seek(B_S6)
    t_zampogna.add("F#3", 14.0, 0.36)

    for bar in range(0, 32, 4):
        b0 = B_S3 + bar * 3.5
        t_biniou.seek(b0 + 7.0)
        for p, d, v in [("A4", 0.75, 0.62), ("C#5", 0.75, 0.66), ("D#5", 1.0, 0.68), ("E5", 1.5, 0.64)]:
            t_biniou.add(p, d, v)
    for rep in range(3):
        t_biniou.seek(B_S5 + rep * 16 + 8.0)
        for p, d, v in [("C#5", 1.0, 0.64), ("D#5", 1.0, 0.66), ("F#5", 2.0, 0.68), ("C#5", 2.0, 0.60)]:
            t_biniou.add(p, d, v)

    # ------------------------------------------------------------------
    # 3. ALL 5 INLINE NOMAD FOLK VOICES (kaval, gadulka, gaida, tar, begena)
    # ------------------------------------------------------------------
    t_kaval = Lane()    # S1 breathy shepherd flute & S4 valley sigh
    t_gadulka = Lane()  # S2 DnB bowed shimmer, S4 valley & S5 return
    t_gaida = Lane()    # S3 7/8 Balkan counter-bagpipe dialogue with Gaita
    t_tar = Lane()      # S2 DnB & S3 7/8 & S5 Persian lambskin/mezrab syncopations
    t_begena = Lane()   # S1, S4 & S6 Ethiopian ceremonial buzzing bass lyre

    for bar in range(1, 12, 2):
        t_kaval.seek(B_S1 + bar * 5)
        t_kaval.add(["C#5", "D#5", "A#4", "G#4", "F#4", "C#5"][(bar // 2) % 6], 4.2, 0.58)
    for bar in range(0, 6, 2):
        t_kaval.seek(B_S4 + bar * 5 + 1.5)
        t_kaval.add(["C#5", "A#4", "F#4"][bar // 2], 7.0, 0.26)

    for rep in range(4):
        t_gadulka.seek(B_S2 + rep * 16 + 8.0)
        for p, d, v in [("F#4", 2.0, 0.64), ("A#4", 2.0, 0.68), ("C#5", 2.0, 0.70), ("G#4", 2.0, 0.64)]:
            t_gadulka.add(p, d, v)
    for bar in range(0, 6, 2):
        t_gadulka.seek(B_S4 + bar * 5)
        t_gadulka.add(["A#4", "G#4", "F#4"][bar // 2], 8.5, 0.26)
    for rep in range(3):
        t_gadulka.seek(B_S5 + rep * 16 + 8.0)
        for p, d, v in [("F#4", 2.0, 0.66), ("A#4", 2.0, 0.70), ("C#5", 2.0, 0.72), ("G#4", 2.0, 0.66)]:
            t_gadulka.add(p, d, v)

    for bar in range(1, 32, 4):
        b0 = B_S3 + bar * 3.5
        t_gaida.seek(b0)
        for p, d, v in [("E4", 1.0, 0.64), ("F#4", 0.75, 0.66), ("A4", 1.75, 0.70), ("G#4", 1.5, 0.64), ("E4", 2.0, 0.62)]:
            t_gaida.add(p, d, v)

    for bar in range(40):
        if 18 <= bar < 30:
            continue
        b0 = B_S2 + bar * 4
        notes = ["F#4", "A#4", "C#5", "D#5"]
        for i, off in enumerate([0.25, 1.25, 2.0, 3.25]):
            t_tar.seek(b0 + off)
            t_tar.add(notes[(bar + i) % 4], 0.35, 0.72)
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        notes = ["A4", "C#5", "D#5", "E5"]
        for i, off in enumerate([0.5, 1.25, 2.25]):
            t_tar.seek(b0 + off)
            t_tar.add(notes[(bar + i) % 4], 0.35, 0.70)
    for bar in range(12):
        b0 = B_S5 + bar * 4
        notes = ["F#4", "A#4", "C#5", "D#5"]
        for i, off in enumerate([0.25, 1.25, 2.0, 3.25]):
            t_tar.seek(b0 + off)
            t_tar.add(notes[(bar + i) % 4], 0.35, 0.74)

    for bar in range(12):
        t_begena.seek(B_S1 + bar * 5)
        t_begena.add(["F#2", "G#2", "D#2", "C#2"][bar % 4], 4.5, 0.68)
    for bar in range(6):
        t_begena.seek(B_S4 + bar * 5)
        t_begena.add(["F#2", "G#2", "D#2", "C#2"][bar % 4], 4.5, 0.30)
    for bar in range(4):
        t_begena.seek(B_S6 + bar * 5)
        t_begena.add(["F#2", "G#2", "D#2", "F#2"][bar], 4.2 if bar < 3 else 3.5, 0.56 - bar * 0.10)

    # ------------------------------------------------------------------
    # 4. FOUNDATION: BASSAMP-B15 + DRUMBOX-TR909 (SILENT IN S1, S4, S6!)
    # ------------------------------------------------------------------
    t_bass = Lane()
    t_kit = Lane()

    for bar in range(40):
        b0 = B_S2 + bar * 4
        r = ["F#1", "G#1", "D#1", "C#1"][(bar // 2) % 4]
        t_bass.seek(b0)
        if 18 <= bar < 30:
            t_bass.add(r, 3.6, 0.86)
        else:
            t_bass.add(r, 1.25, 0.90)
            t_bass.add(r, 0.75, 0.80)
            t_bass.add(r, 1.25, 0.88)
            t_bass.add(r, 0.65, 0.82)
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        r = ["A1", "B1", "F#1", "E1"][(bar // 2) % 4]
        t_bass.seek(b0)
        t_bass.add(r, 1.25, 0.82)
        t_bass.add(r, 1.25, 0.76)
        t_bass.add(r, 0.90, 0.74)
    for bar in range(12):
        b0 = B_S5 + bar * 4
        r = ["F#1", "G#1", "D#1", "C#1"][(bar // 2) % 4]
        t_bass.seek(b0)
        t_bass.add(r, 1.25, 0.92)
        t_bass.add(r, 0.75, 0.82)
        t_bass.add(r, 1.25, 0.90)
        t_bass.add(r, 0.65, 0.84)

    for bar in range(40):
        b0 = B_S2 + bar * 4
        if 18 <= bar < 30:  # halftime bridge
            hits = [(0.0, "C2", 0.94), (1.0, "F#4", 0.52), (2.0, "D3", 0.92), (3.0, "F#4", 0.56), (3.5, "C2", 0.74)]
        else:  # 160 bpm DnB two-step
            hits = [
                (0.00, "C2", 0.98), (0.50, "F#4", 0.56), (1.00, "D3", 0.94), (1.50, "F#4", 0.52),
                (1.75, "D3", 0.52), (2.25, "F#4", 0.56), (2.50, "C2", 0.92), (3.00, "D3", 0.96),
                (3.50, "A4", 0.64), (3.75, "F#4", 0.48),
            ]
        for off, p, v in hits:
            t_kit.seek(b0 + off)
            t_kit.add(p, 0.20, v)
    for bar in range(32):  # 7/8 agile acoustic-feel pulse
        b0 = B_S3 + bar * 3.5
        for off, p, v in [(0.0, "C2", 0.86), (0.75, "F#4", 0.54), (1.50, "D3", 0.82), (2.25, "F#4", 0.52), (2.75, "C2", 0.74), (3.00, "A4", 0.58)]:
            t_kit.seek(b0 + off)
            t_kit.add(p, 0.20, v)
    for bar in range(12):
        b0 = B_S5 + bar * 4
        for off, p, v in [
            (0.00, "C2", 0.98), (0.50, "F#4", 0.56), (1.00, "D3", 0.94), (1.50, "F#4", 0.52),
            (1.75, "D3", 0.52), (2.25, "F#4", 0.56), (2.50, "C2", 0.92), (3.00, "D3", 0.96),
            (3.50, "A4", 0.64), (3.75, "F#4", 0.48),
        ]:
            t_kit.seek(b0 + off)
            t_kit.add(p, 0.20, v)

    return {
        "meta": {
            "title": "F# Lydian Canopy — Vintage Combo Amps, Celtic Bagpipes, Reel Tape Decks, Nomad Folk & Bus Glue",
            "artist": "chirpers",
            "album": "Demo Tape",
            "track": 3,
        },
        "about": (
            "Demo Tape t3 v14 (live z108 pin fbe27cef): keeps t3's 440-beat (224.0 s) F# Lydian "
            "Canopy 2:4:3 metric-modulation form (80 bpm 5/4 -> 160 bpm 4/4 DnB + halftime bridge -> "
            "120 bpm 7/8 A Lydian -> hushed 5/4 valley -> 160 bpm 4/4 return -> 5/4 coda) while "
            "showcasing all 25 newly live z108 modes: 10 new libguard-clean patches (comboamp-* x5 "
            "and celticpipes-* x5), all 5 inline reeldeck magnetic tape machines, all 5 inline nomad "
            "Balkan/Persian/Ethiopian folk instruments, and all 5 inline buscomp stereo compressors."
        ),
        "event_stable": True,
        "tempo": [
            {"at": f"{B_S1}b", "bpm": 80,  "meter": "5/4"},
            {"at": f"{B_S2}b", "bpm": 160, "meter": "4/4"},
            {"at": f"{B_S3}b", "bpm": 120, "meter": "7/8"},
            {"at": f"{B_S4}b", "bpm": 80,  "meter": "5/4"},
            {"at": f"{B_S5}b", "bpm": 160, "meter": "4/4"},
            {"at": f"{B_S6}b", "bpm": 80,  "meter": "5/4"},
        ],
        "tracks": [
            # --- 1. ALL 5 NEW COMBOAMP PATCHES + ALL 5 INLINE REELDECK TAPE MACHINES ---
            {
                "name": "comboamp-twin-atr102",
                "gain": "-4.6dB",
                "pan": -0.22,
                "patch": {
                    "extends": "comboamp-twin",
                    "fx": [
                        "comboamp kind=twin drive=0.36 tone=0.74 presence=0.62 cab=0.82 spread=0.72 mix=0.94",
                        "reeldeck kind=atr102 flux=0.52 speed=0.78 flutter=0.24 bump=0.64 spread=0.52 mix=0.88",
                    ],
                },
                "score": t_twin.finish(),
            },
            {
                "name": "comboamp-ac30-studer",
                "gain": "-4.8dB",
                "pan": 0.22,
                "auto": {
                    "flx": {"points": pts_list([(60, 0.36), (132, 0.78), (220, 0.44), (362, 0.74)])},
                },
                "patch": {
                    "extends": "comboamp-ac30",
                    "fx": [
                        "comboamp kind=ac30 drive=0.52 tone=0.74 presence=0.66 cab=0.82 spread=0.72 mix=0.94",
                        {
                            "type": "reeldeck", "kind": "studer",
                            "flux": {"value": 0.34, "mod": [{"src": "auto.flx", "amount": 0.46}]},
                            "speed": 0.70, "flutter": 0.28, "bump": 0.68, "spread": 0.54, "mix": 0.90,
                        },
                    ],
                },
                "score": t_ac30.finish(),
            },
            {
                "name": "comboamp-tweed-nagra",
                "gain": "-4.6dB",
                "pan": -0.14,
                "patch": {
                    "extends": "comboamp-tweed",
                    "fx": [
                        "comboamp kind=tweed drive=0.66 tone=0.66 presence=0.50 cab=0.84 spread=0.70 mix=0.94",
                        "reeldeck kind=nagra flux=0.60 speed=0.66 flutter=0.32 bump=0.62 spread=0.50 mix=0.88",
                    ],
                },
                "score": t_tweed.finish(),
            },
            {
                "name": "comboamp-jc120-revox",
                "gain": "-5.2dB",
                "pan": 0.26,
                "patch": {
                    "extends": "comboamp-jc120",
                    "fx": [
                        "comboamp kind=jc120 drive=0.28 tone=0.74 presence=0.60 cab=0.78 spread=0.80 mix=0.94",
                        "reeldeck kind=revox flux=0.50 speed=0.68 flutter=0.38 bump=0.66 spread=0.60 mix=0.88",
                    ],
                },
                "score": t_jc120.finish(),
            },
            {
                "name": "comboamp-supro-portastudio",
                "gain": "-5.0dB",
                "pan": -0.26,
                "auto": {
                    "flt": {"points": pts_list([(132, 0.26), (176, 0.72), (220, 0.34), (320, 0.62)])},
                },
                "patch": {
                    "extends": "comboamp-supro",
                    "fx": [
                        "comboamp kind=supro drive=0.68 tone=0.66 presence=0.54 cab=0.84 spread=0.70 mix=0.94",
                        {
                            "type": "reeldeck", "kind": "portastudio",
                            "flux": 0.68, "speed": 0.48,
                            "flutter": {"value": 0.22, "mod": [{"src": "auto.flt", "amount": 0.50}]},
                            "bump": 0.70, "spread": 0.58, "mix": 0.88,
                        },
                    ],
                },
                "score": t_supro.finish(),
            },

            # --- 2. ALL 5 NEW CELTICPIPES PATCHES + ALL 5 INLINE BUSCOMP UNITS ---
            {
                "name": "celticpipes-uilleann-cl1b",
                "gain": "-5.4dB",
                "pan": 0.16,
                "patch": {
                    "extends": "celticpipes-uilleann",
                    "fx": [
                        "buscomp kind=cl1b thresh=0.54 ratio=0.46 punch=0.52 iron=0.56 spread=0.44 mix=0.88",
                        "chamber kind=musikverein decay=0.40 damp=0.48 spin=0.20 predelay=0.08 spread=0.70 mix=0.20",
                    ],
                },
                "score": t_uilleann.finish(),
            },
            {
                "name": "celticpipes-smallpipes-neve33609",
                "gain": "-5.8dB",
                "pan": -0.20,
                "patch": {
                    "extends": "celticpipes-smallpipes",
                    "fx": [
                        "buscomp kind=neve33609 thresh=0.52 ratio=0.44 punch=0.50 iron=0.64 spread=0.42 mix=0.88",
                        "chamber kind=musikverein decay=0.44 damp=0.48 spin=0.20 predelay=0.10 spread=0.72 mix=0.22",
                    ],
                },
                "score": t_small.finish(),
            },
            {
                "name": "celticpipes-gaita-api2500",
                "gain": "-5.4dB",
                "pan": -0.18,
                "patch": {
                    "extends": "celticpipes-gaita",
                    "fx": [
                        "buscomp kind=api2500 thresh=0.56 ratio=0.52 punch=0.66 iron=0.58 spread=0.46 mix=0.88",
                    ],
                },
                "score": t_gaita.finish(),
            },
            {
                "name": "celticpipes-zampogna-shadowhills",
                "gain": "-6.0dB",
                "pan": 0.12,
                "patch": {
                    "extends": "celticpipes-zampogna",
                    "fx": [
                        "buscomp kind=shadowhills thresh=0.58 ratio=0.48 punch=0.54 iron=0.66 spread=0.48 mix=0.88",
                    ],
                },
                "score": t_zampogna.finish(),
            },
            {
                "name": "celticpipes-biniou-sslbus",
                "gain": "-6.4dB",
                "pan": 0.24,
                "patch": {
                    "extends": "celticpipes-biniou",
                    "fx": [
                        "buscomp kind=sslbus thresh=0.56 ratio=0.54 punch=0.68 iron=0.52 spread=0.46 mix=0.88",
                    ],
                },
                "score": t_biniou.finish(),
            },

            # --- 3. ALL 5 INLINE NOMAD FOLK INSTRUMENTS ---
            {
                "name": "nomad-kaval-canopy",
                "gain": "-5.8dB",
                "pan": -0.24,
                "patch": {
                    "synth": {
                        "layers": [{"type": "nomad", "nomad": {
                            "kind": "kaval", "body": 0.70, "air": 0.46, "spread": 0.72,
                            "trill": 0.44, "grit": 0.62, "drone": 0.42,
                        }}],
                        "amp": "a=24ms d=220ms s=0.86 r=240ms",
                    },
                    "fx": ["chamber kind=musikverein decay=0.42 damp=0.48 spin=0.22 predelay=0.10 spread=0.72 mix=0.22"],
                },
                "score": t_kaval.finish(),
            },
            {
                "name": "nomad-gadulka-shimmer",
                "gain": "-5.6dB",
                "pan": 0.20,
                "patch": {
                    "synth": {
                        "layers": [{"type": "nomad", "nomad": {
                            "kind": "gadulka", "body": 0.68, "air": 0.44, "spread": 0.74,
                            "trill": 0.46, "grit": 0.64, "drone": 0.56,
                        }}],
                        "amp": "a=22ms d=220ms s=0.86 r=240ms",
                    },
                    "fx": ["chamber kind=musikverein decay=0.42 damp=0.48 spin=0.22 predelay=0.10 spread=0.72 mix=0.22"],
                },
                "score": t_gadulka.finish(),
            },
            {
                "name": "nomad-gaida-dance",
                "gain": "-6.0dB",
                "pan": 0.26,
                "patch": {
                    "synth": {
                        "layers": [{"type": "nomad", "nomad": {
                            "kind": "gaida", "body": 0.70, "air": 0.42, "spread": 0.74,
                            "trill": 0.48, "grit": 0.66, "drone": 0.54,
                        }}],
                        "amp": "a=14ms d=200ms s=0.86 r=200ms",
                    },
                },
                "score": t_gaida.finish(),
            },
            {
                "name": "nomad-tar-syncopation",
                "gain": "-5.2dB",
                "pan": -0.18,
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
                "name": "nomad-begena-lyre",
                "gain": "-4.4dB",
                "pan": 0.08,
                "patch": {
                    "synth": {
                        "layers": [{"type": "nomad", "nomad": {
                            "kind": "begena", "body": 0.76, "air": 0.48, "spread": 0.68,
                            "trill": 0.30, "grit": 0.64, "drone": 0.62,
                        }}],
                        "amp": "a=8ms d=240ms s=0.88 r=260ms",
                    },
                },
                "score": t_begena.finish(),
            },

            # --- 4. FOUNDATION ---
            {
                "name": "bass-b15-api2500",
                "gain": "-2.2dB",
                "pan": 0.0,
                "patch": {
                    "extends": "bassamp-b15",
                    "fx": [
                        "bassamp kind=b15 drive=0.40 tone=0.52 punch=0.60 cab=0.84 spread=0.20 mix=0.92",
                        "buscomp kind=api2500 thresh=0.52 ratio=0.48 punch=0.66 iron=0.58 spread=0.18 mix=0.88",
                    ],
                },
                "score": t_bass.finish(),
            },
            {
                "name": "kit-tr909-sslbus",
                "gain": "-2.0dB",
                "pan": 0.0,
                "patch": {
                    "extends": "drumbox-tr909",
                    "fx": [
                        "buscomp kind=sslbus thresh=0.58 ratio=0.56 punch=0.72 iron=0.54 spread=0.38 mix=0.90",
                    ],
                },
                "score": t_kit.finish(),
            },
        ],
        "master": {
            "gain": "0.0dB",
            "fx": [
                "gain gain=-2.8dB",
                "filter kind=hp cutoff=28Hz",
                "filter kind=lowshelf cutoff=280Hz gain=5.6dB",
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
    print(f"Wrote {OUT} ({len(text)} bytes, {B_END} beats, {len(song['tracks'])} tracks)")


if __name__ == "__main__":
    main()
