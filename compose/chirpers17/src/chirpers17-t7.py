"""Black Mass Transit. Rated for Violence 07. Two beats to a bar, three to a beat."""

import json
import math
import sys
from collections import defaultdict
from pathlib import Path

BPM = 144
BAR = 12
FORM = [
    ("ticket", 8),
    ("grade", 16),
    ("express", 16),
    ("hymn", 16),
    ("transfer", 8),
    ("tunnel", 20),
    ("descent", 16),
    ("air", 12),
    ("ignition", 12),
    ("summit", 16),
    ("terminal", 16),
]
START = {}
END = 0
for section, bars in FORM:
    START[section] = END
    END += bars * BAR

FEET = (0, 3, 4, 8, 10)
FARE = (31, 34, 33, 31, 38)
LONG = (2.38, 0.7, 1.13, 0.84, 1.58)
# Four lines, with a full bar to let the air out of the last note.
HYMN = (
    ((0, 62), (4, 65), (6, 67)),
    ((0, 70), (8, 69), (10, 67)),
    ((0, 65), (6, 62), (10, 60)),
    ((0, 62),),
    ((0, 62), (3, 65), (4, 67), (8, 70)),
    ((0, 72), (6, 70), (8, 69)),
    ((0, 65), (4, 69), (6, 67)),
    ((0, 67),),
)
ROOTS = (31, 34, 29, 38, 31, 39, 36, 31)
# The guard cuts the air twice. Keep the same short-long swing both sides of six.
PUNCH = ((41, 43, 34, 33), (41, 43, 33, 31), (34, 33, 31, 38), (34, 33, 31, 37))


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
    p, pu, coil, stiff = (0.156, 0.126, 0.43, 0.299) if right else (0.107, 0.064, 0.29, 0.35)
    return {
        "extends": (
            f"m8 layers.0.pick={p} layers.0.pickup={pu} "
            f"layers.0.stiff={stiff} layers.0.coil={coil} layers.0.pick_hard=.89"
        ),
        **(
            {
                "synth": {
                    "pitch": {
                        "value": 0,
                        "mod": [
                            {"src": "env.bite", "amount": 0.15},
                            {"src": "rand", "amount": 0.05},
                            {"src": "lfo.vib", "amount": 0.2},
                            {"src": "expr.haul", "amount": 1},
                        ],
                    }
                }
            }
            if right
            else {}
        ),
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
            "model": "modern" if right else "5150",
            "gain": 0.68 if right else 0.66,
            "tight": 113 if right else 121,
            "boost": "4dB",
            "bass": 0.53,
            "mid": 0.52,
            "treble": 0.62,
            "presence": 0.61,
            "resonance": 0.58,
            "sag": 0.19,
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
            "length": "78ms",
            "breakup": 0.4,
            "room": 0.05,
        },
        "width width=0",
        "hp cutoff=74",
        "filter kind=peak cutoff=430 q=.93 gain=-5.6dB",
        "filter kind=peak cutoff=2850 q=1.2 gain=-2.7dB",
        "filter kind=highshelf cutoff=4320 gain=-3.8dB",
        "filter kind=peak cutoff=170 q=1 gain=3dB",
        "lp cutoff=8000",
        "gate threshold=-49dB attack=.23ms hold=12ms release=24ms",
    ]


def whistle():
    # The top end loses pressure before the foot of the note.
    return {
        "play": {"gate": 1},
        "synth": {
            "layers": [
                {
                    "type": "pipe",
                    "pipe": {
                        "kind": "calliope",
                        "wind": mod("expr.wind", 0.37, 0.62),
                        "swell": mod("expr.door", 0.12, 0.87),
                        "chiff": 0.73,
                        "tremulant": mod("expr.door", 0.09, 0.5),
                        "reed": 0.56,
                        "stops": 0.79,
                    },
                },
                {
                    "wave": "saw",
                    "semi": -12.05,
                    "unison": 3,
                    "level": "-10dB",
                    "spread": 0.47,
                    "detune": 0.15,
                },
                {"wave": "sine", "semi": 0.04, "level": "-8dB"},
            ],
            "pitch": mod("expr.valve", 0, 1),
            "amp": "a=3ms d=113ms s=.78 r=42ms",
        },
    }


def organ():
    return {
        "synth": {
            "layers": [
                {
                    "type": "pipeorgan",
                    "pipeorgan": {
                        "kind": "bombarde",
                        "chiff": 0.7,
                        "spread": 0.82,
                        "nave": 0.24,
                        "swell": mod("expr.rise", 0.25, 0.73),
                        "mixture": mod("expr.rise", 0.16, 0.78),
                        "tremulant": 0.19,
                    },
                },
                {
                    "type": "pipeorgan",
                    "pipeorgan": {"kind": "bourdon", "spread": 0.24, "nave": 0.13, "chiff": 0.6},
                    "level": "-7dB",
                    "semi": -12,
                },
            ],
            "amp": "a=9ms d=220ms s=.88 r=93ms",
            "pitch": mod("expr.sag", 0, 1),
        }
    }


def valve():
    return {
        "synth": {
            "layers": [
                {"wave": "sine", "name": "cam", "ratio": 3.41, "audible": False},
                {"wave": "sine", "pm": [{"from": "cam", "depth": mod("expr.slip", 0.1, 4.7)}]},
                {"type": "noise", "color": "pink", "level": "-15dB"},
            ],
            "filters": [{"kind": "lp", "cutoff": mod("expr.slip", 1300, 2.1), "q": 1.1}],
            "pitch": mod("expr.slip", 0, 21),
            "amp": "a=.37ms d=51ms s=.025 r=33ms",
        }
    }


