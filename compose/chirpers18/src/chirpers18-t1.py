"""Inside Lane · quartet for Swifts at the Lights. Run to stdout; no external score."""

import json
from collections import defaultdict

BPM = 164
FORM = [
    ("lights", 8),
    ("lane", 16),
    ("kerb", 16),
    ("spokes", 20),
    ("coast", 12),
    ("weave", 16),
    ("flight", 20),
    ("home", 16),
    ("green", 8),
]
BAR = 16
END = BAR * sum(n for _, n in FORM)
# 16ths: the back of every pair is late. The ride is a step ahead of the snare hand.
KIT = "brush-kit"
CHAIRS = {
    "swift": (
        {
            "extends": "tenor-sax amp.a=13ms amp.r=57ms",
            "synth": {
                "pitch": {
                    "value": 0,
                    "mod": [
                        {"src": "expr.lip", "amount": 1},
                        {"src": "lfo.vib", "amount": 0.068},
                        {"src": "rand", "amount": 0.023},
                    ],
                },
                "filters": [
                    "hp cutoff=92",
                    "peak cutoff=890 q=1.7 gain=-2dB",
                    "peak cutoff=2280 q=1.15 gain=-2.8dB",
                    "lp cutoff=5600",
                ],
            },
            "fx": ["reverb kind=room decay=.73s mix=.123 early=.6 predelay=9ms"],
        },
        -0.8,
        -0.12,
    ),
    "wire": ("jazz-box layers.0.pick=0.147 layers.0.pickup=0.211", -7, 0.32),
    "rubber": ("finger-bass layers.0.pick=0.203 layers.0.pickup=0.157", -5, 0),
    "heel": (KIT, -6.4, 0),
    "skin": (KIT, -7.2, -0.07),
    "tip": (KIT, -9, -0.32),
    "foot": (KIT, -8, 0.21),
}
# bass root, upper three fretted notes, and compatible melody pool by chord
CH = {
    "d": (38, (53, 60, 64), (62, 64, 65, 69, 71, 72, 76)),  # Dm9
    "g": (31, (53, 59, 64), (59, 62, 65, 67, 69, 71, 76)),  # G13
    "c": (36, (52, 59, 62), (60, 62, 64, 67, 71, 74, 76)),
    "b": (35, (50, 57, 65), (59, 62, 65, 69, 72, 74, 76)),
    "f": (41, (52, 57, 71), (60, 64, 65, 69, 71, 72, 76)),
    "a": (33, (55, 61, 65), (61, 64, 65, 67, 70, 73, 76)),
    "e": (40, (55, 62, 66), (59, 62, 64, 66, 67, 71, 74)),
    "x": (34, (53, 57, 64), (58, 60, 62, 65, 69, 72, 76)),
    "s": (33, (55, 60, 62), (60, 62, 64, 67, 69, 72, 74)),
    "u": (39, (55, 61, 65), (58, 61, 63, 65, 67, 69, 73)),
}
CHANGES = {
    "lights": "ddgd dfgs",
    "lane": "dfgb cxsa ddgg bfea",
    "kerb": "xuce fgsd xxef buga",
    "spokes": "ddgg cfba dxgs fbue gxsa",
    "coast": "ffcc bbxx eess",
    "weave": "ddfc ggbb eexc usaa",
    "flight": "dfgb cxsa dxue fbgg bxsa",
    "home": "dfgb cxsa ddgg bfgs",
    "green": "dfgc bees",
}
NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]


