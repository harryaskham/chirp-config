"""The Rain Index, 05. Umbrella Exchange — one tune, two hands, four uneven strides."""

import json
import math
import sys
from collections import defaultdict
from itertools import accumulate
from pathlib import Path

BPM = 117
STEPS = (7, 7, 5, 7)
CORNERS = tuple(accumulate(STEPS, initial=0))
STRIDE = CORNERS[-1] / 2
# Section, number of crossings, harmony in eighth-note groups, filter movement.
FORM = [
    ("shelter", 3, "CCBG", 0.28),
    ("walk", 5, "CEBF", 0.52),
    ("trade", 4, "CABG", 0.82),
    ("lights", 3, "EFDC", 0.33),
    ("run", 5, "CFBD", 0.70),
    ("wait", 2, "AAEG", 0.15),
    ("turn", 4, "FBGC", 0.57),
    ("dance", 5, "CEFC", 0.94),
    ("home", 1, "BFGC", 0.24),
]
END = STRIDE * sum(count for _, count, _, _ in FORM)
# C minor. F9 and Dm7 open the natural sixth, held back for the change of light.
CHORDS = {
    "C": ("C2", "G2", "Eb3,G3,Bb3,D4", "G3,D4"),
    "A": ("Ab1", "Eb2", "C3,G3,Bb3,Eb4", "G3,Eb4"),
    "B": ("Bb1", "F2", "D3,F3,A3,C4", "F3,C4"),
    "E": ("Eb2", "Bb2", "D3,G3,Bb3,F4", "G3,F4"),
    "G": ("G1", "D2", "D3,F3,Bb3,Eb4", "Bb3,D4"),
    "F": ("F1", "C2", "Eb3,A3,C4,G4", "A3,Eb4"),
    "D": ("D2", "A2", "C3,F3,A3,E4", "A3,E4"),
}
# Each group can be sung in one breath. The hinge is the five between the sevens.
TAPS = ((0, 2, 3, 5), (0, 1, 3, 5), (0, 2, 3), (0, 2, 4, 5))
HOOK = ("G4 Bb4 C5 G4", "F4 G4 Eb4 D4", "Eb4 G4 Bb4", "C5 Bb4 G4 C4")
REPLY = ("C4 Eb4 F4 G4", "Bb4 D5 C5 G4", "F4 Eb4 D4", "G4 F4 Eb4 C4")
SUN = ("A4 C5 D5 C5", "G4 F4 Eb4 D4", "F4 G4 A4", "Bb4 A4 G4 F4")
# Track one's descending shape at a different scale degree: G, Eb, D, Bb, Ab.
FALL = ("G4", "Eb4", "D4", "Bb3", "Ab3")


def score(events):
    cursor = 0
    tokens = []
    for t, note, length, level in sorted(events):
        rest = round(t - cursor, 8)
        if rest < 0 or t + length > END:
            raise ValueError((t, note, cursor))
        if rest:
            tokens.append(f"R/{rest:.9g}b")
        tokens.append(f"{note}/{length:.9g}b@{level:.3f}")
        cursor = t + length
    if cursor < END:
        tokens.append(f"R/{END - cursor:.9g}b")
    return " ".join(tokens)


def start_of(section):
    index = next(i for i, row in enumerate(FORM) if row[0] == section)
    return STRIDE * sum(row[1] for row in FORM[:index])


LIGHTS = start_of("lights")
WAIT = start_of("wait")
TURN = start_of("turn")
WIPER = BPM / 90 / 4
SWEEP = 13 * WIPER
assert abs(3 * SWEEP + WIPER - STRIDE) < 1e-9


def ride(lane, value, amount):
    return {"value": value, "mod": [{"src": "auto." + lane, "amount": amount}]}


def lane(points):
    return {"points": [[f"{t:g}b", v] for t, v in points]}


def solo(lanes):
    # Right takes a whole crossing, then left answers with more bow in
    # the note. Keep the 15 pitches, their exact starts and the zip.
    for at, hand, gate in [(LIGHTS, "blue", 0.72), (WAIT, "yellow", 0.95)]:
        call = []
        for name in ("yellow", "blue"):
            call.extend(e for e in lanes[name] if at - STRIDE <= e[0] < at)
            lanes[name][:] = [e for e in lanes[name] if not at - STRIDE <= e[0] < at]
        call.sort()
        assert len(call) == 15
        stops = [n[0] for n in call[1:]] + [at]
        for j, ((t, pitch, _, v), end) in enumerate(zip(call, stops, strict=True)):
            # Let the sub oscillator die before the short cuts.
            hold = gate
            if hand == "yellow":
                hold = {4: 0.49, 6: 0.49, 8: 0.24, 11: 0.49}.get(j, gate)
            lanes[hand].append((t, pitch, (end - t) * hold, v))
        # Clear the last five and seven. The spring stays in time.
        for name in ("rubber", "kick", "snap", "tick", "door", "chain", "frame", "paper"):
            lanes[name][:] = [e for e in lanes[name] if not at - 6 <= e[0] < at]


def transfer(at, side):
    # Three sweeps into the run's last lap, the wipers lead by a tick.
    anchor = at if at == LIGHTS else at - WIPER
    taps = [
        (corner + off) / 2 for corner, bar in zip(CORNERS[:-1], TAPS, strict=True) for off in bar
    ]
    heads = []
    # Send the even notes home, then the odd notes across, then interlock.
    for turn, group in enumerate((range(0, 15, 2), range(1, 15, 2), range(15))):
        for i in group:
            t = anchor + turn * SWEEP + WIPER * taps[i]
            stop = taps[i + 1] if i < 14 else STRIDE
            length = (stop - taps[i]) * WIPER * (1.38 if turn < 2 else 0.83)
            if at == WAIT and i == 9:
                length *= 1.16 if turn == 1 else 0.86
            octave = (0, -12, 0)[turn]
            speed = 2 ** (octave / 12)
            pan = side * (-1 if (i % 2 if turn == 2 else turn == 0) else 1)
            heads.append(
                {
                    "at": f"{t:.7f}b",
                    "from": f"{at - STRIDE + taps[i]:.7f}b",
                    "len": f"{length:.7f}b",
                    "speed": speed,
                    "pitch": octave,
                    "level": (1.18, 1.41, 1.21)[turn],
                    "pan": pan,
                    "fade": "3ms",
                }
            )
    # Give the spare tick to the soloist on the last note.
    heads.append(
        {
            "at": f"{anchor + 3 * SWEEP:g}b",
            "from": f"{at - 1:g}b",
            "len": f"{WIPER}b",
            "pan": -side,
            "level": 1.24,
            "fade": "4ms",
        }
    )
    return {
        "fx": [
            "width width=0",
            {"type": "rollscore", "dry": 0, "gestures": heads},
            "hp cutoff=71" if at == WAIT else "hp cutoff=105",
            "lp cutoff=4700",
            "reverb kind=plate decay=0.72s mix=0.12 predelay=23ms",
            "gain gain=1dB",
        ]
    }


