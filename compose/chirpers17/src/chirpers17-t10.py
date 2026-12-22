"""The Last Machine. A Thousand Teeth falls into the empty octave."""

import copy
import itertools
import json
import sys
from collections import defaultdict
from pathlib import Path

TEMPO = 144
STEP = 12
BAR = 16 * STEP
FORM = [
    ("catch", 8),
    ("piston", 12),
    ("anvil", 8),
    ("crown", 12),
    ("stall", 8),
    ("floor", 12),
    ("crush", 8),
    ("socket", 12),
    ("signal", 8),
    ("return", 16),
    ("crownfall", 8),
    ("shear", 12),
    ("end", 8),
]
# A Thousand Teeth: same six gaps; turn the pitches backwards and open the octave.
TEETH = (0, 3, 6, 8, 10, 13)
REVERSE = (28, 29, 36, 30, 29, 41)
NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]


def pitch(n):
    return NAMES[n % 12] + str(n // 12 - 1)


def spell(events, end):
    out = []
    pos = 0
    for start, key, length, velocity, art in sorted(events):
        assert pos <= start < start + length <= end, (pos, start, key, length)
        if start > pos:
            out.append(f"R/{(start - pos) / 48:.9f}b")
        out.append(f"{key}/{length / 48:.9f}b@{velocity:.3f}" + art)
        pos = start + length
    if pos < end:
        out.append(f"R/{(end - pos) / 48:.9f}b")
    return " ".join(out)


def arrange():
    parts = defaultdict(list)
    bar = 0
    for section, bars in FORM:
        for b in range(bars):

            def hit(
                who,
                slot,
                key,
                length,
                v=0.96,
                art="",
                lag=0,
                origin=bar * BAR,
                section=section,
                b=b,
            ):
                start = round(slot * STEP) + lag
                assert 0 <= start < start + length <= BAR, (
                    section,
                    b,
                    who,
                    slot,
                    length,
                )
                parts[who].append(
                    (
                        origin + start,
                        pitch(key) if isinstance(key, int) else key,
                        length,
                        v,
                        art,
                    )
                )

            def chug(
                slot,
                n,
                length,
                palm=0.72,
                slide=".52>.06>0>-.19",
                chord=False,
                hand=0,
                b=b,
                bass=None,
            ):
                for j, name in enumerate(("viceL", "viceR")):
                    if hand and hand != j + 1:
                        continue
                    key = pitch(n) + ("," + pitch(n + 7) if chord and j else "")
                    hit(
                        name,
                        slot,
                        key,
                        length - j,
                        0.98 - 0.036 * j,
                        f"^pm={palm}^up={(int(slot) + j + b) % 2}^bend={slide}",
                        j,
                    )
                hit(
                    "axle",
                    slot,
                    n if bass is None else bass,
                    min(26, length),
                    0.94,
                    "^bend="
                    + (slide if bass is None else "4.55>4.13>4>3.8>1.96>0>-.06>0>-.15"),
                )

            def saw(
                slot, n, length, bend=".44>0>-.24", drive=".19>.83>.96>.32", v=0.92
            ):
                hit("ripcord", slot, n, length, v, "^bend=" + bend + "^tear=" + drive)

            def pop(slot, n, high=False, lane="spring"):
                hit(
                    lane,
                    slot,
                    n,
                    9 if high else 10,
                    0.96,
                    "^pop=.98>.79>.1^bend=.96>.06>0"
                    if high
                    else "^pop=.23>.07^bend=.16>0",
                    int(high),
                )

            def grind(slot, n, width, sweep="0>.13>-.17>-1.04", metal=".14>.67>.89>.4"):
                hit("wreck", slot, n, width, 0.96, "^bend=" + sweep + "^bite=" + metal)

            kicks = set()
            snares = [8]
            hats = range(0, 16, 2)
            phase = b % 4
            final = b == bars - 1

            def toll(slot, n, w=15):
                hit("clapper", slot, n, w, 0.84)

            def howl(slot, n, w, bend="-.31>.04>0>.07>-.21", v=0.88):
                hit(
                    "halo",
                    slot,
                    n,
                    w,
                    v,
                    "^bend=" + bend + "^arc=.15>.67>.95>.74>.46>.23",
                )

            def shove(slot, n, w, step=".55>.13>0>-.3", hand=0, kicks=kicks, bass=None):
                chug(
                    slot,
                    n,
                    w,
                    0.18 if w >= 16 else 0.81,
                    step,
                    w >= 16,
                    hand,
                    bass=bass,
                )
                kicks.add(slot)

            def cloud(n, w=160):
                hit(
                    "choir",
                    0,
                    ",".join(pitch(k) for k in n),
                    w,
                    0.78,
                    "^bend=0>.06>0>-.11",
                )

            def roll(slots):
                for j, s in enumerate(slots):
                    hit(
                        "tubs",
                        s,
                        ("t1", "t2", "t2", "ft")[min(3, j)],
                        9,
                        0.84 + 0.04 * min(3, j),
                    )

            if section == "catch":
                throw = b % 4 == 3
                broad = b % 4 == 2
                for i, (slot, n) in enumerate(zip(TEETH, REVERSE, strict=True)):
                    if broad and i in (1, 4, 5):
                        continue
                    if throw and i >= 4:
                        break
                    if b % 4 == 1 and i == 2:
                        n = 35
                    length = (9, 17, 8, 11, 8, 12)[i]
                    if b == 4 and i == 0:
                        length = 5
                    if broad and not i:
                        length = 54
                    if broad and i == 3:
                        length = 30
                    chug(
                        slot,
                        n,
                        length,
                        0.1 if length > 23 else 0.24 if i % 2 else 0.86,
                        ".63>.05>0>-.32" if i != 5 else ".3>0>-.19>-3.8>-5",
                        i in (1, 3),
                        2 if i == 4 and b % 2 else 0,
                    )
                    kicks.add(slot)
                if broad:
                    grind(
                        0,
                        28,
                        56,
                        "0>.12>.32>.18>-.32>-1.82>-4.9",
                        ".13>.47>.89>.17>.97>.49>.11",
                    )
                    grind(8, 30, 31, ".46>0>-.19>-1>-3.7>-6")
                    saw(12, 54, 17, "0>-.36>-11.7>-12")
                    kicks.add(12)
                    hats = [0, 4, 6, 8, 12]
                else:
                    saw(1, 54, 18 if b % 2 == 0 else 12, "0>-.25>-4.7>-11.96>-12.13")
                    if b % 2 == 0:
                        saw(7, 48, 8)
                    grind(3, 29, 19, "0>0>-.16>-.51")
                    grind(8, 30, 14)
                if throw:
                    pop(10, 35)
                    pop(13, 47, True)
                    saw(14, 30, 17, "10.31>6.92>2.41>0>-.16")
                    kicks.add(14)
                elif not broad:
                    saw(11, 47, 8)
                    if b % 2 == 0:
                        saw(14, 41, 12, "0>-.12>-.97>-1.1")
                    kicks.add(12)
                if b >= 4:
                    snares = [4, 12]
                if b >= 5:
                    # The last 6/8 bar of Descent runs downhill. Pull the
                    # same five blows apart here: exactly 15,24,33,42 ticks.
                    # Mirror G Bb A G D about the space between G and D.
                    def answer(voice, notes, b=b):
                        for pos, key, width, arc, v in notes:
                            assert (b - 5) * 16 <= pos < (b - 4) * 16
                            if voice == "reed":
                                color = (
                                    "^air=.85>.49>.13>.56>.3"
                                    if pos == 46
                                    else "^air=.96>1>.88>.43>.28>.69"
                                    if 19 <= pos < 32
                                    else "^air=.17>.83>.98>.37>.73>.21"
                                )
                            else:
                                color = f"^pm={0.69 if width < 13 else 0.18}^up={int(pos) % 2}"
                            hit(voice, pos % 16, key, width, v, color + "^bend=" + arc)

                    if b == 5:
                        answer(
                            "reed",
                            (
                                (0, 55, 23, "-.52>.06>0>-.08", 0.98),
                                (4, 58, 11, "-.52>.06>0>-.08", 0.98),
                                (8, 57, 14, "-.52>.06>0>-.08", 0.95),
                                (12, 55, 5, "-.52>.06>0>-.08", 0.93),
                            ),
                        )
                        answer(
                            "poacher",
                            (
                                (3, 62, 9, ".4>0>-.13", 0.92),
                                (4.25, 59, 7, "-.3>0>.08", 0.94),
                                (6.25, 60, 11, ".17>0>-.16", 0.91),
                                (9, 62, 7, ".51>.06>0>.07", 0.93),
                                (12.5, 67, 15, ".1>0>.14>0>-.13>-3.8>-5.04>-5", 0.96),
                                (15, 49, 7, ".21>0", 0.82),
                            ),
                        )
                    elif b == 6:
                        # D changes sides. Let the pipe take the stretched
                        # clock up an octave; the pick keeps the quarters.
                        answer(
                            "poacher",
                            (
                                (16, 50, 16, ".19>.07>0>-.24", 0.97),
                                (20, 55, 15, "-.5>0>.06", 0.94),
                                (24, 58, 18, ".35>.14>0>-.15", 0.95),
                                (28, 57, 15, ".26>0>.08>-.16", 0.97),
                                (31, 49, 7, "-1.13>-.18>0", 0.82),
                            ),
                        )
                        answer(
                            "reed",
                            (
                                (19, 67, 11, "-.34>0>.06", 0.99),
                                (20.25, 70, 9, ".42>0>-.21", 0.92),
                                (22.25, 69, 10, ".27>0>-.14", 0.92),
                                (25, 67, 13, ".11>0>-.12>-.23", 0.93),
                                (28.5, 62, 15, "-.18>0>.13>0>-.06>2.9>4.98>5", 0.98),
                            ),
                        )
                    else:
                        # Snap the slow hand into sixteenths. Pull the
                        # high D to F# and let the last low slide through.
                        answer(
                            "poacher",
                            (
                                (32, 55, 12, ".31>0>-.13", 0.94),
                                (33.5, 43, 7, "-.62>0>-.18", 0.89),
                                (37, 49, 9, ".11>0>-.15", 0.92),
                                (38, 55, 7, ".19>0", 0.93),
                                (39, 58, 7, ".13>0", 0.92),
                                (40, 57, 6, "-.18>0", 0.93),
                                (41, 55, 7, ".19>0", 0.91),
                                (42, 50, 10, ".23>0>.17", 0.96),
                                (46, 54, 7, "-.52>0>.02", 0.92),
                            ),
                        )
                        answer(
                            "reed",
                            (
                                (32, 67, 9, "-.25>0>-.13", 0.92),
                                (36, 62, 20, "-.5>0>-.11>-.17>-1.1", 0.95),
                                (38, 61, 8, ".11>0>-.25>-1.91>-2", 0.97),
                                (39, 59, 8, ".13>0>-.08", 0.95),
                                (40, 57, 8, "0>.11>-.1>-.8>-1", 0.9),
                                (42, 56, 10, ".2>0>-.13>-1.9>-2", 0.91),
                                (46, 54, 8, "-.52>.06>0>-.08", 0.93),
                            ),
                        )
                if b % 4 == 0:
                    hit("plate", 0, "c", 20, 0.93)
            elif section == "piston":
                # The old six attacks rub against a boot on all four beats.
                snares = [4, 12]
                kicks.update((0, 4, 8, 12))
                notes = (
                    35,
                    47 if b % 2 else 35,
                    38,
                    37,
                    30 if b % 2 else 35,
                    33 if b % 2 else 42,
                )
                for j, (slot, n) in enumerate(
                    zip((0, 3, 6, 9, 12, 15), notes, strict=True)
                ):
                    # Keep the thumb under the transfer, and the octave
                    # divider in step when the low line returns at Stall.
                    if final and j >= 4:
                        break
                    pop(slot, n, j in (1, 5))
                    if b < 2 and j in ((0, 2, 3) if phase % 2 == 0 else (1, 4)):
                        shove(
                            slot, n - 12 if n >= 41 else n, 9, hand=1 if j == 2 else 0
                        )

                def bell(s, n, w=10, arc=".11>0>-.14", v=0.89):
                    hit(
                        "bleeder",
                        s,
                        n,
                        w,
                        v,
                        "^bend=" + arc + "^edge=.24>.8>.97>.42>.19",
                        1,
                    )

                def skin(s, n, w=12, drum=None):
                    hit("head", s, n, w, 0.97, "^bend=7>1.4>.18>0>-.2")
                    if drum:
                        hit("tubs", s, drum, 8, 0.83, lag=1)

                # Take 03's E G# A G# at much lower speed. At the
                # octave the pulse trails the pick by three ticks.
                # On the way back it gets there first. The drum
                # takes the opening B C away from both of them.
                def drive(s, n, w=8, v=0.96, up=0, arc=".21>0>-.09"):
                    hit(
                        "mandrel",
                        s,
                        n,
                        w,
                        v,
                        f"^pm={0.15 if w > 9 else 0.64}^up={up}^bend={arc}",
                    )

                def rebound(s, n, w=8, lag=0, v=0.94, arc=".1>0>-.07"):
                    hit(
                        "recoil",
                        s,
                        n,
                        w,
                        v,
                        "^bend=" + arc + "^coil=.14>.94>.31>.77>.17",
                        lag,
                    )

                if b == 0:
                    drive(2, 52, 9)
                    drive(4, 56, 9, up=1)
                    drive(6.25, 69, 5, v=0.91, arc="-.09>.13>0>-.14")
                    rebound(6.25, 57, 4, 3, 0.84)
                    rebound(9.5, 56, 14, v=1.0, arc=".12>0>-.4>-3.9")
                elif b == 1:
                    rebound(2, 52, 9)
                    rebound(4, 56, 8)
                    rebound(7, 69, 8)
                    drive(7.25, 45, 7, up=1)
                    drive(10, 44, 9)
                elif b in (2, 3):
                    # B C on the heads, B F# on the string and motor.
                    if b == 2:
                        drive(7, 47, 9)
                        rebound(9, 54, 12, arc="0>.18>0>-.5>-1")
                    else:
                        rebound(7, 47, 9)
                        drive(9, 42, 12, up=1, arc=".07>0>-.16>-.99")
                elif b == 4:
                    rebound(7, 59, 9)
                    drive(8, 48, 9)
                    rebound(9, 59, 7)
                    drive(10.5, 42, 10, arc="0>0>-.13>-1")
                elif b == 5:
                    drive(4 + 2 / 3, 47, 8)
                    rebound(5 + 2 / 3, 60, 7)
                    drive(10, 47, 5, up=1)
                    rebound(10.5, 54, 5, arc="0>-.21>-1")
                elif b == 6:
                    # The two rack toms stand in for B C. A whole
                    # empty beat in the new hands before the fall.
                    rebound(9, 59, 8)
                    drive(10.5, 42, 11, arc=".13>0>-.56>-1")
                if b == 0:
                    saw(4, 30, 11, ".3>0>-.3")
                    saw(10, 42, 11, "0>-.21>-3>-7.06")
                    grind(12, 29, 22)
                elif b == 1:
                    grind(0, 35, 29)
                    saw(6, 38, 10)
                    saw(9, 37, 10)
                    skin(13, 41, 9, "t1")
                    skin(14, 35, 9, "ft")
                elif b in (2, 3):
                    # 01 sends B C and a far F. Make the kick sing the
                    # first two. The tom steals the last one.
                    snares = [8]
                    kicks.discard(12)
                    kicks.add(5)
                    shove(0, 29, 33, "0>0>.11>1.33>5.98>6", hand=1 if b == 2 else 2)
                    grind(0, 29, 24)
                    skin(4, 47, 9)
                    skin(5, 48, 10)
                    bell(4, 47, 8)
                    bell(5, 48, 9)
                    shove(7, 36, 8, hand=2 if b == 2 else 0)
                    shove(9, 35, 9, hand=2)
                    skin(11, 41, 17, "t1")
                    bell(11, 65, 18)
                    if b == 2:
                        saw(13, 35, 29, "0>0>-.17>-6")
                    else:
                        shove(13, 30, 6)
                        shove(15, 29, 9)
                        bell(14, 71, 8)
                elif b in (4, 5, 6):
                    # Offset one player by a triplet on each return. The
                    # thumb keeps walking in threes below it.
                    lag = (b - 4) * 2 / 3
                    shove(0, 35, 16, hand=1 + b % 2)
                    shove(3, 35, 6)
                    if b == 4:
                        shove(6, 38, 9, hand=1)
                    if b != 6:
                        shove(9, 37, 8, hand=2)
                    shove(12, 29, 9)
                    grind(12, 29, 11)
                    if b == 4:
                        skin(4, 47, 9)
                        skin(5, 48, 9)
                        bell(10.5, 65, 8, "0>.1>.3>5.93")
                    elif b == 5:
                        skin(6 + lag, 47, 8, "t2")
                        skin(9 + lag, 48, 8)
                        bell(11, 53, 9, "0>-.2>-6")
                    else:
                        skin(4, 47, 8, "t1")
                        skin(4 + lag, 48, 9, "t2")
                        skin(4 + 2 * lag, 53, 9, "ft")
                        bell(8, 53, 18, "12>11.84>6>.4>0>-.08")
                        hats = [0, 2, 4, 8, 12]
                    skin(13.5 + lag, 41, 10, "ft")
                    saw(1, 41, 17, "0>0>-.61>-6")
                elif b == 7:
                    # A bare rim, high F and a single kick before B.
                    hats = [0, 2, 6, 8]
                    snares = []
                    kicks.clear()
                    kicks.update((0, 3, 4, 5, 13))
                    grind(0, 35, 22)
                    shove(0, 35, 16)
                    shove(3, 35, 8)
                    bell(4, 59, 8)
                    bell(5, 60, 8)
                    hit("rim", 8, "s", 12, 0.91, lag=1)
                    bell(12, 77, 7, v=0.77)
                    bell(14 + 7 / 12, 83, 10, "0>-.3>-4>-12", v=0.8)
                else:
                    # 01 cuts the picks loose and hands their spacing to
                    # the solenoid. Here the machinery lets go instead.
                    # The F it cannot finish starts 09's six at quadruple speed.
                    restart = (0, 2, 5, 10)
                    if b < 11:
                        hats = range(1, 16, 2) if b == 10 else [2, 5, 7, 9, 11, 13, 15]
                        for s, n in zip(TEETH, (29, 35, 36, 41, 35, 29), strict=True):
                            shove(
                                s,
                                n,
                                10 if s else (9 if b < 10 else 18),
                                hand=(1 + b % 2 if s in (3, 8) else 0),
                            )
                        grind(0, 29, 8 if b < 10 else 23)
                        saw(6, 41, 22, "0>.23>4.97>6")
                        toll(11, 59 if phase < 2 else 64)
                    if b == 8:
                        # Wind the pulse down through the high F to B.
                        for i, s in enumerate(restart):
                            rebound(
                                s,
                                (65, 65, 66, 65)[i],
                                (10, 6, 9, 14)[i],
                                arc="0>.14>0>-.3" if i < 3 else "0>0>-.51>-4.8>-6",
                            )
                        bell(12.75, 59, 10)
                    elif b == 9:
                        # The pick steals attacks from the pulse one by one.
                        drive(0, 53, 8)
                        rebound(2, 53, 6)
                        drive(5, 54, 9, up=1, arc="0>.14>0>5.03>5")
                        rebound(10, 53, 19, arc="0>-.1>-6")
                        bell(13, 47, 9)
                    elif b == 10:
                        # Keep 01's right octave on F against the rising G flat.
                        for s, n, w in zip(
                            restart[:3], (53, 48, 53), (9, 6, 16), strict=True
                        ):
                            rebound(s, n, w)
                        skin(1, 41, 9, "t1")
                        skin(2, 35, 9, "ft")
                        bell(8, 41, 14)
                        bell(14.5, 35, 12, "0>-.1>-1>-6")
                    else:
                        # No oscillator doubling the pick. The last lift
                        # imitates the solenoid: up a fourth, let it snap back.
                        kicks.clear()
                        kicks.update((0, 4, 5, 8, 12))
                        hats = [0, 2, 4, 6, 8]
                        snares = [8]
                        drive(0, 41, 8, arc=".58>0>.11>0")
                        drive(2, 41, 5, up=1)
                        drive(5, 42, 10, arc="0>0>4.96>5.08>-.14")
                        shove(6, 36, 16)
                        kicks.add(10)
                        for j, (s, key) in enumerate(
                            zip(TEETH, (41, 41, 42, 48, 41, 40), strict=True)
                        ):
                            rebound(
                                10 + s / 4,
                                key + 24,
                                (5, 6, 4, 5, 6, 6)[j],
                                v=0.79 if not j else 0.96,
                                arc=".21>0>-.14",
                            )
                        roll([10, 11, 13, 14])
                        skin(11, 41, 15)
                        skin(14, 35, 13)

            elif section == "anvil":
                # The wheel from Nothing Turns climbs out of the grip.
                # Break the octave into two half-turns. The second steals
                # B C F from the pulse on the first track.
                up = "0>-.1>.06>.81>4.98>7.14>11.89>12"
                down = "12>11.98>11.85>8.36>4.91>.37>0>-.13"

                def arc(s, n, w, bend, v=0.94):
                    hit(
                        "cam",
                        s,
                        n,
                        w,
                        v,
                        "^bend=" + bend + "^force=.23>.93>.58>.18>.82>.19",
                        2,
                    )

                def wheel(n, bend, w, hand, s=0):
                    shove(s, n, w, bend, hand)
                    hit(
                        "catcher",
                        s,
                        n + 7,
                        w - 3,
                        0.93,
                        "^bend=" + bend + "^pm=.15^up=1",
                        2,
                    )

                def spur(s, n, w=10, bend=".07>0>-.17"):
                    hit("pawl", s, n, w, 0.93, "^bend=" + bend + "^pm=.74^up=0", 1)

                # The fifth stops short: catch 05's Bb, drop eleven
                # semitones to B. Two long moves, then four cuts.
                def temper(s, n, w, bend=".13>0>-.16", v=0.94):
                    hit(
                        "quench",
                        s,
                        n,
                        w,
                        v,
                        "^bend="
                        + bend
                        + f"^pm={0.18 if w >= 14 else 0.73}^up={int(s) % 2}",
                        1,
                    )

                def haul(s, n, w, bend, pressure=".08>.94>.1>.86>.24>.97>.13", v=0.93):
                    hit("press", s, n, w, v, "^bend=" + bend + "^thrust=" + pressure)

                lift = "0>-.17>.14>.44>3.71>4.94>5.18>5"
                plunge = "0>-.04>-.15>-3.8>-9.5>-10.92>-11>-11.15"
                if b == 0:
                    temper(0, 53, 34, lift)
                    haul(3, 46, 22, plunge, ".04>.08>.6>1>.7>.08")
                    temper(6, 47, 12, v=0.99)
                    temper(8, 48, 7)
                    temper(10, 53, 11)
                    temper(13, 52, 17, "0>0>-.22>-5>-12")
                elif b == 1:
                    haul(0, 41, 33, lift)
                    temper(4, 58, 10, plunge)
                    for s, n in zip(TEETH[2:], (35, 36, 41, 40), strict=True):
                        haul(s, n, 10, ".22>0>-.12", ".06>.91>.36>.09")
                elif b == 2:
                    temper(0, 53, 26, lift)
                    haul(8 / 3, 46, 22, plunge, ".07>.18>.08>.11>.19>.96>.51")
                    for j, (s, n) in enumerate(
                        zip((16 / 3, 8, 32 / 3, 40 / 3), (47, 48, 53, 52), strict=True)
                    ):
                        if j % 2:
                            haul(
                                s,
                                n - 12,
                                7 if j == 3 else 13,
                                ".51>0>-.19",
                                v=0.46 if j == 3 else 0.52,
                            )
                        else:
                            temper(s, n, 10)
                elif b == 3:
                    # Catch Pawl's B, carry across two teeth and stop
                    # before the snare. Leave the roll to the thumb.
                    haul(
                        1.875,
                        35,
                        56,
                        "0>.1>1>1>6.88>7>7>1.1>0",
                        ".03>.94>.58>.17>.11>.03>.03>1>.53>.04",
                        0.75,
                    )
                elif b in (4, 5, 6):
                    # Turn 03's corner backwards. The third step goes
                    # down, not up. Put the snare where the scrape was
                    # and give the scrape the old backbeat.
                    for j, (s, n) in enumerate(
                        zip((0, 3, 6), (42, 42, 41), strict=True)
                    ):
                        if (b + j) % 2:
                            haul(s, n, (18, 9, 12)[j], ".6>0>-.2", ".04>.83>.32>.19")
                        else:
                            temper(s, n, (18, 9, 12)[j])
                    if b == 4:
                        temper(12, 54, 17, "0>-.1>.3>1>4>7")
                    elif b == 5:
                        # A single wire in the gap answers the ghost.
                        spur(10.083333, 54, 4)
                        temper(12, 54, 16, "7>7>4>1>0>-2")
                    else:
                        # The missing F from Restart beats the pick
                        # to the mark. The press overruns the octave.
                        temper(10, 53, 10)
                        temper(13, 53, 17, lift)
                        haul(
                            12,
                            42,
                            29,
                            "-1>0>1>4>7>7>11>12",
                            ".42>.82>.06>.02>.14>.99>.69>.21",
                            0.76,
                        )
                # A C B E on the iron. Let the B steal the next beat,
                # then drop the last E.
                for s, n in zip((0, 4, 8, 12), (57, 60, 59, 64), strict=True):
                    if final and s >= 12:
                        break
                    toll(7.5 if s == 8 and b in (4, 5, 6) else s, n, 18)
                if b in (0, 1):
                    n = 29 if b == 0 else 37
                    wheel(n, lift if not b else down, 34, 1 if not b else 2)
                    grind(0, n, 24)
                    arc(
                        6 if not b else 5.5,
                        41 if not b else 37,
                        10 if not b else 11,
                        down if not b else up,
                        0.73 if not b else 0.94,
                    )
                    shove(8, 30, 9, hand=2 if not b else 1)
                    shove(10, 29, 12)
                    shove(13, 40, 16, "0>-.12>-4>-7>-12")
                    if b == 1:
                        saw(4, 35, 12, "0>0>.4>1.87>5>5")
                        spur(7, 47, 7)
                        spur(10.75, 48, 8)
                        spur(15, 53, 8)
                elif b == 2:
                    # The same bend in triplets with both jaws cutting.
                    wheel(29, "0>0>.21>4.7>6", 27, 1)
                    wheel(35, "0>0>2.5>5.93>6", 11, 2, 8 / 3)
                    shove(16 / 3, 41, 14, "0>-.6>-5>-12")
                    arc(6.5, 35, 10, "12>.7>0>-.18")
                    saw(8, 40, 26, "0>0>-.31>-3.5>-5")
                    shove(8, 28, 10)
                    shove(32 / 3, 29, 9)
                    shove(40 / 3, 30, 19)
                elif b == 3:
                    # Six teeth on the cam alone. The left string
                    # takes the three notes from the pulse in the gaps.
                    for j, (s, n) in enumerate(
                        zip(TEETH, (29, 29, 30, 36, 29, 40), strict=True)
                    ):
                        arc(s, n, 14 if not j else 7, ".5>0>-.33")
                        kicks.add(s)
                    spur(1.75, 47)
                    spur(5, 48)
                    spur(9, 53, 12, "0>0>-.7>-6")
                    roll([11, 12, 14, 15])
                    hats = [0, 4, 8]
                elif b in (4, 5, 6):
                    # The octave starts on alternate hands. Clamp it
                    # shut at the snare; only the last turn breaks out.
                    side = 1 if b != 5 else 2
                    wheel(30, up if b != 5 else down, 16, side)
                    shove(2, 33, 6, hand=3 - side)
                    shove(3, 30, 6, hand=side)
                    shove(6, 29, 9)
                    grind(0, 30, 13)
                    arc(4, 35, 14, "0>.14>5")
                    snares = [4, 7.5, 12] if b == 6 else [4, 7.5]
                    hats = [0, 2, 4, 6, 12, 14]
                    if b == 6:
                        # Let the original last tooth catch the rising press.
                        hats.append(10)
                        shove(10, 29, 9)
                        arc(10, 53, 15, "0>-.11>-1.08>-5>-12")
                        shove(13, 41, 13)
                    else:
                        # The cam picks up the scrape on B and releases on E.
                        arc(11, 35, 5, ".02>0>.11>-.3", 0.61)
                        kicks.add(12)
                        shove(14, 28, 14, hand=3 - side)
                else:
                    for s, n in [(0, 33), (2, 33), (3, 36), (6, 35), (8, 40)]:
                        shove(s, n, 15 if not s else (6 if s == 3 else 9))
                    grind(0, 33, 12)
                    grind(6, 35, 12)
                    howl(9, 71, 55, "0>-.36>-3>-7>-12")
                    hats = [0, 2, 4, 6, 8]
            elif section == "crown":
                # A hand reaching through the long chords. The first
                # line is sung high. The low motor finishes every call.
                root = (28, 36, 33, 29)[phase]
                chord = ((52, 59, 66), (48, 55, 64), (45, 52, 59), (41, 48, 59))[phase]
                lift = b // 4

                def hand(s, n, w, v=0.92):
                    hit("ivory", s, n, w, v, lag=2)

                def low(s, n, w, arc="0>.12>0>-.19"):
                    hit(
                        "throat",
                        s,
                        n,
                        w,
                        0.94,
                        "^bend=" + arc + "^mouth=.1>.33>.83>.97>.54>.13",
                        1,
                    )

                def reach(s, n, w, arc="-.7>.06>0>-.08>0>-.16"):
                    howl(s, n, w, arc, 0.97)

                # One more tooth escapes the chord each bar until
                # the clean player has the whole first pair of threes.
                def cast(j, n, bright, w=11, v=0.94, climb=False, b=b):
                    # A short last tap leaves the break open. Throw
                    # the pulse an eighth late in the answer only.
                    s = TEETH[j]
                    if b == 5 and j == 5:
                        s, w = 12, 7
                    if b == 6 and j == 5:
                        s, w = 15, 7
                    if b in (2, 3) and j == 2:
                        s, w = (6.5, 8) if b == 2 else (6.25, 11)
                    if b >= 8:
                        s = (
                            (0, 4.25, 6, 8, 11 + 1 / 12, 14 + 1 / 6),
                            (0, 3, 7, 8, 10, 13),
                            (0, 4, 6, 8, 11, 13),
                        )[b - 8][j]
                        if j == 5:
                            w = 8 if b == 8 else 9
                    if bright:
                        hit(
                            "corona",
                            s,
                            n,
                            w,
                            v,
                            "^bend="
                            + ("0>0>.17>3.7>7>11.8>12" if climb else ".21>0>-.09")
                            + "^glow=.22>.96>.81>.31>.06",
                            2,
                        )
                    else:
                        # F answers above the cabinets, up an octave like 05.
                        if b == 8 and j == 5:
                            n += 12
                        hit("tine", s, n, w, v, "^bend=.08>0>-.12", 1)

                tunnel = (74, 70, 67, 69, 70, 77)
                throw = (67, 70, 74, 73, 74, 79)
                if b < 6:
                    for j in range(b + 1):
                        cast(j, tunnel[j] - 12, False, 9 if j != b else 15)
                    if b == 5:
                        # The low G is the gate into the next pair.
                        cast(0, 31, True, 34, 0.98, True)
                elif b == 6:
                    for j, n in enumerate(throw):
                        cast(j, n if j >= 3 else n - 12, j >= 3, 13 if j == 5 else 9)
                elif 8 <= b <= 10:
                    # Throw 09's high call at 05's upside-down answer.
                    # On the third pass the last note of each
                    # group changes sides.
                    shapes = ((66, 72, 71, 71, 70, 77), (71, 70, 65, 66, 72, 71), throw)
                    for j, n in enumerate(shapes[b - 8]):
                        bright = ((j < 3), (j >= 3), (j in (0, 1, 5)))[b - 8]
                        cast(
                            j,
                            n if bright else n - 12,
                            bright,
                            19 if j == 5 else (14 if j == 0 else 10),
                        )
                if lift == 0:
                    # One pick through all six teeth. Dive out of F and
                    # catch it again; hold C until the wheel jumps back.
                    teeth = "0>.04>-.81>0>0>.1>1>1>7>7>0>0>-.04>-1>-1"
                    hats = [0, 4, 8, 12]
                    snares = [8]
                    cloud(chord[1:], (110, 91, 77, 65)[phase])
                    if phase in (0, 3):
                        hit(
                            "mandrel",
                            0,
                            65 if phase == 0 else 53,
                            168,
                            0.99,
                            "^pm=.04^up=0^bend=" + teeth,
                        )
                    if phase == 0:
                        # The low motor punches holes on the second and
                        # fourth blows. The pick keeps bending behind it.
                        shove(0, root, 25, hand=2)
                        grind(0, root, 23)
                        for s, n in [(3, 29), (8, 36)]:
                            shove(s, n, 13)
                            low(s, n + 12, 14)
                        shove(6, 30, 7, hand=1)
                        shove(10, 29, 17, hand=2)
                        low(13, 40, 21, "0>.04>-.36>-7>-12")
                        hand(13, 54, 21)
                        hit("plate", 0, "c", 20, 0.91)
                    elif phase == 1:
                        # Trade the long note to the pulse. This time
                        # the string cuts through on one, three and five.
                        hit(
                            "recoil",
                            0,
                            53,
                            168,
                            0.96,
                            "^bend=" + teeth + "^coil=.12>.42>.21>.62>.52>.34>.54>.24",
                        )
                        # Climb towards the two pulls in the next bar.
                        for s, n in [(0, 41), (6, 54), (10, 65)]:
                            hit(
                                "mandrel", s, n, 13, 0.96, "^pm=.17^up=1^bend=.12>0>-.2"
                            )
                        shove(0, root, 34, hand=1)
                        grind(0, root, 26)
                        shove(6, 35, 10, hand=2)
                        shove(8, root, 19)
                        shove(11, root, 10)
                        hand(13.5, 60, 10)
                        hand(14.75, 59, 11)
                    elif phase == 2:
                        # Double Flick an octave up. Bend down to the
                        # two notes its high string pulls sharp.
                        for j, (s, n, w) in enumerate(
                            [
                                (0, 40, 14),
                                (2, 41, 18),
                                (5, 46, 7),
                                (6, 47, 12),
                                (10, 35, 19),
                            ]
                        ):
                            shove(s, n, w, hand=1 + j % 2)
                            if j in (1, 3):
                                hit(
                                    "mandrel",
                                    s,
                                    n + 24,
                                    w,
                                    0.94,
                                    "^pm=.12^up=0^bend=1>1>.86>.11>0>-.04",
                                )
                            else:
                                low(s, n, w)
                        grind(0, 28, 17)
                        # Give the wheel the low B after an open backbeat.
                        hand(13.5, 52, 19)
                    else:
                        # Let the pick through uncut. Finish the fall
                        # on the saw over the whole four-stroke roll.
                        shove(0, root, 34, hand=1)
                        grind(0, root, 27)
                        shove(6, 30, 10, hand=2)
                        low(8, 35, 37)
                        saw(12, 42, 36, "0>.24>-.45>-7.1>-12")
                        roll([12, 13, 14, 15])
                elif lift == 1:
                    # When the cabinets release the sustained chord, let
                    # the clean hand carry the tune in a higher register.
                    hats = [0, 6, 10]
                    snares = [8] if phase in (0, 2) else []
                    if phase != 3:
                        shove(
                            0,
                            root,
                            18 if phase != 2 else 32,
                            hand=0 if phase == 1 else 1,
                        )
                        grind(0, root, 18)
                    if phase == 0:
                        hand(2, 54, 18)
                        hand(4, 60, 17)
                        hand(6, 59, 46)
                        low(8, 30, 43, "0>0>.42>4.84>5")
                        shove(11, 35, 12, hand=2)
                        shove(13, 35, 14, hand=2)
                        reach(12, 71, 33, "-5>-.38>0>.17>0")
                        grind(13, 35, 23, ".07>-.13>-4>-7")
                    elif phase == 1:
                        hand(2, 52, 18)
                        hand(4, 59, 19)
                        hand(6, 60, 37)
                        low(9.5, 36, 23)
                        low(12, 35, 28)
                        shove(8, 36, 11, hand=2)
                        hit("rim", 11, "s", 11, 0.89)
                    elif phase == 2:
                        hand(0, 57, 31)
                        hand(3, 59, 25)
                        hand(6, 64, 26)
                        low(8, 33, 49, "0>0>1.54>6.79>7")
                        shove(8, 33, 29, hand=2)
                        hand(11, 71, 20)
                        hand(13, 59, 16)
                    else:
                        # The B drops through empty space. Then the
                        # floor tom catches the bottom octave.
                        hats = []
                        hand(0, 47, 51)
                        reach(2, 66, 66, "0>.2>0>-.4>-5.01>-7")
                        hit("tubs", 8, "ft", 12, 0.97)
                        low(8, 35, 33, "0>-.14>-.81>-6")
                        shove(8, 35, 28, "0>-.14>-.81>-6")
                        roll([12, 14, 15])
                else:
                    # Restore the huge riff. Lift the high reply clear
                    # of the doubled pick and break before the stall.
                    snares = [4, 12]
                    cloud(chord, (107, 166, 166, 99)[phase])
                    for s, w in [(0, 31), (4, 9), (6, 13), (8, 19), (11, 8), (13, 18)]:
                        if phase == 3 and s > 8:
                            break
                        n = 35 if s == 6 else root
                        shove(s, n, w)
                        if s in (0, 8):
                            grind(s, n, w)
                    line = (
                        ((0, 71, 39), (4, 72, 19), (6, 71, 20), (8, 66, 66)),
                        ((0, 64, 65), (7, 67, 19), (10, 66, 47)),
                        ((0, 71, 35), (4, 69, 30), (8, 64, 25), (11, 60, 44)),
                        ((0, 59, 53), (5, 60, 12), (7, 59, 28)),
                    )
                    for j, (s, n, w) in enumerate(line[phase]):
                        bend = "-.8>0>.06>0>-.11>-.32" if j == 0 else "0>.13>0>-.09"
                        hit(
                            "knife",
                            s,
                            n - 12,
                            w - 2,
                            0.94,
                            "^bend=" + bend + "^pm=.09",
                            1,
                        )
                        if j == 0:
                            low(
                                s,
                                n - 24,
                                w - 1,
                                "0>.04>.19>4.85>7" if phase < 3 else bend,
                            )
                        else:
                            # Break only the tip of the high note. Leave
                            # the longer descending answers to the coil.
                            reach(s, n, min(w, 12) if phase < 3 and j == 1 else w, bend)
                    if phase in (0, 1):
                        kicks.discard(11)
                    if phase == 0:
                        hit("plate", 0, "c", 20, 0.97)
                    if final:
                        hats = [0, 2, 4, 6, 8]
                        snares = [4]
                        hand(10.5, 54, 8)
                        hand(11.5, 60, 9)
                        hand(12.5, 59, 12)
            elif section == "crownfall":
                # Two bars per knock. The drums walk on the doubled
                # 09 count while the crown passes down the neck.
                pair = b // 2
                upper = (71, 72, 71, 66)
                lock = (29, 30, 29, 30)[pair]
                low = (
                    (29, 29, 30, 36, 29, 28),
                    (28, 29, 36, 30, 29, 41),
                    (29, 29, 30, 36, 29, 28),
                    (28, 29, 36, 30, 29, 30),
                )[pair]
                hats = [0, 2, 4, 6, 8, 10, 12, 14] if pair < 2 else [0, 4, 8, 12]
                snares = [8] if not b % 2 else [4, 12]
                if final:
                    snares = [4]
                    hats = [0, 4, 8]
                if b in (0, 4):
                    hit("plate", 0, "c", 20, 0.97)
                if b < 4:
                    cloud(
                        ((53, 60, 71), (48, 55, 64), (52, 59, 66), (42, 49, 59))[b],
                        (125, 76, 102, 63)[b],
                    )
                for j, (s, n) in enumerate(zip(TEETH, low, strict=True)):
                    if j // 3 != b % 2:
                        continue
                    slot = 2 * s % 16
                    w = (10, 20, 19, 25, 15, 16)[j]
                    if final and j == 5:
                        w = 16
                    # Let a single heel hang over the cut. On E the
                    # other wrist holds while the first dives.
                    if j == 0:
                        palm = pair % 2
                        shove(slot, n, w, ".37>0>.12>-.31>-1.13", 2 - palm)
                        hit(
                            ("viceL", "viceR")[palm],
                            slot,
                            n,
                            17 - palm,
                            0.98 - 0.036 * palm,
                            "^pm=.38^up=" + str(palm) + "^bend=.08>0>0>0",
                            palm,
                        )
                    else:
                        shove(slot, n, w, ".37>0>.12>-.31>-1.13")
                    grind(slot, n, w, "0>.08>-.31>-1.2")
                    if pair >= 2 and not (final and j == 5):
                        toll(slot, n + 24, 14)
                if not b % 2:
                    # A horn, a bridge pickup, two low cabinets,
                    # finally the wrench. Don't double the melody.
                    for i, s in enumerate((0, 4, 6, 8)):
                        n = upper[i] - 12 * pair
                        w = (11, 14, 13, 41)[i]
                        bend = "-.8>0>.06>0>-.11>-.32" if i == 0 else "0>.13>0>-.09"
                        if pair == 0:
                            howl(s, n, w, bend)
                        elif pair == 1:
                            hit("knife", s, n, w, 0.97, "^bend=" + bend + "^pm=.13", 1)
                        elif pair == 2:
                            hit(
                                ("jawL", "jawR")[i % 2],
                                s,
                                n,
                                w,
                                0.97,
                                "^bend=" + bend + "^pm=.21",
                                i % 2,
                            )
                        else:
                            saw(s, n, w, bend)
                    # The other wrist catches the B in brass. Its
                    # clipped answer runs twice as fast as the feet.
                    edge = 1 - pair % 2
                    hit(
                        ("viceL", "viceR")[edge],
                        2,
                        35,
                        9,
                        0.92,
                        "^pm=.86^bend=.18>0>-.23",
                        edge,
                    )
                    # Answer the first B in brass before C.
                    hit(
                        "brass", 2, 71 - 12 * min(pair, 2), 11, 0.97, "^bend=.45>0>-.15"
                    )
                    # 09 plays one landing per turn. Leave that long
                    # spelling above the four short ones.
                    hit("ivory", 14.5, upper[pair], 12, 0.98, "^bend=-2>-.37>0>0", 1)
                else:

                    def lift_to_b(
                        s,
                        n,
                        w,
                        arc="-.43>.04>0>-.11",
                        flood=".15>.66>.97>.71>.27",
                        vel=0.95,
                    ):
                        hit("pinion", s, n, w, vel, "^bend=" + arc + "^flare=" + flood)

                    # 09 at full speed against the slow procession.
                    # Trade the six attacks between pick and brass.
                    # Let the closing slides take the fourth stroke.
                    for i, step in enumerate(TEETH):
                        if final and i >= 3:
                            break
                        if i == 3 and pair == 2:
                            continue
                        if i < 3 and not final:
                            # Knife in reverse register order. Throw B
                            # back a sixteenth before the fifth kick.
                            key = (40, 35, 36)[i] + 12 * pair
                            hand = (
                                ("knife", "pinion", "brass"),
                                ("brass", "knife", "pinion"),
                                ("pinion", "brass", "knife"),
                            )[pair][i]
                            if hand == "pinion":
                                lift_to_b(
                                    step,
                                    key,
                                    (6, 5, 25)[pair],
                                    (
                                        "-.24>0>.18>-.57",
                                        "-.96>-.08>0>.11>-.98",
                                        "-1.16>.14>0>-.03>-.11>-4.89",
                                    )[pair],
                                    vel=(0.59, 0.66, 0.95)[pair],
                                )
                            elif hand == "knife":
                                hit(
                                    "knife",
                                    step,
                                    key,
                                    (12, 6, 7)[pair],
                                    (0.97, 0.79, 0.83)[pair],
                                    "^pm="
                                    + (".17" if pair == 0 else ".64")
                                    + "^up=1^bend=.17>0>-.05>-.33",
                                )
                            else:
                                hit(
                                    "brass", step, key, 13, 0.94, "^bend=-.77>0>.06>-.1"
                                )
                        elif (i + pair) % 2 == 0:
                            hit(
                                "knife",
                                step,
                                REVERSE[i] + 12,
                                9,
                                0.94,
                                "^pm=.87^bend=.3>0>-.1",
                            )
                        else:
                            hit(
                                "brass",
                                step,
                                REVERSE[i] + 24,
                                9,
                                0.92,
                                "^bend=-1>0>.16",
                            )
                    # Open on F and shut on F#. Bring the two
                    # cabinets closer on each reply.
                    spread = (4, 2.5, 1, 0)[pair]
                    for hand, slot in enumerate((8 - spread / 2, 8 + spread / 2)):
                        if final and hand == 0:
                            # Both jaws close on F sharp. One slips.
                            # Reach the rotor B at nine, not eleven.
                            lift_to_b(slot, 42, 21, "0>0>.08>1.91>4.93>5>5.03>5>4.89")
                            continue
                        hit(
                            ("jawL", "jawR")[hand],
                            slot,
                            lock + 12,
                            8 if pair >= 2 else 17,
                            0.96,
                            "^pm=.26^bend=" + (".12>0>-.09" if final else "7>5.4>.6>0"),
                            hand,
                        )
                    if not final:
                        howl(0, 64 if pair == 0 else 52, 24)
                        if pair == 1:
                            roll([12, 13, 14, 15.25])
                        elif pair == 2:
                            hit(
                                "throat",
                                12,
                                35,
                                35,
                                0.97,
                                "^mouth=.98>.62>.13^bend=7>4>0>-.3",
                            )
                        else:
                            saw(12, 42, 35, "0>.24>-.45>-7.1>-12")
                    else:
                        saw(10, 42, 20, "0>-.18>-2.7>-12")

            elif section == "stall":
                # Instead of adding one machine each time, dismantle the
                # full stroke until the last E exists only in the listener.
                hats = []
                snares = []
                # Leave the performance into the Mutron unchanged. Close
                # its output as the wood gives way to the bare wire.
                for j, (s, n) in enumerate(zip((0, 6, 10), (45, 44, 40), strict=True)):
                    if phase == 2:
                        n -= 5
                    pop(s, n - 12 if n >= 40 else n, j == 2)

                def thread(s, n, w, arc="0>.06>0>-.02", v=0.85):
                    hit(
                        "filament",
                        s,
                        n,
                        w,
                        v,
                        "^bend=" + arc + "^heat=.11>.45>.9>.53>.19>.07",
                    )

                def wood(s, n, w=16, v=0.91):
                    hit("nerve", s, n, w, v)

                def spit(s, n, w=13):
                    hit("relay", s, n, w, 0.77, "^bend=1>.07>0>-.32")

                # Gravity Knife in reverse gear. Keep 09's six positions,
                # but shift the whole wheel right one step for the late B.
                # The front tooth breaks off after every revolution.
                drag = (40, 41, 46, 47, 53, 59)
                for j in range(b, len(TEETH)):
                    s = 1 + TEETH[j]
                    width = (
                        5,
                        10,
                        4,
                        4 if b in (0, 3) else 8,
                        4 if b in (1, 2, 3) else 11,
                        10 if b == 5 else 13,
                    )[j]
                    bend = (
                        ".2>0>-.11",
                        "0>.03>.47>1.04",
                        "-4.91>-1.03>-.19>-.08",
                        "0>.05>0>-.12",
                        "0>-.19>-1.04>-4.87",
                        "-1.03>0>.1>0>-.04>-.12>-2.02",
                    )[j]
                    # As it slows the same scrape runs further down.
                    if j == 5 and b >= 2:
                        bend = (
                            "-.98>0>.07>-.11>-4.86>-5",
                            "-1>0>.1>-5>-7.1>-7",
                            "-1>0>.05>-6.9>-11.8>-12",
                            "-1>0>-2>-7>-12>-17>-19>-19",
                        )[b - 2]
                    if j == 4 and 1 <= b <= 3:
                        bend = (
                            ".1>0>-.04>-2.1>-5",
                            "-.71>.16>0>.06>-.21",
                            ".28>.07>0>-.15>-1",
                        )[b - 1]
                    hit(
                        "brake",
                        s,
                        # Answer Knife across three turns. Return its
                        # missing stroke on the wire, not the pick.
                        (64, 59, 60)[b - 1]
                        if j == 4 and 1 <= b <= 3
                        else (65 if b == 0 and j == 4 else drag[j]),
                        11 if j == 4 and 1 <= b <= 3 else width,
                        0.97 if j == 4 and 1 <= b <= 3 else 0.91 - 0.079 * b,
                        f"^pm={0.82 if j == 0 else 0.17}^up={j % 2}^bend={bend}",
                    )
                # Cut E at the neck. The bass finishes the beat, follows
                # the upstroke, then gets stranded below the rising pick.
                for s, n, w, arc in (
                    (
                        (1.5, 28, 20, ".18>0>-.04"),
                        (5, 29, 8, ".41>0"),
                        (8, 34, 8, "-.87>0>.04"),
                        (11, 35, 20, "0>.04>0>-.14"),
                    ),
                    (
                        (2, 28, 14, ".13>0"),
                        (5, 29, 8, ".13>0"),
                        (8, 34, 13, "-.91>0"),
                        (12, 35, 15, "0>0>-.16>-5"),
                    ),
                    (
                        (2, 28, 9, "0>0>-.24"),
                        (4, 29, 19, "0>.08>0"),
                        (8, 34, 13, "-.91>0"),
                        (12, 35, 15, "0>0>-.12>-5>-7"),
                    ),
                    (
                        (3, 28, 17, ".19>0"),
                        (6, 29, 12, "0>.13>0"),
                        (12, 35, 15, "-.98>0>0>-4.99>-7"),
                    ),
                    ((1.5, 29, 11, "0>0>-.1>-1"), (10, 30, 34, "0>0>0>-1.87>-2")),
                    ((3, 29, 22, ".11>0>0>-.04>-.87>-1"),),
                    (),
                    (),
                )[b]:
                    if b and s == (0, 2, 2, 3, 1.5, 3)[b]:
                        # One ignition on the old bass attack. No new
                        # pick as each lost tooth goes into the bend.
                        steps = (
                            "",
                            "0>.21>0>0>-.05",
                            "0>0>.11>.92>1.03>1",
                            "0>.05>.84>1>1.14>5.82>6.08>6",
                            "0>0>.11>1.01>1>1.08>5.91>6.07>6>7.1>7>7",
                            "0>.24>1>1>.94>1>5.9>6.08>6>7.11>7>7.1>12.77>13.13>13>13",
                        )[b]
                        hit(
                            "winch",
                            s,
                            28,
                            (0, 16, 26, 24, 43, 96)[b],
                            1 if b == 1 else 0.96 - 0.025 * b,
                            "^bend=" + steps + "^strain=.09>.35>.52>.84>.96>.62>.21",
                        )
                        continue
                    hit(
                        "coast",
                        s,
                        n,
                        w,
                        0.93 - 0.059 * b,
                        "^bend=" + arc + "^flux=.84>.54>.22>.06>.15",
                    )
                # Play all six below the vanishing teeth. Wind down
                # from 07's D to G while the two hands come together.
                fall = "0>.06>0>-.15>-2>-2>-3.92>-4>-4.83>-5>-7>-7>-7.04"
                if b == 0:
                    for j, (s, n) in enumerate(
                        zip(TEETH, (29, 29, 30, 36, 29, 28), strict=True)
                    ):
                        shove(
                            s,
                            n,
                            (7, 5, 10, 4, 6, 5)[j],
                        )
                    hit("quench", 0.5, 62, 134, 0.72, "^pm=.09^up=0^bend=" + fall)
                    grind(0, 29, 7)
                    grind(6, 30, 11)
                    saw(14, 40, 19, "0>0>-.4>-7>-12", v=1)
                    hats = [0, 4, 8, 12]
                    snares = [4, 12]
                elif b == 1:
                    # The pipe catches the slide while a string comes
                    # the other way. Start D a full octave apart.
                    hit(
                        "reed",
                        0.5,
                        62,
                        138,
                        0.68,
                        "^bend=" + fall + "^air=.14>.62>.23>.95>.31>.84>.35",
                    )
                    hit(
                        "quench",
                        6.5,
                        50,
                        66,
                        0.79,
                        "^pm=.06^up=1^bend=0>.05>.13>1.95>2.1>4.82>5",
                    )
                    shove(0, 29, 19)
                    grind(0, 33, 22)
                    shove(3, 29, 6)
                    shove(6, 30, 9)
                    shove(8, 36, 9, hand=2)
                    shove(10, 29, 9, hand=1)
                    shove(13, 28, 21)
                    wood(7, 60)
                    hats = [0, 4, 8]
                    snares = [8]
                elif b == 2:
                    # Ticket from Ignition, two up in the pipe, three
                    # below on a string. Give the last D to the hymn.
                    for s, n in ((0, 67), (3, 70)):
                        hit("reed", s, n, 8, 0.83, "^bend=.21>0>-.08^air=.28>.98>.4")
                    for s, n in ((4, 45), (8, 43), (10, 38)):
                        hit("quench", s, n, 6, 0.89, "^pm=.24^up=0^bend=.13>0>-.11")
                    wood(0, 52, 21)
                    wood(6, 51, 13)
                    wood(10, 47, 10)
                    kicks.update((0, 6, 10))
                    shove(3, 29, 10, hand=1)
                    shove(8, 36, 19, hand=2)
                    snares = [8]
                elif b == 3:
                    spit(3, 41)
                    spit(8, 36)
                    # Give both hands the G, not the closing D.
                    hit("quench", 0, 62, 17, 0.87, "^pm=.14^up=0^bend=0>.05>-.2")
                    hit("quench", 4, 65, 10, 0.76, "^pm=.19^up=1^bend=0>.08>-.1")
                    hit("quench", 6, 67, 10, 0.85, "^pm=.11^up=0^bend=-.14>0>.13")
                    thread(6, 43, 14)
                    thread(8, 38, 19, "0>0>-.14>-5>-7")
                    for s, n in [(0, 57), (6, 56), (10, 52)]:
                        wood(s, n, 21)
                    kicks.update((0, 6, 10))
                    hit("tubs", 10, "ft", 8, 0.89)
                elif b == 4:
                    # Five of the six Teeth. The two voices cross.
                    for s, n in [(0, 53), (3, 53), (6, 54), (8, 60), (10, 53)]:
                        wood(s, n, 10)
                    thread(1.5, 45, 13)
                    thread(4, 44, 17)
                    thread(11, 40, 43, "0>-.11>-.5>-1")
                    kicks.add(0)
                elif b == 5:
                    thread(0, 53, 19)
                    thread(3, 53, 15)
                    wood(6, 54, 20)
                    wood(8, 60, 16)
                    # The E falls out of the wire. Do not pick it.
                    thread(10, 53, 29, "0>0>-.05>-.1>-.97>-1>-1")
                elif b == 6:
                    thread(0, 53, 18)
                    thread(3, 53, 18)
                    thread(6, 54, 16)
                    thread(8, 60, 11)
                    thread(10, 53, 17)
                    roll([12, 13, 14, 15])
                else:
                    # Fold the last five into half a bar. Let the toms
                    # take the final C and F. No attack in the second half.
                    thread(0, 53, 8, v=0.63)
                    thread(1.5, 53, 8, v=0.52)
                    thread(3, 54, 9, "0>-.11>-.88", v=0.45)
                    hit("tubs", 4, "t2", 7, 0.61)
                    hit("tubs", 5, "ft", 8, 0.68)
                    hit("knife", 5, 41, 8, 0.76, "^bend=0>.1>-.16>-.68^pm=.71")
            elif section == "floor":
                # The last three taps of crown took a beat. Now each
                # note of F# C B owns five sixteenths. Four turns use
                # sixty of the sixty-four slots, leaving one beat free.
                turn = b // 4
                if phase % 2:
                    pop(10, 35)
                    pop(13, 47, True)
                if phase == 0:
                    hit("plate", 0, "c", 19, 0.99)
                if b < 2:
                    # Keep the first blow and its reply intact.
                    low = (33, 32)[phase]
                    for s in (0, 3, 6, 10, 12, 13, 15) if phase == 0 else (0, 2, 6, 8):
                        n = low if s not in (6, 10) else (32 if s == 6 else 28)
                        shove(
                            s,
                            n,
                            19 if s == 0 else 8,
                            ".14>0>-.04>-1" if s == 0 else ".8>0>-.44",
                        )
                    grind(0, low, 29, "12>11.93>5.8>1.23>0>-.18")
                    if phase:
                        saw(14, 30, 15, "10.31>6.92>2.41>0>-.16")
                    else:
                        saw(4, 45, 17)
                        saw(8, 44, 21)
                        saw(11, 40, 18, "0>-.21>-7>-12")
                else:
                    hats = [0, 4, 8, 12] if turn != 2 else [2, 6, 10, 14]
                    # Kick and drumhead insist on four. The bass
                    # climbs back from E and starts to drag them over.
                    kicks.update((0, 4, 8, 12))

                    def rail(s, n, w, sweep="0>.08>-.2>-.15"):
                        hit(
                            "riser",
                            s,
                            n,
                            w,
                            0.96,
                            "^bend=" + sweep + "^pull=.13>.42>.9>.96>.34>.18",
                            2,
                        )

                    def nail(s, n, w=10):
                        hit("ivory", s, n, w, 0.92, lag=2)

                    if turn == 0:
                        if phase == 2:
                            rail(0, 28, 66, "0>0>.12>.55>2")
                            shove(0, 28, 23)
                            shove(6, 28, 9)
                            rail(8, 30, 58, "0>0>.06>1.9>2")
                            shove(8, 30, 16, hand=2)
                            nail(4, 54)
                            nail(9, 60)
                            nail(14, 59)
                        else:
                            rail(0, 32, 53, "0>0>1>1>1.01")
                            shove(0, 32, 23)
                            shove(5, 33, 12, hand=1)
                            nail(4, 54)
                            nail(8, 60)
                            nail(11.25, 59, 8)
                            shove(8, 33, 10)
                            kicks.discard(12)
                            hats = [0, 4, 8]
                            saw(14, 30, 15, "10.31>6.92>2.41>0>-.16")
                    else:
                        # The echo pulls away. Mirror F# C B up an
                        # octave, so the thumb can finish each turn.
                        # Then fold the mirror into a triplet.
                        if turn == 1:
                            # The answers contract from five slots to
                            # four, three and finally two.
                            cross = (
                                ((2, 54), (7, 60), (12, 59)),
                                ((0, 66), (4, 60), (8, 61)),
                                ((3, 66), (6, 60), (9, 61)),
                                ((2, 66), (4, 60), (6, 61)),
                            )
                            for slot, pitch_no in cross[phase]:
                                nail(slot, pitch_no, 13 if slot == 2 else 8)
                        for j, t in enumerate(range(0, 60, 5)):
                            if t // 16 != phase:
                                continue
                            s = t % 16
                            k = j % 3
                            key = (30, 36, 35)[k]
                            if turn == 1:
                                if phase == 1 and s == 9:
                                    # Let the B be a thumb stroke.
                                    continue
                                if phase == 2 and s == 13:
                                    s = 13.5
                                shove(
                                    s,
                                    key,
                                    min(14 if k == 0 else 9, (16 - s) * 12 - 1),
                                    hand=(2, 1, 0)[k],
                                )
                                if k == 0:
                                    grind(
                                        s, 30, min(16, (16 - s) * 12 - 2), "0>0>.21>6"
                                    )
                            else:
                                note = (35, 36, 30)[k]
                                if phase == 1 and s == 9:
                                    s = 8.25
                                width = 7 if s == 8.25 else 18 if k == 2 else 9
                                # Every fifteen the five and the three
                                # land together. Axle gets G, the necks B.
                                shove(
                                    s,
                                    note,
                                    min(width, (16 - s) * 12 - 1),
                                    bass=31 if k == 0 else None,
                                )
                                if k == 1:
                                    saw(
                                        s,
                                        48,
                                        min(24, (16 - s) * 12 - 1),
                                        "0>.2>-.12>-6",
                                    )
                                if k == 0:
                                    howl(
                                        s,
                                        66,
                                        min(34, (16 - s) * 12 - 1),
                                        "0>.16>5.96>6",
                                    )
                        kicks.intersection_update((0, 4, 8, 12))
                        if phase == 1:
                            hats = [0, 4, 8]
                            kicks.discard(12)
                        if turn == 1:
                            base = (28, 30, 32, 33)[phase]
                            rail(0, base, 53, "0>0>.04>.6>1.97>2")
                            if phase != 3:
                                rail(8, base + 2, 47, "0>.13>.09>-.4")
                            else:
                                rail(8, 35, 17)
                        else:
                            # Sixes split across the bar and pick against the
                            # B C F# in fives. On the repeat steal the endings.
                            def tooth(slot, key, ticks, guitar, bend, open_note=False):
                                if guitar:
                                    hit(
                                        "crosscut",
                                        slot,
                                        key,
                                        ticks,
                                        0.97,
                                        f"^up={int(slot in (3, 8, 13))}^pm={0.08 if open_note else 0.47}^bend="
                                        + bend,
                                    )
                                else:
                                    hit(
                                        "ratchetbar",
                                        slot,
                                        key,
                                        ticks,
                                        0.94,
                                        "^draw=.31>.95>.48>.2>.9>.51^bend=" + bend,
                                    )

                            if phase < 2:
                                for i, (slot, n) in enumerate(
                                    zip(TEETH, (41, 41, 42, 48, 41, 40), strict=True)
                                ):
                                    guitar = (i % 2 == 0) != (phase == 1 and i >= 4)
                                    tooth(
                                        slot,
                                        n,
                                        (16, 8, 10, 6, 9, 19)[i],
                                        guitar,
                                        ".24>0>-.04>-.17"
                                        if i < 5
                                        else "0>0>.12>-.18>-5>-12",
                                        i == 5,
                                    )
                            else:
                                # Press climbs a fourth over the missing +8.
                                # The answer falls back over five slots.
                                rise = phase == 2
                                if not rise:
                                    # C B from Press. Take the F# back instead of E.
                                    tooth(0, 48, 13, False, ".13>0>-.2>-1.03")
                                start, land, root, tip = (
                                    (6, 10, 42, 47) if rise else (3, 8, 47, 42)
                                )
                                for guitar in (True, False):
                                    tooth(
                                        start,
                                        root,
                                        (land - start) * 12,
                                        guitar,
                                        # The pick rushes up while the bar hangs back;
                                        # the bar rushes down while the pick waits.
                                        (
                                            ".04>.21>1.8>3.65>4.58>5.04>5>5"
                                            if guitar
                                            else "0>0>.07>.24>1.1>2.5>4.6>5"
                                        )
                                        if rise
                                        else (
                                            "0>0>-.06>-.29>-1.4>-3.8>-4.92>-5"
                                            if guitar
                                            else "0>-.4>-1.88>-3.63>-4.33>-5.16>-5>-5"
                                        ),
                                        True,
                                    )
                                    tooth(
                                        land,
                                        tip,
                                        17 if rise else 11,
                                        guitar,
                                        ".18>0>-.12>0",
                                        True,
                                    )
                            # The tag now walks over the quarter notes
                            # against the five-slot frets.
                            for s in (0, 4, 8, 12):
                                if final and s >= 8:
                                    break
                                n = (30, 36, 35)[(phase * 4 + s // 4) % 3]
                                rail(s, n, 21, "0>.19>0>-.51")
                            if phase == 0:
                                for off, note in enumerate((66, 60, 61)):
                                    nail(4.5 + off * 4 / 3, note, 9)
                            elif phase == 1:
                                for off, note in enumerate((66, 60, 61)):
                                    nail(2 + off * 4 / 3, note, 9)
                            elif phase == 2:
                                for off, note in enumerate((66, 60, 61, 59, 54, 47)):
                                    nail(4 + off * 4 / 3, note, 10)
                            else:
                                nail(0, 54, 10)
                                nail(3, 60, 8)
                                nail(6, 59, 9)
                            if phase % 2 == 0:
                                snares = [4, 12]
                        if phase == 3:
                            kicks.discard(12)
                            hats = [0, 4, 8]
                            if final:
                                hit("tubs", 10, "t1", 8, 0.85)
                                hit("tubs", 11, "t2", 8, 0.82)
                            else:
                                hit("tubs", 12, "ft", 12, 0.92)
                                saw(14, 30, 15, "10.31>6.92>2.41>0>-.16")
            elif section == "crush":
                # Keep one complete statement of 08's rising fifth.
                # At the repeat let 05 split the interval on the way
                # down. The high hand and the low slide meet at B.
                n = (29, 28, 30, 35)[phase]
                slide = "0>0>.25>2.1>5.7>7>7.05"
                hats = [0, 4, 8, 12]

                def ring(slot, key, width, bend="0>.10>0>-.09>0"):
                    hit(
                        "shiver",
                        slot,
                        key,
                        width,
                        0.94,
                        "^bend="
                        + bend
                        + "^fin=0>1>.16>.97>.09>.92>.16>.99>.08>.94>.08>.81>0",
                        2,
                    )

                def dive(slot, key, w=13, fall=7):
                    hit("ivory", slot, key, w, 0.98, f"^bend=.14>0>-.07>-2>-{fall}", 1)

                if b < 4:
                    # Turn each Press bar about its first blow. Share
                    # the mirrored seven between the foot, the strings
                    # and the whistle; let all six land on the fourth.
                    row = (
                        (0, 2, 5, 6, 10, 12, 15),
                        (0, 3, 4, 7, 10, 11, 13),
                        (0, 3, 6, 8, 10, 13, 14),
                        TEETH,
                    )[b]
                    roots = (
                        (29, 35, 30, 36, 29, 35, 35),
                        (28, 35, 29, 30, 36, 35, 29),
                        (30, 28, 29, 35, 29, 28, 29),
                        REVERSE,
                    )[b]
                    for i, (s, root) in enumerate(zip(row, roots, strict=True)):
                        if b < 3 and s not in ((0, 6), (0, 4, 7, 11), (0, 6, 8, 13))[b]:
                            continue
                        kicks.add(s)
                        if b == 0 and s == 6:
                            continue
                        # A tuned head takes over the tail of Ram. At
                        # the offbeats let the felt beater land on
                        # its own before the diaphragm opens.
                        lag = 0 if b == 3 or i == 0 else 1 + i % 2
                        span = (row[i + 1] if i + 1 < len(row) else 16) - s
                        hit(
                            "ballast",
                            s,
                            root if root < 35 else root - 12,
                            min(15 if s == 0 and b in (0, 2) else 19, span * STEP - 3)
                            - lag,
                            0.99 if i == 0 else 0.89,
                            "^bend=14>3>.53>0>0>0>0>0>-.23"
                            if lag == 0
                            else "^bend=4>1>.11>0>-.14",
                            lag,
                        )
                    if b in (0, 2):
                        # Clamps two octaves under the whistles.
                        # Let the first breath through between pedals.
                        # On the return let the pick go ahead of the foot.
                        if b == 0:
                            # Leave the eighth to the original backbeat.
                            kicks.add(8)
                            hit("ram", 8, 40, 15, 0.97, "^bend=22>4>.7>0>-.12")
                        arc = "0>.02>.08>.95>1" if b == 0 else "0>0>-.05>-.89>-1"
                        hit(
                            "broach",
                            2,
                            47 if b == 0 else 41,
                            19 if b == 0 else 13,
                            0.89,
                            "^bend=" + arc + "^bore=.05>.26>.9>.99>.61>.13",
                        )
                        hit(
                            "keyway",
                            5,
                            42,
                            10,
                            0.99,
                            "^pm=.31^up=1^bend=" + (".26>0>-.07" if b == 0 else arc),
                        )
                        hit(
                            "broach",
                            10,
                            41 if b == 0 else 47,
                            11 if b == 0 else 18,
                            0.89,
                            "^bend=.27>.04>0>-.31^bore=.81>.99>.24>.08",
                        )
                        chug(
                            0,
                            n,
                            57 if b == 0 else 18,
                            0.18,
                            slide,
                            True,
                            hand=0 if b == 0 else 1,
                        )
                        grind(0, n, 60 if b == 0 else 32, ".1>0>-.33>-.9>-2.5>-5")
                        chug(6, n + 7, 10, hand=0 if b == 0 else 2)
                        chug(
                            8,
                            n if b == 0 else 29,
                            34 if b == 0 else 8,
                            0.18 if b == 0 else 0.72,
                            "7>6.98>4.2>0>-.3" if b == 0 else ".55>.13>0>-.3",
                            b == 0,
                            hand=0 if b == 0 else 1,
                        )
                        if b == 0:
                            howl(2, n + 31, 42)
                            # Zero took this seven and bent F up to B
                            # in Clamps. Drag it back down and catch
                            # his low B with the other hand.
                            hit(
                                "keyway",
                                12,
                                47,
                                25,
                                0.98,
                                "^pm=.13^up=1^bend=0>0>-.27>-1.6>-5.79>-6",
                                1,
                            )
                            saw(12, 41, 24, "0>-.5>-5>-7")
                            chug(15, 35, 7, hand=1)
                        else:
                            chug(3, 28, 9, hand=1)
                            hit(
                                "viceR",
                                0,
                                "F#1,C#2",
                                48,
                                0.94,
                                "^pm=.16^up=1^bend=" + slide,
                                1,
                            )
                            ring(1.5, n + 31, 32, "0>0>-.13>-.91>-7")
                            saw(9.75, 40, 12)

                            shove(11, 28, 8, hand=2)
                            saw(12.75, 41, 11)
                            shove(14, 35, 8, hand=1)
                    else:
                        # Hold the right slide, scrape in the gaps. On
                        # the fourth bar the foot takes all six alone
                        # under one long rise, then the pick comes back.
                        chug(0, n, 39, 0.18, slide, True, hand=2)
                        grind(0, n, 32)
                        if b == 1:
                            saw(3, 35, 6, ".22>0>-.4")
                            chug(7, 35, 6, hand=1)
                            saw(13, 35, 11, ".33>0>-.1")
                        else:
                            chug(6.75, 35, 6, hand=2)
                        # Between the long whistles bring back the high
                        # chatter of the old Crush. Stretch the first
                        # squeal earlier over the slide.
                        hit(
                            "broach",
                            1.75 if b == 1 else 1,
                            66,
                            17 if b == 1 else 26,
                            0.96,
                            "^bend=.07>0>-.07>-.23>-1^bore=.08>.98>.31>.95>.24>.74>.11"
                            if b == 3
                            else "^bend=.13>0>-.07>0^bore=.09>.91>.63>.21>.08",
                        )
                        hit(
                            "keyway",
                            6.75 if b == 1 else 7,
                            36,
                            5,
                            0.99,
                            "^pm=.72^up=1^bend=.24>0>-.14>0",
                            1,
                        )
                        hit(
                            "broach",
                            11,
                            59,
                            5 if b == 1 else 6,
                            0.96,
                            "^bend=.13>0>-.07>0^bore=.09>.91>.63>.21>.08",
                        )
                        if b == 1:
                            ring(1.5, 59, 29)
                            for j, slot in enumerate((5.5, 10, 13.5)):
                                dive(slot, (60, 59, 53)[j], 16, (1, 6, 6)[j])
                        else:
                            ring(1.5, 66, 21)
                            for j, slot in enumerate((5.5, 9.75, 13)):
                                dive(slot, (60, 59, 53)[j], 16, (1, 6, 6)[j])
                            hit(
                                "throat",
                                13,
                                35,
                                30,
                                0.98,
                                "^bend=6>5>.13>0^mouth=.1>.93>.78>.24",
                                3,
                            )
                if 4 <= b <= 6:
                    phrase = ((53, 48, 47), (48, 47, 53), (48, 47, 53))[b - 4]
                    positions = ((3, 8.25, 13.75), (3, 8.25, 11), (6, 8, 12.25))[b - 4]
                    widths = ((23, 5, 7), (16, 6, 5), (8, 7, 7))[b - 4]
                    for j, (s, key, width) in enumerate(
                        zip(positions, phrase, widths, strict=True)
                    ):
                        if (b + j) % 2:
                            hit(
                                "broach",
                                s,
                                key + 12,
                                width,
                                0.96,
                                "^bend=.13>0>-.07>0^bore=.09>.91>.63>.21>.08",
                            )
                        else:
                            hit(
                                "keyway",
                                s,
                                key - 12,
                                width,
                                0.99,
                                f"^bend=.24>0>-.14>0^pm={0.21 if j == 0 else 0.72}^up={j % 2}",
                                1,
                            )
                if final:
                    shove(0, 28, 60, slide)
                    ring(0, 59, 67, "0>0>-.18>-.05>0")
                    grind(0, 28, 54, slide)
                    dive(6, 60, 12, 1)
                    dive(9.5, 59, 9, 6)
                    dive(10.75, 53, 10, 6)
                    kicks.update((4, 8))
                    hit(
                        "throat",
                        11.75,
                        35,
                        11,
                        0.96,
                        "^bend=6>3>.32>0^mouth=.25>.92>.6>.17",
                        3,
                    )
                    hats = [0, 4, 8]
                elif b == 5:
                    shove(0, n, 39, slide)
                    ring(1.5, n + 31, 29)
                    grind(0, n, 32)
                    kicks.update((4, 8, 12))
                    for j, slot in enumerate((5.75, 9.75, 12)):
                        dive(slot, (60, 59, 53)[j], 16, (1, 6, 6)[j])
                    roll([13.5, 14.5])
                    shove(14.75, 35, 10, hand=2)
                    saw(15, 35, 11, ".33>0>-.1")
                elif b in (4, 6):
                    # Let the cabinets cross in answer to the taps.
                    shove(0, n, 49, slide)
                    grind(0, n, 48, ".1>0>-.33>-.9>-2.5>-5")
                    ring(1.5, n + 31, 37 if b == 6 else 32, "0>0>-.13>-.91>-7")
                    shove(6, n + 7, 10, hand=1)
                    if b == 4:
                        shove(8, n, 34, "7>6.98>4.2>0>-.3")
                        roll([11, 12, 13])
                        howl(11, 60, 37, "0>-.12>-1>-7")
                    else:
                        for j, slot in enumerate((8, 11, 14)):
                            shove(slot, (29, 28, 35)[j], 8, hand=1 + (j + b // 4) % 2)
                            dive(slot + 1.25, (60, 59, 53)[j], 8, (1, 6, 6)[j])
                        roll([3.5, 4.5])

            elif section == "socket" and b < 4:
                # The thumb now plays the full knock. Don't touch
                # spring's divider: give the missing blows to a second
                # hand, with its own octave pedal.
                # Pull the last backbeat one slot early and let
                # the octave B spring out of the rest.
                kicks.update((0, 4, 8, 11))
                snares = [4, 11]
                hats = [1.25, 3, 5, 7, 9, 11, 13, 15] if b < 2 else [1.25, 5, 9, 13]
                for i, (s, n) in enumerate(
                    zip(TEETH, (35, 47, 38, 37, 35, 47), strict=True)
                ):
                    if i < 4 and (i + b) % 2:
                        pop(s, n, n == 47, "latch")
                    else:
                        pop(s, n, n == 47)
                # 09's saw runs out of air. Let the last half of
                # 05's falling figure come through, one tap at a time.
                if b == 0:
                    saw(1.25, 42, 15, "0>0>-.48>-12")
                    shove(4, 28, 11, hand=1)
                    saw(7, 48, 10)
                    chug(8.25, 30, 6, hand=2)
                    saw(11, 47, 9)
                    saw(14, 30, 17, "10.31>6.92>2.41>0>-.16")
                elif b == 1:
                    saw(1.25, 42, 17, "0>1.2>4.99>5")
                    shove(4, 28, 12)
                    saw(7, 48, 9)
                    chug(8.25, 30, 6, hand=1)
                    hit("ivory", 11, 59, 10, 0.98, "^bend=0>0>-6")
                    hit("ivory", 14.5, 53, 11, 0.98, "^bend=0>0>-6")
                elif b == 2:
                    saw(1.25, 42, 14, "0>2>5")
                    for i, s in enumerate((4, 8, 14.5)):
                        hit("ivory", s, (60, 59, 53)[i], 11, 0.98, "^bend=0>0>-.1>-1")
                    shove(7.25, 28, 6, hand=2)
                    shove(11, 35, 8, hand=1)
                    grind(11, 35, 9, "6>2>.6>0")
                else:
                    # 07 gives the pipe straight quarters. Crowd its
                    # last two into a beat before the dance.
                    for i, s in enumerate((0, 4, 8, 11, 14)):
                        hit(
                            "throat",
                            s,
                            (43, 46, 45, 43, 38)[i],
                            9 if i in (3, 4) else 11,
                            0.98,
                            "^bend=0>0>.2>-.3^mouth=.21>.83>.98>.18",
                            2,
                        )
                    for j, n in enumerate((60, 59, 53)):
                        hit("ivory", 1 + j * 4 / 3, n, 8, 0.96, "^bend=0>0>-.27", 1)
                    shove(8, 28, 9, hand=1)
                    shove(11, 30, 9, hand=2)

            elif section == "socket":
                # Keep feeding the divider its original performance. Its
                # sub polarity depends on every crossing since the first
                # note. Switch to a second instrument after the divider.
                for j, (s, key) in enumerate(
                    zip(TEETH, (35, 47, 38, 37, 35, 47), strict=True)
                ):
                    if j >= 4 or (j + b) % 2 == 0:
                        pop(s, key, key == 47)

                def snap(slot, n, high=False):
                    pop(slot, n, high, "jumper")

                # Break the running sixes into calls over four boots. The
                # thumb bends through the shape Zero pitched back to us.
                kicks.update((0, 4, 8, 12))
                snares = [4, 12]
                hats = [1, 3, 5, 7, 9, 11, 13, 15]
                rise = ".32>.09>1.24>4.7>5.05>4.98"
                fall = "10.31>6.92>2.41>0>-.16"

                def catch_b(slot, n, width, arc="0>0>-.26>-.54"):
                    hit("hook", slot, n, width, 0.96, "^pm=.16^bend=" + arc, 1)

                def yank(slot, n, width, bend):
                    hit(
                        "jumper",
                        slot,
                        n,
                        width,
                        1,
                        "^pop=.31>.79>.96>.43>.06^bend=" + bend,
                        1,
                    )

                def sawtooth(slot, n, width, bend):
                    hit(
                        "ratking",
                        slot,
                        n,
                        width,
                        0.96,
                        "^growl=.11>.46>.93>.78>.34>.12^bend=" + bend,
                    )

                # A clock with six teeth and a clock with six equal
                # intervals. Move one into the other across three bars;
                # after the toms leave the fingers on their old grid
                # and make the current change direction underneath them.
                if b in (4, 5, 6, 8, 9, 10):
                    turn = b >= 8
                    phase = b - (8 if turn else 4)
                    for j, (tooth, key) in enumerate(
                        zip(TEETH, (33, 36, 35, 28, 33, 32), strict=True)
                    ):
                        grid = tooth * 12
                        even = j * 32
                        src, dst = (even, grid) if turn else (grid, even)
                        tick = src + (dst - src) * phase // 2
                        # Leave a tooth missing at each saw pickup.
                        # The thumb has the last B; the last A on
                        # the way back is a rest before the high B.
                        if (b, j) in (
                            (4, 0),
                            (4, 5),
                            (6, 1),
                            (6, 4),
                            (6, 5),
                            (8, 1),
                            (9, 4),
                        ):
                            continue
                        if (b, j) == (5, 2):
                            tick = 73
                        if (b, j) == (5, 1):
                            tick = 50
                        if (b, j) == (8, 4):
                            tick = 132
                        high = (turn and (phase == 0 or phase == 1 and j % 2 == 1)) or (
                            not turn
                            and (
                                phase == 0 and j % 2 == 0 or phase == 1 and j in (0, 3)
                            )
                        )
                        if high:
                            hit(
                                "vernier",
                                tick / 12,
                                key + 24,
                                (10, 4, 5, 9, 4, 7)[j],
                                0.94,
                                "^bend=.12>0>-.23>-1^notch=.04>.95>.42>.12"
                                if j == 5
                                else "^bend=.07>0>-.06^notch=.1>.88>.39>.08",
                                1,
                            )
                        else:
                            hit(
                                "escapement",
                                tick / 12,
                                key,
                                (10, 4, 6, 9, 4, 7)[j],
                                0.99,
                                f"^pm={0.23 if j in (0, 3) else 0.76}^up={j % 2}^bend=.36>0>-.1",
                            )
                if b == 4:
                    snap(0, 35)
                    yank(1, 42, 31, rise)
                    shove(4, 28, 13, hand=2)
                    shove(6, 36, 6)
                    saw(7, 48, 10)
                    shove(8, 30, 13, hand=2)
                    snap(10, 35)
                    catch_b(11, 47, 12)
                    snap(13, 47, True)
                    saw(14, 30, 16, fall)
                elif b == 5:
                    shove(0, 28, 9)
                    sawtooth(1, 30, 32, rise)
                    snap(4, 35)
                    snap(6, 47, True)
                    catch_b(7, 48, 15)
                    grind(8, 29, 31, ".24>0>-.15>-1")
                    shove(8, 29, 26, hand=2)
                    catch_b(11, 47, 18, ".13>0>-.28>-2")
                    shove(13, 40, 19, "0>0>-.61>-5>-12", hand=2)
                elif b == 6:
                    # Triplet A C B E is the old foundry, played by one
                    # hand and the left pick against the right sixteenths.
                    for j, n in enumerate((45, 48, 47, 52, 45, 44)):
                        snap(j * 8 / 3, n, j % 2 == 1)
                    for s, n in [
                        (0, 33),
                        (3, 36),
                        (6, 35),
                        (8, 28),
                        (11, 32),
                        (14, 28),
                    ]:
                        shove(s, n, 8, hand=1 if s in (3, 11) else 0 if s == 14 else 2)
                    sawtooth(4, 33, 34, "0>-.17>-.81>-1")
                    sawtooth(9, 32, 27, "0>-.1>-2>-4")
                elif b == 7:
                    shove(0, 28, 36, ".1>.01>-.12>-.7")
                    sawtooth(0, 28, 38, "12>11.93>7>2.6>.1>0")
                    roll([4, 5, 6, 7])
                    shove(8, 28, 9)
                    snap(10, 35)
                    snap(13, 47, True)
                    saw(14, 30, 18, fall)
                    hats = [1, 3, 9, 11]
                elif b == 8:
                    # Let the same answer start a beat early over the next
                    # four. The high amp plays B where the thumb used to.
                    shove(0, 28, 8, hand=2)
                    yank(1, 42, 30, rise)
                    toll(3, 60)
                    shove(4, 29, 14)
                    grind(4, 29, 16)
                    snap(6, 36)
                    catch_b(7, 48, 16)
                    shove(8, 30, 13, hand=2)
                    toll(9, 59)
                    saw(10, 35, 10, ".17>0>-.19")
                    catch_b(11, 47, 37, "0>.18>0>-.06>-5>-12")
                elif b == 9:
                    # Don't double the bent fifth: one amp starts and
                    # the second one picks up the pedal one beat later.
                    shove(0, 29, 38, "0>.06>.22>4.9>7", hand=1)
                    sawtooth(0, 29, 44, "7>6.97>4.3>.67>0")
                    shove(4, 29, 17, hand=2)
                    shove(6, 36, 9, hand=2)
                    catch_b(7, 48, 21)
                    shove(8, 29, 17)
                    grind(8, 29, 15)
                    saw(11, 47, 11)
                    shove(13, 28, 8)
                    # Leave the next high B a clean downbeat.
                elif b == 10:
                    howl(0, 71, 79, "0>0>.11>-.07>-7.1")
                    for s, n in zip(TEETH, (35, 35, 38, 37, 35, 47), strict=True):
                        snap(s, n, n == 47)
                    shove(3, 29, 10, hand=2)
                    toll(3, 60)
                    shove(6, 36, 9, hand=2)
                    sawtooth(8, 30, 24, rise)
                    toll(9, 59)
                    shove(10, 29, 10, hand=2)
                    catch_b(13, 47, 24, "0>-.27>-1>-5.04")
                else:
                    assert final
                    kicks = {0, 4}
                    hats = [1, 3, 5]
                    snares = [4]
                    shove(0, 28, 7)
                    saw(1, 42, 30, rise)
                    shove(4, 28, 8)
                    shove(6, 36, 8)
                    snap(7, 48, True)
                    snap(10, 35)
                    catch_b(11, 47, 16)
                    sawtooth(13, 40, 25, ".17>.06>-.08>-.63")
            elif section == "signal":
                # Reverse the dismantling. Each contact closes a circuit:
                # tap -> ringing tooth -> two open strings -> the whole rig.
                hats = []
                snares = []

                def tap(s, n, w=16, v=0.87):
                    hit("nerve", s, n, w, v)

                def field(s, n, w, sweep, open=".18>.39>.84>.91>.53>.11", v=0.92):
                    hit("field", s, n, w, v, "^bend=" + sweep + "^pull=" + open)

                def tooth(s, n, w=10, v=0.82):
                    hit("brass", s, n, w, v, "^bend=1.31>.06>0>-.13", 1)

                def wire(s, n, w, j=0, arc=".22>0>-.17", palm=0.28):
                    hit(
                        ("jawL", "jawR")[j],
                        s,
                        n,
                        w,
                        0.94,
                        f"^pm={palm}^up={(s + j) % 2}^bend={arc}",
                        j,
                    )

                def dog(s, n, w=21, kicks=kicks):
                    wire(s, n, w, 0, palm=0.68)
                    wire(s, n, w, 1, palm=0.8)
                    kicks.add(s)

                # Send F# C B through three holes in 09's six blows.
                # Each reply takes more of the other seven. The low
                # hand starts the count only once the code is complete.
                spaces = tuple(s for s in range(16) if s not in TEETH)
                calls = (1, 7, 11)
                replies = tuple(s for s in spaces if s not in calls)

                def send(s, n, w, pick, arc=".27>0>-.1", v=0.94, spaces=spaces):
                    assert s in spaces
                    if pick:
                        hit(
                            "carbon",
                            s,
                            n,
                            w,
                            v,
                            f"^pm={0.14 if w > 11 else 0.69}^up={s % 2}^bend={arc}",
                        )
                    else:
                        hit(
                            "morse",
                            s,
                            n,
                            w,
                            v,
                            "^keying=.09>.87>.41>.18>.51^bend=" + arc,
                        )

                leader = b in (0, 2, 4, 6)
                if b < 3 or b == 6:
                    for j, (s, key) in enumerate(zip(calls, (54, 60, 59), strict=True)):
                        w = ((14, 23, 15), (10, 13, 23), (11, 4, 10), (6, 6, 6))[
                            min(b, 3)
                        ][j]
                        slide = (
                            "0>.07>0>-.1>-11.96" if j == 2 and b == 0 else ".31>0>-.07"
                        )
                        if b < 3 and j == b:
                            tap(s, key, (16, 19, 16)[b], 0.98)
                        else:
                            send(
                                s,
                                key,
                                5 if b == 6 and s == 11 else w,
                                leader,
                                slide,
                                0.99 if b == 6 and s == 11 else 0.94,
                            )
                # Turn 09's reversed pipe back to the front. Five holes
                # are enough to pass it from current to string, one
                # finger at a time. The bent F# interrupts the transfer.
                fingers = (0, 1, 2, 3, 4, 0, 5, 0)[b]
                if fingers:
                    for j, (s, n) in enumerate(
                        zip(replies[:5], (55, 58, 57, 55, 50), strict=True)
                    ):
                        assert s in (2, 4, 5, 9, 12)
                        width = (
                            4 if b in (1, 4) else 10,
                            5,
                            10,
                            4,
                            8,
                        )[j]
                        # Pick up D with the low F# after the tap; let
                        # the backbeat have its first three ticks alone.
                        if b == 3 and j == 4:
                            s = 15
                            width = 5
                        if b == 6 and j == 4:
                            s += 0.25
                        if j < fingers:
                            hit(
                                "tappet",
                                s,
                                n,
                                width,
                                0.66
                                if (b, j) in ((4, 0), (6, 3))
                                else 0.99
                                if j in (0, 4)
                                else 0.94,
                            )
                        else:
                            hit(
                                "spool",
                                s,
                                n + 12,
                                width,
                                0.95 if b == 3 and j == 4 else 0.91,
                                "^bend=.12>0>-.13>-.7^wind=.08>.86>.4>.1"
                                if j == 4
                                else "^bend=.04>0>-.08^wind=.12>.82>.63>.08",
                            )
                # B C F# are the answer. Put 09's E B C through it.
                for j, (s, key) in enumerate(
                    zip(replies, (47, 48, 42, 52, 47, 48, 42), strict=True)
                ):
                    if (
                        s
                        not in (
                            (4,),
                            (2, 9),
                            (2, 4, 12),
                            (5, 9, 12, 15),
                            (2, 5, 12),
                            (2, 12),
                            (2, 4, 5, 9, 12, 14, 15),
                            (2, 5),
                        )[b]
                    ):
                        continue
                    if fingers and s in replies[:5]:
                        continue
                    # Let the sixth bar breathe before the bent F#.
                    # Then fill every opening, diving under the high C.
                    width = 18 if b < 2 and s != 2 else 5 if s in (9, 12, 15) else 7
                    send(
                        s,
                        key - 12 if b == 6 and s in (9, 14) else key,
                        width,
                        not leader,
                        "-.8>0>.05" if j % 2 else ".49>0>-.14",
                        0.99 if b == 6 and s in (9, 14) else 0.87,
                    )
                base = (29, 28, 29, 35)[phase]
                if b < 4:
                    cloud([base + 12, base + 19, base + 30], 132 - b * 13)
                if b >= 2:
                    # Keep the history of the thumb's divider and let
                    # this pair fix two positions against a moving foot.
                    pop(10, 29)
                    pop(13, 40, True)
                if b == 0:
                    field(3, 28, 40, "0>0>.1>2.4>6.91>7>7", ".13>.27>.41>.17>.06", 0.41)
                    tooth(13, 71, 21, 0.54)
                elif b == 1:
                    tooth(11, 59, 17)
                    field(3, 30, 31, "0>0>1.3>4.98>5", v=0.59)
                    tooth(5, 66, 8, 0.8)
                    tap(14, 47, 15)
                elif b == 2:
                    wire(8, 29, 12, 1)
                    tooth(7, 60)
                    field(2, 28, 16, ".16>0>-.07", v=0.84)
                    field(5, 30, 17, "0>.15>2.1>5", v=0.7)
                    tooth(15, 52, 8)
                elif b == 3:
                    # Flywheel's high F sharp / low F throw, four slots
                    # apart then three, crossing the hands.
                    wire(1, 42, 25, 1, "0>.1>4.78>5")
                    wire(4, 29, 11)
                    # Zero reversed the socket triplets in 09. Pass his
                    # E B C to the tapping hand; choke A on the downbeat.
                    field(5, 35, 13, "0>0>-.78>-6.98")
                    for i, n in enumerate((52, 47, 48)):
                        tap(8 + i * 8 / 3, n, 14, 0.98)
                    tooth(8, 64, 13, 0.67)
                    tooth(8 + 16 / 3, 60, 12, 0.99)
                else:
                    # 09's six blows migrate from one jaw to the other.
                    # Take the fifth back off the strings on the return.
                    if b == 4:
                        dog(0, 33, 8)
                        tap(0, 45, 7, 0.97)
                        # Rebend that A into a fresh A C B E on the
                        # straight chugs: answer halfway through the gap.
                        for i, n in enumerate((45, 48, 47, 52)):
                            tap(4 / 3 + i * 8 / 3, n, 11, 0.98)
                        wire(3, 29, 6, 1)
                        tooth(4, 60, 12)
                        dog(8, 36, 7)
                        tooth(11, 59)
                        field(4.5, 30, 17, "0>.21>2.3>4.96>5")
                        wire(13, 28, 24, 0, ".31>.1>0>-3.7")
                        roll([14, 15])
                    elif b == 5:
                        dog(0, 29, 11)
                        dog(3, 29, 12)
                        field(1, 30, 21, "0>1.5>5")
                        wire(6, 30, 7, 0, "0>.13>4.66>5")
                        tooth(7, 60, 8)
                        tap(11.75, 59, 11)
                        wire(8, 36, 15, 1)
                        dog(10, 29, 11)
                        field(13, 40, 30, "0>-.06>-3>-11.97")
                        snares = [8]
                    elif b == 6:
                        for j, (s, n) in enumerate(
                            zip(TEETH, (29, 29, 30, 36, 29, 28), strict=True)
                        ):
                            if j % 2 == 0:
                                dog(s, n, 6)
                            else:
                                field(s, n, 6 if s == 3 else 17, ".34>.06>0>-.68")
                                kicks.add(s)
                        tooth(1, 54)
                        tooth(7.25, 60, 7)
                        tooth(11.25, 59, 7, 0.99)
                        snares = [4, 12]
                    else:
                        for s, n in [(0, 28), (3, 29), (6, 36), (8, 30)]:
                            dog(s, n, 10)
                        field(0, 28, 90, "0>.14>.03>2.4>6.92>7")
                        wire(10, 29, 9, 1)
                        toll(10, 52, 16)
                        snares = [4]
                    for k in TEETH:
                        if final and k >= 10:
                            break
                        hit(
                            "relay",
                            k,
                            40 + (k % 3),
                            7,
                            0.42 + k * 0.032,
                            "^bend=.43>0>-.4",
                        )
            elif section == "return":
                # One turn of the old mechanism. 09's F# climbs to B
                # while the low string falls a fifth. Pass the rising
                # line to the pick, the drop to the motor.
                turn = b // 4
                up = "0>.15>1.29>3.94>5>5.06>5"
                down = "7>6.9>4.77>.15>0>-.13"

                def lift(s, n, w, arc=up):
                    hit("knife", s, n, w, 0.99, "^bend=" + arc + "^pm=.12")

                def drop(s, n, w, arc=down):
                    hit(
                        "throat",
                        s,
                        n,
                        w,
                        0.97,
                        "^bend=" + arc + "^mouth=.22>.94>.8>.14",
                        2,
                    )

                if phase == 0:
                    hit("plate", 0, "c", 20, 0.98)
                if phase == 3:
                    # Keep the feed to the octave divider unchanged.
                    pop(3, 35)
                    pop(6, 47, True)
                # A broken spline. 09's C B E walks backwards through
                # the bar; the middle B swaps hands on every turn.
                # At the hinge, repeat E and play the pitches backwards.
                # Shorten the falling fifth until the thumb takes it.
                if turn < 2:
                    slots = (
                        (7, 11, 13),
                        (6.5, 10, 13),
                        (6.5, 8.25, 11),
                        (6.25, 8.5, 10),
                        (2.5, 4, 6),
                        (2, 4, 6),
                        (3, 4.5, 6),
                        (0, 1.5, 3),
                    )[b]
                    for j, (s, n) in enumerate(
                        zip(
                            slots,
                            (48, 47, 52) if turn == 0 else (52, 47, 48),
                            strict=True,
                        )
                    ):
                        width = (
                            (9, 14, 23),
                            (5, 12, 14),
                            (6, 8, 13),
                            (5, 7, 9),
                            (11, 10, 12),
                            (10, 9, 9),
                            (7, 8, 8),
                            (7, 6, 5),
                        )[b][j]
                        if (j + b) % 2:
                            hit(
                                "spline",
                                s,
                                n,
                                width,
                                0.97,
                                f"^pm={0.22 if j == 2 else 0.69}^up={b % 2}^bend=.26>0>-.07>0",
                                1,
                            )
                        else:
                            hit(
                                "detent",
                                s,
                                n + 12,
                                width,
                                0.94,
                                "^load=.23>.95>.84>.17^bend=.08>0>-.14>0",
                            )

                # Glass in reverse. Strike the B Zero slides through.
                # Let the low fifths close on it. Then take one stroke
                # out of the six and put it back on the next turn.
                def spoke(s, key, width, pick, bend=".17>0>-.12>0", v=0.96):
                    if pick:
                        hit(
                            "spline",
                            s,
                            key,
                            width,
                            v,
                            f"^pm={0.18 if width >= 15 else 0.61}^up={key % 2}^bend={bend}",
                        )
                    else:
                        hit(
                            "detent",
                            s,
                            key,
                            width,
                            v,
                            f"^load=.21>.99>.67>.34>.12^bend={bend}",
                        )

                if turn == 0:
                    saw(1, 42, 39, up)
                    if phase != 3:
                        shove(0, 28, 25, down)
                        shove(6, 36, 9)
                        shove(8, 30, 16)
                        shove(10, 29, 30)
                        grind(0, 28, 31)
                        grind(10, 29, 29)
                    else:
                        shove(0, 28, 10)
                        shove(10, 29, 28)
                    if phase in (0, 3):
                        hats = [0, 4, 8]
                        if phase == 3:
                            # Let E go by octaves into the pivot.
                            lift(13, 40, 26, ".14>0>-.24")
                    else:
                        shove(
                            13, 40, 22, "0>0>-.17>-3>-12", hand=1 if phase == 2 else 0
                        )
                elif turn == 1:
                    hats = [0, 4, 8, 12]
                    shove(0, 28, 11)
                    drop(0, 28, (43, 29, 18, 9)[phase])
                    if phase != 3:
                        lift(1.5, 54, (21, 17, 12)[phase])
                        shove(4, 35, 10, hand=1)
                        shove(6, 36, 10, hand=2)
                    else:
                        lift(8, 54, 34)
                    # Throw E B C A back in the opposite order,
                    # dividing the beat in three against straight feet.
                    answer = (52, 47, 48, 45) if phase % 2 == 0 else (45, 48, 47, 52)
                    for j, key in enumerate(answer):
                        s = 8 + j * 4 / 3
                        if j % 2 == phase % 2:
                            hit("ivory", s, key + 12, 10, 0.95, lag=1)
                        else:
                            saw(s, key, 10, ".2>0>-.4")
                    kicks.update((8, 12))
                    if phase != 3:
                        shove(13, 29, 19)
                        grind(13, 29, 21)
                    else:
                        roll([12, 13, 14])
                elif turn == 2:
                    # 07's two late fifths. Separate the cabinets,
                    # then make them land together and let the chord hang.
                    snares = [4, 12]
                    hats = [0, 4, 8, 12]
                    shove(0, 31, 8)
                    grind(0, 31, 11)
                    if phase < 3:
                        pair = ((2, 6), (3, 5.5), (4, 4))[phase]
                        kicks.update((*pair, 8, 12))
                        for hand, slot in enumerate(pair):
                            root = ((31, 34), (34, 33), (30, 37))[phase][hand]
                            hit(
                                ("jawL", "jawR")[hand],
                                slot,
                                pitch(root) + "," + pitch(root + 7),
                                (18, 16, 41)[phase],
                                0.97,
                                "^pm=.14^bend=.27>0>-.16",
                                hand,
                            )
                        # Climb E2 B2 C3 / E3 B3 B3 / E4 B4 C5.
                        # On bar 98 strike the second B between
                        # the jaw strokes at 3 and 5½.
                        e = 40 + phase * 12
                        spoke(0, e, (15, 24, 16)[phase], phase != 1)
                        spoke(
                            3 if phase == 1 else 2, e + 7, (14, 8, 8)[phase], phase == 1
                        )
                        if phase == 2:
                            howl(4, 72, 28, ".16>0>.09>-.16>-.94>-1", 0.98)
                        elif phase == 1:
                            spoke(4.25, 59, 8, True, ".03>0>.04")
                        else:
                            spoke(6, 48, 14, True, ".27>0>-.17")
                        shove(8, (31, 38, 37)[phase], 15)
                        grind(8, (31, 38, 37)[phase], 21)
                        drop(8, 30, 32, up)
                        lift(10, 54, 28)
                        shove(13, 35, 18, "7>5.1>.47>0")
                        saw(13, 35, 23, "7>5.1>.47>0")
                    else:
                        shove(8, 28, 22, down)
                        drop(8, 28, 36)
                        howl(9, 71, 36, ".08>0>0>.03>-.1>-.25")
                        roll([12, 13, 14, 15])
                else:
                    # All six blows come back with the two bends
                    # crossing. Cut the machine for the last thumb pair.
                    if final:
                        shove(0, 28, 8)
                        hats = [0]
                        snares = []
                        hit("ivory", 9, 60, 10, 0.92)
                        hit("ivory", 11, 59, 10, 0.92)
                        hit("ivory", 13, 53, 8, 0.84, "^bend=0>-.25>-1")
                    else:
                        snares = [4, 12]
                        kicks.update((4, 12))
                        for j, (s, key) in enumerate(zip(TEETH, REVERSE, strict=True)):
                            shove(
                                s,
                                key,
                                (14, 9, 8, 8 if phase != 1 else 14, 12, 25)[j],
                                down if not j else ".32>0>-.21",
                            )
                        lift(0.25, 54, 24)
                        drop(0.25, 28, 22)
                        grind(10, 29, 16)
                        # Across the second set, turn the line back
                        # down. Give the empty fourth tooth to the kit.
                        for j, (s, key) in enumerate(
                            zip(TEETH, (64, 59, 52, 72, 59, 66), strict=True)
                        ):
                            if j == 3 and phase == 1:
                                continue
                            width = (22, 14, 12, 16, 10, 19)[j]
                            if j == 0:
                                howl(s, key, width, "0>.1>-.23>-2")
                            elif j == 3:
                                howl(
                                    s,
                                    key,
                                    12,
                                    "0>.09>0>-.87>-1"
                                    if not phase
                                    else "-1>-.94>-.16>0>.04>0",
                                    0.99,
                                )
                            elif j == 5:
                                spoke(
                                    s,
                                    key,
                                    (13, 10, 13)[phase],
                                    False,
                                    up if phase < 2 else "0>.1>0>-1>-2",
                                    0.98,
                                )
                            else:
                                spoke(s, key, width, (j + phase) % 2 == 0)
                        if phase == 2:
                            roll([12, 13, 14, 15])

            elif section == "shear":
                # Three octaves drop over three bars; the fourth bar
                # belongs to the motor. Each time, double the hand speed.
                cycle = b // 4
                hats = [0, 4, 8, 12] if cycle == 0 else list(range(0, 16, 2))

                # The motor doesn't follow the descending hands. Hold
                # E under all three falls; only the teeth speed up.
                hit(
                    "rotor",
                    0,
                    28,
                    162 if final else 191,
                    0.81 + 0.05 * cycle,
                    "^mesh=.15>.7>.32>.91>.43>.74>.51>.98",
                )
                # 01's fast right F C B F against a fixed string.
                # 03's third stroke splits into two. Leave the last
                # two teeth empty and throw the count back to 09.
                spacing = (24, 16, 12)[cycle] if not final else 8
                for tooth, tick in enumerate(range(0, BAR, spacing)):
                    if final and tick >= BAR - 2 * spacing:
                        break
                    j = tooth % 4
                    key = (41, 48, 47, 41)[j]
                    if phase == 1:
                        key = (44, 50, 51, 44)[j]
                    elif phase == 2:
                        key += 1
                    elif phase == 3:
                        key = (40, 47, 46, 40)[j]
                    # Answer a pair of low As with the narrow pulse
                    # in the fourth bar. Let the slides cut across it.
                    if phase == 3 and j < 2:
                        key = 45
                    if phase == 3 and tick == 0:
                        # The first tooth jams. Hold F sharp through the
                        # whole turn, but cut the light to it six times.
                        hit(
                            "shutter",
                            0,
                            54,
                            176 if cycle == 1 else 168,
                            0.91,
                            "^light="
                            + (
                                ".08>.43>.92>.37>.75>.54>.85>.18",
                                ".12>.34>.46>.59>.88>.7>.97>.82",
                                ".19>.83>.51>.99>.85>.76>.93>1",
                            )[cycle]
                            + "^bend=.08>0>0>0>0",
                        )
                        continue
                    if (cycle == 2 and phase < 3 and tick == 48) or (
                        final and tick == 112
                    ):
                        continue
                    width = spacing // 2 if j == 2 else max(4, spacing * 2 // 3)
                    hit(
                        "sprag",
                        tick / STEP,
                        key
                        + (
                            12
                            if (phase == 3 and j >= 2)
                            or (cycle == 0 and tooth in (4, 5))
                            else 0
                        ),
                        width,
                        (0.87, 0.71, 0.97, 0.78)[j],
                        "^bite=.93>.48>.22^bend=.4>0>-.25",
                    )
                    if j == 2:
                        hit(
                            "sprag",
                            (tick + width) / STEP,
                            key + (19 if phase == 3 else 12),
                            spacing - width - 2,
                            0.81,
                            "^bite=.44>.85>.26^bend=0>-.3>-1",
                        )

                def bolt(s, n, w, arc=".16>.03>0>-.32", v=0.93):
                    hit(
                        "field",
                        s,
                        n,
                        w,
                        v,
                        "^bend=" + arc + "^pull=.11>.58>.94>.47>.09",
                    )

                def clang(s, n, w=21):
                    hit("brass", s, n, w, 0.93, "^bend=.54>0>-.11", 1)

                def claw(s, n, w, direction, arc=".16>0>-.23"):
                    hit(
                        ("jawL", "jawR")[direction],
                        s,
                        n,
                        w,
                        0.96,
                        f"^pm={0.79 if w < 13 else 0.18}^up={direction}^bend={arc}",
                        direction,
                    )

                def triplet(start, step, notes=(52, 47, 48, 45), cycle=cycle):
                    for j, key in enumerate(notes):
                        s = start + step * j / STEP
                        width = min(18, step - 4) if j < 3 else 7
                        if cycle == 0:
                            hit("nerve", s, key, width, 0.98)
                            if j % 2 == 0:
                                clang(s, key + 12, 12)
                        elif cycle == 1:
                            claw(s, key, width, j % 2)
                            if j % 2:
                                clang(s, key + 12, 9)
                        elif j % 2:
                            claw(s, key, width, 1)
                        else:
                            saw(s, key, width, ".5>0>-.4")

                if phase < 3:
                    n = (28, 29, 30)[phase]
                    high = 71 - phase * 12
                    width = (40, 29, 24)[cycle]
                    shove(0, n, width, ".47>.06>0>-.2>-1.1")
                    hit(
                        "knife",
                        0,
                        high,
                        width - 1,
                        0.97,
                        "^bend=.22>0>-.08>-.16^pm=.11",
                    )
                    clang(0, high, min(27, width))
                    # Hold the pitch steady while the motor turns below it.
                    hit(
                        "toothrail",
                        0,
                        high,
                        (45, 36, 30)[cycle],
                        0.72 + 0.12 * phase,
                        "^bend=.07>.01>0>-.02^load=.78>.47>.17>.32>.11",
                        2,
                    )
                    bolt(0, n, width, "12>11.6>6.22>.12>0")
                    if cycle == 0:
                        # Leave a whole beat between the two machines.
                        triplet(4, 32)
                        shove(6, 29, 23, hand=1 + phase % 2)
                        shove(12, 36, 22, hand=2 - phase % 2)
                        grind(6, 29, 18, "0>.11>-.23>-1.0")
                        if phase == 1:
                            grind(10, 29, 16)
                        else:
                            bolt(13, 35, 20, "0>-.25>-4.83>-7")
                        if phase == 0:
                            shove(15, 28, 8)
                        if phase == 2:
                            roll([13, 14, 15])
                    elif cycle == 1:
                        triplet(4, 16)
                        shove(3, 29, 9)
                        shove(6, 36, 11)
                        shove(8, 30, 9)
                        grind(8, 30, 20, "0>0>.3>4.93>5")
                        shove(10, 29, 16)
                        shove(13, 41, 23, ".1>0>-.18>-5>-12")
                        if phase == 1:
                            bolt(11, 35, 17)
                        if phase == 2:
                            roll([11, 12, 13, 14, 15])
                        snares = [4, 12]
                    else:
                        triplet(3, 8)
                        triplet(9, 8, (45, 48, 47, 52))
                        shove(3, 29, 9, hand=2)
                        shove(6, 36, 16, hand=1)
                        shove(8, 30, 12)
                        shove(10, 29, 17, hand=2)
                        shove(13, 41, 19)
                        bolt(6, 30, 16, "0>1>5")
                        bolt(13, 41, 20, "0>-.3>-4>-11.96")
                        snares = [4, 12]
                        if phase == 2:
                            hats = [0, 4, 8]
                            roll([10, 11, 12, 13])
                elif cycle == 0:
                    # 03 drags C sharp down a fifth. Here F sharp
                    # rises by the same distance against the stuck tooth.
                    # Shorten the pull each time: field, jaw, saw.
                    shove(0, 35, 59, "0>-.08>-.61>-5>-7")
                    bolt(0, 42, 60, "0>0>.37>1.91>4.87>6.93>7")
                    saw(7, 48, 10)
                    saw(11, 47, 13)
                    shove(8, 30, 21)
                    shove(13, 41, 18, "0>0>-.6>-7>-12")
                    roll([10, 12, 14, 15])
                elif cycle == 1:
                    # Strip the strings. Give the controls the six cuts
                    # and leave the delayed fifth to one cabinet.
                    for j, (s, n) in enumerate(zip(TEETH, REVERSE, strict=True)):
                        bolt(s, n, 13 if j < 5 else 23)
                        kicks.add(s)
                    claw(1, 42, 29, 0, "0>.37>1.91>4.87>6.93>7")
                    claw(7, 48, 9, 1)
                    claw(11, 47, 10, 0)
                    hats = [1, 5, 9, 13]
                else:
                    # Both hands stop together before the last eight.
                    for s, n in zip(TEETH[:4], REVERSE[:4], strict=True):
                        shove(s, n, 10)
                    bolt(0, 28, 36, "0>0>-.5>-7")
                    saw(1, 42, 19, "0>.47>4.87>7", v=0.98)
                    saw(7, 48, 9)
                    clang(10, 47, 11)
                    hats = [0, 4, 8]
            elif section == "end":
                # Dismantle the palindrome. Last F chokes to E instead
                # of popping up, so the next flywheel fires into silence.
                if final:
                    shove(0, 28, 32, ".25>0>-.16>-1.7")
                    grind(0, 28, 32)
                    snares = []
                    hats = []
                else:
                    limit = (6, 6, 4, 6, 4, 3, 2)[b]
                    for j, (s, n) in enumerate(zip(TEETH, REVERSE, strict=True)):
                        if j >= limit:
                            break
                        shove(s, n, 19 if j in (0, 3) else 9)
                    if b < 3:
                        # First take the alarm out of the saw. Trade it
                        # across the stage. Catch C a sixteenth BEFORE
                        # the snare beat, where Sky catches after the ride.
                        def ring(s, n, w, arc=".27>0>-.08", v=0.88):
                            hit(
                                "striker",
                                s,
                                n,
                                w,
                                v,
                                "^bend=" + arc + "^snap=.64>1>.31>.16>.58>.13",
                            )

                        if b == 0:
                            saw(1, 53, 17, "0>-.3>-4>-10.9>-11")
                            # The saw shadows the hand an octave below.
                            saw(7, 48, 9, v=0.39)
                            saw(11, 47, 13, v=0.3)
                            ring(7, 60, 8)
                            hit(
                                "jawL", 11, 59, 12, 0.94, "^pm=.21^up=0^bend=.06>0>-.16"
                            )
                            saw(14, 41, 18, "0>0>-.41>-1.14")
                        elif b == 1:
                            saw(1, 54, 17, "0>-.61>-12")
                            saw(7, 48, 9)
                            saw(11, 47, 13, v=0.35)
                            saw(14, 41, 18, "0>0>-.41>-1.14")
                            hit("jawR", 7, 60, 7, 0.67, "^pm=.63^up=1^bend=.27>0>-.08")
                            ring(11, 71, 12, ".11>0>0>-.32")
                            hit(
                                "jawL",
                                14,
                                41,
                                17,
                                0.94,
                                "^pm=.14^up=0^bend=.1>0>-.2>-1",
                            )
                        else:
                            saw(1, 54, 17, "0>-.61>-12")
                            saw(7, 48, 9)
                            # The cabinets let go. From C5 the wire falls
                            # through B4 to B3. Spring goes B1 to B2 and
                            # takes the last empty tooth on its own.
                            ring(7, 72, 7, ".15>.06>0>-.12", 0.8)
                            pop(10, 35)
                            ring(10, 71, 11, "0>.12>0>-1.07>-5.1>-11.88>-12", 0.77)
                            pop(13, 47, True)
                            saw(14, 30, 16, "10.31>6.92>2.41>0>-.16")
                    elif b == 3:
                        saw(1, 54, 17, "0>-.61>-12")
                        saw(7, 48, 9)
                        saw(11, 47, 13)
                        saw(14, 41, 18, "0>0>-.41>-1.14")
                    else:
                        hats = []
                        snares = [8] if b == 4 else []
                        grind(0, 28, 25)
                        saw(3, 29, 24, "0>0>-.37>-1")
                    if b == 0:
                        hit("plate", 0, "c", 15, 0.95)
            for k in sorted(kicks):
                if k % 4 == 0:
                    space = (
                        section == "catch"
                        and b == 4
                        or section == "socket"
                        and b in (0, 1, 2, 3, 4, 5, 8, 11)
                    ) and k == 0
                    if section != "crush" or b >= 4:
                        hit(
                            "ram",
                            k,
                            40,
                            7 if space else 15,
                            0.97,
                            "^bend=22>4>.7>0>-.12",
                        )
                hit(
                    "shoe",
                    k,
                    "k",
                    6 if k % 4 == 0 and space else 8,
                    0.99 if k % 4 == 0 else 0.91,
                )
                if k % 4 == 0 or k in (6, 10):
                    hit(
                        "boot",
                        k,
                        "k",
                        5 if k % 4 == 0 and space else 10,
                        0.98 if k % 4 == 0 else 0.88,
                    )
            for s in snares:
                hit("crack", s, "s", 16, 0.99, lag=1)
                hit("oak", s, 54, 13, 0.97, "^bend=8>1.3>0>-.32", 1)
                hit("rim", s, "s", 12, 0.98, lag=1)
                hit("wall", s, "s", 14, 0.98, lag=2)
                hit("slap", s, "cp", 10, 0.95, lag=3)
            for h in hats:
                hit(
                    "ratchet",
                    h,
                    "rd" if h % 4 == 0 else "h",
                    8,
                    0.84 if h % 4 == 0 else 0.54,
                )
            bar += 1
    return parts, bar * BAR


def mod(base, src, amt):
    return {"value": base, "mod": [{"src": "expr." + src, "amount": amt}]}


def osc(about, layers, amp, **kw):
    return {
        "about": about,
        "synth": {"layers": layers, "amp": amp, "pitch": mod(0, "bend", 1), **kw},
    }


def build():
    parts, end = arrange()
    envelope = []
    hits = {a: (0.81 if a % 48 == 0 else 0.5) for a, *_ in parts["shoe"]}
    hits.update({a - 1: 1 for a, *_ in parts["crack"]})
    for a, v in sorted(hits.items()):
        for dt, y in [(-0.42, 0), (0, v), (2.9, v), (6.7, 0)]:
            if a + dt >= 0:
                envelope.append([f"{(a + dt) / 48:.8f}b", y])
    assert all(
        float(x[0][:-1]) < float(y[0][:-1]) for x, y in itertools.pairwise(envelope)
    )
    tracks = []

    def track(name, patch, gain, pan, fx=()):
        tracks.append(
            {
                "name": name,
                "patch": patch,
                "gain": f"{gain + {'viceL': -3, 'viceR': -3, 'axle': -3.8, 'spring': -4.6, 'ripcord': -5.7, 'wreck': -1.3, 'nerve': -6, 'choir': -5, 'knife': -2, 'relay': -6, 'ratchet': 1.4, 'plate': 1.2, 'crack': 0.8, 'ram': 0.9, 'shoe': 0.4, 'halo': 2.8}.get(name, 0):.2f}dB",
                "pan": pan,
                "score": spell(parts.pop(name), end),
                "seed": 3100 + len(tracks),
                "fx": list(fx),
            }
        )

    for name, pan, pick, mic, gain in [
        ("viceL", -0.9, 0.118, 0.15, 17.4),
        ("viceR", 0.92, 0.149, 0.79, 18.2),
    ]:
        patch = {
            "extends": f"m8-gojira layers.0.pick={pick} layers.0.pickup={pick + 0.035} layers.0.scrape=.23 layers.0.click=.32 fx.0.gain=.76 fx.0.sag=.17 fx.0.presence=.71 fx.1.blend={mic}",
            "synth": {"amp": "1ms 0 1 9ms", "pitch": mod(0, "bend", 1)},
        }
        track(
            name,
            patch,
            gain,
            pan,
            [
                "hp cutoff=63",
                "distbox kind=shredmaster gain=.56 mid=.41 tone=.62 tight=.63 mix=.29",
                "filter kind=peak cutoff=316 q=1.14 gain=-4dB",
                "filter kind=peak cutoff=1740 q=.91 gain=2.5dB",
                "lp cutoff=7300",
            ],
        )
    track(
        "axle",
        osc(
            "Flywheel below the two jaws",
            ["tri", "sine ratio=2.002 level=-1dB", "saw ratio=1.008 level=-6dB"],
            "1ms 72ms .76 9ms",
        ),
        3.2,
        0,
        ["hp cutoff=33", "lp cutoff=1260"],
    )
    track(
        "ripcord",
        osc(
            "A snapped belt winds down a toothed pulley",
            [
                {"wave": "saw", "name": "shaft"},
                {
                    "wave": "pulse",
                    "sync": "shaft",
                    "width": 0.34,
                    "semi": mod(2, "tear", 31),
                },
                "saw ratio=.501 level=-4dB",
            ],
            "1ms 112ms .78 10ms",
            filters=[{"kind": "lp", "cutoff": mod(752, "tear", 2.6), "q": 1.21}],
        ),
        0.1,
        0.05,
        [
            "hp cutoff=84",
            "distbox kind=guvnor gain=.67 tone=.61 tight=.68 mix=.72",
            "lp cutoff=5900",
        ],
    )
    track(
        "spring",
        osc(
            "Thumb against the trip lever",
            [
                {
                    "type": "guitar",
                    "guitar": {
                        "kind": "bass",
                        "pick_pos": 0.32,
                        "palm": 0.22,
                        "pickup": 0.38,
                        "bend": 0.49,
                        "fret": 0.91,
                        "body": 0.88,
                        "decay": 0.87,
                    },
                },
                {
                    "type": "struck",
                    "struck": {
                        "kind": "clavinet",
                        "courses": 1,
                        "strike_pos": 0.16,
                        "hardness": 0.92,
                        "pickup": 0.61,
                        "damper": 0.91,
                        "mech": 0.39,
                        "decay": 0.48,
                    },
                    "ratio": 2,
                    "level": mod("-15dB", "pop", 14),
                },
                "sine level=-5dB",
            ],
            "1ms 98ms .62 15ms",
            filters=[{"kind": "lp", "cutoff": mod(1180, "pop", 2.3), "q": 1.1}],
        ),
        -0.5,
        0.04,
        [
            {
                "type": "octaver",
                "kind": "mutron",
                "sub": 0.48,
                "up": 0.61,
                "tone": 0.77,
                "sub2": 0.12,
                "spread": 0.32,
                "mix": 0.38,
            },
            "hp cutoff=43",
            "compressor threshold=-15dB ratio=2.6 attack=11ms release=71ms makeup=2dB",
        ],
    )
    track(
        "shoe",
        "metal-kit-phys",
        8.4,
        0,
        ["hp cutoff=36", "filter kind=peak cutoff=2860 q=.9 gain=3dB"],
    )
    track("crack", "metal-kit-punch", 10.1, -0.04, ["hp cutoff=103"])
    track(
        "slap",
        "909",
        5.7,
        -0.08,
        ["hp cutoff=340", "reverb kind=room decay=.53s predelay=17ms mix=.19"],
    )
    track(
        "ram",
        osc(
            "Short drop under the double pedal",
            ["sine", "sine ratio=.502 level=-2dB", "tri ratio=2 level=-8dB"],
            ".2ms 107ms .13 9ms",
        ),
        1.3,
        0,
        ["hp cutoff=34", "lp cutoff=460"],
    )
    track(
        "wreck",
        osc(
            "The current arcs as the treads seize",
            [
                "saw",
                "pulse width=.26 ratio=1.009 level=-2dB",
                "saw ratio=1.997 level=-4dB",
                {"type": "noise", "level": mod("-41dB", "bite", 24)},
            ],
            "1ms 90ms .87 10ms",
            filters=[{"kind": "lp", "cutoff": mod(435, "bite", 3.3), "q": 1.37}],
        ),
        0.4,
        -0.06,
        [
            "hp cutoff=63",
            {
                "type": "wavefold",
                "kind": "lockhart",
                "folds": 0.54,
                "symmetry": -0.16,
                "tone": 0.66,
                "mix": 0.81,
            },
            "distbox kind=guvnor gain=.83 tone=.47 tight=.67 mix=.67",
            "lp cutoff=5240",
        ],
    )
    track(
        "wall",
        "ct-kit",
        5.2,
        0.06,
        ["hp cutoff=168", "reverb kind=room decay=.42s predelay=12ms mix=.21"],
    )
    track("ratchet", "ct-kit", 1.7, 0.24, ["hp cutoff=520"])
    track("plate", "metal-kit-dry", 0.5, -0.27, ["hp cutoff=420"])
    track(
        "tubs",
        "metal-kit-punch",
        3.7,
        -0.11,
        ["hp cutoff=58", "reverb kind=room decay=.4s mix=.1"],
    )
    track(
        "clapper",
        "ct-anvil",
        -3.7,
        0.26,
        ["hp cutoff=318", "lp cutoff=6710", "reverb kind=room decay=.67s mix=.14"],
    )
    track(
        "nerve",
        "tapstick-chapman",
        1.9,
        -0.17,
        [
            "hp cutoff=144",
            "filter kind=peak cutoff=1720 q=1 gain=2.3dB",
            "reverb kind=room decay=.61s mix=.22",
        ],
    )
    track(
        "knife",
        {
            "extends": "m8-gojira layers.0.pick=.081 layers.0.pickup=.205 layers.0.click=.34 fx.0.gain=.81 fx.0.presence=.77 fx.1.blend=.52",
            "synth": {"amp": "2ms 0 1 10ms", "pitch": mod(0, "bend", 1)},
        },
        15.5,
        0.44,
        ["hp cutoff=161", "lp cutoff=5620", "reverb kind=room decay=.43s mix=.1"],
    )
    track(
        "halo",
        osc(
            "Whistling windings under load",
            [
                "pulse width=.29",
                "saw ratio=1.008 level=-2dB",
                "tri ratio=.5 level=-3dB",
            ],
            "6ms 122ms .74 28ms",
            filters=[{"kind": "lp", "cutoff": mod(952, "arc", 1.93), "q": 1.12}],
        ),
        -3.2,
        -0.15,
        [
            "hp cutoff=210",
            "distbox kind=guvnor gain=.54 tone=.6 mix=.41",
            "reverb kind=room decay=.68s predelay=24ms mix=.17",
        ],
    )
    track(
        "choir",
        osc(
            "The ring left in the housing",
            [
                "saw",
                "saw ratio=.994 level=-2dB",
                "pulse width=.4 ratio=2.008 level=-7dB",
            ],
            "78ms 690ms .62 112ms",
        ),
        -8.7,
        0.12,
        ["hp cutoff=165", "lp cutoff=1620", "reverb kind=room decay=1.04s mix=.27"],
    )
    track(
        "relay",
        osc(
            "Contact chatter",
            ["pulse width=.15", "saw ratio=1.993 level=-2dB"],
            "1ms 49ms .13 8ms",
        ),
        -1.2,
        0.19,
        ["hp cutoff=92", "distbox kind=shredmaster gain=.73 mix=.64", "lp cutoff=3660"],
    )
    track(
        "boot",
        "metal-kit-dry",
        7.1,
        0.02,
        ["hp cutoff=39", "filter kind=peak cutoff=3600 q=1 gain=4.8dB"],
    )
    track(
        "rim",
        "metal-kit-phys",
        8.5,
        0.01,
        [
            "hp cutoff=117",
            "filter kind=peak cutoff=206 q=1.43 gain=3.1dB",
            "reverb kind=room decay=.63s predelay=12ms mix=.17",
        ],
    )
    track(
        "oak",
        osc(
            "Two membranes bow together",
            [
                "tri",
                "sine ratio=1.093 level=-2dB",
                "tri ratio=2.28 level=-8dB",
                {"type": "noise", "level": mod("-13dB", "bend", 0.75)},
            ],
            ".2ms 111ms .19 22ms",
        ),
        0.7,
        0,
        ["hp cutoff=143", "lp cutoff=7010"],
    )
    track(
        "ratking",
        osc(
            "The seized motor comes apart in three gears",
            [
                {"wave": "saw", "name": "cog"},
                "pulse width=.17 ratio=.501 level=-6dB",
                {
                    "wave": "saw",
                    "sync": "cog",
                    "semi": mod(7, "growl", 23),
                    "level": "-3dB",
                },
                {"type": "noise", "level": mod("-44dB", "growl", 18)},
            ],
            "1ms 92ms .82 12ms",
            filters=[{"kind": "lp", "cutoff": mod(543, "growl", 3.1), "q": 1.27}],
        ),
        -2.4,
        -0.17,
        [
            "hp cutoff=53",
            "distbox kind=shredmaster gain=.84 tight=.71 tone=.5 mix=.72",
            "filter kind=peak cutoff=388 q=1.18 gain=-4.9dB",
            "lp cutoff=5160",
        ],
    )
    for parent, name in (("spring", "jumper"), ("knife", "hook")):
        replacement = copy.deepcopy(next(t for t in tracks if t["name"] == parent))
        replacement.update(name=name, score=spell(parts.pop(name), end))
        tracks.append(replacement)
    for parent, name in (("viceL", "jawL"), ("viceR", "jawR")):
        t = copy.deepcopy(next(t for t in tracks if t["name"] == parent))
        t.update(name=name, score=spell(parts.pop(name), end), seed=3100 + len(tracks))
        tracks.append(t)
    track(
        "brass",
        osc(
            "Struck teeth, one short pair and one long one",
            [
                "tri",
                "sine ratio=1.007 level=-3dB",
                "sine ratio=2.72 level=-5dB",
                "sine ratio=4.235 level=-8dB",
                "sine ratio=7.33 level=-17dB",
                {"type": "noise", "level": "-28dB"},
            ],
            ".3ms 106ms .17 88ms",
        ),
        -6.1,
        0.23,
        ["hp cutoff=188", "reverb kind=room decay=.73s predelay=27ms mix=.19"],
    )
    track(
        "field",
        osc(
            "Eddy current pulls the shaft up a fifth",
            [
                {"wave": "saw", "name": "drive"},
                "saw ratio=1.014 level=-5dB",
                "sine level=1dB",
                {
                    "wave": "pulse",
                    "width": 0.19,
                    "sync": "drive",
                    "semi": mod(3, "pull", 28),
                    "level": "-2dB",
                },
                {"type": "noise", "level": mod("-51dB", "pull", 28)},
            ],
            "5ms 125ms .84 39ms",
            filters=[{"kind": "lp", "cutoff": mod(240, "pull", 3.55), "q": 1.42}],
        ),
        -1.8,
        0.06,
        [
            "hp cutoff=38",
            "distbox kind=guvnor gain=.65 tight=.72 tone=.43 mix=.59",
            "filter kind=peak cutoff=345 q=1.2 gain=-4.7dB",
            "lp cutoff=5840",
        ],
    )
    track(
        "toothrail",
        osc(
            "A single strip rings as the stroke travels down the rail",
            [
                "sine",
                "tri ratio=.997 level=-4dB",
                {"wave": "saw", "ratio": 2.01, "level": mod("-17dB", "load", 12)},
                "sine ratio=4.18 level=-12dB",
            ],
            "2ms 152ms .65 21ms",
        ),
        -3.7,
        0.09,
        [
            "hp cutoff=92",
            "filter kind=peak cutoff=145 q=1.2 gain=3dB",
            "lp cutoff=3250",
        ],
    )
    track(
        "filament",
        osc(
            "A cooling wire gives the octave back to the string",
            [
                "tri",
                "sine ratio=.995 level=-4dB",
                {
                    "wave": "pulse",
                    "width": 0.17,
                    "ratio": 2.002,
                    "level": mod("-20dB", "heat", 14),
                },
                {"wave": "saw", "ratio": 3.012, "level": mod("-24dB", "heat", 13)},
                "sine ratio=4.74 level=-17dB",
            ],
            "2ms 102ms .46 31ms",
            filters=[{"kind": "lp", "cutoff": mod(850, "heat", 2.29), "q": 1.13}],
        ),
        -7.9,
        0.17,
        [
            "hp cutoff=68",
            "distbox kind=guvnor gain=.54 tone=.41 mix=.31",
            "filter kind=peak cutoff=433 q=1.4 gain=-3dB",
            "reverb kind=room decay=.56s predelay=19ms mix=.21",
        ],
    )
    for parent, name in (("viceR", "catcher"), ("viceL", "pawl")):
        t = copy.deepcopy(next(t for t in tracks if t["name"] == parent))
        t.update(name=name, score=spell(parts.pop(name), end), seed=3100 + len(tracks))
        t["pan"] = 0.55 if name == "catcher" else -0.56
        t["gain"] = "12dB" if name == "catcher" else "14dB"
        tracks.append(t)
    track(
        "cam",
        osc(
            "A slipping cam pulls a pulse through a fifth",
            [
                "tri",
                "saw ratio=1.003 level=-4dB",
                "pulse ratio=.499 width=.31 level=-3dB",
                {"wave": "sine", "ratio": 2.01, "level": mod("-16dB", "force", 13)},
            ],
            "1ms 74ms .72 13ms",
            filters=[{"kind": "lp", "cutoff": mod(610, "force", 3.5), "q": 1.73}],
        ),
        1.2,
        -0.09,
        [
            "hp cutoff=61",
            "distbox kind=shredmaster gain=.77 tone=.64 tight=.56 mix=.61",
            "filter kind=peak cutoff=394 q=1 gain=-3dB",
            "lp cutoff=4690",
        ],
    )
    track(
        "head",
        osc(
            "A tuned skin passes the last strike to the floor tom",
            [
                "sine",
                "tri ratio=1.51 level=-7dB",
                "sine ratio=2.143 level=-11dB",
                "saw ratio=3.41 level=-19dB",
            ],
            ".4ms 94ms .29 31ms",
        ),
        0.1,
        -0.16,
        [
            "hp cutoff=54",
            "distbox kind=guvnor gain=.44 tone=.38 mix=.26",
            "lp cutoff=3500",
        ],
    )
    track(
        "bleeder",
        osc(
            "A two-step valve reaches past the high pick",
            [
                "tri",
                "sine ratio=.998 level=-5dB",
                {
                    "wave": "pulse",
                    "ratio": 1.006,
                    "width": 0.29,
                    "level": mod("-20dB", "edge", 17),
                },
                "saw ratio=2.005 level=-10dB",
                "sine ratio=3.14 level=-11dB",
            ],
            "1ms 60ms .66 13ms",
            filters=[{"kind": "lp", "cutoff": mod(1380, "edge", 2.15), "q": 1.24}],
        ),
        -2.3,
        0.26,
        [
            "hp cutoff=122",
            "distbox kind=shredmaster gain=.56 tone=.52 mix=.41",
            "lp cutoff=5680",
        ],
    )
    track(
        "ivory",
        "tapstick-chapman",
        -3.8,
        0.28,
        [
            "hp cutoff=108",
            "filter kind=peak cutoff=1650 q=1 gain=2.6dB",
            "reverb kind=room decay=.76s mix=.23",
        ],
    )
    track(
        "throat",
        osc(
            "A human vowel answered by a corrugated motor",
            [
                "saw",
                "pulse ratio=.997 width=.33 level=-4dB",
                "tri ratio=.5 level=-4dB",
                {"wave": "sine", "ratio": 2.03, "level": mod("-21dB", "mouth", 17)},
            ],
            "3ms 213ms .73 34ms",
            filters=[{"kind": "lp", "cutoff": mod(467, "mouth", 2.5), "q": 1.54}],
        ),
        1.6,
        -0.09,
        [
            "hp cutoff=49",
            "distbox kind=shredmaster gain=.62 tone=.47 tight=.54 mix=.5",
            "filter kind=peak cutoff=613 q=3 gain=4.5dB",
            "filter kind=peak cutoff=1280 q=4 gain=3dB",
            "lp cutoff=4800",
        ],
    )
    track(
        "riser",
        osc(
            "An electric winch takes up slack between the kicks",
            [
                "sine",
                "tri ratio=1.003 level=-3dB",
                "saw ratio=2.004 level=-5dB",
                {
                    "wave": "pulse",
                    "width": 0.23,
                    "ratio": 3.01,
                    "level": mod("-24dB", "pull", 19),
                },
            ],
            "4ms 163ms .79 17ms",
            filters=[{"kind": "lp", "cutoff": mod(220, "pull", 3.4), "q": 1.38}],
        ),
        -1.9,
        0,
        [
            "hp cutoff=35",
            "distbox kind=guvnor gain=.68 tone=.46 tight=.34 mix=.43",
            "filter kind=peak cutoff=327 q=1.7 gain=-3dB",
            "lp cutoff=3460",
        ],
    )
    track(
        "shiver",
        osc(
            "A thin steel blade trembling at the fifth",
            [
                "tri ratio=.5 level=-3dB",
                "saw ratio=1.005 level=-6dB",
                {
                    "wave": "pulse",
                    "width": 0.23,
                    "ratio": 0.994,
                    "level": mod("-30dB", "fin", 27),
                },
                {"wave": "sine", "ratio": 2.003, "level": mod("-29dB", "fin", 22)},
            ],
            "5ms 235ms .77 28ms",
            filters=[{"kind": "lp", "cutoff": mod(375, "fin", 3.2), "q": 1.55}],
        ),
        1.4,
        -0.29,
        [
            "hp cutoff=92",
            "distbox kind=guvnor gain=.57 tone=.49 tight=.39 mix=.43",
            "filter kind=peak cutoff=570 q=2 gain=-3dB",
            "lp cutoff=4200",
        ],
    )
    latch = copy.deepcopy(next(t for t in tracks if t["name"] == "spring"))
    latch.update(
        name="latch",
        seed=3100 + len(tracks),
        score=spell(parts.pop("latch"), end),
        pan=-0.13,
    )
    tracks.append(latch)
    track(
        "rotor",
        osc(
            "The low string stays put as the gear runs up",
            [
                "tri",
                "sine ratio=2.002 level=-3dB",
                "saw ratio=1.004 level=-4dB",
                {"wave": "pulse", "width": mod(0.12, "mesh", 0.3), "level": "-9dB"},
            ],
            "12ms 95ms .88 24ms",
            filters=[{"kind": "lp", "cutoff": mod(129, "mesh", 2.2), "q": 1.1}],
        ),
        -8.6,
        0,
        [
            "hp cutoff=34",
            "distbox kind=shredmaster gain=.46 tight=.42 tone=.29 mix=.29",
            "lp cutoff=640",
        ],
    )
    track(
        "sprag",
        osc(
            "One-way clutch skipping under the high call",
            [
                {"wave": "pulse", "width": mod(0.13, "bite", 0.26)},
                "tri ratio=.5 level=-2dB",
                "saw ratio=2.01 level=-6dB",
                {"type": "noise", "level": mod("-37dB", "bite", 20)},
            ],
            ".6ms 48ms .38 13ms",
            filters=[{"kind": "lp", "cutoff": mod(340, "bite", 2.85), "q": 1.45}],
        ),
        -3.4,
        -0.14,
        [
            "hp cutoff=148",
            "distbox kind=shredmaster gain=.63 mid=.46 tone=.55 mix=.47",
            "lp cutoff=3600",
        ],
    )
    track(
        "carbon",
        {
            "extends": "m8-gojira layers.0.pick=.096 layers.0.pickup=.173 layers.0.scrape=.27 layers.0.click=.34 fx.0.gain=.72 fx.0.presence=.63 fx.1.blend=.27",
            "synth": {"amp": "1ms 0 1 9ms", "pitch": mod(0, "bend", 1)},
        },
        8.4,
        -0.65,
        [
            "hp cutoff=107",
            "lp cutoff=5600",
            "reverb kind=room decay=.58s predelay=21ms mix=.12",
        ],
    )
    track(
        "morse",
        osc(
            "A gated whistle keys the spare teeth",
            [
                {"name": "key", "wave": "tri"},
                "sine ratio=.501 level=-1dB",
                {
                    "wave": "pulse",
                    "width": mod(0.12, "keying", 0.32),
                    "sync": "key",
                    "semi": mod(7, "keying", 12),
                },
                "sine ratio=3.013 level=-9dB",
            ],
            "3ms 98ms .72 18ms",
            filters=[{"kind": "lp", "cutoff": mod(530, "keying", 2.65), "q": 1.34}],
        ),
        -2.8,
        0.64,
        [
            "hp cutoff=79",
            "distbox kind=guvnor gain=.54 tone=.51 mix=.42",
            "lp cutoff=4500",
            "reverb kind=room decay=.47s predelay=17ms mix=.15",
        ],
    )
    track(
        "brake",
        {
            "extends": "m8-gojira layers.0.pick=.18 layers.0.pickup=.32 layers.0.scrape=.46 layers.0.click=.24 fx.0.gain=.65 fx.0.sag=.23 fx.0.presence=.47 fx.1.blend=.29",
            "synth": {"amp": "1ms 0 1 10ms", "pitch": mod(0, "bend", 1)},
        },
        7.2,
        0.54,
        [
            "hp cutoff=142",
            "filter kind=peak cutoff=1420 q=1.23 gain=-4dB",
            "lp cutoff=3800",
            "reverb kind=room decay=.22s predelay=12ms mix=.013",
        ],
    )
    track(
        "coast",
        osc(
            "A plucked motor coasts after the neck cuts out",
            [
                "sine",
                "tri ratio=2.003 level=-2dB",
                {"wave": "pulse", "width": mod(0.13, "flux", 0.23), "level": "-8dB"},
                "sine ratio=3.014 level=-5dB",
            ],
            "2ms 95ms .52 8ms",
            filters=[{"kind": "lp", "cutoff": mod(205, "flux", 2.9), "q": 0.95}],
        ),
        -6.4,
        -0.07,
        [
            "hp cutoff=32",
            "distbox kind=guvnor gain=.43 tone=.32 mix=.33",
            "lp cutoff=920",
        ],
    )
    track(
        "reed",
        osc(
            "A pipe torn into five short lengths",
            [
                "sine ratio=.5 level=1dB",
                "tri",
                {"wave": "pulse", "width": mod(0.11, "air", 0.22), "level": "-6dB"},
                "sine ratio=2.994 level=-4dB",
                "sine ratio=5.015 level=-9dB",
            ],
            "6ms 86ms .79 13ms",
            filters=[{"kind": "lp", "cutoff": mod(470, "air", 1.9), "q": 0.87}],
        ),
        -4.1,
        -0.19,
        [
            "hp cutoff=61",
            "distbox kind=guvnor gain=.37 tone=.45 mix=.23",
            "lp cutoff=3500",
        ],
    )
    track(
        "poacher",
        {
            "extends": "m8-gojira layers.0.pick=.137 layers.0.pickup=.214 layers.0.scrape=.26 layers.0.click=.28 fx.0.gain=.64 fx.0.sag=.19 fx.0.presence=.48 fx.1.blend=.61",
            "synth": {"amp": "1ms 0 1 9ms", "pitch": mod(0, "bend", 1)},
        },
        7.7,
        0.71,
        [
            "hp cutoff=117",
            "filter kind=peak cutoff=1720 q=1.1 gain=-3dB",
            "lp cutoff=4800",
        ],
    )
    track(
        "ratchetbar",
        osc(
            "A short iron bar pulled across the teeth",
            [
                "tri",
                "sine ratio=2 level=-3dB",
                {
                    "wave": "pulse",
                    "ratio": 1.004,
                    "width": mod(0.1, "draw", 0.24),
                    "level": "-6dB",
                },
                "sine ratio=3.01 level=-4dB",
                "tri ratio=5.1 level=-7dB",
            ],
            "2ms 71ms .54 9ms",
            filters=[{"kind": "lp", "cutoff": mod(331, "draw", 2.32), "q": 1.1}],
        ),
        -2.7,
        -0.22,
        [
            "hp cutoff=54",
            "distbox kind=guvnor gain=.58 tone=.5 mix=.37",
            "lp cutoff=1760",
        ],
    )
    track(
        "crosscut",
        {
            "extends": "m8-gojira layers.0.pick=.17 layers.0.pickup=.211 layers.0.scrape=.37 layers.0.click=.21 fx.0.gain=.56 fx.0.sag=.2 fx.0.presence=.59 fx.1.blend=.7",
            "synth": {"amp": "1ms 0 1 10ms", "pitch": mod(0, "bend", 1)},
        },
        11.1,
        0.63,
        [
            "hp cutoff=103",
            "filter kind=peak cutoff=2670 q=1.27 gain=-3dB",
            "lp cutoff=4420",
        ],
    )
    track(
        "spline",
        {
            "extends": "m8-gojira layers.0.pick=.096 layers.0.pickup=.246 layers.0.scrape=.21 layers.0.click=.42 fx.0.gain=.69 fx.0.sag=.12 fx.0.presence=.74 fx.1.blend=.39",
            "synth": {"amp": "1ms 0 1 8ms", "pitch": mod(0, "bend", 1)},
        },
        13.1,
        -0.49,
        [
            "hp cutoff=126",
            "filter kind=peak cutoff=486 q=.91 gain=-5dB",
            "lp cutoff=5350",
        ],
    )
    track(
        "detent",
        osc(
            "A spring-loaded stop with two rings of teeth",
            [
                "tri",
                {"wave": "pulse", "width": mod(0.06, "load", 0.27), "level": "-5dB"},
                "tri ratio=4.01 level=-4dB",
                "sine ratio=7.04 level=-5dB",
                "sine ratio=9.98 level=-9dB",
            ],
            "1ms 49ms .39 8ms",
            filters=[{"kind": "lp", "cutoff": mod(1301, "load", 1.54), "q": 0.84}],
        ),
        -0.8,
        0.46,
        [
            "hp cutoff=213",
            "filter kind=peak cutoff=590 q=.8 gain=-4dB",
            "distbox kind=guvnor gain=.32 tone=.39 mix=.28",
            "lp cutoff=4620",
        ],
    )
    track(
        "broach",
        osc(
            "A stepped cutter opens the top of the whistle",
            [
                "tri ratio=.5 level=-3dB",
                "sine",
                {"wave": "pulse", "width": mod(0.055, "bore", 0.225), "level": "-6dB"},
                {"wave": "saw", "ratio": 2.005, "level": mod("-24dB", "bore", 16)},
                "tri ratio=3.005 level=-5dB",
                "sine ratio=5.025 level=-9dB",
            ],
            "1ms 72ms .72 9ms",
            filters=[{"kind": "lp", "cutoff": mod(693, "bore", 2.63), "q": 1.12}],
        ),
        -1.6,
        -0.38,
        [
            "hp cutoff=98",
            "filter kind=peak cutoff=540 q=.93 gain=-4dB",
            "distbox kind=guvnor gain=.48 tone=.55 mix=.39",
            "lp cutoff=4250",
        ],
    )
    track(
        "keyway",
        {
            "extends": "m8-gojira layers.0.pick=.127 layers.0.pickup=.174 layers.0.click=.38 layers.0.scrape=.36 fx.0.gain=.73 fx.0.sag=.16 fx.0.presence=.69 fx.1.blend=.63",
            "synth": {"amp": "1ms 0 1 8ms", "pitch": mod(0, "bend", 1)},
        },
        13.8,
        0.56,
        [
            "hp cutoff=69",
            "distbox kind=shredmaster gain=.43 mid=.42 tone=.66 tight=.7 mix=.24",
            "filter kind=peak cutoff=398 q=1.3 gain=-4dB",
            "lp cutoff=5250",
        ],
    )
    track(
        "escapement",
        {
            "extends": "m8-gojira layers.0.pick=.115 layers.0.pickup=.23 layers.0.scrape=.31 layers.0.click=.53 fx.0.gain=.67 fx.0.sag=.11 fx.0.presence=.74 fx.1.blend=.48",
            "synth": {"amp": "1ms 0 1 6ms", "pitch": mod(0, "bend", 1)},
        },
        11.8,
        -0.54,
        [
            "hp cutoff=76",
            "filter kind=peak cutoff=362 q=.8 gain=-7dB",
            "filter kind=peak cutoff=799 q=1 gain=-4dB",
            "lp cutoff=5550",
        ],
    )
    track(
        "vernier",
        osc(
            "The scale between two neighbouring teeth",
            [
                "tri",
                {"wave": "pulse", "width": mod(0.075, "notch", 0.29), "level": "-5dB"},
                "sine ratio=4.003 level=-3dB",
                "tri ratio=6.986 level=-5dB",
                {"wave": "sine", "ratio": 9.02, "level": mod("-26dB", "notch", 20)},
            ],
            "1ms 40ms .45 7ms",
            filters=[{"kind": "lp", "cutoff": mod(1234, "notch", 1.87), "q": 0.93}],
        ),
        -2.3,
        0.38,
        [
            "hp cutoff=179",
            "filter kind=peak cutoff=530 q=.72 gain=-6dB",
            "distbox kind=guvnor gain=.41 tone=.61 mix=.36",
            "lp cutoff=5100",
        ],
    )
    track(
        "tappet",
        "tapstick-chapman",
        1.2,
        -0.53,
        [
            "hp cutoff=130",
            "filter kind=peak cutoff=458 q=.73 gain=-5dB",
            "filter kind=peak cutoff=1980 q=1.42 gain=3dB",
            "distbox kind=guvnor gain=.15 tone=.69 mix=.14",
            "lp cutoff=6100",
        ],
    )
    track(
        "spool",
        osc(
            "A hollow pulse unwinding into the tapping hand",
            [
                {"name": "spindle", "wave": "sine"},
                {"wave": "pulse", "level": "-6dB", "width": mod(0.084, "wind", 0.26)},
                "sine ratio=3.002 level=-3dB",
                {"wave": "tri", "ratio": 5.02, "level": mod("-17dB", "wind", 14)},
                {"wave": "sine", "ratio": 6.966, "level": mod("-24dB", "wind", 18)},
            ],
            "2ms 31ms .53 8ms",
            filters=[{"kind": "lp", "cutoff": mod(1221, "wind", 1.88), "q": 0.93}],
        ),
        -4.8,
        0.49,
        [
            "hp cutoff=302",
            "filter kind=peak cutoff=620 q=.94 gain=-5dB",
            "distbox kind=shredmaster gain=.28 mid=.47 tone=.62 tight=.46 mix=.17",
            "lp cutoff=5670",
        ],
    )
    track(
        "mandrel",
        {
            "extends": "m8-gojira layers.0.pick=.165 layers.0.pickup=.159 layers.0.click=.36 layers.0.scrape=.32 fx.0.gain=.59 fx.0.sag=.18 fx.0.presence=.59 fx.1.blend=.48",
            "synth": {"amp": "1ms 0 1 8ms", "pitch": mod(0, "bend", 1)},
        },
        11.3,
        -0.46,
        [
            "hp cutoff=93",
            "filter kind=peak cutoff=426 q=.95 gain=-4dB",
            "lp cutoff=5620",
        ],
    )
    track(
        "recoil",
        osc(
            "The spring slips a fraction of a beat behind the loaded pick",
            [
                {"name": "shaft", "wave": "tri"},
                "sine ratio=.5 level=-4dB",
                {
                    "wave": "pulse",
                    "width": mod(0.09, "coil", 0.22),
                    "sync": "shaft",
                    "semi": mod(4, "coil", 15),
                    "level": "-5dB",
                },
                "sine ratio=2.992 level=-3dB",
                {"wave": "sine", "ratio": 5.06, "level": mod("-20dB", "coil", 16)},
            ],
            "1ms 44ms .47 9ms",
            filters=[{"kind": "lp", "cutoff": mod(971, "coil", 2.06), "q": 1.11}],
        ),
        -3.5,
        0.48,
        [
            "hp cutoff=104",
            "filter kind=peak cutoff=630 q=.81 gain=-4dB",
            "distbox kind=guvnor gain=.52 tone=.62 mix=.34",
            "lp cutoff=4910",
        ],
    )
    track(
        "quench",
        {
            "extends": "m8-gojira layers.0.pick=.121 layers.0.pickup=.207 layers.0.click=.41 layers.0.scrape=.39 fx.0.gain=.71 fx.0.sag=.16 fx.0.presence=.67 fx.1.blend=.37",
            "synth": {"amp": "1ms 0 1 9ms", "pitch": mod(0, "bend", 1)},
        },
        12.6,
        -0.43,
        [
            "hp cutoff=141",
            "filter kind=peak cutoff=404 q=.94 gain=-5dB",
            "filter kind=peak cutoff=2130 q=1.1 gain=2.7dB",
            "lp cutoff=5680",
        ],
    )
    track(
        "press",
        osc(
            "Hydraulic jaws close under the cut string",
            [
                {"wave": "tri", "name": "rail"},
                "sine ratio=.5 level=-3dB",
                {
                    "wave": "pulse",
                    "width": mod(0.105, "thrust", 0.23),
                    "sync": "rail",
                    "semi": mod(8, "thrust", 26),
                    "level": "-5dB",
                },
                {"wave": "saw", "ratio": 1.007, "level": mod("-17dB", "thrust", 13)},
                {"wave": "sine", "ratio": 5.04, "level": mod("-23dB", "thrust", 17)},
            ],
            "2ms 92ms .78 11ms",
            filters=[{"kind": "lp", "cutoff": mod(445, "thrust", 3.2), "q": 1.4}],
        ),
        0.7,
        0.21,
        [
            "hp cutoff=37",
            "distbox kind=shredmaster gain=.7 tone=.69 tight=.36 mix=.57",
            "filter kind=peak cutoff=310 q=.77 gain=-7dB",
            "filter kind=peak cutoff=1610 q=1.2 gain=3dB",
            "lp cutoff=4320",
        ],
    )
    track(
        "tine",
        "tapstick-chapman",
        4.1,
        -0.53,
        [
            "hp cutoff=155",
            "filter kind=peak cutoff=402 q=.86 gain=-5dB",
            "filter kind=peak cutoff=2320 q=1.18 gain=3dB",
            "distbox kind=guvnor gain=.13 tone=.64 mix=.12",
            "lp cutoff=6070",
        ],
    )
    track(
        "corona",
        osc(
            "A narrow pulse with the upper partials of struck iron",
            [
                {"wave": "pulse", "width": mod(0.06, "glow", 0.29), "level": "-6dB"},
                "tri",
                "sine ratio=.501 level=-2dB",
                {"wave": "sine", "ratio": 2.011, "level": mod("-15dB", "glow", 12)},
                {"wave": "sine", "ratio": 3.96, "level": mod("-24dB", "glow", 17)},
                "sine ratio=5.981 level=-9dB",
            ],
            "1ms 45ms .55 10ms",
            filters=[{"kind": "lp", "cutoff": mod(1184, "glow", 1.91), "q": 1.05}],
        ),
        -1.9,
        0.55,
        [
            "hp cutoff=42",
            "distbox kind=shredmaster gain=.26 tone=.65 mix=.25",
            "filter kind=peak cutoff=630 q=.88 gain=-4.6dB",
            "lp cutoff=5500",
        ],
    )
    track(
        "winch",
        osc(
            "The slipping drum hauls a broken tooth up the neck",
            [
                {"wave": "sine", "name": "hub"},
                "tri ratio=2.003 level=-3dB",
                {
                    "wave": "saw",
                    "sync": "hub",
                    "semi": mod(11, "strain", 24),
                    "level": mod("-19dB", "strain", 17),
                },
                {
                    "wave": "pulse",
                    "width": mod(0.24, "strain", -0.19),
                    "ratio": 1.003,
                    "level": mod("-13dB", "strain", 9),
                },
                {"wave": "sine", "ratio": 5.022, "level": mod("-17dB", "strain", 13)},
            ],
            "4ms 125ms .73 8ms",
            filters=[{"kind": "lp", "cutoff": mod(370, "strain", 3.1), "q": 1.36}],
        ),
        -7.7,
        -0.32,
        [
            "hp cutoff=34",
            "distbox kind=guvnor gain=.59 tone=.63 mix=.48",
            "filter kind=peak cutoff=386 q=.85 gain=-6dB",
            "filter kind=peak cutoff=1720 q=1.15 gain=3dB",
            "lp cutoff=3820",
        ],
    )
    track(
        "pinion",
        osc(
            "A toothed wheel pulls a fifth out of the two jaws",
            [
                "tri",
                {
                    "wave": "pulse",
                    "width": mod(0.11, "flare", 0.24),
                    "level": mod("-10dB", "flare", 7),
                },
                "sine ratio=2.003 level=-2dB",
                {"wave": "sine", "ratio": 4.998, "level": mod("-21dB", "flare", 16)},
                {"wave": "saw", "ratio": 3.014, "level": mod("-24dB", "flare", 15)},
                {"wave": "sine", "ratio": 9.931, "level": mod("-26dB", "flare", 16)},
            ],
            "1ms 92ms .81 9ms",
            filters=[{"kind": "lp", "cutoff": mod(751, "flare", 2.43), "q": 1.28}],
        ),
        0.8,
        -0.48,
        [
            "hp cutoff=53",
            "distbox kind=shredmaster gain=.53 tone=.62 tight=.45 mix=.51",
            "filter kind=peak cutoff=483 q=.69 gain=-7dB",
            "filter kind=peak cutoff=1920 q=1.22 gain=3dB",
            "lp cutoff=5230",
        ],
    )
    track(
        "shutter",
        osc(
            "F sharp stays on the rail as the shutter breaks the light",
            [
                "sine",
                {
                    "wave": "pulse",
                    "width": mod(0.06, "light", 0.22),
                    "level": mod("-17dB", "light", 11),
                },
                "tri ratio=2.001 level=-8dB",
                {"wave": "sine", "ratio": 5.018, "level": mod("-27dB", "light", 16)},
                {"wave": "sine", "ratio": 9.973, "level": mod("-26dB", "light", 19)},
                {"wave": "sine", "ratio": 14.989, "level": mod("-24dB", "light", 16)},
            ],
            ".7ms 96ms .72 8ms",
            filters=[{"kind": "lp", "cutoff": mod(940, "light", 2.5), "q": 1.22}],
        ),
        -2.3,
        0.34,
        [
            "hp cutoff=138",
            "distbox kind=shredmaster gain=.43 tone=.66 mid=.37 mix=.37",
            "filter kind=peak cutoff=461 q=.72 gain=-8dB",
            "lp cutoff=5050",
        ],
    )
    track(
        "striker",
        osc(
            "The alarm wire snaps back across the two jaws",
            [
                "tri",
                {
                    "wave": "pulse",
                    "width": mod(0.1, "snap", 0.17),
                    "level": mod("-19dB", "snap", 15),
                },
                "sine ratio=1.997 level=-4dB",
                {"wave": "sine", "ratio": 3.019, "level": mod("-18dB", "snap", 13)},
                {"wave": "sine", "ratio": 5.04, "level": mod("-24dB", "snap", 19)},
                {"wave": "sine", "ratio": 8.077, "level": mod("-25dB", "snap", 16)},
                {"type": "noise", "level": mod("-39dB", "snap", 14)},
            ],
            ".42ms 44ms .62 6ms",
            filters=[{"kind": "lp", "cutoff": mod(880, "snap", 2.51), "q": 1.23}],
        ),
        -1.1,
        0.3,
        [
            "hp cutoff=92",
            "distbox kind=shredmaster gain=.48 tone=.54 mid=.42 mix=.4",
            "filter kind=peak cutoff=454 q=.8 gain=-6dB",
            "lp cutoff=4930",
        ],
    )
    track(
        "ballast",
        osc(
            "A second skin buckles under the pedal and snaps down to the fret",
            ["sine", "sine ratio=2.002 level=-3dB", "tri ratio=3 level=-18dB"],
            ".55ms 88ms .45 11ms",
        ),
        -1.9,
        0,
        ["hp cutoff=29", "lp cutoff=174"],
    )
    assert not parts, parts.keys()
    # Clear the first few milliseconds for the kick and the body of
    # the snare. Track the actual foot changes, not a metronome.
    for t in tracks:
        if t["name"] in (
            "viceL",
            "viceR",
            "axle",
            "spring",
            "latch",
            "ripcord",
            "wreck",
            "halo",
            "knife",
            "ratking",
            "jumper",
            "hook",
            "jawL",
            "jawR",
            "field",
            "toothrail",
            "filament",
            "throat",
            "shiver",
            "riser",
            "cam",
            "pawl",
            "catcher",
            "rotor",
            "sprag",
            "brake",
            "coast",
            "reed",
            "poacher",
            "ratchetbar",
            "crosscut",
            "spline",
            "detent",
            "broach",
            "keyway",
            "escapement",
            "vernier",
            "tappet",
            "spool",
            "mandrel",
            "recoil",
            "quench",
            "press",
            "tine",
            "corona",
            "winch",
            "pinion",
            "shutter",
            "striker",
        ):
            t["auto"] = {"stroke": {"points": envelope}}
            t["fx"].append(
                {
                    "type": "gain",
                    "gain": {
                        "value": "0dB",
                        "mod": [{"src": "auto.stroke", "amount": -8.3}],
                    },
                }
            )
    # Take the long slide out of the way of each intake.
    # Release the moving string under the low whistle.
    for name in ("viceL", "viceR", "axle", "wreck"):
        t = next(t for t in tracks if t["name"] == name)
        assert "intake" not in t["auto"]
        t["auto"]["intake"] = {
            "points": [["0b", 0]]
            + [
                [f"{240 + (slot + dt) / 4:.8f}b", y]
                for slot in (2, 10, 34)
                for dt, y in ((-0.81, 0), (-0.5, 1), (-0.06, 1), (0.47, 0))
            ]
        }
        t["fx"].append(
            {
                "type": "gain",
                "gain": {
                    "value": "0dB",
                    "mod": [{"src": "auto.intake", "amount": -13}],
                },
            }
        )
    # The string and the pipe come off the throttle as the
    # short teeth of Brake cut across the slide.
    for name, slots in (
        ("quench", (1, 4, 9, 11, 12, 22, 24, 26)),
        ("reed", (22, 24, 26)),
    ):
        t = next(t for t in tracks if t["name"] == name)
        assert "vent" not in t["auto"]
        t["auto"]["vent"] = {
            "points": [["0b", 0]]
            + [
                [f"{160 + (s + dt) / 4:.8f}b", v]
                for s in slots
                for dt, v in ((-0.52, 0), (-0.19, 1), (0.18, 1), (0.45, 0))
            ]
        }
        t["fx"].append(
            {
                "type": "gain",
                "gain": {"value": "0dB", "mod": [{"src": "auto.vent", "amount": -13}]},
            }
        )
    # Flick takes a bite out of the ringing note, after distortion.
    crown = sum(n for k, n in itertools.takewhile(lambda x: x[0] != "crown", FORM)) * 4
    for name, bar, slots in (("mandrel", 0, (3, 8)), ("recoil", 1, (0, 6, 10))):
        line = next(t for t in tracks if t["name"] == name)
        line["auto"]["flick"] = {
            "points": [["0b", 0]]
            + [
                [f"{crown + bar * 4 + (s + offset) / 4:.8f}b", value]
                for s in slots
                for offset, value in ((-0.32, 0), (-0.11, 1), (0.88, 1), (1.31, 0))
            ]
        }
        line["fx"].append(
            {
                "type": "gain",
                "gain": {"value": "0dB", "mod": [{"src": "auto.flick", "amount": -34}]},
            }
        )
    # Lean away from the snare on the last pass, but leave
    # the high point of the bend poking through after it.
    pick = next(t for t in tracks if t["name"] == "mandrel")
    pick["auto"]["lean"] = {
        "points": [["0b", 0]]
        + [
            [f"{crown + s / 4:.8f}b", v]
            for s, v in (
                (-0.25, 0),
                (0, 0.12),
                (1.75, 0.17),
                (3, 0.36),
                (4.52, 0.14),
                (5.46, 0.6),
                (6.08, 0.12),
                (6.71, 0.21),
                (7.32, 0.94),
                (8.11, 0.46),
                (9.07, 0.28),
                (10.48, 0.25),
                (12, 0.23),
                (13, 0.3),
                (13.52, 0.7),
                (14.5, 1),
                (15.62, 0),
                (16, 0.12),
                (22, 0.06),
                (26, 0.31),
                (27.58, 0),
                (33, 0),
                (34, 0.11),
                (35.5, 0.18),
                (38, 0.14),
                (39.3, 0.76),
                (40.11, 0),
                (47.8, 0),
                (48, 0.21),
                (54, 0.29),
                (55.47, 0.94),
                (56.04, 0.98),
                (56.7, 0.25),
                (58, 0.27),
                (59.23, 1),
                (60.14, 1),
                (61.03, 0.45),
                (62.5, 0.45),
                (63.75, 0),
            )
        ]
    }
    pick["fx"].append(
        {
            "type": "gain",
            "gain": {"value": "0dB", "mod": [{"src": "auto.lean", "amount": -13}]},
        }
    )
    # Pull the right-hand fifth back as C crosses it. Keep the pick
    # and the ringing string intact for the restart under Crownfall.
    right = next(t for t in tracks if t["name"] == "jawR")
    right["auto"]["crossing"] = {
        "points": [
            ["0b", 0],
            ["393b", 0],
            ["393.12b", 0.4],
            ["393.27b", 1],
            ["393.77b", 1],
            ["394b", 0],
        ]
    }
    right["fx"].append(
        {
            "type": "gain",
            "gain": {"value": "0dB", "mod": [{"src": "auto.crossing", "amount": -5.5}]},
        }
    )
    # Bring the lost C out of the chord on the three returns only.
    wire = next(t for t in tracks if t["name"] == "halo")
    wire["auto"]["glass"] = {
        "points": [["0b", 0]]
        + [
            [f"{beat + dt:g}b", v]
            for beat in (393, 402, 410)
            for dt, v in ((-0.125, 0), (0, 1), (0.24, 1), (0.49, 0))
        ]
    }
    wire["fx"].append(
        {
            "type": "gain",
            "gain": {"value": "0dB", "mod": [{"src": "auto.glass", "amount": 4.5}]},
        }
    )
    # Overblow the pipe against the broad low E. Shut the valve before
    # the pickup into bar eight. The stretched line is over by then.
    pipe = next(t for t in tracks if t["name"] == "reed")
    pipe["auto"]["bellows"] = {
        "points": [
            ["0b", 0],
            ["24.5b", 0],
            ["24.75b", 1],
            ["25b", 1],
            ["25.75b", 0.37],
            ["26.25b", 0.79],
            ["26.8b", 0],
            ["27.2b", 0.31],
            ["27.6b", 0],
        ]
    }
    pipe["fx"].append(
        {
            "type": "gain",
            "gain": {"value": "0dB", "mod": [{"src": "auto.bellows", "amount": 3.4}]},
        }
    )
    # The second turn has two cabinets but only one low string.
    # Keep the saw under both hands; trim the bite after the amps.
    turn = (sum(n for _, n in FORM) - 7) * 4
    for name, trim in (("jawR", -6.5), ("jawL", -5.5)):
        jaw = next(t for t in tracks if t["name"] == name)
        jaw["auto"]["catch"] = {
            "points": [
                ["0b", 0],
                [f"{turn}b", 0],
                [f"{turn + 1}b", 1],
                [f"{turn + 4}b", 1],
                [f"{turn + 4.5}b", 0],
            ]
        }
        jaw["fx"].append(
            {
                "type": "gain",
                "gain": {
                    "value": "0dB",
                    "mod": [{"src": "auto.catch", "amount": trim}],
                },
            }
        )
    # Let the winding run behind the two dry taps. The clutch
    # slips but the pitch keeps going, so the second starts on B.
    winch = next(t for t in tracks if t["name"] == "winch")
    # E has to punch through the last full cabinet. Back off
    # once the wire and the dry neck are playing on their own.
    winch["auto"]["pull"] = {"points": [["0b", 1], ["165b", 1], ["166b", 0]]}
    winch["fx"].append(
        {
            "type": "gain",
            "gain": {"value": "0dB", "mod": [{"src": "auto.pull", "amount": 5}]},
        }
    )
    winch["auto"]["slip"] = {
        "points": [
            ["0b", 0],
            *[
                [f"{(45 * BAR + dt) / 48:.8f}b", level]
                for dt, level in (
                    (54, 0),
                    (61, 1),
                    (71, 1),
                    (76, 0),
                    (82, 0),
                    (87, 0.78),
                    (95, 0.78),
                    (99, 0),
                    (111, 0),
                    (116, 0.76),
                    (119, 0.76),
                    (123, 0),
                )
            ],
        ]
    }
    winch["fx"].append(
        {
            "type": "gain",
            "gain": {"value": "0dB", "mod": [{"src": "auto.slip", "amount": -21.0}]},
        }
    )
    # Turn the last tap off with the left hand before the next three.
    tine = next(t for t in tracks if t["name"] == "tine")
    tine["auto"]["stop"] = {
        "points": [
            ["0b", 0],
            *[
                [f"{(34 * BAR + dt) / 48:.8f}b", level]
                for dt, level in (
                    (-38, 0),
                    (-32, 1),
                    (-1, 1),
                    (0, 0),
                    (2 * 192 + 116, 0),
                    (2 * 192 + 121, 1),
                    (2 * 192 + 132, 1),
                    (2 * 192 + 134, 0),
                    (2 * 192 + 145, 0),
                    (2 * 192 + 149, 1),
                    (2 * 192 + 156, 1),
                    (2 * 192 + 158, 0),
                    (3 * 192 - 12, 0),
                    (3 * 192 - 9, 1),
                    (3 * 192 - 1, 1),
                    (3 * 192, 0),
                )
            ],
        ]
    }
    tine["fx"].append(
        {
            "type": "gain",
            "gain": {"value": "0dB", "mod": [{"src": "auto.stop", "amount": -38.0}]},
        }
    )
    # Drop the jaws under Pawl's C and open them on the pick.
    press = next(t for t in tracks if t["name"] == "press")
    pawl_c = (
        sum(n for section, n in itertools.takewhile(lambda x: x[0] != "anvil", FORM))
        * BAR
        + 3 * BAR
        + 61
    )
    press["auto"]["catch"] = {
        "points": [
            ["0b", 0],
            *[
                [f"{(pawl_c + dt) / 48:.8f}b", level]
                for dt, level in ((-18, 0), (-11, 1), (-0.3, 1), (2, 0))
            ],
        ]
    }
    press["fx"].append(
        {
            "type": "gain",
            "gain": {"value": "0dB", "mod": [{"src": "auto.catch", "amount": -11.0}]},
        }
    )
    # 01's anvil dips twice per beat so the pick stays out front.
    rotor = next(t for t in tracks if t["name"] == "rotor")
    shear = sum(
        n for section, n in itertools.takewhile(lambda x: x[0] != "shear", FORM)
    )
    dips = [["0b", 0]]
    for half in range(8 * dict(FORM)["shear"]):
        for offset, depth in ((0, 1), (0.09, 1), (0.25, 0), (0.43, 0)):
            dips.append([f"{shear * 4 + half * 0.5 + offset:.5f}b", depth])
    rotor["auto"]["dip"] = {"points": dips}
    rotor["fx"].append(
        {
            "type": "gain",
            "gain": {"value": "0dB", "mod": [{"src": "auto.dip", "amount": -7}]},
        }
    )
    # A single continuous note across the slots of 09. Take away
    # the sustain, then cut each slot to the width of a pick.
    shutter = next(t for t in tracks if t["name"] == "shutter")
    apertures = [["0b", 0]]
    for turn in range(3):
        origin = (shear + 3 + 4 * turn) * BAR
        for step in TEETH:
            pos = origin + step * STEP
            # Leave the pickup pockets dark. The fast hand catches
            # the last flash itself, first at 169 and then at 160.
            width = min((22, 13, 7)[turn], 10 if step == 13 else 22)
            if turn == 0 and step == 3:
                pos += 12
                width = 15
            if turn == 1 and step == 10:
                width = 7
            if turn == 1 and step == 13:
                pos += 13
                width = 6
            if turn == 2 and step in (8, 13):
                pos += 9 if step == 8 else 4
                width = 5
            # The two short calls leap forward as the fifth shrinks.
            accent = (0.8125, 0.92, 0.99)[turn] if step in (3, 8, 13) else 0.8125
            for dt, depth in ((-1, 0), (1, accent), (width - 2, accent), (width, 0)):
                apertures.append([f"{(pos + dt) / 48:.8f}b", depth])
    assert all(
        float(x[0][:-1]) < float(y[0][:-1]) for x, y in itertools.pairwise(apertures)
    )
    shutter["auto"]["beam"] = {"points": apertures}
    shutter["fx"].append(
        {
            "type": "gain",
            "gain": {"value": "-32dB", "mod": [{"src": "auto.beam", "amount": 39.385}]},
        }
    )
    # Lift the pawl just before each kick and rim, not after it.
    # Let the actual hit trigger the hand-off to the unmuted part.
    opening = [["0b", 0]]
    # Open up for the returning slides and final brass B as well.
    release = set(hits)
    for bar in (8, 9, 10):
        release.add((shear + bar) * BAR + 5 * STEP + 1)
    release.update(((shear + 11) * BAR + 10 * STEP + 1, (shear + 3) * BAR + 15 * STEP))
    for a in sorted(release):
        if shear * BAR <= a < (shear + dict(FORM)["shear"]) * BAR:
            for dt, y in ((-8.6, 0), (-5.6, 1), (-0.7, 1), (0.1, 0)):
                opening.append([f"{(a + dt) / 48:.8f}b", y])
    assert all(
        float(x[0][:-1]) < float(y[0][:-1]) for x, y in itertools.pairwise(opening)
    )
    for t in tracks:
        if t["name"] in ("rotor", "sprag"):
            t["auto"]["open"] = {"points": opening}
            t["fx"].append(
                {
                    "type": "gain",
                    "gain": {
                        "value": "0dB",
                        "mod": [{"src": "auto.open", "amount": -14}],
                    },
                }
            )
    # 03 pulls the tape away from the ride. Here the winch lets
    # go before the hand and the kick and swells back between them.
    floor = sum(n for s, n in itertools.takewhile(lambda x: x[0] != "floor", FORM))
    motor = next(t for t in tracks if t["name"] == "riser")
    gaps = [["0b", 0]]
    for bar, slot in (
        (2, 4),
        (3, 4),
        (4, 4),
        (5, 4),
        (5, 10),
        (6, 12),
        (9, 10),
        (9, 13),
    ):
        for ds, v in ((-0.91, 0), (-0.55, 1), (0.4, 1), (0.94, 0)):
            gaps.append([f"{(floor + bar) * 4 + (slot + ds) / 4:.8f}b", v])
    motor["auto"]["release"] = {"points": gaps}
    motor["fx"].append(
        {
            "type": "gain",
            "gain": {"value": "0dB", "mod": [{"src": "auto.release", "amount": -17}]},
        }
    )
    start = sum(n for s, n in itertools.takewhile(lambda x: x[0] != "socket", FORM))
    enter = (start + 4) * 4
    leave = (start + dict(FORM)["socket"]) * 4
    # Finish the crossfade during the last popped note's release.
    old = next(t for t in tracks if t["name"] == "spring")
    old["auto"]["switchout"] = {
        "points": [
            ["0b", 0],
            # Bars 41–48: release the gate on the last quiet tail.
            ["172.85b", 0],
            ["175.8b", 0.09],
            ["179.8b", 0.24],
            ["183.85b", 1],
            ["191.42b", 1],
            ["191.50b", 0],
            # Keep the last two pops feeding the divider; cut the
            # output, then return during the release of the high B.
            ["238.3125b", 0],
            ["238.4375b", 1],
            ["239.46b", 1],
            ["239.62b", 0],
            [f"{enter - 0.015}b", 0],
            [f"{enter}b", 1],
            [f"{leave - 0.53}b", 1],
            [f"{leave - 0.50}b", 0],
        ]
    }
    old["fx"].append(
        {
            "type": "gain",
            "gain": {"value": "0dB", "mod": [{"src": "auto.switchout", "amount": -84}]},
        }
    )
    # Make room after the cabinets. Keep the low notes driving
    # Spring's octave divider even where the toms replace the thumb.
    for name, windows in (
        (
            "ivory",
            (
                (1.5, 2.75, 17.45, 17.95),
                (20.94, 21.38, 55.75, 56.75),
            ),
        ),
        *(
            (
                name,
                (
                    (5.3, 5.58, 5.93, 6.44),
                    (21.12, 21.46, 21.9, 22.49),
                    (37.05, 37.48, 37.84, 38.22),
                    (39.4, 39.85, 42.25, 43.25),
                    (50.25, 50.56, 50.95, 51.42),
                ),
            )
            for name in ("viceL", "viceR", "axle", "riser")
        ),
        # Pass the sliding fourth to the pick for the kick;
        # the bar catches up on the way to B.
        ("crosscut", ((57.04, 57.43, 61.5, 62.5),)),
        ("ratchetbar", ((39.31, 39.68, 40.18, 40.73), (57.04, 57.43, 61.5, 62.5))),
    ):
        t = next(t for t in tracks if t["name"] == name)
        assert "clutch" not in t.setdefault("auto", {})
        t["auto"]["clutch"] = {
            "points": [["0b", 0]]
            + [
                [f"{(floor + 8) * 4 + slot / 4:.8f}b", value]
                for window in windows
                for slot, value in zip(window, (0, 1, 1, 0), strict=True)
            ]
        }
        t["fx"].append(
            {
                "type": "gain",
                "gain": {
                    "value": "0dB",
                    "mod": [{"src": "auto.clutch", "amount": -84}],
                },
            }
        )
    return {
        "meta": {
            "album": "Rated for Violence",
            "track": 10,
            "title": "The Last Machine",
            "artist": "chirpers",
            "year": 2026,
        },
        "about": "The last machine still turning. Six blows answer A Thousand Teeth.",
        "tempo": TEMPO,
        "event_stable": True,
        "ceiling": "-1.1dB",
        "tail": "4s",
        "tracks": tracks,
        "master": {
            "fx": [
                "hp cutoff=28",
                "filter kind=peak cutoff=345 q=1 gain=-2.4dB",
                "compressor threshold=-14dB ratio=1.75 attack=22ms release=90ms makeup=2dB",
                "filter kind=highshelf cutoff=4100 gain=1.7dB",
                "gain gain=3.6dB",
                "limiter ceiling=-1.35dB release=73ms",
                "gain gain=2.75dB",
            ]
        },
    }


if __name__ == "__main__":
    out = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).resolve().parents[3] / "songs/chirpers17-t10.yaml"
    )
    out.write_text(json.dumps(build(), indent=2, ensure_ascii=False) + "\n")
