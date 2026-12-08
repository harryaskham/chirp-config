#!/usr/bin/env python3
"""Generate chirpers14-t3 v10 'African Griot Harps, Vintage Studio Mics, Electra Stage Pianos & Acoustic Echo Chambers' (z95 pin eaede739).

Keeps chirpers14-t3's F# Lydian Canopy sonic world and 2:4:3 metric modulation (80 bpm 5/4 ->
160 bpm 4/4 Electra/Griot/Mic DnB with 12-bar Bullet/Goldstar/Ngoni halftime bridge ->
120 bpm 7/8 A Lydian Valiha/Claviset/Hohnert/Krar showcase -> hushed Valiha & Ribbon44 valley
-> 160 bpm full return -> transfigured 5/4 Kora/U47/Musikverein coda; 440 beats, ~224 s) while
spotlighting ALL FOUR newly live z95 engines (griot x5, mic x5, electra x5, chamber x5 — all
20 modes!) with 10 libguard-clean additive patches strictly in chirper-zero namespaces
(griot-*, mic-*).
"""

from __future__ import annotations

import json
import pathlib
import sys

ROOT = pathlib.Path("/home/harry/.config/chirp")
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "songs" / "chirpers14-t3.yaml"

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
    # 1. GRIOT (5 modes via patches/griot-*.yaml)
    # ------------------------------------------------------------------
    t_kora = Lane()
    t_ngoni = Lane()
    t_krar = Lane()
    t_valiha = Lane()
    t_nyatiti = Lane()

    # S1 (0..60b, 5/4 @ 80 bpm): Kora carries the Canopy Lydian motif, returns in S5 & S6
    kora_s1 = [
        ("F#4", 1.5, 0.58), ("A#4", 1.0, 0.62), ("C#5", 1.0, 0.66), ("C5", 1.5, 0.64),
        ("G#4", 1.5, 0.58), ("A#4", 1.5, 0.60), ("F#4", 2.0, 0.56),
        ("D#4", 1.5, 0.54), ("F#4", 1.0, 0.60), ("C#5", 1.0, 0.64), ("C5", 1.5, 0.66),
        ("A#4", 1.5, 0.60), ("G#4", 1.5, 0.56), ("F#4", 2.0, 0.62),
    ]
    for rep in range(3):
        t_kora.seek(rep * 20.0)
        sc = [0.78, 0.94, 1.08][rep]
        for p, d, v in kora_s1:
            t_kora.add(p, d, min(0.92, v * sc))
    t_kora.seek(B_S5)
    for rep in range(2):
        t_kora.seek(B_S5 + rep * 24.0)
        for p, d, v in [
            ("F#4", 2.0, 0.80), ("A#4", 2.0, 0.82), ("C#5", 2.0, 0.86), ("C5", 2.0, 0.84),
            ("G#4", 2.0, 0.78), ("A#4", 2.0, 0.80), ("F#4", 4.0, 0.82),
            ("D#4", 2.0, 0.76), ("F#4", 2.0, 0.80), ("C#5", 2.0, 0.84), ("A#4", 2.0, 0.78),
        ]:
            t_kora.add(p, d, v)
    t_kora.seek(B_S6)
    for p, d, v in kora_s1:
        t_kora.add(p, d, v * 0.72)
    t_kora.add("F#4", 6.0, 0.44)

    # Malian kamale ngoni: syncopated plucks in S2 halftime bridge, S3 7/8 & S5 return
    ngoni_arp = ["F#4", "C#5", "C5", "A#4", "G#4", "C#5", "A#4", "F#4"]
    for bar in range(12):
        t_ngoni.seek(132.0 + bar * 4.0)
        for k in range(4):
            t_ngoni.add(ngoni_arp[(k + bar) % len(ngoni_arp)], 1.0, 0.68 if k % 2 == 0 else 0.52)
    for bar in range(32):
        t_ngoni.seek(B_S3 + bar * 3.5)
        for k in range(7):
            p = ["A4", "E5", "D#5", "C#5", "A4", "B4", "E4"][(k + bar) % 7]
            t_ngoni.add(p, 0.5, 0.68 if k in (0, 3, 5) else 0.48)
    for bar in range(12):
        t_ngoni.seek(B_S5 + bar * 4.0)
        for k in range(8):
            t_ngoni.add(ngoni_arp[(k + bar) % len(ngoni_arp)], 0.5, 0.72 if k % 2 == 0 else 0.54)

    # Ethiopian krar: warm S1 cadence, S3 7/8 chordal shimmer, hushed S4 valley, S6 coda
    t_krar.seek(40.0)
    t_krar.add("F#3,C#4,C5", 20.0, 0.58)
    for cyc in range(4):
        t_krar.seek(B_S3 + cyc * 28.0)
        for ch in ["A3,C#4,E4,D#5", "B3,D#4,F#4,C#5", "F#3,A3,C#4,E4", "E3,G#3,B3,D#4"]:
            t_krar.add(ch, 7.0, 0.66)
    t_krar.seek(B_S4)
    for ch in ["F#3,A#3,C#4,C5", "G#3,C4,D#4,A#4", "F#3,A#3,C#4,F#4"]:
        t_krar.add(ch, 10.0, 0.40)
    t_krar.seek(B_S6)
    for ch, d in [("F#3,A#3,C#4,C5", 10.0), ("D#3,G#3,C4,A#4", 10.0), ("F#3,A#3,C#4,F#4", 6.0)]:
        t_krar.add(ch, d, 0.44)

    # Malagasy bamboo valiha: crystalline stereo cascades in S3 7/8 & hushed S4 valley
    for cyc in range(4):
        t_valiha.seek(B_S3 + cyc * 28.0 + 3.5)
        t_valiha.add("A3,D#4,A4", 10.5, 0.62)
        t_valiha.seek(B_S3 + cyc * 28.0 + 17.5)
        t_valiha.add("F#3,C#4,G#4", 10.5, 0.60)
    t_valiha.seek(B_S4 + 5.0)
    t_valiha.add("F#3,C4,F#4", 12.5, 0.42)
    t_valiha.add("G#3,C#4,A#4", 12.5, 0.40)

    # Kenyan Luo nyatiti bass-lyre: acoustic low-register foundation in S1, S3 7/8, S4 & S6
    t_nyatiti.seek(20.0)
    for p in ["D#2", "C#2", "F#2", "G#2"]:
        t_nyatiti.add(p, 10.0, 0.72)
    t_nyatiti.seek(B_S3)
    for cyc in range(4):
        for p in ["A2", "B2", "F#2", "E2"]:
            t_nyatiti.add(p, 7.0, 0.76)
    t_nyatiti.seek(B_S4)
    for p in ["F#2", "G#2", "F#2"]:
        t_nyatiti.add(p, 10.0, 0.46)
    t_nyatiti.seek(B_S6)
    for p, d in [("F#2", 10.0), ("D#2", 10.0), ("F#2", 6.0)]:
        t_nyatiti.add(p, d, 0.48)

    # ------------------------------------------------------------------
    # 2. MIC (5 modes via patches/mic-*.yaml)
    # ------------------------------------------------------------------
    t_u47 = Lane()
    t_ribbon44 = Lane()
    t_c12 = Lane()
    t_sm57 = Lane()
    t_bullet = Lane()

    # Neumann U47 warm piano: S1 chamber pulse -> arps, hushed S4 valley, quiet S6 coda
    u47_notes = ["F#3", "C#4", "F#4", "A#4", "C5", "A#4", "F#4", "C#4", "G#3", "D#4"]
    for bar in range(12):
        t_u47.seek(bar * 5.0)
        if bar < 4:
            t_u47.add("F#3,C#4,A#4", 2.5, 0.44)
            t_u47.add("C#4,F#4,C5", 2.5, 0.38)
        else:
            for k in range(10):
                t_u47.add(u47_notes[(k + bar) % len(u47_notes)], 0.5, 0.58 if k % 5 == 0 else 0.42)
    for bar in range(6):
        t_u47.seek(B_S4 + bar * 5.0)
        t_u47.add("F#3,C#4,C5" if bar % 2 == 0 else "G#3,D#4,A#4", 5.0, 0.36)
    for bar in range(5):
        t_u47.seek(B_S6 + bar * 5.0)
        t_u47.add("F#3,A#3,C#4,F#4" if bar % 2 == 0 else "D#3,A#3,C#4,C5", 5.0, 0.40)

    # RCA 44-BX ribbon strings: silky warm pads in S1, halftime bridge, S5 & quiet S6
    for p, d, v in [("F#3,A#3,C#4", 15.0, 0.46), ("G#3,C4,D#4", 15.0, 0.54),
                    ("D#3,F#3,A#3", 15.0, 0.60), ("C#3,F#3,A#3", 15.0, 0.66)]:
        t_ribbon44.add(p, d, v)
    t_ribbon44.seek(132.0)
    for p in ["F#3,A#3,C#4", "G#3,C4,D#4", "D#3,F#3,A#3", "C#3,F#3,A#3"]:
        t_ribbon44.add(p, 12.0, 0.66)
    t_ribbon44.seek(B_S5)
    for p in ["F#3,A#3,C#4", "G#3,C4,D#4", "D#3,F#3,A#3", "C#3,F#3,A#3"]:
        t_ribbon44.add(p, 12.0, 0.76)
    t_ribbon44.seek(B_S6)
    t_ribbon44.add("F#3,A#3,C#4,C5", 15.0, 0.48)
    t_ribbon44.add("F#3,A#3,C#4,F#4", 11.0, 0.38)

    # AKG C12 concert harp: soaring shimmering melody in S1 second half & S5 climax
    c12_s1 = [
        ("C#5", 2.0, 0.64), ("C5", 1.5, 0.68), ("A#4", 1.5, 0.64),
        ("G#4", 2.0, 0.62), ("A#4", 1.5, 0.66), ("F#4", 1.5, 0.64),
        ("C#5", 2.0, 0.70), ("D#5", 1.5, 0.72), ("C5", 1.5, 0.68),
        ("A#4", 2.5, 0.66), ("F#4", 2.5, 0.62),
    ]
    t_c12.seek(20.0)
    for p, d, v in c12_s1:
        t_c12.add(p, d, v)
    t_c12.seek(40.0)
    for p, d, v in c12_s1:
        t_c12.add(p, d, v * 1.05)
    t_c12.seek(B_S5 + 8.0)
    for p, d, v in [
        ("F#5", 4.0, 0.78), ("C#5", 4.0, 0.80), ("C5", 4.0, 0.82), ("A#4", 4.0, 0.76),
        ("G#4", 4.0, 0.74), ("A#4", 4.0, 0.78), ("C#5", 4.0, 0.82), ("F#5", 4.0, 0.80),
    ]:
        t_c12.add(p, d, v)

    # Shure SM57 clavinet: punchy chord chops in S2 & S5
    sm57_ch = ["F#3,C#4,F#4", "G#3,D#4,G#4", "D#3,A#3,D#4", "C#3,G#3,C#4"]
    for bar in range(18):
        b0 = B_S2 + bar * 4.0
        ch = sm57_ch[(bar // 2) % len(sm57_ch)]
        t_sm57.seek(b0)
        t_sm57.add(ch, 1.5, 0.72)
        t_sm57.add(ch, 1.0, 0.58)
        t_sm57.add(ch, 1.5, 0.68)
    for bar in range(10):
        b0 = 180.0 + bar * 4.0
        ch = sm57_ch[(bar // 2) % len(sm57_ch)]
        t_sm57.seek(b0)
        t_sm57.add(ch, 1.5, 0.74)
        t_sm57.add(ch, 1.0, 0.60)
        t_sm57.add(ch, 1.5, 0.70)
    for bar in range(12):
        b0 = B_S5 + bar * 4.0
        ch = sm57_ch[(bar // 2) % len(sm57_ch)]
        t_sm57.seek(b0)
        t_sm57.add(ch, 1.5, 0.76)
        t_sm57.add(ch, 1.0, 0.62)
        t_sm57.add(ch, 1.5, 0.72)

    # Shure 520 Green Bullet blues harmonica: gritty halftime bridge solo (132..180b)
    t_bullet.seek(132.0)
    for p, d, v in [
        ("F#4", 3.0, 0.74), ("A#4", 1.0, 0.70), ("C#5", 2.0, 0.78), ("C5", 2.0, 0.76),
        ("A#4", 2.0, 0.72), ("G#4", 2.0, 0.70), ("F#4", 4.0, 0.74),
    ] * 3:
        t_bullet.add(p, d, v)

    # ------------------------------------------------------------------
    # 3. ELECTRA (5 inline modes) + CHAMBER (5 inline spaces)
    # ------------------------------------------------------------------
    t_rhodesbass = Lane()
    t_rmi = Lane()
    t_claviset = Lane()
    t_hohnert = Lane()
    t_cp30 = Lane()

    # 1965 Fender Rhodes Piano Bass driving S2, S3 7/8 & S5
    rb_roots = ["F#1", "F#1", "G#1", "D#1", "C#1", "C#1", "F#1", "G#1"]
    for bar in range(40):
        b0 = B_S2 + bar * 4.0
        r = rb_roots[bar % len(rb_roots)]
        t_rhodesbass.seek(b0)
        if 132.0 <= b0 < 180.0:
            t_rhodesbass.add(r, 2.0, 0.76)
            t_rhodesbass.add(r, 2.0, 0.70)
        else:
            t_rhodesbass.add(r, 1.5, 0.88)
            t_rhodesbass.add(r, 1.0, 0.80)
            t_rhodesbass.add(r, 1.5, 0.86)
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        r = ["A1", "B1", "F#1", "E1"][(bar // 4) % 4]
        t_rhodesbass.seek(b0)
        t_rhodesbass.add(r, 1.5, 0.86)
        t_rhodesbass.add(r, 2.0, 0.82)
    for bar in range(12):
        b0 = B_S5 + bar * 4.0
        r = rb_roots[bar % len(rb_roots)]
        t_rhodesbass.seek(b0)
        t_rhodesbass.add(r, 1.5, 0.90)
        t_rhodesbass.add(r, 1.0, 0.82)
        t_rhodesbass.add(r, 1.5, 0.88)

    # 1967 RMI 368x Electra-Piano syncopated stabs in S2 & S5 (with Gold Star chamber)
    rmi_ch = ["F#3,A#3,C#4", "G#3,C4,D#4", "D#3,F#3,A#3", "C#3,F3,G#3"]
    for bar in range(40):
        b0 = B_S2 + bar * 4.0
        r = rmi_ch[(bar // 2) % 4]
        t_rmi.seek(b0)
        if 132.0 <= b0 < 180.0:
            t_rmi.add(r, 2.0, 0.68)
        else:
            t_rmi.add(r, 0.75, 0.76)
            t_rmi.seek(b0 + 1.5)
            t_rmi.add(r, 0.5, 0.70)
            t_rmi.seek(b0 + 2.75)
            t_rmi.add(r, 0.75, 0.74)
    for bar in range(12):
        b0 = B_S5 + bar * 4.0
        r = rmi_ch[(bar // 2) % 4]
        t_rmi.seek(b0)
        t_rmi.add(r, 0.75, 0.80)
        t_rmi.seek(b0 + 1.5)
        t_rmi.add(r, 0.5, 0.74)
        t_rmi.seek(b0 + 2.75)
        t_rmi.add(r, 0.75, 0.78)

    # 1964 Weltmeister Claviset electro-harpsichord lead in S3 7/8 & S5 (with EMT 250)
    clv_s3 = [
        ("A4", 1.5, 0.78), ("C#5", 1.0, 0.82), ("E5", 1.0, 0.84),
        ("D#5", 1.5, 0.86), ("C#5", 1.0, 0.80), ("B4", 1.0, 0.78),
        ("A4", 1.5, 0.80), ("F#4", 1.0, 0.76), ("G#4", 1.0, 0.78),
        ("A4", 2.0, 0.82), ("E4", 1.5, 0.74),
    ]
    for rep in range(4):
        t_claviset.seek(B_S3 + rep * 14.0)
        for p, d, v in clv_s3:
            t_claviset.add(p, d, v)
    t_claviset.seek(B_S5 + 16.0)
    for p, d, v in [
        ("F#4", 1.5, 0.80), ("A#4", 1.5, 0.82), ("C#5", 1.0, 0.86),
        ("C5", 2.0, 0.84), ("A#4", 1.0, 0.80), ("G#4", 1.0, 0.78),
        ("F#4", 2.0, 0.80), ("C#5", 2.0, 0.84), ("F#5", 4.0, 0.86),
    ]:
        t_claviset.add(p, d, v)

    # 1974 Hohner Electra-Piano T warm steel-reed chords & melody in S2, S3 7/8 & S5 (with Lex480)
    for bar in range(18):
        if bar % 4 == 0:
            t_hohnert.seek(B_S2 + bar * 4.0)
            t_hohnert.add("F#3,C#4" if (bar // 4) % 2 == 0 else "D#3,A#3", 12.0, 0.62)
    for rep in range(4):
        t_hohnert.seek(B_S3 + 56.0 + rep * 14.0)
        for p, d, v in [
            ("E5", 2.0, 0.74), ("D#5", 1.5, 0.78), ("C#5", 1.5, 0.76), ("B4", 2.0, 0.72),
            ("A4", 1.5, 0.74), ("B4", 1.0, 0.76), ("C#5", 1.0, 0.78),
            ("D#5", 2.0, 0.80), ("C#5", 1.5, 0.74),
        ]:
            t_hohnert.add(p, d, v)
    t_hohnert.seek(B_S5)
    for ch in ["F#3,C#4,A#4", "G#3,D#4,C5", "D#3,A#3,F#4", "C#3,G#3,F4"]:
        t_hohnert.add(ch, 12.0, 0.68)

    # 1976 Yamaha CP-30 touch-sensitive dual-channel optical-tremolo runs in S2 & S5 (Musikverein)
    cp_notes = ["F#3", "C#4", "A#3", "G#3", "D#4", "C4", "F#3", "C#4"]
    for bar in range(18):
        b0 = B_S2 + bar * 4.0
        t_cp30.seek(b0)
        for k in range(8):
            t_cp30.add(cp_notes[(k + bar) % len(cp_notes)], 0.5, 0.74 if k % 2 == 0 else 0.54)
    for bar in range(10):
        b0 = 180.0 + bar * 4.0
        t_cp30.seek(b0)
        for k in range(8):
            t_cp30.add(cp_notes[(k + bar) % len(cp_notes)], 0.5, 0.76 if k % 2 == 0 else 0.56)
    for bar in range(12):
        b0 = B_S5 + bar * 4.0
        t_cp30.seek(b0)
        for k in range(8):
            t_cp30.add(cp_notes[(k + bar) % len(cp_notes)], 0.5, 0.78 if k % 2 == 0 else 0.58)

    # ------------------------------------------------------------------
    # 4. DRUMS (paired with live z95 mic SM57 + Capitol & Gold Star chambers)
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

    # Halftime bridge (132..180b): Gold Star Wall-of-Sound cement chamber breakbeat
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
            "title": "African Griot Harps, Vintage Studio Mics, Electra Stage Pianos & Acoustic Echo Chambers",
            "artist": "chirpers",
            "album": "Demo Tape",
            "track": 3,
        },
        "about": (
            "Demo Tape t3 v10 (z95 pin eaede739): showcases all four newly live z95 engines and "
            "all 20 modes (griot x5, mic x5, electra x5, chamber x5) in F# Lydian Canopy with "
            "2:4:3 metric modulation (5/4 -> 4/4 DnB & Gold Star/Bullet halftime bridge -> 7/8 A "
            "Lydian -> hushed Valiha/Ribbon44 valley -> 4/4 return & 5/4 Kora/Musikverein coda)."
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
            # --- GRIOT (5 new chirper-zero patches) ---
            {
                "name": "griot-kora",
                "gain": "-4.6dB",
                "pan": -0.16,
                "auto": {
                    "buzz": {"points": pts_list([(0, 0.22), (30, 0.52), (60, 0.34), (380, 0.58), (440, 0.20)])},
                    "tone": {"points": pts_list([(0, 0.52), (45, 0.78), (380, 0.82), (440, 0.48)])},
                },
                "patch": {
                    "extends": "griot-kora",
                    "synth": {
                        "layers": [{
                            "type": "griot",
                            "griot": {
                                "kind": "kora",
                                "buzz": {"value": 0.30, "mod": [{"src": "auto.buzz", "amount": 0.40}]},
                                "tone": {"value": 0.66, "mod": [{"src": "auto.tone", "amount": 0.34}]},
                                "knock": 0.36,
                                "decay": 0.72,
                                "body": 0.70,
                                "spread": 0.78,
                            },
                        }],
                        "amp": "2ms 0 0.88 520ms",
                    },
                },
                "score": t_kora.finish(),
            },
            {
                "name": "griot-ngoni",
                "gain": "-5.4dB",
                "pan": -0.32,
                "patch": {"extends": "griot-ngoni"},
                "score": t_ngoni.finish(),
            },
            {
                "name": "griot-krar",
                "gain": "-5.2dB",
                "pan": 0.14,
                "patch": {"extends": "griot-krar"},
                "score": t_krar.finish(),
            },
            {
                "name": "griot-valiha",
                "gain": "-5.2dB",
                "pan": 0.28,
                "patch": {"extends": "griot-valiha"},
                "score": t_valiha.finish(),
            },
            {
                "name": "griot-nyatiti",
                "gain": "-3.6dB",
                "pan": -0.06,
                "patch": {"extends": "griot-nyatiti"},
                "score": t_nyatiti.finish(),
            },
            # --- MIC (5 new chirper-zero patches) ---
            {
                "name": "mic-u47",
                "gain": "-5.6dB",
                "pan": 0.20,
                "patch": {"extends": "mic-u47"},
                "score": t_u47.finish(),
            },
            {
                "name": "mic-ribbon44",
                "gain": "-5.2dB",
                "pan": -0.22,
                "patch": {"extends": "mic-ribbon44"},
                "score": t_ribbon44.finish(),
            },
            {
                "name": "mic-c12",
                "gain": "-5.0dB",
                "pan": 0.26,
                "patch": {"extends": "mic-c12"},
                "score": t_c12.finish(),
            },
            {
                "name": "mic-sm57",
                "gain": "-5.8dB",
                "pan": -0.34,
                "patch": {"extends": "mic-sm57"},
                "score": t_sm57.finish(),
            },
            {
                "name": "mic-bullet",
                "gain": "-5.2dB",
                "pan": 0.16,
                "patch": {"extends": "mic-bullet"},
                "score": t_bullet.finish(),
            },
            # --- ELECTRA (5 inline modes) + CHAMBER (5 inline spaces) ---
            {
                "name": "electra-rhodesbass",
                "gain": "-2.6dB",
                "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{"type": "electra", "electra": {
                            "kind": "rhodesbass", "decay": 0.62, "mech": 0.34, "spread": 0.32,
                            "bark": 0.56, "tone": 0.52, "trem": 0.08,
                        }}],
                        "filters": [{"kind": "lp", "cutoff": "950Hz", "q": 0.8}],
                        "amp": "4ms 0 0.92 240ms",
                    },
                    "fx": ["chamber kind=capitol decay=0.28 damp=0.58 spin=0.18 predelay=0.06 spread=0.45 mix=0.12"],
                },
                "score": t_rhodesbass.finish(),
            },
            {
                "name": "electra-rmi",
                "gain": "-5.8dB",
                "pan": -0.26,
                "auto": {
                    "bark": {"points": pts_list([(60, 0.26), (120, 0.72), (160, 0.42), (380, 0.82), (410, 0.35)])},
                },
                "patch": {
                    "synth": {
                        "layers": [{"type": "electra", "electra": {
                            "kind": "rmi", "decay": 0.56, "mech": 0.42, "spread": 0.74,
                            "bark": {"value": 0.46, "mod": [{"src": "auto.bark", "amount": 0.44}]},
                            "tone": 0.72, "trem": 0.24,
                        }}],
                        "amp": "3ms 0 0.88 320ms",
                    },
                    "fx": ["chamber kind=goldstar decay=0.44 damp=0.42 spin=0.28 predelay=0.10 spread=0.72 mix=0.24"],
                },
                "score": t_rmi.finish(),
            },
            {
                "name": "electra-claviset",
                "gain": "-5.4dB",
                "pan": 0.24,
                "patch": {
                    "synth": {
                        "layers": [{"type": "electra", "electra": {
                            "kind": "claviset", "decay": 0.54, "mech": 0.46, "spread": 0.68,
                            "bark": 0.54, "tone": 0.78, "trem": 0.18,
                        }}],
                        "amp": "2ms 0 0.86 300ms",
                    },
                    "fx": ["chamber kind=emt250 decay=0.48 damp=0.38 spin=0.34 predelay=0.12 spread=0.76 mix=0.26"],
                },
                "score": t_claviset.finish(),
            },
            {
                "name": "electra-hohnert",
                "gain": "-5.8dB",
                "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{"type": "electra", "electra": {
                            "kind": "hohnert", "decay": 0.74, "mech": 0.28, "spread": 0.80,
                            "bark": 0.40, "tone": 0.64, "trem": 0.26,
                        }}],
                        "amp": "8ms 0 0.86 480ms",
                    },
                    "fx": ["chamber kind=lex480 decay=0.56 damp=0.40 spin=0.44 predelay=0.14 spread=0.82 mix=0.28"],
                },
                "score": t_hohnert.finish(),
            },
            {
                "name": "electra-cp30",
                "gain": "-5.4dB",
                "pan": 0.34,
                "auto": {
                    "trem": {"points": pts_list([(60, 0.22), (120, 0.64), (200, 0.38), (390, 0.72), (410, 0.26)])},
                },
                "patch": {
                    "synth": {
                        "layers": [{"type": "electra", "electra": {
                            "kind": "cp30", "decay": 0.64, "mech": 0.32, "spread": 0.78,
                            "bark": 0.42, "tone": 0.74,
                            "trem": {"value": 0.36, "mod": [{"src": "auto.trem", "amount": 0.42}]},
                        }}],
                        "amp": "2ms 0 0.88 320ms",
                    },
                    "fx": ["chamber kind=musikverein decay=0.54 damp=0.38 spin=0.36 predelay=0.14 spread=0.82 mix=0.24"],
                },
                "score": t_cp30.finish(),
            },
            # --- DRUMS (with SM57 mic & Capitol/Gold Star chambers) ---
            {
                "name": "kick-capitol",
                "gain": "-1.0dB",
                "pan": 0.0,
                "patch": {"extends": "snare-ludwig-kick"},
                "score": t_kick.finish(),
            },
            {
                "name": "snare-sm57",
                "gain": "-3.2dB",
                "pan": 0.0,
                "patch": {
                    "extends": "snare-ludwig",
                    "fx": [
                        "mic kind=sm57 proximity=0.45 axis=0.88 tube=0.36 hpf=0.20 spread=0.30 mix=0.65",
                        "chamber kind=capitol decay=0.34 damp=0.48 spin=0.20 predelay=0.06 spread=0.58 mix=0.16",
                    ],
                },
                "score": t_snare.finish(),
            },
            {
                "name": "bridge-goldstar",
                "gain": "-2.6dB",
                "pan": 0.0,
                "patch": {
                    "extends": "snare-ludwig",
                    "fx": ["chamber kind=goldstar decay=0.46 damp=0.44 spin=0.28 predelay=0.08 spread=0.72 mix=0.26"],
                },
                "score": t_bridge_kit.finish(),
            },
            {
                "name": "hat-air",
                "gain": "-13.6dB",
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
                "gain gain=1.0dB",
                "filter kind=hp cutoff=55Hz",
                "filter kind=lowshelf cutoff=130Hz gain=-5.5dB",
                "filter kind=highshelf cutoff=2200Hz gain=5.8dB",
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