def teeth(key, tempo):
    # Hold the note. At 90 and 117 the two sine pairs beat
    # forty and fifty-two times per crossing, meeting four times.
    reference = 440 * 2 ** (-9 / 12)
    centre = reference * 2 ** (key / 12)
    gap = tempo / 60 * 4
    layers = []
    for direction in (-1, 1):
        ratio = (centre + direction * gap / 2) / reference
        # Keep like sidebands together as the hands cross. Their
        # differences lie 0.9 Hz either side of the missing fundamental.
        pan = ride("inside" if tempo == BPM else "double", 0, direction * 0.98)
        layers.append({"wave": "sine", "ratio": ratio, "level": "-6dB", "pan": pan})
        layers.append(
            {
                "type": "pulsar",
                "pan": pan,
                "ratio": ratio,
                "level": "-11dB",
                "pulsar": {
                    "kind": "vocal",
                    "duty": ride("teeth", 0.18, 0.65),
                    "morph": 0.34,
                    "mask": 0,
                    "drive": 0.12,
                    "jitter": 0,
                },
            }
        )
    return {
        "synth": {"layers": layers, "amp": "a=23ms d=180ms s=0.92 r=159ms"},
        "play": {"gate": 1},
    }


# Both sides agree every 13 fast or 10 slow teeth. Move the two
# frequencies by the same number of Hz, keeping the difference intact.
LOCK = STRIDE / 4
OPEN = TURN + 2 * STRIDE
# Approach head on. Then sound two adjacent harmonics at a time.
# The missing root comes out of the rectifier.
ROOTS = (41, 46, 43, 48) * 2
RANKS = {
    "fast": (4, 3, 4, 4, 5, 6, 6, 4),
    "slow": (5, 4, 3, 5, 6, 5, 7, 3),
}
LINES = {
    "fast": (67, 65, 63, 62),
    "slow": (60, 63, 65, 67),
}


def crossing(tr, name, key):
    base = 440 * 2 ** ((key + 60 - 69) / 12)
    bend = [(0, 0), (TURN + STRIDE - 0.16, 0)]
    previous = 0
    notes = [440 * 2 ** ((m - 69) / 12) for m in LINES[name]]
    notes.extend(
        440 * 2 ** ((m - 69) / 12) * rank for m, rank in zip(ROOTS, RANKS[name], strict=True)
    )
    for j, hz in enumerate(notes):
        at = TURN + STRIDE + j * LOCK
        amount = (hz - base) / 800
        if j:
            bend.append((at - 0.16, previous))
        bend.append((at, amount))
        previous = amount
    bend.append((TURN + 4 * STRIDE, previous))
    tr["auto"]["bend"] = lane(bend)
    tr["auto"]["air"] = lane(
        [(0, 0), (OPEN - 1.12, 0), (OPEN - 0.65, 1), (OPEN - 0.10, 1), (OPEN + 0.06, 0), (END, 0)]
    )
    tr["auto"]["swap"] = lane([(0, 0), (TURN + STRIDE, 0), (OPEN, 1), (TURN + 4 * STRIDE, 1)])
    tr["fx"].extend(
        [
            {"type": "freqshift", "kind": "bode", "shift": ride("bend", 0, 800), "mix": 1},
            {"type": "gain", "gain": ride("air", "0dB", -48)},
        ]
    )
    tr["pan"] = ride("swap", tr["pan"], -2 * tr["pan"])
    tr["auto"]["double"] = lane(
        [
            (0, 0),
            (OPEN - 0.2, 0),
            (OPEN, 1),
            (OPEN + 2 * STRIDE - 0.16, 1),
            (OPEN + 2 * STRIDE, 0),
            (END, 0),
        ]
    )
    tr["sends"]["under"] = ride("double", "-100dB", 114)
    if name == "fast":
        # Reverse the right and left members before the last C.
        last = OPEN + 7 * LOCK
        tr["auto"]["inside"] = lane(
            [
                (0, 0),
                (OPEN - 0.2, 0),
                (OPEN, 1),
                (last - 0.16, 1),
                (last, -1),
                (last + LOCK - 0.16, -1),
                (last + LOCK, 0),
                (END, 0),
            ]
        )


def mesh(lanes):
    # Two starts per hand. Tease one set of teeth in isolation, let the
    # wiper take over, then bring the two together.
    for name, laps in (
        ("fast", (LIGHTS - STRIDE, TURN)),
        ("slow", (WAIT - STRIDE, TURN)),
    ):
        for t in laps:
            span = STRIDE if t < TURN else 4 * STRIDE
            lanes[name].append((t, "C4", span, 0.65))
    for name in ("chain", "tick", "frame", "paper", "rubber", "roof"):
        lanes[name][:] = [e for e in lanes[name] if not TURN <= e[0] < TURN + 2 * STRIDE]


def awning():
    # Rectify the sum of the two bass lines. Take their difference
    # (13.8 Hz), then climb three octaves to A2. No new oscillator.
    fold = "wavefold kind=octave folds=.05 symmetry=0 spread=0 mix=1"
    fx = [fold, "lp cutoff=20", "lp cutoff=20", "lp cutoff=20", "gain gain=22dB"]
    pulse = (BPM + 90) / 15
    for i in range(1, 4):
        f = pulse * 2**i
        fx.extend([fold, *[f"bp cutoff={f:g} q=3"] * 2, "gain gain=-5dB"])
    # Carry the first A across five short bars. Every head reads the
    # last pass, not a fresh note.
    end = OPEN + 2 * STRIDE
    for i in range(5):
        t = end + CORNERS[2] / 2 + i * STRIDE
        fx.append(
            {
                "type": "rollscore",
                "dry": int(i > 0),
                "gestures": [
                    {
                        "at": f"{t:g}b",
                        "from": f"{(t - STRIDE if i else end - LOCK + 0.45):g}b",
                        "len": "2.45b",
                        "fade": "14ms",
                        "level": 1,
                    }
                ],
            }
        )
    # In the dance count the little bar from two up to six. First
    # hear the folded A as it stands; let the phrase rise by octaves.
    tunes = (
        (45, 48),
        (50, 48, 45),
        (57, 55, 53, 51),
        (57, 60, 62, 60, 57),
        (69, 67, 65, 63, 62, 60),
    )
    lift = ((2, 2), (3, 2, 2), (6, 5, 4, 3), (7, 6, 6, 7, 5), (10, 6, 5, 4, 3, 6))
    voice = []
    shade = []
    step = []
    for i, notes in enumerate(tunes):
        at = end + CORNERS[2] / 2 + i * STRIDE
        width = STEPS[2] / 2 / len(notes)
        for j, n in enumerate(notes):
            t = at + width * j
            amount = (440 * 2 ** ((n - 69) / 12) - 8 * pulse) / 360
            side = (j + i) % 2
            voice.extend([(t, amount), (t + width - 0.07, amount)])
            step.extend([(t, side), (t + width - 0.07, side)])
            top = (29 + lift[i][j]) / 39
            shade.extend([(t, 0), (t + 0.055, top), (t + width * 0.74, top), (t + width - 0.02, 0)])
    fx.extend(
        [
            {"type": "freqshift", "kind": "bode", "shift": ride("rise", 0, 360), "mix": 1},
            {"type": "gain", "gain": ride("light", "-45dB", 39)},
            "reverb kind=chamber decay=.72s predelay=12ms mix=.16",
        ]
    )
    return {
        "fx": fx,
        "pan": ride("feet", -0.47, 0.94),
        "auto": {"rise": lane(voice), "feet": lane(step), "light": lane(shade)},
    }


