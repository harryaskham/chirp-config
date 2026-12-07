#!/usr/bin/env python3
"""Generate chirpers14-t1 v16 'Moog/MS-20/SEM/Polivoks/Steiner VCFs, DW-8000/ESQ-1/Microwave Hybrids, Psychoacoustics & Fixed Reverse Taps' (z94 pin 2ec5ecf7).

Showcases ALL THREE newly live z94 engines (all 15 modes: vcf x5 via 5 new libguard-clean
vcf-*.yaml patches, inline dwsynth x5, inline psycho x5) plus the live multitap-fix reverse halo
at feedback=0.56 (cleanly decaying to silence in rests with zero 417 Hz runaway drone), across
t1's 7 contrasting D-Dorian 'Atlas' rondo movements (464 beats, ~273 s, songfmt-clean JSON):

  M1 (0..32b,    88 bpm 4/4): Hushed Oberheim SEM Notch Dawn, Kawai K3 Glass & Haas Space
  M2 (32..96b,   96 bpm 4/4): Moog 24 dB Ladder + MaxxBass Groove, DW-8000 Keys & Subpunch Kit
  M3 (96..160b, 112 bpm 4/4): Screaming Korg MS-20, Soviet Polivoks Snarl & ESQ-1 Vitalizer Stabs
  M4 (160..232b,106 bpm 4/4): Waldorf Microwave PPG Sweep, Dave Smith Evolver & Fixed Reverse Halo
  M5 (232..280b,122 bpm 3/4): Nyle Steiner Synthacon Brass, K3/DW-8000 & Haas 3/4 Waltz
  M6 (280..336b, 96 bpm 4/4): Whisper-Hushed Shepard-Risset Spiral, SEM Notch & Fixed Reverse Valley
  M7 (336..464b, 96->112->88): Faithful M2 Moog/DW-8000 Return (336..384), Grand All-z94 Climax
                              (384..432), and Hushed SEM/K3/Reverse Coda (432..464)
"""

from __future__ import annotations

