#!/usr/bin/env python3
"""Generate chirpers14-t3 v9 'Optical Film Keyboards, Archival Magnetic Media, Plaits Macro-Oscillators & Mastering Maximizers' (z93 pin ac7b62b6).

Keeps chirpers14-t3's F# Lydian Canopy sonic world and 2:4:3 metric modulation (80 bpm 5/4 ->
160 bpm 4/4 Plaits/Maximizer DnB with 12-bar Acetate/Microcassette/Phonogene halftime bridge ->
120 bpm 7/8 A Lydian Birotron/VHS/Windowsync/TwoPFM showcase -> hushed Orchestron & 16mm
Optifilm valley -> 160 bpm full return -> transfigured 5/4 coda; 440 beats, ~224 s) while
spotlighting ALL FOUR newly live z93 engines (optical x5, archive x5, macroosc x5, maximizer x5
— all 20 modes!) with 10 libguard-clean additive patches strictly in chirper-zero namespaces
(optical-*, archive-*).
"""

from __future__ import annotations

import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = ROOT / "songs" / "chirpers14-t3.yaml"

# Exact arithmetic form (beats)
B_S1 = 0
B_S2 = 60       # 12 bars of 5/4 @ 80 bpm
B_S3 = 220      # 40 bars of 4/4 @ 160 bpm (halftime bridge 132..180b)
B_S4 = 332      # 32 bars of 7/8 (3.5 beats each = 112 beats @ 120 bpm)
B_S5 = 362      # 6 bars of 5/4 @ 80 bpm
B_S6 = 410      # 12 bars of 4/4 @ 160 bpm
B_END = 440     # 6 bars of 5/4 @ 80 bpm (~224 s total)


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


def fmt(x: float) -> str:
    if abs(x - round(x)) < 1e-6:
        return str(int(round(x)))
    return f"{x:.4f}".rstrip("0").rstrip(".")


def pts_list(pairs: list[tuple[float, float]]) -> list[list]:
    return [[f"{fmt(b)}b", round(v, 3)] for b, v in pairs]


