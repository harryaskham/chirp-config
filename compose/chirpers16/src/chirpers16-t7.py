"""The Rain Index, 07. Pascal in the Gutters — a triangle in a sixteen-step sequencer."""

import json
import math
import sys
from collections import defaultdict
from pathlib import Path

BPM = 135
SLOTS = 16
BAR = SLOTS // 4
# One pass through sixteen successive rows, read as bars. The displaced copies follow
# the same binary rule, but use the other hand when the image is upside down.
FORM = [
    ("seed", "FFGGDDAA", 0, 0.22),
    ("divide", "FFGADECC", 3, 0.52),
    ("spill", "DDACFFGG", 7, 0.81),
    ("glass", "AAGGFFEE", 11, 0.29),
    ("flood", "FFCGDDAG", 5, 0.94),
    ("island", "DDGGEAAA", 0, 0.17),
    ("song", "FFGADECC", 3, 0.68),
    ("river", "DDCGFFGF", 0, 0.38),
]
END = len(FORM) * SLOTS * BAR
VOICES = {
    "F": ("F1", "C2", "A3,C4,E4,B4", "A3,E4"),
    "G": ("G1", "D2", "B3,D4,E4,A4", "B3,E4"),
    "A": ("A1", "E2", "G3,C4,E4,B4", "C4,G4"),
    "C": ("C2", "G2", "G3,B3,D4,E4", "B3,E4"),
    "D": ("D2", "A2", "A3,C4,E4,F4", "A3,F4"),
    "E": ("E1", "B1", "G3,B3,D4,F#4", "B3,D4"),
}
# The tune holds a high B across F. Its answer reaches up to D, then walks back to A.
THEME = [
    [(0, "A4", 1.28), (1.5, "C5", 0.65), (2.5, "B4", 1.37)],
    [(0.25, "G4", 0.63), (1.25, "E4", 0.55), (2, "F4", 1.84)],
    [(0, "B4", 1.77), (2.25, "C5", 0.36), (2.75, "D5", 0.96)],
    [(0.5, "C5", 0.73), (1.5, "B4", 0.62), (2.5, "A4", 1.29)],
]
CLIMB = ["D4", "F4", "G4", "A4", "C5"]


def grid(row, rotate, backwards):
    # A single child survives from each pair of unlike neighbours. Wrap the columns.
    bits = 1
    for _ in range(row):
        bits ^= bits << 1
    return sorted(
        (rotate + (-k if backwards else k)) % SLOTS for k in range(SLOTS) if bits & (1 << k)
    )


def score(events):
    out = []
    cursor = 0
    for t, pitch, size, v in sorted(events):
        rest = round(t - cursor, 8)
        if rest < 0 or t + size > END:
            raise ValueError((t, pitch, cursor))
        if rest:
            out.append(f"R/{rest:.9g}b")
        out.append(f"{pitch}/{size:.9g}b@{v:.3f}")
        cursor = t + size
    if cursor < END:
        out.append(f"R/{END - cursor:.9g}b")
    return " ".join(out)


def origin(section):
    return next(i for i, wave in enumerate(FORM) if wave[0] == section) * SLOTS * BAR


def ride(name, base, amount):
    return {"value": base, "mod": [{"src": "auto." + name, "amount": amount}]}


def open_cell(points, t, value):
    # Move the switches during the gap before an attack.
    if not points:
        points.append(["0b", value])
    if value != points[-1][1]:
        points.extend([[f"{t - 0.03:g}b", points[-1][1]], [f"{t - 0.01:g}b", value]])


def hz(pitch):
    step = {"C": -9, "D": -7, "E": -5, "F": -4, "G": -2, "A": 0, "B": 2}[pitch[0]]
    return 440 * 2 ** (step / 12 + int(pitch[-1]) - 4)


def triangle(notes):
    # Over GF(2), (1+x)^(2^k) = 1+x^(2^k). For each set bit
    # apply one splitter with a single echo at the bit's distance.
    bits = (1, 2, 4, 8)
    branch = defaultdict(list)
    song = [p for line in THEME for _, p, _ in line]
    stair = song[:2] + song[3:6]
    # Give each column a pitch from High water and the four-note
    # tag. The river keeps the intervals an octave below, then
    # leaves them behind when the five-note stair comes into focus.
    columns = song + stair[1:]
    for section, melody in (
        ("glass", [song[0]] * SLOTS),
        ("river", [song[0]] * (SLOTS - len(stair)) + stair),
    ):
        for i, note in enumerate(melody):
            t = origin(section) + i * BAR
            row = i if section == "glass" else SLOTS - 1 - i
            for bit in bits:
                open_cell(branch[f"tap{bit}"], t, int(bool(row & bit)))
            # Each echo changes bank. The parity of the column's
            # set bits is the number of crossings modulo two.
            for j, target in enumerate(columns):
                start = t + j / 4
                lift = (hz(target) - hz(song[0])) * (1 if section == "glass" else 0.5)
                if section == "river" and i >= SLOTS - len(stair):
                    lift = 0
                # Settle the shifter during the gap, not during the attack.
                open_cell(branch["shift"], start - 0.09, round(lift / 256, 7))
                open_cell(branch["bank"], start, j.bit_count() % 2)
            # Round off dense rows a little; keep the first hit.
            notes["branch"].append(
                (
                    t,
                    note if section == "glass" else note[:-1] + str(int(note[-1]) - 1),
                    0.12,
                    0.94 - 0.061 * row.bit_count(),
                )
            )
        # Centre the shifter before the long rest. Otherwise the first
        # A in the river bends up from the previous wave's last F.
        open_cell(branch["shift"], origin(section) + SLOTS * BAR, 0)
    fx = []
    for bit in bits:
        name = f"tap{bit}"
        fx.extend(
            [
                {
                    "type": "delay",
                    "time": f"{bit / 4:g}b",
                    "feedback": 0,
                    "mix": ride(name, 0, 0.5),
                },
                {"type": "gain", "gain": ride(name, "0dB", 6.020599913)},
            ]
        )
    fx.extend(
        [
            {
                "type": "freqshift",
                "kind": "bode",
                "mix": 1,
                "shift": ride("shift", 0, 256),
                "spread": 0,
            },
            {"type": "pan", "pan": ride("bank", -0.7, 1.4)},
        ]
    )
    # Drop the chord stabs before the full row. Let the last five
    # low notes stand clear of the lead.
    notes["blip"][:] = [
        e for e in notes["blip"] if not origin("glass") + 8 * BAR <= e[0] < origin("flood")
    ]
    # Slacken the sung line over the accelerating glass. It overtakes
    # the droplets in the river. The odd clock keeps running.
    for name in ("line", "haze"):
        notes[name][:] = [
            e
            for e in notes[name]
            if not origin("glass") + 8 * BAR <= e[0] < origin("flood")
            and not origin("river") <= e[0] < END - BAR
        ]
    for i, pitch in enumerate(song[::3]):
        notes["line"].append((origin("glass") + (8 + 2 * i) * BAR, pitch, 5.25, 0.52))
    # Three scrapes alone, twelve with the tune, then a free breath
    # before the low stair. Derive the starts from the player's clock.
    rakes = [e[0] for e in notes["scrape"] if e[0] >= origin("river")]
    for t, pitch in zip(rakes[3 : 3 + len(song)], song, strict=True):
        notes["line"].append((t, pitch, 2.38, 0.54))
    river = next(changes for name, changes, _, _ in FORM if name == "river")
    for i, kind in enumerate(river[:6]):
        t = origin("river") + 2 * i * BAR
        notes["haze"].append((t, VOICES[kind][3], 6.78, 0.39))
    return fx, {k: {"points": v} for k, v in branch.items()}


