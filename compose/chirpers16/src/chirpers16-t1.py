"""The Rain Index, 01. A Drop Out of Place. Generate from the song's arithmetic."""

import json
import math
import sys
from collections import defaultdict
from pathlib import Path

# A sheet of rain spans five bars. Four statements of the tune cross five downbeats.
BPM = 120
BAR = 4
CELL = 5
SHEET = CELL * BAR
FORM = [
    ("mist", 1),
    ("street", 3),
    ("zip", 3),
    ("still", 2),
    ("blue", 3),
    ("lift", 2),
    ("sun", 4),
    ("pool", 1),
]
END = sum(n for _, n in FORM) * SHEET
FALL = ("A5", "F#5", "E5", "C#5", "B4")
GAPS = (0, 0.75, 2, 3.5, 4.25)
# Close voice leading: the C# over G is deliberate. Avoid a low third in the bass register.
HARMONY = {
    "D": ("D2", "F#3,A3,C#4,E4", "A3,E4", "A1"),
    "B": ("B1", "F#3,A3,D4,C#4", "A3,F#4", "F#2"),
    "G": ("G1", "F#3,A3,B3,D4", "B3,D4", "D2"),
    "A": ("A1", "E3,G3,B3,C#4", "G3,E4", "E2"),
    "E": ("E2", "G3,B3,D4,F#4", "B3,F#4", "B1"),
    "F": ("F#1", "E3,A3,C#4,F#4", "A3,C#4", "C#2"),
}
PATHS = {
    "mist": "DGBAD",
    "street": "DFGAB",
    "zip": "BEGAD",
    "still": "BGEDA",
    "blue": "BGFED",
    "lift": "EGBAA",
    "sun": "DGBEA",
    "pool": "DGABD",
}
# A counterline in long breaths, not a quantised transposition of the falling notes.
RISE = ("B3", "D4", "F#4", "E4", "A4", "G4", "F#4", "C#4", "D4")


def lower(note, n=1):
    return note[:-1] + str(int(note[-1]) - n)


def score(events):
    cursor = 0.0
    tokens = []
    for start, pitch, length, level in sorted(events):
        rest = round(start - cursor, 6)
        if rest < 0 or start + length > END:
            raise ValueError((start, pitch, length, cursor))
        if rest:
            tokens.append(f"R/{rest:.9g}b")
        tokens.append(f"{pitch}/{length:g}b@{level:.3f}")
        cursor = start + length
    if cursor < END:
        tokens.append(f"R/{END - cursor:.9g}b")
    return " ".join(tokens)


def start_of(name):
    return SHEET * sum(n for _, n in FORM[: [s for s, _ in FORM].index(name)])


ZIP = start_of("zip")
LIFT = start_of("lift")
# Four beats of tape, including the leader. A C6 key plays them in one beat;
# C2 takes four bars. One score for the tiny edit and its slow bass answer.
BITE = (1, 2, 2.5, 3, 3.25, 3.5, 3.75)
MELODY = tuple(lower(n) for n in FALL) + ("A3", "D4")
TAPE = 4
# The run occupies 16 + 8 + 4 + 2 + 1 beats. The next drop waits one beat.
LENGTHS = (16, 8, 4, 2, 1)
REELS = [(LIFT + sum(LENGTHS[:i]), 2 + i) for i in range(len(LENGTHS))]
REJOIN = LIFT + sum(LENGTHS)
SUN = start_of("sun")
# C4 selects slice zero, not a concert pitch.
PADS = (
    "C4",
    "C#4",
    "D4",
    "D#4",
    "E4",
    "F4",
    "F#4",
    "G4",
    "G#4",
    "A4",
    "A#4",
    "B4",
    "C5",
    "C#5",
    "D5",
    "D#5",
)


# One D makes a wheel. Each tine has a ring of near neighbours.
# Their amplitude differences encode a soft hammer in a cosine series.
STEP = 7 / 4
TURN = STEP * len(MELODY)
BLOCK = ZIP - SHEET
FOLD = BLOCK + TURN
MIRROR = start_of("pool") - TURN
SLOW = BLOCK - 2 * TURN
RING = [
    (SLOW, "D3", 2 * TURN),
    (BLOCK, "D4", TURN),
    (FOLD, "D5", TURN / 2),
    (MIRROR, "D4,D5", TURN),
]


def tine_clock():
    layers = []
    half = TURN * 60 / BPM
    root = 440 * 2 ** (-7 / 12)
    for j, semi in enumerate((7, 4, 2, -1, -3, -5, 0)):
        strike = (1 + j * STEP) * 60 / BPM - 0.066
        for partial, weight, order in ((1, 1, 81), (3.013, 0.42, 65)):
            centre = root * 2 ** (semi / 12) * partial
            band = []
            for k in range(-order, order + 1):
                w = math.pi * k / half
                # A decaying strike minus its short attack. The reflected
                # attack plays backwards in the other half of the period.
                fall = 5.8 if partial == 1 else 13
                hammer = 1 / (fall + 1j * w) - 1 / (85 + 1j * w)
                delay = complex(math.cos(w * strike), -math.sin(w * strike))
                gain = (delay * hammer).real * weight / half
                band.append([round((centre + k / (2 * half)) / root, 10), round(gain, 9)])
            # Restore the band energy after the patch normalises its partials.
            power = math.sqrt(sum(g * g for _, g in band))
            # Pass the body down the keyboard and throw the much shorter
            # metallic edge across it, alternating left and right.
            pan = (3 - j) * 0.13 if partial == 1 else (-1) ** j * 0.79
            layers.append({"type": "additive", "level": power, "partials": band, "pan": pan})
    return {"synth": {"layers": layers, "amp": "a=24ms d=0s s=1 r=15ms"}, "play": {"gate": 1}}


def keyboard(lanes):
    # Keep the frame, lose the hat. On the return the second half
    # of one held D5 turns back towards the first note of Pool.
    for t, note, length in RING:
        lanes["tines"].append((t, note, length, 0.81))
    lanes["keys"][:] = [e for e in lanes["keys"] if not SLOW <= e[0] < BLOCK or e[1].count(",") > 1]
    for name in ("hat", "keys"):
        lanes[name][:] = [
            e for e in lanes[name] if not BLOCK <= e[0] < ZIP and not MIRROR <= e[0] < MIRROR + TURN
        ]
    return {
        "speed": {
            "points": [
                ["0b", 0],
                [f"{BLOCK}b", 0],
                [f"{FOLD}b", 1],
                [f"{ZIP}b", 0],
                [f"{MIRROR}b", 1],
                [f"{MIRROR + TURN}b", 0],
            ]
        }
    }


