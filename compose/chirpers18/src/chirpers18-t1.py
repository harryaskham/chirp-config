"""Inside Lane. Roll away. Wind the high string round a low moving spindle."""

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


def handover(rows):
    """Touch the edge of C as it drops to B, using the heel's late placement."""
    for pair in (
        7,
        10,
        11,
        12,
        14,
        15,
        16,
        17,
        18,
        19,
        26,
        28,
        30,
        31,
        32,
        33,
        34,
        35,
        36,
        37,
        38,
        39,
        40,
        41,
    ):
        n = "B3" if pair in (14, 30, 35, 39) else "C4"
        t = PAIR * pair + 8 + (0.06, 0.22, 0.12, 0.19)[pair % 4]
        rows["knuckle"].append((t, n, 0.48 if pair == 41 else 0.71, 0.67))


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

    # Thumb to Light to Iris. At the home pulse the first glass repeat
    # can fall a little behind the intake of breath.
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
        # gesture, write the second repeat against the high E.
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


# A wheel in the answering bar. The left hand catches a little of the
# string each time it goes round; take the felt off on the second climb.
def reel():
    spindle = voice(
        [
            {"name": "key", "wave": "sine", "ratio": 2.012, "audible": False},
            {"wave": "triangle", "pm": [{"from": "key", "depth": mod(0.05, "env.grip", 0.69)}]},
            {"wave": "sine", "ratio": 1.003, "level": "-10dB"},
            {"type": "noise", "color": "pink", "level": mod("-63dB", "env.grip", 37)},
        ],
        env("6ms", "202ms", 0.12, "84ms"),
        ["hp cutoff=91", "lp cutoff=2670", "peak cutoff=690 q=.85 gain=1.3dB"],
        env={"grip": env("3ms", "55ms", 0, "22ms")},
        pitch=mod(0, "env.grip", 0.39),
    )
    # Palm against the rim, not a second bright snare.
    palm = voice(
        [
            {"wave": "sine"},
            {"wave": "sine", "ratio": 1.63, "level": "-9dB"},
            {"type": "noise", "color": "pink", "level": "-4dB"},
        ],
        env("3ms", "112ms", 0, "38ms"),
        ["hp cutoff=140", "lp cutoff=4260"],
        pitch=mod(0, "env.press", 3.7),
        env={"press": env("2ms", "25ms", 0, "14ms")},
    )
    return {
        "spindle": (spindle, -16.1, -0.105, -16, ["tape drive=.13 warmth=.36"]),
        "palm": (palm, -13.6, 0.08, -19, []),
    }