def pebble():
    return {
        "synth": {
            "layers": [
                "sine",
                "sine ratio=2.015 level=-9dB",
                "sine ratio=3.91 level=-14dB",
                "sine ratio=6.4 level=-21dB",
            ],
            "amp": "a=1.3ms d=32ms s=0.21 r=11ms",
        }
    }


# Six notes, one sixteenth longer each time, from the scrape to four.
# A wave has 3**4 sounded cells. Here they run together without the rests.
WIDTHS = tuple(range(11, SLOTS + 1))
LAND = origin("river") - BAR
TAKEOFF = LAND - sum(WIDTHS) / 4
assert sum(WIDTHS) == 3**4


def crossing(notes):
    assert TAKEOFF in (note[0] for note in notes["scrape"])
    for name in ("line", "reed", "wire", "blip", "haze", "glass", "arc"):
        notes[name][:] = [e for e in notes[name] if not TAKEOFF <= e[0] < LAND]
    # Clear the held horn before the new voice enters.
    for name in ("line", "reed", "haze"):
        notes[name][:] = [
            (t, p, min(n, TAKEOFF - 0.28 - t) if t < TAKEOFF else n, v)
            for t, p, n, v in notes[name]
        ]
    head = [p for row in THEME[2:] for _, p, _ in row]
    at = TAKEOFF
    for width, pitch in zip(WIDTHS, head, strict=True):
        notes["line"].append((at, pitch, width / 4 - 0.21, 0.89))
        at += width / 4
    assert at == LAND
    # Let the fast phrase interrupt the low end rather than sit on it.
    for name in ("floor", "cut", "hiss", "seed"):
        notes[name][:] = [
            e for e in notes[name] if not TAKEOFF <= e[0] < TAKEOFF + sum(WIDTHS[:3]) / 4
        ]
    # The last B pivot waits for the new B4. Leave a hole after B1
    # for the three voices to lock. Land on C under the final A.
    turn = TAKEOFF + sum(WIDTHS[:3]) / 4
    pivot = turn + WIDTHS[3] / 4
    home = LAND - BAR
    notes["floor"][:] = [e for e in notes["floor"] if not turn <= e[0] < home]
    notes["floor"].extend([(turn, "C2", 2.71, 0.59), (pivot, "B1", 1.45, 0.69)])
    notes["tongue"].append((TAKEOFF + 0.038, "G3", 0.122, 0.83))


def glyph():
    return {
        "synth": {
            "amp": "a=3ms d=33ms s=.39 r=14ms",
            "layers": [
                "sine",
                "sine ratio=2 level=-12dB",
                {
                    "type": "phoneme",
                    "level": "-3dB",
                    "phoneme": {
                        "kind": "klatt",
                        "vowel": 0.55,
                        "breath": 0.12,
                        "vibrato": 0,
                        "bend": 0.08,
                    },
                },
            ],
        }
    }


