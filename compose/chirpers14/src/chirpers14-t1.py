#!/usr/bin/env python3
"""Generate chirpers14-t1 v17 'D-Dorian Atlas Rondo — Orchestral Woodwinds, Whammy Pitch-Glide, Analog VCFs & Hybrid Synths' (z98 pin 9701899b).

Showcases ALL TEN newly live z98 modes (inline orchwinds x5: flutes, clarinets, doublereed,
quintet, blockflute; inline whammy x5: digitech, divebomb, arppitch, glissup, jazzmaster)
woven into t1's 7 contrasting D-Dorian 'Atlas' rondo movements (464 beats, ~273 s, songfmt-clean JSON)
alongside t1's Moog/MS-20/SEM/Polivoks/Steiner VCFs, DW-8000/ESQ-1/K3/Microwave/Evolver hybrids,
psychoacoustics, and fixed reverse multitap halo:

  M1 (0..32b,    88 bpm 4/4): Hushed Silver Flute Choir, Jazzmaster-Whammy K3 Glass & SEM Dawn
  M2 (32..96b,   96 bpm 4/4): Moog 24 dB Ladder, Clarinet Quartet Counterpoint & DigiTech Whammy Swells
  M3 (96..160b, 112 bpm 4/4): Double-Reed Choir, MS-20 / Polivoks Snarl, ESQ-1 & Whammy Divebombs
  M4 (160..232b, 96 bpm 4/4): Woodwind Quintet, Eventide Arppitch Halo, Microwave PPG & Fixed Reverse
  M5 (232..280b,122 bpm 3/4): Renaissance Blockflute Consort, Glissup Scoop & Steiner 3/4 Waltz
  M6 (280..336b, 96 bpm 4/4): Whisper-Hushed Flutes/Clarinets, Shepard-Risset Spiral & SEM Valley
  M7 (336..464b, 96->88):     Faithful M2 Return (336..384), Grand All-z98 Woodwind+Whammy Climax
                              (384..432), and Hushed Flute/Blockflute/Jazzmaster Coda (432..464)
"""

from __future__ import annotations

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else (ROOT / "songs" / "chirpers14-t1.yaml")