def matrix():
    def strike(ratio, depth, decay, noise):
        return {
            "synth": {
                "layers": [
                    {"name": "edge", "audible": False, "ratio": ratio},
                    {"pm": [{"from": "edge", "depth": ride("env.hit", 0.01, depth)}]},
                    "sine ratio=2.01 level=-13dB",
                    {"type": "noise", "color": "pink", "level": f"{noise}dB"},
                ],
                "env": {"hit": "0.4ms 19ms 0 3ms"},
                "amp": f"0.65ms {decay}ms 0.04 10ms",
            },
            "play": {"gate": 1},
        }

    def block(mallet, tube):
        bar = {"kind": "marimba", "mallet": mallet, "tube": tube, "decay": 0.47, "shimmer": 0.08}
        return {
            "synth": {
                "layers": [{"type": "bar", "bar": bar}, "sine level=-9dB"],
                "amp": "1ms 77ms 0.12 12ms",
            },
            "play": {"gate": 1},
        }

    # From bell to wood. The end of each stroke leaves a sliver of unplayed
    # tape before the next attack. No ambience is printed onto the strip.
    voices = (
        ("pin", strike(3.5, 1.5, 205, -34)),
        ("cup", strike(2.36, 0.89, 178, -32)),
        ("reedtip", strike(1.99, 1.1, 163, -29)),
        ("rim", strike(4.16, 0.72, 95, -27)),
        ("box", block(0.81, 0.92)),
        ("heel", block(0.6, 0.54)),
        ("knock", block(0.35, 0.25)),
    )
    tracks = []
    stops = BITE[1:] + (TAPE,)
    for i, (name, patch) in enumerate(voices):
        at = BITE[i]
        gate = min(0.69, stops[i] - at - 0.04)
        tracks.append(
            {
                "name": name,
                "patch": patch,
                "score": f"R/{at}b {MELODY[i]}/{gate:g}b@0.87 R/{TAPE - at - gate:g}b",
            }
        )
    return {"tempo": BPM, "tail": "0s", "event_stable": True, "tracks": tracks}


def ride(name, value, amount):
    return {"value": value, "mod": [{"src": name, "amount": amount}]}


def play_tape(lanes, bursts):
    # Empty the first cell so it can show the join. At the lift slow
    # the edit into the bass and let the kit borrow its attacks.
    for name in (
        "bass",
        "kick",
        "hat",
        "shell",
        "frame",
        "back",
        "teeth",
        "water",
        "keys",
        "spray",
    ):
        lanes[name][:] = [
            e for e in lanes[name] if not ZIP <= e[0] < ZIP + CELL and not LIFT <= e[0] < REJOIN
        ]
    for name in ("drop", "elsewhere"):
        lanes[name][:] = [e for e in lanes[name] if not LIFT < e[0] < REJOIN]
    pan = {"zipper": [(0, 0.5)], "keel": [(0, 0.5)]}

    def run(head, t, octave, way):
        rate = 2 ** (octave - 4)
        lanes[head].append((t, "C" + str(octave), TAPE / rate, 0.86))
        p = pan[head]
        for i, off in enumerate(BITE):
            where = (0.16, 0.84, 0.25, 0.74, 0.5, 0.22, 0.8)[i]
            now = t + off / rate
            p.extend(
                [(now - 0.08 / rate, p[-1][1]), (now - 0.015 / rate, where if way else 1 - where)]
            )

    # Cut at the sixteenths. The frame locks onto the seven of the wheel,
    # which keeps turning across the sheet boundaries. Each time it comes
    # around, a different note meets the bar. On the way home rewind it.
    for start, reverse in ((ZIP + CELL, False), (SUN, True)):
        step = 7 / 4
        n = BAR * len(BITE)
        lanes["frame"][:] = [e for e in lanes["frame"] if not start <= e[0] < start + n * step]
        for j in range(n):
            k = j % len(BITE)
            pos = -1 - k if reverse else k
            pad = PADS[round(len(PADS) / TAPE * BITE[pos])]
            level = (0.85, 0.63, 0.71, 0.69, 0.96, 0.91, 1)[pos]
            at = start + j * step
            lanes["wheel"].append((at, pad, 0.239, level))
            lanes["frame"].append(
                (at, "A3" if j % 2 else "D4", 0.104, 0.91 if j % 4 == 0 else 0.76)
            )
    for i, t in enumerate(bursts):
        if not LIFT <= t < REJOIN:
            run("zipper", t, 6, not i % 2)
    for i, (t, octave) in enumerate(REELS):
        run("keel", t, octave, not i % 2)
        rate = 2 ** (octave - 4)
        # The leader takes a quarter of the reel. Fill its space with a
        # backwards copy moving four times as fast, up to the treble limit.
        if octave <= 4:
            lanes["returning"].append((t, "C" + str(octave + 2), 1 / rate, 0.88))
        # Thicken the low attacks first; let the frame and rim take over.
        for j, off in enumerate(BITE):
            at = t + off / rate
            if i < 2 and j in (0, 2, 4, 6):
                lanes["kick"].append((at, "k", 0.21, 0.91 if j == 0 else 0.74))
            if i < 3 and j in (1, 3, 5):
                lanes["back"].append((at + 0.025, "s", 0.18, 0.77 - 0.09 * i))
            if i < 4 and j != 4:
                lanes["frame"].append((at, "A3" if j % 2 else "D4", 0.082, 0.67))
    return {
        name: {"travel": {"points": [[f"{t:.7f}b", v] for t, v in events]}}
        for name, events in pan.items()
    }


def lane(points):
    return {"points": [[f"{t:.6f}b", v] for t, v in points]}


