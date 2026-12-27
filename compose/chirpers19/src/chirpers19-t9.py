"""Strain Map · Pressure Glass."""

import itertools
import json
from collections import defaultdict

BPM = 128
PHRASE = 4
FORM = [
    ("sheet", 2),
    ("angle", 2),
    ("strain", 4),
    ("split", 4),
    ("grain", 2),
    ("map", 3),
    ("line", 2),
    ("hinge", 2),
    ("spectrum", 5),
    ("ghost", 2),
    ("clear", 2),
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
    def prism(deviation, colour):
        # Three separately excited facets land a little sharp, steady and flat.
        # The splash of light they make is gone before their pitches agree.
        return voice(
            [
                osc(1.99 + colour, name="dust", audible=False),
                osc(pm=[{"from": "dust", "depth": mod(0.028, "env.hit", 0.43)}]),
                osc(1 + colour * 0.01, -10, "saw"),
                osc(0.501, -13, "triangle"),
            ],
            (8, 481, 0.26, 202),
            "hp cutoff=186",
            {"kind": "lp", "cutoff": mod(1120, "env.hit", 2980), "q": 0.96},
            pitch=mod(0, "env.slide", deviation),
            env={"slide": env(1, 178, 0, 96), "hit": env(6, 101, 0.08, 27)},
        )

    heel = voice(
        [osc(), osc(2, -10), osc(3.005, -16), noise(-22)],
        (0.16, 222, 0.01, 28),
        "hp cutoff=27",
        "lp cutoff=4310",
        pitch=mod(0, "env.tip", 27),
        env={"tip": env(0.18, 29, 0, 17)},
        drive=0.22,
    )
    root = voice(
        [osc(), osc(2, -8), osc(3, -14, "triangle")],
        (5, 499, 0.84, 55),
        "lp cutoff=298",
        drive=0.21,
    )
    bark = voice(
        [osc(1, -2, "saw"), osc(1.007, -5, "saw"), osc(2.003, -9, "triangle")],
        (2, 262, 0.23, 47),
        "hp cutoff=87",
        {"kind": "lp", "cutoff": mod(242, "env.fold", 1419), "q": 2.8},
        pitch=mod(0, "env.fold", -3),
        env={"fold": env(19, 127, 0.05, 46)},
        drive=0.41,
    )
    glint = voice(
        [
            osc(2.713, name="chip", audible=False),
            osc(pm=[{"from": "chip", "depth": mod(0.035, "env.chip", 0.77)}]),
            osc(2.001, -15),
        ],
        (0.62, 237, 0.06, 76),
        "hp cutoff=314",
        "lp cutoff=4910",
        env={"chip": env(0.16, 57, 0, 39)},
    )
    lash = voice(
        [noise(-4, "pink"), noise(-2), osc(1, -7)],
        (0.23, 133, 0, 33),
        "hp cutoff=316",
        "lp cutoff=7190",
    )
    sand = voice(
        [noise(), osc(1.73, -11), osc(2.67, -8)],
        (0.35, 179, 0.03, 32),
        "hp cutoff=5430",
        "lp cutoff=15100",
    )
    split = voice(
        [noise(-2, "pink"), osc(3.61, -5), osc(1, -7)],
        (0.18, 54, 0, 17),
        "hp cutoff=721",
        "lp cutoff=6450",
        pitch=mod(0, "env.snap", -9),
        env={"snap": env(0.3, 27, 0, 14)},
    )
    haze = voice(
        [noise(-1, "pink"), osc(1, -9, "saw"), osc(1.004, -11, "saw")],
        (297, 640, 0.8, 156),
        "hp cutoff=521",
        {"kind": "lp", "cutoff": mod(760, "env.colour", 3690), "q": 1.63},
        env={"colour": env(1544, 367, 0.38, 108)},
    )
    return {
        "heel": (heel, -4.3, 0, ["tape drive=.24 warmth=.58"], None),
        "floor": (root, -5.6, 0, [duck(9, 141)], None),
        "bark": (bark, -10.5, 0.01, [duck(5, 129), "tape drive=.27 warmth=.45"], None),
        "lash": (lash, -9.8, -0.04, [], -16),
        "sand": (sand, -13.4, 0.18, [], None),
        "crack": (
            split,
            -15.8,
            -0.24,
            ["delay time=1/8 feedback=.19 mix=.21 ping_pong=true tone=4130"],
            -16,
        ),
        "glint": (
            glint,
            -15.4,
            0.11,
            ["delay time=3/16 feedback=.34 mix=.28 ping_pong=true tone=2710", duck(3, 127)],
            -12,
        ),
        "blue": (prism(-1.23, 0.13), -15.2, -0.56, [duck(5, 187)], -9),
        "green": (prism(0, 0.27), -16.2, 0.04, [duck(5, 184)], -11),
        "red": (prism(1.35, 0.4), -16.7, 0.55, [duck(5, 179)], -9),
        "haze": (haze, -17.4, -0.03, [duck(5, 187)], -9),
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
            first = name in ("split", "grain")
            second = name in ("spectrum", "ghost")
            drop = first or second
            climb = name in ("strain", "hinge")
            facets = ("blue", "green", "red")
            # The sheets slide over one another. Do not quantise the three edges
            # together until the first drop.
            major = ["A3 D4 F#4", "B3 D4 F#4", "G3 B3 D4", "G3 D4 F#4"]
            minor = ["G3 D4 Bb4", "A3 D4 F4", "G3 C4 Eb4", "A3 C4 D4"]
            line = ["D5", "C5", "Bb4", "A4", "G4", "D5", "F5", "Eb5"]
            if name != "map" or r >= 10:
                for q in range(4):
                    if climb and last and (q >= 2 or name == "hinge"):
                        continue
                    if name == "clear" and r >= 6:
                        continue
                    if name == "strain" and r in (12, 13, 14) and q % 2:
                        continue
                    play("heel", q * 4, "G1", 2.31, 0.957 if not q else 0.9)
            if name not in ("map",) and not (name == "clear" and r >= 5 or climb and last):
                for s in (4, 12):
                    play("lash", s - 0.25, "G3", 0.18, 0.43)
                    play("lash", s, "D4", 1.05, 0.79 if s == 12 else 0.73, 2)
                for q in range(4):
                    play(
                        "sand",
                        q * 4 + 2,
                        "Bb6",
                        1.15 if (q + i) % 3 else 0.43,
                        0.71 if q % 2 else 0.67,
                    )
                    if drop and (q + r) % 3 == 0:
                        play("sand", q * 4 + 3, "E7", 0.36, 0.4, 2)
                if i == 3 and drop:
                    play("lash", 14.5, "F4", 0.43, 0.41, 1)
            if name in ("sheet", "angle"):
                if not odd:
                    for j, n in enumerate(major[r // 2].split()):
                        play(facets[j], j * (1.5 if name == "sheet" else 0.73), n, 16 - j, 0.77)
                play("floor", 0, "D1" if r < 4 else "G1", 6.6, 0.85)
                play("bark", 1, "D2" if r < 4 else "G2", 2.33, 0.81)
                if odd:
                    play("floor", 10, "A1", 3.46, 0.75)
                    play("bark", 14, "A2", 1.44, 0.68)
                for u, s in enumerate((7, 10)):
                    play("crack", s, ("A4", "D5")[u], 0.58, 0.74 - 0.19 * u)
                if name == "angle":
                    play("glint", 1, line[r], 2.45, 0.71)
                    play("glint", 10, line[(r + 1) % 8], 0.86, 0.69)
            if climb:
                long = name == "strain"
                z = r if long else 2 * r + 1
                # Each pitch follows its own arc. The gaps between pitches contract
                # and their octaves fan open. The last edge is a chromatic splinter.
                chord = (major if long else minor)[(r // 2) % 4].split()
                width = (16 - z) * 0.27
                for u, n in enumerate(chord):
                    play(facets[u], u * width, n, min(9, 13 - u * width), 0.63 + 0.018 * z)
                step = [4, 4, 3, 3, 2, 1.5, 1, 0.75][z // 2]
                for u in range(22):
                    s = u * step
                    if s >= (11 if last else 16):
                        break
                    play(
                        "crack",
                        s,
                        ("G4", "D5", "A4")[u % 3],
                        0.42,
                        0.49 + 0.017 * z + 0.12 * (u % 3 == 0),
                    )
                if z < 9:
                    play("floor", 1, "G1", 4, 0.76 - 0.047 * z)
                    play("bark", 8, "D3", 1.23, 0.69)
                if z >= 6:
                    play("haze", 0, "D4" if long else "A4", 11 if last else 15, 0.62 + 0.017 * z)
                if z >= 8:
                    for u, s in enumerate((1, 6, 10)):
                        play(
                            "glint",
                            s,
                            (["B4", "C5", "D5"] if long else ["D5", "Eb5", "F5"])[u],
                            1.38,
                            0.74 + 0.06 * u,
                        )
                if last:
                    play("glint", 13, "F#5" if long else "Ab5", 0.97, 0.85)
                    play("bark", 15, "D2", 0.83, 0.77)
            if drop:
                # Strike the chord on the first landing. The next landing is only
                # the low string at first: the other two notes come back one by one.
                seq = [(0, "G1", 4.67), (6, "D2", 1.71), (9.5, "F2", 1.63), (12, "G1", 2.67)]
                if odd:
                    seq = [
                        (1.5, "G1", 2.1),
                        (5, "Bb1", 2.41),
                        (9, "A1", 2.13),
                        (12.5, "D2", 1.46),
                        (15, "F2", 0.82),
                    ]
                if i == 3:
                    seq = [
                        (0, "Eb2", 3.3),
                        (4.5, "D2", 2.5),
                        (8, "Bb1", 2.15),
                        (11, "A1", 2.61),
                        (14, "G1", 1.46),
                    ]
                if second:
                    seq = (
                        [(0, "G1", 6.1), (7, "Bb1", 1.7), (10, "F2", 1.85), (13, "D2", 2.48)]
                        if not odd
                        else [
                            (0, "Eb2", 2.28),
                            (3, "D2", 2.13),
                            (6, "C2", 1.71),
                            (9, "Bb1", 1.86),
                            (11.5, "A1", 1.56),
                            (14, "G1", 1.6),
                        ]
                    )
                if name in ("grain", "ghost") and odd:
                    seq = seq[:2]
                if last and name in ("ghost", "grain"):
                    seq = seq[:1]
                for j, (s, n, d) in enumerate(seq):
                    play("floor", s, n, d, 0.91 if not j else 0.82)
                    if j == 0 or (j + r) % 2 == 1:
                        play(
                            "bark",
                            s,
                            n[:-1] + str(int(n[-1]) + 1),
                            min(3.8, d),
                            0.91 if not j else 0.83,
                            2,
                        )
                chord = minor[(r // 2) % 4].split()
                if not odd:
                    for j, n in enumerate(chord):
                        s = (0, 4.5, 9)[j] if second and r % 8 == 0 else (0 if i == 0 else 2.5)
                        play(facets[j], s, n, 14 - s if second else 5.63, 0.89 if j < 2 else 0.81)
                else:
                    for j, s in enumerate((2, 7, 10)):
                        play(facets[2 - j], s, chord[2 - j], 2.43, 0.71)
                if r >= 4 or name in ("grain", "ghost"):
                    if i in (1, 3):
                        for u, s in enumerate((1, 6, 9, 14)):
                            play(
                                "glint",
                                s,
                                (
                                    ["D5", "F5", "A5", "G5", "D6", "C6", "Bb5", "G5"]
                                    if second
                                    else line
                                )[(u + 4 * (i == 3)) % 8],
                                2 if u != 2 else 3,
                                0.82 - 0.045 * u,
                            )
                    else:
                        play("crack", 7, "A4", 0.49, 0.73)
                        play("crack", 10, "D5", 0.61, 0.57)
                if r == 0:
                    play("haze", 0, "G4", 5, 0.59)
            if name in ("map", "line"):
                chord = (major if name == "map" and r < 4 else minor)[r // 2 % 4].split()
                if not odd:
                    for j, n in enumerate(chord):
                        play(facets[j], j * 0.74, n, 22, 0.85)
                if name == "map" and r >= 4:
                    play("floor", 2, "G1" if not odd else "D2", 7.8, 0.56)
                    play("sand", 6, "G6", 0.69, 0.53)
                    play("sand", 14, "D7", 0.53, 0.42)
                for u, s in enumerate((0, 6, 10)):
                    if odd and u == 2:
                        continue
                    play("glint", s, line[(r + u) % 8], 2.51, 0.82 - 0.05 * u)
                if name == "line":
                    for u, s in enumerate((2, 5, 10)):
                        play("bark", s, ("G2", "D3", "F3")[u], 1.61, 0.73)
                    play("floor", 1, "G1", 3.26, 0.78)
            if name == "clear":
                if r < 6:
                    play("bark", 1, "G2", 2.48, 0.74)
                play("floor", 0, "G1", 8.1, 0.73)
                if not odd or last:
                    for j, n in enumerate(("G3", "D4", "A4") if r >= 4 else ("G3", "D4", "Bb4")):
                        play(facets[j], 0, n, 8, 0.76)
                if last:
                    play("glint", 15, "D4", 0.44, 0.71)
                elif odd:
                    play("crack", 7, "G4", 0.45, 0.75)
                    play("crack", 10, "D5", 0.49, 0.52)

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
            "title": "Strain Map",
            "artist": "chirpers",
            "album": "Pressure Glass",
            "year": 2026,
            "track": 9,
        },
        "about": "A chord pulled apart into three colours. First they hit the bass together, then only the low string is left.",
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
