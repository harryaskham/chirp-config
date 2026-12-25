"""Towpath. The catch. A change of bow, an answer in the wood."""

import json
from collections import defaultdict

BAR = 12  # sixteenths
BLOCK = 8 * BAR
FORM = [
    ("gate", 16),
    ("rope", 24),
    ("drift", 24),
    ("lock", 16),
    ("reach", 24),
    ("tack", 16),
    ("fields", 24),
    ("steps", 16),
]
END = sum(bars for _, bars in FORM) * BAR
# One breath rising from C over G, an intake and a longer falling answer.
RIBBON = ("C4", "Eb4", "G4", "F4", "D4", "Eb4", "G4", "F4", "D4", "C4")
UP = ("C4", "Eb4", "G4", "A4", "G4", "F4", "Eb4", "D4", "C4", "D4")
WIND = ("C4", "D4", "F4", "Eb4", "D4", "C4", "G4", "F4", "Eb4", "D4")
FLY = ("C4", "Eb4", "G4", "Bb4", "A4", "G4", "A4", "G4", "F4", "D4")
HEADS = (
    RIBBON,
    RIBBON,
    RIBBON,
    WIND,
    RIBBON,
    UP,
    UP,
    WIND,
    WIND,
    RIBBON,
    UP,
    FLY,
    FLY,
    UP,
    RIBBON,
    WIND,
    RIBBON,
    RIBBON,
)
TIME = (0.26, 13, 16, 21, 31, 43, 53, 66, 70, 77)
SPAN = (10, 2.1, 3.8, 8, 9.6, 7.2, 11.1, 2.7, 5.6, 12.2)
# One foot on the bank, one in the water. Change under the held note, not with it.
BANK = {
    "g": ("G1", "D2", "Bb3,D4,F4"),
    "c": ("C2", "G2", "Eb3,Bb3,D4"),
    "f": ("F1", "C2", "A3,C4,Eb4"),
    "b": ("Bb1", "F2", "F3,C4,D4"),
    "e": ("Eb2", "Bb2", "G3,Bb3,F4"),
    "a": ("Ab1", "Eb2", "C4,Eb4,G4"),
    "m": ("F1", "C2", "Ab3,C4,Eb4"),
    "s": ("G1", "D2", "F3,C4,D4"),
    "v": ("G1", "D2", "F3,B3,D4"),
}
ROUTE = (
    "ggcc",
    "ggcc",
    "ccff",
    "eebb",
    "ggcc",
    "ccff",
    "bbgg",
    "eeff",
    "ggee",
    "ggcc",
    "ccff",
    "ffbb",
    "eebb",
    "ggcc",
    "ccff",
    "bbgg",
    "ggcc",
    "cceb",
)
assert len(HEADS) == len(ROUTE) == END // BLOCK - 2


# Number the ten positions along the ribbon from C. First lose
# the top of the climb, then the notes on either side of it.
# After the lock even the two quick skips change banks. Come
# back the other way, keeping the falling line on the far side.
FAR = {
    2: (2,),
    3: (1, 2),
    4: (1, 2, 3),
    5: (1, 2, 3, 4),
    6: (1, 2, 3, 4, 6),
    7: (1, 2, 3),
    9: (6, 7, 8),
    10: (1, 2, 3, 4, 5, 6),
    11: (1, 2, 3, 4, 5, 6, 7, 8, 9),
    12: (3, 4, 5, 6, 7, 8, 9),
    13: (4, 5, 7, 8, 9),
    14: (3, 4),
    16: (7, 8),
}


# The first skip takes three sixteenths, the skip home takes four.
# Start with one stone. Open both halves around the first close A.
# Leave the second descent to the rope; its E flat meets the low D.
# The brush can lead the line out of the lock but must be quiet
# for the long crossing, and for the solo on the tow rope.
SKIPS = {
    1: (2,),
    2: (1, 2),
    3: (1, 2),
    4: (1, 2),
    5: (1, 2, 7, 8),
    6: (1, 2),
    7: (1, 2),
    9: (7, 8),
    10: (1, 2, 7, 8),
    12: (1, 2, 7, 8),
    13: (1, 7, 8),
    14: (1, 2),
    16: (7, 8),
}


# The paired strokes at 20 and 26 straddle the change of bar. Let
# them ring together first. Then draw the flute's opening C Eb G F
# across the four pairs. The lower voice takes its time getting home.
# Entries are (reed onset within the block, pitch, bowed duration).
# A dash gives up an attack under the bow. No new time slots.
WAKE = {
    1: ((20, "D4", 11), (26, "-", 0)),
    2: ((20, "C4", 4.7), (26, "Eb4", 3.48)),
    3: ((20, "C4", 4.7), (26, "Eb4", 3.98), (44, "G4", 8.6), (50, "-", 0)),
    4: (
        (20, "C4", 4.7),
        (26, "Eb4", 4.21),
        (44, "G4", 4.7),
        (50, "F4", 10.1),
        (68, "D4", 4.7),
        (74, "C4", 11.5),
    ),
    5: (
        (20, "C4", 4.7),
        (26, "Eb4", 4.21),
        (44, "G4", 4.7),
        (50, "A4", 6),
        (68, "G4", 4.7),
        (74, "F4", 6),
    ),
    6: (
        (20, "C4", 4.7),
        (26, "D4", 11.4),
        (44, "F4", 4.7),
        (50, "G4", 6),
        (68, "F4", 4.7),
        (74, "D4", 6),
    ),
    7: (
        (20, "C4", 12.5),
        (26, "-", 0),
        (44, "D4", 4.7),
        (50, "F4", 12.5),
        (68, "Eb4", 4.7),
        (74, "C4", 11.8),
    ),
    8: (
        (8, "C4", 10.3),
        (20, "G4", 5.1),
        (26, "F4", 8.1),
        (36, "D4", 10.2),
        (48, "C4", 8.5),
        # Open the bow in the gap. Lift it for the return of
        # the flute, so the echo makes the two notes touch.
        (58, "G4", 7.5),
        (80, "F4", 6),
    ),
    # Keep the eight rising pairs the reed worked out in the lock.
    # Hold their last note towards the next stroke, then let go as
    # the delayed flute reaches the high point on the far bank.
    9: ((27, "D4", 6.7), (35, "F4", 12), (75, "F4", 6.7), (83, "G4", 12.1)),
    10: ((27, "G4", 6.7), (35, "Bb4", 12.4), (75, "Bb4", 6.7), (83, "C5", 12.1)),
    # Take a sixteenth off each answer from the second high C.
    # By the last G the first return takes over on release.
    11: ((27, "G4", 6.7), (35, "C5", 9), (75, "F4", 6.7), (83, "Bb4", 8)),
    12: ((27, "Eb4", 6.7), (35, "G4", 7), (75, "D4", 6.7), (83, "G4", 6)),
    # At the bend let the figure back down. Leave the low solo alone.
    13: (
        (20, "G4", 8.6),
        (24, "-", 0),
        (30, "F4", 7.5),
        (33, "-", 0),
        (40, "Eb4", 8.3),
        (50, "D4", 9),
    ),
    14: (
        (20, "F4", 8.6),
        (24, "-", 0),
        (30, "Eb4", 7.5),
        (33, "-", 0),
        (40, "D4", 8.3),
        (50, "C4", 11.3),
    ),
    16: ((20, "D4", 10.2), (26, "-", 0), (44, "C4", 10.7), (50, "-", 0)),
}


