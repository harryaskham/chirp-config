"""Under the Flyover. Headroom. Three quick steps and a long look down."""

import json
from collections import defaultdict

BPM = 136
BAR = 16
SPAN = BAR * 4
FORM = [
    ("arch", 12),
    ("walk", 16),
    ("lengthen", 20),
    ("cross", 16),
    ("open", 20),
    ("near", 20),
    ("west", 12),
]
END = sum(n for _, n in FORM) * BAR
# Each line occupies four bars; let the lower notes go in the other direction.
WHEN = (0, 11, 14, 22, 32, 43, 50)
DUR = (9.43, 2.14, 6.01, 6.27, 9.34, 4.43, 10.72)
FAN = (
    ("Ab4", "Bb4", "C5", "G4", "Ab4", "Bb4", "Eb4"),
    ("Ab3", "G3", "F3", "Bb3", "C4", "G3", "Ab3"),
)
EAST = (
    ("Ab4", "Bb4", "C5", "Eb5", "C5", "Bb4", "G4"),
    ("F3", "Eb3", "Ab3", "G3", "F3", "G3", "Bb3"),
)
CLOSE = (
    ("Ab4", "G4", "F4", "Eb4", "F4", "G4", "Ab4"),
    ("Ab3", "C4", "Db4", "C4", "Db4", "Bb3", "Ab3"),
)
SUN = (
    ("C5", "Bb4", "Ab4", "Bb4", "Eb5", "Db5", "C5"),
    ("Ab3", "Bb3", "C4", "G3", "F3", "Ab3", "Ab3"),
)
MELODY = (
    FAN,
    FAN,
    CLOSE,
    FAN,
    FAN,
    EAST,
    FAN,
    EAST,
    EAST,
    CLOSE,
    FAN,
    CLOSE,
    CLOSE,
    CLOSE,
    EAST,
    FAN,
    EAST,
    SUN,
    SUN,
    EAST,
    SUN,
    FAN,
    CLOSE,
    FAN,
    EAST,
    FAN,
    CLOSE,
    FAN,
    FAN,
)
LAG = (0, 1, 2, 2, 3, 4, 4, 5, 6, 7, 8, 8, 7, 6, 4, 3, 2, 1, 0, 1, 3, 5, 6, 4, 3, 2, 1, 0, 0)
# Long inversion under each little skip. Bass roots are half the speed of the hands.
ROOTS = (
    "Af",
    "Ad",
    "df",
    "Af",
    "Af",
    "fd",
    "Ad",
    "fc",
    "df",
    "db",
    "Af",
    "db",
    "df",
    "db",
    "fc",
    "Af",
    "fd",
    "db",
    "Ac",
    "fd",
    "db",
    "Af",
    "df",
    "Ad",
    "fc",
    "Af",
    "db",
    "Af",
    "Ae",
)
HOLD = {
    "A": ("Ab1", "Eb2"),
    "d": ("Db2", "Ab2"),
    "b": ("Bb1", "F2"),
    "f": ("F2", "C3"),
    "e": ("Eb2", "Bb2"),
    "c": ("C2", "G2"),
}
assert len(ROOTS) == len(MELODY) == len(LAG) == END // SPAN


# High beam keeps its uneven spacing, even on the return trip. The
# five high notes go out in 10, 10, 6, 12 sixteenths. Their reflection
# takes 12, 6, 10, 10, an octave below the high stop's home register.
OUT = (0, 10, 20, 26, 38)
BACK = tuple(OUT[-1] - t for t in reversed(OUT))
BEAM = ("Bb4", "F4", "C5", "Db5", "Ab4")
TURN = ("Bb4", "F4", "Eb5", "Db5", "C5")
WEST = ("Bb4", "F4", "C5", "Bb4", "Ab4")


def under(notes):
    return tuple(p[:-1] + str(int(p[-1]) - 1) for p in reversed(notes))


# A few notes at first. Leave both slow phrases in the middle alone,
# then let the reflection walk right through the final long call.
PASSAGE = {
    3: under(BEAM)[1:2],
    5: under(BEAM)[1:3],
    7: under(BEAM)[:3],
    9: under(BEAM),
    11: under(BEAM)[:3],
    14: under(BEAM),
    16: under(BEAM)[:3],
    18: under(TURN),
    19: under(TURN)[:3],
    20: under(WEST)[:3],
    21: under(WEST)[:2],
    25: under(WEST)[:3],
    26: under(WEST),
    27: ("Ab3", "Bb3", "C4", "G3", "Eb3"),
}


# The two skips at the very front of the organ tune, taking
# twice as long each time. Let the last note turn into the first
# note of the descent when the high hand comes back.
OVERHANG = {
    3: (2, 1),
    4: (2, 2),
    5: (2, 3),
    7: (4, 3),
    9: (8, 3),
    14: (2, 2),
    15: (2, 3),
    17: (8, -3),
    20: (4, -3),
    22: (2, -3),
    23: (2, -2),
    24: (2, -1),
    25: (2, 3),
    27: (4, 1),
}


def hang(cell):
    if cell not in OVERHANG:
        return []
    scale, count = OVERHANG[cell]
    tones = FAN[0][:3]
    gaps = WHEN[:3]
    if count < 0:
        tones = tones[::-1]
        gaps = tuple(gaps[-1] - t for t in reversed(gaps))
    seq = []
    for j in range(abs(count)):
        length = (gaps[j + 1] - gaps[j]) * scale - 0.56 if j + 1 < abs(count) else 5.5 * scale
        if scale == 8 and length > 48:
            length = 49.65
        if cell == 9 and j == 2:
            length = 25.1  # leave the D flat in the bass to breathe
        if cell == 17 and j == 0:
            length = 18.62
        if cell == 25 and j == 0:
            length = 17.4  # let F and G out before the turn to E flat
        if cell == 27:
            # Last note of the opening arch, held over its lower octaves
            # until just before the pickup. Leave F and G to the pluck.
            return [(6.26, FAN[0][-1], 43.5, 0.53)]
        # At the crossing answer the glide's D flat instead of landing together.
        start = 12.26 if cell == 15 else 6.26
        seq.append((start + gaps[j] * scale, tones[j], length, (0.71, 0.57, 0.74)[j]))
    return seq


# The feet play the two skips of the right hand, three octaves
# down on A flat. Revoice it over the other roots before the turn.
# Keep the downbeat, the rhythm between the feet can change.
STEPS = {
    "A": ("Ab1", "Bb1", "C2"),
    "f": ("F2", "G2", "Ab2"),
    "d": ("Db2", "Eb2", "F2"),
    "b": ("Bb1", "C2", "Db2"),
    "c": ("C2", "D2", "Eb2"),
}
# Keys are four-bar arches, then first/second half. Negative
# lengths turn both the notes and the distance between them around.
PEDAL = {
    (3, 0): 1,
    (4, 0): 1,
    (5, 0): 1,
    (6, 0): 1,
    (7, 0): 2,
    (8, 0): 2,
    (8, 1): 2,
    (9, 0): 2,
    (9, 1): 2,
    (10, 0): 2,
    (14, 0): 1,
    (15, 0): 2,
    (16, 1): 2,
    (17, 0): -2,
    (17, 1): -2,
    (19, 0): -2,
    (19, 1): -2,
    (20, 0): -2,
    (20, 1): -1,
    (21, 0): -1,
    (22, 0): -1,
    (25, 0): -1,
    (26, 0): -1,
    (27, 0): 1,
}


def pedal(cell, half, key):
    scale = PEDAL[cell, half]
    notes = STEPS[key]
    times = WHEN[:3]
    lengths = (9.52, 2.1, 11.03) if abs(scale) == 1 else (16.1, 4.25, 2.16)
    if scale < 0:
        notes = notes[::-1]
        times = tuple(times[-1] - t for t in times[::-1])
        lengths = (2.05, 8.55, 13.46) if scale == -1 else (4.26, 16.1, 2.16)
    levels = (0.81, 0.52, 0.67) if scale > 0 else (0.64, 0.53, 0.81)
    if cell == 3:
        lengths = (19.3,)
    if cell == 4:
        lengths = (9.52, 5.78)
    for j, length in enumerate(lengths):
        # Put less weight on the last three steps under the high E flat.
        yield 0.96 + times[j] * abs(scale), notes[j], length, levels[j] * (0.9 if cell == 27 else 1)


