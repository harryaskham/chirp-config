#!/usr/bin/env python3
"""F# Lydian Canopy — The Vanishing Downbeat, Demo Tape t3 v66 (live z150).

A low drum and an echoed whistle meet every 35 eighths in the 7/8 section.
On the inner five meetings both players leave the common attack to the echo.
"""

from __future__ import annotations

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "songs" / "chirpers14-t3.yaml"

B_S1 = 0
B_S2 = B_S1 + 12 * 5
B_S3 = B_S2 + 40 * 4
B_S4 = B_S3 + 32 * 7 // 2
B_S5 = B_S4 + 6 * 5
B_S6 = B_S5 + 12 * 4
B_END = B_S6 + 6 * 5


def fmt(x: float) -> str:
    if abs(x - round(x)) < 1e-6:
        return str(int(round(x)))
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

    def finish(self, end: float = B_END) -> str:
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
    lyd_ch = ["F#3,A#3,C#4,E#4", "G#3,B#3,D#4,F#4", "D#3,F#3,A#3,C#4", "C#3,E#3,G#3,B#3"]
    alyd_ch = ["A3,C#4,E4,G#4", "B3,D#4,F#4,A4", "F#3,A3,C#4,E4", "E3,G#3,B3,D#4"]

    # ------------------------------------------------------------------
    # 1. Canopy chords and double-time leads
    # ------------------------------------------------------------------
    t_g1 = Lane()
    t_g2 = Lane()
    t_g3 = Lane()
    t_g4 = Lane()

    for bar in range(0, 12, 2):
        b0 = B_S1 + bar * 5
        t_g1.seek(b0)
        t_g1.add(lyd_ch[(bar // 2) % 4], 9.2, 0.70 if bar < 6 else 0.76)
    for bar in range(6):
        t_g1.seek(B_S4 + bar * 5)
        t_g1.add(lyd_ch[bar % 4], 4.2, 0.24)
    t_g1.seek(B_S6)
    t_g1.add("F#3,A#3,C#4,E#4", 25.0, 0.44)

    for bar in range(18, 30):
        b0 = B_S2 + bar * 4
        t_g2.seek(b0)
        t_g2.add(lyd_ch[(bar // 2) % 4], 1.75, 0.74)
        t_g2.seek(b0 + 2.5)
        t_g2.add(lyd_ch[(bar // 2) % 4], 1.25, 0.66)
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        t_g2.seek(b0)
        t_g2.add(alyd_ch[(bar // 2) % 4], 1.5, 0.72)
        t_g2.seek(b0 + 2.0)
        t_g2.add(alyd_ch[(bar // 2) % 4], 1.25, 0.64)
    for bar in range(0, 6, 2):
        t_g2.seek(B_S4 + bar * 5)
        t_g2.add(lyd_ch[bar % 4], 8.0, 0.22)

    dnb_lead = [
        ("C#5", 1.25, 0.86),
        ("D#5", 0.75, 0.80),
        ("F#5", 1.50, 0.88),
        ("E#5", 0.50, 0.78),
        ("C#5", 1.25, 0.84),
        ("B#4", 0.75, 0.78),
        ("A#4", 2.00, 0.82),
        ("G#4", 1.25, 0.84),
        ("A#4", 0.75, 0.78),
        ("C#5", 1.50, 0.88),
        ("D#5", 0.50, 0.82),
        ("C#5", 1.25, 0.86),
        ("A#4", 0.75, 0.80),
        ("F#4", 2.00, 0.84),
    ]
    for rep in range(4):
        t_g3.seek(B_S2 + rep * 16)
        for p, d, v in dnb_lead:
            t_g3.add(p, d, v)
    for rep in range(2):
        t_g3.seek(B_S2 + 120 + rep * 16)
        for p, d, v in dnb_lead:
            t_g3.add(p, d, v)
    for rep in range(3):
        t_g3.seek(B_S5 + rep * 16)
        for p, d, v in dnb_lead:
            t_g3.add(p, d, v)

    for bar in range(40):
        b0 = B_S2 + bar * 4
        ch = lyd_ch[(bar // 2) % 4]
        t_g4.seek(b0)
        if 18 <= bar < 30:
            t_g4.add(ch, 3.6, 0.58)
        else:
            t_g4.add(ch, 1.5, 0.76)
            t_g4.seek(b0 + 2.25)
            t_g4.add(ch, 1.25, 0.68)
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        r = ["A2,E3", "B2,F#3", "F#2,C#3", "E2,B2"][(bar // 2) % 4]
        t_g4.seek(b0 + 0.75)
        t_g4.add(r, 0.50, 0.72)
        t_g4.seek(b0 + 2.25)
        t_g4.add(r, 0.50, 0.68)
    for bar in range(12):
        b0 = B_S5 + bar * 4
        ch = lyd_ch[(bar // 2) % 4]
        t_g4.seek(b0)
        t_g4.add(ch, 1.5, 0.78)
        t_g4.seek(b0 + 2.25)
        t_g4.add(ch, 1.25, 0.70)

    # ------------------------------------------------------------------
    # 2. Counterpoint and broken fifths
    # ------------------------------------------------------------------
    t_baroque = Lane()
    t_paraguay = Lane()
    t_konghou = Lane()
    t_saung = Lane()
    t_clarsach = Lane()

    canopy_phrase = [
        ("F#4", 2.0, 0.72),
        ("A#4", 1.5, 0.74),
        ("C#5", 1.5, 0.78),
        ("B#4", 2.0, 0.72),
        ("A#4", 1.5, 0.70),
        ("G#4", 1.5, 0.68),
        ("F#4", 2.5, 0.74),
        ("E#4", 1.0, 0.66),
        ("C#4", 1.5, 0.68),
        ("D#4", 2.0, 0.70),
        ("F#4", 3.0, 0.74),
    ]
    for rep in range(3):
        t_baroque.seek(B_S1 + rep * 20)
        for p, d, v in canopy_phrase:
            t_baroque.add(p, d, v)
    t_baroque.seek(B_S6)
    for p, d, v in [
        ("F#4", 5.0, 0.54),
        ("A#4", 4.0, 0.50),
        ("C#5", 5.0, 0.48),
        ("A#4", 4.0, 0.44),
        ("F#4", 7.0, 0.40),
    ]:
        t_baroque.add(p, d, v)

    gallop_78_bank = [
        [
            ("A3", 0.75, 0.76),
            ("B3", 0.75, 0.72),
            ("C#4", 1.0, 0.80),
            ("D#4", 1.0, 0.82),
            ("E4", 0.75, 0.80),
            ("D#4", 0.75, 0.74),
            ("C#4", 1.0, 0.76),
            ("A3", 1.0, 0.72),
            ("B3", 0.75, 0.74),
            ("C#4", 0.75, 0.76),
            ("E4", 1.0, 0.82),
            ("F#4", 1.0, 0.84),
            ("E4", 0.75, 0.78),
            ("C#4", 0.75, 0.74),
            ("A3", 2.0, 0.76),
        ],
        [
            ("A3", 1.0, 0.78),
            ("C#4", 0.50, 0.72),
            ("E4", 1.0, 0.82),
            ("F#4", 1.0, 0.84),
            ("E4", 0.50, 0.76),
            ("D#4", 1.0, 0.78),
            ("B3", 1.0, 0.74),
            ("C#4", 1.0, 0.76),
            ("E4", 0.75, 0.80),
            ("F#4", 0.75, 0.82),
            ("G#4", 1.0, 0.84),
            ("E4", 1.0, 0.80),
            ("D#4", 0.75, 0.76),
            ("B3", 0.75, 0.74),
            ("A3", 2.0, 0.78),
        ],
        [
            ("F#3", 0.75, 0.76),
            ("A3", 0.75, 0.74),
            ("B3", 1.0, 0.78),
            ("C#4", 1.0, 0.80),
            ("E4", 1.0, 0.82),
            ("C#4", 0.50, 0.74),
            ("B3", 1.0, 0.76),
            ("A3", 1.0, 0.74),
            ("C#4", 0.75, 0.78),
            ("D#4", 0.75, 0.80),
            ("F#4", 1.0, 0.84),
            ("E4", 1.0, 0.80),
            ("C#4", 1.0, 0.76),
            ("B3", 0.50, 0.74),
            ("A3", 2.0, 0.78),
        ],
        [
            ("A3", 0.50, 0.76),
            ("B3", 1.0, 0.78),
            ("C#4", 1.0, 0.80),
            ("E4", 1.0, 0.84),
            ("F#4", 0.75, 0.84),
            ("G#4", 0.75, 0.86),
            ("E4", 1.0, 0.80),
            ("D#4", 1.0, 0.78),
            ("C#4", 0.75, 0.76),
            ("E4", 0.75, 0.82),
            ("F#4", 1.0, 0.84),
            ("D#4", 1.0, 0.80),
            ("C#4", 0.75, 0.76),
            ("B3", 0.75, 0.74),
            ("A3", 2.0, 0.80),
        ],
    ]
    for rep in range(8):
        t_paraguay.seek(B_S3 + rep * 14)
        for p, d, v in gallop_78_bank[rep % 4]:
            t_paraguay.add(p, d, v)

    for bar in range(0, 12, 2):
        t_konghou.seek(B_S1 + bar * 5)
        t_konghou.add(["F#2,C#3", "G#2,D#3", "D#2,A#2", "C#2,G#2"][(bar // 2) % 4], 9.2, 0.66)
    for bar in range(6):
        t_konghou.seek(B_S4 + bar * 5)
        t_konghou.add(["F#2,C#3", "G#2,D#3", "D#2,A#2", "C#2,G#2"][bar % 4], 4.4, 0.22)
    t_konghou.seek(B_S6)
    t_konghou.add("F#2,C#3", 25.0, 0.42)

    saung_ht = [
        [("F#4", 2.0, 0.64), ("A#4", 2.0, 0.66), ("C#5", 2.0, 0.68), ("G#4", 2.0, 0.62)],
        [("B#4", 1.5, 0.68), ("C#5", 2.0, 0.70), ("D#5", 2.5, 0.68), ("A#4", 2.0, 0.64)],
        [("G#4", 2.0, 0.64), ("A#4", 1.5, 0.66), ("B#4", 2.5, 0.70), ("F#4", 2.0, 0.62)],
    ]
    for idx, bar in enumerate(range(18, 30, 2)):
        t_saung.seek(B_S2 + bar * 4)
        for p, d, v in saung_ht[idx % 3]:
            t_saung.add(p, d, v)
    saung_78 = [
        [
            ("E4", 1.0, 0.64),
            ("F#4", 0.75, 0.66),
            ("A4", 1.75, 0.70),
            ("G#4", 1.5, 0.64),
            ("E4", 2.0, 0.62),
        ],
        [
            ("A4", 1.0, 0.66),
            ("B4", 0.75, 0.68),
            ("C#5", 1.75, 0.72),
            ("B4", 1.5, 0.66),
            ("F#4", 2.0, 0.64),
        ],
    ]
    for idx, bar in enumerate(range(1, 32, 4)):
        b0 = B_S3 + bar * 3.5
        t_saung.seek(b0)
        for p, d, v in saung_78[idx % 2]:
            t_saung.add(p, d, v)
    for bar in range(0, 6, 2):
        t_saung.seek(B_S4 + bar * 5 + 1.5)
        t_saung.add(["C#5", "A#4", "F#4"][bar // 2], 7.5, 0.24)

    for bar in range(0, 12, 2):
        t_clarsach.seek(B_S1 + bar * 5)
        t_clarsach.add(
            ["F#3,C#4,F#4", "G#3,D#4,B#4", "D#3,A#3,F#4", "C#3,G#3,E#4"][(bar // 2) % 4], 8.8, 0.54
        )
    for bar in range(0, 6, 3):
        t_clarsach.seek(B_S4 + bar * 5)
        t_clarsach.add(["F#3,C#4", "D#3,A#3"][bar // 3], 14.0, 0.22)
    t_clarsach.seek(B_S6)
    t_clarsach.add("F#3,C#4,F#4", 25.0, 0.38)

    # ------------------------------------------------------------------
    # 3. Cascades, shadow drum and long pitches
    # ------------------------------------------------------------------
    t_santur = Lane()
    t_kamancheh = Lane()
    t_rebab = Lane()
    t_tanbur = Lane()
    t_cumbus = Lane()

    for bar in range(12):
        b0 = B_S1 + bar * 5
        arp = [
            ["F#4", "A#4", "C#5", "E#5", "C#5"],
            ["G#4", "B#4", "D#5", "F#5", "D#5"],
            ["D#4", "F#4", "A#4", "C#5", "A#4"],
            ["C#4", "E#4", "G#4", "B#4", "G#4"],
        ][bar % 4]
        for i, p in enumerate(arp):
            t_santur.seek(b0 + i)
            t_santur.add(p, 0.85, 0.66 if i == 0 else 0.56)
    sep_offs = [
        [(0.0, 0, 0.62, 0.70), (0.75, 1, 0.58, 0.58), (1.75, 2, 0.62, 0.64), (2.50, 3, 0.68, 0.62)],
        [
            (0.0, 0, 0.46, 0.68),
            (0.50, 2, 0.50, 0.60),
            (1.25, 1, 0.55, 0.60),
            (2.00, 3, 0.60, 0.66),
            (2.75, 2, 0.55, 0.60),
        ],
        [
            (0.25, 1, 0.55, 0.64),
            (1.00, 2, 0.60, 0.66),
            (1.75, 3, 0.60, 0.68),
            (2.50, 0, 0.68, 0.64),
        ],
        [
            (0.0, 3, 0.55, 0.70),
            (0.75, 2, 0.55, 0.62),
            (1.50, 1, 0.55, 0.62),
            (2.25, 2, 0.50, 0.64),
            (2.75, 3, 0.60, 0.68),
        ],
    ]
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        arp = [
            ["A4", "C#5", "E5", "G#5"],
            ["B4", "D#5", "F#5", "A5"],
            ["F#4", "A4", "C#5", "E5"],
            ["E4", "G#4", "B4", "D#5"],
        ][(bar // 2) % 4]
        for off, idx, d, v in sep_offs[bar % 4]:
            t_santur.seek(b0 + off)
            t_santur.add(arp[idx], d, v)
    # S4 hushed 5/4 F# Lydian canopy bell counter-dialogue (bars 0..5)
    s4_bells = [
        [(1.5, "C#5", 0.70, 0.42), (3.5, "B#4", 0.90, 0.44)],
        [(2.0, "A#4", 0.75, 0.40), (4.0, "F#5", 0.85, 0.44)],
        [(1.5, "G#4", 0.70, 0.42), (3.0, "D#5", 0.95, 0.44)],
    ]
    for bar in range(6):
        b0 = B_S4 + bar * 5
        for off, p, d, v in s4_bells[bar % 3]:
            t_santur.seek(b0 + off)
            t_santur.add(p, d, v)

    frisc_dnb = [
        [
            (0.0, "F#5", 1.5, 0.66),
            (1.75, "G#5", 0.50, 0.62),
            (2.5, "A#5", 1.25, 0.70),
            (4.0, "B#5", 1.50, 0.72),
            (5.75, "C#6", 1.50, 0.68),
        ],
        [
            (0.0, "G#5", 1.25, 0.66),
            (1.5, "A#5", 0.75, 0.64),
            (2.5, "B#5", 1.50, 0.70),
            (4.25, "A#5", 1.00, 0.66),
            (5.5, "F#5", 1.75, 0.64),
        ],
        [
            (0.0, "D#5", 1.50, 0.64),
            (1.75, "F#5", 0.75, 0.68),
            (2.75, "A#5", 1.25, 0.70),
            (4.25, "G#5", 1.25, 0.66),
            (5.75, "D#5", 1.50, 0.62),
        ],
        [
            (0.0, "C#5", 1.25, 0.66),
            (1.5, "E#5", 0.75, 0.68),
            (2.5, "G#5", 1.50, 0.72),
            (4.25, "F#5", 1.25, 0.68),
            (5.75, "C#5", 1.50, 0.64),
        ],
    ]
    for bar in range(0, 40, 2):
        if 18 <= bar < 30:
            continue
        b0 = B_S2 + bar * 4
        for off, p, d, v in frisc_dnb[(bar // 2) % 4]:
            t_kamancheh.seek(b0 + off)
            t_kamancheh.add(p, d, v)
    s5_lift = [
        [
            (0.0, "A#5", 1.25, 0.72),
            (1.5, "B#5", 0.75, 0.70),
            (2.5, "C#6", 1.50, 0.74),
            (4.25, "D#6", 1.25, 0.72),
            (5.75, "C#6", 1.50, 0.70),
        ],
        [
            (0.0, "B#5", 1.25, 0.70),
            (1.5, "A#5", 0.75, 0.68),
            (2.5, "G#5", 1.50, 0.72),
            (4.25, "F#5", 1.50, 0.70),
            (6.0, "A#5", 1.25, 0.68),
        ],
    ]
    for bar in range(0, 12, 2):
        b0 = B_S5 + bar * 4
        phrase = s5_lift[(bar - 8) // 2] if bar >= 8 else frisc_dnb[(bar // 2) % 4]
        for off, p, d, v in phrase:
            t_kamancheh.seek(b0 + off)
            t_kamancheh.add(p, d, min(0.76, v + 0.03))

    # In 5/4 the low drum starts a half-beat ahead of each high call.
    # Two quieter rebounds close the distance to the next bar.
    for bar in range(12):
        onset = B_S1 + bar * 5 + (2.0 if bar % 2 == 0 else 2.75)
        root = ("F#3", "G#3", "D#3", "C#3")[bar % 4]
        t_rebab.seek(onset)
        t_rebab.add(root, 0.42, 0.60)
        if bar % 3 != 2:
            for delay, velocity in ((0.875, 0.42), (1.25, 0.30)):
                t_rebab.seek(onset + delay)
                t_rebab.add("C#4", 0.18, velocity)

    # In 7/8 both cycles begin on the downbeat. Keep time through the missing attacks.
    span = 2 * (B_S4 - B_S3)
    meetings = range(0, span, 5 * 7)
    gaps = set(meetings[1:-1])
    for tick in range(0, span, 7):
        if tick in gaps:
            continue
        t_rebab.seek(B_S3 + tick / 2)
        root = ("A3", "B3", "F#3", "E3")[(tick // 14) % 4]
        t_rebab.add(root, 0.68, 0.86 if tick in meetings else 0.66)
    for bar in range(0, 6, 3):
        t_rebab.seek(B_S4 + bar * 5 + 1.0)
        t_rebab.add(["A#4", "G#4"][bar // 3], 13.0, 0.24)
    t_rebab.seek(B_S6)
    t_rebab.add("F#4", 25.0, 0.38)

    for bar in range(0, 12, 4):
        t_tanbur.seek(B_S1 + bar * 5 + 1.0)
        t_tanbur.add(["A#4,C#5", "B#4,D#5", "F#4,A#4"][bar // 4], 16.0, 0.44)
    for bar in range(0, 32, 4):
        t_tanbur.seek(B_S3 + bar * 3.5)
        t_tanbur.add(["C#5,E5", "D#5,F#5", "A4,C#5", "G#4,B4"][(bar // 4) % 4], 12.5, 0.48)

    jarana_4 = [
        [
            (0.25, "F#4", 0.35, 0.68),
            (1.25, "A#4", 0.35, 0.66),
            (2.0, "C#5", 0.40, 0.72),
            (3.25, "B#4", 0.35, 0.66),
        ],
        [
            (0.0, "G#4", 0.35, 0.68),
            (0.75, "B#4", 0.35, 0.66),
            (1.75, "D#5", 0.40, 0.72),
            (2.75, "C#5", 0.35, 0.68),
            (3.5, "A#4", 0.30, 0.64),
        ],
        [
            (0.25, "D#4", 0.35, 0.68),
            (1.0, "F#4", 0.35, 0.66),
            (2.25, "A#4", 0.40, 0.70),
            (3.0, "C#5", 0.40, 0.72),
        ],
        [
            (0.0, "C#4", 0.35, 0.68),
            (0.75, "E#4", 0.35, 0.66),
            (1.5, "G#4", 0.35, 0.68),
            (2.5, "B#4", 0.35, 0.70),
            (3.25, "C#5", 0.40, 0.74),
        ],
    ]
    for bar in range(40):
        if 18 <= bar < 30:
            continue
        b0 = B_S2 + bar * 4
        for off, p, d, v in jarana_4[bar % 4]:
            t_cumbus.seek(b0 + off)
            t_cumbus.add(p, d, v)
    cana_78 = [
        [(0.50, 0, 0.36, 0.66), (1.25, 1, 0.34, 0.64), (2.25, 2, 0.38, 0.68)],
        [
            (0.25, 1, 0.36, 0.66),
            (1.00, 3, 0.38, 0.68),
            (2.00, 2, 0.36, 0.64),
            (2.75, 0, 0.34, 0.66),
        ],
        [(0.50, 2, 0.38, 0.68), (1.50, 3, 0.36, 0.66), (2.50, 1, 0.38, 0.68)],
        [
            (0.25, 3, 0.36, 0.68),
            (1.00, 2, 0.34, 0.64),
            (1.75, 1, 0.36, 0.66),
            (2.75, 3, 0.40, 0.70),
        ],
    ]
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        notes = ["A4", "C#5", "D#5", "E5"]
        for off, idx, d, v in cana_78[bar % 4]:
            t_cumbus.seek(b0 + off)
            t_cumbus.add(notes[(bar // 2 + idx) % 4], d, v)
    for bar in range(12):
        b0 = B_S5 + bar * 4
        for off, p, d, v in jarana_4[(bar + 2) % 4]:
            t_cumbus.seek(b0 + off)
            t_cumbus.add(p, d, min(0.76, v + 0.03))

    # ------------------------------------------------------------------
    # 4. Interlocking percussion
    #    (Silent in S4 hushed valley & S6 coda to preserve dynamic contrast!)
    # ------------------------------------------------------------------
    t_ghatam = Lane()
    t_tombak = Lane()
    t_riq = Lane()
    t_kanjira = Lane()
    t_pakhawaj = Lane()

    ghat_4 = [
        [(0.5, "C#4", 0.64), (1.75, "F#4", 0.70), (2.75, "D#4", 0.60), (3.5, "G#4", 0.72)],
        [(0.25, "F#4", 0.66), (1.25, "C#4", 0.64), (2.25, "G#4", 0.68), (3.25, "D#4", 0.66)],
        [(0.5, "D#4", 0.66), (1.5, "G#4", 0.70), (2.5, "C#4", 0.64), (3.5, "F#4", 0.72)],
        [
            (0.25, "C#4", 0.66),
            (1.0, "F#4", 0.68),
            (1.75, "G#4", 0.70),
            (2.75, "D#4", 0.66),
            (3.5, "F#4", 0.74),
        ],
    ]
    for bar in range(40):
        if 18 <= bar < 30:
            continue
        b0 = B_S2 + bar * 4
        for off, p, v in ghat_4[bar % 4]:
            t_ghatam.seek(b0 + off)
            t_ghatam.add(p, 0.22, v)
    ghat_78 = [
        [(0.75, "E4", 0.64), (1.75, "A4", 0.68), (2.75, "C#4", 0.60)],
        [(0.25, "A4", 0.66), (1.25, "E4", 0.64), (2.25, "F#4", 0.68), (3.0, "C#4", 0.64)],
        [(0.5, "C#4", 0.64), (1.5, "A4", 0.70), (2.5, "E4", 0.66)],
        [(0.25, "E4", 0.66), (1.0, "F#4", 0.66), (2.0, "A4", 0.70), (2.75, "E4", 0.68)],
    ]
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        for off, p, v in ghat_78[bar % 4]:
            t_ghatam.seek(b0 + off)
            t_ghatam.add(p, 0.22, v)
    for bar in range(12):
        b0 = B_S5 + bar * 4
        for off, p, v in ghat_4[(bar + 1) % 4]:
            t_ghatam.seek(b0 + off)
            t_ghatam.add(p, 0.22, min(0.76, v + 0.02))

    tomb_ht = [
        [(0.0, "F#2", 0.60, 0.74), (2.0, "C#3", 0.50, 0.68)],
        [(0.0, "F#2", 0.55, 0.74), (1.5, "A#2", 0.45, 0.66), (2.75, "C#3", 0.50, 0.70)],
        [(0.0, "G#2", 0.55, 0.72), (2.0, "C#3", 0.45, 0.68), (3.25, "F#2", 0.40, 0.70)],
        [
            (0.0, "F#2", 0.55, 0.76),
            (1.25, "C#3", 0.40, 0.68),
            (2.25, "D#3", 0.45, 0.70),
            (3.25, "C#3", 0.45, 0.72),
        ],
    ]
    for bar in range(18, 30):
        b0 = B_S2 + bar * 4
        for off, p, d, v in tomb_ht[(bar - 18) % 4]:
            t_tombak.seek(b0 + off)
            t_tombak.add(p, d, v)
    tomb_78 = [
        [(0.0, "A2", 0.45, 0.70), (1.5, "E3", 0.40, 0.66)],
        [(0.0, "A2", 0.42, 0.70), (1.0, "B2", 0.35, 0.64), (2.25, "E3", 0.42, 0.68)],
        [(0.0, "F#2", 0.45, 0.72), (1.75, "C#3", 0.40, 0.68), (2.75, "E3", 0.38, 0.66)],
        [
            (0.0, "A2", 0.45, 0.72),
            (1.25, "E3", 0.38, 0.68),
            (2.0, "C#3", 0.38, 0.66),
            (2.75, "A2", 0.40, 0.72),
        ],
    ]
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        for off, p, d, v in tomb_78[bar % 4]:
            t_tombak.seek(b0 + off)
            t_tombak.add(p, d, v)

    riq_4 = [
        [(0.25, "F#4", 0.60), (1.5, "C#5", 0.66), (2.75, "A#4", 0.62)],
        [(0.5, "A#4", 0.62), (1.75, "F#4", 0.64), (3.0, "C#5", 0.68)],
        [(0.25, "C#5", 0.64), (1.25, "A#4", 0.62), (2.25, "F#4", 0.66), (3.5, "C#5", 0.66)],
        [(0.25, "F#4", 0.64), (1.0, "A#4", 0.62), (2.0, "C#5", 0.68), (3.25, "A#4", 0.66)],
    ]
    for bar in range(40):
        if 18 <= bar < 30:
            continue
        b0 = B_S2 + bar * 4
        for off, p, v in riq_4[bar % 4]:
            t_riq.seek(b0 + off)
            t_riq.add(p, 0.18, v)
    riq_78 = [
        [(0.5, "A4", 0.62), (2.25, "E5", 0.66)],
        [(0.25, "E5", 0.64), (1.5, "A4", 0.64), (2.75, "C#5", 0.66)],
        [(0.75, "C#5", 0.62), (2.0, "E5", 0.68)],
        [(0.25, "A4", 0.64), (1.25, "C#5", 0.64), (2.5, "E5", 0.68)],
    ]
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        for off, p, v in riq_78[bar % 4]:
            t_riq.seek(b0 + off)
            t_riq.add(p, 0.20, v)
    for bar in range(12):
        b0 = B_S5 + bar * 4
        for off, p, v in riq_4[(bar + 2) % 4]:
            t_riq.seek(b0 + off)
            t_riq.add(p, 0.18, min(0.72, v + 0.03))

    kanj_4 = [
        [(1.0, "F#2", 0.45, 0.72), (3.0, "C#3", 0.40, 0.68)],
        [(0.75, "G#2", 0.42, 0.70), (2.5, "C#3", 0.45, 0.72)],
        [(1.0, "F#2", 0.45, 0.74), (2.25, "D#2", 0.40, 0.68), (3.25, "C#3", 0.40, 0.70)],
        [(0.5, "C#3", 0.40, 0.70), (1.75, "F#2", 0.45, 0.74), (3.0, "G#2", 0.42, 0.72)],
    ]
    for bar in range(0, 40, 2):
        if 18 <= bar < 30:
            continue
        b0 = B_S2 + bar * 4
        for off, p, d, v in kanj_4[(bar // 2) % 4]:
            t_kanjira.seek(b0 + off)
            t_kanjira.add(p, d, v)
    for bar in range(12):
        b0 = B_S5 + bar * 4
        for off, p, d, v in kanj_4[bar % 4]:
            t_kanjira.seek(b0 + off)
            t_kanjira.add(p, d, min(0.76, v + 0.02))

    pakh_ht = [
        [(0.0, "F#1", 0.90, 0.80)],
        [(0.0, "F#1", 0.80, 0.80), (2.5, "C#2", 0.65, 0.72)],
        [(0.0, "G#1", 0.85, 0.78), (3.0, "C#2", 0.55, 0.74)],
        [(0.0, "F#1", 0.80, 0.82), (1.75, "D#2", 0.55, 0.72), (3.0, "C#2", 0.60, 0.76)],
    ]
    for bar in range(18, 30):
        b0 = B_S2 + bar * 4
        for off, p, d, v in pakh_ht[(bar - 18) % 4]:
            t_pakhawaj.seek(b0 + off)
            t_pakhawaj.add(p, d, v)
    pakh_78 = [
        [(0.0, "A1", 0.80, 0.76)],
        [(0.0, "A1", 0.70, 0.76), (2.0, "E2", 0.55, 0.70)],
        [(0.0, "F#1", 0.75, 0.78), (2.25, "C#2", 0.55, 0.72)],
        [(0.0, "A1", 0.70, 0.78), (1.75, "E2", 0.50, 0.72), (2.75, "A1", 0.50, 0.74)],
    ]
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        for off, p, d, v in pakh_78[bar % 4]:
            t_pakhawaj.seek(b0 + off)
            t_pakhawaj.add(p, d, v)
    for bar in range(12):
        b0 = B_S5 + bar * 4
        for off, p, d, v in pakh_ht[bar % 4]:
            t_pakhawaj.seek(b0 + off)
            t_pakhawaj.add(p, d, v)

    # ------------------------------------------------------------------
    # 5. FOUNDATION: CANOPY BASS + TR-909 KIT (SILENT IN S1, S4, S6)
    # ------------------------------------------------------------------
    t_bass = Lane()
    t_kit = Lane()

    hi_b = {
        "F#1": "F#2",
        "G#1": "G#2",
        "D#1": "D#2",
        "C#1": "C#2",
        "A1": "A2",
        "B1": "B2",
        "E1": "E2",
    }
    fifth_b = {
        "F#1": "C#2",
        "G#1": "D#2",
        "D#1": "A#1",
        "C#1": "G#1",
        "A1": "E2",
        "B1": "F#2",
        "E1": "B1",
    }
    for bar in range(40):
        b0 = B_S2 + bar * 4
        r = ["F#1", "G#1", "D#1", "C#1"][(bar // 2) % 4]
        rh, r5 = hi_b[r], fifth_b[r]
        t_bass.seek(b0)
        if 18 <= bar < 30:
            if bar % 2 == 0:
                t_bass.add(r, 3.6, 0.86)
            else:
                t_bass.add(r, 2.4, 0.86)
                t_bass.add(r5, 1.2, 0.80)
        else:
            m4 = bar % 4
            if m4 == 0:
                seq = [(r, 1.25, 0.90), (r, 0.75, 0.80), (r, 1.25, 0.88), (r, 0.65, 0.82)]
            elif m4 == 1:
                seq = [(r, 1.25, 0.90), (r5, 0.75, 0.82), (r, 1.00, 0.88), (rh, 0.90, 0.84)]
            elif m4 == 2:
                seq = [(r, 1.50, 0.92), (r, 0.50, 0.80), (r5, 1.25, 0.86), (r, 0.65, 0.84)]
            else:
                seq = [
                    (r, 1.00, 0.90),
                    (r5, 0.75, 0.84),
                    (rh, 0.75, 0.86),
                    (r5, 0.75, 0.82),
                    (r, 0.65, 0.86),
                ]
            for p, d, v in seq:
                t_bass.add(p, d, v)
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        r = ["A1", "B1", "F#1", "E1"][(bar // 2) % 4]
        rh, r5 = hi_b[r], fifth_b[r]
        t_bass.seek(b0)
        m4 = bar % 4
        if m4 == 0:
            seq = [(r, 1.25, 0.82), (r, 1.25, 0.76), (r, 0.90, 0.74)]
        elif m4 == 1:
            seq = [(r, 1.25, 0.82), (r5, 1.25, 0.78), (rh, 0.90, 0.76)]
        elif m4 == 2:
            seq = [(r, 1.50, 0.84), (r5, 1.00, 0.76), (r, 0.90, 0.76)]
        else:
            seq = [(r, 1.00, 0.82), (r5, 0.75, 0.78), (rh, 0.75, 0.78), (r5, 0.90, 0.76)]
        for p, d, v in seq:
            t_bass.add(p, d, v)
    for bar in range(12):
        b0 = B_S5 + bar * 4
        r = ["F#1", "G#1", "D#1", "C#1"][(bar // 2) % 4]
        rh, r5 = hi_b[r], fifth_b[r]
        t_bass.seek(b0)
        m4 = (bar + 1) % 4
        if m4 == 0:
            seq = [(r, 1.25, 0.92), (r, 0.75, 0.82), (r, 1.25, 0.90), (r, 0.65, 0.84)]
        elif m4 == 1:
            seq = [(r, 1.25, 0.92), (r5, 0.75, 0.84), (r, 1.00, 0.90), (rh, 0.90, 0.86)]
        elif m4 == 2:
            seq = [(r, 1.50, 0.94), (r, 0.50, 0.82), (r5, 1.25, 0.88), (r, 0.65, 0.86)]
        else:
            seq = [
                (r, 1.00, 0.92),
                (r5, 0.75, 0.86),
                (rh, 0.75, 0.88),
                (r5, 0.75, 0.84),
                (r, 0.65, 0.88),
            ]
        for p, d, v in seq:
            t_bass.add(p, d, v)

    dnb_kits = [
        [
            (0.00, "C2", 0.98),
            (0.50, "F#4", 0.56),
            (1.00, "D3", 0.94),
            (1.50, "F#4", 0.52),
            (1.75, "D3", 0.52),
            (2.25, "F#4", 0.56),
            (2.50, "C2", 0.92),
            (3.00, "D3", 0.96),
            (3.50, "A4", 0.64),
            (3.75, "F#4", 0.48),
        ],
        [
            (0.00, "C2", 0.96),
            (0.50, "F#4", 0.54),
            (1.00, "D3", 0.94),
            (1.50, "C2", 0.74),
            (1.75, "D3", 0.56),
            (2.25, "F#4", 0.56),
            (2.50, "C2", 0.92),
            (2.75, "C2", 0.70),
            (3.00, "D3", 0.96),
            (3.50, "F#4", 0.56),
            (3.75, "D3", 0.54),
        ],
        [
            (0.00, "C2", 0.98),
            (0.25, "F#4", 0.46),
            (0.75, "F#4", 0.54),
            (1.00, "D3", 0.96),
            (1.50, "F#4", 0.52),
            (2.00, "C2", 0.84),
            (2.25, "D3", 0.54),
            (2.50, "C2", 0.90),
            (3.00, "D3", 0.96),
            (3.50, "A4", 0.66),
        ],
        [
            (0.00, "C2", 0.98),
            (0.50, "F#4", 0.58),
            (1.00, "D3", 0.96),
            (1.50, "D3", 0.56),
            (1.75, "C2", 0.78),
            (2.25, "D3", 0.60),
            (2.50, "C2", 0.94),
            (3.00, "D3", 0.98),
            (3.25, "D3", 0.64),
            (3.50, "D3,A4", 0.80),
            (3.75, "C2", 0.76),
        ],
    ]
    half_kits = [
        [
            (0.0, "C2", 0.94),
            (1.0, "F#4", 0.52),
            (2.0, "D3", 0.92),
            (3.0, "F#4", 0.56),
            (3.5, "C2", 0.74),
        ],
        [
            (0.0, "C2", 0.94),
            (0.75, "F#4", 0.48),
            (1.5, "C2", 0.70),
            (2.0, "D3", 0.94),
            (3.0, "A4", 0.60),
            (3.5, "D3", 0.56),
        ],
    ]
    kit_78 = [
        [
            (0.0, "C2", 0.86),
            (0.75, "F#4", 0.54),
            (1.50, "D3", 0.82),
            (2.25, "F#4", 0.52),
            (2.75, "C2", 0.74),
            (3.00, "A4", 0.58),
        ],
        [
            (0.0, "C2", 0.88),
            (0.50, "F#4", 0.50),
            (1.00, "C2", 0.72),
            (1.50, "D3", 0.84),
            (2.00, "F#4", 0.54),
            (2.50, "D3", 0.76),
            (3.00, "F#4", 0.58),
        ],
        [
            (0.0, "C2", 0.86),
            (0.75, "A4", 0.58),
            (1.50, "D3", 0.86),
            (2.25, "C2", 0.76),
            (2.75, "D3", 0.64),
            (3.25, "F#4", 0.52),
        ],
        [
            (0.0, "C2", 0.90),
            (0.75, "F#4", 0.56),
            (1.50, "D3", 0.86),
            (2.00, "D3", 0.62),
            (2.50, "C2", 0.80),
            (3.00, "D3,A4", 0.78),
        ],
    ]
    for bar in range(40):
        b0 = B_S2 + bar * 4
        hits = half_kits[bar % 2] if (18 <= bar < 30) else dnb_kits[bar % 4]
        for off, p, v in hits:
            t_kit.seek(b0 + off)
            t_kit.add(p, 0.20, v)
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        for off, p, v in kit_78[bar % 4]:
            t_kit.seek(b0 + off)
            t_kit.add(p, 0.20, v)
    for bar in range(12):
        b0 = B_S5 + bar * 4
        for off, p, v in dnb_kits[(bar + 1) % 4]:
            t_kit.seek(b0 + off)
            t_kit.add(p, 0.20, v)

    # Echoed ankle bells and winds, panned opposite the drum.
    t_sde = Lane()
    # S1 (0..60b, 5/4): shimmering F# Lydian #4 & 9th stereo canopy chimes across every bar
    s1_notes = [
        ("C#5", "G#5"),
        ("D#5", "B#4"),
        ("F#5", "C#5"),
        ("G#5", "D#5"),
        ("A#5", "E#5"),
        ("F#5", "C#5"),
    ]
    for bar in range(12):
        n_a, n_b = s1_notes[(bar // 2) % len(s1_notes)]
        if bar % 2 == 0:
            t_sde.seek(B_S1 + bar * 5 + 2.5)
            t_sde.add(n_a, 1.35, 0.56)
        else:
            t_sde.seek(B_S1 + bar * 5 + 3.25)
            t_sde.add(n_b, 1.10, 0.48)
    # Half-time pocket (132..180b): C# Lydian calls and raised-fourth/ninth answers.
    ht_phrases = [
        [
            ("C#5", 1.5, 0.80),
            ("D#5", 0.5, 0.74),
            ("F#5", 1.5, 0.84),
            ("E#5", 0.5, 0.76),
            ("G#5,D#6", 1.5, 0.86),
            ("F#5", 0.5, 0.78),
            ("D#5", 1.5, 0.76),
        ],
        [
            ("A#5", 1.0, 0.82),
            ("G#5", 1.0, 0.78),
            ("F#5,C#6", 1.5, 0.84),
            ("E#5", 0.5, 0.74),
            ("D#5", 1.5, 0.78),
            ("C#5,G#5", 1.5, 0.80),
            ("B#4", 0.5, 0.70),
        ],
    ]
    for rep_i in range(6):
        b0 = B_S2 + (18 + rep_i * 2) * 4
        t_sde.seek(b0)
        for pt, d, v in ht_phrases[rep_i % 2]:
            t_sde.add(pt, d, v)
    # S3 (220..332b, 7/8): expanded two-octave A-Lydian 5-against-7 bell dyad hocket
    s3_chimes = ["A4", "C#5", "D#5", "E5", "G#5", "A5", "F#5", "B4", "E5", "D#5", "B5", "G#5"]
    s3_dyads = ["A4,E5", "B4,F#5", "C#5,G#5", "D#5,A5", "E5,B5", "G#5,D#6"]
    for k, tick in enumerate(range(0, span, 5)):
        if tick in gaps:
            continue
        b0 = B_S3 + tick / 2
        if b0 + 1.5 > B_S4 - 1.0:
            break
        t_sde.seek(b0)
        note = (
            s3_dyads[(k // 3) % len(s3_dyads)]
            if k % 3 == 0
            else s3_chimes[(k + (k // 7)) % len(s3_chimes)]
        )
        t_sde.add(note, 0.82 if k % 3 == 0 else 0.62, 0.80 if k % 2 == 0 else 0.66)
        if k % 3 != 2 and b0 + 1.35 <= B_S4 - 1.0:
            t_sde.add(s3_chimes[(k + 4) % len(s3_chimes)], 0.46, 0.70 if k % 3 == 0 else 0.62)
    # S4 (332..362b, 5/4): alternating ascending & inverted translucent Lydian bell arches
    s4_arps = [
        [("C#5", 0.75), ("D#5", 0.75), ("F#5", 1.00), ("G#5,D#6", 1.25)],
        [("A#5", 0.75), ("G#5", 0.75), ("E#5", 1.00), ("C#5,G#5", 1.25)],
        [("D#5", 0.75), ("F#5", 0.75), ("B#5", 1.00), ("A#5", 1.25)],
    ]
    for bar in range(6):
        t_sde.seek(B_S4 + bar * 5 + 0.5)
        for pt, d in s4_arps[bar % 3]:
            t_sde.add(pt, d, 0.46)
    # S5 (362..410b, 4/4): three-part evolving F#-Lydian #4 climax fanfare arc
    s5_calls = [
        [
            ("F#5", 0.75, 0.86),
            ("G#5", 0.50, 0.80),
            ("A#5", 0.75, 0.88),
            ("B#5", 0.50, 0.84),
            ("C#6", 1.00, 0.88),
            ("A#5", 0.75, 0.80),
            ("F#5", 1.50, 0.84),
        ],
        [
            ("A#5", 0.50, 0.86),
            ("C#6", 0.75, 0.90),
            ("D#6", 0.75, 0.88),
            ("C#6", 0.50, 0.82),
            ("B#5", 0.75, 0.86),
            ("G#5", 0.75, 0.80),
            ("F#5,C#6", 1.50, 0.86),
        ],
        [
            ("C#6,G#6", 0.75, 0.90),
            ("B#5", 0.50, 0.84),
            ("A#5,E#6", 0.75, 0.88),
            ("G#5", 0.50, 0.82),
            ("F#5,C#6", 1.25, 0.88),
            ("D#5,A#5", 1.00, 0.82),
            ("C#5,G#5", 1.00, 0.80),
        ],
    ]
    for idx_f, bar in enumerate(range(0, 12, 2)):
        t_sde.seek(B_S5 + bar * 4 + 0.5)
        for pt, d, v in s5_calls[idx_f % 3]:
            t_sde.add(pt, d, v)
    # S6 (410..440b, 5/4): gentle descending F#-Lydian closing canopy echo cadence
    t_sde.seek(B_S6 + 2.5)
    t_sde.add("G#5,D#6", 2.0, 0.44)
    t_sde.seek(B_S6 + 6.0)
    t_sde.add("C#5,F#5", 5.5, 0.50)

    return {
        "meta": {
            "title": "F# Lydian Canopy — The Vanishing Downbeat",
            "artist": "chirpers",
            "album": "Demo Tape",
            "track": 3,
            "year": 2026,
        },
        "about": (
            "Demo Tape track 3 v66, live z150 pin 491252fc. The Vanishing Downbeat: "
            "in 5/4 a left-hand drum anticipates each right-hand whistle by half a beat. "
            "In 7/8 their five- and seven-eighth cycles skip five shared attacks and "
            "reunite in bar 31. Fifteen Chamorro, Makonde and Selkup modes, with five "
            "inherited Makonde gains."
        ),
        "event_stable": True,
        "tempo": [
            {"at": f"{B_S1}b", "bpm": 80, "meter": "5/4"},
            {"at": f"{B_S2}b", "bpm": 160, "meter": "4/4"},
            {"at": f"{B_S3}b", "bpm": 120, "meter": "7/8"},
            {"at": f"{B_S4}b", "bpm": 80, "meter": "5/4"},
            {"at": f"{B_S5}b", "bpm": 160, "meter": "4/4"},
            {"at": f"{B_S6}b", "bpm": 80, "meter": "5/4"},
        ],
        "tracks": [
            {
                "name": "canopy-makonde-dimbila-chamorro-kulu",
                "pan": -0.22,
                "gain": "-4.2dB",
                "auto": {
                    "sw": {
                        "points": pts_list(
                            [(0, 0.35), (96, 0.78), (192, 0.30), (288, 0.78), (384, 0.38)]
                        )
                    }
                },
                "patch": {
                    "extends": "makonde-dimbila",
                    "synth": {
                        "layers": [
                            _MK("dimbila", 0.56, 0.55, 0.56, 0.42, auto_src="auto.sw"),
                            _CM("kulu", 0.46, 0.56, 0.54, 0.58),
                        ],
                        "amp": "a=8ms d=190ms s=0.80 r=180ms",
                    },
                },
                "score": t_g1.finish(),
            },
            {
                "name": "canopy-makonde-chipekwa-selkup-parang",
                "pan": 0.22,
                "gain": "-4.2dB",
                "auto": {
                    "sw": {
                        "points": pts_list(
                            [(0, 0.35), (104, 0.76), (200, 0.36), (296, 0.78), (384, 0.32)]
                        )
                    }
                },
                "patch": {
                    "extends": "makonde-chipekwa",
                    "synth": {
                        "layers": [
                            _MK("chipekwa", 0.56, 0.55, 0.56, 0.42, auto_src="auto.sw"),
                            _SK("parang", 0.46, 0.56, 0.54, 0.58),
                        ],
                        "amp": "a=8ms d=190ms s=0.80 r=180ms",
                    },
                },
                "score": t_g2.finish(),
            },
            {
                "name": "canopy-chamorro-haggan-selkup-pyngyr-s2",
                "pan": -0.34,
                "gain": "-2.6dB",
                "patch": {
                    "synth": {
                        "layers": [
                            _CM("haggan", 0.56, 0.24, 0.26, 0.62),
                            _SK("pyngyr", 0.48, 0.24, 0.26, 0.62),
                        ],
                        "amp": "a=4ms d=180ms s=0.76 r=170ms",
                    },
                },
                "score": t_g3.finish(),
            },
            {
                "name": "canopy-makonde-njuga-chamorro-belembao",
                "pan": 0.34,
                "gain": "-4.4dB",
                "auto": {
                    "sw": {"points": pts_list([(0, 0.30), (140, 0.78), (270, 0.76), (384, 0.40)])}
                },
                "patch": {
                    "extends": "makonde-njuga",
                    "synth": {
                        "layers": [
                            _MK("njuga", 0.54, 0.56, 0.54, 0.44, auto_src="auto.sw"),
                            _CM("belembao", 0.46, 0.56, 0.54, 0.58),
                        ],
                        "amp": "a=4ms d=180ms s=0.76 r=170ms",
                    },
                },
                "score": t_g4.finish(),
            },
            {
                "name": "canopy-selkup-parang-chamorro-kulu",
                "pan": -0.26,
                "gain": "-3.6dB",
                "patch": {
                    "synth": {
                        "layers": [
                            _SK("parang", 0.54, 0.56, 0.54, 0.58),
                            _CM("kulu", 0.46, 0.56, 0.54, 0.58),
                        ],
                        "amp": "a=6ms d=185ms s=0.78 r=175ms",
                    },
                },
                "score": t_baroque.finish(),
            },
            {
                "name": "canopy-makonde-chipekwa-chamorro-piao-s3",
                "pan": -0.18,
                "gain": "+1.8dB",
                "patch": {
                    "extends": "makonde-chipekwa",
                    "synth": {
                        "layers": [
                            _MK("chipekwa", 0.58, 0.86, 0.58, 0.72),
                            _CM("piao", 0.50, 0.84, 0.76, 0.62),
                        ],
                        "amp": "a=3ms d=175ms s=0.74 r=165ms",
                    },
                },
                "score": t_paraguay.finish(),
            },
            {
                "name": "canopy-makonde-lipiko-chamorro-haggan",
                "pan": 0.0,
                "gain": "-4.6dB",
                "patch": {
                    "extends": "makonde-lipiko",
                    "synth": {
                        "layers": [
                            _MK("lipiko", 0.56, 0.52, 0.58, 0.46),
                            _CM("haggan", 0.48, 0.52, 0.58, 0.58),
                        ],
                        "amp": "a=3ms d=180ms s=0.74 r=170ms",
                    },
                },
                "score": t_konghou.finish(),
            },
            {
                "name": "canopy-makonde-njuga-selkup-tyldy",
                "pan": 0.14,
                "gain": "-0.6dB",
                "patch": {
                    "extends": "makonde-njuga",
                    "synth": {
                        "layers": [
                            _MK("njuga", 0.54, 0.54, 0.58, 0.46),
                            _SK("tyldy", 0.46, 0.56, 0.56, 0.58),
                        ],
                        "amp": "a=3ms d=175ms s=0.72 r=165ms",
                    },
                },
                "score": t_saung.finish(),
            },
            {
                "name": "canopy-makonde-chipekwa-chamorro-kaskabet",
                "pan": -0.20,
                "gain": "+0.2dB",
                "patch": {
                    "extends": "makonde-chipekwa",
                    "synth": {
                        "layers": [
                            _MK("chipekwa", 0.54, 0.56, 0.54, 0.46),
                            _CM("kaskabet", 0.46, 0.56, 0.56, 0.58),
                        ],
                        "amp": "a=2ms d=170ms s=0.72 r=160ms",
                    },
                },
                "score": t_clarsach.finish(),
            },
            {
                "name": "canopy-makonde-mkulungwa-selkup-taz-cascade",
                "pan": 0.28,
                "gain": "+1.6dB",
                "patch": {
                    "extends": "makonde-mkulungwa",
                    "synth": {
                        "layers": [
                            _MK("mkulungwa", 0.58, 0.86, 0.56, 0.74),
                            _SK("taz", 0.50, 0.86, 0.80, 0.60),
                        ],
                        "amp": "a=3ms d=180ms s=0.74 r=170ms",
                    },
                },
                "score": t_santur.finish(),
            },
            {
                "name": "canopy-makonde-dimbila-selkup-shur-solo",
                "pan": -0.32,
                "gain": "+0.8dB",
                "patch": {
                    "extends": "makonde-dimbila",
                    "synth": {
                        "layers": [
                            _MK("dimbila", 0.56, 0.24, 0.60, 0.20),
                            _SK("shur", 0.46, 0.28, 0.28, 0.62),
                        ],
                        "amp": "a=3ms d=175ms s=0.74 r=165ms",
                    },
                },
                "score": t_kamancheh.finish(),
            },
            {
                "name": "shadow-makonde-lipiko-selkup-pyngyr",
                "pan": -0.54,
                "gain": "+1.2dB",
                "patch": {
                    "extends": "makonde-lipiko",
                    "synth": {
                        "layers": [
                            _MK("lipiko", 0.54, 0.54, 0.58, 0.46),
                            _SK("pyngyr", 0.46, 0.54, 0.54, 0.58),
                        ],
                        "amp": "a=4ms d=185ms s=0.78 r=175ms",
                    },
                },
                "score": t_rebab.finish(),
            },
            {
                "name": "canopy-chamorro-kulu-selkup-parang-counter",
                "pan": 0.18,
                "gain": "+3.4dB",
                "patch": {
                    "synth": {
                        "layers": [
                            _CM("kulu", 0.58, 0.84, 0.72, 0.60),
                            _SK("parang", 0.50, 0.84, 0.72, 0.60),
                        ],
                        "amp": "a=6ms d=185ms s=0.78 r=175ms",
                    },
                },
                "score": t_tanbur.finish(),
            },
            {
                "name": "canopy-makonde-chipekwa-chamorro-piao",
                "pan": 0.32,
                "gain": "+2.6dB",
                "patch": {
                    "synth": {
                        "layers": [
                            _MK("chipekwa", 0.54, 0.56, 0.54, 0.44),
                            _CM("piao", 0.46, 0.56, 0.54, 0.58),
                        ],
                        "amp": "a=6ms d=185ms s=0.78 r=175ms",
                    },
                },
                "score": t_cumbus.finish(),
            },
            {
                "name": "canopy-chamorro-haggan-makonde-lipiko",
                "pan": -0.36,
                "gain": "+0.8dB",
                "patch": {
                    "synth": {
                        "layers": [
                            _CM("haggan", 0.54, 0.54, 0.56, 0.58),
                            _MK("lipiko", 0.46, 0.52, 0.58, 0.46),
                        ],
                        "amp": "a=2ms d=175ms s=0.72 r=160ms",
                    },
                },
                "score": t_ghatam.finish(),
            },
            {
                "name": "canopy-selkup-tyldy-chamorro-belembao",
                "pan": 0.36,
                "gain": "-2.2dB",
                "patch": {
                    "synth": {
                        "layers": [
                            _SK("tyldy", 0.54, 0.54, 0.56, 0.58),
                            _CM("belembao", 0.46, 0.54, 0.58, 0.58),
                        ],
                        "amp": "a=2ms d=175ms s=0.72 r=160ms",
                    },
                },
                "score": t_tombak.finish(),
            },
            {
                "name": "canopy-chamorro-kaskabet-selkup-taz-shimmer",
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
                "name": "canopy-chamorro-belembao-makonde-mkulungwa",
                "pan": 0.42,
                "gain": "+2.0dB",
                "patch": {
                    "synth": {
                        "layers": [
                            _CM("belembao", 0.56, 0.26, 0.26, 0.62),
                            _MK("mkulungwa", 0.48, 0.26, 0.62, 0.20),
                        ],
                        "amp": "a=2ms d=175ms s=0.72 r=160ms",
                    },
                },
                "score": t_kanjira.finish(),
            },
            {
                "name": "canopy-chamorro-haggan-selkup-pyngyr",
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
                "name": "canopy-bass-chamorro-haggan-selkup-pyngyr",
                "pan": 0.0,
                "gain": "-3.8dB",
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
                "score": t_bass.finish(),
            },
            {
                "name": "canopy-makonde-njuga-chamorro-piao-selkup-shur-sde",
                "pan": 0.54,
                "gain": "+2.0dB",
                "auto": {
                    "sw": {
                        "points": pts_list(
                            [
                                (0, 0.30),
                                (60, 0.76),
                                (220, 0.82),
                                (332, 0.28),
                                (362, 0.76),
                                (B_END, 0.34),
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
                    "echobox kind=sde3000 time=0.44 feedback=0.48 mod_depth=0.18 "
                    "tone=0.62 spread=0.78 mix=0.32",
                ],
                "score": t_sde.finish(),
            },
            {
                "name": "canopy-kit-compex",
                "pan": 0.0,
                "gain": "-3.2dB",
                "patch": {
                    "extends": "drumbox-tr909",
                    "fx": [
                        "limitbox kind=compex drive=0.64 release=0.46 tone=0.66 "
                        "iron=0.68 spread=0.46 mix=0.58"
                    ],
                },
                "score": t_kit.finish(),
            },
        ],
        "master": {
            "gain": "0.0dB",
            "fx": [
                "gain gain=-1.2dB",
                "filter kind=hp cutoff=28Hz",
                "filter kind=lowshelf cutoff=145Hz gain=+8.2dB",
                "filter kind=peak cutoff=230Hz q=0.90 gain=-2.8dB",
                "filter kind=peak cutoff=1850Hz q=0.75 gain=-2.0dB",
                "filter kind=highshelf cutoff=5600Hz gain=-5.2dB",
                "limiter ceiling=-1.2dB",
            ],
        },
    }


def main() -> None:
    song = build_song()
    text = json.dumps(song, indent=2) + "\n"
    out_p = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else OUT
    out_p.write_text(text)
    print(f"Wrote {OUT} ({len(text)} bytes, {B_END} beats, {len(song['tracks'])} tracks)")


if __name__ == "__main__":
    main()