def roll(rows):
    # Keep the upper rests and the stopped-string knocks. Give the
    # space underneath to the revolving answer and a two-handed brush.
    # Bass roots taken from the actual voicings, including the turns off D.
    lower = {int(t // PAIR): p for t, p, _, _ in rows["under"] if t % PAIR < 1}
    courses = {
        "D2": ("A2", "C3", "B2", "E3"),
        "F2": ("A2", "C3", "A2", "E3"),
        "C2": ("G2", "C3", "B2", "E3"),
        "G1": ("G2", "B2", "A2", "D3"),
        "A1": ("A2", "C3", "B2", "E3"),
        "E2": ("G2", "B2", "A2", "E3"),
    }
    # Try the same interval turn first as a winding-up figure, then as
    # a held low note struck by the thumb with a quicker upper answer.
    over = True

    def add(lane, at, pitch, length, velocity):
        rows[lane].append((round(base + at, 5), pitch, length, velocity))

    for pair in range(50):
        base = PAIR * pair
        stop = pair in (19, 43)
        active = 8 <= pair < 20 or 29 <= pair < 44
        run = 12 <= pair < 19 or 32 <= pair < 43
        lead = 20 <= pair < 24
        high = over and active
        root = lower.get(pair, "D2")
        course = courses[root]
        if pair == 0:
            add("spindle", 16, "A2", 4.41, 0.57)
            add("spindle", 22.08, "C3", 2.18, 0.47)
            add("spindle", 25.19, "B2", 2.67, 0.51)
            add("spindle", 30.05, "E3", 1.79, 0.58)
            continue
        if pair >= 46:
            # Wind the wire in under the final C. A low D goes to A,
            # then give the high E back its own register. No final kick.
            for slot, n, length, v in (
                ((16.11, "D2", 7.74, 0.69), (26.16, "A2", 3.94, 0.48)),
                ((16.11, "D2", 7.69, 0.66), (26.15, "A2", 3.81, 0.48)),
                ((0.11, "D2", 9.54, 0.73), (16.13, "A2", 7.46, 0.66), (26.14, "E2", 3.71, 0.54)),
                ((0.12, "D2", 10.48, 0.68), (16.06, "A1", 5.94, 0.63), (24.04, "E2", 4.9, 0.52)),
            )[pair - 46]:
                add("under", slot, n, length, v)
            if pair < 48:
                add("sand", 6.06, "C6", 0.75, 0.5 if pair == 46 else 0.33)
                add("spindle", 16.13, "A2", 5.11, 0.51)
                add("spindle", 22.12, "C3", 2.47, 0.44)
                add("spindle", 25.21, "B2", 3.78, 0.48)
            continue
        if lead:
            if pair in (21, 23):
                add("spindle", 16.18, "E3", 5.64, 0.41)
                add("spindle", 22.06, "C3", 2.55, 0.38)
                add("spindle", 25.17, "B2", 3.8, 0.45)
            continue
        # Arcs of 6+3+5+2 sixteenths contract to 3+2+2+1. The
        # accent tips over the end of bar one to lead into bar two.
        if active and not stop:
            if high:
                shape = (0, 6, 9, 14, 18, 21, 23, 25, 28, 31)
                degrees = (0, 1, 2, 3, 2, 1, 0, 1, 2, 3)
            else:
                shape = (0, 3, 5, 7, 10, 14, 16, 22, 25, 30)
                degrees = (0, 1, 2, 3, 2, 1, 0, 1, 2, 3)
            for i, (slot, index) in enumerate(zip(shape, degrees, strict=True)):
                if (
                    (pair % 4 == 3 and i >= 8)
                    or (i in (4, 5) and not run)
                    or (pair == 41 and i >= 6)
                ):
                    continue
                p = course[index]
                if high and slot >= 16:
                    p = p[0] + str(int(p[-1]) + 1)
                attack = slot + (0.134 if slot % 2 else 0.062) + (0.033 if i in (1, 6, 9) else 0)
                space = shape[i + 1] - slot if i < 9 else 32 - slot
                touch = (0.73, 0.52, 0.55, 0.66, 0.48, 0.54, 0.72, 0.51, 0.56, 0.68)[i]
                add(
                    "spindle",
                    attack,
                    p,
                    min(space - 0.32, 2.32 if run else 3.74),
                    touch * (0.87 if high and slot >= 16 else 1),
                )
        elif pair not in (19, 24, 43, 45):
            for i, slot in enumerate((16.08, 22.07, 25.19, 30.04)):
                if (i in (1, 2) and pair % 2 == 0) or (pair in (2, 44) and i > 0):
                    continue
                add(
                    "spindle",
                    slot,
                    course[i],
                    (4.92, 2.26, 3.46, 1.63)[i],
                    (0.62, 0.46, 0.5, 0.58)[i],
                )
        # Start with the pad on the downbeat; leave its heel late. The
        # palms answer each other on two and four at true running speed.
        thin = pair < 4 or pair in (24, 25, 44, 45)
        for bar in (0, 16):
            if (stop or pair == 41) and bar:
                continue
            lift = (pair + bar // 16) % 4
            kicks = (
                (0,)
                if thin
                else (0, 10)
                if not run
                else ((0, 7, 10), (0, 6, 11), (0, 10), (0, 7, 12))[lift]
            )
            for slot in kicks:
                add(
                    "step",
                    bar + slot + (0 if slot == 0 else 0.118 if slot % 2 else 0.045),
                    "A1",
                    1.83,
                    0.84 if not slot else 0.58 if slot < 9 else 0.66,
                )
            if not thin:
                # Let Knuckle or a kick have the centre; don't double every accent.
                cuts = (4, 12) if active else (8,)
                for slot in cuts:
                    t = bar + slot + (0.11, 0.072, 0.153, 0.098)[lift]
                    if not active and any(
                        abs(a - base - t) < 0.28 for a, _, _, _ in rows["knuckle"]
                    ):
                        continue
                    weight = (0.71 if slot == 4 else 0.64) if run else 0.6
                    add("palm", t, "E3", 1.23, weight)
                    add("heel", t + 0.04, "s", 0.84, weight * (0.75 if bar else 0.82))
                    if (not bar and pair % 2 == 0) or (bar and slot == 12):
                        add("paper", t + 0.071, "D3", 1.1, weight * 0.78)
                if run and lift in (0, 2):
                    add("palm", bar + 9.13, "A3", 0.74, 0.32)
                    if lift == 0:
                        add("palm", bar + 15.24, "E3", 0.46, 0.28)
            # The brush alternates with the grain, never laid straight
            # across the backbeat. Give the last guitar answer clear air.
            for slot in range(0, 16, 2):
                if slot % 4 == 0 and (not run or slot != 0):
                    continue
                if thin and slot not in (6, 14):
                    continue
                if (bar and pair in (9, 11, 15, 18, 30, 33, 39, 42)) and slot > 6:
                    continue
                if slot == 14 and lift == 3:
                    continue
                if run and slot in (0, 6) and lift != 1:
                    add(
                        "heel",
                        bar + slot + 0.047,
                        "hp" if not slot else "h",
                        0.72,
                        0.48 if not slot else 0.37,
                    )
                else:
                    add("sand", bar + slot + 0.06, "C6", 0.75, 0.51 if slot in (6, 14) else 0.39)
                if run and slot == 10 and lift in (1, 3):
                    add("sand", bar + 11.21, "A5", 0.48, 0.29)
        if stop:
            add("palm", 17.18, "E3", 0.9, 0.44)
            add("palm", 19.11, "A3", 0.7, 0.35)
            add("paper", 22.05, "D3", 1.36, 0.37)


def freewheel(rows):
    # The low string has learned the whole figure. Let the last two notes
    # get a little closer to the piano each time it comes round. At speed
    # it's the sound of two people finding the same downstroke.
    follows = True
    plucks = rows["spindle"]
    plucks[:] = [r for r in plucks if not 160 * 4 <= r[0] < 232 * 4]
    for turn in range(9):
        t = (20 + turn) * PAIR
        root, third, step = (
            ("A2", "C3", "B2")
            if turn < 4
            else ("A2", "C3", "A2")
            if turn < 8
            else ("G2", "C3", "B2")
        )
        centre = t + 16

        def pick(slot, pitch, length, v, centre=centre):
            plucks.append((round(centre + slot, 5), pitch, length, v))

        if turn == 0:
            pick(0.25, root, 5.6, 0.52)
            pick(6.22, third, 2.2, 0.47)
            continue
        # First answer has space for the bass. Open up the E string
        # just before the hand comes round to the A again.
        if turn in (3, 5, 6, 7):
            pick(-9.84, third, 2.28, 0.41 if turn < 5 else 0.5)
            pick(-6.68, step, 3.21, 0.48)
        if turn == 4:
            # Let the piano give the top of the phrase alone.
            pick(0.12, root, 5.29, 0.56)
            continue
        delay = (0, 1.46, 1.32, 1.14, 0, 1.04, 0.84, 0.59, 0.33)[turn]
        shift = delay if follows else -delay
        pick(0.17, root, 4.53, 0.66 if turn < 5 else 0.72)
        pick(5.84, third, 2.27, 0.53)
        pick(10.10 + shift, step, 1.65 if follows else 2.46, 0.63)
        pick(14.17 + shift * 0.46, "E3", 1.02, 0.64 if follows else 0.59)

    # The drummer answers the last two notes without doubling every
    # pitched attack. After the quiet answer, the snare passes between
    # hands. Keep all the kicks, and the two quick ghost pickups.
    for lane in ("palm", "heel", "paper", "spindle"):
        result = []
        for t, p, d, v in rows[lane]:
            if 232 * 4 <= t < 352 * 4:
                bar = int(t // 16) - 58
                slot = t % 16
                second = bar % 2 == 1
                if lane == "spindle" and second:
                    if (bar % 8 in (1, 3) and 8 <= slot < 13) or (bar % 8 == 5 and slot > 14):
                        continue
                    if 6 <= slot < 8:
                        v *= 0.85
                elif lane == "heel" and p == "s":
                    if (bar % 4 in (0, 3) and slot > 11) or (bar % 4 == 2 and slot < 6):
                        continue
                    v *= 0.83 if second else 0.96
                elif lane == "paper" and (slot < 6 or bar % 4 == 3):
                    continue
                elif lane == "palm" and 11 < slot < 13:
                    # Move the accented answer through the same B/E
                    # spacing as the picked string. Leave the last swish
                    # where it is. Let the stop at b344 happen only once.
                    if second and bar < 28 and bar % 8 != 7:
                        delay = (0.41, 0.35, 0.28, 0.16)[(bar // 2) % 4]
                        shift = delay if follows else -delay
                        result.extend(
                            [
                                (round(t - slot + 10.41 + shift, 5), "A3", 0.71, 0.51),
                                (round(t - slot + 14.17 + shift * 0.46, 5), "E3", 0.62, 0.59),
                            ]
                        )
                        continue
                    if not second:
                        v *= 0.85 if bar % 4 == 0 else 1.03
            result.append((t, p, d, v))
        rows[lane] = result


def off_the_brake(rows):
    # Take the A C B E that opened the record apart. First the string
    # plays it through. Then let the drummer steal the E, then both notes.
    # The hole is still a whole bar without the foot. Count back in on skin.
    early = True
    for i, beat in enumerate(range(292, 352, 8)):
        start = beat * 4
        stop = beat == 332

        def clear(lane, first=0, start=start):
            rows[lane] = [r for r in rows[lane] if not start + first <= r[0] < start + BAR]

        def put(lane, t, p, length, v, start=start):
            rows[lane].append((round(start + t, 5), p, length, v))

        clear("spindle")
        clear("palm", 6)
        clear("sand", 8)
        clear("heel", 8)
        clear("paper", 8)
        # Same fingers, shorter reach as the tempo winds up. Leave the last
        # bar to the thumb, and the bar before to the upper voice.
        if i < 7:
            put("spindle", 0.27 if stop else 0.71, "A3", 3.46, 0.56 if stop else 0.67)
            put("spindle", 6.09 if stop else 6.27, "C4", 1.49, 0.49 if stop else 0.56)
        if i in (0, 1, 3, 4):
            put("spindle", 9.19, "B3", 2.82, 0.68 if i == 4 else 0.6)
        if i in (0, 3):
            put("spindle", 14.06, "E4", 1.41, 0.66)
            put("palm", 12.14, "E3", 0.86, 0.48)
            continue
        # One hand on its own. On the repeat hear the first note still
        # pitched, then only its rhythm. Don't fill the space with cymbals.
        lean = (0.0, 0.07, -0.02, 0.0, 0.05, 0.0, -0.04, 0.02)[i]
        shift = lean - (1 if early else 0)
        if i not in (1, 4):
            put("palm", 9.19 + shift, "B3", 0.94, 0.56 if stop else 0.63)
        put("palm", 14.06 + shift, "E3", 1.12, 0.66 if stop else 0.71)

    # In the bar before the gap, let the B and E ring out from Wrist.
    # Come back with the piano and foot, not seven simultaneous attacks.
    # Slip the low answer a half-beat behind, back under the last four.
    for lane in ("light", "spindle", "sand", "heel", "palm", "paper", "step"):
        kept = []
        for t, p, d, v in rows[lane]:
            beat = t / 4
            if 330 <= beat < 332 and lane in ("light", "spindle", "sand", "palm"):
                continue
            if 336 <= beat < 340:
                if lane == "step" and beat == 336:
                    v = 0.68
                if (lane in ("light", "heel", "sand") and beat < 337) or lane == "spindle":
                    continue
                if lane in ("paper", "palm", "heel") and beat >= 338:
                    continue
            kept.append((t, p, d, v))
        rows[lane] = kept
    for slot, p, length, v in (
        (2.14, "A2", 3.03, 0.63),
        (7.18, "C3", 1.59, 0.53),
        (10.23, "B2", 2.22, 0.58),
        (15.09, "E3", 0.72, 0.65),
    ):
        rows["spindle"].append((336 * 4 + slot, p, length, v))
    # Let the foot skip on the way out, even as the string falls away.
    rows["palm"].append((336 * 4 + 12.14, "E3", 0.97, 0.65))
    rows["step"].extend([(336 * 4 + 7.12, "A1", 1.72, 0.53), (344 * 4 + 7.09, "A1", 1.69, 0.56)])
    rows["heel"].append((344 * 4 + 12.18, "s", 0.78, 0.43))


def first_footfall(rows):
    # The quiet guitar gets sixteen beats alone. Then teach the foot the
    # finger pattern, one note at a time. Answer the thumb on a low string.
    spring = True
    for lane in ("step", "under", "palm", "heel", "sand"):
        rows[lane] = [r for r in rows[lane] if not 176 * 4 <= r[0] < 232 * 4]
    turns = (
        ("E2", "C2", "B1", "E2"),
        ("A1", "C2", "B1", "E2"),
        ("F2", "C2", "A1", "E2"),
        ("F2", "C2", "A1", "E2"),
        ("F2", "C2", "A1", "E2"),
        ("F2", "C2", "A1", "E2"),
        ("C2", "G1", "B1", "E2"),
    )
    for j, pitches in enumerate(turns):
        base = (176 + 8 * j) * 4

        def put(lane, t, p, d, v, base=base):
            rows[lane].append((round(base + t, 5), p, d, round(v, 5)))

        # First bar: a long first vowel, then three shorter, singing notes.
        # The last E stops short of the answer from Spindle. Only bring
        # back the low tonic beneath that answer once the tune is in F.
        heat = (0.71, 0.78, 0.85, 0.9, 1, 0.94, 1)[j]
        for i, (slot, span, v) in enumerate(
            ((0.49, 4.88, 0.88), (6.38, 1.98, 0.69), (9.48, 3.51, 0.75), (14.31, 1.19, 0.64))
        ):
            put("under", slot, pitches[i], span, heat * v)
        if j >= 2:
            put(
                "under",
                16.56,
                pitches[0],
                (9.1, 7.8, 8.4, 7.1, 8.2)[j - 2],
                0.66 if j < 4 else 0.76,
            )
        if j in (3, 5, 6):
            put("under", 26.13, "C3" if j < 6 else "G2", 2.22, 0.49)
        # Pick up either the third or the fourth finger with the kick.
        # Then let the other foot carry on while the strings keep singing.
        put("step", 0, "A1", 1.72, 0.82 * heat)
        put("step", 14.04 if spring else 9.10, "A1", 1.27, 0.63 * heat)
        if j >= 1:
            put("step", 16, "A1", 1.68, 0.81 * heat)
        if j >= 2:
            put("step", (26.06, 23.09, 26.08, 23.13, 26.09)[j - 2], "A1", 1.3, 0.65 * heat)
        if j in (3, 5):
            put("step", 28.12, "A1", 1.21, 0.48 * heat)
        if j >= 2:
            put("step", 6.03, "A1", 1.11, 0.5 * heat)
        # Skin starts at half pace. On the climb, run the snare twice
        # as often, leaving holes for the knuckle instead of layering it.
        blows = ((), (24,), (8, 24), (8, 20, 28), (4, 12, 20, 28), (4, 12, 20), (4, 12, 20, 28))[j]
        for i, slot in enumerate(blows):
            lag = (0.08, 0.16, 0.11, 0.21)[(i + j) % 4]
            put("palm", slot + lag, "E3", 0.97, (0.57 if i % 2 else 0.68) * heat)
            if j >= 2 and (slot + j) % 3:
                put("heel", slot + lag + 0.055, "s", 0.74, (0.47 if i % 2 else 0.52) * heat)
        brush = (
            (),
            (14, 22),
            (2, 10, 18, 26, 30),
            (2, 6, 14, 18, 22, 26, 30),
            (2, 6, 10, 14, 18, 26, 30),
            (2, 6, 10, 18, 22, 26),
            (2, 10, 14, 18, 22, 26, 30),
        )[j]
        for i, slot in enumerate(brush):
            put("sand", slot + 0.074 + 0.03 * (i % 3), "C6", 0.7, (0.48 if i % 2 else 0.36) * heat)
    # Leave space at the top of the second run. Keep the high piano;
    # let the glass glint behind, not through, the accented note.
    rows["light"] = [
        (t, p, d, v * 0.72 if 192 * 4 <= t < 232 * 4 and p.endswith("5") else v)
        for t, p, d, v in rows["light"]
    ]
    rows["paper"] = [
        (t, p, d, v * 0.74 if 232 * 4 <= t < 330 * 4 else v)
        for t, p, d, v in rows["paper"]
        if not (232 * 4 <= t < 330 * 4 and int(t // BAR) % 4 == 1)
    ]
    # One reminder at the late pickup: still a breath, not a new downbeat.
    rows["step"].append((332 * 4 + (13.03 if spring else 8.16), "A1", 1.11, 0.46))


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
            pair += 1
    assert pair * PAIR == END
    afterimage(rows)
    handover(rows)
    across(rows)
    half_light(rows)
    second_tap(rows)
    fourth_step(rows)
    little_rest(rows)
    roll(rows)
    freewheel(rows)
    off_the_brake(rows)
    first_footfall(rows)
    tracks = []
    for chair, (patch, gain, pan, space, fx) in (chairs() | reel()).items():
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
        "about": "The lower string teaches the foot its four-note turn. When the piano gives B and E to the rim, the foot remembers.",
        "tempo": [
            {"at": 0, "bpm": 120, "ramp": False},
            {"at": 32, "bpm": 120, "ramp": False},
            {"at": 80, "bpm": 144, "ramp": True},
            {"at": 144, "bpm": 144, "ramp": False},
            {"at": 160, "bpm": 112, "ramp": True},
            {"at": 208, "bpm": 112, "ramp": False},
            {"at": 256, "bpm": 140, "ramp": True},
            {"at": 288, "bpm": 140, "ramp": False},
            {"at": 320, "bpm": 152, "ramp": True},
            {"at": 352, "bpm": 152, "ramp": False},
            {"at": 384, "bpm": 124, "ramp": True},
        ],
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
                "gain gain=6.9dB",
                {"type": "gain", "gain": mod("0dB", "auto.landing", -108)},
            ],
        },
    }


if __name__ == "__main__":
    print(json.dumps(compose(), indent=2))
