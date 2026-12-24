"""The Long Way Round. One piece of glass seen from both sides.

At 168 the brushes count the fast beat; the body moves at 84. Each circuit
lasts two slow bars. Stand still on the four notes and change the light.
"""

import itertools
import json
import sys
from collections import defaultdict
from pathlib import Path

BPM, Q = 168, 96
LOOP = 16 * Q
# circuits, relative motor light, pulse, fragments, register in octaves
FORM = [
    ("window", 4, 0.66, 0.4, 1, 0),
    ("near", 4, 0.86, 0.85, 2, 0),
    ("widen", 4, 0.95, 1, 3, 0),
    ("far", 4, 0.77, 0.89, 2, -1),
    ("suspended", 4, 0.62, 0.18, 1, -1),
    ("turn", 4, 0.79, 0.79, 2, 0),
    ("open", 4, 1, 1, 4, 0),
    ("after", 4, 0.86, 0.91, 3, 0),
    ("window_again", 4, 0.67, 0.43, 1, 0),
]
NAMES = ("C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B")


def pitch(n):
    if isinstance(n, tuple):
        return ",".join(map(pitch, n))
    if isinstance(n, str):
        return n
    return NAMES[n % 12] + str(n // 12 - 1)


# Keep the high E even when the root moves. Save the natural C on top for
# the last time round. The one change of direction is in the middle.
BEDS = {
    "g": (31, (47, 54, 57), (59, 66), (50, 57, 59)),
    "e": (28, (47, 54, 55), (62, 67), (50, 55, 59)),
    "c": (36, (47, 52, 55), (59, 62), (48, 55, 64)),
    "a": (33, (48, 52, 55), (59, 64), (48, 55, 62)),
    "d": (38, (45, 52, 54), (57, 64), (50, 54, 59)),
    "b": (35, (45, 50, 54), (57, 62), (47, 54, 62)),
    "p": (31, (48, 52, 55), (60, 64), (48, 55, 62)),
}
ROOTS = ("ggce", "gecg", "geca", "gecd", "bace", "gecg", "geca", "gecd", "ggpp")
# Soft mallet: one line, with two quick notes just before the long one.
LIGHT = ((0, 78, 9, 0.87), (12, 74, 2, 0.64), (15, 71, 4, 0.72), (21, 76, 16, 0.83))
# The reflection is the first figure read the other way and allowed to drift.
ECHO = ((36, 64, 7, 0.61), (44, 59, 2, 0.53), (47, 62, 6, 0.66), (56, 66, 7, 0.56))


def arrange():
    voices = defaultdict(list)
    kicks = []
    at = 0
    for row, (scene, count, touch, pulse, dust, octave) in enumerate(FORM):
        assert len(ROOTS[row]) == count
        for pos, ch in enumerate(ROOTS[row]):
            low, body, halo, nylon = BEDS[ch]
            intro = scene == "window"
            out = scene == "window_again"
            middle = scene == "suspended"
            lift = scene in ("open", "after")
            last = out and pos == count - 1
            bare = (
                (intro and pos == 0) or (out and pos >= 2) or (middle and pos in (1, 2))
            )

            # Repeat the whole timing pocket. Late eighth at 84 under the long notes;
            # the thumb and left brush sit a few ms either side of it.
            def put(who, slot, key, hold, vel, lag=0, *, at=at):
                late = (0, 1, 4, 9, 15, 10, 5, 3)[slot % 8]
                t = at + 24 * slot + late + lag
                assert at <= t < at + LOOP and 0 < vel <= 1, (who, slot, vel)
                voices[who].append((t, pitch(key), round(hold * 24), round(vel, 3)))

            # Take the mallet away one note at a time. The reflection fills
            # those exact holes and stretches the notes into each other.
            veil = {
                "near": (0, 0, 2, 4),
                "widen": (3, 2, 4, 3),
                "far": (2, 1, 0, 1),
                "suspended": (1, 3, 2, 0),
                "turn": (3, 2, 1, 0),
                "after": (0, 3, 4, 3),
                "window_again": (2, 1, 0, 0),
            }.get(scene, (0,) * 4)[pos]
            for j, (slot, n, d, v) in enumerate(LIGHT):
                amp = touch * v * (1, 0.94, 1.02, 0.96)[pos]
                if lift and j in (0, 3):
                    amp *= 0.70 if pos % 2 else 0.79
                if (2, 0, 1, 3)[j] < veil:
                    put(
                        "film",
                        slot,
                        n + 12 * octave,
                        min(20, d + 8),
                        min(0.99, amp * 1.29),
                        1,
                    )
                    if j in (1, 2) or veil == 4:
                        continue
                    amp *= 0.52
                put(
                    "glass",
                    slot,
                    n + 12 * octave,
                    d * (1.22 if bare else 1),
                    amp,
                    (0, 1, 0, 2)[j],
                )
                if (lift and j in (0, 3)) or (octave and not bare):
                    put(
                        "under",
                        slot,
                        n - 12 if not octave else n,
                        d + 0.5,
                        0.68 * amp,
                        3,
                    )
            # Two measures of light travelling backwards. At first it is just
            # the tail of a pitch. On the way home it has taken over the
            # answering phrase. Stretch it across the break in the drums.
            tide = (
                (scene == "near" and pos >= 2)
                or (scene == "widen" and pos == 0)
                or scene == "after"
            )
            # The four-note answer begins running a little ahead of its
            # reflection. Two dotted beats then a shorter step into F#.
            # Move the start round by half a beat each time; at the far
            # window the end of the phrase meets the first note of the call.
            circle = row * 4 + pos
            slip = (0, 0, 0, 0, 0, 4, 8, 12, 16, 12, 8, 4)
            running = 2 <= circle < 16 or 18 <= circle < 28 or 30 <= circle < 35
            if running:
                start = 32 - slip[(circle - 2) % 12]
                # Keep the question intact; when its register falls, the
                # answer passes over it and the lower hand stays in place.
                register = 12 if 12 <= circle <= 18 else 0
                for j, (gap, key) in enumerate(
                    zip((0, 12, 24, 32), (64, 59, 62, 66), strict=True)
                ):
                    if circle == 2 and j != 0 or circle == 3 and j >= 2:
                        continue
                    if (tide and j in (0, 2)) or (circle in (19, 31, 34) and j == 3):
                        continue
                    spot = start + gap
                    # The last F# is the next downbeat itself. Let the mallet
                    # strike for both hands instead of doubling that note.
                    if spot == 64:
                        continue
                    bright = (1, 0.72, 0.91, 0.68)[j]
                    put(
                        "round",
                        spot,
                        key + register,
                        (9, 7, 6, 11)[j],
                        bright
                        * (0.57 if register else 0.79)
                        * (0.65 if out or intro else 1),
                        4,
                    )
                    if circle >= 8 and not tide and not out and j in (0, 2):
                        put("trace", spot + 4, key + register, 4, bright * 0.46, 2)
            if tide:
                # A single countermelody knitted from the reflection.
                replies = [
                    [(37, 64, 17), (58, 59, 6)],
                    [(35, 62, 19), (55, 66, 8)],
                    [(32, 64, 16), (50, 59, 12)],
                    [(34, 62, 16), (51, 66, 12)],
                ]
                for i, key, h in replies[pos]:
                    put("film", i, key, h, 0.81 if scene == "after" else 0.67)
            if (
                not tide
                and not running
                and not last
                and (not intro or pos > 0)
                and not (veil >= 3 or (middle and pos == 2))
            ):
                # The motor becomes a slow second voice as the room opens.
                for j, (slot, n, d, v) in enumerate(ECHO):
                    if (dust == 1 and j in (1, 2)) or (pos == 3 and j == 3):
                        continue
                    if scene == "open" and pos == 1 and j in (1, 2):
                        continue
                    if scene == "after" and pos >= 2 and j == 3:
                        n = 64
                    put(
                        "under",
                        slot,
                        n + 12 * int(scene == "open" and pos >= 2),
                        d,
                        v * (1 if lift else 0.81),
                        3,
                    )
            if last:
                # Let the rubbed edge carry the last C out past the strike.
                put("glass", 30, 72, 10, 0.60)
                put("round", 31, 60, 12, 0.57, 3)
            # Four very slow bass steps. Thumb repeats two notes, a fifth apart.
            if not (intro and pos == 0):
                bass = low + 12 if (middle and pos < 3) or (out and pos >= 2) else low
                put(
                    "water",
                    0,
                    bass,
                    44 if last else (24 if bare else 12),
                    0.70 if bare else 0.86,
                    3,
                )
                if not last:
                    if not bare:
                        put("water", 20, bass, 7, 0.62, 2)
                    put("water", 32, bass, 19 if bare else 11, 0.78, 3)
                    if not bare and not tide and not (running and pos % 2):
                        put("water", 46, bass + 7, 4, 0.54, 1)
                        put("water", 52, bass, 8, 0.69, 1)
            # Breathing synth. Leave the first half of the beat for the stick.
            if not last:
                put("haze", 0, body, 58, 0.73 if not middle else 0.84, 5)
                if row >= 2 or pos >= 2:
                    put(
                        "mist",
                        16 if not middle else 0,
                        halo,
                        39 if not middle else 55,
                        0.74 if lift or middle else 0.53,
                    )
            else:
                put("haze", 0, (48, 55, 59), 31, 0.62)
            # Tie the thumb to every third late eighth. Eight in a turn,
            # twelve in a tune: the F# meets the first offbeat again only
            # after three turns. Keep playing through the empty bar-end.
            spoke = 4 <= circle < 16 or 20 <= circle < 32
            if spoke:
                eighth = (circle - (4 if circle < 16 else 20)) * 8
                for j in range(8):
                    step = eighth + j
                    if step % 3:
                        # The lower string answers in the gap after D,
                        # then after E as well on the approach to the lift.
                        # Leave it out on the last two phrases each way.
                        if step // 12 < 6 and (
                            step % 12 == 5 or step % 12 == 11 and 2 <= step // 12 <= 4
                        ):
                            put(
                                "thumb",
                                4 + 8 * j,
                                nylon[0 if step % 12 == 5 else 1],
                                3.5,
                                0.56,
                                2,
                            )
                        continue
                    phrase, k = divmod(step // 3, 4)
                    note = (66, 62, 59, 64)[k]
                    # In the middle the hand drops below the low mallet,
                    # then on the return its harmonic goes the other way.
                    if phrase >= 5 and not lift:
                        note -= 12
                    slot = 4 + 8 * j
                    put(
                        "thumb",
                        slot,
                        note,
                        (8, 5, 7, 10)[k],
                        (0.57, 0.58, 0.64, 0.65)[k] * (0.84 if slot == 4 else 1),
                        2,
                    )
                    if phrase >= 2 or circle >= 20:
                        put(
                            "spoke",
                            slot + 2,
                            note + 12,
                            (7, 5, 6, 9)[k],
                            0.46 if lift else 0.42,
                            3,
                        )
            # Return to the original two notes as the window closes.
            if ((not bare and not middle) or (middle and pos == 3)) and not (
                tide and pos == 3
            ):
                offsets = (4, 12, 20, 28, 36, 44, 52, 60)
                indices = (0, 2, 1, 2, 0, 2, 1, 2)
                for j, (slot, k) in enumerate(zip(offsets, indices, strict=True)):
                    if (dust == 1 and j not in (4, 5, 6)) or (
                        dust == 2 and j in (2, 6)
                    ):
                        continue
                    accent = (at // (2 * Q) + j) % 3 == 0
                    if spoke:
                        continue
                    put(
                        "thumb",
                        slot,
                        nylon[k],
                        4.6 if accent else 2.6,
                        0.75 if accent else 0.51,
                        2,
                    )

            # Digital print of the very same pitches: little decelerating grains
            # folded into the space BEFORE their sources the next time round.
            if not last:
                for j, (slot, key) in enumerate(
                    ((28, 76), (31, 71), (50, 74), (55, 78))
                ):
                    if dust == 1 and j != 2:
                        continue
                    if dust == 2 and j == 0:
                        continue
                    if (
                        (middle and pos == 1)
                        or (tide and pos == 3)
                        or (running and j in (1, 2))
                    ):
                        continue
                    put("print", slot, key, 2.25, 0.58 if j in (0, 2) else 0.47)
                    if dust >= 3 and not spoke or (scene == "turn" and j == 3):
                        put("print", slot + 1, key, 1, 0.34)
                    if dust == 4 and j >= 2 and pos in (0, 2):
                        put("print", slot + 3, key, 1.5, 0.23)
            # A steady kick and soft crack on two and four. The intervening
            # ghost notes are the only thing that changes beneath the hook.
            if not bare:
                step = pulse if not intro else (0.5, 0.55, 0.71, 0.81)[pos]
                if middle:
                    step = 0.53
                if out:
                    step = (0.84, 0.65, 0.35, 0.22)[pos]
                beat = (0, 14, 20, 32, 46, 52) if dust >= 3 else (0, 20, 32, 52)
                if middle or intro and pos == 1:
                    beat = (0, 32)
                for slot in beat:
                    a = 0.96 if slot % 32 == 0 else 0.78 if slot % 32 == 20 else 0.48
                    put("kick", slot, 36, 4, step * a)
                    kicks.append(voices["kick"][-1][0])
                if not middle:
                    for slot in (8, 24, 40, 56):
                        if tide and slot >= 32 and pos in (1, 3):
                            continue
                        put(
                            "skin",
                            slot,
                            "s",
                            3,
                            (0.65 if slot % 32 == 8 else 0.54) * step,
                            3,
                        )
                        put(
                            "fold",
                            slot,
                            63,
                            2,
                            (0.65 if slot % 32 == 8 else 0.53) * step,
                            1,
                        )
                    for j, slot in enumerate(range(0, 64, 4)):
                        if tide and pos == 3 and slot >= 32:
                            continue
                        if j % 2 == 0 and (
                            dust <= 2 or scene == "open" and pos in (1, 3)
                        ):
                            continue
                        put(
                            "silk",
                            slot,
                            "h" if j % 4 != 3 else "hp",
                            2,
                            (0.7 if j % 2 else 0.41) * step,
                            1,
                        )
                    if (
                        dust >= 3
                        and not tide
                        and not (scene == "open" and pos in (1, 3))
                    ):
                        for j, slot in enumerate((6, 15, 22, 30, 38, 47, 54, 62)):
                            put(
                                "silk",
                                slot,
                                "h",
                                1,
                                (0.32, 0.47, 0.29, 0.38)[j % 4] * step,
                            )
                        for slot in (18, 50) if pos != 3 else (18, 43, 58, 61):
                            put("skin", slot, "s", 1.2, 0.37 * step, 1)
                if not intro and not out and not (tide and pos % 2):
                    for slot in (4, 36) if dust != 4 else (4, 20, 36, 52):
                        if (
                            middle
                            and pos == 0
                            and slot == 4
                            or dust == 4
                            and slot in (20, 52)
                        ):
                            continue
                        put("sweep", slot, "sw", 9 if dust < 4 else 5, 0.34 * step, 3)
            at += LOOP

    # Slip over the rim. Pick up the E just after the nylon speaks.
    # Anticipate the next thumb by a quarter of its three-beat stride.
    # At first this is only the E. Let the F# carry over its own attack,
    # then follow it to D. A leap to B takes us to the upper air.
    def arc(t, n, slots, velocity):
        voices["rim"].append((t, pitch(n), round(slots * 24), velocity))

    for start, lengths in (
        (4, (1, 2, 0, 2, 3, 0, 4, 1)),
        (20, (2, 4, 0, 2, 4, 0, 2, 1)),
    ):
        for cycle, length in enumerate(lengths):
            # Each turn of the thumb lasts 96 sixteenths. It sounds
            # in two registers, but when the thumb goes down,
            # the flute stays in the same register.
            e = start * LOOP + (cycle * 96 + 76) * 24 + 17
            assert any(t == e and n in ("E3", "E4") for t, n, _, _ in voices["thumb"])
            # Only the complete turns reach the upper octave. Leave a
            # full cycle empty when the low strings take the weight.
            high = start == 20 and length == 4
            for j, (gap, n, hold, v) in enumerate(
                (
                    (6, 64, 11, 0.57),
                    (18, 66, 18, 0.61),
                    (42, 62, 17, 0.55),
                    (66, 71, 14, 0.48),
                )[:length]
            ):
                arc(e + gap * 24, n + (12 if high and j < 3 else 0), hold, v)
    # The thumb stops for four turns. Keep counting in threes at half
    # speed; let the last six quick beats breathe before the brushes come back.
    for i, n in enumerate((66, 62, 71, 64, 66, 62, 71, 76, 78, 74)):
        arc(
            16 * LOOP + (4 + 24 * i) * 24 + 17,
            n,
            (17, 12, 14, 20)[i % 4],
            (0.53, 0.46, 0.42, 0.57)[i % 4],
        )

    # Take the D from the last answering phrase, but leave its landing
    # to the glass and rubbed bar here, and to the flute on Towpath.
    arc(35 * LOOP + 4 * 24 + 17, 62, 25, 0.5)

    # Let the breath take the place of the passing gleam. Keep the
    # original nylon motion and the unbroken mallet question.
    for name in ("print", "spoke", "mist"):
        retain = []
        for t, n, d, v in voices[name]:
            if name == "mist":
                if 16 * LOOP <= t < 20 * LOOP:
                    continue
                if any(t <= a < t + d for a, *_ in voices["rim"]):
                    d = min(d, 19 * 24)
            elif any(
                a - 3 * 24 <= t < a + length + 3 * 24
                for a, _, length, _ in voices["rim"]
            ):
                continue
            retain.append((t, n, d, v))
        voices[name] = retain
    # Catch the last rail tap from Night Bus Window. The rest before
    # this song was 724.5 ms. Answer the glass after the same wait,
    # three ticks behind the grid, and learn one more note each time.
    # When the glass goes down, cross over it and halve the wait.
    # After the break get there BEFORE it. On the way home fall back.
    sizes = (
        (1, 2, 3, 4),
        (4, 1, 2, 3),
        (4, 2, 4, 1),
        (4, 2, 0, 0),
        (0, 0, 0, 0),
        (0, 1, 2, 1),
        (3, 4, 2, 1),
        (1, 4, 0, 3),
        (4, 3, 1, 0),
    )
    for circle, size in enumerate(k for row in sizes for k in row):
        crossed = 12 <= circle < 16
        early = 20 <= circle < 32
        wait = -8 if early else 4 if crossed else 8
        for j, (slot, n, _, _) in enumerate(LIGHT[:size]):
            base = circle * LOOP + slot * 24
            t = base + wait * 24 + (3, 14, 4, 11)[j]
            length = (3 if not early else 6, 2, 4, 7)[j] * 24
            key = pitch(n if crossed else n - 12)
            # The rubbed bar already plays two of these pickups.
            if any(abs(q[0] - t) <= 2 and q[1] == key for q in voices["round"]):
                continue
            voices["catch"].append((t, key, length, (0.55, 0.44, 0.46, 0.51)[j]))
            # Trade the octave strike for the delayed one. Make holes
            # in the little digital trail rather than turn up the tap.
            for name in ("under", "spoke") if early else ("under", "print", "spoke"):
                voices[name] = [
                    q
                    for q in voices[name]
                    if not (
                        (name == "under" and 0 <= q[0] - base < 24)
                        or (name != "under" and t - 48 <= q[0] < t + length)
                    )
                ]
    # Play the same distance once more. Let the low C ring through
    # the rubbed note so the reed in Towpath can take over.
    c, note, _, _ = voices["glass"][-1]
    assert note == "C5"
    voices["catch"].append((c + 2 * Q + 3, "C4", Q, 0.44))
    # Undertow. A turn of the glass becomes four turns on a single
    # string. Keep the first downbeat of each on the root. The first
    # F sharp leans into G. Answer with two notes, then all four.
    # Dip the F sharp down when the glass goes low. For the flute's
    # long solo put the roots back, then read the answer backwards.
    down = (42, 38, 35, 40)
    up = down[::-1]
    replies = {
        3: 30,
        4: 42,
        5: 38,
        **dict(enumerate(down, 8)),
        **dict(enumerate((30, 38, 35, 40), 12)),
        **dict(enumerate(up, 20)),
        **dict(enumerate(up, 24)),
        **dict(enumerate(up, 28)),
        32: 30,
    }
    tide_line = []
    for t, n, d, v in voices["water"]:
        i, within = divmod(t, LOOP)
        slot = within // 24
        if i in replies:
            note = replies[i]
            # Move the reply forward one beat, then two more, like the
            # rail tap above it. Let the second half of the bar open
            # up, rather than doubling the foot on the way back.
            start = 20 if 28 <= i < 32 else 32
            if slot == start:
                n = pitch(note)
                v = 0.72 if note >= 40 else 0.76
                d = (
                    12 if start == 20 else 15 if i in (10, 14, 21, 23, 25, 27) else 19
                ) * 24
                if i in (3, 32):
                    t = i * LOOP + 52 * 24 + 16
                    d = 12 * 24
                else:
                    if 24 <= i < 28:
                        t -= 4 * 24 - 15
                    # Let a little of the mallet into the bass. At first
                    # catch just D; then the first two notes, then all
                    # four. The F sharp drops all the way to the low bar.
                    # Walk back in reverse and lose the top one pair at
                    # a time. Give up the glitter where the stick lands.
                    if i in (5, 8, 9, 24, 25, 28) or 12 <= i <= 15 or 20 <= i <= 23:
                        for lane in ("under", "print", "spoke"):
                            voices[lane] = [
                                q
                                for q in voices[lane]
                                if not t - 8 * 24 <= q[0] < t + 8 * 24
                            ]
                        voices["under"].append(
                            (t + 4, pitch(note + 24), 7 * 24, 0.56 if i < 16 else 0.49)
                        )
            elif slot == 20 and (8 <= i < 16 or 20 <= i < 28):
                d = 12 * 24
            elif slot == 32 and start == 20:
                d = 15 * 24
            elif slot >= 46:
                continue
        tide_line.append((t, n, d, v))
    voices["water"] = tide_line

    # One wheel. A note goes through several pairs of hands. Pick
    # the next string at the instant that the finger comes away from
    # the bar, or open the flute where the thumb lifts. Begin on E,
    # go round all four, then follow the tune up to the high bars
    # when the string drops an octave. No extra attacks.
    hands = ("under", "thumb", "rim", "round", "catch")
    for hand in hands:
        voices[hand].sort()
    for note in ("E4", "F#4", "D4", "B3", "E5", "F#5", "D5", "B4"):
        chain = sorted(
            (t, hand, i)
            for hand in hands
            for i, (t, key, _, _) in enumerate(voices[hand])
            if key == note
        )
        for (t, hand, i), (u, other, j) in itertools.pairwise(chain):
            if hand == other or u - t < 28:
                continue
            seq = voices[hand]
            nxt = seq[i + 1][0] if i + 1 < len(seq) else at
            _, _, d, v = seq[i]
            old = min(t + d, nxt)
            if u > nxt or u - old > 193:
                continue
            # Four of the five players have long tails. The new
            # hand takes less weight, so it sounds more like one
            # note changing colour than two people playing it.
            # When the thumb comes back after the break, keep
            # its string humming under the first breath. Open the
            # overlap a little earlier on each pair of turns.
            lap = 0
            if other == "rim" and hand == "thumb" and u >= 20 * LOOP:
                lap = min(16, 4 + 2 * ((u // LOOP - 20) // 2))
            if other in ("catch", "under") and hand == "round" and u >= 20 * LOOP:
                lap = 16
            seq[i] = (t, note, min(nxt - t, u - t + lap), v)
            _, _, length, weight = voices[other][j]
            take = 0.74 if other == "catch" else 0.83 if other != "rim" else 0.93
            if other in ("catch", "under") and u >= 20 * LOOP:
                take = 0.97
            voices[other][j] = (u, note, length, round(weight * take, 3))

    # When the thumb is still, let the flute set the pace. Rub the
    # other end of the bar at the exact end of each breath. Play
    # F# D B E through the rests. The first reply is short; by the
    # second time it reaches nearly to the start of the next breath.
    # Shorten the last B so the bar can climb to E before the
    # high flute takes over. The other end of this E is already
    # lined up with the next breath.
    voices["rim"] = [
        (t, n, 6 * 24 if 18 * LOOP <= t < 18 * LOOP + 6 * Q else d, v)
        for t, n, d, v in voices["rim"]
    ]
    solo = [
        (t, n, d) for t, n, d, _ in voices["rim"] if 16 * LOOP <= t < 18 * LOOP + 6 * Q
    ]
    assert [n for _, n, _ in solo] == ["F#4", "D4", "B4", "E4", "F#4", "D4", "B4"]
    for (t, n, d), slots, weight in zip(
        solo,
        (3, 6, 7, 3, 6, 10, 0),
        (0.31, 0.34, 0.36, 0.39, 0.39, 0.43, 0.45),
        strict=True,
    ):
        start = t + d
        end = start + 24 * slots if slots else 18 * LOOP + 32 * 24 + 4
        assert end > start
        voices["round"].append((start, n, end - start, weight))
    # Through glass. The little digital trace of the bar used to
    # catch E and D. Fill in the other two notes in between the
    # player's hands, in threes like the flute. The four notes
    # now run backwards: E B D F#. Keep the middle breath free.
    reflection = []
    for left, right in zip(voices["trace"][::2], voices["trace"][1::2], strict=True):
        t, e, d, v = left
        u, note, length, w = right
        turn = t // LOOP
        assert u - t == 6 * Q and (e[0], note[0]) == ("E", "D")
        b, top = ("B4", "F#5") if e == "E5" else ("B3", "F#4")
        if turn == 20:
            # Just a glint of the low G. Leave it at the change
            # of bass and let the mallet answer the finger on D.
            e, d = "G4", 82
        if turn == 24:
            # The low E is earlier this time. Turn the reflection
            # round and start on D, just after the E has arrived.
            t += 24
            e, note = note, e
        reflection.append((t, e, d, v))
        if turn in (10, 11, 12, 13, 14, 19, 20, 21, 22, 23, 24, 25, 26):
            reflection.append((t + 3 * Q, b, Q + 36, round(0.86 * v, 3)))
        reflection.append((u, note, length, w))
        if turn in (12, 13, 14, 20, 21, 22, 23, 24, 25):
            reflection.append((u + 3 * Q, top, Q + 72, round(0.90 * w, 3)))
    # At first the grain catches only the very end of the bar.
    # Give it the B for the climb. Pull it away completely when
    # the piano chord and thumb already hold the B between them.
    # On the way home pass D across as well. Keep the turn at
    # the lift and the flute's seven answers exactly where they are.
    hand = voices["round"]
    grains = []
    for t, n, d, v in reflection:
        turn = t // LOOP
        if turn == 26 and n == "B3":
            continue
        if turn == 21 and n == "B3":
            # Wait for the low mallet to leave the note.
            t += 77
            d -= 77
        if n == "F#4" and turn in (22, 25):
            t += 2
            d -= 2
        for j, (start, key, length, weight) in enumerate(hand):
            if key != n or not start < t < start + length:
                continue
            # Leave the long E climbing into the high flute.
            if turn in (9, 15, 18, 27) or n.startswith("F#"):
                break
            # Keep the D that bridges the end of the bass and
            # the little answer. On the first pass let the thumb
            # pass its F# straight into the D. Give this bar a
            # little room under the grain before letting it go.
            if n == "D4" and turn in (21, 22, 23, 25):
                if turn == 21:
                    start -= 2
                lap = {21: 65, 22: 35, 23: 24, 25: 0}[turn]
                hand[j] = (start, key, t - start + lap, weight)
                break
            if n[0] == "B" and turn in (11, 12, 13, 14, 23, 25):
                hand.pop(j)
                v = round(1.54 * v, 3)
            else:
                hand[j] = (start, key, t - start, weight)
                d = max(d, start + length - t)
                v = round(1.25 * v, 3)
            break
        # On the last complete turn let the grain fall through
        # the wooden F# rather than sitting on top of the thumb.
        if n == "F#4" and turn == 26:
            n, d = "F#3", 2 * Q
        grains.append((t, n, d, v))
    voices["trace"] = grains
    # Turn it over. Take the flicker off the surface of the
    # long notes. Let it strike first and tip into the bar.
    # On the way back let the two little strikes become one.
    flicker = []
    for t, key, d, v in voices["print"]:
        turn, pos = divmod(t, LOOP)
        if key == "F#5" and turn in (8, 12, 20, 21, 24):
            if pos != 1323:
                continue
            enter = 1442 if turn == 21 else 1348
            if turn == 21:
                # Catch the edge of the bar and give it to Trace.
                t += 40
            d = turn * LOOP + enter - t
        if key == "E5" and turn in (26, 29):
            d = (728 if turn == 26 else 747) - pos
        if turn == 29 and pos == 1323:
            # Play the high F sharp right on the high D's lift.
            # The low answer has time to swell before the turn.
            t, d = t - 65, 65
        flicker.append((t, key, d, v))
    voices["print"] = flicker

    # Two identical E's, twelve bars apart. Pass the first to
    # D on the spoke. Hold on to the second for a fraction
    # more: E B D. Fold the D in half into the lower octave.
    for lane in ("glass", "spoke", "film"):
        part = []
        for t, key, d, v in voices[lane]:
            turn, pos = divmod(t, LOOP)
            if lane == "glass" and key == "E5" and turn in (26, 29):
                d = 687 - pos
            elif lane == "spoke" and turn == 29 and pos == 728:
                t, d = turn * LOOP + 801, 48
            elif lane == "film" and turn == 29 and pos == 849:
                # Let D out where the high print picks it up.
                # Keep the low F sharp on the beat of its print's lift.
                d = 1204 - pos
            part.append((t, key, d, v))
        voices[lane] = part
    # A little slower on the way out. Send Glass through Film
    # on the same E. Answer B D on the thumb's high string.
    # The grain of glass settles back into the rubbed bar.
    # Leave more time for each second sound on the repeat.
    for turn in (32, 33):
        base = turn * LOOP
        lift = 723 if turn == 32 else 715
        for j, (t, n, d, v) in enumerate(voices["glass"]):
            if t == base + 516:
                voices["glass"][j] = (t, n, lift - 516, v)
                voices["film"].append((base + lift, n, 900 - lift, 0.49))
        for j, (t, n, d, v) in enumerate(voices["round"]):
            if t // LOOP != turn:
                continue
            if n in ("B3", "D4"):
                tail = 72 if turn == 32 else 96
                voices["round"][j] = (t, n, d - tail, v)
                voices["spoke"].append(
                    (t + d - tail, "B4" if n == "B3" else "D5", tail, 0.43)
                )
            if n == "F#4":
                voices["print"].append((t - 48, "F#5", 48, 0.44))
    # Other side. Stop the rubbed edge just as the other side
    # takes the note. Three F sharps, then E and F sharp. Leave
    # the two sides sounding together on the last C.
    passed = 0
    for j, (t, n, d, v) in enumerate(voices["round"]):
        if n in ("E4", "F#4") and any(
            a == t + d - 16 and key == n for a, key, _, _ in voices["catch"]
        ):
            voices["round"][j] = (t, n, d - 16, v)
            passed += 1
    assert passed == 5

    # Let the low B go as D begins. The first two are a long
    # way apart. Then bring the answers round twice in a row
    # and catch the high D instead on both of them.
    for j, (t, n, d, v) in enumerate(voices["thumb"]):
        turn, pos = divmod(t, LOOP)
        if n == "B3" and (turn, pos) in ((4, 1265), (26, 1265), (32, 1073), (33, 1073)):
            high = turn >= 32
            part, key = ("spoke", "D5") if high else ("round", "D4")
            lift = next(
                a for a, note, _, _ in sorted(voices[part]) if note == key and a > t
            )
            assert lift - t == {32: 155, 33: 50}.get(turn, 83)
            voices["thumb"][j] = (t, n, lift - t, v)

    # The returning high flash gives the note up to its
    # lower octave. The first time, bring it straight back.
    for j, (t, n, d, v) in enumerate(voices["print"]):
        if n == "F#5" and any(
            a == t + 24 and key == "F#4" for a, key, _, _ in voices["catch"]
        ):
            voices["print"][j] = (t, n, 24, v)

    for j, (t, n, d, v) in enumerate(voices["catch"]):
        if t == 26 * LOOP + 1347:
            assert n == "F#4"
            voices["catch"][j] = (t, n, 49, v)

    # Keep the ringing metal on the first D at each entrance.
    # Let the thumb answer itself on D after the quiet middle.
    # Send the second one the other way: string,
    # bar, then the reflection that used to land with it.
    def give_d(turn, pos, source, dest, length, level, delay=0):
        t = turn * LOOP + pos
        lane = voices[source]
        j = next(j for j, e in enumerate(lane) if e[:2] == (t, "D4"))
        lane.pop(j)
        voices[dest].append((t + delay, "D4", length, level))

    give_d(26, 1348, "round", "thumb", 109, 0.51)
    give_d(27, 1348, "round", "thumb", 109, 0.49)
    give_d(27, 1457, "thumb", "round", 48, 0.54)
    give_d(27, 1457, "trace", "trace", 72, 0.42, 48)
    give_d(34, 964, "round", "thumb", 144, 0.41)

    # Nearer. At each turn of the high F sharp, let the
    # grain take over from the ringing note. The first
    # comes from the bar, the others across the octave.
    high = [t for t, n, _, _ in voices["trace"] if n == "F#5"]
    assert len(high) == 3
    for lane, take in zip(("round", "under", "under"), high):
        for j, (t, n, d, v) in enumerate(voices[lane]):
            if n == "F#5" and t < take < t + d:
                voices[lane][j] = (t, n, take - t, v)
                break
        else:
            raise ValueError("missing high F sharp")

    # One long pickup to the B. Give the first grain back
    # to the mallet, let the second touch D, and the last
    # reach the low key itself. Each comes a little closer.
    targets = (("catch", "F#5"), ("under", "D5"), ("glass", "B3"))
    for i, (take, (lane, key)) in enumerate(zip(high, targets, strict=True)):
        stop = min(t for t, n, _, _ in voices[lane] if n == key and t > take)
        assert 0 < stop - take < Q * 3
        j = next(j for j, (t, _, _, _) in enumerate(voices["trace"]) if t == take)
        voices["trace"][j] = (take, "F#5", stop - take, round(0.39 + i * 0.09, 2))

    # Three eighths. Let the grain's first echo land on the glass
    # with the kick. In between, start the grain with the high F
    # sharp on the rim and land the echo on the plucked string.
    echo = 3 * Q // 2
    for turn in (21, 22, 23):
        bar = (turn + 1) * LOOP
        hand, target = ("thumb", "F#4") if turn == 22 else ("glass", "F#5")
        (stop,) = (
            a for a, key, *_ in voices[hand] if key == target and bar <= a < bar + echo
        )
        for lane in ("trace", "catch"):
            (j,) = (
                i
                for i, (a, key, *_) in enumerate(voices[lane])
                if key == "F#4" and bar - 3 * Q <= a < bar
            )
            a, key, _, level = voices[lane][j]
            if lane == "trace":
                voices[lane][j] = (stop - echo, key, echo, level)
            else:
                voices[lane][j] = (a, key, stop - echo - a, level)

    # The other wheel. Walk the high D, B and E from
    # the guitar to the hammer, bar and flute. Let the
    # second repeat of each one reach the next player.
    spoke = voices["spoke"]
    for start, note, length, hand, answer, joint in (
        (33752, "D5", 120, "catch", "D4", 33902),
        (34328, "B4", 144, "round", "B3", 34483),
        (34904, "E5", 216, "rim", "E5", 35009),
    ):
        (i,) = (i for i, row in enumerate(spoke) if row[0] == start)
        assert spoke[i] == (start, note, length, 0.42)
        (take,) = (x for x, n, _, _ in voices[hand] if n == answer and x == joint)
        span = 3 * Q // 2
        spoke[i] = (take - span, note, span, 0.42)

    return voices, kicks, at


def spell(notes, end):
    seq = sorted(notes)
    result = []
    pos = 0
    for j, (t, n, d, v) in enumerate(seq):
        assert t >= pos, (t, n, pos)
        if t > pos:
            result.append(f"R/{(t - pos) / Q:.9f}b")
        nxt = seq[j + 1][0] if j + 1 < len(seq) else end
        length = min(nxt - t, d, end - t)
        assert length > 0, (t, n, d, seq[j + 1])
        result.append(f"{n}/{length / Q:.9f}b@{v:.3f}")
        pos = t + length
    if pos < end:
        result.append(f"R/{(end - pos) / Q:.9f}b")
    return " ".join(result)


def build():
    parts, kicks, end = arrange()
    tracks = []
    duck = [["0b", 0]]
    for t in kicks:
        duck.extend(
            [
                [f"{(t + i) / Q:.7f}b", k]
                for i, k in ((-7, 0), (1, 1), (19, 0.71), (41, 0))
            ]
        )

    def lane(name, patch, gain, pan, *fx, dip=0):
        t = {
            "name": name,
            "patch": patch,
            "score": spell(parts.pop(name), end),
            "gain": f"{gain}dB",
            "pan": pan,
            "seed": 18415
            if name == "round"
            else 18412
            if name == "film"
            else 18400 + len(tracks) - int(len(tracks) > 1),
            "fx": list(fx),
        }
        if dip:
            t["auto"] = {"draw": {"points": duck}}
            t["fx"].append(
                {
                    "type": "gain",
                    "gain": {
                        "value": "0dB",
                        "mod": [{"src": "auto.draw", "amount": -dip}],
                    },
                }
            )
        tracks.append(t)

    motor = {
        "about": "Wool mallet, slowly turning vanes and a very open tube",
        "synth": {
            "layers": [
                {
                    "type": "bar",
                    "bar": {
                        "kind": "vibraphone",
                        "mallet": 0.18,
                        "motor_hz": 2.8,
                        "motor_depth": 0.36,
                        "pedal": 0.91,
                        "tube": 0.86,
                        "shimmer": 0.4,
                        "decay": 1.65,
                    },
                }
            ],
            "amp": "12ms 0 1 1.1s",
        },
    }
    warm = {
        "about": "Low drift, long breath, one closing filter",
        "synth": {
            "layers": [
                {
                    "type": "analog",
                    "analog": {
                        "kind": "juno",
                        "drift": 0.39,
                        "sub": 0.15,
                        "drive": 0.24,
                        "spread": 0.82,
                        "cutoff": 0.4,
                        "res": 0.14,
                        "mod_amt": 0.34,
                    },
                }
            ],
            "amp": "395ms 2.8s .67 830ms",
        },
    }
    guitar = {
        "about": "Middle of a nylon string, flesh before nail",
        "synth": {
            "layers": [
                {
                    "type": "guitar",
                    "guitar": {
                        "kind": "nylon",
                        "pick_pos": 0.38,
                        "palm": 0.46,
                        "pickup": 0.43,
                        # Centre the bend so both players agree on D.
                        "bend": 0.50,
                        "fret": 0.18,
                        "body": 0.68,
                        "decay": 0.86,
                    },
                }
            ],
            "amp": "17ms 0 1 128ms",
        },
    }
    grain = {
        "about": "The reflection broken into grains of sine and glass",
        "synth": {
            "layers": [
                {"name": "m", "ratio": 3.003, "audible": False},
                {"pm": [{"from": "m", "depth": 0.33}]},
                "sine ratio=2.004 level=-14dB",
            ],
            "amp": "9ms 87ms .22 55ms",
        },
    }
    kick = {
        "about": "Felt on a sine drum",
        "synth": {
            "env": {"drop": {"a": "0ms", "d": "31ms", "s": 0, "r": "4ms"}},
            "pitch": {"value": 0, "mod": [{"src": "env.drop", "amount": 17}]},
            "layers": [
                "sine",
                "tri ratio=1.995 level=-12dB",
                "noise color=pink level=-38dB",
            ],
            "amp": "2ms 183ms 0 21ms",
        },
    }
    fold = {
        "about": "Folded paper against the brush",
        "synth": {
            "layers": [
                "noise color=pink",
                "tri level=-13dB",
                "sine ratio=1.51 level=-19dB",
            ],
            "amp": "4ms 98ms 0 21ms",
        },
    }
    hall = "reverb kind=hall decay=2.85s mix=.28 predelay=32ms"
    room = "reverb kind=room decay=.9s mix=.12 predelay=9ms"
    lane(
        "glass",
        motor,
        -11.5,
        0.11,
        "hp cutoff=220",
        "delay time=3/16 feedback=.26 mix=.19 ping_pong=true tone=3250",
        hall,
    )
    film = {
        "about": "Slow print of the glass. Phase falls away as the note emerges.",
        "synth": {
            "env": {"blur": {"a": "4ms", "d": "280ms", "s": 0.07, "r": "210ms"}},
            "layers": [
                {"name": "m", "ratio": 2.01, "audible": False},
                {
                    "pm": [
                        {
                            "from": "m",
                            "depth": {
                                "value": 0.21,
                                "mod": [{"src": "env.blur", "amount": 0.78}],
                            },
                        }
                    ]
                },
                "tri ratio=.997 level=-10dB",
                "sine ratio=2.004 level=-15dB",
            ],
            "amp": "78ms 510ms .41 565ms",
        },
    }
    lane(
        "film",
        film,
        -10,
        -0.14,
        "hp cutoff=184",
        "lp cutoff=2960",
        "delay time=3/8 feedback=.36 mix=.44 ping_pong=true tone=1920",
        "reverb kind=hall decay=4.8s mix=.46 predelay=18ms",
        dip=1.8,
    )
    lane("under", motor, -14, -0.24, "hp cutoff=180", "chorus rate=.29 mix=.17", hall)
    lane(
        "haze",
        warm,
        -12,
        -0.04,
        "hp cutoff=148",
        "lp cutoff=2460",
        "chorus rate=.21 mix=.25",
        hall,
        dip=4.7,
    )
    lane("mist", "pad-glass-2", -5, 0.17, "lp cutoff=4930", dip=2.4)
    lane("water", "sub-saturated", -19, 0, "lp cutoff=520", dip=5.3)
    lane("thumb", guitar, -5, -0.14, "hp cutoff=112", "lp cutoff=3650", room)
    lane(
        "print",
        grain,
        -7,
        0.37,
        "hp cutoff=460",
        "delay time=3/16 feedback=.33 mix=.39 ping_pong=true tone=4100",
        hall,
    )
    lane("kick", kick, -5, 0)
    lane("skin", "brush-kit-still-owing", -9, -0.14, "lp cutoff=5700", room)
    lane("fold", fold, -12, 0.09, "hp cutoff=275", "lp cutoff=5350", room)
    lane("silk", "brush-kit-still-owing", -9, 0.29, "lp cutoff=10800")
    lane("sweep", "brush-kit-still-owing", -15, -0.34, "hp cutoff=800", hall)
    # Draw the edge of a soft stick along the bar. Borrow the vanes'
    # rate, but make the struck sound bloom slowly from a bent partial.
    rim = {
        "about": "The reverse of the aluminium bar. Two beating partials emerge behind its rubbed edge.",
        "synth": {
            "env": {"rub": {"a": "29ms", "d": "208ms", "s": 0, "r": "100ms"}},
            "layers": [
                {"name": "friction", "ratio": 4.018, "audible": False},
                {
                    "pm": [
                        {
                            "from": "friction",
                            "depth": {
                                "value": 0.06,
                                "mod": [{"src": "env.rub", "amount": 0.24}],
                            },
                        }
                    ]
                },
                "sine ratio=.995 level=-5dB",
                "sine ratio=4.006 level=-12dB",
                "sine ratio=4.018 level=-16dB",
                "noise color=pink level=-39dB",
            ],
            "amp": "118ms 480ms .56 490ms",
        },
    }
    lane(
        "round",
        rim,
        -11,
        0.25,
        "hp cutoff=192",
        "tremolo rate=2.8hz depth=.4",
        "tape drive=.17 warmth=.5",
        hall,
        dip=1.4,
    )
    lane(
        "trace",
        grain,
        -13,
        -0.32,
        "hp cutoff=480",
        "crush bits=10 rate=12500 mix=.34",
        "delay time=3/8 feedback=.21 mix=.32 tone=2170 ping_pong=true",
        hall,
    )
    spoke = {
        "about": "An octave riding on the nylon. A slightly flat third partial as the thumb comes away.",
        "synth": {
            "layers": [
                "sine",
                "tri ratio=2.006 level=-17dB",
                "sine ratio=2.989 level=-21dB",
                "noise color=pink level=-39dB",
            ],
            "amp": "48ms 364ms .26 280ms",
            "env": {"give": "2ms 217ms 0 20ms"},
            "pitch": {"value": 0, "mod": [{"src": "env.give", "amount": 0.18}]},
        },
    }
    lane(
        "spoke",
        spoke,
        -13,
        0.24,
        "hp cutoff=216",
        "crush bits=11 rate=18300 mix=.23",
        "delay time=3/16 feedback=.19 tone=2480 mix=.23 ping_pong=true",
        hall,
    )
    lane(
        "rim",
        "towpath-kite",
        -12.5,
        -0.06,
        "hp cutoff=191",
        "peak cutoff=844 q=1.2 gain=-1.9dB",
        "lp cutoff=3890",
        "peak cutoff=1880 q=1.2 gain=-4.6dB",
        "tape warmth=.5 drive=.12",
        hall,
        dip=1.2,
    )
    lane(
        "catch",
        "night-bus-window-rail",
        -11.5,
        -0.21,
        "hp cutoff=185",
        "lp cutoff=3390",
        "tape drive=.13 warmth=.56",
        hall,
    )
    assert not parts
    return {
        "meta": {
            "title": "The Long Way Round",
            "artist": "chirpers",
            "track": 4,
            "album": "Swifts at the Lights",
            "year": 2026,
        },
        "about": "The same four notes come back in the reflection.",
        "tempo": BPM,
        "event_stable": True,
        "ceiling": "-1.3dB",
        "tail": "0s",
        "tracks": tracks,
        "master": {
            "auto": {
                "land": {
                    "points": [
                        ["0b", 0],
                        [f"{end / Q - 1.44}b", 0],
                        [f"{end / Q - 0.04}b", 1],
                    ]
                }
            },
            "fx": [
                "hp cutoff=28",
                "glue threshold=-16dB ratio=1.6 attack=27ms release=114ms mix=.69",
                "gain gain=3.5dB",
                "limiter ceiling=-1.4dB release=105ms",
                "gain gain=2.7dB",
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
        else Path(__file__).resolve().parents[3] / "songs/chirpers18-t4.yaml"
    )
    path.write_text(json.dumps(build(), indent=2) + "\n")
