"""Last Light on the Estate. The window climbs. Four steps against one falling tune."""

import json
from collections import defaultdict

POINTS = (
    (0, 108),
    (32, 108),
    (96, 116),
    (152, 116),
    (176, 96),
    (208, 96),
    (272, 144),
    (336, 168),
    (400, 168),
    (432, 144),
)
TEMPO = [
    {"at": b, "bpm": x, "ramp": i > 0 and POINTS[i - 1][1] != x} for i, (b, x) in enumerate(POINTS)
]
FORM = [
    ("glass", 8),
    ("lantern", 16),
    ("balconies", 12),
    ("curtains", 12),
    ("west", 20),
    ("climb", 16),
    ("rays", 8),
    ("home", 12),
    ("single", 8),
]
END = 16 * sum(n for _, n in FORM)
# The last three notes of the bow describe the same little fall each time.
BOW = ("G3", "D4", "C4", "B3", "A3", "G3")
LEAN = ("G3", "D4", "E4", "C4", "B3", "A3")
GLINT = ("G3", "D4", "G4", "F#4", "E4", "D4")
INSIDE = ("G3", "D4", "C4", "B3", "G3", "D3")
LINE = (
    BOW,
    BOW,
    BOW,
    LEAN,
    BOW,
    INSIDE,
    BOW,
    LEAN,
    LEAN,
    INSIDE,
    INSIDE,
    BOW,
    LEAN,
    GLINT,
    GLINT,
    LEAN,
    BOW,
    INSIDE,
    BOW,
    LEAN,
    GLINT,
    BOW,
    INSIDE,
    BOW,
)
WHEN = (0.19, 10.05, 21.24, 27.23, 37.22, 48.11)
LENGTH = (8.42, 9.12, 4.66, 7.67, 8.92, 12.16)
HOMES = (
    "ge",
    "gc",
    "ge",
    "cd",
    "ge",
    "cg",
    "ec",
    "cd",
    "ac",
    "eg",
    "eg",
    "gc",
    "ac",
    "ec",
    "cd",
    "ag",
    "ge",
    "ec",
    "ge",
    "ca",
    "cd",
    "ge",
    "gc",
    "gd",
)
GLOW = {
    "g": ("G1", "D2", "A3,B3,F#4"),
    "e": ("E2", "B2", "G3,B3,D4"),
    "a": ("A1", "E2", "G3,C4,E4"),
    "d": ("D2", "A2", "F#3,A3,E4"),
    "c": ("C2", "G2", "E3,B3,D4"),
}
assert len(LINE) == len(HOMES) == END // 64 - 4
# Mix of sliced audio. Length is half a bar. Use an uncut downbeat, leave
# a hole, turn the bow around, repeat the bright edge, return to live audio.
OPENING = [
    (0, 0),
    (4, 0),
    (14, 0.48),
    (32, 0.68),
    (64, 0.46),
    (92, 0.55),
    (96, 0.73),
    (140, 0.69),
    (144, 0.19),
    (172, 0.06),
    (184, 0.22),
    (191, 0.09),
    (192, 0.03),
    (246, 0.03),
    (256, 0),
    (258.5, 0),
    (262, 0.33),
    (268, 0.63),
    (272, 0.17),
    (288, 0.21),
    (304, 0.26),
    (320, 0.34),
    (332, 0.43),
    (336, 0.56),
    (362, 0.61),
    (368, 0.4),
    (384, 0.21),
    (400, 0.04),
    (412, 0.04),
    (416, 0.54),
    (429, 0.32),
    (432, 0),
    (448, 0),
]


def sound(layers, a, d, s, r, filters, **mod):
    return {
        "synth": {
            "layers": layers,
            "amp": {"a": a, "d": d, "s": s, "r": r},
            "filters": filters,
            **mod,
        },
        "play": {"gate": 1, "humanize": {"time": "0ms", "vel": 0}, "vel_sens": 0.61},
    }