def thread(tines):
    # The seventh hammer in the double-speed run is D5.
    strike = FOLD + (1 + STEP * (len(MELODY) - 1)) / 2
    # Give sixty-four cycles of the tine exactly one eighth
    # of a frame stroke: seven thirty-seconds of a beat.
    frames = round(48000 * 60 / BPM * STEP / 8)
    take = strike + 0.09
    tines["auto"]["catch"] = lane(
        [(0, 0), (strike - 0.18, 0), (strike - 0.12, 1), (strike + 0.15, 1), (strike + 0.2, 0)]
    )
    tines["sends"]["spindle"] = ride("auto.catch", "-120dB", 120)
    # Leave a single cycle out of every sixty-four.
    auto = {
        "hold": lane(
            [
                (0, 0),
                (take - 0.01, 0),
                (take, 1),
                (ZIP + CELL + TURN, 1),
                (ZIP + CELL + TURN + 0.1, 0),
            ]
        )
    }
    fx = [
        "width width=0",
        "bp cutoff=587.33 q=10",
        "bp cutoff=587.33 q=10",
        "gain gain=-40dB",
        {
            "type": "freeze",
            "hold": ride("auto.hold", 0, 1),
            "size": f"{(frames + 0.25) / 48:.6f}ms",
        },
        "waveset mode=omit n=16 max=3ms",
        "waveset mode=omit n=4 max=36ms",
    ]
    source = {"fx": fx, "auto": auto, "out": "answer", "sends": {"spokes": "0dB"}}
    auto = {}
    # Each tap echoes two spokes later. Leave the resonators running
    # across the silences between pulses on this return.
    fx = ["delay time=218.75ms feedback=0.09 mix=0.16"]
    # Read out the seven pitches as harmonics of that pulse.
    rows = (48, 40, 36, 30, 27, 24, 32)
    pitch = [(0, 0)]
    light = [
        (0, 0),
        (strike + 0.4, 0),
        (strike + 0.72, 0.89),
        (ZIP - 0.15, 0.86),
        (ZIP + 1.76, 0.85),
        (ZIP + 1.96, 0.50),
        (ZIP + 3.05, 0.50),
        (ZIP + 3.43, 0.86),
        (ZIP + 4.74, 0.78),
        (ZIP + 4.9, 0),
    ]
    sides = []
    for i, n in enumerate(reversed(rows)):
        t = ZIP + CELL + i * STEP
        h = math.log2(n / 32)
        pitch.extend([(t - 0.14, h), (t + STEP - 0.23, h)])
        raise_by = (0, 1, 2, 0, 3, 2, 4)[i]
        high = (104 + raise_by) / 108
        light.extend([(t, 0), (t + 0.25, high), (t + 1.14, high), (t + 1.48, 0)])
        sides.extend([(t, i % 2), (t + 1.49, i % 2)])
    auto["note"] = lane(pitch)
    auto["ring"] = lane(light)
    fx.extend(
        [
            {
                "type": "filter",
                "kind": "bp",
                "cutoff": ride("auto.note", 32 * 48000 / frames, 1),
                "q": 32,
            }
        ]
        * 3
    )
    fx.extend(["gain gain=-90dB", {"type": "gain", "gain": ride("auto.ring", "-69dB", 108)}])
    auto["sides"] = lane(sides)
    answer = {"fx": fx, "auto": auto, "pan": ride("auto.sides", -0.26, 0.52)}
    start = ZIP + CELL
    # The tine supplies eight ticks per stroke. Count the five drops
    # straight through seven strokes. Tick 56 comes round to one.
    motor = [(0, 0), (start, 0)]
    swing = []
    for tick in range(len(rows) * 8):
        t = start + (tick + 1) * STEP / 8
        v = (1, 0.84, 0.90, 0.75, 0.94)[tick % CELL]
        motor.extend([(t - 0.154, v), (t - 0.006, v)])
        swing.append((t - 0.02, (tick % CELL) / (CELL - 1)))
    motor.append((start + TURN + 0.04, 0))
    spokes = {
        "auto": {"motor": lane(motor), "spin": lane(swing)},
        "fx": [
            "hp cutoff=400",
            "lp cutoff=5200",
            {"type": "gain", "gain": ride("auto.motor", "-90dB", 103)},
        ],
        "pan": ride("auto.spin", 0.74, -1.48),
    }
    return {"spindle": source, "answer": answer, "spokes": spokes}


STACK = END - SHEET + BAR
CENTRE = STACK + 4.5
HORIZON = 5 * STEP
NEXT_GLASS = ("F#4", "A4", "C#5", "D5", "F#4", "F#4", "A4")


