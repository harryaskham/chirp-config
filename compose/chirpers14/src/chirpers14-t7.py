#!/usr/bin/env python3
"""C-Minor Dub — The Early Echo, Demo Tape t7 v52 (z150).

In the 11/8 movement the right-hand copy advances through the left-hand call,
then falls behind it again. An SDE-3000 adds tails to the moving copy.
"""

from __future__ import annotations

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "songs" / "chirpers14-t7.yaml"

M1 = 0
M2 = M1 + 12 * 4
M3 = M2 + 18 * 4
M4 = M3 + 14 * 11 // 2
M5 = M4 + 12 * 3
M6 = M5 + 18 * 4
END = M6 + 12 * 4


def fmt(x: float) -> str:
    if abs(x - round(x)) < 1e-6:
        return str(round(x))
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

    def finish(self, end: float = END) -> str:
        self.seek(end)
        return " ".join(self.toks)


def _layer(family, kind, level, tone, bite, body, position, sustain, spread, src, amount):
    if src:
        tone = {"value": tone, "mod": [{"src": src, "amount": amount}]}
    room, resonance = {
        "chamorro": ("hagatna", "latte"),
        "selkup": ("narym", "kolpashevo"),
        "makonde": ("mueda", "ruvuma"),
    }[family]
    return {
        "type": family,
        "level": level,
        family: {
            "kind": kind,
            room: position,
            "sustain": sustain,
            "spread": spread,
            family: tone,
            "bite": bite,
            resonance: body,
        },
    }


def _CM(
    kind,
    lvl=0.50,
    chamorro=0.56,
    bite=0.58,
    latte=0.58,
    hagatna=0.42,
    sustain=0.65,
    spread=0.54,
    auto_src=None,
):
    return _layer(
        "chamorro", kind, lvl, chamorro, bite, latte, hagatna, sustain, spread, auto_src, 0.28
    )


def _SK(
    kind,
    lvl=0.50,
    selkup=0.56,
    bite=0.58,
    kolpashevo=0.58,
    narym=0.42,
    sustain=0.65,
    spread=0.54,
    auto_src=None,
):
    return _layer(
        "selkup", kind, lvl, selkup, bite, kolpashevo, narym, sustain, spread, auto_src, 0.28
    )


def _MK(
    kind,
    lvl=0.54,
    makonde=0.55,
    ruvuma=0.52,
    bite=0.44,
    mueda=0.42,
    sustain=0.65,
    spread=0.50,
    auto_src=None,
):
    return _layer(
        "makonde", kind, lvl, makonde, bite, ruvuma, mueda, sustain, spread, auto_src, 0.30
    )


