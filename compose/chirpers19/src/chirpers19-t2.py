"""Pressure Lock. A pair of air taps turns into a mouthful of bass."""

import json, sys
from pathlib import Path
from collections import defaultdict

TITLE, N, BPM = "Pressure Lock", 2, 126
ABOUT = "Air comes in through the two small valves at the top. A piston forces it back out through the floor."
FORM = [
    ("inlet", 8),
    ("meter", 16),
    ("spiral", 8),
    ("piston", 16),
    ("bypass", 8),
    ("still", 12),
    ("charge", 12),
    ("reverse", 16),
    ("overflow", 8),
    ("mouth", 8),
]
LAND = ("piston", "reverse")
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


def parts():
    events = defaultdict(list)
    for name, bars in FORM:
        for j in range(bars):
            b = START[name] + j

            def hit(k, pos, n, d, v, lag=0):
                tick = b * B + round(pos * S) + lag
                events[k].append((tick, n, d, round(v, 3)))

            def drum(k, pos, n, v, d=22, lag=0):
                hit(k, pos, n, d, v, lag)

            # Every fourth turn, the C at the tail of the phrase opens the next bar.
            build = name in ("spiral", "charge")
            second = name == "charge"
            high = name in ("reverse", "overflow")
            full = high or name in ("piston", "bypass")
            empty = name == "still"
            intro = name == "inlet"
            exit = name == "mouth"
            thin = empty or (exit and j >= 4) or (intro and j < 4)
            last = j == bars - 1
            ceiling = (
                (8 if not second else 6)
                if build and last
                else 12
                if exit and last
                else 16
            )
            # Pull the drum rug out before the valve stops. No crash on either downbeat.
            if not (empty and j < 8 or build and j >= bars - 2 or exit and j >= 6):
                for i in (0, 4, 8, 12):
                    if i == 12 and (j % 8 == 7 or name == "reverse" and j % 4 == 1):
                        continue
                    hit(
                        "kick",
                        i,
                        29,
                        77,
                        (0.87 if thin else 0.974)
                        if i == 0
                        else (0.89 if i == 8 else 0.924),
                    )
                if (j % 4 == 3 or high and j % 4 == 1) and not last:
                    hit("kick", 15, 29, 21, 0.49, 1)
            if not thin and not (build and j >= bars - 2):
                for i in (4, 12):
                    drum("snap", i, "cp", 0.682 if i == 4 else 0.732, 29, 3)
                if j % 4 in (1, 3):
                    drum("snap", 10 if j % 4 == 1 else 14, "rs", 0.45, 17, 2)
            if not empty or j >= 6:
                for i in [2, 6, 10, 14]:
                    if i >= ceiling or exit and j >= 6 or thin and i % 8 == 6:
                        continue
                    open_ = (
                        (full or build or j % 4 == 3)
                        and (i != 10 or high)
                        and not (build and last)
                    )
                    drum(
                        "hats",
                        i,
                        "oh" if open_ else "h",
                        (0.64, 0.56, 0.59, 0.614)[i // 4] * (0.79 if thin else 1),
                        32 if open_ else 15,
                        1,
                    )
                if full or build:
                    for i in [
                        (1, 7, 9, 13),
                        (3, 5, 11, 15),
                        (1, 3, 9, 15),
                        (3, 7, 11, 13),
                    ][j % 4]:
                        if i < ceiling:
                            drum(
                                "dust",
                                i,
                                "h",
                                (0.31 if i % 4 == 3 else 0.204),
                                12,
                                3 + (i + j) % 3,
                            )
                if name in ("bypass", "overflow") and j < bars - 1:
                    for i in (0, 6, 12):
                        drum("dust", i, "rd", 0.38, 36, 2)
            # Long answer to the clipped hat. A skipping breath before the bar line.
            if full and (j >= 8 or bars == 8):
                for i in (2, 10, 14) if j % 2 == 0 else (6, 10):
                    drum(
                        "feather",
                        i,
                        "oh",
                        0.60 if i == 10 else 0.45,
                        47,
                        5 if i == 10 else 4,
                    )
                if j % 4 == 3:
                    drum("feather", 15, "rs", 0.45, 14, 3)
                if not high and j % 2 == 1:
                    for i, n in ((0, 65), (3, 67), (8, 68), (11, 72)):
                        hit("jaw", i, n, 31, 0.53 if i else 0.61, 2)
            # Two valve strokes. At high pressure turn the pair end for end.
            for i in (
                (1, 4, 11, 14) if high else (3, 6, 11, 14) if full or build else (3, 6)
            ):
                if i >= ceiling or (empty and j % 4 < 2) or exit and j >= 6:
                    continue
                hit(
                    "valve",
                    i,
                    (77 if i in (1, 3, 11) else 72)
                    + (12 if build and j >= bars - 3 else 0),
                    17,
                    0.61 if i in (1, 3, 11) else 0.443,
                    4 if i % 2 else 1,
                )
            # Not a continuous bass line. Take the top octave away from the
            # piston at each turn and let the bare floor answer it instead.
            if not build and not empty and not (exit and j >= 6):
                root = (
                    (29, 29, 32, 27, 29, 29, 36, 27)[j % 8]
                    if not high
                    else (29, 29, 27, 32, 25, 25, 27, 36)[j % 8]
                )
                if exit:
                    root = (29, 29, 27, 27, 36, 36)[j]
                pat = [
                    (2, 0, 36),
                    (5, 12, 22),
                    (7, 0, 21),
                    (10, 0, 41),
                    (13, 7, 28),
                    (15, 0, 19),
                ]
                if j % 4 == 1:
                    pat = [
                        (2, 0, 55),
                        (6, 7, 30),
                        (9, 0, 48),
                        (12.5, 12, 26),
                        (15, 7, 18),
                    ]
                if j % 4 == 2:
                    pat = [
                        (1.5, 0, 29),
                        (3, 7, 28),
                        (6, 0, 58),
                        (10, 0, 38),
                        (14, 12, 24),
                    ]
                if j % 4 == 3:
                    pat = [
                        (2, 0, 41),
                        (5, 7, 37),
                        (9, 12, 22),
                        (10, 0, 31),
                        (13, 0, 19),
                        (15, 7, 18),
                    ]
                if thin:
                    pat = (
                        [(0, 0, 138), (15, 7, 20)]
                        if not j % 2
                        else [(6, 0, 58), (15, 0, 19)]
                    )
                if not full and not thin:
                    pat = pat[::2] + ([] if pat[-1] in pat[::2] else pat[-1:])
                for a, (i, k, d) in enumerate(pat):
                    lag = 3 if i % 2 else 1
                    if i == 0:
                        lag = 0
                    if high and j % 2 and a == 1:
                        i -= 0.5
                    n = root + k
                    if n > 43:
                        n -= 12
                    if full and i == 15 and j % 2:
                        n = 28 if j % 4 == 1 else 36
                    v = (0.9 if a == 0 else 0.74 if k else 0.836) * (
                        0.75 if thin else 1
                    )
                    hit("floor", i, n, d, v, lag)
                    if not thin and (a % 2 == 0 or high or j % 4 == 3):
                        hit(
                            "piston",
                            i,
                            n + 12,
                            d + 4,
                            v * (0.94 if full else 0.72),
                            lag,
                        )
                if (full or name == "meter") and j % 2 == 0:
                    for i, n in ((4, 60), (6.5, 56), (11, 55), (14, 53)):
                        if name == "meter" and (i < 11 or j < 8):
                            continue
                        if not high and i == 6.5:
                            continue
                        hit(
                            "mouth",
                            i,
                            n + (7 if j % 8 == 6 else 0),
                            34 if i != 14 else 52,
                            0.64 if i != 4 else 0.756,
                            3,
                        )
            if empty or build:
                # The blown fifth stretches out. Then the valve itself
                # accelerates from 3+3+2 to triplets and into 32nds.
                q = j % 4
                if empty:
                    chord = ((53, 60, 68), (51, 58, 65), (49, 56, 63), (48, 55, 60))[q]
                    hit("air", 0, chord, B - 21, 0.47)
                    for i, n in (
                        [(2, 72), (7, 68), (11, 67), (14, 65)]
                        if j % 2 == 0
                        else [(6, 60), (9, 63), (15, 65)]
                    ):
                        hit("mouth", i, n, 78, 0.67 if i == 2 else 0.58, 2)
                    if j >= 4:
                        hit("floor", 0, [29, 27, 25, 36][q], 172, 0.77)
                else:
                    step = (
                        3
                        if j < bars - 6
                        else 2
                        if j < bars - 4
                        else 4 / 3
                        if j < bars - 2
                        else 1
                        if not last
                        else 0.5
                    )
                    seq = (
                        (53, 60, 56, 55, 60)
                        if not second
                        else (60, 55, 56, 63, 53, 55, 60)
                    )
                    for a in range(round(16 / step) + 1):
                        i = a * step
                        if i >= ceiling - 0.01:
                            break
                        hit(
                            "coil",
                            i,
                            seq[(j + a) % len(seq)] + (12 if j >= bars - 2 else 0),
                            round(step * 21),
                            (0.66 if a % 3 == 0 else 0.444) + 0.14 * j / bars,
                        )
                    if j < bars - 2:
                        hit(
                            "air",
                            0,
                            ((53, 60, 68), (55, 60, 70), (56, 60, 72), (55, 60, 67))[q],
                            B - 14,
                            0.39 + 0.13 * j / bars,
                        )
                    if j < bars - 4:
                        for i in (2, 7, 10):
                            hit(
                                "floor",
                                i,
                                29 if i < 10 else 36,
                                45,
                                0.78 - 0.29 * j / bars,
                            )
                    if j == bars - 4:
                        hit("gas", 0, 65, 3 * B + ceiling * S // 3, 0.85)
                    if last:
                        hit("valvedown", ceiling - 1, 84, 19, 0.84)
            if full and (j % 4 == 1 or high and j % 4 == 3):
                for i, n, d in ((1, 72, 28), (4.5, 68, 32), (8, 67, 48), (13, 60, 49)):
                    hit(
                        "brass",
                        i,
                        n - (5 if j % 4 == 3 else 0),
                        d,
                        0.6 if i == 1 else 0.535,
                        1,
                    )
            if high and j % 4 in (0, 2):
                for i, n in ((0, 48), (3, 55), (8, 56), (12, 60)):
                    hit("jaw", i, n, 46, 0.699 if i else 0.831, 2)
            if exit:
                if j in (0, 2, 4, 6):
                    for i, n in ((0, 68), (5, 63), (11, 60)):
                        hit("brass", i, n, 80, 0.62 if i == 0 else 0.59)
                if last:
                    hit("air", 0, (48, 55, 60), 234, 0.46)
    return events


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
            seed=19020 + len(tracks),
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
    lane("snap", "909", 2, 0.02, "hp cutoff=183")
    lane("hats", "909", -1, 0.19, "hp cutoff=1920", "lp cutoff=13100")
    lane("dust", "909", -4, -0.34, "hp cutoff=3750")
    lane(
        "feather",
        "909",
        -4,
        -0.33,
        "hp cutoff=2930",
        "delay time=3/16 feedback=.17 mix=.11",
    )
    floor = synth(
        "The flat of the piston. Short second harmonic falling into a clean sine.",
        [
            osc(),
            dict(wave="triangle", ratio=2, level=mod("-22dB", ("env.push", 14))),
            osc("sine", -14, ratio=3),
        ],
        ads(2, 142, 0.82, 25),
        ["lp cutoff=414"],
        dict(push=ads(0.2, 86)),
        pitch=mod(0, ("env.push", 0.81)),
        drive=0.28,
    )
    lane("floor", floor, -6, 0, duck(8, 105))
    pop = ads(0.3, 132, 0.085, 23, 2.8)
    piston = synth(
        "The return stroke. Hard sync with a pulse beating against a phase-bent second harmonic.",
        [
            osc(name="axle", db=-7),
            osc("saw", -6, sync="axle", semi=mod(5, ("env.open", 21), ("vel", 5))),
            osc("pulse", -9, width=mod(0.12, ("env.open", 0.32))),
            osc(ratio=2, pm=[{"from": "axle", "depth": mod(0.3, ("env.open", 3.9))}]),
        ],
        ads(0.8, 170, 0.41, 26),
        ["hp cutoff=83", tone("lp", mod(197, ("env.open", 2.64), ("vel", 0.77)), 1.44)],
        dict(open=pop),
        drive=0.27,
    )
    lane("piston", piston, -8, 0, duck(4, 86))
    popper = synth(
        "Two ceramic lips, the upper one is just off the seventh partial.",
        [
            osc(name="lip", ratio=6.814, audible=False),
            osc(pm=[{"from": "lip", "depth": mod(0.09, ("env.tap", 2.8))}]),
            noise(-10, "pink"),
            osc("sine", -10, ratio=2.43),
        ],
        ads(0.2, 58, 0, 13, 3),
        ["hp cutoff=711", "lp cutoff=9100"],
        dict(tap=ads(0.1, 15)),
        pitch=mod(0, ("env.tap", 7.8)),
    )
    lane("valve", popper, -6, -0.19, "reverb kind=room decay=.4s mix=.08")
    lane("valvedown", popper, -4, 0)
    mouth = synth(
        "Double reed: pulse and hollow square under a fast opening resonant lid.",
        [
            osc("pulse", -4, width=mod(0.18, ("env.w", 0.24))),
            osc("square", -8, cents=-5),
            osc("sine", -6),
        ],
        ads(5, 241, 0.23, 57),
        [tone("lp", mod(510, ("env.w", 2.1), ("vel", 0.8)), 1.76)],
        dict(w=ads(32, 172, 0.06)),
        pitch=mod(0, ("env.w", -0.24)),
    )
    lane(
        "mouth",
        mouth,
        -10,
        0.09,
        "hp cutoff=182",
        "delay time=3/16 feedback=.29 mix=.22 tone=2460 ping_pong=true",
    )
    balls = synth(
        "Six overtones on a turning shaft.",
        [
            osc(name="shaft", ratio=3.006, audible=False),
            osc(pm=[{"from": "shaft", "depth": mod(0.33, ("env.w", 2.4))}]),
            osc("saw", -10, ratio=2),
        ],
        ads(1, 110, 0.36, 13),
        ["hp cutoff=168"],
        dict(w=ads(2, 74)),
    )
    lift = []
    for name, count in FORM:
        if name in ("spiral", "charge"):
            a = START[name] * 4
            z = a + count * 4
            lift.extend([(a, 0), (z - 12, 0.64), (z - 3, 1), (z, 0)])
    lane(
        "coil",
        balls,
        -9,
        -0.13,
        dict(type="filter", kind="lp", cutoff=mod(379, ("auto.open", 3.64)), q=0.87),
        auto={"open": line(lift)},
    )
    gas = synth(
        "A narrow jet forced across the valve seat.",
        [noise()],
        ads(5580, 842, 0.33, 49),
        [tone("bp", mod(389, ("env.jet", 4.4)), 2.3)],
        dict(jet=ads(5680, 1510, 0.96)),
    )
    lane("gas", gas, -11, 0.04, "chorus mix=.24")
    air = synth(
        "An unsteady fifth in the pressure chamber.",
        [
            osc("saw", -7, unison=3, detune=0.16, spread=0.61),
            osc("triangle", -3, ratio=0.998),
        ],
        ads(192, 451, 0.45, 163),
        ["hp cutoff=217", tone("lp", mod(734, ("env.w", 1.45)))],
        dict(w=ads(429, 680, 0.17)),
    )
    lane("air", air, -16, -0.04, "reverb kind=hall decay=2.2s mix=.24", duck(4, 168))
    brass = synth(
        "A split tube sweeps up into the note, then loses its bite.",
        [
            osc("saw", -5, cents=6),
            osc("saw", -7, cents=-6),
            osc("pulse", -8, width=0.37),
        ],
        ads(18, 295, 0.29, 85),
        [tone("lp", mod(484, ("env.w", 2.21)), 1.36)],
        dict(w=ads(53, 233, 0.17), lip=ads(0.5, 58)),
        pitch=mod(0, ("env.lip", -2.7)),
    )
    lane(
        "brass",
        brass,
        -10,
        -0.22,
        "delay time=3/16 feedback=.19 mix=.17 tone=3300 ping_pong=true",
        "reverb kind=plate decay=1.28s mix=.16",
    )
    lane(
        "jaw",
        synth(
            "Sliding the other direction into a bitten-off vowel.",
            [osc("square", -6), osc("saw", -7, ratio=1.993), osc("triangle", -5)],
            ads(4, 165, 0.21, 25),
            [tone("bp", mod(1461, ("env.w", -1.85)), 1.44)],
            dict(w=ads(16, 118, 0.16)),
            drive=0.42,
        ),
        -8,
        0.21,
        "hp cutoff=177",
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
