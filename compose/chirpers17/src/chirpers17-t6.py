"""Minefield Disco. Keep the heel on the floor even as the downbeat disappears."""

import json
import sys
from collections import defaultdict
from pathlib import Path

TEMPO = 136
S = 12  # ticks per sixteenth
BAR = 16 * S
FORM = [
    ("live", 4),
    ("bounce", 8),
    ("crawl", 12),
    ("lights", 8),
    ("bounce2", 8),
    ("run", 8),
    ("black", 8),
    ("trip", 10),
    ("solo", 10),
    ("lights2", 12),
    ("run2", 8),
    ("step", 4),
    ("bounce3", 8),
    ("cut", 4),
]
FIFTH = {
    "G1": "D2",
    "A1": "E2",
    "B1": "F#2",
    "C2": "G2",
    "C#2": "G#2",
    "D2": "A2",
    "E2": "B2",
    "F#2": "C#3",
    "F#1": "C#2",
    "F2": "C3",
}
LIGHTS = [
    ("G1", "B3,D4,A4"),
    ("B1", "D4,F#4,B4"),
    ("A1", "C#4,E4,B4"),
    ("F#1", "A#3,C#4,E4"),
]
# Burn up the octave, then find the D/C# the strings have just left behind.
TOP = [
    ((0, "B4", 5), (6, "D5", 3), (10, "C#5", 4)),
    ((0, "B4", 7), (10, "F#4", 2), (13, "B4", 3)),
    ((0, "C#5", 6), (7, "B4", 2), (10, "A4", 4)),
    ((0, "F#4", 6), (7, "A#4", 3), (11, "C#5", 4)),
]


# The D and C# on the far side of the jump lead down to the
# original pedal. Use Gravity Knife's first four attacks, not its notes.
HOOK = ("D2", "C#2", "B1", "F#1")
SLOTS = (0, 2, 5, 6)


def up(n, k=1):
    return n[:-1] + str(int(n[-1]) + k)


def score(seq, end):
    words = []
    pos = 0
    for t, n, d, v, expr in sorted(seq):
        assert pos <= t < t + d <= end, (t, n, pos, d)
        if t > pos:
            words.append(f"R/{(t - pos) / 48:.9f}b")
        words.append(f"{n}/{d / 48:.9f}b@{v:.3f}{expr}")
        pos = t + d
    if end > pos:
        words.append(f"R/{(end - pos) / 48:.9f}b")
    return " ".join(words)


