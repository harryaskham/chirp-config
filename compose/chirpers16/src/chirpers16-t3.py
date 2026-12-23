"""The Rain Index, 03 — The Tidemark. A pair of clocks on an ebbing tide."""

import json
import math
import sys
from collections import defaultdict
from pathlib import Path

BPM = 84
BAR = 3
LAP = 4 * BAR
DRIFT = 0.25
TURN = int(BAR / DRIFT)
RETURN = 2 * TURN
FORM = [
    ("line", 2),
    ("in", 5),
    ("ripple", 4),
    ("slack", 3),
    ("out", 4),
    ("break", 5),
    ("meet", 2),
    ("shore", 1),
]
END = LAP * sum(n for _, n in FORM)
assert END == (RETURN + 2) * LAP

# Read the five pitches on the cover from bottom to top, then turn back via G natural.
THEME = ["B3", "C#4", "E4", "F#4", "A4", "G4", "E4", "D4"]
AT = [0, 0.75, 2.5, 3.25, 5, 6.75, 8.5, 10.75]
LOUD = [0.78, 0.52, 0.68, 0.59, 0.84, 0.65, 0.55, 0.72]
# Root, bowed third or fifth, upper structure, colour for the next cadence.
VOICINGS = {
    "A": ("A1", "E2", "C#3,G3,B3,E4", "B3,E4"),
    "G": ("G1", "D2", "B2,F#3,A3,D4", "A3,D4"),
    "D": ("D2", "F#2", "A2,F#3,B3,E4", "B3,F#4"),
    "B": ("B1", "F#2", "D3,F#3,A3,C#4", "C#4,F#4"),
    "E": ("E2", "G2", "B2,G3,B3,D4", "G3,D4"),
    "F": ("F#1", "C#2", "A2,E3,A3,C#4", "A3,C#4"),
}
PROGRESSIONS = {
    "line": ("AAAA", "AAGD"),
    "in": ("AAGD", "BGEA", "DDGA"),
    "ripple": ("FBDG", "BBEA"),
    "slack": ("DDBB", "GGGG", "EEAA"),
    "out": ("GDEA", "FGDB"),
    "break": ("AAGD", "DGBE", "BBGA"),
    "meet": ("BGDA", "DDGA"),
    "shore": ("AAAA",),
}
# One sung-length arc and its answer. The long notes ignore the edges of the 3/4 bars.
ARCS = [
    [(0, "E4", 2.35), (2.75, "A4", 0.87), (4, "B4", 2.5), (7, "G4", 0.87), (8.25, "F#4", 3.15)],
    [(0.5, "D4", 1.7), (2.5, "F#4", 0.63), (3.5, "E4", 3.55), (8, "C#4", 1.3), (9.5, "B3", 1.9)],
    [(0, "A4", 3.65), (4, "G4", 1.67), (6, "D5", 1.28), (7.5, "C#5", 0.73), (9, "B4", 2.55)],
    [(0, "G4", 1.2), (1.5, "B4", 1.15), (3, "A4", 3.54), (7, "E4", 0.74), (8, "A3", 3.4)],
]


def lane(events):
    parts = []
    end = 0
    for t, pitch, length, vel in sorted(events):
        gap = round(t - end, 7)
        if gap < 0 or t + length > END:
            raise ValueError((pitch, t, end))
        if gap:
            parts.append(f"R/{gap:.9g}b")
        parts.append(f"{pitch}/{length:.9g}b@{vel:.3f}")
        end = t + length
    if end < END:
        parts.append(f"R/{END - end:.9g}b")
    return " ".join(parts)


COIN = (0, 3, 6, 8)
GAPS = tuple(i for i in range(11) if i not in COIN)
TURNS = len(THEME)
RIPPLE = LAP * sum(n for _, n in FORM[:2])
BACK = LAP * sum(n for _, n in FORM[:5])
LAND = BACK + TURNS * 11 / 2
assert BACK == 216 and LAND == 260 and len(GAPS) == 7


def curve(points):
    return {"points": [[f"{t:g}b", v] for t, v in points]}


def ride(name, value, amount):
    return {"value": value, "mod": [{"src": "auto." + name, "amount": amount}]}


def negative(parts):
    # The four attacks and seven rests fill eleven eighths. Across eight
    # turns the rests sing Ebb seven times, starting one note earlier each turn.
    # All the strikes are noise. Tune a pipe on one side, strings on the other.
    contour = (-5, -3, 0, 2, 5, 3, 0, -2)  # semitones from E3
    pitch = {name: [(0, 0)] for name in ("salt", "sand")}

    def tap(t, pos, hand, vel, lower=False):
        name = ("salt", "sand")[hand]
        offset = contour[pos] - (lower and pos == 1)
        parts[name].append((t, "E3", 0.19, vel))
        # Retune while the other side rings. The 100 ms before each
        # strike lets the physical model settle to the next pitch.
        bends = pitch[name]
        bends.extend([(t - 0.25, bends[-1][1]), (t - 0.14, (offset + 5) / 10)])

    # Before Coin, cast a shadow of each attack it will leave out.
    # The second time read the same shadow in reverse.
    for n, at in enumerate((RIPPLE, BACK)):
        for i, slot in enumerate(GAPS):
            pos = 6 - i if n else i
            tap(at - (11 - slot) / 2, pos, (i + n) % 2, 0.31 + 0.052 * i)
    for turn in range(TURNS):
        for beat, slot in enumerate(GAPS):
            pos = (turn * len(GAPS) + beat) % TURNS
            t = BACK + (turn * 11 + slot) / 2
            tap(t, pos, pos % 2, LOUD[pos], turn >= 4)
    # Let the drums repeat the figure once in the open at the far side,
    # with a low thud on the four places formerly occupied by Coin.
    for i, slot in enumerate(GAPS):
        tap(LAND + slot / 2, 6 - i, i % 2, 0.77 - 0.057 * i, True)
    for name in ("heart", "brush", "froth", "chip", "splice", "clay", "cloud", "window"):
        parts[name][:] = [e for e in parts[name] if not BACK <= e[0] < LAND + 5.5]
    for slot in COIN:
        parts["heart"].append((LAND + slot / 2, "k", 0.34, 0.79 if slot else 0.96))
    # Take out the bass but keep the two notes of the cello's answer.
    for name in ("bed", "cello"):
        parts[name][:] = [
            e
            for e in parts[name]
            if not BACK + 22 <= e[0] < LAND
            or (name == "cello" and e[0] in (BACK + 3 * LAP + 7, BACK + 3 * LAP + 8))
        ]
    # The flute hears the changed third and takes it from the mbira.
    parts["breath"] = [
        (t, "C5" if BACK + 22 <= t < LAND and key == "C#5" else key, length, v)
        for t, key, length, v in parts["breath"]
    ]
    # Draw the high air in towards Coin. In the second passage let it
    # anticipate the *other* hand. Cut it off as the thumb strikes.
    for start in (RIPPLE, BACK):
        for i in range(TURNS):
            offset = 1.5 if (i >= 4) == (start == BACK) else 0
            t = start + i * 5.5 + offset
            parts["foam"].append((t - 1.25, "G4", 1.25, 0.54 + 0.084 * (i % 4)))
    return {name: curve(points) for name, points in pitch.items()}