def canopy(tracks):
    # Keep the dance running on each side of the five. Pull the roof
    # back to uncover the new solo and the zipper underneath it.
    points = [(0, 0)]
    for i in range(5):
        t = start_of("dance") + CORNERS[2] / 2 + i * STRIDE
        points.extend([(t - 0.14, 0), (t, 1), (t + STEPS[2] / 2 - 0.1, 1), (t + STEPS[2] / 2, 0)])
    for tr in tracks:
        depth = {
            "door": 14,
            "roof": 14,
            "floor": 15,
            "rubber": 13,
            "kick": 9,
            "yellow": 5,
            "blue": 5,
            "zip": 3,
        }.get(tr["name"])
        if depth:
            tr.setdefault("auto", {})["duck"] = lane(points)
            tr.setdefault("fx", []).append({"type": "gain", "gain": ride("duck", "0dB", -depth)})


def valves(tracks):
    first = LIGHTS + STRIDE + CORNERS[2] / 2
    rate = 440 * 2 ** ((26 - 69) / 12)
    period = BPM / 60 / rate
    start = first - 2.78
    parts = {tr["name"]: tr for tr in tracks}
    buses = {}
    for src, name, at, length, pan, pre, volume in (
        ("signal", "mouth", first - 3.7188, 2.65, -0.55, 28, 9),
        ("lining", "bell", first - 3.1915, 1.62, 0.46, 17, -1),
    ):
        # One sliver from each horn, a new pair each time the low D turns.
        parts[src]["sends"][name] = "0dB"
        hits = []
        for j in range(51):
            t = start + period * j
            swap = max(0, min(1, (j - 7) / 35))
            value = swap if src == "lining" else 1 - swap
            if value:
                hits.append(
                    {
                        "at": f"{t:.9f}b",
                        "from": f"{at - length * BPM / 120000:.9f}b",
                        "len": f"{length}ms",
                        "fade": f"{length * 0.45}ms",
                        "level": value**0.92,
                    }
                )
        rect = [f"gain gain={pre}dB", "wavefold kind=octave folds=.05 symmetry=0 spread=0 mix=1"]
        shutter = {"type": "rollscore", "dry": 0, "gestures": hits}
        # The wide pulse follows the trumpet envelope. Leave the teeth on the narrow one.
        if src == "signal":
            reed = [
                *rect,
                "lp cutoff=140",
                "lp cutoff=140",
                "compressor threshold=-32dB ratio=8 attack=.4ms release=9ms makeup=10dB",
                shutter,
            ]
        else:
            reed = [shutter, *rect]
        buses[name] = {
            "out": "wheel",
            "pan": pan,
            "fx": ["width width=0", *reed, f"gain gain={volume}dB"],
        }
    # On the first pass open the fifth. A crossing later, read the very
    # same revolutions in five steps, including the natural seventh.
    heads = []
    for row, (counts, widths) in enumerate((((4, 6, 8), (2, 2, 1)), ((6, 7, 8, 7, 6), (1,) * 5))):
        elapsed = 0
        for count, width in zip(counts, widths, strict=True):
            for j in range(count):
                heads.append(
                    {
                        "at": f"{first + row * STRIDE + elapsed:g}b",
                        "from": f"{start + 0.08 + elapsed - j * period / count:.9f}b",
                        "len": f"{width / 2 - 0.01:g}b",
                        "fade": "28ms",
                        "level": 1.48 if count == 4 else 1,
                    }
                )
            elapsed += width / 2
    buses["wheel"] = {
        "fx": [
            {"type": "rollscore", "dry": 0, "gestures": heads},
            "hp cutoff=130",
            "lp cutoff=1100",
            "reverb kind=chamber decay=.55s predelay=24ms mix=.13",
        ]
    }
    for n in ("floor", "lining", "signal", "roof", "door", "frame", "paper"):
        parts[n]["out"] = "park"
    points = [(0, 0)]
    for t in (first, first + STRIDE):
        points.extend([(t - 0.24, 0), (t, 1), (t + 2.46, 1), (t + 2.66, 0)])
    dip = lane(points)
    buses["park"] = {"auto": {"pause": dip}, "gain": ride("pause", "0dB", -12)}
    return buses


def brass_hand():
    # One bore, two views: the nose of the mute and the softer leak at the bell.
    bell = {
        "type": "brass",
        "brass": {
            "kind": "trumpet",
            "mute": "harmon",
            "tongue": 0.81,
            "flare": 0.81,
            "air": ride("chest", 0.65, 1),
            "lip": ride("slot", 0.59, 1),
            "plunger": ride("palm", 0.22, 1),
            "growl": ride("roll", 0.05, 1),
        },
    }
    leak = {
        "type": "brass",
        "brass": {
            "kind": "trumpet",
            "mute": "open",
            "tongue": 0.28,
            "flare": 0.38,
            "air": ride("chest", 0.65, 1),
            "lip": ride("lag", 0.49, 0.8),
            "plunger": 0.64,
        },
        "semi": -0.04,
        "level": ride("rim", "-26dB", 14),
    }
    valve = {
        "type": "modal",
        "modes": "glock",
        "decay": "51ms",
        "strike": 0.43,
        "bright": 0.71,
        "semi": 19,
        "level": ride("felt", "-41dB", 32),
    }
    wind = {"type": "noise", "color": "pink", "level": ride("seam", "-56dB", 27)}
    return {
        "fx": ["gain gain=-2.95dB"],
        "synth": {
            "amp": "a=6ms d=178ms s=.79 r=129ms",
            "layers": [bell, leak, valve, wind],
            "pitch": ride("reach", 0, 1),
        },
    }


