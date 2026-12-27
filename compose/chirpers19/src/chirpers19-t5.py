"""Hard Vacuum · Pressure Glass."""

import itertools
import json
from collections import defaultdict

BPM = 124
PHRASE = 4
FORM = [
    ("seal", 2),
    ("draw", 2),
    ("suck", 1),
    ("valley", 4),
    ("undertow", 2),
    ("hold", 2),
    ("returning", 2),
    ("breathe", 4),
    ("crush", 2),
    ("open", 2),
    ("last", 2),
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
    # Formants travel in contrary directions. The saw provides the teeth;
    # a breath from below is all that remains when the oscillator lets go.
    moan = voice(
        [osc(1, 0, "saw"), osc(0.501, -9, "triangle"), noise(-12, "pink")],
        (13, 560, 0.47, 87),
        "hp cutoff=145",
        {"kind": "peak", "cutoff": mod(317, "env.ah", 585), "q": 4, "gain": "12dB"},
        {"kind": "peak", "cutoff": mod(1992, "env.ah", -970), "q": 5, "gain": "10dB"},
        "lp cutoff=2500",
        env={"ah": env(152, 284, 0.13, 106), "sag": env(12, 105, 0, 34)},
        pitch=mod(0, "env.sag", -3),
        drive=0.14,
    )
    # Expose the slow settling of the jaw against clipped syncopations.
    drum = voice(
        [osc(), osc(1.985, -9), osc(3, -16), noise(-22)],
        (0.18, 222, 0, 29),
        "hp cutoff=25",
        "lp cutoff=4600",
        env={"knock": env(0.15, 27, 0, 16)},
        pitch=mod(0, "env.knock", 26),
        drive=0.19,
    )
    sub = voice([osc(), osc(2, -8), osc(4, -16)], (5, 312, 0.68, 58), "lp cutoff=270", drive=0.24)
    skin = voice(
        [noise(-4), osc(1, -8), noise(-2, "pink")],
        (0.16, 169, 0, 35),
        "hp cutoff=256",
        "peak cutoff=970 q=1 gain=3dB",
        "lp cutoff=5950",
    )
    tip = voice(
        [noise(-2), osc(1.703, -6), osc(3.712, -10)],
        (0.13, 111, 0.01, 24),
        "hp cutoff=4300",
        "lp cutoff=11800",
    )
    valve = voice(
        [noise(-4, "pink"), osc(1, -5), osc(2.225, -7)],
        (1, 57, 0, 18),
        "hp cutoff=420",
        "lp cutoff=4800",
        pitch=mod(0, "env.latch", 7),
        env={"latch": env(0.25, 29, 0, 11)},
    )
    # No cymbal wash on the drop: a little white noise gets drawn into a
    # narrower and narrower hole. The return is the pitched version of it.
    hole = voice(
        [noise(), osc(1, -17, "saw")],
        (114, 190, 0.83, 73),
        {"kind": "bp", "cutoff": mod(7420, "env.pull", -6700), "q": 1.62},
        env={"pull": env(1520, 238, 0.91, 70)},
    )
    lip = voice(
        [
            osc(2.01, name="gum", audible=False),
            osc(1, 0, pm=[{"from": "gum", "depth": mod(0.05, "env.bark", 1.6)}]),
            osc(2.999, -9, "triangle"),
        ],
        (1, 191, 0.11, 42),
        "hp cutoff=101",
        "lp cutoff=2490",
        env={"bark": env(2, 97, 0.03, 22)},
        pitch=mod(0, "env.bark", 5),
        drive=0.33,
    )
    lace = voice(
        [osc(1, -1, "triangle"), osc(0.996, -7), osc(3.005, -18)],
        (75, 482, 0.16, 288),
        "hp cutoff=229",
        "lp cutoff=3360",
    )
    return {
        "heel": (drum, -4.1, 0, ["tape drive=.23 warmth=.5"], None),
        "sub": (sub, -5.35, 0, [duck(8, 170)], None),
        "jaw": (moan, -13.1, -0.035, [duck(4, 113)], -17),
        "lip": (lip, -10.9, 0.02, [duck(3, 120)], None),
        "skin": (skin, -11.25, -0.045, [], -17),
        "tip": (tip, -13.7, 0.23, [], None),
        "valve": (
            valve,
            -14.5,
            -0.19,
            ["delay time=1/8 mix=.15 feedback=.24 ping_pong=true tone=4180"],
            -16,
        ),
        "hole": (hole, -13.6, 0.13, [duck(5, 199)], -9),
        "lace": (
            lace,
            -10.65,
            0.21,
            ["delay time=3/8 feedback=.39 mix=.39 ping_pong=true tone=2330", duck(4, 118)],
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
            odd = r % 2
            last = r == length - 1
            answer = name in ("breathe", "crush", "open")
            full = name in ("valley", "undertow") or answer
            pull = name in ("draw", "suck", "returning")
            # Roll the swung pair over the barline, leave the kick on the grid.
            if name != "hold" and not (name == "suck" and last or name == "last" and last):
                for q in range(4):
                    if name == "valley" and r == 0 and q < 2:
                        continue
                    if name == "suck" and q >= (4 - r):
                        continue
                    if name == "seal" and r == 0 and q == 0:
                        continue
                    if name == "returning" and last and q >= 3:
                        continue
                    play("heel", q * 4, "A1", 2.41, 0.95 if q == 0 else 0.902)
            if name != "hold" and not (
                name == "seal" and r < 3 or name == "last" and r >= 5 or pull and last
            ):
                for s in (4, 12):
                    if name == "valley" and not r and s == 4:
                        continue
                    play("skin", s, "A3", 1.38, 0.79 if s == 12 else 0.71, 3)
                    if s == 12 or i == 2:
                        play("skin", s - 0.21, "D4", 0.17, 0.52, 1)
                if i == 3 and full:
                    play("skin", 15, "E4", 0.41, 0.38, 4)
            if name not in ("suck", "hold") and not (
                name == "last" and r >= 6 or name == "returning" and last
            ):
                for q in range(4):
                    if (name == "valley" and r == 0 and q < 2) or (
                        name == "seal" and r < 2 and q % 2
                    ):
                        continue
                    play(
                        "tip", 4 * q + 2, "C7", 0.87 if q % 2 else 0.56, 0.74 if q % 2 else 0.68, 1
                    )
                    if full and (q + i) % 3 == 1:
                        play("tip", 4 * q + 3, "E7", 0.34, 0.44, 4)
            if not pull and not (name == "last" and last):
                start = 9 if i != 2 else 1
                play("valve", start, "A4", 0.52, 0.75, 4)
                play("valve", start + 3, "D5", 0.41, 0.49, 1)
            if name == "seal":
                # Marver's G D F Eb sinks a register. One last question on the flat second.
                play("jaw", 1, ["G2", "D2", "F2", "Eb2"][i], 8.81, 0.66 + 0.033 * r)
                play("sub", 2, "D1" if i != 3 else "A1", 5.8, 0.83)
                if odd:
                    play("lip", 14.5, "D2", 1.12, 0.78)
                if i == 2:
                    play("lace", 6, "F4,A4", 6, 0.68)
            if pull:
                rising = name == "returning"
                n = 8 + r if name == "suck" else r
                # The room folds up from both ends. At the second build the jaw
                # changes position inside one note instead of a conventional roll.
                count = (2, 2, 3, 3, 4, 4, 5, 6, 7, 8, 10, 12)[n]
                if rising:
                    count = (6, 5, 4, 3, 2, 3, 5, 9)[r]
                for u in range(count):
                    s = 15 * u / count
                    if last and (rising or name == "suck") and s >= 11:
                        break
                    play(
                        "valve",
                        s,
                        ("E5", "A4", "D5")[u % 3],
                        0.46,
                        0.63 + 0.17 * (u % 2 == 0),
                        2 if u % 2 else 0,
                    )
                play("hole", 0, "E4" if not odd else "A4", 11 if last else 15, 0.43 + n * 0.042)
                if rising:
                    play(
                        "jaw",
                        0,
                        ["D2", "E2", "F2", "A2", "Bb2", "C3", "E3", "A3"][r],
                        5 + r * 0.96,
                        0.78,
                    )
                    if r >= 4:
                        play("lace", 1, "A4,E5" if r < 7 else "Bb4,E5", 9.5, 0.81)
                    if last:
                        play("lip", 15, "A2", 0.58, 0.88)
                elif n < 6:
                    play("sub", 2, "D1", 6, 0.75 - 0.062 * n)
                    play("lip", 10, "D2", 2, 0.78)
                    play("jaw", 12, "A2", 2.57, 0.7)
                else:
                    play(
                        "jaw",
                        0,
                        ["D3", "F3", "Eb3", "D3", "C3", "A2"][n - 6],
                        10 if last else 14,
                        0.78,
                    )
                    if last:
                        play("valve", 14, "A4", 0.28, 0.82)
            if full:
                # Three little intakes, one long exhalation. The bass and vowel
                # never have to breathe together until the first downbeat after the cut.
                pulses = [(0, "D1", 5.45), (6.5, "F1", 1.32), (10, "A1", 2.71), (14.5, "C2", 1.28)]
                if odd:
                    pulses = [
                        (2, "D1", 1.88),
                        (5, "D1", 2.5),
                        (9, "A1", 1.5),
                        (11, "G1", 2.37),
                        (15, "A1", 0.75),
                    ]
                if i == 3:
                    pulses = [(1.5, "Bb1", 2.21), (5, "A1", 2.8), (9.5, "F1", 1.93), (13, "E1", 2)]
                if answer:
                    pulses = (
                        [(1.5, "D1", 2.21), (5.5, "F1", 1.9), (8, "A1", 3.7), (13.5, "E1", 1.48)]
                        if not odd
                        else [
                            (0, "F1", 2.13),
                            (3, "E1", 2),
                            (6, "D1", 4.1),
                            (11, "C2", 1.86),
                            (14, "A1", 1.5),
                        ]
                    )
                if name == "undertow":
                    pulses = pulses[:2] if odd else pulses
                if name == "crush" and i in (1, 3):
                    pulses = [
                        (1, "A1", 2),
                        (4, "G1", 2),
                        (7, "F1", 2),
                        (10, "E1", 2),
                        (13, "D1", 2.4),
                    ]
                if name in ("undertow", "open") and i in (1, 2):
                    pulses = pulses[:-1]
                    play("valve", 13.5, "A5" if i == 1 else "F5", 0.53, 0.73)
                    play("valve", 15, "E5", 0.47, 0.45)
                if name == "breathe" and r == 0:
                    pulses[0] = (0, "D1", 3.76)
                    play("tip", 0, "A7", 1.91, 0.96)
                    play("hole", 0, "D5", 2.26, 0.6)
                if last and name in ("undertow", "open"):
                    pulses = pulses[:2]
                for j, (s, p, t) in enumerate(pulses):
                    play("sub", s, p, t, 0.94 if not j else 0.81)
                    if (j + odd) % 2 or name == "crush":
                        play("lip", s, p[:-1] + str(int(p[-1]) + 1), min(t, 1.61), 0.89, 2)
                if name == "valley" and r == 0:
                    play("jaw", 0, "D2", 7.77, 0.97)
                elif answer:
                    if not odd:
                        play("jaw", 6, "A2" if i == 0 else "F2", 6.5, 0.86)
                    else:
                        play("jaw", 0, "F2", 2.7, 0.8)
                        play("jaw", 10, "C3", 3.6, 0.72)
                elif not odd:
                    play("jaw", 1, "D2", 4.88, 0.89)
                else:
                    play("jaw", 8.5, "A2" if i == 1 else "E2", 5.6, 0.85)
                if r >= PHRASE or name in ("open", "undertow"):
                    if i in (0, 2):
                        play("lace", 6, "E5" if i == 0 else "D5", 2, 0.66)
                        play("lace", 10, "A4" if i == 0 else "F4", 3.12, 0.74)
                    if i == 3:
                        play("hole", 10, "A4", 5, 0.72)
            if name == "hold":
                if not odd:
                    play("lace", 0, ["D4,F4", "C4,E4", "Bb3,D4", "A3,E4"][r // 2], 21, 0.8)
                play("jaw", 6, "A2" if not odd else "D3", 7.12, 0.72)
                if r > 2:
                    play("tip", 2, "A6", 0.7, 0.47)
                    play("tip", 10, "D7", 0.35, 0.44)
                if r >= 4:
                    play("sub", 0, "A1", 4, 0.61)
            if name == "last":
                if r < 6:
                    play("sub", 2, "D1" if i < 2 else "A1", 3.17, 0.78)
                    play("lip", 7, "E2", 1.53, 0.78)
                play("jaw", 0, "A2" if r >= 4 else "D2", 10.68, 0.79)
                if odd:
                    play("hole", 2, "E4", 9, 0.6)
                if not odd:
                    play("lace", 9, "E4", 2.8, 0.63)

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
            "title": "Hard Vacuum",
            "artist": "chirpers",
            "album": "Pressure Glass",
            "year": 2026,
            "track": 5,
        },
        "about": "The air leaves first. For two beats all you have to dance to is the shape of an open mouth.",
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
