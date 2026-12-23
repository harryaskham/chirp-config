"""D-Dorian Atlas — The Returning Stair, Demo Tape t1 v72 (z150).

Six movements, 364 beats. Five-eighth calls cross seven-eighth answers.
The Makonde parts inherit the gain of the matching calibrated library patch.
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
    dd_ch = ["D3,F3,A3,C4", "G3,B3,D4,F4", "A3,C4,E4,G4", "C3,E3,G3,B3"]
    am_ch = ["A3,C4,E4,G4", "F3,A3,C4,E4", "D3,F3,A3,C4", "E3,G3,B3,D4"]
    dm_ch = ["D3,F#3,A3,C4", "C3,E3,G3,B3", "G3,B3,D4,F4", "A3,C#4,E4,G4"]

    # ------------------------------------------------------------------
    # 1. Atlas leads and scherzo chords
    # ------------------------------------------------------------------
    t_g1 = Lane()
    t_g2 = Lane()
    t_g3 = Lane()
    t_g4 = Lane()

    atlas_theme = [
        ("D4", 1.5, 0.84),
        ("F4", 0.5, 0.78),
        ("A4", 1.5, 0.88),
        ("B4", 0.5, 0.82),
        ("C5", 1.5, 0.86),
        ("A4", 0.5, 0.80),
        ("G4", 2.0, 0.82),
        ("F4", 1.5, 0.80),
        ("G4", 0.5, 0.78),
        ("A4", 1.5, 0.86),
        ("C5", 0.5, 0.84),
        ("B4", 1.5, 0.84),
        ("A4", 0.5, 0.80),
        ("D4", 2.0, 0.82),
    ]
    for start in (S1 + 32, S1 + 48, S6, S6 + 16, S6 + 32):
        t_g1.seek(start)
        for p, d, v in atlas_theme:
            t_g1.add(p, d, v)
    t_g1.seek(S6 + 48)
    t_g1.add("D4,A4", 22.0, 0.56)

    for bar in range(8, 16):
        t_g2.seek(S1 + bar * 4)
        t_g2.add(dd_ch[(bar // 2) % 4], 3.7, 0.64)
    t_g2.seek(S4)
    t_g2.add("F3,A3,C4,E4", 47.2, 0.15)
    for bar in range(12):
        t_g2.seek(S6 + bar * 4)
        t_g2.add(dd_ch[(bar // 2) % 4], 3.7, 0.66)

    for bar in range(16):
        b0 = S3 + bar * 4
        ch = dm_ch[(bar // 2) % 4]
        for off, d in [(0.0, 0.45), (0.75, 0.40), (1.5, 0.45), (2.5, 0.45), (3.25, 0.45)]:
            t_g3.seek(b0 + off)
            t_g3.add(ch, d, 0.74)

    scherzo_lead = [
        ("D5", 0.75, 0.86),
        ("C5", 0.75, 0.80),
        ("A4", 1.0, 0.84),
        ("F#4", 0.5, 0.78),
        ("G4", 1.0, 0.82),
        ("A4", 0.75, 0.84),
        ("B4", 0.75, 0.82),
        ("C5", 1.0, 0.86),
        ("D5", 1.5, 0.88),
    ]
    for rep in range(8):
        t_g4.seek(S3 + rep * 8)
        for p, d, v in scherzo_lead:
            t_g4.add(p, d, v)
    for bar in range(15):
        b0 = S6 + bar * 4
        for off in (1.5, 3.25):
            t_g4.seek(b0 + off)
            t_g4.add(dd_ch[(bar // 2) % 4], 0.40, 0.68)

    # ------------------------------------------------------------------
    # 2. Countermelodies, bass support and answering stair
    # ------------------------------------------------------------------
    t_baroque = Lane()
    t_saung = Lane()
    t_paraguay = Lane()
    t_konghou = Lane()
    t_clarsach = Lane()

    for rep in range(4):
        t_baroque.seek(S2 + rep * 14.0)
        for p, d in [
            ("A4", 2.0),
            ("C5", 1.5),
            ("D5", 2.0),
            ("C5", 1.5),
            ("E5", 2.0),
            ("D5", 1.5),
            ("C5", 1.5),
            ("A4", 2.0),
        ]:
            t_baroque.add(p, d, 0.70)
    for rep in range(4):
        t_baroque.seek(S5 + rep * 14.0)
        for p, d in [
            ("E5", 2.0),
            ("G5", 1.5),
            ("F5", 2.0),
            ("E5", 1.5),
            ("D5", 2.0),
            ("C5", 1.5),
            ("B4", 1.5),
            ("A4", 2.0),
        ]:
            t_baroque.add(p, d, 0.74)
    for bar in range(8, 15):
        t_baroque.seek(S6 + bar * 4)
        t_baroque.add(["A4", "B4", "C5", "D5", "E5", "C5", "D5"][bar - 8], 3.4, 0.74)

    # Three flights: six seven-eighth answers under the calls, then rest.
    # In 7/8 the accents stay on the bar; in 4/4 each flight gains an eighth per bar.
    # Reverse the pitch order in the middle flight, then sharpen F for the scherzo.
    for start, stair in [
        (S1 + 32, ("D4", "E4", "F4", "A4", "C5", "B4", "G4")),
        (S2 + 0.5, ("G4", "B4", "C5", "A4", "F4", "E4", "D4")),
        (S3 + 0.5, ("D4", "E4", "F#4", "A4", "C5", "B4", "G4")),
    ]:
        for step in range(6):
            for offset, degree, length, velocity in [
                (0.0, 0, 0.52, 0.78),
                (1.5, 2, 0.32, 0.58),
                (2.5, 4, 0.66, 0.68),
            ]:
                t_saung.seek(start + 0.75 + step * 7 / 2 + offset)
                t_saung.add(stair[(step + degree) % len(stair)], length, velocity)
    t_saung.seek(S4)
    t_saung.add("F4,C5", 47.2, 0.20)
    for rep in range(4):
        t_saung.seek(S5 + rep * 14.0)
        for p, d in [
            ("E5", 2.0),
            ("G5", 1.5),
            ("F5", 2.0),
            ("E5", 1.5),
            ("D5", 2.0),
            ("C5", 1.5),
            ("B4", 1.5),
            ("A4", 2.0),
        ]:
            t_saung.add(p, d, 0.70)
    for bar in range(0, 12, 4):
        t_saung.seek(S6 + bar * 4 + 2.0)
        t_saung.add(["D4", "G4", "A4"][bar // 4], 12.5, 0.56)
    t_saung.seek(S6 + 48)
    t_saung.add("D4,A4", 22.0, 0.44)

    for start in (S1 + 32, S6):
        for bar in range(0, 12 if start == S6 else 8, 4):
            t_paraguay.seek(start + bar * 4 + 4.0)
            for p, d in [("A4", 1.5), ("B4", 1.5), ("C5", 2.0), ("A4", 1.5), ("G4", 1.5)]:
                t_paraguay.add(p, d, 0.72)
    t_paraguay.seek(S6 + 48)
    t_paraguay.add("D5", 22.0, 0.44)

    for bar in range(16):
        t_konghou.seek(S2 + bar * 3.5)
        t_konghou.add(["A1,E2", "F1,C2", "D2,A2", "E2,B2"][(bar // 2) % 4], 3.2, 0.68)
    for bar in range(16):
        b0 = S3 + bar * 4
        r = ["D2,A2", "C2,G2", "G2,D3", "A2,E3"][(bar // 2) % 4]
        t_konghou.seek(b0)
        t_konghou.add(r, 1.5, 0.78)
        t_konghou.seek(b0 + 2.0)
        t_konghou.add(r, 1.5, 0.74)
    t_konghou.seek(S4)
    t_konghou.add("F2,C3", 47.2, 0.18)
    for bar in range(0, 16, 2):
        t_konghou.seek(S5 + bar * 3.5)
        t_konghou.add(["A1,E2", "F1,C2", "D2,A2", "E2,B2"][(bar // 2) % 4], 6.4, 0.56)

    for bar in range(0, 8, 4):
        t_clarsach.seek(S1 + bar * 4)
        t_clarsach.add(["D3,A3,D4", "G3,D4,B4"][bar // 4], 15.5, 0.54)
    for bar in range(8, 16, 4):
        t_clarsach.seek(S1 + bar * 4)
        t_clarsach.add(["A3,E4,C5", "C3,G3,E4"][(bar - 8) // 4], 15.0, 0.56)
    t_clarsach.seek(S4)
    t_clarsach.add("F3,C4,G4", 47.2, 0.17)
    for bar in range(0, 12, 4):
        t_clarsach.seek(S6 + bar * 4)
        t_clarsach.add(["D3,A3,D4", "G3,D4,B4", "A3,E4,C5"][bar // 4], 14.5, 0.58)
    t_clarsach.seek(S6 + 48)
    t_clarsach.add("D3,A3,D4", 22.0, 0.46)

    # ------------------------------------------------------------------
    # 3. Cascades and sustaining lines
    # ------------------------------------------------------------------
    t_santur = Lane()
    t_kamancheh = Lane()
    t_rebab = Lane()
    t_tanbur = Lane()
    t_cumbus = Lane()

    zeze_4bar = [
        [
            (0.25, "D4", 0.45, 0.66),
            (1.0, "F4", 0.40, 0.62),
            (1.75, "A4", 0.50, 0.70),
            (2.75, "C5", 0.45, 0.68),
            (3.5, "B4", 0.35, 0.60),
        ],
        [
            (0.0, "A4", 0.50, 0.68),
            (0.75, "G4", 0.40, 0.62),
            (1.5, "F4", 0.45, 0.64),
            (2.25, "A4", 0.50, 0.70),
            (3.25, "D5", 0.55, 0.72),
        ],
        [
            (0.25, "C5", 0.45, 0.68),
            (1.25, "B4", 0.45, 0.64),
            (2.0, "A4", 0.40, 0.66),
            (2.5, "F4", 0.45, 0.62),
            (3.25, "G4", 0.50, 0.68),
        ],
        [
            (0.0, "D5", 0.50, 0.72),
            (0.75, "C5", 0.40, 0.66),
            (1.5, "B4", 0.40, 0.64),
            (2.25, "A4", 0.55, 0.70),
            (3.0, "F4", 0.50, 0.66),
            (3.5, "E4", 0.40, 0.60),
        ],
    ]
    for bar in range(8, 16):
        b0 = S1 + bar * 4
        for off, p, d, v in zeze_4bar[bar % 4]:
            t_santur.seek(b0 + off)
            t_santur.add(p, d, v)
    seprewa_78 = [
        [
            (0.0, "A4", 0.45, 0.70),
            (0.5, "C5", 0.35, 0.56),
            (1.0, "E5", 0.45, 0.68),
            (1.5, "G5", 0.40, 0.60),
            (2.0, "E5", 0.45, 0.68),
            (2.75, "D5", 0.24, 0.58),
            (3.0, "C5", 0.40, 0.62),
        ],
        [
            (0.0, "G4", 0.45, 0.68),
            (0.75, "B4", 0.24, 0.58),
            (1.0, "D5", 0.45, 0.68),
            (1.75, "F5", 0.40, 0.62),
            (2.25, "E5", 0.40, 0.64),
            (2.75, "C5", 0.24, 0.56),
            (3.0, "A4", 0.42, 0.64),
        ],
        [
            (0.0, "A4", 0.42, 0.70),
            (0.5, "D5", 0.40, 0.62),
            (1.0, "F5", 0.45, 0.70),
            (1.5, "E5", 0.35, 0.58),
            (2.0, "C5", 0.45, 0.66),
            (2.5, "D5", 0.40, 0.62),
            (3.0, "E5", 0.42, 0.66),
        ],
        [
            (0.0, "G5", 0.45, 0.72),
            (0.5, "E5", 0.38, 0.60),
            (1.0, "D5", 0.42, 0.68),
            (1.5, "C5", 0.38, 0.60),
            (2.0, "A4", 0.45, 0.66),
            (2.5, "B4", 0.35, 0.58),
            (3.0, "C5", 0.42, 0.64),
        ],
    ]
    for bar in range(16):
        b0 = S2 + bar * 3.5
        for off, p, d, v in seprewa_78[bar % 4]:
            t_santur.seek(b0 + off)
            t_santur.add(p, d, v)
    # S4 Sanctuary shimmering D-Dorian counter-dialogue (bars 1, 3, 5, 7, 9, 11)
    s4_upatu = [
        [(1.5, "A4", 0.65, 0.56), (2.75, "D5", 0.90, 0.60)],
        [(1.25, "F5", 0.55, 0.58), (2.5, "E5", 0.75, 0.56), (3.5, "C5", 0.45, 0.52)],
        [(1.0, "G4", 0.65, 0.56), (2.25, "B4", 0.70, 0.58), (3.25, "D5", 0.65, 0.60)],
        [(1.5, "E5", 0.60, 0.58), (2.5, "D5", 0.55, 0.56), (3.25, "A4", 0.70, 0.58)],
    ]
    for idx, bar in enumerate(range(1, 12, 2)):
        b0 = S4 + bar * 4
        for off, p, d, v in s4_upatu[idx % 4]:
            t_santur.seek(b0 + off)
            t_santur.add(p, d, v)
    for bar in range(12):
        b0 = S6 + bar * 4
        for off, p, d, v in zeze_4bar[bar % 4]:
            t_santur.seek(b0 + off)
            t_santur.add(p, d, v)

    frisc_s3 = [
        [
            (0.0, "D5", 1.25, 0.68),
            (1.5, "E5", 0.45, 0.64),
            (2.0, "F#5", 1.50, 0.72),
            (3.75, "E5", 0.45, 0.62),
            (4.5, "D5", 2.5, 0.66),
        ],
        [
            (0.0, "C5", 1.50, 0.66),
            (1.75, "D5", 0.45, 0.64),
            (2.5, "E5", 1.25, 0.70),
            (4.0, "D5", 0.75, 0.64),
            (5.0, "C5", 2.2, 0.66),
        ],
        [
            (0.0, "G4", 1.25, 0.66),
            (1.5, "A4", 0.50, 0.64),
            (2.25, "B4", 1.25, 0.70),
            (3.75, "D5", 1.50, 0.72),
            (5.5, "B4", 1.8, 0.64),
        ],
        [
            (0.0, "A4", 1.00, 0.68),
            (1.25, "C5", 0.50, 0.66),
            (2.0, "D5", 1.50, 0.72),
            (3.75, "E5", 0.75, 0.70),
            (4.75, "A4", 2.4, 0.66),
        ],
    ]
    for bar in range(0, 16, 2):
        b0 = S3 + bar * 4
        for off, p, d, v in frisc_s3[(bar // 2) % 4]:
            t_kamancheh.seek(b0 + off)
            t_kamancheh.add(p, d, v)
    s5_kam_phrases = [
        [
            (0.0, "E5", 0.55, 0.66),
            (1.0, "D5", 0.50, 0.62),
            (2.0, "C5", 0.55, 0.64),
            (3.0, "A4", 0.45, 0.60),
        ],
        [
            (0.0, "G5", 0.50, 0.68),
            (0.75, "E5", 0.45, 0.62),
            (1.5, "D5", 0.55, 0.64),
            (2.5, "C5", 0.60, 0.66),
        ],
        [
            (0.0, "A4", 0.60, 0.62),
            (1.0, "C5", 0.50, 0.65),
            (1.75, "D5", 0.45, 0.66),
            (2.5, "E5", 0.50, 0.68),
            (3.0, "F5", 0.45, 0.64),
        ],
        [
            (0.0, "E5", 0.45, 0.68),
            (0.5, "D5", 0.45, 0.64),
            (1.5, "B4", 0.55, 0.62),
            (2.25, "C5", 0.45, 0.64),
            (2.75, "A4", 0.65, 0.68),
        ],
    ]
    s5_kam_lift = [
        [
            (0.0, "A5", 0.50, 0.72),
            (0.75, "G5", 0.45, 0.66),
            (1.5, "F5", 0.50, 0.68),
            (2.5, "D5", 0.65, 0.70),
        ],
        [
            (0.0, "G5", 0.45, 0.70),
            (0.75, "F5", 0.45, 0.66),
            (1.5, "E5", 0.55, 0.68),
            (2.25, "C5", 0.45, 0.64),
            (2.75, "D5", 0.65, 0.72),
        ],
    ]
    for bar in range(16):
        b0 = S5 + bar * 3.5
        phrase = s5_kam_lift[(bar - 12) % 2] if bar >= 12 else s5_kam_phrases[bar % 4]
        for off, p, d, v in phrase:
            t_kamancheh.seek(b0 + off)
            t_kamancheh.add(p, d, v)
    for bar in range(8, 12):
        t_kamancheh.seek(S6 + bar * 4)
        t_kamancheh.add(["D4", "F4", "G4", "A4"][bar - 8], 3.4, 0.68)

    t_rebab.seek(S1)
    t_rebab.add("F4", 31.2, 0.44)
    for bar in range(8, 16, 4):
        t_rebab.seek(S1 + bar * 4 + 2.0)
        t_rebab.add(["C5", "E4"][(bar - 8) // 4], 12.0, 0.46)
    t_rebab.seek(S4)
    t_rebab.add("F4", 47.2, 0.20)
    for bar in range(0, 12, 2):
        t_rebab.seek(S6 + bar * 4)
        t_rebab.add(["D4", "G4", "A4", "C5"][(bar // 2) % 4], 3.4, 0.52)
    t_rebab.seek(S6 + 48)
    t_rebab.add("D4", 22.0, 0.42)

    for start in (S2, S5):
        for bar in range(0, 16, 2):
            t_tanbur.seek(start + bar * 3.5)
            t_tanbur.add(am_ch[(bar // 2) % 4], 6.4, 0.54)
    for bar in range(0, 12, 4):
        t_tanbur.seek(S6 + bar * 4 + 2.0)
        t_tanbur.add(["F4,A4", "B4,D5", "C5,E5"][bar // 4], 12.0, 0.48)
    t_tanbur.seek(S6 + 48)
    t_tanbur.add("D4,F4,A4", 22.0, 0.42)

    cana_s3 = [
        [
            (0.0, 0, 0.38, 0.68),
            (0.5, 2, 0.34, 0.62),
            (1.25, 3, 0.38, 0.66),
            (2.0, 4, 0.40, 0.70),
            (2.75, 2, 0.34, 0.62),
            (3.25, 1, 0.36, 0.64),
        ],
        [
            (0.25, 1, 0.36, 0.64),
            (1.0, 3, 0.40, 0.68),
            (1.5, 4, 0.34, 0.64),
            (2.25, 2, 0.38, 0.66),
            (3.0, 0, 0.40, 0.68),
            (3.5, 3, 0.34, 0.62),
        ],
        [
            (0.0, 2, 0.40, 0.68),
            (0.75, 4, 0.36, 0.66),
            (1.5, 3, 0.38, 0.68),
            (2.0, 1, 0.34, 0.62),
            (2.5, 2, 0.38, 0.66),
            (3.25, 4, 0.36, 0.66),
        ],
        [
            (0.0, 3, 0.36, 0.66),
            (0.5, 4, 0.38, 0.70),
            (1.25, 2, 0.36, 0.64),
            (1.75, 1, 0.34, 0.62),
            (2.5, 0, 0.40, 0.68),
            (3.25, 2, 0.38, 0.64),
        ],
    ]
    cana_44 = [
        [
            (0.0, 0, 0.42, 0.66),
            (0.75, 2, 0.38, 0.64),
            (1.5, 1, 0.36, 0.62),
            (2.25, 3, 0.42, 0.68),
            (3.25, 4, 0.38, 0.64),
        ],
        [
            (0.25, 2, 0.38, 0.64),
            (1.0, 3, 0.42, 0.68),
            (1.75, 4, 0.38, 0.66),
            (2.5, 2, 0.40, 0.64),
            (3.25, 1, 0.38, 0.62),
        ],
        [
            (0.0, 1, 0.40, 0.66),
            (0.75, 3, 0.40, 0.68),
            (1.5, 4, 0.38, 0.66),
            (2.25, 2, 0.38, 0.64),
            (3.0, 0, 0.42, 0.66),
        ],
        [
            (0.0, 3, 0.40, 0.68),
            (0.75, 4, 0.38, 0.66),
            (1.75, 2, 0.40, 0.64),
            (2.5, 1, 0.38, 0.64),
            (3.25, 3, 0.40, 0.68),
        ],
    ]
    for start, bars in [(S1 + 32, 8), (S3, 16), (S6, 12)]:
        for bar in range(bars):
            b0 = start + bar * 4
            sc = ["D3", "F3", "G3", "A3", "C4"] if start != S3 else ["D3", "F#3", "G3", "A3", "C4"]
            pat = cana_s3[bar % 4] if start == S3 else cana_44[bar % 4]
            for off, idx, d, v in pat:
                t_cumbus.seek(b0 + off)
                t_cumbus.add(sc[(idx + (bar // 2)) % 5], d, v)

    # ------------------------------------------------------------------
    # 4. Interlocking percussion
    # ------------------------------------------------------------------
    t_ghatam = Lane()
    t_tombak = Lane()
    t_riq = Lane()
    t_kanjira = Lane()
    t_pakhawaj = Lane()

    ghat_s3 = [
        [
            (0.25, "A3", 0.66),
            (0.75, "D4", 0.68),
            (1.5, "F#3", 0.64),
            (2.25, "C4", 0.66),
            (3.25, "F#3", 0.64),
        ],
        [
            (0.25, "A3", 0.64),
            (1.0, "D4", 0.70),
            (1.75, "A3", 0.66),
            (2.5, "C4", 0.68),
            (3.0, "D4", 0.64),
            (3.75, "C4", 0.68),
        ],
        [
            (0.0, "F#3", 0.68),
            (0.75, "C4", 0.64),
            (1.25, "D4", 0.68),
            (2.0, "A3", 0.66),
            (2.75, "D4", 0.68),
            (3.5, "A3", 0.64),
        ],
        [
            (0.25, "A3", 0.66),
            (0.75, "D4", 0.68),
            (1.25, "F#3", 0.66),
            (1.75, "A3", 0.68),
            (2.25, "C4", 0.70),
            (2.75, "D4", 0.72),
            (3.25, "F#3", 0.68),
            (3.75, "C4", 0.72),
        ],
    ]
    for bar in range(16):
        b0 = S3 + bar * 4
        for off, p, v in ghat_s3[bar % 4]:
            t_ghatam.seek(b0 + off)
            t_ghatam.add(p, 0.22, v)
    ghat_s5 = [
        [(0.25, "E4", 0.64), (1.25, "C4", 0.62), (2.25, "A3", 0.64), (3.0, "G3", 0.60)],
        [(0.0, "A3", 0.64), (0.75, "E4", 0.66), (1.75, "D4", 0.62), (2.75, "C4", 0.64)],
        [
            (0.25, "C4", 0.62),
            (1.0, "E4", 0.66),
            (2.0, "A3", 0.64),
            (2.5, "G3", 0.62),
            (3.0, "A3", 0.66),
        ],
        [
            (0.25, "E4", 0.68),
            (0.75, "D4", 0.64),
            (1.5, "C4", 0.66),
            (2.25, "A3", 0.66),
            (3.0, "G3", 0.68),
        ],
    ]
    for bar in range(16):
        b0 = S5 + bar * 3.5
        for off, p, v in ghat_s5[bar % 4]:
            t_ghatam.seek(b0 + off)
            t_ghatam.add(p, 0.30, v)

    tomb_s2 = [
        [(0.0, "A2", 0.58), (0.75, "E3", 0.54), (1.5, "A2", 0.56), (2.5, "C3", 0.56)],
        [(0.0, "A2", 0.56), (1.0, "E3", 0.58), (1.75, "C3", 0.54), (2.75, "E3", 0.58)],
        [
            (0.0, "E3", 0.58),
            (0.75, "A2", 0.56),
            (1.5, "D3", 0.58),
            (2.25, "C3", 0.54),
            (3.0, "A2", 0.56),
        ],
        [
            (0.0, "A2", 0.60),
            (0.5, "C3", 0.54),
            (1.25, "E3", 0.58),
            (2.0, "A2", 0.58),
            (2.75, "D3", 0.60),
        ],
    ]
    for bar in range(16):
        b0 = S2 + bar * 3.5
        for off, p, v in tomb_s2[bar % 4]:
            t_tombak.seek(b0 + off)
            t_tombak.add(p, 0.30, v)
    tomb_s5 = [
        [(0.0, "E3", 0.60), (0.75, "A2", 0.58), (1.75, "D3", 0.60), (2.75, "C3", 0.58)],
        [(0.0, "A2", 0.60), (1.0, "D3", 0.62), (1.5, "E3", 0.58), (2.5, "A2", 0.60)],
        [
            (0.0, "E3", 0.62),
            (0.75, "C3", 0.58),
            (1.5, "A2", 0.60),
            (2.25, "D3", 0.62),
            (3.0, "E3", 0.58),
        ],
        [
            (0.0, "A2", 0.64),
            (0.5, "E3", 0.60),
            (1.25, "D3", 0.62),
            (2.0, "C3", 0.60),
            (2.75, "A2", 0.64),
        ],
    ]
    for bar in range(16):
        b0 = S5 + bar * 3.5
        for off, p, v in tomb_s5[bar % 4]:
            t_tombak.seek(b0 + off)
            t_tombak.add(p, 0.32, v)

    riq_pats = [
        [(0.25, "D4", 0.62), (1.5, "A4", 0.66), (2.75, "F4", 0.64), (3.75, "C5", 0.66)],
        [(0.5, "F4", 0.64), (1.25, "A4", 0.66), (2.25, "D4", 0.62), (3.5, "C5", 0.68)],
        [
            (0.25, "D4", 0.64),
            (1.0, "F4", 0.62),
            (1.75, "A4", 0.68),
            (2.75, "C5", 0.66),
            (3.5, "F4", 0.64),
        ],
        [
            (0.0, "A4", 0.66),
            (0.75, "D4", 0.64),
            (1.5, "F4", 0.66),
            (2.25, "A4", 0.68),
            (3.0, "C5", 0.70),
            (3.75, "D4", 0.68),
        ],
    ]
    for si, (start, bars) in enumerate([(S1 + 32, 8), (S3, 16), (S6, 12)]):
        for bar in range(bars):
            b0 = start + bar * 4
            for off, p, v in riq_pats[(bar + si) % 4]:
                t_riq.seek(b0 + off)
                t_riq.add(p, 0.18, v)

    kanj_pats = [
        [(0.75, "D2", 0.72), (1.75, "A2", 0.68), (3.0, "D2", 0.74)],
        [(0.5, "G2", 0.70), (1.5, "D2", 0.74), (2.75, "A2", 0.70), (3.5, "C2", 0.68)],
        [(0.75, "D2", 0.74), (2.0, "C2", 0.70), (2.5, "A2", 0.68), (3.25, "D2", 0.74)],
        [
            (0.25, "A2", 0.70),
            (1.25, "D2", 0.74),
            (2.25, "G2", 0.72),
            (3.0, "A2", 0.72),
            (3.75, "D2", 0.76),
        ],
    ]
    for si, (start, bars) in enumerate([(S3, 16), (S6, 12)]):
        for bar in range(bars):
            b0 = start + bar * 4
            for off, p, v in kanj_pats[(bar + si) % 4]:
                t_kanjira.seek(b0 + off)
                t_kanjira.add(p, 0.34, v)

    anchor_pats = [
        [(0.0, "D1", 0.85, 0.80), (2.0, "A1", 0.75, 0.74)],
        [(0.0, "D1", 0.75, 0.78), (1.5, "G1", 0.60, 0.68), (2.5, "A1", 0.75, 0.74)],
        [(0.0, "D1", 0.85, 0.82), (2.0, "C2", 0.70, 0.72), (3.25, "A1", 0.55, 0.70)],
        [
            (0.0, "G1", 0.75, 0.78),
            (1.75, "A1", 0.65, 0.74),
            (2.75, "C2", 0.55, 0.72),
            (3.5, "D1", 0.40, 0.78),
        ],
    ]
    for si, (start, bars) in enumerate([(S1 + 32, 8), (S3, 16), (S6, 12)]):
        for bar in range(bars):
            b0 = start + bar * 4
            for off, p, d, v in anchor_pats[(bar + si) % 4]:
                t_pakhawaj.seek(b0 + off)
                t_pakhawaj.add(p, d, v)

    # ------------------------------------------------------------------
    # 5. FOUNDATION: EVOLVING 4-BAR ATLAS BASS & TR-909 DRUMS
    # ------------------------------------------------------------------
    t_bass = Lane()
    t_kit = Lane()

    hi_map = {"D1": "D2", "G1": "G2", "A1": "A2", "C2": "C3"}
    pass_map = {"D1": "F1", "G1": "A1", "A1": "C2", "C2": "A1"}
    for si, (start, bars, roots) in enumerate(
        [
            (S1 + 32, 8, ["D1", "G1", "A1", "C2"]),
            (S3, 16, ["D1", "C2", "G1", "A1"]),
            (S6, 12, ["D1", "G1", "A1", "C2"]),
        ]
    ):
        for bar in range(bars):
            b0 = start + bar * 4
            r = roots[(bar // 2) % 4]
            rh = hi_map[r]
            rp = pass_map[r]
            m = (bar + si) % 4
            if m == 0:
                notes = [(0.0, r, 1.5, 0.88), (2.0, r, 1.25, 0.82), (3.5, rp, 0.40, 0.76)]
            elif m == 1:
                notes = [
                    (0.0, r, 1.0, 0.88),
                    (1.5, rp, 0.85, 0.80),
                    (2.5, r, 0.90, 0.84),
                    (3.5, rh, 0.40, 0.78),
                ]
            elif m == 2:
                notes = [(0.0, r, 1.25, 0.90), (1.75, rh, 0.75, 0.80), (2.75, r, 0.80, 0.84)]
            else:
                notes = [
                    (0.0, r, 0.90, 0.90),
                    (1.25, rp, 0.65, 0.82),
                    (2.25, rh, 0.65, 0.84),
                    (3.25, rp, 0.60, 0.80),
                ]
            for off, p, d, v in notes:
                t_bass.seek(b0 + off)
                t_bass.add(p, d, v)

    atlas_kit = [
        [
            (0.0, "C2", 0.94),
            (0.25, "F#4", 0.54),
            (0.625, "C2", 0.72),
            (1.0, "D3", 0.92),
            (1.375, "F#4", 0.56),
            (1.75, "C2", 0.80),
            (2.125, "F#4", 0.58),
            (2.5, "C2", 0.88),
            (3.0, "D3", 0.94),
            (3.375, "A4", 0.64),
            (3.75, "D3", 0.54),
        ],
        [
            (0.0, "C2", 0.94),
            (0.50, "F#4", 0.52),
            (1.0, "D3", 0.92),
            (1.25, "D3", 0.44),
            (1.625, "C2", 0.82),
            (2.0, "F#4", 0.54),
            (2.5, "C2", 0.88),
            (2.875, "A4", 0.62),
            (3.0, "D3", 0.94),
            (3.5, "F#4", 0.56),
            (3.75, "C2", 0.76),
        ],
        [
            (0.0, "C2,F#4", 0.96),
            (0.375, "F#4", 0.50),
            (0.75, "C2", 0.78),
            (1.0, "D3", 0.92),
            (1.5, "A4", 0.60),
            (2.0, "C2", 0.90),
            (2.375, "F#4", 0.54),
            (2.75, "D3", 0.50),
            (3.0, "D3", 0.94),
            (3.375, "F#4", 0.52),
            (3.75, "A4", 0.66),
        ],
        [
            (0.0, "C2", 0.96),
            (0.25, "F#4", 0.52),
            (0.75, "D3", 0.48),
            (1.0, "D3", 0.94),
            (1.5, "C2", 0.82),
            (2.0, "C2,A4", 0.90),
            (2.5, "D3", 0.64),
            (2.875, "C2", 0.80),
            (3.0, "D3", 0.96),
            (3.375, "D3", 0.76),
            (3.625, "D3", 0.80),
            (3.875, "A4", 0.70),
        ],
    ]
    scherzo_kit = [
        [
            (0.0, "C2", 0.96),
            (0.375, "F#4", 0.50),
            (0.5, "F#4", 0.56),
            (0.75, "C2", 0.74),
            (1.0, "D3", 0.94),
            (1.5, "F#4", 0.56),
            (1.75, "D3", 0.48),
            (2.0, "C2", 0.92),
            (2.5, "F#4", 0.54),
            (3.0, "D3", 0.96),
            (3.5, "A4", 0.64),
            (3.75, "D3", 0.52),
        ],
        [
            (0.0, "C2", 0.96),
            (0.5, "A4", 0.58),
            (0.875, "C2", 0.76),
            (1.0, "D3", 0.94),
            (1.375, "F#4", 0.54),
            (1.75, "C2", 0.82),
            (2.25, "D3", 0.52),
            (2.5, "C2", 0.90),
            (3.0, "D3", 0.96),
            (3.375, "F#4", 0.54),
            (3.75, "C2", 0.78),
        ],
        [
            (0.0, "C2,F#4", 0.98),
            (0.375, "C2", 0.72),
            (0.75, "F#4", 0.52),
            (1.0, "D3", 0.94),
            (1.5, "D3", 0.50),
            (1.875, "C2", 0.80),
            (2.25, "A4", 0.62),
            (2.625, "C2", 0.88),
            (3.0, "D3", 0.96),
            (3.5, "F#4", 0.56),
            (3.75, "A4", 0.66),
        ],
        [
            (0.0, "C2", 0.96),
            (0.375, "D3", 0.48),
            (0.75, "C2", 0.80),
            (1.0, "D3", 0.96),
            (1.375, "F#4", 0.54),
            (1.75, "C2", 0.84),
            (2.0, "C2", 0.92),
            (2.5, "D3", 0.68),
            (2.875, "D3", 0.72),
            (3.0, "D3", 0.98),
            (3.375, "D3", 0.78),
            (3.75, "A4", 0.72),
        ],
    ]
    for si, (start, bars) in enumerate([(S1 + 32, 8), (S3, 16), (S6, 12)]):
        bank = scherzo_kit if start == S3 else atlas_kit
        for bar in range(bars):
            b0 = start + bar * 4
            for off, p, v in bank[(bar + si) % 4]:
                t_kit.seek(b0 + off)
                t_kit.add(p, 0.10, v)

    # Five eighths per call, with alternating fifths and single notes.
    t_poly = Lane()

    def add_poly25(
        seg_start: float,
        seg_end: float,
        notes: list[str],
        v_hi: float = 0.94,
        dyads: list[str] | None = None,
    ) -> None:
        pos = seg_start
        idx = 0
        while pos + 1.75 <= seg_end:
            bar_i = int((pos - seg_start) // 4.0)
            vel = v_hi if (bar_i % 3 != 2) else v_hi - 0.10
            dur = 0.62 if (idx % 3 == 0) else 0.85
            t_poly.seek(pos)
            if dyads and idx % 4 == 0:
                t_poly.add(dyads[(idx // 4 + bar_i) % len(dyads)], dur, min(0.96, vel + 0.02))
            else:
                t_poly.add(
                    notes[(idx + bar_i) % len(notes)], dur, vel if idx % 2 == 0 else vel - 0.08
                )
            if (idx + bar_i) % 4 != 3:
                t_poly.seek(pos + 1.25)
                t_poly.add(notes[(idx + 3 + bar_i) % len(notes)], 0.45, 0.68)
                if idx % 6 == 2 and pos + 2.15 <= seg_end:
                    t_poly.seek(pos + 1.75)
                    t_poly.add(notes[(idx + 5 + bar_i) % len(notes)], 0.35, 0.60)
            pos += 2.5
            idx += 1

    # S1 second half (beats 32..62): 5:4 D-Dorian polymeter entry with open-fifth dyads
    add_poly25(
        S1 + 32.0,
        S2 - 1.0,
        ["A4", "C5", "D5", "F5", "E5", "C5", "B4", "G4"],
        0.90,
        dyads=["D5,A5", "F5,C6", "A5,E6", "G5,D6"],
    )
    # S2 (beats 64..119): 5:7 A-Aeolian chamber canon with fifth answers
    add_poly25(
        S2 + 0.5,
        S3 - 1.0,
        ["A4", "C5", "E5", "D5", "G5", "E5", "B4", "C5"],
        0.92,
        dyads=["A4,E5", "C5,G5", "D5,A5", "E5,B5"],
    )
    # S3 (beats 120..183): 5:4 D-Mixolydian scherzo polymeter with accented fifth dyads
    add_poly25(
        S3 + 0.5,
        S4 - 1.0,
        ["D5", "F#5", "A5", "G5", "E5", "C5", "B4", "A4"],
        0.94,
        dyads=["D5,A5", "F#5,C#6", "G5,D6", "E5,B5"],
    )
    # S4 hushed F-Lydian sanctuary glints with #4 (B4) and 9th (G5) antiphonal bell pairs
    for b_off, pt, v in [
        (5.5, "C5,G5", 0.52),
        (10.5, "B4", 0.46),
        (15.0, "A4,E5", 0.52),
        (21.0, "G5,D6", 0.48),
        (25.5, "E5", 0.50),
        (33.0, "B4,F5", 0.50),
        (37.0, "D5,A5", 0.48),
        (40.5, "E5,B5", 0.54),
    ]:
        t_poly.seek(S4 + b_off)
        t_poly.add(pt, 1.50, v)
    # S5 (beats 232..287): 5:7 transposed canon reprise with open D-Dorian 9th/11th triads
    add_poly25(
        S5 + 0.5,
        S6 - 1.0,
        ["D5", "F5", "A5", "G5", "C5", "E5", "D5", "B4"],
        0.92,
        dyads=["D5,A5,E6", "F5,C6", "C5,G5,D6", "A5,E6"],
    )
    # S6 (beats 288..336): 5:4 Atlas coda polymeter + cascading D-Dorian closing chimes
    add_poly25(
        S6 + 0.5,
        S6 + 44.5,
        ["A4", "C5", "D5", "F5", "G5", "E5", "C5", "B4"],
        0.92,
        dyads=["D5,A5,E6", "F5,C6,G6", "G5,D6", "A4,E5"],
    )
    t_poly.seek(S6 + 45.5)
    t_poly.add("E5,B5", 1.25, 0.56)
    t_poly.seek(S6 + 47.0)
    t_poly.add("G5,D6", 1.00, 0.52)
    t_poly.seek(S6 + 48.5)
    t_poly.add("A4,D5,F5", 7.5, 0.62)

    return {
        "meta": {
            "title": "D-Dorian Atlas — The Returning Stair",
            "artist": "chirpers",
            "album": "Demo Tape",
            "track": 1,
            "year": 2026,
        },
        "about": (
            "Demo Tape track 1 v72, z150 pin 491252fc. The Returning Stair: ankle bells and "
            "bow harp answer a five-eighth whistle call in groups of 3+2+2. The answer turns "
            "backwards in the 7/8 canon and climbs again in the 4/4 scherzo. Chamorro, "
            "Makonde and Selkup, five modes each; the Makonde layers use five calibrated gains."
        ),
        "event_stable": True,
        "tempo": [
            {"at": f"{S1}b", "bpm": 104, "meter": "4/4"},
            {"at": f"{S2}b", "bpm": 104, "meter": "7/8"},
            {"at": f"{S3}b", "bpm": 126, "meter": "4/4"},
            {"at": f"{S4}b", "bpm": 71, "meter": "3/4"},
            {"at": f"{S5}b", "bpm": 104, "meter": "7/8"},
            {"at": f"{S6}b", "bpm": 104, "meter": "4/4"},
        ],
        "tracks": [
            {
                "name": "atlas-makonde-dimbila-chamorro-kulu",
                "pan": -0.22,
                "gain": "-4.2dB",
                "auto": {
                    "sw": {
                        "points": pts_list(
                            [(0, 0.25), (96, 0.72), (192, 0.35), (288, 0.85), (END, 0.30)]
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
                "score": t_g1.text(),
            },
            {
                "name": "atlas-makonde-chipekwa-selkup-parang",
                "pan": 0.22,
                "gain": "-4.2dB",
                "auto": {
                    "sw": {
                        "points": pts_list(
                            [(0, 0.30), (112, 0.78), (216, 0.34), (312, 0.82), (END, 0.28)]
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
                "score": t_g2.text(),
            },
            {
                "name": "scherzo-chamorro-piao-selkup-shur",
                "pan": -0.34,
                "gain": "-4.4dB",
                "patch": {
                    "synth": {
                        "layers": [
                            _CM("piao", 0.54, 0.58, 0.56, 0.58),
                            _SK("shur", 0.46, 0.56, 0.54, 0.58),
                        ],
                        "amp": "a=4ms d=180ms s=0.76 r=170ms",
                    },
                },
                "score": t_g3.text(),
            },
            {
                "name": "scherzo-makonde-njuga-chamorro-belembao",
                "pan": 0.34,
                "gain": "-4.4dB",
                "patch": {
                    "extends": "makonde-njuga",
                    "synth": {
                        "layers": [
                            _MK("njuga", 0.54, 0.56, 0.54, 0.44),
                            _CM("belembao", 0.46, 0.56, 0.54, 0.58),
                        ],
                        "amp": "a=4ms d=180ms s=0.76 r=170ms",
                    },
                },
                "score": t_g4.text(),
            },
            {
                "name": "fugue-selkup-parang-chamorro-kulu",
                "pan": -0.26,
                "gain": "-3.8dB",
                "patch": {
                    "synth": {
                        "layers": [
                            _SK("parang", 0.54, 0.56, 0.54, 0.58),
                            _CM("kulu", 0.46, 0.56, 0.54, 0.58),
                        ],
                        "amp": "a=6ms d=185ms s=0.78 r=175ms",
                    },
                },
                "score": t_baroque.text(),
            },
            {
                "name": "atlas-makonde-mkulungwa-selkup-pyngyr",
                "pan": -0.18,
                "gain": "-1.2dB",
                "patch": {
                    "extends": "makonde-mkulungwa",
                    "synth": {
                        "layers": [
                            _MK("mkulungwa", 0.54, 0.55, 0.56, 0.46),
                            _SK("pyngyr", 0.46, 0.55, 0.56, 0.58),
                        ],
                        "amp": "a=3ms d=175ms s=0.74 r=165ms",
                    },
                },
                "score": t_paraguay.text(),
            },
            {
                "name": "sanctuary-makonde-lipiko-chamorro-haggan",
                "pan": 0.0,
                "gain": "-4.8dB",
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
                "score": t_konghou.text(),
            },
            {
                "name": "stair-makonde-njuga-selkup-tyldy",
                "pan": -0.53,
                "gain": "-0.8dB",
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
                "score": t_saung.text(),
            },
            {
                "name": "scherzo-makonde-chipekwa-chamorro-kaskabet",
                "pan": -0.20,
                "gain": "-1.2dB",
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
                "score": t_clarsach.text(),
            },
            {
                "name": "atlas-makonde-mkulungwa-selkup-taz-cascade",
                "pan": 0.28,
                "gain": "-1.0dB",
                "patch": {
                    "extends": "makonde-mkulungwa",
                    "synth": {
                        "layers": [
                            _MK("mkulungwa", 0.54, 0.56, 0.54, 0.44),
                            _SK("taz", 0.46, 0.56, 0.56, 0.58),
                        ],
                        "amp": "a=3ms d=180ms s=0.74 r=170ms",
                    },
                },
                "score": t_santur.text(),
            },
            {
                "name": "scherzo-makonde-dimbila-selkup-shur-solo",
                "pan": -0.32,
                "gain": "-0.6dB",
                "patch": {
                    "extends": "makonde-dimbila",
                    "synth": {
                        "layers": [
                            _MK("dimbila", 0.54, 0.54, 0.56, 0.46),
                            _SK("shur", 0.48, 0.56, 0.56, 0.58),
                        ],
                        "amp": "a=3ms d=175ms s=0.74 r=165ms",
                    },
                },
                "score": t_kamancheh.text(),
            },
            {
                "name": "sanctuary-makonde-lipiko-selkup-pyngyr-drone",
                "pan": -0.14,
                "gain": "+2.2dB",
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
                "score": t_rebab.text(),
            },
            {
                "name": "fugue-chamorro-kulu-selkup-parang-counter",
                "pan": 0.18,
                "gain": "+1.6dB",
                "patch": {
                    "synth": {
                        "layers": [
                            _CM("kulu", 0.54, 0.56, 0.54, 0.58),
                            _SK("parang", 0.46, 0.56, 0.54, 0.58),
                        ],
                        "amp": "a=6ms d=185ms s=0.78 r=175ms",
                    },
                },
                "score": t_tanbur.text(),
            },
            {
                "name": "atlas-makonde-chipekwa-chamorro-piao",
                "pan": 0.32,
                "gain": "+2.4dB",
                "patch": {
                    "synth": {
                        "layers": [
                            _MK("chipekwa", 0.54, 0.56, 0.54, 0.44),
                            _CM("piao", 0.46, 0.56, 0.54, 0.58),
                        ],
                        "amp": "a=6ms d=185ms s=0.78 r=175ms",
                    },
                },
                "score": t_cumbus.text(),
            },
            {
                "name": "scherzo-chamorro-haggan-makonde-lipiko",
                "pan": -0.36,
                "gain": "+0.4dB",
                "patch": {
                    "synth": {
                        "layers": [
                            _CM("haggan", 0.54, 0.54, 0.56, 0.58),
                            _MK("lipiko", 0.46, 0.52, 0.58, 0.46),
                        ],
                        "amp": "a=2ms d=175ms s=0.72 r=160ms",
                    },
                },
                "score": t_ghatam.text(),
            },
            {
                "name": "fugue-selkup-tyldy-chamorro-belembao",
                "pan": 0.36,
                "gain": "-2.6dB",
                "patch": {
                    "synth": {
                        "layers": [
                            _SK("tyldy", 0.54, 0.54, 0.56, 0.58),
                            _CM("belembao", 0.46, 0.54, 0.58, 0.58),
                        ],
                        "amp": "a=2ms d=175ms s=0.72 r=160ms",
                    },
                },
                "score": t_tombak.text(),
            },
            {
                "name": "atlas-chamorro-kaskabet-selkup-taz-shimmer",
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
                "score": t_riq.text(),
            },
            {
                "name": "scherzo-chamorro-belembao-makonde-mkulungwa",
                "pan": 0.42,
                "gain": "+1.4dB",
                "patch": {
                    "synth": {
                        "layers": [
                            _CM("belembao", 0.54, 0.54, 0.56, 0.58),
                            _MK("mkulungwa", 0.46, 0.54, 0.56, 0.46),
                        ],
                        "amp": "a=2ms d=175ms s=0.72 r=160ms",
                    },
                },
                "score": t_kanjira.text(),
            },
            {
                "name": "atlas-chamorro-haggan-selkup-pyngyr",
                "pan": 0.0,
                "gain": "-4.2dB",
                "patch": {
                    "synth": {
                        "layers": [
                            _CM("haggan", 0.56, 0.52, 0.54, 0.58),
                            _SK("pyngyr", 0.48, 0.54, 0.54, 0.58),
                        ],
                        "amp": "a=2ms d=175ms s=0.72 r=160ms",
                    },
                },
                "score": t_pakhawaj.text(),
            },
            {
                "name": "atlas-bass-chamorro-haggan-selkup-pyngyr",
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
                "score": t_bass.text(),
            },
            {
                "name": "atlas-makonde-njuga-chamorro-piao-selkup-shur-polyrhythm",
                "pan": 0.49,
                "gain": "+1.8dB",
                "auto": {
                    "sw": {
                        "points": pts_list(
                            [
                                (0, 0.30),
                                (64, 0.76),
                                (120, 0.82),
                                (184, 0.28),
                                (228, 0.76),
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
                    "echobox kind=sde3000 time=0.36 feedback=0.36 mod_depth=0.24 "
                    "tone=0.66 spread=0.72 mix=0.28",
                ],
                "score": t_poly.text(),
            },
            {
                "name": "atlas-kit-compex",
                "pan": 0.0,
                "gain": "-3.2dB",
                "patch": {
                    "extends": "drumbox-tr909",
                    "fx": [
                        "limitbox kind=compex drive=0.64 release=0.46 tone=0.66 "
                        "iron=0.68 spread=0.46 mix=0.58"
                    ],
                },
                "score": t_kit.text(),
            },
        ],
        "master": {
            "gain": "0.0dB",
            "fx": [
                "gain gain=+0.4dB",
                "filter kind=hp cutoff=26Hz",
                "filter kind=lowshelf cutoff=145Hz gain=+10.5dB",
                "filter kind=peak cutoff=230Hz q=0.90 gain=-3.0dB",
                "filter kind=peak cutoff=1850Hz q=0.75 gain=-2.6dB",
                "filter kind=highshelf cutoff=5200Hz gain=-5.2dB",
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
