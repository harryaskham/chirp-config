#!/usr/bin/env python3
"""Generate chirpers14-t1 v20 — D-Dorian Atlas Rondo (z107 pin e6d3d12b: orchperc, vasynth, talkbox, gagaku).

Showcases all 20 newly live z107 modes:
  - 5 new libguard-clean additive `orchperc-*` patches: chimes, glockenspiel, xylophone, castanets, templeblock
  - All 5 inline `vasynth` synths (nordlead, waldorfq, supernova, an1x, jd800) paired with all 5 inline
    `talkbox` vocal-tract processors (heil, banshee, korgvocal, humanizer, robotalk) with live vowel automation
  - All 5 inline `gagaku` court instruments (biwa, hichiriki, ryuteki, ajaeng, dungchen)
Keeps t1's 6-movement 364-beat (~208.4 s) A - B - C - D - B' - A' D-Dorian Atlas Rondo form.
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
    # ------------------------------------------------------------------
    # 1. ALL 5 VASYNTH + ALL 5 TALKBOX VOICES (LIVE VOWEL & CUTOFF SWEEPS)
    # ------------------------------------------------------------------
    t_nord = Lane()     # vasynth nordlead + talkbox heil (S1 A & S6 A' Atlas theme)
    t_waldorf = Lane()  # vasynth waldorfq + talkbox banshee (S3 C D-Mixolydian lead & S6 harmony)
    t_super = Lane()    # vasynth supernova + talkbox korgvocal (S1, S3, S6 choral chords)
    t_an1x = Lane()     # vasynth an1x + talkbox humanizer (S2 B & S5 B' 7/8 chamber lead)
    t_jd800 = Lane()    # vasynth jd800 + talkbox robotalk (S2, S4 chimes & S5 crystalline arp)

    atlas_theme = [
        ("D4", 1.25, 0.86), ("F4", 0.75, 0.78), ("A4", 1.25, 0.88), ("G4", 0.75, 0.82),
        ("F4", 1.50, 0.84), ("E4", 0.75, 0.76), ("D4", 0.75, 0.82), ("C4", 1.00, 0.78),
        ("D4", 0.75, 0.84), ("A4", 1.25, 0.90), ("B4", 1.50, 0.92), ("A4", 0.50, 0.84),
        ("G4", 1.25, 0.86), ("F4", 0.75, 0.80), ("E4", 2.00, 0.82),
    ]
    for rep in range(4):
        t_nord.seek(S1 + rep * 16)
        for p, d, v in atlas_theme:
            t_nord.add(p, d, v)
    for rep in range(4):
        t_nord.seek(S6 + rep * 16)
        for p, d, v in atlas_theme:
            t_nord.add(p, d, min(0.94, v + 0.03))
    t_nord.seek(S6 + 64)
    for p, d, v in [("D4", 1.5, 0.88), ("F4", 0.5, 0.82), ("A4", 2.0, 0.90), ("D4,A4,D5", 3.0, 0.68)]:
        t_nord.add(p, d, v)

    mixo_lead = [
        ("D4", 0.75, 0.88), ("F#4", 1.25, 0.90), ("A4", 1.25, 0.92), ("C5", 0.75, 0.86),
        ("B4", 1.00, 0.88), ("A4", 0.75, 0.84), ("G4", 1.50, 0.86), ("F#4", 0.75, 0.80),
        ("E4", 0.75, 0.84), ("G4", 1.25, 0.86), ("A4", 1.00, 0.90), ("C5", 1.00, 0.92),
        ("D5", 2.00, 0.94), ("C5", 1.25, 0.86), ("A4", 0.75, 0.84),
    ]
    for rep in range(4):
        t_waldorf.seek(S3 + rep * 16)
        for p, d, v in mixo_lead:
            t_waldorf.add(p, d, v)
    for rep in range(4):
        t_waldorf.seek(S6 + rep * 16)
        for p, d, v in [
            ("A4", 2.0, 0.76), ("C5", 2.0, 0.80), ("B4", 2.0, 0.78), ("A4", 2.0, 0.74),
            ("G4", 2.0, 0.76), ("F4", 2.0, 0.74), ("A4", 2.0, 0.78), ("D5", 2.0, 0.82),
        ]:
            t_waldorf.add(p, d, v)

    d_ch = ["D3,F3,A3,C4", "C3,E3,G3,B3", "G3,B3,D4,F4", "A3,C4,E4,G4"]
    m_ch = ["D3,F#3,A3,C4", "C3,E3,G3,B3", "G3,B3,D4,F#4", "A3,C#4,E4,G4"]
    for bar in range(16):
        b0 = S1 + bar * 4
        ch = d_ch[bar % 4]
        for off, dur, vel in [(0.0, 0.65, 0.72), (0.75, 0.50, 0.62), (1.75, 0.65, 0.68), (2.75, 0.75, 0.70)]:
            t_super.seek(b0 + off)
            t_super.add(ch, dur, vel)
    for bar in range(16):
        b0 = S3 + bar * 4
        ch = m_ch[bar % 4]
        for off, dur, vel in [(0.0, 0.50, 0.78), (0.75, 0.50, 0.70), (1.75, 0.65, 0.76), (3.25, 0.50, 0.72)]:
            t_super.seek(b0 + off)
            t_super.add(ch, dur, vel)
    for bar in range(17):
        b0 = S6 + bar * 4
        ch = d_ch[bar % 4]
        for off, dur, vel in [(0.0, 0.65, 0.74), (0.75, 0.50, 0.64), (1.75, 0.65, 0.70), (2.75, 0.75, 0.72)]:
            t_super.seek(b0 + off)
            t_super.add(ch, dur, vel)

    fugue = [
        ("A4", 0.75, 0.78), ("B4", 0.75, 0.74), ("C5", 1.0, 0.82), ("E5", 1.0, 0.84),
        ("D5", 0.75, 0.80), ("C5", 0.75, 0.76), ("B4", 1.0, 0.78), ("A4", 1.0, 0.76),
        ("F4", 0.75, 0.78), ("G4", 0.75, 0.74), ("A4", 1.0, 0.82), ("C5", 1.0, 0.84),
        ("B4", 0.75, 0.80), ("G#4", 0.75, 0.76), ("A4", 2.0, 0.82),
    ]
    for start_b in (S2, S5):
        for rep in range(4):
            t_an1x.seek(start_b + rep * 14)
            for p, d, v in fugue:
                t_an1x.add(p, d, v)

    flyd_ch = ["F3,A3,C4,E4", "G3,B3,D4,F#4", "A3,C4,E4,G4", "C3,E3,G3,B3"]
    for bar in range(16):
        b0 = S2 + bar * 3.5
        arp = [("A4", 0.5), ("C5", 0.75), ("E5", 0.5), ("G5", 0.5), ("E5", 0.75), ("C5", 0.5)] if bar % 2 == 0 else [
            ("F4", 0.5), ("A4", 0.75), ("C5", 0.5), ("E5", 0.5), ("D5", 0.75), ("A4", 0.5)
        ]
        t_jd800.seek(b0)
        for p, d in arp:
            t_jd800.add(p, d, 0.66)
    for i in range(4):
        t_jd800.seek(S4 + i * 12 + 3.0)
        t_jd800.add(flyd_ch[i], 7.5, 0.24)
    for bar in range(16):
        b0 = S5 + bar * 3.5
        arp = [("A4", 0.5), ("C5", 0.75), ("E5", 0.5), ("G5", 0.5), ("E5", 0.75), ("C5", 0.5)] if bar % 2 == 0 else [
            ("F4", 0.5), ("A4", 0.75), ("C5", 0.5), ("E5", 0.5), ("D5", 0.75), ("A4", 0.5)
        ]
        t_jd800.seek(b0)
        for p, d in arp:
            t_jd800.add(p, d, 0.68)

    # ------------------------------------------------------------------
    # 2. ALL 5 GAGAKU COURT INSTRUMENTS INLINE (biwa, hichiriki, ryuteki, ajaeng, dungchen)
    # ------------------------------------------------------------------
    t_hichiriki = Lane()  # S1 & S6 court double-reed counter-song
    t_biwa = Lane()       # S2 & S5 7/8 mulberry sawari lute pulse
    t_ryuteki = Lane()    # S3 D-Mixolydian dragon flute & S4 sanctuary breath
    t_ajaeng = Lane()     # S4 hushed F-Lydian sanctuary & S1/S6 warm pedal
    t_dungchen = Lane()   # S1, S3, S4 (whisper) & S6 Tibetan copper temple drone

    for start_b in (S1, S6):
        for bar in range(0, 16, 4):
            b0 = start_b + bar * 4
            t_hichiriki.seek(b0)
            for p, d, v in [("A4", 2.0, 0.62), ("G4", 2.0, 0.60), ("F4", 3.0, 0.62), ("E4", 3.0, 0.58), ("D4", 4.0, 0.62)]:
                t_hichiriki.add(p, d, v)

    aeo_ch = ["A3,C4,E4,G4", "F3,A3,C4,E4", "D3,F3,A3,C4", "E3,G3,B3,D4"]
    for start_b in (S2, S5):
        for bar in range(16):
            b0 = start_b + bar * 3.5
            t_biwa.seek(b0)
            t_biwa.add(aeo_ch[bar % 4], 1.5, 0.74)
            t_biwa.seek(b0 + 1.75)
            t_biwa.add(["E4", "C4", "A3", "B3"][bar % 4], 0.75, 0.68)
            t_biwa.seek(b0 + 2.75)
            t_biwa.add(["A4", "F4", "D4", "E4"][bar % 4], 0.65, 0.70)

    for rep in range(4):
        t_ryuteki.seek(S3 + rep * 16 + 4.0)
        for p, d, v in [("D5", 1.5, 0.74), ("E5", 1.0, 0.72), ("F#5", 1.5, 0.76), ("A5", 2.0, 0.78), ("G5", 2.0, 0.72), ("F#5", 2.0, 0.68)]:
            t_ryuteki.add(p, d, v)
    for i in range(4):
        t_ryuteki.seek(S4 + i * 12 + 4.5)
        t_ryuteki.add(["C5", "B4", "E5", "G4"][i], 6.0, 0.24)

    for bar in range(0, 16, 4):
        t_ajaeng.seek(S1 + bar * 4)
        t_ajaeng.add(["D2,A2", "C2,G2", "G2,D3", "A2,E3"][(bar // 4) % 4], 14.5, 0.54)
    for i in range(4):
        t_ajaeng.seek(S4 + i * 12)
        t_ajaeng.add(["F2,C3", "G2,D3", "A2,E3", "C2,G2"][i], 11.2, 0.28)
    for bar in range(0, 16, 4):
        t_ajaeng.seek(S6 + bar * 4)
        t_ajaeng.add(["D2,A2", "C2,G2", "G2,D3", "A2,E3"][(bar // 4) % 4], 14.5, 0.56)

    for bar in range(0, 16, 4):
        t_dungchen.seek(S1 + bar * 4)
        t_dungchen.add(["D2", "C2", "G1", "A1"][(bar // 4) % 4], 7.0, 0.52)
    for bar in range(0, 16, 4):
        t_dungchen.seek(S3 + bar * 4)
        t_dungchen.add(["D2", "C2", "G1", "A1"][(bar // 4) % 4], 7.0, 0.58)
    for i in range(4):
        t_dungchen.seek(S4 + i * 12)
        t_dungchen.add(["F1", "G1", "A1", "C2"][i], 10.5, 0.22)
    for bar in range(0, 16, 4):
        t_dungchen.seek(S6 + bar * 4)
        t_dungchen.add(["D2", "C2", "G1", "A1"][(bar // 4) % 4], 7.0, 0.54)

    # ------------------------------------------------------------------
    # 3. ALL 5 NEW LIBGUARD-CLEAN ORCHPERC PATCHES (chimes, glockenspiel, xylophone, castanets, templeblock)
    # ------------------------------------------------------------------
    t_chimes = Lane()    # S1, S4 (whisper), S6 cathedral tubular bells
    t_glock = Lane()     # S2, S5 7/8 & S6 sparkling tempered-steel glockenspiel
    t_xylo = Lane()      # S2, S3, S5 agile rosewood concert xylophone
    t_cast = Lane()      # S1, S3, S6 crisp Spanish concert castanets micro-flams
    t_temple = Lane()    # S2, S3, S5 carved dragon-mouth temple blocks

    for bar in range(0, 16, 2):
        t_chimes.seek(S1 + bar * 4)
        t_chimes.add(["D4", "C4", "G4", "A4"][(bar // 2) % 4], 6.5, 0.72)
    for i in range(4):
        t_chimes.seek(S4 + i * 12 + 1.5)
        t_chimes.add(["F4", "G4", "A4", "C5"][i], 8.5, 0.26)
    for bar in range(0, 18, 2):
        t_chimes.seek(S6 + bar * 4)
        t_chimes.add(["D4", "C4", "G4", "A4", "D4"][(bar // 2) % 4 if bar < 16 else 4], 6.0 if bar < 16 else 5.0, 0.74 if bar < 16 else 0.56)

    for start_b in (S2, S5):
        for bar in range(16):
            b0 = start_b + bar * 3.5
            notes = ["A5", "E5", "C5", "G5"] if bar % 2 == 0 else ["F5", "C5", "A5", "D5"]
            for i, off in enumerate([0.0, 1.0, 1.75, 2.75]):
                t_glock.seek(b0 + off)
                t_glock.add(notes[i], 0.55, 0.64)
    for bar in range(16):
        b0 = S6 + bar * 4
        for off, p in [(0.5, "A5"), (2.25, "F5"), (3.5, "D5")]:
            t_glock.seek(b0 + off)
            t_glock.add(p, 0.45, 0.62)

    for bar in range(16):
        b0 = S2 + bar * 3.5
        for off, p in [(0.5, "E5"), (1.25, "C5"), (2.25, "A4"), (3.0, "G4")]:
            t_xylo.seek(b0 + off)
            t_xylo.add(p, 0.35, 0.68)
    for bar in range(16):
        b0 = S3 + bar * 4
        seq = [("D5", 0.25), ("F#5", 1.25), ("A5", 1.75), ("G5", 2.50), ("F#5", 3.25)]
        for p, off in seq:
            t_xylo.seek(b0 + off)
            t_xylo.add(p, 0.35, 0.76)
    for bar in range(16):
        b0 = S5 + bar * 3.5
        for off, p in [(0.5, "E5"), (1.25, "C5"), (2.25, "A4"), (3.0, "G4")]:
            t_xylo.seek(b0 + off)
            t_xylo.add(p, 0.35, 0.68)

    for start_b, bars in ((S1, 16), (S3, 16), (S6, 17)):
        for bar in range(bars):
            b0 = start_b + bar * 4
            for off, v in [(0.75, 0.72), (1.50, 0.66), (2.75, 0.76), (3.50, 0.70)]:
                t_cast.seek(b0 + off)
                t_cast.add("G5" if off in (0.75, 2.75) else "D5", 0.25, v)

    for bar in range(16):
        b0 = S2 + bar * 3.5
        for off, p, v in [(0.0, "C4", 0.78), (0.75, "E4", 0.64), (1.50, "G4", 0.74), (2.25, "A4", 0.68), (3.00, "D4", 0.72)]:
            t_temple.seek(b0 + off)
            t_temple.add(p, 0.30, v)
    for bar in range(16):
        b0 = S3 + bar * 4
        for off, p, v in [(0.50, "D4", 0.72), (1.25, "G4", 0.68), (2.25, "A4", 0.76), (3.25, "E4", 0.70)]:
            t_temple.seek(b0 + off)
            t_temple.add(p, 0.30, v)
    for bar in range(16):
        b0 = S5 + bar * 3.5
        for off, p, v in [(0.0, "C4", 0.78), (0.75, "E4", 0.64), (1.50, "G4", 0.74), (2.25, "A4", 0.68), (3.00, "D4", 0.72)]:
            t_temple.seek(b0 + off)
            t_temple.add(p, 0.30, v)

    # ------------------------------------------------------------------
    # 4. FOUNDATION: BASSAMP-SVT & DRUMBOX-TR909 POCKET (SILENT IN S2, S4, S5!)
    # ------------------------------------------------------------------
    t_bass = Lane()
    t_kit = Lane()

    for bar in range(16):
        b0 = S1 + bar * 4
        r = ["D1", "C2", "G1", "A1"][bar % 4]
        t_bass.seek(b0)
        for d, v in [(1.25, 0.88), (0.75, 0.78), (1.25, 0.86), (0.65, 0.82)]:
            t_bass.add(r, d, v)
    for bar in range(16):
        b0 = S2 + bar * 3.5
        r = ["A1", "F1", "D2", "E1"][bar % 4]
        h = ["E2", "C2", "A2", "B1"][bar % 4]
        t_bass.seek(b0)
        t_bass.add(r, 1.25, 0.62)
        t_bass.add(h, 1.25, 0.58)
        t_bass.add(r, 0.90, 0.56)
    for bar in range(16):
        b0 = S3 + bar * 4
        r = ["D1", "C2", "G1", "A1"][bar % 4]
        t_bass.seek(b0)
        for d, v in [(0.75, 0.90), (0.75, 0.82), (0.75, 0.84), (1.00, 0.88), (0.65, 0.86)]:
            t_bass.add(r, d, v)
    for i in range(4):
        t_bass.seek(S4 + i * 12)
        t_bass.add(["F1", "G1", "A1", "C2"][i], 10.5, 0.24)
    for bar in range(16):
        b0 = S5 + bar * 3.5
        r = ["A1", "F1", "D2", "E1"][bar % 4]
        h = ["E2", "C2", "A2", "B1"][bar % 4]
        t_bass.seek(b0)
        t_bass.add(r, 1.25, 0.62)
        t_bass.add(h, 1.25, 0.58)
        t_bass.add(r, 0.90, 0.56)
    for bar in range(18):
        b0 = S6 + bar * 4
        r = ["D1", "C2", "G1", "A1"][bar % 4]
        t_bass.seek(b0)
        if bar == 17:
            t_bass.add("D1", 3.0, 0.68)
        else:
            for d, v in [(1.25, 0.90), (0.75, 0.80), (1.25, 0.88), (0.65, 0.84)]:
                t_bass.add(r, d, v)

    for start_b, bars in ((S1, 16), (S3, 16), (S6, 17)):
        for bar in range(bars):
            b0 = start_b + bar * 4
            hits = [
                (0.00, "C2", 0.96), (0.50, "F#4", 0.56), (0.75, "C2", 0.68),
                (1.00, "D3", 0.92), (1.50, "F#4", 0.54), (1.75, "D3", 0.48),
                (2.00, "C2", 0.90), (2.25, "F#4", 0.58), (2.75, "C2", 0.84),
                (3.00, "D3", 0.94), (3.50, "A4", 0.64), (3.75, "F#4", 0.50),
            ]
            for off, p, v in hits:
                t_kit.seek(b0 + off)
                t_kit.add(p, 0.20, v)

    return {
        "meta": {
            "title": "D-Dorian Atlas Rondo — Orchestral Percussion, Virtual-Analog Synths, Talkboxes & Imperial Gagaku",
            "artist": "chirpers",
            "album": "Demo Tape",
            "track": 1,
        },
        "about": (
            "Demo Tape t1 v20 (live z107 pin e6d3d12b): keeps t1's 6-movement 364-beat (~208.4 s) "
            "D-Dorian Atlas Rondo (A-B-C-D-B'-A') while showcasing all 20 newly live z107 modes: "
            "5 new libguard-clean orchperc patches (chimes, glockenspiel, xylophone, castanets, "
            "templeblock), all 5 inline vasynth synths (nordlead, waldorfq, supernova, an1x, jd800) "
            "paired with all 5 inline talkbox vocal-tract processors (heil, banshee, korgvocal, "
            "humanizer, robotalk) with live vowel automation, and all 5 inline gagaku court "
            "instruments (biwa, hichiriki, ryuteki, ajaeng, dungchen)."
        ),
        "event_stable": True,
        "tempo": [
            {"at": f"{S1}b", "bpm": 108, "meter": "4/4"},
            {"at": f"{S2}b", "bpm": 108, "meter": "7/8"},
            {"at": f"{S3}b", "bpm": 126, "meter": "4/4"},
            {"at": f"{S4}b", "bpm": 76, "meter": "3/4"},
            {"at": f"{S5}b", "bpm": 108, "meter": "7/8"},
            {"at": f"{S6}b", "bpm": 108, "meter": "4/4"},
        ],
        "tracks": [
            # --- 1. ALL 5 VASYNTH + ALL 5 TALKBOX ---
            {
                "name": "vasynth-nordlead-heil",
                "gain": "-4.8dB",
                "pan": -0.22,
                "auto": {
                    "vow": {"points": pts_list([(0, 0.18), (32, 0.86), (64, 0.34), (288, 0.22), (328, 0.90), (356, 0.42)])},
                },
                "patch": {
                    "synth": {
                        "layers": [{"type": "vasynth", "vasynth": {
                            "kind": "nordlead", "detune": 0.56, "drive": 0.36, "spread": 0.72,
                            "cutoff": 0.74, "res": 0.36, "mod_amt": 0.52,
                        }}],
                        "amp": "a=6ms d=180ms s=0.84 r=180ms",
                    },
                    "fx": [
                        {
                            "type": "talkbox", "kind": "heil",
                            "vowel": {"value": 0.16, "mod": [{"src": "auto.vow", "amount": 0.74}]},
                            "jaw": 0.74, "drive": 0.46, "tube": 0.74, "spread": 0.58, "mix": 0.90,
                        },
                    ],
                },
                "score": t_nord.text(END),
            },
            {
                "name": "vasynth-waldorfq-banshee",
                "gain": "-5.0dB",
                "pan": 0.24,
                "auto": {
                    "vow": {"points": pts_list([(120, 0.24), (152, 0.92), (184, 0.32), (288, 0.48), (344, 0.84)])},
                    "cut": {"points": pts_list([(120, 0.48), (156, 0.88), (184, 0.56), (312, 0.78)])},
                },
                "patch": {
                    "synth": {
                        "layers": [{"type": "vasynth", "vasynth": {
                            "kind": "waldorfq", "detune": 0.60, "drive": 0.40, "spread": 0.74,
                            "cutoff": {"value": 0.44, "mod": [{"src": "auto.cut", "amount": 0.46}]},
                            "res": 0.44, "mod_amt": 0.58,
                        }}],
                        "amp": "a=5ms d=160ms s=0.84 r=160ms",
                    },
                    "fx": [
                        {
                            "type": "talkbox", "kind": "banshee",
                            "vowel": {"value": 0.20, "mod": [{"src": "auto.vow", "amount": 0.72}]},
                            "jaw": 0.76, "drive": 0.52, "tube": 0.72, "spread": 0.60, "mix": 0.88,
                        },
                    ],
                },
                "score": t_waldorf.text(END),
            },
            {
                "name": "vasynth-supernova-korgvocal",
                "gain": "-5.6dB",
                "pan": -0.14,
                "patch": {
                    "synth": {
                        "layers": [{"type": "vasynth", "vasynth": {
                            "kind": "supernova", "detune": 0.66, "drive": 0.30, "spread": 0.78,
                            "cutoff": 0.68, "res": 0.32, "mod_amt": 0.48,
                        }}],
                        "amp": "a=12ms d=200ms s=0.82 r=220ms",
                    },
                    "fx": [
                        "talkbox kind=korgvocal vowel=0.52 jaw=0.72 drive=0.34 tube=0.66 spread=0.66 mix=0.88",
                    ],
                },
                "score": t_super.text(END),
            },
            {
                "name": "vasynth-an1x-humanizer",
                "gain": "-5.0dB",
                "pan": 0.16,
                "patch": {
                    "synth": {
                        "layers": [{"type": "vasynth", "vasynth": {
                            "kind": "an1x", "detune": 0.52, "drive": 0.34, "spread": 0.72,
                            "cutoff": 0.74, "res": 0.38, "mod_amt": 0.54,
                        }}],
                        "amp": "a=6ms d=160ms s=0.82 r=170ms",
                    },
                    "fx": [
                        "talkbox kind=humanizer vowel=0.64 jaw=0.74 drive=0.40 tube=0.70 spread=0.58 mix=0.88",
                    ],
                },
                "score": t_an1x.text(END),
            },
            {
                "name": "vasynth-jd800-robotalk",
                "gain": "-5.4dB",
                "pan": -0.26,
                "patch": {
                    "synth": {
                        "layers": [{"type": "vasynth", "vasynth": {
                            "kind": "jd800", "detune": 0.58, "drive": 0.28, "spread": 0.78,
                            "cutoff": 0.78, "res": 0.34, "mod_amt": 0.62,
                        }}],
                        "amp": "a=4ms d=180ms s=0.82 r=220ms",
                    },
                    "fx": [
                        "talkbox kind=robotalk vowel=0.72 jaw=0.76 drive=0.38 tube=0.74 spread=0.62 mix=0.86",
                    ],
                },
                "score": t_jd800.text(END),
            },

            # --- 2. ALL 5 GAGAKU COURT INSTRUMENTS ---
            {
                "name": "gagaku-hichiriki-atlas",
                "gain": "-6.2dB",
                "pan": 0.28,
                "patch": {
                    "synth": {
                        "layers": [{"type": "gagaku", "gagaku": {
                            "kind": "hichiriki", "chamber": 0.68, "drone": 0.44, "spread": 0.72,
                            "enbai": 0.52, "edge": 0.64, "breath": 0.36,
                        }}],
                        "amp": "a=24ms d=220ms s=0.86 r=240ms",
                    },
                    "fx": ["chamber kind=musikverein decay=0.42 damp=0.48 spin=0.22 predelay=0.10 spread=0.72 mix=0.22"],
                },
                "score": t_hichiriki.text(END),
            },
            {
                "name": "gagaku-biwa-chamber",
                "gain": "-5.4dB",
                "pan": -0.18,
                "patch": {
                    "synth": {
                        "layers": [{"type": "gagaku", "gagaku": {
                            "kind": "biwa", "chamber": 0.70, "drone": 0.48, "spread": 0.74,
                            "enbai": 0.44, "edge": 0.70, "breath": 0.32,
                        }}],
                        "amp": "a=2ms d=180ms s=0.82 r=180ms",
                    },
                    "fx": ["chamber kind=musikverein decay=0.38 damp=0.50 spin=0.20 predelay=0.08 spread=0.70 mix=0.20"],
                },
                "score": t_biwa.text(END),
            },
            {
                "name": "gagaku-ryuteki-scherzo",
                "gain": "-6.0dB",
                "pan": 0.22,
                "patch": {
                    "synth": {
                        "layers": [{"type": "gagaku", "gagaku": {
                            "kind": "ryuteki", "chamber": 0.66, "drone": 0.36, "spread": 0.74,
                            "enbai": 0.48, "edge": 0.62, "breath": 0.44,
                        }}],
                        "amp": "a=22ms d=200ms s=0.86 r=240ms",
                    },
                    "fx": ["chamber kind=musikverein decay=0.44 damp=0.46 spin=0.24 predelay=0.10 spread=0.74 mix=0.24"],
                },
                "score": t_ryuteki.text(END),
            },
            {
                "name": "gagaku-ajaeng-sanctuary",
                "gain": "-5.8dB",
                "pan": -0.12,
                "patch": {
                    "synth": {
                        "layers": [{"type": "gagaku", "gagaku": {
                            "kind": "ajaeng", "chamber": 0.72, "drone": 0.60, "spread": 0.74,
                            "enbai": 0.42, "edge": 0.56, "breath": 0.38,
                        }}],
                        "amp": "a=48ms d=260ms s=0.88 r=320ms",
                    },
                    "fx": ["chamber kind=musikverein decay=0.46 damp=0.46 spin=0.22 predelay=0.10 spread=0.74 mix=0.24"],
                },
                "score": t_ajaeng.text(END),
            },
            {
                "name": "gagaku-dungchen-temple",
                "gain": "-6.2dB",
                "pan": 0.10,
                "patch": {
                    "synth": {
                        "layers": [{"type": "gagaku", "gagaku": {
                            "kind": "dungchen", "chamber": 0.76, "drone": 0.64, "spread": 0.70,
                            "enbai": 0.34, "edge": 0.58, "breath": 0.40,
                        }}],
                        "amp": "a=60ms d=260ms s=0.88 r=300ms",
                    },
                },
                "score": t_dungchen.text(END),
            },

            # --- 3. ALL 5 NEW LIBGUARD-CLEAN ORCHPERC PATCHES ---
            {
                "name": "orchperc-chimes-cathedral",
                "gain": "-5.2dB",
                "pan": -0.24,
                "patch": {"extends": "orchperc-chimes"},
                "score": t_chimes.text(END),
            },
            {
                "name": "orchperc-glockenspiel-crystal",
                "gain": "-6.0dB",
                "pan": 0.26,
                "patch": {"extends": "orchperc-glockenspiel"},
                "score": t_glock.text(END),
            },
            {
                "name": "orchperc-xylophone-scherzo",
                "gain": "-5.4dB",
                "pan": -0.20,
                "patch": {"extends": "orchperc-xylophone"},
                "score": t_xylo.text(END),
            },
            {
                "name": "orchperc-castanets-flam",
                "gain": "-6.0dB",
                "pan": 0.18,
                "patch": {"extends": "orchperc-castanets"},
                "score": t_cast.text(END),
            },
            {
                "name": "orchperc-templeblock-pulse",
                "gain": "-5.2dB",
                "pan": -0.14,
                "patch": {"extends": "orchperc-templeblock"},
                "score": t_temple.text(END),
            },

            # --- 4. FOUNDATION ---
            {
                "name": "bassamp-svt-atlas",
                "gain": "-2.6dB",
                "pan": 0.0,
                "patch": {"extends": "bassamp-svt"},
                "score": t_bass.text(END),
            },
            {
                "name": "drumbox-tr909-atlas",
                "gain": "-2.4dB",
                "pan": 0.0,
                "patch": {"extends": "drumbox-tr909"},
                "score": t_kit.text(END),
            },
        ],
        "master": {
            "gain": "0.0dB",
            "fx": [
                "gain gain=-3.2dB",
                "filter kind=hp cutoff=28Hz",
                "filter kind=lowshelf cutoff=380Hz gain=6.8dB",
                "filter kind=peak cutoff=3000Hz q=0.65 gain=-5.4dB",
                "filter kind=highshelf cutoff=5600Hz gain=-9.0dB",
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