import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = ROOT / "songs" / "chirpers14-t1.yaml"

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
    # 1. VCF (5 modes via patches/vcf-*.yaml)
    # ------------------------------------------------------------------
    t_moog = Lane()
    t_korg35 = Lane()
    t_sem = Lane()
    t_polivoks = Lane()
    t_steiner = Lane()

    # SEM morphing silk pad: M1 dawn, M4, whisper-hushed M6 valley, M7 coda
    for ch in ["D3,F3,A3,C4", "C3,E3,G3,B3", "G2,B2,D3,F3", "A2,C3,E3,G3"]:
        t_sem.add(ch, 8.0, 0.42)
    t_sem.seek(B_M4)
    for ch in ["D3,F3,A3,E4", "B2,D3,F3,A3", "C3,E3,G3,D4", "A2,C3,E3,B3"] * 2:
        t_sem.add(ch, 9.0, 0.54)
    t_sem.seek(B_M6)
    for ch in ["D3,A3,C4,E4", "C3,G3,B3,D4", "G2,D3,F3,A3", "A2,E3,G3,C4"]:
        t_sem.add(ch, 14.0, 0.30)
    t_sem.seek(B_M7_CODA)
    for ch in ["D3,F3,A3,C4", "C3,E3,G3,B3", "G2,B2,D3,F3", "D3,F3,A3,D4"]:
        t_sem.add(ch, 8.0, 0.36)

    # Moog 24 dB ladder + MaxxBass groove: M2, M4, M7 return & climax
    moog_roots = ["D1", "D1", "C1", "G1", "A1", "A1", "F1", "G1"]
    def add_moog_groove(start_b: float, n_bars: int, vel: float = 0.86) -> None:
        for bar in range(n_bars):
            b0 = start_b + bar * 4.0
            r = moog_roots[bar % len(moog_roots)]
            t_moog.seek(b0)
            t_moog.add(r, 1.5, vel)
            t_moog.add(r, 1.0, vel * 0.86)
            t_moog.add(r, 1.5, vel * 0.94)

    add_moog_groove(B_M2, 16, 0.86)
    add_moog_groove(B_M4, 18, 0.78)
    add_moog_groove(B_M7_RET, 12, 0.86)
    add_moog_groove(B_M7_CLX, 12, 0.90)

    # Korg MS-20 screaming HP+LP lead: M3 Atlas theme & M7 climax
    atlas_lead = [
        ("D4", 1.5, 0.82), ("F4", 1.0, 0.84), ("A4", 1.5, 0.88),
        ("G4", 1.0, 0.80), ("F4", 1.0, 0.78), ("E4", 2.0, 0.84),
        ("C4", 1.5, 0.78), ("D4", 1.0, 0.82), ("A4", 1.5, 0.88),
        ("B4", 1.0, 0.86), ("A4", 1.0, 0.82), ("G4", 2.0, 0.80),
    ]
    for rep in range(4):
        t_korg35.seek(B_M3 + rep * 16.0)
        for p, d, v in atlas_lead:
            t_korg35.add(p, d, v)
    for rep in range(3):
        t_korg35.seek(B_M7_CLX + rep * 16.0)
        for p, d, v in atlas_lead:
            t_korg35.add(p, d, min(0.92, v * 1.04))

    # Soviet Polivoks snarling bass/riff: M3 & M7 climax
    poli_notes = ["D2", "D2", "F2", "D2", "C2", "A1", "C2", "G1"]
    for bar in range(16):
        t_polivoks.seek(B_M3 + bar * 4.0)
        for k in range(8):
            t_polivoks.add(poli_notes[(k + bar) % len(poli_notes)], 0.5, 0.84 if k % 2 == 0 else 0.62)
    for bar in range(12):
        t_polivoks.seek(B_M7_CLX + bar * 4.0)
        for k in range(8):
            t_polivoks.add(poli_notes[(k + bar) % len(poli_notes)], 0.5, 0.86 if k % 2 == 0 else 0.64)

    # Nyle Steiner Synthacon brass/lead: M5 3/4 waltz (232..280 = 16 bars of 3/4) & M7 return counter
    steiner_34 = [
        ("D4", 1.5, 0.78), ("E4", 0.5, 0.74), ("F4", 1.0, 0.82),
        ("A4", 1.5, 0.86), ("G4", 0.5, 0.80), ("F4", 1.0, 0.78),
        ("E4", 1.5, 0.80), ("C4", 1.5, 0.74),
        ("D4", 3.0, 0.82),
    ]
    for rep in range(4):
        t_steiner.seek(B_M5 + rep * 12.0)
        for p, d, v in steiner_34:
            t_steiner.add(p, d, v)
    for rep in range(2):
        t_steiner.seek(B_M7_RET + 16.0 + rep * 16.0)
        for p, d, v in atlas_lead:
            t_steiner.add(p, d, v * 0.88)

    # ------------------------------------------------------------------
    # 2. DWSYNTH (5 inline hybrid modes: dw8000, esq1, k3, microwave, evolver)
    # ------------------------------------------------------------------
    t_dw8000 = Lane()
    t_esq1 = Lane()
    t_k3 = Lane()
    t_microwave = Lane()
    t_evolver = Lane()

    # DW-8000 + Haas stereo keys: M2, M5 3/4 waltz, M7 return
    dw_ch = ["D3,F3,A3,C4", "C3,E3,G3,B3", "G3,B3,D4,F4", "A3,C4,E4,G4"]
    for bar in range(16):
        b0 = B_M2 + bar * 4.0
        ch = dw_ch[(bar // 2) % 4]
        t_dw8000.seek(b0)
        t_dw8000.add(ch, 1.5, 0.76)
        t_dw8000.add(ch, 1.0, 0.64)
        t_dw8000.add(ch, 1.5, 0.72)
    for bar in range(16):
        b0 = B_M5 + bar * 3.0
        ch = dw_ch[bar % 4]
        t_dw8000.seek(b0)
        t_dw8000.add(ch, 1.0, 0.72)
        t_dw8000.add(ch, 1.0, 0.56)
        t_dw8000.add(ch, 1.0, 0.62)
    for bar in range(12):
        b0 = B_M7_RET + bar * 4.0
        ch = dw_ch[(bar // 2) % 4]
        t_dw8000.seek(b0)
        t_dw8000.add(ch, 1.5, 0.78)
        t_dw8000.add(ch, 1.0, 0.66)
        t_dw8000.add(ch, 1.5, 0.74)

    # ESQ-1 + Vitalizer gritty 8-bit poly stabs: M3 & M7 climax
    for bar in range(16):
        b0 = B_M3 + bar * 4.0
        ch = dw_ch[(bar // 2) % 4]
        t_esq1.seek(b0 + 0.5)
        t_esq1.add(ch, 0.75, 0.78)
        t_esq1.seek(b0 + 2.0)
        t_esq1.add(ch, 0.75, 0.72)
        t_esq1.seek(b0 + 3.25)
        t_esq1.add(ch, 0.5, 0.74)
    for bar in range(12):
        b0 = B_M7_CLX + bar * 4.0
        ch = dw_ch[(bar // 2) % 4]
        t_esq1.seek(b0 + 0.5)
        t_esq1.add(ch, 0.75, 0.80)
        t_esq1.seek(b0 + 2.0)
        t_esq1.add(ch, 0.75, 0.74)
        t_esq1.seek(b0 + 3.25)
        t_esq1.add(ch, 0.5, 0.78)

    # Kawai K3 glassy SSM2044 bells: M1 dawn, M5 3/4, hushed M6, M7 coda
    k3_arp = ["D5", "A4", "F4", "C5", "E5", "A4", "G4", "D5"]
    for bar in range(8):
        t_k3.seek(bar * 4.0)
        for k in range(4):
            t_k3.add(k3_arp[(k + bar) % len(k3_arp)], 1.0, 0.44 if k % 2 == 0 else 0.32)
    for bar in range(16):
        t_k3.seek(B_M5 + bar * 3.0)
        for k in range(6):
            t_k3.add(k3_arp[(k + bar) % len(k3_arp)], 0.5, 0.62 if k % 3 == 0 else 0.44)
    for bar in range(14):
        t_k3.seek(B_M6 + bar * 4.0)
        t_k3.add(k3_arp[bar % len(k3_arp)], 2.0, 0.32)
        t_k3.add(k3_arp[(bar + 3) % len(k3_arp)], 2.0, 0.26)
    for bar in range(8):
        t_k3.seek(B_M7_CODA + bar * 4.0)
        for k in range(4):
            t_k3.add(k3_arp[(k + bar) % len(k3_arp)], 1.0, 0.36 if k % 2 == 0 else 0.28)

    # Waldorf Microwave Rev A stepped PPG sweeps: M4 & M7 climax
    t_microwave.seek(B_M4)
    for ch in ["D3,A3,C4,F4", "C3,G3,B3,E4", "G3,D4,F4,B4", "A3,E4,G4,C5"] * 3:
        t_microwave.add(ch, 6.0, 0.70)
    t_microwave.seek(B_M7_CLX)
    for ch in ["D3,A3,C4,F4", "C3,G3,B3,E4", "G3,D4,F4,B4", "A3,E4,G4,C5"]:
        t_microwave.add(ch, 12.0, 0.74)

    # Dave Smith Evolver digital+analog lead: M4 & M7 climax
    evo_m4 = [
        ("A4", 1.5, 0.78), ("G4", 1.0, 0.76), ("F4", 1.5, 0.80), ("E4", 2.0, 0.74),
        ("D4", 1.5, 0.76), ("F4", 1.0, 0.80), ("A4", 1.5, 0.84), ("C5", 2.0, 0.82),
        ("B4", 1.5, 0.78), ("A4", 1.0, 0.76), ("G4", 1.5, 0.74), ("D4", 2.0, 0.76),
    ]
    for rep in range(4):
        t_evolver.seek(B_M4 + rep * 18.0)
        for p, d, v in evo_m4:
            t_evolver.add(p, d, v)

    # ------------------------------------------------------------------
    # 3. PSYCHO (Shepard spiral cathedral) + FIXED MULTITAP REVERSE HALO (feedback=0.56!)
    # ------------------------------------------------------------------
    t_shepard = Lane()
    t_rev_halo = Lane()

    # Shepard-Risset 4-octave psychoacoustic spiral: whisper-hushed M6 & grand M7 climax
    t_shepard.seek(B_M6 + 4.0)
    for ch in ["D3,A3,D4", "C3,G3,C4", "A2,E3,A3"]:
        t_shepard.add(ch, 16.0, 0.34)
    t_shepard.seek(B_M7_CLX)
    t_shepard.add("D3,A3,D4,F4", 24.0, 0.56)
    t_shepard.add("C3,G3,C4,E4", 24.0, 0.58)

    # Fixed multitap kind=reverse at feedback=0.56 (z94 root-cause fix — decays cleanly!)
    for b0, ch, v in [
        (164.0, "D4,A4,C5", 0.58),
        (182.0, "C4,G4,B4", 0.56),
        (200.0, "G4,D5,F5", 0.58),
        (218.0, "A4,E5,G5", 0.54),
        (288.0, "D4,A4,E5", 0.38),
        (312.0, "C4,G4,D5", 0.36),
        (436.0, "D4,A4,C5", 0.40),
        (450.0, "D4,F4,A4", 0.34),
    ]:
        t_rev_halo.seek(b0)
        t_rev_halo.add(ch, 4.0, v)

    # ------------------------------------------------------------------
    # 4. DRUMS (with psycho kind=subpunch chest-thump punch!)
    # ------------------------------------------------------------------
    t_kick = Lane()
    t_snare = Lane()
    t_hat = Lane()

    def add_groove_bars(start_b: float, n_bars: int, vel: float = 0.94) -> None:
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
                t_hat.add("F#4", 0.5, 0.58 if k % 2 == 0 else 0.36)

    add_groove_bars(B_M2, 16, 0.92)
    add_groove_bars(B_M3, 16, 0.96)
    add_groove_bars(B_M4, 18, 0.84)

    # M5 3/4 waltz kit
    for bar in range(16):
        b0 = B_M5 + bar * 3.0
        t_kick.seek(b0)
        t_kick.add("C2", 0.5, 0.86)
        t_snare.seek(b0 + 1.0)
        t_snare.add("D2", 0.5, 0.78)
        t_snare.seek(b0 + 2.0)
        t_snare.add("D2", 0.5, 0.72)
        t_hat.seek(b0)
        for k in range(6):
            t_hat.add("F#4", 0.5, 0.52 if k % 2 == 0 else 0.32)

    add_groove_bars(B_M7_RET, 12, 0.94)
    add_groove_bars(B_M7_CLX, 12, 0.98)

    return {
        "meta": {
            "title": "Moog/MS-20/SEM/Polivoks/Steiner VCFs, DW-8000/ESQ-1/Microwave Hybrids, Psychoacoustics & Fixed Reverse Taps",
            "artist": "chirpers",
            "album": "Demo Tape",
            "track": 1,
        },
        "about": (
            "Demo Tape t1 v16 (z94 pin 2ec5ecf7): showcases all three newly live z94 engines and "
            "all 15 modes (vcf x5 via 5 libguard-clean vcf-* patches, inline dwsynth x5, inline "
            "psycho x5) plus the live multitap-fix reverse halo at feedback 0.56 across 7 D-Dorian "
            "Atlas rondo movements (464 beats, ~273 s)."
        ),
        "event_stable": True,
        "tempo": [
            {"at": "0b", "bpm": 88, "meter": "4/4"},
            {"at": f"{B_M2}b", "bpm": 96, "meter": "4/4"},
            {"at": f"{B_M3}b", "bpm": 112, "meter": "4/4"},
            {"at": f"{B_M4}b", "bpm": 106, "meter": "4/4"},
            {"at": f"{B_M5}b", "bpm": 122, "meter": "3/4"},
            {"at": f"{B_M6}b", "bpm": 96, "meter": "4/4"},
            {"at": f"{B_M7_RET}b", "bpm": 96, "meter": "4/4"},
            {"at": f"{B_M7_CLX}b", "bpm": 112, "meter": "4/4"},
            {"at": f"{B_M7_CODA}b", "bpm": 88, "meter": "4/4"},
        ],
        "tracks": [
            # --- 1. VCF (5 modes via patches/vcf-*.yaml) + PSYCHO (maxxbass) ---
            {
                "name": "vcf-moog24-maxxbass",
                "gain": "-3.2dB",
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
                "gain": "-5.4dB",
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
                "gain": "-5.2dB",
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
                        "plate kind=lex224 decay=0.66 damp=0.46 mix=0.28",
                    ],
                },
                "score": t_sem.finish(),
            },
            {
                "name": "vcf-polivoks-snarl",
                "gain": "-5.6dB",
                "pan": -0.24,
                "patch": {"extends": "vcf-polivoks"},
                "score": t_polivoks.finish(),
            },
            {
                "name": "vcf-steiner-brass",
                "gain": "-5.2dB",
                "pan": 0.22,
                "patch": {"extends": "vcf-steiner"},
                "score": t_steiner.finish(),
            },

            # --- 2. DWSYNTH (5 inline hybrid modes) + PSYCHO (haas, vitalizer) ---
            {
                "name": "dw8000-haas-keys",
                "gain": "-4.8dB",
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
                "gain": "-5.6dB",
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
                "name": "k3-glass-bells",
                "gain": "-6.2dB",
                "pan": -0.26,
                "patch": {
                    "synth": {
                        "layers": [{"type": "dwsynth", "dwsynth": {
                            "kind": "k3", "grit": 0.22, "env_amt": 0.42, "spread": 0.82,
                            "wave": 0.64, "cutoff": 0.74, "res": 0.26,
                        }}],
                        "amp": "12ms 0 0.84 520ms",
                    },
                    "fx": ["plate kind=emt140 decay=0.62 damp=0.42 mix=0.28"],
                },
                "score": t_k3.finish(),
            },
            {
                "name": "microwave-ppg-sweep",
                "gain": "-5.4dB",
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
                "gain": "-5.2dB",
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

            # --- 3. PSYCHO SHEPARD SPIRAL + FIXED MULTITAP REVERSE HALO ---
            {
                "name": "psycho-shepard-cathedral",
                "gain": "-7.4dB",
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
                "gain": "-6.2dB",
                "pan": 0.14,
                "patch": {
                    "synth": {
                        "layers": [{"type": "epiano", "level": 0.82}],
                        "amp": "22ms 0 0.84 520ms",
                    },
                    "fx": ["multitap kind=reverse time_ms=420 feedback=0.56 tone=0.56 spread=0.88 mix=0.58"],
                },
                "score": t_rev_halo.finish(),
            },

            # --- 4. DRUMS + PSYCHO SUBPUNCH ---
            {
                "name": "kick-subpunch",
                "gain": "-1.2dB",
                "pan": 0.0,
                "patch": {
                    "extends": "snare-ludwig-kick",
                    "fx": ["psycho kind=subpunch intensity=0.60 freq=0.44 motion=0.55 sub_mono=1.0 spread=0.30 mix=0.72"],
                },
                "score": t_kick.finish(),
            },
            {
                "name": "snare-tight",
                "gain": "-3.2dB",
                "pan": 0.0,
                "patch": {"extends": "snare-ludwig"},
                "score": t_snare.finish(),
            },
            {
                "name": "hat-crisp",
                "gain": "-13.4dB",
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
                "gain gain=2.2dB",
                "filter kind=hp cutoff=38Hz",
                "filter kind=peak cutoff=170Hz q=0.65 gain=-4.8dB",
                "filter kind=highshelf cutoff=2500Hz gain=5.2dB",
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
