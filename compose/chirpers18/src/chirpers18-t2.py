"""One Stop Short · after the rain. The beat the piano leaves behind.

One four-bar pass is the unit of change. The first hand makes a question
and the second hand turns the answer over. In the space between the two,
the sound of the answer rises before the hammer has time to hit the string.
"""

import json
import sys
from collections import defaultdict
from pathlib import Path

BPM = 112
Q = 96
PASS = Q * 16
NAMES = ("C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B")


def pitch(n):
    if isinstance(n, tuple):
        return ",".join(map(pitch, n))
    if isinstance(n, str):
        return n
    return NAMES[n % 12] + str(n // 12 - 1)


# Dynamics are one continuous arch, not eight successive drops.
# Pad colour is the second half of the pass. The first always remembers E.
FORM = [
    ("platform", "EA", (0.54, 0.63)),
    ("sill", "EDAB", (0.70, 0.74, 0.76, 0.78)),
    ("traces", "EDAC", (0.80, 0.78, 0.73, 0.75)),
    ("rain", "BDA", (0.71, 0.76, 0.82)),
    ("soaked", "EDAC", (0.91, 0.96, 0.92, 0.86)),
    ("clearing", "EDA", (0.88, 0.79, 0.72)),
    ("home", "EAA", (0.70, 0.67, 0.68)),
]
# Low string, two notes of the open left hand, pulse note, horizon.
KEYS = {
    "E": (40, (47, 54), 55, (59, 62, 66)),
    "D": (38, (45, 52), 54, (57, 61, 64)),
    "A": (33, (45, 52), 59, (59, 61, 64)),
    "B": (35, (47, 54), 57, (57, 62, 66)),
    "C": (36, (43, 50), 52, (55, 59, 62)),
}
# A descending ground beneath the quiet octave. Keep the rhythm of the
# turn fixed but let F# in the left hand find the new G, then spill down
# through D/F#, Em, D and C. The E in every chord is the glue.
BRIDGE = {
    ("traces", 1): (30, (45, 52, 54), (57, 61, 64), (43, 50, 54, 59, 64, 69)),
    ("traces", 2): (31, (47, 50, 52), (55, 59, 64), (42, 49, 52, 57, 61, 66)),
    ("traces", 3): (30, (45, 50, 52), (54, 57, 64), (40, 47, 54, 59, 62, 66)),
    ("rain", 0): (26, (45, 50, 54), (57, 61, 64), (36, 43, 52, 55, 59, 64)),
    ("rain", 1): (33, (45, 52, 55), (55, 59, 64), (35, 42, 50, 57, 62, 66)),
}
# E C# D A in the nominal sixteenth slots of Inside Lane's A C B E. Weight on the first
# and the last. Nothing new on beat five: the piano has come one stop short.
TURN = ((0, 76, 5.5, 0.85), (6, 73, 2, 0.61), (9, 74, 4, 0.75), (14, 69, 5, 0.73))
# What used to be eight seconds of melody at 1:17 is now the whole answer.
RAIN = ((71, 74, 76), (78, 79, 76), (76, 74, 69), (73, 76, 78))
LAND = {
    "E": (66, 64, 59),
    "B": (62, 66, 59),
    "D": (64, 61, 57),
    "A": (64, 59, 57),
    "C": (62, 59, 55),
}


def arrange():
    lanes = defaultdict(list)
    aperture = [["0b", 0]]
    at = 0
    for sec, changes, strength in FORM:
        for j, (key, power) in enumerate(zip(changes, strength, strict=True)):

            def put(lane, i, n, d, amount, lag=0, *, at=at, power=power):
                # Identical pocket for the plucked and struck parts. The right
                # thumb leans into the third note, the left trails it slightly.
                t = at + i * 24 + (0, 7, 1, 9)[i % 4] + lag
                assert at <= t < at + PASS and 0 < amount * power <= 1
                if lane == "felt" and n >= 73 and power >= 0.88:
                    amount *= 0.77
                lanes[lane].append(
                    (t, pitch(n), round(d * 24), round(power * amount, 3))
                )

            first = sec == "platform"
            last = sec == "home"
            final = last and j == len(changes) - 1
            lower = sec in ("traces", "rain") or (last and j > 0)
            quiet = first or last
            crest = sec == "soaked"
            moving = sec in ("traces", "rain", "soaked", "clearing")
            dry = (sec == "sill" and j == 2) or (sec == "clearing" and j == 1)
            bridge = BRIDGE.get((sec, j))
            start, voicing, halo, reply = bridge or (
                28,
                (47, 54, 55),
                (59, 64, 71),
                None,
            )
            # On the way back the hands cross. For two passes the question
            # lies under the answer, then the last high E escapes on its own.
            cross = (crest and j == 3) or (sec == "clearing" and j == 0)
            # The question. Fold down an octave as the other hand opens.
            for k, (i, n, d, v) in enumerate(TURN):
                if lower or cross:
                    n -= 12
                if final and k == 3:
                    d = 12
                weight = (0.92, 1.06, 0.87, 1.08)[(k + j) % 4]
                put(
                    "felt",
                    i,
                    n,
                    d,
                    v * weight * (0.87 if not lower and k == 0 else 1),
                    (0, 1, 2, 0)[k],
                )
                put("key", i, n - 19, 1.23, v * (0.53 if first else 0.81), 2)
                if crest and not cross and k in (0, 3):
                    put("octave", i, n - 12, d + 1, v * 0.69, 3)
            # The answer never lands on the empty downbeat. The two
            # rising notes migrate from the pianist's hand into the tape.
            a, b, c = RAIN[(j if moving else 0) % len(RAIN)]
            if lower:
                a, b, c = a - 12, b - 12, c - 12
            if not final:
                if cross:
                    # One line over the falling C bass and the turn to E.
                    put("felt", 22, 67 if crest else 64, 9, 0.63, 3)
                    put("felt", 31, 71 if crest else 69, 10, 0.7, 1)
                elif dry:
                    put("felt", 20, 59, 5.6, 0.72, 3)
                    put("felt", 26, 62, 2, 0.55, 1)
                    put("felt", 29, 64, 8, 0.85, 1)
                elif not (first and j == 0):
                    put("felt", 20, a, 5, 0.63, 2)
                    put("felt", 26, b, 4, 0.53, 1)
                if not dry and not cross:
                    put("felt", 31, c, 9, 0.71)
            # Last half. Rock between the same two keys; the thumb moves
            # down through the chords, the top of the phrase moves up.
            low, (x, y), z, sky = KEYS[key]
            if reply:
                low, x, y, z, middle, high = reply
                sky = (z, middle, high)
            for i, n, d, v in [
                (2, voicing[0], 9, 0.62),
                (10, voicing[1], 6, 0.55),
                (20, start + 12 if start < 32 else start, 9, 0.74),
                (27, voicing[0], 4, 0.47),
            ]:
                if not first or j or i >= 20:
                    put("left", i, n, d, v, 3)
            if not first or j:
                put("left", 32, 45 if final else low, 14 if not final else 27, 0.86, 2)
                if final:
                    put("chord", 34, (52, 59, 61), 23, 0.83, 4)
                else:
                    for i, n, d, v in [
                        (38, x, 5, 0.55),
                        (42, y, 6, 0.65),
                        (50, x, 8, 0.66),
                        (58, y, 5, 0.56),
                    ]:
                        if (last and i == 58) or (sec == "rain" and j == 0 and i == 50):
                            continue
                        put("left", i, n, d, v, 3)
                    if moving:
                        put("chord", 22, (voicing[-1], halo[1]), 8, 0.47, 4)
                        if not (reply or cross):
                            put(
                                "chord",
                                45,
                                (y, z) if y != z else (y, sky[0]),
                                12,
                                0.48,
                                3,
                            )
            l, m, r = LAND[key]
            if cross:
                l, m, r = (74, 71, 67) if crest else (71, 66, 64)
                put("felt", 42, l, 8, 0.62, 2)
                put("felt", 51, m, 6, 0.66, 1)
                put("felt", 58, r, 5, 0.53, 3)
            elif reply:
                # The top of the reflection climbs the other way across
                # the half-bar, then holds over the tumbling left hand.
                l, m, r = sky
                put("felt", 37, l, 6, 0.63, 2)
                put("felt", 43, m, 9, 0.72, 1)
                put("felt", 54, r, 9.4, 0.77, 2)
                put("octave", 58, m, 4, 0.48, 3)
            elif not final:
                if not (first and j == 0) and not (last and j == 1):
                    put("felt", 42, l, 6, 0.62, 2)
                    put("felt", 49, m, 5, 0.57, 1)
                    if crest or sec == "rain":
                        put("felt", 54, r + 12, 2, 0.47)
                        put("felt", 57, m, 2, 0.54)
                put("felt", 60, r, 3.3, 0.50, 3)
            # Pass the end of the answer through the window. Just the E
            # at first, then D E and finally the entire B D E. Keep the
            # first four questions and the last two entirely on felt.
            turn = at // PASS
            if 4 <= turn <= 20:
                amount = (1, 1, 2, 2, 3, 3, 3, 3, 3, 2, 1, 1, 3, 3, 2, 1, 1)[turn - 4]

                def handover(slots, at=at):
                    # Take the hammer out of the breath, not the other way
                    # round. The high print rings once behind each phrase.
                    moved = []
                    keep = []
                    for t, n, d, v in lanes["felt"]:
                        if (t - at) // 24 in slots:
                            moved.append((t, n, d, v))
                        else:
                            keep.append((t, n, d, v))
                    lanes["felt"] = keep
                    assert len(moved) == len(slots)
                    for k, (t, n, d, v) in enumerate(moved):
                        space = (
                            moved[k + 1][0] - t - 5
                            if k + 1 < len(moved)
                            else min(12 * 24, d + 60)
                        )
                        lanes["draught"].append((t + 2, n, space, round(1.12 * v, 3)))
                    t, n, d, v = moved[-1]
                    lanes["film"].append(
                        (t + 50, n[:-1] + str(int(n[-1]) + 1), 120, round(v * 0.68, 3))
                    )

                if cross:
                    handover((42, 51, 58))
                elif reply and turn >= 8:
                    handover((37, 43, 54))
                elif dry:
                    handover((20, 26, 29)[-amount:])
                else:
                    handover((20, 26, 31)[-amount:])
            # A low current in two breaths, not a walking line. The final A
            # is already in the air when the piano goes quiet.
            if not first or j:
                # Open the pedal before the fifth beat. Let the bridge answer.
                put(
                    "current",
                    0,
                    start,
                    14 if not quiet else 20,
                    0.78 if not quiet else 0.62,
                    1,
                )
                put(
                    "current",
                    32,
                    low if low < 38 else low - 12,
                    13 if crest or dry else 20 if not quiet else 25,
                    0.68 if crest else 0.78 if not final else 0.91,
                    1,
                )
                if not quiet:
                    # The first overtones of the piano's low strings lead away
                    # from the root in a short line of their own.
                    lifted = low + 12 if low < 38 else low
                    if not dry:
                        put("after", 21, start + 24, 5, 0.63, 3)
                        put("after", 27, voicing[1], 3, 0.44, 3)
                    if moving and not cross:
                        put("after", 39, lifted + 12, 4, 0.58, 3)
                    put("after", 47, lifted + 7, 6, 0.68, 1)
                    if moving:
                        put("after", 55, lifted, 6, 0.74, 4)
                    if bridge:
                        put("after", 61, lifted + 7, 2, 0.42, 3)
                if not dry and turn not in (9, 10, 11, 16, 17):
                    put("air", 1, voicing, 23, 0.70, 2)
                    put(
                        "air",
                        31,
                        sky if not final else (45, 52, 59),
                        25,
                        0.79 if not final else 0.91,
                        4,
                    )
            else:
                put("air", 20, (47, 54, 55), 33, 0.58)
            # A reverse shadow of the next note. The attack is a crescendo
            # which ends as the hammer arrives. Keep the 1-beat hole clear.
            if not (first and j == 0):
                for i, n in (
                    (6, 61),
                    (9, 62),
                    (14, 57),
                    (26, b),
                    (31, c),
                    (37 if reply else 42, l),
                    (43 if reply else 49, m),
                    (54 if reply else 60, r),
                ):
                    if (final and i >= 26) or (cross and i in (26, 31)):
                        continue
                    if not moving and i not in (14, 31, 49):
                        continue
                    put(
                        "intake", i - 4, n, 3.88, 0.80 if i in (14, 31, 49) else 0.58, 1
                    )
            # The digitised after-ring is an instrument in its own right. A
            # little shutter lets seventh and ninth through between the hands.
            if not quiet or (last and j == 0):
                # Keep the shutter moving. Let the high pair back in only
                # after the carried note lets go.
                start_slot = 0
                if lanes["ring"]:
                    t, _, dur, _ = lanes["ring"][-1]
                    start_slot = max(0, (t + dur - at) // 24)
                put("ring", start_slot, (halo[1], halo[2]), 29 - start_slot, 0.67)
                put("ring", 32, (sky[0], sky[-1]), 26, 0.64)
                for i in (2, 6, 11, 14, 22, 26, 30, 34, 38, 43, 46, 50, 54, 59):
                    a0 = at + 24 * i + (7 if i % 2 else 0)
                    # The closed position is one, the open position zero.
                    if i == 2:
                        aperture.append([f"{at / Q}b", 1])
                    for h, w in [
                        (-4, 1),
                        (2, 0.14 if i % 4 == 2 else 0.42),
                        (13, 0.15),
                        (26, 1),
                    ]:
                        aperture.append([f"{(a0 + h) / Q:.7f}b", w])
            # Footfall. All the percussion fits inside the piano rhythm.
            if not quiet or (last and not j):
                soft = (sec == "rain" and j < 2) or last or dry
                for i in (0, 32) if soft else (0, 12, 24, 32, 44, 56):
                    put(
                        "step",
                        i,
                        35,
                        3,
                        0.9 if i % 32 == 0 else (0.53 if i % 32 == 12 else 0.74),
                    )
                if not soft:
                    for i in (8, 24, 40, 56):
                        put("hush", i, 58, 1.5, 0.72 if i % 32 == 8 else 0.59, 2)
                    for i in (
                        (6, 14, 30, 38, 46, 62)
                        if moving and not (sec == "traces" and j < 2) and not cross
                        else (14, 46)
                    ):
                        put(
                            "wood",
                            i,
                            69 if i % 32 == 14 else 64,
                            1.8,
                            0.55 if i % 32 == 14 else 0.34,
                            3,
                        )
                if not soft or j == 1:
                    for i in range(2, 64, 4):
                        if (
                            i == 18
                            or (soft and i % 8 != 2)
                            or (j % 2 and i in (10, 30, 46, 62))
                        ):
                            continue
                        put("fine", i, 83, 1.35, 0.68 if i % 8 == 2 else 0.48, 1)
                    if (crest and not cross) or (sec == "traces" and j >= 2):
                        for i in (7, 13, 27, 31, 39, 45, 59, 63):
                            put("fine", i, 84, 1, 0.32 if i % 8 == 7 else 0.39)
            # Half ticket. Play the piano turn at half speed, displaced by
            # five beats so the rest still belongs to the whole band. Let
            # the coil keep the two inner notes when the fingers come off.
            # Neither copy plays under the two descending horn phrases.
            if 2 <= turn <= 20 and turn not in (5, 12, 16, 17):
                wide = 7 <= turn <= 11
                stops = (0, 24, 36, 56) if wide else (20, 32, 38, 48)
                inside = (61, 62) if turn < 13 else (62, 61)
                shape = (64, *inside, 57)
                # Give up the outside notes at the ends of the phrase.
                thin = turn in (2, 6, 11, 19, 20)
                for k, (i, n) in enumerate(zip(stops, shape, strict=True)):
                    if thin and k in (0, 3):
                        continue
                    span = stops[k + 1] - i if k < 3 else 7
                    put("stub", i, n, span - 0.75, (0.70, 0.83, 0.79, 0.68)[k], 4)
                    # At the slower speed the shadow breaks into single
                    # notes. Leave the first G E on the horn alone.
                    if k in (1, 2) and (not wide or (turn > 7 and k == 1 + turn % 2)):
                        put(
                            "carbon",
                            i + 1,
                            n + 12,
                            min(span - 1, 8),
                            0.58 if wide else 0.55,
                            2,
                        )
                # Take out the repeated plucks, leave the harmonic at the
                # far edge. Shorten the shutter but keep the held notes.
                for name in ("after", "ring"):
                    kept = []
                    for t, n, d, v in lanes[name]:
                        slot = (t - at) // 24
                        if slot >= 0:
                            if name == "after" and slot in (21, 27, 39, 47):
                                continue
                            if name == "ring" and slot == 32:
                                d = 10 * 24
                        kept.append((t, n, d, v))
                    lanes[name] = kept
            # Under the seat. After the empty beat, replay the opening
            # keys on a muted bass. Begin with just the E.
            # The arriving low chord can supply the last note instead.
            if 2 <= turn <= 21 and turn not in (11, 16, 17):
                inside = (37, 38) if turn < 13 else (38, 37)
                notes = [(20, 40, 5), (26, inside[0], 2), (29, inside[1], 2.5)]
                if turn == 2:
                    notes = notes[:1]
                elif turn in (3, 20):
                    notes = notes[:2]
                elif turn == 4:
                    notes.append((34, 45, 8))
                if bridge:
                    # Keep the contour of the low walk exposed until the
                    # wind catches up. Play two bars, not another flourish.
                    notes = [
                        (20, start + 12, 9),
                        (32, low if low >= 38 else low + 12, 7),
                    ]
                    if turn in (8, 9):
                        notes.extend([(44, voicing[0], 5), (50, 40, 8)])
                # Let the end of the descent be the bass. The piano
                # keeps the low B for itself in the answering bar.
                if turn == 9:
                    notes = notes[:2]
                if turn == 10:
                    notes = [(20, 38, 10), (32, 36, 11)]
                    lanes["current"] = [
                        q for q in lanes["current"] if (q[0] - at) // 24 != 32
                    ]
                # As the high keys return, take three passes to fall
                # into step with the hand at half speed. On the way
                # home the guitar lets go and the A sinks an octave.
                if turn == 13:
                    notes = [(20, 40, 7), (29, 38, 3), (34, 37, 4)]
                if turn in (14, 15, 19, 21):
                    notes = [(20, 40, 10), (32, 38, 5), (38, 37, 7)]
                    if turn != 14:
                        notes.append((48, 33 if turn == 21 else 45, 10))
                if turn == 20:
                    notes = [(32, 38, 5), (38, 37, 7)]
                if turn == 21:
                    # Lift the pedal before the thumb plays its low A.
                    when, note, _, vel = lanes["current"][-1]
                    assert note == "A1" and when == at + 32 * 24 + 1
                    lanes["current"][-1] = (when, note, 13 * 24, vel)
                for k, (slot, key_low, span) in enumerate(notes):
                    put("ride", slot, key_low, span, (0.81, 0.68, 0.76, 0.66)[k], 3)
                # Give up the palm stroke and the little pickup rather
                # than doubling the bottom of the piano. Let it keep
                # the root on the chord change except under the bridge.
                gaps = {20, 27}
                if bridge:
                    gaps.add(32)
                    if turn == 8:
                        gaps.update((42, 50))
                if turn == 4:
                    gaps.add(38)
                if turn in (13, 14, 20):
                    gaps.add(32)
                if turn in (14, 15, 19, 21):
                    gaps.add(38)
                if turn in (15, 19, 21):
                    gaps.add(50)
                if turn == 20:
                    gaps.remove(20)
                lanes["left"] = [
                    note for note in lanes["left"] if (note[0] - at) // 24 not in gaps
                ]
            # One key down. Leave one finger behind when the hand moves
            # to the next E. At first the B or A lasts only to the E;
            # then to C sharp, D, and finally the other hand's A.
            # Through the descent, turn the little octave doubles into
            # a much slower version of the question: E C# D A. The
            # next E catches the first. Lift C# before D.
            holds = {
                1: 2,
                2: 6,
                3: 9,
                4: 14,
                5: 14,
                6: 9,
                7: 2,
                8: 5,
                9: 6,
                10: 9,
                11: 5,
                12: 14,
                13: 14,
                14: 9,
                15: 6,
                18: 14,
                19: 9,
                20: 6,
            }
            if turn in holds:
                hand, slot = ("octave", 58) if reply else ("felt", 60)
                when, n, _, v = lanes[hand].pop()
                assert (when - at) // 24 == slot
                if reply:
                    n = ("E4", "C#4", "D4", "A3", "D4")[turn - 7]
                # At the top leave out the first two flourishes. Let
                # the next one give just its high A, then the whole
                # little turn just before the hands cross.
                if turn in (12, 13, 14):
                    omit = (54, 57) if turn < 14 else (57,)
                    lanes["felt"] = [
                        q for q in lanes["felt"] if (q[0] - at) // 24 not in omit
                    ]
                # Keep the three descending string pickups. Stop
                # short of the low C and leave the B to the piano.
                if turn in (10, 11):
                    lanes["after"] = [
                        q for q in lanes["after"] if (q[0] - at) // 24 != 61
                    ]
                off = at + PASS + holds[turn] * 24
                lanes["held"].append((when, n, off - when, round(v * 1.21, 3)))
                # Trade the high flicker for this key's after-ring. It
                # opens from the same shutter as before. Through the
                # descent, sing it up an octave so it clears the bass.
                if lanes["ring"] and lanes["ring"][-1][0] == at + 32 * 24:
                    t, pair, _, vel = lanes["ring"][-1]
                    lanes["ring"][-1] = (t, pair.split(",")[0], when - t, vel)
                if turn >= 3:
                    colour = n[:-1] + str(int(n[-1]) + 1) if reply else n
                    weight = 1.04 if reply else 1.25
                    lanes["ring"].append(
                        (when, colour, off - when, round(v * weight, 3))
                    )
            at += PASS

    # Inhale. Move the breath from one side of the hammer to the
    # other, first on the last note of the question, then on the
    # two inside keys. Keep beat five empty. The high digital copy
    # remembers the shape of the breath after the silence.
    breath = []
    for t, n, d, v in lanes["intake"]:
        turn, step = divmod(t, PASS)
        slot = step // 24
        base = t - step
        if not 2 <= turn <= 20:
            breath.append((t, n, d, v))
            continue

        def print_note(delay, length, *, base=base, n=n, v=v):
            high = n[:-1] + str(int(n[-1]) + 1)
            lanes["film"].append(
                (base + delay * 24 + 4, high, round(length * 24), round(v * 0.71, 3))
            )

        if slot == 10:
            # Cross the attack by an eighth at most. Close the
            # breath just before the rest. On the descent put its
            # reflection where the answer starts, then only on tape.
            if turn in (5, 7, 8, 10, 12, 15, 18):
                print_note(21, 4)
            if turn in (8, 10, 12, 15):
                continue
            d = 24 * (4, 5, 6, 5)[min(turn - 2, 3)] - 4 if turn <= 5 else 137
        if slot in (2, 5):
            # Give C sharp and D one long bow between them, letting
            # the other note speak behind the keys. Reverse the
            # direction when the high hand comes back over the low.
            before = turn < 13
            if (slot == 5) == before:
                print_note(11 if before else 8, 2.75)
                continue
            d = 152 if before else 114
        if slot == 22 and turn == 18:
            # Keep the high G suspended over the reed's D. Wait
            # for the upward step before giving it the same pitch.
            d = 108
        if slot == 27 and turn == 18:
            n = "E4"
        if slot == 33 and 8 <= turn <= 11:
            # Do away with the swell before the reed. Piece
            # together the question again around its answer.
            # First the two inside notes, then A, then the E
            # before them. Leave only the A on the last pass.
            for k in ((1, 2), (1, 2, 3), (0, 1, 2, 3), (3,))[turn - 8]:
                delay = (35, 41, 44, 49)[k]
                stamp = base + delay * 24 + (6 if delay % 2 else 0) + 4
                lanes["film"].append(
                    (
                        stamp,
                        ("E5", "C#5", "D5", "A4")[k],
                        (109, 49, 91, 125)[k],
                        (0.46, 0.40, 0.44, 0.49)[k],
                    )
                )
            continue
        if slot == 45 and turn in (13, 14, 15, 16, 17):
            # Let the print slip nearer to the key through the
            # climb, then fall back behind the two high replies.
            print_note((52, 51, 50, 53, 54)[turn - 13], 3)
            continue
        if slot == 56 and turn in (13, 14, 15, 18, 19):
            continue
        breath.append((t, n, d, v))
    lanes["intake"] = breath
    # One breath. At first the digital ring lasts almost as long
    # as the piano note. Let go earlier each turn. Pick up the
    # note the left hand has just left behind. Leave the high
    # answer where it was, on the other side of the little rest.
    palm = {t: (n, d) for t, n, d, _ in lanes["left"]}
    ring = []
    for t, n, d, v in lanes["ring"]:
        turn, pos = divmod(t, PASS)
        if pos != 32 * 24 or not 3 <= turn <= 19:
            ring.append((t, n, d, v))
            continue
        base = t - pos
        # A B G A. Leave the space in front of the reed; on B
        # and G let the lower octave sound under the small reply.
        if 8 <= turn <= 11:
            stop = 899
        elif turn < 8:
            stop = (1156, 1108, 1060, 1012, 964)[turn - 3]
        else:
            stop = (964, 1012, 1060, 1108, 1108, 1060, 1012, 1156)[turn - 12]
        ring.append((t, n, stop - pos, v))
        # The hands meet at the lift, not the attack. Let the
        # last note ring until the upper key comes back in.
        if turn == 8:
            key, duration = palm[base + 916]
            join = 916 + duration
        else:
            key, duration = palm[base + 1012]
            join = 1012 + duration
        # Pass the note back when the same key comes down again.
        # On the slope shorten the time between question and answer;
        # past the high point leave a widening gap.
        end = pos + d
        if base + 1396 in palm and palm[base + 1396][0] == key:
            space = {3: 72, 4: 48, 5: 24, 18: 24, 19: 48}.get(turn, 0)
            end = min(end, 1396 - space)
        ring.append((base + join, key, end - join, round(v * 0.93, 3)))
    lanes["ring"] = ring
    # In the middle of the four turns let the reed keep the first
    # and last A. Take B and G an octave down with the left hand
    # instead. Give a little more of the note to the ring each
    # time on the way back, until it has half of the piano's time.
    lanes["draught"] = [
        q for q in lanes["draught"] if q[0] not in (9 * PASS + 899, 10 * PASS + 899)
    ]
    answer = []
    for t, n, d, v in lanes["left"]:
        turn, pos = divmod(t, PASS)
        if turn in (9, 10) and pos == 916:
            t -= 17
            d += 17
        if turn in (13, 14, 15, 16, 17, 18) and pos == 1012:
            # Hand over a little earlier each turn. Move the pickup
            # with the release, so the two never strike together.
            early = (12, 24, 36, 48, 60, 72)[turn - 13]
            d -= early
            for j, (start, pitch_name, length, strength) in enumerate(ring):
                if start == t + d + early and pitch_name == n:
                    ring[j] = (start - early, n, length + early, strength)
                    break
            else:
                raise AssertionError((t, n))
        answer.append((t, n, d, v))
    lanes["left"] = answer
    # Last three. Open a second hole in the ringing string,
    # first on the two As, then on the two Bs. Blow across
    # it an octave up. Let the raised voice arrive a little
    # earlier each time, then put it back on the far bank.
    line = []
    for t, key, d, v in ring:
        i, pos = divmod(t, PASS)
        if pos == 1443:
            assert key in ("A3", "B3") and i in (3, 4, 5, 6, 12, 13, 14, 15, 18, 19, 20)
            if i in (3, 4, 5, 6, 12, 13, 14, 15):
                lead = (84, 132, 180, 228)[i - (3 if i < 7 else 12)]
                if i >= 12:
                    lead = (228, 180, 132, 84)[i - 12]
                lanes["draught"].append((t + d - lead, key[0] + "4", lead, 0.44))
                d -= lead
            else:
                # Shorter and shorter on the two As, then B.
                # Pick out the last three notes of the piano
                # phrase a little early: C sharp, D, A. Take
                # the first D on the small intake of breath;
                # the next two on the reed. Land on the intake
                # every time. By the last B, make room for the
                # piano E to start on the release of the key.
                lift = (189, 141, 93)[i - 18]
                lanes["draught"].append((t, key[0] + "4", lift, 0.46))
                if i != 18:
                    # Wait for the piano C sharp to lift before D.
                    # On the last turn give the C sharp back to
                    # the piano and let it catch the D as well.
                    stop = 239 if i == 20 else 287
                    lanes["draught"].append((t + lift, "C#4", stop - lift, 0.51))
                    lanes["draught"].append(
                        (t + 287, "D4", 31 if i == 20 else 48, 0.54)
                    )
                continue
        # Hand the low F sharp to the reed on its own F sharp.
        # Next time use the piano E lifting as the cue. Then
        # wait one more beat before blowing the last E.
        if (i, pos) in ((17, 1096), (18, 1084), (19, 1156)):
            split = (1236, 1155, 1251)[i - 17]
            if i > 17:
                lanes["draught"].append((i * PASS + split, "E4", pos + d - split, 0.47))
            d = split - pos
        line.append((t, key, d, v))
    lanes["ring"] = line

    # Half pedal. Don't strike the low string with its own
    # reflection. Let it arrive as the reed opens above it.
    # The reed opens longer four times, then pulls back.
    # Where the bowed swell is coming, hand it the low A.
    pedal = []
    for t, key, d, v in lanes["held"]:
        i, pos = divmod(t, PASS)
        if pos == 1443:
            end = t + d
            if i in (3, 4, 5, 6, 12, 13, 14, 15):
                j = next(
                    j for j, (x, n, _, _) in enumerate(line) if x == t and n == key
                )
                start, _, length, level = line[j]
                assert any(
                    x == t + length and n == key[0] + "4"
                    for x, n, _, _ in lanes["draught"]
                )
                # On the way back give the hammer half a beat
                # to sound before the reed opens. The ringing
                # string stops as the hammer catches it.
                if i >= 12:
                    length -= 48
                    line[j] = (start, key, length, level)
                t += length
            if i in (4, 12, 18):
                end = (i + 1) * PASS + 242
                assert any(x == end and n == key for x, n, _, _ in lanes["intake"])
            if i == 20:
                # Lift with the upper B. Leave the C sharp to
                # the reed before it reaches the piano.
                end = (i + 1) * PASS
            d = end - t
            assert d > 0
        pedal.append((t, key, d, v))
    lanes["held"] = pedal

    # Two catches. Follow the A out of the low hammer through
    # the swell. Let the upper key take it the first time;
    # on the way home the lower hand is there to catch it.
    for i, hand, note in ((5, "felt", "A4"), (13, "octave", "A3")):
        start = i * PASS + 242
        j = next(
            j
            for j, (t, n, _, _) in enumerate(lanes["intake"])
            if t == start and n == "A3"
        )
        t, n, d, v = lanes["intake"][j]
        catch = next(x for x, key, _, _ in lanes[hand] if key == note and t < x < t + d)
        assert any(x + length == start and key == n for x, key, length, _ in pedal)
        lanes["intake"][j] = (t, n, catch - t, v)
    # One hand. Leave the low piano A under the first reply.
    # On the next two let the flatwound string go as the nylon
    # takes it. Pass all three up to the octave on the keys.
    for j, (t, n, d, v) in enumerate(lanes["after"]):
        if n != "A2":
            continue
        for i, (start, key, length, level) in enumerate(lanes["ride"]):
            if key == n and start < t < start + length:
                lanes["ride"][i] = (start, key, t - start, level)
        catch = min(
            a
            for hand in ("ring", "held")
            for a, key, *_ in lanes[hand]
            if key == "A3" and t < a < t + d
        )
        lanes["after"][j] = (t, n, catch - t, v)

    # Three Bs. In the middle turn let the returning B
    # touch the thin tick two octaves higher.
    felt = lanes["felt"]
    (j,) = (j for j, row in enumerate(felt) if row[0] == 24415)
    assert felt[j] == (24415, "B3", 48, 0.497)
    (answer,) = (t for t, k, _, _ in lanes["fine"] if t == 24434 and k == "B5")
    catch = answer
    assert 24385 < catch < 24463
    felt[j] = (catch, "B3", 24463 - catch, 0.497)

    return lanes, aperture, at


def spell(notes, end):
    seq = sorted(notes)
    pos = 0
    result = []
    for j, (t, n, d, v) in enumerate(seq):
        assert t >= pos, (t, n, pos)
        if t > pos:
            result.append(f"R/{(t - pos) / Q:.9f}b")
        nxt = seq[j + 1][0] if j + 1 < len(seq) else end
        length = min(d, nxt - t, end - t)
        assert length > 0, (t, n, d, seq[j + 1])
        result.append(f"{n}/{length / Q:.9f}b@{v:.3f}")
        pos = t + length
    if pos < end:
        result.append(f"R/{(end - pos) / Q:.9f}b")
    return " ".join(result)


def build():
    parts, shutter, end = arrange()
    tracks = []

    def lane(name, patch, gain, pan, *effects):
        t = {
            "name": name,
            "patch": patch,
            "score": spell(parts.pop(name), end),
            "gain": f"{gain}dB",
            "pan": pan,
            "seed": 18220 + len(tracks),
            "fx": list(effects),
        }
        if name == "ring":
            t["auto"] = {"shutter": {"points": shutter}}
            t["fx"].insert(
                1,
                {
                    "type": "gain",
                    "gain": {
                        "value": "0dB",
                        "mod": [{"src": "auto.shutter", "amount": -19}],
                    },
                },
            )
        tracks.append(t)

    felt = {
        "about": "Half-closed felt upright. Let the steel keep humming after the attack.",
        "synth": {
            "layers": [
                {
                    "type": "piano",
                    "piano": {
                        "kind": "felt",
                        "hardness": 0.49,
                        "pedal": 0.64,
                        "lid": 0.8,
                        "mech": 0.74,
                        "detune": 0.36,
                        "spread": 0.56,
                    },
                }
            ],
            "amp": "6ms 0 1 643ms",
        },
    }
    intake = {
        "about": "The negative of a hammer blow, a bowed swell of sine and wire",
        "synth": {
            "layers": [
                "sine",
                "tri ratio=1.004 level=-7dB",
                "sine ratio=2.002 level=-10dB",
                "sine ratio=3.009 level=-21dB",
            ],
            "amp": "455ms 130ms .86 53ms",
        },
    }
    ring = {
        "about": "Stepped chord cut from the after-ring of the upper strings",
        "synth": {
            "layers": [
                "sine",
                "sine ratio=2.001 level=-6dB",
                "tri ratio=3.002 level=-11dB",
                "sine ratio=5.006 level=-14dB",
            ],
            "amp": "152ms 1200ms .7 186ms",
        },
    }
    air = {
        "about": "Reedy twin oscillators, darkening towards the low A",
        "synth": {
            "layers": [
                {
                    "type": "analog",
                    "analog": {
                        "kind": "prophet5",
                        "drift": 0.42,
                        "sub": 0.16,
                        "drive": 0.29,
                        "spread": 0.84,
                        "cutoff": 0.43,
                        "res": 0.19,
                        "mod_amt": 0.4,
                    },
                }
            ],
            "amp": "770ms 2.7s .71 1.24s",
        },
    }
    room = "reverb kind=room decay=1.45s mix=.19 predelay=17ms"
    plate = "reverb kind=plate decay=3.1s mix=.27 predelay=31ms"
    lane(
        "felt",
        felt,
        -9,
        0.08,
        "hp cutoff=105",
        "filter kind=peak cutoff=554 q=.86 gain=-2dB",
        "tape drive=.15 warmth=.61",
        plate,
    )
    lane("left", felt, -12, -0.21, "hp cutoff=75", room)
    lane("chord", felt, -13, -0.09, "hp cutoff=168", plate)
    lane("octave", felt, -15, 0.15, "hp cutoff=165", room)
    lane("current", "inside-lane-under", -15, 0, "hp cutoff=36", "lp cutoff=320")
    lane(
        "air",
        air,
        -14,
        0.02,
        "hp cutoff=144",
        "lp cutoff=2100",
        "chorus rate=.25 mix=.23",
        plate,
    )
    lane("intake", intake, -16, 0.26, "hp cutoff=205", "lp cutoff=2900", plate)
    lane(
        "ring",
        ring,
        -13.5,
        -0.32,
        "crush bits=12 rate=15000 mix=.41",
        "delay time=1/8 feedback=.19 tone=2760 mix=.34 ping_pong=true",
        plate,
    )
    lane("step", "inside-lane-step", -6, 0.0)
    lane("wood", "one-stop-short-stick", -19, 0.23, "lp cutoff=4500", room)
    lane("hush", "inside-lane-paper", -12, -0.11, "hp cutoff=250", room)
    lane("fine", "inside-lane-sand", -11, -0.27, "lp cutoff=10500", room)
    keybed = {
        "about": "The quiet tick of the key coming to rest in the felt",
        "synth": {
            "layers": [
                "noise color=pink",
                "tri level=-13dB",
                "sine ratio=3.27 level=-17dB",
            ],
            "amp": "3ms 32ms 0 22ms",
        },
    }
    lane(
        "key",
        keybed,
        -17,
        0.09,
        "hp cutoff=432",
        "filter kind=peak cutoff=2700 q=1.1 gain=4dB",
        "lp cutoff=9700",
        room,
    )
    after = {
        "about": "A lightly touched string over an electrostatic pickup. The partials linger in the plate.",
        "synth": {
            "layers": [
                {
                    "type": "guitar",
                    "guitar": {
                        "kind": "nylon",
                        "palm": 0.36,
                        "pickup": 0.65,
                        "body": 0.58,
                        "fret": 0.18,
                        "pick_pos": 0.42,
                        # Follow the notes of the answering hand at concert pitch.
                        "bend": 0.50,
                        "decay": 1.05,
                    },
                },
                "sine ratio=2.002 level=-8dB",
                "tri ratio=3.009 level=-16dB",
                "sine ratio=5.013 level=-24dB",
            ],
            "amp": "14ms 315ms .15 310ms",
        },
    }
    lane(
        "after",
        after,
        -11,
        0.18,
        "hp cutoff=96",
        "tape drive=.17 warmth=.58",
        "delay time=3/16 feedback=.17 mix=.26 tone=2150 ping_pong=true",
        plate,
    )
    lane(
        "draught",
        "night-bus-window-breath",
        -9,
        -0.09,
        "hp cutoff=146",
        "tape drive=.13 warmth=.53",
        plate,
    )
    film = {
        "about": "A thin print of the last note, shimmering between two frames.",
        "synth": {
            "layers": [
                "sine",
                "tri ratio=1.996 level=-15dB",
                "sine ratio=3.015 level=-23dB",
                "noise color=pink level=-36dB",
            ],
            "amp": "85ms 372ms .14 305ms",
        },
    }
    lane(
        "film",
        film,
        -15,
        0.27,
        "hp cutoff=332",
        "crush bits=10 rate=14700 mix=.36",
        "delay time=3/16 feedback=.16 mix=.24 tone=2880 ping_pong=true",
        plate,
    )
    lane(
        "stub",
        "inside-lane-wrist",
        -9,
        -0.19,
        "hp cutoff=150",
        "tape warmth=.49 drive=.15",
        room,
    )
    carbon = {
        "about": "A carbon copy of the inner two keys. A slow sine opens into a pair of imperfect partials after the pick.",
        "synth": {
            "layers": [
                "sine",
                "tri ratio=2.007 level=-16dB",
                "sine ratio=2.992 level=-21dB",
                "noise color=pink level=-43dB",
            ],
            "amp": "164ms 406ms .42 186ms",
        },
    }
    lane(
        "carbon",
        carbon,
        -17,
        0.22,
        "hp cutoff=288",
        "crush bits=11 rate=13900 mix=.26",
        plate,
    )
    lane(
        "ride",
        "double-yellow-line-v10",
        -11,
        -0.025,
        "hp cutoff=68",
        "filter kind=peak cutoff=295 q=.75 gain=-2dB",
        "lp cutoff=2670",
        "tape drive=.18 warmth=.61",
        room,
    )
    lane(
        "held",
        felt,
        -9,
        0.08,
        "hp cutoff=105",
        "filter kind=peak cutoff=554 q=.86 gain=-2dB",
        "tape drive=.15 warmth=.61",
        plate,
    )
    assert not parts
    return {
        "meta": {
            "title": "One Stop Short",
            "artist": "chirpers",
            "album": "Swifts at the Lights",
            "track": 2,
            "year": 2026,
        },
        "about": "A felt piano takes one breath before the answer. The strings play the note before the hammer can reach it.",
        "tempo": BPM,
        "event_stable": True,
        "tail": "0s",
        "ceiling": "-1.4dB",
        "tracks": tracks,
        "master": {
            "auto": {
                "land": {
                    "points": [
                        ["0b", 0],
                        [f"{end / Q - 2.1}b", 0],
                        [f"{end / Q - 1.22}b", 0.018],
                        [f"{end / Q - 0.61}b", 0.074],
                        [f"{end / Q - 0.26}b", 0.19],
                        [f"{end / Q - 0.09}b", 0.41],
                        [f"{end / Q - 0.005}b", 1],
                    ]
                }
            },
            "fx": [
                "hp cutoff=28",
                "glue threshold=-17dB ratio=1.55 attack=21ms release=170ms mix=.63",
                "filter kind=peak cutoff=2320 q=.72 gain=3dB",
                "gain gain=4.9dB",
                "limiter ceiling=-1.6dB release=125ms",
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
        else Path(__file__).resolve().parents[3] / "songs/chirpers18-t2.yaml"
    )
    path.write_text(json.dumps(build(), indent=2) + "\n")
