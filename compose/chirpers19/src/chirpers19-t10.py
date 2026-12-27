"""Cullet. One cracked note gathers the others back around it."""

import json, sys
from pathlib import Path
from collections import defaultdict


TITLE, N, BPM = "Cullet", 10, 126
ABOUT = "Put the broken glass back into the furnace. The first bottle is still in there. Turn the rim until the two beating notes make one note and the dark third turns clear."
FORM = [
    ("shards", 8),
    ("feed", 12),
    ("furnace", 12),
    ("pour", 16),
    ("facets", 8),
    ("float", 8),
    ("thread", 8),
    ("turn", 8),
    ("quench", 8),
    ("clear", 16),
    ("colour", 8),
    ("cool", 8),
    ("bottle", 8),
]
LAND = ("pour", "clear")
Q = 96
B = 4 * Q
S = Q // 4
START = {}
length = 0
for part, bars in FORM:
    START[part] = length
    length += bars
END = length * B


def pitch(n):
    if isinstance(n, str):
        return n
    if type(n) in (list, tuple):
        return ",".join(map(pitch, n))
    return "C C# D D# E F F# G G# A A# B".split()[n % 12] + str(n // 12 - 1)


def score(rows):
    words = []
    prev = 0
    ordered = sorted(rows)
    for (t, n, d, v), z in zip(
        ordered, [r[0] for r in ordered[1:]] + [END], strict=True
    ):
        assert prev <= t < z <= END and 0 < v <= 1, (t, n, z, v)
        if t > prev:
            words.append(f"R/{(t - prev) / Q:.9f}b")
        prev = min(t + d, z)
        words.append(f"{pitch(n)}/{(prev - t) / Q:.9f}b@{v:.3f}")
    if prev < END:
        words.append(f"R/{(END - prev) / Q:.9f}b")
    return " ".join(words)


def mod(value, *links):
    return dict(value=value, mod=[dict(src=k, amount=v) for k, v in links])


def ads(a, d, s=0, r=25, c=1):
    return dict(a=f"{a}ms", d=f"{d}ms", s=s, r=f"{r}ms", curve=c)


def osc(wave="sine", db=0, **kw):
    return dict(wave=wave, level=f"{db}dB", **kw)


def noise(db=0, color="white"):
    return dict(type="noise", color=color, level=f"{db}dB")


def tone(kind, cutoff, q=0.707):
    return dict(kind=kind, cutoff=cutoff, q=q)


def synth(about, layers, amp, filters=(), env=None, **kw):
    return dict(
        about=about,
        play=dict(gate=1, event_stable=True),
        synth=dict(layers=layers, amp=amp, filters=list(filters), env=env or {}, **kw),
    )


def duck(depth, release):
    return dict(
        type="duck",
        by="kick",
        attack="2ms",
        release=f"{release}ms",
        depth=f"-{depth}dB",
    )


def line(p):
    return dict(points=[[f"{b:.7f}b", v] for b, v in p])


# The top note is passed between bell, bowed rim and the folded sheet below.
# First time down: D Bb A G. Second: C Ab G F. At the end the flat third
# of C, heard in the chord all along, slides up the last semitone.
CHORDS = [(50, 57, 62, 70), (48, 55, 62, 69), (46, 53, 60, 67), (43, 50, 58, 65)]
FIRE = [(48, 55, 63, 70), (44, 51, 60, 67), (46, 53, 62, 65), (43, 50, 59, 65)]
LIGHT = [(48, 55, 64, 74), (45, 52, 60, 67), (41, 48, 57, 64), (43, 50, 60, 65)]


def parts():
    ev = defaultdict(list)
    for name, bars in FORM:
        rising = name in ("furnace", "turn", "quench")
        full = name in ("pour", "facets", "clear", "colour")
        air = name in ("float", "thread")
        last = name in ("clear", "colour", "cool", "bottle")
        tail = name == "bottle"
        bright = name == "clear" or name == "colour"
        for j in range(bars):
            b = START[name] + j
            q = j % 4
            pair = j // 2 % 4
            first = name == "shards"
            cut = name == "quench"
            fade = name == "cool"
            widen = name == "facets" or name == "colour"

            def put(k, i, n, d, v, m=0):
                ev[k].append((b * B + round(S * i) + m, n, round(d), round(v, 3)))

            # A complete stroke must still fit between the quiet fragments.
            if not (
                air
                and (name == "thread" or j >= 4)
                or name == "furnace"
                and j >= 10
                or cut
                and j >= 6
                or tail
                and j >= 4
            ):
                for i in (0, 4, 8, 12):
                    if (
                        q == 3
                        and i == 12
                        and not bright
                        or first
                        and j < 2
                        and i in (4, 12)
                    ):
                        continue
                    put("kick", i, 31, 67, 0.97 if i == 0 else 0.926)
                if q == 3 and (full or name == "feed"):
                    put("kick", 14, 31, 39, 0.57)
            if not (
                air
                or first
                and j < 4
                or name == "furnace"
                and j >= 10
                or cut
                and j >= 6
                or tail
            ):
                for i in (4, 12):
                    put("hand", i, "cp", 42, 0.719, 3)
                if j % 2:
                    put("hand", 7, "rs", 21, 0.436, 4)
                for i in (2, 6, 10, 14):
                    put(
                        "hat",
                        i,
                        "oh" if full or i == 14 else "h",
                        34,
                        0.657 if i % 8 == 2 else 0.512,
                        1,
                    )
                for i in (1, 5, 7, 11, 13) if j % 2 else (3, 7, 9, 13, 15):
                    put("hiss", i, 72, 16, 0.487 if i % 4 == 3 else 0.291, 4)
                if widen or name == "clear" and j >= 8:
                    for i in (0, 3, 7, 10, 14):
                        put("foil", i, "rd", 48, 0.619 if i % 2 else 0.512, 2)
            if not (cut or name == "furnace" and j >= 10 or tail or air):
                for i, n in ((9, 72), (12, 77)) if q % 2 == 0 else ((1, 77), (4, 72)):
                    put("click", i, n, 18, 0.553 if i in (9, 1) else 0.462, 3)
            root = [31, 31, 34, 29, 27, 27, 29, 26][j % 8]
            if name in ("furnace", "turn", "quench", "float", "thread"):
                root = (36, 32, 34, 31)[pair]
            if bright or fade or tail:
                root = 36
            if first and j < 4:
                root = 31
            if not (
                name == "furnace"
                and j >= 7
                or name == "thread"
                or cut
                and j >= 3
                or tail
                and j >= 6
            ):
                if full:
                    steps = [
                        (1, 0, 47),
                        (3, 7, 23),
                        (5.5, 0, 36),
                        (7, 0, 34),
                        (10, 7, 49),
                        (13, 0, 58),
                    ]
                    if q == 1:
                        steps = [
                            (2, 0, 72),
                            (6, 0, 58),
                            (9, 7, 42),
                            (11, 0, 47),
                            (14, 10, 28),
                        ]
                    if q == 2:
                        steps = [
                            (0, 0, 63),
                            (3, 0, 30),
                            (5, 7, 39),
                            (8.5, 0, 72),
                            (12, 7, 36),
                            (14.5, 0, 32),
                        ]
                    if q == 3:
                        steps = [
                            (2, 0, 74),
                            (6, 0, 34),
                            (9, 7, 64),
                            (13, 0, 32),
                            (15, 7, 21),
                        ]
                    if bright and not q % 2:
                        steps = [
                            (0, 0, 161),
                            (7, 0, 32),
                            (9, 0, 57),
                            (12, 0, 26),
                            (14, 0, 41),
                        ]
                    if bright:
                        steps = [(i, 0, d) for i, k, d in steps]
                    if name == "colour":
                        steps = (
                            [(1, 0, 47), (4.5, 0, 50), (8, 0, 127), (14, 0, 36)]
                            if j % 2
                            else [(2, 0, 86), (7, 0, 31), (10, 0, 101)]
                        )
                    if name == "facets" and q % 2:
                        steps = steps[::2]
                else:
                    steps = (
                        [(0, 0, 133), (7, 7, 33), (10, 0, 72)]
                        if j % 2 == 0
                        else [(2, 0, 73), (6, 7, 43), (10, 0, 97)]
                    )
                    if air or tail or first and j < 2:
                        steps = [(0, 0, B - 57)]
                for h, (i, k, d) in enumerate(steps):
                    n = root + k
                    if n > 42:
                        n -= 12
                    v = (
                        0.62
                        if air or tail
                        else 0.905
                        if h == 0
                        else 0.8
                        if k == 0
                        else 0.718
                    )
                    put("floor", i, n, d, v, 1 if i % 2 else 0)
                    if (
                        full
                        and (i % 2 or h == 0 or q == 2)
                        or name == "feed"
                        and j >= 4
                        or fade
                        and not q % 2
                    ):
                        put(
                            "throat",
                            i,
                            n + 12 + (7 if name == "colour" and h == 2 else 0),
                            d + 7,
                            v * 0.939,
                            1,
                        )
                    if full and (q % 2 or h in (0, 3)) and name != "colour":
                        put("fold", i, n + 12, d + 3, v * 0.881, 3)
            chord = (LIGHT if last else FIRE if rising or air else CHORDS)[pair]
            if full:
                # A different pair of openings in each side of the sheet.
                if bright and j % 2 == 0:
                    put("sheet", 0, chord, B + 110, 0.659)
                elif not bright or j % 4 == 3:
                    put("sheet", 2, chord, 141, 0.617)
                if not bright and q != 3 or bright and q == 1:
                    put("sheet", 10, chord, 93, 0.546)
                if q == 3:
                    put("small", 13, (chord[-2], chord[-1]), 49, 0.53)
            if name == "feed" or name == "turn" or name == "cool":
                if not j % 2:
                    put("sheet", 2, chord, 230, 0.487)
                for i in (3, 7, 12):
                    put(
                        "small",
                        i,
                        chord[(i + j) % 4] + 12,
                        37,
                        0.55 if i == 3 else 0.42,
                    )
            if first or air or tail:
                if j % 2 == 0 and not (tail and j >= 4):
                    put(
                        "air",
                        0,
                        (55, 62) if first else (48, 55) if tail else chord[:3],
                        2 * B - 127,
                        0.575,
                    )
                if first or not tail or j < 4:
                    for i, n in ((0, 62), (5, 58), (8, 57), (13, 55)):
                        if j % 2 and i != 8:
                            continue
                        put(
                            "chip",
                            i,
                            n + (12 if first and j >= 4 or name == "thread" else 0),
                            53,
                            0.672 if i == 0 else 0.48,
                        )
            if name == "feed" or name == "float" or full and (j >= 4 or bright) or fade:
                # Blowpipe's opening cell now spans eight bars.
                if not j % 2:
                    put(
                        "bell",
                        0,
                        (72, 68, 67, 65)[pair]
                        if not bright
                        else (72, 69, 67, 65)[pair],
                        B + 180,
                        0.61,
                    )
                if j % 2 and full:
                    put(
                        "bell",
                        10,
                        (67, 65, 63, 62)[pair] + (1 if bright and pair == 2 else 0),
                        119,
                        0.448,
                    )
            if name == "furnace" or cut:
                if j == 0:
                    put("wind", 0, (48, 55), (bars - 1) * B - 27, 0.763)
                if j % 2 == 0 and j < bars - 2:
                    put("sheet", 0, chord, 2 * B - 19, 0.475)
                if not j:
                    # At first, each bell strike breaks into fragments.
                    # The next time, scatter them outwards from a single chord.
                    span = (bars - 1) * B
                    n = 92 if not cut else 64
                    for a in range(n):
                        x = a / n
                        t = round(
                            span
                            * (
                                1.7 * x - 0.7 * x * x
                                if not cut
                                else 0.36 * x + 0.64 * x * x
                            )
                        )
                        k = ("chip", "small", "bell")[a % 3]
                        p = (72, 68, 67, 65, 62, 55)[a % 6]
                        if cut:
                            p = (60, 67, 70, 75, 79, 82)[a % 6]
                        ev[k].append(
                            (b * B + t, p, 35 + round(35 * x), 0.443 + 0.187 * x)
                        )
                if j >= bars - 5 and j < bars - 1:
                    for i in range(0, 16, 2 if cut or j < bars - 3 else 1):
                        put(
                            "rattle",
                            i,
                            "s",
                            19,
                            0.27 + 0.19 * (i % 4 == 0) + 0.061 * (j - bars + 5),
                        )
                if j == bars - 1:
                    if not cut:
                        for i, n in ((1, 60), (4, 55), (7, 53), (13, 43)):
                            put("throat", i, n, 41, 0.713)
                    else:
                        put("seam", 0, 63, B + 155, 0.789)
            if name in ("thread", "clear", "colour", "turn"):
                # The quiet bowed line is back in the last opening, in daylight.
                notes = (
                    (67, 70, 72, 63, 62, 65, 63, 59)
                    if not last
                    else (67, 71, 72, 76, 74, 77, 76, 72)
                )
                if name != "clear" or j >= 4:
                    put(
                        "rim",
                        0,
                        notes[j % 8],
                        B - 35 if q % 2 else 192,
                        0.628 if not last else 0.741,
                    )
                    if q % 2 == 0:
                        put("rim", 10, notes[(j + 1) % 8], 98, 0.44)
            # The singing line does not stop at the lip of the furnace:
            # keep the bow moving after the kick returns, then harden it
            # into an answering fanfare an octave above the low ostinato.
            if name in ("turn", "facets", "colour", "clear"):
                if j % 2 == 0:
                    put("wing", 0, chord[1:], B + 149, 0.68 if bright else 0.54)
                if name == "colour" or name == "facets" and j >= 4:
                    for i, z in ((1, 1), (6, 0), (10, 2), (14, 1)):
                        if i == 14 and j % 2:
                            continue
                        put(
                            "tongue",
                            i,
                            chord[z] + 12,
                            78 if i == 1 else 42,
                            0.662 if i in (1, 10) else 0.51,
                        )
                if name == "clear" and j < 4:
                    for i, z in ((3, 0), (7, 1), (10, 2)):
                        put("tongue", i, chord[z] + 12, 64, 0.625)
            if name == "bottle":
                if j < 4:
                    put("bell", 0, (72, 68, 67, 65)[j], 215, 0.558)
                if j == 4:
                    put("throat", 0, 48, 192, 0.72)
                if j == 5:
                    put("bell", 0, 60, 256, 0.65)
                    put("wing", 0, (55, 62, 64, 72), B + 190, 0.533)
                if j == 6:
                    put("floor", 0, 36, 284, 0.724)
                if j == 7:
                    put("click", 10, 77, 30, 0.64)
                    put("click", 13, 72, 33, 0.573)
    return ev


def build():
    e = parts()
    tracks = []

    def lane(k, patch, gain, pan, *fx, auto=None):
        tr = dict(
            name=k,
            patch=patch,
            score=score(e.pop(k)),
            gain=f"{gain}dB",
            pan=pan,
            fx=list(fx),
            seed=19100 + len(tracks),
        )
        if auto:
            tr["auto"] = auto
        tracks.append(tr)

    kick = synth(
        "A tight downward punch with a second rubber beater.",
        [
            osc(),
            osc("triangle", -11, ratio=1.997),
            dict(type="noise", level=mod("-67dB", ("env.tip", 58))),
        ],
        ads(0.15, 267, 0, 17, 3.9),
        ["hp cutoff=26", "lp cutoff=5200"],
        dict(tip=ads(0.1, 3), body=ads(0.1, 39, 0, 5, 5)),
        pitch=mod(0, ("env.tip", 15), ("env.body", 22)),
        drive=0.37,
    )
    lane("kick", kick, -5, 0)

    lane("hand", "909", 2, 0.06, "hp cutoff=177")
    lane("hat", "909", 0, -0.22, "hp cutoff=1920", "lp cutoff=13700")
    lane("foil", "909", -2, 0.17, "hp cutoff=2540")
    lane("hiss", "silver-bath-rain", -6, 0.35)
    lane(
        "click", "pressure-lock-valve", -4, -0.16, "reverb kind=room decay=.62s mix=.11"
    )
    lane("rattle", "909", -2, -0.1, "hp cutoff=226", "lp cutoff=4740")
    floor = synth(
        "The last root. Let the octave die away, never the fundamental.",
        [osc(), osc("sine", -11, ratio=2), osc("triangle", -8, ratio=1.001)],
        ads(2, 270, 0.71, 31),
        ["lp cutoff=296"],
        dict(hit=ads(0.6, 91)),
        pitch=mod(0, ("env.hit", 0.8)),
        drive=0.25,
    )
    lane("floor", floor, -6, 0, duck(9, 125))
    lane("throat", "blowpipe-throat", -9, 0, duck(5, 118))
    fold = synth(
        "The old tube hammered into a reed. Both sides of the fold meet at a third harmonic.",
        [
            osc("saw", -6, name="low"),
            osc(
                "pulse",
                -8,
                width=mod(0.16, ("env.r", 0.32)),
                semi=mod(7, ("env.r", 12)),
                sync="low",
            ),
            osc(
                "triangle",
                -6,
                ratio=2.997,
                pm=[{"from": "low", "depth": mod(0.12, ("env.r", 1.23))}],
            ),
        ],
        ads(1, 173, 0.32, 22),
        ["hp cutoff=116", tone("lp", mod(250, ("env.r", 2.61)), 1.57)],
        dict(r=ads(21, 149, 0.039, 22, 2.29)),
        drive=0.34,
    )
    lane("fold", fold, -10, 0.07, duck(7, 138))
    lane(
        "air",
        "pressure-lock-air",
        -12,
        -0.14,
        "chorus mix=.39",
        "reverb kind=hall decay=2.4s mix=.34",
    )
    lane(
        "chip",
        "anneal-cone",
        -13,
        -0.359,
        "hp cutoff=246",
        "lp cutoff=3320",
        "delay time=3/16 feedback=.32 mix=.26 ping_pong=true tone=2190",
    )
    lane(
        "small",
        "marver-roll",
        -11,
        0.34,
        "hp cutoff=254",
        "reverb kind=plate decay=1.34s mix=.19",
    )
    lane(
        "bell",
        "blowpipe-bell",
        -11,
        0.143,
        "delay time=3/16 feedback=.297 mix=.234 ping_pong=true tone=3140",
        "reverb kind=hall decay=2.71s mix=.296",
    )
    sheet = synth(
        "Beating fifths. Triangles in the middle, two widely scattered, unequally spaced saw octaves around them.",
        [
            osc("triangle", -5),
            osc("saw", -8, unison=4, spread=0.98, detune=0.23),
            osc("saw", -11, ratio=2.003, unison=3, spread=0.845, detune=0.29),
        ],
        ads(29, 419, 0.541, 180),
        ["hp cutoff=154", tone("lp", mod(736, ("env.f", 2.34)), 1.07)],
        dict(f=ads(67, 405, 0.134, 80, 1.85)),
    )
    lane(
        "sheet",
        sheet,
        -10,
        0,
        "chorus mix=.36",
        "reverb kind=plate decay=1.83s mix=.216",
        duck(7, 188),
    )
    wind = synth(
        "A fifth blown through the furnace. Broad-band air comes through as the bell breaks up.",
        [
            osc("saw", -9, cents=-7),
            osc("pulse", -8, width=0.32, cents=7),
            noise(-7, "pink"),
        ],
        ads(8019, 3607, 0.748, 102),
        [tone("bp", mod(367, ("env.draw", 2.41)), 1.63)],
        dict(draw=ads(12370, 4820, 0.4)),
    )
    lane(
        "wind",
        wind,
        -9,
        0.076,
        "chorus mix=.31",
        "reverb kind=hall decay=1.082s mix=.116",
    )
    seam = synth(
        "Two close lines beat against one another until the minor third eases up to major.",
        [
            osc("saw", -7, semi=mod(-0.24, ("env.w", 0.24))),
            osc("saw", -7, semi=mod(0.24, ("env.w", -0.24))),
            osc("triangle", -4),
        ],
        ads(73, 1282, 0.64, 249),
        ["hp cutoff=175", tone("lp", mod(731, ("env.w", 1.64)))],
        dict(w=ads(1870, 462, 0.987)),
        pitch=mod(0, ("env.w", 1)),
    )
    lane("seam", seam, -7, 0, "chorus mix=.32", "reverb kind=hall decay=2.61s mix=.36")
    rim = synth(
        "A wet finger around the first bottle. At the front of the stroke the overtone is sharp, then it finds the octave.",
        [
            osc(name="breath", ratio=2.713, audible=False),
            osc(
                "sine",
                -5,
                pm=[{"from": "breath", "depth": mod(0.017, ("env.bow", 0.638))}],
            ),
            osc("triangle", -8, semi=mod(12, ("env.bow", 0.24))),
            osc("saw", -15, cents=4),
        ],
        ads(84, 396, 0.68, 170),
        [tone("lp", mod(1110, ("env.bow", 1.19)), 1.15)],
        dict(bow=ads(106, 352, 0.146)),
        pitch=mod(0, ("env.bow", -0.27)),
    )
    lane(
        "rim",
        rim,
        -9,
        -0.176,
        "hp cutoff=206",
        "chorus mix=.38",
        "delay time=3/16 feedback=.21 mix=.213 ping_pong=true tone=2320",
        "reverb kind=hall decay=2.71s mix=.219",
        duck(4, 132),
    )
    wing = synth(
        "Both sides of the blown fifth bend in to the middle. The bowed note leaves a beating edge.",
        [
            osc("triangle", -6),
            osc(
                "saw",
                -9,
                semi=mod(-0.16, ("env.w", 0.16)),
                unison=4,
                spread=0.94,
                detune=0.28,
            ),
            osc(
                "saw",
                -9,
                semi=mod(0.16, ("env.w", -0.16)),
                unison=3,
                spread=0.86,
                detune=0.32,
            ),
        ],
        ads(118, 776, 0.55, 489),
        ["hp cutoff=224", tone("lp", mod(1324, ("env.w", 1.46)))],
        dict(w=ads(580, 294, 0.87)),
    )
    lane(
        "wing",
        wing,
        -12,
        0,
        "chorus mix=.37",
        "reverb kind=hall decay=2.31s mix=.29",
        duck(5, 169),
    )
    tongue = synth(
        "A round call from three short trumpets down in the glass.",
        [
            osc(
                "pulse",
                -6,
                width=mod(0.29, ("env.t", 0.16)),
                unison=3,
                detune=0.21,
                spread=0.77,
            ),
            osc("triangle", -4, ratio=2.001),
            osc("saw", -7, cents=-6),
        ],
        ads(17, 199, 0.29, 71),
        ["hp cutoff=160", tone("lp", mod(697, ("env.t", 1.87)), 1.33)],
        dict(t=ads(32, 201, 0.061)),
        pitch=mod(0, ("env.t", -0.59)),
    )
    lane(
        "tongue",
        tongue,
        -9,
        0.125,
        "delay time=3/16 feedback=.27 mix=.195 tone=2890 ping_pong=true",
        "reverb kind=plate decay=1.45s mix=.17",
        duck(5, 132),
    )

    assert not e
    end = END / Q
    return dict(
        meta=dict(
            artist="chirpers", album="Pressure Glass", year=2026, track=N, title=TITLE
        ),
        about=ABOUT,
        tempo=BPM,
        event_stable=True,
        ceiling="-1.2dB",
        tail="0s",
        tracks=tracks,
        master=dict(
            auto=dict(land=line([(0, 0), (end - 1, 0), (end - 0.03, 1)])),
            fx=[
                "hp cutoff=25",
                "glue threshold=-14dB ratio=1.75 attack=24ms release=104ms mix=.61",
                "gain gain=4.2dB",
                "limiter ceiling=-1.35dB release=80ms",
                "gain gain=2dB",
                dict(type="gain", gain=mod("0dB", ("auto.land", -100))),
            ],
        ),
    )


def timing():
    def frame(q):
        return round(48000 * q * 60 / BPM)

    return dict(
        title=TITLE,
        track=N,
        meter="4/4",
        tempo=BPM,
        quarter_ticks=Q,
        bars=length,
        drops=[START[k] * 4 for k in LAND],
        sections=[
            dict(
                name=k,
                bar=START[k] + 1,
                bars=v,
                beat=START[k] * 4,
                end=(START[k] + v) * 4,
                frame=frame(START[k] * 4),
            )
            for k, v in FORM
        ],
    )


if __name__ == "__main__":
    out = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).resolve().parents[3] / "songs" / f"chirpers19-t{N}.yaml"
    )
    out.write_text(json.dumps(build(), indent=1, ensure_ascii=False) + "\n")
    if len(sys.argv) > 2:
        Path(sys.argv[2]).write_text(json.dumps(timing(), indent=1) + "\n")
