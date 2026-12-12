#!/usr/bin/env python3
"""Generate songs/chirpers15-t7.yaml — 'Sump & Razor' (Crooked Wax, Track 7, v1).

DARKER CUT for Crooked Wax (Harry, 11 Dec ~02:1x GMT; refdyn.py study-dynamics.md):
- Strictly instrumental wonky UK hip-hop (High Focus / GhostTown style), ZERO VOCALS.
- Engineered directly beside GhostTown's Fine, Velvet Swamp & Tin Of Worms via tools/refdyn.py:
  * HUGE BLACK CELLAR SPACE (space >=12dB ~54-66%, p95-p10 ~21-32 dB via gated vinyl cellar air,
    silent last 12 beats -> -240 dBFS)
  * ABRUPT MPC CHOKE / RAZOR-GATE MID CUT-OFFS (~48-70/min; r=9..11ms dry choked chops)
  * DEEP INTRA-BEAT BREATHING (mid hold ~14-30%, low hold ~9-19%, mid beat-depth 12-22 dB,
    low beat-depth 16-26 dB — short punchy sub thumps & gated drums with hollow void between)
  * DARK MURKY CELLAR SPECTRUM (centroid ~200-320 Hz, >3 kHz 0.9-2.3%, <120 Hz 64-82%)
  * CLEAR MULTI-SECTION FORM AT UNIFIED 84 BPM:
    S1 Intro -> S2a/S2b Sump Pocket A -> S3 Drumless Haunted Cellar -> S4a/S4b Half-Time Eb-Minor
    Beat-Switch B -> S5a/S5b Sump Pocket A' Reprise -> S6 Power-Cut Coda.
- Showcases all 5 live z122 engines (carpathia-tarogato & fujara, nile-arghul & kawala,
  klezmer krekhts, jarocho-marimbol & quijada, jugband stonejug & cigarbox).
"""
from __future__ import annotations

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "songs" / "chirpers15-t7.yaml"


class Lane:
    def __init__(self) -> None:
        self.t: float = 0.0
        self.toks: list[str] = []

    def seek(self, b: float) -> None:
        if b < self.t - 1e-6:
            raise ValueError(f"backward seek {self.t} -> {b}")
        if b > self.t + 1e-6:
            self.toks.append(f"r/{b - self.t:.4g}b")
            self.t = b

    def add(self, pitch: str, dur: float, vel: float = 0.78) -> None:
        self.toks.append(f"{pitch}/{dur:.4g}b@{vel:.2f}")
        self.t += dur

    def finish(self) -> str:
        return " ".join(self.toks) if self.toks else "r/4b"


def pts_list(pairs: list[tuple[float, float]]) -> list[list]:
    return [[f"{b:g}b", round(v, 3)] for b, v in pairs]


