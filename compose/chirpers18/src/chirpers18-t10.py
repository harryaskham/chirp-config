"""Green Again, for a column of air and two hands on a guitar.

The last D of track nine becomes the hinge of the first track, turned
upside down and stretched. The wind changes hands with the delayed line.
The bass has a long walk home; keep time even when it hesitates.
"""

import json
import sys
from collections import defaultdict
from pathlib import Path

BPM = [
    {"at": a, "bpm": v, "ramp": r}
    for a, v, r in [
        (0, 96, False),
        (32, 96, False),
        (80, 132, True),
        (128, 132, False),
        (160, 148, True),
        (192, 148, False),
        (224, 108, True),
        (240, 108, False),
        (288, 164, True),
        (352, 172, True),
        (400, 172, False),
        (448, 120, True),
    ]
]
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
# Each line takes four bars. The first pair of bars carry the call;
# the last two change its direction. Hold the D below the crossing
# light until the other end of the street begins to move.
ROUTE = (
    ("DG", (57, 59, 62), 10),
    ("CA", (60, 59, 55, 52), 10),
    ("BE", (54, 55, 59), 9),
    ("AD", (57, 60, 59, 57), 9),
    ("GF", (59, 57, 54, 52), 8),
    ("ED", (55, 57, 60, 62), 7),
    ("CB", (62, 64, 62, 59), 7),
    ("AE", (57, 55, 52), 6),
    ("DC", (55, 59, 60, 64), 6),
    ("BA", (64, 62, 59, 57), 5),
    ("GF", (57, 59, 62, 64), 5),
    ("Ee", (64, 62, 59, 56), 4),
    ("Ad", (57, 60, 62, 65), 6),
    ("fC", (64, 67, 64, 62), 8),
    ("dA", (60, 62, 64, 69), 9),
    ("fG", (67, 64, 62), 7),
    ("CD", (64, 62, 60, 57), 6),
    ("EB", (55, 57, 59, 62), 5),
    ("DG", (57, 59, 62, 67), 4),
    ("CF", (64, 67, 64, 62), 4),
    ("BE", (59, 57, 55, 52), 3),
    ("Ad", (57, 60, 62, 65), 3),
    ("fC", (64, 67, 69, 67), 2),
    ("GE", (59, 57, 55), 2),
    ("DA", (64, 62, 60, 57), 1),
    ("Dc", (57, 59, 61, 64), 3),
    ("BA", (62, 60, 59, 57), 5),
    ("GE", (57, 56, 52), 7),
    ("De", (57, 56, 52), 9),
    ("AA", (52, 57), 0),
)

# Reeds takes the D in one breath. In Thread the bow holds on while
# the breath grows underneath. Try the same change of hand on the hill.
THREAD = True


# A turn of the key. Take the last D across on the bow; catch it low,
# before the breath comes into focus. Leave the first chord where it was.
BEFORE = True


def key(lanes):
    lanes["bow"] = [
        (0, n, 192, 0.524) if t == 0 else (t, n, d, v) for t, n, d, v in lanes["bow"]
    ]
    lanes["wind"] = [
        (38, n, 233, 0.447) if t == 0 else (t, n, d, v) for t, n, d, v in lanes["wind"]
    ]
    lanes["thumb"].append((17, "D3", 127, 0.334))
    # Answer from inside the running kit. Twelve, six and ten steps,
    # nine ticks each now. Thin only the hand under the turn, never
    # the shoe or rim. The stress changes sides each time round.
    for i in (8, 9, 10, 11, 16, 17, 18, 19, 20, 21):
        a = i * BLOCK + 384
        for name in ("thumb", "rock", "head", "palm"):
            start = a + (123 if name in ("head", "palm") else 0)
            lanes[name] = [e for e in lanes[name] if not start <= e[0] < a + 384]
        weight = (0.95, 0.91, 1, 0.89)[i % 4]
        lean = (0, 4, -2, 2)[i % 4]
        offset = 48 + lean
        # The bass turns under the key, the felt tips it back.
        for j, ((step, _), p) in enumerate(
            zip(TURN, ("D3", "B3", "C3", "G3"), strict=True)
        ):
            k = "thumb" if j % 2 == 0 else "rock"
            v = ((0.742, 0.476, 0.599, 0.533), (0.594, 0.568, 0.723, 0.425))[i % 2][j]
            length = ((86, 41, 68, 63), (57, 63, 91, 49))[i % 2][j]
            lanes[k].append((a + offset + 9 * step, p, length, round(v * weight, 3)))
        lanes["head"].append(
            (
                a + offset + 252 + (-24 if BEFORE else 24),
                "s",
                21,
                round((0.513 if i % 2 else 0.426) * weight, 3),
            )
        )