def compose():
    tracks = defaultdict(list)
    pedal = []
    charge = []
    start = 0
    for part, size in FORM:
        bounce = part.startswith("bounce")
        chorus = part.startswith("lights")
        run = part.startswith("run")
        half = part in ("trip", "solo")
        black = part == "black"
        intro = part == "live"
        end = part == "cut"
        for bar in range(size):
            t = start
            start += BAR
            last = bar == size - 1
            f = bar % 4
            brass_jump = part == "bounce" and bar == 6
            pressure = (0.34, 0.65, 0.45, 0.85)[f] if not black else 0.14 + bar * 0.11
            charge.append([f"{t / 48:g}b", pressure])
            pedal.extend(
                [
                    [f"{t / 48:g}b", 0.15 + 0.13 * f],
                    [f"{t / 48 + 2.5:g}b", 0.93 - 0.05 * f],
                ]
            )

            def add(track, s, n, width, v, expr="", lag=0, t=t):
                duration = round(width * S) - 2 - max(lag, 0)
                assert (
                    0 <= s * S + lag < BAR
                    and duration > 0
                    and s * S + lag + duration <= BAR + S
                ), (track, s, width, n)
                tracks[track].append((t + s * S + lag, n, duration, v, expr))

            def spring(s, n, d=1, v=0.83, slide="0", add=add):
                add("spring", s, n, d, v, f"^pull={slide}^bite={v:.2f}>0.2>0.04")

            picks = []
            feet = set()

            def hit(s, n="B1", width=1, style="tight", v=0.89, picks=picks):
                picks.append((s, n, width, style, v))

            def stab(s, n, width=1, v=0.82, add=add):
                add("neon", s, n, width, v)

            def scratch(s, n="B1", hit=hit):
                hit(s, n, 1, "dead", 0.53)

            def thumb(s, n="B1", d=1, v=0.92, pop=False, add=add):
                # The thumb is short and dark. Hook the index finger under
                # the thinner string and pull it up into the next octave.
                snap = ".91>.63>.08" if pop else ".42>.17>.03"
                pull = "0.68>0.05>0" if pop else "0"
                add("thumb", s, n, d, v, f"^pop={snap}^pluck={pull}", lag=int(pop))

            if (part == "step" and bar in (2, 3)) or (part == "bounce3" and bar == 0):
                # Replace the last squeak with a snap up the octave.
                # The low answer comes from the other side. No fill
                # over the naked clap; the downbeat gets both cabs.
                row = (
                    ((8, "B1", 1.16), (14, "B2", 1.16))
                    if bar == 2
                    else ((8, "B1", 1.17), (10, "B2", 0.86))
                    if bar == 3
                    else ((0, "B1", 1.39),)
                )
                for s, key, w in row:
                    high = key == "B2"
                    lift = (
                        ("-2.2>-.31>.22>0" if bar == 2 else ".48>0>-.31")
                        if high
                        else ".51>.08>-.12"
                    )
                    for side in (0, 1) if bar == 0 else (int(bar == 3),):
                        chord = key if high else "B1,F#2"
                        add(
                            ("shockL", "shockR")[side],
                            s,
                            chord,
                            w,
                            0.98,
                            f"^up={side}^pm={0.19 if high else 0.73}^vaulting={lift}",
                            lag=side,
                        )
                    if not high:
                        add(
                            "chuck",
                            s,
                            "B1",
                            0.93,
                            0.89,
                            f"^pm=.87^vaulting={lift}",
                            lag=1,
                        )
                        add("sidekick", s, "k", 0.91, 0.96)
                    add(
                        "anchor",
                        s,
                        key,
                        w if high else w + 0.14,
                        0.97,
                        f"^vaulting={lift}",
                        lag=0 if high else 2,
                    )
                    add(
                        "volt" if bar != 3 else "rack",
                        s,
                        key,
                        w,
                        0.96,
                        f"^vaulting={lift}^tread="
                        + (".19>.97>.61>.03" if high else ".77>.34>.07"),
                    )
            if part == "bounce2" and bar < 6:
                # Four under six: let the thumb show the dance before
                # the strings come in. Keep the C# on the short foot.
                if bar < 4:
                    for j, s in enumerate((0, 3, 6, 9, 12, 15)):
                        key = (
                            ("B1", "B1", "D2", "C#2", "B1", "F#2"),
                            ("B1", "B2", "D2", "C#2", "F#1", "A1"),
                            ("B1", "B1", "D2", "C#2", "B1", "B2"),
                            ("B1", "B2", "D2", "C#2", "C2", "B1"),
                        )[bar][j]
                        add(
                            "thumbprint",
                            s,
                            key,
                            (1.62, 0.83, 1.08, 1.66, 1.25, 0.82)[j],
                            1 if j != 1 else 0.91,
                        )
                        if bar == 0 and s < 12:
                            continue
                        if bar < 2 or j not in (2, 3):
                            for side, amp in enumerate(("clubL", "clubR")):
                                pair = key + "," + up(key) if j in (1, 3) else key
                                whack = "-.21>0>0>-.23" if j == 3 else ".73>0>-.11"
                                add(
                                    amp,
                                    s,
                                    pair,
                                    (1.32, 0.82, 0.97, 1.62, 1.25, 0.85)[j],
                                    0.98,
                                    f"^pm={0.24 if j in (1, 3) else 0.88}^up={(side + j) % 2}^whack={whack}",
                                    side,
                                )
                            add(
                                "brawler",
                                s,
                                key,
                                (1.42, 0.94, 0.91, 1.57, 1.19, 0.89)[j],
                                0.96,
                                "^whack=.31>0>-.14^punch=.96>.26>.08",
                            )
                        add("stick", s, "ft" if j % 2 else "t2", 0.77, 0.75, lag=2)
                if bar >= 2:
                    for j, s in enumerate((6, 9)):
                        call = ("D4", "C#4")[j] if bar % 2 == 0 else ("F#4", "E4")[j]
                        answer = up(call, -1) if bar < 4 else call
                        arching = "-.63>0>.1" if not j else ".4>0>0>-1.3"
                        add(
                            "whip",
                            s,
                            answer + "," + up(answer),
                            1 if not j else 1.92,
                            0.99,
                            "^pm=.11^whack=" + arching,
                        )
                        add(
                            "prism",
                            s,
                            call,
                            1.25 if not j else 1.82,
                            0.95,
                            "^whack=" + arching + "^punch=.21>1>.71>.15",
                            1,
                        )
                for s in (0, 4, 8, 12):
                    add(
                        "solekick",
                        s,
                        "k",
                        1.1,
                        0.98 if not s % 8 else 0.84,
                        lag=1 if s % 8 else 0,
                    )

            def drop(offset, who, flip=False, add=add, hit=hit, thumb=thumb, part=part):
                # Let the bend or the bass carry the empty beat. Keep
                # the clipped middle pair off the two and four claps.
                for j, off in enumerate(SLOTS):
                    s = offset + off
                    n = HOOK[3 - j if flip else j]
                    width = (1, 1, 1, 2)[j]
                    if who == "amps" and offset == 8 and j == 2 and part == "crawl":
                        width = 0.42
                    if who == "thumb":
                        thumb(
                            s,
                            up(n) if j in (0, 3) else n,
                            width,
                            0.98 if j != 2 else 0.8,
                            j in (0, 3),
                        )
                    elif who == "amps":
                        hit(
                            s,
                            n,
                            width,
                            "open" if j in (0, 3) else "tight",
                            1 if not j else 0.9,
                        )
                    else:
                        add(
                            "beam",
                            s,
                            up(n, 3),
                            width,
                            0.94 if j != 2 else 0.77,
                            "^pull=-1>0>0" if j == 3 else "",
                        )

            if end and last:
                hit(0, "G1", 2, "tight", 1)
                feet.add(0)
            elif end and bar == 1:
                # The last octave jump comes back to the floor. Hand D
                # to the synth while the strings fall B to A. Let the
                # snare speak on its own before the answer jumps back.
                hit(0, "B1", 1, "tight", 1)
                hit(2, "B2", 2, "snap", 0.97)
                scratch(5)
                hit(6, "B1", 0.86, "tight", 0.98)
                hit(8, "A1", 3, "open", 1)
                hit(13, "B1", 1, "tight", 0.96)
                hit(15, "F#2", 1, "snap", 0.9)
                spring(0, "B1", 2, 0.92)
                spring(2, "B2", 2, 0.85, "0>0>0>-5")
                spring(6, "D2", 1, 0.96)
                spring(9, "C#2", 1.5, 0.87)
                spring(13, "B1", 1, 0.91)
            elif bounce or intro or end:
                # Heel down on B, jump the octave on the AND. The wrist comes
                # back across dead strings on 5; D and C# cross the quarters.
                hit(0, "B1", 1, "tight", 1)
                # The machine gets the high part alone on the second bounce.
                exchange = part == "bounce3" and bar < 4
                if exchange:
                    # The bass keeps the pop for two laps. Then the
                    # hollow saw takes it while the riff comes home.
                    if bar < 2:
                        thumb(2, "B2", 1, 1, True)
                    else:
                        add("beam", 2, "B4,F#5", 1, 0.96, "^pull=-1>0>0")
                elif part != "bounce2" or bar >= 4:
                    hit(2, "B2", 2, "snap", 0.97)
                scratch(5)
                if part == "bounce2" and bar < 4:
                    hit(8, "B1", 1, "tight", 0.97)
                    stab(6, "D4,F#4,A4", 2, 0.94)
                    stab(9, "C#4,E4,G4", 2, 0.89)
                else:
                    hit(6, "D2", 2, "open", 0.99)
                    hit(9, "C#2", 2, "snap", 0.96)
                if f == 0 or end:
                    hit(12, "B1", 1, "tight", 1)
                    hit(13, "B1", 1, "tight", 0.79)
                    hit(15, "F#2", 1, "snap", 0.9)
                elif f == 1:
                    hit(12 if exchange else 11, "F#1", 2, "tight", 0.98)
                    hit(14, "A1", 2, "open", 1)
                elif f == 2:
                    if not exchange:
                        hit(11, "B1")
                    hit(12, "B1")
                    scratch(14)
                elif not last:
                    hit(12, "C2", 3, "open", 1)
                if not (intro and bar == 0):
                    spring(0, "B1", 1 if exchange else 2, 0.92)
                    if brass_jump:
                        spring(2, "B2", 1, 0.96, "-.72>0>.07>0")
                    elif not exchange:
                        spring(2, "B2", 2, 0.85, "0>0>0>-5")
                    elif bar >= 2:
                        spring(2, "B2", 1, 0.95, "-1>0>0")
                    spring(6, "D2", 2, 0.9)
                    spring(9, "C#2", 2, 0.85)
                    if f == 2:
                        spring(13, "F#2", 3, 0.89, "0>3>5")
                    elif f == 3 and not last:
                        spring(12, "C2", 4, 0.96, "0>0>-1")
                    elif f == 1:
                        spring(14, "A1", 2, 0.8)
                if bounce and f in (0, 2) and not (part == "bounce2" and bar < 4):
                    stab(4, "D4,F#4", 1)
                    stab(12 if exchange else 11, "C#4,E4", 1)
                if part in ("bounce2", "bounce3") and f % 2:
                    # Two turnarounds: one full-speed, one falling off the deck.
                    add(
                        "vinyl",
                        12 if exchange else 11,
                        "B3" if f == 1 else "F#3",
                        4,
                        0.79,
                    )
                if part == "bounce3":
                    for s, n, d in TOP[f]:
                        if not exchange:
                            add("lead", s, n, d, 0.83)
                        elif s >= 6:
                            # Skip the pickup to four. Put the whole
                            # turn on the snare instead.
                            if s == 11:
                                add("lead", 12, n, 3, 0.91)
                            else:
                                add("lead", s, n, 1 if s == 10 else d, 0.91)
            elif part == "crawl" and bar >= 8:
                # A two-beat figure traded across the bar. Pull the
                # octave from the opening riff in between each pair.
                if f in (0, 2):
                    drop(0, "thumb", f == 2)
                    hit(8, "B1", 1, "tight", 1)
                    hit(10, "B2", 1, "snap", 0.98)
                    hit(13, "D2", 1, "snap", 0.97)
                    hit(14, "C#2", 1, "tight", 0.93)
                    stab(4, "D4,F#4" if not f else "C#4,E4", 1, 0.9)
                else:
                    for j, k in enumerate((0, 2, 5, 6)):
                        spring(
                            k,
                            ("B1", "B2", "D2", "C#2")[j],
                            0.67 if j == 2 else 1,
                            0.95,
                            "0>-5" if j == 1 else "0",
                        )
                    # The lights come on in the middle of the low
                    # exchange. Take the last offbeat up to E both
                    # times; the second answer runs backwards later.
                    line = (
                        ("B4", "C5", "A4", "E5") if f == 1 else ("A4", "C5", "B4", "E5")
                    )
                    for j, n in enumerate(line):
                        add(
                            "spark",
                            2 + 4 * j,
                            n,
                            0.92,
                            0.97 if j == 3 else 0.86,
                        )
                    drop(8, "amps", f == 3)
                    if f == 3:
                        add("beam", 0, "F#4", 3, 0.91, "^pull=0>0>2")
                        stab(4, "A#3,C#4,E4", 1, 0.9)
                    else:
                        add("vinyl", 0, "F#3", 3, 0.78)
            elif part == "crawl":
                # Don't touch the first spring or the first guitar answer.
                # Teach the bow the high strings' D C# B F#. Catch
                # the B on three; the amps answer it an eighth later.
                # Spring the notes, then let the thumb play against them.
                if bar in (2, 3, 6, 7):
                    again = bar > 3
                    if f == 2:
                        for j, (s, key) in enumerate(
                            (
                                (2, "D2"),
                                (5, "C#2"),
                                (8, "B1"),
                                (13, "F#1"),
                            )
                        ):
                            width = (1.55, 1.95, 1.45, 1.91)[j]
                            # Give the heel a single wide B. Next time
                            # the cabinets chase the whole stroke.
                            if j == 2 or again:
                                shape = key + ("," + FIFTH[key] if j == 2 else "")
                                for side, lane in enumerate(("dragL", "dragR")):
                                    add(
                                        lane,
                                        s,
                                        shape,
                                        (1.04, 0.84, 1.37, 1.22)[j],
                                        0.92 - 0.04 * side,
                                        f"^pm={0.18 if j == 2 else 0.73}^up={j % 2}",
                                        lag=side + (2 if j == 2 else 0),
                                    )
                            if not again:
                                spring(
                                    s,
                                    key,
                                    (1.09, 1.34, 1.17, 1.12)[j],
                                    0.99 if j == 2 else 0.91,
                                    (
                                        "-2.1>-.05>0",
                                        ".91>0>-.08",
                                        ".49>0>-.07",
                                        ".38>0>-.89",
                                    )[j],
                                )
                            curve = (
                                "-1.23>-.35>0>.06",
                                "0>.16>.78>1.71" if not again else "0>-.21>-.58>-1.6",
                                ".22>0>0>-.21",
                                "0>-.36>-.98",
                            )[j]
                            rub = ".09>.34>.93>.96>.67>.16"
                            if again:
                                # Catch the winding of the return stroke.
                                rub = ".32>.93>.62>1>.37>.14"
                                add(
                                    "rosin",
                                    s,
                                    up(key),
                                    width - 0.21,
                                    0.97 if j in (1, 2) else 0.79,
                                    f"^grainbow={rub}^sigh={curve}",
                                    lag=1,
                                )
                            add(
                                "fiddle",
                                s,
                                key,
                                width,
                                0.96 if j == 1 else 0.89,
                                f"^sawbow={rub}^sigh={curve}",
                            )
                            if j in (1, 2):
                                add(
                                    "filament",
                                    s,
                                    up(key, 2 if again else 1),
                                    width - 0.12,
                                    0.74,
                                    f"^sawbow={rub}^sigh={curve}",
                                    lag=2,
                                )
                    else:
                        for j, (s, n) in enumerate(
                            ((2, "D4"), (5, "C#4"), (8, "B3"), (10, "F#3"))
                        ):
                            # First string, then a spreading sixth above.
                            key = up(n) if again and j >= 2 else n
                            harmony = ("F#3", "E3", "D3", "A#2")[j]
                            bend = (
                                ".82>.16>0>-.09" if j % 2 == 0 else "0>.11>-.36>-1.04"
                            )
                            for side, name in enumerate(("pinchL", "pinchR")):
                                add(
                                    name,
                                    s,
                                    key
                                    if not side
                                    else up(harmony)
                                    if again and j >= 2
                                    else harmony,
                                    (1.38, 1.83, 0.87, 1.59)[j],
                                    0.99 if side == 0 else 0.84,
                                    f"^pm=.11^up={(j + side) % 2}^whip={bend}",
                                    lag=side,
                                )
                        for j, s in enumerate(
                            (1, 3, 6, 7, 11, 13, 14, 15)
                            if again
                            else (1, 3, 6, 7, 11, 14)
                        ):
                            hand = "rimL" if j % 4 in (0, 3) else "rimR"
                            add(
                                hand,
                                s,
                                "rs"
                                if j < 4
                                else "t1"
                                if j in (4, 5)
                                else "t2"
                                if j == 6
                                else "ft",
                                0.77,
                                1 if j in (0, 2, 4, 7) else 0.83,
                            )
                    for s in (0, 4, 8 if f == 2 else 9, 12):
                        add("instep", s, "k", 0.94, 0.95 if s % 4 == 0 else 0.86)
                    for s in (4, 12):
                        add("slapback", s, "s", 2, 0.92, lag=2)
                # A bar of bass questions, a bar of guitar answers.
                root = ("B1", "B1", "G1", "F#1")[f]
                for j, s in enumerate(
                    (
                        (0, 2, 5, 7, 10, 14),
                        (0, 3, 6, 9, 11, 14),
                        (0, 2, 6, 7, 10, 12, 15),
                        (0, 2, 5, 8, 10, 14),
                    )[f]
                ):
                    n = (
                        up(root)
                        if j == 1
                        else ("D2", "C#2", "B1", "A#1")[f]
                        if s == 10
                        else root
                    )
                    if bar == 2 and s not in (0, 10):
                        continue
                    if bar == 1 and s >= 6:
                        # Start the high-string refrain two bars early,
                        # down on the bent low pair. Two short synth
                        # replies either side of the bare backbeat.
                        if s == 6:
                            hit(s, "D2", 1.23, "open", 0.99)
                        elif s == 9:
                            hit(s, "C#2", 1.38, "snap", 0.95)
                        elif s == 11:
                            hit(s, "B1", 0.42, "tight", 0.88)
                            spring(s, "B2", 0.46, 0.84, ".37>0>-.11")
                        else:
                            hit(s, "F#1", 0.85, "snap", 0.99)
                            spring(s, "F#2", 0.86, 0.99, "-1.5>0>.25>0>-.66")
                        continue
                    if bar in (4, 6):
                        if s not in (0, 10):
                            thumb(s, n, 1, 0.93 if j == 1 else 0.84, pop=j in (1, 4))
                    elif f % 2 == 0:
                        spring(
                            s,
                            n,
                            1.42 if bar == 2 and s == 10 else 2 if s in (0, 10) else 1,
                            0.92 if j == 0 else 0.81,
                        )
                    if f % 2 or s in (0, 10):
                        hit(
                            s,
                            n,
                            1,
                            "snap" if j == 1 else "tight",
                            0.97 if j == 0 else 0.82,
                        )
                if f in (1, 3):
                    scratch(4)
                    if bar != 1:
                        spring(12, "F#2", 2, 0.91, "0>-5>-7")
                if bar >= 4:
                    stab(13, ("F#4,A4", "C#4,E4", "B3,D4", "A#3,C#4")[f], 2, 0.88)
            elif part == "lights":
                root, chord = LIGHTS[f]
                # The third flick falls through the floor. Slide
                # C# B A into F#; reverse the grip and spring back
                # onto the brass G. Leave the spaces after it open.
                if bar in (2, 3):
                    answer = (
                        ("C#2", "B1", "A1", "E2")
                        if bar == 2
                        else ("F#1", "A#1", "C#2", "F#2")
                    )
                    bends = (
                        (
                            "3.3>1.2>.11>0>-.35",
                            "1.91>.4>.08>0",
                            "2>.5>0>0>-.44",
                            "-.57>0>.09>-.18",
                        )
                        if bar == 2
                        else (
                            "-2.1>-.22>0>.17",
                            "-2.7>-.4>0>.06",
                            "-2.3>-.13>0>.16",
                            "-4>-.49>0>.21",
                        )
                    )
                    for j, (n, bend) in enumerate(zip(answer, bends, strict=True)):
                        s = 2 + 4 * j
                        held = bar == 2 and j == 1
                        ex = "^plummet=" + (
                            "0>.04>0>-.18>-1.65>-2.14>-2>-1.99" if held else bend
                        )
                        for side, name in enumerate(("dropL", "dropR")):
                            add(
                                name,
                                s,
                                n,
                                3.94
                                if held
                                else 1.27
                                if bar == 3 and j == 2
                                else 2.26
                                if j % 2 == 0
                                else 1.56,
                                0.995 - 0.043 * side,
                                ex
                                + f"^up={(j + side) % 2}^pm={0.05 if held else 0.12 if j % 2 == 0 else 0.74}",
                                lag=side,
                            )
                        add(
                            "diesel",
                            s,
                            n,
                            3.54 if held else 1.56,
                            0.52 if held else 0.73,
                            ex,
                        )
                        add(
                            "latch",
                            s,
                            n,
                            3.38 if held else 1.8,
                            0.31 if held else 0.69,
                            ex + "^metallic=.16>.64>.32>.05",
                            lag=2,
                        )
                        add("padkick", s - 2, "k", 1, 0.98 if j % 2 == 0 else 0.83)
                        if j % 2:
                            add("collar", s - 2, "s", 1, 0.96, lag=1)
                        if bar == 3 and j == 2:
                            # One string bends C# up to the minor
                            # seventh across the clap, then releases.
                            add(
                                "arch",
                                s,
                                "C#4",
                                3.76,
                                1,
                                "^plummet=-.075>0>.19>2.85>3>2.89>3.06>2.85>-.16^pm=.06",
                                lag=1,
                            )
                        elif held:
                            add("arch", s, "B2", 3.86, 0.85, ex + "^pm=.11", lag=1)
                        elif j in (0, 3):
                            add("arch", s, up(n), 1.75, 0.98, ex + "^pm=.23", lag=1)
                if bar == 4:
                    add("arch", 0, "G2,D3", 1.83, 0.99, "^plummet=-.5>0>.11>0^pm=.04")
                    add("beacon", 0, "G2", 1.69, 0.97, "^arcflash=.26>.98>.25")
                    add("beacon", 2, "E4", 1.3, 0.96, "^arcflash=.19>.72>.14", lag=1)
                    add("padkick", 0, "k", 1, 1)
                # Stop the chords before the clap. The keys and the
                # plectrums meet on two and four, never across them.
                for s in (0, 8):
                    hit(s, root, 2 if bar < 4 else 1, "open", 1)
                    hit(s + 4, root, 1, "snap", 1)
                    stab(s + 4, chord, 1, 0.97)
                if bar < 4:
                    for s, n, d in TOP[f]:
                        # The last C# steps up beside the other three
                        # pickups. Stop all four just before the clap.
                        add(
                            "lead",
                            10 if s == 11 else s,
                            n,
                            min(d, 2 if s < 10 else 1),
                            0.97,
                        )
                    for s in (2, 6, 10, 14):
                        spring(
                            s,
                            up(root) if s == 10 else root,
                            0.75 if s in (2, 10) else 1,
                            0.91,
                        )
                    hit(14, "B1", 2, "tight", 0.92)
                else:
                    # Turn the foundry bells backwards. One pass on
                    # the saw, one on the wah, then exchange halves.
                    for j, n in enumerate(("E4", "B3", "C4", "A3")):
                        guitar = f == 1 or (f == 2 and j < 2) or (f == 3 and j >= 2)
                        s = 4 * j + 2
                        add(
                            "lead" if guitar else "beam",
                            s,
                            up(n) if guitar else n,
                            1,
                            1,
                        )
                        if j % 2 == f % 2:
                            thumb(s, up(n, -1), 1, 0.95, True)
            elif part == "lights2" and 4 <= bar < 8:
                # Cut the sustained guitars into a bass and keyboard exchange.
                # Keep the four roots G B A F# but let each low attack
                # be answered by the note an octave above the string.
                root, chord = LIGHTS[f]
                hit(0, root, 2, "tight", 1)
                hit(8, root, 2, "snap", 0.97)
                thumb(2, up(root), 2, 0.96, True)
                thumb(5, root, 1, 0.76)
                thumb(6, "D2" if not f % 2 else "C#2", 2, 0.92, True)
                thumb(10, up(root), 1, 0.94, True)
                thumb(12, root, 1, 0.83)
                if f < 3:
                    thumb(15, root, 1, 0.72)
                stab(4, chord, 1, 0.93)
                stab(11, chord, 2, 0.84)
                # Send the top of the old melody to the buzzy oscillator.
                # The wah answers on the last pulse rather than shadowing it.
                n = TOP[f][0][1]
                add("beam", 0, n, 6, 0.88, "^pull=-1.4>0>0>0")
                add("lead", 13, TOP[f][-1][1], 3, 0.89)
            elif chorus:
                root, chord = LIGHTS[f]
                hit(0, root, 6, "open", 1)
                hit(7, root)
                hit(8, root, 5, "open", 0.98)
                if not last:
                    hit(14, "B1", 2, "tight", 0.92)
                for s in (2, 6, 10, 14):
                    spring(
                        s, up(root) if s == 10 else root, 2, 0.76 if s == 6 else 0.85
                    )
                for s, n, d in TOP[f]:
                    add("lead", s, n, d, 0.94)
                stab(2, chord, 2, 0.96)
                stab(10, chord, 3, 0.84)
                if part == "lights2" and bar >= 4:
                    add("beam", 0, up(TOP[f][0][1], -1), 8, 0.71, "^pull=0>0>0>2")
                    add("beam", 10, up(TOP[f][-1][1], -1), 5, 0.75)
            elif part == "run2" and bar >= 2:
                # Six bars left in the sprint. Answer the fast picks with
                # the opening octave, then start taking the band away.
                if bar < 4:
                    for s in (0, 1, 2, 4, 7):
                        hit(
                            s,
                            ("D2" if f == 2 else "C#2") if s == 4 else "B1",
                            1,
                            "snap" if s == 4 else "tight",
                            0.98 if not s % 4 else 0.8,
                        )
                    for j, s in enumerate((8, 10, 13, 14)):
                        thumb(
                            s,
                            ("B1", "B2", "D2", "C#2")[j],
                            1,
                            0.97 if j in (0, 1) else 0.82,
                            j in (1, 2),
                        )
                    stab(6, "D4,F#4" if bar == 2 else "C#4,E4", 1, 0.89)
                elif bar in (4, 5):
                    # First bar is fingers and hats, no hidden foot, keys,
                    # snare or rhythm amps. Pop the D where a clap would sit.
                    for j, s in enumerate(
                        (0, 2, 5, 6, 9, 12, 13, 15) if bar == 4 else (0, 2, 5, 6, 9, 12)
                    ):
                        n = ("B1", "B2", "B1", "D2", "C#2", "B1", "B2", "F#2")[j]
                        thumb(
                            s,
                            n,
                            2 if s in (0, 2, 6, 9) else 1,
                            (1, 0.92, 0.46, 0.99, 0.88, 0.96, 0.91, 0.72)[j],
                            j in (1, 3, 6),
                        )
                    for s in (0, 2, 4, 6, 8, 9, 10, 12, 14):
                        add(
                            "hat",
                            s,
                            "oh" if s in (2, 10) else "h",
                            1,
                            0.85 if s % 4 == 2 else 0.54,
                        )
                    if bar == 5:
                        for s in (0, 8):
                            add("kick", s, "F#2", 2, 1)
                        add("lead", 14, "F#4", 1, 0.95)
                        add("lead", 15, "A4", 1, 0.94)
                    continue
                else:
                    # Drive those last two sixteenths straight into a B
                    # fifth. Before the bell figure, anticipate the G of 7.
                    hit(0, "B1", 3, "open", 1)
                    hit(3, "B1", 1, "tight", 0.89)
                    if not last:
                        for j, s in enumerate((4, 6, 9, 10, 12, 15)):
                            hit(
                                s,
                                ("D2", "C#2", "B1", "B1", "G1", "F#1")[j],
                                1,
                                "snap" if not j % 2 else "tight",
                                0.95,
                            )
                        add("lead", 0, "B4", 7, 0.93)
                        spring(7, "B2", 2, 0.91, "0>-5>-12")
                        spring(13, "G2", 2, 0.88, "0>0>-7")
                    else:
                        for j, s in enumerate((4, 6, 8)):
                            hit(s, ("G1", "Bb1", "A1")[j], 2, "tight", 0.96)
                        spring(5, "G2", 1, 0.87)
                        spring(7, "Bb2", 1, 0.9)
                        spring(9, "A2", 1, 0.92)
            elif part == "run" and bar < 4:
                # Jump on the offbeat, then let the two halves swap
                # places. One late slap opens the door for the saw.
                turn = bar >= 2
                off = 8 if turn else 0
                thumb(off, "B1", 1, 1)
                thumb(off + 2, "B2", 1, 0.98, True)
                thumb(off + 5, "B1", 1, 0.48)
                thumb(off + 6, "D2", 1, 0.98, True)
                if bar in (0, 3):
                    drop(8 - off, "amps", bar == 3)
                    stab(off + 4, "D4,F#4,A4", 1, 0.88)
                    if bar == 3:
                        # The hook runs right into the first straight pick.
                        hit(15, "C#2", 1, "tight", 0.94)
                else:
                    drop(8 - off, "beam", bar == 2)
                    for k, n in ((0, "B1"), (2, "B2"), (6, "D2")):
                        hit(8 - off + k, n, 1, "tight" if not k else "snap", 0.98)
                    add("vinyl", off, "B3", 3, 0.69)
            elif part == "run" and bar in (5, 6):
                # Keep the conveyor belt going on one side, but leave
                # the snare a breath on both beats. Pass the falling
                # line to the right hand, one note per quarter.
                for beat, n in enumerate(HOOK if bar == 5 else HOOK[::-1]):
                    s = beat * 4
                    hit(s, n, 1, "snap", 1)
                    # Give the last three notes of the lights to the
                    # guitars, then let the answering pulse reverse them.
                    # The fourth offbeat belongs to both players.
                    line = ("B1", "C2", "A1") if bar == 5 else ("A1", "C2", "B1")
                    reply = line[beat] if beat < 3 else "E2"
                    spring(s + 1, up(n), 0.67, 0.85)
                    # B minor and A major. Turn the third and fifth
                    # over with the bass. Leave C and E bare.
                    if beat in (0, 2):
                        stab(s + 2, "D4,F#4" if reply == "B1" else "C#4,E4", 1, 0.92)
                    if bar == 5 or beat == 3:
                        hit(s + 2, reply, 1, "snap", 0.96)
                    else:
                        add("bass", s + 2, reply, 1, 0.92)
                    if bar == 6 or beat == 3:
                        add("counter", s + 2, up(reply, 2), 1.17, 0.95)
            elif run:
                # Gallop into the first and third kick, not the backbeat.
                # The extra pick now follows the snare. In the second
                # sprint the same four attacks are split across two bars.
                for beat in range(4):
                    s = beat * 4
                    n = ("B1", "C#2", "D2", "F2")[(f + beat) % 4]
                    hit(s, n, 1, "open" if beat in (0, 2) else "snap", 1)
                    if not (last and beat >= 2):
                        for k in (1, 2, 3) if beat % 2 else (1, 2):
                            hit(s + k, "B1", 1, "tight", 0.73 + 0.035 * k)
                    spring(s + 1, up(n), 2, 0.84, "0>0>0>-12" if beat == 3 else "0")
                if part == "run2":
                    # Stretch the saw over the low chugs. Two bars,
                    # two calls: D C# B F#, F# B C# D.
                    drop(8 if bar else 0, "beam", bar == 1)
                    for j, s in enumerate((0, 3, 6)):
                        add(
                            "lead",
                            s + (0 if bar else 8),
                            ("B4", "D5", "C#5")[j],
                            (2, 1, 2)[j],
                            0.88,
                        )
                elif not last:
                    add("vinyl", 5, "F#3", 2, 0.78)
            elif black:
                # Lose the kick. At the second glass tick the low
                # drums take the spring's rhythm, then the two notes
                # on the strings. No roll over the last clap.
                # The rim counts it in. Hand the descent from glass
                # to frets, then play it twice as fast into the clap.
                if bar in (4, 5, 7):
                    for j, root in enumerate(HOOK):
                        pos = j * (2 if bar == 7 else 4)
                        lean = ".27>0>-.05" if j < 3 else ".45>0>0>-1.9"
                        if bar != 4:
                            for side, name in enumerate(("combL", "combR")):
                                add(
                                    name,
                                    pos,
                                    root,
                                    0.61
                                    if bar == 5 and j == 2
                                    else 0.83
                                    if bar == 5 or j == 3
                                    else 1.14,
                                    0.9 if bar == 5 else 0.98,
                                    f"^up={j % 2}^grip={lean}",
                                    side,
                                )
                            if bar == 7 or j in (1, 2):
                                add(
                                    "pluck",
                                    pos,
                                    root,
                                    0.63 if bar == 5 else 0.79 if j == 3 else 1.2,
                                    0.98 if bar == 5 else 0.85,
                                    "^grip=" + lean,
                                )
                        if bar != 5:
                            add(
                                "rubber",
                                pos,
                                up(root),
                                0.50
                                if bar == 4 and j == 2
                                else 0.79
                                if bar == 7 and j == 3
                                else 1.28,
                                0.82,
                                f"^grip={lean}^chew=.38>1>.08",
                            )
                            add(
                                "zing",
                                pos,
                                up(root, 2),
                                0.50
                                if bar == 4 and j == 2
                                else 0.83
                                if bar == 7 and j == 3
                                else 1.36,
                                0.9,
                                "^grip=" + lean,
                                1,
                            )
                if bar in (5, 6):
                    calls = (0, 2, 6, 9, 10, 12, 14)
                    if bar == 5:
                        for j, s in enumerate(calls):
                            add(
                                "tub",
                                s,
                                ("ft2", "ft", "t2", "ft2", "ft", "t2", "ft2")[j],
                                1.45 if s in (0, 2, 6) else 1,
                                (0.91, 0.78, 0.9, 0.84, 0.69, 0.94, 0.71)[j],
                            )
                    else:
                        for j, (s, n) in enumerate(
                            zip(calls, ("B1", "B1", "C#2", "B1", "C#2", "B1", "C#2"))
                        ):
                            bite = s in (0, 6, 12)
                            amt = 0.92 if bite else 0.73
                            width = 1.36 if bite else 0.79
                            pull = ".57>.08>0>-.23" if bite else "-.66>0>0"
                            # The first pair gets the pick. Let the
                            # glass and the sub finish it on their own.
                            if j > 1:
                                amt *= 0.68 if j == 2 else 0.43
                            for side, amp in enumerate(
                                ("combL", "combR") if j < 2 else ()
                            ):
                                add(
                                    amp,
                                    s,
                                    n,
                                    width,
                                    amt,
                                    f"^up={(j + side) % 2}^grip={pull}",
                                    side,
                                )
                            add("pluck", s, n, width, amt, "^grip=" + pull)
                            add(
                                "rubber",
                                s,
                                up(n),
                                width,
                                amt,
                                f"^grip={pull}^chew="
                                + (".25>.92>.16" if j < 2 else ".03>.27>.06"),
                            )
                            if n == "C#2":
                                add(
                                    "zing",
                                    s,
                                    up(n, 2),
                                    width,
                                    amt,
                                    "^grip=-.6>0>.14>0",
                                    1,
                                )
                    for s in (0, 4, 8, 12):
                        add("ankle", s, "k", 1.16, 0.75 if s == 0 else 0.56)
                spring(0, "B1", 2, 0.7)
                spring(2, "B2", 2, 0.8, "0>0>-7")
                spring(6, "D2", 2, 0.71)
                if not last:
                    spring(9, "C#2", 6, 0.78, "0>0>-2>-2>-2")
                if bar < 4:
                    scratch(5)
                    scratch(12)
                    add("clap", 4, "cp", 2, 0.76)
                    if bar < 2:
                        feet.update((0, 8))
                elif not last:
                    add("vinyl", 10, "F#3", 5, 0.58 + 0.03 * bar)
                    for s in range(0, 16, 4 if bar < 6 else 2):
                        add("rim", s, "rs", 1, 0.43 + 0.025 * s)
                else:
                    add("clap", 8, "cp", 2, 0.9)
            elif half:
                # Open up the first pass of the ten. Let the reset's octave
                # answer twice in the gaps. The hand on three stays free.
                if part == "trip" and bar < 2:
                    # Two boots, two blades. The synth calls B B D C sharp
                    # before the snare; the frets give it back ten steps
                    # later, carrying the last pair across the bar.
                    gearing = (
                        (
                            (0, "B1", 29),
                            (4, "B1", 11),
                            (6, "D2", 7),
                            (7, "C#2", 6),
                            (10, "B1", 16),
                            (14, "B1", 10),
                        )
                        if not bar
                        else (
                            (0, "D2", 7),
                            (1, "C#2", 7),
                            (4, "D2", 28),
                            (10, "D2", 6),
                            (11, "C#2", 5),
                            (14, "C#2", 32),
                        )
                    )
                    for cog, key, ticks in gearing:
                        driven = ticks >= 10
                        skew = (
                            "1.8>.24>0>-.08"
                            if driven
                            else ".43>0>-.11"
                            if key == "D2"
                            else ".13>0>-.67"
                        )
                        wide = ticks > 15
                        if driven or (bar and cog < 2):
                            for handn, amp in enumerate(("crusherL", "crusherR")):
                                chord = key + "," + FIFTH[key] if wide else key
                                add(
                                    amp,
                                    cog,
                                    chord,
                                    (ticks + 2) / S,
                                    0.99 - 0.04 * handn,
                                    f"^crush={skew}^up={int(not wide)}",
                                    handn,
                                )
                        add("piston", cog, key, (ticks + 2) / S, 0.98, "^crush=" + skew)
                        if not bar or cog >= 4:
                            high = (not bar and cog < 10) or (bar and cog in (10, 11))
                            add(
                                "rotary",
                                cog,
                                up(key, 2 if not driven else 1) if high else key,
                                (ticks + 2) / S,
                                0.97 if high else 0.73,
                                "^crush="
                                + skew
                                + "^openjaw="
                                + (".22>.98>.62>.1" if high else ".15>.42>.16"),
                            )
                        if wide:
                            add(
                                "shavings",
                                cog,
                                "D3",
                                (ticks - 3) / S,
                                0.92,
                                "^scuff=.15>.91>.33>.81>.17",
                                3,
                            )
                        if driven and (bar or cog != 4):
                            add("bootheel", cog, "k", 1, 0.92)
                    # The octave on four returns as the landing of D C# B.
                    answer_slot = 2 if bar else 12
                    add(
                        "rotary",
                        answer_slot,
                        "B2",
                        0.81,
                        0.94,
                        "^openjaw=.09>.86>.72>.32^crush=.42>0>-.16",
                    )
                    add("piston", answer_slot, "B1", 0.82, 0.90, "^crush=.35>0>-.17")
                    for cog in (4, 12) if not bar else (0, 12):
                        add("bootheel", cog, "k", 0.96, 0.8)
                    add("slab", 8, "s", 1.5, 0.97, lag=1)
                if part == "trip" and 2 <= bar < 5:
                    mill_hits = [
                        [(2, "B1", 1.3), (6, "B1", 1.3), (12, "B1", 2.68)],
                        [(2, "B1", 1.35), (6, "B1", 1.24), (12, "D2", 3.55)],
                        [(0, "B1", 2.6), (6, "C#2", 1.38), (10, "B1", 1.55)],
                    ][bar - 2]
                    for ms, mn, mw in mill_hits:
                        long = mw >= 2.5
                        curve = "-.51>.21>.07>0>-.12" if long else ".39>0>-.17"
                        for side, name in enumerate(("crusherL", "crusherR")):
                            add(
                                name,
                                ms,
                                mn + "," + FIFTH[mn] if long else mn,
                                mw,
                                0.99 - side * 0.04,
                                f"^crush={curve}^up={int(not long)}",
                                side,
                            )
                        add(
                            "piston",
                            ms,
                            mn,
                            mw,
                            0.98,
                            "^crush=" + curve,
                        )
                        add(
                            "rotary",
                            ms,
                            mn,
                            mw,
                            0.93 if bar < 4 else 0.67,
                            "^crush="
                            + curve
                            + (
                                "^openjaw=.19>.88>.41>.18"
                                if bar < 4
                                else "^openjaw=.12>.28>.43>.3"
                            ),
                        )
                        if long:
                            add(
                                "shavings",
                                ms,
                                "D3",
                                mw - 0.22,
                                0.93,
                                "^scuff=.15>.91>.33>.81>.17",
                                3,
                            )
                        add("bootheel", ms, "k", 1, 0.92)
                    if bar < 4:
                        # D C sharp falls onto the B. The first time the
                        # saw flicks it up high, then the picks take it.
                        for slot, finger in ((4, "D2"), (5, "C#2")):
                            attack = "^crush=.71>.04>-.19"
                            gate = 7 / S if slot == 4 else 6 / S
                            add("piston", slot, finger, gate, 0.97, attack)
                            add(
                                "rotary",
                                slot,
                                up(finger, 2 if bar == 2 else 1),
                                gate,
                                0.99,
                                attack + "^openjaw=.19>.91>.4>.07",
                            )
                            if bar == 3:
                                for lag, hand in enumerate(("crusherL", "crusherR")):
                                    add(
                                        hand,
                                        slot,
                                        up(finger) if lag else finger,
                                        gate,
                                        0.99 - 0.04 * lag,
                                        attack + f"^up={slot % 2}",
                                        lag,
                                    )
                    for ms, mn in [
                        [(9, "B1"), (10, "B2")],
                        [(0, "E2"), (1, "D2"), (9, "D2"), (10, "C#2")],
                        [(3, "B1"), (4, "B2")],
                    ][bar - 2]:
                        add(
                            "piston",
                            ms,
                            mn,
                            0.5 if bar == 4 and ms == 3 else 0.64 if bar == 3 else 0.84,
                            0.94 if bar < 3 else 0.78,
                            "^crush=1.3>0>-.32"
                            if mn != "B2"
                            else "^crush=.26>0>-4>-10",
                        )
                        add(
                            "rotary",
                            ms,
                            mn,
                            5 / S
                            if bar == 4 and ms == 3
                            else 0.59
                            if bar == 3
                            else 0.78,
                            0.86 if bar < 3 else 0.66,
                            "^openjaw=.77>.41>.28^crush=.65>0>-1.7",
                        )
                    for ms in ((0, 4), (4,), (4,))[bar - 2]:
                        add("bootheel", ms, "k", 0.96, 0.8)
                    add("slab", 8, "s", 1.5, 0.97, lag=1)
                # Hold one B against the octave flick, then let go for D.
                # Push the third fall back one beat. Cross the
                # ten-step low figure without moving the dance accents.
                if part == "trip" and bar in (4, 5, 6):
                    if bar == 4:
                        add("stator", 0, "B1", 4.77, 0.31, "^crush=-.85>.05>0>-.19")
                        add("wormL", 4, "B2", 0.52, 0.99, "^crush=.34>0>-.19^up=1")
                        add("wormR", 4, "B3", 0.52, 0.98, "^crush=.34>0>-.19^up=0", 1)
                        add(
                            "detent",
                            4,
                            "B3",
                            0.52,
                            0.99,
                            "^openjaw=.89>.53>.12^crush=.35>0>-.23",
                        )
                    for j, key in enumerate(("D2", "C#2", "B1")):
                        at = ((5, 6, 10), (4, 6, 8), (8, 10, 12))[bar - 4][j]
                        gate = (
                            (0.53, 1.25, 0.88),
                            (1.16, 0.5, 0.8),
                            (1.16, 0.5, 0.88),
                        )[bar - 4][j]
                        kink = "^crush=" + (
                            ".77>.05>-.14" if j < 2 else "1.39>.06>0>-.36"
                        )
                        add(
                            "detent",
                            at,
                            up(key, 2 if bar == 4 else 1),
                            gate,
                            0.96,
                            kink + "^openjaw=.9>.51>.24>.12",
                        )
                        if bar != 4 or j == 2:
                            add("stator", at, key, gate, 0.99, kink)
                        for lag, side in enumerate(("wormL", "wormR")):
                            if bar == 4 and j < 2 or bar == 5 and lag and j < 2:
                                continue
                            add(
                                side,
                                at,
                                up(key) if lag else key,
                                gate,
                                0.99 - 0.03 * lag,
                                kink + f"^up={(j + lag) % 2}",
                                lag,
                            )
                # Turn the heel's A C B E into a floor tom on strings.
                # Take the low doubled stroke off the high replies.
                # Leave the last two pickups to the left amp.
                if part == "trip" and 7 <= bar <= 9:
                    chain = (
                        (
                            (0, "C2", 0.59),
                            (1, "A1", 0.52),
                            (2, "B1", 1.73),
                            (4, "F#2", 0.5),
                            (5, "B2", 0.7),
                            (6, "B1", 1.4),
                            (12, "B1", 2.72),
                        ),
                        (
                            (0, "B1", 1.08),
                            (2, "B1", 1.71),
                            (4, "F#2", 0.51),
                            (6, "C2", 0.72),
                            (10, "A1", 0.86),
                            (12, "D2", 1.75),
                        ),
                        (
                            (0, "B1", 2.47),
                            (3, "B2", 0.68),
                            (4, "B1", 1.6),
                            (6, "C#2", 1.4),
                            (10, "B1", 0.47),
                            (11, "A1", 0.42),
                            (12, "F#1", 0.37),
                        ),
                    )[bar - 7]
                    # Put the low vowel under A, B and E. High C gets
                    # a short sub, then the low strings catch up.
                    reply_step = (11, 5, 9)[bar - 7]
                    reply_root = ("A1", "C2", "E2")[bar - 7]
                    add(
                        "pawl",
                        reply_step,
                        reply_root,
                        0.47,
                        0.92,
                        "^crush=.92>.03>-.18",
                    )
                    if bar != 8:
                        add(
                            "throat",
                            reply_step,
                            reply_root,
                            0.49,
                            0.81,
                            "^crush=.72>0>-.31^openjaw=.40>.25>.09",
                        )
                    if bar == 8:
                        add(
                            "throat",
                            15,
                            "B1",
                            0.5,
                            0.74,
                            "^crush=.34>0>-.14^openjaw=.61>.32>.12",
                        )
                    for j, (step, low, gate) in enumerate(chain):
                        stretch = gate > 1.67
                        tilt = "^crush=" + (
                            ".15>-.17>-.1>.27>0>-.38" if stretch else ".89>.04>-.22"
                        )
                        tail_pick = bar == 9 and step >= 11
                        for lag, side in enumerate(("bootL", "bootR")):
                            if lag and tail_pick:
                                continue
                            add(
                                side,
                                step,
                                low + "," + FIFTH[low]
                                if lag and stretch
                                else up(low)
                                if lag and bar == 9 and step >= 9
                                else low,
                                gate,
                                0.96,
                                tilt + f"^up={(j + lag) % 2}",
                                lag,
                            )
                        if tail_pick and step == 12:
                            continue
                        add(
                            "pawl",
                            step,
                            low,
                            gate,
                            0.87 if bar == 9 and step == 10 else 0.99,
                            tilt,
                        )
                        if low != "B2" and not tail_pick:
                            add(
                                "throat",
                                step,
                                low,
                                gate,
                                0.92,
                                tilt
                                + "^openjaw="
                                + (
                                    ".09>.17>.31>.12>.63>.07"
                                    if stretch
                                    else ".54>.18>.07"
                                ),
                            )
                # A ten-sixteenth tread crosses the stationary backbeat.
                # Leave the last three slots empty every fifth bar.
                for s in range(16):
                    if bar % 5 == 4 and s >= 13:
                        break
                    cycle, phase = divmod(bar * 16 + s, 10)
                    if phase == 0:
                        # The stroke on 14 rings across the next bar, up to slot 1.
                        n = ("B1", "B1", "D2", "C#2")[cycle % 4]
                        # Choke on six before the stationary snare. In
                        # the run down, leave a slot for the next hand.
                        width = 3
                        if part == "solo":
                            if (
                                s == 6
                                or (bar >= 5 and s in (2, 4, 12))
                                or (bar < 3 and s in (8, 10))
                            ):
                                width = 1
                            elif s in (0, 8, 10, 14):
                                width = 2
                        if part == "trip" and bar >= 5:
                            width = 1 if s == 6 else 1.75
                        hit(s, n, width, "open" if cycle % 2 else "tight", 1)
                        feet.add(s)
                        if part == "trip":
                            spring(s, n, width, 0.92)
                    elif phase == 3 and part == "trip" and bar >= 5:
                        # Leave half the slot for the second kick.
                        # The saw gives A to the other hand at the centre.
                        # The notes come back in the other order.
                        if cycle < 12:
                            add(
                                "shunt",
                                s,
                                ("E4", "B3", "C4", "A3")[cycle - 8],
                                0.58,
                                0.96,
                            )
                        else:
                            add(
                                "heel",
                                s,
                                ("A4", "C5", "B4", "E5")[cycle - 12],
                                (0.86, 1.37, 0.98, 0.76)[cycle - 12],
                                0.99,
                                (
                                    "^curl=-1.8>-.05>0",
                                    "^curl=.31>0>-.04>-1.86>-3.05",
                                    "^curl=-2>-.25>.11>0",
                                    "^curl=.25>0>-1>-3.9",
                                )[cycle - 12],
                            )
                    elif phase == 4:
                        hit(s, "B1", 1, "tight", 0.91)
                        feet.add(s)
                    elif phase == 7 and part == "trip":
                        length = (
                            0.5
                            if bar == 1 and s == 11
                            else 0.42
                            if s == 7 and bar >= 5
                            else 1
                        )
                        hit(s, "B2", length, "snap", 0.9)
                        spring(s, "B2", length, 0.84)
                    elif phase == 8 and 5 <= bar and part == "trip":
                        hit(s, "B1", 1, "tight", 0.75)
                if part == "solo":
                    # Three on the pedal. Lift the foot before the
                    # snare and let the bent pitch ring on the keys.
                    if bar < 3:
                        n = ("F#4", "A4", "B4")[bar]
                        add("lead", 0, n, 7, 0.99, "^curl=0>.1>1.9>2>2>1.95>2")
                        answer = (("G#4", "F#4"), ("B4", "A4"), ("C#5", "B4"))[bar]
                        for j, s in enumerate((10, 13)):
                            # The other foot catches the top of the bend
                            # then hands each note down an octave to the keys.
                            add(
                                "toe",
                                s - 1,
                                up(answer[j]),
                                0.58,
                                0.96,
                                "^curl=.12>0>0",
                            )
                            add(
                                "beam",
                                s,
                                answer[j],
                                2 if j else 1,
                                0.94 - 0.06 * j,
                                "^pull=.17>0>0",
                            )
                    elif bar < 5:
                        # The stack moves in thirds. C# rises into D;
                        # D rises into E. Leave four free for the wah.
                        n = ("A4,C#5", "B4,D5")[bar - 3]
                        add(
                            "beam",
                            0,
                            n,
                            7,
                            0.97,
                            "^pull=0>.16>1>1>1" if bar == 3 else "^pull=0>.16>1.97>2>2",
                        )
                        add("lead", 10, "C#5" if bar == 3 else "D5", 2, 0.93)
                        add("lead", 13, "A4" if bar == 3 else "B4", 2, 0.91)
                    elif not last:
                        # Descend in three, three, two. The saw starts
                        # the next lap where the wah finished. One pair
                        # of notes from the jump answers on the low B.
                        notes = ("F#5", "E5", "D5", "C#5", "B4", "A4", "F#4", "D4")
                        for j, s in enumerate((0, 3, 6, 8, 11, 14)):
                            n = notes[(j + bar - 5) % 8]
                            if (j < 3) == (bar % 2 == 1):
                                add(
                                    "lead",
                                    s,
                                    n,
                                    1 if s == 6 else 2,
                                    0.96 if j % 3 == 0 else 0.84,
                                )
                            else:
                                add(
                                    "beam",
                                    s,
                                    n,
                                    1 if s == 6 else 2,
                                    0.94 if j % 3 == 0 else 0.86,
                                    "^pull=-.65>0>0" if not j % 3 else "",
                                )
                        thumb(10, "B1", 1, 0.91)
                        thumb(13, "B2", 1, 0.95, True)
                    else:
                        # Don't play through the fill. Four notes from
                        # the crawl and a falling fifth into the snare.
                        drop(0, "beam")
                        add("lead", 0, "F#5", 2, 0.96)
                        add("lead", 5, "B4", 2, 0.92)
            else:
                # The thumb takes the foundry bells. Answer the key
                # a half beat later, popping the octave on the AND.
                # Each guitar comes back for two of the four notes.
                bells = ("A1", "C2", "B1", "E2")
                if not last:
                    for j, n in enumerate(bells):
                        s = 4 * j
                        if not bar:
                            stab(s, up(n, 2), 1, 0.86)
                            thumb(s + 2, up(n), 1, 0.99, True)
                        elif (j + bar) % 2:
                            hit(s + 2, n, 1, "snap", 0.99)
                            stab(s, up(n, 2), 1, 0.85)
                        else:
                            thumb(s, n, 1, 0.83)
                            thumb(s + 2, up(n), 1, 0.99, True)
                    # Raise the four notes into a second register
                    # as the strings take the lower pair.
                    if bar == 2:
                        for j, n in enumerate(bells):
                            add("beam", 4 * j + 2, up(n, 3), 1, 0.85)
                else:
                    # Let the low B steal the last two beats.
                    # Snare alone on four. The band gets the next one.
                    for j, n in enumerate(bells[:2]):
                        hit(4 * j + 2, n, 1, "snap", 0.98)
                        stab(4 * j, up(n, 2), 1, 0.84)
                    thumb(8, "B1", 1, 0.99)
                    thumb(10, "B2", 1, 1, True)
            # Two ways across the octave. Open palm, clipped upstroke;
            # next time choke the low string and let the high one sag.
            # On the last pass the bass drum gets the open space.
            swap = (part == "bounce" and bar >= 1) or (
                part in ("bounce2", "bounce3") and bar >= 4
            )
            if swap:
                slide = (bar % 2 == 0) if part != "bounce3" else (bar % 2 == 1)
                for j, (s, key) in enumerate(
                    ((0, "B1"), (2, "B2"), (6, "D2"), (9, "C#2"))
                ):
                    if brass_jump and s == 2:
                        # The double saw takes the jump above the spring.
                        # Snap shut before the chord on the snare.
                        add(
                            "clank",
                            s,
                            "B3",
                            1.25,
                            0.98,
                            "^glidepick=-1.2>0>.12>0>-.31^wind=.32>.98>.77>.29>.09",
                        )
                        continue
                    broad = (
                        slide if j == 1 else not slide if j == 0 else (j == 2) == slide
                    )
                    span = (
                        (2.85, 2.47, 1.6, 1.45)[j]
                        if broad
                        else (0.69, 0.65, 0.89, 0.69)[j]
                    )
                    bend = (
                        ".61>0>-.05>-.13"
                        if not broad
                        else (
                            "-.42>.07>0>0>.08>-.09",
                            ".43>0>0>-1>-5>-10",
                            "-.63>.04>.08>0>-.22",
                            ".4>0>-.7>-2",
                        )[j]
                    )
                    # The open B continues underneath the short high one.
                    # Don't choke a held string to play the other pitch.
                    for side in (0, 1):
                        name = (("wipeL", "wipeR") if broad else ("studL", "studR"))[
                            side
                        ]
                        lag = side * (2 if broad else 1)
                        pitch = key if not side or not broad else key + "," + up(key)
                        add(
                            name,
                            s,
                            pitch,
                            span,
                            0.98 - 0.05 * side,
                            "^pm="
                            + (".05" if broad else ".93" if j != 1 else ".58")
                            + f"^up={j % 2}^glidepick={bend}",
                            lag,
                        )
                    if broad:
                        add(
                            "clank",
                            s,
                            key,
                            span,
                            0.87,
                            "^glidepick="
                            + bend
                            + "^wind="
                            + (
                                ".16>.36>.94>.73>.18"
                                if j != 1
                                else ".88>.29>.11>.62>.94"
                            ),
                        )
                    else:
                        add(
                            "flick",
                            s,
                            up(key),
                            span,
                            0.91,
                            "^sting=1>.37>.04^glidepick=" + bend,
                        )
                # The answer is D C#, never let the machine obscure it.
                # Two short pickups steer the last C# back to the heel.
                if part == "bounce" and not last and f in (1, 2):
                    for j, s in enumerate((11, 14)):
                        add(
                            "swerve",
                            s,
                            ("F#3", "A3")[j] if f == 1 else ("D3", "C#3")[j],
                            0.93,
                            0.92,
                            "^spinpick=.72>.93>.13^glidepick=.8>0>-.12",
                        )
                for j in range(4):
                    add(
                        "soleplate",
                        4 * j,
                        "k",
                        0.97,
                        0.98 if not j % 2 else 0.91,
                        lag=j % 2,
                    )
                    add(
                        "tread",
                        4 * j,
                        ("B1", "F#1", "D2", "C#2")[j],
                        1.13 if not j % 2 else 0.81,
                        0.94 if not j % 2 else 0.81,
                        "^slope=.77>0>-.07^toothpick=.95>.35>.09",
                        lag=j % 2,
                    )
                    if j % 2:
                        add("back", 4 * j, "s", 1.72, 0.97, lag=1)
            # A second deck, running backwards. Carry the low B under
            # the octave pop. Swell into the scrape and dive off the D.
            powered = not (black or end or (intro and not bar))

            def clutch(s, n, width, edge, fall="0", v=0.93, add=add):
                add("rotor", s, n, width, v, "^cut=" + edge + "^grip=" + fall)

            if intro and bar == 0:
                # Start with one naked pick. Turn on the split octave,
                # then haul the low B up into the first full stomp.
                clutch(2, "B1", 2, ".31>.89>.17", v=0.91)
                clutch(6, "D2", 2, ".91>.15>.37", "0>0>-12")
                add("floor", 6, "D2", 2, 0.85)
                clutch(9, "C#2", 2, ".08>.87>.38")
                clutch(12, "F#1", 3, ".09>.22>.76>1", "0>2>4>5")
                add("floor", 12, "F#1", 3, 0.84)
            elif powered and (bounce or intro):
                add("floor", 0, "B1", 1.23, 0.96)
                add("floor", 2, "B1", 1.08 if bounce else 1.55, 0.94)
                clutch(0, "B1", 1.1, ".92>.24>.08")
                clutch(
                    2,
                    "B1",
                    1.24 if bounce and f in (0, 1) else 2 if f != 1 else 2.9,
                    ".1>.17>.58>1",
                    "0>0>0>5" if f % 2 else "0>0>-3>-7",
                    0.91,
                )
                add("floor", 6, "D2", 2, 0.96)
                add("floor", 9, "C#2", 2, 0.88)
                clutch(6, "D2", 2, ".68>.11>.49", "0>0>-12")
                if f != 3 or not last:
                    clutch(9, "C#2", 2, ".13>.83>.26", v=0.83)
                if f == 0:
                    add("floor", 12, "B1", 3, 0.87)
                    clutch(12, "B1", 2, ".26>.97>.32")
                elif f == 1:
                    add("floor", 12, "F#1", 2, 0.84)
                    add("floor", 14, "A1", 2, 0.94)
                    clutch(14, "A1", 2, ".31>.86>.5", "-2>0>0")
                elif f == 2:
                    add("floor", 12, "B1", 3, 0.81)
                    clutch(13, "F#1", 3, ".05>.42>.92", "0>3>5")
                elif not last:
                    add("floor", 12, "C2", 4, 0.9)
                    clutch(12, "C2", 4, ".87>.21>.07>.39", "0>0>0>-1")
            elif part == "crawl":
                if bar < 8:
                    add("floor", 0, root, 4, 0.9)
                    if bar in (2, 6):
                        # Release the second B a full clap-width early.
                        add("floor", 10, "B1", 1.42, 0.89)
                    elif bar == 1:
                        # Lock the sub to C sharp. Leave B and the kick separate.
                        add("floor", 9, "C#2", 1.14, 0.89)
                    else:
                        add("floor", 10, ("D2", "C#2", "B1", "A#1")[f], 2, 0.89)
                    clutch(0, root, 4, ".89>.24>.05>.74", v=0.85)
                    clutch(10, root, 4, ".05>.37>.83>.19", "0>0>-5>-7")
                else:
                    for j, k in enumerate((0, 2, 5, 6)):
                        n = ("B1", "B1", "D2", "C#2")[j]
                        add("floor", k, n, 2 if j != 2 else 1, 0.91)
                    clutch(0, "B1", 4, ".08>.65>.91>.09", "0>0>0>-5")
                    clutch(6, "C#2", 2, ".91>.21>.08")
                    add("floor", 8, "B1", 3, 0.95)
                    clutch(8, "B1", 3, ".81>.43>.08")
            elif part == "run2" and bar >= 6:
                # Pop above the string, catch it one octave down on
                # the next sixteenth. Stop before the bell break.
                add("floor", 0, "B1", 3, 0.98)
                clutch(0, "B1", 3, ".96>.19>.47")
                for j, n in enumerate(
                    ("D2", "C#2") if not last else ("G1", "Bb1", "A1")
                ):
                    off = 4 + 2 * j
                    thumb(off, up(n), 0.75, 0.96, True)
                    add("floor", off + 1, n, 1, 0.99)
                    clutch(off + 1, n, 1, ".92>.16>.05", "1>0>0")
                if not last:
                    add("floor", 9, "B1", 2, 0.88)
                    add("floor", 12, "G1", 3, 0.9)
                    clutch(12, "G1", 3, ".19>.82>.21", "0>0>-1")
            elif powered and part != "step":
                # Don't fill the holes the soloist is answering.
                for k, n, width, style, v in picks:
                    if style == "dead" or k % 2:
                        continue
                    base = "B1" if n == "B2" else n
                    add("floor", k, base, width, 0.89)
                    if style == "open" or (k % 4 == 0 and not half):
                        clutch(
                            k,
                            base,
                            width,
                            ".85>.16>.61" if not k else ".21>.81>.13",
                            v=0.78,
                        )
            # Cut the four notes of the mirror-ball answer in half.
            # On the first pass the low string answers twice. The
            # second pass starts with the answering voice instead.
            if chorus and not 4 <= bar < 8:
                for j, (s, key) in enumerate(
                    zip((2, 6, 10, 14), ("E2", "B1", "C2", "A1"), strict=True)
                ):
                    back = (j % 2 == f % 2) != (part == "lights2" and bar < 4)
                    if part == "lights" and not back:
                        continue
                    if (part == "lights" and bar == 3 and j == 1) or (
                        part == "lights2" and bar == 10 and j in (1, 2)
                    ):
                        # Once on each pass let the singing note carry
                        # across the very gap the low string was filling.
                        continue
                    if back:
                        # Lean into the pitch, then pull it down to the
                        # string below. Keep the last A short for one.
                        bend = (
                            "1.7>.38>0>0>-1",
                            "-.37>.58>0>-.12",
                            "1>.31>0>-1",
                            "1.2>0>-.12",
                        )[j]
                        span = 1.77 if j != 3 else 1.21
                        roll = ".24>.88>1>.37>.08" if j % 2 == 0 else ".91>.55>.08"
                        add("bark", s, key, span, 1, f"^bend={bend}^pm=.16^up={j % 2}")
                        add(
                            "gear",
                            s,
                            key,
                            span,
                            0.91,
                            f"^bend={bend}^teeth={roll}",
                            lag=1,
                        )
                        if j != 3:
                            add("fret", s, key, 0.67, 0.88, "^bite=.96>.34>.13")
                    else:
                        # Return the other two answers to the upper
                        # pickup. A short harmonic instead of a held wah.
                        bend = "-.81>0>.17>0" if j != 3 else "0>0>-1>-3"
                        add(
                            "chink",
                            s,
                            up(key, 2),
                            1.13,
                            0.93,
                            f"^bend={bend}^pm=.32^up=1",
                        )
                for s in (0, 8):
                    for side, name in enumerate(("castL", "castR")):
                        claw = (0.32, 0.14, 0.63, 0.07)[(f + side + int(s == 8)) % 4]
                        shape = ".83>0>-.11" if not side else ".41>0>0"
                        add(
                            name,
                            s,
                            root + "," + FIFTH[root],
                            1.8 if s == 0 else 1.41,
                            0.97 - 0.04 * side,
                            f"^pm={claw}^bend={shape}",
                            lag=side * 2,
                        )
            if part == "run" and bar in (5, 6):
                # C on the second kick, snapped shut. The high G
                # gets the motor's next offbeat; the foot never leaves.
                for j, s in enumerate((6, 7)):
                    twist = ".19>0>-.22" if j == 0 else "-.92>0>.17"
                    for side, amp in enumerate(("clampL", "clampR")):
                        add(
                            amp,
                            s,
                            "C2" if j == 0 else "C2,G2",
                            0.92 if j else 0.82,
                            1,
                            f"^pm={0.83 if not j else 0.13}^up={j}^rack={twist}",
                            lag=side,
                        )
                    add(
                        "ram",
                        s,
                        "C2",
                        0.89,
                        0.98,
                        "^rack=" + twist,
                        lag=2 if not j else 0,
                    )
                    add(
                        "scissor",
                        s,
                        "C3",
                        0.74,
                        0.93,
                        "^rack=" + twist + "^teeth=.99>.66>.08",
                    )
                # Only answer up high once. The second C turns back into
                # the falling brass and the scratch on the low string.
                for j, s in enumerate((10, 11) if bar == 5 else ()):
                    key = "G4" if not j else "G3"
                    tilt = "-1.48>.21>0>-.08" if not j else ".08>0>-.39"
                    add(
                        "flash",
                        s,
                        key,
                        0.6 if j else 0.92,
                        0.85 if j else 0.99,
                        "^pm=.12^up=1^rack=" + tilt,
                    )
                    add(
                        "topgear",
                        s,
                        key if not j else up(key),
                        0.54 if j else 0.79,
                        0.78 if j else 0.99,
                        "^rack=" + tilt + "^teeth=.96>.66>.1",
                        lag=1,
                    )
                for s in (0, 4, 6, 8, 12, 14):
                    add(
                        "crusher",
                        s,
                        "k",
                        1,
                        1 if s == 6 else 0.81,
                        lag=3 * int(s in (4, 12)),
                    )
                for s in (4, 12):
                    add("smack", s, "s", 1.25, 0.98, lag=3)
            if part == "run" and bar >= 4:
                # Keep the bass on the other side of the kick. Stretch
                # the falling four over the bright, square disco beat.
                chain = (
                    (
                        (0, "B1", 1.9),
                        (2, "B1", 0.71),
                        (4, "C#2", 1.07),
                        (6, "B1", 1.46),
                        (8, "D2", 1.54),
                        (10, "B1", 0.76),
                        (12, "F2", 1.29),
                        (14, "B1", 1.32),
                    ),
                    (
                        (0, "D2", 1.49),
                        (2, "B1", 0.86),
                        (4, "C#2", 1.34),
                        (6, "C2", 0.92),
                        (8, "B1", 1.57),
                        (10, "A1", 0.82),
                        (12, "F#1", 1.22),
                        (14, "E2", 1.04),
                    ),
                    (
                        (0, "F#1", 1.16),
                        (4, "B1", 0.95),
                        (8, "C#2", 0.91),
                        (12, "D2", 0.81),
                    ),
                    (
                        (0, "F2", 1.73),
                        (2, "B1", 0.8),
                        (4, "B1", 1.04),
                        (6, "B1", 0.76),
                        (8, "C#2", 3.1),
                        (12, "D2", 2.26),
                    ),
                )[bar - 4]
                for j, (s, key, w) in enumerate(chain):
                    deep = bar == 7 and s >= 8
                    broad = deep or (s % 4 == 0 and not s % 8 and w > 1.2)
                    motion = (
                        (
                            ".81>.14>0>-.18>-.68>-1>-2>-4"
                            if s == 12
                            else ".91>0>-.13>-.42>-.7"
                        )
                        if deep
                        else ".11>0>-.47"
                        if j % 2
                        else ".74>.08>0>-.14"
                    )
                    for side, name in enumerate(("turnL", "turnR")):
                        pitch = (
                            key + "," + (up(key) if side else FIFTH[key])
                            if broad
                            else key
                        )
                        gap = side * (2 if w > 1.2 else 1)
                        add(
                            name,
                            s,
                            pitch,
                            w,
                            0.98 - 0.03 * side
                            if broad or not j % 2
                            else 0.86 - 0.05 * side,
                            f"^up={(side + j) % 2}^pm={0.08 if deep else 0.21 if broad else 0.93 if j % 2 else 0.56}^diveback={motion}",
                            lag=gap,
                        )
                    add(
                        "shaft",
                        s,
                        key,
                        w,
                        0.94,
                        f"^diveback={motion}^openup="
                        + (".12>.31>.7>1>.76>.42" if deep else ".86>.53>.12"),
                    )
                    if deep or not s % 4:
                        add(
                            "octaver",
                            s,
                            up(key, -1) if key in ("D2", "F2", "C#2") else key,
                            w,
                            0.97,
                            f"^diveback={motion}",
                        )
                if bar == 4:
                    # High muted chord, thin string, then the wide bend.
                    for j, (s, k) in enumerate(zip((3, 7, 11, 15), HOOK, strict=True)):
                        add(
                            "flare",
                            s,
                            up(k, 2),
                            0.86,
                            0.96,
                            "^pm=.18^up=1^diveback=-.81>0>.11",
                        )
                        add(
                            "sparkler",
                            s,
                            up(k, 3),
                            0.85,
                            0.85,
                            "^openup=.94>.41>.1^diveback=.27>0>-.07",
                        )
                if bar in (5, 6):
                    for j, k in enumerate(HOOK if bar == 5 else HOOK[::-1]):
                        add(
                            "sparkler",
                            4 * j + 1,
                            up(k, 2),
                            0.91,
                            0.98,
                            "^openup=.11>.75>.92>.37^diveback=.4>0>-.15",
                        )
                        if bar == 5:
                            add(
                                "flare",
                                4 * j + 1,
                                up(k, 2),
                                0.93,
                                0.94,
                                "^pm=.22^up=1^diveback=.18>0>-.14",
                                lag=1,
                            )
                        else:
                            add(
                                "flare",
                                4 * j + 2,
                                up(("A1", "C2", "B1", "E2")[j], 2),
                                1.24,
                                0.97,
                                "^pm=.09^up=1^diveback=-1.17>0>.12>-.28",
                                lag=2,
                            )
                for s in (0, 4, 6, 8, 12, 14):
                    if bar == 7 and s > 8:
                        break
                    add("heelkick", s, "k", 0.96, 0.98)
                for s in (4, 12):
                    # Put the shell under the late hand, not the beater.
                    add("clutchback", s, "s", 1.5, 0.94, lag=3)
            if part == "solo" and 4 <= bar <= 8:
                # Drop the opening octave into the solo. On one pass
                # let B grind, then split it into two short pickups.
                # The right hand takes the repeat, the saw the octave.
                clutch_hits = (
                    ((10, "D2", 2.2), (13, "C#2", 1.34)),
                    (
                        (0, "B1", 3.48),
                        (4, "B1", 0.53),
                        (5, "B1", 0.78),
                        (6, "D2", 1.45),
                    ),
                    (
                        (0, "C#2", 1.15),
                        (3, "B1", 0.84),
                        (4, "B1", 2.74),
                        (8, "B1", 1.14),
                    ),
                    (
                        (0, "B1", 0.91),
                        (2, "B1", 0.91),
                        (4, "D2", 1.7),
                        (6, "C#2", 1.17),
                    ),
                    (
                        (0, "F#1", 1.54),
                        (2, "F#1", 1.28),
                        (4, "F#1", 0.85),
                        (6, "D2", 1.12),
                        (8, "C#2", 0.83),
                        (12, "B1", 1.25),
                        (14, "F#1", 1.17),
                    ),
                )[bar - 4]
                for index, (pull_at, nut, grip) in enumerate(clutch_hits):
                    open_chord = grip > 2
                    rake = (
                        ".49>.03>0>.06>-.11>-.17>-.39"
                        if open_chord
                        else "2.6>.12>0>-.27"
                        if nut == "C#2"
                        else ".54>.04>-.13"
                    )
                    if bar == 8 and pull_at == 14:
                        rake = "12>10.31>6.92>2.41>0>-.16"
                    if bar == 8 and pull_at == 2:
                        rake = "-.17>.01>.32>4.63>6.98"
                    for offset, hand in enumerate(("clutchL", "clutchR")):
                        if (bar, pull_at, offset) in (
                            (5, 5, 0),
                            (6, 3, 1),
                            (7, 2, 0),
                            (8, 12, 1),
                        ):
                            continue
                        voice = nut + (
                            "," + FIFTH[nut] if open_chord and offset else ""
                        )
                        add(
                            hand,
                            pull_at,
                            voice,
                            grip,
                            0.99,
                            f"^pm={0.08 if open_chord else 0.57}^up={(index + offset) % 2}^rampage={rake}",
                            lag=offset,
                        )
                    if index == 0:
                        add("burr", pull_at, nut, 0.75, 0.91, "^scuff=.14>.96>.44>.1")
                    if bar == 5 and pull_at == 5:
                        add(
                            "crank",
                            5,
                            "B2",
                            0.71,
                            0.98,
                            "^rampage=2.1>.12>0^brush=.98>.33>.08",
                        )
                    if bar == 8 and pull_at == 0:
                        add(
                            "crank",
                            0,
                            "F#1",
                            1.63,
                            0.97,
                            "^rampage=.12>0>0>.17>-.18^brush=.73>.18>.07>.11",
                        )
                    elif bar == 8 and pull_at == 12:
                        add(
                            "crank",
                            12,
                            "B1",
                            1.38,
                            0.99,
                            "^rampage=0>.12>2.36>6.8>7^brush=.18>.7>.98>.58",
                        )
                    elif bar == 8 and pull_at == 2:
                        add(
                            "crank",
                            2,
                            "F#1",
                            1.61,
                            0.99,
                            "^rampage=.27>.77>2.6>5.96>7^brush=.17>.39>.92>.75>.19",
                        )
                    elif grip >= 1.1:
                        add(
                            "crank",
                            pull_at,
                            nut,
                            grip,
                            0.94,
                            "^rampage="
                            + rake
                            + "^brush="
                            + (
                                ".11>.23>.83>.41>.14>.87>.96"
                                if open_chord
                                else ".85>.48>.17"
                            ),
                        )
                # Catch the thumb just once between its two notes,
                # first on B, then a step darker. Last time, meet the
                # rising motor on F# and rip the octave back down.
                if bar in (5, 6, 7):
                    dart = ("B2", "A2", "F#2")[bar - 5]
                    add(
                        "crank",
                        12,
                        dart,
                        0.89,
                        0.91,
                        "^rampage=12>6.07>1.11>0^brush=.21>.73>.17"
                        if bar != 6
                        else "^rampage=0>1.07>9.31>12^brush=.17>.36>.96",
                    )
                    add("elbow", 14, dart, 1.49, 0.99, "^rampage=1.98>.2>0>-.12^pm=.4")
                if bar == 8:
                    add(
                        "elbow",
                        14,
                        "F#3",
                        0.87,
                        0.95,
                        "^rampage=.13>0>-.44>-2.37^pm=.09",
                    )
                # No pedal on the empty half of the last held bend.
                for s in (0, 4, 8, 12):
                    if bar == 4 and s < 8:
                        continue
                    add(
                        "jack",
                        s,
                        "k",
                        0.69 if s == 12 else 1.05,
                        0.94 if s % 8 == 0 else 0.82,
                        lag=int(s == 8),
                    )
                    if s % 8 == 0:
                        add(
                            "rod",
                            s,
                            "B1" if s == 0 else "F#1",
                            1.54,
                            0.91,
                            "^dropfoot=.58>0>-.09",
                            lag=1,
                        )
                add("block", 8, "s", 1.92, 0.96, lag=1)
            if part == "lights2" and bar == 3:
                # The pick climbs in pairs. The rubber bass slips down
                # between them, then gets out of the drummer's way.
                for toe, root, width in [
                    (0, "F#1", 1.85),
                    (2, "F#2", 0.86),
                    (5, "A1", 0.56),
                    (8, "B1", 0.84),
                    (9, "C#2", 1.02),
                ]:
                    first = toe in (0, 5, 8)
                    colour = root + ("," + FIFTH[root] if toe in (0, 9) else "")
                    hook = ".73>.12>0>-.1" if first else "-.84>.26>0>-.13"
                    for side, neck in enumerate(("jackL", "jackR")):
                        add(
                            neck,
                            toe,
                            colour,
                            width,
                            0.99 - 0.032 * side,
                            f"^pm={0.17 if toe in (0, 9) else 0.85}^up={int(not first)}^clutch="
                            + hook,
                            lag=side,
                        )
                    add("brace", toe, root, width, 0.96, "^clutch=" + hook)
                    add(
                        "mortar",
                        toe,
                        "k",
                        0.62 if toe == 5 else 0.9,
                        0.56 if toe == 5 else 0.98 if first else 0.83,
                    )
                for toe, root, width, hook in [
                    (3, "B1", 0.92, "-.7>2.5>1.8>0"),
                    (7, "C#2", 0.88, "2.7>.3>0>-.77"),
                    (10, "B1", 1.68, "2.4>1>0>-2>-5>-8"),
                ]:
                    add("quarry", toe, root, width, 0.97, "^clutch=" + hook)
                    add(
                        "recoil",
                        toe,
                        root,
                        width,
                        0.94,
                        "^clutch=" + hook + "^sproing=.19>1>.46>.06",
                    )
            if part == "lights2" and bar == 2:
                # The opening string skips. Answer it off the beat with
                # the same bend twice, then pull the rug out for the B.
                lock_notes = ("A1", "A2", "A1", "D2", "C#2", "B1")
                for lock_i, (lock_s, lock_n) in enumerate(
                    zip((0, 2, 5, 6, 9, 13), lock_notes, strict=True)
                ):
                    lock_len = (1.87, 0.86, 0.84, 1.01, 0.95, 1.03)[lock_i]
                    lock_palm = 0.15 if lock_i in (0, 3) else 0.83
                    lock_tone = (
                        lock_n + "," + FIFTH[lock_n] if lock_i in (0, 3) else lock_n
                    )
                    for lock_j, lock_tr in enumerate(("jackL", "jackR")):
                        add(
                            lock_tr,
                            lock_s,
                            lock_tone,
                            lock_len,
                            0.97 - 0.055 * lock_j,
                            f"^pm={lock_palm}^up={int(lock_i in (1, 4))}^clutch=.57>0>-.14",
                            lag=lock_j,
                        )
                    add(
                        "brace",
                        lock_s,
                        lock_notes[0] if lock_i == 1 else lock_n,
                        lock_len,
                        0.96,
                        "^clutch=1>.12>0>-.08",
                    )
                    add("mortar", lock_s, "k", 0.9, 0.88 if lock_i in (1, 2) else 0.98)
                lock_answer = ("B1", "E2", "B1", "G1")
                for lock_i, (lock_s, lock_n) in enumerate(
                    zip((3, 7, 10, 14), lock_answer, strict=True)
                ):
                    lock_ramp = (
                        "-.7>2.5>1.8>0",
                        "2.7>.3>0>-.77",
                        "-1>3.9>2>.36>0",
                        "2>.07>0>-2",
                    )[lock_i]
                    lock_len = (0.92, 0.88, 1.68, 1.55)[lock_i]
                    add(
                        "recoil",
                        lock_s,
                        lock_n,
                        lock_len,
                        0.98,
                        "^clutch=" + lock_ramp + "^sproing=.12>1>.68>.21>.03",
                    )
                    add(
                        "quarry", lock_s, lock_n, lock_len, 0.96, "^clutch=" + lock_ramp
                    )
            if part == "solo" and bar < 4:
                # A high string climbing out and a sync motor diving under it.
                # Clamp the motor just before the wrists hit. On the third call
                # the pulse jumps an octave before the wrists answer. Then three stops.
                if bar == 0:
                    add(
                        "skate",
                        0,
                        "F#4",
                        3.77,
                        0.98,
                        "^skyhook=0>.13>1.87>2.31>2.03>1.95>2.05>1.96>2.02>2^pm=.02",
                        lag=2,
                    )
                elif bar in (1, 2):
                    # One fret below the motor, pull up against it then lock.
                    add(
                        "skate",
                        0,
                        "G#2" if bar == 1 else "A#2",
                        3.33 if bar == 1 else 3.07,
                        0.97,
                        "^pm=.23^skyhook=.44>1.08>.96>-.08>-2.46>-5.95"
                        if bar == 1
                        else "^pm=.17^skyhook=.4>1.03>.92>0>-2.11>-4.08",
                        lag=3,
                    )
                draw_pitch, draw_gate, draw_curve = (
                    ("B2", 3.75, ".07>0>-.74>-2.85>-4.97>-5.07"),
                    ("A2", 3.61, ".25>0>-.16>-3.3>-6.82>-7"),
                    ("B2", 3.32, "0>.19>0>-1.02>-3>-4.97"),
                    ("F#2", 1.41, ".52>0>-3.95>-6.94"),
                )[bar]
                add(
                    "plume",
                    0,
                    draw_pitch,
                    draw_gate,
                    0.99,
                    f"^skyhook={draw_curve}^throat=.12>.36>.96>.85>.56>.13",
                    lag=0 if bar == 0 else 1,
                )
                if bar == 2:
                    add(
                        "plume",
                        4,
                        "B3",
                        1.56,
                        0.93,
                        "^skyhook=.11>-3.1>-9.87>-10^throat=.98>.83>.23>.07",
                    )
                add(
                    "span",
                    0,
                    "B1",
                    1.24 if bar >= 2 else 1.72,
                    0.95,
                    "^skyhook=2.1>.26>0>-.08",
                )
                add("cap", 0, "k", 1.1, 0.95)
                if bar == 2:
                    add("cap", 2, "k", 0.92, 0.99)
                    add("span", 2, "B1", 0.94, 0.99, "^skyhook=1.5>.12>0>-.08")
                for skip, root, pair in (
                    ((4, "D2", "D2,A2"), (6, "C#2", "C#2,G#2")),
                    ((4, "D2", "D2,A2"), (6, "B1", "B1,F#2")),
                    ((6, "C#2", "C#2,G#2"),),
                    ((2, "B1", "B1,F#2"), (4, "C2", "C2,G2"), (6, "B1", "B1,F#2")),
                )[bar]:
                    gate = 1.14 if skip != 6 else 1.49
                    for scrap, slack in (("dentL", 0), ("dentR", 1)):
                        add(
                            scrap,
                            skip,
                            pair,
                            gate,
                            0.99,
                            f"^pm={0.78 if skip != 6 else 0.08}^up={int(skip == 6)}^skyhook=.83>.07>-.19",
                            lag=slack,
                        )
                    add(
                        "chunk",
                        skip,
                        root,
                        gate,
                        0.95,
                        "^skyhook=.6>0>-.26^grate=.94>.43>.12",
                    )
                    add("span", skip, root, gate, 0.97, "^skyhook=.72>0>-.14")
                    add("cap", skip, "k", 0.92, 0.94)

            if part == "solo" and bar < 5:
                # The disco feet keep walking underneath the held bends.
                # Approach beat three from a semitone above, then stop.
                for j, s in enumerate((0, 3, 4, 6)):
                    if bar == 2 and s in (3, 4):
                        continue
                    base = ("B1", "B1", "D2", "C#2")[j]
                    if bar in (1, 3) and j > 1:
                        base = ("C2", "B1")[j - 2]
                    add(
                        "bark",
                        s,
                        base,
                        1.27 if j == 0 else 0.82,
                        0.97 if not j % 2 else 0.78,
                        "^pm=.79^bend=.36>0>-.14",
                    )
                    add(
                        "gear",
                        s,
                        base,
                        1.56 if j == 0 else 0.98,
                        0.83,
                        "^bend=.74>0>-.16^teeth=.97>.21>.07",
                    )
                    add("sole", s, base, 1.51 if not j % 2 else 0.88, 0.76)
            if (chorus and not 4 <= bar < 8) or (part == "solo" and bar < 5):
                for s in (8,) if half else (4, 12):
                    add("snap", s, "s", 1.74, 0.97, lag=1)
                for s in (0, 4) if half else (0, 4, 8, 12):
                    if part == "lights2" and f == 3 and s == 12:
                        s = 14
                    add("boot", s, "k", 1, 0.92)
            for s, n, d, style, v in picks:
                # Scrape on the low downstrokes only. Each next B2
                # loses the extra amps so the octave can answer alone.
                if (
                    (powered or intro)
                    and not swap
                    and not (
                        part == "lights2"
                        and (bar < 4 or bar >= 8)
                        and (s != 0 or f % 2)
                    )
                    and style != "dead"
                    and (s == 0 or (s in (6, 12) and not half and f % 2 == 0))
                ):
                    add("rail", s, n, 0.92 if s else 1, 0.94 if not s else 0.68)
                dead = style == "dead"
                wide = style == "open"
                pm = {"dead": 1, "tight": 0.96, "snap": 0.47, "open": 0.065}[style]
                # Keep the low string and pedal, but leave both high
                # guitar attacks out of the synth's answer.
                strings = () if brass_jump and s == 2 else ("left", "right")
                for name in strings:
                    right = name == "right"
                    note = (
                        n + "," + (up(n) if right and d >= 4 else FIFTH[n])
                        if wide
                        else n
                    )
                    expr = f"^pm={pm}^up={int(s % 4 in (1, 2))}" + (
                        "^dead" if dead else ""
                    )
                    add(
                        name,
                        s,
                        note,
                        0.5 if dead else d,
                        v - (0.016 if right else 0),
                        expr,
                        lag=int(right and s % 2),
                    )
                if (
                    (powered or (intro and s in (2, 6, 9)))
                    and not (swap and s in (0, 2, 6, 9))
                    and not dead
                    and not (bounce and s == 2 and f in (0, 1, 3))
                    and (wide or (not half and s in (0, 2, 6, 9, 12)))
                ):
                    lower = "B1" if n == "B2" else n
                    edge = lower + ("," + FIFTH[lower] if wide else "")
                    held = 1.05 if (bounce or intro) and s == 0 else d
                    if (intro or bounce) and s == 2:
                        edge = "B1,F#2" if f % 2 else "B1,B2"
                    add(
                        "dragL",
                        s,
                        edge,
                        held,
                        0.92 if wide else 0.85,
                        "^pm=" + (".09" if wide else (".59", ".81", ".32", ".96")[f]),
                    )
                    add(
                        "dragR",
                        s,
                        edge,
                        max(0.5, held - 0.12),
                        0.89 if wide else 0.79,
                        "^pm=" + (".24" if wide else (".86", ".42", ".69", ".51")[f]),
                        lag=1,
                    )
                if not dead and not (intro and bar == 0 and s < 6):
                    add("bass", s, "B1" if n == "B2" else n, d, v - 0.04)
            if not (half or black or (end and last) or (intro and bar == 0)):
                feet.update(range(0, 16, 4))
                if run or (bounce and f == 2):
                    feet.update((6, 14))
                if part == "run" and bar < 4:
                    feet.difference_update((6, 14))
                if part == "run2" and bar in (2, 3):
                    feet.difference_update((6, 14))
                    feet.add(10)
                if part == "crawl" and bar < 8 and f in (1, 3):
                    feet.discard(8)
                    feet.add(9)
                if part == "lights2" and f == 3:
                    feet.remove(12)
                    feet.add(14)
                if last and (intro or part == "step" or run):
                    feet = {s for s in feet if s < 10}
            for s in sorted(feet):
                add("kick", s, "F#2", 2, 1 if not s % 4 else 0.85)
                if powered:
                    add("stomp", s, "k", 1, 0.98 if not s % 4 else 0.74)
                if half or run or (bounce and s in (0, 8)):
                    add("click", s, "k", 1, 0.9)
            if part == "run2" and bar in (0, 1):
                # The last tom falls into a single held fifth. A bent note
                # peels away from the amps. Answer it across the next one.
                hinge_line = [
                    [
                        (0, "B1", 3.54),
                        (6, "B1", 1.18),
                        (8, "D2", 2.08),
                        (11, "C#2", 0.73),
                        (14, "B1", 1.8),
                    ],
                    [
                        (0, "C#2", 1.7),
                        (2, "D2", 1.64),
                        (6, "B1", 1.1),
                        (8, "F2", 2.05),
                        (14, "B1", 1.8),
                    ],
                ][bar]
                for bolt, key, length in hinge_line:
                    bend = (
                        ".48>.13>0>-.09"
                        if bolt == 0
                        else ".05>0>-.39>-5"
                        if bolt == 8
                        else ".33>.04>-.19"
                    )
                    for offset, side in enumerate(("tuskL", "tuskR")):
                        shape = (
                            key + "," + FIFTH[key] if length > 2 or bolt == 0 else key
                        )
                        add(
                            side,
                            bolt,
                            shape,
                            length,
                            0.985 - 0.022 * offset,
                            f"^pm={0.15 if length > 1.9 else 0.84}^up={bolt % 2}^skid={bend}",
                            lag=offset,
                        )
                    add("axle", bolt, key, length, 0.96, "^skid=" + bend)
                    if bar == 0 and bolt == 0:
                        continue
                    add(
                        "pitchfork",
                        bolt,
                        up(key),
                        length,
                        0.93,
                        "^skid=" + bend + "^arcflash=.11>.95>.58>.06",
                    )
                for bolt, key, length, bend in (
                    [
                        (2, "D3", 1.43, ".17>0>-.3"),
                        (6, "B3", 1.25, "-2>0>.15"),
                        (10, "F#3", 1.52, "1>0>-1"),
                        (13, "D3", 0.91, "1>0>-.13"),
                    ]
                    if bar == 0
                    else [
                        (4, "D4", 1.85, "-4>-.6>0"),
                        (6, "C#4", 1.49, ".38>0>-.52"),
                        (10, "B3", 1.32, "0>.18>-5.1"),
                    ]
                ):
                    add(
                        "zipline",
                        bolt,
                        key,
                        length,
                        0.98,
                        "^skid=" + bend + "^pm=.09",
                        lag=1,
                    )
                for bolt in (0, 4, 6, 8, 12, 14):
                    add("hubcap", bolt, "k", 1.1, 0.98 if not bolt % 4 else 0.8)
                if bar:
                    add("axle", 13, "B1", 0.94, 0.9, "^skid=2>.33>0")
                    for offset, side in enumerate(("tuskL", "tuskR")):
                        add(
                            side,
                            13,
                            "B1",
                            0.94,
                            0.9,
                            "^pm=.95^up=1^skid=.37>0",
                            lag=offset,
                        )
                for bolt in (4, 12):
                    add("clutch", bolt, "s", 1.52, 0.98, lag=1)
            if black or (end and last) or (intro and bar == 0):
                continue
            for s in (8,) if half else (4, 12):
                add("snare", s, "s", 2, 0.98, lag=1)
                if powered:
                    add("steel", s, "s", 3, 0.81 if s == 4 else 0.95, lag=2)
                    if half or (f % 2 and s == 12):
                        add(
                            "air",
                            s,
                            "c" if not f else "x",
                            3,
                            0.67 if s == 4 else 0.85,
                            lag=1,
                        )
                if part == "solo":
                    add("clap", s, "cp", 1, 0.89, lag=3)
                elif not (run or half):
                    add("clap", s, "cp", 2, 0.86, lag=2)
                elif run and (part == "run" or bar < 4):
                    # A short late clap on the disco backbeat even at
                    # double picking speed. Cut it before the bass duet.
                    add("clap", s, "cp", 1, 0.93, lag=3)
            if bar % 4 == 0:
                add("crash", 0, "x" if half else "c", 2, 0.94)
            if last and (run or half or part == "lights2"):
                for j, s in enumerate((9, 10, 11, 13, 14, 15)):
                    # Cut the roll on four so the disco kick can return.
                    if (run and s == 11) or (part == "solo" and s > 11):
                        continue
                    add(
                        "toms",
                        s,
                        ("t1", "t2", "t2", "t3", "ft", "ft2")[j],
                        1,
                        0.76 + j * 0.04,
                    )
            for s in range(0, 16, 4):
                if last and s >= 8 and part != "lights":
                    break
                if half or run:
                    add("hat", s, "rd", 1, 0.69 if s in (0, 8) else 0.53)
                    if part == "trip" and bar >= 5 and s in (4, 12):
                        add("hat", s + 2, "oh", 1, 0.85)
                else:
                    add("hat", s, "h", 1, 0.43)
                    if part == "crawl" and s == 8:
                        for i in (1, 2, 3):
                            add("hat", s + i, "h", 1, (0.52, 0.72, 0.44)[i - 1])
                    else:
                        add(
                            "hat",
                            s + 2,
                            "oh",
                            1 if part == "lights" and s in (0, 8) else 2,
                            0.83 if s != 12 else 0.93,
                        )
            if part == "crawl" and f == 1 and bar < 8:
                add("rim", 15, "rs", 1, 0.8)
            if part == "run" and bar < 4:
                for s in (2, 6, 10, 14):
                    add(
                        "hat",
                        s,
                        "oh" if s in (2, 10) else "h",
                        1,
                        0.78 if s % 8 == 2 else 0.53,
                    )
                if bar == 3:
                    add("rim", 11, "rs", 1, 0.76)
    return tracks, start, charge, pedal


