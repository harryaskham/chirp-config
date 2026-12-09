#!/usr/bin/env python3
"""Generate chirpers14-t3 v17 — F# Lydian Canopy (live z112 pin 01b223ec: worldbrass, cabsim, eastbloc, archipelago, panbox).

Keeps chirpers14-t3's 440-beat (224.0 s) F# Lydian Canopy 2:4:3 metric-modulation form
(80 bpm 5/4 -> 160 bpm 4/4 DnB with 12-bar halftime bridge -> 120 bpm 7/8 A Lydian ->
hushed 5/4 valley -> 160 bpm 4/4 faithful return -> transfigured 5/4 coda) while showcasing
ALL 25 newly live z112 modes:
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
    # 1. CABSIM x4 + PANBOX x4 ON GUITARS (ampeg810 on bass, wobulator on yunost)
    # ------------------------------------------------------------------
    t_jensen = Lane()     # S1 5/4 canopy chords, S4 hushed valley & S6 coda (Jensen 1x12 + Seek-Trem)
    t_blue212 = Lane()    # S2 halftime bridge, S3 7/8 & S4 valley (Vox Blue 2x12 + SL-20 slicer)
    t_greenback = Lane()  # S2 DnB lead hook & S5 return (Greenback 4x12 live mic_pos + PN-2)
    t_recto = Lane()      # S2 DnB wall chords & riff + S3 7/8 + S5 return (Recto 4x12 + Hummingbird)

    for bar in range(0, 12, 2):
        b0 = B_S1 + bar * 5
        t_jensen.seek(b0)
        t_jensen.add(lyd_ch[(bar // 2) % 4], 9.2, 0.70 if bar < 6 else 0.76)
    for bar in range(6):
        t_jensen.seek(B_S4 + bar * 5)
        t_jensen.add(lyd_ch[bar % 4], 4.2, 0.24)
    t_jensen.seek(B_S6)
    t_jensen.add("F#3,A#3,C#4,E#4", 25.0, 0.44)

    for bar in range(18, 30):
        b0 = B_S2 + bar * 4
        t_blue212.seek(b0)
        t_blue212.add(lyd_ch[(bar // 2) % 4], 1.75, 0.74)
        t_blue212.seek(b0 + 2.5)
        t_blue212.add(lyd_ch[(bar // 2) % 4], 1.25, 0.66)
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        t_blue212.seek(b0)
        t_blue212.add(alyd_ch[(bar // 2) % 4], 1.5, 0.72)
        t_blue212.seek(b0 + 2.0)
        t_blue212.add(alyd_ch[(bar // 2) % 4], 1.25, 0.64)
    for bar in range(0, 6, 2):
        t_blue212.seek(B_S4 + bar * 5)
        t_blue212.add(lyd_ch[bar % 4], 8.0, 0.22)

    dnb_lead = [
        ("C#5", 1.25, 0.86), ("D#5", 0.75, 0.80), ("F#5", 1.50, 0.88), ("E#5", 0.50, 0.78),
        ("C#5", 1.25, 0.84), ("B#4", 0.75, 0.78), ("A#4", 2.00, 0.82),
        ("G#4", 1.25, 0.84), ("A#4", 0.75, 0.78), ("C#5", 1.50, 0.88), ("D#5", 0.50, 0.82),
        ("C#5", 1.25, 0.86), ("A#4", 0.75, 0.80), ("F#4", 2.00, 0.84),
    ]
    for rep in range(4):
        t_greenback.seek(B_S2 + rep * 16)
        for p, d, v in dnb_lead:
            t_greenback.add(p, d, v)
    for rep in range(2):
        t_greenback.seek(B_S2 + 120 + rep * 16)
        for p, d, v in dnb_lead:
            t_greenback.add(p, d, v)
    for rep in range(3):
        t_greenback.seek(B_S5 + rep * 16)
        for p, d, v in dnb_lead:
            t_greenback.add(p, d, v)

    for bar in range(40):
        b0 = B_S2 + bar * 4
        ch = lyd_ch[(bar // 2) % 4]
        t_recto.seek(b0)
        if 18 <= bar < 30:
            t_recto.add(ch, 3.6, 0.58)
        else:
            t_recto.add(ch, 1.5, 0.76)
            t_recto.seek(b0 + 2.25)
            t_recto.add(ch, 1.25, 0.68)
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        r = ["A2,E3", "B2,F#3", "F#2,C#3", "E2,B2"][(bar // 2) % 4]
        t_recto.seek(b0 + 0.75)
        t_recto.add(r, 0.50, 0.72)
        t_recto.seek(b0 + 2.25)
        t_recto.add(r, 0.50, 0.68)
    for bar in range(12):
        b0 = B_S5 + bar * 4
        ch = lyd_ch[(bar // 2) % 4]
        t_recto.seek(b0)
        t_recto.add(ch, 1.5, 0.78)
        t_recto.seek(b0 + 2.25)
        t_recto.add(ch, 1.25, 0.70)

    # ------------------------------------------------------------------
    # 2. ALL 5 WORLDBRASS PATCHES (shofar, conch, carnyx, ophicleide, lur)
    # ------------------------------------------------------------------
    t_shofar = Lane()      # S1 5/4 canopy theme & S6 coda
    t_carnyx = Lane()      # S3 7/8 A-Lydian galloping war-horn dance
    t_ophicleide = Lane()  # S1, S4 valley & S6 cavernous conical brass foundation
    t_conch = Lane()       # S2 halftime bridge, S3 7/8 & S4 hushed valley tide swell
    t_lur = Lane()         # S1 5/4 drone, S4 valley & S6 coda Nordic bronze bloom

    canopy_phrase = [
        ("F#4", 2.0, 0.72), ("A#4", 1.5, 0.74), ("C#5", 1.5, 0.78),
        ("B#4", 2.0, 0.72), ("A#4", 1.5, 0.70), ("G#4", 1.5, 0.68),
        ("F#4", 2.5, 0.74), ("E#4", 1.0, 0.66), ("C#4", 1.5, 0.68),
        ("D#4", 2.0, 0.70), ("F#4", 3.0, 0.74),
    ]
    for rep in range(3):
        t_shofar.seek(B_S1 + rep * 20)
        for p, d, v in canopy_phrase:
            t_shofar.add(p, d, v)
    t_shofar.seek(B_S6)
    for p, d, v in [("F#4", 5.0, 0.54), ("A#4", 4.0, 0.50), ("C#5", 5.0, 0.48), ("A#4", 4.0, 0.44), ("F#4", 7.0, 0.40)]:
        t_shofar.add(p, d, v)

    carnyx_78 = [
        ("A3", 0.75, 0.76), ("B3", 0.75, 0.72), ("C#4", 1.0, 0.80), ("D#4", 1.0, 0.82),
        ("E4", 0.75, 0.80), ("D#4", 0.75, 0.74), ("C#4", 1.0, 0.76), ("A3", 1.0, 0.72),
        ("B3", 0.75, 0.74), ("C#4", 0.75, 0.76), ("E4", 1.0, 0.82), ("F#4", 1.0, 0.84),
        ("E4", 0.75, 0.78), ("C#4", 0.75, 0.74), ("A3", 2.0, 0.76),
    ]
    for rep in range(8):
        t_carnyx.seek(B_S3 + rep * 14)
        for p, d, v in carnyx_78:
            t_carnyx.add(p, d, v)

    for bar in range(0, 12, 2):
        t_ophicleide.seek(B_S1 + bar * 5)
        t_ophicleide.add(["F#2", "G#2", "D#2", "C#2"][(bar // 2) % 4], 9.2, 0.66)
    for bar in range(6):
        t_ophicleide.seek(B_S4 + bar * 5)
        t_ophicleide.add(["F#2", "G#2", "D#2", "C#2"][bar % 4], 4.4, 0.22)
    t_ophicleide.seek(B_S6)
    t_ophicleide.add("F#2", 25.0, 0.42)

    for bar in range(18, 30, 2):
        t_conch.seek(B_S2 + bar * 4)
        for p, d, v in [("F#3", 2.0, 0.64), ("A#3", 2.0, 0.66), ("C#4", 2.0, 0.68), ("G#3", 2.0, 0.62)]:
            t_conch.add(p, d, v)
    for bar in range(1, 32, 4):
        b0 = B_S3 + bar * 3.5
        t_conch.seek(b0)
        for p, d, v in [("E3", 1.0, 0.64), ("F#3", 0.75, 0.66), ("A3", 1.75, 0.70), ("G#3", 1.5, 0.64), ("E3", 2.0, 0.62)]:
            t_conch.add(p, d, v)
    for bar in range(0, 6, 2):
        t_conch.seek(B_S4 + bar * 5 + 1.5)
        t_conch.add(["C#4", "A#3", "F#3"][bar // 2], 7.5, 0.22)

    for bar in range(0, 12, 2):
        t_lur.seek(B_S1 + bar * 5)
        t_lur.add(["F#3,C#4", "G#3,D#4", "D#3,A#3", "C#3,G#3"][(bar // 2) % 4], 8.8, 0.52)
    for bar in range(0, 6, 3):
        t_lur.seek(B_S4 + bar * 5)
        t_lur.add(["F#3,C#4", "D#3,A#3"][bar // 3], 14.0, 0.22)
    t_lur.seek(B_S6)
    t_lur.add("F#3,C#4", 25.0, 0.38)

    # ------------------------------------------------------------------
    # 3. ALL 5 INLINE EASTBLOC SOVIET SYNTHS (polivoks, aelita, ritm2, altair, yunost)
    # ------------------------------------------------------------------
    t_polivoks = Lane()  # S2 DnB & S5 snarling Soviet op-amp drive (live cutoff)
    t_aelita = Lane()    # S2 halftime bridge & S5 massive 3-VCO brass unison
    t_ritm2 = Lane()     # S2 DnB, S3 7/8 & S5 lyrical Soviet pulse
    t_altair = Lane()    # S1 5/4 & S3 7/8 towering prog-rock chordal swell
    t_yunost = Lane()    # S4 hushed valley & S6 coda cosmic Wobulator halo

    for bar in range(0, 40, 2):
        if 18 <= bar < 30:
            continue
        t_polivoks.seek(B_S2 + bar * 4)
        t_polivoks.add(["F#3,E#4", "G#3,F#4", "D#3,C#4", "C#3,B#3"][(bar // 2) % 4], 7.2, 0.56)
    for bar in range(0, 12, 2):
        t_polivoks.seek(B_S5 + bar * 4)
        t_polivoks.add(["F#3,E#4", "G#3,F#4", "D#3,C#4", "C#3,B#3"][(bar // 2) % 4], 7.2, 0.58)

    for bar in range(18, 30):
        b0 = B_S2 + bar * 4
        r = ["F#2", "G#2", "D#2", "C#2"][(bar // 2) % 4]
        t_aelita.seek(b0)
        t_aelita.add(r, 1.8, 0.74)
        t_aelita.seek(b0 + 2.0)
        t_aelita.add("C#3", 1.4, 0.68)
    for bar in range(12):
        b0 = B_S5 + bar * 4
        t_aelita.seek(b0 + 2.0)
        t_aelita.add("C#3", 0.5, 0.66)

    for bar in range(40):
        if 18 <= bar < 30:
            continue
        b0 = B_S2 + bar * 4
        for off, p, v in [(0.5, "C#4", 0.66), (1.75, "F#4", 0.72), (2.75, "D#4", 0.62), (3.5, "G#4", 0.74)]:
            t_ritm2.seek(b0 + off)
            t_ritm2.add(p, 0.24, v)
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        for off, p, v in [(0.75, "E4", 0.66), (1.75, "A4", 0.70), (2.75, "C#4", 0.62)]:
            t_ritm2.seek(b0 + off)
            t_ritm2.add(p, 0.24, v)
    for bar in range(12):
        b0 = B_S5 + bar * 4
        for off, p, v in [(0.5, "C#4", 0.68), (1.75, "F#4", 0.74), (2.75, "D#4", 0.64), (3.5, "G#4", 0.76)]:
            t_ritm2.seek(b0 + off)
            t_ritm2.add(p, 0.24, v)

    for bar in range(0, 12, 4):
        t_altair.seek(B_S1 + bar * 5 + 1.0)
        t_altair.add(["A#4,C#5", "B#4,D#5", "F#4,A#4"][bar // 4], 16.0, 0.44)
    for bar in range(0, 32, 4):
        t_altair.seek(B_S3 + bar * 3.5)
        t_altair.add(["C#5,E5", "D#5,F#5", "A4,C#5", "G#4,B4"][(bar // 4) % 4], 12.5, 0.46)

    for bar in range(0, 6, 3):
        t_yunost.seek(B_S4 + bar * 5 + 1.0)
        t_yunost.add(["A#4,E#5", "G#4,C#5"][bar // 3], 13.0, 0.22)
    t_yunost.seek(B_S6)
    t_yunost.add("F#4,A#4,C#5", 25.0, 0.36)

    # ------------------------------------------------------------------
    # 4. ALL 5 INLINE ARCHIPELAGO ISLAND INSTRUMENTS (sasando, kacapi, hasapi, trung, gambang)
    # ------------------------------------------------------------------
    t_sasando = Lane()  # S1 5/4 & S3 7/8 crystalline palm-leaf harp arps
    t_kacapi = Lane()   # S1 5/4, S3 7/8 & S6 boat-zither counter-melody
    t_hasapi = Lane()   # S2 DnB, S3 7/8 & S5 agile Batak boat-lute sparkle
    t_trung = Lane()    # S3 7/8 & S5 bamboo tube xylophone high flourish
    t_gambang = Lane()  # S2 halftime bridge & S5 teak-wood trough bounce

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
            t_sasando.add(p, 0.85, 0.68 if i == 0 else 0.58)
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
            t_sasando.add(arp[i], 0.65, 0.70 if i == 0 else 0.60)

    for bar in range(12):
        b0 = B_S1 + bar * 5
        seq = [["C#4", "F#4", "A#4"], ["D#4", "G#4", "B#4"], ["A#3", "D#4", "F#4"], ["G#3", "C#4", "E#4"]][bar % 4]
        for i, off in enumerate([0.5, 2.0, 3.75]):
            t_kacapi.seek(b0 + off)
            t_kacapi.add(seq[i], 0.55, 0.64)
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        seq = ["A3", "C#4", "E4", "F#4"]
        t_kacapi.seek(b0 + 0.5)
        t_kacapi.add(seq[bar % 4], 0.45, 0.64)
        t_kacapi.seek(b0 + 2.25)
        t_kacapi.add(seq[(bar + 2) % 4], 0.45, 0.60)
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
            t_hasapi.add(notes[(bar + i) % 4], 0.35, 0.70)
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        notes = ["A4", "C#5", "D#5", "E5"]
        for i, off in enumerate([0.5, 1.25, 2.25]):
            t_hasapi.seek(b0 + off)
            t_hasapi.add(notes[(bar + i) % 4], 0.35, 0.68)
    for bar in range(12):
        b0 = B_S5 + bar * 4
        notes = ["F#4", "A#4", "C#5", "D#5"]
        for i, off in enumerate([0.25, 1.25, 2.0, 3.25]):
            t_hasapi.seek(b0 + off)
            t_hasapi.add(notes[(bar + i) % 4], 0.35, 0.72)

    for bar in range(1, 32, 2):
        b0 = B_S3 + bar * 3.5
        t_trung.seek(b0 + 0.75)
        t_trung.add(["E5", "F#5", "A5", "G#5"][(bar // 2) % 4], 0.65, 0.60)
    for rep in range(3):
        t_trung.seek(B_S5 + rep * 16 + 8.0)
        for p, d, v in [("C#5", 1.0, 0.62), ("D#5", 1.0, 0.64), ("F#5", 2.0, 0.66), ("C#5", 2.0, 0.58)]:
            t_trung.add(p, d, v)

    for bar in range(18, 30):
        b0 = B_S2 + bar * 4
        for off, p in [(0.5, "C#4"), (1.5, "F#4"), (2.75, "A#4")]:
            t_gambang.seek(b0 + off)
            t_gambang.add(p, 0.35, 0.68)
    for bar in range(12):
        b0 = B_S5 + bar * 4
        for off, p in [(0.75, "F#4"), (2.25, "C#5")]:
            t_gambang.seek(b0 + off)
            t_gambang.add(p, 0.35, 0.66)

    # ------------------------------------------------------------------
    # 5. FOUNDATION: AMPEG 8x10 CABSIM BASS + TR-909 KIT (SILENT IN S1, S4, S6!)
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
            "title": "F# Lydian Canopy — Ancient Horns, Soviet Synths, Island Resonators & Speaker Cabs",
            "artist": "chirpers",
            "album": "Demo Tape",
            "track": 3,
        },
        "about": (
            "Demo Tape t3 v17 (live z112 pin 01b223ec): keeps t3's 440-beat (224.0 s) F# Lydian "
            "Canopy 2:4:3 metric-modulation form (80 bpm 5/4 -> 160 bpm 4/4 DnB + halftime bridge -> "
            "120 bpm 7/8 A Lydian -> hushed 5/4 valley -> 160 bpm 4/4 return -> 5/4 coda) while "
            "showcasing all 25 newly live z112 modes (worldbrass-* x5, cabsim x5 with live "
            "mic_pos/cone_drive automation, eastbloc x5 with live cutoff automation, archipelago x5, "
            "and panbox x5)."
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
            # --- 1. CABSIM x4 + PANBOX x4 ---
            {
                "name": "canopy-cabsim-jensen112-seektrem",
                "gain": "-5.2dB",
                "pan": -0.22,
                "patch": {
                    "extends": "eguitar-lespaul",
                    "fx": [
                        "cabsim kind=jensen112 mic_pos=0.58 cone_drive=0.42 air=0.48 res=0.60 spread=0.68 mix=0.92",
                        "panbox kind=seektrem rate=0.46 depth=0.62 tone=0.62 shape=0.56 spread=0.76 mix=0.70",
                    ],
                },
                "score": t_jensen.finish(),
            },
            {
                "name": "bridge-cabsim-blue212-sl20",
                "gain": "-5.2dB",
                "pan": -0.24,
                "patch": {
                    "extends": "eguitar-tele",
                    "fx": [
                        "cabsim kind=blue212 mic_pos=0.72 cone_drive=0.48 air=0.46 res=0.62 spread=0.70 mix=0.92",
                        "panbox kind=sl20 rate=0.52 depth=0.68 tone=0.68 shape=0.66 spread=0.80 mix=0.72",
                    ],
                },
                "score": t_blue212.finish(),
            },
            {
                "name": "dnb-cabsim-greenback412-pn2",
                "gain": "-4.8dB",
                "pan": -0.14,
                "auto": {"mic": {"points": pts_list([(60, 0.30), (132, 0.86), (220, 0.42), (362, 0.90)])}},
                "patch": {
                    "extends": "eguitar-strat",
                    "fx": [
                        {
                            "type": "cabsim", "kind": "greenback412",
                            "mic_pos": {"value": 0.34, "mod": [{"src": "auto.mic", "amount": 0.56}]},
                            "cone_drive": 0.56, "air": 0.44, "res": 0.64, "spread": 0.70, "mix": 0.92,
                        },
                        "panbox kind=pn2 rate=0.44 depth=0.64 tone=0.66 shape=0.52 spread=0.78 mix=0.74",
                    ],
                },
                "score": t_greenback.finish(),
            },
            {
                "name": "dnb-cabsim-recto412-hummingbird",
                "gain": "-5.2dB",
                "pan": 0.20,
                "auto": {"drv": {"points": pts_list([(60, 0.36), (180, 0.84), (362, 0.56)])}},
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
                "score": t_recto.finish(),
            },

            # --- 2. WORLDBRASS x5 ---
            {"name": "canopy-worldbrass-shofar", "gain": "-5.0dB", "pan": 0.16, "patch": {"extends": "worldbrass-shofar"}, "score": t_shofar.finish()},
            {"name": "gallop-worldbrass-carnyx", "gain": "-5.2dB", "pan": -0.18, "patch": {"extends": "worldbrass-carnyx"}, "score": t_carnyx.finish()},
            {"name": "canopy-worldbrass-ophicleide", "gain": "-4.6dB", "pan": 0.0, "patch": {"extends": "worldbrass-ophicleide"}, "score": t_ophicleide.finish()},
            {"name": "bridge-worldbrass-conch", "gain": "-5.4dB", "pan": -0.12, "patch": {"extends": "worldbrass-conch"}, "score": t_conch.finish()},
            {"name": "canopy-worldbrass-lur", "gain": "-5.8dB", "pan": -0.20, "patch": {"extends": "worldbrass-lur"}, "score": t_lur.finish()},

            # --- 3. EASTBLOC x5 (+ 5TH PANBOX WOBULATOR) ---
            {
                "name": "dnb-eastbloc-polivoks",
                "gain": "-5.8dB",
                "pan": -0.16,
                "auto": {"cut": {"points": pts_list([(60, 0.32), (180, 0.88), (362, 0.54)])}},
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "eastbloc",
                            "eastbloc": {
                                "kind": "polivoks", "detune": 0.62, "sub": 0.50, "spread": 0.72,
                                "cutoff": {"value": 0.36, "mod": [{"src": "auto.cut", "amount": 0.50}]},
                                "res": 0.54, "grit": 0.62,
                            },
                        }],
                        "amp": "a=8ms d=180ms s=0.86 r=140ms",
                    },
                },
                "score": t_polivoks.finish(),
            },
            {
                "name": "bridge-eastbloc-aelita",
                "gain": "-5.4dB",
                "pan": 0.08,
                "patch": {"synth": {"layers": [{"type": "eastbloc", "eastbloc": {"kind": "aelita", "detune": 0.66, "sub": 0.54, "spread": 0.74, "cutoff": 0.64, "res": 0.42, "grit": 0.48}}], "amp": "a=6ms d=160ms s=0.86 r=140ms"}},
                "score": t_aelita.finish(),
            },
            {
                "name": "dnb-eastbloc-ritm2",
                "gain": "-5.6dB",
                "pan": 0.18,
                "patch": {"synth": {"layers": [{"type": "eastbloc", "eastbloc": {"kind": "ritm2", "detune": 0.48, "sub": 0.58, "spread": 0.68, "cutoff": 0.62, "res": 0.40, "grit": 0.44}}], "amp": "a=5ms d=150ms s=0.84 r=120ms"}},
                "score": t_ritm2.finish(),
            },
            {
                "name": "canopy-eastbloc-altair",
                "gain": "-6.0dB",
                "pan": -0.14,
                "patch": {"synth": {"layers": [{"type": "eastbloc", "eastbloc": {"kind": "altair", "detune": 0.64, "sub": 0.44, "spread": 0.76, "cutoff": 0.60, "res": 0.44, "grit": 0.46}}], "amp": "a=18ms d=220ms s=0.88 r=220ms"}},
                "score": t_altair.finish(),
            },
            {
                "name": "valley-eastbloc-yunost-wobulator",
                "gain": "-6.0dB",
                "pan": 0.12,
                "patch": {
                    "synth": {"layers": [{"type": "eastbloc", "eastbloc": {"kind": "yunost", "detune": 0.58, "sub": 0.34, "spread": 0.78, "cutoff": 0.68, "res": 0.36, "grit": 0.36}}], "amp": "a=24ms d=240ms s=0.88 r=240ms"},
                    "fx": ["panbox kind=wobulator rate=0.36 depth=0.64 tone=0.66 shape=0.46 spread=0.82 mix=0.76"],
                },
                "score": t_yunost.finish(),
            },

            # --- 4. ARCHIPELAGO x5 ---
            {"name": "canopy-archipelago-sasando", "gain": "-5.4dB", "pan": 0.24, "patch": {"synth": {"layers": [{"type": "archipelago", "archipelago": {"kind": "sasando", "sustain": 0.80, "hall": 0.48, "spread": 0.74, "pluck": 0.68, "body": 0.74, "shimmer": 0.72}}], "amp": "a=2ms d=200ms s=0.86 r=180ms"}}, "score": t_sasando.finish()},
            {"name": "canopy-archipelago-kacapi", "gain": "-5.4dB", "pan": -0.18, "patch": {"synth": {"layers": [{"type": "archipelago", "archipelago": {"kind": "kacapi", "sustain": 0.82, "hall": 0.50, "spread": 0.72, "pluck": 0.62, "body": 0.76, "shimmer": 0.68}}], "amp": "a=3ms d=220ms s=0.88 r=200ms"}}, "score": t_kacapi.finish()},
            {"name": "dnb-archipelago-hasapi", "gain": "-5.6dB", "pan": -0.24, "patch": {"synth": {"layers": [{"type": "archipelago", "archipelago": {"kind": "hasapi", "sustain": 0.72, "hall": 0.44, "spread": 0.68, "pluck": 0.70, "body": 0.70, "shimmer": 0.60}}], "amp": "a=2ms d=180ms s=0.84 r=160ms"}}, "score": t_hasapi.finish()},
            {"name": "dance-archipelago-trung", "gain": "-6.0dB", "pan": 0.24, "patch": {"synth": {"layers": [{"type": "archipelago", "archipelago": {"kind": "trung", "sustain": 0.66, "hall": 0.46, "spread": 0.72, "pluck": 0.74, "body": 0.72, "shimmer": 0.64}}], "amp": "a=2ms d=160ms s=0.82 r=140ms"}}, "score": t_trung.finish()},
            {"name": "bridge-archipelago-gambang", "gain": "-5.8dB", "pan": -0.20, "patch": {"synth": {"layers": [{"type": "archipelago", "archipelago": {"kind": "gambang", "sustain": 0.62, "hall": 0.44, "spread": 0.70, "pluck": 0.66, "body": 0.74, "shimmer": 0.58}}], "amp": "a=2ms d=150ms s=0.80 r=130ms"}}, "score": t_gambang.finish()},

            # --- 5. FOUNDATION (5TH CABSIM AMPEG810 ON BASS + TR-909 KIT) ---
            {
                "name": "canopy-bass-ampeg810",
                "gain": "-2.6dB",
                "pan": 0.0,
                "patch": {
                    "extends": "bassamp-b15",
                    "fx": ["cabsim kind=ampeg810 mic_pos=0.58 cone_drive=0.46 air=0.34 res=0.68 spread=0.38 mix=0.88"],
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
                "filter kind=lowshelf cutoff=280Hz gain=5.0dB",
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
