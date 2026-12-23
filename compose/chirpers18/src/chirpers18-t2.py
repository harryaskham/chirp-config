"""One Stop Short · trio for Swifts at the Lights. Time in 96ths of a beat."""

import json
import sys
from collections import defaultdict
from pathlib import Path

BPM = 174
Q = 96
BAR = 4 * Q
FORM = [
    ("steps", 8),
    ("flick", 16),
    ("arches", 16),
    ("wood", 16),
    ("rain", 16),
    ("passing", 24),
    ("gap", 8),
    ("home", 24),
    ("five", 12),
]
NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]


def pitch(n):
    if isinstance(n, tuple):
        return ",".join(map(pitch, n))
    if isinstance(n, str):
        return n
    return NAMES[n % 12] + str(n // 12 - 1)


# Bass, left hand, second colour on the same root, nearby pluck and leading tone.
VOICINGS = {
    "e": (40, (55, 62, 66), (59, 61, 67), 47, 42),
    "a": (33, (55, 59, 61), (54, 59, 61), 40, 47),
    "d": (38, (54, 59, 61), (54, 57, 64), 45, 49),
    "g": (31, (54, 59, 61), (57, 59, 64), 38, 42),
    "f": (42, (57, 64, 68), (52, 57, 61), 49, 45),
    "b": (35, (57, 63, 67), (57, 60, 63), 42, 39),
    "c": (36, (55, 59, 64), (52, 59, 66), 43, 47),
    "h": (37, (55, 59, 64), (52, 55, 62), 44, 47),
    "m": (35, (57, 62, 66), (54, 57, 61), 42, 50),
    "l": (34, (56, 62, 64), (56, 60, 62), 41, 43),
    "s": (33, (55, 60, 62), (55, 59, 62), 40, 48),
    "p": (41, (57, 59, 64), (55, 59, 64), 48, 45),
}
CHANGES = {
    "steps": "eeeaeeab",
    "flick": "eaegdafbeaeaghfb",
    "arches": "dgfmcashdgfmpclb",
    "wood": "eaehdgfbeadgcsfb",
    "rain": "ccddmmssppccgfbb",
    "passing": "efgaefgaheclmfabeadgcsfb",
    "gap": "eeeeaabb",
    "home": "eaegda fbeaeaghfbdgfmcafb".replace(" ", ""),
    "five": "eaegdafehaea",
}
# Two-bar question, then the hole on one. First shape inverts Inside Lane from its E.
FLICK = [(0, 76), (3, 73), (5, 74), (7, 69)]
ANSWER = [(4, 71), (6, 66), (9, 69), (11, 67), (14, 64)]
# The arches lap a beat earlier each time. Do not quantise the short pickups to eighths.
ARCH = [
    [(0, 69), (3, 74), (6, 78), (8, 76), (11, 73), (13, 69)],
    [(1, 71), (3, 73), (5, 76), (8, 78), (10, 76), (12, 71), (15, 69)],
    [(0, 68), (2, 69), (4, 73), (7, 76), (10, 73), (13, 71)],
    [(2, 74), (4, 73), (6, 69), (8, 66), (11, 64)],
    [(0, 67), (3, 71), (5, 76), (8, 78), (10, 79), (14, 76)],
    [(1, 74), (4, 72), (7, 71), (9, 67), (12, 62)],
    [(0, 64), (2, 67), (5, 71), (8, 73), (11, 76), (13, 79)],
    [(0, 78), (3, 75), (5, 72), (6, 71), (10, 66), (12, 63)],
]
# Bass chorus: stop short of the A three times. The piano either supplies it
# or guesses wrong. Now run the turn up the neck and let the pluck finish it.
SOLO = [
    [(0, 40), (4, 47), (6, 52), (9, 49), (11, 50)],
    [(0, 45), (4, 40), (6, 37)],
    [(0, 40), (3, 35), (5, 38), (9, 42), (13, 43), (15, 40)],
    [(2, 37), (7, 40), (10, 43), (13, 47)],
    [(0, 50), (4, 45), (7, 42), (9, 43)],
    [(1, 38), (4, 35), (7, 31)],
    [(0, 37), (3, 40), (5, 42), (8, 45), (11, 49), (14, 52)],
    [(0, 51), (5, 47), (7, 42), (11, 39)],
    [(0, 28), (6, 40), (9, 37), (11, 38)],
    [(0, 33), (3, 40), (5, 45)],
    [(1, 38), (3, 45), (5, 50), (8, 49), (12, 45), (15, 40)],
    [(0, 38), (7, 31), (10, 35), (12, 38), (15, 42)],
    [(0, 43), (3, 47), (5, 48), (8, 52), (10, 54), (14, 55)],
    [(0, 57), (4, 52), (7, 49), (9, 50), (13, 45)],
    [(0, 42), (5, 40), (7, 37), (9, 33), (12, 30)],
    [(0, 35), (6, 42), (9, 45), (11, 39)],
]
# A little line in contrary motion at the centre; the pianist keeps the top note singing.
RAIN = [
    (71, 74, 76),
    (78, 79, 76),
    (76, 74, 69),
    (73, 76, 78),
    (78, 74, 71),
    (69, 66, 64),
    (62, 64, 67),
    (69, 71, 74),
    (71, 69, 64),
    (67, 71, 72),
    (76, 79, 78),
    (74, 71, 67),
    (66, 69, 71),
    (73, 76, 80),
    (79, 75, 72),
    (71, 66, 63),
]
# Sixteenth grids, gaps in the line for the other hand and the drummer.
RUN = [
    (0, 2, 3, 5, 8, 9, 11, 14),
    (0, 1, 3, 6, 7, 9, 12, 14, 15),
    (0, 3, 5, 6, 8, 11, 12, 14),
    (1, 4, 6, 8, 9, 11, 13),
]
LINES = [
    (64, 66, 67, 71, 73, 74, 78, 76),
    (73, 71, 69, 68, 69, 73, 76, 78, 80),
    (81, 78, 76, 74, 73, 71, 69, 66),
    (67, 69, 71, 73, 76, 74, 69),
    (76, 79, 83, 81, 78, 76, 74, 71),
    (69, 68, 67, 64, 66, 67, 71, 73, 74),
    (76, 79, 78, 76, 71, 67, 64, 62),
    (60, 62, 64, 68, 70, 74, 72),
    (71, 74, 78, 81, 78, 76, 74, 73),
    (69, 68, 66, 64, 66, 69, 73, 71, 69),
    (67, 71, 73, 76, 78, 76, 73, 69),
    (68, 67, 66, 63, 60, 59, 63),
]


def arrange():
    ev = defaultdict(list)
    bar = 0
    for sec, count in FORM:
        assert count == len(CHANGES[sec])
        for b, symbol in enumerate(CHANGES[sec]):
            root, shell, colour, fifth, third = VOICINGS[symbol]
            phrase = b % 4
            stop = b == count - 1
            trading = sec == "passing"
            airy = (
                sec == "rain"
                or (sec == "steps" and b < 4)
                or (sec == "five" and b >= 4)
            )
            back = (sec in ("flick", "steps") and b % 4 == 1 and b != 9) or (
                sec == "home" and b in (1, 13)
            )
            gap = sec == "gap"
            race = trading and b >= 12 or sec == "home" and 8 <= b < 20
            level = {
                "steps": 0.79,
                "flick": 0.94,
                "arches": 0.98,
                "wood": 0.86,
                "rain": 0.70,
                "passing": 0.88,
                "gap": 0.85,
                "home": 1,
                "five": 0.84,
            }[sec]
            level += 0.065 if race else 0.015 * (phrase - 1)
            # The off eighth is late; the second sixteenth in EACH half of the beat is later still.
            swing = (7, 9, 6, 8)[(bar // 2) % 4]

            def put(
                who,
                slot,
                key,
                ticks,
                velocity,
                lag=0,
                straight=False,
                *,
                back=back,
                sec=sec,
                b=b,
                count=count,
                stop=stop,
                gap=gap,
                airy=airy,
                swing=swing,
                bar=bar,
                level=level,
            ):
                if back and slot < 4:
                    return
                if sec == "five" and b >= count - 2:
                    return
                if stop and sec not in ("rain", "five") and slot >= 14:
                    return
                if gap and b in (3, 7) and slot >= 10:
                    return
                if sec == "steps" and b == 0 and who not in ("right", "heel"):
                    return
                if sec == "steps" and b < 2 and who in ("skin", "kick", "chick"):
                    return
                if (
                    who in ("skin", "chick", "edge", "stick", "heel")
                    and airy
                    and b % 2
                    and slot % 4 == 1
                ):
                    return
                delay = 0 if straight else (0, swing - 1, 3, swing + 2)[slot % 4]
                t = slot * 24 + delay + lag
                assert 0 <= t < BAR, (bar, who, slot, t)
                ev[who].append(
                    (bar * BAR + t, pitch(key), ticks, min(0.99, velocity * level))
                )

            def melody(seq, drive=1, hold=1, *, bar=bar, put=put):
                for j, (slot, n) in enumerate(seq):
                    length = (
                        72 if j == len(seq) - 1 else (66, 21, 43, 49, 24, 58, 33)[j % 7]
                    ) * hold
                    vel = (0.88, 0.55, 0.76, 0.82, 0.54, 0.67, 0.86, 0.58, 0.72)[j % 9]
                    put(
                        "right",
                        slot,
                        n,
                        round(length),
                        drive * vel,
                        (0, 1, 0, 3, 1, 0, 2)[(j + bar) % 7],
                    )

            # Head opens alone. Body of the chord enters in the space after the flick.
            if sec in ("steps", "flick", "home", "five"):
                if sec == "five" and b >= 6:
                    if b < 10:
                        melody(
                            [
                                [(0, 76), (3, 73), (5, 74)],
                                [(0, 69)],
                                [(3, 73), (7, 74)],
                                [(0, 69), (7, 64)],
                            ][b - 6],
                            0.91,
                            1.65,
                        )
                elif sec == "home" and b >= 16:
                    seq = ARCH[b % 8]
                    melody(
                        [(i, n + 12 if n <= 69 and b % 2 == 0 else n) for i, n in seq],
                        1.02,
                    )
                elif phrase == 0:
                    line = FLICK if b % 8 == 0 else [(0, 79), (3, 76), (5, 78), (7, 71)]
                    if sec == "home" and b >= 8:
                        line = [(i, (n - 12, n)) for i, n in line]
                    melody(line, 1.05, 1.06)
                elif sec == "flick" and b == 9:
                    # The answer arrives one beat early; make the swallowed rest audible by contrast.
                    melody(
                        [(0, 74), (2, 71), (4, 66), (7, 69), (10, 67), (13, 64)], 0.94
                    )
                elif phrase == 1:
                    melody(
                        ANSWER
                        if b % 8 == 1
                        else [(4, 74), (7, 73), (10, 69), (12, 66)],
                        1.03,
                    )
                elif phrase == 2:
                    if sec == "steps" and b == 2:
                        melody([(6, 69), (11, 71)], 0.92)
                    else:
                        melody(
                            [(0, 66), (2, 69), (5, 71), (8, 74), (10, 73), (13, 69)]
                            if b % 8 == 2
                            else [
                                (1, 71),
                                (4, 73),
                                (6, 76),
                                (9, 78),
                                (12, 81),
                                (14, 80),
                            ]
                        )
                elif stop:
                    melody(
                        [(0, 79), (2, 78), (5, 75), (7, 71), (9, 66), (11, 63)], 0.98
                    )
                else:
                    melody(
                        [(0, 71), (3, 67), (5, 69), (8, 66), (13, 62)]
                        if b % 8 == 3
                        else [(2, 75), (5, 72), (7, 71), (10, 66)]
                    )
            elif sec == "arches":
                seq = ARCH[b % 8]
                if b >= 8:
                    seq = [((i - 2) % 16, n) for i, n in seq if i >= 2]
                    if phrase in (0, 2):
                        seq.append((15, 72 if b == 12 else 71))
                melody(seq, 1.0, 1.28)
            elif sec == "wood":
                if b in (0, 4, 8):
                    melody([(13, {0: 69, 4: 62, 8: 57}[b])], 0.94, 1.42)
                elif b in (1, 5, 9):
                    melody(
                        {
                            1: [(7, 76), (10, 73), (12, 74)],
                            5: [(7, 71), (10, 67), (12, 69), (15, 62)],
                            9: [(7, 69), (10, 66), (12, 67), (15, 62)],
                        }[b],
                        0.93,
                    )
                elif b in (3, 7, 11, 15):
                    melody(
                        {
                            3: [(0, 64), (5, 59)],
                            7: [(2, 71), (5, 75), (8, 78)],
                            11: [(0, 67), (4, 71), (7, 74)],
                            15: [(0, 75), (3, 72), (5, 71), (10, 66)],
                        }[b],
                        0.82,
                        1.7,
                    )
            elif sec == "rain":
                a, c, d = RAIN[b]
                melody(
                    [(0, a), (6, c), (12, d)]
                    if b % 2 == 0
                    else [(2, a), (7, c), (10, d)],
                    1.06,
                    2.7,
                )
            elif trading:
                if b < 12 and b % 4 == 3:
                    melody([(0, 76), (3, 73)], 0.95)
                elif b >= 20:
                    melody(
                        [(i + 1, n) for i, n in FLICK] if b == 20 else ARCH[b % 8], 1.08
                    )
                else:
                    seq = list(zip(RUN[b % 4], LINES[b % 12], strict=True))
                    if b >= 12:
                        seq = [(i, n + 12 if n < 70 else n) for i, n in seq]
                    melody(seq, 1.05, 0.96)
            elif gap:
                if phrase == 0:
                    melody(FLICK[:2] if b == 0 else FLICK, 1.05)
                if b == 6:
                    melody([(5, 63), (7, 66), (10, 69), (14, 72)])
            if sec == "rain":
                chords = (
                    [(0, shell, 129), (10, colour, 98)]
                    if not b % 2
                    else [(4, colour, 172)]
                )
            elif sec == "wood":
                chords = [
                    [(2, shell, 43)],
                    [(5, colour, 29)],
                    [(7, shell, 31), (14, colour, 29)],
                    [(8, shell, 46)],
                ][phrase]
            elif gap:
                chords = [(0, colour, 32)] if phrase == 0 else []
            elif sec == "five" and b >= 6:
                chords = [(0, shell, 114)] if b % 2 == 0 else []
            elif phrase == 0 and sec != "arches":
                chords = [(9, colour, 46), (14, shell, 31)]
            else:
                chords = [
                    [(0, shell, 64), (10, colour, 30)],
                    [(5, shell, 55), (12, colour, 28)],
                    [(2, colour, 32), (7, shell, 58)],
                    [(4, shell, 37), (11, colour, 62)],
                ][(b + int(trading)) % 4]
            for i, ch, d in chords:
                put("left", i, ch, d, 0.53 if sec == "wood" else 0.62, 3)
            if sec == "wood":
                bassline = SOLO[b]
            elif sec == "rain":
                bassline = (
                    [(0, root), (10, fifth)] if b % 2 == 0 else [(2, third), (12, root)]
                )
            elif gap:
                bassline = (
                    [(0, root), (7, fifth)]
                    if phrase == 0
                    else ([(4, root), (7, third)] if phrase == 2 else [])
                )
            elif sec == "five" and b >= 6:
                bassline = [(0, root), (8, third)]
            elif trading and b < 12 and phrase == 3:
                bassline = [(0, root), (4, 40), (7, 37), (9, 38), (11, 33), (15, 35)]
            elif sec in ("home", "flick") and phrase == 0:
                bassline = [(0, root), (8, 52), (11, 49), (13, 50), (15, 45)]
            else:
                bassline = [
                    [(0, root), (6, fifth), (11, third), (14, fifth)],
                    [(4, root), (7, fifth), (10, root + 12), (14, third)],
                    [(0, root), (5, third), (8, fifth), (11, root), (15, root + 12)],
                    [(0, root), (3, third), (7, fifth), (10, root + 12), (13, fifth)],
                ][phrase]
            for j, (i, n) in enumerate(bassline):
                duration = 143 if sec == "rain" else (62, 33, 47, 29, 36, 26, 42)[j]
                if sec == "wood":
                    duration = (104, 31, 72, 29, 45, 23)[j]
                    if b in (0, 4, 8) and i == 11:
                        duration = 18
                    if b in (1, 5, 9) and j == 2:
                        duration = 25
                put(
                    "wood",
                    i,
                    n,
                    duration,
                    (0.97, 0.62, 0.89, 0.69, 0.84, 0.61)[j]
                    if sec == "wood"
                    else (0.94 if j == 0 else 0.79 + 0.06 * (j % 2)),
                    1 + (b + j) % 3,
                )
            # Backbeat and off-foot don't move with the hands. Sticks answer the cut-off notes.
            if sec == "rain":
                boots = (0, 10) if b % 2 == 0 else (6,)
                snaps = (8,)
            elif gap:
                boots = ((0, 7), (3, 10, 13), (0, 5, 8), (0, 7))[phrase]
                snaps = ((4, 12), (4, 10), (4, 12), (4, 9))[phrase]
            else:
                boots = ((0, 7, 10), (2, 9, 14), (0, 6, 11), (0, 3, 10, 13))[b % 4]
                snaps = (4, 12)
            for i in boots:
                put("kick", i, "k", 29, 0.89 if i == 0 else 0.73, 0)
            for i in snaps:
                if airy or sec == "wood" or (i == 4 and not race):
                    put(
                        "stick",
                        i,
                        79 if i == 4 else 81,
                        27,
                        0.74 if sec == "wood" else 0.92,
                        3,
                    )
                else:
                    put("skin", i, "s", 35, 0.81 if i == 12 else 0.73, 3)
            if not airy:
                for i in (1, 10) if b % 2 else (6, 15):
                    if i not in snaps:
                        put("skin", i, "s", 14, 0.29 if i == 1 else 0.38, 1)
                if phrase == 3 or gap:
                    for j, i in enumerate(
                        (5, 6, 8, 11, 13, 15) if gap else (6, 9, 11, 14)
                    ):
                        put(
                            "stick",
                            i,
                            (76, 79, 81)[j % 3],
                            18,
                            0.41 + 0.12 * (j % 3),
                            1,
                        )
            if sec in ("arches", "rain") or race:
                for i in (
                    (
                        (0, 4, 7, 10, 12),
                        (0, 6, 8, 12, 15),
                        (0, 4, 8, 11, 12),
                        (0, 4, 7, 12),
                    )[phrase]
                    if not airy
                    else (0, 6, 12)
                ):
                    put(
                        "edge",
                        i,
                        62 + (i % 4 == 3),
                        139,
                        (0.67 if i in (4, 12) else 0.49) + 0.055 * ((i + b) % 3 - 1),
                        1,
                    )
                for i in (4, 12):
                    put("chick", i, "hf", 17, 0.8, 0, True)
            else:
                pattern = (
                    (0, 2, 4, 6, 7, 8, 10, 12, 14, 15)
                    if not gap
                    else (0, 3, 6, 8, 11, 14)
                )
                if airy:
                    pattern = (2, 6, 10, 14)
                for i in pattern:
                    off = i % 4
                    k = "h2" if i == 14 and phrase == 2 else "h1" if off == 2 else "hs"
                    put("chick", i, k, 20, (0.57, 0.45, 0.78, 0.39)[off], 0)
            if sec == "steps" or gap or sec == "five":
                for i in (0, 8):
                    put("heel", i, 50, 23, 0.59, 0, True)
            bar += 1
    # Five quarters across the last barline. Stop on the fourth; hand the fifth to low brass.
    at = bar * BAR - 5 * Q
    for j, n in enumerate([52, 49, 50, None, 45]):
        if n is None:
            continue
        ev["wood"].append((at + j * Q, pitch(n), 36 if j == 4 else 52, 0.86))
        if j < 3:
            ev["stick"].append((at + j * Q + 2, pitch(79), 23, 0.70))
    return ev, bar * BAR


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
    if end > pos:
        result.append(f"R/{(end - pos) / Q:.9f}b")
    return " ".join(result)


def build():
    parts, end = arrange()
    tracks = []

    def lane(name, patch, gain, pan, fx=()):
        tracks.append(
            {
                "name": name,
                "patch": patch,
                "gain": f"{gain}dB",
                "pan": pan,
                "score": spell(parts.pop(name), end),
                "seed": 18200 + len(tracks),
                "fx": list(fx),
            }
        )

    piano = {
        "about": "Close felt upright with a shallow pedal and a firm upper hammer",
        "synth": {
            "layers": [
                {
                    "type": "piano",
                    "piano": {
                        "kind": "felt",
                        "hardness": 0.69,
                        "detune": 0.23,
                        "mech": 0.57,
                        "spread": 0.52,
                        "lid": 0.79,
                        "pedal": 0.38,
                    },
                }
            ],
            "amp": "1ms 0 1 332ms",
        },
    }
    pluck = {
        "about": "Short gut pluck with a little fingerboard slap",
        "synth": {
            "layers": [
                {
                    "type": "upright",
                    "upright": {
                        "kind": "upright",
                        "body": 0.78,
                        "bright": 0.6,
                        "sustain": 0.60,
                        "spread": 0.23,
                        "slap": 0.38,
                        "bend": 0.05,
                        "bow": 0,
                    },
                }
            ],
            "amp": "1ms 0 1 90ms",
        },
    }
    # Stick shifts a finger-width up the hoop. Two narrow modes over the dry sound of wood.
    stick = {
        "about": "Maple hoop: two tuned knocks and the stick sliding off",
        "synth": {
            "layers": [
                "sine",
                "sine ratio=1.67 level=-5dB",
                "tri ratio=2.73 level=-12dB",
                {
                    "type": "noise",
                    "color": "pink",
                    "level": {
                        "value": "-61dB",
                        "mod": [{"src": "env.tip", "amount": 55}],
                    },
                },
            ],
            "env": {"tip": "0.1ms 13ms 0 1ms"},
            "amp": "0.2ms 47ms 0 10ms",
        },
    }
    heel = {
        "about": "Shoe on the hollow stage",
        "synth": {
            "layers": [
                "sine",
                "tri ratio=2.15 level=-11dB",
                "noise color=pink level=-18dB",
            ],
            "amp": "1ms 65ms 0 8ms",
        },
    }
    room = "reverb kind=room decay=.72s predelay=9ms mix=.10"
    lane(
        "right",
        piano,
        -14,
        0.18,
        ["hp cutoff=135", "filter kind=peak cutoff=516 q=1.1 gain=-2dB", room],
    )
    lane("left", piano, -15, -0.22, ["hp cutoff=96", room])
    lane(
        "wood",
        pluck,
        -9,
        -0.04,
        [
            "hp cutoff=36",
            "filter kind=peak cutoff=174 q=1.4 gain=-4dB",
            "compressor threshold=-16dB ratio=2 attack=30ms release=124ms makeup=2dB",
            room,
        ],
    )
    lane("kick", "tight-kit", -8, 0)
    lane("skin", "tight-kit", -9, -0.11)
    lane("stick", stick, -10, -0.16, [room])
    lane("chick", "tight-kit", -14, 0.28)
    bronze = {
        "about": "Dry Turkish ride, played off the bell with the side of the tip",
        "synth": {
            "layers": [
                {
                    "type": "cymbal",
                    "cymbal": {
                        "kind": "ride",
                        "open": 0.69,
                        "pos": 0.43,
                        "shimmer": 0.29,
                        "size": 0.72,
                        "stick": 0.77,
                        "trash": 0.09,
                    },
                }
            ],
            "amp": "0.4ms 0 1 840ms",
        },
    }
    lane("edge", bronze, -15, -0.29, ["hp cutoff=550", "lp cutoff=9300", room])
    lane("heel", heel, -14, 0.07, [room])
    assert not parts
    # The final pizzicato has its own release. Dampen the short room as
    # the bassist touches the string so a hard-cut export also ends cleanly.
    bass = next(t for t in tracks if t["name"] == "wood")
    bass["auto"] = {
        "palm": {
            "points": [["0b", 0], [f"{end / Q - 0.44}b", 0], [f"{end / Q - 0.05}b", 1]]
        }
    }
    bass["fx"].append(
        {
            "type": "gain",
            "gain": {"value": "0dB", "mod": [{"src": "auto.palm", "amount": -90}]},
        }
    )
    return {
        "meta": {
            "artist": "chirpers",
            "album": "Swifts at the Lights",
            "title": "One Stop Short",
            "track": 2,
            "year": 2026,
        },
        "about": "A piano trio leaves a beat open and keeps changing who gets to fill it.",
        "tempo": BPM,
        "event_stable": True,
        "ceiling": "-1.2dB",
        "tail": "3s",
        "tracks": tracks,
        "master": {
            "fx": [
                "hp cutoff=30",
                "compressor threshold=-15dB ratio=1.55 attack=26ms release=113ms makeup=2dB",
                "filter kind=peak cutoff=2800 q=.75 gain=1.75dB",
                "limiter ceiling=-1.6dB release=86ms",
                "gain gain=2.9dB",
            ]
        },
    }


if __name__ == "__main__":
    out = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).resolve().parents[3] / "songs/chirpers18-t2.yaml"
    )
    out.write_text(json.dumps(build(), indent=2, ensure_ascii=False) + "\n")
