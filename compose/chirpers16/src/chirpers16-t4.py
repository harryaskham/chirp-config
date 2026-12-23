"""The Rain Index, 04. Coin-Op Weather: eleven small teeth turn a four-beat wheel."""

import json
import math
import sys
from collections import defaultdict
from pathlib import Path

BPM = 126
S = 12  # ticks per sixteenth
BEAT, BAR = 4 * S, 16 * S
TEETH = 11
ROWS = (
    "slot",
    "coin",
    "coin2",
    "change",
    "fog",
    "motor",
    "coin3",
    "coin4",
    "change2",
    "refund",
)
END = len(ROWS) * TEETH * BAR
# Two four-bar sentences and a three-bar question. The lost bar is the coin.
HARMONY = {
    "slot": "ADADAGFDGDE",
    "coin": "ADGFADCFBGE",
    "coin2": "ADGFADCFBGE",
    "change": "CBFACDFABGE",
    "fog": "FFCCDDGGADE",
    "motor": "DGCDGFCADEE",
    "coin3": "ADGFADCFBGE",
    "coin4": "ADGFCDGFBGE",
    "change2": "CBFACDFABbX",
    "refund": "ACFfbXcfcXc",
}
# bass, short answer, stab, cut-up top note
VOICING = {
    "A": ("A1", "E2", "G3,B3,C4,E4", "E5"),
    "D": ("D2", "A2", "F#3,C4,E4,A4", "F#5"),
    "G": ("G1", "D2", "B3,D4,F#4,A4", "D5"),
    "C": ("C2", "G2", "G3,B3,D4,E4", "G4"),
    "F": ("F1", "C2", "A3,C4,E4,B4", "E5"),
    "E": ("E2", "B2", "G3,B3,D4,A4", "B4"),
    "B": ("B1", "F#2", "A3,C4,E4,F#4", "A4"),
    "f": ("F1", "C2", "Ab3,C4,Eb4,G4", "Eb5"),
    "b": ("Bb1", "F2", "Ab3,C4,D4,F4", "D5"),
    "X": ("G1", "D2", "G3,B3,D4,F4", "B4"),
    "c": ("C2", "G2", "G3,Bb3,D4,Eb4", "G4"),
}
# 0, 3, 6, 8 out of eleven. A thumb on the lid cuts the decay off the last note.
CATCH = ("E5", "C5", "B4", "G4")
LIFT = ("A4", "C5", "D5", "F#5")
# The long tune ignores the ratchet: two linked breaths ending on a suspended fourth.
TUNE = [
    ((0, "C5", 6), (7, "B4", 2), (10, "G4", 5)),
    ((2, "A4", 3), (6, "F#4", 8)),
    ((0, "B4", 4), (5, "D5", 3), (9, "A4", 6)),
    ((0, "G4", 6), (8, "E4", 7)),
    ((0, "E4", 5), (6, "G4", 3), (10, "C5", 5)),
    ((0, "B4", 5), (6, "A4", 3), (10, "F#4", 5)),
    ((0, "E4", 7), (8, "D4", 2), (11, "G4", 4)),
    ((1, "A4", 9),),
    ((0, "C5", 4), (6, "B4", 3), (10, "A4", 5)),
    ((0, "D5", 8), (10, "B4", 4)),
    ((0, "A4", 9),),
]


# The contact oscillator has one note. Its attacks, not its oscillator, play
# the bass line. Keep real-valued tick offsets up to the nine-decimal score.
ROW = TEETH * BAR
SPIN = ROWS.index("fog") * ROW + ROW // 2
RETURN = ROWS.index("change2") * ROW + ROW // 2
LAP = TEETH * BEAT
RATES = tuple(440 * 2 ** ((n - 69) / 12) for n in (52, 48, 47, 43))  # E3 C3 B2 G2
STRIDE = (3, 3, 2, 3)
TPS = BEAT * BPM / 60


def train(events):
    # A single key and gate. Let the finger lighten as the rim gathers speed.
    def tap(at, speed):
        level = 0.86 * (max(speed, 4) / 4) ** -0.125
        events.append((at, "F#5", 0.29, level))

    def run(start, reverse):
        # One turn of the escapement, then an exponential change of speed.
        span = 3 * LAP / 4
        slow = TPS / (3 * S)
        fast = RATES[0]
        k = math.log(fast / slow) / span
        points = [(i * S, slow) for i in (0, 3, 6, 8)]
        for i in range(math.ceil((fast - slow) / (TPS * k))):
            at = math.log1p(i * TPS * k / slow) / k
            if at < span - TPS / fast:
                points.append((LAP / 4 + at, slow + i * TPS * k))
        for at, speed in points:
            tap(start + (LAP - at if reverse else at), speed)

    def sing(start, reverse, hold):
        stride = STRIDE[::-1] if reverse else STRIDE
        rates = RATES[::-1] if reverse else RATES
        for width, rate in zip(stride, rates, strict=True):
            step = TPS / rate
            count = math.floor(width * BEAT * hold / step)
            for i in range(count):
                tap(start + step * i, rate)
            start += width * BEAT

    # The opening gives away the four gaps before anyone can name the notes.
    for row in (0, 1, 3):
        for offset in (0, 3, 6, 8):
            tap(row * ROW + 3 * BAR + offset * S, TPS / (3 * S))
    run(SPIN, False)
    sing(SPIN + LAP, False, 0.94)
    sing(SPIN + 2 * LAP, False, 0.48)
    sing(RETURN, True, 0.94)
    run(RETURN + LAP, True)
    # After the kit stops, one chipped C minor version of the title.
    # Nine contacts per syllable. The pitch comes from their spacing.
    for beat, midi in zip((418, 421, 424, 426), (51, 48, 46, 43), strict=True):
        rate = 440 * 2 ** ((midi - 69) / 12)
        for j in range(9):
            tap(beat * BEAT + j * TPS / rate, rate)


def arc(points):
    return {"points": [[f"{t / BEAT:g}b", value] for t, value in points]}


def ride(src, value, depth):
    return {"value": value, "mod": [{"src": "auto." + src, "amount": depth}]}


# An answer under the pulse. Shift it up an octave on the second pass.
CHANGE = [
    (1, "E4", 6),
    (3, "A3", 8),
    (1, "G4", 12),
    (6, "C4", 6),
    (1, "D4", 7),
    (4, "B3", 8),
    (2, "G3", 6),
    (6, "B3", 7),
    (0, "F#4", 8),
    (2, "G4", 6),
]


def score(events):
    out = []
    cursor = 0
    for t, key, dur, v in sorted(events):
        assert cursor <= t < t + dur <= END, (cursor, t, key, dur)
        if t > cursor:
            out.append(f"R/{(t - cursor) / BEAT:.9f}b")
        pitch, marker, expression = key.partition("^")
        out.append(f"{pitch}/{dur / BEAT:.9f}b@{v:.3f}{marker}{expression}")
        cursor = t + dur
    if cursor < END:
        out.append(f"R/{(END - cursor) / BEAT:.9f}b")
    return " ".join(out)


REFUND = ROWS.index("refund") * ROW


def springs(offset=True):
    # Two copies of one short strike. Align the teeth and the low octave
    # wins. Put one halfway between the others and the frequency doubles.
    first = []
    second = []
    t = REFUND
    for lap, keys in enumerate(((40, 36, 35, 31), (31, 34, 36, 31))):
        for width, midi in zip(STRIDE, keys, strict=True):
            rate = 440 * 2 ** ((midi - 69) / 12)
            dt = TPS / rate
            for n in range(math.floor(width * BEAT / dt) - 1):
                u = n * dt / BEAT
                # Change by half a tooth in an eighth of a beat. On
                # the way back the low note is the reply.
                phase = min(1, max(0, 8 * (u - width / 2) + 0.5))
                if lap:
                    phase = 1 - phase
                level = 0.52 * (70 / rate) ** 0.23
                first.append((t + n * dt, "F#4", 0.6, level))
                lag = dt * phase / 2 if offset else 0
                second.append((t + n * dt + lag, "F#4", 0.6, level))
            t += width * BEAT
    return first, second


WHEEL = ("near", "two", "three", "four", "five", "far")
DRIVE = SPIN + 3 * LAP