def breath(notes, reset=False, prior=None):
    # Concert notes for a B-flat trumpet. On the return use the third valve
    # instead of one plus two. The air column remembers the extra tube.
    keys = (0b011, 0b001, 0b011, 0, 0b001), (0b100, 0b001, 0b100, 0, 0b001)
    rows = []
    for turn in range(2):
        bank = notes[turn * 5 : turn * 5 + 5]
        assert tuple(n for _, n, _, _ in bank) == FALL
        loss = 0.0
        last = 0
        hand = 0.24 + 0.5 * turn
        pressure = 0.0
        end = bank[0][0]
        for i, (t, _, dur, v) in enumerate(bank):
            gap = t - end
            end = t + dur
            if reset:
                loss = 0.0
                pressure = 0.0
                last = 0
                hand = 0.24 + 0.5 * turn
            rest = math.exp(-gap / 1.45)
            residue = rest * pressure
            down = keys[turn][i]
            travel = (down ^ last).bit_count() / 3
            movement = 1 if not turn else -1
            target = 0.14 + 0.155 * i if not turn else 0.84 - 0.166 * i
            cup = target + rest * 0.54 * (hand - target)
            jet = 0.57 + 0.21 * v + 0.14 * residue - 0.24 * loss - 0.04 * turn
            taut = 0.71 - 0.058 * i + 0.16 * residue - 0.074 * travel
            bend = 0.35 * residue - 0.27 * travel - 0.11 * loss
            touch = 0.23 + 0.61 * travel + 0.12 * residue
            flutter = 0.024 + 0.06 * turn + 0.14 * loss
            rim = 0.67 - 0.64 * cup

            def point(dt, a, l, p, g, q, f, h, w, r, t=t):
                rows.append((t + dt, a - 0.65, l - 0.59, p - 0.22, g - 0.05, q, f, h, w, r))

            # A tongue stopping the air leaves pressure behind it. On the next
            # attack the column fills before the steady jet takes over.
            stored = residue - 0.345 if i else 0.0
            for dt in (-0.021, 0.005):
                point(
                    dt,
                    0.25 + 0.32 * residue + 0.22 * stored,
                    taut - 0.21,
                    cup,
                    flutter,
                    bend - 0.38,
                    touch,
                    rim,
                    0.83,
                    -0.44,
                )
            point(
                0.032,
                jet * 0.92 + 0.78 * stored,
                taut - 0.09,
                cup + 0.06 * movement,
                flutter,
                bend - 0.06,
                touch - 0.17,
                rim,
                0.68,
                0.3,
            )
            point(
                0.088,
                jet + 0.04 + 0.35 * stored,
                taut,
                cup,
                flutter,
                0.52 * bend,
                -0.3,
                rim + 0.08,
                0.24,
                0.12,
            )
            point(
                0.19,
                jet - 0.04,
                taut + 0.025,
                target,
                flutter * 0.73,
                0.037,
                -0.74,
                rim,
                0.09,
                -0.09,
            )
            if i == 4:
                # The mute opens late on the first long note and shuts on the second.
                for m in range(1, 11):
                    u = m / 10
                    shake = math.sin(2 * math.pi * (0.24 + 2.67 * u)) * u
                    point(
                        0.19 + 0.089 * m,
                        jet - 0.06 + 0.077 * shake,
                        taut + 0.04 * shake,
                        target - 0.58 * movement * u,
                        flutter + 0.078 * u,
                        0.18 * shake,
                        -0.8,
                        rim + 0.32 * movement * u,
                        0.17,
                        0.17 * shake,
                    )
            point(
                dur - 0.02,
                jet - 0.12,
                taut - 0.08,
                target - 0.1 * movement,
                flutter,
                -0.09,
                -0.82,
                rim,
                0.28,
                0.24,
            )
            point(dur + 0.13, 0.27, 0.35, target, 0.02, -0.38, -0.85, rim - 0.41, 0.3, -0.28)
            blow = jet * (0.23 if prior == 5 * turn + i else 1)
            pressure = blow * (0.73 + 0.13 * travel)
            loss = 0.73 * loss + blow * dur * 0.44
            last = down
            hand = target + movement * 0.09 * (blow - 0.55)
    names = ("chest", "slot", "palm", "roll", "reach", "felt", "rim", "seam", "lag")
    return {
        k: {"points": [[f"{r[0]:.6f}b", round(r[j], 6)] for r in rows]}
        for j, k in enumerate(names, 1)
    }


def ticket(notes):
    # The first pass belongs to yellow. Take the second fall and turn it up
    # the street, then double the tape length in the seven on the way back.
    second = notes[5:]
    base = WAIT + STRIDE
    up = base + CORNERS[2] / 2
    down = base + CORNERS[3] / 2
    short = []
    long = []
    tick = []
    for j in range(5):
        a = second[4 - j][0]
        b = second[j][0]
        short.append(
            {
                "at": f"{up + 0.5 * j:g}b",
                "from": f"{a + 0.012:g}b",
                "len": "0.337b",
                "pan": -0.84 + 0.42 * j,
                "fade": "11ms",
                "level": 1.1 if not j else 0.94,
            }
        )
        long.append(
            {
                "at": f"{down + 0.7 * j:g}b",
                "from": f"{b + 0.009:g}b",
                "len": "0.588b",
                "speed": 0.5,
                "pitch": -12,
                "fade": "19ms",
                "pan": 0.92,
                "level": 1.32,
            }
        )
    # Cut seven pieces out of the held A-flat. The seventh reaches G as
    # the low answer reaches A-flat. Move speed with pitch for direct reads.
    for j in range(7):
        semi = 12 - j / 6
        tick.append(
            {
                "at": f"{down + 0.5 * j:g}b",
                "from": f"{second[4][0] + 0.04 + 0.163 * j:.6f}b",
                "speed": 2 ** (semi / 12),
                "pitch": semi,
                "len": "0.08b",
                "fade": "6ms",
                "pan": -0.95,
                "level": 0.86 + 0.075 * j,
            }
        )
    return short, long, tick


def street(tracks, notes):
    old = next(t for t in tracks if t["name"] == "signal")
    old["auto"] = {
        "hush": lane(
            [(0, 0), (WAIT - 0.14, 0), (WAIT - 0.02, 1), (TURN - 0.42, 1), (TURN - 0.22, 0)]
        )
    }
    old["fx"].append({"type": "gain", "gain": ride("hush", "0dB", -120)})
    tracks.append(
        {
            "name": "cup",
            "patch": brass_hand(),
            "gain": "1dB",
            "pan": 0.08,
            "score": score(notes),
            "auto": breath(notes),
            "out": "step",
            "sends": {
                "shop": "-1dB",
                "cloth": "-1dB",
                "cloud": "0dB",
                "five": "0dB",
                "wide": "0dB",
                "seven": "0dB",
            },
        }
    )
    throw = [(0, 0)]
    colour = [(0, 0.41)]
    for a, _, size, _ in notes:
        hold = size > 1
        throw.extend(
            [
                (a - 0.048, 0),
                (a + 0.1, 0.21),
                (a + size - 0.045, 1 if hold else 0.58),
                (a + size + (0.56 if hold else 0.17), 0.9 if hold else 0.26),
            ]
        )
        colour.extend(
            [
                (a - 0.01, 0.06),
                (a + size * 0.71, 0.9 if hold else 0.55),
                (a + size + 0.18, 0.72 if hold else 0.28),
            ]
        )
        if hold:
            throw.append((a + size + 1.51, 0))

    def wall(ms, pan, hz):
        return {
            "gain": "-11dB",
            "pan": pan,
            "fx": [
                "width width=0",
                "hp cutoff=315",
                f"delay time={ms}ms feedback=.065 mix=1 tone={hz}",
            ],
        }

    def tape(group, gain):
        return {
            "gain": gain,
            "fx": [
                "width width=0",
                {"type": "rollscore", "dry": 0, "gestures": group},
                "hp cutoff=140",
                "lp cutoff=6650",
            ],
        }

    short, long, tick = ticket(notes)
    return {
        "step": {"gain": "-1dB", "fx": ["hp cutoff=162", "lp cutoff=6890"]},
        "shop": wall(8.1, -0.85, 4490),
        "cloth": wall(22.6, 0.80, 2140),
        "cloud": {
            "gain": ride("throw", "-20dB", 22),
            "auto": {"throw": lane(throw), "colour": lane(colour)},
            "fx": [
                "hp cutoff=304",
                {
                    "type": "plate",
                    "kind": "emt140",
                    "mix": 1,
                    "spread": 0.94,
                    "decay": ride("colour", 0.35, 0.39),
                    "damp": ride("colour", 0.66, -0.37),
                },
                "lp cutoff=6500",
                "compressor key=step threshold=-43dB ratio=7 attack=1.3ms release=97ms",
            ],
        },
        "five": tape(short, "1dB"),
        "wide": tape(long, "-5.2dB"),
        "seven": tape(tick, "-3.2dB"),
    }


