"""Nothing Turns. A steel jaw, the intake of air between its teeth, a final stop."""

import json
import sys
from collections import defaultdict
from pathlib import Path

TEMPO = 164
S = 12
BAR = 16 * S
FORM = [
    ("bite", 4),
    ("teeth", 12),
    ("pursuit", 12),
    ("flight", 16),
    ("knife", 8),
    ("teeth2", 8),
    ("noair", 12),
    ("chain", 22),
    ("highwire", 12),
    ("flight2", 16),
    ("tear", 12),
    ("teeth3", 8),
    ("squeeze", 12),
    ("stop", 8),
]
# Absolute MIDI numbers keep shapes intact under the final octave leap.
C, DB, D, EB, E, F, GB, G, AB, A, BB, B = range(36, 48)
ROOT = (C, C, EB, AB - 12, G - 12, F - 12)
JAW = (0, 1, 4, 7, 9, 12)
WIDE = (F - 12, DB, AB - 12, EB)
# Don't let the tonic down until the last answer. The ninth on the Db
# is the same Eb as the bark in the first bar.
TUNE = (
    ((0, C + 36, 6), (7, EB + 36, 3), (11, F + 36, 5)),
    ((0, EB + 36, 7), (8, C + 36, 3), (12, AB + 24, 4)),
    ((0, BB + 24, 4), (5, C + 36, 4), (10, EB + 36, 5)),
    ((0, C + 36, 6), (7, BB + 24, 2), (10, G + 24, 2), (13, F + 24, 3)),
)


