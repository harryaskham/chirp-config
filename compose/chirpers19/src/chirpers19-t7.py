"""Hot End · Pressure Glass."""

import itertools
import json
from collections import defaultdict

BPM = 130
PHRASE = 4
FORM = [
    ("pilot", 2),
    ("draft", 2),
    ("white", 3),
    ("jet", 5),
    ("arc", 2),
    ("shelter", 2),
    ("cross", 3),
    ("melt", 5),
    ("air", 2),
    ("tool", 2),
]

BEAT = 96
BAR = 4 * BEAT
STEP = BEAT // 4
N = sum(count for _, count in FORM) * PHRASE
END = N * BAR


def env(a, d, s, r):
    return {"a": f"{a}ms", "d": f"{d}ms", "s": s, "r": f"{r}ms"}


def mod(value, src, amount):
    return {"value": value, "mod": [{"src": src, "amount": amount}]}


def osc(ratio=1, level=0, wave="sine", **kw):
    return dict(wave=wave, ratio=ratio, level=f"{level}dB", **kw)


def noise(level=0, color="white"):
    return {"type": "noise", "color": color, "level": f"{level}dB"}


def voice(layers, amp, *filters, **kw):
    return {
        "synth": dict(layers=layers, amp=env(*amp), filters=list(filters), **kw),
        "play": {"gate": 1, "humanize": {"time": "0ms", "vel": 0}, "vel_sens": 1},
    }


def duck(depth, release):
    return {
        "type": "duck",
        "by": "heel",
        "depth": f"-{depth}dB",
        "attack": "1ms",
        "release": f"{release}ms",
    }


def make_voices():
    # Press two notes almost together until they rub, then tear the
    # brighter one upwards as the fundamental stays still.
    bow = voice(
        [osc(1.99, -6, "saw"), osc(2.011, -7, "saw"), osc(1, -3, "triangle")],
        (9, 291, 0.57, 93),
        "hp cutoff=177",
        {"kind": "lp", "cutoff": mod(492, "env.open", 2458), "q": 2.35},
        env={"open": env(138, 204, 0.21, 114)},
        drive=0.33,
    )
    fleck = voice(
        [
            osc(6.945, name="whip", audible=False),
            osc(pm=[{"from": "whip", "depth": mod(0.025, "env.tip", 0.58)}]),
            noise(-19),
        ],
        (1, 106, 0.09, 41),
        "hp cutoff=408",
        "lp cutoff=6400",
        env={"tip": env(0.13, 43, 0.01, 27)},
        pitch=mod(0, "env.tip", 4),
    )
    # A phase doubling partial catches late, like air through a flame.
    # Make the bend go upwards so the vowel answers the one in room five.
    flare = voice(
        [
            osc(0.5, name="air", audible=False),
            osc(
                2,
                name="gas",
                audible=False,
                pm=[{"from": "air", "depth": mod(0.16, "env.blaze", 1.3)}],
            ),
            osc(pm=[{"from": "gas", "depth": mod(0.06, "env.blaze", 1.51)}]),
            osc(1.002, -8, "saw"),
        ],
        (3, 347, 0.33, 41),
        "hp cutoff=85",
        "lp cutoff=1860",
        pitch=mod(0, "env.blaze", 3),
        env={"blaze": env(57, 168, 0.12, 62)},
        drive=0.36,
    )
    stem = voice(
        [osc(), osc(2, -8, "triangle"), osc(3, -12)],
        (3, 469, 0.72, 44),
        "lp cutoff=253",
        drive=0.18,
    )
    punch = voice(
        [osc(), osc(2, -8), osc(3, -15), noise(-21)],
        (0.3, 202, 0.01, 26),
        "hp cutoff=25",
        "lp cutoff=4870",
        env={"push": env(0.1, 25, 0, 19)},
        pitch=mod(0, "env.push", 28),
        drive=0.28,
    )
    lash = voice(
        [noise(-4), osc(1, -7), noise(-2, "pink")],
        (0.19, 131, 0, 26),
        "hp cutoff=325",
        "lp cutoff=6040",
    )
    mica = voice(
        [noise(), osc(1.711, -9), osc(3.17, -9)],
        (0.23, 151, 0.03, 27),
        "hp cutoff=4890",
        "lp cutoff=13700",
    )
    rake = voice(
        [noise(-1, "pink"), osc(0.997, -12, "saw"), osc(1.007, -13, "saw")],
        (367, 424, 0.72, 180),
        "hp cutoff=506",
        {"kind": "lp", "cutoff": mod(681, "env.rip", 5200), "q": 1.03},
        env={"rip": env(1310, 521, 0.12, 167)},
        pitch=mod(0, "env.rip", 7),
    )
    bridge = voice(
        [osc(1, -4, "triangle"), osc(0.996, -6, "triangle"), osc(0.5, -12), osc(2, -18)],
        (157, 850, 0.63, 410),
        "hp cutoff=204",
        "lp cutoff=2980",
    )
    return {
        "heel": (punch, -4.4, 0, ["tape drive=.18 warmth=.5"], None),
        "stem": (stem, -5.5, 0, [duck(10, 154)], None),
        "flare": (flare, -11.9, -0.01, [duck(6.4, 124), "tape drive=.24 warmth=.47"], None),
        "weld": (
            bow,
            -14.8,
            0.39,
            [duck(4, 165), "delay time=1/8 feedback=.13 mix=.19 ping_pong=true tone=3200"],
            -17,
        ),
        "spark": (
            fleck,
            -16.1,
            -0.32,
            ["delay time=3/16 feedback=.23 mix=.24 ping_pong=true tone=3210"],
            -16,
        ),
        "lash": (lash, -9.8, -0.02, [], -17),
        "mica": (mica, -14.3, 0.32, [], None),
        "rake": (rake, -17.7, -0.1, [duck(6, 177)], -11),
        "bridge": (
            bridge,
            -16.3,
            0.05,
            [duck(6, 181), "delay time=1/4 feedback=.22 mix=.31 ping_pong=true tone=1870"],
            -8,
        ),
    }


