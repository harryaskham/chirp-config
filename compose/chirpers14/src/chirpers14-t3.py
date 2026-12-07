#!/usr/bin/env python3
"""Generate chirpers14-t3 v8 'Workstation ROMplers, Spectral Resynthesis, Vacuum-Tube Pioneers, Acoustic Soundboards & Reference Monitors' (z92 pin 9a8e2c0d).

Keeps chirpers14-t3's F# Lydian Canopy sonic world and 2:4:3 metric modulation (80 bpm 5/4 ->
160 bpm 4/4 ROMpler/Club-PA DnB with 12-bar Auratone/Boombox/Carstereo halftime bridge ->
120 bpm 7/8 A Lydian Clavioline/Ondioline/Calabash/FS1R/Neuron showcase -> hushed Photo-ANS &
M1 Universe valley -> 160 bpm full return -> transfigured 5/4 coda; 440 beats, ~224 s) while
spotlighting ALL FIVE newly live z92 engines (resynth x5, soundboard x5, rompler x5, pioneer x5,
monitor x5 — all 25 modes!) with 10 libguard-clean additive patches strictly in chirper-zero
namespaces (resynth-*, soundboard-*).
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
    # 1. RESYNTH (5 modes via patches/resynth-*.yaml)
    # ------------------------------------------------------------------
    t_k5000 = Lane()
    t_fs1r = Lane()
    t_acxel = Lane()
    t_synclavier = Lane()
    t_neuron = Lane()

    # S1 (0..60b, 5/4 @ 80 bpm): K5000S Canopy motif enters gently in bar 1, swells into S2
    k5_s1 = [
        ("F#4", 1.5, 0.56), ("A#4", 1.0, 0.60), ("C#5", 1.0, 0.64), ("C5", 1.5, 0.62),
        ("G#4", 1.5, 0.56), ("A#4", 1.5, 0.58), ("F#4", 2.0, 0.54),
        ("D#4", 1.5, 0.52), ("F#4", 1.0, 0.58), ("C#5", 1.0, 0.62), ("C5", 1.5, 0.64),
        ("A#4", 1.5, 0.58), ("G#4", 1.5, 0.54), ("F#4", 2.0, 0.60),
    ]
    for rep in range(3):
        t_k5000.seek(rep * 20.0)
        scale = [0.76, 0.92, 1.08][rep]
        for p, d, v in k5_s1:
            t_k5000.add(p, d, min(0.92, v * scale))

    # S1..S2 transition & S2: Synclavier metallic timbre-frame arps
    sync_arp = ["F#4", "C#5", "C5", "A#4", "G#4", "C#5", "A#4", "F#4"]
    t_synclavier.seek(20.0)
    for bar in range(8):
        b0 = 20.0 + bar * 5.0
        t_synclavier.seek(b0)
        t_synclavier.add("C#5" if bar % 2 == 0 else "C5", 2.5, 0.56)
        t_synclavier.add("A#4", 2.5, 0.52)
    for bar in range(18):
        b0 = B_S2 + bar * 4.0
        t_synclavier.seek(b0)
        for k in range(8):
            t_synclavier.add(sync_arp[(k + bar) % len(sync_arp)], 0.5, 0.62 if k % 2 == 0 else 0.46)
    for bar in range(10):
        b0 = 180.0 + bar * 4.0
        t_synclavier.seek(b0)
        for k in range(8):
            t_synclavier.add(sync_arp[(k + bar) % len(sync_arp)], 0.5, 0.66 if k % 2 == 0 else 0.48)
    for bar in range(12):
        b0 = B_S5 + bar * 4.0
        t_synclavier.seek(b0)
        for k in range(8):
            t_synclavier.add(sync_arp[(k + bar) % len(sync_arp)], 0.5, 0.68 if k % 2 == 0 else 0.50)

    # S2 & S5: Acxel graph-additive counter-line
    acx_s2 = [
        ("F#3,A#3,C#4", 1.5, 0.66), ("G#3,C4,D#4", 1.5, 0.64), ("F#3,A#3,C#4", 1.0, 0.62),
        ("D#3,G#3,C4", 1.5, 0.64), ("C#3,F#3,A#3", 2.5, 0.68),
    ]
    for cyc in range(9):
        t_acxel.seek(B_S2 + cyc * 8.0)
        for p, d, v in acx_s2:
            t_acxel.add(p, d, v)
    for cyc in range(5):
        t_acxel.seek(180.0 + cyc * 8.0)
        for p, d, v in acx_s2:
            t_acxel.add(p, d, v)
    for cyc in range(6):
        t_acxel.seek(B_S5 + cyc * 8.0)
        for p, d, v in acx_s2:
            t_acxel.add(p, d, v)

    # S3 (220..332b, 7/8 A Lydian), hushed S4 Valley, quiet S6 Coda: FS1R choir + Neuron spectral scapes
    fs1r_s3 = [
        ("A3,C#4,E4,D#5", 7.0, 0.66),
        ("B3,D#4,F#4,C#5", 7.0, 0.64),
        ("F#3,A3,C#4,E4", 7.0, 0.62),
        ("E3,G#3,B3,D#4", 7.0, 0.64),
    ]
    for cyc in range(4):
        t_fs1r.seek(B_S3 + cyc * 28.0)
        for p, d, v in fs1r_s3:
            t_fs1r.add(p, d, v)
    t_fs1r.seek(B_S4)
    for ch in ["F#3,A#3,C#4,C5", "G#3,C4,D#4,A#4", "F#3,A#3,C#4,F#4"]:
        t_fs1r.add(ch, 10.0, 0.36)
    t_fs1r.seek(B_S6)
    for ch in ["F#3,A#3,C#4,C5", "D#3,G#3,C4,A#4", "F#3,A#3,C#4,F#4"]:
        t_fs1r.add(ch, 10.0, 0.42)

    # Neuron warped spectral swells in S3 & hushed S4
    for cyc in range(4):
        t_neuron.seek(B_S3 + cyc * 28.0 + 3.5)
        t_neuron.add("A3,D#4,A4", 10.5, 0.58)
        t_neuron.seek(B_S3 + cyc * 28.0 + 17.5)
        t_neuron.add("F#3,C#4,G#4", 10.5, 0.56)
    t_neuron.seek(B_S4 + 5.0)
    t_neuron.add("F#3,C4,F#4", 12.5, 0.36)
    t_neuron.add("G#3,C#4,A#4", 12.5, 0.34)

    # K5000 return in S5 & S6
    t_k5000.seek(B_S5)
    for rep in range(2):
        t_k5000.seek(B_S5 + rep * 24.0)
        for p, d, v in [
            ("F#4", 2.0, 0.78), ("A#4", 2.0, 0.80), ("C#5", 2.0, 0.84), ("C5", 2.0, 0.82),
            ("G#4", 2.0, 0.76), ("A#4", 2.0, 0.78), ("F#4", 4.0, 0.80),
            ("D#4", 2.0, 0.74), ("F#4", 2.0, 0.78), ("C#5", 2.0, 0.82), ("A#4", 2.0, 0.76),
        ]:
            t_k5000.add(p, d, v)
    t_k5000.seek(B_S6)
    for p, d, v in k5_s1:
        t_k5000.add(p, d, v * 0.90)
    t_k5000.add("F#4", 10.0, 0.64)

    # ------------------------------------------------------------------
    # 2. SOUNDBOARD (5 modes via patches/soundboard-*.yaml)
    # ------------------------------------------------------------------
    t_sb_violin = Lane()
    t_sb_dread = Lane()
    t_sb_grand = Lane()
    t_sb_cello = Lane()
    t_sb_calabash = Lane()

    # Violin corpus: S1 second half lyrical melody + S5 soaring return
    vln_s1 = [
        ("C#5", 2.0, 0.62), ("C5", 1.5, 0.64), ("A#4", 1.5, 0.60),
        ("G#4", 2.0, 0.58), ("A#4", 1.5, 0.62), ("F#4", 1.5, 0.60),
        ("C#5", 2.0, 0.68), ("D#5", 1.5, 0.70), ("C5", 1.5, 0.66),
        ("A#4", 2.5, 0.64), ("F#4", 2.5, 0.60),
    ]
    t_sb_violin.seek(20.0)
    for p, d, v in vln_s1:
        t_sb_violin.add(p, d, v)
    t_sb_violin.seek(40.0)
    for p, d, v in vln_s1:
        t_sb_violin.add(p, d, v * 1.05)
    t_sb_violin.seek(B_S5 + 8.0)
    for p, d, v in [
        ("F#5", 4.0, 0.78), ("C#5", 4.0, 0.80), ("C5", 4.0, 0.82), ("A#4", 4.0, 0.76),
        ("G#4", 4.0, 0.74), ("A#4", 4.0, 0.78), ("C#5", 4.0, 0.82), ("F#5", 4.0, 0.80),
    ]:
        t_sb_violin.add(p, d, v)

    # Grand soundboard: gentle chamber arps in S1 (4..12), sparse glass chords in S4 valley & S6 coda
    grand_notes = ["F#3", "C#4", "F#4", "A#4", "C5", "A#4", "F#4", "C#4", "G#3", "D#4"]
    for bar in range(12):
        t_sb_grand.seek(bar * 5.0)
        if bar < 4:
            # Sparse opening pulse (wide dynamic range)
            t_sb_grand.add("F#3,C#4,A#4", 2.5, 0.42)
            t_sb_grand.add("C#4,F#4,C5", 2.5, 0.36)
        else:
            for k in range(10):
                t_sb_grand.add(grand_notes[(k + bar) % len(grand_notes)], 0.5, 0.52 if k % 5 == 0 else 0.36)
    for bar in range(6):
        t_sb_grand.seek(B_S4 + bar * 5.0)
        t_sb_grand.add("F#3,C#4,C5" if bar % 2 == 0 else "G#3,D#4,A#4", 5.0, 0.32)
    for bar in range(6):
        t_sb_grand.seek(B_S6 + bar * 5.0)
        t_sb_grand.add("F#3,A#3,C#4,F#4" if bar % 2 == 0 else "D#3,A#3,C#4,C5", 5.0, 0.36)

    # Dreadnought guitar body: rhythmic syncopated chord chugs in S2 & S5
    dread_ch = ["F#3,C#4,F#4", "G#3,D#4,G#4", "D#3,A#3,D#4", "C#3,G#3,C#4"]
    for bar in range(18):
        b0 = B_S2 + bar * 4.0
        ch = dread_ch[(bar // 2) % len(dread_ch)]
        t_sb_dread.seek(b0)
        t_sb_dread.add(ch, 1.5, 0.68)
        t_sb_dread.add(ch, 1.0, 0.56)
        t_sb_dread.add(ch, 1.5, 0.64)
    for bar in range(10):
        b0 = 180.0 + bar * 4.0
        ch = dread_ch[(bar // 2) % len(dread_ch)]
        t_sb_dread.seek(b0)
        t_sb_dread.add(ch, 1.5, 0.70)
        t_sb_dread.add(ch, 1.0, 0.58)
        t_sb_dread.add(ch, 1.5, 0.66)
    for bar in range(12):
        b0 = B_S5 + bar * 4.0
        ch = dread_ch[(bar // 2) % len(dread_ch)]
        t_sb_dread.seek(b0)
        t_sb_dread.add(ch, 1.5, 0.72)
        t_sb_dread.add(ch, 1.0, 0.60)
        t_sb_dread.add(ch, 1.5, 0.68)

    # Cello body: warm bass anchor enters bar 5 of S1 (20b), halftime bridge, S3 & quiet S6
    t_sb_cello.seek(20.0)
    cello_s1 = [("D#2", 10.0, 0.58), ("C#2", 10.0, 0.62), ("F#2", 10.0, 0.68), ("G#2", 10.0, 0.68)]
    for p, d, v in cello_s1:
        t_sb_cello.add(p, d, v)
    t_sb_cello.seek(132.0)
    for p in ["F#2", "G#2", "D#2", "C#2", "F#2", "B2"]:
        t_sb_cello.add(p, 8.0, 0.72)
    t_sb_cello.seek(B_S3)
    for cyc in range(4):
        for p in ["A2", "B2", "F#2", "E2"]:
            t_sb_cello.add(p, 7.0, 0.74)
    t_sb_cello.seek(B_S6)
    for p in ["F#2", "D#2", "F#2"]:
        t_sb_cello.add(p, 10.0, 0.44)

    # Calabash gourd: 7/8 A Lydian interlocking kora polyrhythm in S3
    cala_pat = ["A3", "E4", "D#4", "C#4", "A4", "E4", "B3"]
    for bar in range(32):
        t_sb_calabash.seek(B_S3 + bar * 3.5)
        for k in range(7):
            t_sb_calabash.add(cala_pat[(k + bar) % len(cala_pat)], 0.5, 0.72 if k in (0, 3, 5) else 0.52)

    # ------------------------------------------------------------------
    # 3. ROMPLER (5 modes inline: m1organ, m1piano, orchhit, universe, slaprom)
    # ------------------------------------------------------------------
    t_m1organ = Lane()
    t_m1piano = Lane()
    t_orchhit = Lane()
    t_universe = Lane()
    t_slaprom = Lane()

    # M1 Organ 2: classic jungle/house percussive bass & stabs in S2 & S5
    org_roots = ["F#2", "F#2", "G#2", "D#2", "C#2", "C#2", "F#2", "G#2"]
    for bar in range(18):
        b0 = B_S2 + bar * 4.0
        r = org_roots[bar % len(org_roots)]
        t_m1organ.seek(b0)
        t_m1organ.add(r, 0.75, 0.84)
        t_m1organ.seek(b0 + 1.5)
        t_m1organ.add(r, 0.75, 0.78)
        t_m1organ.seek(b0 + 2.5)
        t_m1organ.add(r, 0.75, 0.80)
        t_m1organ.seek(b0 + 3.5)
        t_m1organ.add(r, 0.5, 0.72)
    for bar in range(10):
        b0 = 180.0 + bar * 4.0
        r = org_roots[bar % len(org_roots)]
        t_m1organ.seek(b0)
        t_m1organ.add(r, 0.75, 0.86)
        t_m1organ.seek(b0 + 1.5)
        t_m1organ.add(r, 0.75, 0.80)
        t_m1organ.seek(b0 + 2.5)
        t_m1organ.add(r, 0.75, 0.82)
        t_m1organ.seek(b0 + 3.5)
        t_m1organ.add(r, 0.5, 0.74)
    for bar in range(12):
        b0 = B_S5 + bar * 4.0
        r = org_roots[bar % len(org_roots)]
        t_m1organ.seek(b0)
        t_m1organ.add(r, 0.75, 0.88)
        t_m1organ.seek(b0 + 1.5)
        t_m1organ.add(r, 0.75, 0.82)
        t_m1organ.seek(b0 + 2.5)
        t_m1organ.add(r, 0.75, 0.84)
        t_m1organ.seek(b0 + 3.5)
        t_m1organ.add(r, 0.5, 0.76)

    # M1 Piano 16': classic rave piano stabs in S2 (including halftime bridge!) & S5
    p16_ch = ["F#3,A#3,C#4,F#4", "G#3,C4,D#4,G#4", "D#3,F#3,A#3,D#4", "C#3,F#3,G#3,C#4"]
    for bar in range(40):
        b0 = B_S2 + bar * 4.0
        ch = p16_ch[(bar // 2) % len(p16_ch)]
        t_m1piano.seek(b0)
        if 132.0 <= b0 < 180.0:
            # Halftime bridge spacious stabs
            t_m1piano.add(ch, 1.5, 0.74)
            t_m1piano.seek(b0 + 2.5)
            t_m1piano.add(ch, 1.0, 0.66)
        else:
            t_m1piano.add(ch, 0.75, 0.76)
            t_m1piano.seek(b0 + 1.5)
            t_m1piano.add(ch, 0.5, 0.68)
            t_m1piano.seek(b0 + 2.75)
            t_m1piano.add(ch, 0.75, 0.74)
    for bar in range(12):
        b0 = B_S5 + bar * 4.0
        ch = p16_ch[(bar // 2) % len(p16_ch)]
        t_m1piano.seek(b0)
        t_m1piano.add(ch, 0.75, 0.80)
        t_m1piano.seek(b0 + 1.5)
        t_m1piano.add(ch, 0.5, 0.72)
        t_m1piano.seek(b0 + 2.75)
        t_m1piano.add(ch, 0.75, 0.78)

    # Orchhit: dramatic section punctuation hits
    for b, p in [
        (60.0, "F#3,C#4,F#4"), (92.0, "G#3,D#4,G#4"), (124.0, "C#3,G#3,C#4"),
        (132.0, "F#3,C#4,F#4"), (180.0, "F#3,C#4,F#4"), (212.0, "C#3,G#3,C#4"),
        (220.0, "A3,E4,A4"), (276.0, "B3,F#4,B4"),
        (362.0, "F#3,C#4,F#4"), (394.0, "G#3,D#4,G#4"), (410.0, "F#3,C#4,F#4"),
    ]:
        t_orchhit.seek(b)
        t_orchhit.add(p, 1.5, 0.84)

    # M1 Universe: lush panpipe-chiff vocal pad in S1 tail, hushed S4 valley, quiet S6 coda
    t_universe.seek(40.0)
    t_universe.add("G#3,C4,D#4,A#4", 20.0, 0.56)
    t_universe.seek(B_S4)
    t_universe.add("F#3,A#3,C#4,C5", 15.0, 0.42)
    t_universe.add("D#3,G#3,C4,A#4", 15.0, 0.40)
    t_universe.seek(B_S6)
    t_universe.add("F#3,A#3,C#4,C5", 15.0, 0.42)
    t_universe.add("F#3,A#3,C#4,F#4", 15.0, 0.38)

    # Slaprom: funky thumb-pop slap bass in S2 halftime bridge, S3 7/8, & S5
    for bar in range(12):
        b0 = 132.0 + bar * 4.0
        r = ["F#1", "G#1", "D#1", "C#1"][(bar // 2) % 4]
        hi = ["F#2", "G#2", "D#2", "C#2"][(bar // 2) % 4]
        t_slaprom.seek(b0)
        t_slaprom.add(r, 1.0, 0.84)
        t_slaprom.add(hi, 0.5, 0.78)
        t_slaprom.seek(b0 + 2.0)
        t_slaprom.add(r, 1.0, 0.82)
        t_slaprom.add(hi, 0.5, 0.80)
    slap_s3 = ["A1", "A2", "E2", "B1", "B2", "F#2", "A1"]
    for bar in range(32):
        t_slaprom.seek(B_S3 + bar * 3.5)
        r = ["A1", "B1", "F#1", "E1"][(bar // 4) % 4]
        hi = ["A2", "B2", "F#2", "E2"][(bar // 4) % 4]
        t_slaprom.add(r, 1.0, 0.84)
        t_slaprom.add(hi, 0.5, 0.76)
        t_slaprom.add(r, 1.0, 0.80)
        t_slaprom.add(slap_s3[bar % len(slap_s3)], 1.0, 0.78)
    for bar in range(12):
        b0 = B_S5 + bar * 4.0
        r = ["F#1", "G#1", "D#1", "C#1"][(bar // 2) % 4]
        hi = ["F#2", "G#2", "D#2", "C#2"][(bar // 2) % 4]
        t_slaprom.seek(b0)
        t_slaprom.add(r, 1.0, 0.84)
        t_slaprom.add(hi, 0.5, 0.80)
        t_slaprom.seek(b0 + 2.5)
        t_slaprom.add(r, 1.0, 0.82)

    # ------------------------------------------------------------------
    # 4. PIONEER (5 modes inline: novachord, clavioline, ondioline, telharmonium, photoans)
    # ------------------------------------------------------------------
    t_novachord = Lane()
    t_clavioline = Lane()
    t_ondioline = Lane()
    t_telharm = Lane()
    t_photoans = Lane()

    # 1939 Novachord: lush 163-tube polyphonic chords in S1 (quiet opening -> swell), S2 bridge, S5 & quiet S6
    for p, d, v in [("F#3,A#3,C#4", 15.0, 0.44), ("G#3,C4,D#4", 15.0, 0.50),
                    ("D#3,F#3,A#3", 15.0, 0.58), ("C#3,F#3,A#3", 15.0, 0.64)]:
        t_novachord.add(p, d, v)
    t_novachord.seek(132.0)
    for p in ["F#3,A#3,C#4", "G#3,C4,D#4", "D#3,F#3,A#3", "C#3,F#3,A#3"]:
        t_novachord.add(p, 12.0, 0.60)
    t_novachord.seek(B_S5)
    for p in ["F#3,A#3,C#4", "G#3,C4,D#4", "D#3,F#3,A#3", "C#3,F#3,A#3"]:
        t_novachord.add(p, 12.0, 0.72)
    t_novachord.seek(B_S6)
    t_novachord.add("F#3,A#3,C#4,C5", 15.0, 0.44)
    t_novachord.add("F#3,A#3,C#4,F#4", 15.0, 0.36)

    # 1897 Telharmonium: dynamo additive sub-bass foundation enters at 30b, drives S2 & S5, rests in hushed S4!
    t_telharm.seek(30.0)
    for p, d in [("D#1", 15.0), ("C#1", 15.0)]:
        t_telharm.add(p, d, 0.66)
    for bar in range(40):
        b0 = B_S2 + bar * 4.0
        r = ["F#1", "G#1", "D#1", "C#1"][(bar // 4) % 4]
        t_telharm.seek(b0)
        t_telharm.add(r, 4.0, 0.78 if not (132.0 <= b0 < 180.0) else 0.56)
    for bar in range(12):
        b0 = B_S5 + bar * 4.0
        r = ["F#1", "G#1", "D#1", "C#1"][(bar // 4) % 4]
        t_telharm.seek(b0)
        t_telharm.add(r, 4.0, 0.84)
    t_telharm.seek(B_S6 + 10.0)
    t_telharm.add("F#1", 20.0, 0.42)

    # 1947 Clavioline: Telstar-style asymmetric triode buzz lead in S3 first half & S5
    clav_s3 = [
        ("A4", 1.5, 0.76), ("C#5", 1.0, 0.80), ("E5", 1.0, 0.82),
        ("D#5", 1.5, 0.84), ("C#5", 1.0, 0.78), ("B4", 1.0, 0.76),
        ("A4", 1.5, 0.78), ("F#4", 1.0, 0.74), ("G#4", 1.0, 0.76),
        ("A4", 2.0, 0.80), ("E4", 1.5, 0.72),
    ]
    for rep in range(4):
        t_clavioline.seek(B_S3 + rep * 14.0)
        for p, d, v in clav_s3:
            t_clavioline.add(p, d, v)
    t_clavioline.seek(B_S5 + 16.0)
    for p, d, v in [
        ("F#4", 1.5, 0.78), ("A#4", 1.5, 0.80), ("C#5", 1.0, 0.84),
        ("C5", 2.0, 0.82), ("A#4", 1.0, 0.78), ("G#4", 1.0, 0.76),
        ("F#4", 2.0, 0.78), ("C#5", 2.0, 0.82), ("F#5", 4.0, 0.84),
    ]:
        t_clavioline.add(p, d, v)

    # 1941 Ondioline: expressive hollow-formant French knee-lever solo in S3 second half
    ondi_s3 = [
        ("E5", 2.0, 0.76), ("D#5", 1.5, 0.80), ("C#5", 1.5, 0.78), ("B4", 2.0, 0.74),
        ("A4", 1.5, 0.76), ("B4", 1.0, 0.78), ("C#5", 1.0, 0.80),
        ("D#5", 2.0, 0.82), ("C#5", 1.5, 0.76),
    ]
    for rep in range(4):
        t_ondioline.seek(B_S3 + 56.0 + rep * 14.0)
        for p, d, v in ondi_s3:
            t_ondioline.add(p, d, v)

    # 1958 Photo-ANS: Evgeny Murzin glass-plate microtonal cluster shimmer in hushed S4 valley & quiet S6 coda
    t_photoans.seek(B_S4)
    t_photoans.add("F#4,C5,F#5", 15.0, 0.42)
    t_photoans.add("G#4,C#5,D#5", 15.0, 0.40)
    t_photoans.seek(B_S6 + 10.0)
    t_photoans.add("F#4,A#4,C5", 20.0, 0.36)

    # ------------------------------------------------------------------
    # 5. DRUMS (routed through z92 monitor: clubpa, boombox, carstereo!)
    # ------------------------------------------------------------------
    t_kick = Lane()
    t_snare = Lane()
    t_hat = Lane()
    t_bridge_kit = Lane()  # Halftime boombox/auratone breakbeat!

    # S2 fast DnB (60..132b and 180..220b) + S5 return (362..410b)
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
                t_hat.add("F#4", 0.5, 0.64 if k % 2 == 0 else 0.42)

    add_dnb_bars(B_S2, 18)        # 60..132b

    # Halftime bridge (132..180b): gritty boombox/auratone lo-fi drum break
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

    add_dnb_bars(180.0, 10)       # 180..220b

    # S3 7/8 groove (220..332b, 32 bars of 3.5 beats)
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
            t_hat.add("F#4", 0.5, 0.58 if k in (0, 2, 5) else 0.36)

    add_dnb_bars(B_S5, 12)        # 362..410b

    # ------------------------------------------------------------------
    # Assemble song JSON
    # ------------------------------------------------------------------
    return {
        "meta": {
            "title": "Workstation ROMplers, Spectral Resynthesis, Vacuum-Tube Pioneers, Acoustic Soundboards & Reference Monitors",
            "artist": "chirpers",
            "album": "Demo Tape",
            "track": 3,
        },
        "about": (
            "Demo Tape t3 v8 (z92 pin 9a8e2c0d): showcases all five live z92 engines and all 25 "
            "modes (resynth x5, soundboard x5, rompler x5, pioneer x5, monitor x5) in F# Lydian "
            "with 2:4:3 metric modulation (5/4 -> 4/4 DnB & halftime bridge -> 7/8 A Lydian -> "
            "hushed Photo-ANS/Universe valley -> full return & coda)."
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
            # --- RESYNTH (5 patches) ---
            {
                "name": "resynth-k5000",
                "gain": "-4.5dB",
                "pan": -0.15,
                "auto": {
                    "morph": {"points": pts_list([(0, 0.25), (30, 0.72), (60, 0.45), (362, 0.80), (440, 0.30)])},
                    "formant": {"points": pts_list([(0, 0.40), (40, 0.68), (380, 0.75), (440, 0.45)])},
                },
                "patch": {
                    "extends": "resynth-k5000",
                    "synth": {
                        "layers": [{
                            "type": "resynth",
                            "resynth": {
                                "kind": "k5000",
                                "morph": {"value": 0.45, "mod": [{"src": "auto.morph", "amount": 0.5}]},
                                "formant": {"value": 0.52, "mod": [{"src": "auto.formant", "amount": 0.4}]},
                                "stretch": 0.16,
                                "harmonics": 0.78,
                                "unvoiced": 0.18,
                                "spread": 0.78,
                            },
                        }],
                        "amp": "90ms 0 0.86 780ms",
                    },
                },
                "score": t_k5000.finish(),
            },
            {
                "name": "resynth-fs1r",
                "gain": "-5.5dB",
                "pan": 0.10,
                "patch": {"extends": "resynth-fs1r"},
                "score": t_fs1r.finish(),
            },
            {
                "name": "resynth-acxel",
                "gain": "-6.2dB",
                "pan": 0.32,
                "patch": {
                    "extends": "resynth-acxel",
                    "fx": ["monitor kind=ns10 drive=0.22 room=0.25 tilt=0.52 mono_sum=0.0 spread=0.60 mix=0.45"],
                },
                "score": t_acxel.finish(),
            },
            {
                "name": "resynth-synclavier",
                "gain": "-7.2dB",
                "pan": -0.35,
                "patch": {"extends": "resynth-synclavier"},
                "score": t_synclavier.finish(),
            },
            {
                "name": "resynth-neuron",
                "gain": "-6.0dB",
                "pan": -0.20,
                "patch": {"extends": "resynth-neuron"},
                "score": t_neuron.finish(),
            },
            # --- SOUNDBOARD (5 patches) ---
            {
                "name": "soundboard-violin",
                "gain": "-5.2dB",
                "pan": 0.28,
                "patch": {"extends": "soundboard-violin"},
                "score": t_sb_violin.finish(),
            },
            {
                "name": "soundboard-dreadnought",
                "gain": "-5.8dB",
                "pan": -0.38,
                "patch": {"extends": "soundboard-dreadnought"},
                "score": t_sb_dread.finish(),
            },
            {
                "name": "soundboard-grand",
                "gain": "-6.4dB",
                "pan": 0.18,
                "patch": {"extends": "soundboard-grand"},
                "score": t_sb_grand.finish(),
            },
            {
                "name": "soundboard-cello",
                "gain": "-4.0dB",
                "pan": -0.10,
                "patch": {"extends": "soundboard-cello"},
                "score": t_sb_cello.finish(),
            },
            {
                "name": "soundboard-calabash",
                "gain": "-5.5dB",
                "pan": 0.36,
                "patch": {"extends": "soundboard-calabash"},
                "score": t_sb_calabash.finish(),
            },
            # --- ROMPLER (5 inline modes) ---
            {
                "name": "rompler-m1organ",
                "gain": "-3.2dB",
                "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{"type": "rompler", "rompler": {
                            "kind": "m1organ", "dac": 0.25, "spread": 0.55,
                            "bright": 0.68, "punch": 0.78, "chorus": 0.35,
                        }}],
                        "amp": "2ms 0 0.90 180ms",
                    },
                    "fx": ["monitor kind=carstereo drive=0.25 room=0.22 tilt=0.45 mono_sum=0.0 spread=0.55 mix=0.42"],
                },
                "score": t_m1organ.finish(),
            },
            {
                "name": "rompler-m1piano",
                "gain": "-5.8dB",
                "pan": -0.26,
                "auto": {
                    "mix_mon": {"points": pts_list([(60, 0.35), (132, 0.85), (180, 0.35), (410, 0.35)])},
                },
                "patch": {
                    "synth": {
                        "layers": [{"type": "rompler", "rompler": {
                            "kind": "m1piano", "dac": 0.30, "spread": 0.72,
                            "bright": 0.74, "punch": 0.80, "chorus": 0.42,
                        }}],
                        "amp": "2ms 0 0.86 340ms",
                    },
                    "fx": [{
                        "type": "monitor", "kind": "auratone",
                        "drive": 0.32, "room": 0.30, "tilt": 0.54,
                        "mono_sum": 0.0, "spread": 0.50,
                        "mix": {"value": 0.45, "mod": [{"src": "auto.mix_mon", "amount": 0.50}]},
                    }],
                },
                "score": t_m1piano.finish(),
            },
            {
                "name": "rompler-orchhit",
                "gain": "-5.5dB",
                "pan": 0.08,
                "patch": {
                    "synth": {
                        "layers": [{"type": "rompler", "rompler": {
                            "kind": "orchhit", "dac": 0.42, "spread": 0.80,
                            "bright": 0.76, "punch": 0.88, "chorus": 0.45,
                        }}],
                        "amp": "2ms 0 0.92 520ms",
                    },
                    "fx": ["plate kind=emt140 decay=0.65 damp=0.44 mix=0.30"],
                },
                "score": t_orchhit.finish(),
            },
            {
                "name": "rompler-universe",
                "gain": "-6.0dB",
                "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{"type": "rompler", "rompler": {
                            "kind": "universe", "dac": 0.24, "spread": 0.86,
                            "bright": 0.66, "punch": 0.52, "chorus": 0.65,
                        }}],
                        "amp": "140ms 0 0.86 920ms",
                    },
                    "fx": ["plate kind=lex224 decay=0.74 damp=0.45 mix=0.34"],
                },
                "score": t_universe.finish(),
            },
            {
                "name": "rompler-slaprom",
                "gain": "-2.8dB",
                "pan": -0.05,
                "patch": {
                    "synth": {
                        "layers": [{"type": "rompler", "rompler": {
                            "kind": "slaprom", "dac": 0.26, "spread": 0.40,
                            "bright": 0.66, "punch": 0.84, "chorus": 0.25,
                        }}],
                        "amp": "2ms 0 0.92 240ms",
                    },
                    "fx": ["monitor kind=clubpa drive=0.22 room=0.20 tilt=0.46 mono_sum=0.0 spread=0.45 mix=0.38"],
                },
                "score": t_slaprom.finish(),
            },
            # --- PIONEER (5 inline modes) ---
            {
                "name": "pioneer-novachord",
                "gain": "-5.2dB",
                "pan": -0.18,
                "auto": {
                    "res": {"points": pts_list([(0, 0.45), (30, 0.78), (150, 0.70), (380, 0.82), (440, 0.42)])},
                },
                "patch": {
                    "synth": {
                        "layers": [{"type": "pioneer", "pioneer": {
                            "kind": "novachord", "age": 0.30, "spread": 0.78,
                            "resonator": {"value": 0.60, "mod": [{"src": "auto.res", "amount": 0.35}]},
                            "vibrato": 0.38, "tube": 0.48,
                        }}],
                        "amp": "120ms 0 0.88 860ms",
                    },
                    "fx": ["plate kind=emt140 decay=0.64 damp=0.46 mix=0.26"],
                },
                "score": t_novachord.finish(),
            },
            {
                "name": "pioneer-telharmonium",
                "gain": "-2.5dB",
                "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{"type": "pioneer", "pioneer": {
                            "kind": "telharmonium", "age": 0.22, "spread": 0.28,
                            "resonator": 0.48, "vibrato": 0.16, "tube": 0.42,
                        }}],
                        "filters": [{"kind": "lp", "cutoff": "420Hz", "q": 0.7}],
                        "amp": "45ms 0 0.94 420ms",
                    },
                },
                "score": t_telharm.finish(),
            },
            {
                "name": "pioneer-clavioline",
                "gain": "-5.4dB",
                "pan": 0.24,
                "patch": {
                    "synth": {
                        "layers": [{"type": "pioneer", "pioneer": {
                            "kind": "clavioline", "age": 0.28, "spread": 0.62,
                            "resonator": 0.68, "vibrato": 0.42, "tube": 0.56,
                        }}],
                        "amp": "14ms 0 0.86 320ms",
                    },
                    "fx": ["plate kind=emt140 decay=0.56 damp=0.42 mix=0.24"],
                },
                "score": t_clavioline.finish(),
            },
            {
                "name": "pioneer-ondioline",
                "gain": "-5.2dB",
                "pan": -0.24,
                "patch": {
                    "synth": {
                        "layers": [{"type": "pioneer", "pioneer": {
                            "kind": "ondioline", "age": 0.26, "spread": 0.68,
                            "resonator": 0.66, "vibrato": 0.46, "tube": 0.48,
                        }}],
                        "amp": "18ms 0 0.88 380ms",
                    },
                    "fx": ["plate kind=lex224 decay=0.60 damp=0.44 mix=0.28"],
                },
                "score": t_ondioline.finish(),
            },
            {
                "name": "pioneer-photoans",
                "gain": "-6.8dB",
                "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{"type": "pioneer", "pioneer": {
                            "kind": "photoans", "age": 0.34, "spread": 0.88,
                            "resonator": 0.64, "vibrato": 0.30, "tube": 0.38,
                        }}],
                        "amp": "220ms 0 0.84 1100ms",
                    },
                    "fx": ["plate kind=lex224 decay=0.78 damp=0.45 mix=0.38"],
                },
                "score": t_photoans.finish(),
            },
            # --- DRUMS (monitor: clubpa, boombox, ns10) ---
            {
                "name": "kick-clubpa",
                "gain": "-0.8dB",
                "pan": 0.0,
                "patch": {
                    "extends": "snare-ludwig-kick",
                    "fx": ["monitor kind=clubpa drive=0.24 room=0.16 tilt=0.42 mono_sum=0.0 spread=0.25 mix=0.35"],
                },
                "score": t_kick.finish(),
            },
            {
                "name": "snare-clubpa",
                "gain": "-3.2dB",
                "pan": 0.0,
                "patch": {
                    "extends": "snare-ludwig",
                    "fx": ["monitor kind=ns10 drive=0.25 room=0.22 tilt=0.52 mono_sum=0.0 spread=0.40 mix=0.32"],
                },
                "score": t_snare.finish(),
            },
            {
                "name": "bridge-boombox",
                "gain": "-2.5dB",
                "pan": 0.0,
                "patch": {
                    "extends": "snare-ludwig",
                    "fx": ["monitor kind=boombox drive=0.45 room=0.36 tilt=0.58 mono_sum=0.0 spread=0.55 mix=0.78"],
                },
                "score": t_bridge_kit.finish(),
            },
            {
                "name": "hat-air",
                "gain": "-13.5dB",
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
                "gain gain=-5.4dB",
                "filter kind=hp cutoff=36Hz",
                "filter kind=peak cutoff=115Hz q=0.75 gain=4.2dB",
                "filter kind=peak cutoff=460Hz q=0.70 gain=1.6dB",
                "filter kind=peak cutoff=4800Hz q=0.80 gain=-4.8dB",
                "filter kind=lp cutoff=6800Hz q=0.65",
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
