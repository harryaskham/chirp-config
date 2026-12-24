"""Inside Lane. The little rest. Let the edge of the C move between the hands."""

import json
from collections import defaultdict

BPM = 128
BAR = 16
PAIR = 2 * BAR
# In two-bar breaths. The same notes carry on through the two room changes.
BREATHS = [
    ("mist", 4),
    ("path", 8),
    ("double", 8),
    ("still", 6),
    ("current", 8),
    ("sun", 10),
    ("after", 6),
]
FORM = [(k, 2 * n) for k, n in BREATHS]
END = sum(n for _, n in BREATHS) * PAIR
SWERVE = ("A4", "C5", "B4", "E5")
ON = (0, 6, 9, 14)
# No walking line. A common A and E float above changes every four bars.
GROUND = {
    "d": ("D2", "A2", "F3,A3,E4"),
    "f": ("F2", "C3", "A3,C4,E4"),
    "c": ("C2", "G2", "G3,B3,E4"),
    "g": ("G1", "D2", "G3,A3,D4"),
    "a": ("A1", "E2", "G3,B3,C4"),
    "e": ("E2", "B2", "G3,A3,D4"),
}
FIELDS = ["d", "d", "f", "f", "c", "c", "g", "g"]


# Leave one more of the four notes with the light. The wrist
# answers those notes exactly one bar later. Under the solo, and
# in the unanswered bar, the hands meet again.
BEHIND = {
    2: 1,
    4: 1,
    6: 2,
    8: 3,
    10: 2,
    12: 3,
    14: 2,
    16: 4,
    18: 2,
    24: 3,
    26: 1,
    28: 2,
    30: 3,
    32: 4,
    44: 4,
    45: 3,
    46: 2,
    47: 1,
}


# Draw the sound of the string backwards out of the glass. Begin on
# C alone, then C B. The outside notes follow. The displaced hand
# keeps its old leading attack; never pre-echo the delayed string.
INHALE = {
    0: "c",
    1: "cb",
    2: "cb",
    # As the feet find the pulse leave just the high E growing.
    3: "e",
    5: "acbe",
    6: "c",
    7: "cb",
    9: "acbe",
    11: "cbe",
    13: "cb",
    14: "c",
    15: "cb",
    17: "cb",
    18: "c",
    19: "acbe",
    20: "cb",
    21: "c",
    22: "c",
    23: "cb",
    25: "acbe",
    26: "cb",
    27: "cb",
    29: "cb",
    31: "acbe",
    33: "cb",
    # Hand the swell to the valve as it rises out of the thumb.
    34: "acbe",
    35: "cbe",
    36: "cb",
    37: "c",
    42: "c",
    43: "cb",
    46: "c",
    # Mirror the first two turns. Withdraw the glass entirely from
    # the last E so the next high attack belongs to the felt.
    47: "cb",
    48: "c",
}


def voice(layers, amp, filters=(), **kw):
    return {
        "synth": {"layers": layers, "amp": amp, "filters": list(filters), **kw},
        "play": {"gate": 1, "humanize": {"time": "0ms", "vel": 0}, "vel_sens": 0.74},
    }


def mod(value, src, amount):
    return {"value": value, "mod": [{"src": src, "amount": amount}]}


def env(a, d, s, r):
    return {"a": a, "d": d, "s": s, "r": r}