# The held key crosses from one harmony to another without being struck again.
HANDLE = ("G3", "Bb3", "C4", "G3")
LIFT = ("A3", "C4", "D4", "A3")
FOLD = ("G4", "F4", "Eb4", "D4")


def walk(lanes):
    # The long pad becomes a reed piano. A quick double step between
    # the two slow ones. Meet the other walker at the short bar.
    lanes["roof"].clear()
    for name, events in lanes.items():
        # Leave the yellow synth running through the tape. Hand it over at the fader.
        if name == "yellow":
            continue
        keep = []
        for e in events:
            t = e[0]
            if 7 <= t < 39 and name not in ("paper", "floor", "door"):
                continue
            if 7 <= t < 26 and name in ("paper", "floor"):
                continue
            if 39 <= t < 65 and name not in ("kick", "spring", "snap", "rubber", "floor"):
                continue
            if 65 <= t < 104 and name not in ("door", "frame", "spring", "yellow", "blue"):
                continue
            if 65 <= t < 104 and name in ("yellow", "blue") and t % 13 < 7:
                continue
            if 104 <= t < 143:
                if name in ("rubber", "tick", "paper", "door", "frame"):
                    continue
                if name in ("yellow", "blue") and t % 13 < 7:
                    continue
                if name in ("snap", "kick") and t >= 130:
                    continue
            if 195 <= t < 247:
                if name in ("chain", "paper", "lining", "tick", "rubber"):
                    continue
                if name in ("yellow", "blue", "spring") and (t < 221 or t % 13 >= 7):
                    continue
                if name in ("kick", "floor", "snap", "door", "frame") and 221 <= t < 234:
                    continue
            if 286 <= t < 312 and name in ("yellow", "blue", "door", "kick", "snap", "lining"):
                continue
            if 338 <= t < 403:
                if name in ("paper", "frame", "tick", "chain", "rubber"):
                    continue
                if name in ("yellow", "blue") and t % 13 < 9.5:
                    continue
                if t >= 390 and name not in ("open", "shut", "zip"):
                    continue
            keep.append(e)
        events[:] = keep

    def key(t, notes, length, v):
        lanes["roof"].append((t, notes, length, v))

    # At the door, two high notes move under the held G. The harmony
    # changes on the key, not the other way around.
    lanes["door"][:] = [e for e in lanes["door"] if not 7 <= e[0] < 39]
    for t, notes in [
        (11, "Eb3,Bb3"),
        (13, "C3,Eb3"),
        (17, "C3,Eb3"),
        (19.5, "Ab2,Eb3"),
        (26, "D3,F3"),
        (30.5, "D3,F3"),
        (32.5, "Bb2,Eb3"),
    ]:
        lanes["door"].append((t, notes, 1.23, 0.73))

    replies = []

    def four(t, notes, stretch=1, vel=1, ring=3.16):
        for dt, n, dur, v in zip(
            (0, 1.5, 2, 3.5), notes, (1.21, 0.42, 1.30, ring), (0.82, 0.54, 0.91, 0.72), strict=True
        ):
            key(t + dt * stretch, n, dur * stretch, v * vel)

    def ferry(t, steps, back=False):
        # Use a single note, not its neighbours. The off-centre pickup
        # speaks with the hammer gone. Delays have the shape of the walk.
        for j, (off, pitch) in enumerate(zip((7, 8, 8.5, 9.5), steps, strict=True)):
            replies.append(
                {
                    "at": f"{t + off:g}b",
                    "from": f"{t + 3.5 + (1.84 if back else 0.11) + 0.13 * j:g}b",
                    "len": f"{(0.85, 0.39, 0.71, 1.42)[j]}b",
                    # Each head picks up at the pitch the last one reached.
                    # Keep the grain clock from pulling the answer out of tune.
                    "speed": (-1 if back else 1) * 2 ** (pitch / 12),
                    "pitch": pitch,
                    "level": (1.51, 1.32, 1.48, 1.73)[j] * (1.4 if back else 1),
                    "fade": "17ms",
                    "tone": 0.79,
                    "pan": round((0.71 - 0.24 * j) * (-1 if back else 1), 3),
                }
            )

    four(7, HANDLE, 0.8, 0.89, 3.8)
    # The short first call ends on G at 9.8. Leave room for the next hand.
    for t in (13, 26, 39, 52):
        four(t, HANDLE, vel=0.93 if t == 13 else 1.03)
        ferry(t, (-2, 0, -4, -5) if t != 52 else (5, 3, 0, -7), t in (26, 52))
    # Give the top notes to the two plucked parts; touch the same shape
    # in chords and leave the five empty for their reply.
    for i, t in enumerate(range(65, 143, 13)):
        four(
            t,
            ("Eb3,G3", "F3,Bb3", "G3,C4", "D3,G3")
            if i % 2 == 0
            else ("C3,Eb3", "Eb3,G3", "F3,Bb3", "G3,C4"),
            vel=0.8,
        )
    # Three big steps under the slower clock.
    for i, t in enumerate((156, 169, 182)):
        key(t, ("Bb2,F3", "C3,G3", "D3,A3")[i], 4.34, 0.55)
    # On green, go up a tone. Start to anticipate the bass; the second
    # answer now comes from the back of the note, rushing forwards.
    for t in (195, 208):
        four(t, LIFT)
        ferry(t, (-2, -4, -6, -7), t == 208)
    for t in (221, 234):
        four(t + 7, FOLD, 0.83, 1.06, 2.64)
    # When the two clocks take over the fingers keep falling a tick later.
    for i in range(6):
        key(TURN + i * SWEEP, ("C4", "Bb3", "G3", "C3", "D3", "Eb3")[i], 2.17, 0.72)
    # Make the gap of five an actual hole in the keys. The folded
    # bass speaks there. Let the hooks grow together into a single chord.
    for i in range(4):
        t = 338 + 13 * i
        four(t, (HANDLE, LIFT, FOLD, ("G3,Bb3", "Bb3,D4", "C4,Eb4", "G3,C4"))[i], vel=1.02)
        key(t + 9.5, ("F3", "A3", "Bb3", "C4")[i], 2.68, 0.71)
    four(390, HANDLE, vel=0.93)
    ferry(390, (0, 3, 5, 0))
    key(401.5, "C3,Eb3,G3,Bb3,C4", 1.26, 0.61)
    return replies


