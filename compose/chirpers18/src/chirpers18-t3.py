"""Night Bus Window. Three before the bend. A low reply in three over two footsteps."""

import json
from collections import defaultdict

TUCK = True
LEAN = False
EARLY_LEAF = True
LEAD = True
CLOCK = (
    (0, 100),
    (30, 100),
    (90, 116),
    (140, 116),
    (160, 88),
    (190, 88),
    (220, 104),
    (250, 104),
    (280, 120),
    (300, 120),
    (320, 112),
)
BPM = 100
BEATS = 5
BAR = 4 * BEATS
FORM = [
    ("glass", 6),
    ("pools", 12),
    ("passing", 12),
    ("tunnel", 8),
    ("bridge", 12),
    ("dawn", 12),
    ("last", 6),
]
END = sum(bars for _, bars in FORM) * BAR
# The bottom voice changes beneath one held breath. A dorian to its relative G.
ROAD = {
    "a": ("A1", "E2", "G3,B3,E4"),
    "d": ("D2", "A2", "F#3,C4,E4"),
    "g": ("G1", "D2", "A3,B3,D4"),
    "c": ("C2", "G2", "E3,G3,B3"),
    "e": ("E2", "B2", "G3,B3,F#4"),
}
TRIP = "aaa aaddgg ccaadd eegg aaddgg cceegg agg".replace(" ", "")
assert len(TRIP) * 2 * BAR == END


# The two strong offbeats in each bar of rain lie three then two
# beats apart. Take just the last one, then both, until the brass
# can play across the whole breath. Keep the eighth-note displacement.
# C sharp D from 02 a tone lower, answered on the way down.
WIPE = {
    3: ("B3",),
    5: ("B3", "C4"),
    7: ("B3", "C4"),
    9: ("E3", "B3", "C4"),
    11: ("E3", "B3", "C4"),
    13: ("A3", "E3", "B3", "C4"),
    14: ("A3", "E3", "B3", "C4"),
    15: ("B3", "C4", "B3", "C4"),
    16: ("B3", "C4", "B3", "C4"),
    17: ("B3", "C4", "B3", "C4"),
    18: ("B3", "C4", "B3", "C4"),
    19: ("C4", "B3", "G3", "E3"),
    20: ("C4", "B3", "G3", "E3"),
    21: ("C4", "B3", "E3"),
    22: ("C4", "B3"),
    23: ("C4", "B3"),
    24: ("C4",),
    29: ("B3", "C4"),
    30: ("C4", "B3"),
    31: ("B3",),
}


# Stretch a two-bar breath over four bars. Begin with just the space
# from E to B. When the foot finds the fifth note, the low string can
# wait until the wiper comes back before sounding the low B.
# Numbers index the five slots. Each missing inner note is a rest.
PULL = {
    1: {1: "E2"},
    3: {1: "E2", 2: "B1", 3: "C2", 4: "F#2"},
    5: {3: "E2"},
    7: {1: "E2", 2: "B1", 3: "C2"},
    9: {1: "E2", 2: "B1", 3: "C2"},
    11: {1: "E2", 2: "B1", 3: "C2", 4: "E2"},
    13: {1: "E2", 2: "B1", 3: "C2", 4: "E2"},
    15: {2: "B1", 3: "C2"},
    # The second half of the tunnel is all air over the two roots.
    # The first descent leaves F sharp to the horns; the next fills it in.
    19: {1: "G2", 3: "E2", 4: "B1"},
    21: {1: "G2", 2: "F#2", 3: "E2", 4: "B1"},
    23: {1: "E2", 2: "B1", 3: "C2"},
    25: {2: "B1", 3: "D2"},
    29: {1: "E2", 2: "B1", 3: "C2"},
    31: {1: "E2"},
}


