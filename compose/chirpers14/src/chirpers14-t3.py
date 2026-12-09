#!/usr/bin/env python3
"""Generate chirpers14-t3 v18 — F# Lydian Canopy (live z113 pin 6ae9031b: bowedlyre, lofibox, chorusbox, boostbox, templereed).

Keeps chirpers14-t3's 440-beat (224.0 s) F# Lydian Canopy 2:4:3 metric-modulation form
(80 bpm 5/4 -> 160 bpm 4/4 DnB with 12-bar halftime bridge -> 120 bpm 7/8 A Lydian ->
hushed 5/4 valley -> 160 bpm 4/4 faithful return -> unified 25-beat 5/4 coda) while showcasing
ALL 25 newly live z113 modes:
  - `bowedlyre-*` x5 (`talharpa`, `jouhikko`, `crwth`, `rebec`, `cretanlyra`)
  - All 5 inline `lofibox` tape/vinyl processors (`shallowwater`, `genloss`, `warpedvinyl`, `deco`,
    `sp303`) with live `wobble`/`age` automation
  - All 5 inline `chorusbox` BBD stereo choruses (`ce2`, `dc2`, `smallclone`, `polychorus`, `sch1`)
  - All 5 inline `boostbox` clean boosts & EQ pedals (`lpb1`, `microamp`, `fa1`, `ge7`, `superhardon`)
  - All 5 inline `templereed` sacred double-reed, triple-pipe & bamboo winds (`nadaswaram`,
    `launeddas`, `pungi`, `taepyeongso`, `suling`) with live `bite` automation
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
B_END = 440     # 6 bars of 5/4 @ 80 bpm (coda; last note <= 435b)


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
    # 1. LOFIBOX x4 + CHORUSBOX x4 + BOOSTBOX x4 ON GUITARS
    #    (5th lofibox sp303 on yunost; 5th chorusbox sch1 on cretanlyra; 5th boostbox lpb1 on bass)
    # ------------------------------------------------------------------
    t_g1 = Lane()  # S1 5/4 canopy chords, S4 hushed valley & S6 coda (Gen Loss + DC-2 + FA-1)
    t_g2 = Lane()  # S2 halftime bridge, S3 7/8 & S4 valley (Warped Vinyl + Small Clone + Micro Amp)
    t_g3 = Lane()  # S2 DnB lead hook & S5 return (Shallow Water live wobble + CE-2 + Super Hard On)
    t_g4 = Lane()  # S2 DnB wall + S3 7/8 + S5 return (Deco live age + Polychorus + GE-7)

    for bar in range(0, 12, 2):
        b0 = B_S1 + bar * 5
        t_g1.seek(b0)
        t_g1.add(lyd_ch[(bar // 2) % 4], 9.2, 0.70 if bar < 6 else 0.76)
    for bar in range(6):
        t_g1.seek(B_S4 + bar * 5)
        t_g1.add(lyd_ch[bar % 4], 4.2, 0.24)
    t_g1.seek(B_S6)
    t_g1.add("F#3,A#3,C#4,E#4", 25.0, 0.44)

    for bar in range(18, 30):
        b0 = B_S2 + bar * 4
        t_g2.seek(b0)
        t_g2.add(lyd_ch[(bar // 2) % 4], 1.75, 0.74)
        t_g2.seek(b0 + 2.5)
        t_g2.add(lyd_ch[(bar // 2) % 4], 1.25, 0.66)
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        t_g2.seek(b0)
        t_g2.add(alyd_ch[(bar // 2) % 4], 1.5, 0.72)
        t_g2.seek(b0 + 2.0)
        t_g2.add(alyd_ch[(bar // 2) % 4], 1.25, 0.64)
    for bar in range(0, 6, 2):
        t_g2.seek(B_S4 + bar * 5)
        t_g2.add(lyd_ch[bar % 4], 8.0, 0.22)

    dnb_lead = [
        ("C#5", 1.25, 0.86), ("D#5", 0.75, 0.80), ("F#5", 1.50, 0.88), ("E#5", 0.50, 0.78),
        ("C#5", 1.25, 0.84), ("B#4", 0.75, 0.78), ("A#4", 2.00, 0.82),
        ("G#4", 1.25, 0.84), ("A#4", 0.75, 0.78), ("C#5", 1.50, 0.88), ("D#5", 0.50, 0.82),
        ("C#5", 1.25, 0.86), ("A#4", 0.75, 0.80), ("F#4", 2.00, 0.84),
    ]
    for rep in range(4):
        t_g3.seek(B_S2 + rep * 16)
        for p, d, v in dnb_lead:
            t_g3.add(p, d, v)
    for rep in range(2):
        t_g3.seek(B_S2 + 120 + rep * 16)
        for p, d, v in dnb_lead:
            t_g3.add(p, d, v)
    for rep in range(3):
        t_g3.seek(B_S5 + rep * 16)
        for p, d, v in dnb_lead:
            t_g3.add(p, d, v)

    for bar in range(40):
        b0 = B_S2 + bar * 4
        ch = lyd_ch[(bar // 2) % 4]
        t_g4.seek(b0)
        if 18 <= bar < 30:
            t_g4.add(ch, 3.6, 0.58)
        else:
            t_g4.add(ch, 1.5, 0.76)
            t_g4.seek(b0 + 2.25)
            t_g4.add(ch, 1.25, 0.68)
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        r = ["A2,E3", "B2,F#3", "F#2,C#3", "E2,B2"][(bar // 2) % 4]
        t_g4.seek(b0 + 0.75)
        t_g4.add(r, 0.50, 0.72)
        t_g4.seek(b0 + 2.25)
        t_g4.add(r, 0.50, 0.68)
    for bar in range(12):
        b0 = B_S5 + bar * 4
        ch = lyd_ch[(bar // 2) % 4]
        t_g4.seek(b0)
        t_g4.add(ch, 1.5, 0.78)
        t_g4.seek(b0 + 2.25)
        t_g4.add(ch, 1.25, 0.70)

    # ------------------------------------------------------------------
    # 2. ALL 5 BOWEDLYRE PATCHES (talharpa, jouhikko, crwth, rebec, cretanlyra + SCH-1)
    # ------------------------------------------------------------------
    t_rebec = Lane()     # S1 5/4 canopy theme & S6 coda
    t_jouhikko = Lane()  # S3 7/8 A-Lydian galloping folk-fiddle dance
    t_crwth = Lane()     # S1, S4 valley & S6 cavernous flat-bridge bass foundation
    t_cretan = Lane()    # S2 halftime bridge, S3 7/8 & S4 valley Aegean swell (+ SCH-1)
    t_talharpa = Lane()  # S1 5/4 drone, S4 valley & S6 coda Nordic horsehair bloom

    canopy_phrase = [
        ("F#4", 2.0, 0.72), ("A#4", 1.5, 0.74), ("C#5", 1.5, 0.78),
        ("B#4", 2.0, 0.72), ("A#4", 1.5, 0.70), ("G#4", 1.5, 0.68),
        ("F#4", 2.5, 0.74), ("E#4", 1.0, 0.66), ("C#4", 1.5, 0.68),
        ("D#4", 2.0, 0.70), ("F#4", 3.0, 0.74),
    ]
    for rep in range(3):
        t_rebec.seek(B_S1 + rep * 20)
        for p, d, v in canopy_phrase:
            t_rebec.add(p, d, v)
    t_rebec.seek(B_S6)
    for p, d, v in [("F#4", 5.0, 0.54), ("A#4", 4.0, 0.50), ("C#5", 5.0, 0.48), ("A#4", 4.0, 0.44), ("F#4", 7.0, 0.40)]:
        t_rebec.add(p, d, v)

    gallop_78 = [
        ("A3", 0.75, 0.76), ("B3", 0.75, 0.72), ("C#4", 1.0, 0.80), ("D#4", 1.0, 0.82),
        ("E4", 0.75, 0.80), ("D#4", 0.75, 0.74), ("C#4", 1.0, 0.76), ("A3", 1.0, 0.72),
        ("B3", 0.75, 0.74), ("C#4", 0.75, 0.76), ("E4", 1.0, 0.82), ("F#4", 1.0, 0.84),
        ("E4", 0.75, 0.78), ("C#4", 0.75, 0.74), ("A3", 2.0, 0.76),
    ]
    for rep in range(8):
        t_jouhikko.seek(B_S3 + rep * 14)
        for p, d, v in gallop_78:
            t_jouhikko.add(p, d, v)

    for bar in range(0, 12, 2):
        t_crwth.seek(B_S1 + bar * 5)
        t_crwth.add(["F#2", "G#2", "D#2", "C#2"][(bar // 2) % 4], 9.2, 0.66)
    for bar in range(6):
        t_crwth.seek(B_S4 + bar * 5)
        t_crwth.add(["F#2", "G#2", "D#2", "C#2"][bar % 4], 4.4, 0.22)
    t_crwth.seek(B_S6)
    t_crwth.add("F#2", 25.0, 0.42)

    for bar in range(18, 30, 2):
        t_cretan.seek(B_S2 + bar * 4)
        for p, d, v in [("F#4", 2.0, 0.64), ("A#4", 2.0, 0.66), ("C#5", 2.0, 0.68), ("G#4", 2.0, 0.62)]:
            t_cretan.add(p, d, v)
    for bar in range(1, 32, 4):
        b0 = B_S3 + bar * 3.5
        t_cretan.seek(b0)
        for p, d, v in [("E4", 1.0, 0.64), ("F#4", 0.75, 0.66), ("A4", 1.75, 0.70), ("G#4", 1.5, 0.64), ("E4", 2.0, 0.62)]:
            t_cretan.add(p, d, v)
    for bar in range(0, 6, 2):
        t_cretan.seek(B_S4 + bar * 5 + 1.5)
        t_cretan.add(["C#5", "A#4", "F#4"][bar // 2], 7.5, 0.22)

    for bar in range(0, 12, 2):
        t_talharpa.seek(B_S1 + bar * 5)
        t_talharpa.add(["F#3,C#4", "G#3,D#4", "D#3,A#3", "C#3,G#3"][(bar // 2) % 4], 8.8, 0.52)
    for bar in range(0, 6, 3):
        t_talharpa.seek(B_S4 + bar * 5)
        t_talharpa.add(["F#3,C#4", "D#3,A#3"][bar // 3], 14.0, 0.22)
    t_talharpa.seek(B_S6)
    t_talharpa.add("F#3,C#4", 25.0, 0.38)

    # ------------------------------------------------------------------
    # 3. ALL 5 INLINE TEMPLEREED WINDS (nadaswaram, launeddas, pungi, taepyeongso, suling)
    # ------------------------------------------------------------------
    t_nadas = Lane()   # S2 DnB & S5 Carnatic double-reed drive (live bite)
    t_laune = Lane()   # S2 halftime bridge & S5 triple-pipe drone pulse
    t_pungi = Lane()   # S2 DnB, S3 7/8 & S5 gourd-reed accents
    t_taepy = Lane()   # S1 5/4 & S3 7/8 conical temple reed choral bloom
    t_suling = Lane()  # S4 hushed valley & S6 coda airy bamboo halo

    for bar in range(0, 40, 2):
        if 18 <= bar < 30:
            continue
        t_nadas.seek(B_S2 + bar * 4)
        t_nadas.add(["F#4", "G#4", "D#4", "C#4"][(bar // 2) % 4], 7.2, 0.56)
    for bar in range(0, 12, 2):
        t_nadas.seek(B_S5 + bar * 4)
        t_nadas.add(["F#4", "G#4", "D#4", "C#4"][(bar // 2) % 4], 7.2, 0.58)

    for bar in range(18, 30):
        b0 = B_S2 + bar * 4
        r = ["F#3", "G#3", "D#3", "C#3"][(bar // 2) % 4]
        t_laune.seek(b0)
        t_laune.add(r, 1.8, 0.72)
        t_laune.seek(b0 + 2.0)
        t_laune.add("C#4", 1.4, 0.66)
    for bar in range(12):
        b0 = B_S5 + bar * 4
        t_laune.seek(b0 + 2.0)
        t_laune.add("C#4", 0.5, 0.64)

    for bar in range(40):
        if 18 <= bar < 30:
            continue
        b0 = B_S2 + bar * 4
        for off, p, v in [(0.5, "C#4", 0.64), (1.75, "F#4", 0.70), (2.75, "D#4", 0.60), (3.5, "G#4", 0.72)]:
            t_pungi.seek(b0 + off)
            t_pungi.add(p, 0.24, v)
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        for off, p, v in [(0.75, "E4", 0.64), (1.75, "A4", 0.68), (2.75, "C#4", 0.60)]:
            t_pungi.seek(b0 + off)
            t_pungi.add(p, 0.24, v)
    for bar in range(12):
        b0 = B_S5 + bar * 4
        for off, p, v in [(0.5, "C#4", 0.66), (1.75, "F#4", 0.72), (2.75, "D#4", 0.62), (3.5, "G#4", 0.74)]:
            t_pungi.seek(b0 + off)
            t_pungi.add(p, 0.24, v)

    for bar in range(0, 12, 4):
        t_taepy.seek(B_S1 + bar * 5 + 1.0)
        t_taepy.add(["A#4,C#5", "B#4,D#5", "F#4,A#4"][bar // 4], 16.0, 0.44)
    for bar in range(0, 32, 4):
        t_taepy.seek(B_S3 + bar * 3.5)
        t_taepy.add(["C#5,E5", "D#5,F#5", "A4,C#5", "G#4,B4"][(bar // 4) % 4], 12.5, 0.46)

    for bar in range(0, 6, 3):
        t_suling.seek(B_S4 + bar * 5 + 1.0)
        t_suling.add(["A#4", "G#4"][bar // 3], 13.0, 0.24)
    t_suling.seek(B_S6)
    t_suling.add("F#4", 25.0, 0.38)

    # ------------------------------------------------------------------
    # 4. SUPPORTING PLUCK & SYNTH TEXTURE (ARCHIPELAGO x4 + YUNOST WITH 5TH LOFIBOX SP303)
    # ------------------------------------------------------------------
    t_sasando = Lane()
    t_kacapi = Lane()
    t_hasapi = Lane()
    t_trung = Lane()
    t_yunost = Lane()

    for bar in range(12):
        b0 = B_S1 + bar * 5
        arp = [
            ["F#4", "A#4", "C#5", "E#5", "C#5"],
            ["G#4", "B#4", "D#5", "F#5", "D#5"],
            ["D#4", "F#4", "A#4", "C#5", "A#4"],
            ["C#4", "E#4", "G#4", "B#4", "G#4"],
        ][bar % 4]
        for i, p in enumerate(arp):
            t_sasando.seek(b0 + i)
            t_sasando.add(p, 0.85, 0.66 if i == 0 else 0.56)
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        arp = [
            ["A4", "C#5", "E5", "G#5"],
            ["B4", "D#5", "F#5", "A5"],
            ["F#4", "A4", "C#5", "E5"],
            ["E4", "G#4", "B4", "D#5"],
        ][(bar // 2) % 4]
        for i, off in enumerate([0.0, 0.75, 1.75, 2.50]):
            t_sasando.seek(b0 + off)
            t_sasando.add(arp[i], 0.65, 0.68 if i == 0 else 0.58)

    for bar in range(12):
        b0 = B_S1 + bar * 5
        seq = [["C#4", "F#4", "A#4"], ["D#4", "G#4", "B#4"], ["A#3", "D#4", "F#4"], ["G#3", "C#4", "E#4"]][bar % 4]
        for i, off in enumerate([0.5, 2.0, 3.75]):
            t_kacapi.seek(b0 + off)
            t_kacapi.add(seq[i], 0.55, 0.62)
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        seq = ["A3", "C#4", "E4", "F#4"]
        t_kacapi.seek(b0 + 0.5)
        t_kacapi.add(seq[bar % 4], 0.45, 0.62)
        t_kacapi.seek(b0 + 2.25)
        t_kacapi.add(seq[(bar + 2) % 4], 0.45, 0.58)
    for bar in range(5):
        b0 = B_S6 + bar * 5
        t_kacapi.seek(b0)
        t_kacapi.add(["F#4", "A#4", "C#5", "A#4", "F#4"][bar], 4.8, 0.44)

    for bar in range(40):
        if 18 <= bar < 30:
            continue
        b0 = B_S2 + bar * 4
        notes = ["F#4", "A#4", "C#5", "D#5"]
        for i, off in enumerate([0.25, 1.25, 2.0, 3.25]):
            t_hasapi.seek(b0 + off)
            t_hasapi.add(notes[(bar + i) % 4], 0.35, 0.68)
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        notes = ["A4", "C#5", "D#5", "E5"]
        for i, off in enumerate([0.5, 1.25, 2.25]):
            t_hasapi.seek(b0 + off)
            t_hasapi.add(notes[(bar + i) % 4], 0.35, 0.66)
    for bar in range(12):
        b0 = B_S5 + bar * 4
        notes = ["F#4", "A#4", "C#5", "D#5"]
        for i, off in enumerate([0.25, 1.25, 2.0, 3.25]):
            t_hasapi.seek(b0 + off)
            t_hasapi.add(notes[(bar + i) % 4], 0.35, 0.70)

    for bar in range(1, 32, 2):
        b0 = B_S3 + bar * 3.5
        t_trung.seek(b0 + 0.75)
        t_trung.add(["E5", "F#5", "A5", "G#5"][(bar // 2) % 4], 0.65, 0.60)
    for rep in range(3):
        t_trung.seek(B_S5 + rep * 16 + 8.0)
        for p, d, v in [("C#5", 1.0, 0.62), ("D#5", 1.0, 0.64), ("F#5", 2.0, 0.66), ("C#5", 2.0, 0.58)]:
            t_trung.add(p, d, v)

    for bar in range(0, 6, 3):
        t_yunost.seek(B_S4 + bar * 5 + 1.0)
        t_yunost.add(["A#4,E#5", "G#4,C#5"][bar // 3], 13.0, 0.22)
    t_yunost.seek(B_S6)
    t_yunost.add("F#4,A#4,C#5", 25.0, 0.36)

    # ------------------------------------------------------------------
    # 5. FOUNDATION: CANOPY BASS (+ 5TH BOOSTBOX LPB-1) + TR-909 KIT (SILENT IN S1, S4, S6)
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
        if 18 <= bar < 30:
            hits = [(0.0, "C2", 0.94), (1.0, "F#4", 0.52), (2.0, "D3", 0.92), (3.0, "F#4", 0.56), (3.5, "C2", 0.74)]
        else:
            hits = [
                (0.00, "C2", 0.98), (0.50, "F#4", 0.56), (1.00, "D3", 0.94), (1.50, "F#4", 0.52),
                (1.75, "D3", 0.52), (2.25, "F#4", 0.56), (2.50, "C2", 0.92), (3.00, "D3", 0.96),
                (3.50, "A4", 0.64), (3.75, "F#4", 0.48),
            ]
        for off, p, v in hits:
            t_kit.seek(b0 + off)
            t_kit.add(p, 0.20, v)
    for bar in range(32):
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
            "title": "F# Lydian Canopy — Bowed Lyres, Temple Reeds, Lo-Fi Tape & BBD Choruses",
            "artist": "chirpers",
            "album": "Demo Tape",
            "track": 3,
        },
        "about": (
            "Demo Tape t3 v18 (live z113 pin 6ae9031b): keeps t3's 440-beat (224.0 s) F# Lydian "
            "Canopy 2:4:3 metric-modulation form (80 bpm 5/4 -> 160 bpm 4/4 DnB + halftime bridge -> "
            "120 bpm 7/8 A Lydian -> hushed 5/4 valley -> 160 bpm 4/4 return -> unified 25-beat 5/4 "
            "coda) while showcasing all 25 newly live z113 modes (bowedlyre-* x5, lofibox x5 with "
            "live wobble/age automation, chorusbox x5, boostbox x5, and templereed x5 with live "
            "bite automation)."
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
            # --- 1. LOFIBOX x4 + CHORUSBOX x4 + BOOSTBOX x4 ---
            {
                "name": "canopy-genloss-dc2-fa1",
                "gain": "-5.4dB",
                "pan": -0.22,
                "patch": {
                    "extends": "eguitar-lespaul",
                    "fx": [
                        "boostbox kind=fa1 boost=0.48 mid=0.52 treble=0.66 lowcut=0.30 spread=0.66 mix=0.84",
                        "chorusbox kind=dc2 rate=0.38 depth=0.70 tone=0.66 color=0.44 spread=0.84 mix=0.78",
                        "lofibox kind=genloss wobble=0.54 age=0.50 tone=0.64 noise=0.14 spread=0.74 mix=0.80",
                    ],
                },
                "score": t_g1.finish(),
            },
            {
                "name": "bridge-warpedvinyl-smallclone-microamp",
                "gain": "-5.4dB",
                "pan": -0.24,
                "patch": {
                    "extends": "eguitar-tele",
                    "fx": [
                        "boostbox kind=microamp boost=0.50 mid=0.54 treble=0.64 lowcut=0.24 spread=0.64 mix=0.84",
                        "chorusbox kind=smallclone rate=0.46 depth=0.72 tone=0.62 color=0.48 spread=0.80 mix=0.76",
                        "lofibox kind=warpedvinyl wobble=0.58 age=0.46 tone=0.68 noise=0.12 spread=0.72 mix=0.80",
                    ],
                },
                "score": t_g2.finish(),
            },
            {
                "name": "dnb-shallowwater-ce2-sho",
                "gain": "-5.0dB",
                "pan": -0.14,
                "auto": {"wob": {"points": pts_list([(60, 0.30), (132, 0.80), (220, 0.38), (362, 0.84)])}},
                "patch": {
                    "extends": "eguitar-strat",
                    "fx": [
                        "boostbox kind=superhardon boost=0.52 mid=0.56 treble=0.68 lowcut=0.26 spread=0.64 mix=0.86",
                        "chorusbox kind=ce2 rate=0.42 depth=0.64 tone=0.64 color=0.46 spread=0.80 mix=0.76",
                        {
                            "type": "lofibox", "kind": "shallowwater",
                            "wobble": {"value": 0.32, "mod": [{"src": "auto.wob", "amount": 0.50}]},
                            "age": 0.48, "tone": 0.70, "noise": 0.14, "spread": 0.72, "mix": 0.82,
                        },
                    ],
                },
                "score": t_g3.finish(),
            },
            {
                "name": "dnb-deco-polychorus-ge7",
                "gain": "-5.4dB",
                "pan": 0.20,
                "auto": {"age": {"points": pts_list([(60, 0.34), (180, 0.82), (362, 0.52)])}},
                "patch": {
                    "extends": "eguitar-es335",
                    "fx": [
                        "boostbox kind=ge7 boost=0.54 mid=0.62 treble=0.60 lowcut=0.28 spread=0.62 mix=0.86",
                        "chorusbox kind=polychorus rate=0.50 depth=0.68 tone=0.64 color=0.52 spread=0.82 mix=0.74",
                        {
                            "type": "lofibox", "kind": "deco",
                            "wobble": 0.48,
                            "age": {"value": 0.36, "mod": [{"src": "auto.age", "amount": 0.46}]},
                            "tone": 0.72, "noise": 0.12, "spread": 0.74, "mix": 0.84,
                        },
                    ],
                },
                "score": t_g4.finish(),
            },

            # --- 2. BOWEDLYRE x5 (+ 5TH CHORUSBOX SCH-1) ---
            {"name": "canopy-bowedlyre-rebec", "gain": "-5.2dB", "pan": 0.16, "patch": {"extends": "bowedlyre-rebec"}, "score": t_rebec.finish()},
            {"name": "gallop-bowedlyre-jouhikko", "gain": "-5.4dB", "pan": -0.18, "patch": {"extends": "bowedlyre-jouhikko"}, "score": t_jouhikko.finish()},
            {"name": "canopy-bowedlyre-crwth", "gain": "-4.8dB", "pan": 0.0, "patch": {"extends": "bowedlyre-crwth"}, "score": t_crwth.finish()},
            {
                "name": "bridge-bowedlyre-cretanlyra-sch1",
                "gain": "-5.6dB",
                "pan": -0.12,
                "patch": {
                    "extends": "bowedlyre-cretanlyra",
                    "fx": ["chorusbox kind=sch1 rate=0.40 depth=0.66 tone=0.68 color=0.46 spread=0.82 mix=0.76"],
                },
                "score": t_cretan.finish(),
            },
            {"name": "canopy-bowedlyre-talharpa", "gain": "-5.8dB", "pan": -0.20, "patch": {"extends": "bowedlyre-talharpa"}, "score": t_talharpa.finish()},

            # --- 3. TEMPLEREED x5 (INLINE WITH LIVE BITE AUTOMATION) ---
            {
                "name": "dnb-templereed-nadaswaram",
                "gain": "-6.0dB",
                "pan": -0.16,
                "auto": {"bt": {"points": pts_list([(60, 0.34), (180, 0.86), (362, 0.54)])}},
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "templereed",
                            "templereed": {
                                "kind": "nadaswaram", "bore": 0.72, "hall": 0.46, "spread": 0.70,
                                "breath": 0.44,
                                "bite": {"value": 0.38, "mod": [{"src": "auto.bt", "amount": 0.48}]},
                                "drone": 0.48,
                            },
                        }],
                        "amp": "a=10ms d=160ms s=0.86 r=140ms",
                    },
                },
                "score": t_nadas.finish(),
            },
            {
                "name": "bridge-templereed-launeddas",
                "gain": "-5.6dB",
                "pan": 0.08,
                "patch": {"synth": {"layers": [{"type": "templereed", "templereed": {"kind": "launeddas", "bore": 0.70, "hall": 0.46, "spread": 0.74, "breath": 0.42, "bite": 0.58, "drone": 0.56}}], "amp": "a=10ms d=150ms s=0.86 r=130ms"}},
                "score": t_laune.finish(),
            },
            {
                "name": "dnb-templereed-pungi",
                "gain": "-5.8dB",
                "pan": 0.18,
                "patch": {"synth": {"layers": [{"type": "templereed", "templereed": {"kind": "pungi", "bore": 0.74, "hall": 0.44, "spread": 0.68, "breath": 0.46, "bite": 0.56, "drone": 0.60}}], "amp": "a=10ms d=150ms s=0.84 r=130ms"}},
                "score": t_pungi.finish(),
            },
            {
                "name": "canopy-templereed-taepyeongso",
                "gain": "-6.2dB",
                "pan": -0.14,
                "patch": {"synth": {"layers": [{"type": "templereed", "templereed": {"kind": "taepyeongso", "bore": 0.72, "hall": 0.48, "spread": 0.72, "breath": 0.48, "bite": 0.62, "drone": 0.40}}], "amp": "a=14ms d=180ms s=0.88 r=180ms"}},
                "score": t_taepy.finish(),
            },
            {
                "name": "valley-templereed-suling",
                "gain": "-5.8dB",
                "pan": 0.12,
                "patch": {"synth": {"layers": [{"type": "templereed", "templereed": {"kind": "suling", "bore": 0.68, "hall": 0.52, "spread": 0.72, "breath": 0.52, "bite": 0.44, "drone": 0.34}}], "amp": "a=18ms d=220ms s=0.88 r=220ms"}},
                "score": t_suling.finish(),
            },

            # --- 4. PLUCK & SYNTH COLOR (ARCHIPELAGO x4 + YUNOST WITH 5TH LOFIBOX SP303) ---
            {"name": "canopy-archipelago-sasando", "gain": "-5.6dB", "pan": 0.24, "patch": {"synth": {"layers": [{"type": "archipelago", "archipelago": {"kind": "sasando", "sustain": 0.80, "hall": 0.48, "spread": 0.74, "pluck": 0.68, "body": 0.74, "shimmer": 0.72}}], "amp": "a=2ms d=200ms s=0.86 r=180ms"}}, "score": t_sasando.finish()},
            {"name": "canopy-archipelago-kacapi", "gain": "-5.6dB", "pan": -0.18, "patch": {"synth": {"layers": [{"type": "archipelago", "archipelago": {"kind": "kacapi", "sustain": 0.82, "hall": 0.50, "spread": 0.72, "pluck": 0.62, "body": 0.76, "shimmer": 0.68}}], "amp": "a=3ms d=220ms s=0.88 r=200ms"}}, "score": t_kacapi.finish()},
            {"name": "dnb-archipelago-hasapi", "gain": "-5.8dB", "pan": -0.24, "patch": {"synth": {"layers": [{"type": "archipelago", "archipelago": {"kind": "hasapi", "sustain": 0.72, "hall": 0.44, "spread": 0.68, "pluck": 0.70, "body": 0.70, "shimmer": 0.60}}], "amp": "a=2ms d=180ms s=0.84 r=160ms"}}, "score": t_hasapi.finish()},
            {"name": "dance-archipelago-trung", "gain": "-6.0dB", "pan": 0.24, "patch": {"synth": {"layers": [{"type": "archipelago", "archipelago": {"kind": "trung", "sustain": 0.66, "hall": 0.46, "spread": 0.72, "pluck": 0.74, "body": 0.72, "shimmer": 0.64}}], "amp": "a=2ms d=160ms s=0.82 r=140ms"}}, "score": t_trung.finish()},
            {
                "name": "valley-eastbloc-yunost-sp303",
                "gain": "-6.0dB",
                "pan": 0.12,
                "patch": {
                    "synth": {"layers": [{"type": "eastbloc", "eastbloc": {"kind": "yunost", "detune": 0.58, "sub": 0.34, "spread": 0.78, "cutoff": 0.68, "res": 0.36, "grit": 0.36}}], "amp": "a=24ms d=240ms s=0.88 r=240ms"},
                    "fx": ["lofibox kind=sp303 wobble=0.44 age=0.58 tone=0.68 noise=0.14 spread=0.76 mix=0.84"],
                },
                "score": t_yunost.finish(),
            },

            # --- 5. FOUNDATION (5TH BOOSTBOX LPB-1 ON BASS + TR-909 KIT) ---
            {
                "name": "canopy-bass-lpb1",
                "gain": "-2.6dB",
                "pan": 0.0,
                "patch": {
                    "extends": "bassamp-b15",
                    "fx": ["boostbox kind=lpb1 boost=0.52 mid=0.50 treble=0.48 lowcut=0.12 spread=0.24 mix=0.84"],
                },
                "score": t_bass.finish(),
            },
            {"name": "canopy-kit-tr909", "gain": "-2.4dB", "pan": 0.0, "patch": {"extends": "drumbox-tr909"}, "score": t_kit.finish()},
        ],
        "master": {
            "gain": "0.0dB",
            "fx": [
                "gain gain=-3.0dB",
                "filter kind=hp cutoff=28Hz",
                "filter kind=lowshelf cutoff=280Hz gain=5.4dB",
                "filter kind=peak cutoff=2600Hz q=0.65 gain=-3.4dB",
                "filter kind=highshelf cutoff=5400Hz gain=-5.0dB",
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