# Exact arithmetic form (beats)
B_M1 = 0
B_M2 = 32
B_M3 = 96
B_M4 = 160
B_M5 = 232
B_M6 = 280
B_M7_RET = 336
B_M7_CLX = 384
B_M7_CODA = 432
B_END = 464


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
    # 1. NEW z98 ORCHWINDS (ALL 5 ENSEMBLES: flutes, clarinets, doublereed, quintet, blockflute)
    # ------------------------------------------------------------------
    t_flutes = Lane()
    t_clarinets = Lane()
    t_doublereed = Lane()
    t_quintet = Lane()
    t_blockflute = Lane()

    # M1 Dawn: Impressionist silver flute choir floating over D-Dorian
    flute_m1 = [
        ("A4,D5", 4.0, 0.44), ("G4,C5", 4.0, 0.42),
        ("F4,A4", 4.0, 0.46), ("E4,B4", 4.0, 0.40),
        ("D5,F5", 4.0, 0.48), ("C5,E5", 4.0, 0.44),
        ("B4,D5", 4.0, 0.42), ("A4,E5", 4.0, 0.38),
    ]
    for p, d, v in flute_m1:
        t_flutes.add(p, d, v)
    # M6 Whisper Valley: hushed silver flute breaths
    t_flutes.seek(B_M6 + 4.0)
    for p, d, v in [
        ("A4,E5", 10.0, 0.30), ("G4,D5", 10.0, 0.28),
        ("F4,C5", 10.0, 0.30), ("E4,B4", 12.0, 0.26),
    ]:
        t_flutes.add(p, d, v)
    # M7 Climax soaring octave flutes & M7 Coda fading dawn reprise
    t_flutes.seek(B_M7_CLX)
    for rep in range(3):
        t_flutes.seek(B_M7_CLX + rep * 16.0)
        for p, d, v in [
            ("D5,A5", 3.0, 0.78), ("F5,A5", 1.0, 0.74), ("E5,G5", 4.0, 0.76),
            ("C5,G5", 3.0, 0.74), ("D5,A5", 1.0, 0.78), ("B4,F5", 4.0, 0.76),
        ]:
            t_flutes.add(p, d, v)
    t_flutes.seek(B_M7_CODA)
    for p, d, v in [
        ("A4,D5", 5.0, 0.36), ("G4,C5", 5.0, 0.32),
        ("F4,A4", 5.0, 0.28), ("D4,A4", 5.0, 0.22),
    ]:
        t_flutes.add(p, d, v)

    # M2 Groove & M7 Return: 4-voice chalumeau/clarion clarinet quartet velvet counterpoint
    clar_m2 = [
        ("D3,F3,A3", 2.0, 0.64), ("C3,E3,G3", 2.0, 0.58),
        ("B2,D3,F3", 2.0, 0.62), ("A2,C3,E3", 2.0, 0.56),
    ]
    for rep in range(8):
        t_clarinets.seek(B_M2 + rep * 8.0)
        for p, d, v in clar_m2:
            t_clarinets.add(p, d, v)
    # M6 Whisper Valley: low chalumeau clarinet cushion
    t_clarinets.seek(B_M6 + 8.0)
    for p, d, v in [("D3,A3", 12.0, 0.26), ("C3,G3", 12.0, 0.24), ("A2,E3", 14.0, 0.22)]:
        t_clarinets.add(p, d, v)
    for rep in range(6):
        t_clarinets.seek(B_M7_RET + rep * 8.0)
        for p, d, v in clar_m2:
            t_clarinets.add(p, d, v * 1.04)

    # M3 Climax-A & M7 Grand Climax: pastoral/biting double-reed choir (oboe, English horn, bassoon)
    dr_phrase = [
        ("A3,D4,F4", 1.5, 0.76), ("G3,C4,E4", 1.0, 0.72), ("A3,D4,A4", 1.5, 0.82),
        ("G3,B3,G4", 2.0, 0.74), ("F3,A3,F4", 2.0, 0.76),
        ("E3,G3,E4", 1.5, 0.74), ("F3,A3,F4", 1.0, 0.78), ("G3,C4,G4", 1.5, 0.80),
        ("A3,D4,A4", 4.0, 0.84),
    ]
    for rep in range(4):
        t_doublereed.seek(B_M3 + rep * 16.0)
        for p, d, v in dr_phrase:
            t_doublereed.add(p, d, v)
    for rep in range(3):
        t_doublereed.seek(B_M7_CLX + rep * 16.0)
        for p, d, v in dr_phrase:
            t_doublereed.add(p, d, min(0.90, v * 1.06))

    # M4 Microwave Dialogue & M7 Return: 5-piece chamber woodwind quintet
    q_phrase = [
        ("D3,A3,D4,F4", 3.0, 0.66), ("C3,G3,C4,E4", 3.0, 0.62),
        ("B2,F3,B3,D4", 3.0, 0.64), ("A2,E3,A3,C4", 3.0, 0.60),
        ("G2,D3,G3,B3", 3.0, 0.64), ("A2,E3,A3,C4", 3.0, 0.66),
    ]
    for rep in range(4):
        t_quintet.seek(B_M4 + rep * 18.0)
        for p, d, v in q_phrase:
            t_quintet.add(p, d, v)
    for rep in range(2):
        t_quintet.seek(B_M7_RET + 8.0 + rep * 18.0)
        for p, d, v in q_phrase:
            t_quintet.add(p, d, v * 1.04)

    # M5 3/4 Waltz & M7 Coda: Renaissance wooden blockflute recorder consort in nimble 3/4 hemiola
    bf_34 = [
        ("D4,A4", 1.0, 0.70), ("E4,B4", 0.5, 0.60), ("F4,C5", 1.5, 0.74),
        ("G4,D5", 1.0, 0.72), ("F4,C5", 0.5, 0.62), ("E4,A4", 1.5, 0.68),
        ("D4,F4", 1.5, 0.66), ("C4,G4", 1.5, 0.64),
        ("D4,A4", 3.0, 0.74),
    ]
    for rep in range(4):
        t_blockflute.seek(B_M5 + rep * 12.0)
        for p, d, v in bf_34:
            t_blockflute.add(p, d, v)
    t_blockflute.seek(B_M7_CLX + 16.0)
    for rep in range(2):
        t_blockflute.seek(B_M7_CLX + 16.0 + rep * 16.0)
        for p, d, v in [("D4,A4", 2.0, 0.72), ("F4,C5", 2.0, 0.74), ("E4,B4", 2.0, 0.70), ("D4,A4", 2.0, 0.72)] * 2:
            t_blockflute.add(p, d, v)
    t_blockflute.seek(B_M7_CODA + 2.0)
    for p, d, v in [("D4,F4", 5.0, 0.32), ("C4,E4", 5.0, 0.28), ("D4,A4", 6.0, 0.22)]:
        t_blockflute.add(p, d, v)

    # ------------------------------------------------------------------
    # 2. NEW z98 WHAMMY SHOWCASE LANES (ALL 5 MODES: digitech, divebomb, arppitch, glissup, jazzmaster)
    # ------------------------------------------------------------------
    t_wh_digitech = Lane()
    t_wh_divebomb = Lane()
    t_wh_arppitch = Lane()
    t_wh_glissup = Lane()

    # DigiTech WH-1 treadle octave-glide synth lead accents: M2, M7 Return & Climax
    for b0 in [36.0, 52.0, 68.0, 84.0, 340.0, 356.0, 372.0, 392.0, 408.0, 424.0]:
        t_wh_digitech.seek(b0)
        t_wh_digitech.add("D4", 1.5, 0.76)
        t_wh_digitech.add("A4", 2.5, 0.82)

    # Transient-triggered Whammy Divebomb punctuation riffs: M3 & M7 Climax
    for b0, note in [
        (108.0, "D3"), (124.0, "C3"), (140.0, "G2"), (156.0, "A2"),
        (396.0, "D3"), (412.0, "C3"), (428.0, "D3"),
    ]:
        t_wh_divebomb.seek(b0)
        t_wh_divebomb.add(note, 3.0, 0.84)

    # Eventide/PS-3 Arppitch rhythmic stepped stereo pitch arpeggiator: M4 & M7 Climax
    for b0, ch in [
        (162.0, "D4,A4"), (174.0, "C4,G4"), (186.0, "F4,C5"), (198.0, "G4,D5"),
        (210.0, "A4,E5"), (222.0, "D4,A4"),
        (386.0, "D4,A4"), (402.0, "C4,G4"), (418.0, "F4,C5"),
    ]:
        t_wh_arppitch.seek(b0)
        t_wh_arppitch.add(ch, 5.0, 0.72)

    # Shoegaze / Pedal-Steel Glissup upward pitch-scoop singing lines: M5 3/4 Waltz & M7 Climax
    for b0, note in [
        (232.0, "A4"), (238.0, "G4"), (244.0, "F4"), (250.0, "E4"),
        (256.0, "D4"), (262.0, "F4"), (268.0, "A4"), (274.0, "D5"),
        (388.0, "A4"), (404.0, "B4"), (420.0, "D5"),
    ]:
        t_wh_glissup.seek(b0)
        t_wh_glissup.add(note, 4.0, 0.72)

    # ------------------------------------------------------------------
    # 3. VCF (5 modes via patches/vcf-*.yaml)
    # ------------------------------------------------------------------
    t_moog = Lane()
    t_korg35 = Lane()
    t_sem = Lane()
    t_polivoks = Lane()
    t_steiner = Lane()

    # SEM morphing silk pad: M1 dawn, M4, whisper-hushed M6 valley, M7 coda (tapers clean before 464)
    for ch in ["D3,F3,A3,C4", "C3,E3,G3,B3", "G2,B2,D3,F3", "A2,C3,E3,G3"]:
        t_sem.add(ch, 8.0, 0.36)
    t_sem.seek(B_M4)
    for ch in ["D3,F3,A3,E4", "B2,D3,F3,A3", "C3,E3,G3,D4", "A2,C3,E3,B3"] * 2:
        t_sem.add(ch, 9.0, 0.46)
    t_sem.seek(B_M6)
    for ch in ["D3,A3,C4,E4", "C3,G3,B3,D4", "G2,D3,F3,A3", "A2,E3,G3,C4"]:
        t_sem.add(ch, 14.0, 0.25)
    t_sem.seek(B_M7_CODA)
    for ch, dur, vel in [
        ("D3,F3,A3,C4", 6.0, 0.34),
        ("C3,E3,G3,B3", 6.0, 0.30),
        ("G2,B2,D3,F3", 4.0, 0.26),
        ("D3,F3,A3,D4", 4.0, 0.22),
    ]:
        t_sem.add(ch, dur, vel)

    # Moog 24 dB ladder + MaxxBass groove: M2, M4, M7 return & climax
    moog_roots = ["D1", "D1", "C1", "G1", "A1", "A1", "F1", "G1"]

    def add_moog_groove(start_b: float, n_bars: int, vel: float = 0.84) -> None:
        for bar in range(n_bars):
            b0 = start_b + bar * 4.0
            r = moog_roots[bar % len(moog_roots)]
            t_moog.seek(b0)
            t_moog.add(r, 1.5, vel)
            t_moog.add(r, 1.0, vel * 0.86)
            t_moog.add(r, 1.5, vel * 0.94)

    add_moog_groove(B_M2, 16, 0.84)
    add_moog_groove(B_M4, 18, 0.76)
    add_moog_groove(B_M7_RET, 12, 0.84)
    add_moog_groove(B_M7_CLX, 12, 0.88)

    # Korg MS-20 screaming HP+LP lead: M3 Atlas theme & M7 climax
    atlas_lead = [
        ("D4", 1.5, 0.78), ("F4", 1.0, 0.80), ("A4", 1.5, 0.84),
        ("G4", 1.0, 0.76), ("F4", 1.0, 0.74), ("E4", 2.0, 0.80),
        ("C4", 1.5, 0.74), ("D4", 1.0, 0.78), ("A4", 1.5, 0.84),
        ("B4", 1.0, 0.82), ("A4", 1.0, 0.78), ("G4", 2.0, 0.76),
    ]
    for rep in range(4):
        t_korg35.seek(B_M3 + rep * 16.0)
        for p, d, v in atlas_lead:
            t_korg35.add(p, d, v)
    for rep in range(3):
        t_korg35.seek(B_M7_CLX + rep * 16.0)
        for p, d, v in atlas_lead:
            t_korg35.add(p, d, min(0.88, v * 1.04))

    # Soviet Polivoks snarling bass/riff: M3 & M7 climax
    poli_notes = ["D2", "D2", "F2", "D2", "C2", "A1", "C2", "G1"]
    for bar in range(16):
        t_polivoks.seek(B_M3 + bar * 4.0)
        for k in range(8):
            t_polivoks.add(poli_notes[(k + bar) % len(poli_notes)], 0.5, 0.80 if k % 2 == 0 else 0.58)
    for bar in range(12):
        t_polivoks.seek(B_M7_CLX + bar * 4.0)
        for k in range(8):
            t_polivoks.add(poli_notes[(k + bar) % len(poli_notes)], 0.5, 0.82 if k % 2 == 0 else 0.60)

    # Nyle Steiner Synthacon brass/lead: M5 3/4 waltz & M7 return counter
    steiner_34 = [
        ("D4", 1.5, 0.74), ("E4", 0.5, 0.70), ("F4", 1.0, 0.78),
        ("A4", 1.5, 0.82), ("G4", 0.5, 0.76), ("F4", 1.0, 0.74),
        ("E4", 1.5, 0.76), ("C4", 1.5, 0.70),
        ("D4", 3.0, 0.78),
    ]
    for rep in range(4):
        t_steiner.seek(B_M5 + rep * 12.0)
        for p, d, v in steiner_34:
            t_steiner.add(p, d, v)
    for rep in range(2):
        t_steiner.seek(B_M7_RET + 16.0 + rep * 16.0)
        for p, d, v in atlas_lead:
            t_steiner.add(p, d, v * 0.84)

    # ------------------------------------------------------------------
    # 4. DWSYNTH (5 inline hybrid modes) + JAZZMASTER WHAMMY ON K3 GLASS BELLS
    # ------------------------------------------------------------------
    t_dw8000 = Lane()
    t_esq1 = Lane()
    t_k3 = Lane()
    t_microwave = Lane()
    t_evolver = Lane()

    dw_ch = ["D3,F3,A3,C4", "C3,E3,G3,B3", "G3,B3,D4,F4", "A3,C4,E4,G4"]
    for bar in range(16):
        b0 = B_M2 + bar * 4.0
        ch = dw_ch[(bar // 2) % 4]
        t_dw8000.seek(b0)
        t_dw8000.add(ch, 1.5, 0.72)
        t_dw8000.add(ch, 1.0, 0.60)
        t_dw8000.add(ch, 1.5, 0.68)
    for bar in range(16):
        b0 = B_M5 + bar * 3.0
        ch = dw_ch[bar % 4]
        t_dw8000.seek(b0)
        t_dw8000.add(ch, 1.0, 0.68)
        t_dw8000.add(ch, 1.0, 0.52)
        t_dw8000.add(ch, 1.0, 0.58)
    for bar in range(12):
        b0 = B_M7_RET + bar * 4.0
        ch = dw_ch[(bar // 2) % 4]
        t_dw8000.seek(b0)
        t_dw8000.add(ch, 1.5, 0.74)
        t_dw8000.add(ch, 1.0, 0.62)
        t_dw8000.add(ch, 1.5, 0.70)

    for bar in range(16):
        b0 = B_M3 + bar * 4.0
        ch = dw_ch[(bar // 2) % 4]
        t_esq1.seek(b0 + 0.5)
        t_esq1.add(ch, 0.75, 0.74)
        t_esq1.seek(b0 + 2.0)
        t_esq1.add(ch, 0.75, 0.68)
        t_esq1.seek(b0 + 3.25)
        t_esq1.add(ch, 0.5, 0.70)
    for bar in range(12):
        b0 = B_M7_CLX + bar * 4.0
        ch = dw_ch[(bar // 2) % 4]
        t_esq1.seek(b0 + 0.5)
        t_esq1.add(ch, 0.75, 0.76)
        t_esq1.seek(b0 + 2.0)
        t_esq1.add(ch, 0.75, 0.70)
        t_esq1.seek(b0 + 3.25)
        t_esq1.add(ch, 0.5, 0.74)

    # Kawai K3 glassy SSM2044 bells + Jazzmaster Whammy shimmer (tapers cleanly before beat 458)
    k3_arp = ["D5", "A4", "F4", "C5", "E5", "A4", "G4", "D5"]
    for bar in range(8):
        t_k3.seek(bar * 4.0)
        for k in range(4):
            t_k3.add(k3_arp[(k + bar) % len(k3_arp)], 1.0, 0.42 if k % 2 == 0 else 0.30)
    for bar in range(16):
        t_k3.seek(B_M5 + bar * 3.0)
        for k in range(6):
            t_k3.add(k3_arp[(k + bar) % len(k3_arp)], 0.5, 0.58 if k % 3 == 0 else 0.40)
    for bar in range(14):
        t_k3.seek(B_M6 + bar * 4.0)
        t_k3.add(k3_arp[bar % len(k3_arp)], 2.0, 0.28)
        t_k3.add(k3_arp[(bar + 3) % len(k3_arp)], 2.0, 0.22)
    for bar in range(5):
        t_k3.seek(B_M7_CODA + bar * 4.0)
        for k in range(4):
            t_k3.add(k3_arp[(k + bar) % len(k3_arp)], 1.0, 0.32 if k % 2 == 0 else 0.24)

    t_microwave.seek(B_M4)
    for ch in ["D3,A3,C4,F4", "C3,G3,B3,E4", "G3,D4,F4,B4", "A3,E4,G4,C5"] * 3:
        t_microwave.add(ch, 6.0, 0.66)
    t_microwave.seek(B_M7_CLX)
    for ch in ["D3,A3,C4,F4", "C3,G3,B3,E4", "G3,D4,F4,B4", "A3,E4,G4,C5"]:
        t_microwave.add(ch, 12.0, 0.70)

    evo_m4 = [
        ("A4", 1.5, 0.74), ("G4", 1.0, 0.72), ("F4", 1.5, 0.76), ("E4", 2.0, 0.70),
        ("D4", 1.5, 0.72), ("F4", 1.0, 0.76), ("A4", 1.5, 0.80), ("C5", 2.0, 0.78),
        ("B4", 1.5, 0.74), ("A4", 1.0, 0.72), ("G4", 1.5, 0.70), ("D4", 2.0, 0.72),
    ]
    for rep in range(4):
        t_evolver.seek(B_M4 + rep * 18.0)
        for p, d, v in evo_m4:
            t_evolver.add(p, d, v)

    # ------------------------------------------------------------------
    # 5. PSYCHO SHEPARD SPIRAL + FIXED MULTITAP REVERSE HALO
    # ------------------------------------------------------------------
    t_shepard = Lane()
    t_rev_halo = Lane()

    t_shepard.seek(B_M6 + 4.0)
    for ch in ["D3,A3,D4", "C3,G3,C4", "A2,E3,A3"]:
        t_shepard.add(ch, 16.0, 0.28)
    t_shepard.seek(B_M7_CLX)
    t_shepard.add("D3,A3,D4,F4", 24.0, 0.50)
    t_shepard.add("C3,G3,C4,E4", 24.0, 0.52)

    for b0, ch, v in [
        (164.0, "D4,A4,C5", 0.54),
        (182.0, "C4,G4,B4", 0.52),
        (200.0, "G4,D5,F5", 0.54),
        (218.0, "A4,E5,G5", 0.50),
        (288.0, "D4,A4,E5", 0.32),
        (312.0, "C4,G4,D5", 0.30),
        (434.0, "D4,A4,C5", 0.36),
        (446.0, "D4,F4,A4", 0.28),
    ]:
        t_rev_halo.seek(b0)
        t_rev_halo.add(ch, 4.0, v)

    # ------------------------------------------------------------------
    # 6. DRUMS (with psycho subpunch)
    # ------------------------------------------------------------------
    t_kick = Lane()
    t_snare = Lane()
    t_hat = Lane()

    def add_groove_bars(start_b: float, n_bars: int, vel: float = 0.92) -> None:
        for bar in range(n_bars):
            b0 = start_b + bar * 4.0
            t_kick.seek(b0)
            t_kick.add("C2", 0.5, vel)
            t_kick.seek(b0 + 2.5)
            t_kick.add("C2", 0.5, vel * 0.92)
            if bar % 4 == 3:
                t_kick.seek(b0 + 3.5)
                t_kick.add("C2", 0.5, vel * 0.82)
            t_snare.seek(b0 + 1.0)
            t_snare.add("D2", 0.5, vel * 0.92)
            t_snare.seek(b0 + 3.0)
            t_snare.add("D2", 0.5, vel * 0.96)
            t_hat.seek(b0)
            for k in range(8):
                t_hat.add("F#4", 0.5, 0.56 if k % 2 == 0 else 0.34)

    add_groove_bars(B_M2, 16, 0.90)
    add_groove_bars(B_M3, 16, 0.94)
    add_groove_bars(B_M4, 18, 0.82)

    for bar in range(16):
        b0 = B_M5 + bar * 3.0
        t_kick.seek(b0)
        t_kick.add("C2", 0.5, 0.84)
        t_snare.seek(b0 + 1.0)
        t_snare.add("D2", 0.5, 0.76)
        t_snare.seek(b0 + 2.0)
        t_snare.add("D2", 0.5, 0.70)
        t_hat.seek(b0)
        for k in range(6):
            t_hat.add("F#4", 0.5, 0.50 if k % 2 == 0 else 0.30)

    add_groove_bars(B_M7_RET, 12, 0.92)
    add_groove_bars(B_M7_CLX, 12, 0.96)

    return {
        "meta": {
            "title": "D-Dorian Atlas Rondo — Orchestral Woodwinds, Whammy Pitch-Glide, Analog VCFs & Hybrid Synths",
            "artist": "chirpers",
            "album": "Demo Tape",
            "track": 1,
        },
        "about": (
            "Demo Tape t1 v17 (z98 pin 9701899b): showcases all ten newly live z98 modes "
            "(inline orchwinds x5: flutes, clarinets, doublereed, quintet, blockflute; inline "
            "whammy x5: digitech, divebomb, arppitch, glissup, jazzmaster) woven across t1's "
            "7 contrasting D-Dorian Atlas rondo movements (464 beats, ~277 s, 88/96/112/122 bpm "
            "in 4/4 and 3/4 waltz) alongside Moog/MS-20/SEM/Polivoks/Steiner VCFs, "
            "DW-8000/ESQ-1/K3/Microwave/Evolver hybrids, psychoacoustics, and fixed reverse halo."
        ),
        "event_stable": True,
        "tempo": [
            {"at": "0b", "bpm": 88, "meter": "4/4"},
            {"at": f"{B_M2}b", "bpm": 96, "meter": "4/4"},
            {"at": f"{B_M3}b", "bpm": 112, "meter": "4/4"},
            {"at": f"{B_M4}b", "bpm": 96, "meter": "4/4"},
            {"at": f"{B_M5}b", "bpm": 122, "meter": "3/4"},
            {"at": f"{B_M6}b", "bpm": 96, "meter": "4/4"},
            {"at": f"{B_M7_CODA}b", "bpm": 88, "meter": "4/4"},
        ],
        "tracks": [
            # --- 1. NEW z98 ORCHWINDS (ALL 5 ENSEMBLES INLINE) ---
            {
                "name": "orchwinds-flutes-dawn",
                "gain": "-5.8dB",
                "pan": -0.18,
                "auto": {
                    "br": {"points": pts_list([(0, 0.36), (24, 0.72), (300, 0.30), (410, 0.86), (452, 0.28)])},
                },
                "patch": {
                    "synth": {
                        "layers": [{"type": "orchwinds", "orchwinds": {
                            "kind": "flutes", "tight": 0.90, "hall": 0.48, "spread": 0.82,
                            "breath": {"value": 0.35, "mod": [{"src": "auto.br", "amount": 0.55}]},
                            "vibrato": 0.40, "chiff": 0.44,
                        }}],
                        "amp": "24ms 0 0.86 360ms",
                    },
                    "fx": ["chamber kind=musikverein decay=0.52 damp=0.50 spin=0.32 predelay=0.25 spread=0.78 mix=0.24"],
                },
                "score": t_flutes.finish(),
            },
            {
                "name": "orchwinds-clarinets-quartet",
                "gain": "-6.2dB",
                "pan": 0.20,
                "auto": {
                    "br": {"points": pts_list([(32, 0.54), (72, 0.76), (304, 0.28), (368, 0.78)])},
                },
                "patch": {
                    "synth": {
                        "layers": [{"type": "orchwinds", "orchwinds": {
                            "kind": "clarinets", "tight": 0.92, "hall": 0.42, "spread": 0.74,
                            "breath": {"value": 0.36, "mod": [{"src": "auto.br", "amount": 0.50}]},
                            "vibrato": 0.30, "chiff": 0.38,
                        }}],
                        "amp": "18ms 0 0.86 280ms",
                    },
                },
                "score": t_clarinets.finish(),
            },
            {
                "name": "orchwinds-doublereed-choir",
                "gain": "-5.8dB",
                "pan": -0.22,
                "auto": {
                    "br": {"points": pts_list([(96, 0.58), (136, 0.86), (384, 0.68), (420, 0.90)])},
                },
                "patch": {
                    "synth": {
                        "layers": [{"type": "orchwinds", "orchwinds": {
                            "kind": "doublereed", "tight": 0.92, "hall": 0.44, "spread": 0.76,
                            "breath": {"value": 0.40, "mod": [{"src": "auto.br", "amount": 0.54}]},
                            "vibrato": 0.38, "chiff": 0.44,
                        }}],
                        "amp": "16ms 0 0.88 260ms",
                    },
                },
                "score": t_doublereed.finish(),
            },
            {
                "name": "orchwinds-quintet-chamber",
                "gain": "-6.2dB",
                "pan": 0.14,
                "patch": {
                    "synth": {
                        "layers": [{"type": "orchwinds", "orchwinds": {
                            "kind": "quintet", "tight": 0.90, "hall": 0.46, "spread": 0.78,
                            "breath": 0.70, "vibrato": 0.34, "chiff": 0.42,
                        }}],
                        "amp": "18ms 0 0.86 280ms",
                    },
                },
                "score": t_quintet.finish(),
            },
            {
                "name": "orchwinds-blockflute-waltz",
                "gain": "-6.0dB",
                "pan": -0.14,
                "patch": {
                    "synth": {
                        "layers": [{"type": "orchwinds", "orchwinds": {
                            "kind": "blockflute", "tight": 0.92, "hall": 0.44, "spread": 0.76,
                            "breath": 0.66, "vibrato": 0.28, "chiff": 0.48,
                        }}],
                        "amp": "12ms 0 0.86 240ms",
                    },
                },
                "score": t_blockflute.finish(),
            },

            # --- 2. NEW z98 WHAMMY (ALL 5 MODES INLINE: digitech, divebomb, arppitch, glissup + jazzmaster on K3) ---
            {
                "name": "whammy-digitech-treadle",
                "gain": "-6.6dB",
                "pan": 0.26,
                "auto": {
                    "ped": {"points": pts_list([
                        (36, 0.08), (38, 0.92), (40, 0.10),
                        (52, 0.08), (54, 0.94), (56, 0.12),
                        (68, 0.10), (70, 0.96), (72, 0.10),
                        (84, 0.08), (86, 0.95), (88, 0.10),
                        (340, 0.08), (342, 0.95), (344, 0.12),
                        (356, 0.10), (358, 0.96), (360, 0.12),
                        (392, 0.10), (394, 0.98), (396, 0.12),
                        (408, 0.10), (410, 0.98), (412, 0.12),
                        (424, 0.10), (426, 0.98), (428, 0.10),
                    ])},
                },
                "patch": {
                    "synth": {
                        "layers": [{"type": "osc", "wave": "saw", "level": 0.72}],
                        "filters": [{"kind": "lp", "cutoff": "2400Hz", "q": 1.1}],
                        "amp": "10ms 0 0.86 240ms",
                    },
                    "fx": [{
                        "type": "whammy", "kind": "digitech",
                        "pedal": {"value": 0.12, "mod": [{"src": "auto.ped", "amount": 0.86}]},
                        "rate": 0.55, "tone": 0.68, "range": 0.52, "spread": 0.74, "mix": 0.72,
                    }],
                },
                "score": t_wh_digitech.finish(),
            },
            {
                "name": "whammy-divebomb-accent",
                "gain": "-6.8dB",
                "pan": -0.26,
                "patch": {
                    "synth": {
                        "layers": [{"type": "osc", "wave": "saw", "level": 0.74}],
                        "filters": [{"kind": "lp", "cutoff": "2000Hz", "q": 1.4}],
                        "amp": "6ms 0 0.88 300ms",
                    },
                    "fx": [
                        "fuzz kind=tonebender fuzz=0.48 bias=0.45 tone=0.52 sag=0.30 spread=0.40 mix=0.45",
                        "whammy kind=divebomb pedal=0.72 rate=0.48 tone=0.66 range=0.55 spread=0.72 mix=0.70",
                    ],
                },
                "score": t_wh_divebomb.finish(),
            },
            {
                "name": "whammy-arppitch-halo",
                "gain": "-7.4dB",
                "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{"type": "epiano", "level": 0.78}],
                        "amp": "16ms 0 0.84 400ms",
                    },
                    "fx": ["whammy kind=arppitch pedal=0.68 rate=0.38 tone=0.70 range=0.50 spread=0.84 mix=0.62"],
                },
                "score": t_wh_arppitch.finish(),
            },
            {
                "name": "whammy-glissup-waltz",
                "gain": "-6.6dB",
                "pan": 0.24,
                "patch": {
                    "synth": {
                        "layers": [{"type": "vam", "vam": {
                            "kind": "vl1", "excite": 0.68, "morph": 0.44, "growl": 0.28,
                            "body": 0.56, "damp": 0.42, "spread": 0.64,
                        }}],
                        "amp": "14ms 0 0.86 340ms",
                    },
                    "fx": ["whammy kind=glissup pedal=0.66 rate=0.46 tone=0.70 range=0.44 spread=0.78 mix=0.64"],
                },
                "score": t_wh_glissup.finish(),
            },

            # --- 3. VCF (5 modes via patches/vcf-*.yaml) + PSYCHO (maxxbass) ---
            {
                "name": "vcf-moog24-maxxbass",
                "gain": "-3.8dB",
                "pan": 0.0,
                "auto": {
                    "cut": {"points": pts_list([(32, 0.30), (80, 0.62), (160, 0.42), (384, 0.68), (432, 0.32)])},
                },
                "patch": {
                    "extends": "vcf-moog24",
                    "fx": [
                        {
                            "type": "vcf", "kind": "moog24",
                            "cutoff": {"value": 0.38, "mod": [{"src": "auto.cut", "amount": 0.45}]},
                            "res": 0.50, "morph": 0.58, "drive": 0.42, "spread": 0.25, "mix": 1.0,
                        },
                        "psycho kind=maxxbass intensity=0.58 freq=0.45 motion=0.50 sub_mono=1.0 spread=0.40 mix=0.72",
                    ],
                },
                "score": t_moog.finish(),
            },
            {
                "name": "vcf-korg35-lead",
                "gain": "-6.2dB",
                "pan": 0.20,
                "auto": {
                    "cut": {"points": pts_list([(96, 0.38), (132, 0.78), (160, 0.50), (410, 0.84), (432, 0.44)])},
                },
                "patch": {
                    "extends": "vcf-korg35",
                    "fx": [{
                        "type": "vcf", "kind": "korg35",
                        "cutoff": {"value": 0.50, "mod": [{"src": "auto.cut", "amount": 0.48}]},
                        "res": 0.56, "morph": 0.30, "drive": 0.48, "spread": 0.45, "mix": 1.0,
                    }],
                },
                "score": t_korg35.finish(),
            },
            {
                "name": "vcf-sem-silk",
                "gain": "-6.0dB",
                "pan": -0.14,
                "auto": {
                    "mrp": {"points": pts_list([(0, 0.15), (32, 0.72), (180, 0.48), (310, 0.80), (464, 0.22)])},
                },
                "patch": {
                    "extends": "vcf-sem",
                    "fx": [
                        {
                            "type": "vcf", "kind": "sem",
                            "cutoff": 0.54, "res": 0.44,
                            "morph": {"value": 0.20, "mod": [{"src": "auto.mrp", "amount": 0.75}]},
                            "drive": 0.24, "spread": 0.78, "mix": 1.0,
                        },
                        "plate kind=lex224 decay=0.56 damp=0.48 mix=0.26",
                    ],
                },
                "score": t_sem.finish(),
            },
            {
                "name": "vcf-polivoks-snarl",
                "gain": "-6.4dB",
                "pan": -0.24,
                "patch": {"extends": "vcf-polivoks"},
                "score": t_polivoks.finish(),
            },
            {
                "name": "vcf-steiner-brass",
                "gain": "-6.0dB",
                "pan": 0.22,
                "patch": {"extends": "vcf-steiner"},
                "score": t_steiner.finish(),
            },

            # --- 4. DWSYNTH (5 inline hybrid modes) + JAZZMASTER WHAMMY ON K3 ---
            {
                "name": "dw8000-haas-keys",
                "gain": "-5.6dB",
                "pan": -0.10,
                "auto": {
                    "wv": {"points": pts_list([(32, 0.20), (88, 0.78), (250, 0.45), (370, 0.82)])},
                },
                "patch": {
                    "synth": {
                        "layers": [{"type": "dwsynth", "dwsynth": {
                            "kind": "dw8000", "grit": 0.30, "env_amt": 0.50, "spread": 0.68,
                            "wave": {"value": 0.35, "mod": [{"src": "auto.wv", "amount": 0.55}]},
                            "cutoff": 0.66, "res": 0.30,
                        }}],
                        "amp": "8ms 0 0.86 380ms",
                    },
                    "fx": ["psycho kind=haas intensity=0.55 freq=0.52 motion=0.62 sub_mono=1.0 spread=0.80 mix=0.72"],
                },
                "score": t_dw8000.finish(),
            },
            {
                "name": "esq1-vitalizer-stabs",
                "gain": "-6.2dB",
                "pan": 0.18,
                "patch": {
                    "synth": {
                        "layers": [{"type": "dwsynth", "dwsynth": {
                            "kind": "esq1", "grit": 0.48, "env_amt": 0.62, "spread": 0.74,
                            "wave": 0.56, "cutoff": 0.70, "res": 0.36,
                        }}],
                        "amp": "4ms 0 0.88 260ms",
                    },
                    "fx": ["psycho kind=vitalizer intensity=0.62 freq=0.55 motion=0.50 sub_mono=1.0 spread=0.75 mix=0.78"],
                },
                "score": t_esq1.finish(),
            },
            {
                "name": "k3-jazzmaster-whammy-bells",
                "gain": "-6.4dB",
                "pan": -0.26,
                "patch": {
                    "synth": {
                        "layers": [{"type": "dwsynth", "dwsynth": {
                            "kind": "k3", "grit": 0.22, "env_amt": 0.42, "spread": 0.82,
                            "wave": 0.64, "cutoff": 0.74, "res": 0.26,
                        }}],
                        "amp": "12ms 0 0.84 440ms",
                    },
                    "fx": [
                        "whammy kind=jazzmaster pedal=0.58 rate=0.44 tone=0.78 range=0.38 spread=0.80 mix=0.46",
                        "plate kind=emt140 decay=0.52 damp=0.44 mix=0.24",
                    ],
                },
                "score": t_k3.finish(),
            },
            {
                "name": "microwave-ppg-sweep",
                "gain": "-6.2dB",
                "pan": 0.0,
                "auto": {
                    "wv": {"points": pts_list([(160, 0.12), (200, 0.88), (232, 0.28), (415, 0.90)])},
                },
                "patch": {
                    "synth": {
                        "layers": [{"type": "dwsynth", "dwsynth": {
                            "kind": "microwave", "grit": 0.55, "env_amt": 0.48, "spread": 0.84,
                            "wave": {"value": 0.25, "mod": [{"src": "auto.wv", "amount": 0.68}]},
                            "cutoff": 0.64, "res": 0.42,
                        }}],
                        "amp": "45ms 0 0.86 580ms",
                    },
                },
                "score": t_microwave.finish(),
            },
            {
                "name": "evolver-hybrid-lead",
                "gain": "-6.0dB",
                "pan": -0.20,
                "patch": {
                    "synth": {
                        "layers": [{"type": "dwsynth", "dwsynth": {
                            "kind": "evolver", "grit": 0.42, "env_amt": 0.55, "spread": 0.66,
                            "wave": 0.62, "cutoff": 0.72, "res": 0.40,
                        }}],
                        "amp": "8ms 0 0.88 320ms",
                    },
                },
                "score": t_evolver.finish(),
            },

            # --- 5. PSYCHO SHEPARD SPIRAL + FIXED MULTITAP REVERSE HALO ---
            {
                "name": "psycho-shepard-cathedral",
                "gain": "-8.0dB",
                "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{"type": "osc", "wave": "saw", "level": 0.62}],
                        "filters": [{"kind": "lp", "cutoff": "2200Hz", "q": 0.8}],
                        "amp": "120ms 0 0.82 900ms",
                    },
                    "fx": ["psycho kind=shepard intensity=0.68 freq=0.52 motion=0.66 sub_mono=1.0 spread=0.86 mix=0.78"],
                },
                "score": t_shepard.finish(),
            },
            {
                "name": "mt-reverse-halo-fixed",
                "gain": "-6.8dB",
                "pan": 0.14,
                "patch": {
                    "synth": {
                        "layers": [{"type": "epiano", "level": 0.82}],
                        "amp": "22ms 0 0.84 460ms",
                    },
                    "fx": ["multitap kind=reverse time_ms=420 feedback=0.56 tone=0.56 spread=0.88 mix=0.56"],
                },
                "score": t_rev_halo.finish(),
            },

            # --- 6. DRUMS + PSYCHO SUBPUNCH ---
            {
                "name": "kick-subpunch",
                "gain": "-0.4dB",
                "pan": 0.0,
                "patch": {
                    "extends": "snare-ludwig-kick",
                    "fx": ["psycho kind=subpunch intensity=0.62 freq=0.44 motion=0.55 sub_mono=1.0 spread=0.30 mix=0.74"],
                },
                "score": t_kick.finish(),
            },
            {
                "name": "snare-tight",
                "gain": "-2.2dB",
                "pan": 0.0,
                "patch": {"extends": "snare-ludwig"},
                "score": t_snare.finish(),
            },
            {
                "name": "hat-crisp",
                "gain": "-14.2dB",
                "pan": 0.24,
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
                "gain gain=2.0dB",
                "filter kind=hp cutoff=32Hz",
                "filter kind=lowshelf cutoff=200Hz gain=3.6dB",
                "filter kind=highshelf cutoff=5200Hz gain=-6.2dB",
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