def voices():
    cello = {
        "extends": "cello",
        "synth": {
            "pitch": {"value": 0, "mod": [{"src": "lfo.vib", "amount": 0.075}]},
            "amp": {"a": "87ms", "r": "241ms"},
        },
        "fx": [],
    }
    window = sound(
        [
            {"wave": "saw", "unison": 3, "detune": 0.124, "spread": 0.76, "level": "-14dB"},
            {"wave": "sine", "level": "-3dB"},
            {"wave": "triangle", "cents": -6, "level": "-9dB"},
        ],
        "540ms",
        "1.8s",
        0.51,
        "856ms",
        ["hp cutoff=142", "lp cutoff=1750"],
    )
    weight = sound(
        [
            {"wave": "sine"},
            {"wave": "saw", "level": "-16dB", "cents": 3},
            {"wave": "sine", "level": "-12dB", "ratio": 1.997},
        ],
        "16ms",
        "522ms",
        0.56,
        "116ms",
        ["hp cutoff=30", "lp cutoff=223"],
    )
    # A wound string under the glass. Keep the bottom steady even
    # as the finger slides away. The triangle that gives the string
    # its faint buzz also bends the phase of the octave.
    lift = sound(
        [
            {"wave": "sine", "level": "-1dB"},
            {"name": "winding", "wave": "triangle", "ratio": 0.9984, "level": "-11dB"},
            {
                "wave": "sine",
                "ratio": 2,
                "level": {"value": "-16dB", "mod": [{"src": "env.finger", "amount": 9}]},
                "pm": [
                    {
                        "from": "winding",
                        "depth": {"value": 0.06, "mod": [{"src": "env.finger", "amount": 0.62}]},
                    }
                ],
            },
            {"wave": "saw", "ratio": 2.996, "level": "-25dB"},
        ],
        "34ms",
        "580ms",
        0.56,
        "102ms",
        ["hp cutoff=31", "lp cutoff=448"],
        env={"finger": {"a": "101ms", "d": "487ms", "s": 0.09, "r": "73ms"}},
    )
    # A harp made of the window pane itself. The same detuned saw and
    # triangle, with a pure sine folding into a fourth harmonic and back.
    filament = sound(
        [
            {"wave": "saw", "level": "-18dB", "unison": 3, "detune": 0.124, "spread": 0.76},
            {"wave": "triangle", "cents": -6, "level": "-8dB"},
            {"name": "shine", "wave": "sine", "ratio": 3.002, "audible": False},
            {
                "wave": "sine",
                "level": "-2dB",
                "pm": [
                    {
                        "from": "shine",
                        "depth": {"value": 0.04, "mod": [{"src": "env.flash", "amount": 0.44}]},
                    }
                ],
            },
            {
                "wave": "sine",
                "ratio": 4.003,
                "level": {"value": "-25dB", "mod": [{"src": "env.flash", "amount": 9}]},
            },
        ],
        "92ms",
        "460ms",
        0.31,
        "282ms",
        ["hp cutoff=133", "lp cutoff=2630"],
        env={"flash": {"a": "75ms", "d": "333ms", "s": 0.07, "r": "198ms"}},
    )
    # Touch the string at the midpoint without stopping it. Let the lower
    # note die away, leaving a fine unsteady edge against the pure octave.
    harmonic = sound(
        [
            {"name": "grain", "wave": "triangle", "ratio": 1.996, "audible": False},
            {
                "wave": "sine",
                "pm": [
                    {
                        "from": "grain",
                        "depth": {"value": 0.04, "mod": [{"src": "env.rub", "amount": 0.54}]},
                    }
                ],
            },
            {"wave": "triangle", "level": "-10dB", "cents": 4.3},
            {
                "wave": "saw",
                "ratio": 0.5,
                "level": {"value": "-31dB", "mod": [{"src": "env.rub", "amount": 13}]},
                "cents": -2.6,
            },
            {"wave": "sine", "ratio": 2.003, "level": "-17dB"},
            {"type": "noise", "color": "pink", "level": "-34dB"},
        ],
        "158ms",
        "718ms",
        0.67,
        "296ms",
        ["hp cutoff=194", "lp cutoff=3370"],
        env={"rub": {"a": "89ms", "d": "309ms", "s": 0.18, "r": "108ms"}},
    )
    # A high glass resonance under the last inch of each bow, not a fresh tune.
    wire = sound(
        [
            {"wave": "sine"},
            {"wave": "sine", "ratio": 1.503, "level": "-12dB"},
            {"wave": "sine", "ratio": 2.01, "level": "-11dB"},
            {"wave": "sine", "ratio": 3.98, "level": "-23dB"},
        ],
        "193ms",
        "327ms",
        0.23,
        "394ms",
        ["hp cutoff=266", "lp cutoff=5540"],
    )
    # Let one hand pluck while the other still has the bow. A sine pair
    # supplies the body. The fourth partial of the pluck recedes quickly
    # into the sound of a finger touching the next string.
    thumb = sound(
        [
            {"wave": "sine", "ratio": 1.001, "level": "-6dB"},
            {"name": "node", "wave": "sine", "ratio": 4.007, "audible": False},
            {
                "wave": "triangle",
                "cents": -3.1,
                "pm": [
                    {
                        "from": "node",
                        "depth": {"value": 0.018, "mod": [{"src": "env.tap", "amount": 0.26}]},
                    }
                ],
            },
            {"wave": "sine", "ratio": 2.005, "level": "-10dB"},
            {
                "type": "noise",
                "color": "pink",
                "level": {"value": "-61dB", "mod": [{"src": "env.tap", "amount": 32}]},
            },
        ],
        "13ms",
        "345ms",
        0.085,
        "263ms",
        ["hp cutoff=134", "lp cutoff=3290"],
        env={"tap": {"a": "5ms", "d": "76ms", "s": 0, "r": "30ms"}},
    )
    # One string kept vibrating after the bow has left it. The airy edge
    # is a little out of tune; as the finger lifts, the pure core stays.
    stay = sound(
        [
            {"wave": "saw", "level": "-17dB", "cents": 4.4},
            {"wave": "triangle", "level": "-7dB", "cents": -2.7},
            {"name": "air", "wave": "sine", "ratio": 3.006, "audible": False},
            {
                "wave": "sine",
                "pm": [
                    {
                        "from": "air",
                        "depth": {"value": 0.044, "mod": [{"src": "env.lean", "amount": 0.28}]},
                    }
                ],
            },
            {"wave": "sine", "level": "-13dB", "ratio": 2.003},
            {"wave": "sine", "level": "-20dB", "ratio": 5.013},
        ],
        "142ms",
        "795ms",
        0.46,
        "277ms",
        ["hp cutoff=202", "lp cutoff=2590"],
        env={"lean": {"a": "203ms", "d": "604ms", "s": 0.12, "r": "91ms"}},
        pitch={"value": 0, "mod": [{"src": "env.lean", "amount": -0.063}]},
    )
    # The rim sounds first. Let it bend into the pitch of the glass.
    # Keep some fingertip noise even on the long swings.
    rim = sound(
        [
            {"name": "lip", "wave": "sine", "ratio": 2.71, "audible": False},
            {
                "wave": "sine",
                "pm": [
                    {
                        "from": "lip",
                        "depth": {"value": 0.014, "mod": [{"src": "env.rub", "amount": 0.51}]},
                    }
                ],
            },
            {"wave": "triangle", "ratio": 0.999, "level": "-10dB"},
            {
                "wave": "sine",
                "ratio": 3.003,
                "level": {"value": "-26dB", "mod": [{"src": "env.rub", "amount": 12}]},
            },
            {
                "type": "noise",
                "color": "pink",
                "level": {"value": "-62dB", "mod": [{"src": "env.rub", "amount": 24}]},
            },
        ],
        "21ms",
        "428ms",
        0.34,
        "207ms",
        ["hp cutoff=155", "lp cutoff=3140"],
        env={"rub": {"a": "9ms", "d": "131ms", "s": 0.06, "r": "40ms"}},
        pitch={"value": 0, "mod": [{"src": "env.rub", "amount": 0.13}]},
    )
    chop = {
        "type": "chop",
        "length": "1/2",
        "slices": 8,
        "pattern": ". _ r2 2 . 5 5 .",
        "swing": 0.578,
        "mix": {"value": 0, "mod": [{"src": "auto.slats", "amount": 1}]},
    }
    return {
        "amber": (
            cello,
            -9.2,
            -0.06,
            -6,
            [
                "hp cutoff=116",
                "lp cutoff=3860",
                chop,
                "tape drive=.12 warmth=.56",
                "peak cutoff=1040 gain=-3.7dB q=1.1",
            ],
        ),
        "lastpane": (
            cello,
            -17,
            0.29,
            -6,
            ["hp cutoff=309", "lp cutoff=2850", "tape drive=.16 warmth=.51"],
        ),
        "neon": (
            wire,
            -15,
            0.25,
            -4,
            ["chorus mix=.29", "delay time=3/16 feedback=.24 tone=3880 ping_pong=true mix=.21"],
        ),
        "touch": (harmonic, -13.2, 0.059, -7, ["tape drive=.16 warmth=.49", "chorus mix=.12"]),
        "rim": (rim, -15.6, -0.13, -8, ["tape drive=.15 warmth=.53"]),
        "stay": (stay, -17.3, 0.099, -7, ["tape drive=.19 warmth=.44"]),
        "thumb": (thumb, -16.8, -0.15, -8, ["tape drive=.14 warmth=.52"]),
        "window": (window, -18, 0.04, -8, ["tremolo rate=.74hz depth=.26"]),
        "thread": (filament, -14.95, -0.045, -7, ["tape drive=.13 warmth=.5"]),
        "weight": (weight, -12, 0, None, ["tape drive=.23 warmth=.53"]),
        "lift": (lift, -12.25, 0, None, ["tape drive=.19 warmth=.55"]),
        "shoe": ("break-kit", -8, 0, None, ["hp cutoff=43", "lp cutoff=1850"]),
        "zip": ("break-kit", -10, 0.11, -17, ["hp cutoff=175", "lp cutoff=3710"]),
        "sand": ("brush-kit", -10, -0.19, -17, ["hp cutoff=2760", "lp cutoff=9540"]),
    }


def score(events):
    out = []
    cursor = 0
    for t, n, d, w in sorted(events):
        assert t >= cursor - 1e-6 and d > 0 and 0 < w <= 1, (t, n, d, w, cursor)
        if t > cursor + 1e-6:
            out.append(f"R/{(t - cursor) / 4:.8f}b")
        out.append(f"{n}/{d / 4:.8f}b@{w:.4f}")
        cursor = t + d
    assert cursor < END
    out.append(f"R/{(END - cursor) / 4:.8f}b")
    return " ".join(out)


# At first the D is caught in the gaps of the half-bar cut. The
# same key stays down twice as long on each visit. By Curtains
# the original four-bar tune takes eight bars to come to rest.
HOLD = {2: 2, 4: 4, 6: 8, 8: 16, 11: 16, 12: 32, 14: 32, 15: 16, 16: 8, 18: 4, 20: 2}
LONG = (
    ("D4", 10.54, 31.57),
    ("C4", 42.46, 11.63),
    ("B3", 54.72, 19.01),
    ("A3", 74.63, 21.08),
    ("G3", 96.31, 29.47),
)


# Half of each turn lives on a different floor. Take one note off
# the held chord, then two, then all three. Each moving note comes
# from that two-bar chord, even when the entire chord has let go.
UNFASTEN = {
    1: (0, 1),
    2: (0, 1),
    3: (1, 1),
    4: (0, 2),
    5: (2, 2),
    6: (0, 2),
    7: (2, 3),
    8: (0, 3),
    12: (1, 2),
    13: (2, 2),
    14: (0, 2),
    15: (3, 3),
    16: (0, 3),
    18: (3, 0),
    19: (2, 2),
    20: (0, 2),
    21: (1, 1),
    22: (0, 0),
}