def suitcase():
    return {
        "about": "Reed against a crooked pickup. Dig in and the leading edge splits.",
        "synth": {
            "layers": [
                {
                    "type": "epiano",
                    "epiano": {
                        "kind": "wurli",
                        "bark": ride("dig", 0.17, 0.77),
                        "bell": ride("tip", 0.14, 0.73),
                        "trem": ride("swing", 0.05, 0.68),
                        "trem_rate": 3.9,
                        "hammer": 0.64,
                        "decay": 1.6,
                    },
                }
            ],
            "amp": "2ms 0 1 210ms",
        },
    }


def touch(notes):
    # Follow each key all the way into the dampers. Save the tremolo
    # for the held part; keep short notes direct and unevenly struck.
    curves = {k: [(0, 0)] for k in ("dig", "tip", "swing")}
    for t, _, dur, v in sorted(notes):
        for k, vals in (
            ("dig", (0.36 * v, v, 0.28 * v, 0.12)),
            ("tip", (0.87 * v, 0.99 * v, 0.35 * v, 0.17)),
            ("swing", (0, 0.04, 0.89 if dur > 2 else 0.14, 0.38 if dur > 2 else 0)),
        ):
            offsets = (-0.02, min(0.053, dur * 0.16), 0.62 * dur, 0.955 * dur)
            curves[k].extend((t + a, round(x, 4)) for a, x in zip(offsets, vals, strict=True))
    return {k: lane(v) for k, v in curves.items()}


def reflections(replies):
    return {
        "suitcase": {
            "pan": 0.39,
            "fx": [
                "hp cutoff=155",
                "keyamp kind=wurli200 drive=.59 motion=.17 tone=.72 cab=.85 spread=.6 mix=1",
                "delay time=10ms feedback=0 tone=4900 mix=1",
            ],
        },
        "shelter": {
            "fx": [
                "hp cutoff=280",
                "lp cutoff=4600",
                "reverb kind=chamber decay=.79s mix=1 predelay=31ms",
                "compressor key=roof threshold=-40dB ratio=6 attack=2ms release=196ms",
            ],
        },
        "ferry": {
            "gain": "3dB",
            "fx": [
                "width width=0",
                {"type": "rollscore", "dry": 0, "gestures": replies},
                "hp cutoff=110",
                "delay time=16ms tone=3800 feedback=0 mix=.15",
                "duck by=kick depth=-2dB attack=1ms release=73ms",
            ],
        },
    }


