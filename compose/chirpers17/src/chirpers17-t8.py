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
                # Keep the wide stacks and the foot intact. Stop the
                # guitars and motor together before the high pickups.
                if (
                    94 <= t // BAR < 96
                    and s in (0, 8)
                    and name
                    in (
                        "left",
                        "right",
                        "bass",
                        "floor",
                        "rotor",
                        "piston",
                        "tow",
                        "tug",
                    )
                ):
                    # Release the right downbeat one tick earlier. Its
                    # off-grid reply then starts on the same clock as before.
                    d = min(
                        d,
                        2.25
                        if name == "right" and s == 0
                        else 2.33
                        if s == 0
                        else 1.49,
                    )
                # Clip the Db and C to two short punches. Let each
                # three-note figure lean through the space they leave.
                if (
                    96 <= t // BAR < 98
                    and s in (0, 8)
                    and name
                    in (
                        "left",
                        "right",
                        "bass",
                        "floor",
                        "rotor",
                        "piston",
                        "tow",
                        "tug",
                    )
                ):
                    # Keep more weight in the centre than at the sides.
                    if name in ("bass", "piston", "rotor"):
                        d = min(d, 2.08 if s == 0 else 1.36)
                    else:
                        d = min(d, 1.78 if s == 0 else 1.19)
                duration = round(S * d) - 2 - lag
                assert 0 <= start < start + duration <= BAR + S * 2, (name, s, n, d)
                lanes[name].append((t + start, n, duration, v, expr))

            # Break the clean octave call in half. Give its bend to the low
            # strings, then let the strings remember it on the high wire.
            burr_bar = t // BAR
            burr_hits = {
                88: [(10, G - 12, 1.21), (12, G, 3.11)],
                89: [(10, AB - 12, 1.21), (12, F - 12, 2.88)],
                100: [
                    (8, AB - 12, 0.97),
                    (9, G - 12, 0.93),
                    (10, F - 12, 1.22),
                    (13, F - 12, 2.2),
                ],
                101: [
                    (0, AB - 12, 0.94),
                    (1, G - 12, 0.91),
                    (2, F - 12, 1.18),
                    (8, C, 1.08),
                    (10, EB, 1.26),
                    (13, F, 2.67),
                ],
                102: [(3, EB, 1), (8, G - 12, 1.25), (13, EB, 2.29)],
                103: [(3, G - 12, 1), (8, EB, 1.16)],
            }.get(burr_bar, ())
            for bs, bn, bd in burr_hits:
                broad = bd > 2
                bcurve = (
                    (
                        "-7.6>-3.5>-.09>.16>0"
                        if burr_bar < 90
                        else ".73>.23>0>-.24>-4.73"
                    )
                    if broad
                    else ".54>0>-.14"
                )
                if burr_bar == 89 and broad:
                    bcurve = "5.6>2.7>.22>-.48>-1.21"
                elif burr_bar == 101 and broad:
                    bcurve = "-.6>.05>.47>.11>.27"
                if burr_bar in (88, 89, 101, 102, 103) and (burr_bar < 90 or bs >= 8):
                    note("needlepoint", bs, bn + 12, bd, 0.96, "^rip=" + bcurve, 1)
                for bside, bamp in enumerate(("burrL", "burrR")):
                    note(
                        bamp,
                        bs,
                        (bn, bn + 7) if broad else bn,
                        bd,
                        0.99 - 0.04 * bside,
                        f"^rip={bcurve}^up={int(bs in (1, 9, 10))}",
                        bside,
                    )
                note("wedge", bs, bn, bd, 0.98, "^rip=" + bcurve)
                note(
                    "mangler",
                    bs,
                    bn,
                    bd,
                    0.96,
                    "^rip="
                    + bcurve
                    + (
                        "^raspout=.06>.33>.97>.74>.13"
                        if broad
                        else "^raspout=.89>.43>.12"
                    ),
                )
                note("rivet", bs, "k", 0.86, 0.94)
                if broad:
                    note("spatter", bs, "D3", bd, 0.93, "^sand=.13>.76>.27>.96>.13", 3)
            if burr_hits:
                for bs in (8,) if burr_bar < 90 else (4, 12):
                    note("crownshot", bs, "s", 1, 0.94, lag=1)
            last_motor = crush and b in (8, 9, 10)
            if (part == "flight" and b in (1, 2)) or last_motor:
                # Two low punches under each high scratch. The motor
                # answers after the snare, without covering the pickup.
                # At the last three calls bring the two-note pickup
                # back under the siren: C, Ab, C. Reverse the last pair.
                foot_root = (
                    (C if b != 9 else AB - 12)
                    if last_motor
                    else DB
                    if b == 1
                    else AB - 12
                )
                for mark in (0, 2):
                    if last_motor and b == 8 and mark == 0:
                        continue  # let the original downbeat take the first jab
                    shove = ".61>.02>-.23" if not mark else ".27>0>-.1"
                    for offset_pan, blade_name in enumerate(("rivetL", "rivetR")):
                        note(
                            blade_name,
                            mark,
                            (foot_root, foot_root + 7) if not mark else foot_root,
                            1.57 if not mark else 1.27,
                            0.98 - 0.04 * offset_pan,
                            f"^pm={0.42 if not mark else 0.81}^up={int(mark == 2)}^forgefall={shove}",
                            lag=offset_pan,
                        )
                    note(
                        "plunger",
                        mark,
                        foot_root,
                        1.83 if not mark else 1.51,
                        0.94,
                        "^forgefall=" + shove,
                    )
                    note("ironfoot", mark, "k", 0.95, 0.94 if not mark else 0.83)
                    note(
                        "razor",
                        mark,
                        foot_root + 12,
                        0.8,
                        0.88,
                        "^forgefall=" + shove,
                        lag=1,
                    )
                # Two dry pick strokes interrupt the bend on the way back
                # to the scratch. Fall an octave so the second one bites.
                for click_at, jump_by in (
                    ((6, 0), (7, 12)) if last_motor and b == 10 else ((6, 12), (7, 0))
                ):
                    for snap_side, pick_voice in enumerate(("rivetL", "rivetR")):
                        note(
                            pick_voice,
                            click_at,
                            foot_root + jump_by,
                            0.74,
                            (1 if last_motor and b == 10 and click_at == 7 else 0.91)
                            - 0.03 * snap_side,
                            f"^pm=.91^up={int(click_at == 7)}^forgefall=.27>0>-.09",
                            lag=snap_side,
                        )
                    note(
                        "razor",
                        click_at,
                        foot_root + jump_by + 12,
                        0.84 if last_motor and b == 10 and click_at == 7 else 0.63,
                        1 if last_motor and b == 10 and click_at == 7 else 0.93,
                        "^forgefall=.23>0>-.12",
                    )
                note("ironfoot", 6, "k", 0.72, 0.8)
                note("ironfoot", 7, "k", 0.76, 0.92)
                for growl_voice in ("capstan", "turbine"):
                    note(
                        growl_voice,
                        5,
                        foot_root,
                        1.12 if last_motor else 1.44,
                        0.97,
                        "^forgefall=5>2.1>.18>0>-.18^thresh=.92>.76>.31>.16"
                        if b in (1, 8, 10)
                        else "^forgefall=-2>-.07>.13>0>.14^thresh=.17>.56>.93>.38",
                        lag=1 if last_motor else 5,
                    )
            if part == "knife" and b in (2, 3):
                # Drop into the low string. Only kick the first of each
                # pair. Leave the round scratch and the snare uncut.
                for j, s in enumerate((8, 10) if b == 2 else (0, 2)):
                    root = F - 12 if not j or b == 2 else GB - 12
                    width_low = 1.84 if not j else 0.73
                    bend_low = ".32>0>-.09" if not j else ".62>0>-.47"
                    for side, name in enumerate(("axeL", "axeR")):
                        note(
                            name,
                            s,
                            root if j else (root, root + 7),
                            width_low,
                            (0.99 if not j else 0.67) - 0.03 * side,
                            f"^pm={0.96 if j else 0.32}^up={j ^ side}^shiver={bend_low}",
                            lag=side,
                        )
                    note(
                        "skid",
                        s,
                        root,
                        width_low if not j else 1.08,
                        0.93 if not j else 0.88,
                        "^shiver=" + bend_low,
                    )
                    if not j:
                        note("hardkick", s, "k", 0.83, 0.79)
                        for lag_low, name in enumerate(("edge", "flare", "ringwire")):
                            note(
                                name,
                                s,
                                root + 12,
                                1.36,
                                0.86 - 0.021 * lag_low,
                                "^shiver=10>2>0>-.4^tint=.82>.4>.11"
                                if b == 2
                                else "^shiver=-.7>0>1>.97^tint=.1>.41>.87",
                                lag=lag_low,
                            )
            if crush and b in (6, 7, 8):
                # Two low picks after the rising buzz. The pedal
                # alone keeps four under the first snare. Next time
                # the jaw drags open against the falling three.
                if b == 6:
                    for j, s in enumerate((0, 2)):
                        tug = ".19>0>-.05" if not j else "-.72>0>.21>-.23"
                        for side, amp in enumerate(("barL", "barR")):
                            note(
                                amp,
                                s,
                                C if not j else (C, G),
                                1.18 if not j else 1.6,
                                1,
                                f"^pm={0.94 if not j else 0.68}^up={j}^yank={tug}",
                                lag=side,
                            )
                        note(
                            "rootC",
                            s,
                            C - 12,
                            1.46 if not j else 2.12,
                            0.99,
                            "^yank=" + tug,
                        )
                        note(
                            "stampede",
                            s,
                            C,
                            1.1,
                            0.99,
                            "^yank=" + tug + "^gravel=.88>.49>.1",
                        )
                    for s in (4, 8, 12):
                        note(
                            "rootC",
                            s,
                            C - 12,
                            0.63 if s == 12 else 1.07,
                            0.54 if s == 12 else 0.81,
                            "^yank=.2>0>-.67",
                        )
                if b == 7:
                    for j, (s, key) in enumerate(
                        ((0, AB - 12), (4, G - 12), (8, F - 12))
                    ):
                        for side, amp in enumerate(("barL", "barR")):
                            note(
                                amp,
                                s,
                                (key, key + 12),
                                1.5 if not j else 2.16,
                                0.98,
                                f"^pm={0.82 if not j else 0.31}^up={side}^yank=.26>0>-.51",
                                lag=side,
                            )
                        note("rootC", s, key, 2.14, 0.98, "^yank=.22>0>-.48")
                        note(
                            "stampede",
                            s,
                            key + 12,
                            1.6,
                            0.95,
                            "^gravel=.34>.98>.12^yank=.32>0>-1",
                        )
                    for j, (s, key) in enumerate(((1, C), (2, C), (6, EB))):
                        note(
                            "torch",
                            s,
                            key + 12,
                            0.78 if j < 2 else 1.41,
                            0.96,
                            "^pm=.43^yank=-.69>0>.17",
                        )
                        note(
                            "wiretap",
                            s,
                            key + 24,
                            0.85 if j < 2 else 1.47,
                            0.93,
                            "^yank=-.34>0>.09^gravel=.96>.18",
                            lag=1,
                        )
                if b < 8:
                    for s in (0, 4, 8, 12):
                        note("pitkick", s, "k", 1.28, 1, lag=int(s == 8))
                    note("throat", 8, "s", 1.67, 0.99, lag=1)
                if b == 8:
                    # Catch the first high call with the opening C
                    # and let the other two calls through by themselves.
                    note("rootC", 0, C - 12, 1.68, 0.91, "^yank=.2>0>-.31")
                    note("pitkick", 0, "k", 1, 0.98)
            if part == "flight" and 4 <= b < 12:
                # Keep four under the dive. The jaws close around the
                # rising lead. The sixth tooth hangs over the backbeat.
                if b < 8:
                    for j, s in enumerate(JAW):
                        root = WIDE[f]
                        key = (
                            root,
                            root,
                            EB if f != 1 else DB,
                            AB - 12,
                            G - 12,
                            F - 12 if not f else root,
                        )[j]
                        bite = (0.84, 1.44, 1.3, 1.05, 1.45, 2.31)[j]
                        lean = "1.3>.15>0>-.41>-1" if j == 5 else ".64>.1>0>-.22"
                        for side, amp in enumerate(("wingL", "wingR")):
                            pair = key if j in (0, 1, 3, 4) else (key, key + 7)
                            note(
                                amp,
                                s,
                                pair,
                                bite,
                                0.99,
                                f"^pm={0.26 if j in (2, 5) else 0.94}^up={(side + j) % 2}^lean={lean}",
                                side,
                            )
                        note(
                            "servo",
                            s,
                            key,
                            bite,
                            0.94,
                            "^lean=" + lean + "^roughen=.77>.21>.56>.12",
                            1,
                        )
                        note("bed", s, key, bite, 0.94)
                        note("tin", s, "ft" if j % 2 else "t1", 0.79, 0.73, lag=2)
                elif b >= 9:
                    # The second twang rings twice as long as the old echo.
                    for j, s in enumerate((0, 8)):
                        key = ((EB + 36, C + 36), (BB + 24, EB + 36), (C + 36, G + 24))[
                            b - 9
                        ][j]
                        note(
                            "clear",
                            s,
                            (key - 12, key),
                            6.25 if not j else 7.16,
                            0.76 if b == 9 else 0.99,
                            "^up=" + str(j),
                        )
                        note(
                            "icepick",
                            s,
                            key,
                            6.88 if not j else 7.31,
                            0.72 if b == 9 else 0.93,
                            "^lean=-.12>0>0>.07>0^roughen="
                            + (".12>.25>.41>.16" if b == 9 else ".91>.12>.53>.16"),
                            1,
                        )
                    for s in (4, 12):
                        note("tin", s, "rs", 0.88, 0.78, lag=1)
                if b != 8:
                    for s in (0, 4, 8, 12):
                        note(
                            "legs",
                            s,
                            "k",
                            1.05,
                            0.99 if s % 8 == 0 else 0.83,
                            lag=1 if s % 8 else 0,
                        )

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

            def tooth(s, n, d=1, v=0.87, wind=False, note=note):
                # Each long tooth winds up through an octave. The sprung
                # pawl at the end is two dry notes, not a delay repeat.
                edge = ".18>.37>.84>1>.42" if wind else ".99>.67>.16"
                wheel = "-12>-7>-2>0>0" if wind else ".27>0>0"
                note("ratchet", s, n, d, v, f"^edge={edge}^wheel={wheel}")

            def glass(s, n, d=2, v=0.9, note=note):
                # No delay repeats. Let the second hand choose which
                # attack to catch and which one to leave hanging.
                note("glass", s, n, d, v, f"^up={s % 2}^pm={0.08 if d >= 2 else 0.44}")

            # On the repeat, let the boot finish the phrase. The two
            # low chops answer across the snare, not on top of it.
            bare_jaw = part == "teeth3" and b in (4, 5)
            if bare_jaw and b == 4:
                hit(0, C, 1, 0.97, 1)
                hit(1, C, 0.84, 0.83, 0.86)
                draw(2, EB + 12, 1.68, 0.89)
                hit(4, EB, 1.23, 0.08, 1)
                feet.update((6, 7, 8, 12))
                hit(9, AB - 12, 1.47, 0.39, 1)
                hit(13, F - 12, 1.61, 0.22, 1)
                sing(0, C + 36, 4.4, 0.79)
            elif jaw:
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
                        width = 0.5 if part == "teeth3" and j == 1 else (1, 2, 3)[j]
                        motor(s, ROOT[3 + j], width, 0.92)
                    if part == "teeth3":
                        # The two answers from the first chase drop two
                        # octaves. Bring the floor back under their low F.
                        if b == 1:
                            note("flick", 10, (G + 12, G + 24), 0.5, 1, "^pull=.13>0>0")
                        else:
                            note("snap", 10, AB + 12, 0.5, 0.94)
                        note("snap", 11, G + 12, 0.58, 0.94)
                        hit(12, F - 12, 2, 0.49, 0.94)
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
            elif part == "tear" and b >= 4:
                # Twice round the wheel. C - Eb F / Ab G F. First the pawl
                # and the guitars trade halves; then they swap phrases.
                # Keep the foot on all four corners until the cut.
                reverse = b >= 8
                # Second pass: catch the upper three with a low Ab.
                # One held hammer, a clipped double, then the jaw takes
                # over at half speed. Keep the foot counting quarters.
                if 8 <= b <= 10:
                    hammer = (
                        ((8, AB - 12, 2.66), (11, G - 12, 0.79), (14, F - 12, 1.74)),
                        (
                            (0, C, 1.74),
                            (2, C, 0.91),
                            (4, EB, 1.64),
                            (7, AB - 12, 1.74),
                            (9, G - 12, 0.84),
                            (12, F - 12, 2.6),
                        ),
                        (
                            (0, AB - 12, 3.37),
                            (4, AB - 12, 0.94),
                            (5, AB - 12, 1.68),
                            (8, G - 12, 2.45),
                            (11, F - 12, 0.86),
                            (14, C, 1.66),
                        ),
                    )[b - 8]
                    for j, (s, key, dur) in enumerate(hammer):
                        broad = dur > 2
                        bite = ".81>.23>0>-.07>-.4" if broad else ".16>0>-.2"
                        for side, name in enumerate(("pressL", "pressR")):
                            if b == 8:
                                continue
                            shape = (key, key + (12 if side else 7)) if broad else key
                            note(
                                name,
                                s,
                                shape,
                                dur,
                                1 - 0.033 * side if broad else 0.94 - 0.04 * side,
                                f"^pm={0.08 if broad else 0.78}^up={(j + side) % 2}^teardown={bite}",
                                lag=2 * side,
                            )
                        note(
                            "socket",
                            s,
                            key,
                            min(1.86, dur),
                            0.98 if broad else 0.91,
                            f"^teardown={bite}",
                        )
                        note(
                            "notch",
                            s,
                            key,
                            dur,
                            0.96 if broad else 0.85,
                            f"^teardown={bite}^jawbone="
                            + (".14>.46>.93>.86>.21" if broad else ".96>.37>.17"),
                        )
                    for s, key in (
                        ((10, AB + 24), (13, G + 24)),
                        ((3, C + 36), (6, EB + 36), (10, AB + 24), (15, F + 24)),
                        ((3, AB + 24), (7, G + 24), (10, F + 24), (13, C + 36)),
                    )[b - 8]:
                        note("strike", s, key, 0.86, 0.96, "^chip=.97>.6>.21")
                        note("spurion", s, key - 12, 0.77, 0.87, "^chip=.93>.17", lag=1)
                    for s in sorted(
                        {s for s, _, _ in hammer}
                        | set(range(8 if b == 8 else 0, 16, 4))
                    ):
                        note("stamp", s, "k", 0.91, 0.99 if s % 4 == 0 else 0.82)
                    for s in (12,) if b == 8 else (4, 12):
                        note("stave", s, "s", 2, 0.96, lag=1)
                for q in range(4):
                    if f == 3 and q == 3:
                        break
                    n = (C, EB, DB, F - 12)[f] if q in (0, 2) else F - 12
                    hit(q * 4, n, 1, 0.82 if q % 2 else 0.38, 0.99)
                    # A short pair on one and three. In the second lap
                    # swing the pickup to the far side of the backbeat.
                    if q in (0, 2) and not (f == 3 and q == 2):
                        hit(q * 4 + (2 if reverse else 1), F - 12, 1, 0.97, 0.8)
                    if reverse and q == 1:
                        hit(5, F - 12, 1, 0.89, 0.87)
                    if f == 1 and q == 3:
                        hit(13, C, 1, 0.84, 0.84)
                        hit(15, C, 1, 0.92, 0.91)
                for j, s in enumerate((0, 3, 6, 8, 11, 14)):
                    if f == 3 and s >= 8:
                        break
                    n = (C, EB, F, AB, G, F)[j]
                    # The same notes in each lap, opposite hands.
                    if (j < 3) != reverse:
                        tooth(
                            s,
                            n + 24,
                            2 if j % 3 == 2 else 3,
                            0.96 if not j % 3 else 0.88,
                            not j % 3,
                        )
                    else:
                        note(
                            "solo",
                            s,
                            n + 36,
                            2,
                            0.95 if j % 3 == 0 else 0.82,
                            "^pull=0>0>-.11",
                        )
                if f == 3:
                    if not last:
                        for s in (9, 10, 11):
                            hit(s, F - 12, 1, 0.97, 0.74 + 0.07 * (s - 9))
                        draw(12, C + 24, 4, 0.94, 12)
                    else:
                        # Kill the last two strokes. One rising turn, one
                        # empty beat; hit the pair of Cs again.
                        tooth(8, C + 36, 4, 1, True)
                elif f == 2:
                    for s in (7, 15):
                        hit(s, G - 12 if s == 7 else F - 12, 1, 0.92, 0.86)
            elif part == "pursuit" and f != 3:
                # First jaw, second jaw. Each time round take one more
                # of the strokes away from the strings.
                lap = b // 4
                feet.update((0, 4, 8, 12))

                # Between the two octave sweeps pass the high G
                # across the kit. Let the reed keep the low answer.
                if lap == 1:
                    for j, s in enumerate((10, 11)):
                        n = (AB if f == 1 and j == 0 else G) + 36
                        if (f == 0 and j == 0) or (f == 2 and j == 1):
                            note(
                                "flick",
                                s,
                                (n, n - 12) if f == 0 else n,
                                0.5 if j == 0 else 0.58,
                                1 if j == 0 else 0.84,
                                "^pull=.13>0>0",
                            )
                        else:
                            note("snap", s, n, 0.5 if j == 0 else 0.58, 0.94)

                def ring(s, n, v=0.95, note=note, lap=lap):
                    note("clang", s, n + 12, 0.58 if s == 9 and lap == 1 else 1, v)

                def spit(s, n, note=note):
                    # Tongue the reed instead of winding up from below.
                    note(
                        "tongue",
                        s,
                        n + 24,
                        1,
                        0.99,
                        "^air=1>.92>.66>.1^pull=.45>0>0",
                    )

                if f == 0:
                    for s, n in zip(JAW[:3], ROOT[:3], strict=True):
                        hit(s, n, 1, 0.31 if s == 4 else 0.96, 0.85 if s == 1 else 1)
                    hit(5, F - 12, 1, 0.96, 0.81)
                    for s, n in zip((8, 9, 12), ROOT[:3], strict=True):
                        ring(s, n)
                    if lap:
                        hit(14, F - 12, 1, 0.9, 0.89)
                        hit(15, F - 12, 1, 0.95, 0.8)
                elif f == 1:
                    # Low C C Eb again, with three descending answers.
                    for j, (s, n) in enumerate(zip(JAW, ROOT, strict=True)):
                        if j < 3:
                            if lap == 2 and j < 2:
                                ring(s, n)
                            else:
                                hit(s, n, 1, 0.89 if j < 2 else 0.38, 0.97)
                        else:
                            spit(s, n)
                    hit(14, F - 12, 1, 0.94, 0.93)
                else:
                    # Bring the metal answer forward half a bar;
                    # the reed gets the other half on the last lap.
                    for j, (s, n) in enumerate(zip(JAW, ROOT, strict=True)):
                        if j < 3:
                            ring(s, n, 1 if s else 0.85)
                            if s == 1:
                                hit(1, C, 1, 0.86, 0.95)
                        elif j - 3 < 2 - lap:
                            hit(s, n, 1, 0.73, 0.96)
                        else:
                            spit(s, n)
                    if not lap:
                        hit(14, F - 12, 1, 0.93, 0.94)
                    else:
                        hit(14, C, 1, 0.95, 0.9)
                        hit(15, C, 1, 0.95, 0.79)
            elif fast:
                if part == "tear" and b == 3:
                    # First crack in the run. A long flat-six and a
                    # choked repeat leave the high pair room to start.
                    for s, key, dur in (
                        (0, AB - 12, 2.86),
                        (4, AB - 12, 1.32),
                        (7, G - 12, 0.87),
                    ):
                        for side, name in enumerate(("pressL", "pressR")):
                            note(
                                name,
                                s,
                                (key, key + (12 if side else 7)) if not s else key,
                                dur,
                                0.98 - side * 0.04,
                                "^pm=.21^teardown=.71>.08>0>-.33",
                                lag=side,
                            )
                        note(
                            "notch",
                            s,
                            key,
                            dur,
                            0.93,
                            "^teardown=.42>0>-.25^jawbone=.23>.82>.96>.47>.16",
                        )
                        note(
                            "socket", s, key, min(2, dur), 0.97, "^teardown=.21>0>-.06"
                        )
                        note("stamp", s, "k", 0.84, 0.96)
                    for s, key in ((3, AB + 24), (6, G + 24)):
                        note("strike", s, key, 0.83, 0.99, "^chip=.92>.42>.14")
                        note("spurion", s, key - 12, 0.76, 0.88, "^chip=.97>.27", lag=1)
                    note("stave", 4, "s", 2, 0.92, lag=1)
                # Run towards a gap on four. Second chase turns the engine
                # over to the other hand in alternating bars.
                n = (C, EB, DB, F - 12)[f]
                # Choke the pickup an eighth of a beat early. Leave
                # room between the two fists on the snare.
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
                        0.5 if part == "pursuit" and s in (3, 11) else 1,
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
            elif part == "flight" and b >= 8:
                # Compress the answer, not the call. Sing the full line
                # over the low stabs. The clean guitar gets just half
                # a bar to catch up, one octave underneath.
                n = WIDE[f]
                hit(0, n, 1.25, 0.03, 1)
                hit(4, n, 1, 0.1, 1)
                hit(6, n, 0.65 if f == 3 else 1, 0.92, 0.86)
                hit(8, n, 1.25, 0.03, 1)
                if not last:
                    hit(12, C, 1, 0.54, 1)
                if b >= 12:
                    draw(11, n + 24, 3, 0.82, 5)
                for j, (s, p, d) in enumerate(TUNE[f]):
                    if j == 3:
                        p = G + 24
                    if b < 12:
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
                    note(
                        "answer",
                        (8, 10, 14, 15)[j],
                        p - 12,
                        0.65 if j == 2 and f == 3 else 1,
                        0.98 if j != 1 else 0.89,
                    )
                if not f:
                    note("gong", 0, n, 9, 0.72)
            elif flight:
                n = WIDE[f]
                # The band can't hold the high note forever. On the repeat
                # let the clean strings and synth finish the line on their
                # own, count in with two dry hits, then bring the amps back.
                exposed = part == "flight2" and b < 4
                if exposed:
                    note("clean", 0, (n + 12, n + 19), 5, 0.78)
                    # Bend the second pickup twice as far as the first.
                    # The high arc holds Eb; the low amp and sync pulse
                    # rise through it, then pull the last C down to Bb.
                    if f < 2:
                        dog_leg = (
                            (
                                (0, F - 12, 1.14),
                                (2, BB - 12, 0.54),
                                (3, C, 0.43),
                                (7, EB, 0.45),
                                (8, AB - 12, 1.26),
                            )
                            if not f
                            else (
                                (2, AB - 12, 0.5),
                                (3, C, 0.58),
                                (12, C, 0.42),
                                (13, BB - 12, 0.57),
                            )
                        )
                        for notch, low_key, span in dog_leg:
                            if not f and not notch:
                                note(
                                    "jolt", 0, low_key, span, 0.86, "^seize=.28>0>-.08"
                                )
                                continue
                            grip = notch in (0, 8)
                            rise_to_c = notch == 2
                            claw_back = f == 1 and notch == 12
                            if rise_to_c or claw_back:
                                span = 0.48 if rise_to_c else 0.42
                            elif notch in (3, 13):
                                span = 0.65
                            rasp = (
                                "^seize=.07>0>.28>2.2>3.98>4.06"
                                if rise_to_c and f
                                else "^seize=.11>0>.22>1.7>2"
                                if rise_to_c
                                else "^seize=.17>0>-.12>-1.75>-2"
                                if claw_back
                                else "^seize=.71>.05>-.12>-.83"
                                if grip
                                else "^seize=.25>0>-.12"
                            )
                            note(
                                "dragL",
                                notch,
                                low_key,
                                span,
                                0.97,
                                rasp + f"^up={int(not grip)}",
                            )
                            note(
                                "dragR",
                                notch,
                                (low_key, low_key + 7)
                                if grip
                                else low_key + (12 if notch in (2, 12) else 0),
                                span - 0.04,
                                0.98,
                                rasp,
                                lag=1,
                            )
                            if notch in (0, 2, 3, 12, 13):
                                note("jolt", notch, low_key, span, 1, rasp)
                            # Let the sync pulse jump another octave on
                            # each landing. Keep the string bend short.
                            note(
                                "hauler",
                                notch,
                                low_key
                                + (
                                    24
                                    if notch in (3, 13)
                                    else 12
                                    if rise_to_c or claw_back
                                    else 0
                                ),
                                0.54
                                if rise_to_c or claw_back
                                else 0.66
                                if notch in (3, 13)
                                else span,
                                0.99,
                                (
                                    "^claw=.18>.78>.44>.14"
                                    if rise_to_c or claw_back
                                    else "^claw=.96>.72>.15"
                                    if notch in (3, 13)
                                    else "^claw=.09>.61>.45>.12"
                                )
                                + rasp,
                            )
                    # Let the driven pulse hang over the third clean fifth.
                    # A single low fret catches each end of the slide.
                    if f == 2:
                        note(
                            "broach",
                            0,
                            BB + 12,
                            3.15,
                            0.98,
                            "^claw=.93>.82>.78>.56>.41>.33^seize=-2>-.12>.13>0>.16>1.88>2.05",
                        )
                        note(
                            "broach",
                            5,
                            C + 24,
                            2.32,
                            0.95,
                            "^claw=.93>.76>.62>.41^seize=0>.14>2.76>3.12>3",
                        )
                        note(
                            "broach",
                            10,
                            EB + 24,
                            3.15,
                            0.99,
                            "^claw=.21>.95>.61>.37>.11^seize=.34>0>-.31>-3.18>-4.82>-5",
                        )
                        for pull_at, pull_root, pull_len in (
                            (0, BB - 12, 2.41),
                            (5, C, 2.12),
                            (10, EB, 1.23),
                            (12, C, 1.34),
                        ):
                            note(
                                "ratline",
                                pull_at,
                                pull_root,
                                pull_len,
                                0.99,
                                "^seize=1.33>.13>0>-.1",
                            )
                        for catch_at, catch_key in ((4, C), (8, AB - 12), (14, F - 12)):
                            note(
                                "pawlL",
                                catch_at,
                                catch_key,
                                0.86 if catch_at == 4 else 1.61,
                                0.99,
                                "^seize=.64>.09>-.14^pm=.29",
                            )
                            note(
                                "ratline",
                                catch_at,
                                catch_key,
                                0.92 if catch_at == 4 else 1.54,
                                0.99,
                                "^seize=1.4>.1>0>-.2",
                            )
                        note(
                            "sprag",
                            11,
                            G,
                            1.27,
                            0.92,
                            "^claw=.31>.89>.26^seize=.58>0>-.27",
                        )
                    elif f == 3:
                        # Invert it. One low chord, the motor alone
                        # an octave below the high call, two short pairs into the toms.
                        note(
                            "pawlL", 0, (EB, BB), 1.36, 0.96, "^seize=-.39>.08>0^pm=.09"
                        )
                        note(
                            "pawlR",
                            0,
                            (EB, BB),
                            1.34,
                            0.94,
                            "^seize=-.56>.03>-.08",
                            lag=1,
                        )
                        note("ratline", 0, EB, 1.42, 0.99, "^seize=1.87>.21>0>-.12")
                        note(
                            "broach",
                            2,
                            EB,
                            3.5,
                            0.99,
                            "^claw=.78>.56>.96>.83>.12>.08^seize=12>11.98>10.11>5.03>.49>0",
                        )
                        for step, pitch0 in (
                            (6, EB),
                            (7, BB - 12),
                            (9, C),
                            (10, G - 12),
                        ):
                            off = step in (7, 10)
                            gate = 1.48 if step == 10 else 0.92 if off else 0.52
                            pull = (
                                "^seize=.57>.12>-.08"
                                if not off
                                else "^seize=1.24>0>-.08>-.36"
                            )
                            note("knurl", step, pitch0, gate, 0.97, pull)
                            note(
                                "spurL",
                                step,
                                pitch0,
                                gate,
                                0.99,
                                pull + f"^up={int(off)}^pm={0.16 if off else 0.81}",
                            )
                            if off:
                                note("spurR", step, pitch0, gate, 0.96, pull, lag=1)
                            else:
                                note(
                                    "broach",
                                    step,
                                    pitch0 + 24,
                                    gate,
                                    0.94,
                                    "^claw=.71>.32>.12" + pull,
                                )
                    else:
                        # Let the clean fifth breathe. A motor catches twice
                        # and lifts a third. The glass gives Ab G F back to it.
                        for tooth, height in zip((4, 5, 7), (C, C, EB), strict=True):
                            if f != 1 or tooth == 4:
                                note(
                                    "sprag",
                                    tooth,
                                    height + 12,
                                    0.74
                                    if tooth == 4
                                    else 0.56
                                    if not f and tooth == 7
                                    else 0.93,
                                    1 if tooth != 5 else 0.91,
                                    "^claw=.15>.91>.52>.14^seize=.72>0>-.22",
                                )
                            if f:
                                note(
                                    "pawlL",
                                    tooth,
                                    height,
                                    0.9,
                                    0.92,
                                    "^seize=.26>0>-.12^up=" + str(int(tooth == 5)),
                                )
                            note(
                                "ratline",
                                tooth,
                                height,
                                0.76
                                if tooth == 4
                                else 0.56
                                if not f and tooth == 7
                                else 1,
                                0.99 if tooth != 5 else 0.9,
                                "^seize=1.41>.19>0>-.08",
                            )
                        for tooth, height in zip(
                            (8, 11, 14), (AB - 12, G - 12, F - 12), strict=True
                        ):
                            note(
                                "pawlR",
                                tooth,
                                height,
                                0.5 if tooth == 11 else 1.41,
                                0.97,
                                "^seize=.43>0>-.21",
                                lag=0 if not f and tooth == 8 else 1,
                            )
                            if f == 1:
                                note(
                                    "sprag",
                                    tooth,
                                    height + 12,
                                    0.5 if tooth == 11 else 1.18,
                                    0.92,
                                    "^claw=.62>.15>.34^seize=.42>0>-.22",
                                )
                            note(
                                "ratline",
                                tooth,
                                height,
                                0.42 if tooth == 11 else 1.15 if tooth == 8 else 1.62,
                                0.95,
                                "^seize=1.54>.21>0>-.13",
                            )
                        # Three teeth against the glass.
                        for slot, pitch in ((10, EB), (12, C), (13, BB - 12)):
                            if f == 1 and slot >= 12:
                                continue
                            pull = "^seize=.67>.01>-.17"
                            note(
                                "sprag",
                                slot,
                                pitch + 12,
                                0.44 if slot == 10 else 0.5,
                                0.99,
                                "^claw=.16>.81>.32>.14" + pull,
                            )
                            if f:
                                note("pawlL", slot, pitch, 0.5, 0.98, pull + "^up=1")
                            note(
                                "ratline",
                                slot,
                                pitch,
                                0.42 if slot != 12 else 0.52,
                                0.99,
                                pull,
                            )
                    # Now answer below the arc in the other half of
                    # each bar. Put the missing F under the final one.
                    if f < 3:
                        for j, s in enumerate((8, 11, 14)):
                            glass(
                                s,
                                (AB, G, F)[j] + (24 if f != 1 else 12),
                                2,
                                0.91 - 0.05 * j,
                            )
                    else:
                        glass(6, EB + 24, 2, 0.82)
                        glass(9, C + 24, 2, 0.93)
                        glass(13, F + 12, 2, 0.93)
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
                        # Don't double the held notes. The answer is the
                        # click of a relay at the end of the first note.
                        if j == 1:
                            note("wire", s, p - 12, min(2, d), 0.75)
                        if j == 0 and f in (0, 2):
                            tooth(s + d, p - 12, 1, 0.83)
                if exposed:
                    if f in (1, 2):
                        # Pass the arc down to the thumb. The upper
                        # string is still plucking Ab G F against it.
                        for j, (s, key, length) in enumerate(TUNE[f]):
                            low = key - 36
                            span = (
                                2.42
                                if not j
                                else min(
                                    length - 0.22, 2.12 if f == 1 and j == 1 else 3.08
                                )
                            )
                            note(
                                "under",
                                s,
                                low,
                                span,
                                0.94 if not j else 0.86,
                                "^rounding=.62>.19>.03^heave="
                                + (".41>0>-.06" if not j else ".1>0>-.12"),
                            )
                            note(
                                "hollow",
                                s,
                                low + 12,
                                min(2.3, span),
                                0.78,
                                "^heave=.36>0>-.07",
                                lag=2,
                            )
                    draw(12, n + 24, 4, 0.56, 7)
                    continue
                if part == "flight2" and 4 <= b < 8:
                    # Pull the chord into a siren. On the next bar
                    # let the oscillator finish the bend; answer it
                    # with the two dry bites that open the record.
                    span_root = WIDE[f]
                    cable = (
                        ".38>.04>0>.83>5.19>10.82>12.12>11.91>12.09>11.98",
                        "12>11.97>11.81>9.64>6.8>2.44>0>-.15",
                        ".38>.14>0>2.91>4.05>3.89>4.1>3.98",
                        ".25>0>.08>.43>2.07>1.8>.11>-3.1>-6.9",
                    )[f]
                    note(
                        "archL",
                        0,
                        (span_root, span_root + (12 if f == 2 else 7)),
                        (7.92, 6.53, 7.38, 6.39)[f],
                        0.99,
                        "^pm=.06^up=0^heave=" + cable,
                    )
                    for clamp_at, clamp_n in (
                        ((8, F - 12), (14, C)),
                        ((7, DB), (10, DB), (14, C)),
                        ((8, AB - 12), (14, C)),
                        ((8, EB), (12, C), (14, F - 12)),
                    )[f]:
                        note(
                            "archL",
                            clamp_at,
                            clamp_n,
                            2.28 if clamp_at == 8 else 1.14,
                            0.96,
                            "^pm=.71^up=1^heave=.87>0>-.26",
                        )
                    answer_slots = (
                        (0, 6, 8, 9, 12, 14),
                        (0, 4, 7, 10, 11, 14),
                        (0, 3, 4, 6, 8, 11, 14),
                        (0, 2, 3, 6, 8, 9, 12, 14),
                    )[f]
                    for j, slot in enumerate(answer_slots):
                        pitch = (
                            C
                            if slot == 14
                            else span_root + 7
                            if slot in (3, 9, 11)
                            else span_root
                        )
                        note(
                            "archR",
                            slot,
                            pitch,
                            3.14 if not slot and f < 2 else 1.52 if not slot else 0.96,
                            0.98,
                            f"^pm={0.38 if not slot else 0.81}^up={j % 2}^heave=.57>.04>-.29",
                            lag=1,
                        )
                    for slot in (0, 4, 8, 12):
                        note(
                            "post",
                            slot,
                            span_root - 12 if span_root >= C else span_root,
                            (3.19, 1.83, 2.52, 1.51)[slot // 4],
                            0.98 if slot % 8 == 0 else 0.85,
                            "^heave=1.31>.08>0>-.32",
                            lag=2 if not f and not slot else 0,
                        )
                        note(
                            "hinge",
                            slot,
                            "k",
                            1,
                            0.99 if slot % 8 == 0 else 0.82,
                            lag=1 if f == 3 and slot == 12 else 0,
                        )
                    for slot in (6, 14):
                        note("hinge", slot, "k", 0.79, 0.84)
                    # The saw winds the chord back down in contrary motion.
                    for slot, duration_semi in (
                        (0, 2.97),
                        (4, 1.37),
                        (8, 2.88),
                        (12, 1.38),
                    ):
                        wind = (
                            "7>6.98>4.91>2.15>.29>0",
                            "0>.14>2.37>5.89>7>6.92",
                            "4>3.85>2.41>1.19>.06>0",
                            "-2>0>0>1.48>2.01>2",
                        )[f]
                        note(
                            "spire",
                            slot,
                            span_root
                            if slot == 4 or (slot == 0 and f)
                            else span_root + 12,
                            duration_semi,
                            0.96,
                            "^heave="
                            + (wind if slot == 8 else ".46>.02>0>-.08")
                            + "^spreadout="
                            + (
                                ".13>.19>.74>.99>.62>.14"
                                if slot == 8
                                else ".89>.52>.28>.06"
                            ),
                            lag=2
                            if not f and not slot
                            else 1
                            if f == 3 and slot == 12
                            else 0,
                        )
                    for s in (4, 12):
                        note("knell", s, "s", 1.71, 0.98, lag=1)
                if part == "flight2" and 9 <= b <= 12:
                    # Leave the first rush up high. Steal the answer
                    # from the arc and play it once down on the neck.
                    # Climb by swapping strings on the falling line.
                    landing = (
                        ((8, C + 24, 3.69), (12, AB + 12, 1.95)),
                        ((0, BB + 12, 3.48), (5, C + 24, 2.79), (10, EB + 24, 3.62)),
                        (
                            (0, C + 24, 5.58),
                            (7, BB + 24, 1.78),
                            (10, G + 24, 1.8),
                            (13, F + 36, 2.75),
                        ),
                        ((0, C + 36, 5.37),),
                    )[b - 9]
                    for j, (s, key, w) in enumerate(landing):
                        down = s == 0
                        root = key - 24 if key >= 60 else key - 12
                        rise = ".4>0>0>-.17" if down else "-.61>0>.11>0"
                        if b == 11 and j == 3:
                            rise = "-1.7>-.36>0>.13>0"
                        for side, amp in enumerate(("haulL", "haulR")):
                            note(
                                amp,
                                s,
                                (root, root + 7)
                                if b == 9 and side == 0
                                else root
                                if not side
                                else key - 12,
                                w,
                                0.95 - 0.04 * side,
                                f"^haul={rise}^pm={0.06 if down or b == 9 else 0.32}^up={(side + j) % 2}",
                                lag=side,
                            )
                        note(
                            "chainlink",
                            s,
                            root - 12 if root >= C else root,
                            w if b == 9 else min(w, 2.38),
                            1 if b == 9 else 0.92,
                            f"^haul={rise}",
                        )
                        note(
                            "bow",
                            s,
                            key,
                            w,
                            0.93 if down else 0.87,
                            f"^haul={rise}",
                            lag=1,
                        )
                        note(
                            "keystone",
                            s,
                            key,
                            w,
                            0.9,
                            f"^haul={rise}^burnish=.16>.83>.56>.32>.44",
                            lag=2,
                        )
                        if b >= 11:
                            note(
                                "brand",
                                s,
                                key,
                                min(2.44, w),
                                0.84,
                                f"^haul={rise}",
                                lag=2,
                            )
                    for s in (
                        (8, 14) if b == 9 else (0, 6, 7, 8, 14) if b != 12 else (0,)
                    ):
                        note("cleat", s, "k", 1, 0.94 if s in (0, 8) else 0.79)
                    for s in (12,) if b == 9 else (4, 12) if b != 12 else (4,):
                        note("lash", s, "s", 1.39, 0.91, lag=1)
                if f == 0 or (part == "flight2" and f == 2):
                    note("gong", 0, n, 9, 0.72)
                if (b // 4) % 2 == 1:
                    draw(11, n + 24, 3, 0.82, 5)
            elif part == "knife":
                if b < 4:
                    # The brake in miniature: turn the opener's 0 2 5 10
                    # round the last attack. Repeat the F on ten, then
                    # leave the snare on four with just the pedal.
                    feet.update((0, 4, 8, 12))
                    for j, s in enumerate((0, 5, 8, 10)):
                        n = GB if j == 1 else F
                        pick = (True, False, j < 2, j >= 2)[b]
                        if pick:
                            hit(
                                s,
                                n - 12 if j in (0, 2) else n + 12,
                                (3, 1.75, 2, 1)[j],
                                (0.10, 0.28, 0.96, 0.28)[j],
                                1,
                            )
                        else:
                            motor(s, n, (3, 2, 2, 1)[j], 0.98)
                            if j in (0, 2):
                                hit(
                                    s,
                                    F - 12,
                                    3 if not j else 1.5,
                                    0.10 if not j else 0.97,
                                    0.94,
                                )
                else:
                    for s in (0, 4, 8, 12):
                        hit(s, F - 12, 1, 0.94, 1)
                    # Give the high strings the outside of the phrase.
                    # The pedal marks every quarter, even through the hole.
                    for j, s in enumerate((1, 2, 5, 9, 10, 13)):
                        if last and s >= 8:
                            break
                        n = (C, EB, F, AB, G, F)[j]
                        if (j < 3) == (b % 2 == 0):
                            hit(
                                s,
                                n + 12,
                                1 if j % 3 != 2 else 2,
                                0.36,
                                0.96 if j % 3 == 0 else 0.84,
                            )
                        else:
                            motor(s, n, 1 if j % 3 != 2 else 2, 0.94)
                        if j % 3 == 2:
                            note("wire", s, n + 24, 2, 0.83)
                if f == 3:
                    note("swarf", 0, C + 12, 11, 0.75)
            elif hush:
                # One breath each, then the melody is only a shadow on the
                # bridge pickup. A whole beat of air before the first crash.
                if b < 4:
                    n = (C, EB, AB - 12, G - 12)[b]
                    # Over four breaths, climb the first three notes,
                    # answer with three falling notes, play both and
                    # then take away the resolution. That F has to wait.
                    note("clean", 0, (n + 12, n + 19), 3, 0.59)
                    draw(4, n + 12, 10, 0.61, 12)
                    for j, s in enumerate((0, 3, 6, 8, 11, 14)):
                        if (
                            (not b and j >= 3)
                            or (b == 1 and j < 3)
                            or (b == 3 and j == 5)
                        ):
                            continue
                        key = (C, EB, F, AB, G, F)[j]
                        glass(
                            s,
                            key + 24,
                            (2, 2, 2, 3, 2, 2)[j],
                            0.89 if j in (0, 3) else 0.78,
                        )
                    if not b:
                        note("gong", 0, F - 12, 13, 0.64)
                elif b < 8:
                    for j, s in enumerate(JAW):
                        note(
                            "clean", s, ROOT[j] + 24, 1 if j < 2 else 2, 0.51 + 0.04 * f
                        )
                    note(
                        "wire",
                        0,
                        (C + 24, EB + 24, AB + 12, G + 12)[f],
                        6 if b % 2 else 9,
                        0.52,
                    )
                    # Answer the jaw in its own rests. C5, then Eb5,
                    # then F5. Leave the next stroke for the low relay.
                    if b < 7:
                        for j, s in enumerate((2, 6, 11)[: f + 1]):
                            glass(s, (C, EB, F)[j] + 36, 1, 0.72 + 0.055 * j)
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
                        hit(
                            s,
                            C,
                            0.67 if turn in (0, 1, 2, 3, 8, 9, 10, 11) else 1,
                            0.95,
                            0.94,
                        )
                    elif k == 6 and turn in (0, 1, 2, 3, 8, 9, 10, 11):
                        # The high double G from the first flight. Give
                        # the flat sixth to the other hand. Let four
                        # turns go by and exchange the two pairs.
                        guitar = (turn % 4 < 2) == (turn < 8)
                        n = AB if turn % 4 == 2 else G
                        if guitar:
                            note("spur", s, n + 36, 0.58, 0.99, "^pull=.13>0>0")
                        else:
                            # Thicken the G that lands in the snare tail.
                            note(
                                "whip",
                                s,
                                (n + 36, n + 24) if turn == 9 else n + 36,
                                0.83 if turn == 9 else 0.58,
                                0.99 if turn == 9 else 0.9,
                            )
                    elif k == 5 and b >= 11:
                        hit(s, C, 1, 0.95, 0.78)
                    elif k == 7:
                        hit(s, EB if turn % 2 else C, 2, 0.32, 0.98)
                    elif k == 9:
                        draw(s, C + 12, 2, 0.36 if turn % 4 in (1, 2) else 0.78, 5)
                if b in (4, 10, 15, 21):
                    note("gong", 0, F - 12, 8, 0.72)
                if b >= 11 and f in (0, 2):
                    note("wire", 0, C + 24 if f == 0 else B + 12, 11, 0.79)
                if b in (20, 21):
                    # Leave the snare between the high call and its low
                    # answer. The amps turn around the bottom of the bend.
                    if b == 20:
                        sing(0, (C + 24, C + 36), 2, 0.96, "-1.2>0>.13>0")
                        sing(4, EB + 24, 2, 0.96, ".16>0>-.19>-3")
                        sing(8, AB + 12, 2, 0.19, "0>-.61>-2")
                        sing(12, G + 12, 2, 0.39, ".27>0>-.21")
                    else:
                        sing(0, F + 12, 2, 0.35, ".43>0>-.19")
                        sing(4, G + 12, 2, 0.19, "-.48>0>0")
                        sing(8, EB + 24, 2, 0.89, "-.45>0>.06")
                        sing(12, (C + 24, C + 36), 2, 0.96, ".4>0>-.17>-2")
                    for j, s in enumerate((10, 12) if b == 20 else (0, 5)):
                        root = ((AB, G) if b == 20 else (F, G))[j] - 12
                        span = ((0.86, 0.95) if b == 20 else (0.6, 1.73))[j]
                        for side, name in enumerate(("biteL", "biteR")):
                            note(
                                name,
                                s,
                                (root, root + (12 if side else 7)),
                                span,
                                0.99 - 0.05 * side,
                                "^pm=.89^bend=.31>0>-.09"
                                if not j
                                else "^pm=.08^bend=-.34>0>.12>-.79",
                                lag=side,
                            )
                        note(
                            "husk",
                            s,
                            root,
                            span,
                            0.96,
                            "^edge=.91>.61>.09^bend=.28>0>-.11",
                        )
                elif b in (9, 10):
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
                if b < 4:
                    hit(0, n, 4, 0.06, 1)
                    hit(5, n)
                    hit(6, n)
                    hit(8, n, 5, 0.09, 0.98)
                    if b < 2:
                        # Follows the high hand for the last three cuts;
                        # the kick stays behind on eight.
                        for mark, bassnote, gate in (
                            (10, G - 12, 0.69),
                            (11, F - 12, 0.47),
                            (13, G - 12, 2.28),
                        ):
                            note("piston", mark, bassnote, gate, 0.96)
                            note(
                                "rotor",
                                mark,
                                bassnote,
                                gate,
                                0.97,
                                "^grind=.91>.42>.14^drop=.32>0>-.13",
                            )
                elif b < 8:
                    # The three notes at the mouth of the jaw. Give
                    # their answer to the other side of the band.
                    hit(0, C, 1, 0.96, 1)
                    hit(1, C, 1, 0.95, 0.82)
                    hit(4, EB, 2, 0.11, 1)
                    for j, s in enumerate((7, 9, 12)):
                        if f % 2:
                            motor(s, ROOT[j + 3], (1, 2, 2)[j], 0.94)
                        else:
                            hit(
                                s,
                                ROOT[j + 3],
                                (1, 2, 2)[j],
                                0.42 if j < 2 else 0.09,
                                0.97,
                            )
                    if f % 2:
                        feet.update((8, 12))
                elif not last:
                    # Open fifth, then the choked double. Drop the
                    # second chord as the two high voices interlock.
                    hit(0, n, 3, 0.08, 1)
                    hit(4, C, 1, 0.93, 0.99)
                    hit(5, C, 1, 0.94, 0.8)
                    hit(8, n, 2, 0.13, 0.98)
                    if f < 2:
                        hit(12, EB, 2, 0.09, 1)
                    else:
                        motor(12, EB, 2, 0.94)
                else:
                    # One jaw, pass the low fall to the right. The sub
                    # alone finishes the sentence before the clean F.
                    note("piston", 12, F - 12, 1.8, 1, "^drop=6>.5>0>0")
                    for j, s in enumerate(JAW[:-1]):
                        hit(
                            s,
                            ROOT[j],
                            (1, 1, 2, 1, 2)[j],
                            (0.92, 0.96, 0.23, 0.51, 0.36)[j],
                            0.99 if j != 1 else 0.85,
                        )
                if 4 <= b < 8:
                    # Two pickup notes and a held third. Reverse the
                    # shape, leaving room for the snare on four.
                    for j, s in enumerate((0, 2, 5, 8, 10, 13)):
                        p = (C, EB, F, AB, G, F)[j] + 36
                        if f % 2:
                            p = (AB, G, F, C, EB, F)[j] + 36
                        if j < 3:
                            note(
                                "solo",
                                s,
                                p,
                                1 if j == 1 else 2,
                                0.94 if not j else 0.86,
                                "^pull=0>0>1.92>2" if j == 2 else "",
                            )
                        else:
                            sing(
                                s,
                                p - 12,
                                1 if j == 4 else 2,
                                0.97,
                                "0>0>0>-5" if j == 5 and f % 2 else "0",
                            )
                if b < 2:
                    # Strike the last high C twice. Toss the chain's
                    # four low notes to the square wave. Next bar they
                    # change hands. Leave holes on two and four.
                    for j, (s, key) in enumerate(
                        zip(
                            (0, 1, 3, 5, 6, 8, 10, 11, 13),
                            (C, C, EB, F, F, AB, G, F, G),
                            strict=True,
                        )
                    ):
                        width = (0.61, 1.18, 0.69, 0.61, 1.31, 1.35, 0.62, 0.61, 2.42)[
                            j
                        ]
                        if (j < 5) == (b == 0):
                            bend = (
                                ".26>0>0"
                                if j in (0, 3, 5)
                                else "0>.03>1.86>2"
                                if j == 4
                                else ".28>0>0>-1.94"
                                if j == 8
                                else "0"
                            )
                            note(
                                "solo",
                                s,
                                key + 36,
                                width,
                                0.99 if j in (0, 2, 4, 5, 8) else 0.89,
                                f"^pull={bend}",
                            )
                        else:
                            lean = "-1.63>-.12>0" if j in (0, 5) else "0>0>-.37"
                            note(
                                "servo",
                                s,
                                key + 12,
                                width,
                                0.95 if j % 2 == 0 else 0.85,
                                f"^lean={lean}^roughen=.93>.72>.16>.04",
                            )
                for j, s in enumerate(
                    () if b < 2 or 4 <= b < 8 or last else (0, 3, 5, 8, 10, 13)
                ):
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
                    d = (3, 2, 3, 2, 3, 3)[j] if b < 4 else (2, 1, 2, 2, 1, 2)[j]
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
                if 2 <= b < 10:
                    # The hand underneath catches the falling third.
                    # Answer the upper turn at half speed, then close
                    # the distance until both hands hit the same F.
                    if b < 4:
                        # Two hands on a ladder. The fuzz saw climbs out of
                        # the first fall, takes the next one down a third,
                        # and gives the amps their octave jump back.
                        offset = 8 if b == 2 else 0
                        answer = (BB - 12, C, EB) if b == 2 else (DB, BB - 12, C)
                        for j, (slot, key) in enumerate(
                            zip((0, 2 if b == 2 else 3, 5), answer, strict=True)
                        ):
                            note(
                                "fuse",
                                offset + slot,
                                key + 12,
                                (1.31, 0.71, 2.29)[j],
                                0.99 if j != 1 else 0.9,
                                "^rollup="
                                + (
                                    "0>0>.31>2"
                                    if j == 2
                                    else "5>.37>0>0"
                                    if not j
                                    else ".27>0>0"
                                )
                                + "^airway=.16>.98>.79>.14",
                            )
                        moves = (
                            ((0, F - 12, 1.99, 0), (3, EB, 0.81, 0), (5, DB, 2.04, -3))
                            if b == 2
                            else (
                                (8, EB - 12, 0.98, 0),
                                (10, F, 1.46, 0),
                                (13, G, 2.69, -5),
                            )
                        )
                        note("hob", 0 if b == 3 else 10, "k", 0.75, 0.91)
                    elif b < 8:
                        if f % 2:
                            moves = (
                                (0, AB - 12, 0.87, 0),
                                (1, G - 12, 0.92, 0),
                                (2, F - 12, 1.57, 3),
                                (5, F, 1.89, 2),
                            )
                        else:
                            moves = (
                                (8, AB - 12, 0.92, 0),
                                (9, G - 12, 0.96, 0),
                                (10, F - 12, 1.52, 3),
                                (13, F, 2.07, 2),
                            )
                    elif b == 8:
                        moves = (
                            (0, C, 1.79, 0),
                            (3, EB, 1, 0),
                            (5, F, 2.32, 2),
                            (8, G, 1.68, 0),
                            (10, F, 1.72, 0),
                            (13, EB, 2.18, -5),
                        )
                    else:
                        moves = (
                            (0, F - 12, 2.24, 0),
                            (3, G - 12, 1, 0),
                            (5, F, 2.21, 7),
                            (8, EB + 12, 1.5, 0),
                            (10, DB + 12, 1.62, -1),
                        )
                    for j, (s, root, dur, sweep) in enumerate(moves):
                        openstroke = dur > 1.9
                        shape = (
                            f".6>0>.03>{0.36 * sweep}>{0.91 * sweep}>{sweep}"
                            if sweep
                            else ".77>.08>0>-.21"
                            if j % 2 == 0
                            else ".2>0>-.17"
                        )
                        for side, name in enumerate(("runnerL", "runnerR")):
                            key = (
                                (root, root + (12 if side else 7))
                                if openstroke and root < F + 12
                                else root
                            )
                            note(
                                name,
                                s,
                                key,
                                dur,
                                0.99 - 0.04 * side
                                if openstroke
                                else 0.91 - 0.05 * side,
                                f"^pm={0.09 if openstroke else 0.44 if sweep else 0.91}^up={(j + side) % 2}^dive={shape}",
                                lag=side,
                            )
                        note(
                            "follower",
                            s,
                            root,
                            dur,
                            0.9,
                            f"^dive={shape}^catch="
                            + (".12>.3>.88>.92>.43" if sweep else ".97>.31>.09"),
                        )
                        if sweep and s in (5, 13):
                            note(
                                "keel",
                                s + 1,
                                root + 12,
                                dur - 0.86,
                                0.94,
                                f"^dive={0.24 * sweep}>{0.88 * sweep}>{sweep}",
                                lag=1,
                            )
                        if s in (0, 1, 2, 8, 9, 10) and not (b == 3 and s == 8):
                            note("hob", s, "k", 0.75, 0.91 if s % 2 == 0 else 0.72)
                    if 4 <= b < 8:
                        # The saw has the other turn. Stop short of the
                        # backbeat, not on it.
                        off = 8 if f % 2 else 0
                        for j, (s, key) in enumerate(
                            zip((0, 2, 5), (C, EB, F), strict=True)
                        ):
                            note(
                                "fuse",
                                off + s,
                                key + 24,
                                (1.45, 1.11, 2.04)[j],
                                0.92,
                                "^rollup="
                                + ("0>.12>1.9>2" if j == 2 else "-.63>0>0")
                                + "^airway=.39>.95>.56>.12",
                            )
                    for s in (0, 4, 8, 12):
                        if s in (4, 12):
                            note("hull", s, "s", 1.65, 0.95, lag=1)
                        else:
                            note(
                                "trailer",
                                s,
                                (F - 12, AB - 12, DB, C)[f]
                                if b < 4 or b >= 8
                                else C
                                if not s
                                else AB - 12,
                                1.37,
                                0.92,
                                "^dropout=.82>.05>0",
                            )
            elif crush:
                # Stretch the first half of the hook across the first bar,
                # and the falling three across the next. Air becomes a scream.
                # After four bars stop the fifth as the pawl takes over.
                hold = 5 if b < 2 else 4 if last else 2
                if b % 2 == 0:
                    hit(0, C, 2, 0.92, 1)
                    hit(2, C, 2, 0.96, 0.85)
                    hit(8, EB, hold, 0.04, 1)
                    draw(4, EB + 12, 4, 0.88, 12)
                else:
                    hit(0, AB - 12, 1 if b in (5, 7) else 3, 0.3, 1)
                    hit(4, G - 12, 2 if b in (5, 7) else 3, 0.18, 0.97)
                    hit(8, F - 12, hold, 0.02, 1)
                    if not last:
                        draw(13, C + 12, 3, 0.88, 12)
                if b == 2:
                    # A low foreshadowing of the three falling blows,
                    # answered by the upstroke in the following bar.
                    for s, n in zip((10, 12, 14), (AB, G, F), strict=True):
                        tooth(s, n + 12, 1.65, 0.95)
                if b == 3:
                    for s, n in zip((10, 12, 14), (C, C, EB), strict=True):
                        motor(s, n, 1.55, 0.91)
                if 4 <= b < 8:
                    # Answer the short fifth with the missing half of
                    # the riff. Add a palm-muted pickup on the repeat.
                    if not b % 2:
                        for j, s in enumerate((10, 12, 14)):
                            tooth(s, (AB, G, F)[j] + 24, 2, 0.96 - 0.06 * j)
                    else:
                        motor(1, C, 1, 0.86)
                        motor(2, C, 1, 0.74)
                        motor(6, EB, 2, 0.91)
                    if b >= 6:
                        for j, s in enumerate((13, 14, 15) if not b % 2 else (13, 14)):
                            hit(s, F - 12, 1, 0.97, 0.78 + 0.075 * j)
                if b >= 8 and not last:
                    # Last three waves shorten: a long note, two shorter
                    # notes, three bites. No high voice on the fourth.
                    n = (C + 36, B + 24, AB + 24)[f]
                    for j in range(f + 1):
                        w = (8, 4, 3)[f]
                        sing(j * w, n, w - 1, 0.89 - 0.06 * j, "0>0>0>-1")
                    # Lift the last two answers a further octave.
                    for j, s in enumerate((10, 13, 14)):
                        tooth(
                            s,
                            (F, EB, C)[j] + (24 if not f else 36),
                            (3, 1, 2)[j],
                            0.9 if j == 0 else 0.82,
                            j == 0,
                        )
                    if b == 8:
                        hit(15, F - 12, 1, 0.95, 0.82)
                    if b == 9:
                        hit(12, G - 12, 1, 0.92, 0.87)
                        hit(14, F - 12, 1, 0.93, 0.95)
                if last:
                    # The empty fourth beat belongs to the brake.
                    motor(0, AB - 12, 2, 0.86)
                    motor(4, G - 12, 2, 0.88)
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
                    if b == 2:
                        # The middle siren jams. The jaws answer in octaves,
                        # then fall the last semitone below the ringing snare.
                        for brake_step, brake_key, brake_span, brake_slide in [
                            (0, F - 12, 3.66, ".73>.11>0>-.31"),
                            (4, F, 0.96, "-5.1>-.57>.09"),
                            (5, GB - 12, 2.32, "5.44>2.71>.35>-.61"),
                            (10, F - 12, 2.1, ".16>0>-.5>-3.89"),
                        ]:
                            for brake_side, brake_part in enumerate(
                                ("pincerL", "pincerR")
                            ):
                                brake_pitch = (
                                    (brake_key, brake_key + 12)
                                    if brake_step in (0, 5)
                                    else brake_key
                                )
                                note(
                                    brake_part,
                                    brake_step,
                                    brake_pitch,
                                    brake_span,
                                    0.975 - 0.023 * brake_side,
                                    f"^up={int(brake_step == 4)}^pm={0.16 if brake_step in (0, 5) else 0.81}^seize={brake_slide}",
                                    lag=brake_side,
                                )
                            note(
                                "buckle",
                                brake_step,
                                brake_key,
                                brake_span,
                                0.98,
                                "^seize=" + brake_slide,
                            )
                            note(
                                "caliper",
                                brake_step,
                                brake_key + 12,
                                brake_span,
                                0.97,
                                "^seize=" + brake_slide + "^claw=.11>.92>.67>.06",
                            )
                            note(
                                "buckshot",
                                brake_step,
                                "k",
                                1,
                                0.97 if brake_step != 4 else 0.77,
                            )
                        note("pintle", 8, "s", 1.7, 0.98, lag=1)
                        note("finch", 0, C + 12, 3.88, 0.9, "^seize=.51>.15>0>-4.8")
                        note("finch", 5, GB, 2.59, 0.94, "^seize=7>3.6>2>0")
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
            # Two blades back to back. The motor goes down a register
            # when the guitar climbs. Catch the same shape on the way out,
            # only twice as slow; in the centre feed it into the chain.
            awake = not (
                hush or end or (lead and last) or (part == "flight2" and b < 4)
            )

            def surge(s, n, d, load, bend="0", v=0.95, note=note):
                note("rotor", s, n, d, v, "^grind=" + load + "^drop=" + bend)

            if bare_jaw and b == 4:
                for s, n, d in [
                    (0, C - 12, 0.96),
                    (1, C - 12, 1.37),
                    (4, EB - 12, 1.13),
                    (6, C - 12, 0.87),
                    (7, C - 12, 0.73),
                    (8, C - 12, 0.81),
                    (9, AB - 12, 1.37),
                    (12, G - 12, 0.75),
                    (13, F - 12, 1.43),
                ]:
                    note("piston", s, n, d, 0.95)
                    if s in (0, 1, 4, 9, 13):
                        surge(s, n, d, ".93>.42>.08", "0>0>-.21")
            elif jaw:
                if part != "bite" or b:
                    surge(0, C - 12, 1, ".83>.29>.08")
                    surge(1, C - 12, 2.54, ".08>.15>.63>.95", "0>0>2>3")
                    note("piston", 0, C - 12, 1, 0.94)
                    note("piston", 1, C - 12, 2, 0.83)
                    surge(4, EB - 12, 2.72, ".97>.47>.16", "0>0>-1")
                    note("piston", 4, EB - 12, 2.42, 0.98)
                if f != 3 or not last:
                    surge(7, AB - 12, 0.9, ".32>.91>.27")
                    note("piston", 7, AB - 12, 0.85, 0.91)
                    if part != "teeth3" or f != 1:
                        surge(9, G - 12, 2.25, ".76>.25>.38", "0>0>-2")
                        note("piston", 9, G - 12, 2, 0.93)
                    foot = (GB if f == 2 else F) - 12
                    surge(
                        12,
                        foot,
                        2.65 if f != 3 else 3.32,
                        ".09>.37>.96>.21",
                        "0>0>0>-1",
                    )
                    note("piston", 12, foot, 2.6, 1)
            elif chain:
                for s in range(16):
                    turn, phase = divmod(16 * b + s, 11)
                    if phase == 0:
                        low = (F, F, AB, G)[turn % 4] - 12
                        surge(
                            s,
                            low,
                            3 if s == 15 else 3.65,
                            ".98>.14>.31>.7" if b < 11 else ".11>.83>.25>.95",
                            "0>0>0>-1",
                        )
                        note("piston", s, low, 3, 0.96)
                    elif phase == 4:
                        note("piston", s, C - 12, 1, 0.89)
                    elif phase == 7:
                        low = (EB if turn % 2 else C) - 12
                        # Stop the C across the whole band before the
                        # exposed F. No low sweep across its attack.
                        cut = burr_bar == 87 and s == 9
                        surge(s, low, 1 if cut else 2.8, ".81>.16>.06", "0>-1>-4")
                        note("piston", s, low, 1 if cut else 2, 0.95)
            elif crush:
                if not b % 2:
                    for s in (0, 2):
                        surge(s, C - 12, 1.45, ".92>.61>.19", v=0.96 if not s else 0.8)
                        note("piston", s, C - 12, 1.63, 0.95)
                    surge(4, EB - 12, 3.88, ".08>.12>.32>.71>1", "-7>-5>-1>0>0")
                    surge(8, EB - 12, hold, "1>.26>.63>.2", "0>0>-2")
                    note("piston", 8, EB - 12, hold, 0.99)
                else:
                    for i, k in enumerate((0, 4, 8)):
                        low = (AB, G, F)[i] - 12
                        width = hold if i == 2 else 3
                        surge(
                            k,
                            low,
                            width,
                            ".83>.37>.14" if i != 2 else ".1>.88>.55>.19",
                            "0>0>0>-1",
                        )
                        note("piston", k, low, width, 0.98)
            elif awake:
                for s, n, w, pm, v in hand:
                    if w < 0.6 or (s % 2 and w == 1):
                        continue
                    low = n - 12 if n >= C else n
                    note("piston", s, low, w, 0.89)
                    if w >= 2 or s % 4 == 0:
                        surge(s, low, w, ".87>.32>.06" if s else ".22>.91>.08", v=0.84)
            # Keep the two bare notes that come back beside the brake.
            # After the first bar, let one hand open while the other
            # closes. The low fifth follows the G down to F / Gb.
            riff = part == "bite" and b > 0 or part == "teeth" and b < 8
            train = chain and b < 11
            if riff:
                for j, s in enumerate(JAW):
                    if j >= 3 and (f == 1 or last):
                        break
                    base = ROOT[j] - 12 if j < 3 else ROOT[j]
                    if j == 5 and f == 2:
                        base = GB - 12
                    for side, amp in enumerate(("bevel", "knuckle")):
                        ring = (f + side) % 2
                        span = (
                            0.89 if ring else 0.59,
                            1.86 if not ring else 0.73,
                            2.36 if ring else 1.25,
                            0.82,
                            1.45,
                            2.54,
                        )[j]
                        grip = (
                            (0.22, 0.82, 0.09, 0.76, 0.41, 0.15)[j]
                            if ring
                            else (0.94, 0.1, 0.73, 0.29, 0.91, 0.02)[j]
                        )
                        attack = (
                            ".59>0>-.13"
                            if not j
                            else "-.48>0>0"
                            if j == 1
                            else ".24>0>0>-.15"
                        )
                        note(
                            amp,
                            s,
                            base
                            if j < 2 or j == 3
                            else (base, base + (12 if side else 7)),
                            span,
                            0.98 if not j else 0.91,
                            f"^pm={grip}^up={j % 2}^pull={attack}",
                            lag=side,
                        )
                    if j in (0, 4) or (j == 1 and f % 2):
                        note(
                            "scrape",
                            s,
                            base,
                            0.64,
                            0.94 if j == 0 else 0.78,
                            "^pick=.97>.25>.04",
                        )
                if f == 1 and not last:
                    # The machine plays the three footholds. Catch
                    # its last note on a bowed fifth instead of a stab.
                    note("bevel", 12, (F - 12, C), 2.68, 0.91, "^pm=.06^pull=-1>0>0")
                if not last:
                    note("crack", 8, "s", 2.4, 1, lag=1)
            if part == "teeth" and b == 6:
                # Leave the baritone string ringing from the flat sixth
                # through the Gb, then wrench it onto the passing F.
                note(
                    "howl",
                    7,
                    AB - 12,
                    8.84,
                    0.99,
                    "^pm=.04^pull=0>0>-1>-1>-1>-2>-2>-2>-3",
                )
                note(
                    "roll",
                    7,
                    AB - 12,
                    8.84,
                    0.91,
                    "^lip=.11>.72>.23>.89>.24^pull=0>0>-1>-1>-1>-2>-2>-2>-3",
                )
            if train:
                # The kick is the dancer. The fretting hand keeps
                # changing the length of the floor underneath it.
                for s in (0, 4, 8, 12):
                    note("shoe", s, "k", 0.84, 1 if s % 8 else 0.94)
                    if s % 8:
                        note("cap", s, "rs", 0.87, 0.89, lag=1)
                for s in range(16):
                    turn, k = divmod(b * 16 + s, 11)
                    if k == 0:
                        root = (F, F, AB, G)[turn % 4] - 12
                        note("anvil", s, root, 1.78, 0.91, "^bitepin=.28>0>-.23")
                    if k == 6:
                        # G G Ab G, answered an octave down. Switch
                        # sides at the next flight; the low reply stays
                        # in the room after the bright pins stop.
                        high = turn % 8 < 4
                        n = ((G, G, AB, G) if high else (C, EB, F, C))[turn % 4]
                        leftcall = turn % 4 < 2
                        level = (
                            0.99 if high or leftcall else 0.91 if turn < 12 else 0.88
                        )
                        slide = "^bitepin=" + (".11>0>-.24" if high else "-.61>0>.23")
                        note(
                            "chipL" if leftcall else "chipR",
                            s,
                            n + (24 if high else 12),
                            0.83 if high or not leftcall else 0.94,
                            level,
                            slide + "^pm=.23",
                        )
                        note(
                            "buzzpin" if leftcall else "glasspin",
                            s,
                            n + (24 if high or not leftcall else 12),
                            1.03 if leftcall else 1.86 if turn % 4 == 2 else 2.48,
                            level,
                            slide + "^sparkedge=1>.65>.08",
                            lag=1,
                        )
                        note("knock", s, "t1" if high else "ft", 0.79, level, lag=1)
                    if k == 7:
                        note(
                            "anvil",
                            s,
                            (EB if turn % 2 else C) - 12,
                            1.38,
                            0.96,
                            "^bitepin=.84>.16>0",
                        )
                # Walk on the quarters through the eleven-step chain.
                # Stop the round low pluck before each high G or Ab.
                for s in (0, 4, 8, 12):
                    turn, k = divmod(b * 16 + s, 11)
                    base = (F, F, AB, G)[turn % 4] - 12
                    length = (
                        0.61 if k == 5 else 0.9 if k == 6 else 1.81 if s % 8 else 2.35
                    )
                    note(
                        "round",
                        s,
                        base,
                        length,
                        0.99 if s % 8 == 0 else 0.87,
                        "^strike=.9>.51>.13",
                    )
                    note(
                        "roll",
                        s,
                        base,
                        length,
                        0.91,
                        "^lip=.14>.72>.21" if s % 8 else "^lip=.91>.36>.18",
                    )
                    if s in (0, 8):
                        note("heel", s, "k", 1, 0.92)
                note("crack", 8, "s", 2.22, 0.91, lag=1)
                for s in range(16):
                    turn, k = divmod(b * 16 + s, 11)
                    if k == 6 and turn in (0, 1, 2, 3, 8, 9, 10, 11):
                        base = AB if turn % 4 == 2 else G
                        note(
                            "shout",
                            s,
                            (base + 12, base + 24),
                            1.05,
                            0.99,
                            "^pull=.84>0>-.16^pm=.09",
                        )
                        # The second G lands just after the round
                        # pluck. Stay up in the octave for that pair.
                        note(
                            "reed",
                            s,
                            (base + 24, base + 36) if turn % 2 else base + 24,
                            1.13,
                            0.99,
                            "^pull=-.51>0>.06",
                        )
                        if turn % 2:
                            note("whistle", s, base + 36, 1.18, 1, "^pull=.45>0>-.17")
                    if k in (0, 7):
                        base = (
                            (F, F, AB, G)[turn % 4] - 12
                            if k == 0
                            else (EB if turn % 2 else C) - 12
                        )
                        for side, amp in enumerate(("bevel", "knuckle")):
                            note(
                                amp,
                                s,
                                (base, base + (12 if side else 7)),
                                (2.49 if s < 15 else 1.85) if not k else 1.23,
                                0.93,
                                "^pull=.56>0>0>-.27^pm=.12"
                                if not k
                                else "^pull=.13>0>0^pm=.78",
                                lag=side,
                            )
                    if k == 0 or (k == 7 and turn % 4 == 3):
                        note("scrape", s, base, 0.72, 0.89, "^pick=.86>.46>.07")
            spool = chain and 13 <= b <= 20
            if spool:
                # Take the shroud off. A pair of low answers follows
                # the old hammer. Leave the fourth beat to the rising
                # motor. On the second pass play the steps backwards.
                walk = b - 13
                roots = (F, F, AB, G, G, AB, F, F)
                base = roots[walk] - 12
                for j, s in enumerate((0, 4, 8, 12)):
                    lag = int(s == 8)
                    note("clog", s, "k", 0.93, 0.94 if s % 8 == 0 else 0.85, lag=lag)
                    key = (
                        base
                        if j in (0, 2)
                        else (C if j == 1 else roots[(walk + 1) % 8] - 12)
                    )
                    if j < 3 or walk >= 5:
                        note(
                            "boot",
                            s,
                            key,
                            1.54 if j != 1 else 1.24,
                            0.98 if not j % 2 else 0.87,
                            "^lurch=.91>0>-.06^push=.96>.34>.11",
                            lag=lag,
                        )
                note("bell", 8, "s", 2.14, 0.99, lag=1)
                # The order of the chord replies goes two, one,
                # three, rest. Each answer reaches for the next root.
                for j, s in enumerate(((0, 5), (0,), (0, 3, 6), (4,))[walk % 4]):
                    root = base if not j else (C if j == 1 else F - 12)
                    span = 2.68 if not j and s == 0 else 1.39
                    for side, name in enumerate(("biteL", "biteR")):
                        note(
                            name,
                            s,
                            (root, root + (12 if side else 7)),
                            span,
                            0.99 - 0.05 * side,
                            "^pm=.08^bend=-.84>-.11>0>.11>-.17"
                            if not j
                            else "^pm=.71^bend=.39>0>-.21",
                            lag=side * 2,
                        )
                    note(
                        "husk",
                        s,
                        root,
                        span,
                        0.93,
                        "^edge=.11>.53>.93>.45>.09^bend=-.81>0>0>-.21"
                        if not j
                        else "^edge=.93>.31>.17^bend=.49>0>-.16",
                    )
                if walk < 7:
                    for j, s in enumerate((10, 12)):
                        if walk == 2:
                            # Third call: put the octave at the player's feet.
                            # Pluck F first. Bring the two palms and the
                            # falling synth in on the tail of the bass.
                            # The second answer still lands all at once.
                            pickup = 0 if j else 6
                            if not j:
                                note("bass", s, F - 12, 1.17, 0.98)
                            low = G - 12 if j else F - 12
                            width = 0.86 if j else 1.07
                            for side, name in enumerate(("biteL", "biteR")):
                                note(
                                    name,
                                    s,
                                    low,
                                    width,
                                    0.99 - 0.04 * side,
                                    "^pm=.74^bend=.28>0>-.08"
                                    if j
                                    else "^pm=.52^bend=.51>0>-.12",
                                    lag=pickup + side,
                                )
                            note(
                                "husk",
                                s,
                                low,
                                width,
                                0.94,
                                "^edge=.27>.95>.12^bend=.24>0>-.15",
                                lag=pickup,
                            )
                            note(
                                "lift",
                                s,
                                (F if j else AB),
                                width,
                                0.95,
                                "^curl=.08>0>-.16^hot=.96>.58>.07",
                                lag=pickup,
                            )
                            continue
                        if walk == 5:
                            # Swallow the penultimate octave. Drop it
                            # below the other chords and drag G down to F.
                            low = G - 12 if j else G
                            note(
                                "lift",
                                s,
                                low,
                                3.61 if j else 1.4,
                                0.99,
                                "^curl=.3>0>-.24>-1.9>-2^hot=.08>.41>.94>.53>.14",
                            )
                            note(
                                "husk",
                                s,
                                low,
                                3.47 if j else 1.45,
                                0.97,
                                "^edge=.18>.89>.66>.14^bend=.2>0>-.27>-2",
                            )
                            if j:
                                note(
                                    "peal",
                                    s,
                                    (low, low + 7),
                                    3.45,
                                    0.99,
                                    "^bend=.27>0>-.11>-2^pm=.14",
                                )
                            continue
                        high = (C, EB, F, G, AB, G, F)[walk] + (24 if j else 12)
                        note(
                            "lift",
                            s,
                            high,
                            1.41 if not j else 3.32,
                            0.95 if j else 0.85,
                            "^curl=-.28>0>.06^hot=.9>.48>.12"
                            if not j
                            else "^curl=-2>-.43>0>0>.18^hot=.27>.78>.92>.68>.21",
                        )
                        if j and walk in (1, 3):
                            note(
                                "peal",
                                s,
                                high + 12,
                                2.49,
                                0.95,
                                "^bend=-.71>0>.13^pm=.06",
                            )
            if bare_jaw:
                # Close all the sustained strings with the fretting hand.
                note("rust", 0, (C - 12, G - 12), 0.88, 0.95, "^pm=.62")
                note("oxide", 1, (C - 12, C), 1.1, 0.92, "^pm=.71", lag=1)
                note(
                    "vent",
                    0,
                    C - 12 if b == 4 else F - 12,
                    1.86,
                    0.81,
                    "^sweep=.93>.33>.06",
                )
                note("steam", 0 if b == 4 else 4, "c" if b == 4 else "x", 1.3, 0.82)
            elif awake and not (part == "bite" and not b):
                # Fast sheet-metal shiver in the rest, changing length
                # and direction as the riff opens out.
                if chain or crush or (jaw and not last):
                    note(
                        "vent",
                        0,
                        F - 12 if f % 2 else C - 12,
                        1.18
                        if train or spool
                        else (1.38 if f % 2 else 4.25)
                        if riff
                        else 12
                        if not last
                        else 7,
                        0.78,
                        "^sweep=.1>.22>.47>.87>.05"
                        if f % 2
                        else "^sweep=.97>.15>.28>.41>.13",
                    )
                if crush and not last:
                    note("wash", 0, C if not b % 2 else F - 12, 14, 0.91)
                if (jaw and not last) or chain or (crush and not last):
                    # Suspended pair hanging over the open jaw, changing
                    # the fretting hand against the eleven-pick accents.
                    low = (
                        (C - 12, F - 12, AB - 12, G - 12)[f]
                        if chain
                        else C - 12
                        if not crush or not b % 2
                        else F - 12
                    )
                    if spool:
                        if b >= 18:
                            for s in (0, 8):
                                note("rust", s, (low, low + 7), 1.08, 0.94, "^pm=.11")
                                note(
                                    "oxide",
                                    s,
                                    (low, low + 12),
                                    1.25,
                                    0.91,
                                    "^pm=.38",
                                    lag=1,
                                )
                                note("wash", s, low + 12, 0.91, 0.83)
                    elif not train:
                        note(
                            "rust",
                            0,
                            (low, low + 7),
                            0.78 if riff else 14.6,
                            0.94,
                            "^pm=.19",
                        )
                        note(
                            "oxide",
                            1,
                            (low, low + 12),
                            1.35 if riff else 13.5,
                            0.88,
                            "^pm=.11",
                        )
                        if not crush and not riff:
                            note("wash", 1, low + 12, 14, 0.72)
                        if f in (0, 2):
                            note("steam", 0, "c", 2 if riff else 13, 0.88)
                        if f in (1, 3):
                            note("steam", 4, "x", 2 if riff else 10, 0.81)
            for j, (s, n, d, pm, v) in enumerate(hand):
                wide = pm < 0.15
                short_c = burr_bar == 87 and s == 9
                for right, name in enumerate(("left", "right")):
                    if lead and last and right != int(j >= 3):
                        continue
                    stack = (n, n + 7) if wide else n
                    if wide and right and d >= 4:
                        stack = (n, n + 12)
                    expr = f"^pm={pm:.3f}^up={int(s % 2 == 1 and not wide)}"
                    note(
                        name,
                        s,
                        stack,
                        1 if short_c else d,
                        v - 0.02 * right,
                        expr,
                        lag=right if s % 2 else 0,
                    )
                if lead and last:
                    continue
                if awake and not (part == "bite" and not b and s < 7):
                    if (d >= 1.5 or (jaw and s in (0, 1, 7))) and n <= EB + 12:
                        root = n - 12 if n >= C else n
                        hold2 = 1 if short_c else min(d, 1.35) if jaw and s == 9 else d
                        grip = 0.13 if wide else (0.68, 0.34, 0.97, 0.53)[f]
                        note(
                            "tow",
                            s,
                            (root, root + 7) if wide else root,
                            hold2,
                            0.99 if wide else 0.87,
                            f"^pm={grip}^up={s % 2}",
                        )
                        note(
                            "tug",
                            s,
                            (root, root + 12) if wide else root,
                            hold2,
                            0.92 if wide else 0.85,
                            f"^pm={grip * 0.78}",
                            lag=1,
                        )
                    if d >= 2 and (chain or crush or s % 4 == 0):
                        note("grate", s, n, 1, 0.9 if s % 4 == 0 else 0.76)
                if not (part == "bite" and b == 0 and s < 7):
                    # Release C before the bass answers. The foot keeps
                    # the original eleven-step pattern.
                    bass_span = 1 if short_c else d
                    note("bass", s, n, bass_span, v - 0.045)
                    if not (end and b >= 4 and not last):
                        feet.add(s)
                if (
                    wide
                    and not end
                    and not fast
                    and not chain
                    and not (part == "knife" and b < 4)
                    and not (part == "bite" and b == 0)
                ):
                    note("floor", s, n, d, 0.78)
            for s in sorted(feet):
                note("kick", s, "k", 1, 0.83 if s % 2 else 0.98)
                if awake:
                    note("beater", s, F - 12, 1, 0.85 if s % 2 else 1)
            if part == "tear" and last:
                # One floor tom on three, then cut before the next downbeat.
                note("snare", 4, "s", 1, 0.97, lag=1)
                note("toms", 8, "ft", 1, 0.94)
                for j in (0, 2, 4, 6):
                    note(
                        "clock",
                        j,
                        "h2" if j % 4 == 0 else "h",
                        1,
                        0.79 if j % 4 == 0 else 0.53,
                    )
                continue
            if hush or (end and b >= 4) or (part == "bite" and not b):
                continue
            if lead and last:
                note("snare", 4, "s", 1, 0.98, lag=1)
                continue
            quick = flight or fast or lead or part == "knife"
            boundary = last and (fast or jaw or crush or flight)
            for s in (4, 12) if quick else (8,):
                if not (boundary and s >= 12):
                    note("snare", s, "s", 1, 0.98, lag=1)
                    if awake:
                        note("plate", s, "s", 3, 0.97 if not f % 2 else 0.88, lag=1)
                        if f % 2 or crush:
                            note("shard", s, "x" if f == 1 else "c", 3, 0.8, lag=2)
            if not quick and not end and f == 1:
                note("snare", 6, "g", 1, 0.39, lag=2)
            if crush and b in (4, 6, 8, 9, 10):
                for s in (2, 6, 10, 14):
                    if b == 10 and s >= 10:
                        break
                    note(
                        "clock",
                        s,
                        "rds" if b % 2 else "h",
                        1,
                        0.61 if s % 8 == 2 else 0.74,
                    )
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
    # Keep the clank, trim the cabinet body as the riff slows.
    # Ease it back in before the brake.
    contour = [
        "hp cutoff=78",
        "filter kind=peak cutoff=345 q=1.06 gain=-3.8dB",
        {
            "type": "filter",
            "kind": "peak",
            "cutoff": 373,
            "q": 1.17,
            "gain": mod("0dB", "auto.brace", -5.2),
        },
    ]
    brace = {
        "brace": {
            "points": [
                ["0b", 0],
                ["415b", 0],
                ["424b", 0.34],
                ["488b", 0.34],
                ["489b", 0],
                ["566b", 0],
                ["568b", 0.72],
                ["584b", 1],
                ["611b", 1],
                ["615b", 0],
            ]
        }
    }
    track("left", left, 4.95, -0.91, contour, auto=brace, seed=123)
    track("right", right, 5.05, 0.91, contour, auto=brace, seed=43)
    track("bass", "ct-bass-2", 1.8, fx=["hp cutoff=40", "lp cutoff=2900"])
    for name, gain, pan in [
        ("kick", 4, 0),
        ("snare", 2.2, -0.015),
        ("clock", -2, 0.2),
        ("crash", 1, -0.32),
        ("toms", -2.5, 0.06),
    ]:
        track(name, "metal-kit-phys", gain, pan, out="room")
    call = {"points": [["0b", 0], ["63.75b", 0], ["64b", 1], ["107b", 1], ["108b", 0]]}
    track(
        "clang",
        "edrum-metalperc",
        -7,
        -0.2,
        [
            "hp cutoff=330",
            "lp cutoff=5700",
            {"type": "gain", "gain": mod("0dB", "auto.hammer", 3.6)},
        ],
        auto={"hammer": call},
    )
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
            {
                "type": "filter",
                "kind": "peak",
                "cutoff": 354,
                "q": 1.19,
                "gain": mod("0dB", "auto.relief", -4.6),
            },
            "lp cutoff=6100",
            "plate kind=lex224 decay=0.4 damp=0.55 mix=0.13",
        ],
        auto={
            "relief": {
                "points": [
                    ["0b", 0],
                    ["95b", 0],
                    ["112b", 0.53],
                    ["288b", 0.4],
                    ["376b", 0.65],
                    ["424b", 0.66],
                    ["456b", 1],
                    ["488b", 1],
                    ["536b", 0.53],
                    ["568b", 0.48],
                    ["592b", 1],
                    ["612b", 1],
                    ["615b", 0],
                ]
            }
        },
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
    # Accent the octave climb, then hand the weight back to the strings.
    tread = [["0b", 0]]
    return_pair = [["0b", 0]]
    for bar in (135, 139):
        for offset, amount in ((2.2, 0), (2.25, 1), (2.36, 1), (2.44, 0)):
            tread.append([f"{4 * bar + offset:g}b", amount])
        for offset, amount in (
            (2.45, 0),
            (2.5, 0.7),
            (2.68, 0.7),
            (2.75, 1),
            (2.94, 1),
            (3, 0),
        ):
            return_pair.append([f"{4 * bar + offset:g}b", amount])
    track(
        "clutch",
        clutch,
        -7,
        0.02,
        [
            "hp cutoff=110",
            "crush bits=10 rate=17000 mix=0.33",
            "lp cutoff=4550",
            {"type": "gain", "gain": mod("0dB", "auto.tread", 5.6)},
        ],
        auto={"tread": {"points": tread}},
    )
    track("swarf", "noinput-matrix", -6, -0.19, ["hp cutoff=360", "lp cutoff=3500"])
    track("wire", "tapstick-sustainer", -9.5, 0.19, ["hp cutoff=265", "lp cutoff=4600"])
    track("clean", "m8-clean-2", -2, -0.12, ["hp cutoff=177", "lp cutoff=6400"])
    # A second clean player on the other side of the room. The wide
    # trail belongs to the first player, not to both of them.
    glass = {
        "extends": "m8-clean-2 fx.0.mix=0.06 fx.1.mix=0 fx.2.mix=0.074 layers.0.pick=0.192 layers.0.pickup=0.228",
        "synth": {"amp": "1ms 175ms .78 31ms"},
    }
    track(
        "glass",
        glass,
        1.2,
        0.32,
        [
            "hp cutoff=198",
            "filter kind=peak cutoff=356 q=1.1 gain=-4.8dB",
            "filter kind=peak cutoff=2170 q=.81 gain=2.7dB",
            "compressor threshold=-21dB ratio=2.1 attack=11ms release=56ms makeup=2dB",
            "lp cutoff=7100",
            {"type": "gain", "gain": mod("0dB", "auto.hide", -4.2)},
        ],
        auto={
            "hide": {
                "points": [
                    ["0b", 1],
                    ["255.95b", 1],
                    ["256b", 0.15],
                    ["272b", 0.15],
                    ["424b", 0],
                ]
            }
        },
        seed=206,
    )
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
    # A ring-modulated tooth over a pulse that slips out from under
    # it. Let the air pressure set the bias of a starved fuzz.
    ratchet = {
        "about": "Rotating phase-distortion teeth with a sprung lower tongue.",
        "synth": {
            "layers": [
                {
                    "type": "czsynth",
                    "czsynth": {
                        "kind": "czring",
                        "dcw": mod(0.22, "expr.edge", 0.67),
                        "detune": 0.33,
                        "env_amt": 0.62,
                        "wave": 0.36,
                        "ring": 0.75,
                        "spread": 0.75,
                    },
                },
                {
                    "wave": "pulse",
                    "width": mod(0.13, "expr.edge", 0.32),
                    "ratio": 0.501,
                    "level": "-8dB",
                },
                "tri level=-4dB",
            ],
            "amp": "1.2ms 86ms .72 14ms",
            "pitch": mod(0, "expr.wheel", 1),
            "filters": [
                {"kind": "lp", "cutoff": mod(1020, "expr.edge", 2.34), "q": 0.94}
            ],
        },
    }
    track(
        "ratchet",
        ratchet,
        -10,
        0.06,
        [
            {
                "type": "fuzz",
                "kind": "velcro",
                "fuzz": 0.76,
                "bias": mod(0.19, "auto.pressure", 0.37),
                "tone": 0.57,
                "sag": 0.38,
                "spread": 0.63,
                "mix": 0.63,
            },
            "hp cutoff=190",
            "filter kind=peak cutoff=369 q=.92 gain=-3.8dB",
            "lp cutoff=5900",
        ],
        auto={"pressure": {"points": pressure}},
        seed=71,
    )
    # Keep the chase in its own short room, away from the long
    # pumping phase sweep on the eleven-step chain.
    track(
        "tongue",
        intake,
        -2,
        0.16,
        [
            "hp cutoff=122",
            "filter kind=peak cutoff=354 q=1.2 gain=-3dB",
            "lp cutoff=5300",
        ],
        seed=177,
    )
    # This answer is close, with no long trail into the next call.
    track(
        "answer",
        {"extends": "m8-clean-2 fx.0.mix=0.06 fx.1.mix=0 fx.2.mix=0.05"},
        8.6,
        -0.2,
        ["hp cutoff=170", "lp cutoff=6100"],
        seed=306,
    )
    # The two players work a volume pedal in time with the drummer.
    # Close the ringing tails before two and four, then open on the
    # stroke. Keep the last pair of Gs out of the pedal pattern.
    pedal = [["0b", 0]]
    for beat in range(145, 175, 2):
        pedal.extend(
            [
                [f"{beat + offset:g}b", value]
                for offset, value in ((-0.275, 0), (-0.185, 1), (-0.025, 1), (0, 0))
            ]
        )
    for voice in tracks:
        if voice["name"] in ("arc", "solo", "answer", "gong"):
            voice.setdefault("auto", {})["heel"] = {"points": pedal}
            voice.setdefault("fx", []).append(
                {"type": "gain", "gain": mod("0dB", "auto.heel", -11)}
            )
        if voice["name"] == "snare":
            voice["auto"] = {
                "crack": {
                    "points": [
                        ["0b", 0],
                        ["144b", 0],
                        ["144.75b", 1],
                        ["174b", 1],
                        ["175b", 0],
                    ]
                }
            }
            voice["fx"] = [{"type": "gain", "gain": mod("0dB", "auto.crack", 3.4)}]
    track("spur", solo, -3.3, -0.18, ["hp cutoff=335", "lp cutoff=6200"], seed=309)
    whip = {
        "synth": {
            "layers": [
                "square",
                "saw ratio=0.5 level=-5dB",
                "sine ratio=2 level=-8dB",
            ],
            "amp": "1ms 49ms .81 9ms",
        }
    }
    track("whip", whip, -2.7, 0.18, ["hp cutoff=295", "lp cutoff=6200"], seed=310)
    # Lean on the first G. The last one has to give way to the snare.
    track(
        "flick",
        solo,
        -4.6,
        -0.18,
        [
            "hp cutoff=335",
            "lp cutoff=6200",
            {"type": "gain", "gain": mod("0dB", "auto.yield", -2.3)},
        ],
        seed=311,
        auto={
            "yield": {
                "points": [["0b", 0], ["88b", 0], ["89b", 1], ["92b", 1], ["93b", 0]]
            }
        },
    )
    track(
        "snap",
        whip,
        -7.5,
        0.18,
        [
            "hp cutoff=295",
            "lp cutoff=6200",
            {"type": "gain", "gain": mod("0dB", "auto.reply", 5.6)},
        ],
        seed=312,
        auto={"reply": {"points": return_pair}},
    )
    # Cut the whole band together. Three short breaths, then
    # leave the last G open into the low F.
    skip = [["0b", 0]]
    for bar in (135, 139):
        for slot in (8, 9, 10):
            pos = bar * 4 + slot / 4
            for dt, amount in ((0.08, 0), (0.12, 1), (0.22, 1), (0.25, 0)):
                skip.append([f"{pos + dt:g}b", amount])

    def voice(layers, amp, **kw):
        return {"synth": {"layers": layers, "amp": amp, **kw}}

    def pump(db):
        return {
            "type": "pump",
            "on": "kick",
            "depth": f"-{db}dB",
            "attack": "2ms",
            "release": "73ms",
        }

    # A one turn brake motor. A thin interval opens into noise under
    # the clamps, and when the palm lifts the two blades beat together.
    track(
        "rotor",
        voice(
            [
                {"name": "ring", "wave": "saw", "level": "-5dB"},
                "saw ratio=1.014 level=-7dB",
                {
                    "wave": "saw",
                    "sync": "ring",
                    "semi": mod(13, "expr.grind", 28),
                    "level": "-3dB",
                },
                {
                    "wave": "pulse",
                    "ratio": 1.998,
                    "width": mod(0.45, "expr.grind", -0.32),
                    "level": "-7dB",
                },
                {"type": "noise", "level": mod("-48dB", "expr.grind", 26)},
            ],
            "1ms 134ms .79 31ms",
            pitch=mod(0, "expr.drop", 1),
            filters=[{"kind": "lp", "cutoff": mod(680, "expr.grind", 3.25), "q": 1.39}],
        ),
        -7,
        0.045,
        [
            "hp cutoff=45",
            "distbox kind=guvnor gain=.76 tight=.46 mid=.53 tone=.68 mix=.86",
            "filter kind=peak cutoff=387 q=1.1 gain=-4.2dB",
            "lp cutoff=6300",
            pump(4),
        ],
        seed=802,
    )
    track(
        "piston",
        voice(
            ["sine", "sine ratio=2.002 level=-3dB", "saw ratio=.998 level=-17dB"],
            "3ms 125ms .74 33ms",
            pitch=mod(0, "expr.drop", 1),
        ),
        -5.4,
        0,
        ["hp cutoff=26", "lp cutoff=186", pump(3.7)],
        seed=803,
    )
    # Independent picks, long enough to smear into the second attack.
    for name, pan, grain, blend, seed in [
        ("tow", -0.98, 0.122, 0.17, 804),
        ("tug", 0.98, 0.203, 0.69, 805),
    ]:
        track(
            name,
            {
                "extends": f"m8-gojira layers.0.pick={grain} layers.0.pickup={grain + 0.03} layers.0.scrape=.28 layers.0.click=.26 fx.1.blend={blend} fx.0.gain=.71 fx.0.presence=.61"
            },
            3.8,
            pan,
            [
                "hp cutoff=91",
                "filter kind=peak cutoff=278 q=.8 gain=-3dB",
                "lp cutoff=5900",
            ],
            seed=seed,
        )
    track(
        "beater",
        voice(
            [
                "sine",
                "sine ratio=1.997 level=-4dB",
                {"type": "noise", "level": mod("-64dB", "env.hit", 58)},
            ],
            "0.2ms 140ms .13 28ms",
            pitch=mod(0, "env.boom", 26),
            env={"boom": "0.1ms 32ms 0 4ms", "hit": "0.1ms 9ms 0 2ms"},
            drive=0.45,
        ),
        -4,
        0,
        ["hp cutoff=31", "lp cutoff=6450"],
        seed=806,
    )
    track(
        "plate",
        "metal-kit-punch",
        9,
        0.02,
        [
            "hp cutoff=120",
            "filter kind=peak cutoff=630 q=1.2 gain=-4dB",
            "compressor threshold=-19dB ratio=4 attack=9ms release=125ms makeup=5dB",
            "reverb kind=room decay=1.12s mix=.38 predelay=15ms",
        ],
        seed=807,
    )
    track(
        "shard",
        "metal-kit-dry",
        4,
        -0.24,
        ["hp cutoff=690", "reverb kind=room decay=.97s mix=.28 predelay=18ms"],
        seed=808,
    )
    track(
        "grate",
        voice(
            [
                {
                    "type": "scrap",
                    "scrap": {
                        "kind": "rail",
                        "strike": 0.87,
                        "decay": 0.23,
                        "rattle": 0.74,
                        "size": 0.7,
                        "grit": 0.82,
                        "spread": 0.92,
                    },
                }
            ],
            "1ms 58ms .16 25ms",
        ),
        -7,
        0.13,
        [
            "hp cutoff=188",
            "distbox kind=shredmaster gain=.67 tight=.5 mid=.68 tone=.74 mix=.63",
            "lp cutoff=5350",
        ],
        seed=809,
    )
    track(
        "vent",
        voice(
            [
                {"type": "noise", "level": "-6dB"},
                "saw ratio=3.029 level=-11dB",
                "saw ratio=5.017 level=-12dB",
            ],
            "28ms 285ms .64 86ms",
            filters=[{"kind": "bp", "cutoff": mod(440, "expr.sweep", 3.27), "q": 1.46}],
        ),
        -10,
        0.36,
        [
            "hp cutoff=250",
            "flanger kind=jet rate=.72 depth=.65 manual=.5 feedback=.48 spread=.93 warmth=.4 mix=.54",
            "reverb kind=room decay=.96s mix=.43 predelay=24ms",
            pump(7),
        ],
        seed=810,
    )
    track(
        "wash",
        voice(
            [
                "saw unison=4 detune=.31 spread=.92",
                "saw ratio=1.502 level=-5dB",
                {"type": "noise", "level": "-18dB"},
            ],
            "110ms 630ms .61 60ms",
            pitch=mod(0, "env.sink", -12),
            env={"sink": "920ms 67ms 1 29ms"},
        ),
        -11,
        0,
        [
            "hp cutoff=80",
            "distbox kind=guvnor gain=.79 tight=.28 mid=.62 tone=.57 mix=.72",
            "lp cutoff=2630",
            pump(6),
        ],
        seed=811,
    )
    # Build a separate room for the ringing strings. Duck them on
    # the pick, bring them forward as the drum tail starts to fade.
    for label, pan, pick, seed in [
        ("rust", -0.95, 0.127, 812),
        ("oxide", 0.95, 0.19, 813),
    ]:
        track(
            label,
            {
                "extends": f"m8-gojira layers.0.pick={pick} layers.0.pickup={pick + 0.01} layers.0.scrape=.22 fx.0.gain=.82 fx.0.presence=.77 fx.1.blend={0.72 if seed == 812 else 0.23}"
            },
            1.3,
            pan,
            [
                "hp cutoff=136",
                "filter kind=peak cutoff=580 q=.89 gain=-5dB",
                "lp cutoff=5100",
                "reverb kind=room decay=.8s mix=.26 predelay=9ms",
                pump(8),
            ],
            seed=seed,
        )
    track(
        "steam",
        "metal-kit-punch",
        2,
        0.27,
        [
            "hp cutoff=890",
            "reverb kind=room decay=1.17s mix=.39 predelay=11ms",
            pump(3),
        ],
        seed=814,
    )
    # Let air into three. Half the chain is pushing across this beat,
    # so clear the last part of the preceding sixteenth only.
    air = [["0b", 0]]
    for b in (*range(1, 16), *range(52, 60), *range(72, 94), *range(134, 142)):
        for off, v in ((-0.2, 0), (-0.135, 1), (-0.015, 1), (0.003, 0)):
            air.append([f"{b * 4 + 2 + off:g}b", v])
    for b in range(142, 154):
        for off, v in ((-0.205, 0), (-0.13, 0.72), (-0.018, 0.72), (0, 0)):
            air.append([f"{b * 4 + 2 + off:g}b", v])
    for tr in tracks:
        if tr["name"] in ("intake", "spur", "whip", "arc", "clutch"):
            tr.setdefault("auto", {})["body"] = {
                "points": [
                    ["0b", 0],
                    ["1.6b", 0],
                    ["2b", 1],
                    ["239.75b", 1],
                    ["240b", 0],
                    ["287.75b", 0],
                    ["288b", 1],
                    ["419.9b", 1],
                    ["420b", 0],
                    ["439.75b", 0],
                    ["440b", 1],
                    ["614.9b", 1],
                    ["615b", 0],
                ]
            }
            cut = {
                "intake": -7.5,
                "spur": -4.8,
                "whip": -6.2,
                "arc": -3.1,
                "clutch": -3.2,
            }[tr["name"]]
            tr.setdefault("fx", []).append(
                {"type": "gain", "gain": mod("0dB", "auto.body", cut)}
            )
    # Drop the drone just where each bright reply crosses the chain.
    gap = [["0b", 0]]
    for turn in (0, 1, 2, 3, 8, 9, 10, 11):
        pos = 72 * 4 + (turn * 11 + 6) / 4
        for dt, v in ((-0.16, 0), (-0.04, 1), (0.16, 1), (0.25, 0)):
            gap.append([f"{pos + dt:g}b", v])
    for tr in tracks:
        if tr["name"] in ("rust", "oxide", "vent", "wash", "steam"):
            tr.setdefault("auto", {})["gap"] = {"points": gap}
            tr.setdefault("fx", []).append(
                {"type": "gain", "gain": mod("0dB", "auto.gap", -7.5)}
            )
    for name, pan, pick, mic, gain, seed in [
        ("bevel", -0.95, 0.094, 0.21, 5.1, 821),
        ("knuckle", 0.93, 0.187, 0.79, 4.9, 822),
        ("shout", 0.1, 0.118, 0.58, 7.5, 823),
        ("howl", -0.25, 0.139, 0.43, 7.6, 830),
        ("whistle", 0.29, 0.204, 0.58, 10.7, 831),
    ]:
        track(
            name,
            {
                "extends": f"m8-gojira layers.0.pick={pick} layers.0.pickup={pick + 0.017} layers.0.scrape=.23 layers.0.click=.34 fx.0.sag=.71 fx.0.presence=.63 fx.0.gain=.73 fx.1.blend={mic}",
                "synth": {"amp": "1ms 0 1 19ms", "pitch": mod(0, "expr.pull", 1)},
            },
            gain,
            pan,
            [
                "hp cutoff=85",
                "filter kind=peak cutoff=319 q=1 gain=-3.6dB",
                "lp cutoff=5640",
                "reverb kind=room decay=.4s mix=.12 predelay=11ms",
            ],
            seed=seed,
        )
    track(
        "roll",
        {
            "synth": {
                "layers": [
                    {"wave": "saw", "name": "hub", "level": "-6dB"},
                    {
                        "wave": "saw",
                        "sync": "hub",
                        "semi": mod(3, "expr.lip", 23),
                        "level": "-7dB",
                    },
                    "sine ratio=1.002",
                    "pulse width=.36 ratio=1.99 level=-9dB",
                ],
                "filters": [
                    {"kind": "lp", "cutoff": mod(216, "expr.lip", 2.56), "q": 1.06}
                ],
                "amp": "2ms 133ms .71 21ms",
                "pitch": mod(0, "expr.pull", 1),
            }
        },
        -3.1,
        -0.04,
        [
            "hp cutoff=41",
            "distbox kind=shredmaster gain=.59 tight=.45 tone=.63 mid=.48 mix=.76",
            "lp cutoff=2350",
        ],
        seed=824,
    )
    track(
        "round",
        {
            "synth": {
                "layers": [
                    "sine",
                    "sine ratio=2.003 level=-5dB",
                    {
                        "wave": "triangle",
                        "ratio": 3.007,
                        "level": mod("-18dB", "expr.strike", 13),
                    },
                    "saw ratio=1.008 level=-10dB",
                ],
                "filters": [
                    {"kind": "lp", "cutoff": mod(126, "expr.strike", 3.27), "q": 1.16}
                ],
                "env": {"drop": "1ms 25ms 0 5ms"},
                "amp": "1ms 139ms .56 28ms",
                "pitch": mod(0, "env.drop", 11),
            }
        },
        -2.9,
        0,
        ["hp cutoff=35", "lp cutoff=1300"],
        seed=825,
    )
    track(
        "scrape",
        {
            "synth": {
                "layers": [
                    {
                        "type": "scrap",
                        "scrap": {
                            "kind": "rail",
                            "strike": 0.83,
                            "size": 0.38,
                            "rattle": 0.48,
                            "grit": 0.86,
                            "spread": 0.81,
                            "decay": 0.18,
                        },
                    },
                    {"type": "noise", "level": mod("-29dB", "expr.pick", 24)},
                ],
                "amp": ".4ms 38ms .25 17ms",
                "filters": [
                    {"kind": "bp", "cutoff": mod(681, "expr.pick", 2.41), "q": 0.94}
                ],
            }
        },
        -0.9,
        0.13,
        [
            "hp cutoff=347",
            "distbox kind=guvnor gain=.59 tight=.44 tone=.54 mid=.61 mix=.52",
        ],
        seed=826,
    )
    track(
        "crack",
        "metal-kit-phys",
        6,
        0.03,
        [
            "hp cutoff=129",
            "filter kind=peak cutoff=686 q=1.2 gain=-5.3dB",
            "compressor threshold=-19dB ratio=4 attack=11ms release=99ms makeup=3dB",
            "reverb kind=room decay=.43s mix=.27 predelay=12ms",
        ],
        seed=827,
    )
    track(
        "heel",
        "metal-kit-phys",
        6,
        0,
        [
            "hp cutoff=33",
            "filter kind=peak cutoff=75 q=.87 gain=2.1dB",
            "lp cutoff=3800",
        ],
        seed=828,
    )
    track(
        "reed",
        {
            "synth": {
                "layers": [
                    "saw unison=3 detune=.11 spread=.6",
                    "saw ratio=.502 level=-5dB",
                    "sine ratio=2 level=-11dB",
                ],
                "filters": [
                    {"kind": "lp", "cutoff": mod(1390, "env.hiss", 1.75), "q": 0.91}
                ],
                "env": {"hiss": "1ms 43ms 0 8ms"},
                "amp": "1ms 53ms .74 15ms",
                "pitch": mod(0, "expr.pull", 1),
            }
        },
        1.5,
        -0.31,
        ["hp cutoff=368", "lp cutoff=5450"],
        seed=829,
    )
    # Let the snare have the three. The paired reply speaks one
    # sixteenth before the low grip; both need a fresh attack.
    space = [["0b", 0]]
    places = {}
    for bar in range(1, 12):
        for k in (0, 1, 4, 7, 9, 12):
            if bar == 3 and k > 4:
                continue
            places[bar * 16 + k] = 0.89 if k == 1 else 0.67
    for bar in range(72, 83):
        for k in (0, 4, 12):
            places[bar * 16 + k] = 0.74
        for k in range(16):
            turn, phase = divmod((bar - 72) * 16 + k, 11)
            if phase == 0:
                places[bar * 16 + k] = 0.91
            if phase == 6 and turn in (0, 1, 2, 3, 8, 9, 10, 11):
                places[bar * 16 + k] = 1.47 if turn in (1, 9) else 1.13
    for pos, depth in sorted(places.items()):
        if pos % 16 == 8:
            continue
        for off, val in (
            (-0.9 if depth > 1.4 else -0.76, 0),
            (-0.71 if depth > 1.4 else -0.54, depth),
            (-0.064, depth),
            (0, 0),
        ):
            space.append([f"{(pos + off) / 4:.7f}b", val])
    for name, pan, pick, mic, gain, seed in [
        ("biteL", -0.82, 0.103, 0.25, 7.4, 831),
        ("biteR", 0.87, 0.179, 0.69, 7.1, 832),
        ("peal", 0.36, 0.138, 0.46, 6.1, 833),
    ]:
        track(
            name,
            {
                "extends": f"m8-gojira layers.0.pick={pick} layers.0.pickup={pick + 0.012} layers.0.scrape=.19 layers.0.click=.37 fx.0.sag=.67 fx.0.presence=.69 fx.0.gain=.74 fx.1.blend={mic}",
                "synth": {"amp": "1ms 0 1 27ms", "pitch": mod(0, "expr.bend", 1)},
            },
            gain,
            pan,
            [
                "hp cutoff=92",
                "filter kind=peak cutoff=307 q=1 gain=-3.3dB",
                "lp cutoff=5530",
                "reverb kind=room decay=.48s mix=.17 predelay=11ms",
            ],
            seed=seed,
        )
    track(
        "husk",
        voice(
            [
                {"wave": "saw", "name": "fly", "level": "-5dB"},
                {
                    "wave": "saw",
                    "sync": "fly",
                    "semi": mod(3, "expr.edge", 25),
                    "level": "-6dB",
                },
                "pulse width=.36 ratio=.992 level=-7dB",
                "sine ratio=2.007 level=-4dB",
            ],
            "1ms 128ms .71 26ms",
            pitch=mod(0, "expr.bend", 1),
            filters=[{"kind": "lp", "cutoff": mod(328, "expr.edge", 3.55), "q": 1.21}],
        ),
        -2.7,
        0.11,
        [
            "hp cutoff=65",
            "distbox kind=guvnor gain=.66 tight=.53 tone=.58 mid=.61 mix=.71",
            "lp cutoff=3870",
        ],
        seed=834,
    )
    track(
        "lift",
        voice(
            [
                "pulse width=.36 ratio=1.003 level=-5dB",
                "saw ratio=.997 level=-5dB",
                "saw ratio=.501 level=-7dB",
                "sine ratio=2.01 level=-10dB",
            ],
            "2ms 103ms .76 48ms",
            pitch=mod(0, "expr.curl", 1),
            filters=[{"kind": "lp", "cutoff": mod(592, "expr.hot", 2.85), "q": 1.48}],
        ),
        -0.3,
        -0.22,
        [
            "hp cutoff=154",
            "distbox kind=shredmaster gain=.49 tight=.57 mid=.51 tone=.67 mix=.53",
            "lp cutoff=4960",
            "reverb kind=room decay=.61s mix=.28 predelay=16ms",
        ],
        seed=835,
    )
    track(
        "boot",
        voice(
            ["sine", "sine ratio=2.008 level=-4dB", "saw ratio=.993 level=-8dB"],
            "1ms 107ms .71 21ms",
            pitch=mod(0, "expr.lurch", 1),
            filters=[{"kind": "lp", "cutoff": mod(201, "expr.push", 3.13), "q": 1.19}],
        ),
        -1.5,
        0,
        ["hp cutoff=39", "lp cutoff=1730"],
        seed=836,
    )
    track(
        "bell",
        "metal-kit-phys",
        7,
        0.02,
        [
            "hp cutoff=111",
            "filter kind=peak cutoff=563 q=1.31 gain=-4.7dB",
            "compressor threshold=-18dB ratio=3.8 attack=13ms release=104ms makeup=3dB",
            "reverb kind=room decay=.72s mix=.29 predelay=14ms",
        ],
        seed=837,
    )
    track(
        "clog", "metal-kit-phys", 6.4, 0, ["hp cutoff=37", "lp cutoff=3860"], seed=838
    )
    # Between the two swells thin the extra stacks, then get
    # them out of the way of the fourth-beat octave altogether.
    peel = [["0b", 0]]
    push = [["0b", 0]]
    for b in range(85, 93):
        for slot, g in (
            (-0.39, 0 if b == 85 else 0.94),
            (0, 0.62),
            (8, 0.62),
            (9.53, 1),
            (15.46, 0.94),
        ):
            peel.append([f"{b * 4 + slot / 4:.7f}b", g])
        points = {0: 0.91, 4: 0.87, 12: 1}
        if b < 92:
            points.update({10: 1})
        for s in range(16):
            if s != 8 and ((b - 72) * 16 + s) % 11 == 0:
                points.setdefault(s, 0.77)
        for s in ((0, 5), (0,), (0, 3, 6), (4,))[(b - 85) % 4]:
            points[s] = 1
        for s, g in sorted(points.items()):
            for offset, v in ((-0.74, 0), (-0.52, g), (-0.057, g), (0, 0)):
                push.append([f"{b * 4 + (s + offset) / 4:.7f}b", v])
    # Get off the last step before the whole machine comes back.
    for offset, v in ((-0.75, 0), (-0.53, 0.85), (-0.05, 0.85), (0, 0)):
        push.append([f"{372 + offset / 4:.7f}b", v])
    peel.append(["372b", 0])
    for tr in tracks:
        if tr["name"] in (
            "tow",
            "tug",
            "piston",
            "grate",
            "rotor",
            "wire",
            "clock",
            "shard",
            "vent",
        ):
            tr.setdefault("auto", {})["peel"] = {"points": peel}
            tr.setdefault("fx", []).append(
                {
                    "type": "gain",
                    "gain": mod(
                        "0dB",
                        "auto.peel",
                        -23 if tr["name"] in ("wire", "grate", "tow", "tug") else -13,
                    ),
                }
            )
    for name, pan, seed, grip, body, gain in [
        ("runnerL", -0.91, 811, 0.094, 0.25, 8.3),
        ("runnerR", 0.91, 812, 0.158, 0.72, 7.8),
        ("keel", 0.27, 813, 0.117, 0.62, 6.7),
    ]:
        track(
            name,
            {
                "extends": f"m8-gojira layers.0.pick={grip} layers.0.pickup={grip + 0.018} layers.0.scrape=.19 layers.0.click=.37 fx.0.sag=.63 fx.0.gain=.69 fx.0.presence=.77 fx.1.blend={body}",
                "synth": {"amp": "1ms 0 1 18ms", "pitch": mod(0, "expr.dive", 1)},
            },
            gain,
            pan,
            [
                "hp cutoff=80",
                "filter kind=peak cutoff=342 q=1.14 gain=-3.6dB",
                "lp cutoff=5370",
            ],
            seed=seed,
        )
    track(
        "follower",
        {
            "synth": {
                "layers": [
                    {"wave": "saw", "name": "hub", "level": "-6dB"},
                    {
                        "wave": "saw",
                        "sync": "hub",
                        "semi": mod(5, "expr.catch", 26),
                        "level": "-5dB",
                    },
                    "pulse width=.31 ratio=.994 level=-6dB",
                    "sine ratio=2.004 level=-4dB",
                ],
                "amp": "1ms 81ms .78 16ms",
                "pitch": mod(0, "expr.dive", 1),
                "filters": [
                    {"kind": "lp", "cutoff": mod(452, "expr.catch", 3.04), "q": 1.33}
                ],
            }
        },
        -2.1,
        -0.11,
        [
            "hp cutoff=68",
            "distbox kind=guvnor gain=.56 tight=.61 mid=.58 tone=.62 mix=.59",
            "lp cutoff=3910",
        ],
        seed=814,
    )
    track(
        "fuse",
        {
            "synth": {
                "layers": [
                    "saw level=-6dB",
                    "pulse width=.36 ratio=.995 level=-5dB",
                    "sine ratio=1.998 level=-4dB",
                    "sine ratio=3.01 level=-7dB",
                    "saw ratio=.503 level=-6dB",
                ],
                "amp": "1ms 123ms .67 23ms",
                "pitch": mod(0, "expr.rollup", 1),
                "filters": [
                    {"kind": "lp", "cutoff": mod(664, "expr.airway", 2.97), "q": 1.35}
                ],
            }
        },
        -0.4,
        -0.21,
        [
            "hp cutoff=161",
            "distbox kind=shredmaster gain=.48 tight=.48 mid=.62 tone=.57 mix=.49",
            "lp cutoff=5320",
            "reverb kind=room decay=.48s predelay=12ms mix=.18",
        ],
        seed=815,
    )
    track(
        "trailer",
        {
            "synth": {
                "layers": [
                    "sine",
                    "saw ratio=.995 level=-10dB",
                    "sine ratio=2.01 level=-4dB",
                ],
                "amp": "1ms 94ms .58 17ms",
                "pitch": mod(0, "expr.dropout", 1),
            }
        },
        -2.1,
        0,
        ["hp cutoff=37", "lp cutoff=1130"],
        seed=816,
    )
    track("hob", "metal-kit-phys", 6.6, 0, ["hp cutoff=39", "lp cutoff=4510"], seed=817)
    track(
        "hull",
        "metal-kit-phys",
        8.6,
        0.04,
        [
            "hp cutoff=92",
            "filter kind=peak cutoff=229 q=1.1 gain=2.8dB",
            "filter kind=peak cutoff=519 q=1.2 gain=-3.5dB",
            "compressor threshold=-18dB ratio=4 attack=16ms release=103ms makeup=3dB",
            "reverb kind=room decay=.55s mix=.21 predelay=14ms",
        ],
        seed=818,
    )
    thin = [["0b", 0], ["383.85b", 0], ["384b", 1], ["415.12b", 1], ["416b", 0]]
    for tr in tracks:
        if tr["name"] in (
            "tow",
            "tug",
            "grate",
            "rotor",
            "shard",
            "plate",
            "beater",
            "floor",
            "solo",
        ):
            tr.setdefault("auto", {})["duck"] = {"points": thin}
            tr.setdefault("fx", []).append(
                {
                    "type": "gain",
                    "gain": mod(
                        "0dB",
                        "auto.duck",
                        -16.2
                        if tr["name"] in ("grate", "shard")
                        else -6.3
                        if tr["name"] == "plate"
                        else -4.1
                        if tr["name"] in ("solo", "floor", "beater")
                        else -10.1,
                    ),
                }
            )
    # One high C Eb F between the two low dives. Give the ringing
    # snare its body back and clear the saw out of the way.
    singout = [
        ["0b", 0],
        ["399.7b", 0],
        ["399.94b", 1],
        ["401.78b", 1],
        ["401.99b", 0],
        ["407.87b", 0],
        ["408b", 0.7],
        ["409.65b", 0.7],
        ["409.92b", 0],
    ]
    for tr in tracks:
        name = tr["name"]
        if name in ("solo", "fuse", "grate", "rotor", "beater", "floor", "trailer"):
            tr.setdefault("auto", {})["singout"] = {"points": singout}
            tr.setdefault("fx", []).append(
                {
                    "type": "gain",
                    "gain": mod(
                        "0dB",
                        "auto.singout",
                        9.6 if name == "solo" else -18 if name == "fuse" else -4.3,
                    ),
                }
            )
    clutchpoints = [["0b", 0]]
    for b in range(96, 104):
        ticks = (
            {0, 3, 4, 5, 6, 8, 10, 12, 13}
            if b < 98
            else {0, 1, 2, 4, 5, 7, 8, 9, 10, 12, 13}
            if b < 102
            else {0, 3, 4, 5, 8, 10, 12, 13}
        )
        for s in sorted(ticks):
            depth = 1.3 if s in (4, 12) else 0.91 if s in (1, 6, 7, 9) else 1.13
            for off, g in ((-0.81, 0), (-0.57, depth), (-0.04, depth), (0, 0)):
                clutchpoints.append([f"{4 * b + (s + off) / 4:.7f}b", g])
    for name, pan, seed, grip, body, gain in [
        ("archL", -0.97, 861, 0.082, 0.23, 9.4),
        ("archR", 0.97, 862, 0.195, 0.74, 9.1),
    ]:
        track(
            name,
            {
                "extends": f"m8-gojira layers.0.pick={grip} layers.0.pickup={grip + 0.014} layers.0.scrape=.17 layers.0.click=.42 fx.0.sag=.65 fx.0.gain=.73 fx.0.presence=.7 fx.1.blend={body}",
                "synth": {"amp": "1ms 0 1 20ms", "pitch": mod(0, "expr.heave", 1)},
            },
            gain,
            pan,
            [
                "hp cutoff=69",
                "filter kind=peak cutoff=312 q=1.2 gain=-3.4dB",
                "lp cutoff=5530",
            ],
            seed=seed,
        )
    track(
        "under",
        {
            "synth": {
                "layers": [
                    "sine level=-2dB",
                    "sine ratio=2.002 level=-5dB",
                    "sine ratio=3.005 level=-9dB",
                    "pulse width=.41 ratio=.998 level=-11dB",
                ],
                "amp": "4ms 223ms .69 36ms",
                "pitch": mod(0, "expr.heave", 1),
                "filters": [
                    {"kind": "lp", "cutoff": mod(298, "expr.rounding", 2.67), "q": 0.98}
                ],
            }
        },
        -9.6,
        0,
        ["hp cutoff=38", "lp cutoff=1550"],
        seed=863,
    )
    track(
        "hollow",
        {
            "synth": {
                "layers": [
                    "sine level=-4dB",
                    "sine ratio=2.004 level=-8dB",
                    "sine ratio=4.013 level=-12dB",
                    "triangle ratio=.996 level=-7dB",
                ],
                "amp": "1ms 104ms .19 24ms",
                "pitch": mod(0, "expr.heave", 1),
            }
        },
        -9.3,
        0.13,
        ["hp cutoff=93", "reverb kind=room decay=.46s mix=.24 predelay=21ms"],
        seed=864,
    )
    track(
        "post",
        {
            "synth": {
                "layers": [
                    "sine level=-1dB",
                    "sine ratio=2.006 level=-4dB",
                    "saw ratio=.996 level=-8dB",
                ],
                "amp": "1ms 117ms .67 17ms",
                "pitch": mod(0, "expr.heave", 1),
            }
        },
        -1.4,
        0,
        ["hp cutoff=36", "lp cutoff=1180"],
        seed=865,
    )
    track(
        "spire",
        {
            "synth": {
                "layers": [
                    {"wave": "saw", "level": "-6dB", "name": "pillar"},
                    {
                        "wave": "saw",
                        "sync": "pillar",
                        "semi": mod(4, "expr.spreadout", 24),
                        "level": "-5dB",
                    },
                    "pulse width=.29 ratio=.996 level=-7dB",
                    "sine ratio=2.004 level=-5dB",
                    "sine ratio=3.002 level=-7dB",
                ],
                "amp": "4ms 143ms .86 19ms",
                "pitch": mod(0, "expr.heave", 1),
                "filters": [
                    {
                        "kind": "lp",
                        "cutoff": mod(518, "expr.spreadout", 3.34),
                        "q": 1.17,
                    }
                ],
            }
        },
        -0.92,
        -0.16,
        [
            "hp cutoff=94",
            "distbox kind=shredmaster gain=.54 mid=.58 tone=.62 tight=.57 mix=.51",
            "lp cutoff=4810",
        ],
        seed=866,
    )
    track(
        "hinge", "metal-kit-phys", 7.4, 0, ["hp cutoff=39", "lp cutoff=4580"], seed=867
    )
    track(
        "knell",
        "metal-kit-phys",
        6.6,
        0.05,
        [
            "hp cutoff=101",
            "filter kind=peak cutoff=258 q=1.32 gain=2.2dB",
            "reverb kind=room decay=.48s mix=.24 predelay=16ms",
        ],
        seed=868,
    )
    for tr in tracks:
        name = tr["name"]
        # One low scoop steps out from under the quiet Eb.
        if name in (
            "archL",
            "archR",
            "post",
            "spire",
            "rotor",
            "piston",
            "tow",
            "tug",
            "solo",
        ):
            tr.setdefault("auto", {})["cutaway"] = {
                "points": [
                    ["0b", 0],
                    ["449.93b", 0],
                    ["450.19b", 0.32],
                    ["450.45b", 1],
                    ["451.46b", 1],
                    ["451.79b", 0],
                ]
            }
            tr.setdefault("fx", []).append(
                {
                    "type": "gain",
                    "gain": mod("0dB", "auto.cutaway", 3.9 if name == "solo" else -11),
                }
            )
        if name == "arc":
            tr.setdefault("auto", {})["submerge"] = {
                "points": [
                    ["0b", 0],
                    ["427.88b", 0],
                    ["428b", 1],
                    ["435.88b", 1],
                    ["436b", 0],
                ]
            }
            tr.setdefault("fx", []).append(
                {"type": "gain", "gain": mod("0dB", "auto.submerge", -24)}
            )
        if name in (
            "tow",
            "tug",
            "rotor",
            "shard",
            "grate",
            "clock",
            "solo",
            "archL",
            "archR",
            "spire",
            "floor",
            "piston",
        ):
            cut = [["0b", 0], ["439.87b", 0], ["440b", 0.49]]
            for b in range(110, 114):
                for tick in ((7, 11), (8, 12), (5, 10), (7, 10, 13))[b - 110]:
                    for off, h in ((-1.09, 0.45), (-0.41, 1), (0.92, 1), (1.53, 0.45)):
                        cut.append([f"{b * 4 + (tick + off) / 4:.7f}b", h])
            cut.extend(
                [
                    ["456b", 0],
                    ["457.24b", 0],
                    ["457.47b", 1],
                    ["458.21b", 1],
                    ["458.49b", 0],
                ]
            )
            tr.setdefault("auto", {})["reveal"] = {"points": cut}
            tr.setdefault("fx", []).append(
                {
                    "type": "gain",
                    "gain": mod(
                        "0dB",
                        "auto.reveal",
                        5.3
                        if name == "solo"
                        else -14.5
                        if name in ("rotor", "shard", "grate")
                        else -8.6
                        if name in ("tow", "tug", "clock")
                        else -5.2,
                    ),
                }
            )
    downstroke = [["0b", 0]]
    for b in range(107, 115):
        strokes = (
            {0, 8, 11, 12, 14},
            {0, 5, 8, 10, 11, 14},
            {0, 6, 7, 9, 10, 13, 15},
            {0, 4, 7, 8, 11, 12, 14},
            {0, 4, 8, 12, 14},
            {0, 4, 5, 6, 8, 10, 12, 14},
            {0, 4, 7, 8, 10, 12, 13, 14},
            {0, 4, 6, 7, 8},
        )[b - 107]
        for s in sorted(strokes):
            depth = (
                1.23
                if s == 0 or (b == 114 and s >= 6)
                else 1.47
                if b in (107, 108) and s in (8, 11, 14)
                else 0.62
                if b < 110
                else 0.96
            )
            for off, g in ((-9, 0), (-6.8, depth), (-0.45, depth), (0, 0)):
                downstroke.append([f"{b * 4 + (12 * s + off) / 48:.7f}b", g])
    for name, pan, seed, grip, mic, gain in [
        ("pressL", -0.98, 921, 0.086, 0.26, 9.5),
        ("pressR", 0.96, 922, 0.17, 0.72, 9.1),
    ]:
        track(
            name,
            {
                "extends": f"m8-gojira layers.0.pick={grip} layers.0.pickup={grip + 0.018} layers.0.scrape=.22 layers.0.click=.36 fx.0.gain=.74 fx.0.sag=.71 fx.0.presence=.71 fx.1.blend={mic}",
                "synth": {"amp": "1ms 0 1 16ms", "pitch": mod(0, "expr.teardown", 1)},
            },
            gain,
            pan,
            [
                "hp cutoff=71",
                "filter kind=peak cutoff=331 q=1.16 gain=-3.2dB",
                "lp cutoff=5320",
            ],
            seed=seed,
        )
    track(
        "socket",
        {
            "synth": {
                "layers": [
                    "sine",
                    "sine ratio=2.008 level=-5dB",
                    "pulse width=.29 ratio=.999 level=-8dB",
                ],
                "amp": "1ms 105ms .69 12ms",
                "pitch": mod(0, "expr.teardown", 1),
            }
        },
        -1.76,
        0,
        ["hp cutoff=33", "lp cutoff=830"],
        seed=923,
    )
    track(
        "notch",
        {
            "synth": {
                "layers": [
                    {"name": "pawl", "wave": "saw", "level": "-4dB"},
                    {
                        "wave": "saw",
                        "sync": "pawl",
                        "semi": mod(4, "expr.jawbone", 23),
                        "level": "-5dB",
                    },
                    "pulse width=.31 ratio=.994 level=-6dB",
                    "sine ratio=2.006 level=-5dB",
                ],
                "amp": "1ms 128ms .89 13ms",
                "pitch": mod(0, "expr.teardown", 1),
                "filters": [
                    {"kind": "lp", "cutoff": mod(418, "expr.jawbone", 3.24), "q": 1.22}
                ],
            }
        },
        0.2,
        0.08,
        [
            "hp cutoff=73",
            "distbox kind=shredmaster gain=.58 tone=.57 mid=.62 tight=.67 mix=.67",
            "lp cutoff=4620",
        ],
        seed=924,
    )
    for name, pan, seed, gain, ratio in [
        ("strike", -0.44, 925, -0.6, 2.76),
        ("spurion", 0.49, 926, -3.3, 3.96),
    ]:
        track(
            name,
            {
                "synth": {
                    "layers": [
                        "sine",
                        "sine ratio=2.002 level=-5dB",
                        {
                            "wave": "sine",
                            "ratio": ratio,
                            "level": mod("-18dB", "expr.chip", 15),
                        },
                        "sine ratio=5.31 level=-11dB",
                        "tri ratio=.998 level=-7dB",
                    ],
                    "amp": ".4ms 53ms .21 19ms",
                    "pitch": mod(0, "expr.chip", 0.36),
                }
            },
            gain,
            pan,
            [
                "hp cutoff=182",
                "filter kind=peak cutoff=1670 q=1.25 gain=2dB",
                "reverb kind=room decay=.29s mix=.18 predelay=8ms",
            ],
            seed=seed,
        )
    track(
        "stamp", "metal-kit-phys", 7.4, 0, ["hp cutoff=36", "lp cutoff=3760"], seed=927
    )
    track(
        "stave",
        "metal-kit-phys",
        9.4,
        -0.06,
        [
            "hp cutoff=108",
            "filter kind=peak cutoff=228 q=1.27 gain=3.1dB",
            "compressor threshold=-18dB ratio=4 attack=12ms release=85ms makeup=3dB",
            "reverb kind=room decay=.41s mix=.21 predelay=11ms",
        ],
        seed=928,
    )
    for tr in tracks:
        name = tr["name"]
        if name in (
            "left",
            "right",
            "bass",
            "piston",
            "rotor",
            "ratchet",
            "solo",
            "clock",
            "shard",
            "beater",
        ):
            amt = (
                -25
                if name in ("left", "right", "bass", "piston", "rotor")
                else -13
                if name in ("ratchet", "beater")
                else -7.6
            )
            tr.setdefault("auto", {})["crimp"] = {
                "points": [
                    ["0b", 0],
                    ["499.88b", 0],
                    ["500b", 1],
                    ["501.79b", 1],
                    ["501.98b", 0],
                    ["521.83b", 0],
                    ["521.98b", 1],
                    ["523.9b", 1],
                    ["524b", 0.54 if name == "solo" else 1],
                    ["525.83b", 0.54 if name == "solo" else 1],
                    ["526b", 1],
                    ["531.75b", 1],
                    ["531.97b", 0],
                ]
            }
            tr.setdefault("fx", []).append(
                {"type": "gain", "gain": mod("0dB", "auto.crimp", amt)}
            )
    chisel = [["0b", 0]]
    for b, slots in [
        (125, (0, 1, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 14)),
        (126, (0,)),
        (130, (8, 10, 11, 12, 13, 14)),
        (131, (0, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15)),
        (132, (0, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15)),
        (133, (0,)),
    ]:
        for s in slots:
            lag = 1 if s in (4, 12) else 0
            depth = 1.71 if s % 4 == 0 else 1.17 if s in (3, 7, 10, 13) else 0.95
            if b in (130, 132) and s == 12:
                depth = 1.96
            if b in (131, 132) and s in (3, 6, 10, 13, 15):
                depth = 1.5
            width = (
                9.8
                if b in (130, 132) and s == 12
                else 8.5
                if b in (131, 132) and s in (3, 6, 10, 13, 15)
                else 6.5
            )
            for off, h in [(-width - 1.75, 0), (-width, depth), (-0.5, depth), (0, 0)]:
                chisel.append([f"{4 * b + (s * 12 + lag + off) / 48:.8f}b", h])
    for name, pan, seed, grip, mic, gain in [
        ("chipL", -0.8, 927, 0.094, 0.21, 10.7),
        ("chipR", 0.8, 928, 0.18, 0.69, 11.5),
    ]:
        track(
            name,
            {
                "extends": f"m8-gojira layers.0.pick={grip} layers.0.pickup={grip + 0.031} layers.0.scrape=.12 layers.0.click=.51 fx.0.gain=.59 fx.0.sag=.38 fx.0.presence=.71 fx.1.blend={mic}",
                "synth": {"amp": "1ms 0 1 9ms", "pitch": mod(0, "expr.bitepin", 1)},
            },
            gain,
            pan,
            [
                "hp cutoff=152",
                "filter kind=peak cutoff=2260 q=1.21 gain=2dB",
                "lp cutoff=6200",
            ],
            seed=seed,
        )
    track(
        "glasspin",
        {
            "synth": {
                "layers": [
                    "sine",
                    "sine ratio=2.001 level=-4dB",
                    "sine ratio=2.742 level=-8dB",
                    {
                        "wave": "sine",
                        "ratio": 4.17,
                        "level": mod("-17dB", "expr.sparkedge", 15),
                    },
                ],
                "amp": "1ms 99ms .37 37ms",
                "pitch": mod(0, "expr.bitepin", 1),
            }
        },
        5.9,
        -0.56,
        ["hp cutoff=206", "reverb kind=room decay=.6s mix=.21 predelay=12ms"],
        seed=929,
    )
    track(
        "buzzpin",
        {
            "synth": {
                "layers": [
                    {
                        "wave": "pulse",
                        "width": 0.28,
                        "name": "sparkmaster",
                        "level": "-3dB",
                    },
                    {
                        "wave": "saw",
                        "sync": "sparkmaster",
                        "semi": mod(4, "expr.sparkedge", 18),
                        "level": "-4dB",
                    },
                    "sine ratio=1.998 level=-3dB",
                ],
                "amp": "1ms 43ms .78 11ms",
                "pitch": mod(0, "expr.bitepin", 1),
                "filters": [
                    {
                        "kind": "lp",
                        "cutoff": mod(1140, "expr.sparkedge", 2.25),
                        "q": 1.32,
                    }
                ],
            }
        },
        0.8,
        0.39,
        ["hp cutoff=181", "lp cutoff=6010"],
        seed=930,
    )
    track(
        "anvil",
        {
            "synth": {
                "layers": [
                    "sine",
                    "sine ratio=1.999 level=-3dB",
                    "tri ratio=3.001 level=-7dB",
                    "pulse width=.18 ratio=2.002 level=-14dB",
                ],
                "amp": "2ms 103ms .64 17ms",
                "pitch": mod(0, "expr.bitepin", 1),
            }
        },
        -1.7,
        0,
        ["hp cutoff=34", "lp cutoff=589"],
        seed=931,
    )
    track(
        "shoe",
        "metal-kit-phys",
        8.2,
        0,
        [
            "hp cutoff=39",
            "filter kind=peak cutoff=105 q=1.3 gain=2dB",
            "lp cutoff=3190",
        ],
        seed=932,
    )
    track(
        "knock",
        "metal-kit-phys",
        7.1,
        0.1,
        ["hp cutoff=157", "lp cutoff=5110"],
        seed=933,
    )
    track(
        "cap",
        "metal-kit-phys",
        7.3,
        -0.1,
        ["hp cutoff=264", "lp cutoff=4380"],
        seed=934,
    )
    for tr in tracks:
        name = tr["name"]
        if name in (
            "vent",
            "scrape",
            "rotor",
            "grate",
            "bevel",
            "knuckle",
            "roll",
            "clock",
            "whip",
            "reed",
            "spur",
            "whistle",
            "shout",
        ):
            bright = name in ("whip", "reed", "spur", "whistle", "shout")
            tr.setdefault("auto", {})["shutter"] = {
                "points": [
                    ["0b", 0],
                    ["287.82b", 0],
                    ["288b", 1],
                    ["298.89b", 1],
                    ["299b", 0.48],
                    ["309.89b", 0.48],
                    ["310b", 0.88],
                    ["320.89b", 0.88],
                    ["321b", 0.42],
                    ["331.85b", 0.42],
                    ["331.99b", 0],
                ]
            }
            tr.setdefault("fx", []).append(
                {
                    "type": "gain",
                    "gain": mod(
                        "0dB",
                        "auto.shutter",
                        -10.4
                        if bright
                        else -6.3
                        if name in ("vent", "clock", "scrape", "roll")
                        else -4.3,
                    ),
                }
            )
        if name in (
            "scrape",
            "grate",
            "rotor",
            "tow",
            "tug",
            "knuckle",
            "bevel",
            "vent",
            "clock",
            "piston",
        ):
            # Two holes just ahead of the reset. The low hand,
            # bright pin and the square foot are left in the gaps.
            tr.setdefault("auto", {})["cutpin"] = {
                "points": [
                    ["0b", 0],
                    ["307.03b", 0],
                    ["307.21b", 1],
                    ["309.71b", 1],
                    ["309.97b", 0],
                    ["329.03b", 0],
                    ["329.21b", 1],
                    ["331.71b", 1],
                    ["331.97b", 0],
                ]
            }
            tr.setdefault("fx", []).append(
                {
                    "type": "gain",
                    "gain": mod(
                        "0dB",
                        "auto.cutpin",
                        -27 if name in ("scrape", "grate", "clock", "vent") else -12,
                    ),
                }
            )
    splitheel = [["0b", 0]]
    for i in range(177):
        k = i % 11
        if i % 4 and k not in (0, 4, 6, 7, 9):
            continue
        # The second dry pin lands in the last quarter's
        # tail. Shorten that heel, not the next low answer.
        depth = (
            1.85
            if (k == 6 and i // 11 in (4, 5, 12, 13)) or (k == 9 and i // 11 % 4 >= 2)
            else 1.13
            if not i % 4
            else 1.09
            if k in (6, 7, 9)
            else 0.64
        )
        for off, h in ((-10.6, 0), (-7.5, depth), (-0.54, depth), (0, 0)):
            splitheel.append([f"{288 + (i * 12 + off) / 48:.8f}b", h])
    for name, seed, pan, blend, gain in [
        ("wingL", 721, -0.96, 0.17, 14.9),
        ("wingR", 722, 0.95, 0.78, 15.6),
    ]:
        track(
            name,
            {
                "extends": "m8-gojira layers.0.pick=.141 layers.0.pickup=.122 layers.0.scrape=.119 layers.0.click=.23 fx.0.gain=.63 fx.0.sag=.31 fx.0.presence=.68 fx.1.blend="
                + str(blend),
                "synth": {"amp": "1ms 0 1 13ms", "pitch": mod(0, "expr.lean", 1)},
            },
            gain,
            pan,
            [
                "hp cutoff=77",
                "filter kind=peak cutoff=1450 q=.85 gain=3dB",
                "lp cutoff=5710",
            ],
            seed=seed,
        )
    track(
        "clear",
        {
            "extends": "m8-clean-2 fx.0.mix=.09 fx.1.mix=0 fx.2.mix=.14 layers.0.pick=.173 layers.0.pickup=.191"
        },
        12.7,
        -0.44,
        [
            "hp cutoff=211",
            "filter kind=peak cutoff=2420 q=1.1 gain=2.7dB",
            "lp cutoff=6870",
        ],
        seed=723,
    )
    track(
        "icepick",
        {
            "about": "Octave key with a staggered metal edge",
            "synth": {
                "amp": "2ms 228ms .47 90ms",
                "layers": [
                    "sine",
                    "tri ratio=2.005 level=-9dB",
                    {
                        "wave": "sine",
                        "ratio": 3.11,
                        "level": mod("-30dB", "expr.roughen", 20),
                    },
                    "sine ratio=1.004 level=-7dB",
                ],
                "pitch": mod(0, "expr.lean", 1),
            },
        },
        -2.9,
        0.48,
        [
            "hp cutoff=256",
            "lp cutoff=6300",
            "reverb kind=room decay=.38s mix=.18 predelay=22ms",
        ],
        seed=724,
    )
    track(
        "servo",
        {
            "about": "Square waves grinding in the jaws",
            "synth": {
                "amp": "1ms 81ms .7 16ms",
                "layers": [
                    "tri",
                    {"name": "driver", "wave": "saw", "level": "-4dB"},
                    {
                        "wave": "pulse",
                        "sync": "driver",
                        "width": 0.32,
                        "semi": mod(8, "expr.roughen", 17),
                    },
                ],
                "pitch": mod(0, "expr.lean", 1),
                "filters": [
                    {"kind": "lp", "cutoff": mod(790, "expr.roughen", 2.41), "q": 1.5}
                ],
            },
        },
        -0.9,
        0.06,
        [
            "hp cutoff=105",
            "distbox kind=shredmaster gain=.58 tight=.51 mid=.62 mix=.51 tone=.61",
            "lp cutoff=4920",
        ],
        seed=725,
    )
    track("bed", "ct-bass-2", 7.9, 0, ["hp cutoff=36", "lp cutoff=1830"], seed=726)
    track(
        "tin",
        "metal-kit-phys",
        5.1,
        0.23,
        ["hp cutoff=143", "lp cutoff=4860"],
        seed=727,
    )
    track("legs", "metal-kit-phys", 6, 0, ["hp cutoff=40", "lp cutoff=4180"], seed=728)
    for tr in tracks:
        name = tr["name"]
        if name not in (
            "left",
            "right",
            "tow",
            "tug",
            "grate",
            "bass",
            "rotor",
            "piston",
            "solo",
            "floor",
            "clock",
            "shard",
            "gong",
            "arc",
            "answer",
        ):
            continue
        # Keep the original rise above the new riff. Let one bar of
        # twang out in full, then duck the short echoes behind the clean.
        amt = (
            5.2
            if name == "solo"
            else -24
            if name in ("grate", "answer")
            else -11
            if name in ("tow", "tug")
            else -10
            if name in ("left", "right")
            else -8
        )
        later = (
            1
            if name == "answer"
            else 0.96
            if name == "arc"
            else 0.36
            if name in ("left", "right", "floor", "rotor", "clock")
            else 0
        )
        tr.setdefault("auto", {})["banked"] = {
            "points": [
                ["0b", 0],
                ["127.86b", 0],
                [
                    "127.98b",
                    0
                    if name
                    in (
                        "arc",
                        "answer",
                        "tow",
                        "tug",
                        "left",
                        "right",
                        "floor",
                        "rotor",
                    )
                    else 1,
                ],
                [
                    "128.71b",
                    0
                    if name
                    in (
                        "arc",
                        "answer",
                        "tow",
                        "tug",
                        "left",
                        "right",
                        "floor",
                        "rotor",
                    )
                    else 1,
                ],
                ["128.99b", 0 if name in ("arc", "answer") else 1],
                ["143.81b", 0 if name in ("arc", "answer") else 1],
                ["143.98b", 0],
                ["147.89b", 0],
                ["148b", later],
                ["159.76b", later],
                ["159.99b", 0],
            ]
        }
        tr.setdefault("fx", []).append(
            {"type": "gain", "gain": mod("0dB", "auto.banked", amt)}
        )
    # Ease the first pair into the clean octave rather than
    # hammering the head of the note with the bell.
    for tr in tracks:
        if tr["name"] in ("icepick", "clear"):
            tr["auto"] = {
                "bowin": {
                    "points": [
                        ["0b", 0],
                        ["147.95b", 0],
                        ["148b", 1],
                        ["148.09b", 0.88],
                        ["148.34b", 0],
                        ["149.96b", 0],
                        ["150b", 1],
                        ["150.09b", 0.88],
                        ["150.34b", 0],
                    ]
                }
            }
            tr["fx"].append(
                {
                    "type": "gain",
                    "gain": mod(
                        "0dB", "auto.bowin", -7.5 if tr["name"] == "icepick" else -3.2
                    ),
                }
            )
    airbrake = [["0b", 0]]
    for bar in range(32, 41):
        for s in (
            (0,)
            if bar in (36, 40)
            else (0, 1, 4, 6, 7, 8, 9, 12, 14)
            if bar < 36
            else (0, 4, 6, 8, 12)
        ):
            depth = (
                0.34
                if bar == 32 and s == 1
                else 1.18
                if s in (0, 4, 8, 12)
                else 0.71
                if bar < 36
                else 0.95
            )
            for off, h in ((-10.57, 0), (-7.3, depth), (-0.61, depth), (0, 0)):
                airbrake.append([f"{bar * 4 + (s * 12 + off) / 48:.8f}b", h])
    for name, seed, pan, blend, gain in [
        ("barL", 781, -0.88, 0.24, 15.3),
        ("barR", 782, 0.91, 0.78, 15.1),
        ("torch", 783, -0.27, 0.51, 12.6),
    ]:
        track(
            name,
            {
                "extends": "m8-gojira layers.0.pick=.132 layers.0.pickup=.196 layers.0.scrape=.16 layers.0.click=.33 fx.0.gain=.69 fx.0.sag=.24 fx.0.presence=.71 fx.1.blend="
                + str(blend),
                "synth": {"amp": "1ms 0 1 12ms", "pitch": mod(0, "expr.yank", 1)},
            },
            gain,
            pan,
            [
                "hp cutoff=176" if name == "torch" else "hp cutoff=69",
                "filter kind=peak cutoff=1470 q=.96 gain=2.8dB",
                "lp cutoff=6420",
            ],
            seed=seed,
        )
    track(
        "rootC",
        {
            "about": "A short sub with a second floor at the octave",
            "synth": {
                "layers": [
                    "sine",
                    "tri ratio=2.004 level=-1dB",
                    "saw ratio=2 level=-9dB",
                ],
                "amp": "2ms 147ms .85 25ms",
                "pitch": mod(0, "expr.yank", 1),
            },
        },
        5.8,
        0,
        [
            "hp cutoff=24",
            "distbox kind=guvnor gain=.47 tight=.41 tone=.47 mix=.24",
            "lp cutoff=1140",
        ],
        seed=784,
    )
    track(
        "stampede",
        {
            "about": "A throat under the second jaw",
            "synth": {
                "layers": [
                    {"wave": "saw", "name": "mains", "level": "-7dB"},
                    {
                        "wave": "pulse",
                        "sync": "mains",
                        "ratio": 1.5,
                        "semi": mod(0, "expr.gravel", 14.8),
                        "width": 0.23,
                    },
                    "tri level=-4dB",
                ],
                "amp": "1ms 96ms .7 14ms",
                "pitch": mod(0, "expr.yank", 1),
                "filters": [
                    {"kind": "lp", "cutoff": mod(870, "expr.gravel", 2.25), "q": 1.18}
                ],
            },
        },
        1.4,
        0.19,
        ["hp cutoff=131", "lp cutoff=5490"],
        seed=785,
    )
    track(
        "wiretap",
        {
            "about": "Short metal teeth clamped to the high string",
            "synth": {
                "layers": [
                    "sine",
                    "sine ratio=2.7 level=-9dB",
                    "tri ratio=.992 level=-6dB",
                    {
                        "wave": "pulse",
                        "level": mod("-17dB", "expr.gravel", 13),
                        "width": 0.11,
                    },
                ],
                "amp": "1ms 71ms .51 24ms",
                "pitch": mod(0, "expr.yank", 1),
            },
        },
        0.34,
        0.57,
        ["hp cutoff=231", "lp cutoff=5750"],
        seed=786,
    )
    track(
        "pitkick",
        "metal-kit-phys",
        9.1,
        0,
        ["hp cutoff=31", "lp cutoff=4600"],
        seed=787,
    )
    track(
        "throat",
        "metal-kit-phys",
        10.7,
        -0.11,
        ["hp cutoff=141", "lp cutoff=7410"],
        seed=788,
    )
    for tr in tracks:
        name = tr["name"]
        if name not in (
            "left",
            "right",
            "bass",
            "clock",
            "clang",
            "intake",
            "floor",
            "ratchet",
            "clutch",
            "rotor",
            "piston",
            "tow",
            "tug",
            "beater",
            "plate",
            "shard",
            "grate",
            "vent",
            "wash",
            "rust",
            "oxide",
            "steam",
        ):
            continue
        motor = name in (
            "left",
            "right",
            "bass",
            "floor",
            "piston",
            "tow",
            "tug",
            "rotor",
            "grate",
        )
        wash = name in ("vent", "wash", "rust", "oxide", "steam", "intake")
        a = (
            1
            if motor or wash
            else 0.86
            if name in ("ratchet", "clock", "clang", "shard")
            else 0.32
        )
        z = 0.54 if motor else 0.89 if wash else 0.29
        points = [
            ["0b", 0],
            ["591.82b", 0],
            ["592b", a],
            ["595.12b", a],
            ["595.25b", 0.14 if motor else a],
            ["595.94b", 0.14 if motor else a],
            ["596b", 0.15 if motor else z],
            ["596.44b", z],
            ["598.42b", z],
            ["599.87b", 0],
        ]
        if name == "vent":
            # Only the first two picks stay dry. Open the shiver
            # behind the snare, then let it follow the falling three.
            points = [
                ["0b", 0],
                ["591.82b", 0],
                ["592b", 1],
                ["593.7b", 1],
                ["594b", 0],
                ["594.9b", -0.16],
                ["595.17b", 0],
                ["596b", 0],
                ["596.22b", -0.35],
                ["598.5b", -0.35],
                ["599.75b", 0],
            ]
        tr.setdefault("auto", {})["shut"] = {"points": points}
        tr.setdefault("fx", []).append(
            {
                "type": "gain",
                "gain": mod("0dB", "auto.shut", -35 if motor or wash else -20),
            }
        )
    pressurecut = [["0b", 0]]
    for b, slots in (
        (148, (0, 2, 4, 8, 12, 13, 14, 15)),
        (149, (0, 1, 2, 4, 6, 8, 12, 13, 14, 15)),
        (150, (0,)),
    ):
        for s in slots:
            amount = (
                1.96
                if s == 13
                else 1.36
                if b == 148 and s == 15
                else 1.22
                if s % 4 == 0
                else 1
                if s == 2
                else 0.78
            )
            for off, h in ((-10, 0), (-6, amount), (-0.72, amount), (0, 0)):
                pressurecut.append(
                    [f"{4 * b + (s * 12 + off + int(s == 8)) / 48:.8f}b", h]
                )
    # Open the gap after the cabs. The old scrape keeps its clock.
    for tr in tracks:
        name = tr["name"]
        if name not in (
            "left",
            "right",
            "tow",
            "tug",
            "grate",
            "piston",
            "rotor",
            "floor",
            "bass",
            "arc",
            "solo",
            "ratchet",
            "wire",
            "shard",
            "gong",
        ):
            continue
        depth = (
            -36
            if name in ("left", "right", "tow", "tug", "grate", "arc", "ratchet")
            else -22
            if name in ("shard", "piston", "rotor", "floor", "bass")
            else -12
        )
        # Low end first. Keep the scrape out under the high call.
        scrape = name in ("left", "right", "tow", "tug", "grate")
        tr.setdefault("auto", {})["lowpassage"] = {
            "points": [
                ["0b", 0],
                ["461.86b", 0],
                ["461.994b", 1],
                ["471.84b", 1],
                ["472b", 0.78 if scrape else 0 if name == "solo" else 0.68],
                ["473.43b", 0.78 if scrape else 0 if name == "solo" else 0.68],
                ["473.74b", 0.65 if scrape else 0],
                ["475.71b", 0.52 if scrape else 0],
                ["475.99b", 0.23 if scrape else 0],
                ["477.37b", 0.20 if scrape else 0],
                ["478b", 0],
            ]
        }
        tr.setdefault("fx", []).append(
            {"type": "gain", "gain": mod("0dB", "auto.lowpassage", depth)}
        )
    for side in (0, 1):
        track(
            ("haulL", "haulR")[side],
            {
                "extends": "m8-gojira layers.0.pick=.127 layers.0.pickup=.118 layers.0.scrape=.047 layers.0.click=.27 fx.0.gain=.57 fx.0.sag=.24 fx.0.presence=.65 fx.1.blend="
                + str((0.14, 0.81)[side]),
                "synth": {"amp": "1ms 0 1 11ms", "pitch": mod(0, "expr.haul", 1)},
            },
            13.8 + 0.46 * side,
            (-0.9, 0.89)[side],
            [
                "hp cutoff=83",
                "filter kind=peak cutoff=370 q=.84 gain=-3.2dB",
                "lp cutoff=6610",
            ],
            seed=831 + side,
        )
    track(
        "bow",
        {
            "extends": "m8-clean-2 fx.0.mix=.06 fx.1.mix=0 fx.2.mix=.09 layers.0.pick=.169 layers.0.pickup=.165",
            "synth": {"amp": "1ms 0 1 12ms", "pitch": mod(0, "expr.haul", 1)},
        },
        14.6,
        -0.27,
        [
            "hp cutoff=175",
            "distbox kind=shredmaster gain=.36 tight=.48 mid=.68 tone=.5 mix=.47",
            "lp cutoff=6030",
        ],
        seed=833,
    )
    track(
        "chainlink",
        {
            "about": "Low lock in the break between scrapes",
            "synth": {
                "layers": [
                    "sine",
                    "tri ratio=2.002 level=-1dB",
                    "saw ratio=1.004 level=-8dB",
                ],
                "amp": "1ms 165ms .73 11ms",
                "pitch": mod(0, "expr.haul", 1),
            },
        },
        5.8,
        0,
        [
            "hp cutoff=29",
            "distbox kind=guvnor gain=.49 tone=.37 mix=.3",
            "lp cutoff=825",
        ],
        seed=834,
    )
    track(
        "keystone",
        {
            "about": "A small pulse pulls the ramp through the pick",
            "synth": {
                "layers": [
                    {"wave": "pulse", "name": "pin", "width": 0.31, "level": "-3dB"},
                    {
                        "wave": "saw",
                        "sync": "pin",
                        "ratio": 1.001,
                        "semi": mod(4, "expr.burnish", 13),
                    },
                    "tri ratio=1.998 level=-5dB",
                ],
                "amp": "3ms 189ms .75 19ms",
                "pitch": mod(0, "expr.haul", 1),
                "filters": [
                    {"kind": "lp", "cutoff": mod(625, "expr.burnish", 2.88), "q": 1.36}
                ],
            },
        },
        1.8,
        0.29,
        [
            "hp cutoff=132",
            "distbox kind=guvnor gain=.32 tone=.53 mix=.39",
            "lp cutoff=6370",
        ],
        seed=835,
    )
    track(
        "brand",
        {
            "about": "High glass catches the end of the rising line",
            "synth": {
                "layers": [
                    "sine",
                    "tri ratio=2.005 level=-4dB",
                    "pulse ratio=4.065 width=.35 level=-12dB",
                ],
                "amp": "1ms 118ms .46 18ms",
                "pitch": mod(0, "expr.haul", 1),
            },
        },
        -0.1,
        0.5,
        ["hp cutoff=295", "lp cutoff=6900"],
        seed=836,
    )
    track(
        "cleat", "metal-kit-phys", 7.4, 0, ["hp cutoff=35", "lp cutoff=5620"], seed=837
    )
    track(
        "lash",
        "metal-kit-phys",
        7.6,
        0.03,
        ["hp cutoff=133", "lp cutoff=9040"],
        seed=838,
    )
    for tr in tracks:
        if tr["name"] not in ("chainlink", "haulL", "haulR", "solo"):
            continue
        high = tr["name"] == "solo"
        tr.setdefault("auto", {})["carryon"] = {
            "points": [
                ["0b", 0],
                ["471.95b" if high else "461.96b", 0],
                ["472b" if high else "462b", 1],
                ["476.86b" if high else "463.58b", 1],
                ["477.87b" if high else "463.93b", 0],
            ]
        }
        tr["fx"].append(
            {"type": "gain", "gain": mod("0dB", "auto.carryon", 3.9 if high else 3.26)}
        )
    catchstep = [["0b", 0]]
    for b, slots in (
        (115, (4, 6, 7, 8, 12, 14)),
        (116, (0, 4, 5, 6, 7, 8, 10, 12, 14)),
        (117, (0, 4, 6, 7, 8, 10, 12, 13, 14)),
        (118, (0, 4, 6, 7, 8, 11, 12, 14)),
        (119, (0, 4, 6, 7, 8)),
    ):
        for s in slots:
            strength = (
                1.26
                if s in (0, 4, 8, 12)
                else 1
                if (b, s) in ((116, 5), (116, 10), (117, 7), (117, 10), (117, 13))
                else 0.83
            )
            if (b, s) == (115, 7):
                strength = 1.31
            if (b, s) == (118, 7):
                strength = 1.19
            for off, h in ((-10, 0), (-6, strength), (-0.46, strength), (0, 0)):
                catchstep.append(
                    [f"{4 * b + (s * S + off + int(s in (4, 12))) / 48:.8f}b", h]
                )
    for tr in tracks:
        if tr["name"] not in ("clutch", "swarf"):
            continue
        # Let the first scratch through, strip only the electronic
        # double. Back to the original motor for the bass pickup.
        tr.setdefault("auto", {})["sawstop"] = {
            "points": [
                ["0b", 0],
                ["185.86b", 0],
                ["185.99b", 1],
                ["188.86b", 1],
                ["189.14b", 0],
            ]
        }
        tr.setdefault("fx", []).append(
            {"type": "gain", "gain": mod("0dB", "auto.sawstop", -4.8)}
        )
    for j, pan in enumerate((-0.92, 0.93)):
        track(
            ("axeL", "axeR")[j],
            {
                "extends": "m8-gojira layers.0.pick=.112 layers.0.pickup=.163 layers.0.scrape=.094 layers.0.click=.31 fx.0.gain=.68 fx.0.sag=.27 fx.0.presence=.67 fx.1.blend="
                + str((0.17, 0.76)[j]),
                "synth": {"amp": "1ms 0 1 7ms", "pitch": mod(0, "expr.shiver", 1)},
            },
            12.7 + 0.3 * j,
            pan,
            [
                "hp cutoff=66",
                "filter kind=peak cutoff=333 q=.97 gain=-3.8dB",
                "lp cutoff=7140",
            ],
            seed=859 + j,
        )
    track(
        "skid",
        {
            "about": "Slow rubber below the ringing steel",
            "synth": {
                "layers": [
                    "sine",
                    "tri ratio=2.001 level=-1dB",
                    "saw ratio=1.004 level=-9dB",
                ],
                "amp": "1ms 112ms .8 18ms",
                "pitch": mod(0, "expr.shiver", 1),
            },
        },
        2.6,
        0,
        ["hp cutoff=31", "lp cutoff=855"],
        seed=861,
    )
    track(
        "hardkick",
        "metal-kit-phys",
        6.2,
        0,
        ["hp cutoff=35", "lp cutoff=6580"],
        seed=862,
    )
    track(
        "edge",
        {
            "extends": "m8-clean-2 fx.0.mix=.04 fx.1.mix=0 fx.2.mix=.03 layers.0.pick=.17 layers.0.pickup=.16",
            "synth": {"amp": "1ms 0 1 8ms", "pitch": mod(0, "expr.shiver", 1)},
        },
        10.9,
        -0.68,
        [
            "hp cutoff=195",
            "distbox kind=shredmaster gain=.61 tight=.51 mid=.64 tone=.53 mix=.73",
            "lp cutoff=6140",
        ],
        seed=863,
    )
    track(
        "flare",
        {
            "about": "Hold the pin while the teeth open up",
            "synth": {
                "layers": [
                    {"wave": "tri", "name": "handle", "level": "-3dB"},
                    {
                        "wave": "pulse",
                        "width": 0.173,
                        "sync": "handle",
                        "semi": mod(1, "expr.tint", 13),
                    },
                    "saw ratio=.997 level=-7dB",
                ],
                "amp": "5ms 86ms .82 12ms",
                "pitch": mod(0, "expr.shiver", 1),
                "filters": [
                    {"kind": "lp", "q": 1.02, "cutoff": mod(1040, "expr.tint", 2.59)}
                ],
            },
        },
        -7.3,
        0.72,
        [
            "hp cutoff=210",
            "filter kind=peak cutoff=2610 q=1.1 gain=-2.4dB",
            "lp cutoff=6410",
        ],
        seed=864,
    )
    track(
        "ringwire",
        {
            "about": "Round core of the pin",
            "synth": {
                "layers": [
                    "sine",
                    "tri ratio=2.002 level=-4dB",
                    "sine ratio=3.018 level=-10dB",
                ],
                "amp": "8ms 270ms .88 9ms",
                "pitch": mod(0, "expr.shiver", 1),
            },
        },
        -8.1,
        0,
        ["hp cutoff=188", "lp cutoff=5100"],
        seed=865,
    )
    jag = [["0b", 0]]
    for bar, slots in ((46, (8,)), (47, (0, 4))):
        for s in slots:
            for k, h in ((-9, 0), (-6, 1), (-0.65, 1), (0, 0)):
                jag.append([f"{4 * bar + (s * S + k) / 48:.8f}b", h])
    for tr in tracks:
        rivet = tr["name"]
        if rivet not in (
            "left",
            "right",
            "bass",
            "tow",
            "tug",
            "floor",
            "rotor",
            "piston",
            "grate",
            "arc",
        ):
            continue
        spans_ring = [["0b", 0]]
        for clearbeat in (116, 120):
            for tick, riseby in (
                (-0.027, 0),
                (0, 0.28 if rivet in ("floor", "bass", "rotor") else 1),
                (0.72, 0.28 if rivet in ("floor", "bass", "rotor") else 1),
                (0.91, 1),
                (1.81, 1),
                (1.96, 0),
                (2.79, 0),
                (2.91, 0.27),
                (2.992, 0.27),
                (3.032, 0),
            ):
                spans_ring.append([f"{clearbeat + tick:.6f}b", riseby])
        tr.setdefault("auto", {})["holepunch"] = {"points": spans_ring}
        tr.setdefault("fx", []).append(
            {
                "type": "gain",
                "gain": mod("0dB", "auto.holepunch", -6.8 if rivet == "arc" else -28),
            }
        )
    for blade_index, rivet_pan in enumerate((-0.93, 0.94)):
        track(
            ("rivetL", "rivetR")[blade_index],
            {
                "extends": "m8-gojira layers.0.pick=.122 layers.0.pickup=.159 layers.0.scrape=.14 layers.0.click=.34 fx.0.gain=.73 fx.0.sag=.21 fx.0.presence=.71 fx.1.blend="
                + str((0.16, 0.82)[blade_index]),
                "synth": {"amp": "1ms 0 1 7ms", "pitch": mod(0, "expr.forgefall", 1)},
            },
            14.7 + 0.24 * blade_index,
            rivet_pan,
            [
                "hp cutoff=67",
                "filter kind=peak cutoff=390 q=.84 gain=-4dB",
                "lp cutoff=6740",
            ],
            seed=871 + blade_index,
        )
    track(
        "plunger",
        {
            "about": "Low tyre under the picks",
            "synth": {
                "layers": [
                    "sine",
                    "tri ratio=2.004 level=-2dB",
                    "saw ratio=1.003 level=-7dB",
                ],
                "amp": "1ms 98ms .78 11ms",
                "pitch": mod(0, "expr.forgefall", 1),
            },
        },
        6.2,
        0,
        ["hp cutoff=31", "lp cutoff=1080"],
        seed=873,
    )
    track(
        "ironfoot",
        "metal-kit-phys",
        8.2,
        0,
        ["hp cutoff=37", "lp cutoff=6720"],
        seed=874,
    )
    track(
        "razor",
        {
            "extends": "m8-clean-2 fx.0.mix=.04 fx.1.mix=0 fx.2.mix=.03 layers.0.pick=.17 layers.0.pickup=.13",
            "synth": {"amp": "1ms 0 1 6ms", "pitch": mod(0, "expr.forgefall", 1)},
        },
        11.4,
        0.04,
        [
            "hp cutoff=234",
            "distbox kind=guvnor gain=.38 tone=.67 tight=.64 mix=.64",
            "lp cutoff=6200",
        ],
        seed=875,
    )
    track(
        "capstan",
        {
            "about": "Low bowed rasp as the high string clears",
            "synth": {
                "layers": [
                    {"wave": "saw", "name": "axle", "level": "-1dB"},
                    {"wave": "saw", "sync": "axle", "semi": mod(7, "expr.thresh", 30)},
                    "pulse width=.39 ratio=2.005 level=-5dB",
                    "sine ratio=1.004 level=-3dB",
                ],
                "amp": "1ms 126ms .84 8ms",
                "pitch": mod(0, "expr.forgefall", 1),
                "filters": [
                    {"kind": "lp", "cutoff": mod(596, "expr.thresh", 2.37), "q": 1.3}
                ],
            },
        },
        4.1,
        -0.19,
        [
            "hp cutoff=65",
            "filter kind=peak cutoff=940 q=.87 gain=2.74dB",
            "lp cutoff=4760",
        ],
        seed=876,
    )
    track(
        "turbine",
        {
            "extends": "m8-gojira layers.0.pick=.137 layers.0.pickup=.155 layers.0.scrape=.162 fx.0.gain=.76 fx.1.blend=.53",
            "synth": {"amp": "1ms 0 1 9ms", "pitch": mod(0, "expr.forgefall", 1)},
        },
        11.6,
        0.34,
        ["hp cutoff=62", "lp cutoff=4530"],
        seed=877,
    )
    # Preserve the impact out of the kick run. Open the wall again
    # under each snare so the ratchet can sing over the long chord.
    for return_track in tracks:
        return_name = return_track["name"]
        if return_name not in (
            "left",
            "right",
            "bass",
            "floor",
            "rotor",
            "piston",
            "tow",
            "tug",
            "grate",
            "vent",
            "wash",
            "rust",
            "oxide",
            "intake",
            "arc",
            "steam",
            "beater",
            "kick",
        ):
            continue
        opening = [["0b", 0]]
        for return_bar in (150, 151, 152):
            # Separate the two jabs from the sweep on each return.
            start, fade = (0.42, 0.50) if return_bar == 150 else (-0.045, 0)
            if return_bar == 150 and return_name in (
                "wash",
                "rust",
                "oxide",
                "vent",
                "steam",
                "arc",
                "left",
                "right",
            ):
                start, fade = 0.84, 1.13
            for off, amount in [(start, 0), (fade, 1), (1.875, 1), (1.992, 0)]:
                opening.append([f"{4 * return_bar + off:.6f}b", amount])
        return_db = {
            "arc": -2.1,
            "steam": -5,
            "wash": -12,
            "vent": -16,
            "intake": -14,
            "kick": -3,
            "beater": -4,
        }.get(return_name, -26)
        return_track.setdefault("auto", {})["backdraft"] = {"points": opening}
        return_track.setdefault("fx", []).append(
            {"type": "gain", "gain": mod("0dB", "auto.backdraft", return_db)}
        )
    for burr_tr in tracks:
        burr_id = burr_tr["name"]
        burr_gain = {
            "lift": -5.8,
            "peal": -6,
            "clutch": -15,
            "wire": -6,
            "snare": 3.7,
            "plate": 2.4,
            "clock": -3,
            "bell": 2.7,
            "kick": 1.55,
            "beater": 1.4,
            "left": -7,
            "right": -7,
            "rotor": -9,
            "piston": -8,
            "tow": -7,
            "tug": -7,
            "grate": -8,
            "bass": -6,
            "runnerL": -14,
            "runnerR": -14,
            "follower": -14,
            "arc": -12,
            "fuse": -9,
            "keel": -18,
            "solo": 5.8,
            "trailer": -8,
            "hull": 6.1,
            "hob": 5.1,
        }.get(burr_id)
        if burr_gain is None:
            continue
        burr_pts = [["0b", 0]]
        for burr_start, burr_end in [
            (354.42, 355.94),
            (358.42, 359.94),
            (401.9, 405.0),
            (405.87, 407.93),
            (408.71, 411.92),
            (412.71, 414.55),
        ]:
            burr_pts += [
                [f"{burr_start - 0.05:g}b", 0],
                [f"{burr_start:g}b", 1],
                [f"{burr_end:g}b", 1],
                [f"{burr_end + 0.04:g}b", 0],
            ]
        burr_tr.setdefault("auto", {})["breach"] = {"points": burr_pts}
        burr_tr.setdefault("fx", []).append(
            {"type": "gain", "gain": mod("0dB", "auto.breach", burr_gain)}
        )
    for bside, bamp in enumerate(("burrL", "burrR")):
        track(
            bamp,
            {
                "extends": "m8-gojira layers.0.pick=.145 layers.0.pickup=.18 layers.0.scrape=.14 layers.0.click=.35 fx.0.gain=.77 fx.0.sag=.19 fx.0.presence=.74 fx.1.blend="
                + str((0.11, 0.86)[bside]),
                "synth": {"amp": "1ms 0 1 9ms", "pitch": mod(0, "expr.rip", 1)},
            },
            13.9 + 0.28 * bside,
            (-0.96, 0.93)[bside],
            [
                "hp cutoff=76",
                "filter kind=peak cutoff=428 q=.8 gain=-3.6dB",
                "lp cutoff=7620",
            ],
            seed=1340 + bside,
        )
    track(
        "wedge",
        {
            "synth": {
                "layers": [
                    "sine",
                    "tri ratio=2.001 level=-3dB",
                    "saw ratio=3.003 level=-7dB",
                ],
                "amp": "3ms 65ms .82 7ms",
                "pitch": mod(0, "expr.rip", 1),
            }
        },
        4.85,
        0,
        ["hp cutoff=32", "lp cutoff=1520"],
        seed=1342,
    )
    track(
        "mangler",
        {
            "synth": {
                "layers": [
                    {"name": "rake", "wave": "saw"},
                    {"sync": "rake", "wave": "saw", "semi": mod(7, "expr.raspout", 26)},
                    "pulse ratio=2.002 width=.31 level=-5dB",
                ],
                "amp": "1ms 78ms .78 7ms",
                "pitch": mod(0, "expr.rip", 1),
                "filters": [
                    {"kind": "lp", "q": 1.4, "cutoff": mod(658, "expr.raspout", 2.67)}
                ],
            }
        },
        3.05,
        0.07,
        ["hp cutoff=116", "lp cutoff=6030"],
        seed=1343,
    )
    track(
        "spatter",
        {
            "synth": {
                "layers": [
                    {
                        "type": "auxperc",
                        "auxperc": {
                            "kind": "cabasa",
                            "bright": 0.67,
                            "decay": "0.5s",
                            "scrape": mod(0.13, "expr.sand", 0.78),
                        },
                    }
                ],
                "amp": "13ms 0 1 7ms",
            }
        },
        3.35,
        -0.19,
        ["hp cutoff=729", "lp cutoff=5290"],
        seed=1344,
    )
    track(
        "rivet", "metal-kit-phys", 6.9, 0, ["hp cutoff=36", "lp cutoff=5800"], seed=1345
    )
    track(
        "crownshot",
        "metal-kit-punch",
        8.8,
        0,
        ["hp cutoff=141", "lp cutoff=7300"],
        seed=1346,
    )
    track(
        "needlepoint",
        {
            "extends": "m8-clean-2 fx.0.mix=.04 fx.1.mix=0 fx.2.mix=.03 layers.0.pick=.18 layers.0.pickup=.17",
            "synth": {"amp": "1ms 0 1 6ms", "pitch": mod(0, "expr.rip", 1)},
        },
        14.8,
        -0.24,
        [
            "hp cutoff=129",
            "distbox kind=guvnor gain=.43 tone=.52 tight=.61 mix=.79",
            "lp cutoff=4790",
        ],
        seed=1347,
    )
    for brake_track in tracks:
        brake_level = {
            "arc": -23,
            "left": -4,
            "right": -4,
            "bass": -5,
            "kick": 4,
            "snare": 4.8,
            "clock": -4,
        }.get(brake_track["name"])
        if brake_level is None:
            continue
        brake_track.setdefault("auto", {})["handstop"] = {
            "points": [
                ["0b", 0],
                ["623.945b", 0],
                ["624b", 1],
                ["627.69b", 1],
                ["627.98b", 0],
            ]
        }
        brake_track.setdefault("fx", []).append(
            {"type": "gain", "gain": mod("0dB", "auto.handstop", brake_level)}
        )
    for brake_side, brake_part in enumerate(("pincerL", "pincerR")):
        track(
            brake_part,
            {
                "extends": "m8-gojira layers.0.pick=.138 layers.0.pickup=.169 layers.0.scrape=.18 layers.0.click=.25 fx.0.gain=.77 fx.0.sag=.23 fx.0.presence=.69 fx.1.blend="
                + str((0.17, 0.84)[brake_side]),
                "synth": {"amp": "1ms 0 1 10ms", "pitch": mod(0, "expr.seize", 1)},
            },
            15.5 + 0.32 * brake_side,
            (-0.97, 0.96)[brake_side],
            [
                "hp cutoff=67",
                "filter kind=peak cutoff=343 q=.79 gain=-4dB",
                "lp cutoff=7240",
            ],
            seed=1862 + brake_side,
        )
    track(
        "buckle",
        {
            "synth": {
                "layers": [
                    "sine",
                    "tri ratio=2.002 level=-1dB",
                    "saw ratio=1.005 level=-6dB",
                ],
                "amp": "1ms 125ms .71 9ms",
                "pitch": mod(0, "expr.seize", 1),
            }
        },
        5.1,
        0,
        ["hp cutoff=31", "lp cutoff=1250"],
        seed=1864,
    )
    track(
        "caliper",
        {
            "synth": {
                "layers": [
                    {"name": "caliperpole", "wave": "saw"},
                    {
                        "wave": "pulse",
                        "width": 0.33,
                        "sync": "caliperpole",
                        "semi": mod(4, "expr.claw", 26),
                    },
                    "saw ratio=1.994 level=-5dB",
                ],
                "amp": "1ms 112ms .69 9ms",
                "pitch": mod(0, "expr.seize", 1),
                "filters": [
                    {"kind": "lp", "cutoff": mod(664, "expr.claw", 2.64), "q": 1.32}
                ],
            }
        },
        4.7,
        0.09,
        [
            "hp cutoff=94",
            "distbox kind=guvnor gain=.44 tone=.62 tight=.73 mix=.67",
            "lp cutoff=6270",
        ],
        seed=1865,
    )
    track(
        "buckshot",
        "metal-kit-phys",
        10.1,
        0,
        ["hp cutoff=31", "lp cutoff=6430"],
        seed=1866,
    )
    track(
        "pintle",
        "metal-kit-punch",
        10.9,
        0,
        ["hp cutoff=125", "lp cutoff=7800"],
        seed=1867,
    )
    track(
        "finch",
        {
            "extends": "m8-clean-2 fx.0.mix=.04 fx.1.mix=0 fx.2.mix=.015 layers.0.pick=.173 layers.0.pickup=.144",
            "synth": {"amp": "1ms 0 1 8ms", "pitch": mod(0, "expr.seize", 1)},
        },
        12.9,
        -0.11,
        [
            "hp cutoff=152",
            "distbox kind=guvnor gain=.46 tone=.6 tight=.64 mix=.68",
            "lp cutoff=5180",
        ],
        seed=1868,
    )
    for catch_side, catch_part in enumerate(("pawlL", "pawlR")):
        track(
            catch_part,
            {
                "extends": "m8-gojira layers.0.pick=.138 layers.0.pickup=.169 layers.0.scrape=.18 layers.0.click=.25 fx.0.gain=.77 fx.0.sag=.23 fx.0.presence=.69 fx.1.blend="
                + str((0.17, 0.84)[catch_side]),
                "synth": {"amp": "1ms 0 1 10ms", "pitch": mod(0, "expr.seize", 1)},
            },
            11.9 + 0.32 * catch_side,
            (-0.97, 0.96)[catch_side],
            [
                "hp cutoff=67",
                "filter kind=peak cutoff=343 q=.79 gain=-4dB",
                "lp cutoff=7240",
            ],
            seed=1992 + catch_side,
        )
    track(
        "ratline",
        {
            "synth": {
                "layers": [
                    "sine",
                    "tri ratio=2.002 level=-1dB",
                    "saw ratio=1.005 level=-6dB",
                ],
                "amp": "1ms 125ms .71 9ms",
                "pitch": mod(0, "expr.seize", 1),
            }
        },
        0.4,
        0,
        ["hp cutoff=31", "lp cutoff=1250"],
        seed=1994,
    )
    track(
        "sprag",
        {
            "synth": {
                "layers": [
                    {"name": "spragpole", "wave": "saw"},
                    {
                        "wave": "pulse",
                        "width": 0.33,
                        "sync": "spragpole",
                        "semi": mod(4, "expr.claw", 26),
                    },
                    "saw ratio=1.994 level=-5dB",
                ],
                "amp": "1ms 112ms .69 9ms",
                "pitch": mod(0, "expr.seize", 1),
                "filters": [
                    {"kind": "lp", "cutoff": mod(664, "expr.claw", 2.64), "q": 1.32}
                ],
            }
        },
        -2.3,
        0.09,
        [
            "hp cutoff=94",
            "distbox kind=guvnor gain=.44 tone=.62 tight=.73 mix=.67",
            "lp cutoff=6270",
        ],
        seed=1995,
    )
    for name, rig in (
        ("spurL", "pawlL"),
        ("spurR", "pawlR"),
        ("knurl", "ratline"),
        ("broach", "sprag"),
        ("dragL", "pawlL"),
        ("dragR", "pawlR"),
        ("jolt", "ratline"),
        ("hauler", "sprag"),
    ):
        base = next(t for t in tracks if t["name"] == rig)
        if name == "broach":
            base = {
                **base,
                "gain": "2.6dB",
                "pan": 0.28,
                "fx": [
                    "hp cutoff=79",
                    "distbox kind=guvnor gain=.81 tone=.53 tight=.34 mix=.90",
                    "filter kind=peak cutoff=765 q=.8 gain=-3.8dB",
                    "lp cutoff=4920",
                ],
            }
        if name in ("spurL", "spurR"):
            base = {**base, "gain": "17.2dB" if name == "spurL" else "17.5dB"}
        if name == "hauler":
            base = {**base, "gain": "7.7dB"}
        tracks.append({**base, "name": name, "score": encode(lanes.pop(name), end)})
    for channel in tracks:
        voice = channel["name"]

        if voice in ("archL", "archR", "post", "spire"):
            # These four play only here. Keep the base patches intact.
            channel.pop("auto", None)
            if voice in ("archL", "archR"):
                channel["gain"] = "19.4dB" if voice == "archL" else "18.6dB"
                channel["pan"] = -0.68 if voice == "archL" else 0.72
                channel["fx"] = [
                    "hp cutoff=69",
                    "distbox kind=shredmaster gain=.59 tone=.52 mid=.72 tight=.61 mix=.41",
                    "filter kind=peak cutoff=314 q=1.16 gain=-2.7dB",
                    "filter kind=peak cutoff=2360 q=1.27 gain=2.2dB",
                    "lp cutoff=5210",
                ]
            if voice == "spire":
                channel["gain"] = "1.8dB"
                channel["fx"] = [
                    "hp cutoff=98",
                    "distbox kind=guvnor gain=.78 tone=.47 tight=.46 mix=.73",
                    "lp cutoff=4620",
                ]
            if voice == "post":
                channel["gain"] = "3.5dB"
                channel["fx"] = [
                    "hp cutoff=39",
                    "distbox kind=shredmaster gain=.48 tight=.58 tone=.34 mix=.34",
                    "lp cutoff=1420",
                ]
            if voice in ("post", "archL", "archR"):
                channel["auto"] = {
                    "surge": {
                        "points": [
                            ["0b", 0],
                            ["439.95b", 0],
                            ["440b", 1],
                            ["440.21b", 1],
                            ["440.65b", 0],
                        ]
                    }
                }
                channel["fx"].append(
                    {
                        "type": "gain",
                        "gain": mod(
                            "0dB", "auto.surge", -5 if voice == "post" else -3.8
                        ),
                    }
                )
        if voice in (
            "left",
            "right",
            "floor",
            "tow",
            "tug",
            "rotor",
            "piston",
            "grate",
            "bass",
            "solo",
        ):
            # Let the original signal run underneath so that the
            # time-based effects are in phase when the tune returns.
            shade = -0.5 if voice == "solo" else -8 if voice in ("tow", "tug") else -54
            channel.setdefault("auto", {})["pullback"] = {
                "points": [
                    ["0b", 0],
                    # Let the whole band hit F under the last tom.
                    ["440.39b", 0],
                    ["440.61b", 1],
                    ["455.95b", 1],
                    ["455.99b", 0],
                ]
            }
            channel.setdefault("fx", []).append(
                {"type": "gain", "gain": mod("0dB", "auto.pullback", shade)}
            )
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
            "auto": {
                "space": {"points": space},
                "clutchpoints": {"points": clutchpoints},
                "downstroke": {"points": downstroke},
                "chisel": {"points": chisel},
                "splitheel": {"points": splitheel},
                "airbrake": {"points": airbrake},
                "pressurecut": {"points": pressurecut},
                "catchstep": {"points": catchstep},
                "jag": {"points": jag},
                "push": {"points": push},
                # Leave the last G attack intact. Pull the tail in
                # under the first low fifth, not the whole last beat.
                "shear": {
                    "points": [
                        ["0b", 0],
                        ["175.89b", 0],
                        ["175.92b", 1],
                        ["175.986b", 1],
                        ["176b", 0],
                    ]
                },
                "blade": {
                    "points": [
                        ["0b", 0],
                        ["175.75b", 0],
                        ["176b", 1],
                        ["191.75b", 1],
                        ["192b", 0],
                    ]
                },
                "fold": {
                    "points": [
                        ["0b", 0],
                        ["144b", 0],
                        ["144.125b", 1],
                        ["175.75b", 1],
                        ["176b", 0],
                    ]
                },
                "skip": {"points": skip},
                "air": {"points": air},
                "mill": {
                    "points": [
                        ["0b", 0],
                        ["1.5b", 0],
                        ["1.75b", 1],
                        ["239.75b", 1],
                        ["240b", 0],
                        ["287.75b", 0],
                        ["288b", 1],
                        ["419.9b", 1],
                        ["420b", 0],
                        ["439.75b", 0],
                        ["440b", 1],
                        ["614.9b", 1],
                        ["615b", 0],
                    ]
                },
                "chase": {
                    "points": [
                        ["0b", 0],
                        ["64b", 0],
                        ["64.125b", 0.83],
                        ["80b", 0.83],
                        ["96b", 1],
                        ["107.75b", 1],
                        ["108.25b", 0.5],
                        ["111.5b", 0.5],
                        ["112b", 0],
                    ]
                },
            },
            "fx": [
                "hp cutoff=28",
                "filter kind=peak cutoff=350 q=1.2 gain=-2.8dB",
                "compressor threshold=-13dB ratio=1.7 attack=19ms release=90ms makeup=2dB",
                {
                    "type": "filter",
                    "kind": "lowshelf",
                    "cutoff": 118,
                    "gain": mod("0dB", "auto.mill", 3.5),
                },
                {
                    "type": "filter",
                    "kind": "highshelf",
                    "cutoff": 1820,
                    "gain": mod("0dB", "auto.mill", -3.1),
                },
                "gain gain=7.8dB",
                "limiter ceiling=-1.3dB release=110ms",
                {"type": "gain", "gain": mod("0dB", "auto.chase", 1.42)},
                {"type": "gain", "gain": mod("0dB", "auto.fold", 1.48)},
                {"type": "gain", "gain": mod("0dB", "auto.blade", 1.44)},
                {"type": "gain", "gain": mod("0dB", "auto.shear", -6)},
                {"type": "gain", "gain": mod("0dB", "auto.skip", -5)},
                {"type": "gain", "gain": mod("0dB", "auto.air", -6.7)},
                {"type": "gain", "gain": mod("0dB", "auto.space", -5.3)},
                {"type": "gain", "gain": mod("0dB", "auto.push", -5.9)},
                {"type": "gain", "gain": mod("0dB", "auto.clutchpoints", -5.4)},
                {"type": "gain", "gain": mod("0dB", "auto.downstroke", -5.7)},
                {"type": "gain", "gain": mod("0dB", "auto.chisel", -5.1)},
                {"type": "gain", "gain": mod("0dB", "auto.splitheel", -5.9)},
                {"type": "gain", "gain": mod("0dB", "auto.airbrake", -5.7)},
                {"type": "gain", "gain": mod("0dB", "auto.pressurecut", -5.6)},
                {"type": "gain", "gain": mod("0dB", "auto.catchstep", -6.2)},
                {"type": "gain", "gain": mod("0dB", "auto.jag", -5.73)},
            ],
        },
    }


if __name__ == "__main__":
    path = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).resolve().parents[3] / "songs/chirpers17-t8.yaml"
    )
    path.write_text(json.dumps(build(), indent=2) + "\n")
