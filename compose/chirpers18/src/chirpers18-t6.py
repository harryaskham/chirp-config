"""Double Yellow. Write a bass line in the space left by its own echoes.

Two bars for the tune; eight for its shadow to complete a thought. Stay
on the same foot even when the echoes run ahead of the notes they copy.
"""

import json
import sys
from collections import defaultdict
from pathlib import Path

Q = 96
LATE = False
BPM = [
    {"at": 0, "bpm": 104, "ramp": False},
    {"at": 64, "bpm": 104, "ramp": False},
    {"at": 96, "bpm": 112, "ramp": True},
    {"at": 144, "bpm": 112, "ramp": False},
    {"at": 176, "bpm": 120, "ramp": True},
    {"at": 240, "bpm": 120, "ramp": False},
    {"at": 288, "bpm": 152, "ramp": True},
    {"at": 352, "bpm": 152, "ramp": False},
    {"at": 368, "bpm": 160, "ramp": True},
    {"at": 400, "bpm": 160, "ramp": False},
    {"at": 416, "bpm": 152, "ramp": True},
]
CELL = 8 * Q
NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]


def pitch(n):
    if isinstance(n, str):
        return n
    if isinstance(n, tuple):
        return ",".join(map(pitch, n))
    return NAMES[n % 12] + str(n // 12 - 1)


SKY = {
    "b": ((56, 60, 65), (53, 61), 65),
    "e": ((55, 61, 65), (51, 58), 67),
    "d": ((56, 60, 65), (49, 56), 68),
    "g": ((58, 61, 65), (54, 61), 70),
    "f": ((56, 60, 63), (53, 60), 63),
    "a": ((55, 58, 63), (51, 60), 60),
    "s": ((58, 63, 65), (53, 58), 65),
}
# Six parallel bands across the return. The upper voice hangs on C while
# the chords below travel Db - C - B - Bb. B nudges the C up to Eb and F.
# Spell the B as Cb, against Ab and Eb from the minor side of the key.
BEND = {
    40: ((53, 56, 60), (49, 56), 72),
    41: ((51, 55, 60), (48, 55), 72),
    42: ((51, 56, 59), (47, 54), 71),
    43: ((53, 56, 61), (46, 53), 72),
    44: ((55, 58, 63), (51, 58), 75),
    45: ((56, 61, 65), (49, 56), 77),
}


# The left margin. The little brush follows the C across the page.
FOLLOW_C = True


def margin(parts):
    # Let the first low note continue the dying B flat, not accent the cut.
    # Leave the contacts alone. Bring the weight in through the fingers.
    ink = {
        "line": {0: 0.478, 96: 0.452, 192: 0.526},
        "quill": {32: 0.376, 64: 0.414, 128: 0.406},
        "near": {48: 0.307},
    }
    for lane, touches in ink.items():
        assert set(touches) <= {t for t, *_ in parts[lane]}
        parts[lane] = [(t, n, d, touches.get(t, v)) for t, n, d, v in parts[lane]]

    # In every second pair, give the end of the line to the opposite hand.
    # Ab Db C F | Bb: read the five notes back into the next downbeat.
    # At the turn into half time (176), meet the backwards tune on Ab.
    # Leave the last pair to run straight out of the quick passage.
    for i, b in enumerate((120, 136, 152, 168, 264, 280, 296, 312, 328, 344, 360, 376)):
        if b == 296:  # Leave one fast tumbling reply intact before the last bend.
            continue
        start = b * Q
        a, d, c, f = (
            (535, 599, 650, 713),
            (547, 601, 662, 723),
            (528, 592, 654, 718),
            (541, 605, 649, 710),
        )[i % 4]
        for lane in (
            "quill",
            "far",
            "near",
            "line",
            "brush",
            "lip",
            "paper",
            "air",
            "sand",
        ):
            edge = 528 if lane in ("quill", "near") else 550 if lane == "brush" else 591
            parts[lane] = [r for r in parts[lane] if not edge <= r[0] - start < CELL]

        def mark(k, t, n, length, v, *, start=start):
            parts[k].append((start + t, pitch(n), length, v))

        mark("quill", a, 56, d - a - 7, (0.549, 0.47, 0.584, 0.51)[i % 4])
        mark("line", d, 49, c - d - 9, (0.52, 0.581, 0.507, 0.62)[i % 4])
        mark("near", c, 60, f - c - 6, (0.61, 0.557, 0.658, 0.593)[i % 4])
        mark("line", f, 41, 756 - f, (0.43, 0.536, 0.451, 0.502)[i % 4])
        # Keep the foot. Move the wrist off the stack of rim, snare and
        # paper. Answer with a single soft stroke, never another hat.
        mark(
            "brush",
            c + (26 if FOLLOW_C else -26),
            "s",
            21,
            (0.42, 0.514, 0.374, 0.453)[i % 4],
        )

    # Take the top of the kit out together for one bar. The two foot
    # strokes still push the little plucks, even with the hands raised.
    for k in ("air", "brush", "lip", "paper"):
        parts[k] = [row for row in parts[k] if not 336 * Q <= row[0] < 340 * Q]


# The half prints. Climb in six little steps; let the feet carry the
# space where the high string used to finish its phrase. The last two
# notes going home trade a clipped touch for a longer impression.


def windows(parts):
    for base, pitches, rise, fall in (
        (
            320,
            (58, 60, 61, 65, 68, 72),
            (69, 134, 209, 315, 408, 547),
            (29, 115, 182, 257, 355, 449),
        ),
        (
            352,
            (58, 60, 61, 65, 70, 75),
            (65, 158, 240, 313, 402, 514),
            (24, 113, 183, 255, 353, 442),
        ),
    ):
        t = base * Q
        # Keep the backwards Ab Db C F at the far edge of each pair.
        # The long bent line still sounds across the two inner bars.
        for k in ("quill", "near", "far", "span", "crease", "sand"):
            parts[k] = [r for r in parts[k] if not t <= r[0] < t + CELL + 520]
        for hand in (t, t + CELL):
            # One wrist, not three stacked attacks. Let the ride and
            # foot go on through the breath. A low ghost before the lip.
            for k in ("paper", "lip"):
                parts[k] = [r for r in parts[k] if not 0 <= r[0] - hand < 510]
            parts["brush"] = [
                (u, n, d, round(v * 0.67, 3)) if 0 <= u - hand < 110 else (u, n, d, v)
                for u, n, d, v in parts["brush"]
            ]
        for u, n, length, v in zip(
            rise,
            pitches,
            (49, 34, 63, 50, 69, 92),
            (0.66, 0.53, 0.623, 0.68, 0.55, 0.605),
            strict=True,
        ):
            parts["quill"].append((t + u, pitch(n), length, v))
        tails = (78, 33)
        for u, n, length, v in zip(
            fall,
            reversed(pitches),
            (65, 41, 48, 61, *tails),
            (0.535, 0.594, 0.651, 0.533, 0.607, 0.67),
            strict=True,
        ):
            parts["quill"].append((t + CELL + u, pitch(n), length, v))


def carry(parts):
    # Two long bows, not twelve dots. Keep the air at the very top and
    # the quick release into the next line. Change no pickups or feet.
    q = sorted(parts["quill"])
    for b in (320, 328, 352, 360):
        count = 5 if b in (320, 352) else 4
        indices = [i for i, r in enumerate(q) if 0 <= r[0] - b * Q < 520]
        for i, gap in zip(indices[:count], (6, 4, 11, 5, 6)[:count], strict=True):
            t, n, d, v = q[i]
            q[i] = (t, n, max(d, q[i + 1][0] - t - gap), v)
    parts["quill"] = q

    # Give the cymbal hand time to move. Withdraw across the bar
    # before the answer; come down on the closed edge of the hat
    # instead of crashing over the returning pluck.
    lift = {
        304: (385, 576, 626),
        312: (2, 172, 433, 508, 578),
        320: (50, 219, 435, 576),
        328: (2, 193, 337, 433, 508),
        344: (2, 173, 433, 507, 557),
        352: (49, 241, 385, 529, 576),
        360: (2, 49, 173, 384, 530, 578),
    }
    leave = {b * Q + t for b, ticks in lift.items() for t in ticks}
    assert leave <= {r[0] for r in parts["air"]}
    parts["air"] = [r for r in parts["air"] if r[0] not in leave]
    # Keep the backbeat but let the stick fall away on the returns.
    soft = {
        312 * Q + 97: 0.435,
        320 * Q + 292: 0.404,
        328 * Q + 480: 0.379,
        344 * Q + 97: 0.411,
        352 * Q + 674: 0.386,
        360 * Q + 480: 0.346,
    }
    assert soft.keys() <= {r[0] for r in parts["brush"]}
    parts["brush"] = [(t, n, d, soft.get(t, v)) for t, n, d, v in parts["brush"]]


def arrange():
    parts = defaultdict(list)
    # Four directions in the ink, each taking a little longer to come
    # back to the B flat. Don't harmonise the very first pull.
    keys = "bbesbbedbdeggdfegbedbaagfedsbabedgbfesdgabgdedbagebsaa"
    assert len(keys) == 54
    for turn, key in enumerate(keys):
        b = turn * 8
        j = turn % 4
        strings, pair, top = BEND.get(turn, SKY[key])
        first = b < 8
        answer = 96 <= b < 144
        duet = 144 <= b < 176
        reverse = 176 <= b < 208
        dry = 208 <= b < 240
        rising = 240 <= b < 288
        fast = 288 <= b < 400
        rush = 368 <= b < 400
        ease = b >= 400
        rails = b >= 416
        last = b == 424
        light = (0.87, 0.93, 0.97, 0.90)[j] if not fast else (0.94, 1, 0.93, 0.98)[j]
        if dry:
            light = 0.84

        def put(k, t, n, d, v, *, base=b, weight=light):
            assert 0 <= t < CELL and 0 < v <= 1 and d > 0, (k, t, n, d, v)
            parts[k].append((base * Q + t, pitch(n), d, round(v * weight, 3)))

        # The five bass notes mark the line of travel. Start by keeping
        # the last eight pulls of the boat. From the next turn they make
        # a syncopated hook. In the air above it, cast a different shadow.
        bass = (46, 53, 48, 49, 44)
        at = (0, 126, 240, 318, 462)
        length = (87, 57, 66, 103, 136)
        if first:
            at = (0, 96, 192, 288, 384)
            length = (78, 49, 55, 64, 84)
        elif answer:
            bass = ((46, 53, 60, 61, 56), (46, 53, 51, 49, 48), (46, 53, 48, 49, 56))[
                turn % 3
            ]
        elif reverse:
            bass = (44, 49, 48, 53, 46)
            at = (0, 147, 219, 336, 483)
        elif dry:
            at = (0, 168, 288, 387, 576)
            length = (162, 86, 95, 172, 126)
        elif fast:
            if 320 <= b < 352:
                bass = (46, 53, 48, 49, (44, 43, 42, 41)[j])
            if rush:
                bass = (46, 53, 48, 49, (56, 55, 53, 51)[j])
            at = ((0, 122, 240, 313, 456), (0, 98, 219, 338, 435))[turn % 2]
            length = (92, 65, 58, 88, 101)
        elif last:
            at = (0, 120, 243, 336, 480)
            length = (106, 85, 91, 92, 233)
        elif j == 3:
            at = (0, 98, 218, 315, 433)
        handoff = b in (152, 168, 264, 280, 304, 312, 352, 360, 376, 392)
        for i, (t, n, d) in enumerate(zip(at, bass, length)):
            v = (0.88, 0.67, 0.74, 0.82, 0.80)[i]
            if first:
                v *= 0.87
            if handoff and i in (2, 3):
                put("quill", t, n + 12, d + 9, v)
                put("rubber", t + 9, n, d - 7, v * 0.68)
            else:
                put("line", t, n, d, v)
                if (
                    i == 4
                    and (not fast or j % 2 == 0)
                    and not last
                    or (i == 0 and (answer or rising or fast) and j == 0)
                ):
                    put("rubber", t + 17, n, max(40, d - 20), 0.51)
        if first:
            for i, n in enumerate((41, 48, 49)):
                put("line", (5 + i) * 96, n, (62, 51, 43)[i], (0.60, 0.68, 0.61)[i])
        elif not (dry or last):
            if fast or (112 <= b < 176) or rising:
                put("line", 601, (46, 41, 44, 43)[j], 47, 0.64)
                put("line", 673, (53, 48, 51, 49)[j], 53, 0.55)
                if turn % 2:
                    put("line", 724, 41, 31, 0.45)
            elif not rails:
                put("line", 654, (41, 48, 53, 43)[j], 72, 0.53)
        # Carry the 6/8 string as thirds against straight halves. On
        # the last beat of the second bar they leave together. Give the
        # first bend of the line to the hands, not a mechanical delay.
        if first:
            for i, n in enumerate((58, 65, 60, 61, 56, 53, 60, 61)):
                put("quill", i * 96 + 32, n, 26, 0.58 if i % 2 == 0 else 0.45)
                put(
                    "near",
                    i * 96 + 48,
                    n + 7 if i in (1, 4) else n,
                    32,
                    0.43 if i % 2 == 0 else 0.49,
                )
                put("quill", i * 96 + 64, n + 7 if i % 2 else n - 5, 25, 0.45)
            put("far", 336, 65, 61, 0.52)
            put("tape", 411, pair, 246, 0.42)
            continue
        # A two-bar phrase is printed twice, once on each side. On a
        # late impression the little nylon chord and the fleck of comb
        # arrive one or two sixteenths later. The bass is invariant.
        if not last and not dry:
            if not handoff:
                guitar = (
                    (72, 193, 362, 551, 699) if not LATE else (97, 221, 388, 585, 721)
                )
                for i, t in enumerate(guitar):
                    if (i == 2 and (j == 3 or reverse)) or (
                        i == 4 and (rails or j == 2)
                    ):
                        continue
                    n = (
                        (58, 65, 60, 61, 56)[i]
                        if not reverse
                        else (56, 61, 60, 65, 58)[i]
                    )
                    if i == 3 and (turn % 3 == 0 or fast):
                        n = (n, top)
                    if isinstance(n, tuple) and n[0] == n[1]:
                        n = n[0]
                    put(
                        "quill",
                        t,
                        n,
                        (49, 62, 75, 85, 40)[i],
                        (0.57, 0.46, 0.53, 0.61, 0.46)[i],
                    )
            else:
                put("quill", 66, 58, 75, 0.52)
                put("quill", 535, 56, 126, 0.60)
            if not rails:
                sl = (149, 414, 627) if not LATE else (197, 438, 651)
                for i, t in enumerate(sl):
                    if i == 1 and not fast and j == 1:
                        continue
                    put(
                        "far"
                        if i == 2 or turn % 2 or duet or b in (280, 288, 296, 416)
                        else "near",
                        t,
                        (65, 61, 60)[i],
                        (65, 75, 81)[i],
                        (0.51, 0.56, 0.42)[i],
                    )
        elif dry:
            for i, t in enumerate((119, 265, 355, 528)):
                put("quill", t, (65, 60, 61, 56)[i], (92, 81, 125, 167)[i], 0.62)
                put("crease", t + 11, (53, 60, 61, 56)[i], 73, 0.41)
        if last:
            put("beam", 449, 68, 252, 0.60)
            put("tape", 29, (51, 60), 267, 0.43)
            put("near", 121, 65, 92, 0.52)
            put("far", 247, 60, 67, 0.45)
            put("crease", 349, 61, 70, 0.46)
            continue
        if not dry:
            put(
                "tine",
                55 if turn % 2 else 22,
                strings,
                176 if fast else 256,
                0.51 if not fast else 0.47,
            )
            if j in (1, 2) or reverse:
                put("tape", 382 if not fast else 313, pair, 231, 0.43)
            if (j == 0 or fast and j == 2) and not reverse:
                put("span", 311, top + 12, 304, 0.46 if j == 0 else 0.37)
            if 32 <= b < 96:
                # The little high F reaches the paper a little sooner
                # each time, like the pickup it used to be.
                put("crease", 496, 65, 82, 0.50)
                put("bend", 496 - (0, 17, 43, 74)[j], 65, 68, 0.55)
            elif reverse or rising or fast:
                put("crease", 372 if j % 2 else 292, (65, 60, 61, 56)[j], 84, 0.46)
        if 320 <= b < 368:
            # A long C hanging above the descending chromatic bend.
            put("arc", 101, (72, 72, 71, 72, 75, 77)[turn - 40], 377, 0.61)
            put("bend", 499, strings[-1], 159, 0.56)
        elif answer or reverse or 216 <= b < 272 or ease:
            put(
                "arc",
                45 if j % 2 else 262,
                (65, 60, 61, 68)[j],
                313 if j % 2 else 376,
                0.59,
            )
            if j % 2:
                put("arc", 453, (72, 61, 63, 60)[j], 201, 0.56)
        elif j in (1, 3) and b >= 48:
            put("beam", 84, top + 12 if top < 65 else top, 435, 0.47)
        if rush:
            put("arc", 27, (68, 70, 72, 73)[j], 223, 0.53)
            put("arc", 351, (65, 68, 70, 72)[j], 249, 0.51)
        if duet or b in (280, 288, 296, 416):
            # The lower hammer answers the bass from the opposite side.
            for i, t in enumerate((78, 182, 315, 452, 586)):
                put("near", t, (58, 53, 60, 61, 56)[i], 64, 0.52 if i % 2 else 0.45)

    for bar in range(106):
        b = bar * 4
        j = bar % 4
        soft = b < 32 or 208 <= b < 240 or b >= 400
        run = 288 <= b < 400
        double = 112 <= b < 176 or b >= 264 and b < 400
        weight = 0.74 if soft else 0.96 if run else 0.87

        def tap(k, i, n, d, v, lag=0, *, base=b, weight=weight):
            if base in (60, 108, 172, 204, 236, 284, 348, 396, 420) and i >= 12:
                return
            t = base * Q + i * 24 + (0, 3, 1, 4)[i % 4] + lag
            parts[k].append((t, pitch(n), d, round(v * weight, 3)))

        # A low small wheel at first; leave competing thirds to the
        # guitarist. Don't give the ride away until the line is moving.
        if b < 8:
            if b == 4:
                tap("foot", 0, 38, 65, 0.58)
            tap("paper", 8, 61, 34, 0.45, 1)
            continue
        feet = ((0, 10), (0, 7, 11), (0, 6, 10), (0, 3, 10, 14))[j]
        if soft:
            feet = (0, 10) if j % 2 else (0,)
        if b in (176, 184, 192, 200):
            feet = (0, 7, 14)
        if b in (288, 320, 352, 368, 384):
            feet = (0, 6, 9, 14)
        for i in feet:
            tap("foot", i, 38, 63, 0.80 if i == 0 else 0.60)
        if 32 <= b < 400 and not soft:
            # Feather. The wheel stays with the bass; the hands take a
            # much longer breath. Each letter is one bar at the wrist.
            # Light against heavy, ride into closed hat, space after a
            # dragged two or four. No random shifts, no kit gain ride.
            wrist = (
                "abca"
                "bcad"
                "efbc"
                "acbe"
                "fbag"  # brushes, before the double
                "hijk"
                "lmhn"
                "olpi"
                "mijn"  # the first quick answer
                "abec"
                "bdfa"  # turn it round in half time
                "aaaa"
                "aaaa"  # preserve the quiet break below
                "eabh"
                "jckl"
                "moin"  # gather the stick in the fingers
                "hipk"
                "lonj"
                "qrsu"
                "vwtg"  # run, then descending bend
                "phti"
                "klnr"
                "muvw"  # the two lines find each other
            )[bar - 8]
            # Two brushes. Let the first one stay down sometimes. One
            # soft answer after the other instead of doubling each tap.
            # (backbeats, quiet notes, right-hand skips) in sixteenths.
            cells = {
                "a": ((4, 12), (), (2, 6, 10, 14)),
                "b": ((4, 12), (9,), (2, 6, 10)),
                "c": ((4, 11), (6,), (2, 8, 14)),
                "d": ((4,), (10, 11), (2, 6, 9)),
                "e": ((4, 12), (3,), (2, 7, 10, 14)),
                "f": ((4, 13), (7,), (0, 2, 6, 10)),
                "g": ((4, 10), (8, 11), (2, 5, 7)),
                "h": ((4, 12), (3, 7, 9), (0, 2, 6, 8, 11, 14)),
                "i": ((4, 12), (6, 10), (0, 3, 6, 8, 10)),
                "j": ((4, 11), (1, 7, 14), (0, 2, 5, 8, 10, 13)),
                "k": ((4, 12), (3, 6, 9, 10), (2, 6, 8, 11)),
                "l": ((4, 12), (2, 7, 15), (0, 3, 6, 9, 10, 14)),
                "m": ((4, 13), (6, 11, 12), (0, 2, 6, 8, 10)),
                "n": ((4, 12), (3, 5, 9), (0, 2, 7, 10, 14)),
                "o": ((4, 12), (1, 8, 11), (0, 2, 6, 8, 10, 14)),
                "p": ((4, 11), (3, 6, 9), (2, 5, 8, 10, 14)),
                # Move the second stroke against the climbing pluck,
                # and under the long C leave a hole a whole beat wide.
                "q": ((4, 12), (7, 11), (0, 2, 6, 9, 10)),
                "r": ((4,), (3, 6, 9, 11), (0, 2, 5, 8, 10, 11)),
                "s": ((4, 13), (2, 7, 9), (0, 3, 6, 8, 12, 14)),
                "t": ((4, 12), (1, 3, 8), (0, 2, 6, 7, 10, 14)),
                "u": ((4, 10), (6, 7, 15), (0, 2, 5, 8, 11, 14)),
                "v": ((4, 12), (1, 5, 7, 11), (0, 2, 6, 8, 13)),
                "w": ((4, 11), (6, 9), (0, 2, 5, 8, 10)),
            }
            back, ghost, high = cells[wrist]
            half = 176 <= b < 208
            if half:
                back = (8,)
                ghost = ((3,), (5, 13), (), (6, 10))[j]
            lean = (0.97, 0.86, 0.93, 1.07, 0.86, 1, 0.94, 0.83)[bar % 8]
            strong = (0.68, 0.48, 0.61, 0.71, 0.54, 0.62, 0.69, 0.51)[bar % 8]
            second = (0.54, 0.74, 0.63, 0.48, 0.70, 0.57, 0.55, 0.72)[bar % 8]
            drag = (1, 3, 2, 0, 3, 2, 1, 4)[bar % 8]
            for pos, i in enumerate(back):
                amp = second if pos else strong
                place = drag if not pos else (4, 2, 0, 3, 2, 3, 1, 2)[bar % 8]
                tap("brush", i, "s", 24 + 2 * j, amp, place)
                if not pos or wrist not in "ilpvw":
                    tap("lip", i, 55, 36 + 3 * j, 0.38 + 0.35 * amp, place + 1)
                if (pos == j % 2 and wrist not in "cdrw") or half:
                    tap("paper", i, 61, 27, 0.24 + 0.25 * amp, place + 2)
            for index, i in enumerate(ghost):
                # Keep doubles as a single short draw and rebound. Let
                # the tip pass over a kick instead of accenting it twice.
                v = (0.19, 0.36, 0.25, 0.30, 0.16)[
                    (index + j + len(back) - 1) % 5
                ] * lean
                if i in feet:
                    v *= 0.71
                tap("brush", i, "s", 16, v, (-1, 1, 3, 1)[(index + bar) % 4])
            for index, i in enumerate(high):
                if i == 0 and b < 112:
                    continue
                highhand = (0.56, 0.33, 0.51, 0.40, 0.60, 0.37)[
                    (index + bar // 4) % 6
                ] * lean
                if run or double and j in (1, 3):
                    ride = i in (0, 8) and wrist in "hilnoqstv"
                    tap(
                        "air",
                        i,
                        "rd" if ride else "h",
                        23 if ride else 17,
                        highhand + (0.045 if ride else 0),
                        (0, 1, 2, 0)[(index + j) % 4],
                    )
                else:
                    tap("chips", i, 80, 22, highhand + 0.057, 1 + j % 2)
            if not double and not half:
                tap("paper", 7 if j % 2 else 13, 61, 24, 0.39 * lean, 2)
            if wrist in "krtv" or 240 <= b < 264:
                tap("paper", 5, 61, 19, 0.33 * lean, 1)
            if wrist in "gkptw" or 240 <= b < 264:
                tap("sand", 7 if j % 2 else 9, 82, 32, 0.46 * lean, 2)
            if wrist in "dfnru":
                tap("sand", 13, 84, 27, 0.49 * lean, 1)
            continue
        # Outside the hands' exchange: keep the opening, the quiet
        # passage on paper and the release exactly where they were.
        tap("lip", 8, 55, 41, 0.62, 2 + j % 2)
        if j in (1, 3):
            tap("paper", 8, 61, 32, 0.41, 4)
        if 208 <= b < 224:
            continue
        for i in (2, 10):
            if i == 2 and j == 2:
                continue
            tap("chips", i, 80, 21, 0.57, 2)
        if j == 3:
            tap("sand", 9, 82, 32, 0.44, 1)
    margin(parts)
    windows(parts)
    carry(parts)
    return parts


def score(events):
    end = 54 * CELL
    p = 0
    out = []
    for (t, n, d, v), (q, *_) in zip(events, events[1:] + [(end,)], strict=True):
        assert p <= t < q, (t, n, p, q)
        if p < t:
            out.append(f"R/{(t - p) / Q:.9f}b")
        d = min(d, q - t)
        out.append(f"{n}/{d / Q:.9f}b@{v:.3f}")
        p = t + d
    if p < end:
        out.append(f"R/{(end - p) / Q:.9f}b")
    return " ".join(out)


def build():
    lanes = arrange()
    tracks = []

    def lane(name, patch, gain, pan, *fx):
        tracks.append(
            {
                "name": name,
                "patch": patch,
                "score": score(sorted(lanes.pop(name))),
                "pan": pan,
                "gain": f"{gain}dB",
                "seed": 18610 + len(tracks),
                "fx": list(fx),
            }
        )

    bank = "double-yellow-"
    room = "reverb kind=room decay=830ms mix=.13"
    plate = "reverb kind=plate decay=2.09s mix=.23 predelay=12ms"
    lane(
        "line",
        bank + "line-v10",
        -7.5,
        -0.04,
        "hp cutoff=51",
        "filter kind=peak cutoff=279 q=.75 gain=-2.6dB",
        "lp cutoff=4200",
        "tape drive=.2 warmth=.5",
        "compressor threshold=-21dB ratio=2.3 attack=19ms release=96ms makeup=1dB",
        room,
    )
    lane("rubber", bank + "rubber", -13, 0.05, "hp cutoff=55", "lp cutoff=540")
    lane(
        "near",
        bank + "near",
        -10,
        -0.35,
        "hp cutoff=195",
        "crush bits=11 rate=18000 mix=.32",
        "delay time=1/8 feedback=.19 tone=2710 mix=.23 ping_pong=true",
        plate,
    )
    lane(
        "far",
        bank + "far",
        -9,
        0.39,
        "hp cutoff=185",
        "dub kind=space time=363ms heads=3 feedback=.29 rate=.9 spring=.27 wow=.38 tone=.55 drive=.31 mix=.38",
        plate,
    )
    lane(
        "tine",
        bank + "tine",
        -10,
        -0.18,
        "hp cutoff=218",
        "chorus rate=.39 mix=.23",
        plate,
    )
    lane(
        "tape",
        bank + "tape",
        -12,
        0.2,
        "hp cutoff=172",
        "chorus rate=.37 depth=.45 mix=.52",
        "lp cutoff=1390",
        plate,
    )
    lane(
        "span",
        bank + "span",
        -16,
        0.13,
        "hp cutoff=320",
        "chorus rate=.28 depth=.45 mix=.46",
        plate,
    )
    lane(
        "bend",
        bank + "bend",
        -12,
        0.16,
        "hp cutoff=300",
        "chorus rate=.43 depth=.47 mix=.55",
        "delay time=1/8 feedback=.29 tone=2300 mix=.23 ping_pong=true",
        plate,
    )
    lane("foot", "night-bus-window-wheel", -8, 0, "hp cutoff=43")
    lane(
        "paper",
        "the-long-way-round-fold",
        -13,
        -0.1,
        "hp cutoff=300",
        "lp cutoff=5010",
        room,
    )
    lane("lip", bank + "lip", -12, 0.05, "hp cutoff=170", room)
    lane("chips", "night-bus-window-drops", -11, 0.31, "hp cutoff=1950", room)
    lane("sand", "inside-lane-sand", -9, -0.33, room)
    lane(
        "beam",
        bank + "beam",
        -11,
        0.08,
        "hp cutoff=305",
        "tremolo rate=4.13hz depth=.23",
        "chorus rate=.24 depth=.35 mix=.29",
        "reverb kind=hall decay=3.7s predelay=24ms mix=.34",
    )
    lane(
        "arc",
        bank + "arc",
        -10,
        0.03,
        "hp cutoff=185",
        "crush bits=12 rate=21000 mix=.23",
        "delay time=3/16 feedback=.24 tone=2100 mix=.19 ping_pong=true",
        "reverb kind=hall decay=2.9s predelay=23ms mix=.30",
    )
    lane(
        "crease",
        bank + "crease",
        -10,
        -0.13,
        "hp cutoff=161",
        "tape drive=.14 warmth=.48",
        "crush bits=11 rate=18000 mix=.25",
        "delay time=3/16 feedback=.17 tone=2600 mix=.21 ping_pong=true",
        room,
    )
    # A little hard edge in the fingertip. The second overtone lasts
    # just long enough to let you hear a line over the stopped bass.
    quill = {
        "about": "Nylon wound against the pad of the finger. One short fleck of bright ink above it.",
        "play": {"event_stable": True, "gate": 1.0, "humanize": {"time": "0ms"}},
        "synth": {
            "layers": [
                {
                    "type": "guitar",
                    "guitar": {
                        "kind": "nylon",
                        "palm": 0.40,
                        "pick_pos": 0.31,
                        "pickup": 0.39,
                        "body": 0.72,
                        "bend": 0.50,
                        "decay": 0.83,
                        "fret": 0.21,
                    },
                },
                "tri level=-14dB",
                {
                    "ratio": 3.003,
                    "level": {
                        "value": "-36dB",
                        "mod": [{"src": "env.ink", "amount": 21}],
                    },
                },
                {
                    "type": "noise",
                    "color": "pink",
                    "level": {
                        "value": "-61dB",
                        "mod": [{"src": "env.ink", "amount": 24}],
                    },
                },
            ],
            "env": {"ink": "5ms 85ms 0 33ms"},
            "amp": "6ms 280ms .42 105ms",
        },
    }
    lane(
        "quill",
        quill,
        -6.5,
        0.21,
        "hp cutoff=131",
        "filter kind=peak cutoff=312 q=1 gain=-2dB",
        "lp cutoff=4860",
        room,
    )
    lane(
        "brush",
        "brush-kit-still-owing",
        -9,
        -0.13,
        "hp cutoff=147",
        "lp cutoff=4840",
        room,
    )
    lane("air", "brush-kit-still-owing", -11, 0.28, "hp cutoff=1840", "lp cutoff=9640")
    assert not lanes
    end = 432
    return {
        "meta": {
            "artist": "chirpers",
            "album": "Swifts at the Lights",
            "track": 6,
            "year": 2026,
            "title": "Double Yellow",
        },
        "about": "A pair of lines moving past each other. Two bars of flatwound bass played against its own divided echo.",
        "tempo": BPM,
        "tail": "0s",
        "event_stable": True,
        "ceiling": "-1.4dB",
        "tracks": tracks,
        "master": {
            "auto": {
                "land": {
                    "points": [
                        ["0b", 0],
                        [f"{end - 1.63}b", 0],
                        [f"{end - 0.73}b", 0.04],
                        [f"{end - 0.34}b", 0.18],
                        [f"{end - 0.15}b", 0.44],
                        [f"{end - 0.008}b", 1],
                    ]
                }
            },
            "fx": [
                "hp cutoff=32",
                "glue threshold=-17dB ratio=1.55 attack=23ms release=157ms mix=.6",
                "filter kind=peak cutoff=1600 q=.68 gain=2dB",
                "gain gain=5.6dB",
                "limiter ceiling=-1.8dB release=126ms",
                "gain gain=1.8dB",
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
    out = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).resolve().parents[3] / "songs/chirpers18-t6.yaml"
    )
    out.write_text(json.dumps(build(), indent=2) + "\n")
