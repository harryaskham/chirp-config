"""Anneal · Pressure Glass."""

import itertools
import json
from collections import defaultdict

BPM = 128
PHRASE = 4
FORM = [
    ("raw", 2),
    ("wind", 2),
    ("unspool", 4),
    ("ratchet", 3),
    ("bath", 2),
    ("bloom", 2),
    ("spin", 2),
    ("shock", 4),
    ("mesh", 3),
    ("quench", 2),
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
    # The oven rings. Feed D through a non-integer partial, then that pair
    # through the fundamental. The two operators close at different speeds.
    cone = voice(
        [
            osc(3.492, name="rim", audible=False),
            osc(
                1.501,
                name="edge",
                audible=False,
                pm=[{"from": "rim", "depth": mod(0.04, "env.nick", 0.47)}],
            ),
            osc(pm=[{"from": "edge", "depth": mod(0.018, "env.body", 0.92)}]),
            osc(2.006, -16),
        ],
        (1, 282, 0.09, 105),
        "hp cutoff=330",
        "lp cutoff=6420",
        env={"nick": env(0.2, 29, 0, 16), "body": env(2, 122, 0.03, 69)},
    )
    rasp = voice(
        [noise(-7), osc(1.9, -2), osc(3.713, -8)],
        (0.4, 53, 0, 23),
        "hp cutoff=910",
        "lp cutoff=7600",
        pitch=mod(0, "env.spit", -6),
        env={"spit": env(0.1, 24, 0, 6)},
    )
    wheel = voice(
        [osc(1, -3, "saw"), osc(1.003, -6, "saw"), osc(0.499, -6, "triangle")],
        (6, 219, 0.35, 52),
        "hp cutoff=147",
        {"kind": "lp", "cutoff": mod(391, "env.turn", 1790), "q": 1.81},
        env={"turn": env(47, 131, 0.14, 48)},
        drive=0.24,
    )
    weight = voice(
        [osc(), osc(2, -11), osc(3, -13)],
        (5, 591, 0.8, 42),
        "hp cutoff=28",
        "lp cutoff=240",
        pitch=mod(0, "env.dip", -0.85),
        env={"dip": env(0.2, 96, 0, 32)},
        drive=0.16,
    )
    # The same down-up ratchet in the bass, but its harmonic opens from
    # below. Leave the fundamental steady while the reed twists above it.
    reed = voice(
        [
            osc(3, name="reed", audible=False),
            osc(pm=[{"from": "reed", "depth": mod(0.09, "env.fan", 1.18)}]),
            osc(1.995, -12, "triangle"),
        ],
        (3, 365, 0.41, 55),
        "hp cutoff=97",
        "lp cutoff=1910",
        env={"fan": env(92, 184, 0.04, 48)},
        pitch=mod(0, "env.fan", -1.8),
        drive=0.24,
    )
    glaze = voice(
        [osc(1, -3, "triangle"), osc(2.007, -15), osc(0.996, -5), osc(3.99, -24)],
        (239, 750, 0.68, 525),
        "hp cutoff=192",
        "lp cutoff=3200",
    )
    heel = voice(
        [osc(), osc(2, -9), osc(3, -17), noise(-21)],
        (0.2, 215, 0, 31),
        "hp cutoff=26",
        "lp cutoff=4410",
        pitch=mod(0, "env.knock", 25),
        env={"knock": env(0.1, 31, 0, 12)},
        drive=0.24,
    )
    skin = voice(
        [noise(-1, "pink"), noise(-4), osc(1, -8)],
        (0.25, 146, 0, 32),
        "hp cutoff=316",
        "peak cutoff=1700 q=1.1 gain=4dB",
        "lp cutoff=7200",
    )
    heat = voice(
        [noise(), osc(5.77, -16), osc(4.225, -17)],
        (1.1, 172, 0.04, 39),
        "hp cutoff=5920",
        "lp cutoff=15200",
    )
    hiss = voice(
        [noise(0, "pink"), osc(2.721, -13), osc(2.719, -17)],
        (112, 426, 0.65, 109),
        "hp cutoff=1200",
        "lp cutoff=9200",
        pitch=mod(0, "env.rush", -12),
        env={"rush": env(1610, 111, 0.86, 43)},
    )
    return {
        "heel": (heel, -4.0, 0, ["tape drive=.13 warmth=.6"], None),
        "weight": (weight, -5.45, 0, [duck(8.4, 162)], None),
        "reed": (reed, -9.3, 0.01, [duck(5, 123), "tape drive=.27 warmth=.48"], None),
        "skin": (skin, -9.2, 0.035, [], -16),
        "heat": (heat, -13.6, 0.18, [], None),
        "rasp": (
            rasp,
            -15.1,
            -0.23,
            ["delay time=1/8 feedback=.18 mix=.12 ping_pong=true tone=4500"],
            -17,
        ),
        "cone": (
            cone,
            -15.6,
            0.17,
            ["delay time=3/16 feedback=.27 mix=.21 ping_pong=true tone=3540"],
            -11,
        ),
        "wheel": (wheel, -14.0, -0.17, [duck(4, 165)], -16),
        "glaze": (
            glaze,
            -16.5,
            0.05,
            [duck(7, 265), "delay time=3/8 feedback=.24 mix=.32 ping_pong=true tone=2150"],
            -6,
        ),
        "hiss": (hiss, -17.2, 0.2, [duck(3, 101)], -9),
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
            push = name in ("wind", "spin")
            wide = name in ("unspool", "shock", "ratchet", "mesh")
            second = name in ("shock", "mesh")
            # A wheel turns three times per bar, never quite a triplet.
            slots = [0, 5, 10]
            if name not in ("bath",) and not (name == "bloom" and r < 4):
                for q in range(4):
                    if push and r == length - 2 and q % 2:
                        continue
                    if push and last and (q > 0 or name == "spin"):
                        continue
                    if name == "quench" and last and q > 1:
                        continue
                    if name == "raw" and r < 2 and q in (1, 3):
                        continue
                    play("heel", 4 * q, "G1", 2.25, 0.943 if q == 0 else 0.887 + 0.03 * (q == 2))
            if name not in ("bath",) and not (push and last):
                for s in (4, 12):
                    if name == "raw" and r < 2:
                        continue
                    if name == "quench" and r >= length - 2:
                        continue
                    if second and i == 2 and s == 12:
                        continue
                    play("skin", s - 0.25, "Eb4", 0.2, 0.51)
                    play("skin", s, "C4", 0.92, 0.79 if s == 12 else 0.72, 2)
                for u in range(4):
                    if second and i == 2 and u > 1:
                        continue
                    if name == "quench" and last:
                        break
                    play(
                        "heat",
                        u * 4 + 2,
                        "G6",
                        1.24 if (i + u) % 3 or push else 0.48,
                        0.69 + 0.075 * (u % 2),
                        1,
                    )
                    if wide and (u + i) % 3 == 1:
                        play("heat", u * 4 + 3, "Bb6", 0.37, 0.41, 3)
            if wide and i == 3:
                for s in [9.5, 11, 14.5]:
                    play("skin", s, "G4", 0.34, 0.38, 1)
            if name == "raw":
                # The last brass notes coming through the door. C settles to B flat;
                # the A flat rubs on G before the flat third of the new key appears.
                if not odd:
                    play(
                        "glaze",
                        0,
                        ["Ab3,Eb4,C5", "G3,Eb4,C5", "G3,D4,Bb4", "G3,D4,A4"][r // 2],
                        25,
                        0.74,
                    )
                if r >= 2:
                    play("weight", 2, "G1", 3.92, 0.75)
                    play("reed", 8.5, "D3", 2.12, 0.77)
                    if odd:
                        play("weight", 15, "G1", 0.79, 0.7)
                for u, s in enumerate(slots):
                    play(
                        "cone",
                        s,
                        (["C5", "Eb5", "Ab4"] if r < 3 else ["G4", "Bb4", "D5"])[u],
                        1.65,
                        0.69 - 0.07 * u,
                    )
                play("rasp", 10, "G5", 0.65, 0.77)
                play("rasp", 13, "D5", 0.55, 0.45)
            if push:
                # A narrowing iris: accent the edge first, then the spaces between.
                # A falling spray pushes against the ascending motor, not a noise ramp.
                step = [5, 5, 4, 3, 2, 1.5, 1, 0.75][r]
                line = (
                    ["G4", "Bb4", "D5", "A4", "C5"]
                    if name == "wind"
                    else ["Bb4", "A4", "Eb5", "D5", "G4"]
                )
                for u in range(24):
                    s = u * step
                    if s >= (13 if last else 16):
                        break
                    play(
                        "cone",
                        s,
                        line[(u + 2 * i) % 5],
                        min(1.45, step * 0.63),
                        0.51 + 0.025 * r + 0.16 * (u % 3 == 0),
                    )
                    if s + step * 0.5 < 15 and r >= 2 and not last:
                        play("rasp", s + step * 0.5, "D5", 0.3, 0.36 + 0.037 * r)
                play(
                    "hiss",
                    0,
                    ["D5", "C5", "Bb4", "A4", "G4", "F4", "Eb4", "D4"][r],
                    12 if last else 15,
                    0.38 + r * (0.068 if name == "spin" else 0.076),
                )
                if r < 4:
                    for s in (2, 7, 12):
                        play("reed", s, "G2", 1.58, 0.82 - 0.06 * r)
                else:
                    play(
                        "wheel",
                        0,
                        ["G3,Bb3", "A3,C4", "Bb3,D4", "C4,Eb4"][i],
                        10 if last else 14,
                        0.72 + 0.07 * i,
                    )
                if last:
                    # All that speed falls through a single octave.
                    play("rasp", 13, "D6", 0.41, 0.84)
                    play("rasp", 13.75, "G5", 0.52, 0.75)
                    if name == "spin":
                        play("reed", 14, "D3", 1.81, 0.93)
            if wide:
                # The bass sustains across kick transients. A shorter answer rasps
                # between its breaths. Reverse those roles on the second return.
                bass = (
                    [(0, "G1", 7.25), (9.5, "D2", 1.59), (13, "F2", 1.9)]
                    if not odd
                    else [(1, "G1", 3.6), (6, "Bb1", 3.55), (11, "A1", 1.63), (15, "D2", 0.77)]
                )
                if i == 3:
                    bass = [
                        (1, "Eb2", 3),
                        (5, "D2", 2.58),
                        (8.5, "Bb1", 2),
                        (11, "A1", 2.9),
                        (15, "G1", 0.79),
                    ]
                if second:
                    bass = (
                        [
                            (1.5, "G1", 2.3),
                            (5, "D2", 1.6),
                            (7, "Bb1", 2.32),
                            (10, "A1", 1.6),
                            (13, "G1", 2.4),
                        ]
                        if not odd
                        else [(0, "Eb2", 5.25), (6, "D2", 1.6), (9, "G1", 5.9)]
                    )
                if name == "ratchet" and odd:
                    bass = bass[:2]
                if name == "mesh" and i >= 2:
                    bass = [(0, "G1", 5.5), (6.5, "A1", 2.1), (10, "Bb1", 4.72)]
                if last and name in ("mesh", "ratchet"):
                    bass = bass[:1]
                for u, (s, n, d) in enumerate(bass):
                    play("weight", s, n, d, 0.91 if u == 0 else 0.81)
                    if (u == 0 and not second) or (second and (odd or u % 2 == 0)):
                        play(
                            "reed",
                            s + 0.15,
                            n[0:-1] + str(int(n[-1]) + 1),
                            d * (0.57 if second else 0.84),
                            0.9 if not u else 0.77,
                        )
                if not second and not (name == "ratchet" and r < PHRASE):
                    for u, s in enumerate((7.5, 11.5, 14.5) if not odd else (4.5, 9.75, 13)):
                        play("reed", s, ("G2", "Bb2", "D3")[u], 0.9, 0.78 - 0.065 * u)
                if second or name == "ratchet" or r >= PHRASE:
                    seq = ["G3", "Bb3", "D4"] if i in (0, 2) else ["F4", "Eb4", "D4"]
                    for u, s in enumerate(slots):
                        if odd and u == 1 and name != "mesh":
                            continue
                        if name == "ratchet" and r < PHRASE:
                            continue
                        if name == "shock" and r < PHRASE and u == 0 and not odd:
                            continue
                        play("wheel", s + 1.5, seq[u], 1.5 if second else 0.83, 0.77 - 0.05 * u, 1)
                if i in (1, 3) or name in ("ratchet", "mesh"):
                    for u, s in enumerate(slots):
                        play("rasp", s, "G5" if u == 0 else "D5", 0.48, 0.73 - 0.11 * u, 2)
                        if (r >= PHRASE * 2 or name == "mesh") and u != 1:
                            play("cone", s + 2, ["D5", "C5", "Bb4"][u], 1.26, 0.66)
                    play("rasp", 13, "C6", 0.39, 0.46, 3)
                if r in (0, PHRASE * 2) and name in ("shock", "unspool"):
                    play("hiss", 0, "G5", 5, 0.57)
                if name == "ratchet" and i == 3:
                    play("glaze", 5, "G3,D4,A4", 8, 0.65)
            if name in ("bath", "bloom"):
                chords = ["Eb3,Bb3,G4", "C3,G3,D4", "D3,A3,F4", "D3,Bb3,G4"]
                if not odd:
                    play("glaze", 0, chords[r // 2], 29, 0.81)
                for u, s in enumerate(slots):
                    play(
                        "cone",
                        s,
                        ["D5", "Bb4", "G4"][u] if not odd else ["C5", "A4", "F4"][u],
                        3 if name == "bath" else 1.12,
                        0.79 - 0.095 * u,
                    )
                if name == "bath":
                    if odd:
                        play("weight", 1, "G1", 12, 0.59)
                    play("rasp", 10, "D5", 0.44, 0.57)
                    play("rasp", 13, "G5", 0.44, 0.52)
                else:
                    for s in (2, 7, 12):
                        play("reed", s, "G2" if s != 7 else "D3", 1.64, 0.65 + 0.039 * r)
                    if not odd:
                        play("wheel", 10, "C4,D4", 4.71, 0.58)
            if name == "quench":
                if r < length - 1:
                    play("weight", 1, "G1", 4.81, 0.78)
                    play("weight", 10, "D2", 2.21, 0.76)
                if r < 4:
                    play("wheel", 2, "G3", 3, 0.69)
                    play("wheel", 8, "D4", 4, 0.66)
                for u, s in enumerate(slots):
                    play("cone", s, ("G4", "D5", "D4")[u], 1.9, 0.7 - 0.03 * u)
                if last:
                    play("weight", 0, "G1", 8, 0.66)
                    play("cone", 15, "D4", 0.47, 0.69)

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
            "title": "Anneal",
            "artist": "chirpers",
            "album": "Pressure Glass",
            "year": 2026,
            "track": 3,
        },
        "about": "A bright rasp spins into a single low note. On its return the wheel keeps turning above the bass.",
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
