"""The Bell Foundry — hot metal, a triplet stomp and a straight rolling mill."""

import json
import sys
from collections import defaultdict
from pathlib import Path

TEMPO = 120
Q = 48
SWING, STRAIGHT = Q // 3, Q // 4
BAR = 4 * Q
FORM = [
    ("fire", 4),
    ("march", 12),
    ("blow", 8),
    ("anthem", 8),
    ("march2", 8),
    ("furnace", 8),
    ("roll", 12),
    ("ring", 8),
    ("anthem2", 12),
    ("hammer", 8),
    ("return", 8),
    ("gate", 4),
]
# The casting is the same in the two tools. The mill is four teeth to
# a beat, the hand hammers are three. The pulse does not change at the cut.
CAST = ("A1", "C2", "B1", "E2")
FIFTH = {
    "A1": "E2",
    "B1": "F#2",
    "C2": "G2",
    "D2": "A2",
    "E2": "B2",
    "F1": "C2",
    "G1": "D2",
    "Bb1": "F2",
}
TOWER = [("A1", "C4,E4,A4"), ("F1", "C4,E4,F4"), ("C2", "B3,E4,G4"), ("G1", "B3,D4,G4")]
AIR = [
    ((0, "E4", 5), (5, "A4", 3), (9, "B4", 2)),
    ((0, "C5", 6), (7, "B4", 2), (9, "G4", 3)),
    ((0, "E4", 3), (4, "G4", 2), (6, "B4", 4)),
    ((0, "A4", 6), (7, "G4", 2), (9, "E4", 2)),
]


# The four pitches from the opening of Gravity Knife. The bell maker
# finds the shape before the edge is sharpened on the straight grid.
EDGE = ("E4", "F4", "Bb4", "B4")


def up(n, octaves=1):
    return n[:-1] + str(int(n[-1]) + octaves)


def spell(events, end):
    words = []
    cursor = 0
    for at, n, dur, v, pm in sorted(events):
        assert cursor <= at < at + dur <= end, (at, n, dur, cursor)
        if at > cursor:
            words.append(f"R/{(at - cursor) / Q:.9f}b")
        if pm is not None:
            words.append(f"expr.pm={pm:.2f}")
        n, _, expr = n.partition("^")
        words.append(f"{n}/{dur / Q:.9f}b@{v:.3f}" + ("^" + expr if expr else ""))
        cursor = at + dur
    if cursor < end:
        words.append(f"R/{(end - cursor) / Q:.9f}b")
    return " ".join(words)


