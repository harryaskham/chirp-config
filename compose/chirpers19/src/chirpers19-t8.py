"""Shear Line. Cut a hole in a chord; put the dancers in it."""

import json, sys
from pathlib import Path
from collections import defaultdict


TITLE, N, BPM = "Shear Line", 8, 130
ABOUT = "The two cutters miss each other by a sixteenth. A strip of sound falls away with each pass, until the blade passes through nothing. A low B comes up through the slot."
FORM = [
    ("jig", 8),
    ("nick", 8),
    ("narrow", 8),
    ("slot", 16),
    ("teeth", 8),
    ("span", 8),
    ("clearance", 4),
    ("crosscut", 8),
    ("weld", 16),
    ("sparks", 12),
    ("offcut", 8),
]
LAND = ("slot", "weld")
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
    ev = defaultdict(list)
    for name, bars in FORM:
        rush = name in ("narrow", "crosscut")
        cross = name == "crosscut"
        load = name in LAND or name in ("teeth", "sparks")
        late = name in ("weld", "sparks")
        intro = name == "jig"
        out = name == "offcut"
        openair = name == "span"
        for j in range(bars):
            b = START[name] + j
            q = j % 4
            retreat = out and j >= 4

            def hit(k, i, n, d, v, dly=0):
                ev[k].append((b * B + round(S * i) + dly, n, round(d), round(v, 3)))

            bare = rush and j >= bars - 2 or openair and j < 6 or retreat and j >= 6
            # The first low cut is off the line. Hold back the second heel
            # by two beats while the strip passes below it.
            if not bare:
                for i in (0, 4, 8, 12):
                    if (
                        name == "weld"
                        and j == 0
                        and i < 7
                        or q == 3
                        and i == 12
                        and not late
                    ):
                        continue
                    hit("kick", i, 30, 68, 0.962 if i % 8 == 0 else 0.928)
                if load and q == 3:
                    hit("kick", 14.5, 30, 30, 0.68)
            if not (bare or intro and j < 2 or name == "weld" and j == 0):
                for i in (4, 12):
                    hit("clap", i, "cp", 35, 0.757, 2)
                if q in (1, 3):
                    hit("clap", 7, "rs", 21, 0.549, 3)
                for i in (2, 6, 10, 14):
                    hit(
                        "hat",
                        i,
                        "oh" if (i != 10 or late) and (load or i == 14) else "h",
                        30,
                        0.71 if i == 6 else 0.61,
                        1,
                    )
                for i in ((1, 3, 7, 9, 13), (3, 5, 7, 11, 15))[j % 2]:
                    hit("wire", i, "h", 12, 0.5 if i == 7 else 0.34, 4)
                if load and (j >= 8 or name in ("teeth", "sparks")):
                    for i in (0, 3, 7, 10, 13):
                        hit("flick", i, "rd", 47, 0.58 if i == 7 else 0.47, 1)
            if not (rush and j == bars - 1 or openair or retreat):
                for i, n in ((0, 83), (3, 78)) if q % 2 == 0 else ((7, 78), (10, 83)):
                    hit("pin", i, n, 19, 0.55 if j % 2 else 0.444)
            # The seven has two strokes; the nine has three. At the second
            # catch reverse both the stereo order and the length of the bites.
            left = ((0, 47), (3, 54))
            right = ((7, 50), (10, 45), (13, 47))
            if late:
                left = ((0, 50), (3, 45), (6, 47))
                right = ((9, 47), (12, 54))
            if load or name == "nick" or name == "clearance" or out and j < 4:
                for k, group in (("file", left), ("snap", right)):
                    if name == "nick" and j < 4 and k == "snap":
                        continue
                    for a, (i, n) in enumerate(group):
                        if (
                            name == "clearance"
                            and a
                            or name == "slot"
                            and q == 3
                            and i >= 10
                        ):
                            continue
                        if j % 4 == 2:
                            n += 3
                        if name == "teeth" or name == "sparks" and j >= 4:
                            n += 12 if a == 1 else 0
                        hit(
                            k,
                            i,
                            n,
                            58 if a == 0 else 27,
                            0.73 if a == 0 else 0.604,
                            3 if a else 0,
                        )
            if intro or name == "span" or name == "clearance" and j < 4:
                for i, n in ((8, 47), (11, 54), (14, 50)):
                    hit(
                        "witness",
                        i,
                        n + (12 if openair else 0),
                        47,
                        0.657 if i == 8 else 0.5,
                    )
            # The blade cuts into a sounding chord. Lift the two sliding
            # notes away from one another, leaving a sliver right at the edge.
            if rush:
                d = bars - j
                gate = round((B - 9) * (d / bars) ** 1.27)
                if d > 1:
                    hit(
                        "plate",
                        0,
                        [(47, 54, 61), (45, 52, 59), (43, 50, 57), (42, 49, 56)][q],
                        gate,
                        0.727,
                    )
                    hit(
                        "blade",
                        gate / S,
                        59 + 3 * q if not cross else 66 - q * 2,
                        37,
                        0.713,
                    )
                else:
                    if cross:
                        for i, n in ((0, 59), (3, 66), (6, 62), (9, 69), (12, 71)):
                            hit("blade", i, n, 43, 0.712)
                        hit("witness", 15, 83, 20, 0.765)
                    else:
                        hit("blade", 0, 83, 27, 0.78)
                if d in (3, 4, 5, 6):
                    for h in range(0, 16, d - 2):
                        hit("wire", h + 0.5, "rs", 15, 0.45 if h % 4 == 0 else 0.33)
                if j == bars - 6:
                    hit("shaft", 0, 47, B * 5 - 9, 0.8)
                if cross and j >= 2 and d > 1:
                    # The first machine gives each fragment to a second machine.
                    hit("file", gate / S, 47 + q, B - gate - 5, 0.668, 1)
                    hit("snap", 14, 54 + q, 35, 0.6)
            if openair or name == "clearance" or retreat:
                a, c = [(47, 43, 42, 45)[q], (7, 14)] if not out else (45, (5, 9))
                chord = (a, a + c[0], a + c[1])
                hit("wash", 0, chord, B - 81 if not retreat else 167, 0.55)
                if not retreat and q in (1, 3):
                    hit("plate", 10, chord, 84, 0.519)
                if retreat:
                    hit("witness", 8, (57, 62, 66), 86, 0.57)
            if not (rush and j >= bars - 4 or openair and j >= 4 or out and j >= 7):
                root = (35, 35, 38, 33, 31, 31, 30, 33)[j % 8]
                if out:
                    root = 26 if j >= 2 else 35
                if load:
                    seq = [
                        (1.5, 0, 42),
                        (4.5, 7, 26),
                        (6, 0, 26),
                        (8.5, 3, 44),
                        (11.5, -2, 32),
                        (14.5, 0, 32),
                    ]
                    if q == 1:
                        seq = [(1, 0, 122), (7, 3, 54), (10, -2, 72), (14, 0, 34)]
                    if q == 3:
                        seq = [
                            (2, 0, 37),
                            (5, 0, 41),
                            (8, 7, 42),
                            (11, 0, 33),
                            (13, 7, 41),
                        ]
                    if late:
                        seq = (
                            [
                                (0, 0, 152),
                                (7, 7, 38),
                                (9, 3, 45),
                                (11.5, -2, 30),
                                (13.5, 0, 44),
                            ]
                            if q % 2 == 0
                            else [(1, 0, 54), (4.5, -5, 73), (8, 0, 99), (14, 7, 37)]
                        )
                    if (
                        name == "sparks"
                        and j >= 8
                        or name == "weld"
                        and j >= 12
                        and q % 2
                    ):
                        seq = seq[::2]
                else:
                    seq = (
                        [(0, 0, 106), (7, 7, 41), (10, 3, 43), (13, -2, 44)]
                        if not openair
                        else [(0, 0, 221)]
                    )
                for a, (i, k, z) in enumerate(seq):
                    n = root + k
                    if n > 41:
                        n -= 12
                    if n < 25:
                        n += 12
                    hit("block", i, n, z, 0.878 if k == 0 else 0.796)
                    if (
                        load
                        and (q != 2 or a % 2 == 0)
                        or name in ("clearance", "nick")
                        and a == 0
                    ):
                        hit("torque", i, n + 12, z + 4, 0.801 if a == 0 else 0.692, 1)
            if name in ("teeth", "sparks") or name == "weld" and j >= 4:
                for i, n in zip(
                    (1, 6, 10, 13), (71, 66, 62, 69) if q % 2 == 0 else (69, 62, 66, 59)
                ):
                    if i >= 10 and q == 1 or name == "sparks" and j >= 8 and i != 1:
                        continue
                    hit(
                        "blade",
                        i,
                        n,
                        61 if i == 1 else 27,
                        0.684 if i == 1 else 0.489,
                        2,
                    )
            if name == "weld" and q == 0 or name == "slot" and j >= 8 and q == 2:
                hit("wash", 7, (47, 54, 62, 69), B + 120, 0.57)
            if name == "weld" and j < 8 or name == "slot" and j >= 8:
                for i, n in (
                    [(1, 71), (7, 78), (10, 74)] if late else [(9, 71), (12, 78)]
                ):
                    if q % 2 and i >= 7:
                        continue
                    hit(
                        "flare",
                        i,
                        n - (3 if q == 1 else 0),
                        54 if i == 1 else 30,
                        0.54 if late else 0.396,
                    )
            if late and (
                (name == "weld" and j >= 12) or name == "sparks" and j in (1, 3, 6, 7)
            ):
                # Stop the blades on contact. The flywheel carries on in the dark.
                for k in (
                    "block",
                    "torque",
                    "file",
                    "snap",
                    "wire",
                    "flick",
                    "hat",
                    "blade",
                ):
                    ev[k] = [
                        r
                        for r in ev[k]
                        if not (b * B + (7 if q % 2 else 10) * S <= r[0] < (b + 1) * B)
                    ]
                hit("flare", 10, 83 if q == 3 else 71, 58, 0.598)
            if name == "offcut" and j == 7:
                hit("block", 0, 26, 239, 0.79)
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
            seed=19080 + len(tracks),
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

    lane("clap", "909", 2, -0.08, "hp cutoff=176")
    lane("hat", "909", 0, 0.155, "hp cutoff=2160", "lp cutoff=13400")
    lane(
        "wire",
        "909",
        0,
        -0.25,
        "hp cutoff=805",
        "delay time=3/16 feedback=.17 mix=.13 ping_pong=true",
    )
    lane("flick", "909", -1, -0.11, "hp cutoff=3290", "lp cutoff=11200")
    lane("pin", "marver-pin", -8, 0.28)
    witness = synth(
        "The last three ticks of the hot end, scraped into a straight line.",
        [
            osc("triangle", -5),
            dict(type="modal", modes="glock", strike=0.27, bright=0.51, decay="196ms"),
            noise(-20, "pink"),
        ],
        ads(0.24, 269, 0.18, 42),
        ["hp cutoff=151", "lp cutoff=3870"],
    )
    lane(
        "witness",
        witness,
        -7,
        0.12,
        "delay time=1/8 feedback=.29 mix=.23 tone=2430 ping_pong=true",
        "reverb kind=room decay=1.3s mix=.19",
    )
    block = synth(
        "Very deep block of black glass. The smallest tilt at each new edge.",
        [osc(), osc("sine", -9, ratio=2.003), osc("saw", -14)],
        ads(1, 194, 0.716, 24),
        ["lp cutoff=256"],
        dict(hit=ads(0.2, 47, 0, 12, 4)),
        pitch=mod(0, ("env.hit", 1.7)),
        drive=0.31,
    )
    lane("block", block, -5, 0, duck(10.5, 123))
    torque = synth(
        "Three teeth rising from the same low bar. One resets the others mid stroke.",
        [
            osc("triangle", -5, name="bar"),
            osc("saw", -8, sync="bar", semi=mod(7, ("env.m", 19))),
            osc(
                "pulse",
                -6,
                width=mod(0.11, ("env.m", 0.33)),
                sync="bar",
                semi=mod(17, ("env.m", -14)),
            ),
        ],
        ads(0.31, 168, 0.53, 22),
        ["hp cutoff=90", tone("lp", mod(297, ("env.m", 2.61)), 1.53)],
        dict(m=ads(13, 141, 0.1, 15, 3.8)),
        drive=0.377,
    )
    lane("torque", torque, -8.7, 0, duck(10, 132))
    for k, pan, sw in [("file", -0.58, 1), ("snap", 0.58, -1)]:
        tool = synth(
            "The two pieces of the cut. One aperture opens, one closes. A toothed edge against a dull blade.",
            [
                osc("pulse", -5, width=mod(0.41, ("env.v", 0.32 * sw)), ratio=0.999),
                osc("triangle", -5, ratio=1.997),
                noise(-17, "pink"),
            ],
            ads(0.2, 132, 0.42, 16),
            ["hp cutoff=149", tone("bp", mod(804, ("env.v", 1.38 * sw)), 1.78)],
            dict(v=ads(0.46, 157, 0, 33, 2.4)),
            pitch=mod(0, ("env.v", 3 * sw)),
            drive=0.42,
        )
        lane(k, tool, -6, pan, "reverb kind=room decay=.56s mix=.076")
    plate = synth(
        "A scored sheet, stopped hard without a click.",
        [
            osc("saw", -8, unison=3, detune=0.175, spread=0.76),
            osc("square", -9, cents=-4),
            osc("triangle", -5, ratio=2),
        ],
        ads(7, 621, 0.52, 15),
        ["hp cutoff=170", tone("lp", mod(618, ("env.s", 1.81)), 1.28)],
        dict(s=ads(41, 471, 0.13)),
    )
    lane("plate", plate, -9, -0.045, duck(5, 133))
    blade = synth(
        "A nick with a little reflected glint.",
        [
            osc("sine", -3, name="point", ratio=3.37),
            osc(pm=[{"from": "point", "depth": mod(0.25, ("env.g", 1.8))}]),
            noise(-15, "pink"),
        ],
        ads(0.2, 137, 0.09, 49, 3.4),
        ["hp cutoff=237", "lp cutoff=3380"],
        dict(g=ads(0.21, 61)),
        pitch=mod(0, ("env.g", 5)),
    )
    lane(
        "blade",
        blade,
        -11,
        -0.33,
        "delay time=3/16 feedback=.34 mix=.33 tone=2450 ping_pong=true",
        "reverb kind=plate decay=1.71s mix=.16",
    )
    lane(
        "wash",
        "marver-foil",
        -12,
        0.115,
        "chorus mix=.36",
        "reverb kind=hall decay=2.414s mix=.29",
        duck(4, 151),
    )
    shaft = synth(
        "The same straight cut through two octave glides in contrary motion.",
        [
            osc("saw", -5, semi=mod(0, ("env.r", 12))),
            osc("pulse", -8, width=0.27, semi=mod(24, ("env.r", -12))),
            noise(-12, "pink"),
        ],
        ads(6980, 816, 0.73, 32),
        [tone("bp", mod(360, ("env.r", 2.48)), 1.78)],
        dict(r=ads(9120, 140, 0.92)),
    )
    lane("shaft", shaft, -8, 0.08, "chorus mix=.37")
    flare = synth(
        "The burr that peels away from the cut, a clear octave spreading into a cluster.",
        [
            osc("sine", -4),
            osc("triangle", -7, ratio=2.005),
            osc("saw", -12, unison=4, detune=0.39, spread=0.97),
        ],
        ads(9, 137, 0.2, 67),
        [tone("lp", mod(1230, ("env.g", 1.57)))],
        dict(g=ads(22, 73)),
    )
    lane(
        "flare",
        flare,
        -10,
        0.47,
        "chorus mix=.4",
        "delay time=3/16 feedback=.29 mix=.24 ping_pong=true tone=2600",
        "reverb kind=plate decay=1.28s mix=.22",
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
