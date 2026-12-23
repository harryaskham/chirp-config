"""Motorik 9/8 Carnival — The Long Step, Demo Tape t5 v59, z150.

A three-eighth stride walks through four positions in the 9/8 bar.
Conch and whistle exchange roles halfway through, then turn back in the coda.
"""

from __future__ import annotations

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "songs" / "chirpers14-t5.yaml"

S1 = 0
S2 = S1 + 16 * 4
S3 = S2 + 16 * 9 // 2
S4 = S3 + 16 * 4
S5 = S4 + 16 * 3
S6 = S5 + 18 * 4
END = S6 + 12 * 9 // 2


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
    # ------------------------------------------------------------------
    # 1. Motorik leads and chords
    # ------------------------------------------------------------------
    t_g1 = Lane()
    t_g2 = Lane()
    t_g3 = Lane()
    t_g4 = Lane()

    g_theme = [
        ("G4", 1.25, 0.84),
        ("B4", 0.75, 0.78),
        ("D5", 1.0, 0.86),
        ("E5", 1.0, 0.84),
        ("F#5", 1.25, 0.88),
        ("D5", 0.75, 0.78),
        ("B4", 2.0, 0.80),
        ("A4", 1.25, 0.80),
        ("B4", 0.75, 0.76),
        ("C5", 1.0, 0.82),
        ("E5", 1.0, 0.86),
        ("D5", 1.0, 0.84),
        ("B4", 1.0, 0.80),
        ("G4", 2.0, 0.80),
    ]
    for start in [S1, S1 + 16, S1 + 32, S1 + 48, S5, S5 + 16, S5 + 32, S5 + 48]:
        t_g1.seek(start)
        for p, d, v in g_theme:
            t_g1.add(p, d, v)
    s6_fanfare = [
        [("G4", 1.0, 0.80), ("B4", 1.0, 0.82), ("D5", 1.0, 0.84), ("E5", 1.5, 0.86)],
        [("F#5", 1.0, 0.86), ("E5", 1.0, 0.82), ("D5", 1.0, 0.80), ("B4", 1.5, 0.78)],
        [("C5", 1.0, 0.82), ("E5", 1.0, 0.84), ("G5", 1.0, 0.88), ("F#5", 1.5, 0.84)],
        [("E5", 1.0, 0.84), ("D5", 1.0, 0.80), ("B4", 1.0, 0.78), ("A4", 1.5, 0.76)],
    ]
    for bar in range(5, 9):
        t_g1.seek(S6 + bar * 4.5)
        for p_n, d_n, v_n in s6_fanfare[(bar - 5) % 4]:
            t_g1.add(p_n, d_n, v_n)
    t_g1.seek(S6 + 9 * 4.5)
    t_g1.add("E5", 1.5, 0.78)
    t_g1.add("B4", 1.5, 0.76)
    t_g1.add("G4", 1.5, 0.74)
    t_g1.add("G4,B4,D5", 3.8, 0.66)

    em_ch = ["E3,G3,B3,D#4", "C3,E3,G3,B3", "A2,C3,E3,G3", "B2,D#3,F#3,A3"]
    for bar in range(16):
        t_g2.seek(S2 + bar * 4.5)
        t_g2.add(em_ch[bar % 4], 4.0, 0.64)
    ab_ch = ["Ab3,C4,Eb4,G4", "Bb3,D4,F4,Ab4", "F3,Ab3,C4,Eb4", "Eb3,G3,Bb3,D4"]
    for i in range(4):
        t_g2.seek(S4 + i * 12)
        t_g2.add(ab_ch[i], 10.6, 0.22)
    for bar in range(10):
        t_g2.seek(S6 + bar * 4.5)
        t_g2.add(em_ch[bar % 4], 4.0, 0.66)
    t_g2.seek(S6 + 45.0)
    t_g2.add("G3,B3,D4", 3.8, 0.56)

    for bar in range(16):
        b0 = S2 + bar * 4.5
        arp = [
            ["E4", "G4", "B4", "D#5"],
            ["C4", "E4", "G4", "B4"],
            ["A4", "C5", "E5", "G5"],
            ["B4", "D#5", "F#5", "A5"],
        ][bar % 4]
        for i, off in enumerate([0.0, 1.0, 2.0, 3.5]):
            t_g3.seek(b0 + off)
            t_g3.add(arp[i], 0.75, 0.72)
    for bar in range(16):
        b0 = S5 + bar * 4
        for off in (0.5, 2.5):
            t_g3.seek(b0 + off)
            t_g3.add(["G4,B4", "A4,C5", "B4,D5", "C5,E5"][bar % 4], 0.45, 0.70)
    for bar in range(10):
        b0 = S6 + bar * 4.5
        arp = [
            ["E4", "G4", "B4", "D#5"],
            ["C4", "E4", "G4", "B4"],
            ["A4", "C5", "E5", "G5"],
            ["B4", "D#5", "F#5", "A5"],
        ][bar % 4]
        for i, off in enumerate([0.0, 1.0, 2.0, 3.5]):
            t_g3.seek(b0 + off)
            t_g3.add(arp[i], 0.75, 0.72)

    g_ch = ["G3,B3,D4", "C4,E4,G4", "D4,F#4,A4", "E3,G3,B3"]
    gmix_ch = ["G3,B3,D4,F4", "F3,A3,C4,E4", "C3,E3,G3,Bb3", "D3,F#3,A3,C4"]
    for bar in range(16):
        b0 = S1 + bar * 4
        ch = g_ch[(bar // 2) % 4]
        for off, d in [(0.0, 0.45), (0.75, 0.40), (1.5, 0.45), (2.5, 0.45), (3.25, 0.45)]:
            t_g4.seek(b0 + off)
            t_g4.add(ch, d, 0.72)
    for bar in range(16):
        b0 = S3 + bar * 4
        ch = gmix_ch[(bar // 2) % 4]
        for off, d in [(0.0, 0.65), (1.0, 0.50), (1.75, 0.50), (2.75, 0.60), (3.5, 0.40)]:
            t_g4.seek(b0 + off)
            t_g4.add(ch, d, 0.78)
    for bar in range(16):
        b0 = S5 + bar * 4
        ch = g_ch[(bar // 2) % 4]
        for off, d in [(0.0, 0.45), (0.75, 0.40), (1.5, 0.45), (2.5, 0.45), (3.25, 0.45)]:
            t_g4.seek(b0 + off)
            t_g4.add(ch, d, 0.72)

    # ------------------------------------------------------------------
    # 2. Low drum fifths
    # ------------------------------------------------------------------
    t_konghou = Lane()
    for bar in range(16):
        t_konghou.seek(S2 + bar * 4.5)
        t_konghou.add(["E2,B2", "C2,G2", "A1,E2", "B1,F#2"][bar % 4], 3.8, 0.74)
    gaita_s3 = [
        [(0.0, 1.25, 0.78), (1.75, 1.0, 0.72), (3.0, 0.75, 0.70)],
        [(0.0, 1.50, 0.76), (2.25, 1.25, 0.74)],
        [(0.25, 1.0, 0.74), (1.50, 1.0, 0.76), (2.75, 1.0, 0.72)],
        [(0.0, 1.25, 0.78), (1.50, 0.75, 0.72), (2.50, 1.25, 0.76)],
    ]
    for bar in range(16):
        b0 = S3 + bar * 4
        r = ["G2,D3", "F2,C3", "C3,G3", "D3,A3"][(bar // 2) % 4]
        for off, d, v in gaita_s3[bar % 4]:
            t_konghou.seek(b0 + off)
            t_konghou.add(r, d, v)
    for bar in range(11):
        t_konghou.seek(S6 + bar * 4.5)
        t_konghou.add(["G2,D3", "C2,G2", "D2,A2", "E2,B2"][bar % 4], 3.8, 0.74)

    # ------------------------------------------------------------------
    # 3. Cascades and solo
    # ------------------------------------------------------------------
    t_santur = Lane()
    t_kamancheh = Lane()

    zeze_maj = [
        [
            (0.25, "G4", 0.45, 0.68),
            (1.0, "B4", 0.40, 0.64),
            (1.75, "D5", 0.45, 0.72),
            (2.75, "E5", 0.45, 0.70),
            (3.5, "D5", 0.35, 0.62),
        ],
        [
            (0.0, "A4", 0.45, 0.68),
            (0.75, "C5", 0.40, 0.64),
            (1.5, "D5", 0.45, 0.70),
            (2.5, "G5", 0.45, 0.74),
            (3.25, "E5", 0.45, 0.66),
        ],
        [
            (0.25, "B4", 0.45, 0.70),
            (1.25, "A4", 0.40, 0.64),
            (2.0, "G4", 0.45, 0.68),
            (2.75, "D5", 0.45, 0.72),
            (3.5, "C5", 0.35, 0.64),
        ],
        [
            (0.0, "E5", 0.45, 0.72),
            (0.75, "D5", 0.40, 0.66),
            (1.5, "B4", 0.45, 0.68),
            (2.25, "A4", 0.45, 0.64),
            (3.0, "G4", 0.50, 0.70),
        ],
    ]
    zeze_mix = [
        [
            (0.25, "G4", 0.40, 0.72),
            (1.0, "F4", 0.40, 0.66),
            (1.75, "C5", 0.42, 0.74),
            (2.75, "D5", 0.42, 0.72),
            (3.5, "Bb4", 0.35, 0.64),
        ],
        [
            (0.0, "C5", 0.42, 0.72),
            (0.75, "Bb4", 0.40, 0.66),
            (1.5, "G4", 0.42, 0.70),
            (2.5, "F4", 0.42, 0.68),
            (3.25, "D5", 0.45, 0.74),
        ],
        [
            (0.25, "D5", 0.42, 0.74),
            (1.25, "C5", 0.40, 0.68),
            (2.0, "Bb4", 0.42, 0.70),
            (2.75, "G4", 0.42, 0.72),
            (3.5, "F4", 0.35, 0.66),
        ],
        [
            (0.0, "F5", 0.42, 0.74),
            (0.75, "D5", 0.40, 0.70),
            (1.5, "C5", 0.42, 0.68),
            (2.25, "Bb4", 0.42, 0.70),
            (3.0, "G4", 0.48, 0.72),
        ],
    ]
    for bar in range(16):
        b0 = S1 + bar * 4
        for off, p, d, v in zeze_maj[bar % 4]:
            t_santur.seek(b0 + off)
            t_santur.add(p, d, v)
    oct_up = {"F4": "F5", "G4": "G5", "Bb4": "Bb5", "C5": "C6", "D5": "D6", "F5": "F6"}
    for bar in range(16):
        b0 = S3 + bar * 4
        for off, p, d, v in zeze_mix[bar % 4]:
            t_santur.seek(b0 + off)
            t_santur.add(oct_up[p] if bar >= 8 else p, d, v + (0.06 if bar >= 8 else 0.0))
    for bar in range(16):
        b0 = S5 + bar * 4
        for off, p, d, v in zeze_maj[bar % 4]:
            t_santur.seek(b0 + off)
            t_santur.add(p, d, v)

    kam_98_pats = [
        [
            (0.0, "E4", 0.48, 0.70),
            (0.75, "B4", 0.44, 0.66),
            (1.5, "E4", 0.46, 0.68),
            (2.5, "G4", 0.48, 0.68),
            (3.25, "B4", 0.50, 0.70),
        ],
        [
            (0.0, "G4", 0.48, 0.70),
            (1.0, "F#4", 0.44, 0.66),
            (1.75, "E4", 0.48, 0.68),
            (2.75, "D#5", 0.50, 0.72),
            (3.5, "B4", 0.52, 0.68),
        ],
        [
            (0.0, "A4", 0.48, 0.68),
            (0.75, "G4", 0.44, 0.66),
            (1.5, "F#4", 0.48, 0.68),
            (2.25, "G4", 0.46, 0.70),
            (3.0, "B4", 0.55, 0.72),
        ],
        [
            (0.0, "B4", 0.46, 0.72),
            (0.75, "A4", 0.44, 0.68),
            (1.5, "G4", 0.46, 0.68),
            (2.5, "F#4", 0.50, 0.70),
            (3.25, "D#4", 0.55, 0.72),
        ],
    ]
    s3_muk = [
        [
            (0.0, "G4", 0.55, 0.80),
            (1.0, "F4", 0.45, 0.74),
            (2.0, "C5", 0.60, 0.82),
            (3.0, "Bb4", 0.50, 0.78),
        ],
        [
            (0.5, "D5", 0.55, 0.82),
            (1.5, "C5", 0.45, 0.76),
            (2.5, "G4", 0.55, 0.78),
            (3.25, "F4", 0.50, 0.76),
        ],
    ]
    for bar in range(16):
        b0 = S2 + bar * 4.5
        for off, p, d, v in kam_98_pats[bar % 4]:
            t_kamancheh.seek(b0 + off)
            t_kamancheh.add(p, d, v)
    for bar in range(8, 16):
        b0 = S3 + bar * 4
        for off, p, d, v in s3_muk[bar % 2]:
            t_kamancheh.seek(b0 + off)
            t_kamancheh.add(p, d, v)
    for bar in range(11):
        b0 = S6 + bar * 4.5
        for off, p, d, v in kam_98_pats[(bar + 1) % 4]:
            t_kamancheh.seek(b0 + off)
            t_kamancheh.add(p, d, v)

    # ------------------------------------------------------------------
    # 4. Cross-pulses and the long step
    # Leave S4 clear.
    # ------------------------------------------------------------------
    t_ghatam = Lane()
    t_tombak = Lane()
    t_riq = Lane()
    t_kanjira = Lane()
    t_pakhawaj = Lane()

    # S1, S3 & S5: 5-against-4 (2.5-beat cycle) accented percussion locking with t_duel polymeter
    ghatam_pitches = ["G3", "D4", "B3", "E4", "A3"]
    for si, (start, seg_len) in enumerate([(S1, 64.0), (S3, 64.0), (S5, 64.0)]):
        pos = start
        cyc = 0
        while pos + 0.5 <= start + seg_len - 0.25:
            t_ghatam.seek(pos)
            t_ghatam.add(ghatam_pitches[(cyc + si) % 5], 0.34, 0.88 if cyc % 2 == 0 else 0.80)
            if pos + 1.0 <= start + seg_len - 0.25:
                t_ghatam.seek(pos + 1.0)
                t_ghatam.add(ghatam_pitches[(cyc + 2 + si) % 5], 0.26, 0.64)
            if pos + 1.5 <= start + seg_len - 0.25 and cyc % 3 != 2:
                t_ghatam.seek(pos + 1.5)
                t_ghatam.add(ghatam_pitches[(cyc + 4 + si) % 5], 0.26, 0.70)
            pos += 2.5
            cyc += 1

    tombak_pats = [
        [
            (0.0, "E2", 0.80),
            (1.0, "B2", 0.68),
            (2.0, "E3", 0.74),
            (3.25, "B2", 0.72),
            (4.0, "E2", 0.66),
        ],
        [
            (0.0, "E2", 0.82),
            (1.5, "E3", 0.72),
            (2.5, "B2", 0.68),
            (3.5, "E3", 0.76),
            (4.0, "B2", 0.66),
        ],
        [
            (0.0, "B1", 0.78),
            (1.0, "E2", 0.74),
            (2.0, "B2", 0.70),
            (3.0, "E3", 0.76),
            (3.75, "B2", 0.70),
        ],
        [
            (0.0, "E2", 0.84),
            (0.75, "B2", 0.66),
            (1.5, "E3", 0.74),
            (2.5, "B2", 0.70),
            (3.25, "E3", 0.78),
            (4.0, "E2", 0.72),
        ],
    ]
    for si, (start, bars) in enumerate([(S2, 16), (S6, 11)]):
        for bar in range(bars):
            b0 = start + bar * 4.5
            for off, p, v in tombak_pats[(bar + si) % 4]:
                t_tombak.seek(b0 + off)
                t_tombak.add(p, 0.34, v)

    riq_9 = [
        [(0.75, "E4", 0.64), (2.25, "B4", 0.66), (3.75, "G4", 0.68)],
        [(0.5, "G4", 0.64), (1.75, "E4", 0.68), (3.25, "B4", 0.68)],
        [(0.75, "B4", 0.66), (2.0, "G4", 0.64), (3.5, "E4", 0.70)],
    ]
    # S1: 5-against-4 (2.5b) rattle shimmer
    riq_notes = ["D4", "G4", "A4", "E4", "B4"]

    def add_riq_poly54(start: float, seg_len: float, si: int) -> None:
        pos = start
        cyc = 0
        while pos + 0.3 <= start + seg_len - 0.25:
            t_riq.seek(pos)
            t_riq.add(riq_notes[(cyc + si) % 5], 0.24, 0.84 if cyc % 2 == 0 else 0.74)
            if pos + 1.25 <= start + seg_len - 0.25:
                t_riq.seek(pos + 1.25)
                t_riq.add(riq_notes[(cyc + 3 + si) % 5], 0.20, 0.58)
            pos += 2.5
            cyc += 1

    add_riq_poly54(S1, 64.0, 0)
    # S2: 7-eighth (3.5b) polymetric bell pulse crossing 9/8 (4.5b) bars
    pos = S2
    cyc = 0
    while pos + 0.3 <= S2 + 72.0 - 0.25:
        t_riq.seek(pos)
        t_riq.add(["E4", "B4", "G4", "D5"][cyc % 4], 0.26, 0.82 if cyc % 2 == 0 else 0.72)
        if pos + 1.5 <= S2 + 72.0 - 0.25:
            t_riq.seek(pos + 1.5)
            t_riq.add(["G4", "E4", "B4", "A4"][cyc % 4], 0.22, 0.58)
        pos += 3.5
        cyc += 1
    add_riq_poly54(S5, 64.0, 1)
    for bar in range(11):
        b0 = S6 + bar * 4.5
        for off, p, v in riq_9[(bar + 1) % 3]:
            t_riq.seek(b0 + off)
            t_riq.add(p, 0.24, v)

    # Four strides span nine eighths. The extra eighth migrates to the left
    # one stride per bar; the upper and lower players swap leads after eight bars.
    # Generate the two scores from the same clock so no attack can be doubled.
    def long_step(lane: Lane, upper: bool, coda: bool) -> None:
        start = S6 if coda else S2
        high = ("G5", "F#5", "E5", "D5", "B4", "D5", "E5", "A5")
        low = ("E3", "C3", "A2", "B2") if not coda else ("G3", "C3", "D3", "E3")
        for bar in range(8 if coda else 16):
            long_index = bar % 4 if coda else 3 - bar % 4
            tick = 0
            for step in range(4):
                long = step == long_index
                length = 3 if long else 2
                treble = (step + bar // 8 + int(coda)) % 2 == 0
                if treble == upper:
                    lane.seek(start + (bar * 9 + tick) / 2)
                    if upper:
                        degree = (bar + step) % len(high)
                        note = high[degree]
                        if long:
                            note += "," + high[(degree + 3) % len(high)]
                    else:
                        note = low[bar % len(low)] if long else ("D3" if coda else "B3")
                    lane.add(note, 1.04 if long else 0.42, 0.90 if long else 0.66)
                tick += length
            assert tick == 9

    long_step(t_kanjira, upper=False, coda=False)
    for si, start in enumerate((S3, S5)):
        for bar in range(16):
            b0 = start + bar * 4
            pat = (
                [(0.75, "G2", 0.74), (1.75, "D3", 0.68), (3.0, "G2", 0.76)]
                if (bar + si) % 2 == 0
                else [(0.5, "D3", 0.70), (2.0, "G2", 0.76), (3.25, "D3", 0.72)]
            )
            for off, p, v in pat:
                t_kanjira.seek(b0 + off)
                t_kanjira.add(p, 0.36, v)
    long_step(t_kanjira, upper=False, coda=True)

    for kind, start, bars, r0, r1 in [
        ("4", S1, 16, "G1", "D2"),
        ("9", S2, 16, "E1", "B1"),
        ("4", S3, 16, "G1", "D2"),
        ("4", S5, 16, "G1", "D2"),
        ("9", S6, 11, "G1", "D2"),
    ]:
        for bar in range(bars):
            if kind == "4":
                b0 = start + bar * 4
                if bar % 2 == 0:
                    t_pakhawaj.seek(b0)
                    t_pakhawaj.add(r0, 0.85, 0.82)
                    t_pakhawaj.seek(b0 + 2.0)
                    t_pakhawaj.add(r1, 0.75, 0.76)
                else:
                    t_pakhawaj.seek(b0)
                    t_pakhawaj.add(r0, 0.75, 0.80)
                    t_pakhawaj.seek(b0 + 1.5)
                    t_pakhawaj.add("C2", 0.65, 0.72)
                    t_pakhawaj.seek(b0 + 2.75)
                    t_pakhawaj.add(r1, 0.70, 0.76)
            else:
                b0 = start + bar * 4.5
                t_pakhawaj.seek(b0)
                t_pakhawaj.add(r0, 0.90, 0.80)
                t_pakhawaj.seek(b0 + (2.5 if bar % 2 == 0 else 2.25))
                t_pakhawaj.add(r1, 0.80, 0.74)

    # ------------------------------------------------------------------
    # 5. FOUNDATION: EVOLVING 4-BAR MOTORIK BASS & TR-909 KIT (SILENT IN S4)
    # ------------------------------------------------------------------
    t_bass = Lane()
    t_kit = Lane()

    hi_b = {"G1": "G2", "C2": "C3", "D2": "D3", "E1": "E2", "F1": "F2"}
    fifth_b = {"G1": "D2", "C2": "G2", "D2": "A2", "E1": "B1", "F1": "C2"}
    for bar in range(16):
        b0 = S1 + bar * 4
        r = ["G1", "C2", "D2", "E1"][(bar // 2) % 4]
        rh, r5 = hi_b[r], fifth_b[r]
        m = bar % 4
        for k in range(8):
            p = (
                rh
                if (m == 1 and k in (3, 7))
                else (
                    r5
                    if (m == 2 and k in (4, 6))
                    else ((rh if k != 5 else r5) if (m == 3 and k in (2, 5, 7)) else r)
                )
            )
            t_bass.seek(b0 + k * 0.5)
            t_bass.add(p, 0.42, 0.88 if k % 2 == 0 else 0.74)
    for bar in range(8):
        b0 = S3 + bar * 4
        r = ["G1", "F1", "C2", "D2"][(bar // 2) % 4]
        rh, r5 = hi_b[r], fifth_b[r]
        seq = (
            [r, r, r, r]
            if bar % 4 == 0
            else (
                [r, r5, r, rh]
                if bar % 4 == 1
                else ([r, r, rh, r5] if bar % 4 == 2 else [r, r5, rh, r5])
            )
        )
        for k, p in enumerate(seq):
            t_bass.seek(b0 + k)
            t_bass.add(p, 0.82, 0.86)
    for bar in range(16):
        b0 = S5 + bar * 4
        r = ["G1", "C2", "D2", "E1"][(bar // 2) % 4]
        rh, r5 = hi_b[r], fifth_b[r]
        m = (bar + 1) % 4
        for k in range(8):
            p = (
                rh
                if (m == 1 and k in (3, 7))
                else (
                    r5
                    if (m == 2 and k in (4, 6))
                    else ((rh if k != 5 else r5) if (m == 3 and k in (2, 5, 7)) else r)
                )
            )
            t_bass.seek(b0 + k * 0.5)
            t_bass.add(p, 0.42, 0.88 if k % 2 == 0 else 0.74)

    def add_motorik(start: float, bars: int = 16) -> None:
        pats = [
            [
                (0.0, "C2", 0.96),
                (0.5, "C2,F#4", 0.76),
                (1.0, "D3", 0.94),
                (1.5, "C2,F#4", 0.80),
                (2.0, "C2", 0.94),
                (2.75, "C2", 0.74),
                (3.0, "D3", 0.96),
                (3.5, "A4", 0.66),
            ],
            [
                (0.0, "C2", 0.94),
                (0.5, "F#4", 0.64),
                (1.0, "D3,F#4", 0.92),
                (1.5, "C2", 0.80),
                (2.0, "C2,F#4", 0.94),
                (2.5, "F#4", 0.60),
                (3.0, "D3", 0.96),
                (3.5, "C2,F#4", 0.72),
            ],
            [
                (0.0, "C2,A4", 0.98),
                (0.75, "C2", 0.70),
                (1.0, "D3", 0.94),
                (1.5, "C2,F#4", 0.84),
                (2.0, "C2", 0.92),
                (2.5, "A4", 0.66),
                (2.75, "C2", 0.78),
                (3.0, "D3", 0.96),
            ],
            [
                (0.0, "C2", 0.96),
                (0.5, "C2,F#4", 0.78),
                (1.0, "D3", 0.96),
                (1.5, "C2,F#4", 0.82),
                (2.0, "C2", 0.94),
                (2.5, "D3", 0.74),
                (3.0, "D3,A4", 0.98),
                (3.5, "D3", 0.80),
                (3.75, "C2", 0.70),
            ],
        ]
        for bar in range(bars):
            b0 = start + bar * 4
            for off, p, v in pats[bar % 4]:
                t_kit.seek(b0 + off)
                t_kit.add(p, 0.16, v)

    def add_carnival(start: float, bars: int) -> None:
        cpats = [
            [
                (0.0, "C2", 0.94),
                (0.75, "F#4", 0.54),
                (1.5, "D3", 0.90),
                (2.25, "F#4", 0.52),
                (3.0, "C2", 0.88),
                (3.5, "D3", 0.84),
                (4.0, "A4", 0.60),
            ],
            [
                (0.0, "C2,A4", 0.96),
                (1.0, "F#4", 0.58),
                (1.5, "D3", 0.92),
                (2.5, "C2", 0.76),
                (3.0, "C2,F#4", 0.88),
                (3.5, "D3", 0.86),
            ],
            [
                (0.0, "C2", 0.94),
                (0.5, "F#4", 0.54),
                (1.5, "D3,F#4", 0.90),
                (2.25, "A4", 0.60),
                (3.0, "C2", 0.90),
                (3.5, "D3", 0.82),
                (4.0, "C2", 0.70),
            ],
            [
                (0.0, "C2", 0.96),
                (0.75, "F#4", 0.56),
                (1.5, "D3", 0.92),
                (2.25, "D3", 0.68),
                (3.0, "C2", 0.90),
                (3.5, "D3,A4", 0.90),
                (4.0, "D3", 0.74),
            ],
        ]
        for bar in range(bars):
            b0 = start + bar * 4.5
            for off, p, v in cpats[bar % 4]:
                t_kit.seek(b0 + off)
                t_kit.add(p, 0.16, v)

    add_motorik(S1)
    add_carnival(S2, 16)
    add_motorik(S3, 8)
    add_motorik(S5)
    add_carnival(S6, 11)

    # ------------------------------------------------------------------
    # 6. Bow and ankle-bell duel
    #    S2b: 9/8 (2+2+2+3) call-and-response ornaments
    #    S3b: 3-against-4 dotted-quarter (1.5b) cross-rhythm fanfare over 4/4
    #    S4:  hushed Ab-Lydian sanctuary upper-register answers
    #    S6:  canon finale converging into the final G-major cadence
    # ------------------------------------------------------------------
    t_duel = Lane()

    def add_poly54(
        seg_start: float,
        seg_len: float,
        notes: list[str],
        dyads: list[str] | None = None,
    ) -> None:
        pos = seg_start
        idx = 0
        while pos + 1.5 <= seg_start + seg_len - 0.25:
            bar_i = int((pos - seg_start) // 4.0)
            vel_hi = 0.94 if (bar_i % 3 != 2) else 0.84
            dur_hi = 0.62 if (idx % 3 == 0) else 0.92
            t_duel.seek(pos)
            if dyads and idx % 4 == 0:
                t_duel.add(dyads[(idx // 4 + bar_i) % len(dyads)], dur_hi, min(0.96, vel_hi + 0.02))
            else:
                t_duel.add(
                    notes[(idx + bar_i) % len(notes)],
                    dur_hi,
                    vel_hi if idx % 2 == 0 else vel_hi - 0.12,
                )
            if (idx + bar_i) % 4 != 3:
                t_duel.seek(pos + 1.25)
                t_duel.add(notes[(idx + 3 + bar_i) % len(notes)], 0.45, 0.66)
                if idx % 5 == 2 and pos + 2.15 <= seg_start + seg_len - 0.25:
                    t_duel.seek(pos + 1.75)
                    t_duel.add(notes[(idx + 5 + bar_i) % len(notes)], 0.35, 0.60)
            pos += 2.5
            idx += 1

    # S1: 5-against-4 (2.5-beat) polymeter cycle with open fifths
    add_poly54(
        S1,
        64.0,
        ["G5", "D5", "E5", "B4", "F#5", "D5", "A4", "B4"],
        dyads=["G5,D6", "D5,A5", "E5,B5", "B4,F#5"],
    )

    duel_98 = [
        [
            (0.0, "B4", 0.50, 0.76),
            (0.5, "D#5", 0.50, 0.78),
            (1.0, "E5", 1.0, 0.82),
            (2.25, "G5", 0.75, 0.80),
            (3.0, "F#5", 0.75, 0.76),
            (3.75, "E5", 0.65, 0.78),
        ],
        [
            (0.0, "C5", 0.50, 0.76),
            (0.5, "E5", 0.50, 0.78),
            (1.0, "G5", 1.0, 0.84),
            (2.25, "F#5", 0.75, 0.78),
            (3.0, "E5", 0.75, 0.76),
            (3.75, "D#5", 0.65, 0.80),
        ],
        [
            (0.0, "A4", 0.50, 0.74),
            (0.5, "C5", 0.50, 0.76),
            (1.0, "E5", 1.0, 0.82),
            (2.0, "G5", 1.0, 0.84),
            (3.0, "F#5", 1.25, 0.80),
        ],
        [
            (0.0, "B4", 0.50, 0.78),
            (0.5, "D#5", 0.50, 0.80),
            (1.0, "F#5", 1.0, 0.84),
            (2.25, "A5", 0.75, 0.86),
            (3.0, "G5", 0.75, 0.82),
            (3.75, "F#5", 0.65, 0.78),
        ],
    ]
    # S2 bars 0..7: seven eighths against 9/8 before the ornament duel.
    s2_poly_notes = ["E5,B5", "G5", "F#5", "D#5,B5", "E5", "C5", "B4,F#5", "A4"]
    pos = S2
    cyc = 0
    while pos + 1.0 <= S2 + 36.0 - 0.25:
        t_duel.seek(pos)
        t_duel.add(s2_poly_notes[cyc % len(s2_poly_notes)], 0.72, 0.86 if cyc % 2 == 0 else 0.76)
        if pos + 1.5 <= S2 + 36.0 - 0.25 and cyc % 3 != 2:
            t_duel.seek(pos + 1.5)
            t_duel.add(["B4", "G5", "E5", "F#5"][cyc % 4], 0.45, 0.66)
        pos += 3.5
        cyc += 1
    for bar in range(8, 16):
        b0 = S2 + bar * 4.5
        for off, p_n, d_n, v_n in duel_98[(bar - 8) % 4]:
            t_duel.seek(b0 + off)
            t_duel.add(p_n, d_n, v_n)

    # S3: 5-against-4 (2.5-beat / 10-sixteenth) bow and bells with fifth dyads
    add_poly54(
        S3,
        64.0,
        ["G5", "F5", "D5", "C5", "Bb4", "C5", "D5", "F5"],
        dyads=["G5,D6", "F5,C6", "D5,A5", "C5,G5"],
    )

    # S4 hushed Ab-Lydian sanctuary answers (quiet upper-register #4/9th bell pairs)
    for i, p_n in enumerate(["C5,G5", "D5,A5", "Ab4,Eb5", "Bb4,F5"]):
        t_duel.seek(S4 + i * 12 + 6.0)
        t_duel.add(p_n, 4.2, 0.26)

    # S5: 5-against-4 (2.5-beat) climactic reprise with fifth dyads
    add_poly54(
        S5,
        64.0,
        ["G5", "E5", "D5", "B4", "F#5", "E5", "C5", "B4"],
        dyads=["G5,D6", "E5,B5", "D5,A5", "C5,G5"],
    )

    # S6 bars 4..10 canon finale + G-major unison close
    for bar in range(4, 10):
        b0 = S6 + bar * 4.5
        for off, p_n, d_n, v_n in duel_98[(bar - 4 + 2) % 4]:
            t_duel.seek(b0 + off)
            t_duel.add(p_n, d_n, min(0.86, v_n + 0.02))
    t_duel.seek(S6 + 45.0)
    t_duel.add("B4,D5,G5", 3.8, 0.68)

    # The right-hand echo line takes the upper half of the hocket in 9/8.
    t_sde = Lane()
    # S1 second half: the SDE-3000 answers t_duel every five eighths.
    s1_sde = ["D5,A5", "G5", "E5,B5", "F#5", "D5", "B4,F#5", "A4", "G5,D6"]
    pos_s1 = S1 + 32.0
    k_s1 = 0
    while pos_s1 + 0.75 <= S2 - 1.5:
        t_sde.seek(pos_s1)
        t_sde.add(s1_sde[k_s1 % len(s1_sde)], 0.65, 0.78 if k_s1 % 2 == 0 else 0.68)
        pos_s1 += 2.5
        k_s1 += 1
    long_step(t_sde, upper=True, coda=False)
    # S3b (168..200b, 4/4): bold E-Dorian / Bb-tritone chromatic reed fanfare differentiating S3b
    s3_fan = [
        ("E5,B5", 0.75, 0.90),
        ("G5,D6", 0.50, 0.86),
        ("A#5,E6", 0.75, 0.92),
        ("B5,F#6", 1.00, 0.90),
        ("A5,D6", 0.50, 0.84),
        ("G5,C#6", 0.75, 0.86),
        ("F#5,B5", 1.00, 0.82),
    ]
    for bar in range(8, 16):
        t_sde.seek(S3 + bar * 4 + (0.25 if bar % 2 == 0 else 0.75))
        for pt, d, v in s3_fan[: 5 if bar % 2 == 1 else 7]:
            t_sde.add(pt, d * 0.75, v)
    # S5b (280..318b, 4/4): 5-against-4 (2.5b) SDE-3000 echo pulse building into S6 carnival coda
    s5_sde = ["G5,D6", "E5", "F#5,C#6", "D5", "C5,G5", "B4", "D5,A5", "G5"]
    pos_s5 = S5 + 32.0
    k_s5 = 0
    while pos_s5 + 0.75 <= S6 - 1.5:
        t_sde.seek(pos_s5)
        t_sde.add(s5_sde[k_s5 % len(s5_sde)], 0.70, 0.82 if k_s5 % 2 == 0 else 0.72)
        pos_s5 += 2.5
        k_s5 += 1
    long_step(t_sde, upper=True, coda=True)
    t_sde.seek(S6 + 36)
    t_sde.add("G5,D6", 1.5, 0.66)
    t_sde.seek(S6 + 38.25)
    t_sde.add("B4,G5", 1.8, 0.52)

    return {
        "meta": {
            "title": "Motorik 9/8 Carnival — The Long Step",
            "artist": "chirpers",
            "album": "Demo Tape",
            "track": 5,
            "year": 2026,
        },
        "about": (
            "Demo Tape t5 v59 on z150 pin 491252fc. The Long Step: one extra eighth moves "
            "from the last stride to the first in 9/8. Conch and whistle swap leads over "
            "the seven-eighth rattle pulse, then reverse the walk in the coda. "
            "Chamorro, Makonde and Selkup, five modes each, with five Makonde patch gains."
        ),
        "event_stable": True,
        "tempo": [
            {"at": f"{S1}b", "bpm": 132, "meter": "4/4"},
            {"at": f"{S2}b", "bpm": 108, "meter": "9/8"},
            {"at": f"{S3}b", "bpm": 148, "meter": "4/4"},
            {"at": f"{S4}b", "bpm": 84, "meter": "3/4"},
            {"at": f"{S5}b", "bpm": 132, "meter": "4/4"},
            {"at": f"{S6}b", "bpm": 108, "meter": "9/8"},
        ],
        "tracks": [
            {
                "name": "carnival-makonde-dimbila-chamorro-belembao",
                "pan": -0.22,
                "gain": "-4.2dB",
                "auto": {
                    "sw": {
                        "points": pts_list(
                            [(0, 0.08), (108, 0.94), (216, 0.10), (324, 0.92), (END, 0.12)]
                        )
                    }
                },
                "patch": {
                    "extends": "makonde-dimbila",
                    "synth": {
                        "layers": [
                            _MK("dimbila", 0.56, 0.55, 0.56, 0.42, auto_src="auto.sw"),
                            _CM("belembao", 0.46, 0.56, 0.54, 0.58),
                        ],
                        "amp": "a=8ms d=190ms s=0.80 r=180ms",
                    },
                },
                "score": t_g1.finish(),
            },
            {
                "name": "carnival-makonde-chipekwa-selkup-parang",
                "pan": 0.22,
                "gain": "-4.2dB",
                "auto": {
                    "sw": {
                        "points": pts_list(
                            [(0, 0.10), (117, 0.92), (225, 0.12), (333, 0.94), (END, 0.10)]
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
                "name": "carnival-makonde-mkulungwa-chamorro-piao",
                "pan": -0.34,
                "gain": "-4.4dB",
                "patch": {
                    "extends": "makonde-mkulungwa",
                    "synth": {
                        "layers": [
                            _MK("mkulungwa", 0.54, 0.58, 0.56, 0.46),
                            _CM("piao", 0.46, 0.56, 0.54, 0.58),
                        ],
                        "amp": "a=4ms d=180ms s=0.76 r=170ms",
                    },
                },
                "score": t_g3.finish(),
            },
            {
                "name": "carnival-makonde-njuga-selkup-shur",
                "pan": 0.34,
                "gain": "-4.4dB",
                "auto": {
                    "sw": {"points": pts_list([(0, 0.08), (140, 0.94), (280, 0.90), (END, 0.12)])}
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
                "name": "carnival-makonde-lipiko-chamorro-haggan-selkup-pyngyr",
                "pan": 0.0,
                "gain": "-4.6dB",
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
                "name": "carnival-makonde-chipekwa-chamorro-kaskabet-cascade",
                "pan": 0.28,
                "gain": "-1.0dB",
                "auto": {
                    "sw": {"points": pts_list([(0, 0.08), (140, 0.94), (260, 0.14), (END, 0.12)])}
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
                "name": "carnival-makonde-dimbila-selkup-shur-solo",
                "pan": -0.32,
                "gain": "-0.4dB",
                "auto": {
                    "sw": {"points": pts_list([(0, 0.06), (140, 0.92), (280, 0.90), (END, 0.12)])}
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
                "name": "carnival-makonde-lipiko-chamorro-haggan",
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
                "name": "carnival-makonde-mkulungwa-selkup-tyldy",
                "pan": 0.36,
                "gain": "-2.2dB",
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
                "name": "carnival-chamorro-kaskabet-selkup-taz-shimmer",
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
                "name": "stride-chamorro-kulu-selkup-pyngyr",
                "pan": -0.59,
                "gain": "+0.4dB",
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
                "name": "carnival-chamorro-haggan-selkup-pyngyr",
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
                "name": "carnival-bass-chamorro-haggan-selkup-pyngyr",
                "pan": 0.0,
                "gain": "-3.6dB",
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
                "name": "carnival-makonde-njuga-chamorro-belembao-duel",
                "pan": -0.24,
                "gain": "-2.6dB",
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
                "score": t_duel.finish(),
            },
            {
                "name": "carnival-makonde-njuga-chamorro-piao-selkup-shur-sde",
                "pan": 0.59,
                "gain": "+2.8dB",
                "auto": {
                    "sw": {
                        "points": pts_list(
                            [
                                (0, 0.30),
                                (72, 0.76),
                                (144, 0.82),
                                (216, 0.28),
                                (288, 0.76),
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
                        "echobox kind=sde3000 time=0.27 feedback=0.28 mod_depth=0.14 "
                        "tone=0.58 spread=0.80 mix=0.24"
                    ),
                ],
                "score": t_sde.finish(),
            },
            {
                "name": "carnival-kit-compex",
                "pan": 0.0,
                "gain": "-3.2dB",
                "patch": {
                    "extends": "drumbox-tr909",
                    "fx": [
                        (
                            "limitbox kind=compex drive=0.64 release=0.46 tone=0.66 "
                            "iron=0.68 spread=0.46 mix=0.58"
                        )
                    ],
                },
                "score": t_kit.finish(),
            },
        ],
        "master": {
            "gain": "0.0dB",
            "fx": [
                "gain gain=-1.8dB",
                "filter kind=hp cutoff=28Hz",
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