def arrange():
    lanes = defaultdict(list)

    def note(k, t, n, d, v):
        assert 0 < v <= 1 and d > 0
        lanes[k].append((t, n if isinstance(n, str) else pitch(n), d, round(v, 3)))

    # The four notes rise back up through the bass, then come right
    # side up on the nylon. The gap closes from two beats to nothing.
    for i, (changes, tune, wait) in enumerate(ROUTE):
        start = i * BLOCK
        quick = 8 <= i <= 11 or 16 <= i <= 26
        run = 18 <= i <= 24
        island = i in (13, 14)
        light = i in (0, 1, 12, 13, 14, 27, 28, 29)
        strength = (
            0.89,
            0.85,
            0.84,
            0.91,
            0.85,
            0.89,
            0.93,
            0.95,
            0.88,
            0.92,
            0.99,
            0.91,
            0.83,
            0.79,
            0.8,
            0.86,
            0.89,
            0.94,
            1,
            0.96,
            0.94,
            0.97,
            1,
            0.97,
            1,
            0.9,
            0.86,
            0.83,
            0.79,
            0.8,
        )[i]

        def play(k, u, n, d, v, lag=0, *, base=start, weight=strength):
            note(k, base + 24 * u + lag, n, d, weight * v)

        if i == 29:
            # Rest the bow on the A, then take away the hand under the string.
            play("wind", 0, 57, 237, 0.61)
            play("vessel", 7, 64, 241, 0.55, 3)
            play("body", 0, (48, 55, 59), 310, 0.46, 12)
            play("thumb", 0, 33, 248, 0.5, 3)
            play("wood", 12, 52, 134, 0.53, 1)
            play("print", 18, 60, 131, 0.43, 2)
            play("rock", 24, 59, 117, 0.54, 2)
            play("wire", 28, 64, 146, 0.65, 1)
            play("wind", 32, 52, 216, 0.58, 3)
            play("hem", 36, 55, 117, 0.47)
            play("thumb", 36, 33, 288, 0.55)
            play("wood", 40, 52, 127, 0.56, 4)
            # Alone. Give the open A its last two seconds, no delayed double.
            play("wire", 48, 57, 349, 0.79)
            continue

        # Inside Lane upside down. One player is always carrying the
        # tune, including the two bars where the kit is allowed to sprint.
        line = (62, 59, 60, 55)
        if i in (3, 6, 11, 19, 26):
            line = (62, 59, 60, 64)
        if i in (7, 10, 14, 21, 23):
            line = (64, 60, 62, 57)
        if i in (12, 15, 22):
            line = (65, 62, 64, 60)
        if i in (27, 28):
            line = (57, 60, 59, 64)
        for j, (u, n) in enumerate(zip((0, 12, 18, 28), line, strict=True)):
            dur = (241, 106, 181, 87)[j]
            if quick:
                dur = (192, 88, 136, 75)[j]
            k = "wind" if i not in (4, 7, 9, 13, 16, 19, 23, 26) else "vessel"
            if j in (1, 2) and i in (3, 7, 11, 14, 17, 20, 24, 27):
                k = "wire"
            if i == 0 and j == 0:
                note("wind", 0, 62, 264, 0.44 if THREAD else 0.61)
                if THREAD:
                    note("bow", 0, 62, 121, 0.49)
                continue
            if i in (2, 6, 10, 15, 18, 21, 25) and j == 0 and THREAD:
                play("bow", u, n, 112, 0.45, 0)
                play("wind", u, n, dur, 0.55, 6)
            else:
                play(k, u, n, dur, (0.72, 0.60, 0.68, 0.63)[j], (1, 2, 5, 2)[j])
            if j == (i + 1) % 4 and not light and i != 24:
                play("print", u + wait, n + 12, 78, 0.41, 5)
            if i in (1, 5, 8, 12, 16, 20, 24, 27) and j == 0:
                play("hem", u + wait, n, 128, 0.47, 4)
        if i == 0:
            play("print", 9, 74, 154, 0.37, 1)
        if i == 24:
            play("print", 0, 74, 157, 0.43, 3)
        for j, n in enumerate(tune):
            u = (33, 43, 50, 58)[j] if len(tune) == 4 else (34, 45, 55)[j]
            k = ("wire", "wind", "rock", "hem", "vessel", "wire", "wind")[i % 7]
            if i == 16 and j == 0:
                continue  # The answering E is already on this same key.
            if island:
                k = "bow" if i == 13 else "wind"
            if j == 2 and not light and i % 3 == 0:
                k = "tip"
            play(
                k,
                u,
                n,
                (183, 134, 132, 96)[j],
                (0.64, 0.58, 0.69, 0.56)[j],
                (3, 5, 2, 7)[j],
            )
            if quick and j == 1:
                play("glow", u + 3, n + 12, 87, 0.33, 4)
        if 3 <= i <= 26 and not island:
            # A C B E answers from the other side of the crossing.
            # The first reply slips around the first beat, the last
            # one crosses the downward call in the middle.
            hand = ("rock", "wood", "wire", "rock")[i % 4]
            if hand == "wire" and i in (3, 7, 11, 14, 17, 20, 24, 27):
                hand = "rock"
            lag = (
                9,
                8,
                7,
                6,
                5,
                5,
                4,
                3,
                2,
                2,
                3,
                4,
                5,
                5,
                4,
                3,
                2,
                2,
                1,
                1,
                0,
                0,
                3,
                6,
            )[i - 3]
            for j, (u, n) in enumerate(
                zip((0, 12, 18, 28), (57, 60, 59, 64), strict=True)
            ):
                if i < 6 and j < 6 - i or i >= 25 and j > 27 - i:
                    continue
                play(
                    hand,
                    u + lag,
                    n,
                    (127, 63, 146, 85)[j],
                    (0.68, 0.55, 0.66, 0.58)[j],
                    (3, 5, 1, 4)[j],
                )
            if i in (5, 9, 12, 16, 21, 24):
                play("tip", 26, 71, 79, 0.39, 4)
        # One step of the bridge to each of the first eight pulses.
        # The chord no longer falls on top of the first D.
        if i == 0:
            play("hem", 4, 62, 63, 0.41)
            play("fret", 8, 55, 37, 0.24)
            play("body", 12, (52, 55, 62), 229, 0.46, 9)
            play("thumb", 16, 38, 198, 0.6, 3)
            play("wood", 20, 45, 56, 0.48, 3)
            play("fret", 24, 55, 54, 0.3)
            play("air", 28, 55, 290, 0.49, 6)
        for h, name in enumerate(changes):
            root, fifth, inside, top = VOICING[name]
            u = 32 * h
            if i == 0 and h == 0:
                continue
            if not island and not (run and (i + h) % 3 == 1):
                play(
                    "body",
                    u + (2 if quick else 0),
                    inside,
                    180 if quick else 377,
                    0.48,
                    8,
                )
            if i in (3, 6, 9, 12, 13, 14, 15, 19, 23, 26, 28) and h == 0:
                play("air", u, top, 590, 0.51, 11)
            if island:
                if i == 14 or h == 0:
                    play("thumb", u, root, 410, 0.56, 3)
                if i == 14:
                    play("wood", u + 14, fifth, 166, 0.44, 2)
                continue
            if not light and (h or i % 2 == 0):
                play("wood" if h else "hem", u + 10, inside[0], 78, 0.51, 3)
                if quick:
                    play("wood" if h else "hem", u + 23, inside[1], 58, 0.49, 5)
            if i in (2, 9, 17, 22) and h == 1:
                play("bow", u, root + 12, 422, 0.51, 3)
            pattern = (
                (0, 10, 16, 26),
                (0, 7, 14, 22, 28),
                (0, 6, 14, 19, 27),
                (0, 10, 17, 23, 30),
            )[(i + h) % 4]
            if light:
                pattern = (0, 16)
            elif not quick:
                pattern = (0, 13, 24)
            for j, step in enumerate(pattern):
                bass = (root, fifth, root + 12, root, fifth)[j]
                if len(pattern) == 2:
                    bass = root if not j else fifth
                if j == len(pattern) - 1 and quick:
                    bass = VOICING[ROUTE[i + 1][0][0] if h else changes[1]][0] + (
                        2 if i % 3 else -1
                    )
                play(
                    "thumb",
                    u + step,
                    bass,
                    (96 if i == 1 else 168)
                    if i in (1, 26) and h and not j
                    else (124, 73, 91, 111, 51)[j]
                    if not light
                    else 224,
                    (0.68, 0.49, 0.59, 0.65, 0.45)[j],
                    (3, 6, 1, 2, 4)[j],
                )
        # The A passes from the bass to Wire, to Hem, to Wire.
        if i == 1:
            play("wire", 36, 57, 168, 0.67, 3)
        if i == 26:
            play("hem", 39, 57, 91, 0.61, 3)

    # The brush changes direction in the holes in the tune. Each
    # string describes four bars, not a loop under the full song.
    feet = (
        (0, 7, 10),
        (0, 6, 14),
        (0, 10),
        (0, 3, 11),
        (0, 7, 13),
        (2, 8, 14),
        (0, 6, 9),
        (0, 5, 10, 15),
    )
    wrist = ((4, 12), (4, 12), (4, 11), (4, 12), (4, 13), (4, 12), (4, 10, 12), (4, 12))
    grace = (
        (3, 9),
        (2, 7, 10),
        (6, 13, 15),
        (1, 7, 14),
        (2, 9),
        (6, 11),
        (2, 7, 15),
        (3, 8, 11),
    )
    high = (
        (0, 2, 6, 8, 10, 14),
        (0, 3, 6, 9, 14),
        (2, 5, 8, 10, 13),
        (0, 2, 7, 9, 14),
        (0, 3, 6, 8, 11, 15),
        (0, 2, 5, 7, 10, 14),
        (0, 2, 6, 9, 13),
        (2, 6, 8, 10, 14),
    )
    hands = (
        "0123",
        "4265",
        "1547",
        "6120",
        "7402",
        "2536",
        "1735",
        "0624",
        "3175",
        "4652",
        "1703",
        "6254",
        "3021",
        "0123",
        "7642",
        "6205",
        "7352",
        "4157",
        "6302",
        "7145",
        "2623",
        "4617",
        "3250",
        "6374",
        "1027",
        "4615",
        "3246",
        "1753",
        "0642",
    )
    for bar in range(2, 114):
        i, j = divmod(bar, 4)
        if 52 <= bar < 59 or bar in (31, 86, 111):
            continue
        p = int(hands[i][j])
        drive = 8 <= i <= 11 or 16 <= i <= 26
        fast = 17 <= i <= 25
        weight = (
            0.65 if i < 2 or i >= 27 else 0.81 if not drive else 0.96 if fast else 0.89
        )
        push = (1, 3, 0, 2, 4, 3, 1, 2)[(bar + i) % 8]

        def hit(k, u, n, d, v, late=0, *, at=bar * 384, w=weight, lean=push):
            t = at + 24 * u + (lean if u % 2 else 0) + late
            note(k, t, n, d, w * v)

        for jn, u in enumerate(feet[p] if drive else (0, 10) if i >= 3 else (0,)):
            hit(
                "foot" if drive else "heel",
                u,
                "k" if drive else 40,
                39 if drive else 90,
                (0.72, 0.49, 0.61, 0.48)[jn],
                0 if jn == 0 else 1 + bar % 3,
            )
        if bar < 6 or bar >= 112:
            continue
        backs = wrist[p] if drive else (8,)
        for jn, u in enumerate(backs):
            v = (0.63, 0.55, 0.71, 0.58, 0.76, 0.61, 0.67, 0.56)[(bar + jn * 3) % 8]
            if drive:
                hit("head", u, "s" if jn or p % 3 else "sw", 26, v, push + 1)
            hit("palm", u, 52 if jn else 55, 28, v * 0.88, push)
            if not drive or p in (0, 2, 5) and not jn:
                hit("brush", u, 50, 61, v, 2)
        if drive:
            for jn, u in enumerate(grace[p]):
                if u in feet[p] and not fast:
                    continue
                hit(
                    "head",
                    u,
                    "s",
                    17,
                    (0.22, 0.38, 0.19, 0.31, 0.27)[(bar + jn) % 5],
                    1 + jn % 2,
                )
        for jn, u in enumerate(high[p] if drive else (2, 10) if i >= 3 else (6,)):
            v = (0.47, 0.33, 0.53, 0.3, 0.58, 0.39, 0.49)[(jn + bar // 2) % 7]
            if fast or drive and p in (1, 4, 7):
                hit(
                    "rim",
                    u,
                    "rd" if u in (0, 8) and p in (0, 3, 6) else "h",
                    19,
                    v,
                    (jn + bar) % 3,
                )
            else:
                hit("fret", u, 55, 29, v, 2)
        if drive and (p == 6 or fast and p in (2, 3)):
            hit("fret", 5 if p == 6 else 13, 62, 26, 0.36, 3)
    key(lanes)
    return lanes, len(ROUTE) * BLOCK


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
        "bow",
        "last-light-on-the-estate-amber",
        -11,
        -0.06,
        "hp cutoff=116",
        "lp cutoff=3860",
        "tape drive=.12 warmth=.56",
        "peak cutoff=1040 gain=-3.7dB q=1.1",
        room,
    )
    lane("palm", "inside-lane-palm", -13.4, 0.18, "hp cutoff=170", room)
    kit = "brush-kit-still-owing"
    lane("foot", kit, -9, 0, "hp cutoff=39", "lp cutoff=2300")
    lane("head", kit, -10, 0.07, "hp cutoff=175", "lp cutoff=5800", room)
    lane("rim", kit, -12, 0.27, "hp cutoff=1650", "lp cutoff=8290")
    lane(
        "glow",
        "inside-lane-light",
        -14,
        -0.27,
        "hp cutoff=265",
        "crush bits=11 rate=17000 mix=.29",
        "delay time=249ms feedback=.22 tone=2700 mix=.21 ping_pong=true",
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
                "rise": {"points": [["0b", 0], ["3b", 0], ["16b", 0.69], ["32b", 1]]},
                "arc": {
                    "points": [
                        ["0b", 0],
                        ["48b", 0],
                        ["80b", 0.34],
                        ["144b", 0.53],
                        ["184b", 0.49],
                        ["212b", 0.1],
                        ["240b", 0.06],
                        ["296b", 0.54],
                        ["400b", 0.52],
                        ["440b", 0.17],
                        ["464b", 0.04],
                        ["480b", 0],
                    ]
                },
                "land": {
                    "points": [
                        ["0b", 0],
                        [f"{b - 0.78}b", 0],
                        [f"{b - 0.38}b", 0.08],
                        [f"{b - 0.15}b", 0.27],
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
                        "value": "7.8dB",
                        "mod": [{"src": "auto.rise", "amount": 3.9}],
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