def chairs():
    # At first the glass overtone lags the string by just under 6 ms.
    wrist = voice(
        [
            {
                "type": "pluck",
                "pick": 0.24,
                "soft": 0.78,
                "body": 0.27,
                "pickup": 0.21,
                "pickup_hz": 1820,
                "coil": 0.4,
                "fret": 0.045,
                "decay": "1.68s",
                "bright": mod(0.23, "vel", 0.19),
                "choke": "55ms",
                "buzz": 0.012,
            },
            {"wave": "sine", "level": "-17dB"},
        ],
        env("5ms", "490ms", 0.29, "173ms"),
        ["hp cutoff=120", "lp cutoff=2700"],
    )
    light = voice(
        [
            {"name": "glass", "wave": "sine", "ratio": 2.003, "audible": False},
            {"wave": "sine", "pm": [{"from": "glass", "depth": mod(0.13, "env.light", 0.63)}]},
            {"wave": "sine", "ratio": 3.002, "level": "-24dB"},
        ],
        env("15ms", "380ms", 0.15, "380ms"),
        ["lp cutoff=3650"],
        env={"light": env("8ms", "168ms", 0.08, "100ms")},
    )
    # 2.4 sixteenths at 128. The sidebands grow out of the triangle
    # and stop as the pick lands. Leave the tail to the guitar itself.
    intake = voice(
        [
            {"name": "breath", "wave": "sine", "ratio": 2.003, "audible": False},
            {"wave": "sine", "pm": [{"from": "breath", "depth": mod(0.03, "env.rise", 0.64)}]},
            {"wave": "triangle", "cents": -5, "level": "-8dB"},
            {"wave": "triangle", "cents": 3, "level": "-13dB"},
        ],
        env("281ms", "90ms", 0.54, "73ms"),
        ["hp cutoff=184", "lp cutoff=2860"],
        env={"rise": env("264ms", "80ms", 0.19, "65ms")},
    )
    air = voice(
        [
            {"wave": "triangle", "level": "-7dB", "cents": -4},
            {"wave": "sine", "cents": 3},
            {"wave": "sine", "ratio": 2.004, "level": "-17dB"},
        ],
        env("570ms", "1900ms", 0.64, "1730ms"),
        ["hp cutoff=160", {"kind": "lp", "cutoff": mod(840, "lfo.slow", 0.65), "q": 0.62}],
        lfo={"slow": {"wave": "sine", "rate": "0.073hz"}},
    )
    # The old pad's middle string: a pair of triangles and a slow
    # shutter. Let the FM sidebands drift back once every bar.
    negative = voice(
        [
            {"name": "edge", "wave": "sine", "ratio": 2.004, "audible": False},
            {"wave": "sine", "pm": [{"from": "edge", "depth": mod(0.21, "lfo.bar", 0.16)}]},
            {"wave": "triangle", "cents": -4, "level": "-8dB"},
            {"wave": "triangle", "cents": 3, "level": "-11dB"},
            {"wave": "sine", "ratio": 2.004, "level": mod("-22dB", "env.open", 11)},
            {"wave": "saw", "level": "-23dB", "unison": 3, "detune": 0.061, "spread": 0.54},
        ],
        env("502ms", "1.96s", 0.74, "702ms"),
        ["hp cutoff=142", "lp cutoff=2260"],
        env={"open": env("1.2s", "1.7s", 0.16, "280ms")},
        lfo={"bar": {"wave": "sine", "rate": f"{BPM / 240:.8f}hz"}},
    )
    # The glass in Light has a second life. Match the partial of
    # a note one octave up, then let it sink back into the pad.
    iris = voice(
        [
            {"name": "rim", "wave": "sine", "ratio": 2.003, "level": mod("-26dB", "env.focus", 16)},
            {
                "wave": "sine",
                "cents": 3,
                "pm": [{"from": "rim", "depth": mod(0.054, "env.focus", 0.49)}],
            },
            {"wave": "triangle", "cents": -4, "level": "-8dB"},
            {"wave": "sine", "ratio": 3.002, "level": mod("-35dB", "env.focus", 14)},
        ],
        env("186ms", "970ms", 0.66, "185ms"),
        ["hp cutoff=158", {"kind": "lp", "cutoff": mod(1170, "lfo.pulse", 0.46), "q": 0.56}],
        env={"focus": env("162ms", "822ms", 0.08, "178ms")},
        lfo={"pulse": {"wave": "sine", "rate": f"{BPM / 90:.8f}hz"}},
    )
    root = voice(
        [
            {"wave": "sine"},
            {"wave": "triangle", "cents": 1.9, "level": "-9dB"},
            {"wave": "sine", "ratio": 2, "level": "-14dB"},
        ],
        env("20ms", "615ms", 0.64, "119ms"),
        ["hp cutoff=30", "lp cutoff=280"],
    )
    # The inlet valve opens on a fourth harmonic. By the time the
    # pluck arrives there is little left but the fundamental and the lip.
    inlet = voice(
        [
            {"name": "lip", "wave": "sine", "ratio": 3.992, "audible": False},
            {"wave": "sine", "pm": [{"from": "lip", "depth": mod(0.035, "env.breath", 0.24)}]},
            {"wave": "triangle", "cents": -4.6, "level": "-11dB"},
            {"wave": "sine", "ratio": 2.003, "level": "-16dB"},
            {"type": "noise", "color": "pink", "level": mod("-65dB", "env.breath", 31)},
        ],
        env("311ms", "820ms", 0.58, "319ms"),
        ["hp cutoff=199", "lp cutoff=2940"],
        env={"breath": env("114ms", "292ms", 0.012, "79ms")},
        pitch=mod(0, "env.breath", -0.13),
    )
    felt = voice(
        [{"wave": "sine"}, {"wave": "sine", "ratio": 1.97, "level": "-17dB"}],
        env("3ms", "240ms", 0, "70ms"),
        ["lp cutoff=630"],
        pitch=mod(0, "env.drop", 14),
        env={"drop": env("1ms", "36ms", 0, "25ms")},
    )
    paper = voice(
        [{"type": "noise", "color": "pink"}, {"wave": "sine", "level": "-17dB"}],
        env("11ms", "146ms", 0, "46ms"),
        ["hp cutoff=163", "lp cutoff=3870", "peak cutoff=1210 q=.6 gain=1.9dB"],
    )
    # First the pad of the finger, then a glimpse of the stopped
    # string. Let the knock fall away before the hand plays the note.
    knuckle = voice(
        [
            {"type": "noise", "color": "pink", "level": mod("-7dB", "env.touch", 9)},
            {"name": "pin", "wave": "sine", "ratio": 3.33, "audible": False},
            {
                "wave": "triangle",
                "level": "-8dB",
                "pm": [{"from": "pin", "depth": mod(0.03, "env.touch", 0.82)}],
            },
            {"wave": "sine", "ratio": 1.995, "level": "-15dB"},
        ],
        env("5ms", "83ms", 0.015, "16ms"),
        ["hp cutoff=194", "lp cutoff=3740", "peak cutoff=1060 q=.8 gain=2.1dB"],
        env={"touch": env("6ms", "72ms", 0, "15ms")},
        pitch=mod(0, "env.touch", 1.9),
    )
    tick = voice(
        [{"type": "noise"}, {"wave": "sine", "ratio": 5.67, "level": "-29dB"}],
        env("2ms", "54ms", 0, "21ms"),
        ["hp cutoff=4900", "lp cutoff=10300"],
    )
    return {
        "wrist": (wrist, -10, -0.14, -12, []),
        "light": (
            light,
            -19,
            0.14,
            -9,
            ["delay time=3/16 feedback=.31 mix=.32 ping_pong=true tone=2900"],
        ),
        "intake": (intake, -15.8, 0.095, -9, ["tape drive=.09 warmth=.38"]),
        "bloom": (air, -23.5, 0, -9, []),
        "iris": (iris, -18.6, 0.042, -9, ["tape drive=.12 warmth=.48"]),
        "long": (negative, -20.1, -0.035, -9, ["tape drive=.17 warmth=.45"]),
        "thread": (
            voice(
                [
                    {"wave": "sine", "cents": -3.9},
                    {"wave": "triangle", "cents": 5.7, "level": "-10dB"},
                ],
                env("413ms", "1.1s", 0.52, "1.15s"),
                ["hp cutoff=290", "lp cutoff=1630"],
            ),
            -22,
            -0.24,
            -3,
            ["delay time=3/8 feedback=.22 tone=2350 ping_pong=true mix=.26"],
        ),
        "valve": (inlet, -20.4, 0.105, -6, ["tape drive=.1 warmth=.41"]),
        "under": (root, -13, 0, None, []),
        "step": (felt, -8, 0, None, []),
        "knuckle": (knuckle, -10.8, -0.09, -18, ["tape drive=.15 warmth=.47"]),
        "paper": (paper, -11.5, 0.07, -15, []),
        "sand": (tick, -20, -0.22, -23, []),
        "thumb": (
            "jazz-box layers.0.soft=0.68 layers.0.buzz=0.01",
            -12,
            0.25,
            -14,
            ["hp cutoff=145", "lp cutoff=2940"],
        ),
        "heel": ("brush-kit", -11, -0.08, -14, ["hp cutoff=215", "lp cutoff=2800"]),
    }


