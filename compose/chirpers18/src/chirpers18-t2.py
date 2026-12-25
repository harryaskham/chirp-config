"""One Stop Short · The held A.

A held E, a missed step and a run for the last train. Keep the air
between the hands even when the drummer catches up with the keys.
"""

import json
import sys
from collections import defaultdict
from pathlib import Path

TEMPO = [
    {"at": 0, "bpm": 124, "ramp": False},
    {"at": 32, "bpm": 124, "ramp": False},
    {"at": 64, "bpm": 164, "ramp": True},
    {"at": 192, "bpm": 164, "ramp": False},
    {"at": 208, "bpm": 132, "ramp": True},
    {"at": 272, "bpm": 132, "ramp": False},
    {"at": 304, "bpm": 168, "ramp": True},
    {"at": 432, "bpm": 168, "ramp": False},
    {"at": 464, "bpm": 120, "ramp": True},
]
Q = 96
PASS = Q * 16
NAMES = ("C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B")


def pitch(n):
    if isinstance(n, tuple):
        return ",".join(map(pitch, n))
    if isinstance(n, str):
        return n
    return NAMES[n % 12] + str(n // 12 - 1)


# One four-bar question, two chords. The inner notes move by step while
# the E on the outside keeps ringing. The bass can pass under the chord.
# Bass, two places to run to, left hand, and a line to sing back.
GROUND = {
    "E": (40, 47, 50, (55, 62), (71, 74, 76, 78)),
    "D": (38, 45, 49, (54, 61), (69, 73, 76, 78)),
    "F": (42, 45, 50, (57, 62), (69, 73, 74, 76)),
    "G": (43, 47, 50, (59, 64), (71, 74, 76, 79)),
    "A": (33, 40, 47, (55, 61), (69, 71, 73, 76)),
    "B": (35, 42, 45, (54, 62), (66, 69, 71, 74)),
    "C": (36, 43, 47, (55, 59), (67, 71, 74, 76)),
}
SECTIONS = (
    ("platform", "EA ED"),
    ("climb", "EA BF"),
    ("drive", "EG DA EF GA"),
    ("rebound", "EB CG DA BE"),
    ("coast", "EF"),
    ("breath", "GC BF ED CA"),
    ("up", "BA DF"),
    ("fly", "EG DA BC GA"),
    ("cross", "ED FB CG DA"),
    ("unwind", "EG DA"),
    ("home", "EA"),
)
TURN = ((0, 76), (6, 73), (9, 74), (14, 69))


def arrange():
    lanes = defaultdict(list)
    cells = [(name, pair) for name, changes in SECTIONS for pair in changes.split()]
    assert len(cells) == 30
    end = len(cells) * PASS

    def put(hand, t, n, d, v):
        assert 0 <= t < end and 0 < v < 1 and d > 0
        lanes[hand].append((t, pitch(n), d, round(v, 3)))

    # A little swing in the weak sixteenths, not in the clocks of the ramps.
    for j, (section, pair) in enumerate(cells):
        start = j * PASS
        low = section in ("coast", "breath", "cross")
        still = section in ("breath", "home")
        high = section in ("fly", "cross")
        running = section in ("drive", "rebound", "fly", "cross")
        power = (
            0.78
            if j in (0, 29)
            else 0.84
            if still
            else 1.03
            if high
            else 1
            if running
            else 0.92
        )

        def play(hand, i, key, d, v, lag=0, *, origin=start, vel=power, still=still):
            offset = (0, 3, 1, 4)[i % 4] if not still else (0, 6, 1, 7)[i % 4]
            put(hand, origin + i * 24 + offset + lag, key, d, v * vel)

        # The bell and its reflection. Fold the question down and give the
        # high line to a reed, then cross hands when the quick beat returns.
        for k, (i, n) in enumerate(TURN):
            # Let C sharp flatten over the three C major ninths.
            key = n - 12 * low - int(pair[0] == "C" and k == 1)
            play(
                "felt",
                i,
                key,
                (101, 46, 78, 116)[k] if not running else (65, 29, 46, 78)[k],
                (0.59, 0.48, 0.52, 0.55)[k],
            )
            play("key", i, key - 19, 19, 0.22, 2)
            if k == 3 or (k == 0 and j % 2 == 0):
                play(
                    "film",
                    i + 1,
                    key + 12,
                    68,
                    0.38 if low else 0.19 if section == "fly" else 0.30,
                    2,
                )
            if section in ("fly", "cross") and k in (0, 3):
                play("octave", i, key + (12 if low else -12), 64, 0.38, 3)
        if j in (0, 4, 8, 13, 19, 23, 29):
            play("ring", 1, (64, 71), 185, 0.35)
        if j == 0:
            play("left", 20, 40, 102, 0.44, 2)
            play("left", 26, 47, 54, 0.33)
            play("intake", 21, 69, 126, 0.36)
        if section == "home":
            play("held", 21, 64, 186, 0.50)
            play("held", 33, 59, 135, 0.39)
            play("after", 38, 52, 108, 0.33)
            play("air", 23, (54, 59, 64), 228, 0.26)
            # Take the A across to the breath at the bus window. Keep the
            # last low key hanging by itself as the other strings recede.
            play("left", 32, 45, 218, 0.66)
            play("current", 32, 33, 549, 0.66, 2)
            play("air", 32, (45, 52, 59), 576, 0.61, 5)
            play("chord", 34, (52, 59, 61), 516, 0.62)
            play("left", 46, 52, 96, 0.44)
            play("left", 54, 45, 182, 0.66)
            continue

        # The answer first skips in thirds, then runs across the barline.
        # Leave holes rather than stack a second piano on the same key.
        _, _, _, _, answer = GROUND[pair[1]]
        shape = ((1, 2, 3, 2, 0), (3, 2, 1, 0, 2), (0, 1, 3, 2, 1), (2, 0, 1, 2, 3))[
            j % 4
        ]
        # A closed hat flicks the next note over to the piano. Give the
        # backbeat to the snare, and let the steel ring across it. On the
        # way back up, start the answer an octave lower than the question.
        answering = section in ("rebound", "fly")
        if answering:
            offsets = (23, 31, 35, 43, 51, 59)
            contour = (0, 2, 3, 2, 1, 0) if j % 2 else (2, 1, 0, 1, 3, 2)
            for k, (i, at) in enumerate(zip(offsets, contour, strict=True)):
                if i == 59 and j in (11, 22):
                    continue
                hand = "stub" if k in (1, 3) else "felt"
                n = answer[at] - 12 * (high and k < 3)
                play(
                    hand,
                    i,
                    n,
                    (77, 36, 99, 48, 91, 71)[k],
                    (0.46, 0.32, 0.52, 0.34, 0.47, 0.38)[k],
                    1,
                )
                if i == 51:
                    play("carbon", 54, n + 12, 78, 0.31)
            pos = figures = ()
        elif running:
            pos = (22, 27, 30, 34, 39, 44, 50, 57, 62)
            figures = (0, 2, 1, 2, 3, 2, 1, 0, 2)
        elif section in ("climb", "up"):
            pos = (24, 30, 34, 39, 42, 46, 50, 54, 58, 61)
            figures = (0, 1, 2, 1, 0, 1, 2, 3, 2, 3)
        else:
            pos = (26, 34, 40, 46, 55) if j else (34, 40, 46, 51, 58)
            figures = shape
        for k, (i, index) in enumerate(zip(pos, figures, strict=True)):
            if (j in (7, 11, 22, 26) and i >= 55) or (still and k == 1):
                continue
            n = answer[index] - (12 if low and k < 3 else 0)
            hand = (
                "stub" if (k < 3 and j % 3 == 1) or (running and k % 5 == 2) else "felt"
            )
            play(
                hand,
                i,
                n,
                54 if running else 95,
                0.40 + (0.10 if k % 3 == 0 else 0.01),
                1,
            )
            if k == len(pos) - 2:
                play("carbon", i + 1, n + 12, 78, 0.34)
        if j in (3, 7, 11, 16, 18, 22, 26, 28):
            for i, n in zip((48, 54, 60), (71, 74, 76)):
                play("octave", i, n - 12, 52, 0.46)
        if j in (2, 5, 9, 12, 13, 15, 17, 20, 22, 23, 25, 26, 28):
            play("draught", 18, answer[-1], 202, 0.50 if still else 0.56)
            play("draught", 30, answer[2], 156, 0.47)
            play("draught", 42, answer[j % 2], 307, 0.52)
        if not running or j % 4 == 0:
            play(
                "air",
                22,
                GROUND[pair[1]][3] + (64 if pair[1] != "G" else 67,),
                560,
                0.36 if still else 0.29,
            )
        if j % 2 or still:
            play("ring", 35, answer[1] - 12, 182, 0.39)
            play("intake", 51, answer[2], 186, 0.44)
        if still or section in ("coast", "up", "unwind"):
            for i, k in ((20, 0), (29, 1), (37, 2), (51, 0)):
                play("after", i, answer[k] - 12, 82 if not still else 136, 0.47)
        for half, ch in enumerate(pair):
            base = 32 * half
            if j == 0 and not half:
                continue
            root, fifth, seventh, dyad, top = GROUND[ch]
            # Relay walks and sometimes jumps an octave. Chase has broad
            # strides below a faster right hand. Both breathe on the snare.
            next_key = pair[1] if half == 0 else cells[j + 1][1][0]
            goal = GROUND[next_key][0]
            walk = running or section in ("up", "climb")
            if still:
                bass = [(0, root, 215), (14, fifth, 109), (23, root + 12, 149)]
                # One foot already moving as the reed holds its breath.
                if j == 15 and half or j == 16:
                    bass.append((30, goal + 2, 39))
            elif walk:
                bass = [
                    (0, root, 85),
                    (6, fifth, 38),
                    (10, root + 12, 66),
                    (15, seventh, 40),
                    (18, root, 83),
                    (23, fifth, 42),
                    (26, seventh, 47),
                    (30, goal + 2, 36),
                ]
            else:
                bass = [
                    (0, root, 122),
                    (10, fifth, 81),
                    (16, root + 12, 125),
                    (26, goal + 2, 89),
                ]
            if still and half:
                # Four notes in the gap between the low piano calls. Put
                # the turn two octaves under the piano, then bring it up one.
                # As the bass gets to its feet the pickup grows a tail.
                wait = 0
                play("ride", base, root, 147, 0.64)
                for k, (i, n) in enumerate(TURN):
                    key = n - 36 + 12 * (j >= 15) - int(ch == "C" and k == 1)
                    play(
                        "ride",
                        base + 8 + wait + i,
                        key,
                        (114, 49, 96, 75)[k],
                        (0.62, 0.49, 0.57, 0.53)[k],
                        1,
                    )
                if j >= 14:
                    play("ride", base + 28, fifth, 36, 0.39, 1)
                if j >= 15:
                    play("ride", base + 30, goal + 2, 39, 0.44, 1)
                bass = []
            for k, (i, n, d) in enumerate(bass):
                if j == 7 and base + i >= 60:
                    continue
                if k == 2 and (j + half) % 3 == 0:
                    n = fifth
                play(
                    "ride",
                    base + i,
                    n,
                    d,
                    0.67 if i == 0 else 0.57 if i % 2 == 0 else 0.48,
                    1 if i else 0,
                )
            if not half or j % 2 == 0:
                play(
                    "current",
                    base,
                    root - 12,
                    151 if walk else 265,
                    0.45 if not still else 0.33,
                    3,
                )
            if still:
                play("left", base + 1, root + 12, 154, 0.46)
                play("left", base + 12, fifth + 12, 163, 0.39)
                play("chord", base + 20, dyad, 218, 0.42)
            else:
                for k, i in enumerate((2, 14, 20, 27) if walk else (2, 14, 23)):
                    if (j == 0 and i < 4) or (j == 7 and base + i >= 60):
                        continue
                    if i == 20 and (j + half) % 2:
                        continue
                    play(
                        "chord" if k % 2 == 0 else "left",
                        base + i,
                        dyad if k % 2 == 0 else dyad[k % 2],
                        41 if walk else 80,
                        0.46 if k == 0 else 0.40,
                        2,
                    )
                if half and (j % 3 == 0 or section == "up"):
                    for i in (4, 12, 20):
                        play("held", base + i, top[1] - 12, 32, 0.34)

    # Heel, toe and two hands. Snare sits just behind the right hand.
    # A dark cymbal opens on alternate sections. Accents travel over
    # the repeating 2 and 4 instead of hitting harder on every downbeat.
    for beat in range(8, 464, 4):
        bar = beat // 4
        fast = 48 <= beat < 192 or 288 <= beat < 432
        breath = 208 <= beat < 272
        ease = 192 <= beat < 208 or 432 <= beat < 464
        launch = beat < 32
        lvl = 0.76 if breath else 0.86 if launch or ease else 0.95 if beat < 304 else 1

        def hit(hand, i, piece, d, v, lag=0, *, origin=beat * Q, level=lvl, beat=beat):
            if beat == 124 and i >= 12:
                return
            if beat in (60, 268) and i >= 14:
                return
            if beat == 460 and i >= 8:
                return
            delay = (0, 3, 1, 4)[i % 4]
            put(hand, origin + i * 24 + delay + lag, piece, d, v * level)

        if fast:
            kicks = ((0, 10), (0, 6, 10), (0, 7, 10), (0, 6, 9, 14))[bar % 4]
            if bar % 8 == 6:
                kicks = (0, 6, 11)
        elif breath:
            kicks = (0, 11) if bar % 2 else (0,)
        else:
            kicks = (0, 10) if bar % 2 == 0 else (0, 6, 11)
        for i in kicks:
            hit("step", i, "k", 34, 0.76 if not i else 0.61 if i != 14 else 0.48)
        for i in (4, 12) if fast else (8,):
            hit(
                "hush",
                i,
                "s" if not breath else "g",
                34,
                0.55 if i == 4 else 0.61,
                2 + bar % 2,
            )
        if fast:
            ghosts = ((7, 15), (2, 9), (6, 14), (3, 8, 15))[bar % 4]
            for i in ghosts:
                if i not in kicks:
                    hit("hush", i, "g", 17, 0.23 + 0.055 * ((i + bar) % 3), -1)
        elif not breath or bar % 2:
            hit("hush", 14, "g", 22, 0.28, 1)
        for i in range(0, 16, 2 if fast else 4):
            # Leave a clear backbeat; sometimes skim back over the gap.
            if (breath or fast) and i in (4, 12):
                continue
            ride = 96 <= beat < 128 or 304 <= beat < 368
            piece = (
                "rd"
                if ride and i % 4 == 0
                else "oh"
                if i == 14 and bar % 4 == 2
                else "hp"
                if breath
                else "h"
            )
            hit(
                "fine",
                i,
                piece,
                33 if piece == "rd" else 22,
                (0.41 if i == 0 else 0.32)
                if piece == "rd"
                else (0.59, 0.37, 0.49, 0.40)[(i // 2 + bar % 2) % 4],
                (bar + i) % 3,
            )
        if fast and bar % 4 == 0:
            hit("fine", 5, "h", 13, 0.32, 1)
        # No doubled hat on the piano replies at slot 59.
        if (
            fast
            and bar % 4 in (1, 3)
            and not ((128 <= beat < 192 or 304 <= beat < 368) and bar % 4 == 3)
        ):
            hit("fine", 11, "h", 14, 0.29, 1)
        if bar % 8 == 7 and beat not in (124, 460):
            hit("wood", 10, "sp", 80, 0.35)
        if not fast and bar % 2 and not breath:
            hit("wood", 6, "s", 27, 0.46)
    for b in (7.5, 63.5, 271.5):
        put("wood", int(b * Q), "s", 19, 0.47)
        put("wood", int(b * Q) + 24, "sl", 21, 0.44)
    shutter = [
        [f"{beat}b", value]
        for beat, value in (
            (0, 0.17),
            (32, 0.13),
            (64, 0.32),
            (192, 0.26),
            (208, 0),
            (272, 0.05),
            (304, 0.38),
            (432, 0.21),
            (464, 0),
        )
    ]

    # The passing note. Two steps up to each low change. Leave one
    # empty sixteenth before the new root lands on the flatwound.
    def lift(hand, cell, slots):
        def keep(note):
            tick = note[0]
            return tick // PASS != cell or tick % PASS // 24 not in slots

        lanes[hand] = [row for row in lanes[hand] if keep(row)]

    for cell, (first, passing) in enumerate(
        ((31, 33), (37, 38), (33, 35), (31, 33)), 13
    ):
        start = cell * PASS
        lift("ride", cell, (60, 62))
        put("ride", start + 58 * 24 + 3, first, 55, 0.49 + (cell - 13) * 0.025)
        put("ride", start + 61 * 24 + 6, passing, 42, 0.55 + (cell - 13) * 0.025)

    # The left hand catches those steps as the upper line runs on.
    # E F# G becomes G A B, then an answer falling across the kick.
    ways = {
        "G": (52, 54, 55, 59, 57, 55),
        "A": (54, 55, 57, 61, 59, 57),
        "C": (57, 59, 60, 64, 62, 60),
        "D": (59, 61, 62, 66, 64, 62),
        "B": (55, 57, 59, 62, 61, 59),
    }
    across = 47
    for cell in range(19, 27):
        start = cell * PASS
        road = ways[cells[cell][1][1]]
        lift("left", cell, (27, 46, 59))
        lift("chord", cell, (34,))
        # Don't catch the passing note with the cymbal or a ghost.
        # Keep the hats that hand over to the right hand, and the backbeats.
        lift("fine", cell, (46, 48))
        lift("hush", cell, (46,))
        for k, (slot, note) in enumerate(
            zip((26, 29, 33, 39, across, 55), road, strict=True)
        ):
            if k == 5 and cell in (22, 26):
                continue
            lag = (2, 5, 4, 6, 3, 5)[k] + cell % 3
            put(
                "left",
                start + 24 * slot + lag,
                note,
                (52, 62, 114, 83, 93, 99)[k],
                (0.52, 0.61, 0.58, 0.45, 0.65, 0.48)[k] - 0.03 * (cell % 2),
            )
    # The held A. The bell has been passing four notes to the right.
    # At the far end let the reed stay up and answer it from below.
    # The first echo is short. The next catches the tune in half the
    # time. Turn it through D and G and stretch the last A to the brake.
    pass_back = True
    tails = {
        20: ((52, 56, 59), (49, 50, 45)),
        22: ((51, 55, 57, 61), (52, 49, 50, 45)),
        23: ((51, 54, 57, 60), (45, 42, 43, 38)),
        25: ((50, 54, 56, 60), (50, 47, 48, 43)),
        26: ((51, 54, 56, 59), (52, 49, 50, 45)),
    }
    for cell, (slots, notes) in tails.items():
        # Keep the low pickup before beat twelve. Clear its doubled
        # attack and make the answering phrase itself the fill.
        lift("ride", cell, (42, 50, 55, 58, 62))
        lift("left", cell, (55,))
        lift("octave", cell, (48, 54, 60))
        lift("fine", cell, (42, 44, 50, 54, 56, 58, 59, 62))
        lift("stub", cell, (43, 57))
        lift("felt", cell, (44, 50, 51, 59, 62))
        lift("carbon", cell, (54, 58))
        lift("intake", cell, (51,))
        lift("chord", cell, (52,))
        lift("wood", cell, (58,))
        # Retain every backbeat and kick. The other hand takes a breath,
        # comes back on a different offbeat on each turn.
        lift("hush", cell, (51, 55, 63))
        start = cell * PASS
        if cell != 22:
            hat = {20: 58, 23: 55, 25: 57, 26: 62}[cell]
            put("fine", start + hat * 24 + 4, "h", 14, 0.36 if cell == 26 else 0.28)
        for k, (slot, n) in enumerate(zip(slots, notes, strict=True)):
            piano = pass_back and k >= len(notes) - 2
            late = (2, 6, 3, 5)[k] + cell % 3
            tick = start + slot * 24 + late
            stop = start + (slots[k + 1] * 24 if k + 1 < len(slots) else PASS)
            last = k == len(notes) - 1
            span = stop - tick - (9 if last else 13 if k == 1 else 6)
            level = (0.65, 0.53, 0.58, 0.69)[k] - (0.06 if cell == 20 else 0)
            put("left" if piano else "ride", tick, n + 12 * piano, span, level)
    return lanes, shutter, end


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
                        "pedal": 0.34,
                        "lid": 0.8,
                        "mech": 0.74,
                        "detune": 0.36,
                        "spread": 0.56,
                    },
                }
            ],
            "amp": "5ms 0 1 384ms",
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
    plate = "reverb kind=plate decay=2.35s mix=.20 predelay=31ms"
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
        "delay time=203ms feedback=.19 tone=2760 mix=.34 ping_pong=true",
        plate,
    )
    lane("step", "break-kit", -9, 0.0, "hp cutoff=42", "lp cutoff=1880")
    lane("wood", "brush-kit", -12, 0.23, "hp cutoff=290", "lp cutoff=7200", room)
    lane(
        "hush",
        "break-kit",
        -12,
        -0.09,
        "hp cutoff=166",
        "filter kind=peak cutoff=740 q=.9 gain=1.4dB",
        "filter kind=peak cutoff=3760 q=.85 gain=-3.7dB",
        "lp cutoff=4230",
        "reverb kind=room decay=.72s mix=.10 predelay=8ms",
    )
    lane("fine", "brush-kit", -11, -0.24, "hp cutoff=1860", "lp cutoff=10100")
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
        "delay time=271ms feedback=.17 mix=.26 tone=2150 ping_pong=true",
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
        "delay time=271ms feedback=.16 mix=.24 tone=2880 ping_pong=true",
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
        -10,
        -0.025,
        "hp cutoff=53",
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
        "about": "The drummer keeps running under a long A. The last four notes come back from below.",
        "tempo": TEMPO,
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
                "gain gain=6.3dB",
                "limiter ceiling=-1.6dB release=125ms",
                "gain gain=1.4dB",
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