def mod(value, src, amount):
    return {"value": value, "mod": [{"src": src, "amount": amount}]}


def build():
    lanes, end, charge, wah = compose()
    # A short noise excites the gain stages just as hard as an open note.
    # Follow the palm with a fader after the cabinet. Leave room for the D
    # to land on its own, not the trailing edge of the scrape.
    hush = [["0b", 0]]
    for t, _, _, _, expr in lanes["left"]:
        if "^dead" in expr:
            for tick, depth in [
                (-1, 0),
                (1, 0.25),
                (4, 0.31),
                (7, 1),
                (10, 1),
                (12, 0),
            ]:
                hush.append([f"{(t + tick) / 48:.8f}b", depth])
    tracks = []

    def track(name, patch, gain, pan=0, fx=(), **kw):
        t = {
            "name": name,
            "patch": patch,
            "score": score(lanes.pop(name), end),
            "gain": f"{gain}dB",
            "pan": pan,
            **kw,
        }
        if fx:
            t["fx"] = list(fx)
        tracks.append(t)

    for name, side, seed, pick, gain, pan in [
        ("left", "l", 87, 0.104, 4, -0.92),
        ("right", "r", 59, 0.153, 3.35, 0.92),
    ]:
        rig = {
            "extends": f"m8-emg-{side}-2 fx.0.mix=0 fx.3.room=0.03 fx.6.mix=0 layers.0.pick={pick}"
        }
        track(
            name,
            rig,
            gain,
            pan,
            [
                "hp cutoff=93",
                "filter kind=peak cutoff=395 q=.98 gain=-8dB",
                "filter kind=highshelf cutoff=2600 gain=3.1dB",
                {"type": "gain", "gain": mod("0dB", "auto.hush", -16)},
            ],
            auto={"hush": {"points": hush}},
            seed=seed,
        )
    track("bass", "ct-bass-2", 2.3, fx=["hp cutoff=38", "lp cutoff=2600"])
    # F#2 leather beater. Start a little over two octaves high, fall to
    # the fifth (92 Hz) with a quieter 46 Hz membrane below it. Short
    # enough to clear the octave pickup and the fastest double stroke.
    boot = {
        "about": "Short dance kick. A second, quieter membrane gives the pump its edge.",
        "synth": {
            "amp": {"a": "0.1ms", "d": "165ms", "s": 0, "r": "16ms", "curve": 2.1},
            "layers": [
                "sine",
                "sine ratio=0.5 level=-2.5dB",
                {"type": "noise", "level": mod("-67dB", "env.snap", 63)},
            ],
            "env": {
                "drop": {"a": "0.1ms", "d": "24ms", "s": 0, "curve": 4},
                "snap": "0.1ms 6ms 0 1ms",
            },
            "pitch": mod(0, "env.drop", 25),
            "filters": ["hp cutoff=27", "lp cutoff=8200"],
            "drive": 0.24,
        },
    }
    for name, patch, gain, pan in [
        ("kick", boot, -6.4, 0),
        ("click", "metal-kit-dry", 3, 0),
        ("snare", "metal-kit-punch", 5, -0.05),
        ("clap", "909", 5.5, 0.12),
        ("hat", "909", 0, 0.24),
        ("rim", "909", 0, -0.31),
        ("toms", "metal-kit-punch", -4, 0.03),
        ("crash", "metal-kit-dry", 0, -0.25),
    ]:
        track(
            name,
            patch,
            gain,
            pan,
            ["hp cutoff=125"] if name == "click" else [],
            out="drums",
        )
    # The spring is both a bass and a lead. A note's pitch falls before
    # release; the kick gets first claim on the bottom of the next beat.
    spring = {
        "about": "Saw acid through a pedal, moving from dry to torn on the climb.",
        "synth": {
            "layers": [
                {
                    "type": "acid",
                    "acid": {
                        "kind": "tb303",
                        "cutoff": mod(0.26, "auto.charge", 0.38),
                        "res": 0.63,
                        "env_mod": 0.72,
                        "decay": 0.32,
                        "accent": 0.82,
                        "drive": 0.46,
                    },
                },
                {"wave": "sine", "level": "-5dB"},
            ],
            "amp": "2ms 154ms 0.68 26ms",
            "pitch": mod(0, "expr.pull", 1),
            "filters": [
                {"kind": "lp", "cutoff": mod(1100, "expr.bite", 2.1), "q": 0.81}
            ],
        },
    }
    track(
        "spring",
        spring,
        -5.5,
        fx=[
            {
                "type": "distbox",
                "kind": "shredmaster",
                "gain": 0.54,
                "tight": 0.58,
                "mid": 0.46,
                "tone": 0.69,
                "spread": 0.43,
                "mix": mod(0.18, "auto.charge", 0.55),
            },
            "hp cutoff=37",
            "filter kind=peak cutoff=288 q=1.1 gain=-2.4dB",
            {
                "type": "filter",
                "kind": "peak",
                "cutoff": 355,
                "q": 1.08,
                "gain": mod("0dB", "auto.room", -4.1),
            },
            "lp cutoff=4750",
            {
                "type": "pump",
                "on": "kick",
                "depth": "-4.8dB",
                "attack": "1ms",
                "release": "78ms",
            },
        ],
        auto={
            "charge": {"points": charge},
            "room": {
                "points": [
                    ["0b", 0],
                    ["191b", 0],
                    ["192b", 1],
                    ["223b", 1],
                    ["223.95b", 0],
                ]
            },
        },
    )
    wah_gtr = {
        "extends": "ct-lead-wah",
        "synth": {
            "pitch": {
                "value": 0,
                "mod": [
                    {"src": "expr.curl", "amount": 1},
                    {"src": "lfo.vib", "amount": 0.22},
                ],
            }
        },
    }
    track(
        "lead",
        wah_gtr,
        -2,
        -0.07,
        [
            "hp cutoff=230",
            "delay time=3/16 mix=0.12 feedback=0.13",
            "lp cutoff=5200",
            {"type": "gain", "gain": mod("0dB", "auto.throw", 4.7)},
            {"type": "gain", "gain": mod("0dB", "auto.answer", 2.6)},
        ],
        # The two high strings have to clear the key stack. Ease off
        # again on the tom roll, not at the first chord of the chorus.
        auto={
            "wah": {"points": wah},
            "answer": {
                "points": [
                    ["0b", 0],
                    ["111b", 0],
                    ["112b", 1],
                    ["127.875b", 1],
                    ["128b", 0],
                ]
            },
            "throw": {
                "points": [
                    ["0b", 0],
                    ["95b", 0],
                    ["96b", 0.64],
                    ["111b", 0.64],
                    ["112b", 0.91],
                    ["127.875b", 0.91],
                    ["128b", 0],
                    ["263b", 0],
                    ["264b", 1],
                    ["283b", 1],
                    ["284b", 0.83],
                    ["301.75b", 0.83],
                    ["303b", 0],
                ]
            },
        },
    )
    track(
        "neon",
        "house-chord",
        3.5,
        0.12,
        [
            "hp cutoff=390",
            "lp cutoff=6800",
            "flanger kind=jet rate=0.44 depth=0.72 manual=0.52 feedback=0.48 spread=0.82 warmth=0.34 mix=0.36",
        ],
    )
    track("vinyl", "scratch-siren", -5, -0.2, ["hp cutoff=430", "lp cutoff=4400"])
    track(
        "beam",
        {
            "synth": {
                "layers": [
                    "saw unison=3 detune=0.17 spread=0.76",
                    "square ratio=0.5 level=-7dB",
                ],
                "amp": "7ms 148ms 0.61 81ms",
                "pitch": mod(0, "expr.pull", 1),
            }
        },
        -12,
        0.1,
        [
            "hp cutoff=320",
            "lp cutoff=2800",
            {"type": "gain", "gain": mod("0dB", "auto.glint", 2.2)},
            {"type": "gain", "gain": mod("0dB", "auto.catch", 5.6)},
        ],
        auto={
            # Bring the octave answer over the C# and B under the hand.
            "catch": {
                "points": [
                    ["0b", 0],
                    ["271.22b", 0],
                    ["271.25b", 0.36],
                    ["271.4b", 0.36],
                    ["271.5b", 0],
                    ["275.22b", 0],
                    ["275.25b", 1],
                    ["275.4b", 1],
                    ["275.5b", 0],
                ]
            },
            "glint": {
                "points": [
                    ["0b", 0],
                    ["111b", 0],
                    ["112b", 1],
                    ["127.875b", 1],
                    ["128b", 0],
                ]
            },
        },
    )
    # The octave is a change of attack as well as register. A clipped
    # magnetic key one octave up supplies the clack of string on fret.
    thumb = {
        "about": "Bouncing thumb and popped octave. Magnet and yarn under the finger. Short octave divider in parallel.",
        "synth": {
            "amp": "1ms 116ms .57 18ms",
            "layers": [
                {
                    "type": "guitar",
                    "guitar": {
                        "kind": "bass",
                        "pick_pos": 0.36,
                        "palm": 0.24,
                        "pickup": 0.4,
                        "bend": 0.47,
                        "fret": 0.85,
                        "body": 0.84,
                        "decay": 0.92,
                    },
                },
                {
                    "type": "struck",
                    "struck": {
                        "kind": "clavinet",
                        "courses": 1,
                        "strike_pos": 0.16,
                        "hardness": 0.86,
                        "pickup": 0.63,
                        "damper": 0.88,
                        "mech": 0.44,
                        "decay": 0.6,
                    },
                    "ratio": 2,
                    "level": mod("-15dB", "expr.pop", 13),
                },
                "sine level=-6dB",
            ],
            "pitch": mod(0, "expr.pluck", 1),
            "filters": [
                {"kind": "lp", "cutoff": mod(1100, "expr.pop", 2.4), "q": 1.06}
            ],
        },
    }
    track(
        "thumb",
        thumb,
        -7,
        0,
        [
            {
                "type": "octaver",
                "kind": "mutron",
                "sub": 0.54,
                "up": 0.68,
                "tone": 0.71,
                "sub2": 0.10,
                "spread": 0.35,
                "mix": 0.39,
            },
            "hp cutoff=41",
            "filter kind=peak cutoff=284 q=1.26 gain=-3.2dB",
            "compressor threshold=-16dB ratio=2.5 attack=10ms release=65ms makeup=2.6dB",
            "lp cutoff=5700",
        ],
        seed=101,
    )
    track(
        "shunt",
        {
            "synth": {
                "layers": [
                    "saw unison=3 detune=0.13 spread=0.56",
                    "square ratio=0.5 level=-6dB",
                    "sine ratio=2 level=-8dB",
                ],
                "amp": "2ms 46ms .72 17ms",
            }
        },
        -7.8,
        0.17,
        ["hp cutoff=208", "lp cutoff=3900"],
        seed=412,
    )
    track(
        "heel",
        wah_gtr,
        3.45,
        -0.18,
        [
            "hp cutoff=205",
            "distbox kind=guvnor gain=.58 tone=.33 tight=.5 mix=.43",
            "lp cutoff=3580",
        ],
        auto={"wah": {"points": wah}},
        seed=413,
    )
    # Same oscillator stack, separate takes and registers.
    relay = {
        "synth": {
            "layers": [
                "square unison=3 detune=0.12 spread=0.64",
                "saw ratio=2 level=-6dB",
                "sine ratio=0.5 level=-4dB",
            ],
            "amp": "1ms 45ms .67 16ms",
        }
    }
    track("counter", relay, -4.2, 0.09, ["hp cutoff=135", "lp cutoff=5200"], seed=414)
    track("spark", relay, -10.2, -0.24, ["hp cutoff=290", "lp cutoff=5700"], seed=415)
    # Shut the wah tail before the keys play each note.
    choke = [["0b", 1]]
    for bar in range(66, 69):
        for slot in (9, 12):
            pos = 4 * bar + slot / 4
            back = 0 if slot == 9 and bar > 66 else 0.065
            for dt, value in ((-0.03, 1), (0, back), (0.10, back), (0.14, 1)):
                choke.append([f"{pos + dt:g}b", value])
    track(
        "toe",
        wah_gtr,
        3.9,
        -0.18,
        [
            "hp cutoff=240",
            "lp cutoff=5700",
            {"type": "gain", "gain": mod("0dB", "auto.choke", -26)},
        ],
        auto={"wah": {"points": wah}, "choke": {"points": choke}},
        seed=416,
    )
    # A detuned pair scrubs against a pitch-locked pulse.
    track(
        "rotor",
        {
            "about": "A slow pair of teeth beats against a fast pulse.",
            "synth": {
                "layers": [
                    {"name": "gear", "wave": "saw", "level": "-5dB"},
                    "saw ratio=.986 level=-6dB",
                    {
                        "wave": "pulse",
                        "sync": "gear",
                        "width": mod(0.46, "expr.cut", -0.32),
                        "semi": mod(7, "expr.cut", 27),
                        "level": "-3dB",
                    },
                    "sine ratio=2 level=-6dB",
                ],
                "amp": "2ms 140ms .72 29ms",
                "pitch": mod(0, "expr.grip", 1),
                "filters": [
                    {"kind": "lp", "cutoff": mod(410, "expr.cut", 3.9), "q": 1.68}
                ],
            },
        },
        -7,
        -0.05,
        [
            "hp cutoff=55",
            "distbox kind=shredmaster gain=.75 tight=.4 mid=.6 tone=.71 spread=.53 mix=.79",
            "filter kind=peak cutoff=424 q=1 gain=-4dB",
            "lp cutoff=5200",
            "flanger kind=jet rate=.25 depth=.6 manual=.43 feedback=.34 spread=.83 warmth=.21 mix=.22",
            {
                "type": "pump",
                "on": "kick",
                "depth": "-5dB",
                "attack": "1ms",
                "release": "94ms",
            },
        ],
        seed=618,
    )
    track(
        "floor",
        {
            "synth": {
                "layers": [
                    "sine",
                    "sine ratio=1.999 level=-7dB",
                    "saw ratio=.993 level=-16dB",
                ],
                "pitch": mod(0, "env.hit", 8),
                "env": {"hit": "1ms 35ms 0 5ms"},
                "amp": "4ms 192ms .78 39ms",
            }
        },
        -6.7,
        0,
        [
            "hp cutoff=34",
            "lp cutoff=216",
            {
                "type": "pump",
                "on": "kick",
                "depth": "-5dB",
                "attack": "2ms",
                "release": "103ms",
            },
        ],
        seed=619,
    )
    for side, pan, pick, seed in [("L", -0.95, 0.135, 620), ("R", 0.95, 0.194, 621)]:
        track(
            "drag" + side,
            {
                "extends": f"m8-gojira layers.0.pick={pick} layers.0.pickup={pick + 0.038} layers.0.scrape=.21 layers.0.click=.24 fx.0.gain=.69 fx.0.mid=.56 fx.1.blend={0.3 if side == 'L' else 0.69}"
            },
            3.4,
            pan,
            [
                "hp cutoff=104",
                "filter kind=peak cutoff=1670 q=.8 gain=-2dB",
                "lp cutoff=6100",
            ],
            seed=seed,
        )
    track(
        "stomp",
        "metal-kit-phys",
        3.8,
        0,
        [
            "hp cutoff=38",
            "filter kind=peak cutoff=78 q=1 gain=3.2dB",
            "filter kind=peak cutoff=2700 q=1.2 gain=2dB",
        ],
        seed=622,
    )
    track(
        "steel",
        "metal-kit-phys",
        2.7,
        -0.04,
        [
            "hp cutoff=125",
            "filter kind=peak cutoff=620 q=.9 gain=-5dB",
            "compressor threshold=-20dB ratio=4 attack=7ms release=105ms makeup=4dB",
            "reverb kind=room decay=.85s mix=.29 predelay=13ms",
        ],
        seed=623,
    )
    track(
        "air",
        "metal-kit-punch",
        1.9,
        -0.36,
        ["hp cutoff=830", "reverb kind=room decay=.92s mix=.29 predelay=17ms"],
        seed=624,
    )
    # Accents are short in the second hand. Let the octaves through
    # after the first step and avoid masking the low return.
    track(
        "rail",
        {
            "about": "Edge of a kick. Chain on a rail through a short cabinet.",
            "synth": {
                "layers": [
                    {
                        "type": "scrap",
                        "scrap": {
                            "kind": "rail",
                            "strike": 0.91,
                            "decay": 0.19,
                            "rattle": 0.63,
                            "size": 0.73,
                            "grit": 0.72,
                            "spread": 0.88,
                        },
                    },
                    {"type": "noise", "level": mod("-42dB", "env.fizz", 19)},
                ],
                "amp": "1ms 75ms .18 20ms",
                "env": {"fizz": "1ms 30ms 0 4ms"},
                "filters": [
                    {"kind": "lp", "cutoff": mod(830, "env.fizz", 2.45), "q": 0.89}
                ],
            },
        },
        -12.6,
        0.05,
        [
            "hp cutoff=187",
            "distbox kind=guvnor gain=.67 tight=.4 mid=.54 tone=.64 mix=.72",
            "lp cutoff=4450",
        ],
        seed=625,
    )
    # Alternate open string and dead weight; the cabinets don't
    # follow the top of the wah, only the low answering pitches.
    for name, pan, pick, mic, gain, seed in [
        ("castL", -0.98, 0.127, 0.16, 5.4, 651),
        ("castR", 0.98, 0.21, 0.79, 5.4, 652),
        ("bark", 0.13, 0.147, 0.58, 7, 653),
        ("chink", -0.2, 0.193, 0.21, 4.7, 654),
    ]:
        track(
            name,
            {
                "extends": f"m8-gojira layers.0.pick={pick} layers.0.pickup={pick + 0.042} layers.0.scrape=.32 layers.0.click=.29 fx.0.sag=.64 fx.0.presence=.68 fx.0.gain=.71 fx.1.blend={mic}",
                "synth": {"amp": "1ms 0 1 24ms", "pitch": mod(0, "expr.bend", 1)},
            },
            gain,
            pan,
            [
                "hp cutoff=87",
                "filter kind=peak cutoff=315 q=1 gain=-3.7dB",
                "lp cutoff=5300",
                "reverb kind=room decay=.49s mix=.18 predelay=13ms",
            ],
            seed=seed,
        )
    track(
        "gear",
        {
            "synth": {
                "layers": [
                    {"wave": "saw", "name": "shaft", "level": "-3dB"},
                    {
                        "wave": "saw",
                        "sync": "shaft",
                        "semi": mod(9, "expr.teeth", 31),
                        "level": "-5dB",
                    },
                    "pulse width=.37 ratio=1.009 level=-5dB",
                    "saw ratio=.498 level=-5dB",
                    {"type": "noise", "level": mod("-47dB", "expr.teeth", 24)},
                ],
                "filters": [
                    {"kind": "lp", "cutoff": mod(418, "expr.teeth", 3.45), "q": 1.27}
                ],
                "amp": "1ms 134ms .67 23ms",
                "pitch": mod(0, "expr.bend", 1),
            }
        },
        -3.7,
        -0.12,
        [
            "hp cutoff=46",
            "distbox kind=shredmaster gain=.7 tight=.49 tone=.67 mid=.48 mix=.83",
            "flanger kind=jet rate=.57 depth=.49 manual=.52 feedback=.41 spread=.94 warmth=.54 mix=.46",
            "lp cutoff=5340",
        ],
        seed=655,
    )
    track(
        "sole",
        {
            "synth": {
                "layers": [
                    "sine",
                    "sine ratio=2.003 level=-4dB",
                    "saw ratio=.503 level=-11dB",
                ],
                "env": {"foot": "1ms 22ms 0 5ms"},
                "amp": "1ms 143ms .81 26ms",
                "pitch": mod(0, "env.foot", 7),
            }
        },
        -7,
        0,
        ["hp cutoff=33", "lp cutoff=159"],
        seed=656,
    )
    track(
        "fret",
        {
            "synth": {
                "layers": [
                    {
                        "type": "scrap",
                        "scrap": {
                            "kind": "rail",
                            "strike": 0.72,
                            "size": 0.48,
                            "rattle": 0.52,
                            "grit": 0.84,
                            "spread": 0.71,
                            "decay": 0.21,
                        },
                    },
                    {"type": "noise", "level": mod("-27dB", "expr.bite", 25)},
                ],
                "amp": ".4ms 43ms .29 18ms",
                "filters": [
                    {"kind": "bp", "cutoff": mod(610, "expr.bite", 2.7), "q": 0.86}
                ],
            }
        },
        1,
        0.27,
        [
            "hp cutoff=311",
            "distbox kind=guvnor gain=.61 tight=.44 tone=.54 mid=.61 mix=.57",
            "reverb kind=room decay=.37s mix=.19 predelay=14ms",
        ],
        seed=657,
    )
    track(
        "snap",
        "metal-kit-phys",
        7,
        0.02,
        [
            "hp cutoff=119",
            "filter kind=peak cutoff=600 q=1.2 gain=-4.8dB",
            "compressor threshold=-18dB ratio=4 attack=13ms release=116ms makeup=4dB",
            "reverb kind=room decay=.56s mix=.29 predelay=12ms",
        ],
        seed=658,
    )
    track(
        "boot",
        "metal-kit-phys",
        6,
        0,
        [
            "hp cutoff=33",
            "filter kind=peak cutoff=77 q=.87 gain=3.1dB",
            "lp cutoff=4080",
        ],
        seed=659,
    )
    # Hand the sustained line down to the low guitar. Keep the
    # exposed saw/wah reply and the second bass break clear.
    drop = [["0b", 0]]
    for bar in (*range(24, 28), *range(66, 71), *range(76, 80), *range(84, 88)):
        for k, depth in (
            (0, 0),
            (0.028, 0.34),
            (0.26, 0.39),
            (0.46, 1),
            (1.83, 1),
            (1.95, 0.43),
            (2.34, 0.44),
            (2.58, 1),
            (3.78, 1),
            (3.98, 0),
        ):
            # The little keyboard answers are the release of the
            # bent note. Don't shorten them with the high string.
            if 66 <= bar < 71:
                depth = 0 if k >= 1.95 or bar == 68 else depth * 0.49
            if bar in (27, 86):
                depth = 0
            drop.append([f"{bar * 4 + k:g}b", depth])
    for tr in tracks:
        if tr["name"] in ("lead", "beam", "dragL", "dragR"):
            tr.setdefault("auto", {})["pass"] = {"points": drop}
            tr.setdefault("fx", []).append(
                {
                    "type": "gain",
                    "gain": mod("0dB", "auto.pass", -8 if tr["name"] == "lead" else -5),
                }
            )
    gate = [["0b", 0]]
    for bar in (*range(24, 28), *range(66, 71), *range(76, 80), *range(84, 88)):
        beats = (
            (0, 3, 4, 6, 8, 9, 10, 13)
            if 66 <= bar < 69
            else (0, 3, 4, 6, 8)
            if 69 <= bar < 71
            else range(0, 16, 2)
        )
        for k in beats:
            if bar == 68 and k in (3, 4):
                continue
            depth = 0.73 if k % 4 else 0.98
            if k == 9:
                depth = 1.41
            if bar == 25 and k in (2, 10):
                depth = 1.29
            for dt, value in ((-0.71, 0), (-0.49, depth), (-0.062, depth), (0, 0)):
                gate.append([f"{bar * 4 + (k + dt) / 4:.7f}b", value])
    step = [["0b", 0]]
    for b in (*range(1, 12), *range(32, 40), *range(100, 108)):
        for k in (0, 2, 9):
            for off, depth in ((-0.74, 0), (-0.46, 1), (-0.08, 1), (0, 0)):
                step.append([f"{b * 4 + (k + off) / 4:g}b", depth])
    # A hair of air between the plucked upper note and the weight beneath.
    cut = [["0b", 0]]
    for b, steps in ((94, (4, 6)), (95, (4, 6, 8))):
        for s in steps:
            for off, depth in ((-0.68, 0), (-0.43, 1), (-0.075, 1), (0, 0)):
                cut.append([f"{4 * b + (s + off) / 4:.6f}b", depth])
    for name, pan, pick, mic, gain, seed in [
        ("wipeL", -0.92, 0.102, 0.38, 6.8, 711),
        ("wipeR", 0.89, 0.164, 0.69, 6.4, 712),
        ("studL", -0.62, 0.193, 0.78, 7.9, 713),
        ("studR", 0.69, 0.071, 0.21, 7.6, 714),
    ]:
        broad = name.startswith("wipe")
        track(
            name,
            {
                "extends": f"m8-gojira layers.0.pick={pick} layers.0.pickup={pick + 0.037} layers.0.scrape={0.14 if broad else 0.33} layers.0.click={0.17 if broad else 0.46} fx.0.sag={0.76 if broad else 0.37} fx.0.presence={0.52 if broad else 0.76} fx.0.gain=.76 fx.1.blend={mic}",
                "synth": {
                    "amp": "1ms 0 1 27ms" if broad else ".6ms 0 1 12ms",
                    "pitch": mod(0, "expr.glidepick", 1),
                },
            },
            gain,
            pan,
            [
                "hp cutoff=91" if broad else "hp cutoff=153",
                "filter kind=peak cutoff=359 q=1 gain=-3.2dB",
                "lp cutoff=4760" if broad else "lp cutoff=6810",
                "reverb kind=room decay=.37s mix=.11 predelay=9ms",
            ],
            seed=seed,
        )
    track(
        "clank",
        {
            "synth": {
                "amp": "1ms 167ms .79 19ms",
                "pitch": mod(0, "expr.glidepick", 1),
                "layers": [
                    {"wave": "saw", "name": "chain", "level": "-6dB"},
                    {
                        "wave": "saw",
                        "sync": "chain",
                        "semi": mod(3, "expr.wind", 27),
                        "level": "-5dB",
                    },
                    "pulse ratio=1.009 width=.31 level=-8dB",
                    "saw ratio=.503 level=-4dB",
                ],
                "filters": [
                    {"kind": "lp", "cutoff": mod(329, "expr.wind", 3.37), "q": 1.46}
                ],
            }
        },
        -4.2,
        -0.15,
        [
            "hp cutoff=81",
            "distbox kind=guvnor gain=.66 tight=.45 mid=.56 tone=.54 mix=.78",
            "lp cutoff=4350",
        ],
        seed=715,
    )
    track(
        "flick",
        {
            "synth": {
                "amp": ".5ms 37ms .36 14ms",
                "pitch": mod(0, "expr.glidepick", 1),
                "layers": [
                    "pulse ratio=.997 width=.27",
                    "saw ratio=2.01 level=-7dB",
                    {"type": "noise", "level": mod("-36dB", "expr.sting", 22)},
                ],
                "filters": [
                    {"kind": "bp", "cutoff": mod(521, "expr.sting", 2.51), "q": 1.74}
                ],
            }
        },
        0.7,
        0.14,
        [
            "hp cutoff=231",
            "distbox kind=shredmaster gain=.72 tight=.61 tone=.71 mid=.47 mix=.53",
        ],
        seed=716,
    )
    track(
        "swerve",
        {
            "synth": {
                "amp": "1ms 88ms .72 17ms",
                "pitch": mod(0, "expr.glidepick", 1),
                "layers": [
                    "saw",
                    "pulse width=.21 ratio=.501",
                    "sine ratio=1.99 level=-6dB",
                ],
                "filters": [
                    {"kind": "lp", "cutoff": mod(428, "expr.spinpick", 3.42), "q": 1.74}
                ],
            }
        },
        -0.8,
        0.36,
        ["hp cutoff=141", "lp cutoff=4260"],
        seed=717,
    )
    track(
        "tread",
        {
            "synth": {
                "amp": "1ms 92ms .66 22ms",
                "pitch": mod(0, "expr.slope", 1),
                "layers": [
                    "sine",
                    "sine ratio=2.003 level=-4dB",
                    "pulse width=.36 ratio=.998 level=-8dB",
                ],
                "filters": [
                    {"kind": "lp", "cutoff": mod(213, "expr.step", 2.73), "q": 1.16}
                ],
            }
        },
        -3.2,
        0,
        ["hp cutoff=57", "lp cutoff=1240"],
        seed=718,
    )
    track(
        "back",
        "metal-kit-phys",
        6.4,
        0.05,
        [
            "hp cutoff=127",
            "filter kind=peak cutoff=627 q=1.17 gain=-4.2dB",
            "compressor threshold=-19dB ratio=3.7 attack=12ms release=91ms makeup=3dB",
            "reverb kind=room decay=.52s mix=.22 predelay=11ms",
        ],
        seed=719,
    )
    track(
        "soleplate",
        "metal-kit-phys",
        5.7,
        0,
        ["hp cutoff=45", "lp cutoff=3640"],
        seed=720,
    )
    swapbars = (*range(5, 12), *range(36, 40), *range(104, 108))
    strokes = [["0b", 0]]
    clear = [["0b", 0]]
    for b in swapbars:
        for s in (0, 2, 4, 6, 8, 9, 12):
            now = b * 4 + s / 4 + int(s in (4, 12)) / 48
            strength = 0.49 if s in (0, 2, 9) else 1
            for dt, g in ((-0.18, 0), (-0.137, strength), (-0.019, strength), (0, 0)):
                strokes.append([f"{now + dt:.7f}b", g])
        for s, g in ((-0.45, 0), (0, 1), (9.92, 1), (10.94, 0)):
            clear.append([f"{b * 4 + s / 4:.7f}b", g])
    for tr in tracks:
        if tr["name"] in ("floor", "rotor", "bass", "vinyl"):
            tr.setdefault("auto", {})["swerve"] = {"points": clear}
            tr.setdefault("fx", []).append(
                {
                    "type": "gain",
                    "gain": mod(
                        "0dB", "auto.swerve", -11 if tr["name"] == "rotor" else -4.7
                    ),
                }
            )
    for name, pan, seed, grip, mic, level in [
        ("clutchL", -0.83, 721, 0.094, 0.32, 8.1),
        ("clutchR", 0.84, 722, 0.187, 0.76, 7.6),
        ("elbow", 0.23, 723, 0.11, 0.5, 6.3),
    ]:
        track(
            name,
            {
                "extends": f"m8-gojira layers.0.pick={grip} layers.0.pickup={grip + 0.013} layers.0.scrape=.39 layers.0.click=.38 fx.0.sag=.71 fx.0.presence=.75 fx.0.gain=.71 fx.1.blend={mic}",
                "synth": {"amp": "1ms 0 1 24ms", "pitch": mod(0, "expr.rampage", 1)},
            },
            level,
            pan,
            [
                "hp cutoff=81",
                "filter kind=peak cutoff=289 q=1.09 gain=-2.6dB",
                "lp cutoff=5410",
            ],
            seed=seed,
        )
    track(
        "crank",
        {
            "synth": {
                "layers": [
                    {"wave": "saw", "name": "hand", "level": "-5dB"},
                    {
                        "wave": "saw",
                        "sync": "hand",
                        "semi": mod(5, "expr.brush", 22),
                        "level": "-6dB",
                    },
                    "sine ratio=2.003 level=-4dB",
                    "pulse ratio=.995 width=.35 level=-6dB",
                ],
                "amp": "1ms 114ms .84 18ms",
                "pitch": mod(0, "expr.rampage", 1),
                "filters": [
                    {"kind": "lp", "cutoff": mod(426, "expr.brush", 3.42), "q": 1.26}
                ],
            }
        },
        -1.7,
        -0.15,
        [
            "hp cutoff=58",
            "distbox kind=shredmaster gain=.57 tone=.62 tight=.55 mid=.65 mix=.61",
            "lp cutoff=4160",
        ],
        seed=724,
    )
    track(
        "burr",
        {
            "synth": {
                "layers": ["noise level=-4dB", "pulse width=.28 ratio=2.01 level=-5dB"],
                "amp": "1ms 51ms .17 12ms",
                "filters": [
                    {"kind": "bp", "cutoff": mod(480, "expr.scuff", 2.68), "q": 1.52}
                ],
            }
        },
        2.7,
        0.42,
        ["hp cutoff=267", "lp cutoff=4880"],
        seed=725,
    )
    track(
        "rod",
        {
            "synth": {
                "layers": [
                    "sine",
                    "sine ratio=2.01 level=-4dB",
                    "saw ratio=.997 level=-9dB",
                ],
                "amp": "1ms 98ms .61 16ms",
                "pitch": mod(0, "expr.dropfoot", 1),
            }
        },
        -2.6,
        0,
        ["hp cutoff=44", "lp cutoff=1260"],
        seed=726,
    )
    track(
        "jack", "metal-kit-phys", 6.6, 0, ["hp cutoff=37", "lp cutoff=4620"], seed=727
    )
    track(
        "block",
        "metal-kit-phys",
        7.1,
        0.03,
        [
            "hp cutoff=107",
            "filter kind=peak cutoff=536 q=1.1 gain=-3.6dB",
            "compressor threshold=-17dB ratio=4 attack=16ms release=91ms makeup=3dB",
            "reverb kind=room decay=.53s mix=.27 predelay=13ms",
        ],
        seed=728,
    )
    handoff = [["0b", 0]]
    notches = [["0b", 0]]
    for b in range(70, 75):
        start = 10 if b == 70 else 0 if b % 2 else 8
        for s, g in (
            (start - 0.43 if start else -0.04, 0 if start else 1),
            (start, 1),
            (15.52 if start else 7.46, 1),
            (15.91 if start else 7.73, 1 if b in (70, 72) else 0),
        ):
            handoff.append([f"{4 * b + s / 4:.7f}b", g])
        ticks = {8, 10, 12, 13} if b == 70 else {0, 3, 4, 6, 8, 10, 11, 12, 13, 14}
        for s in sorted(ticks):
            depth = (
                1.52
                if s == 13
                else 1.24
                if s in (3, 8, 11)
                else 1.08
                if s in (6, 10, 14)
                else 0.81
            )
            for off, g in ((-0.73, 0), (-0.5, depth), (-0.05, depth), (0, 0)):
                notches.append([f"{4 * b + (s + off) / 4:.7f}b", g])
    pop = [["0b", 0]]
    for b in range(71, 75):
        for s, v in (
            (9.73, 0),
            (10, 0.58),
            (10.62, 0.58),
            (10.87, 0),
            (12.74, 0),
            (13, 1),
            (13.71, 1),
            (13.99, 0),
        ):
            pop.append([f"{4 * b + s / 4:.7f}b", v])
    for tr in tracks:
        if tr["name"] == "thumb":
            tr.setdefault("auto", {})["pop"] = {"points": pop}
            tr.setdefault("fx", []).append(
                {"type": "gain", "gain": mod("0dB", "auto.pop", 3.1)}
            )
        if tr["name"] in ("lead", "dragL", "dragR", "rotor", "air"):
            tr.setdefault("auto", {})["relay"] = {"points": handoff}
            tr.setdefault("fx", []).append(
                {
                    "type": "gain",
                    "gain": mod(
                        "0dB", "auto.relay", -7.8 if tr["name"] == "lead" else -7.2
                    ),
                }
            )
    for name, pan, seed, grip, mic, level in [
        ("turnL", -0.97, 801, 0.086, 0.23, 9.1),
        ("turnR", 0.97, 802, 0.163, 0.71, 8.8),
        ("flare", 0.31, 803, 0.126, 0.58, 6.6),
    ]:
        track(
            name,
            {
                "extends": f"m8-gojira layers.0.pick={grip} layers.0.pickup={grip + 0.023} layers.0.scrape=.19 layers.0.click=.33 fx.0.sag=.72 fx.0.presence=.7 fx.0.gain=.73 fx.1.blend={mic}",
                "synth": {"amp": "1ms 0 1 16ms", "pitch": mod(0, "expr.diveback", 1)},
            },
            level,
            pan,
            [
                "hp cutoff=73",
                "filter kind=peak cutoff=282 q=1.23 gain=-3.2dB",
                "lp cutoff=5340",
            ],
            seed=seed,
        )
    for name, pan, seed, level, base in [
        ("shaft", -0.07, 804, -1.9, 390),
        ("sparkler", -0.28, 805, -1.7, 910),
    ]:
        track(
            name,
            {
                "synth": {
                    "layers": [
                        {"name": "axle", "wave": "saw", "level": "-5dB"},
                        {
                            "sync": "axle",
                            "wave": "saw",
                            "semi": mod(3, "expr.openup", 26),
                            "level": "-6dB",
                        },
                        "sine ratio=2.004 level=-4dB",
                        "pulse ratio=.995 width=.36 level=-7dB",
                    ],
                    "amp": "1ms 91ms .83 19ms",
                    "pitch": mod(0, "expr.diveback", 1),
                    "filters": [
                        {
                            "kind": "lp",
                            "cutoff": mod(base, "expr.openup", 3.1),
                            "q": 1.13,
                        }
                    ],
                }
            },
            level,
            pan,
            [
                "hp cutoff=77",
                "distbox kind=guvnor gain=.54 mid=.61 tone=.67 tight=.6 mix=.57",
                "lp cutoff=4410",
            ],
            seed=seed,
        )
    track(
        "octaver",
        {
            "synth": {
                "layers": [
                    "sine",
                    "sine ratio=2.007 level=-4dB",
                    "saw ratio=.996 level=-8dB",
                ],
                "amp": "1ms 130ms .72 13ms",
                "pitch": mod(0, "expr.diveback", 1),
            }
        },
        -2,
        0,
        ["hp cutoff=34", "lp cutoff=930"],
        seed=806,
    )
    track(
        "heelkick",
        "metal-kit-phys",
        7.3,
        0,
        ["hp cutoff=38", "lp cutoff=3740"],
        seed=807,
    )
    track(
        "clutchback",
        "metal-kit-phys",
        8.7,
        -0.04,
        [
            "hp cutoff=106",
            "filter kind=peak cutoff=262 q=1.16 gain=2.4dB",
            "compressor threshold=-18dB ratio=4 attack=13ms release=84ms makeup=3dB",
            "reverb kind=room decay=.35s mix=.19 predelay=12ms",
        ],
        seed=808,
    )
    for tr in tracks:
        name = tr["name"]
        if name in (
            "dragL",
            "dragR",
            "rotor",
            "floor",
            "air",
            "hat",
            "rail",
            "counter",
            "steel",
            "vinyl",
        ):
            tr.setdefault("auto", {})["sprint"] = {
                "points": [
                    ["0b", 0],
                    ["175.81b", 0],
                    ["176b", 0.65],
                    ["179.8b", 0.65],
                    ["180b", 1],
                    ["191.91b", 1],
                    ["192b", 0],
                ]
            }
            tr.setdefault("fx", []).append(
                {
                    "type": "gain",
                    "gain": mod(
                        "0dB",
                        "auto.sprint",
                        4.6
                        if name == "counter"
                        else -15.2
                        if name in ("hat", "rotor", "air", "vinyl")
                        else -8.2,
                    ),
                }
            )
        if name in (
            "heelkick",
            "click",
            "stomp",
            "turnL",
            "turnR",
            "shaft",
            "flare",
            "sparkler",
        ):
            tr.setdefault("auto", {})["footwork"] = {
                "points": [
                    ["0b", 0],
                    ["175.9b", 0],
                    ["176b", 1],
                    ["180.98b", 1],
                    ["181.37b", 0],
                ]
            }
            tr.setdefault("fx", []).append(
                {
                    "type": "gain",
                    "gain": mod(
                        "0dB",
                        "auto.footwork",
                        3.4
                        if name in ("heelkick", "stomp")
                        else 2.1
                        if name == "click"
                        else -2.4
                        if name in ("flare", "sparkler")
                        else -1.8,
                    ),
                }
            )
        if name == "clap":
            tr.setdefault("auto", {})["slap"] = {
                "points": [
                    ["0b", 0],
                    ["175.9b", 0],
                    ["176b", 1],
                    ["191.52b", 1],
                    ["191.81b", 0],
                ]
            }
            tr.setdefault("fx", []).append(
                {"type": "gain", "gain": mod("0dB", "auto.slap", 3.3)}
            )
        if name in ("shaft", "turnL", "turnR"):
            tr.setdefault("auto", {})["push"] = {
                "points": [
                    ["0b", 0],
                    ["183.92b", 0],
                    ["184b", -0.76],
                    ["187.81b", -0.76],
                    ["187.97b", 0],
                    ["189.7b", 0],
                    ["190b", 0.58],
                    ["191.43b", 0.73],
                    ["191.57b", -1],
                    ["191.95b", 0],
                ]
            }
            tr.setdefault("fx", []).append(
                {"type": "gain", "gain": mod("0dB", "auto.push", 6.3)}
            )
    sprint = [["0b", 0]]
    for b in range(44, 48):
        slots = (
            range(16)
            if b <= 45
            else (0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14)
            if b == 46
            else (0, 2, 4, 6, 8, 12, 16)
        )
        for s in slots:
            h = 2.18 if s == 16 else 1.28 if s in (6, 14) else 0.94 if s % 4 else 1.14
            lag = 2.52 if s in (4, 12) else 0
            for off, v in ((-9, 0), (-7, h), (-0.5, h), (0, 0)):
                sprint.append([f"{4 * b + (12 * s + off + lag) / 48:.7f}b", v])
    for name, pan, seed, gain, base in [
        ("fiddle", -0.21, 821, 1.92, 304),
        ("filament", 0.66, 822, -0.8, 591),
    ]:
        track(
            name,
            {
                "synth": {
                    "layers": [
                        {"name": "string", "wave": "saw", "level": "-4dB"},
                        {
                            "wave": "saw",
                            "sync": "string",
                            "semi": mod(1, "expr.sawbow", 16),
                            "level": "-7dB",
                        },
                        "pulse width=.33 ratio=1.006 level=-6dB",
                        "sine ratio=2.002 level=-4dB",
                        "saw ratio=1.998 level=-8dB",
                    ],
                    "amp": "18ms 117ms .93 19ms",
                    "pitch": mod(0, "expr.sigh", 1),
                    "filters": [
                        {
                            "kind": "lp",
                            "cutoff": mod(base, "expr.sawbow", 3.27),
                            "q": 1.29,
                        }
                    ],
                }
            },
            gain,
            pan,
            [
                "hp cutoff=51",
                "filter kind=peak cutoff=484 q=2.4 gain=4dB",
                "distbox kind=guvnor gain=.49 mid=.51 tone=.68 tight=.73 mix=.49",
                "lp cutoff=3960",
            ],
            seed=seed,
        )
    for name, pan, seed, grip, mic, level in [
        ("pinchL", -0.66, 823, 0.093, 0.32, 7.9),
        ("pinchR", 0.72, 824, 0.161, 0.71, 7.6),
    ]:
        track(
            name,
            {
                "extends": f"m8-gojira layers.0.pick={grip} layers.0.pickup={grip + 0.026} layers.0.scrape=.12 layers.0.click=.37 fx.0.sag=.62 fx.0.presence=.67 fx.0.gain=.61 fx.1.blend={mic}",
                "synth": {"amp": "1ms 0 1 17ms", "pitch": mod(0, "expr.whip", 1)},
            },
            level,
            pan,
            [
                "hp cutoff=142",
                "lp cutoff=5170",
                "reverb kind=room decay=.32s mix=.19 predelay=9ms",
            ],
            seed=seed,
        )
    for name, pan, seed in [("rimL", -0.38, 825), ("rimR", 0.42, 826)]:
        track(
            name,
            "metal-kit-phys",
            10.7,
            pan,
            [
                "hp cutoff=123",
                "filter kind=peak cutoff=2160 q=1.41 gain=2.8dB",
                "compressor threshold=-20dB ratio=4 attack=7ms release=68ms makeup=4dB",
                "reverb kind=room decay=.28s mix=.23 predelay=8ms",
            ],
            seed=seed,
        )
    track(
        "instep", "metal-kit-phys", 6.8, 0, ["hp cutoff=39", "lp cutoff=3760"], seed=827
    )
    track(
        "slapback",
        "metal-kit-phys",
        7.3,
        0.06,
        [
            "hp cutoff=102",
            "filter kind=peak cutoff=252 q=1.24 gain=3dB",
            "reverb kind=room decay=.49s mix=.26 predelay=16ms",
        ],
        seed=828,
    )
    for tr in tracks:
        name = tr["name"]
        if name in (
            "left",
            "right",
            "dragL",
            "dragR",
            "rail",
            "rotor",
            "floor",
            "air",
            "hat",
            "thumb",
            "spring",
        ):
            pts = [["0b", 0]]
            for b in (14, 18):
                t = b * 4
                pts.extend(
                    [
                        [f"{t + 0.17}b", 0],
                        [f"{t + 0.47}b", 0.47],
                        [f"{t + 3.84}b", 0.47],
                        [f"{t + 4}b", 0.16],
                        [f"{t + 4.22}b", 0.16],
                        [f"{t + 4.44}b", 1],
                        [f"{t + 7.81}b", 1],
                        [f"{t + 7.98}b", 0],
                    ]
                )
            amt = (
                -25
                if name in ("left", "right", "dragL", "dragR", "rail", "rotor")
                else 4.2
                if name in ("thumb", "spring")
                else -9.4
            )
            tr.setdefault("auto", {})["yieldbow"] = {"points": pts}
            tr.setdefault("fx", []).append(
                {"type": "gain", "gain": mod("0dB", "auto.yieldbow", amt)}
            )
    track(
        "rosin",
        {
            "synth": {
                "layers": [
                    {
                        "type": "friction",
                        "friction": {
                            "kind": "nailviolin",
                            "bow": mod(0.15, "expr.grainbow", 0.83),
                            "formant": mod(0.19, "expr.grainbow", 0.76),
                            "rosin": 0.81,
                            "body": 0.84,
                            "decay": 0.34,
                            "bend": 0,
                        },
                        "level": "-1dB",
                    },
                    {
                        "type": "friction",
                        "friction": {
                            "kind": "bowcymbal",
                            "bow": mod(0.09, "expr.grainbow", 0.89),
                            "formant": 0.45,
                            "rosin": 0.65,
                            "body": 0.49,
                            "decay": 0.23,
                            "bend": 0,
                        },
                        "level": "-11dB",
                    },
                ],
                "amp": "5ms 72ms .94 18ms",
                "pitch": mod(0, "expr.sigh", 1),
            }
        },
        7.9,
        -0.41,
        [
            "hp cutoff=103",
            "distbox kind=shredmaster gain=.62 mid=.67 tone=.64 tight=.72 mix=.69",
            "lp cutoff=4240",
        ],
        seed=829,
    )
    sticking = [["0b", 0]]
    for b in (14, 15, 18, 19):
        slots = (
            (0, 2, 4, 5, 6, 7, 8, 9, 10, 12, 13, 15)
            if b % 2 == 0
            else (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 14)
            if b == 15
            else range(16)
        )
        for s in slots:
            lag = 1.5 if s in (4, 12) else 0
            depth = (
                1.91
                if b == 19 and s == 15
                else 1.67
                if b % 2 and s in (1, 3)
                else 1.44
                if b % 2 and s in (5, 6)
                else 1.21
                if s in (4, 12)
                else 1.08
                if s % 2 == 0
                else 0.89
            )
            for off, v in [(-8, 0), (-6, depth), (-0.5, depth), (0, 0)]:
                sticking.append([f"{4 * b + (12 * s + off + lag) / 48:.7f}b", v])
        if b % 2:
            for off, val in [
                (-10, 0),
                (-8.5, 3.78 if b == 15 else 2.28),
                (-0.5, 3.78 if b == 15 else 2.28),
                (0, 0),
            ]:
                sticking.append([f"{4 * b + 4 + off / 48:.7f}b", val])
    for name, pan, seed, grip, mic, level in [
        ("dropL", -0.94, 831, 0.087, 0.29, 13.4),
        ("dropR", 0.95, 832, 0.183, 0.73, 13.1),
        ("arch", 0.21, 833, 0.123, 0.46, 10.1),
    ]:
        track(
            name,
            {
                "extends": f"m8-gojira layers.0.pick={grip} layers.0.pickup={grip + 0.021} layers.0.scrape=.23 layers.0.click=.33 fx.0.sag=.61 fx.0.presence=.71 fx.0.gain=.73 fx.1.blend={mic}",
                "synth": {"amp": "1ms 0 1 15ms", "pitch": mod(0, "expr.plummet", 1)},
            },
            level,
            pan,
            [
                "hp cutoff=138" if name == "arch" else "hp cutoff=65",
                "filter kind=peak cutoff=332 q=.92 gain=-3dB",
                "filter kind=peak cutoff=1840 q=1.1 gain=2.4dB",
                "lp cutoff=5910",
            ],
            seed=seed,
        )
    track(
        "diesel",
        {
            "synth": {
                "layers": [
                    "sine",
                    "sine ratio=2.002 level=-4dB",
                    "tri ratio=.998 level=-8dB",
                ],
                "amp": "2ms 119ms .63 15ms",
                "pitch": mod(0, "expr.plummet", 1),
            }
        },
        -0.19,
        0,
        ["hp cutoff=34", "lp cutoff=510"],
        seed=834,
    )
    track(
        "latch",
        {
            "synth": {
                "layers": [
                    {"wave": "saw", "name": "shaftwave", "level": "-6dB"},
                    {
                        "wave": "pulse",
                        "sync": "shaftwave",
                        "width": 0.27,
                        "semi": mod(4, "expr.metallic", 26),
                        "level": "-4dB",
                    },
                    "sine ratio=2.002 level=-5dB",
                ],
                "amp": "3ms 0 1 12ms",
                "filters": [
                    {"kind": "lp", "cutoff": mod(458, "expr.metallic", 3.31), "q": 1.83}
                ],
                "pitch": mod(0, "expr.plummet", 1),
            }
        },
        0.27,
        -0.08,
        [
            "hp cutoff=78",
            "distbox kind=shredmaster gain=.68 tone=.48 mid=.65 tight=.6 mix=.59",
            "lp cutoff=4430",
        ],
        seed=835,
    )
    track(
        "beacon",
        {
            "synth": {
                "layers": [
                    "saw",
                    "pulse width=.37 ratio=.997 level=-3dB",
                    "saw ratio=1.004 level=-5dB",
                    "sine ratio=2.003 level=-6dB",
                ],
                "amp": "4ms 99ms .8 26ms",
                "filters": [
                    {"kind": "lp", "cutoff": mod(580, "expr.arcflash", 3.31), "q": 1.41}
                ],
            }
        },
        0.6,
        -0.21,
        ["hp cutoff=110", "reverb kind=room decay=.46s mix=.14 predelay=9ms"],
        seed=836,
    )
    track(
        "padkick",
        "metal-kit-phys",
        7.6,
        0,
        ["hp cutoff=41", "lp cutoff=2910"],
        seed=837,
    )
    track(
        "collar",
        "metal-kit-phys",
        9.7,
        0.16,
        [
            "hp cutoff=142",
            "filter kind=peak cutoff=218 q=1.1 gain=3dB",
            "compressor threshold=-19dB ratio=4 attack=9ms release=79ms makeup=4dB",
        ],
        seed=838,
    )
    for tr in tracks:
        name = tr["name"]
        if name in (
            "left",
            "right",
            "dragL",
            "dragR",
            "castL",
            "castR",
            "rotor",
            "floor",
            "bass",
            "spring",
            "bark",
            "gear",
            "fret",
            "lead",
            "neon",
            "hat",
            "air",
        ):
            amt = (
                -29
                if name
                in ("lead", "bark", "gear", "fret", "spring", "castL", "castR", "neon")
                else -11
                if name in ("bass", "floor", "hat", "air")
                else -18
            )
            tr.setdefault("auto", {})["hatch"] = {
                "points": [
                    ["0b", 0],
                    ["103.78b", 0],
                    ["103.98b", 1],
                    ["111.76b", 1],
                    ["111.99b", 0],
                ]
            }
            tr.setdefault("fx", []).append(
                {"type": "gain", "gain": mod("0dB", "auto.hatch", amt)}
            )
    lurch = [["0b", 0]]
    for b in (26, 27, 28):
        for s in range(0, 16, 2) if b < 28 else (0, 2, 4):
            depth = 1.54 if b == 28 and s == 0 else 1.26 if s % 4 == 0 else 0.81
            for off, h in ((-11, 0), (-8, depth), (-0.61, depth), (0, 0)):
                lurch.append([f"{4 * b + (12 * s + off) / 48:.8f}b", h])
    track(
        "thumbprint",
        "ct-bass-2",
        10.8,
        0,
        [
            "hp cutoff=38",
            "filter kind=peak cutoff=730 q=1.1 gain=3.2dB",
            "lp cutoff=3200",
        ],
        seed=881,
    )
    for name, seed, pan, blend, gain in [
        ("clubL", 882, -0.95, 0.22, 13.6),
        ("clubR", 883, 0.94, 0.81, 14.4),
        ("whip", 884, 0.37, 0.46, 11.6),
    ]:
        track(
            name,
            {
                "extends": "m8-gojira layers.0.pick=.15 layers.0.pickup=.144 layers.0.scrape=.23 layers.0.click=.31 fx.0.gain=.74 fx.0.sag=.28 fx.0.presence=.72 fx.1.blend="
                + str(blend),
                "synth": {"amp": "1ms 0 1 12ms", "pitch": mod(0, "expr.whack", 1)},
            },
            gain,
            pan,
            [
                "hp cutoff=159" if name == "whip" else "hp cutoff=78",
                "filter kind=peak cutoff=1960 q=1.24 gain=3dB",
                "lp cutoff=6930",
            ],
            seed=seed,
        )
    track(
        "prism",
        {
            "about": "Two chipped edges of one high reply",
            "synth": {
                "amp": "2ms 92ms .5 34ms",
                "layers": [
                    "sine",
                    "saw ratio=1.995 level=-8dB",
                    {
                        "wave": "pulse",
                        "width": 0.22,
                        "level": mod("-14dB", "expr.punch", 10),
                    },
                    "sine ratio=3.22 level=-12dB",
                ],
                "pitch": mod(0, "expr.whack", 1),
                "filters": [
                    {"kind": "lp", "cutoff": mod(2190, "expr.punch", 1.41), "q": 1.2}
                ],
            },
        },
        -0.6,
        -0.51,
        ["hp cutoff=239", "reverb kind=room decay=.32s mix=.12 predelay=14ms"],
        seed=885,
    )
    track(
        "brawler",
        {
            "about": "Six short pulses of a bowed square wave",
            "synth": {
                "amp": "1ms 85ms .73 19ms",
                "layers": [
                    "sine",
                    {"name": "sawtooth", "wave": "saw", "level": "-6dB"},
                    {
                        "wave": "pulse",
                        "sync": "sawtooth",
                        "width": 0.36,
                        "semi": mod(5, "expr.punch", 21),
                    },
                ],
                "pitch": mod(0, "expr.whack", 1),
                "filters": [
                    {"kind": "lp", "cutoff": mod(649, "expr.punch", 2.23), "q": 1.74}
                ],
            },
        },
        0.1,
        -0.12,
        [
            "hp cutoff=95",
            "distbox kind=shredmaster gain=.65 tight=.54 mid=.64 mix=.51 tone=.58",
            "lp cutoff=5260",
        ],
        seed=886,
    )
    track(
        "stick",
        "metal-kit-phys",
        6.8,
        -0.19,
        ["hp cutoff=132", "lp cutoff=4370"],
        seed=887,
    )
    track(
        "solekick",
        "metal-kit-phys",
        5.8,
        0,
        ["hp cutoff=38", "lp cutoff=4120"],
        seed=888,
    )
    for tr in tracks:
        name = tr["name"]
        if name not in (
            "left",
            "right",
            "bass",
            "click",
            "snare",
            "clap",
            "hat",
            "crash",
            "spring",
            "neon",
            "vinyl",
            "rotor",
            "floor",
            "dragL",
            "dragR",
            "stomp",
            "steel",
            "air",
            "rail",
            "wipeL",
            "wipeR",
            "studL",
            "studR",
            "clank",
            "flick",
        ):
            continue
        # Choke after the cabinets; leave all pedal clocks running.
        drum = name in (
            "clap",
            "snare",
            "hat",
            "click",
            "steel",
            "stomp",
            "crash",
            "air",
        )
        shade = 0.033 if drum else 0.16 if name in ("neon", "vinyl") else 0.92
        later = (
            0.54
            if name in ("neon", "spring", "flick", "clank", "wipeL", "wipeR")
            else 0
        )
        tr.setdefault("auto", {})["bared"] = {
            "points": [
                ["0b", 0],
                ["127.87b", 0],
                ["127.99b", 1],
                ["128.91b", 1],
                ["128.99b", 0.11 if drum else 1],
                ["130.86b", 0.11 if drum else 1],
                ["130.99b", shade],
                ["143.86b", shade],
                ["143.99b", 0],
                ["145.11b", 0],
                ["145.38b", later],
                ["151.75b", later],
                ["151.98b", 0],
            ]
        }
        tr.setdefault("fx", []).append(
            {"type": "gain", "gain": mod("0dB", "auto.bared", -39)}
        )
    # Let the full crash open, and clear the bottom of the cabs
    # for the foot. Don't shorten the treble reply to do it.
    for tr in tracks:
        name = tr["name"]
        if name not in (
            "left",
            "right",
            "bass",
            "floor",
            "studL",
            "studR",
            "tread",
            "kick",
            "crash",
        ):
            continue
        pts = [["0b", 0]]
        if name == "crash":
            pts.extend([["143.9b", 0], ["144b", 1], ["144.56b", 1], ["144.93b", 0]])
        else:
            for beat in range(144, 152):
                pts.extend(
                    [
                        [f"{beat - 0.06}b", 0],
                        [f"{beat}b", 1],
                        [f"{beat + 0.14}b", 1],
                        [f"{beat + 0.24}b", 0],
                    ]
                )
        tr.setdefault("auto", {})["feetclear"] = {"points": pts}
        tr.setdefault("fx", []).append(
            {
                "type": "gain",
                "gain": mod(
                    "0dB",
                    "auto.feetclear",
                    3.1
                    if name == "kick"
                    else 4.3
                    if name == "crash"
                    else -3.3
                    if name in ("floor", "bass", "tread")
                    else -2.2,
                ),
            }
        )
    thirds = [["0b", 0]]
    for b in range(32, 39):
        for s in (
            (0,)
            if b == 38
            else (0, 2, 3, 4, 5, 6, 8, 9, 11, 12, 15)
            if b < 36
            else (0, 2, 4, 6, 8, 9, 12)
        ):
            if b == 36 and s == 2:
                continue
            depth = 1.21 if s in (0, 3, 4, 6, 9, 12) else 0.84
            for off, h in ((-10.7, 0), (-7.1, depth), (-0.6, depth), (0, 0)):
                thirds.append([f"{4 * b + (12 * s + off) / 48:.8f}b", h])
    # Let the last open low note launch the band rather than
    # running the first answer at the same level as the dry pickup.
    launch = [
        ["0b", 0],
        ["130.46b", 0],
        ["130.98b", 1],
        ["143.86b", 1],
        ["144b", 0.33],
        ["151.73b", 0.33],
        ["151.99b", 0],
    ]
    for name, seed, pan, blend, gain in [
        ("clampL", 991, -0.91, 0.29, 14.8),
        ("clampR", 992, 0.94, 0.78, 14.2),
        ("flash", 993, 0.47, 0.33, 12.8),
    ]:
        track(
            name,
            {
                "extends": "m8-gojira layers.0.pick=.16 layers.0.pickup=.106 layers.0.scrape=.18 layers.0.click=.25 fx.0.gain=.65 fx.0.sag=.23 fx.0.presence=.66 fx.1.blend="
                + str(blend),
                "synth": {"amp": "1ms 0 1 9ms", "pitch": mod(0, "expr.rack", 1)},
            },
            gain,
            pan,
            [
                "hp cutoff=219" if name == "flash" else "hp cutoff=85",
                "filter kind=peak cutoff=2150 q=1.1 gain=2.1dB",
                "lp cutoff=6300",
            ],
            seed=seed,
        )
    track(
        "ram",
        {
            "about": "The second C opens the sub",
            "synth": {
                "amp": "1ms 81ms .78 16ms",
                "layers": [
                    "sine",
                    "tri ratio=2 level=-8dB",
                    "saw ratio=1.005 level=-9dB",
                ],
                "pitch": mod(0, "expr.rack", 1),
            },
        },
        6.9,
        0,
        [
            "hp cutoff=34",
            "distbox kind=guvnor gain=.42 tight=.63 tone=.58 mix=.28",
            "lp cutoff=1540",
        ],
        seed=994,
    )
    track(
        "scissor",
        {
            "about": "Metal scraping along the C",
            "synth": {
                "amp": "2ms 62ms .74 11ms",
                "layers": [
                    {"name": "raw", "wave": "saw", "level": "-6dB"},
                    {
                        "wave": "pulse",
                        "sync": "raw",
                        "ratio": 2.4,
                        "semi": mod(0, "expr.teeth", 13.8),
                        "width": 0.23,
                    },
                    "sine level=-8dB",
                ],
                "pitch": mod(0, "expr.rack", 1),
                "filters": [
                    {"kind": "lp", "cutoff": mod(1330, "expr.teeth", 1.77), "q": 1.03}
                ],
            },
        },
        1.3,
        0.14,
        ["hp cutoff=141", "lp cutoff=5200"],
        seed=995,
    )
    track(
        "topgear",
        {
            "about": "A chipped high G on the lifted foot",
            "synth": {
                "amp": "1ms 59ms .55 17ms",
                "layers": [
                    "sine",
                    "tri ratio=1.008 level=-5dB",
                    {
                        "wave": "pulse",
                        "width": mod(0.16, "expr.teeth", 0.25),
                        "level": "-8dB",
                    },
                    "sine ratio=3.47 level=-14dB",
                ],
                "pitch": mod(0, "expr.rack", 1),
            },
        },
        0.9,
        -0.57,
        [
            "hp cutoff=265",
            "lp cutoff=5920",
            "plate kind=lex224 decay=.24 damp=.51 mix=.09",
        ],
        seed=996,
    )
    track(
        "crusher",
        "metal-kit-phys",
        7.3,
        0,
        ["hp cutoff=35", "lp cutoff=4260"],
        seed=997,
    )
    track(
        "smack",
        "metal-kit-phys",
        9.5,
        -0.07,
        ["hp cutoff=156", "lp cutoff=6920"],
        seed=998,
    )
    # Keep the clock running under the gaps. No new rests in neon.
    for tr in tracks:
        name = tr["name"]
        if name not in (
            "left",
            "right",
            "bass",
            "dragL",
            "dragR",
            "turnL",
            "turnR",
            "rotor",
            "spring",
            "floor",
            "flare",
            "neon",
            "sparkler",
            "rail",
            "shaft",
            "air",
            "counter",
            "octaver",
            "hat",
        ):
            continue
        depth = (
            -28 if name not in ("sparkler", "flare", "spring", "hat", "air") else -17
        )
        base = (
            0.43
            if name
            in (
                "left",
                "right",
                "dragL",
                "dragR",
                "turnL",
                "turnR",
                "rotor",
                "rail",
                "floor",
                "shaft",
            )
            else 0.19
            if name in ("flare", "air", "hat", "octaver")
            else 0.04
        )
        pts = [["0b", 0]]
        for b in (45, 46):
            for s, h in (
                (-0.19, 0),
                (0, base),
                (5.67, base),
                (
                    6,
                    0.51
                    if name in ("bass", "floor", "shaft", "turnL", "turnR")
                    else 0.85,
                ),
                (6.91, 0.85),
                (7.85, 0.85),
                (8, base if b == 45 else 0),
                (9.43, base if b == 45 else 0),
                (9.91, 1 if b == 45 else 0),
                (11.85, 1 if b == 45 else 0),
                (12, base if b == 45 else 0),
                (15.48, base if b == 45 else 0),
                (15.72, 0),
            ):
                pts.append([f"{4 * b + s / 4:.8f}b", h])
        tr.setdefault("auto", {})["caught"] = {"points": pts}
        tr.setdefault("fx", []).append(
            {"type": "gain", "gain": mod("0dB", "auto.caught", depth)}
        )
    hardstop = [["0b", 0]]
    for b in (45, 46):
        for s in (0, 1, 2, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14):
            amount = 1.17 if s in (6, 10, 12) else 0.92 if s % 2 == 0 else 0.73
            if b == 46 and s > 8 and s != 12:
                continue
            for off, h in (
                (-8 if s in (5, 13) else -10, 0),
                (-5, amount),
                (-0.8, amount),
                (0, 0),
            ):
                hardstop.append(
                    [f"{4 * b + (12 * s + off + 3 * int(s in (4, 12))) / 48:.8f}b", h]
                )
    for tr in tracks:
        if tr["name"] not in ("clampL", "clampR", "ram", "scissor"):
            continue
        pts = [["0b", 0]]
        for b in (45, 46):
            for s, h in (
                (5.92, 0),
                (6, 1),
                (6.62, 1),
                (6.96, 0.38),
                (7.8, 0.38),
                (8.04, 0),
            ):
                pts.append([f"{b * 4 + s / 4:.8f}b", h])
        tr.setdefault("auto", {})["firstC"] = {"points": pts}
        tr.setdefault("fx", []).append(
            {"type": "gain", "gain": mod("0dB", "auto.firstC", 3.9)}
        )
    track(
        "tub",
        "metal-kit-phys",
        7.8,
        -0.09,
        [
            "hp cutoff=44",
            "filter kind=peak cutoff=294 q=1.04 gain=-3.4dB",
            "lp cutoff=5860",
        ],
        seed=942,
    )
    track(
        "ankle", "metal-kit-phys", 2.3, 0, ["hp cutoff=34", "lp cutoff=3390"], seed=943
    )
    for side, pan, blend in ((0, -0.92, 0.22), (1, 0.93, 0.74)):
        track(
            ("combL", "combR")[side],
            {
                "extends": "m8-gojira layers.0.pick=.13 layers.0.pickup=.148 layers.0.scrape=.11 layers.0.click=.35 fx.0.gain=.68 fx.0.sag=.24 fx.0.presence=.68 fx.1.blend="
                + str(blend),
                "synth": {"amp": "1ms 0 1 6ms", "pitch": mod(0, "expr.grip", 1)},
            },
            7.5 + 0.3 * side,
            pan,
            [
                "hp cutoff=90",
                "filter kind=peak cutoff=374 q=1 gain=-4.2dB",
                "lp cutoff=7380",
            ],
            seed=944 + side,
        )
    track(
        "pluck",
        {
            "about": "Short low stop on the two notes",
            "synth": {
                "layers": [
                    "sine",
                    "tri ratio=2.003 level=-2dB",
                    "saw ratio=.998 level=-12dB",
                ],
                "amp": "1ms 84ms .69 17ms",
                "pitch": mod(0, "expr.grip", 1),
            },
        },
        -2.4,
        0,
        ["hp cutoff=32", "lp cutoff=716"],
        seed=946,
    )
    track(
        "rubber",
        {
            "about": "Pitched jaw on the reply to the drums",
            "synth": {
                "layers": [
                    {"wave": "pulse", "width": 0.22, "name": "stem", "level": "-3dB"},
                    {
                        "wave": "saw",
                        "sync": "stem",
                        "ratio": 1.025,
                        "semi": mod(4, "expr.chew", 18),
                    },
                    "tri ratio=1.995 level=-6dB",
                ],
                "amp": "1ms 82ms .68 9ms",
                "pitch": mod(0, "expr.grip", 1),
                "filters": [
                    {"kind": "lp", "cutoff": mod(438, "expr.chew", 3.25), "q": 1.43}
                ],
            },
        },
        -2.6,
        -0.27,
        [
            "hp cutoff=120",
            "distbox kind=guvnor gain=.41 tight=.65 tone=.51 mix=.42",
            "lp cutoff=5540",
        ],
        seed=947,
    )
    track(
        "zing",
        {
            "about": "Glass in the high answer",
            "synth": {
                "layers": [
                    "sine",
                    "tri ratio=2.002 level=-4dB",
                    "saw ratio=4.09 level=-11dB",
                ],
                "amp": "1ms 63ms .4 12ms",
                "pitch": mod(0, "expr.grip", 1),
            },
        },
        -2.3,
        0.46,
        ["hp cutoff=227", "lp cutoff=7310"],
        seed=948,
    )
    for tr in tracks:
        if tr["name"] not in ("spring", "vinyl"):
            continue
        tr.setdefault("auto", {})["glasscut"] = {
            "points": [
                ["0b", 0],
                ["211.91b", 0],
                ["212b", 1],
                ["219.81b", 1],
                ["219.98b", 0],
            ]
        }
        tr.setdefault("fx", []).append(
            {"type": "gain", "gain": mod("0dB", "auto.glasscut", -47)}
        )
    tapping = [["0b", 0]]
    for b in (53, 54):
        for s in (0, 2, 4, 6, 8, 9, 10, 12, 14):
            amount = 1.12 if not s % 4 else 0.73
            for off, scale in ((-10, 0), (-6, amount), (-0.74, amount), (0, 0)):
                tapping.append([f"{4 * b + (s * S + off) / 48:.8f}b", scale])
    for tr in tracks:
        name = tr["name"]
        if name not in ("left", "right", "bass", "thumb", "beam", "neon"):
            continue
        is_high = name in ("beam", "neon")
        # Move the old E out of the way after the amps, preserving
        # their clocks. Leave the next A and C on the dance floor.
        points = [
            ["0b", 0],
            ["393.92b", 0],
            ["394.01b", 0.84 if is_high else 0.25 if name == "thumb" else 0],
            ["394.88b", 0.84 if is_high else 0],
            ["395.39b", 0.72 if is_high else 0],
            ["395.49b", 1],
            ["395.96b", 1],
            ["396b", 0.67 if is_high else 0],
            ["397.77b", 0.67 if is_high else 0],
            ["397.98b", 0.44 if is_high else 0.22 if name == "thumb" else 0],
            ["398.87b", 0.22 if name == "thumb" else 0],
            ["398.96b", 0],
        ]
        if name == "thumb":
            # Let the popped G ring against D. Give the next three
            # notes to the bow without resetting the octave divider.
            points[1:1] = [
                ["73.36b", 0],
                ["73.48b", 1],
                ["76.14b", 1],
                ["76.27b", 0],
            ]
        tr.setdefault("auto", {})["breaker"] = {"points": points}
        tr.setdefault("fx", []).append(
            {"type": "gain", "gain": mod("0dB", "auto.breaker", -45)}
        )
    for i, (name, pan, gain, blend) in enumerate(
        (
            ("shockL", -0.96, 12.4, 0.19),
            ("shockR", 0.97, 12.6, 0.79),
            ("chuck", 0, 9.2, 0.55),
        )
    ):
        track(
            name,
            {
                "extends": "m8-gojira layers.0.pick=.138 layers.0.pickup=.175 layers.0.scrape=.145 layers.0.click=.31 fx.0.gain=.72 fx.0.sag=.28 fx.0.presence=.7 fx.1.blend="
                + str(blend),
                "synth": {"amp": "1ms 0 1 7ms", "pitch": mod(0, "expr.vaulting", 1)},
            },
            gain,
            pan,
            [
                "hp cutoff=69",
                "filter kind=peak cutoff=389 q=.81 gain=-4.1dB",
                "lp cutoff=7830",
            ],
            seed=971 + i,
        )
    track(
        "anchor",
        {
            "about": "Sub under the departing pick",
            "synth": {
                "layers": [
                    "sine",
                    "tri ratio=2.003 level=-3dB",
                    "saw ratio=1.001 level=-9dB",
                ],
                "amp": "1ms 71ms .84 13ms",
                "pitch": mod(0, "expr.vaulting", 1),
            },
        },
        3.4,
        0,
        ["hp cutoff=37", "lp cutoff=856"],
        seed=974,
    )
    for i, (name, pan) in enumerate((("volt", -0.78), ("rack", 0.84))):
        track(
            name,
            {
                "about": "A sprung octave before the scratch",
                "synth": {
                    "layers": [
                        {"wave": "saw", "name": "pin", "level": "-3dB"},
                        {
                            "wave": "pulse",
                            "width": 0.21,
                            "sync": "pin",
                            "semi": mod(4, "expr.tread", 21),
                        },
                        "tri ratio=2.006 level=-4dB",
                    ],
                    "amp": "1ms 71ms .71 9ms",
                    "pitch": mod(0, "expr.vaulting", 1),
                    "filters": [
                        {
                            "kind": "lp",
                            "q": 1.05,
                            "cutoff": mod(573, "expr.tread", 3.19),
                        }
                    ],
                },
            },
            0.71,
            pan,
            [
                "hp cutoff=73",
                "distbox kind=shredmaster gain=.51 tone=.56 tight=.59 mid=.59 mix=.62",
                "lp cutoff=7310",
            ],
            seed=975 + i,
        )
    track(
        "sidekick",
        "metal-kit-phys",
        7.9,
        0,
        ["hp cutoff=37", "lp cutoff=7210"],
        seed=977,
    )
    for tr in tracks:
        if tr["name"] not in (
            "left",
            "right",
            "bass",
            "floor",
            "crash",
            "rail",
            "gear",
            "sole",
            "bark",
            "lead",
        ):
            continue
        voice = tr["name"]
        sky_duck = -34
        if voice in ("floor", "bass"):
            sky_duck = -17
        if voice in ("crash", "rail"):
            sky_duck = -8.4
        tr.setdefault("auto", {})["airspace"] = {
            "points": [
                ["0b", 0],
                ["263.962b", 0],
                ["264b", 1],
                ["265.925b", 1],
                ["266b", 0],
            ]
        }
        tr.setdefault("fx", []).append(
            {"type": "gain", "gain": mod("0dB", "auto.airspace", sky_duck)}
        )
    track(
        "skate",
        {
            "extends": "m8-gojira layers.0.pick=.146 layers.0.pickup=.186 layers.0.scrape=.09 layers.0.click=.185 fx.0.gain=.72 fx.0.sag=.23 fx.0.presence=.65 fx.1.blend=.34",
            "synth": {"amp": "2ms 0 1 12ms", "pitch": mod(0, "expr.skyhook", 1)},
        },
        9.6,
        -0.56,
        [
            "hp cutoff=103",
            "filter kind=peak cutoff=1370 q=.83 gain=2.7dB",
            "lp cutoff=5650",
        ],
        seed=983,
    )
    track(
        "plume",
        {
            "about": "Sync opens into the held bend",
            "synth": {
                "layers": [
                    {"wave": "tri", "name": "rail", "level": "-2dB"},
                    {
                        "wave": "saw",
                        "sync": "rail",
                        "semi": mod(3, "expr.throat", 21),
                        "level": "-5dB",
                    },
                    "saw ratio=.502 level=-4dB",
                    "sine ratio=1.002 level=-1dB",
                ],
                "amp": "8ms 187ms .89 18ms",
                "pitch": mod(0, "expr.skyhook", 1),
                "filters": [
                    {"kind": "lp", "cutoff": mod(980, "expr.throat", 1.97), "q": 1.07}
                ],
            },
        },
        5.1,
        0.25,
        [
            "hp cutoff=71",
            "distbox kind=guvnor gain=.84 tone=.49 tight=.49 mix=.96",
            "filter kind=peak cutoff=440 q=.77 gain=2.5dB",
            "lp cutoff=5060",
        ],
        seed=984,
    )
    for side in (0, 1):
        track(
            ("dentL", "dentR")[side],
            {
                "extends": "m8-gojira layers.0.pick=.125 layers.0.pickup=.164 layers.0.scrape=.138 layers.0.click=.33 fx.0.gain=.76 fx.0.sag=.21 fx.0.presence=.68 fx.1.blend="
                + str((0.13, 0.84)[side]),
                "synth": {"amp": "1ms 0 1 6ms", "pitch": mod(0, "expr.skyhook", 1)},
            },
            19.2 + 0.3 * side,
            (-0.94, 0.96)[side],
            [
                "hp cutoff=78",
                "filter kind=peak cutoff=389 q=.81 gain=-4.1dB",
                "lp cutoff=7350",
            ],
            seed=985 + side,
        )
    track(
        "chunk",
        {
            "about": "A burr on the double",
            "synth": {
                "layers": [
                    {"wave": "pulse", "name": "motor", "width": 0.42, "level": "-1dB"},
                    {"wave": "saw", "sync": "motor", "semi": mod(7, "expr.grate", 27)},
                    "saw ratio=2.002 level=-4dB",
                ],
                "pitch": mod(0, "expr.skyhook", 1),
                "amp": "1ms 71ms .84 6ms",
                "filters": [
                    {"kind": "lp", "cutoff": mod(690, "expr.grate", 2.4), "q": 1.31}
                ],
            },
        },
        2.5,
        0,
        ["hp cutoff=124", "lp cutoff=5680"],
        seed=987,
    )
    track(
        "span",
        {
            "about": "Sub under the two stops",
            "synth": {
                "layers": [
                    "sine",
                    "tri ratio=2.004 level=-4dB",
                    "saw ratio=1.001 level=-9dB",
                ],
                "pitch": mod(0, "expr.skyhook", 1),
                "amp": "1ms 71ms .84 9ms",
            },
        },
        4.85,
        0,
        ["hp cutoff=36", "lp cutoff=845"],
        seed=988,
    )
    track("cap", "metal-kit-phys", 7.6, 0, ["hp cutoff=39", "lp cutoff=5800"], seed=989)
    # Dry the wall after its first two bars. Leave the little chink,
    # high line, quarter kicks and the two snares on their own clocks.
    for lock_tr in tracks:
        if lock_tr["name"] == "chink":
            lock_tr.setdefault("auto", {})["fleck"] = {
                "points": [
                    ["0b", 0],
                    ["317.45b", 0],
                    ["317.5b", 1],
                    ["317.78b", 1],
                    ["317.87b", 0],
                    ["319.46b", 0],
                    ["319.5b", 0.64],
                    ["319.8b", 0.64],
                    ["319.9b", 0],
                ]
            }
            lock_tr.setdefault("fx", []).append(
                {"type": "gain", "gain": mod("0dB", "auto.fleck", 7.7)}
            )
        if lock_tr["name"] in (
            "left",
            "right",
            "bass",
            "dragL",
            "dragR",
            "castL",
            "castR",
            "spring",
            "rotor",
            "floor",
            "bark",
            "gear",
            "fret",
            "rail",
        ):
            lock_tr.setdefault("auto", {})["swingdoor"] = {
                "points": [
                    ["0b", 0],
                    ["311.96b", 0],
                    ["312b", 1],
                    ["315.96b", 1],
                    [
                        "316b",
                        0.06
                        if lock_tr["name"] in ("left", "right", "castL", "castR")
                        else 1,
                    ],
                    [
                        "317.34b",
                        0.15
                        if lock_tr["name"] in ("left", "right", "castL", "castR")
                        else 1,
                    ],
                    ["317.48b", 1],
                    ["319.95b", 1],
                    ["320b", 0],
                ]
            }
            lock_tr.setdefault("fx", []).append(
                {
                    "type": "gain",
                    "gain": mod(
                        "0dB",
                        "auto.swingdoor",
                        -13
                        if lock_tr["name"] in ("left", "right", "castL", "castR")
                        else -28,
                    ),
                }
            )
    for lock_side in (0, 1):
        track(
            ("jackL", "jackR")[lock_side],
            {
                "extends": "m8-gojira layers.0.pick=.14 layers.0.pickup=.15 layers.0.click=.51 layers.0.scrape=.165 fx.0.gain=.76 fx.0.sag=.18 fx.0.presence=.71 fx.1.blend="
                + str((0.18, 0.87)[lock_side]),
                "synth": {"amp": "1ms 0 1 5ms", "pitch": mod(0, "expr.clutch", 1)},
            },
            18.8 + 0.36 * lock_side,
            (-0.98, 0.99)[lock_side],
            [
                "hp cutoff=79",
                "filter kind=peak cutoff=410 q=.8 gain=-3.6dB",
                "lp cutoff=7660",
            ],
            seed=990 + lock_side,
        )
    for lock_side, lock_name in enumerate(("brace", "quarry")):
        track(
            lock_name,
            {
                "about": "Solid downstroke and its sprung reflection",
                "synth": {
                    "layers": [
                        "sine",
                        "tri ratio=2.002 level=-3dB",
                        "saw ratio=3.002 level=-8dB",
                    ],
                    "pitch": mod(0, "expr.clutch", 1),
                    "amp": "1ms 66ms .91 8ms",
                },
            },
            4.9 if lock_side == 0 else 5.1,
            0,
            ["hp cutoff=33", "lp cutoff=1040"],
            seed=992 + lock_side,
        )
    track(
        "recoil",
        {
            "about": "Bite, then drop away before the next string stroke",
            "synth": {
                "layers": [
                    {"wave": "saw", "name": "hub", "level": "-1dB"},
                    {
                        "wave": "pulse",
                        "width": 0.38,
                        "sync": "hub",
                        "semi": mod(9, "expr.sproing", 26),
                    },
                    "tri ratio=2.003 level=-2dB",
                ],
                "pitch": mod(0, "expr.clutch", 1),
                "amp": "1ms 61ms .89 8ms",
                "filters": [
                    {"kind": "lp", "cutoff": mod(590, "expr.sproing", 2.66), "q": 1.65}
                ],
            },
        },
        7.45,
        0.04,
        [
            "hp cutoff=94",
            "filter kind=peak cutoff=1360 q=.93 gain=3dB",
            "lp cutoff=5320",
        ],
        seed=994,
    )
    track(
        "mortar",
        "metal-kit-phys",
        7.25,
        0,
        ["hp cutoff=41", "lp cutoff=7460"],
        seed=995,
    )
    vault = [["0b", 0]]
    for b, slots in (
        (98, (8, 10, 12, 14)),
        (99, (0, 2, 4, 6, 8, 10, 12)),
        (100, (0, 2, 4)),
    ):
        for s in slots:
            depth = (
                1.21
                if s in (8, 14) or b == 100 and s == 0
                else 1.37
                if b == 99 and s in (0, 12)
                else 0.87
                if s % 4 == 0
                else 0.52
            )
            for k, v in ((-10, 0), (-6, depth), (-0.71, depth), (0, 0)):
                vault.append([f"{4 * b + (s * S + k) / 48:.8f}b", v])
    for mill_tr in tracks:
        mill_gain = {
            "hat": -6,
            "crash": -2,
            "kick": 1.5,
            "stomp": -1.4,
            "click": 1.4,
            "snare": 6.65,
            "steel": 4.25,
            "air": -3.2,
            "dragL": -9,
            "dragR": -9,
            "left": -5.3,
            "right": -5.3,
            "floor": -10.5,
            "spring": -5.3,
            "bass": -11,
            "rail": -4,
            "rotor": -12,
        }.get(mill_tr["name"])
        if mill_gain is not None:
            mill_tr.setdefault("auto", {})["grindstone"] = {
                "points": [
                    ["0b", 0],
                    ["223.94b", 0],
                    ["224b", 1],
                    ["243.26b", 1],
                    ["243.48b", 0],
                ]
            }
            mill_tr.setdefault("fx", []).append(
                {"type": "gain", "gain": mod("0dB", "auto.grindstone", mill_gain)}
            )
    for side, name in enumerate(("crusherL", "crusherR")):
        track(
            name,
            {
                "extends": "m8-gojira layers.0.pick=.139 layers.0.pickup=.153 layers.0.scrape=.16 layers.0.click=.38 fx.0.gain=.77 fx.0.sag=.22 fx.0.presence=.73 fx.1.blend="
                + str((0.12, 0.88)[side]),
                "synth": {"amp": "1ms 0 1 10ms", "pitch": mod(0, "expr.crush", 1)},
            },
            15.51 + 0.4 * side,
            (-0.95, 0.97)[side],
            [
                "hp cutoff=73",
                "filter kind=peak cutoff=369 q=.88 gain=-3.5dB",
                "lp cutoff=7670",
            ],
            seed=1526 + side,
        )
    track(
        "piston",
        {
            "synth": {
                "layers": [
                    "sine",
                    "tri ratio=2.002 level=-3dB",
                    "saw ratio=3.003 level=-7dB",
                ],
                "amp": "2ms 64ms .87 12ms",
                "pitch": mod(0, "expr.crush", 1),
            }
        },
        5.65,
        0,
        ["hp cutoff=34", "lp cutoff=1320"],
        seed=1528,
    )
    track(
        "rotary",
        {
            "synth": {
                "layers": [
                    {"name": "blade", "wave": "saw"},
                    {
                        "wave": "pulse",
                        "sync": "blade",
                        "width": 0.33,
                        "semi": mod(9, "expr.openjaw", 23),
                    },
                    "saw ratio=1.995 level=-5dB",
                ],
                "amp": "2ms 68ms .86 8ms",
                "pitch": mod(0, "expr.crush", 1),
                "filters": [
                    {"kind": "lp", "q": 1.48, "cutoff": mod(651, "expr.openjaw", 2.83)}
                ],
            }
        },
        2.55,
        0,
        ["hp cutoff=102", "lp cutoff=5800"],
        seed=1529,
    )
    track(
        "shavings",
        {
            "synth": {
                "layers": [
                    {
                        "type": "auxperc",
                        "auxperc": {
                            "kind": "cabasa",
                            "bright": 0.69,
                            "decay": "0.64s",
                            "scrape": mod(0.09, "expr.scuff", 0.85),
                        },
                    }
                ],
                "amp": "17ms 0 1 14ms",
            }
        },
        6.8,
        -0.12,
        ["hp cutoff=720", "lp cutoff=5310"],
        seed=1530,
    )
    track(
        "bootheel",
        "metal-kit-phys",
        11.7,
        0,
        ["hp cutoff=36", "lp cutoff=5900"],
        seed=1531,
    )
    track(
        "slab",
        "metal-kit-punch",
        12.15,
        0,
        ["hp cutoff=141", "lp cutoff=7870"],
        seed=1532,
    )
    for gear_part in tracks:
        lever = {
            "left": -21,
            "right": -21,
            "bass": -18,
            "dragL": -20,
            "dragR": -20,
            "spring": -11,
            "rotor": -21,
            "floor": -16,
            "rail": -19,
            "lead": -24,
            "beam": -24,
            "crash": -7,
            "hat": -3,
            "snare": 7.6,
            "clap": 2.7,
            "steel": 5.2,
            "kick": 4.6,
            "stomp": 3.8,
            "click": 2.4,
        }.get(gear_part["name"])
        if lever is None:
            continue
        delay = (
            1.18
            if gear_part["name"]
            in (
                "left",
                "right",
                "dragL",
                "dragR",
                "spring",
                "rotor",
                "floor",
                "rail",
                "crash",
            )
            else 0
        )
        gear_part.setdefault("auto", {})["handbrake"] = {
            "points": [
                ["0b", 0],
                [f"{351.93 + delay:g}b", 0],
                [f"{352 + delay:g}b", 1],
                ["359.84b", 1],
                ["359.99b", 0],
            ]
        }
        gear_part.setdefault("fx", []).append(
            {"type": "gain", "gain": mod("0dB", "auto.handbrake", lever)}
        )
    for offset, side in enumerate(("tuskL", "tuskR")):
        track(
            side,
            {
                "extends": "m8-gojira layers.0.pick=.135 layers.0.pickup=.183 layers.0.scrape=.19 layers.0.click=.31 fx.0.gain=.8 fx.0.sag=.22 fx.0.presence=.6 fx.1.blend="
                + str((0.19, 0.86)[offset]),
                "synth": {"amp": "1ms 0 1 13ms", "pitch": mod(0, "expr.skid", 1)},
            },
            15.8 + offset * 0.31,
            (-0.97, 0.95)[offset],
            [
                "hp cutoff=68",
                "filter kind=peak cutoff=349 q=.82 gain=-4dB",
                "lp cutoff=7360",
            ],
            seed=1542 + offset,
        )
    track(
        "axle",
        {
            "synth": {
                "layers": [
                    "sine",
                    "tri ratio=2.002 level=-1dB",
                    "saw ratio=1.006 level=-6dB",
                ],
                "amp": "1ms 110ms .79 11ms",
                "pitch": mod(0, "expr.skid", 1),
            }
        },
        5.5,
        0,
        ["hp cutoff=35", "lp cutoff=1230"],
        seed=1544,
    )
    track(
        "pitchfork",
        {
            "synth": {
                "layers": [
                    {"wave": "saw", "name": "pole"},
                    {
                        "wave": "saw",
                        "sync": "pole",
                        "semi": mod(3, "expr.arcflash", 22),
                    },
                    "pulse width=.23 ratio=2.008 level=-6dB",
                ],
                "amp": "2ms 92ms .81 9ms",
                "pitch": mod(0, "expr.skid", 1),
                "filters": [
                    {"kind": "lp", "cutoff": mod(647, "expr.arcflash", 2.52), "q": 1.31}
                ],
            }
        },
        4.5,
        0.07,
        [
            "hp cutoff=103",
            "distbox kind=guvnor gain=.42 tone=.63 tight=.75 mix=.61",
            "lp cutoff=5960",
        ],
        seed=1545,
    )
    track(
        "zipline",
        {
            "extends": "m8-clean-2 layers.0.pick=.167 layers.0.pickup=.155 fx.0.mix=.05 fx.1.mix=0 fx.2.mix=.015",
            "synth": {"amp": "1ms 0 1 7ms", "pitch": mod(0, "expr.skid", 1)},
        },
        13.6,
        -0.16,
        [
            "hp cutoff=156",
            "distbox kind=guvnor gain=.4 tone=.61 tight=.6 mix=.63",
            "lp cutoff=5420",
        ],
        seed=1546,
    )
    track(
        "hubcap",
        "metal-kit-phys",
        10.6,
        0,
        ["hp cutoff=33", "lp cutoff=6300"],
        seed=1547,
    )
    track(
        "clutch",
        "metal-kit-punch",
        13.3,
        0,
        ["hp cutoff=128", "lp cutoff=7820"],
        seed=1548,
    )
    for name, source in (
        ("wormL", "crusherL"),
        ("wormR", "crusherR"),
        ("stator", "piston"),
        ("detent", "rotary"),
        ("bootL", "crusherL"),
        ("bootR", "crusherR"),
        ("pawl", "piston"),
        ("throat", "rotary"),
    ):
        rig = next(t for t in tracks if t["name"] == source)
        if name in ("bootL", "bootR"):
            rig = {
                **rig,
                "gain": "13.9dB" if name == "bootL" else "13.6dB",
                "fx": [
                    "hp cutoff=58",
                    "filter kind=peak cutoff=285 q=.8 gain=1dB",
                    "lp cutoff=4660",
                ],
            }
        if name == "throat":
            rig = {
                **rig,
                "gain": "6.2dB",
                "fx": [
                    "hp cutoff=69",
                    "distbox kind=guvnor gain=.71 tone=.41 tight=.56 mix=.85",
                    "lp cutoff=4360",
                ],
            }
        tracks.append({**rig, "name": name, "score": score(lanes.pop(name), end)})
    for rig in tracks:
        drop = {"gear": -64, "bark": -64, "sole": -64, "lead": -4.5}.get(rig["name"])
        if drop is None:
            continue
        rig["auto"] = {
            **rig.get("auto", {}),
            "drawstop": {
                "points": [
                    ["0b", 0],
                    ["263.96b", 0],
                    ["264b", 1],
                    ["277.98b", 1],
                    ["278b", 0],
                ]
            },
        }
        rig["fx"] = [
            *rig.get("fx", []),
            {"type": "gain", "gain": mod("0dB", "auto.drawstop", drop)},
        ]
    # Close the old stacks after the amps, never stop their clocks.
    for tr in tracks:
        tag = tr["name"]
        if tag in ("clutchL", "clutchR", "elbow"):
            tr["gain"] = {"clutchL": "16.1dB", "clutchR": "16.4dB", "elbow": "9.5dB"}[
                tag
            ]
            tr["fx"] = [
                "hp cutoff=75",
                "distbox kind=guvnor gain=.52 tone=.52 tight=.47 mix=.36",
                "filter kind=peak cutoff=260 q=.86 gain=3.7dB",
                "lp cutoff=4930",
            ]
        if tag == "crank":
            tr["gain"] = "3.8dB"
            tr["fx"] = [
                "hp cutoff=77",
                "distbox kind=shredmaster gain=.82 tone=.52 tight=.59 mid=.74 mix=.73",
                "lp cutoff=4270",
            ]
        if tag in ("left", "right", "bass", "rotor", "floor", "dragL", "dragR", "rail"):
            depth = -7 if tag in ("dragL", "dragR") else -54
        elif tag in ("beam", "lead"):
            depth = -0.9 if tag == "lead" else -2.5
        else:
            continue
        tr["auto"] = {
            **tr.get("auto", {}),
            "deadlift": {
                "points": [
                    ["0b", 0],
                    ["281.96b", 0],
                    ["282b", 1],
                    ["299.94b", 1],
                    ["299.99b", 0],
                ]
            },
        }
        tr["fx"] = [
            *tr.get("fx", []),
            {"type": "gain", "gain": mod("0dB", "auto.deadlift", depth)},
        ]
    assert not lanes
    return {
        "meta": {
            "album": "Rated for Violence",
            "artist": "chirpers",
            "track": 6,
            "year": 2026,
            "title": "Minefield Disco",
        },
        "tempo": TEMPO,
        "tail": "4s",
        "event_stable": True,
        "ceiling": "-1.1dB",
        "about": "Jump an octave on the offbeat. Let the bass fall back down through the dead pick. Keep dancing when the feet go missing.",
        "buses": {
            "drums": {
                "fx": [
                    "hp cutoff=27",
                    "compressor threshold=-17dB ratio=2.5 attack=16ms release=78ms makeup=2dB",
                    "filter kind=peak cutoff=260 q=1 gain=-1.7dB",
                ]
            }
        },
        "master": {
            "auto": {
                "sticking": {"points": sticking},
                "lurch": {"points": lurch},
                "thirds": {"points": thirds},
                "launch": {"points": launch},
                "hardstop": {"points": hardstop},
                "tapping": {"points": tapping},
                "vault": {"points": vault},
                "step": {"points": step},
                "rush": {"points": strokes},
                "climb": {"points": notches},
                "gate": {"points": gate},
                "cut": {"points": cut},
                "mass": {
                    "points": [
                        ["0b", 0],
                        ["4b", 0],
                        ["4.25b", 1],
                        ["191.75b", 1],
                        ["192b", 0],
                        ["223.9b", 0],
                        ["224b", 1],
                        ["367.9b", 1],
                        ["368b", 0],
                        ["375.91b", 0],
                        ["376b", 1],
                        ["383.9b", 1],
                        ["384b", 0.33],
                        ["399.9b", 0.33],
                        ["400b", 1],
                        ["431.75b", 1],
                        ["432b", 0],
                    ]
                },
                "lights": {
                    "points": [
                        ["0b", 0],
                        ["96b", 0],
                        ["96.125b", 0.76],
                        ["111.875b", 0.76],
                        ["112b", 1],
                        ["127.75b", 1],
                        ["128b", 0],
                    ]
                },
                "sprint": {"points": sprint},
                "kill": {
                    "points": [
                        ["0b", 0],
                        ["191.46b", 0],
                        ["191.57b", 1],
                        ["191.991b", 1],
                        ["192b", 0],
                    ]
                },
                "handoff": {
                    "points": [
                        ["0b", 0],
                        ["180b", 0],
                        ["180.5b", 1],
                        ["187.75b", 1],
                        ["188b", 0],
                    ]
                },
                "jump": {
                    "points": [
                        ["0b", 0],
                        ["399.75b", 0],
                        ["400b", 1],
                        ["415.5b", 1],
                        ["416b", 0.84],
                        ["429b", 0.84],
                        ["432b", 0],
                    ]
                },
            },
            "fx": [
                "hp cutoff=28",
                "filter kind=peak cutoff=355 q=1 gain=-3.5dB",
                "compressor threshold=-14dB ratio=1.8 attack=19ms release=105ms makeup=2dB",
                "filter kind=highshelf cutoff=4200 gain=1.65dB",
                {
                    "type": "filter",
                    "kind": "lowshelf",
                    "cutoff": 127,
                    "gain": mod("0dB", "auto.mass", 2.3),
                },
                {
                    "type": "filter",
                    "kind": "highshelf",
                    "cutoff": 1400,
                    "gain": mod("0dB", "auto.mass", -2.7),
                },
                "gain gain=7.5dB",
                "limiter ceiling=-1.3dB release=116ms",
                {"type": "gain", "gain": mod("0dB", "auto.gate", -4.7)},
                {"type": "gain", "gain": mod("0dB", "auto.cut", -5.1)},
                {"type": "gain", "gain": mod("0dB", "auto.step", -3.3)},
                {"type": "gain", "gain": mod("0dB", "auto.rush", -5.4)},
                {"type": "gain", "gain": mod("0dB", "auto.climb", -5.9)},
                {"type": "gain", "gain": mod("0dB", "auto.jump", 1.42)},
                {"type": "gain", "gain": mod("0dB", "auto.lights", 1.98)},
                {"type": "gain", "gain": mod("0dB", "auto.handoff", 0.52)},
                {"type": "gain", "gain": mod("0dB", "auto.sprint", -5.8)},
                {"type": "gain", "gain": mod("0dB", "auto.sticking", -5.1)},
                {"type": "gain", "gain": mod("0dB", "auto.lurch", -5.1)},
                {"type": "gain", "gain": mod("0dB", "auto.thirds", -5.4)},
                {"type": "gain", "gain": mod("0dB", "auto.launch", 2.68)},
                {"type": "gain", "gain": mod("0dB", "auto.hardstop", -5.81)},
                {"type": "gain", "gain": mod("0dB", "auto.tapping", -5.5)},
                {"type": "gain", "gain": mod("0dB", "auto.vault", -5.49)},
                {"type": "gain", "gain": mod("0dB", "auto.kill", -35)},
            ],
        },
        "tracks": tracks,
    }


if __name__ == "__main__":
    path = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).resolve().parents[3] / "songs/chirpers17-t6.yaml"
    )
    path.write_text(json.dumps(build(), indent=2) + "\n")