def join_steps(steps):
    # The top of one arch becomes the first step down. Hold the common
    # note through the downbeat and let the other foot mark the beat.
    # Sound the F again at one minute. When we come back down
    # through F at two minutes, join it to the following step.
    holds = {34: 0.65, 35: 0.71, 39: 0.71, 41: 0.71}
    joined = []
    for t, pitch, length, weight in steps:
        half = int(t // 32)
        if half in holds and t % 32 < 1:
            a, first, _, _ = joined.pop()
            assert first == pitch and abs(t - a - 4) < 1e-6
            joined.append((a, pitch, t + length - a, holds[half]))
        else:
            joined.append((t, pitch, length, weight))
    assert len(joined) + len(holds) == len(steps)
    return joined


# Lift the pitch out of the dust. The hands go eleven, three;
# the shoes round the skip to the nearest offbeat, twelve, four.
# Spread it across two bars, then once across the whole arch.
# After the crossing read the shapes right to left. Go back to
# plain dust under the long plucked answer in the west.
TREADS = {
    1: ((6,),),
    2: ((2, 14),),
    3: ((2, 14, 22),),  # wait for the plucked D flat to lift
    4: ((2, 14, 18),),
    5: ((34, 46, 50),),
    6: ((2, 21, 27),),
    7: ((2, 26, 34),),
    8: ((6, 21, 27), (50, 54, 58)),
    9: ((2, 30, 38),),
    10: ((2, 50, 62),),
    11: ((26, 50, 62),),
    13: ((21, 27, 58),),
    14: ((14, 18, 42),),
    # Play the reversed three alternately early and late.
    # Don't fill both halves until the pedals turn back.
    15: ((2, 10, 27),),
    16: ((34, 38, 50),),
    17: ((6, 10, 21),),
    18: ((34, 38, 50),),
    19: ((6, 10, 21), (50, 54, 62)),
    20: ((6, 10, 21), (50, 54, 62)),
    21: ((10, 14, 38),),
    22: ((2, 6, 18),),
    25: ((2, 10, 14),),
    26: ((2, 14),),
    27: ((6,),),
}


# Keep A flat against the changing bass, then put the very same
# distance between the notes on D flat. Bend the top to E flat
# under the held C. After the gap alternate the two staircases.
RISERS = {
    "A": ("Ab3", "Bb3", "C4"),
    "B": ("Bb3", "C4", "Eb4"),
    "D": ("Db4", "Eb4", "F4"),
    "E": ("Eb4", "F4", "Ab4"),
}
FLIGHTS = {
    6: "D",
    7: "D",
    8: "BB",
    9: "D",
    10: "D",
    13: "D",
    14: "E",
    15: "A",
    16: "D",
    17: "B",
    18: "D",
    19: "BA",
    20: "AB",
}


def treads(rows):
    # Keep the actual little pushes and pulls of the kit, including
    # the two heel strokes that fall outside the eighth-note grid.
    taps = {}
    for cell, figures in TREADS.items():
        for side, slots in enumerate(figures):
            line = RISERS[FLIGHTS.get(cell, "A" * len(figures))[side]]
            if 13 <= cell < 23:
                line = line[::-1]
            for j, slot in enumerate(slots):
                if cell == 21 and j == 1:
                    # Keel already has the B flat here. Leave it the key.
                    continue
                note = line[j]
                # The heel and toe are not equally heavy. Give the
                # wide steps a little more ring than the short ones.
                reach = 11 <= cell <= 14 or cell in (7, 9, 10)
                span = (2.12, 1.12, 2.51)[j] * (1.55 if reach else 1)
                if cell == 14 and j == 0:
                    span = 2.12  # give the shared A flat back to Roof before F
                strength = 0.62 if cell in (1, 2, 26, 27) else 0.87 if reach else 0.79
                if cell == 11:
                    # Let just the tip of the last C catch the light
                    # before the crossing opens under it.
                    strength = (0.76, 0.65, 0.43)[j]
                    if j == 2:
                        span = 1.38
                if cell == 21 and j == 2:
                    span = 1.8
                if cell in (3, 4, 5, 15, 16, 17, 18, 25):
                    strength *= 0.82
                taps[cell * SPAN + slot] = note, span, strength * (0.73 if j == 1 else 1)
    dust = []
    for t, p, d, v in rows["dust"]:
        if int(t) in taps:
            rows["tread"].append((t, *taps.pop(int(t))))
        else:
            dust.append((t, p, d, v))
    assert not taps, taps
    rows["dust"] = dust
    # In the first two growing figures and the little one on the
    # way back, give the echo's A flat to the shoe. Leave the
    # actual organ keys in place, including their shared attacks.
    for cell in (2, 3, 26):
        first = next(t for t, *_ in rows["tread"] if t // SPAN == cell)
        reply = next(e for e in rows["shadow"] if e[0] // SPAN == cell)
        assert reply[1] == "Ab3" and abs(first - reply[0]) < 0.7
        rows["shadow"].remove(reply)


# Walk the three notes from the wood through its reflection to
# the two warm organ ranks, then all the way back to the wood.
# A dot stays on the shoe. Keep its actual attack in every hand.
LANDINGS = {
    3: ".s.",
    4: ".s.",
    5: ".ss",
    6: "..s",
    7: ".fr",
    8: "..s.sF",
    9: "sss",
    10: "s.r",
    11: "fr.",
    13: "rrr",
    14: "-ss",
    15: ".ss",
    16: "...",
    17: "srr",
    18: "ffs",
    19: "srfsss",
    20: ".fr...",
    21: "..",
    22: "s..",
    25: "..s",
}


def landings(rows):
    taps = rows["tread"]
    rows["tread"] = []
    for i in TREADS:
        keys = sorted(e for e in taps if int(e[0] // SPAN) == i)
        for hand, (a, n, d, v) in zip(LANDINGS.get(i, "." * len(keys)), keys, strict=True):
            if hand == ".":
                rows["tread"].append((a, n, d, v))
                continue
            if hand == "-":
                # Let the upper hand play the A flat alone.
                assert i == 14 and n == "Ab4"
                continue
            chair = {"r": "roof", "s": "shadow", "f": "floor"}[hand.lower()]
            # Play the middle step lighter. Give the long notes on
            # the far side a moment to gather before letting go.
            weight = 0.91 if hand == "s" else 0.75
            if i == 10 and n == "F4":
                # Just touch F. Release it before A flat comes home.
                # The wood catches the very instant the finger lifts.
                rows["tread"].append((a + 0.68, n, d - 0.68, 0.68))
                d = 0.68
                weight = 0.65 / v
            if i == 13:
                weight = 0.65
            if hand == "F":
                weight = 0.58
            rows[chair].append((a, n, d, v * weight))


# First touch the same C every time it comes round. Unfold
# the five beats D flat, F, B flat, C, E flat across two lines.
# The numbers count bars from the beginning of a four-bar line.
DOORS = {9: (1,), 11: (1,), 14: (0, 1, 2), 16: (0, 1), 18: (1, 2, 3), 19: (0, 1), 20: (0, 1)}


def doors(rows):
    # Exchange a brushed backbeat for a change of registration
    # in the key sounding across it. On some bars the player's
    # hands are just ahead of the drum. Keep the original touch.
    for cell, bars in DOORS.items():
        for bar in bars:
            beat = cell * SPAN + bar * BAR + 8
            (brush,) = [e for e in rows["coat"] if beat < e[0] < beat + 1 and e[1] == "Db3"]
            rows["coat"].remove(brush)
            at = brush[0]
            (original,) = [e for e in rows["keel"] if e[0] <= at + 0.1 and at < e[0] + e[2]]
            rows["keel"].remove(original)
            a, n, d, v = original
            lift = max(a, at)
            if cell == 19 and bar == 0:
                # E flat lifts a millisecond ahead of the brush.
                # Let the underside of the C take its place.
                (lift,) = [
                    t + l for t, p, l, _ in rows["shadow"] if p == "Eb4" and abs(t + l - at) < 0.02
                ]
            if lift > a:
                rows["keel"].append((a, n, lift - a, v))
            end = a + d
            if cell == 14 and bar == 0:
                # Leave A flat in the lower hand. Carry C from the
                # foot of the chord up to the upper hand's E flat.
                n = "C4"
                end = min(t for t, p, _, _ in rows["roof"] if p == "Eb4" and t > lift)
            if cell == 16 and bar == 0:
                # The same step down an octave, once the hand lifts.
                (lift,) = [
                    t + l for t, p, l, _ in rows["roof"] if p == "Ab4" and abs(t + l - at) < 0.02
                ]
                rows["keel"][-1] = (a, n, lift - a, v)
            if cell == 19 and bar == 0:
                # E flat lifts. Pass the C through the key and back
                # into the right hand; do not sustain both together.
                end = min(t for t, p, _, _ in rows["roof"] if p == n and t > lift)
            assert lift < end <= a + d
            rows["latch"].append((lift, n, end - lift, v * (0.96 if lift == a else 0.83)))


def steps(rows):
    """The taps at the ends of the notes work their way to the front."""

    def move(chair, i, pos, pitch, keep=0):
        seq = rows[chair]
        (e,) = [r for r in seq if r[1] == pitch and abs(r[0] - i * SPAN - pos) < 0.001]
        a, n, d, v = e
        seq.remove(e)
        if keep:
            assert keep < d
            seq.append((a, n, keep, v))
        rows["tread"].append((a + keep, n, d - keep, v))

    # Play the C four times on the key, but bring the wood
    # in a little earlier each time: six, four, three, two.
    for i, held in ((9, 6), (11, 4), (14, 3), (16, 2)):
        move("latch", i, 24.29, "C4", held)

    # D flat, F, B flat, C, E flat. One per bar.
    # Knock once on the D flat over the shoe and give
    # all five backbeats to the organ.
    move("keel", 18, 22.29, "Db4")

    # Before the last two: pass C through all three hands.
    # Keep the reflection of E flat above the wooden C.
    move("keel", 19, 6.29, "C4")

    # Let C touch the next A flat exactly. The new C on
    # the way out now starts on wood and ends on the key.
    (tap,) = [e for e in rows["tread"] if abs(e[0] - 20 * SPAN - 6.15) < 0.001]
    (lift,) = [a for a, n, _, _ in rows["latch"] if n == "Ab3" and int(a // SPAN) == 20]
    a, n, _, v = tap
    rows["tread"].remove(tap)
    rows["tread"].append((a, n, lift - a, v))
    move("keel", 20, 20.29, "C4")


def reflections(rows):
    """A third hand plays the note that comes back from the other wall."""

    def take(chair, cell, pos, pitch):
        (note,) = [e for e in rows[chair] if e[1] == pitch and abs(e[0] - SPAN * cell - pos) < 1e-5]
        rows[chair].remove(note)
        return note

    # Two soft replies, one on either side of the crossing. Put the E flats
    # on the lower key. Let the last one sink an octave under the C.
    for i, pos, pitch, t, touch in [
        (9, 30.15, "Eb4", 30.29, 0.425),
        (11, 30.47, "Eb3", 28.29, 0.50),
    ]:
        a, n, d, v = take("shadow", i, pos, pitch)
        rows["keel"].append((a, n, d, v * 0.9))
        a, n, d, _ = take("tread", i, t, "C4")
        rows["tread"].append((a, n, d, touch))

    # The knock comes forward. Reach across on the third sixteenth:
    # the reflection plays the part of the note after the echo.
    # The last time let it pass C back to the pipe on the backbeat.
    for i, t, touch, answer in [
        (14, 27.29, 0.705, 0.59),
        (16, 26.29, 0.82, 0.65),
        (20, 20.29, 0.87, 0.68),
    ]:
        a, n, d, _ = take("tread", i, t, "C4")
        assert d > 3
        rows["tread"].append((a, n, 3, touch))
        rows["shadow"].append((a + 3, n, d - 3, answer))

    # Before that last return, separate the two high Cs. The short C
    # drops an octave into the wood. The long C moves across to the reed.
    for chair, pos, until in [("shadow", 3.47, 6.15), ("roof", 0.15, 6.26)]:
        a, n, d, v = take(chair, 20, pos, "C5")
        assert 0 < until - pos < d
        rows[chair].append((a, n, until - pos, v))


def env(a, d, s, r):
    return {"a": a, "d": d, "s": s, "r": r}


def patch(layers, amp, filters, **kw):
    return {
        "synth": {"layers": layers, "amp": amp, "filters": filters, **kw},
        "play": {"gate": 1, "humanize": {"time": "0ms", "vel": 0}, "vel_sens": 0.68},
    }


def ranks():
    def organ(partials, a, rate):
        return patch(
            [
                {"type": "additive", "partials": partials},
                {"wave": "sine", "cents": -4, "level": "-18dB"},
                {
                    "type": "noise",
                    "color": "pink",
                    "level": {"value": "-66dB", "mod": [{"src": "env.key", "amount": 29}]},
                },
            ],
            env(a, "184ms", 0.82, "149ms"),
            ["hp cutoff=128", "lp cutoff=3620"],
            env={"key": env("5ms", "51ms", 0, "15ms")},
            lfo={"wheel": {"wave": "sine", "rate": rate}},
            pitch={"value": 0, "mod": [{"src": "lfo.wheel", "amount": 0.047}]},
        )

    right = organ(
        [[0.5, 0.21], [1, 1], [2, 0.29], [3, 0.21], [4, 0.08], [6, 0.035]], "44ms", "1.27hz"
    )
    left = organ([[1, 1], [2, 0.58], [3, 0.19], [4, 0.09], [5, 0.045]], "75ms", "1.19hz")
    # Little dabs of the same registration in a different order. No feedback;
    # the length of the shadow is a written offset, not a free-running delay.
    shade = patch(
        [
            {"name": "edge", "wave": "sine", "ratio": 3.001, "audible": False},
            {
                "wave": "sine",
                "pm": [
                    {
                        "from": "edge",
                        "depth": {"value": 0.055, "mod": [{"src": "env.fall", "amount": 0.38}]},
                    }
                ],
            },
            {"wave": "sine", "ratio": 2.001, "level": "-13dB"},
        ],
        env("14ms", "310ms", 0.15, "355ms"),
        ["hp cutoff=180", "lp cutoff=3360"],
        env={"fall": env("15ms", "182ms", 0, "61ms")},
    )
    # A pair of slightly mistuned reeds open on the long notes between
    # the hands, one a smooth triangle and the other phase modulated by
    # the third harmonic of the stop. Their beating changes with pitch.
    floating = patch(
        [
            {"wave": "triangle", "level": "-9dB", "cents": -6.3},
            {"name": "air", "wave": "sine", "ratio": 3.006, "audible": False},
            {
                "wave": "sine",
                "cents": 5.6,
                "pm": [
                    {
                        "from": "air",
                        "depth": {"value": 0.042, "mod": [{"src": "env.warm", "amount": 0.23}]},
                    }
                ],
            },
            {"wave": "sine", "ratio": 2.003, "level": "-17dB"},
        ],
        env("261ms", "680ms", 0.58, "516ms"),
        ["hp cutoff=160", "lp cutoff=2360"],
        env={"warm": env("312ms", "590ms", 0.13, "260ms")},
    )
    # The ringing end of one key. A dark, moving triangle below
    # a sine that gains its third harmonic over the first half second.
    long_stop = patch(
        [
            {"wave": "triangle", "level": "-7dB", "cents": -3.3},
            {"wave": "pulse", "width": 0.32, "level": "-27dB", "cents": 4.2},
            {"name": "hinge", "wave": "sine", "ratio": 2.002, "audible": False},
            {
                "wave": "sine",
                "level": "-4dB",
                "pm": [
                    {
                        "from": "hinge",
                        "depth": {"value": 0.035, "mod": [{"src": "env.lean", "amount": 0.34}]},
                    }
                ],
            },
            {
                "wave": "sine",
                "ratio": 3.004,
                "level": {"value": "-27dB", "mod": [{"src": "env.lean", "amount": 13}]},
            },
        ],
        env("271ms", "545ms", 0.69, "452ms"),
        ["hp cutoff=221", "lp cutoff=2380"],
        env={"lean": env("578ms", "1.3s", 0.13, "331ms")},
        lfo={"drift": {"wave": "sine", "rate": ".34hz"}},
        pitch={"value": 0, "mod": [{"src": "lfo.drift", "amount": 0.042}]},
    )
    # Thumb the underside of the key. The narrow pulse closes into
    # a rounded core, leaving a pair of slightly separated partials.
    key = patch(
        [
            {"wave": "triangle", "cents": -3.8, "level": "-6dB"},
            {
                "wave": "pulse",
                "width": 0.19,
                "level": {"value": "-32dB", "mod": [{"src": "env.pluck", "amount": 14}]},
            },
            {"name": "bridge", "wave": "sine", "ratio": 2.011, "audible": False},
            {
                "wave": "sine",
                "pm": [
                    {
                        "from": "bridge",
                        "depth": {"value": 0.055, "mod": [{"src": "env.pluck", "amount": 0.68}]},
                    }
                ],
            },
            {"wave": "sine", "ratio": 2.004, "level": "-14dB"},
            {"wave": "sine", "ratio": 3.017, "level": "-18dB"},
        ],
        env("32ms", "405ms", 0.23, "277ms"),
        ["hp cutoff=119", "lp cutoff=2880"],
        env={"pluck": env("23ms", "178ms", 0, "56ms")},
        pitch={"value": 0, "mod": [{"src": "env.pluck", "amount": 0.12}]},
    )
    bass = patch(
        [
            {"wave": "sine"},
            {"wave": "triangle", "level": "-10dB", "cents": -2.3},
            {"wave": "sine", "level": "-15dB", "ratio": 2},
        ],
        env("25ms", "732ms", 0.57, "106ms"),
        ["hp cutoff=34", "lp cutoff=274"],
    )
    # The heel stays low and round. On a long step the toe opens
    # the octave, with a slowly roughening reed above it. Keep the
    # bass dry, bend only the colour, not the tuning of the root.
    shoe = patch(
        [
            {"wave": "sine", "level": "-1dB"},
            {"name": "heel", "wave": "triangle", "ratio": 1.003, "level": "-12dB"},
            {
                "wave": "sine",
                "ratio": 2,
                "level": {"value": "-18dB", "mod": [{"src": "env.toe", "amount": 12}]},
                "pm": [
                    {
                        "from": "heel",
                        "depth": {"value": 0.07, "mod": [{"src": "env.toe", "amount": 0.47}]},
                    }
                ],
            },
            {"wave": "pulse", "width": 0.28, "ratio": 3.002, "level": "-24dB"},
        ],
        env("43ms", "633ms", 0.62, "86ms"),
        ["hp cutoff=34", "lp cutoff=670"],
        env={"toe": env("246ms", "449ms", 0.28, "83ms")},
    )
    felt = patch(
        [{"wave": "sine"}, {"type": "noise", "color": "pink", "level": "-23dB"}],
        env("2ms", "272ms", 0, "65ms"),
        ["hp cutoff=32", "lp cutoff=1150"],
        pitch={"value": 0, "mod": [{"src": "env.slide", "amount": 17}]},
        env={"slide": env("1ms", "35ms", 0, "18ms")},
    )
    breath = patch(
        [{"type": "noise", "color": "pink"}, {"wave": "sine", "level": "-22dB", "ratio": 2.03}],
        env("11ms", "146ms", 0, "40ms"),
        ["hp cutoff=250", "lp cutoff=6130"],
    )
    gravel = patch(
        [{"type": "noise"}, {"wave": "sine", "level": "-29dB", "ratio": 4.46}],
        env("3ms", "60ms", 0, "40ms"),
        ["hp cutoff=3160", "lp cutoff=9940"],
    )
    # Give the tick a pitched centre. A fast cloth sound dents
    # the phase at the front, then a warm resonant wooden note.
    tread = patch(
        [
            {"name": "grain", "wave": "sine", "ratio": 3.47, "audible": False},
            {
                "wave": "sine",
                "pm": [
                    {
                        "from": "grain",
                        "depth": {"value": 0.025, "mod": [{"src": "env.tap", "amount": 1.45}]},
                    }
                ],
            },
            {"wave": "triangle", "ratio": 2.006, "level": "-11dB"},
            {
                "wave": "sine",
                "ratio": 4.46,
                "level": {"value": "-36dB", "mod": [{"src": "env.tap", "amount": 20}]},
            },
            {
                "type": "noise",
                "color": "pink",
                "level": {"value": "-42dB", "mod": [{"src": "env.tap", "amount": 26}]},
            },
        ],
        env("9ms", "178ms", 0.21, "129ms"),
        ["hp cutoff=155", "lp cutoff=4930"],
        env={"tap": env("4ms", "67ms", 0, "35ms")},
        pitch={"value": 0, "mod": [{"src": "env.tap", "amount": 1.42}]},
    )
    # A short register drawn from the upper hand. The two
    # quieter ranks beat against the held sound under the bridge.
    latch = organ([[0.5, 0.22], [1, 1], [2, 0.42], [3, 0.115], [5, 0.032]], "29ms", "1.19hz")
    # Spring in the key. Two soft ticks of wood a fifth apart
    # die away into the held note, without adding another drum.
    face = latch["synth"]
    face["amp"] = env("9ms", "206ms", 0.62, "171ms")
    face["env"]["key"] = env("6ms", "86ms", 0, "37ms")
    face["layers"][-1]["level"] = {"value": "-65dB", "mod": [{"src": "env.key", "amount": 49}]}
    for ratio in (3.026, 4.49):
        face["layers"].append(
            {
                "wave": "sine",
                "ratio": ratio,
                "level": {"value": "-60dB", "mod": [{"src": "env.key", "amount": 41}]},
            }
        )
    return {
        "latch": (latch, -15.8, -0.035, -10, ["tape drive=.14 warmth=.52"]),
        "roof": (
            right,
            -15,
            0.18,
            -12,
            ["tremolo rate=1.27hz depth=.13", "tape drive=.09 warmth=.43"],
        ),
        "floor": (
            left,
            -16,
            -0.16,
            -13,
            ["tremolo rate=1.19hz depth=.16", "tape drive=.17 warmth=.57"],
        ),
        "shadow": (shade, -16, -0.09, -6, ["chorus mix=.24"]),
        "glide": (floating, -19.5, 0.11, -8, ["tremolo rate=.71hz depth=.12"]),
        "keel": (key, -14.35, -0.035, -9, ["tape drive=.14 warmth=.52"]),
        "hang": (
            long_stop,
            -15.85,
            0.037,
            -9,
            ["tremolo rate=2.266667hz depth=.33", "tape drive=.08 warmth=.44"],
        ),
        "ground": (bass, -12, 0, None, []),
        "pedal": (shoe, -12.1, 0, None, ["tape drive=.13 warmth=.56"]),
        "sole": (felt, -9, 0, None, []),
        "coat": (breath, -10, 0.07, -13, ["lp cutoff=4710"]),
        "dust": (gravel, -17, -0.12, -18, []),
        "tread": (
            tread,
            -13.2,
            0.085,
            -12,
            [
                "tape drive=.14 warmth=.52",
                "delay time=3/16 mix=.18 feedback=.16 tone=1870 ping_pong=true",
            ],
        ),
    }


def score(events):
    out = []
    last = 0
    for at, key, d, v in sorted(events):
        assert at >= last - 1e-6 and d > 0 and 0.01 < v <= 1, (at, key, d, v, last)
        if at > last + 1e-6:
            out.append(f"R/{(at - last) / 4:.8f}b")
        out.append(f"{key}/{d / 4:.8f}b@{v:.4f}")
        last = at + d
    assert last < END
    out.append(f"R/{(END - last) / 4:.8f}b")
    return " ".join(out)


def replies(rows):
    """Give the C to the key. Take the E flat for a walk."""

    def take(k, i, x, n):
        (event,) = [e for e in rows[k] if abs(e[0] - SPAN * i - x) < 1e-5 and e[1] == n]
        rows[k].remove(event)
        return event

    def play(k, i, x, z, p, v):
        rows[k].append((SPAN * i + x, p, z - x, v))

    # A chord comes apart. The E flat steps out at the end of
    # the bass F. The next time it waits for the little scrape.
    for i, c, end, e, p, t, z, v in [
        (9, 30.29, 32.15, 30.15, "Eb4", 31.12, 32.15, 0.48),
        (11, 28.29, 30.89, 30.47, "Eb3", 30.89, 32.09, 0.55),
    ]:
        take("keel", i, e, p)
        take("tread", i, c, "C4")
        play("keel", i, c, end, "C4", 0.67)
        play("tread", i, t, z, p, v)

    # The C has already made the trip across the wall. Let the
    # E flat follow the same route. Three steps to its reflection.
    for i, k, x, t, z, v in [
        (18, "keel", 28.29, 35.09, 38.09, 0.62),
        (19, "latch", 24.29, 27.23, 30.63, 0.56),
    ]:
        _, p, _, w = take(k, i, x, "Eb4")
        play(k, i, x, t, p, w)
        play("tread", i, t, z, p, v)

    # On the walk home let the old F G E flat figure catch the
    # knock twice. Last time pass the C to the organ beneath it.
    for i, t, z, v in [(24, 33.27, 38.34, 0.56), (25, 30.55, 35.62, 0.52)]:
        _, p, _, w = take("shadow", i, t, "Eb4")
        play("tread", i, t, t + 3, p, v)
        play("shadow", i, t + 3, z, p, w * 0.83)
    _, p, _, w = take("keel", 25, 28.29, "C4")
    play("keel", 25, 28.29, 32.23, p, w)


def one_breath(rows):
    """Hand a little more of each G to the air under the bridge."""
    for cell, lift, steps in [(22, 34.20, 0), (23, 32.20, 1), (24, 31.20, 2), (25, 28.48, 3)]:
        start = SPAN * cell + lift
        if steps:
            rows["glide"].append((start, "G4", 0.69 * steps, 0.68))

    # Behind the falling D flat, and the first time wood takes
    # the pipe's E flat. Keep the last knock a little closer.
    for cell, offset in [(19, 27.23), (24, 33.27)]:
        (event,) = [
            e for e in rows["tread"] if e[1] == "Eb4" and abs(e[0] - SPAN * cell - offset) < 1e-5
        ]
        rows["tread"].remove(event)
        rows["tread"].append((*event[:3], 0.44))


def falling_thirds(rows):
    """As the lower line climbs F G B flat, give the high C B flat G away."""
    # The pipe used to echo each note over the sustained sound.
    # Let it finish the note instead. Give it the last third of all three.
    roof, pipe = rows["roof"], rows["shadow"]
    for key, air in (("C5", 1056.15), ("Bb4", 1067.28), ("G4", 1074.15)):
        (i,) = [i for i, (t, n, _, _) in enumerate(roof) if abs(t - air) < 1e-6 and n == key]
        (j,) = [j for j, (t, n, _, _) in enumerate(pipe) if abs(t - air - 2.32) < 1e-6 and n == key]
        at, n, length, v = roof[i]
        cut = round(at + length * 2 / 3, 6)
        roof[i] = (at, n, cut - at, v)
        pipe[j] = (cut, n, at + length - cut, pipe[j][3])


# In flight. The bass takes a running jump in two steps. The hands answer
# with the same two steps, up a register. Let the half-time pass go by
# without slowing the clock: only when the organ is alone do we coast.
SPLIT = False


def sunlight():
    # A small warm drum head under Coat's swish. Dust is the closed hand,
    # Wheel the open one. Leave the melody on the original bank of sounds.
    head = patch(
        [
            {"wave": "sine", "level": "-3dB"},
            {"wave": "sine", "ratio": 1.68, "level": "-9dB"},
            {"wave": "sine", "ratio": 2.37, "level": "-16dB"},
            {"type": "noise", "color": "pink", "level": "-10dB"},
            {
                "type": "noise",
                "level": {"value": "-32dB", "mod": [{"src": "env.wire", "amount": 19}]},
            },
        ],
        env("2ms", "121ms", 0, "30ms"),
        ["hp cutoff=145", "lp cutoff=6730"],
        env={"wire": env("5ms", "70ms", 0, "21ms"), "skin": env("1ms", "29ms", 0, "8ms")},
        pitch={"value": 0, "mod": [{"src": "env.skin", "amount": 3.9}]},
    )
    wheel = patch(
        [
            {"type": "noise", "color": "pink"},
            {"type": "noise", "level": "-13dB"},
            *[
                {"wave": "sine", "ratio": r, "level": f"{db}dB"}
                for r, db in [(3.82, -29), (5.34, -28), (6.28, -29), (8.11, -31), (10.78, -32)]
            ],
        ],
        env("5ms", "265ms", 0, "69ms"),
        ["hp cutoff=1850", "lp cutoff=8890"],
    )
    # Pick and wood over the soft low oscillator. Never double the whole sustain.
    gut = patch(
        [
            {"wave": "triangle", "level": "-4dB"},
            {"wave": "sine", "ratio": 2.002, "level": "-6dB"},
            {"wave": "sine", "ratio": 3.015, "level": "-12dB"},
            {
                "wave": "sine",
                "ratio": 4.019,
                "level": {"value": "-35dB", "mod": [{"src": "env.thumb", "amount": 23}]},
            },
            {
                "type": "noise",
                "color": "pink",
                "level": {"value": "-62dB", "mod": [{"src": "env.thumb", "amount": 42}]},
            },
        ],
        env("7ms", "205ms", 0.09, "48ms"),
        ["hp cutoff=83", "lp cutoff=1990"],
        env={"thumb": env("3ms", "47ms", 0, "23ms")},
        pitch={"value": 0, "mod": [{"src": "env.thumb", "amount": 0.55}]},
    )
    return {
        "skin": (head, -13.7, 0.045, -18, []),
        "wheel": (wheel, -16.4, 0.21, -16, []),
        "gut": (gut, -14.6, -0.02, -22, ["tape drive=.12 warmth=.49"]),
    }


# The walking roots, one every two measures. Preserve the long open centre.
STRIDE = [
    "Ab",
    "F",
    "Ab",
    "Db",
    "Db",
    "F",
    "Ab",
    "F",
    "Ab",
    "F",
    "F",
    "Db",
    "Ab",
    "Db",
    "F",
    "C",
    "Db",
    "F",
    "Db",
    "Bb",
    "Ab",
    "F",
    "Db",
    "Bb",
    "Ab",
    "F",
    "Ab",
    "Bb",
    "F",
    "C",
    "Ab",
    "F",
    "F",
    "Db",
    "Eb",
    "C",
    "Ab",
    "C",
    "Ab",
    "F",
    "F",
    "Db",
    "Bb",
    "F",
    "F",
    "Db",
    "Ab",
    "Db",
    "F",
    "C",
    "Ab",
    "F",
    "F",
    "Db",
    "Ab",
    "Eb",
    "Ab",
    "Eb",
]
SCALE = [
    "Ab1",
    "Bb1",
    "C2",
    "Db2",
    "Eb2",
    "F2",
    "G2",
    "Ab2",
    "Bb2",
    "C3",
    "Db3",
    "Eb3",
    "F3",
    "G3",
    "Ab3",
    "Bb3",
    "C4",
    "Db4",
    "Eb4",
    "F4",
    "G4",
    "Ab4",
    "Bb4",
    "C5",
    "Db5",
    "Eb5",
    "F5",
    "G5",
]


def flight(rows):
    assert len(STRIDE) == 58
    # The running hands and the long centre never fight over a note.
    for k in ("ground", "pedal", "sole", "coat", "dust", "latch"):
        rows[k] = [
            (t, n, min(d, 1152 - t) if t < 1152 else d, v)
            for t, n, d, v in rows[k]
            if 704 <= t < 1152 or t >= 1728
        ]
    for k in ("roof", "floor", "shadow", "keel"):
        rows[k] = [
            (t, n, d, v)
            if (704 <= t < 1152 or t >= 1728)
            else (t, n, min(d, 4.7 if k == "floor" else 6.7), v * (0.93 if k == "floor" else 1))
            for t, n, d, v in rows[k]
        ]
    for bar in (*range(44), *range(72, 108)):
        off = bar * 16
        r = next(i for i, p in enumerate(SCALE[:7]) if p[:-1] == STRIDE[bar // 2])
        phrase = bar % 4
        full = 24 <= bar < 32 or 80 <= bar < 104
        half = 32 <= bar < 44 or bar >= 104
        launch = bar < 2
        lift = 1 if full else 0.93 if not half else 0.87
        # The gap before the jump belongs to the left hand.
        gap = bar in (15, 31, 79, 95, 103)

        def strike(k, step, n, d, v, gap=gap, off=off):
            if gap and step >= 14 and k not in ("coat", "skin"):
                return
            rows[k].append((round(off + step, 5), n, d, round(v, 4)))

        # First A flat is the same step from Double Yellow. Sing up two
        # degrees, back through the fifth. One draft holds the weight lower;
        # the other flicks the top notes to the key instead.
        run = [(0, 0, 4.1, 0.82), (6, 4, 2.5, 0.65), (10, 0, 1.6, 0.66), (13, 1, 1.95, 0.69)]
        if bar % 2:
            run = [(0, 2, 2.4, 0.77), (3, 1, 1.7, 0.59), (6, 0, 3.3, 0.81), (11, 4, 2.7, 0.64)]
        if half:
            run = (
                [(0, 0, 6.8, 0.8), (10, 4, 2.9, 0.63)]
                if bar % 2 == 0
                else [(0, 0, 5.9, 0.76), (7, 1, 2.8, 0.57), (11, 2, 3.1, 0.69)]
            )
        elif full and phrase == 3:
            run = [
                (0, 2, 3.1, 0.76),
                (5, 1, 1.35, 0.66),
                (7, 0, 2.4, 0.77),
                (10, 4, 1.34, 0.62),
                (13, 0, 2.28, 0.69),
            ]
        for j, (i, degree, d, v) in enumerate(run):
            if SPLIT and j >= 2 and not half and not launch:
                continue
            a = i + (0.18 if i % 2 else 0.11) + (0.025 if phrase == 2 else 0)
            note = SCALE[r + degree]
            strike(
                "ground",
                a,
                note,
                d + 1.6 if SPLIT and j == 1 and not (launch or half) else d,
                v * lift,
            )
            strike("gut", a + 0.024, note, min(1.83, d), min(0.9, v * 1.07))
        if launch:
            strike("sole", 0.09, "Ab1", 2.47, 0.75)
            if bar == 1:
                strike("latch", 0.20, "Ab3", 1.38, 0.74)
                strike("latch", 3.22, "Bb3", 1.14, 0.64)
                strike("coat", 14.15, "Db3", 0.74, 0.42)
                strike("skin", 15.13, "Eb3", 0.54, 0.39)
            continue
        if bar >= 4:
            hand = [(2, 2), (7, 4), (10, 7)] if bar % 2 == 0 else [(3, 5), (6, 4), (14, 2)]
            if SPLIT:
                hand = (
                    [(2, 2), (5, 4), (8, 7), (11, 6), (13, 5)]
                    if not bar % 2
                    else [(2, 4), (5, 3), (8, 2), (10, 1), (14, 0)]
                )
            if half:
                hand = [(6, 4), (13, 2)] if bar % 2 else [(3, 2)]
            if 88 <= bar < 96:
                hand = hand[::2]
            for j, (i, degree) in enumerate(hand):
                n = r + degree + 14
                if n > 24:
                    n -= 7
                strike(
                    "latch",
                    i + (0.23 if i % 2 else 0.14),
                    SCALE[n],
                    1.22 if i % 2 else 1.69,
                    (0.7 if j == 0 else 0.59 if j % 2 else 0.67) * lift,
                )

        # A heel on one and a second foot just before four. Two and four
        # are played a touch behind the foot. Let the weaker strokes fall
        # between the hands. In half time one backbeat spans the bar.
        kick = [[0, 6, 10], [0, 3, 10], [0, 7, 10], [0, 6, 11, 14]][phrase]
        if half:
            kick = [0, 10] if bar % 2 else [0]
        if SPLIT and full and phrase == 1:
            kick = [0, 6, 9, 14]
        for i in kick:
            strike(
                "sole",
                i + 0.09 + (0.053 if i % 2 else 0),
                "Ab1" if i != 14 else "Eb2",
                1.92 if i != 14 else 1.26,
                (0.86 if i == 0 else 0.68 if i == 10 else 0.6) * lift,
            )
        for i in [8] if half else [4, 12]:
            a = i + 0.164 + (0.031 if phrase == 1 else -0.015 if phrase == 3 else 0)
            v = (0.82 if i == 12 else 0.75) * lift
            strike("coat", a, "Db3", 1.51, v)
            strike("skin", a - 0.043, "Eb3", 1.47, v)
        ghosts = [] if half or bar < 12 else [[7, 15], [3, 9], [2, 11], [7, 9, 15]][phrase]
        if gap:
            ghosts = [9, 14, 15]
        for i in ghosts:
            strike(
                "skin",
                i + 0.21,
                "Db3",
                0.56,
                (0.49 if gap and i == 15 else 0.32 if i == 9 else 0.38) * lift,
            )
        for i in range(0, 16, 4 if half else 2):
            if i == 14 and phrase == 3:
                continue
            open_hand = (full and ((i % 4 == 0 and bar < 96) or i in (2, 10))) or (
                i == 14 and phrase == 1
            )
            a = i + (0.075 if i % 4 == 0 else 0.157) + (0.017 if phrase == 1 else 0)
            if open_hand:
                strike("wheel", a, "Bb4", 1.79, 0.54 if i % 4 == 0 else 0.45)
            else:
                strike(
                    "dust",
                    a,
                    "Bb4",
                    0.7,
                    [0.65, 0.49, 0.53, 0.39, 0.62, 0.48, 0.57, 0.47][i // 2] * lift,
                )
        if not half and (full or phrase == 2):
            for i in [3, 11] if phrase != 3 else [5, 13]:
                strike("dust", i + 0.21, "Eb4", 0.39, 0.29)
    for seq in rows.values():
        seq.sort()


# The second hand. Let the key answer the skin. The third step crosses
# the backbeat. Its position, not a change of kit or gain, is the test.
BEFORE_SKIN = True


def second_hand(rows):
    # Two quiet taps in the lull turn into the first two notes of the
    # climb. Leave a breath before Tread catches C above the low A flat.
    rows["dust"] = [e for e in rows["dust"] if not 238 * 4 <= e[0] < 240 * 4]
    rows["latch"].extend([(4 * 238 + 0.23, "Ab3", 1.91, 0.51), (4 * 239 + 0.19, "Bb3", 1.35, 0.57)])

    start, stop = 352 * 4, 416 * 4

    def keep(k, event):
        t, p, _, _ = event
        if not start <= t < stop:
            return True
        bar, step = divmod(int(t) - start, 16)
        if k == "latch":
            return False
        if k in ("wheel", "dust"):
            # One open ribbon of metal every four bars. Let the wood
            # catch the last eighth on the way down. No extra tick on
            # either side of the springing note on the way up.
            if step == 4:
                return bar % 4 == 0
            if step == 12:
                return False
            if bar % 2 == 0 and step == 11:
                return False
            return not (bar % 2 and step in (2, 13, 14))
        if k == "skin":
            if p == "Db3":
                return not ((bar % 2 == 0 and step == 11) or (bar >= 8 and bar % 2 and step == 7))
            return not (bar % 2 and step == 4)
        if k == "coat":
            return step == 4
        raise AssertionError(k)

    for k in ("latch", "wheel", "dust", "coat", "skin"):
        rows[k] = [e for e in rows[k] if keep(k, e)]

    # The bass keeps its whole two-bar run. Climb three steps from its
    # root and turn home, first losing the middle note on the return.
    # In the second eight bars the answer takes all three, but leave the
    # last one to the racing bass just before half time.
    for i, root in enumerate(("F4", "Db4", "Ab4", "Db4", "F4", "C4", "Ab4", "F4")):
        lo = SCALE.index(root)
        a, b, c = SCALE[lo : lo + 3]
        base = start + 32 * i

        def hit(u, p, d, v, base=base):
            rows["latch"].append((round(base + u, 5), p, d, v))

        hit(2.19, a, 1.61, 0.63)
        hit(6.61 if i % 2 else 6.56, b, 1.38, 0.55)
        hit((11.19 if BEFORE_SKIN else 13.19) + (0.04 if i % 2 else 0), c, 1.83, 0.74)
        hit(18.24, c, 1.21, 0.62)
        if i >= 4:
            hit(23.19, b, 1.64, 0.56)
        if i != 7:
            hit(29.21, a, 2.14, 0.67)
    rows["latch"].sort()


# Headroom. How soon should the pair of reeds take the last key?
# Eave blooms as the spring dies away. Sky leaves the wood a clear beat.
EARLY_REED = False


def headroom(rows):
    # Almost say the whole thing in the lull. Let a grain of metal stand
    # for the second key and leave its low neighbour free to ring.
    rows["latch"] = [e for e in rows["latch"] if not 239 * 4 <= e[0] < 240 * 4]
    rows["dust"].append((239 * 4 + 2.09, "Bb4", 0.74, 0.4132))

    def leave(k, at):
        if not 352 * 4 <= at < 416 * 4:
            return True
        phrase, u = divmod(at / 4 - 352, 16)
        if k == "hang":
            return False
        if k == "latch":
            # Three quick steps, then nothing until the left hand answers.
            # A longer reply each time, except on the way into half time.
            return u < 3 or (u > 11 and phrase != 3)
        if k == "shadow":
            return u < 2 or (u >= 10 and phrase != 3)
        if k == "roof":
            return u < 1 or (u >= 12 and phrase in (0, 3))
        if k == "coat":
            # Let the skin move under the high held notes. Keep a brush
            # on the backbeat when the key returns and in the last bar.
            return u > 8 or (u > 4 and phrase == 1)
        raise AssertionError(k)

    for k in ("hang", "latch", "shadow", "roof", "coat"):
        rows[k] = [e for e in rows[k] if leave(k, e[0])]

    def suspend(b, n, end, v):
        rows["glide"].append((round(4 * b, 5), n, round(4 * (end - b), 5), v))

    # Stretch the way down from the high C of Double Yellow. On the
    # second turn let G catch the falling B flat from underneath. Its
    # three short breaths grow across the old change from wheel to dust.
    for j, base in enumerate((352, 368, 384, 400)):
        start = base + (2.865 if EARLY_REED else 3.865)
        turn = base + (5.78, 5.46, 5.19, 5.69)[j]
        suspend(start, "C5", turn - 0.13, (0.82, 0.78, 0.85, 0.8)[j])
        stop = (360.24, 375.85, 391.56, 406.97)[j]
        suspend(turn, "Bb4", stop, (0.69, 0.73, 0.66, 0.74)[j])
        arrive = (360.56, 376.54, 392.40, 407.92)[j]
        suspend(arrive, "Ab4", (363.94, 380.18, 395.72, 412.14)[j], (0.82, 0.76, 0.71, 0.87)[j])
    for k in ("glide", "dust"):
        rows[k].sort()


def compose():
    rows = defaultdict(list)
    for cell, ((top, low), lag, roots) in enumerate(zip(MELODY, LAG, ROOTS, strict=True)):
        base = cell * SPAN

        def add(chair, t, p, d, w, base=base):
            rows[chair].append((base + t, p, d, w))

        for t, p, d, v in hang(cell):
            add("hang", t, p, d, v)
        final = cell == 28
        mirror = 11 <= cell <= 14
        flying = 16 <= cell <= 20
        intimate = cell in (0, 1, 24, 27, 28)
        # First, just air above the beat. In the crossing, let the lower hand
        # play alone against the dabs. Make room again before the last span.
        bare = cell in (0, 11, 12, 13, 23, 24)
        if cell == 26:
            top, low = SUN
            roots = "df"
        if cell == 27:
            top, low = FAN
            roots = "Ae"
        if final:
            top = ("Ab4", "Bb4", "C5", "Bb4", "G4", "F4", "Eb4")
            low = ("Ab3", "G3", "F3", "G3", "Bb3", "Ab3", "Eb3")
        # At the far end the reflection remembers the ornament from bar eight.
        # F G Eb passes out of the right hand and back, a note at a time.
        answer = {
            4: ("F4", "G4"),
            5: ("F4", "G4", "Eb4"),
            21: ("F4", "G4"),
            22: ("F4", "G4", "Eb4"),
            23: ("F4", "G4", "Eb4", "Bb4"),
            24: ("F4", "G4", "Eb4", "Bb4", "Ab4"),
            25: ("F4", "G4", "Eb4"),
        }.get(cell, ())
        # Let the C–Db turn from Double Yellow catch on two arches.
        # Unfold the high beam at half speed above the hands. Hold onto
        # the octave through the crossing. Then turn it over and let it
        # descend three steps into the answer from Shadow.
        beam = {
            2: (2, 3),
            6: (2, 3, 4),
            8: (0, 1, 2, 3, 4),
            10: (0, 1, 2, 3, 4),
            12: (0, 1, 2, 3, 4),
            13: (0, 1, 2, 3, 4),
            15: (2, 3, 4),
            17: (0, 1, 2, 3, 4),
            19: (2, 3, 4),
            20: (2, 3, 4),
            26: (2, 3, 4),
        }.get(cell, ())
        line = BEAM
        if cell in (10, 12, 13):
            line = ("Bb4", "F4", "C4", "Db4", "Ab4")
        if cell in (17, 19):
            line = TURN
        if cell in (20, 26):
            line = WEST
        for j in beam:
            add(
                "glide",
                OUT[j] + 1.23,
                line[j],
                (8.3, 7.96, 5.62, 10.54, 16.11)[j],
                (0.59, 0.56, 0.71, 0.79, 0.62)[j] * (1 if mirror else 0.91 if flying else 0.81),
            )
        back = PASSAGE.get(cell, ())
        # Keep the pluck behind the downbeat. Move its entrance forward
        # one beat on each of the three arches leaving the high descent.
        delay = {3: 12, 5: 8, 7: 4, 18: 8, 19: 4, 20: 0, 21: 0, 25: 8, 26: 4, 27: 0}.get(cell, 4)
        for j, pitch in enumerate(back):
            add(
                "keel",
                delay + 2.29 + BACK[j],
                pitch,
                (
                    (10.62, 5.13, 8.74, 8.25, 13.2)
                    if cell in (9, 14, 18)
                    else (7.18, 3.62, 6.34, 5.83, 12.1)
                )[j],
                (0.81, 0.64, 0.87, 0.68, 0.79)[j]
                * (0.76 if cell < 7 else 0.88 if cell in (11, 21, 27) else 1),
            )
        if cell in (9, 14):
            # Carry the bass change under a single finger rather than
            # reintroducing all the short left-hand notes.
            add("floor", 31.96, "F3" if cell == 9 else "Eb3", 14.72, 0.58)
        if cell == 27:
            # Let the reflection lead. Take the last E flat back up to
            # F and G before the A flat in the upper hand comes home.
            add("keel", 54.28, "F3", 3.81, 0.61)
            add("keel", 59.71, "G3", 3.69, 0.69)
        for i, (t, d, r, l) in enumerate(zip(WHEN, DUR, top, low, strict=True)):
            # One side of the chord can move alone. Inside the crossing,
            # the left hand carries the whole tune an octave lower.
            step = t + 0.15 + (0.13 if t % 2 else 0)
            # A held thumb can be answered twice before the next downbeat.
            if cell in (1, 4, 8, 15, 20) and i == 6:
                d = 5.55
                add("roof", 57.19, "F4" if r == "Eb4" else "Ab4", 2.96, 0.56)
                add("roof", 60.67, "G4" if cell % 2 else "Eb4", 2.71, 0.43)
            if cell in (3, 6, 9, 10, 16, 19, 21, 25) and i == 3:
                step -= 1.72
                d = 9.83
                r = "Eb5" if cell in (6, 16, 19) else "Bb4"
            if final and i == 6:
                step = 46.19
                d = 13.4
            if final and i == 4:
                d = 9.8
            if cell == 27 and i == 6:
                d = 12.43
            if mirror:
                r, l = l[0:-1] + str(int(l[-1]) + 1), r[0:-1] + str(int(r[-1]) - 1)
            if not (
                (cell in (4, 14, 15) and i == 3)
                or (cell in (4, 5, 7, 9, 15, 25) and i == 1)
                or (cell in (5, 7, 15, 25) and i == 4)
                or (cell in (17, 18, 20) and i in (1, 5))
                # Let just the high A flat fall across the end of the held B flat.
                or (cell == 17 and i in (2, 6))
                or (cell == 18 and i == 6)
                or (cell == 19 and i in (1, 2))
                or (cell == 27 and i != 0)
                or (bare and cell > 0 and i != 0)
                or (beam and i == 3 and cell not in (6, 8, 10, 15))
                or (cell in (17, 19, 20, 26) and i == 4)
                or (final and i in (3, 5))
                or cell in (2, 9, 13, 22)
                and i in (2, 3, 5)
                or cell in (21, 22, 23, 24)
                and i in (3, 4, 5)
            ):
                add(
                    "roof",
                    step,
                    r,
                    3.14
                    if cell == 27
                    else d * (0.86 if cell % 3 == 1 else 0.91 if cell % 3 == 2 else 1),
                    0.65
                    if cell == 18 and i == 2
                    else (0.69, 0.51, 0.83, 0.67, 0.76, 0.56, 0.73)[i]
                    * (0.69 if bare else 0.78 if intimate else 1.12 if flying else 1),
                )
            if not (
                (cell == 27 and i != 0)
                or (back and i == 1)
                or (len(back) >= 3 and i in (2, 3))
                or (len(back) == 5 and i in (4, 5))
                or (beam and not mirror and i == 5)
                or cell == 0
                and i in (1, 2, 3, 5)
                or cell in (1, 27, 28)
                and i in (1, 5)
                or cell == 24
                and i in (1, 3, 4, 5)
            ):
                add(
                    "floor",
                    step + 0.08,
                    l,
                    29.94 if cell in (9, 14) and i == 0 else d * (0.79 if flying else 1),
                    (0.77, 0.49, 0.69, 0.81, 0.74, 0.6, 0.68)[i]
                    * (0.79 if bare else 1.08 if flying else 1),
                )
            if answer and i == 3:
                for j, pitch in enumerate(answer):
                    add(
                        "shadow",
                        step + lag + 0.32 + (0, 3.17, 7.8, 14, 21.1)[j],
                        pitch,
                        (2.43, 2.56, 5.07, 4.04, 3.1)[j],
                        (0.82, 0.74, 0.92, 0.76, 0.86)[j],
                    )
            if (
                not final
                and not (cell in OVERHANG and i in (1, 4, 5))
                and not (cell in (10, 17, 18) and i in (0, 2, 6))
                and not (cell == 19 and i in (0, 6))
                and not (cell == 27 and i != 0)
                and not (back and i in (1, 2))
                and not (len(back) == 5 and i in (3, 4, 5))
                and not (beam and i in (3, 4))
                and (not intimate or i in (0, 2, 6))
                and not (
                    answer
                    and (i == 3 or (len(answer) > 2 and i == 4) or (len(answer) > 4 and i == 5))
                )
            ):
                add(
                    "shadow",
                    step + lag + 0.32,
                    r if cell % 4 in (0, 1) else l,
                    1.62 if i in (1, 5) else 2.76,
                    (0.61, 0.44, 0.76, 0.57, 0.69, 0.47, 0.64)[i] * (0.73 if intimate else 1),
                )
        for half, k in enumerate(roots):
            x = half * 32
            root, up = HOLD[k]
            if (cell, half) in PEDAL:
                assert root == STEPS[k][0] and not bare and not final
                for onset, tone, duration, weight in pedal(cell, half, k):
                    add("pedal", x + onset, tone, duration, weight)
            elif bare:
                if cell not in (12, 13, 24) or half:
                    add("ground", x + 0.96, root, 18, 0.51)
            elif not final:
                add(
                    "ground",
                    x + 0.96,
                    root,
                    17 if intimate else 9.6 if beam else 10.5,
                    0.68 if intimate else 0.74 if beam else 0.83,
                )
                if not intimate and not (len(back) >= 3 and (not half or len(back) == 5)):
                    add("ground", x + 14.3, up, 4.4, 0.51)
                add("ground", x + 22.13, root, 7.6, 0.56 if intimate else 0.71)
            elif not half:
                add("ground", x + 0.81, "Ab1", 24, 0.63)
            else:
                add("ground", x + 0.8, "Eb2", 20, 0.55)
        # One steady foot is left in even in the narrowest passage. A second
        # one catches up ahead of the beat, following the shadow's shortening.
        for bar in range(4):
            t = bar * BAR
            if final and bar >= 2:
                continue
            curve = (0.98, 0.76, 0.91, 1.08)[(bar + cell) % 4]
            add("sole", t + 0.09, "Ab1", 2.47, (0.62 if intimate else 0.83) * (0.68 + 0.32 * curve))
            if bare and (cell in (0, 12, 23, 24) or bar % 2 == 0):
                continue
            if not intimate and not (mirror and bar % 2 == 0 or cell in (23, 24)):
                if beam and bar == 1:
                    add("sole", t + 10.17, "Ab1", 1.45, 0.47)
                elif not (beam and bar == 2):
                    add("sole", t + 6.25, "Ab1", 1.86, 0.51)
                if flying or (bar == 3 and cell % 2):
                    add("sole", t + 13.04, "Eb2", 1.13, 0.43)
            if not final:
                if not (
                    bar == 3 and cell % 3 == 2 and cell >= 7 or cell in (23, 24) and bar % 2 == 1
                ):
                    add(
                        "coat",
                        t + 8.03 + 0.23 * curve,
                        "Db3",
                        1.49,
                        (0.58 if intimate else 0.68) * (0.65 + 0.35 * curve),
                    )
                if not intimate and bar == 1:
                    add("coat", t + 11.35, "Eb3", 0.77, 0.32)
            if beam and bar == 1:
                # Pick out the change of reed with two soft heel sounds.
                add("dust", t + 5.29, "Eb4", 1.3, 0.52)
                add("dust", t + 11.31, "Bb4", 1.49, 0.64)
                continue
            if cell in (25, 26) and bar % 2:
                continue
            for i in range(4):
                if (
                    (intimate and i % 2 == 0)
                    or (i == (cell + bar) % 4 and not flying and cell >= 7)
                    or (mirror and i == 1)
                    or (beam and bar == 2 and i != 2)
                ):
                    continue
                add(
                    "dust",
                    t + 4 * i + 2.09 + 0.06 * ((i + bar) % 3),
                    "Bb4",
                    0.74,
                    (0.43, 0.65, 0.47, 0.57)[i] * curve,
                )
                if (flying or cell in (5, 7, 10, 22)) and not beam and i in (1, 3):
                    add("dust", t + 4 * i + 3.36, "Eb4", 0.39, 0.31)
    rows["pedal"] = join_steps(rows["pedal"])
    treads(rows)
    landings(rows)
    doors(rows)
    steps(rows)
    reflections(rows)
    replies(rows)
    one_breath(rows)
    falling_thirds(rows)
    flight(rows)
    second_hand(rows)
    headroom(rows)
    tracks = []
    for chair, (sound, gain, pan, send, fx) in (ranks() | sunlight()).items():
        tr = {
            "name": chair,
            "patch": sound,
            "score": score(rows[chair]),
            "pan": pan,
            "gain": f"{gain}dB",
            "fx": fx,
        }
        if send is not None:
            tr["sends"] = {"span": f"{send}dB"}
        tracks.append(tr)
    return {
        "meta": {
            "title": "Under the Flyover",
            "artist": "chirpers",
            "album": "Swifts at the Lights",
            "year": 2026,
            "track": 7,
        },
        "about": "A flat, B flat, C. Race up three steps on a wooden key. The reeds walk down in long strides above the running feet.",
        "tempo": [
            {"at": 0, "bpm": 152, "ramp": False},
            {"at": 64, "bpm": 152, "ramp": False},
            {"at": 96, "bpm": 168, "ramp": True},
            {"at": 160, "bpm": 168, "ramp": False},
            {"at": 192, "bpm": 124, "ramp": True},
            {"at": 272, "bpm": 124, "ramp": False},
            {"at": 320, "bpm": 168, "ramp": True},
            {"at": 416, "bpm": 168, "ramp": False},
            {"at": 448, "bpm": 136, "ramp": True},
        ],
        "tail": "0s",
        "event_stable": True,
        "ceiling": "-1.55dB",
        "tracks": tracks,
        "buses": {
            "span": {
                "fx": [
                    "hp cutoff=229",
                    "reverb kind=hall decay=4.76s predelay=44ms mix=1",
                    "lp cutoff=4600",
                ]
            }
        },
        "master": {
            "auto": {
                "end": {"points": [["0b", 0], [f"{END / 4 - 1.28}b", 0], [f"{END / 4 - 0.02}b", 1]]}
            },
            "fx": [
                "hp cutoff=31",
                "glue threshold=-18dB ratio=1.6 attack=29ms release=155ms mix=.59",
                "gain gain=5.4dB",
                {
                    "type": "gain",
                    "gain": {"value": "0dB", "mod": [{"src": "auto.end", "amount": -108}]},
                },
            ],
        },
    }


if __name__ == "__main__":
    print(json.dumps(compose(), indent=2))
