"""Blowpipe. The bell's broken edge becomes the reed of the bass."""

import itertools
import json
from collections import defaultdict

BPM = 126
# in groups of eight bars
FORM = [
    ("breath", 1),
    ("lip", 1),
    ("inflate", 1),
    ("burst", 2),
    ("roll", 1),
    ("float", 1),
    ("chamber", 1),
    ("twist", 1),
    ("dive", 2),
    ("tandem", 1),
    ("cool", 1),
    ("thread", 1),
]
PHRASE = 8
BEAT = 96
BAR = BEAT * 4
STEP = BEAT // 4
N = sum(count for _, count in FORM) * PHRASE
END = N * BAR
# Two ways of answering the second build: leave a whole downbeat to the drum,
# or grab it by the throat before the bar line.
CATCH = False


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
    # A single tight 49 Hz heart. The air spit is inside the same amplitude contour.
    heart = voice(
        [osc(), osc(2.01, -10), noise(-23)],
        (0.2, 202, 0, 20),
        "hp cutoff=28",
        "lp cutoff=5200",
        pitch=mod(0, "env.fall", 26),
        env={"fall": env(0.1, 25, 0, 10)},
        drive=0.23,
    )
    snap = voice(
        [noise(-1), osc(1, -12), osc(1.68, -16)],
        (0.25, 124, 0, 26),
        "hp cutoff=330",
        "peak cutoff=1340 q=1.1 gain=4dB",
        "lp cutoff=8100",
    )
    # Two incommensurate resonances get through the air hole. Closed and open
    # valve share the same alloy. One ping should still read through the hat.
    alloy = [osc(1.428, -8), osc(2.72, -10), noise(-3)]
    hat = voice(alloy, (0.25, 76, 0, 22), "hp cutoff=5620", "lp cutoff=13700")
    spray = voice([noise(), osc(3.2, -12)], (2, 236, 0.08, 65), "hp cutoff=4600", "lp cutoff=12200")
    valve = voice(
        [osc(1, -3), osc(2.731, -8), noise(-6, "pink")],
        (0.6, 69, 0, 12),
        "hp cutoff=495",
        "lp cutoff=7350",
        pitch=mod(0, "env.tap", 10),
        env={"tap": env(0.2, 13, 0, 5)},
    )
    # The mandrel gives the glass its pitch. The sub has no pitch envelope:
    # its shadow can dive an octave and arrive in tune with the floor.
    core = voice(
        [osc(), osc(2, -10), osc(3, -17)],
        (5, 348, 0.77, 49),
        "hp cutoff=26",
        "lp cutoff=225",
        drive=0.14,
    )
    mouth = voice(
        [
            osc(2, name="lip", audible=False),
            osc(pm=[dict(**{"from": "lip"}, depth=mod(0.13, "env.swell", 1.32))]),
            osc(1.004, -10, "triangle"),
        ],
        (2, 228, 0.37, 46),
        "hp cutoff=88",
        "lp cutoff=2080",
        pitch=mod(0, "env.bite", 3.2),
        env={"swell": env(13, 139, 0.09, 35), "bite": env(0.1, 61, 0, 20)},
        drive=0.29,
    )
    throat = voice(
        [
            osc(1.005, name="tube", audible=False),
            osc(2, pm=[{"from": "tube", "depth": mod(0.18, "env.hole", 1.83)}]),
            osc(1, -12, "saw"),
        ],
        (2, 279, 0.48, 55),
        "hp cutoff=96",
        "peak cutoff=510 q=2 gain=4dB",
        "lp cutoff=2250",
        pitch=mod(0, "env.shove", 12),
        env={"hole": env(41, 162, 0.1, 47), "shove": env(0.2, 83, 0, 24)},
        drive=0.26,
    )
    ring = voice(
        [
            osc(2.713, name="rim", audible=False),
            osc(pm=[{"from": "rim", "depth": mod(0.015, "env.rub", 0.65)}]),
            osc(2.001, -17),
            osc(3.99, -22),
        ],
        (1.3, 563, 0.19, 292),
        "hp cutoff=290",
        "lp cutoff=5900",
        env={"rub": env(0.1, 90, 0, 58)},
    )
    pipe = voice(
        [osc(), osc(2.008, -15), osc(3, -13), noise(-14, "pink")],
        (26, 358, 0.45, 138),
        "hp cutoff=217",
        "lp cutoff=2170",
        pitch=mod(0, "env.lift", -0.53),
        env={"lift": env(0.15, 84, 0, 34)},
    )
    haze = voice(
        [osc(1, -3, "triangle"), osc(0.996, -5, "saw"), osc(2.009, -11)],
        (120, 460, 0.49, 396),
        "hp cutoff=194",
        "lp cutoff=1750",
    )
    steam = voice(
        [noise(0, "pink"), osc(1, -12), osc(2.017, -16)],
        (58, 180, 0.52, 113),
        "hp cutoff=782",
        "lp cutoff=7900",
        pitch=mod(0, "env.press", 12),
        env={"press": env(1630, 129, 0.9, 120)},
    )
    return {
        "heel": (heart, -3.6, 0, ["tape drive=.15 warmth=.5"], None),
        "floor": (core, -5.6, 0, [duck(9.5, 128)], None),
        "mouth": (mouth, -10.6, 0, [duck(5, 112), "tape drive=.24 warmth=.46"], None),
        "throat": (throat, -11.3, 0, [duck(6, 131)], None),
        "palm": (snap, -10.1, 0.035, [], -17),
        "wire": (hat, -14, 0.21, [], None),
        "spray": (spray, -14.1, -0.18, [], -20),
        "valve": (
            valve,
            -13.5,
            -0.21,
            ["delay time=3/16 feedback=.19 mix=.15 ping_pong=true tone=4450"],
            -15,
        ),
        "bell": (
            ring,
            -15.8,
            0.16,
            ["delay time=3/16 feedback=.36 mix=.29 ping_pong=true tone=4000"],
            -9,
        ),
        "pipe": (
            pipe,
            -14.3,
            -0.12,
            [duck(3, 172), "delay time=1/4 feedback=.24 mix=.21 ping_pong=true tone=2100"],
            -11,
        ),
        "veil": (haze, -18.3, 0.02, [duck(6, 204)], -7),
        "steam": (steam, -18.6, 0.07, [duck(5, 125)], -10),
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
            last = r == length - 1
            odd = r % 2
            flight = name in ("burst", "roll", "dive", "tandem")
            build = name in ("inflate", "twist")
            late_drop = name in ("dive", "tandem")
            # The first eight count C, but don't give away the bass answer.
            kick = name != "float" and not (
                name == "thread" and i >= 6 or name == "chamber" and i < 4
            )
            if kick:
                for q in range(4):
                    if (name == "inflate" and (i == 6 and q % 2 or last and q > 0)) or (
                        name == "breath" and i < 2 and q % 2
                    ):
                        continue
                    if last and name in ("roll", "cool") and q >= 2:
                        continue
                    play("heel", 4 * q, "G1", 2.22, 0.955 if q == 0 else 0.89 + 0.034 * (q == 2))
            if name not in ("float", "thread") and (name != "breath" or i >= 3):
                for s in [4, 12]:
                    if last and build and s >= 12:
                        continue
                    play("palm", s - 0.23, "C4", 0.12, 0.47, 1)
                    play("palm", s, "D4", 1.16, 0.83 if s == 12 else 0.735, 2)
                if i in (2, 5, 7) and not build:
                    play("palm", 14.5, "F4", 0.51, 0.33, 2)
            if name != "float" and not (last and build or name == "thread" and i >= 5):
                for q in range(4):
                    s = q * 4 + 2
                    if name == "chamber" and i < 4 and q % 2 == 0:
                        continue
                    open_hat = (flight and (i + q) % 3 != 0) or (name == "cool" and q % 2)
                    play(
                        "spray" if open_hat else "wire",
                        s,
                        "C7",
                        1.28 if open_hat else 0.6,
                        (0.77 if q % 2 else 0.66) * (0.66 if name in ("breath", "chamber") else 1),
                        1,
                    )
                    if flight and (q + 2 * i) % 5 in (1, 2, 3):
                        play("wire", s + 1, "Ab6", 0.45, 0.42 + 0.08 * odd, 3)
                    if q == 1 and i % 4 in (1, 2):
                        play("wire", s - 1, "Eb7", 0.27, 0.4, 3)
            # Two valve ticks, then the low last sixteenth. In the break,
            # stretch the spacing and let the bell take over the second tick.
            if not build and (not last or name != "thread"):
                pair = 9 if i not in (3, 7) else 5
                if name == "breath" and i == 0:
                    pair = 0
                if i % 4 != 2 or name in ("breath", "float"):
                    play("valve", pair, "C5", 0.51, 0.75 if not flight else 0.61)
                    play(
                        "valve",
                        pair + (3 if name == "float" else 1.5),
                        "F5",
                        0.38,
                        0.52 + 0.06 * odd,
                        2,
                    )
                if i % 4 == 3 and name != "float":
                    play("valve", 13, "Ab5", 0.45, 0.69, 3)
            if name == "thread" and last:
                play("valve", 15, "C5", 0.31, 0.85)
            # A repeated bell cell C Ab G F. Contraction changes the question
            # from four notes into a tremor. No randomised riser.
            if build:
                steps = (4, 4, 3, 3, 2, 2, 1, 1)[i]
                cell = ("C5", "Ab4", "G4", "F4") if name == "inflate" else ("C5", "Eb5", "E5", "G5")
                for u, s in enumerate(range(0, 16, steps)):
                    if last and s >= 12:
                        break
                    play(
                        "bell",
                        s,
                        cell[(u + i) % 4],
                        steps * 0.61,
                        0.49 + 0.04 * i + 0.12 * (u % 3 == 0),
                    )
                if last:
                    for u, n in enumerate(["G5", "E5", "C5", "Ab4", "G4", "E4"]):
                        play("bell", 12 + u * 0.375, n, 0.26, 0.91 - 0.067 * u)
                if i >= 2:
                    for u, s in enumerate(range(1, 16, 2 if i < 6 else 1)):
                        if last and s > 10:
                            break
                        play(
                            "valve",
                            s,
                            "C5" if u % 3 else "G5",
                            0.31,
                            0.24 + 0.04 * i + 0.12 * (u % 3 == 0),
                            1,
                        )
                play(
                    "steam",
                    0,
                    ["C4", "Eb4", "F4", "G4", "Ab4", "C5", "D5", "E5"][i],
                    15 if not last else 11,
                    0.25 + 0.092 * i,
                )
                if i >= 5:
                    play("veil", 0, "G3,C4,E4" if i < 7 else "C4,E4,F4", 15 if i < 7 else 8, 0.59)
                if i < 4:
                    for s in [2, 6, 10, 14]:
                        play("mouth", s, "C2", 1.26, 0.61 + 0.04 * i)
                if last and name == "twist" and CATCH:
                    play("throat", 15, "F2", 2.4, 0.96)
                    play("floor", 15, "F1", 2.4, 0.86)
                continue
            if flight:
                # F on the upstroke, a clipped fifth, the Ab to G rub. Two
                # bass mouths trade notes over a single independent sine.
                pat = [
                    (1.5, "F", 2.16),
                    (5, "C", 0.8),
                    (6.5, "F", 1.25),
                    (9.5, "Ab", 1.3),
                    (11, "G", 0.76),
                    (14, "F", 1.6),
                ]
                if odd:
                    pat = [
                        (2, "F", 1.61),
                        (5.5, "F", 0.79),
                        (7, "Eb", 1.71),
                        (10, "C", 1.32),
                        (13, "G", 1.29),
                        (15, "F", 0.79),
                    ]
                if i == 3:
                    pat = [
                        (1.5, "Db", 2.11),
                        (5, "Ab", 1.36),
                        (7.5, "C", 0.93),
                        (10, "G", 1.51),
                        (13.5, "C", 2.01),
                    ]
                if i == 7:
                    pat = [
                        (2, "Ab", 1.61),
                        (5, "G", 0.87),
                        (6.5, "F", 1.19),
                        (9, "C", 1.73),
                        (12.5, "C", 0.7),
                        (15, "F", 0.76),
                    ]
                if name == "roll":
                    pat = [(s, n, d) for s, n, d in pat if s < 9 or odd]
                if name == "tandem" and not odd:
                    pat = [
                        (1, "F", 2.65),
                        (5, "F", 1.45),
                        (7, "C", 0.81),
                        (10, "Ab", 1.71),
                        (14, "Eb", 1.54),
                    ]
                if name == "dive" and r == 0 and not CATCH:
                    pat = pat[1:]
                if name == "burst" and r == 0:
                    pat[0] = (1, "F", 2.83)
                if name in ("burst", "dive") and i == 6:
                    pat = pat[:3] + [
                        (9, "Ab", 0.71),
                        (10.5, "G", 0.65),
                        (12, "F", 0.71),
                        (13.5, "G", 0.62),
                        (15, "C", 0.82),
                    ]
                if name == "tandem" and i in (2, 3, 6):
                    # Pass the endings to the drummer, then let all four taps
                    # turn into notes again on the last turnaround.
                    pat = [x for x in pat if x[0] < 10]
                    for u, slot in enumerate((10, 11.5, 13, 14.5)):
                        play(
                            "throat" if i == 6 else "valve",
                            slot,
                            ("C3", "Ab2", "G2", "F2")[u]
                            if i == 6
                            else ("C5", "Ab4", "G4", "F4")[u],
                            0.69,
                            0.55 + 0.07 * u,
                        )
                if last and name in ("tandem", "roll"):
                    pat = pat[:3]
                for u, (s, n, d) in enumerate(pat):
                    low = n + ("2" if n in ("Db", "C", "Eb") else "1")
                    accent = 0.94 if u == 0 else (0.72 if d < 1 else 0.856)
                    play("floor", s, low, d, accent)
                    other = (
                        (late_drop and (u + odd) % 3 != 1)
                        or (name == "roll" and u % 2 == 0)
                        or (name == "burst" and i in (2, 5, 6) and u == 3)
                        or (r >= PHRASE and u == 3)
                        or (name == "burst" and i in (0, 3, 4) and u == 0)
                    )
                    play(
                        "throat" if other else "mouth",
                        s,
                        n + ("3" if n in ("Db", "C", "Eb") else "2"),
                        d,
                        accent,
                        1 if other else 0,
                    )
                if name == "dive" and r == 0 and not CATCH:
                    play("bell", 0, "F6", 3.5, 0.76)
                if r >= PHRASE or name in ("roll", "tandem"):
                    if not odd:
                        for u, n in enumerate(
                            ["C5", "Ab4", "G4", "F4"] if i < 4 else ["Eb5", "C5", "Bb4", "Ab4"]
                        ):
                            play("pipe", 7 + u * 2.5, n, 1.81, 0.68 + 0.15 * (u == 0), 2)
                    else:
                        play("bell", 2, "C5" if i < 4 else "G5", 2.2, 0.76)
                        play("bell", 6.5, "F5" if i < 4 else "Eb5", 1.9, 0.48)
                        if name == "roll":
                            play("pipe", 11, "G4", 4.2, 0.81)
                elif odd:
                    play("bell", 10.5, "Ab4" if i < 4 else "G4", 1.45, 0.61)
                    play("bell", 13, "G4" if i < 4 else "F4", 0.83, 0.49)
                if i in (0, 4) and r > 0:
                    play("steam", 0, "C4", 4, 0.49)
            elif name in ("breath", "lip", "cool", "thread"):
                if name == "breath" and i < 4:
                    play("bell", 2 if i else 0, ["C5", "Ab4", "G4", "F4"][i], 3.8, 0.78)
                if name in ("lip", "cool") or (name == "thread" and i < 5):
                    for u, s in enumerate([2, 6, 10, 15] if not odd else [1.5, 7, 11, 14]):
                        root = ("F", "F", "Ab", "C")[u] if not odd else ("F", "Eb", "G", "F")[u]
                        if name == "cool" and i % 4 == 3:
                            root = ("Db", "C", "G", "C")[u]
                        play("mouth", s, root + "2", 1.45 if u != 3 else 0.72, 0.74 if u else 0.9)
                        if name == "cool" or (name == "lip" and i >= 4):
                            play(
                                "floor",
                                s,
                                root + ("2" if root in ("Db", "C", "Eb") else "1"),
                                1.31 if u != 3 else 0.73,
                                0.73,
                            )
                elif name == "breath" and i >= 2:
                    play("mouth", 15, "F2", 0.75, 0.8)
                if not odd and (i >= 4 or name != "breath") and not (name == "thread" and i >= 6):
                    for s, n in [(1, "C5"), (5, "Ab4"), (9, "G4"), (12, "F4")]:
                        play("bell", s, n, 1.55, 0.7 if s == 1 else 0.55)
                if odd and name != "breath" and not (name == "thread" and last):
                    play("pipe", 1, "C4" if i < 4 else "F4", 6, 0.76)
                    play("pipe", 10, "F4" if i < 4 else "C5", 3, 0.67)
                if name == "thread" and last:
                    play("pipe", 0, "F4", 4, 0.54)
                    play("mouth", 6, "F2", 2.61, 0.61)
                    play("valve", 9, "F4", 0.62, 0.56)
            else:
                # The very slow version: every beat in the call lasts a bar.
                chord = ["F3,Ab3,C4", "Eb3,G3,C4", "Db3,F3,Ab3", "C3,G3,Bb3"][i // 2]
                if not odd:
                    play("veil", 0, chord, 29, 0.75)
                lead = ["C5", "C5", "Ab4", "G4", "G4", "Ab4", "F4", "E4"][i]
                play("pipe", 0, lead, 10.7, 0.81)
                if name == "float":
                    # A shadow of the dance stays in the glass.
                    for u, slot in enumerate((2, 6.5, 10, 14.5)):
                        play("wire", slot, "Eb6", 0.37, (0.27 if u % 2 else 0.4) + 0.014 * i, 1)
                    if i >= 2:
                        play(
                            "mouth",
                            2,
                            "F2" if i < 4 else ("Db3" if i < 6 else "C3"),
                            1.72,
                            0.44 + 0.038 * i,
                        )
                        play("mouth", 14.5, "C3", 0.86, 0.39 + 0.037 * i)
                    play("bell", 11, ["C4", "G4", "Eb4", "F4"][i % 4], 2.58, 0.61)
                else:
                    for s in (2, 5, 10, 14):
                        play("bell", s, lead, 1.7, 0.45 + 0.045 * i)
                    if i < 4:
                        play("floor", 1, "F1" if i < 2 else "Eb2", 10, 0.56)
                    if i >= 4:
                        play("steam", 8, "G4", 7, 0.61)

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
            "title": "Blowpipe",
            "artist": "chirpers",
            "album": "Pressure Glass",
            "year": 2026,
            "track": 1,
        },
        "about": "A bell blown to breaking point. On the other side of the crack, its four notes run through a bass pipe.",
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