def draw(events):
    # Use the exact old shuttle times, including the late answer at
    # the lock. These windows contain at most one attack per chair.
    lines = {(i, slot): (pitch, length) for i, row in WAKE.items() for slot, pitch, length in row}
    reed = []
    for at, note, span, velocity in events["reed"]:
        i = int(at // BLOCK)
        key = (i, int(at % BLOCK))
        if key not in lines:
            reed.append((at, note, span, velocity))
            continue
        pitch, length = lines.pop(key)
        if pitch == "-":
            continue
        if 9 <= i <= 12:
            assert pitch == note
        peak = {1: 0.62, 2: 0.62, 8: 0.63, 10: 0.7, 11: 0.62, 12: 0.62, 16: 0.62}.get(i, 0.77)
        events["wake"].append((at, pitch, length, peak * (0.78 if length < 7 else 1)))
    assert not lines, lines
    events["reed"] = reed


# Which chord member swings free, in each four bars. One long D
# tips to C. Move the hinge down another step to B flat. At the
# lock rock twice as fast, then untie one end of the figure.
MOORING = (
    (None, None),
    (None, "D4"),
    (None, "C4"),
    ("Bb3", "D4"),
    (None, "D4"),
    ("Bb3", "C4"),
    ("D4", "D4"),
    ("Bb3", "C4"),
    ("D4", "Bb3"),
    ("D4", "D4"),
    ("D4", "C4"),
    ("C4", "D4"),
    ("Bb3", "D4"),
    ("C4", "Bb3"),
    ("C4", "C4"),
    ("D4", None),
    ("D4", "D4"),
    (None, None),
)


def moor(events):
    # Keep a pair of notes on the bank, let the third one come and
    # go. Play the toe of the moving note on the last eighth.
    for j, (a, p, d, v) in enumerate(events["bank"]):
        i = int(a // BLOCK)
        end = int(a % BLOCK >= 48)
        n = MOORING[i][end]
        if i == 15 and end:
            # Give the whole D to the bow. Lift the leading note
            # before the bottom C arrives on the rope.
            events["bank"][j] = (a, "F3,B3", 9.92, v)
            continue
        if n is None:
            continue
        notes = p.split(",")
        notes.remove(n)
        # The line sounds an octave underneath. With C in the foot,
        # float the minor third up to G to clear the low D.
        if notes == ["Eb3", "Bb3"] and n == "D4":
            notes[0] = "G3"
        events["bank"][j] = (a, ",".join(notes), d, v)
        base = i * BLOCK + 48 * end
        strokes = [(10.24, 19.72, 0.64)]
        if 3 <= i <= 5 or i in (13, 14):
            strokes = [(10.24, 13.41, 0.65), (34.24, 7.66, 0.49)]
        elif 6 <= i <= 8:
            strokes = [(4.25, 5.39, 0.52), (10.24, 13.41, 0.67), (34.24, 7.66, 0.49)]
        elif 9 <= i <= 12:
            # Carry the opening D across the bar line. Alternate
            # a long, close pluck with a pair a little further off.
            strokes = [
                (4.25, 5.39, 0.52),
                (10.24, 11.2, 0.64),
                (28.25, 5.39, 0.47),
                (34.24, 8.96, 0.53),
            ]
            if i >= 11:
                strokes = strokes[2:] if end else strokes[:2]
        elif i == 15:
            strokes = [(10.24, 11.2, 0.55)]
        elif i == 16:
            strokes = [(10.24, 7.66, 0.48)] if not end else [(34.24, 7.66, 0.42)]
        # Break the pattern for the rising A and the passing E flats.
        # After the skip comes back, start a beat later. At the lock
        # let the low rope finish the note before the long reply.
        if (i, end) in ((3, 1), (5, 0)):
            strokes[0] = (10.24, 9.31, 0.62)
        elif i in (6, 10) and not end:
            strokes[:2] = [(16.24, 7.13, 0.59)]
        elif i == 6 and end:
            strokes[:2] = [(17.24, 9.81, 0.57)]
        elif i == 8 and not end:
            strokes[1] = (10.24, 7.31, 0.64)
        elif i == 9 and not end:
            strokes[-1] = (34.24, 7.06, 0.52)
        elif i == 16 and not end:
            strokes = [(4.25, 6.72, 0.51)]
        for t, length, weight in strokes:
            events["post"].append((base + t, n, length, weight))
    # Recall the opening stroke between the last two notes of the
    # low solo. First D passes to the flute after 2.3 ms. Now it
    # comes up an octave just after the low D, into the next C.
    (low,) = [e for e in events["rope"] if e[1] == "D3" and int(e[0] // BLOCK) == 15]
    # On the second crest, let go before the distant G comes back.
    for j, (a, p, d, v) in enumerate(events["wake"]):
        if int(a // BLOCK) == 11 and p == "C5":
            events["wake"][j] = (a, p, 5.72, 0.55)
    high = low[0] + low[2] + 0.02
    events["wake"].extend([(high, "D4", 5.8, 0.47), (high + 6, "C4", 6.62, 0.47)])
    for j, (a, p, d, v) in enumerate(events["wake"]):
        if int(a // BLOCK) == 16 and p == "D4":
            events["reed"].append((a, p, 3.74, 0.81))
            del events["wake"][j]
            break
    # Don't double the new figure with the old shuttle.
    events["reed"] = [
        e
        for e in events["reed"]
        if not any(n == e[1] and t - 2.4 < e[0] < t + d for t, n, d, _ in events["post"])
    ]

    # Give the short stroke time to fade before the next one. Rest
    # under the first high C and the stone; after the solo leave the
    # answer to the reed. Do not fill those spaces with the shuttle.
    plucked = []
    for a, n, d, v in events["post"]:
        cell = int(a // BLOCK)
        t = a % BLOCK
        if (cell == 10 and 74 < t < 80) or (cell == 13 and 55 < t < 60) or (cell == 16 and t < 12):
            continue
        if 9 <= cell <= 12 and t % 24 < 6:
            d, v = 3.32, round(v * 0.87, 4)
        plucked.append((a, n, d, v))
    events["post"] = plucked


# Take the click off the chain and let the same pluck carry it.
# At first the last of each three strokes catches. Then the first.
# Keep the new edge on the short D, not on every fall of the hand.
def catch(events):
    bare = []
    for note in events["post"]:
        at = note[0]
        cell, pos = divmod(round(at, 2), BLOCK)
        slot = round(pos % 48, 2)
        if cell in (6, 7):
            click = slot == 34.24
        elif cell == 8:
            click = slot == 4.25
        elif cell in (9, 10):
            click = slot in (4.25, 28.25)
        elif cell in (11, 12):
            click = pos < 6
        else:
            click = False
        if not click:
            bare.append(note)
            continue
        if cell != 8:
            (tick,) = [e for e in events["chain"] if e[1] == "h" and 0 < at - e[0] < 0.11]
            events["chain"].remove(tick)
        events["pawl"].append(note)
    events["post"] = bare


def patch(layers, a, d, s, r, filters):
    return {
        "synth": {"layers": layers, "amp": {"a": a, "d": d, "s": s, "r": r}, "filters": filters},
        "play": {"gate": 1, "vel_sens": 0.76, "humanize": {"time": "0ms", "vel": 0}},
    }


def voices():
    # One source, two distances. The return draws a tempo-locked dotted path
    # through each long note. The near part has no delay of its own.
    near = {
        "extends": "flute",
        "synth": {
            "amp": {"a": "117ms", "r": "237ms"},
            "layers": [
                {
                    "name": "tone",
                    "type": "wind",
                    "exciter": "jet",
                    "breath": 0.29,
                    "bright": 0.27,
                    "pressure": {"value": 0.361, "mod": [{"src": "vel", "amount": 0.354}]},
                },
                {
                    "name": "chiff",
                    "type": "noise",
                    "level": {"value": "-73dB", "mod": [{"src": "env.chiff", "amount": 38}]},
                },
            ],
        },
        "fx": [],
    }
    # Brush the skin on a long diagonal. A low wooden resonance is tuned
    # to the departing note of the flute. Keep this out of the delay but
    # send some to the same hall as the pulsed return.
    sweep = patch(
        [
            {"type": "noise", "color": "pink", "level": "-24dB"},
            {"wave": "sine", "ratio": 0.998, "level": "-12dB"},
            {"wave": "triangle", "ratio": 2.006, "level": "-23dB"},
        ],
        "229ms",
        "197ms",
        0.13,
        "138ms",
        ["hp cutoff=168", "peak cutoff=1860 gain=2dB q=.75", "lp cutoff=3350"],
    )
    # The tow rope swells up under the flute, catches the air column
    # and sinks an octave. A moving triangle rubs the third partial
    # into the rounder sound of the second. Follow the flute's delay.
    rope = patch(
        [
            {"wave": "triangle", "level": "-5dB", "cents": -3.2},
            {"name": "rub", "wave": "sine", "ratio": 1.002, "audible": False},
            {
                "wave": "sine",
                "ratio": 2,
                "level": "-7dB",
                "pm": [
                    {
                        "from": "rub",
                        "depth": {"value": 0.08, "mod": [{"src": "env.pull", "amount": 0.61}]},
                    }
                ],
            },
            {
                "wave": "sine",
                "ratio": 3.003,
                "level": {"value": "-23dB", "mod": [{"src": "env.pull", "amount": 14}]},
            },
            {"wave": "pulse", "width": 0.26, "level": "-26dB", "cents": 3.6},
        ],
        "124ms",
        "435ms",
        0.59,
        "239ms",
        ["hp cutoff=116", "lp cutoff=2490"],
    )
    rope["synth"]["env"] = {"pull": {"a": "153ms", "d": "412ms", "s": 0.1, "r": "195ms"}}
    rope["synth"]["pitch"] = {"value": 0, "mod": [{"src": "env.pull", "amount": -0.22}]}
    wash = patch(
        [
            {"wave": "saw", "unison": 3, "detune": 0.108, "spread": 0.8, "level": "-17dB"},
            {"wave": "triangle", "level": "-7dB", "cents": 4},
            {"wave": "sine", "cents": -4},
        ],
        "285ms",
        "1.2s",
        0.43,
        "907ms",
        ["hp cutoff=194", "lp cutoff=1620"],
    )
    foot = patch(
        [
            {"wave": "triangle", "level": "-6dB"},
            {"wave": "sine", "ratio": 1.001},
            {"wave": "pulse", "width": 0.31, "level": "-22dB"},
        ],
        "13ms",
        "451ms",
        0.3,
        "90ms",
        ["hp cutoff=31", "lp cutoff=354"],
    )
    # Tap the rim rather than sweeping it. A brief inharmonic ring
    # bends down into the note that the other bank will play next.
    stone = patch(
        [
            {"name": "rim", "wave": "sine", "ratio": 2.71, "audible": False},
            {
                "wave": "sine",
                "pm": [
                    {
                        "from": "rim",
                        "depth": {"value": 0.02, "mod": [{"src": "env.skip", "amount": 0.66}]},
                    }
                ],
            },
            {"wave": "triangle", "ratio": 2.004, "level": "-14dB"},
            {"type": "noise", "color": "pink", "level": "-32dB"},
        ],
        "15ms",
        "179ms",
        0.18,
        "139ms",
        ["hp cutoff=109", "lp cutoff=2700"],
    )
    stone["synth"]["env"] = {"skip": {"a": "8ms", "d": "101ms", "s": 0, "r": "58ms"}}
    stone["synth"]["pitch"] = {"value": 0, "mod": [{"src": "env.skip", "amount": 0.78}]}
    # A low bowed harmonic rhythm beneath the long flight, not a second lead.
    loom = patch(
        [
            {"wave": "pulse", "width": 0.18, "level": "-18dB", "cents": -3},
            {"wave": "sine", "level": "-6dB"},
            {"wave": "sine", "ratio": 2.003, "level": "-15dB"},
        ],
        "24ms",
        "180ms",
        0.14,
        "109ms",
        ["hp cutoff=93", "lp cutoff=1860"],
    )
    # A bowed edge to the reed's round sound. The pulse carries the
    # breath of the flute into the phase of the held note. A little
    # of the return takes the dotted path back across the water.
    wake = patch(
        [
            {"name": "hair", "wave": "pulse", "width": 0.32, "cents": -3.1, "level": "-21dB"},
            {
                "wave": "sine",
                "pm": [
                    {
                        "from": "hair",
                        "depth": {"value": 0.045, "mod": [{"src": "env.drag", "amount": 0.24}]},
                    }
                ],
            },
            {"wave": "triangle", "cents": 3.9, "level": "-8dB"},
            {
                "wave": "sine",
                "ratio": 2.003,
                "level": {"value": "-20dB", "mod": [{"src": "env.drag", "amount": 9}]},
            },
            {"type": "noise", "color": "pink", "level": "-42dB"},
        ],
        "146ms",
        "624ms",
        0.64,
        "281ms",
        ["hp cutoff=191", "lp cutoff=2510"],
    )
    wake["synth"]["env"] = {"drag": {"a": "184ms", "d": "379ms", "s": 0.13, "r": "135ms"}}
    wake["synth"]["pitch"] = {"value": 0, "mod": [{"src": "env.drag", "amount": -0.084}]}
    # Finger on a mooring line. A little metal at the nail, a
    # round octave below the pluck and a pair of beating strings.
    post = patch(
        [
            {"name": "twist", "wave": "triangle", "ratio": 1.998, "level": "-16dB"},
            {
                "wave": "sine",
                "ratio": 1,
                "pm": [
                    {
                        "from": "twist",
                        "depth": {"value": 0.035, "mod": [{"src": "env.nail", "amount": 1.17}]},
                    }
                ],
            },
            {"wave": "sine", "ratio": 1.004, "level": "-8dB"},
            {"wave": "triangle", "ratio": 0.5, "level": "-13dB"},
            {
                "wave": "sine",
                "ratio": 3.011,
                "level": {"value": "-38dB", "mod": [{"src": "env.nail", "amount": 24}]},
            },
        ],
        "28ms",
        "586ms",
        0.31,
        "295ms",
        ["hp cutoff=105", "lp cutoff=1960"],
    )
    post["synth"]["env"] = {"nail": {"a": "14ms", "d": "167ms", "s": 0.02, "r": "66ms"}}
    # Wood and wire. A quick rub at the start, a third harmonic
    # that falls away before the two sine strings stop beating.
    pawl = json.loads(json.dumps(post))
    face = pawl["synth"]
    face["amp"]["a"] = "8ms"
    face["filters"][-1] = "lp cutoff=4380"
    face["env"]["tooth"] = {"a": "4ms", "d": "94ms", "s": 0, "r": "39ms"}
    face["layers"].append(
        {
            "type": "noise",
            "color": "pink",
            "level": {"value": "-69dB", "mod": [{"src": "env.tooth", "amount": 54}]},
        }
    )
    face["layers"].append(
        {
            "wave": "sine",
            "ratio": 8.09,
            "level": {"value": "-72dB", "mod": [{"src": "env.tooth", "amount": 54}]},
        }
    )
    return {
        "post": (
            post,
            -19.1,
            -0.17,
            ["tape drive=.12 warmth=.47"],
            {"air": "-11dB", "print": "-16dB"},
        ),
        "pawl": (
            pawl,
            -19.1,
            -0.17,
            ["tape drive=.12 warmth=.47"],
            {"air": "-11dB", "print": "-16dB"},
        ),
        "kite": (
            near,
            -8.45,
            0.068,
            [
                "hp cutoff=203",
                "peak cutoff=844 q=1.2 gain=-1.9dB",
                "lp cutoff=4570",
                "peak cutoff=1880 q=1.2 gain=-4.6dB",
                "highshelf cutoff=2490 gain=-2.1dB",
            ],
            {"print": "-2.9dB", "air": "-8dB"},
        ),
        # The same jet of air sent across the water. Only the wet
        # signal comes back. The amplitude dips every eighth-note.
        # Trigger it six sixteenths early: the first return is on
        # the flute's old slot, with no new attack underneath.
        "far": (
            "towpath-kite",
            -5.28,
            0.095,
            [
                "hp cutoff=225",
                "peak cutoff=1880 q=1.2 gain=-4.6dB",
                "delay time=3/8 mix=1 feedback=.31 tone=3480",
                "tremolo rate=4.4hz depth=.92",
                "lp cutoff=4050",
            ],
            {"air": "-6dB"},
        ),
        "rope": (
            rope,
            -14.7,
            -0.06,
            ["tape drive=.13 warmth=.5"],
            {"air": "-10dB", "print": "-8dB"},
        ),
        "bank": (wash, -22, 0.09, ["tape drive=.11 warmth=.6"], {"air": "-11dB"}),
        "reed": (
            loom,
            -14,
            0.23,
            [
                "tape drive=.14 warmth=.53",
                "delay time=3/16 mix=.24 feedback=.22 tone=1660 ping_pong=true",
            ],
            {"air": "-16dB"},
        ),
        "wake": (
            wake,
            -16.4,
            -0.045,
            ["tape drive=.12 warmth=.64"],
            {"air": "-10dB", "print": "-11dB"},
        ),
        "foot": (foot, -14.1, 0, ["tape drive=.19 warmth=.73"], {}),
        "sweep": (sweep, -14.4, 0.07, [], {"air": "-8dB"}),
        "stone": (stone, -11.6, -0.12, ["tape drive=.1 warmth=.6"], {"air": "-12dB"}),
        "leather": ("break-kit", -10, 0, ["lp cutoff=1370", "hp cutoff=48"], {}),
        "sleeve": ("break-kit", -17, -0.13, ["hp cutoff=236", "lp cutoff=3680"], {"air": "-21dB"}),
        "chain": (
            "brush-kit",
            -13.4,
            0.18,
            ["hp cutoff=2100", "highshelf cutoff=6580 gain=-3dB"],
            {"air": "-21dB"},
        ),
    }


def score(seq):
    out = []
    cursor = 0
    for at, pitch, length, vel in sorted(seq):
        assert at >= cursor - 1e-6 and length > 0 and 0.01 < vel <= 1, (
            pitch,
            at,
            length,
            vel,
            cursor,
        )
        if at - cursor > 1e-6:
            out.append(f"R/{(at - cursor) / 4:.8f}b")
        out.append(f"{pitch}/{length / 4:.8f}b@{vel:.4f}")
        cursor = at + length
    assert cursor < END
    out.append(f"R/{(END - cursor) / 4:.8f}b")
    return " ".join(out)


def tow(events):
    """Start the note with the finger. Draw it to the flute with the bow."""

    def stop(chair, cell, pos, pitch, until):
        rows = events[chair]
        base = cell * BLOCK
        (i,) = [
            i for i, (a, p, _, _) in enumerate(rows) if abs(a - base - pos) < 1e-5 and p == pitch
        ]
        a, p, _, v = rows[i]
        if until is None:
            rows.pop(i)
        else:
            rows[i] = (a, p, base + until - a, v)

    # Let the same D run through all three players. The C beside it
    # goes from bow to air as well. Keep the chain tap just as it was.
    stop("post", 4, 58.24, "D4", 68.12)
    stop("wake", 4, 68.12, "D4", 70.03)
    stop("wake", 4, 74.12, "C4", 77.14)
    stop("post", 6, 65.24, "D4", 74.12)
    stop("wake", 6, 74.12, "D4", 77.08)
    stop("wake", 7, 68.12, "Eb4", 70.08)
    stop("wake", 7, 74.12, "C4", 82.24)

    # In the open water, let one hand at a time lift off the D.
    stop("post", 8, 10.24, "D4", 13.14)
    stop("sweep", 8, 29.59, "D4", 34.24)
    stop("post", 8, 34.24, "D4", 36.96)

    # The flute gets the whole of the long D. No fresh pluck in
    # the middle of it. Leave the soft brush and the F above.
    stop("wake", 9, 27.29, "D4", 31.14)
    stop("post", 9, 34.24, "D4", None)
    stop("kite", 9, 31.14, "D4", 42.95)

    # On the way back the finger takes over from the flute,
    # then the bow reaches it first.
    stop("post", 10, 58.24, "C4", 69.95)
    stop("kite", 13, 0.4, "C4", 10.24)
    stop("wake", 14, 50.12, "C4", 58.24)

    # Echo the last part of just two strokes. Keep the bass in
    # front, let the second tail carry to the first D of the solo.
    for cell, pitch, split, off in ((13, "Bb3", 86.27, 93.68), (14, "C4", 86.27, 96.34)):
        stop("post", cell, 82.24, pitch, split)
        events["wake"].append((BLOCK * cell + split, pitch, off - split, 0.47))


def crossing(events):
    """At the lock the brush starts the note, on the far bank it finishes it."""

    def place(k, cell, pos, pitch, start, end):
        base = cell * BLOCK
        row = events[k]
        (i,) = [
            i for i, (a, p, _, _) in enumerate(row) if abs(a - base - pos) < 1e-6 and p == pitch
        ]
        row[i] = (base + start, pitch, end - start, row[i][3])

    # Make a place for the brushed D. It already runs down the post
    # to the bow. Let that D go as the brush steps down to C. Catch
    # the C and then the G with the same bow, no gap at either turn.
    place("wake", 8, 26.96, "F4", 26.96, 29.59)
    place("wake", 8, 36.96, "D4", 36.96, 41.59)
    place("wake", 8, 48.96, "C4", 47.05, 51.59)
    place("wake", 8, 58.96, "G4", 57.05, 66.08)
    # The flute comes back down from F. Give its last D one more beat.
    place("kite", 8, 77.14, "D4", 77.14, 93.34)

    # Take the sound back the other way. Give the breath a soft
    # brushed end, first on D, then on C. Get the pawl out of the
    # middle of the long D; use it to start the stroke instead.
    place("pawl", 9, 28.25, "D4", 26.25, 27.29)
    place("kite", 9, 31.14, "D4", 31.14, 36.37)
    place("sweep", 9, 36.37, "D4", 36.37, 42.95)
    place("kite", 9, 76.95, "C4", 76.95, 84.78)

    # Just once, when the flute comes out on its own, let the
    # brushed D run on to the post, the way it did at the lock.
    place("kite", 15, 0.34, "D4", 0.34, 5.97)
    place("sweep", 15, 5.97, "D4", 5.97, 10.24)


def sooner(events):
    """A soft end to the D. Next time put the finger on the other side of it."""

    def give(k, cell, old, a, z, pitch="D4"):
        row = events[k]
        base = cell * BLOCK
        (i,) = [
            i for i, (t, p, _, _) in enumerate(row) if abs(t - base - old) < 1e-6 and p == pitch
        ]
        row[i] = (base + a, pitch, z - a, row[i][3])

    # Show the brush once before the break, then let the flute go
    # on a shade longer. The plucked C is already under the second D.
    give("kite", 5, 76.95, 76.95, 79.81)
    give("sweep", 5, 79.81, 79.81, 82.24)
    give("post", 5, 82.24, 82.24, 86.27, "C4")
    give("kite", 7, 77.03, 77.03, 84.86)

    # The little figure from the break, returned inside a single D.
    # First post, brush, post. Then post, bow, post. Keep the plucks
    # on the same beats. The returning breath covers the exchange.
    # Far is wet only. Write its notes six steps before the return.
    give("far", 11, 71.03, 71.03, 76.24)
    give("post", 11, 76.25, 76.25, 79.89)
    give("sweep", 11, 79.89, 79.89, 82.24)
    give("far", 12, 71.14, 71.14, 76.24)
    give("wake", 12, 75.29, 79.57, 82.24)
    give("wake", 13, 50.12, 50.12, 66.03)
    give("far", 13, 70.95, 70.95, 78.78, "G4")

    # Catch the D the moment the little drum has finished speaking.
    # Give it back to the air on F.
    give("sweep", 15, 5.97, 5.97, 7.26)
    give("post", 15, 10.24, 7.26, 13.03)


def slack(events):
    """One long G, two short notes, one long C. Lower the ends over the water."""
    # The first time, let the flute sing the whole note. The second,
    # let the string below catch it just as the flute stops blowing.
    # On the way home, let the bow take the weight in between.
    for pitch, air, bow, string in (
        ("G4", 52.95, 54.82, 55.65),
        ("C4", 77.14, 78.76, 79.84),
    ):
        for turn, until in ((4, string), (16, bow)):
            row = events["kite"]
            (i,) = [
                i
                for i, (t, n, _, _) in enumerate(row)
                if abs(t - turn * BLOCK - air) < 1e-6 and n == pitch
            ]
            t, n, _, v = row[i]
            row[i] = (t, n, until - air, v)
        # A trace of the previous bowed C. Stay with the low string until the foot comes down.
        foot = 58.07 if pitch == "G4" else 82.07
        events["wake"].append((16 * BLOCK + bow, pitch, foot - bow, 0.47))


def loose_end(events):
    """The last D and C of the falling line, an octave above the low string."""
    row = events["wake"]
    edge = 15 * BLOCK
    # The first time the bow had the whole of F E flat D C. Now
    # there are only two notes left. Reach up from below instead.
    d, c = 78.76, 81.99
    for i, (t, p, _, v) in enumerate(row):
        if p == "D4" and abs(t - edge - 82.01) < 1e-6:
            row[i] = (edge + d, p, c - d, v)
        if p == "C4" and abs(t - edge - 88.01) < 1e-6:
            row[i] = (edge + c, p, 90.16 - c, v)

    # Give the tail to the same brush that caught D on the way in.
    # Come in with the sleeve, keeping the rest before the flute.
    events["sweep"].append((edge + 90.16, "C4", 4.47, 0.46))


# Two short strokes on one string, then let the wood ring. The second
# string can stay against the low C or move in contrary motion above it.
POINTS = (
    (0, 132),
    (48, 132),
    (120, 168),
    (168, 168),
    (192, 108),
    (240, 108),
    (288, 156),
    (312, 174),
    (360, 174),
    (384, 144),
    (432, 144),
    (468, 156),
)
TEMPO = [
    {"at": b, "bpm": v, "ramp": bool(i and POINTS[i - 1][1] != v)}
    for i, (b, v) in enumerate(POINTS)
]
ACROSS = True


def skiff():
    # Bristle at the change of direction, then the two close strings.
    keel = patch(
        [
            {"name": "hair", "wave": "triangle", "ratio": 1.002, "audible": False},
            {
                "wave": "sine",
                "level": "-4dB",
                "pm": [
                    {
                        "from": "hair",
                        "depth": {"value": 0.24, "mod": [{"src": "env.grab", "amount": 1.15}]},
                    }
                ],
            },
            {"wave": "saw", "level": "-16dB", "cents": -4.3},
            {"wave": "triangle", "ratio": 2.007, "level": "-13dB"},
            {
                "type": "noise",
                "color": "pink",
                "level": {"value": "-57dB", "mod": [{"src": "env.grab", "amount": 34}]},
            },
        ],
        "16ms",
        "118ms",
        0.45,
        "86ms",
        ["hp cutoff=96", "peak cutoff=627 gain=2dB q=1.2", "lp cutoff=2850"],
    )
    keel["synth"]["env"] = {"grab": {"a": "7ms", "d": "79ms", "s": 0.08, "r": "74ms"}}
    keel["synth"]["pitch"] = {"value": 0, "mod": [{"src": "env.grab", "amount": -0.19}]}
    # Knock on the curve of the boat, with a short higher slap at the rim.
    hull = patch(
        [
            {"wave": "sine", "level": "-4dB"},
            {"wave": "sine", "ratio": 1.62, "level": "-11dB"},
            {"wave": "triangle", "ratio": 3.08, "level": "-18dB"},
            {
                "type": "noise",
                "color": "pink",
                "level": {"value": "-39dB", "mod": [{"src": "env.rim", "amount": 28}]},
            },
        ],
        "3ms",
        "81ms",
        0.025,
        "61ms",
        ["hp cutoff=111", "lp cutoff=3850"],
    )
    hull["synth"]["env"] = {"rim": {"a": "1ms", "d": "24ms", "s": 0, "r": "12ms"}}
    hull["synth"]["pitch"] = {"value": 0, "mod": [{"src": "env.rim", "amount": 4.3}]}
    return {
        "keel": (keel, -13.2, -0.095, ["tape drive=.16 warmth=.67"], {"air": "-15dB"}),
        "hull": (hull, -15.1, 0.14, ["tape drive=.13 warmth=.57"], {"air": "-19dB"}),
    }


# Root, stopped fifth, and the upper string for the return stroke.
STRINGS = {
    "g": ("G2", "D3", "F3"),
    "c": ("C3", "G3", "Eb3"),
    "f": ("F2", "C3", "A3"),
    "b": ("Bb2", "F3", "D3"),
    "e": ("Eb3", "Bb3", "G3"),
    "a": ("Ab2", "Eb3", "C4"),
    "m": ("F2", "C3", "Ab3"),
    "s": ("G2", "D3", "C4"),
    "v": ("G2", "D3", "B3"),
}


def running_bow(events):
    # Make a new sixteen bars in the middle of the second climb. The
    # unbroken pull is now the tune. Introduce the high fall in long
    # notes here before the existing close tie from the bow to the flute.
    for key, row in events.items():
        assert all(not t < 12 * BLOCK < t + d for t, _, d, _ in row)
        events[key] = [(t + (2 * BLOCK if t >= 12 * BLOCK else 0), p, d, v) for t, p, d, v in row]

    def add(lane, t, p, d, v):
        events[lane].append((t, p, d, v))

    routes = ROUTE[:12] + ("bbgg", "ccff", ROUTE[12], "aaee", "mmaa", "sssv") + ROUTE[16:]
    assert len(routes) == 20
    for i, (p, low) in enumerate(
        zip(("F4", "Eb4", "D4", "C4"), ("Bb2", "G2", "C3", "F2"), strict=True)
    ):
        t = 12 * BLOCK + i * 48
        add("wake", t + 0.28, p, 38.47 if i != 2 else 30.22, 0.67 if i < 2 else 0.78)
        add("rope", t + 36.18, low, 10.46, 0.74)
        for j in (0, 24):
            bass, fifth, _ = BANK[routes[12 + i // 2][(i % 2) * 2 + j // 24]]
            add("foot", t + j + 0.25, bass, 7.53, 0.82)
            add("foot", t + j + 10.29, fifth, 2.99, 0.51)
            if not j:
                add("foot", t + j + 16.33, bass, 5.3, 0.64)
        if i >= 2:
            add("kite", t + 30.43, "G4" if i == 2 else "F4", 5.29, 0.6)
            add("kite", t + 36.17, "F4" if i == 2 else "D4", 6.16, 0.63)
        add("post", t + 42.46, p, 3.16, 0.51)
    # Where the new stroke replaces the old reed, keep the stone notes
    # that originally came from the two skips. No duplicate chain on a hit.
    fast = set(range(32, 56)) | set(range(88, 120))
    moving = set(range(16, 60)) | set(range(80, 136))
    for lane in ("chain", "sleeve", "leather", "reed"):
        events[lane] = [
            row
            for row in events[lane]
            if int(row[0] // BAR) not in (fast if lane == "reed" else moving)
        ]
    stones = [r[0] for r in events["stone"]]
    for bar in sorted(moving):
        t = bar * BAR
        phase = bar % 8
        quick = bar in fast
        turn = bar in (55, 59, 95, 103, 111, 119, 135)
        root, fifth, other = STRINGS[routes[bar // 8][bar % 8 // 2]]
        # Lead each pair on the same note. On the second pull let the
        # other string take the weight, or recoil to the first string.
        if quick or phase in (0, 2, 4, 6):
            add(
                "keel",
                t + 0.21,
                root if phase % 2 == 0 else fifth,
                3.44 if quick else 4.62,
                0.79 if not phase % 2 else 0.57,
            )
            if quick and not turn:
                add("keel", t + 4.26, fifth if not phase % 2 else root, 1.48, 0.51)
            if not turn:
                p = (
                    (other if phase % 2 == 0 else fifth)
                    if ACROSS
                    else (root if phase % 2 == 0 else other)
                )
                add("keel", t + 6.15, p, 2.39 if quick else 3.69, 0.74 if ACROSS else 0.77)
                if quick and phase not in (3, 7):
                    add("keel", t + 9.97, root if ACROSS else fifth, 1.42, 0.59)
        # The double break crosses the dotted pulse: two quiet drum
        # answers in place of one, not two added on top of the old one.
        if not turn or bar != 95:
            add("leather", t + 0.04, "k", 1.49, 0.77 if phase % 2 == 0 else 0.62)
        if quick:
            if phase not in (2, 5, 7):
                add("leather", t + 6.03, "k", 1.39, 0.53)
            elif phase == 5:
                add("leather", t + 7.14, "k", 1.1, 0.49)
            for a in (3.14, 9.19):
                if turn and a > 6:
                    continue
                add(
                    "sleeve",
                    t + a,
                    "s" if (a > 6) == bool(phase % 2) else "g",
                    0.91,
                    0.62 if a > 6 else 0.5,
                )
            if phase in (2, 5, 7):
                add("hull", t + 5.94, "D3", 1.56, 0.61)
            if phase in (1, 3, 6) and not turn:
                add("hull", t + 11.02, "A3", 0.74, 0.46)
        else:
            add("sleeve", t + 6.12, "s" if phase % 2 else "g", 1.07, 0.55)
            if phase in (1, 3, 5):
                add("hull", t + 9.93, "D3", 1.53, 0.56)
        for j in (2, 8) if quick else (4, 10):
            if turn or any(abs(s - t - j) < 0.95 for s in stones):
                continue
            add("chain", t + j + 0.09, "h", 0.76, 0.38 if j < 6 else 0.5)
    # Leave the bend's D-C handoff bare and take chain away where
    # sleeve plays. The tilt is still there after the drums disappear.
    sleeve = [r[0] for r in events["sleeve"]]
    events["chain"] = [r for r in events["chain"] if all(abs(r[0] - s) > 0.54 for s in sleeve)]
    for j, p in enumerate(("Eb3", "Bb2", "Eb3", "G3", "Bb2", "F3", "Bb2")):
        add("keel", END - 48 + j * 6, p, 3.6 if j % 2 == 0 else 1.52, 0.58 if not j % 2 else 0.42)
    events["foot"] = [r for r in events["foot"] if r[0] < END - 8]
    add("foot", END - 6, "Bb1", 3.74, 0.57)


# Both hands on the same oar. The kit still counts two dotted beats;
# three times in eight bars the bow answers with three even strokes.
WEIGHT_AT_ROOT = False


def scull(events):
    runs = (32, 40, 48, 88, 96, 104, 112)
    for base in runs:
        for phase in range(7):
            t = (base + phase) * BAR

            def lift(lane, pos, t=t):
                (note,) = [row for row in events[lane] if abs(row[0] - t - pos) < 1e-6]
                events[lane].remove(note)
                return note

            at, drum, length, _ = lift("sleeve", 9.19)
            if phase % 2 == 0:
                # Push off, draw back, gather, let go. The next bar answers.
                events["sleeve"].append((at, drum, length, (0.62, 0.49, 0.58, 0.43)[phase // 2]))
                continue

            # Cross the two beats. The middle stroke returns to the open
            # string. The last one finds the stopped note just above it.
            middle, root, _, _ = lift("keel", 4.26)
            lift("keel", 6.15)
            if phase != 3:
                lift("keel", 9.97)
            high = {"G2": "F3", "C3": "Eb3", "Bb2": "D3", "F2": "A3", "Eb3": "G3"}[root]
            # In the two long reaches let the lower hand shadow the fall
            # of the bow an octave away, unbroken through the E flat.
            if base in (96, 104):
                high = ("F3", "Eb3", "D3", "C3")[(base + phase - 96) // 4]
            middle_len, last_len = (3.31, 1.43) if WEIGHT_AT_ROOT else (1.43, 3.31)
            events["keel"].extend(
                [
                    (middle, root, middle_len, 0.76 if WEIGHT_AT_ROOT else 0.53),
                    (t + 8.22, high, last_len, 0.53 if WEIGHT_AT_ROOT else 0.76),
                ]
            )
            # Lift the metal hat off the bow. Brush once on the way back,
            # leave the middle answer to the wood, then skim the rim late.
            lift("chain", 8.09)
            if phase == 1:
                events["sleeve"].append((t + 7.08, "g", 0.68, 0.41))
            elif phase == 5:
                events["sleeve"].append((t + 10.86, "g", 0.75, 0.45))


# The catch. Let the low string sing the reply instead of doubling
# the bass. On alternate turns the hollow wood gets the last word.
DRAW_BACK = True


def change_bow(events):
    # Four pulls of four bars: F, E flat, D, C. The high, slow hand
    # holds its line. The low one finds the next note a little sooner.
    for i, (root, fifth, tune, below, above) in enumerate(
        [
            ("Bb2", "F3", "F3", "Eb3", "G3"),
            ("G2", "D3", "Eb3", "D3", "F3"),
            ("C3", "G3", "D3", "C3", "Eb3"),
            ("F2", "C3", "C3", "C3", "D3"),
        ]
    ):
        off = (288 + 12 * i) * 4

        def play(k, pos, p, d, v, off=off):
            events[k].append((off + pos, p, d, v))

        def lift(k, pos, off=off):
            (row,) = [r for r in events[k] if abs(r[0] - off - pos) < 1e-6]
            events[k].remove(row)
            return row

        # Do not strike a bass note three times on the same downbeat.
        # Let the second bar's three strokes rise into a pair of quick
        # changes of bow, and let that pair grow into a bar of six.
        for lane in ("keel", "hull", "chain", "sleeve"):
            events[lane][:] = [r for r in events[lane] if not off <= r[0] < off + 48]
        play("keel", 2.18, fifth, 1.56, 0.52)
        play("keel", 4.23, tune, 1.38, 0.66)
        play("keel", 6.19, above, 3.17, 0.69)
        play("keel", 10.17, tune, 1.52, 0.58)
        play("keel", 12.21, fifth, 3.21, 0.54)
        play("keel", 16.26, root, 1.38, 0.50)
        play("keel", 20.22, tune, 1.44, 0.78)
        play("keel", 22.29, above, 1.34, 0.49)
        # The same two beats, twice the hand speed. Weigh the first
        # and fourth, then transfer the accent to the other hand.
        for j, (p, v) in enumerate(
            zip(
                (tune, fifth, root, below, tune, above),
                (0.78, 0.45, 0.56, 0.71, 0.48, 0.59),
                strict=True,
            )
        ):
            play(
                "keel",
                24 + 2 * j + (0.24, 0.33, 0.18, 0.26, 0.15, 0.28)[j],
                p,
                1.61 if j in (0, 3) else 1.06,
                v,
            )
        play("keel", 36.21, tune if i % 2 else fifth, 2.93, 0.61)
        play("keel", 40.26, root, 1.29, 0.45)
        if i % 2 == 0:
            play("keel", 44.22, tune, 3.31, 0.76)
        else:
            # The hollow knock falls between the high answer and
            # the next downbeat. D points into Wake, C into Kite.
            play("hull", 45.25 if i == 1 else 45.08, below, 1.52, 0.69 if i == 1 else 0.59)

        # The brush keeps two when the bow plays three. Leave metal
        # off the six fast strokes; just the soft edge of a hand there.
        for at, v in [(2.03, 0.36), (8.13, 0.47), (14.11, 0.38), (18.22, 0.31)]:
            play("chain", at, "h", 0.72, v)
        for at, drum, v in [
            (3.16, "s", 0.49),
            (9.08, "g", 0.43),
            (15.19, "g", 0.42),
            (19.10, "g", 0.49),
            (27.12, "s", 0.54),
            (33.18, "g", 0.39),
        ]:
            play("sleeve", at, drum, 0.75, v)
        if not i % 2:
            play("chain", 38.14, "h", 0.64, 0.35)
        play("hull", 11.12, below, 0.71, 0.44)
        play("hull", 17.63 if not i % 2 else 17.82, tune, 1.06, 0.53)
        # Compare catching the downbeat with hanging back just until
        # the bow changes direction. The landing on the fifth stays put.
        _, bass, _, _ = lift("foot", 24.25)
        shift = 1.36 if DRAW_BACK else 0
        play("foot", 24.25 + shift, bass, 6.93 - shift, 0.73)
        _, fifth_bass, _, _ = lift("foot", 34.29)
        play("foot", 34.29, fifth_bass, 2.21, 0.47)

    # By the first bridge let the pitched stone come through
    # before the low D instead of making one hard edge at twelve seconds.
    (foot,) = [r for r in events["foot"] if abs(r[0] - 106.07) < 1e-6]
    events["foot"].remove(foot)
    events["foot"].append((106.85, foot[1], 2.19, 0.45))


def compose():
    events = defaultdict(list)
    for i, (head, route) in enumerate(zip(HEADS, ROUTE, strict=True)):
        offset = BLOCK * i

        taps = []

        def put(name, t, pitch, d, v, offset=offset, taps=taps):
            if name == "stone":
                taps.append(t)
            if name in ("reed", "chain", "sleeve"):
                # The ghost just before the first stone gives up its
                # stroke. Keep the hat on the beat, not on the offcut.
                space = {"reed": 2.15, "chain": 0.46, "sleeve": 1.08}[name]
                if any(abs(t - tap) < space for tap in taps):
                    return
            events[name].append((offset + t, pitch, d, v))

        # Keep all of the timing inflections, including extra turns
        # outside the ten positions. The low rope never moves.
        def flute(t, pitch, d, v, q, put=put, i=i):
            # Let the two A peaks cross back. Other notes and the
            # space already left for them on the drum kit stay put.
            if q in FAR.get(i, ()) and not (i in (5, 6) and q == 3):
                put("far", t - 6, pitch, d, v)
            else:
                put("kite", t, pitch, d, v)

        high = i in (5, 6, 10, 11, 12)
        bend = 13 <= i <= 15
        if bend:
            # Fall away from A natural. Take the ribbon through A flat and
            # let the suspended fourth fall to B before the last clear C.
            route = ("aaee", "mmaa", "sssv")[i - 13]
            head = (
                ("C4", "Eb4", "G4", "Bb4", "Ab4", "G4", "F4", "D4", "Eb4", "G4"),
                ("C4", "F4", "Ab4", "G4", "Eb4", "C4", "Bb4", "Ab4", "G4", "Eb4"),
                ("D4", "F4", "G4", "C5", "Bb4", "G4", "F4", "D4", "C4", "D4"),
            )[i - 13]
        floating = i in (0, 8, 9, 17)
        last = i == 17
        # First the end of C, then the D, F and G that lead to it.
        # Keep the two short skips in the top part. At the bend the
        # lower part can play the whole descent by itself.
        take = {
            1: (9,),
            2: (8, 9),
            3: (7, 8, 9),
            4: (6, 7, 8, 9),
            5: (3, 4),
            6: (3, 4, 6),
            7: (3, 4, 5, 6),
            9: (0, 3),
            10: (3, 4, 5),
            11: (0, 3, 6),
            12: (3, 6, 9),
            13: (3, 4, 5, 6),
            14: (3, 4, 6, 7, 8, 9),
            15: (3, 6, 7, 8, 9),
            16: (6, 9),
        }.get(i, ())
        # The same two little skips always mark the ascent and the way home.
        for q, (t, n, d, level) in enumerate(
            zip(
                TIME,
                head,
                SPAN,
                (0.74, 0.55, 0.67, 0.82, 0.68, 0.59, 0.78, 0.53, 0.65, 0.75),
                strict=True,
            )
        ):
            if bend:
                if (q == 2 and i == 13) or (i == 15 and q in (4, 5)):
                    continue
                if q == 3 and i == 15:
                    d = 16.9
                    level = 0.55
                if q == 6 and i == 14:
                    level = 0.63
            if i == 8 and q in (3, 4, 5, 6):
                continue
            if last and q > 7:
                continue
            if i in (2, 6, 14) and q == 5:
                continue
            if i == 9 and q in (1, 2):
                continue
            if i in (3, 7, 11, 15) and q == 4:
                d = 5.38
            if i in (5, 12) and q == 6:
                d = 7.06
            if high and q == 9:
                d = 7.23
            sw = (0.03, 0.14, -0.05, 0.08)[(i + q) % 4]
            if q in SKIPS.get(i, ()):
                first = q in (1, 7)
                # Let the low G throw the F away. Keep D Eb firm.
                if i == 12 and q in (7, 8):
                    weight = 0.75 if first else 0.57
                else:
                    weight = 0.57 if first else 0.75
                if i in (1, 9, 14, 16):
                    weight *= 0.81
                put("stone", t + sw - 6, n[:-1] + "3", 1.36 if first else 2.19, weight)
            if i == 15 and q >= 6:
                # Pull the line up to the ninth of the suspended chord.
                # Let the leading note go and keep C under the new C.
                if q == 6:
                    for onset, degree, span, weight in (
                        (52.18, "F3", 5.23, 0.78),
                        (58.12, "A3", 3.54, 0.86),
                        (62.09, "G3", 7.01, 0.79),
                        (70.14, "F3", 3.64, 0.68),
                        (75.2, "D3", 6.79, 0.83),
                        (83.21, "C3", 14.07, 0.69),
                    ):
                        put("rope", onset, degree, span, weight)
                continue
            if q in take:
                # The rope arrives 120 ms ahead of the opening in the
                # top voice. A short note can pass between them entirely.
                split = min(3.76, 0.5 * d) if d > 5 and not (bend and q >= 6) else 0
                lower = n[:-1] + str(int(n[-1]) - 1)
                put(
                    "rope",
                    t + sw + split - 1.06,
                    lower,
                    d - split + 1.06,
                    level * (0.91 if floating else 1.2 if i in (14, 15) else 1.09),
                )
                if not split:
                    continue
                d = split
            if i == 8 and q == 0:
                d = 6.4
            flute(
                t + sw,
                n,
                d,
                level
                * (
                    0.59
                    if i == q == 0
                    else 0.73
                    if i == 8 or (i == 0 and q < 3)
                    else 0.85
                    if floating
                    else 1
                    if high
                    else 0.94
                ),
                q,
            )
            # Lift the brush back off the drum with the flute. Its drawn
            # tone first appears at the back of a breath, then works
            # backwards until it can keep the arch going without a flute.
            lift = ((6, 9), (0, 4, 9), (3, 6), (0, 3, 9))[i % 4]
            if not last and d >= 5 and i and q in lift and i != 8 and (i >= 3 or q >= 6):
                put("sweep", t + sw + d - 4.37, n, 5.24, 0.79 if q in (3, 6, 9) else 0.56)
        if i == 15:
            # At the bend keep the low line moving when the high C
            # breaks off. The first ascent on D, F, G becomes the way
            # down through B flat and G to F a full octave below.
            put("rope", 39.26, "Bb3", 3.38, 0.69)
            put("rope", 44.31, "G3", 6.42, 0.74)
        if i == 8:
            for q in (3, 4, 5, 6):
                put("sweep", TIME[q] - 1.41, head[q], 5.46, (0.56, 0.45, 0.46, 0.64)[q - 3])
        if i in (3, 7, 11):
            flute(37.51, head[3], 3.89, 0.49, 3)
        if high:
            flute(86.27, head[8], 2.35, 0.5, 8)
            flute(89.4, head[7], 4.28, 0.56, 7)
        if last:
            put("kite", 71.14, "D4", 4.9, 0.55)
            put("kite", 78.16, "C4", 7.16, 0.5)
        for half, k in enumerate(route):
            bass, fifth, tones = BANK[k]
            t = 24 * half
            if i or half:
                if half == 0 or k != route[half - 1]:
                    run = next((h for h in range(half + 1, 4) if route[h] != k), 4) - half
                    put(
                        "bank",
                        t + 0.41,
                        # Leave the ninth out under the short bowed E flat.
                        # At the bend make the opposite space for D.
                        {
                            (2, 0): "Eb3,Bb3",
                            (4, 0): "Bb3,F4",
                            (5, 0): "Eb3,Bb3",
                            (14, 0): "Ab3,C4",
                        }.get((i, half), tones),
                        run * 24 - (24.1 if i == 15 and not half else 11.5 if last else 4.6),
                        0.35 if i in (8, 14, 15) else 0.46 if floating or len(take) >= 3 else 0.68,
                    )
                elif (i, half) == (0, 1):
                    put("bank", t + 0.41, tones, 18, 0.55)
            if not (i == 0 and half == 0):
                put("foot", t + 0.51, bass, 14.5 if floating else 6.25, 0.73 if floating else 0.84)
                if not floating and not (i in (14, 15) and half in (1, 3)):
                    put("foot", t + 10.07, fifth, 2.97, 0.49)
                    if not (take and half in (1, 2)):
                        put("foot", t + 16.34, bass, 5.55, 0.63)
            # The chord is woven in two-note shuttles, each handed to the delay.
            warp = tones.split(",")
            if 9 <= i <= 12 and half in (1, 3):
                # Turn the falling F and D of the arch upwards. The
                # answer climbs to C, stays there, then falls back to G.
                note0, note1 = (
                    ("D4", "F4"),
                    ("F4", "G4"),
                    ("G4", "Bb4"),
                    ("Bb4", "C5"),
                    ("G4", "C5"),
                    ("F4", "Bb4"),
                    ("Eb4", "G4"),
                    ("D4", "G4"),
                )[(i - 9) * 2 + half // 2]
                put("reed", t + 3.29, note0, 4.93, 0.62 if half == 1 else 0.54)
                put("reed", t + 11.21, note1, 7.98, 0.81 if i in (10, 11) else 0.7)
            elif i == 8 and half in (1, 2):
                # Play the residue of each missing note on the opposite bank.
                for q in (3, 4) if half == 1 else (5, 6):
                    put("reed", TIME[q] + 5.96, head[q], 3.58, 0.58 if q in (3, 6) else 0.44)
            elif i == 15 and half >= 2:
                pass  # leave the pulse under the last low turn but stop the shuttle
            elif (i == 15 and half == 1) or (i == 14 and half == 3):
                # Only the top of the answering arc survives. Keep
                # the channel clear until the last long note is held.
                put("reed", t + 17.61, warp[2], 5.73, 0.62)
            elif bend and half in (1, 3):
                # What was the shuttle now answers in the space she leaves.
                for slot, tone, dur, v in (
                    (0.4, 0, 4.1, 0.71),
                    (6.28, 1, 1.84, 0.57),
                    (9.39, 2, 4.5, 0.83),
                    (16.14, 1, 6.8, 0.62),
                ):
                    put("reed", t + slot, warp[tone], dur, v)
            elif i not in (0, 17):
                for l, u in enumerate((2, 8, 14, 20)):
                    if len(take) >= 3 and l == 1:
                        continue
                    if floating and l % 2 == 0:
                        continue
                    if len(FAR.get(i, ())) >= 4 and half in (0, 2) and l in (1, 2):
                        continue
                    if not high and l == 2:
                        continue
                    pick = (0, 1, 2, 1)[(l + half % 2) % 4]
                    put("reed", t + u + 0.12, warp[pick], 1.85, (0.52, 0.64, 0.41, 0.56)[l])
            beating = not (
                floating
                or (i == 1 and half < 2)
                or (i == 7 and half == 3)
                or (i == 16 and half >= 2)
            )
            if beating:
                for a in (0, 10, 12):
                    if a == 10 and not high:
                        continue
                    put(
                        "leather",
                        t + a + 0.03,
                        "k",
                        1.44,
                        0.8 if not a else 0.42 if a == 10 else 0.68,
                    )
                for a in (6, 18):
                    put(
                        "sleeve",
                        t + a + 0.16,
                        "g" if a == 6 or i == 1 else "s",
                        1.1,
                        0.55 if a == 6 else 0.47,
                    )
                if high and half % 2:
                    put("sleeve", t + 22.23, "g", 0.7, 0.39)
            if i not in (0, 8, 17):
                for h in range(0, 24, 2):
                    if h % 6 == 2 and (not high or half % 2 == 0 or len(FAR.get(i, ())) >= 4):
                        continue
                    if not beating and h % 6 != 4:
                        continue
                    put(
                        "chain",
                        t + h + 0.04 + (h % 6) * 0.028,
                        "h" if h % 6 else "hp",
                        0.84,
                        (0.56, 0.28, 0.74)[h % 6 // 2]
                        * (0.77 if half == 1 else 0.92 if half == 2 else 1),
                    )
        if last:
            put("foot", 88.1, "Bb1", 3.65, 0.45)
    draw(events)
    moor(events)
    catch(events)
    tow(events)
    crossing(events)
    sooner(events)
    slack(events)
    loose_end(events)
    running_bow(events)
    scull(events)
    change_bow(events)
    tracks = []
    for key, (patch_id, gain, pan, fx, sends) in (voices() | skiff()).items():
        tracks.append(
            {
                "name": key,
                "patch": patch_id,
                "score": score(events[key]),
                "fx": fx,
                "pan": pan,
                "gain": f"{gain}dB",
                "sends": sends,
            }
        )
    return {
        "meta": {
            "title": "Towpath",
            "artist": "chirpers",
            "album": "Swifts at the Lights",
            "year": 2026,
            "track": 5,
        },
        "about": "Two beats, three strokes. Break the string figure into six, then leave the last answer to the wood.",
        "tempo": TEMPO,
        "meter": "6/8",
        "tail": "0s",
        "event_stable": True,
        "ceiling": "-1.5dB",
        "tracks": tracks,
        "buses": {
            "print": {
                "fx": [
                    "delay time=3/8 mix=1 feedback=.24 ping_pong=true tone=3580",
                    "tremolo rate=4.4hz depth=.92",
                    "hp cutoff=311",
                    "lp cutoff=4300",
                ],
                "sends": {"air": "-7dB"},
            },
            "air": {
                "fx": [
                    "hp cutoff=248",
                    "reverb kind=hall decay=3.36s mix=1 predelay=26ms",
                    "lp cutoff=5100",
                ]
            },
        },
        "master": {
            "auto": {
                "fade": {
                    "points": [["0b", 0], [f"{END / 4 - 1.24}b", 0], [f"{END / 4 - 0.04}b", 1]]
                }
            },
            "fx": [
                "hp cutoff=33",
                "glue threshold=-18dB ratio=1.55 attack=23ms release=144ms mix=.56",
                "gain gain=6.15dB",
                {
                    "type": "gain",
                    "gain": {"value": "0dB", "mod": [{"src": "auto.fade", "amount": -108}]},
                },
            ],
        },
    }


if __name__ == "__main__":
    print(json.dumps(compose(), indent=2))
