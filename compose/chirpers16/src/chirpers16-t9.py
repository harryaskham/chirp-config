"""The Rain Index, 09. The Negative of Rain: a five-beat photograph, slowly developed."""

import json
import math
import sys
from collections import defaultdict
from pathlib import Path

BPM = 72
BAR = 5
# The slow shutter opens around an empty centre. Four bars to one exposure.
LENGTH = 4
FORM = [
    ("silver", 2, "CCAB", 0.28),
    ("print", 2, "CABE", 0.48),
    ("ghost", 2, "AFCB", 0.64),
    ("negative", 1, "FFAG", 0.20),
    ("red", 2, "CAEB", 0.72),
    ("light", 3, "EABC", 0.95),
    ("after", 2, "FAEB", 0.53),
    ("wash", 2, "AAEE", 0.24),
]
END = sum(n for _, n, _, _ in FORM) * LENGTH * BAR
# Root, fifth, piano exposure, high trace of the chord to keep after the freeze.
COLOURS = {
    "C": ("C#2", "G#2", "E3,G#3,B3,D#4", "G#3,B3"),
    "A": ("A1", "E2", "C#3,G#3,B3,E4", "G#3,E4"),
    "B": ("B1", "F#2", "D#3,F#3,A3,C#4", "F#3,C#4"),
    "E": ("E2", "B2", "B2,G#3,B3,F#4", "G#3,F#4"),
    "F": ("F#1", "C#2", "A2,E3,A3,C#4", "A3,E4"),
    "G": ("G#1", "D#2", "B2,F#3,B3,D#4", "B3,D#4"),
}
# The first four pitches are the Coin contour in E, with the C and G sharpened.
SHADOW = ["E5", "C#5", "B4", "G#4"]
# The tune arrives in pieces, then against the frozen chord in a different register.
POSITIVE = [
    [(1.5, "G#4", 1.31), (3, "F#4", 0.61), (3.875, "E4", 1.03)],
    [(1.5, "B3", 0.66), (2.5, "C#4", 1.74)],
    [(1.5, "E4", 0.69), (2.5, "G#4", 1.03), (4, "B4", 0.78)],
    [(0.5, "A4", 1.78), (2.75, "F#4", 0.62), (3.75, "E4", 1.06)],
]


def score(events):
    out = []
    end = 0
    for t, pitch, length, loud in sorted(events):
        gap = round(t - end, 8)
        if gap < 0 or t + length > END:
            raise ValueError((pitch, t, length, end))
        if gap:
            out.append(f"R/{gap:.9g}b")
        # Hold both pedals for the full written duration. At the default
        # gate the button would come up before the last pressure accent.
        gate = "^gate=1" if length in (34.81, 19.78) else ""
        out.append(f"{pitch}/{length:.9g}b@{loud:.3f}{gate}")
        end = t + length
    if end < END:
        out.append(f"R/{END - end:.9g}b")
    return " ".join(out)


def start(name):
    first = next(i for i, row in enumerate(FORM) if row[0] == name)
    return sum(count * LENGTH * BAR for _, count, _, _ in FORM[:first])


WIDE = start("after")
NEG = start("negative")
LEFT = ("F#4", "E4", "B3", "C#4")
DELAYS = (7, 5, 3, 1)


def ride(name, base, amount):
    return {"value": base, "mod": [{"src": "auto." + name, "amount": amount}]}


def head(at, source, duration, speed, pan, level, pitch=0, fade="8ms"):
    return {
        "at": f"{at:g}b",
        "from": f"{source:g}b",
        "len": f"{duration:g}b",
        "speed": speed,
        "pitch": pitch,
        "level": level,
        "pan": pan,
        "fade": fade,
    }


def lens():
    # The four left-hand strikes arrive at the hinge together. Then
    # play each envelope backwards into a different bass piano key.
    lines = []
    for lag, side in zip(DELAYS, (0.78, -0.69, 0.57, -0.46), strict=True):
        source = WIDE - lag
        # The last pickup has a beat of history, not a beat and a half.
        length = min(1.52, lag - 0.27)
        lines.append(head(WIDE, source, 0.58, 1, side, 1.11, fade="4ms"))
        lines.append(
            head(WIDE + lag - length, source + length, length, -1, -side, 2.24, fade="4ms")
        )
    return {
        "fx": [
            "width width=0",
            {"type": "rollscore", "dry": 0, "gestures": lines},
            "hp cutoff=132",
            "lp cutoff=4900",
            "reverb kind=chamber decay=1.45s mix=0.19 predelay=22ms",
            "gain gain=1.5dB",
        ]
    }


def lantern():
    # The beat becomes a bass melody. Capture a fresh B every six beats.
    # Four varispeed heads play Coin from it. Flip the middle contour.
    lines = []
    for bar in range(4):
        t = NEG + BAR * (bar + 1)
        for i, tick in enumerate((0, 3, 6, 8)):
            k = 3 - i if bar % 2 else i
            at = t + tick / 4
            last = NEG + 6 * bar
            pitch = (5, 2, 0, -3)[k]
            speed = 2 ** (pitch / 12)
            side = (-1) ** i * 0.42
            duration = 0.46
            lines.append(head(at, last, duration, speed, side, 1.75, pitch, fade="12ms"))
            # Fold the tape at the middle of the bar. Each reversed
            # note ends as far from the fold as the original began.
            lines.append(
                head(
                    t + BAR - tick / 4 - duration,
                    last + duration * speed,
                    duration,
                    -speed,
                    -side,
                    1.36,
                    pitch,
                    fade="12ms",
                )
            )
    return {
        "fx": [
            "hp cutoff=65",
            "lp cutoff=155",
            "lp cutoff=162",
            {"type": "rollscore", "dry": 0, "gestures": lines},
            "gain gain=18dB",
        ]
    }


def develop(lanes):
    # Keep the downbeat piano and the gong's three against five.
    # Bring the sub back after two bars, as the glass takes over.
    for name in (
        "floor",
        "pull",
        "kick",
        "back",
        "silver",
        "brush",
        "hull",
        "split",
        "tongue",
        "veil",
        "drop",
        "reed",
        "image",
        "contact",
        "trace",
    ):
        lanes[name][:] = [e for e in lanes[name] if not WIDE <= e[0] < WIDE + 2 * BAR]
    for name in ("pull", "split", "back", "silver", "brush", "contact"):
        lanes[name][:] = [e for e in lanes[name] if not WIDE - DELAYS[0] <= e[0] < WIDE]
    # Hand the glass answer down two octaves. The treble glass arrives
    # after the low player as the room opens up again.
    for i, (note, distance) in enumerate(zip(LEFT, DELAYS, strict=True)):
        bass = note[:-1] + str(int(note[-1]) - 2)
        lanes["develop"].append((WIDE + distance, bass, 1.61, 0.75 + 0.05 * i))
        lanes["mirror"].append((WIDE + 2 * BAR + distance, note, 1.42, 0.64 - 0.04 * i))


RED = start("red")
PRINT = RED + 2 * BAR
WINDOW = WIDE + 2 * BAR


