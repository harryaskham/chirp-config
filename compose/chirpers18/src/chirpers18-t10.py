"""Green Again, for a column of air and two hands on a guitar.

The last D of track nine becomes the hinge of the first track, turned
upside down and stretched. The wind changes hands with the delayed line.
The bass has a long walk home; keep time even when it hesitates.
"""

import json
import sys
from collections import defaultdict
from pathlib import Path

BPM = 108
Q = 96
BLOCK = Q * 16
KEYS = ("C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B")


def pitch(n):
    if isinstance(n, tuple):
        return ",".join(map(pitch, n))
    return KEYS[n % 12] + str(n // 12 - 1)


# The first two bars. D B C G, the exact inversion of A C B E.
TURN = ((0, 62), (12, 59), (18, 60), (28, 55))
# Root, moving thumb, pair inside the chord, upper note.
VOICING = {
    "D": (38, 45, (52, 55), 62),
    "C": (36, 43, (50, 52), 59),
    "B": (35, 42, (50, 57), 62),
    "A": (33, 40, (48, 55), 59),
    "G": (43, 50, (54, 57), 59),
    "F": (42, 49, (52, 57), 62),
    "E": (40, 47, (50, 55), 59),
    "d": (38, 45, (53, 57), 60),
    "f": (41, 48, (52, 57), 60),
    "a": (33, 40, (49, 54), 59),
    "c": (37, 44, (52, 57), 61),
    "e": (40, 47, (50, 56), 59),
}
# One continuous 96-bar descent and ascent. No second verse. Phrases
# answer in the holes between repetitions of the signal. Last number
# is the sixteenth distance to the digital reply.
ROUTE = (
    (
        "crossing",
        0.72,
        (
            ("DG", (57, 59, 62), 10),
            ("CA", (60, 59, 55, 52), 10),
            ("BE", (54, 55, 59), 9),
            ("AD", (57, 60, 59, 57), 9),
        ),
    ),
    (
        "slope",
        0.82,
        (
            ("GF", (59, 57, 54, 52), 8),
            ("ED", (55, 57, 60, 62), 8),
            ("CB", (62, 64, 62, 59), 7),
            ("AE", (57, 55, 52), 7),
        ),
    ),
    (
        "steps",
        0.86,
        (
            ("DC", (55, 59, 60, 64), 6),
            ("BA", (64, 62, 59, 57), 6),
            ("GF", (57, 59, 62, 64), 5),
            ("Ee", (64, 62, 59, 56), 5),
        ),
    ),
    (
        "sky",
        0.93,
        (
            ("Ad", (57, 60, 62, 65), 4),
            ("fC", (64, 67, 64, 62), 4),
            ("dA", (60, 62, 64, 69), 3),
            ("fG", (67, 64, 62), 3),
        ),
    ),
    (
        "home",
        0.98,
        (
            ("CD", (64, 62, 60, 57), 4),
            ("EB", (55, 57, 59, 62), 5),
            ("CF", (64, 67, 64, 62), 6),
            ("GE", (59, 57, 55), 7),
        ),
    ),
    (
        "green",
        0.82,
        (
            ("Dc", (57, 59, 61, 64), 6),
            ("BA", (62, 60, 59, 57), 4),
            ("De", (57, 56, 52), 2),
            ("AA", (52, 57), 0),
        ),
    ),
)


def arrange():
    lanes = defaultdict(list)
    offset = 0
    for section, weight, phrases in ROUTE:
        for j, (changes, tune, distance) in enumerate(phrases):

            def put(name, t, n, d, v, drag=0, *, offset=offset, weight=weight):
                # Touches are written in ticks. No clock drift over the long line.
                at = offset + 24 * t + (0, 6, 0, 7)[t % 4] + drag
                assert offset <= at < offset + BLOCK and 0 < v * weight <= 1
                lanes[name].append((at, pitch(n), round(24 * d), round(v * weight, 3)))

            i = offset // BLOCK
            bright = section in ("sky", "home")
            last = i == 23
            tail = section == "green"
            # Let the pocket widen from the inside: keep a soft heel,
            # but let the frets take the backbeat away from the brush.
            floatbar = 11 <= i <= 14
            # Leave the two hands alone when they meet. In the preceding
            # eight beats the bass gets up from the floor and stops. Bring
            # it back under the high A with a pickup into the beat.
            alone = 12 <= i <= 14
            # The hand from Inside Lane turns the signal right side up
            # again. Three beats, then a beat and a half, then two and a
            # half; come in earlier until the two hands meet, then slip back.
            # In the space above that last E let the answering line change.
            openhand = 5 <= i <= 19
            if openhand:
                catch = (30, 30, 28, 26, 22, 18, 12, 6, 0, 6, 12, 18, 24, 30, 32)[i - 5]
                for k, (t, n) in enumerate(
                    zip((0, 12, 18, 28), (57, 60, 59, 64), strict=True)
                ):
                    if i < 8 and k < 8 - i or i >= 17 and k > 19 - i:
                        continue
                    duration = (10, 5, 8, 11)[k]
                    if 11 <= i <= 15:
                        duration += 2
                    # Palm it off before the wind replies. Let the one
                    # place the two hands meet keep its full weight.
                    open_note = 11 <= i <= 14
                    pull = (
                        0.69,
                        0.72,
                        0.79,
                        0.82,
                        0.88,
                        0.94,
                        1,
                        1,
                        1,
                        1,
                        0.89,
                        0.79,
                        0.72,
                        0.63,
                        0.58,
                    )[i - 5]
                    put(
                        "box",
                        t + catch,
                        n,
                        duration if open_note else min(duration, 5.6),
                        pull * (0.78, 0.65, 0.73, 0.84)[k],
                        3,
                    )
                    # Light misses the original by an eighth. First E,
                    # then the A; the digital copy carries it up one octave.
                    if (k == 3 or 9 <= i <= 17 and k == 0) and t + catch < 61:
                        put(
                            "glow",
                            t + catch + 2,
                            n + 12,
                            6,
                            0.5 if floatbar else 0.33,
                            2,
                        )
            # B C in the falling tune, C B in the rising one. Join the two
            # inner intervals as a four-note rocking motion in the answer.
            # It moves in dotted quarters against the heel. Exchange the
            # keys and their touched octave on the far side of the crossing.
            rocker = 3 <= i <= 21 and i != 13
            # Fold the two Cs together. Tighten the space between the
            # upper and lower pair by an eighth at a time. Let the low
            # notes keep time, even when the hands change places.
            squeeze = {
                6: 2,
                7: 4,
                8: 6,
                9: 6,
                10: 6,
                11: 6,
                15: 6,
                16: 6,
                17: 4,
                18: 2,
            }.get(i, 0)
            if rocker:
                for k, n in enumerate((59, 60, 60, 59)):
                    if i in (3, 4, 12, 14, 20, 21) and k // 2 != int(i >= 14):
                        continue
                    # Three sixteenths from Green on: the pulse of Inside Lane.
                    at = 36 + k * (3 if tail else 6)
                    high = (k >= 2) != (i >= 14)
                    level = (0.82, 0.65, 0.72, 0.61)[k]
                    if i in (3, 12, 14, 21):
                        level *= 0.76
                    if high:
                        at += squeeze if i >= 14 else -squeeze
                        put("tip", at, n + 12, 2.6 if tail else 4.2, level, 3)
                    else:
                        put("rock", at, n, 2.8 if tail else 5.4, level, 3)
            # Thread from 09. Hold the last D back until the second
            # time round. Now use the two outside notes to frame the
            # moving pair on the keys. Leave the corners open in turn.
            if i == 1:
                put("hem", 0, 62, 9, 0.53, 2)
            # D B C G on the way in. Close both ends at the first
            # octave and again two turns later. A C B E on the way out.
            if i in (3, 5, 7, 8, 10):
                put("hem", 30, 62, 4.4, 0.68, 3)
            if i in (4, 6, 8, 9, 10):
                put("hem", 48, 55, 6 if squeeze else 5.5, 0.74, 3)
            if 15 <= i <= 21:
                step = 3 if tail else 6
                if i in (15, 16, 18, 20, 21):
                    put("hem", 36 + step, 57, step * 0.73, 0.71, 3)
                if i in (16, 17, 19, 20, 21):
                    put("hem", 36 + 4 * step, 64, 3.4 if not tail else 7, 0.64, 3)
            # One breath. Short B, then the glass takes C all the way
            # to G without an intervening echo. On the slope just join
            # the two notes. Hold G longer as the two Cs come together.
            long = i in (4, 6, 7, 8, 9, 10, 11, 15, 16, 17, 18, 19)
            # The signal moves from lip to glass. In the turn before home
            # the reflection itself carries the tune while the player breathes.
            for k, (t, n) in enumerate(TURN):
                d = (9.3, 4, 8.6, 5.2)[k]
                v = (0.78, 0.64, 0.81, 0.66)[k]
                if last and k == 3:
                    n = 57
                if long:
                    if k == 1:
                        d = 2.7
                    if k == 2:
                        d = 10
                    if k == 3:
                        d = 8 if squeeze else 6.5
                if i in (12, 13, 14, 15):
                    put("vessel", t, n + 12, d, v, 2)
                    if i == 15 or i == 12 and k in (0, 3):
                        put("wire", t, n, d * 0.65, 0.52 if floatbar else 0.65, 1)
                elif 8 <= i <= 11:
                    put("wire", t, n, d * 0.76, v, 1)
                    put("vessel", t, n, d, 0.72, 3)
                else:
                    put("wind", t, n, d if not tail else d * 0.69, v, (0, 3, 5, 1)[k])
                    if bright or i in (5, 7):
                        put("vessel", t, n + 12, d * 0.67, 0.52, 3)
                if (
                    distance
                    and i != 13
                    and not (11 <= i <= 15 and k in (0, 3))
                    and not (long and k in (2, 3))
                ):
                    put(
                        "print",
                        t + distance,
                        n + (12 if i < 12 or i >= 16 else 0),
                        d * 0.67,
                        0.50 if i < 4 else 0.81 if floatbar else 0.67,
                        2,
                    )
                if i >= 20:
                    put(
                        "spark",
                        t // 2,
                        (69, 72, 71, 76)[k],
                        2.1,
                        0.44 if not last else 0.30,
                        2,
                    )
            # The handoff: 24 answers to one question, not 24
            # entrances of a new instrument. Do not let the echoes crowd it.
            times = (
                (36, 43, 50, 57)
                if len(tune) == 4
                else (36, 46, 54)
                if len(tune) == 3
                else (34, 48)
            )
            # Answer in one long arc instead of separate pairs. After
            # the Cs ring together let the inner note pass straight
            # through their octave. Join adjacent pitches with their
            # release, not a slide. The plucked voice reaches forward
            # while the pipe dies away, then pass the line back.
            if i in (4, 6, 8, 9, 10, 11, 15, 16, 17, 18, 19, 20, 21):
                # How many sounds can we carry on one exhalation?
                span = (
                    2,
                    2,
                    2,
                    3,
                    3,
                    4,
                    4,
                    4,
                    3,
                    3,
                    0,
                    3,
                    3,
                    4,
                    4,
                    3,
                    3,
                    2,
                    2,
                    2,
                )[i - 3]
                line = [
                    (t, n)
                    for k, (t, n) in enumerate(zip(times, tune, strict=True))
                    if k != 1 or not 11 <= i <= 15
                ]
                if 8 <= i <= 10:
                    # As the octaves meet on 42, let their ring last;
                    # the lip enters on the far side of the rocking Cs.
                    line = [(t, n) for t, n in line if t != 43]
                for k, (t, n) in enumerate(line):
                    if i == 11:
                        # Don't carry the column of air all the way to
                        # the clearing. Let the last G sharp fall short.
                        d = (8, 5, 3)[k]
                    elif k < span - 1 and k + 1 < len(line):
                        d = line[k + 1][0] - t
                    else:
                        d = 4.7 if k + 1 < len(line) else (6 if i < 19 else 4)
                    # Alternate the source of the last note of the line,
                    # rather than lighting up every string at once.
                    if i in (5, 7, 16, 18, 21) and k == 0:
                        voice = "wire"
                    elif k == len(line) - 1:
                        voice = "wire" if i in (9, 11, 15, 17, 19) else "vessel"
                    elif i in (8, 10, 12, 14, 16) and k == 1:
                        voice = "vessel"
                    else:
                        voice = "wind"
                    put(
                        voice,
                        t,
                        n,
                        d,
                        (0.67, 0.61, 0.70, 0.62)[k],
                        {"wire": 1, "vessel": 2, "wind": 3}[voice],
                    )
            else:
                # Between breaths, bring back the short picked replies.
                # Keep the opening, the bare crossing and its two flanks.
                for k, (t, n) in enumerate(zip(times, tune, strict=True)):
                    if 12 <= i <= 14 and k == 1:
                        continue
                    d = (5.1, 4.3, 5.8, 4.2)[k] if len(tune) == 4 else (7, 4, 6)[k]
                    if last:
                        d = 10
                    v = (0.71, 0.59, 0.74, 0.62)[k]
                    if i in (0, 2, 5, 7, 23):
                        put("wire", t, n, d, v * (0.87 if i == 7 else 1), 1)
                    else:
                        put("wind", t, n, d, v, 3)
                    if k == len(tune) - 1 and not last:
                        put("vessel", t, n, d, 0.59, 2)
            # Pass the upper E back to the delay on 01. Leave the A below it.
            if last:
                put("print", 42, 76, 4, 0.45, 2)
                put("print", 49, 69, 6, 0.38, 2)
            # Bass walks down the long way.
            for h, ch in enumerate(changes):
                root, fifth, (third, seventh), top = VOICING[ch]
                t = h * 32
                if alone:
                    if (i, h) in ((12, 0), (14, 1)):
                        put("thumb", t, root, 12, 0.66, 3)
                        put("heel", t, root, 4, 0.58)
                    elif i == 12:
                        put("thumb", t, root + 12, 11, 0.54, 3)
                    if i == 13:
                        if h:
                            put("body", t, (third + 12, seventh + 12), 20, 0.46, 2)
                        continue
                    put("wood", t + 24, third + 12, 4, 0.46, 3)
                    if i == 14:
                        put("fret", t + 7, fifth + 12, 2, 0.4, 1)
                        put("fret", t + 23, fifth + 12, 2, 0.4, 1)
                        if h:
                            put("brush", t + 8, seventh, 3, 0.53, 3)
                            put("brush", t + 24, third, 3, 0.59, 3)
                    continue
                put(
                    "body",
                    t,
                    (
                        seventh
                        if i in (3, 5, 7, 8, 10, 15, 16, 18, 20, 21)
                        else (seventh, top)
                    )
                    if rocker and h
                    else (third, seventh, top),
                    17 if not last else 24,
                    0.77 if i == 0 else 0.49 if floatbar else 0.66,
                    2,
                )
                # Home beat. Let the low guitar take the step from
                # the shoe. First hold across the little kick. In the
                # reply move the fifth back towards that kick, until
                # there's only one touch. Keep the first D as it was.
                reaching = 3 <= i <= 10 and (h or i >= 7)
                walking = 15 <= i <= 21
                put(
                    "thumb",
                    t,
                    root,
                    18 if last or floatbar else 13.5 if reaching else 11,
                    0.56
                    if last and h
                    else 0.71
                    if floatbar
                    else 0.74
                    if 8 <= i <= 18
                    else 0.74
                    if not i and not h
                    else 0.81,
                    3,
                )
                if floatbar:
                    put("thumb", t + 23, fifth, 7, 0.44, 1)
                elif reaching:
                    put("thumb", t + 14, fifth, 8.5, 0.51, 2)
                    # Leave a breath before the two tunes squeeze
                    # together. Leave the last nail taps exposed.
                    put(
                        "thumb", t + 23, root, 5 if i in (7, 10) and h else 7.5, 0.58, 2
                    )
                elif walking:
                    # Borrow the bass turn at the end of 09. Reveal it
                    # in pieces, fifth and root first, then a step
                    # in between. Pick it in threes like the rocking
                    # keys. Only G gets to say the whole thing.
                    fourth = fifth - 2
                    count = ((1, 1), (1, 2), (2, 1), (2, 2), (4, 1), (2, 2), (2, 1))[
                        i - 15
                    ][h]
                    if count == 4:
                        assert ch == "G"
                        for k, n in enumerate((fifth, fourth, 47, 45)):
                            put(
                                "thumb",
                                t + 12 + k * 3,
                                n,
                                2.65,
                                (0.55, 0.44, 0.47, 0.45)[k],
                                2,
                            )
                        put("thumb", t + 24, root, 6, 0.59, 2)
                    elif count == 2:
                        # The heel used to touch down on 22. Move
                        # through it a sixteenth at a time, then
                        # give the space back to the quiet upbeats.
                        home = {16: 23, 17: 22, 18: 21, 20: 21, 21: 23}[i]
                        put("thumb", t + home - 6, fifth, 2.65, 0.55, 2)
                        put("thumb", t + home - 3, fourth, 2.5, 0.46, 2)
                        put("thumb", t + home, root, 7, 0.56, 2)
                    else:
                        put("thumb", t + 13, fifth, 9, 0.53, 2)
                        put("thumb", t + 23, root, 6, 0.59, 2)
                elif not last:
                    put("thumb", t + 14, fifth, 5, 0.55, 2)
                    put("thumb", t + 23, root, 6, 0.62, 2)
                if not (i == 0 and not h):
                    if not (rocker and h):
                        put("wood", t + 6, third, 4, 0.62, 3)
                    if not openhand or not floatbar and not h:
                        put("wood", t + 12, seventh, 5, 0.68, 3)
                    if not last and not (h and rocker):
                        put("wood", t + 21, top, 4, 0.52, 1)
                    if (bright and not floatbar and not h) or i in (5, 6, 9, 10):
                        put("wood", t + 26, seventh, 4, 0.48, 4)
                        put("wood", t + 29, third, 2, 0.42, 3)
                if not last and (i > 1 or h):
                    put("heel", t, root, 4, 0.72, 0)
                    if 3 <= i <= 20 and not floatbar and not walking:
                        put("heel", t + 13, root, 3, 0.37 if reaching else 0.48, 0)
                    if bright and not floatbar and not h and i in (15, 16):
                        put("heel", t + 22, root, 2, 0.39, 0)
                if 1 <= i <= 22:
                    if not floatbar or (i == 14 and h):
                        put("brush", t + 8, seventh, 3, 0.60, 3)
                    if not floatbar or i in (11, 14):
                        put(
                            "brush",
                            t + 24,
                            third,
                            3,
                            (0.67 if h else 0.53) * (0.85 if openhand else 1),
                            3,
                        )
                    if floatbar:
                        put("wood", t + 24, third + 12, 4, 0.48, 3)
                    for u in (2, 7, 11, 18, 23, 27, 30):
                        if u in (11, 27) and i < 6:
                            continue
                        if floatbar and u in (2, 11, 18, 27, 30):
                            continue
                        # Clear the little flurry on the off beats under
                        # the long answers. Just the two late ticks left.
                        if h and 15 <= i <= 21 and u not in (7, 23):
                            continue
                        if tail and u % 2 == 0:
                            continue
                        # Let the nail announce the fifth, don't
                        # double its answer. One tick after the bass
                        # has landed brings the beat back round.
                        if reaching and u in (18, 23) and not (h and i in (5, 6, 10)):
                            continue
                        if (
                            walking
                            and u in (18, 23)
                            and not (u == 23 and i in (17, 18, 20))
                        ):
                            continue
                        put("fret", t + u, fifth + 12, 1.9, 0.47 if u % 2 else 0.32, 1)
                if i in (0, 1, 2, 3, 8, 9, 10, 11, 15, 19, 22, 23):
                    put("air", t, top, 20 if not last else 24, 0.73, 4)
                if 4 <= i <= 19 and not floatbar and not h:
                    put("wash", t + 16, (third + 12, seventh + 12), 12, 0.58, 3)
            offset += BLOCK
    # After you. Let the reflection step out of time with its source.
    # First shorten its wait to the length of one breath. When the
    # glass comes in, hang on the lifted key until the next goes down.
    # Let the little B go before the C, even where their octaves cross.
    shadow = []
    for at, n, d, v in lanes["print"]:
        i, t = divmod(at, BLOCK)
        if 4 <= i <= 19:
            if n == "D5":
                t = 226 if 8 <= i <= 10 else 223
                d = 289 - t if 8 <= i <= 10 else 291 - t
            elif n in ("B3", "B4"):
                if i in (5, 12, 14):
                    t = 386 if i != 5 else 387
                else:
                    t = 355 if 12 <= i <= 15 else 356
                # Leave a fraction of the wait in the glass. On
                # the far bank keep only the upstairs B.
                if i == 15:
                    continue
                if 8 <= i <= 14:
                    d = 423 - t
                elif i in (5, 7, 16, 17, 18, 19):
                    d = 435 - t
                else:
                    d = 437 - t
                if i in (5, 6, 16):
                    v *= 0.83
            elif n in ("C4", "C5"):
                if i >= 12:
                    continue  # Let the octave ring on its own over B.
                t, d = 643, 30
        shadow.append((i * BLOCK + t, n, d, v))
    # Pick up the four pitches of Inside Lane, starting with its
    # last note. Bring them through in threes over the long answer.
    # Leave the crossing bare. The quick lights take over at the end.
    for i, count in enumerate(
        (0, 0, 0, 0, 1, 1, 2, 2, 3, 4, 4, 2, 0, 0, 0, 1, 2, 3, 4, 4)
    ):
        for k, n in enumerate(("A4", "C5", "B4", "E5")):
            if k < 4 - count:
                continue
            t = 888 + k * 144
            # Trade the middle steps with the rocking keys. The
            # upper key takes B, then C. On the way home wait
            # for it to come off C before answering on B.
            if k == 2 and i in (6, 8, 16):
                continue
            if k == 1 and i in (9, 17):
                continue
            if k == 2 and i == 17:
                t += 48
            length = 96 if k != 3 else 126
            if k == 2 and i in (9, 10, 11):
                # Lift the little struck note where the glassy
                # answer can say it in full.
                lanes["tip"] = [q for q in lanes["tip"] if q[0] != i * BLOCK + 1155]
            if k == 3 and i in (7, 8, 9):
                length = 64
            shadow.append((i * BLOCK + t, n, length, (0.50, 0.46, 0.41, 0.45)[k]))
    lanes["print"] = sorted(shadow)

    # Cross hands. In the middle two steps of the new tune,
    # change hands without moving a single onset. Take the first
    # B on glass, C next time; then try both. Leave the little
    # harmonic in front of the glass, not sounding through it.
    def pass_note(i, at, source, target, key, level):
        t = i * BLOCK + at
        group = lanes[source]
        j = next(j for j, q in enumerate(group) if q[0] == t)
        _, note, length, _ = group.pop(j)
        assert key == note
        lanes[target].append((t, key, length, level))
        for j, (before, n, d, v) in enumerate(lanes["tip"]):
            if n == key and before < t < before + d:
                lanes["tip"][j] = (before, n, t - before, v)

    for i in (7, 9, 10, 11, 17, 18, 19):
        pass_note(i, 1224 if i == 17 else 1176, "print", "spark", "B4", 0.40)
    for i in (8, 10, 18, 19):
        pass_note(i, 1032, "print", "spark", "C5", 0.43)
    # Twice the glass arrives first. Let the finger stop it
    # as it touches down. Cross once on B and once on C.
    for j, (t, n, d, v) in enumerate(lanes["spark"]):
        if t in (7 * BLOCK + 1176, 18 * BLOCK + 1032):
            lanes["spark"][j] = (t, n, 27, v)

    # Send the answer back. C on the string, then both, then
    # B alone. Keep the outside notes on glass. Leave just
    # the little breath inside those last two pieces of light.
    for i in (20, 21):
        pass_note(i, 146, "spark", "tip", "C5", 0.49)
    for i in (21, 22):
        pass_note(i, 224, "spark", "tip", "B4", 0.46)
    pass_note(23, 146, "spark", "print", "C5", 0.38)
    pass_note(23, 224, "spark", "print", "B4", 0.34)

    # After the flash. Catch the note in the middle of the
    # breath, not at the attack. First wait until the high
    # note is quite finished. Take it a little earlier each
    # time until only the front is left to the copy.
    def carry(i, part, at, key, lift, end, level):
        t = i * BLOCK
        j = next(j for j, q in enumerate(lanes[part]) if q[0] == t + at)
        _, n, d, v = lanes[part][j]
        assert n == key and at < lift <= at + d <= end
        lanes[part][j] = (t + at, n, lift - at, v)
        # Let C fall into the register of the low breath.
        # Bring B back up so that the guitar and the held
        # B below it have room to answer. Send the first
        # little C across at pitch before showing the drop.
        if n == "C5" and (i > 20 or at > 146):
            n = "C4"
        lanes["vessel"].append((t + lift, n, end - lift, level))

    # A C B E. Leave the two outside notes to the glass.
    # The B falls into the low breath as it comes in.
    for i, hand, span in (
        (20, ("tip", "spark"), 50),
        (21, ("tip", "tip"), 42),
        (22, ("spark", "tip"), 34),
        (23, ("print", "print"), 26),
    ):
        touch = (0.34, 0.42, 0.45, 0.36)[i - 20]
        carry(i, hand[0], 146, "C5", 146 + span, 224, touch)
        carry(i, hand[1], 224, "B4", 224 + span, 291, 0.31)

    # The longer copy of C walks towards us in three steps.
    # Catch it later in the bar at first. The last one meets
    # the end of the lower C exactly.
    for i, first, at in ((20, 578, 692), (21, 530, 620), (22, 482, 579)):
        carry(i, "print", first, "C5", at, first + 138, 0.45)

    # Take the finger off the last low E just as the high one
    # comes through. Leave the final A ringing into the opener.
    low = max(t for t, n, _, _ in lanes["wire"] if n == "E3")
    high = max(t for t, n, _, _ in lanes["print"] if n == "E5")
    for j, (t, n, d, v) in enumerate(lanes["wire"]):
        if t == low:
            assert n == "E3" and 0 < high - t < d
            lanes["wire"][j] = (t, n, high - t, v)
            break
    # Two clicks. Hold the little D inside the chord until the
    # second click and let the thread take it there. On the way
    # back hold it until the other hand takes the same D.
    wood = lanes["wood"]
    for j, (t, n, _, v) in enumerate(wood):
        if n != "D4":
            continue
        if t // BLOCK == 8:
            catch = sorted(a for a, k, *_ in lanes["fret"] if a > t and k == "A3")[1]
            i = next(i for i, (a, k, *_) in enumerate(lanes["hem"]) if a > t and k == n)
            a, _, length, level = lanes["hem"][i]
            lanes["hem"][i] = (catch, n, a + length - catch, level)
            wood[j] = (t, n, catch - t, v)
        elif t // BLOCK == 11 and t > 12 * BLOCK - 2 * Q:
            lift = min(a for a, key, *_ in lanes["wire"] if a > t and key == n)
            wood[j] = (t, n, lift - t, v)

    # Hand to hand. Let the low A go as the guitar takes it
    # two octaves up. Leave the middle one to the thread.
    bass = lanes["thumb"]
    for start, duration, level, hand, at in (
        (15153, 180, 0.499, "wire", 15199),
        (33027, 264, 0.664, "hem", 33202),
        (36099, 432, 0.459, "wire", 36481),
    ):
        (j,) = (j for j, row in enumerate(bass) if row[0] == start)
        assert bass[j] == (start, "A1", duration, level)
        (catch,) = (t for t, k, _, _ in lanes[hand] if k == "A3" and t == at)
        assert start < catch < start + duration
        bass[j] = (start, "A1", catch - start, level)

    return lanes, offset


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


def build():
    music, end = arrange()
    tracks = []

    def lane(name, patch, db, pan, *fx):
        tracks.append(
            {
                "name": name,
                "patch": patch,
                "pan": pan,
                "gain": f"{db}dB",
                "seed": 181060 + len(tracks),
                "score": score(music.pop(name), end),
                "fx": list(fx),
            }
        )

    wind = {
        "about": "Loose lip, soft pressure and two rising breaths.",
        "synth": {
            "layers": [
                {
                    "type": "wind",
                    "exciter": "lips",
                    "pressure": {
                        "value": 0.39,
                        "mod": [
                            {"src": "vel", "amount": 0.21},
                            {"src": "env.air", "amount": 0.16},
                        ],
                    },
                    "breath": 0.23,
                    "bright": 0.34,
                },
                {"wave": "sine", "cents": 4, "level": "-14dB"},
            ],
            "env": {"air": "176ms 532ms .34 188ms", "fall": "1ms 110ms 0 55ms"},
            "pitch": {"value": 0, "mod": [{"src": "env.fall", "amount": -0.13}]},
            "amp": "62ms 482ms .73 177ms",
        },
    }
    glass = {
        "about": "Quiet singing glass pipe, onset under the brass.",
        "synth": {
            "layers": [
                {
                    "type": "glassharp",
                    "glassharp": {
                        "kind": "pyrophone",
                        "touch": 0.53,
                        "shimmer": 0.48,
                        "damp": 0.34,
                        "vessel": 0.68,
                        "hall": 0.28,
                        "spread": 0.63,
                    },
                }
            ],
            "amp": "122ms 240ms .73 331ms",
        },
    }
    nylon = {
        "about": "Fingers beside the bridge on a small nylon guitar, lightly stopped.",
        "synth": {
            "layers": [
                {
                    "type": "guitar",
                    "guitar": {
                        "kind": "nylon",
                        "pick_pos": 0.35,
                        "palm": 0.24,
                        "pickup": 0.32,
                        # Open string. Let the nylon meet the pipe
                        # on the written note, without pulling it flat.
                        "bend": 0.50,
                        "fret": 0.37,
                        "body": 0.77,
                        "decay": 1.16,
                    },
                },
                {"wave": "triangle", "level": "-12dB"},
            ],
            "amp": "6ms 348ms .55 314ms",
        },
    }
    shadow = {
        "about": "A fractional copy of the breath with a wavering upper edge.",
        "synth": {
            "layers": [
                "sine",
                "tri ratio=2.005 level=-11dB",
                "sine ratio=3.013 level=-18dB",
                "noise color=pink level=-31dB",
            ],
            "amp": "48ms 310ms .11 377ms",
        },
    }
    body = {
        "about": "A cluster played with the left thumb resting against the bridge.",
        "synth": {
            "layers": [
                {
                    "type": "harp",
                    "harp": {
                        "kind": "celtic",
                        "position": 0.68,
                        "damp": 0.29,
                        "symp": 0.64,
                        "body": 0.77,
                        "flesh": 0.66,
                        "decay": 1.52,
                    },
                },
                "tri level=-14dB",
            ],
            "amp": "20ms 510ms .44 470ms",
        },
    }
    heel = {
        "about": "The foot against the floorboards.",
        "synth": {
            "layers": [
                "sine ratio=.86",
                "tri ratio=1.73 level=-12dB",
                "noise color=brown level=-22dB",
            ],
            "pitch": {"value": 0, "mod": [{"src": "env.down", "amount": 10}]},
            "env": {"down": "1ms 57ms 0 16ms"},
            "amp": "5ms 194ms 0 51ms",
        },
    }
    brush = {
        "about": "Brush backwards across a slack head.",
        "synth": {
            "layers": [
                "noise color=pink",
                "sine ratio=.76 level=-12dB",
                "tri ratio=1.5 level=-16dB",
            ],
            "amp": "22ms 120ms 0 39ms",
        },
    }
    fret = {
        "about": "The end of the string slides under the nail.",
        "synth": {
            "layers": [
                "noise color=pink",
                "noise level=-8dB",
                "sine ratio=6.12 level=-17dB",
            ],
            "amp": "8ms 64ms 0 27ms",
        },
    }
    room = "reverb kind=room decay=1.46s mix=.19 predelay=11ms"
    sky = "reverb kind=hall decay=2.65s mix=.34 predelay=20ms"
    lane(
        "wind",
        wind,
        -12,
        -0.04,
        "hp cutoff=133",
        "lp cutoff=4600",
        "filter kind=peak cutoff=640 q=.93 gain=-3.5dB",
        "tape warmth=.54 drive=.12",
        sky,
    )
    lane(
        "vessel",
        glass,
        -14,
        0.12,
        "hp cutoff=175",
        "lp cutoff=3900",
        "chorus rate=.22 depth=.26 mix=.18",
        sky,
    )
    lane("wire", nylon, -7, -0.11, "hp cutoff=154", "tape warmth=.54 drive=.17", room)
    lane(
        "print",
        shadow,
        -13,
        0.26,
        "hp cutoff=220",
        "crush bits=10 rate=16400 mix=.51",
        "diffuser kind=palme decay=1.75s bright=.47 spread=.68 mix=.33",
        sky,
    )
    lane("body", body, -13, 0.08, "hp cutoff=116", "lp cutoff=3800", room)
    lane("wood", nylon, -13, 0.16, "hp cutoff=168", "lp cutoff=4900", room)
    lane("thumb", "double-yellow-line-v10", -11, 0, "hp cutoff=37", "lp cutoff=872")
    lane("heel", heel, -11, 0, "hp cutoff=38", "lp cutoff=381")
    lane("brush", brush, -14, -0.15, "hp cutoff=193", "lp cutoff=5700", room)
    lane("fret", fret, -13, 0.25, "hp cutoff=1920", "lp cutoff=10200", room)
    lane("air", "harp-aeolian", -15, -0.18, "hp cutoff=190", "lp cutoff=3410")
    lane(
        "wash",
        glass,
        -19,
        -0.24,
        "hp cutoff=260",
        "granular kind=octave size=.48 spread=.61 density=.77 feedback=.29 mix=.82",
        sky,
    )
    lane("spark", "inside-lane-light", -15, 0, "hp cutoff=300", room)
    lane(
        "box",
        "jazz-box layers.0.soft=0.68 layers.0.buzz=0.01",
        -12.4,
        0.31,
        "hp cutoff=157",
        "lp cutoff=2940",
        "tape drive=.19 warmth=.5",
        sky,
    )
    lane(
        "glow",
        "inside-lane-light",
        -14,
        -0.27,
        "hp cutoff=265",
        "crush bits=11 rate=17000 mix=.29",
        "delay time=3/16 feedback=.22 tone=2700 mix=.21 ping_pong=true",
        sky,
    )
    lane(
        "rock",
        "loose-change-wool",
        -8,
        -0.12,
        "hp cutoff=162",
        "lp cutoff=2520",
        "tape drive=.16 warmth=.58",
        room,
    )
    lane(
        "tip",
        "loose-change-node",
        -13,
        0.15,
        "hp cutoff=320",
        "lp cutoff=3160",
        "crush bits=11 rate=16000 mix=.25",
        sky,
    )
    lane(
        "hem",
        "last-light-on-the-estate-thread",
        -14,
        -0.06,
        "hp cutoff=160",
        "tape drive=.13 warmth=.5",
        sky,
    )
    assert not music
    b = end / Q
    return {
        "meta": {
            "artist": "chirpers",
            "year": 2026,
            "album": "Swifts at the Lights",
            "track": 10,
            "title": "Green Again",
        },
        "about": "A column of air and a singing glass pipe. Inside Lane turns upside down and takes twice as long. The reflection catches up with the tune just before the lights change.",
        "tempo": BPM,
        "tail": "0s",
        "ceiling": "-1.4dB",
        "event_stable": True,
        "tracks": tracks,
        "master": {
            "auto": {
                "rise": {"points": [["0b", 0], ["5b", 0], ["16b", 0.88], ["23b", 1]]},
                "arc": {
                    "points": [
                        ["0b", 0],
                        ["60b", 0],
                        ["129b", 0.56],
                        ["171b", 0.56],
                        ["190b", 0.36],
                        ["240b", 0.29],
                        ["263b", 0.59],
                        ["310b", 0.63],
                        ["336b", 0.17],
                        ["367b", 0.25],
                        ["376b", 1],
                    ]
                },
                "land": {
                    "points": [
                        ["0b", 0],
                        [f"{b - 1.36}b", 0],
                        [f"{b - 0.57}b", 0.08],
                        [f"{b - 0.24}b", 0.27],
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
                        "value": "6.8dB",
                        "mod": [{"src": "auto.rise", "amount": 5.1}],
                    },
                },
                {
                    "type": "gain",
                    "gain": {
                        "value": "0dB",
                        "mod": [{"src": "auto.arc", "amount": -3.6}],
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
        else Path(__file__).resolve().parents[3] / "songs/chirpers18-t10.yaml"
    )
    path.write_text(json.dumps(build(), indent=2) + "\n")
