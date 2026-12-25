"""Double Yellow. Write a bass line in the space left by its own echoes.

Two bars for the tune; eight for its shadow to complete a thought. Stay
on the same foot even when the echoes run ahead of the notes they copy.
"""

import json
import sys
from collections import defaultdict
from pathlib import Path

Q = 96
BPM = 124
CELL = 8 * Q
NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]


def pitch(n):
    if isinstance(n, tuple):
        return ",".join(map(pitch, n))
    return NAMES[n % 12] + str(n // 12 - 1)


# First four of 03's Reflection up a semitone. New landing: Ab below.
# String, place in sixteenths, duration, weight.
ROAD = (
    (46, 0, 4, 0.94),
    (53, 5, 2, 0.74),
    (48, 10, 2.5, 0.81),
    (49, 13, 4, 0.89),
    (44, 19, 6, 0.88),
)
# Four rounds of the low tune under a single line of changing light.
# Voicings in the tines, a stripped pair in the tape, top line.
SKY = {
    "b": ((56, 60, 65), (53, 61), 65),
    "e": ((55, 61, 65), (51, 58), 67),
    "d": ((56, 60, 65), (49, 56), 68),
    "g": ((58, 61, 65), (54, 61), 70),
    "f": ((56, 60, 63), (53, 60), 63),
    "a": ((55, 58, 63), (51, 60), 60),
    "s": ((58, 63, 65), (53, 58), 65),
}
# Each row is eight bars. The second echo starts on the right, puts its
# foot down a little earlier on each pass, then crosses to the left.
FORM = (
    ("kerb", "bbbs", 0.68, 7),
    ("paint", "bbed", 0.77, 7),
    ("paint", "beed", 0.82, 7),
    ("cross", "bedg", 0.86, 6),
    ("cross", "gefb", 0.83, 5),
    ("lane", "gdfe", 0.76, 4),
    ("lane", "gdab", 0.81, 3),
    ("other", "dega", 0.88, 2),
    ("other", "degb", 0.94, 1),
    ("light", "begd", 0.98, 3),
    ("light", "gedb", 0.93, 5),
    ("turn", "besa", 0.82, 7),
    ("amber", "bsaa", 0.74, 7),
)


# Six parallel bands across the return. The upper voice hangs on C while
# the chords below travel Db - C - B - Bb. B nudges the C up to Eb and F.
# Spell the B as Cb, against Ab and Eb from the minor side of the key.
BEND = {
    35: ((53, 56, 60), (49, 56), 72),
    36: ((51, 55, 60), (48, 55), 72),
    37: ((51, 56, 59), (47, 54), 71),
    38: ((53, 56, 61), (46, 53), 72),
    39: ((55, 58, 63), (51, 58), 75),
    40: ((56, 61, 65), (49, 56), 77),
}


def arrange():
    lanes = defaultdict(list)
    for row, (sec, way, strength, second) in enumerate(FORM):
        for j, key in enumerate(way):
            i = row * 4 + j
            start = CELL * i
            shift = (0, 6, 0, 7)  # 62.5/64.6 percent of the eighth

            def put(
                lane, t, n, d, v, lag=0, *, start=start, strength=strength, shift=shift
            ):
                pos = start + t * 24 + shift[t % 4] + lag
                assert start <= pos < start + CELL and 0 < v * strength <= 1
                lanes[lane].append(
                    (pos, pitch(n), round(d * 24), round(v * strength, 3))
                )

            final = i == 4 * len(FORM) - 1
            expose = sec == "kerb" and j < 2
            thin = sec in ("lane", "turn", "amber")
            lift = sec in ("other", "light")
            strings, pair, top = BEND.get(i, SKY[key])
            bend = i in BEND
            bare = sec == "cross" and j == 2
            # Hear the middle two bass notes backwards first. Lengthen
            # the second note, let its end touch the next downbeat.
            if i in (5, 9):
                put("arc", 20, 61 if i == 5 else 73, 5, 0.62, 2)
                put("arc", 26, 60 if i == 5 else 72, 9, 0.69, 2)
            # The C and Db have spread out over two whole bars by
            # the bend. Hold them high, then ease them down by semitones.
            if bend:
                k = i - 35
                put(
                    "arc",
                    6,
                    (73, 72, 71, 70, 72, 73)[k],
                    (12, 9, 12, 9, 8, 9)[k],
                    0.64 if k < 4 else 0.5,
                    2,
                )
                # Let the short pluck have the last beat. Only the
                # lower Bb comes through again under its own answer.
                if k == 3:
                    put("arc", 22, 58, 4, 0.49, 2)
            # A reflection moving at half speed. The first light on the far
            # side of the street is just the semitone of the bass, C to Db.
            # At 1:17 hear all five notes; let the long Ab go on ahead.
            night = sec == "lane"
            half = j % 2
            if sec in ("cross", "lane", "other", "turn", "amber"):
                for k, (n, p, _, v) in enumerate(ROAD):
                    h, slot = divmod(2 * p, 32)
                    if h != half or (sec == "cross" and k not in (2, 3)):
                        continue
                    if sec == "other" and (j >= 2 or k not in (0, 1, 4)):
                        continue
                    if sec == "amber" and j < 2:
                        continue
                    stretch = (8, 7, 5, 10, 19)[k]
                    if night:
                        # On the second call answer the first an octave lower.
                        # By the fourth, leave the long Ab to the thumb.
                        if j >= 2 and row == 5:
                            n -= 12
                        if j >= 2 and k == 4:
                            stretch = 9 if row == 5 else 6
                        if j < 2 and row == 6 and k == 4:
                            stretch = 14
                    if final:
                        stretch = 22
                    # A single steadier pipe takes the semitone from
                    # the beating drawbars; the two parts trade the pair.
                    pipe = k in (2, 3) and (
                        sec == "cross" or (night and row == 5) or sec == "turn"
                    )
                    put(
                        "arc" if pipe else "beam",
                        slot,
                        n + 24,
                        stretch,
                        v
                        * (
                            0.57
                            if sec == "cross" and row == 3
                            else 0.65
                            if lift or sec == "cross"
                            else (0.64 if row == 6 else 0.73, 0.78, 0.62, 0.61)[j]
                            if night
                            else 0.72
                        ),
                        2,
                    )
            # In the second half of the crossing the two players trade the
            # pickup. The long line takes one more pair of steps on its own.
            if sec == "other" and j in (1, 3) and not bend:
                put("arc", 20, 73, 5, 0.61, 2)
                put("arc", 26, 72, 8, 0.72, 2)
            if night and half and j == 1:
                put("beam", 25, 65 if row == 5 else 63, 4, 0.48, 1)
                put("beam", 29, 68 if row == 5 else 65, 3, 0.57, 1)
            if bend:
                # No new attack on the beat. The second chord blooms under
                # the Ab already ringing on the bass guitar.
                put("bend", 16, strings[1] + 12, 11, 0.52, 3)
            # Thumb and middle finger. Keep the Bb and Ab where they were.
            # At the crossing a little of the middle falls out of the hand;
            # the second copy catches it and the metre never stops.
            for k, (n, t, d, v) in enumerate(ROAD):
                release = final and k == 4
                lean = (0, 2, 1, 0, 2)[k]
                soft = sec == "lane" and k in (1, 2)
                # Move the weight across the string, not just the volume of the loop.
                touch = (
                    (1, 0.91, 0.92, 1, 0.91),
                    (0.77, 0.93, 0.83, 0.95, 1),
                    (0.95, 0.82, 1, 0.88, 0.96),
                    (0.77, 1, 0.85, 1, 0.89),
                )[j][k]
                length = d * (1.21 if j % 2 else 0.90)
                if night and k != 4:
                    length *= 0.66
                if not expose and not final:
                    touch *= 0.88 if not night else 0.72
                put(
                    "line",
                    t,
                    n,
                    9 if release else length,
                    v * touch * (0.51 if soft else 1),
                    lean,
                )
                # First B flat is one string alone. The rounder second
                # sound comes into focus on A flat, answering from below.
                if k in (0, 4) and not ((night or i == 0) and k == 0):
                    put("rubber", t, n, 8 if release else d + 1, v * 0.76, 3)
                if expose or (final and not release) or (night and k in (0, 4)):
                    continue
                if (
                    (not bare and k in (0, 2, 4))
                    or (bare and k in (0, 3))
                    or (lift and k == 3)
                ):
                    put("near", t + 3, n + 12, 2.6, 0.56 if not thin else 0.48, lean)
                if release:
                    continue
                if k in (1, 3) or (lift and k in (0, 4)) or (soft and k == 2):
                    put(
                        "far",
                        t + second,
                        n + 12 if not soft else n,
                        2.8,
                        0.79 if soft else 0.54 if bend else 0.55,
                        lean,
                    )
            # A small answer after the last long bass note. It becomes the
            # first and last note of a slower higher tune, never a new riff.
            if not final and not expose:
                if j == 3 and sec != "amber":
                    put("line", 26, 41, 2, 0.64, 1)
                    put("line", 29, 44, 2, 0.76)
                elif j == 1 or lift:
                    put("line", 27, 48 if j == 1 else 49, 1.75, 0.58, 1)
                if bare:
                    put("near", 24, 60 if row == 3 else 61, 6, 0.75, 2)
                elif bend:
                    # Keep the answering pluck below the rising held note.
                    # It circles the third, then jumps to meet the new fifth.
                    put(
                        "far",
                        27,
                        (65, 67, 63, 65, 70, 68)[i - 35],
                        3.8,
                        (0.63, 0.58, 0.72, 0.6, 0.7, 0.56)[i - 35],
                        3,
                    )
                elif (j in (1, 3) or lift) and i not in (5, 9, 29, 31, 33):
                    put("far", 27, top, 4, 0.65, 3)
            # Air above the bass. No blanket pad: two strings swell only on
            # the way back, stitched by a held tone across the next downbeat.
            if not expose:
                put(
                    "tine",
                    18,
                    strings if not night else (strings[1], strings[2] + 12),
                    8 if not final else 6,
                    0.67 if not thin else 0.56,
                    4,
                )
                if not final:
                    if not night or half:
                        put(
                            "tape",
                            11,
                            pair if not night else pair[1],
                            16 if not night else 9,
                            0.71,
                            3,
                        )
                    if (
                        sec in ("cross", "other", "light")
                        and not bend
                        and i not in (41, 42, 43)
                    ):
                        put("tine", 3, (strings[1], strings[2]), 3, 0.51, 2)
                    if sec in ("other", "light") and i not in (42, 43):
                        put(
                            "span",
                            19 if bend else 22,
                            top,
                            14 if bend else 19 if j != 3 else 12,
                            0.54 if bend else 0.86,
                            1,
                        )
                        if lift and not bend and j in (1, 2):
                            put("span", 12, strings[1], 7, 0.67, 3)
                else:
                    put("span", 16, 68, 10, 0.75, 2)
            # Broken kick pairs; a fine drag on the paper. The shuffle comes
            # from the bass and the returning air, not a busy hi-hat grid.
            if final or i == 0:
                continue
            leaving = sec == "amber" and j >= 1
            for t in (
                (0, 16)
                if leaving or i == 1 or (night and half)
                else (0, 11, 18, 26)
                if j % 2
                else (0, 10, 16, 27)
            ):
                put("foot", t, 38, 3, 0.91 if t in (0, 16) else 0.65)
            if not leaving:
                for t in (4, 12, 20, 28):
                    if (
                        (thin and t in (4, 20))
                        or (night and t == 12)
                        or (bend and t in (4, 20))
                        or (bare and t == 20)
                        or (sec == "kerb" and t != 12)
                    ):
                        continue
                    # Just brush the paper under the two sustained high calls.
                    brush = 0.7 if i in (12, 13, 24, 25) or bend else 1
                    put("paper", t, 61, 2, brush * (0.71 if t % 16 == 12 else 0.44), 2)
                    if t % 16 == 12:
                        # The paper is exposed beneath the long drawbar.
                        # Let it mark the beat without the second slap.
                        if night and t == 28 and j % 2 == 0:
                            continue
                        put("lip", t, 55, 1.6, 0.62 if not thin else 0.69, 4)
            if i >= 3 and not leaving:
                for t in (2, 7, 14, 18, 23, 30):
                    if (
                        (thin and t in (2, 18))
                        or (i in (41, 42, 43) and t in (7, 23))
                        or (bend and t in (7, 23))
                    ):
                        continue
                    put("chips", t, 80, 1.2, 0.61 if t % 2 else 0.76, 1)
                if (lift and (not bend or i % 2)) or (sec == "cross" and not bare):
                    for t in (5, 15, 21, 25):
                        if (t == 25 and j % 2) or t == 15 or i in (41, 42, 43):
                            continue
                        put("sand", t, 84, 1.15, 0.48 if t != 15 else 0.64, 2)
                if j in (1, 3):
                    put("sand", 29, 82, 2.7, 0.65)
    # Crease. Take the strong paper stroke on beat four and let it
    # sing. Keep Towpath's dotted pulse a little longer: F D becomes
    # F Db, then grows into the answer C Ab. Use the same four slots
    # every time; in the lane they spread out over two pairs of bars.
    for i in range(2, 48):
        phrase = (65, 61, 60, 56)
        start = 12
        stride = 6
        if i < 4:
            phrase = (65, 62)
        elif i < 12:
            phrase = phrase[: (2, 0, 3, 2)[i % 4]]
        elif i < 20:
            phrase = phrase[: (4, 2, 4, 0)[i % 4]]
        elif i < 28:
            if i % 2:
                continue
            stride = 12
            phrase = (65, 61, 60, 56) if i < 24 else (68, 60, 61, 65)
        elif i < 35:
            # Two notes, then the same pair an octave up. Leave two
            # cycles to the combs before finishing the reply.
            phrase = phrase[: (0, 2, 4, 0)[i % 4]]
            if i == 30:
                phrase = (77, 73)
            if i == 34:
                phrase = (77, 73, 72, 68)
        elif i in BEND:
            # Sing just the ends of the chromatic descent where
            # the tines move. The pipe already has the middle notes.
            stride = 12
            phrase = (65, (61, 60, 59, 58, 60, 61)[i - 35])
        elif i < 44:
            # Take the inner turn down an octave. The outer two hang
            # above it like the original on either side of the bend.
            if i != 42:
                phrase = (77, 73, 72, 68)
        else:
            phrase = phrase[: 47 - i]
        for index, n in enumerate(phrase):
            t = i * CELL + (start + stride * index) * 24 + 2
            v = (0.7, 0.61, 0.52, 0.63)[index]
            if n >= 68:
                v *= 0.81
            lanes["crease"].append(
                (t, pitch(n), (6 if stride == 12 else 3) * 24, round(v, 3))
            )
    # Replace the paper attack rather than flamming it. Give each pitched
    # answer the space of the closest bright chip, especially at the bend.
    for name, ticks in (("paper", 1), ("chips", 54), ("sand", 30)):
        lanes[name] = [
            note
            for note in lanes[name]
            if all(abs(note[0] - t) > ticks for t, *_ in lanes["crease"])
        ]
    # White gap. Drop first C then the pair C Db from the hand.
    # Their echoes stay where they were, but an octave up and long
    # enough to carry the rhythm. In the slow lane keep one last Bb,
    # then for two turns the copies have the whole tune to themselves.
    # The return begins at the other end, low Ab before the downbeat.
    for i, count in enumerate(
        depth
        for row in (
            (0, 0, 0, 0),
            (0, 0, 0, 1),
            (0, 0, 1, 2),
            (0, 1, 2, 0),
            (0, 2, 2, 3),
            (2, 3, 4, 5),
            (5, 4, 3, 2),
            (2, 1, 0, 0),
            (0, 2, 0, 0),
            (0, 0, 0, 0),
            (0, 2, 4, 2),
            (1, 0, 1, 0),
            (0, 0, 0, 0),
        )
        for depth in row
    ):
        if not count:
            continue
        begin = i * CELL
        returning = 25 <= i <= 29
        order = (2, 3, 1, 0, 4) if returning else (2, 3, 1, 4, 0)
        silent = order[:count]
        holes = {ROAD[k][1] for k in silent}
        for name in ("line", "rubber"):
            lanes[name] = [
                q
                for q in lanes[name]
                if (q[0] - begin) // 24 not in holes
                and not (count == 5 and begin <= q[0] < begin + CELL)
            ]
        for k in silent:
            n, slot, _, _ = ROAD[k]
            for name, delay in [("near", 3), ("far", FORM[i // 4][3])]:
                # Don't double a displaced note at the meeting of the
                # two clocks. The low copy yields to the brighter one.
                s = slot + delay
                lanes[name] = [q for q in lanes[name] if (q[0] - begin) // 24 != s]
            name = "near" if k in (0, 2, 4) else "far"
            s = slot + (3 if name == "near" else FORM[i // 4][3])
            t = begin + 24 * s + (0, 6, 0, 7)[s % 4] + (0, 2, 1, 0, 2)[k]
            # Let the second turn of the thumb's rest speak more softly.
            # After the high line, recall the empty space for one low
            # answer on the paper. Keep Bb; let just the clicks recede.
            # On the low paper turn its Db already falls here. Give it
            # that attack alone, without the pluck or the bass pickup.
            if i == 42 and k == 3:
                assert any(
                    abs(q[0] - t) <= 2 and q[1] == "C#4" for q in lanes["crease"]
                )
                lanes["line"] = [q for q in lanes["line"] if (q[0] - begin) // 24 != 27]
                continue
            ease = 0.84 if i in (24, 42) else 1
            lanes[name].append(
                (
                    t,
                    pitch(n + 12),
                    (5, 4, 3, 4, 6)[k] * 24,
                    round(ease * (0.77, 0.68, 0.72, 0.79, 0.74)[k], 3),
                )
            )
            if i in (23, 24, 41, 42, 43):
                for click in ("chips", "lip", "sand"):
                    lanes[click] = [q for q in lanes[click] if abs(q[0] - t) > 54]
    # Long reflection. Open out the distance between the two end
    # notes. Leave F C Db entirely to the echoes while Bb is held.
    # First let Ab ring, then Bb. Shorten the hand's reach
    # as it comes back. Let the paper answer by itself once more.
    holds = {
        7: (0, 7),
        10: (0, 10),
        11: (9, 0),
        14: (12, 0),
        17: (0, 7),
        18: (15, 10),
        19: (17, 0),
        20: (19, 12),
        21: (19, 12),
        22: (19, 0),
        25: (0, 12),
        26: (19, 12),
        27: (18, 11),
        28: (14, 9),
        29: (10, 0),
        33: (0, 10),
        41: (14, 7),
        42: (12, 0),
        43: (0, 6),
        46: (0, 11),
    }
    for i, pair in holds.items():

        def slot(q, start=i * CELL):
            return (q[0] - start) // 24

        # Come back on a single string like the first low Bb in
        # the gap. This time lift it as the paper sings F, not Db.
        if i == 42:
            lanes["rubber"] = [q for q in lanes["rubber"] if slot(q) != 0]

        if pair[0]:
            # Keep the original timing of the three interior notes,
            # even as the far echo draws level with the near one.
            lanes["line"] = [q for q in lanes["line"] if slot(q) not in (5, 10, 13)]
            for k in (1, 2, 3):
                if i == 42 and k == 3:
                    continue
                name = "near" if k == 2 else "far"
                n, beat, *_ = ROAD[k]
                s = beat + (3 if k == 2 else FORM[i // 4][3])
                lanes[name] = [q for q in lanes[name] if slot(q) != s]
                t = i * CELL + 24 * s + (0, 6, 0, 7)[s % 4] + (0, 2, 1, 0, 2)[k]
                lanes[name].append(
                    (
                        t,
                        pitch(n + 12),
                        (4 if k != 2 else 3) * 24,
                        (0.66, 0.70, 0.72)[k - 1],
                    )
                )
        # Keep a quick pickup on either side of the paper turn.
        if pair[1] and i not in (17, 41, 43):
            lanes["line"] = [q for q in lanes["line"] if not 25 <= slot(q) < 32]
        for s, length in zip((0, 19), pair):
            if not length:
                continue
            # The held string keeps its attack. Drop the second
            # voice down an octave and let it reach the other end.
            for name in ("line", "rubber"):
                for j, q in enumerate(lanes[name]):
                    if slot(q) == s:
                        t, n, _, v = q
                        if name == "rubber":
                            n = pitch(34 if s == 0 else 32)
                            v *= 0.8
                        # Release the lower voice one eighth early
                        # while the long pair is still taking shape.
                        hold = length
                        if name == "rubber" and i in (
                            11,
                            14,
                            17,
                            18,
                            19,
                            28,
                            29,
                            41,
                            43,
                        ):
                            hold -= 2
                        lanes[name][j] = (t, n, hold * 24, round(v, 3))
    # Carbon paper. Fold away the copies, one key at a time. First
    # let the last Db travel right through the paper. Take F away
    # from the other side. Leave the paper F on its own just before
    # the string stops. The echoes have to carry all five notes in
    # the gap. On the way back reverse the order of the folds.
    for side in ("far", "near", "beam"):
        copy = []
        for t, n, d, v in lanes[side]:
            i, step = divmod(t, CELL)
            s = step // 24
            if i < 4 or i >= 46:
                copy.append((t, n, d, v))
                continue
            if side == "beam" and i == 22 and n == "F4":
                continue
            if (
                side == "far"
                and n == "F4"
                and s < 16
                and i in (7, 11, 13, 14, 16, 17, 18, 20, 22, 40, 42, 44)
            ):
                continue
            if (
                side == "far"
                and n == "C#4"
                and i in (4, 6, 8, 10, 11, 12, 14, 16, 17, 18, 29, 44, 45)
            ):
                continue
            if side == "near" and (i, s) in ((14, 24), (29, 16)):
                continue
            # Bring the outside ends towards one another as the
            # centre clears. Keep the two turns in the gap light.
            if n in ("A#3", "G#3") and 6 <= i < 46 and i not in (23, 24):
                width = min(i - 5, 46 - i, 8)
                d += width * 10
            copy.append((t, n, d, v))
        lanes[side] = copy

    # The second impression. Follow the paper down the page.
    # A dotted eighth later is half the gap between letters.
    # Grow from F to F Db, to F Db C, to the whole little fall.
    # In the light the ink lands first; wind back to a single Db.
    falls = {7: 1, 11: 2, 13: 1, 14: 3, 16: 4, 17: 2, 18: 4, 42: 4, 44: 3}
    for t, n, d, v in lanes["crease"]:
        i = t // CELL
        j = (t % CELL - 290) // 144
        last = i == 45 and n == "C#4"
        if not last and not 0 <= j < falls.get(i, 0):
            continue
        assert d == 72 and n == ("F4", "C#4", "C4", "G#3")[j]
        # Turn the upper Ab echo into a lower pickup, rather than
        # striking an octave pair nearly together.
        if i == 42 and j == 3:
            lanes["far"] = [q for q in lanes["far"] if q[0] != 42 * CELL + 658]
        at = t + d if i < 22 else t - d
        length = 48 if i < 22 else 70
        lanes["far"].append((at, n, length, round(v * (0.74 if i < 22 else 0.83), 3)))
    # Fold back. The flute's opening Db C turns over to C Db.
    # Now meet the echo in the higher octave instead, a little
    # further out from the centre each time. Leave the paper F
    # and let just the C through the gap between the two Dbs.
    turns = {
        14: [(506, "C#5", 144), (650, "C5", 216)],
        16: [(362, "F5", 144), (506, "C#5", 144), (650, "C5", 216)],
        18: [(362, "F5", 144), (506, "C#5", 144), (650, "C5", 144), (794, "G#4", 192)],
        20: [(510, "C5", 68), (722, "C#5", 174)],
        22: [(510, "C4", 68), (722, "C#4", 144)],
        # One bright, long answer on the drawbars. Let the
        # flute take the two inside notes on the repeat.
        26: [(482, "C5", 120), (626, "C#5", 240)],
        # Twice as far between the notes. The same fold, opened.
        29: [(506, "C#5", 216), (794, "C5", 288)],
        31: [(218, "F5", 240), (506, "C#5", 276), (794, "C5", 240), (1082, "G#4", 240)],
        33: [(506, "C#5", 216), (794, "C5", 288)],
        # The string goes first now. Come in with the paper.
        42: [(434, "C#5", 144), (578, "C5", 144), (722, "G#4", 216)],
        # Then release the fold. Both of the old rising answers
        # go back over the brush as the paper winds down.
    }
    lanes["beam"] = [
        q
        for q in lanes["beam"]
        if not (q[0] // CELL == 26 and q[0] % CELL in (482, 626))
    ]
    lanes["arc"] = [q for q in lanes["arc"] if q[0] // CELL not in turns]
    for i, turn in turns.items():
        for t, n, d in turn:
            vel = {"F5": 0.381, "G#4": 0.489, "C#5": 0.494, "C5": 0.452}.get(n, 0.466)
            lanes["arc"].append((i * CELL + t, n, d, vel))

    # Two steps. In the rising answer let go of the flute's
    # C just as the small folded string comes down an octave.
    # Keep the click of the brush where it was. The Db is
    # already waiting in the tines on the first long call.
    for lane in ("beam", "arc", "crease", "tine"):
        part = []
        for t, n, d, v in lanes[lane]:
            i, pos = divmod(t, CELL)
            if i in (12, 24, 26, 44):
                if lane in ("beam", "arc") and pos == 482:
                    assert n == "C5"
                    d = 96
                elif lane == "crease" and pos == 578:
                    assert n == "C4"
                    d = 24 if i == 26 else 48
                elif lane == "tine" and i == 24 and pos == 436:
                    # Both keys lift just as the high Db sounds.
                    d = 190
            part.append((t, n, d, v))
        lanes[lane] = part
    # The repeat takes the same step on a much shorter pickup.
    # Let the flute take the note from the paper on the rise.
    lanes["crease"].append((26 * CELL + 602, "C#4", 24, 0.36))

    # Open the two steps right out after the break. Catch
    # both D flats on the same key, then jump down the octave.
    # Let the flute do the work in between. Hold C, B and C
    # through the space where the paper would play again.
    for j, (t, n, d, v) in enumerate(lanes["arc"]):
        i, pos = divmod(t, CELL)
        if i in (36, 37, 39) and pos == 146:
            lanes["arc"][j] = (t, n, 578 - pos, v)

    for j, (t, n, d, v) in enumerate(lanes["crease"][:]):
        i, pos = divmod(t, CELL)
        if i == 38 and pos == 578:
            # On Bb the flute has already dropped down. Come
            # in quietly on the end of its low note instead.
            lanes["crease"][j] = (i * CELL + 626, n, 96, 0.36)
        if i in (35, 40):
            lift = 434 if i == 35 else 362
            if pos == 290:
                lanes["crease"][j] = (t, n, lift - pos, v)
            if pos == 578:
                lanes["crease"].append((i * CELL + lift, "C#5", pos - lift, 0.31))
    # Keep the bite of the string. Once the other note has swelled
    # up, give it half of the remaining time on its own. Use only
    # the notes that already end on the synth, not the last A flat.
    bass = sorted(lanes["line"])
    passed = 0
    for j, (t, n, d, v) in enumerate(bass[:-1]):
        stop = min(t + d, bass[j + 1][0])
        for a, key, span, _ in lanes["rubber"]:
            if n == key and t < a < stop < a + span:
                take = a + 15  # the 73 ms rise, to the next tick
                lift = take + (stop - take) // 2
                bass[j] = (t, n, lift - t, v)
                passed += 1
                break
    assert passed == 60
    lanes["line"] = bass
    # Passing places. The two keys have been playing D flat
    # together. On the way home let them pass it between
    # them, a little later each time, up to the tine chord.
    first, second = "far", "near"
    for turn in range(36, 40):
        start = turn * CELL + CELL // 2
        stop = min(t for t, *_ in lanes["tine"] if t > start)
        split = start + (turn - 34) * (Q // 12)
        assert start < split < stop == start + 52
        for lane, a, b in ((first, start, split), (second, split, stop)):
            part = lanes[lane]
            j = next(
                j for j, (t, n, _, _) in enumerate(part) if t == start and n == "C#4"
            )
            part[j] = (a, "C#4", b - a, part[j][3])

    # The first four. Leave the first octave whole. Trade the other three
    # earlier each time. Make the last tape pluck an eighth long.
    for turn, lead in enumerate((32, 19, 14), 3):
        (j,) = (
            i
            for i, (t, key, *_) in enumerate(lanes["near"])
            if t // CELL == turn and key == "A#3"
        )
        t, key, length, level = lanes["near"][j]
        assert t == turn * CELL + 79 and length == 62
        lanes["near"][j] = (t, key, lead, level)
        lanes["far"].append((t + lead, key, length - lead, 0.25 if turn == 3 else 0.28))
    lanes["far"].sort()
    # An octave of air. Keep the first F on the paper.
    # Let the next three ring into the tap instead, starting
    # on the bright chip, then the bass C, then the chord.
    for turn, (hand, onset) in enumerate(
        (("tape", 274), ("line", 241), ("chips", 176))[::-1], 3
    ):
        beat = turn * CELL + 290
        (i,) = (i for i, note in enumerate(lanes["far"]) if note[0] == beat)
        level = 0.374 if turn == 3 else 0.424
        assert lanes["far"][i] == (beat, "F4", 67, level)
        (start,) = (t for t, *_ in lanes[hand] if t == turn * CELL + onset)
        lanes["far"][i] = (start, "F4", beat - start, level)
    return lanes


def score(events):
    end = len(FORM) * 4 * CELL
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

    finger = {
        "about": "Flatwound bass at the neck pickup. Small amount of felt across the bridge.",
        "synth": {
            "amp": "3ms 380ms .63 105ms",
            "layers": [
                {
                    "type": "guitar",
                    "guitar": {
                        "kind": "bass",
                        "palm": 0.32,
                        # One string. Bring the flatwound attack onto
                        # the pitch of the two sustained oscillators.
                        "bend": 0.50,
                        "body": 0.81,
                        "decay": 0.86,
                        "fret": 0.23,
                        "pick_pos": 0.39,
                        "pickup": 0.35,
                    },
                },
                "sine level=-10dB",
                "tri ratio=2.003 level=-19dB",
            ],
        },
    }
    rubber = {
        "about": "Parallel analogue mids swelling into the long notes only.",
        "synth": {
            "layers": [
                {
                    "type": "analog",
                    "analog": {
                        "kind": "ms20",
                        "cutoff": 0.44,
                        "sub": 0.13,
                        "res": 0.27,
                        "drive": 0.35,
                        "spread": 0.35,
                        "drift": 0.26,
                        "mod_amt": 0.22,
                    },
                }
            ],
            "amp": "73ms 320ms .55 145ms",
        },
    }
    ghost = {
        "about": "Three comb teeth from the bass a little over an octave up.",
        "synth": {
            "layers": [
                "tri",
                "sine ratio=1.003 level=-4dB",
                "sine ratio=2.003 level=-6dB",
                "sine ratio=4.012 level=-16dB",
            ],
            "amp": "12ms 270ms .19 151ms",
        },
    }
    ghost2 = {
        "about": "Other side of the road. Short, dry pluck into a long, slowly moving echo.",
        "synth": {
            "layers": [
                "sine",
                "tri ratio=2 level=-6dB",
                "sine ratio=3.005 level=-12dB",
                "sine ratio=5.002 level=-21dB",
            ],
            "amp": "6ms 232ms .13 103ms",
        },
    }
    tine = {
        "about": "Felt on a low tine, tremolo nudging the offbeats.",
        "synth": {
            "layers": [
                {
                    "type": "epiano",
                    "epiano": {
                        "kind": "rhodes",
                        "bark": 0.32,
                        "bell": 0.25,
                        "trem": 0.39,
                        "trem_rate": 4.13,
                        "decay": 1.17,
                        "hammer": 0.36,
                    },
                }
            ],
            "amp": "9ms 0 1 631ms",
        },
    }
    span = {
        "about": "One slow-moving partial at a time, high over the road.",
        "synth": {
            "layers": [
                "sine",
                "tri cents=-6 level=-11dB",
                "sine ratio=1.002 level=-5dB",
                "sine ratio=2.005 level=-16dB",
            ],
            "amp": "670ms 870ms .51 814ms",
        },
    }
    lip = {
        "about": "Thumb sliding across a dry drum skin.",
        "synth": {
            "layers": [
                "sine",
                "sine ratio=1.51 level=-6dB",
                "noise color=pink level=-9dB",
            ],
            "amp": "2ms 101ms 0 23ms",
        },
    }
    room = "reverb kind=room decay=980ms mix=.16"
    plate = "reverb kind=plate decay=2.41s mix=.28 predelay=14ms"
    lane(
        "line",
        finger,
        -8,
        -0.04,
        "hp cutoff=57",
        "filter kind=peak cutoff=295 q=.75 gain=-2dB",
        "lp cutoff=4200",
        "tape drive=.2 warmth=.5",
        "compressor threshold=-21dB ratio=2.3 attack=19ms release=96ms makeup=1dB",
        room,
    )
    lane("rubber", rubber, -12, 0.04, "hp cutoff=55", "lp cutoff=570")
    lane(
        "near",
        ghost,
        -8.5,
        -0.35,
        "hp cutoff=191",
        "crush bits=11 rate=18000 mix=.37",
        "delay time=1/8 feedback=.22 tone=2710 mix=.32 ping_pong=true",
        plate,
    )
    lane(
        "far",
        ghost2,
        -9,
        0.39,
        "hp cutoff=185",
        "dub kind=space time=363ms heads=3 feedback=.33 rate=.9 spring=.27 wow=.38 tone=.55 drive=.31 mix=.47",
        plate,
    )
    lane("tine", tine, -8.5, -0.18, "hp cutoff=211", "chorus rate=.39 mix=.24", plate)
    lane(
        "tape",
        tine,
        -12,
        0.2,
        "hp cutoff=161",
        "chorus rate=.37 depth=.45 mix=.52",
        "lp cutoff=1390",
        plate,
    )
    lane(
        "span",
        span,
        -14,
        0.13,
        "hp cutoff=320",
        "chorus rate=.28 depth=.45 mix=.46",
        plate,
    )
    lane(
        "bend",
        tine,
        -12,
        0.16,
        "hp cutoff=299",
        "chorus rate=.43 depth=.47 mix=.6",
        "delay time=1/8 feedback=.31 tone=2300 mix=.28 ping_pong=true",
        plate,
    )
    lane("foot", "night-bus-window-wheel", -8, 0, "hp cutoff=43")
    lane(
        "paper",
        "the-long-way-round-fold",
        -14,
        -0.1,
        "hp cutoff=300",
        "lp cutoff=7300",
        room,
    )
    lane("lip", lip, -14, 0.05, "hp cutoff=170", room)
    lane("chips", "night-bus-window-drops", -11, 0.31, "hp cutoff=1950", room)
    lane("sand", "inside-lane-sand", -8, -0.33, room)
    # A small drawbar bank, before the organ in 07. The higher partials
    # and the two fundamentals drift against one another.
    beam = {
        "about": "Two slightly displaced drawbars in a cloud of bright overtones.",
        "synth": {
            "layers": [
                "sine",
                "sine ratio=1.002 level=-7dB",
                "tri ratio=2.003 level=-14dB",
                "sine ratio=3.004 level=-12dB",
                "sine ratio=4.008 level=-16dB",
                "sine ratio=6.007 level=-24dB",
            ],
            "amp": "164ms 740ms .68 600ms",
        },
    }
    lane(
        "beam",
        beam,
        -10,
        0.08,
        "hp cutoff=305",
        "tremolo rate=4.13hz depth=.23",
        "chorus rate=.24 depth=.35 mix=.29",
        "reverb kind=hall decay=3.7s predelay=24ms mix=.34",
    )
    arc = {
        "about": "One steady flute stop. A small splash of breath inside the attack.",
        "synth": {
            "layers": [
                "sine",
                "sine ratio=2.0 level=-16dB",
                "tri ratio=3.0 level=-22dB",
                "noise color=pink level=-35dB",
            ],
            "amp": "97ms 560ms .47 436ms",
        },
    }
    lane(
        "arc",
        arc,
        -10,
        0.03,
        "hp cutoff=185",
        "crush bits=12 rate=21000 mix=.23",
        "delay time=3/16 feedback=.24 tone=2100 mix=.21 ping_pong=true",
        "reverb kind=hall decay=3.1s predelay=23ms mix=.32",
    )
    crease = {
        "about": "Finger rolled off a folded edge. A short rustle with a pitched centre, a fifth and a pair of thin octave partials.",
        "synth": {
            "layers": [
                "sine",
                "tri ratio=2.004 level=-13dB",
                "sine ratio=1.51 level=-20dB",
                "sine ratio=4.02 level=-15dB",
                {
                    "type": "noise",
                    "color": "pink",
                    "level": {
                        "value": "-48dB",
                        "mod": [{"src": "env.fold", "amount": 39}],
                    },
                },
            ],
            "amp": "13ms 314ms .15 227ms",
            "env": {"fold": "1ms 76ms 0 15ms"},
            "pitch": {"value": 0, "mod": [{"src": "env.fold", "amount": 0.28}]},
        },
    }
    lane(
        "crease",
        crease,
        -9.5,
        -0.13,
        "hp cutoff=153",
        "tape drive=.14 warmth=.48",
        "crush bits=11 rate=18000 mix=.25",
        "delay time=3/16 feedback=.17 tone=2600 mix=.21 ping_pong=true",
        room,
    )
    assert not lanes
    end = len(FORM) * 4 * 8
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
                "gain gain=6.1dB",
                "limiter ceiling=-1.8dB release=126ms",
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
    out = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).resolve().parents[3] / "songs/chirpers18-t6.yaml"
    )
    out.write_text(json.dumps(build(), indent=2) + "\n")
