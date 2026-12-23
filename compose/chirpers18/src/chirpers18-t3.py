"""Night Bus Window. Parallax. The horn overtakes its own reflection."""

import json
from collections import defaultdict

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
    tracks = []
    for name, (sound, gain, pan, space, fx) in instruments().items():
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
        "about": "The horn overtakes its own reflection. First by an eighth, then a beat. Past the tunnel it happens again, starting at the other end of the tune.",
        "tempo": BPM,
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
                "gain gain=9.35dB",
                {"type": "gain", "gain": path("0dB", "auto.arrive", -1.55)},
                {"type": "gain", "gain": path("0dB", "auto.land", -108)},
            ],
        },
    }


if __name__ == "__main__":
    print(json.dumps(compose(), indent=2))
