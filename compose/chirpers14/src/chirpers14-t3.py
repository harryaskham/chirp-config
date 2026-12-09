#!/usr/bin/env python3
"""Generate chirpers14-t3 v15 — F# Lydian Canopy (live z110 pin cfeff1e9: synthdrum, steppe, keyamp).

Keeps chirpers14-t3's 440-beat (224.0 s) F# Lydian Canopy 2:4:3 metric-modulation form
(80 bpm 5/4 -> 160 bpm 4/4 DnB with 12-bar halftime bridge -> 120 bpm 7/8 A Lydian ->
hushed 5/4 valley -> 160 bpm 4/4 faithful return -> transfigured 5/4 coda) while showcasing
ALL 15 newly live z110 modes:
  - 5 new libguard-clean `synthdrum-*` patches (dfam, machinedrum, norddrum, tempest, pulsar23)
  - All 5 inline `steppe` Central-Asian, Borneo & Pacific plucked lutes
    (dombra, komuz, sape, yueqin, sanshin)
  - All 5 inline `keyamp` 1961-1996 keyboard, organ & jazz-box amplifier cabinets
    (leslie122, leslie147, wurli200, polytone, rolandkc) with live motion & drive automation.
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
    # 1. ALL 5 INLINE KEYAMP KEYBOARD / ORGAN / JAZZ-BOX AMPLIFIERS
    # ------------------------------------------------------------------
    t_les122 = Lane()   # Hammond organ -> keyamp leslie122 (S1 5/4 canopy, S4 valley, S6 coda)
    t_les147 = Lane()   # Combo organ -> keyamp leslie147 (S2 DnB chords & S5 faithful return)
    t_wurli = Lane()    # Struck EP -> keyamp wurli200 (S2 DnB lead hook & S5 return)
    t_poly = Lane()     # Archtop jazz-box -> keyamp polytone (S2 halftime, S3 7/8 & S4 valley)
    t_rkc = Lane()      # Full-range synth keys -> keyamp rolandkc (S1 5/4 & S3 7/8 arps)

    for bar in range(12):
        b0 = B_S1 + bar * 5
        t_les122.seek(b0)
        t_les122.add(lyd_ch[bar % 4], 3.0, 0.72 if bar < 6 else 0.78)
        t_les122.seek(b0 + 3.25)
        t_les122.add(lyd_ch[bar % 4], 1.5, 0.58)
    for bar in range(6):
        t_les122.seek(B_S4 + bar * 5)
        t_les122.add(lyd_ch[bar % 4], 4.2, 0.28)
    for bar in range(4):
        t_les122.seek(B_S6 + bar * 5)
        t_les122.add(lyd_ch[bar % 4] if bar < 3 else "F#3,A#3,C#4,E#4", 4.0 if bar < 3 else 3.2, 0.50 - bar * 0.08)

    for bar in range(40):
        b0 = B_S2 + bar * 4
        ch = lyd_ch[(bar // 2) % 4]
        t_les147.seek(b0)
        if 18 <= bar < 30:
            t_les147.add(ch, 3.6, 0.60)
        else:
            t_les147.add(ch, 1.5, 0.78)
            t_les147.seek(b0 + 2.25)
            t_les147.add(ch, 1.25, 0.70)
    for bar in range(12):
        b0 = B_S5 + bar * 4
        ch = lyd_ch[(bar // 2) % 4]
        t_les147.seek(b0)
        t_les147.add(ch, 1.5, 0.80)
        t_les147.seek(b0 + 2.25)
        t_les147.add(ch, 1.25, 0.72)

    dnb_lead = [
        ("C#5", 1.25, 0.86), ("D#5", 0.75, 0.80), ("F#5", 1.50, 0.88), ("E#5", 0.50, 0.78),
        ("C#5", 1.25, 0.84), ("B#4", 0.75, 0.78), ("A#4", 2.00, 0.82),
        ("G#4", 1.25, 0.84), ("A#4", 0.75, 0.78), ("C#5", 1.50, 0.88), ("D#5", 0.50, 0.82),
        ("C#5", 1.25, 0.86), ("A#4", 0.75, 0.80), ("F#4", 2.00, 0.84),
    ]
    for rep in range(4):
        t_wurli.seek(B_S2 + rep * 16)
        for p, d, v in dnb_lead:
            t_wurli.add(p, d, v)
    for rep in range(2):
        t_wurli.seek(B_S2 + 120 + rep * 16)
        for p, d, v in dnb_lead:
            t_wurli.add(p, d, v)
    for rep in range(3):
        t_wurli.seek(B_S5 + rep * 16)
        for p, d, v in dnb_lead:
            t_wurli.add(p, d, v)

    for bar in range(18, 30):  # halftime bridge dark jazz-box
        b0 = B_S2 + bar * 4
        t_poly.seek(b0)
        t_poly.add(lyd_ch[(bar // 2) % 4], 1.75, 0.76)
        t_poly.seek(b0 + 2.5)
        t_poly.add(lyd_ch[(bar // 2) % 4], 1.25, 0.68)
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        t_poly.seek(b0)
        t_poly.add(alyd_ch[(bar // 2) % 4], 1.5, 0.74)
        t_poly.seek(b0 + 2.0)
        t_poly.add(alyd_ch[(bar // 2) % 4], 1.25, 0.66)
    for bar in range(0, 6, 2):
        t_poly.seek(B_S4 + bar * 5)
        t_poly.add(lyd_ch[bar % 4], 8.0, 0.24)

    for bar in range(12):
        b0 = B_S1 + bar * 5
        arp = [["F#4", "A#4", "C#5", "E#5", "C#5"], ["G#4", "B#4", "D#5", "F#5", "D#5"],
               ["D#4", "F#4", "A#4", "C#5", "A#4"], ["C#4", "E#4", "G#4", "B#4", "G#4"]][bar % 4]
        for i, p in enumerate(arp):
            t_rkc.seek(b0 + i)
            t_rkc.add(p, 0.85, 0.68 if i == 0 else 0.58)
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        arp = [["A4", "C#5", "E5", "G#5"], ["B4", "D#5", "F#5", "A5"],
               ["F#4", "A4", "C#5", "E5"], ["E4", "G#4", "B4", "D#5"]][(bar // 2) % 4]
        for i, off in enumerate([0.0, 0.75, 1.75, 2.50]):
            t_rkc.seek(b0 + off)
            t_rkc.add(arp[i], 0.65, 0.70 if i == 0 else 0.60)

    # ------------------------------------------------------------------
    # 2. ALL 5 INLINE STEPPE LUTES (dombra, komuz, sape, yueqin, sanshin)
    # ------------------------------------------------------------------
    t_komuz = Lane()    # Kyrgyz fretless apricot-wood lute (S1 5/4 theme & S6 coda)
    t_sape = Lane()     # Borneo meranti river boat-lute (S1 drone, S4 hushed valley & S6 coda)
    t_dombra = Lane()   # Kazakh horse-gallop kui lute (S3 7/8 A-Lydian galloping dance)
    t_yueqin = Lane()   # Chinese round moon-guitar (S2 DnB, S3 7/8 & S5 syncopated sparkle)
    t_sanshin = Lane()  # Okinawan python-skin island lute (S2 halftime, S3 7/8 & S5 counter)

    komuz_phrase = [
        ("F#4", 2.0, 0.72), ("A#4", 1.5, 0.74), ("C#5", 1.5, 0.78),
        ("B#4", 2.0, 0.72), ("A#4", 1.5, 0.70), ("G#4", 1.5, 0.68),
        ("F#4", 2.5, 0.74), ("E#4", 1.0, 0.66), ("C#4", 1.5, 0.68),
        ("D#4", 2.0, 0.70), ("F#4", 3.0, 0.74),
    ]
    for rep in range(3):
        t_komuz.seek(B_S1 + rep * 20)
        for p, d, v in komuz_phrase:
            t_komuz.add(p, d, v)
    t_komuz.seek(B_S6)
    for p, d, v in [("F#4", 3.0, 0.60), ("A#4", 2.0, 0.56), ("C#5", 4.0, 0.52), ("A#4", 3.0, 0.44), ("F#4", 5.5, 0.36)]:
        t_komuz.add(p, d, v)

    for bar in range(0, 12, 2):
        t_sape.seek(B_S1 + bar * 5)
        t_sape.add(["F#3", "G#3", "D#3", "C#3"][(bar // 2) % 4], 8.5, 0.56)
    for bar in range(6):
        t_sape.seek(B_S4 + bar * 5)
        t_sape.add(["F#3", "E#3", "C#3", "D#3", "A#2", "F#2"][bar], 4.2, 0.28)
    t_sape.seek(B_S6)
    t_sape.add("F#3", 14.0, 0.38)

    dombra_78 = [
        ("A4", 0.75, 0.80), ("B4", 0.75, 0.76), ("C#5", 1.0, 0.84), ("D#5", 1.0, 0.86),
        ("E5", 0.75, 0.84), ("D#5", 0.75, 0.78), ("C#5", 1.0, 0.80), ("A4", 1.0, 0.76),
        ("B4", 0.75, 0.78), ("C#5", 0.75, 0.80), ("E5", 1.0, 0.86), ("F#5", 1.0, 0.88),
        ("E5", 0.75, 0.82), ("C#5", 0.75, 0.78), ("A4", 2.0, 0.80),
    ]
    for rep in range(8):
        t_dombra.seek(B_S3 + rep * 14)
        for p, d, v in dombra_78:
            t_dombra.add(p, d, v)

    for bar in range(40):
        if 18 <= bar < 30:
            continue
        b0 = B_S2 + bar * 4
        notes = ["F#4", "A#4", "C#5", "D#5"]
        for i, off in enumerate([0.25, 1.25, 2.0, 3.25]):
            t_yueqin.seek(b0 + off)
            t_yueqin.add(notes[(bar + i) % 4], 0.35, 0.72)
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        notes = ["A4", "C#5", "D#5", "E5"]
        for i, off in enumerate([0.5, 1.25, 2.25]):
            t_yueqin.seek(b0 + off)
            t_yueqin.add(notes[(bar + i) % 4], 0.35, 0.70)
    for bar in range(12):
        b0 = B_S5 + bar * 4
        notes = ["F#4", "A#4", "C#5", "D#5"]
        for i, off in enumerate([0.25, 1.25, 2.0, 3.25]):
            t_yueqin.seek(b0 + off)
            t_yueqin.add(notes[(bar + i) % 4], 0.35, 0.74)

    for bar in range(18, 30, 2):
        t_sanshin.seek(B_S2 + bar * 4)
        for p, d, v in [("F#4", 2.0, 0.68), ("A#4", 2.0, 0.70), ("C#5", 2.0, 0.72), ("G#4", 2.0, 0.66)]:
            t_sanshin.add(p, d, v)
    for bar in range(1, 32, 4):
        b0 = B_S3 + bar * 3.5
        t_sanshin.seek(b0)
        for p, d, v in [("E4", 1.0, 0.68), ("F#4", 0.75, 0.70), ("A4", 1.75, 0.74), ("G#4", 1.5, 0.68), ("E4", 2.0, 0.66)]:
            t_sanshin.add(p, d, v)
    for rep in range(3):
        t_sanshin.seek(B_S5 + rep * 16 + 8.0)
        for p, d, v in [("C#5", 1.0, 0.68), ("D#5", 1.0, 0.70), ("F#5", 2.0, 0.72), ("C#5", 2.0, 0.64)]:
            t_sanshin.add(p, d, v)

    # ------------------------------------------------------------------
    # 3. ALL 5 NEW SYNTHDRUM-* LIBRARY PATCHES (dfam, machinedrum, norddrum, tempest, pulsar23)
    # ------------------------------------------------------------------
    t_dfam = Lane()    # synthdrum-dfam (S2 DnB & S5 cross-FM analog percussion bassline)
    t_md = Lane()      # synthdrum-machinedrum (S2 DnB, S3 7/8 & S5 12-bit EFM IDM perc)
    t_nord = Lane()    # synthdrum-norddrum (S1 5/4, S3 7/8 & S6 tuned perc melody)
    t_temp = Lane()    # synthdrum-tempest (S2 halftime bridge & S5 Curtis LP analog perc)
    t_puls = Lane()    # synthdrum-pulsar23 (S1, S4 valley & S6 organismic diode sub-perc)

    for bar in range(40):
        if 18 <= bar < 30:
            continue
        b0 = B_S2 + bar * 4
        r = ["F#2", "G#2", "D#2", "C#2"][(bar // 2) % 4]
        for off, v in [(0.0, 0.86), (0.75, 0.66), (1.5, 0.76), (2.5, 0.82), (3.25, 0.70)]:
            t_dfam.seek(b0 + off)
            t_dfam.add(r, 0.40, v)
    for bar in range(12):
        b0 = B_S5 + bar * 4
        r = ["F#2", "G#2", "D#2", "C#2"][(bar // 2) % 4]
        for off, v in [(0.0, 0.88), (0.75, 0.68), (1.5, 0.78), (2.5, 0.84), (3.25, 0.72)]:
            t_dfam.seek(b0 + off)
            t_dfam.add(r, 0.40, v)

    for bar in range(40):
        if 18 <= bar < 30:
            continue
        b0 = B_S2 + bar * 4
        for off, p, v in [(0.5, "C#4", 0.68), (1.75, "F#4", 0.74), (2.75, "D#4", 0.64), (3.5, "G#4", 0.76)]:
            t_md.seek(b0 + off)
            t_md.add(p, 0.22, v)
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        for off, p, v in [(0.75, "E4", 0.68), (1.75, "A4", 0.72), (2.75, "C#4", 0.64)]:
            t_md.seek(b0 + off)
            t_md.add(p, 0.22, v)
    for bar in range(12):
        b0 = B_S5 + bar * 4
        for off, p, v in [(0.5, "C#4", 0.70), (1.75, "F#4", 0.76), (2.75, "D#4", 0.66), (3.5, "G#4", 0.78)]:
            t_md.seek(b0 + off)
            t_md.add(p, 0.22, v)

    for bar in range(12):
        b0 = B_S1 + bar * 5
        seq = [["C#4", "F#4", "A#4"], ["D#4", "G#4", "B#4"], ["A#3", "D#4", "F#4"], ["G#3", "C#4", "E#4"]][bar % 4]
        for i, off in enumerate([0.5, 2.0, 3.75]):
            t_nord.seek(b0 + off)
            t_nord.add(seq[i], 0.55, 0.66)
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        seq = ["A3", "C#4", "E4", "F#4"]
        t_nord.seek(b0 + 0.5)
        t_nord.add(seq[bar % 4], 0.45, 0.66)
        t_nord.seek(b0 + 2.25)
        t_nord.add(seq[(bar + 2) % 4], 0.45, 0.62)
    for bar in range(4):
        b0 = B_S6 + bar * 5
        t_nord.seek(b0 + 1.0)
        t_nord.add(["F#4", "A#4", "C#5", "F#4"][bar], 0.8, 0.46 - bar * 0.08)

    for bar in range(18, 30):  # halftime bridge Curtis LP analog pulse
        b0 = B_S2 + bar * 4
        r = ["F#2", "G#2", "D#2", "C#2"][(bar // 2) % 4]
        t_temp.seek(b0)
        t_temp.add(r, 0.6, 0.86)
        t_temp.seek(b0 + 2.0)
        t_temp.add("C#3", 0.5, 0.80)
        t_temp.seek(b0 + 3.25)
        t_temp.add(r, 0.45, 0.70)
    for bar in range(12):
        b0 = B_S5 + bar * 4
        t_temp.seek(b0 + 2.0)
        t_temp.add("C#3", 0.4, 0.72)

    for bar in range(12):
        t_puls.seek(B_S1 + bar * 5)
        t_puls.add(["F#2", "G#2", "D#2", "C#2"][bar % 4], 1.2, 0.64)
    for bar in range(6):
        t_puls.seek(B_S4 + bar * 5)
        t_puls.add(["F#2", "G#2", "D#2", "C#2"][bar % 4], 1.4, 0.24)
    for bar in range(4):
        t_puls.seek(B_S6 + bar * 5)
        t_puls.add(["F#2", "G#2", "D#2", "F#2"][bar], 1.2, 0.48 - bar * 0.08)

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
    for bar in range(32):  # 7/8 agile pulse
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
            "title": "F# Lydian Canopy — Electronic Synth Drums, Steppe Lutes & Vintage Keyboard Amps",
            "artist": "chirpers",
            "album": "Demo Tape",
            "track": 3,
        },
        "about": (
            "Demo Tape t3 v15 (live z110 pin cfeff1e9): keeps t3's 440-beat (224.0 s) F# Lydian "
            "Canopy 2:4:3 metric-modulation form (80 bpm 5/4 -> 160 bpm 4/4 DnB + halftime bridge -> "
            "120 bpm 7/8 A Lydian -> hushed 5/4 valley -> 160 bpm 4/4 return -> 5/4 coda) while "
            "showcasing all 15 newly live z110 modes: 5 new libguard-clean synthdrum-* patches "
            "(dfam, machinedrum, norddrum, tempest, pulsar23), all 5 inline steppe plucked lutes "
            "(dombra, komuz, sape, yueqin, sanshin), and all 5 inline keyamp keyboard/organ/jazz-box "
            "amplifiers (leslie122, leslie147, wurli200, polytone, rolandkc)."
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
            # --- 1. ALL 5 INLINE KEYAMP CABINETS ---
            {
                "name": "organ-keyamp-leslie122",
                "gain": "-4.6dB",
                "pan": -0.22,
                "auto": {
                    "rot": {"points": pts_list([(0, 0.20), (45, 0.85), (332, 0.25), (415, 0.72)])},
                },
                "patch": {
                    "synth": {
                        "layers": [{"type": "comboorgan", "comboorgan": {"kind": "philicorda", "drawbar": 0.62, "vibrato": 0.20, "swell": 0.78, "perc": 0.35, "drive": 0.22, "spread": 0.35}}],
                        "amp": "a=8ms d=180ms s=0.90 r=180ms",
                    },
                    "fx": [{
                        "type": "keyamp", "kind": "leslie122",
                        "drive": 0.42,
                        "motion": {"value": 0.20, "mod": [{"src": "auto.rot", "amount": 0.72}]},
                        "tone": 0.64, "cab": 0.84, "spread": 0.76, "mix": 0.95,
                    }],
                },
                "score": t_les122.finish(),
            },
            {
                "name": "organ-keyamp-leslie147",
                "gain": "-4.8dB",
                "pan": 0.22,
                "auto": {
                    "drv": {"points": pts_list([(60, 0.40), (132, 0.82), (220, 0.50), (362, 0.80)])},
                },
                "patch": {
                    "synth": {
                        "layers": [{"type": "comboorgan", "comboorgan": {"kind": "yamahayc", "drawbar": 0.68, "vibrato": 0.18, "swell": 0.80, "perc": 0.42, "drive": 0.30, "spread": 0.32}}],
                        "amp": "a=5ms d=160ms s=0.88 r=140ms",
                    },
                    "fx": [{
                        "type": "keyamp", "kind": "leslie147",
                        "drive": {"value": 0.34, "mod": [{"src": "auto.drv", "amount": 0.52}]},
                        "motion": 0.68, "tone": 0.72, "cab": 0.82, "spread": 0.74, "mix": 0.94,
                    }],
                },
                "score": t_les147.finish(),
            },
            {
                "name": "ep-keyamp-wurli200",
                "gain": "-4.2dB",
                "pan": -0.14,
                "patch": {
                    "synth": {
                        "layers": [{"type": "electra", "electra": {"kind": "hohnert", "bark": 0.58, "tone": 0.70, "trem": 0.22, "decay": 0.66, "mech": 0.32, "spread": 0.30}}],
                        "amp": "a=2ms d=260ms s=0.68 r=180ms",
                    },
                    "fx": [
                        "keyamp kind=wurli200 drive=0.58 motion=0.52 tone=0.70 cab=0.84 spread=0.72 mix=0.95",
                    ],
                },
                "score": t_wurli.finish(),
            },
            {
                "name": "jazz-keyamp-polytone",
                "gain": "-4.8dB",
                "pan": -0.24,
                "patch": {
                    "synth": {
                        "layers": [{"type": "archtop", "archtop": {"kind": "gibsonl5", "glide": 0.18, "tone": 0.54, "pick": 0.46, "chamber": 0.74, "sustain": 0.72, "spread": 0.28}}],
                        "amp": "a=3ms d=280ms s=0.70 r=220ms",
                    },
                    "fx": [
                        "keyamp kind=polytone drive=0.32 motion=0.22 tone=0.44 cab=0.86 spread=0.68 mix=0.94",
                    ],
                },
                "score": t_poly.finish(),
            },
            {
                "name": "keys-keyamp-rolandkc",
                "gain": "-5.0dB",
                "pan": 0.26,
                "patch": {
                    "synth": {
                        "layers": [{"type": "vasynth", "vasynth": {"kind": "nordlead", "cutoff": 0.70, "res": 0.34, "mod_amt": 0.38, "detune": 0.32, "drive": 0.26, "spread": 0.42}}],
                        "amp": "a=4ms d=180ms s=0.74 r=160ms",
                    },
                    "fx": [
                        "keyamp kind=rolandkc drive=0.28 motion=0.30 tone=0.74 cab=0.78 spread=0.76 mix=0.92",
                    ],
                },
                "score": t_rkc.finish(),
            },

            # --- 2. ALL 5 INLINE STEPPE LUTES ---
            {
                "name": "steppe-komuz-canopy",
                "gain": "-4.6dB",
                "pan": 0.16,
                "patch": {
                    "synth": {
                        "layers": [{"type": "steppe", "steppe": {
                            "kind": "komuz", "body": 0.74, "sustain": 0.76, "spread": 0.72,
                            "strum": 0.58, "bright": 0.66, "drone": 0.46,
                        }}],
                        "amp": "a=2ms d=220ms s=0.78 r=220ms",
                    },
                    "fx": ["chamber kind=musikverein decay=0.40 damp=0.48 spin=0.20 predelay=0.08 spread=0.70 mix=0.20"],
                },
                "score": t_komuz.finish(),
            },
            {
                "name": "steppe-sape-river",
                "gain": "-5.0dB",
                "pan": -0.20,
                "patch": {
                    "synth": {
                        "layers": [{"type": "steppe", "steppe": {
                            "kind": "sape", "body": 0.78, "sustain": 0.88, "spread": 0.76,
                            "strum": 0.44, "bright": 0.58, "drone": 0.68,
                        }}],
                        "amp": "a=4ms d=260ms s=0.84 r=260ms",
                    },
                    "fx": ["chamber kind=musikverein decay=0.44 damp=0.48 spin=0.20 predelay=0.10 spread=0.72 mix=0.22"],
                },
                "score": t_sape.finish(),
            },
            {
                "name": "steppe-dombra-gallop",
                "gain": "-4.8dB",
                "pan": -0.18,
                "patch": {
                    "synth": {
                        "layers": [{"type": "steppe", "steppe": {
                            "kind": "dombra", "body": 0.72, "sustain": 0.70, "spread": 0.72,
                            "strum": 0.72, "bright": 0.68, "drone": 0.56,
                        }}],
                        "amp": "a=2ms d=190ms s=0.76 r=180ms",
                    },
                },
                "score": t_dombra.finish(),
            },
            {
                "name": "steppe-yueqin-moon",
                "gain": "-5.2dB",
                "pan": 0.24,
                "patch": {
                    "synth": {
                        "layers": [{"type": "steppe", "steppe": {
                            "kind": "yueqin", "body": 0.68, "sustain": 0.62, "spread": 0.72,
                            "strum": 0.76, "bright": 0.78, "drone": 0.34,
                        }}],
                        "amp": "a=1ms d=160ms s=0.70 r=140ms",
                    },
                },
                "score": t_yueqin.finish(),
            },
            {
                "name": "steppe-sanshin-island",
                "gain": "-5.0dB",
                "pan": -0.12,
                "patch": {
                    "synth": {
                        "layers": [{"type": "steppe", "steppe": {
                            "kind": "sanshin", "body": 0.76, "sustain": 0.72, "spread": 0.72,
                            "strum": 0.62, "bright": 0.64, "drone": 0.42,
                        }}],
                        "amp": "a=2ms d=200ms s=0.78 r=180ms",
                    },
                },
                "score": t_sanshin.finish(),
            },

            # --- 3. ALL 5 NEW SYNTHDRUM-* LIBRARY PATCHES ---
            {
                "name": "synthdrum-dfam-dnb",
                "gain": "-4.6dB",
                "pan": -0.14,
                "auto": {
                    "grt": {"points": pts_list([(60, 0.35), (128, 0.88), (180, 0.45), (362, 0.85)])},
                },
                "patch": {
                    "extends": "synthdrum-dfam",
                    "synth": {
                        "layers": [{
                            "type": "synthdrum",
                            "synthdrum": {
                                "kind": "dfam",
                                "pitch_env": 0.68,
                                "fm_grit": {"value": 0.30, "mod": [{"src": "auto.grt", "amount": 0.60}]},
                                "decay": 0.60, "snap": 0.64, "drive": 0.58, "spread": 0.68,
                            },
                        }],
                        "amp": "a=1ms d=220ms s=0.18 r=140ms",
                    },
                },
                "score": t_dfam.finish(),
            },
            {
                "name": "synthdrum-machinedrum-idm",
                "gain": "-5.4dB",
                "pan": 0.20,
                "patch": {"extends": "synthdrum-machinedrum"},
                "score": t_md.finish(),
            },
            {
                "name": "synthdrum-norddrum-canopy",
                "gain": "-5.2dB",
                "pan": -0.22,
                "patch": {"extends": "synthdrum-norddrum"},
                "score": t_nord.finish(),
            },
            {
                "name": "synthdrum-tempest-halftime",
                "gain": "-4.8dB",
                "pan": 0.14,
                "patch": {"extends": "synthdrum-tempest"},
                "score": t_temp.finish(),
            },
            {
                "name": "synthdrum-pulsar23-sub",
                "gain": "-4.8dB",
                "pan": 0.08,
                "patch": {"extends": "synthdrum-pulsar23"},
                "score": t_puls.finish(),
            },

            # --- 4. FOUNDATION ---
            {
                "name": "bass-b15",
                "gain": "-2.4dB",
                "pan": 0.0,
                "patch": {
                    "extends": "bassamp-b15",
                    "fx": [
                        "bassamp kind=b15 drive=0.40 tone=0.52 punch=0.60 cab=0.84 spread=0.20 mix=0.92",
                    ],
                },
                "score": t_bass.finish(),
            },
            {
                "name": "kit-tr909",
                "gain": "-2.2dB",
                "pan": 0.0,
                "patch": {
                    "extends": "drumbox-tr909",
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
