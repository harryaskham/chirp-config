"""Gravity Knife. Rated for Violence, side two. One push with the thumb."""

import json
import math
import sys
from collections import defaultdict
from pathlib import Path

BPM = 104
BAR = 16
FORM = [
    ("latch", 4),
    ("drag", 12),
    ("ratchet", 8),
    ("sky", 12),
    ("flick", 4),
    ("shear", 8),
    ("fall", 8),
    ("wire", 8),
    ("wings", 12),
    ("catch", 8),
]
START = {}
END = 0
for section, bars in FORM:
    START[section] = END
    END += bars * BAR

THUMB = (0, 2, 5, 6, 10)
BLADE = (40, 41, 46, 47, 35)
WINDOW = (1.49, 1.03, 0.73, 1.58, 4.81)
# Two voices have separate releases and a contrary leap before the unison.
TUNE = (
    ((0, 71, 67), (6, 69, 66), (10, 67, 64), (13, 66, 62)),
    ((0, 64, 60), (10, 59, 55), (14, 62, 57)),
    ((0, 64, 59), (3, 67, 64), (6, 71, 67), (12, 74, 71)),
    ((0, 72, 69), (6, 71, 67), (10, 66, 69), (14, 67, 67)),
)


def key(n):
    return ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "G#", "A", "Bb", "B"][n % 12] + str(
        n // 12 - 1
    )


def mod(src, x, amt):
    return {"value": x, "mod": [{"src": src, "amount": amt}]}


def lane(points):
    return {"points": [[f"{i / 4:.9f}b", v] for i, v in points]}


def score(notes):
    words = []
    t = 0
    for at, p, length, vel in sorted(notes):
        start = round(at / 4, 9)
        stop = round((at + length) / 4, 9)
        if not t <= start < stop <= END / 4:
            raise ValueError((p, t, start, stop))
        if start != t:
            words.append(f"R/{start - t:.9f}b")
        name, mark, expression = p.partition("^")
        words.append(f"{name}/{stop - start:.9f}b@{vel:.4f}{mark}{expression}")
        t = stop
    if t < END / 4:
        words.append(f"R/{END / 4 - t:.9f}b")
    return " ".join(words)


def pickup(right):
    p, pu, coil, stiff = (0.194, 0.117, 0.46, 0.33) if right else (0.084, 0.074, 0.35, 0.38)
    return {
        "extends": (
            f"m8 layers.0.pick={p} layers.0.pickup={pu} "
            f"layers.0.stiff={stiff} layers.0.coil={coil} layers.0.pick_hard=.84"
        ),
        "synth": {
            "pitch": {
                "value": 0,
                "mod": [
                    {"src": "env.bite", "amount": 0.15},
                    {"src": "rand", "amount": 0.05},
                    {"src": "lfo.vib", "amount": 0.2},
                    {"src": "expr.lift", "amount": 1},
                ],
            }
        },
        "gain": "0dB",
        "fx": [],
        "play": {"humanize": {"time": "0ms", "vel": 0}, "gate": 1, "strum": "3ms"},
    }


def cab(right):
    impulse = "kitten-slayer" if right else "cookie-monster"
    return [
        "hp cutoff=56",
        {
            "type": "pedal",
            "kind": "rat" if right else "screamer",
            "drive": 0.18,
            "level": "1dB",
            "tone": 0.62,
            "mix": 0.32 if right else 0.7,
        },
        {
            "type": "amp",
            "model": "5150" if right else "nolly",
            "gain": 0.62 if right else 0.65,
            "tight": 76 if right else 85,
            "boost": "4dB",
            "bass": 0.53,
            "mid": 0.52,
            "treble": 0.62,
            "presence": 0.61,
            "resonance": 0.58,
            "sag": 0.29,
            "bloom": 0.39,
            "ts": 0.28,
            "triode": True,
            "blocking": 0.17,
            "speaker": 111 if right else 96,
            "nfb": 0.44,
            "damping": 0.57,
        },
        {
            "type": "ir",
            "file": "jester/darth-genocider",
            "blend_file": "jester/" + impulse,
            "blend": 0.31 if right else 0.45,
            "length": "105ms",
            "breakup": 0.4,
            "room": 0.12,
        },
        "width width=0",
        "hp cutoff=74",
        "filter kind=peak cutoff=415 q=.95 gain=-4.9dB",
        "filter kind=peak cutoff=2850 q=1.2 gain=-2.7dB",
        "filter kind=highshelf cutoff=4320 gain=-3.8dB",
        "filter kind=peak cutoff=170 q=1 gain=3dB",
        "lp cutoff=8000",
        "gate threshold=-49dB attack=.23ms hold=19ms release=41ms",
    ]


def blade():
    return {
        "play": {"gate": 1},
        "synth": {
            "layers": [
                {
                    "type": "friction",
                    "friction": {
                        "kind": "nailviolin",
                        "bow": mod("expr.press", 0.19, 0.79),
                        "bend": mod("expr.tilt", 0, 1),
                        "formant": mod("expr.point", 0.07, 0.92),
                        "rosin": 0.6,
                        "body": 0.87,
                        "decay": 0.42,
                    },
                },
                {"wave": "tri", "level": mod("expr.bare", "-8dB", -120), "semi": -12},
                {
                    "wave": "saw",
                    "level": {
                        "value": "-22dB",
                        "mod": [
                            {"src": "expr.press", "amount": 11},
                            {"src": "expr.bare", "amount": -120},
                        ],
                    },
                    "semi": 12.065,
                    "unison": 2,
                    "spread": 0.27,
                    "detune": 0.13,
                },
            ],
            "pitch": mod("expr.drop", 0, 1),
            "amp": "a=1.4ms d=117ms s=.81 r=49ms",
        },
    }