def build_song() -> dict:
    # Unified 84 BPM crooked drunk pocket (total 288 beats = ~205.7 s):
    # S1:  0..24    (6 bars)   — Creeping Dead-Air Intro (quiet warped stabs + void)
    # S2a: 24..56   (8 bars)   — Sump Pocket A1 (stripped sub + swampkit + tarogato chops)
    # S2b: 56..88   (8 bars)   — Sump Pocket A2 (full razor flips: virginal + krekhts + arghul + bclar)
    # S3:  88..128  (10 bars)  — Quiet Drumless Cellar Void (sparse eerie fujara/marimbol/cigarbox drips)
    # S4a: 128..160 (8 bars)   — Beat-Switch B1 (Eb-minor half-time dustbreak/quijada + Polivoks)
    # S4b: 160..192 (8 bars)   — Beat-Switch B2 (adds cigarbox/kawala + arghul + bclar + stonejug)
    # S5a: 192..224 (8 bars)   — Sump Pocket A1' Reprise (stripped heavy slam + dropout)
    # S5b: 224..256 (8 bars)   — Sump Pocket A2' Full Climax (all razor chops locked in)
    # S6:  256..288 (8 bars)   — Power-Cut Coda (fading stabs beats 256..276, silent last 12 beats)
    S1 = 0
    S2 = S1 + 24
    S3 = S2 + 64
    S4 = S3 + 40
    S5 = S4 + 64
    S6 = S5 + 64
    END = S6 + 32  # 288 beats

    t_sub = Lane()      # Deep 39-58 Hz GhostTown short-decay sub thumps
    t_jug = Lane()      # Live z122 jugband stonejug hollow cellar low-thumps
    t_kick = Lane()     # Dark gated swampkit kick + crisp-dark dry snare (A/A')
    t_bkit = Lane()     # Half-time heavy dustbreak + quijada beat-switch kit (S4)
    t_hat = Lane()      # Ultra-sparse dark muted ghost rim/hat ticks (zero constant chatter!)
    t_marim = Lane()    # Live z122 jarocho-marimbol low hollow wood knocks
    t_targo = Lane()    # Live z122 carpathia-tarogato dark warped choked reed stabs
    t_argh = Lane()     # Live z122 nile-arghul bent murky tritone barks
    t_krek = Lane()     # Live z122 klezmer krekhts weeping crooked minor stabs
    t_virg = Lane()     # Detuned cellar virginal short haunted chops (S1, S2b, S5b, S6)
    t_poli = Lane()     # S4 beat-switch dark Polivoks snarl stabs (choked dry!)
    t_cigar = Lane()    # S4b / S3 jugband cigarbox + nile-kawala warped chops (choked!)
    t_bclar = Lane()    # Deep subterranean wood-reed bass-clarinet snarl accents
    t_fuj = Lane()      # S3 / S4b eerie choked high carpathia-fujara cellar ghosts
    t_void_a = Lane()   # S2/S5 warm dark low-mid vinyl floor (lp 1100Hz)
    t_void_b = Lane()   # S4 gritty mid-band cassette floor (hp 460Hz, lp 3800Hz)
    t_void_s = Lane()   # S1/S6 quiet airy cellar mist (hp 1450Hz, lp 5600Hz)
    t_void_c = Lane()   # S3 dark subterranean low-mid cellar rumble (hp 140Hz, lp 720Hz)

    # Broadband dusty vinyl room-floor ONLY under S2, S4, S5 (turns off in S1/S3/S6 for true section contrast
    # & clean -240 dBFS coda tail, while keeping beat-level noise floor ~-26 dB during active grooves!)
    for start, bars in [(S2, 16), (S5, 16)]:
        for off in range(0, bars * 4, 8):
            t_void_a.seek(start + off)
            t_void_a.add("C4", 8.0, 0.54)
    for off in range(0, 64, 8):
        t_void_b.seek(S4 + off)
        t_void_b.add("C4", 8.0, 0.56)
    for start, bars, v in [(S1, 6, 0.58), (S6, 4, 0.52)]:
        for off in range(0, bars * 4, 8):
            d = min(8.0, bars * 4 - off)
            if d > 0.5:
                t_void_s.seek(start + off)
                t_void_s.add("C4", d, v)
    for off in range(0, 40, 8):
        t_void_c.seek(S3 + off)
        t_void_c.add("C4", 8.0, 0.62)

    # ------------------------------------------------------------------
    # S1: CREEPING DEAD-AIR INTRO (6 bars, quiet dark warped stabs + void)
    # ------------------------------------------------------------------
    s1_chords = ["E3,F3,B3", "Bb2,E3,G3", "F3,A3,B3", "E3,G3,Bb3", "C3,F3,B3", "E3,F3,Bb3"]
    for bar in range(6):
        b0 = S1 + bar * 4
        t_virg.seek(b0 + 0.14)
        t_virg.add(s1_chords[bar], 0.36, 0.56 if bar % 2 == 0 else 0.48)
        if bar in (1, 3, 5):
            t_targo.seek(b0 + 2.38)
            t_targo.add(["F4,B4", "E4,Bb4", "F4,G4"][bar // 2], 0.32, 0.52)
        if bar == 4:
            t_marim.seek(b0 + 1.24)
            t_marim.add("B2", 0.24, 0.54)
        if bar == 5:
            t_kick.seek(b0 + 3.12)
            t_kick.add("D2", 0.16, 0.88)

    # ------------------------------------------------------------------
    # SECTION A / A': SUMP POCKET (16 bars split into 8-bar stripped A1 + 8-bar full A2!)
    # ------------------------------------------------------------------
    def write_a_section(start_beat: int, bars: int, is_reprise: bool = False) -> None:
        sub_roots = ["E1", "F1", "Eb1", "G1"]
        sub_hi = ["E2", "F2", "Bb1", "D2"]
        a_chords = ["E3,F3,B3", "F3,Ab3,C4", "E3,G3,Bb3", "D#3,F#3,A3"]
        drum_pats = [
            [(0.0, "C2", 0.22, 0.96), (1.64, "C2", 0.18, 0.78), (2.10, "D2", 0.16, 0.96)],
            [(0.0, "C2", 0.22, 0.94), (0.72, "C2", 0.18, 0.74), (2.12, "D2", 0.16, 0.96), (3.42, "C2", 0.18, 0.82)],
            [(0.0, "C2", 0.22, 0.96), (2.14, "D2", 0.16, 0.96), (2.86, "C2", 0.18, 0.80)],
            [(0.0, "C2", 0.22, 0.92), (1.12, "D2", 0.14, 0.76), (1.84, "C2", 0.18, 0.84), (3.12, "D2", 0.16, 0.96)],
            # Crooked second-half variants (vacuum beat-0 delay, drunk drag snares, asymmetric skips)
            [(0.42, "C2", 0.22, 0.96), (1.76, "C2", 0.16, 0.80), (2.18, "D2", 0.16, 0.96), (3.62, "C2", 0.16, 0.74)],
            [(0.0, "C2", 0.22, 0.94), (1.34, "D2", 0.14, 0.74), (2.16, "D2", 0.16, 0.96), (3.24, "C2", 0.18, 0.84)],
            [(0.0, "C2", 0.22, 0.96), (0.88, "C2", 0.16, 0.78), (2.22, "D2", 0.16, 0.96), (3.48, "D2", 0.14, 0.80)],
            [(0.0, "C2", 0.22, 0.94), (1.58, "C2", 0.18, 0.84), (2.74, "D2", 0.16, 0.96), (3.56, "C2", 0.16, 0.82)],
        ]
        sub_pats = [
            [(0.0, 0.70, 0.96), (1.64, 0.54, 0.88)],
            [(0.0, 0.66, 0.96), (3.42, 0.50, 0.88)],
            [(0.0, 0.72, 0.96), (2.86, 0.54, 0.88)],
            [(0.0, 0.64, 0.94), (1.84, 0.54, 0.88)],
            [(0.42, 0.62, 0.96), (2.68, 0.48, 0.86)],
            [(0.0, 0.64, 0.96), (3.24, 0.52, 0.90)],
            [(0.0, 0.68, 0.96), (0.88, 0.44, 0.84), (2.94, 0.46, 0.86)],
            [(0.0, 0.62, 0.94), (1.58, 0.52, 0.88)],
        ]
        for bar in range(bars):
            b0 = start_beat + bar * 4
            m4 = bar % 4
            m8 = bar % 8
            root = sub_roots[m4]
            full_half = (bar >= 8)
            is_drop = (bar == 7) or (bar == bars - 1)
            if not is_drop:
                pat_idx = (m8 + (4 if is_reprise else 0)) % 8
                for off, p, d, v in drum_pats[pat_idx]:
                    t_kick.seek(b0 + off)
                    t_kick.add(p, d, v)
                for idx_s, (off, d, v) in enumerate(sub_pats[pat_idx]):
                    t_sub.seek(b0 + off)
                    p_sub = sub_hi[m4] if (full_half and idx_s >= 1 and m4 in (1, 2, 3)) else root
                    t_sub.add(p_sub, d, v)
                if full_half:
                    hat_offs = [(0.56, 0.74), (2.68, 0.78)] if m4 % 2 == 0 else [(1.28, 0.74), (3.62, 0.68)]
                else:
                    hat_offs = [(2.68, 0.66)] if m4 % 2 == 0 else [(1.28, 0.64)]
                for off, v in hat_offs:
                    t_hat.seek(b0 + off)
                    t_hat.add("F#2", 0.08, v)
                if m4 in (0, 2):
                    t_jug.seek(b0 + 2.86)
                    t_jug.add(["E2", "F2", "B1", "G2"][bar % 4], 0.16, 0.86)
                if m4 in (1, 3):
                    t_marim.seek(b0 + 1.24)
                    t_marim.add(["B2", "C3", "Bb2", "A2"][bar % 4], 0.15, 0.86)
            else:
                t_sub.seek(b0)
                t_sub.add(root, 0.38, 0.94)

            # A1 (bars 0..7): stark tarogato + sparse virginal single-chops;
            # A2 (bars 8..15): full stacked razor flips (double virginal + krekhts + arghul + bclar)!
            ch = a_chords[m4]
            chop_off = 0.06 if m4 % 2 == 0 else 0.38
            if full_half or (bar % 2 == 0):
                t_virg.seek(b0 + chop_off)
                t_virg.add(ch, 0.32, 0.90 if full_half else 0.76)
            if full_half and not is_drop and m4 in (0, 2):
                t_virg.seek(b0 + 1.48)
                t_virg.add(a_chords[(m4 + 1) % 4], 0.26, 0.80)

            if not is_drop:
                t_off = (2.36 if m4 % 2 == 0 else 2.62) if is_reprise else (2.52 if m4 % 2 == 0 else 2.24)
                t_targo.seek(b0 + t_off)
                if is_reprise and full_half:
                    org_p = ["B4,F5", "C5,Gb5", "Bb4,F5", "A4,E5"][m4]
                else:
                    org_p = (["B4,E5", "C5,F5", "Bb4,E5", "A4,Eb5"] if full_half else ["B4", "C5", "Bb4", "A4"])[m4]
                t_targo.add(org_p, 0.30, 0.90 if full_half else 0.80)
            else:
                t_targo.seek(b0 + 2.20)
                t_targo.add("Bb4,E5" if is_reprise else "Bb4", 0.34, 0.82)

            if full_half and bar % 2 == 1 and not is_drop:
                idx_k = (bar // 2) % 4
                k_pairs = [("G5", "F#5"), ("F5", "E5"), ("C5", "B4"), ("Bb5", "A5")] if is_reprise else [("F5", "E5"), ("E5", "Eb5"), ("Bb4", "A4"), ("G5", "F5")]
                p1, p2 = k_pairs[idx_k]
                t_krek.seek(b0 + (3.06 if is_reprise else 3.16))
                t_krek.add(p1, 0.18, 0.86 if is_reprise else 0.80)
                t_krek.seek(b0 + (3.44 if is_reprise else 3.54))
                t_krek.add(p2, 0.22, 0.94 if is_reprise else 0.88)

            if full_half and bar % 2 == 0 and not is_drop:
                idx_a = (bar // 2) % 4
                a_pairs = [("C5", "B4"), ("G4", "F#4"), ("Bb4", "A4"), ("F4", "E4")] if is_reprise else [("Bb4", "A4"), ("F4", "E4"), ("G4", "F#4"), ("E4", "Eb4")]
                p1, p2 = a_pairs[idx_a]
                t_argh.seek(b0 + (2.94 if is_reprise else 3.04))
                t_argh.add(p1, 0.18, 0.86 if is_reprise else 0.80)
                t_argh.seek(b0 + (3.32 if is_reprise else 3.42))
                t_argh.add(p2, 0.22, 0.92 if is_reprise else 0.86)

            if full_half and m4 == 2 and not is_drop:
                t_bclar.seek(b0 + 0.92)
                t_bclar.add("E3" if (bar // 4) % 2 == 0 else "F3", 0.22, 0.90)

    write_a_section(S2, 16, is_reprise=False)

    # ------------------------------------------------------------------
    # S3: QUIET 10-BAR DRUMLESS HAUNTED CELLAR BREAKDOWN (TRUE DYNAMIC VALLEY!)
    # ------------------------------------------------------------------
    s3_subs = ["Ab1", "E1", "D1", "Gb1", "E1"]
    for bar in range(10):
        b0 = S3 + bar * 4
        if bar % 2 == 0:
            t_sub.seek(b0)
            t_sub.add(s3_subs[bar // 2], 0.38, 0.38)
            t_marim.seek(b0 + 0.36)
            t_marim.add(["Ab2", "E2", "D2", "Gb2", "E2"][bar // 2], 0.24, 0.54)
        if bar % 2 == 1 and bar < 9:
            t_targo.seek(b0 + 0.88)
            t_targo.add(["Eb4", "Bb4", "Ab4", "F4"][bar // 2], 0.30, 0.48)
        if bar in (1, 2, 4, 6, 7):
            t_fuj.seek(b0 + (1.62 if bar in (1, 4, 7) else 2.48))
            t_fuj.add({1: "Ab5", 2: "Gb5", 4: "D5", 6: "Eb5", 7: "C6"}[bar], 0.34, 0.66)
        if bar in (2, 6):
            t_bclar.seek(b0 + 1.44)
            t_bclar.add("E2" if bar == 2 else "Bb2", 0.30, 0.58)
        if bar in (3, 7):
            t_cigar.seek(b0 + 2.12)
            t_cigar.add("Eb4,A4" if bar == 3 else "F4,B4", 0.34, 0.56)
        if bar in (5, 8):
            t_krek.seek(b0 + 1.18)
            t_krek.add("F5" if bar == 5 else "Eb5", 0.24, 0.54)
        if bar == 8:
            t_fuj.seek(b0 + 2.40)
            t_fuj.add("Gb5", 0.34, 0.64)
        if bar == 9:
            t_bkit.seek(b0 + 3.16)
            t_bkit.add("D2", 0.16, 0.90)

    # ------------------------------------------------------------------
    # S4: SECTION B HALF-TIME SKULL-CRUSHER BEAT-SWITCH (16 bars = B1 stripped + B2 full!)
    # ------------------------------------------------------------------
    b_roots = ["C2", "Db2", "F#1", "Ab1"]
    b_chords = ["C4,Eb4,Gb4", "Db4,F4,Ab4", "C4,Gb4,Ab4", "Eb4,Gb4,C5"]
    for bar in range(16):
        b0 = S4 + bar * 4
        m4 = bar % 4
        root = b_roots[m4]
        full_half = (bar >= 8)
        is_drop = (bar == 7) or (bar == 15)
        bkit_bars = [
            [(0.0, "C2", 0.22, 0.96), (1.24, "D2", 0.14, 0.76), (1.84, "C2", 0.18, 0.86), (2.88, "D2", 0.18, 0.96)],
            [(0.0, "C2", 0.22, 0.94), (0.86, "C2", 0.16, 0.74), (2.14, "D2", 0.18, 0.96), (3.44, "C2", 0.16, 0.82)],
            [(0.34, "C2", 0.22, 0.96), (1.52, "D2", 0.14, 0.78), (2.86, "D2", 0.18, 0.96), (3.58, "C2", 0.16, 0.78)],
            [(0.0, "C2", 0.22, 0.94), (1.16, "C2", 0.18, 0.84), (2.64, "D2", 0.18, 0.96), (3.40, "D2", 0.14, 0.84)],
        ]
        bsub_bars = [
            [(0.0, 0.66, 0.92), (1.84, 0.44, 0.82)],
            [(0.0, 0.62, 0.92), (3.44, 0.42, 0.84)],
            [(0.34, 0.64, 0.94)],
            [(0.0, 0.60, 0.92), (1.16, 0.44, 0.86)],
        ]
        if not is_drop:
            for off, p_k, d_k, v_k in bkit_bars[m4]:
                t_bkit.seek(b0 + off)
                t_bkit.add(p_k, d_k, v_k)
            if full_half and m4 in (1, 3):
                t_bkit.seek(b0 + 3.74)
                t_bkit.add("D2", 0.12, 0.76)
            for idx_bs, (off, d_s, v_s) in enumerate(bsub_bars[m4]):
                t_sub.seek(b0 + off)
                p_bs = ["C3", "Db3", "F#2", "Ab2"][m4] if (full_half and idx_bs == 1) else root
                t_sub.add(p_bs, d_s, v_s)
            t_hat.seek(b0 + 0.64)
            t_hat.add("F#2", 0.08, 0.78)
            if full_half:
                t_hat.seek(b0 + 2.32)
                t_hat.add("F#2", 0.08, 0.76)
                t_hat.seek(b0 + 3.48)
                t_hat.add("F#2", 0.08, 0.72)
            if m4 in (1, 3):
                t_jug.seek(b0 + 3.36)
                t_jug.add(["C2", "Db2", "Gb2", "Ab2"][bar % 4], 0.16, 0.90)
        else:
            t_sub.seek(b0)
            t_sub.add(root, 0.52, 0.92)
            t_marim.seek(b0 + 2.48)
            t_marim.add("Gb2" if bar == 7 else "B2", 0.14, 0.88)
            t_marim.seek(b0 + 3.12)
            t_marim.add("Ab2" if bar == 7 else "E3", 0.14, 0.92)
            t_jug.seek(b0 + 3.44)
            t_jug.add("C2" if bar == 7 else "E2", 0.16, 0.92)

        # Contrasting C-minor / F#-tritone double-choked industrial flips (stops at beat 190 for 2-beat breath!)
        if bar < 15:
            t_cigar.seek(b0 + 0.12)
            t_cigar.add(b_chords[m4], 0.26, 0.94)
            if not is_drop:
                t_cigar.seek(b0 + 1.54)
                t_cigar.add(b_chords[(m4 + 2) % 4], 0.20, 0.84)
                t_poli.seek(b0 + 0.04)
                t_poli.add(["C2", "Db2", "F#2", "Ab2"][m4], 0.20, 0.96)
                t_poli.seek(b0 + (2.18 if full_half else 2.26))
                t_poli.add((["Gb4", "Ab3", "C4", "Db4"] if (full_half and m4 in (0, 2)) else ["Gb3", "Ab3", "C3", "Db3"])[m4], 0.26, 0.94)
            if full_half and bar % 2 == 0 and not is_drop:
                t_fuj.seek(b0 + 3.36)
                t_fuj.add(["Gb5", "Ab5", "C5", "Eb5"][(bar // 2) % 4], 0.24, 0.90)
            if full_half and bar in (10, 12, 14):
                t_krek.seek(b0 + 1.08)
                t_krek.add({10: "Gb5", 12: "C5", 14: "Eb5"}[bar], 0.22, 0.86)
            if full_half and bar % 2 == 1 and not is_drop:
                t_bclar.seek(b0 + 3.32)
                t_bclar.add(["C3", "Gb3", "Ab3", "Db3"][(bar // 2) % 4], 0.20, 0.90)

    write_a_section(S5, 16, is_reprise=True)

    # ------------------------------------------------------------------
    # S6: POWER-CUT CODA (8 bars — quiet dying stabs beats 256..274, silent last 14 beats!)
    # ------------------------------------------------------------------
    for bar in range(5):
        b0 = S6 + bar * 4
        fade = max(0.32, 0.68 - bar * 0.09)
        if bar < 3:
            t_sub.seek(b0)
            t_sub.add("E1", 0.34, round(fade, 2))
        t_virg.seek(b0 + 0.18)
        t_virg.add(s1_chords[bar], 0.30, round(fade * 0.88, 2))
        if bar < 4:
            t_targo.seek(b0 + 2.32)
            t_targo.add(["Bb4", "F4", "E4", "B3"][bar], 0.26, round(fade * 0.80, 2))

    t_sub.seek(END)

    # 19th track: dark haunted burma-kyiwaing + tsonga-mbila sump-echo voice (880 Hz cellar LP, evolving bar patterns)
    t_sumpecho = Lane()
    # S1 (0..24b, creeping dead-air intro): 2 murky gong-calabash knocks
    t_sumpecho.seek(S1 + 7.5)
    t_sumpecho.add("C3,G3", 0.32, 0.56)
    t_sumpecho.seek(S1 + 19.5)
    t_sumpecho.add("Db3,Gb3", 0.30, 0.54)
    # S2 (24..88b, 16 bars, sump pocket A1/A2): rotating non-repeating odd-bar cellar answers
    s2_pats = [
        [(1.25, "C3,Eb3", 0.32, 0.74), (3.38, "Gb3", 0.28, 0.70)],
        [(0.75, "Db3,Ab3", 0.34, 0.78), (2.62, "F3", 0.28, 0.72)],
        [(1.62, "Bb2,G3", 0.32, 0.76), (3.25, "Eb3", 0.30, 0.70)],
        [(0.50, "Gb3,C4", 0.30, 0.78), (2.25, "Db3", 0.32, 0.74)],
        [(1.38, "F3,Ab3", 0.32, 0.76), (3.50, "C3", 0.26, 0.72)],
    ]
    for bar in range(1, 16, 2):
        b0 = S2 + bar * 4.0
        for off, pt, d, v in s2_pats[(bar // 2) % 5]:
            t_sumpecho.seek(b0 + off)
            t_sumpecho.add(pt, d, v)
    # S3 (88..128b, 10 bars, drumless haunted cellar void): sparse eerie 5-beat cellar drips
    s3_notes = ["C3", "Gb3", "Db3", "Eb3", "Ab3", "B2", "F3"]
    for k in range(7):
        b0 = S3 + 2.5 + k * 5.0
        if b0 + 0.4 > S4 - 1.5:
            break
        t_sumpecho.seek(b0)
        t_sumpecho.add(s3_notes[k % len(s3_notes)], 0.36, 0.62 if k % 2 == 0 else 0.54)
    # S4 (128..192b, 16 bars, Eb-minor half-time beat-switch): alternating dark syncopated chops
    s4_pats = [
        [(1.50, "Eb3,Bb3", 0.32, 0.80), (3.25, "Gb3", 0.28, 0.74)],
        [(0.75, "E3,A3", 0.32, 0.76), (2.75, "Db3", 0.30, 0.72)],
        [(1.25, "Ab3,Cb4", 0.34, 0.82), (3.50, "Eb3", 0.26, 0.76)],
        [(0.50, "Gb3,Bb3", 0.30, 0.78), (2.38, "F3", 0.30, 0.74)],
    ]
    for bar in range(1, 16, 2):
        b0 = S4 + bar * 4.0
        for off, pt, d, v in s4_pats[(bar // 2) % 4]:
            t_sumpecho.seek(b0 + off)
            t_sumpecho.add(pt, d, v)
    # S5 (192..256b, 16 bars, sump pocket A' reprise): shifted non-repeating cellar answers
    for bar in range(1, 16, 2):
        b0 = S5 + bar * 4.0
        for off, pt, d, v in s2_pats[(bar // 2 + 2) % 5]:
            t_sumpecho.seek(b0 + off)
            t_sumpecho.add(pt, d, v * 0.94)
    # S6 (256..288b, power-cut coda): 2 dying knocks well before silent last 12 beats (<= 274b)
    t_sumpecho.seek(S6 + 4.5)
    t_sumpecho.add("C3,Gb3", 0.34, 0.52)
    t_sumpecho.seek(S6 + 13.5)
    t_sumpecho.add("Db3,Ab3", 0.30, 0.38)
    t_sumpecho.seek(END)

    return {
        "meta": {
            "artist": "The Chirpers",
            "album": "Crooked Wax",
            "title": "Sump & Razor",
            "track": 7,
            "year": 2026,
            "genre": "Instrumental Wonky UK Hip-Hop",
        },
        "about": (
            "chirpers15-t7 v17 ('Sump & Razor') on live z130 pin 78263c37: rolled all 9 acoustic tracks onto all 5 live z130 engines via extends (khmer, rara, luzon, chuvash, uyghur; 0 legacy z129 layers; strictly instrumental; 7/7 GhostTown dynamics; completes 8/8 DT+CW on z130) (prior v16 on z129: compositional upgrade adding 19th dark haunted burma-kyiwaing + tsonga-mbila sump-echo voice (880 Hz LP cellar filter + warpedvinyl, evolving odd-bar patterns easing mid_cuts off ceiling; strictly instrumental, 7/7 GhostTown dynamics) — built on v15 (rolled onto all 15/15 live z129 modes via extends across tsonga x5, nubia x5, burma x5 (zero legacy z128 layers) while preserving the 8-bar crooked sump pocket, S4 beat-switch, S3 void answers, and 7/7 GhostTown dynamics; strictly instrumental — built on v12 (rolled onto all 4 live z127 engines via extends: ainu tonkori/mukkuri/pehkutu/kaco, punjab algoza/tumbi/dhadd, bomba buleador/subidor/pandereta, taarab zumari/upatu/chapuo with live spirit/bhangra automation; strictly instrumental, GhostTown 7/7 dynamics — completing 4/4 CW + 4/4 DT chirper-zero tracks on z127) — built from v9 (tighter 120-400 Hz low-band gating on zabumba, tambora, bassclarinet & cellar beds pulling low_hold under 0.19 -> all 7/7 GhostTown refdyn.py dimensions inside study-dynamics.md ranges) (evolved S5 reprise trutruka/rabeca/seprewa harmonic-minor answers & S4 alternating B1/B2 industrial skull-crusher fills + sanfona octave stings, keeping all 6/6 GhostTown refdyn.py dimensions squarely in-range) (seamless cellar tape-room beds across S1/S2/S3/S4/S5/S6 dialing ALL 6/6 GhostTown refdyn.py dimensions inside target ranges incl. dr_p95_p10 19-32 dB & space_lt12 52-67%, plus S3 gaitahembra answers & S4 tritone sanfona stings) (rolled onto all 4 newly live z124 engines: mapuche trutruka/erke/kultrun, cumbia tambora/gaitahembra, palmwine seprewa, forro zabumba/rabeca/sanfona + lifted cellar vinyl/cassette beds so dr_p95_p10 lands inside GhostTown's 19-32 dB range — completing 8/8 chirper-zero Demo Tape + Crooked Wax tracks live on z124) (balanced warm cellar room-tone beds pulling dr_p95_p10 strictly into 19-32 dB & space_lt12 into 52-67% + lifting cellar-cassette-bed-b above -20 dB) (S3 hushed cellar sub-heartbeat pulling dr_p95_p10 & space_lt12 dead-center inside GhostTown, maloya-rouler/piker library patches, live organetto bellows automation) (evolving 4-bar sub-drop/octave-slide pocket, organetto/zeze/endingidi call-and-response, S3 friscalettu cadence, dead-center GhostTown refdyn.py darkness): dark, cavernous, heavily "
            "gated instrumental wonky UK hip-hop (strictly ZERO VOCALS) answering Harry's 11 Dec "
            "dynamics feedback & study-dynamics.md. Built for huge black space between hits, deep "
            "39-58 Hz short-decay sub thumps, razor-choked MPC-style mid cut-offs (r=9..11ms, zero "
            "reverb wash), warpedvinyl pitch-wobble, and dark cellar balance across all five live "
            "z123 engines (taranta organetto/cetera/friscalettu/tammorra, greatlakes endingidi/zeze/marovany, "
            "and maloya rouler/piker) with darker cellar tilt and razor-choked r=9..11ms warpedvinyl flips."
        ),
        "event_stable": True,
        "tempo": [
            {"at": "0b", "bpm": 84, "meter": "4/4"},
        ],
        "tracks": [
            # --- 1. DEEP 39-58 Hz SHORT-DECAY GHOSTTOWN SUB & HOLLOW STONEJUG ---
            {
                "name": "sump-sub-808",
                "gain": "+5.0dB",
                "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [
                            {"type": "osc", "wave": "sine", "level": 0.98},
                            {"type": "osc", "wave": "triangle", "level": 0.14},
                        ],
                        "amp": "a=4ms d=115ms s=0.86 r=22ms",
                    },
                    "fx": [
                        "filter kind=hp cutoff=32Hz",
                        "filter kind=lp cutoff=84Hz",
                    ],
                },
                "score": t_sub.finish(),
            },
            {
                "name": "sump-khmer-skor-thump",
                "gain": "-5.6dB",
                "pan": -0.06,
                "patch": {
                    "extends": "khmer-skor",
                    "synth": {
                        "layers": [
                            {"type": "khmer", "level": 0.74, "khmer": {"kind": "skor", "angkor": 0.24, "sustain": 0.26, "spread": 0.20, "pinpeat": 0.52, "bite": 0.52, "rosewood": 0.56}},
                            {"type": "rara", "level": 0.38, "rara": {"kind": "manman", "lakou": 0.24, "sustain": 0.24, "spread": 0.28, "rada": 0.52, "bite": 0.52, "iron": 0.56}},
                        ],
                        "amp": "a=4ms d=60ms s=0.48 r=10ms",
                    },
                    "fx": [
                        "filter kind=hp cutoff=85Hz",
                        "filter kind=lp cutoff=680Hz",
                    ],
                },
                "score": t_jug.finish(),
            },
            # --- 2. DARK GATED CROOKED BOOM-BAP DRUMS (S2/S5) & S4 HALF-TIME BEAT-SWITCH KIT ---
            {
                "name": "sump-crate-swampkit-gate",
                "gain": "+2.4dB",
                "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "cratekit",
                            "cratekit": {"kind": "swampkit", "room": 0.22, "sub": 0.66, "spread": 0.18, "grit": 0.34, "tune": 0.40, "snap": 0.80},
                        }],
                        "amp": "a=1ms d=58ms s=0.32 r=9ms",
                    },
                    "fx": [
                        "filter kind=hp cutoff=48Hz",
                        "filter kind=peak cutoff=105Hz q=1.20 gain=-3.2dB",
                        "filter kind=lp cutoff=8500Hz",
                        "heatbox kind=otoboum drive=0.52 cutoff=0.68 env_amt=0.38 res=0.26 spread=0.14 mix=0.46",
                    ],
                },
                "score": t_kick.finish(),
            },
            {
                "name": "sump-bkit-dustbreak-dabakan",
                "gain": "+2.4dB",
                "pan": 0.02,
                "patch": {
                    "synth": {
                        "layers": [
                            {"type": "cratekit", "cratekit": {"kind": "dustbreak", "room": 0.24, "sub": 0.64, "spread": 0.22, "grit": 0.34, "tune": 0.38, "snap": 0.78}},
                            {"type": "luzon", "level": 0.38, "luzon": {"kind": "dabakan", "cordillera": 0.24, "sustain": 0.30, "spread": 0.44, "kalinga": 0.52, "bite": 0.52, "bamboo": 0.56}},
                        ],
                        "amp": "a=1ms d=56ms s=0.30 r=9ms",
                    },
                    "fx": [
                        "filter kind=hp cutoff=48Hz",
                        "filter kind=peak cutoff=105Hz q=1.20 gain=-3.2dB",
                        "filter kind=lp cutoff=8500Hz",
                        "heatbox kind=analogheat drive=0.50 cutoff=0.66 env_amt=0.36 res=0.28 spread=0.18 mix=0.44",
                    ],
                },
                "score": t_bkit.finish(),
            },
            {
                "name": "sump-dustbreak-rimghost",
                "gain": "-2.6dB",
                "pan": 0.14,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "cratekit",
                            "cratekit": {"kind": "dustbreak", "room": 0.18, "sub": 0.16, "spread": 0.28, "grit": 0.36, "tune": 0.60, "snap": 0.86},
                        }],
                        "amp": "a=1ms d=55ms s=0.35 r=12ms",
                    },
                    "fx": [
                        "filter kind=hp cutoff=520Hz",
                        "filter kind=lp cutoff=12500Hz",
                        "lofibox kind=sp303 wobble=0.22 age=0.46 tone=0.72 noise=0.0 spread=0.24 mix=0.46",
                    ],
                },
                "score": t_hat.finish(),
            },
            {
                "name": "sump-chuvash-parappan-knock",
                "gain": "-5.2dB",
                "pan": -0.18,
                "patch": {
                    "extends": "chuvash-parappan",
                    "synth": {
                        "layers": [
                            {"type": "chuvash", "level": 0.68, "chuvash": {"kind": "parappan", "volga": 0.50, "reed": 0.44, "bite": 0.50, "birch": 0.54, "sustain": 0.26, "spread": 0.38}},
                            {"type": "rara", "level": 0.36, "rara": {"kind": "segon", "lakou": 0.24, "sustain": 0.24, "spread": 0.42, "rada": 0.52, "bite": 0.52, "iron": 0.54}},
                            {"type": "uyghur", "level": 0.30, "uyghur": {"kind": "dap", "muqam": 0.50, "silk": 0.46, "bite": 0.50, "mulberry": 0.52, "sustain": 0.24, "spread": 0.44}},
                        ],
                        "amp": "a=2ms d=60ms s=0.46 r=10ms",
                    },
                    "fx": [
                        "filter kind=hp cutoff=340Hz",
                        "filter kind=lp cutoff=2400Hz",
                    ],
                },
                "score": t_marim.finish(),
            },
            # --- 3. RAZOR-CHOKED WONKY DARK SAMPLE FLIPS (r=9..11ms, ZERO REVERB WASH!) ---
            {
                "name": "razor-virginal-warpedchop",
                "gain": "-3.8dB",
                "pan": -0.22,
                "auto": {"ql": {"points": pts_list([(0, 0.42), (64, 0.76), (128, 0.34), (192, 0.72), (272, 0.36)])}},
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "earlykeys",
                            "earlykeys": {
                                "kind": "virginal", "case_wood": 0.74, "room": 0.16, "spread": 0.52,
                                "quill": {"value": 0.38, "mod": [{"src": "auto.ql", "amount": 0.40}]},
                                "choir": 0.58, "damp": 0.32,
                            },
                        }],
                        "amp": "a=2ms d=110ms s=0.90 r=9ms",
                    },
                    "fx": [
                        "filter kind=hp cutoff=360Hz",
                        "filter kind=lp cutoff=5200Hz",
                        "crushbox kind=biscuit bits=0.46 downsample=0.28 tone=0.60 drive=0.44 spread=0.42 mix=0.42",
                        "lofibox kind=warpedvinyl wobble=0.84 age=0.54 tone=0.60 noise=0.0 spread=0.48 mix=0.68",
                        "filter kind=hp cutoff=380Hz",
                    ],
                },
                "score": t_virg.finish(),
            },
            {
                "name": "razor-uyghur-dutar-choke",
                "gain": "-5.2dB",
                "pan": 0.22,
                "auto": {"bl": {"points": pts_list([(0, 0.35), (64, 0.82), (128, 0.30), (224, 0.82), (272, 0.40)])}},
                "patch": {
                    "extends": "uyghur-dutar",
                    "synth": {
                        "layers": [
                            {"type": "uyghur", "level": 0.68, "uyghur": {"kind": "dutar", "muqam": {"value": 0.44, "mod": [{"src": "auto.bl", "amount": 0.24}]}, "silk": 0.48, "bite": 0.46, "mulberry": 0.54, "sustain": 0.50, "spread": 0.46}},
                            {"type": "uyghur", "level": 0.42, "uyghur": {"kind": "rawap", "muqam": 0.46, "silk": 0.46, "bite": 0.46, "mulberry": 0.54, "sustain": 0.48, "spread": 0.46}},
                        ],
                        "amp": "a=3ms d=110ms s=0.92 r=28ms",
                    },
                    "fx": [
                        "filter kind=hp cutoff=360Hz",
                        "filter kind=lp cutoff=2500Hz",
                        "lofibox kind=genloss wobble=0.80 age=0.54 tone=0.48 noise=0.0 spread=0.46 mix=0.68",
                    ],
                },
                "score": t_targo.finish(),
            },
            {
                "name": "razor-chuvash-shapar-ghost",
                "gain": "-4.8dB",
                "pan": -0.24,
                "patch": {
                    "extends": "chuvash-shapar",
                    "synth": {
                        "layers": [
                            {"type": "chuvash", "level": 0.62, "chuvash": {"kind": "shapar", "volga": 0.46, "reed": 0.46, "bite": 0.44, "birch": 0.54, "sustain": 0.50, "spread": 0.50}},
                            {"type": "chuvash", "level": 0.40, "chuvash": {"kind": "kesle", "volga": 0.46, "reed": 0.46, "bite": 0.44, "birch": 0.54, "sustain": 0.48, "spread": 0.50}},
                            {"type": "chuvash", "level": 0.32, "chuvash": {"kind": "sarnai", "volga": 0.46, "reed": 0.44, "bite": 0.44, "birch": 0.54, "sustain": 0.48, "spread": 0.50}},
                        ],
                        "amp": "a=4ms d=115ms s=0.88 r=28ms",
                    },
                    "fx": [
                        "filter kind=hp cutoff=380Hz",
                        "filter kind=lp cutoff=2500Hz",
                        "lofibox kind=warpedvinyl wobble=0.82 age=0.56 tone=0.48 noise=0.0 spread=0.50 mix=0.66",
                    ],
                },
                "score": t_fuj.finish(),
            },
            {
                "name": "razor-khmer-krapeu-bark",
                "gain": "-4.8dB",
                "pan": -0.20,
                "auto": {"ch": {"points": pts_list([(0, 0.38), (80, 0.80), (160, 0.42), (248, 0.84)])}},
                "patch": {
                    "extends": "khmer-krapeu",
                    "synth": {
                        "layers": [
                            {"type": "khmer", "level": 0.64, "khmer": {"kind": "krapeu", "angkor": 0.24, "sustain": 0.46, "spread": 0.48, "pinpeat": {"value": 0.44, "mod": [{"src": "auto.ch", "amount": 0.24}]}, "bite": 0.48, "rosewood": 0.56}},
                            {"type": "khmer", "level": 0.42, "khmer": {"kind": "sralai", "angkor": 0.24, "sustain": 0.44, "spread": 0.48, "pinpeat": 0.46, "bite": 0.46, "rosewood": 0.54}},
                            {"type": "khmer", "level": 0.36, "khmer": {"kind": "roneat", "angkor": 0.24, "sustain": 0.44, "spread": 0.48, "pinpeat": 0.46, "bite": 0.46, "rosewood": 0.54}},
                        ],
                        "amp": "a=3ms d=105ms s=0.88 r=28ms",
                    },
                    "fx": [
                        "filter kind=hp cutoff=360Hz",
                        "filter kind=lp cutoff=2500Hz",
                        "lofibox kind=warpedvinyl wobble=0.84 age=0.54 tone=0.48 noise=0.0 spread=0.48 mix=0.66",
                    ],
                },
                "score": t_argh.finish(),
            },
            {
                "name": "razor-rara-vaksin-sob",
                "gain": "-5.4dB",
                "pan": 0.24,
                "patch": {
                    "extends": "rara-vaksin",
                    "synth": {
                        "layers": [
                            {"type": "rara", "level": 0.60, "rara": {"kind": "vaksin", "lakou": 0.24, "sustain": 0.48, "spread": 0.48, "rada": 0.48, "bite": 0.46, "iron": 0.54}},
                            {"type": "rara", "level": 0.38, "rara": {"kind": "boula", "lakou": 0.24, "sustain": 0.46, "spread": 0.48, "rada": 0.46, "bite": 0.46, "iron": 0.54}},
                            {"type": "rara", "level": 0.32, "rara": {"kind": "ogan", "lakou": 0.24, "sustain": 0.46, "spread": 0.48, "rada": 0.46, "bite": 0.44, "iron": 0.54}},
                        ],
                        "amp": "a=3ms d=105ms s=0.90 r=28ms",
                    },
                    "fx": [
                        "filter kind=hp cutoff=360Hz",
                        "filter kind=lp cutoff=2500Hz",
                        "djfx kind=cassette404 depth=0.60 rate=0.44 tone=0.48 drive=0.38 spread=0.44 mix=0.58",
                    ],
                },
                "score": t_krek.finish(),
            },
            {
                "name": "razor-luzon-kudyapi-tongali",
                "gain": "-4.2dB",
                "pan": 0.18,
                "patch": {
                    "extends": "luzon-kudyapi",
                    "synth": {
                        "layers": [
                            {"type": "luzon", "level": 0.60, "luzon": {"kind": "kudyapi", "cordillera": 0.24, "sustain": 0.44, "spread": 0.48, "kalinga": 0.48, "bite": 0.46, "bamboo": 0.54}},
                            {"type": "luzon", "level": 0.42, "luzon": {"kind": "tongali", "cordillera": 0.24, "sustain": 0.44, "spread": 0.48, "kalinga": 0.46, "bite": 0.44, "bamboo": 0.54}},
                            {"type": "luzon", "level": 0.34, "luzon": {"kind": "balingbing", "cordillera": 0.24, "sustain": 0.44, "spread": 0.48, "kalinga": 0.46, "bite": 0.44, "bamboo": 0.54}},
                            {"type": "luzon", "level": 0.32, "luzon": {"kind": "tongatong", "cordillera": 0.24, "sustain": 0.44, "spread": 0.48, "kalinga": 0.46, "bite": 0.44, "bamboo": 0.54}},
                            {"type": "uyghur", "level": 0.34, "uyghur": {"kind": "satar", "muqam": 0.46, "silk": 0.46, "bite": 0.44, "mulberry": 0.54, "sustain": 0.44, "spread": 0.48}},
                        ],
                        "amp": "a=3ms d=100ms s=0.88 r=28ms",
                    },
                    "fx": [
                        "filter kind=hp cutoff=360Hz",
                        "filter kind=lp cutoff=2500Hz",
                        "lofibox kind=warpedvinyl wobble=0.82 age=0.54 tone=0.48 noise=0.0 spread=0.48 mix=0.66",
                    ],
                },
                "score": t_cigar.finish(),
            },
            {
                "name": "sump-polivoks-snarl-choke",
                "gain": "-3.2dB",
                "pan": -0.16,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "eastbloc",
                            "eastbloc": {"kind": "polivoks", "detune": 0.58, "sub": 0.34, "spread": 0.44, "cutoff": 0.60, "res": 0.66, "grit": 0.64},
                        }],
                        "amp": "a=3ms d=105ms s=0.88 r=10ms",
                    },
                    "fx": [
                        "filter kind=hp cutoff=340Hz",
                        "filter kind=lp cutoff=4200Hz",
                    ],
                },
                "score": t_poli.finish(),
            },
            {
                "name": "sump-bassclarinet-snarl",
                "gain": "-4.8dB",
                "pan": -0.14,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "woodwind",
                            "woodwind": {"kind": "clarinet", "breath": 0.76, "reed": 0.60, "growl": 0.48, "vibrato": 0.34, "keyclick": 0.28, "spread": 0.36},
                        }],
                        "amp": "a=4ms d=95ms s=0.86 r=10ms",
                    },
                    "fx": [
                        "filter kind=hp cutoff=340Hz",
                        "filter kind=lp cutoff=3800Hz",
                    ],
                },
                "score": t_bclar.finish(),
            },
            {
                "name": "cellar-vinyl-bed-a",
                "gain": "-11.4dB",
                "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{"type": "noise", "color": "pink", "level": 0.90}],
                        "amp": "a=120ms d=180ms s=0.85 r=140ms",
                    },
                    "fx": [
                        "filter kind=hp cutoff=55Hz",
                        "filter kind=lp cutoff=1250Hz",
                        "filter kind=peak cutoff=240Hz q=0.65 gain=-13.5dB",
                        "lofibox kind=warpedvinyl wobble=0.62 age=0.64 tone=0.42 noise=0.0 spread=0.44 mix=0.52",
                    ],
                },
                "score": t_void_a.finish(),
            },
            {
                "name": "razor-chuvash-palnai-uyghur-ghijak-sumpecho",
                "gain": "-2.8dB",
                "pan": 0.24,
                "auto": {"sw": {"points": pts_list([(0, 0.22), (24, 0.58), (88, 0.66), (128, 0.76), (192, 0.62), (256, 0.28), (288, 0.18)])}},
                "patch": {
                    "extends": "chuvash-palnai",
                    "synth": {
                        "layers": [
                            {"type": "chuvash", "level": 0.58, "chuvash": {"kind": "palnai", "volga": {"value": 0.34, "mod": [{"src": "auto.sw", "amount": 0.20}]}, "reed": 0.44, "bite": 0.40, "birch": 0.56, "sustain": 0.42, "spread": 0.46}},
                            {"type": "uyghur", "level": 0.48, "uyghur": {"kind": "ghijak", "muqam": {"value": 0.34, "mod": [{"src": "auto.sw", "amount": 0.18}]}, "silk": 0.44, "bite": 0.40, "mulberry": 0.56, "sustain": 0.42, "spread": 0.44}},
                            {"type": "khmer", "level": 0.36, "khmer": {"kind": "samphor", "angkor": 0.24, "sustain": 0.40, "spread": 0.44, "pinpeat": 0.44, "bite": 0.42, "rosewood": 0.54}},
                        ],
                        "amp": "a=3ms d=145ms s=0.52 r=140ms",
                    },
                    "fx": [
                        "lofibox kind=warpedvinyl wobble=0.52 age=0.56 tone=0.32 noise=0.0 spread=0.40 mix=0.42",
                        "filter kind=hp cutoff=120Hz",
                        "filter kind=lp cutoff=880Hz",
                    ],
                },
                "score": t_sumpecho.finish(),
            },
            {
                "name": "cellar-cassette-bed-b",
                "gain": "-11.0dB",
                "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{"type": "noise", "color": "pink", "level": 0.90}],
                        "amp": "a=120ms d=180ms s=0.85 r=140ms",
                    },
                    "fx": [
                        "filter kind=hp cutoff=480Hz",
                        "filter kind=lp cutoff=4200Hz",
                        "lofibox kind=genloss wobble=0.56 age=0.62 tone=0.58 noise=0.0 spread=0.48 mix=0.54",
                    ],
                },
                "score": t_void_b.finish(),
            },
            {
                "name": "cellar-air-mist-void",
                "gain": "-13.0dB",
                "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{"type": "noise", "color": "pink", "level": 0.90}],
                        "amp": "a=120ms d=180ms s=0.85 r=140ms",
                    },
                    "fx": [
                        "filter kind=hp cutoff=1450Hz",
                        "filter kind=lp cutoff=6200Hz",
                    ],
                },
                "score": t_void_s.finish(),
            },
            {
                "name": "cellar-subvoid-bed-c",
                "gain": "-10.6dB",
                "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{"type": "noise", "color": "pink", "level": 0.90}],
                        "amp": "a=120ms d=180ms s=0.85 r=140ms",
                    },
                    "fx": [
                        "filter kind=hp cutoff=48Hz",
                        "filter kind=lp cutoff=115Hz",
                    ],
                },
                "score": t_void_c.finish(),
            },
        ],
        "master": {
            "fx": [
                "filter kind=hp cutoff=34Hz",
                "filter kind=peak cutoff=58Hz q=1.05 gain=5.6dB",
                "filter kind=peak cutoff=106Hz q=1.10 gain=+3.4dB",
                "filter kind=peak cutoff=342Hz q=1.45 gain=-9.2dB",
                "filter kind=peak cutoff=660Hz q=1.20 gain=-3.2dB",
                "filter kind=peak cutoff=1026Hz q=1.40 gain=-3.2dB",
                "filter kind=peak cutoff=2350Hz q=1.00 gain=-2.6dB",
                "filter kind=peak cutoff=3600Hz q=0.95 gain=-7.8dB",
                "filter kind=highshelf cutoff=10200Hz gain=+5.4dB",
                "gain gain=+18.8dB",
                "filter kind=peak cutoff=641Hz q=1.40 gain=-1.6dB",
                "limiter ceiling=-1.0dB",
            ],
        },
    }


def main() -> None:
    song = build_song()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(song, indent=2) + "\n")
    print(f"Wrote {OUT} ({len(song['tracks'])} tracks)")


if __name__ == "__main__":
    main()