# How many notes of the five have fallen behind the horn? Start with
# the tail of a phrase. The reflection goes past the first note last.
# A beat behind at the tunnel mouth, then slide back to the glass.
# Once more on the far side, only now the first note goes first.
DRIFT = (
    (0, 0, 0),
    (1, 1, 2, 2, 3, 3),
    (4, 4, 5, 5, 5, 5),
    (5, 5, 4, 2),
    (0, 0, 0, 1, 2, 4),
    (4, 5, 5, 3, 0, 0),
    (0, 0, 0),
)
TRAIL = tuple(n for group in DRIFT for n in group)
assert tuple(map(len, DRIFT)) == tuple(size // 2 for _, size in FORM)


def lag(n, i):
    take = TRAIL[n]
    if not (i >= 5 - take if n < 19 else i < take):
        return None
    # While the wheel is turning, catch up to the G and almost
    # touch the B. Open the gap to C. When the beat falls away,
    # let all five notes slip a full beat behind at last.
    if n in (13, 14) and i in (1, 2):
        return 2.18 if i == 1 else 1.32
    if n in (3, 4, 22):
        return 0.32
    if n in (13, 14, 15, 16, 26):
        return 4.14
    return 2.18


def amp(a, d, s, r):
    return {"a": a, "d": d, "s": s, "r": r}


def path(value, src, amount):
    return {"value": value, "mod": [{"src": src, "amount": amount}]}


def patch(layers, amplitude, filters, **extra):
    return {
        "synth": {"layers": layers, "amp": amplitude, "filters": filters, **extra},
        "play": {"gate": 1, "vel_sens": 0.83, "humanize": {"time": "0ms", "vel": 0}},
    }


def instruments():
    bore = patch(
        [
            {
                "type": "wind",
                "exciter": "lips",
                "pressure": {
                    "value": 0.43,
                    "mod": [{"src": "vel", "amount": 0.24}, {"src": "env.breath", "amount": 0.12}],
                },
                "breath": 0.13,
                "bright": 0.22,
                "level": "-1dB",
            },
            {"wave": "triangle", "level": "-16dB", "cents": -3.7},
            {"type": "noise", "color": "pink", "level": path("-47dB", "env.breath", 12)},
        ],
        amp("63ms", "641ms", 0.71, "210ms"),
        ["hp cutoff=83", "lp cutoff=1850", "peak cutoff=540 gain=-2.4dB q=1.4"],
        pitch={
            "value": 0,
            "mod": [{"src": "env.sigh", "amount": -0.19}, {"src": "lfo.trem", "amount": 0.052}],
        },
        env={
            "breath": amp("142ms", "480ms", 0.39, "170ms"),
            "sigh": amp("1ms", "143ms", 0, "40ms"),
        },
        lfo={"trem": {"wave": "sine", "rate": "4.71hz", "delay": "260ms"}},
    )
    reflection = patch(
        [
            {"name": "glint", "wave": "sine", "ratio": 1.003, "audible": False},
            {
                "wave": "sine",
                "ratio": 2,
                "pm": [{"from": "glint", "depth": path(0.16, "env.edge", 0.78)}],
            },
            {"wave": "sine", "ratio": 2.995, "level": "-16dB"},
        ],
        amp("429ms", "201ms", 0.18, "637ms"),
        ["hp cutoff=138", "lp cutoff=2760"],
        env={"edge": amp("400ms", "171ms", 0.05, "80ms")},
    )
    # Keep the octave and the glint a fifth above it. Let a little
    # of the lower lip through as the bus draws level. A soft-edged
    # triangle turns into the same phase-bent sine as the glass.
    streak = patch(
        [
            {
                "name": "lip",
                "wave": "triangle",
                "ratio": 1.003,
                "level": path("-17dB", "env.lip", 9),
            },
            {
                "wave": "sine",
                "ratio": 2,
                "pm": [{"from": "lip", "depth": path(0.09, "env.edge", 0.94)}],
            },
            {"wave": "triangle", "ratio": 1.994, "level": "-10dB"},
            {"wave": "sine", "ratio": 2.995, "level": path("-19dB", "env.edge", 7)},
        ],
        amp("94ms", "408ms", 0.29, "326ms"),
        ["hp cutoff=116", "lp cutoff=2230"],
        env={
            "edge": amp("122ms", "219ms", 0.12, "150ms"),
            "lip": amp("53ms", "164ms", 0.08, "120ms"),
        },
        pitch=path(0, "env.lip", -0.063),
    )
    # The horn reflected high up in the window. Its third and fourth
    # partials trade places as the note opens. Air finds a fifth above.
    halo = patch(
        [
            {"name": "arc", "wave": "sine", "ratio": 0.999, "audible": False},
            {
                "wave": "sine",
                "ratio": 3.002,
                "level": path("-13dB", "env.flutter", 10),
                "pm": [{"from": "arc", "depth": path(0.05, "env.flutter", 0.4)}],
            },
            {"wave": "sine", "ratio": 3.997, "level": path("-2dB", "env.flutter", -13)},
            {"wave": "triangle", "ratio": 6.008, "level": "-20dB"},
            {"type": "noise", "color": "pink", "level": path("-40dB", "env.flutter", 15)},
        ],
        amp("167ms", "630ms", 0.39, "537ms"),
        ["hp cutoff=307", "lp cutoff=4930"],
        env={"flutter": amp("423ms", "390ms", 0.19, "260ms")},
        pitch=path(0, "env.flutter", 0.076),
    )
    # Reed of light. The third partial slips down to a hollow
    # fundamental. Hold the lever long enough for an octave to grow
    # inside it. A little air roughens the front of the note.
    lamp = patch(
        [
            {"name": "key", "wave": "sine", "ratio": 1.997, "audible": False},
            {"wave": "sine", "pm": [{"from": "key", "depth": path(0.11, "env.air", 0.64)}]},
            {"wave": "triangle", "cents": -4, "level": "-8dB"},
            {"wave": "sine", "ratio": 2.004, "level": path("-19dB", "env.glow", 13)},
            {"wave": "sine", "ratio": 3.002, "level": path("-22dB", "env.air", 12)},
            {"type": "noise", "color": "pink", "level": path("-52dB", "env.air", 16)},
        ],
        amp("96ms", "610ms", 0.66, "147ms"),
        ["hp cutoff=91", "lp cutoff=1970", "peak cutoff=510 gain=-2.1dB q=1.65"],
        pitch=path(0, "env.air", -0.104),
        env={
            "air": amp("19ms", "258ms", 0.08, "82ms"),
            "glow": amp("472ms", "585ms", 0.42, "142ms"),
        },
    )
    # A padded mallet moving along the rail. The metal attack gives
    # way to a single round note at half the height of the high pane.
    rail = patch(
        [
            {"wave": "sine", "name": "steel", "ratio": 3.14, "audible": False},
            {"wave": "sine", "pm": [{"from": "steel", "depth": path(0.025, "env.felt", 0.87)}]},
            {"wave": "triangle", "cents": -5.8, "level": "-10dB"},
            {"wave": "sine", "ratio": 2.012, "level": path("-25dB", "env.felt", 16)},
            {"type": "noise", "color": "pink", "level": path("-54dB", "env.felt", 26)},
        ],
        amp("21ms", "385ms", 0.12, "396ms"),
        ["hp cutoff=177", "lp cutoff=3740"],
        env={"felt": amp("6ms", "110ms", 0, "51ms")},
        pitch=path(0, "env.felt", 0.07),
    )
    seats = patch(
        [
            {"wave": "pulse", "width": path(0.28, "lfo.slow", 0.08), "cents": -5, "level": "-11dB"},
            {"wave": "triangle", "cents": 3, "level": "-3dB"},
            {"wave": "sine", "ratio": 0.997, "level": "-5dB"},
        ],
        amp("1.12s", "1.4s", 0.53, "1.67s"),
        ["hp cutoff=150", {"kind": "lp", "cutoff": path(1010, "lfo.slow", 0.61), "q": 0.55}],
        lfo={"slow": {"wave": "sine", "rate": "0.094hz"}},
    )
    tube = patch(
        [
            {"wave": "sine"},
            {"wave": "saw", "level": "-17dB", "cents": 2.2},
            {"wave": "sine", "ratio": 2, "level": "-13dB"},
        ],
        amp("31ms", "850ms", 0.48, "143ms"),
        ["hp cutoff=29", "lp cutoff=345"],
    )
    # A rounded pluck. The same string both drives the sine and
    # sounds under it. Let the doubled frequency ring through the
    # short part of the note, then leave the steady low tone.
    cord = patch(
        [
            {"wave": "triangle", "name": "gut", "level": "-11dB", "cents": -3.2},
            {"wave": "sine", "pm": [{"from": "gut", "depth": path(0.04, "env.pull", 1.07)}]},
            {"wave": "sine", "ratio": 2.005, "level": path("-15dB", "env.pull", 8)},
            {"wave": "triangle", "ratio": 3.001, "level": path("-27dB", "env.pull", 9)},
        ],
        amp("23ms", "430ms", 0.35, "128ms"),
        ["hp cutoff=32", "lp cutoff=980"],
        env={"pull": amp("9ms", "155ms", 0.03, "44ms")},
        pitch=path(0, "env.pull", 0.13),
    )
    wheel = patch(
        [{"wave": "sine"}, {"type": "noise", "color": "pink", "level": "-27dB"}],
        amp("4ms", "375ms", 0, "57ms"),
        ["lp cutoff=730"],
        pitch=path(0, "env.head", 10),
        env={"head": amp("1ms", "75ms", 0, "30ms")},
    )
    # Little rolling beads of water: a pair of inharmonic resonances with a cloth attack.
    rain = patch(
        [
            {"wave": "sine", "ratio": 1.47, "level": "-16dB"},
            {"wave": "sine", "ratio": 2.83, "level": "-20dB"},
            {"type": "noise", "level": "-6dB"},
        ],
        amp("8ms", "100ms", 0, "38ms"),
        ["hp cutoff=860", "lp cutoff=5710"],
    )
    return {
        "breath": (bore, -6.8, -0.055, -11, ["tape drive=.08 warmth=.44"]),
        "wiper": (
            "night-bus-window-breath",
            -13.7,
            0.21,
            -10,
            ["hp cutoff=218", "lp cutoff=1530", "tape drive=.064 warmth=.46"],
        ),
        "lamp": (lamp, -12.6, -0.105, -11, ["tape drive=.125 warmth=.49"]),
        "upper": (
            halo,
            -19,
            -0.26,
            -6,
            ["delay time=3/16 feedback=.26 mix=.23 tone=3470 ping_pong=true"],
        ),
        "pane": (
            reflection,
            -15,
            0.19,
            -5,
            ["delay time=3/8 mix=.27 feedback=.28 tone=1800 ping_pong=true"],
        ),
        "streak": (
            streak,
            -15.6,
            -0.19,
            -6,
            [
                "tape drive=.12 warmth=.43",
                "delay time=3/8 mix=.18 feedback=.24 tone=1800 ping_pong=true",
            ],
        ),
        "rail": (rail, -14.5, 0.13, -7, ["tape drive=.12 warmth=.38"]),
        "velour": (seats, -24, 0, -11, ["tape drive=.1 warmth=.73"]),
        "axle": (tube, -13, 0, None, []),
        "cord": (cord, -13.5, -0.03, -18, ["tape drive=.09 warmth=.55"]),
        "wheel": (wheel, -10, 0, None, []),
        "hush": ("lofi-kit", -16.2, -0.13, -10, ["hp cutoff=360", "lp cutoff=2230"]),
        "vapour": (
            patch(
                [
                    {"wave": "sine", "cents": 3},
                    {"wave": "triangle", "cents": -3, "level": "-8dB"},
                    {"type": "noise", "color": "pink", "level": path("-39dB", "env.inhale", 13)},
                ],
                amp("148ms", "840ms", 0.56, "713ms"),
                ["hp cutoff=260", "lp cutoff=2410"],
                env={"inhale": amp("100ms", "241ms", 0.1, "85ms")},
                pitch=path(0, "env.inhale", -0.13),
            ),
            -17,
            0.23,
            -6,
            ["delay time=3/8 feedback=.24 tone=2170 mix=.21 ping_pong=true"],
        ),
        "drops": (
            rain,
            -20,
            0.25,
            -12,
            ["delay time=3/16 feedback=.18 tone=2970 mix=.24 ping_pong=true"],
        ),
    }


def line(rows):
    items = []
    cursor = 0
    for t, pitch, duration, level in sorted(rows):
        assert t >= cursor - 1e-7 and 0 < level <= 1 and duration > 0, (t, pitch, cursor)
        if t > cursor + 1e-7:
            items.append(f"R/{(t - cursor) / 4:.7f}b")
        items.append(f"{pitch}/{duration / 4:.7f}b@{level:.4f}")
        cursor = t + duration
    assert cursor < END
    items.append(f"R/{(END - cursor) / 4:.7f}b")
    return " ".join(items)


# Five windows across two bars. Let the low reed borrow one note
# at a time from the two horns. First the tail, then the whole
# line. Leave through the other end. At dawn the passing lamps
# run across the three middle windows in the opposite direction.
# b = Breath, u = Upper, dots are places not to touch.
LAMPS = {
    3: "....u",
    5: "....u",
    7: "....u",
    8: "...b.",
    9: "...bb",
    10: "..bb.",
    11: ".bbb.",
    12: ".bbb.",
    13: "bbbbB",
    14: ".bbb.",
    15: "b.bbU",
    16: "bubbU",
    17: "b.b.u",
    18: "bub..",
    19: "u.bb.",
    20: "u.b..",
    21: "u....",
    23: ".u...",
    24: "u....",
    25: "...u.",
    26: "..uu.",
    27: ".u.uu",
    28: ".uu..",
    29: ".u...",
    30: "u....",
}


def passing(events):
    moved = set()
    for cell, windows in LAMPS.items():
        base = 40 * cell
        for i, source in enumerate(windows):
            if source == ".":
                continue
            chair = "upper" if source.lower() == "u" else "breath"
            lo, hi = (0, 6.5, 11.42, 15.27, 19.2, 28)[i : i + 2]
            (event,) = [e for e in events[chair] if base + lo <= e[0] < base + hi]
            a, p, d, v = event
            # A capital holds to the next three in the pulse.
            if source.isupper():
                d = 30.68 - (a - base)
            elif i == 4:
                d = min(d, 29.25 - (a - base))
            elif i in (0, 1) and source == "u":
                d = min(d, (7.21, 11.5)[i] - (a - base))
            moved.add((chair, a))
            # At the first lamps, begin on the bridge of the horn
            # note. Come off the brass as the reed takes its weight.
            if source == "u":
                for j, (t, n, l, w) in enumerate(events["breath"]):
                    if n == p and t < a < t + l:
                        end = max(t + 2.18, a + 0.16)
                        events["breath"][j] = (t, n, end - t, w)
                        last = a + d
                        a = end - 0.16
                        d = max(1.85, last - a)
            # It takes the tunnel wall a beat to send the last B
            # back. Wait for that B before playing C, and let the
            # echo of C finish before bringing the B home.
            if cell in (15, 16) and i in (3, 4):
                other = "B2" if i == 3 else "C3"
                ref = next(
                    t + l
                    for t, n, l, _ in events["streak"]
                    if n == other and base + 14 < t < base + 21
                )
                a = ref + 0.3
                # Let C sing over the rail. Take only the first
                # part of the returning B, leave the rest to glass.
                d = 2.83 if i == 3 else 4.48
            # Sink the lamp between the two B's. Come back up on
            # the way out. Let the high horn keep the whole E.
            if cell in (15, 16, 17, 18):
                v *= (0.89, 0.72, 0.81, 0.94, 0.83)[i]
            # The high B breaks through again half way up. At the
            # top leave the space of a breath before the brass D.
            if cell == 27 and i == 4:
                d = 4.2
            if 25 <= cell <= 28 and i == 3:
                v *= 0.86
            events["lamp"].append((a, p, d, v * (1.04 if chair == "upper" else 0.96)))
    # Leave the two B's clear of the low reed's release.
    for chair in ("upper", "breath"):
        events[chair] = [e for e in events[chair] if (chair, e[0]) not in moved]
    for i, (a, p, d, v) in enumerate(events["upper"]):
        if 800 < a < 812 and p == "G3":
            # Leave a sixteenth between G and the F sharp below.
            (reply,) = [t for t, n, _, _ in events["lamp"] if n == "F#3" and 812 < t < 816]
            events["upper"][i] = (a, p, reply - 1 - a, v)
    for i, (a, p, d, v) in enumerate(events["lamp"]):
        next_at = min((t for t, _, _, _ in events["lamp"] + events["breath"] if t > a), default=END)
        events["lamp"][i] = (a, p, min(d, next_at - a - 0.59), v)


# Peel one long note from the upholstery. In the first four
# windows it follows the wiper, streak and reed. As daylight
# comes in it gets there early. At the high B keep the G in
# the seat, but clear the B below it. Let the reed take over
# that G from the floor of the chord.
LIFT = {
    # pair: seat, lifted start, key up, strength
    9: ("E3", 16.02, 21.03, 0.45),
    10: ("E3", 12.8, 21.03, 0.51),
    11: ("G3", 12.8, 21.03, 0.56),
    12: ("G3", 12.8, 28.02, 0.61),
    25: ("E3", 0.33, 10.10, 0.65),
    26: ("E3", 0.33, 8.08, 0.64),
    27: ("B3", 0, 0, 0),
    28: ("B3", 0, 0, 0),
}


def lighter(events):
    lifted = []
    for i, (a, chord, d, v) in enumerate(events["velour"]):
        pair = int(a // 40)
        if pair not in LIFT:
            continue
        note, enter, off, level = LIFT[pair]
        voices = chord.split(",")
        voices.remove(note)
        events["velour"][i] = (a, ",".join(voices), d, v)
        if level:
            lifted.append((40 * pair + enter, note, off - enter, level))
    # Lengthen those two E's, don't strike them twice.
    events["upper"] = [
        e for e in events["upper"] if not (e[1] == "E3" and int(e[0] // 40) in (25, 26))
    ]
    events["upper"].extend(lifted)
    events["upper"].sort()


def sweep(events):
    """Close the space from the sweep to the rail. Open it in reverse."""

    def end(chair, cell, pitch, start, until):
        rows = events[chair]
        (i,) = [
            i
            for i, (t, p, _, _) in enumerate(rows)
            if abs(t - 40 * cell - start) < 1e-6 and p == pitch
        ]
        t, p, _, v = rows[i]
        rows[i] = (t, p, 40 * cell + until - t, v)

    # Keep the very first B short. Let the answering C run a little
    # farther each time. Then let B reach the C on the rail.
    for cell, until in ((5, 37.47), (7, 38.96), (9, 39.86)):
        end("wiper", cell, "C4", 34.18, until)
    for cell, until in ((9, 26.14), (11, 26.19), (13, 26.19)):
        end("wiper", cell, "B3", 22.18, until)

    # The strike stays on the same beat. The B before it takes
    # another beat of the tunnel, then runs right up to it.
    for cell, gap in ((15, 4), (16, 2), (17, 0), (18, 0)):
        end("wiper", cell, "B3", 2.18, 12.29 - gap)
    # Give the B to the G on the return stroke, a shade before the rail.
    end("wiper", 20, "B3", 14.18, 22.18)
    end("wiper", 22, "B3", 14.18, 20.26)
    # Make room for the single high B in the chord.
    for i, (a, chord, d, v) in enumerate(events["velour"]):
        if int(a // 40) in (7, 18, 19, 20, 23):
            notes = chord.split(",")
            notes.remove("B3")
            events["velour"][i] = (a, ",".join(notes), d, v)

    # Two C's at dawn. The next B comes the other way,
    # from the rail to the brass. Next time there is no rail at all.
    end("wiper", 30, "C4", 22.18, 28.14)
    end("rail", 30, "B3", 32.42, 34.18)
    end("wiper", 30, "B3", 34.18, 37.30)
    end("wiper", 31, "B3", 34.18, 37.47)


def first_light(events):
    """The brass note on the bottom grows an upside-down answer."""

    def move(k, start, old, a, p, z):
        row = events[k]
        (r,) = [r for r in row if abs(r[0] - 1000 - start) < 1e-5 and r[1] == old]
        row.remove(r)
        row.append((1000 + a, p, z - a, r[3]))

    # Start with the tap on the rail. Let the air take it an octave
    # higher. Next time it gets there two sixteenths earlier.
    move("pane", 19.27, "G3", 19.27, "G3", 22.11)
    move("breath", 22.11, "G3", 22.11, "G3", 26.11)
    move("rail", 22.26, "G3", 26.11, "G3", 28.06)
    move("vapour", 28.06, "G4", 28.06, "G4", 32.42)
    move("rail", 28.14, "D4", 32.42, "E4", 36.16)
    move("rail", 32.42, "B3", 36.16, "D4", 39.68)
    move("rail", 36.16, "E4", 40.33, "B3", 44.05)
    move("breath", 60.18, "G3", 60.18, "G3", 64.32)
    move("streak", 64.32, "G3", 64.32, "G3", 66.24)
    move("vapour", 66.24, "A4", 66.24, "G4", 68.14)
    move("rail", 76.16, "G4", 76.16, "B3", 79.68)

    # Keep Lamp in place. On this turn the mallet gets there first
    # and the air sings the E. Don't strike a second E underneath.
    events["rail"].extend(
        [(1104.21, "G4", 3.85, 0.52), (1112.42, "D4", 2.58, 0.49), (1116.16, "B3", 3.52, 0.54)]
    )
    move("vapour", 108.06, "A4", 108.06, "E4", 112.42)
    move("pane", 137.34, "G3", 137.34, "G3", 140.18)
    move("breath", 140.18, "G3", 140.18, "G3", 142.26)
    move("rail", 142.26, "G4", 142.26, "G4", 146.24)
    move("vapour", 146.24, "G4", 146.24, "G4", 148.14)


def two_stops(events):
    """One little run passed from the glass to the rail and back again."""

    def give(k, cell, p, old, start, end):
        row = events[k]
        edge = 40 * cell
        (r,) = [r for r in row if r[1] == p and abs(r[0] - edge - old) < 1e-6]
        row.remove(r)
        row.append((edge + start, p, end - start, r[3]))

    # Give the end of each note to the streak of light in the window.
    # First E B C F sharp, then start again, a little nearer the glass.
    for cell in (9, 10):
        give(
            "breath",
            cell,
            "E3",
            8.08 if cell == 9 else 8.13,
            8.08 if cell == 9 else 8.13,
            10.26 if cell == 9 else 10.31,
        )
    give("breath", 9, "B2", 12.22, 12.22, 14.40)
    give("lamp", 9, "C3", 16.06, 16.06, 18.24)
    give("lamp", 9, "F#3", 22.11, 22.11, 24.29)
    give("lamp", 10, "B2", 12.19, 12.19, 14.37)
    give("lamp", 10, "C3", 16.33, 16.33, 18.51)

    # The same game an octave up. One drop opens the B and a second
    # one closes it. Now the mallet opens the E and a drop closes it.
    give("drops", 10, "B3", 26.18, 25.45, 26.43)
    give("drops", 10, "B3", 30.18, 29.45, 30.22)
    give("rail", 10, "E4", 30.22, 30.22, 34.18)

    # At dawn run the E all the way into D. Leave the gap before B.
    for cell in (26, 28):
        give("rail", cell, "E4", 28.14, 28.14, 32.42)

    # Let the low G last through the tap, first to the high G,
    # then until that high G comes down to E.
    give("breath", 25, "G3", 22.11, 22.11, 28.06)
    give("breath", 26, "G3", 20.18, 20.18, 28.14)


def last_letter(events):
    """Close up the space beneath the four notes as the top line loses its last letter."""

    def move(key, turn, old, on, off):
        row = events[key]
        edge = 40 * turn
        (note,) = [r for r in row if r[1] == "B2" and abs(r[0] - edge - old) < 1e-6]
        row.remove(note)
        row.append((edge + on, "B2", off - on, note[3]))

    # The wiper comes in closer overhead. Let the two low Bs meet
    # too: a little space, half that space, no space. On the fourth
    # turn the pane already leans into the lamp. Leave that one alone.
    move("lamp", 16, 12.19, 12.19, 15.88)
    move("lamp", 17, 12.22, 12.22, 14.40)

    # B C B E. When E drops out, change hands on the last mallet lift.
    # B C. Change hands on the wiper instead. Let its B lead the empty bar.
    for turn, on, streak, change, end in (
        (16, 23.95, 24.32, 25.45, 30.23),
        (17, 21.54, 24.29, 22.18, 30.20),
    ):
        move("lamp", turn, on, on, change)
        move("streak", turn, streak, change, end)


def pale_strip(events):
    """Take the end of the E from the window. Give it back to the street."""

    def lift(chair, at):
        row = events[chair]
        (note,) = [n for n in row if n[1] == "E3" and abs(n[0] - at) < 1e-6]
        row.remove(note)
        return note[3]

    # A sixteenth is 150 ms. The first time, the window and lamp
    # overlap by .32 of a step. Use that much time as the unit.
    # Let the E change hands while the C overhead gets shorter.
    for i, on in enumerate((13.22, 13.49, 13.26, 13.49)):
        start = (19 + i) * 40 + on
        end = start + 3.16
        share = 0.32 * (1 if i == 0 else i + 1)
        seam = end - share
        left = lift("pane", start)
        if i == 0:
            right = lift("lamp", seam)
            end = seam + 4.2
        else:
            right = 0.53
        events["pane"].append((start, "E3", seam - start, left))
        events["lamp"].append((seam, "E3", end - seam, right))

    # Hold the last duration in the hand. Now let the reflection
    # finish the E as the B beneath it gives way to C.
    start = 23 * 40 + 10.10
    left = lift("lamp", start)
    right = lift("streak", start + 0.16)
    events["lamp"].append((start, "E3", share, left))
    events["streak"].append((start + share, "E3", 2.48 - share, right))


# Two fingers moving up the same strip of spring steel. A quiet wooden
# body underneath. The nail leaves the high, sharp fifth behind almost
# immediately. The elbow of the phrase is the gap between the two fingers.
def short_side():
    fold = patch(
        [
            {
                "name": "leaf",
                "wave": "triangle",
                "ratio": 2.988,
                "level": path("-31dB", "env.nail", 17),
            },
            {"wave": "sine", "pm": [{"from": "leaf", "depth": path(0.03, "env.nail", 0.55)}]},
            {"wave": "triangle", "ratio": 0.996, "level": "-11dB"},
            {"wave": "sine", "ratio": 5.17, "level": path("-41dB", "env.nail", 18)},
            {"type": "noise", "color": "pink", "level": path("-54dB", "env.nail", 18)},
        ],
        amp("10ms", "306ms", 0.10, "121ms"),
        ["hp cutoff=107", "lp cutoff=3700"],
        env={"nail": amp("4ms", "93ms", 0, "32ms")},
        pitch=path(0, "env.nail", 0.22),
    )
    # A cuff brushing the head. The weight drops before the long scuff ends.
    cuff = patch(
        [
            {"wave": "sine", "level": "-5dB"},
            {"wave": "sine", "ratio": 1.598, "level": path("-26dB", "env.pat", 16)},
            {"wave": "sine", "ratio": 2.133, "level": "-21dB"},
            {"type": "noise", "color": "pink", "level": path("-6dB", "env.pat", -6)},
            {"type": "noise", "level": path("-23dB", "env.pat", 13)},
        ],
        amp("4ms", "165ms", 0.01, "59ms"),
        ["hp cutoff=127", "lp cutoff=4600"],
        env={"pat": amp("2ms", "59ms", 0, "30ms")},
        pitch=path(0, "env.pat", 2.45),
    )
    return {
        "fold": (fold, -13.6, 0.09, -13, ["tape drive=.12 warmth=.41"]),
        "cuff": (cuff, -12.8, -0.14, -16, ["tape drive=.084 warmth=.46"]),
    }


def short_turn(events):
    # A two-bar phrase. Let the heel find the short side before the
    # wiper gets there. Don't add a second kick pattern under the first.
    def touch(name, b, p, d, v):
        events[name].append((4 * b, p, 4 * d, v))

    for part in ("wheel", "hush", "drops"):
        events[part] = [
            r
            for r in events[part]
            if not (60 <= r[0] / 4 < 150 or 230 <= r[0] / 4 < 310 or r[0] / 4 >= 330)
        ]
    # First see only the end of the B C sweep, then the other two notes.
    for n in range(3, 6):
        for i, p in enumerate(("A3", "E3", "B3", "C4")):
            if i >= 6 - n:
                touch("fold", 10 * n + (1.018, 3.04, 6.016, 8.06)[i], p, 0.52, 0.51 + 0.024 * n)
        for t in (4.038, 9.036):
            touch("cuff", 10 * n + t, "D3", 0.27, 0.50)
    for bar in [*range(12, 30), *range(46, 62)]:
        n, j = divmod(bar, 2)
        a = 5 * bar
        # Two steps, three steps, and the reverse. Reset after each
        # pair, except where the shape keeps going through the hinge.
        pivot = (
            2
            if bar in (13, 15, 16, 17, 18, 20, 22, 24, 26, 28, 47, 49, 50, 51, 52, 54, 56, 58, 60)
            else 3
        )
        fast = 18 <= bar < 28 or 50 <= bar < 60
        touch("wheel", a + 0.0175, "G1", 0.64, 0.84)
        touch("wheel", a + pivot + 0.0225, "G1", 0.58, 0.67)
        # One sweep divided by the hand. Lean and Swing put their
        # second finger on opposite sides of the bar line.
        tuck = 1 if pivot == 2 else 2
        for k in (tuck, 4):
            touch("cuff", a + k + (0.021 if j else 0.032), "D3", 0.27, 0.74 if k == 4 else 0.69)
            if fast and k == 4:
                touch("cuff", a + 4.783, "A3", 0.14, 0.32 if j else 0.44)
        if fast:
            touch("wheel", a + pivot + 0.807, "D2", 0.27, 0.38)
            touch("hush", a + tuck + 0.535, "sh", 0.2, 0.47)
            if j:
                touch("hush", a + 3.53, "s", 0.19, 0.42)
        if bar in (27, 29, 59, 61):
            continue
        for k in (0, pivot):
            if n >= 25 and k == 0:
                continue
            at = a + k + 0.545
            if all(abs(t / 4 - at) > 0.14 for t, *_ in events["wiper"]):
                touch("drops", at, "E4", 0.19, 0.56)
    # Keep the five-note breath in front. The short side gathers into
    # three widely spaced strides on the far side of the tunnel. Only
    # the leaf crosses the five; the foot continues to count 3+2.
    for i in range(6):
        pitches = ("G3", "F#3", "E3") if i < 4 else ("E3", "B3", "C4")
        for j, p in enumerate(pitches):
            touch(
                "fold",
                200 + 5 * i + round(j * 5 / 3, 7),
                p,
                (0.67, 0.51, 0.83)[j],
                (0.59, 0.49, 0.53)[j],
            )
    for n in [*range(6, 15), *range(23, 31)]:
        pitches = ("A3", "E3", "B3", "C4")
        if 11 <= n <= 14:
            pitches = ("A3", "G3", "B3", "C4")
        if 25 <= n <= 28:
            pitches = ("G3", "D3", "B2", "E3")
        for j in range(2):
            # B to C and back. At dawn the D finds the low G on the
            # way back to the high one. Give up a note for each of the
            # last two turns as the first mallet phrase returns.
            pair = pitches[2 * j : 2 * j + 2]
            quick = (j == 0) == LEAN
            active = 9 <= n < 14 or 25 <= n < 29
            if quick and active:
                places = (0.535, 1.025, 2.536, 3.052, 3.79)
                notes = (*pair, pair[0], pair[1], pitches[(2 * j + 2) % 4])
            elif quick:
                places = (0.535, 1.037, 3.044)
                notes = (*pair, pair[0])
            else:
                places = (0.535, 2.536)
                notes = pair
            for i, (t, p) in enumerate(zip(places, notes, strict=True)):
                if n in (14, 29, 30) and (i > 1 or (j and n == 30)):
                    continue
                touch(
                    "fold",
                    10 * n + 5 * j + t,
                    p,
                    (0.346, 0.57, 0.337, 0.42, 0.29)[i],
                    (0.70, 0.61, 0.62, 0.65, 0.47)[i],
                )
    # Two bare fives. After that last F sharp keep the pulse in
    # the hand alone. 112 will be the dotted beat of the next tune.
    for i, v in enumerate((0.71, 0.45, 0.53, 0.63, 0.48, 0.69, 0.49, 0.57, 0.58, 0.54)):
        touch("cuff", 330 + i, "D3" if i not in (4, 9) else "A3", 0.247, v)
    for i in (0, 2, 5, 7):
        touch("fold", 330 + i, ("A3", "E3", "C3", "F#3")[(0, 2, 5, 7).index(i)], 0.77, 0.55)
    last = max(events["breath"])
    assert last[1] == "F#3"
    events["breath"].remove(last)
    events["breath"].append((last[0], last[1], 4 * 339.64 - last[0], last[3]))


def bell_pull(events):
    # First the cloth taps A. Take that last tap away and give its place
    # to the leaf. One note every two bars makes the long A E B C sweep.
    # On the way home, turn the three even strides in the tunnel upside
    # down at E. Let the drummer finish the fast bar instead of the leaf.
    def strike(part, b, pitch, length, weight):
        events[part].append((4 * b, pitch, 4 * length, weight))

    def lift(part, b):
        (row,) = [r for r in events[part] if abs(r[0] / 4 - b) < 0.00001]
        events[part].remove(row)
        return row

    # Give the first two bars in full. Thereafter let the backbeat breathe
    # in as the steel pulls, out as the hand returns to the drum skin.
    for away, start, tune in (
        (True, 100, ("A3", "E3", "B3", "C4")),
        (False, 250, ("G3", "F#3", "E3", "F#3", "G3")),
    ):
        for i, pitch in enumerate(tune):
            a = start + 10 * i
            middle = i == 2
            height = (0.62, 0.66, 0.70, 0.59, 0.54)[i]
            # The same finger either reaches into beat five or waits
            # for the last sixteenth and keeps ringing over the barline.
            offset = (4.277, 4.286, 4.269, 4.261, 4.274)[i] if EARLY_LEAF else 4.783
            lift("cuff", a + 4.783)
            strike("fold", a + offset, pitch, 0.62 if not middle else 0.684, height)
            lift("cuff", a + 1.032)
            strike("cuff", a + (1.028 if away else 1.019), "D3", 0.31, 1.28 - height)
            lift("cuff", a + 4.032)
            strike("cuff", a + 4.016, "D3", 0.166, 0.50 if middle else 0.57)

            # Return the little skip to the other hand. Keep B C on the
            # front of the bar. Where both hands would strike together
            # (256), leave the E to the plucked leaf alone.
            if not away and i == 0:
                lift("cuff", a + 6.021)
            else:
                lift("cuff", a + 7.021)
                strike("cuff", a + 7.028, "D3", 0.21, 0.60 if middle else 0.65)
            if a < 290:
                lift("fold", a + 7.536)
                lift("hush", a + (6.535 if a == 250 else 7.535))
                strike("cuff", a + 7.541, "A3" if away else "B2", 0.18, height - 0.12)
                # The leaf plays the last short note a little longer,
                # trailing off as it hands the beat to the quiet tap.
                _, p, _, _ = lift("fold", a + 8.79)
                strike("fold", a + 8.753, p, 0.39, height - 0.055)
            lift("cuff", a + 9.021)
            lift("cuff", a + 9.783)
            strike("cuff", a + 9.034, "D3", 0.29, (0.64, 0.72, 0.69, 0.60, 0.52)[i])
            if i + 1 < len(tune):
                strike("hush", a + 9.767, "sh", 0.13, 0.33 if middle else 0.40)

    # Just once, damp G before the lone B in the glass. The hand must
    # already be clear of the skin by the time the next breath arrives.
    _, p, _, v = lift("wheel", 318.0175)
    strike("wheel", 318.0175, p, 0.3725, v)


def upstairs(events):
    # A pair of windows per beat. Start with two pairs on the lower
    # deck, then light the whole row. In the last bar remember 3 + 2.
    def put(k, beat, p, length, level):
        events[k].append((beat * 4, p, length * 4, level))

    def dim(k, a, b):
        events[k] = [r for r in events[k] if not a <= r[0] / 4 < b]

    for part in ("axle", "cord", "wheel", "cuff", "drops", "hush", "streak"):
        dim(part, 250, 290)
    for a in (250, 260, 270, 280):
        # The steel keeps the long G F# E F# G. Drop its little echoes
        # where the bass is taking a turn and the right hand is busy.
        dim("fold", a + 5, a + 6)
        dim("fold", a + 8, a + 8.5)
        dim("pane", a + 7, a + 9)
        dim("lamp", a + 3.5, a + 5)
    for i, line in enumerate(
        (
            ("C2", "D2", "E2", "F#2", "G2"),
            ("C2", "D2", "E2", "G2", "F#2"),
            ("E2", "F#2", "G2", "A2", "B2"),
            ("E2", "F#2", "G2", "B2", "A2"),
        )
    ):
        a = 250 + i * 10
        # Hand the low line to the pluck as it climbs the stairs.
        # Let the last two steps lean into the brush or follow it.
        put("axle", a + 0.1425, line[0], 1.89, 0.73)
        put("axle", a + 2.305, line[1], 1.36, 0.57)
        put("cord", a + 4.62, line[2], 1.02, 0.66)
        for j, t in enumerate((6.3275, 8.325)):
            put(
                "cord",
                a + t + (0 if LEAD else 0.375),
                line[3 + j],
                (1.27, 1.09)[j],
                (0.63, 0.70)[j],
            )
        for bar in (0, 1):
            b = a + bar * 5
            old = i == 3 and bar == 1
            # One alternating hand and foot line, never five kicks in a row.
            for slot in range(5):
                foot = slot in ((0, 3) if old else (0, 2))
                strong = slot == 0
                if foot:
                    put(
                        "wheel",
                        b + slot + (0.0175 if strong else 0.0225),
                        "G1",
                        0.56,
                        0.81 if strong else 0.64,
                    )
                else:
                    put(
                        "cuff",
                        b + slot + (0.019 if slot == 1 else 0.03),
                        "D3",
                        0.18,
                        (0.0, 0.68, 0.46, 0.43, 0.59)[slot],
                    )
                if old:
                    if slot in (0, 3):
                        put("hush", b + slot + 0.53, "s", 0.22, 0.49)
                    continue
                # The leaf owns the first and third offbeats on the way up.
                # Let the last one ring alone at the top of the stairs.
                if not bar and slot in (0, 2, 4):
                    continue
                if i == 0 and slot in (1, 3):
                    continue
                if bar and slot in (1, 3):
                    put(
                        "cuff",
                        b + slot + (0.528 if slot == 1 else 0.538),
                        "A3",
                        0.16,
                        0.48 + i * 0.034,
                    )
                else:
                    put(
                        "hush",
                        b + slot + (0.532, 0.554, 0.521, 0.546, 0.526)[slot],
                        "sh",
                        0.16,
                        0.36 + i * 0.024,
                    )
        if i < 3:
            put("wheel", a + 7.805, "D2", 0.23, 0.37)
    # At the first B let the moving pane speak by itself. The little
    # C comes back late. Leave the final ten taps exactly as they were.
    for part in ("fold", "cord", "rail"):
        dim(part, 295.5, 296.5)
    put("fold", 296.2975, "C4", 0.41, 0.54)
    dim("pane", 294.75, 295.5)
    dim("vapour", 294, 295)
    dim("wheel", 295, 296)
    put("wheel", 295.0175, "G1", 0.206, 0.58)
    # Shorten the last exhalation before the B comes back in the glass.
    dim("breath", 315, 316)
    put("breath", 315.5275, "F#3", 1.28, 0.70)
    dim("wheel", 318, 319)
    put("wheel", 318.0175, "G1", 0.201, 0.49)
    dim("wiper", 318, 319)
    put("wiper", 318.545, "B3", 0.69, 0.504)


def before_the_bend(events):
    # Listen for the three falling lamps before the wheel comes back.
    # Start with one, then two, then make the full fall in the gap
    # between the two C's. The pluck takes a breath before the brush.
    def play(chair, b, note, d, level):
        events[chair].append((4 * b, note, 4 * d, level))

    def clear(chair, lo, hi):
        events[chair] = [r for r in events[chair] if not lo <= r[0] / 4 < hi]

    play("cord", 175.9825, "G2", 1.26, 0.50)
    play("cord", 180.715, "G2", 1.22, 0.54)
    play("cord", 182.39, "F#2", 0.78, 0.47)
    # Make room for the low string rather than doubling the descending
    # figure in every voice. Let the bent reed carry the top of the line.
    clear("streak", 184, 190)
    clear("upper", 184, 190)
    for chair in ("axle", "cord", "wheel", "hush", "drops", "fold", "pane"):
        clear(chair, 190, 220)
    play("axle", 192.205, "A1", 0.62, 0.39)
    play("axle", 197.245, "D2", 0.54, 0.45)
    play("axle", 207.2275, "A1", 0.52, 0.44)
    # In the second half of the ramp play the same fall in half the
    # time. The elbow of the phrase now catches a different drum.
    for i, line in enumerate(
        (
            ("G2", "F#2", "E2"),
            ("G2", "F#2", "E2"),
            ("B2", "A2", "G2"),
            ("G2", "F#2", "E2", "B2", "A2", "G2"),
            ("G2", "F#2", "E2"),
            ("B2", "A2", "G2", "G2", "F#2", "E2"),
            ("G2", "F#2", "E2", "E2", "F#2", "G2"),
        )
    ):
        a = 185 + 5 * i
        rate = len(line) // 3
        for j, note in enumerate(line):
            slot = j % 3
            t = (0.1225, 1.7925, 3.3925)[slot]
            if TUCK and slot == 2:
                t -= 0.33
            play(
                "cord",
                a + (5 * (j // 3) + t) / rate,
                note,
                (1.02, 0.72, 1.19)[slot] / rate,
                (0.57, 0.47, 0.63)[slot] + 0.013 * i - 0.04 * (j // 3),
            )
        if i == 0:
            continue
        # Two feet over three notes, then increasingly quick hands.
        play("wheel", a + 0.0175, "G1", 0.42, (0, 0.55, 0.62, 0.73, 0.66, 0.77, 0.83)[i])
        play("wheel", a + 3.0225, "G1", 0.35, (0, 0.39, 0.46, 0.54, 0.48, 0.64, 0.69)[i])
        play("hush", a + 2.035, "s", 0.19, 0.29 + 0.034 * i)
        if i >= 2:
            play("hush", a + 4.53, "sh", 0.17, 0.35 + 0.018 * i)
        if i >= 3:
            play("cuff", a + 1.035, "D3", 0.17, 0.36 + 0.025 * i)
            play("cuff", a + 4.015, "D3", 0.16, 0.31 + 0.021 * i)
        if i >= 5:
            play("hush", a + 1.5525, "sh", 0.16, 0.40)
            play("cuff", a + 3.5575, "A3", 0.14, 0.38 if i == 5 else 0.46)
            play("drops", a + 2.5225, "E4", 0.13, 0.32)
    # The upper answer unfolds while the string takes the quick notes.
    for t, note, length, weight in (
        (196.31, "G3", 1.08, 0.52),
        (198.08, "F#3", 0.78, 0.46),
        (199.545, "E3", 1.44, 0.57),
        (201.85, "B3", 0.78, 0.47),
        (204.2825, "A3", 0.52, 0.57),
        (205.15, "G3", 1.14, 0.62),
        (206.82, "F#3", 0.81, 0.51),
        (208.42, "E3", 1.22, 0.60),
        (210.145, "G3", 2.32, 0.59),
        (212.84, "F#3", 1.46, 0.50),
        (215.06, "E3", 1.81, 0.65),
        (217.08, "F#3", 0.72, 0.49),
        (218.5525, "G3", 0.82, 0.55),
    ):
        play("fold", t, note, length, weight)


def compose():
    events = defaultdict(list)
    n = 0
    for part, bars in FORM:
        for j in range(bars // 2):
            start = n * 40

            def play(chair, slot, note, length, weight, start=start):
                events[chair].append((start + slot, note, length, weight))

            base, fifth, bed = ROAD[TRIP[n]]
            # Thin four held chords around the long bass notes.
            # No change to the harmonic rhythm.
            bed = {4: "B3,E4", 19: "B3,E4", 21: "E4", 22: "F#3,E4"}.get(n, bed)
            through = part == "tunnel"
            opening = part == "glass"
            leaving = part == "last"
            end = n == len(TRIP) - 1
            up = part in ("passing", "bridge", "dawn")
            # 3+2 then a held note against the next 3. The digital image
            # swells a dotted eighth ahead, meeting the horn at full height.
            # Read the last four notes of the breath backwards and up an
            # octave, one more at a time. Across Passing the taps move
            # forward until the lip goes quiet and the rail keeps time.
            count = {
                4: 1,
                6: 2,
                8: 3,
                9: 2,
                10: 4,
                11: 3,
                12: 4,
                13: 2,
                14: 4,
                15: 4,
                16: 3,
                17: 2,
                18: 1,
                20: 2,
                22: 3,
                24: 4,
                29: 4,
                30: 3,
                31: 2,
                32: 1,
            }.get(n, 0)
            row_wet = WIPE.get(n, ())
            catching = n < 19 or n >= 29
            positions = (0, 3, 5, 8)
            wet = dict(
                zip(
                    positions[4 - len(row_wet) :] if catching else positions[: len(row_wet)],
                    row_wet,
                    strict=True,
                )
            )
            # A single note at a time before the first pair. Later
            # let the drops carry the middle while the rail is busy.
            # As the rail thins out the horn can fill a beat again.
            if n == 5:
                wet = {8: "C4"}
            if n == 14 or n in (15, 16):
                wet.pop(5)
            if through:
                wet.pop(3)
            if n == 29:
                wet.pop(8)
            for k, p in wet.items():
                # Give the narrow rocking interval more time on every
                # trip through the tunnel, then let the sweep run down.
                dur = 2.13 if k in (0, 5) else 1.68
                if through:
                    dur = (2.8, 4.48, 6.32, 8.56)[j] * (1 if k in (0, 5) else 0.49)
                elif 19 <= n <= 24:
                    dur = (8.33, 7.49, 5.76, 4.2, 2.96, 2.06)[j] * (1 if k in (0, 5) else 0.68)
                if n == 30 and k == 8:
                    # The previous B caught the low string. Leave this
                    # one and the last one to the sweep alone.
                    assert p == "B3"
                play(
                    "wiper",
                    k * 4 + 2.18,
                    p,
                    dur,
                    (0.68 if k in (0, 5) else 0.56) * (0.90 if n < 9 or leaving else 1),
                )
            if not end and n not in (15, 16, 17):
                play(
                    "velour",
                    0.33,
                    bed,
                    20.7 if count else 32.9,
                    0.52 if through or opening else 0.74,
                )
            notes = ["A2", "E3", "B2", "C3", "F#3"]
            if part == "passing" and j >= 2:
                notes[1] = "G3"
                notes[4] = "E3"
            if through:
                notes = ["A2", "E3", "B2", "C3", "B2"]
            if part == "bridge" and j < 4:
                notes = ["A2", "G3", "F#3", "E3", "B2"]
            if part == "dawn" and j < 4:
                notes = ["A2", "E3", "B2", "D3", "G3"]
            # The exhale opens out, then contracts before the same five beats.
            if part == "pools" and j in (1, 2, 5):
                notes[4] = "E3" if j == 1 else "D3" if j == 2 else "G3"
            starts = (0.14, 8.08, 12.22, 16.06, 22.11)
            lengths = (6.8, 3.41, 3.24, 4.2, 8.13)
            if j % 2:
                starts = (0.31, 8.13, 12.19, 16.33, 20.18)
                lengths = (4.68, 3.65, 2.88, 3.3, 11.08)
            if j % 3 == 2 and not through:
                starts = (0.27, 8.16, 12.04, 16.1, 24.11)
                lengths = (7.06, 2.69, 3.17, 6.75, 5.06)
            if end:
                starts = (0.14, 12.03, 16.02, 20.14, 28.01)
                lengths = (9.4, 3.42, 3.27, 3.16, 7.16)
            # A half remembered F sharp for the mallet on 04.
            if count:
                # F sharp C B E at first, then follow the changing last
                # note. Leave the horn's fifth attack to the struck note.
                row = [pitch[0:-1] + str(int(pitch[-1]) + 1) for pitch in notes[:0:-1]]
                slots = (22.26, 28.14, 32.42, 36.16)
                if 10 <= n <= 17:
                    slots = (20.33, 26.19, 30.43, 34.22) if n % 2 else (16.33, 22.19, 26.43, 30.22)
                if through:
                    row = ["B3", "C4", "B3", "E4"]
                    slots = (12.29, 18.32, 22.43, 26.26)
                for i in range(count):
                    play(
                        "rail",
                        slots[i],
                        row[i],
                        (4.83, 3.26, 3.02, 4.92)[i],
                        (0.83, 0.63, 0.55, 0.72)[i] * (0.74 if leaving else 1),
                    )
            # A new reflection gathers at the back of the phrase. The second
            # bar gradually gives up its little echo to the next breath.
            if n in (3, 5, 7, 9, 11, 13) and len(wet) < 3:
                play("upper", starts[4] + 1.35, notes[4], 6.4, 0.43 + 0.024 * n)
                if n >= 7:
                    play("upper", 32.45, notes[3], 5.53, 0.51)
            if through:
                # Move the high air to the holes the horn leaves. In the
                # second pair the two voices exchange the end of the line.
                play("upper", starts[1] - 0.57, notes[1], 7.05, 0.79)
                play("upper", starts[4] - 0.57, notes[4], 6.58, 0.64)
                if j == 2:
                    play("upper", 30.25, "C3" if j == 2 else "E3", 7.57, 0.75)
            exchange = 25 <= n <= 28
            # A final turn of the mallet line under the opening in the
            # glass. Complete the G D B E answer; let the G hang for a
            # full breath, then reach back to the F sharp of the first call.
            if n in (25, 26, 28):
                turn = {
                    25: ("G3", "D4", "B3", "E4"),
                    26: ("A3", "E4", "D4", "G4"),
                    28: ("G4", "E4", "D4", "B3"),
                }[n]
                for i, (at, pitch) in enumerate(
                    zip((22.26, 28.14, 32.42, 36.16), turn, strict=True)
                ):
                    play(
                        "rail", at, pitch, (4.59, 3.72, 2.58, 3.52)[i], (0.65, 0.59, 0.53, 0.68)[i]
                    )
            if exchange:
                # Take the three middle notes into the high reflection.
                # On the third pass let it keep the fifth, too, until the
                # lower answer comes back. Land a little later each time.
                for i in range(1, 5 if n == 27 else 4):
                    play(
                        "upper",
                        starts[i] - 0.74 + 0.21 * (n - 25),
                        notes[i],
                        (3.42, 3.24, 3.64, 6.36)[i - 1],
                        (0.82, 0.61, 0.89, 0.78)[i - 1],
                    )
            elif part in ("bridge", "dawn"):
                # Follow the head of the phrase on the return, leaving the
                # rest of the second bar to Vapour. Let the line float up.
                if n not in (22, 26, 27):
                    play("upper", 0.97, notes[0], 6.12, 0.66 if j % 2 else 0.48)
                if j in (1, 2, 4, 5):
                    play("upper", 8.79, notes[1], 5.27, 0.74 if j == 2 else 0.53)
            if leaving:
                play("upper", starts[4] - 0.65, notes[4], 6.91, 0.66 if not end else 0.39)
            for i, (at, pitch, length, velocity) in enumerate(
                zip(starts, notes, lengths, (0.7, 0.82, 0.62, 0.68, 0.75), strict=True)
            ):
                if through and (i in (1, 4) or (j >= 2 and i == 3)):
                    continue_bore = False
                else:
                    continue_bore = not (up and j % 3 == 2 and i == 0)
                if exchange and (i in (1, 2, 3) or (n == 27 and i == 4)):
                    continue_bore = False
                if count >= 3 and i == 4 and not through:
                    continue_bore = False
                if continue_bore:
                    play(
                        "breath",
                        at,
                        pitch,
                        length,
                        velocity
                        * (
                            (0.76, 1.08, 0.92, 0.83, 1.09)[i]
                            if j % 2
                            else 0.82
                            if n == 0
                            else 0.77
                            if end and i == 4
                            else 1
                        ),
                    )
                if n or i:
                    weight = (0.84 if through else 0.73 if up else 0.49) * (0.85 if i == 0 else 1)
                    late = lag(n, i)
                    if late is None:
                        play("pane", at - 2.84, pitch, 3.16, weight)
                    else:
                        # Make the B in the growing reflection a short
                        # pickup, not a second line under the horn's C.
                        short = n <= 14 and i == 2 and pitch == "B2"
                        play(
                            "streak",
                            at + late,
                            pitch,
                            1.36 if short else (4.95, 2.32, 2.25, 3.18, 5.91)[i],
                            weight * (0.78 if short else 1.12 if not up and not through else 0.94),
                        )
            # The fifth note is reflected up a second time, then folded back.
            if not count and (up or (part == "pools" and j >= 3)) and n not in (7, 9, 11, 13):
                play("pane", 29.12, notes[3], 3.63, 0.47)
                if up and j % 2:
                    play("pane", 34.24, notes[2], 2.58, 0.43)
            if n == 27:
                play("breath", 31.18, "D3", 3.27, 0.57)
                play("breath", 35.09, "B2", 3.01, 0.55)
            elif not count and (up or part == "pools") and j % 3 == 2:
                play("breath", 31.18, notes[3], 3.27, 0.48)
                play("breath", 35.09, notes[2], 3.01, 0.44)
            # The gaps between phrases are one long rising line. Begin with
            # the last two notes of the horn in reverse; unravel the interval
            # until a single high A hangs over the original low one.
            if part in ("bridge", "dawn"):
                answer = (
                    ("B3", "E4"),
                    ("B3", "E4"),
                    ("C4", "F#4"),
                    ("E4", "G4"),
                    ("E4", "F#4"),
                    ("B3", "E4"),
                    ("D4", "G4"),
                    ("E4", "A4"),
                    ("E4", "A4"),
                    ("D4", "G4"),
                    ("C4", "E4"),
                    ("B3", "C4"),
                )[n - 19]
                weight = (0.54, 0.64, 0.69, 0.78, 0.64, 0.48, 0.65, 0.76, 0.83, 0.73, 0.64, 0.51)[
                    n - 19
                ]
                if not exchange and n not in (19, 20, 21, 22):
                    play("vapour", 13.1 if j % 2 else 16.21, answer[0], 8.29, weight * 0.76)
                play(
                    "vapour",
                    26.24 if j % 2 else 28.06,
                    answer[1],
                    15.7 if n == 22 else 9.01,
                    weight * (0.54 if n in (25, 26, 28) else 1),
                )
            # The first low note is still the axle. Thin its return
            # only where the cord takes over. Leave the six seconds of
            # glass and the two bars at the end to the old instruments.
            pull = PULL.get(n, {})
            carried = 4 in PULL.get(n - 1, {})
            for place, pitch in pull.items():
                slot = (0, 16.45, 24.39, 32.15, 40.53)[place]
                length = (0, 4.97, 4.35, 5.62, 10.13)[place]
                if n in (19, 21) and place == 4:
                    # Let the C above it go first. The low B catches
                    # the second horn two octaves down on its B.
                    slot, length = 54.18, 4.78
                if n == 29 and place == 1:
                    length = 3.91
                if n == 29 and place == 2:
                    # Find the high B early, then let it go with the horn.
                    slot, length = 22.18, 2.13
                if n == 3 and place == 3:
                    # Let C go before the two horns answer on B.
                    slot, length = 31.17, 1.97
                play(
                    "cord",
                    slot,
                    pitch,
                    length,
                    (0, 0.61, 0.54, 0.64, 0.73)[place]
                    * (0.74 if through else 0.85 if n in (1, 3, 29, 31) else 1),
                )
            if n > 0 and not end and not carried:
                play(
                    "axle",
                    0.57,
                    base,
                    7.7 if through or n in (19, 20) else 10.6 if count else 14.8,
                    0.57 if through or n in (1, 19, 20) else 0.76,
                )
            if n > 0 and not end and not pull:
                if not through and count < 4 and n not in (19, 25, 26, 28):
                    play("axle", 20.55, base, 9.7 if up else 14.1, 0.56 if through else 0.67)
                if up and count < 3 and n not in (19, 20, 21, 25, 26, 28):
                    play("axle", 32.14, fifth, 5.2, 0.56)
            beat = not (through or end or n == 0 or (leaving and j == 1))
            if beat:
                for at in (0, 12, 20, 32):
                    play("wheel", at + 0.07, "G1", 2.97, 0.91 if at % 20 == 0 else 0.73)
                if up and j % 2:
                    play("wheel", 27.13, "D2", 1.8, 0.42)
            if not opening and beat:
                for at in (8, 28):
                    if j % 3 != 2 or at == 8:
                        play(
                            "hush",
                            at + (0.24 if j % 2 else 0.13),
                            "s" if at == 28 or up else "sh",
                            1.05,
                            0.61 if at == 8 else 0.56,
                        )
                    if up and not wet:
                        play("hush", at + 7.31, "sh", 0.72, 0.37)
            if end:
                play("drops", 24.1, "B3", 1, 0.46)
            else:
                for k in range(10):
                    # Give the rain's place to the passing light. Keep
                    # the smaller rebound between these offbeats.
                    reflected = any(
                        abs(t - (start + k * 4 + 2.18)) < 0.2 for t, _, _, _ in events["streak"]
                    )
                    if k in wet or (len(wet) >= 3 and k in (2, 7)):
                        continue
                    if (through or opening or leaving) and k not in (0, 3, 5, 8):
                        continue
                    if not reflected:
                        play(
                            "drops",
                            k * 4 + 2.18,
                            "E4" if k % 5 in (0, 3) else "B3",
                            0.65,
                            (0.67, 0.39, 0.52, 0.59, 0.34)[k % 5],
                        )
                    if up and k in (2, 8):
                        play("drops", k * 4 + 3.23, "C4", 0.4, 0.27)
            n += 1
    passing(events)
    lighter(events)
    sweep(events)
    first_light(events)
    two_stops(events)
    last_letter(events)
    pale_strip(events)
    short_turn(events)
    bell_pull(events)
    upstairs(events)
    before_the_bend(events)
    tracks = []
    for name, (sound, gain, pan, space, fx) in (instruments() | short_side()).items():
        t = {
            "name": name,
            "patch": sound,
            "score": line(events[name]),
            "pan": pan,
            "gain": f"{gain}dB",
            "fx": fx,
        }
        if space is not None:
            t["sends"] = {"outside": f"{space}dB"}
        tracks.append(t)
    return {
        "meta": {
            "title": "Night Bus Window",
            "artist": "chirpers",
            "album": "Swifts at the Lights",
            "year": 2026,
            "track": 3,
        },
        "about": "Five beats between street lamps. A low string falls from G to E, twice as fast as the lamps go by. The drum answers the steel in pairs. At the last two lamps the hand keeps going after the tune lets go.",
        "tempo": [
            {"at": at, "bpm": v, "ramp": i > 0 and v != CLOCK[i - 1][1]}
            for i, (at, v) in enumerate(CLOCK)
        ],
        "meter": "5/4",
        "event_stable": True,
        "tail": "0s",
        "ceiling": "-1.6dB",
        "tracks": tracks,
        "buses": {
            "outside": {
                "fx": [
                    "hp cutoff=201",
                    "reverb kind=hall decay=4.2s predelay=27ms mix=1",
                    "lp cutoff=3970",
                ]
            }
        },
        "master": {
            "auto": {
                "arrive": {"points": [["0b", 1], ["10b", 0.77], ["26b", 0]]},
                "land": {
                    "points": [
                        ["0b", 0],
                        [f"{END / 4 - 2.64}b", 0],
                        [f"{END / 4 - 0.63}b", 0.095],
                        [f"{END / 4 - 0.04}b", 1],
                    ]
                },
            },
            "fx": [
                "hp cutoff=29",
                "glue threshold=-17dB ratio=1.5 attack=18ms release=180ms mix=.56",
                "gain gain=8.8dB",
                {"type": "gain", "gain": path("0dB", "auto.arrive", -1.55)},
                {"type": "gain", "gain": path("0dB", "auto.land", -108)},
            ],
        },
    }


if __name__ == "__main__":
    print(json.dumps(compose(), indent=2))