def split_light(cell, j, light):
    lift = UNFASTEN.get(cell, (0, 0))[j]
    if not lift:
        return light, []
    low, mid, high = light.split(",")
    keep = ",".join((low, mid, high)[: 3 - lift])
    # In the first half answer Loose Change with three and seven
    # sixteenths. In the second half turn them back to seven and three.
    start = 4.28 if cell <= 8 else 2.28
    ticks = (0, 3, 10, 16, 19, 26) if cell <= 8 else (0, 7, 10, 16, 23, 26)
    # One distant light to begin with; only at the full opening do
    # both halves of the bar turn over in the glass.
    if lift == 1:
        notes = (high,)
        ticks = (22,) if cell == 21 and j else (10,)
    elif cell == 19 and j:
        # Give the third attack to the two E's in the high window.
        notes = (high, mid)
    elif cell in (13, 14) and j:
        # Let the middle finger stay down on B then A while the
        # pluck crosses above and below it. Give the G time to clear.
        keep = mid
        notes = (low, high) if cell == 13 else (high, low)
        ticks = (0, 7) if cell == 13 else (7, 10)
    elif lift == 2:
        notes = (high, mid, high)
    elif cell == 16:
        notes = (high, mid, low, mid, high, low)
    elif cell in (7, 8):
        notes = (low, high, mid)
    else:
        notes = (low, high, mid, high, mid, low)
    events = []
    for i, pitch in enumerate(notes):
        gap = ticks[i + 1] - ticks[i] if i + 1 < len(notes) else 31.78 - start - ticks[i]
        events.append(
            (
                start + ticks[i],
                pitch,
                min(gap - 0.31, 6.12 if i == 0 else 5.25),
                (0.79, 0.59, 0.74, 0.69, 0.6, 0.72)[i]
                * (0.82 if cell < 4 or cell > 20 else 0.74 if cell in (12, 13, 14) else 1),
            )
        )
    return keep, events


# Start at the end of the falling line. Bring the harmonic forward
# one note at a time. At the second window it arrives before the
# middle of the stroke. Take a little longer to leave the wood on
# the two high falls. Always begin on the low G. Give five notes
# to the upper voice, then two. Bring B and A home on the bow.
TOUCH = {
    2: (0.75, (5,)),
    3: (0.75, (4, 5)),
    4: (0.625, (3, 4, 5)),
    5: (0.5, (2, 3, 5)),
    6: (0.5, (5,)),
    7: (0.5, (1, 2, 3, 4, 5)),
    8: (0.375, (0, 2, 4, 5)),
    11: (0.75, (5,)),
    12: (0.5, (3, 4, 5)),
    13: (0.5, (2, 3, 4, 5)),
    14: (0.375, (1, 2, 3, 5)),
    15: (0, (1, 2, 3, 4, 5)),
    16: (0, (1, 2)),
    17: (0.375, (1, 3)),
    18: (0.5, (1,)),
    19: (0.5, (1, 3)),
    20: (0.625, (1,)),
    21: (0.75, (1,)),
}


# The low part reads the falling tune backwards. Keep the first
# two plucks on the old bass rhythm, then wait a little longer
# for the C to catch up. Catch the B with the next breath of bow.
# On the way home play the whole line right way up. Never double
# the bass; if the counterweight stops the original string returns.
CLIMB = ("G1", "A1", "B1", "C2", "D2", "G2")
RISE = {
    2: (2, (0.70, 10.16)),
    3: (3, (0.70, 10.16, 19.29)),
    4: (4, (0.70, 10.16, 16.29, 21.39)),
    5: (4, (0.70, 10.16, 16.29, 21.39)),
    6: (5, (0.70, 10.16, 19.29, 27.36, 37.48)),
    7: (6, (0.70, 10.16, 19.29, 27.36, 37.48, 51.29)),
    8: (6, (0.70, 10.16, 19.29, 27.36, 37.48, 51.29)),
    11: (2, (0.70, 21.10)),
    12: (4, (0.70, 10.16, 27.36, 37.48)),
    13: (5, (0.70, 10.16, 19.29, 32.70, 48.25)),
    14: (6, (0.70, 10.16, 19.29, 27.36, 34.21, 51.29)),
    15: (-6, (0.70, 10.16, 19.29, 37.48, 47.35, 58.70)),
    16: (-6, (0.70, 10.16, 21.34, 27.36, 37.48, 51.29)),
    17: (-5, (0.70, 10.16, 19.29, 27.36, 42.16)),
    18: (-5, (0.70, 10.16, 19.29, 32.70, 42.16)),
    19: (-4, (0.70, 10.16, 19.29, 37.48)),
    20: (-3, (0.70, 10.16, 19.29)),
    21: (-2, (0.70, 10.16)),
}