def expose(lanes):
    # The fourth fold meets Red. A single bar for the breath and the piano.
    for k in ("trace", "pull", "floor", "kick", "back", "tongue", "split", "brush"):
        lanes[k][:] = [e for e in lanes[k] if not RED <= e[0] < PRINT]
    for k in ("trace", "pull", "tongue", "split", "image"):
        lanes[k][:] = [e for e in lanes[k] if not PRINT <= e[0] < PRINT + 4 * BAR]
    # Sing what the held chord omits. The flute leaves before the
    # positive print takes over. Give the second negative to the glass.
    for pitch, step, size in zip(SHADOW, (0, 3, 6, 8), (3, 3, 2, 2), strict=True):
        # Sira's air column runs at four times the played frequency.
        finger = pitch[:-1] + str(int(pitch[-1]) - 2)
        lanes["image"].append((PRINT + step + 0.24, finger, size - 0.55, 0.84))
    for k in ("trace", "veil", "drop", "image"):
        lanes[k][:] = [e for e in lanes[k] if not WINDOW <= e[0] < WINDOW + 2 * BAR]
    for k, t, chord, n in [("strip", PRINT, SHADOW, 4 * BAR), ("plate", WINDOW, LEFT, 2 * BAR)]:
        lanes[k].append((t, ",".join(chord), n - 0.15, 0.68))


def notches(name):
    # Leave the strings vibrating. For each string find a delay which
    # is half a cycle out for it and near whole cycles for the rest.
    # At equal mix it vanishes. So do all its odd partials.
    wide = name == "plate"
    samples = (1751, 3131, 3789, 2338) if wide else (2439, 1169, 2770, 867)
    # (time, exposed note, negative). Start on a full chord at the glass.
    sequence = []
    if wide:
        sequence.append((WINDOW, -1, True))
        for i, lag in enumerate(DELAYS):
            sequence.append((WINDOW + lag, i, True))
    else:
        for i, step in enumerate((0, 3, 6, 8)):
            sequence.append((PRINT + step, i, True))
        for i, step in enumerate((0, 2, 4, 7)):
            sequence.append((PRINT + 2 * BAR + step / 2, 3 - i, False))
        for half in range(2):
            for i, step in enumerate((0, 3, 6, 8)):
                sequence.append((PRINT + 3 * BAR + half * BAR / 2 + step / 4, i, False))
    fx = []
    auto = {}
    for i, count in enumerate(samples):
        k = f"stop{i}"
        # Delay truncates to whole samples. Aim at the bin centre at 48 kHz.
        time = f"{(count + 0.5) / 48:.8f}ms"
        fx.append({"type": "delay", "time": time, "feedback": 0, "mix": ride(k, 0, 0.5)})
        auto[k] = []
    auto.update(swing=[], lift=[])
    for t, index, invert in sorted(sequence):
        for k, points in auto.items():
            if k == "swing":
                val = (0.15, 0.81, 0.36, 0.9)[index] if not wide else 0.08
            elif k == "lift":
                val = 0 if invert else 1
            else:
                val = int((int(k[-1]) == index) == invert)
            if not points:
                points.append(["0b", val])
            if val != points[-1][1]:
                points.extend([[f"{t - 0.13:g}b", points[-1][1]], [f"{t - 0.015:g}b", val]])
    fx.extend(
        [
            {"type": "gain", "gain": ride("lift", "0dB", 6)},
            {"type": "pan", "pan": ride("swing", -1, 2)},
        ]
    )
    # Take a breath at each change. After the stop opens the pitch
    # stays, but the sound rises and falls like a bellows.
    vapour = [["0b", 1]]
    for t, _, negative in sorted(sequence):
        vapour.extend(
            [
                [f"{t - 0.14:g}b", 1],
                [f"{t - 0.042:g}b", 0],
                [f"{t + 0.095:g}b", 0.46],
                [f"{t + (0.42 if negative else 0.21):g}b", 1],
            ]
        )
    auto["breath"] = vapour
    fx.insert(-1, {"type": "gain", "gain": ride("breath", "-16dB", 16)})
    patch = {
        "synth": {
            "layers": ["sine", "sine ratio=3 level=-16dB", "sine ratio=5 level=-27dB"],
            "amp": "a=85ms d=1s s=1 r=97ms",
        },
        "play": {"gate": 1},
    }
    return patch, fx, auto