# At the turn the right hand arrives a bar early. Rebuild the five
# absent strokes out of the time between echoes of the bell and the pedal.
HIGH = TURN * LAP
MELT = (1, 3, 6)
DRAIN = (2, 5, 7)
MIDI = (59, 61, 64, 66, 69, 67, 64, 62)


def surf(rising):
    heads = []
    bps = BPM / 60
    for j, i in enumerate((0, 4, 7)):
        at = HIGH + AT[i]
        # The seventh stroke is E again. Tie the last D back to itself.
        root = MIDI[(MELT if rising else DRAIN)[j]]
        hz = 440 * 2 ** ((root - 69) / 12)
        source = at - BAR if rising else HIGH
        # Take a different facet of each bell's attack for the return.
        depth = (13.5, 8.5, 25)[j] if rising else 44
        loud = ((0.85, 0.60, 0.79) if rising else (2.1, 2.1, 1.78))[j]
        next_note = HIGH + AT[(4, 7, 0)[j]] - BAR if j < 2 else HIGH + LAP
        duration = BAR if rising else next_note - at
        limit = duration - 0.075
        # Build out from the collision so the accelerating head lands
        # on the left hand. Each new interval is a little wider.
        offset = 0.075
        width = 1 / hz
        while offset < limit:
            when = at + (-offset if rising else offset)
            if offset > min(0.79, duration * 0.39):
                width *= 1.115
            size = min(width * 1.17, 0.012)
            u = offset / duration
            heads.append(
                {
                    "at": f"{when:.10f}b",
                    "from": f"{source + depth * bps / 1000:.9f}b",
                    "len": f"{size * 1000:.6f}ms",
                    "level": min(3.5, loud * (width * hz) ** 0.25),
                    "fade": f"{size * 310:.6f}ms",
                    "pan": 0.86 * math.tanh(4.8 * (u - (0.45 if rising else 0.30))),
                }
            )
            offset += bps * width
    heads.sort(key=lambda e: float(e["at"][:-1]))
    return {
        "fx": [
            "width width=0",
            {"type": "rollscore", "dry": 0, "gestures": heads},
            "hp cutoff=185",
            "lp cutoff=640" if rising else "lp cutoff=2950",
            "gain gain=1.8dB" if rising else "gain gain=.4dB",
            "reverb kind=chamber decay=1.42s predelay=25ms mix=.22",
        ]
    }


# The last D of the canon at unison. The cello is already offstage.
MEET = RETURN * LAP
BOW = MEET - LAP + 8
SHORE = MEET + LAP


