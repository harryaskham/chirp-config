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
    for part, bars in FORM:
        march = part in ("fire", "march", "march2", "return", "gate")
        opening = part == "fire"
        out = part == "gate"
        mill = part in ("roll", "hammer")
        anthem = part.startswith("anthem")
        back = part in ("return", "march2", "anthem2")
        for b in range(bars):
            t = pos
            pos += BAR
            last = b == bars - 1
            four = b % 4
            climb = part == "march" and b == 10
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

            if part == "blow" and last:
                # Pull E down to the A under the hammer. Stop short
                # of the fourth beat so the snare can ring alone.
                put(
                    "scarf",
                    96,
                    "E2^swivel=.36>.04>0>-.71>-2.02>-5.04>-6.97>-7.08^up=0",
                    37,
                    0.96,
                    0.21,
                )
            if part == "anthem" and b < 2:
                # Strike the opening figure under the anthem. A wide
                # fifth, a clipped repeat, then the bare machine takes
                # the last weak beat before the two wrists close again.
                cast_keys = (
                    ("A1", "A1", "C2", "A1", "A1", "B1", "A1", "E2")
                    if not b
                    else ("F1", "F1", "G1", "B1", "C2", "B1", "Bb1", "G1")
                )
                for cast_i, (cast_s, cast_k, cast_g) in enumerate(
                    zip(
                        (0, 32, 50, 80, 96, 112, 128, 160),
                        cast_keys,
                        (25, 9, 21, 9, 9, 9, 6, 22),
                        strict=True,
                    )
                ):
                    cast_wide = cast_i in (0, 2, 7)
                    cast_env = (
                        "^swivel=.44>.06>0>-.21>-.6"
                        if cast_wide
                        else "^swivel=.24>0>-.1"
                    )
                    if cast_i != (5 if not b else 6):
                        for wrist, heat_name in enumerate(("brimL", "brimR")):
                            chord = cast_k
                            if cast_wide:
                                chord += "," + (up(cast_k) if wrist else FIFTH[cast_k])
                            put(
                                heat_name,
                                cast_s + wrist,
                                chord + cast_env + f"^up={(cast_i + wrist) % 2}",
                                cast_g - wrist,
                                0.99,
                                0.12 if cast_wide else 0.64,
                            )
                    put("lode", cast_s, cast_k + cast_env, cast_g, 0.99)
                    if cast_i in (0, 1, 4, 5, 6, 7):
                        put(
                            "hobbing",
                            cast_s,
                            up(cast_k, 2 if cast_i in (5, 6) else 1)
                            + cast_env
                            + "^rivet=.85>.33>.96>.1",
                            cast_g,
                            0.82 if cast_i in (5, 6) else 0.95,
                        )
                # Bronze already gives the A. Finish the opening A C B E
                # on a second bell, then turn its last interval down.
                for chime_at, chime_key, chime_gate in (
                    ((50, "C4", 15), (80, "B3", 10), (160, "E4", 19))
                    if not b
                    else (
                        (0, "F3", 24),
                        (50, "G3", 12),
                        (96, "C4", 17),
                        (128, "B3", 5),
                        (146, "Bb3", 6),
                        (160, "G3", 19),
                    )
                ):
                    put(
                        "countertoll",
                        chime_at,
                        chime_key,
                        chime_gate,
                        0.97 if chime_at in (0, 50, 160) else 0.84,
                    )

            # The mill drops an octave. Answer the little E A call with
            # C B, then hang on C against the E of the guitars. The drum
            # doubles get the next bar to themselves before the last fall.
            if part == "roll" and b in (8, 9, 11):
                flue_line = {
                    8: (
                        (2, "E2", 9),
                        (6, "A1", 11),
                        (10, "B1", 7),
                        (11, "C2", 7),
                        (13, "E2", 15),
                    ),
                    9: (
                        (2, "C2", 12),
                        (6, "B1", 11),
                        (11, "B1", 5),
                        (13, "C2", 34),
                    ),
                    11: (
                        (1, "A1", 14),
                        (3, "C2", 8),
                        (6, "B1", 14),
                        (9, "Bb1", 13),
                        (13, "E2", 14),
                    ),
                }[b]
                for flue_step, flue_pitch, flue_gate in flue_line:
                    flue_end = flue_step == 13
                    flue_sweep = "^swivel=" + (
                        ".41>.04>0>-.08>-2.02>-4.91"
                        if flue_end
                        else "-1.88>-.45>.09>0"
                        if flue_step == 6
                        else ".19>.02>-.15"
                    )
                    for flue_side, flue_amp in enumerate(("flueL", "flueR")):
                        if (b == 8 and flue_step < 10) or (
                            flue_side and flue_step in (3, 10)
                        ):
                            continue
                        flue_n = (
                            up(flue_pitch)
                            if flue_side and flue_step == 9
                            else flue_pitch
                        )
                        put(
                            flue_amp,
                            flue_step * u + flue_side,
                            flue_n
                            + flue_sweep
                            + "^up="
                            + str(int(flue_step in (3, 11))),
                            flue_gate - flue_side,
                            0.97,
                            0.03 if flue_end else 0.46,
                        )
                    if flue_step not in (3, 10):
                        put(
                            "tundish",
                            flue_step * u,
                            flue_pitch + flue_sweep,
                            flue_gate,
                            0.89,
                        )
                    if (
                        (b == 8 and flue_step >= 10)
                        or (b == 9 and flue_step != 11)
                        or (b == 11 and flue_step in (1, 3, 6, 9))
                    ):
                        flue_top = up(flue_pitch, 2 if flue_step in (1, 2, 6) else 1)
                        put(
                            "canto",
                            flue_step * u,
                            flue_top + flue_sweep + "^rivet=.17>.61>.27>.39>.04",
                            flue_gate,
                            0.98,
                        )
            # Give the low horn B A E, G B C as a new set of frets.
            # Pull into the middle note and leave a hole for the kick.
            if part == "roll" and b in (4, 5):
                for j, (tooth, iron, span) in enumerate(
                    zip(
                        (0, 2, 6, 9, 13),
                        ("A1", "B1", "A1", "B1", "E2")
                        if b == 4
                        else ("A1", "G1", "B1", "B1", "C2"),
                        (16, 18, 13, 22, 30),
                        strict=True,
                    )
                ):
                    sweep = "^swivel=" + (
                        ".48>0>0>-.2" if j != 2 else "-1.91>-.22>.1>0>-.32"
                    )
                    for lag, amp in enumerate(("underL", "underR")):
                        spread = iron if not lag or j != 4 else up(iron)
                        delay = lag
                        put(
                            amp,
                            tooth * u + delay,
                            spread + sweep + "^up=" + str((j + lag) % 2),
                            span - delay,
                            0.94 if j != 3 else (0.79 if b == 4 else 1.0),
                            0.21 if j in (1, 2, 4) else 0.66,
                        )
                    put(
                        "solder",
                        tooth * u,
                        iron + sweep + "^rivet=.17>.6>.34>.82>.11",
                        span - 1,
                        0.99 if b == 5 and j == 3 else 0.86,
                    )
                    if j in (1, 2, 4) or (b == 5 and j == 3):
                        put(
                            "mandrel",
                            tooth * u,
                            iron + sweep,
                            12 if j == 3 else span,
                            0.97,
                        )
            # Turn G E C around under the last lone bell. The synth
            # picks up the straight grid first. Hand it to the frets,
            # cut before four, and come back between the mill teeth.
            if (part == "furnace" and last) or (part == "roll" and b < 2):
                if part == "furnace":
                    turning = (
                        (48, "C2", 6),
                        (60, "E2", 7),
                        (84, "G2", 5),
                        (96, "E2", 8),
                        (120, "C2", 7),
                    )
                elif b == 0:
                    turning = ((24, "E2", 9), (72, "A2", 11))
                else:
                    turning = ((24, "C3", 8), (72, "B2", 10))
                for j, (tick, key, span) in enumerate(turning):
                    bend = "^swivel=" + ("1.24>.1>0>-.32" if not j else ".52>0>-.19")
                    if mill:
                        put("socket", tick, up(key, -1) + bend, span, 1.0)
                        put(
                            "shank",
                            tick,
                            key + bend + "^rivet=.13>1>.6>.06",
                            span,
                            1.0,
                        )
                    else:
                        put("socket", tick, key + bend, span, 0.99)
                        put(
                            "shank",
                            tick,
                            up(key) + bend + "^rivet=.08>.98>.3>.01",
                            span,
                            0.98,
                        )
                    for hand, player in enumerate(("chaseL", "chaseR")):
                        if not mill and j < hand + 1:
                            continue
                        if mill and hand != b:
                            continue
                        put(
                            player,
                            tick + hand + (2 if mill else 0),
                            (up(key) if hand and not mill else key)
                            + bend
                            + f"^up={(j + hand) % 2}",
                            span - hand - (2 if mill else 0),
                            0.93 if mill else 0.99,
                            0.35 if j == 2 else 0.76,
                        )
            if part == "anthem2" and b in (10, 11):
                # Crack the second broad chord on the bell's triplets.
                # The C inverts the march; the G stops at the bare snare.
                casting = (
                    [
                        (0, "C2", 19),
                        (2, "C2", 8),
                        (3, "E2", 15),
                        (5, "C2", 9),
                        (7, "B1", 9),
                        (8, "A1", 9),
                        (10, "E2", 21),
                    ]
                    if b == 10
                    else [(0, "G1", 19), (2, "G1", 7), (5, "B1", 8)]
                )
                for step, rod, dwell in casting:
                    draw = (
                        ("-3.1>-.37>0>-.18" if step == 3 else ".61>0>-.13>-.45")
                        if dwell > 12
                        else ".44>0>-.16"
                    )
                    if step == 10:
                        draw = "1.1>0>0>-.23>-2.7>-4.8"
                    if step == 0 and b == 11:
                        draw = "7>6.5>2>.13>0>-.82"
                    sway = "^swivel=" + draw
                    for side, tool in enumerate(("hardieL", "hardieR")):
                        offset = step * SWING + side + (7 if step == 3 else 0)
                        grip = rod + ("," + FIFTH[rod] if dwell > 12 else "")
                        put(
                            tool,
                            offset,
                            grip + sway + "^up=" + str(int(step in (2, 7))),
                            dwell - side,
                            0.97 - 0.04 * side,
                            0.19 if dwell > 12 else 0.91,
                        )
                    put(
                        "burden",
                        step * SWING + (7 if step == 3 else 0),
                        rod + sway,
                        dwell,
                        0.96,
                    )
                    if step in (0, 3, 7, 10) or b == 11:
                        put(
                            "borax",
                            step * SWING + (7 if step == 3 else 0),
                            up(rod) + sway + "^rivet=.19>.97>.55>.12",
                            dwell,
                            0.92,
                        )
                    if step != 3:
                        put(
                            "dropjaw",
                            step * SWING,
                            "k",
                            8,
                            0.97 if dwell > 12 else 0.81,
                        )
                if b == 10:
                    put("dropjaw", 96, "k", 8, 1)
                for crack in (50, 146):
                    put("collar", crack, "s", 11, 0.95)
                if b == 11:
                    for tail_beat, tail_skin in [
                        (96, "t1"),
                        (128, "t2"),
                        (160, "t3"),
                        (176, "ft"),
                    ]:
                        put("hardpan", tail_beat, tail_skin, 10, 0.94)

            if part == "blow" and 1 <= b <= 3:
                # Let the high triplet go once. Then give its last note
                # to the slide from the opening. Next time wind it back
                # up into the high A, one backbeat before the inversion.
                tapline = {
                    1: [
                        (6, "B1", 12),
                        (7, "Bb1", 10),
                        (8, "A1", 12),
                        (9, "B1", 12),
                        (10, "Bb1", 10),
                        (11, "A1", 12),
                    ],
                    2: [
                        (6, "A1", 12),
                        (7, "A1", 10),
                        (8, "C2", 9),
                        (10, "Bb1", 10),
                        (11, "A1", 12),
                    ],
                    3: [(6, "B1", 11), (7, "Bb1", 11), (8, "A1", 12)],
                }[b]
                for die_step, die_key, die_span in tapline:
                    die_fall = (
                        ".24>.05>-.11"
                        if die_step not in (6, 8)
                        else "3.92>1.62>0>-.36"
                        if die_step == 6
                        else ".3>-.18>-2.85>-4.92"
                        if b == 1
                        else "-3>0>.72>1.07"
                    )
                    for die_side, die_pick in enumerate(("copeL", "copeR")):
                        if die_step == 7 and b != 3:
                            continue
                        die_pitch = (
                            die_key + "," + up(die_key)
                            if die_step in (6, 8)
                            else die_key
                        )
                        put(
                            die_pick,
                            die_step * SWING + die_side,
                            die_pitch + f"^up={die_step % 2}^plummet={die_fall}",
                            die_span - die_side,
                            0.97 - 0.026 * die_side,
                            0.19 if die_step in (6, 8) else 0.84,
                        )
                    put(
                        "ingot",
                        die_step * SWING,
                        die_key + "^plummet=" + die_fall,
                        die_span + 1,
                        0.96,
                    )
                    if die_step < 9:
                        die_grit = ".15>.99>.4>.12" if die_step == 8 else ".87>.64>.16"
                        put(
                            "swage",
                            die_step * SWING,
                            up(die_key) + f"^plummet={die_fall}^shale={die_grit}",
                            die_span,
                            0.95,
                        )
                        if b == 2 or die_step != 7:
                            put(
                                "clinker",
                                die_step * SWING + 1,
                                up(die_key, 2 if b == 2 else 1)
                                + f"^plummet={die_fall}",
                                die_span - 1,
                                0.91,
                                0.14,
                            )
                for die_step in (
                    (0, 1, 4, 6, 8, 9, 11)
                    if b == 1
                    else (0, 1, 4, 6, 8, 11)
                    if b == 2
                    else (0, 1, 4, 6, 8)
                ):
                    put(
                        "strikeplate",
                        die_step * SWING,
                        "k",
                        10,
                        0.98 if not die_step % 3 else 0.79,
                    )
                for die_step in (3, 9):
                    put("flask", die_step * SWING + 2, "s", 10, 0.95)
            if part == "ring" and b in (1, 2, 5, 6):
                # The two bare knocks start the swing. Catch the bell on
                # its third stroke; open into the whole first-bar figure.
                # After the crash, trade a low falling fifth for the two
                # high notes, then swap halves with them.
                if b == 2:
                    # A free left hand on four; let the bass take the
                    # middle of the figure and return the pick on E.
                    put("clapperhead", 144, "s", 11, 0.94)
                ram_blows = {
                    1: [(0, "A1", 20), (2, "A1", 9), (3, "C2", 20), (6, "A1", 16)],
                    2: [
                        (0, "A1", 23),
                        (2, "A1", 11),
                        (3, "C2", 26),
                        (5, "A1", 9),
                        (7, "B1", 12),
                        (8, "A1", 8),
                        (10, "E2", 14),
                    ],
                    5: [(0, "C2", 20), (5, "B1", 10), (6, "E2", 21), (11, "A1", 10)],
                    6: [(0, "B1", 21), (5, "E2", 10), (6, "A1", 20), (11, "A1", 10)],
                }[b]
                for ram_step, ram_key, ram_len in ram_blows:
                    ram_slide = b >= 5 and ram_step in (0, 6)
                    ram_bend = (
                        (
                            ".47>-.22>-5.24>-7.14>-7.36"
                            if ram_step == 6
                            else "4.37>1.35>.04>-.49"
                        )
                        if ram_slide
                        else ".36>0>-.18"
                    )
                    if b == 2 and ram_step in (0, 3, 7):
                        ram_bend = "4.47>1.6>.16>-.12>-.42"
                    ram_wide = ram_slide or (b == 2 and ram_step in (3, 10))
                    for ram_side, ram_amp in enumerate(("ramL", "ramR")):
                        if b == 2 and ram_step in (0, 2, 7, 8):
                            continue
                        ram_shape = (
                            ram_key + "," + FIFTH[ram_key] if ram_wide else ram_key
                        )
                        put(
                            ram_amp,
                            ram_step * SWING + ram_side,
                            ram_shape
                            + f"^up={int(ram_step in (2, 5, 8, 11))}^keelhaul={ram_bend}",
                            ram_len - ram_side,
                            0.99 - 0.05 * ram_side,
                            0.13 if ram_wide else 0.76,
                        )
                    put(
                        "keel",
                        ram_step * SWING,
                        ram_key + "^keelhaul=" + ram_bend,
                        ram_len + 1,
                        0.99,
                    )
                    ram_sweep = (
                        ".18>.53>.94>.28"
                        if ram_slide
                        else ".23>.71>.4>.12"
                        if b == 2
                        else ".94>.58>.14"
                    )
                    put(
                        "ratchet",
                        ram_step * SWING,
                        ram_key + f"^keelhaul={ram_bend}^ream={ram_sweep}",
                        ram_len,
                        0.91,
                    )
                    if ram_step not in (5, 8):
                        put(
                            "gusset",
                            ram_step * SWING,
                            "k",
                            10,
                            0.97 if ram_wide else 0.87,
                        )
            if part == "anthem2" and b == 1:
                # Open the wires on the first existing backbeat.
                put("peen", 50, "s", 13, 0.97)
            if part == "anthem2" and b in (1, 3):
                # Leave the first A chord wide. Under the held answers
                # bring back the opening swing. Don't fill its rests.
                pour_notes = {
                    1: ("F1", "F1", "A1", "F1", "G1", "A1", "G1"),
                    # At 70 the broad C chord gets the whole bar.
                    3: ("G1", "G1", "B1", "G1", "B1", "G1", "E2"),
                }[b]
                # The opening never hits three. Here let the drummer
                # catch it alone, so the bell can still speak over it.
                put("crater", 96, "k", 9, 0.96)
                for pour_i, (pour_at, pour_n, pour_dur) in enumerate(
                    zip(
                        (0, 32, 48, 80, 112, 128, 160),
                        pour_notes,
                        (19, 7, 21, 9, 9, 9, 16 if b == 3 else 24),
                    )
                ):
                    if b == 3 and pour_i in (3, 4, 5):
                        continue  # The high line gets a full beat over the bare kick.
                    open_chord = pour_i in (0, 2, 6)
                    swing_bend = (
                        ".38>.08>0>-.24" if pour_i != 2 else "-2.3>-.42>0>.13>-.08>-.52"
                    )
                    for pour_side, pour_amp in enumerate(("seamL", "seamR")):
                        colour = pour_n + ("," + FIFTH[pour_n] if open_chord else "")
                        put(
                            pour_amp,
                            pour_at
                            + pour_side
                            + (8 if pour_i == 2 else 2 if open_chord else 0),
                            colour
                            + f"^up={int(pour_i in (1, 4))}^forgearc={swing_bend}",
                            pour_dur - pour_side,
                            0.97 - 0.041 * pour_side,
                            0.15 if open_chord else 0.84,
                        )
                    put(
                        "ladle",
                        pour_at,
                        pour_n + "^forgearc=" + swing_bend,
                        pour_dur,
                        0.95 if open_chord else 0.84,
                    )
                    put(
                        "crater",
                        pour_at,
                        "k",
                        min(10, pour_dur),
                        0.94 if open_chord else 0.74,
                    )
                    if open_chord:
                        put(
                            "winch",
                            pour_at + (9 if pour_i == 2 else 3),
                            up(pour_n)
                            + "^forgearc="
                            + swing_bend
                            + "^gullet=.04>.9>.51>.22>.08",
                            pour_dur - 2,
                            0.96,
                        )
                    else:
                        put(
                            "ore",
                            pour_at,
                            up(pour_n) + "^forgearc=1.56>0>-.5",
                            pour_dur,
                            0.96,
                            0.77,
                        )

            if part == "anthem" and b == 1:
                put("ballast", 96, "F1^swivel=.49>.07>0>-.08", 7, 0.97)
            if part == "anthem" and 2 <= b < 6:
                # The high G has to clear the anvil. Hold the C all
                # the way underneath it, then chop the heel on B.
                # Let A and C stand alone the first time. On the last
                # B wind up the motor to E and turn it over on the foot.
                bed, brace = (("C2", "G2"), ("G1", "D2"), ("A1", "E2"), ("F1", "C2"))[
                    b - 2
                ]
                if b % 2 == 0:
                    swipes = (
                        (0, bed, 75 if b == 2 else 62),
                        (80, bed, 9),
                        (96, ("B1" if b == 2 else "A1"), 39),
                        (144, ("E2" if b == 2 else "B1"), 9),
                        (160, "A1", 25),
                    )
                else:
                    swipes = (
                        (0, bed, 40),
                        (48, ("A1" if b == 3 else "B1"), 19),
                        (80, bed, 8),
                    )
                if b == 5:
                    put(
                        "skimmer",
                        96,
                        "B1^swivel=-.09>0>.15>2.56>4.86>5>5^rivet=.23>.39>.84>.51>.53>.72>.91",
                        40,
                        0.77,
                    )
                    put("ballast", 96, "B1^swivel=.34>.04>0>-.14", 28, 0.92)
                    for tap, palm in enumerate(("tineL", "tineR")):
                        put(
                            palm,
                            160 + tap,
                            ("E2", "E2,B2")[tap]
                            + "^swivel=1.91>.42>0>-.08>-2.34>-4.98^up=0",
                            24 - tap,
                            0.97,
                            0.26,
                        )
                    put(
                        "ballast",
                        160,
                        "E2^swivel=1.91>.42>0>-.08>-2.34>-4.98",
                        24,
                        0.98,
                    )
                for tooth, (stroke, root, span) in enumerate(swipes):
                    ring = stroke == 0
                    slide = (
                        ".44>.09>0>.12>0>-.14>-.26>-.72>-1.96"
                        if span > 50
                        else "3.12>.31>.07>0>-.09"
                        if ring
                        else ".63>.09>-.28"
                        if span < 10
                        else ".7>.08>0>-.53>-1.87"
                    )
                    swing = f"^swivel={slide}"
                    for shift, stick in enumerate(("tineL", "tineR")):
                        if (stroke == 80 and shift == 0) or (stroke == 144 and shift):
                            continue
                        chord = root + ("," + brace if ring and shift else "")
                        put(
                            stick,
                            stroke + shift,
                            chord + swing + f"^up={(tooth + shift) % 2}",
                            span - shift,
                            0.99,
                            0.12 if ring else 0.74,
                        )
                    # Cut the sub out before the snare, then bring
                    # it back a fourth down on G. Rise a fifth over A.
                    put("ballast", stroke, root + swing, min(41, span), 0.92)
                    if ring and b in (2, 4):
                        put(
                            "ballast",
                            64,
                            ("G1" if b == 2 else "E2") + "^swivel=2.25>.04>0>-.17",
                            9,
                            0.91,
                        )
                    if ring or stroke in (48, 96, 160):
                        arc = (
                            ".14>.12>.25>.73>.96>.16>.31>.66>.73>.96>.25"
                            if span > 50
                            else ".96>.46>.12"
                        )
                        put(
                            "skimmer",
                            stroke,
                            (root if ring else up(root))
                            + (
                                "^swivel=12>11.96>7>.82>0>-.31"
                                if stroke == 96 and b == 4
                                else swing
                            )
                            + "^rivet="
                            + arc,
                            span if stroke != 160 else 14,
                            0.88 if ring else 0.96,
                        )
            if part == "anthem" and b in (2, 4, 6):
                # Stamp the opening's long-short-long on each landing.
                # Hand the last note to the motor after the snare.
                for iron_i, (iron_at, iron_key, iron_width) in enumerate(
                    zip(
                        (0, 32, 48),
                        ("A1", "A1", "C2") if b == 4 else ("C2", "C2", "E2"),
                        (17 if b != 6 else 14, 9, 24),
                    )
                ):
                    slip = (
                        ".57>.08>0>-.23",
                        ".35>0>-.27",
                        "-1.84>-.31>0>.11>-.07>-.43",
                    )[iron_i]
                    for delta_side, rebar in enumerate(("dieL", "dieR")):
                        voicing = iron_key + (
                            "," + FIFTH[iron_key] if not iron_i else ""
                        )
                        put(
                            rebar,
                            iron_at + delta_side + (3 if not iron_i else 0),
                            voicing + f"^up={int(iron_i == 1)}^downpull={slip}",
                            iron_width - delta_side,
                            0.98 - 0.04 * delta_side,
                            0.64 if iron_i == 1 else 0.14,
                        )
                    put(
                        "slug",
                        iron_at + (2 if not iron_i else 0),
                        iron_key + f"^downpull={slip}",
                        iron_width,
                        0.95,
                    )
                    if iron_i != 2:
                        put(
                            "clink",
                            iron_at,
                            "k",
                            11 if not iron_i else 8,
                            0.98 if not iron_i else 0.78,
                        )
                    if iron_i != 1:
                        put(
                            "grater",
                            iron_at + (4 if not iron_i else 1),
                            up(iron_key) + f"^downpull={slip}^tearing=.94>.45>.19>.04",
                            12 if not iron_i else 7,
                            0.88 if b != 6 else 0.63,
                        )
                    if iron_i == 2:
                        put(
                            "rammer",
                            iron_at + 6,
                            iron_key
                            + "^downpull=-2.42>-.41>0>.17>0>-.44^shaft=.26>.9>.6>.12",
                            22,
                            0.99,
                        )

            if part == "return" and b in (1, 2):
                # The first toll hangs alone. A pair from the floor,
                # A A C, walks between the high notes. Let the bass
                # scoop out of the next toll instead of doubling again.
                for j, (s, key) in enumerate(
                    zip((96, 128, 160) if b == 1 else (), ("A1", "A1", "C2"))
                ):
                    w = (12, 10, 13)[j]
                    edge = (".27>0>-.11", "-.11>0", ".47>.11>0>-.27")[j]
                    for side, voice in enumerate(("latchL", "latchR")):
                        chord = key + "," + FIFTH[key] if j == 2 else key
                        put(
                            voice,
                            s + side,
                            chord + f"^up={(j + side) % 2}^tugging={edge}",
                            w - side,
                            0.99 - 0.043 * side,
                            0.79 if j != 2 else 0.18,
                        )
                    # The bottom can still ring after the strings choke.
                    put(
                        "treadle",
                        s,
                        key + f"^tugging={edge}",
                        (17, 13, 21)[j],
                        0.98,
                    )
                    put("bellfoot", s, "k", 8, 0.94 if j != 1 else 0.78)
                    put(
                        "bolt",
                        s,
                        key
                        + f"^tugging={edge}^tension="
                        + (".23>.95>.31>.11" if j == 2 else ".96>.42>.11"),
                        w,
                        0.95,
                    )
                    if j in (0, 2):
                        put(
                            "rasp",
                            s + 2,
                            up(key) + f"^tugging={edge}",
                            w - 3,
                            0.87,
                            0.41,
                        )
                if b == 1:
                    put("filament", 80, "D4^tugging=.18>0>-.1", 12, 0.88)
                    put("filament", 112, "G4^tugging=0>-.17", 11, 0.81)
                else:
                    put("treadle", 96, "B1^tugging=-2>-.96>.11>0>-.27", 26, 0.97)
                    put(
                        "bolt",
                        96,
                        "B1^tugging=-2>-.96>.11>0>-.27^tension=.28>.67>.48>.14",
                        23,
                        0.87,
                    )
            if part == "furnace" and b in (3, 4):
                # The second breath climbs instead of falling. Drop
                # the picks while the horn holds the high E. Leave
                # the last two rolls for the bright pluck.
                if b == 3:
                    row = (
                        (0, "A1", 24),
                        (32, "A1", 11),
                        (48, "B1", 24),
                        (80, "C2", 13),
                        (96, "D2", 21),
                        (128, "E2", 11),
                        (144, "E2", 30),
                    )
                else:
                    row = ((0, "A1", 23), (32, "A1", 9), (48, "C2", 23))
                for j, (tick, key, dur) in enumerate(row):
                    drag = (
                        ".88>.24>0>-.3"
                        if not j
                        else "-1.3>-.17>0>0"
                        if j >= 3
                        else ".29>0>-.19"
                    )
                    strength = (0.76 if b == 3 else 0.96) * (
                        1 if tick % 48 == 0 else 0.88
                    )
                    for side, voice in enumerate(("hiltL", "hiltR")):
                        put(
                            voice,
                            tick + side,
                            key + f"^up={(side + j) % 2}^ladder={drag}",
                            dur - side,
                            strength,
                            0.87 if dur <= 13 else 0.32,
                        )
                    put("spine", tick, key + "^ladder=" + drag, dur, strength)
                    put(
                        "chute",
                        tick,
                        up(key) + f"^ladder={drag}^lipcurl=.37>.97>.41>.09",
                        dur,
                        strength,
                    )
                    if b == 3 and j >= 2:
                        put(
                            "torch",
                            tick + 1,
                            up(key) + f"^up={j % 2}^ladder={drag}",
                            dur - 2,
                            strength,
                            0.24,
                        )
                    if tick % 48 == 0 or j in (1, 4):
                        put("crusher", tick, "k", 10, strength)
                    if b == 3 and tick in (0, 48, 80, 96, 128, 144):
                        put(
                            "drawbar",
                            tick,
                            up(key, 2) + f"^ladder={drag}^lipcurl=.8>.46>.03",
                            dur,
                            0.73,
                        )
                if b == 4:
                    put(
                        "drawbar",
                        80,
                        "E4^ladder=-.41>-.16>0>0>.08>0>-.06>-.21^lipcurl=.1>.42>.75>.89>.7>.53>.24",
                        78,
                        0.58,
                    )
                    put("anvilback", 98, "s", 12, 0.88)

            if part == "ring" and b in (2, 3, 5, 6):
                # Turn the two low knocks inside out. Pull A into B
                # twice, then carry the high pluck across the barline
                # on the bowed rim. The first scrape gets its own bar.
                if b == 2:
                    for j, (tick, key, dur) in enumerate(
                        (
                            (0, "B1", 28),
                            (32, "B1", 13),
                            (48, "E2", 25),
                            (96, "A1", 28),
                            (128, "A1", 13),
                            (144, "C2", 26),
                        )
                    ):
                        bend = (
                            "-2.14>-.82>.23>0>-.28"
                            if j % 3 == 0
                            else ".31>0>-.21"
                            if j % 3 == 1
                            else "0>.12>0>-1.2"
                        )
                        put(
                            "taper",
                            tick,
                            key + "^curl=" + bend,
                            dur,
                            0.99 if j % 3 != 1 else 0.79,
                        )
                        put("oak", tick + 1, key + "^curl=" + bend, dur - 1, 0.96)
                        if j % 3 != 1:
                            put(
                                "fret",
                                tick + 1,
                                up(key) + "^up=0^curl=" + bend,
                                13,
                                0.87,
                                0.66,
                            )
                if b == 3:
                    for j, (tick, key, dur) in enumerate(
                        ((0, "B3", 80), (96, "C4", 33), (144, "B3", 10))
                    ):
                        draw = ".06>.44>.99>.89>.12" if not j else ".77>.96>.15"
                        tilt = "-.28>0>.13>0>-.02" if not j else ".39>0>-.07"
                        put(
                            "bowedrim",
                            tick,
                            key + "^push=" + draw + "^lift=" + tilt,
                            dur,
                            0.98,
                        )
                        put(
                            "chalice",
                            tick + 1,
                            key + "^push=" + draw + "^lift=" + tilt,
                            dur - 1,
                            0.92,
                        )
                    put("burnish", 48, "A2,A3", 27, 0.94, 0.23)
                if b == 5:
                    # The answer begins the instant the second horn
                    # leaves B. Strike softly and let the scrape grow.
                    put("bowedrim", 175, "B4^push=.09>.52>.85^lift=.15>0", 16, 0.87)
                    put("chalice", 175, "B3^push=.07>.4>.93^lift=.08>0", 16, 0.87)
                if b == 6:
                    put(
                        "bowedrim",
                        0,
                        "B4^push=.33>.9>.74>.07^lift=.05>0>-.42",
                        82,
                        0.92,
                    )
                    put("chalice", 1, "B3^push=.4>.91>.18^lift=0>.13>0", 85, 0.99)
                    put("burnish", 0, "B2,F#3,B3", 28, 0.96, 0.09)
                    put("burnish", 48, "E3,B3", 18, 0.83, 0.34)
                for tick in (0, 48, 96, 144):
                    put(
                        "stepper",
                        tick + 2 if tick == 96 else tick,
                        "k",
                        11,
                        0.95 if tick % 96 == 0 else 0.72,
                    )
                put("hingebolt", 98, "s", 17, 0.93)
            # Wedges and long notes belong to the same hand. Bass is allowed
            # to ring across the second mute; the right amp pinches the high fifth.
            hand = []

            def hit(s, n="A1", width=1, pm=0.9, v=0.87, hand=hand):
                hand.append((s, n, width, pm, v))

            def toll(s, n, dur=2, v=0.72, u=u, put=put):
                put("bronze", s * u, n, dur * u - 3, v)

            def horn(s, n, dur, v=0.81, u=u, put=put, opening=opening, b=b):
                # Close the first B under the ghost and expose the low A.
                shut = opening and b == 1 and s == 6 and n == "B2"
                put("bellows", s * u, n, 21 if shut else dur * u - 2, v)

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
                elif climb:
                    # Leave one kick hanging off the C. The low hand
                    # climbs back up while the bell falls against it.
                    put("kick", 5 * u, "k", 7, 0.98)
                    put("boot", 5 * u, "k", 12, 0.94)
                    hit(6, "G1", 1, 0.74, 0.97)
                    hit(8, "A1", 1, 0.88, 0.91)
                    hit(10, "C2", 1, 0.09, 1)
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
                elif climb:
                    horn(0, "A2", 2, 0.72)
                    horn(3, "C3", 2, 0.76)
                    horn(7, "B2", 1, 0.9)
                    horn(10, "G2", 1, 0.86)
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
                if not back and b >= 2:
                    # One low tenor at the second toll. The next two
                    # swing the arms out until the choir spans both cabs.
                    order = (
                        ("C2", "E2", "A1", "C2"),
                        ("G1", "A1"),
                        CAST,
                        ("F1", "B1"),
                        ("C2", "E2", "A1", "C2"),
                        ("G1", "E2"),
                    )[b - 2]
                    for j, key in enumerate(order):
                        base = j * Q
                        call = j == 0 or (b % 2 == 0 and j == 2)
                        duration = (
                            (46 if call else 36 if b >= 6 else 29)
                            if b >= 4
                            else (29 if call else 19)
                        )
                        bend = ".75>.09>0>-.12>-.21" if call else ".21>0>-.33"
                        for side, amp in enumerate(("tollL", "tollR")):
                            gap = side * (2 if call else 1)
                            shape = (
                                key + "," + (up(key) if side else FIFTH[key])
                                if call and b >= 4
                                else key
                            )
                            put(
                                amp,
                                base + gap,
                                shape + f"^up={(side + j) % 2}^leanin={bend}",
                                duration - gap,
                                0.98 - 0.036 * side if call else 0.86 - 0.04 * side,
                                0.12 if call else 0.69,
                            )
                        put(
                            "column",
                            base,
                            key,
                            min(duration, 23),
                            0.96 if call else 0.89,
                        )
                        put("knock", base, "k", 10, 0.99 if call else 0.85)
                        if b < 4:
                            # Last third of a beat, just before the low
                            # string. Don't follow the chime into the gap.
                            put(
                                "tenor",
                                base + 32,
                                up(key) + "^vowel=.19>.72>1>.46^leanin=-.74>0>-.09",
                                13,
                                0.93,
                            )
                        else:
                            put(
                                "tenor",
                                base + 2,
                                up(key) + "^vowel=.14>.72>1>.46^leanin=-.63>0>-.06",
                                duration - 3,
                                0.95,
                            )
                            if b >= 6 or call:
                                for side, name in enumerate(("choirL", "choirR")):
                                    chord = (
                                        (up(key), up(FIFTH[key]))
                                        if not side
                                        else (up(key, 2), up(key))
                                    )
                                    phrase = ",".join(chord)
                                    push = (
                                        ".11>.28>.92>.87>.46" if call else ".82>.53>.16"
                                    )
                                    put(
                                        name,
                                        base + 3 + side,
                                        phrase
                                        + f"^vowel={push}^leanin="
                                        + (
                                            "-1.28>-.07>0>.09>0"
                                            if not side
                                            else ".72>.18>0>-.08>0"
                                        ),
                                        duration - 6,
                                        0.93 - 0.07 * side,
                                    )
                            if b >= 6 and j == 0:
                                # A clipped reply at the straight eighth.
                                put("knock", base + 24, "k", 9, 0.79)
                    if b in (4, 6):
                        # Carry one voice above the whole row of anvils.
                        for j, n in enumerate(
                            ("A4", "C5", "B4", "E5")
                            if b == 6
                            else ("A3", "C4", "B3", "E4")
                        ):
                            put(
                                "vault",
                                48 * j + 6,
                                n
                                + "^lifted=-.75>-.1>.03>0>.13>0^vowel=.14>.51>1>.87>.42",
                                40 if b == 6 else 31,
                                0.97 if b == 6 else 0.81,
                            )
                    for tick in (48, 144):
                        put(
                            "impact",
                            tick + 2,
                            "s",
                            19,
                            0.96 if b % 2 or tick == 48 else 0.9,
                        )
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
                            # Yield to the exposed E so its upper edge
                            # doesn't rasp across the snare.
                            bow(
                                k * u,
                                n,
                                3 * u,
                                0.9
                                if not j
                                else 0.61
                                if four == 1 and j == 2
                                else 0.78,
                                j % 2 == 0,
                            )
                        if four == 1:
                            put("nave", 6 * u, notes, 5 * u, 0.68)
                        if four == 2:
                            toll(8, "E5", 3, 0.76)
                else:
                    # Let the odd bars ring. In the low-bell replies,
                    # shut the fifth early; reinforce only two and four.
                    replying = back and b in (1, 3)
                    cut = not back and b in (3, 5, 7)
                    hit(0, root, 2 if replying or cut else 5, 0, 1)
                    if not replying:
                        hit(5, root, 1, 0.85, 0.7)
                        if not cut:
                            hit(6, root, 3, 0.08, 0.95)
                    else:
                        hit(3, root, 2, 0.48, 1)
                        hit(9, "G1" if b == 1 else "E2", 2, 0.16, 0.97)
                    if not last and not replying:
                        hit(10, "G1" if four % 2 else "A1", 2, 0.71, 0.87)
                    for j, (s, n, width) in enumerate(AIR[four]):
                        put("flame", s * u, n, width * u - 4, 0.91 if not j else 0.74)
                    if not back:
                        put("nave", 0, notes, 2 * Q - 6 if cut else 3 * Q + 8, 0.56)
                        if cut:
                            # Bring the opening chime back in pairs.
                            # Cut off the chord on the second triplet.
                            pair = (
                                ("A3", "C4")
                                if b == 3
                                else ("B3", "E4")
                                if b == 5
                                else ("E4", "A3")
                            )
                            for j, s in enumerate((6, 9)):
                                toll(s, pair[j], 2, 0.98 - 0.06 * j)
                                put(
                                    "tong",
                                    s * u,
                                    pair[j] + "^tug=.24>0>-.05",
                                    21,
                                    0.94,
                                    0.25,
                                )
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
                # Let the first two bells decay on their own. Four
                # low pulses start under the horn; answer on the last
                # triplet with the E above it. Turn the last pair over
                # onto four before letting go of the wheel.
                if 2 <= b <= 6:
                    row = (
                        ((0, "A1"), (48, "A1"), (96, "B1"), (144, "A1")),
                        ((0, "E2"), (48, "C2"), (96, "B1"), (144, "E2")),
                        ((0, "A1"), (48, "C2")),
                        (
                            (0, "A1"),
                            (48, "C2"),
                            (112, "B1"),
                            (144, "A1"),
                            (160, "E2"),
                            (176, "A1"),
                        ),
                        (
                            (0, "A1"),
                            (48, "C2"),
                            (112, "B1"),
                            (144, "A1"),
                            (160, "E2"),
                            (180, "A1"),
                        ),
                    )[b - 2]
                    for j, (tick, key) in enumerate(row):
                        span = (
                            (24 if b == 2 else 22)
                            if b < 4
                            else 26
                            if tick < 80
                            else 12
                            if tick != 180
                            else 9
                        )
                        strength = (0.58, 0.69, 0.84, 0.92, 1)[b - 2]
                        edge = "1.6>.36>.08>0>-.26" if not j else ".48>.12>0>-.17"
                        put("ember", tick, key + "^hotfoot=" + edge, span, strength)
                        put(
                            "gas",
                            tick + 1,
                            key
                            + "^hotfoot="
                            + edge
                            + "^breathin="
                            + (".16>.56>.91>.25" if b < 5 else ".99>.57>.12"),
                            span - 2,
                            strength * 0.96,
                        )
                        if b >= 4 or tick in (0, 96):
                            put("thump", tick, "k", 9, strength * 0.93)
                        if b >= 4:
                            openchord = not j or (b == 6 and tick == 160)
                            for side, amp in enumerate(("quarryL", "quarryR")):
                                voice = (
                                    key + "," + (up(key) if side else FIFTH[key])
                                    if openchord
                                    else key
                                )
                                put(
                                    amp,
                                    tick + side,
                                    voice + f"^up={(side + j) % 2}^hotfoot={edge}",
                                    span - 1 - side,
                                    strength - 0.035 * side,
                                    0.14 if openchord else 0.84,
                                )
                        if tick >= 144 and b >= 5:
                            put(
                                "trip",
                                tick,
                                "ft" if j == 3 else "t2" if j == 4 else "t1",
                                9,
                                strength * 0.91,
                            )
                    for j, tick in enumerate((96, 160) if b == 4 else (80, 128)):
                        high = "E5" if (j and b in (3, 4, 6)) else "E4"
                        span = (
                            (52 if not j else 23) if b == 4 else (13 if not j else 12)
                        )
                        rise = "-.94>-.26>0>.12>.03" if not j else ".49>.08>0>-.18"
                        put(
                            "sparkle",
                            tick,
                            high + "^ringup=" + rise,
                            span,
                            (0.61, 0.71, 0.98, 0.87, 0.96)[b - 2],
                            0.11,
                        )
                        put(
                            "kindle",
                            tick + 2,
                            up(high, -1) + "^ringup=" + rise + "^blooming=.17>.86>.25",
                            span - 3,
                            0.62 if b < 4 else 0.92,
                        )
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
                    # The seventh turn catches a low double instead of
                    # another splash. Answer B G with C B, then leave
                    # two full turns to the horn. On the last stutter
                    # the top string knocks twice against the teeth.
                    if b in (6, 7, 10):
                        for s in (0, 4, 8, 12):
                            # Land on the shell, not in front of it.
                            put(
                                "heel",
                                s * u + (2 if s % 8 else 0),
                                "k",
                                9,
                                0.89 if s % 8 else 1,
                            )
                    if b in (6, 7):
                        for j, s in enumerate((2, 3, 6, 7)):
                            key = (
                                ("B1", "B1", "G1", "G1")
                                if b == 6
                                else ("C2", "C2", "B1", "B1")
                            )[j]
                            flick = ".28>0>-.16" if j % 2 == 0 else ".72>.06>-.44"
                            for side, amp in enumerate(("castoffL", "castoffR")):
                                voice = key if not j % 2 else key + "," + up(key)
                                put(
                                    amp,
                                    s * u + side,
                                    voice
                                    + "^rakeoff="
                                    + flick
                                    + "^up="
                                    + str((j + side) % 2),
                                    (7 if not j % 2 else 10) - side,
                                    0.99 if j % 2 else 0.93,
                                    0.92 if not j % 2 else 0.29,
                                )
                            put(
                                "core",
                                s * u,
                                key + "^rakeoff=" + flick,
                                9 if j % 2 else 7,
                                0.91,
                            )
                            put(
                                "shoehorn",
                                s * u,
                                key + "^rakeoff=" + flick + "^roughen=.88>.31>.42",
                                10 if j % 2 else 8,
                                0.94,
                            )
                            put(
                                "block", s * u + 1, "ft" if not j % 2 else "t2", 8, 0.85
                            )
                    if b == 10:
                        for j, (s, key) in enumerate(
                            ((3, "E4"), (4, "D4"), (10, "C4"), (11, "B3"))
                        ):
                            slide = "^rakeoff=" + (
                                ".45>0>-.06" if not j % 2 else "-.41>0>-.09"
                            )
                            put(
                                "filing",
                                s * u,
                                key + "," + up(key) + slide,
                                7 if not j % 2 else 10,
                                0.99,
                                0.21,
                            )
                            put(
                                "quill",
                                s * u + 1,
                                key + slide + "^roughen=.97>.35>.11",
                                7 if not j % 2 else 9,
                                0.98,
                            )
                            put("block", s * u + 1, "rs", 7, 0.91)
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
                        # Leave a hole in the third high call. The
                        # baritone and the motor wind down in its place,
                        # then the old bend drags them both up to B.
                        for j, s in enumerate((2, 6, 12)):
                            if b != 2 or j == 2:
                                put(
                                    "flame",
                                    s * u,
                                    air[j],
                                    (7, 12, 6)[j],
                                    (0.47, 0.41, 0.56)[j],
                                )
                            if b == 2 and j < 2:
                                continue
                            twist = (".38>0>-.09", "-1.6>0>.09>0>-.33", ".17>0>-.13")[j]
                            key = up(air[j], -1 if b != 3 else -2)
                            size = (11, 20, 8)[j]
                            put(
                                "pull",
                                s * u,
                                key + "^bend=" + twist,
                                size,
                                0.98,
                                (0.26, 0.06, 0.36)[j],
                            )
                            put(
                                "lathe",
                                s * u,
                                key
                                + "^bend="
                                + twist
                                + "^turn="
                                + (".14>.93>.45>.08" if j == 1 else ".87>.31>.13"),
                                size - 1,
                                0.92,
                            )
                        if b in (2, 3):
                            # Keep four under the turning figure. Leave
                            # the original snare clear above that pedal.
                            for step, root in enumerate(("A1", "C2", "A1", "E1")):
                                put(
                                    "bloom",
                                    step * Q,
                                    root + "^bend=1.8>0>0>-.21",
                                    (11, 16, 21, 17)[step],
                                    0.73 if step % 2 == 0 else 0.52,
                                )
                        if b == 2:
                            for j, (s, key, size) in enumerate(
                                (
                                    (2, "E2", 10),
                                    (5, "D2", 8),
                                    (6, "C2", 11),
                                    (7, "B1", 8),
                                )
                            ):
                                twist = ("1.3>0>-.13", ".41>0", "-.3>0", "0>0>-1")[j]
                                put(
                                    "pull",
                                    s * u,
                                    key + "^bend=" + twist,
                                    size,
                                    1,
                                    0.12 if not j % 2 else 0.67,
                                )
                                put(
                                    "lathe",
                                    s * u,
                                    key + "^bend=" + twist + "^turn=.31>1>.17",
                                    size,
                                    0.94,
                                )
                            put("claw", 7 * u, "B1^force=.2>.99>.17", 7, 0.88)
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
                    # The ram. A A C B on 0 1 3 6, then let the motor
                    # finish the phrase on E. Second lap: take its E
                    # back on the low strings, then throw the mould down.
                    def ram(s, n, width, curve, fall="0", v=0.95, put=put):
                        put(
                            "slag",
                            s * 12,
                            n + "^bite=" + curve + "^sink=" + fall,
                            width * 12 - 3,
                            v,
                        )

                    if four != 3:
                        hit(0, "A1", 1, (0.78, 0.52, 0.92)[four], 1)
                        hit(1, "A1", 1, (0.96, 0.84, 0.76)[four], 0.87)
                        hit(3, "C2", 2 if b == 5 else 3, (0.07, 0.15, 0.02)[four], 1)
                        hit(6, "Bb1" if four == 2 else "B1", 1, 0.47, 0.99)
                        put("anvil", 0, "A1", 3 * u - 3, 0.87)
                        put("anvil", 3 * u, "C2", 4 * u - 4, 0.93)
                        put("anvil", 9 * u, "E1" if four < 2 else "A1", 6 * u, 0.98)
                        ram(0, "A1", 2, ".81>.23>.13", v=0.86)
                        ram(3, "C2", 3, ".17>.85>.25", v=0.79)
                        if four == 1:
                            # Two short blades against one continuous sweep.
                            if b == 1:
                                ram(
                                    9,
                                    "E2",
                                    7,
                                    ".14>.27>.47>1>.71>.18",
                                    "0>0>0>-3>-7>-12",
                                )
                            else:
                                # Reverse the table: lock the oscillator,
                                # let the bass string slide alone in the gap.
                                ram(9, "A1", 6, ".85>.12>.19>.62>.11")
                                race(12, "E2", 2, 0.96, "0>0>-3>-7")
                            for off in (10, 11, 14):
                                hit(off, "A1", 1, 0.93, 0.95)
                        else:
                            top = "E2" if not four else "A1"
                            if b < 4:
                                ram(9, top, 4, ".08>.28>.95>1>.54", "-5>-1>0>0>0")
                                horn(9, up(top), 3, 0.82)
                            else:
                                ram(9, top, 6, ".88>.64>.3>.17>.08", "0>0>0>-.5>-1")
                                horn(12, up(top), 2, 0.7)
                            if b >= 4:
                                hit(9, top, 4, 0.08, 1)
                            hit(13, top, 2, 0.14, 1)
                            hit(15, top, 1, 0.12, 0.96)
                            toll(15, up(top, 2), 1, 0.92)
                    else:
                        # An open wall followed by a falling machine.
                        hit(0, "A1", 4, 0.04, 1)
                        hit(4, "A1", 1, 0.93, 1)
                        hit(5, "A1", 1, 0.95, 0.91)
                        ram(0, "A1", 6, ".12>.51>.87>.47>.26")
                        put("anvil", 0, "A1", 6 * u, 0.97)
                        if not last:
                            hit(6, "E2", 1, 0.1, 1)
                            ram(8, "E2", 4, "1>.8>.34>.1", "0>-1>-6>-12")
                            race(8, "E2", 4, 0.92, "0>0>-5>-12")
                        else:
                            # Catch the swung E B C on the way out of
                            # straight time. Each answer grows a register;
                            # leave alternate thirds free for the toms.
                            for j, k in enumerate((7, 9, 11)):
                                toe = k * SWING
                                swivel = ("-7>-1>0>.13", ".65>0>-.14", "1.1>0>0>-.45")[
                                    j
                                ]
                                arc = "^swivel=" + swivel
                                put(
                                    "borax",
                                    toe,
                                    ("E4", "B3", "C4")[j]
                                    + arc
                                    + "^rivet=.31>.97>.62>.12",
                                    (7, 7, 10)[j],
                                    0.92,
                                )
                                if j:
                                    put(
                                        "burden",
                                        toe,
                                        ("B1", "C2")[j - 1] + arc,
                                        7 if j == 1 else 10,
                                        0.94,
                                    )
                                if j == 2:
                                    for side, tool in enumerate(("hardieL", "hardieR")):
                                        put(
                                            tool,
                                            toe + side,
                                            "C2,G2" + arc + "^up=1",
                                            9 - side,
                                            0.97 - 0.05 * side,
                                            0.31,
                                        )
                                put(
                                    "wire",
                                    k * SWING,
                                    ("E3", "B2", "C3")[j],
                                    SWING - 2,
                                    0.88,
                                )
                    # The back wall moves in time with the half-time snare.
                    put(
                        "hall",
                        98,
                        "s",
                        68 if four == 1 else 80,
                        0.88 if four == 2 else 0.98,
                    )
                    if not last:
                        put("wheelroom", 0, "c" if not four else "x", 94, 0.84)
                        if four != 3:
                            put("wheelroom", 96, "c", 92, 0.72)
                    if four in (0, 2):
                        put("heat", 0, "A2" if not four else "Bb2", BAR - 3, 0.84)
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
            # Double the last turn into a rolling low pickup. Let the
            # bell fall to the string, then let the current answer.
            winding = part == "march2" and b >= 4
            counter = part == "roll" and b == 10
            if winding or counter or (part == "march2" and b == 3):
                if counter:
                    strokes = (
                        (2, "E2", 10),
                        (5, "D2", 8),
                        (6, "C2", 17),
                        (9, "B1", 12),
                    )
                elif b == 3:
                    strokes = ((9, "C2", 11), (10, "B1", 9), (11, "A1", 7))
                else:
                    strokes = (
                        (0, "A1", 14),
                        (1, "A1", 7),
                        (2, "A1", 9),
                        (3, "C2", 25),
                        (5, "E2" if four % 2 else "A1", 49 if last else 9),
                    )
                    if not last:
                        strokes += ((7, "D2" if four else "B1", 12),)
                        if four == 1:
                            strokes += ((9, "Bb1", 16),)
                if counter:
                    # Put a short A on the heel. Let the motor and bass
                    # finish the climb to B without either pair of amps.
                    put(
                        "sprocket",
                        8 * u,
                        "A1^torque=.56>0>-.08^rasp=.94>.31>.08",
                        8,
                        0.96,
                    )
                for j, (s, key, span) in enumerate(strokes):
                    if counter and s == 9:
                        put(
                            "sprocket",
                            s * u,
                            "B1^torque=.17>0>-.13^rasp=.97>.48>.07",
                            8,
                            0.94,
                        )
                        put("toe", s * u, "k", 9, 0.93)
                        continue
                    ring = span >= 16
                    bend = (
                        "1.1>.17>0>-.11>-.36"
                        if ring
                        else (".17>0>-.13" if j % 2 else ".77>.08>0")
                    )
                    for side, name in enumerate(("chainL", "chainR")):
                        tone = (
                            key
                            if not ring
                            else key + "," + (up(key) if side else FIFTH[key])
                        )
                        mute = (
                            0.13
                            if ring
                            else (0.38, 0.96, 0.71, 0.44)[(j + side + four) % 4]
                        )
                        lag = side * (2 if ring else 1)
                        put(
                            name,
                            s * u + lag,
                            tone + f"^up={(j + side) % 2}^torque={bend}",
                            span - lag,
                            0.99 - 0.04 * side if ring or not j else 0.91 - 0.06 * side,
                            mute,
                        )
                    put(
                        "sprocket",
                        s * u,
                        key
                        + "^torque="
                        + bend
                        + "^rasp="
                        + (".21>.92>.38>.09" if ring else ".97>.48>.07"),
                        span,
                        0.98 if not j else 0.87,
                    )
                    put("toe", s * u, "k", min(span, 9), 0.93 if j != 1 else 0.74)
                if winding:
                    for s in (0, 3, 6, 9):
                        if last and s >= 6:
                            break
                        lag = 2 if s == 6 else 0
                        put(
                            "bore",
                            s * u + lag,
                            ("A1", "C2", "A1", "E1")[s // 3] + "^sink=.51>0>-.12",
                            13 if s in (6, 9) else 16,
                            0.94,
                        )
                    if not last:
                        put("ringback", 6 * u + 2, "s", 24, 0.99)
                        # A C / B E / E A, cut off on the downbeat.
                        for j, s in enumerate((8, 10)):
                            key = (("A3", "C4"), ("B3", "E4"), ("E4", "A3"))[four][j]
                            put(
                                "spark",
                                s * u,
                                key + "^swell=.13>.86>1>.26^rise=-.52>0>.11>-.04",
                                14 if j == 0 else 25,
                                0.94,
                            )
                            if j == 1:
                                put(
                                    "overtone",
                                    s * u + 1,
                                    up(key) + "^torque=1.01>.14>0>-.3",
                                    22,
                                    0.95,
                                    0.1,
                                )
                    else:
                        put("ringback", 3 * u + 2, "s", 18, 0.94)
            # Give the guitars separate picks and downstroke lengths. The sub
            # moves only on the most important accents; it never copies the roll.
            # Start with the old solitary picks. Once the room opens
            # up, the same ram that drives the breakdown is always
            # trying to get out from underneath the brass.
            heavy = part in ("march", "march2", "blow", "roll", "return", "anthem") or (
                part == "anthem2" and b not in (4, 5, 6, 7)
            )
            if heavy and march:
                put("anvil", 0, "A1", 3 * u - 3, 0.78)
                put("anvil", 3 * u, "C2", 2 * u - 3, 0.79)
                put("slag", 0, "A1^bite=.78>.12>.19", 2 * u - 4, 0.74)
                put("slag", 3 * u, "C2^bite=.19>.62>.73>.16", 2 * u - 3, 0.86)
                if climb:
                    put("anvil", 6 * u, "G1", u - 3, 0.86)
                    put("slag", 8 * u, "A1^bite=.91>.12", u - 4, 0.93)
                    put("anvil", 10 * u, "C2", u - 2, 0.92)
                    put("slag", 10 * u, "C2^bite=.3>.94>.16", u - 4, 0.84)
                elif four in (0, 2):
                    floor = "E1" if four == 0 else "G1"
                    put("anvil", 7 * u, "B1", 2 * u, 0.79)
                    put("anvil", 10 * u, floor, 2 * u - 3, 0.85)
                    put("slag", 7 * u, "B1^bite=.2>.85>.18", 2 * u - 2, 0.82)
                    put(
                        "slag", 10 * u, up(floor) if not four else floor, 2 * u - 4, 0.8
                    )
                elif part == "return" and b == 5:
                    # Pull the sliding drone out for a bar. Play B B E
                    # on the dry bass, under the bell's B and E.
                    for s, key, length in ((6, "B1", 11), (8, "B1", 8), (11, "E2", 10)):
                        put("bass", s * u, key, length, 1 if s != 8 else 0.94)
                        put("kick", s * u, "k", 7, 0.99 if s != 8 else 0.88)
                elif four == 1:
                    put("anvil", 6 * u, "A1", 5 * u, 0.77)
                    put(
                        "slag",
                        6 * u,
                        "B1^bite=.11>.32>.8>.56>.28^sink=0>0>-2>-2>-7",
                        5 * u - 3,
                        0.91,
                    )
            elif heavy and part == "blow":
                put("slag", 0, root + "^bite=.16>.4>.91>.14", 5 * u, 0.92)
                put("anvil", 0, root, 4 * u, 0.86)
                if not last:
                    put("anvil", 6 * u, "A1", 3 * u, 0.8)
                    for j, n in enumerate(falls):
                        put("slag", (6 + j) * u, n + "^bite=.81>.17", u - 4, 0.86)
            elif heavy and part == "roll":
                for j, s in enumerate(wheel):
                    key = "Bb1" if four == 3 and j == 2 else CAST[j]
                    put(
                        "anvil",
                        s * u,
                        "E1" if j == 3 else key,
                        9 if counter and s == 9 else (2 if j % 2 == 0 else 3) * u - 4,
                        0.79,
                    )
                    if j in (0, 2):
                        put(
                            "slag",
                            s * u,
                            key + "^bite=.89>.14>.11",
                            9 if counter and s == 9 else 2 * u,
                            0.84,
                        )
            elif heavy and anthem:
                short = part == "anthem" and b in (3, 5, 7)
                put("anvil", 0, root, (2 if short else 5) * u, 0.8)
                if not short:
                    put("anvil", 6 * u, root, 4 * u, 0.7)
                if part == "anthem" and b < 2:
                    put("slag", 0, root + "^bite=.07>.27>.84>.19", 5 * u, 0.65)
            # Let the low answer grow out of the A C B E that was
            # struck on the opening bells. A phrase across the bar,
            # then stop the string as soon as the bell cuts in.
            grinding = part == "anthem" and b >= 2
            falling = part == "anthem2" and 4 <= b < 7
            if grinding:
                call = (
                    ((0, "C2", 5), (5, "B1", 4), (9, "E2", 3)),
                    ((0, "G1", 3), (3, "A1", 3)),
                    ((0, "A1", 6), (6, "C2", 3), (9, "B1", 3)),
                    ((0, "F1", 4), (4, "E2", 2)),
                    ((0, "C2", 4), (4, "B1", 2), (6, "A1", 6)),
                    ((0, "G1", 3), (3, "E2", 3)),
                )[b - 2]
                for j, (s, key, span) in enumerate(call):
                    tug = "-.83>-.07>0>.13>.01>-.14" if not j else ".67>.11>0>-.19"
                    if b == 6 and s == 6:
                        tug = "0>.18>1.79>2>2>1.87"
                    for side, amp in enumerate(("grindL", "grindR")):
                        lag = side * 2
                        chord = key if not side else key + "," + FIFTH[key]
                        put(
                            amp,
                            s * u + lag,
                            chord + f"^tug={tug}^up={j % 2}",
                            span * u - 5 - lag,
                            0.99 - 0.04 * side,
                            0.07 if span > 2 else 0.36,
                        )
                    put(
                        "coke",
                        s * u,
                        key
                        + "^tug="
                        + tug
                        + "^fire="
                        + (".11>.33>1>.64>.24" if span > 3 else ".94>.25>.08"),
                        span * u - 7,
                        0.94,
                    )
            if grinding or falling:
                for j, s in enumerate((0, 3, 6, 9)):
                    # Keep the press in four against the three chime
                    # strikes. Leave the last rising lip completely dry.
                    key = root if not j else ("A1", "C2", "B1", "E2")[(j + b) % 4]
                    if grinding and b % 2 and s >= 6:
                        continue
                    # Behind the press, not in front of the snare.
                    lag = 2 if (s == 6 if falling else s in (3, 9)) else 0
                    length = (
                        (16, 13, 18, 12)[(j + b) % 4]
                        if falling
                        else (23, 17, 22, 15)[(j + b) % 4]
                    )
                    put(
                        "pump",
                        s * u + lag,
                        key + "^edge=.92>.34>.08^pitch=.97>0>-.07",
                        length,
                        0.97 if not j % 2 else 0.84,
                    )
                    put("pedal", s * u + lag, "k", 11, 0.96 if not j % 2 else 0.84)
                    if falling or j in (0, 2):
                        put(
                            "rattle",
                            s * u + lag,
                            key
                            + "^edge="
                            + (".17>.91>.45>.13" if j % 2 else ".91>.34>.08"),
                            length - 2,
                            0.66 if falling and b == 5 and j == 2 else 0.90,
                            0.61 if j % 2 else 0.39,
                        )
                for s in (6,) if falling else (3, 9):
                    put("skin", s * u + 2, "s", 21, 0.94)
                if falling:
                    for j, s in enumerate((2, 5, 8, 11)):
                        if (j == b - 4 and b != 5) or j == 3:
                            put(
                                "rattleTom",
                                s * u,
                                ("t1", "t2", "t3", "ft")[j],
                                13,
                                0.84 + 0.04 * j,
                            )
            if heavy and not last and not grinding:
                put("wheelroom", 0, "c" if not four else "x", 90, 0.7 if four else 0.9)
                if four in (0, 2):
                    put("wheelroom", 2 * Q, "c", 84, 0.71)
            if part == "anthem2" and b in (10, 11):
                # The flywheel starts up under the last two bell lines.
                for j in range(16 if b == 10 else 12):
                    put(
                        "slag",
                        12 * j,
                        "A1^bite=.14>.73",
                        8,
                        0.29 + 0.019 * (j + 16 * (b - 10)),
                    )
                put(
                    "heat",
                    0,
                    "E3" if b == 10 else "A3",
                    BAR - 4 if b == 10 else 138,
                    0.59 if b == 10 else 0.88,
                )
            if opening and b in (1, 3):
                # Answer the bell in reverse register. The first answer
                # climbs to E. The next turns back to B and the slide.
                reply = (
                    ((6, "B1", 9), (8, "A1", 9), (10, "E2", 9))
                    if b == 1
                    else ((6, "B1", 12), (8, "A1", 6), (9, "B1", 12), (11, "Bb1", 9))
                )
                for j, (beat, key, gate) in enumerate(reply):
                    if b == 1 and not j:
                        gate += 1
                    bend = "^swivel=" + (
                        ".66>.04>0>-.19" if j < 2 else ".25>0>-.22>-.62"
                    )
                    for side, face in enumerate(("pealL", "pealR")):
                        pitch = key + "," + FIFTH[key] if not j else key
                        if j == 1 and b == 1:
                            pitch += "," + (up(key) if not side else FIFTH[key])
                        # Let the first fifth hang one tick longer on the
                        # left. Clip the right reply just inside it.
                        put(
                            face,
                            beat * SWING + side,
                            pitch + bend + "^up=" + str((j + side) % 2),
                            gate
                            - side
                            - (
                                2
                                if b == 1 and not j and side
                                else 1
                                if b == 1 and side
                                else 0
                            ),
                            0.99 - side * 0.03,
                            0.36 if not j else 0.12 if j == 1 and b == 1 else 0.89,
                        )
                    put("strickle", beat * SWING, key + bend, gate, 0.98)
                    if j < 2 or b == 1:
                        put(
                            "tuyere",
                            beat * SWING,
                            up(key, 2 if b == 1 else 1) + bend + "^rivet=1>.5>.72>.14",
                            gate,
                            0.93,
                        )
            if opening and last:
                # Pick up the stopped triplet with a low B to Bb.
                for s, key in [(9, "B1"), (11, "Bb1")]:
                    put(
                        "lathe",
                        s * u,
                        key + "^bend=.64>0>-.07^turn=.32>.9>.17",
                        10,
                        0.89,
                    )
                    put("pull", s * u, key + "^bend=.64>0>-.07", 11, 0.89, 0.61)
                    put("shoe", s * u, "k", 9, 0.69)
                    put(
                        "bloom",
                        s * u,
                        key + "^bend=.41>0>-.15",
                        13 if s == 9 else 11,
                        1,
                    )
            # Answer the last two high plucks from behind the backbeat.
            # Hold the triplet spacing against the straight cymbals.
            cast = part == "return" and 2 <= b <= 6
            if cast:
                figure = (
                    ((8, "A1", 9), (10, "A1", 9), (11, "C2", 12)),
                    ((8, "B1", 10), (10, "E2", 22)),
                    (
                        (0, "A1", 27),
                        (2, "A1", 9),
                        (3, "C2", 29),
                        (7, "B1", 13),
                        (10, "E2", 26),
                    ),
                    (
                        (0, "A1", 14),
                        (2, "A1", 10),
                        (3, "C2", 16),
                        (5, "C2", 11),
                        (8, "B1", 15),
                        (11, "E2", 12),
                    ),
                    (
                        (0, "A1", 14),
                        (2, "A1", 10),
                        (3, "C2", 16),
                        (5, "C2", 11),
                        (8, "B1", 13),
                        (11, "E2", 12),
                    ),
                )[b - 2]
                # Give the slam back to the wider pair for the first
                # three beats. Only the last E gets a new low double.
                if b == 4:
                    figure = figure[-1:]
                if b == 5:
                    # Let the B B E answer play without the wide pair.
                    # Close the next time round with the whole mill.
                    figure = figure[:4]
                for j, (s, k, w) in enumerate(figure):
                    release = w >= 22
                    lean = (
                        "1.31>.28>0>0>-.43"
                        if release
                        else ".13>0>-.47"
                        if j % 2
                        else ".8>.02>-.11"
                    )
                    for side, name in enumerate(("castL", "castR")):
                        lag = side * (2 if w >= 13 else 1)
                        note = (
                            k
                            if not release
                            else k + "," + (up(k) if side else FIFTH[k])
                        )
                        put(
                            name,
                            s * u + lag,
                            note + f"^up={(j + side) % 2}^recoil={lean}",
                            w - lag,
                            0.99 - 0.06 * side,
                            0.08
                            if release
                            else 0.92
                            if w < 11
                            else 0.48
                            if j % 2
                            else 0.19,
                        )
                    put(
                        "coil",
                        s * u,
                        k
                        + f"^recoil={lean}^stretch="
                        + (".08>.79>1>.14" if w >= 13 else ".89>.4>.13"),
                        w,
                        0.97,
                    )
                    put("foot", s * u, "k", min(w, 10), 0.77 if w < 11 else 0.99)
                if b in (2, 3):
                    hand = [h for h in hand if h[0] < 6]
                    for s, k, w in figure:
                        hit(s, k, 1, 0.64 if w <= 10 else 0.32, 0.91)
                if b >= 5:
                    hand = [h for h in hand if h[0] <= 3]
                    for s, k, _ in figure[3:]:
                        hit(s, k, 1, 0.47, 0.94)
                    for j, (s, key) in enumerate(
                        ((0, "A2"), (3, "C3"), (6, "B2"), (9, "E3"))
                    ):
                        if b == 5 and j == 2:
                            continue
                        put(
                            "gatehorn",
                            s * u,
                            key
                            + "^bark="
                            + (".85>.13>.04" if j % 2 else ".09>.93>.26")
                            + "^recoil=.25>0>-.06",
                            25 if not j % 2 else 15,
                            0.88 if not j % 2 else 0.96,
                        )
                for s in (9,) if b == 4 else (0, 3, 6, 9):
                    k = "A1" if s == 0 else "C2" if s == 3 else "B1" if b >= 4 else "A1"
                    if b == 5 and s == 6:
                        continue
                    put(
                        "bar",
                        s * u,
                        k + "^recoil=.71>0>-.09",
                        13 if b != 4 else 20,
                        0.89,
                    )
                    if s in (3, 9):
                        put("ironback", s * u + 2, "s", 18, 0.99)
            forge = part in ("fire", "march", "march2", "roll", "blow")
            for j, (s, n, width, pm, v) in enumerate(sorted(hand)):
                if part == "return" and b < 4:
                    if s in (5, 8):
                        continue
                    if s in (3, 6, 7):
                        width = 1
                if winding and not last and s >= 5:
                    width = 1
                    pm = 0.77 if s != 7 else 0.46
                at = s * u
                long = pm <= 0.18
                left = n + "," + FIFTH[n] if long else n
                right = left + "," + up(n) if long and width >= 3 else left
                length = u * width - (2 if long else 4)
                if part == "return" and b < 4 and s in (2, 6):
                    length = 6
                if cast and b != 4:
                    left = right = n
                    length = (
                        6 if s in (2, 10) else 11 if s in (3, 8) else min(length, 10)
                    )
                    pm = 0.92 if s == 2 else 0.39 if s in (0, 3) else 0.62
                    width = 1
                if part == "ring" and b >= 5 and s in (3, 9):
                    length = 7
                if part == "hammer" and s == 15:
                    length = 5
                if part == "hammer" and s == 1:
                    length = (6, 9, 5, 7)[four]
                if counter and s == 9:
                    # Dry B under the second kick. Clear the high C B
                    # reply before the low E swings back in.
                    put("bass", at, n, 9, v - 0.04)
                    put("shoe", at, "k", 11, v * 0.96)
                    put("boot", at, "k", min(length, 22), 0.95)
                    put("kick", at, "k", 7, v)
                    continue
                right_gate = length - 1
                if forge:
                    # Rubber on the two A's; steel on C. Let C reach
                    # past the snare; choke the B before the next A.
                    broad = (
                        long or (march and s == 0) or (part == "roll" and s in wheel)
                    )
                    if march and s == 2:
                        length = (6, 9, 7, 6)[four]
                    if march and not s:
                        pm = (0.67, 0.84, 0.51, 0.39)[four]
                        length = (18, 12, 15, 11)[four]
                    if broad:
                        note = left if march else n
                        width2 = min(length, 28)
                        fall = ".91>0>-.09" if not long else "1.4>.15>0>0>-.18"
                        for side, name in enumerate(("pitL", "pitR")):
                            lag = side * (2 if width2 >= 11 else 1)
                            bend = fall if not side else ".48>.11>0>-.07"
                            put(
                                name,
                                at + lag,
                                note + f"^bend={bend}^up={(side + j) % 2}",
                                width2 - lag,
                                v - 0.05 * side,
                                0.08 if long else 0.49 if march else 0.24,
                            )
                        put(
                            "claw",
                            at,
                            n + "^force=" + (".3>1>.63>.13" if long else "1>.37>.05"),
                            min(length, 10 if long else 6),
                            v,
                        )
                        if long or march and not s:
                            put(
                                "bite",
                                at + length - 5,
                                n + "^force=.11>.85>.24",
                                5,
                                0.82,
                            )
                    if opening or (part == "roll" and (not s or s in (4, 9, 13))):
                        put("shoe", at, "k", min(length, 11), v * 0.96)
                    if opening and (s == 0 or long):
                        put("bloom", at, n + "^bend=.38>0>-.14", length, 0.92)
                put("left", at, left, length, v, pm)
                # Keep the right hand steady against the clipped left.
                put("right", at, right, right_gate, v - 0.02, min(1, pm + 0.035))
                # A short beater under the pedal. Open up the other
                # cabinet pair only when the chord can ring.
                if part == "hammer" or heavy:
                    put(
                        "boot",
                        at,
                        "k",
                        min(length, 22),
                        0.95 if width > 1 or not s else 0.77,
                    )
                if (part == "hammer" and s in (0, 3, 6, 9, 13) and width > 1) or (
                    heavy and width > 1 and pm < 0.3
                ):
                    drag = part == "hammer" and s == 3 and b in (4, 5, 6)
                    put("stack", at, left, length, 0.89, 0.07 if drag else 0.19)
                    put(
                        "grit",
                        at + 1,
                        right,
                        34 if drag else length - 1,
                        0.85,
                        0.44 if b == 5 else 0.28,
                    )
                elif part == "hammer" and s == 6 and b % 4 != 3:
                    # A little of the chord stays open behind the snare.
                    put("stack", at, n, 22 if four == 1 else 19, 0.76, 0.33)
                    put("grit", at + 1, n, 16 if four == 2 else 14, 0.7, 0.41)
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
                    put(
                        "snare",
                        beat * Q + 2,
                        "s",
                        12,
                        0.32 if winding and not last else 0.98,
                    )
                    if forge:
                        put("shell", beat * Q + 2, "s", 21, 0.94 if beat == 1 else 0.99)
                    if heavy:
                        put(
                            "hall",
                            beat * Q + 2,
                            "s",
                            min(70, BAR - beat * Q - 3),
                            0.87 if beat == 1 else 0.95,
                        )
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
    # A motor modulating its own teeth: changing the pitch of the
    # slave alters the rasp while the lower pair stay locked.
    slag = synth(
        "Ram, laminated saw and travelling pulse.",
        [
            {"name": "axle", "wave": "saw", "level": "-4dB"},
            {"wave": "saw", "ratio": 1.011, "level": "-6dB"},
            {
                "wave": "saw",
                "sync": "axle",
                "semi": mod(8, "expr.bite", 27),
                "level": "-2dB",
            },
            {
                "wave": "pulse",
                "ratio": 2.003,
                "level": "-9dB",
                "width": mod(0.44, "expr.bite", -0.32),
            },
            "sine level=-6dB",
        ],
        "2ms 120ms .91 29ms",
        pitch=mod(0, "expr.sink", 1),
        filters=[{"kind": "lp", "cutoff": mod(620, "expr.bite", 3.55), "q": 1.38}],
    )
    track(
        "slag",
        slag,
        -10,
        0,
        [
            "hp cutoff=37",
            "distbox kind=guvnor gain=.77 tight=.31 mid=.62 tone=.74 mix=.79",
            "filter kind=peak cutoff=310 q=1.3 gain=-4dB",
            "lp cutoff=6500",
            {
                "type": "pump",
                "on": "kick",
                "depth": "-4dB",
                "attack": "1ms",
                "release": "75ms",
            },
        ],
        seed=191,
    )
    track(
        "stack",
        {"extends": "m8-gojira fx.0.gain=0.82 fx.0.presence=0.86 layers.0.pick=0.15"},
        2.6,
        -0.96,
        [
            "hp cutoff=100",
            "filter kind=peak cutoff=2450 q=1 gain=-2dB",
            "lp cutoff=6200",
        ],
        seed=192,
    )
    track(
        "heat",
        synth(
            "Distant shearing metal.",
            [
                "saw ratio=1.013",
                "saw ratio=1.491 level=-3dB",
                "pulse ratio=3.81 level=-8dB",
            ],
            "95ms 270ms .63 150ms",
            pitch=mod(0, "env.bow", 12),
            env={"bow": "1.6s 210ms .52 90ms"},
            filters=[{"kind": "bp", "cutoff": mod(660, "env.bow", 2.8), "q": 1.92}],
        ),
        -14,
        0.57,
        ["hp cutoff=550", "reverb kind=room decay=1.5s mix=.56 predelay=20ms"],
        seed=193,
    )
    track(
        "hall",
        "metal-kit-phys",
        3.0,
        0.04,
        [
            "hp cutoff=140",
            "filter kind=peak cutoff=630 q=1.1 gain=-6dB",
            "filter kind=highshelf cutoff=2900 gain=4dB",
            "compressor threshold=-22dB ratio=5 attack=8ms release=104ms makeup=5dB",
            "reverb kind=room decay=1.1s mix=.39 predelay=15ms",
        ],
        seed=194,
    )
    track(
        "wheelroom",
        "metal-kit-punch",
        4,
        -0.37,
        ["hp cutoff=720", "reverb kind=room decay=.91s mix=.25 predelay=11ms"],
        seed=195,
    )
    track(
        "boot",
        "metal-kit-phys",
        6,
        0,
        [
            "hp cutoff=38",
            "filter kind=peak cutoff=78 q=1.2 gain=3.5dB",
            "filter kind=peak cutoff=3200 q=1.3 gain=3dB",
        ],
        seed=196,
    )
    track(
        "anvil",
        synth(
            "The weight stays behind when the hammer lifts.",
            ["sine", "sine ratio=2.005 level=-7dB", "saw ratio=.997 level=-19dB"],
            "9ms 170ms .76 54ms",
            pitch=mod(0, "env.hit", 6),
            env={"hit": "1ms 39ms 0 10ms"},
        ),
        -6,
        0,
        [
            "hp cutoff=34",
            "lp cutoff=225",
            {
                "type": "pump",
                "on": "kick",
                "depth": "-4dB",
                "attack": "2ms",
                "release": "82ms",
            },
        ],
        seed=197,
    )
    track(
        "grit",
        {
            "extends": "m8-gojira fx.0.gain=.67 fx.0.mid=.48 fx.1.blend=.63 layers.0.pick=.182 layers.0.pickup=.215"
        },
        2.8,
        0.96,
        ["hp cutoff=103", "lp cutoff=6350"],
        seed=198,
    )
    # Lift the pressure off the drum head just before the stick.
    # Only the two long guitars duck; let the cymbal trail over it.
    lift = [["0b", 0]]
    for bar in range(80, 88):
        for dt, v in ((1.75, 0), (1.9, 1), (2.06, 1), (2.21, 0)):
            lift.append([f"{4 * bar + dt:g}b", v])
    for tr in tracks:
        if tr["name"] in ("stack", "grit"):
            tr["auto"] = {"lift": {"points": lift}}
            tr["fx"].append({"type": "gain", "gain": mod("0dB", "auto.lift", -8)})
    for name, pan, grip, mic, seed in [
        ("pitL", -0.96, 0.124, 0.19, 311),
        ("pitR", 0.96, 0.201, 0.71, 312),
        ("pull", 0.19, 0.17, 0.47, 313),
    ]:
        track(
            name,
            {
                "extends": f"m8-gojira layers.0.pick={grip} layers.0.pickup={grip + 0.038} layers.0.click=.33 layers.0.scrape=.38 fx.0.gain=.72 fx.0.sag=.63 fx.1.blend={mic}",
                "synth": {"amp": ".6ms 0 1 29ms", "pitch": mod(0, "expr.bend", 1)},
            },
            5.8 if name != "pull" else 7,
            pan,
            [
                "hp cutoff=89",
                "filter kind=peak cutoff=321 q=.81 gain=-3.8dB",
                "lp cutoff=5800",
                "reverb kind=room decay=.59s mix=.24 predelay=14ms",
            ],
            seed=seed,
        )
    track(
        "lathe",
        synth(
            "The spindle turns faster as the hand opens.",
            [
                {"wave": "saw", "name": "spindle", "level": "-5dB"},
                {
                    "wave": "saw",
                    "sync": "spindle",
                    "semi": mod(9, "expr.turn", 26),
                    "level": "-4dB",
                },
                "pulse width=.39 ratio=.498 level=-3dB",
                "saw ratio=1.011 level=-7dB",
                {"type": "noise", "level": mod("-46dB", "expr.turn", 24)},
            ],
            "1ms 173ms .63 27ms",
            pitch=mod(0, "expr.bend", 1),
            filters=[{"kind": "lp", "cutoff": mod(538, "expr.turn", 3.19), "q": 1.15}],
        ),
        -2.8,
        -0.19,
        [
            "hp cutoff=66",
            "distbox kind=shredmaster gain=.67 tight=.56 tone=.61 mid=.48 mix=.84",
            "flanger kind=jet rate=.41 depth=.54 manual=.47 feedback=.51 spread=.92 warmth=.62 mix=.36",
            "lp cutoff=4430",
        ],
        seed=314,
    )
    track(
        "bloom",
        synth(
            "Pressure on the A, C and E.",
            [
                "sine",
                "sine ratio=2.004 level=-3dB",
                "pulse ratio=.501 width=.39 level=-11dB",
            ],
            "1ms 113ms .73 37ms",
            pitch=mod(0, "expr.bend", 1),
        ),
        -5,
        0,
        ["hp cutoff=37", "lp cutoff=183"],
        seed=315,
    )
    for name, pan, amp, seed in [
        ("claw", -0.33, ".3ms 57ms .31 21ms", 316),
        ("bite", 0.39, "2ms 35ms .26 38ms", 317),
    ]:
        track(
            name,
            synth(
                "Edge of the plectrum, dragged across the winding.",
                [
                    {"type": "noise", "level": mod("-27dB", "expr.force", 24)},
                    {
                        "type": "scrap",
                        "scrap": {
                            "kind": "rail",
                            "strike": 0.83,
                            "rattle": 0.35,
                            "size": 0.55,
                            "decay": 0.24,
                            "grit": 0.84,
                            "spread": 0.87,
                        },
                    },
                ],
                amp,
                filters=[
                    {"kind": "bp", "cutoff": mod(570, "expr.force", 2.74), "q": 0.91}
                ],
            ),
            -1 if name == "claw" else 5.4,
            pan,
            [
                "hp cutoff=312",
                "distbox kind=guvnor gain=.63 tight=.47 mid=.54 tone=.62 mix=.59",
                "reverb kind=room decay=.44s mix=.24 predelay=11ms",
            ],
            seed=seed,
        )
    track(
        "shoe",
        "metal-kit-phys",
        6,
        0,
        [
            "hp cutoff=37",
            "filter kind=peak cutoff=78 q=.88 gain=3.5dB",
            "lp cutoff=4110",
        ],
        seed=318,
    )
    track(
        "shell",
        "metal-kit-phys",
        7,
        0.03,
        [
            "hp cutoff=114",
            "filter kind=peak cutoff=670 q=1.22 gain=-5dB",
            "compressor threshold=-18dB ratio=4 attack=15ms release=121ms makeup=4dB",
            "reverb kind=room decay=.79s mix=.32 predelay=17ms",
        ],
        seed=319,
    )
    nip = [["0b", 0]]
    for bar in (*range(1, 24), *range(32, 40), *range(48, 60)):
        # Slip off the low pick as the snare takes over. In the
        # mill leave space for the half-step bend on the way back.
        points = [(1 + 2 / 48, 1), (3 + 2 / 48, 1)]
        if bar in (3, 15, 39):
            points.pop()
        if 4 <= bar < 16 or 32 <= bar < 40:
            points.append((2 / 3, 0.67))
        if bar == 50:
            points.extend([(0.5, 0.78), (1.25, 0.73), (1.5, 0.41), (1.75, 0.58)])
        if 48 <= bar < 56:
            points.append((2.75, 1.45))
        for beat, depth in sorted(points):
            for dt, val in ((-0.17, 0), (-0.135, depth), (-0.025, depth), (0, 0)):
                nip.append([f"{4 * bar + beat + dt:.6f}b", val])
    for name, pan, pick, mic, gain, seed in [
        ("grindL", -0.83, 0.091, 0.34, 6.5, 941),
        ("grindR", 0.91, 0.173, 0.76, 6.3, 942),
        ("tong", -0.17, 0.145, 0.49, 5.4, 943),
    ]:
        track(
            name,
            {
                "extends": f"m8-gojira layers.0.pick={pick} layers.0.pickup={pick + 0.038} layers.0.scrape=.27 layers.0.click=.31 fx.0.sag=.74 fx.0.presence=.67 fx.0.gain=.78 fx.1.blend={mic}",
                "synth": {"amp": "1ms 0 1 24ms", "pitch": mod(0, "expr.tug", 1)},
            },
            gain,
            pan,
            [
                "hp cutoff=86",
                "filter kind=peak cutoff=319 q=1 gain=-3.7dB",
                "lp cutoff=5440",
                "reverb kind=room decay=.43s mix=.16 predelay=11ms",
            ],
            seed=seed,
        )
    track(
        "coke",
        synth(
            "Follow the low bend, then open the grate.",
            [
                {"wave": "saw", "name": "kiln", "level": "-6dB"},
                {
                    "wave": "saw",
                    "sync": "kiln",
                    "semi": mod(7, "expr.fire", 26),
                    "level": "-5dB",
                },
                "pulse ratio=1.013 width=.32 level=-9dB",
                "saw ratio=.497 level=-5dB",
                {"type": "noise", "level": mod("-39dB", "expr.fire", 20)},
            ],
            "1ms 124ms .67 31ms",
            pitch=mod(0, "expr.tug", 1),
            filters=[{"kind": "lp", "cutoff": mod(371, "expr.fire", 3.14), "q": 1.27}],
        ),
        -3.6,
        -0.14,
        [
            "hp cutoff=47",
            "distbox kind=guvnor gain=.71 tight=.56 mid=.53 tone=.64 mix=.82",
            "lp cutoff=4290",
        ],
        seed=944,
    )
    track(
        "pump",
        synth(
            "Rounded quarter below the whistle.",
            [
                "sine",
                "sine ratio=1.992 level=-5dB",
                "saw ratio=.504 level=-7dB",
                "pulse ratio=1.008 width=.33 level=-11dB",
            ],
            "1ms 137ms .77 25ms",
            pitch=mod(0, "expr.pitch", 1),
            filters=[{"kind": "lp", "cutoff": mod(173, "expr.edge", 3.08), "q": 1.14}],
        ),
        -2.5,
        0,
        ["hp cutoff=36", "lp cutoff=967"],
        seed=945,
    )
    track(
        "rattle",
        synth(
            "Shudder on the release of each blow.",
            [
                "saw ratio=.998",
                "pulse ratio=1.007 width=.37 level=-5dB",
                {"type": "noise", "level": mod("-37dB", "expr.edge", 21)},
            ],
            "1ms 83ms .66 19ms",
            filters=[{"kind": "lp", "cutoff": mod(283, "expr.edge", 3.31), "q": 1.42}],
        ),
        -4.7,
        0.21,
        [
            "hp cutoff=91",
            "distbox kind=shredmaster gain=.67 tight=.48 tone=.66 mid=.56 mix=.83",
            "lp cutoff=3780",
        ],
        seed=946,
    )
    track(
        "skin",
        "metal-kit-phys",
        6,
        0.03,
        [
            "hp cutoff=128",
            "filter kind=peak cutoff=659 q=1.24 gain=-5.5dB",
            "compressor threshold=-19dB ratio=3.7 attack=13ms release=115ms makeup=3dB",
            "reverb kind=room decay=.59s mix=.25 predelay=13ms",
        ],
        seed=947,
    )
    track(
        "pedal",
        "metal-kit-phys",
        6.1,
        0,
        [
            "hp cutoff=37",
            "filter kind=peak cutoff=77 q=.86 gain=2.4dB",
            "lp cutoff=3870",
        ],
        seed=948,
    )
    track(
        "rattleTom",
        "metal-kit-phys",
        5.9,
        0.19,
        ["hp cutoff=55", "reverb kind=room decay=.47s mix=.24 predelay=8ms"],
        seed=949,
    )
    hammer = [["0b", 0]]
    for b in (*range(26, 32), *range(72, 75)):
        marks = {
            k * Q + int(k == 2 if b >= 72 else k in (1, 3)) * 2: 1 for k in range(4)
        }
        if b >= 72:
            marks.update({j * 16: 0.74 for j in (2, 5, 8, 11)})
        else:
            for s, _, _ in AIR[b % 4]:
                if s % 3:
                    marks[s * 16] = 0.87
            if b == 30:
                marks[64] = 0.76
        for tick, depth in sorted(marks.items()):
            for x, v in ((-8, 0), (-6.4, depth), (-0.7, depth), (0, 0)):
                hammer.append([f"{b * 4 + (tick + x) / 48:.7f}b", v])
    for name, pan, seed, pick, mic, db in [
        ("chainL", -0.89, 951, 0.083, 0.26, 7.9),
        ("chainR", 0.86, 952, 0.169, 0.73, 7.4),
        ("overtone", 0.28, 953, 0.129, 0.59, 5.3),
    ]:
        track(
            name,
            {
                "extends": f"m8-gojira layers.0.pick={pick} layers.0.pickup={pick + 0.016} layers.0.scrape=.33 layers.0.click=.41 fx.0.sag=.61 fx.0.presence=.77 fx.0.gain=.69 fx.1.blend={mic}",
                "synth": {"amp": "1ms 0 1 17ms", "pitch": mod(0, "expr.torque", 1)},
            },
            db,
            pan,
            [
                "hp cutoff=85",
                "filter kind=peak cutoff=333 q=1.2 gain=-3.1dB",
                "lp cutoff=5920",
            ],
            seed=seed,
        )
    track(
        "sprocket",
        synth(
            "The release catches on the string and pulls the synced tooth.",
            [
                {"wave": "saw", "name": "cog", "level": "-5dB"},
                {
                    "wave": "saw",
                    "sync": "cog",
                    "semi": mod(4, "expr.rasp", 27),
                    "level": "-6dB",
                },
                "sine ratio=2.004 level=-4dB",
                "pulse ratio=.994 width=.29 level=-7dB",
            ],
            "1ms 78ms .75 13ms",
            pitch=mod(0, "expr.torque", 1),
            filters=[{"kind": "lp", "cutoff": mod(422, "expr.rasp", 3.2), "q": 1.19}],
        ),
        -2.5,
        -0.07,
        [
            "hp cutoff=62",
            "distbox kind=guvnor gain=.58 tight=.57 mid=.63 tone=.62 mix=.65",
            "lp cutoff=4170",
        ],
        seed=954,
    )
    track(
        "bore",
        synth(
            "Under the loose link, a wheel that keeps a square beat.",
            ["sine", "saw ratio=.993 level=-9dB", "sine ratio=2.008 level=-3dB"],
            "1ms 108ms .47 17ms",
            pitch=mod(0, "expr.sink", 1),
        ),
        -1.9,
        0,
        ["hp cutoff=38", "lp cutoff=1190"],
        seed=955,
    )
    track(
        "spark",
        synth(
            "Back EMF between the last two blows. The upper partials split, then rejoin.",
            [
                "saw level=-6dB",
                "pulse width=.32 ratio=1.007 level=-5dB",
                "sine ratio=2.017 level=-5dB",
                "sine ratio=3.98 level=-9dB",
                "saw ratio=.502 level=-7dB",
            ],
            "2ms 99ms .7 28ms",
            pitch=mod(0, "expr.rise", 1),
            filters=[{"kind": "lp", "cutoff": mod(783, "expr.swell", 2.83), "q": 1.43}],
        ),
        -0.9,
        -0.23,
        [
            "hp cutoff=162",
            "distbox kind=shredmaster gain=.52 tight=.51 mid=.56 tone=.65 mix=.52",
            "lp cutoff=5380",
            "reverb kind=room decay=.41s mix=.19 predelay=14ms",
        ],
        seed=956,
    )
    track(
        "ringback",
        "metal-kit-phys",
        9.5,
        0.05,
        [
            "hp cutoff=109",
            "filter kind=peak cutoff=516 q=1.2 gain=-4.2dB",
            "compressor threshold=-19dB ratio=4 attack=14ms release=118ms makeup=4dB",
            "reverb kind=room decay=.66s mix=.27 predelay=13ms",
        ],
        seed=957,
    )
    track("toe", "metal-kit-phys", 5.7, 0, ["hp cutoff=38", "lp cutoff=3980"], seed=958)
    recede = [
        ["0b", 0],
        ["142.82b", 0],
        ["143b", 0.63],
        ["144b", 1],
        ["157.46b", 1],
        ["157.66b", 0],
    ]
    for tr in tracks:
        name = tr["name"]
        if name in (
            "shell",
            "wheelroom",
            "hall",
            "anvil",
            "slag",
            "stack",
            "grit",
            "pitL",
            "pitR",
            "bite",
            "bellplate",
            "press",
            "flame",
        ):
            tr.setdefault("auto", {})["recede"] = {"points": recede}
            tr.setdefault("fx", []).append(
                {
                    "type": "gain",
                    "gain": mod(
                        "0dB",
                        "auto.recede",
                        -19
                        if name in ("shell", "hall", "wheelroom", "slag", "bite")
                        else -11.5,
                    ),
                }
            )
        if name in ("flame", "bellows"):
            tr.setdefault("auto", {})["exchange"] = {
                "points": [
                    ["0b", 0],
                    ["232.32b", 0],
                    ["232.49b", 1],
                    ["234.72b", 1],
                    ["234.98b", 0],
                ]
            }
            tr.setdefault("fx", []).append(
                {"type": "gain", "gain": mod("0dB", "auto.exchange", -21)}
            )
    drive = [["0b", 0]]
    for b in (35, 36, 37, 38, 39, 58):
        for s in (
            (9, 10, 11)
            if b == 35
            else (0, 2, 4, 5, 6, 9, 12, 13)
            if b == 58
            else range(6 if b == 39 else 11)
        ):
            tick = s * (12 if b == 58 else 16)
            depth = 1.24 if b in (36, 37, 38) and s in (6, 8, 10) else 0.81
            for x, v in ((-9, 0), (-6.8, depth), (-0.48, depth), (0, 0)):
                drive.append([f"{b * 4 + (tick + x) / 48:.7f}b", v])
    for name, pan, seed, grip, pickup, wet, g in [
        ("castL", -0.94, 1001, 0.083, 0.123, 0.36, 9.3),
        ("castR", 0.94, 1002, 0.164, 0.19, 0.71, 9.1),
    ]:
        track(
            name,
            {
                "extends": f"m8-gojira layers.0.pick={grip} layers.0.pickup={pickup} layers.0.scrape=.27 layers.0.click=.41 fx.0.sag=.69 fx.0.presence=.74 fx.0.gain=.7 fx.1.blend={wet}",
                "synth": {"amp": "1ms 0 1 17ms", "pitch": mod(0, "expr.recoil", 1)},
            },
            g,
            pan,
            [
                "hp cutoff=76",
                "filter kind=peak cutoff=342 q=1.31 gain=-3.2dB",
                "lp cutoff=5310",
            ],
            seed=seed,
        )
    track(
        "coil",
        synth(
            "The back of the pick catches the winding.",
            [
                {"name": "pin", "wave": "saw", "level": "-6dB"},
                {
                    "wave": "saw",
                    "sync": "pin",
                    "semi": mod(5, "expr.stretch", 29),
                    "level": "-4dB",
                },
                "sine ratio=2.002 level=-4dB",
                "pulse width=.35 ratio=.993 level=-6dB",
            ],
            "1ms 110ms .7 12ms",
            pitch=mod(0, "expr.recoil", 1),
            filters=[
                {"kind": "lp", "cutoff": mod(381, "expr.stretch", 3.3), "q": 1.22}
            ],
        ),
        -0.9,
        -0.09,
        [
            "hp cutoff=74",
            "distbox kind=shredmaster gain=.57 tone=.61 mid=.6 tight=.65 mix=.68",
            "lp cutoff=4470",
        ],
        seed=1003,
    )
    track(
        "gatehorn",
        synth(
            "Strike in quarters. Open into the next triplet.",
            [
                "saw level=-6dB",
                "pulse ratio=1.008 width=.34 level=-6dB",
                "sine ratio=2.003 level=-4dB",
                "sine ratio=2.991 level=-7dB",
                "saw ratio=2.012 level=-8dB",
            ],
            "2ms 75ms .94 23ms",
            pitch=mod(0, "expr.recoil", 1),
            filters=[{"kind": "lp", "cutoff": mod(695, "expr.bark", 3.1), "q": 1.17}],
        ),
        0.77,
        0.22,
        [
            "hp cutoff=134",
            "distbox kind=guvnor gain=.43 tone=.68 mid=.64 tight=.47 mix=.42",
            "reverb kind=room decay=.37s predelay=9ms mix=.23",
        ],
        seed=1004,
    )
    track(
        "bar",
        synth(
            "Short pressure on the steel bar.",
            [
                "sine level=-2dB",
                "sine ratio=2.008 level=-5dB",
                "pulse width=.42 ratio=.997 level=-10dB",
            ],
            "1ms 59ms .7 13ms",
            pitch=mod(0, "expr.recoil", 1),
        ),
        -1.3,
        0,
        ["hp cutoff=42", "lp cutoff=1170"],
        seed=1005,
    )
    track(
        "foot", "metal-kit-phys", 6.3, 0, ["hp cutoff=39", "lp cutoff=3540"], seed=1006
    )
    track(
        "ironback",
        "metal-kit-phys",
        8.3,
        -0.07,
        [
            "hp cutoff=95",
            "filter kind=peak cutoff=252 q=1.32 gain=2.6dB",
            "compressor threshold=-18dB ratio=4 attack=13ms release=97ms makeup=3dB",
            "reverb kind=room decay=.63s mix=.31 predelay=13ms",
        ],
        seed=1007,
    )
    for tr in tracks:
        name = tr["name"]
        if name in (
            "anvil",
            "slag",
            "stack",
            "grit",
            "teeth",
            "wheelroom",
            "hall",
            "bellows",
            "wire",
            "lip",
            "tongue",
            "flame",
            "press",
        ):
            tr.setdefault("auto", {})["throw"] = {
                "points": [
                    ["0b", 0],
                    ["359.88b", 0],
                    ["360b", 1],
                    ["367.84b", 1],
                    ["368b", 0],
                    ["371.86b", 0],
                    ["372b", 1],
                    ["379.91b", 1],
                    ["380b", 0],
                ]
            }
            tr.setdefault("fx", []).append(
                {
                    "type": "gain",
                    "gain": mod(
                        "0dB",
                        "auto.throw",
                        3.1
                        if name in ("wire", "lip", "tongue")
                        else -3
                        if name == "flame"
                        else -10.1
                        if name in ("teeth", "wheelroom")
                        else -15.8,
                    ),
                }
            )
    for b in range(90, 95):
        for s in (0, 2, 3, 5, 6, 7, 8, 9, 10, 11) if b != 92 else (9, 10):
            depth = 1.14 if s in (3, 9) else 1.02 if s in (5, 7, 8, 11) else 0.88
            peak = 1.82 if s in (3, 9) and not (b == 92 and s == 3) else 0
            for off, h in ((-11, 0), (-8.5, depth), (-0.63, depth), (0, 0)):
                drive.append([f"{b * 4 + (s * 16 + off + peak) / 48:.7f}b", h])
    for name, pan, seed, grip, mic, level in [
        ("tollL", -0.96, 1021, 0.086, 0.28, 9.5),
        ("tollR", 0.97, 1022, 0.174, 0.69, 9.1),
    ]:
        track(
            name,
            {
                "extends": f"m8-gojira layers.0.pick={grip} layers.0.pickup={grip + 0.018} layers.0.scrape=.14 layers.0.click=.37 fx.0.sag=.73 fx.0.gain=.69 fx.0.presence=.64 fx.1.blend={mic}",
                "synth": {"amp": "1ms 0 1 22ms", "pitch": mod(0, "expr.leanin", 1)},
            },
            level,
            pan,
            [
                "hp cutoff=75",
                "filter kind=peak cutoff=326 q=1.17 gain=-3.1dB",
                "lp cutoff=5020",
            ],
            seed=seed,
        )
    for name, pan, seed, gain, throat, mouth in [
        ("tenor", -0.12, 1023, 1.6, 418, 1080),
        ("choirL", -0.79, 1024, -1.6, 574, 1240),
        ("choirR", 0.82, 1025, -1.8, 675, 1370),
    ]:
        track(
            name,
            synth(
                "The third starts low and opens out to a pair of vowels.",
                [
                    "saw ratio=.993 level=-6dB",
                    "saw ratio=1.006 level=-6dB",
                    "pulse width=.32 ratio=1.003 level=-7dB",
                    "sine ratio=2.003 level=-4dB",
                    "saw ratio=.501 level=-8dB",
                ],
                "7ms 146ms .91 33ms",
                pitch=mod(0, "expr.leanin", 1),
                filters=[
                    {"kind": "lp", "cutoff": mod(throat, "expr.vowel", 3.02), "q": 1.08}
                ],
            ),
            gain,
            pan,
            [
                "hp cutoff=124",
                f"filter kind=peak cutoff={throat} q=3.4 gain=5dB",
                f"filter kind=peak cutoff={mouth} q=4.5 gain=4.2dB",
                "distbox kind=guvnor gain=.37 tone=.58 mid=.63 tight=.47 mix=.34",
                "lp cutoff=5050",
                "reverb kind=room decay=.58s mix=.25 predelay=14ms",
            ],
            seed=seed,
        )
    track(
        "column",
        synth(
            "A short low bell under the choir.",
            ["sine", "sine ratio=2.006 level=-4dB", "saw ratio=.996 level=-8dB"],
            "1ms 130ms .67 18ms",
        ),
        -2.1,
        0,
        ["hp cutoff=35", "lp cutoff=1030"],
        seed=1026,
    )
    track(
        "knock", "metal-kit-phys", 7.3, 0, ["hp cutoff=39", "lp cutoff=3890"], seed=1027
    )
    track(
        "impact",
        "metal-kit-phys",
        8.1,
        0.04,
        [
            "hp cutoff=97",
            "filter kind=peak cutoff=259 q=1.27 gain=2.3dB",
            "compressor threshold=-17dB ratio=4 attack=15ms release=93ms makeup=3dB",
            "reverb kind=room decay=.42s mix=.21 predelay=13ms",
        ],
        seed=1028,
    )
    for tr in tracks:
        name = tr["name"]
        if name in (
            "stack",
            "grit",
            "nave",
            "coke",
            "grindL",
            "grindR",
            "rattle",
            "teeth",
            "flame",
            "tong",
            "bronze",
            "tollL",
            "tollR",
            "choirL",
            "choirR",
            "tenor",
            "hall",
        ):
            cut = [["0b", 0], ["103.9b", 0], ["104b", 0.33]]
            for b in (27, 29, 31):
                cut.extend(
                    [
                        [f"{4 * b + 1.61}b", 0.37],
                        [f"{4 * b + 1.9}b", 1],
                        [f"{4 * b + 3.87}b", 1],
                        [f"{4 * b + 4}b", 0 if b == 31 else 0.37],
                    ]
                )
            amt = (
                4.7
                if name in ("tong", "bronze")
                else 3.4
                if name == "flame"
                else -25
                if name in ("stack", "grit", "nave", "coke", "rattle", "teeth")
                else -12.8
                if name not in ("tollL", "tollR", "choirL", "choirR", "tenor")
                else -3.5
            )
            tr.setdefault("auto", {})["peal"] = {"points": cut}
            tr.setdefault("fx", []).append(
                {"type": "gain", "gain": mod("0dB", "auto.peal", amt)}
            )
        if name in ("choirL", "choirR", "tollL", "tollR", "column"):
            tr.setdefault("auto", {})["widen"] = {
                "points": [
                    ["0b", 0],
                    ["111.91b", 0],
                    ["112b", 0.44],
                    ["119.87b", 0.44],
                    ["120b", 1],
                    ["125.69b", 1],
                    ["125.9b", 0],
                ]
            }
            tr.setdefault("fx", []).append(
                {
                    "type": "gain",
                    "gain": mod(
                        "0dB",
                        "auto.widen",
                        3.2
                        if name.startswith("choir")
                        else 2.3
                        if name == "column"
                        else 1.7,
                    ),
                }
            )
        if name in (
            "stack",
            "grit",
            "nave",
            "grindL",
            "grindR",
            "rattle",
            "flame",
            "tenor",
        ):
            tr.setdefault("auto", {})["restore"] = {
                "points": [
                    ["0b", 0],
                    ["119.91b", 0],
                    ["120b", 1],
                    ["123.65b", 1],
                    ["124b", 0.59],
                    ["125.63b", 0.59],
                    ["125.84b", 0],
                ]
            }
            tr.setdefault("fx", []).append(
                {
                    "type": "gain",
                    "gain": mod(
                        "0dB",
                        "auto.restore",
                        9.2
                        if name in ("stack", "grit", "nave", "rattle")
                        else -4.6
                        if name == "tenor"
                        else 4.6,
                    ),
                }
            )
    track(
        "vault",
        synth(
            "The octave above the last four struck vowels.",
            [
                "saw ratio=.994 level=-6dB",
                "saw ratio=1.007 level=-6dB",
                "sine level=-4dB",
                "pulse width=.23 ratio=1.002 level=-9dB",
            ],
            "8ms 86ms .86 26ms",
            pitch=mod(0, "expr.lifted", 1),
            filters=[
                {"kind": "lp", "cutoff": mod(1065, "expr.vowel", 2.12), "q": 1.14}
            ],
        ),
        1.2,
        0.21,
        [
            "hp cutoff=243",
            "filter kind=peak cutoff=1560 q=3.2 gain=2.7dB",
            "reverb kind=room decay=.49s mix=.21 predelay=14ms",
        ],
        seed=1029,
    )
    navebeats = [["0b", 0]]
    for b in range(26, 32):
        marks = {0, 48, 96, 144, 80}
        if b < 28:
            marks.update((32, 80) if b == 27 else (32, 80, 128, 176))
        if b >= 30:
            marks.add(24)
        marks.update(((0, 80, 144), (0, 112, 144), (0, 64, 96), (0, 112, 144))[b % 4])
        marks.update(
            ((0, 80, 144), (0, 48), (0, 96, 144), (0, 64), (0, 64, 96), (0, 48))[b - 26]
        )
        if b < 31:
            marks.add(160)
        for tick in sorted(marks):
            depth = (
                1.18
                if tick in (48, 144)
                else 0.94
                if tick == 0
                else 0.47
                if b >= 30
                else 0.63
                if b >= 28
                else 0.87
            )
            for off, h in [(-11, 0), (-8, depth), (-0.5, depth), (0, 0)]:
                navebeats.append([f"{4 * b + (tick + off) / 48:.7f}b", h])
    for name, pan, seed, pick, cab, gain in [
        ("quarryL", -0.97, 1031, 0.094, 0.23, 10.7),
        ("quarryR", 0.97, 1032, 0.19, 0.71, 10.4),
        ("sparkle", -0.34, 1033, 0.133, 0.51, 5.4),
    ]:
        upper = name == "sparkle"
        track(
            name,
            {
                "extends": f"m8-gojira layers.0.pick={pick} layers.0.pickup={pick + 0.014} layers.0.scrape=.16 layers.0.click=.34 fx.0.gain={0.48 if upper else 0.73} fx.0.presence=.68 fx.0.sag=.71 fx.1.blend={cab}",
                "synth": {
                    "pitch": mod(0, "expr.ringup" if upper else "expr.hotfoot", 1),
                    "amp": "1ms 0 1 21ms" if upper else "1ms 0 1 12ms",
                },
            },
            gain,
            pan,
            [
                "hp cutoff=207" if upper else "hp cutoff=68",
                "filter kind=peak cutoff=344 q=1.2 gain=-3dB",
                "lp cutoff=5210",
            ]
            + (["reverb kind=room decay=.48s mix=.19 predelay=17ms"] if upper else []),
            seed=seed,
        )
    track(
        "ember",
        synth(
            "Air under a low struck string.",
            [
                "sine",
                "sine ratio=2.003 level=-4dB",
                "pulse ratio=.995 width=.33 level=-9dB",
            ],
            "3ms 136ms .56 17ms",
            pitch=mod(0, "expr.hotfoot", 1),
        ),
        -1.9,
        0,
        ["hp cutoff=38", "lp cutoff=760"],
        seed=1034,
    )
    track(
        "gas",
        synth(
            "The rising buzz below the pulse.",
            [
                {"wave": "saw", "name": "heatup", "level": "-4dB"},
                {
                    "wave": "saw",
                    "sync": "heatup",
                    "semi": mod(3, "expr.breathin", 26),
                    "level": "-6dB",
                },
                "pulse ratio=.997 width=.32 level=-7dB",
                "sine ratio=2.003 level=-6dB",
            ],
            "2ms 97ms .73 15ms",
            pitch=mod(0, "expr.hotfoot", 1),
            filters=[
                {"kind": "lp", "cutoff": mod(362, "expr.breathin", 3.26), "q": 1.27}
            ],
        ),
        -1.1,
        0.11,
        [
            "hp cutoff=72",
            "distbox kind=shredmaster gain=.52 tone=.52 mid=.68 tight=.74 mix=.61",
            "lp cutoff=4650",
        ],
        seed=1035,
    )
    track(
        "kindle",
        synth(
            "Glassy octave hanging from the top string.",
            [
                "sine",
                "sine ratio=2.001 level=-4dB",
                "tri ratio=.995 level=-6dB",
                {
                    "wave": "sine",
                    "ratio": 3.18,
                    "level": mod("-18dB", "expr.blooming", 15),
                },
                "sine ratio=5.13 level=-11dB",
            ],
            "2ms 156ms .54 33ms",
            pitch=mod(0, "expr.ringup", 1),
        ),
        -2.1,
        0.45,
        ["hp cutoff=164", "reverb kind=room decay=.63s mix=.25 predelay=12ms"],
        seed=1036,
    )
    track(
        "thump", "metal-kit-phys", 6.3, 0, ["hp cutoff=37", "lp cutoff=2550"], seed=1037
    )
    track(
        "trip",
        "metal-kit-phys",
        8.7,
        -0.18,
        [
            "hp cutoff=77",
            "filter kind=peak cutoff=222 q=1.1 gain=2.5dB",
            "compressor threshold=-18dB ratio=4 attack=12ms release=96ms makeup=3dB",
        ],
        seed=1038,
    )
    for tr in tracks:
        name = tr["name"]
        if name in (
            "ember",
            "gas",
            "sparkle",
            "kindle",
            "trip",
            "thump",
            "quarryL",
            "quarryR",
        ):
            # The horn opens the valve in stages. Shut all the new
            # returns off together before the last bell rings.
            low = name in ("ember", "gas", "thump")
            tr.setdefault("auto", {})["valveopen"] = {
                "points": [
                    ["0b", 0],
                    ["167b", 0],
                    ["167.98b", -0.96 if low else -0.72],
                    ["171.74b", -0.87 if low else -0.64],
                    ["172b", -0.63 if low else -0.47],
                    ["175.72b", -0.58 if low else -0.39],
                    ["175.96b", -0.23],
                    ["179.72b", -0.23],
                    ["179.96b", -0.10],
                    ["183.85b", -0.04],
                    ["184b", 0.12],
                    ["187.71b", 0.12],
                    ["187.83b", -0.17],
                    ["187.97b", -5],
                    ["190.6b", -5],
                    ["191.96b", 0],
                ]
            }
            tr.setdefault("fx", []).append(
                {"type": "gain", "gain": mod("0dB", "auto.valveopen", 9.5)}
            )
        if name in ("teeth", "wash", "bellplate", "quench", "mould", "wire", "rim"):
            light = name in ("mould", "rim", "quench")
            tr.setdefault("auto", {})["oxygen"] = {
                "points": [
                    ["0b", 0],
                    ["168b", 0],
                    ["168.08b", 0.37 if light else 0.15],
                    ["175.8b", 0.37 if light else 0.15],
                    ["176b", 0.71],
                    ["177.66b", 0.71],
                    ["177.95b", 1],
                    ["179.88b", 1],
                    ["180b", 0.49],
                    ["186.91b", 0.49],
                    ["187.77b", 1],
                    ["187.98b", 0],
                ]
            }
            tr.setdefault("fx", []).append(
                {
                    "type": "gain",
                    "gain": mod("0dB", "auto.oxygen", -7.4 if light else -16),
                }
            )
    blowholes = [["0b", 0]]
    for bar in range(42, 48):
        slots = (
            (0, 32, 48, 80, 96, 128, 144)
            if bar < 44
            else (0, 48, 96, 160)
            if bar == 44
            else (0, 48, 80, 96, 112, 128, 144, 160, 176 if bar == 45 else 180)
            if bar < 47
            else (0,)
        )
        for tick in slots:
            if bar == 42 and tick == 0:
                continue
            depth = 0.81 if bar < 44 else 1.26 if tick in (0, 48, 80, 128, 160) else 1.1
            for off, h in ((-11, 0), (-8, depth), (-0.55, depth), (0, 0)):
                blowholes.append([f"{4 * bar + (tick + off) / 48:.8f}b", h])
    for name, seed, pan, pickup, blend, gain in [
        ("castoffL", 431, -0.94, 0.097, 0.18, 12.2),
        ("castoffR", 432, 0.94, 0.131, 0.74, 12.9),
        ("filing", 433, 0.34, 0.185, 0.33, 14.8),
    ]:
        track(
            name,
            {
                "extends": f"m8-gojira layers.0.pick=.153 layers.0.pickup={pickup} layers.0.scrape=.19 layers.0.click=.32 fx.0.gain=.64 fx.0.sag=.38 fx.0.presence=.67 fx.1.blend={blend}",
                "synth": {"amp": "1ms 0 1 12ms", "pitch": mod(0, "expr.rakeoff", 1)},
            },
            gain,
            pan,
            [
                "hp cutoff=135" if name == "filing" else "hp cutoff=75",
                "filter kind=peak cutoff=1830 q=1.2 gain=2dB",
                "lp cutoff=6530",
            ],
            seed=seed,
        )
    track(
        "core",
        synth(
            "Bottom of the low double",
            ["sine", "sine ratio=2.001 level=-3dB", "tri ratio=3.001 level=-9dB"],
            "2ms 56ms .68 13ms",
            pitch=mod(0, "expr.rakeoff", 1),
        ),
        -2.6,
        0,
        ["hp cutoff=38", "lp cutoff=546"],
        seed=434,
    )
    track(
        "shoehorn",
        synth(
            "Clipped low brass, synced to the string",
            [
                {"wave": "saw", "name": "lowgear", "level": "-4dB"},
                {
                    "wave": "pulse",
                    "width": 0.28,
                    "sync": "lowgear",
                    "semi": mod(7, "expr.roughen", 19),
                },
                "saw ratio=2.007 level=-6dB",
            ],
            "2ms 58ms .69 12ms",
            pitch=mod(0, "expr.rakeoff", 1),
            filters=[
                {"kind": "lp", "cutoff": mod(892, "expr.roughen", 2.21), "q": 1.38}
            ],
        ),
        1.1,
        -0.12,
        [
            "hp cutoff=117",
            "distbox kind=shredmaster gain=.59 tight=.65 tone=.71 mid=.56 mix=.49",
            "lp cutoff=5400",
        ],
        seed=435,
    )
    track(
        "quill",
        synth(
            "Hammered high answer left of the string",
            [
                "sine",
                "tri ratio=2.001 level=-5dB",
                "sine ratio=2.91 level=-9dB",
                {
                    "wave": "pulse",
                    "width": 0.21,
                    "level": mod("-19dB", "expr.roughen", 14),
                },
            ],
            "1ms 40ms .71 19ms",
            pitch=mod(0, "expr.rakeoff", 1),
        ),
        3.2,
        -0.45,
        [
            "hp cutoff=208",
            "lp cutoff=6150",
            "reverb kind=room decay=.21s mix=.1 predelay=11ms",
        ],
        seed=436,
    )
    track(
        "block",
        "metal-kit-phys",
        6.7,
        0.14,
        ["hp cutoff=123", "lp cutoff=4200"],
        seed=437,
    )
    track(
        "heel", "metal-kit-phys", 7.3, 0, ["hp cutoff=37", "lp cutoff=3850"], seed=438
    )
    for tr in tracks:
        name = tr["name"]
        if name in (
            "wheelroom",
            "teeth",
            "valve",
            "press",
            "pitL",
            "pitR",
            "claw",
            "slag",
            "anvil",
            "stack",
            "grit",
            "wire",
            "flame",
        ):
            tr.setdefault("auto", {})["nosplash"] = {
                "points": [
                    ["0b", 0],
                    ["215.97b", 0],
                    ["216b", 1],
                    ["217.91b", 1],
                    ["218b", 0.82],
                    ["219.96b", 0.82],
                    ["220b", 1],
                    ["221.93b", 1],
                    ["222b", 0.7],
                    ["223.85b", 0.7],
                    ["223.98b", 0],
                    ["232.38b", 0],
                    ["232.66b", 0.82],
                    ["233.12b", 0.82],
                    ["233.21b", 0],
                    ["234.29b", 0],
                    ["234.46b", 0.82],
                    ["234.85b", 0.82],
                    ["234.99b", 0],
                ]
            }
            tr.setdefault("fx", []).append(
                {
                    "type": "gain",
                    "gain": mod(
                        "0dB",
                        "auto.nosplash",
                        -23
                        if name in ("wheelroom", "teeth", "press")
                        else -12
                        if name in ("valve", "flame", "wire")
                        else -6.8,
                    ),
                }
            )
    notchpair = [["0b", 0]]
    for bar in (54, 55, 56, 58, 59):
        for s in (
            (0,)
            if bar in (56, 59)
            else (0, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 13, 14)
            if bar == 58
            else (0, 2, 3, 4, 6, 7, 8, 9, 11, 12, 13, 15)
        ):
            depth = 1.27 if s in (2, 3, 4, 6, 7, 10, 11, 12) else 1.07
            for off, h in ((-9.9, 0), (-7.6, depth), (-0.53, depth), (0, 0)):
                lag = 1.88 if s in (4, 12) and bar == 58 else 1.62 if s == 12 else 0
                notchpair.append([f"{bar * 4 + (s * 12 + off + lag) / 48:.8f}b", h])
    track(
        "taper",
        swarf,
        -1.7,
        -0.17,
        [
            "hp cutoff=42",
            "distbox kind=guvnor gain=.56 tight=.42 mid=.45 tone=.72 mix=.59",
            "filter kind=peak cutoff=1230 q=1 gain=2.2dB",
            "lp cutoff=4610",
        ],
        seed=1241,
    )
    track(
        "oak",
        synth(
            "Rubber under the turned bell",
            ["sine", "tri ratio=2 level=-7dB", "saw ratio=1.006 level=-10dB"],
            "2ms 118ms .75 16ms",
            pitch=mod(0, "expr.curl", 1),
        ),
        2.1,
        0.04,
        ["hp cutoff=37", "lp cutoff=970"],
        seed=1242,
    )
    track(
        "fret",
        {
            "extends": "m8-gojira layers.0.pick=.181 layers.0.pickup=.12 layers.0.scrape=.09 fx.0.gain=.55 fx.1.blend=.66",
            "synth": {"pitch": mod(0, "expr.curl", 1), "amp": "1ms 0 1 11ms"},
        },
        8.4,
        0.64,
        ["hp cutoff=169", "lp cutoff=4300"],
        seed=1243,
    )
    track(
        "burnish",
        {"extends": "m8-clean-2 fx.0.mix=.05 fx.1.mix=0 fx.2.mix=.08"},
        9.3,
        -0.64,
        ["hp cutoff=133", "lp cutoff=5780"],
        seed=1244,
    )
    track(
        "bowedrim",
        synth(
            "A rough edge over the hanging B",
            [
                rim("nailviolin", 0.73, "-5dB"),
                rim("bowcymbal", 0.67, "-1dB"),
                {"wave": "sine", "ratio": 1.51, "level": mod("-22dB", "expr.push", 12)},
                "sine level=-13dB",
            ],
            "6ms 144ms .83 24ms",
            pitch=mod(0, "expr.lift", 1),
        ),
        -3.3,
        0.37,
        [
            "hp cutoff=243",
            "filter kind=peak cutoff=2720 q=1 gain=-2.6dB",
            "plate kind=lex224 decay=.49 damp=.53 mix=.18",
            "lp cutoff=5730",
        ],
        seed=1245,
    )
    track(
        "chalice",
        synth(
            "The pitch inside the bow",
            [
                "sine",
                "tri ratio=1.005 level=-7dB",
                {"wave": "sine", "ratio": 2.73, "level": mod("-22dB", "expr.push", 14)},
                "sine ratio=4.19 level=-17dB",
            ],
            "35ms 330ms .61 95ms",
            pitch=mod(0, "expr.lift", 1),
        ),
        -4.9,
        -0.39,
        [
            "hp cutoff=157",
            "plate kind=lex224 decay=.39 damp=.63 mix=.15",
            "lp cutoff=4700",
        ],
        seed=1246,
    )
    track(
        "stepper",
        "metal-kit-phys",
        5.6,
        0,
        ["hp cutoff=38", "lp cutoff=4410"],
        seed=1247,
    )
    track(
        "hingebolt",
        "metal-kit-phys",
        6.5,
        -0.06,
        ["hp cutoff=141", "lp cutoff=7190"],
        seed=1248,
    )
    for tr in tracks:
        name = tr["name"]
        if name not in (
            "left",
            "right",
            "bass",
            "weight",
            "bronze",
            "teeth",
            "flame",
            "wire",
            "wash",
        ):
            continue
        cabs = name in ("left", "right")
        low = name in ("bass", "weight")
        a = 1 if cabs or low else 0.49 if name in ("bronze", "teeth") else 0
        z = 0.61 if cabs else 0 if low else 0.77 if name == "bronze" else 0.31
        tr.setdefault("auto", {})["hinged"] = {
            "points": [
                ["0b", 0],
                ["247.87b", 0],
                ["248b", a],
                ["251.9b", a],
                ["252b", z],
                ["255.7b", z],
                ["255.99b", 0],
                ["260b", 0],
                ["260.32b", 0.27 if name == "flame" else 0],
                ["263.72b", 0.27 if name == "flame" else 0],
                [
                    "264b",
                    0.67
                    if name == "flame"
                    else 0.44
                    if cabs
                    else 0.23
                    if name == "bronze"
                    else 0,
                ],
                [
                    "265.63b",
                    0.67
                    if name == "flame"
                    else 0.44
                    if cabs
                    else 0.23
                    if name == "bronze"
                    else 0,
                ],
                ["265.97b", 0],
            ]
        }
        tr.setdefault("fx", []).append(
            {
                "type": "gain",
                "gain": mod("0dB", "auto.hinged", -28 if cabs or low else -14),
            }
        )
        # Close the first bow a third of a beat after the final
        # stroke. Let the old wash run through the gap.
    for tr in tracks:
        if tr["name"] in ("bowedrim", "chalice", "stepper", "burnish"):
            tr.setdefault("auto", {})["breathing"] = {
                "points": [
                    ["0b", 0],
                    ["255.07b", 0],
                    ["255.32b", 1],
                    ["256.19b", 1],
                    ["256.7b", 0],
                ]
            }
            tr.setdefault("fx", []).append(
                {"type": "gain", "gain": mod("0dB", "auto.breathing", -35)}
            )
    # Keep the low hinges below the scrape. Bring up the kick
    # and shell on the second tick rather than flamming.
    balance = [
        ["0b", 0],
        ["247.93b", 0],
        ["248b", 0.71],
        ["251.88b", 0.71],
        ["252b", 1],
        ["255.71b", 1],
        ["255.99b", 0],
    ]
    catches = [["0b", 0]]
    for bar in (62, 63, 64, 65, 66):
        offsets = (
            (0, 32, 48, 80, 96, 128, 144, 176)
            if bar == 62
            else (0, 48, 96, 144)
            if bar == 63
            else (0,)
            if bar == 64
            else (0, 32, 48, 64, 96, 128, 144, 160)
        )
        for tick in offsets:
            amount = 1.12 if tick % 48 == 0 else 0.88
            for off, h in ((-13, 0), (-8, amount), (-0.84, amount), (0, 0)):
                lag = 2 if tick == 96 else 0
                catches.append([f"{4 * bar + (tick + off + lag) / 48:.8f}b", h])
    for name, seed, pan, blend, gain in [
        ("hiltL", 831, -0.95, 0.18, 12.3),
        ("hiltR", 832, 0.94, 0.83, 12.8),
        ("torch", 833, 0.36, 0.55, 10.4),
    ]:
        track(
            name,
            {
                "extends": "m8-gojira layers.0.pick=.16 layers.0.pickup=.165 layers.0.scrape=.11 layers.0.click=.32 fx.0.gain=.7 fx.0.sag=.3 fx.0.presence=.66 fx.1.blend="
                + str(blend),
                "synth": {"amp": "1ms 0 1 10ms", "pitch": mod(0, "expr.ladder", 1)},
            },
            gain,
            pan,
            [
                "hp cutoff=198" if name == "torch" else "hp cutoff=69",
                "filter kind=peak cutoff=2520 q=.94 gain=2.6dB",
                "lp cutoff=7140",
            ],
            seed=seed,
        )
    track(
        "spine",
        synth(
            "Double the bottom of the climb",
            ["sine", "tri ratio=2.001 level=-3dB", "pulse width=.15 level=-11dB"],
            "2ms 121ms .73 16ms",
            pitch=mod(0, "expr.ladder", 1),
        ),
        2.3,
        0,
        ["hp cutoff=35", "lp cutoff=826"],
        seed=834,
    )
    track(
        "chute",
        synth(
            "Sync tooth up the rail",
            [
                {"wave": "saw", "name": "stem", "level": "-5dB"},
                {
                    "wave": "pulse",
                    "width": 0.17,
                    "sync": "stem",
                    "ratio": 1.5,
                    "semi": mod(0, "expr.lipcurl", 21),
                },
                "tri ratio=.997 level=-4dB",
            ],
            "1ms 133ms .77 14ms",
            pitch=mod(0, "expr.ladder", 1),
            filters=[{"kind": "lp", "cutoff": mod(635, "expr.lipcurl", 3), "q": 1.27}],
        ),
        1.2,
        -0.2,
        [
            "hp cutoff=123",
            "distbox kind=guvnor gain=.47 tight=.65 tone=.42 mix=.41",
            "lp cutoff=6270",
        ],
        seed=835,
    )
    track(
        "drawbar",
        synth(
            "Rising horn. The reed shuts before the drum takes over.",
            [
                "tri",
                "saw ratio=.994 level=-4dB",
                "saw ratio=1.006 level=-5dB",
                {
                    "wave": "pulse",
                    "ratio": 2.004,
                    "width": 0.33,
                    "level": mod("-18dB", "expr.lipcurl", 13),
                },
                "noise level=-29dB",
            ],
            "7ms 210ms .9 46ms",
            pitch=mod(0, "expr.ladder", 1),
            filters=[
                {"kind": "lp", "cutoff": mod(825, "expr.lipcurl", 2.18), "q": 1.02}
            ],
        ),
        2.6,
        -0.31,
        [
            "hp cutoff=167",
            "filter kind=peak cutoff=1140 q=1.3 gain=3dB",
            "lp cutoff=6140",
        ],
        seed=836,
    )
    track(
        "crusher",
        "metal-kit-phys",
        7.2,
        0,
        ["hp cutoff=33", "lp cutoff=4870"],
        seed=837,
    )
    track(
        "anvilback",
        "metal-kit-phys",
        8.8,
        0.09,
        ["hp cutoff=164", "lp cutoff=7900"],
        seed=838,
    )
    for tr in tracks:
        name = tr["name"]
        if name not in (
            "left",
            "right",
            "bass",
            "ember",
            "gas",
            "quarryL",
            "quarryR",
            "wash",
            "wire",
            "sparkle",
            "kindle",
            "mould",
            "rim",
            "bellows",
            "bronze",
            "quench",
        ):
            continue
        gentle = name in (
            "sparkle",
            "kindle",
            "mould",
            "rim",
            "bellows",
            "bronze",
            "quench",
        )
        a = 0.28 if gentle else 1

        points = [
            ["0b", 0],
            ["171.84b", 0],
            ["172b", a],
            ["177.46b", a],
            ["177.67b", 0.54 if gentle else 1],
            ["179.08b", 0.54 if gentle else 1],
            ["179.29b", 0 if gentle else 1],
            ["179.73b", 0 if gentle else 1],
            ["179.91b", 0],
        ]
        tr.setdefault("auto", {})["newpour"] = {"points": points}
        tr.setdefault("fx", []).append(
            {"type": "gain", "gain": mod("0dB", "auto.newpour", -19)}
        )
    ladder = [["0b", 0]]
    for bar, slots in (
        (43, (0, 32, 48, 80, 96, 128, 144)),
        (44, (0, 32, 48, 80, 96, 144, 160)),
    ):
        for tick in slots:
            amount = (
                0.39
                if bar == 44 and tick == 144
                else 1.22
                if tick % 48 == 0
                else 0.52
                if bar == 44
                else 0.84
            )
            for off, h in ((-11, 0), (-6, amount), (-0.67, amount), (0, 0)):
                lag = 2 if bar >= 44 and tick == 96 else 0
                ladder.append([f"{4 * bar + (tick + lag + off) / 48:.8f}b", h])
    # Brake the brass between plucks rather than letting the room
    # and low organ fill the holes in the triplet.
    for tr in tracks:
        name = tr["name"]
        if name not in (
            "anvil",
            "slag",
            "flame",
            "lip",
            "tongue",
            "hall",
            "wheelroom",
            "bellows",
            "bellplate",
            "press",
            "boot",
            "teeth",
            "weight",
            "bass",
            "left",
            "right",
        ):
            continue
        low = name in ("anvil", "slag", "bellows", "press")
        room = name in ("wheelroom", "hall", "bellplate")
        picks = name in ("lip", "tongue")
        amt = -29 if low or room else -8 if picks else -15 if name == "flame" else -6
        points = [
            ["0b", 0],
            ["356.25b", 0],
            ["356.45b", 0.67 if low else 0.21],
            ["356.61b", 0.67 if low else 0.21],
            ["356.67b", 0],
            ["357.39b", 0],
            ["357.57b", 0.76 if low else 0.24],
            ["357.86b", 1],
            ["359.84b", 1],
            ["360b", 0.78 if room else 0.16 if picks or name == "flame" else 0],
            ["361.41b", 0.78 if room else 0.16 if picks or name == "flame" else 0],
            ["361.58b", 0.78 if room else 0.67 if picks or name == "flame" else 0],
            ["362.12b", 0.56 if room else 0.48 if picks else 0],
            ["362.55b", 0.56 if room else 0.48 if picks else 0],
            ["362.64b", 0],
        ]
        tr.setdefault("auto", {})["damper"] = {"points": points}
        tr.setdefault("fx", []).append(
            {"type": "gain", "gain": mod("0dB", "auto.damper", amt)}
        )
    for name, side, pan, gain in (
        ("latchL", 0, -0.94, 13.4),
        ("latchR", 1, 0.94, 13.6),
        ("rasp", 2, -0.18, 10.6),
    ):
        track(
            name,
            {
                "extends": "m8-gojira layers.0.pick=.125 layers.0.pickup=.143 layers.0.scrape=.128 layers.0.click=.331 fx.0.gain=.73 fx.0.sag=.23 fx.0.presence=.71 fx.1.blend="
                + str((0.187, 0.78, 0.44)[side]),
                "synth": {"amp": "1ms 0 1 6ms", "pitch": mod(0, "expr.tugging", 1)},
            },
            gain,
            pan,
            [
                "hp cutoff=148" if side == 2 else "hp cutoff=67",
                "filter kind=peak cutoff=325 q=.87 gain=-3.8dB",
                "lp cutoff=6720",
            ],
            seed=865 + side,
        )
    track(
        "treadle",
        synth(
            "Short thump below the plucks",
            ["sine", "saw ratio=1.003 level=-5dB", "tri ratio=2.003 level=-2dB"],
            "1ms 91ms .85 14ms",
            pitch=mod(0, "expr.tugging", 1),
        ),
        6.9,
        0,
        [
            "hp cutoff=34",
            "distbox kind=guvnor gain=.47 tone=.39 tight=.71 mix=.39",
            "lp cutoff=910",
        ],
        seed=868,
    )
    track(
        "bolt",
        synth(
            "Two-stroke sync blade in the grate",
            [
                {"name": "axle", "wave": "saw", "level": "-4dB"},
                {
                    "wave": "pulse",
                    "width": 0.31,
                    "sync": "axle",
                    "semi": mod(7, "expr.tension", 25),
                },
                "saw ratio=1.994 level=-3dB",
            ],
            "1ms 88ms .76 11ms",
            pitch=mod(0, "expr.tugging", 1),
            filters=[
                {"kind": "lp", "cutoff": mod(499, "expr.tension", 3.23), "q": 1.02}
            ],
        ),
        0.41,
        0.11,
        [
            "hp cutoff=62",
            "distbox kind=shredmaster gain=.57 tone=.53 tight=.51 mid=.66 mix=.61",
            "lp cutoff=6390",
        ],
        seed=869,
    )
    track(
        "filament",
        synth(
            "Thin wire at the centre of the toll",
            [
                "tri",
                "sine ratio=2.007 level=-5dB",
                "sine ratio=3.91 level=-7dB",
                "sine ratio=6.01 level=-16dB",
            ],
            "1ms 89ms .22 28ms",
            pitch=mod(0, "expr.tugging", 1),
        ),
        1.1,
        0.32,
        ["hp cutoff=173", "lp cutoff=7220"],
        seed=870,
    )
    track(
        "bellfoot",
        "metal-kit-phys",
        7.2,
        0,
        ["hp cutoff=38", "lp cutoff=6250"],
        seed=871,
    )
    # Carve just the beginning of the even landings. The existing
    # quarter-note players return for the pickup into beat three.
    diecut = [["0b", 0]]
    for beat in (104, 112, 120):
        for when, value in ((-0.033, 0), (0, 1), (1.5, 1), (1.657, 0)):
            diecut.append([f"{beat + when:.6f}b", value])
    for tr in tracks:
        tag = tr["name"]
        if tag in (
            "left",
            "right",
            "grit",
            "stack",
            "grindL",
            "grindR",
            "tollL",
            "tollR",
            "coke",
            "anvil",
            "slag",
        ):
            amount = -25
        elif tag in (
            "bass",
            "weight",
            "column",
            "pump",
            "rattle",
            "tenor",
            "choirL",
            "choirR",
            "nave",
            "bronze",
        ):
            amount = {
                "weight": -2.8,
                "nave": -1.1,
                "bronze": -2.1,
                "choirL": -6.3,
                "choirR": -6.3,
                "tenor": -11,
            }.get(tag, -16)
        else:
            continue
        # Close the broad chord without moving the returning pick or the kick.
        die_points = diecut
        if tag in ("left", "right", "bass", "stack", "grit", "slag", "anvil"):
            pinch = 0.25 if tag == "bass" else 1
            die_points = [
                diecut[0],
                ["96.39b", 0],
                ["96.53b", pinch],
                ["99.89b", pinch],
                ["99.99b", 0],
                ["100.39b", 0],
                ["100.53b", pinch],
                ["103.83b", pinch],
                ["103.95b", 0],
                *diecut[1:],
            ]
        tr.setdefault("auto", {})["stampout"] = {"points": die_points}
        tr.setdefault("fx", []).append(
            {"type": "gain", "gain": mod("0dB", "auto.stampout", amount)}
        )
    for side, pan in enumerate((-0.94, 0.93)):
        track(
            ("dieL", "dieR")[side],
            {
                "extends": "m8-gojira layers.0.pick=.133 layers.0.pickup=.145 layers.0.scrape=.154 layers.0.click=.28 fx.0.gain=.76 fx.0.sag=.32 fx.0.presence=.69 fx.1.blend="
                + str((0.19, 0.78)[side]),
                "synth": {"amp": "1ms 0 1 7ms", "pitch": mod(0, "expr.downpull", 1)},
            },
            15.7 + 0.44 * side,
            pan,
            [
                "hp cutoff=66",
                "filter kind=peak cutoff=356 q=.78 gain=-4.4dB",
                "lp cutoff=6400",
            ],
            seed=881 + side,
        )
    track(
        "slug",
        synth(
            "Weight below the three stamps",
            ["sine", "tri ratio=2.002 level=-3dB", "saw ratio=.998 level=-7dB"],
            "1ms 146ms .73 11ms",
            pitch=mod(0, "expr.downpull", 1),
        ),
        5.6,
        0,
        [
            "hp cutoff=32",
            "distbox kind=guvnor gain=.37 tone=.53 tight=.67 mix=.41",
            "lp cutoff=1050",
        ],
        seed=883,
    )
    track(
        "clink",
        "metal-kit-phys",
        9.35,
        0,
        [
            "hp cutoff=31",
            "filter kind=peak cutoff=68 q=.92 gain=3.1dB",
            "lp cutoff=4300",
        ],
        seed=884,
    )
    track(
        "grater",
        synth(
            "Rasp off the first stroke",
            [
                {"wave": "pulse", "name": "lip", "width": 0.41, "level": "-2dB"},
                {"wave": "saw", "sync": "lip", "semi": mod(4, "expr.tearing", 33)},
                "saw ratio=2.004 level=-4dB",
            ],
            "1ms 97ms .51 8ms",
            pitch=mod(0, "expr.downpull", 1),
            filters=[
                {"kind": "lp", "cutoff": mod(940, "expr.tearing", 2.1), "q": 1.15}
            ],
        ),
        1.76,
        -0.16,
        [
            "hp cutoff=151",
            "distbox kind=shredmaster gain=.51 tone=.61 mid=.48 tight=.63 mix=.52",
            "lp cutoff=6650",
        ],
        seed=885,
    )
    track(
        "rammer",
        synth(
            "Rounded answer after the crack",
            [
                {"wave": "saw", "name": "stem", "level": "-1dB"},
                {"wave": "tri", "sync": "stem", "semi": mod(9, "expr.shaft", 21)},
                "tri ratio=2.002 level=-2dB",
                "pulse width=.39 ratio=1.006 level=-6dB",
            ],
            "2ms 182ms .78 10ms",
            pitch=mod(0, "expr.downpull", 1),
            filters=[{"kind": "lp", "cutoff": mod(360, "expr.shaft", 2.96), "q": 1.36}],
        ),
        5.12,
        0.14,
        [
            "hp cutoff=74",
            "filter kind=peak cutoff=819 q=.93 gain=2.4dB",
            "lp cutoff=4340",
        ],
        seed=886,
    )
    pawl = [["0b", 0]]
    for bar, slots in (
        (89, (32, 48, 80, 96, 112, 128, 144, 160, 176)),
        (90, (32, 48, 80, 96, 112, 128)),
    ):
        for tick in slots:
            depth = (
                1.18
                if tick in (96, 128, 160) and bar == 89
                else 1.29
                if tick == 176
                else 0.54
                if tick in (80, 112)
                else 0.62
            )
            for off, h in ((-11, 0), (-6, depth), (-0.8, depth), (0, 0)):
                pawl.append([f"{4 * bar + (tick + off) / 48:.8f}b", h])
    for pour_track in tracks:
        pour_name = pour_track["name"]
        if pour_name not in (
            "left",
            "right",
            "stack",
            "grit",
            "anvil",
            "bass",
            "weight",
            "press",
            "wheelroom",
            "hall",
            "teeth",
            "boot",
            "kick",
            "flame",
            "nave",
            "snare",
        ):
            continue
        scoop_amount = {
            "flame": 2.2,
            "nave": 2.75,
            "snare": 5.6,
            "wheelroom": -12,
            "hall": -5,
            "teeth": -6,
            "kick": -5,
            "boot": -7,
            "weight": -18,
        }.get(pour_name, -28)
        pour_track.setdefault("auto", {})["cupola"] = {
            "points": [
                ["0b", 0],
                ["275.948b", 0],
                ["276b", 1],
                ["279.94b", 1],
                ["280b", 0],
                ["283.95b", 0],
                ["284b", 1],
                ["287.94b", 1],
                ["288b", 0],
            ]
        }
        pour_track.setdefault("fx", []).append(
            {"type": "gain", "gain": mod("0dB", "auto.cupola", scoop_amount)}
        )
    for pour_side, pour_pan in enumerate((-0.93, 0.95)):
        track(
            ("seamL", "seamR")[pour_side],
            {
                "extends": "m8-gojira layers.0.pick=.142 layers.0.pickup=.124 layers.0.scrape=.104 layers.0.click=.29 fx.0.gain=.72 fx.0.sag=.21 fx.0.presence=.75 fx.1.blend="
                + str((0.19, 0.82)[pour_side]),
                "synth": {"amp": "1ms 0 1 6ms", "pitch": mod(0, "expr.forgearc", 1)},
            },
            16.5 + 0.44 * pour_side,
            pour_pan,
            [
                "hp cutoff=71",
                "filter kind=peak cutoff=367 q=.91 gain=-4.7dB",
                "lp cutoff=6890",
            ],
            seed=891 + pour_side,
        )
    track(
        "ladle",
        synth(
            "Low swing under the bell",
            ["sine", "tri ratio=2.001 level=-1dB", "saw ratio=.998 level=-8dB"],
            "1ms 110ms .76 8ms",
            pitch=mod(0, "expr.forgearc", 1),
        ),
        7.4,
        0,
        [
            "hp cutoff=34",
            "distbox kind=guvnor gain=.42 tone=.57 tight=.72 mix=.41",
            "lp cutoff=1180",
        ],
        seed=893,
    )
    track(
        "crater",
        "metal-kit-phys",
        10.8,
        0,
        [
            "hp cutoff=35",
            "filter kind=peak cutoff=105 q=1.01 gain=2.2dB",
            "lp cutoff=7190",
        ],
        seed=894,
    )
    track(
        "winch",
        synth(
            "A throat opens in the long guitar strikes",
            [
                {"wave": "saw", "name": "barrow", "level": "-3dB"},
                {
                    "wave": "pulse",
                    "width": 0.32,
                    "semi": mod(2, "expr.gullet", 17),
                    "sync": "barrow",
                },
                "tri ratio=.501 level=-3dB",
            ],
            "2ms 138ms .69 9ms",
            pitch=mod(0, "expr.forgearc", 1),
            filters=[
                {"kind": "lp", "cutoff": mod(460, "expr.gullet", 2.67), "q": 1.48}
            ],
        ),
        2.7,
        0.12,
        [
            "hp cutoff=109",
            "filter kind=peak cutoff=895 q=1.28 gain=3.3dB",
            "lp cutoff=4930",
        ],
        seed=895,
    )
    track(
        "ore",
        {
            "extends": "m8-clean-2 fx.0.mix=.04 fx.1.mix=0 fx.2.mix=.02 layers.0.pick=.15 layers.0.pickup=.17",
            "synth": {"amp": "1ms 0 1 7ms", "pitch": mod(0, "expr.forgearc", 1)},
        },
        14.5,
        -0.19,
        [
            "hp cutoff=155",
            "distbox kind=guvnor gain=.51 tone=.65 tight=.67 mix=.69",
            "lp cutoff=6580",
        ],
        seed=896,
    )
    track(
        "peen",
        "metal-kit-phys",
        10.8,
        0.04,
        [
            "hp cutoff=385",
            "filter kind=peak cutoff=3350 q=.91 gain=6.2dB",
            "lp cutoff=10400",
        ],
        seed=897,
    )
    for ram_track in tracks:
        ram_name = ram_track["name"]
        if ram_name not in (
            "taper",
            "oak",
            "fret",
            "left",
            "right",
            "bass",
            "weight",
            "stepper",
            "kick",
            "bronze",
            "snare",
            "teeth",
            "hingebolt",
        ):
            continue
        ram_gain = {
            "taper": 1.8,
            "oak": 1.1,
            "fret": -2,
            "stepper": -2,
            "kick": -3,
            "bronze": -2,
            "snare": 8.9,
            "hingebolt": 4.8,
            "teeth": 4.6,
        }.get(ram_name, -19)
        ram_track.setdefault("auto", {})["counterweight"] = {
            "points": [
                ["0b", 0],
                ["243.91b", 0],
                ["244b", 0.68],
                ["247.84b", 0.68],
                ["248b", 1],
                ["251.83b", 1],
                ["251.99b", 0],
                ["259.84b", 0],
                ["260b", 1],
                ["267.87b", 1],
                ["267.99b", 0],
            ]
        }
        ram_track.setdefault("fx", []).append(
            {"type": "gain", "gain": mod("0dB", "auto.counterweight", ram_gain)}
        )
    for ram_side, ram_pan in enumerate((-0.93, 0.94)):
        track(
            ("ramL", "ramR")[ram_side],
            {
                "extends": "m8-gojira layers.0.pick=.124 layers.0.pickup=.18 layers.0.scrape=.105 layers.0.click=.27 fx.0.gain=.72 fx.0.sag=.23 fx.0.presence=.64 fx.1.blend="
                + str((0.23, 0.81)[ram_side]),
                "synth": {"amp": "1ms 0 1 13ms", "pitch": mod(0, "expr.keelhaul", 1)},
            },
            13.7 + 0.37 * ram_side,
            ram_pan,
            [
                "hp cutoff=68",
                "filter kind=peak cutoff=355 q=.75 gain=-4dB",
                "lp cutoff=6660",
            ],
            seed=977 + ram_side,
        )
    track(
        "keel",
        synth(
            "The low note falls away from the bell",
            ["sine", "tri ratio=2.003 level=-1dB", "saw ratio=1.002 level=-9dB"],
            "1ms 128ms .77 10ms",
            pitch=mod(0, "expr.keelhaul", 1),
        ),
        7.2,
        0,
        ["hp cutoff=32", "lp cutoff=1320"],
        seed=979,
    )
    track(
        "ratchet",
        synth(
            "Short toothed reply, opening up on the long fall",
            [
                {"wave": "saw", "name": "ramshaft", "level": "-2dB"},
                {
                    "wave": "pulse",
                    "width": 0.32,
                    "sync": "ramshaft",
                    "semi": mod(5, "expr.ream", 29),
                },
                "tri ratio=2.003 level=-1dB",
            ],
            "1ms 88ms .7 12ms",
            pitch=mod(0, "expr.keelhaul", 1),
            filters=[{"kind": "lp", "cutoff": mod(396, "expr.ream", 2.52), "q": 1.29}],
        ),
        5.6,
        0.08,
        [
            "hp cutoff=97",
            "distbox kind=guvnor gain=.47 tone=.54 tight=.72 mix=.65",
            "lp cutoff=5320",
        ],
        seed=980,
    )
    track(
        "gusset",
        "metal-kit-phys",
        9.5,
        0,
        ["hp cutoff=39", "lp cutoff=7010"],
        seed=981,
    )
    track(
        "clapperhead",
        "metal-kit-punch",
        4.1,
        0,
        ["hp cutoff=193", "lp cutoff=6930"],
        seed=982,
    )
    for die_old in tracks:
        die_db = {
            "stamp": -24,
            "slag": -11,
            "left": -6,
            "right": -6,
            "bass": -6,
            "kick": 4.2,
            "snare": 6.6,
            "boot": 2,
            "weight": -5,
            "anvil": -7,
            "shell": 3.8,
            "hall": -2,
            "wheelroom": -4,
        }.get(die_old["name"])
        if die_db is None:
            continue
        die_whole = die_old["name"] in (
            "kick",
            "snare",
            "boot",
            "shell",
            "hall",
            "wheelroom",
        )
        die_pts = [["0b", 0]]
        for j in (68, 72, 76):
            die_a = j if die_whole else j + 2
            die_z = j + (3 if j == 76 and not die_whole else 4)
            if j == 68 or not die_whole:
                die_pts.extend([[f"{die_a - 0.045}b", 0], [f"{die_a}b", 1]])
            if j == 76 or not die_whole:
                die_pts.extend([[f"{die_z - 0.11}b", 1], [f"{die_z - 0.01}b", 0]])
        if die_old["name"] in (
            "left",
            "right",
            "bass",
            "weight",
            "boot",
            "kick",
            "slag",
        ):
            die_old.setdefault("auto", {})["vacate"] = {
                "points": [
                    ["0b", 0],
                    ["74.88b", 0],
                    ["74.972b", 1],
                    ["75.23b", 1],
                    ["75.315b", 0],
                ]
            }
            die_old.setdefault("fx", []).append(
                {"type": "gain", "gain": mod("0dB", "auto.vacate", -18)}
            )
        die_old.setdefault("auto", {})["coldset"] = {"points": die_pts}
        die_old.setdefault("fx", []).append(
            {"type": "gain", "gain": mod("0dB", "auto.coldset", die_db)}
        )
    for die_side, die_pick in enumerate(("copeL", "copeR")):
        track(
            die_pick,
            {
                "extends": "m8-gojira layers.0.pick=.155 layers.0.pickup=.17 layers.0.scrape=.14 layers.0.click=.28 fx.0.gain=.79 fx.0.sag=.22 fx.0.presence=.68 fx.1.blend="
                + str((0.15, 0.83)[die_side]),
                "synth": {"amp": "1ms 0 1 13ms", "pitch": mod(0, "expr.plummet", 1)},
            },
            15.5 + die_side * 0.3,
            (-0.97, 0.96)[die_side],
            [
                "hp cutoff=69",
                "filter kind=peak cutoff=361 q=.8 gain=-4dB",
                "lp cutoff=7060",
            ],
            seed=1211 + die_side,
        )
    track(
        "ingot",
        synth(
            "Heel of the bell",
            ["sine", "tri ratio=2.002 level=-1dB", "saw ratio=1.004 level=-7dB"],
            "1ms 124ms .76 10ms",
            pitch=mod(0, "expr.plummet", 1),
        ),
        5.7,
        0,
        ["hp cutoff=34", "lp cutoff=920"],
        seed=1213,
    )
    track(
        "swage",
        synth(
            "Drag the tooth under the falling triplet",
            [
                {"name": "dieshaft", "wave": "saw"},
                {"wave": "saw", "sync": "dieshaft", "semi": mod(4, "expr.shale", 34)},
                "pulse width=.24 ratio=2.009 level=-5dB",
            ],
            "1ms 140ms .75 12ms",
            pitch=mod(0, "expr.plummet", 1),
            filters=[{"kind": "lp", "q": 1.18, "cutoff": mod(614, "expr.shale", 2.9)}],
        ),
        5.8,
        0.07,
        [
            "hp cutoff=106",
            "distbox kind=guvnor gain=.49 tone=.67 tight=.67 mix=.67",
            "lp cutoff=6200",
        ],
        seed=1214,
    )
    track(
        "clinker",
        {
            "extends": "m8-clean-2 fx.0.mix=.05 fx.1.mix=0 fx.2.mix=.02 layers.0.pick=.155 layers.0.pickup=.225",
            "synth": {"amp": "1ms 0 1 7ms", "pitch": mod(0, "expr.plummet", 1)},
        },
        13.1,
        -0.21,
        [
            "hp cutoff=180",
            "distbox kind=guvnor gain=.41 tone=.57 tight=.73 mix=.63",
            "lp cutoff=5410",
        ],
        seed=1215,
    )
    track(
        "strikeplate",
        "metal-kit-phys",
        9.7,
        0,
        ["hp cutoff=33", "lp cutoff=6450"],
        seed=1216,
    )
    track(
        "flask",
        "metal-kit-punch",
        11.9,
        0,
        ["hp cutoff=121", "lp cutoff=7700"],
        seed=1217,
    )
    # Keep the bell and the tom descent; take the old high edge away.
    hotcut = {
        "left": -14,
        "right": -14,
        "stack": -21,
        "grit": -21,
        "anvil": -16,
        "bass": -13,
        "weight": -11,
        "flame": -14,
        "nave": -17,
        "heat": -16,
        "slag": -12,
        "wheelroom": -16,
        "hall": -5,
        "teeth": -6,
        "wire": 3.5,
        "bronze": 3,
        "skins": 5,
        "snare": 3,
        "kick": -3,
        "boot": -4,
    }
    for casting_voice in tracks:
        if casting_voice["name"] not in hotcut:
            continue
        casting_voice.setdefault("auto", {})["hotcut"] = {
            "points": [
                ["0b", 0],
                ["311.96b", 0],
                ["312b", 1],
                ["319.82b", 1],
                ["319.99b", 0],
            ]
        }
        casting_voice.setdefault("fx", []).append(
            {
                "type": "gain",
                "gain": mod("0dB", "auto.hotcut", hotcut[casting_voice["name"]]),
            }
        )
    for face, hardie in enumerate(("hardieL", "hardieR")):
        track(
            hardie,
            {
                "extends": "m8-gojira layers.0.pick=.135 layers.0.pickup=.176 layers.0.scrape=.235 layers.0.click=.31 fx.0.gain=.71 fx.0.sag=.19 fx.0.presence=.68 fx.1.blend="
                + str((0.19, 0.77)[face]),
                "synth": {"amp": "1ms 0 1 7ms", "pitch": mod(0, "expr.swivel", 1)},
            },
            17.8 + face * 0.27,
            (-0.94, 0.96)[face],
            [
                "hp cutoff=68",
                "filter kind=peak cutoff=351 q=.82 gain=-4dB",
                "lp cutoff=6970",
            ],
            seed=1301 + face,
        )
    track(
        "burden",
        synth(
            "Contact below the hammer",
            ["tri", "sine ratio=2.003 level=-1dB", "saw ratio=1.006 level=-8dB"],
            "1ms 84ms .7 8ms",
            pitch=mod(0, "expr.swivel", 1),
        ),
        7.1,
        0,
        ["hp cutoff=33", "lp cutoff=765"],
        seed=1303,
    )
    track(
        "borax",
        synth(
            "Arc on the upstroke",
            [
                {"name": "sparkshaft", "wave": "saw"},
                {
                    "wave": "pulse",
                    "sync": "sparkshaft",
                    "semi": mod(2, "expr.rivet", 26),
                    "width": 0.35,
                },
                "tri ratio=2.008 level=-3dB",
            ],
            "1ms 133ms .71 10ms",
            pitch=mod(0, "expr.swivel", 1),
            filters=[{"kind": "lp", "q": 1.37, "cutoff": mod(632, "expr.rivet", 3.16)}],
        ),
        5.6,
        0.13,
        [
            "hp cutoff=116",
            "distbox kind=guvnor gain=.48 tone=.59 tight=.69 mix=.74",
            "lp cutoff=6180",
        ],
        seed=1304,
    )
    track(
        "dropjaw",
        "metal-kit-phys",
        9.8,
        0,
        ["hp cutoff=38", "lp cutoff=6130"],
        seed=1305,
    )
    track(
        "collar",
        "metal-kit-punch",
        10.3,
        0,
        ["hp cutoff=135", "lp cutoff=7480"],
        seed=1306,
    )
    track(
        "hardpan",
        "metal-kit-phys",
        11.2,
        0,
        ["hp cutoff=58", "lp cutoff=6400"],
        seed=1307,
    )
    # A new attack on an existing amp changed its first strike at
    # 2:36, even with identical timings. Give the answer its own rig.
    # Duck only the second high call, after the delay. Leave the
    # original player and all its clocks running.
    flue_high = next(t for t in tracks if t["name"] == "flame")
    flue_high["auto"]["answerdown"] = {
        "points": [
            ["0b", 0],
            ["228b", 0],
            ["228.25b", 1],
            ["230.6b", 1],
            ["231.92b", 0],
            ["236b", 0],
            ["236.2b", 1],
            ["237.1b", 1],
            ["237.8b", 0],
        ]
    }
    flue_high["fx"].append({"type": "gain", "gain": mod("0dB", "auto.answerdown", -24)})
    for name, original in (
        ("pealL", "hardieL"),
        ("pealR", "hardieR"),
        ("strickle", "burden"),
        ("tuyere", "borax"),
        ("brimL", "hardieL"),
        ("brimR", "hardieR"),
        ("lode", "burden"),
        ("hobbing", "borax"),
        ("tineL", "hardieL"),
        ("tineR", "hardieR"),
        ("ballast", "burden"),
        ("skimmer", "borax"),
        ("chaseL", "hardieL"),
        ("chaseR", "hardieR"),
        ("socket", "burden"),
        ("shank", "borax"),
        ("underL", "hardieL"),
        ("underR", "hardieR"),
        ("solder", "borax"),
        ("mandrel", "burden"),
        ("flueL", "hardieL"),
        ("flueR", "hardieR"),
        ("tundish", "burden"),
        ("canto", "solder"),
    ):
        rig = next(t for t in tracks if t["name"] == original)
        if name == "canto":
            rig = {**rig, "gain": "3.4dB"}
        if name in ("underL", "underR"):
            rig = {
                **rig,
                "gain": "12.8dB" if name == "underL" else "12.9dB",
                "fx": [
                    "hp cutoff=55",
                    "filter kind=peak cutoff=232 q=.8 gain=2dB",
                    "lp cutoff=3800",
                ],
            }
        if name in ("solder", "hobbing"):
            rig = {
                **rig,
                "gain": "7.5dB" if name == "solder" else "2.8dB",
                "fx": [
                    "hp cutoff=68",
                    "distbox kind=guvnor gain=.69 tone=.33 tight=.47 mix=.87",
                    "lp cutoff=3320",
                ],
            }
        anthem_levels = {"brimL": "20dB", "brimR": "20.27dB", "lode": "7.9dB"}
        if name in anthem_levels:
            rig = {**rig, "gain": anthem_levels[name]}
        tracks.append({**rig, "name": name, "score": spell(lanes.pop(name), end)})

    cast_dips = {
        key: (96, 103.96, -64)
        for key in (
            "left",
            "right",
            "bass",
            "weight",
            "stack",
            "slag",
            "grit",
            "anvil",
            "ballast",
            "press",
        )
    }
    cast_dips.update(
        stamp=(94, 95.85, -64), hall=(95, 95.98, -30), nave=(96, 103.96, -13)
    )
    for tr in tracks:
        if tr["name"] not in cast_dips:
            continue
        dip_start, dip_end, dip_depth = cast_dips[tr["name"]]
        # Several hand-built voices start with a shallow copy of a rig.
        # Keep gain automation off every other instance of that amp.
        tr["fx"] = list(tr.get("fx", []))
        tr["auto"] = dict(tr.get("auto", {}))
        tr["auto"]["castgap"] = {
            "points": [
                ["0b", 0],
                [f"{dip_start - 0.04:g}b", 0],
                [f"{dip_start:g}b", 1],
                [f"{dip_end:g}b", 1],
                [f"{dip_end + 0.02:g}b", 0],
            ]
        }
        tr.setdefault("fx", []).append(
            {"type": "gain", "gain": mod("0dB", "auto.castgap", dip_depth)}
        )
    slide_rig = next(tr for tr in tracks if tr["name"] == "hardieL")
    track("scarf", slide_rig["patch"], -1.5, -0.13, slide_rig["fx"], seed=1671)
    track(
        "countertoll",
        bell,
        0.4,
        0.19,
        [
            "hp cutoff=173",
            "filter kind=peak cutoff=790 q=1.3 gain=2.4dB",
            "lp cutoff=6350",
        ],
        seed=1672,
    )
    # The room drops away in the middle of the anthem. Leave the
    # old clocks running; duck after the amps, one instance at a time.
    for player in tracks:
        who = player["name"]
        if who == "skimmer":
            player["gain"] = "4.1dB"
            player["fx"] = [
                "hp cutoff=66",
                "distbox kind=guvnor gain=.81 tone=.55 tight=.63 mix=.82",
                "filter kind=peak cutoff=514 q=1.18 gain=-3.1dB",
                "lp cutoff=4930",
            ]
        if who in ("tineL", "tineR"):
            player["gain"] = "18.1dB" if who == "tineL" else "18.4dB"
        if who in (
            "left",
            "right",
            "bass",
            "weight",
            "stack",
            "anvil",
            "grit",
            "grindL",
            "grindR",
            "coke",
            "pump",
            "rattle",
            "tollL",
            "tollR",
            "tenor",
            "choirL",
            "choirR",
            "column",
            "vault",
            "dieL",
            "dieR",
            "slug",
            "grater",
            "rammer",
            "press",
        ):
            shadow = -12 if who in ("choirL", "choirR", "vault") else -64
        elif who in ("nave", "tong"):
            shadow = -6 if who == "nave" else -19
        elif who == "bronze":
            shadow = 3.3
        elif who == "flame":
            shadow = 2.6
        else:
            continue
        player["auto"] = dict(player.get("auto", {}))
        player["auto"]["pealbreak"] = {
            "points": [
                ["0b", 0],
                ["103.96b", 0],
                ["104b", 1],
                ["119.91b", 1],
                ["119.985b", 0],
            ]
        }
        player["fx"] = [
            *player.get("fx", []),
            {"type": "gain", "gain": mod("0dB", "auto.pealbreak", shadow)},
        ]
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
                "stroke": {"points": hammer},
                "drive": {"points": drive},
                "navebeats": {"points": navebeats},
                "blowholes": {"points": blowholes},
                "notchpair": {"points": notchpair},
                "catches": {"points": catches},
                "balance": {"points": balance},
                "build": {
                    "points": [
                        ["0b", 0],
                        ["103.92b", 0],
                        ["104b", 0.32],
                        ["109.65b", 0.32],
                        ["109.86b", 0],
                        ["111.89b", 0],
                        ["112b", 0.63],
                        ["117.58b", 0.63],
                        ["117.92b", 0],
                        ["119.91b", 0],
                        ["120b", 1],
                        ["125.59b", 1],
                        ["125.87b", 0],
                    ]
                },
                "drop": {
                    "points": [
                        ["0b", 0],
                        ["16b", 0],
                        ["16.25b", 0.79],
                        ["159.75b", 0.79],
                        ["160b", 0],
                        ["192b", 0],
                        ["192.125b", 0.72],
                        ["239.75b", 0.72],
                        ["240b", 0],
                        ["272b", 0],
                        ["272.25b", 0.65],
                        ["287.75b", 0.65],
                        ["288b", 0],
                        ["317b", 0],
                        ["319b", 1],
                        ["349.75b", 1],
                        ["350b", 0],
                        ["352b", 0],
                        ["352.25b", 0.78],
                        ["383.75b", 0.78],
                        ["384b", 0],
                    ]
                },
                "ladder": {"points": ladder},
                "pawl": {"points": pawl},
                "turn": {
                    "points": [
                        ["0b", 0],
                        ["352b", 0],
                        ["352.5b", 1],
                        ["367.75b", 1],
                        ["368b", 0],
                    ]
                },
                "nip": {"points": nip},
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
                {
                    "type": "filter",
                    "kind": "lowshelf",
                    "cutoff": 116,
                    "gain": mod("0dB", "auto.drop", 2.5),
                },
                {
                    "type": "filter",
                    "kind": "highshelf",
                    "cutoff": 1650,
                    "gain": mod("0dB", "auto.drop", -2.1),
                },
                "gain gain=6.8dB",
                "limiter ceiling=-1.3dB release=112ms",
                # Ride the start of the mill after limiting, as on
                # the opener. Don't flatten the new upstrokes.
                {"type": "gain", "gain": mod("0dB", "auto.nip", -5.7)},
                {"type": "gain", "gain": mod("0dB", "auto.stroke", -5.1)},
                {"type": "gain", "gain": mod("0dB", "auto.drive", -5.8)},
                {"type": "gain", "gain": mod("0dB", "auto.navebeats", -4.1)},
                {"type": "gain", "gain": mod("0dB", "auto.blowholes", -5.2)},
                {"type": "gain", "gain": mod("0dB", "auto.notchpair", -6.3)},
                {"type": "gain", "gain": mod("0dB", "auto.catches", -5.95)},
                {"type": "gain", "gain": mod("0dB", "auto.balance", -3.3)},
                {"type": "gain", "gain": mod("0dB", "auto.build", 2.8)},
                {"type": "gain", "gain": mod("0dB", "auto.cast", 1.55)},
                # The dry replies leave a space in the low guitars.
                # Ride the four bars, not the sustained notes.
                {"type": "gain", "gain": mod("0dB", "auto.turn", 1.15)},
                {"type": "gain", "gain": mod("0dB", "auto.ladder", -5.12)},
                {"type": "gain", "gain": mod("0dB", "auto.pawl", -5.68)},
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
