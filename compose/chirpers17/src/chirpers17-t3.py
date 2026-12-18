"""Rated for Violence 03. One long rip, two barks. The Hounds Are In."""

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
            if style == "rip":
                pitch += "," + key(p + 7)
            if style == "lead" and i:
                pitch = key(p + 12)
            expr = f"^pm={pm:.4f}^up={int(t % 4 in (1, 3))}"
            if t in tensions:
                # Pick first. Bend both strings against the pull, then slip the chain.
                force = tensions[t] * (0.91 if i else 1.0)
                expr += f"^tug=0>0>{force:.3f}>{0.77 * force:.3f}>-.11>0"
            if style == "tooth":
                expr += "^ph"
            if style == "dead":
                expr += "^dead"
            vel = (0.95 if accent else 0.79) + 0.043 * math.sin(t * 1.73 + i)
            hit(name, t + lag, pitch + expr, d * (0.963 if i else 1), vel)
        if not palm_only and style not in ("dead", "lead", "tooth"):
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
            hit("heel", b + x, "k", 0.66, vel)
        for x in [8] if half else [4, 12]:
            hit("snap", b + x + 0.031, "rs" if j % 4 == 3 else "s", 0.71, 0.97)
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
                if turn == 0:
                    for x, p, d, s in [(0, 57, 6.8, 0), (7, 56, 2.2, 1), (10, 52, 5.6, 2)]:
                        say(b + x, p, d, style=s)
                if turn == 1:
                    say(b, 59, 11.78, style=3)
                if turn == 2:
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
            for x, p, d, style in pat:
                chord(b + x, p, d, style, x == 0 or style == "rip")
            if label == "yard" and last:
                for x in kicks:
                    hit("heel", b + x, "k", 0.66, 0.97)
                hit("snap", b + 4, "s", 0.75, 0.95)
            else:
                kit(b, j, kicks, label, fill)

    tracks = []

    def part(name, patch, gain, pan=0, **kwargs):
        tracks.append(
            {
                "name": name,
                "patch": patch,
                "score": score(events.pop(name)),
                "pan": pan,
                "gain": f"{gain}dB",
                **kwargs,
            }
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
    part(
        "throat",
        larynx(),
        -12,
        auto={"phrase": lane(sorted(vowels)), "lips": lane(sorted(lips)), "breath": lane(breaths)},
        fx=[
            {
                "type": "talkbox",
                "kind": "banshee",
                "vowel": mod("auto.phrase", 0, 1),
                "jaw": mod("auto.lips", 0, 1),
                "drive": mod("auto.lips", 0.16, 0.66),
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
        auto=race(),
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