def pitch(n):
    if isinstance(n, str):
        return n
    if isinstance(n, tuple):
        return ",".join(map(pitch, n))
    return ["C", "Db", "D", "Eb", "E", "F", "Gb", "G", "Ab", "A", "Bb", "B"][
        n % 12
    ] + str(n // 12 - 1)


def encode(seq, end):
    pos = 0
    words = []
    for t, n, d, v, expr in sorted(seq):
        assert pos <= t < t + d <= end and 0 < v <= 1, (t, n, d, v, pos)
        if t > pos:
            words.append(f"R/{(t - pos) / 48:.9f}b")
        words.append(f"{pitch(n)}/{d / 48:.9f}b@{v:.3f}{expr}")
        pos = t + d
    if pos < end:
        words.append(f"R/{(end - pos) / 48:.9f}b")
    return " ".join(words)


def compose():
    lanes = defaultdict(list)
    pressure = []
    at = 0
    for part, size in FORM:
        jaw = part.startswith("teeth") or part == "bite"
        fast = part in ("pursuit", "tear")
        flight = part.startswith("flight")
        hush = part == "noair"
        chain = part == "chain"
        lead = part == "highwire"
        crush = part == "squeeze"
        end = part == "stop"
        for b in range(size):
            t = at
            at += BAR
            f = b % 4
            last = b == size - 1
            hand = []
            feet = set()
            load = (
                0.12 + 0.065 * b
                if hush
                else 0.21 + 0.035 * b
                if chain
                else (0.87, 0.37, 0.63, 0.95)[f]
            )
            pressure.append([f"{t / 48:g}b", load])

            def note(name, s, n, d, v=0.84, expr="", lag=0, t=t):
                start = s * S + lag
                duration = round(S * d) - 2 - lag
                assert 0 <= start < start + duration <= BAR + S * 2, (name, s, n, d)
                lanes[name].append((t + start, n, duration, v, expr))

            def hit(s, n, width=1, pm=0.94, v=0.91, hand=hand):
                hand.append((s, n, width, pm, v))

            def draw(s, n, d, v=0.83, up=7, note=note):
                # Rise in the spaces, not over an attack. The nonlinear reed
                # brightens as the pump draws, then cuts at the next pick.
                note(
                    "intake",
                    s,
                    n,
                    d,
                    v,
                    f"^air=0>0.16>0.49>1^pull={-up}>{-up * 0.6}>-1>0",
                )

            def sing(s, n, d, v=0.88, slide="0", note=note):
                note("arc", s, n, d, v, f"^bend={slide}^bloom=0.1>0.84>0.47>0.2")

            def motor(s, n, d=1, v=0.83, note=note):
                note("clutch", s, n + 12, d, v)

            if jaw:
                # Two closed strokes, a high retort, then three big descending
                # footholds. Leave the first five sixteenths entirely naked.
                for j, (s, n) in enumerate(zip(JAW, ROOT, strict=True)):
                    if f == 1 and j >= 3:
                        break
                    if f == 3 and last and j >= 3:
                        break
                    if part == "teeth2" and b < 4 and j in (0, 1, 2):
                        motor(s, n, 1 if j < 2 else 2, 0.94)
                        continue
                    if f == 2 and j == 5:
                        n = GB - 12
                    hit(
                        s,
                        n,
                        (1, 1, 2, 1, 2, 3)[j],
                        (0.96, 0.97, 0.11, 0.71, 0.47, 0.04)[j],
                        (1, 0.81, 0.99, 0.92, 0.95, 1)[j],
                    )
                if f == 1:
                    for j, s in enumerate(JAW[3:]):
                        motor(s, ROOT[3 + j], (1, 2, 3)[j], 0.92)
                    hit(15, F - 12, 1, 0.9, 0.83)
                if part != "bite" or b > 0:
                    draw(2, EB + 12, 2, 0.91)
                if f == 2:
                    draw(10, GB + 12, 2, 0.94, 12)
                    hit(15, F - 12, 1, 0.94, 0.82)
                if f == 3 and not last:
                    sing(6, B + 12, 9, 0.84, "0>0>1>1>1")
                if part == "teeth3" and f in (0, 2):
                    for s, n, d in TUNE[f]:
                        sing(s, n, d, 0.79)
            elif fast:
                # Run towards a gap on four. Second chase turns the engine
                # over to the other hand in alternating bars.
                n = (C, EB, DB, F - 12)[f]
                gallop = (0, 1, 3, 4, 5, 7, 8, 10, 11, 12, 14)
                for j, s in enumerate(gallop):
                    if (last or f == 3) and s >= 12:
                        break
                    root = n if s % 4 == 0 else (G - 12 if s == 7 else F - 12)
                    if part == "tear" and f % 2 and s >= 8:
                        motor(s, root)
                        continue
                    hit(
                        s,
                        root,
                        1,
                        0.49 if s % 4 == 0 else 0.94,
                        1 if s % 4 == 0 else 0.72 + 0.05 * (j % 3),
                    )
                if f == 3:
                    draw(12, C + 24, 4, 0.93, 12)
                if b >= 4 and f in (0, 2):
                    note("wire", 0, n + 24, 7, 0.8)
                    note("wire", 8, n + 31, 6, 0.75)
                if part == "tear":
                    sing(0, (F + 36, EB + 36, DB + 36, C + 36)[f], 7, 0.88, "0>0>0>-2")
                    sing(9, (C + 36, BB + 24, AB + 24, G + 24)[f], 5, 0.78)
            elif flight:
                n = WIDE[f]
                # The band can't hold the high note forever. On the repeat
                # let the clean strings and synth finish the line on their
                # own, count in with two dry hits, then bring the amps back.
                exposed = part == "flight2" and b < 4
                if exposed:
                    note("clean", 0, (n + 12, n + 19), 7, 0.82)
                    note("clean", 8, n + 24, 4, 0.7)
                    if f == 3:
                        note("toms", 13, "ft", 1, 0.76)
                        note("toms", 15, "ft2", 1, 0.96)
                else:
                    hit(0, n, 6, 0.02, 1)
                    if part == "flight" or b >= 8:
                        hit(6, n, 1)
                        hit(7, n, 1, 0.94, 0.74)
                    hit(8, n, 5, 0.04, 0.98)
                    if not last:
                        hit(14, C, 2, 0.62, 0.89)
                for j, (s, p, d) in enumerate(TUNE[f]):
                    # Only the final chorus resolves the fourth bar to F.
                    if f == 3 and j == 3 and part == "flight":
                        p = G + 24
                    if (b // 4) % 2 == 0:
                        sing(
                            s,
                            p,
                            d,
                            0.93 if j == 0 else 0.8,
                            "-2>0>0>0" if j == 0 else "0",
                        )
                    else:
                        note(
                            "solo", s, p, d, 0.93 if j == 0 else 0.8, "^pull=0>0>0.14>0"
                        )
                    if part == "flight2" and b >= 8:
                        note("wire", s, p - 12, d, 0.73)
                if exposed:
                    draw(12, n + 24, 4, 0.56, 7)
                    continue
                if f == 0 or (part == "flight2" and f == 2):
                    note("gong", 0, n, 9, 0.72)
                if (b // 4) % 2 == 1:
                    draw(11, n + 24, 3, 0.82, 5)
            elif part == "knife":
                # Answer the four huge beats of the refrain by keeping the
                # bottom string shut. Push the high notes back by a sixteenth.
                for q, n in enumerate(
                    (C, C, EB, DB) if f < 2 else (AB - 12, G - 12, F - 12, F - 12)
                ):
                    hit(4 * q, F - 12, 1, 0.96, 0.98)
                    if not (last and q > 1):
                        hit(4 * q + 1, n + 12, 2, 0.29, 0.92)
                    if q % 2 == 0:
                        motor(4 * q + 3, n, 1, 0.88)
                if f == 3:
                    note("swarf", 0, C + 12, 11, 0.75)
            elif hush:
                # One breath each, then the melody is only a shadow on the
                # bridge pickup. A whole beat of air before the first crash.
                if b < 4:
                    n = (C, EB, AB - 12, G - 12)[b]
                    note("clean", 0, (n + 12, n + 19), 6, 0.67)
                    note("clean", 9, n + 24, 4, 0.53)
                    draw(4, n + 12, 11, 0.64, 12)
                    if not b:
                        note("gong", 0, F - 12, 13, 0.64)
                elif b < 8:
                    for j, s in enumerate(JAW):
                        note(
                            "clean", s, ROOT[j] + 24, 1 if j < 2 else 2, 0.51 + 0.04 * f
                        )
                    note("wire", 0, (C + 24, EB + 24, AB + 12, G + 12)[f], 14, 0.62)
                elif not last:
                    for s in (0, 1, 4, 7, 9, 12)[: b - 6]:
                        motor(s, C if s < 2 else EB, 1, 0.92)
                    note("swarf", 0, F, 13, 0.55 + 0.12 * f)
                    for j in range(0, 16, 4 if b == 8 else 2):
                        note(
                            "toms",
                            j,
                            "ft" if j % 4 == 0 else "t2",
                            1,
                            0.48 + 0.08 * f + 0.014 * j,
                        )
                else:
                    hit(0, C, 1, 0.95, 1)
                    hit(1, C, 1, 0.95, 0.83)
                    draw(4, C + 12, 8, 0.99, 19)
            elif chain:
                # Eleven sixteenths close twice in twenty-two bars. Keep a
                # single snare on beat three. The accent migrates, not time.
                for s in range(16):
                    turn, k = divmod(b * 16 + s, 11)
                    if k == 0:
                        n = (F - 12, F - 12, AB - 12, G - 12)[turn % 4]
                        hit(s, n, 3, 0.09 if turn % 2 else 0.75, 1)
                        motor(s, n, 2, 0.92)
                    elif k == 4:
                        hit(s, C, 1, 0.95, 0.94)
                    elif k == 5 and b >= 11:
                        hit(s, C, 1, 0.95, 0.78)
                    elif k == 7:
                        hit(s, EB if turn % 2 else C, 2, 0.32, 0.98)
                    elif k == 9:
                        draw(s, C + 12, 2, 0.78, 5)
                if b in (4, 10, 15, 21):
                    note("gong", 0, F - 12, 8, 0.72)
                if b >= 11 and f in (0, 2):
                    note("wire", 0, C + 24 if f == 0 else B + 12, 11, 0.79)
                if b in (9, 10, 20, 21):
                    # Start turning the lead around under the old rhythm.
                    for j, s in enumerate((0, 4, 8, 12)):
                        sing(
                            s,
                            (C + 24, EB + 24, F + 24, G + 24)[
                                j if b in (9, 20) else 3 - j
                            ],
                            2,
                            0.74,
                        )
            elif lead:
                # Two bars apiece, then answer one another within the bar.
                n = (F - 12, AB - 12, DB, C)[f]
                hit(0, n, 4, 0.06, 1)
                hit(5, n)
                hit(6, n)
                hit(8, n, 5, 0.09, 0.98)
                for j, s in enumerate((0, 3, 5, 8, 10, 13)):
                    p = (
                        C + 36,
                        EB + 36,
                        F + 36,
                        G + 36,
                        F + 36,
                        EB + 36,
                        DB + 36,
                        BB + 24,
                    )[(j + 2 * f) % 8]
                    d = (3, 2, 3, 2, 3, 3)[j]
                    if (b < 8 and f < 2) or (b >= 8 and j % 2 == 0):
                        note(
                            "solo",
                            s,
                            p,
                            d,
                            0.94 if j % 2 == 0 else 0.79,
                            "^pull=0>0>1.88>2" if j == 5 else "",
                        )
                    else:
                        sing(s, p - 12, d, 0.93, "0>0>0>-5" if j == 5 else "0")
            elif crush:
                # Stretch the first half of the hook across the first bar,
                # and the falling three across the next. Air becomes a scream.
                if b % 2 == 0:
                    hit(0, C, 2, 0.92, 1)
                    hit(2, C, 2, 0.96, 0.85)
                    hit(8, EB, 5, 0.04, 1)
                    draw(4, EB + 12, 4, 0.88, 12)
                else:
                    hit(0, AB - 12, 3, 0.3, 1)
                    hit(4, G - 12, 3, 0.18, 0.97)
                    hit(8, F - 12, 5, 0.02, 1)
                    if not last:
                        draw(13, C + 12, 3, 0.88, 12)
                if b >= 4:
                    for j, s in enumerate((0, 4, 8, 12)):
                        if last and j >= 2:
                            break
                        motor(s, F - 12 if b % 2 else C, 1, 0.88)
                if b >= 8 and not last:
                    sing(0, (C + 36, B + 24, AB + 24)[f], 12, 0.86, "0>0>0>-1")
            elif end:
                # Read the opener's clamps backwards, including the semitone
                # above F. Knock a tooth out on each repeat. Wait. One last F.
                if last:
                    hit(0, F - 12, 2, 0.94, 1)
                elif b < 6:
                    count = min(4, 7 - b)
                    for j, (s, n) in enumerate(
                        zip(
                            (0, 5, 8, 10),
                            (F - 12, GB - 12, F - 12, F - 12),
                            strict=True,
                        )
                    ):
                        if j < count:
                            hit(s, n, 2, 0.91, 0.98 if not j else 0.91)
                    if b < 4:
                        # Four attempts to pull the brake, each deeper.
                        sing(
                            0,
                            B + 12,
                            12,
                            0.91,
                            ("0>0>-1", "0>0>-2", "0>-1>-4", "0>0>-1>-4>-6>-6")[b],
                        )
                    if not b:
                        note("gong", 0, F - 12, 7, 0.79)
                if b == 6:
                    continue
            for j, (s, n, d, pm, v) in enumerate(hand):
                wide = pm < 0.15
                for right, name in enumerate(("left", "right")):
                    stack = (n, n + 7) if wide else n
                    if wide and right and d >= 4:
                        stack = (n, n + 12)
                    expr = f"^pm={pm:.3f}^up={int(s % 2 == 1 and not wide)}"
                    note(
                        name,
                        s,
                        stack,
                        d,
                        v - 0.02 * right,
                        expr,
                        lag=right if s % 2 else 0,
                    )
                if not (part == "bite" and b == 0 and s < 7):
                    note("bass", s, n, d, v - 0.045)
                    if not (end and b >= 4 and not last):
                        feet.add(s)
                if (
                    wide
                    and not end
                    and not fast
                    and not chain
                    and not (part == "bite" and b == 0)
                ):
                    note("floor", s, n, d, 0.78)
            for s in sorted(feet):
                note("kick", s, "k", 1, 0.83 if s % 2 else 0.98)
            if hush or (end and b >= 4) or (part == "bite" and not b):
                continue
            quick = flight or fast or lead or part == "knife"
            boundary = last and (fast or jaw or crush or flight)
            for s in (4, 12) if quick else (8,):
                if not (boundary and s >= 12):
                    note("snare", s, "s", 1, 0.98, lag=1)
            if not quick and not end and f == 1:
                note("snare", 6, "g", 1, 0.39, lag=2)
            if crush and b in (3, 7):
                note("toms", 13, "t2", 1, 0.78)
                note("toms", 15, "ft", 1, 0.93)
            if not f and not end:
                note("crash", 0, "c" if b % 8 == 0 else "x", 2, 0.93)
            if part == "flight2" and b == 4:
                note("clang", 0, F, 3, 0.91)
            if f == 2 and jaw:
                note("crash", 9, "st", 1, 0.71)
            for s in range(0, 16, 2 if quick or jaw else 4):
                if (not s and not f) or (boundary and s >= 8):
                    continue
                cym = (
                    ("rd" if s % 4 == 0 else "rds")
                    if flight or lead
                    else ("x" if chain and s % 8 == 0 else "h2" if s % 4 == 0 else "h")
                )
                note("clock", s, cym, 1, 0.79 if s % 4 == 0 else 0.53)
            if last and (flight or fast or part == "knife" or lead):
                for j, s in enumerate((8, 10, 11, 13, 14, 15)):
                    note(
                        "toms",
                        s,
                        ("t1", "t1", "t2", "t3", "ft", "ft2")[j],
                        1,
                        0.74 + 0.044 * j,
                    )
            if jaw and f == 1:
                note("clang", 7, C + 12, 2, 0.84)
            if crush:
                note("clang", 8, F, 2, 0.93)
    return lanes, at, pressure


def mod(val, src, amount):
    return {"value": val, "mod": [{"src": src, "amount": amount}]}


def build():
    lanes, end, pressure = compose()
    tracks = []

    def track(name, patch, gain, pan=0, fx=(), **kw):
        spec = {
            "name": name,
            "patch": patch,
            "gain": f"{gain}dB",
            "pan": pan,
            "score": encode(lanes.pop(name), end),
            **kw,
        }
        if fx:
            spec["fx"] = list(fx)
        tracks.append(spec)

    left = {
        "extends": "m8-bkp-l fx.0.mix=0 fx.3.room=0 fx.6.mix=0 layers.0.pick=0.101 layers.0.pickup=0.079 fx.2.tight=125"
    }
    right = {
        "extends": "m8-mark-2 layers.0.pick=0.146 layers.0.pickup=0.102 fx.0.tight=99 fx.1.blend_file=jester/big-bubba fx.1.blend=0.26"
    }
    contour = ["hp cutoff=78", "filter kind=peak cutoff=345 q=1.06 gain=-3.8dB"]
    track("left", left, 4.95, -0.91, contour, seed=123)
    track("right", right, 5.05, 0.91, contour, seed=43)
    track("bass", "ct-bass-2", 1.8, fx=["hp cutoff=40", "lp cutoff=2900"])
    for name, gain, pan in [
        ("kick", 4, 0),
        ("snare", 2.2, -0.015),
        ("clock", -2, 0.2),
        ("crash", 1, -0.32),
        ("toms", -2.5, 0.06),
    ]:
        track(name, "metal-kit-phys", gain, pan, out="room")
    track("clang", "edrum-metalperc", -7, -0.2, ["hp cutoff=330", "lp cutoff=5700"])
    # Inhale: amplitude, spectral centroid and pitch climb together. Use the
    # same reed for the quick catch and for the exposed climb.
    intake = {
        "about": "Vacuum between strokes. Opening a Chebyshev reed into a phase bank.",
        "synth": {
            "layers": [
                {
                    "type": "shaper",
                    "shaper": {
                        "harmonics": [
                            1,
                            0.64,
                            0.72,
                            0.29,
                            0.43,
                            0.38,
                            0.2,
                            0.33,
                            0.16,
                            0.17,
                        ],
                        "index": mod(0.18, "expr.air", 0.81),
                    },
                    "level": mod("-23dB", "expr.air", 24),
                },
                {"wave": "saw", "ratio": 0.503, "level": mod("-28dB", "expr.air", 21)},
                {"type": "noise", "level": mod("-58dB", "expr.air", 39)},
            ],
            "amp": "3ms 0 1 12ms",
            "pitch": mod(0, "expr.pull", 1),
            "filters": [{"kind": "lp", "cutoff": mod(540, "expr.air", 3.4), "q": 1.17}],
        },
    }
    track(
        "intake",
        intake,
        0,
        -0.04,
        [
            {
                "type": "phasebank",
                "kind": "smallstone",
                "rate": 0.3,
                "depth": 0.86,
                "color": 0.81,
                "center": 0.52,
                "spread": 0.72,
                "mix": 0.65,
            },
            {"type": "gain", "gain": mod("-3dB", "auto.pressure", 4)},
            "hp cutoff=125",
            "lp cutoff=6500",
        ],
        auto={"pressure": {"points": pressure}},
    )
    arc = {
        "about": "Serrated upper melody. Expand a stopped spectrum into partials as the note settles.",
        "synth": {
            "layers": [
                {
                    "type": "resynth",
                    "resynth": {
                        "kind": "neuron",
                        "morph": mod(0.12, "expr.bloom", 0.8),
                        "formant": 0.56,
                        "stretch": 0.26,
                        "harmonics": 0.83,
                        "unvoiced": 0.1,
                        "spread": 0.71,
                    },
                },
                "saw ratio=0.5 level=-9dB",
                "sine ratio=1.004 level=-7dB",
            ],
            "pitch": mod(0, "expr.bend", 1),
            "amp": "6ms 285ms 0.78 69ms",
        },
    }
    track(
        "arc",
        arc,
        -10,
        0.08,
        [
            "hp cutoff=206",
            "lp cutoff=6100",
            "plate kind=lex224 decay=0.4 damp=0.55 mix=0.13",
        ],
    )
    track(
        "floor",
        {
            "synth": {
                "layers": ["sine", "sine ratio=2 level=-12dB"],
                "amp": "4ms 110ms 0.52 30ms",
            }
        },
        -11,
        fx=[
            {
                "type": "pump",
                "on": "kick",
                "depth": "-4dB",
                "attack": "1ms",
                "release": "78ms",
            }
        ],
    )
    clutch = {
        "synth": {
            "layers": [
                {
                    "type": "buchla",
                    "buchla": {
                        "kind": "easel",
                        "fold": 0.76,
                        "index": 0.52,
                        "decay": 0.42,
                        "ratio": 2,
                        "symmetry": 0.29,
                        "resonance": 0.56,
                        "ping": 0.51,
                    },
                }
            ],
            "amp": "2ms 80ms 0.71 23ms",
        }
    }
    track(
        "clutch",
        clutch,
        -7,
        0.02,
        ["hp cutoff=110", "crush bits=10 rate=17000 mix=0.33", "lp cutoff=4550"],
    )
    track("swarf", "noinput-matrix", -6, -0.19, ["hp cutoff=360", "lp cutoff=3500"])
    track("wire", "tapstick-sustainer", -9.5, 0.19, ["hp cutoff=265", "lp cutoff=4600"])
    track("clean", "m8-clean-2", -2, -0.12, ["hp cutoff=177", "lp cutoff=6400"])
    solo = {
        "extends": "m8-gojira layers.0.pick=0.189 layers.0.pickup=0.22 fx.0.gain=0.65",
        "synth": {
            "pitch": {
                "value": 0,
                "mod": [
                    {"src": "expr.pull", "amount": 1},
                    {"src": "lfo.vib", "amount": 0.22},
                ],
            }
        },
    }
    track(
        "solo",
        solo,
        -1.5,
        -0.09,
        ["hp cutoff=270", "lp cutoff=5700", "delay time=3/16 feedback=0.19 mix=0.16"],
    )
    track("gong", "modal-gong", -8, 0.04, ["hp cutoff=155", "lp cutoff=4800"])
    assert not lanes
    return {
        "meta": {
            "artist": "chirpers",
            "album": "Rated for Violence",
            "year": 2026,
            "title": "Nothing Turns",
            "track": 8,
        },
        "about": "Two bites, a high bark and three falling blows. The machine breathes in the gaps. End by unwinding the opening track.",
        "event_stable": True,
        "tempo": TEMPO,
        "tail": "4s",
        "ceiling": "-1.1dB",
        "tracks": tracks,
        "buses": {
            "room": {
                "fx": [
                    "hp cutoff=29",
                    "compressor threshold=-17dB ratio=2.8 attack=13ms release=81ms makeup=2dB",
                    "reverb kind=room decay=0.43s mix=0.09 predelay=9ms",
                ]
            }
        },
        "master": {
            "fx": [
                "hp cutoff=28",
                "filter kind=peak cutoff=350 q=1.2 gain=-2.8dB",
                "compressor threshold=-13dB ratio=1.7 attack=19ms release=90ms makeup=2dB",
                "gain gain=7.8dB",
                "limiter ceiling=-1.3dB release=110ms",
            ]
        },
    }


if __name__ == "__main__":
    path = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).resolve().parents[3] / "songs/chirpers17-t8.yaml"
    )
    path.write_text(json.dumps(build(), indent=2) + "\n")