def shells(tracks):
    tr = tracks["cello"]
    tr["sends"]["shell"] = "0dB"
    bed = tracks["bed"]
    bed["auto"]["leave"] = curve(
        [(0, 0), (MEET, 0), (MEET + BAR, 1), (SHORE - 0.25, 1), (SHORE, 0)]
    )
    bed["fx"].append({"type": "gain", "gain": ride("leave", "0dB", -8)})
    reed = tracks["window"]
    reed["auto"]["leave"] = curve([(0, 0), (MEET - 0.5, 0), (MEET, 1), (SHORE, 1)])
    reed["fx"].append({"type": "gain", "gain": ride("leave", "0dB", -14)})
    # The last two drops speak over the return. Don't lift their tails.
    bell = tracks["fixed"]
    pick = [(0, 0)]
    for off in (7, 8.5):
        t = SHORE + off
        pick.extend([(t - 0.14, 0), (t, 1), (t + 0.295, 1), (t + 0.57, 0)])
    bell.setdefault("auto", {})["shore"] = curve(pick)
    bell["fx"].append({"type": "gain", "gain": ride("shore", "0dB", 3.25)})
    tape = []

    # The cello answers backwards, turning each delay into an advance.
    for i in range(6):
        dt = 3 * BAR - AT[6 - i]
        span = AT[6 - i] - AT[5 - i]
        rate = -440 * 2 ** ((MIDI[7 - i] - 81) / 12) / 219.45
        tape.append(
            {
                "at": f"{MEET + dt:.7f}b",
                "from": f"{BOW + 2.86}b",
                "len": f"{span * 0.84:.8f}b",
                "speed": rate,
                "pitch": 12 * math.log2(-rate),
                "fade": "98ms",
                "level": 1.08,
                "pan": (-1) ** i * 0.48,
            }
        )

    # Stretch two cycles from A3 into D4. Repeat at an exact period
    # so that the eleven readers below can share one phase reference.
    d = 440 * 2 ** (-7 / 12)
    bps = BPM / 60
    at = SHORE - BAR
    rate = d / 219.45
    for i in range(int((BAR - 0.04) * d / bps)):
        tape.append(
            {
                "at": f"{at + i * bps / d:.10f}b",
                "from": f"{BOW + 1.221:.9f}b",
                "len": f"{2 / d:.9f}s",
                "fade": f"{1 / d:.9f}s",
                "speed": rate,
                "pitch": 12 * math.log2(rate),
                "level": 1.18 * min(1, (BAR - i * bps / d) * 5, i / 16),
            }
        )
    # The first tape now plays through the second. Eleven almost identical
    # tunings. Their phase offsets spell Coin without cutting the bow.
    reply = []
    count = len(COIN) + len(GAPS)
    step = 1 / 6
    period = count * step
    for j, n in enumerate((66, 64, 61)):
        start = END - (3 - j) * period
        for side in range(-(count // 2), count // 2 + 1):
            coeff = (
                sum(
                    complex(math.cos(x), math.sin(x))
                    for slot in COIN
                    for x in [-math.tau * side * (slot + 0.5) / count]
                )
                / count
            )
            angle = math.atan2(coeff.imag, coeff.real) % math.tau
            speed = (440 * 2 ** ((n - 69) / 12) + side * bps / period) / d
            reply.append(
                {
                    "at": f"{start:.9f}b",
                    "from": f"{at + 0.21 + bps * angle / (math.tau * d):.10f}b",
                    "len": f"{period / bps:.9f}s",
                    "fade": "18ms",
                    "speed": speed,
                    "pitch": 12 * math.log2(speed),
                    "level": 1.44 * abs(coeff),
                    "pan": 0.57 * (1 - j),
                }
            )
    return {
        "fx": [
            "width width=0",
            {"type": "rollscore", "gestures": tape, "dry": 0},
            {"type": "rollscore", "gestures": reply, "dry": 1},
            "hp cutoff=85",
            "lp cutoff=2350",
            "gain gain=2dB",
        ]
    }


def shoal(tracks):
    # The fourth harmonic of a bowed F#2. One continuous note.
    bps = BPM / 60
    count = len(COIN + GAPS)
    turn = count / 2
    start = RIPPLE - turn
    root = 440 * 2 ** (-5 / 12)
    src = 369.1
    tracks["cello"]["sends"]["shoal"] = "0dB"
    bow = {
        "at": f"{start - 1.5}b",
        "from": f"{start - 5.04}b",
        "len": f"{turn + 3.55}b",
        "pitch": 12 * math.log2(root / src),
        "speed": (root % 50) / src,
        "fade": "85ms",
    }
    taps = {}
    buses = {
        "shoal": {
            "out": "oar0",
            "sends": taps,
            "fx": [
                "width width=0",
                "filter kind=bp cutoff=369.1 q=18",
                {"type": "rollscore", "dry": 0, "gestures": [bow]},
            ],
        }
    }
    for k in range(count // 2 + 1):
        # Each sideband gets its phase from a short bend before the fader opens.
        coeff = (
            sum(
                complex(math.cos(a), math.sin(a))
                for slot in COIN
                for a in [-math.tau * k * (slot + 0.5) / count]
            )
            / count
        )
        phase = math.atan2(coeff.imag, coeff.real) / math.tau
        rate = k * bps / turn
        lead = (phase * bps - rate * 0.125) / 0.75
        # Over the last two gaps bring the phase to an integer, then stop.
        left = 0.85
        brake = RIPPLE - left
        used = phase + (turn - left) * rate / bps
        middle = 2 * (round(used + rate * left / 2 / bps) - used) * bps / left - rate / 2
        points = [
            (0, 0),
            (start - 1.25, 0),
            (start - 1, lead),
            (start - 0.5, lead),
            (start - 0.25, 0),
            (start, rate),
            (brake, rate),
            (brake + left / 2, middle),
            (RIPPLE, 0),
        ]
        gain = 20 * math.log10(abs(coeff) * (2 if k else 1))
        name = f"oar{k}"
        if k:
            taps[name] = "0dB"
        buses[name] = {
            "auto": {"bend": curve([(t, 0.5 + v / 6) for t, v in points])},
            "gain": f"{gain:.6f}dB",
            "out": "weir",
            "fx": [
                {"type": "freqshift", "kind": "dual", "shift": ride("bend", -3, 6), "mix": 1},
                "width width=0.33",
            ],
        }
    # Make room at the head of each hand. First a wooden E, then C# on the thumb.
    for name, bus, offset, db in (("wood", "hull", 0, 3.8), ("bead", "pearl", 1.5, 6.25)):
        t = RIPPLE + offset
        tracks[name]["out"] = bus
        catch = curve([(0, 0), (t - 0.1, 0), (t, 1), (t + 0.21, 1), (t + 0.55, 0)])
        buses[bus] = {"auto": {"catch": catch}, "gain": ride("catch", "0dB", db)}
    swell = curve(
        [
            (0, 0),
            (start - 0.12, 0),
            (start, 0.954),
            (start + 0.64, 0.954),
            (start + 1.1, 0.94),
            (RIPPLE - 0.93, 0.94),
            (RIPPLE - 0.16, 0.8),
            (RIPPLE + 0.28, 0.74),
            (RIPPLE + 0.94, 0.84),
            (RIPPLE + 1.36, 0.84),
            (RIPPLE + 1.55, 0),
        ]
    )
    rise = curve([(0, 0), (RIPPLE + 0.28, 0), (RIPPLE + 0.53, 0.11), (RIPPLE + 0.94, 1)])
    buses["weir"] = {
        "auto": {"swell": swell, "rise": rise},
        "gain": ride("swell", "-72dB", 76),
        "fx": [
            {
                "type": "freqshift",
                "kind": "bode",
                "shift": ride("rise", 0, 440 * 2 ** (4 / 12) - root),
                "mix": 1,
            },
            "hp cutoff=170",
            "lp cutoff=1420",
        ],
    }
    for name in ("bed", "cloud", "tide", "fixed", "breath", "brush", "heart", "froth", "cello"):
        tracks[name]["out"] = "inlet"
    hollow = curve(
        [
            (0, 0),
            (start - 0.25, 0),
            (start, 1),
            (RIPPLE - 0.3, 1),
            (RIPPLE, 0.36),
            (RIPPLE + 1.6, 0.36),
            (RIPPLE + 2, 0),
        ]
    )
    buses["inlet"] = {"auto": {"hollow": hollow}, "gain": ride("hollow", "0dB", -9)}
    return buses


def crossing(answers, turn=True, grip=1, offset=0):
    # The tail of the high note is not a second voice at the lower pitch.
    # Move the stopping point of the same string under a slowing bow.
    keys = {"C#4": 61, "B3": 59, "E3": 52, "A2": 45, "G3": 55, "F#3": 54, "C#3": 49, "B2": 47}
    motion = {k: [] for k in ("finger", "hair", "weight", "speed", "light", "noise", "veil")}
    events = []

    def put(name, points):
        for t, v in points:
            assert 0 <= v <= 1 and (not motion[name] or t > motion[name][-1][0]), (name, t, v)
            motion[name].append((t, round(v, 7)))

    for j, ((t, top, d, accent), (u, low, length, soft)) in enumerate(answers):
        end = u + length
        events.append((t, top, end - t, accent))
        distance = keys[top] - keys[low]
        rest = u - (t + d)
        change = 0.068 + 0.009 * distance
        push = (j + offset) % 2 == 0
        weight = 0.65 if push else 0.47
        tip = 0.21 if push else 0.11
        # Begin releasing the finger ahead of the change. Land slightly
        # under the note, settle, then let vibrato grow from the hand.
        finger = [
            (t - 0.03, 0),
            (t + d - 0.067, 0),
            (u - change, 0.002),
            (u - 0.038, distance * 0.046),
            (u - 0.006, (distance + 0.11) / 9),
            (u + 0.094, distance / 9),
        ]
        n = 0
        at = u + 0.24
        while at < end - 0.14:
            depth = min(0.138, 0.025 + n * 0.016) * min(1, (end - at) * 1.65)
            finger.append((at, (distance + (-1) ** n * depth) / 9))
            at += (BPM / 60) / (2 * (4.57 + 0.68 * min(1, n / 8)))
            n += 1
        put("finger", finger + [(end - 0.034, distance / 9), (end + 0.26, distance / 9)])
        put(
            "hair",
            [
                (t - 0.02, 0.145 if push else 0.23),
                (t + 0.16, 0.112 if push else 0.16),
                (t + d - 0.08, tip),
                (u + 0.06, tip + 0.025),
                (u + 0.52, 0.12),
                (end - 0.23, 0.21),
                (end + 0.18, 0.27),
            ],
        )
        put(
            "weight",
            [
                (t - 0.02, 0.42 * grip),
                (t + 0.045, 0.71 * grip),
                (t + d - 0.14, weight * grip),
                (t + d, 0.38),
                (u - 0.027, 0.26 if turn else weight),
                (u + 0.023, 0.74 if turn else 0.48),
                (u + 0.34, 0.53),
                (end - 0.69, 0.68),
                (end - 0.12, 0.48),
                (end, 0.19),
            ],
        )
        put(
            "speed",
            [
                (t - 0.02, 0.23 * grip),
                (t + 0.104, 0.76 * grip),
                (t + d - 0.13, (0.63 if push else 0.74) * grip),
                (t + d, 0.28 if turn else 0.48),
                (u - 0.024, 0.036 if turn else 0.46),
                (u + 0.089, soft + (0.18 if turn else -0.05)),
                (u + 0.37, soft),
                (end - 0.61, soft + 0.14),
                (end - 0.18, 0.49),
                (end, 0.08),
            ],
        )
        put(
            "light",
            [
                (t - 0.02, 0.69),
                (t + 0.09, 0.81),
                (t + d, 0.45),
                (u - 0.035, 0.29),
                (u + 0.071, 0.68),
                (u + 0.62, 0.57),
                (end - 0.79, 0.67),
                (end, 0.34),
            ],
        )
        put(
            "noise",
            [
                (t - 0.02, 0.62),
                (t + 0.064, 0.92),
                (t + 0.19, 0.32),
                (t + d, 0.18),
                (u - 0.03, 0.47 if turn else 0.19),
                (u + 0.035, 0.94 if turn else 0.38),
                (u + 0.14, 0.33),
                (end - 0.16, 0.25),
                (end, 0.49),
                (end + 0.095, 0.05),
            ],
        )
        put(
            "veil",
            [
                (t - 0.02, 0),
                (t + d - 0.061, 0),
                (t + d + 0.019, min(0.68, 0.21 + 0.56 * rest)),
                (u - 0.021, 0.74 if turn else 0.42),
                (u + 0.044, 0.055),
                (u + 0.6, 0.15),
                (end - 0.48, 0.025),
                (end - 0.05, 0.23),
                (end + 0.13, 0.83),
            ],
        )
    wood = {
        "type": "bowed",
        "pressure": ride("weight", 0, 1),
        "bow_speed": ride("speed", 0, 1),
        "bright": ride("light", 0, 1),
        "rosin": 0.52,
        "bite": 0.46,
        "vary": 0.11,
        "tune_sounding": True,
        "bow": {
            "body": "cello",
            "body_mix": 0.89,
            "pos": ride("hair", 0, 1),
            "stroke": 0,
            "stroke_hz": 0,
            "rebow": 0.59,
        },
    }
    grit = {"type": "noise", "color": "pink", "level": ride("noise", "-54dB", 27)}
    patch = {
        "play": {"gate": 1},
        "synth": {"pitch": ride("finger", 0, -9), "layers": [wood, grit], "amp": "17ms 0 1 270ms"},
    }
    return {
        "name": "elbow",
        "patch": patch,
        "score": lane(events),
        "gain": "-12.2dB",
        "pan": -0.08,
        "auto": {
            k: {"points": [[f"{t:.7f}b", v] for t, v in points]} for k, points in motion.items()
        },
        "fx": [
            "hp cutoff=55",
            {"type": "filter", "kind": "lp", "cutoff": ride("light", 1580, 1.42)},
            {"type": "gain", "gain": ride("veil", "0dB", -17)},
        ],
    }


def jetty(answers, solo):
    sweep = []
    surge = []
    gate = []
    blink = []
    wake = []
    for j, ((t, _, d, _), (u, _, length, _)) in enumerate(answers):
        end = u + length
        near = j % 2
        # The return picks up the quarter-beat slip of the canon. Move the
        # crest away from the hand twice, then bring it back in on the next three.
        crest = end + 0.19 + DRIFT * (0, 1, 2, 2, 1, 0)[j]
        wake.extend(
            [
                (t - 0.06, 0),
                (end - 0.51, 0),
                (end - 0.08, 0.41),
                (crest, 0.86 if j in (0, 2) else 1),
                (crest + 0.23, 0.77),
                (crest + 0.69, 0),
            ]
        )
        # At each change of direction, throw the end of the first note
        # and the turning bow across the water to the opposite arch.
        sweep.extend(
            [(t - 0.035, near), (t + d - 0.12, near), (u + 0.08, 1 - near), (end + 0.32, 1 - near)]
        )
        surge.extend(
            [
                (t - 0.035, 0.08),
                (t + d - 0.15, 0.59),
                (u + 0.035, 1),
                (u + 0.38, 0.18),
                (end - 0.64, 0.21),
                (end - 0.057, 0.84 if j in (3, 5) else 0.41),
                (end + 0.25, 0.15),
            ]
        )
        gate.extend([(t - 0.07, 0), (t - 0.018, 1), (end + 0.38, 1), (end + 0.53, 0)])
        blink.extend(
            [
                (t - 0.06, 0.14),
                (t + 0.34, 0.33),
                (u - 0.05, 0.74),
                (u + 0.35, 0.48),
                (end - 0.23, 0.69),
                (end + 0.42, 0.94),
                (end + 1.26, 0.54),
            ]
        )
    solo["auto"]["arch"] = curve(sweep)
    solo["auto"]["throw"] = curve(surge)
    solo["sends"] = {
        "quay": ride("arch", "-13dB", -9),
        "keel": ride("arch", "-23dB", 11),
        "backwash": ride("throw", "-16dB", 16),
    }
    solo["out"] = "inlet"
    walls = {}
    for name, delay, pan, hz in [("quay", 15.4, -0.8, 3100), ("keel", 31.7, 0.76, 1740)]:
        walls[name] = {
            "pan": pan,
            "fx": [
                "hp cutoff=135",
                f"lp cutoff={hz}",
                f"delay time={delay}ms feedback=0.12 mix=1 tone=1320",
            ],
        }
    walls["backwash"] = {
        "auto": {"open": curve(blink), "arch": curve(sweep), "crest": curve(wake)},
        "gain": ride("crest", "2dB", 15),
        "pan": ride("arch", 0.42, -0.84),
        "fx": [
            "hp cutoff=164",
            "lp cutoff=3400",
            {
                "type": "plate",
                "kind": "lex224",
                "decay": ride("open", 0.13, 0.29),
                "damp": ride("open", 0.59, -0.33),
                "drive": 0.24,
                "predelay": 0.36,
                "spread": 0.93,
                "mix": 1,
            },
            "hp cutoff=155",
            "lp cutoff=3900",
            {
                "type": "compressor",
                "key": "elbow",
                "threshold": "-33dB",
                "ratio": 4,
                "attack": "4ms",
                "release": "250ms",
            },
        ],
    }
    return walls, curve(gate)


# Four bars of three become six strokes of two. Leave the clocks running
# offstage: when the bells return they have drifted as if they had kept playing.
def undertow(parts):
    door = LAP // 2
    double = 3 * LAP
    first = RIPPLE - 2 * LAP
    crack = RIPPLE + 2 * LAP
    bridge = HIGH + LAP
    run = bridge + LAP
    last = MEET - 2 * LAP
    step = BAR * 2 // 3
    assert first == 60 and crack == 108 and last == 264
    rails = ("fixed", "tide")
    band = ("bed", "cloud", "heart", "brush", "clay", "chip", "splice", "froth", "window")

    def cut(names, a, b):
        for name in names:
            parts[name][:] = [e for e in parts[name] if not a <= e[0] < b]

    def play(name, at, notes):
        for dt, key, length, vel in notes:
            parts[name].append((at + dt, key, length, vel))

    cut(rails, door, first - DRIFT * (first // LAP))
    cut(rails, RIPPLE - DRIFT * (RIPPLE // LAP), HIGH - LAP - DRIFT * (TURN - 1))
    cut(rails, bridge - DRIFT * (TURN - 1), MEET - LAP - DRIFT)
    cut((*band, "breath", "cello"), door, first)
    cut(band, RIPPLE + step, HIGH - LAP)
    cut(("cello",), RIPPLE, HIGH - LAP)
    cut(band, bridge, BACK)
    cut(("breath",), bridge, BACK)
    cut(("breath",), BACK, BACK + 2 * LAP)
    cut((*band, "breath"), last, MEET)
    cut(("cello",), last, BOW - 1)
    parts["cello"] = [e for e in parts["cello"] if not bridge <= e[0] < BACK or e[0] % LAP >= 7]

    # Down a step, down a third, up a semitone. Hold C against an empty
    # downbeat. The first three calls refuse to finish on A.
    def call(at, voice="alto", top="C5", end=None, stretch=1):
        line = [
            (0, "E5", 0.57, 0.87),
            (0.75, "D5", 0.57, 0.77),
            (1.5, "B4", 1.10, 0.74),
            (2.75, top, 1.79, 0.86),
        ]
        if end:
            line.append((4.75, end, 1.12, 0.79))
        for dt, key, length, vel in line:
            low = voice == "window"
            pitch = key[:-1] + str(int(key[-1]) - 1) if low else key
            parts[voice].append((at + dt * stretch, pitch, length * stretch, vel))

    call(door)
    call(LAP, "window")
    play("bed", LAP, [(0, "F2", 4.58, 0.56), (5.5, "G2", 2.24, 0.51), (8, "E2", 2.92, 0.62)])
    play("cello", LAP, [(6, "A3", 1.41, 0.64), (7.75, "G3", 0.71, 0.5), (8.75, "B3", 2.42, 0.57)])
    call(2 * LAP, top="C#5")
    play(
        "window",
        2 * LAP,
        [
            (0, "G3,B3", 1.31, 0.58),
            (2.75, "E3,A3", 2.1, 0.68),
            (6, "F#3,B3", 0.73, 0.57),
            (7.5, "D3,A3", 0.6, 0.59),
            (9, "C3,G3", 1.6, 0.71),
        ],
    )
    play(
        "bed",
        2 * LAP,
        [
            (0, "G1", 2.25, 0.66),
            (2.75, "A1", 2.8, 0.73),
            (6, "B1", 1.35, 0.65),
            (7.5, "D2", 1.17, 0.58),
            (9, "F2", 1.59, 0.57),
        ],
    )
    for i in range(5):
        play("clay", double - (5 - i) * 1.5, [(0, "E3" if i % 2 else "A2", 0.22, 0.34 + 0.1 * i)])

    # A clipped, swung answer to every second thud. The low line anticipates
    # alternate landing. On the reprise let the drum repeat the 3+3+2.
    def race(at, turn, roots, count=6):
        for i, key in enumerate(roots[:count]):
            t = at + i * step
            play("bed", t, [(-0.25 if i % 2 else 0, key, 1.52 if i % 2 else 0.84, 0.69)])
            skip = 0.375 if turn and i % 3 == 1 else 0
            if crack <= at < HIGH:
                if not i % 2:
                    play(
                        "heart",
                        t,
                        [(0, "k", 0.24, 0.94), (0.75, "k", 0.18, 0.66), (1.5, "k", 0.17, 0.75)],
                    )
                else:
                    play("heart", t, [(skip, "k", 0.24, 0.94)])
            else:
                play("heart", t, [(skip, "k", 0.24, 0.94)])
            play("brush", t, [(1, "D3", 0.24, 0.89), (1.69, "A3", 0.11, 0.5)])
            play("froth", t, [(0.56, "E5", 0.12, 0.46), (1.56, "E5", 0.13, 0.65)])
            if i % 2:
                play("clay", t, [(0.75, "E3", 0.22, 0.64), (1.5, "A2", 0.19, 0.78)])
            if i == count - 1:
                for j in range(4 + i % 2):
                    play("splice", t, [(1 + j / 8, ("G4", "A4")[j % 2], 0.077, 0.82 - j * 0.085)])

    low = ("A1", "F2", "C2", "G1", "D2", "E2")
    race(double, False, low)
    call(double, end="A4")
    play("alto", double, [(6, "G4", 1.32, 0.77), (7.5, "B4", 0.35, 0.7), (8, "A4", 2.56, 0.83)])
    race(double + LAP, True, low[2:] + low[:2], 5)
    call(double + LAP, "window", end="G4")
    call(double + LAP + door, stretch=0.5)
    # Bare hands, no supporting pad: Coin and its displaced inhalations.
    play("bed", RIPPLE, [(5.5, "B1", 2.87, 0.59), (11, "E2", 3.94, 0.54), (16.5, "G1", 4.15, 0.61)])
    for j in range(3):
        play("heart", RIPPLE + (j + 1) * 5.5, [(0, "k", 0.32, 0.86)])
    # Halve the call on the second pass, leaving the thumb
    # and the log to finish the eleven. Last time, break off after two notes.
    for j in range(2):
        t = crack + j * LAP
        race(t, bool(j), low[::-1] if j else low, 6 - j)
        call(t, "window" if j else "alto", end="A4", stretch=1 - j / 2)
        play("chip", t, [(4.75, "A4", 0.12, 0.72), (6.25, "A4", 0.1, 0.65), (7, "A4", 0.11, 0.78)])
    play("alto", crack + LAP + door, [(0, "E5", 0.65, 0.8), (0.75, "D5", 1.13, 0.72)])

    # Come out of the surf in half time. Clear the floor for four
    # different endings to the same question, all played by the bow.
    call(bridge, "window", stretch=2)
    play("bed", bridge, [(5.5, "F2", 4.58, 0.56)])
    for j in range(4):
        t = run + j * LAP
        call(t, top=("C#5", "C5", "D5", "C#5")[j], stretch=1 if j != 2 else 0.5)
        if j == 2:
            call(t + 3, "window", stretch=0.5)
        if j:
            for i in range(j + 1):
                play("heart", t + i * step, [(0, "k", 0.26, 0.88)])
                play("brush", t + i * step, [(1, "D3", 0.21, 0.81)])
        play("bed", t, [(0, low[j], 2.38, 0.63), (2.75, ("A1", "C2", "G1", "A1")[j], 3.22, 0.56)])
        if j == 3:
            for i in range(9):
                play("clay", t, [(4 + i / 4, "E3", 0.13, 0.8 - i * 0.055)])
    # Two beats from the last kick of Coin. Bring the missing A
    # back under the major third. The bow takes the very last plunge.
    call(last + step, top="C#5", end="A4")
    race(last + step, False, ("A1", "C#2", "F#1", "D2", "E2"), 5)
    play("cloud", last + step, [(0, "G3,A3,B3,E4", 3.1, 0.52), (4, "A2,E3,C#4", 3.52, 0.59)])
    call(last + LAP, "window", top="C#5", end="A4")
    play("bed", last + LAP, [(0, "A1", 5.8, 0.43)])


def phrasing(line):
    # The low flute sounds at concert pitch. Retain the high piao for Ebb.
    # Blow through the first three notes on one breath. On a held note
    # spend what is left, and let the vibrato emerge as the air runs down.
    wind = [(0, 0)]
    vibrato = [(0, 0)]
    last = -1
    for t, _, length, vel in sorted(line):
        gap = t - last
        if gap > 0.8:
            wind.append((t - 0.66, 0))
        carry = gap <= 0.25
        start = wind[-1][1] if carry else 0.38
        pressure = min(0.99, 0.29 + vel * 0.74)
        long = length > 1.3
        wind.extend(
            [
                (t, start),
                (t + min(length * 0.2, 0.16), pressure),
                (t + length * 0.66, pressure * (0.79 if long else 0.98)),
                (t + length, 0.24 if long else 0.64),
            ]
        )
        vibrato.extend(
            [(t, 0.09), (t + length * 0.36, 0.15), (t + length * 0.85, 0.82 if long else 0.21)]
        )
        last = t + length
    return {"br": curve(wind), "lip": curve(vibrato)}


def front(tracks):
    # Lift the question into the space left by the bells. Step back for
    # the drifting canon and the old cello's tape source.
    for name, db in (("window", 4.5), ("wood", 4), ("bead", 4)):
        points = [(0, 0)]
        for a, b in (
            (LAP // 2, RIPPLE - 2 * LAP),
            (RIPPLE + 2, HIGH - LAP),
            (HIGH + LAP, BACK),
            (MEET - 2 * LAP + 2, MEET - LAP + 6),
        ):
            points.extend([(a - 0.4, 0), (a, 1), (b - 0.36, 1), (b, 0)])
        track = tracks[name]
        track.setdefault("auto", {})["front"] = curve(points)
        track["fx"].append({"type": "gain", "gain": ride("front", "0dB", db)})


def build_song():
    parts = defaultdict(list)
    motion = []

    def hit(name, t, pitch, length, velocity):
        parts[name].append((t, pitch, length, velocity))

    lap = 0
    for section, count in FORM:
        for row in range(count):
            start = lap * LAP
            distance = min(lap, RETURN - lap) * DRIFT if lap <= RETURN else 0
            motion.append([f"{start}b", round(0.18 + 0.56 * distance / BAR, 4)])
            open_water = section in ("line", "slack", "meet", "shore")
            crest = section in ("ripple", "break")
            current = PROGRESSIONS[section]
            harmony = current[row % len(current)]
            # The change in lap length happens in the last rest, not the internal rhythm.
            if lap <= RETURN:
                for i, (off, pitch, vel) in enumerate(zip(AT, THEME, LOUD, strict=True)):
                    # Leave the high-water line clear except for the two clocks and a low pedal.
                    if lap == TURN and i not in (0, 4, 7):
                        continue
                    length = 0.42 if i in (0, 4, 7) else 0.23
                    hit("fixed", start + off, pitch, length, vel)
                    hit("tide", start + off - distance, pitch, length, vel)
            else:
                # Under the final A, track one's falling notes emerge at twice their old spacing.
                for dt, pitch in zip(
                    [0, 0.75, 2, 3.5, 4.25], ["A4", "F#4", "E4", "C#4", "B3"], strict=True
                ):
                    hit("fixed", start + 2 * dt, pitch, 0.49, 0.72 - 0.07 * dt)
            # Track four's Coin in A Mixolydian and slow motion. Eight turns in 44 beats.
            # Swap the mbira and log after four turns; drop to C natural on the way out.
            if section in ("ripple", "break") and not row:
                for turn in range(8):
                    cycle = start + turn * 11 / 2
                    coins = ("E5", "C#5", "B4", "G4")
                    if turn % 4 == 3:
                        coins = ("A4", "C#5", "D5", "F#5")
                    if section == "break" and turn >= 4:
                        coins = (coins[0], "C5", *coins[2:])
                    for j, offset in enumerate(COIN):
                        high = (j + turn // 4 + int(section == "break")) % 2
                        pitch = coins[j][:-1] + str(int(coins[j][-1]) - (1 - high))
                        name = "bead" if high else "wood"
                        hit(
                            name,
                            cycle + offset / 2,
                            pitch,
                            (1.86 if section == "break" else 0.22) if high else 0.48,
                            0.70 if not j else 0.56,
                        )
            pass_on = section == "out" or (section == "break" and row % 2) or section == "meet"
            if section in ("in", "out", "break", "meet") and not (section == "in" and not row):
                index = (row + (2 if section == "out" else 0)) % len(ARCS)
                if section == "meet":
                    index = 3
                for j, (off, pitch, duration) in enumerate(ARCS[index]):
                    if lap == RETURN and j:
                        continue
                    # The fourth and fifth notes used to be in the flute. Pass them
                    # down one octave and bring them back to pitch at the meeting.
                    if pass_on and j >= 3:
                        answer = (
                            pitch if section == "meet" else pitch[:-1] + str(int(pitch[-1]) - 1)
                        )
                        hit("cello", start + off, answer, duration, 0.68 if j == 3 else 0.61)
                    else:
                        hit("breath", start + off, pitch, duration, 0.57 + 0.08 * (j % 3))
            if section in ("ripple", "out", "break"):
                # This five-eighth drum runs through the bar lines. Its phase survives each lap.
                for k in range(LAP * 2):
                    absolute = 2 * start + k
                    if absolute % 5 == 0:
                        hit("clay", start + k / 2, "A2" if absolute % 10 else "E3", 0.29, 0.83)
                    if crest and absolute % 7 == 3:
                        hit("chip", start + k / 2, "A4", 0.09, 0.62)
            if crest:
                # A pinched copy of the two highest notes ticks backwards across the seam.
                for group in range(2):
                    for i in range(6):
                        tick = start + (group + 1) * LAP / 2 - 1 + i * 0.125
                        hit("splice", tick, ("G4", "A4")[(i + row) % 2], 0.071, 0.84 - 0.085 * i)
            for bar, key in enumerate(harmony):
                t = start + bar * BAR
                root, answer, chord, light = VOICINGS[key]
                if section == "shore" and bar > 1:
                    continue
                if lap == TURN:
                    if bar == 0:
                        hit("bed", t, root, LAP - 0.68, 0.39)
                    continue
                end_cut = row == count - 1 and bar == 3 and not open_water
                if end_cut:
                    continue
                # The bass and cello interleave, leaving space for the bell fundamentals.
                hit("bed", t, root, 2.57 if open_water else 1.91, 0.48 if open_water else 0.72)
                if (not open_water and not (pass_on and bar >= 2)) or (
                    section == "slack" and bar % 2 == 0
                ):
                    hit("cello", t + 1.25, answer, 1.54, 0.66 if bar % 2 else 0.56)
                if lap and section != "shore" and lap != RETURN:
                    hit(
                        "cloud",
                        t + 0.19,
                        chord,
                        2.34 if not crest else 1.58,
                        0.51 + 0.06 * (bar % 2),
                    )
                if section in ("ripple", "break", "meet") and not (crest and bar % 2 == row % 2):
                    hit("window", t + 0.75, light, 0.83 if crest else 1.62, 0.68)
                    if bar % 2 and crest:
                        hit("window", t + 2.375, light.split(",")[0], 0.27, 0.47)
                if not open_water:
                    if section != "out" or bar % 2 == 0:
                        hit("heart", t, "k", 0.24, 0.94 if crest else 0.78)
                    if crest and (bar + row) % 2:
                        hit("heart", t + 2.25, "k", 0.18, 0.69)
                    hit("brush", t + (1.52 if bar % 2 else 2.04), "D3", 0.21, 0.68)
                    if crest:
                        hit("brush", t + 0.875, "A3", 0.10, 0.42)
                if lap and section != "shore" and lap != RETURN:
                    for slot in (1, 4, 7, 9) if crest else (3, 9):
                        if open_water and slot == 3:
                            continue
                        hit("froth", t + slot / 4, "E5", 0.12, 0.46 + 0.18 * (slot == 9))
            lap += 1
    assert lap * LAP == END
    root_lane = negative(parts)
    undertow(parts)
    tracks = []

    def part(name, patch, db, pan=0, send=None, fx=(), auto=None):
        track = {
            "name": name,
            "patch": patch,
            "gain": f"{db}dB",
            "pan": pan,
            "score": lane(parts.pop(name)),
        }
        if send is not None:
            track["sends"] = {"pier": f"{send}dB"}
        if auto:
            track["auto"] = {auto: {"points": motion}}
        if fx:
            track["fx"] = list(fx)
        tracks.append(track)

    # Detuned FM makes a second bell with a short metallic attack and a nearly pure tail.
    bell = {
        "synth": {
            "layers": [
                {"name": "rim", "audible": False, "ratio": 3.47},
                {
                    "pm": [
                        {
                            "from": "rim",
                            "depth": {
                                "value": 0.04,
                                "mod": [
                                    {"src": "auto.colour", "amount": 0.31},
                                    {"src": "env.tap", "amount": 0.88},
                                ],
                            },
                        }
                    ]
                },
                "sine ratio=2.004 level=-17dB",
            ],
            "env": {"tap": "a=1ms d=72ms s=0 r=40ms"},
            "amp": "a=3ms d=290ms s=0.28 r=430ms",
        }
    }
    sub = {
        "synth": {
            "layers": ["sine", "sine ratio=2 level=-7dB", "sine ratio=3 level=-12dB"],
            "amp": "a=48ms d=680ms s=0.66 r=320ms",
            "filters": ["lp cutoff=236 q=0.70"],
        }
    }
    air = {
        "synth": {
            "layers": [{"type": "noise", "color": "white", "level": 0.55}],
            "amp": "a=9ms d=90ms s=0.37 r=87ms",
        }
    }
    part("bead", "chime-mbira", -1.5, -0.32, -12, ["hp cutoff=380", "lp cutoff=4400"])
    part("wood", {"extends": "tiv-indyer"}, -9.5, 0.36, -13, ["hp cutoff=160", "lp cutoff=2300"])
    part("fixed", "bellows-air-celesta", -11.5, -0.49, -12, ["hp cutoff=200", "lp cutoff=5100"])
    part("tide", bell, -10.2, 0.53, -9, ["hp cutoff=200", "lp cutoff=6300"], "colour")
    part("bed", sub, -9.7, fx=["hp cutoff=29"])
    # Join the six answers that come down an octave from the flute.
    # Keep the original events for the low line and the last A on tape.
    line = sorted(
        n
        for n in parts["cello"]
        if 175 <= n[0] < 264 and n[1] in ("C#4", "B3", "E3", "A2", "G3", "F#3", "C#3", "B2")
    )
    answers = list(zip(line[::2], line[1::2], strict=True))
    assert len(answers) == 6
    solo = crossing(answers)
    walls, cover_bow = jetty(answers, solo)
    t = answers[0][0][0]
    solo["auto"]["rise"] = curve([(0, 0), (t - 0.24, 0), (t, 1), (t + 4, 1), (t + 5, 0)])
    solo["fx"].append({"type": "gain", "gain": ride("rise", "0dB", 4.75)})
    part("cello", "bellows-air-cello", -9, -0.08, -16, ["hp cutoff=55", "lp cutoff=1450"], "pos")
    tracks[-1]["auto"]["cover_bow"] = cover_bow
    tracks[-1]["fx"].append({"type": "gain", "gain": ride("cover_bow", "0dB", -120)})
    part("breath", "chamorro-piao", -9, 0.06, -9, ["hp cutoff=180", "lp cutoff=2750"])
    air_line = phrasing(parts["alto"])
    flute = {
        "synth": {
            "layers": [
                {
                    "type": "flute",
                    "flute": {
                        "kind": "alto",
                        "breath": ride("br", 0, 1),
                        "chiff": 0.48,
                        "bright": 0.49,
                        "spread": 0.36,
                        "vibrato": ride("lip", 0, 1),
                    },
                }
            ],
            "amp": "15ms 260ms 0.92 190ms",
        }
    }
    part("alto", flute, -11, 0.05, -14, ["hp cutoff=165", "lp cutoff=4800"])
    tracks[-1]["auto"] = air_line
    part("cloud", "juno-pad", -12, 0.04, -15, ["hp cutoff=145", "lp cutoff=1850"])
    part("window", "bellows-air-dx_tines", -10, -0.17, -10, ["hp cutoff=235"], "idx")
    part("heart", "909", -2)
    part(
        "brush",
        "bellows-air-jazz_brush",
        -5,
        0.22,
        -16,
        ["hp cutoff=240", "lp cutoff=8800"],
        "swirl",
    )
    part("clay", "makonde-mkulungwa", -3, -0.26, -14, ["hp cutoff=82"])
    part("chip", "selkup-tyldy", -4, 0.35, -12, ["hp cutoff=600"])
    part(
        "splice",
        "makonde-dimbila",
        -5,
        0.28,
        -14,
        [
            (
                "glitchbox kind=tensor activity=0.75 size=0.24 tone=0.63 "
                "pitch=0.58 spread=0.64 mix=0.49"
            ),
            "lp cutoff=4800",
        ],
    )
    part("froth", air, -9, -0.17, -15, ["hp cutoff=5900", "lp cutoff=14000"])
    # A seed against a hollow tube. The stroke has no pitched layer.
    seed = {
        "synth": {
            "layers": [
                {"type": "noise", "color": "pink"},
                {"type": "noise", "color": "white", "level": "-9dB"},
            ],
            "amp": "0.18ms 6ms 0 3ms",
        }
    }
    for name, kind, pan in (("salt", "tube", -0.53), ("sand", "string", 0.53)):
        part(
            name,
            seed,
            -11 if name == "salt" else -10,
            pan,
            -15,
            [
                {
                    "type": "resonator",
                    "kind": kind,
                    "freq": 164.813778,
                    "spread": 0.55,
                    "tune": ride("root", -5, 10),
                    "decay": ride("lift", 0.68, 0.31),
                    "bright": 0.44,
                    "mix": 1,
                },
                "hp cutoff=95",
                "lp cutoff=3350",
            ],
        )
        skin = tracks[-1]
        skin["auto"] = {
            "root": root_lane[name],
            "lift": curve(
                [(0, 0), (BACK, 0), (BACK + 22, 0.68), (LAND - 5.5, 1), (LAND + 5.5, 0.28)]
            ),
            "cross": curve([(0, 0), (BACK + 19, 0), (BACK + 25, 1), (LAND, 1), (LAND + 5.5, 0.5)]),
        }
        skin["pan"] = ride("cross", pan, -2 * pan)
        skin["sends"]["basin"] = ride("lift", "-19dB", 11)
    by_name = {t["name"]: t for t in tracks}
    by_name["bead"]["auto"] = {
        "reach": curve([(0, 0), (BACK - 1, 0), (BACK, 0.3), (BACK + 22, 0.67), (LAND, 1)])
    }
    by_name["bead"]["sends"]["basin"] = ride("reach", "-62dB", 55)
    front(by_name)
    foam = {
        "synth": {"layers": [{"type": "noise", "color": "white"}], "amp": "865ms 12ms 1 11ms"},
        "play": {"gate": 1.0},
    }
    part("foam", foam, -17, 0.0, -19, ["hp cutoff=5900", "lp cutoff=14600"])
    current = tracks[-1]
    wind = [(0, 0.5)]
    for at in (RIPPLE, BACK):
        wind.extend([(at - 2, 0.5), (at, 0.87), (at + 19, 0.87), (at + 24, 0.13), (at + 44, 0.5)])
    # Let the first swell stay under the busy kit, open it as the drums
    # disappear, then pull it back with the bass at the crossing.
    cover = curve(
        [(0, 0.49), (BACK - 3, 0.49), (BACK - 1.5, 0), (BACK + 18, 0), (BACK + 22, 1), (LAND, 1)]
    )
    current["auto"] = {"wind": curve(wind), "cover": cover}
    current["fx"].append({"type": "gain", "gain": ride("cover", "0dB", -6.5)})
    current["pan"] = ride("wind", -0.94, 1.88)
    floor = by_name["bed"]
    floor["auto"] = {
        "sink": curve(
            [
                (0, 0),
                (HIGH, 0),
                (HIGH + 0.4, 0.12),
                (HIGH + BAR, 1),
                (HIGH + 3 * BAR, 1),
                (HIGH + LAP - 0.75, 0),
                (END, 0),
            ]
        )
    }
    floor["fx"].append({"type": "gain", "gain": ride("sink", "0dB", -14)})
    for name, bus in (("tide", "rush"), ("bed", "ebb")):
        tr = by_name[name]
        tr.setdefault("sends", {})[bus] = "0dB"
    assert not parts
    tracks.append(solo)
    return {
        "meta": {
            "title": "The Tidemark",
            "artist": "chirpers",
            "album": "The Rain Index",
            "track": 3,
            "year": 2026,
        },
        "about": "Two bells lose the floor to a flute in twos. The bow answers four times.",
        "tempo": [{"at": "0b", "bpm": BPM, "meter": "3/4"}],
        "event_stable": True,
        "ceiling": "-1.2dB",
        "tail": "3s",
        "buses": {
            **walls,
            "shell": shells(by_name),
            **shoal(by_name),
            "rush": surf(True),
            "ebb": surf(False),
            "pier": {"fx": ["hp cutoff=220", "reverb kind=hall decay=3.3s mix=1 predelay=31ms"]},
            "basin": {
                "fx": [
                    "hp cutoff=167",
                    "delay time=11/16 feedback=0.23 ping_pong=true mix=1 tone=2750",
                    "tape warmth=0.34 mix=0.42",
                    "hp cutoff=168",
                    "reverb kind=chamber decay=2.2s mix=0.48",
                    "duck by=breath depth=-7dB attack=6ms release=243ms",
                ]
            },
        },
        "tracks": tracks,
        "master": {
            "fx": [
                "hp cutoff=26",
                "filter kind=lowshelf cutoff=135Hz gain=2.6dB",
                "filter kind=peak cutoff=95Hz q=1.7 gain=-2.4dB",
                "filter kind=peak cutoff=345Hz q=1.25 gain=-4.6dB",
                "filter kind=peak cutoff=1410Hz q=1.9 gain=-1.6dB",
                "filter kind=highshelf cutoff=6800Hz gain=1.25dB",
                "width width=1.16 mono_below=142",
                "gain gain=10.1dB",
                "limiter ceiling=-1.3dB release=110ms",
            ]
        },
    }


if __name__ == "__main__":
    default = Path(__file__).resolve().parents[3] / "songs/chirpers16-t3.yaml"
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else default
    out.write_text(json.dumps(build_song(), indent=2) + "\n")
