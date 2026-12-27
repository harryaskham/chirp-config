"""Silver Bath. Fill the middle of the dance floor with the thing circling it."""

import json, sys
from pathlib import Path
from collections import defaultdict


TITLE, N, BPM = "Silver Bath", 6, 126
ABOUT = "A silver spiral closes on an empty point. The moving droplets in the wide field are a tune. In the centre they are a bass."
FORM = [
    ("surface", 8),
    ("current", 8),
    ("centripetal", 12),
    ("sink", 12),
    ("tide", 8),
    ("mirror", 8),
    ("suspended", 8),
    ("undertow", 8),
    ("centrifugal", 12),
    ("lift", 16),
    ("outward", 8),
    ("flare", 12),
]
LAND = ("sink", "lift")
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


# Melody through the side wall: the last interval turns it back into a circle.
RING = (76, 72, 71, 67, 69, 74)


def parts():
    ev = defaultdict(list)
    for name, bars in FORM:
        draw = name in ("centripetal", "centrifugal")
        up = name == "centrifugal"
        high = name in ("lift", "outward")
        deep = name in ("sink", "tide")
        opening = name == "surface"
        bridge = name in ("mirror", "suspended")
        out = name == "flare"
        for j in range(bars):
            b = START[name] + j

            def tap(k, i, n, d, v, offset=0):
                ev[k].append((b * B + round(S * i) + offset, n, d, round(v, 3)))

            q = j % 4
            dry = deep and j < 4 and name == "sink"
            thin = bridge or opening and j < 4 or out and j >= 8
            if not (
                bridge
                and (name == "suspended" or j >= 4)
                or draw
                and j >= bars - (1 if up else 3)
                or out
                and j >= 10
            ):
                for i in (0, 4, 8, 12):
                    if i == 12 and q == 3 and not high:
                        continue
                    if opening and j < 2 and i % 8:
                        continue
                    tap("kick", i, 28, 63, 0.964 if i in (0, 8) else 0.896)
                if j % 4 == 3 and not bridge:
                    tap("kick", 15, 28, 21, 0.518)
            if not (thin or draw and j >= bars - 2):
                for i in (4, 12):
                    tap("clap", i, "cp", 33, 0.713, 2)
                    if j % 2:
                        tap("clap", i + 1.25, "rs", 18, 0.35, 3)
                for i in (2, 6, 10, 14):
                    tap(
                        "hat",
                        i,
                        "oh" if deep or high or q == 3 else "h",
                        34,
                        0.62 if i != 6 else 0.49,
                        1,
                    )
                if not dry:
                    for i in (1, 3, 7, 9, 13, 15) if j % 2 else (3, 5, 9, 11, 15):
                        tap(
                            "rain",
                            i,
                            76 if i % 4 == 1 else 72,
                            15,
                            0.55 if i in (7, 11) else 0.366,
                            3,
                        )
            if opening and j == 0 or name == "suspended" and j == 0:
                tap("spray", 0, 81, 182, 0.704)
            if name == "current" or out and j < 8 or deep and j >= 4 or high:
                for i, n in ((3, 76), (6, 72), (14, 83)):
                    if i == 14 and q != 3:
                        continue
                    tap("valve", i, n, 19, 0.48 if i == 3 else 0.393, 2)
            if opening or name == "suspended" or name == "undertow" or out:
                if j % 2 == 0:
                    tap(
                        "moan",
                        0,
                        45 if not out else 40,
                        B + 230,
                        0.7 if not out else 0.58,
                    )
            # Throw the ring into a much bigger room. Answer the first
            # dry stroke with one continuous halo, not a crash on the one.
            if (deep and q in (0, 2)) or (high and name == "lift" and q in (0, 2)):
                chord = (52, 59, 66) if high else (57, 64, 71)
                if q:
                    chord = (55, 62, 69) if high else (53, 60, 67)
                tap("halo", 3, chord, B + 77, 0.517 if q else 0.62)
            if (high and (j >= 8 or name == "outward")) or (
                name == "suspended" and j >= 3
            ):
                for i, k in ((1, "bh"), (5, "mu"), (7, "o"), (11, "sl"), (13, "bl")):
                    if (i + j) % 4 == 0 and q == 1:
                        continue
                    tap("wet", i, k, 21, 0.574 if i == 11 else 0.409, 3)
                if not bridge:
                    for i in (0, 3, 6, 10, 14) if j % 2 else (0, 5, 8, 13):
                        tap("skim", i, "rd", 34, 0.618 if i in (0, 8) else 0.478, 1)
                elif j >= 6:
                    tap("sub", 14, 28, 32, 0.608)
            # The floor begins in the middle of the first kick. A few fragments
            # hang back at the shallow end, long enough to feel another rhythm.
            root = (33, 33, 31, 26, 29, 29, 28, 31)[j % 8]
            if out:
                root = 28 if j >= 4 else 33
            if bridge:
                if name == "mirror":
                    tap("sub", 0, root, B // 2, 0.63)
            elif not (draw and j >= 7 or out and j >= 10):
                if dry:
                    # Pull the ring down three octaves, same first four notes.
                    seq = [
                        (1.5, 40, 40),
                        (4, 36, 38),
                        (6.5, 35, 55),
                        (10, 31, 57),
                        (13, 33, 41),
                        (15, 38, 21),
                    ]
                elif deep or high:
                    seq = [
                        (1, root, 62),
                        (5, root + 7, 29),
                        (6.5, root, 44),
                        (10, root + 12, 38),
                        (13, root, 41),
                        (15, root + 7, 22),
                    ]
                    if q % 2:
                        seq = [
                            (2, root, 49),
                            (5.5, root + 7, 53),
                            (9, root, 69),
                            (12.5, root + 10, 22),
                            (14, root + 7, 29),
                        ]
                    if high and j < 4:
                        seq = (
                            [(0, 28, 167), (7, 40, 23), (10, 28, 98)]
                            if j % 2 == 0
                            else [(1, 28, 64), (6, 31, 57), (9, 35, 84), (14, 33, 49)]
                        )
                    if name == "outward":
                        seq = seq[::2] + [(15.5, 33, 10)]
                else:
                    seq = (
                        [(0, root, 124), (7, root + 7, 43), (10, root, 69)]
                        if q % 2 == 0
                        else [(2, root, 81), (9, root + 7, 57), (15, root, 20)]
                    )
                for a, (i, n, d) in enumerate(seq):
                    if n > 43:
                        n -= 12
                    v = 0.86 if a == 0 else 0.74 if i % 1 else 0.784
                    tap("sub", i, n, d, v, 1 if i else 0)
                    if (
                        deep
                        or high
                        and name != "outward"
                        or name in ("current", "undertow")
                        and j % 2
                    ) and (not dry or i not in (4, 10)):
                        tap("reed", i, n + 12, d + 9, v, 3 if i else 0)
            # Spin a six-note figure across three over four. Its last trip
            # round the rim pulls all the notes through the same point.
            if (not dry or j >= 2) and not out and not draw:
                for a in range(6):
                    u = (a * 8 / 3 + (2 if high else 0)) % 16
                    n = RING[(a + (q if q % 2 else 0)) % 6]
                    if (
                        opening
                        and a > 1 + j // 2
                        or bridge
                        and a % 2
                        or deep
                        and a in (2, 3, 5)
                    ):
                        continue
                    if high and j < 4:
                        continue
                    if name == "outward" and j % 2 == 0:
                        continue
                    k = "east" if (j + a) % 2 else "west"
                    tap(
                        k,
                        u,
                        n - (12 if name in ("undertow", "tide") else 0),
                        48 if not bridge else 124,
                        0.516 if a % 3 else 0.67,
                    )
            if draw:
                # The arc accelerates smoothly, not in whole-bar steps.
                if not j:
                    runs = 87 if not up else 111
                    span = bars * B - (96 if up else 192)
                    for h in range(runs):
                        x = h / runs
                        t = round(span * (1.62 * x - 0.62 * x * x))
                        n = RING[(-h if up else h) % 6]
                        if up and h >= runs - 27:
                            n -= 12 if h % 3 else 0
                        elif not up and h >= runs - 12:
                            n -= 12
                        ev["east" if h % 2 else "west"].append(
                            (b * B + t, n, 45, 0.43 + 0.244 * x)
                        )
                if j >= 6 and j < bars - 1:
                    for i in range(0, 16, 2 if j < 9 else 1):
                        tap(
                            "clap",
                            i + 0.5,
                            "s",
                            12,
                            0.19 + 0.023 * (j - 6) + (0.19 if i % 4 == 0 else 0),
                        )
                if up and j >= bars - 6 and j < bars - 1:
                    for i in range(0, 16, 4):
                        tap("wet", i, "lo", 45, 0.596 + i * 0.008, 2)
                        tap("skim", i + 2, "rd", 41, 0.43)
                    if q in (0, 2):
                        tap("halo", 0, (52, 59, 66, 74), B + 133, 0.463)
                if j == bars - 4:
                    tap("liftair", 0, (57, 64), 3 * B + Q, 0.74)
                if j == bars - 1:
                    if not up:
                        tap("reed", 10, 64, 50, 0.83)
                    else:
                        tap("mirror", 12, (59, 62, 69, 76), 96, 0.71)
            if (
                bridge
                or draw
                and j < 8
                or name == "current"
                or deep
                and not dry
                and j % 4 == 2
            ):
                chord = [(57, 64, 71), (55, 62, 69), (53, 60, 67), (52, 59, 66)][q]
                tap(
                    "mirror",
                    0 if bridge else 2,
                    chord,
                    B - 12 if bridge else 137,
                    0.56 if bridge else 0.484,
                )
            if (
                name == "lift"
                and j < 12
                or name == "outward"
                and j >= 4
                or name == "tide"
                or out
                and j < 4
            ):
                # The second opening goes UP out of the water in the same time
                # the first went down. Split the same note over three octaves.
                for i, n in ((0, 52), (4, 64), (6, 76), (9, 72), (12, 71), (14, 67)):
                    if j % 2 and i not in (4, 9, 14):
                        continue
                    if (
                        name == "tide"
                        and i > 4
                        or name == "outward"
                        and j >= 4
                        and i in (4, 6)
                    ):
                        continue
                    tap(
                        "spire",
                        i,
                        n + (3 if q == 3 else 0),
                        75 if i == 0 else 46,
                        0.737 if i < 6 else 0.593,
                        1,
                    )
            if out and j >= 8:
                tap("west", 2, 76, 99, 0.528)
                if j == bars - 1:
                    tap("sub", 1, 28, 205, 0.77)
                    tap("reed", 10, 40, 81, 0.612)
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
            seed=19060 + len(tracks),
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

    lane("clap", "909", 1, 0.035, "hp cutoff=216")
    lane("hat", "909", 1, -0.18, "hp cutoff=1840", "lp cutoff=12900")
    lane(
        "valve", "pressure-lock-valve", -5, 0.17, "reverb kind=plate decay=.9s mix=.21"
    )
    lane(
        "rain",
        synth(
            "The edge of the water, short and frothy.",
            [noise(), osc("saw", -17, ratio=3.428)],
            ads(0.3, 66, 0, 9, 3.9),
            ["hp cutoff=3360", "lp cutoff=12600"],
        ),
        -6,
        0.34,
    )
    sub = synth(
        "One note under each ripple. Even harmonics only above the water.",
        [osc(), osc("triangle", -10, ratio=2), osc("sine", -17, ratio=4)],
        ads(2, 221, 0.73, 19),
        ["lp cutoff=353"],
        drive=0.27,
    )
    lane("sub", sub, -4.7, 0, duck(8, 112))
    reed = synth(
        "Recirculate the droplet an octave below the brass lip. A short forceful vowel when it bursts.",
        [
            osc(name="throat", ratio=1.995, audible=False),
            osc(pm=[{"from": "throat", "depth": mod(0.15, ("env.out", 3.43))}]),
            osc("saw", -8, ratio=0.998),
            osc("pulse", -10, width=0.21, ratio=2.008),
        ],
        ads(0.42, 177, 0.39, 24),
        ["hp cutoff=89", tone("lp", mod(234, ("env.out", 2.93), ("vel", 0.54)), 1.41)],
        dict(out=ads(9, 139, 0.12, 39, 2.6)),
        drive=0.28,
    )
    lane("reed", reed, -9.5, 0.015, duck(5, 101))
    move = []
    iris = []
    for name, bars in FORM:
        t = 4 * START[name]
        draw = name in ("centripetal", "centrifugal")
        for j in range(bars):
            f = (j + 1) / bars if draw else 0
            move.extend([(t + 4 * j, 1 - f), (t + 4 * j + 2, -1 + f)])
        iris.extend(
            [(t, 0.28 if draw else 0.06), (t + bars * 4 - 2, 0.96 if draw else 0.21)]
        )
    for k, r, side in [("east", 2.014, -1), ("west", 3.985, 1)]:
        drop = synth(
            "Sidebands run down the inside of the glass.",
            [
                osc(name="air", ratio=r, audible=False),
                osc(
                    name="shell",
                    ratio=1.002,
                    pm=[{"from": "air", "depth": mod(0.09, ("env.t", 1.9))}],
                ),
                osc(
                    "triangle",
                    -8,
                    ratio=2,
                    pm=[{"from": "shell", "depth": mod(0.17, ("env.t", 0.77))}],
                ),
            ],
            ads(1, 258, 0.06, 107, 2.66),
            [tone("lp", mod(1570, ("env.t", 1.46)))],
            dict(t=ads(0.2, 163, 0.04, 39, 2.15)),
            pitch=mod(0, ("env.t", 0.74)),
        )
        lane(
            k,
            drop,
            -12,
            mod(0, ("auto.move", side * 0.73)),
            "hp cutoff=223",
            dict(
                type="filter", kind="lp", cutoff=mod(1190, ("auto.iris", 1.72)), q=1.1
            ),
            "delay time=3/16 feedback=.28 mix=.235 tone=2780 ping_pong=true",
            "reverb kind=plate decay=1.76s mix=.219",
            auto={"move": line(move), "iris": line(iris)},
        )
    splash = synth(
        "A single drop spreads into a thin ring.",
        [noise(-9), osc("sine", -6, ratio=1.61)],
        ads(0.26, 360, 0, 37, 3),
        [tone("bp", mod(1030, ("env.w", 2.84)), 2.34)],
        dict(w=ads(18, 157)),
    )
    lane(
        "spray",
        splash,
        -5,
        -0.23,
        "delay time=1/8 feedback=.42 mix=.37 ping_pong=true",
        "reverb kind=hall decay=2.6s mix=.36",
    )
    call = synth(
        "Air from Hard Vacuum, pressing the same two vowels through a single reed.",
        [osc("saw", -3), osc("pulse", -8, width=0.21, cents=-4), noise(-13, "pink")],
        ads(119, 643, 0.57, 219),
        ["hp cutoff=181", tone("lp", mod(856, ("env.slow", 1.1)), 2.23)],
        dict(slow=ads(823, 1652, 0.07)),
    )
    lane(
        "moan",
        call,
        -12,
        0.09,
        dict(
            type="filter",
            kind="peak",
            cutoff=mod(474, ("auto.say", 0.48)),
            gain="5dB",
            q=3,
        ),
        dict(
            type="filter",
            kind="peak",
            cutoff=mod(1250, ("auto.say", -0.33)),
            gain="4dB",
            q=4,
        ),
        "chorus mix=.36",
        "reverb kind=hall decay=2.5s mix=.25",
        auto=dict(say=line([(4 * j, j % 2) for j in range(length + 1)])),
    )
    lane(
        "mirror",
        "pressure-lock-air",
        -13,
        0,
        "chorus mix=.33",
        "reverb kind=hall decay=2.7s mix=.33",
        duck(5, 189),
    )
    jet = synth(
        "A full turn on the drain.",
        [noise(-6, "pink"), osc("saw", -10, cents=4), osc("saw", -10, cents=-4)],
        ads(5350, 339, 0.7, 33),
        [tone("bp", mod(358, ("env.w", 2.88)), 1.86)],
        dict(w=ads(5580, 115, 0.94)),
    )
    lane("liftair", jet, -7, 0, "chorus mix=.4")
    spire = synth(
        "A pure fifth and a bending third in the wake of the forward stroke.",
        [
            osc("saw", -7, unison=3, spread=0.52, detune=0.14),
            osc("sine", -9, ratio=1.5),
            osc("triangle", -4, ratio=1.003),
        ],
        ads(13, 222, 0.25, 66),
        [tone("lp", mod(995, ("env.b", 1.69)), 1.47)],
        dict(b=ads(47, 128, 0.09)),
        pitch=mod(0, ("env.b", 0.42)),
    )
    lane(
        "spire",
        spire,
        -10,
        0.12,
        "hp cutoff=168",
        "delay time=1/8 feedback=.17 mix=.13 ping_pong=true",
        "reverb kind=plate decay=1.02s mix=.11",
    )
    halo = synth(
        "The spray that hangs after a drop hits. Hold the centre steady between two drifting upper rims.",
        [
            osc("triangle", -4),
            osc("saw", -10, ratio=2, unison=4, detune=0.29, spread=0.98),
            osc("saw", -9, ratio=0.997, unison=3, detune=0.23, spread=0.92),
        ],
        ads(202, 817, 0.59, 388),
        ["hp cutoff=166", tone("lp", mod(760, ("env.bloom", 1.88)))],
        dict(bloom=ads(483, 884, 0.15)),
    )
    lane(
        "halo",
        halo,
        -13,
        0,
        "chorus mix=.43",
        "reverb kind=hall decay=3.1s width=1.36 mix=.27",
        duck(6, 208),
    )
    lane(
        "wet",
        "congas",
        -9,
        -0.25,
        "hp cutoff=157",
        "delay time=3/16 feedback=.29 mix=.18 ping_pong=true tone=2880",
    )
    lane("skim", "909", -3, 0.23, "hp cutoff=1950", "lp cutoff=12000")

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