def layout():
    b = 0
    for name, count in FORM:
        yield name, b, count * PHRASE
        b += count * PHRASE
    assert b == N


def compose():
    events = defaultdict(list)
    # Units here are sixteenths, with explicit offsets at 96 ppq. Shorten a
    # gate rather than move the following attack. No swing on the kick or sub.
    for name, base, length in layout():
        for r in range(length):
            b = base + r

            def play(lane, s, n, d, v, late=0, b=b):
                t = b * BAR + round(s * STEP) + late
                assert 0 <= t < END and 0 < v <= 1, (lane, t, v)
                events[lane].append((t, n, round(d * STEP), round(v, 4)))

            i = r % PHRASE
            odd = i % 2
            last = r == length - 1
            push = name in ("white", "cross")
            jet = name in ("jet", "arc")
            melt = name in ("melt", "air")
            drop = jet or melt
            chorus = ("E4", "C5", "B4", "G4", "A4", "D5")
            # The fire spits every five sixteenths. Its line is six notes long,
            # so the beat and the melody move separately over the four-bar turn.
            if name not in ("shelter", "tool"):
                for s in range(16):
                    t = r * 16 + s
                    if t % 5:
                        continue
                    if name == "pilot" and r < 2 or push and last and s >= 8:
                        continue
                    if drop and (r < PHRASE or name == "air" and odd):
                        continue
                    p = t // 5
                    play(
                        "spark",
                        s,
                        chorus[p % 6],
                        0.64 if p % 3 else 1.45,
                        0.74 if p % 3 == 0 else 0.56,
                        1,
                    )
            if name != "shelter" or r >= 6:
                for q in range(4):
                    if name == "white" and last and q in (1, 3):
                        continue
                    if name == "cross" and last and q >= 1:
                        continue
                    if name == "tool" and last and q >= 2:
                        continue
                    play("heel", q * 4, "G1", 2.27, 0.953 if q == 0 else 0.91)
            if name != "shelter" and not (push and last or name == "tool" and r >= 6):
                for u in (4, 12):
                    play("lash", u - 0.33, "B3", 0.18, 0.53)
                    play("lash", u, "D4", 1.16, 0.74, 1)
                if drop and i == 3:
                    play("lash", 15, "G4", 0.39, 0.41, 1)
                for q in range(4):
                    if melt and r % 8 == 7 and q >= 2:
                        continue
                    play("mica", 4 * q + 2, "A6", 0.98 if q % 2 else 0.73, 0.74 if q % 2 else 0.66)
                    if drop and (q + r) % 3 == 0:
                        play("mica", 4 * q + 3, "B6", 0.36, 0.42, 2)
            if name in ("pilot", "draft"):
                # Take the last flare of Silver Bath. Keep a C in the E minor chord
                # until the fifth finally turns the line over.
                if not odd:
                    play("bridge", 0, "E3,C4,E4" if r < 4 else "E3,B3,D4", 23, 0.71)
                play("stem", 0, "E1", 4.23, 0.81)
                if odd:
                    play("stem", 10, "B1", 3, 0.76)
                play("flare", 0, "E2", 2.76, 0.83)
                if r >= 2 or name == "draft":
                    play("flare", 6, "B2", 1.35, 0.69)
                    play("flare", 14, "D3", 0.78, 0.64)
                if name == "draft":
                    for t in (0, 3, 6):
                        play("weld", 8 + t, ("B3", "D4", "E4")[t // 3], 1.25, 0.65)
                elif r == 0:
                    play("spark", 0, "E5", 0.49, 0.74)
                    play("spark", 3, "B4", 0.39, 0.59)
            if push:
                # The weld rubs against the five. On the way back, shift the weld
                # a semitone at a time until the dissonance resolves to a bare B.
                up = name == "white"
                step = (
                    [8, 8, 6, 6, 4, 4, 3, 3, 2, 1.5, 1, 0.75]
                    if up
                    else [6, 6, 5, 5, 4, 4, 3, 3, 3, 3, 3, 3]
                )[r]
                for u in range(24):
                    s = u * step
                    if s >= (10 if last else 16):
                        break
                    n = (
                        ("E3", "G3", "B3", "D4")[(r // 3 + u) % 4]
                        if up
                        else [
                            "E3",
                            "F3",
                            "F#3",
                            "G3",
                            "G3",
                            "Ab3",
                            "A3",
                            "Bb3",
                            "B3",
                            "C4",
                            "C4",
                            "B3",
                        ][r]
                    )
                    play(
                        "weld", s, n, min(2.93, 0.74 * step), 0.65 + r * 0.017 + 0.09 * (u % 2 == 0)
                    )
                if r < 7:
                    for u, s in enumerate((2, 5, 8, 14)):
                        play("flare", s, ("E2", "G2", "B2", "D3")[u], 1.44, 0.77 - 0.037 * r)
                if r >= 4:
                    play("rake", 0, "E4" if up else "B3", 9 if last else 15, 0.56 + 0.03 * r)
                if not up and r >= 8:
                    play("bridge", 0, "D4,F#4" if r < 10 else "D4,F4", 11, 0.84)
                if last:
                    play("stem", 13, "B1", 2.72, 0.87)
                    play("flare", 13, "B2", 2.67, 0.78)
            if drop:
                # The first drop pulls the three accents tight onto a 3+3+2 hinge.
                # The second makes a staircase over the same floor, five in the bass.
                seq = [
                    (0, "E1", 2.4),
                    (3, "G1", 2),
                    (6, "B1", 1.53),
                    (8, "E1", 2.29),
                    (11, "G1", 1.88),
                    (14, "D2", 1.35),
                ]
                if odd:
                    seq = [
                        (1, "E1", 3.26),
                        (6, "E1", 1.68),
                        (9.5, "G1", 2),
                        (12.5, "B1", 1.27),
                        (15, "D2", 0.82),
                    ]
                if i == 3:
                    seq = [
                        (0, "C2", 3.5),
                        (5, "B1", 2.8),
                        (8, "A1", 2.45),
                        (11, "G1", 1.78),
                        (14, "E1", 1.33),
                    ]
                if melt:
                    seq = [
                        (s, ("E1", "G1", "A1", "B1", "D2", "B1")[(r * 16 + s) // 5 % 6], 3.15)
                        for s in range(16)
                        if (r * 16 + s) % 5 == 0
                    ]
                if name == "arc" and not odd:
                    seq = seq[::2]
                if name == "air" and i == 2:
                    seq = [(2, "B1", 5), (10, "D2", 3.81)]
                if last and name in ("arc", "air"):
                    seq = seq[:2]
                if name == "jet" and r in (7, 15):
                    seq = (
                        [
                            (0, "C2", 3.51),
                            (5, "B1", 1.87),
                            (8, "G1", 2.1),
                            (10.5, "F#1", 1.13),
                            (12, "E1", 2.94),
                        ]
                        if r == 7
                        else [(0, "E1", 4), (6, "D2", 1.58), (9, "C2", 2), (12, "B1", 1.7)]
                    )
                for j, (s, n, d) in enumerate(seq):
                    play("stem", s, n, d, 0.92 if j == 0 else 0.84)
                    if name == "melt" and (i == 0 and s >= 8 or i == 2 and s < 8):
                        continue
                    if (j + i) % 2 == 0 or melt or i == 3:
                        play(
                            "flare",
                            s,
                            n[:-1] + str(int(n[-1]) + 1),
                            d * 0.87,
                            0.91 if j == 0 else 0.81,
                        )
                if r >= 4 or melt:
                    for u, s in enumerate((0, 3, 6, 8, 11, 14)):
                        if name == "melt" and (r % 4 == 0 and u < 3 or r % 4 == 2 and u >= 3):
                            continue
                        if name == "jet" and (u + r) % 2:
                            continue
                        if name == "air" and i == 2:
                            continue
                        play(
                            "weld",
                            s + 1,
                            ("B3", "D4", "E4")[u % 3] if not odd else ("D4", "B3", "G3")[u % 3],
                            0.85 if jet else 1.18,
                            0.77 if u in (2, 5) else 0.58,
                        )
                if r in (0, 8, 16) and name in ("jet", "melt"):
                    play("rake", 0, "E4", 6, 0.72)
                if name in ("arc", "air") and not odd:
                    play("bridge", 0, "G3,B3,E4" if r < 4 else "A3,B3,D4", 21, 0.73)
            if name == "shelter":
                if not odd:
                    play(
                        "bridge",
                        0,
                        ["C4,E4,G4", "D4,F#4,A4", "B3,E4,G4", "A3,C4,E4"][r // 2],
                        26,
                        0.81,
                    )
                for u, s in enumerate((0, 5, 10)):
                    play("spark", s, chorus[3 * odd + u], 1.27, 0.83 - 0.077 * u)
                if odd:
                    play("stem", 1, "E1", 7, 0.67)
                play("mica", 6, "B6", 0.42, 0.42)
                play("mica", 14, "A6", 0.72, 0.45)
            if name == "tool":
                play("stem", 1, "B1", 4.23, 0.79)
                if r < 6:
                    play("stem", 9, "F#2", 2.29, 0.68)
                for s, p in ((8, "B2"), (11, "F#3"), (14, "D3")):
                    play("flare", s, p, 1.49, 0.78)
                if not odd:
                    play("spark", 0, "B4", 1.1, 0.75)
                    play("spark", 3, "F#4", 0.51, 0.66)

    def score(row):
        out = []
        t = 0

        def token(note, dur, vel=""):
            out.append(f"{note}/{dur / BEAT:.9f}b{vel}")

        row = sorted(row) + [(END, "R", 0, 0)]
        for (a, n, d, v), following in itertools.pairwise(row):
            if a > t:
                token("R", a - t)
            assert a >= t and following[0] > a, (a, n, following)
            d = min(d, following[0] - a)
            token(n, d, f"@{v:.4f}")
            t = a + d
        if t < END:
            token("R", END - t)
        return " ".join(out)

    tracks = []
    for lane, (patch, gain, pan, fx, room) in make_voices().items():
        tr = {
            "name": lane,
            "patch": patch,
            "gain": f"{gain}dB",
            "pan": pan,
            "fx": fx,
            "score": score(events.pop(lane)),
        }
        if room is not None:
            tr["sends"] = {"kiln": f"{room}dB"}
        tracks.append(tr)
    assert not events
    end = N * 4
    master = {
        "auto": {"cut": {"points": [["0b", 0], [f"{end - 0.16}b", 0], [f"{end - 0.01}b", 1]]}},
        "fx": [
            "hp cutoff=26",
            "glue threshold=-14dB ratio=1.7 attack=18ms release=113ms mix=.65",
            "gain gain=7.1dB",
            {"type": "gain", "gain": mod("0dB", "auto.cut", -108)},
        ],
    }
    return {
        "meta": {
            "title": "Hot End",
            "artist": "chirpers",
            "album": "Pressure Glass",
            "year": 2026,
            "track": 7,
        },
        "about": "A five-toothed wheel spits sparks at a straight four. The bass belongs to the wheel on the second pass.",
        "tempo": BPM,
        "event_stable": True,
        "tail": "0s",
        "ceiling": "-1.4dB",
        "tracks": tracks,
        "buses": {
            "kiln": {
                "fx": [
                    "hp cutoff=336",
                    "reverb kind=hall decay=2.4s mix=1 predelay=26ms",
                    "lp cutoff=6250",
                ]
            }
        },
        "master": master,
    }


if __name__ == "__main__":
    print(json.dumps(compose(), indent=2))