def build_song():
    lanes = defaultdict(list)
    tempo = []
    motion = []

    def play(name, at, note, duration, velocity):
        lanes[name].append((at, note, duration, velocity))

    # Let the car start before the exchange ends. The next song's quarter lasts
    # 1.3 of ours. Forty sweeps of thirteen sixteenths fit thirteen crossings.
    wiper = WIPER
    seam = END - 13 * STRIDE
    assert 40 * 13 * wiper == 13 * STRIDE

    def sweep(origin, cycle):
        t = origin + cycle * 13 * wiper
        strength = 0.82 if not cycle % 4 else 0.62
        play("open", t, "G3", 0.47, strength)
        # Catch the last high tick on the first upstroke after the exchange.
        up = t + 5 * wiper
        play("open", up, "Bb3", 0.16, 0.74 if TURN <= up < TURN + 3.5 else 0.45)
        play("shut", t + 8 * wiper, "D3", 0.61, strength)

    for cycle in range(40):
        sweep(seam, cycle)
    step = 0
    for section, count, harmony, colour in FORM:
        for row in range(count):
            start = step * STRIDE
            motion.append([f"{start:g}b", round(colour + row * 0.012, 3)])
            sparse = section in ("shelter", "lights", "wait", "home")
            full = section in ("trade", "run", "dance")
            mirror = section in ("turn", "dance")
            melody = SUN if section == "run" else REPLY if row % 3 == 1 and not sparse else HOOK
            if section == "home":
                # Bring out the four notes shared with the pieces on either side.
                melody = (*HOOK[:2], "G4 Eb4 Bb4", "D4 C5 Bb4 G4")
            if section == "lights" and not row:
                for cycle in range(4):
                    sweep(start, cycle)
            if section in ("lights", "wait", "turn", "home") and not (section == "lights" and row):
                # The umbrella shuts. A trumpet answers the opener in the space left behind.
                for i, pitch in enumerate(FALL):
                    off = (0, 0.75, 2, 3.5, 4.25)[i]
                    if section == "turn":
                        off = 6.5 + off
                    play(
                        "signal",
                        start + off,
                        pitch,
                        0.39 if i < 4 else 1.25,
                        0.68 + 0.11 * (i == 0),
                    )
            if section in ("lights", "turn", "run"):
                # Invert the falling trumpet with the second horn. On green it
                # reaches above the lead and hands the A natural into the run.
                notes = ("G3", "Bb3", "C4", "A3", "G3")
                if section == "lights":
                    notes = (
                        notes,
                        ("C4", "D4", "Eb4", "G4", "F4"),
                        ("Eb4", "G4", "C5", "Bb4", "A4"),
                    )[row]
                for note, (dt, hold) in zip(
                    notes,
                    (
                        (0.5, 2.6),
                        (3.75, 1.1),
                        (5.25, 2.8),
                        (8.5, 1.35),
                        (10.25, 2.1),
                    ),
                    strict=True,
                ):
                    play("lining", start + dt, note, hold, 0.73 if section == "lights" else 0.59)
                if section == "lights" and row:
                    for dt, pitch in zip(
                        (0.125, 3.25, 5, 8.25, 10), ("C4", "D4", "Eb4", "F4", "G4"), strict=True
                    ):
                        play("signal", start + dt, pitch, 0.23, 0.54)
            if full or section == "walk":
                # A five-sixteenth spring runs through all four meters.
                for tick in range(int(STRIDE * 4)):
                    absolute = int(start * 4) + tick
                    if absolute % 5 == 2:
                        play(
                            "spring",
                            start + tick / 4,
                            "C4" if absolute % 10 == 2 else "G4",
                            0.098,
                            0.68,
                        )
            if full:
                # At the short bar a stolen half-beat is chopped in 2, 3, 4, 5 then 6.
                cuts = 2 + row
                for j in range(cuts):
                    play(
                        "zip",
                        start + CORNERS[3] / 2 - 0.5 + j / (2 * cuts),
                        "G4" if j % 2 else "C5",
                        0.26 / cuts,
                        0.82 - j * 0.052,
                    )
            for bar, beats in enumerate(STEPS):
                t = start + CORNERS[bar] / 2
                span = beats / 2
                meter = f"{beats}/8"
                if not tempo or tempo[-1]["meter"] != meter:
                    tempo.append({"at": f"{t:g}b", "bpm": BPM, "meter": meter})
                root, fifth, chord, dyad = CHORDS[harmony[bar]]
                stop = bar == 3 and row == count - 1 and not sparse
                if stop:
                    # Discard the last bar of drums, not the phrase's destination.
                    play("door", t, dyad, 0.68, 0.68)
                    play("zip", t + 2.5, "G4", 0.09, 0.75)
                exposed = section == "shelter" and row < 2
                active = not (section in ("wait", "lights") or (section == "home" and bar < 2))
                if active:
                    for j, (at, note) in enumerate(
                        zip(TAPS[bar], melody[bar].split(), strict=True)
                    ):
                        index = sum(len(g) for g in TAPS[:bar]) + j
                        side = row if exposed else (index + int(mirror)) % 2
                        until = TAPS[bar][j + 1] if j + 1 < len(TAPS[bar]) else beats
                        gate = 0.74 if not full else 0.57
                        if section == "home" and bar == 3 and j == 3:
                            gate = 0.95
                        play(
                            ("yellow", "blue")[side],
                            t + at / 2,
                            note,
                            (until - at) * gate / 2,
                            0.82 if j == 0 else 0.58 + 0.09 * (index % 3),
                        )
                if stop:
                    continue
                bare = section == "wait" or (section == "shelter" and not row)
                if not bare or bar % 2 == 0:
                    play(
                        "floor", t, root, span - 0.23 if sparse else 1.11, 0.38 if sparse else 0.86
                    )
                if not sparse:
                    play("rubber", t + 0.75, fifth, 0.55, 0.62)
                    play("rubber", t + span - 0.75, root, 0.54, 0.82)
                    play("floor", t + span - 1, root, 0.66, 0.62)
                if section != "shelter" or row:
                    play(
                        "door",
                        t + 0.25,
                        dyad if full else chord,
                        span - 0.62 if sparse else 0.52,
                        0.49 if sparse else 0.69,
                    )
                    if full and beats == 7:
                        play("door", t + 2, chord, 0.29, 0.52)
                if section in ("wait", "lights", "turn", "dance"):
                    play("roof", t, chord, span - 0.34, 0.62 if sparse else 0.44)
                if not sparse:
                    play("kick", t, "k", 0.20, 0.93)
                    if (bar + row) % 3 != 0:
                        play("kick", t + span - 0.75, "k", 0.15, 0.71)
                    play("snap", t + (1 if beats == 5 else 1.5) + 0.028, "cp", 0.135, 0.86)
                    if full:
                        play("snap", t + span - 0.25, "s", 0.096, 0.39)
                    for k in range(beats):
                        if (k + row + bar) % 4 == 0:
                            continue
                        swing = 0.032 * (row % 3) if k % 2 else 0
                        play("tick", t + k / 2 + 0.25 + swing, "h", 0.093, 0.49 + 0.18 * (k % 2))
                # Two paper flicks in the short bar; the fast sections keep both in the sevens.
                if section in ("shelter", "walk", "trade", "turn", "dance", "lights"):
                    play("paper", t + 0.71, "G4", 0.19 if full else 0.32, 0.61)
                    if beats == 5 or full:
                        play("paper", t + span - 0.23, "G4", 0.16, 0.49)
                if section not in ("home", "wait") and not bare:
                    for j in (0, 1):
                        play(
                            "frame",
                            t + (0.5 if not j else span - 0.5),
                            "Eb3" if j else "C3",
                            0.21,
                            0.55 if j else 0.78,
                        )
                if full or section == "turn":
                    for k in (1, 4, 7) if beats == 5 else (1, 4, 7, 10, 12):
                        play("chain", t + k / 4, "C5", 0.085, 0.48 if k % 2 else 0.63)
            step += 1
    assert step * STRIDE == END
    solo(lanes)
    mesh(lanes)
    # A mouthful of air after the C, then give the hooks to the clocks.
    lanes["floor"][:] = [e for e in lanes["floor"] if e[0] != OPEN - 1]
    for name in ("kick", "floor", "snap", "roof", "door", "lining", "signal", "blue", "yellow"):
        lanes[name][:] = [e for e in lanes[name] if not OPEN - 0.99 <= e[0] < OPEN]
    for name in ("signal", "lining", "door", "roof", "floor", "rubber"):
        lanes[name][:] = [e for e in lanes[name] if not OPEN <= e[0] < OPEN + 2 * STRIDE]
    replies = walk(lanes)
    tracks = []

    def part(name, patch, gain, pan=0, room=None, fx=(), auto=None):
        entry = {
            "name": name,
            "score": score(lanes.pop(name)),
            "gain": f"{gain}dB",
            "pan": pan,
            "patch": patch,
        }
        if room is not None:
            entry["sends"] = {"arcade": f"{room}dB"}
        if fx:
            entry["fx"] = list(fx)
        if auto:
            entry["auto"] = {auto: {"points": motion}}
        tracks.append(entry)

    # A velocity-sensitive rubber pick. The square's duty cycle follows the street lights.
    pick = {
        "synth": {
            "layers": [
                {
                    "wave": "pulse",
                    "width": {"value": 0.18, "mod": [{"src": "auto.lamp", "amount": 0.29}]},
                    "level": "-7dB",
                },
                "sine",
                "sine ratio=2.004 level=-10dB",
            ],
            "env": {"p": "a=2ms d=125ms s=0.11 r=40ms"},
            "filters": [
                {
                    "kind": "lp",
                    "cutoff": {
                        "value": 690,
                        "mod": [{"src": "env.p", "amount": 2.7}, {"src": "vel", "amount": 0.62}],
                    },
                    "q": 1.3,
                }
            ],
            "amp": "a=4ms d=165ms s=0.38 r=105ms",
        }
    }
    floor = {
        "synth": {
            "layers": ["sine", "sine ratio=2 level=-5dB", "sine ratio=3 level=-12dB"],
            "amp": "a=22ms d=390ms s=0.62 r=260ms",
            "filters": ["lp cutoff=215 q=0.7"],
        }
    }
    part("open", "yami-vakong", -3, -0.39, -13, ["hp cutoff=190", "lp cutoff=3000"])
    part("shut", "nias-druri", -7.5, 0.4, -12, ["hp cutoff=155", "lp cutoff=3650"])
    part("yellow", "acid-sh101", -7, -0.25, -15, ["hp cutoff=175", "lp cutoff=4250"])
    part("blue", pick, -10.5, 0.28, -13, ["hp cutoff=175"], "lamp")
    for hand, bus, boost, pan in (
        (tracks[-2], "left", 2.8, -0.25),
        (tracks[-1], "right", -1.6, 0.28),
    ):
        hand.setdefault("auto", {})["exchange"] = lane(
            [
                (0, 0),
                (LIGHTS - STRIDE - 0.25, 0),
                (LIGHTS - STRIDE, 0.42),
                (LIGHTS + 1, 0.42),
                (LIGHTS + 2, 0),
                (WAIT - STRIDE - 1, 0),
                (WAIT - STRIDE, 1),
                (END - STRIDE - 0.25, 1),
                (END - STRIDE, 0),
            ]
        )
        hand["pan"] = ride("exchange", pan, pan * 0.67)
        hand["fx"].append({"type": "gain", "gain": ride("exchange", "0dB", boost)})
        hand["sends"][bus] = "0dB"
    # Keep the delay's capstan turning. Cut the direct part after the tape,
    # so each opening of the fader brings the preceding echoes back with it.
    left = next(t for t in tracks if t["name"] == "yellow")
    shut = [
        (7, 72),
        *[(t, t + 7) for t in range(78, 143, 13)],
        (195, 221),
        (228, 234),
        (241, 247),
        (286, 312),
        *[(t, t + 9.5) for t in range(338, 390, 13)],
        (390, 403),
    ]
    left["auto"]["cover"] = lane(
        [
            (0, 0),
            *[
                p
                for a, b in shut
                for p in ((a - 0.13, 0), (a - 0.02, 1), (b - 0.14, 1), (b - 0.01, 0))
            ],
        ]
    )
    left["fx"].append({"type": "gain", "gain": ride("cover", "0dB", -120)})
    calls = [n for n in lanes["signal"] if WAIT <= n[0] < TURN]
    # A small pitch-following brass signal; the delayed notes fit inside the answering bars.
    signal = {
        "synth": {
            "layers": [
                {
                    "type": "brass",
                    "brass": {
                        "kind": "trumpet",
                        "mute": "harmon",
                        "air": 0.65,
                        "lip": 0.59,
                        "plunger": 0.22,
                        "flare": 0.63,
                        "growl": 0.05,
                        "tongue": 0.57,
                    },
                }
            ],
            "amp": "a=17ms d=130ms s=0.74 r=150ms",
        }
    }
    part(
        "signal",
        signal,
        1,
        0.08,
        -10,
        [
            "hp cutoff=200",
            "lp cutoff=3600",
            "delay time=3/16 feedback=0.28 mix=0.27 ping_pong=true tone=2180",
        ],
    )
    part("lining", "selkup-parang", -11, -0.10, -11, ["hp cutoff=166", "lp cutoff=2700"])
    gestures = touch(lanes["roof"])
    part(
        "roof",
        suitcase(),
        -5,
        -0.16,
        fx=[
            "hp cutoff=108",
            "lp cutoff=7100",
            "compressor threshold=-24dB ratio=2 attack=17ms release=138ms",
        ],
    )
    keys = tracks[-1]
    keys["auto"] = gestures
    keys["sends"] = {"suitcase": "-4dB", "shelter": "-9dB", "ferry": "0dB"}
    part("door", "bellows-air-clavichord", -11, -0.08, -14, ["hp cutoff=165"], "beb")
    part(
        "floor",
        floor,
        -9,
        fx=[
            "hp cutoff=27",
            {"type": "pump", "on": "kick.k", "depth": "-3dB", "attack": "2ms", "release": "115ms"},
        ],
    )
    part("rubber", "acid-reese", -4, fx=["hp cutoff=68", "lp cutoff=960"])
    part("kick", "909", -2)
    part("snap", "909", 4, -0.07, -13)
    part("tick", "909", 9.5, 0.17, fx=["lp cutoff=9900"])
    part("spring", "dub-spring-bongo", -12, 0.24, -14, ["hp cutoff=270", "lp cutoff=1150"])
    part(
        "zip",
        "selkup-tyldy",
        -5,
        -0.36,
        -13,
        ["glitchbox kind=tensor activity=0.83 size=0.15 tone=0.66 pitch=0.71 spread=0.78 mix=0.41"],
    )
    part("frame", "chamorro-haggan", -4, -0.25, -15, ["hp cutoff=110"])
    part("chain", "makonde-njuga", -12, 0.18, -14, ["hp cutoff=2150", "lp cutoff=10200"])
    paper = {
        "synth": {
            "layers": [{"type": "noise", "color": "white", "level": 0.48}],
            "amp": "a=16ms d=45ms s=0.39 r=58ms",
        }
    }
    part("paper", paper, -5, -0.24, -17, ["hp cutoff=5950", "lp cutoff=13200"])
    for name, key, clock, pan in (("fast", 7, BPM, -0.55), ("slow", 0, 90, 0.55)):
        part(name, teeth(key, clock), -15, pan, -17, ["hp cutoff=140", "lp cutoff=3900"])
        tracks[-1]["auto"] = {
            "teeth": lane(
                [
                    (0, 0),
                    (LIGHTS - STRIDE, 0),
                    (LIGHTS, 1),
                    (WAIT - STRIDE, 1),
                    (WAIT, 0),
                    (TURN, 0),
                    (TURN + 2 * STRIDE, 1),
                    (TURN + 4 * STRIDE, 0),
                ]
            )
        }
        crossing(tracks[-1], name, key)
    canopy(tracks)
    assert not lanes
    return {
        "meta": {
            "title": "Umbrella Exchange",
            "artist": "chirpers",
            "album": "The Rain Index",
            "track": 5,
            "year": 2026,
        },
        "about": "One tune shared between the hammer and the ringing end of the key.",
        "tempo": tempo,
        "event_stable": True,
        "ceiling": "-1.2dB",
        "tail": "3s",
        "tracks": tracks,
        "buses": {
            **valves(tracks),
            **reflections(replies),
            **street(tracks, calls),
            "awning": awning(),
            "under": {
                "auto": {
                    "last": lane(
                        [
                            (0, 0),
                            (OPEN + 7 * LOCK - 0.2, 0),
                            (OPEN + 7 * LOCK, 1),
                            (OPEN + 8 * LOCK - 0.16, 1),
                            (OPEN + 8 * LOCK, 0),
                        ]
                    )
                },
                "sends": {"awning": "-2dB"},
                "fx": [
                    "width width=1",
                    "lp cutoff=800",
                    "wavefold kind=octave folds=.24 symmetry=0 spread=0 mix=1",
                    "hp cutoff=57",
                    "lp cutoff=144",
                    "lp cutoff=156",
                    "width width=0",
                    {"type": "gain", "gain": ride("last", "-3dB", 2)},
                ],
            },
            "left": transfer(WAIT, 0.64),
            "right": transfer(LIGHTS, -0.64),
            "arcade": {"fx": ["hp cutoff=275", "reverb kind=room decay=1.3s mix=1 predelay=15ms"]},
        },
        "master": {
            "fx": [
                "hp cutoff=26",
                "filter kind=lowshelf cutoff=125Hz gain=2.2dB",
                "filter kind=peak cutoff=420Hz q=1.1 gain=-4.4dB",
                "filter kind=peak cutoff=1410Hz q=2 gain=-4.8dB",
                "filter kind=peak cutoff=2540Hz q=1.8 gain=-1.8dB",
                "filter kind=highshelf cutoff=6650Hz gain=1dB",
                "width width=1.14 mono_below=152",
                "gain gain=9dB",
                "limiter ceiling=-1.3dB release=84ms",
            ]
        },
    }


if __name__ == "__main__":
    default = Path(__file__).resolve().parents[3] / "songs/chirpers16-t5.yaml"
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else default
    out.write_text(json.dumps(build_song(), indent=2) + "\n")