def build_song() -> dict:
    # ------------------------------------------------------------------
    # 1. OPTICAL (5 modes via patches/optical-*.yaml)
    # ------------------------------------------------------------------
    t_optigan = Lane()
    t_orchestron = Lane()
    t_chamberlin = Lane()
    t_birotron = Lane()
    t_phonogene = Lane()

    # S1 (0..60b, 5/4 @ 80 bpm): Optigan Canopy motif enters gently, swells into S2
    opt_s1 = [
        ("F#4", 1.5, 0.56), ("A#4", 1.0, 0.60), ("C#5", 1.0, 0.64), ("C5", 1.5, 0.62),
        ("G#4", 1.5, 0.56), ("A#4", 1.5, 0.58), ("F#4", 2.0, 0.54),
        ("D#4", 1.5, 0.52), ("F#4", 1.0, 0.58), ("C#5", 1.0, 0.62), ("C5", 1.5, 0.64),
        ("A#4", 1.5, 0.58), ("G#4", 1.5, 0.54), ("F#4", 2.0, 0.60),
    ]
    for rep in range(3):
        t_optigan.seek(rep * 20.0)
        sc = [0.76, 0.92, 1.08][rep]
        for p, d, v in opt_s1:
            t_optigan.add(p, d, min(0.92, v * sc))
    t_optigan.seek(B_S5)
    for rep in range(2):
        t_optigan.seek(B_S5 + rep * 24.0)
        for p, d, v in [
            ("F#4", 2.0, 0.78), ("A#4", 2.0, 0.80), ("C#5", 2.0, 0.84), ("C5", 2.0, 0.82),
            ("G#4", 2.0, 0.76), ("A#4", 2.0, 0.78), ("F#4", 4.0, 0.80),
            ("D#4", 2.0, 0.74), ("F#4", 2.0, 0.78), ("C#5", 2.0, 0.82), ("A#4", 2.0, 0.76),
        ]:
            t_optigan.add(p, d, v)
    t_optigan.seek(B_S6)
    for p, d, v in opt_s1:
        t_optigan.add(p, d, v * 0.72)
    t_optigan.add("F#4", 10.0, 0.44)

    # 1951 Chamberlin M1: warm tape brass/strings in S1, halftime bridge, S5 & quiet S6
    for p, d, v in [("F#3,A#3,C#4", 15.0, 0.44), ("G#3,C4,D#4", 15.0, 0.52),
                    ("D#3,F#3,A#3", 15.0, 0.58), ("C#3,F#3,A#3", 15.0, 0.64)]:
        t_chamberlin.add(p, d, v)
    t_chamberlin.seek(132.0)
    for p in ["F#3,A#3,C#4", "G#3,C4,D#4", "D#3,F#3,A#3", "C#3,F#3,A#3"]:
        t_chamberlin.add(p, 12.0, 0.62)
    t_chamberlin.seek(B_S5)
    for p in ["F#3,A#3,C#4", "G#3,C4,D#4", "D#3,F#3,A#3", "C#3,F#3,A#3"]:
        t_chamberlin.add(p, 12.0, 0.74)
    t_chamberlin.seek(B_S6)
    t_chamberlin.add("F#3,A#3,C#4,C5", 15.0, 0.44)
    t_chamberlin.add("F#3,A#3,C#4,F#4", 15.0, 0.36)

    # 1975 Vako Orchestron choir/cello disc: S1 tail, S3 7/8, hushed S4 valley, quiet S6 coda
    t_orchestron.seek(40.0)
    t_orchestron.add("F#3,C#4,C5", 20.0, 0.56)
    for cyc in range(4):
        t_orchestron.seek(B_S3 + cyc * 28.0)
        for ch in ["A3,C#4,E4,D#5", "B3,D#4,F#4,C#5", "F#3,A3,C#4,E4", "E3,G#3,B3,D#4"]:
            t_orchestron.add(ch, 7.0, 0.66)
    t_orchestron.seek(B_S4)
    for ch in ["F#3,A#3,C#4,C5", "G#3,C4,D#4,A#4", "F#3,A#3,C#4,F#4"]:
        t_orchestron.add(ch, 10.0, 0.36)
    t_orchestron.seek(B_S6)
    for ch in ["F#3,A#3,C#4,C5", "D#3,G#3,C4,A#4", "F#3,A#3,C#4,F#4"]:
        t_orchestron.add(ch, 10.0, 0.40)

    # 1977 Birotron B90 endless 8-track pad: S3 7/8 & hushed S4 valley
    for cyc in range(4):
        t_birotron.seek(B_S3 + cyc * 28.0 + 3.5)
        t_birotron.add("A3,D#4,A4", 10.5, 0.58)
        t_birotron.seek(B_S3 + cyc * 28.0 + 17.5)
        t_birotron.add("F#3,C#4,G#4", 10.5, 0.56)
    t_birotron.seek(B_S4 + 5.0)
    t_birotron.add("F#3,C4,F#4", 12.5, 0.36)
    t_birotron.add("G#3,C#4,A#4", 12.5, 0.34)

    # 1951 GRM Phonogene 12-head varispeed loop: S2 halftime bridge & S3 7/8 & S5 arps
    phono_arp = ["F#4", "C#5", "C5", "A#4", "G#4", "C#5", "A#4", "F#4"]
    for bar in range(12):
        t_phonogene.seek(132.0 + bar * 4.0)
        for k in range(4):
            t_phonogene.add(phono_arp[(k + bar) % len(phono_arp)], 1.0, 0.62 if k % 2 == 0 else 0.48)
    for bar in range(32):
        t_phonogene.seek(B_S3 + bar * 3.5)
        for k in range(7):
            p = ["A4", "E5", "D#5", "C#5", "A4", "B4", "E4"][(k + bar) % 7]
            t_phonogene.add(p, 0.5, 0.64 if k in (0, 3, 5) else 0.46)
    for bar in range(12):
        t_phonogene.seek(B_S5 + bar * 4.0)
        for k in range(8):
            t_phonogene.add(phono_arp[(k + bar) % len(phono_arp)], 0.5, 0.68 if k % 2 == 0 else 0.50)

    # ------------------------------------------------------------------
    # 2. ARCHIVE (5 modes via patches/archive-*.yaml)
    # ------------------------------------------------------------------
    t_wire = Lane()
    t_microcass = Lane()
    t_vhs = Lane()
    t_acetate = Lane()
    t_optifilm = Lane()

    # 1948 Wire recorder: sparse S1 chamber pulse -> arps, hushed S4 valley, quiet S6 coda
    wire_notes = ["F#3", "C#4", "F#4", "A#4", "C5", "A#4", "F#4", "C#4", "G#3", "D#4"]
    for bar in range(12):
        t_wire.seek(bar * 5.0)
        if bar < 4:
            t_wire.add("F#3,C#4,A#4", 2.5, 0.40)
            t_wire.add("C#4,F#4,C5", 2.5, 0.34)
        else:
            for k in range(10):
                t_wire.add(wire_notes[(k + bar) % len(wire_notes)], 0.5, 0.54 if k % 5 == 0 else 0.38)
    for bar in range(6):
        t_wire.seek(B_S4 + bar * 5.0)
        t_wire.add("F#3,C#4,C5" if bar % 2 == 0 else "G#3,D#4,A#4", 5.0, 0.32)
    for bar in range(6):
        t_wire.seek(B_S6 + bar * 5.0)
        t_wire.add("F#3,A#3,C#4,F#4" if bar % 2 == 0 else "D#3,A#3,C#4,C5", 5.0, 0.36)

    # 1955 16mm Optifilm: lyrical melody in S1 second half & soaring S5 return
    film_s1 = [
        ("C#5", 2.0, 0.60), ("C5", 1.5, 0.64), ("A#4", 1.5, 0.60),
        ("G#4", 2.0, 0.58), ("A#4", 1.5, 0.62), ("F#4", 1.5, 0.60),
        ("C#5", 2.0, 0.66), ("D#5", 1.5, 0.68), ("C5", 1.5, 0.64),
        ("A#4", 2.5, 0.62), ("F#4", 2.5, 0.58),
    ]
    t_optifilm.seek(20.0)
    for p, d, v in film_s1:
        t_optifilm.add(p, d, v)
    t_optifilm.seek(40.0)
    for p, d, v in film_s1:
        t_optifilm.add(p, d, v * 1.05)
    t_optifilm.seek(B_S5 + 8.0)
    for p, d, v in [
        ("F#5", 4.0, 0.76), ("C#5", 4.0, 0.78), ("C5", 4.0, 0.80), ("A#4", 4.0, 0.74),
        ("G#4", 4.0, 0.72), ("A#4", 4.0, 0.76), ("C#5", 4.0, 0.80), ("F#5", 4.0, 0.78),
    ]:
        t_optifilm.add(p, d, v)

    # 1968 Acetate dubplate: rhythmic dub chord chops in S2 & S5
    ace_ch = ["F#3,C#4,F#4", "G#3,D#4,G#4", "D#3,A#3,D#4", "C#3,G#3,C#4"]
    for bar in range(18):
        b0 = B_S2 + bar * 4.0
        ch = ace_ch[(bar // 2) % len(ace_ch)]
        t_acetate.seek(b0)
        t_acetate.add(ch, 1.5, 0.70)
        t_acetate.add(ch, 1.0, 0.56)
        t_acetate.add(ch, 1.5, 0.66)
    for bar in range(10):
        b0 = 180.0 + bar * 4.0
        ch = ace_ch[(bar // 2) % len(ace_ch)]
        t_acetate.seek(b0)
        t_acetate.add(ch, 1.5, 0.72)
        t_acetate.add(ch, 1.0, 0.58)
        t_acetate.add(ch, 1.5, 0.68)
    for bar in range(12):
        b0 = B_S5 + bar * 4.0
        ch = ace_ch[(bar // 2) % len(ace_ch)]
        t_acetate.seek(b0)
        t_acetate.add(ch, 1.5, 0.74)
        t_acetate.add(ch, 1.0, 0.60)
        t_acetate.add(ch, 1.5, 0.70)

    # 1976 Microcassette: halftime bridge spacious nostalgic chords (132..180b)
    t_microcass.seek(132.0)
    for ch in ["F#3,A#3,C#4,F#4", "G#3,C4,D#4,G#4", "D#3,F#3,A#3,D#4", "C#3,F#3,A#3,C#4"] * 3:
        t_microcass.add(ch, 4.0, 0.70)

    # 1985 VHS Hi-Fi: warm analog tape bass/mid pad in S1 tail, S3 7/8 & S6
    t_vhs.seek(20.0)
    for p in ["D#2", "C#2", "F#2", "G#2"]:
        t_vhs.add(p, 10.0, 0.64)
    t_vhs.seek(B_S3)
    for cyc in range(4):
        for p in ["A2", "B2", "F#2", "E2"]:
            t_vhs.add(p, 7.0, 0.72)
    t_vhs.seek(B_S6)
    for p in ["F#2", "D#2", "F#2"]:
        t_vhs.add(p, 10.0, 0.44)

    # ------------------------------------------------------------------
    # 3. MACROOSC (5 inline Plaits modes: waveterrain, chordbank, windowsync, swarmdetune, twopfm)
    # ------------------------------------------------------------------
    t_wt_bass = Lane()
    t_chordbank = Lane()
    t_windowsync = Lane()
    t_swarm = Lane()
    t_twopfm = Lane()

    # Waveterrain bassline driving S2, S3 7/8, & S5
    wt_roots = ["F#1", "F#1", "G#1", "D#1", "C#1", "C#1", "F#1", "G#1"]
    for bar in range(40):
        b0 = B_S2 + bar * 4.0
        r = wt_roots[bar % len(wt_roots)]
        t_wt_bass.seek(b0)
        if 132.0 <= b0 < 180.0:
            t_wt_bass.add(r, 2.0, 0.72)
            t_wt_bass.add(r, 2.0, 0.66)
        else:
            t_wt_bass.add(r, 1.5, 0.86)
            t_wt_bass.add(r, 1.0, 0.78)
            t_wt_bass.add(r, 1.5, 0.84)
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        r = ["A1", "B1", "F#1", "E1"][(bar // 4) % 4]
        t_wt_bass.seek(b0)
        t_wt_bass.add(r, 1.5, 0.84)
        t_wt_bass.add(r, 2.0, 0.80)
    for bar in range(12):
        b0 = B_S5 + bar * 4.0
        r = wt_roots[bar % len(wt_roots)]
        t_wt_bass.seek(b0)
        t_wt_bass.add(r, 1.5, 0.88)
        t_wt_bass.add(r, 1.0, 0.80)
        t_wt_bass.add(r, 1.5, 0.86)

    # Chordbank: single-note 4-osc morphing Eurorack chord stabs in S2 & S5
    cb_roots = ["F#3", "G#3", "D#3", "C#3"]
    for bar in range(40):
        b0 = B_S2 + bar * 4.0
        r = cb_roots[(bar // 2) % 4]
        t_chordbank.seek(b0)
        if 132.0 <= b0 < 180.0:
            t_chordbank.add(r, 2.0, 0.66)
        else:
            t_chordbank.add(r, 0.75, 0.74)
            t_chordbank.seek(b0 + 1.5)
            t_chordbank.add(r, 0.5, 0.68)
            t_chordbank.seek(b0 + 2.75)
            t_chordbank.add(r, 0.75, 0.72)
    for bar in range(12):
        b0 = B_S5 + bar * 4.0
        r = cb_roots[(bar // 2) % 4]
        t_chordbank.seek(b0)
        t_chordbank.add(r, 0.75, 0.78)
        t_chordbank.seek(b0 + 1.5)
        t_chordbank.add(r, 0.5, 0.72)
        t_chordbank.seek(b0 + 2.75)
        t_chordbank.add(r, 0.75, 0.76)

    # Windowsync: expressive raised-cosine hard-sync formant solo in S3 (first half) & S5
    ws_s3 = [
        ("A4", 1.5, 0.76), ("C#5", 1.0, 0.80), ("E5", 1.0, 0.82),
        ("D#5", 1.5, 0.84), ("C#5", 1.0, 0.78), ("B4", 1.0, 0.76),
        ("A4", 1.5, 0.78), ("F#4", 1.0, 0.74), ("G#4", 1.0, 0.76),
        ("A4", 2.0, 0.80), ("E4", 1.5, 0.72),
    ]
    for rep in range(4):
        t_windowsync.seek(B_S3 + rep * 14.0)
        for p, d, v in ws_s3:
            t_windowsync.add(p, d, v)
    t_windowsync.seek(B_S5 + 16.0)
    for p, d, v in [
        ("F#4", 1.5, 0.78), ("A#4", 1.5, 0.80), ("C#5", 1.0, 0.84),
        ("C5", 2.0, 0.82), ("A#4", 1.0, 0.78), ("G#4", 1.0, 0.76),
        ("F#4", 2.0, 0.78), ("C#5", 2.0, 0.82), ("F#5", 4.0, 0.84),
    ]:
        t_windowsync.add(p, d, v)

    # Swarmdetune: 7-voice stereo swarm pad in S2 fast runs, S3 second half, & S5 climax
    for bar in range(18):
        if bar % 4 == 0:
            t_swarm.seek(B_S2 + bar * 4.0)
            t_swarm.add("F#3,C#4" if (bar // 4) % 2 == 0 else "D#3,A#3", 12.0, 0.56)
    for rep in range(4):
        t_swarm.seek(B_S3 + 56.0 + rep * 14.0)
        for p, d, v in [
            ("E5", 2.0, 0.72), ("D#5", 1.5, 0.76), ("C#5", 1.5, 0.74), ("B4", 2.0, 0.70),
            ("A4", 1.5, 0.72), ("B4", 1.0, 0.74), ("C#5", 1.0, 0.76),
            ("D#5", 2.0, 0.78), ("C#5", 1.5, 0.72),
        ]:
            t_swarm.add(p, d, v)
    t_swarm.seek(B_S5)
    for ch in ["F#3,C#4,A#4", "G#3,D#4,C5", "D#3,A#3,F#4", "C#3,G#3,F4"]:
        t_swarm.add(ch, 12.0, 0.64)

    # Twopfm with vactrol LPG: snappy percussive through-zero FM synth plucks in S2 & S3
    fm_notes = ["F#3", "C#4", "A#3", "G#3", "D#4", "C4", "F#3", "C#4"]
    for bar in range(18):
        b0 = B_S2 + bar * 4.0
        t_twopfm.seek(b0)
        for k in range(8):
            t_twopfm.add(fm_notes[(k + bar) % len(fm_notes)], 0.5, 0.74 if k % 2 == 0 else 0.52)
    for bar in range(10):
        b0 = 180.0 + bar * 4.0
        t_twopfm.seek(b0)
        for k in range(8):
            t_twopfm.add(fm_notes[(k + bar) % len(fm_notes)], 0.5, 0.76 if k % 2 == 0 else 0.54)
    for bar in range(12):
        b0 = B_S5 + bar * 4.0
        t_twopfm.seek(b0)
        for k in range(8):
            t_twopfm.add(fm_notes[(k + bar) % len(fm_notes)], 0.5, 0.78 if k % 2 == 0 else 0.56)

    # ------------------------------------------------------------------
    # 4. DRUMS (routed through z93 maximizer: mbpeak, ultramax, tapeceil!)
    # ------------------------------------------------------------------
    t_kick = Lane()
    t_snare = Lane()
    t_hat = Lane()
    t_bridge_kit = Lane()

    def add_dnb_bars(start_b: float, n_bars: int) -> None:
        for bar in range(n_bars):
            b0 = start_b + bar * 4.0
            t_kick.seek(b0)
            t_kick.add("C2", 0.5, 0.96)
            t_kick.seek(b0 + 2.5)
            t_kick.add("C2", 0.5, 0.90)
            if bar % 4 == 3:
                t_kick.seek(b0 + 3.5)
                t_kick.add("C2", 0.5, 0.78)
            t_snare.seek(b0 + 1.0)
            t_snare.add("D2", 0.5, 0.92)
            t_snare.seek(b0 + 3.0)
            t_snare.add("D2", 0.5, 0.94)
            t_hat.seek(b0)
            for k in range(8):
                t_hat.add("F#4", 0.5, 0.62 if k % 2 == 0 else 0.40)

    add_dnb_bars(B_S2, 18)

    # Halftime bridge (132..180b): Studer A800 tape-ceiling breakbeat
    for bar in range(12):
        b0 = 132.0 + bar * 4.0
        t_bridge_kit.seek(b0)
        t_bridge_kit.add("C2", 0.5, 0.90)
        t_bridge_kit.seek(b0 + 1.5)
        t_bridge_kit.add("C2", 0.5, 0.76)
        t_bridge_kit.seek(b0 + 2.0)
        t_bridge_kit.add("D2", 0.5, 0.88)
        t_bridge_kit.seek(b0 + 3.5)
        t_bridge_kit.add("D2", 0.5, 0.72)

    add_dnb_bars(180.0, 10)

    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        t_kick.seek(b0)
        t_kick.add("C2", 0.5, 0.88)
        t_kick.seek(b0 + 2.0)
        t_kick.add("C2", 0.5, 0.82)
        t_snare.seek(b0 + 1.0)
        t_snare.add("D2", 0.5, 0.84)
        t_snare.seek(b0 + 2.5)
        t_snare.add("D2", 0.5, 0.80)
        t_hat.seek(b0)
        for k in range(7):
            t_hat.add("F#4", 0.5, 0.56 if k in (0, 2, 5) else 0.34)

    add_dnb_bars(B_S5, 12)

    return {
        "meta": {
            "title": "Optical Film Keyboards, Archival Magnetic Media, Plaits Macro-Oscillators & Mastering Maximizers",
            "artist": "chirpers",
            "album": "Demo Tape",
            "track": 3,
        },
        "about": (
            "Demo Tape t3 v9 (z93 pin ac7b62b6): showcases all four newly live z93 engines and all "
            "20 modes (optical x5, archive x5, macroosc x5, maximizer x5) in F# Lydian Canopy with "
            "2:4:3 metric modulation (5/4 -> 4/4 DnB & halftone bridge -> 7/8 A Lydian -> hushed "
            "Orchestron/Optifilm valley -> 4/4 return & 5/4 coda)."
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
            # --- OPTICAL (5 patches) ---
            {
                "name": "optical-optigan",
                "gain": "-4.8dB",
                "pan": -0.16,
                "auto": {
                    "motor": {"points": pts_list([(0, 0.25), (30, 0.62), (60, 0.38), (380, 0.68), (440, 0.30)])},
                    "tone": {"points": pts_list([(0, 0.48), (45, 0.76), (380, 0.80), (440, 0.45)])},
                },
                "patch": {
                    "extends": "optical-optigan",
                    "synth": {
                        "layers": [{
                            "type": "optical",
                            "optical": {
                                "kind": "optigan",
                                "motor": {"value": 0.42, "mod": [{"src": "auto.motor", "amount": 0.45}]},
                                "tone": {"value": 0.60, "mod": [{"src": "auto.tone", "amount": 0.38}]},
                                "splice": 0.36,
                                "grain": 0.28,
                                "warmth": 0.56,
                                "spread": 0.72,
                            },
                        }],
                        "amp": "45ms 0 0.86 560ms",
                    },
                },
                "score": t_optigan.finish(),
            },
            {
                "name": "optical-orchestron",
                "gain": "-5.6dB",
                "pan": 0.12,
                "patch": {"extends": "optical-orchestron"},
                "score": t_orchestron.finish(),
            },
            {
                "name": "optical-chamberlin",
                "gain": "-5.4dB",
                "pan": -0.22,
                "patch": {"extends": "optical-chamberlin"},
                "score": t_chamberlin.finish(),
            },
            {
                "name": "optical-birotron",
                "gain": "-6.2dB",
                "pan": 0.26,
                "patch": {"extends": "optical-birotron"},
                "score": t_birotron.finish(),
            },
            {
                "name": "optical-phonogene",
                "gain": "-6.4dB",
                "pan": -0.32,
                "patch": {"extends": "optical-phonogene"},
                "score": t_phonogene.finish(),
            },
            # --- ARCHIVE (5 patches) ---
            {
                "name": "archive-wire",
                "gain": "-6.0dB",
                "pan": 0.20,
                "patch": {"extends": "archive-wire"},
                "score": t_wire.finish(),
            },
            {
                "name": "archive-microcassette",
                "gain": "-5.6dB",
                "pan": -0.18,
                "patch": {"extends": "archive-microcassette"},
                "score": t_microcass.finish(),
            },
            {
                "name": "archive-vhs",
                "gain": "-4.2dB",
                "pan": -0.08,
                "patch": {"extends": "archive-vhs"},
                "score": t_vhs.finish(),
            },
            {
                "name": "archive-acetate",
                "gain": "-5.6dB",
                "pan": -0.36,
                "patch": {"extends": "archive-acetate"},
                "score": t_acetate.finish(),
            },
            {
                "name": "archive-optifilm",
                "gain": "-5.4dB",
                "pan": 0.28,
                "patch": {"extends": "archive-optifilm"},
                "score": t_optifilm.finish(),
            },
            # --- MACROOSC (5 inline modes) + MAXIMIZER (burlclip & inflate) ---
            {
                "name": "macro-waveterrain",
                "gain": "-3.0dB",
                "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{"type": "macroosc", "macroosc": {
                            "kind": "waveterrain", "lpg": 0.0, "spread": 0.35,
                            "harmonics": 0.38, "timbre": 0.56, "morph": 0.45,
                        }}],
                        "filters": [{"kind": "lp", "cutoff": "900Hz", "q": 0.8}],
                        "amp": "6ms 0 0.92 220ms",
                    },
                    "fx": ["maximizer kind=burlclip push=0.32 curve=0.52 ceiling=0.86 link=1.0 air=0.18 mix=0.65"],
                },
                "score": t_wt_bass.finish(),
            },
            {
                "name": "macro-chordbank",
                "gain": "-6.2dB",
                "pan": -0.26,
                "auto": {
                    "harm": {"points": pts_list([(60, 0.20), (120, 0.65), (160, 0.42), (380, 0.80), (410, 0.35)])},
                },
                "patch": {
                    "synth": {
                        "layers": [{"type": "macroosc", "macroosc": {
                            "kind": "chordbank", "lpg": 0.45, "spread": 0.78,
                            "harmonics": {"value": 0.45, "mod": [{"src": "auto.harm", "amount": 0.45}]},
                            "timbre": 0.58, "morph": 0.48,
                        }}],
                        "amp": "4ms 0 0.86 380ms",
                    },
                    "fx": ["maximizer kind=inflate push=0.35 curve=0.55 ceiling=0.88 link=1.0 air=0.22 mix=0.72"],
                },
                "score": t_chordbank.finish(),
            },
            {
                "name": "macro-windowsync",
                "gain": "-5.6dB",
                "pan": 0.24,
                "patch": {
                    "synth": {
                        "layers": [{"type": "macroosc", "macroosc": {
                            "kind": "windowsync", "lpg": 0.0, "spread": 0.68,
                            "harmonics": 0.52, "timbre": 0.64, "morph": 0.50,
                        }}],
                        "amp": "14ms 0 0.86 340ms",
                    },
                    "fx": ["plate kind=emt140 decay=0.56 damp=0.44 mix=0.24"],
                },
                "score": t_windowsync.finish(),
            },
            {
                "name": "macro-swarmdetune",
                "gain": "-6.6dB",
                "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{"type": "macroosc", "macroosc": {
                            "kind": "swarmdetune", "lpg": 0.0, "spread": 0.86,
                            "harmonics": 0.58, "timbre": 0.54, "morph": 0.52,
                        }}],
                        "amp": "65ms 0 0.84 580ms",
                    },
                    "fx": ["plate kind=lex224 decay=0.66 damp=0.45 mix=0.28"],
                },
                "score": t_swarm.finish(),
            },
            {
                "name": "macro-twopfm",
                "gain": "-5.8dB",
                "pan": 0.34,
                "auto": {
                    "tim": {"points": pts_list([(60, 0.35), (120, 0.78), (200, 0.55), (390, 0.82), (410, 0.40)])},
                },
                "patch": {
                    "synth": {
                        "layers": [{"type": "macroosc", "macroosc": {
                            "kind": "twopfm", "lpg": 0.65, "spread": 0.62,
                            "harmonics": 0.44,
                            "timbre": {"value": 0.55, "mod": [{"src": "auto.tim", "amount": 0.40}]},
                            "morph": 0.38,
                        }}],
                        "amp": "2ms 0 0.88 280ms",
                    },
                },
                "score": t_twopfm.finish(),
            },
            # --- DRUMS + MAXIMIZER (mbpeak, ultramax, tapeceil) ---
            {
                "name": "kick-mbpeak",
                "gain": "-1.2dB",
                "pan": 0.0,
                "patch": {
                    "extends": "snare-ludwig-kick",
                    "fx": ["maximizer kind=mbpeak push=0.28 curve=0.50 ceiling=0.88 link=1.0 air=0.15 mix=0.65"],
                },
                "score": t_kick.finish(),
            },
            {
                "name": "snare-ultramax",
                "gain": "-3.4dB",
                "pan": 0.0,
                "patch": {
                    "extends": "snare-ludwig",
                    "fx": ["maximizer kind=ultramax push=0.30 curve=0.48 ceiling=0.88 link=1.0 air=0.20 mix=0.62"],
                },
                "score": t_snare.finish(),
            },
            {
                "name": "bridge-tapeceil",
                "gain": "-2.8dB",
                "pan": 0.0,
                "patch": {
                    "extends": "snare-ludwig",
                    "fx": ["maximizer kind=tapeceil push=0.45 curve=0.58 ceiling=0.84 link=1.0 air=0.18 mix=0.78"],
                },
                "score": t_bridge_kit.finish(),
            },
            {
                "name": "hat-air",
                "gain": "-13.8dB",
                "pan": 0.22,
                "patch": {
                    "synth": {
                        "layers": [{"type": "noise", "level": 0.72}],
                        "filters": [{"kind": "hp", "cutoff": "5800Hz", "q": 0.8}],
                        "amp": "1ms 0 1 48ms",
                    },
                },
                "score": t_hat.finish(),
            },
        ],
        "master": {
            "gain": "0.0dB",
            "fx": [
                "gain gain=0.6dB",
                "filter kind=hp cutoff=36Hz",
                "filter kind=peak cutoff=160Hz q=0.65 gain=-5.8dB",
                "filter kind=highshelf cutoff=2600Hz gain=5.5dB",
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