# A narrow receiver on the piano. Tune one string of the dyad down
# to 96 Hz, reject its neighbour, then bring the strand back at the
# pitch of the last four knocks of One Stair Missing, an octave lower.
def radio(parts):
    keys = ((56, 59), (56, 59), (56, 64), (54, 61))
    rail = (54, 52, 47, 49)
    pick = []
    air = []
    blank = [["0b", 0]]
    drift = []

    def hz(n):
        return 440 * 2 ** ((n - 69) / 12)

    for i, pair in enumerate(keys):
        for j in range(BAR):
            t = i * BAR + j
            source = hz(pair[(i + j) % 2])
            dest = hz(rail[t % 4])
            if t and t % 3 == 0:
                blank.extend(
                    [
                        [f"{t - 0.16:g}b", 0],
                        [f"{t - 0.025:g}b", 1],
                        [f"{t + 0.77:g}b", 1],
                        [f"{t + 0.95:g}b", 0],
                    ]
                )
            drift.extend([[f"{t}b", t % 2], [f"{t + 0.62:g}b", t % 2]])
            for points, value in ((pick, 96 - source), (air, dest - 96)):
                points.extend([[f"{t}b", value], [f"{t + 0.85:g}b", value]])
    ring = parts["reply"]
    ring["auto"] = {"receive": {"points": [["0b", 1], ["19.72b", 1], ["20b", 0]]}}
    ring["sends"]["coil"] = ride("receive", "-100dB", 100)
    film = parts["film"]
    film["auto"]["receive"] = {"points": [["0b", 1], ["19.72b", 1], ["20b", 0]]}
    film["sends"]["dial"] = ride("receive", "-100dB", 100)

    # Mix both with a local oscillator, then select the same narrow band.
    # Pressure on each five-beat phrase comes after the two radios join.
    def feeder(source, pad, extra):
        return {
            "auto": {"tune": {"points": [[t, (v + 240) / 240] for t, v in source]}, **extra},
            "fx": [
                "width width=0",
                {"type": "freqshift", "kind": "bode", "shift": ride("tune", -240, 240), "mix": 1},
                f"gain gain={pad}dB",
                *["bp cutoff=96 q=28"] * 3,
            ],
            "out": "voice",
            "gain": "0dB",
        }

    hand = []
    for t in range(3, 20, 3):
        carrier = hz(47 + 2 * ((t // 3) % 2))
        hand.extend([[f"{t - 0.35:g}b", 96 - carrier], [f"{t + 1:g}b", 96 - carrier]])
    coil = feeder(hand, -61, {})
    dial = feeder(pick, -68, {"blank": {"points": blank}})
    # Stop the piano at the intermediate frequency. The same half-period
    # erases all six notes, even though the two sides change pitch.
    dial["fx"].append(
        {
            "type": "delay",
            "time": f"{250.5 / 48:.8f}ms",
            "feedback": 0,
            "mix": ride("blank", 0, 0.5),
        }
    )
    lift = []
    for t, level in enumerate((0, 4, 3, 3, 10, 3, 3, 3, 7, 5, 8, 7, 6, 9, 2, 4, 6, 5, 4, 5)):
        lift.extend([[f"{t}b", level / 10], [f"{t + 0.8:g}b", level / 10]])
    voice = {
        "auto": {
            "panorama": {"points": drift},
            "lift": {"points": lift},
            "shut": {"points": [["0b", 1], ["19.72b", 1], ["20b", 0]]},
            "play": {"points": [[t, v / 100] for t, v in air]},
        },
        "fx": [
            {"type": "gain", "gain": ride("shut", "-100dB", 100)},
            {"type": "gain", "gain": ride("lift", "-3dB", 10)},
            {"type": "freqshift", "kind": "bode", "shift": ride("play", 0, 100), "mix": 1},
            "hp cutoff=90",
            "lp cutoff=1200",
        ],
        "pan": ride("panorama", -0.36, 0.72),
    }
    return {"dial": dial, "coil": coil, "voice": voice}


def rake(parts):
    # Give one bar to a pair of shutters. Both follow the same two
    # gongs. Delay one gong by half a period to hear the other side.
    first = start("print") + BAR / 2
    speed = 13 * BPM / 60 / BAR
    buses = {}
    for tr, name, at, hz, tone, pad in (
        ("reply", "tin", first - 3.35, 277.6, 250, -34),
        ("bronze", "copper", first - 0.35, 246.8, 250 + speed, -34),
    ):
        parts[tr]["sends"][name] = "0dB"
        line = head(first - 0.25, at, BAR + 0.5, 0, 0, 1, 12 * math.log2(250 / hz))
        buses[name] = {
            "out": "sun",
            "sends": {"shade" if tr == "bronze" else "invert": "0dB"},
            "fx": [
                "width width=0",
                f"bp cutoff={hz} q=24",
                {"type": "rollscore", "dry": 0, "gestures": [line]},
                "bp cutoff=250 q=22",
                f"freqshift kind=bode shift={tone - 250:g} mix=1",
                f"gain gain={pad}dB",
            ],
        }
    buses["invert"] = {"fx": ["delay time=2ms feedback=0 mix=1"], "out": "shade"}
    for name in ("sun", "shade"):
        buses[name] = {"gain": "-120dB", "fx": ["width width=0"]}
    # The last hiss before the brush and the brush itself.
    for tr, name, key, src, at, pan, db in (
        ("silver", "rake", "shade", first - 1.63, first - 0.12, -0.69, 16),
        ("brush", "silk", "sun", first + 0.04, first + 0.12, 0.78, 13),
    ):
        parts[tr]["sends"][name] = "0dB"
        stroke = head(at, src, first + BAR - at, 0, 0, 1, -5, fade="36ms")
        turn = [["0b", 0], [f"{first:g}b", 0], [f"{first + BAR:g}b", 1]]
        # Opposite paths through the chord, meeting twice on B.
        down = name == "rake"
        pitch = (76, 73, 71, 68, 64, 68, 71) if down else (64, 68, 71, 73, 76, 73, 71)
        source, root, side, colour = (
            ("tin", 250, "paper", "dye") if down else ("copper", 250 + speed, "flint", "spark")
        )
        buses[source]["sends"][colour] = "0dB"
        bends = []
        for n, (l, r) in enumerate(
            zip((0, 3, 5, 6, 7, 8, 10), (3, 5, 6, 7, 8, 10, 13), strict=True)
        ):
            note = (440 * 2 ** ((pitch[n] - 69) / 12) - root) / 430
            for u in (l + 0.02, r - 0.06):
                bends.append([f"{first + u * BAR / 13:.7f}b", note])
        buses[colour] = {
            "auto": {"line": {"points": [["0b", bends[0][1]], *bends]}},
            "out": side,
            "fx": [{"type": "freqshift", "kind": "bode", "shift": ride("line", 0, 430), "mix": 1}],
            "gain": "6dB",
        }
        # Let the hiss bloom where the two lines cross, then fall back under the six Bs.
        bloom = [["0b", 0]]
        for i, value in ((0, 0), (5, 1), (8, 1), (10, 0), (13, 0)):
            bloom.append([f"{first + i * BAR / 13:.7f}b", value])
        buses[name] = {
            "out": side,
            "auto": {"bloom": {"points": bloom}},
            "fx": [
                "width width=0",
                {"type": "rollscore", "dry": 0, "gestures": [stroke]},
                {"type": "gain", "gain": ride("bloom", f"{db - 10}dB", 4)},
            ],
        }
        buses[side] = {
            "auto": {
                "turn": {"points": turn},
                "edge": {
                    "points": [
                        ["0b", 0],
                        [f"{first - 0.01:g}b", 0],
                        [f"{first + 0.02:g}b", 1],
                        [f"{first + BAR - 0.03:g}b", 1],
                        [f"{first + BAR:g}b", 0],
                    ]
                },
            },
            "gain": ride("edge", "-96dB", 101),
            "pan": ride("turn", pan, -2 * pan),
            "fx": [f"gate threshold=-23.55dB attack=2ms hold=1ms release=14ms key={key}"],
        }
    for tr in ("floor", "film", "trace", "drop", "image", "bronze", "brush", "silver"):
        parts[tr]["out"] = "tray"
    dip = [
        ["0b", 0],
        [f"{first - 0.45:g}b", 0],
        [f"{first - 0.06:g}b", 1],
        [f"{first + BAR:g}b", 1],
        [f"{first + BAR + 0.20:g}b", 0],
    ]
    buses["tray"] = {"auto": {"dip": {"points": dip}}, "gain": ride("dip", "0dB", -17)}
    # Let the brush close to the mic through the two shutters. Keep
    # its feed to the loop and the hall level as the player leans in.
    brush = parts["brush"]
    brush["auto"]["close"] = {
        "points": [["0b", 0], ["42.3b", 0], ["42.49b", 1], ["46.39b", 1], ["46.68b", 0]]
    }
    brush["gain"] = ride("close", "-7dB", 10)
    for send, level in brush["sends"].items():
        brush["sends"][send] = ride("close", level, -10)
    return buses


def airway(origin, soft=None, reset=False):
    # All times relative to the chord. The four holes fall in 3+3+2+2.
    # Closing a hole changes pitch quickly and the air column more slowly.
    rows = []
    store = 1
    wet = 0
    jet = 0
    target = 0
    pitch = 0
    for step in range(1021):
        t = step / 100
        i = sum(t >= a + 0.09 for a in (3, 6, 8))
        start = (0, 3, 6, 8)[i]
        length = (3, 3, 2, 2)[i]
        age = t - start - 0.24
        left = length - 0.55 - age
        if step == start * 100 + 9:
            target = (0, -3, -5, -8)[i]
            if reset:
                store, wet, jet = 1, 0, 0

        def edge(x):
            return 0.5 + 0.5 * math.tanh(x)

        gate = edge((age - 0.008) / 0.027) * (1 - edge((0.045 - left) / 0.072))
        tongue = math.exp(-(((age - 0.037) / 0.047) ** 2))
        velocity = (0.74, 0.84, 0.73, 0.86)[i]
        effort = velocity * (0.79 + 0.14 * math.sin(3.1 * age + 0.33 * i) + 0.14 * tongue)
        if i == soft:
            effort *= 0.44
        # The player sheds head pressure and warms the tube, even when
        # a finger is moving. No inhale in the little gaps.
        flow = gate * effort * (0.76 + 0.24 * store)
        store -= 0.00124 * flow
        wet += 0.012 * (flow - wet)
        change = 0.17 * (flow - jet)
        jet += change
        pitch += 0.36 * (target - pitch)
        lean = 0.17 * (store - 1) + 0.135 * wet + 0.07 * (jet - wet)
        leak = 0.20 * edge((age - 0.13) / 0.04) * (1 - edge((0.14 - left) / 0.04))
        offset = lean - 0.14 * tongue - 0.07 * (1 - gate) + 0.018 * math.sin(14 * t + 2.7 * wet)
        pressure = 0.038 + 0.91 * jet
        rolled = 0.018 + 0.18 * abs(change) + (0.47 if i == 2 else 0.12) * tongue
        vibrato = 0.045 + leak + 0.48 * wet * edge((age - 0.34) / 0.12)
        mix = -4.6 + 5.6 * gate + 1.9 * tongue - 13 * (1 - gate)
        # As the reed's onset fades, let progressively more edge through.
        mist = -16 + 14 * gate + 3.2 * tongue + 14 * wet + 0.59 * t
        rows.append((t, pitch + offset, pressure, rolled, vibrato, mix, mist, store, wet))
    return {
        name: {"points": [[f"{origin + r[0]:.6f}b", round(r[k], 7)] for r in rows]}
        for k, name in enumerate(
            ("hole", "column", "roll", "wave", "mouth", "mist", "lung", "heat"), 1
        )
    }


def airway_patch():
    def move(name, value):
        return {"value": value, "mod": [{"src": "auto." + name, "amount": 1}]}

    return {
        "synth": {
            "amp": "a=12ms d=0ms s=1 r=105ms",
            "pitch": move("hole", 0),
            "layers": [
                {
                    "type": "flute",
                    "level": move("mouth", "-13dB"),
                    "flute": {
                        "kind": "concert",
                        "bright": 0.78,
                        "chiff": 0.31,
                        "spread": 0.33,
                        "breath": move("column", 0),
                        "flutter": move("roll", 0),
                        "vibrato": move("wave", 0),
                    },
                },
                {
                    "type": "yami",
                    "semi": -24,
                    "level": move("mist", "-9dB"),
                    "yami": {
                        "kind": "sira",
                        "bite": move("column", 0),
                        "lanyu": 0.5,
                        "mivanwa": 0.56,
                        "spread": 0.67,
                        "sustain": 0.67,
                    },
                },
            ],
        }
    }


def darkroom(tracks):
    def lane(points):
        return {"points": [["0b", points[0][1]], *[[f"{PRINT + t:.6f}b", v] for t, v in points]]}

    image = next(tr for tr in tracks if tr["name"] == "image")
    image["auto"]["mask"] = lane([(-0.04, 0), (0.16, 1), (13, 1), (14, 0)])
    image["fx"].append({"type": "gain", "gain": ride("mask", "0dB", -120)})
    air = airway(PRINT)
    # The double track is a single breath. The old image still plays
    # both sides of the exposure. No changes to the strings or gates.
    player = {
        "name": "breathing",
        "patch": airway_patch(),
        "score": score([(PRINT + 0.08, "E5", 9.73, 0.84)]),
        "gain": "-8dB",
        "pan": 0.08,
        "auto": {**air, "hinge": lane([(5.99, 0), (6.27, 1), (7.59, 1), (7.96, 0)])},
        "fx": [
            "hp cutoff=173",
            "lp cutoff=7600",
            {
                "type": "filter",
                "kind": "peak",
                "cutoff": 3200,
                "q": 0.9,
                "gain": ride("heat", "-1dB", 3),
            },
            {"type": "gain", "gain": ride("lung", "2dB", -2)},
            {"type": "gain", "gain": ride("hinge", "0dB", 2.2)},
        ],
        "sends": {"tile": "-4dB", "beam": "-5dB", "fixer": "1dB", "spool": "0dB"},
    }
    tracks.append(player)

    def reflection(ms, pan, hz):
        return {
            "gain": "-8dB",
            "pan": pan,
            "fx": ["hp cutoff=490", f"delay time={ms}ms feedback=0.05 mix=1 tone={hz}"],
        }

    # Three half-cycles. Short enough to follow the drifting player.
    auto = {}
    chain = []
    lift = []
    spread = []
    tape = []
    for i, (start, length, samples) in enumerate(
        zip((0, 3, 6, 8), (3, 3, 2, 2), (109, 130, 146, 173), strict=True)
    ):
        k = f"silver{i}"
        end = start + length
        auto[k] = lane([(start + 0.08, 0), (start + 0.2, 1), (end - 0.76, 1), (end - 0.45, 0)])
        chain.append(
            {
                "type": "delay",
                "time": f"{(samples + 0.5) / 48:.8f}ms",
                "feedback": 0,
                "mix": ride(k, 0, 0.5),
            }
        )
        lift.extend(
            [
                (start, 0),
                (start + 0.34, 0.18),
                (end - 0.82, 0.38),
                (end - 0.41, 1),
                (end - 0.04, 0.64),
            ]
        )
        spread.extend([(start, 0.09), (end - 0.49, (4 - i) / 4)])
        # Reverse the row over five beats. A rising pitch returns as the
        # corresponding string switches back on, but from the other wall.
        tape.append(
            {
                "at": f"{PRINT + 10 + (10 - end) / 2:.6f}b",
                "from": f"{PRINT + end - 0.34:.6f}b",
                "len": f"{length * 0.46:.6f}b",
                "speed": -1,
                "level": 0.65 + i * 0.12,
                "pan": (0.73, -0.75, 0.51, -0.59)[i],
                "fade": f"{length * 0.17:.6f}b",
            }
        )
    auto["wash"] = lane(lift)
    auto["silvering"] = lane(spread)
    return {
        "tile": reflection(9.8, -0.82, 3390),
        "beam": reflection(27.3, 0.67, 2300),
        "fixer": {
            "gain": ride("wash", "-5dB", 11),
            "auto": auto,
            "fx": [
                "hp cutoff=345",
                *chain,
                {
                    "type": "plate",
                    "kind": "lex224",
                    "spread": 0.86,
                    "mix": 1,
                    "damp": ride("silvering", 0.56, -0.37),
                    "decay": ride("silvering", 0.2, 0.33),
                },
                "lp cutoff=6500",
                "compressor key=breathing threshold=-38dB ratio=4 attack=4ms release=220ms",
            ],
        },
        "spool": {
            "gain": "2dB",
            "fx": [
                "width width=0",
                {"type": "rollscore", "dry": 0, "gestures": tape[::-1]},
                "hp cutoff=290",
                "lp cutoff=3800",
            ],
        },
    }


# The empty shoe. Hold the last beat of five back until the band returns.
SHOE = ("E4", "E4", "C#4", "B3")
LIFT = ("G#4", "G#4", "F#4", "E4")
LOW = ("C#4", "C#4", "B3", "G#3")
QUESTION = ("E4", "E4", "F#4", "G#4")
LIMP = (0, 1.5, 2, 3.5)


def missing(bar):
    # Accent every third brush across the barline. Let the box take
    # three of those accents, walking the omission round the pattern.
    accents = [k for k in range(13) if (k + bar) % 3 == 0]
    return (accents[0], accents[2], accents[3])


def shoe(lanes):
    def clear(a, b, keep):
        for key, events in lanes.items():
            if key not in keep:
                events[:] = [e for e in events if not a <= e[0] < b]

    # The radio signs off into a close, unaccompanied repeat.
    clear(10, 20, ("film",))
    clear(20, 30, ())
    clear(30, 40, ("film", "floor", "silver"))
    clear(40, 50, ("film", "floor", "silver", "brush", "bronze", "drop", "image", "trace"))
    clear(50, 70, ("floor", "bronze", "brush"))
    clear(70, 75, ("film", "image"))
    clear(75, 85, ("source", "contact", "mirror", "film", "bronze"))
    clear(85, 100, ("hull", "tongue", "bronze", "silver"))
    clear(100, 115, ("film", "image", "reed", "tongue", "hull", "bronze", "floor", "brush", "kick"))
    clear(115, 120, ("contact", "floor"))
    clear(120, 140, ("bronze", "reed"))
    clear(140, 150, ("image", "bronze", "film"))
    clear(150, 170, ("strip", "image"))
    clear(170, 180, ("split", "kick", "floor", "back", "pull", "contact", "hull"))
    clear(180, 185, ("kick", "back", "pull", "floor", "hull", "split", "silver", "brush"))
    clear(185, 220, ())
    clear(220, 235, ("hull", "split", "tongue", "pull", "back", "silver", "bronze"))
    clear(235, 240, ("source", "bronze"))
    clear(250, 260, ("plate", "mirror", "bronze", "floor"))
    clear(260, 280, ("bronze", "reed", "brush", "hull", "floor"))
    clear(280, 300, ("film", "reed", "drop"))
    clear(300, 310, ("film", "floor"))

    # Leave the old shutter's two gongs intact but let the radio
    # button come up before the lone box.
    def hit(name, t, p, d, v):
        lanes[name].append((t, p, d, v))

    for i, key in enumerate("ABC"):
        root, fifth, *_ = COLOURS[key]
        t = 85 + BAR * i
        for j, off in enumerate(LIMP):
            hit("floor", t + off, fifth if j == 3 else root, (0.97, 0.32, 1.23, 0.31)[j], 0.69)
            hit("kick", t + off, "k", 0.21, 0.93 if j % 2 == 0 else 0.54)
        hit("back", t + 2.04, "s", 0.14, 0.77)
    for t in range(50, 70, 5):
        hit("hull", t, "B2", 0.16, 0.83)
        hit("hull", t + 1.5, "E3", 0.15, 0.59)
        hit("tongue", t + 2, "E4", 0.21, 0.67)
        hit("tongue", t + 3.5, "G#4", 0.17, 0.53)
    for i, key in enumerate("EAB"):
        t = 220 + 5 * i
        root, fifth, *_ = COLOURS[key]
        for j, k in enumerate((*LIMP, 4)):
            hit("kick", t + k, "k", 0.17, (0.94, 0.59, 0.72, 0.63, 0.98)[j])
            hit(
                "floor",
                t + k,
                root if j != 3 else fifth,
                (1.28, 0.38, 1.13, 0.28, 0.8)[j],
                0.67 if j != 4 else 0.88,
            )
    for j in range(4):
        t = 200 + 5 * j
        for k in range(13):
            if k in missing(j):
                continue
            strong = (k + j) % 3 == 0
            hit(
                "brush",
                t + (k + 0.5) * 5 / 13,
                "D3" if strong else "A3",
                0.125,
                0.79 if strong else 0.56,
            )
    hit("floor", 200, "E1", 19.78, 0.52)
    # One button. Make a long diminuendo, let the reed fall under
    # speaking pressure, catch it again. Draw the limp with one arm.
    bellows = defaultdict(list)

    def mark(t, force, edge, shutter, throw):
        for name, v in zip(
            ("arm", "leather", "grill", "gap"), (force, edge, shutter, throw), strict=True
        ):
            assert not bellows[name] or t > float(bellows[name][-1][0][:-1]), (t, name)
            bellows[name].append([f"{t:.9f}b", round(v, 5)])

    def button(t, p, d, v, pressure, send=0):
        hit("veil", t, p, d, v)
        mark(t - 0.024, 0.16, 0.26, 0.29, send)
        mark(t + min(0.11, d * 0.26), pressure, 0.95 * pressure, 0.86 * pressure, send)
        mark(t + 0.62 * d, pressure * 0.82, 0.31, 0.69, send)
        mark(t + 0.96 * d, 0.19, 0.13, 0.17, send)

    def phrase(t, shape=SHOE, step=1, land=None, force=1, send=1):
        for k, (off, p, d) in enumerate(zip(LIMP, shape, (1.23, 0.34, 1.32, 0.32), strict=True)):
            button(
                t + off * step,
                p,
                d * step,
                (0.85, 0.68, 0.93, 0.76)[k],
                (0.86, 0.57, 0.94, 0.76)[k] * force,
                send if k == 3 else 0,
            )
        if land:
            button(t + 4 * step, land, 0.78 * step, 0.96, 0.99)

    phrase(10, step=2, force=0.82, send=0)
    phrase(20, send=0)
    phrase(25, LOW)
    phrase(30, LIFT)
    phrase(35, QUESTION)
    for i, shape in enumerate((SHOE, LOW, SHOE, QUESTION)):
        phrase(50 + 5 * i, shape, force=1 - 0.05 * i)
    phrase(70, ("B3", "B3", "C#4", "E4"), send=0)
    for i, shape in enumerate((LIFT, SHOE, LOW)):
        phrase(85 + 5 * i, shape)
    phrase(115, QUESTION)
    phrase(120, LOW, step=2)
    phrase(130, SHOE, step=2)
    phrase(170, QUESTION)
    phrase(175, LIFT)
    phrase(180, SHOE, send=0)
    hit("veil", 185, "E4", 34.81, 0.89)
    mark(184.98, 0.18, 0.26, 0.25, 0)
    mark(185.26, 0.89, 0.76, 0.81, 0)
    mark(187.75, 0.53, 0.23, 0.6, 0)
    mark(189.25, 0.035, 0.11, 0.15, 0)
    mark(190.62, 0.035, 0.13, 0.15, 0)
    mark(191.31, 0.82, 0.37, 0.69, 0)
    mark(194.69, 0.04, 0.12, 0.19, 0)

    def pump(at, v):
        mark(at - 0.096, 0.06, 0.19, 0.18, 0)
        mark(at + 0.029, v, 0.84, 0.91, 0)
        mark(at + 0.17, 0.79 * v, 0.36, 0.69, 0)
        mark(at + 0.31, 0.08, 0.15, 0.27, 0)

    for off, v in zip(LIMP, (0.96, 0.7, 1, 0.81), strict=True):
        pump(195 + off, v)
    for j in range(4):
        for k, v in zip(missing(j), (0.98, 0.74, 0.91), strict=True):
            pump(200 + 5 * j + (k + 0.5) * 5 / 13, v)
    # The missing foot is a new high note instead of another echo.
    for i, (shape, high) in enumerate(((SHOE, "E5"), (LIFT, "C#5"), (QUESTION, "B4"))):
        phrase(220 + 5 * i, shape, land=high, send=0)
    button(235, "G#4", 3.87, 0.87, 0.86)
    phrase(260, LOW, step=2)
    phrase(270, SHOE, step=2)
    phrase(280, LIFT)
    phrase(285, SHOE, force=0.82)
    phrase(290, LOW, step=2, force=0.73)
    phrase(300, SHOE, step=2, land="E4", force=0.72, send=0)
    return bellows


def box(part, tracks, air):
    reed = {
        "chamber": "bandoneon",
        "ranks": "double",
        "detune": 4.8,
        "sag": 37,
        "valve": 0.67,
        "air": 0.58,
        "bellows": ride("arm", 0, 1),
        "bite": ride("leather", 0.06, 0.92),
        "bright": ride("grill", 0.09, 0.88),
    }
    part(
        "veil",
        {"synth": {"layers": [{"type": "reed", "reed": reed}], "amp": "6ms 192ms .96 76ms"}},
        -4,
        0,
        fx=[
            "hp cutoff=110",
            "lp cutoff=8100",
            "compressor threshold=-21dB ratio=2 attack=18ms release=140ms",
        ],
        auto=air,
    )
    tracks[-1]["sends"] = {"heel": ride("gap", "-120dB", 122), "stairs": "-13dB", "wheel": "-10dB"}
    fan = [
        [f"{t}b", v]
        for t, v in (
            (0, 0),
            (67, 0),
            (70, 1),
            (72, 0),
            (119, 0),
            (132, 0.7),
            (139, 0),
            (184, 0),
            (188, 1),
            (191, 1),
            (194, 0),
            (201, 0),
            (216, 0.83),
            (218, 1),
            (225, 0),
            (270, 0),
            (280, 0.44),
            (305, 0),
        )
    ]
    return {
        # At 72 bpm the last short note can be its own fifth beat.
        "heel": {
            "gain": "-4dB",
            "pan": 0.36,
            "fx": [
                "width width=0",
                "hp cutoff=270",
                "delay time=416.666667ms mix=1 tone=3800 feedback=0",
            ],
            "sends": {"stairs": "-7dB"},
        },
        "wheel": {
            "auto": {"fan": {"points": fan}},
            "gain": ride("fan", "0dB", 9),
            "fx": [
                "width width=0",
                "hp cutoff=150",
                {
                    "type": "rotary",
                    "speed": ride("fan", 0.02, 0.94),
                    "doppler": 1.24,
                    "depth": 0.95,
                    "inertia": 0.81,
                    "spread": 0.84,
                    "mix": 1,
                },
            ],
        },
        "stairs": {
            "pan": -0.29,
            "fx": [
                "hp cutoff=210",
                {
                    "type": "spring",
                    "kind": "vermona",
                    "dwell": 0.43,
                    "tone": 0.54,
                    "drip": 0.83,
                    "decay": 1.57,
                    "mix": 1,
                },
                "lp cutoff=4500",
                "compressor key=veil threshold=-32dB ratio=5 attack=2ms release=166ms",
            ],
        },
    }


def build_song():
    lanes = defaultdict(list)
    freeze = []
    aperture = []

    def play(name, t, pitch, length, velocity):
        lanes[name].append((t, pitch, length, velocity))

    def control(at, val):
        freeze.append([f"{at:g}b", val])

    bar = 0
    for section, count, keys, amount in FORM:
        for row in range(count):
            for j, key in enumerate(keys):
                t = bar * BAR
                root, fifth, chord, upper = COLOURS[key]
                bright = section in ("red", "light")
                # Reflect the last four mbira notes from track 8 around the first
                # downbeat of Ghost. Stretch the same mirror across the return.
                if section in ("ghost", "after") and not (row or j):
                    unit = 1 if section == "ghost" else 2
                    for i, pitch in enumerate(LEFT):
                        delta = DELAYS[i] * unit / 2
                        play("source", t - delta, pitch, 0.61 * unit, 0.69 - 0.04 * i)
                        if section == "ghost":
                            play("mirror", t + delta, pitch, 0.78, 0.54 + 0.04 * i)
                suspended = section == "ghost" and not (row or j)
                drums = bright or (section in ("ghost", "after") and not suspended)
                last = j == LENGTH - 1 and row == count - 1
                end = last and section == "wash"
                aperture.append([f"{t}b", round(amount * (0.88 + j * 0.04), 4)])
                # Lock the last two seconds of tape. Keep the dry attack of the next
                # voicing separate; on the return the ice clears a full beat earlier.
                hold = 3.94 if section in ("after", "wash") else 4.94
                control(t, 0)
                shutter = 0.75 if not drums else (1.25 if j % 2 else 0.875)
                control(t + shutter - 0.0625, 0)
                control(t + shutter, 1)
                control(t + hold - 0.0625, 1)
                control(t + hold, 0)
                # Begin and end on bare intervals, opening the aperture in the second phrase.
                bare = (section == "silver" and not row) or (section == "wash" and row)
                play("film", t, upper if bare else chord, 1.84, 0.41 + 0.24 * amount)
                if (not bare and not suspended) or end:
                    play("trace", t + 2.125, upper, 1.76 if not end else 1.39, 0.45 + 0.12 * amount)
                if section not in ("negative", "red") and not end and not suspended:
                    # The reflection falls a beat behind in the second half of the wash.
                    dt = 3.5 if section == "wash" and row else 2.5
                    play("drop", t + dt, SHADOW[j], 0.81 if not bright else 0.32, 0.68)
                    if section == "light" and row == 1:
                        # Two reflections, the last a descending octave.
                        pitch = SHADOW[j][:-1] + str(int(SHADOW[j][-1]) - 1)
                        play("drop", t + 3.75, pitch, 0.22, 0.44)
                if section in ("print", "ghost", "red", "light", "after"):
                    for i, (off, note, length) in enumerate(POSITIVE[j]):
                        if section == "print" and i > row:
                            continue
                        if section == "after" and j == 3:
                            continue
                        if suspended or (section == "ghost" and row == 1 and j < 2):
                            continue
                        if section == "light" and row == 2:
                            # Open the last chorus out to the fifth, with the high B held.
                            if i == 0:
                                play("image", t + 0.5, SHADOW[j], 2.75, 0.72)
                            continue
                        play("image", t + off, note, length, 0.58 + 0.08 * (i == 0))
                if section == "light" and row == 2:
                    # Contact sheet. The missing pulses move along the strip of nine cuts.
                    for slot in range(9):
                        if slot % 4 != j:
                            play("contact", t + 0.125 + slot * 0.5, SHADOW[slot % 4], 0.11, 0.48)
                if section in ("ghost", "negative", "light", "wash") and not end and not suspended:
                    # A low reed slowly folds the top line under itself.
                    pitch = ("G#3", "B3", "C#4", "E4")[j]
                    play("reed", t + 0.35, pitch, 2.56 if not bright else 1.76, 0.51)
                if end:
                    play("floor", t, root, 3.36, 0.47)
                    play("image", t + 1.5, "E4", 2.37, 0.62)
                    play("bronze", t + 1.5, "B2", 0.52, 0.41)
                    bar += 1
                    continue
                # The pulse first appears as changes in the duration of the bass note.
                if bare or suspended:
                    if section == "wash":
                        play("floor", t, "E1", 3.57, 0.34)
                elif section == "negative":
                    if not j % 2:
                        play("floor", t, root, 3.0, 0.29)
                elif section == "light" and row == 1:
                    # Change the ground under the reflected melody: E beneath all four chords.
                    play("floor", t, "E1", 4.54, 0.76)
                elif drums:
                    play("floor", t, root, 1.62, 0.77 if bright else 0.62)
                    play("floor", t + 2.5, root, 1.95, 0.65 if bright else 0.53)
                else:
                    play("floor", t, root, 4.44 if section != "print" else 3.53, 0.45)
                if bright:
                    play("pull", t + 1.875, fifth, 0.48, 0.68)
                    if j % 2:
                        play("pull", t + 4.375, fifth, 0.42, 0.60)
                # Three against five. The bronze appears first; drum and echoes join in stages.
                if section != "silver" and not (section == "wash" and row):
                    for beat in range(BAR):
                        k = t + beat
                        if k % 3:
                            continue
                        high = k % 6 == 3
                        play("bronze", k, "C#3" if high else "B2", 0.46, 0.65 if drums else 0.45)
                        if drums:
                            play("hull", k + 0.0625, "E3" if high else "B2", 0.18, 0.76)
                            if not last:
                                play("tongue", k + 0.75, "G#4" if high else "E4", 0.16, 0.58)
                        if bright:
                            play("split", k + 0.5, "C#4", 0.18, 0.55)
                if drums and not last and not (section == "after" and row):
                    for off in [0, 1.75, 3.5] if bright and j % 2 else [0, 2.5]:
                        play("kick", t + off, "k", 0.25, 0.87 if bright else 0.66)
                    if bright or section == "after":
                        play("back", t + 2.535, "s", 0.19, 0.8)
                        if section == "light" and row:
                            play("back", t + 4.625, "rs", 0.11, 0.51)
                if not bare and not suspended and section not in ("negative", "wash"):
                    # Run through a changing number of spokes, tightening up around the pedal.
                    counts = {
                        "silver": 2,
                        "print": 3,
                        "ghost": 5,
                        "red": 7,
                        "light": (9, 13, 7)[row],
                        "after": 3,
                    }
                    n = counts[section]
                    for tick in range(n):
                        phase = (tick + 0.5) / n
                        size = 0.125 if n > 7 else 0.19
                        accent = 0.27 if (tick + bar) % 3 == 0 else 0
                        # Replace the fast screen of noise with a moving brush.
                        # At the slower speeds keep air between the brushed accents.
                        at = t + round(phase * BAR, 5)
                        if n == 13 or (accent and n >= 3):
                            play("brush", at, "D3" if accent else "A3", size, 0.50 + accent)
                        else:
                            play("silver", at, "G5", size, 0.39 + accent)
                if last and section in ("print", "ghost", "red", "after"):
                    # Coin split 3+3+2+3. Read its negative in the echo: 3+2+3+3.
                    for off, note in zip((0, 0.75, 1.5, 2), SHADOW, strict=True):
                        play("contact", t + off, note, 0.185, 0.66)
                    for off, note in zip((2.75, 3.5, 4, 4.75), reversed(SHADOW), strict=True):
                        play("contact", t + off, note, 0.133, 0.5)
                bar += 1
    assert bar * BAR == END
    develop(lanes)
    expose(lanes)
    # The granulator's read clock runs on input. Cut its output, not
    # its input, so the last exposure still joins the next song.
    film = lanes["film"][:]
    airlanes = shoe(lanes)
    kept = {e[0] for e in lanes["film"]}
    lanes["film"] = film
    dark = [["0b", 0]]
    for t, *_ in film:
        mute = int(t not in kept)
        if mute != dark[-1][1]:
            dark.extend([[f"{t - 0.18}b", 1 - mute], [f"{t - 0.018}b", mute]])
    # The gong plays two notes. On the dial you get four in reverse order.
    for t in (3, 6, 9, 12, 15, 18, 33, 36, 39):
        pitch = ("B2", "C#3")[(t // 3) % 2]
        play("reply", t, pitch, 0.55, 0.64 if t < 20 else 0.47)
    tracks = []

    def part(name, patch, gain, pan=0, wet=None, fx=(), auto=None):
        track = {
            "name": name,
            "patch": patch,
            "score": score(lanes.pop(name)),
            "gain": f"{gain}dB",
            "pan": pan,
        }
        if auto:
            track["auto"] = {k: {"points": v} for k, v in auto.items()}
        if fx:
            track["fx"] = list(fx)
        if wet is not None:
            track["sends"] = {"bath": f"{wet}dB"}
        tracks.append(track)

    # Still frame and moving image share a narrow strip of the upper midrange.
    cloud = {
        "type": "granular",
        "kind": "cloud",
        "size": 0.66,
        "spread": 0.84,
        "feedback": 0.18,
        "density": {"value": 0.6, "mod": [{"src": "auto.open", "amount": 0.39}]},
        "pitch": 0,
        "freeze": {"value": 0, "mod": [{"src": "auto.ice", "amount": 1}]},
        "mix": 0.84,
    }
    part(
        "film",
        "piano-felt",
        -12,
        -0.07,
        -10,
        [
            "hp cutoff=190",
            cloud,
            "lp cutoff=4900",
            {"type": "gain", "gain": ride("dark", "0dB", -120)},
        ],
        {"open": aperture, "ice": freeze, "dark": dark},
    )
    part("trace", "pad-glass", -12, 0.13, -12, ["hp cutoff=190", "lp cutoff=4400"])
    cabinet = box(part, tracks, airlanes)
    part("drop", "microsound-glass", -7, 0.27, -10, ["hp cutoff=310"])
    part(
        "image",
        "yami-sira",
        -9,
        0.08,
        -10,
        [
            "hp cutoff=170",
            "lp cutoff=2650",
            "filter kind=peak cutoff=3180Hz q=1.3 gain=-2.4dB",
            "delay time=3/16 feedback=0.28 mix=0.20 ping_pong=true tone=2450",
        ],
    )
    tracks[-1]["auto"] = {
        "wind": {
            "points": [
                ["0b", 0],
                [f"{PRINT - 0.25:g}b", 0],
                [f"{PRINT:g}b", 1],
                [f"{PRINT + 2 * BAR:g}b", 1],
                [f"{PRINT + 2 * BAR + 0.6:g}b", 0],
            ]
        }
    }
    tracks[-1]["auto"]["alone"] = {
        "points": [
            ["0b", 0],
            [f"{RED}b", 0],
            [f"{RED + BAR}b", 1],
            [f"{PRINT - 0.38:g}b", 1],
            [f"{PRINT:g}b", 0],
        ]
    }
    tracks[-1]["fx"].append({"type": "gain", "gain": ride("alone", "0dB", 6)})
    # Keep the breath but bring the fundamental through the open stop.
    tracks[-1]["fx"].extend(
        [
            {
                "type": "filter",
                "kind": "peak",
                "cutoff": 495,
                "q": 0.86,
                "gain": ride("wind", "0dB", 16),
            },
            {"type": "gain", "gain": ride("wind", "0dB", 7)},
        ]
    )
    part("reed", "nias-druri", 4, -0.17, -12, ["hp cutoff=126", "lp cutoff=2550"])
    part("contact", "granular-dx-cloud", -10, 0.21, -15, ["hp cutoff=410", "lp cutoff=5300"])
    part("bronze", "nias-aramba", -9, -0.23, -11, ["hp cutoff=135", "lp cutoff=3300"])
    tracks[-1]["sends"]["lantern"] = "0dB"
    part("hull", "yami-tatala", -6, 0.19, -16, ["hp cutoff=85"])
    part("tongue", "nias-faritia", -8, 0.37, -14, ["hp cutoff=270", "lp cutoff=5500"])
    part("split", "yami-vakong", 1, -0.25, -15, ["hp cutoff=255"])
    sub = {
        "synth": {
            "layers": ["sine", "sine ratio=2 level=-6dB", "sine ratio=3 level=-12dB"],
            "amp": "a=74ms d=590ms s=0.72 r=540ms",
            "filters": ["lp cutoff=198 q=0.70"],
        }
    }
    part(
        "floor",
        sub,
        -9,
        fx=[
            "hp cutoff=26",
            {"type": "pump", "on": "kick.k", "depth": "-4dB", "attack": "1ms", "release": "170ms"},
        ],
    )
    part("pull", "808", -3, fx=["lp cutoff=710"])
    part("kick", "909", -2)
    part("back", "909", 2, -0.08, -13)
    air = {
        "synth": {
            "layers": [{"type": "noise", "color": "white", "level": 0.56}],
            "amp": "a=21ms d=85ms s=0.51 r=145ms",
        }
    }
    part("silver", air, -9, -0.04, -14, ["hp cutoff=5300", "lp cutoff=15800"])
    part(
        "brush",
        "bellows-air-jazz_brush",
        -7,
        0.21,
        -15,
        ["hp cutoff=300", "lp cutoff=8300"],
        {"swirl": aperture},
    )
    part("source", "bar-vibe", -13, -0.45, -11, ["hp cutoff=220", "lp cutoff=3550"])
    tracks[-1]["sends"]["lens"] = "0dB"
    part("develop", "piano-felt", -9.5, 0.07, -11, ["hp cutoff=38", "lp cutoff=2850"])
    part(
        "mirror",
        "bellows-air-cristal_bowed",
        -12,
        0.45,
        -12,
        ["hp cutoff=210", "lp cutoff=2900"],
        {"bow": aperture},
    )
    # Move the bowed glass further right as it takes back the phrase.
    tracks[-1]["auto"]["dusk"] = {
        "points": [["0b", 0], [f"{WIDE}b", 0], [f"{WIDE + 2 * BAR}b", 1], [f"{WIDE + 4 * BAR}b", 0]]
    }
    tracks[-1]["pan"] = ride("dusk", 0.45, 0.35)
    # The glass holds its C# into B. Put the same stop on it as on
    # the strings. Let the first tail recede as the new key arrives.
    hand = tracks[-1]
    hand["sends"]["bath"] = ride("dusk", "-12dB", -27)
    hand["auto"]["erase"] = {
        "points": [
            ["0b", 0],
            [f"{WINDOW + 2.72:g}b", 0],
            [f"{WINDOW + 3:g}b", 1],
            [f"{WINDOW + 4.8:g}b", 1],
            [f"{WINDOW + 5.1:g}b", 0],
        ]
    }
    hand["fx"].extend(
        [
            {
                "type": "delay",
                "time": f"{2338.5 / 48:.8f}ms",
                "feedback": 0,
                "mix": ride("erase", 0, 0.5),
            },
            {"type": "gain", "gain": ride("dusk", "0dB", 7)},
            {
                "type": "filter",
                "kind": "peak",
                "cutoff": 247,
                "q": 11,
                "gain": ride("erase", "0dB", 10),
            },
        ]
    )
    for k in ("strip", "plate"):
        patch, fx, auto = notches(k)
        part(k, patch, -18 if k == "strip" else -21, 0, -24, fx, auto)
    part("reply", "nias-aramba", -8, -0.21, -13, ["hp cutoff=88", "lp cutoff=3350"])
    assert not lanes
    return {
        "meta": {
            "title": "The Negative of Rain",
            "artist": "chirpers",
            "album": "The Rain Index",
            "track": 9,
            "year": 2026,
        },
        "about": "A button held through seven bars of five. In the gaps between thirteen strokes.",
        "tempo": [{"at": "0b", "bpm": BPM, "meter": "5/4"}],
        "event_stable": True,
        "ceiling": "-1.2dB",
        "tail": "4s",
        "buses": {
            **radio({t["name"]: t for t in tracks}),
            **rake({t["name"]: t for t in tracks}),
            **darkroom(tracks),
            **cabinet,
            "lens": lens(),
            "lantern": lantern(),
            "bath": {"fx": ["hp cutoff=210", "reverb kind=hall decay=3.9s mix=1 predelay=38ms"]},
        },
        "tracks": tracks,
        "master": {
            "fx": [
                "hp cutoff=26",
                "filter kind=lowshelf cutoff=90Hz gain=3.1dB",
                "filter kind=peak cutoff=221Hz q=1.25 gain=-6.3dB",
                "filter kind=peak cutoff=730Hz q=1.13 gain=-0.5dB",
                "width width=1.16 mono_below=132",
                "gain gain=10.5dB",
                "limiter ceiling=-1.3dB release=120ms",
            ]
        },
    }


if __name__ == "__main__":
    default = Path(__file__).resolve().parents[3] / "songs/chirpers16-t9.yaml"
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else default
    out.write_text(json.dumps(build_song(), indent=2) + "\n")