def pitch(p):
    return NAMES[p % 12] + str(p // 12 - 1)


def score(events):
    tokens = []
    cursor = 0
    events = sorted(events)
    for i, (at, note, hold, vel, marks) in enumerate(events):
        limit = events[i + 1][0] if i + 1 < len(events) else END
        assert at >= cursor - 1e-6 and limit > at, (at, note, cursor, limit)
        if at - cursor > 0.00001:
            tokens.append(f"R/{(at - cursor) / 4:.9f}b")
        length = min(hold, limit - at)
        tokens.append(f"{note}/{length / 4:.9f}b@{min(0.99, vel):.3f}{marks}")
        cursor = at + length
    if END - cursor > 0.00001:
        tokens.append(f"R/{(END - cursor) / 4:.9f}b")
    return " ".join(tokens)


# Swerve: up a minor third, slip back a semitone, clear the roof in a fourth.
SWERVE = (69, 72, 71, 76)
HEAD = [
    ((0, 3, 5, 8, 13), (*SWERVE, 74)),
    ((2, 4, 7, 10, 11), (72, 69, 65, 64, 69)),
    ((1, 3, 5, 8, 10, 14), (67, 69, 71, 74, 71, 69)),
    ((0, 6, 9), (65, 62, 64)),
    ((0, 3, 5, 9, 12), (64, 67, 65, 71, 69)),
    ((1, 4, 6, 7, 10), (65, 64, 62, 60, 57)),
    ((2, 5, 8, 11, 13), (60, 62, 67, 69, 72)),
    ((0, 3, 8), (70, 67, 61)),
]
# Solos consist of uneven utterances separated by actual breathing bars.
SOLO = [
    (0, 2, 3, 5, 8, 11, 12, 14),
    (1, 4, 7, 10),
    (0, 1, 2, 4, 5, 7, 9, 10, 12),
    (3, 8),
    (),
    (6, 7, 9, 11, 13, 14),
    (0, 3, 5, 6, 7, 10, 13),
    (0, 4, 10),
    (1, 3, 6, 9, 12, 15),
    (2, 5, 8, 10, 11, 13),
    (0, 2, 4, 5, 6, 7, 8, 11, 14),
    (0,),
    (),
    (2, 3, 4, 7, 8, 11, 12, 14),
    (1, 5, 9, 13),
    (0, 4),
    (0, 1, 3, 6, 7, 9, 12, 13, 15),
    (1, 3, 5, 7, 8, 9, 10, 11, 13, 15),
    (0, 3, 5, 8, 10),
    (0,),
]
LINES = [
    "23436543",
    "1352",
    "123234564",
    "31",
    "",
    "012354",
    "5431234",
    "521",
    "123454",
    "312345",
    "654321023",
    "4",
    "",
    "12365432",
    "1356",
    "42",
    "345432156",
    "6543210123",
    "54231",
    "2",
]


def compose():
    events = defaultdict(list)
    bar = 0
    for part, size in FORM:
        harmony = CHANGES[part].replace(" ", "")
        assert len(harmony) == size
        for j, ch in enumerate(harmony):
            root, shape, pool = CH[ch]
            nextroot = CH[harmony[(j + 1) % size]][0]
            phase = j % 4
            quiet = part == "coast"
            start = part == "lights"
            out = part == "green"
            last = j == size - 1
            lift = part in ("home", "flight", "weave")
            sway = (0.22, 0.27, 0.18, 0.24)[phase] if not quiet else 0.31
            pressure = {
                "lights": 0.91,
                "kerb": 0.91,
                "coast": 0.73,
                "home": 1.1,
                "green": 0.87,
            }.get(part, 1)

            def put(w, t, p, d, v, mark="", delay=0, *, bar=bar, sway=sway, pressure=pressure):
                n = p if isinstance(p, str) else pitch(p)
                time = bar * BAR + t + (sway if t % 2 == 1 else 0) + delay
                assert 0 <= time < END
                events[w].append((round(time, 6), n, d, v * pressure, mark))

            lean = (
                (start and j < 6)
                or (part == "lane" and j < 8)
                or (part == "weave" and phase in (0, 3))
            )

            def reed(times, notes, weight=1, *, quiet=quiet, put=put, low=start):
                if low:
                    notes = tuple(p - 12 for p in notes)
                for i, (t, p) in enumerate(zip(times, notes, strict=True)):
                    gap = (times[i + 1] if i + 1 < len(times) else BAR) - t
                    sustain = gap >= 3 and (i == len(times) - 1 or i % 3 == 0)
                    length = min(
                        gap - 0.12,
                        (6.9 if quiet else 4.8) if sustain else 1.49 if gap > 1 else 0.79,
                    )
                    v = (0.86 if i == 0 or t == 8 else (0.59, 0.73, 0.64, 0.81)[i % 4]) * weight
                    # Loose lower lip into strong notes. Let air out of the longer vowels.
                    sub = 0.57 if quiet else 0.32 if p > 69 else 0.24
                    lip = (
                        "-.23>-.04>0>.02>-.09" if i == 0 else ".04>0>-.2" if sustain else "0>-.04>0"
                    )
                    put(
                        "swift",
                        t,
                        p,
                        length,
                        v * 0.92,
                        f"^sub={sub}^lip={lip}",
                        0.035 if quiet else (0.01, 0.061, -0.035, 0.01)[i % 4],
                    )

            if out and last:
                for t, p, d, v in zip(
                    (0, 3, 5, 7), SWERVE, (1.7, 1.1, 1, 3.4), (0.84, 0.76, 0.7, 0.98), strict=True
                ):
                    put("swift", t, p, d, v * 0.93, "^sub=.26^lip=-.12>0>0")
                put("foot", 0, "hp", 0.7, 0.53)
                bar += 1
                continue
            # Rubber's back answer sinks as Swerve rises. The thumb clips the fifth.
            if not (start and j == 0) and not (out and j >= size - 2):
                if quiet:
                    bass = (
                        [(0, root, 7), (10, root + 7, 2)]
                        if j % 2 == 0
                        else [(3, root + 12, 3), (9, root + 7, 4)]
                    )
                elif part == "weave":
                    bass = [
                        (t, root + delta, 1.4)
                        for t, delta in zip(
                            ((0, 3, 6, 9, 12, 15), (2, 5, 8, 11, 14), (1, 4, 7, 10, 13))[j % 3],
                            (0, 7, 10, 12, 7, 5),
                        )
                    ]
                elif part == "kerb":
                    bass = [
                        (0, root, 3.6),
                        (5, root + 12, 1.3),
                        (7, root + 7, 1),
                        (10, root, 2.2),
                        (13, nextroot - 1, 1),
                    ]
                else:
                    bass = [
                        [
                            (0, root + 12, 2),
                            (3, root + 7, 1.1),
                            (6, root + 5, 1.2),
                            (8, root, 3.3),
                            (14, root + 7, 0.9),
                        ],
                        [
                            (0, root, 5.2),
                            (6, root + 7, 1.1),
                            (9, root + 12, 2),
                            (13, nextroot + 1, 1),
                        ],
                        [
                            (0, root, 2.5),
                            (5, root + 7, 1),
                            (8, root + 12, 3),
                            (11, root + 7, 1.2),
                            (14, root, 1.3),
                        ],
                        [
                            (0, root, 3),
                            (4, root + 7, 1),
                            (7, root + 12, 1.2),
                            (10, nextroot + 2, 2),
                            (13, nextroot - 1, 1.5),
                        ],
                    ][phase]
                for t, p, d in bass:
                    if last and t > 9:
                        continue
                    put(
                        "rubber",
                        t,
                        p,
                        d,
                        0.89 if t % 4 == 0 else 0.69,
                        "^pm=.41" if d < 2 else "^pm=.10",
                        0.04,
                    )
            if part == "spokes":
                # The guitar drops the chords for a single-string run. Only air behind it.
                for i, (t, k) in enumerate(zip(SOLO[j], LINES[j], strict=True)):
                    p = pool[int(k)] - (12 if j < 6 else 0)
                    put(
                        "wire",
                        t,
                        p,
                        3.2 if i == len(SOLO[j]) - 1 else 1.45,
                        0.91 if i % 3 == 0 else 0.75,
                        "^h=.6" if i % 3 == 1 else "",
                    )
                if j in (3, 4, 7, 11, 12, 15, 19):
                    reed((5, 10), (pool[1], pool[0]), 0.86)
            else:
                if start or part in ("lane", "home"):
                    idx = j % len(HEAD)
                    ts, ns = HEAD[idx]
                    if j >= size // 2 and not start:
                        if idx in (1, 5):
                            ts, ns = (
                                (0, 3, 6, 9, 12, 14),
                                tuple(pool[k] for k in (4, 2, 1, 3, 5, 4)),
                            )
                        elif idx == 7:
                            ts, ns = (0, 2, 5, 7, 9), (69, 67, 65, 64, 62)
                        elif idx == 3:
                            ts, ns = (0, 6), (71, 67)
                    if part == "home" and j < 8:
                        ts, ns = tuple(t + 1 for t in ts), tuple(p - 12 if j < 4 else p for p in ns)
                    if not start or j not in (2, 3, 5, 6):
                        reed(ts, ns)
                elif part == "kerb":
                    if phase in (0, 1):
                        reed(
                            (1, 5, 10) if not phase else (0, 7, 9, 10),
                            [pool[k] - 12 for k in ((4, 2, 5) if not phase else (6, 4, 3, 1))],
                        )
                elif part == "coast" and phase != 3:
                    reed(
                        (0, 10) if phase == 0 else (3,),
                        (pool[4] - 12, pool[5] - 12) if phase == 0 else (pool[3] - 12,),
                    )
                elif part == "flight":
                    reed(SOLO[j], tuple(pool[int(k)] for k in LINES[j]))
                elif part == "weave" and phase != 2:
                    ts = tuple(range(1 + j % 3, 15, 3))
                    reed(ts, [pool[k] for k in (3, 5, 4, 6, 2)[: len(ts)]])
                elif out and j in (0, 2, 4):
                    reed((0, 3, 5), SWERVE[:3], 0.97 - j * 0.05)
                # First two beats belong to the horn; leave a reply after it.
                if part == "kerb" and phase in (2, 3):
                    for i, t in enumerate((0, 3, 5, 8, 10, 11, 13)):
                        put(
                            "wire",
                            t,
                            pool[(2, 5, 4, 6, 3, 2, 1)[i]],
                            1.4,
                            0.9,
                            "^up=1" if i % 2 else "",
                        )
                elif not (start and j < 2) and not (out and j >= size - 2):
                    hits = [(2, 11), (1, 8, 14), (4, 9), (2, 6, 12)][phase]
                    if quiet:
                        hits = (6,) if phase else (2, 12)
                    if part == "flight":
                        hits = (2, 7, 12) if not SOLO[j] else (6,)
                    if part == "weave":
                        hits = (4, 12)
                    for i, t in enumerate(hits):
                        if (
                            (last and t > 9)
                            or (lean and i == 0)
                            or (phase == 0 and i == 0 and lift)
                        ):
                            continue
                        put(
                            "wire",
                            t,
                            ",".join(map(pitch, shape)),
                            4.6 if quiet else 1.05 + 0.52 * (i % 2),
                            0.62 if i == 0 else 0.51,
                            "^pm=.32" if not quiet else "",
                            0.066,
                        )
            # Scatter the ride weight over a five-stroke cycle without moving the feet.
            if start and j < 2:
                put("foot", 6, "hp", 0.8, 0.66)
                if j:
                    put("skin", 12, "ss", 1, 0.68)
                bar += 1
                continue
            if out and j >= size - 2:
                bar += 1
                continue
            kicks = ((0, 7, 10), (0, 6, 13), (0, 5, 11), (2, 7, 10))[phase]
            if quiet:
                kicks = (0,) if phase < 2 else ()
            for t in kicks:
                put("heel", t, "k", 2, 0.88 if not t else 0.66)
            for t in (4, 12):
                if last and t == 12:
                    continue
                put("foot", t, "hp", 0.7, 0.58, delay=0.02)
                if not quiet and not (lean and (t == 4 or phase == 0)):
                    put(
                        "skin",
                        t,
                        "ss" if lean or j % 4 == 1 else "sl" if t == 12 or lift else "s",
                        1,
                        (0.73 if t == 12 else 0.64) + (0.035, -0.07, 0.01, -0.025)[phase],
                        delay=0.097,
                    )
            if quiet:
                put("skin", 2, "sw", 8, 0.58)
                if not last:
                    put("skin", 13, "s", 0.88, 0.62)
            else:
                for t in ((3, 9), (7, 10, 15), (6, 9, 14), (3, 11))[phase]:
                    if not last and (not lean or t > 8):
                        put("skin", t, "s", 0.68, 0.36 + 0.035 * phase, delay=0.05)
            if last:
                for i, t in enumerate((11, 12, 13, 14)):
                    put("skin", t, ("s", "sl", "t", "ft")[i], 0.78, 0.47 + i * 0.11)
            for i, t in enumerate(
                (0, 4, 7, 10)
                if quiet
                else (0, 2, 4, 7, 8, 10, 12, 15)
                if phase % 2 == 0
                else (0, 3, 4, 6, 8, 11, 12, 14)
            ):
                if (last and t >= 10) or (lean and t in (2, 3, 8, 11, 14)):
                    continue
                accent = (j * 8 + i) % 5 == 0
                stick = "rb" if accent and lift else "h" if part in ("kerb", "green") else "rd"
                put(
                    "tip",
                    t,
                    stick,
                    1.6,
                    0.82 if accent else 0.59 if t % 4 == 0 else 0.43,
                    delay=0.01,
                )
            bar += 1
    assert bar * BAR == END
    tracks = []
    colour = {
        "rubber": ["lp cutoff=1430 q=.57", "peak cutoff=155 q=1.4 gain=-1.6dB"],
        "wire": ["hp cutoff=160", "lp cutoff=2800"],
        "skin": ["highshelf cutoff=3760 gain=-5.6dB"],
    }
    for name, (patch, gain, pan) in CHAIRS.items():
        tracks.append(
            {
                "name": name,
                "patch": patch,
                "gain": f"{gain}dB",
                "pan": pan,
                "score": score(events[name]),
                "fx": colour.get(name, []),
            }
        )
    return {
        "meta": {
            "title": "Inside Lane",
            "artist": "chirpers",
            "album": "Swifts at the Lights",
            "year": 2026,
            "track": 1,
        },
        "about": "Four wheels of sound. A tenor darts out and the bass pulls the other way.",
        "tempo": BPM,
        "event_stable": True,
        "tail": "0s",
        "ceiling": "-1.4dB",
        "tracks": tracks,
        "master": {
            "auto": {
                "land": {
                    "points": [["0b", 0], [f"{END / 4 - 0.54}b", 0], [f"{END / 4 - 0.02}b", 1]]
                }
            },
            "fx": [
                "hp cutoff=33",
                "reverb kind=room decay=.58s mix=.095 early=.76 predelay=7ms",
                "glue threshold=-16dB ratio=1.55 attack=23ms release=105ms mix=.62",
                "gain gain=7.1dB",
                {
                    "type": "gain",
                    "gain": {"value": "0dB", "mod": [{"src": "auto.land", "amount": -100}]},
                },
            ],
        },
    }


if __name__ == "__main__":
    print(json.dumps(compose(), indent=2))