def wheel(lock=False):
    # Six equal springs. For an m-fold split, put 6/m of them at
    # each of m equally spaced phases. The first surviving line is m*f.
    lanes = {name: [] for name in WHEEL}
    for lap, midi in enumerate((31, 29)):
        rate = 440 * 2 ** ((midi - 69) / 12)
        dt = TPS / rate
        start = DRIVE + lap * LAP
        order = (1, 2, 3, 6) if not lap else (6, 3, 2, 1)
        cuts = (0, 3, 6, 8) if not lap else (0, 3, 5, 8)
        for j, name in enumerate(WHEEL):
            for n in range(math.floor(LAP / dt) - 1):
                u = n * dt / BEAT
                i = max(k for k, v in enumerate(cuts) if v <= u)
                count = order[i]
                old = order[max(0, i - 1)]
                # Ease the clutch so the moving teeth don't overtake.
                w = min(1, (u - cuts[i]) * 4)
                w = w * w * (3 - 2 * w)
                phase = (1 - w) * (j % old) / old + w * (j % count) / count
                at = start + (n + (0 if lock else phase)) * dt
                lanes[name].append((at, "F#4", 0.6, 0.185))
    # Use sixth gear as a melody voice. Each pin plays at one sixth
    # of Ebb's frequency. Their attacks interleave to make a single
    # decaying note at the piano's pitch. Shorten the last D to a pickup.
    for k, midi in enumerate((59, 61, 64, 66, 69, 67, 64, 62)):
        rate = 440 * 2 ** ((midi - 69) / 12)
        spacing = TPS / rate
        t = DRIVE + 2 * LAP + k * 3 * BEAT // 2
        duration = (1.28 if k < 7 else 0.44) * BEAT
        cycles = math.floor(duration / (6 * spacing))
        for n in range(cycles):
            level = (0.30 + 0.30 * math.exp(-4 * n / cycles)) * (
                1.02,
                1.1,
                1.36,
                1.16,
                1.41,
                1.48,
                1.3,
                0.9,
            )[k]
            for j, name in enumerate(WHEEL):
                at = t + (6 * n + (0 if lock else j)) * spacing
                lanes[name].append((at, "F#4", 0.6, level))
    for name, events in zip(("near", "far"), springs(not lock), strict=True):
        lanes[name].extend(events)
    return lanes