def fold():
    # Keep the first third, turn the second inside out and copy the
    # first into the third. Step up a harmonic at each fold.
    chain = []
    lanes = {}
    for i in range(4):
        span = 3**i / 4
        middle = TAKEOFF + span
        last = middle + span
        copies = []
        for t, source, speed in [(middle, middle - 0.001, -1), (last, TAKEOFF, 1)]:
            copies.append(
                {
                    "at": f"{t:g}b",
                    "from": f"{source:.4f}b",
                    "speed": speed,
                    "len": f"{span - 0.001:g}b",
                    "fade": "0.22ms",
                }
            )
        chain.append({"type": "rollscore", "dry": 1, "gestures": copies})
        name = f"fold{i}"
        lanes[name] = {
            "points": [
                ["0b", 0],
                [f"{middle - 0.022:g}b", 0],
                [f"{middle - 0.005:g}b", 0.5],
                [f"{last - 0.022:g}b", 0.5],
                [f"{last - 0.005:g}b", 1],
            ]
        }
        chain.append(
            {"type": "freqshift", "kind": "bode", "shift": ride(name, 0, hz("G3") / 2), "mix": 1}
        )
    # The folds visit nine heights. Map those onto the white keys in F Lydian.
    heights = [0]
    for _ in range(4):
        heights += [1 + x for x in reversed(heights)] + [2 + x for x in heights]
    keys = ["G3", "A3", "B3", "C4", "D4", "E4", "F4", "G4", "A4"]
    tuning, bank, mouth, accent = [], [], [], []
    for i, k in enumerate(heights):
        t = TAKEOFF + i / 4
        lift = hz(keys[k]) - hz(keys[0]) * (1 + k / 4)
        open_cell(tuning, t, lift / 160)
        # Go out on one side, breathe in on the other. Turn round at
        # each set of nine, then swap the two mouths in the last third.
        side = (i + i // 9 + i // 54) % 2
        open_cell(bank, t, side)
        open_cell(mouth, t, k / 8)
        open_cell(accent, t, 0 if i % 9 == 0 else (0.36 if i % 3 == 0 else 1))
    for k, points in zip(
        ("key", "bank", "mouth", "accent"), (tuning, bank, mouth, accent), strict=True
    ):
        lanes[k] = {"points": points}
    chain.extend(
        [
            {"type": "freqshift", "kind": "bode", "shift": ride("key", 0, 160), "mix": 1},
            {
                "type": "talkbox",
                "kind": "korgvocal",
                "vowel": ride("mouth", 0.14, 0.78),
                "drive": 0.29,
                "tube": 0.47,
                "mix": 0.34,
                "spread": 0.36,
            },
            "hp cutoff=142",
            "lp cutoff=3270",
            {"type": "pan", "pan": ride("bank", -0.77, 1.54)},
            {"type": "gain", "gain": ride("accent", "0dB", -4.5)},
        ]
    )
    return chain, lanes


def braid():
    # First 27 climb. The next 27 retrace the hill upside down. Bring
    # both back under the last 27: a third below, plus a contrary voice.
    # Let the two banks lead by just under a tenth of a cell.
    span = (LAND - TAKEOFF) / 3
    lead = 0.024
    copies = []
    for n in range(2):
        copies.append(
            {
                "at": f"{LAND - span - lead:g}b",
                "from": f"{TAKEOFF + n * span:g}b",
                "len": f"{span - lead - 0.001:g}b",
                "fade": "3ms",
                "pan": 0.96 if n else -0.96,
                "level": 0.81 if n else 0.93,
            }
        )
    return {
        "fx": [
            "width width=0",
            {"type": "rollscore", "dry": 0, "gestures": copies},
            "hp cutoff=125",
            "lp cutoff=4200",
        ]
    }


def locks(notes):
    # Start the next wave's eleven-step foot pattern under the island.
    start = origin("island") + 8 * BAR
    strokes = [t / 4 for t in range(start * 4, (start + 4 * BAR) * 4) if t % 11 == 1]
    assert len(strokes) == 6
    notes["boot"].extend((t, "k", 0.18, 0.9) for t in strokes)
    # The last three single answers are seventeen sixteenths apart.
    replies = [min(t for t, *_ in notes["log"] if t >= origin("song") - i * BAR) for i in (4, 3, 2)]
    assert replies[2] - replies[1] == replies[1] - replies[0] == 17 / 4
    for k in ("reed", "floor", "haze"):
        notes[k][:] = [e for e in notes[k] if not start <= e[0] < origin("song")]
    return strokes, replies


def lane(points):
    return {"points": [[f"{t:.5f}b", v] for t, v in points]}


def gates(tracks, strokes, replies):
    for tr in tracks:
        key = tr["name"]
        if key not in ("boot", "log"):
            continue
        points = [(0, 0)]
        for t in strokes if key == "boot" else replies:
            points.extend([(t - 0.025, 0), (t, 1), (t + 0.03, 1), (t + 0.05, 0)])
        tr.setdefault("auto", {})["knock"] = lane(points)
        tr.setdefault("sends", {})["lock"] = ride("knock", "-120dB", 120)


def sluice(strokes, replies):
    # Four fixed strings. Choose one by removing the other three.
    # A half-wet echo an odd number of half-periods late nulls its string.
    # Pick longer delays so neighbouring strings survive the cancellation.
    keys = ("B4", "C5", "D5", "A4")
    sample = (1215, 963, 1839, 1473)
    melody = [pitch for row in THEME[2:] for _, pitch, _ in row]
    calls = strokes + replies
    phrases = [melody[i % 2 * 3 : i % 2 * 3 + 3] for i in range(len(calls))]
    times = []
    pitches = []
    level = [(0, 0)]
    banks = []
    for i, (t, phrase) in enumerate(zip(calls, phrases, strict=True)):
        width = 4 if i < len(strokes) else 6
        for j, p in enumerate(phrase):
            a = t + j * width / 4
            b = a + (width - int(j == 2)) / 4
            times.append(a)
            pitches.append(p)
            boost = ((10, 12, 24) if i < 6 else (20, 31, 42))[j]
            if i == 2 and j < 2:
                boost += 8
            if i == 7:
                boost -= (1, 9, 14)[j]
            if i == 8 and j != 2:
                boost -= 4
            level.extend(
                [
                    (a + 0.3, 0),
                    (a + 0.36, (55 + boost - 1) / 100),
                    (b - 0.15, (55 + boost + 3) / 100),
                    (b - 0.02, 0),
                ]
            )
            open_cell(banks, a, int((i + j) % 2))
    fx = [
        "width width=0",
        "hp cutoff=390",
        "lp cutoff=675",
        {
            "type": "sympathetic",
            "notes": " ".join(keys),
            "decay": "4.5s",
            "tune_sounding": True,
            "mix": 1,
        },
    ]
    fx.append(fx[-1].copy())
    auto = {"bank": {"points": banks}}
    for key, n in zip(keys, sample, strict=True):
        points = []
        for t, p in zip(times, pitches, strict=True):
            open_cell(points, t, int(key != p))
        auto[key] = {"points": points}
        fx.append(
            {
                "type": "delay",
                "time": f"{(n + 0.25) / 48:.6f}ms",
                "feedback": 0,
                "mix": ride(key, 0, 0.5),
            }
        )

    auto["bloom"] = lane(level)
    fx.extend(
        [
            "bp cutoff=510 q=2.5",
            "bp cutoff=510 q=2.5",
            {"type": "gain", "gain": ride("bloom", "-55dB", 100)},
            "compressor threshold=-22dB ratio=4 attack=3ms release=65ms makeup=3dB",
        ]
    )
    # Lift three middle calls back out of the strings. In the long
    # answer, lead each log note with its mirror at half tape speed.
    heads = []
    for t, src in zip(replies, strokes[2:5][::-1], strict=True):
        for j in range(3):
            u = t + j * 6 / 4
            stop = src + min(3 - j, 11 / 4)
            heads.append(
                {
                    "at": f"{u:g}b",
                    "from": f"{stop - 0.075:g}b",
                    "len": f"{(stop - 0.375 - src - (2 - j)) * 2:g}b",
                    "fade": "44ms",
                    "pitch": -12,
                    "speed": -0.5,
                    # Lead on the first syllable. Yield to the
                    # live log on the next two, especially the last D.
                    "level": (0.53, 0.39, 0.3 if t == replies[-1] else 0.4)[j],
                }
            )
    fx.extend(
        [
            {"type": "pan", "pan": ride("bank", -0.39, 0.78)},
            {"type": "rollscore", "dry": 1, "gestures": heads},
        ]
    )
    return {"fx": fx, "auto": auto, "sends": {"well": "-12dB"}}


def mill(tracks):
    parts = {tr["name"]: tr for tr in tracks}
    buses = {}
    # Catch the pair in the second row. Bring the A up to 450 Hz:
    # nine periods per 20 ms hop, so the held frames join in phase.
    for drum, name in (("skin", "spray"), ("log", "drop")):
        src = BAR + (0.25 if drum == "skin" else 0)
        parts[drum]["sends"][name] = ride("catch", "-120dB", 120)
        parts[drum].setdefault("auto", {})["catch"] = lane(
            [(0, 0), (src - 0.1, 0), (src - 0.025, 1), (src + 0.45, 1), (src + 0.56, 0)]
        )
        hold = BAR * 1.5 + 0.25
        spring = {
            "type": "sympathetic",
            "notes": "A4",
            "decay": "1.7s",
            "mix": 1,
            "tune_sounding": True,
        }
        rate = BPM / 60 / (2 * BAR)
        fx = [
            "width width=0",
            spring,
            spring.copy(),
            "bp cutoff=440 q=8",
            "bp cutoff=440 q=8",
            "freqshift kind=bode shift=10 mix=1",
            {
                "type": "rollscore",
                "dry": 0,
                "gestures": [
                    {
                        "at": f"{hold}b",
                        "from": f"{src + 0.43}b",
                        "len": "15.75b",
                        "speed": 0,
                        "fade": "58ms",
                    }
                ],
            },
            "bp cutoff=450 q=15",
            "bp cutoff=450 q=15",
        ]
        # Fold opposite shifts into mono. Four slow pairs shape a swell
        # per bar. Two fast pairs carve a notch a beat either side of it.
        for multiple in (1, 1, 1, 1, 2, 2):
            fx.extend([f"freqshift kind=dual shift={rate * multiple:g} mix=1", "width width=0"])
        buses[name] = {"out": "jet0" if drum == "skin" else "jet2", "fx": fx}
    buses["spray"]["sends"] = {"jet1": "0dB"}
    for i, pan in enumerate((0.53, 0, -0.53)):
        name = f"jet{i}"
        tune = []
        delay = (i + 1.5) * BAR / 3
        for j, row in enumerate(THEME):
            t = (2 + j) * BAR + delay
            amount = (hz(row[i][1]) - 329) / 260
            tune.extend([(t - 1.5, amount), (t + 1.5, amount)])
        colour = ("cheby", "cheby", "octave")[i]
        buses[name] = {
            "out": "eddy",
            "pan": pan,
            "auto": {
                "turn": lane(tune),
                "silt": lane([(8, 0.21), (12, 0.48), (16, 0.86), (20, 1), (24, 0.38)]),
            },
            "fx": [
                f"delay time={delay * 60000 / BPM:.6f}ms feedback=0 mix=1 tone=18000",
                {"type": "freqshift", "kind": "bode", "shift": ride("turn", -121, 260), "mix": 1},
                f"gain gain={(-38, -40, -37)[i]}dB",
                {
                    "type": "wavefold",
                    "kind": colour,
                    "folds": 0.35,
                    "spread": 0,
                    "symmetry": 0,
                    "mix": ride("silt", 0.14, 0.38),
                },
                "hp cutoff=170",
                f"gain gain={-15 if i == 2 else -17}dB",
            ],
        }
    # Turn the four bars over twice, halving them each time. The last
    # spin reads the middle one, not the original tune.
    reels = []
    for at, source, width, amount in (
        (7 * BAR, 6 * BAR + BAR / 3, 2 * BAR, 0.87),
        (11 * BAR, 9 * BAR, BAR, 0.84),
    ):
        gesture = {
            "at": f"{at}b",
            "from": f"{source:.7f}b",
            "len": f"{width}b",
            "speed": -2,
            "pitch": 12,
            "level": amount,
            "fade": "32ms",
        }
        reels.append({"type": "rollscore", "dry": 1, "gestures": [gesture]})
    buses["eddy"] = {
        "auto": {"wake": lane([(0, 0), (2 * BAR, 0), (2 * BAR + 0.23, 1)])},
        "fx": [
            {"type": "gain", "gain": ride("wake", "-120dB", 120)},
            *reels,
            "lp cutoff=3500",
            "reverb kind=chamber decay=.66s predelay=16ms mix=.13",
        ],
    }
    for k in ("line", "haze", "floor"):
        parts[k]["out"] = "basin"
    buses["basin"] = {
        "gain": ride("duck", "0dB", -11),
        "auto": {
            "duck": lane(
                [
                    (0, 0),
                    (8.8, 0),
                    (9.8, 1),
                    (24.67, 1),
                    (25.67, 0),
                    (27.5, 0),
                    (28, 1),
                    (35.9, 1),
                    (36.3, 0),
                    (43.5, 0),
                    (44, 1),
                    (47.92, 1),
                    (48.1, 0),
                ]
            )
        },
    }
    return buses


BANK = origin("island")
STOP = BANK + 8 * BAR


def knuckles(wood):
    # Keep the Tiv voice. Let a second head or a short free bar take the blow.
    core = {
        "type": "tiv",
        "tiv": {
            "kind": "indyer" if wood else "gbande",
            "gboko": 0.04,
            "sustain": 0.45 if wood else 0.51,
            "spread": 0.23,
            "tiv": ride("edge", 0.53, 1),
            "bite": ride("touch", 0.48, 1),
            "benue": ride("case", 0.56, 1),
        },
    }
    tip = {
        "strike": ride("radius", 0.4, 1),
        "level": ride("contact", "-8dB" if wood else "-7dB", 13),
    }
    if wood:
        tip.update(
            type="modal", modes="glock", semi=26.4, bright=0.83, tilt=0.1, damp=0.42, decay="123ms"
        )
    else:
        tip.update(
            type="drum",
            beater="stick",
            contact=0.6,
            decay="0.225s",
            sharp=47,
            reso=1.16,
            reso_level=0.71,
            damp=0.28,
            cavity=0.37,
            air=0.48,
            shell=0.48,
            shell_hz=388,
            slap=0.76,
            tune_sounding=True,
            tune_exact=True,
        )
    grit = {"type": "noise", "color": "white", "level": ride("grit", "-47dB", 38)}
    return {
        "synth": {
            "layers": [core, tip, grit],
            "pitch": ride("pull", 0, 1),
            "amp": "a=0.52ms d=131ms s=0.43 r=120ms" if wood else "a=0.69ms d=156ms s=0.55 r=145ms",
        },
        "fx": ["gain gain=-2.4dB" if wood else "gain gain=-4.7dB"],
    }


def strokes(drums, reset=False, soft=None):
    # Each surface recovers on its own clock. The effort shared between the
    # hands lasts a little longer than the vibration of either drum.
    queue = sorted(
        (a, j, n, v) for j, part in enumerate(drums) for a, n, _, v in part if BANK <= a < STOP
    )
    assert len(queue) == 54
    state = [0.0, 0.0]
    previous = BANK
    reach = 0.5
    grip = 0.0
    rows = [[], []]
    for i, (a, j, n, v) in enumerate(queue):
        gap = a - previous
        state = [q * math.exp(-gap / tau) for q, tau in zip(state, (0.83, 0.53), strict=True)]
        grip *= math.exp(-gap / 1.08)
        zone = 0.09 + 0.7 * math.log2(hz(n) / 98)
        travel = 0 if reset else (zone - reach) * math.exp(-gap / 1.6)
        rebound = state[j]
        carry = state[1 - j]
        force = v * 1.6
        bite = 0.43 + 0.53 * force - 0.27 * rebound + 0.13 * travel
        edge = 0.23 + 0.45 * zone + 0.36 * grip + 0.16 * travel
        body = 0.83 - 0.28 * zone - 0.19 * carry
        # The barrel pull on the low skin note can leave the second mode
        # on top after the bend. Keep the chamber lower on that stroke.
        if not j and n == "G2":
            body -= 0.32
        radius = 0.14 + 0.56 * zone + 0.16 * travel + 0.24 * carry
        stretch = 0.47 * rebound + 0.54 * carry - 0.19 * travel
        contact = 0.12 + 0.43 * force - 0.4 * grip + 0.20 * travel

        def touch(dt, e, b, c, r, p, h, g, rows=rows, j=j, a=a):
            rows[j].append((a + dt, e - 0.53, b - 0.48, c - 0.56, r - 0.4, p, h, g))

        for dt in (-0.024, 0.006):
            touch(dt, edge, bite, body, radius, stretch, contact, bite)
        touch(
            0.024,
            edge + 0.09,
            bite * 0.86,
            body - 0.07,
            radius,
            0.7 * stretch,
            contact - 0.08,
            bite * 0.51,
        )
        touch(
            0.068,
            edge * 0.76,
            bite * 0.3,
            body + 0.10,
            radius + 0.03,
            0.23 * stretch,
            contact - 0.30,
            0.12,
        )
        touch(
            0.136,
            edge * 0.51,
            0.09,
            (0.54 if not j and n == "G2" else 0.79),
            radius,
            -0.12 * grip,
            contact - 0.62,
            0,
        )
        touch(0.259, 0.28, 0.06, 0.51, radius, -0.09 * grip, -0.89, 0)
        previous = a
        if not reset:
            blow = force * (0.16 if i == soft else 1)
            state[j] = 0.34 * rebound + 0.84 * blow
            grip = 0.46 * grip + 0.64 * blow
            reach = zone
    return [
        {
            k: lane([(r[0], round(r[m], 6)) for r in table])
            for m, k in enumerate(("edge", "touch", "case", "radius", "pull", "contact", "grit"), 1)
        }
        for table in rows
    ]


def lost_columns(drums):
    cells = {a for part in drums for a, *_ in part}
    absent = sorted(a for a in cells if BANK <= a < STOP and a + BAR not in cells)
    assert absent == [a for a, *_ in drums[1] if BANK <= a < STOP]
    returns = []
    for i, a in enumerate(absent):
        # End the reversed attack in the missing cell. A tape octave:
        # the read head and the audio travel together at twice the speed.
        returns.append(
            {
                "at": f"{a + BAR - 0.101:.5f}b",
                "from": f"{a + 0.216:.5f}b",
                "len": "0.108b",
                "speed": -2,
                "pitch": 12,
                "fade": "1.8ms",
                "level": round(0.61 + 0.39 * (a - BANK) / (STOP - BANK), 4),
                "pan": (0.87, -0.79)[i % 2],
                "tone": 0.88,
            }
        )
    return returns


def banks(tracks, drums):
    touch = strokes(drums)
    mute = [(0, 0), (BANK - 0.084, 0), (BANK - 0.012, 1), (STOP - 0.3, 1), (STOP - 0.1, 0)]
    for j, name in enumerate(("hide", "lip")):
        src = tracks[j]
        assert src["name"] == ("skin", "log")[j]
        src["auto"]["rest"] = lane(mute)
        src["fx"].append({"type": "gain", "gain": ride("rest", "0dB", -120)})
        part = [x for x in drums[j] if BANK <= x[0] < STOP]
        sends = {"mud": "-1dB", "brick": "-1dB", "shower": "-1dB"}
        if j:
            sends["missing"] = "0dB"
        tracks.append(
            {
                "name": name,
                "score": score(part),
                "patch": knuckles(j),
                "gain": "-3dB",
                "pan": (0.30, -0.33)[j],
                "auto": touch[j],
                "out": "yard",
                "sends": sends,
            }
        )
    # Open the plate for the empty spaces, then close it before the foot takes over.
    taps = sorted(a for part in drums for a, *_ in part if BANK <= a < STOP)
    throw = [(0, 0)]
    flashes = [(0, 0)]
    for a, b in zip(taps, taps[1:] + [STOP], strict=True):
        gap = b - a
        room = min(1, (gap - 0.25) / 1.5)
        flashes.extend(
            [(a - 0.025, 0.15), (a + 0.062, 0.25 + 0.68 * room), (b - 0.061, 0.35 + 0.55 * room)]
        )
        throw.extend([(a, 0), (a + 0.11, 0.25 + 0.75 * room), (b - 0.048, 0.15 + 0.43 * room)])
    throw.append((STOP + 0.5, 0))

    def wall(ms, pan, tone):
        return {
            "gain": "-10dB",
            "pan": pan,
            "fx": [
                "width width=0",
                "hp cutoff=210",
                f"delay time={ms}ms feedback=0.09 mix=1 tone={tone}",
            ],
        }

    rooms = {
        "yard": {"fx": ["hp cutoff=83", "lp cutoff=7950"]},
        "mud": wall(11.4, -0.81, 2470),
        "brick": wall(19.7, 0.89, 4620),
        "shower": {
            "gain": ride("throw", "-13dB", 17),
            "auto": {"throw": lane(throw), "open": lane(flashes)},
            "fx": [
                "hp cutoff=205",
                {
                    "type": "plate",
                    "kind": "lex224",
                    "mix": 1,
                    "spread": 0.94,
                    "decay": ride("open", 0.14, 0.41),
                    "damp": ride("open", 0.72, -0.52),
                },
                "lp cutoff=6950",
                "compressor key=yard threshold=-40dB ratio=6 attack=1ms release=74ms",
            ],
        },
        "missing": {
            "gain": "5dB",
            "fx": [
                "width width=0",
                {"type": "rollscore", "gestures": lost_columns(drums), "dry": 0},
                "hp cutoff=230",
                "lp cutoff=7200",
            ],
        },
    }
    # The reed and haze both leave in bar four. Ride pair and returns
    # together: keep the lost columns in proportion to the original hits.
    for bus in rooms.values():
        bus["out"] = "terrace"
    alone = BANK + 3 * BAR
    rooms["terrace"] = {
        "gain": ride("four", "0dB", -3.2),
        "auto": {
            "four": lane(
                [
                    (0, 0),
                    (alone - 0.16, 0),
                    (alone - 0.013, 1),
                    (alone + BAR - 0.18, 1),
                    (alone + BAR - 0.012, 0),
                ]
            )
        },
    }
    return rooms


def build_song():
    notes = defaultdict(list)
    motion = []

    def play(name, at, pitch, size, v):
        notes[name].append((at, pitch, size, v))

    # Eighteen pipe strokes carry the tune and the opening of the next track.
    # The one missing stair (B) goes to the bass instead of the pipe.
    high_water = [pitch for row in THEME for _, pitch, _ in row]
    stair = high_water[:6]
    solo = high_water + stair
    played = 0
    for wave, (section, changes, rotate, light) in enumerate(FORM):
        soft = section in ("seed", "glass", "island", "river")
        rush = section in ("spill", "flood", "song")
        reverse = section in ("spill", "island", "river")
        for bar in range(SLOTS):
            count = wave * SLOTS + bar
            t = count * BAR
            last = bar == SLOTS - 1
            feature = section == "song" and len(THEME) <= bar < 2 * len(THEME)
            clock = section in ("divide", "spill", "flood", "song", "river")
            pivot = section == "song" and bar % len(THEME) == 0
            row = SLOTS - bar - 1 if reverse else bar
            taps = grid(row, rotate, reverse)
            kind = changes[bar // 2]
            root, fifth, chord, dyad = VOICES[kind]
            motion.append([f"{t}b", round(light * (0.72 + 0.28 * len(taps) / SLOTS), 4)])
            # The triangle is passed from skin to log. Neither drum receives the same hit.
            for n, slot in enumerate(taps):
                side = (n + wave) % 2
                pitch = ("D3", "A2", "E3", "G2")[(slot + bar) % 4]
                play(
                    "skin" if side else "log",
                    t + slot / 4,
                    pitch,
                    0.148,
                    (0.84 if n == 0 else 0.5 + 0.08 * (slot % 4)) * (0.57 if soft else 1),
                )
                if rush and not feature and n % 3 == 0:
                    play("glass", t + slot / 4 + 0.0625, CLIMB[(slot + wave) % 5], 0.104, 0.65)
            if clock:
                # One dry scrape every eleven sixteenths; the wrap is independent of the triangle.
                for slot in range(SLOTS):
                    phase = (count * SLOTS + slot - 1) % 11
                    if phase == 0:
                        play("scrape", t + slot / 4, "A3", 0.18, 0.77)
                    # A tuned drainpipe counts 4+4+3, even through the four-bar solo.
                    # Its last note falls an octave on the way out.
                    if phase in (0, 4, 8) and not (section == "river" and bar >= 8):
                        last_pitch = "D3" if section == "river" else "D4"
                        note, vel = {0: ("C3", 0.87), 4: ("G3", 0.63), 8: (last_pitch, 0.53)}[phase]
                        if feature:
                            if played == len(high_water) + 2:
                                play("floor", t + slot / 4, "B1", 1.32, 0.76)
                            else:
                                play(
                                    "pipe",
                                    t + slot / 4,
                                    solo[played],
                                    0.55,
                                    0.92 if not played % 3 else 0.77,
                                )
                            played += 1
                        else:
                            play("pipe", t + slot / 4, note, 0.42 if not phase else 0.22, vel)
            if not soft and not last:
                for slot in (1, 4, 7, 9, 12, 15):
                    if slot not in taps:
                        play("seed", t + slot / 4, "C5", 0.112, 0.61 if slot % 2 else 0.46)
            if last and section not in ("island", "river"):
                # From t2, the 15/12/9/6 gaps on a 24-tick beat. Then leave the drums.
                for i, off in enumerate((0, 0.625, 1.125, 1.5, 1.75)):
                    play("wire", t + off, CLIMB[i], 0.174, 0.68 + 0.06 * i)
                continue
            if section == "river" and last:
                play("reed", t, "F4", 2.55, 0.59)
                play("floor", t, "F1", 2.58, 0.48)
                play("haze", t, "A3,C4,E4,B4", 2.3, 0.46)
                continue
            if not feature and section in ("seed", "divide", "glass", "song", "river"):
                # Initially reveal fragments. Later keep the missing notes too.
                for i, (off, pitch, length) in enumerate(THEME[bar % len(THEME)]):
                    partial = section in ("seed", "divide")
                    if partial and i > (bar // 6 if section == "seed" else 1):
                        continue
                    if section == "river" and bar >= 12:
                        pitch = pitch[:-1] + str(int(pitch[-1]) - 1)
                    play("line", t + off, pitch, length, 0.72 - 0.075 * i)
            if not feature and section in ("island", "flood", "song") and bar % 4 == 0:
                # Pace the borrowed climb four times slower on a horn. Its last note hangs.
                for i, off in enumerate((0, 2.5, 4.5, 6, 7)):
                    play("reed", t + off, CLIMB[i], (1.84, 1.53, 1.04, 0.75, 2.93)[i], 0.64)
            if not feature and section in ("spill", "flood", "song") and bar % 4 == 2:
                for i, pitch in enumerate(reversed(CLIMB)):
                    play("wire", t + 0.25 + i * 0.75, pitch, 0.22, 0.57 + i * 0.067)
            if section == "island" and bar < 5:
                if bar % 2 == 0:
                    play("haze", t, dyad, 3.5, 0.51)
                continue
            if section in ("seed", "island", "glass", "river", "song"):
                play("haze", t + 0.125, chord, 3.33, 0.34 if soft else 0.58)
            # In the rush, put two short answering chords on the pipe clock.
            if rush and not feature:
                for k in range(SLOTS):
                    phase = (count * SLOTS + k - 1) % 11
                    if phase in (0, 8):
                        play(
                            "blip",
                            t + k / 4,
                            chord if phase == 0 else dyad,
                            0.28,
                            0.78 if not phase else 0.61,
                        )
            elif not feature and (not soft or section == "glass"):
                for off in (0.75, 2.5):
                    play("blip", t + off, dyad, 0.23, 0.61)
            # Pitched attacks fill the gaps around the low pedal.
            if soft:
                play("floor", t, root, 2.63 if bar % 2 else 3.27, 0.35)
            else:
                if not (feature and bar % len(THEME) == len(THEME) - 1):
                    play("floor", t, root, 1.26, 0.78)
                # The third note of High water, a B natural above F, becomes a
                # bass pivot beneath each statement. Move it with the pipe.
                if pivot:
                    play("floor", t + (1.75 if feature else 2.5), "B1", 1.28, 0.73)
                else:
                    play("floor", t + 2.25, root, 1.05, 0.68)
                if not feature:
                    play("arc", t + 1.5, fifth, 0.48, 0.71)
                    play("arc", t + 3.48, root, 0.42, 0.68)
            if not soft or (section == "river" and bar < 8):
                # Catch the scraper with one foot. Keep the other on the bar line,
                # unless the two steps are a sixteenth apart. The snare stays in four.
                if rush:
                    steps = [k for k in range(SLOTS) if (count * SLOTS + k - 1) % 11 == 0]
                    if (count * SLOTS - 1) % 11 not in (0, 1, 10):
                        play("boot", t, "k", 0.16, 0.73)
                    for k in steps:
                        play("boot", t + k / 4, "k", 0.18, 0.95)
                else:
                    for off in (0, 2.5):
                        play("boot", t + off, "k", 0.16, 0.95 if off == 0 else 0.75)
                if section != "river":
                    play("cut", t + 2.025, "s", 0.15, 0.90)
                    if rush:
                        play("cut", t + 3.75, "rs", 0.09, 0.55)
            if section != "island":
                # Keep air in four against the eleven; round off the sixteenth pickups.
                for tick in [2, 6, 10, 14] if soft else [2, 5, 6, 10, 13, 14, 15]:
                    play("hiss", t + tick / 4, "C5", 0.12, 0.49 if tick % 2 else 0.72)
    assert played == len(solo)
    returns, switches = triangle(notes)
    crossing(notes)
    strokes, replies = locks(notes)
    tracks = []

    def part(name, patch, gain, pan=0, send=None, fx=(), auto=None):
        track = {
            "name": name,
            "score": score(notes.pop(name)),
            "patch": patch,
            "pan": pan,
            "gain": f"{gain}dB",
        }
        if fx:
            track["fx"] = list(fx)
        if send is not None:
            track["sends"] = {"well": f"{send}dB"}
        if auto:
            track["auto"] = {auto: {"points": motion}}
        tracks.append(track)

    def tiv(kind):
        return {"extends": "tiv-" + kind}

    drums = [list(notes[k]) for k in ("skin", "log")]
    part("skin", tiv("gbande"), -3, 0.30, -14, ["hp cutoff=100", "lp cutoff=3450"])
    part("log", tiv("indyer"), -3, -0.33, -15, ["hp cutoff=115", "lp cutoff=3450"])
    part("scrape", tiv("gbenda"), -4.5, 0.24, -14, ["hp cutoff=525", "lp cutoff=7800"])
    part("seed", tiv("ichegher"), -14.5, -0.22, -15, ["hp cutoff=980", "lp cutoff=5400"])
    part("reed", tiv("korough"), -10, -0.07, -10, ["hp cutoff=220", "lp cutoff=2750"])
    # A soft round first partial with a brighter pair stretched by three cents.
    voice = {
        "synth": {
            "layers": [
                "sine",
                "sine ratio=2.0035 level=-11dB",
                {"wave": "triangle", "ratio": 1.0017, "level": "-9dB"},
            ],
            "filters": [
                {
                    "kind": "lp",
                    "cutoff": {"value": 930, "mod": [{"src": "auto.aperture", "amount": 2.5}]},
                    "q": 0.93,
                }
            ],
            "amp": "a=24ms d=460ms s=0.61 r=280ms",
        }
    }
    part(
        "line",
        voice,
        -11,
        0.10,
        -9,
        ["hp cutoff=210", "delay time=3/16 feedback=0.29 mix=0.24 ping_pong=true tone=2400"],
        "aperture",
    )
    part("haze", "wavechip-spc700", -14, -0.08, -12, ["hp cutoff=180", "lp cutoff=3200"])
    part("blip", "vector-prophet", -10.5, 0.16, -14, ["hp cutoff=235", "lp cutoff=2800"])
    part(
        "wire",
        "wavechip-paula",
        -8,
        0.27,
        -11,
        [
            "hp cutoff=250",
            (
                "glitchbox kind=tensor activity=0.62 size=0.31 tone=0.71 "
                "pitch=0.66 spread=0.72 mix=0.36"
            ),
        ],
    )
    part("glass", "buchla-easel", -12, -0.30, -13, ["hp cutoff=370", "lp cutoff=3900"])
    sub = {
        "synth": {
            "layers": ["sine", "sine ratio=2 level=-5.7dB", "sine ratio=3 level=-13dB"],
            "amp": "a=29ms d=440ms s=0.73 r=265ms",
            "filters": ["lp cutoff=205 q=0.73"],
        }
    }
    part(
        "floor",
        sub,
        -8,
        fx=[
            "hp cutoff=27",
            {"type": "pump", "on": "boot.k", "depth": "-3.5dB", "attack": "1ms", "release": "97ms"},
        ],
    )
    pipe = {
        "synth": {
            "layers": ["sine", "sine ratio=2.02 level=-9dB", "sine ratio=4.15 level=-20dB"],
            "amp": "a=2ms d=136ms s=0.23 r=87ms",
        }
    }
    part("pipe", pipe, -4.5, -0.25, -14, ["hp cutoff=83"])
    part("arc", "808", -4, fx=["hp cutoff=33"])
    part("boot", "909", -1)
    part("cut", "909", 3, 0.06, -14)
    air = {
        "synth": {
            "layers": [{"type": "noise", "color": "white", "level": 0.48}],
            "amp": "a=5ms d=68ms s=0.35 r=65ms",
        }
    }
    # Let the offbeats recede as the pitches come into focus. The
    # eleven-step scrape takes the upper register in the last wave.
    mist = [
        (0, 0),
        (origin("glass") - BAR, 0),
        (origin("glass"), 0.46),
        (origin("glass") + 8 * BAR, 1),
        (origin("flood") - 0.25, 1),
        (origin("flood"), 0),
        (origin("river") - BAR, 0),
        (origin("river"), 0.58),
        (END - 5 * BAR, 1),
        (END, 1),
    ]
    part(
        "hiss",
        air,
        -6.5,
        0.19,
        -17,
        ["hp cutoff=4850", "lp cutoff=15500", {"type": "gain", "gain": ride("mist", "0dB", -6.5)}],
    )
    tracks[-1]["auto"] = {"mist": {"points": [[f"{t:g}b", v] for t, v in mist]}}
    # Let the five low notes through the scrape, horn and pad.
    for tr in tracks:
        if tr["name"] in ("scrape", "reed", "haze"):
            tr.setdefault("auto", {})["drain"] = {
                "points": [
                    ["0b", 0],
                    [f"{END - 6 * BAR}b", 0],
                    [f"{END - 5 * BAR}b", 1],
                    [f"{END}b", 1],
                ]
            }
            tr["fx"].append(
                {
                    "type": "filter",
                    "kind": "peak",
                    "cutoff": 1920,
                    "q": 0.65,
                    "gain": ride("drain", "0dB", -6.5),
                }
            )
    steps, shift = fold()
    part("tongue", glyph(), 0, 0, fx=steps)
    tracks[-1].setdefault("sends", {})["canon"] = "0dB"
    tracks[-1]["auto"] = shift
    part("branch", pebble(), -4.5, 0, -17, returns)
    tracks[-1]["auto"] = switches
    gates(tracks, strokes, replies)
    assert not notes
    return {
        "meta": {
            "title": "Pascal in the Gutters",
            "artist": "chirpers",
            "album": "The Rain Index",
            "track": 7,
        },
        "about": "Pascal modulo two grows across sixteen steps. A song emerges in F Lydian.",
        "tempo": BPM,
        "tail": "3s",
        "ceiling": "-1.2dB",
        "event_stable": True,
        "buses": {
            **mill(tracks),
            **banks(tracks, drums),
            "lock": sluice(strokes, replies),
            "canon": braid(),
            "well": {"fx": ["hp cutoff=255", "reverb kind=hall decay=2.5s mix=1 predelay=23ms"]},
        },
        "tracks": tracks,
        "master": {
            "fx": [
                "hp cutoff=26",
                "filter kind=lowshelf cutoff=119Hz gain=2.2dB",
                "filter kind=peak cutoff=560Hz q=0.78 gain=-3dB",
                "filter kind=peak cutoff=1510Hz q=1.18 gain=-1.75dB",
                "width width=1.16 mono_below=145",
                "gain gain=9.5dB",
                "limiter ceiling=-1.3dB release=88ms",
            ]
        },
    }


if __name__ == "__main__":
    default = Path(__file__).resolve().parents[3] / "songs/chirpers16-t7.yaml"
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else default
    out.write_text(json.dumps(build_song(), indent=2) + "\n")
