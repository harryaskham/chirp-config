"""The Long Way Round · The first glint.

The reflection runs at two thirds the speed of the horses. Let the first
four meetings pass before the reflection goes. The two halves of the tune
run in opposite directions; on the last straight you can hear both at once.
"""

import json
import sys
from collections import defaultdict
from pathlib import Path

Q = 96
OUTSIDE = True
BACK = False
LATE = False
TEMPO = [
    {"at": 0, "bpm": 168, "ramp": False},
    {"at": 128, "bpm": 168, "ramp": False},
    {"at": 160, "bpm": 176, "ramp": True},
    {"at": 224, "bpm": 176, "ramp": False},
    {"at": 240, "bpm": 148, "ramp": True},
    {"at": 288, "bpm": 148, "ramp": False},
    {"at": 336, "bpm": 168, "ramp": True},
    {"at": 416, "bpm": 168, "ramp": False},
    {"at": 448, "bpm": 180, "ramp": True},
    {"at": 512, "bpm": 180, "ramp": False},
    {"at": 544, "bpm": 132, "ramp": True},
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


def arrange():
    parts = defaultdict(list)
    # One root per four bars. A second player steals the reply from the
    # glass at the middle. Leave the third out of the last open C.
    roots = "ggcegecagdegcabacegbdegcagdegeacggp"
    assert len(roots) == 35
    for j, ch in enumerate(roots):
        b = 16 * j
        root, body, halo, nylon = BEDS[ch]
        goal = BEDS[roots[(j + 1) % len(roots)]][0]
        edge = 160 <= b < 224
        bare = 240 <= b < 288
        return_run = 336 <= b < 448
        outside = 448 <= b < 512
        coast = b >= 512
        last = b == 544
        brake = b == 224
        open_air = b in (0, 64, 144, 224, 272, 336, 416, 512)
        touch = (
            0.86
            if bare
            else 0.91
            if coast or b < 32
            else 0.97
            if edge or outside
            else 0.93
        )

        def put(k, i, n, d, v, lag=0, *, b=b):
            # Slots are sixteenths, lengths and offsets 96ths of a beat.
            t = b * Q + i * 24 + lag
            assert b * Q <= t < (b + 16) * Q and 0 < v <= 1, (k, t, n, d, v)
            parts[k].append((t, pitch(n), d, round(v, 3)))

        # The wide call, the low answer. Keep the first turn the listener
        # knows, including the tiny D to B step before the first long E.
        high = (78, 74, 71, 76)
        low = (64, 59, 62, 66)
        call = (0, 12, 15, 21)
        reply = (36, 44, 47, 56)
        if j % 4 == 2 and not last:
            call = (0, 10, 13, 20)
        if j % 4 == 3:
            reply = (34, 42, 45, 53)
        if return_run:
            high, low = low, high
        if last:
            low = (64, 59, 62, 60)
            reply = (28, 34, 38, 44)
        for side, (notes, slots) in enumerate(((high, call), (low, reply))):
            goes_up = notes[0] == 64
            for i, (n, s) in enumerate(zip(notes, slots)):
                d = (160, 59, 89, 241)[i] if not goes_up else (108, 52, 110, 151)[i]
                v = (0.84, 0.66, 0.72, 0.80)[i] * touch
                lag = (0, 0, 3, 5)[i] if not side else (0, 4, 3, 5)[i]
                if i == 3 and last and side:
                    put("round", s, 60, 413, 0.74)
                    put("glass", s, 72, 270, 0.58, 3)
                    continue
                k = "under" if goes_up else "glass"
                if bare or (
                    side
                    and (b in (96, 112, 192, 208, 304, 320) or return_run and j % 2)
                ):
                    k = "thumb"
                    n = n - 12 if n >= 70 else n
                elif i == 3 and (edge or b in (64, 144, 288, 400, 512)):
                    k = "round"
                elif side and i == 1 and j % 3 == 2:
                    k = "print"
                put(k, s, n, d, v, lag)
                if k == "thumb" and i in (0, 2, 3):
                    put("spoke", s, n + 12, min(d, 117), v * 0.63, lag + 3)
                if i == 3 and not bare and (not side or outside):
                    put("film", s, n - 12 if n >= 72 else n, d + 65, 0.39, lag + 7)
                if not bare and (i == 2 and j % 3 == 0 or i == 0 and edge):
                    put("trace", s + 1, n + 12 if n < 70 else n, 45, 0.43, 2)
        if outside:
            # The two views coincide in the last two circuits. Higher and
            # lower attacks part company again before the long downhill.
            for i, (s, n) in enumerate(zip(call if b >= 480 else (6, 16, 19, 27), low)):
                put("spoke", s, n, (108, 43, 104, 208)[i], 0.56, 0 if b >= 480 else 2)
        if last:
            for i, s in enumerate((16, 28, 40, 52)):
                put("copper", s, (36, 43, 38, 36)[i], 163, 0.61)
                if i < 3:
                    put("silk", s, "hp", 23, 0.41, 1)
            put("haze", 14, (48, 55, 62), 924, 0.44)
            put("thumb", 43, 55, 268, 0.53, 1)
            put("rim", 36, 67, 272, 0.42, 1)
            continue
        if not bare:
            if j % 2 == 0 or return_run:
                put("haze", 1, body, 1164, 0.46 if open_air else 0.39)
            if open_air or return_run or outside:
                put("rim", 22, halo[1] + 12, 309, 0.53 if return_run else 0.41, 4)
                if j % 2 == 0:
                    put("rim", 43, halo[0] + 12, 338, 0.45, 3)
            if j % 4 == 1 or b in (160, 224, 480):
                put("film", 2, halo, 318, 0.43, 4)
        else:
            put("round", 2, body[1] + 12, 574, 0.58)
            put("round", 39, halo[0], 354, 0.56)
            put("rim", 21, halo[1], 558, 0.55, 1)

        # A plucked shadow below the horses, riding the bus pulse. Then
        # change to syncopated plucks. Let each downbeat have some give.
        if j == 0:
            for s, n in enumerate((31, 38, 43, 38, 35, 38, 40, 38, 31)):
                put("copper", 6 * s, n, 96 if s % 2 else 119, 0.64 if s % 2 else 0.74)
            put("copper", 58, 38, 78, 0.57, 1)
        else:
            for half in range(2):
                u = 32 * half
                step = root + 7
                if bare:
                    line = [
                        (0, root, 120),
                        (6, step, 53),
                        (10, root + 12, 91),
                        (16, root, 102),
                        (22, step, 53),
                        (27, root + 10 if ch in "ea" else step + 2, 82),
                    ]
                elif edge or b in (288, 304):
                    line = [
                        (0, root, 87),
                        (6, step, 84),
                        (12, root + 12, 69),
                        (18, step, 81),
                        (24, root, 85),
                        (30, goal + 2, 39),
                    ]
                elif coast or brake:
                    line = [
                        (0, root, 186),
                        (10, step, 108),
                        (18, root, 120),
                        (26, root + 12, 98),
                    ]
                else:
                    line = [
                        (0, root, 99),
                        (7 if half else 6, step, 48),
                        (10, root + 12, 81),
                        (16, root, 89),
                        (23, step, 47),
                        (26, goal if half else root + 12, 92),
                    ]
                for z, (i, n, d) in enumerate(line):
                    put(
                        "copper",
                        u + i,
                        n,
                        d,
                        (0.73, 0.53, 0.62, 0.67, 0.52, 0.57)[z] * touch,
                        (0, 2, 1, 4)[i % 4],
                    )
        if not bare and not coast:
            put("water", 0, root, 231, 0.38)
            if j % 2:
                put("water", 32, root, 175, 0.36)
        # Does the chase come from the plucked string arriving early,
        # or the hammer taking three fast steps into the next downbeat?
        if not bare and not last and not coast:
            for half in range(2):
                u = 32 * half
                if half and j % 4 == 2:
                    continue
                if b < 16 and not half:
                    continue
                slots = (7, 14, 19, 26) if not OUTSIDE else (3, 10, 17, 23, 26)
                for z, s in enumerate(slots):
                    n = nylon[(z + half + j) % 3]
                    if OUTSIDE and z in (1, 3):
                        put("catch", u + s, n + 12, 43, 0.49 if z == 1 else 0.42, 2)
                    else:
                        # Leave the nylon thumb to the tune in its solo.
                        use_keys = half and (
                            b in (96, 112, 192, 208, 304, 320) or return_run and j % 2
                        )
                        voice = "key" if use_keys or OUTSIDE and z == 2 else "thumb"
                        put(
                            voice,
                            u + s,
                            n,
                            64 if z == 0 else 45,
                            0.52 if z in (0, 3) else 0.43,
                            (1, 4, 3, 2)[s % 4],
                        )
                        if not OUTSIDE and z == 2:
                            put("catch", u + s + 1, n + 12, 59, 0.46, 2)
        if j % 2 == 0 and not bare:
            put("key", 1, nylon, 176, 0.42, 1)
        if j % 3 == 1 and not bare:
            put("print", 30, 71, 59, 0.47, 2)

    # Playing at the fast tempo even while the old low pulse is present.
    # The hands lift off just before the new strings enter. Give the
    # player rests; keep little cymbals off the two strong brush strokes.
    for b in range(0, 544, 4):
        bar = b // 4
        bare = 240 <= b < 288
        straight = 32 <= b < 224 or 304 <= b < 512
        k = 1 if 448 <= b < 512 else 0.95 if straight else 0.84 if not bare else 0.71

        def hit(lane, i, n, d, v, lag=0, *, b=b, k=k):
            if b in (124, 220, 332, 444, 508, 540) and i >= 12:
                return
            if b == 236 and i >= 8:
                return
            if b == 0 and i == 0 and lane == "kick":
                lag = 0
            t = b * Q + i * 24 + (0, 2, 1, 3)[i % 4] + lag
            parts[lane].append((t, pitch(n), d, round(v * k, 3)))

        feet = ((0, 10), (0, 6, 11), (0, 7, 10, 14), (0, 3, 10))[bar % 4]
        if bare:
            feet = (0, 10) if bar % 2 else (0,)
        if b < 12:
            feet = (0, 10) if not bar else ((2, 8, 14) if bar == 1 else (0, 6, 10))
        if b in (96, 192, 368, 480):
            feet = (0, 6, 9, 14)
        for i in feet:
            hit("kick", i, 36, 62, 0.74 if not i else 0.56, 0)
        for i in (4, 12) if not bare else (8,):
            hit(
                "skin",
                i,
                "s" if not bare else "ss",
                26,
                0.55 if i == 4 else 0.61,
                2 + bar % 2,
            )
            if straight:
                hit("fold", i, 50, 22, 0.43 if i == 4 else 0.51, 1)
        if straight or b < 32:
            for i in ((7, 15), (2, 9), (3, 8), (6, 14, 15))[bar % 4]:
                if i not in feet:
                    hit("skin", i, "s", 16, 0.25 if i % 2 else 0.29, 1)
        if bar % 8 in (3, 7) and not bare:
            hit("sweep", 10, "sp", 66, 0.32, 1)
        for i in (0, 4, 12) if bare else (0, 2, 6, 8, 10, 14):
            if i in (2, 10) and not straight and bar % 3:
                continue
            if i in (6, 14) and bar % 4 == 3:
                continue
            ride = (64 <= b < 128 or 336 <= b < 400 or 480 <= b < 512) and i in (0, 8)
            n = (
                "rd"
                if ride
                else "oh"
                if i == 14 and bar % 8 == 2
                else "hp"
                if bare
                else "h"
            )
            hit(
                "silk",
                i,
                n,
                31 if ride else 16,
                0.33 if ride else (0.52, 0.33, 0.46, 0.37)[(i // 2 + bar % 2) % 4],
                bar % 3,
            )
        if b in (28, 156, 284, 316, 412, 476):
            hit("fold", 13, 53, 21, 0.37, 2)
            hit("fold", 15, 50, 17, 0.33, 1)
    canter(parts)
    buckle(parts)
    glint(parts)
    return parts, 560 * Q


def canter(parts):
    # A smaller first stroke rather than a fade. Keep the old reflection at
    # full strength from the first sample; the mallet takes four steps to open.
    def change(lane, beat, slot, note=None, length=None, touch=1.0, move=None):
        rows = parts[lane]
        (index,) = [i for i, row in enumerate(rows) if row[0] // 24 == 4 * beat + slot]
        t, n, d, v = rows[index]
        event = t, pitch(note) if note else n, length or d, round(v * touch, 3)
        if move:
            rows.pop(index)
            parts[move].append(event)
        else:
            rows[index] = event

    change("kick", 0, 0, touch=0.58)
    change("water", 0, 0, touch=0.48)
    for slot, touch in zip((0, 12, 15, 21), (0.63, 0.81, 0.92, 0.98)):
        change("glass", 0, slot, touch=touch)

    # Four turns of the wheel. The nylon and the soft hammer inherit
    # the *same* first three attacks, an octave down, answered by a long
    # flute which climbs in the space the bright mallet left.
    for j, b in enumerate((128, 144, 160, 176)):
        slots = (0, 10, 13) if b == 160 else (0, 12, 15)
        notes = ((66, 62, 59), (66, 64, 62), (67, 66, 62), (69, 67, 62))[j]
        for i, (slot, n) in enumerate(zip(slots, notes)):
            change(
                "glass",
                b,
                slot,
                n,
                (132, 55, 99)[i],
                1.04 if i == 0 else 0.97,
                ("thumb", "key", "thumb")[i]
                if j % 2 == 0
                else ("key", "thumb", "key")[i],
            )
        if not j:
            change("glass", b, 21, 64, 205, 0.87, "round")
        if b == 144:
            change("rim", b, 22, 69, 398, 1.53)
        else:
            parts["rim"].append(
                (b * Q + 22 * 24 + 4, pitch((67, 69, 71, 74)[j]), 386, 0.62)
            )
        parts["rim"].append(
            (b * Q + 43 * 24 + 3, pitch((66, 67, 69, 71)[j]), 326, 0.54)
        )
        change("thumb", b, 3, touch=0.83)
        # Push the pluck and its answer forward under the flute.
        for lane, slot in (("thumb", 26), ("catch", 23)):
            change(lane, b, slot, touch=1.21)
    # Take the long way up. Leave a hole in the first bar for the two
    # melodies to come together on the third turn. Then instead of
    # repeating, open out over Am9 to C major with the sixth in the air.
    for j, b in enumerate((448, 464, 480, 496)):
        call = (0, 10, 13, 20) if b == 480 else (0, 12, 15, 21)
        top = ((74, 71, 69, 76), (71, 69, 67, 74), (78, 74, 71, 76), (79, 76, 74, 69))[
            j
        ]
        for i, (slot, n) in enumerate(zip(call, top)):
            change(
                "glass",
                b,
                slot,
                n,
                (127, 53, 87, 236)[i],
                (0.89, 0.90, 0.96, 0.85)[j],
                "key" if b == 464 and i < 3 else None,
            )
        change("rim", b, 22, (71, 69, 67, 64)[j], 420, 1.48)
        if b in (448, 480):
            change("rim", b, 43, (69 if b == 448 else 71), 413, 1.34)
        else:
            parts["rim"].append(
                (b * Q + 43 * 24 + 2, pitch(66 if b == 464 else 67), 408, 0.59)
            )
        if j >= 2:
            if j == 2:
                change("haze", b, 1, (48, 55, 59, 64), 1152, 0.91)
            else:
                parts["haze"].append((b * Q + 24, pitch((52, 57, 59, 62)), 1152, 0.38))
            change("under", b, 56 if j == 2 else 53, 67 if j == 2 else 69, 189, 0.94)
            change("film", b, 56 if j == 2 else 53, 67 if j == 2 else 69, 213, 0.93)
        if j == 3:
            change("spoke", b, 21, 64, 189, 1.05)
            change("film", b, 21, 57, 264, 1.12)


def buckle(parts):
    # Two notes left hanging in the door. Let the bass own its low G;
    # the first chord now opens out behind D instead of under F sharp.
    def take(lane, tick):
        (row,) = (r for r in parts[lane] if r[0] == tick)
        parts[lane].remove(row)
        return row

    def touch(lane, tick, v, *, at=None, length=None):
        t, n, d, _ = take(lane, tick)
        parts[lane].append((t if at is None else at, n, length or d, v))

    take("water", 0)
    take("silk", 0)
    touch("glass", 0, 0.334)
    for i, v in enumerate((0.46, 0.49, 0.63, 0.58, 0.7)):
        touch("copper", 144 * i, v)
    touch("haze", 24, 0.38, at=305, length=878)
    touch("key", 25, 0.32, at=197, length=80)
    touch("skin", 98, 0.31)
    touch("silk", 49, 0.21)
    touch("silk", 145, 0.24)
    # Front foot or back foot? Keep the two drum strokes the same size.
    touch("kick", 0, 0.315, at=144 if BACK else 0)
    touch("kick", 241, 0.399, at=288 if BACK else 241)

    # Brush into the return, not three extra sticks. Leave the two big
    # strokes in each bar. The quiet backstroke nearly catches the keys.
    for j, b in enumerate((16, 32, 352, 384, 416, 448, 480, 496)):
        t = b * Q
        for r in list(parts["skin"]):
            if t - 72 <= r[0] < t:
                parts["skin"].remove(r)
        for r in list(parts["sweep"]):
            if t - 156 <= r[0] < t:
                parts["sweep"].remove(r)
        parts["sweep"].append((t - (69, 67, 71)[j % 3], "sp", 56, (0.32, 0.39)[j % 2]))

    # One hand on either side of the bars. Throw two consecutive notes
    # across to the left and let their last one bloom on the rubbed edge.
    # Don't double the digital D on the third pass.
    for b, slots in (
        (352, (36, 44, 47, 56)),
        (384, (36, 44, 47, 56)),
        (416, (36, 44, 47, 56)),
        (448, (0, 12, 15, 21)),
        (480, (0, 10, 13, 20)),
        (496, (0, 12, 15, 21)),
    ):
        for i in (1, 2, 3):
            if b == 416 and i == 1:
                continue
            tick = b * Q + slots[i] * 24 + (0, 4 if b < 448 else 0, 3, 5)[i]
            t, n, d, v = take("glass", tick)
            lane = "round" if i == 3 else "under"
            parts[lane].append((t, n, d, round(v * (1.04 if i == 3 else 0.94), 3)))


def glint(parts):
    # The first streak of light is rubbed, not struck. Both strokes
    # leave the same amount of air before the first clean D.
    t = 106 if LATE else 18
    (first,) = (row for row in parts["glass"] if row[0] == 0)
    parts["glass"].remove(first)
    parts["round"].append((t, "F#5", 231 - t, 0.414))

    # Take away the octave sparks. The thumb still sings F# D B E;
    # a lower hand turns up through B D E instead of tracing it.
    # Start D in the tail of the thumb's B. Answer the long E
    # with F sharp twice; the third time reach up to G.
    for j, bar in enumerate((368, 400, 432)):
        start = bar * Q
        for lane in ("spoke", "key", "catch", "trace"):
            parts[lane] = [
                r for r in parts[lane] if not start + 800 <= r[0] < start + 1500
            ]
        for pitch, offset, length, v in (
            ("B3", (912, 957, 911)[j], 71, 0.618),
            ("D4", (1119, 1171, 1121)[j], 82, 0.56),
            ("E4", (1211, 1265, 1214)[j], 52, 0.584),
            (
                "G4" if j == 2 else "F#4",
                (1412, 1447, 1415)[j],
                92 if j != 1 else 77,
                0.704,
            ),
        ):
            parts["under"].append((start + offset, pitch, length, v))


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
    parts, end = arrange()
    tracks = []

    def lane(name, patch, gain, pan, *fx):
        tracks.append(
            {
                "name": name,
                "patch": patch,
                "score": spell(parts.pop(name), end),
                "gain": f"{gain}dB",
                "pan": pan,
                "fx": list(fx),
                "seed": 18440 + len(tracks),
            }
        )

    old = "the-long-way-round-"
    hall = "reverb kind=hall decay=2.35s mix=.23 predelay=24ms"
    room = "reverb kind=room decay=.78s mix=.13 predelay=8ms"
    lane(
        "glass",
        old + "glass",
        -10,
        0.12,
        "hp cutoff=208",
        "delay time=3/16 feedback=.21 mix=.17 ping_pong=true tone=3250",
        hall,
    )
    lane(
        "under",
        old + "under",
        -11,
        -0.21,
        "hp cutoff=177",
        "chorus rate=.29 mix=.13",
        hall,
    )
    lane(
        "round",
        old + "round",
        -10,
        0.25,
        "hp cutoff=192",
        "tremolo rate=2.8hz depth=.4",
        "tape drive=.17 warmth=.5",
        hall,
    )
    lane(
        "film",
        old + "film",
        -13,
        -0.14,
        "hp cutoff=184",
        "lp cutoff=2960",
        "delay time=3/8 feedback=.29 mix=.32 ping_pong=true tone=1920",
        hall,
    )
    lane(
        "spoke",
        old + "spoke",
        -12,
        0.24,
        "hp cutoff=216",
        "crush bits=11 rate=18300 mix=.23",
        "delay time=3/16 feedback=.17 tone=2480 mix=.21 ping_pong=true",
        hall,
    )
    lane(
        "print",
        old + "print",
        -10,
        0.37,
        "hp cutoff=460",
        "delay time=3/16 feedback=.27 mix=.31 ping_pong=true tone=4100",
        hall,
    )
    lane(
        "trace",
        old + "trace",
        -14,
        -0.32,
        "hp cutoff=480",
        "crush bits=10 rate=12500 mix=.34",
        "delay time=3/8 feedback=.21 mix=.32 tone=2170 ping_pong=true",
        hall,
    )
    lane(
        "haze",
        old + "haze",
        -13,
        -0.04,
        "hp cutoff=148",
        "lp cutoff=2460",
        "chorus rate=.21 mix=.25",
        hall,
    )
    lane(
        "rim",
        "towpath-kite",
        -13,
        -0.06,
        "hp cutoff=191",
        "peak cutoff=844 q=1.2 gain=-1.9dB",
        "lp cutoff=3890",
        "peak cutoff=1880 q=1.2 gain=-4.6dB",
        "tape warmth=.5 drive=.12",
        hall,
    )
    lane("thumb", old + "thumb", -5, -0.14, "hp cutoff=112", "lp cutoff=3650", room)
    lane(
        "key", "one-stop-short-left", -10, 0.11, "hp cutoff=152", "lp cutoff=3700", room
    )
    lane(
        "catch",
        "night-bus-window-rail",
        -10,
        -0.24,
        "hp cutoff=185",
        "lp cutoff=3390",
        "tape drive=.13 warmth=.56",
        hall,
    )
    # Mute close to the bridge. Let the high third slip off the low note
    # as the string stops. A touch of finger against copper, never a slap.
    copper = {
        "about": "A stopped bass string wound in copper. Three quick partials as the hand comes away.",
        "play": {"event_stable": True, "gate": 1.0, "humanize": {"time": "0ms"}},
        "synth": {
            "env": {"hand": "2ms 63ms 0 14ms"},
            "layers": [
                {
                    "type": "guitar",
                    "guitar": {
                        "kind": "bass",
                        "body": 0.77,
                        "pick_pos": 0.31,
                        "pickup": 0.41,
                        "palm": 0.48,
                        "fret": 0.19,
                        "bend": 0.50,
                        "decay": 0.78,
                    },
                },
                "sine level=-10dB",
                "tri ratio=2.003 level=-20dB",
                {
                    "ratio": 3.009,
                    "level": {
                        "value": "-36dB",
                        "mod": [{"src": "env.hand", "amount": 19}],
                    },
                },
                {
                    "color": "pink",
                    "type": "noise",
                    "level": {
                        "value": "-60dB",
                        "mod": [{"src": "env.hand", "amount": 22}],
                    },
                },
            ],
            "amp": "4ms 275ms .51 81ms",
        },
    }
    lane(
        "copper",
        copper,
        -9,
        -0.02,
        "hp cutoff=43",
        "filter kind=peak cutoff=282 q=.75 gain=-2dB",
        "lp cutoff=2830",
        "tape drive=.15 warmth=.57",
        room,
    )
    lane("water", "sub-saturated", -20, 0, "lp cutoff=226")
    lane("kick", old + "kick", -6, 0)
    brush = "brush-kit-still-owing"
    lane("skin", brush, -8, -0.12, "hp cutoff=169", "lp cutoff=4590", room)
    lane("fold", old + "fold", -11, 0.09, "hp cutoff=218", "lp cutoff=4100", room)
    lane("silk", brush, -10, 0.26, "hp cutoff=1900", "lp cutoff=9550")
    lane("sweep", brush, -15, -0.29, "hp cutoff=800", "lp cutoff=7300", room)
    assert not parts
    return {
        "meta": {
            "title": "The Long Way Round",
            "artist": "chirpers",
            "track": 4,
            "album": "Swifts at the Lights",
            "year": 2026,
        },
        "about": "The bass walks while the horses run. F sharp, D, B, E. The other hand takes it on the way back.",
        "tempo": TEMPO,
        "event_stable": True,
        "ceiling": "-1.3dB",
        "tail": "0s",
        "tracks": tracks,
        "master": {
            "auto": {"land": {"points": [["0b", 0], ["558.92b", 0], ["559.96b", 1]]}},
            "fx": [
                "hp cutoff=28",
                "glue threshold=-17dB ratio=1.6 attack=24ms release=130ms mix=.65",
                "gain gain=5.7dB",
                "limiter ceiling=-1.4dB release=105ms",
                "gain gain=2.1dB",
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
        else Path(__file__).resolve().parents[3] / "songs" / "chirpers18-t4.yaml"
    )
    path.write_text(json.dumps(build(), indent=2, ensure_ascii=False) + "\n")
