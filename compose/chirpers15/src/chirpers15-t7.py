"""Sump & Razor, Crooked Wax t7 v37. Instrumental wonky UK hip-hop.

Short dry gates, deep sub, room noise and gaps. Two clocks trade speeds
in the ten-bar breakdown. Live z150, 288 beats at 80 bpm.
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
    # Six intro bars, sixteen pocket bars, ten cellar bars, sixteen each of the
    # half-time switch and reprise, then eight bars for the drop to silence.
    S1 = 0
    S2 = S1 + 24
    S3 = S2 + 64
    S4 = S3 + 40
    S5 = S4 + 64
    S6 = S5 + 64
    END = S6 + 32  # 288 beats

    t_sub = Lane()
    t_jug = Lane()
    t_kick = Lane()
    t_bkit = Lane()
    t_hat = Lane()
    t_marim = Lane()
    t_targo = Lane()
    t_argh = Lane()
    t_krek = Lane()
    t_virg = Lane()
    t_poli = Lane()
    t_cigar = Lane()
    t_bclar = Lane()
    t_fuj = Lane()
    t_void_a = Lane()
    t_void_b = Lane()
    t_void_s = Lane()
    t_void_c = Lane()

    # Vinyl under both A sections, cassette under the switch.
    # Mist frames the intro and coda. The breakdown has a separate rumble.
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
    # SECTION A / A': SUMP POCKET (16 bars split into 8-bar stripped A1 + 8-bar full A2)
    # ------------------------------------------------------------------
    def write_a_section(start_beat: int, bars: int, is_reprise: bool = False) -> None:
        sub_roots = ["E1", "F1", "Eb1", "G1"]
        sub_hi = ["E2", "F2", "Bb1", "D2"]
        a_chords = ["E3,F3,B3", "F3,Ab3,C4", "E3,G3,Bb3", "D#3,F#3,A3"]
        drum_pats = [
            [(0.0, "C2", 0.22, 0.96), (1.64, "C2", 0.18, 0.78), (2.10, "D2", 0.16, 0.96)],
            [
                (0.0, "C2", 0.22, 0.94),
                (0.72, "C2", 0.18, 0.74),
                (2.12, "D2", 0.16, 0.96),
                (3.42, "C2", 0.18, 0.82),
            ],
            [(0.0, "C2", 0.22, 0.96), (2.14, "D2", 0.16, 0.96), (2.86, "C2", 0.18, 0.80)],
            [
                (0.0, "C2", 0.22, 0.92),
                (1.12, "D2", 0.14, 0.76),
                (1.84, "C2", 0.18, 0.84),
                (3.12, "D2", 0.16, 0.96),
            ],
            # Second-half variants delay the downbeat and drag the snare.
            [
                (0.42, "C2", 0.22, 0.96),
                (1.76, "C2", 0.16, 0.80),
                (2.18, "D2", 0.16, 0.96),
                (3.62, "C2", 0.16, 0.74),
            ],
            [
                (0.0, "C2", 0.22, 0.94),
                (1.34, "D2", 0.14, 0.74),
                (2.16, "D2", 0.16, 0.96),
                (3.24, "C2", 0.18, 0.84),
            ],
            [
                (0.0, "C2", 0.22, 0.96),
                (0.88, "C2", 0.16, 0.78),
                (2.22, "D2", 0.16, 0.96),
                (3.48, "D2", 0.14, 0.80),
            ],
            [
                (0.0, "C2", 0.22, 0.94),
                (1.58, "C2", 0.18, 0.84),
                (2.74, "D2", 0.16, 0.96),
                (3.56, "C2", 0.16, 0.82),
            ],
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
            full_half = bar >= 8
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
                    hat_offs = (
                        [(0.56, 0.74), (2.68, 0.78)]
                        if m4 % 2 == 0
                        else [(1.28, 0.74), (3.62, 0.68)]
                    )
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

            # Sparse bow and virginal strokes in the first half.
            # Add short opposing chops and bass clarinet in the second.
            ch = a_chords[m4]
            chop_off = 0.06 if m4 % 2 == 0 else 0.38
            if full_half or (bar % 2 == 0):
                t_virg.seek(b0 + chop_off)
                t_virg.add(ch, 0.32, 0.90 if full_half else 0.76)
            if full_half and not is_drop and m4 in (0, 2):
                t_virg.seek(b0 + 1.48)
                t_virg.add(a_chords[(m4 + 1) % 4], 0.26, 0.80)

            if not is_drop:
                t_off = (
                    (2.36 if m4 % 2 == 0 else 2.62)
                    if is_reprise
                    else (2.52 if m4 % 2 == 0 else 2.24)
                )
                t_targo.seek(b0 + t_off)
                if is_reprise and full_half:
                    org_p = ["B4,F5", "C5,Gb5", "Bb4,F5", "A4,E5"][m4]
                else:
                    org_p = (
                        ["B4,E5", "C5,F5", "Bb4,E5", "A4,Eb5"]
                        if full_half
                        else ["B4", "C5", "Bb4", "A4"]
                    )[m4]
                t_targo.add(org_p, 0.30, 0.90 if full_half else 0.80)
            else:
                t_targo.seek(b0 + 2.20)
                t_targo.add("Bb4,E5" if is_reprise else "Bb4", 0.34, 0.82)

            if full_half and bar % 2 == 1 and not is_drop:
                idx_k = (bar // 2) % 4
                k_pairs = (
                    [("G5", "F#5"), ("F5", "E5"), ("C5", "B4"), ("Bb5", "A5")]
                    if is_reprise
                    else [("F5", "E5"), ("E5", "Eb5"), ("Bb4", "A4"), ("G5", "F5")]
                )
                p1, p2 = k_pairs[idx_k]
                t_krek.seek(b0 + (3.06 if is_reprise else 3.16))
                t_krek.add(p1, 0.18, 0.86 if is_reprise else 0.80)
                t_krek.seek(b0 + (3.44 if is_reprise else 3.54))
                t_krek.add(p2, 0.22, 0.94 if is_reprise else 0.88)

            if full_half and bar % 2 == 0 and not is_drop:
                idx_a = (bar // 2) % 4
                a_pairs = (
                    [("C5", "B4"), ("G4", "F#4"), ("Bb4", "A4"), ("F4", "E4")]
                    if is_reprise
                    else [("Bb4", "A4"), ("F4", "E4"), ("G4", "F#4"), ("E4", "Eb4")]
                )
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
    # S3: ten bars in the cellar.
    # ------------------------------------------------------------------
    # Each 20-beat pass starts with the two clocks striking together.
    # They trade periods at the second meeting, keeping the pitches on their sides.
    def clocks(lane: Lane, high: bool) -> None:
        pitches = (
            ("Ab5", "Gb5", "D5", "Eb5", "C6", "Gb5", "Eb5", "D5", "Ab5")
            if high
            else ("Ab3", "Gb3", "Db3", "Eb3", "Gb3", "B2", "F3", "C3", "Ab3")
        )
        periods = (4, 5) if high else (5, 4)
        notes = iter(pitches)
        for half, period in enumerate(periods):
            for offset in range(0, 20, period):
                lane.seek(S3 + half * 20 + 1.5 + offset)
                velocity = 0.68 if offset == 0 else (0.52 if high else 0.56)
                lane.add(next(notes), 0.21 if high else 0.32, velocity)

    clocks(t_fuj, high=True)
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
        if bar in (2, 6):
            t_bclar.seek(b0 + 1.44)
            t_bclar.add("E2" if bar == 2 else "Bb2", 0.30, 0.58)
        if bar in (3, 7):
            t_cigar.seek(b0 + 2.12)
            t_cigar.add("Eb4,A4" if bar == 3 else "F4,B4", 0.34, 0.56)
        if bar in (5, 8):
            t_krek.seek(b0 + 1.18)
            t_krek.add("F5" if bar == 5 else "Eb5", 0.24, 0.54)
        if bar == 9:
            t_bkit.seek(b0 + 3.16)
            t_bkit.add("D2", 0.16, 0.90)

    # ------------------------------------------------------------------
    # S4: SECTION B HALF-TIME SKULL-CRUSHER BEAT-SWITCH (16 bars = B1 stripped + B2 full)
    # ------------------------------------------------------------------
    b_roots = ["C2", "Db2", "F#1", "Ab1"]
    b_chords = ["C4,Eb4,Gb4", "Db4,F4,Ab4", "C4,Gb4,Ab4", "Eb4,Gb4,C5"]
    for bar in range(16):
        b0 = S4 + bar * 4
        m4 = bar % 4
        root = b_roots[m4]
        full_half = bar >= 8
        is_drop = (bar == 7) or (bar == 15)
        bkit_bars = [
            [
                (0.0, "C2", 0.22, 0.96),
                (1.24, "D2", 0.14, 0.76),
                (1.84, "C2", 0.18, 0.86),
                (2.88, "D2", 0.18, 0.96),
            ],
            [
                (0.0, "C2", 0.22, 0.94),
                (0.86, "C2", 0.16, 0.74),
                (2.14, "D2", 0.18, 0.96),
                (3.44, "C2", 0.16, 0.82),
            ],
            [
                (0.34, "C2", 0.22, 0.96),
                (1.52, "D2", 0.14, 0.78),
                (2.86, "D2", 0.18, 0.96),
                (3.58, "C2", 0.16, 0.78),
            ],
            [
                (0.0, "C2", 0.22, 0.94),
                (1.16, "C2", 0.18, 0.84),
                (2.64, "D2", 0.18, 0.96),
                (3.40, "D2", 0.14, 0.84),
            ],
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

        # C minor and tritone chops leave a breath before the reprise.
        if bar < 15:
            t_cigar.seek(b0 + 0.12)
            t_cigar.add(b_chords[m4], 0.26, 0.94)
            if not is_drop:
                t_cigar.seek(b0 + 1.54)
                t_cigar.add(b_chords[(m4 + 2) % 4], 0.20, 0.84)
                t_poli.seek(b0 + 0.04)
                t_poli.add(["C2", "Db2", "F#2", "Ab2"][m4], 0.20, 0.96)
                t_poli.seek(b0 + (2.18 if full_half else 2.26))
                t_poli.add(
                    (
                        ["Gb4", "Ab3", "C4", "Db4"]
                        if (full_half and m4 in (0, 2))
                        else ["Gb3", "Ab3", "C3", "Db3"]
                    )[m4],
                    0.26,
                    0.94,
                )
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
    # S6: POWER-CUT CODA (8 bars — quiet dying stabs beats 256..274, silent last 14 beats)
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

    # Low-passed answer to the left-hand clock.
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
    clocks(t_sumpecho, high=False)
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
            "Crooked Wax t7 v37 on z150 pin 491252fc. Two cellar clocks meet at 89.5 "
            "and 109.5 beats. The high chop on the left and the muffled right answer "
            "trade four- and five-beat pulses. Instrumental UK hip-hop, fifteen Chamorro, "
            "Makonde and Selkup modes with five Makonde gains before the track effects."
        ),
        "event_stable": True,
        "tempo": [
            {"at": "0b", "bpm": 80, "meter": "4/4"},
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
                "name": "sump-chamorro-haggan-makonde-lipiko-thump",
                "gain": "-3.6dB",
                "pan": -0.06,
                "patch": {
                    "extends": "makonde-lipiko",
                    "synth": {
                        "layers": [
                            {
                                "type": "chamorro",
                                "level": 0.70,
                                "chamorro": {
                                    "kind": "haggan",
                                    "hagatna": 0.48,
                                    "sustain": 0.26,
                                    "spread": 0.20,
                                    "chamorro": 0.50,
                                    "bite": 0.48,
                                    "latte": 0.54,
                                },
                            },
                            {
                                "type": "makonde",
                                "level": 0.42,
                                "makonde": {
                                    "kind": "lipiko",
                                    "mueda": 0.28,
                                    "sustain": 0.24,
                                    "spread": 0.28,
                                    "makonde": 0.50,
                                    "ruvuma": 0.56,
                                    "bite": 0.46,
                                },
                            },
                        ],
                        "amp": "a=4ms d=60ms s=0.48 r=10ms",
                    },
                },
                "fx": [
                    "filter kind=hp cutoff=85Hz",
                    "filter kind=lp cutoff=660Hz",
                ],
                "score": t_jug.finish(),
            },
            # --- 2. DARK GATED CROOKED BOOM-BAP DRUMS (S2/S5) & S4 HALF-TIME BEAT-SWITCH KIT ---
            {
                "name": "sump-crate-swampkit-gate",
                "gain": "+2.4dB",
                "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [
                            {
                                "type": "cratekit",
                                "cratekit": {
                                    "kind": "swampkit",
                                    "room": 0.22,
                                    "sub": 0.66,
                                    "spread": 0.18,
                                    "grit": 0.34,
                                    "tune": 0.40,
                                    "snap": 0.80,
                                },
                            }
                        ],
                        "amp": "a=1ms d=58ms s=0.32 r=9ms",
                    },
                    "fx": [
                        "filter kind=hp cutoff=48Hz",
                        "filter kind=peak cutoff=105Hz q=1.20 gain=-3.2dB",
                        "filter kind=lp cutoff=8500Hz",
                        (
                            "heatbox kind=otoboum drive=0.52 cutoff=0.68 "
                            "env_amt=0.38 res=0.26 spread=0.14 mix=0.46"
                        ),
                    ],
                },
                "score": t_kick.finish(),
            },
            {
                "name": "sump-bkit-dustbreak-selkup-pyngyr",
                "gain": "+2.4dB",
                "pan": 0.02,
                "patch": {
                    "synth": {
                        "layers": [
                            {
                                "type": "cratekit",
                                "cratekit": {
                                    "kind": "dustbreak",
                                    "room": 0.24,
                                    "sub": 0.64,
                                    "spread": 0.22,
                                    "grit": 0.34,
                                    "tune": 0.38,
                                    "snap": 0.78,
                                },
                            },
                            {
                                "type": "selkup",
                                "level": 0.38,
                                "selkup": {
                                    "kind": "pyngyr",
                                    "narym": 0.28,
                                    "sustain": 0.30,
                                    "spread": 0.44,
                                    "selkup": 0.50,
                                    "bite": 0.46,
                                    "kolpashevo": 0.56,
                                },
                            },
                        ],
                        "amp": "a=1ms d=56ms s=0.30 r=9ms",
                    },
                    "fx": [
                        "filter kind=hp cutoff=48Hz",
                        "filter kind=peak cutoff=105Hz q=1.20 gain=-3.2dB",
                        "filter kind=lp cutoff=8500Hz",
                        (
                            "heatbox kind=analogheat drive=0.50 cutoff=0.66 "
                            "env_amt=0.36 res=0.28 spread=0.18 mix=0.44"
                        ),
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
                        "layers": [
                            {
                                "type": "cratekit",
                                "cratekit": {
                                    "kind": "dustbreak",
                                    "room": 0.18,
                                    "sub": 0.16,
                                    "spread": 0.28,
                                    "grit": 0.36,
                                    "tune": 0.60,
                                    "snap": 0.86,
                                },
                            }
                        ],
                        "amp": "a=1ms d=55ms s=0.35 r=12ms",
                    },
                    "fx": [
                        "filter kind=hp cutoff=520Hz",
                        "filter kind=lp cutoff=12500Hz",
                        (
                            "lofibox kind=sp303 wobble=0.22 age=0.46 tone=0.72 "
                            "noise=0.0 spread=0.24 mix=0.46"
                        ),
                    ],
                },
                "score": t_hat.finish(),
            },
            {
                "name": "sump-chamorro-kaskabet-makonde-chipekwa-knock",
                "gain": "-1.8dB",
                "pan": -0.18,
                "patch": {
                    "extends": "makonde-chipekwa",
                    "synth": {
                        "layers": [
                            {
                                "type": "chamorro",
                                "level": 0.64,
                                "chamorro": {
                                    "kind": "kaskabet",
                                    "hagatna": 0.46,
                                    "sustain": 0.26,
                                    "spread": 0.38,
                                    "chamorro": 0.50,
                                    "bite": 0.46,
                                    "latte": 0.52,
                                },
                            },
                            {
                                "type": "makonde",
                                "level": 0.42,
                                "makonde": {
                                    "kind": "chipekwa",
                                    "mueda": 0.28,
                                    "sustain": 0.24,
                                    "spread": 0.42,
                                    "makonde": 0.50,
                                    "ruvuma": 0.54,
                                    "bite": 0.48,
                                },
                            },
                        ],
                        "amp": "a=2ms d=60ms s=0.46 r=10ms",
                    },
                },
                "fx": [
                    "filter kind=hp cutoff=340Hz",
                    "filter kind=lp cutoff=2200Hz",
                ],
                "score": t_marim.finish(),
            },
            # --- 3. RAZOR-CHOKED WONKY DARK SAMPLE FLIPS (r=9..11ms, ZERO REVERB WASH) ---
            {
                "name": "razor-virginal-warpedchop",
                "gain": "-3.8dB",
                "pan": -0.22,
                "auto": {
                    "ql": {
                        "points": pts_list(
                            [(0, 0.42), (64, 0.76), (128, 0.34), (192, 0.72), (272, 0.36)]
                        )
                    }
                },
                "patch": {
                    "synth": {
                        "layers": [
                            {
                                "type": "earlykeys",
                                "earlykeys": {
                                    "kind": "virginal",
                                    "case_wood": 0.74,
                                    "room": 0.16,
                                    "spread": 0.52,
                                    "quill": {
                                        "value": 0.38,
                                        "mod": [{"src": "auto.ql", "amount": 0.40}],
                                    },
                                    "choir": 0.58,
                                    "damp": 0.32,
                                },
                            }
                        ],
                        "amp": "a=2ms d=110ms s=0.90 r=9ms",
                    },
                    "fx": [
                        "filter kind=hp cutoff=360Hz",
                        "filter kind=lp cutoff=5200Hz",
                        (
                            "crushbox kind=biscuit bits=0.46 downsample=0.28 "
                            "tone=0.60 drive=0.44 spread=0.42 mix=0.42"
                        ),
                        (
                            "lofibox kind=warpedvinyl wobble=0.84 age=0.54 tone=0.60 "
                            "noise=0.0 spread=0.48 mix=0.68"
                        ),
                        "filter kind=hp cutoff=380Hz",
                    ],
                },
                "score": t_virg.finish(),
            },
            {
                "name": "razor-makonde-njuga-chamorro-belembao-choke",
                "gain": "-2.2dB",
                "pan": 0.22,
                "auto": {
                    "bl": {
                        "points": pts_list(
                            [(0, 0.35), (64, 0.82), (128, 0.30), (224, 0.82), (272, 0.40)]
                        )
                    }
                },
                "patch": {
                    "extends": "makonde-njuga",
                    "synth": {
                        "layers": [
                            {
                                "type": "makonde",
                                "level": 0.60,
                                "makonde": {
                                    "kind": "njuga",
                                    "mueda": 0.30,
                                    "sustain": 0.50,
                                    "spread": 0.46,
                                    "makonde": {
                                        "value": 0.44,
                                        "mod": [{"src": "auto.bl", "amount": 0.24}],
                                    },
                                    "ruvuma": 0.54,
                                    "bite": 0.42,
                                },
                            },
                            {
                                "type": "chamorro",
                                "level": 0.44,
                                "chamorro": {
                                    "kind": "belembao",
                                    "hagatna": 0.30,
                                    "sustain": 0.48,
                                    "spread": 0.46,
                                    "chamorro": 0.46,
                                    "bite": 0.42,
                                    "latte": 0.54,
                                },
                            },
                        ],
                        "amp": "a=3ms d=135ms s=0.92 r=62ms",
                    },
                },
                "fx": [
                    "filter kind=hp cutoff=360Hz",
                    "filter kind=lp cutoff=2250Hz",
                    (
                        "lofibox kind=genloss wobble=0.80 age=0.54 tone=0.44 "
                        "noise=0.0 spread=0.46 mix=0.68"
                    ),
                ],
                "score": t_targo.finish(),
            },
            {
                "name": "razor-makonde-mkulungwa-selkup-taz-ghost",
                "gain": "-2.6dB",
                "pan": -0.59,
                "patch": {
                    "extends": "makonde-mkulungwa",
                    "synth": {
                        "layers": [
                            {
                                "type": "makonde",
                                "level": 0.60,
                                "makonde": {
                                    "kind": "mkulungwa",
                                    "mueda": 0.30,
                                    "sustain": 0.50,
                                    "spread": 0.50,
                                    "makonde": 0.46,
                                    "ruvuma": 0.54,
                                    "bite": 0.42,
                                },
                            },
                            {
                                "type": "selkup",
                                "level": 0.44,
                                "selkup": {
                                    "kind": "taz",
                                    "narym": 0.30,
                                    "sustain": 0.48,
                                    "spread": 0.50,
                                    "selkup": 0.46,
                                    "bite": 0.42,
                                    "kolpashevo": 0.54,
                                },
                            },
                        ],
                        "amp": "a=4ms d=140ms s=0.88 r=62ms",
                    },
                },
                "fx": [
                    "filter kind=hp cutoff=380Hz",
                    "filter kind=lp cutoff=2250Hz",
                    (
                        "lofibox kind=warpedvinyl wobble=0.82 age=0.56 tone=0.44 "
                        "noise=0.0 spread=0.50 mix=0.66"
                    ),
                ],
                "score": t_fuj.finish(),
            },
            {
                "name": "razor-makonde-chipekwa-chamorro-kulu-bark",
                "gain": "-4.8dB",
                "pan": -0.2,
                "auto": {
                    "ch": {"points": pts_list([(0, 0.38), (80, 0.80), (160, 0.42), (248, 0.84)])}
                },
                "patch": {
                    "extends": "makonde-chipekwa",
                    "synth": {
                        "layers": [
                            {
                                "type": "makonde",
                                "level": 0.60,
                                "makonde": {
                                    "kind": "chipekwa",
                                    "mueda": 0.28,
                                    "sustain": 0.46,
                                    "spread": 0.48,
                                    "makonde": {
                                        "value": 0.44,
                                        "mod": [{"src": "auto.ch", "amount": 0.24}],
                                    },
                                    "ruvuma": 0.56,
                                    "bite": 0.44,
                                },
                            },
                            {
                                "type": "chamorro",
                                "level": 0.44,
                                "chamorro": {
                                    "kind": "kulu",
                                    "hagatna": 0.28,
                                    "sustain": 0.44,
                                    "spread": 0.48,
                                    "chamorro": 0.46,
                                    "bite": 0.44,
                                    "latte": 0.54,
                                },
                            },
                        ],
                        "amp": "a=3ms d=130ms s=0.88 r=62ms",
                    },
                },
                "fx": [
                    "filter kind=hp cutoff=360Hz",
                    "filter kind=lp cutoff=2250Hz",
                    (
                        "lofibox kind=warpedvinyl wobble=0.84 age=0.54 tone=0.44 "
                        "noise=0.0 spread=0.48 mix=0.66"
                    ),
                ],
                "score": t_argh.finish(),
            },
            {
                "name": "razor-selkup-shur-makonde-dimbila-sob",
                "gain": "-0.2dB",
                "pan": 0.24,
                "patch": {
                    "extends": "makonde-dimbila",
                    "synth": {
                        "layers": [
                            {
                                "type": "selkup",
                                "level": 0.56,
                                "selkup": {
                                    "kind": "shur",
                                    "narym": 0.30,
                                    "sustain": 0.48,
                                    "spread": 0.48,
                                    "selkup": 0.46,
                                    "bite": 0.44,
                                    "kolpashevo": 0.52,
                                },
                            },
                            {
                                "type": "makonde",
                                "level": 0.44,
                                "makonde": {
                                    "kind": "dimbila",
                                    "mueda": 0.30,
                                    "sustain": 0.46,
                                    "spread": 0.48,
                                    "makonde": 0.46,
                                    "ruvuma": 0.52,
                                    "bite": 0.44,
                                },
                            },
                        ],
                        "amp": "a=3ms d=130ms s=0.90 r=62ms",
                    },
                },
                "fx": [
                    "filter kind=hp cutoff=360Hz",
                    "filter kind=lp cutoff=2200Hz",
                    (
                        "djfx kind=cassette404 depth=0.60 rate=0.44 tone=0.44 "
                        "drive=0.38 spread=0.44 mix=0.58"
                    ),
                ],
                "score": t_krek.finish(),
            },
            {
                "name": "razor-makonde-dimbila-chamorro-piao-selkup-tyldy",
                "gain": "+1.0dB",
                "pan": 0.18,
                "patch": {
                    "extends": "makonde-dimbila",
                    "synth": {
                        "layers": [
                            {
                                "type": "makonde",
                                "level": 0.50,
                                "makonde": {
                                    "kind": "dimbila",
                                    "mueda": 0.28,
                                    "sustain": 0.44,
                                    "spread": 0.48,
                                    "makonde": 0.46,
                                    "ruvuma": 0.54,
                                    "bite": 0.44,
                                },
                            },
                            {
                                "type": "chamorro",
                                "level": 0.38,
                                "chamorro": {
                                    "kind": "piao",
                                    "hagatna": 0.28,
                                    "sustain": 0.44,
                                    "spread": 0.48,
                                    "chamorro": 0.46,
                                    "bite": 0.44,
                                    "latte": 0.54,
                                },
                            },
                            {
                                "type": "selkup",
                                "level": 0.24,
                                "selkup": {
                                    "kind": "tyldy",
                                    "narym": 0.28,
                                    "sustain": 0.42,
                                    "spread": 0.48,
                                    "selkup": 0.44,
                                    "bite": 0.42,
                                    "kolpashevo": 0.54,
                                },
                            },
                        ],
                        "amp": "a=3ms d=125ms s=0.88 r=62ms",
                    },
                },
                "fx": [
                    "filter kind=hp cutoff=360Hz",
                    "filter kind=lp cutoff=2200Hz",
                    (
                        "lofibox kind=warpedvinyl wobble=0.82 age=0.54 tone=0.44 "
                        "noise=0.0 spread=0.48 mix=0.66"
                    ),
                ],
                "score": t_cigar.finish(),
            },
            {
                "name": "sump-polivoks-snarl-choke",
                "gain": "-3.2dB",
                "pan": -0.16,
                "patch": {
                    "synth": {
                        "layers": [
                            {
                                "type": "eastbloc",
                                "eastbloc": {
                                    "kind": "polivoks",
                                    "detune": 0.58,
                                    "sub": 0.34,
                                    "spread": 0.44,
                                    "cutoff": 0.60,
                                    "res": 0.66,
                                    "grit": 0.64,
                                },
                            }
                        ],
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
                        "layers": [
                            {
                                "type": "woodwind",
                                "woodwind": {
                                    "kind": "clarinet",
                                    "breath": 0.76,
                                    "reed": 0.60,
                                    "growl": 0.48,
                                    "vibrato": 0.34,
                                    "keyclick": 0.28,
                                    "spread": 0.36,
                                },
                            }
                        ],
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
                        (
                            "lofibox kind=warpedvinyl wobble=0.62 age=0.64 tone=0.42 "
                            "noise=0.0 spread=0.44 mix=0.52"
                        ),
                    ],
                },
                "score": t_void_a.finish(),
            },
            {
                "name": "razor-selkup-parang-makonde-mkulungwa-sumpecho",
                "gain": "-0.6dB",
                "pan": 0.59,
                "auto": {
                    "sw": {
                        "points": pts_list(
                            [
                                (0, 0.22),
                                (24, 0.58),
                                (88, 0.66),
                                (128, 0.76),
                                (192, 0.62),
                                (256, 0.28),
                                (288, 0.18),
                            ]
                        )
                    }
                },
                "patch": {
                    "extends": "makonde-mkulungwa",
                    "synth": {
                        "layers": [
                            {
                                "type": "selkup",
                                "level": 0.52,
                                "selkup": {
                                    "kind": "parang",
                                    "narym": 0.28,
                                    "sustain": 0.42,
                                    "spread": 0.46,
                                    "selkup": {
                                        "value": 0.34,
                                        "mod": [{"src": "auto.sw", "amount": 0.20}],
                                    },
                                    "bite": 0.40,
                                    "kolpashevo": 0.54,
                                },
                            },
                            {
                                "type": "makonde",
                                "level": 0.44,
                                "makonde": {
                                    "kind": "mkulungwa",
                                    "mueda": 0.46,
                                    "sustain": 0.42,
                                    "spread": 0.44,
                                    "makonde": {
                                        "value": 0.34,
                                        "mod": [{"src": "auto.sw", "amount": 0.18}],
                                    },
                                    "ruvuma": 0.54,
                                    "bite": 0.40,
                                },
                            },
                        ],
                        "amp": "a=3ms d=165ms s=0.58 r=180ms",
                    },
                },
                "fx": [
                    (
                        "lofibox kind=warpedvinyl wobble=0.52 age=0.56 tone=0.32 "
                        "noise=0.0 spread=0.40 mix=0.42"
                    ),
                    "filter kind=hp cutoff=120Hz",
                    "filter kind=lp cutoff=860Hz",
                ],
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
                        (
                            "lofibox kind=genloss wobble=0.56 age=0.62 tone=0.58 "
                            "noise=0.0 spread=0.48 mix=0.54"
                        ),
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
                "filter kind=peak cutoff=58Hz q=1.05 gain=4.4dB",
                "filter kind=peak cutoff=71Hz q=3.20 gain=-1.2dB",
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
