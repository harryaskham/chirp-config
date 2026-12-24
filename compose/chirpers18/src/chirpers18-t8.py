"""Loose Change. A chorus for the bits that come loose inside an upright.

96 bpm. Let the little skipping note land on different materials on the
way down. No cymbals: every tick is made out of the five notes of the tune.
"""

import json
import sys
from collections import defaultdict
from pathlib import Path

Q = 96
BPM = 96
TURN = Q * 16
NAMES = ("C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B")


def pitch(n):
    if isinstance(n, tuple):
        return ",".join(map(pitch, n))
    return NAMES[n % 12] + str(n // 12 - 1)


# Start Towpath's ribbon on its second note. Shorten its tail into a skip
# back to the thumb. The last C steps down to a low Bb on the alternate pass.
CHANGE = (
    (0, 63, 6, 0.82),
    (7, 67, 2, 0.76),
    (10, 65, 7, 0.68),
    (18, 62, 3, 0.59),
    (21, 60, 9, 0.73),
)
# Each ten seconds the same five keys come to rest over a different pair.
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
# First half, answer; two letter pairs repeated with changing surfaces.
FORM = (
    ("copper", ("ec", "ea"), (0.63, 0.70)),
    ("pocket", ("ec", "ab", "ec"), (0.76, 0.79, 0.83)),
    ("roll", ("ca", "fe", "ab"), (0.86, 0.89, 0.86)),
    ("lining", ("cg", "af", "gb"), (0.72, 0.69, 0.73)),
    ("spill", ("ea", "cg", "df"), (0.81, 0.88, 0.94)),
    ("silver", ("ca", "fe", "ab"), (1, 0.95, 0.90)),
    ("counter", ("ec", "ea", "eg"), (0.80, 0.73, 0.65)),
)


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


def arrange():
    lanes = defaultdict(list)
    start = 0
    for sec, cycles, levels in FORM:
        for j, (pair, power) in enumerate(zip(cycles, levels, strict=True)):

            def put(lane, t, n, d, v, lag=0, *, power=power, start=start):
                pos = start + t * 24 + (0, 6, 0, 7)[t % 4] + lag
                assert start <= pos < start + TURN and 0 < v * power <= 1
                lanes[lane].append((pos, pitch(n), round(d * 24), round(power * v, 3)))

            exposed = sec == "copper"
            final = sec == "counter" and j == 2
            close = sec == "lining"
            openair = sec in ("spill", "silver")
            full = sec in ("roll", "silver") or (sec == "spill" and j == 2)
            rising = sec == "spill"
            # A ghost of the last chord of 07, on the open strings.
            if start == 0:
                put("rail", 0, (51, 63), 29, 0.34, 1)
                put("left", 0, 51, 5, 0.39, 3)
            low, (x, y), (l, m), p = CLOUD[pair[0]]
            root, (u, w), (a, b), r = CLOUD[pair[1]]
            # Lift the magnet from one string at a time. Between G and D,
            # the two notes caught by the washer, the third key moves.
            # By the middle the magnet walks across those notes on its own.
            # The first G comes a fraction before the second half begins.
            cycle = start // TURN
            wire = 3 <= cycle < 19
            if wire:
                steps = ((29, 55, 12), (41, 62, 9), (50, r - 12, 12))
                if close:
                    steps = [
                        ((5, 55, 13), (19, 62, 13), (34, 60, 19), (55, 55, 11)),
                        (
                            (5, 55, 13),
                            (19, 62, 10),
                            (29, 63, 11),
                            (41, 65, 10),
                            (50, 60, 13),
                        ),
                        (
                            (5, 55, 13),
                            (19, 62, 10),
                            (29, 65, 11),
                            (41, 67, 9),
                            (50, 63, 13),
                        ),
                    ][j]
                elif openair:
                    # The piano takes the last three notes away from the wire.
                    steps = (
                        ((5, 55, 12), (19, 62, 11))
                        if rising
                        else ((5, 55, 12), (19, 62, 11), (30, ANSWER[pair][0] - 12, 13))
                    )
                elif sec == "counter":
                    steps = steps[: 2 - j]
                elif sec == "pocket":
                    steps = steps[:j]
                # Lower the magnet between notes; at the crest the piano
                # gets a clear bar, with no second line or brushed harmonics.
                if sec == "silver":
                    steps = () if j == 0 else steps[:2]
                for i, (t, key, d) in enumerate(steps):
                    put(
                        "wire",
                        t,
                        key,
                        min(8, d) if close and key >= 62 else d,
                        (
                            0.56
                            if close and key >= 62
                            else 0.66
                            if close
                            else 0.55
                            if openair
                            else 0.73
                        )
                        * (0.87 if i % 2 else 1),
                        1,
                    )
                    # Brush the harmonic with the other hand. This pitched tick
                    # arrives one late sixteenth into the slow swell.
                    if close or i < 2 and sec != "counter":
                        put("node", t + 1, key + 12, 3.5, 0.48 if close else 0.47, 2)
            # The bow takes each of the two ringing strings as the magnet
            # comes off. First G on its own, then D, then the pair close
            # enough to hear across a bar line. Bring the bow forward
            # through the skips in the exposed piano answer.
            bowed = 3 <= cycle <= 13 or 15 <= cycle <= 18
            if bowed:
                stroke = [(38, 55, 10), (49, 62, 12)]
                if cycle == 3:
                    stroke = stroke[:1]
                if cycle == 4:
                    stroke = stroke[1:]
                if close:
                    stroke = [
                        (14, 55, 10),
                        (26, 62, 8),
                        (42, (60, 63, 65)[j], 10),
                        (55, (55, 60, 63)[j], 8),
                    ]
                if openair:
                    # Lengthen the two skips 7 and 3 to 14 and 6.
                    # Stop on the first note of the rising answer.
                    stroke = [(11, 55, 12), (25, 62, 5), (31, ANSWER[pair][0] - 12, 14)]
                if cycle == 17:
                    stroke = [(14, 55, 12), (28, 62, 17)]
                if cycle == 18:
                    stroke = [(14, 55, 14), (28, 62, 10), (48, 55, 13)]
                for k, (t, key, duration) in enumerate(stroke):
                    # At the break let the bow meet the first two keys,
                    # then leave the wire to sing the answer on its own.
                    if close and ((j == 0 and k >= 2) or (j == 1 and k == 3)):
                        continue
                    weight = (
                        (0.71, 0.64, 0.68, 0.61)[k]
                        if close or openair
                        else (0.78, 0.68, 0.73, 0.63)[k]
                    )
                    put("hair", t, key, duration, weight, 3)
            # Five keys. Felt between the unisons except for a little glint
            # on the way up. Let the fifth note drag.
            for k, (t, n, d, v) in enumerate(CHANGE):
                if k == 4 and j == 1:
                    n -= 2
                if k == 4 and final:
                    n = 55
                accent = (1, 0.84, 0.96, 0.86, 1)[(j + k) % 5]
                if not start and k == 0:
                    accent *= 0.62
                put("wool", t, n, d, v * accent, (0, 1, 3, 1, 3)[k])
                if (
                    k in (1, 3)
                    and not final
                    and not (bowed and k == 3)
                    and not (sec == "silver" and j < 2 and k == 1)
                ):
                    put(
                        "brass",
                        t,
                        n,
                        1.5,
                        (0.46 if k == 1 else 0.35)
                        * (0.8 if exposed else 0.68 if openair else 1),
                        2,
                    )
                if k in (0, 2, 4):
                    put(
                        "knot",
                        t,
                        n - 12,
                        1.2,
                        0.31
                        if not start and k == 0
                        else 0.38
                        if exposed
                        else 0.39
                        if openair and k
                        else 0.49
                        if openair
                        else 0.6,
                        4,
                    )
                # Short grains and their long, pitched resonances come
                # from the identical bolt strike, with independent gates.
                if not final and (k == 1 or (k in (0, 4) and not exposed)):
                    put(
                        "fall",
                        t + 2,
                        n,
                        1.9,
                        0.49
                        if exposed
                        else 0.50
                        if close
                        else 0.44
                        if rising
                        else 0.54,
                        1,
                    )
                if (
                    openair
                    and k in (0, 2)
                    and not (sec == "silver" and (j == 0 or (j == 1 and k == 2)))
                ):
                    put("sky", t + 1, n + 12, 5, 0.38, 1)
            # The quiet key repeats the skips. On the far
            # side of the break the chord above moves while the thumb stays.
            if openair:
                response = ANSWER[pair]
                for k, (t, n) in enumerate(
                    zip((32, 39, 42, 50, 53), response, strict=True)
                ):
                    # At the hinge, leave middle C with the organ. The
                    # answering hand only has to play the four notes away.
                    if not (cycle == 11 and k == 0):
                        put(
                            "wool",
                            t,
                            n,
                            (6, 2, 7, 2, 9)[k],
                            (0.73, 0.54, 0.77, 0.63, 0.72)[k],
                            (1, 2, 3, 1, 2)[k],
                        )
                    if k == 2:
                        put("fall", t + 3, n - 12, 4, 0.55, 4)
            elif not final:
                notes = (r - 12, b, a)
                if exposed and j == 0:
                    notes = (63, 62, 60)
                for k, (t, n) in enumerate(zip((34, 45, 54), notes, strict=True)):
                    if k == 1 and close:
                        continue
                    put("wool", t, n, (9, 4, 7)[k], (0.71, 0.56, 0.69)[k], (1, 3, 1)[k])
                    if k == 1 and not bowed:
                        put("brass", t, n, 2, 0.42, 4)
                    if k != 1 and not exposed:
                        put("fall", t + 3, n, 2.6, 0.58, 2)
                if sec == "roll":
                    put("wool", 41, r - 5, 2.5, 0.48, 1)
                    put("wool", 49, b, 2.5, 0.56, 3)
                    put("wool", 60, 60, 3, 0.46, 1)
            else:
                put("wool", 34, 62, 7, 0.67, 1)
                put("wool", 48, 55, 12, 0.77, 2)
                put("knot", 48, 55, 2, 0.42, 3)
            # Common left hand. At 1:20 it is in the air; a magnet holds
            # individual strings up while a second hand picks out the skips.
            if not (exposed and j == 0):
                put("left", 0, low, 14, 0.79, 3)
            for t, n in (
                (6, x),
                (17, y),
                (26, l),
                (32, root),
                (39, u),
                (50, w),
                (57, a),
            ):
                if (final and t > 39) or (openair and t == 57):
                    continue
                if close and t in (6, 26, 39, 57):
                    continue
                # Don't let the palm, thumb and low drum all fall at once
                # as the five-note answers rise. Roll the low note a little late.
                palm = openair and t == 32
                put(
                    "left",
                    t,
                    n,
                    10 if t == 32 else 4.7,
                    0.64 if palm else 0.76 if t == 32 else 0.56,
                    10 if palm else 4,
                )
            # Give and take. Keep the bass root on the floor pedal. Let
            # the palm fall towards it. First just G F, then G F Eb,
            # then G F Eb D. Alternate the long and short gaps against
            # the right hand; for one bar at the summit, move together.
            # Climb the same steps when the high hand comes down.
            if 3 <= cycle <= 18:
                palm_line = (
                    (55, 53),
                    (55, 53, 51),
                    (55, 53, 51, 50),
                    (55, 53, 51, 50),
                    (53, 51, 50, 48),
                    (55, 53),
                    (55, 53, 51),
                    (55, 53, 51, 50),
                    (56, 55, 53, 51, 56),
                    (55, 53, 51, 50, 55),
                    (53, 51, 50, 48, 53),
                    (56, 55, 53, 51, 53),
                    (51, 53, 55, 51, 56),
                    (50, 53, 55, 53, 50),
                    (55, 53, 51),
                    (55, 53),
                )[cycle - 3]
                # Spare the first part of each ten-second turn. Let the
                # two hands change direction at the same moment, not
                # necessarily on the same key stroke.
                lanes["left"] = [
                    note for note in lanes["left"] if note[0] < start + 32 * 24
                ]
                times = (32, 39, 42, 50, 53) if cycle == 14 else (32, 35, 42, 45, 53)
                for k, key in enumerate(palm_line):
                    # If the felt hand plays the same key, let it take
                    # the note. In the break, listen for the bowed Eb.
                    if (cycle, k) in ((3, 1), (6, 0), (7, 0), (9, 2)):
                        continue
                    t = times[k]
                    # The climbing reply sets off from a held note. Once
                    # on G leave the start to the pedal and stagger the
                    # two hands by three sixteenths, then close the gap.
                    if cycle == 12:
                        if k == 0:
                            continue
                        t = (0, 35, 38, 45, 48)[k]
                    if k == 4 and cycle >= 15:
                        # Answer the last high note in the space before
                        # the next turn. Each time a little further back.
                        t = 56 if cycle == 15 else 60
                    put(
                        "left",
                        t,
                        key,
                        (4.8, 2.4, 5, 2.4, 9)[k],
                        (0.71, 0.56, 0.64, 0.56, 0.69)[k],
                        (10, 4, 6, 3, 5)[k],
                    )
            if exposed and j == 1:
                put("rail", 36, (55, 63), 27, 0.51, 4)
            if not exposed and not final:
                put(
                    "rail",
                    0,
                    (l, m),
                    22,
                    0.45 if sec == "pocket" and j == 0 else 0.56 if not close else 0.84,
                    1,
                )
                if not bowed and (not close or j == 0):
                    put(
                        "rail",
                        31,
                        (a, b) if not wire or openair else a,
                        24,
                        0.62 if not close else 0.64,
                        4,
                    )
                if close or rising:
                    for t, n in ((9, p), (22, m), (39, r), (51, b)):
                        if t == 22 or rising and t == 51:
                            put("sky", t, n, 7, 0.69 if not rising else 0.55, 1)
            if final:
                put("rail", 29, (50, 55), 24, 0.91)
            # A little voltage behind the keys. Only a short pair of low
            # pulses at first, then lean on the first of each pair.
            if not (exposed and j == 0):
                for t, n in ((0, low), (32, root)):
                    put(
                        "floor",
                        t,
                        n,
                        17 if not final else 23,
                        0.67 if close else 0.86,
                        2,
                    )
                    if full:
                        put("floor", t + 22, n, 4, 0.53, 1)
            if not exposed and not close and not final:
                if cycle not in (6, 11, 12, 13, 15, 16):
                    put("shade", 10, (x, y), 14, 0.63, 1)
                if cycle not in (2, 3, 4, 5, 7, 15, 16, 17):
                    put("shade", 42, (u, w), 12, 0.71, 2)

            # Change hands. Play the two gaps the other way round. At
            # first only the E flat from the flyover is still hanging.
            # Turn the two notes caught by the washer into the start
            # of a chord, then let its third note follow the keys home.
            def float_keys(t, keys, stretch=1, weight=0.73, put=put):
                for i, n in enumerate(keys):
                    put(
                        "float",
                        t + (0, 3, 10)[i] * stretch,
                        n,
                        (2.8, 6.6, 9.8)[i] * stretch,
                        weight * (0.93, 0.86, 1)[i],
                        3,
                    )

            if cycle == 0:
                put("float", 0, 63, 15, 0.53, 2)
            elif sec == "pocket":
                float_keys(38, (55, 62, r)[: j + 1])
            elif sec == "roll":
                # Let the first note turn up half a cycle early, then
                # late again. Leave the other chord undivided.
                if j == 1:
                    float_keys(5, (55, 62, p))
                else:
                    float_keys(37, (55, 62, r))
            elif close and j:
                # Let the first ten seconds under the bow go by.
                # Pick out the third note of the next two bow strokes.
                float_keys(12, (55, 62, (63, 65)[j - 1]), 2, 0.61)
            elif rising:
                # The bow goes 14 + 6, the organ 6 + 14. Meet on the
                # third note, then leave the rising reply to the piano.
                float_keys(11, (55, 62, ANSWER[pair][0]), 2, 0.65)
            elif sec == "silver" and j:
                float_keys(5, (67, 62, p))
                float_keys(37, (55, 62, r))
            elif cycle == 17:
                float_keys(38, (55, 62, 63))
            elif cycle == 18:
                float_keys(4, (55, 62))
            # Backbeat comes from the action and the loose washer. Little
            # notes off the grid are all one of the notes already hanging.
            if final or (exposed and j == 0):
                start += TURN
                continue
            if close:
                for t, n in ((7, 67), (21, 60), (39, 67), (53, 60)):
                    if t != 21:
                        put("chip", t, n, 1.7, 0.5, 3)
                if j != 1:
                    put("pad", 32, 38, 3, 0.57)
            else:
                for t in (
                    (0, 16, 32, 48)
                    if exposed or sec == "counter"
                    else (0, 13, 20, 32, 43, 50)
                ):
                    put(
                        "pad",
                        t,
                        36,
                        3.5,
                        0.75 if openair and t == 32 else 0.87 if t % 32 == 0 else 0.60,
                    )
                for t in (8, 24, 40, 56):
                    if exposed and t % 32 != 24:
                        continue
                    put(
                        "snap",
                        t,
                        60 if t % 32 == 8 else 55,
                        1.6,
                        0.79 if t % 32 == 8 else 0.66,
                        3,
                    )
                for t in (2, 7, 14, 21, 26, 30, 34, 39, 46, 53, 58, 62):
                    if (exposed or sec == "counter") and t % 2 == 0:
                        continue
                    if bowed and t in (14, 21):
                        continue
                    if not full and t % 32 in (26, 30):
                        continue
                    put(
                        "chip",
                        t,
                        67 if t % 32 < 16 else 60,
                        1.1,
                        0.64 if t % 2 else 0.47,
                        1,
                    )
                if full:
                    for t in (11, 17, 27, 43, 49, 59):
                        if (bowed and t in (11, 17, 49)) or (
                            cycle == 14 and t in (11, 17)
                        ):
                            continue
                        put("brass", t, 65 if t % 4 == 3 else 62, 1, 0.29, 2)
            start += TURN

    # One string. Start the sound with the magnet, let the organ
    # catch it and leave the last part to the bow. Don't lengthen
    # the beat to fit three players. Follow the note out of each
    # player's hand; sometimes two of them take a turn instead.
    # The keys still strike in the gaps between the long sounds.
    def pass_on(voice, turn, slot, steps):
        part = lanes[voice]
        (ix,) = [j for j, (t, *_) in enumerate(part) if t // 24 == turn * 64 + slot]
        t, n, _, v = part[ix]
        if not steps:
            part.pop(ix)
            if voice == "wire":
                lanes["node"] = [q for q in lanes["node"] if not 16 <= q[0] - t <= 33]
            return
        part[ix] = (t, n, round(steps * 24), v)

    # First G, then D, then both. Trade the third voice every
    # other turn. A little of the last sound still hangs in the air.
    for i in range(3, 8):
        pass_on("wire", i, 29, 8 if i not in (5, 7) else 7)
        if i == 3:
            pass_on("float", i, 38, 0)
        if i in (5, 7):
            pass_on("float", i, 37, 0)
        if i >= 4:
            pass_on("wire", i, 41, 0 if i in (4, 7) else 7)
        if i == 5:
            pass_on("float", i, 40, 0)
    # Stretch the spaces at half speed. Catch D together on piano
    # and organ. Leave D to the bow after the organ lifts.
    for i in (8, 9, 10):
        pass_on("wire", i, 5, 8 if i == 8 else 6)
        if i == 8:
            pass_on("wire", i, 19, 6)
            continue
        pass_on("float", i, 12, 2)
        pass_on("hair", i, 14, 3)
        # Cross the bow by half a sixteenth. At the next answer
        # leave a whole sixteenth ringing behind it.
        pass_on("float", i, 18, 8.5 if i == 9 else 9)
        pass_on("wire", i, 19, 0)
        pass_on("wire", i, 29, 3)
        pass_on("float", i, 32, 11)
    # Let the players go in pairs on the way up. Give the middle
    # note to the organ first, then to the magnet, then to the bow.
    for i in (11, 12, 13, 15, 16):
        pass_on("wire", i, 5, 6 if i in (11, 13) else 9)
        pass_on("wire", i, 19, 0 if i in (11, 13) else 7)
        if i in (11, 13):
            # Keep G moving under the hand that climbs. Draw the
            # bow six sixteenths later, just as the organ takes D.
            pass_on("hair", i, 11, 0)
            lanes["hair"].append((i * TURN + 17 * 24 + 9, "G3", 7 * 24, 0.49))
            pass_on("float", i, 17, 9)
        if i == 12:
            pass_on("float", i, 11, 0)
            pass_on("float", i, 17, 0)
    # Now the bow starts it. Come back to one instrument at a time.
    pass_on("hair", 17, 28, 13)
    pass_on("wire", 17, 29, 9)
    pass_on("float", 17, 41, 0)
    # Loose ends. Let a washer roll back up the tune. Don't lay
    # another note across the bright G: the little disc keeps the
    # attack, and the bolt still falls away on the other side.
    # Five rungs up against the piano's five keys coming down.
    reach = (0, 0, 0, 1, 2, 2, 3, 3, 4, 4, 5, 5, 5, 4, 3, 2, 5, 3, 1, 0)
    for i, count in enumerate(reach):
        if not count:
            continue
        base = i * TURN
        if 8 <= i <= 16:
            lanes["brass"] = [q for q in lanes["brass"] if q[0] != base + 177]
        # Take the little ticking F out of the returning run.
        # Float is already on G here. Let that one take the place
        # of the harmonic, then fall to D under the bolt.
        if i >= 13:
            lanes["brass"] = [q for q in lanes["brass"] if q[0] != base + 657]
        if i in (15, 16):
            lanes["node"] = [q for q in lanes["node"] if q[0] != base + 146]
        # Reach back a little further each time for the harmonic.
        lead = min(4, max(0, i - 7), 17 - i)
        for j, (t, n, d, v) in enumerate(lanes["node"]):
            if t == base + 146:
                lanes["node"][j] = (t - lead * 12, n, 30 + lead * 12, v)
        # Hand each step to the other side. Start in threes.
        # As the felt part climbs, lean on the second note a
        # little longer, then the fourth. Stay on G at the top.
        # Bring back the straight five just once, in the clear.
        for k, note in enumerate(("C4", "D4", "D#4", "F4", "G4")[:count]):
            name = "node" if (i + k) % 2 == 0 else "brass"
            at = base + 620 + k * 72
            if 10 <= i <= 13:
                at += (0, 0, 24, 24, 48)[k]
            length = 60 if name == "node" else 34
            if k == 4:
                length = 94 if i == 16 else 72
            power = (0.37, 0.29, 0.36, 0.30, 0.39)[k]
            if i == 14 and k == 1:
                power = 0.22
            lanes[name].append((at, note, length, power))

    # Hinge. Play a single D in an arch between the falling
    # tune and the rising one. Tilt through the octave above.
    # The first pair of answers goes from the magnet to the
    # harmonic and back to the bow. Allow the bright part more
    # time when the D on the felt has already led us in.
    def hinge(i, part, offset, at, off, high=False):
        keys = lanes[part]
        j = next(j for j, q in enumerate(keys) if q[0] == i * TURN + offset)
        _, key, _, v = keys[j]
        assert key in ("D4", "D5") and at < off
        keys[j] = (i * TURN + at, "D5" if high else "D4", off - at, v)

    for i, top in ((5, 1063), (6, 1051)):
        # The grain of the harmonic needs the wire under it.
        hinge(i, "wire", 991, 991, 1159)
        hinge(i, "node", 1010, top, 1185, True)

    # Catch the piano's D as it lifts. Shorten one side of
    # the fold and lengthen the other, then reverse it.
    for i, top in ((8, 577), (12, 553), (15, 529), (16, 553)):
        end = 627 if i == 8 else 609
        hinge(i, "wire", 464, 505, end)
        hinge(i, "node", 482, top, min(620, end), True)

    # Fold the same interval into an organ key. First lift
    # with the piano. Then play the high note first and touch
    # down on the way back. Leave the bow ringing underneath
    # the D of the climb: let it carry through the brush.
    for i in (9, 10, 11, 13):
        rise = i < 11
        at = 435 if rise else 417
        end = 627 if rise else 609
        hinge(i, "float", at, at, 505, not rise)
        note = "D5" if rise else "D4"
        lanes["float"].append((i * TURN + 505, note, end - 505, 0.386))
    # At the last complete staircase let brass and bow
    # close with the piano C just below them.
    hinge(16, "brass", 692, 692, 729)
    # Three keys. Two hands take one side each of the hinge.
    # At first let the high piano get to the note just ahead
    # of the organ. Give it a little more time on the repeat.
    for i, lift in ((9, 517), (10, 529)):
        lanes["sky"].append((i * TURN + 505, "D5", lift - 505, 0.38))
        hinge(i, "float", 505, lift, 627, True)

    # Come back down. At the first landing the magnet still
    # has the D, so hold the upper note until it lets go.
    # Then walk down to the bow, one key at a time.
    hinge(11, "float", 417, 417, 529, True)
    hinge(11, "float", 505, 577, 609)
    hinge(11, "sky", 529, 529, 577)
    hinge(13, "float", 417, 417, 481, True)
    lanes["sky"].append((13 * TURN + 481, "D5", 24, 0.38))
    hinge(13, "float", 505, 505, 553)
    lanes["left"].append((13 * TURN + 553, "D4", 56, 0.38))

    # Rehearse the three keys before the organ comes in.
    # Take the top D on the right as the middle one lifts.
    # At the magnet let the palm linger on the low strings
    # until that high D. On the last climb let go early
    # again and give the top note to the brass washer.
    for j, (t, n, d, v) in enumerate(lanes["left"]):
        i, pos = divmod(t, TURN)
        if i in (5, 8, 12, 14) and pos == 418:
            assert n == "D3"
            end = 505 if i in (8, 12) else 433
            lanes["left"][j] = (t, n, end - pos, v)
            touch = {5: 0.31, 8: 0.33, 12: 0.36, 14: 0.38}[i]
            lanes["sky"].append((i * TURN + 505, "D5", 24, touch))
    hinge(14, "brass", 434, 529, 565, True)

    # Small change. First let the palm anticipate F by just a hair.
    # Stretch the lead until it mirrors the right hand's delay.
    # After the last climb draw the two hands back together.
    leads = {5: 9, 8: 19, 17: 19, 18: 9}
    for j, (t, n, d, v) in enumerate(lanes["knot"]):
        i, pos = divmod(t, TURN)
        if pos == 244 and (i in leads or 11 <= i <= 16):
            lead = leads.get(i, 29)
            assert n == "F3" and d == 29
            lanes["knot"][j] = (i * TURN + 243 - lead, n, d, v)

    # Answer the high D pair. At the next F the right hand
    # catches the note on its way up; the washer carries it
    # the last little distance. Then let the washer play alone.
    lanes["sky"].append((15 * TURN + 272, "F5", 24, 0.37))
    lanes["brass"].append((15 * TURN + 296, "F5", 36, 0.24))
    for j, (t, n, _, _) in enumerate(lanes["sky"]):
        if t == 16 * TURN + 272:
            assert n == "F5"
            lanes["sky"].pop(j)
            lanes["brass"].append((t, n, 36, 0.22))
            break

    # Sound the two Ds together with the magnet this time.
    # Lift both into the bow, eleven ticks before the washer.
    for j, (t, n, d, v) in enumerate(lanes["node"]):
        if t == 15 * TURN + 529:
            assert n == "D5" and d == 80
            lanes["node"][j] = (t - 24, n, d + 24, v)
            break
    # Longer each time. Pass the low G from felt to palm,
    # then to the bow, then back to the palm on the way out.
    # Leave the last one ringing into Amber.
    wool = lanes["wool"]
    for turn, hand in ((2, "left"), (6, "hair"), (19, "left")):
        i = next(
            i for i, (t, n, _, _) in enumerate(wool) if t // TURN == turn and n == "G3"
        )
        t, n, length, v = wool[i]
        # Take the answering note a sixteenth early but keep its end.
        part = lanes[hand]
        j = next(j for j, (a, key, _, _) in enumerate(part) if key == n and a > t)
        a, _, d, w = part[j]
        catch = a - Q // 4
        assert t < catch < t + length
        wool[i] = (t, n, catch - t, v)
        part[j] = (catch, n, a + d - catch, w)

    # Two spaces. Keep the click where it was. Let the palm
    # answer it, then let the washer come in as it did before.
    palm = 4419 + 16
    for lane, before, length, velocity, after, lift in (
        ("wool", 4369, 57, 0.524, 4369, palm),
        ("left", 4426, 137, 0.426, palm, 4563),
    ):
        part = lanes[lane]
        (j,) = (j for j, row in enumerate(part) if row[0] == before)
        assert part[j] == (before, "G3", length, velocity)
        part[j] = (after, "G3", lift - after, velocity)

    return lanes, start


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
        "about": "A strip of felt, a magnet and a single brass washer inside an upright. The same five notes shake loose every ten seconds.",
        "tempo": BPM,
        "tail": "0s",
        "ceiling": "-1.4dB",
        "event_stable": True,
        "tracks": tracks,
        "master": {
            "auto": {
                "lift": {"points": [["0b", 1], ["12b", 1], ["16b", 0]]},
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
                        "mod": [{"src": "auto.lift", "amount": 4.6}],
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