def score(row):
    cursor = 0
    tokens = []
    for t, n, d, v in sorted(row):
        assert t >= cursor - 1e-6 and 0 < v <= 1, (t, n, cursor)
        if t > cursor + 1e-6:
            tokens.append(f"R/{(t - cursor) / 4:.9f}b")
        tokens.append(f"{n}/{d / 4:.9f}b@{v:.4f}")
        cursor = t + d
    assert cursor < END
    tokens.append(f"R/{(END - cursor) / 4:.9f}b")
    return " ".join(tokens)


# Lift a note off each chord. When it has found the four notes,
# give a whole bar to each sixteenth of the hand's pattern.
LIFT = {
    2: "A3",
    4: "B3",
    6: "D4",
    8: "A3",
    10: "C4",
    12: "B3",
    14: "D4",
    16: "A3",
    18: "C4",
    20: "B3",
    22: "D4",
    24: "E4",
    26: "C4",
    28: "B3",
    30: "A3",
    32: "C4",
    34: "A3",
    36: "C4",
    38: "G3",
    40: "A3",
    42: "C4",
    44: "B3",
    46: "D4",
}


def exposure(play):
    # First try one step at a time over the changing roots.
    for pair, level in ((2, 0.47), (4, 0.53), (6, 0.57)):
        play("long", pair * PAIR + 0.25, LIFT[pair], 59.5, level)
    for pair, pitches, level in (
        (8, ("A3", "C4", "B3", "E4"), 0.67),
        (16, ("A3", "C4", "B3", "E4"), 0.59),
        (24, ("E4", "C4", "B3", "A3"), 0.57),
        (32, ("D4", "B3", "C4", "G3"), 0.58),
        (40, ("A3", "C4", "B3", "E4"), 0.52),
    ):
        for i, (start, end, pitch) in enumerate(zip(ON, (*ON[1:], 16), pitches, strict=True)):
            # Leave the missing guitar answer empty. Hold E across
            # the change of direction at the end of Still.
            if pair == 24 and not i:
                continue
            stop = (end - start) * BAR - (4.5 if i == 3 else 1.34)
            if pair == 16 and i == 3:
                stop = 8 * BAR - 1.34
            # Give the first low crossings to the thumb. Catch on B
            # the way the closer does, then hand the long C to the
            # valve one octave up. The glass comes back down on G.
            if pair == 16 and i in (1, 2):
                stop -= (0.75 if i == 1 else 2) * BAR
            if pair == 32 and i == 1:
                stop -= BAR
            if pair == 32 and i == 2:
                # Let the low note follow the pipe almost to the
                # arrival of the bass. Release before all three meet.
                stop = (37 * PAIR + 26 - 2.64 + 2.5) - (pair * PAIR + 0.25 + start * BAR)
            if pair == 40 and not i:
                stop = 47.5
            play(
                "long",
                pair * PAIR + 0.25 + start * BAR,
                pitch,
                stop,
                level * (1, 0.84, 0.9, 0.78)[i],
            )


# Hold the last key. Then the last two. The same four
# releases turn up in a different place each time the wrist
# sets off late. On the far side of the solo the thumb takes
# over. Follow its answer D B C G all the way back into A.
# Indices into the four-bar group, followed by maximum holds.
IMAGES = {
    2: ((3,), (26,)),
    4: ((2, 3), (9, 23)),
    6: ((1, 2, 3), (10, 2.51, 19)),
    8: ((0, 1, 2, 3), (14, 3, 2.52, 16)),
    10: ((0, 1, 2, 3), (2.45, 12, 2.51, 12)),
    12: ((0, 2, 3), (11, 2.51, 17)),
    14: ((0, 2, 3), (16, 2.51, 8)),
    16: ((0, 3), (7, 12)),
    18: ((3,), (8,)),
    26: ((0,), (14,)),
    28: ((0, 1), (2.45, 7)),
    30: ((0, 2, 3), (12, 2.51, 6)),
    32: ((0, 1, 2, 3), (3, 3, 2.51, 17)),
    34: ((3, 4, 7), (8, 7, 8)),
    36: ((0, 3, 4, 7), (9, 8, 8, 3)),
    38: ((2, 3, 4, 7), (5, 9, 7, 4)),
    40: ((0, 1, 2, 3), (3, 3, 2.1, 5.5)),
    42: ((0, 2, 3), (3, 2.1, 4.5)),
    44: ((0, 3), (6, 10)),
    46: ((3,), (6,)),
}


