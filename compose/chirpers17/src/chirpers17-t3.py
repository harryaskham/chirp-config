"""Rated for Violence 03. One long rip, two barks. The Hounds Are In."""

import itertools
import json
import math
import sys
from collections import defaultdict
from pathlib import Path

BPM = 180
BAR = 16
FORM = [
    ("gate", 8),
    ("pursuit", 20),
    ("vault", 12),
    ("fang", 8),
    ("switchback", 16),
    ("corner", 8),
    ("corridor", 12),
    ("pack", 16),
    ("sprint", 16),
    ("vaulted", 16),
    ("yard", 8),
]
START = {}
END = 0
for section, bars in FORM:
    START[section] = END
    END += bars * BAR

RIP = (0, 7, 9)
BARK = (11, 13, 14)
ANSWER = (3, 2, -2)
FLOOR = (0, 5, 3, 8)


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
    p, pu, coil, stiff = (0.086, 0.068, 0.31, 0.35) if right else (0.16, 0.114, 0.42, 0.261)
    return {
        "extends": (
            f"m8 layers.0.pick={p} layers.0.pickup={pu} "
            f"layers.0.stiff={stiff} layers.0.coil={coil} layers.0.pick_hard=.69"
        ),
        "synth": {
            "pitch": {
                "value": 0,
                "mod": [
                    {"src": "env.bite", "amount": 0.15},
                    {"src": "rand", "amount": 0.05},
                    {"src": "lfo.vib", "amount": 0.2},
                    {"src": "expr.tug", "amount": 1},
                    {"src": "expr.loose", "amount": 1},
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
            "model": "mark" if right else "gojira",
            "gain": 0.71 if right else 0.67,
            "tight": 101 if right else 97,
            "boost": "4dB",
            "bass": 0.53,
            "mid": 0.52,
            "treble": 0.62,
            "presence": 0.61,
            "resonance": 0.58,
            "sag": 0.16,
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
            "file": "jester/" + impulse,
            "blend_file": "jester/darth-genocider",
            "blend": 0.31 if right else 0.45,
            "length": "93ms",
            "breakup": 0.4,
            "room": 0.071,
        },
        "width width=0",
        "hp cutoff=74",
        "filter kind=peak cutoff=570 q=.77 gain=-4.2dB",
        "filter kind=peak cutoff=3240 q=1.6 gain=-2dB",
        "filter kind=highshelf cutoff=4320 gain=-3.8dB",
        "filter kind=peak cutoff=190 q=1 gain=2.6dB",
        "lp cutoff=8000",
        "gate threshold=-49dB attack=.23ms hold=14ms release=28ms",
    ]


def larynx():
    return {
        "play": {"gate": 1},
        "synth": {
            "layers": [
                {"wave": "sine", "name": "tooth", "ratio": 1.997, "audible": False},
                {"wave": "sine", "pm": [{"from": "tooth", "depth": mod("expr.grit", 0.58, 3.16)}]},
                {"wave": "saw", "unison": 3, "spread": 0.36, "detune": 0.17, "level": "-7dB"},
                {"type": "noise", "color": "pink", "level": mod("expr.grit", "-43dB", 22)},
            ],
            "filters": [{"kind": "lp", "cutoff": mod("expr.grit", 920, 2.8), "q": 0.85}],
            "pitch": mod("expr.scoop", 0, 1),
            "amp": "a=2ms d=85ms s=.69 r=32ms",
        },
    }


def links():
    return {
        "synth": {
            "layers": [
                {
                    "type": "scrap",
                    "scrap": {
                        "kind": "rail",
                        "strike": mod("vel", 0.33, 0.64),
                        "rattle": mod("expr.slack", 0.17, 0.82),
                        "size": 0.67,
                        "spread": 0.81,
                        "decay": mod("expr.slack", 0.2, 0.52),
                        "grit": 0.48,
                    },
                }
            ],
            "amp": "a=.3ms d=117ms s=.36 r=98ms",
        }
    }


def gang():
    return {
        "synth": {
            "layers": [
                {
                    "type": "voice",
                    "tract": tract,
                    "effort": 0.82,
                    "vary": 0.58,
                    "breath": 0.27,
                    "vowel": mod("expr.mouth", 0.09, 0.83),
                    "rasp": mod("vel", 0.12, 0.27),
                    "onset": 15,
                    "ring": 0.5,
                    "semi": semi,
                    "level": level,
                    "pan": pan,
                }
                for tract, semi, level, pan in [
                    (1.14, -0.11, "-5dB", -0.62),
                    (0.98, 0.08, "-6dB", 0.63),
                    (1.09, -12, "-6dB", 0),
                ]
            ],
            "pitch": mod("expr.fall", 0, 1),
            "amp": "a=9ms d=90ms s=.88 r=81ms",
        }
    }


def build():
    events = defaultdict(list)
    tensions = {}
    breaths = [(0, 0)]
    vowels = []
    lips = []
    yelps = []
    bites = []

    def hit(part, t, p, d, v):
        events[part].append((t, p, d, v))

    def say(t, n, d, v=0.9, style=0):
        # Jaw, vowel and FM pressure move separately.
        shape = [(0.09, 0.56, 0.23), (0.94, 0.62, 0.35), (0.37, 0.85, 0.98), (0.11, 0.46, 0.09)][
            style
        ]
        for u, value in zip((0, 0.29, 0.84), shape, strict=True):
            vowels.append((t + d * u, value))
        lips.extend([(t, 0.18), (t + d * 0.17, 0.93), (t + d * 0.62, 0.81), (t + d * 0.95, 0.27)])
        pitch = "-2.6>0>.11>-.04>-.34" if style != 2 else ".23>0>0>-.41>-1.28"
        if label == "pack" and n >= 64:
            n -= 24
            pitch = "3.1>.33>0>-.3>-2.6"
        hit("throat", t, key(n) + f"^grit=.93>.37>.64>.14^scoop={pitch}", d, v)

    def howl(t, n, d, vel):
        hit("pack", t, key(n) + "^mouth=.09>.49>.62>.83>.14^fall=-.34>0>0>.06>-.8", d, vel)

    def chord(t, p, d, style, accent):
        # Split the two short strokes. The bass plucks the answer early,
        # before the mouth or upper string can finish the three-note call.
        palm_only = False
        if label in ("fang", "corner") and t - b in (7, 9) and (label == "fang" or j < 3):
            reverse = (j % 2 == 1) != (label == "corner")
            if (t - b == 7) == reverse:
                n = 30 + (3, 2, -2, 0)[j % 4] + (12 if j >= 4 or label == "corner" else 0)
                hit(
                    "tag",
                    t + 0.037,
                    key(n) + "^pm=.15^snap=.98>.72>.23>.07",
                    1.28 if j % 4 == 3 else 0.88,
                    0.99,
                )
                return
            palm_only = True
            style = "bark"
            accent = True
            d = 0.86
        palm = {
            "rip": 0.09,
            "bark": 0.97,
            "half": 0.52,
            "dead": 0.98,
            "tooth": 0.16,
            "lead": 0.07,
            "stop": 0.7,
        }[style]
        for i, name in enumerate(("fence", "wire")):
            lag = (0.037 + 0.028 * math.sin(0.33 * t)) if i else 0.014 * (1 - math.cos(0.73 * t))
            pm = min(0.997, palm + 0.043 * math.sin(0.51 * t + i))
            pitch = key(p)
            if label == "corner" and t == b:
                pm = (0.18, 0.44, 0.57, 0.71, 0.53, 0.39, 0.34, 0.22)[j] + 0.09 * i
                if i and j % 2:
                    pitch = key(p + 7)
            if style == "rip":
                pitch += "," + key(p + 7)
            if style == "lead" and i:
                pitch = key(p + 12)
            if style == "lead" and label == "pack" and j in (5, 7, 9, 13):
                pitch = key(p - 12) + ("," + key(p - 5) if i else "")
                pm = 0.23 if i else 0.46
            expr = f"^pm={pm:.4f}^up={int(t % 4 in (1, 3))}"
            length = d
            if label == "pursuit" and j < 5:
                # The mouth steals the second short pick. The far hand
                # answers a fifth below the vowel, still inside the five.
                lap, tick = divmod(int(t - START["pursuit"]), 20)
                if tick == 8:
                    if not lap or i == lap % 2:
                        continue
                    expr = "^pm=.93^dead^up"
                    length = 0.37
                if tick == 10:
                    if i != lap % 2:
                        pitch = key((42, 45, 40, 42)[lap])
                        # Let the heel land first and pull the answer down
                        # hard enough to lead back into the muted stroke.
                        lag += 0.32 if not lap else 0.07
                        length = 2.41
                        expr = "^pm=.08^up^loose=-.73>.19>0>-.09>-.24>-2.76>-5.01"
                    else:
                        expr = "^pm=.73^up"
                        length = 0.48
                # Steal the last pick before the bar. Pull B down to F sharp
                # over the foot, then catch the next five on the other hand.
                slot = t - START["pursuit"]
                if slot == 15 and i:
                    pitch = "B2"
                    length = 2.93
                    expr = "^pm=.07^up^loose=-.42>.09>0>0>-.77>-3.28>-4.96>-5"
                if slot == 20 and not i:
                    pitch = "F#2,C#3"
                    length = 1.81
                    expr = "^pm=.18^loose=-.28>.18>0>-.24"
                if slot == 25 and not i:
                    pitch = "B2"
                    length = 2.37
                    expr = "^pm=.085^up^loose=.26>0>-.23>-2.15>-4.9>-5.02"
            if label == "pursuit" and j in (15, 16):
                # On the way back the throat starts the fall. Both strings
                # catch its last pitch and drop a fourth together.
                step = t - START["pursuit"] - 15 * BAR
                if step in (15, 23):
                    continue
                if step == 18:
                    pitch = "F#2"
                    length = 1.38
                    expr = "^pm=.12^loose=-.41>.12>0>-.04>-.31"
                if step == 20:
                    pitch = "C#2"
                    length = 1.93
                    expr = "^pm=.29^loose=.46>0>0>-.25"
                if step == 25:
                    pitch = "A2"
                    length = 2.45
                    expr = "^pm=.09^up^loose=.14>0>0>-.51>-2.69>-3.06>-3"
            if label == "vaulted" and j < 8 and j % 4 != 3 and (j or t != b):
                # One side catches the string as the other lets go. Leave
                # the double bark dry, then pull the fifth up into the gap.
                x = t - b
                if x == 0:
                    length = 2.72 if i == j % 2 else 1.37
                    expr = "^pm=.08^loose=-.63>.09>0>0>-.79"
                if x in (7, 9):
                    length = 0.59 if i == (x == 7) else 0.38
                    expr = "^pm=.69^up" if i == (x == 7) else "^pm=.98^dead"
                if x == 13:
                    length = 1.87 if not i else 0.92
                    expr = "^pm=.14^up^loose=-1.26>-.39>.08>0>-.19"
            if label == "pack" and j < 8:
                # Let the low dog go on pulling. One pick catches a fret
                # below the other and leans back against the kick.
                if not j and t == b and i:
                    pitch = key(p + 12) + "," + key(p + 19)
                    expr = "^pm=.052^loose=-.43>.07>0>0>-.13>-.72"
                if j % 2 and t == b + 2:
                    length = 2.53 if j in (5, 7) else 3.33
                    pitch = key(p + 12 if i else p)
                    expr = "^pm=.11^up^loose=-.38>0>.03>0>-.35>-2.07"
                if j in (2, 4, 6) and t == b + 6:
                    pitch = key(p + 7 if i else p)
                    length = 1.81
                    expr = "^pm=.07^loose=-.8>.1>0>0>-.17"
            if label == "sprint" and j < 10 and style == "bark":
                # Make the short member of each five a left-right rebuff.
                cycle = int((t - START["sprint"]) // 5)
                if i == cycle % 2:
                    pitch = key(30 + (7 if cycle % 4 == 1 else 0))
                    expr = "^pm=.49^up"
                else:
                    expr = "^pm=.92^dead^up"
                    length = min(length, 0.46)
            if label == "sprint" and 10 <= j < 15:
                lap, step = divmod(int(t - START["sprint"]) - 160, 5)
                if lap in (0, 4, 8, 12) and not step:
                    # Keep the low string pulling while the right hand chokes.
                    length = 2.91 if not i else 1.36
                    pitch = key(p if not i else p + 7)
                    expr = "^pm=.058^loose=-.31>0>0>.11>0>-.2>-1.91" if not i else "^pm=.36"
                if step and (lap % 4 == 0 or lap in (1, 2, 3, 14)):
                    length = 0.32
                    expr = "^pm=.98^up"
                # Let the short low A bite through the backbeat. Throw the
                # answer across the fence, then pull it down into the roll.
                if lap in (9, 10, 11):
                    answering = i == (lap % 2)
                    if not step:
                        if answering:
                            pitch = key(p + 12)
                            length = {9: 1.82, 10: 2.73, 11: 4.81}[lap]
                            arc = {
                                9: ".11>0>-.12>-2.02",
                                10: "-.43>.13>0>-.77>-2.08>-5.03",
                                11: ".44>0>0>-.12>-.63>-2.04>-4.82>-7.19>-11.96",
                            }[lap]
                            expr = "^pm=.068^up^loose=" + arc
                        else:
                            length = 1.58
                            expr = "^pm=.18^loose=-.55>.14>0>-.21"
                    elif answering:
                        if lap == 11:
                            continue
                        length = 0.41
                        expr = "^pm=.92^dead^up"
                    else:
                        length = 1.29
                        expr = "^pm=.32^up^loose=.25>0>-.33>-2.03"
            if t in tensions:
                # Pick first. Bend both strings against the pull, then slip the chain.
                force = tensions[t] * (0.91 if i else 1.0)
                expr += f"^tug=0>0>{force:.3f}>{0.77 * force:.3f}>-.11>0"
            if style == "tooth":
                expr += "^ph"
            if style == "dead":
                expr += "^dead"
            vel = (0.95 if accent else 0.79) + 0.043 * math.sin(t * 1.73 + i)
            if label == "sprint" and t - START["sprint"] in (205, 210, 215):
                vel = 0.98 if answering else 0.89
            hit(name, t + lag, pitch + expr, length * (0.963 if i else 1), vel)
        if not palm_only and style not in ("dead", "lead", "tooth"):
            if label == "pack" and j in (1, 3, 5, 7) and t == b + 2:
                palm = 0.29
                accent = True
                d = 2.39 if j in (5, 7) else 3.13
            hit(
                "collar",
                t + 0.023,
                key(p) + f"^pm={palm * 0.6:.4f}",
                d + 0.031,
                0.95 if accent else 0.77,
            )

    def chain(t, p, d, v):
        hit("chain", t, key(p) + "^slack=.2>.98>.53", d, v)

    def drag(b, wide=False, back=False):
        # The loose end hits the rail three times, then skips off the last link.
        # In the sprint, get out of the way of four. Let the second pick come late.
        steps = (5, 8, 10, 10.68) if wide else (10.8, 13, 14, 14.68)
        for i, x in enumerate(steps):
            n = (3, 2, -2, -2)[i]
            hit(
                "drag",
                b + x,
                key(66 + n - (12 if back else 0))
                + (
                    "^slack=.84>.16>.09^slide=.4>0>-.12"
                    if i < 3
                    else "^slack=.17>.78>.94^slide=0>-1.7>-5"
                ),
                (0.57, 0.67, 0.46, 1.04)[i],
                (1, 0.83, 0.97, 0.58)[i],
            )

    def tug(t, force, p=42):
        tensions[t] = force
        chain(t + 0.16, p, 1.08, 0.69 + 0.09 * force)

    def loose(t, n, right, d):
        # Answer the harmonic on one unmuted string, sliding into the fret from below.
        path = "-1.89>-.25>0>.07>0" if right else "-1.16>-.34>0>0>-.13"
        hit("wire" if right else "fence", t + 0.027, key(n) + f"^loose={path}^pm=.04^up", d, 0.98)

    def kit(b, j, kicks, kind, fill=False):
        half = kind == "pack"
        light = (
            kind == "corner" or (kind == "sprint" and j < 8) or (kind == "pursuit" and 5 <= j < 15)
        )
        if kind == "pack" and j >= 12:
            # Strip back to the half-time snare and foot before the five returns.
            kicks = [0] if not j % 2 else [2, 5] if j == 13 else [2]
            fill = False
        for x in sorted(set(kicks)):
            vel = 0.96 if x % 4 == 0 else 0.83
            if kind in ("pursuit", "sprint"):
                # Lean on one and the offbeat after three. Feather the ratchet.
                vel = 1 if x == 0 else 0.975 if x == 10 else 0.61
            if kind == "vaulted" and j < 8 and j % 4 != 3 and x in (7, 10):
                vel = 1
            hit("heel", b + x, "k", 0.66, vel)
            if kind != "corner":
                if kind == "pursuit" and (j < 5 or j == 16) and x in (0, 10) and j * BAR + x != 32:
                    # The kick takes the front of the step. A second
                    # skin comes down behind it, answering in fourths.
                    pitch = "F#1" if x == 0 else "B1"
                    lag = 0.40 if x == 0 else 0.36 if j == 1 else 0.32
                    if j == 16:
                        # Land back on F sharp after the beater. The answering
                        # step arrives a little later than the downbeat.
                        pitch = "F#1"
                        lag = 0.36 if x == 0 else 0.57
                    hit(
                        "ram",
                        b + x + lag,
                        pitch + "^thud=12>3>.21>0>0>-.4",
                        1.86 if x == 0 else 1.44,
                        0.98,
                    )
                elif kind == "vaulted" and j < 8 and x in (7, 9, 10):
                    hit(
                        "ram",
                        b + x + 0.086,
                        "G1^thud=17>5.1>1>.31>0>-.18",
                        0.54 if x != 10 else 0.94,
                        0.89,
                    )
                else:
                    hit("ram", b + x + 0.012, "A1^thud=22>6>1>0>-.6>-1.4", 0.89, 0.74 + vel * 0.25)
        for x in [8] if half else [4, 12]:
            hit("snap", b + x + 0.031, "rs" if j % 4 == 3 else "s", 0.71, 0.97)
            if kind != "corner":
                pitch = 52 + ((0, -1, 0, -2)[j % 4] if half else 0)
                hit(
                    "shell",
                    b + x + 0.048,
                    key(pitch) + "^buckle=6.8>1.1>.29>0>-.8^wire=1>.89>.48>.34>.13",
                    (1.38 if half else 1.07) + 0.07 * (j % 3),
                    0.94 if j % 4 != 3 else 0.99,
                )
        if j % 2 and not half:
            hit("snap", b + 10.14, "g", 0.53, 0.47)
        if fill:
            for i, x in enumerate((13, 14, 15)):
                hit("snap", b + x + 0.03, "s2" if i % 2 else "g", 0.54, 0.54 + 0.19 * i)
        for x in range(0, BAR, 4 if half or light else 2):
            if half and j >= 12 and x >= 4 * (15 - j):
                continue
            if x == 0 and j % 4 == 0:
                voice = "c"
            elif kind in ("vault", "vaulted"):
                voice = "rd" if x % 4 else "rb"
            else:
                voice = "oh" if (x == 6 or half and x == 12) else "h"
            hit("dust", b + x + 0.037 * (x % 4), voice, 0.68, 0.76 if x % 4 == 0 else 0.54)

    for label, bars in FORM:
        for j in range(bars):
            b = START[label] + BAR * j
            turn = j % 4
            last = j == bars - 1
            pat = []
            kicks = [0, 10]
            fill = turn == 3
            if label in ("gate", "fang", "yard"):
                # Trade the open question and the two answers, not just the timbre.
                trade = (j % 2 == 1) != (label == "fang")
                root = 33 if label == "yard" and j >= 4 else 30
                if trade:
                    say(b, root + 12, 5.85, style=3)
                    pat = [(7, root, 0.96, "bark"), (9, root, 0.87, "bark")]
                    for x, n, d in zip(BARK, ANSWER, (1.59, 0.79, 1.55), strict=True):
                        pat.append((x, 42 + n, d, "lead"))
                else:
                    pat = [(0, root, 5.37, "rip"), (7, root, 1.02, "bark"), (9, root, 0.82, "bark")]
                    for i, x in enumerate(BARK):
                        say(b + x, 54 + ANSWER[i], (1.59, 0.74, 1.67)[i], style=i)
                if label == "yard" and last:
                    # Last trade ends on a low A instead of the high reply.
                    pat = [(7, 33, 0.93, "bark"), (9, 33, 0.96, "bark"), (11, 33, 1.49, "stop")]
                kicks = [0, 7, 9] + ([11] if label == "yard" and last else [14] if trade else [])
                if turn == 2:
                    chain(b + 5.5, 49, 1.3, 0.88)
            elif label in ("pursuit", "sprint"):
                # Two picks answer the long one over a five-sixteenth ratchet.
                for x in range(BAR):
                    q, phase = divmod(BAR * j + x, 5)
                    if phase not in (0, 3):
                        continue
                    wide = phase == 0 and q % 4 == 0
                    n = (0, 0, 7, 0, 0, 3, 2, 0)[q % 8] if phase == 0 else 0
                    role = "rip" if wide else "half" if phase == 0 else "bark"
                    if phase == 0 and label == "sprint" and q % 4 == 2:
                        role = "tooth"
                    d = 2.41 if wide else 1.2 if phase == 0 else 0.74
                    pat.append((x, 30 + n, min(d, 15.75 - x) if last else d, role))
                    if label == "sprint" and phase == 0 and x not in (4, 12) and turn >= 2:
                        kicks.append(x)
                # The kick stays put while the two hands pass the five to the mouth.
                # Ten bars make two complete trips through the bar line.
                if label == "pursuit" and j < 5:
                    if j == 1:
                        # The throat snaps back between the two slides.
                        for x, n, d, style in [(2.11, 54, 0.84, 2), (7.13, 47, 1.06, 1)]:
                            say(b + x, n, d, 0.97, style=style)
                            yelps.extend(vowels[-3:])
                            bites.extend(lips[-4:])
                            del vowels[-3:]
                            del lips[-4:]
                    for x, _, _, _ in pat:
                        lap, tick = divmod(j * BAR + x, 20)
                        if tick == 8:
                            # Give the four interjections their own mouth
                            # movement. Don't drag the previous vowel forward.
                            say(
                                b + x + 0.045,
                                (49, 52, 47, 49)[lap],
                                (0.89, 1.23, 0.81, 1.43)[lap],
                                0.99,
                                style=2,
                            )
                            yelps.extend(vowels[-3:])
                            bites.extend(lips[-4:])
                            del vowels[-3:]
                            del lips[-4:]
                if label == "pursuit" and 5 <= j < 15:
                    for x, p, d, role in pat:
                        say(b + x, p + 12, min(d, 1.75), 0.95, style=2 if role == "bark" else 0)
                        if role != "bark":
                            hit("collar", b + x, key(p) + "^pm=.28", d, 0.91)
                    pat = []
                if label == "pursuit" and j % 4 == 1:
                    kicks.append(15)
                # Lock the rail to the low string. During the handoff it skips
                # through the two-step with the singer instead.
                if not pat and turn == 0:
                    chain(b + 6, 42, 2, 0.77)
                for x, _, _, role in pat:
                    if role == "rip" or (label == "sprint" and role == "tooth"):
                        tug(b + x, 1.4 if role == "rip" else 0.83, 42 if role == "rip" else 54)
                if turn == 3 and label == "pursuit" and not 5 <= j < 15:
                    for i, x in enumerate((1, 6, 11)):
                        say(b + x, 42 + ANSWER[i], 3.88, style=i)
                if label == "sprint" and turn in (0, 1):
                    if j == 9:
                        hit(
                            "pack",
                            b + 0.21,
                            "B2^mouth=.26>.68>.39>.14>.07^fall=.41>0>-.13>-2.1>-4.92>-6.74",
                            6.28,
                            0.86,
                        )
                    elif j == 8:
                        # On the second chase the pack snaps at the falling pick.
                        howl(b, 45, 2.57, 0.94)
                        howl(b + 7.08, 40, 1.37, 0.92)
                        howl(b + 9.09, 42, 0.77, 0.98)
                    elif j == 13:
                        # The dog catches the upstroke, not the downbeat. Leave
                        # room for the snare, then slide under the falling B.
                        howl(b + 1.17, 55, 2.29, 0.93)
                        hit(
                            "pack",
                            b + 5.36,
                            "C#3^mouth=.17>.37>.82>.56>.12^fall=.18>0>-.41>-1.9>-2.03",
                            4.58,
                            0.89,
                        )
                    else:
                        howl(b, 57 - 2 * turn, 10.12, 0.85)
                    if turn == 0:
                        drag(b, back=j >= 8)
                if label == "sprint":
                    # The mouth answers the sustained howl in the second two bars.
                    if turn == 2:
                        for i, x in enumerate((1, 6, 10)):
                            say(b + x, 54 + ANSWER[i], (2.36, 1.56, 1.41)[i], 0.94, style=i)
                    if turn == 3 and j < 15:
                        say(b, 52, 3.12, 0.89, style=3)
                        say(b + 6, 54, 4.61, 0.92, style=0)
                    if j == 15:
                        fill = False
                        kicks = [0, 6, 10]
                if label == "sprint" and turn == 1:
                    # The crowd gives the three notes back at the end of the howl.
                    for i, x in enumerate(BARK):
                        say(b + x, 54 + ANSWER[i], (0.43, 0.74, 1.67)[i], style=i)
                if label in ("sprint", "pursuit"):
                    # Stop the hand before two and four. Keep the five on the grid.
                    pat = [
                        (x, p, min(d, 0.44 if x % 8 == 3 else 1.53 if x % 8 == 2 else d), role)
                        for x, p, d, role in pat
                    ]
            elif label in ("vault", "vaulted"):
                n = FLOOR[turn]
                high = label == "vaulted"
                pat = [
                    (0, 30 + n, 6.42, "rip"),
                    (7, 30, 0.8, "bark"),
                    (9, 30, 0.9, "bark"),
                    (10, 37 + n, 4.84, "rip"),
                ]
                if high and j >= 8:
                    pat[-1] = (11, 30 + (10, 8, 7, 3)[turn], 4.4, "rip")
                # A second pack answers in contrary motion; save the long
                # falling line for the last four bars.
                if high and 4 <= j < 12:
                    howl(b + 5, (52, 54, 56, 57)[turn], 4.76, 0.92)
                    howl(b + 13, (57, 59, 61, 64)[turn], 2.55, 0.95)
                if high and j >= 12:
                    howl(b, 54 + (3, 2, -2, 0)[turn], 10.12, 0.93)
                    drag(b, back=turn % 2 == 1)
                if turn == 1 and (not high or j < 12):
                    drag(b, wide=True, back=j < 4)
                # Draw breath before the two barks. A short vowel above
                # the first, a lower dragged one after the second.
                call = high and j < 8 and turn != 3
                if call:
                    for x, p, d, s in (
                        [(0, 57, 3.56 if j else 6.8, 0), (7.12, 56, 1.04, 1), (10.08, 52, 2.13, 2)],
                        [(0.16, 59, 3.3, 3), (5.12, 59, 1.16, 1), (9.08, 47, 1.79, 2)],
                        [(0.16, 61, 3.5, 0), (5.24, 59, 1.13, 1), (9.14, 57, 2.14, 2)],
                    )[turn]:
                        say(b + x, p, d, 0.96 if x else 0.9, style=s)
                if turn == 0 and not call:
                    for x, p, d, s in [(0, 57, 6.8, 0), (7, 56, 2.2, 1), (10, 52, 5.6, 2)]:
                        say(b + x, p, d, style=s)
                if turn == 1 and not call:
                    say(b, 59, 11.78, style=3)
                if turn == 2 and not call:
                    for x, p, d, s in [(0, 61, 4.69, 0), (5, 59, 3.41, 1), (9, 57, 6.7, 2)]:
                        say(b + x, p, d, style=s)
                if turn == 3:
                    say(b, 56, 7.36, style=1)
                    say(b + 8, 54, 6.84, style=0)
                kicks = [0, 3, 7, 9, 10 if not high or j < 8 else 11]
                if turn == 3:
                    chain(b + 8, 52, 4, 0.77)
                # The last answer bites through the held chord. Leave a hole
                # so that the returning long F# is the first low note after it.
                if turn == 3 and (high or last):
                    pat = pat[:1]
                    kicks = [0, 3]
                    if high:
                        pat.extend([(7, 30, 0.8, "dead"), (9, 30, 0.81, "dead")])
                # Cut the fifth with the heel of the hand. Throw its upper
                # note back after the snare, then answer higher on the repeat.
                pat[0] = (0, 30 + n, 2.74, "rip")
                kicks.remove(3)
                if turn != 3 or not high:
                    pat.append((5, 37 + n, 1.43, "half"))
                    kicks.append(5)
                if high and j >= 8 and turn != 3:
                    pat[3] = (10, 30 + (10, 8, 7, 3)[turn], 0.79, "bark")
                    kicks.remove(11)
                    kicks.append(10)
                elif len(pat) >= 4 and pat[3][0] == 10:
                    pat[3] = (10, 37 + n, 0.85, "half")
                if turn != 3:
                    if high and j >= 8:
                        pat.append((13, 30 + (10, 8, 7, 3)[turn], 2.52, "rip"))
                    else:
                        pat.append((13, 37 + n, 2.46, "rip"))
                    kicks.append(13)
                if high and j < 8 and turn != 3:
                    # The heel takes the extra step before the slide.
                    pat = [note for note in pat if note[0] != 10]
                    if turn in (0, 2):
                        # The link hits low and rattles down the board.
                        hit(
                            "chain",
                            b + 10.49,
                            key(37 if not turn else 33) + "^slack=.88>.31>.04",
                            0.57,
                            0.77,
                        )
                        hand = "fence" if not turn else "wire"
                        hit(
                            hand,
                            b + 10.24,
                            key(37 if not turn else 33)
                            + "^pm=.19^up^loose=-.29>.08>0>-.52>-2.06>-4.87",
                            0.79,
                            0.98,
                        )
                if high and turn == 3:
                    # Throw the end of the slide up over the departing pack.
                    loose(b + 13, (64, 68, 69, 57)[j // 4], j in (7, 11), 2.34)
                for x in (4, 12):
                    breaths.extend(
                        [(b + x - 1.6, 0), (b + x - 0.62, 1), (b + x + 0.08, 1), (b + x + 0.94, 0)]
                    )
            elif label == "switchback":
                # No kick under the high harmonics. The two-step catches back up at ten.
                for x in (0, 2, 3, 5, 7, 8, 10, 13, 15):
                    if (j + x) % 7 == 2:
                        continue
                    n = (12, 15, 14, 10)[turn] if x in (5, 13) else 0
                    pat.append(
                        (x, 30 + n, 0.76, "tooth" if n else "dead" if x in (3, 8) else "bark")
                    )
                kicks = [0, 2, 10, 15]
                if turn in (0, 2):
                    say(b + 6, 42 + (7 if turn else 0), 6.48, style=3)
                # Pull the row of high pinches up to a scream. On the fourth
                # turn the chain has to play the two low barks on its own.
                if 4 <= j < 12:
                    for x, p, _, role in pat:
                        if role == "tooth":
                            tug(b + x, 0.74 + 0.18 * (j - 4), p)
                elif j >= 12:
                    pat = [e for e in pat if e[0] not in (7, 8, 10)]
                    for x in (7, 9):
                        chain(b + x, 42 if x == 7 else 49, 1.11, 0.95)
                    kicks = [0, 2, 7, 9, 15]
                elif turn == 1:
                    chain(b + 8, 45, 2, 0.72)
                for x in (5, 13):
                    if (x == 5 and j >= 12) or not any(v[0] == x for v in pat):
                        continue
                    pat = [v for v in pat if v[0] != x + 2]
                    right = (x == 13) != (turn >= 2)
                    loose(b + x + 1, (57, 56, 52, 54)[turn] + (12 if x == 13 else 0), right, 1.59)
            elif label == "corner":
                for i, x in enumerate(RIP[: 3 - j // 3]):
                    pat.append((x, 30 + 3 * int(j % 2 == 1), 3.61 if i == 0 else 0.81, "half"))
                if j < 4:
                    if j % 2:
                        say(b + 11, 40 if j == 1 else 37, 4.32, style=3)
                    else:
                        say(b + 11, 52, 3.88, style=2)
                if j >= 4:
                    tug(b, 1.1 + (0.31 * (j - 4)), 42)
                    chain(b + 6, 42, 4, 0.75)
                kicks = [0, 7] if j < 4 else [0]
            elif label == "corridor":
                # From across the fence to right beside the mic.
                for i, x in enumerate((0, 7, 9)):
                    if i > 0 and (j < 3 or last):
                        continue
                    chain(b + x, 42 + (0, 7, 12)[i], 2.83 if not i else 1.39, 0.6 + 0.025 * j)
                if turn in (1, 3):
                    howl(b, 54 + (3 if turn == 1 else -2), 6 if last else 10.12, 0.59 + 0.024 * j)
                    if j < 8:
                        drag(b, back=j < 4)
                if 4 <= j < bars - 1:
                    for i, x in enumerate(BARK):
                        say(b + x, 42 + ANSWER[i], (1.59, 0.74, 1.67)[i], 0.68, style=i)
                if j >= 8:
                    for x in range(0, 16, 2 if j < 10 else 1):
                        if last and x >= 6:
                            break
                        hit(
                            "snap",
                            b + x,
                            "g" if j == 8 else "s2",
                            0.53,
                            0.45 + (j - 8) * 0.1 + 0.01 * x,
                        )
                continue
            elif label == "pack":
                # Augmentation: hook and response now take two bars, not one.
                if j % 2 == 0:
                    pat = [(0, 30, 9.67, "rip"), (14, 30, 1.66, "bark")]
                    kicks = [0, 14]
                    if j in (2, 6, 10):
                        howl(b + 9.13, 57, 3.62, 0.87)
                    if j >= 8:
                        say(b, 42, 10.8, style=3)
                else:
                    pat = [(2, 30, 1.59, "bark")]
                    kicks = [2, 6, 10, 12]
                    for i, x in enumerate((6, 10, 12)):
                        howl(b + x, 54 + ANSWER[i], (3.2, 1.74, 3.61)[i], 0.96)
                        pat.append((x, 42 + ANSWER[i], (3.2, 1.74, 3.61)[i], "lead"))
                    # The metal stops. Trade the long answer for two short
                    # ones, left guitar below the voice and right above.
                    if j in (5, 7, 13, 15):
                        pat = pat[:1]
                        for x, n in zip((5, 9, 13), (52, 56, 57), strict=True):
                            pat.append((x, n, 1.79, "lead"))
                        kicks = [2, 5, 9, 13]
                    if j in (9, 11, 13, 15):
                        for i, x in enumerate((3, 7, 11)):
                            say(b + x, 66 + ANSWER[i], 1.61, 0.78, style=i)
                    if j == 15:
                        pat = pat[:1]
                        loose(b + 5, 52, False, 1.7)
                        loose(b + 9, 56, True, 1.68)
                        loose(b + 13, 57, False, 1.82)
                # The chain catches: three blows a dotted eighth apart, a hole
                # for the snare, two short pulls and the long low A.
                if j in (2, 4, 6, 8, 10, 12):
                    root = 30 if j != 10 else 28
                    pat = [
                        (0, root, 2.78 if j != 12 else 2.14, "rip"),
                        (3, root, 1.13 if j % 4 == 2 else 0.77, "bark"),
                        (6, root + 1, 1.67, "rip" if j % 4 == 2 else "half"),
                    ]
                    if j < 12:
                        pat.extend(
                            [
                                (10, root, 0.71, "bark"),
                                (11.5, root, 0.68, "bark"),
                                (14, 33, 3.57 if j % 4 == 2 else 2.68, "rip"),
                            ]
                        )
                    kicks = [x for x, *_ in pat]
                elif j in (3, 7, 11):
                    pat = [
                        (2, 30, 0.93, "bark"),
                        (6, 33, 1.27, "half"),
                        (10, 32, 0.83, "bark"),
                        (12, 28, 3.52, "rip"),
                    ]
                if j % 2 == 0:
                    for x, n, length, pressure in (
                        [(0, 30, 6.78, 0.95), (14, 30, 1.14, 0.49)]
                        if j in (0, 14)
                        else [
                            (0, root, 2.38, 0.93),
                            (3, root, 1.06, 0.46),
                            (6, root + 1, 1.56, 0.81),
                        ]
                        + (
                            [(10, root, 0.93, 0.53), (11.5, root, 0.93, 0.61), (14, 33, 2.55, 0.98)]
                            if j < 12
                            else []
                        )
                    ):
                        hit(
                            "winch",
                            b + x + 0.064,
                            key(n) + "^tear=.21>1>.72>.28>.08^slip=.63>0>0>-.11>-1.91",
                            length,
                            pressure,
                        )
                elif j in (3, 7, 11):
                    for x, n, length in [
                        (2, 30, 1.16),
                        (6, 33, 1.51),
                        (10, 32, 1.02),
                        (12, 28, 2.27),
                    ]:
                        hit(
                            "winch",
                            b + x + 0.06,
                            key(n) + "^tear=.8>.21>.41>1>.04^slip=-.4>0>0>-.12>-3",
                            length,
                            0.87,
                        )
            if label == "sprint" and 10 <= j < 15:
                # Four breaths of twenty. A and G sharp follow the open F sharp,
                # then slip down through E before the last bare clicks.
                line = (30, 30, 33, 32, 33, 30, 28, 30, 32, 33, 37, 35, 28, 30, 33, 30)
                shaped = []
                for x, p, d, style in pat:
                    lap, step = divmod(j * BAR + x - 160, 5)
                    root = line[lap]
                    if step:
                        style = "dead" if lap % 4 == 0 or lap in (1, 2, 3, 14) else "bark"
                        d = 0.35 if style == "dead" else 0.64
                    elif lap % 4 == 0:
                        d = 4.49
                    elif lap in (1, 2, 3, 14):
                        style = "stop"
                        d = 0.59
                    else:
                        d = (1.98, 0.72, 1.64)[lap % 4 - 1]
                        style = "half"
                    shaped.append((x, root, d, style))
                pat = shaped
            for x, p, d, style in pat:
                chord(b + x, p, d, style, x == 0 or style == "rip")
            if label == "yard" and last:
                for x in kicks:
                    hit("heel", b + x, "k", 0.66, 0.97)
                hit("snap", b + 4, "s", 0.75, 0.95)
            else:
                kit(b, j, kicks, label, fill)

    # At the switchback the bass steals the last three syllables.
    # Count the missing downbeat on the chain. Return on the offbeat.
    turns = [START["switchback"] + j * BAR for j in (4, 6, 8, 10)]
    for idx, top in enumerate(turns):
        for voice in ("collar", "fence", "wire"):
            events[voice] = [
                note for note in events[voice] if not top + 10.7 <= note[0] < top + 25.6
            ]
        pitches = (45, 40, 30) if not idx % 2 else (47, 42, 28)
        for x, n, d in zip((11, 13, 14), pitches, (1.32, 0.67, 0.54), strict=True):
            hit("collar", top + x + 0.024, key(n) + "^pm=.12^pop=.94", d, 0.99)
        for x, root, d in (
            (18, 30, 1.37),
            (21, pitches[0] - 12, 0.73),
            (23, pitches[1] - 12, 1.43),
        ):
            for i, hand in enumerate(("fence", "wire")):
                # The second dog breaks the unison and skids past the snare.
                if idx % 2 and i and x in (21, 23):
                    if x == 21:
                        hit(
                            hand,
                            top + 21.27,
                            ("B4" if idx == 1 else "F#4")
                            + "^pm=.04^up^ph^loose=-2.3>0>.6>0>-1>-4.4>-7",
                            3.48,
                            0.98,
                        )
                    continue
                word = key(root) + "," + key(root + (12 if i else 7))
                word += "^pm=.86^up=1" if x == 21 else "^pm=.18^up=0"
                if x == 23:
                    word += "^tug=0>0>.46>-.15>-1.76"
                hit(hand, top + x + 0.018 + 0.036 * i, word, d - 0.03 * i, 0.985)
            hit("collar", top + x + 0.026, key(root) + "^pm=.37", d, 0.955)

    tracks = []

    # Two bare knocks at the bars. The dog hits the door before the hinges give.
    threshold = START["vaulted"]
    late = {"fence", "wire", "collar", "throat", "plate", "winch", "rasp", "latch", "hinge"}

    def doorway(name, notes):
        for t, word, length, vel in notes:
            x = t - threshold
            if -12.4 <= x < 0 and name in {"shower", "dust", "scatter"}:
                continue
            if -3.1 <= x < 0 and name in {"wire", "fence", "collar", "rasp"}:
                continue
            if 0 <= x < 0.25:
                if name in {"dust", "ratchet"}:
                    continue
                if name == "ram":
                    # Beater first. Retune the rebound to the root of the fifth.
                    yield t, word, 0.57, vel
                    yield t + 0.94, "F#1^thud=13>2.8>.2>0>-.23", 1.26, 0.99
                    continue
                if name == "shower":
                    t += 0.96
                if name in late:
                    t += 0.93
                    length = max(0.45, length - 0.93)
            # The C sharp catches short. A round kick speaks under each bark.
            if 5 <= x < 5.25 and name in {"collar", "plate", "ram", "fence", "wire"}:
                length = min(length, 0.69)
            if 7 <= x < 7.25 and name == "ram":
                t -= 0.068
                word = "F#1^thud=14>3>.71>0>-.16"
                length = 0.76
                vel = 0.99
            yield t, word, length, vel

    def part(name, patch, gain, pan=0, **kwargs):
        tracks.append(
            {
                "name": name,
                "patch": patch,
                "score": score(doorway(name, events.pop(name))),
                "pan": pan,
                "gain": f"{gain}dB",
                **kwargs,
            }
        )

    # A scraped attack, then close the hand behind the pick. Time the
    # choke to the actual length of each player's stroke after the amp.
    choke = {}
    for hand in ("fence", "wire"):
        stops = [(0, 0)]
        for when, word, length, force in sorted(events[hand]):
            if START["corner"] <= when < START["pack"]:
                continue
            if hand == "fence" and ("," in word or word.split("^")[0].endswith("1")):
                if START["sprint"] + 208 <= when < START["sprint"] + 209:
                    # Pull the A up to the C sharp, snag, then scrape back down.
                    hit(
                        "rasp",
                        when,
                        "A1^scrape=1>.45>.67>.88>.57>.29>.72>.42>.14"
                        "^skid=9>.2>0>1.1>4>4>2.8>0>-1.4",
                        6.44,
                        force,
                    )
                else:
                    hit(
                        "rasp",
                        when,
                        word.split("^")[0].split(",")[0]
                        + "^scrape=1>.61>.25>.13>.08^skid=9>.8>0>-.38>-1.2",
                        min(0.94, length * 0.68),
                        force,
                    )
            cut = when + length
            stops.extend(
                [
                    (when, 0),
                    (when + 0.13, -0.26),
                    (when + min(0.59, length * 0.58), 0.28),
                    (cut - min(0.31, length * 0.16), 0.31),
                    (cut, 1),
                    (cut + 0.018, 0),
                ]
            )
        choke[hand] = lane(stops)
    # Carry the mass of the drop under the opening call and the return.
    # The moving part is not another bass player: its notes stop for
    # the kick and snare, and it stays out of the two empty passages.
    for section, bars in FORM:
        if section in ("corner", "corridor", "pack", "sprint"):
            continue
        wide = section in ("vault", "vaulted")
        for j in range(bars):
            pos = START[section] + j * BAR
            back = section == "yard" and j >= 4
            bottom = 30 + FLOOR[j % 4] if wide else (33 if back else 30)
            last = section == "yard" and j == bars - 1
            for x in () if last else (4, 12):
                hit(
                    "scatter",
                    pos + x + 0.182,
                    "D3^sift=.68>1>.73>.33>.09",
                    1.31,
                    0.73 + 0.053 * (j % 4),
                )
            if last:
                continue
            for x in (0, 4, 8, 12):
                hit(
                    "shower",
                    pos + x + 0.068,
                    "c" if x == 0 and j % 4 == 0 else "oh" if x == 8 else "h",
                    1.44,
                    0.71 if x == 0 else 0.56,
                )
            if wide:
                pulls = [
                    (0, bottom, 3.16),
                    (5, bottom + 7, 1.37),
                    (7, 30, 1.49),
                    (9, 30, 1.95),
                    (13, bottom, 2.61),
                ]
                if j % 4 == 3:
                    pulls = pulls[:1]
            elif section in ("gate", "fang", "yard"):
                pulls = [(0, bottom, 5.34), (7, bottom, 1.16), (9, bottom, 1.18)]
            elif section == "pursuit":
                pulls = [(x, 30, 1.95) for x in range((-j * BAR) % 5, BAR, 5)]
            else:
                pulls = [(0, 30, 2.63), (3, 30, 0.87), (7, 30, 1.42), (10, 30, 1.31)]
            for x, n, length in pulls:
                if section == "vaulted" and j < 8 and j % 4 != 3 and (j or x):
                    length = {0: 2.67, 5: 1.19, 7: 0.62, 9: 0.53, 13: 2.09}[x]
                if x + length > 15.78:
                    length = 15.78 - x
                if length < 0.4:
                    continue
                pitch = key(n)
                hit(
                    "plate",
                    pos + x + 0.024,
                    pitch + "^warp=.94>.69>.11>.39>.56^droop=.52>0>0>-.13>-.74",
                    length,
                    0.84,
                )
                if x == 0 or (x in (7, 9, 13) and (j % 2 == 0 or wide)):
                    hit(
                        "winch",
                        pos + x + 0.058,
                        pitch + "^tear=.17>.91>.62>.21>.04^slip=.49>0>0>-.16>-1.21",
                        length * 0.9,
                        0.79 if x else 0.98,
                    )
            for side, name in enumerate(("latch", "hinge")):
                for x in (0, 7, 13) if wide and j % 4 != 3 else (0,):
                    n = bottom if x != 7 else 30
                    length = (
                        (2.8 if x == 0 else 2.41)
                        if wide
                        else 5.69
                        if section != "pursuit"
                        else 3.01
                    )
                    if section == "vaulted" and j < 8 and j % 4 != 3 and (j or x):
                        if x == 7:
                            continue
                        length = 2.46 if not x else 1.58
                    curve = "-.27>.06>0>-.06>-.08>-.23" if side else ".42>-.12>.04>.09>-.17>-.79"
                    hit(
                        name,
                        pos + x + 0.102 + side * 0.064,
                        key(n) + f"^bend={curve}^tear=.88>.31>.51>.69>.48>.08",
                        length,
                        0.89,
                    )
            if section in ("vaulted", "pursuit", "vault") and not (wide and j % 4 == 3):
                for x in (0, 1, 2, 5, 6, 7, 8, 9, 10, 13, 14, 15):
                    if (
                        section == "vaulted"
                        and j < 8
                        and x not in (0, 1, 2, 5, 7, 9, 10, 13, 14, 15)
                    ):
                        continue
                    if section == "pursuit" and 5 <= j < 15 and (j * BAR + x) % 5 in (0, 3):
                        continue
                    hit(
                        "ratchet",
                        pos + x + 0.084,
                        key(bottom if x < 7 else 30)
                        + "^pressure=.74>.33>.11>.04^turn=2.36>.19>0>-.06>-.45",
                        0.71,
                        (0.84, 0.38, 0.53, 0.72)[x % 4],
                    )
    hall = START["corridor"]
    door = START["pack"]
    for i, name in enumerate(("fence", "wire")):
        part(name, pickup(i), -21.3, 0.93 if i else -0.93, fx=cab(i), out="pound")
    part(
        "collar",
        "m8-bass",
        -1,
        fx=[
            "hp cutoff=34",
            "filter kind=peak cutoff=94 q=1.2 gain=5dB",
            "lp cutoff=3100",
            {"type": "pump", "on": "heel.k", "depth": "-4dB", "attack": "1.2ms", "release": "67ms"},
        ],
    )

    def accents(points, target, stride):
        # Keep the old curve. Add the difference for each bark and
        # release it before the next note, including the close pair.
        result = [(0, 0)]
        for j, (t, value) in enumerate(target):
            a, left = max(p for p in points if p[0] < t)
            b, right = min(p for p in points if p[0] > t)
            old = left + (right - left) * (t - a) / (b - a)
            if not j % stride:
                result.append((t - 0.08, 0))
            result.append((t, value - old))
            if (j + 1) % stride == 0:
                result.append((t + 0.17, 0))
        assert all(x[0] < y[0] for x, y in itertools.pairwise(result))
        return lane(result)

    def together(src, extra, start, amount):
        param = mod("auto." + src, start, amount)
        param["mod"].append({"src": "auto." + extra, "amount": amount})
        return param

    part(
        "throat",
        larynx(),
        -12,
        auto={
            "phrase": lane(sorted(vowels)),
            "lips": lane(sorted(lips)),
            "breath": lane(breaths),
            "yelp": accents(vowels, yelps, 3),
            "bite": accents(lips, bites, 4),
        },
        fx=[
            {
                "type": "talkbox",
                "kind": "banshee",
                "vowel": together("phrase", "yelp", 0, 1),
                "jaw": together("lips", "bite", 0, 1),
                "drive": together("lips", "bite", 0.16, 0.66),
                "spread": 0.54,
                "tube": 0.77,
                "mix": 0.85,
            },
            "hp cutoff=112",
            "filter kind=peak cutoff=390 q=1.25 gain=-3.5dB",
            "lp cutoff=6600",
            {"type": "gain", "gain": mod("auto.breath", "0dB", -8)},
        ],
        sends={"passage": "-10dB"},
    )
    part(
        "pack",
        gang(),
        -10,
        auto={"breath": lane(breaths)},
        fx=[
            "hp cutoff=130",
            "compressor threshold=-25dB ratio=4 attack=14ms release=74ms makeup=3dB",
            "tape drive=.44 warmth=.55",
            {"type": "gain", "gain": mod("auto.breath", "0dB", -6)},
        ],
        sends={"passage": "-7dB"},
    )
    part("chain", links(), -11, fx=["hp cutoff=190", "lp cutoff=8700"], sends={"passage": "-8dB"})

    def race():
        return {
            "run": lane(
                [
                    (0, 0),
                    (START["pursuit"] - 0.6, 0),
                    (START["pursuit"], 1),
                    (START["vault"] - 1, 1),
                    (START["vault"], 0),
                    (START["sprint"] - 0.6, 0),
                    (START["sprint"], 1),
                    (START["vaulted"] - 1, 1),
                    (START["vaulted"], 0),
                ]
            )
        }

    part(
        "heel",
        "prog-kit",
        2.4,
        auto=race(),
        fx=[
            "transient attack=3 sustain=-1",
            "filter kind=peak cutoff=320 q=.92 gain=-3dB",
            {
                "type": "filter",
                "kind": "peak",
                "cutoff": 91,
                "q": 1.31,
                "gain": mod("auto.run", "0dB", 2.6),
            },
            {"type": "gain", "gain": mod("auto.run", "0dB", 1.52)},
        ],
    )
    part(
        "snap",
        "break-kit",
        1.8,
        # Keep the first chase flat here. The kick has the low boost.
        # In the sprint one contour drives 201 Hz and both level stages.
        auto={},
        fx=[
            "hp cutoff=110",
            "filter kind=peak cutoff=365 q=1 gain=-4dB",
            "filter kind=peak cutoff=187 q=1 gain=3.5dB",
            "transient attack=4 sustain=-1",
            {
                "type": "filter",
                "kind": "peak",
                "cutoff": 201,
                "q": 1.25,
                "gain": mod("auto.run", "0dB", 4.2),
            },
            {"type": "gain", "gain": mod("auto.run", "0dB", 3.3)},
        ],
        sends={"smash": "-5dB"},
    )
    part("dust", "break-kit", -6, fx=["hp cutoff=490"], sends={"smash": "-9dB"})
    # The free end of the chain rings at the pitch of the answer.
    end = links()
    end["synth"]["layers"][0]["scrap"].update(size=0.42, spread=0.44, grit=0.31)
    end["synth"]["layers"].extend(
        [
            {"wave": "sine", "ratio": 3.07, "name": "link", "audible": False},
            {"wave": "sine", "pm": [{"from": "link", "depth": mod("expr.slack", 0.27, 2.14)}]},
            {"wave": "triangle", "ratio": 2.003, "level": "-9dB"},
        ]
    )
    end["synth"]["pitch"] = mod("expr.slide", 0, 1)
    end["synth"]["amp"] = "a=.4ms d=29ms s=.42 r=26ms"
    part(
        "drag",
        end,
        -8.5,
        0.21,
        fx=["hp cutoff=260", "tape drive=.56", "lp cutoff=6760"],
        sends={"passage": "-10dB"},
    )
    part(
        "tag",
        {"extends": "m8-bass layers.0.buzz=0.2+expr.snap*0.62"},
        1.8,
        fx=["hp cutoff=37", "filter kind=peak cutoff=820 q=.85 gain=5.4dB", "lp cutoff=4300"],
    )
    # A second skin under four. Spread the three barks over three bars,
    # settle on F# and open the snare a little more each time round.
    for j in range(16):
        t = START["sprint"] + j * BAR + 12.17
        turn = j % 4
        note = 54 + (ANSWER + (0,))[turn]
        pull = "2.4>.53>.11>0>0>-.07" if turn != 3 else "4>.89>.17>0>0>-.19"
        hit(
            "skin",
            t,
            key(note) + f"^bend={pull}^rim={int(turn == 3)}",
            0.89 + 0.095 * (j // 4),
            0.84 + 0.033 * (j // 4),
        )
    drum = {
        "play": {"gate": 1},
        "synth": {
            "layers": [
                {"wave": "sine"},
                {"wave": "sine", "ratio": 1.587, "level": mod("expr.rim", "-14dB", 4)},
                {"wave": "sine", "ratio": 2.14, "level": "-18dB"},
            ],
            "pitch": mod("expr.bend", 0, 1),
            "amp": "a=6ms d=59ms s=.58 r=17ms",
        },
    }
    part("skin", drum, -10.8, fx=["hp cutoff=119", "lp cutoff=735"])
    # Follow the kick into the floor. A brief pitch dive under the beater,
    # then a longer vibrating plate between the short guitar strokes.
    ram = {
        "play": {"gate": 1},
        "synth": {
            "layers": [{"wave": "sine"}, {"wave": "triangle", "ratio": 2.02, "level": "-8dB"}],
            "pitch": mod("expr.thud", 0, 1),
            "amp": "a=.4ms d=58ms s=.36 r=51ms",
        },
    }
    part("ram", ram, -8.7, fx=["tape drive=.36", "hp cutoff=39", "lp cutoff=280"])
    for j in range(16):
        start = door + j * BAR
        if j % 2 == 0:
            for x, n, length in [(0, 28 if j == 10 else 30, 7.09), (9.9, 30, 3.53), (14, 33, 2.92)]:
                if j in (12, 14) and x:
                    continue
                hit(
                    "plate",
                    start + x,
                    key(n) + "^warp=.83>.32>.13>.41>.62^droop=.26>0>0>-.11>-.7",
                    length,
                    0.94,
                )
        else:
            for x, n, length in [(2, 30, 3.27), (6, 33, 2.83), (10, 32, 1.44), (12, 28, 2.91)]:
                if j == 15 and x > 6:
                    continue
                hit(
                    "plate",
                    start + x,
                    key(n) + "^warp=.14>.7>.52>.23>.11^droop=-.54>0>.12>0>-.33",
                    length,
                    0.91,
                )
    plate = {
        "play": {"gate": 1},
        "synth": {
            "layers": [
                {"wave": "sine", "name": "core"},
                {"wave": "triangle", "ratio": 1.008, "level": "-6dB"},
                {
                    "wave": "saw",
                    "ratio": 2.007,
                    "level": "-10dB",
                    "pm": [{"from": "core", "depth": mod("expr.warp", 0.34, 2.77)}],
                },
            ],
            "pitch": mod("expr.droop", 0, 1),
            "amp": "a=18ms d=125ms s=.79 r=84ms",
            "filters": [{"kind": "lp", "cutoff": mod("expr.warp", 140, 2.6), "q": 0.88}],
        },
    }
    part(
        "plate",
        plate,
        -8.9,
        fx=[
            "tape drive=.6 warmth=.74",
            "hp cutoff=37",
            "lp cutoff=880",
            {"type": "pump", "on": "heel.k", "depth": "-5dB", "attack": "1ms", "release": "84ms"},
        ],
    )
    # A toothed wheel under load. The tension sweeps the synced saw and
    # shoves the sine through its own second harmonic. Stop with the pick.
    winch = {
        "play": {"gate": 1},
        "synth": {
            "layers": [
                {"wave": "sine", "name": "axle", "level": "-5dB"},
                {"wave": "saw", "sync": "axle", "semi": mod("expr.tear", 4, 22), "level": "-6dB"},
                {
                    "wave": "sine",
                    "ratio": 2,
                    "pm": [{"from": "axle", "depth": mod("expr.tear", 0.8, 6.3)}],
                },
                {
                    "wave": "pulse",
                    "width": mod("expr.tear", 0.44, -0.36),
                    "ratio": 1.005,
                    "level": "-9dB",
                },
            ],
            "pitch": mod("expr.slip", 0, 1),
            "amp": "a=1ms d=48ms s=.68 r=6ms",
            "filters": [{"kind": "lp", "cutoff": mod("expr.tear", 380, 3.62), "q": 1.24}],
        },
    }
    part(
        "winch",
        winch,
        -8.3,
        fx=[
            "hp cutoff=66",
            "tape drive=.85 warmth=.34",
            "filter kind=peak cutoff=311 q=1.17 gain=-5dB",
            "filter kind=peak cutoff=1450 q=.86 gain=4dB",
            "lp cutoff=4700",
            {"type": "pump", "on": "heel.k", "depth": "-3dB", "attack": "1.3ms", "release": "48ms"},
        ],
    )
    # Under the three high replies, pull the open E down a fifth.
    # Cut the cabinet before the next pair of low hits.
    leap = START["pack"] + 13 * BAR
    hit("drop", leap + 6.86, "E4^loose=-.42>0>.34>.11>-.46^pm=.06^up", 0.76, 0.94)
    hit("drop", leap + 10.86, "A3^loose=1.48>.29>0>-.08>-.26^pm=.12", 1.71, 0.99)
    # One picked string runs across three teeth of the five. Drop out
    # for a complete four-bar lap before the answer bends back down.
    release = []
    for offset, n, span, path in [
        (0, 42, 14.49, "-.61>.11>0>.07>0>1.08>2.96"),
        (20, 45, 9.15, ".16>0>-.37>-1.02>-1.17"),
        (40, 44, 14.37, "-.22>0>-.13>-.31>-2.03>-6.1>-10.01"),
        # E twice, then the thumb drags the low string back up to F sharp.
        (130, 40, 4.04, ".52>0>-.11>-1.04>-4.17"),
        (135, 40, 1.13, "-.34>.18>0>-.63"),
        (137, 35, 2.46, ".16>0>-1.04>-4.94"),
        (145, 35, 8.53, ".24>.06>0>-.17>-1.84>-4.91>-6.93>-9.91"),
    ]:
        t = START["sprint"] + offset + 0.18
        hand = ".034" if offset < 135 else ".52^up" if offset in (135, 150) else ".24"
        hit("drop", t, key(n) + f"^loose={path}^pm={hand}", span, 0.99)
        release.extend(
            [(t - 0.28, 1), (t - 0.04, -0.053), (t + span - 0.51, -0.058), (t + span + 0.52, 1)]
        )
    mute = lane(
        [
            (0, 1),
            (leap + 6.14, 1),
            (leap + 6.22, 0),
            (leap + 7.53, 0),
            (leap + 7.92, 1),
            (leap + 10.26, 1),
            (leap + 10.37, 0),
            (leap + 12.19, 0),
            (leap + 12.91, 1),
            *release,
        ]
    )
    part(
        "drop",
        pickup(True),
        -18.7,
        -0.12,
        auto={"cut": mute},
        fx=[
            *cab(True),
            "hp cutoff=199",
            "lp cutoff=5100",
            {"type": "gain", "gain": mod("auto.cut", "0dB", -90)},
        ],
    )
    shell = {
        "play": {"gate": 1},
        "synth": {
            "layers": [
                {"wave": "sine", "level": "-4dB"},
                {"wave": "sine", "ratio": 1.64, "level": "-10dB"},
                {"wave": "triangle", "ratio": 2.36, "level": "-13dB"},
                {"type": "noise", "color": "white", "level": mod("expr.wire", "-14dB", 16)},
            ],
            "pitch": mod("expr.buckle", 0, 1),
            "amp": "a=.51ms d=71ms s=.19 r=56ms",
            "filters": [{"kind": "lp", "cutoff": mod("expr.wire", 1100, 2.85), "q": 0.78}],
        },
    }
    part(
        "shell",
        shell,
        -4.6,
        fx=["hp cutoff=132", "filter kind=peak cutoff=210 q=.9 gain=3dB", "tape drive=.52"],
        sends={"smash": "-7dB", "walls": "1dB"},
    )
    rasp = {
        "play": {"gate": 1},
        "synth": {
            "layers": [
                {"wave": "triangle", "level": "-5dB"},
                {"wave": "saw", "ratio": 2.008, "level": "-11dB"},
                {"type": "noise", "color": "pink", "level": mod("expr.scrape", "-24dB", 26)},
            ],
            "pitch": mod("expr.skid", 0, 1),
            "amp": "a=.36ms d=35ms s=.22 r=8ms",
            "filters": [{"kind": "lp", "cutoff": mod("expr.scrape", 470, 3.2), "q": 1.47}],
        },
    }
    part(
        "rasp",
        rasp,
        -14.3,
        0.15,
        fx=[
            "hp cutoff=115",
            "tape drive=.78",
            "filter kind=peak cutoff=1420 q=1.5 gain=5dB",
            "lp cutoff=4200",
        ],
    )
    # The two sides of the gate flex out of tune as the chain tightens.
    # Leave a hanging scrape between the strokes, not another pair of picks.
    for side, name in enumerate(("latch", "hinge")):
        for j in range(32):
            if j in (12, 13, 15):
                continue
            turn = j % 4
            start = door + j * BAR
            for x, n, length in (
                [(0, 30, 8.32), (10, 30, 2.41), (14, 33, 2.72)]
                if j % 2 == 0
                else [(2, 30, 2.3), (6, 33, 2.91), (10, 32, 1.42), (12, 28, 2.99)]
            ):
                if j == 14 and x > 0:
                    continue
                if j >= 16:
                    if x != 2 * (j % 2):
                        continue
                    n = 30 + (0, 0, 1, -2)[turn]
                    length = 11.7 if turn != 3 else 6.6
                bend = "-.53>.05>0>-.14>-.05>-.36" if side else ".36>-.17>.03>.11>-.21>-.91"
                hit(
                    name,
                    start + x + 0.092 + 0.084 * side,
                    key(n) + f"^bend={bend}^tear=.94>.21>.49>.76>.54>.03",
                    length,
                    0.87 - 0.05 * side,
                )
        iron = {
            "play": {"gate": 1},
            "synth": {
                "layers": [
                    {"wave": "saw", "name": "chain", "unison": 3, "detune": 0.23, "spread": 0.67},
                    {
                        "wave": "pulse",
                        "ratio": 1.497 if side else 1.505,
                        "width": mod("expr.tear", 0.21, 0.27),
                        "level": "-3dB",
                    },
                    {"type": "noise", "color": "pink", "level": mod("expr.tear", "-24dB", 18)},
                ],
                "amp": "a=6ms d=73ms s=.58 r=103ms",
                "pitch": mod("expr.bend", 0, 1),
                "filters": [{"kind": "lp", "cutoff": mod("expr.tear", 1170, 2.38), "q": 0.72}],
            },
        }
        part(
            name,
            iron,
            -12.7,
            0.97 if side else -0.97,
            fx=[
                "hp cutoff=115",
                "tape drive=.88 warmth=.33",
                "filter kind=peak cutoff=365 q=.72 gain=2dB",
                "filter kind=peak cutoff=1100 q=.68 gain=3dB",
                "lp cutoff=7900",
                "reverb kind=room decay=.58s mix=.23 early=.8",
            ],
            sends={"walls": "-6dB"},
        )
    for j in range(32):
        if j in (13, 14, 15):
            continue
        for x in [0, 4, 8, 12] if j < 16 else [0, 4, 8, 10, 12, 14]:
            hit(
                "shower",
                door + j * BAR + x + 0.054,
                "c" if x == 0 and j % 2 == 0 else "oh" if x % 4 == 0 else "h",
                1.31,
                0.92 if x == 0 else 0.74,
            )
    part(
        "shower",
        "prog-kit",
        -7.2,
        0.32,
        fx=["hp cutoff=1200", "tape drive=.4 warmth=.34"],
        sends={"walls": "-7dB"},
    )
    # Open out the wires slightly behind the strike. Let them rattle
    # across the short rests, not the break before the last slide.
    for j in range(32):
        for x in [8] if j < 16 else [4, 12]:
            hit(
                "scatter",
                door + j * BAR + x + 0.173,
                "D3^sift=.73>1>.67>.32>.11",
                1.82 if j < 16 else 1.31,
                0.83 + 0.04 * (j % 4),
            )
    scatter = {
        "play": {"gate": 1},
        "synth": {
            "layers": [
                {"type": "noise", "color": "white"},
                {"type": "noise", "color": "pink", "level": "-4dB"},
            ],
            "filters": [{"kind": "lp", "cutoff": mod("expr.sift", 1800, 2.3), "q": 0.81}],
            "amp": "a=.3ms d=76ms s=.17 r=93ms",
        },
    }
    part(
        "scatter",
        scatter,
        0.2,
        fx=[
            "hp cutoff=440",
            "filter kind=peak cutoff=1630 q=.96 gain=6dB",
            "reverb kind=plate decay=.69s mix=.39 predelay=11ms",
        ],
        sends={"walls": "-2dB"},
    )
    # The motor catches the slack between hits. Start behind the teeth,
    # run up to speed, break the circuit, then cut back in under the five.
    for j in range(32):
        if j in (12, 13, 14, 15, 31):
            continue
        for x in range(16):
            if x in ((7, 8, 9) if j < 16 else (3, 4, 11, 12)):
                continue
            load = (0.95, 0.37, 0.61, 0.83, 0.32, 0.66, 0.98, 0.24)[x % 8]
            speed = 1 if j >= 16 else 0.63 + 0.035 * j
            pitch = 30 + ((0, 0, 0, 3)[j % 4] if j < 16 else (0, 0, 1, -2)[j % 4])
            if j < 16 and x >= 10:
                pitch = 33 if j % 2 == 0 else 28
            hit(
                "ratchet",
                door + j * BAR + x + 0.082,
                key(pitch) + "^pressure=.89>.32>.11>.04^turn=2.36>.19>0>-.06>-.45",
                0.55 + 0.36 * load,
                load * speed,
            )
    motor = {
        "play": {"gate": 1},
        "synth": {
            "layers": [
                {"wave": "sine", "name": "drive"},
                {
                    "wave": "sine",
                    "ratio": 2.01,
                    "pm": [{"from": "drive", "depth": mod("expr.pressure", 1.45, 4.9)}],
                },
                {"wave": "triangle", "ratio": 4.021, "level": "-11dB"},
            ],
            "amp": "a=1ms d=36ms s=.18 r=9ms",
            "pitch": mod("expr.turn", 0, 1),
            "filters": [{"kind": "lp", "cutoff": mod("expr.pressure", 287, 3.58), "q": 1.41}],
        },
    }
    part(
        "ratchet",
        motor,
        -4.5,
        fx=[
            "hp cutoff=99",
            "tape drive=.9 warmth=.54",
            "filter kind=peak cutoff=530 q=.72 gain=4dB",
            "lp cutoff=2600",
        ],
        sends={"walls": "-10dB"},
    )
    # Pull the whistling mids out of the way from the drop to the reprise.
    chase = START["vaulted"]
    for track in tracks:
        name = track["name"]
        # The heel stays in four while the hands spin in five. Give the
        # voice a clear lane when it takes the phrase from the two picks.
        push = START["pursuit"]
        strong = {"ram": 7.3, "heel": 3.1, "plate": -4.1, "ratchet": -2.1, "winch": -2.2}.get(name)
        if name in ("collar", "winch", "plate", "ratchet", "ram"):
            curve = [(0, 0)]
            for bar in range(5):
                for beat in (0, 10):
                    foot = push + bar * BAR + beat
                    curve.extend(
                        [
                            (foot - 0.17, 0),
                            (foot, 0.04),
                            (foot + 0.78, 0.04),
                            (foot + 1.1, 1),
                            (foot + (9.46 if beat == 0 else 5.48), 1),
                        ]
                    )
            curve.append((push + 5 * BAR, 0))
            track.setdefault("auto", {})["recover"] = lane(curve)
            track["fx"].append({"type": "gain", "gain": mod("auto.recover", "0dB", -3.6)})
        if strong is not None:
            track.setdefault("auto", {})["stamp"] = lane(
                [
                    (0, 0),
                    (push - 0.11, 0),
                    (push, 1),
                    (push + 5 * BAR - 0.21, 1),
                    (push + 5 * BAR, 0),
                ]
            )
            track["fx"].append({"type": "gain", "gain": mod("auto.stamp", "0dB", strong)})
        gap = {"throat": 4.5, "plate": -3.8, "ratchet": -5.1, "latch": -2, "hinge": -2}.get(name)
        if gap is not None:
            track.setdefault("auto", {})["call"] = lane(
                [
                    (0, 0),
                    (push + 5 * BAR - 0.22, 0),
                    (push + 5 * BAR, 1),
                    (push + 15 * BAR - 0.21, 1),
                    (push + 15 * BAR, 0),
                ]
            )
            track["fx"].append({"type": "gain", "gain": mod("auto.call", "0dB", gap)})
        change = {
            "wire": -5.7,
            "fence": -5.7,
            "snap": -5.7,
            "throat": -11,
            "pack": -7.6,
            "heel": 8.1,
            "dust": -3.6,
            "chain": -1.7,
            "drag": -4,
            "drop": -7.5,
            "collar": 2.8,
        }.get(name)
        if change is None:
            continue
        track.setdefault("auto", {})["weight"] = lane(
            [
                (0, 0.76),
                (START["vault"] - 0.3, 0.76),
                (START["vault"], 1),
                (START["fang"] - 0.12, 1),
                (START["fang"], 0.77),
                (START["corner"] - 0.3, 0.77),
                (START["corner"], 0),
                (door - 0.08, 0),
                (door, 1),
                (chase - 0.64, 1),
                (chase, 1.13),
                (START["yard"] - 0.5, 1.13),
                (START["yard"], 0.76),
                (END - 5, 0.76),
                (END - 3, 0),
            ]
        )
        if name in ("wire", "fence"):
            accents = [(0, 0)]
            for j in range(2, 13, 2):
                cl = door + j * BAR
                for x, length in [(0, 2.78), (14, 3.21)] if j < 12 else [(0, 2.14)]:
                    accents.extend(
                        [
                            (cl + x - 0.12, 0),
                            (cl + x + 0.22, 1),
                            (cl + x + length - 0.39, 0.72),
                            (cl + x + length, 0),
                        ]
                    )
            track["auto"]["open"] = lane(accents)
            track["fx"].append({"type": "gain", "gain": mod("auto.open", "0dB", 5.1)})
            track["auto"]["hand"] = choke[name]
            track["fx"].append({"type": "gain", "gain": mod("auto.hand", "0dB", -9.2)})
            track["fx"].append(
                {
                    "type": "filter",
                    "kind": "highshelf",
                    "cutoff": 1870,
                    "q": 0.73,
                    "gain": mod("auto.weight", "0dB", -5.1),
                }
            )
        track["fx"].append({"type": "gain", "gain": mod("auto.weight", "0dB", change)})
    # The steel door answers the foot. First the near side, then
    # three blows from the far side of the passage. The spacing is
    # the one the guitars will use when they get back inside.
    corner = START["corner"]

    def pad(t, n, length, force, fall=False):
        bend = "4.17>1.7>.07>0>-.28>-.91>-4.12" if fall else "1.78>.31>.04>0>-.19>-.4"
        hit(
            "padlock",
            t + 0.071,
            key(n) + f"^snarl=.16>.79>.93>.52>.31>.08^slip={bend}",
            length,
            force,
        )

    def knock(t, n, v):
        hit("knuckle", t + 0.11, key(n) + "^hit=1>.42>.16>.08^recoil=13>2.6>.39>0>-.48", 1.18, v)

    for j in range(8):
        b = corner + BAR * j
        pad(b, 30 + 3 * (j % 2), 3.11 - 0.21 * j, 0.74 - 0.038 * j)
        if j in (1, 3):
            pad(b + 11, 28 if j == 1 else 25, 4.27, 0.91, True)
        if j >= 4:
            for i, x in enumerate((0, 3, 6)):
                knock(b + x, 42 + (0, 0, 1)[i], (0.76 - 0.077 * (j - 4)) * (1, 0.62, 0.87)[i])
    # Leave the first question hanging in the room.
    for j in (2, 4, 6, 8, 9):
        b = hall + j * BAR
        for i, x in enumerate((0, 3, 6)):
            knock(b + x, 42 + (0, 0, 1)[i], (0.35 + 0.058 * j) * (1, 0.71, 0.94)[i])
        if j in (2, 6, 9):
            pad(b + 6, 31, 4.73 if j < 9 else 2.64, 0.37 + 0.028 * j, True)
        if j in (4, 8):
            pad(b + 10, 30, 0.82, 0.39 + 0.042 * j)
            pad(b + 11.5, 30, 0.64, 0.38 + 0.04 * j)
            pad(b + 14, 33, 1.19 if j == 8 else 2.78, 0.54 + 0.029 * j)
    for j in range(0, 14, 2):
        b = door + j * BAR
        if j == 0:
            pad(b, 30, 6.53, 0.93, True)
            continue
        root = 28 if j == 10 else 30
        for i, x in enumerate((0, 3, 6)):
            pad(b + x, root + int(i == 2), (1.7, 0.89, 1.22)[i], (0.91, 0.62, 0.81)[i])
        if j in (2, 6, 10):
            pad(b + 14, 33, 3.41, 1, True)
        if j in (6, 8, 10):
            # A second dog takes the tail up to the fifth. Land back
            # on the low E just as the next three blows come round.
            pad(b + 18.18, 42 if j != 10 else 40, 3.42, 0.95)
            pad(b + 22, 45, 0.83, 0.81)
            pad(b + 26, 44, 1.37, 0.83)
            pad(b + 28, 40, 3.49, 1, True)
    lock = {
        "play": {"gate": 1},
        "synth": {
            "layers": [
                {"wave": "sine", "name": "load"},
                {
                    "wave": "triangle",
                    "ratio": 2.013,
                    "pm": [{"from": "load", "depth": mod("expr.snarl", 0.08, 4.8)}],
                    "level": "-4dB",
                },
                {"wave": "saw", "ratio": 1.498, "level": "-8dB"},
            ],
            "pitch": mod("expr.slip", 0, 1),
            "amp": "a=1.7ms d=167ms s=.54 r=39ms",
            "filters": [{"kind": "lp", "cutoff": 249, "q": 1.03}],
        },
    }
    part(
        "padlock",
        lock,
        -5,
        fx=[
            "hp cutoff=37",
            "tape drive=.74 warmth=.5",
            {"type": "filter", "kind": "lp", "cutoff": mod("auto.near", 350, 2.65), "q": 1.01},
        ],
        auto={"near": lane([(0, 1), (corner, 1), (hall, 0.1), (door - 16, 0.74), (door, 1)])},
        sends={"passage": "-8dB"},
    )
    knuckle = {
        "play": {"gate": 1},
        "synth": {
            "layers": [
                {"wave": "sine"},
                {"wave": "triangle", "ratio": 2.49, "level": "-7dB"},
                {"wave": "sine", "ratio": 5.71, "level": "-12dB"},
                {"type": "noise", "color": "pink", "level": mod("expr.hit", "-26dB", 19)},
            ],
            "pitch": mod("expr.recoil", 0, 1),
            "amp": "a=.2ms d=78ms s=.09 r=67ms",
        },
    }
    part(
        "knuckle",
        knuckle,
        -6.1,
        -0.21,
        fx=["hp cutoff=79", "lp cutoff=3850", "tape drive=.55"],
        sends={"passage": "-4dB"},
    )
    for tr in tracks:
        name = tr["name"]
        if name in ("padlock", "knuckle"):
            tr.setdefault("auto", {})["stepback"] = lane(
                [(0, 0), (hall - 1, 0), (hall, 1), (door - 1, 1), (door, 0)]
            )
            tr["fx"].append(
                {
                    "type": "gain",
                    "gain": mod("auto.stepback", "0dB", -4.5 if name == "padlock" else -2.1),
                }
            )
        if name in ("fence", "wire", "snap", "throat", "collar"):
            tr.setdefault("auto", {})["away"] = lane(
                [
                    (0, 0),
                    (corner - 0.17, 0),
                    (corner, 0.41),
                    (hall - 1, 1),
                    (hall + BAR, 1),
                    (door - 2, 0),
                ]
            )
            tr["fx"].append(
                {
                    "type": "filter",
                    "kind": "highshelf",
                    "cutoff": 1080,
                    "gain": mod("auto.away", "0dB", -13 if name != "throat" else -7),
                }
            )
        cut = {
            "dust": -9,
            "shower": -16,
            "scatter": -5.4,
            "rasp": -8,
            "latch": -4,
            "hinge": -4,
            "ratchet": -4,
            "winch": -2,
            "throat": 3.7,
            "pack": 5.1,
        }.get(name)
        if cut:
            moves = [(0, 0), (door - 0.17, 0)]
            for j in range(0, 16, 2):
                x = door + j * BAR
                # Let the nail catch and the cymbal open at either end,
                # not across the high answer in the middle.
                if name in ("rasp", "shower") and j in (0, 2, 4, 12, 14):
                    moves.extend(
                        [
                            (x, 0),
                            (x + 1.11, 0),
                            (x + 2.14, 0.38),
                            (x + 14, 0.36),
                            (x + 15, 0.07),
                            (x + 31.78, 0.31),
                        ]
                    )
                    continue
                moves.extend(
                    [
                        (x, 0.37 if j in (0, 4) else 1),
                        (x + 14, 0.84),
                        (x + 15, 1),
                        (x + 31.78, 0.88),
                    ]
                )
            moves.append((START["sprint"], 0))
            tr.setdefault("auto", {})["baffle"] = lane(moves)
            tr["fx"].append({"type": "gain", "gain": mod("auto.baffle", "0dB", cut)})
        if name in ("fence", "wire", "rasp", "scatter", "shell", "throat", "ratchet"):
            tr.setdefault("auto", {})["muzzle"] = lane(
                [
                    (0, 0),
                    (door + 4 * BAR, 0),
                    (door + 6 * BAR, 1),
                    (door + 12 * BAR, 1),
                    (door + 14 * BAR, 0.32),
                    (START["sprint"], 0),
                ]
            )
            tr["fx"].append(
                {
                    "type": "filter",
                    "kind": "highshelf",
                    "cutoff": 1530,
                    "gain": mod("auto.muzzle", "0dB", -10 if name != "shell" else -4),
                }
            )
    # Leave a path through the bright metal for the returning pair.
    for tr in tracks:
        voice = tr["name"]
        ride = {
            "fence": (5.4, 2.9, 4.1),
            "wire": (5.4, 2.9, 4.1),
            "collar": (2.3, 2.4, 3.1),
            "shower": (0, -4.6, -14),
            "scatter": (0, -3.2, -9.6),
            # Bring the hat and the scrape out on the returning blows.
            # Get both back under the high answer before the dry break.
            "dust": (2.6, -5.4, -13),
            "rasp": (1.9, -5.1, -11),
            "ratchet": (-1, -5.7, -13),
            "shell": (0, -2, -4.3),
            "snap": (0, -2.7, -4.2),
            "latch": (0, -2.1, -8),
            "hinge": (0, -2.1, -8),
            "pack": (0, -1, -4),
            "throat": (0, -1, 2.3),
            "chain": (0, -2, -5),
            "drag": (0, 0, -8),
        }.get(voice)
        if ride:
            entry, run, bare = ride
            s = START["sprint"]
            points = [
                (0, 0),
                (door - 0.01, 0),
                (door + 0.06, entry / 14),
                (door + BAR * 4 - 0.12, entry / 14),
                (door + BAR * 8, 0),
                (s - 0.18, 0),
                (s, run / 14),
                (s + BAR * 4 - 0.25, run / 14),
                (s + BAR * 4, bare / 14),
                (s + BAR * 8 - 0.14, bare / 14),
                (s + BAR * 8, run / 14),
                (s + BAR * 10, run / 14),
                (s + BAR * 12, 0),
            ]
            # Open up the rasp after the pick, pull it behind the snare,
            # then let the second howl take its place over the roll.
            bark = s + 208
            relay = {
                "rasp": [(0, 0), (0.49, 12), (1.7, 13), (2.2, 9), (3.6, 12), (4, 2), (6.6, 0)],
                "pack": [
                    (1.1, 0),
                    (1.46, 7),
                    (2.95, 6),
                    (4, 0),
                    (5.42, 0),
                    (6, 9),
                    (6.8, 7),
                    (8, 0),
                ],
                "shower": [(0, -11), (3.4, -11), (4, 0), (6, -8), (7.95, 0)],
                "dust": [(0, -9), (3.4, -9), (4, 0), (6, -9), (7.91, 0)],
            }.get(voice)
            if relay:
                points.append((bark - 0.5, 0))
                points.extend((bark + t, db / 14) for t, db in relay)
            if voice in ("shower", "scatter", "dust"):
                # Let the last two snare clicks fall through the roof.
                edge = START["vaulted"]
                points.extend(
                    [(edge - 19, 0), (edge - 16, -1), (edge - 0.53, -1), (edge - 0.06, 0)]
                )
            lanes = tr.setdefault("auto", {})
            assert "run" not in lanes
            if voice == "snap":
                tr["auto"] = {"run": lane(points), **lanes}
            else:
                lanes["run"] = lane(points)
            tr["fx"].append({"type": "gain", "gain": mod("auto.run", "0dB", 14)})
    # Stop the wires just behind the stick. Leave the first 35 ms
    # alone and catch the open hat before the cross-string answer.
    for tr in tracks:
        voice = tr["name"]
        if voice not in ("shower", "scatter"):
            continue
        gates = [(0, 0)]
        for off in (196, 204, 212, 220):
            t = START["sprint"] + off
            gates.extend([(t + 0.47, 0), (t + 0.68, 1), (t + 2.45, 1), (t + 3.73, 0)])
        tr["auto"]["catch"] = lane(gates)
        cut = -15 if voice == "scatter" else -11
        tr["fx"].append({"type": "gain", "gain": mod("auto.catch", "0dB", cut)})
    # The reel on the gate jumps its teeth. Four low blows under each
    # answer. The free end whips back faster each time. Catch it dead
    # before the pair of exposed rim strokes.
    reel = START["sprint"] + 208
    for j, root in enumerate((33, 30)):
        t = reel + j * BAR
        for x, n in ((0, root), (5, 37), (10, 30), (13, 28)):
            # Let the first beater land, then wind the reel up behind it.
            lag = 0.49 if j == x == 0 else 0.072
            hit(
                "spool",
                t + x + lag,
                key(n) + "^spin=1>.27>.05>.02^tap=15>2>.1>-.7",
                1.37 if j and x == 10 else 1.47,
                0.99,
            )
        for i, x in enumerate((2.61, 7.21, 8.47, 11.9, 14.73, 15.32)):
            if j and x > 14:
                continue
            # The taps pick out the descending notes of the answering voice.
            tick = (57, 56, 52, 49, 42, 49)[i] - 12 * j
            hit(
                "spool",
                t + x - (0.36 if j and i == 3 else 0),
                key(tick) + "^spin=.89>.57>.43>.25^tap=4>2>1>0",
                0.36,
                0.73 + 0.045 * i,
            )
    part(
        "spool",
        {
            "play": {"gate": 1},
            "synth": {
                "layers": [
                    {"wave": "sine", "name": "hub"},
                    {
                        "wave": "sine",
                        "ratio": 2.01,
                        "level": "-4dB",
                        "pm": [{"from": "hub", "depth": mod("expr.spin", 0.65, 3.1)}],
                    },
                    {"wave": "triangle", "ratio": 5.04, "level": "-12dB"},
                ],
                "pitch": mod("expr.tap", 0, 1),
                "amp": "a=.7ms d=42ms s=.39 r=15ms",
            },
        },
        -6.3,
        fx=["hp cutoff=40", "tape drive=.52 warmth=.51", "lp cutoff=3800"],
    )
    assert not events
    for track in tracks:
        name = track["name"]
        if name in {"plate", "collar", "ram", "wire", "fence"}:
            cut = [
                (0, 0),
                (threshold + 2.69, 0),
                (threshold + 3.35, 0.43),
                (threshold + 3.93, 0.43),
                (threshold + 4.19, 0),
                (threshold + 5.59, 0),
                (threshold + 6.1, 1),
                (threshold + 6.91, 1),
                (threshold + 7, 0),
                (threshold + 7.83, 0),
                (threshold + 8.31, 0.6),
                (threshold + 8.84, 0.6),
                (threshold + 9, 0),
            ]
            track.setdefault("auto", {})["catchup"] = lane(cut)
            track["fx"].append({"type": "gain", "gain": mod("auto.catchup", "0dB", -15)})
        if name not in late | {"shower", "dust", "scatter", "chain", "ratchet"}:
            continue
        # Hold the strings down, then take both hands off just behind the foot.
        lift = [
            (0, 0),
            (threshold - 4.71, 0),
            (threshold - 4.05, 1),
            (threshold + 0.74, 1),
            (threshold + 0.91, 0),
        ]
        track.setdefault("auto", {})["lift"] = lane(lift)
        track.setdefault("fx", []).append({"type": "gain", "gain": mod("auto.lift", "0dB", -32)})
    # The scrape flares in the second half of each step.
    for tr in tracks:
        name = tr["name"]
        gain = {
            "heel": 4.6,
            "ratchet": -5,
            "shower": -8,
            "dust": -6,
            "rasp": -4,
        }.get(name)
        if gain is None:
            continue
        points = [(0, 0)]
        for i in (0, 10, 16, 26, 42, 48, 58, 64, 74):
            t = START["pursuit"] + i
            points.extend((t + dx, v) for dx, v in [(-0.18, 0), (-0.04, 1), (0.18, 1), (0.39, 0)])
        assert "pad" not in tr.get("auto", {})
        tr.setdefault("auto", {})["pad"] = lane(points)
        if name == "heel":
            tr["fx"].append(
                {
                    "type": "filter",
                    "kind": "peak",
                    "cutoff": 1560,
                    "q": 0.78,
                    "gain": mod("auto.pad", "0dB", 18),
                }
            )
        tr.setdefault("fx", []).append({"type": "gain", "gain": mod("auto.pad", "0dB", gain)})
    # Half-close the two hands on the way out of E. Let the skin
    # lead into the first rip, then peel the chord open under it.
    for tr in tracks:
        name = tr["name"]
        if name not in (
            "fence",
            "wire",
            "rasp",
            "latch",
            "hinge",
            "chain",
            "plate",
            "winch",
            "ratchet",
            "dust",
            "shower",
            "heel",
        ):
            continue
        t = START["pursuit"]
        release = [(-0.71, 0), (-0.39, 0.38), (-0.04, 1), (0.26, 1), (0.48, 0)]
        if name == "heel":
            release = [(-0.09, 0), (-0.01, 1), (0.23, 1), (0.46, 0)]
        # Repeat the gap under the two answers, but leave the open
        # strings ringing through them.
        if name not in ("fence", "wire", "latch", "hinge"):
            for i in (10, 48, 58):
                release.extend(
                    (i + dx, v) for dx, v in [(-0.2, 0), (-0.01, 0.72), (0.19, 0.72), (0.43, 0)]
                )
        assert "uncoil" not in tr.get("auto", {})
        tr.setdefault("auto", {})["uncoil"] = lane([(0, 0)] + [(t + dx, v) for dx, v in release])
        if name == "heel":
            tr["fx"].append(
                {
                    "type": "filter",
                    "kind": "peak",
                    "cutoff": 96,
                    "q": 0.75,
                    "gain": mod("auto.uncoil", "0dB", -8),
                }
            )
        else:
            tr.setdefault("fx", []).append({"type": "gain", "gain": mod("auto.uncoil", "0dB", -17)})
    # Let the skin ring out into the first long rip.
    skin = next(tr for tr in tracks if tr["name"] == "ram")
    t = START["pursuit"]
    assert "sole" not in skin["auto"]
    skin["auto"]["sole"] = lane(
        [(0, 0), (t + 0.18, 0), (t + 0.33, 1), (t + 1.41, 1), (t + 1.94, 0)]
    )
    skin["fx"].append({"type": "gain", "gain": mod("auto.sole", "0dB", 4.2)})
    # Open the beater window inside each bend, not across the pick.
    for tr in tracks:
        name = tr["name"]
        cut = {
            "heel": 4.3,
            "ram": 11.2,
            "collar": -7.1,
            "fence": -11.2,
            "wire": -11.2,
            "latch": -5.8,
            "hinge": -5.8,
            "shower": -9,
            "dust": -8,
            "ratchet": -8,
            "plate": -4.1,
            "rasp": -9,
        }.get(name)
        if cut is None:
            continue
        steps = [(0, 0)]
        for x in [16, 26]:
            t = START["pursuit"] + x
            if name == "ram":
                # Bring the fourth step forward without moving its attack.
                steps.extend(
                    [
                        (t + 0.18, 0),
                        (t + 0.31, 1.16 if x == 26 else 1),
                        (t + 1.21, 1),
                        (t + 1.64, 0),
                    ]
                )
            elif name == "heel":
                steps.extend([(t - 0.13, 0), (t - 0.02, 1), (t + 0.32, 1), (t + 0.65, 0)])
            elif name == "plate":
                steps.extend([(t - 0.58, 0), (t - 0.32, 2.8), (t - 0.08, 2.8), (t + 0.14, 0)])
            else:
                steps.extend([(t - 0.54, 0), (t - 0.29, 1), (t + 0.23, 1), (t + 0.44, 0)])
        assert "dragstep" not in tr.get("auto", {})
        tr.setdefault("auto", {})["dragstep"] = lane(steps)
        if name == "heel":
            tr["fx"].append(
                {
                    "type": "filter",
                    "kind": "peak",
                    "cutoff": 2450,
                    "q": 0.82,
                    "gain": mod("auto.dragstep", "0dB", 12.4),
                }
            )
        tr.setdefault("fx", []).append({"type": "gain", "gain": mod("auto.dragstep", "0dB", cut)})
    # Let a second jaw take the running start. Keeping it out of
    # the tunnel leaves the old call at the next turn alone.
    t = START["pursuit"] + 16 * BAR
    mouth, pressure = [(0, 0)], [(0, 0)]
    for x, n, d, fall in [
        (-0.93, 59, 2.72, ".21>0>-.08>-1.4>-4.71>-5>-5.03"),
        (7.08, 52, 0.41, "-.72>.28>0>-.26>-1.05"),
    ]:
        hit("muzzle", t + x, key(n) + "^grit=1>.67>.76>.41>.14^scoop=" + fall, d, 0.99)
        mouth.extend([(t + x, 0.37), (t + x + d * 0.29, 0.85), (t + x + d * 0.84, 0.98)])
        pressure.extend(
            [
                (t + x, 0.18),
                (t + x + d * 0.17, 0.93),
                (t + x + d * 0.62, 0.81),
                (t + x + d * 0.95, 0.27),
            ]
        )
    part(
        "muzzle",
        larynx(),
        -11,
        auto={
            "mouth": lane(mouth),
            "pressure": lane(pressure),
            "shut": lane([(0, 1), (t - 1.14, 1), (t - 1, 0), (t + 7.34, 0), (t + 7.58, 1)]),
        },
        fx=[
            {
                "type": "talkbox",
                "kind": "banshee",
                "vowel": mod("auto.mouth", 0, 1),
                "jaw": mod("auto.pressure", 0, 1),
                "drive": mod("auto.pressure", 0.16, 0.66),
                "spread": 0.54,
                "tube": 0.77,
                "mix": 0.85,
            },
            "hp cutoff=112",
            "filter kind=peak cutoff=390 q=1.25 gain=-3.5dB",
            "lp cutoff=6600",
            {"type": "gain", "gain": mod("auto.shut", "0dB", -120)},
        ],
    )
    assert not events
    # Keep the kick in four. Cut a hole inside the two descending
    # notes and let the pitched skin fill it from the bottom up.
    for tr in tracks:
        name = tr["name"]
        depth = {
            "heel": 4.4,
            "ram": 12.7,
            "latch": -7.5,
            "hinge": -7.5,
            "dust": -6,
            "shower": -5,
            "muzzle": 2.7,
            "wire": 2.1,
            "fence": 2.1,
            "plate": -4.1,
            "collar": -6.5,
            "ratchet": -5,
            "rasp": -7,
        }.get(name)
        if depth is None:
            continue
        t = START["pursuit"] + 16 * BAR
        if name == "muzzle":
            curve = [
                (-1.3, 0),
                (-0.95, 1),
                (-0.51, 1),
                (-0.16, -7),
                (0.32, -7),
                (0.71, 1),
                (1.8, 1),
                (2, 0),
                (6.85, 0),
                (7.05, -0.75),
                (7.28, -0.75),
                (7.51, 0),
            ]
        elif name in ("fence", "wire"):
            curve = [
                (1.8, 0),
                (2, 1),
                (3.41, 1),
                (3.83, 0),
                (4, 1),
                (6, 1),
                (6.3, 0),
                (8.75, 0),
                (9, 1),
                (9.31, 1),
                (9.59, -12),
                (10.36, -11),
                (10.71, 1),
                (11.45, 1),
                (11.83, 0),
            ]
        else:
            shape = [(-0.53, 0), (-0.17, 1.7), (0.33, 1.7), (0.66, 0)]
            if name == "ram":
                shape = [(0.21, 0), (0.36, 1.11), (0.69, 1.24), (1.59, 1.07), (1.95, 0)]
            if name == "heel":
                shape = [(-0.16, 0), (-0.03, 1), (0.31, 1), (0.64, 0)]
            # The answer is a clipped upstroke. Leave a longer beater
            # against it than under the sustained opening howl.
            curve = [(step + x, y) for step in (0, 10) for x, y in shape]
            if name == "heel":
                curve = shape + [(9.84, 0), (9.97, 1.22), (10.35, 1.22), (10.65, 0)]
            if name == "ram":
                curve = shape + [
                    (10.43, 0),
                    (10.56, 1.52),
                    (10.81, 1.47),
                    (11.53, 1.05),
                    (11.95, 0),
                ]
        assert "pounce" not in tr.get("auto", {})
        tr.setdefault("auto", {})["pounce"] = lane([(0, 0)] + [(t + x, y) for x, y in curve])
        if name == "heel":
            tr["fx"].append(
                {
                    "type": "filter",
                    "kind": "peak",
                    "cutoff": 2590,
                    "q": 0.79,
                    "gain": mod("auto.pounce", "0dB", 16.5),
                }
            )
        tr.setdefault("fx", []).append({"type": "gain", "gain": mod("auto.pounce", "0dB", depth)})
    # Now the chain runs backward. The wheel mouths the bass figure
    # upside down after the stop, dragging the third pitch to the root.
    for idx, t in enumerate(turns):
        for j, (x, d) in enumerate(((18.13, 0.87), (20.97, 0.5), (23.09, 1.44))):
            pitch = ((30, 40, 45), (28, 42, 47))[idx % 2][j]
            bend = ("1.2>0>0>-.17", "-.6>0>.18", "0>0>-.5>-3.3>-7>-9")[j]
            hit("cheek", t + x, key(pitch) + "^tear=.46>.98>.18>.83>.31^slip=" + bend, d, 0.96)
    jaw = json.loads(json.dumps(winch))
    jaw["synth"]["layers"][2]["ratio"] = 3.006
    jaw["synth"]["filters"][0].update(q=0.82, cutoff=mod("expr.tear", 680, 2.74))
    part(
        "cheek",
        jaw,
        -8.6,
        -0.09,
        fx=[
            "hp cutoff=106",
            "tape drive=.92 warmth=.28",
            "filter kind=peak cutoff=1720 q=.91 gain=4dB",
            "lp cutoff=5010",
        ],
    )
    assert not events
    # Cut the bass release before the two kicks and throw the exposed
    # string across the gap left by the second amp on alternating turns.
    for tr in tracks:
        if tr["name"] not in ("collar", "wire"):
            continue
        points = [(0, 0)]
        for idx, t in enumerate(turns):
            if tr["name"] == "collar":
                points.extend([(t + 14.42, 0), (t + 14.81, 1), (t + 17.74, 1), (t + 17.98, 0)])
            elif idx % 2:
                points.extend([(t + 20.94, 0), (t + 21.2, 1), (t + 24.72, 1), (t + 25.44, 0)])
        assert "leap" not in tr.get("auto", {})
        tr.setdefault("auto", {})["leap"] = lane(points)
        tr.setdefault("fx", []).append(
            {"type": "gain", "gain": mod("auto.leap", "0dB", -36 if tr["name"] == "collar" else 7)}
        )
    # Release the last chord before the ghosted snare and the two kicks.
    for tr in tracks:
        if tr["name"] not in ("fence", "wire", "collar", "cheek", "rasp"):
            continue
        pts = [(0, 0)]
        for t in turns:
            pts.extend([(t + 24.31, 0), (t + 24.64, 1), (t + 25.99, 1), (t + 26.014, 0)])
        assert "unhook" not in tr.get("auto", {})
        tr.setdefault("auto", {})["unhook"] = lane(pts)
        tr.setdefault("fx", []).append({"type": "gain", "gain": mod("auto.unhook", "0dB", -30)})
    # Pull the floor out as the bass falls. Keep the heel and snare in place.
    for tr in tracks:
        if tr["name"] not in ("plate", "winch", "fence", "wire", "rasp"):
            continue
        points = [(0, 0)]
        for t in turns:
            a = 10.75 if tr["name"] in ("plate", "winch") else 13.65
            points.extend([(t + a, 0), (t + a + 0.31, 1), (t + 17.78, 1), (t + 17.98, 0)])
        assert "dropout" not in tr.get("auto", {})
        tr.setdefault("auto", {})["dropout"] = lane(points)
        tr.setdefault("fx", []).append({"type": "gain", "gain": mod("auto.dropout", "0dB", -42)})
    # A whisper against the chain. The three notes from switchback
    # stretch to fill the hall, closing up as the snare gathers speed.
    # Carry it twice alone, then fuse it to the three knocks.
    # Leave the last four bars to the roll.
    hall_start = START["corridor"]
    for bar_no in (0, 1, 2, 4, 6):
        high = bar_no % 2
        line = (47, 42, 40) if high else (45, 40, 42)
        for syllable, (tick, span) in enumerate(
            ((3.5, 3.26), (8.25, 1.89), (11.45, 3.15))
            if bar_no < 2
            else ((0.16, 1.37), (3.16, 1.42), (7.01, 0.72))
        ):
            pos = hall_start + bar_no * BAR + tick
            inflection = ("1.8>.5>0>-.12", "-.41>0>.06", "0>-.02>-.07>-.48")[syllable]
            hit(
                "breath",
                pos,
                key(line[syllable]) + "^grit=.14>.8>.43>.91>.12^scoop=" + inflection,
                span,
                0.78 + 0.021 * bar_no,
            )
    whisper = larynx()
    bed = whisper["synth"]
    bed["layers"][0]["ratio"] = 5.051
    bed["layers"][1].update(level="-12dB", ratio=0.5)
    bed["layers"][2].update(level="-20dB", ratio=1.003)
    bed["layers"][3].update(level=mod("expr.grit", "-15dB", 13))
    bed["filters"][0].update(cutoff=mod("expr.grit", 760, 3.63), q=1.12)
    bed["amp"] = "a=31ms d=79ms s=.43 r=37ms"
    part(
        "breath",
        whisper,
        -15.4,
        0.14,
        auto={
            "muzzle": lane(
                [
                    (0, 1),
                    (hall_start + 2, 1),
                    (hall_start + 3, 0),
                    (hall_start + 104, 0),
                    (hall_start + 105, 1),
                ]
            )
        },
        fx=[
            "hp cutoff=94",
            "tape drive=.81",
            "filter kind=peak cutoff=2030 q=1.8 gain=6dB",
            "lp cutoff=4800",
            {"type": "gain", "gain": mod("auto.muzzle", "0dB", -120)},
        ],
    )
    # The hands bark the answer in the first long F sharp, trading
    # places at the fifth, then catching the root together.
    pack_in = START["pack"]
    for side, voice in enumerate(("fetch", "biteback")):
        for strike, (tick, root, span) in enumerate(
            ((3.08, 33, 0.67), (5.61, 28, 0.71), (10.21, 30, 0.69))
        ):
            if strike < 2 and strike != side:
                continue
            hit(
                voice,
                pack_in + tick + 0.037 * side,
                key(root)
                + ("" if strike < 2 else "," + key(root + 7 + 5 * side))
                + "^thump^pm=.15^up="
                + str(side),
                span,
                0.98,
            )
        part(
            voice,
            pickup(side),
            -17.8,
            0.76 if side else -0.76,
            auto={
                "buckle": lane(
                    [
                        (0, 1),
                        (pack_in + 1, 1),
                        (pack_in + 2, 0),
                        (pack_in + 10.87, 0),
                        (pack_in + 11.06, 1),
                    ]
                )
            },
            fx=cab(side)
            + ["lp cutoff=2780", "filter kind=peak cutoff=480 q=.92 gain=4dB"]
            + [{"type": "gain", "gain": mod("auto.buckle", "0dB", -120)}],
        )
    # Make the guitar answer punch out of the long chord instead
    # of sitting on top of it. No rides on the reverberant hands.
    for channel in tracks:
        if channel["name"] not in ("wire", "fence", "collar", "plate", "winch"):
            continue
        checks = [(0, 0)]
        for offset in (3.08, 5.65, 10.21):
            opening = pack_in + offset
            checks.extend(
                [(opening - 1.0, 0), (opening - 0.75, 1), (opening - 0.09, 1), (opening + 0.04, 0)]
            )
        assert "gap" not in channel.get("auto", {})
        channel.setdefault("auto", {})["gap"] = lane(checks)
        channel.setdefault("fx", []).append({"type": "gain", "gain": mod("auto.gap", "0dB", -17)})
    assert not events
    # Let the last two pitches of the chase come from inside the
    # half-open jaws. The second time, drag the right wrist down
    # under the vowel. The drum accents still belong to the bar.
    chase = START["pursuit"]
    for side, hand in enumerate(("scruff", "leash")):
        latch_points = [(0, 1)]
        for chase_lap in (20, 40):
            now = chase + chase_lap
            if not side:
                entry = now + 0.016
                note = "A1,E2^thump^pm=.09^tug=.05>.18>0>0>-.23"
                sustain = 1.12 if chase_lap == 20 else 1.38
            elif chase_lap == 20:
                entry = now + 3.031
                note = "E2^up^pm=.55^thump"
                sustain = 0.44
            else:
                entry = now + 4.057
                note = "E3^up^pm=.08^loose=0>0>-.12>-1.4>-4>-6>-10>-10"
                sustain = 2.89
            hit(hand, entry, note, sustain, 0.97)
            latch_points.extend(
                [
                    (entry - 0.18, 1),
                    (entry - 0.01, 0),
                    (entry + sustain - 0.10, 0),
                    (entry + sustain + 0.11, 1),
                ]
            )
        if side:
            # Back the slide away, then open the amp again with the hat.
            beat = chase + 46
            latch_points[-2:-2] = [
                (beat - 0.99, 0),
                (beat - 0.78, 0.049),
                (beat - 0.12, 0.049),
                (beat + 0.018, 0),
            ]
        part(
            hand,
            pickup(side),
            -18.2 if side else -17.8,
            0.82 if side else -0.82,
            auto={"jawstop": lane(latch_points)},
            fx=cab(side) + [{"type": "gain", "gain": mod("auto.jawstop", "0dB", -120)}],
        )
    syllables = [(0, 1)]
    for j in (20, 40):
        for off, pitch, width in [
            (5 if j == 20 else 6, "E3", 0.27 if j == 20 else 0.82),
            (8, "F#2,F#3" if j == 20 else "F#2", 0.57 if j == 20 else 0.43),
        ]:
            mark = chase + j + off
            hit(
                "snarl", mark + 0.018, pitch + "^grit=.68>1>.58>.23^scoop=-.6>0>0>-.45", width, 0.96
            )
            syllables.extend(
                [(mark - 0.14, 1), (mark, 0), (mark + width - 0.08, 0), (mark + width + 0.09, 1)]
            )
    part(
        "snarl",
        larynx(),
        -10.8,
        auto={"yank": lane(syllables)},
        fx=[
            "hp cutoff=95",
            "tape drive=.75 warmth=.34",
            "filter kind=peak cutoff=1980 q=1.1 gain=4dB",
            "lp cutoff=4600",
            {"type": "gain", "gain": mod("auto.yank", "0dB", -120)},
        ],
    )
    for dry_hand in tracks:
        if dry_hand["name"] not in ("fence", "wire", "rasp"):
            continue
        duck = [(0, 0)]
        for j in (20, 40):
            mark = chase + j
            duck.extend(
                [(mark + 1.06, 0), (mark + 1.24, 0.43), (mark + 1.88, 0.43), (mark + 2.04, 0)]
            )
            for offset in (5 if j == 20 else 6, 8):
                hole = mark + offset
                duck.extend(
                    [(hole - 0.92, 0), (hole - 0.17, 1), (hole + 0.59, 1), (hole + 0.87, 0)]
                )
        assert "duckpick" not in dry_hand.get("auto", {})
        dry_hand.setdefault("auto", {})["duckpick"] = lane(duck)
        dry_hand.setdefault("fx", []).append(
            {"type": "gain", "gain": mod("auto.duckpick", "0dB", -22)}
        )
    for brace in tracks:
        if brace["name"] not in ("collar", "plate"):
            continue
        cut = [(0, 0)]
        for offset in (23, 40):
            target = chase + offset
            cut.extend(
                [
                    (target - (0.58 if offset == 23 else 1.05), 0),
                    (target - (0.41 if offset == 23 else 0.82), 0.58 if offset == 23 else 1),
                    (target - 0.09, 0.58 if offset == 23 else 1),
                    (target - 0.01, 0),
                ]
            )
        assert "windup" not in brace.get("auto", {})
        brace.setdefault("auto", {})["windup"] = lane(cut)
        brace.setdefault("fx", []).append({"type": "gain", "gain": mod("auto.windup", "0dB", -9)})
    assert not events
    # Two chained dogs. The first two calls ricochet between the
    # cabinets. The third gets away from them. The fourth is a scrape.
    cages = ("fence", "wire", "collar", "plate", "winch", "rasp")
    shuts = {name: [(0, 0)] for name in cages}
    catch = [(0, 1)]
    for round_no in range(3):
        for stride, root in enumerate((30, 35, 33)):
            floor = START["vault"] + (round_no * 4 + stride) * BAR
            for name in cages:
                if stride != 1 and name in ("collar", "plate", "winch"):
                    # Pull back the drone to give the low strokes their own leading edges.
                    for nick in (7, 9):
                        foot = floor + nick
                        shuts[name].extend(
                            [
                                (foot - (0.87 if nick == 9 else 0.47), 0),
                                (foot - (0.69 if nick == 9 else 0.32), 0.13),
                                (foot - 0.085, 0.13),
                                (foot - 0.005, 0),
                            ]
                        )
                if name in ("fence", "wire", "rasp") and stride != 1:
                    shuts[name].extend(
                        [(floor + 6.64, 0), (floor + 6.9, 1), (floor + 9.77, 1), (floor + 9.95, 0)]
                    )
                shuts[name].extend(
                    [
                        (floor + 12.56, 0),
                        (floor + 12.76, 1),
                        (floor + 15.87, 1),
                        (floor + 16.013, 0),
                    ]
                )
            pitch = key(root + 19)
            pull = ("0>0>-.5>-4.7>-7>-7.15", "0>-.1>-3>-12>-19>-19.18", "0>-.12>-7>-6.83>-7>-19")[
                round_no
            ]
            hit(
                "howl",
                floor + 13.021,
                pitch + "^grit=.21>.97>1>.82>.33>.11^scoop=" + pull,
                2.09,
                0.99,
            )
            catch.extend(
                [
                    (floor + 12.88, 1),
                    (floor + 13, 0),
                    (floor + 13.44, 0),
                    (floor + 13.61, 0.15),
                    (floor + 13.98, 0.15),
                    (floor + 14.063, 0),
                    (floor + 14.96, 0),
                    (floor + 15.17, 1),
                ]
            )
    for source in tracks:
        if source["name"] not in shuts:
            continue
        assert not source.get("sends") and "cage" not in source.get("auto", {})
        source.setdefault("auto", {})["cage"] = lane(shuts[source["name"]])
        source.setdefault("fx", []).append({"type": "gain", "gain": mod("auto.cage", "0dB", -96)})
        if source["name"] in ("fence", "wire", "rasp"):
            # Answer each dive with the down pick, not with more tail.
            kickback = [(0, 0)]
            for turn in range(3):
                for stride in (1, 2, 3):
                    foot = START["vault"] + (4 * turn + stride) * BAR
                    kickback.extend(
                        [(foot - 0.09, 0), (foot + 0.01, 1), (foot + 0.74, 1), (foot + 1.35, 0)]
                    )
            source["auto"]["kickback"] = lane(kickback)
            source["fx"].append({"type": "gain", "gain": mod("auto.kickback", "0dB", 5.7)})
    howl = larynx()
    howl["synth"]["layers"][2] = {
        "wave": "pulse",
        "width": mod("expr.grit", 0.38, -0.27),
        "level": "-7dB",
    }
    part(
        "howl",
        howl,
        -4.5,
        auto={"catch": lane(catch)},
        fx=[
            "hp cutoff=46",
            "tape drive=.65 warmth=.47",
            "filter kind=peak cutoff=1630 q=1.3 gain=3dB",
            "lp cutoff=4650",
            {"type": "gain", "gain": mod("auto.catch", "0dB", -120)},
        ],
    )
    # Release two picked octaves across the pan, then pull both
    # cabinets shut before the fifth. The middle bar keeps the scrape.
    for side, hand in enumerate(("hound", "wolf")):
        shuts_at = [(0, 1)]
        for turn in range(3):
            for stride in (0, 2):
                early = (side + turn + stride // 2) % 2 == 0
                pick = START["vault"] + (turn * 4 + stride) * BAR + (7 if early else 9)
                pitch = "F#1,F#2^pm=.21^thump" if early else "F#2^pm=.06^up^tug=.25>.03>-.28"
                hit(hand, pick + 0.012, pitch, 0.58 if early else 0.47, 0.98)
                shuts_at.extend([(pick - 0.13, 1), (pick, 0), (pick + 0.4, 0), (pick + 0.64, 1)])
        part(
            hand,
            pickup(side),
            -12.5 if side else -12.1,
            0.91 if side else -0.91,
            auto={"kennel": lane(shuts_at)},
            fx=cab(side) + [{"type": "gain", "gain": mod("auto.kennel", "0dB", -120)}],
        )
    # Fang: try to jump the third stroke. The pick and pulse cross
    # the room after a single bar cut to the heel and rim attacks.
    race_start = START["fang"]
    for flank in (0, 1):
        guitar = ("runner", "chaser")[flank]
        whistle = ("hare", "fox")[flank]
        lock = [(0, 1)]
        for heat in range(3):
            start_line = race_start + BAR * (heat + 4 * flank)
            for count in (0, 7, 9):
                strike = start_line + count
                pitch = ("A1^pm=.21^thump", "A1^pm=.79^up", "A1^pm=.46^tug=.08>0>-.31")[
                    (0, 7, 9).index(count)
                ]
                hit(guitar, strike + 0.014, pitch, 0.97 if not count else 0.52, 0.99)
                width = 0.69 if not count else 0.42
                lock.extend(
                    [
                        (strike - 0.12, 1),
                        (strike, 0),
                        (strike + width - 0.19, 0),
                        (strike + width, 1),
                    ]
                )
            early = (8.74, 8.62, 8.49)[heat]
            hit(
                whistle,
                start_line + early,
                "A3^grit=.89>.33>.11^scoop=1.7>0>-.33",
                0.67 * (9 - early),
                0.99,
            )
            if heat:
                hit(
                    whistle,
                    start_line + (10.91 if heat == 1 else 11.04),
                    ("G#3", "E3")[heat - 1] + "^grit=.74>.55>.18^scoop=0>.08>-2.2",
                    0.42,
                    0.91,
                )
        sidepan = 0.88 if flank else -0.88
        part(
            guitar,
            pickup(flank),
            -12.6,
            sidepan,
            auto={"bolt": lane(lock)},
            fx=cab(flank) + [{"type": "gain", "gain": mod("auto.bolt", "0dB", -100)}],
        )
        reed = larynx()
        reed["synth"]["layers"] = [
            {"wave": "pulse", "width": mod("expr.grit", 0.08, 0.14), "level": "-3dB"}
        ]
        reed["synth"]["amp"] = "a=1ms d=31ms s=.4 r=12ms"
        part(
            whistle,
            reed,
            -3.8,
            -sidepan,
            fx=["hp cutoff=210", "tape drive=.59 warmth=.41", "lp cutoff=3800"],
        )
    for dry in tracks:
        if dry["name"] not in ("wire", "fence", "rasp", "plate", "winch", "collar", "tag"):
            continue
        assert not dry.get("sends") and "sprintcut" not in dry.get("auto", {})
        falls = [(0, 0)]
        for lap in range(7):
            spot = race_start + lap * BAR
            drop = (
                -88 if lap == 3 else -16 if dry["name"] in ("wire", "fence", "rasp", "tag") else -7
            )
            for head, tail in [(0, 15.7)] if lap == 3 else [(0, 1.18), (6.88, 10.72)]:
                falls.extend(
                    [
                        (spot + head - 0.13, 0),
                        (spot + head - 0.01, drop),
                        (spot + tail, drop),
                        (spot + tail + 0.15, 0),
                    ]
                )
        dry.setdefault("auto", {})["sprintcut"] = lane(falls)
        dry.setdefault("fx", []).append({"type": "gain", "gain": mod("auto.sprintcut", "0dB", 1)})
    # Expose the existing rs pair. Slice the room tails, not the rim onset.
    split_bar = race_start + 3 * BAR
    bare = [(0, 0)]
    # Leave a low knock ringing after the first two. No tail after the third.
    for blow, length in ((0, 3.28), (7, 1.43)):
        hit("ground", split_bar + blow + 0.084, "A1^strike=13>2>.27>.06>0>0", length, 0.96)
    part(
        "ground",
        {
            "play": {"gate": 1},
            "synth": {
                "layers": [{"wave": "sine"}, {"wave": "sine", "ratio": 2.01, "level": "-7dB"}],
                "pitch": mod("expr.strike", 0, 1),
                "amp": "a=2ms d=162ms s=.32 r=24ms",
            },
        },
        -4.8,
        0,
        fx=["tape drive=.43 warmth=.58", "lp cutoff=640"],
    )
    # Leave the final rim and its little roll free. Gate just the
    # third kick, not the snare ghosts that follow it.
    for last_hit, next_hit, depth in ((0, 4, 0.08), (4, 7, 0.42), (7, 9, 0.08), (9, 10.14, 1)):
        bare.extend(
            [
                (split_bar + last_hit + (0.41 if last_hit == 9 else 1), 0),
                (split_bar + last_hit + (0.61 if last_hit == 9 else 1.52), depth),
                (split_bar + next_hit - 0.33, depth),
                (split_bar + next_hit - 0.026, 0),
            ]
        )
    # Switchback. G sharp and E are what the pulse left hanging in fang.
    # Turn the tail of 10 round the A and put the low F sharp underneath.
    # Let the snare go first. The pulse jumps ahead of the pick on E,
    # drops behind on G sharp and catches up on the offbeat.
    bend25 = START["switchback"]
    for lap25 in range(4):
        line25 = bend25 + lap25 * BAR
        if lap25 % 2:
            hit("brake", line25 + 10.165, "F#1^pm=.26^thump^tug=.18>0>0>-.14", 0.81, 0.98)
        # The second run jumps to a high A. The pulse catches the pick
        # an octave below, then the two land together on G sharp.
        route25 = (52, 56, 52, 56) if lap25 < 2 else (52, 56, 69, 56)
        for hop25, at25 in enumerate((6.17, 7.06, 8.25, 10.148)):
            if lap25 % 2 and hop25 in (1, 2):
                continue
            pitch25 = key(route25[hop25])
            gap25 = (-0.15, 0.127, 0.29, 0)[hop25]
            hit(
                "spur",
                line25 + at25 + 0.026,
                pitch25 + ("^pm=.14^up^ph" if hop25 == 3 else "^pm=.43"),
                (0.26, 0.26, 0.52, 0.57)[hop25],
                0.99,
            )
            hit(
                "quarry",
                line25 + at25 + gap25 + 0.026,
                ("A3" if pitch25 == "A4" else pitch25) + "^grit=.97>.53>.17^scoop=1.4>0>-.28",
                0.21 if hop25 != 3 else 0.39,
                0.99,
            )
    # Cut the cabinet ring too. Spare the next pinched string and the rim.
    for dog25, side25, db25, pan25, tone25 in [
        ("brake", False, -16.5, -0.24, "lp cutoff=1280"),
        ("spur", True, -15.2, 0.75, "hp cutoff=175"),
    ]:
        lock25 = [(0, 1)]
        for when25, _, length25, _ in events[dog25]:
            width25 = min(length25, 0.62)
            lock25.extend(
                [
                    (when25 - 0.09, 1),
                    (when25, 0),
                    (when25 + width25 - 0.115, 0),
                    (when25 + width25, 1),
                ]
            )
        part(
            dog25,
            pickup(side25),
            db25,
            pan25,
            auto={"leap": lane(lock25)},
            fx=cab(side25) + [tone25, {"type": "gain", "gain": mod("auto.leap", "0dB", -100)}],
        )
    bark25 = larynx()
    bark25["synth"]["layers"] = [
        {"wave": "pulse", "width": mod("expr.grit", 0.062, 0.17), "level": "-2dB"}
    ]
    bark25["synth"]["amp"] = "a=1ms d=23ms s=.32 r=14ms"
    part(
        "quarry",
        bark25,
        -3.4,
        -0.73,
        fx=["hp cutoff=192", "tape drive=.63 warmth=.38", "lp cutoff=4100"],
    )
    # Pursuit. Five teeth against four feet. A high pick skips across
    # the running doubles, then one low string unwinds a whole fifth.
    # Stay on the root above the bend and cut away before the four snare strokes.
    trail26 = START["vault"] - 4 * BAR
    for mark26, note26, width26 in [
        (17.155, 61, 0.48),
        (20.186, 57, 0.42),
        (22.159, 56, 0.47),
        (24.214, 54, 0.31),
        (28.213, 57, 0.41),
        (29.18, 56, 0.51),
        (32.15, 61, 0.42),
        (34.17, 57, 0.63),
        (38.14, 56, 0.42),
        (39.161, 54, 0.42),
        (42.16, 52, 0.48),
        (44.17, 54, 0.54),
    ]:
        hit("spoor", trail26 + mark26, key(note26) + "^pm=.27^up^tug=.16>0>-.09", width26, 0.97)
    hit("scent", trail26 + 42.12, "F#3^grit=.12>.45>.19>.61>.27>.86>.54>.22", 16.71, 0.91)
    hit(
        "tendon",
        trail26 + 44.19,
        "C#3^pm=.045^tug=0>.1>0>-1.96>-3.93>-4>-5.08>-5>-7.13>-7>-6.97",
        14.64,
        0.99,
    )
    reed26 = larynx()
    reed26["synth"]["layers"] = reed26["synth"]["layers"][:2]
    reed26["synth"]["amp"] = "a=12ms d=120ms s=.84 r=19ms"
    for dog26, patch26, gain26, pan26, fx26 in [
        ("spoor", pickup(True), -15.1, 0.84, cab(True) + ["hp cutoff=198"]),
        (
            "scent",
            reed26,
            -14.1,
            0.61,
            ["hp cutoff=158", "tape drive=.47 warmth=.39", "lp cutoff=3350"],
        ),
        ("tendon", pickup(False), -14.3, -0.83, cab(False) + ["hp cutoff=163", "lp cutoff=2550"]),
    ]:
        cuts26 = [(0, 1)]
        for when26, _, span26, _ in events[dog26]:
            stop26 = when26 + span26
            cuts26.extend([(when26 - 0.08, 1), (when26, 0)])
            if dog26 != "spoor":
                # Let the foot and the rim cut holes in a single held dive.
                # Don't reset the string: pull right across each gap.
                for land26 in (48, 52, 58):
                    pad26 = trail26 + land26
                    cuts26.extend(
                        [
                            (pad26 - (2.46 if land26 == 48 else 1.49), 0),
                            (pad26 - (2.11 if land26 == 48 else 1.12), 0.32),
                            (pad26 + {48: 0.11, 52: 1.99, 58: 0.11}[land26], 0.32),
                            (pad26 + {48: 0.57, 52: 2.27, 58: 0.41}[land26], 0),
                        ]
                    )
            cuts26.extend([(stop26 - 0.13, 0), (stop26, 1)])
        part(
            dog26,
            patch26,
            gain26,
            pan26,
            auto={"trailcut": lane(cuts26)},
            fx=fx26 + [{"type": "gain", "gain": mod("auto.trailcut", "0dB", -100)}],
        )
    # Corner: pull a different hand off the strings on each downbeat.
    # Leave the other hand to bark on seven. No second bark on the third lap.
    bend27 = START["corner"] + 4 * BAR
    for neck in tracks:
        if neck["name"] not in ("fence", "wire"):
            continue
        assert not neck.get("sends")
        drops27 = [(0, 0)]
        for turn27 in range(3):
            mark27 = bend27 + BAR * turn27
            left_off = turn27 != 1
            if (neck["name"] == "fence") == left_off:
                start27, end27 = -0.05, (6.76 if turn27 < 2 else 12)
            else:
                start27, end27 = (6.89 if turn27 < 2 else 1.37), 12
            drops27.extend(
                [
                    (mark27 + start27 - 0.13, 0),
                    (mark27 + start27, 1),
                    (mark27 + end27, 1),
                    (mark27 + end27 + 0.14, 0),
                ]
            )
        neck.setdefault("auto", {})["letgo"] = lane(drops27)
        neck["fx"].append({"type": "gain", "gain": mod("auto.letgo", "0dB", -96)})
    # A wound string catches on the rail. Third stroke tears down past F sharp.
    file27 = {
        "play": {"gate": 1},
        "synth": {
            "layers": [
                {"wave": "triangle", "level": "-5dB"},
                {"wave": "saw", "ratio": 1.996, "level": "-11dB"},
                {"type": "noise", "color": "pink", "level": mod("expr.grit", "-29dB", 26)},
            ],
            "pitch": mod("expr.snag", 0, 1),
            "amp": "a=1.1ms d=74ms s=.58 r=15ms",
            "filters": [{"kind": "lp", "cutoff": mod("expr.grit", 520, 3.1), "q": 1.3}],
        },
    }
    lock27 = [(0, 0)]
    for turn27, path27 in enumerate(
        (
            "7>4>1>.3>-.1>0",
            "-2>0>1>4>7>7",
            "12>11>7>7>4>1>0>-1",
        )
    ):
        onset27 = bend27 + BAR * turn27 + 7.5
        # Take the middle stroke away early for the ghost at ten.
        span27 = (2.42, 1.39, 2.42)[turn27]
        hit("burr", onset27, "F#2^grit=.21>.42>.89>.44>.96>.19^snag=" + path27, span27, 1)
        lock27.extend(
            [
                (onset27 - 0.14, 1),
                (onset27 - 0.02, 0.09),
                (onset27 + 0.51, 0.061),
                (onset27 + 0.79, 0),
                (onset27 + span27 - 0.18, 0),
                (onset27 + span27 + 0.08, 1),
            ]
        )
    part(
        "burr",
        file27,
        -14.8,
        0.28,
        auto={"burrcut": lane(lock27)},
        fx=[
            "hp cutoff=157",
            "tape drive=.72 warmth=.39",
            "filter kind=peak cutoff=1640 q=1.3 gain=3dB",
            "lp cutoff=4100",
            {"type": "gain", "gain": mod("auto.burrcut", "0dB", -96)},
        ],
    )
    assert not events
    space = [(0, 0)]
    for j in range(16):
        for x in (4, 12):
            t = START["sprint"] + j * BAR + x
            space.extend([(t - 0.79, 0), (t - 0.35, 1), (t - 0.06, 1), (t + 0.025, 0)])
    return {
        "meta": {
            "title": "The Hounds Are In",
            "artist": "chirpers",
            "track": 3,
            "album": "Rated for Violence",
        },
        "about": "The pack catches the guitars. One long rip, two barks.",
        "tempo": BPM,
        "tail": "0s",
        "event_stable": True,
        "ceiling": "-1.2dB",
        "tracks": tracks,
        "buses": {
            "pound": {"fx": ["glue threshold=-19dB ratio=2 attack=19ms release=66ms mix=.68"]},
            "walls": {
                "fx": [
                    "hp cutoff=186",
                    "reverb kind=room decay=.93s mix=1 early=.87 predelay=17ms",
                    "compressor threshold=-29dB ratio=5 attack=2ms release=116ms makeup=7dB",
                    "lp cutoff=8000",
                ]
            },
            "smash": {
                "fx": [
                    "compressor threshold=-28dB ratio=7 attack=13ms release=61ms makeup=8dB",
                    "drive shape=crush bits=10 downsample=2 mix=.47",
                    "lp cutoff=8200",
                ]
            },
            "passage": {
                "auto": {
                    "distance": lane(
                        [(0, 0.22), (hall - 1, 0.22), (hall, 1), (door - 1, 0.01), (door, 0.25)]
                    )
                },
                "fx": [
                    "hp cutoff=470",
                    "delay time=125ms feedback=.25 tone=3200 mix=1",
                    "reverb kind=room decay=.78s mix=.62 early=.74",
                    {"type": "gain", "gain": mod("auto.distance", "-7dB", 12)},
                ],
            },
        },
        "master": {
            "auto": {
                "space": lane(space),
                "bare": lane(bare),
                "stride": lane(
                    [
                        (0, 0),
                        (START["pursuit"] - 1, 0),
                        (START["pursuit"], 0.6),
                        (START["pursuit"] + 5 * BAR - 1, 0.6),
                        (START["pursuit"] + 5 * BAR, 0),
                        (START["pursuit"] + 15 * BAR - 1, 0),
                        (START["pursuit"] + 15 * BAR, 0.77),
                        (START["vault"], 1),
                        (START["fang"] - 2, 1),
                        (START["fang"], 0),
                        (door + 11 * BAR, 0),
                        (door + 14 * BAR, -1.5),
                        (START["sprint"] - 1, -1.5),
                        (START["sprint"], 0.74),
                        (START["vaulted"], 1),
                        (START["yard"] - 2, 1),
                        (START["yard"], 0),
                    ]
                ),
                "stop": lane([(0, 0), (END - 2.96, 0), (END - 2.68, 1)]),
                "reach": lane(
                    [
                        (0, 0),
                        (START["pursuit"], 0),
                        (START["vault"], 1),
                        (START["fang"], 1),
                        (START["switchback"], 0.34),
                        (hall, 1),
                        (door, 0.75),
                        (START["sprint"], 0.42),
                        (START["vaulted"], 1),
                        (START["yard"], 1),
                        (START["yard"] + 2 * BAR, 0),
                    ]
                ),
            },
            "fx": [
                "hp cutoff=29",
                {
                    "type": "filter",
                    "kind": "peak",
                    "cutoff": 192,
                    "q": 1.3,
                    "gain": mod("auto.reach", "0dB", 2.6),
                },
                {
                    "type": "filter",
                    "kind": "peak",
                    "cutoff": 413,
                    "q": 1.04,
                    "gain": mod("auto.reach", "0dB", -2.85),
                },
                "filter kind=peak cutoff=340 q=.91 gain=-2.3dB",
                {
                    "type": "filter",
                    "kind": "peak",
                    "cutoff": 195,
                    "q": 1.18,
                    "gain": mod("auto.space", "0dB", -7.6),
                },
                "glue threshold=-14dB ratio=2 attack=27ms release=82ms mix=.67",
                "gain gain=4dB",
                "limiter ceiling=-1.7dB release=64ms",
                {"type": "gain", "gain": mod("auto.stride", "1.7dB", 0.84)},
                {"type": "gain", "gain": mod("auto.stop", "0dB", -120)},
                {"type": "gain", "gain": mod("auto.bare", "0dB", -32)},
            ],
        },
    }


if __name__ == "__main__":
    out = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).resolve().parents[3] / "songs/chirpers17-t3.yaml"
    )
    out.write_text(json.dumps(build(), indent=2) + "\n")