def counterweight(rows):
    for cell, (count, starts) in RISE.items():
        base = cell * 64
        old = [e for e in rows["weight"] if int(e[0] // 64) == cell]
        # First take two attacks, then a bar pair, then all four bars.
        n = abs(count)
        assert n == len(starts)
        take = 6 if cell == 13 else n
        stop = 64.70 if take == len(old) else old[take][0] - base
        for hit in old[:take]:
            rows["weight"].remove(hit)
        notes = CLIMB if count > 0 else ("G1", "D2", "C2", "B1", "A1", "G1")
        if cell == 12:
            notes = ("G1", "A1", "C2", "B1")
        if cell == 13:
            # A single long B under F sharp and E. Let the bow
            # turn back to D before moving the low string again.
            notes = ("G1", "A1", "B1", "B1", "D2")
        # Leave the high C in the next phrase to Touch alone.
        # A held B already sounds under it in the middle.
        for j, t in enumerate(starts):
            gap = (starts[j + 1] if j + 1 < n else stop) - t
            length = min(gap - 1.28, (7.22, 4.04, 6.06, 7.22, 5.33, 8.55)[j])
            if cell in (8, 11, 12, 13, 14, 15):
                length = gap - 1.65
            level = (0.78, 0.54, 0.61, 0.71, 0.55, 0.66)[j]
            if cell in (4, 5) and j == 3:
                length = 4.37
            if cell == 12 and j == 2:
                length = 6.44
            if cell == 18 and j == 2:
                length = 4.67
            if cell == 8 and j == 5:
                length = 8.55  # retain the breath before the solo
            # Learn the C one step at a time. On the third climb
            # D takes the weight, then the top G slips away early.
            if cell in (6, 7, 8) and j == 3:
                length, level = ((3.67, 0.46), (4.86, 0.53), (6.12, 0.61))[cell - 6]
            if cell == 8 and j == 4:
                length = 8.15
            if cell == 13 and j == 4:
                length, level = 8.86, 0.48
            if cell == 14 and j >= 3:
                length, level = ((5.14, 0.48), (8.56, 0.57), (9.34, 0.57))[j - 3]
            # The fingers come away in reverse order. Keep a little
            # more of the space between one step and the next each
            # time. Drop the last G just behind the shoe, not on it.
            if cell == 15 and j >= 2:
                length, level = ((12.18, 0.56), (6.46, 0.63), (5.09, 0.49), (3.88, 0.47))[j - 2]
            if cell == 16 and j == 2:
                continue
            if cell == 13 and j == 3:
                a, p, _, w = rows["lift"].pop()
                assert p == notes[j]
                rows["lift"].append((a, p, base + t + length - a, w))
            else:
                rows["lift"].append((base + t, notes[j], length, level))


# Each time the repeated D slows down the low answer grows longer.
# D A G is the figure in the high window with the last two notes
# folded down. After the long notes, wind the spring back up.
SWINGS = {
    # Leave a beat after the first answer and widen again before A.
    2: ".D...D.D.D...D..",
    4: ".D.A.D.A",
    6: ".A.G",
    8: ".G",
    11: "..",
    12: "D",
    14: "G",
    15: "AG",
    16: "DAG.",
    18: ".A.D",
    20: ".D.A.-.A",
}


def pendulum(rows):
    held = rows["stay"]
    rows["stay"] = []
    for cell in range(24):
        keys = [e for e in held if int(e[0] // 64) == cell]
        for note, (a, p, d, v) in zip(SWINGS.get(cell, "." * len(keys)), keys, strict=True):
            if note == ".":
                rows["stay"].append((a, p, d, v))
                continue
            if note == "-":
                # Neon and the far bow have that D already.
                assert p == "D4" and cell == 20
                continue
            pitch = {"D": "D4", "A": "A3", "G": "G3"}[note]
            if cell in (12, 14, 15):
                # Keep the front of the long note in the string.
                # The glass comes in on a flick of the other hand.
                length = 10 if cell != 15 else 7
                rows["stay"].append((a, p, length, v))
                a += length
                d -= length
            if cell in (12, 14):
                # Swing back up at the second window. Release the
                # upper G before the bow leans down on F sharp.
                first, last = ("D4", "G3") if cell == 12 else ("G4", "D4")
                rows["rim"].extend(
                    [
                        (a, first, 4.8, 0.68),
                        (a + 7, "A3", 6.32, 0.52),
                        (a + 14, last, d - 14, 0.62),
                    ]
                )
                continue
            if cell == 15 and note == "G":
                d = 5.86
            rows["rim"].append((a, pitch, d, v * (1.12 if d < 6 else 0.9)))

    # Give the second A the same held G as the first. Instead of
    # crowding the bow, let Thread take two beats away, then
    # join the B already on its way down to G.
    boundary = 16 * 64 + 34.28
    until = boundary + 8
    thread = []
    for a, n, d, v in rows["thread"]:
        if boundary - 1e-6 <= a < until:
            if a + d <= until:
                assert n == "D4"
                continue
            assert n == "B3"
            d = a + d - until
            a = until
        thread.append((a, n, d, v))
    rows["thread"] = thread
    rim = []
    for a, n, d, v in rows["rim"]:
        if int(a // 64) == 12 and n == "D4":
            # Give D back to Thumb.
            d = 1.54
        if int(a // 64) == 14 and n == "G4":
            # Wait for the octave to leave the bow.
            end = next(b + l for b, p, l, _ in rows["amber"] if p == n and b // 64 == 14)
            a, d = end, a + d - end
        rim.append((a, n, d, v))
    rows["rim"] = rim


# Turn a stroke over. Instead of lifting the finger from the string
# and letting the upper partial finish, start up there and let the
# bow take the weight of the note when it lands. First just the C,
# next C and A, then let the pluck lead. Leave the first G alone.
CATCH = {
    7: {3: 0.5},
    12: {3: 0.5, 5: 0.5},
    15: {3: 0, 4: 0.5, 5: 0.5},
    16: {2: 0.5},
    17: {3: 0.625},
    19: {3: 0.5},
}


def long_e(rows):
    """Carry one E further each time. Thread and the bow exchange places."""

    def carry(cell, first, *following):
        def find(chair, t, pitch):
            (event,) = [
                r for r in rows[chair] if r[1] == pitch and abs(r[0] - cell * 64 - t) < 1e-6
            ]
            return event

        for other in following:
            a, _, _, _ = find(*other)
            chair = first[0]
            note = find(*first)
            start, pitch, _, v = note
            assert a > start
            rows[chair].remove(note)
            rows[chair].append((start, pitch, a - start, v))
            first = other

    # One motion from the little pluck through the bow to the octave.
    for cell in (7, 8, 12):
        carry(cell, ("thumb", 19.28, "E4"), ("amber", 21.24, "E4"))
    carry(12, ("thread", 12.28, "E4"), ("thumb", 19.28, "E4"))

    # Clear the D beside it. Put the held note after the pluck this time.
    def move(chair, cell, pitch, pos, start, end):
        (event,) = [r for r in rows[chair] if r[1] == pitch and abs(r[0] - cell * 64 - pos) < 1e-6]
        rows[chair].remove(event)
        rows[chair].append((64 * cell + start, pitch, end - start, event[3]))

    move("stay", 12, "D4", 10.54, 16.54, 20.54)
    carry(
        12,
        ("amber", 10.05, "D4"),
        ("thumb", 13.16, "D4"),
        ("stay", 16.54, "D4"),
        ("rim", 20.54, "D4"),
        ("thumb", 22.21, "D4"),
    )
    carry(12, ("thumb", 35.19, "B3"), ("amber", 37.22, "B3"), ("thread", 41.28, "B3"))

    # At the bright window take the E back on the A. Keep it under the
    # upper note for a moment. Leave the little plucked C where it was.
    carry(15, ("amber", 0.19, "G3"), ("thread", 2.28, "G3"), ("thumb", 6.25, "G3"))
    move("thread", 15, "E4", 18.28, 17.54, 23.53)
    carry(15, ("thread", 9.28, "E4"), ("stay", 10.54, "E4"), ("thread", 17.54, "E4"))
    carry(15, ("amber", 55.28, "B3"), ("thread", 57.28, "B3"))
    carry(15, ("amber", 58.13, "A3"), ("thread", 60.28, "A3"))

    # Bring the same turn back, wider and slower, with the cello in the
    # middle. Let the last E go through the glass and out the other side.
    carry(
        20,
        ("thread", 34.28, "E4"),
        ("amber", 37.22, "E4"),
        ("thread", 44.28, "E4"),
        ("neon", 53.27, "E4"),
        ("lastpane", 56.27, "E4"),
    )


def vibrating(rows):
    """First the thumb gets ahead of the bow. At the end, start on the thumb."""

    def span(cell, chair, t, end, at=None):
        pos = cell * 64
        (e,) = [r for r in rows[chair] if abs(r[0] - pos - t) < 1e-6 and r[1] == "D4"]
        rows[chair].remove(e)
        a = e[0] if at is None else pos + at
        assert pos + end > a
        rows[chair].append((a, "D4", pos + end - a, e[3]))

    # Let the second pluck come clear of a shortening bow. Keep
    # the long stroke across Curtains, then step out of its way.
    span(7, "amber", 10.05, 13.16)
    span(7, "thumb", 13.16, 14.28)
    span(8, "amber", 10.05, 13.16)
    span(8, "thumb", 13.16, 16.21)
    span(10, "amber", 10.05, 16.54)
    span(11, "amber", 10.05, 14.54)

    # Start the string under the fading pluck. Its slow attack
    # carries through the high D to the rim without another stroke.
    span(12, "stay", 16.54, 20.54, 14.54)

    # Turn the line upside down: the hand that took the note
    # gives it back. Keep the hollow knock at the start of West.
    span(13, "amber", 10.05, 12.28)
    span(13, "thread", 12.28, 14.8836)
    span(18, "amber", 10.05, 13.16)
    span(18, "thumb", 13.16, 16.21)
    span(18, "neon", 16.21, 18.54)
    for i in (19, 20):
        span(i, "thumb", 6.25, 10.05)
    span(19, "amber", 10.05, 12.28)
    span(19, "thread", 12.28, 16.21)
    span(20, "amber", 10.05, 12.54)


# The first three notes have one pitch but three different surfaces. The same
# hand comes back after the hush, now close enough to fit between the kicks.
REACH = True


def sash():
    latch = sound(
        [
            {"name": "edge", "wave": "sine", "ratio": 3.38, "audible": False},
            {
                "wave": "sine",
                "pm": [
                    {
                        "from": "edge",
                        "depth": {"value": 0.016, "mod": [{"src": "env.strike", "amount": 0.73}]},
                    }
                ],
            },
            {"wave": "triangle", "cents": -4, "level": "-11dB"},
            {"wave": "sine", "ratio": 2.005, "level": "-8dB"},
            {
                "wave": "sine",
                "ratio": 5.124,
                "level": {"value": "-45dB", "mod": [{"src": "env.strike", "amount": 26}]},
            },
            {
                "type": "noise",
                "color": "pink",
                "level": {"value": "-67dB", "mod": [{"src": "env.strike", "amount": 37}]},
            },
        ],
        "4ms",
        "194ms",
        0.127,
        "119ms",
        ["hp cutoff=148", "lp cutoff=4390"],
        env={"strike": {"a": "1ms", "d": "52ms", "s": 0, "r": "21ms"}},
        pitch={"value": 0, "mod": [{"src": "env.strike", "amount": 0.145}]},
    )
    # Quiet fingertip note against the snare's wire. The hand moves from
    # the edge towards the middle as its answers get longer.
    sill = sound(
        [
            {"wave": "triangle", "level": "-7dB"},
            {"wave": "sine", "ratio": 1.418, "level": "-9dB"},
            {"type": "noise", "color": "pink", "level": "-8dB"},
            {
                "type": "noise",
                "color": "white",
                "level": {"value": "-24dB", "mod": [{"src": "env.hand", "amount": 13}]},
            },
        ],
        "2ms",
        "57ms",
        0.012,
        "37ms",
        ["hp cutoff=185", "lp cutoff=5660"],
        env={"hand": {"a": "1ms", "d": "27ms", "s": 0, "r": "8ms"}},
        pitch={"value": 0, "mod": [{"src": "env.hand", "amount": 5.1}]},
    )
    return {
        "latch": (latch, -13.6, -0.16, -11, ["tape drive=.17 warmth=.52"]),
        "sill": (sill, -13.4, 0.083, -17, ["tape drive=.11 warmth=.42"]),
    }


def upstairs(rows):
    # Insert four four-bar turns between the old low G and its high reply.
    # Keep the glass and the echo answering in the same positions after it.
    for key, events in rows.items():
        moved = []
        for t, p, d, v in events:
            if t >= 1088:
                t += 256
            if key in ("shoe", "zip", "sand") and 832 <= t < 1664:
                continue
            if key == "amber" and (t < 20 or t >= 1728):
                continue
            if key == "window" and t >= 1728:
                continue
            if key == "stay" and abs(t - 782.54) < 0.0001:
                d = 789.24 - t
            if key == "rim" and abs(t - 788.54) < 0.0001:
                t, d = 789.24, 0.97
            moved.append((t, p, d, v))
        rows[key] = moved

    def note(key, t, p, d, v):
        rows[key].append((t, p, d, round(v, 4)))

    # G under brass, G on the glass, G bowed. No chop on the first stroke.
    note("amber", 0, "G3", 3.74, 0.57)
    note("latch", 0, "G3", 2.28, 0.73)
    note("rim", 4, "G3", 3.41, 0.75)
    note("amber", 8, "G3", 3.81, 0.65)
    note("amber", 12, "D4", 7.17, 0.68)
    note("thumb", 12, "D4", 2.94, 0.48)
    for i in (2, 4, 7):
        for j, t in enumerate((0, 4, 8, 12)):
            note(
                "latch",
                64 * i + t + 0.095,
                "G3" if j < 3 else "D4",
                1.66,
                (0.52, 0.37, 0.48, 0.56)[j],
            )

    # Raise the bottom of the original G D C B A G by a step every four
    # bars. Hold each landing long enough for the next bass note to change
    # the colour of it. The high string only sings in the spaces left over.
    turns = (
        ("G3 D4 C4 B3 A3 G3", "G1 D2 B1 D2", "B3 D4 G4"),
        ("A3 E4 D4 C4 B3 A3", "A1 E2 C2 E2", "C4 E4 A4"),
        ("B3 F#4 E4 D4 C4 B3", "B1 F#2 D2 F#2", "D4 F#4 B4"),
        ("C4 G4 F#4 E4 D4 C4", "C2 G2 E2 D2", "E4 G4 C5"),
    )
    for i, (phrase, low, harmonics) in enumerate(turns):
        base = 1088 + 64 * i
        tune = phrase.split()
        root, fifth, third, lead = low.split()
        answer = harmonics.split()
        for j, (t, d) in enumerate(
            ((0, 13.52), (14.12, 8.5), (24.1, 6.71), (32.21, 7.42), (42.1, 4.58), (48.06, 12.41))
        ):
            note("amber", base + t, tune[j], d, (0.81, 0.75, 0.63, 0.67, 0.54, 0.71)[j])
        note("stay", base + 12.31, tune[1], 14.11, 0.58 + 0.04 * i)
        for j, t in enumerate((28.08, 38.06, 53.21)):
            if j > i:
                break
            note("neon", base + t, answer[j], (5.3, 4.7, 7.05)[j], 0.58 - 0.023 * j)
        for j, (t, p, d) in enumerate(
            (
                (0.18, root, 5.48),
                (6.21, fifth, 2.28),
                (11.23, root, 3.88),
                (18.12, third, 5.67),
                (26.15, fifth, 4.05),
                (32.16, root, 6.85),
                (42.16, third, 3.99),
                (48.15, lead, 6.39),
                (56.05, lead, 4.4),
            )
        ):
            if j == 2 and i == 0 or j == 8 and i == 3:
                continue
            note("lift", base + t, p, d, (0.74, 0.49, 0.53, 0.68, 0.55, 0.71, 0.51, 0.67, 0.47)[j])
        for j, p in enumerate((tune[0], tune[1], tune[2], tune[0])):
            note(
                "thread",
                base + (2.07, 10.14, 22.21, 46.23)[j],
                p,
                (3.8, 3.48, 2.2, 2.69)[j],
                0.52 + 0.036 * i,
            )
    note("lastpane", 1344, "D4", 8.03, 0.69)

    # Underneath or over the bow? On the second bar either play a low
    # rebound with the bass, or wait for its release to answer a fifth up.
    # There is only one hand: each higher reply replaces the lower one.
    for i in range(13, 26):
        base = 64 * i
        if 17 <= i < 21:
            root, fifth, *_ = turns[i - 17][0].split()
        else:
            root, fifth = LINE[i if i < 17 else i - 4][:2]
        for half in range(2):
            if i in (13, 15, 16, 21, 24) and not half:
                continue
            offset = base + half * 32
            for j, t in enumerate((0, 4, 8, 12) if i < 16 else (0, 2, 4, 6)):
                if i == 25 and j == 3:
                    continue
                note(
                    "latch",
                    offset + t + 0.055,
                    (root, root, root, fifth)[j],
                    1.32,
                    (0.65, 0.38, 0.49, 0.71)[j],
                )
            if i < 14 or i == 25:
                continue
            offsets = (17.98, 21.19, 24.08, 26.21) if REACH else (16.05, 18.18, 21.08, 24.08)
            choices = (fifth, fifth, root, fifth) if REACH else (root, root, fifth, root)
            for j, t in enumerate(offsets):
                if (j == 1 and (half + i) % 3 == 0) or (j == 3 and i in (14, 16, 20, 22)):
                    continue
                note(
                    "latch",
                    offset + t,
                    choices[j],
                    (1.62, 1.17, 1.41, 2.42)[j],
                    (0.61, 0.39, 0.58, 0.69)[j],
                )
    run_kit(note)

    # One empty hand while the low G and D come into focus. Then walk
    # eight dotted quarters to Wind. Two soft reflections under held D.
    note("amber", 1728.19, "G3", 9.08, 0.63)
    note("stay", 1735.44, "D4", 8.07, 0.48)
    for i, p in enumerate(("G3", "D4", "G3", "A3", "B3", "D4", "D4", "D4")):
        t = 1744 + 6 * i
        if i < 5:
            note(
                "latch", t, p, (2.19, 2.14, 1.85, 1.61, 1.37)[i], (0.63, 0.49, 0.53, 0.46, 0.38)[i]
            )
        if i in (0, 2, 3, 5):
            note("amber", t, p, {0: 10.11, 2: 5.24, 3: 5.81, 5: 14.86}[i], 0.63 if i != 5 else 0.72)
        if i in (6, 7):
            note("sill", t, "D4", 0.93, 0.34 if i == 6 else 0.23)


def run_kit(note):
    # Keep one foot through the change. First a shell on three, then a
    # pair of brushes moving in contrary accents. Leave room before a
    # landing. The second backbeat progressively gives way to the left hand.
    feet = (
        (0, 10),
        (0, 6, 11),
        (0, 7, 10),
        (0, 6, 13),
        (0, 10, 14),
        (0, 5, 11),
        (0, 6, 9),
        (0, 7, 13),
    )
    hands = ((3, 9), (2, 7, 15), (5, 10), (3, 6, 14), (7, 11), (1, 6, 13), (3, 9, 15), (5, 11))
    for bar in range(52, 104):
        t = bar * 16
        turn = (bar - 52) // 4
        n = bar % 4
        fast = bar >= 64
        land = bar in (63, 67, 75, 83, 91, 99, 103)
        weight = 0.76 if not fast else 0.96 if bar < 100 else 0.77
        foot = (
            feet[(n * 3 + turn) % len(feet)] if fast else ((0, 10), (2, 8, 13), (0, 6), (0, 11))[n]
        )
        if land:
            foot = foot[:1]
        for j, u in enumerate(foot):
            note(
                "shoe",
                t + u + (0.042 if not j else 0.13 + 0.018 * (bar % 3)),
                "k",
                1.18,
                weight * (0.815 - 0.135 * j + 0.018 * (bar % 4)),
            )
        back = (4, 12) if fast else (8,)
        if fast and (n == 3 or bar in (69, 86, 96)):
            back = (4,)
        for j, u in enumerate(back):
            note(
                "zip",
                t + u + 0.075 + 0.012 * ((bar + 2 * j) % 5),
                "s",
                1.24,
                weight * ((0.62, 0.73, 0.69, 0.57)[(n + j) % 4] + 0.015 * (turn % 3)),
            )
        left = hands[(turn + 5 * n) % 8] if fast else ((3,), (14,), (6,), (11,))[n]
        if land:
            left = (6,) if fast else ()
        for j, u in enumerate(left):
            if u in foot:
                continue
            note(
                "sill",
                t + u + 0.17 - 0.025 * ((turn + j) % 4),
                ("G3", "D4", "B3")[(turn + j) % 3],
                0.72,
                weight * (0.37 + 0.041 * ((turn + 2 * n + j) % 5)),
            )
        for j in range(8):
            u = 2 * j
            if not fast and j % 2 == 0:
                continue
            if land and u >= 8:
                break
            if u in left or (j + 2 * turn + n) % 7 == 0 or u in back:
                continue
            opened = (j == 7 and n == 1) or (j == 3 and turn % 4 == 2)
            level = (0.48 if j % 2 else 0.32) + 0.029 * ((bar + j * 2 + turn) % 5)
            note(
                "sand",
                t + u + 0.044 + 0.013 * ((j + bar) % 5),
                "hp" if opened else "h",
                0.72,
                level * weight,
            )


# Each bar of the slow question splits into two long steps and a short one.
# Fold both bars into one at the top, then give its shadow to the other hand.
ON_STEP = True


def stairwell(rows):
    def play(key, t, pitch, length, weight):
        rows[key].append((round(t, 3), pitch, length, round(weight, 4)))

    def clear(key, low, high):
        rows[key] = [e for e in rows[key] if not low <= e[0] < high]

    # Over the still D, bow the first three and pluck the last three.
    # Trade places on the way down. In the room play all six on the string.
    for i, hands in enumerate((("amber", "thumb"), ("thumb", "amber"), ("amber", "amber"))):
        base = 576 + i * 64
        for key in ("amber", "thumb"):
            clear(key, base, base + 36 if key == "thumb" else base + 32)
        for j, pitch in enumerate(BOW):
            key = hands[j // 3]
            t = (0.19, 6.13, 12.17, 16.23, 22.15, 28.19)[j]
            if key == "amber":
                d = (5.46, 5.11, 3.09, 5.74, 4.78, 10.17 if i == 1 else 7.63)[j]
                v = (0.66, 0.74, 0.55, 0.68, 0.57, 0.64)[j]
            else:
                d = (3.21, 4.33, 1.83, 3.46, 3.11, 5.22)[j]
                v = (0.73, 0.81, 0.6, 0.71, 0.62, 0.74)[j]
            play(key, base + t, pitch, d, v)

    # Keep the feet moving. Each landing opens a space after the second
    # snare. Three fingertips take its place, then a brush and a pickup.
    for i in range(5):
        base = 1280 + i * 64
        clear("zip", base + 20, base + 21)
        clear("sill", base, base + 32)
        clear("sand", base + 14, base + 25)
        clear("latch", base, base + 32)
        phrase = ("C4", "G4", "F#4", "E4", "D4", "C4") if not i else BOW
        # Hang on the falling half every other time. The high window
        # takes the last three notes away from the hammer at the top.
        for j, t in enumerate((0.11, 3.18, 6.14, 8.09, 11.18, 14.12)):
            if (i == 1 and j < 3) or (i == 4 and j >= 3):
                continue
            play(
                "latch",
                base + t,
                phrase[j],
                (2.16, 2.09, 1.27, 2.27, 1.74, 1.42)[j],
                (0.62, 0.72, 0.51, 0.65, 0.48, 0.59)[j],
            )
        for j, t in enumerate((16.19, 19.15, 22.12)):
            play(
                "sill",
                base + t + (0 if ON_STEP else 1),
                phrase[j + 3],
                0.86,
                (0.67, 0.51, 0.62)[j] - i * 0.018,
            )
        play("sand", base + 24.2, "hp", 0.63, 0.49)
        if i < 4:
            play("latch", base + 27.16, phrase[5], 2.91, 0.54 + 0.025 * i)
        else:
            clear("sand", base + 25, base + 32)


# The downstairs reply. The feet know the next five notes before the bow
# can get to them. Leave room to hear the last one settle.
HANG_BACK = True


def downstairs(rows):
    def clear(key, a, b):
        rows[key] = [e for e in rows[key] if not a <= e[0] / 4 < b]

    # One floor down, take the first G off the top of the six-note song.
    # Two bars at the foot of the stairs become one bar on every flight.
    def reply(base, line, slow, push):
        key = "weight" if slow else "lift"
        step = 2 if slow else 1
        clear(key, base, base + step * 4)
        for j, (pitch, t) in enumerate(zip(line, (0.29, 3.18, 6.21, 8.31, 11.17), strict=True)):
            at = (t + int(HANG_BACK)) * step
            length = (2.10, 1.97, 1.26, 2.04, 3.39)[j] * step
            v = (0.60, 0.46, 0.54, 0.43, 0.66)[j] * push
            rows[key].append((round(base * 4 + at, 3), pitch, length, round(v, 4)))

    # First let the three plucks fall into space. Put a little weight
    # under the second bow, with the kick only on the two wide steps.
    low = ("D2", "C2", "B1", "A1", "G1")
    reply(152, low, True, 0.85)
    reply(168, low, True, 0.98)
    for at, velocity in ((152.01, 0.39), (156.02, 0.32)):
        rows["shoe"].append((at * 4, "k", 1.42, velocity))
    # Thin the standing wave in the hall, leaving the colour at the
    # front of the note. The first two bars still hang on the same D.
    for key in ("stay", "amber"):
        for j, (t, pitch, d, v) in enumerate(rows[key]):
            if key == "stay" and 154 <= t / 4 < 184:
                rows[key][j] = (t, pitch, round(0.64 * d, 3), round(v * 0.76, 4))
            if key == "amber" and 152 <= t / 4 < 176:
                rows[key][j] = (t, pitch, d, round(v * 0.89, 4))
    clear("neon", 160, 168)

    # Let the running bass sing the fall in G, A, B and C. Take the
    # hammer off those beats, not the drummer. On the last flight let
    # Sill echo E D C ahead of the same three notes two octaves below.
    for i, line in enumerate(
        (
            low,
            ("E2", "D2", "C2", "B1", "A1"),
            ("F#2", "E2", "D2", "C2", "B1"),
            ("G2", "F#2", "E2", "D2", "C2"),
        )
    ):
        base = 276 + 16 * i
        reply(base, line, False, 1.06 + 0.035 * i)
        for key in ("thread", "latch", "neon"):
            clear(key, base, base + (2.7 if i == 3 else 4))
        if i < 3:
            clear("sill", base, base + 4)
        # The glass voice holds the top of the staircase, then lifts.
        for j, (t, pitch, d, v) in enumerate(rows["stay"]):
            if base - 1 <= t / 4 < base:
                rows["stay"][j] = (t, pitch, min(d, 5.65), round(0.77 * v, 4))


def compose():
    rows = defaultdict(list)
    for cell, (phrase, homes) in enumerate(zip(LINE, HOMES, strict=True)):
        base = 64 * cell

        def put(ch, t, n, d, w, base=base):
            rows[ch].append((base + t, n, d, w))

        first = cell < 2
        inner = 9 <= cell <= 11
        wide = 12 <= cell <= 15
        returning = 16 <= cell <= 20
        last = cell == 23
        if cell in HOLD:
            stride = HOLD[cell]
            # Take just the pitch left behind by the bow; its falling
            # line only appears after the train of D starts to slow.
            for q, t in enumerate(range(0, 32, stride)):
                p = "D4"
                if cell == 11:
                    p = ("B3", "C4")[q]
                if cell == 14:
                    p = "G4"
                if cell == 15:
                    p = ("E4", "D4")[q]
                if cell == 16:
                    p = ("C4", "B3", "A3", "G3")[q]
                if cell in (18, 20) and t >= 16:
                    break
                put(
                    "stay",
                    10.54 + t,
                    p,
                    stride * (0.57 if stride < 8 else 0.88 if stride < 16 else 0.971),
                    (0.78 if q % 4 == 0 else 0.62 if q % 2 == 0 else 0.53)
                    * (0.84 if returning else 1),
                )
        if cell == 9:
            # Answer the held D a third below and cross the string as
            # it drops to C. Let the bow lead each change by a little
            # more, until it reaches B well before the other finger.
            put("amber", 26.41, "B3", 8.48, 0.54)
            put("amber", 35.26, "D4", 6.51, 0.63)
            put("amber", 42.05, "C4", 9.85, 0.66)
            put("amber", 52.12, "B3", 10.15, 0.59)
            for i, (p, t, d) in enumerate(LONG):
                put("stay", t, p, d, (0.69, 0.61, 0.76, 0.67, 0.62)[i])
        if cell == 10:
            # The new downbeat G and D answer the B. Pass through
            # C and B above the open G, then meet it in unison.
            put("amber", 20.71, "C4", 9.36, 0.63)
            put("amber", 30.36, "B3", 12.93, 0.67)
            put("amber", 43.74, "A3", 5.85, 0.56)
            put("amber", 50.08, "G3", 11.52, 0.58)
        # The fifth next door. The thumb first catches up with the tail
        # of a long bow, then keeps going through its gaps. Each four-bar
        # pass through the hush adds another stair to descend.
        steps = {
            1: 2,
            3: 2,
            5: 3,
            7: 4,
            8: 5,
            9: 6,
            10: 8,
            11: 10,
            12: 6,
            14: 5,
            15: 3,
            16: 2,
            18: 2,
            19: 3,
            20: 4,
            22: 4,
        }.get(cell, 0)
        turn = ("G3", "D4", "C4", "B3", "A3", "G3", "D4", "B3", "A3", "G3")
        if cell in (7, 8, 12, 14):
            turn = ("G3", "D4", "E4", "D4", "C4", "B3")
        if returning or cell == 22:
            turn = ("D4", "B3", "C4", "G3") if cell != 18 else ("G3", "D4")
        for q in range(steps):
            offset = (6.25, 13.16, 19.28, 22.21, 28.23, 35.19, 41.22, 45.22, 51.24, 57.28)[q]
            # At the last reprise the thumb finds the rhythm of 10.
            if cell == 22:
                offset = 4.12 + (0, 12, 18, 28)[q]
            if cell in (1, 3, 5):
                offset += 32
            put(
                "thumb",
                offset,
                turn[q],
                (4.02, 3.38, 2.21, 3.61)[q % 4],
                (0.71, 0.82, 0.53, 0.62, 0.49)[q % 5] * (1 if inner else 0.83),
            )
        if cell == 22:
            for tick, note, d, w in [
                (8.33, "D5", 7.42, 0.65),
                (19.27, "B4", 4.26, 0.59),
                (25.32, "C5", 7.41, 0.68),
                (36.27, "G4", 13.11, 0.74),
            ]:
                put("neon", tick, note, d, w)
        # The window above answers the first fifth a fifth higher. At first
        # only the glass rings. On the return let an uncut bow trace it too.
        if cell in (4, 6, 8, 17, 18, 19, 20, 21):
            reply = {
                4: ("D4", "A4"),
                6: ("D4", "A4", "G4"),
                8: ("D4", "A4", "G4", "E4"),
                17: ("D4", "A4"),
                18: ("D4", "A4", "G4"),
                19: ("D4", "A4", "G4", "E4"),
                20: ("D4", "A4", "G4", "F#4", "E4"),
                21: ("D4", "G4", "F#4", "D4"),
            }[cell]
            for q, p in enumerate(reply):
                tick = (16.21, 24.09, 34.19, 44.26, 53.27)[q]
                size = (5.8, 8.35, 7.14, 7.53, 8.76)[q]
                # The first reply moves just D from glass into bow.
                # Give the next one A as well, then G. Always leave
                # the last note in the glass until the tune returns.
                if cell < 9:
                    length = size * 0.77
                    if q < (cell - 2) // 2:
                        put("neon", tick, p, 3, 0.73)
                        put("lastpane", tick + 3, p, length - 3, 0.53)
                    else:
                        put("neon", tick, p, length, 0.73)
                    continue

                # The returning glass passes each note at the first
                # reflection. In the last answer, run it backwards.
                end = tick + size + 0.34
                level = 0.63 if q % 2 else 0.56
                if cell == 21:
                    put("lastpane", tick, p, end - tick - 3, level)
                    put("neon", end - 3, p, 3, 0.59)
                    continue

                # This A meets the high B just after the echo.
                if cell == 17 and p == "A4":
                    put("neon", tick, p, 27.23 - tick, 0.59)
                    # Carry A under the high B, then lift with it.
                    put("lastpane", 27.23, p, 32.02375 - 27.23, level)
                else:
                    # The glass catches up with its reflection, then falls behind.
                    # Keep the high C where it was and leave room after G.
                    # The long E has its own handoff at 53.27.
                    shift = (cell - 18) / 2 if 18 <= cell <= 20 and 24 <= tick < 50 else 0
                    seam = tick + 3 + shift
                    put("neon", tick, p, seam - tick, 0.59)
                    put("lastpane", seam, p, end - seam, level)
        for i, (note, t, d, v) in enumerate(
            zip(phrase, WHEN, LENGTH, (0.69, 0.84, 0.59, 0.76, 0.63, 0.72), strict=True)
        ):
            if last and i >= 2:
                continue
            # Let the held string replace pieces of the low voice
            # instead of adding one more pad to the chord.
            if cell in (9, 10) and i >= 2:
                continue
            if i == 1 and cell == 9:
                d = 14.33
            if i == 1 and cell in HOLD and cell <= 8:
                d = 3.78
            if i == 3 and cell == 6:
                continue
            if i == 4 and cell in (0, 5, 9, 14, 18, 22):
                continue
            if i in (2, 4) and cell in (6, 17, 19, 21):
                continue
            if i == 3 and cell in (8, 18, 20):
                continue
            if cell in (18, 20) and i == 2:
                continue
            if i == 2 and (first or inner):
                continue
            if cell in (3, 7, 13, 15, 19) and i == 5:
                d = 5.94
                put("amber", 55.28, phrase[4], 2.18, 0.49)
                put("amber", 58.13, note, 4.05, 0.59)
            if i in (0, 1) and returning:
                d *= 0.69
            if i == 5 and cell in (17, 18, 21):
                d = 7.9
                v = 0.52
            if i == 3 and inner:
                d = 9.61
            if i == 1 and last:
                d = 13.26
            level = v * (0.81 if first or inner or last else 1.06 if wide else 0.95)
            fraction, fingers = TOUCH.get(cell, (1, ()))
            if i in fingers:
                if i in CATCH.get(cell, {}):
                    # Leave the C to the close pluck until it lifts.
                    # On B the pluck instead takes the last two ticks.
                    high = note[:-1] + str(int(note[-1]) + 1)
                    part = CATCH[cell][i]
                    if cell == 12 and i == 3:
                        # Carry the high C until the thumb lifts from the low one.
                        part = (32.25 - t) / d
                    if part:
                        # This B stays high for the whole stroke. Give it
                        # a little of the bow underneath before the pluck
                        # takes the low B from it, then fall as one onto A.
                        upper_d = d if cell == 15 and i == 4 else d * part
                        put("touch", t, high, upper_d, level)
                    a, b = t + d * part, t + d
                    if cell == 15 and i == 3:
                        continue
                    if cell == 15 and i == 4:
                        b = 44.28
                    put("amber", a, note, b - a, level)
                    continue
                # Keep the written end of the note: the harmonic rises
                # under the bow's release. It replaces the delayed glint.
                if fraction:
                    # Keep the octave's entry, but stay under it on
                    # the first descent. Lift cleanly on the second.
                    share = 0.875 if cell == 13 and i in (3, 4) else fraction
                    put("amber", t, note, d * share, level)
                octave = note[:-1] + str(int(note[-1]) + 1)
                put("touch", t + d * fraction, octave, d * (1 - fraction), level)
                continue
            put("amber", t, note, d, level)
            if i in (1, 3, 4) and cell in HOLD and not wide:
                continue
            if i in (1, 3, 4, 5) and cell not in (0, 4, 6, 8, 9, 17, 18, 19, 20, 21, 22, 23):
                upper = note[:-1] + str(int(note[-1]) + 1)
                put(
                    "neon",
                    t + d * 0.53,
                    upper,
                    d * 0.39,
                    (0.68 if wide else 0.49) if i % 2 else 0.42,
                )
        if last:
            put("amber", 26.23, "G3", 7.41, 0.55)
            put("amber", 36.21, "A3", 5.64, 0.59)
            put("amber", 44.15, "D4", 16.63, 0.54)
        for j, k in enumerate(homes):
            x = 32 * j
            root, fifth, light = GLOW[k]
            if not (
                (not j and cell in (2, 4, 6, 8, 14, 16, 20))
                or inner
                or cell == 17
                or (cell == 18 and j)
                or (cell == 0 and not j)
                or (last and j)
            ):
                light, lights = split_light(cell, j, light)
                if light:
                    put(
                        "window",
                        x + 0.48,
                        light,
                        28.5 if wide else 23.45,
                        0.72 if wide or cell in (6, 20) else 0.55,
                    )
                for tick, note, d, v in lights:
                    if cell != 1:
                        put("thread", x + tick, note, d, v)
            if not (last and j or cell == 9):
                put(
                    "weight",
                    x + 0.7,
                    root,
                    17.35 if first or inner else 7.22,
                    0.55 if first or inner or last else 0.8,
                )
                if not (first or inner or last or (cell == 17 and j)):
                    put("weight", x + 10.16, fifth, 3.64, 0.52)
                    put("weight", x + 19.29, root, 8.55, 0.68)
                elif not last:
                    put("weight", x + 21.1, fifth, 5.42, 0.46)
            # A quiet two-step. The holes in the bow and the kit share the
            # same swung sixteenth; leave the second downbeat to the bass.
            # The shoe is the last part to go and the first to
            # return. Let it cross the seam before the hats do.
            if cell == 9 and not j:
                put("shoe", x + 0.04, "k", 1.42, 0.57)
                put("shoe", x + 18.04, "k", 1.42, 0.34)
            if cell == 10 and not j:
                put("shoe", x + 18.04, "k", 1.42, 0.32)
            if cell == 10 and j:
                put("shoe", x + 0.04, "k", 1.42, 0.44)
                put("shoe", x + 18.04, "k", 1.42, 0.55)
            if first and not j and cell == 0 or cell in (9, 10, 23):
                continue
            for q, t in enumerate((0, 6, 11, 18, 26)):
                if (first or inner or cell == 22) and q not in (0, 3):
                    continue
                if q == 2 and not (returning or cell % 3 == 1):
                    continue
                put(
                    "shoe",
                    x + t + (0.18 if t % 2 else 0.04),
                    "k",
                    1.42,
                    (0.8, 0.47, 0.58, 0.72, 0.6)[q] * (0.74 if first else 1),
                )
            for q, t in enumerate((4, 12, 20, 28)):
                if (first or inner or cell == 22) and not q % 2:
                    continue
                put("zip", x + t + 0.12, "s" if q % 2 else "g", 1.14, (0.54, 0.4, 0.44, 0.53)[q])
            for q in range(8):
                if (
                    (cell == 8 and j and q >= 4)
                    or (cell == 11 and not j)
                    or (cell in (16, 17, 18) and q % 2 == 0)
                ):
                    continue
                if q % 2 == 0 and (inner or first or wide or cell == 22 or (cell == 17 and j)):
                    continue
                put("sand", x + q * 4 + 2.06, "h", 0.68, (0.47, 0.64, 0.42, 0.69)[(q + cell) % 4])
                if (q + j) % 4 == 1 and returning:
                    put("sand", x + q * 4 + 3.19, "hp", 0.36, 0.54)
    counterweight(rows)
    pendulum(rows)
    long_e(rows)
    vibrating(rows)
    upstairs(rows)
    stairwell(rows)
    downstairs(rows)
    tracks = []
    for name, (instrument, level, pan, send, chain) in (voices() | sash()).items():
        track = {
            "name": name,
            "patch": instrument,
            "score": score(rows[name]),
            "pan": pan,
            "gain": f"{level}dB",
            "fx": chain,
        }
        if send:
            track["sends"] = {"sky": f"{send}dB"}
        if name == "amber":
            track["auto"] = {"slats": {"points": [[f"{b}b", v] for b, v in OPENING]}}
        tracks.append(track)
    return {
        "meta": {
            "title": "Last Light on the Estate",
            "artist": "chirpers",
            "album": "Swifts at the Lights",
            "year": 2026,
            "track": 9,
        },
        "about": "Three taps on G. Let the bass finish the song of the bow, first in two bars, then in one. Carry the last D to Green Again.",
        "tempo": TEMPO,
        "tail": "0s",
        "event_stable": True,
        "ceiling": "-1.6dB",
        "tracks": tracks,
        "buses": {
            "sky": {
                "fx": [
                    "hp cutoff=222",
                    "reverb kind=hall decay=3.94s predelay=32ms mix=1",
                    "lp cutoff=4800",
                ]
            }
        },
        "master": {
            "auto": {
                "rise": {
                    "points": [["0b", 1], ["7b", 0.91], ["16b", 0.72], ["28b", 0.28], ["36b", 0]]
                },
                "fade": {
                    # Leave the last D on the bow through the lift. Let its
                    # release come through before Green Again picks up the note.
                    "points": [
                        ["0b", 0],
                        ["446.83b", 0],
                        ["447.195b", 0.046],
                        ["447.435b", 0.15],
                        ["447.675b", 0.444],
                        ["447.965b", 1],
                    ]
                },
            },
            "fx": [
                "hp cutoff=31",
                "glue threshold=-18dB ratio=1.56 attack=20ms release=153ms mix=.49",
                {
                    "type": "gain",
                    "gain": {"value": "6.7dB", "mod": [{"src": "auto.rise", "amount": -5.3}]},
                },
                {
                    "type": "gain",
                    "gain": {"value": "0dB", "mod": [{"src": "auto.fade", "amount": -108}]},
                },
            ],
        },
    }


if __name__ == "__main__":
    print(json.dumps(compose(), indent=2))