def afterimage(rows):
    for i, (a, chord, d, v) in enumerate(rows["bloom"]):
        cell = int(a // PAIR)
        if cell not in IMAGES:
            continue
        lo, _ = chord.split(",")
        rows["bloom"][i] = (a, lo, d, v)
        base = cell * PAIR
        source = "thumb" if 34 <= cell <= 42 else "wrist"
        group = sorted(e for e in rows[source] if base <= e[0] < base + 64)
        fingers, holds = IMAGES[cell]
        for j, (finger, hold) in enumerate(zip(fingers, holds, strict=True)):
            t, n, length, _ = group[finger]
            off = t + length
            pitch = n[0] + ("3" if n[0] in "ABG" else "4")
            if j + 1 < len(fingers):
                t, _, length, _ = group[fingers[j + 1]]
                hold = min(hold, t + length - off - 0.78)
            # Let D B C G travel another bar before it lights up.
            # Thumb and its response never have to fight for the C.
            if cell == 40:
                off += BAR
            # The two little semitone turns need an empty space
            # before the second note, including the glass decay.
            if pitch in ("C4", "B3"):
                for k in ("long", "thumb", "valve", "light"):
                    for t, p, _, _ in rows[k]:
                        if {pitch, p} == {"C4", "B3"} and t >= off + hold:
                            hold = min(hold, t - off - 1.8)
                if j + 1 < len(fingers):
                    t, p, length, _ = group[fingers[j + 1]]
                    if {pitch[0], p[0]} == {"B", "C"}:
                        hold = min(hold, t + length + (BAR if cell == 40 else 0) - off - 1.8)
            level = 0.73 if j == len(fingers) - 1 else 0.63
            if pitch == "G3" and cell >= 40:
                level = 0.59 if cell == 40 else 0.51
            if any(
                pitch == p and t < off + hold and t + d > off
                for t, p, d, _ in rows["long"] + rows["bloom"]
            ):
                level *= 0.7
            rows["iris"].append((off, pitch, hold, level))


# A few knocks under the brush. Pull the brush off every other one
# as the thumb takes over. Keep the lean of the paper.
KNOCK = {
    4: "...+..++",
    12: "+.++x+x+",
    26: "x.x.x+++",
    34: "x+x+x+++..",
}


def handover(rows):
    take = {i + j: v for i, line in KNOCK.items() for j, v in enumerate(line) if v != "."}
    notes = sorted(rows["wrist"] + rows["thumb"] + rows["light"])
    paper = rows["paper"]
    rows["paper"] = []
    heel = rows["heel"]
    rows["heel"] = []
    for a, p, d, v in paper:
        pair = int(a // PAIR)
        if pair not in take:
            rows["paper"].append((a, p, d, v))
            continue
        if a % PAIR < 16:
            # Stop the C with the side of the hand. When the thumb
            # turns the line round it leaves a B there instead. Catch
            # the octave under the pick but stay level with the thumb.
            stop = {q[0] for t, q, l, _ in notes if t < a < t + l and q in ("C5", "C4", "B3")}
            assert len(stop) == 1, (pair, a, stop)
            n = "C4" if stop == {"C"} else "B3"
            # Twice the long exposure shows B under the top C.
            # Let it tip the hand towards the thumb's coming turn.
            if pair in (14, 30):
                assert any(t < a < t + l and q == "B3" for t, q, l, _ in rows["long"])
                n = "B3"
            b = next(t for t, q, _, _ in notes if t > a and q in ("B4", "B3", "C4"))
            if pair == 41:
                # Iris has the early B on the way out.
                b = next(t for t, q, _, _ in rows["iris"] if t > a and q == "B3")
            assert 0.6 < b - a < 1.35, (pair, a, b, n)
            rows["knuckle"].append((a, n, min(0.71, b - a - 0.18), v))
        else:
            # Leave the answer to the string and the next footfall.
            assert pair in (15, 35, 40)
    for a, p, d, v in heel:
        pair = int(a // PAIR)
        if p != "s" or (take.get(pair) != "x" and not (a % PAIR >= 16 and pair in (15, 35, 40))):
            rows["heel"].append((a, p, d, v))


def across(rows):
    """The last A in the guitar answer starts to outlast the bar."""

    def change(part, pair, before, pitch, start, end):
        edge = pair * PAIR
        (note,) = [q for q in rows[part] if abs(q[0] - edge - before) < 0.00001 and q[1] == pitch]
        rows[part].remove(note)
        rows[part].append((edge + start, pitch, end - start, note[3]))

    # One open string. Let its octave answer first, then let
    # the sustaining voice take the tail from the same key.
    for edge, start in ((2, -12.78), (16, -0.63)):
        change("thumb", edge, start, "A3", start, 4.94)
        change("long", edge, 0.25, "A3", 4.94, 59.75 if edge == 2 else 94.91)
    change("thumb", 12, -0.63, "A3", -0.63, 4.94)

    # Even where the kick drops out and comes back, keep the
    # string down. Let Light play E until the hand is free.
    change("thumb", 20, -1.92, "A3", -1.92, 4.04)
    change("light", 20, 0.09, "E4", 0.09, 4.04)
    change("thumb", 20, 0.04, "E4", 4.04, 5.44)
    change("thumb", 26, -7.91, "E4", -7.91, -4.25)
    rows["thumb"].append((26 * PAIR - 4.25, "A3", 9.19, 0.53))

    # Bring the last A up to the release of the one behind it.
    # Let it ring across the low root. At the end the glass starts
    # it and the hand catches it on the other side of the line.
    change("thumb", 32, -6.68, "B3", -6.68, -4.25)
    change("thumb", 32, -0.63, "A3", -4.25, 9.79)
    change("light", 44, -1.81, "A3", -1.86, 0.09)
    change("thumb", 44, -1.86, "A3", 0.09, 4.94)


def half_light(rows):
    """Let one held note change hands without striking all three at once."""

    def take(part, pair, pitch, old, start, end):
        edge = pair * PAIR
        (r,) = [r for r in rows[part] if r[1] == pitch and abs(r[0] - edge - old) < 1e-5]
        rows[part].remove(r)
        rows[part].append((edge + start, pitch, end - start, r[3]))
        return r[3]

    # Keep the air moving for just long enough to open the pipe.
    # Let the glass take the A as the low hand goes over the bar.
    for pair in (16, 32, 44):
        take("valve", pair, "A4", -2.64, -2.64, 0.09)
    # Take the last A back when the glass repeats it.
    take("light", 44, "A4", 0.09, 0.09, 3.09)
    rows["valve"].append((44 * PAIR + 3.09, "A4", 5.71 - 3.09, 0.5767))

    # On the lower B, play two equal dotted taps into the breath.
    # Keep the guitar attack and the end of the note where they were.
    for pair in (20, 22, 34):
        take("thumb", pair, "B3", 9.205, 9.205, 10.705)
        take("light", pair, "B3", 9.255, 10.705, 12.205)
        take("valve", pair, "B3", 9.36, 12.205, 15.23)


def second_tap(rows):
    """Keep the fingers on C, B, A. Take B back up to C on air."""

    def give(key, pair, pitch, old, start, end):
        edge = pair * PAIR
        (note,) = [r for r in rows[key] if r[1] == pitch and abs(r[0] - edge - old) < 1e-5]
        rows[key].remove(note)
        rows[key].append((edge + start, pitch, end - start, note[3]))

    # The first C already passes from the intake to the thumb.
    # On the next two turns let the glass finish what the thumb starts.
    # The last one gets a little knock at the end.
    for i, end in ((22, 8.61), (34, 8.12)):
        give("thumb", i, "C4", 6.01, 6.01, 7.51)
        give("light", i, "C4", 6.06, 7.51, end)

    # Turn the doubled B at the top of the second phrase into a call
    # and catch. The third time it is the breath that leads in instead.
    give("thumb", 22, "B3", 0.04, 0.04, 3.04)
    give("light", 22, "B3", 0.09, 3.04, 5.44)

    # At the bottom of the line the hands part company. Keep the pulse
    # on the descending side; go the other way from B to C in the air.
    for i in (20, 22, 34):
        hand = 14.04 if i == 20 else 14.01
        give("valve", i, "B3", 12.205, 10.705, hand)
        give("light", i, "B3", 10.705, hand, 15.36)

    # Three beats of the little clock, then the same string in glass.
    # Leave the last answer to the longer line through Iris.
    for i, p, a in ((20, "A3", 14.04), (22, "E4", 14.01)):
        give("thumb", i, p, a, a, a + 3)
        give("light", i, p, a + 0.05, a + 3, a + 6)


def fourth_step(rows):
    """Three short steps from the hand to the glass. On the fourth the feet come back."""

    def share(i, pitch, old, chair, first, second, start, end):
        def take(k, a):
            (event,) = [r for r in rows[k] if r[1] == pitch and abs(r[0] - i * PAIR - a) < 1e-5]
            rows[k].remove(event)
            return event[3]

        levels = {chair: take(chair, old), "light": take("light", old + 0.05)}
        for k, a, b in ((first, start, start + 3), (second, start + 3, end)):
            rows[k].append((i * PAIR + a, pitch, b - a, levels[k]))

    # Thumb to Light to Iris. The first repeat from the glass
    # falls exactly where the slow pad takes the E from it.
    for i, a in ((38, 14.01), (39, 14.12)):
        share(i, "E4", a, "thumb", "thumb", "light", a, a + 6)

    # Give the same turn to Wrist, then take it up an octave.
    # Keep the bass and the little late step just where they were.
    for i, a in ((40, 14.04), (41, 14.15), (42, 14.01), (43, 14.12)):
        share(i, "E4" if i < 42 else "E5", a, "wrist", "wrist", "light", a, a + 5.9)


def little_rest(rows):
    """From the last tick to the echo on E."""

    # A sixteenth is the unit. Sand lifts at 6.81 and falls silent
    # after the first two turns. Keep that point in the phrase.
    for j, (c, e, level) in enumerate(
        ((6.01, 14.06, 0.41), (6.15, 14.17, 0.34), (6.04, 14.04, 0.30), (6.12, 14.15, 0.2224))
    ):
        origin = (46 + j) * PAIR
        # Light repeats every three steps. At the other end of the
        # gesture, put the second repeat exactly on the high E.
        fraction = j / 3
        seam = origin + round(6.81 + fraction * (e - 6 - 6.81), 4)
        (hand,) = [r for r in rows["wrist"] if r[1] == "C5" and abs(r[0] - origin - c) < 1e-5]
        rows["wrist"].remove(hand)
        a, p, length, v = hand
        end = a + length
        if j == 3:
            (glass,) = [r for r in rows["light"] if r[1] == p and abs(r[0] - origin - 6.17) < 1e-5]
            rows["light"].remove(glass)
            end = glass[0] + glass[2]
            level = glass[3]
        rows["wrist"].append((a, p, seam - a, v))
        rows["light"].append((seam, p, end - seam, level))


def compose():
    rows = defaultdict(list)

    def play(chair, t, n, d, v):
        rows[chair].append((t, n, d, v))

    def swing(i):
        return i + (0.165 if i % 2 else 0)

    exposure(play)
    pair = 0
    for name, size in BREATHS:
        for j in range(size):
            a = pair * PAIR
            field = FIELDS[pair % len(FIELDS)]
            # Keep the time of the question when its answer becomes the tune.
            shade = 20 <= pair < 24 or 34 <= pair < 40
            turn = 20 <= pair < 26 or 32 <= pair < 42
            if turn:
                field = ("a", "a", "e", "e", "f", "f", "g", "g", "d", "d")[
                    (pair - (20 if pair < 26 else 32))
                ]
            bass, fifth, voicing = GROUND[field]
            if name == "after" and j >= size - 2:
                bass, fifth, voicing = GROUND["d"]
            mist = name == "mist"
            still = name == "still"
            after = name == "after"
            vanishing = after and j >= size - 2
            wide = name in ("double", "sun")
            climb = name in ("path", "current")
            split = BEHIND.get(pair, 0)
            inner = pair in (7, 13, 17, 27, 29, 33)
            assert not (split and shade)
            catch = ON[4 - split] + 16 if split else 32
            # Change the ratio of reflected light to string, not the theme.
            opening = (0.62, 0.68, 0.72, 0.76)[j % 4]
            digital = (
                0.55 + 0.36 * j / size
                if climb
                else 0.96
                if wide
                else 0.83
                if still
                else 0.77 - 0.4 * j / size
                if after
                else opening
            )
            body = (0.49 if still else 0.74 if wide else 0.84) * (1, 0.91, 0.96, 0.82)[j % 4]
            # In the long swell E turns over onto B then reaches up to A;
            # at the still point only the high double catches the light.
            # A breath left over from the closer. First just the upper E,
            # then B E, then the four notes stretched across two bars.
            # Answer the thumb with the inversion in Still, then turn back.
            trace = {
                2: 1,
                5: 1,
                7: 2,
                12: 3,
                16: 4,
                20: 4,
                22: 4,
                24: 3,
                27: 2,
                30: 3,
                32: 4,
                34: 4,
                36: 4,
                38: 4,
                42: 2,
                44: 4,
                45: 3,
                46: 2,
                47: 1,
            }.get(pair, 0)
            # Above the thumb, turn the last G of Signal up an octave.
            # Start to walk down to E. Turn back up through F, open out
            # into the high E, then settle on two longer notes.
            if 36 <= pair <= 39:
                song = (
                    (("D4", "A4", "G4", "E4"), (0, 12, 18, 28)),
                    (("F4", "G4", "A4", "C5"), (2, 11, 17, 26)),
                    (("B4", "D5", "E5"), (1, 13, 20)),
                    (("D5", "A4"), (0, 15)),
                )[pair - 36]
                notes, slots = song
                trace = len(slots)
                for i, (slot, pitch) in enumerate(zip(slots, notes, strict=True)):
                    stop = slots[i + 1] if i + 1 < trace else 32
                    play(
                        "valve",
                        a + slot - 2.64,
                        pitch,
                        stop - slot - 0.58,
                        (0.78, 0.81, 0.67, 0.61)[i],
                    )
            elif trace:
                tones = (
                    ("D4", "B3", "C4", "G3")
                    if pair in (20, 22, 34, 36)
                    else ("A4", "C5", "B4", "E5")
                )
                for i in range(4 - trace, 4):
                    t = a + (0, 12, 18, 28)[i] - 2.64
                    play(
                        "valve",
                        t,
                        tones[i],
                        (8.35, 5.87, 8.16, 3.82)[i] * (0.82 if pair in (12, 16, 32) else 1),
                        (0.73, 0.51, 0.62, 0.71)[i] * (0.79 if pair < 12 or after else 1),
                    )
            if (
                not trace
                and not inner
                and split < 2
                and 4 <= pair < 48
                and pair not in (11, 15, 18, 19, 31, 40, 41, 42)
            ):
                note = ("E5", "B4", "A4", "C5", "B4", "E5", "A5", "E5")[(pair - 4) % 8]
                play(
                    "thread",
                    a + 13.65,
                    note,
                    17 if not wide else 24,
                    (0.51 if climb else 0.76 if wide else 0.7) * (0.8 + 0.06 * (pair % 4)),
                )
            contour = (1, 0.96, 0.8, 0.93) if j % 2 == 0 else (0.83, 0.76, 0.94, 1.07)
            # The FM attack stays on the original accents. Let the picked
            # notes skim through the answering bar before the next downbeat.
            low = (
                ("E4", "C4", "B3", "A3"),
                ("E4", "C4", "B3", "G3"),
                ("B3", "C4", "B3", "E4"),
                ("A3", "B3", "C4", "E4"),
            )[pair % 4]
            shape = low if shade else ("A4", "C5", "B4", "E4") if turn else SWERVE
            for i, (at, note) in enumerate(zip(ON, shape, strict=True)):
                t = a + swing(at) + 0.04 + (0, 0.08, -0.03, 0.11)[(i * pair) % 4]
                weight = (0.97, 0.67, 0.76, 0.88)[i] * contour[i]
                late = i >= 4 - split
                if late:
                    # Short and palm-muted where the answer brushes the next A.
                    play(
                        "wrist",
                        t + 16,
                        note,
                        (4.37, 2.15, 3.08, 1.53)[i],
                        (0.66 if trace else 0.75) * weight,
                    )
                elif shade:
                    play("thumb", t, note, (5.4, 2.6, 3.8, 6)[i], 0.97 * weight)
                else:
                    play("wrist", t, note, (4.9, 2.32, 3.5, 5.9)[i], body * weight)
                if pair == 49 and i == 3:
                    # Leave the last high E entirely to the fingers.
                    continue
                # Give short low crossings back to the trailing glass.
                close = i > 0 and {shape[i - 1][0], note[0]} == {"C", "B"}
                if "acbe"[i] in INHALE.get(pair, "") and not (shade and close):
                    assert not late
                    # If B brushes C, let the second swell come in
                    # later and cut it off before the full bloom.
                    lead = 0.82 if close else 2.4
                    play(
                        "intake",
                        t - lead,
                        note,
                        lead,
                        (0.97 if close else 0.87 if wide else 0.76 if not still else 0.58) * weight,
                    )
                    continue
                play(
                    "light",
                    t + 0.05,
                    note,
                    (5.1, 2.4, 3.7, 3.82)[i],
                    min(0.97, (1.09 if late else digital) * weight * (0.82 if shade else 1)),
                )
            # The second bar is where the reflection grows. The last time
            # leave only the E in the air.
            # Keep the full hook every other turn. Echo the two
            # inside notes from Green Again, then turn them over
            # after the room changes, stepping up rather than down.
            if inner:
                upward = pair >= 27
                play("wrist", a + 22.12, "B4" if upward else "C5", 2.13, 0.48)
                play("wrist", a + 25.18, "C5" if upward else "B4", 3.04, 0.54)
            elif split or (shade and 36 <= pair <= 39):
                pass
            elif shade and trace:
                play("wrist", a + 26.1, "E4" if pair % 4 else "A4", 4.85, 0.47)
            elif shade:
                # Stretch the original opening into a high, widely spaced reply.
                play("wrist", a + 19.1, "A4" if pair % 2 == 0 else "B4", 5.1, 0.52)
                play("wrist", a + 26.1, "C5" if pair % 2 == 0 else "E4", 4.85, 0.44)
            elif 40 <= pair <= 43:
                # One whole answer is left to the delay. When the thumb
                # returns its last two notes have taken on the glass overtone.
                if pair in (42, 43):
                    play("light", a + 25.36, "C4", 2.8, 0.5)
                    play("light", a + 30.19, "G3" if pair == 42 else "A3", 1.56, 0.59)
            elif wide or (climb and j >= 2) or (after and j < 3):
                for k, (slot, p) in enumerate(((18, "B4"), (23, "A4"), (26, "E4"))):
                    if (trace and k != 0) or (k == 1 and not wide):
                        continue
                    play("light", a + swing(slot) + 0.05, p, 2.35, (0.46, 0.28, 0.6)[k] * digital)
            if not (mist and j == 0) and not vanishing and (pair % 2 == 0 or (mist and j == 1)):
                if pair in LIFT:
                    tones = voicing.split(",")
                    tones.remove(LIFT[pair])
                    # Let the new bass note into the chord early instead
                    # of doubling the long note as it crosses the bar.
                    # In Still let C fall to B between G and E.
                    voicing = {
                        10: "F3,E4",
                        18: "F3,E4",
                        20: "G3,E4",
                        26: "F3,A3",
                        34: "E3,G3",
                    }.get(pair, ",".join(tones))
                play(
                    "bloom",
                    a + 0.25,
                    voicing,
                    PAIR * (1 if mist and j == 1 else 2) - 4.5,
                    0.52 if mist else 0.78 if wide else 0.62,
                )
            if not (mist and j < 2) and not vanishing:
                play(
                    "under",
                    a + 0.54,
                    bass,
                    9.25 if trace and not still else 11 if not still else 17.5,
                    0.65 if still else 0.79 if trace else 0.83,
                )
                if not still and not (after and j >= 2) and pair != 41:
                    play("under", a + 16.5, bass, 7.55, 0.71)
                    if wide or j % 2:
                        play("under", a + 26.14, fifth, 3.66, 0.5)
            # The A held over from Green Again becomes the root of a small
            # guitar answer. First a single open string, then part of the low
            # tune. When both hands meet, Thumb takes over the first bar.
            if mist and j < 2:
                play("thumb", a + 0.135, "A3" if not j else "E4", 13.45, 0.56 if not j else 0.45)
                if j:
                    play("thumb", a + 19.22, "A3", 8.63, 0.53)
            leadin = {9: 1, 10: 2, 11: 3, 14: 2, 15: 3, 18: 4, 19: 4, 30: 2, 31: 3, 32: 4, 33: 4}
            if inner:
                # Keep one low note under the glass, then let
                # the high pair finish the turn.
                play("thumb", a + 18.92, "E4" if pair != 27 else "A3", 2.69, 0.61)
            elif pair in leadin:
                count = leadin[pair]
                for i, pitch in enumerate(("E4", "C4", "B3", "A3")[:count]):
                    if (16.38, 22.25, 25.32, 30.08)[i] >= catch - 1:
                        break
                    t = (16.38, 22.25, 25.32, 30.08)[i]
                    d = (
                        (4.91, 2.54, 3.64, 1.72)[i]
                        if i < count - 1
                        else min((31.07 if count == 3 else 31.87) - t, 6.64)
                    )
                    play(
                        "thumb",
                        a + t,
                        pitch,
                        min(d, catch - t - 0.38) if split else d,
                        (0.83, 0.57, 0.76, 0.96)[i] * (1 if pair % 2 else 0.93),
                    )
                if count == 3:
                    play("thumb", a + 31.37, "A3", 0.51, 0.58)
            elif pair == 41:
                pass
            elif 40 <= pair <= 43:
                # The closer's D B C G cuts across the old answer. Keep its
                # contour on the guitar but let the last G rise to A.
                for i, pitch in enumerate(("D4", "B3", "C4", "G3" if pair < 43 else "A3")):
                    t = a + (16.21, 22.08, 25.31, 30.14)[i]
                    play("thumb", t, pitch, (4.57, 2.8, 3.6, 1.63)[i], (0.84, 0.55, 0.73, 0.93)[i])
            elif not (mist or vanishing or shade or (after and j >= 2)):
                if split >= 3:
                    if split == 3:
                        play("thumb", a + 16.21, "E4", 4.2, 0.59)
                else:
                    play(
                        "thumb",
                        a + 18.08,
                        ("B3", "B3", "A3", "C4")[j % 4],
                        4.4 if still else 2.8,
                        0.62 if wide else 0.53,
                    )
                    if split == 2:
                        pass
                    elif j % 4 != 3:
                        play("thumb", a + 24.09, "E4", 4.81, 0.73 if wide else 0.6)
                    else:
                        play("thumb", a + 23.2, "B3", 2.9, 0.56)
                    if not split and (wide or name == "current") and j % 2 == 1:
                        play("thumb", a + 29.21, "A3", 1.89, 0.44)
            pulse = not ((mist and j < 2) or (still and j < size - 2) or (after and j >= 2))
            if pulse:
                for at in (0, 10, 16, 26):
                    if at % 16 and (mist or still or after):
                        continue
                    # one breath before the drop into Still and after Sun
                    if (wide and j == size - 1 or pair == 41) and at >= 16:
                        continue
                    play("step", a + at + 0.023, "A1", 2.26, 0.91 if at % 16 == 0 else 0.67)
                if not (mist or still):
                    for at in (8, 24):
                        if wide and j == size - 1 and at >= 16:
                            continue
                        # A brush leads on one side of the answer and trails
                        # the other. Let the wood alone mark a few backbeats.
                        if at == 24 and (
                            inner or split or pair in (11, 19, 31, 33, 39, 41, 43) or trace >= 3
                        ):
                            continue
                        lean = (0.06, 0.22, 0.12, 0.19)[pair % 4]
                        play(
                            "paper",
                            a + at + lean,
                            "D3",
                            1.25,
                            0.67 if at == 8 else 0.48 if pair in leadin else 0.57,
                        )
                        play(
                            "heel",
                            a + at + (0.012 if at == 8 else 0.34),
                            "s",
                            0.96,
                            0.37 if split else 0.63 if wide else 0.51,
                        )
                        if at == 8 and pair % 4 == 2:
                            play("heel", a + 11.24, "h", 0.65, 0.41)
            if not vanishing:
                for beat in range(8):
                    t = beat * 4
                    if split and t + 2 >= catch - 2:
                        continue
                    if (inner or pair in leadin or 40 <= pair <= 43) and beat >= 4:
                        continue
                    if (mist or still or after or shade) and beat % 2 == 0:
                        continue
                    if wide and j == size - 1 and beat >= 4:
                        continue
                    play("sand", a + t + 2.06, "C6", 0.75, 0.66 if beat % 2 else 0.51)
                    if (wide or name == "current") and not shade and beat in (1, 3, 6):
                        play("sand", a + t + 3.19, "A5", 0.48, 0.36)
                    if name == "sun" and 1 < j < size - 2 and beat in (0, 4):
                        play("heel", a + t + 0.07, "hp", 1, 0.69)
            pair += 1
    assert pair * PAIR == END
    afterimage(rows)
    handover(rows)
    across(rows)
    half_light(rows)
    second_tap(rows)
    fourth_step(rows)
    little_rest(rows)
    tracks = []
    for chair, (patch, gain, pan, space, fx) in chairs().items():
        tr = {
            "name": chair,
            "patch": patch,
            "gain": f"{gain}dB",
            "pan": pan,
            "score": score(rows[chair]),
            "fx": fx,
        }
        if space is not None:
            tr["sends"] = {"sky": f"{space}dB"}
        tracks.append(tr)
    return {
        "meta": {
            "title": "Inside Lane",
            "artist": "chirpers",
            "album": "Swifts at the Lights",
            "year": 2026,
            "track": 1,
        },
        "about": "The breath opens on A and the glass carries it. Play the lower B in three touches: wood, glass and air.",
        "tempo": BPM,
        "event_stable": True,
        "tail": "0s",
        "ceiling": "-1.5dB",
        "tracks": tracks,
        "buses": {
            "sky": {
                "fx": [
                    "hp cutoff=298",
                    "reverb kind=hall decay=3.7s mix=1 predelay=34ms",
                    "lp cutoff=5500",
                ]
            }
        },
        "master": {
            "auto": {
                "landing": {
                    "points": [["0b", 0], [f"{END / 4 - 1.45}b", 0], [f"{END / 4 - 0.025}b", 1]]
                }
            },
            "fx": [
                "hp cutoff=29",
                "glue threshold=-17dB ratio=1.55 attack=22ms release=149ms mix=.55",
                "gain gain=7.8dB",
                {"type": "gain", "gain": mod("0dB", "auto.landing", -108)},
            ],
        },
    }


if __name__ == "__main__":
    print(json.dumps(compose(), indent=2))
