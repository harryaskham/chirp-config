"""Loose Change. A chorus for the bits that come loose inside an upright.

Three for four. Let the little skipping note land on different materials on the
way down. No cymbals: play the shuffle on the action and the lid.
"""

import json
import sys
from collections import defaultdict
from pathlib import Path

Q = 96
POINTS = [
    (0, 102, False),
    (32, 102, False),
    (64, 128, True),
    (128, 128, False),
    (160, 96, True),
    (192, 96, False),
    (240, 136, True),
    (320, 136, False),
    (352, 108, True),
]
BPM = [{"at": t, "bpm": p, "ramp": r} for t, p, r in POINTS]

TURN = Q * 16
NAMES = ("C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B")


def pitch(n):
    if isinstance(n, tuple):
        return ",".join(map(pitch, n))
    return NAMES[n % 12] + str(n // 12 - 1)


# Start Towpath's ribbon on its second note. Shorten its tail into a skip
# back to the thumb. The last C steps down to a low Bb on the alternate pass.
# Every four bars the same five keys come to rest over a different pair.
# Root, lower arch, upper dyad, note which escapes.
CLOUD = {
    "e": (39, (46, 53), (55, 62), 67),
    "c": (36, (43, 50), (55, 63), 70),
    "a": (44, (48, 55), (58, 63), 72),
    "f": (41, (48, 55), (56, 63), 68),
    "b": (34, (46, 53), (56, 62), 65),
    "g": (43, (50, 57), (58, 65), 70),
    "d": (38, (45, 50), (53, 60), 69),
}
# A six-part singing answer, only after the quiet middle. Trace the
# opening contour backwards: the thumb climbs the notes the hand gave up.
ANSWER = {
    "ea": (60, 62, 65, 67, 63),
    "cg": (62, 65, 67, 70, 65),
    "df": (65, 67, 68, 72, 67),
    "ca": (68, 70, 72, 75, 72),
    "fe": (67, 65, 63, 67, 62),
    "ab": (65, 62, 58, 60, 62),
}


# Three for four. A turn of the crank takes four bars. Letters are
# two-bar chords, one to each pocket; carry the small G from one to the
# other. The notes at the rim of the washer are always keys of the piano.
POCKETS = (
    "ec",
    "ea",  # hear the old quarters as dotted eighths
    "ec",
    "ab",  # dislodge the washer
    "ca",
    "fe",
    "gb",
    "ec",  # four-bar shuffle, then a rising third
    "ea",
    "cg",  # let it roll to a stop
    "af",
    "gb",  # the bow and the palm
    "ec",
    "ca",
    "df",  # the five notes come up from the thumb
    "ea",
    "cg",
    "df",
    "ca",
    "fe",  # toss to the opposite hand at 136
    "ab",
    "ec",  # the rim runs once around the felt
    "ea",
    "eg",  # count out G into the windows opposite
)
WEIGHT = (
    0.62,
    0.72,
    0.79,
    0.85,
    0.90,
    0.85,
    0.94,
    0.88,
    0.81,
    0.75,
    0.68,
    0.71,
    0.77,
    0.83,
    0.88,
    0.90,
    0.99,
    0.93,
    0.88,
    0.97,
    0.86,
    0.78,
    0.71,
    0.63,
)
LATE = True


# The soft pocket. The wrist can arrive just before or just after the thumb.
INSIDE = True


def pocket(parts):
    # A single felt edge, then the palm, then the wood halfway to the G.
    # Keep Rail and Float under the felt, let the hand stay on the key.
    def touch(lane, t, new):
        (j,) = [i for i, r in enumerate(parts[lane]) if r[0] == t]
        if new is None:
            parts[lane].pop(j)
        else:
            u, d, v = new
            parts[lane][j] = (u, parts[lane][j][1], d, v)

    touch("wool", 0, (0, 140, 0.313))
    touch("left", 3, (11, 82, 0.278))
    touch("knot", 4, (37, 22, 0.190))
    touch("chip", 2, None)
    touch("brass", 72, (72, 39, 0.281))
    touch("chip", 74, (74, 20, 0.165))
    # Slip five old skips into the lining at half speed. At each run
    # the low hand sings the upper shape, even when the third rises.
    # Leave the late washer where it was. Only let the first key strike
    # the metal: the second time it has to sound from the far side.
    for i in (4, 5, 6, 7, 15, 16, 17, 18, 19):
        b = i * TURN

        def voice(lane, *, b=b):
            return sorted(r for r in parts[lane] if b <= r[0] < b + 8 * Q)

        call = voice("wool")
        assert len(call) == len(voice("left")) == 5 and len(voice("brass")) == 2
        for lane in ("left", "brass"):
            parts[lane] = [r for r in parts[lane] if not b <= r[0] < b + 8 * Q]
        # Let the key in the lid speak on the first low contact only
        # in the opening. Here keep the felt clean at the top of the turn.
        touch("knot", b + 3, None)
        for j, (_, n, _, _) in enumerate(call):
            low = n[:-1] + str(int(n[-1]) - 1)
            length = ((108, 76, 98, 61, 126) if i % 2 else (77, 109, 69, 94, 110))[j]
            weight = (
                (0.61, 0.78, 0.52, 0.64, 0.69)
                if i % 2
                else (0.72, 0.59, 0.68, 0.51, 0.8)
            )[j]
            parts["left"].append(
                (b + 36 + 144 * j, low, length, round(WEIGHT[i] * weight, 3))
            )
        parts["brass"].append(
            (
                b + 180 + (-24 if INSIDE else 24),
                call[1][1],
                27,
                round(0.296 * WEIGHT[i], 3),
            )
        )


# The open hand. Do the keys come back under the last two fingers,
# or do we make space for all five before the ticking starts again?
FULL = True


def open_hand(parts):
    # Separate the D from the felt C; no metal or knot on that low D.
    parts["knot"] = [r for r in parts["knot"] if r[0] != 292]
    parts["chip"] = [r for r in parts["chip"] if r[0] != 290]
    (i,) = [i for i, r in enumerate(parts["left"]) if r[0] == 288]
    assert parts["left"][i][1] == "D3"
    parts["left"][i] = (311, "D3", 63, 0.333)
    # Carry the high E flat of the little echo back over the rising
    # third. Do not stop the feet, the five skips or the falling washer.
    for beat in (96, 288):
        b = beat * Q
        parts["float"].append((b - 43, "D#5", 406, 0.744 if beat == 96 else 0.792))
        for k in ("chip", "snap", "node", "knot"):
            parts[k] = [
                r for r in parts[k] if not 0 <= r[0] - b < (640 if FULL else 384)
            ]
        # The single high answer must get past the pedal without
        # colliding with the very first tick. Put it on the far side.
        (i,) = [i for i, r in enumerate(parts["sky"]) if r[0] == b + 388]
        parts["sky"][i] = (b + 416, "D#5", 104, 0.307)


def arrange():
    parts = defaultdict(list)
    for turn, (pair, power) in enumerate(zip(POCKETS, WEIGHT, strict=True)):
        start = turn * TURN
        high = turn in (6, 7, 14, 16, 17, 18, 19)
        flight = 15 <= turn < 20
        run = 4 <= turn < 8 or flight
        close = turn in (10, 11)
        quiet = turn in (0, 22, 23) or close
        last = turn == 23
        forward = turn in (3, 5, 7, 9, 11, 13, 14, 17, 19, 21)

        def at(k, t, n, d, v, *, start=start, power=power):
            assert 0 <= t < TURN and 0 < v * power <= 1 and d > 0
            parts[k].append((start + t, pitch(n), d, round(v * power, 3)))

        # The low hand calls across the instrument to the high felt.
        # On the first revolution let sixteen old quarters run against
        # twelve new ones. Every fourth washer comes down on the palm.
        if not turn:
            at("rail", 1, (51, 63), 684, 0.34)
            at("float", 2, 63, 353, 0.51)
            for j, n in enumerate(
                (63, 67, 65, 62, 60, 63, 62, 58, 63, 67, 65, 62, 60, 62, 63, 67)
            ):
                t = j * 72
                if j in (0, 2, 4, 6, 8, 11, 13, 15):
                    at(
                        "wool",
                        t,
                        n,
                        122 if j in (0, 4, 8) else 67,
                        0.56 if j == 0 else 0.72,
                    )
                else:
                    at("brass", t, n, 32, 0.52 if j in (1, 9) else 0.39)
                at("chip", t + 2, n, 20, 0.35 if j % 4 else 0.49)
            for j, n in enumerate((51, 46, 55, 50, 48, 55, 51, 46, 48, 55, 50, 51)):
                at(
                    "left",
                    j * 96 + (3 if not j else 0),
                    n,
                    66 if j % 3 else 87,
                    0.45 if not j else 0.61 if j % 3 else 0.76,
                )
            for j, n in enumerate((51, 50, 48, 51)):
                at("knot", 288 * j + 4, n, 31, 0.36)
            at("wool", 1152, 65, 92, 0.61)
            at("wool", 1297, 62, 78, 0.62)
            at("wool", 1384, 60, 136, 0.78)
            at("left", 1155, 48, 147, 0.72)
            at("left", 1347, 55, 139, 0.70)
            at("fall", 1201, 65, 52, 0.51)
            continue

        # Heads and tails. Fall answers the piano on a different side
        # of the key; its height and contact are identical in both takes.
        # A single high pendulum sticks at D between forward and reverse.
        call = (63, 67, 65, 62, 58 if turn in (1, 4, 7, 11, 17, 22) else 60)
        if forward:
            call = (63, 67, 65, 62, 60)
        if turn in (6, 14, 18):
            call = (67, 70, 68, 65, 63)
        if close:
            call = (63, 67, 65, 62, 60) if turn == 10 else (60, 62, 65, 67, 63)
        answer = (
            ANSWER.get(pair, (60, 62, 65, 67, 63))
            if 12 <= turn <= 20
            else (63, 62, 60, 58, 55)
        )
        if turn in (4, 5, 6, 7):
            answer = (
                (60, 63, 62, 58, 55),
                (62, 65, 63, 60, 58),
                (65, 67, 70, 67, 62),
                (67, 65, 63, 62, 60),
            )[turn - 4]
        if last:
            answer = (63, 62, 60, 58, 55)
        for side, key in enumerate(pair):
            off = side * 8 * Q
            root, (x, y), (l, m), escape = CLOUD[key]
            if not side:
                ticks = (
                    (0, 176, 243, 433, 513)
                    if not (flight or close)
                    else (0, 146, 244, 389, 508)
                    if flight
                    else (0, 196, 343, 487, 597)
                )
                melody = call
            else:
                ticks = (
                    (49, 172, 295, 441, 580) if not last else (0, 168, 312, 456, 672)
                )
                if flight:
                    ticks = (25, 149, 269, 387, 532)
                if close:
                    ticks = (49, 212, 362, 530, 648)
                melody = answer
            for j, (t, n) in enumerate(zip(ticks, melody, strict=True)):
                p = off + t
                long = j == 4 and not last
                length = (
                    (132, 51, 122, 77, 186)[j]
                    if not side
                    else (105, 88, 72, 91, 157)[j]
                )
                # Two spaces from the old tune. Hold the little G into
                # the palm, then the bow, then the palm again. Go from
                # these three taps to the one clear G outside the window.
                if side and j == 4 and turn in (2, 9, 21):
                    assert n == 55
                    length = {2: 57, 9: 74, 21: 91}[turn]
                    at("hair" if turn == 9 else "left", p + length, n, 69, 0.72)
                if last and side and j == 4:
                    length = 84
                v = (0.73, 0.61, 0.67, 0.55, 0.75)[j]
                # In the lining let the bow take the middle G; at the
                # top of the flight let three small notes fall to Left.
                if close and j == 1 and not side:
                    at("hair", p, n - 12, 196, 0.86)
                elif flight and side and j in (0, 2, 3):
                    at("left", p, n - 12, 80, 0.78)
                    at("node", p + 4, n, 78, 0.52)
                else:
                    at("wool", p, n, length, v + 0.04 * (long or j == 1))
                if j in (1, 3) and not close and not (last and side):
                    at("brass", p + 1, n, 35, 0.37 if j == 1 else 0.33)
                if j in ((1, 3) if run or high else (1,)) and not (last and side):
                    at(
                        "fall",
                        p + (69 if LATE else 39),
                        n,
                        45 if not high else 53,
                        0.47 if side else 0.52,
                    )
                if j in (0, 2, 4) and (run or not side) and not close:
                    at("knot", p + 3, n - 12, 27, 0.41 if j == 2 else 0.54)
            if last and side:
                at("floor", off + 2, 43, 482, 0.73)
                at("left", off + 6, 50, 152, 0.67)
                at("rail", off + 4, (50, 55), 509, 0.76)
                at("left", off + 350, 55, 81, 0.57)
                at("left", off + 489, 50, 111, 0.63)
                continue
            if not close or not side:
                at("floor", off + 2, root, 271 if run else 364, 0.72 if run else 0.77)
                if run or forward:
                    at(
                        "floor",
                        off + 432 if forward else off + 385,
                        x if x < 48 else root,
                        133,
                        0.49,
                    )
            if not (flight and side):
                bass = (
                    ((1, root + 12), (150, x), (339, y), (534, x))
                    if side
                    else ((3, x), (150, y), (315, l), (506, y))
                )
                if close:
                    bass = ((4, x), (343, y), (578, 55))
                for j, (t, n) in enumerate(bass):
                    at(
                        "left",
                        off + t,
                        n,
                        122 if j != 2 else 139,
                        0.62 if j % 2 else 0.71,
                    )
                if run or 12 <= turn < 15:
                    at(
                        "left",
                        off + (676 if forward else 650),
                        55 if not side else y,
                        73,
                        0.56,
                    )
            if flight and side:
                at("left", off + 663, 55, 72, 0.66)
            if not side:
                at("rail", off + 13, (l, m), 594 if not high else 419, 0.63)
            elif not quiet:
                at("shade", off + 9, (x, y), 353 if high else 490, 0.65)
            if side:
                at("wire", off + 187, 62, 226 if run else 264, 0.66)
                if turn in (1, 4, 7, 10, 14, 18, 22):
                    at("hair", off + 458, 55, 268, 0.78)
                elif not close:
                    at("float", off + 503, escape - 12, 201, 0.62)
            elif high or turn in (3, 8, 12, 20):
                at("hair", off + 23, l, 309, 0.65)
                at("sky", off + 388, 74 if turn % 3 else 75, 77, 0.42)
                at("float", off + 489, m, 231, 0.55)
            if not (flight and side) and not quiet:
                at("node", off + 301, 62 if side else 67, 68, 0.46)
                if run:
                    at("node", off + 455, 74, 57, 0.34)
            if close or last:
                continue
            # Work the wooden action, not a kit. Pass the light beats
            # from an empty key to the click on the lid; lift the pedal
            # before the last skip so the right hand can turn over.
            for bar in range(2):
                base = off + bar * 384
                k = (turn + 3 * side + bar) % 6
                loose = 2 <= turn <= 8 or 12 <= turn <= 20
                at("pad", base, 36, 82, 0.72 if bar == 0 else 0.57)
                if run or loose and k in (0, 2, 5):
                    at(
                        "pad",
                        base + (238, 171, 267, 244, 146, 217)[k],
                        38 if k == 2 else 36,
                        61,
                        0.46 if k % 2 else 0.56,
                    )
                for j in (4, 12) if run else (8,):
                    at(
                        "snap",
                        base + 24 * j + 3 + bar,
                        55 if bar else 60,
                        33,
                        (0.75, 0.61, 0.68, 0.58, 0.73, 0.63)[k],
                    )
                if run and k in (1, 3, 4):
                    at("snap", base + (78, 175, 219, 169, 53, 253)[k], 55, 20, 0.29)
                skips = (
                    (
                        (2, 6, 10, 15),
                        (0, 5, 7, 10),
                        (2, 7, 11, 14),
                        (0, 2, 6, 9, 14),
                        (2, 6, 11),
                        (2, 5, 8, 10, 13),
                    )[k]
                    if run
                    else ((2, 7, 10) if loose else (2, 10))
                )
                for index, i in enumerate(skips):
                    t = base + i * 24 + (0, 5, 1, 6)[i % 4]
                    at(
                        "chip",
                        t,
                        (67, 65, 62, 60, 63)[(index + turn + bar) % 5],
                        19,
                        (0.48, 0.33, 0.55, 0.4, 0.28)[(index + k) % 5],
                    )
    pocket(parts)
    open_hand(parts)
    return parts, len(POCKETS) * TURN


def score(notes, end):
    events = sorted(notes)
    parts = []
    pos = 0
    for (t, n, d, v), (nxt, *_) in zip(events, events[1:] + [(end,)], strict=True):
        assert pos <= t < nxt, (t, n, nxt)
        if pos < t:
            parts.append(f"R/{(t - pos) / Q:.9f}b")
        d = min(d, nxt - t)
        parts.append(f"{n}/{d / Q:.9f}b@{v:.3f}")
        pos = t + d
    if pos < end:
        parts.append(f"R/{(end - pos) / Q:.9f}b")
    return " ".join(parts)


def prep(kind, why, contact, loose, damp, mech, life, amp):
    return {
        "about": why,
        "synth": {
            "layers": [
                {
                    "type": "prepared",
                    "prepared": {
                        "kind": kind,
                        "prep": contact,
                        "rattle": loose,
                        "damp": damp,
                        "mech": mech,
                        "body": 0.79,
                        "decay": life,
                    },
                }
            ],
            "amp": amp,
        },
    }


def build():
    parts, end = arrange()
    tracks = []

    def lane(name, patch, gain, pan, *fx):
        tracks.append(
            {
                "name": name,
                "patch": patch,
                "gain": f"{gain}dB",
                "pan": pan,
                "seed": 18810 + len(tracks),
                "score": score(parts.pop(name), end),
                "fx": list(fx),
            }
        )

    wool = prep(
        "felt",
        "Wool threaded through the unisons under the right hand.",
        0.67,
        0.13,
        0.24,
        0.54,
        2.1,
        "4ms 0 1 542ms",
    )
    brass = prep(
        "bolt",
        "A brass washer caught between strings on the way up.",
        0.63,
        0.44,
        0.29,
        0.40,
        1.34,
        "3ms 202ms .28 115ms",
    )
    quiet = prep(
        "muted",
        "Palm on the low strings. Short, slow bounce.",
        0.53,
        0.27,
        0.45,
        0.44,
        1.49,
        "6ms 0 1 381ms",
    )
    rail = prep(
        "ebow",
        "Smooth bowing from a magnet just above the speaking length.",
        0.71,
        0.04,
        0.14,
        0.07,
        3.6,
        "380ms 0 1 772ms",
    )
    shade = {
        "about": "Scuffed analogue envelope, low resonance and a little spread.",
        "synth": {
            "layers": [
                {
                    "type": "analog",
                    "analog": {
                        "kind": "obxa",
                        "drift": 0.33,
                        "drive": 0.27,
                        "spread": 0.71,
                        "cutoff": 0.48,
                        "sub": 0.16,
                        "res": 0.21,
                        "mod_amt": 0.2,
                    },
                }
            ],
            "amp": "187ms 920ms .47 570ms",
        },
    }
    snap = {
        "about": "The lift of the action against the cheek of the piano.",
        "synth": {
            "layers": [
                "noise color=pink",
                "tri ratio=1.42 level=-9dB",
                "sine ratio=2.39 level=-13dB",
            ],
            "amp": "3ms 104ms 0 34ms",
        },
    }
    chip = {
        "about": "The upper edge of a tiny struck disc, without its fundamental.",
        "synth": {
            "layers": [
                "noise level=-9dB",
                "sine ratio=5.35 level=-17dB",
                "sine ratio=8.47 level=-21dB",
                "tri ratio=10.03 level=-25dB",
            ],
            "amp": "2ms 47ms 0 14ms",
        },
    }
    booth = "reflect kind=booth size=.41 damp=.45 distance=.32 width=.75 mix=.31"
    hall = "reverb kind=hall decay=2.8s mix=.31 predelay=20ms"
    lane(
        "wool",
        wool,
        6,
        0.04,
        "hp cutoff=124",
        "tape drive=.14 warmth=.58",
        booth,
        "reverb kind=room decay=1.51s mix=.13",
    )
    lane("brass", brass, -3.5, 0.18, "hp cutoff=397", "lp cutoff=5700", booth)
    lane("knot", "one-stop-short-key", -6, 0.06, "hp cutoff=600", booth)
    lane(
        "fall",
        brass,
        8,
        -0.32,
        "hp cutoff=376",
        "filter kind=peak cutoff=2900 q=.9 gain=-2.5dB",
        "granular kind=octave size=.41 spread=.77 feedback=.28 density=.67 pitch=0 freeze=0 mix=.87",
        hall,
    )
    lane(
        "sky",
        wool,
        1,
        0.32,
        "hp cutoff=317",
        "lp cutoff=4100",
        "crush bits=11 rate=19000 mix=.4",
        "delay time=3/16 feedback=.27 tone=4100 mix=.42 ping_pong=true",
        hall,
    )
    lane("left", quiet, 2, -0.14, "hp cutoff=86", booth)
    lane(
        "rail",
        rail,
        -21,
        0.06,
        "hp cutoff=180",
        "filter kind=peak cutoff=1550 q=.7 gain=-3.6dB",
        "lp cutoff=4600",
        "chorus rate=.21 depth=.32 mix=.29",
        hall,
    )
    lane("shade", shade, -17, -0.08, "hp cutoff=143", "lp cutoff=1280", hall)
    lane("floor", "towpath-foot", -15, 0, "hp cutoff=37")
    lane("pad", "inside-lane-step", -6, 0, "hp cutoff=42")
    lane("snap", snap, -15, -0.11, "hp cutoff=239", "lp cutoff=7200", booth)
    lane("chip", chip, -10, 0.2, "hp cutoff=1800", "lp cutoff=9600", booth)
    lane(
        "wire",
        rail,
        -19,
        0.035,
        "hp cutoff=161",
        "lp cutoff=3150",
        "tape warmth=.54 drive=.22",
        hall,
    )
    node = {
        "about": "A finger brushes the octave node. A pale harmonic and a short burst of edge.",
        "synth": {
            "layers": [
                {"name": "ring", "ratio": 3.01, "audible": False},
                {"pm": [{"from": "ring", "depth": 0.28}]},
                "sine ratio=2.002 level=-8dB",
                "sine ratio=3.011 level=-13dB",
                "noise color=pink level=-28dB",
            ],
            "amp": "20ms 237ms .22 290ms",
        },
    }
    lane(
        "node",
        node,
        -17,
        0.22,
        "hp cutoff=227",
        "crush bits=10 rate=17000 mix=.36",
        "delay time=3/16 feedback=.27 mix=.31 ping_pong=true tone=2050",
        hall,
    )
    lane(
        "hair",
        "last-light-on-the-estate-amber",
        -13,
        -0.045,
        "hp cutoff=134",
        "lp cutoff=2830",
        "tape drive=.14 warmth=.52",
        hall,
    )
    lane(
        "float",
        "under-the-flyover-hang",
        -14.5,
        -0.19,
        "tremolo rate=1.6hz depth=.26",
        "tape drive=.12 warmth=.5",
        "crush bits=12 rate=17000 mix=.18",
        hall,
    )
    assert not parts
    b = end / Q
    return {
        "meta": {
            "artist": "chirpers",
            "album": "Swifts at the Lights",
            "year": 2026,
            "title": "Loose Change",
            "track": 8,
        },
        "about": "A strip of felt, a magnet and a single brass washer inside an upright. The same five notes shake loose every four bars.",
        "tempo": BPM,
        "tail": "0s",
        "ceiling": "-1.4dB",
        "event_stable": True,
        "tracks": tracks,
        "master": {
            "auto": {
                "lift": {"points": [["0b", 1], ["6b", 1], ["16b", 0]]},
                "land": {
                    "points": [
                        ["0b", 0],
                        [f"{b - 1.6}b", 0],
                        [f"{b - 0.66}b", 0.08],
                        [f"{b - 0.22}b", 0.28],
                        [f"{b - 0.012}b", 1],
                    ]
                },
            },
            "fx": [
                "hp cutoff=32",
                "glue threshold=-17dB ratio=1.6 attack=20ms release=180ms mix=.61",
                {
                    "type": "gain",
                    "gain": {
                        "value": "8.6dB",
                        "mod": [{"src": "auto.lift", "amount": 3.2}],
                    },
                },
                "limiter ceiling=-1.8dB release=135ms",
                "gain gain=2.8dB",
                {
                    "type": "gain",
                    "gain": {
                        "value": "0dB",
                        "mod": [{"src": "auto.land", "amount": -100}],
                    },
                },
            ],
        },
    }


if __name__ == "__main__":
    path = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).resolve().parents[3] / "songs/chirpers18-t8.yaml"
    )
    path.write_text(json.dumps(build(), indent=2) + "\n")