def facets(hand):
    tracks = []

    # Wind each string back by the phase it will gain on its neighbour.
    # Triangular weights give the squared sinc shape of each swell.
    # Lean the edge modes alternately up and down into the body.
    def comb(name, pitch, hz, focus, period, level, bend=0):
        layers = []
        for k in range(-7, 8):
            f = hz + k * BPM / (60 * period)
            phase = (0.5 if hand == "image" else 0) - k * focus / period + bend * k * k
            layers.append(
                {"fixed": round(f, 9), "phase": round(phase % 1, 9), "level": (8 - abs(k)) / 64}
            )
        tracks.append(
            {
                "name": name,
                "score": f"{pitch}/9b@0.85",
                "gain": f"{level}dB",
                "patch": {
                    "synth": {"layers": layers, "amp": "25ms 0s 1 18ms"},
                    "play": {"gate": 1},
                },
            }
        )

    east = hand == "east"
    pitches = NEXT_GLASS if east else tuple(lower(p) for p in FALL)
    semis = {"A4": 0, "F#4": -3, "C#5": 4, "D5": 5, "E4": -5, "C#4": -8, "B3": -10}
    for i, pitch in enumerate(pitches):
        focus = CENTRE - STACK + (i - len(pitches) // 2) * HORIZON / len(pitches)
        f = 440 * 2 ** (semis[pitch] / 12)
        comb(f"pane{i}", pitch, f, focus, HORIZON, 0)
        comb(
            f"edge{i}",
            pitch,
            f * (3.01 if east else 2.003),
            focus - 0.14,
            HORIZON,
            -14 if east else -11,
            0.006 * (-1) ** i,
        )
    if east:
        # One pin beating seven times. Anticipate the centre by 40 ms.
        step = HORIZON / len(pitches)
        for j, (partial, power) in enumerate(((1, -9), (2.006, -10), (4.31, -13))):
            comb(
                f"pin{j}", "B5", 440 * 2 ** (14 / 12) * partial, CENTRE - STACK - 0.08, step, power
            )
    return {"tempo": BPM, "tail": "0s", "event_stable": True, "tracks": tracks}


# Four taps, then let the room sing B using the first tap as its voice.
# The pickup cuts across the five-bar sheet; the reprise doubles its length.
PICKUP = BAR + 3
STILL = start_of("still")
BLUE = start_of("blue")
CALLS = [(PICKUP + j * CELL, 1) for j in range(BAR)] + [
    (STILL + j * CELL * 2, 2) for j in range(BAR)
]


def knock():
    notes = []
    for j, (at, rate) in enumerate(CALLS):
        for i, gap in enumerate(GAPS[:-1]):
            # Two sticks, first reaching right and then falling back.
            touch = (0.9, 0.62, 0.83, 0.72)[i] + 0.04 * (j % BAR) - 0.12 * (rate - 1)
            slip = (0, 0.018, -0.012, 0.009)[i] * (j % 3)
            notes.append((at + gap * rate + slip, lower(FALL[i]), 0.4 * rate, touch))
    return notes


def fifth():
    gestures = []
    for j, (at, rate) in enumerate(CALLS):
        # The fourth answer belongs to the horn. Shrink the distance
        # between the copies of the third answer, then cut the tape.
        if j % BAR == 3:
            continue
        reverse = j % BAR == 1
        for k, offset in enumerate((0, 0.375, 0.5625) if j % BAR == 2 else (0,)):
            length = (0.32, 0.16, 0.10)[k] if j % BAR == 2 else 0.67
            gestures.append(
                {
                    "at": f"{at + (GAPS[-1] + offset) * rate:g}b",
                    "from": f"{at + (0.39 * rate if reverse else 0.003):g}b",
                    "len": f"{length * rate:g}b",
                    "speed": (-1 if reverse else 1) * 2 ** (-10 / 12),
                    "pitch": -10,
                    "fade": "4ms",
                    "pan": (-0.71, 0.12, 0.62)[k] * (1 if rate == 1 else -1),
                    "level": (1.72, 1.42, 1.13)[k],
                }
            )
    return {
        "gain": "-1dB",
        "fx": [
            "width width=0",
            {"type": "rollscore", "gestures": gestures, "dry": 0},
            "hp cutoff=133",
            "lp cutoff=3200",
            "reverb kind=room decay=.42s mix=.19 predelay=12ms",
        ],
    }


def recut(lanes):
    # Keep the join into this song. Let the knocks cross the barline
    # alone before first the kick, then the rest of the street folds in.
    late = PICKUP + SHEET
    for name, events in lanes.items():
        keep = []
        for e in events:
            t = e[0]
            if PICKUP <= t < late:
                continue
            if late <= t < BLOCK and name in ("shell", "elsewhere", "spray"):
                continue
            if BLOCK <= t < ZIP and name in ("drop", "elsewhere", "shell", "spray"):
                continue
            if ZIP + CELL <= t < ZIP + CELL + 2 * TURN and name in (
                "drop",
                "elsewhere",
                "hat",
                "teeth",
                "shell",
                "keys",
            ):
                continue
            if STILL <= t < BLUE and name not in ("water", "bow"):
                continue
            if BLUE <= t < LIFT:
                # Leave the high register vacant until the bow catches the bass.
                if name not in ("bow", "frame", "keys") or t < BLUE + SHEET:
                    continue
                if name == "bow" and t < LIFT - BAR:
                    continue
            if SUN <= t < SUN + 2 * SHEET:
                if name in ("ice", "spray", "shell", "teeth", "hat", "sky", "wheel"):
                    continue
                if name in ("back", "bass", "keys", "water", "kick") and t < SUN + SHEET:
                    continue
            keep.append(e)
        events[:] = keep

    for j, (at, rate) in enumerate(CALLS):
        t = at + rate * GAPS[-1]
        if j % BAR == 3:
            lanes["centre"].append((t, "B3", 0.68 * rate, 0.88))
        if rate == 1:
            lanes["bass"].append((t, "B1", 0.62, 0.8))
            if j:
                lanes["kick"].append((t, "k", 0.21, 0.94))
                lanes["back"].append((at + 1.52, "cp", 0.2, 0.79))
            if j > 1:
                lanes["kick"].append((at + 2, "k", 0.21, 0.74))
                lanes["keys"].append((at + 0.19, HARMONY["DG"[j - 2]][1], 1.61, 0.67))
        elif j < BAR + 2:
            lanes["centre"].append((at + 1, ("D4", "F#4")[j - BAR], 4.6, 0.61))

    # A question in the bass. Five beats against a dry half-time backbeat.
    # Leave a hole where the fifth note was, pass it up through the strings.
    for row in range(3):
        base = BLUE + row * SHEET
        for bar in range(CELL):
            t = base + bar * BAR
            if row == 2 and bar == CELL - 1:
                break
            lanes["back"].append((t + 2.034, "s", 0.19, 0.73 + 0.076 * row))
            if row:
                for i in range(3):
                    lanes["hat"].append((t + 0.5 + i * 1.5, "h", 0.13, 0.71 - i * 0.10))
        for turn in range(BAR):
            if row == 2 and turn == BAR - 1:
                break
            at = base + turn * CELL
            for i, off in enumerate(GAPS):
                t = at + off
                pitch = ("A2", "F#2", "E2", "C#2", "B1")[i]
                if turn % 2:
                    pitch = ("F#2", "D2", "C#2", "A1", "B1")[i]
                if i == 4 and row != 2:
                    if turn % 2:
                        lanes["centre"].append((t, "B3", 0.68, 0.81))
                    continue
                if i in (0, 2, 4) or (row and i == 3):
                    lanes["kick"].append((t, "k", 0.19, 0.95 if not i else 0.71))
                if row and i in ((1, 3) if row == 1 else (0, 1, 2, 3)):
                    lanes["bow"].append((t, pitch[:-1] + "4", 0.62, 0.82))
                else:
                    lanes["bass"].append((t, pitch, (0.52, 0.86, 1.26, 0.56, 0.65)[i], 0.88))

    # The long-awaited B arrives in wood over the bass line in reverse.
    for turn, note in enumerate(("B1", "C#2", "E2", "F#2")):
        t = SUN + turn * CELL
        lanes["water"].append((t + 0.125, note, 4.37, 0.61))
        lanes["kick"].append((t + GAPS[-1], "k", 0.23, 0.91))


def harvest():
    # Rotate from the fourth drop to the head, then let go from the head.
    result = []
    for lap in range(8):
        for i in sorted((3 - j) % 5 for j in range(5 - abs(lap - 4))):
            when = SUN + lap * CELL + GAPS[i]
            if lap == 6 and i == 2:
                continue  # the horn supplies E
            note = lower(FALL[i])
            if i == 3 and lap != 4:
                note = FALL[i]
            force = (0.8, 0.56, 0.72, 0.69, 0.77)[i] - 0.08 * (lap in (2, 6)) + 0.05 * (lap == 4)
            result.append((when, note, 0.26 if i == 3 else 0.38, round(force, 3)))
    return result


def hollow():
    # The felt bends briefly above a much slower harmonic decay. Separate
    # bar and gourd from the inharmonic knock of the rubber on the bar.
    def src(k, x, d):
        return ride("auto." + k, x, d)

    return {
        "fx": ["gain gain=-6.13dB"],
        "synth": {
            "amp": "a=1.8ms d=194ms s=.76 r=185ms",
            "pitch": src("flex", 0, 1),
            "layers": [
                {
                    "type": "makonde",
                    "level": src("seat", "0dB", 10),
                    "makonde": {
                        "kind": "dimbila",
                        "mueda": 0.035,
                        "spread": 0.18,
                        "sustain": 0.56,
                        "bite": src("tap", 0.44, 1),
                        "makonde": src("grain", 0.56, 1),
                        "ruvuma": src("bowl", 0.54, 1),
                    },
                },
                {
                    "type": "modal",
                    "modes": "bar",
                    "decay": "490ms",
                    "strike": 0.36,
                    "bright": 0.53,
                    "semi": -0.035,
                    "level": src("oak", "-13dB", 12),
                },
                {
                    "type": "modal",
                    "modes": "glock",
                    "decay": "52ms",
                    "strike": 0.68,
                    "bright": 0.4,
                    "semi": 7.3,
                    "level": src("rubber", "-18dB", 16),
                },
                {"type": "noise", "color": "brown", "level": src("dust", "-32dB", 22)},
            ],
        },
    }


def carry(notes, prior=None, reset=False):
    # Leave the bar ringing until touched again; the two sticks are not
    # interchangeable. The last grip and the last landing move the wrist.
    ring = {}
    sticks = [(3, 0), (12, 0)]
    rows = []
    end = notes[0][0]
    grip = 0
    for j, (at, key, _, vel) in enumerate(notes):
        pos = {"B3": 0, "C#4": 2, "E4": 5, "F#4": 7, "A4": 10, "C#5": 14}[key]
        lapsed = at - end
        end = at
        if reset or lapsed > 2.5:
            sticks = [(3, 0), (12, 0)]
            ring = {}
            grip = 0
        hand = j % 2 if pos < 12 else 1
        last, bounce = sticks[hand]
        travel = abs(pos - last) / 14
        beat, force = ring.get(key, (at, 0))
        tail = force * math.exp(-(at - beat) * 0.19)
        spring = bounce * math.exp(-0.36 * lapsed)
        press = grip * math.exp(-0.51 * lapsed)
        load = 0.62 * vel + 0.38 * press + 0.21 * spring - 0.13 * travel
        point = 0.23 + 0.38 * travel + 0.16 * hand + 0.14 * tail
        seat = 1.18 * press + 0.27 * spring - 0.51 - 0.11 * tail
        bowl = 0.4 + 0.4 * tail + 0.12 * (1 - hand)

        def put(t, h, b, r, a, s, o, k, d, at=at):
            rows.append((at + t, h - 0.56, b - 0.54, r - 0.44, a, s, o, k, d))

        for dt in (-0.032, 0.005):
            put(
                dt,
                0.34 + 0.64 * point,
                bowl - 0.17,
                0.16 + 0.83 * load,
                0.31 * load - 0.12 * tail,
                seat,
                0.17 * tail,
                0.65 * load - 0.23 * travel,
                0.28 + 0.46 * load,
            )
        put(
            0.026,
            0.17 + 0.54 * point,
            bowl,
            0.32,
            0.02,
            seat * 0.94,
            0.19 + 0.25 * tail,
            0.35 * load - 0.3,
            0.14,
        )
        put(
            0.065,
            0.08 + 0.37 * point,
            bowl + 0.12,
            0.09,
            -0.045,
            seat * 0.42,
            0.22 + 0.38 * tail,
            -0.54,
            -0.35,
        )
        put(0.145, 0.18 + 0.24 * point, bowl + 0.07, 0.035, 0.08, 0.109, 0.15, -0.79, -0.78)
        put(0.265, 0.14, bowl - 0.13, 0.018, 0.074, -0.21 * tail, -0.19, -0.91, -0.88)
        put(0.54, 0.05, 0.18, 0.01, 0.005, -0.39, -0.61, -0.96, -0.95)
        strike = 0.18 * vel if prior == j else vel
        grip = strike * (0.8 + 0.21 * travel) + 0.12 * press
        sticks[hand] = (pos, strike * (1 - 0.51 * travel) + 0.09 * spring)
        ring[key] = (at, strike + 0.15 * tail)
    names = ("grain", "bowl", "tap", "flex", "seat", "oak", "rubber", "dust")
    return {
        k: {"points": [[f"{r[0]:.6f}b", round(r[j], 6)] for r in rows]}
        for j, k in enumerate(names, 1)
    }


def tide():
    # Aim through the missing E. The fast clock takes one pitch in the time
    # of five sixteenths, the slow clock takes seven. Share the middle note.
    middle = SUN + 6 * CELL + 2 - 0.375
    wood = [n for n in harvest() if SUN + SHEET <= n[0] < SUN + SHEET + CELL]
    assert len(wood) == 5
    lines = []
    for side, step in ((-1, STEP), (1, CELL / 4)):
        group = []
        for k in range(-2, 3):
            if not k and side == 1:
                continue
            a = middle + k * step
            src = wood[2 - side * k][0]
            group.append(
                {
                    "at": f"{a:g}b",
                    "from": f"{src + 0.004:g}b",
                    "speed": 0.5,
                    "pitch": -12,
                    "len": "0.305b" if not k else "0.49b",
                    "level": 1.3 if not k else 1.03,
                    "pan": side * 0.71 if k else 0,
                    "fade": "4ms",
                }
            )
        lines.append(group)
    return lines


def stoop(tracks):
    # Move the notes, not the delay tail. Leave the bright shadow in place.
    new = knock() + harvest()
    for tr in tracks:
        if tr["name"] not in ("drop", "elsewhere"):
            continue
        marks = [(0, 0)]
        for t, key, _, _ in harvest():
            if (key.startswith("C#")) != (tr["name"] == "elsewhere"):
                continue
            marks.extend([(t - 0.17, 0), (t - 0.026, 1), (t + 0.41, 1), (t + 0.55, 0)])
        tr.setdefault("auto", {})["loan"] = lane(marks)
        tr.setdefault("fx", []).insert(0, {"type": "gain", "gain": ride("auto.loan", "0dB", -120)})
    # The right stick catches the orange C#5. Both take the lower notes.
    sends = {"rail": "0dB", "blind": "0dB", "canal": "0dB", "seven": "0dB", "five": "0dB"}
    sends["missing"] = "0dB"
    tracks.append(
        {
            "name": "plank",
            "score": score(new),
            "patch": hollow(),
            "auto": carry(new),
            "gain": "-4dB",
            "pan": 0.48,
            "sends": sends,
            "out": "ledge",
        }
    )
    tail = [(0, 0)]
    drip = [(0, 0.1)]
    for i, (a, n, _, _) in enumerate(new):
        leave = i == len(new) - 1 or new[i + 1][0] - a > 1.5
        end = 1.03 if leave else 0.44
        tail.extend(
            [
                (a - 0.06, 0),
                (a + 0.08, 0.22),
                (a + 0.24, 1 if leave else 0.64),
                (a + end, 0.78 if leave else 0.36),
                (a + end + 0.18, 0),
            ]
        )
        drip.extend(
            [(a - 0.05, 0.14), (a + 0.32, 0.88 if n.startswith("C#") else 0.43), (a + end, 0.63)]
        )

    def wall(ms, pan, shade):
        return {
            "gain": "-11.5dB",
            "pan": pan,
            "fx": [
                "width width=0",
                "hp cutoff=233",
                f"delay time={ms}ms feedback=.13 mix=1 tone={shade}",
            ],
        }

    def low(group):
        return {
            "gain": "-4dB",
            "fx": [
                "width width=0",
                {"type": "rollscore", "gestures": group, "dry": 0},
                "hp cutoff=94",
                "lp cutoff=4100",
                "reverb kind=chamber decay=.54s mix=.18 predelay=19ms",
            ],
        }

    slow, fast = tide()
    return {
        "missing": fifth(),
        "ledge": {
            "gain": "-1dB",
            "fx": [
                "hp cutoff=147",
                "lp cutoff=8200",
                "filter kind=peak cutoff=2850Hz q=1.4 gain=-2dB",
            ],
        },
        "rail": wall(9.6, -0.93, 4320),
        "blind": wall(19.4, 0.58, 1960),
        "canal": {
            "gain": ride("auto.fling", "-22dB", 24),
            "auto": {"fling": lane(tail), "drip": lane(drip)},
            "fx": [
                "hp cutoff=289",
                {
                    "type": "plate",
                    "kind": "lex224",
                    "mix": 1,
                    "spread": 0.91,
                    "decay": ride("auto.drip", 0.23, 0.49),
                    "damp": ride("auto.drip", 0.68, -0.41),
                },
                "compressor key=ledge threshold=-43dB ratio=8 attack=.9ms release=74ms",
            ],
        },
        "seven": low(slow),
        "five": low(fast),
    }


def build_song():
    lanes = defaultdict(list)
    sweep = []
    bursts = []

    def play(name, time, pitch, length, level):
        lanes[name].append((time, pitch, length, level))

    base = 0
    for section, count in FORM:
        open_air = section in ("mist", "still", "pool")
        splice = section in ("zip", "lift")
        for row in range(count):
            at = base + SHEET * row
            last = row == count - 1
            tint = {
                "mist": 0.26,
                "street": 0.60,
                "zip": 0.86,
                "still": 0.13,
                "blue": 0.42,
                "lift": 0.72,
                "sun": 0.90,
                "pool": 0.24,
            }[section]
            sweep.append([f"{at}b", tint + 0.025 * row])
            # Start on the D that ends The Sky in Every Window. In the mist and
            # the first street, let the horn count out the first three drops slowly.
            if section == "mist" and not row:
                play("centre", at, "D4", 2.75, 0.56)
                for i, gap in enumerate(GAPS[:3]):
                    play("centre", at + BAR + 2 * gap, lower(FALL[i]), 1.26, 0.54 + 0.04 * i)
            if section == "street" and row in (0, 2):
                for i, pitch in enumerate(("C#4", "B3", "D4")):
                    play("centre", at + 2 * CELL + (0, 1.5, 4)[i], pitch, (1.1, 1.9, 2.74)[i], 0.58)
            # Ebb, half a beat early, looks forward to the closing duet. The celesta
            # passes E4 to the horn when its middle note meets a drop one octave up.
            if section in ("still", "sun") and not row:
                for bar6 in range(5 if section == "still" else 10):
                    start = at - 0.5 + bar6 * 6
                    for i, off in enumerate((0, 0.75, 2.5, 3.25, 5)):
                        if not bar6 % 5 and i == 2:
                            play("centre", start + off, "E4", 1.1, 0.73)
                        else:
                            play(
                                "ebb",
                                start + off,
                                lower(FALL[-1 - i]),
                                0.42,
                                0.56 + 0.13 * (i == 4),
                            )
            # One cell is absent on the way into each new texture.
            for turn in range(BAR):
                origin = at + turn * CELL
                if last and turn == BAR - 1 and not open_air:
                    continue
                for i, off in enumerate(GAPS):
                    if section == "mist" and i > row * 2 + turn:
                        continue
                    if section == "pool" and (turn or i > 3):
                        continue
                    if section == "still" and turn % 2:
                        continue
                    note = FALL[i]
                    if section == "blue":
                        note = ("F#5", "D5", "C#5", "A4", "B4")[i]
                    if splice and (row + turn) % 2:
                        note = FALL[-1 - i]
                    # On the third meeting, duck under the moving celesta and let
                    # the horn complete both lines while the bow sings above it.
                    if section == "sun" and row == 1 and turn == 2 and i == 2:
                        continue
                    when = origin + off
                    vel = (0.88, 0.61, 0.76, 0.69, 0.81)[i] * (0.84 if open_air else 1)
                    # The fourth strike is cut out and comes from the other side of the room.
                    if i == 3 or (splice and i == 1):
                        play("elsewhere", when, note, 0.26, vel)
                    else:
                        play("drop", when, note, 0.39 if open_air else 0.22, vel)
                    if splice and i == 2:
                        # One revolution of the strip in a beat.
                        bursts.append(when)
                    if section == "sun" and i in ((0, 2, 4) if last else (0, 4)):
                        play("ice", when + 0.125, note, 0.31, 0.60 + 0.06 * row)
                if section in ("street", "sun") and turn in (1, 3):
                    play("pixel", origin + 2.375, lower(FALL[turn]), 0.085, 0.61)
                    play("pixel", origin + 2.5625, lower(FALL[turn]), 0.065, 0.44)
            if (section == "sun" and row in (1, 3)) or (section == "still" and row == 1):
                for j, off in enumerate((0.5, 3.25, 4.5, 6.25, 8, 10.75, 12, 14.5, 16.25)):
                    if last and j > 6:
                        break
                    note = RISE[j] if row % 2 == 0 else RISE[-1 - j]
                    play(
                        "bow",
                        at + off,
                        note,
                        (1.83, 0.77, 1.35, 1.45, 1.83, 0.98, 1.65, 0.77, 2.1)[j],
                        0.63 + 0.09 * (j % 3),
                    )
            for bar in range(CELL):
                t = at + bar * BAR
                path = PATHS[section]
                key = path[(bar + (row % 2) * 2) % len(path)]
                bass, chord, high, fifth = HARMONY[key]
                seam = last and bar == CELL - 1
                stripped = open_air or (section == "lift" and row == 0)
                # The low waterline swells behind the falling notes. Shadow the root
                # through the quiet sheets and let the sub play the gaps in loud ones.
                # A thin answering spray in 3+3+2. Its accent moves against the frame drum.
                if not seam and (section != "pool" or bar < 2):
                    for j, tick in enumerate((1, 4, 7)):
                        if open_air and j != bar % 3:
                            continue
                        strength = 0.77 if j == (bar + row) % 3 else 0.40
                        play("spray", t + tick / 2, "D5", 0.16 if splice else 0.26, strength)
                if section == "pool":
                    if bar < 3:
                        play("water", t, ("G1", "B1", "A1")[bar], 3.25, 0.54)
                elif stripped:
                    play("water", t + 0.125, bass, 3.45, 0.48 if section == "still" else 0.37)
                elif not seam:
                    play("water", t + 0.84, bass, 1.37, 0.65)
                    play("water", t + 2.83, "A2" if key in "DFA" else "B2", 0.77, 0.49)
                if section == "pool":
                    if bar == 1:
                        play("keys", t, ",".join(lower(p) for p in FALL), 3.25, 0.58)
                    if bar == CELL - 2:
                        play("drop", t + 1.5, "B4", 0.21, 0.73)
                        play("bass", t + 1.5, "D2", 1.28, 0.64)
                    continue
                if (section != "mist" or row > 0) and not (splice and bar % 2):
                    start = 0.375 if section == "blue" else 0
                    length = 2.75 if stripped else (1.2 if bar % 2 else 0.72)
                    play("keys", t + start, chord, length, 0.54 if stripped else 0.70)
                    if not stripped and not seam:
                        play("keys", t + 2.72, high, 0.38, 0.55)
                if section in ("still", "blue", "sun") and not seam:
                    play("sky", t + 0.125, high, 3.24, 0.55 + 0.05 * (bar % 2))
                if section == "still":
                    if bar in (0, 3):
                        play("ice", t + 0.875, high.split(",")[1], 0.45, 0.63)
                    continue
                if not stripped and not seam:
                    # Bass leads every other kick; the blue middle falls into half time.
                    half = section == "blue"
                    play("bass", t + (0.25 if bar % 2 else 0), bass, 1.43 if half else 0.98, 0.86)
                    if half:
                        # Draw the bass answer up through the floor. The first fifth stays
                        # in the 808. Hand another bar over to the bow on each sheet.
                        hand = bar in (1, 3, 0, 2)[: row + 1]
                        octave = fifth[:-1] + "3"
                        if hand:
                            play("bow", t + 2.75, octave, 0.57, 0.79)
                            play("bow", t + 3.5, high.split(",")[1], 0.425, 0.56)
                        else:
                            play("bass", t + 2.75, fifth, 0.56, 0.69)
                        lead = RISE[(2 * bar + row) % len(RISE)]
                        play("bow", t + 0.5, lead, 1.42 if hand else 1.91, 0.64)
                    else:
                        play("bass", t + 2.25, fifth, 0.56, 0.69)
                    if not half and bar % 2:
                        play("bass", t + 3.50, bass, 0.32, 0.64)
                    kicks = (0, 2.75) if half else ((0, 1.75, 2.5) if bar % 2 else (0, 1.5, 3.25))
                    for j, off in enumerate(kicks):
                        play("kick", t + off, "k", 0.21, (0.99, 0.79, 0.92)[j])
                    for off in (2,) if half else (1, 3):
                        play("back", t + off + 0.025, "cp" if section == "sun" else "s", 0.18, 0.86)
                    if bar in (1, 4):
                        play("back", t + 3.75, "s", 0.085, 0.34)
                if seam:
                    if section == "blue":
                        # Give the exposed bow the falling steps that lead out of B minor.
                        for i, pitch in enumerate(("A4", "F#4", "E4", "D4")):
                            play("bow", t + 1.125 + i * 0.6875, pitch, 0.49, 0.76 - 0.07 * i)
                    if splice or section == "blue":
                        for j in range(9):
                            play("frame", t + j / 8, "C#4", 0.07, 0.36 + 0.066 * j)
                    continue
                if section != "mist" or row:
                    steps = (0, 3, 6, 9, 12, 14) if splice else (2, 5, 8, 11, 14)
                    for j, tick in enumerate(steps):
                        if section == "blue" and j % 2:
                            continue
                        off = tick / 4 + (0.036 if tick % 2 else 0)
                        play(
                            "hat",
                            t + off,
                            "oh" if j == 4 and bar == 2 else "h",
                            0.115,
                            0.52 + 0.12 * ((j + bar + row) % 3),
                        )
                # A seven-sixteenth frame drum crosses bar lines, shifting with each sheet.
                for tick in range(BAR * 4):
                    k = bar * BAR * 4 + tick
                    if (k + row) % 7 == 0:
                        play("frame", t + tick / 4, "D4" if k % 2 else "A3", 0.104, 0.73)
                    if (k + 2 * row) % 5 == 1 and section != "blue":
                        play("shell", t + tick / 4, "F#4", 0.082, 0.42 + 0.28 * (k % 3 == 1))
                if section in ("zip", "lift", "sun") and bar % 2 == 0:
                    for j in range(5):
                        play("teeth", t + 3 + j / 5, "rs", 0.066, 0.44 + j * 0.094)
        base += count * SHEET
    assert base == END
    travel = play_tape(lanes, bursts)
    speed = keyboard(lanes)
    recut(lanes)
    sweep[1:2] = [[f"{SHEET}b", 0.285], [f"{PICKUP + SHEET}b", 0.60]]
    tracks = []

    def track(name, patch, gain, pan=0, room=None, fx=(), **extra):
        tr = dict(
            name=name, patch=patch, gain=f"{gain}dB", pan=pan, score=score(lanes.pop(name)), **extra
        )
        if room is not None:
            tr["sends"] = {"rain": f"{room}dB"}
        if fx:
            tr["fx"] = list(fx)
        tracks.append(tr)

    # Give the falling notes a bright impact and a softer, detuned afterimage.
    droplet = {
        "synth": {
            "layers": [
                {"name": "ring", "ratio": 2.01, "audible": False},
                {
                    "pm": [
                        {
                            "from": "ring",
                            "depth": {
                                "value": 0.06,
                                "mod": [
                                    {"src": "auto.light", "amount": 0.46},
                                    {"src": "env.pin", "amount": 1.1},
                                ],
                            },
                        }
                    ]
                },
                "sine ratio=3 level=-19dB",
            ],
            "env": {"pin": "a=1ms d=47ms s=0 r=20ms"},
            "amp": "a=1ms d=140ms s=0.33 r=175ms",
        }
    }
    track("drop", droplet, -11, -0.19, -9, auto={"light": {"points": sweep}})
    track(
        "elsewhere",
        "makonde-dimbila",
        -4,
        0.48,
        -11,
        [
            (
                "echobox kind=sde3000 time=0.34 feedback=0.32 mod_depth=0.14 "
                "tone=0.60 spread=0.78 mix=0.27"
            ),
            "filter kind=peak cutoff=2950Hz q=1.1 gain=-2.8dB",
        ],
    )
    track("ice", "glassharp-icebell", -12, 0.18, -9, ["hp cutoff=490", "lp cutoff=5100"])
    track("centre", {"extends": "tiv-korough"}, -8, 0, -11, ["hp cutoff=205", "lp cutoff=2450"])
    track("ebb", "bellows-air-celesta", -11, 0.34, -12, ["hp cutoff=210", "lp cutoff=4100"])
    track(
        "pixel",
        "selkup-tyldy",
        -5,
        -0.52,
        -14,
        ["glitchbox kind=tensor activity=0.65 size=0.26 tone=0.65 pitch=0.65 spread=0.74 mix=0.46"],
    )
    track("bow", "chamorro-belembao", -8, 0.12, -11, ["hp cutoff=165", "lp cutoff=3800"])
    track("keys", "rhodes", -10, 0.06, -16, ["hp cutoff=150", "lp cutoff=4400"])
    track("sky", "pad-glass", -13, -0.12, None, ["hp cutoff=320", "lp cutoff=3700"])
    track(
        "bass",
        "808",
        -2,
        fx=[{"type": "pump", "on": "kick.k", "depth": "-4dB", "attack": "1ms", "release": "110ms"}],
    )
    # Let the bass rasp where the bow will follow. Strip the fundamental
    # from the parallel drive; pass the note to the stick as the send closes.
    tracks[-1]["sends"] = {"paper": "0dB"}
    paper = {
        "auto": {
            "draw": lane(
                [
                    (0, 0),
                    (BLUE - 0.05, 0),
                    (BLUE, 1),
                    (BLUE + SHEET - 2, 1),
                    (BLUE + SHEET, 0.955),
                    (LIFT - SHEET - CELL, 0.9),
                    (LIFT - SHEET, 0),
                    (END, 0),
                ]
            )
        },
        "gain": ride("auto.draw", "-120dB", 106),
        "fx": [
            "gain gain=10dB",
            "drive drive=.86 mix=1",
            "hp cutoff=235",
            "hp cutoff=225",
            "lp cutoff=1900",
            "width width=0",
        ],
    }
    water = {
        "synth": {
            "layers": ["sine", "sine ratio=2 level=-5dB", "sine ratio=3 level=-12dB"],
            "amp": "a=96ms d=550ms s=0.66 r=355ms",
            "filters": ["lp cutoff=240 q=0.72"],
        }
    }
    track("water", water, -11.5, fx=["hp cutoff=32"])
    track("kick", "909", -1)
    track("back", "909", 1, 0.04, -15)
    track("hat", "909", 9, -0.16, fx=["lp cutoff=8300"])
    track("teeth", "909", 2, 0.36, -13)
    # In the street let the frame lead. Open the two sides when the
    # slices take its rhythm, then return to the single drum at the seam.
    reach = [(0, 0), (PICKUP + SHEET - 1, 0), (PICKUP + SHEET, 0.6), (ZIP - 4, 0.6)]
    for t in (ZIP + CELL, SUN):
        reach.extend([(t - 1, 0), (t, 1), (t + 48, 1), (t + 49, 0)])
    spread = {"open": {"points": [[f"{t}b", v] for t, v in reach]}}
    track(
        "frame",
        "selkup-pyngyr",
        0.5,
        ride("auto.open", -0.34, -0.18),
        -13,
        ["hp cutoff=155", {"type": "gain", "gain": ride("auto.open", "0dB", 3.6)}],
        auto=spread,
    )
    track("shell", "chamorro-kaskabet", -10, 0.40, -13, ["hp cutoff=850", "lp cutoff=6900"])
    spray = {
        "synth": {
            "layers": [{"type": "noise", "color": "white", "level": 0.55}],
            "amp": "a=5ms d=58ms s=0.25 r=43ms",
        }
    }
    track("spray", spray, -4, 0.26, -16, ["hp cutoff=5700", "lp cutoff=11400"])
    reel = {
        "synth": {
            "layers": [{"type": "sample", "song": "strip", "root": "C4"}],
            "amp": "1ms 0 1 2ms",
        },
        "play": {"gate": 1},
    }
    for head, gain in (("zipper", -0.5), ("keel", -2)):
        track(
            head,
            reel,
            gain,
            ride("auto.travel", -1, 2),
            auto=travel[head],
            fx=["lp cutoff=9700"],
        )
    # Throw the early notes over the gap in the kick. Leave the fifth
    # strike and everything after it off the send.
    keel = tracks[-1]
    throw = [(0, 0)]
    for t, octave in REELS:
        rate = 2 ** (octave - 4)
        throw.extend([(t, 0), (t + 0.85 / rate, 1), (t + 2.83 / rate, 1), (t + 3.12 / rate, 0)])
    keel["auto"]["throw"] = {"points": [[f"{t:g}b", v] for t, v in throw]}
    keel["sends"] = {"canopy": ride("auto.throw", "-90dB", 84)}
    backwards = {
        "synth": {
            "layers": [{"type": "sample", "song": "strip", "root": "C4", "reverse": True}],
            "amp": "3ms 0 1 3ms",
        },
        "play": {"gate": 1},
    }
    track("returning", backwards, -4, 0.31, -14, ["hp cutoff=97", "lp cutoff=6600"])
    pads = {
        "synth": {
            "layers": [{"type": "sample", "root": "C4", "song": "strip", "slices": len(PADS)}],
            "amp": "1ms 99ms 0.53 7ms",
        },
        "play": {"gate": 1},
    }
    track("wheel", pads, 3.5, 0.54, -14, ["hp cutoff=107", "lp cutoff=4500"])
    track(
        "tines",
        tine_clock(),
        -4,
        ride("auto.speed", 0.32, -0.56),
        -16,
        ["hp cutoff=86"],
        auto=speed,
    )
    spindle = thread(tracks[-1])
    for tr in tracks:
        if tr["name"] in ("keys", "water"):
            tr.setdefault("auto", {})["ebbout"] = lane(
                [(0, 0), (STACK, 0), (STACK + 0.56, 1), (STACK + 8, 1), (STACK + 9, 0)]
            )
            tr.setdefault("fx", []).append(
                {
                    "type": "gain",
                    "gain": ride("auto.ebbout", "0dB", -7 if tr["name"] == "water" else -10),
                }
            )
    # Keep the two reflected copies separate through sampling. Each
    # embedded score renders to mono, so put the split on the reader.
    for hand, gain in (("east", -10), ("west", -20)):
        play(hand, STACK, "C4", 9, 0.85)
        chord = {
            "synth": {
                "layers": [
                    {"type": "sample", "song": src, "root": "C4", "pan": pan}
                    for src, pan in (
                        [("east", 0)] if hand == "east" else [("west", -1), ("image", 1)]
                    )
                ],
                "amp": "8ms 0s 1 10ms",
            },
            "play": {"gate": 1},
        }
        track(hand, chord, gain, out="prism")
    # Let the low voice answer between the taps of the wheel.
    for tr in tracks:
        if tr["name"] in ("kick", "bass", "water"):
            yield_to = []
            for i in range(len(MELODY)):
                t = ZIP + CELL + i * STEP
                yield_to.extend([(t + 0.08, 0), (t + 0.31, 1), (t + 1.13, 1), (t + 1.53, 0)])
            tr.setdefault("auto", {})["lift"] = lane(yield_to)
            tr.setdefault("fx", []).append({"type": "gain", "gain": ride("auto.lift", "0dB", -5)})
    assert not lanes
    return {
        "meta": {
            "title": "A Drop Out of Place",
            "artist": "chirpers",
            "album": "The Rain Index",
            "track": 1,
            "year": 2026,
        },
        "about": "Four knocks. Find the fifth in the tape, horn, bass and finally the wood.",
        "tempo": BPM,
        "event_stable": True,
        "ceiling": "-1.2dB",
        "tail": "2s",
        "songs": {"strip": matrix(), **{s: facets(s) for s in ("east", "west", "image")}},
        "buses": {
            **spindle,
            "paper": paper,
            **stoop(tracks),
            "prism": {
                "auto": {"fade": lane([(0, 0), (STACK + 8.46, 0), (STACK + 8.93, 1)])},
                "fx": [
                    "hp cutoff=170",
                    "reverb kind=plate decay=.31s mix=.075 predelay=9ms",
                    {"type": "gain", "gain": ride("auto.fade", "0dB", -72)},
                ],
            },
            "canopy": {
                "fx": [
                    "hp cutoff=110",
                    "pitch semitones=12 mix=1",
                    "delay time=3/16 feedback=0.34 ping_pong=true mix=1 tone=2800",
                    "reverb kind=plate decay=2.4s mix=0.49",
                    "duck by=keel depth=-7dB attack=4ms release=130ms",
                ]
            },
            "rain": {"fx": ["hp cutoff=260", "reverb kind=hall decay=2.7s mix=1 predelay=28ms"]},
        },
        "tracks": tracks,
        "master": {
            # Pull back the exposed sub, ride the bow up, match the handoff to v7.
            "auto": {
                "ride": lane(
                    [
                        (0, 0),
                        (BLUE - 0.14, 0),
                        (BLUE, -1.55),
                        (BLUE + SHEET, -1.05),
                        (LIFT - SHEET, 0),
                        (STACK, 0),
                        (STACK + 9, -0.0275),
                        (END, -0.0275),
                    ]
                )
            },
            "fx": [
                "hp cutoff=26",
                "filter kind=lowshelf cutoff=140Hz gain=3.2dB",
                "filter kind=peak cutoff=112Hz q=1.3 gain=2.2dB",
                "filter kind=peak cutoff=710Hz q=0.78 gain=-3.5dB",
                "filter kind=peak cutoff=7650Hz q=2.5 gain=1.9dB",
                "filter kind=highshelf cutoff=5300Hz gain=0.6dB",
                "width width=1.15 mono_below=120",
                {"type": "gain", "gain": ride("auto.ride", "8.5dB", 1)},
                "limiter ceiling=-1.3dB release=90ms",
            ],
        },
    }


if __name__ == "__main__":
    default = Path(__file__).resolve().parents[3] / "songs/chirpers16-t1.yaml"
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else default
    out.write_text(json.dumps(build_song(), indent=2) + "\n")