def write_parts():
    voices = defaultdict(list)
    pressure = []
    pos = 0
    for part, size in FORM:
        march = part in ("fire", "march", "march2", "return", "gate")
        opening = part == "fire"
        out = part == "gate"
        mill = part in ("roll", "hammer")
        anthem = part.startswith("anthem")
        back = part in ("return", "march2", "anthem2")
        for b in range(size):
            t = pos
            pos += BAR
            last = b == size - 1
            four = b % 4
            u = STRAIGHT if mill else SWING
            pressure.append(
                [
                    f"{t / Q:g}b",
                    (0.18, 0.60, 0.26, 0.78)[four]
                    if part != "furnace"
                    else 0.06 + 0.12 * b,
                ]
            )

            def put(name, tick, n, dur, v, pm=None, t=t):
                assert 0 <= tick < tick + dur <= BAR, (name, tick, n, dur)
                voices[name].append((t + tick, n, dur, v, pm))

            # Wedges and long notes belong to the same hand. Bass is allowed
            # to ring across the second mute; the right amp pinches the high fifth.
            hand = []

            def hit(s, n="A1", width=1, pm=0.9, v=0.87, hand=hand):
                hand.append((s, n, width, pm, v))

            def toll(s, n, dur=2, v=0.72, u=u, put=put):
                put("bronze", s * u, n, dur * u - 3, v)

            def horn(s, n, dur, v=0.81, u=u, put=put):
                put("bellows", s * u, n, dur * u - 2, v)

            def bow(tick, n, width, v=0.84, long=False, put=put):
                # A wide pull, then release the nail. Speed the stroke up
                # when the bowed rim has to make the triplet pickup.
                push = ".08>.47>.97>.75>.12" if long else ".74>.99>.22"
                tilt = "-1.5>-.62>0>0>0" if long else ".33>0>-.09"
                put("quench", tick, n + "^push=" + push + "^lift=" + tilt, width - 3, v)

            def race(s, n, d=1, v=0.9, bend="0", put=put):
                # Pick *before* the bell, release before the next blow.
                put("swarf", s * STRAIGHT, n + "^curl=" + bend, d * STRAIGHT - 3, v)

            def stamp(s, n, d=1, v=0.9, put=put):
                # Turn the hammer over. The flat face leaves a note;
                # the edge rings the anvil for just the attack.
                put(
                    "stamp",
                    s * SWING,
                    n + ("^face=.2" if d > 1 else "^face=.93"),
                    d * SWING - 5,
                    v,
                )

            if out and last:
                hit(0, "E2", 7, 0, 1)
                toll(0, "E4", 6, 0.84)
            elif march:
                # ONE-and TWO ... and-four. C gets to ring. On the second
                # pass, let the horns occupy the B and E without the guitars.
                hit(0, "A1", 1, 0.94, 1)
                hit(2, "A1", 1, 0.97, 0.78)
                hit(3, "C2", 2, 0.05, 0.99)
                if part == "march2" and four in (1, 3):
                    # The same high hammer catches three different falls.
                    # Push the C to D on the last pass and leave the next
                    # downbeat hanging in the air.
                    for j, n in enumerate(("E2", "D2", "C2" if b < 4 else "Bb1")):
                        if last and j > 0:
                            break
                        hit(5 + 2 * j, n, 2, 0.29 if j else 0, 0.96 - 0.06 * j)
                    if not last:
                        horn(10, "A2", 2, 0.89)
                elif four in (0, 2) or out:
                    hit(5, "A1", 1, 0.81, 0.8)
                    hit(7, "B1", 1, 0.48, 0.96)
                    hit(8, "A1", 1, 0.97, 0.72)
                    hit(10, "E2" if four == 0 or out else "G1", 2, 0.16, 0.98)
                elif four == 1:
                    if part == "return" and b < 4:
                        # Let the synth take over the horn's upbeat.
                        put("bellows", 6 * u, "B2", 7, 0.81)
                    else:
                        horn(6, "B2", 2)
                        horn(8, "A2", 1, 0.72)
                    horn(10, "E3", 2, 0.93)
                    hit(11, "E2", 1, 0.72, 0.94)
                elif not last:
                    hit(6, "A1", 2, 0.45, 0.99)
                    hit(9, "Bb1", 2, 0.26, 0.95)
                if four == 0:
                    for j, s in enumerate((0, 3, 7, 10)):
                        toll(s, up(CAST[j], 2), 2, 0.76 if j != 1 else 0.86)
                elif four == 2 and not opening:
                    for j, s in enumerate((0, 3, 7, 10)):
                        horn(
                            s,
                            up(CAST[j]),
                            1 if part == "return" and b < 4 else 2,
                            0.72 + 0.04 * j,
                        )
                if four == 3 and not last:
                    toll(9, "Bb3", 2, 0.7)
                if back and four in (0, 1):
                    put("flame", 0, "E4" if not four else "G4", 2 * Q, 0.73)
                if part == "return" and b < 4:
                    # Turn the furnace chords inside out. The high
                    # string used to be the root. Repeat it alone
                    # across three, then clear beat four for the snare.
                    bottom = ("E4", "D4", "C4", "B3")[b]
                    top = ("A4", "G4", "E4", "E4")[b]
                    put("lip", 5 * u, bottom + "," + top, u - 3, 0.95)
                    put("tongue", 7 * u, top, u - 4, 0.97)
                if part == "return" and b >= 4:
                    # The foundry bell takes over the triplet pickups as the
                    # drums go straight, then both lock on the open fifth.
                    for j, s in enumerate((2, 5, 8, 11)):
                        put("wire", s * u, ("A3", "C4", "B3", "E4")[j], u - 1, 0.84)
                if part == "return" and four in (2, 3):
                    # Answer track 2, in the new shuffle: push the four notes up.
                    for j, n in enumerate(("F#4", "G4", "B4", "C5")):
                        put(
                            "flame",
                            (0, 2, 3, 5)[j] * u,
                            n,
                            # Release G before the backbeat in the inverted
                            # passage, but keep the wire entrance legato.
                            ((2, 1, 1, 1) if b < 4 else (2, 1, 2, 2))[j] * u
                            - (8 if b < 4 and j == 1 else 3),
                            0.8,
                        )
            elif part == "blow":
                # Stamp B Bb A on beat three. Answer on four with the
                # same notes, two octaves down. Then move the answer
                # to the front of the bar and turn the bow against it.
                root = ("A1", "G1", "F1", "E2")[four]
                for j in (0, 1, 4) if b < 4 or last else (0,):
                    hit(j, root, 1, 0.88, 1 if j in (0, 4) else 0.78)
                falls = ("B1", "Bb1", "A1")
                if b < 4:
                    horn(0, up(root), 2, 0.86)
                    for j, n in enumerate(falls):
                        stamp(6 + j, up(n, 2), 1, 0.98 - 0.06 * j)
                        if four < 3:
                            hit(9 + j, n, 1, 0.52, 0.97 - 0.06 * j)
                    if four == 3:
                        stamp(9, "A4", 2, 0.95)
                elif not last:
                    for j, n in enumerate(falls):
                        hit(5 + j, n, 1, 0.54, 0.97 - 0.06 * j)
                        bow(
                            (2 + j) * u,
                            ("A3", "Bb3", "B3")[j],
                            u,
                            0.87 + 0.05 * j,
                        )
                        stamp(9 + j, up(n, 2 if b != 6 else 3), 1, 0.96 - 0.05 * j)
                else:
                    # Let the first two blows hang unanswered. Keep the
                    # last quarter for the snare, then land on A.
                    put("flame", Q // 2, up(root, 2), Q + 12, 0.74)
                    for j, n in enumerate(falls[:2]):
                        stamp(6 + j, up(n, 3), 1, 0.96 - 0.07 * j)
            elif anthem:
                root, notes = TOWER[four]
                if back and 4 <= b < 8:
                    # Remove the flying melody for four bars. Four curved
                    # strokes against three square blows, the strings coming
                    # back from the far side of the beat.
                    if not four:
                        toll(0, "A4", 4, 0.82)
                    for j, q in enumerate((0, 4, 8)):
                        if four == 3 and j > 0:
                            break
                        if four or not j:
                            hit(
                                q,
                                root if not j else "A1",
                                2,
                                0.22 if not j else 0.91,
                                1 if not j else 0.88,
                            )
                    if four == 3:
                        # The same four pitches as track 5, briefly in its
                        # rhythm. Leave a beat between the ring and the band.
                        for j, k in enumerate((0, 2, 5, 6)):
                            bow(
                                k * STRAIGHT,
                                EDGE[j],
                                (2, 3, 1, 5)[j] * STRAIGHT,
                                0.93,
                                j == 3,
                            )
                    else:
                        for j, k in enumerate((0, 3, 6, 9)):
                            n = up(CAST[(j + four) % 4], 3)
                            bow(k * u, n, 3 * u, 0.9 if not j else 0.78, j % 2 == 0)
                        if four == 1:
                            put("nave", 6 * u, notes, 5 * u, 0.68)
                        if four == 2:
                            toll(8, "E5", 3, 0.76)
                else:
                    # Let the odd bars ring. In the low-bell replies,
                    # shut the fifth early; reinforce only two and four.
                    replying = back and b in (1, 3)
                    hit(0, root, 2 if replying else 5, 0, 1)
                    if not replying:
                        hit(5, root, 1, 0.85, 0.7)
                        hit(6, root, 3, 0.08, 0.95)
                    else:
                        hit(3, root, 2, 0.48, 1)
                        hit(9, "G1" if b == 1 else "E2", 2, 0.16, 0.97)
                    if not last and not replying:
                        hit(10, "G1" if four % 2 else "A1", 2, 0.71, 0.87)
                    for j, (s, n, width) in enumerate(AIR[four]):
                        put("flame", s * u, n, width * u - 4, 0.91 if not j else 0.74)
                    if not back:
                        put("nave", 0, notes, 3 * Q + 8, 0.56)
                        if not four % 2:
                            toll(0, up(root, 2), 4, 0.64)
                    elif four % 2:
                        # Low organ answers the hanging high bell. Break the
                        # chord on the repeat and let the tapped string run up.
                        put("nave", 0, notes, 2 * Q - 5, 0.76)
                        if b < 4:
                            # A lower tower answers the previous four
                            # chimes in two. The organ stops on three.
                            for j, k in enumerate((6, 9)):
                                toll(
                                    k,
                                    ("A3", "C4", "B3", "E4")[2 * (four // 2) + j],
                                    2,
                                    0.9 - 0.08 * j,
                                )
                        else:
                            for j, k in enumerate((6, 8, 10)):
                                put("wire", k * u, notes.split(",")[j], 2 * u - 2, 0.92)
                            if not last:
                                for j, n in enumerate(("B3", "Bb3", "A3")):
                                    stamp(9 + j, n, 1, 0.93 - 0.05 * j)
                    else:
                        for j, k in enumerate((0, 3, 7, 10)):
                            toll(
                                k,
                                up(CAST[j if b < 4 else 3 - j], 3),
                                2,
                                0.71 if j else 0.86,
                            )
            elif part == "furnace":
                # A bell without an amp. Its own pitch becomes a slowly
                # opening electronic reed; a tapped string answers the ring.
                if b < 4:
                    n = up(CAST[b], 2)
                    toll(0, n, 4, 0.61)
                    # Stretch the fast exchange in the ring over four
                    # bars. The clean player's bottom string falls away;
                    # the synth catches just the top on beat three.
                    top = ("E4", "D4", "C4", "B3")[b]
                    root = ("A3", "G3", "E3", "E3")[b]
                    put("mould", 2 * u, root + "," + top, u - 4, 0.73 + 0.045 * b)
                    put("rim", 6 * u, top, (4 if b else 2) * u - 4, 0.66 + 0.052 * b)
                    # Shut the reed one triplet before the synth takes
                    # the top note. Don't fill that gap with a cymbal.
                    horn(3, up(n, -1), 2, 0.32 + 0.062 * b)
                    if b:
                        bow(6 * u, up(n), 5 * u, 0.52 + 0.065 * b, True)
                    else:
                        put("wire", 8 * u, n, 3 * u, 0.52)
                elif not last:
                    for j, s in enumerate((0, 3, 7, 10)[: b - 2]):
                        put("wire", s * u, up(CAST[j]), u, 0.8)
                        if b >= 5:
                            hit(s, CAST[j], 1, 0.93, 0.74 + 0.03 * j)
                    if b == 4:
                        put("mould", 0, "E3,A3", 2 * u - 2, 0.94)
                        put("rim", 0, "A3", 2 * u - 3, 0.89)
                    put("wash", 0, "A2", BAR - 4, 0.34 + 0.07 * b)
                else:
                    toll(0, "E4", 1, 0.85)
                if b < 4 or last:
                    continue
            elif mill:
                # Two gears. Keep the Tempest drum on the original
                # wheel even when the bass player steals its first half.
                wheel = (0, 4, 9, 13)
                for j, s in enumerate(wheel):
                    if not (part == "hammer" and last and s >= 8):
                        put("press", s * u, "F#2" if j % 2 else "A2", 13, 0.68)
                if part == "roll":
                    # Let the mill turn under the tune from the first
                    # refrain. Each long triplet line becomes three
                    # strokes landing on four. The low brass reads them backwards.
                    air = [n for _, n, _ in AIR[four]]
                    for j, s in enumerate(wheel):
                        n = CAST[j] if four != 3 else ("A1", "C2", "Bb1", "E2")[j]
                        hit(
                            s,
                            n,
                            1 if j < 2 or last or (b < 8 and j == 2) else 2,
                            0.28 if j else 0.74,
                            1,
                        )
                    if b < 4:
                        # The last stroke of the high line catches a
                        # bent string. First approach from below, then
                        # release the bend from the other side.
                        start = ("Bb4", "F#4", "C5", "F4")[b]
                        slide = "0>0>.86>1" if b < 2 else "0>0>-.86>-1"
                        put("tongs", 11 * u, start + "^pull=" + slide, 6, 0.97)
                        for j, s in enumerate((2, 6, 12)):
                            put(
                                "flame",
                                s * u,
                                air[j],
                                (2 if j == 1 else 1) * u - 3,
                                0.96 - 0.04 * j,
                            )
                        hit(8, "A1", 1, 0.96, 0.87)
                        if not four % 2:
                            hit(15, "A1", 1, 0.98, 0.6)
                    elif b < 8:
                        # The horn answers in contrary motion. Two falls,
                        # two scoops. Hand the landing to the long pipe.
                        key = ("F2", "Db3", "Eb2", "Ab2")[four]
                        curl = "0>0>-.8>-1" if four < 2 else "0>0>.8>1"
                        put("valve", 11 * u, key + "^curl=" + curl, 7, 0.97)
                        for j, s in enumerate((2, 6, 12)):
                            if b == 7 and j < 2:
                                continue
                            horn(
                                s,
                                up(air[2 - j], -2),
                                1 if j != 1 else 2,
                                0.86 + 0.035 * j,
                            )
                        if b != 7:
                            hit(8, "A1", 1, 0.94, 0.86)
                        if b == 6:
                            hit(15, "A1", 1, 0.95, 0.66)
                    elif not last:
                        # Contract to one bar. Two voices converge on
                        # the middle pitch, then cross. Hold beat four.
                        for j, s in enumerate((2, 6, 12)):
                            if j != 2:
                                put("flame", s * u, air[j], u - 3, 0.97)
                            if j:
                                horn(s, up(air[2 - j], -2), 1, 0.94)
                        for j, s in enumerate((0, 4, 14)):
                            put("wire", s * u, ("A3", "E4", "A3")[j], u - 2, 0.85)
                    else:
                        # The picked bass has the last word. Bow out
                        # on an E, with two empty slots before the bell.
                        put("flame", u, "A4", u - 2, 0.9)
                        horn(9, "E2", 1, 0.95)
                    if b in (7, 11):
                        # The bass is already running ahead of the
                        # presses. Once on C B, again on C B E.
                        for j, s in enumerate((3, 6, 12)[: 2 if b == 7 else 3]):
                            race(s, up(CAST[j + 1]), 1, 0.82)
                else:
                    # 3+3+2, a snare, and a reply. The bass takes
                    # the front half and the air column finishes it.
                    # Follow the first stroke into the gap, not through it.
                    pattern = CAST if four < 2 else CAST[::-1]
                    if b < 4:
                        for j, s in enumerate((0, 3, 6)):
                            race(s, pattern[j], (2, 2, 1)[j], 1 if j == 0 else 0.91)
                        if not four:
                            horn(9, up(pattern[3]), 3, 0.94)
                            hit(13, pattern[3], 2, 0.23, 1)
                        elif four == 1:
                            hit(9, "E2", 2, 0.25, 1)
                            for j, s in enumerate((11, 13, 15)):
                                race(s, ("E3", "B2", "A2")[j], 1, 0.91)
                        elif four == 2:
                            toll(0, "E4", 2, 0.85)
                            hit(9, "A1", 2, 0.14, 1)
                            horn(13, "A2", 3, 0.93)
                        else:
                            # A whole beat of air before the stamp.
                            race(9, "A2", 3, 0.98, "0>0>-5>-12")
                        # The kick follows the first stroke alone.
                        put("kick", 0, "k", 7, 0.98)
                        if four in (1, 2):
                            hit(2, "A1", 1, 0.96, 0.74)
                            hit(5, "A1", 1, 0.96, 0.74)
                    else:
                        # The low guitars reclaim the four. Run a
                        # sixteenth early above them, now up an octave.
                        for j, s in enumerate(wheel):
                            if last and j >= 2:
                                break
                            # The whole wall comes down on A and B, too.
                            hit(
                                s,
                                CAST[j],
                                3 if not last and j in (1, 3) else 2,
                                0.1 if j % 2 else 0.18,
                                1,
                            )
                        for j, s in enumerate((3, 6, 12)):
                            if last and j == 2:
                                break
                            race(s, up(CAST[j + 1]), 1 if j < 2 else 2, 0.95)
                        if not last:
                            if four != 1:
                                hit(2, "A1", 1, 0.98, 0.76)
                                hit(11, "A1", 1, 0.98, 0.76)
                            if four in (0, 2):
                                horn(5, "E3" if not four else "B2", 2, 0.9)
                            if four == 1:
                                horn(10, "E3", 2, 0.83)
                                race(15, "A2", 1, 0.88)
                            if four == 2:
                                toll(0, "A3", 3, 0.84)
                        else:
                            # Let the snare speak alone; return the shuffle
                            # an eighth triplet late, then run into the A.
                            for j, s in enumerate((7, 9, 11)):
                                put(
                                    "wire",
                                    s * SWING,
                                    ("E3", "B2", "C3")[j],
                                    SWING - 2,
                                    0.88,
                                )
            else:
                # Ring changes: the first bell walks through the other three.
                for j, s in enumerate((0, 3, 6, 9)):
                    n = CAST[(j + four) % 4]
                    tail = b >= 5
                    toll(s, up(n, 2), 1 if tail else 2, 0.77)
                    if b >= 4:
                        catch = tail and j % 2
                        hit(
                            s,
                            n,
                            1 if tail else 2,
                            0.52 if catch else 0.18,
                            0.94 if catch else 0.99 if tail else 0.93,
                        )
                        if tail:
                            # Hang E and C off the last triplet. Bring D
                            # and B forward so three and one land alone.
                            # Trade pairs, then individual notes.
                            # Leave the A to the refrain.
                            tapped = (
                                (b == 5 and j < 2)
                                or (b == 6 and j >= 2)
                                or (last and j % 2 == 0)
                            )
                            note = ("E4", "D4", "C4", "B3")[j]
                            put(
                                "wire" if tapped else "flame",
                                (s + 2 - j % 2) * u,
                                note if tapped else up(note),
                                12 if j % 2 else 8,
                                0.98 if tapped else 0.96,
                            )
                        elif j % 2 == b % 2:
                            hit(s + 2, "A1", 1, 0.97, 0.76)
                    elif j % 2 == 1 and b in (1, 2):
                        put(
                            "wire",
                            (s + 2) * u,
                            up(CAST[(j + four + 1) % 4], 2),
                            u - 3,
                            0.81,
                        )
                    elif j % 2 == 0:
                        hit(s, "A1", 1, 0.92, 1)
                if four == 3:
                    put("wash", 0, "E3", BAR - 4, 0.65)
            # Give the guitars separate picks and downstroke lengths. The sub
            # moves only on the most important accents; it never copies the roll.
            for j, (s, n, width, pm, v) in enumerate(sorted(hand)):
                if part == "return" and b < 4:
                    if s in (5, 8):
                        continue
                    if s in (3, 6, 7):
                        width = 1
                at = s * u
                long = pm <= 0.18
                left = n + "," + FIFTH[n] if long else n
                right = left + "," + up(n) if long and width >= 3 else left
                length = u * width - (2 if long else 4)
                if part == "return" and b < 4 and s in (2, 6):
                    length = 6
                if part == "ring" and b >= 5 and s in (3, 9):
                    length = 7
                put("left", at, left, length, v, pm)
                put("right", at, right, length - 1, v - 0.02, min(1, pm + 0.035))
                # The two clipped guitar replies have no kick or bass.
                # Give the front of the next note to the picked bass alone.
                if part == "hammer" and b < 4 and s in (2, 5):
                    continue
                put("bass", at, n, length, v - 0.04)
                closing = part == "hammer" and b >= 4 and s in wheel
                if v >= 0.93 and not opening and not out and (not mill or closing):
                    put("weight", at, n, min(length + 1, 2 * u), 0.78)
                if not (opening and not b and s < 5):
                    put("kick", at, "k", 7, v)
            if out and last:
                continue
            if opening and b == 0:
                continue
            # Two and four, except when the press hits half time. Mill hats
            # march in eighths; the bell walks in threes above straight feet.
            quenching = part == "anthem2" and 4 <= b < 8
            half = part in ("ring", "hammer", "furnace") or quenching
            for beat in (2,) if half else (1, 3):
                if not (last and beat == 3 and march):
                    put("snare", beat * Q + 2, "s", 12, 0.98)
            if four == 1 and not half and part != "roll":
                put("snare", 2 * Q + u, "g", 6, 0.37)
            for beat in range(4):
                if (
                    (beat == 0 and not four)
                    or (last and beat >= 2)
                    or (quenching and four == 3 and beat >= 2)
                ):
                    continue
                cym = "rb" if anthem else "h2" if not mill else "rd"
                put("teeth", beat * Q, cym, 10, 0.77)
                if not half:
                    put(
                        "teeth",
                        beat * Q
                        + (
                            2 * u
                            if not mill and not (part == "return" and b >= 4)
                            else Q // 2
                        ),
                        "h" if not anthem else "rd",
                        8,
                        0.54,
                    )
            if four == 0:
                put("bellplate", 0, "c" if not b else "x", 22, 0.92)
            if quenching and four in (0, 2):
                for j, k in enumerate((2, 5, 8, 11)):
                    put(
                        "skins",
                        k * u,
                        ("t1", "t2", "t3", "ft")[j],
                        u - 4,
                        0.58 + 0.06 * j,
                    )
            if four == 2 and march:
                put("bellplate", 7 * u, "st", 10, 0.7)
            if last and not march and part != "blow":
                for j, s in enumerate((0, 2, 3, 4, 5)):
                    if part == "ring":
                        continue
                    if part == "roll" and s in (2, 3):
                        continue
                    if part == "hammer" and s in (0, 3, 5):
                        continue
                    put(
                        "skins",
                        2 * Q + s * SWING,
                        ("t1", "t2", "t2", "t3", "ft")[j],
                        9,
                        0.74 + 0.05 * j,
                    )
            if not mill and not half and four == 1 and part != "blow":
                put("press", 2 * Q, "D2", 6 if part == "return" and b < 4 else 14, 0.77)
    return voices, pos, pressure


def build():
    lanes, end, pressure = write_parts()
    tracks = []

    def track(name, patch, gain, pan=0, fx=(), **kw):
        tr = {
            "name": name,
            "patch": patch,
            "score": spell(lanes.pop(name), end),
            "gain": f"{gain}dB",
            "pan": pan,
            **kw,
        }
        if fx:
            tr["fx"] = list(fx)
        tracks.append(tr)

    def mod(base, src, amt):
        return {"value": base, "mod": [{"src": src, "amount": amt}]}

    def synth(about, layers, amp, **kw):
        return {"about": about, "synth": {"layers": layers, "amp": amp, **kw}}

    for name, side, gain, pan, pick, mic, seed in [
        ("left", "l", 3.8, -0.88, 0.114, 0.32, 53),
        ("right", "r", 6.5, 0.88, 0.165, 0.49, 107),
    ]:
        patch = {
            "extends": f"ct-wall-stop-{side}-2 fx.2.tight=96 fx.6.mix=0 fx.7.mic={mic} layers.0.pick={pick}"
        }
        track(
            name,
            patch,
            gain,
            pan,
            [
                "hp cutoff=79",
                "filter kind=peak cutoff=275 q=1 gain=-1.7dB",
                "filter kind=peak cutoff=2900 q=1.3 gain=-2.1dB",
            ],
            seed=seed,
        )
    track("bass", "m8-bass-dist", 9, fx=["hp cutoff=41", "lp cutoff=3100"])
    # A picked bridge bass and a pulse two octaves above it. Let go
    # of the clank in 90 ms; leave the fundamental between the jaws.
    swarf = synth(
        "A curl of hot steel. Clank at the top of a bass note.",
        [
            {
                "type": "ebass",
                "ebass": {
                    "kind": "rick4001",
                    "attack": 0.91,
                    "body": 0.63,
                    "spread": 0.47,
                    "tone": 0.85,
                    "growl": 0.73,
                    "mute": 0.26,
                },
            },
            {
                "wave": "pulse",
                "width": mod(0.22, "env.chip", 0.19),
                "ratio": 4.003,
                "level": "-16dB",
            },
            "sine level=-9dB",
        ],
        "1ms 150ms .78 21ms",
        pitch=mod(0, "expr.curl", 1),
        env={"chip": "1ms 89ms 0 15ms"},
        filters=[{"kind": "lp", "cutoff": mod(1100, "env.chip", 2.22), "q": 0.86}],
    )
    track(
        "swarf",
        swarf,
        -8.4,
        0,
        [
            "hp cutoff=39",
            "distbox kind=guvnor gain=.52 tight=.42 mid=.38 tone=.77 mix=.54",
            "filter kind=peak cutoff=358 q=1.1 gain=-4.9dB",
            "filter kind=peak cutoff=1260 q=.9 gain=2.1dB",
            "lp cutoff=4180",
            {"type": "gain", "gain": mod("0dB", "auto.teeth", -2.7)},
        ],
        auto={
            "teeth": {
                "points": [
                    ["0b", 1],
                    ["319.9b", 1],
                    ["320b", 0],
                    ["335.9b", 0],
                    ["336b", 0.83],
                    ["352b", 0.83],
                ]
            }
        },
        seed=131,
    )
    track(
        "weight",
        synth(
            "Unison under the hammer.",
            ["sine", "sine ratio=2 level=-12dB"],
            "3ms 120ms 0.42 36ms",
        ),
        -11,
        fx=[
            {
                "type": "pump",
                "on": "kick",
                "depth": "-5dB",
                "attack": "1ms",
                "release": "90ms",
            }
        ],
    )
    for name, gain, pan in [
        ("kick", 3, 0),
        ("snare", 6.5, -0.03),
        ("teeth", -0.5, 0.21),
        ("bellplate", -1, -0.26),
        ("skins", -2.5, 0.07),
    ]:
        track(name, "metal-kit-punch", gain, pan, out="kit")
    track("press", "synthdrum-tempest", -7, -0.12, ["hp cutoff=90", "lp cutoff=4300"])
    # The pressure wave modulates pulse width rather than volume. When a
    # long note turns, the resonances of the body move in opposite directions.
    brass = synth(
        "Air under the mould. A splayed pulse with a brass saw tongue.",
        [
            {"wave": "pulse", "width": mod(0.44, "lfo.wind", 0.29)},
            "saw ratio=2.007 level=-8dB",
            "sine ratio=0.5 level=-14dB",
        ],
        "12ms 195ms 0.75 48ms",
        lfo={"wind": {"wave": "triangle", "rate": "2.6hz"}},
        env={"lip": "6ms 135ms 0.08 34ms"},
        pitch=mod(0, "env.lip", -2.6),
        filters=[{"kind": "lp", "cutoff": mod(870, "env.lip", 2.1), "q": 1.3}],
    )
    track(
        "bellows",
        brass,
        -14.5,
        0.065,
        [
            {
                "type": "filterbank",
                "kind": "moog914",
                "odd_even": mod(-0.62, "auto.pressure", 1.16),
                "tilt": 0.21,
                "resonance": 0.75,
                "drive": 0.48,
                "spread": 0.45,
                "mix": 0.82,
            },
            "hp cutoff=139",
            "filter kind=peak cutoff=208 q=1.5 gain=-2.8dB",
            # Only thin the sustained brass where it masks the toll.
            {
                "type": "filter",
                "kind": "peak",
                "cutoff": 351,
                "q": 1.08,
                "gain": mod("0dB", "auto.space", -5.6),
            },
            "lp cutoff=4750",
        ],
        auto={
            "pressure": {"points": pressure},
            "space": {
                "points": [
                    ["0b", 0],
                    ["15.92b", 0],
                    ["16b", 0.86],
                    ["63b", 0.86],
                    ["64b", 0.35],
                    ["127b", 0.35],
                    ["128b", 0.7],
                    ["160b", 1],
                    ["192b", 1],
                    ["193b", 0.4],
                    ["351b", 0.4],
                    ["352b", 0],
                ]
            },
        },
    )
    bell = synth(
        "A cast bell stopped by hand at each pickup.",
        [
            {
                "type": "bell",
                "bell": {
                    "kind": "church",
                    "mass": 0.73,
                    "clapper": 0.74,
                    "swing": 0.37,
                    "body": 0.68,
                    "decay": "2.9s",
                    "damp": 0.16,
                    "spread": 0.64,
                    "sparkle": 0.57,
                },
            }
        ],
        "1ms 190ms 0.62 285ms",
    )
    track(
        "bronze",
        bell,
        -4,
        -0.042,
        [
            "hp cutoff=305",
            # Damp the body, not the edge of the clapper. The opening
            # tolls and the open fifth at the gate use the full bell.
            {
                "type": "filter",
                "kind": "peak",
                "cutoff": 393,
                "q": 1.04,
                "gain": mod("0dB", "auto.damper", -5.4),
            },
            "lp cutoff=6600",
            "reverb kind=hall decay=1.45s mix=0.13 predelay=21ms",
        ],
        auto={
            "damper": {
                "points": [
                    ["0b", 0],
                    ["32b", 0],
                    ["33b", 0.29],
                    ["127b", 0.29],
                    ["159b", 1],
                    ["192b", 1],
                    ["239b", 0.85],
                    ["240b", 1],
                    ["271b", 1],
                    ["272b", 0.67],
                    ["320b", 0.67],
                    ["350b", 0],
                ]
            }
        },
    )
    stamp = synth(
        "A bronze bell struck against a steel block, turned over for a softer second face.",
        [
            {
                "type": "worldmallet",
                "worldmallet": {
                    "kind": "bianzhong",
                    "mallet": 0.87,
                    "damp": 0.67,
                    "shimmer": 0.42,
                    "resonator": 0.57,
                    "hall": 0.04,
                    "spread": 0.32,
                },
            },
            {
                "type": "scrap",
                "scrap": {
                    "kind": "anvil",
                    "strike": 0.78,
                    "decay": 0.32,
                    "rattle": 0.17,
                    "size": 0.46,
                    "grit": 0.27,
                    "spread": 0.43,
                },
                "level": mod("-24dB", "expr.face", 12),
            },
            "sine level=-8dB",
        ],
        "1ms 78ms .41 16ms",
        env={"flick": "1ms 36ms 0 8ms"},
        filters=[{"kind": "lp", "cutoff": mod(2150, "env.flick", 1.84), "q": 0.73}],
    )
    track(
        "stamp",
        stamp,
        -4.4,
        0.16,
        [
            "hp cutoff=177",
            "filter kind=peak cutoff=370 q=1.2 gain=-3dB",
            "filter kind=peak cutoff=2030 q=.91 gain=2.7dB",
            "compressor threshold=-17dB ratio=2 attack=10ms release=48ms makeup=2dB",
            "lp cutoff=7200",
        ],
        seed=214,
    )
    track(
        "wire",
        "tapstick-chapman",
        -6,
        0.28,
        [
            "hp cutoff=195",
            "lp cutoff=5200",
            {"type": "gain", "gain": mod("0dB", "auto.catch", 1.2)},
        ],
        auto={
            "catch": {
                "points": [
                    ["0b", 0],
                    ["260b", 0],
                    ["260.5b", 1],
                    ["271.875b", 1],
                    ["272b", 0],
                ]
            }
        },
    )
    track(
        "flame",
        "guitarsynth-synthaxe",
        -7,
        -0.18,
        [
            "hp cutoff=280",
            "delay time=1/8 feedback=0.22 mix=0.16",
            "lp cutoff=5900",
            {"type": "gain", "gain": mod("0dB", "auto.hurl", 5.1)},
        ],
        auto={
            "hurl": {
                "points": [
                    ["0b", 0],
                    ["191b", 0],
                    ["192b", 1],
                    ["207.5b", 1],
                    ["208b", 0],
                    ["223b", 0],
                    ["224b", 0.88],
                    ["235b", 0.88],
                    ["236b", 0],
                    ["260b", 0],
                    ["260.5b", 1],
                    ["271.875b", 1],
                    ["272b", 0],
                ]
            }
        },
    )
    track("nave", "pipe-organ", -2.4, 0.11, ["hp cutoff=364", "lp cutoff=3250"])

    # Bow bronze and steel together. The pulse holds the pitch while the
    # cymbal goes inharmonic. Push both friction models with the same bow.
    def rim(kind, body, level):
        return {
            "type": "friction",
            "friction": {
                "kind": kind,
                "bow": mod(0.13, "expr.push", 0.86),
                "bend": 0,
                "formant": mod(0.16, "expr.push", 0.71),
                "rosin": 0.49,
                "body": body,
                "decay": 0.49,
            },
            "level": level,
        }

    hot = synth(
        "Bowed clapper and rim, reinforced by a pressure-controlled pulse.",
        [
            rim("nailviolin", 0.77, "-1dB"),
            rim("bowcymbal", 0.58, "-9dB"),
            {"wave": "pulse", "level": "-9dB", "width": mod(0.23, "expr.push", 0.23)},
            "sine ratio=0.5 level=-13dB",
        ],
        "4ms 135ms .79 25ms",
        pitch=mod(0, "expr.lift", 1),
    )
    track(
        "quench",
        hot,
        -10,
        0.06,
        [
            "hp cutoff=328",
            "filter kind=peak cutoff=2900 q=1.1 gain=-2.7dB",
            "lp cutoff=6100",
            "plate kind=lex224 decay=0.34 damp=0.49 mix=0.11",
        ],
    )
    track("wash", "chime-waterphone", -2, -0.24, ["hp cutoff=410", "lp cutoff=5400"])
    track(
        "mould",
        {"extends": "m8-clean-2 fx.0.mix=0.04 fx.1.mix=0 fx.2.mix=0.045"},
        -2.2,
        -0.32,
        ["hp cutoff=136", "lp cutoff=5650"],
        seed=135,
    )
    track(
        "rim",
        "guitarsynth-synthaxe",
        -6.6,
        0.26,
        [
            "hp cutoff=176",
            "lp cutoff=4900",
            "plate kind=lex224 decay=0.27 damp=0.6 mix=0.08",
        ],
        seed=236,
    )
    track(
        "lip",
        {"extends": "m8-clean-2 fx.0.mix=0.04 fx.1.mix=0 fx.2.mix=0"},
        2.2,
        -0.28,
        ["hp cutoff=190", "lp cutoff=5650"],
        seed=145,
    )
    track(
        "tongue",
        "guitarsynth-synthaxe",
        -0.4,
        0.27,
        ["hp cutoff=265", "lp cutoff=5200"],
        seed=246,
    )
    track(
        "tongs",
        {
            "extends": "m8-gojira layers.0.pick=0.186 layers.0.pickup=0.23 fx.0.gain=0.6",
            "synth": {"pitch": mod(0, "expr.pull", 1)},
        },
        -9.3,
        0.19,
        ["hp cutoff=290", "lp cutoff=5600"],
        seed=158,
    )
    track(
        "valve",
        synth(
            "A short lip bend, same pulse and split saw as the bellows.",
            brass["synth"]["layers"],
            "3ms 55ms 0.68 15ms",
            lfo=brass["synth"]["lfo"],
            env={"lip": "3ms 46ms 0.17 12ms"},
            pitch=mod(0, "expr.curl", 1),
            filters=brass["synth"]["filters"],
        ),
        -8.4,
        -0.15,
        ["hp cutoff=109", "lp cutoff=4700"],
        seed=159,
    )
    assert not lanes
    return {
        "meta": {
            "title": "The Bell Foundry",
            "artist": "chirpers",
            "year": 2026,
            "album": "Rated for Violence",
            "track": 4,
        },
        "about": "A C B E. Cast the riff in threes, roll it flat in fours and ring the changes.",
        "tempo": TEMPO,
        "event_stable": True,
        "tracks": tracks,
        "ceiling": "-1.1dB",
        "tail": "4s",
        "buses": {
            "kit": {
                "fx": [
                    "compressor threshold=-18dB ratio=3 attack=11ms release=76ms makeup=3dB",
                    "hp cutoff=30",
                    "filter kind=peak cutoff=440 q=1.1 gain=-2.4dB",
                    "reverb kind=room decay=0.51s mix=0.08 predelay=8ms",
                ]
            }
        },
        "master": {
            "auto": {
                "turn": {
                    "points": [
                        ["0b", 0],
                        ["352b", 0],
                        ["352.5b", 1],
                        ["367.75b", 1],
                        ["368b", 0],
                    ]
                },
                "cast": {
                    "points": [
                        ["0b", 0],
                        ["191.75b", 0],
                        ["192b", 1],
                        ["239.25b", 1],
                        ["240b", 0],
                    ]
                },
            },
            "fx": [
                "hp cutoff=30",
                "filter kind=peak cutoff=335 q=1.22 gain=-2.7dB",
                "filter kind=highshelf cutoff=5600 gain=1.4dB",
                "compressor threshold=-13dB ratio=1.7 attack=22ms release=90ms makeup=2dB",
                "gain gain=6.8dB",
                "limiter ceiling=-1.3dB release=112ms",
                # Ride the start of the mill after limiting, as on
                # the opener. Don't flatten the new upstrokes.
                {"type": "gain", "gain": mod("0dB", "auto.cast", 1.55)},
                # The dry replies leave a space in the low guitars.
                # Ride the four bars, not the sustained notes.
                {"type": "gain", "gain": mod("0dB", "auto.turn", 1.15)},
            ],
        },
    }


if __name__ == "__main__":
    target = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).resolve().parents[3] / "songs/chirpers17-t4.yaml"
    )
    target.write_text(json.dumps(build(), indent=2) + "\n")