def build():
    notes = defaultdict(list)
    pressure = []

    def play(k, t, p, d, v):
        notes[k].append((t, p, d, v))

    def bow(t, p, d, mode="slice", v=0.86, *, bare=False):
        glide = mode == "fall"
        slow = mode == "draw"
        tilt = "-.1>.1>.2>.06>0" if glide else "-1.6>0>.05>-.19>0" if slow else "-.48>0>.04>0"
        swing = "0>0>0>0>0>-.1>-3>-8>-12" if glide else "0>.08>0>0>-.1"
        force = ".2>.48>.96>.53>.82>.11" if slow else ".97>.84>.45>.73>.19"
        expr = f"^tilt={tilt}^drop={swing}^press={force}^point=.14>.84>.61>.93>.31"
        if bare:
            expr += "^bare"
        play("knife", t, key(p) + expr, d, v)
        shape = (0.12, 0.53, 0.95, 0.36) if slow else (0.86, 0.57, 0.24, 0.08)
        pressure.extend((t + x * d, y) for x, y in zip((0, 0.22, 0.62, 0.95), shape, strict=True))

    def release(t, p):
        # Drag the bare nail up from Bb. Let the oscillators in when the pick lands.
        path = "^bare=1>1>.85>.42>.06>0>0>0>0"
        path += "^drop=-1>-.98>-.82>-.17>0>.03>0>0>-.12"
        path += "^press=.12>.29>.81>.92>.46>.76>.28^point=.18>.32>.66>.92>.35"
        path += "^tilt=-.23>.11>0>.17>0"
        play("knife", t, key(p) + path, 5.61, 0.98)
        pressure.extend(
            [(t, 0.18), (t + 1.6, 0.52), (t + 2.7, 1), (t + 3.3, 0.86), (t + 5.45, 0.12)]
        )

    def pair(t, p, d, palm, stroke="down"):
        for h, k in enumerate(("edge", "tang")):
            if label == "wings" and j in (0, 1, 3):
                # One wrist counts the latch. The other breaks off for
                # two low replies from the coil before the long B.
                if h == int(j == 1) or t - b in (6, 8):
                    continue
                if t == b + 10:
                    play(k, t + 0.038, "B1,F#2^pm=.08^thump=.88", 4.83, 0.95)
                    continue
                if t == b + 13:
                    continue
            # Right wrist drags behind the downbeat, catches up on the short upstroke.
            lag = (0.034 + 0.017 * math.cos(t * 2.1)) if h else 0.008 * (1 + math.sin(0.57 * t))
            mute = min(0.999, max(0.01, palm + 0.058 * math.sin(0.51 * t + h)))
            pitch = key(p)
            if stroke == "open":
                pitch += "," + key(p + 7)
            exp = f"^pm={mute:.3f}^up={int(stroke in ('up', 'ghost'))}"
            if stroke == "ghost":
                exp += "^dead"
            if stroke == "ring":
                exp += "^ph"
            vel = {"open": 0.96, "down": 0.88, "up": 0.78, "ghost": 0.6, "ring": 0.9}[stroke]
            span = d * (0.94 if h else 1)
            if label == "shear" and j in (2, 3):
                # A palm punches the chug while the other hand leaves the
                # fifth ringing across an extra step of the double pedal.
                if t - b in (0, 5, 10, 14):
                    if h == (j + int(t - b in (5, 14))) % 2:
                        pitch = key(p) + "," + key(p + 7)
                        exp = "^pm=.16^thump=.68"
                        span, vel = (1.53 if t == b + 14 else 0.86), 0.95
                    else:
                        exp = "^pm=.84^thump=.96"
                        span, vel = 0.51, 0.97
                if t - b in (1, 7, 11):
                    exp = "^pm=.95^dead^up"
                    span = 0.39
            if label == "ratchet":
                # Follow the three-step tooth, not the bar. One hand keeps
                # the fret while the other catches the pick on the way back.
                lap, step = divmod(t - START["ratchet"], 4 * BAR)
                tooth = step // 3
                if tooth % 4 in (0, 2):
                    if h == (tooth // 2 + lap) % 2:
                        exp = "^pm=.047"
                        span = 2.48 if tooth % 4 == 0 else 1.87
                        vel = 0.97
                    else:
                        pitch = key(p)
                        exp = "^pm=.92^up"
                        span = 0.56
                elif tooth % 4 == 1:
                    pitch = key(35 if h == lap else p)
                    exp = "^pm=.82^up" if h == lap else "^pm=.98^dead"
                    span = 0.71 if h == lap else 0.46
                    vel = 0.96 if h == lap else 0.66
            if label == "wings" and j in (8, 9) and stroke == "up" and t - b in (1, 7, 6):
                # Hit the octave from both ends. The low hand stops short;
                # the other plucks the fifth. Swap sides for the next pair.
                low = h == ((j + int(t > b + 1)) % 2)
                if low:
                    pitch = key(p - 12)
                    exp = "^pm=.41^up^thump=.88"
                    span, vel = (0.81 if t == b + 1 else 0.55), 0.97
                else:
                    pitch = key(p + 7)
                    exp = "^pm=.18^up^move^lift=.42>.05>0>-.08"
                    span, vel = (1.08 if t == b + 1 else 0.69), 0.96
            if label == "wings" and j == 9:
                # Pull the left C up to the fifth,
                # then let the right hand take that G on up to the octave.
                # Punch the low string with the free hand, away from the slide.
                if (h and t == b + 10) or (not h and t == b + 13):
                    exp = "^pm=.68^thump=.87" if h else "^pm=.24^thump=.68"
                    vel = 0.98
                if not h and t == b + 10:
                    # Delay the scrape until the low palm has already struck.
                    lag += 0.58
                    exp = "^pm=.09^up^move^lift=-.22>0>.18>1.83>4.68>7.04"
                    span, vel = 1.86, 0.97
                if h and t == b + 13:
                    pitch = key(p + 7)
                    exp = "^pm=.08^move^lift=.08>0>.41>2.93>5.09"
                    span, vel = 2.18, 0.96
            play(k, t + lag, pitch + exp, span, vel + 0.03 * math.sin(0.47 * t + h))
        if stroke not in ("ghost", "ring"):
            # A weighted slider follows the steel down the guide. Its second
            # contact is the blade arriving at the bottom, not another pick.
            lock = stroke == "open"
            hit = p if p < 42 else p - 12
            slope = "12>5>1>.11>0>-.13>-.5" if lock and p == 35 else "2.45>.34>.06>0>-.23"
            force = ".51>.88>.43>.79>.66>.31>.09" if lock else ".96>.63>.33>.26>.12"
            slide = label == "wings" and j == 9 and t == b + 10
            if slide:
                slope = "-.31>0>.41>1.63>4.82>7.03"
                force = ".28>.14>.53>.79>.91>.09"
            play(
                "runner",
                t + (0.643 if slide else 0.035),
                key(hit) + f"^plunge={slope}^sparks={force}",
                1.69 if slide else d * 0.94,
                0.99 if lock else 0.74,
            )
            if lock or d > 1.36:
                # The room holds the low pedal against the long guitar B.
                rail = hit
                if label == "wings" and j in (0, 1, 3) and t - b == 13:
                    rail = (40, 36, 31, 38)[j]
                for side, wall in enumerate(("jaw", "back")):
                    bend = ".49>.03>-.11>.02>-.41" if side else "-.52>.08>.02>-.14>-.31"
                    play(
                        wall,
                        t + 0.052 + 0.023 * side,
                        key(rail) + f"^load={force}^drift={bend}",
                        d * 0.98,
                        0.96 if lock else 0.76,
                    )
            play(
                "ballast",
                t + 0.025,
                key(p) + f"^pm={palm * 0.47:.3f}",
                d + 0.036,
                0.96 if stroke == "open" else 0.81,
            )

    def floor(b, j, kicks, walk=False, fill=False, cut=False):
        for x in sorted(set(kicks)):
            play("boot", b + x, "k", 0.71, 0.98 if x in (0, 10) else 0.87)
            play(
                "piston",
                b + x + 0.014,
                "G1^drive=22>5.4>1.2>0>-.7>-1.3",
                0.79,
                0.99 if x in (0, 10) else 0.81,
            )
        for x in (4, 12) if walk else (8,):
            tone = key(51 + j % 3) + "^dent=7>.8>0>-.17>-.64^ring=1>.77>.41>.27>.06"
            span = 1.22
            if label == "ratchet":
                # Trade a shallow rim for a lower round thump. Dampen the
                # wires with the palm before the tom comes down the stairs.
                if j % 4 == 3 and x == 12:
                    tone = "B2^dent=10>1>0>-.32>-2^ring=.46>.13>0>-.2"
                    span = 0.43
                elif (x == 4) == (j % 2 == 0):
                    tone = (
                        key(47 + j % 3)
                        + "^dent=9>.87>0>-.15>-.29>-1.31^ring=.84>.42>.15>.06>-.12>-.27"
                    )
                    span = 1.57
                else:
                    tone = key(52 + j % 3) + "^dent=5>1.3>0>-.86^ring=.91>.47>.08>-.24"
                    span = 0.56
            if label == "sky" and (j, x) in ((0, 12), (1, 4), (2, 4)):
                # Answer the rising line on wood, not on the wires.
                tone = "C3^dent=6>1.1>0>-.19>-.64^ring=.22>.04>-.13>-.27"
                span = 0.68
            if label == "wings" and (x == 12 or j % 4):
                # Take the hand off the wires. Hit the side of the shell,
                # then let the loose part of the rim answer the falling bow.
                if x == 12 and j % 4 == 3:
                    tone = "B2^dent=5.8>1.27>0>-.66>-2.3>-4.92^ring=.11>.74>.21>.62>.12>-.2"
                    span = 1.89
                else:
                    tone = (
                        key((45, 43, 47, 42)[j % 4] if x == 12 else 48 + j % 3)
                        + "^dent=8>1.35>0>-.25>-.41>-.63^ring=.22>.08>-.13>-.31"
                    )
                    span = 1.23 if x == 12 else 0.67
            play("pan", b + x + 0.071, tone, span, 0.98)
            play(
                "crack",
                b + x + 0.066,
                "rs" if j % 4 == 2 else "s",
                0.84 if x == 12 and fill else 1.09,
                0.99,
            )
        if not walk and j % 2 == 1:
            play("crack", b + 7.06, "g", 0.48, 0.48)
        if fill:
            for i, x in enumerate((13, 14, 15)):
                play("crack", b + x + 0.03, ("t1", "t2", "ft")[i], 0.73, 0.75 + i * 0.11)
        for x in range(0, 12 if cut else 16, 2):
            token = (
                "c"
                if x == 0 and j % 4 == 0
                else ("rb" if x % 4 == 0 else "rd")
                if walk
                else "oh"
                if x == 6
                else "h"
            )
            if label == "shear" and j == 6 and x in (4, 6):
                continue
            if label == "wings" and x not in (0, 8):
                token = "oh" if x == 12 and j % 4 == 3 else "h"
            play(
                "wheel", b + x + 0.046 * int(x % 4 == 2), token, 0.78, 0.83 if x % 4 == 0 else 0.49
            )

    def catch(t, p, d, down=False):
        # Catch E at the fret above, then turn back across the bridge.
        pitch = "1>.34>-.08>0>-.13" if not down else ".16>0>0>-.07>-1.8>-5"
        if label == "shear" and down:
            pitch = (
                "0>0>0>-.05>-5",
                "0>.13>0>-.17>-5",
                ".16>0>-.44>-3.79>-5",
                "0>-.44>-3.11>-4.9>-5.13>-5>-5",
            )[turn]
            d = (0.62, 0.74, 1.13, 1.74)[turn]
        path = f"^drop={pitch}^tilt=.33>.05>-.1>.02^press=.94>.48>.83>.37>.1^point=.1>.66>.91>.3"
        play("catcher", t, key(p) + path, d, 0.97)

    def duel(b, turn, lift=0):
        # One climbs, one drops. Bring the two starts closer by an eighth
        # each time until the notes interlock, then meet on B.
        for i, (upper, lower) in enumerate(zip((64, 65, 70, 71), (71, 70, 65, 64), strict=True)):
            a = THUMB[i]
            offset = (8, 6, 4, 2)[turn]
            # Give the low hand the start. Answer in reverse order after the break.
            gleam_late = not lift or turn in (0, 2)
            play(
                "gleam",
                b + a + (offset if gleam_late else 0),
                key(upper + lift),
                (0.92, 1.62, 0.72, 1.64)[i],
                0.91,
            )
            if lift and i == 3:
                catch(
                    b + a + (0 if gleam_late else offset) + 0.044,
                    lower + lift - (12 if turn < 2 else 0),
                    1.57,
                    turn == 3,
                )
                if turn in (0, 2):
                    for x, n in ((9.19, 53), (11.07, 52)):
                        play("halo", b + x, key(n + 12 * int(turn == 2)), 0.62, 0.91)
                continue
            play(
                "halo",
                b + a + (0 if gleam_late else offset) + 0.044,
                key(lower + lift - (12 if turn < 2 else 0)),
                (0.91, 1.53, 0.73, 1.64)[i],
                0.94,
            )
        if turn == 3:
            for i, k in enumerate(("gleam", "halo")):
                play(k, b + 13 + 0.06 * i, key(71 + lift), 2.64 - 0.09 * i, 0.95)

    def wings(b, j, wide):
        if 4 <= j < 8:
            duel(b, j % 4, 12 if wide else 0)
            if not wide and j < 7:
                catch(b + 9.11, 53 if j < 6 else 65, 0.76)
                catch(b + 11.07, 52 if j < 6 else 64, 0.66)
            return
        if wide and j in (8, 9):
            # Split the tune between the wrists. Leave the low upstroke
            # naked, then let the lower harmony sing back across the kit.
            for side, notes in enumerate(
                (
                    ((0, 71, 0.43), (6, 69, 0.45), (10, 67, 2.76), (13, 66, 2.37)),
                    ((1.84, 67, 3.47), (7.91, 66, 1.71), (13.58, 62, 1.82)),
                )
                if j == 8
                else (
                    ((1.84, 64, 8.08),),
                    ((0, 60, 0.41), (6.89, 60, 2.83)),
                )
            ):
                for a, n, length in notes:
                    strike = 1 if j == 8 and a == 0 else 0.93
                    play(("gleam", "halo")[side], b + a, key(n), length, strike)
            if j == 8:
                return
        melody = TUNE[j % 4]
        for i, (a, n, m) in enumerate(melody):
            end = melody[i + 1][0] if i + 1 < len(melody) else BAR
            if wide and ((j == 2 and i < 2) or (j == 9 and i == 0)):
                continue
            if wide and j >= 8 and j % 4 == 3:
                n, m = ((76, 72), (74, 71), (71, 67), (71, 71))[i]
            play("gleam", b + a, key(n), end - a - 0.054, 0.92 if i == 0 else 0.81)
            if wide or j >= 4:
                play("halo", b + a + 0.061, key(m), end - a - 0.18, 0.8 if i == 0 else 0.74)

    for label, bars in FORM:
        for j in range(bars):
            b = START[label] + j * BAR
            turn = j % 4
            last = j == bars - 1
            if label in ("latch", "flick", "catch"):
                # Give the first bar no grace note. At the end the final B dies before the cut.
                for i, (x, p, d) in enumerate(zip(THUMB, BLADE, WINDOW, strict=True)):
                    if i == 0 and j % 2 == 0:
                        d = 1.09
                    if label == "catch" and last and i == 4:
                        d = 1.49
                    high = label == "flick" and i in (1, 2, 3)
                    if not high:
                        pair(
                            b + x,
                            p,
                            d,
                            (0.29, 0.93, 0.84, 0.12, 0.05)[i],
                            ("open", "down", "up", "down", "open")[i],
                        )
                    if i in (1, 2, 3) or i == 0 and j % 2:
                        bow(b + x, p + 12, d, "slice" if i != 3 else "fall")
                    if i == 4 and not last:
                        bow(b + x, 59, d, "fall", 0.73)
                # Pull the loose string back through the opening. A different
                # rebound each time, a dead span between the crack and B.
                for at, pitch, length in (
                    [(0, 28, 3.56), (5, 34, 0.77), (6, 35, 1.63)]
                    if turn in (0, 3)
                    else [(0, 28, 1.34), (2, 29, 1.57), (4.45, 29, 0.44), (6, 35, 1.35)]
                ):
                    if turn != 1 or at not in (0, 6) or label == "catch" and j == 5:
                        continue
                    play(
                        "spring",
                        b + at + 0.091,
                        key(pitch) + "^travel=1.26>.03>0>-.14>-.83^bite=.31>.99>.44>.18>.62",
                        length,
                        0.94,
                    )
                if turn in (1, 3) and not last and not (label == "catch" and j == 5):
                    for at, length in (
                        [(10, 1.56), (12.17, 0.74), (13.5, 1.33)]
                        if turn == 1
                        else [(10, (4.94, 3.77, 3.12, 2.46)[turn])]
                    ):
                        play(
                            "spring",
                            b + at + 0.067,
                            "B1^travel=.42>0>0>-.11>-.4>-1.81>-5.1"
                            "^bite=.82>.32>.73>.28>.96>.87>.21",
                            length,
                            0.99,
                        )
                if turn == 2:
                    pair(b + 15, 35, 0.61, 0.96, "ghost")
                if label == "catch" and j < 4:
                    play("gleam", b, key((76, 77, 82, 83)[turn]), 8.98, 0.81)
                    play("halo", b + 10, key((71, 70, 65, 64)[turn]), 4.27, 0.91)
                floor(
                    b,
                    j,
                    [0, 5, 10] + ([2, 6] if j % 2 == 0 else []),
                    fill=last and label != "catch",
                    cut=last and label == "catch",
                )
            elif label == "drag":
                # Keep three bass notes stubbornly in place under shifting slides.
                for x, d in ((0, 1.23), (3, 0.76), (4, 1.57), (9, 0.67), (10, 2.85), (14, 0.82)):
                    if turn == 3 and x >= 9:
                        continue
                    p = 35 if x not in (4, 14) else (40, 41, 46, 47)[turn]
                    pair(
                        b + x,
                        p,
                        d,
                        0.93 if x != 10 else 0.46,
                        "ghost" if x == 3 else "up" if x in (9, 14) else "down",
                    )
                if turn == 3:
                    for i, x in enumerate((9, 11, 13, 14)):
                        bow(b + x, BLADE[i] + 24, (1.88, 1.62, 0.78, 1.72)[i])
                elif turn == 1:
                    bow(b + 5, 66, 6.6, "fall")
                else:
                    bow(b + 6, 59 + turn, 2.8)
                if 4 <= j < 8:
                    # Reverse fragments in the spaces the low B leaves.
                    for k, x, notes_ in (
                        ("halo", 1.44, (59, 58, 53, 52)),
                        ("gleam", 9.13, (71, 70, 65, 64)),
                    ):
                        play(k, b + x, key(notes_[turn]), 2.37 if x < 2 else 4.08, 0.91)
                if j >= 8:
                    # Let the low hand finish the four notes the bow keeps climbing.
                    for i, x in enumerate((1.42, 3.21, 6.08, 7.11) if turn == 3 else (1.42, 3.21)):
                        play(
                            "halo",
                            b + x,
                            key((59, 58, 53, 52)[i]),
                            (0.98, 1.59, 0.69, 1.63)[i],
                            0.92,
                        )
                    if turn != 3:
                        play("gleam", b + 11.62, key(65), 1.21, 0.89)
                        catch(b + 13.11, 64, 1.28)
                        play("halo", b + 14.83, key(52), 0.81, 0.9)
                # The spring flips out of the handle one sixteenth late.
                # Chase the cut at ten, but let the bow finish bar four.
                if turn != 3:
                    for pos, note, duration in (
                        (1, 35, 1.53),
                        (5, 35, 1.32),
                        (11, 35, 1.46),
                        (13, 34, 0.78),
                    ):
                        if j >= 4 and pos in (1, 13):
                            continue
                        play(
                            "spring",
                            b + pos + 0.064,
                            key(note) + "^travel=.32>0>-.14>-1>-3.6^bite=.15>.86>.69>.21>.11",
                            duration,
                            0.69 if pos != 11 else 0.9,
                        )
                floor(b, j, [0, 4, 10, 14] if turn != 3 else [0, 4, 9], fill=turn == 2)
            elif label == "ratchet":
                # Three-sixteenth ratchet resets in bar four. Let the drummer walk through.
                for x in range(BAR):
                    q, r = divmod(turn * BAR + x, 3)
                    if r or turn == 3 and x >= 8:
                        continue
                    p = (35, 35, 40, 41, 35, 35, 46, 47)[q % 8]
                    pair(b + x, p, 1.44, 0.87 if q % 3 else 0.21, "down" if q % 3 else "open")
                if turn == 3:
                    for x, p in zip((8, 10, 12, 14), (52, 53, 58, 59), strict=True):
                        bow(b + x, p, 1.37, v=1 if x == 14 else 0.86)
                else:
                    bow(b + 8, 52 + (0, 1, 6)[turn], 6.4, "draw")
                if j >= 4:
                    # Take the ratchet upstairs, first one wrist then the other.
                    for i, x in enumerate(range(turn, 15, 3)):
                        play(
                            "gleam" if i % 2 == 0 else "halo",
                            b + x,
                            key((71, 70, 65, 64)[(i + turn) % 4]),
                            1.62,
                            0.87,
                        )
                floor(b, j, [0, 2, 6, 8, 10, 14], walk=True, fill=turn == 3)
            elif label in ("sky", "wings"):
                wide = label == "wings"
                base = (40, 36, 31, 38)[turn]
                if wide and j in (0, 1, 3):
                    # Answer the falling top line from below. Pass the
                    # five strokes across the stereo field, then home.
                    hand = "tang" if j == 1 else "edge"
                    lengths = (1.08, 1.16, 0.53, 1.35, 4.81)
                    for i, (x, n, d) in enumerate(zip(THUMB, BLADE, lengths, strict=True)):
                        tone = key(n) + (",F#2" if i == 4 else "")
                        mute = (0.19, 0.29, 0.64, 0.31, 0.06)[i]
                        play(
                            hand,
                            b + x + 0.015,
                            tone + f"^pm={mute}^up={int(i == 2)}^thump=.81",
                            d,
                            0.96,
                        )
                for x, d in [(0, 5.72), (6, 1.38), (8, 1.33), (10, 5.28)]:
                    if wide and j in (8, 9) and x in (0, 6):
                        # After the high pair, catch and release the same string twice.
                        # Answer the E pair a step earlier against the held upper C.
                        q = x - int(j == 9 and x == 6)
                        pair(b + q, base, 0.66, 0.49)
                        pair(b + q + 1, base, 0.54 if x else 1.14, 0.87, "up")
                        continue
                    if wide and 4 <= j < 8 and x in (6, 8):
                        # Let the two high parts carry beats 2 and 3.
                        continue
                    if wide and j == 2 and x in (0, 6):
                        # Leave the first two high strokes on their own.
                        continue
                    if turn == 3 and x == 10 and last:
                        continue
                    if x == 10 and j == 7:
                        pair(b + x, 35, 0.48, 0.98, "ghost")
                        pair(b + 14, 35, 1.63, 0.12, "open")
                        continue
                    if wide and j in (0, 1, 3) and x == 10:
                        base = 35
                    if x == 0:
                        d = 2.91
                    if x == 10 and not (wide and 4 <= j < 8):
                        pair(b + x, base, 0.92, 0.75)
                        pair(b + 13, base, 2.58, 0.11, "open")
                    else:
                        pair(b + x, base, d, 0.1 if d > 2 else 0.91, "open" if d > 2 else "down")
                if j < 8 or wide:
                    wings(b, j, wide)
                if j < 4 or j >= 8:
                    # Keep the heartbeat from the bare bow. Let it change
                    # feet as the descending answer changes direction.
                    for beat, span in [(0, 3.41), (6, 1.43), (8, 1.37), (10, 1.64), (13, 2.32)]:
                        if (last and beat >= 10) or (wide and j == 2 and beat < 8):
                            continue
                        if wide and j in (8, 9) and beat in (0, 6):
                            # Follow the displaced C. Stop before the upstroke.
                            beat -= int(j == 9 and beat == 6)
                            span = 0.54
                        root = (
                            (40, 36, 31, 38)[turn]
                            # Keep the D pedal under the last long B. The coil
                            # rests through the duel and returns on the low E.
                            if wide and j in (0, 1, 3) and (beat < 10 or j == 3)
                            else base
                        )
                        note = root - 12 if root >= 36 else root
                        if wide and j in (0, 1, 3) and beat == 0:
                            # Hold the low F through the backbeat after the pick stops.
                            span = 1.29
                            play(
                                "spring",
                                b + 2.03,
                                "F1^travel=7>2>.1>0>-.33^bite=.95>.72>.35>.06>0>0>.09",
                                2.73,
                                0.94,
                            )
                        if wide and j in (0, 1, 3) and beat in (6, 8):
                            note = ((35, 34), (31, 35), (0, 0), (33, 34))[j][int(beat == 8)]
                            span = 0.94 if beat == 6 else 1.06
                        play(
                            "spring",
                            b + beat + 0.085,
                            key(note) + "^travel=1.86>.1>0>-.21>-1.83^bite=.18>.97>.82>.14>.52>.11",
                            span,
                            0.96 if beat in (0, 13) else 0.79,
                        )
                if not wide and j >= 8:
                    for i, (x, n, _) in enumerate(TUNE[turn]):
                        end = TUNE[turn][i + 1][0] if i + 1 < len(TUNE[turn]) else BAR
                        bow(b + x, n, end - x - 0.14, "draw")
                elif turn == 3 and j != 7:
                    bow(b + 10, 71, 4.8, "fall")
                pattern = [0, 6, 8, 10, 14] if not last else [0, 6, 8]
                if wide and 4 <= j < 8:
                    pattern = [0, 10, 14]
                    for x, p in zip((6, 8), (52, 53), strict=True):
                        bow(b + x, p, 1.34)
                if not last and not (wide and 4 <= j < 8):
                    pattern[-1] = 13
                if wide and j in (8, 9):
                    q = 6 - int(j == 9)
                    pattern = [0, 1, q, q + 1, 8, 10, 13]
                if wide and j == 2:
                    pattern = [8, 10, 13]
                    bow(b, 64, 1.87, "slice", 0.98)
                    bow(b + 3, 67, 1.41, "slice", 0.92)
                    catch(b + 2.07, 59, 0.74)
                if j == 7:
                    release(b + 10, 83 if wide else 71)
                    pattern = [0, 14] if wide else [0, 6, 8, 14]
                floor(b, j, pattern, walk=True, fill=turn == 3 and j != 7)
            elif label == "shear":
                for i, x in enumerate((0, 1, 2, 5, 6, 7, 10, 11, 14)):
                    p = (40, 40, 41, 46, 47, 47, 35, 35, 35)[i]
                    if j == 6 and x in (5, 6, 7):
                        # Swing the blade back through the space between the
                        # last kick and the rim. One low answer to the bend.
                        if x == 6:
                            pair(b + 6.56, 35, 0.73, 0.12, "open")
                        continue
                    if j >= 4 and x >= 10:
                        if j == 6 or x == 11 or (j == 7 and x == 14):
                            continue
                        pair(
                            b + x, 35, 1.17 if x == 10 else 0.58, 0.67 if x == 10 else 0.99, "down"
                        )
                    else:
                        pair(b + x, p, 0.71, 0.98, "ghost" if i in (1, 5, 7) else "down")
                # The third fall trips the latch. Play the brassy reply
                # a bar early. Drop the high cry through the two low jabs.
                if j == 2:
                    catch(b + 12.15, 65, 1.13)
                    play("gleam", b + 12.18, key(53), 1.17, 0.99)
                    play("halo", b + 13.87, key(64), 1.48, 0.98)
                if j == 3:
                    play("gleam", b + 2.04, key(65), 1.26, 0.95)
                    play("halo", b + 5.08, key(70), 0.91, 0.91)
                    catch(b + 6.11, 71, 0.87)
                    play("halo", b + 11.16, key(58), 0.81, 0.97)
                    play("gleam", b + 12.19, key(53), 0.70, 0.99)
                if j < 6:
                    bow(
                        b + (8.58 if j == 3 else 8),
                        (71, 72, 77, 78)[turn],
                        (4.77, 2.43, 3.88, 2.81)[j] if j < 4 else 3.37 - 0.36 * turn,
                        "fall",
                        bare=j >= 4,
                    )
                elif j == 7:
                    bow(
                        b + 8.23,
                        (71, 72, 77, 54)[turn],
                        (0.69, 0.77, 0.74, 1.91)[turn],
                        "slice",
                        0.78,
                        bare=True,
                    )
                if j >= 4:
                    for k, x, p in (
                        ("halo", 0, 64),
                        ("gleam", 2, 65),
                        ("halo", 5, 70),
                        ("gleam", 6, 71),
                    ):
                        if j == 6 and x >= 5:
                            if x == 5:
                                # Take over the bright guitar with the bow. Bend
                                # Bb down a fifth, cut the hair before the foot.
                                play(
                                    "catcher",
                                    b + 4.18,
                                    "Bb3^drop=.06>0>-.54>-3.74>-7.1"
                                    "^tilt=.16>0>-.12^press=.85>.99>.43>.02"
                                    "^point=.76>.21>.87>.15",
                                    0.79,
                                    0.94,
                                )
                            continue
                        play(k, b + x, key(p), 1.54, 0.92)
                if j == 6:
                    # Catch the falling Bb against the brass stop above the kick.
                    play("pan", b + 5, "Eb3^dent=8>1>0>-.14^ring=.76>.17>-.25", 0.32, 0.91)
                    # Two piston strokes in the wake of the bow. The first
                    # springs up to pitch, the second hangs back and drops.
                    play("piston", b + 9.77, "B1^drive=-3.2>-.71>.18>0>-.26", 0.72, 0.83)
                    play(
                        "piston", b + 11.89, "Bb1^drive=9.1>2.33>.21>0>-.58>-2.13>-5.1", 0.68, 0.96
                    )
                    # Spring teeth move against the bow. F sharp curls down
                    # to B, then the short low Bb kicks up to F.
                    play(
                        "spring",
                        b + 9.94,
                        "B2^travel=7>3.3>.41>0>-.06^bite=.84>.67>.32>.16",
                        0.57,
                        0.85,
                    )
                    play(
                        "spring",
                        b + 11.84,
                        "Bb2^travel=.02>0>2.7>6.81>7^bite=.57>.94>.81>.13",
                        0.39,
                        0.88,
                    )
                if j >= 4:
                    # Fold the hook back into the gap after the nail.
                    catch(b + 9.23, 71, 0.82)
                    catch(b + 11.21, 70, 0.66)
                    play("halo", b + 13, key(53), 0.74, 0.89)
                    catch(b + 14.19, 52, 1.54, True)
                if j == 7:
                    # The last nail falls through the octave to the bottom stop.
                    play(
                        "spring",
                        b + 13.71,
                        "B1^travel=17>12>10>6>1>.1>0^bite=.08>.3>.86>1>.49>.73>.19",
                        1.57,
                        0.85,
                    )
                floor(
                    b,
                    j,
                    [0, 2, 5, 6]
                    if j == 6
                    else [0, 2, 5, 6, 10]
                    if j == 7
                    else [0, 2, 5, 6, 10, 11, 12, 14]
                    if j == 1
                    else [0, 2, 5, 6, 9.12, 10, 13, 14, 15]
                    if j == 2
                    else [0, 2, 3, 4, 5, 6, 9.12, 10, 14]
                    if j == 3
                    else [0, 2, 5, 6, 10, 14],
                    fill=j == 3,
                )
            elif label == "fall":
                # Reverse the contour in four slabs, then answer from under the chord.
                p = (47, 46, 41, 40)[turn]
                # The nick in the guide cuts each pull off sooner. The
                # spring chatters in the gap until both wrists catch up.
                span = (7.34, 5.19, 2.57, 4.16, 5.28, 7.34, 1.81, 7.34)[j]
                pair(b, p, span, 0.08, "open")
                kicks = [0]
                if j in (2, 3, 6):
                    for x in [3.5, 5] if j == 2 else [5.5] if j == 3 else [2.5, 4, 5.5]:
                        pair(b + x, 35, 0.86, 0.93, "up" if x == 4 else "down")
                        kicks.append(x)
                if not last:
                    pair(b + 10, 35, (2.88, 1.19, 0.86, 2.75, 1.32, 0.81, 1.26)[j], 0.59)
                    kicks.append(10)
                if j in (1, 2, 3, 4, 5, 6):
                    for i, x in enumerate((11.71, 13.21, 14.71)):
                        if j in (3, 5) and i == 2:
                            continue
                        n = (35, 34, 35)[i] if j % 2 else (35, 40, 41)[i]
                        play(
                            "spring",
                            b + x,
                            key(n) + "^travel=2.31>.48>0>-.16>-.32^bite=.11>.87>.56>.3>.18",
                            (0.78, 0.66, 0.51)[i],
                            (0.76, 0.62, 0.72)[i],
                        )
                    if j in (2, 6):
                        kicks.append(13.21)
                bow(b + 1, p + 12, min(7.9, span - 0.38), "fall" if j in (0, 3, 7) else "draw")
                if j < 4:
                    bow(b + 11, 47, 3.5, "draw")
                if 4 <= j < 7:
                    # Two octave answers for the last three falling fifths.
                    play("gleam", b + 9.03, key(p + 24), 1.81, 0.96)
                    play("halo", b + 11.39, key(p + 12), 3.19, 0.96)
                floor(b, j, kicks, cut=True)
            elif label == "wire":
                # The bow spells the original shape over four slow bars, then contracts.
                if last:
                    # One turn of the real riff at speed, high up, before the leads take flight.
                    for x, p, d in zip(THUMB, BLADE, WINDOW, strict=True):
                        bow(b + x, p + 24, min(d, 1.77), "fall" if x == 10 else "slice")
                elif j < 4:
                    bow(b, BLADE[turn] + 24, 14.85, "draw", 0.64 + turn * 0.07, bare=j < 3)
                else:
                    for x, p, d in zip(
                        (0, 6, 10),
                        (71, 70, (65, 64, 59, 47)[turn]),
                        (5.69, 3.25, 4.53),
                        strict=True,
                    ):
                        bow(b + x, p, d, "draw" if x != 10 else "fall")
                if j >= 4:
                    for x in range(0, 8 if last else 16, 2 if j < 6 else 1):
                        play(
                            "crack",
                            b + x,
                            "ft" if x % 4 == 0 else "g",
                            0.66,
                            0.47 + 0.076 * turn + 0.011 * x,
                        )
                elif j != 2:
                    play("wheel", b + 8, "rb", 2, 0.48)

    # Close the knife on the last five. The right wrist holds a D
    # while the left wrist stabs B and the bow dives an octave.
    # Give the three descending toms the place of the high unison.
    catch_at = START["wings"] + 58
    for k, span in {
        "edge": 0.73,
        "tang": 2.49,
        "runner": 2.36,
        "ballast": 2.47,
    }.items():
        phrase = []
        for t, word, d, vel in notes[k]:
            if catch_at <= t < catch_at + 6:
                if t >= catch_at + 1:
                    continue
                if k in ("runner", "ballast", "tang"):
                    word = "D2" + word[word.index("^") :]
                if k == "edge":
                    word = "B1,F#2^pm=.42^thump=.93"
                d = span
                assert d > 0
            phrase.append((t, word, d, vel))
        notes[k] = phrase

    tracks = []

    def part(k, patch, gain, pan=0, **extra):
        tracks.append(
            {
                "name": k,
                "patch": patch,
                "score": score(notes.pop(k)),
                "gain": f"{gain}dB",
                "pan": pan,
                **extra,
            }
        )

    # Throw the five across the two wrists in the first duel. The high
    # answer leans into F against the bow. A stopped E cuts it short.
    cross = START["sky"] + 4 * BAR
    for turn in range(4):
        b = cross + turn * BAR
        left, right = ("tang", "edge") if turn % 2 else ("edge", "tang")
        for k in (left, right):
            notes[k] = [
                n for n in notes[k] if not b + 3.8 <= n[0] < b + (9.95 if turn == 3 else 12.8)
            ]
        for i, (x, p) in enumerate(zip((5, 6, 8), (46, 47, 35), strict=True)):
            if turn == 3 and i == 2:
                continue
            play(
                left if i != 1 else right,
                b + x + 0.021,
                key(p) + "^pm=.78^thump=.91^up=" + str(int(i == 0)),
                (0.4, 1.12, 0.47)[i],
                0.975,
            )
        if turn < 3:
            p = 53 if turn != 2 else 65
            play(
                right,
                b + 9.11,
                key(p) + "^pm=.04^lift=-1>0>.23>1.63>.09>0",
                0.58 if turn == 0 else 1.44,
                0.99,
            )
            play(left, b + 11.07, key(p - 1) + "^pm=.84^up^thump=.92", 0.51, 0.985)
    for i, k in enumerate(("edge", "tang")):
        part(k, pickup(i), -20.4, 0.87 if i else -0.87, fx=cab(i), out="steel")
    part(
        "ballast",
        "m8-bass",
        -3.7,
        fx=[
            "hp cutoff=33",
            "filter kind=peak cutoff=82 q=1.05 gain=1.8dB",
            "lp cutoff=2250",
            {"type": "pump", "on": "boot.k", "depth": "-4dB", "attack": "1ms", "release": "88ms"},
        ],
    )
    part(
        "knife",
        blade(),
        -13.5,
        auto={"push": lane(sorted(pressure))},
        fx=[
            {
                "type": "wavefold",
                "kind": "buchla",
                "folds": mod("auto.push", 0.11, 0.73),
                "symmetry": mod("auto.push", -0.65, 1.29),
                "tone": 0.67,
                "res": 0.35,
                "spread": 0.74,
                "mix": 0.74,
            },
            "hp cutoff=120",
            "filter kind=peak cutoff=2900 q=1.1 gain=-3.2dB",
            "filter kind=peak cutoff=868 q=.84 gain=3dB",
            "lp cutoff=6550",
        ],
        sends={"chute": "-10dB"},
    )
    for i, k in enumerate(("gleam", "halo")):
        part(
            k,
            "m8-lead-guitar",
            -5.8 - i,
            0.35 if i else -0.32,
            fx=["hp cutoff=200", "lp cutoff=6100"],
        )
    part(
        "boot",
        "prog-kit",
        3.25,
        fx=["transient attack=3 sustain=-1", "filter kind=peak cutoff=300 q=.9 gain=-4dB"],
    )
    part(
        "crack",
        "rock-kit",
        3,
        fx=["hp cutoff=101", "transient attack=3 sustain=1"],
        sends={"chute": "-12dB"},
    )
    part(
        "wheel",
        "rock-kit",
        -3.5,
        fx=["hp cutoff=580", "filter kind=highshelf cutoff=6200 gain=-2dB"],
    )
    spare = blade()
    spare["synth"]["layers"][0]["friction"].update(rosin=0.39, body=0.58, decay=0.23)
    spare["synth"]["layers"][1]["semi"] = 0
    spare["synth"]["amp"] = "a=.6ms d=61ms s=.57 r=27ms"
    part(
        "catcher",
        spare,
        -10.5,
        0.15,
        fx=["hp cutoff=156", "tape drive=.53 warmth=.54", "lp cutoff=5070"],
        sends={"chute": "-15dB"},
    )
    # The handle shakes against the teeth. Hold B while the jaws move in threes.
    rattle = [(0, 0)]
    for repeat in range(2):
        first = START["ratchet"] + repeat * 4 * BAR
        play(
            "handle",
            first + 0.11,
            "B1^strain=.09>.24>.54>.28>.88>.66>1^give=-.47>0>0>0>0>0>-.21",
            46.73,
            0.93,
        )
        for tooth in range(16):
            # Answer in the hole after each pick. On the repeat, lean into the pick.
            t = first + 3 * tooth + (0.21 if repeat else 1.06)
            power = (1, 0.38, 0.63, 0.91, 0.32, 0.77, 0.33, 0.54)[tooth % 8]
            rattle.extend([(t - 0.2, 0), (t, power), (t + 0.36, power * 0.94), (t + 1.19, 0)])
    grip = {
        "play": {"gate": 1},
        "synth": {
            "layers": [
                {"name": "pin", "wave": "sine", "level": "-6dB"},
                {"wave": "saw", "sync": "pin", "semi": mod("expr.strain", 3, 27), "level": "-5dB"},
                {
                    "wave": "pulse",
                    "ratio": 2.003,
                    "width": mod("expr.strain", 0.46, -0.36),
                    "level": "-10dB",
                },
            ],
            "filters": [{"kind": "lp", "cutoff": mod("expr.strain", 420, 2.25), "q": 1.25}],
            "amp": "a=19ms d=165ms s=.89 r=13ms",
            "pitch": mod("expr.give", 0, 1),
        },
    }
    part(
        "handle",
        grip,
        -8.7,
        auto={"rattle": lane(rattle)},
        fx=[
            "hp cutoff=47",
            "filter kind=peak cutoff=245 q=.9 gain=-4.5dB",
            {"type": "gain", "gain": mod("auto.rattle", "-8dB", 10.8)},
            {"type": "pump", "on": "boot.k", "depth": "-3.4dB", "attack": "1ms", "release": "63ms"},
        ],
    )
    # Pull the high pair off their amps. Answer the bow with two nicks
    # and a hard stop. Swap wrists when the ratchet goes upstairs.
    for repeat in range(2):
        t = START["ratchet"] + (3 + 4 * repeat) * BAR
        for i, x in enumerate((9.16, 11.16, 13.16)):
            right = bool((repeat + i) % 2)
            play(
                "heel" if right else "tip",
                t + x,
                ("E4" if i == 1 else "E5")
                + f"^pm={0.23 if i == 2 else 0.58 if i == 1 else 0.48}^up={int(right)}",
                (0.68, 0.59, 0.48)[i],
                (0.94, 0.97, 1)[i],
            )
    flick = [(0, 0)]
    # Close the pick before the next bow, leaving the scrape on the front.
    brake = [(0, 0)]
    for j in (3, 7):
        t = START["ratchet"] + j * BAR
        for x in (9, 11, 13):
            brake.extend(
                [(t + x + 0.456, 0), (t + x + 0.58, 1), (t + x + 1.37, 1), (t + x + 1.77, 0)]
            )
        flick.extend(
            [
                (t + 10.6, 0),
                (t + 11, -0.56 if j == 7 else -0.21),
                (t + 11.98, -0.56 if j == 7 else -0.21),
                (t + 12.28, 0),
                (t + 13.09, 1),
                (t + 13.65, 1),
                (t + 13.91, 0),
            ]
        )
    # The second answer gets a high B that slips down a fret. Start
    # opposite the counting hand and catch the string before the fifth.
    for j in (0, 1, 3):
        t = START["wings"] + j * BAR + 8
        play(
            "tip" if j == 1 else "heel",
            t + (0.202, 0.16, 0, 0.196)[j],
            "B4^up^pm=.21^lift=.05>0>-.06>-.76>-1.12>-.98>-1.04",
            1.11,
            0.97,
        )
        brake.extend([(t + 0.93, 0), (t + 1.21, 1), (t + 1.52, 1), (t + 1.86, 0)])
        height = 0.74 if j == 3 else 0.66
        flick.extend(
            [(t, 0), (t + 0.11, height), (t + 0.57, height), (t + 0.98, 0.18), (t + 1.23, 0)]
        )
    for right, k in enumerate(("tip", "heel")):
        part(
            k,
            pickup(bool(right)),
            -5.9 if right else -6.1,
            0.56 if right else -0.54,
            auto={"flick": lane(flick), "brake": lane(brake)},
            fx=[
                "hp cutoff=508",
                "filter kind=peak cutoff=1840 q=.84 gain=3dB",
                "lp cutoff=5300",
                {"type": "gain", "gain": mod("auto.brake", "0dB", -36)},
                {"type": "gain", "gain": mod("auto.flick", "0dB", 8.6)},
            ],
        )
    spring = {
        "play": {"gate": 1},
        "synth": {
            "layers": [
                {"wave": "sine", "name": "coil"},
                {
                    "wave": "sine",
                    "ratio": 3.005,
                    "pm": [{"from": "coil", "depth": mod("expr.bite", 1.7, 4.35)}],
                    "level": "-6dB",
                },
                {
                    "wave": "pulse",
                    "ratio": 2.002,
                    "width": mod("expr.bite", 0.21, 0.28),
                    "level": "-7dB",
                },
            ],
            "pitch": mod("expr.travel", 0, 1),
            "filters": [{"kind": "lp", "cutoff": mod("expr.bite", 196, 3.61), "q": 1.09}],
            "amp": "a=8ms d=119ms s=.88 r=39ms",
        },
    }
    part(
        "spring",
        spring,
        -5.8,
        fx=[
            "hp cutoff=33",
            "tape drive=.93 warmth=.67",
            "filter kind=peak cutoff=250 q=.8 gain=3dB",
            {"type": "pump", "on": "boot.k", "depth": "-6dB", "attack": "1ms", "release": "89ms"},
        ],
    )
    # The runner knocks against its rails. Pressure controls both the
    # number of teeth through the filter and the grind of the octave.
    runner = {
        "play": {"gate": 1},
        "synth": {
            "layers": [
                {"name": "spine", "wave": "sine", "level": "-2dB"},
                {
                    "wave": "sine",
                    "ratio": 2.01,
                    "level": "-6dB",
                    "pm": [{"from": "spine", "depth": mod("expr.sparks", 0.4, 5.8)}],
                },
                {
                    "wave": "saw",
                    "sync": "spine",
                    "semi": mod("expr.sparks", 5, 23),
                    "level": "-7dB",
                },
            ],
            "filters": [{"kind": "lp", "cutoff": mod("expr.sparks", 240, 3.4), "q": 0.86}],
            "amp": "a=2ms d=77ms s=.81 r=19ms",
            "pitch": mod("expr.plunge", 0, 1),
        },
    }
    part(
        "runner",
        runner,
        -7.6,
        fx=[
            "hp cutoff=38",
            "tape drive=.76 warmth=.64",
            "filter kind=peak cutoff=190 q=1.2 gain=-4dB",
            {"type": "pump", "on": "boot.k", "depth": "-4.5dB", "attack": "1ms", "release": "91ms"},
        ],
    )
    for side, wall in enumerate(("jaw", "back")):
        grind = {
            "play": {"gate": 1},
            "synth": {
                "layers": [
                    {"wave": "saw", "name": "rail", "unison": 3, "detune": 0.21, "spread": 0.51},
                    {
                        "wave": "pulse",
                        "width": mod("expr.load", 0.09, 0.33),
                        "ratio": 1.503 if side else 1.496,
                        "level": "-4dB",
                    },
                    {"type": "noise", "color": "pink", "level": mod("expr.load", "-24dB", 19)},
                ],
                "amp": "a=4ms d=78ms s=.69 r=77ms",
                "pitch": mod("expr.drift", 0, 1),
                "filters": [{"kind": "lp", "cutoff": mod("expr.load", 780, 2.9), "q": 1.13}],
            },
        }
        part(
            wall,
            grind,
            -12.4,
            0.94 if side else -0.94,
            fx=[
                "hp cutoff=84",
                "tape drive=.85 warmth=.29",
                "filter kind=peak cutoff=470 q=.9 gain=3dB",
                "lp cutoff=5900",
            ],
            sends={"shaft": "-9dB"},
        )
    piston = {
        "play": {"gate": 1},
        "synth": {
            "layers": [{"wave": "sine"}, {"wave": "triangle", "ratio": 2.04, "level": "-11dB"}],
            "amp": "a=.25ms d=88ms s=.07 r=45ms",
            "pitch": mod("expr.drive", 0, 1),
        },
    }
    part("piston", piston, -3.1, fx=["tape drive=.55", "lp cutoff=353"])
    pan = {
        "play": {"gate": 1},
        "synth": {
            "layers": [
                {"wave": "sine", "level": "-6dB"},
                {"wave": "triangle", "ratio": 1.69, "level": "-12dB"},
                {"type": "noise", "color": "white", "level": mod("expr.ring", "-9dB", 18)},
            ],
            "amp": "a=.33ms d=95ms s=.16 r=92ms",
            "pitch": mod("expr.dent", 0, 1),
            "filters": [{"kind": "lp", "cutoff": mod("expr.ring", 1550, 2.64), "q": 0.77}],
        },
    }
    part(
        "pan",
        pan,
        -4.2,
        fx=["hp cutoff=124", "tape drive=.58", "filter kind=peak cutoff=194 q=.86 gain=3dB"],
        sends={"shaft": "0dB"},
    )
    for track in tracks:
        name = track["name"]
        # The room goes quiet on the answer, then the ride comes back
        # under the high pair. Leave the last four bow notes unmasked.
        shift = {
            "edge": (3.4, 4.2),
            "tang": (3.4, 4.2),
            "crack": (-0.8, -2.8),
            "wheel": (-2.6, -9.3),
            "pan": (1.9, 2.7),
            "knife": (0.4, 1.6),
        }.get(name)
        if shift:
            points = [(0, 0)]
            for turn in range(8):
                start = START["ratchet"] + turn * BAR
                a, c = shift if turn % 2 == 0 else shift[::-1]
                if turn % 4 == 3:
                    c = {"wheel": -11, "crack": 0, "pan": 0}.get(name, 0)
                points.extend(
                    [
                        (start - 0.07, 0),
                        (start + 0.01, a / 12),
                        (start + 7.61, a / 12),
                        (start + 8, c / 12),
                        (start + 15.7, c / 12),
                    ]
                )
            points.append((START["sky"] - 0.07, 0))
            if name == "wheel":
                # Keep the crash and the first reply. Take the bell out
                # for one low pair, then let it speak between the chords.
                sky = START["sky"]
                points.extend(
                    (sky + x, v)
                    for x, v in [
                        (9, 0),
                        (10, -0.48),
                        (11.74, -1.7),
                        (21.64, -1.7),
                        (22, 0),
                        (34.19, 0),
                        (35, -0.94),
                        (37.74, -0.94),
                        (38, 0),
                    ]
                )
            track.setdefault("auto", {})["wrist"] = lane(points)
            track["fx"].append({"type": "gain", "gain": mod("auto.wrist", "0dB", 12)})
        if name in ("edge", "tang", "jaw", "back", "runner"):
            clamp = [(0, 0)]
            for section in ("latch", "flick", "catch"):
                for j in range(dict(FORM)[section]):
                    pos = START[section] + j * BAR
                    stop = pos + (14.84, 11.62, 13.43, 12.38)[j % 4]
                    if section == "catch" and j == 5:
                        stop = pos + 14.12
                    clamp.extend(
                        [(stop - 0.32, 0), (stop, 0.96), (pos + 15.17, 0.96), (pos + 15.83, 0)]
                    )
            track.setdefault("auto", {})["clamp"] = lane(clamp)
            track["fx"].append({"type": "gain", "gain": mod("auto.clamp", "0dB", -14.8)})
        # Let the two fretted notes through the sides of the octave.
        if name in ("knife", "edge", "tang", "jaw", "back", "runner", "spring"):
            pluck = [(0, 0)]
            for section in ("latch", "flick", "catch"):
                for j in range(dict(FORM)[section]):
                    pos = START[section] + j * BAR
                    for offset, width in [(2, 1.13), (5, 2.2)]:
                        a = pos + offset
                        pluck.extend(
                            [(a - 0.47, 0), (a - 0.11, 1), (a + width - 0.16, 1), (a + width, 0)]
                        )
            amount = {"knife": 5.6, "edge": 3.3, "tang": 3.3}.get(name, -3.1)
            track.setdefault("auto", {})["pluck"] = lane(pluck)
            track["fx"].append({"type": "gain", "gain": mod("auto.pluck", "0dB", amount)})
        amount = {
            "gleam": 5.2,
            "halo": 4.8,
            "knife": 5.7,
            "runner": -2.4,
            "spring": -4.6,
            "jaw": -3.2,
            "back": -3.2,
            "edge": -1.7,
            "tang": -1.7,
        }.get(name)
        if amount is not None:
            sing = [(0, 0)]
            for section in ("sky", "wings"):
                a = START[section]
                sing.extend(
                    [
                        (a - 0.03, 0),
                        (a, 0.59),
                        (a + 2 * BAR - 0.27, 0.59),
                        (a + 2 * BAR, 1),
                        (a + 7 * BAR + 9, 1),
                        (a + 7 * BAR + 10, 0.27),
                        (a + 8 * BAR, 0.85),
                        (a + 12 * BAR - 0.21, 0.85),
                        (a + 12 * BAR, 0),
                    ]
                )
            track.setdefault("auto", {})["sing"] = lane(sing)
            track["fx"].append({"type": "gain", "gain": mod("auto.sing", "0dB", amount)})
        # The short F comes into a real opening. The first high double
        # is picked against the metal in the right channel, not its tail.
        if name in ("edge", "tang", "runner", "jaw", "back", "wheel", "knife", "ballast", "spring"):
            gap = [(0, 0)]
            for section in ("latch", "flick", "catch"):
                for j in range(dict(FORM)[section]):
                    pos = START[section] + j * BAR + 2
                    gap.extend(
                        [
                            (pos - 0.79, 0),
                            (pos - 0.46, 1),
                            (pos - 0.09, 1),
                            (pos - 0.01, 0),
                            (pos + 0.09, -0.38),
                            (pos + 0.65, 0),
                        ]
                    )
            track.setdefault("auto", {})["gap"] = lane(gap)
            track["fx"].append({"type": "gain", "gain": mod("auto.gap", "0dB", -11.4)})
        # Bring back the four bow teeth over the piston. Pull the
        # reverberating high pair down before the next stroke.
        if name in (
            "tip",
            "heel",
            "knife",
            "gleam",
            "halo",
            "wheel",
            "runner",
            "jaw",
            "back",
            "edge",
            "tang",
        ):
            cutback = [(0, 0)]
            for j in (3, 7):
                for at in (8, 10, 12, 14):
                    pos = START["ratchet"] + j * BAR + at
                    cutback.extend(
                        [
                            (pos - 0.59, 0),
                            (pos - 0.36, 1),
                            (pos - 0.052, 1),
                            (pos + 0.006, 0),
                            (pos + 0.064, -1 if at == 14 and name == "knife" else -0.45),
                            (pos + 0.48, 0),
                        ]
                    )
            track.setdefault("auto", {})["tooth"] = lane(cutback)
            track["fx"].append({"type": "gain", "gain": mod("auto.tooth", "0dB", -9.8)})
        if name == "crack":
            # Pull the first tom off the last bow note. The floor tom
            # lands at full pressure one step later.
            lift = [(0, 0)]
            for j in (3, 7):
                pos = START["ratchet"] + j * BAR + 14
                lift.extend([(pos - 0.56, 0), (pos - 0.31, 1), (pos - 0.07, 1), (pos + 0.04, 0)])
            track.setdefault("auto", {})["lift"] = lane(lift)
            track["fx"].append({"type": "gain", "gain": mod("auto.lift", "0dB", -9.3)})
        if name in ("crack", "pan", "wheel"):
            seat = [(0, 0)]
            for j in range(12):
                for x in (4, 12):
                    if not j % 4 and x == 4:
                        continue
                    t = START["wings"] + j * BAR + x
                    depth = {
                        "pan": 5.2 if x == 12 else 3.1,
                        "crack": -13 if x == 12 else -7.6,
                        "wheel": -4.6,
                    }[name] / 16
                    seat.extend(
                        [(t - 0.23, 0), (t - 0.04, depth), (t + 0.65, depth), (t + 1.72, 0)]
                    )
            track.setdefault("auto", {})["seat"] = lane(seat)
            track["fx"].append({"type": "gain", "gain": mod("auto.seat", "0dB", 16)})
        if name in ("edge", "tang", "ballast", "spring", "runner"):
            # After the second double, choke the low E with both palms.
            # Leave the high answer out over the gap until G comes down.
            t = START["wings"] + 136
            track.setdefault("auto", {})["palm"] = lane(
                [(0, 0), (t + 0.82, 0), (t + 1.12, 1), (t + 1.86, 1), (t + 1.98, 0)]
            )
            track["fx"].append({"type": "gain", "gain": mod("auto.palm", "0dB", -14.7)})
        if name in ("edge", "tang", "ballast", "spring", "boot"):
            # Catch the first kick tail with the hand and lean into the upstroke.
            pinch = [(0, 0)]
            for offset in (128, 134, 144, 149):
                t = START["wings"] + offset
                first, cut, second = {
                    "edge": (4.2, -5, 7.1),
                    "tang": (3.8, -6, 7.8),
                    "ballast": (0, -9, 1.1),
                    "spring": (0, -9, -4),
                    "boot": (0, -8, 2.1),
                }[name]
                if name in ("edge", "tang"):
                    # Keep the held fifth on top of the low E or C. The first
                    # upstroke is on the right, then left, left, right.
                    if offset == 128:
                        first += 3.4
                    fifth = "tang" if offset in (128, 149) else "edge"
                    if name == fifth:
                        second += 3.2
                pinch.extend(
                    [
                        (t - 0.16, 0),
                        (t, first / 12),
                        (t + 0.31, first / 12),
                        (t + 0.57, cut / 12),
                        (t + 0.9, cut / 12),
                        (t + 1, second / 12),
                        (t + 1.33, second / 12),
                        (t + 1.7, 0),
                    ]
                )
            track.setdefault("auto", {})["pinch"] = lane(pinch)
            track["fx"].append({"type": "gain", "gain": mod("auto.pinch", "0dB", 12)})
        if name in ("gleam", "halo", "wheel", "spring"):
            # Let the upper pair breathe with the foot. Keep the bend moving
            # but expose the pick at the instant the two hands split.
            gaps = [(0, 0)]
            if name in ("gleam", "halo", "wheel"):
                for offset in (128, 134, 144, 149):
                    foot = START["wings"] + offset
                    if name == "gleam" and offset == 149:
                        # Draw the held E down behind the C upstroke without
                        # re-picking it. Let the lower C ring into the catch.
                        gaps.extend(
                            (foot + k, depth)
                            for k, depth in (
                                (-0.79, 0),
                                (-0.23, 0.87),
                                (0.47, 1.36),
                                (0.84, 2.23),
                                (1.24, 2.23),
                                (1.86, 0),
                            )
                        )
                        continue
                    if name == "wheel" and offset == 128:
                        gaps.extend(
                            (foot + k, depth)
                            for k, depth in (
                                (0.21, 0),
                                (0.54, 1.72),
                                (0.87, 2.1),
                                (1.48, 2.1),
                                (1.99, 0),
                            )
                        )
                        continue
                    gaps.extend(
                        [
                            (foot + k, depth)
                            for k, depth in (
                                (0.46, 0),
                                (0.81, 0.81),
                                (1.08, 1),
                                (1.26, 0.91),
                                (1.59, 0),
                            )
                        ]
                    )
            # Bow and coil draw back for the right pick, not for the climb.
            t = START["wings"] + 9 * BAR + 10
            track.setdefault("auto", {})["breath"] = lane(
                gaps + [(t - 0.38, 0), (t - 0.08, 1), (t + 0.22, 1), (t + 0.62, 0)]
            )
            track["fx"].append({"type": "gain", "gain": mod("auto.breath", "0dB", -6.8)})
        adjust = {
            "edge": -5.3,
            "tang": -5.3,
            "knife": -4.5,
            "ballast": 1.8,
            "boot": 8.5,
            "crack": -3.6,
            "wheel": -2,
            "gleam": -1.4,
            "halo": -1.4,
        }.get(name)
        if adjust is None:
            continue
        track.setdefault("auto", {})["mass"] = lane(
            [
                (0, 1),
                (START["wire"] - 0.4, 1),
                (START["wire"], 0),
                (START["wings"] - 0.19, 0),
                (START["wings"], 1),
            ]
        )
        if name in ("edge", "tang"):
            t = START["wings"] + 9 * BAR + (10 if name == "edge" else 13)
            track.setdefault("auto", {})["pull"] = lane(
                [(0, 0), (t - 0.1, 0), (t, 0.36), (t + 1.8, 1), (t + 2.53, 0)]
            )
            track["fx"].append({"type": "gain", "gain": mod("auto.pull", "0dB", 7.8)})
            hit = START["wings"] + 9 * BAR + (13 if name == "edge" else 10)
            track["auto"]["heel"] = lane(
                [(0, 0), (hit - 0.13, 0), (hit, 1), (hit + 0.39, 1), (hit + 0.67, 0)]
            )
            track["fx"].append({"type": "gain", "gain": mod("auto.heel", "0dB", 8.4)})
            track["fx"].append(
                {
                    "type": "filter",
                    "kind": "highshelf",
                    "cutoff": 1400,
                    "gain": mod("auto.mass", "0dB", -6.2),
                }
            )
        track["fx"].append({"type": "gain", "gain": mod("auto.mass", "0dB", adjust)})
    for track in tracks:
        name = track["name"]
        # Pull the top voices back for the low question, then lean the
        # second kick into the scrape. The empty third bar stays bare.
        if name in ("piston", "gleam", "halo", "tang", "spring"):
            catchpoints = [(0, 0)]
            for x in (8, 22, 24, 56):
                t = START["wings"] + x
                if name == "piston":
                    push = 6.9 if x in (8, 56) else 3.5
                    steps = [(-0.04, 0), (0.07, push), (0.69, push), (1.15, 0)]
                elif name == "spring":
                    push = 5.6 if x in (8, 56) else 3
                    steps = [(0.04, 0), (0.28, push), (0.88, push), (1.14, 0)]
                elif name == "tang":
                    if x != 22:
                        continue
                    steps = [
                        (-1, 0),
                        (-0.96, 5.6),
                        (-0.54, 5.6),
                        (-0.29, -6),
                        (-0.04, -6),
                        (0.02, 1.6),
                        (0.34, 1.6),
                        (0.72, 0),
                    ]
                else:
                    steps = [
                        (-0.34 if x == 22 else -0.55, 0),
                        (-0.18 if x == 22 else -0.32, -6),
                        (-0.05, -6),
                        (0.14, -2.1),
                        (0.63, 0),
                    ]
                catchpoints.extend((t + dt, g) for dt, g in steps)
            assert "notchpick" not in track.get("auto", {})
            track.setdefault("auto", {})["notchpick"] = lane(catchpoints)
            track["fx"].append({"type": "gain", "gain": mod("auto.notchpick", "0dB", 1)})
        if name in ("edge", "tang", "spring", "piston"):
            # Catch the two quick strokes; the coil releases into the foot.
            points = [(0, 0)]
            for j in (0, 1, 3):
                pos = START["wings"] + j * BAR
                if name in ("edge", "tang"):
                    if (name == "tang") != (j == 1):
                        continue
                    hits = (0, 2, 5, 6, 10)
                else:
                    hits = (6, 8, 10, 13)
                    if name == "spring":
                        # Close the coil for half a step. Let the tail back
                        # in on the drum, not across the stick's approach.
                        points.extend(
                            [(pos + 3.21, 0), (pos + 3.53, -8), (pos + 4.01, -8), (pos + 4.11, 0)]
                        )
                for x in hits:
                    t = pos + x
                    if name == "spring":
                        shape = [
                            (-0.86, 0),
                            (-0.53, -8),
                            (-0.06, -8),
                            (0.03, 0),
                            (0.14, 4),
                            (0.54, 4),
                            (0.97, 0),
                        ]
                    else:
                        boost = (
                            (5 if x in (6, 10) else 3.2)
                            if name == "piston"
                            else (12 if x in (2, 6) else 8)
                        )
                        shape = [
                            (0 if x == 0 else -0.18, 0),
                            (0.01, boost),
                            (0.31, boost),
                            (0.68, 0),
                        ]
                    points.extend((t + v, z) for v, z in shape)
            assert "unfold" not in track.get("auto", {})
            track.setdefault("auto", {})["unfold"] = lane(points)
            track["fx"].append({"type": "gain", "gain": mod("auto.unfold", "0dB", 1)})
        if name in ("gleam", "halo", "catcher", "knife", "spring"):
            start = START["shear"] + 4 * BAR
            slab = START["fall"]
            stop = START["wire"]
            first = {"gleam": 1.8, "halo": 1.8, "catcher": 2.1, "knife": -3, "spring": -1.1}[name]
            second = {"gleam": 7.1, "halo": 6.5, "catcher": 0, "knife": -1, "spring": -4.4}[name]
            track.setdefault("auto", {})["nick"] = lane(
                [
                    (0, 0),
                    (start - 0.19, 0),
                    (start, first),
                    (slab - 0.13, first),
                    (slab, second),
                    (stop - 1, second),
                    (stop, 0),
                ]
            )
            track["fx"].append({"type": "gain", "gain": mod("auto.nick", "0dB", 1)})
        if name in (
            "edge",
            "tang",
            "ballast",
            "runner",
            "jaw",
            "back",
            "catcher",
            "wheel",
            "pan",
            "boot",
            "piston",
        ):
            hit = START["shear"] + 6 * BAR + 6
            # Short stop before the kick. Catch the chord before the rim.
            levels = [
                (0, 0),
                (hit - 0.46, 0),
                (hit - 0.16, 1),
                (hit + 0.39, 1),
                (hit + 0.53, 0),
                (hit + 1.04, 0),
                (hit + 1.35, 1.53),
                (hit + 2.66, 1.53),
                (hit + 3.04, 0),
            ]
            if name == "catcher":
                levels = [(0, 0), (hit - 1.36, 0), (hit - 1.08, 1), (hit + 0.43, 1), (hit + 1.2, 0)]
            if name in ("piston", "boot"):
                # Let the rebound through after catching the tail of the first kick.
                levels = [
                    (0, 0),
                    (hit - 0.49, 0),
                    (hit - 0.28, 0.71),
                    (hit - 0.11, 0.71),
                    (hit - 0.015, 0),
                    (hit + 0.38, 0),
                ]
            if name == "pan":
                levels = [
                    (0, 0),
                    (hit - 0.77, 0),
                    (hit - 0.61, 1.4),
                    (hit + 0.15, 1),
                    (hit + 0.53, 0),
                ]
            track.setdefault("auto", {})["sheath"] = lane(levels)
            track["fx"].append({"type": "gain", "gain": mod("auto.sheath", "0dB", -25)})
        if name in ("spring", "piston"):
            # Stop the bright coil with the palm before the high F.
            # Keep the first half of each pitched stroke, kill the ring.
            a = START["shear"] + 6 * BAR
            brake = [(0, 0)]
            for stop in (10.35, 12.17):
                brake.extend(
                    [
                        (a + stop, 0),
                        (a + stop + 0.18, 1),
                        (a + stop + 0.66, 1),
                        (a + stop + 0.81, 0),
                    ]
                )
            assert "brake" not in track.get("auto", {})
            track.setdefault("auto", {})["brake"] = lane(brake)
            track["fx"].append({"type": "gain", "gain": mod("auto.brake", "0dB", -33)})
    # Lift the hand for a moment before the first pick of the turn.
    t = START["wings"] + 48
    for track in tracks:
        k = track["name"]
        depth = {
            "edge": 5.4,
            "tang": 4.3,
            "boot": 2.9,
            "piston": 1.9,
            "gleam": 2.1,
            "halo": 2.1,
            "wheel": 0,
        }.get(k)
        if depth is None:
            continue
        # The held G gives way a fraction before the wrist changes.
        # No extra stroke: let the right hand cut the chord off.
        release = -13 if k in ("gleam", "halo") else -8
        shape = [
            (-0.69, 0),
            (-0.46, release),
            (-0.065, release),
            (-0.012, 0),
            (0.026, depth),
            (0.41, depth),
            (0.95, 0),
        ]
        if k == "wheel":
            shape = [(12.43, 0), (12.88, -9), (14.58, -9), (15.35, 0)]
        assert "throw" not in track.get("auto", {})
        track.setdefault("auto", {})["throw"] = lane([(0, 0)] + [(t + x, v) for x, v in shape])
        track.setdefault("fx", []).append({"type": "gain", "gain": mod("auto.throw", "0dB", 1)})
    # Shut the ringing amps and high voices before the toms.
    for track in tracks:
        k = track["name"]
        if k not in (
            "edge",
            "tang",
            "gleam",
            "halo",
            "runner",
            "ballast",
        ):
            continue
        high = k in ("edge", "gleam", "halo")
        stop = 0.67 if high else 2.36
        points = [
            (0, 0),
            (catch_at + stop, 0),
            (catch_at + stop + 0.27, 1),
            (catch_at + (5.93 if high else 5.66), 1),
            (catch_at + 5.995, 0),
        ]
        assert "foldaway" not in track.get("auto", {})
        track.setdefault("auto", {})["foldaway"] = lane(points)
        track.setdefault("fx", []).append(
            {"type": "gain", "gain": mod("auto.foldaway", "0dB", -54)}
        )
    # Three close skins under the falling bow, clear of the plate.
    for i, voice in enumerate(("t1", "t2", "ft")):
        play("drop", catch_at + 3.055 + i, voice, 0.44, (1, 0.97, 0.91)[i])
    part(
        "drop",
        "rock-kit",
        9,
        fx=[
            "hp cutoff=133",
            "transient attack=8 sustain=-5",
            "filter kind=peak cutoff=1940 q=.9 gain=4.5dB",
            {"type": "gain", "gain": mod("auto.fingers", "0dB", 1)},
        ],
        auto={
            "fingers": lane(
                [(0, 0)]
                + [
                    (catch_at + 3 + i + dt, g)
                    for i in range(3)
                    for dt, g in ((0.03, 0), (0.07, 3 - i), (0.34, 1 - i), (0.55, -15), (0.94, -15))
                ]
                + [(catch_at + 6, 0)]
            )
        },
    )
    # Catch the F below the bend. The coil plunges more than an octave,
    # then the E snaps down after it. Let the last question hang.
    for turn in range(3):
        b = cross + turn * BAR
        play("ratchet", b + 10.018, "F1^travel=14>6>1.2>.1>-1^bite=.84>1>.56>.27", 0.77, 0.97)
        play("ratchet", b + 11.09, "E1^travel=12>4>1>0>-.36^bite=.83>.94>.12>.58>.15", 0.57, 0.96)
    ratchet = json.loads(json.dumps(spring))
    ratchet["synth"]["amp"] = "a=2ms d=45ms s=.64 r=9ms"
    ratchet["synth"]["filters"][0].update(cutoff=mod("expr.bite", 395, 3.62), q=0.87)
    ratchet["synth"]["layers"][1]["ratio"] = 4.009
    ratchet["synth"]["layers"][1]["pm"][0]["depth"] = mod("expr.bite", 2.3, 9.6)
    part(
        "ratchet",
        ratchet,
        -6.2,
        fx=[
            "hp cutoff=62",
            "tape drive=.97 warmth=.17",
            "filter kind=peak cutoff=1140 q=1 gain=5dB",
            "lp cutoff=4640",
        ],
    )
    assert not notes
    for tr in tracks:
        if tr["name"] not in ("edge", "tang", "runner", "ballast", "piston"):
            continue
        gains = [(0, 0)]
        for turn in range(4):
            b = cross + turn * BAR
            if tr["name"] in ("edge", "tang") and turn < 3:
                gains.extend(
                    [
                        (b + 4.72, 0),
                        (b + 4.95, 5),
                        (b + 8.88, 5),
                        (b + 9.08, 10),
                        (b + 9.41, 10),
                        (b + 9.66, -27),
                        (b + 10.64, -27),
                        (b + 11, 10),
                        (b + 11.56, 10),
                        (b + 11.87, 0),
                    ]
                )
            else:
                start, end = (7.25, 9.95) if turn == 3 else (8.74, 12.88)
                gains.extend(
                    [(b + start, 0), (b + start + 0.21, -36), (b + end - 0.22, -36), (b + end, 0)]
                )
        assert "flicker" not in tr.get("auto", {})
        tr.setdefault("auto", {})["flicker"] = lane(gains)
        tr.setdefault("fx", []).append({"type": "gain", "gain": mod("auto.flicker", "0dB", 1)})
    # Leave room before the upper stroke, then bring the pick forward
    # where the lower wrists answer over it.
    for tr in tracks:
        if tr["name"] != "gleam":
            continue
        lead = [(0, 0)]
        for tick, amount in ((22, 8), (38, 8)):
            a = cross + tick
            lead.extend(
                [
                    (a - 0.52, 0),
                    (a - 0.38, -5),
                    (a - 0.06, -5),
                    (a, amount),
                    (a + 0.4, amount),
                    (a + 0.76, 0),
                ]
            )
        assert "flash" not in tr.get("auto", {})
        tr.setdefault("auto", {})["flash"] = lane(lead)
        tr.setdefault("fx", []).append({"type": "gain", "gain": mod("auto.flash", "0dB", 1)})
    # Stop the first chord short, leaving the ride and upper B out front.
    for tr in tracks:
        if tr["name"] in ("edge", "tang", "ballast", "runner", "piston"):
            assert "drawback" not in tr.get("auto", {})
            tr["auto"]["drawback"] = lane(
                [
                    (0, 0),
                    (cross + 13.46, 0),
                    (cross + 13.71, 1),
                    (cross + 15.82, 1),
                    (cross + 15.97, 0),
                ]
            )
            tr["fx"].append({"type": "gain", "gain": mod("auto.drawback", "0dB", -36)})
    # Tap the ride on the exposed B, then let the stick bounce away.
    wheel = next(tr for tr in tracks if tr["name"] == "wheel")
    assert "ferrule" not in wheel.get("auto", {})
    wheel.setdefault("auto", {})["ferrule"] = lane(
        [(0, 0), (cross + 13.92, 0), (cross + 14.04, 1), (cross + 14.32, 1), (cross + 14.57, 0)]
    )
    wheel.setdefault("fx", []).append({"type": "gain", "gain": mod("auto.ferrule", "0dB", 3.6)})
    landing = [(0, 0)]
    for k in ("sky", "wings"):
        t = START[k] + 7 * BAR + 13
        # Shut the scrape after the snare, then let the two Bs hit the stop.
        landing.extend(
            [
                (t - 0.61, 0),
                (t - 0.33, 1),
                (t - 0.05, 1),
                (t + 0.01, 0),
                (t + 0.59, 0),
                (t + 0.81, 0.72),
                (t + 0.97, 0.72),
                (t + 1.01, 0),
            ]
        )
    # Stretch the latch to two bars. The upper hand takes the same
    # half-step, pinches out an octave and keeps climbing past the bow.
    shear_in = START["shear"]
    for stamp, pitch_name, held in [
        (0, "E1,B1", 1.42),
        (4, "F1,C2", 1.33),
        (10, "Bb1,F2", 1.57),
        (12, "B1,F#2", 1.65),
        (20, "B1,B2", 2.42),
    ]:
        play(
            "shank",
            shear_in + stamp + (0.016 if stamp == 0 else 0.041),
            pitch_name + "^pm=.52^up=0",
            min(held, 0.58 if stamp in (4, 20) else 1.08),
            0.53 if stamp == 0 else 0.985,
        )
    for stamp, pitch_name, held in [
        (5.05, "Bb3", 0.71),
        (6.06, "B3", 1.42),
        (10.019, "Bb4", 1.39),
        (12.09, "B4", 1.56),
        (18.07, "C5", 1.52),
        (20.04, "D5", 2.31),
    ]:
        play(
            "spur",
            shear_in + stamp,
            pitch_name + "^pm=.12^lift=-.42>0>.15>.93>1.02",
            min(held, 0.52 if stamp in (5.05, 20.04) else 1.08),
            0.96,
        )
    # The palm closes the cabinet between strokes, not just the strings.
    chops = [(0, 1)]
    for stroke, held_open in [
        (0, 1.18),
        (4, 0.32),
        (5, 0.35),
        (6, 1.20),
        (10, 1.12),
        (12, 0.7),
        (18, 1.19),
        (20, 0.34),
    ]:
        point = shear_in + stroke
        chops.extend(
            [
                (point - 0.06, 1),
                (point + 0.025, 0),
                (point + held_open, 0),
                (point + held_open + 0.09, 1),
            ]
        )
    for wrist_idx, wrist_name in enumerate(("shank", "spur")):
        part(
            wrist_name,
            pickup(wrist_idx),
            -18 if not wrist_idx else -22,
            0.69 if wrist_idx else -0.68,
            auto={
                "palm": lane(chops),
                "scabbard": lane(
                    [
                        (0, 1),
                        (shear_in - 0.55, 1),
                        (shear_in, 0),
                        (shear_in + 22.38, 0),
                        (shear_in + 22.8, 1),
                    ]
                ),
            },
            fx=cab(wrist_idx)
            + [
                {"type": "gain", "gain": mod("auto.palm", "0dB", -45)},
                {"type": "gain", "gain": mod("auto.scabbard", "0dB", -120)},
            ],
        )
    assert not notes
    # Invert the fall against the slow five. On the way back a pair of
    # short stabs plays across the held B instead of landing with it.
    ledge = START["fall"]
    for arm, hand in enumerate(("hilt", "notch")):
        shut = [(0, 1)]
        for repeat in (0, 32):
            anchor = ledge + repeat
            if not arm:
                strikes = [
                    (0.024, "E1,B1", 0.26),
                    (4.011, "F1,C2", 0.33 if not repeat else 0.26),
                    (10.09, "Bb1,F2", 0.26),
                    (12.017, "B1,F#2", 0.59),
                ]
            else:
                strikes = (
                    [(21.51, "Bb2", 0.35), (24.51, "B2,F#3", 0.32), (29.51, "B1", 0.36)]
                    if repeat == 0
                    else [(21.51, "Bb2", 0.36), (24.51, "B2", 0.32), (29.51, "B2,F#3", 0.37)]
                )
            for delay, note, length in strikes:
                t = anchor + delay
                play(hand, t, note + ("^pm=.82^up=1" if arm else "^pm=.27^up=0"), length, 0.98)
                shut.extend(
                    [(t - 0.15, 1), (t - 0.01, 0), (t + length - 0.08, 0), (t + length + 0.09, 1)]
                )
        part(
            hand,
            pickup(arm),
            -15.7 if arm else -18.6,
            0.76 if arm else -0.76,
            auto={"brake": lane(shut)},
            fx=cab(arm) + [{"type": "gain", "gain": mod("auto.brake", "0dB", -120)}],
        )
    # Pull the fifth note up from the octave below and break the tone
    # into teeth against the right wrist. Reverse the bend on the return.
    comb = [(0, 1)]
    for x, p, slide in [(20, "B2", "-12>-2>0>0>0>0>0"), (52, "B3", "0>0>0>0>-1>-7>-12")]:
        t = ledge + x
        play(
            "tooth", t + 0.018, p + "^travel=" + slide + "^burr=.7>1>.13>.28>.96>.5>.17", 5.44, 0.94
        )
        comb.extend(
            [
                (t - 0.18, 1),
                (t, 0),
                (t + 0.53, 0),
                (t + 0.81, 1),
                (t + 1.51, 1),
                (t + 1.58, 0),
                (t + 3.34, 0),
                (t + 3.65, 1),
                (t + 4, 1),
                (t + 4.07, 0),
                (t + 4.91, 0),
                (t + 5.14, 1),
            ]
        )
    tooth = {
        "play": {"gate": 1},
        "synth": {
            "layers": [
                {"wave": "sine", "name": "root", "audible": False, "ratio": 2.001},
                {"wave": "tri", "pm": [{"from": "root", "depth": mod("expr.burr", 0.7, 3.83)}]},
                {"wave": "saw", "semi": -12, "level": "-6dB"},
            ],
            "pitch": mod("expr.travel", 0, 1),
            "amp": "a=1.4ms d=92ms s=.8 r=28ms",
        },
    }
    part(
        "tooth",
        tooth,
        -13.4,
        auto={"breaks": lane(comb)},
        fx=[
            "hp cutoff=212",
            "tape drive=.9 warmth=.22",
            "filter kind=peak cutoff=1630 q=.8 gain=4dB",
            "lp cutoff=5050",
            {"type": "gain", "gain": mod("auto.breaks", "0dB", -120)},
        ],
    )
    for hand_track in tracks:
        if hand_track["name"] not in ("edge", "tang"):
            continue
        gap = [(0, 0)]
        for offset in (0, 32):
            t = ledge + offset
            if offset == 0:
                gap.extend([(t + 3.24, 0), (t + 3.46, 0.13), (t + 3.91, 0.13), (t + 4, 0)])
                if hand_track["name"] == "tang":
                    gap.extend([(t + 15.75, 0), (t + 15.98, 1), (t + 31.76, 1), (t + 31.98, 0)])
                    continue
            endgap = 21.48 if offset else 25.96
            gap.extend([(t + 19.37, 0), (t + 19.8, 1), (t + endgap - 0.19, 1), (t + endgap, 0)])
        assert "paring" not in hand_track.get("auto", {})
        hand_track.setdefault("auto", {})["paring"] = lane(gap)
        hand_track.setdefault("fx", []).append(
            {"type": "gain", "gain": mod("auto.paring", "0dB", -80)}
        )
    assert not notes
    # Let the bass breathe in ahead of the three accents that fall
    # across the held notes. Keep the first kick under the wrist.
    for body in tracks:
        if body["name"] not in ("ballast", "runner", "piston"):
            continue
        wind = [(0, 0)]
        for xpos in (4, 12, 20):
            at = ledge + xpos
            wind.extend(
                [
                    (at - (0.44 if xpos == 12 else 0.80), 0),
                    (at - (0.35 if xpos == 12 else 0.64), 1),
                    (at - 0.075, 1),
                    (at - 0.012, 0),
                ]
            )
        assert "breach" not in body.get("auto", {})
        body.setdefault("auto", {})["breach"] = lane(wind)
        body.setdefault("fx", []).append({"type": "gain", "gain": mod("auto.breach", "0dB", -4.2)})
    # The ride should cut through the first low F.
    ride = ledge + 4
    assert "tipup" not in wheel.get("auto", {})
    wheel["auto"]["tipup"] = lane(
        [(0, 0), (ride - 0.13, 0), (ride - 0.01, 1), (ride + 0.42, 1), (ride + 0.65, 0)]
    )
    wheel["fx"].append({"type": "gain", "gain": mod("auto.tipup", "0dB", 3.6)})
    # The runner hands its last B to a kick. Leave it out for a bar.
    for blade_part in tracks:
        blade_name = blade_part["name"]
        if blade_name not in ("edge", "tang", "ballast", "runner"):
            continue
        if blade_name == "runner":
            release_points = [(13.45, 0), (13.85, -96), (29.45, -96), (29.85, 0)]
        elif blade_name == "ballast":
            release_points = [
                (15.35, 0),
                (15.84, -96),
                (17.35, -96),
                (17.96, 0),
                (25.18, 0),
                (25.4, -14),
                (25.95, -14),
                (26.02, 3),
                (26.49, 3),
                (26.82, 0),
            ]
        else:
            release_points = [
                (0.85, 0),
                (1.14, -8),
                (13.49, -8),
                (13.94, 0),
                (14.69, 0),
                (15.32, -8),
                (15.84, -96),
                (17.35, -96),
                (17.96, -8),
                (20.46, -8),
                (20.88, 0),
                (21.12, 0),
                (21.31, -11),
                (21.93, -11),
                (22.016, 0),
                (25.22, 0),
                (25.39, -9),
                (25.94, -9),
                (26.019, 6),
                (26.51, 6),
                (26.79, 0),
            ]
        assert "parcel" not in blade_part.get("auto", {})
        blade_part.setdefault("auto", {})["parcel"] = lane(
            [(0, 0)] + [(shear_in + dt, val) for dt, val in release_points]
        )
        blade_part.setdefault("fx", []).append(
            {"type": "gain", "gain": mod("auto.parcel", "0dB", 1)}
        )
    # Wire: bow overhead. Catch each fifth in a narrower pulse and
    # wrench it down onto the returning wrist. On F the line snaps.
    span = START["wire"]
    slip = [(0, 1)]
    for bar_no, pitch in enumerate(("B3", "C4", "F4", "F#4")):
        base = span + BAR * bar_no
        flicks = (
            [
                (4.031, pitch, 0.52, "0>.12>-.4"),
                (6.531, "B3", 0.41, "0>-.24>-1"),
                (10.79, "F3", 0.49, ".28>0>-.09"),
            ]
            if bar_no == 1
            else [
                (
                    4.031,
                    pitch,
                    3.32 if bar_no != 2 else 5.52,
                    (
                        "0>.07>0>-.26>-2>-6.6>-7.04",
                        "",
                        "0>0>-.14>-3>-7>-12>-19",
                        "0>0>.26>-1>-6.93>-7>-7",
                    )[bar_no],
                )
            ]
        )
        for off, p, hold, bend in flicks:
            x = base + off
            play("filing", x, p + "^travel=" + bend + "^burr=.08>.42>1>.19>.62", hold, 0.91)
            slip.extend([(x - 0.18, 1), (x - 0.02, 0), (x + hold - 0.15, 0), (x + hold + 0.11, 1)])
    filing = {
        "play": {"gate": 1},
        "synth": {
            "layers": [
                {"wave": "sine", "name": "rotor", "audible": False, "ratio": 3.003},
                {"wave": "sine", "pm": [{"from": "rotor", "depth": mod("expr.burr", 0.09, 2.88)}]},
                {
                    "wave": "pulse",
                    "semi": -12,
                    "width": mod("expr.burr", 0.34, -0.22),
                    "level": "-10dB",
                },
            ],
            "pitch": mod("expr.travel", 0, 1),
            "amp": "a=3ms d=123ms s=.58 r=37ms",
        },
    }
    part(
        "filing",
        filing,
        -19.3,
        0.28,
        auto={"snip": lane(slip)},
        fx=[
            "hp cutoff=118",
            "tape drive=.45 warmth=.4",
            "lp cutoff=4200",
            {"type": "gain", "gain": mod("auto.snip", "0dB", -120)},
        ],
    )
    bite = [(0, 1)]
    for i, (t, p, hold) in enumerate(
        [
            (6.79, "E1", 0.49),
            (11.5, "E1,B1", 0.36),
            (18.04, "F1", 0.59),
            (25.51, "F1,C2", 0.41),
            (38.79, "Bb1", 0.56),
            (42, "Bb1,F2", 0.83),
            (46.51, "Bb1", 0.32),
            (53.79, "B1", 0.72),
            (58.02, "B1,F#2", 0.79),
            (61.51, "B1", 0.36),
        ]
    ):
        x = span + t
        play(
            "wrist",
            x,
            p + ("^pm=.26^thump" if "," in p else "^pm=.76^up=1"),
            hold,
            0.65 + i * 0.033,
        )
        bite.extend([(x - 0.14, 1), (x - 0.01, 0), (x + hold - 0.08, 0), (x + hold + 0.1, 1)])
    part(
        "wrist",
        pickup(0),
        -22.8,
        -0.46,
        auto={"snub": lane(bite)},
        fx=cab(0) + [{"type": "gain", "gain": mod("auto.snub", "0dB", -120)}],
    )
    # The second drag. Cut E at the neck and let the bass take the
    # rest of the beat. The high pick skids on F, misses B flat and
    # catches B on the far side of the last snare. Left answers alone.
    kerf = START["drag"] + 4 * BAR
    for handle in tracks:
        metal = handle["name"]
        if metal not in ("edge", "tang", "ballast", "runner", "spring", "gleam", "halo"):
            continue
        assert not handle.get("sends") and "kerf" not in handle.get("auto", {})
        duck = [(0, 0)]
        for a0, a1, depth in [
            (4.47, 7.91, -88),
            (13.91, 16.008, -27),
            (29.91, 31.71, -18),
            (36.49, 37.97, -13),
            (52.48, 54.7, -24),
            (56.78, 63.91, -54),
        ]:
            if metal in ("runner", "ballast") and 16 < a0 < 56:
                continue
            if metal == "edge" and a0 == 51.87:
                continue
            duck.extend(
                [
                    (kerf + a0 - 0.12, 0),
                    (kerf + a0, depth),
                    (kerf + a1 - 0.14, depth),
                    (kerf + a1, 0),
                ]
            )
        handle.setdefault("auto", {})["kerf"] = lane(duck)
        handle.setdefault("fx", []).append({"type": "gain", "gain": mod("auto.kerf", "0dB", 1)})
    thumbstop = [(0, 1)]
    for bass_time, bass_note, bass_len in [
        (4.96, "E1", 1.83),
        (13.99, "E1", 1.24),
        (57.03, "E1", 0.77),
        (59.04, "F1", 0.53),
        (61.04, "Bb1", 0.51),
        (62.01, "B1", 1.28),
    ]:
        slip_at = kerf + bass_time
        play("pommel", slip_at, bass_note + "^pm=.19^thump", bass_len, 0.99)
        thumbstop.extend(
            [
                (slip_at - 0.11, 1),
                (slip_at, 0),
                (slip_at + bass_len - 0.12, 0),
                (slip_at + bass_len + 0.15, 1),
            ]
        )
    part(
        "pommel",
        "m8-bass",
        0.3,
        auto={"thumbstop": lane(thumbstop)},
        fx=[
            "hp cutoff=32",
            "tape drive=.46 warmth=.57",
            "lp cutoff=920",
            {"type": "gain", "gain": mod("auto.thumbstop", "0dB", -96)},
        ],
    )
    squeal = [(0, 1)]
    for scrape_time, scrape_pitch, scrape_curve, scrape_len in [
        (20.04, "F3", "-7>-4>-.3>0>.11>-.41", 0.83),
        (29.993, "F3", "-4>.29>0>.17>-1", 1.02),
        (34.024, "F3", "0>.6>2.8>4>3.7>-1>-5", 0.39),
        (52.062, "F3", "-2>0>.31>3>4.1>4.3", 1.47),
        (57.012, "B3", "-1.4>0>-.02>-.16", 0.37),
    ]:
        rasp_at = kerf + scrape_time
        play("skid", rasp_at, scrape_pitch + "^pm=.04^up=1^lift=" + scrape_curve, scrape_len, 0.96)
        squeal.extend(
            [
                (rasp_at - 0.08, 1),
                (rasp_at, 0),
                (rasp_at + scrape_len - 0.17, 0),
                (rasp_at + scrape_len + 0.09, 1),
            ]
        )
    part(
        "skid",
        pickup(1),
        -13.9,
        0.82,
        auto={"feather": lane(squeal)},
        fx=cab(1)
        + [
            "hp cutoff=198",
            "filter kind=peak cutoff=1320 q=.83 gain=-5dB",
            "lp cutoff=4030",
            {"type": "gain", "gain": mod("auto.feather", "0dB", -96)},
        ],
    )
    for ret_time, ret_pitch, ret_len in [
        (57.045, "E1,E2", 1.33),
        (59.07, "F1,F2", 1.39),
        (61.04, "Bb1,Bb2", 0.64),
        (62.04, "B1,B2", 1.16),
    ]:
        play("southpaw", kerf + ret_time, ret_pitch + "^pm=.27^thump", ret_len, 0.97)
    trim = [(0, 1)]
    for cut_at, keep in [(57.045, 1.18), (59.07, 0.8), (61.04, 0.72), (62.04, 1.23)]:
        strike = kerf + cut_at
        trim.extend(
            [(strike - 0.07, 1), (strike, 0), (strike + keep - 0.16, 0), (strike + keep, 1)]
        )
    part(
        "southpaw",
        pickup(0),
        -17.7,
        -0.74,
        auto={"endstop": lane(trim)},
        fx=cab(0)
        + [
            "filter kind=peak cutoff=1300 q=.9 gain=-4dB",
            "lp cutoff=3680",
            {"type": "gain", "gain": mod("auto.endstop", "0dB", -96)},
        ],
    )
    # Ratchet: catch the slide on Bb. Keep the tom staircase between the calls.
    # The right wrist has 4 then 2. The narrow voice replies 2 then 4, then 3 and 3.
    for turn25 in (0, 1):
        hang25 = START["ratchet"] + 32 + 32 * turn25
        slide25 = hang25 + (2.103 if not turn25 else 4.161)
        play("hook", slide25, "F3^pm=.08^lift=0>.2>3.8>5.1>5>5>4.97", 1.23, 0.98)
        play("hook", slide25 + 4, "Bb3^up^pm=.39^lift=.3>0>-.08", 0.53, 0.97)
        play("anvil", slide25 + 6, "B0,B1^pm=.22^thump", 0.68, 0.99)
        for shift25, tone25, dur25 in ((0, "B4", 0.33), (2, "Bb4", 0.43), (6, "F5", 0.74)):
            play(
                "needle",
                # On the second reply catch Gleam’s Bb and leave the F over Halo.
                hang25 + 17.025 if turn25 and shift25 == 2 else slide25 + 10 + shift25,
                tone25 + "^close=.98>.53>.18^fall=.45>.04>0",
                dur25,
                0.94,
            )
    for wrist25, side25, level25, pan25 in [("hook", 1, -14.4, 0.68), ("anvil", 0, -15.8, -0.58)]:
        stop25 = [(0, 1)]
        for strike25, _, length25, _ in notes[wrist25]:
            end25 = strike25 + length25
            stop25.extend(
                [(strike25 - 0.07, 1), (strike25, 0), (end25 - 0.13, 0), (end25 + 0.055, 1)]
            )
        part(
            wrist25,
            pickup(side25),
            level25,
            pan25,
            auto={"vise": lane(stop25)},
            fx=cab(side25)
            + [
                "hp cutoff=170" if side25 else "lp cutoff=1640",
                {"type": "gain", "gain": mod("auto.vise", "0dB", -100)},
            ],
        )
    needle25 = {
        "play": {"gate": 1},
        "synth": {
            "pitch": mod("expr.fall", 0, 1),
            "layers": [{"wave": "pulse", "width": mod("expr.close", 0.04, 0.14), "level": "-2dB"}],
            "amp": "a=1ms d=38ms s=.21 r=12ms",
        },
    }
    part(
        "needle",
        needle25,
        -3.4,
        -0.72,
        fx=["hp cutoff=410", "tape drive=.51 warmth=.33", "lp cutoff=4790"],
    )
    # Sky: turn the F dive in Wire into a two-bar descent over G and D.
    # Pick the moving string's pitch at each ledge, not the bow's tune.
    kite26 = START["flick"] - 2 * BAR
    play(
        "plummet",
        kite26 + 4.24,
        "D5^travel=0>-3>-3>-7>-7>-12>-12>-19>-19^burr=.65>.17>.87>.42>1>.35",
        16,
        0.97,
    )
    play("counterweight", kite26 + 26.18, "B1,F#2^pm=.32^thump=.92", 1.14, 0.95)
    for offset26, pitch26, hold26 in (
        (6.71, "B4", 0.62),
        (10.71, "G4", 0.61),
        (14.71, "D4", 0.62),
        (18.71, "G3", 0.62),
    ):
        play("barb", kite26 + offset26, pitch26 + "^pm=.13^up=1^lift=.14>0>0>-.06", hold26, 0.94)
    brake26 = [(0, 1), (kite26 + 4.21, 1), (kite26 + 4.24, 0)]
    for cut26 in (6, 8, 10, 12, 13, 14, 16, 18, 20):
        for rel26, level26 in (
            (-0.73, 0),
            (-0.62, 1),
            (0.65 if cut26 in (6, 10, 14, 18) else 0.1, 1),
            (0.71 if cut26 in (6, 10, 14, 18) else 0.21, 0 if cut26 < 20 else 1),
        ):
            brake26.append((kite26 + cut26 + rel26, level26))
    part(
        "plummet",
        filing,
        -12.3,
        -0.66,
        auto={"plunge": lane(brake26)},
        fx=[
            "hp cutoff=184",
            "tape drive=.51 warmth=.46",
            "lp cutoff=3690",
            {"type": "gain", "gain": mod("auto.plunge", "0dB", -100)},
        ],
    )
    for wrist26, side26, level26, pan26 in (
        ("barb", 1, -12.9, 0.81),
        ("counterweight", 0, -16.2, -0.77),
    ):
        arc26 = [(0, 1)]
        for onset26, _, length26, _ in notes[wrist26]:
            end26 = onset26 + length26
            arc26.extend([(onset26 - 0.09, 1), (onset26, 0), (end26 - 0.09, 0), (end26 + 0.04, 1)])
        part(
            wrist26,
            pickup(side26),
            level26,
            pan26,
            auto={wrist26 + "stop": lane(arc26)},
            fx=cab(side26)
            + [
                "hp cutoff=212" if side26 else "lp cutoff=1740",
                {"type": "gain", "gain": mod("auto." + wrist26 + "stop", "0dB", -100)},
            ],
        )
    # Flick: snap the handle shut. The middle bars belong to the left thumb.
    notch27 = START["flick"] + BAR
    for body27 in tracks:
        if body27["name"] not in ("ballast", "spring", "runner", "edge", "tang"):
            continue
        assert not body27.get("sends")
        ride27 = [
            (0, 0),
            (notch27 - 0.21, 0),
            (notch27 - 0.03, 1),
            # Spring doubles the short fourth stroke, then rings on
            # into the ghost. Both cabinets return for the fifth.
            (notch27 + (5.73 if body27["name"] == "spring" else 9.67), 1),
            (
                notch27 + (5.96 if body27["name"] == "spring" else 9.91),
                0.036 if body27["name"] == "ballast" else 0,
            ),
            (notch27 + 15.7, 0.036 if body27["name"] == "ballast" else 0),
            (notch27 + 15.95, 1),
            (notch27 + 25.67, 1),
            (notch27 + 25.94, 0.036 if body27["name"] == "ballast" else 0),
            (notch27 + 30.57, 0.036 if body27["name"] == "ballast" else 0),
            (notch27 + 30.82, 0),
        ]
        assert "holster" not in body27.get("auto", {})
        body27.setdefault("auto", {})["holster"] = lane(ride27)
        body27.setdefault("fx", []).append(
            {"type": "gain", "gain": mod("auto.holster", "0dB", -96)}
        )

    # The flat of the blade rattles against its stop. A short, hard B flat
    # springs through B; on the fifth blow the whole thing drops an octave.
    detent27 = {
        "play": {"gate": 1},
        "synth": {
            "layers": [
                {"wave": "sine", "name": "peg", "level": "-3dB"},
                {
                    "wave": "triangle",
                    "ratio": 2.001,
                    "level": "-7dB",
                    "pm": [{"from": "peg", "depth": mod("expr.catch", 0.21, 2.97)}],
                },
                {"wave": "saw", "ratio": 3.996, "level": mod("expr.catch", "-22dB", 15)},
            ],
            "pitch": mod("expr.wrench", 0, 1),
            "filters": [{"kind": "lp", "cutoff": mod("expr.catch", 328, 3.14), "q": 1.12}],
            "amp": "a=1.6ms d=92ms s=.73 r=21ms",
        },
    }
    socket27 = [(0, 1)]
    for lap27 in range(2):
        for j27, (x27, p27) in enumerate(zip(THUMB, BLADE, strict=True)):
            t27 = notch27 + BAR * lap27 + x27 + (0.103, 0.065, 0.081, 0.108, 0.128)[j27]
            hold27 = (1.38, 1.01, 0.68, 0.31 if not lap27 else 1.13, 1.31 if not lap27 else 1.19)[
                j27
            ]
            lift27 = ".72>.07>0>0>-.22" if j27 != 4 else ".83>0>0>0>-.08>-1.21"
            play(
                "detent",
                t27,
                key(p27 - 12) + "^catch=.92>.26>.7>.21>.08^wrench=" + lift27,
                hold27,
                (0.92, 0.89, 0.87, 0.97, 0.72)[j27],
            )
            socket27.extend(
                [(t27 - 0.06, 1), (t27, 0), (t27 + hold27 - 0.13, 0), (t27 + hold27 + 0.05, 1)]
            )
    part(
        "detent",
        detent27,
        -5.4,
        auto={"socket": lane(socket27)},
        fx=[
            "hp cutoff=26",
            "tape drive=.74 warmth=.62",
            "filter kind=peak cutoff=193 q=.76 gain=2dB",
            "lp cutoff=2900",
            {"type": "gain", "gain": mod("auto.socket", "0dB", -96)},
        ],
    )
    # Use the second and fourth teeth to lever the string up. On the
    # return, play the spaces they leave: one, three, five. Pull down.
    sting27 = [(0, 1)]
    for rel27, root27, bend27, span27 in (
        (2.53, "F4", "0>.07>1.11>1", 0.86),
        (6.31, "B4", "0>.09>1.16>1", 0.33),
        (16.54, "F4", "1>.98>.07>0", 0.77),
        (21.38, "B4", "1>.83>.04>0", 0.49),
        (26.71, "F#4", "0>-.05>-1.05>-1>-1", 0.95),
    ):
        t27 = notch27 + rel27
        play("splinter", t27, root27 + "^pm=.11^up=1^lift=" + bend27, span27, 0.94)
        sting27.extend(
            [(t27 - 0.08, 1), (t27, 0), (t27 + span27 - 0.103, 0), (t27 + span27 + 0.035, 1)]
        )
    part(
        "splinter",
        pickup(False),
        -14.2,
        -0.73,
        auto={"splintercut": lane(sting27)},
        fx=cab(False)
        + [
            "hp cutoff=197",
            "lp cutoff=5060",
            {"type": "gain", "gain": mod("auto.splintercut", "0dB", -100)},
        ],
    )
    assert not notes
    return {
        "meta": {
            "title": "Gravity Knife",
            "artist": "chirpers",
            "album": "Rated for Violence",
            "track": 5,
        },
        "about": "Unfold the steel in four clicks. Fall to B.",
        "tempo": BPM,
        "tail": "0s",
        "ceiling": "-1.2dB",
        "event_stable": True,
        "tracks": tracks,
        "buses": {
            "shaft": {
                "fx": [
                    "hp cutoff=137",
                    "reverb kind=room decay=.81s mix=1 early=.77 predelay=16ms",
                    "compressor threshold=-27dB ratio=4 attack=3ms release=119ms makeup=6dB",
                    "lp cutoff=7600",
                ]
            },
            "steel": {"fx": ["glue threshold=-20dB ratio=2 attack=21ms release=109ms mix=.65"]},
            "chute": {
                "fx": [
                    "hp cutoff=440",
                    "delay time=3/16 feedback=.34 tone=3100 mix=1 ping_pong=true",
                    "reverb kind=plate decay=1.44s mix=.45",
                ]
            },
        },
        "master": {
            # Pull the room with the player. The reverb keeps its drive.
            "auto": {
                "landing": lane(landing),
                "burr": lane(
                    [
                        (0, 0),
                        (START["ratchet"] - 1, 0),
                        (START["ratchet"], 0.83),
                        (START["sky"], 0.68),
                        (START["flick"] - 1, 0.68),
                        (START["flick"], 0),
                        (START["wings"] - 1, 0),
                        (START["wings"], 0.66),
                        (START["wings"] + 4 * BAR, 1),
                        (START["wings"] + 8 * BAR, 1),
                        (START["catch"] - 1, 0.66),
                        (START["catch"], 0),
                    ]
                ),
                "hollow": lane(
                    [
                        (0, 0),
                        (START["drag"] + 3 * BAR, 0),
                        (START["sky"], 0.72),
                        (START["flick"], 0.23),
                        (START["fall"], 0.5),
                        (START["wire"], 1),
                        (START["wings"], 0.74),
                        (START["catch"], 0.43),
                        (START["catch"] + 5 * BAR, 0),
                    ]
                ),
                "reach": lane(
                    [
                        (0, 0),
                        (START["wire"], 0),
                        (START["wire"] + 1.25, 1),
                        (START["wire"] + 3 * BAR, 0.94),
                        (START["wire"] + 6 * BAR, 0.65),
                        (START["wings"] - BAR, 0.78),
                        (START["wings"] - 2, 0.91),
                        (START["wings"], 0),
                    ]
                ),
                "cut": lane(
                    [
                        (0, 0),
                        (END - 4.93, 0),
                        (END - 4.62, 0.042),
                        (END - 4.42, 0.14),
                        (END - 4.31, 0.27),
                        (END - 4.19, 1),
                    ]
                ),
            },
            "fx": [
                "hp cutoff=31",
                {
                    "type": "filter",
                    "kind": "peak",
                    "cutoff": 395,
                    "q": 1.18,
                    "gain": mod("auto.hollow", "0dB", -3.45),
                },
                "filter kind=peak cutoff=355 q=1 gain=-2.6dB",
                {
                    "type": "filter",
                    "kind": "highshelf",
                    "cutoff": 7200,
                    "gain": mod("auto.burr", "0dB", -2.55),
                },
                "glue threshold=-14dB ratio=2 attack=27ms release=98ms mix=.65",
                "gain gain=5.4dB",
                "limiter ceiling=-1.6dB release=79ms",
                "gain gain=1.6dB",
                {"type": "gain", "gain": mod("auto.reach", "0dB", -5.2)},
                {"type": "gain", "gain": mod("auto.landing", "0dB", -4.3)},
                {"type": "gain", "gain": mod("auto.cut", "0dB", -120)},
            ],
        },
    }


if __name__ == "__main__":
    out = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).resolve().parents[3] / "songs/chirpers17-t5.yaml"
    )
    out.write_text(json.dumps(build(), indent=2) + "\n")
