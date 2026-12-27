"""Marver. Two ends of a rod rolling in opposite directions."""

import json, sys
from pathlib import Path
from collections import defaultdict


TITLE, N, BPM = "Marver", 4, 128
ABOUT = "A gather of hot glass rolls across a steel table. The pole turns under the palm; the other end is still moving when the hand comes up."
FORM = [
    ("table", 8),
    ("weight", 8),
    ("torque", 12),
    ("roll", 16),
    ("skid", 8),
    ("thumb", 8),
    ("unwind", 12),
    ("return", 16),
    ("ricochet", 8),
    ("slide", 8),
]
LAND = ("roll", "return")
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
        for j in range(bars):
            b = START[name] + j
            full = name in ("roll", "return", "skid", "ricochet")
            late = name in ("return", "ricochet")
            turn = name in ("torque", "unwind")
            back = name == "unwind"
            slow = name == "thumb"
            out = name == "slide"
            first = name == "table"
            pause = turn and j >= bars - 2

            def play(k, i, n, d, v, push=0, straight=False):
                # A little later still on the second of each pair of short strokes.
                lag = (6 if i % 4 == 3 else 4) if i % 2 == 1 and not straight else 0
                ev[k].append((b * B + round(i * S) + lag + push, n, d, round(v, 3)))

            q = j % 4
            if not (pause or slow and j < 6 or out and j >= 6):
                for i in (0, 4, 8, 12):
                    if (j % 8 == 7 and i == 12) or (turn and j == bars - 3 and i >= 8):
                        continue
                    play("kick", i, 31, 68, 0.984 if i == 0 or late and j < 2 else 0.90)
                if q == 3 and full:
                    play("kick", 14, 31, 30, 0.49)
            if not (pause or slow or first and j < 4 or out and j >= 6):
                for i in (4, 12):
                    play("palm", i, "cp", 34, 0.703 if i == 12 else 0.626, 2)
                if q in (1, 2):
                    play("palm", 7 if q == 1 else 15, "rs", 14, 0.425)
            if not (pause or slow and j < 4 or out and j >= 6):
                for i in (2, 6, 10, 14):
                    play(
                        "hat",
                        i,
                        "oh" if full and (i != 6 or late) or i == 14 else "h",
                        32,
                        0.62 if i % 8 == 2 else 0.548,
                        2,
                    )
                for i in (
                    (3, 5, 11, 13),
                    (1, 5, 9, 13, 15),
                    (3, 7, 11, 15),
                    (1, 5, 9, 11),
                )[q]:
                    play(
                        "sand",
                        i,
                        (74, 77, 81, 86)[i // 4],
                        13,
                        0.48 if i % 4 == 3 else 0.312,
                    )
            if not (pause or out and j >= 6):
                for i in (1, 6, 11, 14) if j % 2 else (3, 8, 11):
                    if first and j < 4 and i == 11:
                        continue
                    play(
                        "pin",
                        i,
                        79 if i < 6 else 74,
                        19,
                        0.48 if i in (3, 6) else 0.371,
                        -1,
                    )
            # Sixteen rolls. The top is late, the ballast early. Pickups end exactly at the new kick.
            root = [31, 31, 34, 29, 31, 31, 27, 26][j % 8]
            if late:
                root = [31, 34, 29, 36, 31, 27, 26, 29][j % 8]
            if out:
                root = 31 if j < 2 else 29 if j < 4 else 26
            if not (slow or turn and j >= 7 or out and j >= 7):
                base = [
                    (2, 0, 39),
                    (5, 7, 23),
                    (7, 0, 34),
                    (10, 12, 28),
                    (11, 0, 22),
                    (14, 0, 34),
                ]
                if q == 1:
                    base = [
                        (1, 0, 39),
                        (3, 12, 21),
                        (6, 0, 66),
                        (10, 7, 32),
                        (13, 0, 28),
                        (15, 12, 22),
                    ]
                if q == 2:
                    base = [
                        (2, 0, 69),
                        (6, 0, 21),
                        (7, 7, 37),
                        (11, 12, 31),
                        (14, 7, 49),
                    ]
                if q == 3:
                    base = [
                        (0, 0, 62),
                        (3, 0, 30),
                        (6, 12, 31),
                        (9, 7, 49),
                        (13, 0, 40),
                        (15, 7, 17),
                    ]
                if first or turn or out:
                    base = base[::2]
                if first and not j:
                    base = [(0, 0, 116), (10, 7, 41)]
                for h, (i, k, d) in enumerate(base):
                    if late and q % 2 and i in (6, 10):
                        i -= 0.5
                    nn = root + k
                    if nn > 44:
                        nn -= 12
                    play(
                        "bed", i, nn, d, 0.884 if k == 0 else 0.753, 0 if i == 0 else -2
                    )
                    if (not first or j >= 4) and (k or h % 2 == 0 or late):
                        play(
                            "rubber", i, nn + 12, d + 13, 0.826 if h == 0 else 0.698, 1
                        )
            # Let go with the left hand. The first two bars after the catch
            # belong to the kick and the high reply; the low swing rejoins late.
            if late:
                for lane in ["bed", "rubber"]:
                    ev[lane] = [
                        r
                        for r in ev[lane]
                        if r[0] < b * B
                        or not (
                            (j < 2 and (r[0] - b * B) % Q < 31)
                            or (
                                lane == "rubber"
                                and j % 4 == 3
                                and (r[0] - b * B) % Q < 36
                            )
                        )
                    ]
            # The long note rolls to the left. The last two short ones bounce back to the right.
            if full or name == "weight" or out and j < 4:
                cell = (
                    [67, 62, 65, 63],
                    [67, 70, 69, 62],
                    [65, 60, 63, 62],
                    [63, 65, 62, 58],
                )[q]
                if name == "weight" and j < 4:
                    cell = cell[:2]
                if late:
                    cell = [cell[-1] + 12, cell[1], cell[0], cell[2]]
                for h, (i, n) in enumerate(
                    zip((1, 6, 11, 14) if not late else (0, 5, 10, 13), cell)
                ):
                    k = "edge" if h > 1 else "roll"
                    if (name in ("skid", "ricochet") or j >= 8) and q == 1:
                        k = "edge" if h < 2 else "roll"
                    if name in ("skid", "ricochet") and (
                        h < 2 or name == "ricochet" and q in (1, 3)
                    ):
                        continue
                    if name == "roll" and j >= 12 and h >= 2:
                        continue
                    if late and j >= 8 and h == 1:
                        continue
                    play(
                        k,
                        i,
                        n,
                        79 if h == 0 else 42 if h == 1 else 34,
                        0.72 if h in (0, 2) else 0.57,
                    )
                if name in ("skid", "ricochet") and not q % 2:
                    play("arc", 2, 50 if q == 0 else 46, 173, 0.795)
                if name in ("skid", "ricochet") or late and j >= 8:
                    for i, n in (
                        (2, "lo"),
                        (5, "o"),
                        (9, "sl"),
                        (12, "mu"),
                        (15, "bh"),
                    ):
                        if i != 2 or q % 2:
                            play("hand", i, n, 33, 0.49 if i == 9 else 0.385)
            if slow or turn or (late and q % 2) or (out and j >= 4):
                chords = [(50, 58, 65), (48, 55, 63), (46, 53, 62), (45, 53, 60)]
                chord = chords[q] if not out else (50, 57, 62)
                if not pause:
                    play("foil", 0, chord, 268 if slow else 124 if late else 211, 0.53)
                if slow:
                    for i, n in zip((0, 5, 10, 13), (55, 50, 53, 51)):
                        play("roll", i, n + 12 - q, 94, 0.746 if i == 0 else 0.54)
                    play("bed", 2, [31, 29, 27, 26][q], 212, 0.749)
                if turn:
                    # A nearly circular roll becomes a single accent as the two hands coincide.
                    # The left shortens 5→4→3; the right 7→5→3. One final dead centre strike.
                    if back and pause:
                        # The turning fifth finds the snare two bars early.
                        # Hold one bent low note through the downbeat,
                        # let the other end bounce itself off the table.
                        for i in (0, 4, 8, 12):
                            play("kick", i, 31, 52, 0.62 if j == bars - 2 else 0.73)
                        for i in (
                            (2, 5, 8, 11, 14) if j == bars - 2 else (1, 3, 5, 7, 9, 11)
                        ):
                            play(
                                "hand", i, "sl" if i % 3 else "o", 19, 0.46 + 0.013 * i
                            )
                        if j == bars - 2:
                            play("arc", 0, 50, B * 2 + 24, 0.9)
                        else:
                            play("palm", 12, "cp", 32, 0.92, 4)
                            play("pin", 14, 67, 34, 0.64)
                    elif j == bars - 1:
                        play("edge", 0, 86 if back else 79, 128, 0.8)
                        for i, n in ((10, 62), (13, 55), (15, 50)):
                            play("rubber", i, n, 41, 0.767)
                    else:
                        a = 5 if j < 4 else 4 if j < 8 else 3
                        z = 7 if j < 4 else 5 if j < 8 else 3
                        if back:
                            a, z = z, a
                        for i in range((-16 * j) % a, 16, a):
                            play(
                                "roll",
                                i,
                                (67, 62, 65, 63)[(j + i) % 4],
                                36,
                                0.66 + 0.005 * j,
                            )
                        for i in range((-16 * j + 1) % z, 16, z):
                            play(
                                "edge",
                                i,
                                (62, 67, 69, 70)[(i + j) % 4],
                                34,
                                0.57 + 0.004 * j,
                            )
                        if j >= 6:
                            for i in range(0, 16, 2 if j < 9 else 1):
                                play(
                                    "hand",
                                    i,
                                    ("mu", "bh", "sl", "o", "lo")[(i + j) % 5],
                                    17,
                                    0.32 + 0.024 * j,
                                )
                    if j == bars - 5:
                        play("draw", 0, (55, 62), B * 4 - 20, 0.88)
            if out and j >= 4:
                play("roll", 2, 67, 93, 0.63)
                play("edge", 7, 62, 117, 0.615)
                if j == 7:
                    play("bed", 8, 26, 113, 0.76)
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
            seed=19040 + len(tracks),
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

    lane("palm", "909", 2, 0.07, "hp cutoff=177")
    lane("hat", "909", 0, -0.14, "hp cutoff=2350", "lp cutoff=12700")
    lane("hand", "congas", -10, 0.27, "hp cutoff=132")
    sand = synth(
        "Dry silica and a short scrape.",
        [noise(), osc("pulse", -15, ratio=5.33, width=0.24)],
        ads(0.33, 64, 0, 4, 4),
        ["hp cutoff=4050", "lp cutoff=14300"],
    )
    lane("sand", sand, -6, 0.35)
    pin = synth(
        "The two valve hits, struck into the table.",
        [
            dict(type="modal", modes="glock", strike=0.45, bright=0.5, decay="66ms"),
            noise(-15, "pink"),
        ],
        ads(0.23, 85, 0, 22),
        ["hp cutoff=802", "lp cutoff=6740"],
    )
    lane("pin", pin, -8, -0.31, "reverb kind=room decay=.67s mix=.11")
    bed = synth(
        "Weight of the whole gather. Go slack at the end of each note.",
        [osc(), osc("triangle", -10, ratio=2.001), osc("square", -14, width=0.42)],
        ads(2, 229, 0.6, 26),
        ["lp cutoff=296"],
        dict(drop=ads(0.2, 69)),
        pitch=mod(0, ("env.drop", 1.3)),
        drive=0.22,
    )
    lane("bed", bed, -6, 0, duck(10, 118))
    rubber = synth(
        "The twist falls through a narrow notch before the glass relaxes.",
        [
            osc("pulse", -4, width=mod(0.35, ("env.w", -0.265))),
            osc("saw", -7, cents=-8),
            osc("triangle", -4, ratio=0.5),
        ],
        ads(2, 161, 0.34, 31),
        ["hp cutoff=92", tone("lp", mod(176, ("env.w", 3.35), ("vel", 0.65)), 1.85)],
        dict(w=ads(5, 163, 0.07, 34, 2.65), fall=ads(0.2, 55, 0, 9, 3.5)),
        pitch=mod(0, ("env.fall", 8.4)),
        drive=0.4,
    )
    lane("rubber", rubber, -8, 0.015, duck(8, 116))
    for k, rise, ratio, pan in [
        ("roll", -3.3, 1.992, -0.245),
        ("edge", 4.4, 3.026, 0.245),
    ]:
        rod = synth(
            "Curved pitch on an elastic rod. Each end pulls in the opposite direction.",
            [
                osc(name="mod", ratio=ratio, audible=False),
                osc(
                    pm=[
                        {
                            "from": "mod",
                            "depth": mod(0.21, ("env.pop", 3.1), ("vel", 0.46)),
                        }
                    ]
                ),
                osc("triangle", -8, ratio=1.004),
                osc("saw", -16, ratio=0.5),
            ],
            ads(1, 223, 0.12, 46, 2.44),
            [tone("lp", mod(1030, ("env.pop", 1.58)), 0.98)],
            dict(pop=ads(0.45, 118, 0.02, 18, 2.5), bend=ads(0.12, 79, 0, 29, 3.6)),
            pitch=mod(0, ("env.bend", rise)),
        )
        lane(
            k,
            rod,
            -11 if k == "roll" else -12,
            pan,
            "hp cutoff=176",
            "delay time=3/16 feedback=.28 mix=.2 ping_pong=true tone=2610",
            "reverb kind=plate decay=1.04s mix=.13",
        )
    foil = synth(
        "Two folds in a sheet of chrome.",
        [
            osc("saw", -8, cents=6),
            osc("pulse", -5, cents=-6, width=0.31),
            osc("triangle", -5, ratio=2),
        ],
        ads(101, 472, 0.37, 277),
        ["hp cutoff=159", tone("lp", mod(612, ("env.in", 1.79)))],
        {"in": ads(194, 581, 0.08)},
    )
    lane(
        "foil",
        foil,
        -14,
        0.02,
        "chorus mix=.37",
        "reverb kind=plate decay=2.6s mix=.24",
        duck(4, 152),
    )
    draw = synth(
        "Sliding the two ends of the rod apart.",
        [
            osc("saw", -8, semi=mod(0, ("env.pull", 12))),
            osc("saw", -9, semi=mod(12, ("env.pull", -12))),
            noise(-14, "pink"),
        ],
        ads(6410, 750, 0.64, 206),
        [tone("bp", mod(418, ("env.pull", 3.26)), 1.61)],
        dict(pull=ads(7200, 120, 0.99)),
    )
    lane(
        "draw",
        draw,
        -10,
        -0.04,
        "chorus mix=.37",
        "reverb kind=hall decay=1.57s mix=.19",
    )
    arc = synth(
        "A low curve straightens into a major sixth and hangs over the returning kick.",
        [
            osc("saw", -9, cents=6),
            osc("triangle", -4),
            osc("pulse", -7, ratio=2.01, width=0.32),
        ],
        ads(98, 319, 0.62, 92),
        ["hp cutoff=145", tone("lp", mod(580, ("env.r", 1.7)), 1.3)],
        dict(r=ads(3650, 110, 0.95)),
        pitch=mod(0, ("env.r", 9)),
    )
    lane(
        "arc",
        arc,
        -8,
        -0.1,
        "chorus mix=.25",
        "delay time=3/16 feedback=.21 mix=.23 tone=2200 ping_pong=true",
        duck(4, 156),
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