def build():
    notes = defaultdict(list)

    def play(k, t, p, d, v):
        notes[k].append((t, p, d, v))

    def bass_first(j, x):
        # Four pairs under the long right-hand climb, between the
        # whistle pickup and the two hands catching the last D.
        return (j, x) in ((10, 4), (10, 8), (11, 0), (11, 4))

    def pair(t, p, d, palm, stroke="down"):
        tap = label == "ignition" and bass_first(j, t - b)
        for h, k in enumerate(("iron", "rust")):
            # Right wrist drags behind the downbeat, catches up on the short upstroke.
            lag = (0.042 + 0.019 * math.cos(t * 2.1)) if h else 0.008 * (1 + math.sin(0.82 * t))
            mute = min(0.999, max(0.01, palm + 0.058 * math.sin(0.51 * t + h)))
            pitch = key(p)
            if stroke == "open":
                pitch += "," + key(p + (12 if h else 7))
            exp = f"^pm={mute:.3f}^up={int(stroke in ('up', 'ghost'))}"
            if stroke == "ghost":
                exp += "^dead"
            if stroke == "ring":
                exp += "^ph"
            vel = {"open": 0.96, "down": 0.88, "up": 0.78, "ghost": 0.6, "ring": 0.9}[stroke]
            span = d * (0.94 if h else 1)
            if tap and not h:
                continue
            if label == "ignition" and not h and bass_first(j, t - b - 1):
                lag += 0.081
                exp = "^pm=.08^up=0^thump=.86"
                span, vel = min(span, 1.54), 0.98
            if label == "ignition" and j == 6 and t == b + 8:
                # Snap a high G over the low one. The other wrist
                # stays on the low string until both open on D.
                pitch = "G2" if h else "G1"
                exp = "^pm=.08^up=0^thump=.92"
                vel = 0.99
            if label == "ignition" and h and j >= 8:
                # Let the right hand climb against the six short strokes on the left.
                # Hold the third climb into the next bar, then stop on D.
                x = t - b
                if j == 11 and x <= 5 or x in (4, 5):
                    continue
                if x == 1:
                    pitch = "G2,D3"
                    path = (
                        "0>0>.2>1>2.98>3>.1>-.1",
                        "0>.1>2.6>3>4.2>6.94>7",
                        "0>0>.17>2.97>3>3.29>5>6.96>7>7.12>10.1>12>12.1",
                    )[j - 8]
                    exp = "^pm=.06^move^haul=" + path
                    span, vel = (6.46, 6.63, 18.51)[j - 8], 0.98
                if j == 10 and x >= 8:
                    continue
            if label == "summit" and j < 3 and h and t == b + 4:
                # Keep all five picks on the left. On the right, unwind
                # the octave into the brass, then catch the low stroke.
                pitch = key(p + 12)
                path = (
                    "0>.03>-.2>-1.4>-2>-2.08>-2>-2",
                    "0>0>-.14>-2>-2.04>-.97>0>0",
                    "0>.05>0>-.15>-1.9>-2.1>-2>-2",
                )[j]
                exp = "^pm=.04^move^haul=" + path
                span, vel = 3.54, 0.97
            if label == "summit" and j == 3 and h and t == b + 10:
                # Stop the low A on the middle drum. Leave the high A to the left hand.
                pitch = "A1"
                exp = "^pm=.96^dead^up^thump=.92"
                lag, span, vel = 0.092, 0.36, 0.99
            if label == "terminal" and 9 <= j <= 14:
                # Keep the C under the moving pick. The long hand trades
                # sides on each answer and skips the jab across the rail.
                side = (j // 2) % 2
                if j in (9, 10, 13, 14) and h == side:
                    if t - b in (3, 4, 8):
                        continue
                    if t == b:
                        pitch = "C2,G2"
                        exp = "^pm=.027^up=0^thump=.79"
                        span, vel = (9.59 if j in (10, 14) else 8.76), 0.97
                if h != side and t == b + 8:
                    exp = "^pm=.77^thump=.94"
                    span, vel = 0.65, 0.98
            if label == "tunnel" and j >= 12:
                # Pull across the two sleepers. One hand stays on the
                # downstroke while the other catches the returning G.
                q, r = divmod(t - START["tunnel"], 8)
                # Open a hole on the second run. The bass still plays
                # both sleepers before the whistle drops into the gap.
                if q in (21, 25) and r in (0, 1):
                    continue
                if h == q % 2 and r == 1:
                    continue
                if h == q % 2 and r == 0:
                    pitch += "," + key(p + (12 if h else 7))
                    span = 3.71 if q % 3 == 0 else 2.98
                    if q in (18, 19, 20):
                        # Stay on the fret until the next clipped answer.
                        span = (4.49, 4.08, 4.58)[q - 18]
                    exp = "^pm=.065^up=0"
                    vel = 0.96
            play(k, t + lag, pitch + exp, span, vel + 0.03 * math.sin(0.47 * t + h))
        if stroke not in ("ghost", "ring"):
            if label == "tunnel" and j >= 12 and (t - START["tunnel"]) % 8 in (0, 1):
                d = 0.44 if (t - START["tunnel"]) % 8 == 0 else 0.69
                if (t - START["tunnel"]) % 8:
                    palm = 0.4
            jump = label == "tunnel" and t == START["tunnel"] + 169
            if jump:
                # Let the upper G ring across the empty guitar beat.
                p, d, palm = p + 12, 1.78, 0.04
            if label == "tunnel" and t == START["tunnel"] + 201:
                # The second G catches the kick and releases into the scrape.
                d, palm = 1.48, 0.08
            if tap:
                # Climb an octave in four plucks against the low left
                # replies. Snap a high harmonic over each stopped note.
                p = (34, 41, 43, 46)[int((t - START["ignition"] - 124) // 4)]
                d, palm = 0.82, 0.03
            play(
                "traction",
                t + (0.008 if tap else 0.025),
                (key(p) + "," + key(p + 24) if tap else key(p)) + f"^pm={palm * 0.47:.3f}",
                d + 0.036,
                0.98 if jump or tap else 0.96 if stroke == "open" else 0.81,
            )

    def sing(t, p, d, style="call", v=0.9, *, voice="boiler"):
        curve = {
            "call": "-.88>.17>0>0>-.1",
            "drop": "0>0>0>-.28>-.93>-1",
            "sigh": "-.39>0>0>.1>-.05>0>-.29",
            "lift": "-4>-.99>.14>0>0",
        }[style]
        air = ".46>.71>.97>.84>.64" if style == "sigh" else ".94>.99>.81>.73>.51"
        play(voice, t, key(p) + f"^valve={curve}^wind={air}^door=.18>.86>.41>.99>.27", d, v)

    def bank(t, p, d, broad=False, v=0.85):
        name = key(p)
        if broad:
            name += "," + key(p + 7)
        play("chapel", t, name + "^rise=.13>.39>.85>.97>.33", d, v)

    def rod(t, p=45, v=0.79):
        play("piston", t, key(p) + "^slip=1>.21>.11>.05>0", 0.77, v)

    def reply(b, line):
        # The guard answers the whistle on a bent string. Put the pick
        # just behind the valves and climb into the note from below.
        for i, (x, p, d) in enumerate(line):
            pull = "-.11>0>0>-.06" if d < 2 else "-1.9>-.54>.07>0>0>-.16"
            play(
                "signal",
                b + x + 0.054,
                key(p) + f"^climb={pull}^up={i % 2}^pm=.04",
                d,
                0.91 if not i else 0.84,
            )

    def whistle_stop(b, turn, low=False):
        # Two clipped calls on one breath. Leave the paired downstrokes to the band.
        first, second, end = ((74, 77, 79), (82, 81, 79), (77, 74, 72), (74, 73, 67))[turn]
        shift = 12 if low else 0
        if low:
            # Let the kick strike before the two teeth engage.
            reply(b, ((0.74, first - shift, 0.56), (1.76, second - shift, 0.51)))
        else:
            reply(b, ((0.17, first - shift, 0.68), (1.42, second - shift, 0.83)))
        # Bend out of the last low pair and flick the note down to the platform.
        scoop = "-1>-.2>.08>0>0>-.2>-.45" if turn != 3 else "-.24>0>0>.08>0>-2>-5"
        play(
            "signal",
            b + 9.27,
            key(end - shift) + f"^climb={scoop}^pm=.12",
            1.97 if turn == 3 else 1.43,
            0.96,
        )

    def answer(b, turn):
        reply(
            b,
            (
                ((0, 74, 2.08), (3, 77, 0.67), (4, 79, 0.87), (8, 74, 1.33)),
                ((1, 82, 2.87), (7, 81, 1.43), (9, 79, 2.54)),
                ((0, 77, 2.36), (4, 74, 1.15), (7, 72, 2.84)),
                ((0, 74, 3.71), (8, 73, 1.12), (10, 67, 1.54)),
            )[turn],
        )

    def train(b, j, kicks, fast=False, roll=False, thin=False):
        for x in sorted(set(kicks)):
            play("wheel", b + x, "k", 0.64, 0.98 if x in (0, 8) else 0.83)
            if b < START["descent"] or b >= START["ignition"]:
                play(
                    "bogie",
                    b + x + 0.017,
                    "A1^hit=27>6.8>2>.1>-.24>-.6",
                    0.81,
                    1 if x in (0, 8) else 0.79,
                )
        for x in (3, 6, 9) if fast else (6,):
            if b < START["descent"] or b >= START["ignition"]:
                skin = (
                    key((53, 52, 53, 51)[j % 4]) + "^hit=5.7>1>.21>-.18>-.49^buzz=1>.72>.54>.27>.14"
                )
                length = 1.63
                if label == "transfer" and j >= 4 or label == "tunnel":
                    # Push a thumb into the head on the way back up.
                    if label == "transfer" and j == 7:
                        skin = "G2^hit=12>3>0>-.16>-1^buzz=.13>.03>-.15>-.27"
                        length = 0.57
                    elif j % 4 == 3:
                        skin = "D3^hit=8>1.2>.09>0>-.2^buzz=1>.68>.31>.09>-.18"
                        length = 0.79
                    elif j % 2 == 0:
                        skin = "B2^hit=8.2>.88>.05>-.11>-.36>-.78^buzz=.96>.53>.26>.14>.06>-.21"
                        length = 1.54
                    else:
                        skin = "C3^hit=6.7>.61>0>-.4^buzz=.9>.54>.07>-.21"
                        length = 0.82
                if label == "tunnel" and j in (13, 15, 17, 19):
                    skin = (
                        key(43 if j in (13, 19) else 38)
                        + "^hit=10>2.1>.31>0>-.36>-.83^buzz=.33>-.13>.14>-.24"
                    )
                    length = 1.34
                play("drum", b + x + 0.046, skin, length, 0.99 if x == 6 else 0.57)
            play(
                "hammer",
                b + x + 0.04,
                "rs" if x == 6 and j % 4 == 3 else "s",
                0.76,
                0.97 if x == 6 else 0.73,
            )
        if label == "summit" and j == 3:
            # Three brass bends answered by three pitched skins. Leave the
            # wires on the floor head but cut them before the returning G.
            for i, x in enumerate((9.069, 10.069, 11.069)):
                play("hammer", b + x, ("t2", "ft", "s")[i], 0.72, 0.68 + i * 0.13)
                play(
                    "rack",
                    b + x + (0.014, -0.032, -0.056)[i],
                    ("D4", "A3", "D3")[i] + "^hit=9>2.3>.31>-.1>-.94^buzz=.54>.19>-.17>-.36>-.56",
                    (0.31, 0.46, 0.49)[i],
                    (0.91, 0.97, 0.99)[i],
                )
        elif roll:
            for i, x in enumerate((9, 10, 11) if not fast else (10, 11)):
                play("hammer", b + x + 0.069, ("t2", "ft", "s")[i], 0.72, 0.68 + i * 0.13)
        elif j % 2:
            play("hammer", b + 5.066, "g", 0.51, 0.43)
        for x in range(0, BAR, 4 if thin else 2):
            kind = (
                "c"
                if x == 0 and j % 4 == 0
                else "rb"
                if fast and x % 6 == 0
                else "rd"
                if fast
                else "oh"
                if x == 10
                else "h"
            )
            play("cinder", b + x + 0.038 * (x % 6 != 0), kind, 0.58, 0.78 if x % 6 == 0 else 0.54)

    def steal(b, turn, peak):
        root = ROOTS[4 + turn]
        pair(b, root, 1.69, 0.16, "open")
        for i, (x, p) in enumerate(zip((3, 4, 7, 8), PUNCH[turn], strict=True)):
            pair(
                b + x,
                p,
                0.58 if not i % 2 else (1.17 if x == 4 else 1.67),
                0.73 if not i % 2 else 0.24,
                "up" if not i % 2 else "down",
            )
        # Give the organ the gaps, not the attack. In the reprise, sustain under the pair.
        if peak:
            bank(b, root + 12, 10.76, True, 0.73)
        else:
            bank(b, root + 12, 2.27, True)
            bank(b + 5, root + 19, 0.59, False, 0.64)
            bank(b + 10, (53, 55, 50, 49)[turn], 1.52, False, 0.91)
        if turn < 3:
            pair(b + 10, root, 0.64, 0.97, "ghost")
        else:
            rod(b + 10, 49)
        return [0, 4, 8] if not peak else [0, 3, 4, 7, 8]

    def tune(b, j, peak=False):
        line = HYMN[j % 8]
        if peak and j >= 12:
            line = (
                ((0, 74), (6, 72), (8, 70)),
                ((0, 69), (8, 70)),
                ((0, 65), (6, 67)),
                ((0, 67),),
            )[j - 12]
        if not peak and j >= 12:
            # Leave just the first call; let the muted pair finish it.
            sing(b, line[0][1], 2.18 if j < 15 else 2.72, "drop" if j == 15 else "call")
            return
        for i, (x, p) in enumerate(line):
            stop = line[i + 1][0] if i + 1 < len(line) else 12
            # Play short calls on the approach; keep the long breath for the top.
            length = stop - x - 0.23
            if not peak and j < 8:
                length = min(length, 2.54 if x == 0 else 1.42)
            sing(b + x, p, length, "sigh" if length > 5.5 else "call")

    for label, bars in FORM:
        for j in range(bars):
            b = START[label] + BAR * j
            turn = j % 4
            last = j == bars - 1
            if label in ("ticket", "transfer", "terminal"):
                # No guitar on the snare. G, Bb A ... G D. The answer sags a semitone.
                offset = 5 if label == "terminal" and j >= 8 else 0
                exchange = label == "transfer" or label == "terminal" and j in (6, 7)
                for i, (x, n, d) in enumerate(zip(FEET, FARE, LONG, strict=True)):
                    p = n + offset
                    if i == 0 and not last:
                        d = (2.38, 1.11, 2.67, 0.73)[turn]
                    if label == "transfer" and last and i == 0:
                        # Hold the low chord against the whistle pickup.
                        d = 3.94
                    if turn in (1, 3) and i == 4:
                        p -= 1
                    if label == "terminal" and last and i == 4:
                        continue
                    if exchange and i in (1, 2):
                        sing(b + x, p + 24, d)
                    else:
                        pair(
                            b + x,
                            p,
                            d,
                            (0.08, 0.8, 0.94, 0.94, 0.33)[i],
                            ("open", "up", "down", "down", "down")[i],
                        )
                    if i == 3 and turn % 2 and not (label == "terminal" and last):
                        # Leave space before the guitar picks Db.
                        hold = 1.41 if label == "transfer" or label == "ticket" and j >= 4 else 3.59
                        sing(b + x, 62 + offset, hold, "drop")
                    if i == 4 and turn % 2 == 0:
                        sing(b + x, p + 24, d)
                if label == "terminal":
                    if j in (9, 13):
                        # Two short questions. The last one climbs into the answer.
                        reply(b, ((1.18, 65, 0.69), (2.42, 62 if j == 9 else 67, 1.32)))
                    if j == 14:
                        reply(b, ((3.23, 74, 5.87),))
                if label == "transfer" and j >= 4:
                    # Pass the pipe's Bb A across the amps in reverse. The
                    # last two high notes land on the missing rim and its echo.
                    side = j % 2
                    for i, p in enumerate(((57, 58), (62, 61), (57, 58), (65, 62))[j - 4]):
                        name = ("iron", "rust")[(side + i) % 2]
                        play(
                            name,
                            b + 6.032 + i * 0.92,
                            key(p) + f"^up={i}^pm=.08",
                            0.39 if not i else 0.81,
                            0.99,
                        )
                if turn == 2:
                    bank(b, 43 + offset, 4.97, True)
                if label == "terminal" and j in (0, 1, 4, 5, 8, 9):
                    bank(b, 43 + offset, 2.48, True)
                    bank(b + 6, 46 + offset, 1.25)
                if label == "terminal" and last:
                    play("hammer", b + 6.04, "s", 0.67, 0.97)
                    for x in (0, 3, 4, 8):
                        play("wheel", b + x, "k", 0.65, 0.95)
                        play(
                            "bogie",
                            b + x + 0.017,
                            "A1^hit=27>6.8>2>.1>-.24>-.6",
                            0.81,
                            1 if x in (0, 8) else 0.79,
                        )
                    play(
                        "drum",
                        b + 6.046,
                        "Eb3^hit=5.7>1>.21>-.18>-.49^buzz=1>.72>.54>.27>.14",
                        1.63,
                        0.99,
                    )
                else:
                    train(b, j, [0, 4, 8, 10] if turn % 2 == 0 else [0, 3, 8], roll=turn == 3)
                if turn % 2 == 0:
                    rod(b + 2)
            elif label == "grade" and j >= 12:
                # Two whistles from the far end. The driver repeats them
                # backwards through the open door, an octave down.
                whistle_stop(b, turn, True)
                second, first = ((53, 50), (57, 58), (50, 53), (49, 50))[turn]
                sing(b + 3.35, second, 0.69, "drop" if turn == 1 else "call", voice="driver")
                sing(
                    b + 4.76,
                    first,
                    0.81 if turn != 3 else 3.39,
                    "lift" if turn == 3 else "drop",
                    voice="driver",
                )
                if j % 2:
                    sing(b + 7, 62 - turn, 4.72, "lift")
                # The linkage strikes the valve under each answer.
                rod(b + 3.34, second - 12, 0.84)
                rod(b + 4.75, first - 12, 0.91)
                pair(
                    b,
                    31,
                    (1.18, 0.74, 1.03, 8.18)[turn],
                    0.09 if turn == 3 else 0.74,
                    "open" if turn == 3 else "down",
                )
                kicks = [0]
                if turn < 3:
                    for x, n in [(6.89, 34), (8, 33)] if turn != 2 else [(7.48, 31)]:
                        pair(b + x, n, 0.72, 0.93, "down" if x != 8 else "up")
                        kicks.append(x)
                    rod(b + 10.98, 43, 0.64)
                train(b, j, kicks, thin=True)
            elif label == "grade":
                # The same low pickups keep circling under four different starts.
                for x in (0, 2, 3, 6, 8, 9):
                    if turn == 3 and x > 6:
                        continue
                    p = (31, 34, 33, 37)[turn] if x in (0, 6) else 31
                    pair(
                        b + x,
                        p,
                        1.29 if x % 6 == 0 else 0.73,
                        0.49 if x % 6 == 0 else 0.94,
                        "ghost" if x == 2 else "down",
                    )
                for x in (1, 5, 7, 11):
                    rod(b + x, 48 if x < 6 else 43, 0.61)
                if j % 2:
                    sing(b + 7, 62 - turn, 4.72, "lift")
                if turn == 0:
                    bank(b, 43, 9.83)
                if 4 <= j < 12:
                    # Two strokes against three pairs on the foot.
                    if j < 8:
                        reply(
                            b,
                            (
                                (0, 67, 1.46),
                                (3, 70, 0.84),
                                (4, 69, 1.05),
                                (8, 67, 1.14),
                                (10, 74 - turn % 2, 1.46),
                            ),
                        )
                    else:
                        answer(b, turn)
                train(b, j, [0, 3, 8, 9], roll=turn == 3)
            elif label == "express" and j < 8:
                # Hear the same exchange in the undercarriage. A wide
                # chord, then two strokes tight enough to throw sparks.
                stride = (31, 34, 33, 38)[turn]
                row = [(0, stride, 3.38 if j < 4 else 1.31, "open")]
                if j >= 4:
                    row.extend([(2, 31, 0.68, "down"), (3, 31, 0.67, "up")])
                if turn != 3:
                    row.append((4.5, 31, 0.81, "ghost"))
                row.extend([(7, 31, 0.73, "down"), (8, 31, 1.36 if j % 2 == 0 else 0.68, "up")])
                if j in (2, 4, 6):
                    row.append((10, 38, 1.39, "open"))
                for x, n, d, hand in row:
                    pair(b + x, n, d, 0.08 if hand == "open" else 0.91, hand)
                if turn in (1, 3):
                    answer(b, turn)
                else:
                    sing(b + 1.41, 67 if turn == 0 else 65, 3.63, "sigh", voice="driver")
                    sing(b + 9.73, 62 if j < 4 else 61, 1.72, "drop", voice="driver")
                    if turn == 0:
                        sing(b, 67, 10.41, "sigh")
                    else:
                        for i, x in enumerate((0, 4, 8)):
                            sing(b + x, (70, 69, 65)[i], 3.49)
                # Push the last pair onto the grid before the roll.
                # This also brings the crusher back in phase.
                for x in (5, 11) if j == 7 else (5.17, 11.17):
                    rod(b + x, 43)
                train(
                    b, j, [x for x, _, _, hand in row if hand != "ghost"], fast=j >= 4, roll=j == 7
                )
            elif label == "express" and 10 <= j < 14:
                # Throw out the ticking wheel. Put two Gs together,
                # then push them apart to bring back the first bar.
                rows = (
                    [(0, 31), (1, 31), (4, 34), (5, 33), (8, 31), (9, 38)],
                    [(0, 31), (1, 31), (4, 34), (5, 33), (8, 31), (9, 37)],
                    [(0, 31), (3, 34), (4, 33), (8, 31), (10, 38)],
                    [(0, 31), (3, 34), (4, 33), (8, 31), (10, 37)],
                )
                row = rows[j - 10]
                for x, n in row:
                    hold = x in (9, 10) or (x == 0 and j >= 12)
                    pair(
                        b + x,
                        n,
                        1.68 if hold else 0.62 if x in (0, 3, 4, 8) else 1.03,
                        0.11 if hold else 0.88,
                        "open" if hold else "up" if x == 1 else "down",
                    )
                if j == 10:
                    sing(b + 1.73, 65, 3.62, "sigh", voice="driver")
                    for i, x in enumerate((0, 4, 8)):
                        sing(b + x, (70, 69, 65)[i], 3.49)
                if j == 12:
                    sing(b, 67, 10.41, "sigh")
                if j == 12:
                    reply(b, ((2, 67, 1.22), (8, 74, 1.37), (10, 77, 1.23)))
                if j == 13:
                    answer(b, turn)
                train(b, j, [x for x, _ in row], thin=True)
            elif label == "express":
                for x in range(0, BAR, 2):
                    p = 31 if x % 6 else (31, 33, 34, 38)[turn]
                    pair(b + x, p, 1.19, 0.74, "up" if x in (2, 8) else "down")
                if turn == 0:
                    sing(b, 67, 10.41, "sigh")
                if turn == 2:
                    for i, x in enumerate((0, 4, 8)):
                        sing(b + x, (70, 69, 65)[i], 3.49)
                if j >= 8:
                    bank(b, ROOTS[j % 8] + 12, 10.72)
                if turn in (1, 3):
                    answer(b, turn)
                elif j >= 8:
                    reply(b, ((2, 67 + turn, 1.49), (8, 74, 1.4), (10, 77, 1.43)))
                for x in (1, 7):
                    rod(b + x)
                train(b, j, [0, 2, 4, 8, 10], fast=True, roll=turn == 3)
            elif label in ("hymn", "summit"):
                root = ROOTS[j % 8]
                peak = label == "summit"
                if j >= 12:
                    kicks = steal(b, turn, peak)
                elif peak:
                    for i, (x, n, d) in enumerate(zip(FEET, FARE, LONG, strict=True)):
                        pair(
                            b + x,
                            root + n - 31,
                            d,
                            0.11 if i == 0 else 0.82,
                            "open" if i == 0 else "down",
                        )
                    kicks = [0, 4, 8, 10]
                else:
                    pair(b, root, 5.19, 0.08, "open")
                    pair(b + 7, root, 1.24, 0.93)
                    pair(b + 9, root + 7, 2.54, 0.21, "open")
                    kicks = [0, 7, 9]
                # A low bar of pipes opens onto a high answer. Later the
                # pipes run below the complete whistle line in threes.
                if peak and 4 <= j < 12 or not peak and 8 <= j < 12:
                    for x, r in zip((0, 4, 8), (0, 7, 12 if turn < 2 else 10), strict=True):
                        bank(b + x, root + 12 + r, 1.61 if x == 4 else 2.93, False, 0.91)
                elif j < 12:
                    bank(b, root + 12, 10.76, True, 0.78)
                if peak or j < 8 or j >= 12:
                    tune(b, j, peak)
                if not peak and 8 <= j < 12:
                    answer(b, turn)
                if not peak and 4 <= j < 8:
                    reply(b, ((7, (67, 69, 70, 74)[turn], 3.75),))
                if peak and 8 <= j < 12:
                    # Take a short, falling shadow of the whistle.
                    reply(b, ((0, (82, 79, 77, 74)[turn], 3.92), (7, (81, 77, 74, 73)[turn], 3.5)))
                if peak and j >= 12:
                    whistle_stop(b, turn)
                if j % 2:
                    rod(b + 5, 48, 0.72)
                train(b, j, kicks, roll=turn == 3 and j < 12, thin=j >= 12 and not peak)
            elif label == "tunnel":
                # Follow the paired sleepers in a cycle of eight against the bar of twelve.
                # The hand cuts off a stroke just before the backbeat.
                for x in range(BAR):
                    q, k = divmod(j * BAR + x, 8)
                    if k in (0, 1, 5):
                        base = (31, 31, 34, 31, 33, 31)[q % 6]
                        if j < 8 or j >= 12:
                            pair(
                                b + x,
                                base,
                                0.51 if x == 5 else 0.68 if k == 0 else 1.49,
                                0.84,
                                "up" if k == 1 else "down",
                            )
                        else:
                            bank(b + x, base + 12, 0.51 if x == 5 else 0.7 if k == 0 else 1.54)
                    if k in (3, 7):
                        rod(b + x, 43 + turn)
                if turn == 1:
                    # Same breath, longer descent. Answer the hand on F and D.
                    sing(b + 3, (58, 65, 62, 61, 58)[j // 4], 7.78, "drop")
                if 8 <= j < 12:
                    # Answer just the two rising calls in the gap between trains.
                    reply(
                        b,
                        (
                            (2.18, (62, 70, 65, 62)[turn], 0.63),
                            (3.42, (65, 69, 62, 61)[turn], 0.82),
                        ),
                    )
                # The sleepers keep moving across the bar; the foot stays in six.
                train(b, j, [0, 8] if j % 2 else [0, 3, 8, 10], roll=turn == 3)
            elif label == "descent":
                p = (38, 37, 34, 31)[turn]
                if j == 5:
                    # Let the air out of the pipes over the missing reply.
                    # Fall from the C sharp to the next B flat on the same breath.
                    play(
                        "chapel",
                        b,
                        "C#3,G#3^rise=.31>.88>.56>.44>.27>.61>.78>.23"
                        "^sag=0>0>0>-.06>-.12>-.38>-1.65>-2.91>-3",
                        11.74,
                        0.94,
                    )
                    # Keep the wheel turning behind a closed grille so the
                    # crusher catches the same tooth when the shutter opens.
                    for x in (0, 3, 4, 8, 10):
                        rod(b + x, 43 + 2 * (x % 2))
                    play("wheel", b, "k", 0.64, 0.98)
                    continue
                if j < 8:
                    bank(b, p + 12, 5.55, True)
                    bank(b + 8, 43, 2.78)
                    if j >= 4:
                        if j == 6:
                            reply(b, ((8, 67, 1.64),))
                        else:
                            reply(b, ((0, p + 36, 4.16), (8, 67, 2.8)))
                else:
                    # Four bars faster and faster, then pull each stop out.
                    for i, x in enumerate(
                        (0, 4, 8)
                        if j < 10
                        else (0, 3, 6, 9)
                        if j < 12
                        else (0, 8)
                        if j < 15
                        else (0,)
                    ):
                        bank(b + x, p + 12 + (0, 7, 12, 7)[i], 1.59, False, 0.89 if j < 12 else 0.7)
                for x in (0, 3, 4, 8, 10) if j < 12 else (0, 8) if j < 15 else (0,):
                    rod(b + x, 43 + 2 * (x % 2))
                if j < 8:
                    pair(b + 8, 31, 0.81, 0.99)
                    pair(b + 10, p, 1.42, 0.13, "ring")
                if turn == 0:
                    sing(b, 62, 10.57, "drop")
                if j in (10, 11, 14):
                    # Preview the first line in reverse before the air runs out.
                    for t, u in ((0, 67), (6, 65), (8, 62)):
                        sing(b + t, u, 1.61, "sigh")
                train(b, j, [0, 8] if j < 12 else [0], thin=True)
            elif label == "air":
                # Two pipe lengths breathe against one another. A pressure pulse cues the band.
                p = (55, 58, 57, 62)[turn]
                if last:
                    # The whistle gives the two-note pickup before the starter catches.
                    sing(b, p, 5.26, "drop")
                    for x, n in ((8, 55), (10, 62)):
                        sing(b + x, n, 1.02, "call")
                else:
                    if j in (4, 5, 6):
                        sing(b + 7, p + 12, 2.25, "sigh", 0.62)
                    else:
                        sing(b, p, 10.95, "sigh", 0.6 + 0.022 * j)
                if j % 2 == 0:
                    bank(b, p - 12, 5.27 if 4 <= j < 8 else 17.59, False, 0.66)
                if j >= 8:
                    for x in range(0, 6 if last else 12, 2):
                        rod(b + x, 47, 0.44 + 0.07 * turn)
            elif label == "ignition":
                # Let the first and last chords ring. Bite off the middle one.
                for i, x in enumerate((0, 1, 4, 5, 8, 9)):
                    pair(
                        b + x,
                        31 + (0, 0, 3, 2, 0, 7)[i],
                        0.54 if x == 5 else 0.73 if x % 4 == 0 else 2.23,
                        0.89 if i % 2 == 0 else 0.21,
                        "down" if i % 2 == 0 else "open",
                    )
                if turn in (0, 2):
                    sing(b + 4, 67 if turn else 62, 5.88, "lift")
                if j in (5, 7):
                    reply(b, ((1.18, 62, 1.84), (4, 65, 0.83), (8.11, 62 if j == 5 else 61, 2.52)))
                for x in (2, 6, 10):
                    rod(b + x)
                train(b, j, [0, 1, 4, 5, 8, 9], fast=j >= 8, roll=turn == 3)
    pedal_notes = notes["traction"].copy()
    # Let the axle keep the old bass roots. Two picks before the
    # tunnel the whistle steals G and Db from the low strings.
    entrance = START["tunnel"]
    for k in ("iron", "rust", "traction"):
        cut = entrance if k == "traction" else entrance - 4
        notes[k] = [note for note in notes[k] if not cut <= note[0] < entrance + 8 * BAR]
    sing(entrance - 4, 55, 0.81, "lift", 0.99, voice="cab")
    sing(entrance - 2, 61, 1.61, "drop", 0.97, voice="cab")
    # Bass states all five against the two-bar walk across the sleepers.
    # A low growl breaks off under the two high plucks. The amps
    # trade a stopped fifth and a short, bent reply before the crash.
    for turn in range(8):
        t = entrance + turn * BAR
        for i, (x, n) in enumerate(zip(FEET, FARE, strict=True)):
            if i == 4 and turn % 2:
                n -= 1
            if turn == 3:
                if i in (1, 2):
                    n += 12
                else:
                    for h, k in enumerate(("iron", "rust")):
                        if i == 0:
                            word = key(n) + "," + key(n + (12 if h else 7)) + "^pm=.18^thump=.97"
                            span = 1.47 if h else 1.97
                        elif h == i % 2:
                            word = (
                                key(n + 12)
                                + "^up=1^pm=.06"
                                + ("^haul=-.8>.18>0>-.14" if h else "^ph")
                            )
                            span = 1.11
                        else:
                            word = key(n) + "^pm=.94^thump=.93"
                            span = 0.44
                        play(k, t + x + 0.009 + 0.027 * h, word, span, 0.98)
            play(
                "traction",
                t + x + 0.021,
                key(n) + f"^pm={(0.03, 0.27, 0.16, 0.38, 0.05)[i]}",
                (1.86, 0.54, 1.28, 0.71, 1.17)[i],
                (0.99, 0.96, 0.9, 0.94, 0.98)[i],
            )
        if turn == 3:
            sing(t + 8, 55, 0.73, "call", voice="cab")
            sing(t + 10, 61, 1.43, "lift", voice="cab")
    # Clang on the first sleeper, upstroke on the second, then a
    # two-handed low answer on the fifth tick. Trade the held side.
    for q in range(12):
        for x in (0, 1, 5):
            u = 8 * q + x
            if 36 <= u < 48:
                continue
            p = (31, 31, 34, 31, 33, 31)[q % 6]
            for h, k in enumerate(("iron", "rust")):
                hold = h == q % 2
                if x == 1 and hold:
                    continue
                lag = (0.007, 0.041)[h] + 0.006 * math.sin(u + h)
                if x == 0 and hold:
                    word = key(p) + "," + key(p + (12 if h else 7)) + "^pm=.04^thump=.97"
                    length = 2.7 if q % 3 else 3.49
                elif x == 1:
                    word = key(p + 12) + "^up=1^pm=.23"
                    length = 1.11
                else:
                    word = key(p) + "^pm=.91^thump=.92"
                    length = 0.48 if x == 0 or u % 12 == 5 else 0.98
                play(k, entrance + u + lag, word, length, 0.97 if not x else 0.89)
    tracks = []

    def part(k, patch, gain, pan=0, **kw):
        tracks.append(
            {
                "name": k,
                "patch": patch,
                "score": score(notes.pop(k)),
                "gain": f"{gain}dB",
                "pan": pan,
                **kw,
            }
        )

    for i, k in enumerate(("iron", "rust")):
        part(k, pickup(i), -20.25, 0.92 if i else -0.92, fx=cab(i), out="bridge")
    leap = START["tunnel"] + 169
    part(
        "traction",
        "m8-bass",
        -2.7,
        auto={
            "jump": lane([(0, 0), (leap, 0), (leap + 0.09, 1), (leap + 1.38, 0.81), (leap + 2, 0)])
        },
        fx=[
            "hp cutoff=33",
            "filter kind=peak cutoff=84 q=1.05 gain=2.6dB",
            "lp cutoff=2700",
            {
                "type": "pump",
                "on": "wheel.k",
                "depth": "-4.2dB",
                "attack": "1ms",
                "release": "74ms",
            },
            {"type": "gain", "gain": mod("auto.jump", "0dB", 6.2)},
        ],
    )
    air = START["air"]
    entry = START["ignition"]
    peak = START["summit"]
    part(
        "boiler",
        whistle(),
        -11.8,
        auto={
            "steam": lane(
                [
                    (0, 0.18),
                    (START["express"], 0.93),
                    (START["hymn"], 0.1),
                    (START["transfer"], 0.84),
                    (air, 0.07),
                    (entry, 0.98),
                    (peak, 0.28),
                    (START["terminal"], 0.88),
                ]
            )
        },
        fx=[
            {
                "type": "rotary",
                "speed": mod("auto.steam", 0, 1),
                "inertia": 0.66,
                "depth": 0.82,
                "doppler": 1.3,
                "spread": 0.85,
                "mix": 0.86,
            },
            "hp cutoff=197",
            "filter kind=peak cutoff=385 q=1.15 gain=-2.8dB",
            "filter kind=peak cutoff=790 q=1.2 gain=2.8dB",
            "filter kind=peak cutoff=3000 q=.96 gain=-2.8dB",
            "lp cutoff=6770",
        ],
        sends={"station": "-11dB"},
    )
    part(
        "chapel",
        organ(),
        -16,
        fx=["hp cutoff=109", "tape drive=.42 warmth=.55", "lp cutoff=5100"],
        sends={"station": "-9dB"},
    )
    part(
        "piston",
        valve(),
        -12.8,
        fx=["hp cutoff=390", "drive shape=crush bits=10 downsample=3 mix=.49", "lp cutoff=8200"],
    )
    part(
        "wheel",
        "prog-kit",
        2.55,
        fx=["transient attack=3 sustain=-1", "filter kind=peak cutoff=302 q=.9 gain=-4.2dB"],
    )
    part(
        "hammer",
        "rock-kit",
        3.55,
        fx=["hp cutoff=115", "transient attack=3 sustain=.8"],
        sends={"station": "-15dB"},
    )
    part(
        "cinder",
        "break-kit",
        -4.5,
        fx=["hp cutoff=620", "filter kind=highshelf cutoff=6200 gain=-2dB"],
    )
    part(
        "signal",
        {
            "extends": "m8-lead-guitar",
            "synth": {
                "pitch": {
                    "value": 0,
                    "mod": [{"src": "expr.climb", "amount": 1}, {"src": "lfo.vib", "amount": 0.21}],
                }
            },
            "play": {"legato": True, "glide": "27ms", "humanize": {"time": "0ms", "vel": 0}},
        },
        -3.25,
        -0.18,
        fx=[
            "hp cutoff=260",
            "filter kind=peak cutoff=470 q=1 gain=-3dB",
            "filter kind=peak cutoff=2230 q=1.3 gain=-2dB",
            "lp cutoff=5900",
        ],
    )

    # The guard tests the valve in two strokes. First show the pitches,
    # then squeeze them into the gap before the backbeat, an octave up.
    def spit(t, p, d, hard):
        air = "1>.43>.21>.08>.02" if hard else ".68>.21>.18>.09>.03"
        play(
            "guard", t, key(p) + f"^slip={air}^lip=-.71>.13>0>-.06>-.28", d, 0.97 if hard else 0.87
        )

    for j in range(8):
        first, second = ((62, 65), (70, 69), (65, 62), (62, 61))[j % 4]
        t = START["grade"] + j * BAR
        for i, n in enumerate((first, second)):
            x = (0.224, 1.474)[i] if j < 4 else (4.33, 5.24)[i]
            spit(t + x, n + 12 * (j >= 4), 0.65 if j < 4 else 0.48, i == j % 2)
    # Put the key click under the late Gs without lengthening the guitar slide.
    for place, j, n in [("grade", 15, 67), ("summit", 12, 67), ("summit", 13, 67)]:
        spit(START[place] + j * BAR + 9.279, n, 0.89, True)
    tap = valve()
    motor, pipe, hiss = tap["synth"]["layers"]
    motor["ratio"] = 2.013
    pipe["pm"][0]["depth"] = mod("expr.slip", 0.32, 2.91)
    hiss["level"] = mod("expr.slip", "-32dB", 17)
    tap["synth"]["pitch"] = mod("expr.lip", 0, 1)
    tap["synth"]["amp"] = "a=.8ms d=29ms s=.64 r=14ms"
    tap["play"] = {"gate": 1}
    # Give the falling D and the G under the slide another breath.
    push = [(0, 0)]
    for t, level in [
        (START["grade"] + 2 * BAR + 1.474, 0.68),
        (START["grade"] + 6 * BAR + 5.24, 0.68),
        (START["grade"] + 15 * BAR + 9.279, 1),
    ]:
        push.extend([(t - 0.26, 0), (t - 0.04, level), (t + 1, level), (t + 1.3, 0)])
    part(
        "guard",
        tap,
        -10.4,
        auto={"breath": lane(push)},
        fx=[
            "hp cutoff=225",
            "filter kind=peak cutoff=980 q=1.1 gain=3.2dB",
            "lp cutoff=5900",
            {"type": "gain", "gain": mod("auto.breath", "0dB", 3.6)},
        ],
    )
    # The valve comes back on one low string. Put the snare between
    # the strokes. Bring the second pick in as the stops come out.
    damp = [(0, 0)]
    for j in range(7):
        t = START["descent"] + (8 + j) * BAR
        pitches = ((38, 41), (46, 45), (41, 38), (38, 37))[j % 4]
        for i, (x, p) in enumerate(
            zip((1.96, 10.94) if j < 4 else (2.27, 9.83), pitches, strict=True)
        ):
            hit = t + x
            play(
                "shoe",
                hit,
                key(p) + f"^pm={0.87 if i == 0 else 0.42}^up={i}",
                0.52 if i == 0 else 0.48 if j == 6 else 0.68,
                0.95,
            )
            # Catch the first four upstrokes early to clear the next foot.
            lift = 0.29 if i and j < 4 else 0.43
            damp.extend([(hit + lift, 0), (hit + lift + 0.13, 1), (hit + 1.43, 1), (hit + 1.93, 0)])
    # Keep the hand down through the organ's last chord.
    damp[-1] = (air, 1)
    part(
        "shoe",
        pickup(False),
        -19.6,
        -0.12,
        auto={"stop": lane(damp)},
        fx=[*cab(False), {"type": "gain", "gain": mod("auto.stop", "0dB", -33)}],
    )
    # Each axle travels a different distance between the same two
    # clanks. Send the open string down a fifth, then wrench it back.
    for label, bars in FORM:
        if label in ("descent", "air"):
            continue
        for j in range(bars):
            b = START[label] + j * BAR
            shift = 5 if label == "terminal" and j >= 8 else 0
            if label in ("ticket", "transfer", "terminal", "ignition"):
                root = 31 + shift
            elif label in ("summit", "hymn"):
                root = ROOTS[j % 8]
            else:
                struck = [key_ for t, key_, _, _ in pedal_notes if b <= t < b + BAR]
                # Hold the first bass pitch. Leave silent responses alone.
                if not struck:
                    continue
                root = next(p for p in range(20, 66) if key(p) == struck[0].split("^")[0])
            if label == "terminal" and j == bars - 1:
                # Answer the ascent with the same C on the other side
                # of the last clank. No high reply into the next song.
                row = [(0, 36, 2.38), (3, 39, 0.63), (4, 38, 1.18), (8, 36, 1.09)]
            elif label == "ignition":
                # On the last climb, leave four low pickups to the bass.
                row = [
                    (0, 31, 0.52),
                    (1, 31, (2.68, 0.98, 2.47, 1.32)[j % 4] if j >= 4 else 2.13),
                    (4, 34, 0.56),
                    (5, 33, 0.7),
                    (8, 31, 0.42),
                    (9, 31, (2.45, 1.33, 0.89, 1.97)[j % 4]),
                ]
            elif label == "grade" and j >= 12:
                row = [(0, 31, 1.42 if j < 15 else 7.54)]
            elif label == "express" and j < 8:
                row = [(0, root, 2.62 if j < 4 else 1.31), (7, 31, 0.51), (8, 31, 1.12)]
            elif label == "express" and 10 <= j < 14:
                row = (
                    [
                        (0, 31, 0.46),
                        (1, 31, 2.05),
                        (4, 34, 0.52),
                        (5, 33, 0.64),
                        (8, 31, 0.52),
                        (9, 31, 1.79),
                    ]
                    if j < 12
                    else [
                        (0, 31, 1.53),
                        (3, 34, 0.62),
                        (4, 33, 1.21),
                        (8, 31, 0.77),
                        (10, 38 - j % 2, 1.37),
                    ]
                )
            elif label in ("ticket", "terminal", "transfer"):
                row = [
                    (0, root, (2.37, 1.08, 2.65, 0.79)[j % 4]),
                    (3, root + 3, 0.64),
                    (4, root + 2, 1.35),
                    (8, root, 0.93),
                    (10, root + 7 - j % 2, 1.42),
                ]
            else:
                row = [(0, root, 3.87), (8, root, 2.64)] if j % 4 != 3 else [(0, root, 2.16)]
            if label == "tunnel" and j == 13:
                row = row[:1]
            if label == "tunnel" and j == 14:
                # Expose the two dry Gs before the next chord.
                row = row[1:]
            for x, p, span in row:
                if label == "ignition" and bass_first(j, x):
                    continue
                hard = (x == 0 or span > 2.4) if label != "ignition" else x in (1, 9)
                if label == "ignition" and j % 4 == 3 and x == 9:
                    hard = False
                force = ".31>.97>.73>.42>.66>.24>.08" if hard else ".91>.63>.39>.18>.07"
                pitch = ".8>0>.09>.01>-.22>-.78>-2.42" if hard else ".27>0>-.19>-.43"
                if label == "transfer" and j == 7 and x == 0:
                    span = 2.83
                    pitch = ".8>.16>0>0>-.07>-.22>-.69"
                    force = ".32>.84>.66>.79>.46>.23>.04"
                if label == "transfer" and j >= 4 and x in (3, 4, 8):
                    span = 0.36 if x == 3 else 0.61
                    force = ".81>.39>.21>.09>.01"
                if label == "tunnel" and j % 4 in (0, 1, 2):
                    # The low double goes through. On the long breath
                    # the axle stops scraping just after the two picks.
                    span = min(span, 1.72 if x == 0 else 1.26)
                    force = ".41>.93>.34>.12>.06>.03"
                # The held string leads into a long pull, a short catch,
                # then a longer pull up to the B flat on the left.
                haul = label == "tunnel" and j in (12, 13)
                if haul:
                    span = 10.81 if j == 13 else 3.46 if x else 4.71
                    pitch = (
                        "0>.03>.17>1.43>2.95>3.09>3>2.93>3.04"
                        if j == 13
                        else ".05>0>.04>.18>.53>1.14>.16"
                    )
                    force = ".24>.52>.86>.44>.91>.51>.93>.67>.13"
                    if j == 12 and x:
                        # Rake back across the hard catch before the long rise.
                        pitch = "2.73>.51>0>-.16>.28>1.37>1.72"
                        force = ".93>.69>.52>.97>.66>.4>.12"
                # Let the stick get through the crash before the sides arrive.
                lag = 1.42 if haul and j == 12 and x == 0 else 0
                # Keep the low motor on the first G, but let the sides answer
                # on kicks two and three. Climb to the whistle's B flat.
                bark = label == "tunnel" and j == 16 and x == 8
                climb = label == "tunnel" and j == 17 and x == 0
                if climb:
                    span = 2.19
                    pitch = ".18>0>.08>.36>1.71>2.91>3.02"
                    force = ".36>.91>.51>.75>.64>.23>.04"
                if label == "ignition" and j == 6 and x == 5:
                    # The axle slips down a whole tone, then spins up
                    # into the last pair. Leave the snare out in front.
                    play(
                        "flange",
                        b + 6.24,
                        "G1^flex=2.1>.67>0>.1>1.9>4.86>6.99^buzz=.16>.28>.74>.9>.64>.29>.1",
                        1.13,
                        0.97,
                    )
                if label == "summit" and j < 3 and x == 0:
                    # The axle answers the lifted pick from below. Slide
                    # the second down to the root; reverse on B flat.
                    path = (
                        "2.03>2>1.89>.37>0>-.06>0>0",
                        "2.09>2>1.74>.05>0>.81>2>2",
                        "2>2>2>1.86>.18>-.09>0>0",
                    )[j]
                    play(
                        "flange",
                        b + 4.097,
                        key(p) + "^flex=" + path + "^buzz=.91>.93>.65>.43>.16>.34>.71>.29",
                        3.54,
                        0.99,
                    )
                if haul and j == 13:
                    # Let the sides keep climbing while the hub comes to a
                    # stop. Drop through the fifth into a low B flat.
                    play("flange", b + 0.061, key(p) + f"^flex={pitch}^buzz={force}", 2.43, 0.94)
                    play(
                        "flange",
                        b + 4.018,
                        "Bb1^flex=3.7>.58>0>-.11>-.29^buzz=1>.71>.88>.31>.07",
                        1.07,
                        0.97,
                    )
                    play(
                        "flange",
                        b + 8.008,
                        "Bb1^flex=7.1>1.1>.33>.06>0>0>-.14^buzz=1>1>.83>.51>.17>.11>.05",
                        3.01,
                        1,
                    )
                else:
                    play(
                        "flange",
                        b + x + 0.061,
                        key(p) + f"^flex={pitch}^buzz={force}",
                        span,
                        0.98 if hard else 0.74,
                    )
                if hard and not (label == "ticket" and j % 4 == 3):
                    if label == "ignition" and x == 9:
                        p += (7, 6, 0, 0)[j % 4]
                    if label == "ignition" and j in (5, 7) and x == 1:
                        continue
                    for h, side in enumerate(("coach", "tender")):
                        turn = (
                            "6.9>2>.3>-.11>-.08>-.31>-1.73" if h else "-.69>.18>.03>.11>0>-.25>-1"
                        )
                        rasp = force
                        if haul:
                            turn = (
                                pitch
                                if not h
                                else "0>.12>0>.45>2.11>3.02>2.96"
                                if j == 13
                                else pitch
                            )
                        if label == "ignition" and h and j >= 8:
                            # A second rail catches the bent fifth from below. Stay high
                            # through the last double instead of dropping back with the bass.
                            if x != 1 or j == 11:
                                continue
                            arc = (
                                "-1>.2>2.98>3.1>3>0",
                                "-1>.1>3>3.17>7>7",
                                "-1>0>3>3>3.2>4.9>7>7>7>10>12>12",
                            )[j - 8]
                            play(
                                side,
                                b + 1.51,
                                "G2^flex=" + arc + "^buzz=.16>.44>.87>.37>.69>.91>.54>.24",
                                (5.91, 6.03, 17.95)[j - 8],
                                0.91,
                            )
                            continue
                        if bark:
                            turn = ".39>.14>0>-.09>-.24>-.81" if h else "-.51>-.15>0>.09>.21>-.69"
                            rasp = ".39>.88>.71>.46>.18>.05"
                        if climb:
                            turn = ".38>.1>0>.63>1.82>3.13>2.92" if h else pitch
                        play(
                            side,
                            b + x + (2.085 if bark else 0.085) + 0.037 * h + lag,
                            key(p) + f"^flex={turn}^buzz={rasp}",
                            1.34 if bark else span * 0.94 - lag,
                            0.89,
                        )
    bogie = {
        "play": {"gate": 1},
        "synth": {
            "layers": [
                {"wave": "sine", "name": "head"},
                {"wave": "triangle", "ratio": 2.07, "level": "-12dB"},
            ],
            "amp": "a=.22ms d=74ms s=.15 r=53ms",
            "pitch": mod("expr.hit", 0, 1),
        },
    }
    part("bogie", bogie, -3.7, fx=["tape drive=.63 warmth=.66", "lp cutoff=566"])
    drum = {
        "play": {"gate": 1},
        "synth": {
            "layers": [
                {"wave": "sine", "level": "-6dB"},
                {"wave": "triangle", "ratio": 1.735, "level": "-13dB"},
                {"type": "noise", "color": "white", "level": mod("expr.buzz", "-15dB", 18)},
            ],
            "filters": [{"kind": "lp", "cutoff": mod("expr.buzz", 1310, 3), "q": 0.76}],
            "amp": "a=.45ms d=97ms s=.21 r=75ms",
            "pitch": mod("expr.hit", 0, 1),
        },
    }
    part(
        "drum",
        drum,
        -3.6,
        fx=[
            "hp cutoff=134",
            "tape drive=.67 warmth=.43",
            "filter kind=peak cutoff=186 q=.9 gain=3dB",
        ],
        sends={"underpass": "-1dB"},
    )
    flange = {
        "play": {"gate": 1},
        "synth": {
            "layers": [
                {"name": "motor", "wave": "sine"},
                {
                    "wave": "sine",
                    "ratio": 2.006,
                    "level": "-6dB",
                    "pm": [{"from": "motor", "depth": mod("expr.buzz", 1.7, 4)}],
                },
                {
                    "wave": "pulse",
                    "ratio": 3.01,
                    "width": mod("expr.buzz", 0.15, 0.32),
                    "level": "-12dB",
                },
            ],
            "pitch": mod("expr.flex", 0, 1),
            "amp": "a=3ms d=68ms s=.77 r=34ms",
            "filters": [{"kind": "lp", "cutoff": mod("expr.buzz", 271, 3.41), "q": 0.93}],
        },
    }
    part(
        "flange",
        flange,
        -6.1,
        fx=[
            "hp cutoff=34",
            "tape drive=.65 warmth=.5",
            {"type": "pump", "on": "wheel.k", "depth": "-5dB", "attack": "1ms", "release": "66ms"},
        ],
    )
    for h, side in enumerate(("coach", "tender")):
        car = {
            "play": {"gate": 1},
            "synth": {
                "layers": [
                    {"name": "motor", "wave": "saw", "level": "-3dB"},
                    {"wave": "saw", "ratio": 1.493 if h else 1.509, "level": "-4dB"},
                    {
                        "wave": "pulse",
                        "sync": "motor",
                        "semi": mod("expr.buzz", 4.9, 22),
                        "level": "-8dB",
                    },
                ],
                "pitch": mod("expr.flex", 0, 1),
                "amp": "a=4ms d=188ms s=.78 r=65ms",
                "filters": [{"kind": "lp", "cutoff": mod("expr.buzz", 670, 3.21), "q": 1.34}],
            },
        }
        part(
            side,
            car,
            -11.6,
            0.92 if h else -0.92,
            fx=[
                "hp cutoff=81",
                "tape drive=.83 warmth=.41",
                "filter kind=peak cutoff=470 q=.78 gain=3dB",
                "lp cutoff=4500",
            ],
            sends={"underpass": "-10dB"},
        )
    # Recoil just before the following wheel strikes. The two high
    # strings pass the force to a lower open string every other bar.
    for track in tracks:
        k = track["name"]
        if k in ("iron", "rust", "traction", "flange", "coach", "tender", "bogie"):
            reset = [(0, 0)]
            for j in range(12):
                for offset in (0, 4, 8):
                    t = entry + j * BAR + offset
                    if k in ("rust", "tender") and (8, 0) < (j, offset) < (11, 8):
                        continue
                    reset.extend(
                        [
                            (t - 0.65, 0),
                            (t - 0.41, 0.72),
                            (t - 0.08, 0.72),
                            (t, 0),
                            (t + (0.21 if offset == 8 else 0.37), 0),
                            (t + (0.43 if offset == 8 else 0.59), 1),
                            (t + 0.92, 1),
                            (t + 1, 0),
                        ]
                    )
            amount = -17.2 if k != "bogie" else -12.7
            track.setdefault("auto", {})["recoil"] = lane(reset)
            track["fx"].append({"type": "gain", "gain": mod("auto.recoil", "0dB", amount)})
        if k in ("iron", "rust", "flange", "coach", "tender", "boiler", "signal", "chapel"):
            rest = [(0, 0)]
            for j in range(16):
                t = peak + j * BAR
                level = (0.54, 0.43, 0.58, 0.89)[j % 4]
                rest.extend(
                    [
                        (t - 0.22, 0),
                        (t, level),
                        (t + 2.37, level),
                        (t + 3, 0.34),
                        (t + 5.67, 0.17),
                        (t + 6.18, 1),
                        (t + 9.21, 1),
                        (t + 11.57, 0),
                    ]
                )
            amount = {"boiler": 3.2, "signal": 4.8, "chapel": -1.9}.get(k, -5.2)
            track.setdefault("auto", {})["hymn"] = lane(rest)
            track["fx"].append({"type": "gain", "gain": mod("auto.hymn", "0dB", amount)})
        if k in (
            "boiler",
            "signal",
            "chapel",
            "iron",
            "rust",
            "flange",
            "coach",
            "tender",
            "drum",
            "traction",
        ):
            passoff = [(0, 0)]
            for section, n in [("ticket", 8), ("summit", 12)]:
                for j in range(n):
                    b = START[section] + BAR * j
                    for offset in (3, 4, 8, 10) if b == 0 else (0, 3, 4, 8, 10):
                        if section == "ticket" and offset not in (0, 4):
                            continue
                        t = b + offset
                        passoff.extend([(t - 0.53, 0), (t - 0.31, 1), (t - 0.07, 1), (t + 0.01, 0)])
            track.setdefault("auto", {})["baton"] = lane(passoff)
            track["fx"].append(
                {"type": "gain", "gain": mod("auto.baton", "0dB", -9.4 if k != "signal" else -5.4)}
            )
        if k in ("iron", "rust"):
            # Dig in at the second G. Back off in time for the whistle.
            bridge = [(0, 0.47)]
            for j in range(8):
                t = BAR * j
                bridge.extend(
                    [
                        (t + 4.57, 0.47),
                        (t + 5.11, 0),
                        (t + 7.96, 0),
                        (t + 8, 1.32),
                        (t + 8.61, 1.32),
                        (t + 9.3, 0.36),
                        (t + 11.64, 0.47),
                    ]
                )
            bridge.append((START["grade"], 0))
            for j in range(12):
                for offset in (0, 3, 4, 8, 10):
                    t = peak + j * BAR + offset
                    bridge.extend(
                        [
                            (t - 0.1, 0),
                            (t, 0.72 if offset != 10 else 1),
                            (t + 0.37, 1),
                            (t + 0.68, 0),
                        ]
                    )
            for j in range(12, 16):
                for offset in (3, 4, 7, 8):
                    t = peak + j * BAR + offset
                    bridge.extend([(t - 0.12, 0), (t, 1.52), (t + 0.53, 1.52), (t + 0.83, 0)])
            track["auto"]["pass"] = lane(bridge)
            track["fx"].append({"type": "gain", "gain": mod("auto.pass", "0dB", 6.9)})
        if k in ("drum", "hammer", "signal", "piston", "cinder"):
            track.setdefault("auto", {})["clank"] = lane(
                [(0, 1), (START["grade"] + 4 * BAR - 0.36, 1), (START["grade"] + 4 * BAR, 0)]
            )
            track["fx"].append(
                {
                    "type": "gain",
                    "gain": mod(
                        "auto.clank",
                        "0dB",
                        {"drum": -4.4, "hammer": 2.7, "signal": 2.4, "piston": 2.9, "cinder": -1.1}[
                            k
                        ],
                    ),
                }
            )
        adjust = {
            "iron": -7.2,
            "rust": -7.2,
            "traction": 1.1,
            "boiler": 3.4,
            "wheel": 8.7,
            "hammer": -1.6,
            "signal": 3.7,
            "chapel": 0.7,
            "cinder": -2.4,
        }.get(k)
        if adjust is None:
            continue
        track.setdefault("auto", {})["weight"] = lane(
            [
                (0, 1),
                (START["descent"] - 0.38, 1),
                (START["descent"], 0.72),
                (START["descent"] + 4 * BAR, 0.34),
                (START["descent"] + 7 * BAR, 0),
                (entry - 0.08, 0),
                (entry, 1),
                (END, 1),
            ]
        )
        if k in ("iron", "rust"):
            track["fx"].append(
                {
                    "type": "filter",
                    "kind": "highshelf",
                    "cutoff": 1350,
                    "gain": mod("auto.weight", "0dB", -6.5),
                }
            )
        track["fx"].append({"type": "gain", "gain": mod("auto.weight", "0dB", adjust)})
    # The distant whistle keeps its slow rotor turning. The driver
    # leans out and answers through a short, dry brass pipe.
    pipe = whistle()
    pipe["synth"]["layers"][0]["pipe"].update(chiff=0.44, reed=0.77)
    pipe["synth"]["amp"] = "a=1.4ms d=81ms s=.71 r=29ms"
    part(
        "driver",
        pipe,
        -9.3,
        0.13,
        fx=["hp cutoff=155", "filter kind=peak cutoff=870 q=1.04 gain=2dB", "lp cutoff=4960"],
        sends={"station": "-14dB"},
    )
    for track in tracks:
        k = track["name"]
        rides = {
            "iron": (1.7, 5.4),
            "rust": (1.7, 5.4),
            "signal": (3.6, 1.7),
            "piston": (2.4, 0),
            "driver": (4.8, -1.3),
            "boiler": (-10, -9),
            "coach": (-5, -2),
            "tender": (-5, -2),
            "flange": (-5.3, -3.3),
            "cinder": (-4, -3.4),
        }
        if k not in rides:
            continue
        u, v = rides[k]
        a = START["grade"] + 12 * BAR
        b = START["express"]
        c = b + 8 * BAR
        notch = []
        if k == "signal":
            # The second bark comes back through the closed door.
            notch = [
                (a + BAR + 8.93, u),
                (a + BAR + 9.21, -2.4),
                (a + BAR + 11.34, -2.4),
                (a + BAR + 11.83, u),
            ]
        if k in ("coach", "tender", "flange", "iron", "rust"):
            for j in range(4):
                t = a + j * BAR
                notch.extend(
                    [
                        (t + 0.39, u),
                        (t + 0.65, u - 9),
                        (t + 2.13, u - 9),
                        (t + 2.39, u - 4),
                        (t + 2.88, u - 4),
                        (t + 3.17, u - 13),
                        (t + 5.51, u - 13),
                        (t + 6.12, u),
                    ]
                )
        if k == "driver":
            for j in range(4):
                t = a + j * BAR
                notch.extend([(t + 3.89, u), (t + 4.15, u - 14), (t + 4.7, u - 14), (t + 4.76, u)])
        x = c + 2 * BAR
        y = x + 4 * BAR
        track.setdefault("auto", {})["doorway"] = lane(
            [
                (0, 0),
                (a - 0.21, 0),
                (a, u),
                *notch,
                (b - 0.16, u),
                (b, v),
                (c - 0.24, v),
                (c, 0),
                (x - 0.29, 0),
                (x, v),
                (y - 0.23, v),
                (y, 0),
            ]
        )
        track["fx"].append({"type": "gain", "gain": mod("auto.doorway", "0dB", 1)})
    # Shift the weight from the metal sides to the pitched reply. Let
    # the last rim stroke hit the palm, leaving the low head and two picks.
    for track in tracks:
        k = track["name"]
        pressure = {
            "iron": (3, 4.5),
            "rust": (3, 4.5),
            "boiler": (3.1, 2.5),
            "flange": (-4.6, -3.3),
            "coach": (-4.1, -3.6),
            "tender": (-4.1, -3.6),
            "hammer": (-3.4, -1.4),
            "drum": (0.2, 0.5),
            "signal": (0, 2.2),
            "cinder": (-2.7, -2.3),
        }.get(k)
        if not pressure:
            continue
        u, v = pressure
        a = START["transfer"] + 4 * BAR
        b = START["tunnel"]
        points = [(0, 0), (a - 0.05, 0), (a, u)]
        for j in range(4):
            t = a + j * BAR + 6
            if j == 3 and k in ("iron", "rust", "coach", "tender", "flange"):
                hold = 5.4 if k in ("iron", "rust") else -0.5
                points.extend([(t - 6.19, u), (t - 6, hold), (t - 3.57, hold), (t - 3.03, u)])
            accent = {
                "iron": 9.8,
                "rust": 9.8,
                "cinder": -9,
                "hammer": -60 if j == 3 else -5.2,
                "drum": -3 if j == 3 else -1.7,
            }.get(k, u)
            points.extend([(t - 0.38, u), (t - 0.04, accent)])
            # Catch the ringing pick halfway between the two strokes.
            # The new string comes back alone before the last G.
            if k in ("iron", "rust", "drum", "hammer"):
                second = ("rust", "iron")[j % 2]
                close = accent - (19 if k in ("iron", "rust") else 11)
                answer = 12.1 if k == second else close
                points.extend(
                    [
                        (t + 0.35, accent),
                        (t + 0.54, close),
                        (t + 0.89, close),
                        (t + 0.919, answer),
                        (t + 1.66, answer),
                    ]
                )
                accent = answer
            points.extend([(t + 1.79, accent), (t + 1.99, u)])
        points.extend([(b - 0.13, u), (b, v)])
        # The first two valve calls get a clear run between the sleepers.
        for j in (3, 7, 11, 15, 19):
            if j in (3, 7):
                t = b + (j - 2) * BAR + 6
                back = {
                    "iron": -5.4,
                    "rust": -5.4,
                    "flange": -9,
                    "coach": -8,
                    "tender": -8,
                    "boiler": 5.6,
                    "cinder": -6,
                }.get(k, v)
                points.extend([(t + 0.31, v), (t + 0.74, back), (t + 1.92, back), (t + 2.16, v)])
            t = b + j * BAR + 9
            roll = {"hammer": 1.3, "flange": -6, "coach": -6, "tender": -6}.get(k, v)
            points.extend([(t - 0.26, v), (t, roll), (t + 2.42, roll), (t + 2.78, v)])
        points.extend([(START["descent"] - 0.14, v), (START["descent"], 0)])
        track.setdefault("auto", {})["thumb"] = lane(points)
        track["fx"].append({"type": "gain", "gain": mod("auto.thumb", "0dB", 1)})
    for track in tracks:
        name = track["name"]
        if name in ("iron", "rust", "signal"):
            # Lean into the ringing side after the other pick has stopped.
            # Let the short replies speak, then back off for the high D.
            tail = [(0, 0)]
            for j in (9, 10, 13, 14):
                t = START["terminal"] + j * BAR
                if name == "signal":
                    if j in (9, 13, 14):
                        tail.extend(
                            [
                                (t, 0),
                                (t + 0.82, 6.8 if j != 14 else 2.5),
                                (t + 9.3, 6.8 if j != 14 else 2.5),
                                (t + 9.9, 0),
                            ]
                        )
                elif name == ("iron", "rust")[(j // 2) % 2]:
                    tail.extend(
                        [
                            (t + 2.23, 0),
                            (t + 4.1, 3.5),
                            (t + 5.81, 6.1),
                            (t + 7.67, 6.1),
                            (t + 8.25, 0),
                        ]
                    )
            track.setdefault("auto", {})["tailwind"] = lane(tail)
            track["fx"].append({"type": "gain", "gain": mod("auto.tailwind", "0dB", 1)})
        if name in ("iron", "rust", "flange", "coach", "tender"):
            if name == "flange":
                t = START["tunnel"] + 12 * BAR
                track.setdefault("auto", {})["load"] = lane(
                    [
                        (0, 0),
                        (t, 0),
                        (t + 7, 0),
                        (t + 8, 0.41),
                        (t + 11, 0.41),
                        (t + 12, 0),
                        (t + 15, 0),
                        (t + 15.94, 0.7),
                        (t + 17.3, 0.7),
                        (t + 19, 0),
                        (t + 20, 1),
                        (t + 23.1, 1),
                        (t + 23.8, 0),
                    ]
                )
                track["fx"].append({"type": "gain", "gain": mod("auto.load", "0dB", 5.2)})
            # Two notches in the pull: show the first stick and make
            # the long rise kick back in after the snare.
            pull = START["tunnel"] + 12 * BAR
            dips = [(0, 0)]
            for tick in (3, 18):
                dips.extend(
                    (pull + tick + x, y)
                    for x, y in ((-0.87, 0), (-0.54, 0.87), (-0.25, 1), (0.12, 0.83), (0.58, 0))
                )
            track.setdefault("auto", {})["notch"] = lane(dips)
            depth = -6 if name in ("iron", "rust") else -10
            track["fx"].append({"type": "gain", "gain": mod("auto.notch", "0dB", depth)})
        if name in ("cinder", "piston", "coach", "tender"):
            # Draw breath before the falling hub. Leave the two dry Gs
            # and the ring in the empty car before the next snare.
            t = START["tunnel"] + 12 * BAR
            if name in ("cinder", "piston"):
                gap = [(25.35, 0), (25.87, 1), (28.63, 1), (29.13, 0)]
                amount = -16 if name == "piston" else -9
            else:
                gap = [(18.81, 0), (19.42, 1), (19.98, 1), (20.41, 0)]
                amount = -13
            track.setdefault("auto", {})["breath"] = lane([(0, 0)] + [(t + x, y) for x, y in gap])
            track["fx"].append({"type": "gain", "gain": mod("auto.breath", "0dB", amount)})
        if name == "piston":
            a = START["descent"] + 5 * BAR
            track.setdefault("auto", {})["shutter"] = lane(
                [(0, 0), (a + 1.7, 0), (a + 2.52, 1), (a + 11.5, 1), (a + 11.92, 0)]
            )
            track["fx"].append({"type": "gain", "gain": mod("auto.shutter", "0dB", -96)})
        if name not in ("drum", "hammer", "cinder"):
            continue
        bell = [(0, 0)]
        for j in (13, 15, 17, 19):
            pos = START["tunnel"] + BAR * j + 6
            v = {"drum": 5.4, "hammer": -10.2 if j in (13, 17) else -14.7, "cinder": -6.4}[name]
            bell.extend([(pos - 0.26, 0), (pos - 0.04, v), (pos + 0.75, v), (pos + 1.85, 0)])
        track.setdefault("auto", {})["bell"] = lane(bell)
        track["fx"].append({"type": "gain", "gain": mod("auto.bell", "0dB", 1)})
    for track in tracks:
        name = track["name"]
        if name not in (
            "iron",
            "rust",
            "traction",
            "flange",
            "bogie",
            "piston",
            "wheel",
            "drum",
            "hammer",
            "cinder",
            "coach",
            "tender",
            "boiler",
        ):
            continue
        # Keep the accented shell in the centre but pull back the bright wires.
        stop = [(0, 0)]
        if name in ("hammer", "cinder"):
            for j in range(8, 12):
                for x in (3, 9):
                    t = entry + j * BAR + x
                    if x == 3:
                        stop.extend(
                            [
                                (t - 0.16, 0),
                                (t, 0.21),
                                (t + 0.44, 0.21),
                                (t + 0.62, 0.62),
                                (t + 0.96, 0.62),
                                (t + 1.14, 0),
                                (t + 4.17, 0),
                                (t + 4.37, 0.57),
                                (t + 4.96, 0.57),
                                (t + 5.12, 0),
                            ]
                        )
                    else:
                        stop.extend([(t - 0.16, 0), (t, 0.21), (t + 0.59, 0.21), (t + 0.87, 0)])
        if name in ("rust", "tender"):
            # Catch the two strings on the passing rack. Each time the foot
            # goes down, let the bend through after the leather tick.
            for j in range(8, 12):
                for x in (0, 4, 8):
                    t = entry + j * BAR + x
                    if j == 8 and x == 0:
                        continue
                    stop.extend(
                        [
                            (t - 0.91, 0),
                            (t - 0.59, 0.39),
                            (t - 0.04, 0.39),
                            (t + 0.32, 0.14),
                            (t + 0.67, 0.12),
                            (t + 0.97, 0),
                        ]
                    )
        if name == "drum":
            # Choke the rim with the heel of the hand just before the next pair.
            for j in range(8, 12):
                for x in (4, 8):
                    t = entry + j * BAR + x
                    stop.extend([(t - 0.61, 0), (t - 0.41, 0.56), (t - 0.04, 0.56), (t + 0.16, 0)])
        if name in ("iron", "flange", "bogie"):
            for j in range(8, 12):
                for x in (4, 8):
                    t = entry + j * BAR + x
                    stop.extend([(t - 0.11, 0), (t, -0.14), (t + 0.32, -0.14), (t + 0.59, 0)])
        stop.extend([(peak - 2.09, 0), (peak - 1.72, 1), (peak - 0.13, 1), (peak - 0.01, 0)])
        # Keep the roll running behind the closed grille. Do not restart its cycle.
        if name in ("hammer", "piston", "cinder"):
            stop[-4:] = [(peak - 2.09, 0), (peak - 2, 2.9), (peak - 0.13, 2.9), (peak - 0.01, 0)]
        assert "grille" not in track.get("auto", {})
        track.setdefault("auto", {})["grille"] = lane(stop)
        track["fx"].append({"type": "gain", "gain": mod("auto.grille", "0dB", -34)})
        if name in ("traction", "boiler", "iron", "bogie", "rust", "tender"):
            # Bring the low kick up behind the climbing bass. Leave
            # a short breath in the whistle before the second pluck.
            punch = [(0, 0)]
            for i in range(4):
                t = entry + 10 * BAR + 4 * (1 + i)
                if name == "boiler":
                    if i == 1:
                        punch.extend([(t - 0.81, 0), (t - 0.48, 1), (t + 0.12, 1), (t + 0.53, 0)])
                elif name in ("rust", "tender"):
                    punch.extend([(t - 0.35, 0), (t - 0.06, 1), (t + 0.46, 1), (t + 0.78, 0)])
                elif name == "iron":
                    punch.extend([(t + 0.67, 0), (t + 0.95, 1), (t + 1.47, 1), (t + 1.78, 0)])
                else:
                    v = 1.0 if i or name == "bogie" else 0.77
                    punch.extend([(t - 0.12, 0), (t - 0.02, v), (t + 0.44, v), (t + 0.67, 0)])
            assert "punch" not in track.get("auto", {})
            track.setdefault("auto", {})["punch"] = lane(punch)
            gain = {
                "traction": 10.5,
                "boiler": -6,
                "iron": 4.7,
                "bogie": 2.8,
                "rust": -5.5,
                "tender": -7.1,
            }[name]
            track["fx"].append({"type": "gain", "gain": mod("auto.punch", "0dB", gain)})
    # Let the brass through at the bottom of the bend. Clear
    # the next downstroke before the side motors return.
    for track in tracks:
        if track["name"] in ("iron", "rust", "boiler"):
            # Both hands catch the returning G before the upper D.
            a = entry + 6 * BAR + 8
            pipe = track["name"] == "boiler"
            rise = 6.8 if pipe else 7.1
            assert "catch" not in track.get("auto", {})
            track.setdefault("auto", {})["catch"] = lane(
                [
                    (0, 0),
                    (a - 0.92, 0),
                    (a - 0.68, -1.25 if pipe else 0),
                    (a - 0.08, -1.25 if pipe else 0),
                    (a + 0.01, 1),
                    (a + 0.41, 1),
                    (a + 0.74, 0),
                ]
            )
            track["fx"].append({"type": "gain", "gain": mod("auto.catch", "0dB", rise)})
        amount = {"flange": 5.7, "rust": 2.7, "boiler": 2.3}.get(track["name"])
        if amount is None:
            continue
        clutch = [(0, 0)]
        if track["name"] == "flange":
            a = entry + 6 * BAR + 6
            clutch.extend(
                [
                    (a + 0.19, 0),
                    (a + 0.61, 0.76),
                    (a + 1.03, 0.76),
                    (a + 1.34, -1.6),
                    (a + 1.83, -1.6),
                    (a + 1.98, 0),
                ]
            )
        for j in range(3):
            t = START["summit"] + j * BAR + 4
            if track["name"] == "boiler":
                ride = [
                    (1.05, 0),
                    (1.48, -2 if j == 1 else 0),
                    (1.91, -2 if j == 1 else 0),
                    (2.04, 1),
                    (2.41, 1),
                    (3.18, 0),
                ]
            else:
                ride = [
                    (0.03, 0),
                    (0.32, 1),
                    (1.31, 1),
                    (1.89, -0.48),
                    (2.27, -0.48),
                    (2.65, 0.87),
                    (3.13, 0.91),
                    (3.46, -1.55),
                    (3.88, -1.55),
                    (3.99, 0),
                ]
            clutch.extend((t + x, v) for x, v in ride)
        assert "clutch" not in track.get("auto", {})
        track.setdefault("auto", {})["clutch"] = lane(clutch)
        track["fx"].append({"type": "gain", "gain": mod("auto.clutch", "0dB", amount)})
    # Three dry heads across the middle. Keep the wash on the rim,
    # but take the new skins out of its room and close them by hand.
    part(
        "rack",
        drum,
        -3.6,
        -0.08,
        fx=[
            "hp cutoff=134",
            "tape drive=.67 warmth=.43",
            "filter kind=peak cutoff=186 q=.9 gain=3dB",
        ],
    )
    # Tuck the hats, not the D. Keep the wet kit out of this move
    # and cut the dry floor head before the next chord lands.
    for track in tracks:
        k = track["name"]
        if k not in (
            "rack",
            "cinder",
            "wheel",
            "bogie",
            "traction",
            "iron",
        ):
            continue
        t = START["summit"] + 3 * BAR
        if k == "rack":
            ride = [
                (8.6, 0),
                (9, -1),
                (9.26, 0.2),
                (9.47, -17),
                (9.88, -17),
                (9.99, 5),
                (10.36, 5),
                (10.68, -14),
                (11, 2.8),
                (11.28, 1.9),
                (11.56, -17),
                (12.1, -15),
                (13, 0),
            ]
        else:
            if k in ("wheel", "bogie", "traction"):
                ride = []
                for beat, g in [(8, 1.2), (10, 2.9), (12, 2.4)]:
                    ride.extend(
                        [(beat - 0.09, 0), (beat + 0.01, g), (beat + 0.61, g), (beat + 1.07, 0)]
                    )
            elif k == "iron":
                ride = [
                    (9.92, 0),
                    (10.01, 3.1),
                    (10.43, 3.1),
                    (10.9, 0),
                    (11.88, 0),
                    (12.04, 1.6),
                    (12.62, 1.6),
                    (13, 0),
                ]
            else:
                ride = [(8.72, 0), (8.98, -7), (11.55, -7), (11.92, 0)]
        assert "rackfall" not in track.get("auto", {})
        track.setdefault("auto", {})["rackfall"] = lane([(0, 0)] + [(t + x, v) for x, v in ride])
        track["fx"].append({"type": "gain", "gain": mod("auto.rackfall", "0dB", 1)})
    # Keep the room on the kit and distant whistle. A close, dry pipe
    # steals the two low picks and answers over the floor head.
    part(
        "cab",
        next(track["patch"] for track in tracks if track["name"] == "driver"),
        -8.5,
        -0.14,
        fx=["hp cutoff=155", "filter kind=peak cutoff=870 q=1.04 gain=2dB", "lp cutoff=4960"],
    )
    for track in tracks:
        k = track["name"]
        if track.get("sends"):
            continue

        if k in ("iron", "rust", "traction"):
            a = entrance + 36
            g = 4.5 if k == "traction" else 3.6
            track.setdefault("auto", {})["gravel"] = lane(
                [
                    (0, 0),
                    (a - 0.62, 0),
                    (a - 0.22, -11),
                    (a - 0.035, -11),
                    (a, g),
                    (a + 1.42, g),
                    (a + 2.2, 0),
                    (a + 7.91, 0),
                    (a + 8, 2.5),
                    (a + 11.1, 2.5),
                    (a + 11.68, -14),
                    (a + 11.89, -14),
                    (a + 11.99, 0),
                ]
            )
            track["fx"].append({"type": "gain", "gain": mod("auto.gravel", "0dB", 1)})
        if k not in ("traction", "cab", "iron", "rust"):
            a = entrance + 36
            track.setdefault("auto", {})["platform"] = lane(
                [(0, 0), (a - 0.37, 0), (a - 0.01, 1), (a + 11.81, 1), (a + 11.997, 0)]
            )
            track.setdefault("fx", []).append(
                {"type": "gain", "gain": mod("auto.platform", "0dB", -70)}
            )
    # A bellows under the three exposed pipes. Open the same five
    # valves as at the ticket gate, twice as far apart. The pressure
    # catches on the flattened last note before it reaches D.
    draw = air + 4 * BAR
    for turn in range(2):
        for i, (tick, root) in enumerate(zip(FEET, FARE, strict=True)):
            n = root - int(i == 4 and turn == 0)
            t = draw + 2 * turn * BAR + 2 * tick
            # Snap the second valve closed before the pipe answers.
            span = (4.72, 0.154, 3.05, 1.61, 1.54 if not turn else 2.46)[i]
            # Draw the first G up under the organ. The last two
            # strokes lock together like the teeth of the brake.
            pitch = "-4.3>-2.4>-.2>0>.14" if not i else "-.11>0>.03>-.06"
            force = (
                ".18>.26>.61>1>.41",
                ".94>.71>.29",
                ".68>.81>.53>.16",
                ".54>.84>.26",
                "1>.84>.48>.35>.14",
            )[i]
            if i == 4:
                pitch = "1.36>.09>0>-.07>-.11"
            play(
                "bellows",
                t,
                key(n) + f"^tension={pitch}^draw={force}",
                span,
                0.99 if i == 4 else 0.82 + 0.09 * turn,
            )
    chest = {
        "play": {"gate": 1},
        "synth": {
            "layers": [
                {"name": "lung", "wave": "sine", "level": "-3dB"},
                {
                    "wave": "pulse",
                    "ratio": 2.004,
                    "width": mod("expr.draw", 0.13, 0.31),
                    "level": "-10dB",
                },
                {
                    "wave": "sine",
                    "ratio": 8.037,
                    "pm": [{"from": "lung", "depth": mod("expr.draw", 4.2, 10.9)}],
                    "level": "-7dB",
                },
                {
                    "wave": "saw",
                    "ratio": 1.498,
                    "level": "-4dB",
                },
                {
                    "wave": "saw",
                    "ratio": 3.007,
                    "level": "-8dB",
                },
            ],
            "filters": [{"kind": "lp", "cutoff": mod("expr.draw", 420, 2.86), "q": 0.71}],
            "pitch": mod("expr.tension", 0, 1),
            "amp": "a=6ms d=78ms s=.86 r=8ms",
        },
    }
    part(
        "bellows",
        chest,
        -20.2,
        auto={
            "seal": lane(
                [(0, 1), (draw - 1, 1), (draw - 0.5, 0), (draw + 47, 0), (draw + 47.82, 1)]
            )
        },
        fx=[
            "hp cutoff=48",
            "tape drive=.96 warmth=.12",
            "drive shape=crush bits=8 downsample=5 mix=.31",
            "filter kind=peak cutoff=816 q=1.2 gain=4dB",
            "lp cutoff=3830",
            {"type": "gain", "gain": mod("auto.seal", "0dB", -120)},
        ],
    )
    assert not notes
    # Answer the low pairs with the ticket rhythm up two octaves.
    # Swap shoulders on each call; let the low D cross the bar line.
    relay = START["ignition"] + 4 * BAR
    elbows = ("port", "starboard")

    for relay_cycle in range(3):
        relay_bar = relay + 2 * BAR * relay_cycle
        for shoulder, hand in enumerate(elbows):
            if shoulder == relay_cycle % 2:
                for foot, note_no, hold in zip(
                    FEET, FARE, (0.58, 0.42, 0.52, 0.56, 1.09), strict=True
                ):
                    play(
                        hand,
                        relay_bar + foot + 0.012 + 0.033 * shoulder,
                        key(note_no + 24) + "^pm=.23^up=0^thump=.63",
                        hold,
                        0.98,
                    )
            else:
                play(hand, relay_bar + 1.08, "G1,D2^pm=.27^up=0", 2.36, 0.93)
                play(hand, relay_bar + 5.08, "A1,E2^pm=.27^up=0", 2.31, 0.93)
                play(hand, relay_bar + 9.08, "D2,A2^pm=.08^up=0", 4.18, 0.98)

    # Close the upper cabinet between strokes. The low chord ducks
    # for the kick pairs, then comes back without a second pick.
    def shutters(cycles):
        points = [(0, 1)]
        for call in cycles:
            mark = relay + 2 * BAR * call
            for strike, open_for in [
                (0, 0.31),
                (1, 0.17),
                (2, 0.36),
                (3, 0.14 if call != 3 else 0.08),
                (4, 0.72 if call == 3 else 0.32),
                (5, 0.34),
                (6, 1.03),
                (8, 0.16),
                (9, 0.42 if call == 1 else 0.16),
                (10, 1.06),
                (12, 0.34),
            ]:
                edge_time = mark + strike
                points.extend(
                    [
                        (edge_time - 0.06, 1),
                        (edge_time + 0.026, 0),
                        (edge_time + open_for, 0),
                        (edge_time + open_for + 0.086, 1),
                    ]
                )
        return lane(points)

    for shoulder, hand in enumerate(elbows):
        part(
            hand,
            pickup(shoulder),
            -17,
            0.84 if shoulder else -0.84,
            auto={
                "shutter": shutters(range(3)),
                "railcut": lane(
                    [(0, 1), (relay - 0.3, 1), (relay, 0), (relay + 61.4, 0), (relay + 61.68, 1)]
                ),
            },
            fx=cab(shoulder)
            + [
                {"type": "gain", "gain": mod("auto.shutter", "0dB", -26)},
                {"type": "gain", "gain": mod("auto.railcut", "0dB", -120)},
            ],
        )
    # Let the pipes deliver the answer without a room tail into summit.
    for foot, note_no, hold in zip(FEET, FARE, (0.78, 0.48, 0.79, 0.53, 1.11), strict=True):
        play(
            "loft",
            relay + 6 * BAR + foot + 0.026,
            key(note_no + 12)
            + ("," + key(note_no + 24) if foot == 4 else "")
            + "^rise=.85>.65>.33>.06^sag=.32>0>-.09",
            hold,
            0.93,
        )
    part(
        "loft",
        organ(),
        -17.5,
        auto={
            "shutter": shutters([3]),
            "liftkey": lane(
                [(0, 0), (relay + 75.8, 0), (relay + 76, 1), (relay + 76.5, 1), (relay + 76.94, 0)]
            ),
            "loftcut": lane(
                [(0, 1), (relay + 71.5, 1), (relay + 72, 0), (relay + 83.65, 0), (relay + 83.97, 1)]
            ),
        },
        fx=[
            "hp cutoff=132",
            "tape drive=.81 warmth=.43",
            "lp cutoff=3820",
            {"type": "gain", "gain": mod("auto.shutter", "0dB", -26)},
            {"type": "gain", "gain": mod("auto.liftkey", "0dB", 8)},
            {"type": "gain", "gain": mod("auto.loftcut", "0dB", -120)},
        ],
    )
    assert not notes
    for original in tracks:
        if original["name"] not in ("iron", "rust", "flange"):
            continue
        handoff = [(0, 0)]
        for relay_cycle in range(4):
            relay_bar = relay + 2 * BAR * relay_cycle
            handoff.extend(
                [
                    (relay_bar - 0.29, 0),
                    (relay_bar - 0.03, 1),
                    (relay_bar + 1.12, 0.65),
                    (relay_bar + 1.34, 4),
                    (relay_bar + 1.94, 4),
                    (relay_bar + 2.04, 0 if relay_cycle == 3 else -0.36),
                    (relay_bar + 2.66, 0 if relay_cycle == 3 else -0.36),
                    (relay_bar + 2.94, 0 if relay_cycle == 3 else 3),
                    (relay_bar + 3.93, 0 if relay_cycle == 3 else 3),
                    (relay_bar + 4.01, 0 if relay_cycle == 3 else -0.76),
                    (relay_bar + 4.76, 0 if relay_cycle == 3 else -0.36),
                    (relay_bar + 4.96, 0.56),
                    (relay_bar + 8.16, 0.56),
                    (relay_bar + 8.35, 3),
                    (relay_bar + 8.93, 3),
                    (relay_bar + 9.02, -1.22 if relay_cycle == 1 else -0.62),
                    (relay_bar + 9.22, -1.22 if relay_cycle == 1 else -0.62),
                    (relay_bar + 9.35, -1 if relay_cycle == 1 else 3),
                    (relay_bar + 9.70, -0.72 if relay_cycle == 1 else 3),
                    (relay_bar + 9.94, 3),
                    (relay_bar + 10.015, -0.3),
                    (relay_bar + 11.63, -0.3),
                    (relay_bar + 11.96, 0),
                ]
            )
        assert "handoff" not in original.get("auto", {})
        original.setdefault("auto", {})["handoff"] = lane(handoff)
        original.setdefault("fx", []).append(
            {"type": "gain", "gain": mod("auto.handoff", "0dB", -4)}
        )
    # Let the low kick doubles and metal strokes punch through.
    for relay_part in tracks:
        player = relay_part["name"]
        if player not in ("wheel", "bogie", "traction", "piston"):
            continue
        marks = {"wheel": [76, 81], "bogie": [76, 81], "traction": [76, 81], "piston": [2, 26, 50]}[
            player
        ]
        emphasis = [(0, 0)]
        for mark in marks:
            beat_time = relay + mark
            emphasis.extend(
                [
                    (beat_time - 0.05, 0),
                    (beat_time + 0.012, 1),
                    (beat_time + 0.4, 1),
                    (beat_time + 0.66, 0),
                ]
            )
        assert "snapback" not in relay_part.get("auto", {})
        relay_part.setdefault("auto", {})["snapback"] = lane(emphasis)
        relay_part.setdefault("fx", []).append(
            {
                "type": "gain",
                "gain": mod("auto.snapback", "0dB", 2.45 if player != "piston" else 1.7),
            }
        )
    gaps = [(0, 0)]
    # Stop the return from the room with the players. Release the
    # grille in time for the low pick on each side of the whistle.
    for section, n in [("ticket", 8), ("summit", 12)]:
        for j in range(n):
            for x in (4, 8) if section == "ticket" else (0, 4, 8, 10):
                t = START[section] + j * BAR + x
                depth = 1.85 if section == "ticket" else 1.32 if x == 0 else 1.81
                if section == "ticket" and x == 8:
                    gaps.extend([(t - 0.85, 0), (t - 0.67, 1.58), (t - 0.05, 1.58), (t, 0)])
                else:
                    gaps.extend([(t - 0.59, 0), (t - 0.41, depth), (t - 0.05, depth), (t, 0)])
    for j in range(12, 16):
        for x in (3, 4, 7, 8):
            t = peak + j * BAR + x
            # Give the previous note its first half; release before the next stroke.
            depth = 2.49 if k in (3, 7) else 1.98
            gaps.extend([(t - 0.57, 0), (t - 0.41, depth), (t - 0.05, depth), (t, 0)])
    # The engine misses a revolution. Leave a short strike on the snare;
    # the bent string and a low pressure whistle split the ticket.
    incline = START["grade"]
    for tr in tracks:
        if tr["name"] not in ("iron", "rust"):
            continue
        assert "coast" not in tr.get("auto", {})
        coast = [(0, 0)]
        for a in [incline, incline + 24]:
            coast.extend(
                [
                    (a + 2.49, 0),
                    (a + 2.71, 1),
                    (a + 2.94, 1),
                    (a + 3.003, 0),
                    (a + 3.46, 0),
                    (a + 3.74, 1),
                    (a + 5.77, 1),
                    (a + 5.97, 0),
                    (a + 6.93, 0),
                    (a + 7.05, 1),
                    (a + 7.93, 1),
                    (a + 8.01, 0.018),
                    (a + 8.33, 0.018),
                    (a + 8.53, 1),
                    (a + 11.52, 1),
                    (a + 11.91, 0),
                ]
            )
        tr.setdefault("auto", {})["coast"] = lane(coast)
        tr.setdefault("fx", []).append({"type": "gain", "gain": mod("auto.coast", "0dB", -96)})
    # Catch the high hammer against the bent note. Bring the
    # bass in under the whistle rather than before it.
    for tr in tracks:
        if tr["name"] not in ("traction", "piston", "guard"):
            continue
        assert "lurch" not in tr.get("auto", {})
        points = [(0, 0)]
        for a in [incline, incline + 24]:
            for x in {"traction": [3, 8, 9], "piston": [1, 5, 7, 11], "guard": [1.474]}[tr["name"]]:
                t = a + x
                if x == 1:
                    continue
                push = {1.474: 0, 3: 0.8, 5: 3.2, 8: 3.2}.get(x, 2.1)
                points.extend(
                    [
                        (t - (0.66 if x == 3 else 0.51), 0),
                        (t - (0.48 if x == 3 else 0.38), -5.1 if x == 3 else -2.7),
                        (t - 0.06, -5.1 if x == 3 else -2.7),
                        (t, push),
                        (t + 0.23, push),
                        (t + 0.42, 0),
                    ]
                )
        tr.setdefault("auto", {})["lurch"] = lane(points)
        tr.setdefault("fx", []).append({"type": "gain", "gain": mod("auto.lurch", "0dB", 1)})
    # Cut the hiss just before the two snatches.
    cym = next(tr for tr in tracks if tr["name"] == "cinder")
    assert "swing" not in cym.get("auto", {})
    points = [(0, 0)]
    for a in [incline, incline + 24]:
        for x in (4, 8):
            t = a + x
            points.extend(
                [
                    (t - 0.73, 0),
                    (t - 0.59, -4),
                    (t - 0.09, -4),
                    (t, 1.2),
                    (t + 0.37, 1.2),
                    (t + 0.55, 0),
                ]
            )
    cym.setdefault("auto", {})["swing"] = lane(points)
    cym.setdefault("fx", []).append({"type": "gain", "gain": mod("auto.swing", "0dB", 1)})
    clamp = [(0, 1)]
    cutoff = [(0, 1)]
    for a in [incline, incline + 24]:
        for x, n, d, pull in [
            # Lean behind the first train. On the next climb, lock to the wheels.
            (
                2.36 if a == incline else 2.037,
                31,
                0.28 if a == incline else 0.279,
                "2.7>1>.17>0>-.32",
            ),
            (3.046, 34, 0.314, "-.7>0>.15"),
            (4.043, 33, 0.28, "0>0>-.4>-2"),
        ]:
            play("cable", a + x, key(n) + "^haul=" + pull + "^pm=.38^up=0", d, 0.96)
            t = a + x
            amount = 0.069 if x > 4 else 0.022 if x < 3 else 0.018
            clamp.extend([(t - 0.09, 1), (t, amount), (t + d - 0.14, amount), (t + d, 1)])
        cutoff.extend(
            [
                (a + 7.9, 1),
                (a + 8, 0),
                (a + 8.21, -0.079),
                (a + 8.32, 1),
                (a + 10.87, 1),
                (a + 11, 0),
                (a + 11.51, 0),
                (a + 11.74, 1),
            ]
        )
        sing(a + 8.035, 55, 0.48, "lift", 0.97, voice="steam")
        sing(a + 11.015, 62 if a == incline else 61, 1.25, "drop", 0.96, voice="steam")
    part(
        "cable",
        pickup(1),
        -13.8,
        -0.23,
        auto={"clamp": lane(clamp)},
        fx=cab(1) + [{"type": "gain", "gain": mod("auto.clamp", "0dB", -120)}],
    )
    part(
        "steam",
        whistle(),
        -14.2,
        0.33,
        auto={"cutoff": lane(cutoff)},
        fx=[
            "hp cutoff=240",
            "tape drive=.83 warmth=.21",
            "lp cutoff=5400",
            {"type": "gain", "gain": mod("auto.cutoff", "0dB", -120)},
        ],
    )
    assert not notes
    # Express: the two wheels skip their teeth. Keep the train going on
    # bass and kick, let the hands slip a sixteenth, catch them on one.
    brake = START["express"] + 8 * BAR
    for carriage in tracks:
        if carriage["name"] not in ("iron", "rust", "flange"):
            continue
        assert "skid" not in carriage.get("auto", {}) and not carriage.get("sends")
        moves = [
            (23.72, 0),
            (24, -19),
            (31.66, -19),
            (32.01, 1.5),
            (32.57, -3),
            (32.82, -19),
            (35.76, -19),
            (36, 0),
            (36.67, 0),
            (36.94, -19),
            (43.68, -19),
            (43.98, 0.8),
            (44.37, -6),
            (44.58, -18),
            (44.83, -18),
            (45.01, -2),
            (45.4, -2),
            (45.58, -19),
            (47.74, -19),
            (48, 0),
            (48.51, 0),
            (48.77, -8),
            (57.78, -8),
            (58, 0),
            (60.54, 0),
            (60.82, -8),
            (69.73, -8),
            (70, 0),
            (71.62, 0),
            (71.98, 0),
            (89.57, 0),
            (89.94, -72),
            (90.86, -72),
            (91.81, 0),
        ]
        carriage.setdefault("auto", {})["skid"] = lane(
            [(0, 0)] + [(brake + dt, q) for dt, q in moves]
        )
        carriage["fx"].append({"type": "gain", "gain": mod("auto.skid", "0dB", 1)})
    # Cut each skid against the hub. Leave the head of the kick intact.
    for bed in tracks:
        name = bed["name"]
        if name not in ("traction", "wheel", "bogie", "iron", "rust", "flange", "signal"):
            continue
        assert not bed.get("sends") and "slack" not in bed.get("auto", {})
        trim = [(0, 0)]
        for i in (26, 34, 38, 46, 49, 57, 61, 69):
            t = brake + i
            depth = (
                -21
                if name in ("traction", "bogie", "wheel") and i in (26, 38, 49, 61)
                else -15
                if name in ("traction", "bogie", "wheel")
                else -11
            )
            trim.extend(
                [
                    (t - (0.67 if i in (26, 38, 49) else 0.64), 0),
                    (t - (0.52 if i in (26, 38, 49) else 0.46), depth),
                    (t - 0.05, depth),
                    (t + 0.032, 0),
                ]
            )
        bed.setdefault("auto", {})["slack"] = lane(trim)
        bed["fx"].append({"type": "gain", "gain": mod("auto.slack", "0dB", 1)})
    for bed in tracks:
        if bed["name"] not in ("wheel", "bogie", "traction"):
            continue
        snap = [(0, 0)]
        for i in (25, 37, 45, 56):
            t = brake + i
            snap.extend(
                [
                    (t - (0.69 if i == 45 else 0.50), 0),
                    (t - (0.51 if i == 45 else 0.31), -6 if i == 45 else -4),
                    (t - 0.06, -4),
                    (t + 0.004, 5.6 if i == 45 else 2.9),
                    (t + 0.34, 5.6 if i == 45 else 2.9),
                    (t + 0.48, 0),
                ]
            )
        assert "dog" not in bed["auto"]
        bed["auto"]["dog"] = lane(snap)
        bed["fx"].append({"type": "gain", "gain": mod("auto.dog", "0dB", 1)})
    # Keep the top of the old pick on the three straight pulses.
    for bed in tracks:
        if bed["name"] not in ("cinder", "iron", "rust", "flange"):
            continue
        spoke = [(0, 0)]
        for i in (32, 44, 52, 56, 64):
            t = brake + i
            high = 5.3 if bed["name"] == "cinder" else 2.9 if i in (32, 44) else 6
            spoke.extend([(t - 0.14, 0), (t - 0.02, high), (t + 0.43, high), (t + 0.52, 0)])
        assert not bed.get("sends") and "spoke" not in bed["auto"]
        bed["auto"]["spoke"] = lane(spoke)
        bed["fx"].append({"type": "gain", "gain": mod("auto.spoke", "0dB", 1)})
    # Cut the whistle reply to the bell across the turn.
    for bed in tracks:
        if bed["name"] not in (
            "signal",
            "cinder",
            "wheel",
            "iron",
            "rust",
            "flange",
            "traction",
            "bogie",
        ):
            continue
        rail = [(0, 0)]
        for i in (44, 56):
            t = brake + i
            rail.extend([(t - 0.93, 0), (t - 0.7, -9), (t - 0.09, -9), (t - 0.01, 0)])
        assert not bed.get("sends") and "railcut" not in bed["auto"]
        bed["auto"]["railcut"] = lane(rail)
        bed["fx"].append({"type": "gain", "gain": mod("auto.railcut", "0dB", 1)})
    for side, hand in enumerate(("brass", "shoeplate")):
        shut = [(0, 1)]
        for i, (head, third, lock, root) in enumerate(
            [(26, 34, 36, 31), (38, 46, 48, 31), (49, 57, 58, 38), (61, 69, 70, 37)]
        ):
            for slot, p, hold in [
                (
                    head if not side else third,
                    (31, 34, 31, 31)[i] if not side else (34, 33, 33, 34)[i],
                    0.32 if third in (57, 69) else 0.53,
                ),
                (lock, root, 0.29 if lock in (36, 48) else 0.48),
            ]:
                t = brake + slot + 0.012 + side * 0.017
                chord = key(p) + "," + key(p + 7)
                play(
                    hand,
                    t,
                    chord
                    + (
                        "^pm=.24^up=0^haul=.23>0>-.18"
                        if slot == lock
                        else "^pm=.59^up=1^haul=1.8>.1>-.08"
                    ),
                    hold,
                    0.98,
                )
                shut.extend(
                    [(t - 0.11, 1), (t - 0.01, 0), (t + hold - 0.1, 0), (t + hold + 0.045, 1)]
                )
        part(
            hand,
            pickup(side),
            -10.4,
            0.74 if side else -0.74,
            auto={"stopshoe": lane(shut)},
            fx=cab(side) + [{"type": "gain", "gain": mod("auto.stopshoe", "0dB", -120)}],
        )
    # Stretch the five across the last two bars. Let the pipe skip
    # the rim and the toms, then fall silent for the hymn.
    reed = organ()
    reed["synth"]["layers"][1]["level"] = "-15dB"
    reed["synth"]["amp"] = "a=3ms d=159ms s=.81 r=39ms"
    vent = [(0, 1)]
    for slot, p, hold in [
        (72, 43, 0.28),
        (76, 46, 1.26),
        (80, 45, 0.36),
        (84, 43, 0.27),
        (88, 50, 1.22),
    ]:
        t = brake + slot + 0.023
        play("pedalpipe", t, key(p) + "^rise=.95>.7>.45>.93^sag=.23>0>0>-.3", hold, 0.93)
        vent.extend([(t - 0.15, 1), (t, 0), (t + hold - 0.13, 0), (t + hold + 0.04, 1)])
    part(
        "pedalpipe",
        reed,
        -10.2,
        auto={"vent": lane(vent)},
        fx=[
            "hp cutoff=85",
            "tape drive=.61 warmth=.3",
            "lp cutoff=2890",
            {"type": "gain", "gain": mod("auto.vent", "0dB", -120)},
        ],
    )
    # Transfer. Pipe names the fare. Left pushes the middle note
    # down a fret. Right hauls it back across the next bar line.
    changeover = START["transfer"]
    for stock in tracks:
        chair = stock["name"]
        if chair not in ("traction", "iron", "rust", "flange"):
            continue
        assert not stock.get("sends") and "pointsman" not in stock.get("auto", {})
        cuts = [(0, 0)]
        for off, until, level in [
            (4.99, 5.67, -7),
            (10.62, 11.97, -9),
            (15.46, 15.98, -13),
            (20.43, 21.97, -11),
            (27.68, 27.98, -11),
            (31.91, 33.96, -96),
            (39.44, 39.98, -12),
            (52.54, 53.73, -10),
            (63.26, 63.98, -15),
            (75.73, 75.99, -8),
            (87.29, 87.98, -16),
        ]:
            if chair == "traction" and level != -96:
                continue
            if level == -96 and chair not in ("traction", "flange"):
                continue
            cuts.extend(
                [
                    (changeover + off - 0.13, 0),
                    (changeover + off, level),
                    (changeover + until - 0.11, level),
                    (changeover + until, 0),
                ]
            )
        stock.setdefault("auto", {})["pointsman"] = lane(cuts)
        stock.setdefault("fx", []).append({"type": "gain", "gain": mod("auto.pointsman", "0dB", 1)})
    # G without the bass. Bring it back on the whistle pickup,
    # then let the toms have the end of the next bar.
    for bank, frets in enumerate(
        (
            [
                (4.077, "A1,A2", 1.32),
                (8.047, "G1", 0.51),
                (16.001, "A1,A2", 0.82),
                (28.006, "A1,A2", 1.23),
                (32.07, "G1,D2", 0.84),
                (40.001, "A1,A2", 1.13),
                (44.03, "G2", 0.31),
                (52.017, "A1,E2", 0.76),
                (63.028, "Bb1,F2", 0.29),
                (76.025, "A1,E2", 0.87),
                (88.43, "A1,E2,A2", 0.58),
            ],
            [
                (10.045, "D4", 3.84),
                (15.04, "Bb3", 0.32),
                (20.013, "D4", 1.04),
                (22.04, "C#4", 1.17),
                (34.041, "A3", 3.87),
                (39.039, "Bb3", 0.26),
                (51.031, "Bb3", 0.62),
                (64.034, "A3", 0.82),
                (75.014, "Bb3", 0.42),
                (87.008, "Bb3", 0.23),
            ],
        )
    ):
        lever = ("pawl", "ratline")[bank]
        latch_gate = [(0, 1)]
        for tick, pitch, span in frets:
            tug = changeover + tick
            slide = (
                ("^haul=-2>0>-5>-9>-4>0>.31>-.23" if span > 2 else "^haul=1.15>.26>0>-.07")
                if bank
                else ""
            )
            play(
                lever,
                tug,
                pitch
                + ("^pm=.12^up=1" if bank else "^pm=.14^thump" if tick > 88 else "^pm=.74^thump")
                + slide,
                span,
                0.98,
            )
            latch_gate.extend([(tug - 0.09, 1), (tug, 0)])
            if bank and span > 2:
                toe = changeover + (12 if tick < 12 else 36)
                latch_gate.extend(
                    [(toe - 0.91, 0), (toe - 0.71, 1), (toe + 0.55, 1), (toe + 0.82, 0)]
                )
            latch_gate.extend([(tug + span - 0.14, 0), (tug + span + 0.03, 1)])
        part(
            lever,
            pickup(bank),
            -14.2 if bank else -8.5,
            0.79 if bank else -0.82,
            auto={"escapement": lane(latch_gate)},
            fx=cab(bank)
            + [
                "filter kind=peak cutoff=1440 q=.85 gain=-5dB",
                "lp cutoff=3500",
                {"type": "gain", "gain": mod("auto.escapement", "0dB", -115)},
            ],
        )
    last_palm = next(item for item in tracks if item["name"] == "pawl")
    last_palm["auto"]["backheel"] = lane(
        [
            (0, 0),
            (changeover + 87.78, 0),
            (changeover + 88.39, 4.4),
            (changeover + 88.99, 4.4),
            (changeover + 89.48, 0),
        ]
    )
    last_palm["fx"].append({"type": "gain", "gain": mod("auto.backheel", "0dB", 1)})
    signaller = organ()
    signaller["synth"]["amp"] = "a=2ms d=130ms s=.63 r=29ms"
    for ring, note_name, airtime in [
        (34.025, "D4", 0.51),
        (48.09, "G4", 2.32),
        (51.017, "Bb4", 0.54),
        (52.055, "A4", 0.87),
        (56.034, "G4", 0.39),
        (58.021, "D5", 1.33),
    ]:
        play(
            "whistle",
            changeover + ring,
            note_name + "^rise=.4>.96>.68>.49^sag=-.8>0>.03>-.16",
            airtime,
            0.88,
        )
    part(
        "whistle",
        signaller,
        -16.7,
        fx=["hp cutoff=330", "tape drive=.36 warmth=.41", "lp cutoff=3650"],
    )
    # Cut across the long valve with transfer's low G, twice. Chase the foot
    # with two threes. Throw the last stroke to the far side of the snare.
    shutters25 = [(0, 0)]
    for lap25 in (0, 1):
        shaft25 = START["tunnel"] + 48 + 48 * lap25
        for edge25, span25, grip25 in [(18.105, 0.46, ".19"), (20.14, 0.52, ".66")]:
            hit25 = shaft25 + edge25
            play("coupler", hit25, "G1,G2^pm=" + grip25 + "^haul=.03>-.15>0", span25, 0.98)
            shutters25.extend(
                [
                    (hit25 - 0.09, 0),
                    (hit25, 1),
                    (hit25 + span25 - 0.14, 1),
                    (hit25 + span25 + 0.04, 0),
                ]
            )
        for mark25, key25 in zip(
            # Three steps apart first. Then close to two on the organ upstrokes.
            (24.142, 27.073, 30.105, 32.11, 36.141, 41.032)
            if not lap25
            else (25.035, 27.066, 29.053, 32.042, 36.015, 41.032),
            ("D5", "Bb4", "G4", "A4", "Bb4", "F5")
            if not lap25
            else ("G4", "Bb4", "D5", "C#5", "D5", "G5"),
            strict=True,
        ):
            cast25 = mark25 == 41.032
            play(
                "spark" if cast25 else "arc",
                shaft25 + mark25,
                key25 + "^weld=.93>.38>.11^skate=-.44>.02>0",
                0.31 if cast25 else 0.155 if mark25 == 36.015 else 0.34,
                0.98 if cast25 else 0.88,
            )
    part(
        "coupler",
        pickup(True),
        -14.3,
        0.52,
        auto={"shutters": lane(shutters25)},
        fx=cab(True)
        + ["lp cutoff=2820", {"type": "gain", "gain": mod("auto.shutters", "-105dB", 105)}],
    )
    for rail25, side25, depth25 in [("arc", -0.74, 2.7), ("spark", 0.87, 4.2)]:
        part(
            rail25,
            {
                "play": {"gate": 1},
                "synth": {
                    "layers": [
                        {"wave": "sine", "name": "brush", "ratio": 2.01, "audible": False},
                        {
                            "wave": "sine",
                            "pm": [{"from": "brush", "depth": mod("expr.weld", 0.08, depth25)}],
                        },
                    ],
                    "amp": "a=.6ms d=23ms s=.28 r=9ms",
                    "pitch": mod("expr.skate", 0, 1),
                },
            },
            -5.7 if side25 < 0 else -8.2,
            side25,
            fx=["hp cutoff=510", "tape drive=.43 warmth=.27", "lp cutoff=6120"],
        )
    # Descent. Three whistle calls above the left shoe. Leave the foot
    # on its own, then run the fare through two jaws closing together.
    brake26 = START["air"] - BAR
    for call26, pitch26 in enumerate(("A4", "G#4", "F4")):
        play(
            "relief",
            # Skip the ghost in the middle bar. Wait for the snare.
            brake26 - (3 - call26) * BAR + (6.093 if call26 == 1 else 4.093),
            pitch26 + "^door=.21>.92>.13^wind=.43>.76>.19^valve=-.7>0>.04",
            0.59,
            0.86,
        )
    # Intervals at 48 ticks per beat: 42, 33, 24, 15. The two hands
    # split on D. The right wrist falls to G as the pipe climbs to G.
    stops26 = [(0, 0)]
    for tick26, note26, palm26, span26 in zip(
        (0.57, 4.07, 6.82, 8.82, 10.07),
        FARE,
        (0.94, 0.81, 0.72, 0.53, 0.07),
        (1.28, 0.19, 0.34, 0.65, 0.79),
        strict=True,
    ):
        now26 = brake26 + tick26
        play("stepper", now26, key(note26) + f"^pm={palm26}^up=0", span26, 0.98)
        swing26 = "0>0>-.8>-4.6>-7>-7" if note26 == 38 else ".11>-.08>0"
        play(
            "flyback",
            now26 + 0.032,
            key(note26 + 12) + f"^pm={palm26}^up=0^haul={swing26}",
            span26,
            0.96,
        )
        # Let the last two strokes back off as the whistle takes the D.
        pull26 = 0.964 if tick26 > 8 else 1
        stops26.extend(
            [
                (now26 - 0.08, 0),
                (now26, pull26),
                (now26 + span26 - 0.12, pull26),
                (now26 + span26 + 0.04, 0),
            ]
        )
    play(
        "relief",
        brake26 + 10.07,
        "D4^door=.31>1>.87>.21^wind=.73>.98>.33^valve=0>0>.5>2.9>5>5",
        0.79,
        0.99,
    )
    for jaw26, right26, level26, pan26 in (
        ("stepper", False, -16.6, -0.71),
        ("flyback", True, -18.3, 0.68),
    ):
        gate26 = jaw26 + "stop"
        part(
            jaw26,
            pickup(right26),
            level26,
            pan26,
            auto={gate26: lane(stops26)},
            fx=cab(right26)
            + ["lp cutoff=4600", {"type": "gain", "gain": mod("auto." + gate26, "-108dB", 108)}],
        )
    part(
        "relief",
        whistle(),
        -13.9,
        0.22,
        auto={
            "vent26": lane(
                [
                    (0, 1),
                    (brake26 + 9, 1),
                    (brake26 + 10, 0.983),
                    (brake26 + 10.73, 0.983),
                    (brake26 + 10.91, 0),
                ]
            )
        },
        fx=[
            "hp cutoff=330",
            "tape drive=.48 warmth=.32",
            "lp cutoff=5800",
            {"type": "gain", "gain": mod("auto.vent26", "-108dB", 108)},
        ],
    )
    # Ignition: break the six paired kicks away from the five-note fare.
    # Let the feet keep counting while the hands wait for the other end.
    siding27 = START["ignition"] + 2 * BAR
    for old27 in tracks:
        if old27["name"] not in {"iron", "rust", "traction", "flange"}:
            continue
        assert not old27.get("sends") and "sidetrack" not in old27.get("auto", {})
        old27.setdefault("auto", {})["sidetrack"] = lane(
            [
                (0, 0),
                (siding27 - 0.22, 0),
                # Hang onto the opening guitar double. Clear the strings
                # for the B flat and A, then double the held A on five.
                (siding27 - 0.03, 0.021 if old27["name"] in {"iron", "rust"} else 1),
                (siding27 + 0.76, 0.021 if old27["name"] in {"iron", "rust"} else 1),
                (siding27 + 0.99, 0),
                (siding27 + 2.66, 0),
                (siding27 + 2.92, 1),
                # Keep the downstroke on nine, then hit the open D
                # again a sixteenth later. The pipe picks it up.
                (siding27 + 4.74, 1),
                (siding27 + 4.97, 0),
                (siding27 + 17.54, 0),
                (siding27 + 17.86, 1),
                # Double the final D: the band takes the second punch.
                (siding27 + 20.78, 1),
                (siding27 + 20.97, 0),
            ]
        )
        old27.setdefault("fx", []).append(
            {"type": "gain", "gain": mod("auto.sidetrack", "0dB", -100)}
        )

    # The low string hits the third rail. Let it spit in fifths as the
    # first note holds, then slam the two short notes against the kicks.
    shoe27 = {
        "play": {"gate": 1},
        "synth": {
            "layers": [
                {"name": "contact", "wave": "sine", "level": "-3dB"},
                {
                    "wave": "pulse",
                    "ratio": 1.997,
                    "width": mod("expr.arc", 0.49, -0.34),
                    "level": "-9dB",
                },
                {
                    "wave": "saw",
                    "ratio": 3.004,
                    "level": "-10dB",
                    "pm": [{"from": "contact", "depth": mod("expr.arc", 0.07, 1.88)}],
                },
            ],
            "pitch": mod("expr.lurch", 0, 1),
            "filters": [{"kind": "lp", "cutoff": mod("expr.arc", 311, 3.55), "q": 0.97}],
            "amp": "a=.9ms d=71ms s=.77 r=28ms",
        },
    }
    for spot27, tone27, hold27 in ((0, 31, 0.64), (3, 34, 0.61), (4, 33, 0.77), (20, 38, 0.72)):
        play(
            "collector",
            siding27 + spot27 + 0.071,
            key(tone27) + "^arc=.76>.53>.32>.23^lurch=.2>.05>0>-.05",
            hold27,
            0.97,
        )

    # Open the two sides together, a fifth on the left, an octave on
    # the right. Meet the bass on D before the toms.
    for k27, right27 in (("drawbar", False), ("headstock", True)):
        for spot27, tone27, hold27 in ((8, 31, 0.63), (10, 38, 0.97), (20, 38, 0.72)):
            chord27 = key(tone27) + "," + key(tone27 + (12 if right27 else 7))
            play(
                k27,
                siding27 + spot27 + (0.068 if right27 else 0.024),
                chord27 + "^pm=.09^up=0^thump=.98",
                hold27,
                0.96,
            )

    # A single calliope reads the hymn into the empty bar. Shorten
    # the G so that the three voices strike D together above the roll.
    for spot27, tone27, hold27 in ((12, 50, 1.36), (16, 53, 0.83), (18, 55, 1.43), (20, 50, 0.71)):
        play(
            "dispatch",
            siding27 + spot27 + 0.041,
            key(tone27) + "^wind=.86>.81>.52^door=.44>.68>.35^valve=.06>0>-.03",
            hold27,
            0.95,
        )

    for name27, patch27, gain27, pan27, chain27 in (
        (
            "collector",
            shoe27,
            -4.9,
            0,
            ["hp cutoff=32", "tape drive=.69 warmth=.57", "lp cutoff=3500"],
        ),
        ("drawbar", pickup(False), -15.9, -0.84, cab(False)),
        ("headstock", pickup(True), -15.7, 0.84, cab(True)),
        (
            "dispatch",
            whistle(),
            -11.5,
            0.21,
            ["hp cutoff=112", "tape drive=.39 warmth=.39", "lp cutoff=1770"],
        ),
    ):
        gate27 = [(0, 1)]
        for at27, _, hold27, _ in notes[name27]:
            gate27.extend(
                [(at27 - 0.06, 1), (at27, 0), (at27 + hold27 - 0.105, 0), (at27 + hold27 + 0.05, 1)]
            )
        part(
            name27,
            patch27,
            gain27,
            pan27,
            auto={"uncouple": lane(gate27)},
            fx=chain27 + [{"type": "gain", "gain": mod("auto.uncouple", "0dB", -100)}],
        )
    assert not notes
    return {
        "meta": {
            "title": "Black Mass Transit",
            "artist": "chirpers",
            "album": "Rated for Violence",
            "track": 7,
        },
        "about": "Two great beats. Three to each. Freight through a wind chest.",
        "tempo": BPM,
        "meter": "6/8",
        "tail": "0s",
        "ceiling": "-1.2dB",
        "event_stable": True,
        "tracks": tracks,
        "buses": {
            "underpass": {
                "fx": [
                    "hp cutoff=159",
                    "reverb kind=room decay=.77s mix=1 early=.74 predelay=11ms",
                    "compressor threshold=-25dB ratio=4 attack=6ms release=128ms makeup=5dB",
                    "lp cutoff=6700",
                ]
            },
            "bridge": {"fx": ["glue threshold=-19dB ratio=2 attack=21ms release=91ms mix=.65"]},
            "station": {
                "fx": [
                    "hp cutoff=480",
                    "delay time=312.5ms feedback=.21 tone=2900 mix=1 ping_pong=true",
                    "reverb kind=hall decay=1.73s mix=.48",
                ]
            },
        },
        "master": {
            "auto": {
                "cut": lane([(0, 0), (END - 2.59, 0), (END - 2.33, 1)]),
                "hiss": lane(
                    [
                        (0, 0),
                        (START["express"] - BAR, 0),
                        (START["express"], 0.66),
                        (START["hymn"] - BAR, 0.66),
                        (START["hymn"], 0),
                        (START["descent"] - BAR, 0),
                        (START["descent"], 0.87),
                        (air - BAR, 1),
                        (air, 0),
                    ]
                ),
                "gaps": lane(gaps),
                "draught": lane(
                    [
                        (0, 0),
                        (START["grade"], 0),
                        (START["express"], 0.55),
                        (START["hymn"], 1),
                        (START["transfer"], 0.38),
                        (START["tunnel"] - BAR, 0),
                        (START["descent"], 0),
                        (air, 0.77),
                        (entry - BAR, 0),
                        (peak, 0),
                        (peak + 4 * BAR, 0.76),
                        (START["terminal"], 0.74),
                        (START["terminal"] + 4 * BAR, 0),
                    ]
                ),
                # Open the gaps on D, the pinched-off A and the low G.
                # Leave the floor head at the bottom of the fall.
                "stair": lane(
                    [(0, 0)]
                    + [
                        (peak + 3 * BAR + x, v)
                        for x, v in [
                            (7.92, 0),
                            (8, 1.1),
                            (8.95, 1.1),
                            (9.13, 1.51),
                            (9.51, 1.51),
                            (9.75, -1.6),
                            (9.94, -1.6),
                            (10, 1.32),
                            # Give the choked A its chest after the pick clears.
                            (10.2, 1.32),
                            (10.29, 2.58),
                            (10.74, 2.58),
                            (10.95, 0),
                            (11.5, 0),
                            (11.92, -1.2),
                            (12, 1.48),
                            (13.18, 1.48),
                            (13.9, 0),
                            (14.97, 0),
                            (15.04, 0.73),
                            (15.94, 0.73),
                            (16.04, 1.12),
                            (16.51, 1.12),
                            (17, 0),
                        ]
                    ]
                ),
                "distant": lane([(0, 0), (air - 1, 0), (air, 1), (entry - 4, 0.31), (entry, 0)]),
            },
            "fx": [
                "hp cutoff=29",
                {
                    "type": "filter",
                    "kind": "peak",
                    "cutoff": 391,
                    "q": 1.18,
                    "gain": mod("auto.draught", "0dB", -3.3),
                },
                "filter kind=peak cutoff=348 q=1 gain=-2.1dB",
                {
                    "type": "filter",
                    "kind": "highshelf",
                    "cutoff": 6000,
                    "gain": mod("auto.hiss", "0dB", -3.65),
                },
                "glue threshold=-14dB ratio=2 attack=29ms release=83ms mix=.64",
                "gain gain=5dB",
                "limiter ceiling=-1.6dB release=73ms",
                "gain gain=1.6dB",
                {"type": "gain", "gain": mod("auto.distant", "0dB", -3.2)},
                {"type": "gain", "gain": mod("auto.gaps", "0dB", -3.8)},
                {"type": "gain", "gain": mod("auto.stair", "0dB", 1)},
                {"type": "gain", "gain": mod("auto.cut", "0dB", -120)},
            ],
        },
    }


if __name__ == "__main__":
    out = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).resolve().parents[3] / "songs/chirpers17-t7.yaml"
    )
    out.write_text(json.dumps(build(), indent=2) + "\n")
