#!/usr/bin/env python3
"""Generate chirpers14-t3 v13 'F# Lydian Canopy — Vintage Acoustic Guitars, Sympathetic Raga Strings & Classic Echo Units' (live z105 pin 40f73d35).

Keeps chirpers14-t3's F# Lydian Canopy sonic world and 2:4:3 metric modulation (80 bpm 5/4 ->
160 bpm 4/4 DnB with 12-bar halftime bridge -> 120 bpm 7/8 A Lydian -> hushed 5/4 valley ->
160 bpm 4/4 full return -> transfigured 5/4 coda; 440 beats, 224.0 s) while spotlighting ALL
THREE newly live z105 engines (all 15 modes):
  - acguitar (x5 via 5 new libguard-clean acguitar-*.yaml patches): d28, j45, om28, gypsy, blanca
  - ragastring (x5 inline): veena, esraj, rubab, baglama, setar
  - echobox (x5 inline across tracks): memoryman, dm2, sde3000, tc2290, pcm42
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
B_S5 = 362      # 6 bars of 5/4 @ 80 bpm (hushed acoustic/raga valley)
B_S6 = 410      # 12 bars of 4/4 @ 160 bpm (faithful S2 return)
B_END = 440     # 6 bars of 5/4 @ 80 bpm (coda; last note ends <= 431b for clean tail)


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
    # 1. ACGUITAR (5 NEW libguard-CLEAN PATCHES: d28, j45, om28, gypsy, blanca) + ECHOBOX x5
    # ------------------------------------------------------------------
    t_d28 = Lane()
    t_j45 = Lane()
    t_om28 = Lane()
    t_gypsy = Lane()
    t_blanca = Lane()

    lyd_ch = ["F#3,A#3,C#4,E#4", "G#3,B#3,D#4,F#4", "D#3,F#3,A#3,C#4", "C#3,E#3,G#3,B#3"]

    # Martin D-28 Herringbone (+ EHX Deluxe Memory Man): S1 5/4 canopy swells, S4 valley, S6 coda
    for bar in range(12):
        b0 = B_S1 + bar * 5
        t_d28.seek(b0)
        t_d28.add(lyd_ch[bar % 4], 3.0, 0.72 if bar < 6 else 0.78)
        t_d28.seek(b0 + 3.25)
        t_d28.add(lyd_ch[bar % 4], 1.5, 0.58)
    for bar in range(6):
        t_d28.seek(B_S4 + bar * 5)
        t_d28.add(lyd_ch[bar % 4], 4.4, 0.34)
    for bar in range(4):
        t_d28.seek(B_S6 + bar * 5)
        t_d28.add(lyd_ch[bar % 4] if bar < 3 else "F#3,A#3,C#4,E#4", 4.2 if bar < 3 else 3.6, 0.52 - bar * 0.08)

    # Gibson J-45 Slope-Shoulder (+ Boss DM-2 analog echo): S2 160 bpm chords, halftime bridge & S5 return
    for bar in range(40):
        b0 = B_S2 + bar * 4
        ch = lyd_ch[(bar // 2) % 4]
        t_j45.seek(b0)
        if 18 <= bar < 30:  # halftime bridge (132..180b)
            t_j45.add(ch, 3.6, 0.62)
        else:
            t_j45.add(ch, 1.5, 0.76)
            t_j45.seek(b0 + 2.25)
            t_j45.add(ch, 1.25, 0.68)
    for bar in range(12):
        b0 = B_S5 + bar * 4
        ch = lyd_ch[(bar // 2) % 4]
        t_j45.seek(b0)
        t_j45.add(ch, 1.5, 0.80)
        t_j45.seek(b0 + 2.25)
        t_j45.add(ch, 1.25, 0.72)

    # Martin OM-28 Fingerstyle (+ Roland SDE-3000 stereo rack): S1 5/4 & S3 7/8 A-Lydian arpeggios
    for bar in range(12):
        b0 = B_S1 + bar * 5
        arp = [
            ["F#4", "A#4", "C#5", "E#5", "C#5"],
            ["G#4", "B#4", "D#5", "F#5", "D#5"],
            ["D#4", "F#4", "A#4", "C#5", "A#4"],
            ["C#4", "E#4", "G#4", "B#4", "G#4"],
        ][bar % 4]
        for i, p in enumerate(arp):
            t_om28.seek(b0 + i * 1.0)
            t_om28.add(p, 0.85, 0.68 if i in (0, 3) else 0.56)
    a_lyd_arps = [
        ["A4", "C#5", "E5", "G#5", "D#5", "C#5", "B4"],
        ["B4", "D#5", "F#5", "A5", "E5", "D#5", "C#5"],
        ["F#4", "A4", "C#5", "E5", "D#5", "C#5", "A4"],
        ["E4", "G#4", "B4", "D#5", "C#5", "B4", "G#4"],
    ]
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        seq = a_lyd_arps[bar % 4]
        for i, p in enumerate(seq):
            t_om28.seek(b0 + i * 0.5)
            t_om28.add(p, 0.44, 0.72 if i in (0, 3, 5) else 0.58)
    for bar in range(4):
        b0 = B_S6 + bar * 5
        arp = ["F#4", "A#4", "C#5", "E#5", "F#5"]
        for i, p in enumerate(arp):
            if bar == 3 and i >= 3:
                break
            t_om28.seek(b0 + i * 1.0)
            t_om28.add(p, 0.85, 0.44 - bar * 0.06)

    # Selmer Maccaferri Gypsy Jazz (+ TC 2290 ducking delay): S2 Django riff & S5 faithful return
    gypsy_riff = [
        ("F#4", 1.25, 0.86), ("A#4", 0.75, 0.78), ("C#5", 1.5, 0.88), ("B#4", 0.5, 0.74),
        ("E#5", 1.0, 0.86), ("D#5", 1.5, 0.84), ("C#5", 1.5, 0.80),
        ("B#4", 1.25, 0.82), ("A#4", 0.75, 0.76), ("G#4", 1.5, 0.82), ("F#4", 0.5, 0.74),
        ("A#4", 1.0, 0.80), ("C#5", 1.5, 0.86), ("F#4", 1.5, 0.76),
    ]
    for start in [B_S2, B_S2 + 16, B_S2 + 32, B_S2 + 48, B_S2 + 120, B_S2 + 136, B_S5, B_S5 + 16, B_S5 + 32]:
        t_gypsy.seek(start)
        for p, d, v in gypsy_riff:
            t_gypsy.add(p, d, v)

    # Santos Hernandez Blanca Cypress Flamenco (+ Lexicon PCM-42): S2 syncopated rasgueado, S3 7/8 & S5 climax
    blanca_phrase = [
        ("F#4", 0.75, 0.82), ("A#4", 0.75, 0.76), ("C#5", 1.0, 0.86), ("E#5", 1.5, 0.84),
        ("D#5", 0.75, 0.80), ("C#5", 0.75, 0.76), ("A#4", 1.0, 0.82), ("G#4", 1.5, 0.78),
        ("B#4", 0.75, 0.82), ("D#5", 0.75, 0.78), ("F#5", 1.0, 0.88), ("E#5", 1.5, 0.82),
        ("C#5", 1.5, 0.80), ("A#4", 1.0, 0.76), ("F#4", 1.5, 0.78),
    ]
    for start in [B_S2 + 32, B_S2 + 48, B_S2 + 120, B_S2 + 136]:
        t_blanca.seek(start)
        for p, d, v in blanca_phrase:
            t_blanca.add(p, d, v)
    for bar in range(16):
        b0 = B_S3 + bar * 7.0
        t_blanca.seek(b0 + 1.5)
        t_blanca.add(["A4,C#5,E5", "B4,D#5,F#5", "F#4,A4,C#5", "E4,G#4,B4"][bar % 4], 1.25, 0.74)
        t_blanca.seek(b0 + 5.0)
        t_blanca.add(["E5,G#5", "F#5,A5", "C#5,E5", "B4,D#5"][bar % 4], 1.25, 0.70)
    for start in [B_S5, B_S5 + 16, B_S5 + 32]:
        t_blanca.seek(start)
        for p, d, v in blanca_phrase:
            t_blanca.add(p, d, v)

    # ------------------------------------------------------------------
    # 2. RAGASTRING (ALL 5 INLINE: veena, esraj, rubab, baglama, setar) + ECHOBOX x5
    # ------------------------------------------------------------------
    t_veena = Lane()
    t_esraj = Lane()
    t_rubab = Lane()
    t_baglama = Lane()
    t_setar = Lane()

    # Carnatic Saraswati Veena (+ Memory Man): singing F# Lydian canopy motif & S2 halftime bridge & S5 climax
    for bar in range(6):
        t_veena.seek(B_S1 + 10 + bar * 5)
        for p, d, v in [("C#5", 1.5, 0.76), ("E#5", 1.5, 0.80), ("D#5", 2.0, 0.74)]:
            t_veena.add(p, d, v)
    for rep in range(2):
        t_veena.seek(B_S2 + 76 + rep * 20)
        for p, d, v in [
            ("A#4", 2.0, 0.78), ("C#5", 2.0, 0.82), ("E#5", 3.0, 0.86), ("D#5", 1.0, 0.78),
            ("C#5", 2.0, 0.80), ("B#4", 2.0, 0.78), ("A#4", 4.0, 0.82),
        ]:
            t_veena.add(p, d, v)
    t_veena.seek(B_S5)
    for rep in range(3):
        for p, d, v in [
            ("F#4", 1.5, 0.80), ("A#4", 1.5, 0.84), ("C#5", 1.0, 0.86), ("E#5", 2.0, 0.90),
            ("D#5", 1.5, 0.84), ("C#5", 1.5, 0.82), ("B#4", 1.0, 0.80), ("A#4", 2.0, 0.84),
            ("C#5", 2.0, 0.86), ("F#5", 2.0, 0.88),
        ]:
            t_veena.add(p, d, v)

    # Bowed Esraj (+ Lexicon PCM-42): lush Lydian bowed drone/melody in S1, S2 bridge, S4 valley, S6 coda
    for bar in range(0, 12, 2):
        t_esraj.seek(B_S1 + bar * 5)
        t_esraj.add(["F#4", "G#4", "D#4", "C#4", "A#4", "F#4"][bar // 2], 9.2, 0.62)
    for rep in range(3):
        t_esraj.seek(B_S2 + 72 + rep * 16)
        for p, d, v in [("F#4", 4.0, 0.68), ("A#4", 4.0, 0.72), ("C#5", 4.0, 0.74), ("B#4", 4.0, 0.68)]:
            t_esraj.add(p, d, v)
    t_esraj.seek(B_S4 + 5)
    for p, d, v in [("C#5", 5.0, 0.36), ("A#4", 5.0, 0.32), ("G#4", 5.0, 0.30), ("F#4", 4.8, 0.28)]:
        t_esraj.add(p, d, v)
    t_esraj.seek(B_S6 + 5)
    for p, d, v in [("C#5", 5.0, 0.44), ("A#4", 5.0, 0.38), ("F#4", 4.5, 0.30)]:
        t_esraj.add(p, d, v)

    # Kabuli Rubab (+ Boss DM-2): woody rhythmic counterpoint in S2 DnB & S3 7/8 & S5 return
    for start in [B_S2 + 16, B_S2 + 32, B_S2 + 48, B_S2 + 120, B_S2 + 136, B_S5, B_S5 + 16, B_S5 + 32]:
        t_rubab.seek(start)
        for p, d, v in [
            ("F#3", 1.5, 0.80), ("F#3", 0.5, 0.70), ("C#4", 1.0, 0.84), ("B#3", 1.0, 0.78),
            ("A#3", 1.5, 0.82), ("G#3", 0.5, 0.72), ("F#3", 2.0, 0.78),
            ("G#3", 1.5, 0.80), ("B#3", 0.5, 0.72), ("D#4", 1.0, 0.84), ("C#4", 1.0, 0.80),
            ("A#3", 2.0, 0.78), ("F#3", 2.0, 0.74),
        ]:
            t_rubab.add(p, d, v)

    # Anatolian triple-course Baglama / Saz (+ Roland SDE-3000): S3 7/8 A-Lydian dance & S5 return
    a_lyd_mel = [
        ("A4", 1.0, 0.82), ("C#5", 0.5, 0.76), ("D#5", 1.0, 0.84), ("E5", 1.0, 0.88),
        ("F#5", 1.0, 0.88), ("E5", 0.5, 0.78), ("D#5", 1.0, 0.82), ("C#5", 1.0, 0.80),
        ("B4", 1.0, 0.78), ("D#5", 0.5, 0.80), ("E5", 1.0, 0.84), ("G#5", 1.0, 0.88),
        ("F#5", 1.5, 0.86), ("E5", 1.0, 0.80), ("C#5", 1.0, 0.78),
    ]
    for rep in range(7):
        t_baglama.seek(B_S3 + 7 + rep * 14)
        for p, d, v in a_lyd_mel:
            t_baglama.add(p, d, v)
    t_baglama.seek(B_S5 + 16)
    for rep in range(2):
        for p, d, v in [
            ("F#5", 2.0, 0.86), ("E#5", 1.0, 0.84), ("D#5", 1.0, 0.82),
            ("C#5", 2.0, 0.86), ("A#4", 2.0, 0.80),
            ("B#4", 2.0, 0.84), ("C#5", 2.0, 0.86), ("F#5", 4.0, 0.88),
        ]:
            t_baglama.add(p, d, v)

    # Persian classical Setar (+ TC 2290): delicate riz accents in S1, S3 7/8, S4 valley, S6 coda
    for bar in range(12):
        t_setar.seek(B_S1 + bar * 5 + 2.5)
        t_setar.add(["E#5", "F#5", "C#5", "B#4"][bar % 4], 2.0, 0.58)
    for bar in range(0, 32, 2):
        t_setar.seek(B_S3 + bar * 3.5)
        t_setar.add(["A5", "D#5", "E5", "G#5"][(bar // 2) % 4], 2.8, 0.62)
    for bar in range(5):
        t_setar.seek(B_S4 + bar * 5)
        t_setar.add(["F#5", "C#5", "A#4", "G#4", "F#4"][bar], 4.0, 0.30)
    for bar in range(4):
        t_setar.seek(B_S6 + bar * 5)
        t_setar.add(["E#5", "C#5", "A#4", "F#4"][bar], 3.6, 0.38 - bar * 0.06)

    # ------------------------------------------------------------------
    # 3. LOW-END ANCHOR (EBASS + BASSAMP B-15) & DRUMBOX 2:4:3 PULSE
    # ------------------------------------------------------------------
    t_bass = Lane()
    t_drums = Lane()

    for bar in range(12):
        b0 = B_S1 + bar * 5
        r = ["F#1", "G#1", "D#2", "C#2"][bar % 4]
        t_bass.seek(b0)
        t_bass.add(r, 2.5, 0.84)
        t_bass.add(r, 2.0, 0.74)
    for bar in range(40):
        b0 = B_S2 + bar * 4
        r = ["F#1", "G#1", "D#2", "C#2"][(bar // 2) % 4]
        t_bass.seek(b0)
        if 18 <= bar < 30:
            t_bass.add(r, 3.6, 0.76)
        else:
            t_bass.add(r, 1.25, 0.90)
            t_bass.add(r, 1.25, 0.82)
            t_bass.add(r, 1.5, 0.86)
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        r = ["A1", "B1", "F#1", "E1"][bar % 4]
        t_bass.seek(b0)
        t_bass.add(r, 1.5, 0.88)
        t_bass.add(r, 1.0, 0.80)
        t_bass.add(r, 0.9, 0.84)
    for bar in range(12):
        b0 = B_S5 + bar * 4
        r = ["F#1", "G#1", "D#2", "C#2"][(bar // 2) % 4]
        t_bass.seek(b0)
        t_bass.add(r, 1.25, 0.92)
        t_bass.add(r, 1.25, 0.84)
        t_bass.add(r, 1.5, 0.88)
    for bar in range(4):
        t_bass.seek(B_S6 + bar * 5)
        t_bass.add(["F#1", "G#1", "D#2", "F#1"][bar], 3.8, 0.56 - bar * 0.08)

    # Drumbox TR-909 register-mapped 2:4:3 pulse (with 16th pickups for crisp offgrid_share)
    for bar in range(4, 12):
        b0 = B_S1 + bar * 5
        for off, p, v in [(0.0, "C2", 0.78), (1.5, "F#4", 0.48), (2.0, "D3", 0.70), (2.75, "F#4", 0.44), (3.0, "C2", 0.74), (3.5, "F#4", 0.52), (4.0, "D3", 0.72)]:
            t_drums.seek(b0 + off)
            t_drums.add(p, 0.25, v)
    for bar in range(40):
        b0 = B_S2 + bar * 4
        if 18 <= bar < 30:  # halftime bridge
            for off, p, v in [(0.0, "C2", 0.88), (1.0, "F#4", 0.50), (2.0, "D3", 0.84), (2.75, "F#4", 0.44), (3.0, "F#4", 0.54), (3.5, "C2", 0.72)]:
                t_drums.seek(b0 + off)
                t_drums.add(p, 0.25, v)
        else:  # crisp 160 bpm DnB two-step with 16th ghosts
            for off, p, v in [(0.0, "C2", 0.96), (0.5, "F#4", 0.58), (1.0, "D3", 0.92), (1.5, "F#4", 0.54),
                              (1.75, "F#4", 0.44), (2.0, "F#4", 0.58), (2.5, "C2", 0.90), (3.0, "D3", 0.94), (3.5, "A4", 0.66)]:
                t_drums.seek(b0 + off)
                t_drums.add(p, 0.20, v)
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        for off, p, v in [(0.0, "C2", 0.92), (0.5, "F#4", 0.54), (1.0, "D3", 0.86), (1.5, "C2", 0.84),
                          (2.0, "F#4", 0.58), (2.5, "D3", 0.88), (3.0, "A4", 0.62), (3.25, "F#4", 0.46)]:
            t_drums.seek(b0 + off)
            t_drums.add(p, 0.20, v)
    for bar in range(12):
        b0 = B_S5 + bar * 4
        for off, p, v in [(0.0, "C2", 0.98), (0.5, "F#4", 0.60), (1.0, "D3", 0.94), (1.5, "F#4", 0.56),
                          (1.75, "F#4", 0.46), (2.0, "F#4", 0.62), (2.5, "C2", 0.92), (3.0, "D3", 0.96), (3.5, "A4", 0.68)]:
            t_drums.seek(b0 + off)
            t_drums.add(p, 0.20, v)

    return {
        "meta": {
            "title": "F# Lydian Canopy — Vintage Acoustic Guitars, Sympathetic Raga Strings & Classic Echo Units",
            "artist": "chirpers",
            "album": "Demo Tape",
            "track": 3,
        },
        "about": (
            "Demo Tape t3 v13 (live z105 pin 40f73d35): keeps t3's F# Lydian Canopy 2:4:3 "
            "metric modulation (80 bpm 5/4 -> 160 bpm 4/4 DnB & halftime bridge -> 120 bpm 7/8 "
            "A Lydian -> hushed 5/4 valley -> 160 bpm return -> 5/4 coda; 440 beats, 224.0 s) "
            "while showcasing all 3 newly live z105 engines and all 15 modes: 5 new libguard-clean "
            "acguitar-* patches (d28, j45, om28, gypsy, blanca), all 5 inline ragastring models "
            "(veena, esraj, rubab, baglama, setar), and all 5 inline echobox units (memoryman, "
            "dm2, sde3000, tc2290, pcm42)."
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
            # --- 1. ACGUITAR (5 NEW libguard-CLEAN PATCHES) + ECHOBOX x5 ---
            {
                "name": "acguitar-d28-memoryman",
                "gain": "-4.6dB",
                "pan": -0.18,
                "auto": {
                    "fb": {"points": pts_list([(0, 0.44), (55, 0.56), (345, 0.48), (420, 0.28), (434, 0.14)])},
                },
                "patch": {
                    "extends": "acguitar-d28",
                    "fx": [
                        {
                            "type": "echobox", "kind": "memoryman",
                            "time": 0.58,
                            "feedback": {"value": 0.18, "mod": [{"src": "auto.fb", "amount": 0.42}]},
                            "mod_depth": 0.48, "tone": 0.62, "spread": 0.76, "mix": 0.34,
                        },
                        "chamber kind=capitol decay=0.40 damp=0.48 spin=0.22 predelay=0.12 spread=0.70 mix=0.16",
                    ],
                },
                "score": t_d28.finish(),
            },
            {
                "name": "acguitar-j45-dm2",
                "gain": "-4.8dB",
                "pan": 0.22,
                "patch": {
                    "extends": "acguitar-j45",
                    "fx": [
                        "echobox kind=dm2 time=0.42 feedback=0.38 mod_depth=0.32 tone=0.52 spread=0.68 mix=0.30",
                    ],
                },
                "score": t_j45.finish(),
            },
            {
                "name": "acguitar-om28-sde3000",
                "gain": "-4.8dB",
                "pan": -0.24,
                "patch": {
                    "extends": "acguitar-om28",
                    "fx": [
                        "echobox kind=sde3000 time=0.64 feedback=0.42 mod_depth=0.36 tone=0.72 spread=0.80 mix=0.32",
                    ],
                },
                "score": t_om28.finish(),
            },
            {
                "name": "acguitar-gypsy-tc2290",
                "gain": "-4.2dB",
                "pan": 0.16,
                "auto": {
                    "mt": {"points": pts_list([(60, 0.08), (112, 0.46), (180, 0.12), (376, 0.38), (408, 0.10)])},
                },
                "patch": {
                    "extends": "acguitar-gypsy",
                    "synth": {
                        "layers": [{"type": "acguitar", "acguitar": {
                            "kind": "gypsy", "pickpos": 0.72, "body": 0.68, "pick": 0.78, "sustain": 0.64, "spread": 0.74,
                            "mute": {"value": 0.04, "mod": [{"src": "auto.mt", "amount": 0.48}]},
                        }}],
                        "amp": "a=1.5ms d=170ms s=0.86 r=160ms",
                    },
                    "fx": [
                        "echobox kind=tc2290 time=0.52 feedback=0.40 mod_depth=0.56 tone=0.80 spread=0.76 mix=0.34",
                    ],
                },
                "score": t_gypsy.finish(),
            },
            {
                "name": "acguitar-blanca-pcm42",
                "gain": "-4.6dB",
                "pan": -0.20,
                "patch": {
                    "extends": "acguitar-blanca",
                    "fx": [
                        "echobox kind=pcm42 time=0.46 feedback=0.40 mod_depth=0.44 tone=0.66 spread=0.74 mix=0.32",
                    ],
                },
                "score": t_blanca.finish(),
            },

            # --- 2. RAGASTRING (ALL 5 INLINE) + ECHOBOX x5 ---
            {
                "name": "ragastring-veena-memoryman",
                "gain": "-4.6dB",
                "pan": 0.12,
                "auto": {
                    "gm": {"points": pts_list([(10, 0.30), (55, 0.68), (156, 0.58), (390, 0.74)])},
                },
                "patch": {
                    "synth": {
                        "layers": [{"type": "ragastring", "ragastring": {
                            "kind": "veena", "tarab": 0.76, "body": 0.68, "spread": 0.74,
                            "jawari": 0.68, "damp": 0.14,
                            "gamaka": {"value": 0.24, "mod": [{"src": "auto.gm", "amount": 0.52}]},
                        }}],
                        "amp": "a=4ms d=220ms s=0.86 r=220ms",
                    },
                    "fx": [
                        "echobox kind=memoryman time=0.62 feedback=0.40 mod_depth=0.46 tone=0.60 spread=0.76 mix=0.32",
                    ],
                },
                "score": t_veena.finish(),
            },
            {
                "name": "ragastring-esraj-pcm42",
                "gain": "-5.0dB",
                "pan": -0.14,
                "patch": {
                    "synth": {
                        "layers": [{"type": "ragastring", "ragastring": {
                            "kind": "esraj", "tarab": 0.78, "body": 0.72, "spread": 0.78,
                            "gamaka": 0.48, "jawari": 0.58, "damp": 0.12,
                        }}],
                        "amp": "a=28ms d=240ms s=0.88 r=280ms",
                    },
                    "fx": [
                        "echobox kind=pcm42 time=0.66 feedback=0.36 mod_depth=0.48 tone=0.62 spread=0.78 mix=0.34",
                        "chamber kind=musikverein decay=0.46 damp=0.46 spin=0.24 predelay=0.10 spread=0.74 mix=0.20",
                    ],
                },
                "score": t_esraj.finish(),
            },
            {
                "name": "ragastring-rubab-dm2",
                "gain": "-5.2dB",
                "pan": -0.26,
                "patch": {
                    "synth": {
                        "layers": [{"type": "ragastring", "ragastring": {
                            "kind": "rubab", "tarab": 0.68, "body": 0.74, "spread": 0.70,
                            "gamaka": 0.28, "jawari": 0.62, "damp": 0.22,
                        }}],
                        "amp": "a=2ms d=180ms s=0.82 r=180ms",
                    },
                    "fx": [
                        "echobox kind=dm2 time=0.38 feedback=0.36 mod_depth=0.28 tone=0.50 spread=0.66 mix=0.28",
                    ],
                },
                "score": t_rubab.finish(),
            },
            {
                "name": "ragastring-baglama-sde3000",
                "gain": "-4.8dB",
                "pan": 0.24,
                "patch": {
                    "synth": {
                        "layers": [{"type": "ragastring", "ragastring": {
                            "kind": "baglama", "tarab": 0.72, "body": 0.66, "spread": 0.76,
                            "gamaka": 0.36, "jawari": 0.72, "damp": 0.16,
                        }}],
                        "amp": "a=2ms d=190ms s=0.84 r=200ms",
                    },
                    "fx": [
                        "echobox kind=sde3000 time=0.56 feedback=0.40 mod_depth=0.38 tone=0.76 spread=0.80 mix=0.32",
                    ],
                },
                "score": t_baglama.finish(),
            },
            {
                "name": "ragastring-setar-tc2290",
                "gain": "-5.6dB",
                "pan": 0.28,
                "patch": {
                    "synth": {
                        "layers": [{"type": "ragastring", "ragastring": {
                            "kind": "setar", "tarab": 0.74, "body": 0.62, "spread": 0.74,
                            "gamaka": 0.42, "jawari": 0.74, "damp": 0.14,
                        }}],
                        "amp": "a=2ms d=200ms s=0.82 r=220ms",
                    },
                    "fx": [
                        "echobox kind=tc2290 time=0.50 feedback=0.36 mod_depth=0.52 tone=0.82 spread=0.76 mix=0.30",
                    ],
                },
                "score": t_setar.finish(),
            },

            # --- 3. LOW-END FOUNDATION (EBASS + BASSAMP B-15) & DRUMBOX 2:4:3 PULSE ---
            {
                "name": "ebass-b15-foundation",
                "gain": "-1.6dB",
                "pan": 0.0,
                "patch": {
                    "extends": "bassamp-b15",
                },
                "score": t_bass.finish(),
            },
            {
                "name": "drumbox-tr909-canopy",
                "gain": "-0.4dB",
                "pan": 0.0,
                "patch": {"extends": "drumbox-tr909"},
                "score": t_drums.finish(),
            },
        ],
        "master": {
            "gain": "0.0dB",
            "fx": [
                "gain gain=0.6dB",
                "filter kind=hp cutoff=26Hz",
                "filter kind=lowshelf cutoff=155Hz gain=7.6dB",
                "filter kind=peak cutoff=880Hz q=0.55 gain=-4.6dB",
                "filter kind=highshelf cutoff=5400Hz gain=2.2dB",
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