def teeth(edge):
    # Scramble the fifth contact into air. No noise patch: each grain
    # contains the same attack. Read it backwards to draw breath.
    start = SPIN + LAP
    source = SPIN + LAP // 4
    edge["auto"]["tap"] = arc(
        [
            (0, 0),
            (source - BEAT // 3, 0),
            (source, 1),
            (source + BEAT // 8, 1),
            (source + BEAT // 4, 0),
        ]
    )
    edge["sends"]["teeth"] = ride("tap", "-120dB", 120)
    score = []
    for end, span, n, weight, reverse in [
        (0, 3, 335, 0.73, True),
        (0.05, 0.16, 48, 0.89, False),
        (5.96, 0.19, 52, 1, False),
        (6.28, 0.31, 90, 0.45, True),
        (8.05, 0.4, 87, 0.72, False),
        (10.95, 1.06, 190, 0.92, True),
    ]:
        # Thicken each puff without turning up the metal.
        n *= 4
        head = source / BEAT - 0.0002 + (0.00255 * BPM / 60 if reverse else 0)
        for k in range(n):
            u = k / n
            jitter = ((k + 1) ** 2 * math.sqrt(5)) % 1
            t = start + (end - span + span * (k + jitter * 0.95) / n) * BEAT
            pan = (2 * ((k * math.sqrt(3)) % 1) - 1) * 0.86
            score.append(
                {
                    "at": f"{t / BEAT:.7f}b",
                    "from": f"{head:.6f}b",
                    "len": "2.55ms",
                    "fade": ".18ms",
                    "tone": 0.83,
                    "pitch": round(6 * ((k * math.sqrt(13)) % 1) - 3, 5),
                    "speed": -1 if reverse else 1,
                    "pan": round(pan, 5),
                    "level": round(weight * (u**1.6 if reverse else (1 - u) ** 1.4), 6),
                }
            )
    return {
        "fx": [
            "width width=0",
            {"type": "rollscore", "dry": 0, "gestures": score},
            "hp cutoff=1160",
            "filter kind=peak cutoff=2930 q=1 gain=-3dB",
            "lp cutoff=5600",
            "gain gain=1dB",
        ]
    }


def throat(edge):
    # The spin supplies the pitch. Let it push air through a mouth.
    edge["auto"]["lip"] = arc(
        [
            (0, 0),
            (SPIN + LAP - BEAT, 0),
            (SPIN + LAP, 1),
            (SPIN + 2 * LAP - BEAT // 6, 1),
            (SPIN + 2 * LAP, 0),
        ]
    )
    edge["sends"]["lip"] = ride("lip", "-120dB", 113)
    edge["auto"]["stop"] = arc(
        [
            (0, 0),
            *[
                (start * BEAT + i, v)
                for start in [212, 215, 217, 220]
                for i, v in ((-17, 0), (-10, 1), (-3, 1), (0, 0))
            ],
        ]
    )
    edge["fx"].append({"type": "gain", "gain": ride("stop", "0dB", -17)})
    return {
        "teeth": teeth(edge),
        "lip": {
            "auto": {
                "turn": arc(
                    [
                        (0, 0),
                        *[
                            (round(t * BEAT), v)
                            for t, v in [
                                (208, -0.75),
                                (210, -0.75),
                                (211.7, -0.24),
                                (212, 0.9),
                                (214.8, 0.9),
                                (215, -0.9),
                                (216.77, -0.9),
                                (217, 0.75),
                                (219.6, 0),
                            ]
                        ],
                    ]
                ),
                "shape": arc(
                    [
                        (0, 0.75),
                        *[
                            (round(t * BEAT), x / 4)
                            for t, x in [
                                (209, 3),
                                (210.05, 3),
                                (211.08, 2),
                                (211.7, 4),
                                (212, 0),
                                (213.81, 0),
                                (214.48, 3),
                                (215, 4),
                                (215.42, 1),
                                (216.82, 1),
                                (217.22, 0.5),
                                (218.75, 0.5),
                                (219.9, 4),
                            ]
                        ],
                    ]
                ),
            },
            "fx": [
                "width width=0",
                {"type": "formant", "vowel": ride("shape", 0, 4), "q": 7, "mix": 1},
                "hp cutoff=190",
                "lp cutoff=3800",
                {"type": "pan", "pan": ride("turn", 0, 0.49)},
            ],
        },
    }


def pause(tracks):
    # Delay the weight of the band without moving the eleven.
    for name in ("round", "spring", "token", "stamp", "copper", "nickel"):
        tr = tracks[name]
        t = SPIN + 2 * LAP
        tr.setdefault("auto", {})["clutch"] = arc(
            [
                (0, 0),
                (t - BEAT, 0),
                (t, 1),
                (t + 3 * BEAT, 0.8),
                (t + 6 * BEAT, 0.24),
                (t + 8 * BEAT, 0),
            ]
        )
        tr.setdefault("fx", []).append({"type": "gain", "gain": ride("clutch", "0dB", -6)})
    for name in ("near", "far"):
        tr = tracks[name]
        tr["fx"].append(
            {
                "type": "filter",
                "kind": "peak",
                "cutoff": 106,
                "q": 0.85,
                "gain": ride("box", "0dB", 2.35),
            }
        )
        tr["auto"]["box"] = arc(
            [
                (0, 0),
                (REFUND - BEAT, 0),
                (REFUND, 1),
                (REFUND + 2 * LAP, 1),
                (REFUND + 2 * LAP + BEAT, 0),
            ]
        )
        tr["fx"].append(
            {
                "type": "filter",
                "kind": "peak",
                "cutoff": 350,
                "q": 1.45,
                "gain": ride("box", "0dB", -6.5),
            }
        )


def bellows(piano, returns):
    # Pass the spinning coin's four syllables to the four piano keys.
    # Read a shorter version of each from the lip bus into a silent key.
    syllables = []
    taps = []
    sides = []
    push = []
    # Each key sheds more teeth. The sixth tooth hands off to the wheel.
    for slot, m, count, span in [
        (7, 55, 1, 0.89),
        (19, 57, 2, 0.89),
        (29, 62, 3, 0.66),
        (39, 59, 6, 0.72),
    ]:
        note = (SPIN + 2 * LAP + slot * S) / BEAT
        step = BPM / 60 / (440 * 2 ** ((m + 12 - 69) / 12))
        for j in range(count):
            start = note + 0.09 + span * j / count
            cycles = math.floor(span * 0.53 / count / step)
            weight = {1: 0.06, 2: 1, 3: 0.3, 6: (0.25, 0.63, 0.55, 0.27, 0, 0)[j % 6]}[count]
            for pts, value in ((sides, (-1) ** j), (push, weight)):
                pts.extend(
                    [((start - 0.004) * BEAT, value), ((start + span * 0.74 / count) * BEAT, value)]
                )
            for k in range(cycles):
                taps.append(
                    {
                        "at": f"{start + k * step:.9f}b",
                        "from": f"{note + 0.0525:.6f}b",
                        "len": "1.57ms",
                        "fade": ".18ms",
                        "level": round(0.9 * (1 - k / cycles) ** 0.35, 6),
                    }
                )
    t = SPIN / BEAT + LAP / BEAT
    for i, (slot, width) in enumerate(zip((7, 19, 29, 39), STRIDE, strict=True)):
        note = SPIN / BEAT + 2 * LAP / BEAT + slot / 4
        at = note + 0.015
        span = (0.98, 0.98, 0.61, 0.96)[i]
        syllables.append(
            {
                "at": f"{at:g}b",
                "from": f"{t + (0.33 if i == 2 else 0.08):g}b",
                "len": f"{span:g}b",
                "speed": 2,
                "fade": "9ms",
                "level": 2,
            }
        )
        t += width
    returns["lip"]["sends"] = {"bellows": "0dB"}
    returns["bellows"] = {
        "gain": "-120dB",
        "fx": ["width width=0", {"type": "rollscore", "dry": 0, "gestures": syllables}],
    }
    piano.setdefault("sends", {})["pallet"] = "0dB"
    returns["pallet"] = {
        "auto": {"sides": arc(sides), "push": arc(push)},
        "pan": ride("sides", 0, 0.52),
        "fx": [
            "width width=0",
            {"type": "rollscore", "dry": 0, "gestures": taps},
            "hp cutoff=245",
            {
                "type": "vocoder",
                "key": "bellows",
                "bands": 24,
                "attack": "2ms",
                "release": "22ms",
                "mix": 1,
            },
            {"type": "gain", "gain": ride("push", "-17.1dB", 11)},
        ],
    }


def payout(pickups, tin, returns):
    # Pack the four replies end to end. Pass that reel along the song
    # in seven steps. The short G, A, D and B sounds are the actual
    # result of the earlier piano, contact wheel and vocoder.
    def read(at, origin, width, fade=0.002, level=1):
        return {
            "at": f"{at:.9f}b",
            "from": f"{origin:.9f}b",
            "len": f"{width:.9f}b",
            "level": round(level, 6),
            "fade": f"{fade:.9f}b",
        }

    def scorecard(rows):
        return {"type": "rollscore", "dry": 0, "gestures": rows}

    first = (SPIN + 3 * LAP) / BEAT + 0.25
    pack = []
    order = []
    cells = (1, 2, 3, 6)
    for i, (slot, n, span, key) in enumerate(
        zip((7, 19, 29, 39), cells, (0.89, 0.89, 0.66, 0.72), (67, 69, 74, 71), strict=True)
    ):
        start = (SPIN + 2 * LAP + slot * S) / BEAT + 0.09
        group = first + i
        pack.append(read(group, start, span))
        for j in range(n):
            order.append((group + span * j / n, span / n, 440 * 2 ** ((key - 69) / 12), i, j))
    path = [scorecard(pack)]
    for lap in range(7):
        start = first + lap * 21
        path.append(scorecard([read(start + 21, start, 3.9)]))
    # Stretch each cut over its own gap. Walk backwards along the
    # burst a pitch period at a time while the weight moves between
    # successive windows. The original rate sets the spacing.
    pay = []
    slow = []
    swing = []
    stops = pickups[-len(order) :] + [REFUND / BEAT - 2]
    for k, (src, span, hz, i, j) in enumerate(reversed(order)):
        at = stops[k]
        length = stops[k + 1] - at
        # Let tin itself open the gate. Hold it open with a stretched
        # copy of the same pickup, keeping pace with the slowing edge.
        linger = length * (0.55 if i else 0.26) - 0.115
        slow.append(
            {
                **read(at + 0.115, at + 0.018, linger, 0.006, 1.7),
                "pitch": -12,
                "speed": 0.045 / linger,
            }
        )
        side = (-1) ** k * (11 - k) / 11
        swing.extend([(at * BEAT, side), ((at + length * 0.84) * BEAT, side)])
        period = BPM / 60 / hz
        hop = period * 3
        count = math.ceil(length / hop)
        body = int(span * 0.52 / period) - 6
        for u in range(count):
            phase = u / (count - 1)
            start = src + 147 + period * (1 + round(body * (1 - phase)))
            level = (2.05, 2.1, 1.83)[i] if i < 3 else (0.71, 0.54, 0.61, 0.77, 1, 1.22)[j]
            pay.append(read(at + u * hop, start, 2 * hop, hop * 0.94, level))
    returns["pallet"]["sends"] = {"purse": "0dB"}
    tin.setdefault("sends", {})["till"] = "0dB"
    returns["till"] = {"gain": "-120dB", "fx": [{**scorecard(slow), "dry": 1}]}
    returns["purse"] = {
        "auto": {"swing": arc(swing)},
        "pan": ride("swing", 0, 0.62),
        "fx": [
            *path,
            scorecard(pay),
            "width width=0",
            "gate key=till threshold=-38dB attack=3ms hold=5ms release=11ms",
            "lp cutoff=540",
            "lp cutoff=540",
            "gain gain=7dB",
        ],
    }


def squeeze_patch():
    def brass(chamber, level, sag, air, valve):
        return {
            "type": "reed",
            "level": level,
            "reed": {
                "chamber": chamber,
                "ranks": "single",
                "bellows": ride("wind", 0.78, 1),
                "bright": ride("shutter", 0.52, 1),
                "bite": ride("edge", 0.48, 1),
                "air": air,
                "valve": valve,
                "sag": sag,
            },
        }

    return {
        "fx": ["gain gain=4.39dB"],
        "synth": {
            "amp": "a=7ms d=340ms s=.77 r=119ms",
            "layers": [
                brass("bandoneon", ride("palm", "0dB", 12), 19, 0.41, 0.47),
                {
                    **brass("accordion", ride("heel", "-16dB", 13), 31, 0.12, 0.09),
                    "semi": -12,
                    "cents": -3,
                },
                {
                    "type": "modal",
                    "modes": "bar",
                    "semi": -10.4,
                    "decay": "46ms",
                    "bright": 0.33,
                    "strike": 0.44,
                    "level": ride("key", "-22dB", 24),
                },
                {"type": "noise", "color": "brown", "level": ride("hide", "-39dB", 28)},
            ],
        },
    }


def concertina(rows, prior=None, reset=False):
    location = {"D4": 0, "E4": 1, "F#4": 3, "G4": 2, "A4": 5, "B4": 4, "C5": 6, "D5": 8}
    points = []
    stop = 0
    stored = 0.0
    extension = 0.41
    direction = 1
    index = 0
    for j, (tick, n, length, velocity) in enumerate(rows):
        a = tick / BEAT
        d = length / BEAT
        rest = a - stop
        stop = a + d
        if rest > 2.1 or reset:
            stored = 0.0
            extension = 0.41
            direction = 1
            index = location[n]
        # Change stroke before running out of room. Leave the hand on the grille.
        expense = (0.11 + 0.18 * d) * velocity
        turn = not 0.06 < extension + direction * expense < 0.94
        if turn:
            direction = -direction
        distance = abs(index - location[n])
        index = location[n]
        carry = stored * math.exp(-rest * 60 / BPM / 1.85)
        grip = 0.76 + 0.32 * carry - 0.024 * turn - 0.006 * distance
        body = 0.73 + 0.14 * velocity + 0.035 * direction - 0.09 * abs(extension - 0.5)
        attack = 0.39 + 0.52 * carry - 0.044 * turn + 0.19 * (rest > 2.1)
        hole = 0.45 + 0.21 * direction + 0.1 * (extension - 0.5)

        def put(t, p, b, h, v, f, k, r, a=a):
            points.append((a + t, p - 0.78, b - 0.48, h - 0.52, v, f, k, r))

        for t in (-0.058, 0.012):
            put(
                t,
                grip,
                0.47 + 0.42 * carry,
                hole,
                attack,
                0.13 * direction,
                0.37 * carry + 0.014 * distance,
                0.47 * carry,
            )
        put(
            0.065,
            grip + 0.027,
            0.54 + 0.28 * carry,
            hole + 0.06,
            0.84 * attack,
            0.09 * direction,
            0.13,
            0.22,
        )
        put(
            0.143,
            0.53 * body + 0.47 * grip,
            0.49 + 0.09 * direction,
            hole + 0.1,
            0.42 * attack,
            0.034,
            -0.25,
            0.015,
        )
        for k in range(1, 9):
            u = k / 8
            t = 0.143 + u * (d - 0.19)
            tremor = 0.028 * math.sin(2 * math.pi * t * (4.2 + extension) * 60 / BPM) * u
            arch = math.sin(math.pi * u)
            put(
                t,
                body + 0.058 * arch - 0.18 * u**4 + tremor,
                0.29 + 0.25 * arch + 0.12 * direction,
                hole + 0.15 * arch - 0.1 * u,
                0.064 * arch - 0.09 * u + tremor,
                0.17 * arch - 0.07 * direction,
                -0.78,
                -0.44 + 0.13 * arch,
            )
        put(d + 0.02, 0.41, 0.16, hole * 0.42, -0.16, -0.14, -0.38, 0.28 if turn else 0.04)
        put(d + 0.12, 0.18, 0.08, 0.16, -0.39, -0.44, -0.73, -0.58)
        closure = velocity * (0.08 if j == prior else 1.0)
        stored = (0.54 + 0.14 * direction + 0.12 * extension + 0.14 * carry) * closure
        extension += direction * expense
    return {
        name: {"points": [[f"{r[0]:.8f}b", round(r[i], 7)] for r in points]}
        for i, name in enumerate(("wind", "edge", "shutter", "palm", "heel", "key", "hide"), 1)
    }


def organ(still=False):
    # The A from the last bar before the piano. Fold its sustain into eleven beats.
    # Am, G, Em, D. Three voices tilt out of a chord and back on the fourth lap.
    source = 7 * ROW / BEAT - BAR / BEAT
    chords = ((0, 3, 7), (-2, 2, 5), (-5, -2, 2), (-7, -3, 0))
    out = []
    for j in range(len(chords) * len(STRIDE)):
        bar, step = divmod(j, 4)
        base = source + 4 + (bar * TEETH + sum(STRIDE[:step])) / 4
        for i, pitch in enumerate(chords[bar]):
            slot = (i + step) % 3
            slip = (min(j, 15 - j) / 7) * slot * 0.17
            out.append(
                {
                    "at": f"{base + (0 if still else slip):.8f}b",
                    "from": f"{source + 0.38 + 0.27 * i + 0.083 * step:.8f}b",
                    "len": "0.32b",
                    "speed": 1,
                    "pitch": pitch,
                    "pan": (-0.69, 0.13, 0.76)[i] * (-1) ** bar,
                    "tone": 0.71 + 0.1 * i,
                    # Lean into the two teeth under the piano's C and A.
                    "level": (0.91, 1.13, 1.34)[slot] * {1: 1.85, 7: 2.93}.get(j, 1),
                    "fade": ".032b",
                }
            )
    return sorted(out, key=lambda x: x["at"])


def shutters(rows, tracks, returns):
    # The button line now has its own verse without the pulse doubling it.
    def lane(points):
        return {"points": [[f"{b:.8f}b", v] for b, v in points]}

    pulse = next(t for t in tracks if t["name"] == "canary")
    tracks.append(
        {
            "name": "sigh",
            "patch": squeeze_patch(),
            "score": score(rows),
            "auto": concertina(rows),
            "gain": "-14dB",
            "pan": pulse["pan"],
            "out": "case",
            "sends": {"oak": "-2dB", "zinc": "-3dB", "vault": "-2dB", "fan": "0dB"},
        }
    )
    throw = []
    air = []
    for j, (tick, _, length, _) in enumerate(rows):
        a = tick / BEAT
        end = a + length / BEAT
        nxt = rows[j + 1][0] / BEAT if j + 1 < len(rows) else 325
        gap = nxt - end
        extent = 1 if gap > 0.47 else 0.31
        throw.extend(
            [
                (a - 0.048, 0),
                (end - 0.034, 0),
                (end + min(0.13, 0.45 * gap), extent),
                (end + min(0.79, 0.68 * gap), 0.76 * extent),
            ]
        )
        air.extend([(a - 0.048, 0.19), (end, 0.36 * extent), (end + min(0.63, 0.64 * gap), extent)])
    throw.append((325, 0))
    air.append((325, 0.14))

    def wall(ms, pan, hz):
        return {
            "gain": "-9dB",
            "pan": pan,
            "fx": [
                "width width=0",
                "hp cutoff=176",
                f"delay time={ms}ms feedback=.07 tone={hz} mix=1",
            ],
        }

    returns.update(
        {
            "case": {
                "gain": "2dB",
                "fx": [
                    "hp cutoff=134",
                    "lp cutoff=6220",
                    "filter kind=peak cutoff=1130Hz q=1.24 gain=-2dB",
                    "compressor threshold=-28dB ratio=1.8 attack=17ms release=76ms",
                ],
            },
            "oak": wall(11.3, 0.74, 2650),
            "zinc": wall(21.9, -0.86, 4900),
            "vault": {
                "auto": {"vent": lane(air), "spill": lane(throw)},
                "gain": ride("spill", "-17dB", 21),
                "fx": [
                    "hp cutoff=270",
                    {
                        "type": "plate",
                        "kind": "lex224",
                        "mix": 1,
                        "decay": ride("vent", 0.21, 0.5),
                        "damp": ride("vent", 0.78, -0.48),
                        "spread": 0.92,
                    },
                    "compressor key=case threshold=-45dB ratio=8 attack=1ms release=71ms",
                ],
            },
            "fan": {
                "gain": "3dB",
                "fx": [
                    "width width=0",
                    {"type": "rollscore", "dry": 0, "gestures": organ()},
                    "hp cutoff=203",
                    "reverb kind=chamber decay=.42s mix=.23 predelay=15ms",
                    "compressor key=tape threshold=-36dB ratio=4 attack=2ms release=68ms",
                ],
            },
        }
    )


# Four syllables on the four teeth, now twice the width of the ping.
# Owe the last word a resolution for the whole length of the second verse.
LINES = {
    "coin": ("k-oy1-n aa1-p w-eh1 dh-er0", "E4 C4 B3 G3"),
    "keep": ("k-iy1-p dh-ah0 ch-ey1-n-jh", "A3 B3 E4"),
    "paid": ("p-ey1-d f-er0 s-ah1-n sh-ay2-n", "E4 G4 F#4 D4"),
    "rain": ("g-aa1-t dh-ah0 r-ey1-n", "D4 B3 A3"),
    "press": ("p-r-eh1-s f-er0 th-ah1-n d-er0", "C4 D4 E4 A3"),
    "wait": ("w-ey1-t f-er0 ch-ey1-n-jh", "A3 B3 G3"),
    "quiet": ("p-ey1-d f-er0 s-ay1 l-ah0-n-s", "E4 G4 F#4 D4"),
    "keep it": ("k-iy1-p dh-ah0", "A3 B3"),
    "change": ("ch-ey1-n-jh", "A3"),
}


def weather(lanes):
    # The bandoneon has the old button tune. Spend the pulse channel
    # on the person at the machine. Leave the coin alone in the fog.
    lanes["canary"].clear()
    for name, part in lanes.items():
        events = []
        for e in part:
            t = e[0] / BEAT
            if 12 <= t < 44 and name not in ("edge", "round", "tread", "palm"):
                continue
            if 44 <= t < 88:
                if name in ("copper", "nickel", "skip", "rim", "spring", "stamp", "brush"):
                    continue
                if name in ("tin", "palm") and (t - 44) % 11 < 5.5:
                    continue
                if name == "tread" and t >= 84:
                    continue
            if 88 <= t < 132:
                # Let the reply change registers instead of doubling a lead.
                if name in ("awning", "skip", "rim", "round", "spring", "palm", "token"):
                    continue
                if name in ("copper", "nickel", "stamp", "tin") and t < 110:
                    continue
            if 132 <= t < 176:
                if name not in ("palm", "tin", "tread", "edge", "spring"):
                    continue
                if name != "edge" and t < 143:
                    continue
            if 176 <= t < 198 and name not in ("tape", "rim"):
                continue
            if 264 <= t < 288 and name not in ("tread", "brush", "token", "spring"):
                continue
            # Let three cuts of 'rain' steal the kicks on their way to the buttons.
            if name == "tread" and t in (281, 283, 284):
                continue
            if 288 <= t < 324 and name in ("skip", "nickel", "copper", "brush", "token"):
                continue
            if 324 <= t < 352:
                if name not in ("tread", "palm", "round", "counter"):
                    continue
                if t >= 346:
                    continue
            if 352 <= t < 374 and (name not in ("spring", "tread", "palm") or t < 356):
                continue
            events.append(e)
        part[:] = events

    # On the way in the answers fall across the bars. Turn the missing
    # fourth kick of the old fill into a whole bar of suspended time.
    def add(part, beat, key, dur, v):
        lanes[part].append((round(beat * BEAT), key, round(dur * BEAT), v))

    for i in range(4):
        for j, off in enumerate((0, 3, 6, 8)):
            at = 16 + i * 5.5 + off / 2
            if i % 2 == 0:
                add("copper", at, CATCH[j], 0.22, 0.8 - 0.08 * j)
            elif i == 3:
                add("nickel", at, LIFT[j], 0.25, 0.67)
    # Answer the title on the upbeat. Alternate the bass between
    # a held pedal and a pair of short, late pulls.
    for i, key in enumerate("ADGCEAGDBF"):
        t = 88 + i * 4
        root, reply, _, _ = VOICING[key]
        if i % 2:
            add("round", t + 0.57, root, 0.78, 0.82)
            add("round", t + 2.62, reply, 0.56, 0.75)
        else:
            add("round", t + 0.5, root, 2.75, 0.78)
    lanes["counter"][:] = [
        (t, n[:-1] + str(int(n[-1]) + 1) if 110 * BEAT <= t < 128 * BEAT else n, d, v)
        for t, n, d, v in lanes["counter"]
    ]
    # Change the feet: follow the phrase while the claps mark the bar.
    for t in (132, 264, 352):
        for i, off in enumerate((0, 3, 6, 8)):
            add("stamp", t + off, VOICING["ACGE"[i]][2], 0.47, 0.68)
    for j in range(4):
        for i, off in enumerate((0, 3, 6, 8)):
            t = 264 + 5.5 * j + off / 2
            add("round", t, ("E2", "C2", "B1", "G1")[i], 0.73, 0.78)
    for t in (28, 32, 36, 40, 44, 55, 66, 77, 176, 187, 324, 335):
        if t < 44:
            add("stamp", t + 0.48, VOICING["ADGE"[(t - 28) // 4]][2], 0.48, 0.67)
        elif t in (176, 187):
            add("awning", t, "A3,C4,E4,G4" if t == 176 else "G3,B3,D4,F#4", 8, 0.64)
        else:
            add("stamp", t + 5.75, VOICING["ADGE"[(t // 11) % 4]][2], 0.72, 0.74)
    # The invitation, two verses and a final withheld word.
    lyric = [
        (12, "coin"),
        (23, "keep"),
        (34, "coin"),
        (44, "paid"),
        (55, "rain"),
        (66, "coin"),
        (77, "keep"),
        (132, "press"),
        (143, "wait"),
        (154, "quiet"),
        (165, "rain"),
        (176, "coin"),
        (187, "keep"),
        (264, "paid"),
        (275, "rain"),
        (324, "coin"),
        (335, "keep it"),
        (352, "change"),
    ]
    cuts = []
    for j, (start, line) in enumerate(lyric):
        phones, melody = LINES[line]
        units = 1 if start in (176, 187) else 0.5
        syllables = list(zip(phones.split(), melody.split(), strict=True))
        for i, (ph, n) in enumerate(syllables):
            t = start + sum(STRIDE[:i]) * units
            final = i == len(syllables) - 1
            dur = STRIDE[i] * units
            if final:
                dur = 3.25 if line == "change" else ((4 if len(syllables) == 3 else 2.5) * units)
            # Accent, scoop, consonant release and how quickly air leaks in.
            v = (0.91, 0.73, 0.89, 0.74)[i] - (j % 3) * 0.038
            tilt = 0.16 if start in (12, 132, 176) else 0.49
            end = 0.18 if final else 0.61
            expr = f"^ph={ph}^lean={tilt}>0.83>{end}^fall=-0.19>0>{-0.21 if final else 0.02}"
            add("canary", t, n + expr, dur, v)
        if line not in ("paid", "rain", "quiet", "keep it", "keep") or start == 187:
            continue
        # The machine gives the vowel back in change. One and two taps
        # in the verse, three on the way out, then six in the held breath.
        count = 6 if start == 335 else (3 if start >= 264 else (2 if line == "rain" else 1))
        for k in range(count):
            off = (0, 1.5, 2.75, 3.75, 4.5, 5)[k]
            cut = (0, 3, 7, 12, 7, 0)[k]
            cuts.append(
                {
                    "at": f"{start + (11 if count == 6 else 6.5) + off:g}b",
                    "from": f"{t + 0.17:g}b",
                    "len": f"{(0.88, 0.69, 0.52, 0.35, 0.27, 0.18)[k]}b",
                    "speed": 0.42 if k % 2 == 0 else 0.73,
                    "pitch": cut,
                    "pan": round((-1) ** k * (0.69 - 0.08 * k), 3),
                    "level": (1.82 if k == 0 else 1.65) * (1 + k * 0.11),
                    "fade": "9ms",
                }
            )
    return cuts


def singer():
    return {
        "about": "Close alto. A soft start, pressure in the middle and air at the end.",
        "play": {"gate": 1, "mono": True, "glide": "76ms", "glide_smooth": True},
        "synth": {
            "amp": "16ms 0s 1 105ms",
            "layers": [
                {
                    "type": "voice",
                    "join": True,
                    "inhale": 0.3,
                    "even": 1,
                    "diction": 3,
                    "effort_tilt": 1,
                    "tract": 0.93,
                    "ring": 0.23,
                    "vary": 0.32,
                    "effort": {"value": 0.22, "mod": [{"src": "expr.lean", "amount": 0.51}]},
                    "breath": {"value": 0.36, "mod": [{"src": "expr.lean", "amount": -0.28}]},
                    "speech": {"value": 0.55, "mod": [{"src": "expr.lean", "amount": -0.49}]},
                    "pulse_vary": 0.38,
                    "pulse_rate": 5.1,
                    "ph_early": 0.63,
                    "ph_soft": 0.36,
                    "consonant_level": 0.88,
                    "formant_tune": 0.38,
                }
            ],
            "lfo": {
                "vib": {
                    "wave": "sine",
                    "rate": "5.2hz",
                    "delay": "188ms",
                    "fade": "285ms",
                    "wander": 0.5,
                    "retrig": True,
                }
            },
            "pitch": {
                "value": 0,
                "mod": [{"src": "expr.fall", "amount": 1}, {"src": "lfo.vib", "amount": 0.13}],
            },
        },
    }


def shop(cuts):
    return {
        "booth": {
            "pan": -0.42,
            "fx": [
                "width width=0",
                "hp cutoff=230",
                "delay time=8.8ms tone=4000 feedback=.12 mix=1",
                "compressor key=canary threshold=-34dB ratio=3 attack=3ms release=93ms",
            ],
        },
        "landing": {
            "pan": 0.28,
            "fx": [
                "hp cutoff=290",
                "lp cutoff=6100",
                "plate kind=emt240 decay=.36 damp=.49 drive=.43 predelay=.071 spread=.88 mix=1",
                "compressor key=canary threshold=-40dB ratio=5 attack=2ms release=148ms",
            ],
        },
        "slotback": {
            "gain": "1dB",
            "fx": [
                "width width=0",
                {"type": "rollscore", "dry": 0, "gestures": cuts},
                "hp cutoff=174",
                "lp cutoff=4300",
                "delay time=14ms tone=3300 feedback=0 mix=.15",
                "duck by=tread depth=-4dB attack=1ms release=96ms",
            ],
        },
    }


def build():
    lanes = defaultdict(list)
    for row, section in enumerate(ROWS):
        start = row * TEETH * BAR
        assert len(HARMONY[section]) == TEETH
        opening = section == "slot"
        hook = section.startswith("coin")
        shuffle = section.startswith("change")
        soft = section == "fog"
        closing = section == "refund"
        reprise = section in ("coin3", "coin4", "change2")
        # At 126, the previous track's quarter is three eighths. Tip those
        # slow drops out one by one before the quarter-note motor catches.
        if opening or soft:
            ebb = ("B3", "C#4", "E4", "F#4", "A4", "G4", "E4", "D4")
            for i, k in enumerate(ebb if opening else reversed(ebb)):
                lanes["tape"].append((start + i * BEAT * 3 // 2, k, BEAT, 0.62))
        for bar, key in enumerate(HARMONY[section]):
            t = start + BAR * bar
            root, reply, chord, splash = VOICING[key]
            # Swing the offbeat fingers; the kick and the escapement stay put.
            swing = (0, 2, 4, 5, 6, 7, 6, 5, 4, 2, 0)[bar]
            fill = bar in (3, 7, 10)
            stop = BAR - BEAT if bar == 10 and section not in ("coin", "coin3") else BAR

            def hit(track, at, pitch, length, vel, t=t, stop=stop):
                if at < stop:
                    lanes[track].append((t + at, pitch, min(stop - at, length), vel))

            # Two breath marks. Spend the last bar paying the coin back in
            # half-lengths against the missing kick. The answer moves down an octave.
            if bar == 10 and section in ("coin2", "coin4"):
                for j, k in enumerate((0, 36, 66, 90, 108, 120)):
                    note = ("E5", "C5", "B4", "G4", "C5", "E5")[j]
                    if reprise:
                        note = note[:-1] + str(int(note[-1]) - 1)
                    hit("copper", k, note, 8, 0.77 - j * 0.064)
                continue
            drive = (
                hook
                or (opening and bar >= 7)
                or (closing and bar < 4)
                or (section == "motor" and bar > 1)
            )
            if shuffle:
                # The motor coasts: eleven-step kick, a finger tapping on the
                # case every fifth sixteenth and a tiny pinched double-stroke.
                for s in range(16):
                    u = bar * 16 + s
                    # In the second exchange the answer falls a step earlier;
                    # pinch an extra kick out of every second revolution.
                    if u % TEETH in (0, 5 if reprise else 6):
                        hit("tread", s * S, "A1", 17, 0.85 if u % TEETH == 0 else 0.68)
                    if reprise and u % (2 * TEETH) == 8:
                        hit("tread", s * S, "E2", 10, 0.59)
                    if u % 5 == 0:
                        hit("palm", s * S + 1, "rs", 6, 0.69)
                    if u % TEETH in (3, 8, 9):
                        hit("tin", s * S, "B3", 5, 0.61 if u % TEETH != 9 else 0.43)
            if drive:
                for q in range(4):
                    if section == "coin3" and bar == 10 and q >= 2:
                        continue
                    if fill and q == 3:
                        continue
                    hit("tread", q * BEAT, "A1", 17, (0.96, 0.83, 0.91, 0.87)[q])
                    if q % 2:
                        hit("palm", q * BEAT + 1, "cp", 12, 0.85)
                    hit(
                        "tin",
                        q * BEAT + 2 * S + swing,
                        "F#3" if q == 2 else "E3",
                        7,
                        0.55 if q % 2 else 0.71,
                    )
                if not opening and not closing:
                    for j in (1, 5, 7, 9, 13, 15):
                        if (j + bar + row) % 4:
                            hit(
                                "brush",
                                j * S + swing,
                                "C4",
                                4,
                                0.38 + 0.08 * ((j + row) % 3),
                            )
            if not ((opening and bar < 5) or (soft and bar < 8) or (closing and bar > 8)):
                if soft or (closing and bar >= 4):
                    hit("round", 0, root, BAR - 31, 0.52)
                elif shuffle:
                    for j in (0, 6, 13):
                        hit("spring", j * S, reply if j == 6 else root, 2 * S, 0.69)
                    hit("round", S, root, 5 * S, 0.72)
                else:
                    hit("round", 2 * S + swing, root, 5 * S, 0.86)
                    hit("round", 10 * S + swing, root, 3 * S, 0.72)
                    hit("spring", (8 if bar % 2 else 7) * S, reply, S * 2, 0.77)
                    if bar in (2, 5, 8):
                        hit("spring", 14 * S, root, S, 0.59)
            shelter = soft or opening or closing or section in ("coin2", "coin4")
            if shelter and bar < 10 and (not opening or bar >= 2):
                hit(
                    "awning",
                    0,
                    ",".join(chord.split(",")[1:]),
                    BAR - 21,
                    0.62 if soft else 0.48,
                )
            if hook or section == "motor":
                steps = (2, 10) if bar % 2 else (2, 7, 14)
                for j, k in enumerate(steps):
                    hit(
                        "stamp",
                        k * S + swing,
                        chord,
                        7 if j else 17,
                        0.63 if j else 0.74,
                    )
            if section in ("coin2", "coin4", "coin3") or (soft and bar >= 4):
                for j, (k, n, dur) in enumerate(TUNE[bar]):
                    if section == "coin3" and j > 0:
                        continue
                    hit("canary", k * S, n, dur * S - 2, 0.71 if not soft else 0.57)
                    if section == "coin4" and j == 0:
                        hit(
                            "tape",
                            k * S + 6,
                            n[:-1] + str(int(n[-1]) - 1),
                            dur * S - 2,
                            0.64,
                        )
            # 16 turns of 11 steps make 11 bars. Cross the bar rather than
            # resetting. At each reunion there is one new way of spending it.
            for s in range(16):
                turn, phase = divmod(bar * 16 + s, TEETH)
                if phase not in (0, 3, 6, 8):
                    continue
                j = (0, 3, 6, 8).index(phase)
                if (opening and bar < 3) or (closing and bar > 4) or (soft and (bar < 6 or j > 0)):
                    continue
                if shuffle and j in (1, 3):
                    continue
                if (opening or section in ("motor", "coin3")) and j == 2:
                    continue
                if phase == 0:
                    hit("token", s * S, "D3" if turn % 2 else "A2", 10, 0.80)
                line = LIFT if turn % 4 == 3 and not closing else CATCH
                note = line[j]
                if shuffle:
                    note = splash if not j else line[3 - j]
                if reprise and turn % 2 and j in (1, 2):
                    note = note[:-1] + str(int(note[-1]) - 1)
                hit(
                    "copper" if j % 2 == 0 else "nickel",
                    s * S,
                    note,
                    16 if not j else 7,
                    (0.77, 0.48, 0.56, 0.44)[j],
                )
            if (fill and drive) or (shuffle and bar % 2):
                # One beat sampled as a grid of notes. On the return the
                # gaps open rather than close, while the little gong rings on.
                offsets = (0, 15, 27, 36, 42) if not reprise else (0, 6, 15, 27, 42)
                for j, off in enumerate(offsets):
                    hit(
                        "skip",
                        stop - BEAT + off,
                        splash,
                        4,
                        0.39 + 0.09 * j if not reprise else 0.77 - 0.08 * j,
                    )
                hit("rim", stop - BEAT, splash, 18, 0.58)
            if (section in ("coin2", "coin4") and bar < 10) or (soft and bar in (3, 4)):
                # The canary gets an answer underneath, an octave up on the return.
                off, note, gate = CHANGE[bar]
                if section == "coin4":
                    note = note[:-1] + str(int(note[-1]) + 1)
                hit("counter", off * S, note, gate * S, 0.64)
            if soft and bar in (4, 7, 10):
                hit("rim", 0, splash, 27, 0.52)
            if closing and bar >= 4:
                # Pass the handle to track 5: a G, held open, then Bb and C.
                n = ("E4", "Eb4", "D4", "G4", "Bb4", "C5", "G4")[bar - 4]
                hit("tape", 0, n, BEAT * 2, 0.66)
                if bar in (6, 8, 10):
                    hit("rim", BEAT, n, 18, 0.57)
    # Halfway into the fog, make the clock visible. Don't let the usual
    # pitches or the bottom two octaves explain the four notes for us.
    for name in ("round", "spring", "copper", "nickel", "token", "rim", "canary"):
        lanes[name][:] = [e for e in lanes[name] if not (SPIN <= e[0] < SPIN + 2 * LAP)]
    train(lanes["edge"])
    # When the clock comes back as a bass, drop the real bass and take
    # the floor out from under it. Keep the rim counting five overhead.
    for name in ("round", "spring", "copper", "token", "skip", "rim", "tin"):
        lanes[name][:] = [e for e in lanes[name] if not RETURN <= e[0] < RETURN + 2 * LAP]
    # Let the slowing spin conduct the kit. Every few strikes a different
    # spring catches. At walking speed, answer all four with real kicks.
    for name in ("tread", "palm"):
        lanes[name][:] = [e for e in lanes[name] if not RETURN + LAP <= e[0] < RETURN + 2 * LAP]
    unwind = sorted(e[0] for e in lanes["edge"] if RETURN + LAP <= e[0] <= RETURN + 2 * LAP)
    for j, at in enumerate(reversed(unwind)):
        if j in (1, 2, 3):  # The refund downbeat takes j=0.
            lanes["tread"].append((at, "A1", 16, 0.94 - 0.063 * j))
        elif j in (4, 6, 9, 13, 18, 24, 31, 39, 48, 58, 69, 81, 94, 108, 123, 139):
            lanes["tin"].append((at, "B3", 3, 0.74 - j * 0.0016))
    pickups = sorted(at / BEAT for at, _, _, _ in lanes["tin"] if RETURN + LAP <= at < REFUND)
    # A piano answers the second spin at each of its clipped ends.
    for slot, note in ((7, "G3"), (19, "A3"), (29, "D4"), (39, "B3")):
        lanes["tape"].append((SPIN + 2 * LAP + slot * S, note, BEAT, 0.63))
    # Lift the pad midway through the fog. Let the speeding rim stand alone.
    lanes["awning"][:] = [e for e in lanes["awning"] if not SPIN <= e[0] < SPIN + 2 * LAP]
    lanes.update(wheel())
    # Let the brushes wait for the surge of the wheel.
    song = DRIVE + 2 * LAP
    lanes["brush"][:] = [
        e for e in lanes["brush"] if not (SPIN <= e[0] < DRIVE or song <= e[0] < song + LAP)
    ]
    # Brush a sixth of a beat before each new Ebb note, in the space
    # between the release and the next pin. Count out three plus four.
    for k in range(7):
        lanes["brush"].append(
            (song + (k + 1) * 3 * BEAT // 2 - BEAT // 6, "C4", 4, 0.84 if k in (0, 3) else 0.64)
        )
    for name in ("round", "spring", "stamp", "copper", "nickel", "token"):
        lanes[name][:] = [e for e in lanes[name] if not DRIVE <= e[0] < DRIVE + 2 * LAP]
    for name in ("round", "spring"):
        lanes[name][:] = [e for e in lanes[name] if not REFUND <= e[0] < REFUND + 2 * LAP]
    for name in ("stamp", "copper", "nickel", "token"):
        lanes[name][:] = [e for e in lanes[name] if not DRIVE + 2 * LAP <= e[0] < DRIVE + 3 * LAP]
    phrase = sorted(e for e in lanes["canary"] if 288 * BEAT <= e[0] < 324 * BEAT)
    chops = weather(lanes)
    tracks = []

    def track(name, patch, gain, pan=0, send=None, fx=()):
        tr = {
            "name": name,
            "patch": patch,
            "score": score(lanes.pop(name)),
            "gain": f"{gain}dB",
            "pan": pan,
        }
        if send is not None:
            tr["sends"] = {"alley": f"{send}dB"}
        if fx:
            tr["fx"] = list(fx)
        tracks.append(tr)

    def synth(about, layers, amp, **kw):
        return {"about": about, "synth": {"layers": layers, "amp": amp, **kw}}

    tread = synth(
        "Rubber kick with a pitch kink and a short papery click.",
        [
            "sine",
            "triangle ratio=2 level=-13dB",
            {"type": "noise", "color": "pink", "level": "-31dB"},
        ],
        "1ms 159ms 0.09 56ms",
        env={"kink": "0.2ms 31ms 0 15ms"},
        pitch={"value": 0, "mod": [{"src": "env.kink", "amount": 26}]},
        drive=0.24,
    )
    bass = synth(
        "Round bass under the syncopated spring.",
        ["sine", "sine ratio=2 level=-9dB", "sine ratio=3 level=-16dB"],
        "5ms 93ms 0.74 42ms",
    )
    copper = synth(
        "Half-damped coin with a falling contact pitch.",
        ["sine", "sine ratio=2.42 level=-9dB", "sine ratio=3.96 level=-16dB"],
        "1ms 75ms 0.21 60ms",
        env={"tip": "1ms 22ms 0 10ms"},
        pitch={"value": 0, "mod": [{"src": "env.tip", "amount": 2.1}]},
    )
    track("tread", tread, -5)
    track(
        "round",
        bass,
        -7,
        fx=[
            {
                "type": "pump",
                "on": "tread",
                "depth": "-5dB",
                "attack": "2ms",
                "release": "110ms",
            }
        ],
    )
    track("spring", "cz-bass", -5, 0.06, fx=["hp cutoff=79", "lp cutoff=1750"])
    track(
        "palm",
        "909",
        5,
        0.12,
        -13,
        ["filter kind=peak cutoff=1640Hz q=1.75 gain=-6.6dB", "lp cutoff=6900"],
    )
    track("tin", "nias-druri", -10, -0.18, fx=["hp cutoff=4350", "lp cutoff=11600"])
    # In the two changes the tin is almost a continuous whistle. Let it
    # retreat behind the rim, then open again for the quarters.
    tin = tracks[-1]
    dim = [(0, 0)]
    for scene in ("change", "change2"):
        start = ROWS.index(scene) * ROW
        dim.extend([(start - BEAT, 0), (start, 1), (start + ROW - BEAT, 1), (start + ROW, 0)])
    tin["auto"] = {"shade": arc(dim)}
    tin["fx"].append({"type": "gain", "gain": ride("shade", "0dB", -4.8)})
    track("brush", "yami-iranmeylek", -9, 0.31, fx=["hp cutoff=3400", "lp cutoff=10300"])
    track("token", "yami-vakong", -4, 0.13, -16, ["hp cutoff=160", "lp cutoff=3500"])
    track("stamp", "house-chord", -4, -0.09, fx=["hp cutoff=226", "lp cutoff=4300"])
    track("awning", "juno-pad", -12, 0.12, -15, ["hp cutoff=220", "lp cutoff=2400"])
    track("copper", copper, -13, -0.33, -11)
    track("nickel", "yami-sira", -9, 0.38, -13, ["lp cutoff=5600"])
    track("skip", "chip-metal", -11, 0.24, -15, ["hp cutoff=710", "lp cutoff=6300"])
    track("rim", "nias-faritia", -8, -0.27, -8, ["lp cutoff=6950"])
    track(
        "canary",
        singer(),
        -3,
        -0.05,
        fx=[
            "hp cutoff=119",
            "lp cutoff=9400",
            "compressor threshold=-24dB ratio=2.1 attack=12ms release=82ms",
        ],
    )
    tracks[-1]["sends"] = {"booth": "-8dB", "landing": "-10dB", "slotback": "0dB"}
    track("tape", "tape-piano", -6, 0.16, -13)
    contact = synth(
        "A metal contact. Two milliseconds of a fixed-phase strike.",
        [
            "sine phase=0",
            "sine phase=0 ratio=2.42 level=-8dB",
            "sine phase=0 ratio=3.96 level=-13dB",
        ],
        "0.11ms 1.82ms 0 0.45ms",
    )
    rolling = [at for at, *_ in lanes["edge"] if SPIN <= at < SPIN + LAP][:16]
    track(
        "edge",
        contact,
        -4,
        0,
        None,
        ["hp cutoff=92", "filter kind=peak cutoff=1260Hz q=1 gain=-3dB", "lp cutoff=4300"],
    )
    edge = tracks[-1]
    edge["auto"] = {
        "spin": arc(
            [
                (0, 0),
                (SPIN, 0),
                (SPIN + LAP, 1),
                (SPIN + 3 * LAP, 1),
                (RETURN, 1),
                (RETURN + LAP, 1),
                (RETURN + 2 * LAP, 0),
                (END, 0),
            ]
        )
    }
    # Follow the first slow contacts across the tray, narrowing their arc.
    path = [(t, (-1) ** i * (1 - i / 16)) for i, t in enumerate(rolling)]
    path.extend([(SPIN + LAP, 0), (RETURN + LAP, 0)])
    path.extend((RETURN + 2 * LAP - (t - SPIN), -v) for t, v in reversed(path[:16]))
    edge["auto"]["angle"] = arc([(0, 0), (SPIN - BEAT, 0), *path, (RETURN + 2 * LAP + BEAT, 0)])
    edge["pan"] = ride("angle", 0, 0.78)
    edge["sends"] = {"tray": ride("spin", "-8dB", -5)}
    edge["fx"].append({"type": "gain", "gain": ride("spin", "7dB", -4)})
    edge["auto"]["push"] = arc(
        [
            (0, 0),
            (SPIN + 2 * LAP - BEAT // 8, 0),
            (SPIN + 2 * LAP, 1),
            (SPIN + 3 * LAP, 1),
            (SPIN + 3 * LAP + BEAT, 0),
            (END, 0),
        ]
    )
    # Let the rim lose weight across each clipped note, before the key answers.
    repeat = SPIN + 2 * LAP
    tip = [(0, 0), (repeat, 0)]
    for n in STRIDE:
        tip.extend(
            [(repeat + 3, 0.34), (repeat + n * BEAT * 0.33, 1), (repeat + n * BEAT * 0.75, 1)]
        )
        repeat += n * BEAT
        tip.append((repeat, 0))
    edge["fx"].append({"type": "gain", "gain": ride("push", "0dB", 6)})
    # Put the accent on the small buzzes, not on top of the refund kick.
    edge["auto"]["land"] = arc(
        [
            (0, 0),
            (417 * BEAT, 0),
            (418 * BEAT, 1),
            (427 * BEAT, 1),
            (428 * BEAT, 0),
        ]
    )
    edge["fx"].append({"type": "gain", "gain": ride("land", "0dB", -2.5)})
    edge["out"] = "brim"
    brim = {"auto": {"tip": arc(tip)}, "gain": ride("tip", "0dB", -4.5)}
    coil = synth(
        "One fixed-phase tooth of the low spring.",
        ["sine phase=0", "sine phase=0 ratio=1.47 level=-8dB"],
        "0.13ms 3.7ms 0 0.4ms",
    )
    # Power falls as coincident strikes separate. Restore sqrt(m)
    # at each change. The dry sum keeps the mth harmonic and its multiples;
    # spread alternate teeth so a lower line escapes to the sides.
    split = arc(
        [
            (0, 0),
            (DRIVE, 0),
            *[
                (DRIVE + int((t + dt) * BEAT), round(math.log(m, 6), 6))
                for t, old, new in (
                    (3, 1, 2),
                    (6, 2, 3),
                    (8, 3, 6),
                    (14, 6, 3),
                    (16, 3, 2),
                    (19, 2, 1),
                )
                for dt, m in ((0, old), (0.25, new))
            ],
            (END, 0),
        ]
    )
    fan = arc(
        [
            (0, 0),
            (DRIVE, 0),
            (DRIVE + 8 * BEAT, 1),
            (DRIVE + 14 * BEAT, 1),
            (DRIVE + 2 * LAP, 0),
            (DRIVE + 2 * LAP + 3 * BEAT, 0.94),
            (DRIVE + 2 * LAP + 6 * BEAT, 0),
            (DRIVE + 2 * LAP + 9 * BEAT, -0.94),
            (DRIVE + 3 * LAP, 0),
            (REFUND, 0),
            (REFUND + LAP, 0.51),
            (REFUND + 2 * LAP, 0),
            (END, 0),
        ]
    )
    for i, name in enumerate(WHEEL):
        track(
            name,
            coil,
            -2,
            fx=[
                "hp cutoff=35",
                "filter kind=peak cutoff=112Hz q=.7 gain=3.5dB",
                "lp cutoff=1600",
                {"type": "gain", "gain": ride("split", "0dB", round(10 * math.log10(6), 5))},
            ],
        )
        tooth = tracks[-1]
        tooth["auto"] = {"split": split, "fan": fan}
        tooth["pan"] = ride("fan", 0, 0.96 if i % 2 else -0.96)
    reply = synth(
        "A fluted answer under the canary.",
        [
            {"name": "glass", "ratio": 2.01, "audible": False},
            {
                "pm": [
                    {
                        "from": "glass",
                        "depth": {"value": 0.14, "mod": [{"src": "env.warm", "amount": 1.1}]},
                    }
                ]
            },
            "sine ratio=0.5 level=-8dB",
            "triangle cents=6 level=-11dB",
        ],
        "14ms 230ms 0.55 185ms",
        env={"warm": "14ms 225ms 0.18 110ms"},
    )
    track("counter", reply, -10, -0.28, -14, ["hp cutoff=165", "lp cutoff=2700"])
    reply = tracks[-1]
    reply["auto"] = {
        "lift": arc(
            [(0, 0), (2 * ROW, 0), (3 * ROW, 1), (SPIN, 0), (7 * ROW, 0), (8 * ROW, 1), (END, 0)]
        )
    }
    reply["sends"]["tray"] = ride("lift", "-19dB", 10)
    reply["pan"] = ride("lift", -0.45, 0.88)
    by_name = {tr["name"]: tr for tr in tracks}
    # Clear the click band as the six pins separate.
    for name in ("tin", "brush", "palm"):
        lane = by_name[name]
        release = DRIVE + (2 if name == "brush" else 3) * LAP
        lane.setdefault("auto", {})["felt"] = arc(
            [
                (0, 0),
                (DRIVE - BEAT, 0),
                (DRIVE, 1),
                (release - BEAT, 1),
                (release, 0),
                (END, 0),
            ]
        )
        lane["fx"].append(
            {"type": "gain", "gain": ride("felt", "0dB", -2 if name == "palm" else -5)}
        )
    by_name["awning"]["fx"] += ["filter kind=peak cutoff=385Hz q=1.2 gain=-1.7dB"]
    by_name["palm"]["fx"] += ["transient attack=1.4 sustain=-2.5"]
    by_name["palm"]["auto"]["shade"] = arc(dim)
    by_name["palm"]["fx"].append({"type": "gain", "gain": ride("shade", "0dB", -2.6)})
    for name in ("stamp", "awning"):
        by_name[name]["fx"].append("duck by=counter depth=-5dB release=143ms")
    by_name["tape"]["fx"] = ["hp cutoff=96", "transient attack=2.2 sustain=-2.5"]
    pause(by_name)
    returns = throat(edge)
    returns.update(shop(chops))
    bellows(by_name["tape"], returns)
    payout(pickups, by_name["tin"], returns)
    shutters(phrase, tracks, returns)
    assert not lanes
    return {
        "meta": {
            "title": "Coin-Op Weather",
            "artist": "chirpers",
            "album": "The Rain Index",
            "track": 4,
            "year": 2026,
        },
        "about": "Paid for sunshine, got the rain. The coin sings the title back.",
        "tempo": BPM,
        "ceiling": "-1.2dB",
        "tail": "4s",
        "event_stable": True,
        "buses": {
            **returns,
            "brim": brim,
            "alley": {
                "fx": [
                    "hp cutoff=370",
                    "reverb kind=plate decay=1.65s mix=1 predelay=13ms",
                ]
            },
            "tray": {
                "fx": [
                    "hp cutoff=460",
                    "delay time=5/16 feedback=0.34 mix=1 ping_pong=true tone=2500",
                    "tape warmth=0.55 mix=0.46",
                    "hp cutoff=225",
                    "reverb kind=chamber decay=2.33s mix=0.57",
                    "duck by=canary depth=-7dB attack=6ms release=140ms",
                ]
            },
        },
        "tracks": tracks,
        "master": {
            "fx": [
                "hp cutoff=27",
                "filter kind=peak cutoff=520Hz q=1 gain=-3.4dB",
                "filter kind=peak cutoff=1650Hz q=1.18 gain=-2.3dB",
                "width width=1.22 mono_below=155",
                "transient attack=1.7 sustain=-0.7",
                "gain gain=9.1dB",
                "limiter ceiling=-1.4dB release=98ms",
            ]
        },
    }


if __name__ == "__main__":
    out = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).resolve().parents[3] / "songs/chirpers16-t4.yaml"
    )
    out.write_text(json.dumps(build(), indent=2) + "\n")