def build_song() -> dict:
    cm_dub = ["C4,Eb4,G4", "Ab3,C4,Eb4", "F3,Ab3,C4", "G3,B3,D4"]
    fd_ch = ["F3,Ab3,C4,Eb4", "G3,Bb3,D4,F4", "Eb3,G3,Bb3,D4", "C3,Eb3,G3,Bb3"]

    # ------------------------------------------------------------------
    # 1. Chords and offbeat stabs
    # ------------------------------------------------------------------
    t_g1 = Lane()
    t_g2 = Lane()
    t_g3 = Lane()
    t_g4 = Lane()

    for bar in range(12):
        b0 = M1 + bar * 4
        ch = cm_dub[(bar // 2) % 4]
        for off, dur, vel in [
            (0.5, 0.22, 0.78),
            (1.5, 0.22, 0.86),
            (1.75, 0.16, 0.62),
            (2.5, 0.22, 0.76),
            (3.5, 0.24, 0.88),
        ]:
            t_g1.seek(b0 + off)
            t_g1.add(ch, dur, vel)
    for bar in range(10):
        b0 = M6 + bar * 4
        ch = cm_dub[(bar // 2) % 4]
        fade = 1.0 - max(0, bar - 5) * 0.14
        hits = (
            [(0.5, 0.22, 0.78), (1.5, 0.22, 0.84), (2.5, 0.22, 0.74), (3.5, 0.24, 0.84)]
            if bar < 8
            else [(1.5, 0.22, 0.60), (3.5, 0.22, 0.48)]
        )
        for off, dur, vel in hits:
            t_g1.seek(b0 + off)
            t_g1.add(ch, dur, round(vel * fade, 2))

    for bar in range(0, 12, 2):
        t_g2.seek(M1 + bar * 4 + 2.5)
        t_g2.add(cm_dub[(bar // 2) % 4], 0.45, 0.80)
    lead_2step = [
        ("F4", 0.75, 0.86),
        ("Ab4", 0.75, 0.82),
        ("C5", 1.0, 0.88),
        ("D5", 0.5, 0.82),
        ("C5", 1.0, 0.84),
        ("Bb4", 0.75, 0.82),
        ("Ab4", 0.75, 0.78),
        ("G4", 1.5, 0.84),
        ("F4", 1.0, 0.80),
        ("C5", 0.75, 0.86),
        ("Eb5", 0.75, 0.88),
        ("D5", 1.0, 0.84),
        ("C5", 0.75, 0.80),
        ("Ab4", 0.75, 0.78),
        ("G4", 1.0, 0.82),
        ("Ab4", 1.0, 0.84),
        ("F4", 2.0, 0.86),
    ]
    for rep in range(4):
        t_g2.seek(M2 + rep * 16 + 4.0)
        for p, d, v in lead_2step:
            if t_g2.beat + d <= M2 + 71.5:
                t_g2.add(p, d, v)
    for rep in range(4):
        t_g2.seek(M5 + rep * 16 + 4.0)
        for p, d, v in lead_2step:
            if t_g2.beat + d <= M5 + 71.5:
                t_g2.add(p, d, v)
    for bar in range(0, 8, 2):
        t_g2.seek(M6 + bar * 4 + 2.5)
        t_g2.add(cm_dub[(bar // 2) % 4], 0.45, 0.74 - bar * 0.05)

    for start in (M2, M5):
        for bar in range(18):
            b0 = start + bar * 4
            ch = fd_ch[(bar // 2) % 4]
            for off, dur, vel in [
                (0.0, 0.35, 0.78),
                (0.75, 0.30, 0.66),
                (1.5, 0.40, 0.82),
                (2.75, 0.35, 0.74),
                (3.5, 0.30, 0.70),
            ]:
                t_g3.seek(b0 + off)
                t_g3.add(ch, dur, vel)

    for bar in range(0, 14, 2):
        t_g4.seek(M3 + bar * 5.5)
        t_g4.add(["Ab3,C4,Eb4", "Bb3,D4,F4", "Eb3,G3,Bb3", "Ab3,C4,G4"][(bar // 2) % 4], 9.0, 0.52)
    for bar in range(0, 12, 2):
        t_g4.seek(M4 + bar * 3 + 0.5)
        t_g4.add(["Db3,F3,Ab3", "Cb3,Eb3,Gb3", "Bb2,Db3,F3"][(bar // 2) % 3], 4.6, 0.20)

    # ------------------------------------------------------------------
    # 2. Treble hook and bass fifths
    # ------------------------------------------------------------------
    t_baroque = Lane()
    t_konghou = Lane()

    for bar in range(0, 18, 4):
        b0 = M2 + bar * 4
        if b0 + 7.5 <= M2 + 71.5:
            t_baroque.seek(b0 + 2.0)
            for p, d, v in [
                ("F4", 0.75, 0.72),
                ("Ab4", 0.75, 0.74),
                ("C5", 1.5, 0.78),
                ("Bb4", 1.0, 0.72),
                ("G4", 1.5, 0.70),
            ]:
                t_baroque.add(p, d, v)
    for bar in range(1, 14, 2):
        b0 = M3 + bar * 5.5
        t_baroque.seek(b0 + 1.5)
        t_baroque.add(["C5", "D5", "Eb5", "G5", "F5", "Eb5", "C5"][bar // 2], 3.5, 0.62)
    for bar in range(0, 18, 4):
        b0 = M5 + bar * 4
        if b0 + 7.5 <= M5 + 71.5:
            t_baroque.seek(b0 + 2.0)
            for p, d, v in [
                ("F4", 0.75, 0.72),
                ("Ab4", 0.75, 0.74),
                ("C5", 1.5, 0.78),
                ("Bb4", 1.0, 0.72),
                ("G4", 1.5, 0.70),
            ]:
                t_baroque.add(p, d, v)

    gaita_dub = [
        [(0.0, 1.5, 0.68), (2.25, 1.1, 0.62)],
        [(0.0, 1.25, 0.66), (1.75, 0.75, 0.60), (2.75, 0.9, 0.64)],
        [(0.5, 1.25, 0.64), (2.0, 1.4, 0.68)],
        [(0.0, 1.0, 0.68), (1.5, 1.0, 0.62), (2.75, 1.0, 0.66)],
    ]
    for bar in range(12):
        b0 = M1 + bar * 4
        r = ["C2,G2", "Ab2,Eb3", "F2,C3", "G2,D3"][(bar // 2) % 4]
        for off, d, v in gaita_dub[bar % 4]:
            t_konghou.seek(b0 + off)
            t_konghou.add(r, d, v)
    for bar in range(0, 12, 2):
        t_konghou.seek(M4 + bar * 3)
        t_konghou.add(["Db2,Ab2", "Cb2,Gb2", "Bb2,F3"][(bar // 2) % 3], 4.8, 0.22)
    for bar in range(9):
        b0 = M6 + bar * 4
        r = ["C2,G2", "Ab2,Eb3", "F2,C3", "G2,D3"][(bar // 2) % 4]
        fade = 1.0 - max(0, bar - 4) * 0.14
        for off, d, v in gaita_dub[(bar + 1) % 4]:
            t_konghou.seek(b0 + off)
            t_konghou.add(r, d, round(v * 0.85 * fade, 2))

    # ------------------------------------------------------------------
    # 3. Eleven-step cascade and 2-step solo
    # ------------------------------------------------------------------
    t_santur = Lane()
    t_kamancheh = Lane()

    cell_a = ["Ab4", "C5", "Eb5", "G5", "Bb5", "G5", "Eb5", "C5", "D5", "Eb5", "C5"]
    acc_11 = [(0, 3, 6, 9), (0, 2, 5, 8), (0, 3, 5, 8), (0, 2, 4, 7, 9)]
    for bar in range(14):
        b0 = M3 + bar * 5.5
        rot = bar % 11
        grp = acc_11[bar % 4]
        for k in range(11):
            if bar % 4 == 3 and k in (3, 8):
                continue
            p = cell_a[(k + rot) % 11]
            acc = 0.78 if k in grp else 0.56
            dur = 0.46 if k in grp else 0.36
            t_santur.seek(b0 + k * 0.5)
            t_santur.add(p, dur, acc)
    for bar in range(0, 12, 2):
        t_santur.seek(M4 + bar * 3)
        t_santur.add(["Db4,F4,Ab4", "Ebb4,Gb4,Bb4", "Cb4,Eb4,Gb4"][(bar // 2) % 3], 4.8, 0.22)

    frisc_2s = [
        [
            (0.5, "F5", 1.0, 0.62),
            (1.75, "G5", 0.50, 0.60),
            (2.5, "Ab5", 1.25, 0.66),
            (4.5, "G5", 0.75, 0.62),
            (5.75, "F5", 1.5, 0.60),
        ],
        [
            (0.75, "G5", 1.0, 0.64),
            (2.0, "Bb5", 0.75, 0.66),
            (3.25, "Ab5", 1.25, 0.64),
            (5.0, "G5", 1.0, 0.62),
            (6.25, "Eb5", 1.0, 0.58),
        ],
        [
            (0.5, "Eb5", 1.25, 0.62),
            (2.0, "F5", 0.75, 0.64),
            (3.0, "G5", 1.50, 0.66),
            (5.0, "F5", 0.75, 0.62),
            (6.0, "C5", 1.25, 0.58),
        ],
        [
            (0.25, "C5", 1.0, 0.60),
            (1.5, "Eb5", 0.75, 0.64),
            (2.5, "G5", 1.25, 0.68),
            (4.25, "F5", 1.0, 0.64),
            (5.75, "D5", 1.5, 0.60),
        ],
    ]
    for si, start in enumerate((M2, M5)):
        for bar in range(0, 18, 2):
            b0 = start + bar * 4
            for off, p, d, v in frisc_2s[(bar // 2 + si) % 4]:
                t_kamancheh.seek(b0 + off)
                t_kamancheh.add(p, d, v)

    # ------------------------------------------------------------------
    # 4. Interlocking drums and rattles
    #    (Silent in M4 hushed Db-Phrygian Dub-Fog valley!)
    # ------------------------------------------------------------------
    t_ghatam = Lane()
    t_tombak = Lane()
    t_riq = Lane()
    t_kanjira = Lane()
    t_pakhawaj = Lane()

    tam_dub = [
        [(0.0, "C4", 0.45, 0.68), (1.5, "G4", 0.35, 0.62), (2.25, "Eb4", 0.45, 0.70)],
        [
            (0.0, "Ab3", 0.45, 0.66),
            (1.25, "Eb4", 0.35, 0.64),
            (2.5, "G4", 0.40, 0.68),
            (3.5, "C4", 0.35, 0.62),
        ],
        [(0.0, "F3", 0.45, 0.68), (1.75, "C4", 0.40, 0.66), (2.75, "Ab3", 0.40, 0.64)],
        [
            (0.0, "G3", 0.45, 0.68),
            (1.0, "D4", 0.35, 0.64),
            (2.0, "F4", 0.40, 0.70),
            (3.25, "D4", 0.35, 0.66),
        ],
    ]
    for bar in range(12):
        b0 = M1 + bar * 4
        for off, p, d, v in tam_dub[bar % 4]:
            t_ghatam.seek(b0 + off)
            t_ghatam.add(p, d, v)
    tam_2s = [
        [(0.5, "F4", 0.38, 0.66), (1.75, "C5", 0.35, 0.64), (2.75, "Ab4", 0.40, 0.66)],
        [
            (0.25, "G4", 0.38, 0.64),
            (1.5, "D5", 0.35, 0.66),
            (2.5, "Bb4", 0.38, 0.64),
            (3.5, "G4", 0.32, 0.62),
        ],
        [(0.5, "Eb4", 0.38, 0.66), (1.25, "Bb4", 0.35, 0.64), (2.5, "G4", 0.40, 0.68)],
        [
            (0.5, "C4", 0.38, 0.66),
            (1.75, "G4", 0.35, 0.66),
            (2.5, "Eb4", 0.35, 0.64),
            (3.25, "C5", 0.38, 0.68),
        ],
    ]
    for si, start in enumerate((M2, M5)):
        for bar in range(18):
            b0 = start + bar * 4
            for off, p, d, v in tam_2s[(bar + si) % 4]:
                t_ghatam.seek(b0 + off)
                t_ghatam.add(p, d, v)
    for bar in range(9):
        b0 = M6 + bar * 4
        fade = 1.0 - max(0, bar - 4) * 0.14
        t_ghatam.seek(b0)
        t_ghatam.add(["C4", "Ab3", "F3", "G3"][(bar // 2) % 4], 0.55, round(0.64 * fade, 2))

    tomb_2s = [
        [(1.0, "C3", 0.68), (2.0, "F3", 0.70), (3.0, "Ab3", 0.68)],
        [(0.75, "C3", 0.66), (1.75, "Ab3", 0.70), (2.75, "F3", 0.68), (3.5, "C3", 0.66)],
        [(1.0, "F3", 0.70), (2.25, "Ab3", 0.72), (3.25, "C3", 0.68)],
        [
            (0.5, "C3", 0.66),
            (1.25, "F3", 0.70),
            (2.25, "Ab3", 0.72),
            (3.0, "F3", 0.70),
            (3.5, "G3", 0.72),
        ],
    ]
    for si, start in enumerate((M2, M5)):
        for bar in range(18):
            b0 = start + bar * 4
            for off, p, v in tomb_2s[(bar + si) % 4]:
                t_tombak.seek(b0 + off)
                t_tombak.add(p, 0.24, v)

    riq_dub = [
        [(0.75, "G4", 0.60), (2.25, "C5", 0.64), (3.5, "Eb5", 0.62)],
        [(0.5, "C5", 0.62), (1.75, "Eb5", 0.64), (3.25, "G4", 0.62)],
        [(0.75, "Eb5", 0.62), (2.0, "G4", 0.60), (2.75, "C5", 0.66), (3.5, "Eb5", 0.64)],
        [(0.25, "G4", 0.60), (1.5, "C5", 0.64), (2.5, "Eb5", 0.66), (3.5, "G4", 0.64)],
    ]
    for bar in range(12):
        b0 = M1 + bar * 4
        for off, p, v in riq_dub[bar % 4]:
            t_riq.seek(b0 + off)
            t_riq.add(p, 0.18, v)
    riq_2s = [
        [(0.5, "F4", 0.62), (1.75, "C5", 0.66), (3.25, "Ab4", 0.64)],
        [(0.25, "C5", 0.64), (1.5, "Ab4", 0.64), (2.75, "F4", 0.66), (3.5, "C5", 0.66)],
        [(0.75, "Ab4", 0.64), (2.0, "C5", 0.68), (3.0, "F4", 0.64)],
        [(0.5, "F4", 0.64), (1.25, "Ab4", 0.62), (2.25, "C5", 0.68), (3.25, "Eb5", 0.68)],
    ]
    for si, start in enumerate((M2, M5)):
        for bar in range(18):
            b0 = start + bar * 4
            for off, p, v in riq_2s[(bar + si) % 4]:
                t_riq.seek(b0 + off)
                t_riq.add(p, 0.18, v)
    for bar in range(8):
        b0 = M6 + bar * 4
        fade = 1.0 - max(0, bar - 4) * 0.16
        t_riq.seek(b0 + (2.25 if bar % 2 == 0 else 1.75))
        t_riq.add("C5" if bar % 2 == 0 else "Eb5", 0.18, round(0.60 * fade, 2))

    kanj_2s = [
        [(0.75, "F2", 0.42, 0.72), (2.75, "C3", 0.38, 0.68)],
        [(0.5, "Ab2", 0.40, 0.70), (2.25, "F2", 0.42, 0.72), (3.25, "C3", 0.35, 0.68)],
        [(0.75, "F2", 0.42, 0.74), (1.75, "C3", 0.36, 0.68), (3.0, "G2", 0.38, 0.70)],
        [(0.25, "C3", 0.36, 0.68), (1.5, "F2", 0.42, 0.74), (2.75, "Ab2", 0.38, 0.72)],
    ]
    for si, start in enumerate((M2, M5)):
        for bar in range(18):
            b0 = start + bar * 4
            for off, p, d, v in kanj_2s[(bar + si) % 4]:
                t_kanjira.seek(b0 + off)
                t_kanjira.add(p, d, v)

    pakh_dub = [
        [(0.0, "C1", 0.90, 0.78)],
        [(0.0, "C1", 0.80, 0.78), (2.5, "G1", 0.65, 0.72)],
        [(0.0, "Ab1", 0.85, 0.76), (3.0, "G1", 0.55, 0.72)],
        [(0.0, "C1", 0.80, 0.80), (1.75, "F1", 0.55, 0.70), (3.0, "G1", 0.55, 0.74)],
    ]
    for bar in range(12):
        b0 = M1 + bar * 4
        for off, p, d, v in pakh_dub[bar % 4]:
            t_pakhawaj.seek(b0 + off)
            t_pakhawaj.add(p, d, v)
    pakh_2s = [
        [(0.0, "F1", 0.80, 0.78)],
        [(0.0, "F1", 0.75, 0.78), (2.25, "C2", 0.55, 0.72)],
        [(0.0, "Eb1", 0.80, 0.76), (2.75, "C2", 0.50, 0.72)],
        [(0.0, "F1", 0.75, 0.80), (1.5, "Ab1", 0.50, 0.72), (3.0, "C2", 0.55, 0.76)],
    ]
    for si, start in enumerate((M2, M5)):
        for bar in range(18):
            b0 = start + bar * 4
            for off, p, d, v in pakh_2s[(bar + si) % 4]:
                t_pakhawaj.seek(b0 + off)
                t_pakhawaj.add(p, d, v)
    for bar in range(8):
        fade = 1.0 - max(0, bar - 4) * 0.16
        t_pakhawaj.seek(M6 + bar * 4)
        t_pakhawaj.add("C1", 0.85, round(0.74 * fade, 2))

    # ------------------------------------------------------------------
    # 5. Sub-bass drops out in M3 and M4
    # ------------------------------------------------------------------
    t_sub = Lane()

    for bar in range(12):
        b0 = M1 + bar * 4
        r = ["C1", "Ab1", "F1", "G1"][(bar // 2) % 4]
        t_sub.seek(b0)
        t_sub.add(r, 1.5, 0.92)
        t_sub.seek(b0 + 2.25)
        t_sub.add(r, 1.25, 0.86)
    for si, start in enumerate((M2, M5)):
        for bar in range(18):
            b0 = start + bar * 4
            r = ["F1", "G1", "Eb1", "C1"][(bar // 2) % 4]
            r_hi = ["F2", "G2", "Eb2", "C2"][(bar // 2) % 4]
            t_sub.seek(b0)
            t_sub.add(r, 0.75, 0.92)
            if bar % 4 == 3:
                t_sub.seek(b0 + 1.25)
                t_sub.add(r_hi, 0.65, 0.84)
                t_sub.seek(b0 + 2.25)
                t_sub.add(r, 0.75, 0.88)
                t_sub.seek(b0 + 3.25)
                t_sub.add("G1" if si == 0 else "Bb1", 0.55, 0.82)
            elif bar % 2 == 1:
                t_sub.seek(b0 + 1.75)
                t_sub.add(r, 0.90, 0.88)
                t_sub.seek(b0 + 3.0)
                t_sub.add(r_hi, 0.65, 0.80)
            else:
                t_sub.seek(b0 + 1.5)
                t_sub.add(r, 1.0, 0.88)
                t_sub.seek(b0 + 3.0)
                t_sub.add(r, 0.75, 0.84)
    for bar in range(9):
        b0 = M6 + bar * 4
        r = ["C1", "Ab1", "F1", "G1"][(bar // 2) % 4]
        fade = 1.0 - max(0, bar - 4) * 0.14
        t_sub.seek(b0)
        t_sub.add(r, 1.5, round(0.90 * fade, 2))
        t_sub.seek(b0 + 2.25)
        t_sub.add(r, 1.25, round(0.82 * fade, 2))

    # ------------------------------------------------------------------
    # 6. The moving copy with SDE-3000 tails
    #    M1/M6: spacious Kingston dub flute calls on off-beat echo pockets
    #    M2b/M5b: dotted-eighth (0.75b) UK 2-step syncopated counterpoint riff
    #    M3: 5-against-11 (2.5b) polyrhythmic phasing melody over 11/8 cells
    #    M4: hushed Db-Phrygian long whistle notes
    # ------------------------------------------------------------------
    t_dubecho = Lane()
    m1_calls = [
        [(1.5, "G4", 0.65, 0.72), (2.5, "Eb4", 0.55, 0.68), (3.5, "C4", 0.45, 0.70)],
        [(2.0, "Ab4", 0.75, 0.74), (3.25, "G4", 0.60, 0.70)],
        [(1.5, "F4", 0.60, 0.72), (2.75, "D4", 0.55, 0.68), (3.5, "G4", 0.45, 0.74)],
    ]
    for bar in range(0, 12, 2):
        b0 = M1 + bar * 4
        for off, p_n, d_n, v_n in m1_calls[(bar // 2) % 3]:
            t_dubecho.seek(b0 + off)
            t_dubecho.add(p_n, d_n, v_n)

    # M2b: UK 2-step dotted-eighth (0.75b) syncopated counterpoint
    twostep_notes = ["C5", "Bb4", "Ab4", "G4", "F4", "Ab4", "Bb4", "C5", "Eb5", "D5"]
    pos = M2 + 32.0
    idx = 0
    while pos + 0.55 <= M2 + 71.0:
        t_dubecho.seek(pos)
        t_dubecho.add(twostep_notes[idx % len(twostep_notes)], 0.52, 0.78 if idx % 3 == 0 else 0.70)
        pos += 0.75 if (idx % 4 != 3) else 1.25
        idx += 1

    # Two passes of eleven calls, five eighths apart, fill ten bars of 11/8.
    # The dry call stays on the grid. The right-side copy gains a 32nd per call,
    # overtakes the left, then retraces the displacement with the phrase reversed.
    phrase = ("Eb5", "G4", "C5", "Ab4", "F5", "Bb4", "D5", "G4", "Eb5", "C5", "Ab4")
    pairs = []
    for step in range(2 * len(phrase)):
        degree = step if step < len(phrase) else 2 * len(phrase) - 1 - step
        onset = M3 + 2 * 5.5 + 0.75 + step * 2.5
        offset = (5 - degree) / 8
        note = phrase[degree]
        pairs.append((onset, note))
        t_dubecho.seek(onset + offset)
        t_dubecho.add(note, 0.76 if offset else 1.24, 0.70 if offset else 0.88)

    # M4: hushed Db-Phrygian dub-fog sighs
    for i, p_n in enumerate(["Ab4", "Gb4", "F4", "Db4"]):
        t_dubecho.seek(M4 + i * 9 + 2.0)
        t_dubecho.add(p_n, 3.2, 0.24)

    # M5b: climactic C-minor / harmonic-minor soaring SDE-3000 dub-solo cascade
    m5_climax = [
        "G5",
        "Eb5",
        "D5",
        "C5",
        "B4",
        "C5",
        "Eb5",
        "F5",
        "G5",
        "Ab5",
        "G5",
        "F5",
        "Eb5",
        "D5",
        "C5",
        "G4",
    ]
    pos = M5 + 24.0
    idx = 0
    while pos + 0.55 <= M5 + 71.0:
        t_dubecho.seek(pos)
        p_note = m5_climax[idx % len(m5_climax)]
        dur = 0.62 if idx % 4 == 0 else 0.44
        vel = 0.84 if idx % 4 == 0 else (0.76 if idx % 2 == 0 else 0.68)
        t_dubecho.add(p_note, dur, vel)
        pos += 0.75 if (idx % 5 != 4) else 1.00
        idx += 1

    # M6: fading dub echo calls stopping cleanly by beat 339
    for bar in range(0, 8, 2):
        b0 = M6 + bar * 4
        fade = max(0.36, 0.72 - bar * 0.06)
        for off, p_n, d_n, v_n in m1_calls[(bar // 2) % 3]:
            if b0 + off + d_n <= M6 + 34.0:
                t_dubecho.seek(b0 + off)
                t_dubecho.add(p_n, d_n, round(v_n * fade, 2))

    # Dry horn and flute to the left, silent in the Db interlude.
    t_barvar = Lane()
    # M1: twelve bars of dub stabs, shifted by a sixteenth after six bars.
    m1_pats = [
        [(0.75, "G4", 0.50, 0.78), (2.50, "Eb5", 0.75, 0.82)],
        [(0.25, "C5", 0.50, 0.76), (1.75, "Bb4", 0.50, 0.74), (3.25, "G4", 0.50, 0.80)],
        [(1.25, "Ab4", 0.75, 0.80), (2.75, "F5", 0.75, 0.84)],
        [(0.50, "D5", 0.50, 0.78), (2.00, "B4", 0.50, 0.74), (3.50, "G5", 0.40, 0.84)],
        [(1.50, "C5", 0.50, 0.82), (2.25, "Eb5", 0.50, 0.78), (3.00, "G5", 0.75, 0.86)],
        [(0.00, "F4", 0.75, 0.76), (1.75, "Ab4", 0.50, 0.78), (2.75, "C5", 0.75, 0.82)],
    ]
    for bar in range(12):
        b0 = M1 + bar * 4.0
        pat = m1_pats[bar % 6]
        shift = 0.25 if bar >= 6 else 0.0
        for off, pt, d, v in pat:
            t_barvar.seek(b0 + min(3.5, off + shift))
            t_barvar.add(pt, d, v if bar % 2 == 0 else v * 0.92)
    # M2: UK 2-step fills with fifth dyads.
    m2_scale = ["C5", "D5", "Eb5", "F5", "G5", "Ab5", "Bb5", "C6"]
    m2_dyads = ["C5,G5", "Eb5,Bb5", "F5,C6", "G5,D6", "Ab5,Eb6", "Bb5,F6"]
    m2_offs = [
        [0.50, 1.75, 3.25],
        [0.00, 1.25, 2.50, 3.50],
        [0.75, 2.25, 3.00],
        [0.25, 1.50, 2.75],
        [1.00, 2.00, 3.25],
        [0.50, 1.25, 2.75, 3.50],
    ]
    for bar in range(18):
        b0 = M2 + bar * 4.0
        offs = m2_offs[bar % 6]
        for j, off in enumerate(offs):
            t_barvar.seek(b0 + off)
            if j == 0 and bar >= 6 and bar % 2 == 0:
                pt = m2_dyads[(bar // 2) % len(m2_dyads)]
            else:
                pt = m2_scale[(bar * 3 + j * 2) % len(m2_scale)]
            t_barvar.add(pt, 0.42, 0.76 + 0.04 * ((bar + j) % 3))

    # Two bars on each side frame the chase with a 3+3+3+2 figure.
    def frame(bar: int) -> None:
        for j, pitch in enumerate(("F4,C5", "G4", "Ab4", "Eb5")):
            t_barvar.seek(M3 + bar * 5.5 + j * 1.5)
            t_barvar.add(pitch, 0.48, 0.74 - j * 0.04)

    frame(0)
    frame(1)
    for onset, note in pairs:
        t_barvar.seek(onset)
        t_barvar.add(note, 0.58, 0.80)
    frame(12)
    frame(13)
    # M5: inverted UK 2-step turnaround and C harmonic minor stabs.
    m5_stabs = ["B4,F5", "G5,D6", "Ab5,Eb6", "B5,D6"]
    for bar in range(18):
        b0 = M5 + bar * 4.0
        offs = m2_offs[(bar + 3) % 6]
        for j, off in enumerate(offs):
            t_barvar.seek(b0 + off)
            if j == len(offs) - 1 and bar % 3 == 2:
                pt = m5_stabs[(bar // 3) % len(m5_stabs)]
            else:
                pt = m2_scale[(len(m2_scale) - 1 - (bar * 2 + j)) % len(m2_scale)]
            t_barvar.add(pt, 0.45, 0.78 + 0.03 * ((bar + j) % 3))
    # M6 (305..353b, 4/4 @ 70 bpm): fading dub coda resolving cleanly by beat 341
    for bar in range(9):
        b0 = M6 + bar * 4.0
        pat = m1_pats[(bar + 2) % 6]
        fade = max(0.42, 0.80 - 0.04 * bar)
        for off, pt, d, _ in pat:
            if b0 + off + d > END - 11.0:
                break
            t_barvar.seek(b0 + off)
            t_barvar.add(pt, d, fade)

    return {
        "meta": {
            "title": "C-Minor Dub — The Early Echo",
            "artist": "chirpers",
            "album": "Demo Tape",
            "track": 7,
            "year": 2026,
        },
        "about": (
            "Demo Tape t7 v52 on z150 pin 491252fc. The Early Echo: two passes of an "
            "eleven-note phrase cross the 11/8 grid in five-eighth steps. The echoed "
            "right side overtakes the dry left, then falls behind on the way back. "
            "All fifteen Chamorro, Makonde and Selkup modes with five Makonde gains."
        ),
        "event_stable": True,
        "tempo": [
            {"at": f"{M1}b", "bpm": 70, "meter": "4/4"},
            {"at": f"{M2}b", "bpm": 140, "meter": "4/4"},
            {"at": f"{M3}b", "bpm": 116, "meter": "11/8"},
            {"at": f"{M4}b", "bpm": 74, "meter": "3/4"},
            {"at": f"{M5}b", "bpm": 140, "meter": "4/4"},
            {"at": f"{M6}b", "bpm": 70, "meter": "4/4"},
        ],
        "tracks": [
            {
                "name": "dub-makonde-dimbila-chamorro-belembao",
                "pan": -0.22,
                "gain": "-4.2dB",
                "auto": {
                    "sw": {
                        "points": pts_list(
                            [(0, 0.14), (105, 0.88), (210, 0.16), (315, 0.88), (END, 0.20)]
                        )
                    }
                },
                "patch": {
                    "extends": "makonde-dimbila",
                    "synth": {
                        "layers": [
                            _MK("dimbila", 0.54, 0.30, 0.54, 0.46, auto_src="auto.sw"),
                            _CM("belembao", 0.46, 0.56, 0.56, 0.58),
                        ],
                        "amp": "a=3ms d=175ms s=0.74 r=165ms",
                    },
                },
                "score": t_g1.finish(),
            },
            {
                "name": "dub-makonde-chipekwa-selkup-parang",
                "pan": 0.22,
                "gain": "-4.2dB",
                "auto": {
                    "sw": {
                        "points": pts_list(
                            [(0, 0.16), (110, 0.86), (220, 0.18), (330, 0.88), (END, 0.18)]
                        )
                    }
                },
                "patch": {
                    "extends": "makonde-chipekwa",
                    "synth": {
                        "layers": [
                            _MK("chipekwa", 0.54, 0.30, 0.54, 0.46, auto_src="auto.sw"),
                            _SK("parang", 0.46, 0.56, 0.54, 0.58),
                        ],
                        "amp": "a=3ms d=175ms s=0.74 r=165ms",
                    },
                },
                "score": t_g2.finish(),
            },
            {
                "name": "dub-makonde-mkulungwa-chamorro-piao",
                "pan": -0.34,
                "gain": "-4.4dB",
                "patch": {
                    "extends": "makonde-mkulungwa",
                    "synth": {
                        "layers": [
                            _MK("mkulungwa", 0.54, 0.56, 0.56, 0.46),
                            _CM("piao", 0.46, 0.56, 0.54, 0.58),
                        ],
                        "amp": "a=3ms d=175ms s=0.74 r=165ms",
                    },
                },
                "score": t_g3.finish(),
            },
            {
                "name": "dub-makonde-njuga-selkup-shur",
                "pan": 0.34,
                "gain": "-4.4dB",
                "auto": {
                    "sw": {"points": pts_list([(0, 0.14), (140, 0.88), (280, 0.84), (END, 0.22)])}
                },
                "patch": {
                    "extends": "makonde-njuga",
                    "synth": {
                        "layers": [
                            _MK("njuga", 0.54, 0.56, 0.54, 0.44, auto_src="auto.sw"),
                            _SK("shur", 0.46, 0.56, 0.54, 0.58),
                        ],
                        "amp": "a=4ms d=180ms s=0.76 r=170ms",
                    },
                },
                "score": t_g4.finish(),
            },
            {
                "name": "dub-selkup-parang-chamorro-belembao",
                "pan": -0.26,
                "gain": "-3.2dB",
                "patch": {
                    "synth": {
                        "layers": [
                            _SK("parang", 0.54, 0.56, 0.54, 0.58),
                            _CM("belembao", 0.46, 0.56, 0.54, 0.58),
                        ],
                        "amp": "a=6ms d=185ms s=0.78 r=175ms",
                    },
                },
                "score": t_baroque.finish(),
            },
            {
                "name": "dub-makonde-lipiko-chamorro-haggan-selkup-pyngyr",
                "pan": 0.0,
                "gain": "+0.0dB",
                "patch": {
                    "extends": "makonde-lipiko",
                    "synth": {
                        "layers": [
                            _MK("lipiko", 0.52, 0.52, 0.58, 0.46),
                            _CM("haggan", 0.42, 0.52, 0.56, 0.58),
                            _SK("pyngyr", 0.40, 0.52, 0.56, 0.58),
                        ],
                        "amp": "a=3ms d=180ms s=0.74 r=170ms",
                    },
                },
                "score": t_konghou.finish(),
            },
            {
                "name": "dub-makonde-chipekwa-chamorro-kaskabet-cascade",
                "pan": 0.28,
                "gain": "-1.0dB",
                "auto": {
                    "sw": {"points": pts_list([(0, 0.14), (140, 0.88), (260, 0.22), (END, 0.18)])}
                },
                "patch": {
                    "extends": "makonde-chipekwa",
                    "synth": {
                        "layers": [
                            _MK("chipekwa", 0.54, 0.56, 0.54, 0.44, auto_src="auto.sw"),
                            _CM("kaskabet", 0.46, 0.56, 0.56, 0.58),
                        ],
                        "amp": "a=3ms d=180ms s=0.74 r=170ms",
                    },
                },
                "score": t_santur.finish(),
            },
            {
                "name": "twostep-makonde-dimbila-selkup-shur-solo",
                "pan": -0.32,
                "gain": "-0.4dB",
                "auto": {
                    "sw": {"points": pts_list([(0, 0.12), (140, 0.88), (280, 0.84), (END, 0.20)])}
                },
                "patch": {
                    "extends": "makonde-dimbila",
                    "synth": {
                        "layers": [
                            _MK("dimbila", 0.54, 0.54, 0.56, 0.46, auto_src="auto.sw"),
                            _SK("shur", 0.48, 0.56, 0.56, 0.58),
                        ],
                        "amp": "a=3ms d=175ms s=0.74 r=165ms",
                    },
                },
                "score": t_kamancheh.finish(),
            },
            {
                "name": "dub-makonde-lipiko-chamorro-haggan",
                "pan": -0.36,
                "gain": "+0.8dB",
                "patch": {
                    "extends": "makonde-lipiko",
                    "synth": {
                        "layers": [
                            _MK("lipiko", 0.54, 0.54, 0.58, 0.46),
                            _CM("haggan", 0.46, 0.54, 0.56, 0.58),
                        ],
                        "amp": "a=2ms d=175ms s=0.72 r=160ms",
                    },
                },
                "score": t_ghatam.finish(),
            },
            {
                "name": "dub-makonde-mkulungwa-selkup-tyldy",
                "pan": 0.36,
                "gain": "-2.0dB",
                "patch": {
                    "extends": "makonde-mkulungwa",
                    "synth": {
                        "layers": [
                            _MK("mkulungwa", 0.54, 0.54, 0.56, 0.46),
                            _SK("tyldy", 0.46, 0.54, 0.58, 0.58),
                        ],
                        "amp": "a=2ms d=175ms s=0.72 r=160ms",
                    },
                },
                "score": t_tombak.finish(),
            },
            {
                "name": "dub-chamorro-kaskabet-selkup-taz-shimmer",
                "pan": -0.42,
                "gain": "+3.6dB",
                "patch": {
                    "synth": {
                        "layers": [
                            _CM("kaskabet", 0.54, 0.56, 0.56, 0.58),
                            _SK("taz", 0.46, 0.56, 0.56, 0.58),
                        ],
                        "amp": "a=2ms d=170ms s=0.72 r=160ms",
                    },
                },
                "score": t_riq.finish(),
            },
            {
                "name": "dub-chamorro-kulu-selkup-pyngyr",
                "pan": 0.42,
                "gain": "+1.8dB",
                "patch": {
                    "synth": {
                        "layers": [
                            _CM("kulu", 0.54, 0.54, 0.56, 0.58),
                            _SK("pyngyr", 0.46, 0.54, 0.56, 0.58),
                        ],
                        "amp": "a=2ms d=175ms s=0.72 r=160ms",
                    },
                },
                "score": t_kanjira.finish(),
            },
            {
                "name": "dub-chamorro-haggan-selkup-pyngyr",
                "pan": 0.0,
                "gain": "-3.8dB",
                "patch": {
                    "synth": {
                        "layers": [
                            _CM("haggan", 0.56, 0.52, 0.54, 0.58),
                            _SK("pyngyr", 0.48, 0.54, 0.54, 0.58),
                        ],
                        "amp": "a=2ms d=175ms s=0.72 r=160ms",
                    },
                },
                "score": t_pakhawaj.finish(),
            },
            {
                "name": "dub-sub-chamorro-haggan-selkup-pyngyr",
                "pan": 0.0,
                "gain": "-3.2dB",
                "patch": {
                    "synth": {
                        "layers": [
                            {"type": "osc", "wave": "sine", "level": 0.70},
                            {
                                "type": "ebass",
                                "level": 0.45,
                                "ebass": {"kind": "pbass", "tone": 0.34, "growl": 0.14},
                            },
                            _CM("haggan", 0.34, 0.52, 0.50, 0.58),
                            _SK("pyngyr", 0.34, 0.52, 0.50, 0.58),
                        ],
                        "amp": "a=3ms d=180ms s=0.72 r=150ms",
                    },
                },
                "score": t_sub.finish(),
            },
            {
                "name": "dub-sde3000-makonde-njuga-chamorro-piao-selkup-shur",
                "pan": 0.62,
                "gain": "+3.2dB",
                "auto": {
                    "sw": {
                        "points": pts_list(
                            [
                                (0, 0.30),
                                (84, 0.76),
                                (168, 0.82),
                                (252, 0.28),
                                (308, 0.76),
                                (END, 0.34),
                            ]
                        )
                    }
                },
                "patch": {
                    "extends": "makonde-njuga",
                    "synth": {
                        "layers": [
                            _MK("njuga", 0.52, 0.56, 0.54, 0.44, auto_src="auto.sw"),
                            _CM("piao", 0.46, 0.56, 0.54, 0.58),
                            _SK("shur", 0.42, 0.56, 0.52, 0.58),
                        ],
                        "amp": "a=4ms d=170ms s=0.76 r=160ms",
                    },
                },
                "fx": [
                    (
                        "echobox kind=sde3000 time=0.39 feedback=0.44 mod_depth=0.16 "
                        "tone=0.58 spread=0.72 mix=0.29"
                    ),
                ],
                "score": t_dubecho.finish(),
            },
            {
                "name": "dub-call-makonde-chipekwa-chamorro-piao-selkup-parang",
                "pan": -0.62,
                "gain": "+0.8dB",
                "patch": {
                    "extends": "makonde-chipekwa",
                    "synth": {
                        "layers": [
                            _MK("chipekwa", 0.52, 0.58, 0.54, 0.46),
                            _CM("piao", 0.44, 0.56, 0.54, 0.58),
                            _SK("parang", 0.40, 0.56, 0.54, 0.58),
                        ],
                        "amp": "a=4ms d=175ms s=0.76 r=165ms",
                    },
                },
                "score": t_barvar.finish(),
            },
        ],
        "master": {
            "gain": "0.0dB",
            "fx": [
                "gain gain=-1.8dB",
                "filter kind=hp cutoff=30Hz",
                "filter kind=lowshelf cutoff=145Hz gain=+8.2dB",
                "filter kind=peak cutoff=230Hz q=0.90 gain=-2.8dB",
                "filter kind=peak cutoff=1850Hz q=0.75 gain=-2.0dB",
                "filter kind=highshelf cutoff=5400Hz gain=-5.4dB",
                "limiter ceiling=-1.2dB",
            ],
        },
    }


def main() -> None:
    song = build_song()
    text = json.dumps(song, indent=2) + "\n"
    out_p = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else OUT
    out_p.write_text(text)
    print(f"Wrote {OUT} ({len(text)} bytes, {END} beats, {len(song['tracks'])} tracks)")


if __name__ == "__main__":
    main()
