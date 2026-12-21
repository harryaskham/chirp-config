"""Dead Man's Switch. A clenched fist, then an open hand. Original score for chirpers17."""

import json
import sys
from collections import defaultdict
from pathlib import Path

BPM = 156
S = 12  # a sixteenth; leave a little daylight between adjacent picks
BAR = 16 * S
# The same three downstrokes survive the half-time drop, the electrical
# failure and the double-time exit. Each section owns its pickup and stop.
FORM = [
    ("strike", 4),
    ("hook", 8),
    ("run", 12),
    ("lift", 8),
    ("sky", 12),
    ("hook2", 8),
    ("run2", 8),
    ("fuse", 8),
    ("pit", 16),
    ("arc", 8),
    ("sky2", 12),
    ("chase", 8),
    ("hook3", 12),
    ("trip", 4),
]
ROOT = "F#1"
# Root, fifth, upper octave. Do not flatten the chromatic C against F#.
POWER = {
    "F#1": "F#1,C#2,F#2",
    "G1": "G1,D2,G2",
    "A1": "A1,E2,A2",
    "B1": "B1,F#2,B2",
    "C2": "C2,G2,C3",
    "D2": "D2,A2,D3",
    "E2": "E2,B2,E3",
    "C#2": "C#2,G#2,C#3",
}
# The second half of the answer slips down a semitone into the pedal.
ANSWER = ("C5", "B4", "G4", "F#4")
CROWN = [
    ((0, "F#4", 6), (7, "A4", 3), (11, "B4", 4)),
    ((0, "C5", 8), (9, "B4", 6)),
    ((0, "A4", 5), (6, "G4", 3), (10, "E4", 5)),
    ((0, "F#4", 12),),
]
OPEN = ("F#1", "D2", "A1", "E2")
# A preview of The Hounds Are In. At first it's a high pick-up, not the
# whole bark. E G# A turns itself around and catches the low band's 0 3 6.
BARK = ("A5", "G#5", "E5")
SPARK = (
    ((2, "C#5", 2), (5, "E5", 2), (9, "F#5", 5)),
    ((2, "F#5", 4), (7, "E5", 2), (12, "D5", 3)),
    ((2, "E5", 2), (5, "G#5", 2), (8, "A5", 5)),
    ((2, "B4", 4), (7, "C#5", 3), (11, "A5", 2), (13, "G#5", 1), (14, "E5", 2)),
)


# Start on C# above the opening F# and slip down a fret.
# Hold the outside notes; clip the second and fourth attacks.
FORK = (("C#3", "E3"), ("C3", "D3"), ("B2", "D3"), ("A2", "C#3"), ("F#2", "A2"))


def score(notes, end):
    words = []
    cursor = 0
    for t, n, length, v, pm, art in sorted(notes):
        assert cursor <= t < t + length <= end, (cursor, t, n, length)
        if cursor < t:
            words.append(f"R/{(t - cursor) / 48:.9f}b")
        if pm is not None:
            words.append(f"expr.pm={pm:.2f}")
        words.append(f"{n}/{length / 48:.9f}b@{v:.3f}{art}")
        cursor = t + length
    if cursor < end:
        words.append(f"R/{(end - cursor) / 48:.9f}b")
    return " ".join(words)


def octave(n, steps=1):
    return n[:-1] + str(int(n[-1]) + steps)


def compose():
    lanes = defaultdict(list)
    at = 0
    movement = []
    for part, size in FORM:
        opening = part == "strike"
        hook = part.startswith("hook")
        verse = part.startswith("run")
        build = part == "lift"
        wide = part.startswith("sky")
        dark = part == "fuse"
        pit = part == "pit"
        solo = part == "arc"
        chase = part == "chase"
        ending = part == "trip"
        for b in range(size):
            start = at
            at += BAR
            four = b % 4
            last = b == size - 1
            # The amplifier moves from the pick to the pedal in the second half.
            movement.append(
                [
                    f"{start / 48:g}b",
                    (0.11, 0.36, 0.64, 0.23)[four] if not dark else 0.08 + 0.11 * b,
                ]
            )

            def put(name, off, pitch, duration, v, pm=None, art="", start=start):
                assert 0 <= off < BAR and off + duration <= BAR, (
                    name,
                    off,
                    pitch,
                    duration,
                )
                lanes[name].append((start + off, pitch, duration, v, pm, art))

            if part == "sky2" and b in (6, 7):
                # Unplug the low stack for two bars. One sync patch
                # takes the opening double and answers the rising guitar.
                for relay_pos, relay_pitch, relay_len, relay_bend in (
                    (
                        (0, "A1", 17, ".56>0>-.08"),
                        (2, "A1", 12, ".13>0>-.25"),
                        (5, "E2", 18, "0>-.04>-.35>-1.91"),
                        (8, "A1", 30, ".36>0>-.21>-2.98"),
                        (11, "F#1", 4, ".12>0>-.31"),
                    )
                    if b == 6
                    else (
                        (0, "E2", 17, ".56>0>-.08"),
                        (2, "E2", 12, ".13>0>-.25"),
                        (5, "B1", 13, ".22>0>-.29"),
                        (8, "F#1", 29, ".64>0>.16>.98"),
                        (11, "G1", 4, ".23>0>-.19"),
                        (14, "G1", 6, ".06>0>-.99"),
                    )
                ):
                    sweep = ".11>.44>.93>.41>.08" if relay_len > 20 else ".62>.32>.11"
                    put(
                        "relay",
                        relay_pos * S,
                        relay_pitch,
                        relay_len,
                        0.98
                        if relay_pos in (0, 8)
                        else 0.54
                        if relay_pos == 11
                        else 0.86,
                        art=f"^throw={relay_bend}^swipe={sweep}",
                    )

            if solo and b in (2, 3):
                # Bend the amps off the A and E. Pick up the end of
                # the slide on keys and clear both before the snare.
                for stoke_at, stoke_dur, stoke_key, stoke_dive, stoke_reply in (
                    (
                        (0, 26, "A1", ".33>0>-.4>-2.88>-3.01", ROOT),
                        (96, 20, "A1", ".27>.08>0>-1.99>-2", "G1"),
                    )
                    if b == 2
                    else (
                        (0, 25, "E2", ".26>0>-.37>-3.88>-4.97", "B1"),
                        (96, 21, "E2", ".2>0>-.1>-4.6>-6.99", "A1"),
                    )
                ):
                    for stoke_side, stoke_voice in enumerate(("stokeL", "stokeR")):
                        # Keep the second half to one hand. A separate
                        # sine takes the low end away from the fifth.
                        if stoke_at and stoke_side:
                            continue
                        put(
                            stoke_voice,
                            stoke_at + stoke_side,
                            POWER[stoke_key].split(",")[1] if stoke_side else stoke_key,
                            stoke_dur - stoke_side,
                            0.97,
                            0.12,
                            art="^rakefall=" + stoke_dive,
                        )
                    if stoke_at:
                        put(
                            "draught",
                            stoke_at,
                            stoke_key,
                            17,
                            0.9,
                            art="^rakefall=" + stoke_dive,
                        )
                    put(
                        "draught",
                        stoke_at + 36,
                        stoke_reply,
                        5 if b == 2 else 4,
                        0.88,
                        art="^rakefall=.19>.06>-.13>-.58",
                    )
                # Let the solo keep climbing while the band swaps the
                # two halves of the opening riff. Snare owns both fours.
                # Answer the last snare with the G, not another chord.
                for half, slots in enumerate(
                    ((2, 3, 6), (9, 10, 11) if b == 2 else (10, 11, 14))
                ):
                    low = half == (b - 2)
                    keys = (ROOT, ROOT, "G1") if low else ("C2", "B1", "G1")
                    for i, (slot, key) in enumerate(zip(slots, keys, strict=True)):
                        echo_at = slot * S
                        gate = (5, 5, 6)[i] if not half else (5, 4, 6)[i]
                        cut = "^fray=" + (".26>0>-.15" if i != 2 else "1.06>.1>0>-.25")
                        put("flyback", echo_at, key, gate, 0.96, art=cut)
                        if not low or i == 2:
                            put(
                                "retort",
                                echo_at,
                                octave(key),
                                gate,
                                0.98,
                                art=cut + "^burnish=.1>1>.69>.12",
                            )
                        if low or i == 2:
                            put(
                                "feedL",
                                echo_at,
                                key,
                                gate,
                                0.99,
                                0.7 if not i else 0.57,
                                cut + f"^up={i % 2}",
                            )
                            put(
                                "feedR",
                                echo_at + 1,
                                key if low and not i else octave(key),
                                gate - 1,
                                0.96,
                                0.63,
                                cut,
                            )
            if pit and b == 14:
                # The alarm's C B G F sharp comes down two octaves.
                # Answer the foot on the offbeats and double the third.
                # The last G falls onto the open low F sharp. Then nothing.
                for i, (slot, key) in enumerate(
                    (
                        (2, "C3"),
                        (6, "B2"),
                        (10, "G2"),
                        (11, "F#2"),
                        (14, "G2"),
                    )
                ):
                    span = (12, 9, 4, 3, 8)[i]
                    cut = "^fray=" + ("5>.17>0>-.22" if i < 2 else ".73>.1>0>-.42")
                    put(
                        "snapcoil",
                        slot * S,
                        key,
                        span,
                        0.98,
                        art=cut + "^burnish=.14>.88>1>.12",
                    )
                    if i != 3:
                        put("snarl", slot * S, octave(key, -1), span, 0.94, art=cut)
                    if i:
                        put(
                            "runnerL",
                            slot * S,
                            key,
                            span,
                            0.97 if i != 3 else 0.89,
                            0.54 if i != 3 else 0.88,
                            cut + f"^up={i % 2}",
                        )
                    if i in (2, 4):
                        put(
                            "runnerR",
                            slot * S + 1,
                            octave(key),
                            span - 1,
                            0.95,
                            0.46,
                            cut,
                        )
            if pit and b < 4:
                # Hammer quarters over seven. The first pair has no strings;
                # the second comes back with two players. Leave the last
                # half-bar for the alarm to finish in the high register.
                for beat, name in enumerate(
                    (
                        ("F#2", "F#2", "G2", "C3"),
                        ("B2", "G2", "F#2", "F#2"),
                        ("F#2", "F#2", "G2", "C3"),
                        ("B2", "G2"),
                    )[b]
                ):
                    slot = 4 * beat
                    span = ((17, 8, 12, 10), (12, 5, 6, 14), (9, 9, 8, 14), (6, 6))[b][
                        beat
                    ]
                    cut = "-4>.57>.08>0>-.36" if not beat else ".95>.07>0>-.28"
                    put(
                        "striker",
                        slot * S,
                        name,
                        span,
                        0.96,
                        art="^fray=" + cut + "^burnish=.2>1>.64>.13",
                    )
                    if b < 2 or beat >= 2 or (b == 2 and beat == 1):
                        put(
                            "anode",
                            slot * S,
                            octave(name, -1),
                            span + 1,
                            0.95,
                            art="^fray=" + cut,
                        )
                    if b >= 2 or beat >= 2:
                        put("throwL", slot * S, name, span, 0.96, 0.58, "^fray=" + cut)
                    if b >= 2:
                        put(
                            "throwR",
                            slot * S + 1,
                            octave(name, 1),
                            span - 1,
                            0.94,
                            0.39,
                            "^fray=.44>0>-.11",
                        )
            if dark and b in (2, 3):
                # The bass has already played C B G alone. Thread it backwards
                # through the gaps in F sharp, F sharp, G. Let the top string
                # give it to the sync oscillator, then hit the fall together.
                for j, (slot, key) in enumerate(
                    zip((2, 4, 7), ("G2", "B2", "C3"), strict=True)
                ):
                    recoil_at = slot * S
                    scoop = ("1.7>.21>0", ".24>0>0", "0>.22>.84>1")[j]
                    length = ((4, 8, 8) if b == 2 else (4, 10, 6))[j]
                    if b == 2:
                        put(
                            "dryline",
                            recoil_at,
                            key,
                            length,
                            (0.63, 0.77, 0.76)[j],
                            0.56,
                            "^fray=" + scoop,
                        )
                    else:
                        put(
                            "oxide",
                            recoil_at,
                            key,
                            length,
                            (0.56, 0.69, 0.62)[j],
                            art="^fray=" + scoop + "^burnish=.18>.96>.48>.07",
                        )
                if b == 3:
                    for j, (slot, key) in enumerate(
                        zip((8, 10, 11, 13), ("C2", "B1", "G1", ROOT), strict=True)
                    ):
                        # Cut the last octave before the anvil; leave the filter hanging.
                        length = (14, 7, 16, 12)[j]
                        recoil_at = slot * S
                        rasp = "^fray=" + (".27>0>0>-1.93" if j == 3 else ".53>0>-.07")
                        put("shortwire", recoil_at, key, length, 0.91, art=rasp)
                        put(
                            "brushback",
                            recoil_at + 1,
                            key,
                            length - 1,
                            0.97,
                            0.21 if j != 1 else 0.81,
                            rasp + "^up=" + str(j % 2),
                        )
                        put(
                            "dryline",
                            recoil_at + 2,
                            octave(key),
                            length - 2,
                            0.91,
                            0.43,
                            rasp,
                        )
            if dark and b == 4:
                # One cable tears loose. Bend down to the pedal, and give
                # the clean thumb's C B G back to it before the first snare.
                for snag, wire_key, wire_len, wire_bend, wire_grit in [
                    (0, ROOT, 22, "5.8>2.98>1.37>0>-.42", ".22>.47>.94>.57>.18"),
                    (3, "C2", 8, ".36>0>-.3", ".73>.68>.2"),
                    (4, "B1", 17, ".13>0>-.2", ".91>.61>.25"),
                    (6, "G1", 12, ".27>0>0>-.97", ".85>.62>.28>.11"),
                ]:
                    # Give the hollow knock seven ticks to speak first.
                    fray_at = snag * S if snag else 7
                    wire_expr = "^fray=" + wire_bend
                    put("shortwire", fray_at, wire_key, wire_len, 0.94, art=wire_expr)
                    put(
                        "oxide",
                        fray_at,
                        octave(wire_key),
                        wire_len,
                        0.96,
                        art=wire_expr + "^burnish=" + wire_grit,
                    )
                    put(
                        "wirebrush",
                        fray_at + 1,
                        wire_key,
                        wire_len - 1,
                        0.92,
                        0.16 if not snag else 0.78,
                        wire_expr + "^up=" + str(int(snag == 3)),
                    )
                    if snag != 3:
                        put(
                            "shunt",
                            fray_at + 2,
                            octave(wire_key),
                            wire_len - 2,
                            0.83,
                            0.34,
                            wire_expr,
                        )

            if build and b in (2, 4, 5):
                # Return the clean whistle on the low cable. Get to C early,
                # slide back down through B, land G a fret off the pedal.
                winch_keys = {
                    2: [
                        (0, "C2", 28),
                        (3, "C2", 31),
                        (6, "B1", 17),
                        (8, ROOT, 10),
                        (11, ROOT, 10),
                        (14, "G1", 16),
                    ],
                    4: [
                        (0, "G1", 27),
                        (3, "C2", 25),
                        (6, "B1", 19),
                        (8, ROOT, 10),
                        (11, "G1", 12),
                        (14, ROOT, 16),
                    ],
                    5: [
                        (0, "A1", 55),
                        (6, "C2", 15),
                        (10, "B1", 9),
                        (11, ROOT, 9),
                        (13, "G1", 9),
                        (14, ROOT, 19),
                    ],
                }[b]
                for ws, wn, wd in winch_keys:
                    draw_wire = "1>.12>0>-.07"
                    if b == 2 and ws == 3:
                        draw_wire = "-5>-.63>.1>0>-.14>-1"
                    if b == 4 and ws == 6:
                        draw_wire = ".32>.05>-.27>-3.94"
                    if b == 5 and ws == 6:
                        draw_wire = "-3>.42>0>.13>-.18>-.97"
                    if b == 5 and ws == 13:
                        draw_wire = ".38>.05>.02>-.93>-1"
                    for wind, arm in enumerate(("drumL", "drumR")):
                        voice = POWER[wn] if ws == 0 or (b == 4 and ws == 3) else wn
                        put(
                            arm,
                            ws * S + wind,
                            voice,
                            wd - wind,
                            0.98 - 0.032 * wind,
                            0.18 if wd > 20 else 0.91,
                            f"^haul={draw_wire}^up={int(ws in (3, 11, 13))}",
                        )
                    put("haulage", ws * S, wn, wd, 0.93, art="^haul=" + draw_wire)
                    if wd > 14 and not (b == 5 and ws == 0):
                        put(
                            "livewire",
                            ws * S,
                            octave(wn),
                            wd,
                            0.96,
                            art="^haul="
                            + draw_wire
                            + "^spool="
                            + (".06>.94>.83>.14>.47" if ws else ".9>.28>.08"),
                        )
                    if ws in (3, 6) or (b == 5 and ws in (10, 13)):
                        put(
                            "throatpick",
                            ws * S + 1,
                            octave(wn, 2 if ws == 3 else 1),
                            wd - 2,
                            0.94,
                            0.14,
                            art="^haul=" + draw_wire,
                        )
                for ws in (0, 4, 8, 11, 12, 14) if b != 5 else (0, 4, 8, 11, 14):
                    put("flyboot", ws * S, "k", 10, 0.99 if ws in (4, 12) else 0.91)
                put("crankrim", 8 * S + 1, "s", 12, 0.97)
            if solo and 4 <= b < 8:
                # The upper run lands twice, then gets an answer under the
                # floor. Bring back the pair on the next bar; leave room
                # for the tom roll before the sky opens up again.
                forge_bar = b - 4
                forge_keys = ("C2", "B1", "G1", ROOT)
                forge_hits = []
                if forge_bar == 1:
                    forge_hits = [(0, ROOT, 31), (3, ROOT, 9), (6, "G1", 17)]
                elif forge_bar == 3:
                    # Wind down through the fifth, leave the crack bare,
                    # then flick the last two notes back up at the toms.
                    forge_hits = [(0, "E2", 44), (5, ROOT, 9), (6, "A1", 21)]
                if forge_bar != 3:
                    forge_hits.extend(zip((8, 10, 11, 13), forge_keys, (22, 9, 7, 32)))
                for forge_step, forge_note, forge_duration in forge_hits:
                    forge_open = forge_step in (0, 8, 13)
                    forge_slide = (
                        "3.4>1>.16>-.31>-1.36" if forge_step == 13 else ".47>.03>-.13"
                    )
                    if forge_bar == 3 and forge_step == 0:
                        forge_slide = ".38>0>-.46>-2.7>-7.9>-9.97>-10.2"
                    elif forge_bar == 3 and forge_step == 6:
                        forge_slide = "-.8>.04>.19>1.91>3.08"
                    for forge_side, forge_amp in enumerate(("dropL", "dropR")):
                        put(
                            forge_amp,
                            forge_step * S + forge_side,
                            POWER[forge_note] if forge_open else forge_note,
                            forge_duration - forge_side,
                            0.99 - 0.044 * forge_side,
                            0.15 if forge_open else 0.86,
                            f"^up={int(forge_step in (3, 11))}^rakefall={forge_slide}",
                        )
                    put(
                        "sump",
                        forge_step * S,
                        forge_note,
                        forge_duration + 1,
                        0.96,
                        art=f"^rakefall={forge_slide}",
                    )
                    put(
                        "thresher",
                        forge_step * S,
                        forge_note,
                        forge_duration,
                        0.92,
                        art=f"^rakefall={forge_slide}^burr="
                        + (
                            ".19>.39>.99>.78>.25"
                            if forge_bar == 3 and forge_step == 0
                            else ".23>.96>.71>.3"
                            if forge_step in (6, 13)
                            else ".85>.55>.17"
                        ),
                    )
                    if forge_step not in (11,):
                        put(
                            "bootjack",
                            forge_step * S,
                            "k",
                            9,
                            0.98 if forge_open else 0.84,
                        )
            if part == "run" and b >= 8:
                # Put the pair from the opening on the downbeat. Let the
                # three knocks fall C, B, G; leave the last snare to the roll.
                jolt = b - 8
                key = ("G1", "C2", "B1", "G1")[jolt]
                if jolt < 3:
                    # The wide picks restore the opening rhythm. Hold
                    # through the double, then cut before the snare and pop.
                    pickups = [
                        (0, ROOT, 29),
                        (3, ROOT, 30),
                        (6, key, 14 if not jolt else 19),
                    ]
                    for tooth_slot, tooth_pitch, tooth_len in pickups:
                        wide_pick = tooth_slot in (0, 6)
                        tilt = ".25>0>-.12" if tooth_slot != 6 else ".4>0>-.27>-.95"
                        for offset_side, amp_side in enumerate(("coilL", "coilR")):
                            put(
                                amp_side,
                                tooth_slot * S + offset_side,
                                POWER[tooth_pitch] if wide_pick else tooth_pitch,
                                tooth_len - offset_side,
                                0.98 - 0.034 * offset_side,
                                0.09 if wide_pick else 0.85,
                                f"^up={offset_side ^ (tooth_slot % 2)}^turnkey={tilt}",
                            )
                        put(
                            "switchback",
                            tooth_slot * S,
                            tooth_pitch,
                            tooth_len,
                            0.94,
                            art=f"^turnkey={tilt}",
                        )
                        if wide_pick:
                            put(
                                "thud",
                                tooth_slot * S,
                                tooth_pitch,
                                min(14, tooth_len),
                                0.88,
                                art="^turnkey=7>0>-.2",
                            )
                        if tooth_slot in (3, 6):
                            put(
                                "quench",
                                tooth_slot * S + 2,
                                octave(tooth_pitch),
                                tooth_len - 3,
                                0.93,
                                art="^turnkey=.18>0>-.21^knurl=.06>.34>.87>.26>.1",
                            )
                    if jolt:
                        put("snapback", 8 * S + 1, "s", 14, 0.96)
                        for step_low, (slot_low, pitch_low) in enumerate(
                            zip((8, 10, 11, 13), ANSWER)
                        ):
                            put(
                                "beak",
                                slot_low * S + 3,
                                octave(pitch_low, -jolt),
                                (17, 8, 18, 26)[step_low],
                                0.97 if not step_low or step_low == 3 else 0.85,
                                art="^turnkey=.87>0>-.3^call=.72>1>.54>.17"
                                if step_low != 3
                                else "^turnkey=.29>0>-.19>-.91^call=.44>.69>1>.23>.05",
                            )
                keys = [(0, ROOT), (3, ROOT), (6, key)]
                if jolt < 3:
                    keys.insert(1, (1, ROOT))
                for j, (s, n) in enumerate(keys):
                    w = 10 if s == 0 else 8 if s == 1 else 12 if s == 3 else 18
                    yank = ".38>0>-.26" if s != 6 else ".49>.06>0>-.73"
                    for side, cab in enumerate(("biteL", "biteR")):
                        put(
                            cab,
                            s * S + side,
                            POWER[n] if s == 6 and jolt in (1, 2) else n,
                            w - side,
                            0.99 - 0.039 * side,
                            0.78 if s != 6 else 0.1,
                            f"^up={(j + side) % 2}^yank={yank}",
                        )
                    put("breaker", s * S, n, w, 0.96, art=f"^yank={yank}")
                    put("clog", s * S, "k", 9, 0.91 if s != 1 else 0.72)
                    put(
                        "solenoid",
                        s * S,
                        n,
                        w,
                        0.94,
                        art=f"^yank={yank}^volts="
                        + (".31>.98>.25>.06" if s != 6 else ".18>.47>.94>.56>.12"),
                    )
                if jolt < 3:
                    put("stemhit", 8 * S + 1, "s", 19, 0.92)
                    # First bark is just the pickup. Answer in the
                    # original register, then an octave down on the pick.
                    for j, (s, n) in enumerate(zip((8, 10, 11, 13), ANSWER)):
                        if jolt == 0 and j > 0:
                            break
                        length = (20, 10, 20, 25)[j]
                        lip = (
                            "1.34>.32>0>-.48",
                            ".38>0>-.15",
                            ".56>0>-.32",
                            ".57>.17>0>-.61",
                        )[j]
                        put(
                            "brasstooth",
                            s * S + 2,
                            octave(n, -1 if jolt != 1 else 0),
                            length,
                            0.94 if j in (0, 3) else 0.78,
                            art=f"^yank={lip}^valve=.92>.63>.27>.08",
                        )
                        if jolt == 2 or j == 0:
                            put(
                                "wiretap",
                                s * S + 3,
                                octave(n, -2 if jolt == 2 else -1),
                                length - 2,
                                0.91,
                                0.19,
                                f"^yank={lip}",
                            )
                    if jolt == 0:
                        for s, n in ((9, ROOT), (10, ROOT), (13, "G1")):
                            put("breaker", s * S, n, 9, 0.94, art="^yank=.32>0>-.14")
                            put("clog", s * S, "k", 9, 0.85)
                    else:
                        put(
                            "breaker",
                            9 * S,
                            "C2" if jolt == 1 else "B1",
                            6 if jolt == 1 else 9,
                            0.93,
                            art="^yank=.57>0>-.2",
                        )
            if part == "sky2" and b in (2, 3, 10, 11):
                # Let the first howl through. Answer it down on
                # the strings, then vault the same shape an octave.
                if b == 2:
                    rake = [
                        (0, "A1"),
                        (3, "A1"),
                        (6, "G1"),
                        (8, "A2"),
                        (11, "A2"),
                        (14, "G2"),
                    ]
                elif b == 3:
                    rake = [(0, "E2"), (4, "E2"), (6, "G1"), (8, "B1"), (12, "F#1")]
                elif b == 10:
                    rake = [
                        (0, "A1"),
                        (3, "A1"),
                        (6, "G1"),
                        (7, "A1"),
                        (8, "A1"),
                        (12, "F#1"),
                        (14, "G1"),
                    ]
                else:
                    rake = [(0, "E2"), (7, "E2"), (8, "E2")]
                for j, (s, n) in enumerate(rake):
                    clipped = n.startswith("G")
                    up = b == 2 and s >= 8
                    pair = b >= 10 and s in (7, 8)
                    fling = s == 0 or (pair and s == 8) or up
                    tick = s * S + int(s in (4, 12))
                    sustain = 8 if clipped else 9 if s == 7 else 17 if fling else 13
                    bend = "-.48>0>.13>0" if fling else ".33>0>-.29"
                    for side, amp in enumerate(("rackL", "rackR")):
                        put(
                            amp,
                            tick + side,
                            n + "," + octave(n) if fling else n,
                            sustain - side,
                            1 if not j or fling else 0.95,
                            0.23 if fling else 0.98,
                            f"^up={int((j + side) % 2)}^clutchbend={bend}",
                        )
                    bassnote = octave(n, -1) if up else n
                    put(
                        "rail",
                        tick,
                        bassnote,
                        sustain + 1,
                        0.94,
                        art="^clutchbend=" + bend,
                    )
                    put(
                        "splitter",
                        tick,
                        octave(n),
                        sustain,
                        0.93,
                        art="^rake=.34>.98>.13^clutchbend=" + bend,
                    )
                    if clipped or up:
                        put(
                            "flag",
                            tick,
                            octave(n, 1 if up else 2),
                            sustain - 2,
                            0.98,
                            0.34,
                            "^clutchbend=-.81>0>-.2",
                        )
                        put(
                            "rattle",
                            tick + 1,
                            octave(n, 2 if up else 3),
                            sustain - 2,
                            0.94,
                            art="^rake=1>.21>.07^clutchbend=.61>0>0",
                        )
                for s in sorted({0, 4, 8, 12} | {s for s, n in rake}):
                    if b == 11 and s > 8:
                        continue
                    put(
                        "crusher",
                        s * S + int(s in (4, 12)),
                        "k",
                        10,
                        1 if s % 4 == 0 else 0.9,
                    )
                for s in (4,) if b == 11 else (4, 12):
                    put("hammerhead", s * S + 1, "s", 16, 0.99)
            if part == "hook3" and 4 <= b <= 7:
                # Bring the double back over the spring. Once round with
                # the floor tom, once with a high horn, once an octave down.
                # Last bar: just the rising couplet, out before the bend.
                back_key = ("G1", "C2", "B1", "G1")[b - 4]
                for knock_at, tuned, span_ticks in (
                    (0, ROOT, 30),
                    (3, ROOT, 21),
                    (6, back_key, 16),
                ):
                    # Clip the first extra fifth so the sixteenth kick
                    # punches through. Let the second jab cross beat two.
                    if b == 7 and knock_at == 0:
                        span_ticks = 9
                    turnback = ".31>0>-.22" if knock_at != 6 else ".63>0>-.19>-.72"
                    for spread_side, back_amp in enumerate(("hookL", "hookR")):
                        put(
                            back_amp,
                            knock_at * S + spread_side,
                            POWER[tuned] if knock_at != 3 else tuned,
                            span_ticks - spread_side,
                            0.98 - 0.025 * spread_side,
                            0.17 if knock_at != 3 else 0.78,
                            f"^up={spread_side ^ int(knock_at == 3)}^yank={turnback}",
                        )
                    put(
                        "gearbox",
                        knock_at * S,
                        tuned,
                        span_ticks,
                        0.94,
                        art="^yank=" + turnback,
                    )
                for pick_at in (0, 1, 3, 6):
                    tooth_note = back_key if pick_at == 6 else ROOT
                    put(
                        "piton",
                        pick_at * S,
                        octave(tooth_note),
                        8 if pick_at == 1 else 10,
                        0.99 if pick_at == 1 else 0.96,
                        0.94 if pick_at in (1, 3) else 0.41,
                        "^yank=.28>0>-.16",
                    )
                    put("gunner", pick_at * S, "k", 9, 0.99 if pick_at == 1 else 0.93)
                if b in (5, 6):
                    # Answer a sixteenth late so the metal snare has its
                    # own beat. One stab down low under the last syllable.
                    for syllable, (knock_at, tone) in enumerate(
                        zip((9, 11, 12, 14), ANSWER)
                    ):
                        horn = octave(tone, 5 - b)
                        hang = 4 if not syllable else 0
                        if knock_at in (11, 14):
                            put(
                                "gunner",
                                knock_at * S,
                                "k",
                                8,
                                0.76 if knock_at == 11 else 0.92,
                            )
                        if knock_at == 11:
                            put("gearbox", 11 * S, "B1", 9, 0.93, art="^yank=2>0>-.12")
                        if b == 6 and knock_at == 14:
                            # Let the guitar pick the last syllable instead
                            # of another octave of the bent horn.
                            put(
                                "piton",
                                14 * S,
                                octave(ROOT),
                                8,
                                0.99,
                                0.67,
                                "^yank=.19>0>-.07",
                            )
                            continue
                        curl = (
                            "^yank=1.2>0>-.37>-.65^bore=.98>.61>.35>.07"
                            if not syllable
                            else "^yank=-.2>.06>0^bore=.22>.92>.51>.11"
                        )
                        put(
                            "howl",
                            knock_at * S + hang,
                            horn,
                            (14, 8, 16, 17)[syllable] - hang,
                            0.91,
                            art=curl,
                        )
                        put(
                            "sawback",
                            knock_at * S + 1 + hang,
                            octave(horn, -1),
                            (13, 7, 15, 16)[syllable] - hang,
                            0.97,
                            0.2,
                            curl,
                        )
                    if b == 6:
                        put("gearbox", 14 * S, ROOT, 9, 0.98, art="^yank=.27>0>-.12")
                    else:
                        put("gearbox", 14 * S, ROOT, 14, 0.95, art="^yank=4>0>-.1")
            if part == "hook3" and 2 <= b <= 8:
                # The drummer takes the three downstrokes. Climb
                # from the floor to the rack, then catch the high tom
                # on the other side of the kit. No fill into the stop.
                if b in (2, 4, 6):
                    for j, s in enumerate((8, 11) if b == 6 else (8, 11, 14)):
                        put(
                            "barrel",
                            s * S + 1,
                            ("ft2", "ft", "t1")[j],
                            13,
                            (0.88, 0.98, 1)[j],
                        )
                        put(
                            "spoke",
                            s * S,
                            ("F#2", "A2", "C3")[j],
                            15,
                            0.96,
                            art="^twist=12>1>0>-.82^gravel=.91>.32>.13>.08",
                        )
                if b == 8:
                    put("drain", 8 * S + 1, "s", 14, 0.98)
                if b in (3, 5):
                    for j, s in enumerate((2, 5)):
                        put("drain", s * S + 1, ("t2", "ft")[j], 7, (0.65, 0.69)[j])
                for s in (0, 4, 8, 12) if b < 8 else (0, 4, 8):
                    put(
                        "cuff",
                        s * S,
                        "k",
                        11,
                        0.41 if b == 7 else 0.95 if s % 8 == 0 else 0.76,
                    )
                # The last repeat climbs out of the bass hole in octaves.
                if b in (5, 7, 8):
                    for j, s in enumerate((0, 3, 6)):
                        root = (ROOT, ROOT, "G1")[j]
                        octv = octave(root)
                        key = octv if b == 7 else root
                        art = "^twist=" + (
                            ".44>0>0>-.17" if j != 2 else "-1.6>.33>0>-.83"
                        )
                        for i, amp in enumerate(("bladeL", "bladeR")):
                            notes = (
                                POWER[key]
                                if b == 8
                                else key
                                if b == 5
                                else key + "," + octave(key)
                            )
                            put(
                                amp,
                                s * S + i,
                                notes,
                                (29 if b == 8 else 15, 10, 11)[j],
                                1,
                                0.87 if b == 5 else 0.15,
                                art + f"^up={(i + j) % 2}",
                            )
                        put(
                            "bellow",
                            s * S,
                            key,
                            (17, 12, 11)[j],
                            0.98,
                            art=art + "^gravel=.31>.99>.41>.23",
                        )
                        if b == 8:
                            put("bootleg", s * S, root, (28, 18, 13)[j], 0.99)
            # A pick, a release and an answer. The right player takes a lower
            # voicing on sustained chords and sometimes catches the last mute late.
            hits = []
            split = {}

            def pick(s, pitch=ROOT, dur=1, kind="palm", v=0.93, hits=hits):
                hits.append((s, pitch, dur, kind, v))

            def siren(shift=0, reverse=False, stretch=1):
                for j, n in enumerate(ANSWER[::-1] if reverse else ANSWER):
                    off = shift + (0, 2, 3, 5)[j] * stretch
                    length = (2, 1, 2, 3)[j] * stretch
                    put(
                        "alarm", off * S, n, length * S - 1, (0.91, 0.76, 0.81, 0.98)[j]
                    )

            def flash(s, n, d, v=0.86, bend="0", put=put):
                put(
                    "hookline",
                    s * S,
                    n,
                    d * S - (3 if d > 1 else 2),
                    v,
                    0.06 if d > 1 else 0.31,
                    f"^up={s % 2}^pull={bend}",
                )

            def cable(s, n, d=1, v=0.91, pm=0.18, slide="0", put=put):
                # A separate DI for the exposed player. Reverse the pick
                # on an odd sixteenth and let the string buzz as it slides.
                put("bypass", s * S, n, d * S - 2, v, pm, f"^up={s % 2}^drop={slide}")

            if opening or hook or ending:
                if ending and last:
                    # No cymbal, verb or synth over the final release.
                    pick(0, ROOT, 2, "palm", 1)
                else:
                    pick(0, ROOT, 2, "palm", 1)
                    pick(3, ROOT, 1, "palm", 0.84)
                    close = part == "hook3"
                    pick(6, "G1", 1 if close and not last else 2, "bite", 0.97)
                    if close and four in (1, 3) and not last:
                        # One last unison on the snare. The answer
                        # waits a sixteenth; don't play through it.
                        pick(8, ROOT, 1, "palm", 1)
                        for j, (s, n) in enumerate(
                            zip((9, 11, 12, 14), ANSWER, strict=True)
                        ):
                            # Saw first, then the GR alone, then one
                            # throws the first two notes to the other.
                            gr = (
                                b == 5
                                or (b in (3, 7) and (j < 2) == (b == 7))
                                or (b == 9 and j >= 2)
                            )
                            put(
                                "lead" if gr else "alarm",
                                s * S,
                                octave(n, -1) if gr else n,
                                (1, 1, 1, 2)[j] * S - 2,
                                (1, 0.81, 1, 0.98)[j],
                            )
                            # Catch only the first note of each pair.
                            # Keep B and F# exposed and off the kick.
                            if j in (0, 2):
                                put("motor", s * S, "C3" if not j else "G2", 9, 1)
                    elif close and four == 0:
                        # Take the exposed cable figure to the other
                        # end of the song. Leave the answer hanging at
                        # G until the low F# on the next downstroke.
                        pick(8, ROOT, 1, "palm", 0.98)
                        pick(10, "C2", 1, "open", 1)
                        pick(12, "B1", 1, "palm", 0.92)
                        for j, (s, n) in enumerate(
                            zip((10, 12, 14), ANSWER[:3], strict=True)
                        ):
                            # The GR finishes the guitar's phrase, then
                            # the guitar finishes the GR's. Both take G.
                            if (
                                (b == 0 and j < 2)
                                or (b == 4 and j == 2)
                                or (b == 8 and j != 1)
                            ):
                                put(
                                    "spike",
                                    s * S,
                                    n,
                                    (11, 11, 14)[j],
                                    0.97,
                                    0.22,
                                    "^up=0^pull=0",
                                )
                            if (
                                (b == 0 and j == 2)
                                or (b == 4 and j < 2)
                                or (b == 8 and j > 0)
                            ):
                                put(
                                    "return",
                                    s * S,
                                    octave(n, -1),
                                    (10, 10, 12)[j],
                                    0.95,
                                )
                    elif four == 0:
                        pick(8, ROOT, 1, "palm", 0.93)
                        pick(9, ROOT, 1, "palm", 0.78)
                        pick(12, "C2", 3, "open", 1)
                    elif four == 1:
                        pick(8, ROOT, 2, "palm", 1)
                        siren(8)
                    elif four == 2:
                        pick(8, "C2", 2, "bite", 1)
                        pick(11, "B1", 2, "bite", 0.87)
                        pick(14, ROOT, 1, "palm", 0.9)
                    elif not last:
                        pick(8, ROOT, 4, "open", 1)
                        siren(8, reverse=part == "hook2")
                    if opening and four == 3:
                        put("coil", 8 * S, "C4", 2 * S, 0.53)
                        # Two low contacts behind the feedback squeal.
                        # The second dives off the note, then dead air.
                        put(
                            "jaw",
                            8 * S,
                            "G1",
                            29,
                            0.91,
                            art="^heat=.17>.53>.98>.12^sag=0>0>-1",
                        )
                        put(
                            "jaw",
                            12 * S,
                            ROOT,
                            23,
                            0.94,
                            art="^heat=.94>.32>.06^sag=1>0>-5>-12",
                        )
                        for i in (8, 12):
                            put("boot", S * i, "k", 10, 0.96)
                            put("ash", S * i, "F#1", 14, 0.89)
            elif chase:
                if b >= 4:
                    # Three bites on A G# E. Let the saw stretch
                    # the last one into a reply, then cut across it
                    # with a double. Third time the boot changes feet.
                    lockjaw = (
                        (
                            (0, "A1", 25),
                            (4, "G#1", 8),
                            (6, "E2", 14),
                            (8, "A1", 22),
                            (11, "G#1", 5),
                            (14, "E2", 14),
                        ),
                        (
                            (0, "C#2", 19),
                            (2, "C#2", 6),
                            (4, "C2", 10),
                            (6, "B1", 12),
                            (9, "A1", 15),
                            (12, "F#1", 8),
                            (14, "F#1", 11),
                        ),
                        (
                            (0, "F#1", 7),
                            (1, "C#2", 19),
                            (4, "C2", 13),
                            (7, "B1", 6),
                            (8, "B1", 12),
                            (10, "A1", 10),
                            (12, "F#1", 6),
                            (13, "F#1", 26),
                        ),
                        ((0, "C2", 15), (4, "B1", 8), (6, "G1", 13)),
                    )[four]
                    for tooth, (slot, pitch, width) in enumerate(lockjaw):
                        if four == 0 and slot == 0:
                            # The last downstroke of the chase is
                            # the cue. Don't answer it until beat two.
                            continue
                        # Lift the right hand only on a long stroke.
                        # Two different releases; the left resonates
                        # under the short sync sweep on the right.
                        width = {
                            (0, 4): 14,
                            (0, 6): 14,
                            (0, 8): 23,
                            (0, 14): 17,
                            (1, 6): 12,
                            (1, 9): 21,
                            (1, 14): 14,
                            (2, 4): 21,
                            (2, 8): 17,
                            (2, 13): 22,
                            (3, 0): 31,
                            (3, 6): 17,
                        }.get((four, slot), width)
                        late_pick = int(slot == 4 and four != 2)
                        down = slot in (0, 8, 12)
                        long = width >= 15
                        slide = ".82>.04>0>-.14>-.55" if long else ".33>.05>-.18"
                        if four == 1 and slot == 9:
                            slide = "7>3.1>0>-.26"
                        if four == 2 and slot == 13:
                            slide = "0>.15>0>-1.9>-3.11"
                        for hand_no, hand_name in enumerate(("shearL", "shearR")):
                            if (four, slot) == (1, 12):
                                continue
                            if (four, slot) in ((0, 11),) and not hand_no:
                                continue
                            if hand_no and (four, slot) in (
                                (1, 2),
                                (2, 0),
                                (2, 7),
                            ):
                                continue
                            put(
                                hand_name,
                                slot * S + hand_no + late_pick,
                                pitch
                                + ","
                                + {
                                    "A1": "E2",
                                    "G#1": "D#2",
                                    "E2": "B2",
                                    "C#2": "G#2",
                                    "C2": "G2",
                                    "B1": "F#2",
                                    "G1": "D2",
                                    "F#1": "C#2",
                                }[pitch]
                                if not hand_no and long
                                else pitch,
                                width - (5 if long else 1) * hand_no,
                                0.99 if down or long else 0.88,
                                0.25 if long else 0.67,
                                art=f"^rakefall={slide}^up={(hand_no + tooth) % 2}",
                            )
                        put(
                            "deadrise",
                            slot * S + late_pick,
                            pitch,
                            min(width, 17),
                            0.97 if down else 0.88,
                            art="^rakefall=.61>0>-.15",
                        )
                        if (four, slot) not in ((0, 4), (1, 0), (1, 12), (3, 0)):
                            put("strut", slot * S, "k", 8, 0.93 if down else 0.82)
                        if (four, slot) == (1, 12):
                            continue
                        if four in (1, 2) or slot >= 8 or slot == 6:
                            sweep = slide
                            if four == 0 and slot == 8:
                                sweep = "0>.06>-.14>-.26>-2>-3.11"
                            if four == 0 and slot == 6:
                                sweep = "12>11.84>4.21>0>-.24"
                            if four == 3:
                                sweep = ".28>0>-2.01>-5"
                            put(
                                "recoilSaw",
                                slot * S + late_pick,
                                octave(pitch, -1)
                                if pitch in ("C#2", "C2", "E2")
                                else pitch,
                                width,
                                0.87 if four != 2 else 0.96,
                                art=f"^rakefall={sweep}^burr="
                                + (
                                    ".11>.31>.97>.74>.31"
                                    if tooth % 2
                                    else ".91>.52>.16"
                                ),
                            )
                # Cut the first gallop in two. The saw throws C# C to
                # the bridge pickup. B A F# back. Trade places in the
                # next bar, then let A G# E interrupt the descent.
                if b < 4:
                    # Wind the pedal up under the descending semitones.
                    # Guitar and saw exchange the two-note question and
                    # the three-note reply. Let the snares cut them off.
                    bowed = b % 2 == 0
                    cross = (
                        ("C#2", "C2", "B1", "A1", "F#1")
                        if b != 2
                        else ("C#2", "C2", "A1", "G#1", "E1")
                    )
                    first = "freight" if bowed else "swarf"
                    second = "swarf" if bowed else "freight"
                    for contact, key, span in (
                        (0, ROOT, 15),
                        (6, ("G1", "C2", "B1", "G1")[b], 17 if b < 2 else 7),
                        (8, cross[2], (24, 21, 25, 19)[b]),
                        (14, cross[4], 14 if b < 3 else 8),
                    ):
                        sweep = (
                            "3.04>.21>0>-.3"
                            if not contact
                            else ".8>0>-.07>-.35"
                            if contact != 8
                            else ".21>0>.11>-.06>-.78>-1.88>-2.04"
                        )
                        if bowed:
                            put(
                                "windlass",
                                contact * S,
                                key,
                                span,
                                0.98,
                                0.13 if span > 18 else 0.69,
                                art=f"^rakefall={sweep}",
                            )
                        else:
                            put(
                                "windlass",
                                contact * S,
                                key,
                                span,
                                0.92,
                                0.37 if span > 18 else 0.86,
                                art=f"^rakefall={sweep}",
                            )
                        put(
                            "coupler",
                            contact * S,
                            key,
                            span,
                            0.92,
                            art=f"^rakefall={sweep}",
                        )
                    for k, (strike, key) in enumerate(
                        zip((2, 5, 8, 11, 14), cross, strict=True)
                    ):
                        voice = first if k < 2 else second
                        slide = "1.55>.08>-.18" if k in (0, 3) else ".13>0>-.16"
                        gate = (15, 8, 19, 4 if b == 1 else 5, 8 if b == 3 else 12)[k]
                        if bowed and k == 1:
                            # The two hands meet at C. Catch the next
                            # downstroke from an octave above the pick.
                            put(
                                "swarf",
                                strike * S,
                                octave(key),
                                8,
                                1.0,
                                art="^rakefall=.72>.06>0>-.09^burr=.31>.97>.72>.23",
                            )
                        # Let the last C sharp fall to C. Put the
                        # saw over the neck pickup one last time at F sharp.
                        if b == 3 and k == 0:
                            slide = "12>11.94>6.03>1>.5>0>-.8"
                        if b == 3 and k == 4:
                            put(
                                "swarf",
                                strike * S,
                                octave(key),
                                8,
                                0.86,
                                art="^rakefall=5.06>1.31>0>-.24^burr=.94>.42>.1",
                            )
                        if voice == "swarf":
                            put(
                                voice,
                                strike * S,
                                octave(key),
                                gate,
                                0.72 if k == 3 else 0.95,
                                art=f"^rakefall={slide}^burr=.27>.94>.51>.12",
                            )
                        else:
                            put(
                                voice,
                                strike * S + 1,
                                key,
                                gate - 1,
                                0.54 if k == 3 else 0.99,
                                0.22 if k == 2 else 0.48,
                                art=f"^rakefall={slide}^up={int(k in (1, 3))}",
                            )
                    for s in (0, 6) if b < 2 else (0, 6, 7):
                        pick(
                            s,
                            ("G1", "C2", "B1", "G1")[four] if s == 6 else ROOT,
                            1,
                            "bite" if s == 6 else "palm",
                            1 if s % 2 == 0 else 0.78,
                        )
                    # Leave two clear to the snare and relay. Don't
                    # double the two notes in flight with a low pick.
                    put("iron", 4 * S, "F#3", 8, 0.74)
                    for j, s in enumerate((2, 5, 8, 11, 14)):
                        n = ("C#5", "C5", "B4", "A4", "F#4")[j]
                        if b == 2 and j >= 2:
                            n = BARK[j - 2]
                        d = (1, 1, 2, 1, 2)[j]
                        if (j < 2) == (b % 2 == 0):
                            put(
                                "alarm",
                                s * S,
                                n,
                                d * S - 3,
                                0.98 if j % 2 == 0 else 0.84,
                            )
                        else:
                            flash(
                                s,
                                n,
                                d,
                                0.96 if j % 2 == 0 else 0.87,
                                "-.7>0>0" if j == 2 else "0",
                            )
                    # Cut the answer on eleven before the snare.
                    # Give the last two replies the same root down low on eight.
                    if b >= 2:
                        pick(8, "A1" if b == 2 else "B1", 2, "bite", 0.97)
                elif four == 0:
                    for j, s in enumerate((0, 4, 6)):
                        pick(s, ("A1", "G#1", "E2")[j], 1, "bite", 1 if not j else 0.93)
                    for j, s in enumerate((8, 11, 14)):
                        put(
                            "arc",
                            s * S,
                            octave(BARK[j], -2),
                            S * (1 if j == 1 else 2) - 3,
                            0.84,
                        )
                elif four == 1:
                    # Send the last two to the saw. Next bar, play
                    # all five down low, three sixteenths apart.
                    for j, s in enumerate((0, 4, 6)):
                        pick(s, ("C#2", "C2", "B1")[j], 1, "bite", 1 if not j else 0.93)
                    put("alarm", 8 * S, "A4", 3 * S - 3, 0.94)
                    put("alarm", 12 * S, "F#4", 2 * S - 3, 0.95)
                elif four == 2:
                    for j, s in enumerate((1, 4, 7, 10, 13)):
                        pick(
                            s,
                            ("C#2", "C2", "B1", "A1", ROOT)[j],
                            (2, 1, 2, 1, 2)[j],
                            "palm" if j == 1 else "bite",
                            0.98 if j % 2 == 0 else 0.87,
                        )
                    # Double only the last three blows with the filter.
                    for j, s in enumerate((7, 10, 13)):
                        put(
                            "arc",
                            s * S,
                            ("B2", "A2", "F#2")[j],
                            S - 4 if j == 1 else 2 * S - 4,
                            0.77 + 0.04 * j,
                        )
                else:
                    for j, s in enumerate((0, 4, 6)):
                        pick(s, ("C2", "B1", "G1")[j], 1, "bite", 1 if not j else 0.93)
                    # Last word, played alone across the bar line into F#.
                    for j, s in enumerate((11, 13, 14)):
                        flash(s, BARK[j], (2, 1, 2)[j], 0.97)
            elif part == "run" and b < 8:
                # Open one slot before the saw. Gallop out of its way
                # in the second half. Count off three notes, two, one,
                # then play all five. Let the last F# hang by itself.
                for j, s in enumerate(
                    (
                        (0, 3, 6, 10, 11, 13),
                        (0, 2, 3, 6, 9, 10, 14),
                        (0, 4, 5, 6, 10, 13, 14),
                        (0, 2, 3, 6, 11),
                    )[four]
                ):
                    if 4 <= b <= 6 and s >= 9:
                        continue
                    key = ("G1", "C2", "B1", "G1")[four] if s == 6 else ROOT
                    pick(
                        s,
                        key,
                        1,
                        "bite" if s == 6 else "palm",
                        1 if s in (0, 4, 6, 10) else 0.79,
                    )
                if 4 <= b <= 6:
                    # Stop the gallop for a half bar. Let the whistle
                    # mark one later step on each pass through the fall.
                    # Last time through, only the heel and bass answer.
                    for step, root in zip((9, 11, 12, 14), ("C2", "B1", "G1", ROOT)):
                        if b == 6:
                            put(
                                "kick", step * S, "k", 9, 1 if step in (9, 14) else 0.84
                            )
                            put("bass", step * S, root, 9, 0.94)
                        else:
                            pick(step, root, 1, "palm", 1 if step in (9, 14) else 0.84)
                if b < 4:
                    for j, s in enumerate((2, 5, 9, 11, 14)[: (3, 2, 1, 5)[four]]):
                        n = ("C#5", "C5", "B4", "A4", "F#4")[j]
                        put(
                            "alarm",
                            s * S,
                            n,
                            (1 if s == 5 else 2) * S - 3,
                            0.95 if j in (0, 2, 4) else 0.8,
                        )
                    if four in (0, 2):
                        put(
                            "arc", 14 * S, "F#2" if four == 0 else "G2", S * 2 - 2, 0.87
                        )
                else:
                    # Turn the first three attacks of the hook into an
                    # ascent against the descending baritone answer.
                    for j, s in enumerate((2, 5, 9, 11, 14)[: (3, 2, 1, 5)[four]]):
                        n = ("F#3", "G3", "C4", "B3", "F#3")[j]
                        flash(
                            s, n, 1 if s == 5 else 2, 0.96 if j in (0, 2, 4) else 0.83
                        )
                    if four == 0:
                        put("alarm", 9 * S, "C5", 2 * S - 4, 0.99)
                    if four == 1:
                        put("alarm", 11 * S, "B4,B5", S - 4, 0.98)
                    if four == 2:
                        put("alarm", 12 * S, "G4,G5", 2 * S - 7, 0.98)
                    if four == 3:
                        put("alarm", 14 * S, "F#4", 2 * S - 2, 0.94)
                # Keep the snare isolated, not on top of the gallop.
                if four == 3:
                    put("iron", 8 * S, "F#3", S, 0.83)
            elif part == "run2" and b < 4:
                # Reverse the countdown just before the fuse. The GR
                # rises out of the first call; the saw follows it down.
                # Give the low strings the falling answer in bar four.
                for s in (
                    (0, 3, 6, 10, 11, 13),
                    (0, 2, 3, 6, 9, 10, 14),
                    (0, 3, 6, 10, 13, 14),
                    (0, 2, 3, 6, 11, 14),
                )[four]:
                    key = {2: "C#2", 6: "G1"}.get(s, ROOT)
                    if four == 3:
                        key = {2: "C#2", 6: "C2", 11: "G1"}.get(s, ROOT)
                    pick(
                        s,
                        key,
                        1,
                        "bite" if s in (6, 11) else "palm",
                        0.98 if s in (0, 6, 11) else 0.81,
                    )
                for j, s in enumerate((2, 5, 9, 11, 14)[: (1, 2, 3, 5)[four]]):
                    n = ("C#4", "C4", "B3", "G3", "F#3")[j]
                    put(
                        "lead" if b < 2 else "alarm",
                        s * S,
                        n if b < 2 else octave(n),
                        (1 if s == 5 else 2) * S - 3,
                        0.95 if j % 2 == 0 else 0.82,
                    )
                if b < 2:
                    # Cut the lift's three-note answer into the gaps.
                    # Next time the low C is already in the call:
                    # pick B and G and keep going to A and F#.
                    if b == 0:
                        for s, n, ticks in ((5, "C5", 5), (7, "B4", 4), (9, "G4", 5)):
                            put("tripwire", s * S, n, ticks, 0.97)
                    else:
                        for s, n in ((7, "B4"), (9, "G4")):
                            put("contact", s * S, n, 5, 0.97)
                    for j, s in enumerate((11, 14)):
                        flash(s, ("A4", "F#4")[j], 2, 0.87)
            elif part == "run2":
                # The three teeth slow down. Pass the alarm hand to
                # hand, down the neck. The cable has to play the tonic.
                for s in (
                    (0, 1, 4, 6, 10, 13),
                    (0, 3, 6, 10, 11, 13),
                    (0, 3, 6, 12),
                    (0, 3, 6),
                )[four]:
                    pitch = ROOT if s < 6 else ("C2", "B1", "G1", "G1")[four]
                    pick(
                        s,
                        pitch,
                        1,
                        "bite" if s == 6 else "palm",
                        0.98 if s in (0, 3, 6) else 0.78,
                    )
            elif verse:
                # Short gallops: let the filter answer the last two hits.
                # The backbeat stays put when the phrase turns around.
                for j, s in enumerate(
                    (
                        (0, 1, 4, 6, 7, 10, 12, 13),
                        (0, 3, 5, 6, 9, 11, 14),
                        (0, 1, 4, 5, 6, 9, 12, 13),
                        (0, 2, 3, 6, 8, 11),
                    )[four]
                ):
                    high = s in (6, 11) and j > 1
                    pitch = ("G1", "C2", "B1", "G1")[four] if high else ROOT
                    pick(
                        s,
                        pitch,
                        1,
                        "bite" if high else "palm",
                        0.97 if s % 4 == 0 or high else 0.8,
                    )
                if four in (0, 2):
                    put("arc", 14 * S, ("C3" if four == 0 else "G2"), 2 * S, 0.94)
            elif build:
                n = ("G1", "A1", "C2", "B1", "G1", "A1", "C2", ROOT)[b]
                # One bar after the cable gives C, C B, C B G, throw
                # the same notes back two octaves up. Don't give away
                # the root. The last C hangs over the band stop.
                echo = b in (2, 4, 6)
                pick(0, n, 2 if echo or last or b < 2 else 6, "open", 1)
                if b < 2:
                    if not b:
                        # Pull the downbeat out of the low tom run.
                        put("riserL", 0, "G1,G2", 19, 1, 0.18, "^drawbar=.37>0>-.09")
                        put(
                            "riserR",
                            1,
                            POWER["G1"],
                            18,
                            0.97,
                            0.15,
                            "^drawbar=.18>0>-.12",
                        )
                        put("column", 0, "G1", 21, 1, art="^drawbar=.57>0>0")
                        put("grain", 0, "G1", 19, 1, art="^knurl=1>.82>.22")
                        put("tread", 0, "k", 10, 1)
                    # Dry echo of the fall. First lead into the snare,
                    # then come out the other side under the bent C.
                    for j, (mark, key) in enumerate(
                        zip(
                            (3, 4, 6) if not b else (10, 11, 12),
                            ("C2", "B1", "G1"),
                            strict=True,
                        )
                    ):
                        gate = ((7, 15, 10), (7, 7, 12))[b][j]
                        for side, amp in enumerate(("riserL", "riserR")):
                            put(
                                amp,
                                mark * S + side,
                                key + "," + octave(key) if not side else POWER[key],
                                gate - side,
                                0.98 - 0.03 * side,
                                (0.76, 0.89, 0.23)[j],
                                "^up="
                                + str((j + side) % 2)
                                + "^drawbar="
                                + (".07>0>0>-.82" if j == 2 else ".47>0>-.14"),
                            )
                        put(
                            "column",
                            mark * S,
                            key,
                            gate,
                            0.99,
                            art="^drawbar=1>.2>0>-.06",
                        )
                        put(
                            "grain",
                            mark * S,
                            octave(key) if not b else key,
                            gate,
                            0.98,
                            art="^knurl=1>.84>.23>.11",
                        )
                if echo:
                    for j, s in enumerate((3, 6, 10)[: b // 2]):
                        put(
                            "catch",
                            s * S,
                            octave(ANSWER[j], -1),
                            (2, 1, 1)[j] * S - 2,
                            (1, 0.88, 0.96)[j],
                        )
                elif last:
                    # Throw the opening 0 3 6 under the bent C.
                    # Get out before its tail; don't fill the stop.
                    pick(3, ROOT, 1, "palm", 0.96)
                    pick(6, "G1", 1, "bite", 1)
                    put("catch", 3 * S, "C4", 6 * S, 0.98)
                if b in (1, 3):
                    # Two short octaves. Unwind the brass an octave
                    # below the siren, then leave a bar for the slide.
                    stairs = {
                        1: ((0, "A1"), (3, "C2")),
                        3: ((0, "B1"), (3, "C2"), (6, "D2")),
                    }[b]
                    for j, (s, key) in enumerate(stairs):
                        span = 16 if not s else 11 if s == 3 else 17
                        for side, amp in enumerate(("riserL", "riserR")):
                            voicing = (
                                key + "," + octave(key) if not side else POWER[key]
                            )
                            put(
                                amp,
                                s * S + side,
                                voicing,
                                span - side,
                                0.99 - 0.03 * side,
                                0.17 if s == 6 else 0.56,
                                "^up="
                                + str((side + j) % 2)
                                + "^drawbar="
                                + (".76>.15>0>-.2" if s else ".26>0>-.1"),
                            )
                        put(
                            "grain", s * S, key, span, 0.92, art="^knurl=.92>.19>.72>.2"
                        )
                        put(
                            "column",
                            s * S,
                            key,
                            span + 2,
                            0.91,
                            art="^drawbar=.88>0>-.06",
                        )
                    for s in (0, 4, 8, 12):
                        put("tread", s * S, "k", 10, 0.91 if s % 8 else 0.99)
                    for s in (3, 6, 11, 14):
                        put(
                            "heelcap",
                            s * S + 1,
                            "ft" if s in (3, 11) else "t1",
                            9,
                            0.83 if s != 6 else 0.68,
                        )
                    if b == 1:
                        put(
                            "pipe",
                            8 * S,
                            "C4",
                            5 * S + 7,
                            0.92,
                            art="^drawbar=.7>0>0>-.78>-1>-1.14>-5^knurl=.84>.31>.73>.24>.65>.14",
                        )
                    else:
                        for s, key in zip(
                            (8, 11, 14), ("D5", "E5", "F#5"), strict=True
                        ):
                            put(
                                "crownpick",
                                s * S,
                                octave(key, -1) + "," + key,
                                18,
                                0.99,
                                0.13,
                                "^drawbar=-.51>0>.09^up=" + str(s % 2),
                            )
                if not last:
                    for s in (8, 11, 14):
                        pick(s, "B1" if b == 1 and s == 11 else ROOT, 1, "palm", 0.87)
                put(
                    "coil",
                    0,
                    octave(n, 2),
                    2 * S if b < 2 else 6 * S if last else 14 * S,
                    0.79,
                )
                if b >= size // 2 and not last:
                    put("alarm", 8 * S, ("B4", "C5", "D5", "E5")[four], 7 * S, 0.72)
                if b in (1, 3, 5):
                    # The high answer is already hiding in the bass:
                    # C, then C B, then C B G. Keep the F# in reserve.
                    for j, s in enumerate((6, 10, 13)[: 1 + b // 2]):
                        cable(s, ("C2", "B1", "G1")[j], 1, 0.95, 0.33)
            elif solo and b < 2:
                # The switch jams. Keep just the first stroke of the
                # motor on the repeat. Hand the GR's four falling notes
                # back to the bass with the same octave dive as the fuse.
                # Low C B G behind the high three. On the repeat
                # drop the motor early and put the MS-20 under the picks.
                for off, tooth in zip((1, 4, 7), ("C2", "B1", "G1"), strict=True):
                    pick(off, tooth, 1, "palm", 0.89 if off != 7 else 0.78)
                    if b:
                        put("arc", off * S, octave(tooth), 5, 0.81)
                for j, off in enumerate((0, 3, 6, 8, 10, 11, 13)):
                    n = ("F#4", "F#4", "G4", "C5", "B4", "G4", "F#4")[j]
                    if b and j >= 3:
                        cable(
                            off,
                            octave(n, -2),
                            (2, 1, 2, 3)[j - 3],
                            0.88,
                            0.14,
                            "0>0>-3>-9>-12" if j == 6 else "0",
                        )
                    else:
                        ticks = 7 if j < 3 else (2, 1, 2, 3)[j - 3] * S - 2
                        # The return amp follows the GR down on a lower
                        # string. Clip the repeat and lean into the G.
                        attack = (1, 0.73, 0.96, 0.88, 0.95, 0.86, 1)[j]
                        bend = (
                            ".64>0>0",
                            "-.19>0",
                            "-1.16>0>0",
                            ".25>0>0",
                            "0",
                            "-.55>0>0",
                            "0>0>-.07>-.38",
                        )[j]
                        put("lead", off * S, n, ticks, attack, art=f"^pinch={bend}")
                        put(
                            "cab",
                            off * S,
                            octave(n, -1),
                            (7, 4, 7, 14, 8, 10, 28)[j],
                            attack,
                            0.6 if j in (1, 4) else 0.12,
                            f"^up={j % 2}^pinch={bend}",
                        )
                if not b:
                    put("ash", 12 * S, "G1", 5, 0.53)
                    put("jaw", 12 * S, "G1", 5, 0.57, art="^heat=.7>.12^sag=0>-1")
                put("motor", 0, "F#2" if b == 0 else "G2", (2 if b else 12) * S, 0.98)
                if b:
                    put("snare", 14 * S, "s", 10, 0.92)
                    put("snare", 15 * S, "s", 10, 0.95)
            elif wide or solo:
                n = OPEN[four]
                lift = wide and part == "sky2" and 4 <= b < 8
                fork = (
                    wide
                    and four == 3
                    and b in (3, 11)
                    and not (part == "sky2" and b == 11)
                )
                if part == "sky" and b == 0:
                    # Let the first chord roar. Choke the second with
                    # both hands and leave the last three kicks to bass.
                    pick(0, ROOT, 6, "open", 1)
                    pick(7, ROOT, 1, "palm", 0.86)
                    pick(8, ROOT, 3, "open", 0.99)
                    for slot, tooth in ((11, ROOT), (12, ROOT), (14, "G1")):
                        put("bass", slot * S, tooth, 8 if slot == 11 else 13, 1)
                        put("kick", slot * S, "k", 9, 0.91 if slot == 11 else 1)
                elif part == "sky" and b == 1:
                    # Take the alarm's four pitches down three octaves.
                    # Rush the three short picks and land the low
                    # F# with the snare, then lift before the A.
                    pick(0, n, 3, "open", 1)
                    pick(3, ROOT, 1, "palm", 0.91)
                    pick(6, "G1", 1, "bite", 1)
                    for slot, tooth in zip((8, 9, 10), ("C2", "B1", "G1"), strict=True):
                        pick(
                            slot,
                            tooth,
                            1,
                            "bite" if slot == 10 else "palm",
                            0.83 if slot == 9 else 1,
                        )
                    pick(12, ROOT, 3, "open", 1)
                elif fork:
                    # The saw holds F#. Take the open E off at the
                    # second beat and send a narrow interval down the
                    # two cabinets. The bass holds the floor under it.
                    pick(0, n, 3, "open", 1)
                    for j, s in enumerate((4, 6, 8, 10, 12)):
                        if b == 3 and j > 2:
                            break
                        split[s] = FORK[j]
                        pick(
                            s,
                            ("E2", "E2", "B1", "A1", "F#1")[j],
                            3 if j == 4 else 1 if j in (1, 3) else 2,
                            "bite" if j not in (1, 3) else "palm",
                            1 if not j % 2 else 0.85,
                        )
                    if b == 3:
                        pick(12, ROOT, 2, "palm", 0.96)
                elif part == "sky" and 4 <= b <= 10:
                    # Answer the upward pick with a dyad, not another
                    # whole bar of the same chord. Leave A G# E alone.
                    pick(0, n, 6 if b == 4 else 2, "open", 1)
                    if b < 8:
                        for s in (
                            (6, 7, 14, 15),
                            (5, 6, 9, 10),
                            (3, 4, 13, 14),
                            (5, 6),
                        )[four]:
                            pick(
                                s,
                                n if s < 8 else ROOT,
                                1,
                                "palm" if s % 2 else "bite",
                                0.88 if s % 2 else 0.99,
                            )
                    else:
                        pick(3, n, 1, "palm", 0.93)
                        pick(6, "G1", 1, "bite", 0.95)
                        if b != 10:
                            pick(8, "C2", 1, "bite", 1)
                            pick(10, "B1", 1, "palm", 0.83)
                            pick(11, "G1", 1, "palm", 0.92)
                            pick(13, ROOT, 2, "open", 0.98)
                elif part == "sky2" and b in (7, 8):
                    # Let the high string keep climbing. The low hand cuts
                    # the E in half and throws the opening double back.
                    if b == 7:
                        pick(0, n, 2, "open", 1)
                        pick(2, n, 2, "bite", 0.96)
                        pick(5, n, 1, "palm", 0.84)
                        pick(8, ROOT, 2, "palm", 1)
                        pick(11, ROOT, 1, "palm", 0.92)
                        pick(14, "G1", 1, "bite", 0.97)
                    else:
                        pick(0, ROOT, 2, "open", 1)
                        pick(3, ROOT, 1, "palm", 0.94)
                        pick(6, "G1", 1, "bite", 0.98)
                        pick(8, ROOT, 3, "open", 1)
                elif lift:
                    # Turn the chug inside out. On the first two bars leave
                    # the downbeat to the saw, playing only the off-beats.
                    if b >= 6:
                        pick(0, n, 2, "open", 1)
                    for s in (2, 5, 8, 11):
                        pick(
                            s,
                            n,
                            2,
                            "bite" if s in (2, 8) else "palm",
                            0.96 if s % 2 == 0 else 0.8,
                        )
                else:
                    pick(0, n, 6, "open", 1)
                    pick(7, n, 1, "palm", 0.86)
                    pick(8, n, 4, "open", 0.95)
                if (
                    four != 3
                    and not lift
                    and not (part == "sky" and (b < 2 or 4 <= b <= 10))
                ):
                    pick(12, ROOT, 1, "palm", 0.9)
                    pick(14, "G1", 1, "bite", 0.84)
                if solo:
                    # Stretched backwards answer against a high guitar run.
                    if four in (1, 3):
                        siren(0, True, 2)
                    for j, off in enumerate((0, 3, 4, 6, 7, 9, 12)):
                        pitch = ("F#4", "A4", "B4", "C5", "B4", "E5", "F#5")[
                            (j + four) % 7
                        ]
                        put(
                            "lead",
                            off * S,
                            pitch,
                            (3, 1, 2, 1, 2, 3, 4)[j] * S - 1,
                            0.94 if not j % 3 else 0.73,
                        )
                else:
                    answer = 4 <= b < 8
                    together = part == "sky2" and b >= 8
                    for off, pitch, length in CROWN[four]:
                        if (answer and off) or (part == "sky" and not b and off == 11):
                            continue
                        put(
                            "alarm",
                            off * S,
                            pitch,
                            (min(length, 4) if answer else length) * S - 2,
                            0.89,
                        )
                    if answer or together:
                        for j, (s, p, d) in enumerate(SPARK[four]):
                            if together and j == 0:
                                continue
                            if lift:
                                put("lead", s * S, octave(p, -1), d * S - 2, 0.92)
                            else:
                                flash(
                                    s,
                                    p,
                                    d,
                                    0.9 if d >= 3 else 0.81,
                                    "-2>-.7>0>0" if d >= 4 else "0",
                                )
                    elif b >= 8:
                        for s in (0, 3, 6):
                            put(
                                "lead",
                                s * S,
                                "G4" if s == 6 else "F#4",
                                2 * S - 2,
                                0.76,
                            )
                    if not (answer or together):
                        hold = (
                            (10, 4)[b] if part == "sky" and b < 2 else 3 if fork else 14
                        )
                        put("coil", 0, octave(n, 2), hold * S, 0.64)
            elif dark:
                # Two bars with the converter out: pick the whole switch
                # on one bass. First the low answer; then drop an octave
                # through the last note. Bring the filter back in its place.
                if b < 4:
                    for j, s in enumerate((0, 3, 6)):
                        cable(
                            s,
                            (ROOT, ROOT, "G1")[j],
                            (2, 1, 2)[j],
                            (1, 0.83, 0.98)[j],
                            (0.73, 0.94, 0.11)[j],
                        )
                    if b in (0, 2):
                        # Leave beat three empty. On the and, give the
                        # last hook away on one cable. The next F# is
                        # both the answer and the first pick of the bar.
                        for j, s in enumerate((10, 12, 14)):
                            n = ("C2", "B1", "G1")[j]
                            if b == 0:
                                cable(s, n, 1.67, (1, 0.96, 0.99)[j], 0.16)
                            else:
                                # Let the filter shut before B; leave a
                                # longer gap before the naked bass comes back.
                                put(
                                    "arc",
                                    s * S,
                                    octave(n),
                                    (10, 16, 13)[j],
                                    (0.84, 0.91, 0.9)[j],
                                )
                        continue
                    if b == 1:
                        for j, s in enumerate((8, 10, 11, 13)):
                            n = ("C2", "B1", "G1", ROOT)[j]
                            cable(
                                s,
                                octave(n),
                                (2, 1, 2, 3)[j],
                                0.93 if j != 1 else 0.79,
                                0.13 if j != 1 else 0.67,
                                "0>0>-3>-9>-12" if j == 3 else "0",
                            )
                        continue
                    for j, s in enumerate((8, 10, 11, 13)):
                        put(
                            "arc",
                            s * S,
                            ("C3", "B2", "G2", "F#2")[j],
                            (2, 1, 2, 3)[j] * S - 2,
                            0.74 + 0.07 * (b - 2),
                        )
                    if b == 3:
                        # Count the second half back in. Leave the first
                        # two beats of the bar to the dry pick and anvil.
                        for j, s in enumerate((8, 10, 12, 14)):
                            put("clock", s * S, "h", 9, 0.39 + 0.10 * j)
                else:
                    for j, s in enumerate((0, 3, 6)):
                        if last and j:
                            break
                        put(
                            "arc",
                            s * S,
                            ("F#2", "F#2", "G2")[j],
                            (2 if j != 1 else 1) * S,
                            0.48 + 0.056 * b,
                        )
                    if last:
                        put("alarm", 7 * S, "C5", S, 0.93)
                    else:
                        # Return the three missing picks one at a time.
                        for s in (8, 11, 14)[: four + 1]:
                            pick(s, ROOT, 1, "palm", 0.83)
                        for j, s in enumerate((11, 13, 14)):
                            if b == 4:
                                flash(s, BARK[j], (2, 1, 2)[j], 0.85)
                            elif b == 5 and j > 0:
                                put(
                                    "lead",
                                    s * S,
                                    octave(BARK[j], -1),
                                    (1 if j == 1 else 2) * S - 2,
                                    0.86,
                                )
            elif pit:
                # Seven sixteenths into four quarters. At each seventh bar
                # the floor and the band meet again. Two bars to throw the switch.
                if b < size - 2:
                    for s in range(16):
                        turn, phase = divmod(b * 16 + s, 7)
                        if phase == 0:
                            pick(s, ROOT, min(3, 16 - s), "bite", 1)
                        if phase == 4:
                            pick(s, "C2" if turn % 4 == 3 else "G1", 1, "palm", 0.91)
                        if phase == 5 and b >= 7:
                            # The extra stroke is a ghost, not the accent.
                            pick(s, ROOT, 1, "palm", 0.65)
                    if 4 <= b <= 6:
                        # One crack by itself. Climb in pairs behind the
                        # kick on phases zero and four of the seven.
                        # Drop back through the fifth to the pedal.
                        steps = (
                            (
                                (3, "G1", 1.44),
                                (6, ROOT, 1.02),
                                (10, "G1", 0.92),
                                (11, ROOT, 1.33),
                                (13, ROOT, 0.89),
                                (14, "G1", 1.45),
                            ),
                            (
                                (1, "G1", 0.91),
                                (2, "A1", 1.46),
                                (4, "A1", 0.93),
                                (5, "B1", 1.83),
                                (8, "B1", 0.87),
                                (9, "C2", 1.38),
                                (11, "C2", 0.9),
                                (12, "C#2", 2.19),
                                (15, "E2", 0.94),
                            ),
                            ((2, "F#2", 1.73), (4, "C#2", 1.58), (6, ROOT, 0.91)),
                        )[b - 4]
                        for j, (s, key, span) in enumerate(steps):
                            bright = span > 1.31
                            curve = (
                                (".87>.09>0>-.21>-.72" if bright else ".18>0>-.26")
                                if b < 6
                                else (
                                    "-1.55>-.19>.08>0>-.23" if not j else ".38>0>-.63"
                                )
                            )
                            for side, name in enumerate(("sevenL", "sevenR")):
                                lag = side * (2 if bright else 1)
                                fifth = {
                                    "F#1": "C#2",
                                    "G1": "D2",
                                    "A1": "E2",
                                    "B1": "F#2",
                                    "C2": "G2",
                                    "C#2": "G#2",
                                    "F#2": "C#3",
                                }
                                sound = (
                                    key + "," + (octave(key) if side else fifth[key])
                                    if bright
                                    else key
                                )
                                put(
                                    name,
                                    s * S + lag,
                                    sound,
                                    round(span * S) - 2 - lag,
                                    0.99 - 0.04 * side if bright else 0.9 - 0.03 * side,
                                    0.19 if bright else 0.86,
                                    f"^up={(j + side) % 2}^ratchet={curve}",
                                )
                            put(
                                "copper",
                                s * S,
                                key,
                                round(span * S) - 2,
                                0.92,
                                art=f"^ratchet={curve}^hinge="
                                + (".09>.48>.91>.53" if bright else ".94>.42>.1"),
                            )
                            if bright:
                                if b == 5 and s == 12:
                                    put("smelt", s * S, "C#1", 2 * S - 2, 1)
                                put(
                                    "knuckle",
                                    s * S + 2,
                                    octave(key),
                                    round(span * S) - 5,
                                    0.91,
                                    0.23,
                                    "^up=1^ratchet=-.8>0>.11>-.24",
                                )
                                put(
                                    "latch",
                                    s * S + 1,
                                    octave(key, 2),
                                    round(span * S) - 4,
                                    0.84,
                                    art="^hinge=.89>.72>.11^ratchet=.3>0>-.33",
                                )
                            else:
                                put(
                                    "smelt",
                                    s * S,
                                    key if key[-1] == "1" else octave(key, -1),
                                    round(span * S) - 1,
                                    0.98,
                                )
                        for s in range(16):
                            if (b * 16 + s) % 7 in (0, 4) and (b < 6 or s < 8):
                                put("padlock", s * S, "k", S - 2, 0.94)
                        put("hammer", 8 * S + 1, "s", S * 2 - 2, 0.99)
                    if 7 <= b <= 13:
                        # The foot keeps counting seven; the GR insists
                        # on the bar line. High strings answer on the back
                        # half. Pass the last word to the original saw.
                        if b % 2:
                            for j, s in enumerate((0, 3, 6)):
                                p = (
                                    ("F#4", "F#4", "G4")[j]
                                    if b < 11
                                    else ("A4", "G#4", "E4")[j]
                                )
                                put(
                                    "lead",
                                    s * S,
                                    p,
                                    (2, 1, 2)[j] * S - 2,
                                    0.91 if j != 1 else 0.74,
                                )
                        elif b < 10:
                            for j, s in enumerate((8, 10, 11, 13)):
                                flash(
                                    s,
                                    octave(ANSWER[j]),
                                    (2, 1, 2, 3)[j],
                                    0.93 if j in (0, 3) else 0.76,
                                )
                        elif b == 12:
                            for j, s in enumerate((11, 13, 14)):
                                flash(s, BARK[j], (2, 1, 2)[j], 0.9)
                    if b in (3, 6, 10, 13):
                        siren(8)

                elif not last:
                    for j, n in enumerate(("C2", "B1", "G1", ROOT)):
                        pick(j * 4, n, 3, "open", 1)
                else:
                    pick(0, ROOT, 3, "bite", 1)
            if part == "run":
                # Finish the high countdown at the nut. Keep the
                # original two, one, two spaces of the four-note siren.
                # On the third answer only the bass crosses the snare.
                if b in (3, 4, 5, 6):
                    bare = b == 6
                    for j, s in enumerate((9, 11, 12, 14)):
                        n = (
                            ("B1", "A1", "G1", ROOT)[j]
                            if b == 3
                            else octave(ANSWER[j], -3)
                        )
                        long = j in (0, 3)
                        length = (21, 9, 17, 21)[j] if not bare else (19, 9, 15, 18)[j]
                        if b in (4, 5):
                            # Choke the first two notes. Let the last low
                            # fifth stay open until just before the downbeat.
                            length = (14, 7, 16, 19)[j]
                        fall = (
                            ".46>.14>0>-.09",
                            "-.08>0",
                            ".65>0>-.25",
                            ".41>0>-.18>-.41",
                        )[j]
                        if not bare:
                            for side, name in enumerate(("nutL", "nutR")):
                                chord = (
                                    (POWER[n] if side == 0 else n + "," + octave(n))
                                    if long and (b == 5 or (b == 4 and j == 3))
                                    else n
                                )
                                put(
                                    name,
                                    s * S + side,
                                    chord,
                                    length - side,
                                    (0.99, 0.82, 0.94, 1)[j] - 0.044 * side,
                                    0.13 if long else 0.82,
                                    f"^gripturn={fall}^up={(j + side) % 2}",
                                )
                            put(
                                "gnash",
                                s * S,
                                n,
                                length - 1,
                                0.97 if long else 0.88,
                                art=f"^gripturn={fall}^wick="
                                + (".17>.41>.96>.62>.18" if long else ".98>.26>.12"),
                            )
                            if b == 5 or j in (0, 3):
                                put(
                                    "glow",
                                    s * S + 2,
                                    octave(n, 2 if b == 5 else 1),
                                    length - 4,
                                    0.87,
                                    art=f"^gripturn={fall}^wick=.32>.94>.47>.08",
                                )
                        put(
                            "buckle",
                            s * S,
                            n,
                            length if bare else min(length, 15),
                            1 if bare else 0.85,
                            art="^gripturn="
                            + ("1.5>.24>0>-.11>-.33" if bare and not j else fall),
                        )
                        put(
                            "pluck",
                            s * S + 1,
                            n,
                            length - 3 if bare else 6,
                            0.99 if bare else 0.68,
                            art=f"^gripturn={fall}^wick=.91>.37>.14",
                        )
                        if not bare or j in (0, 3):
                            put("hilt", s * S, "k", 9, 0.96 if long else 0.76)
                    put("plate", 8 * S + 1, "s", 18, 0.97)
                # The bow of the melody reverses: an ascent from the
                # switch to the tritone, then the semitone lets go.
                # Sing it in the gaps, then stretch it over four bars.
                call = (
                    ((0, "F#2", 4), (6, "G2", 2), (10, "C3", 5)),
                    ((0, "B2", 4), (6, "C3", 2), (9, "B2", 6)),
                    ((0, "F#2", 4), (4, "G2", 4), (9, "C3", 6)),
                    ((0, "B2", 7),),
                    ((0, "C3", 4), (6, "B2", 2), (11, "G2", 5)),
                    ((0, "F#2", 6), (9, "G2", 6)),
                    ((0, "B2", 3), (3, "C3", 5), (9, "C#3", 7)),
                    ((0, "C3", 6), (6, "B2", 2)),
                    ((0, "F#3", 7), (9, "G3", 7)),
                    ((0, "C4", 8), (9, "B3", 6)),
                    ((0, "G3", 5), (6, "F#3", 2), (9, "C4", 5)),
                    ((0, "B3", 3), (3, "G3", 3), (6, "F#3", 2)),
                )[b]
                for j, (s, key, span) in enumerate(call):
                    if 4 <= b <= 6 and s >= 9:
                        continue
                    # Start each new string just shy of pitch. Let the
                    # long notes rock up, the short ones snap back.
                    lift = key.startswith(("G", "C")) and span >= 4
                    tilt = "-.84>-.22>0>.06>0>.14>0" if lift else ".56>0>-.11>0>-.2"
                    for side, name in enumerate(("bowL", "bowR")):
                        lag = side * (2 if span >= 4 else 1)
                        note = key if not side else octave(key, -1)
                        if not side and b < 4 and j == 0:
                            note = key + "," + octave(key)
                        put(
                            name,
                            s * S + lag,
                            note,
                            span * S - 3 - lag - side,
                            0.97 - 0.05 * side,
                            0.035 if span > 2 else 0.39,
                            "^lean=" + tilt,
                        )
                    if (b < 8 and (j == 0 or four == 2)) or (b >= 8 and j % 2 == 0):
                        put(
                            "turbine",
                            s * S,
                            key,
                            span * S - 4,
                            0.84,
                            art=f"^lean={tilt}^drive="
                            + (".12>.25>.93>.65>.27" if lift else ".92>.31>.07>.29"),
                        )
                # Leave the snare alone on three. The low machine
                # runs on between the jabs, answering the two picks
                # on long-short-short. Give the last half to the kit.
                for j, s in enumerate((0, 2, 3, 6, 9, 10, 12, 14)):
                    if (last or four == 3) and s >= 8:
                        break
                    if 4 <= b <= 6 and s >= 9:
                        if s == 12:
                            put("hoof", s * S, "k", 9, 0.95)
                        continue
                    base = ("G1", "C2", "B1", "G1")[four] if s == 6 else ROOT
                    # The second note of each short call is on five:
                    # stop the downstroke on four, not under the call.
                    span = (
                        17,
                        8,
                        10 if b < 8 and four != 2 else 24,
                        17,
                        8,
                        16,
                        15,
                        13,
                    )[j]
                    put(
                        "ram",
                        s * S,
                        base,
                        span,
                        0.98 if j in (0, 3, 6) else 0.73,
                        art="^sag=.57>0>-.22^heat="
                        + (".31>.94>.28" if j in (2, 5) else ".97>.19>.08"),
                    )
                    if j in (0, 2, 3, 5, 6):
                        for side, name in enumerate(("pawL", "pawR")):
                            grip = (0.63, 0.94, 0.36, 0.15)[(j + side + b) % 4]
                            put(
                                name,
                                s * S + side,
                                base,
                                span - 2 - side,
                                0.91 if not j else 0.85,
                                grip,
                                f"^lean=.43>0>-.12^up={j % 2}",
                            )
                    if j in (0, 3, 6):
                        put("hoof", s * S, "k", 9, 0.95)
                if not last:
                    # Let the snare ring, then catch the last two
                    # guitar strokes with the floor tom and kick.
                    if four in (1, 3):
                        for j, s in enumerate((10, 13, 14) if four == 3 else (11, 14)):
                            put(
                                "hide",
                                s * S,
                                ("t2", "ft", "ft2")[j],
                                10,
                                0.91 + 0.04 * j,
                            )
                    if four == 3:
                        put("hoof", 12 * S, "k", 10, 0.97)
                else:
                    for j, s in enumerate((8, 10, 11, 13, 14, 15)):
                        put(
                            "hide",
                            s * S,
                            ("t1", "t2", "t2", "ft", "ft", "ft2")[j],
                            11,
                            0.84 + 0.03 * j,
                        )
                    hits[:] = [h for h in hits if h[0] < 8]
                put("head", 8 * S + 1, "s", 21, 0.94)
            if part == "run2" and b >= 2:
                # From three stings into the long bends. The low fifth
                # opens into an octave when the saw catches up with it.
                replies = (
                    ((0, "C#2", 2), (6, "C2", 2), (11, "B1", 3)),
                    ((0, "B1", 2), (6, "G1", 2), (12, "F#1", 2)),
                    ((0, "C#2", 4), (6, "C2", 2), (9, "C2", 5)),
                    ((0, "C2", 3), (3, "B1", 4), (9, "B1", 5)),
                    ((0, "B1", 5), (6, "G1", 2), (9, "G1", 6)),
                    ((0, "G1", 4), (6, "G1", 2)),
                )[b - 2]
                for j, (s, key, span) in enumerate(replies):
                    palm = 0.46 if b < 4 else 0.18 if span == 2 else 0.035
                    bend = (
                        ".41>0>-.19"
                        if span <= 2
                        else ("1.21>.15>0>0>-.13" if j == 0 else ".2>0>0>-.11>-.36")
                    )
                    if b == 7 and s == 6:
                        bend = "0>-.03>-.47>-.98"
                    w = span * S - 4
                    shape = POWER[key].split(",")
                    for hand, name in enumerate(("fallL", "fallR")):
                        chord = key + "," + (shape[1 + hand] if span > 2 else shape[1])
                        put(
                            name,
                            s * S + hand,
                            chord,
                            w - hand,
                            0.97 - 0.034 * hand,
                            palm,
                            art=f"^slope={bend}",
                        )
                    put(
                        "sinker",
                        s * S,
                        key,
                        w,
                        0.98,
                        art=f"^slope={bend}^teeth=.81>.39>.92>.17"
                        if j
                        else f"^slope={bend}^teeth=.16>.82>.41>.14",
                    )
                    if b > 3:
                        put(
                            "blade",
                            s * S,
                            octave(key, 2),
                            w,
                            0.94,
                            art=f"^slope={bend}^flare=.21>.93>.67>.43>.18",
                        )
                        if s == 9 and b != 5:
                            put(
                                "skid",
                                s * S + 2,
                                octave(key, 3),
                                w - 3,
                                0.95,
                                0.07,
                                art="^slope=1.92>.61>0>0>-.21",
                            )
                if b == 5:
                    # Leave a notch in the octave. Let the old alarm
                    # pull across it before both strings sink into G.
                    for k, s in enumerate((7, 9, 12)):
                        put(
                            "lead",
                            s * S,
                            octave(BARK[k], -1),
                            8 if k == 0 else 19,
                            0.97,
                        )
                for s in (0, 3, 6):
                    put("lug", s * S, "k", 9, 0.99 if s != 3 else 0.85)
                for s in (0, 4, 8, 12):
                    if last and s >= 8:
                        break
                    put(
                        "idler",
                        s * S,
                        ROOT if s != 12 else replies[-1][1],
                        5 if b < 4 and s in (4, 8) else 12,
                        0.76 if s % 8 else 0.9,
                        art="^slump=.76>0>-.09",
                    )
                put("skin", 8 * S + 1, "s", 17, 0.98)
                if b == 7:
                    put("catchlow", 10 * S, "G1", 3 * S, 0.93, art="^slump=.18>0>-.21")
            if (part == "sky" and 4 <= b <= 10) or (part == "hook2" and 4 <= b <= 6):
                # Start the fall in two-note bursts, then stretch the
                # same four pitches right across the stereo pair.
                if hook:
                    shape = (
                        ((10, "C2", 12), (13, "B1", 15)),
                        ((9, "G1", 7), (12, ROOT, 10)),
                        ((10, "G1", 9), (13, ROOT, 11)),
                    )[b - 4]
                elif b < 8:
                    notes = (
                        ("C2", "B1", "G1", ROOT),
                        ("C2", "B1", "G1", ROOT),
                        ("C2", "B1", "G1", ROOT),
                        ("G1", ROOT),
                    )[four]
                    shape = tuple(
                        (s, key, 8 if j % 2 == 0 else 10)
                        for j, (s, key) in enumerate(
                            zip(
                                ((6, 7, 14, 15), (5, 6, 9, 10), (3, 4, 13, 14), (5, 6))[
                                    four
                                ],
                                notes,
                                strict=True,
                            )
                        )
                    )
                else:
                    shape = ((0, OPEN[four], 25), (3, OPEN[four], 8), (6, "G1", 11))
                    if b < 10:
                        shape += (
                            (8, "C2", 18),
                            (10, "B1", 9),
                            (11, "G1", 7),
                            (13, ROOT, 27),
                        )
                if not hook and b == 4:
                    # Let the first fifth ring through both scratches.
                    # Release it where the high F# starts.
                    for side, name in enumerate(("skyL", "skyR")):
                        put(
                            name,
                            side * 2,
                            "F#1," + ("F#2" if side else "C#2"),
                            68 - side * 2,
                            0.98,
                            0.06,
                            "^lean=.6>.05>0>-.11",
                        )
                    put(
                        "brass",
                        0,
                        "F#2,C#3",
                        101,
                        0.89,
                        art="^flare=.88>.43>.28>.13^lean=.29>0>0>-.12",
                    )
                for j, (s, key, span) in enumerate(shape):
                    liftpick = j % 2 if b != 9 else 1 - j % 2
                    curve = (
                        ".97>.14>0>-.13>-.37"
                        if span > 12
                        else ".19>0>-.12"
                        if liftpick
                        else ".69>.04>0"
                    )
                    _, fifth, high = POWER[key].split(",")
                    for side, name in enumerate(("skyL", "skyR")):
                        lag = side * (2 if span > 15 else 1)
                        pitch = (
                            (high if side and span == 10 and not hook else key)
                            if span < 11
                            else key + "," + (high if side else fifth)
                        )
                        put(
                            name,
                            s * S + lag,
                            pitch,
                            span - lag,
                            0.98 - 0.04 * side
                            if span >= 11 or not liftpick
                            else 0.87 - 0.03 * side,
                            0.1 if span > 15 else 0.38 if span > 9 else 0.92,
                            f"^up={(liftpick + side) % 2}^lean={curve}",
                        )
                    put(
                        "screw",
                        s * S,
                        key,
                        span,
                        0.9,
                        art=f"^lean={curve}^thread="
                        + (".16>.95>.54>.14" if span > 11 else ".96>.51>.07"),
                    )
                    put(
                        "staple",
                        s * S,
                        "k",
                        min(9, span),
                        0.94 if not liftpick else 0.74,
                    )
                    if (not hook and b in (8, 9) and s >= 8) or hook:
                        top = octave(key, 2 if not hook else 3)
                        put(
                            "reach",
                            s * S + 1,
                            top,
                            span - 1,
                            0.94,
                            0.11 if span > 12 else 0.41,
                            "^lean=-.73>0>.08>-.14",
                        )
                        if not hook:
                            put(
                                "brass",
                                s * S,
                                octave(key, 2),
                                span,
                                0.91,
                                art="^flare=.07>.59>1>.16^lean=.22>0>-.13",
                            )
                if not hook:
                    if b == 10:
                        put(
                            "reach",
                            8 * S,
                            "E5",
                            83,
                            0.96,
                            0.02,
                            "^lean=-2>-.56>0>.07>-.03>.09>0>-.21",
                        )
                    for s in (0, 4, 8, 12):
                        if b == 10 and s >= 8:
                            continue
                        if b == 7 and s >= 8:
                            break
                        put(
                            "anchor",
                            s * S,
                            OPEN[four]
                            if s < 8 or b < 8
                            else ("C2" if s == 8 else ROOT),
                            14,
                            0.9,
                            art="^flop=.61>0>-.11",
                        )
                        if s in (4, 12):
                            put("bloom", s * S + 1, "s", 18, 0.97)
            # Two time scales on the main switch: the low note falls
            # as the pick opens into the third stab. In the pit let
            # that movement run to seven against the kit’s four.
            heavy = opening or hook or verse or pit or solo or wide or chase
            if pit and b >= 14:
                heavy = False
            if pit and b in (2, 9):
                # A single long fifth across the bar line at each turn.
                # Stop before the saw picks up the descending four.
                for name, voicing, lag in (
                    ("holdL", "F#1,C#2", 0),
                    ("holdR", "F#1,F#2", 2),
                ):
                    lanes[name].append(
                        (
                            start + S * 10 + lag,
                            voicing,
                            S * 11 - 2 - lag,
                            0.98,
                            0.09,
                            "^bend=.8>0>0>0>-.61",
                        )
                    )
            for j, (s, n, dur, kind, v) in enumerate(hits):
                free = kind == "open"
                pm = {"palm": 0.95, "bite": 0.58, "open": 0}[kind]
                note = POWER[n] if free else n
                length = dur * S - (1 if free else 3)
                # Leave a full sixteenth plus the release before each
                # new group of seven. The snare still strikes beat three.
                ghost = pit and 7 <= b < 14 and (b * 16 + s) % 7 == 5
                if ghost or (part == "sky" and b == 1 and s in (8, 9)):
                    length = 6
                if solo and b < 2:
                    length = 4 if s == 7 else 7
                other = ",".join(note.split(",")[:2]) if free else n
                if s in split:
                    note, other = split[s]
                    if s == 4:
                        length = S + 3
                    pm = 0.15 if dur > 1 else 0.61
                if heavy:
                    thumb = opening or hook
                    live = not (solo and b < 2)
                    expose = thumb and s in (0, 3, 6)
                    snap = expose and s == 3
                    if expose:
                        pm = {
                            0: (0.44, 0.68, 0.83, 0.39)[four],
                            3: 0.98,
                            6: (0.13, 0.27, 0.32, 0.11)[four],
                        }[s]
                        length = min(
                            length,
                            6 if snap else 16 if s == 6 and four == 1 else length,
                        )
                    if live and s not in split and not ghost:
                        # Don’t double every note. Make the rests match
                        # the hand: tight, open and quick choking strokes.
                        finger = snap or (not thumb and not free and dur == 1)
                        if expose or length >= 11 or (pit and (b * 16 + s) % 7 == 0):
                            w = min(length, 17 if solo else 32)
                            sag = (
                                (".88>0>-.12" if not s else ".12>0>0")
                                if not free
                                else "1.1>0>0>-.07"
                            )
                            pull = (
                                ".19>.66>1>.72>.16"
                                if s in (0, 6) and not finger
                                else ".98>.62>.13"
                            )
                            # Leave the flanged pedal on the old chord.
                            # Only the picks fall through C B G F sharp.
                            if part == "sky" and b < 2 and s:
                                put(
                                    "jaw",
                                    8 * S,
                                    OPEN[b],
                                    w,
                                    0.95,
                                    art=f"^heat={pull}^sag={sag}",
                                )
                            else:
                                put(
                                    "jaw", s * S, n, w, v, art=f"^heat={pull}^sag={sag}"
                                )
                            put("ash", s * S, n, w, v * 0.96)
                            # The left cab catches the attack. Slip the
                            # right one a few ticks on the long blows.
                            for side, name in enumerate(("ironL", "ironR")):
                                lag = side * (2 if w >= 15 else 1)
                                push = (
                                    0.85
                                    if finger
                                    else 0.04
                                    if free
                                    else (0.24, 0.41, 0.58, 0.19)[(j + four + side) % 4]
                                )
                                stack = POWER[n].split(",")
                                chord = (
                                    stack[0] + "," + stack[1 + side] if w >= 14 else n
                                )
                                put(
                                    name,
                                    s * S + lag,
                                    chord,
                                    w - lag,
                                    v - 0.05 * side,
                                    push,
                                    f"^up={(j + side) % 2}^sag={sag}",
                                )
                        if (
                            expose
                            or (pit and (b * 16 + s) % 7 == 0)
                            or (s == 0 and free)
                        ):
                            put(
                                "grit",
                                s * S,
                                n,
                                min(8, length),
                                0.76 if snap else 0.97,
                                art="^grip=1>.12>.02"
                                if s != 6
                                else "^grip=.87>.41>.08",
                            )
                            if length >= 13 and not (solo and b >= 2):
                                put(
                                    "release",
                                    s * S
                                    + (
                                        6 * S - 1
                                        if part == "sky2" and b == 8
                                        else length
                                    )
                                    - 5,
                                    n,
                                    5,
                                    0.72 if s == 0 else 0.88,
                                    art="^grip=.1>1>.37",
                                )
                    if (live and not ghost and (s % 2 == 0 or pit or thumb)) or (
                        not live and s in (1, 4, 7)
                    ):
                        put(
                            "boot",
                            s * S,
                            "k",
                            min(8, length),
                            (0.91 if live else 0.58) * v,
                        )
                put("left", s * S, note, length, v, pm)
                put(
                    "right", s * S, other, length if free else length - 1, v - 0.026, pm
                )
                put("bass", s * S, n, length, v - 0.05)
                if not opening or b > 0 or s >= 8:
                    put(
                        "kick",
                        s * S,
                        "k",
                        min(9, length),
                        0.49 if ghost else min(1, v + 0.03),
                    )
                if (
                    not dark
                    and s not in split
                    and not (ending and last)
                    and (kind != "palm" or (s == 0 and not opening))
                ):
                    put("motor", s * S, octave(n), max(4, length - 2), v - 0.05)
                if pit and b < size - 2 and (16 * b + s) % 7 == 0:
                    put(
                        "piston",
                        s * S,
                        "D2" if b < 7 else "F#2",
                        10,
                        0.87 if b < 7 else 0.99,
                    )
                if build and not j and not last:
                    put("piston", s * S, "D2", 10, 0.87)
            if solo and b < 2:
                continue
            # Drum clock. Half-time means one heavy backbeat, not a tempo map.
            if ending and last:
                continue
            if opening and b == 0:
                continue
            if dark and b < 4:
                if b == 3:
                    put("iron", 0, "A2", S, 0.53)
                continue
            if dark and last:
                continue
            cutoff = 8 if last and (opening or build or hook or pit or chase) else 16
            for s in (4, 12) if wide or chase or solo else (8,):
                if s < cutoff:
                    put("snare", s * S + 1, "s", 11, 0.98)
                    if heavy:
                        put("rim", s * S + 1, "s", 17, 0.95 if not four % 2 else 0.84)
                        if four != 3 and (s == 8 or s == 12) and not (pit and b % 2):
                            put("tail", s * S + 2, "x" if four == 1 else "c", 19, 0.89)
            if (verse or pit) and four == 1:
                put("snare", 6 * S + 2, "g", 5, 0.41)
            for s in range(0, cutoff, 4 if pit or dark else 2):
                if b % 4 == 0 and s == 0:
                    continue
                if last and s >= 8:
                    continue
                metal = (
                    ("x" if s % 4 == 0 else "h2")
                    if pit
                    else ("rd" if s % 4 == 0 else "rds")
                    if wide or solo
                    else ("h2" if s % 4 == 0 else "h")
                )
                if pit:
                    # Give the china to the downbeat. At the halfway point
                    # let the bell take beats two and four, not a second wash.
                    if s in (4, 12):
                        metal = "rb" if b >= 7 else "h2"
                    if s == 8 or (s == 0 and b % 2):
                        metal = "h" if not b % 2 else "h2"
                put(
                    "clock",
                    s * S,
                    metal,
                    9,
                    ((0.42 if s in (0, 8) else 0.6) if pit else 0.88)
                    if not s % 4
                    else 0.54,
                )
            if four == 0 and not dark:
                put("crash", 0, "c" if b % 8 == 0 else "x", S, 0.94)
            if four == 2 and (hook or verse or chase):
                put("crash", 12 * S, "st", S, 0.72)
            if chase and b in (1, 3):
                for j, s in enumerate((8, 12)):
                    put("toms", s * S, ("t1", "ft")[j], 7, 0.74 + 0.07 * j)
            if last and cutoff == 16 and part != "run2":
                for j, s in enumerate((8, 10, 11, 13, 14, 15)):
                    put(
                        "toms",
                        s * S,
                        ("t1", "t1", "t2", "t3", "ft", "ft2")[j],
                        8,
                        0.82 + 0.025 * j,
                    )
            if hook and four in (0, 2):
                put("iron", 12 * S, "F#3", 10, 0.78)
            if dark:
                put("iron", 0, "C3", S, 0.78)
    return lanes, at, movement


def build():
    lanes, end, move = compose()
    # Third pit bar: catch the downstroke before beat two. The seven
    # stays on the foot; the F sharp above it gets the whole beat.
    # The jet flanger keeps moving underneath the short picks.
    for player in ("left", "right", "bass", "motor", "ironL", "ironR", "ash"):
        lag = 2 if player == "ironR" else 0
        stop = 70 * BAR + 3 * S + lag
        lanes[player] = [
            (on, key, 6 - lag if on == stop else duration, vel, palm, expr)
            for on, key, duration, vel, palm, expr in lanes[player]
        ]
    for player in ("left", "right", "bass", "motor"):
        lanes[player] = [
            (
                on,
                key,
                13
                if on // BAR == 82
                else (17 if not on % BAR else 13)
                if on // BAR in (86, 87) and on % BAR in (0, 96)
                else duration,
                vel,
                palm,
                expr,
            )
            for on, key, duration, vel, palm, expr in lanes[player]
        ]
    tracks = []

    def track(name, patch, gain, pan=0, fx=(), **kw):
        t = {
            "name": name,
            "score": score(lanes.pop(name), end),
            "patch": patch,
            "gain": f"{gain}dB",
            "pan": pan,
            **kw,
        }
        if fx:
            t["fx"] = list(fx)
        tracks.append(t)

    def inline(about, amp, layers, **kw):
        return {"about": about, "synth": {"layers": layers, "amp": amp, **kw}}

    def mod(x, src, amount):
        return {"value": x, "mod": [{"src": src, "amount": amount}]}

    # Separate players. Turn off sympathetic bleed and the plate so nothing
    # smears the negative space; use different cabinets, pick points and seeds.
    left = {"extends": "ct-bite-stop-l fx.6.mix=0 fx.2.tight=115 layers.0.pick=0.127"}
    right = {"extends": "ct-chug-stop-r fx.6.mix=0 fx.2.tight=119 layers.0.pick=0.154"}
    track("left", left, 7.1, -0.91, ["hp cutoff=76"], seed=71)
    track("right", right, 2.8, 0.91, ["hp cutoff=76"], seed=113)
    track("bass", "ct-bass-2", 2, fx=["hp cutoff=34", "lp cutoff=3200"])
    # Distort a little of the DI in parallel. Keep the pluck's transient
    # and the pitch of the bottom F# intact as the upper note runs down.
    bypass = {
        "extends": "bass-pick-di layers.0.pick=0.215 layers.0.choke=24ms",
        "synth": {"pitch": mod(0, "expr.drop", 1), "amp": "1ms 0 1 24ms"},
    }
    track(
        "bypass",
        bypass,
        4.9,
        0,
        [
            "hp cutoff=34",
            "compressor threshold=-21dB ratio=2.4 attack=13ms release=72ms makeup=3dB",
            "distbox kind=guvnor gain=.64 tight=.57 mid=.48 tone=.68 spread=.32 mix=.46",
            "filter kind=peak cutoff=342 q=.97 gain=-3.7dB",
            "filter kind=peak cutoff=1550 q=1.14 gain=3.5dB",
            "lp cutoff=4350",
            {"type": "gain", "gain": mod("0dB", "auto.trip", -10.5)},
        ],
        # Stay at full level under the band, then expose a quiet DI.
        # Open the return slowly as the relay begins to catch again.
        auto={
            "trip": {
                "points": [
                    ["0b", 0],
                    ["238b", 0],
                    ["239.9b", 1],
                    ["244b", 0.91],
                    ["248b", 0.79],
                    ["252b", 0.72],
                    ["256b", 0.53],
                    ["264b", 0],
                    ["341b", 0.25],
                    ["344b", 0.25],
                    ["345b", 0],
                ]
            }
        },
        seed=182,
    )
    for name, gain, pan in [
        ("kick", 4, 0),
        ("snare", 5, 0),
        ("clock", -2, 0.19),
        ("crash", -2, -0.27),
        ("toms", 0, -0.06),
    ]:
        # Restrict the cymbal dip to the half-time kit.
        if name == "clock":
            dip = {
                "points": [
                    ["0b", 0],
                    ["271.95b", 0],
                    ["272b", 1],
                    ["335.9b", 1],
                    ["336b", 0],
                ]
            }
            track(
                name,
                "ct-kit",
                gain,
                pan,
                [{"type": "gain", "gain": mod("0dB", "auto.dip", -1.7)}],
                out="kit",
                auto={"dip": dip},
            )
        else:
            track(name, "ct-kit", gain, pan, out="kit")
    # Mechanical relay: the tooth's sharp transient falls into a sine, which
    # folds back into a moving stack of odd harmonics as the motor loads up.
    motor = inline(
        "Current limiting under the pick.",
        "2ms 112ms 0.58 22ms",
        ["sine", {"wave": "saw", "ratio": 1.006, "level": "-12dB"}],
        env={"tooth": "1ms 78ms 0 14ms"},
        pitch=mod(0, "env.tooth", 4.5),
        filters=[{"kind": "lp", "cutoff": mod(760, "auto.load", 2.1), "q": 0.91}],
    )
    track(
        "motor",
        motor,
        -12,
        fx=[
            "gain gain=10dB",
            {
                "type": "wavefold",
                "kind": "lockhart",
                "folds": mod(0.36, "auto.load", 0.63),
                "symmetry": -0.14,
                "tone": 0.71,
                "res": 0.36,
                "spread": 0.37,
                "mix": 0.94,
            },
            "gain gain=-6dB",
            "hp cutoff=105",
            "lp cutoff=3900",
        ],
        auto={"load": {"points": move}},
    )
    alarm = inline(
        "Dropping octave siren with a sharp falling lip.",
        "7ms 201ms 0.62 68ms",
        [
            "saw unison=3 detune=0.14 spread=0.59",
            "saw ratio=0.5 level=-5dB",
            "pulse ratio=2 width=0.31 level=-14dB",
        ],
        env={"lip": "1ms 97ms 0 12ms"},
        pitch=mod(0, "env.lip", 1.7),
        filters=[{"kind": "lp", "cutoff": mod(1500, "env.lip", 1.5), "q": 1.03}],
    )
    track(
        "alarm",
        alarm,
        -12,
        0,
        [
            "zplane kind=metal morph=0.43 freq=0.49 q=0.53 drive=0.32 spread=0.58 mix=0.46",
            "hp cutoff=274",
            "filter kind=peak cutoff=360Hz q=1.14 gain=-3.6dB",
            "lp cutoff=6100",
        ],
    )
    track(
        "arc",
        "analog-ms20",
        -8,
        -0.12,
        [
            "hp cutoff=80",
            "crush bits=10 rate=15500 mix=0.32",
            {"type": "gain", "gain": mod("0dB", "auto.relay", -5.8)},
        ],
        auto={
            "relay": {
                "points": [
                    ["0b", 0],
                    ["239b", 0],
                    ["248b", 1],
                    ["252b", 0.81],
                    ["256b", 0.57],
                    ["264b", 0.18],
                    ["268b", 0],
                ]
            }
        },
    )
    track("coil", "noinput-guitarfb", -13, 0.10, ["hp cutoff=420", "lp cutoff=4000"])
    track("piston", "synthdrum-pulsar23", -7, -0.08, ["hp cutoff=70"])
    track("iron", "ct-anvil", -7, 0.22, ["hp cutoff=410", "lp cutoff=6300"])
    track(
        "lead",
        {"extends": "guitarsynth-gr300", "synth": {"pitch": mod(0, "expr.pinch", 1)}},
        -7,
        -0.18,
        [
            "hp cutoff=262",
            "delay time=3/16 feedback=0.19 mix=0.14",
            "lp cutoff=5800",
            {"type": "gain", "gain": mod("0dB", "auto.reply", 4.2)},
        ],
        auto={
            "reply": {
                "points": [
                    ["0b", 0],
                    ["458b", 0],
                    ["459b", 1],
                    ["487.875b", 1],
                    ["488b", 0],
                ]
            }
        },
    )
    line = {
        "about": "High bridge answer. Back off the tight rig, lift into the held pitches. Stop the previous string before the foot comes back.",
        "extends": "m8-tight layers.0.pick=0.174 layers.0.pickup=0.157 fx.0.mix=0 fx.1.gain=0.55 fx.1.ts=0.37 fx.2.room=0 fx.5.mix=0",
        "synth": {"amp": "1ms 0 1 19ms", "pitch": mod(0, "expr.pull", 1)},
    }
    track(
        "hookline",
        line,
        -0.6,
        0.10,
        [
            "hp cutoff=427",
            "filter kind=peak cutoff=3100 q=1.1 gain=-2dB",
            "lp cutoff=6400",
            "delay time=3/16 feedback=0.11 mix=0.046",
        ],
        seed=37,
    )
    track(
        "catch",
        "guitarsynth-gr300",
        1.4,
        0.19,
        # Kill the delay return with the held C. Keep the last beat blank.
        [
            "hp cutoff=190",
            "lp cutoff=5800",
            "delay time=1/8 feedback=0.11 mix=0.07",
            {"type": "gain", "gain": mod("0dB", "auto.cut", -120)},
        ],
        auto={"cut": {"points": [["0b", 0], ["126.375b", 0], ["126.625b", 1]]}},
        seed=226,
    )
    # Keep the pickup off the main lead's delay bus. Its G has
    # to stop before the low band resolves the semitone.
    track("spike", line, 3.6, -0.18, ["hp cutoff=360", "lp cutoff=5700"], seed=157)
    track(
        "return",
        "guitarsynth-gr300",
        3.0,
        0.19,
        ["hp cutoff=215", "lp cutoff=5400"],
        seed=158,
    )
    track(
        "tripwire",
        "guitarsynth-gr300",
        3.1,
        0.19,
        [
            "hp cutoff=215",
            "lp cutoff=5400",
            {"type": "gain", "gain": mod("0dB", "auto.mute", -20)},
        ],
        # Accent B between the kick and the snare, then cut its tail
        # before three. Don't let C hang over the low G either.
        auto={
            "mute": {
                "points": [
                    ["0b", 0.20],
                    ["209.35b", 0.20],
                    ["209.46b", 1],
                    ["209.67b", 1],
                    ["209.74b", 0],
                    ["209.87b", 0],
                    ["209.96b", 1],
                    ["210.18b", 1],
                    ["210.24b", 0.1],
                    ["210.39b", 0.1],
                    ["210.48b", 1],
                ]
            }
        },
        seed=160,
    )
    track("contact", line, 2.8, -0.18, ["hp cutoff=360", "lp cutoff=5700"], seed=161)
    # The lift inhales on the last sixteenth before three. Back out
    # together, not just the amps: the live cable is part of the riff.
    breath = [["0b", 0]]
    for beat in range(98, 123, 4):
        for offset, depth in ((-0.25, 0), (-0.18, 1), (-0.03, 1), (0, 0)):
            breath.append([f"{beat + offset:g}b", depth])
    # Short G, then a hard mute into the long C on beat three.
    snip = [["0b", 0]]
    for base in (336, 340):
        for dt, depth in ((1.81, 0), (1.86, 1), (1.975, 1), (2, 0)):
            snip.append([f"{base + dt:g}b", depth])
    # Let the high voice hit a valve rather than a second horn.
    track(
        "cab",
        {
            "extends": "m8-gojira layers.0.pick=.197 layers.0.pickup=.19 layers.0.scrape=.34 layers.0.click=.22 fx.0.gain=.56 fx.0.sag=.63 fx.0.presence=.64",
            "synth": {"pitch": mod(0, "expr.pinch", 1), "amp": "1ms 0 1 27ms"},
        },
        0.7,
        0.15,
        [
            "hp cutoff=165",
            "filter kind=peak cutoff=2210 q=1.1 gain=2.5dB",
            "lp cutoff=5510",
            "reverb kind=room decay=.43s mix=.23 predelay=18ms",
        ],
        seed=203,
    )
    for name, grip, pan, seed in [
        ("ironL", 0.154, -0.98, 204),
        ("ironR", 0.213, 0.98, 205),
    ]:
        track(
            name,
            {
                "extends": f"m8-gojira layers.0.pick={grip} layers.0.pickup={grip - 0.037} layers.0.scrape=.36 layers.0.click=.31 fx.0.gain=.71 fx.0.sag=.74 fx.1.blend={0.19 if seed == 204 else 0.83}",
                "synth": {"amp": "0.6ms 0 1 38ms", "pitch": mod(0, "expr.sag", 1)},
            },
            5.3,
            pan,
            [
                "hp cutoff=76",
                "filter kind=peak cutoff=315 q=1.2 gain=-4dB",
                "lp cutoff=6900",
                "reverb kind=room decay=.52s mix=.19 predelay=13ms",
            ],
            seed=seed,
        )
    track(
        "jaw",
        inline(
            "A shorted turn. Drag the pitch down while the sync blade opens.",
            "1ms 123ms .72 35ms",
            [
                {"wave": "saw", "name": "axle", "level": "-4dB"},
                {
                    "wave": "saw",
                    "sync": "axle",
                    "semi": mod(13, "expr.heat", 26),
                    "level": "-5dB",
                },
                "pulse width=.39 ratio=1.013 level=-4dB",
                "saw ratio=.506 level=-8dB",
                {"type": "noise", "level": mod("-51dB", "expr.heat", 33)},
            ],
            pitch=mod(0, "expr.sag", 1),
            filters=[{"kind": "lp", "cutoff": mod(420, "expr.heat", 3.64), "q": 1.07}],
        ),
        -5.3,
        0,
        [
            "hp cutoff=44",
            "distbox kind=shredmaster gain=.73 tight=.48 mid=.46 tone=.65 mix=.83",
            "flanger kind=jet rate=.42 depth=.57 manual=.5 feedback=.4 spread=.92 warmth=.65 mix=.45",
            "lp cutoff=6080",
        ],
        seed=206,
    )
    track(
        "ash",
        inline(
            "Pressure under the closing contact.",
            "1ms 146ms .77 24ms",
            ["sine", "sine ratio=2.005 level=-3dB", "saw ratio=.502 level=-15dB"],
            env={"tap": "1ms 33ms 0 8ms"},
            pitch=mod(0, "env.tap", 9),
        ),
        -6.7,
        0,
        ["hp cutoff=31", "lp cutoff=152"],
        seed=207,
    )
    for name, seed, pan, atk in [
        ("grit", 208, -0.22, ".2ms 43ms .17 13ms"),
        ("release", 209, 0.34, "3ms 27ms .21 36ms"),
    ]:
        track(
            name,
            inline(
                "Pressure of the pick then the stop.",
                atk,
                [
                    {"type": "noise", "level": mod("-31dB", "expr.grip", 26)},
                    {
                        "type": "scrap",
                        "scrap": {
                            "kind": "rail",
                            "strike": 0.73,
                            "rattle": 0.4,
                            "size": 0.52,
                            "decay": 0.24,
                            "grit": 0.73,
                            "spread": 0.9,
                        },
                    },
                ],
                filters=[
                    {"kind": "bp", "cutoff": mod(620, "expr.grip", 2.68), "q": 0.81}
                ],
            ),
            -3.6 if name == "grit" else 5.8,
            pan,
            [
                "hp cutoff=282",
                "distbox kind=guvnor gain=.69 tight=.35 mid=.62 tone=.65 mix=.52",
                "reverb kind=room decay=.28s mix=.18 predelay=9ms",
            ],
            seed=seed,
        )
    track(
        "boot",
        "metal-kit-phys",
        6,
        0,
        [
            "hp cutoff=32",
            "filter kind=peak cutoff=74 q=.88 gain=3.5dB",
            "lp cutoff=4600",
        ],
        seed=210,
    )
    track(
        "rim",
        "metal-kit-phys",
        7,
        0.04,
        [
            "hp cutoff=121",
            "filter kind=peak cutoff=630 q=1.33 gain=-5dB",
            "compressor threshold=-17dB ratio=4 attack=12ms release=133ms makeup=4dB",
            "reverb kind=room decay=.82s mix=.34 predelay=13ms",
        ],
        seed=211,
    )
    track(
        "tail",
        "metal-kit-dry",
        3.6,
        -0.25,
        ["hp cutoff=710", "reverb kind=room decay=.81s mix=.31 predelay=19ms"],
        seed=212,
    )
    # Make room for three when the last pick falls immediately
    # before it. Cut the GR chord with the fretting hand as well.
    hand = [["0b", 0]]
    for bar in (
        *range(1, 12),
        *range(44, 52),
        *range(68, 82),
        *range(84, 92),
        *range(112, 123),
    ):
        beats = (
            (1, 3)
            if bar >= 86 and bar <= 91
            else (2.5, 2.75, 3.25)
            if bar == 84
            else (2.5, 3.25)
            if bar == 85
            else (2,)
        )
        for place in beats:
            cut = 0.46 if bar < 60 else 1 if bar < 84 else 0.95 if bar == 84 else 0.62
            if bar == 84 and place == 2.75:
                cut = 0.52
            if bar == 85 and place == 3.25:
                cut = 0.42
            for dt, depth in ((-0.215, 0), (-0.166, cut), (-0.016, cut), (0, 0)):
                hand.append([f"{bar * 4 + place + dt:g}b", depth])
    for name, pan, seed, pick in [
        ("holdL", -0.96, 213, 0.143),
        ("holdR", 0.96, 214, 0.221),
    ]:
        track(
            name,
            {
                "extends": f"m8-gojira layers.0.pick={pick} layers.0.pickup={pick - 0.044} fx.0.gain=.81 fx.0.presence=.73 fx.1.blend={0.21 if pan < 0 else 0.78}",
                "synth": {"pitch": mod(0, "expr.bend", 1), "amp": "1ms 0 1 17ms"},
            },
            6.3,
            pan,
            [
                "hp cutoff=98",
                "filter kind=peak cutoff=350 q=1 gain=-4.2dB",
                "lp cutoff=5100",
                "reverb kind=room decay=.39s mix=.14 predelay=9ms",
            ],
            seed=seed,
        )
    for name, pan, pick, mic, gain, seed in [
        ("bowL", -0.67, 0.159, 0.73, 7.6, 215),
        ("bowR", 0.74, 0.112, 0.28, 7.2, 216),
        ("pawL", -0.97, 0.092, 0.58, 4.6, 217),
        ("pawR", 0.98, 0.18, 0.16, 4.8, 218),
    ]:
        ringing = name.startswith("bow")
        track(
            name,
            {
                "extends": f"m8-gojira layers.0.pick={pick} layers.0.pickup={pick + 0.041} layers.0.scrape=.24 layers.0.click=.29 fx.0.sag=.70 fx.0.presence=.71 fx.0.gain=.75 fx.1.blend={mic}",
                "synth": {
                    "amp": "1ms 0 1 39ms" if ringing else "1ms 0 1 14ms",
                    "pitch": mod(0, "expr.lean", 1),
                },
            },
            gain,
            pan,
            [
                "hp cutoff=132" if ringing else "hp cutoff=83",
                "filter kind=peak cutoff=339 q=1 gain=-3.7dB",
                "lp cutoff=5700",
                "reverb kind=room decay=.58s mix=.22 predelay=14ms"
                if ringing
                else "reverb kind=room decay=.31s mix=.09 predelay=8ms",
            ],
            seed=seed,
        )
    track(
        "turbine",
        inline(
            "Sway with the string, open halfway through the held note.",
            "4ms 135ms .69 22ms",
            [
                {"wave": "saw", "name": "axle", "level": "-6dB"},
                {
                    "wave": "saw",
                    "sync": "axle",
                    "semi": mod(4, "expr.drive", 25),
                    "level": "-7dB",
                },
                "pulse width=.37 ratio=1.007 level=-10dB",
                "saw ratio=.501 level=-5dB",
            ],
            filters=[{"kind": "lp", "cutoff": mod(491, "expr.drive", 3.11), "q": 1.31}],
            pitch=mod(0, "expr.lean", 1),
        ),
        -4.2,
        -0.11,
        [
            "hp cutoff=104",
            "distbox kind=guvnor gain=.68 tight=.39 mid=.54 tone=.61 mix=.67",
            "lp cutoff=4560",
        ],
        seed=219,
    )
    track(
        "ram",
        inline(
            "Short round recoil behind the clock.",
            "1ms 103ms .74 21ms",
            [
                "sine",
                "sine ratio=1.996 level=-4dB",
                "saw ratio=.503 level=-7dB",
                "pulse width=.36 ratio=1.011 level=-8dB",
            ],
            filters=[{"kind": "lp", "cutoff": mod(248, "expr.heat", 2.91), "q": 1.02}],
            pitch=mod(0, "expr.sag", 1),
        ),
        -1.7,
        0,
        [
            "hp cutoff=37",
            "distbox kind=shredmaster gain=.63 tight=.48 tone=.61 mid=.45 mix=.68",
            "lp cutoff=2890",
        ],
        seed=220,
    )
    track(
        "hoof",
        "metal-kit-phys",
        5.7,
        0,
        [
            "hp cutoff=33",
            "filter kind=peak cutoff=78 q=.93 gain=2.7dB",
            "lp cutoff=3400",
        ],
        seed=221,
    )
    track(
        "hide",
        "metal-kit-phys",
        6.6,
        0.14,
        [
            "hp cutoff=54",
            "filter kind=peak cutoff=435 q=1 gain=-4dB",
            "reverb kind=room decay=.49s mix=.24 predelay=13ms",
        ],
        seed=222,
    )
    track(
        "head",
        "metal-kit-phys",
        5.4,
        0.04,
        [
            "hp cutoff=131",
            "filter kind=peak cutoff=612 q=1.34 gain=-4dB",
            "compressor threshold=-17dB ratio=3.4 attack=13ms release=85ms makeup=3dB",
            "reverb kind=room decay=.51s mix=.21 predelay=11ms",
        ],
        seed=223,
    )
    # Retreat as the saw and high pick take the tune; throw it
    # back to the amps for the last four bars over the rolling lows.
    throw = [["0b", 0]]
    for b in range(12, 20):
        for s in (2, 5, 9, 11, 14)[: (3, 2, 1, 5)[b % 4]]:
            for off, gain in (
                (-0.57, 0),
                (-0.11, 1),
                (0.72 if s == 5 else 1.04, 1),
                (1 if s == 5 else 1.38, 0),
            ):
                throw.append([f"{4 * b + (s + off) / 4:.7f}b", gain])
    for tr in tracks:
        key = tr["name"]
        if key in ("bowL", "bowR", "turbine", "pawL", "pawR", "alarm", "hookline"):
            tr.setdefault("auto", {})["yield"] = {"points": throw}
            gain = (
                3.4
                if key in ("alarm", "hookline")
                else -7
                if key.startswith("paw")
                else -11
            )
            tr.setdefault("fx", []).append(
                {"type": "gain", "gain": mod("0dB", "auto.yield", gain)}
            )
    cut = [["0b", 0]]
    for b in range(12, 24):
        steps = {0, 3, 6, 8}
        if b < 20:
            steps.update((2, 5, 9, 11, 14)[: (3, 2, 1, 5)[b % 4]])
        if b < 23:
            steps.update(
                (10, 13, 14) if b % 4 == 3 else (11, 14) if b % 4 == 1 else (12,)
            )
        else:
            steps.update((10, 11, 13, 14, 15))
        for s in sorted(steps):
            strength = (
                1 if s == 8 else 1.15 if s == 5 else 0.77 if s in (0, 3, 6) else 0.6
            )
            for x, v in ((-0.68, 0), (-0.47, strength), (-0.05, strength), (0, 0)):
                cut.append([f"{4 * b + (s + x) / 4:.7f}b", v])
    for name, pan, seed, grip, mic, level in [
        ("fallL", -0.88, 224, 0.101, 0.31, 7.1),
        ("fallR", 0.87, 225, 0.174, 0.77, 6.8),
        ("skid", -0.26, 226, 0.117, 0.46, 5.7),
    ]:
        track(
            name,
            {
                "extends": f"m8-gojira layers.0.pick={grip} layers.0.pickup={grip + 0.012} layers.0.scrape=.24 layers.0.click=.31 fx.0.sag=.74 fx.0.presence=.67 fx.0.gain=.69 fx.1.blend={mic}",
                "synth": {"amp": "1ms 0 1 27ms", "pitch": mod(0, "expr.slope", 1)},
            },
            level,
            pan,
            [
                "hp cutoff=78",
                "filter kind=peak cutoff=340 q=1.12 gain=-2.7dB",
                "lp cutoff=5590",
            ],
            seed=seed,
        )
    track(
        "sinker",
        inline(
            "Low octave, sync teeth opening into the held grind.",
            "1ms 180ms .84 16ms",
            [
                {"wave": "saw", "name": "blade", "level": "-5dB"},
                {
                    "wave": "saw",
                    "sync": "blade",
                    "semi": mod(3, "expr.teeth", 24),
                    "level": "-6dB",
                },
                "pulse ratio=.994 width=.31 level=-7dB",
                "sine ratio=2.008 level=-5dB",
            ],
            pitch=mod(0, "expr.slope", 1),
            filters=[{"kind": "lp", "cutoff": mod(370, "expr.teeth", 3.06), "q": 1.13}],
        ),
        -2,
        0.08,
        [
            "hp cutoff=59",
            "distbox kind=guvnor gain=.52 tone=.59 tight=.58 mid=.63 mix=.65",
            "lp cutoff=3580",
        ],
        seed=227,
    )
    track(
        "blade",
        inline(
            "The same slope two octaves above, cutting in and out of the low strings.",
            "3ms 163ms .67 31ms",
            [
                "saw level=-5dB",
                "saw ratio=.991 level=-7dB",
                "pulse ratio=1.004 width=.29 level=-6dB",
                "saw ratio=.5 level=-8dB",
            ],
            pitch=mod(0, "expr.slope", 1),
            filters=[{"kind": "lp", "cutoff": mod(711, "expr.flare", 2.68), "q": 1.31}],
        ),
        -1.3,
        0.24,
        [
            "hp cutoff=144",
            "distbox kind=shredmaster gain=.46 tight=.52 mid=.59 tone=.63 mix=.5",
            "lp cutoff=4370",
            "reverb kind=room decay=.38s mix=.14 predelay=12ms",
        ],
        seed=228,
    )
    track(
        "idler",
        inline(
            "Heavy quarter wheel.",
            "1ms 97ms .57 18ms",
            ["sine", "sine ratio=2.006 level=-3dB", "pulse width=.41 level=-10dB"],
            pitch=mod(0, "expr.slump", 1),
        ),
        -2.4,
        0,
        ["hp cutoff=34", "lp cutoff=1190"],
        seed=229,
    )
    track(
        "skin",
        "metal-kit-phys",
        7.7,
        0.05,
        [
            "hp cutoff=108",
            "filter kind=peak cutoff=502 q=1.23 gain=-4.3dB",
            "compressor threshold=-19dB ratio=4 attack=16ms release=119ms makeup=4dB",
            "reverb kind=room decay=.51s mix=.28 predelay=13ms",
        ],
        seed=230,
    )
    track("lug", "metal-kit-phys", 6.7, 0, ["hp cutoff=33", "lp cutoff=4580"], seed=231)
    track(
        "catchlow",
        inline(
            "Drop the last G out of the amplifiers before the naked bass enters.",
            "1ms 173ms .33 18ms",
            [
                "sine",
                "saw ratio=.997 level=-7dB",
                "pulse width=.26 ratio=2 level=-6dB",
                "sine ratio=3.01 level=-8dB",
            ],
            pitch=mod(0, "expr.slump", 1),
        ),
        0.7,
        -0.04,
        [
            "hp cutoff=44",
            "lp cutoff=1110",
            "distbox kind=guvnor gain=.44 tone=.4 mix=.39",
        ],
        seed=232,
    )
    ease = [["0b", 0]]
    fallgate = [["0b", 0]]
    for b in range(54, 60):
        slots = {0, 3, 4, 6, 8}
        if b == 54:
            slots.update((2, 5, 9, 11, 12))
        if b == 55:
            slots.update((2, 5, 9, 11, 12, 14))
        if 56 <= b <= 58:
            slots.update((9, 12))
        if b == 57:
            slots.add(7)
        if b == 59:
            slots.add(10)
        for s in sorted(slots):
            g = 1.57 if s == 5 else 1.31 if s == 8 else 0.72 if s == 4 else 0.83
            for off, v in ((-0.77, 0), (-0.54, g), (-0.056, g), (0, 0)):
                fallgate.append([f"{b * 4 + (s + off) / 4:.7f}b", v])
        if b < 56:
            for s in (2, 5, 9, 11, 14)[: 3 if b == 54 else 5]:
                for off, v in ((-0.42, 0), (-0.09, 1), (0.74, 1), (0.99, 0)):
                    ease.append([f"{b * 4 + (s + off) / 4:.7f}b", v])
    for tr in tracks:
        if tr["name"] in ("fallL", "fallR", "sinker", "blade", "idler", "lead"):
            tr.setdefault("auto", {})["notch"] = {
                "points": [
                    ["0b", 0],
                    ["229.57b", 0],
                    ["229.72b", 1],
                    ["230b", 0.24],
                    ["230.11b", 0.19],
                    ["230.23b", 1],
                    ["231.37b", 1],
                    ["231.55b", 0],
                ]
            }
            tr.setdefault("fx", []).append(
                {
                    "type": "gain",
                    "gain": mod(
                        "0dB",
                        "auto.notch",
                        4
                        if tr["name"] == "lead"
                        else -10.7
                        if tr["name"] == "blade"
                        else -6.6,
                    ),
                }
            )
        if tr["name"] in ("fallL", "fallR", "sinker", "alarm", "idler"):
            tr.setdefault("auto", {})["passage"] = {"points": ease}
            tr.setdefault("fx", []).append(
                {
                    "type": "gain",
                    "gain": mod(
                        "0dB", "auto.passage", 5.3 if tr["name"] == "alarm" else -11.8
                    ),
                }
            )
    for name, pan, seed, grip, body, gain in [
        ("skyL", -0.99, 931, 0.089, 0.21, 10.9),
        ("skyR", 0.99, 932, 0.185, 0.76, 10.5),
        ("reach", 0.26, 933, 0.143, 0.57, 6.1),
    ]:
        track(
            name,
            {
                "extends": f"m8-gojira layers.0.pick={grip} layers.0.pickup={grip + 0.017} layers.0.scrape=.22 layers.0.click=.38 fx.0.sag=.64 fx.0.gain=.68 fx.0.presence=.74 fx.1.blend={body}",
                "synth": {"amp": "1ms 0 1 19ms", "pitch": mod(0, "expr.lean", 1)},
            },
            gain,
            pan,
            [
                "hp cutoff=82",
                "filter kind=peak cutoff=342 q=1.18 gain=-3.1dB",
                "lp cutoff=5660",
            ],
            seed=seed,
        )
    track(
        "screw",
        inline(
            "An octave flashes down the screw with the low double.",
            "1ms 91ms .76 14ms",
            [
                {"wave": "saw", "name": "stud", "level": "-6dB"},
                {
                    "wave": "saw",
                    "sync": "stud",
                    "semi": mod(4, "expr.thread", 25),
                    "level": "-5dB",
                },
                "sine ratio=2.003 level=-4dB",
                "pulse width=.29 ratio=.993 level=-6dB",
            ],
            pitch=mod(0, "expr.lean", 1),
            filters=[
                {"kind": "lp", "cutoff": mod(415, "expr.thread", 3.11), "q": 1.22}
            ],
        ),
        -2.3,
        -0.11,
        [
            "hp cutoff=66",
            "distbox kind=guvnor gain=.53 tight=.57 mid=.58 tone=.61 mix=.61",
            "lp cutoff=4210",
        ],
        seed=934,
    )
    track(
        "brass",
        inline(
            "Across the cabinets, a split fifth narrows to F sharp.",
            "1ms 114ms .83 26ms",
            [
                "saw level=-6dB",
                "pulse width=.38 ratio=1.007 level=-6dB",
                "sine ratio=2.006 level=-4dB",
                "sine ratio=3.004 level=-8dB",
                "saw ratio=.504 level=-8dB",
            ],
            pitch=mod(0, "expr.lean", 1),
            filters=[{"kind": "lp", "cutoff": mod(635, "expr.flare", 3.18), "q": 1.28}],
        ),
        -0.38,
        -0.31,
        [
            "hp cutoff=143",
            "distbox kind=shredmaster gain=.52 tone=.63 tight=.51 mid=.64 mix=.55",
            "lp cutoff=5520",
            "reverb kind=room decay=.44s mix=.21 predelay=13ms",
        ],
        seed=935,
    )
    track(
        "anchor",
        inline(
            "Catch the pedal every fourth division.",
            "1ms 81ms .51 15ms",
            ["sine", "sine ratio=2.008 level=-4dB", "saw ratio=.994 level=-9dB"],
            pitch=mod(0, "expr.flop", 1),
        ),
        -2.4,
        0,
        ["hp cutoff=40", "lp cutoff=1260"],
        seed=936,
    )
    track(
        "staple", "metal-kit-phys", 5.8, 0, ["hp cutoff=39", "lp cutoff=4130"], seed=937
    )
    track(
        "bloom",
        "metal-kit-phys",
        7.9,
        0.03,
        [
            "hp cutoff=96",
            "filter kind=peak cutoff=245 q=1.3 gain=2.6dB",
            "compressor threshold=-18dB ratio=4 attack=13ms release=106ms makeup=3dB",
            "reverb kind=room decay=.57s mix=.22 predelay=12ms",
        ],
        seed=938,
    )
    cutsky = [["0b", 0], ["143.82b", 0], ["144b", 1], ["171.81b", 1], ["172b", 0]]
    for tr in tracks:
        name = tr["name"]
        if name in (
            "ironL",
            "ironR",
            "jaw",
            "ash",
            "grit",
            "release",
            "clock",
            "coil",
            "motor",
            "tail",
            "hookline",
        ):
            tr.setdefault("auto", {})["shelf"] = {"points": cutsky}
            tr.setdefault("fx", []).append(
                {
                    "type": "gain",
                    "gain": mod(
                        "0dB",
                        "auto.shelf",
                        2.3
                        if name == "hookline"
                        else -16.1
                        if name in ("grit", "release", "tail", "jaw")
                        else -4.3
                        if name in ("ironL", "ironR")
                        else -9.6,
                    ),
                }
            )
        if name in ("alarm", "clock", "rim", "snare", "motor", "grit", "tail"):
            tr.setdefault("auto", {})["alone"] = {
                "points": [
                    ["0b", 0],
                    ["169.89b", 0],
                    ["170b", 1],
                    ["171.87b", 1],
                    ["172b", 0],
                ]
            }
            tr.setdefault("fx", []).append(
                {"type": "gain", "gain": mod("0dB", "auto.alone", -29)}
            )
        if name == "alarm":
            tr.setdefault("auto", {})["rescue"] = {
                "points": [
                    ["0b", 0],
                    ["198.28b", 0],
                    ["198.46b", 1],
                    ["199.53b", 1],
                    ["199.86b", 0],
                ]
            }
            tr.setdefault("fx", []).append(
                {"type": "gain", "gain": mod("0dB", "auto.rescue", 3.8)}
            )
    lands = [["0b", 0]]
    for b in (*range(36, 43), 48, 49, 50):
        ticks = (
            (
                {0, 2, 4, 5, 6, 7, 8, 9, 12, 14, 15},
                {0, 2, 4, 5, 6, 7, 8, 9, 10, 12},
                {0, 2, 3, 4, 5, 8, 12, 13, 14},
                {0, 2, 4, 5, 6, 7, 11, 13, 14},
                {0, 3, 4, 6, 7, 8, 10, 11, 12, 13},
                {0, 3, 4, 6, 8, 9, 10, 11, 12, 13},
                {0, 3, 4, 6, 8},
            )[b - 36]
            if b < 43
            else ({8, 9, 10, 12, 13}, {8, 9, 10, 11, 12, 13}, {8, 10, 11, 13, 14})[
                b - 48
            ]
        )
        for s in sorted(ticks):
            depth = (
                1.43
                if (b, s) in ((37, 7), (39, 7), (49, 10), (49, 13))
                else 1.23
                if s in (4, 12)
                else 1
                if s % 2
                else 0.91
            )
            for off, g in ((-0.81, 0), (-0.57, depth), (-0.05, depth), (0, 0)):
                lands.append([f"{4 * b + (s + off) / 4:.7f}b", g])
    for name, pan, seed, pick, body, gain in [
        ("sevenL", -0.96, 961, 0.085, 0.23, 10.4),
        ("sevenR", 0.96, 962, 0.193, 0.74, 10.1),
        ("knuckle", 0.18, 963, 0.129, 0.51, 7.1),
    ]:
        track(
            name,
            {
                "extends": f"m8-gojira layers.0.pick={pick} layers.0.pickup={pick + 0.014} layers.0.scrape=.16 layers.0.click=.38 fx.0.sag=.67 fx.0.gain=.74 fx.0.presence=.67 fx.1.blend={body}",
                "synth": {"amp": "1ms 0 1 15ms", "pitch": mod(0, "expr.ratchet", 1)},
            },
            gain,
            pan,
            [
                "hp cutoff=72",
                "filter kind=peak cutoff=320 q=1.2 gain=-3.3dB",
                "lp cutoff=5120",
            ],
            seed=seed,
        )
    for name, pan, seed, base, gain in [
        ("copper", -0.11, 964, 418, -1.8),
        ("latch", -0.33, 965, 920, -3.5),
    ]:
        track(
            name,
            inline(
                "A pitched tooth on each double, then a high answer.",
                "1ms 92ms .79 15ms",
                [
                    {"wave": "saw", "name": "loop", "level": "-6dB"},
                    {
                        "wave": "saw",
                        "sync": "loop",
                        "semi": mod(4, "expr.hinge", 26),
                        "level": "-5dB",
                    },
                    "sine ratio=2.003 level=-4dB",
                    "pulse width=.31 ratio=.995 level=-7dB",
                ],
                pitch=mod(0, "expr.ratchet", 1),
                filters=[
                    {"kind": "lp", "cutoff": mod(base, "expr.hinge", 3.17), "q": 1.19}
                ],
            ),
            gain,
            pan,
            [
                "hp cutoff=74",
                "distbox kind=guvnor gain=.51 tight=.58 mid=.59 tone=.64 mix=.58",
                "lp cutoff=4730",
            ],
            seed=seed,
        )
    track(
        "smelt",
        inline(
            "Short pedal between the octave chords.",
            "1ms 83ms .65 13ms",
            ["sine", "sine ratio=2.004 level=-4dB", "saw ratio=.994 level=-8dB"],
        ),
        -1.9,
        0,
        ["hp cutoff=34", "lp cutoff=936"],
        seed=966,
    )
    track(
        "padlock",
        "metal-kit-phys",
        7.6,
        0,
        ["hp cutoff=37", "lp cutoff=4060"],
        seed=967,
    )
    track(
        "hammer",
        "metal-kit-phys",
        8.4,
        0.03,
        [
            "hp cutoff=103",
            "filter kind=peak cutoff=231 q=1.23 gain=2.7dB",
            "compressor threshold=-18dB ratio=4 attack=14ms release=86ms makeup=3dB",
        ],
        seed=968,
    )
    # Never re-clock the flanger to make a rest. Duck after the cab.
    for tr in tracks:
        name = tr["name"]
        if name in (
            "left",
            "right",
            "bass",
            "motor",
            "piston",
            "ironL",
            "ironR",
            "jaw",
            "ash",
            "grit",
            "release",
            "tail",
            "clock",
            "alarm",
            "boot",
            "kick",
        ):
            thin = name in ("jaw", "grit", "release", "tail", "clock")
            dip = 0.5 if name in ("kick", "boot") else 1
            tr.setdefault("auto", {})["vacancy"] = {
                "points": [
                    ["0b", 0],
                    ["288b", 0],
                    ["288.63b", 0.54 if thin else 0.22],
                    ["289.69b", 0.54 if thin else 0.22],
                    ["289.85b", dip],
                    ["290.36b", dip],
                    ["290.49b", 0.62 if thin else 0.29],
                    ["294.65b", 0.62 if thin else 0.29],
                    [
                        "294.76b",
                        0
                        if name in ("jaw", "ash", "ironL", "ironR", "bass")
                        else 0.62
                        if thin
                        else 0.29,
                    ],
                    [
                        "295.38b",
                        0
                        if name in ("jaw", "ash", "ironL", "ironR", "bass")
                        else 0.62
                        if thin
                        else 0.29,
                    ],
                    ["295.57b", 0.62 if thin else 0.29],
                    ["297.57b", 0.62 if thin else 0.29],
                    ["297.78b", dip],
                    ["298.41b", dip],
                    ["298.73b", 0.56 if thin else 0.23],
                    ["299.82b", 0.56 if thin else 0.23],
                    ["300b", 0],
                ]
            }
            tr.setdefault("fx", []).append(
                {
                    "type": "gain",
                    "gain": mod(
                        "0dB",
                        "auto.vacancy",
                        3.7
                        if name == "alarm"
                        else -32
                        if thin
                        else -21
                        if name not in ("kick", "boot")
                        else -3,
                    ),
                }
            )
        if name in ("lead", "jaw", "release", "grit"):
            tr.setdefault("auto", {})["highline"] = {
                "points": [
                    ["0b", 0],
                    ["299.86b", 0],
                    ["300b", 0.38],
                    ["300.48b", 0.38],
                    ["300.65b", 1],
                    ["301.78b", 1],
                    ["302b", 0],
                ]
            }
            tr.setdefault("fx", []).append(
                {
                    "type": "gain",
                    "gain": mod(
                        "0dB", "auto.highline", 4.3 if name == "lead" else -9.2
                    ),
                }
            )
    climb = [["0b", 0]]
    for b, marks in enumerate(
        (
            (3, 6, 8, 10, 11, 13, 14),
            (1, 2, 4, 5, 8, 9, 11, 12, 15),
            (2, 4, 6, 8, 9, 10, 11, 13),
            (0, 3, 6),
        ),
        72,
    ):
        for s in marks:
            depth = 1.44 if s == 8 else 1.36 if b == 75 else 1
            for off, h in (
                (-9, 0),
                (-7, depth),
                (-0.5, depth),
                (0, 0),
            ):
                climb.append([f"{b * 4 + (s * S + off) / 48:.8f}b", h])
    for name, pan, seed, pick, cab, gain in [
        ("nutL", -0.98, 971, 0.078, 0.21, 13.3),
        ("nutR", 0.98, 972, 0.176, 0.69, 12.9),
    ]:
        track(
            name,
            {
                "extends": f"m8-gojira layers.0.pick={pick} layers.0.pickup={pick + 0.018} layers.0.scrape=.24 layers.0.click=.32 fx.0.sag=.71 fx.0.gain=.74 fx.0.presence=.79 fx.1.blend={cab}",
                "synth": {"amp": "1ms 0 1 12ms", "pitch": mod(0, "expr.gripturn", 1)},
            },
            gain,
            pan,
            [
                "hp cutoff=68",
                "filter kind=peak cutoff=308 q=1.2 gain=-3.1dB",
                "filter kind=peak cutoff=2420 q=1.16 gain=2.4dB",
                "lp cutoff=6140",
            ],
            seed=seed,
        )
    for name, pan, seed, base, gain in [
        ("gnash", 0.09, 973, 358, -0.3),
        ("glow", -0.36, 974, 808, -2.5),
    ]:
        track(
            name,
            inline(
                "Sync tooth breaking into an octave over the low four.",
                "1ms 94ms .72 14ms",
                [
                    {"wave": "saw", "name": "bar", "level": "-5dB"},
                    {
                        "wave": "saw",
                        "sync": "bar",
                        "semi": mod(5, "expr.wick", 25),
                        "level": "-4dB",
                    },
                    "pulse width=.28 ratio=.996 level=-6dB",
                    "sine ratio=2.002 level=-6dB",
                ],
                pitch=mod(0, "expr.gripturn", 1),
                filters=[
                    {"kind": "lp", "cutoff": mod(base, "expr.wick", 3.07), "q": 1.24}
                ],
            ),
            gain,
            pan,
            [
                "hp cutoff=78",
                "distbox kind=shredmaster gain=.59 tone=.58 mid=.64 tight=.69 mix=.65",
                "lp cutoff=5350",
            ],
            seed=seed,
        )
    track(
        "buckle",
        inline(
            "The low answer with the strings gone.",
            "1ms 107ms .73 17ms",
            [
                "sine",
                "sine ratio=2.003 level=-4dB",
                "saw ratio=.997 level=-9dB",
                "pulse ratio=3.001 width=.26 level=-11dB",
            ],
            pitch=mod(0, "expr.gripturn", 1),
        ),
        -1.55,
        0,
        ["hp cutoff=31", "lp cutoff=935"],
        seed=975,
    )
    track(
        "pluck",
        inline(
            "Winding and wood a tick behind the thumb.",
            ".4ms 52ms .31 12ms",
            [
                "tri ratio=2.001",
                "saw ratio=1.003 level=-7dB",
                "sine ratio=5.01 level=-7dB",
                {"type": "noise", "level": mod("-34dB", "expr.wick", 22)},
            ],
            pitch=mod(0, "expr.gripturn", 1),
            filters=[{"kind": "lp", "cutoff": mod(831, "expr.wick", 2.28), "q": 1.26}],
        ),
        1.6,
        -0.14,
        ["hp cutoff=101", "filter kind=peak cutoff=618 q=1.3 gain=2.6dB"],
        seed=976,
    )
    track(
        "hilt", "metal-kit-phys", 7.3, 0, ["hp cutoff=37", "lp cutoff=3940"], seed=977
    )
    track(
        "plate",
        "metal-kit-phys",
        7.9,
        0.07,
        [
            "hp cutoff=102",
            "filter kind=peak cutoff=220 q=1.27 gain=2.8dB",
            "compressor threshold=-17dB ratio=4 attack=13ms release=95ms makeup=3dB",
            "reverb kind=room decay=.35s mix=.21 predelay=9ms",
        ],
        seed=978,
    )
    # Make space after each cab. No new rests on a clocked effect.
    for tr in tracks:
        name = tr["name"]
        if name not in (
            "left",
            "right",
            "bass",
            "boot",
            "kick",
            "clock",
            "bowL",
            "bowR",
            "ram",
            "hoof",
            "turbine",
            "pawL",
            "pawR",
            "hide",
            "tail",
            "alarm",
            "arc",
            "hookline",
            "crash",
            "motor",
        ):
            continue
        quiet = name in ("clock", "boot", "kick", "hoof", "hide", "crash", "tail")
        high = name in ("alarm", "hookline")
        pts = [["0b", 0]]
        for bar in (15, 16, 17, 18):
            depth = (0.22 if high else 0.29 if quiet else 1) if bar != 18 else 1
            for beat, g in ((1.91, 0), (2.16, depth), (3.81, depth), (3.98, 0)):
                pts.append([f"{4 * bar + beat:.6f}b", g])
        tr.setdefault("auto", {})["handoff"] = {"points": pts}
        tr.setdefault("fx", []).append(
            {
                "type": "gain",
                "gain": mod(
                    "0dB", "auto.handoff", -15 if quiet else -14 if high else -27
                ),
            }
        )
        if name in ("crash", "clock", "tail"):
            # Retain the first splash, catch the wash with the hand
            # when F# G replies. Release on the snare on three.
            tr["auto"]["palmplate"] = {
                "points": [
                    ["0b", 0],
                    ["64.0833b", 0],
                    ["64.28b", 1],
                    ["65.78b", 1],
                    ["65.98b", 0],
                    ["66.06b", 0],
                    ["66.21b", 0.69],
                    ["67.5b", 0.69],
                    ["67.84b", 0],
                ]
            }
            tr["fx"].append(
                {
                    "type": "gain",
                    "gain": mod(
                        "0dB", "auto.palmplate", -9.1 if name == "crash" else -5.7
                    ),
                }
            )
    catchpoints = [["0b", 0]]
    for bar in range(15, 20):
        for s in (8, 9, 11, 12, 14) if bar < 19 else (0, 2, 3, 5, 6):
            depth = 1.13 if s in (9, 11, 12) else 0.84 if s == 14 else 0.88
            for off, g in ((-9, 0), (-6.9, depth), (-0.6, depth), (0, 0)):
                catchpoints.append([f"{bar * 4 + (s * S + off) / 48:.8f}b", g])
    for name, seed, pan, pickup, grip, blend, gain in [
        ("riserL", 981, -0.97, 0.107, 0.14, 0.26, 12.8),
        ("riserR", 982, 0.97, 0.132, 0.21, 0.73, 13.1),
        ("crownpick", 983, 0.12, 0.194, 0.174, 0.37, 15.1),
    ]:
        track(
            name,
            {
                "extends": f"m8-gojira layers.0.pickup={pickup} layers.0.pick={grip} layers.0.scrape=.24 layers.0.click=.33 fx.0.gain=.64 fx.0.sag=.52 fx.0.presence=.67 fx.1.blend={blend}",
                "synth": {"pitch": mod(0, "expr.drawbar", 1), "amp": "1ms 0 1 17ms"},
            },
            gain,
            pan,
            [
                "hp cutoff=123" if pan == 0.12 else "hp cutoff=67",
                "filter kind=peak cutoff=1720 gain=2dB q=1.12",
                "lp cutoff=6790",
            ],
            seed=seed,
        )
    track(
        "column",
        inline(
            "Round core of the step",
            "1ms 97ms .77 18ms",
            [
                "sine",
                "tri ratio=2.001 level=-4dB",
                "pulse width=.23 ratio=1.999 level=-10dB",
            ],
            pitch=mod(0, "expr.drawbar", 1),
        ),
        -2.3,
        0,
        ["hp cutoff=35", "lp cutoff=635"],
        seed=984,
    )
    track(
        "grain",
        inline(
            "Wire buzz against the lower octave",
            "2ms 61ms .69 16ms",
            [
                {"wave": "saw", "name": "worm", "level": "-4dB"},
                {
                    "wave": "pulse",
                    "width": 0.26,
                    "sync": "worm",
                    "semi": mod(11, "expr.knurl", 17),
                },
                "saw ratio=2.002 level=-4dB",
            ],
            filters=[{"kind": "lp", "cutoff": mod(910, "expr.knurl", 2.2), "q": 1.36}],
        ),
        0.8,
        0.09,
        [
            "hp cutoff=88",
            "distbox kind=shredmaster gain=.56 tone=.61 mid=.54 tight=.42 mix=.55",
            "lp cutoff=4800",
        ],
        seed=985,
    )
    track(
        "pipe",
        inline(
            "Unwind the wire into the slide",
            "9ms 225ms .83 23ms",
            [
                "saw",
                "saw ratio=1.006 level=-4dB",
                "pulse width=.23 ratio=.501 level=-4dB",
                {
                    "wave": "pulse",
                    "width": 0.18,
                    "level": mod("-17dB", "expr.knurl", 11),
                },
            ],
            filters=[{"kind": "lp", "cutoff": mod(811, "expr.knurl", 2.34), "q": 1.75}],
            pitch=mod(0, "expr.drawbar", 1),
        ),
        -1.5,
        -0.24,
        [
            "hp cutoff=152",
            "lp cutoff=5390",
            "reverb kind=room decay=.39s mix=.15 predelay=14ms",
        ],
        seed=986,
    )
    track(
        "tread", "metal-kit-phys", 8.1, 0, ["hp cutoff=36", "lp cutoff=3430"], seed=987
    )
    track(
        "heelcap",
        "metal-kit-phys",
        6.3,
        0.12,
        ["hp cutoff=90", "lp cutoff=4310"],
        seed=988,
    )
    for tr in tracks:
        name = tr["name"]
        if name in (
            "nutL",
            "nutR",
            "gnash",
            "glow",
            "alarm",
            "bowL",
            "bowR",
            "turbine",
            "pawL",
            "pawR",
            "motor",
            "left",
            "right",
        ):
            # Choke one nasal tail. Give the second one to
            # the round bass, not the double.
            tr.setdefault("auto", {})["palms"] = {
                "points": [
                    ["0b", 0],
                    ["63.13b", 0],
                    ["63.21b", 1],
                    ["63.47b", 1],
                    ["63.5b", 0],
                    ["63.609b", 0],
                    ["63.703b", 1],
                    ["63.98b", 1],
                    ["64b", 0],
                    ["64.12b", 0],
                    ["64.24b", 0.87],
                    ["64.67b", 0.87],
                    ["64.74b", 0],
                ]
            }
            tr.setdefault("fx", []).append(
                {
                    "type": "gain",
                    "gain": mod(
                        "0dB",
                        "auto.palms",
                        -29 if name not in ("left", "right", "pawL", "pawR") else -13,
                    ),
                }
            )
        if name in (
            "left",
            "right",
            "bass",
            "kick",
            "clock",
            "motor",
            "piston",
            "coil",
        ):
            tr.setdefault("auto", {})["landings"] = {
                "points": [
                    ["0b", 0],
                    ["99.94b", 0],
                    ["100b", 0.55],
                    ["100.32b", 0.55],
                    ["100.4b", 1],
                    ["101.74b", 1],
                    ["101.99b", 0.16],
                    ["103.95b", 0.16],
                    ["103.97b", 0],
                    ["107.88b", 0],
                    ["108.38b", 0.63],
                    ["108.52b", 1],
                    ["109.91b", 1],
                    ["110b", 0.26],
                    ["111.89b", 0.26],
                    ["111.99b", 0],
                ]
            }
            tr.setdefault("fx", []).append(
                {
                    "type": "gain",
                    "gain": mod(
                        "0dB",
                        "auto.landings",
                        -15 if name in ("coil", "piston", "clock") else -24,
                    ),
                }
            )
    # A hard choke on G, then let the F# die away more slowly
    # on bass alone. Lighten the first quarter's ringing double.
    choke = [
        ["0b", 0],
        ["63.139b", 0],
        ["63.192b", 1],
        ["63.461b", 1],
        ["63.493b", 0],
        ["63.727b", 0],
        ["63.895b", 0.47],
        ["63.974b", 0.47],
        ["63.998b", 0],
    ]
    stairwell = [["0b", 0]]
    for bar in range(25, 29):
        if bar == 26:
            # The low C needs a whole sixteenth of daylight.
            for off, g in ((-15, 0), (-11, 2.22), (-0.6, 2.22), (0, 0)):
                stairwell.append([f"{bar * 4 + off / 48:.8f}b", g])
            continue
        for s in (0, 3, 4, 6, 8, 10, 11, 12, 14) if bar < 28 else (0,):
            depth = 1.18 if s in (3, 6, 8, 11, 14) else 0.95
            for off, g in ((-10, 0), (-7.6, depth), (-0.65, depth), (0, 0)):
                stairwell.append([f"{bar * 4 + (s * S + off) / 48:.8f}b", g])
    track(
        "barrel",
        "metal-kit-phys",
        9.7,
        0.34,
        [
            "hp cutoff=48",
            "filter kind=peak cutoff=167 q=1.2 gain=3dB",
            "lp cutoff=6250",
        ],
        seed=1141,
    )
    track(
        "drain",
        "metal-kit-phys",
        8.6,
        -0.42,
        ["hp cutoff=61", "lp cutoff=5180"],
        seed=1142,
    )
    track(
        "cuff", "metal-kit-phys", 6.8, 0, ["hp cutoff=38", "lp cutoff=4530"], seed=1143
    )
    for name, pan, blend, seed in [
        ("bladeL", -0.95, 0.72, 1144),
        ("bladeR", 0.94, 0.29, 1145),
    ]:
        track(
            name,
            {
                "extends": "m8-gojira layers.0.pick=.168 layers.0.pickup=.094 layers.0.scrape=.13 layers.0.click=.27 fx.0.gain=.67 fx.0.sag=.37 fx.0.presence=.62 fx.1.blend="
                + str(blend),
                "synth": {"pitch": mod(0, "expr.twist", 1), "amp": "1ms 0 1 15ms"},
            },
            12.1,
            pan,
            [
                "hp cutoff=86",
                "filter kind=peak cutoff=1930 q=.87 gain=2.7dB",
                "lp cutoff=5870",
            ],
            seed=seed,
        )
    track(
        "bootleg",
        inline(
            "Hard stop under the octave",
            "1ms 95ms .8 17ms",
            ["sine", "tri ratio=2 level=-7dB", "sine ratio=3 level=-11dB"],
        ),
        5.7,
        0,
        ["hp cutoff=33", "lp cutoff=1120"],
        seed=1146,
    )
    track(
        "bellow",
        inline(
            "Octave saw with the blade",
            "1ms 58ms .71 13ms",
            [
                "tri",
                {"wave": "saw", "name": "pawl", "level": "-4dB"},
                {
                    "wave": "pulse",
                    "width": 0.29,
                    "sync": "pawl",
                    "semi": mod(7, "expr.gravel", 23),
                },
            ],
            pitch=mod(0, "expr.twist", 1),
            filters=[{"kind": "lp", "cutoff": mod(832, "expr.gravel", 2.4), "q": 1.38}],
        ),
        -0.7,
        0.07,
        [
            "hp cutoff=123",
            "distbox kind=shredmaster gain=.69 tight=.51 mid=.58 mix=.63 tone=.66",
            "lp cutoff=3990",
        ],
        seed=1147,
    )
    track(
        "spoke",
        inline(
            "Pitched metal under each tom",
            "1ms 82ms .23 23ms",
            [
                "sine",
                "tri ratio=1.47 level=-7dB",
                {
                    "wave": "sine",
                    "ratio": 3.51,
                    "level": mod("-24dB", "expr.gravel", 19),
                },
                "sine ratio=1.014 level=-4dB",
            ],
            pitch=mod(0, "expr.twist", 1),
        ),
        2.4,
        -0.29,
        [
            "hp cutoff=69",
            "filter kind=peak cutoff=503 q=.84 gain=2dB",
            "lp cutoff=3580",
        ],
        seed=1148,
    )

    for tr in tracks:
        name = tr["name"]
        if name not in (
            "bass",
            "ash",
            "motor",
            "left",
            "right",
            "ironL",
            "ironR",
            "jaw",
            "grit",
            "clock",
            "tail",
            "iron",
            "crash",
            "boot",
            "kick",
            "release",
        ):
            continue
        gone = name in ("bass", "ash", "motor")
        metal = name in ("clock", "tail", "iron", "crash")
        amount = (
            -54 if gone else -20 if metal else -5 if name in ("kick", "boot") else -12
        )
        strength = 0.09 if gone else 0.88 if metal else 0.35
        # Take the bass out before the octave. Keep the foot on four.
        pts = [
            ["0b", 0],
            ["455.85b", 0],
            ["456b", strength],
            ["467.94b", strength],
            ["468b", strength if gone else 1],
            ["473.96b", strength if gone else 1],
            ["474b", 1],
            ["479.83b", 1],
            ["480b", 0],
        ]
        tr.setdefault("auto", {})["hollowed"] = {"points": pts}
        tr.setdefault("fx", []).append(
            {"type": "gain", "gain": mod("0dB", "auto.hollowed", amount)}
        )
    # The bass hole opens on the drum answer. Close the
    # room behind it and fling the doors open on the octave.
    for tr in tracks:
        if tr["name"] not in ("spoke", "barrel", "cuff"):
            continue
        tr.setdefault("auto", {})["backwall"] = {
            "points": [
                ["0b", 0],
                ["473.9b", 0],
                ["474b", 0.34],
                ["474.82b", 0.34],
                ["475b", 1],
                ["479.91b", 1],
                ["480b", 0],
            ]
        }
        tr.setdefault("fx", []).append(
            {
                "type": "gain",
                "gain": mod(
                    "0dB", "auto.backwall", -4 if tr["name"] == "cuff" else -21
                ),
            }
        )
    tumble = [["0b", 0]]
    for bar in range(114, 121):
        slots = (
            (0, 3, 4, 6, 8)
            if bar == 120
            else (0, 2, 3, 4, 5, 6, 8, 9, 11, 12, 14)
            if bar % 2
            else (0, 3, 4, 6, 8, 10, 11, 12, 14)
        )
        for s in slots:
            h = (
                1.52
                if bar == 119 and s == 6
                else 1.1
                if s in (0, 3, 6, 8, 11, 14)
                else 0.74
            )
            for off, y in ((-10.8, 0), (-7.3, h), (-0.74, h), (0, 0)):
                tumble.append([f"{4 * bar + (s * 12 + off) / 48:.8f}b", y])
    wake = [
        ["0b", 0],
        ["479.91b", 0],
        ["480b", 1],
        ["480.68b", 1],
        ["482b", 0.68],
        ["482.41b", 0],
    ]
    for name, seed, pan, blend, gain in [
        ("rackL", 988, -0.98, 0.17, 14.1),
        ("rackR", 989, 0.96, 0.81, 14.6),
        ("flag", 990, 0.48, 0.33, 11.1),
    ]:
        track(
            name,
            {
                "extends": "m8-gojira layers.0.pick=.17 layers.0.pickup=.155 layers.0.scrape=.12 layers.0.click=.34 fx.0.gain=.67 fx.0.sag=.28 fx.0.presence=.74 fx.1.blend="
                + str(blend),
                "synth": {"amp": "1ms 0 1 9ms", "pitch": mod(0, "expr.clutchbend", 1)},
            },
            gain,
            pan,
            [
                "hp cutoff=225" if name == "flag" else "hp cutoff=68",
                "filter kind=peak cutoff=2310 q=.88 gain=2.4dB",
                "lp cutoff=6810",
            ],
            seed=seed,
        )
    track(
        "rail",
        inline(
            "Pickup on the low string, under the octave",
            "2ms 124ms .78 23ms",
            ["sine", "tri ratio=1.997 level=-3dB", "pulse width=.17 level=-11dB"],
            pitch=mod(0, "expr.clutchbend", 1),
        ),
        5.1,
        0,
        ["hp cutoff=29", "lp cutoff=791"],
        seed=991,
    )
    track(
        "splitter",
        inline(
            "Short sweep on a single tooth",
            "1ms 124ms .72 13ms",
            [
                {"wave": "saw", "name": "stem", "level": "-5dB"},
                {
                    "wave": "pulse",
                    "width": 0.28,
                    "sync": "stem",
                    "ratio": 1.5,
                    "semi": mod(0, "expr.rake", 18.7),
                },
                "tri ratio=.997 level=-4dB",
            ],
            pitch=mod(0, "expr.clutchbend", 1),
            filters=[{"kind": "lp", "cutoff": mod(640, "expr.rake", 3.2), "q": 1.22}],
        ),
        1.5,
        -0.23,
        [
            "hp cutoff=127",
            "distbox kind=guvnor gain=.39 tight=.63 tone=.49 mix=.42",
            "lp cutoff=5810",
        ],
        seed=992,
    )
    track(
        "rattle",
        inline(
            "A hard octave off the pick",
            "1ms 66ms .39 13ms",
            [
                "sine",
                "tri ratio=1.991 level=-4dB",
                {"wave": "saw", "ratio": 3.032, "level": mod("-18dB", "expr.rake", 15)},
            ],
            pitch=mod(0, "expr.clutchbend", 1),
        ),
        0.33,
        -0.56,
        ["hp cutoff=255", "lp cutoff=7600"],
        seed=993,
    )
    track(
        "crusher",
        "metal-kit-phys",
        8.9,
        0,
        ["hp cutoff=31", "lp cutoff=4710"],
        seed=994,
    )
    track(
        "hammerhead",
        "metal-kit-phys",
        10.3,
        0.11,
        ["hp cutoff=153", "lp cutoff=7700"],
        seed=995,
    )
    for tr in tracks:
        name = tr["name"]
        if name not in (
            "left",
            "right",
            "bass",
            "clock",
            "motor",
            "alarm",
            "coil",
            "hookline",
            "ironL",
            "ironR",
            "jaw",
            "ash",
            "grit",
            "release",
            "tail",
            "toms",
        ):
            continue
        a = (
            0.27
            if name in ("alarm", "coil", "hookline")
            else 0.49
            if name in ("clock", "tail", "toms")
            else 1
        )
        z = 0 if name in ("hookline", "bass", "toms") else a
        points = [
            ["0b", 0],
            ["375.82b", 0],
            ["376b", -0.19 if name == "alarm" else -0.08 if name == "coil" else a],
            ["377.42b", -0.19 if name == "alarm" else -0.08 if name == "coil" else a],
            ["377.53b", -0.13 if name == "alarm" else -0.32 if name == "coil" else a],
            ["378.4b", -0.13 if name == "alarm" else -0.32 if name == "coil" else a],
            ["378.47b", -0.31 if name == "alarm" else -0.34 if name == "coil" else a],
            ["378.76b", -0.31 if name == "alarm" else -0.34 if name == "coil" else a],
            ["378.84b", -0.19 if name == "alarm" else a],
            ["379b", a],
            ["379.95b", a],
            ["380b", a * 0.46],
            ["382.96b", a * 0.46],
            ["383b", a],
            ["383.86b", a],
            ["384b", 0],
            ["407.83b", 0],
            ["408b", a * 0.62],
            ["409.41b", a * 0.62],
            ["409.72b", a],
            ["410.45b", -0.14 if name == "alarm" else a],
            ["410.62b", -0.29 if name == "alarm" else a],
            ["410.72b", a * 0.54],
            ["413.47b", a * 0.54],
            ["413.73b", a],
            ["414.48b", a],
            ["414.72b", z],
            ["415.89b", z],
            ["416b", 0],
        ]
        tr.setdefault("auto", {})["choked"] = {"points": points}
        tr.setdefault("fx", []).append(
            {"type": "gain", "gain": mod("0dB", "auto.choked", -19.7)}
        )
    skylight = [["0b", 0]]
    for b, slots in (
        (94, (0, 3, 4, 6, 8, 10, 11, 12, 14)),
        (95, (0, 4, 6, 8, 12)),
        (102, (0, 3, 4, 6, 7, 8, 10, 12, 14)),
        (103, (0, 4, 7, 8, 12)),
    ):
        for s in slots:
            strength = 1.97 if s == 10 else 1.25 if s % 4 == 0 else 0.87
            for off, h in ((-10, 0), (-5, strength), (-0.85, strength), (0, 0)):
                skylight.append(
                    [f"{b * 4 + (s * 12 + int(s in (4, 12)) + off) / 48:.8f}b", h]
                )
    # Open the middle after the cabs. Keep the snare, the light
    # ticking across the gap, then just the exposed descending toms.
    for tr in tracks:
        name = tr["name"]
        if name not in (
            "left",
            "right",
            "pawL",
            "pawR",
            "bowL",
            "bowR",
            "ram",
            "turbine",
            "motor",
            "arc",
            "boot",
            "hoof",
            "kick",
            "bass",
            "crash",
            "tail",
            "hide",
        ):
            continue
        depth = -39 if name not in ("tail", "kick", "boot", "hoof", "crash") else -17
        tr.setdefault("auto", {})["latched"] = {
            "points": [
                ["0b", 0],
                # Keep the first chord grinding behind the double.
                ["80.86b", 0],
                ["81b", 1],
                ["93.88b", 1],
                ["93.99b", 0],
            ]
        }
        tr.setdefault("fx", []).append(
            {"type": "gain", "gain": mod("0dB", "auto.latched", depth)}
        )
    # Keep all six tom strikes. Shut the rings, not the attack,
    # after the last floor tom and let the wide G take over.
    for tr in tracks:
        if tr["name"] in ("hide", "toms"):
            name = "latched" if tr["name"] == "hide" else "choked"
            at = 5 if name == "latched" else 1
            tr["auto"][name]["points"][at:at] = [
                ["95.82b", 0],
                ["95.91b", 1],
                ["96.42b", 1],
                ["96.56b", 0],
            ]
    for side, pan in enumerate((-0.93, 0.94)):
        track(
            ("biteL", "biteR")[side],
            {
                "extends": "m8-gojira layers.0.pick=.12 layers.0.pickup=.123 layers.0.scrape=.135 layers.0.click=.35 fx.0.gain=.69 fx.0.sag=.26 fx.0.presence=.71 fx.1.blend="
                + str((0.2, 0.79)[side]),
                "synth": {"amp": "1ms 0 1 6ms", "pitch": mod(0, "expr.yank", 1)},
            },
            14.7 + 0.45 * side,
            pan,
            [
                "hp cutoff=72",
                "filter kind=peak cutoff=396 q=.92 gain=-4.3dB",
                "lp cutoff=6010",
            ],
            seed=941 + side,
        )
    track(
        "wiretap",
        {
            "extends": "m8-clean-2 layers.0.pick=.142 layers.0.pickup=.161 fx.0.mix=.03 fx.1.mix=0 fx.2.mix=.04",
            "synth": {"amp": "1ms 0 1 12ms", "pitch": mod(0, "expr.yank", 1)},
        },
        12.8,
        -0.31,
        [
            "hp cutoff=129",
            "distbox kind=shredmaster gain=.58 tone=.47 mid=.68 tight=.51 mix=.58",
            "lp cutoff=5690",
        ],
        seed=943,
    )
    track(
        "breaker",
        inline(
            "The short across the battery",
            "1ms 89ms .86 13ms",
            ["sine", "tri ratio=2.003 level=-2dB", "saw ratio=.994 level=-6dB"],
            pitch=mod(0, "expr.yank", 1),
        ),
        5.9,
        0,
        [
            "hp cutoff=28",
            "distbox kind=guvnor gain=.45 tight=.62 tone=.46 mix=.33",
            "lp cutoff=916",
        ],
        seed=944,
    )
    track(
        "solenoid",
        inline(
            "Steel reed across the contacts",
            "1ms 104ms .73 7ms",
            [
                {"name": "pin", "wave": "pulse", "width": 0.38, "level": "-3dB"},
                {"wave": "saw", "sync": "pin", "semi": mod(8, "expr.volts", 25)},
                "saw ratio=2.006 level=-4dB",
            ],
            pitch=mod(0, "expr.yank", 1),
            filters=[{"kind": "lp", "cutoff": mod(520, "expr.volts", 3.52), "q": 1.09}],
        ),
        0.26,
        0.12,
        [
            "hp cutoff=75",
            "distbox kind=shredmaster gain=.63 tone=.62 mid=.53 tight=.52 mix=.68",
            "lp cutoff=6110",
        ],
        seed=945,
    )
    track(
        "brasstooth",
        inline(
            "Short falling lip of the opening siren",
            "3ms 144ms .66 21ms",
            [
                "saw unison=3 detune=.117 spread=.62",
                "saw ratio=.5 level=-3dB",
                "pulse ratio=2 width=.31 level=-12dB",
            ],
            pitch=mod(0, "expr.yank", 1),
            filters=[{"kind": "lp", "cutoff": mod(798, "expr.valve", 2.52), "q": 1.27}],
        ),
        -3.8,
        0.23,
        [
            "zplane kind=metal morph=.42 freq=.46 q=.53 drive=.31 spread=.54 mix=.41",
            "hp cutoff=157",
            "lp cutoff=6130",
        ],
        seed=946,
    )
    track(
        "clog", "metal-kit-phys", 7.9, 0, ["hp cutoff=38", "lp cutoff=5100"], seed=947
    )
    track(
        "stemhit",
        "metal-kit-phys",
        5.9,
        0.05,
        ["hp cutoff=128", "lp cutoff=9720"],
        seed=948,
    )
    # Keep the dry kit and clock. Thin only the box and mute
    # the old reed body behind the new reply. No clock changes.
    for tr in tracks:
        tag = tr["name"]
        if tag not in (
            "biteL",
            "biteR",
            "solenoid",
            "breaker",
            "brasstooth",
            "head",
            "rim",
            "stemhit",
        ):
            continue
        amount = {
            "head": -8.8,
            "rim": -6.8,
            "stemhit": -7.4,
            "brasstooth": -9.8,
            "breaker": -7.7,
            "solenoid": -9,
        }.get(tag, -12)
        tr.setdefault("auto", {})["recoil"] = {
            "points": [
                ["0b", 0],
                ["79.98b", 0],
                ["80.01b", 1],
                ["81.82b", 1],
                ["81.96b", 0],
                ["83.88b", 0],
                ["83.98b", 1],
                ["91.72b", 1],
                ["91.98b", 0],
            ]
        }
        tr.setdefault("fx", []).append(
            {"type": "gain", "gain": mod("0dB", "auto.recoil", amount)}
        )
    for side, pan in enumerate((-0.95, 0.93)):
        track(
            ("coilL", "coilR")[side],
            {
                "extends": "m8-gojira layers.0.pick=.137 layers.0.pickup=.152 layers.0.scrape=.057 layers.0.click=.21 fx.0.gain=.76 fx.0.sag=.31 fx.0.presence=.71 fx.1.blend="
                + str((0.23, 0.84)[side]),
                "synth": {"amp": "1ms 0 1 8ms", "pitch": mod(0, "expr.turnkey", 1)},
            },
            14.7 + side * 0.56,
            pan,
            [
                "hp cutoff=62",
                "filter kind=peak cutoff=361 q=.86 gain=-4.4dB",
                "lp cutoff=6910",
            ],
            seed=951 + side,
        )
    track(
        "switchback",
        inline(
            "Grind under the open fifth",
            "1ms 155ms .89 11ms",
            ["tri", "sine ratio=2.001 level=-3dB", "saw ratio=1.004 level=-9dB"],
            pitch=mod(0, "expr.turnkey", 1),
        ),
        2.1,
        0,
        [
            "hp cutoff=29",
            "distbox kind=shredmaster gain=.34 mid=.46 tone=.44 tight=.49 mix=.45",
            "lp cutoff=921",
        ],
        seed=953,
    )
    track(
        "thud",
        inline(
            "Short low bend on the ringing picks",
            "1ms 52ms .3 8ms",
            ["sine", "tri ratio=1.99 level=-5dB"],
            pitch=mod(0, "expr.turnkey", 1),
        ),
        1.7,
        0,
        ["hp cutoff=33", "lp cutoff=440"],
        seed=954,
    )
    track(
        "quench",
        inline(
            "Close the throat beneath the backbeat",
            "1ms 123ms .78 12ms",
            [
                {"wave": "tri", "name": "gear", "level": "-3dB"},
                {"wave": "saw", "sync": "gear", "semi": mod(3, "expr.knurl", 19)},
                "pulse width=.27 ratio=.999 level=-4dB",
            ],
            pitch=mod(0, "expr.turnkey", 1),
            filters=[{"kind": "lp", "cutoff": mod(471, "expr.knurl", 2.42), "q": 0.92}],
        ),
        -2.2,
        -0.24,
        ["hp cutoff=123", "lp cutoff=3800"],
        seed=955,
    )
    track(
        "beak",
        inline(
            "The motor sings the falling line through a short steel horn",
            "2ms 99ms .73 10ms",
            [
                {"wave": "saw", "name": "blade", "level": "-2dB"},
                {
                    "wave": "pulse",
                    "width": 0.32,
                    "sync": "blade",
                    "semi": mod(2, "expr.call", 17),
                },
                "tri ratio=.502 level=-4dB",
            ],
            pitch=mod(0, "expr.turnkey", 1),
            filters=[{"kind": "lp", "cutoff": mod(750, "expr.call", 2.05), "q": 1.37}],
        ),
        0.16,
        0.31,
        [
            "hp cutoff=124",
            "filter kind=peak cutoff=1205 q=1.24 gain=2.7dB",
            "lp cutoff=6380",
        ],
        seed=956,
    )
    track(
        "snapback",
        "metal-kit-phys",
        9.75,
        -0.05,
        [
            "hp cutoff=171",
            "filter kind=peak cutoff=466 q=.86 gain=-6.6dB",
            "filter kind=peak cutoff=3250 q=.76 gain=4.1dB",
            "lp cutoff=10400",
        ],
        seed=957,
    )
    teethmarks = [["0b", 0]]
    for b in (20, 21, 22, 23):
        for s in (0, 1, 3, 6, 8, 9, 10, 11, 13) if b < 23 else (0, 3, 6, 8):
            depth = 1.17 if s in (0, 1, 3, 6, 8) else 0.92
            if b == 20 and s <= 3:
                depth = 0.38 if s == 1 else 0
            elif s == 1:
                depth = 0.73
            elif b == 21 and s == 10:
                depth = 1.85
            for off, h in ((-10, 0), (-6, depth), (-0.64, depth), (0, 0)):
                teethmarks.append(
                    [f"{b * 4 + (s * S + int(s == 8) + off) / 48:.8f}b", h]
                )
    for tr in tracks:
        voice = tr["name"]
        if voice in ("snare", "rim", "tail"):
            tr.setdefault("auto", {})["snareback"] = {
                "points": [
                    ["0b", 0],
                    ["469.87b", 0],
                    ["469.98b", 1],
                    ["470.32b", 1],
                    ["470.41b", 0],
                    ["473.87b", 0],
                    ["473.98b", 1],
                    ["474.32b", 1],
                    ["474.41b", 0],
                ]
            }
            tr.setdefault("fx", []).append(
                {
                    "type": "gain",
                    "gain": mod(
                        "0dB", "auto.snareback", 4.6 if voice != "tail" else 2.95
                    ),
                }
            )
        if voice not in (
            "left",
            "right",
            "bass",
            "ironL",
            "ironR",
            "motor",
            "ash",
            "jaw",
            "grit",
            "bladeL",
            "bladeR",
            "bellow",
            "release",
            "lead",
            "return",
            "iron",
            "spike",
            "spoke",
        ):
            continue
        backoff = (
            -1.3
            if voice in ("bass", "ash", "bellow")
            else -17
            if voice in ("lead", "motor", "spoke")
            else -23
        )
        tr.setdefault("auto", {})["hookspace"] = {
            "points": [
                ["0b", 0],
                ["463.948b", 0],
                ["464b", 1],
                ["465.97b", 1],
                ["466.05b", 0],
                ["467.94b", 0],
                ["468b", 1],
                ["477.84b", 1],
                ["477.98b", 0],
            ]
        }
        tr.setdefault("fx", []).append(
            {"type": "gain", "gain": mod("0dB", "auto.hookspace", backoff)}
        )
    for n_side, n_pan in enumerate((-0.93, 0.94)):
        track(
            ("hookL", "hookR")[n_side],
            {
                "extends": "m8-gojira layers.0.pick=.14 layers.0.pickup=.16 layers.0.scrape=.09 layers.0.click=.25 fx.0.gain=.73 fx.0.sag=.24 fx.0.presence=.71 fx.1.blend="
                + str((0.16, 0.79)[n_side]),
                "synth": {"amp": "1ms 0 1 8ms", "pitch": mod(0, "expr.yank", 1)},
            },
            14.5 + 0.4 * n_side,
            n_pan,
            [
                "hp cutoff=64",
                "filter kind=peak cutoff=360 q=.8 gain=-4.2dB",
                "lp cutoff=6920",
            ],
            seed=960 + n_side,
        )
    track(
        "gearbox",
        inline(
            "The hanging low note inside each pair",
            "1ms 117ms .71 12ms",
            ["sine", "tri ratio=2.003 level=-1dB", "saw ratio=1.002 level=-9dB"],
            pitch=mod(0, "expr.yank", 1),
        ),
        3.7,
        0,
        ["hp cutoff=34", "lp cutoff=970"],
        seed=962,
    )
    track(
        "piton",
        {
            "extends": "m8-clean-2 fx.0.mix=.04 fx.1.mix=0 fx.2.mix=.03 layers.0.pick=.17 layers.0.pickup=.12",
            "synth": {"amp": "1ms 0 1 5ms", "pitch": mod(0, "expr.yank", 1)},
        },
        12.5,
        -0.18,
        [
            "hp cutoff=192",
            "distbox kind=guvnor gain=.44 tone=.66 tight=.68 mix=.7",
            "lp cutoff=7140",
        ],
        seed=963,
    )
    track(
        "gunner", "metal-kit-phys", 7.9, 0, ["hp cutoff=37", "lp cutoff=6700"], seed=964
    )
    track(
        "howl",
        inline(
            "A horn falls through the octave as the low pair lets go",
            "2ms 87ms .71 9ms",
            [
                {"wave": "saw", "name": "reedbar", "level": "-1dB"},
                {
                    "wave": "pulse",
                    "width": 0.31,
                    "sync": "reedbar",
                    "semi": mod(3, "expr.bore", 24),
                },
                "tri ratio=.499 level=-3dB",
            ],
            pitch=mod(0, "expr.yank", 1),
            filters=[{"kind": "lp", "cutoff": mod(660, "expr.bore", 2.54), "q": 1.4}],
        ),
        0.43,
        0.23,
        [
            "hp cutoff=105",
            "filter kind=peak cutoff=1140 q=.87 gain=2.7dB",
            "lp cutoff=5960",
        ],
        seed=965,
    )
    track(
        "sawback",
        {
            "extends": "m8-gojira layers.0.pick=.12 layers.0.pickup=.155 layers.0.scrape=.114 fx.0.gain=.62 fx.1.blend=.64",
            "synth": {"amp": "1ms 0 1 8ms", "pitch": mod(0, "expr.yank", 1)},
        },
        9.3,
        -0.37,
        ["hp cutoff=137", "lp cutoff=4790"],
        seed=966,
    )
    # Chop the sustained wall after the cabs, keeping the slide's clock.
    for forge in tracks:
        forge_name = forge["name"]
        if forge_name not in (
            "left",
            "right",
            "ironL",
            "ironR",
            "motor",
            "bass",
            "ash",
            "grit",
            "jaw",
            "kick",
            "boot",
            "clock",
            "lead",
            "alarm",
            "tail",
            "snare",
            "rim",
        ):
            continue
        forge_db = {
            "clock": -5,
            "tail": -6,
            "snare": 6.4,
            "rim": 5.3,
            "lead": -8,
            "alarm": -6,
            "kick": -6,
            "boot": -6,
            "ironL": -12.5,
            "ironR": -12.5,
            "left": -14,
            "right": -14,
        }.get(forge_name, -27)
        forge.setdefault("auto", {})["crucible"] = {
            "points": [
                ["0b", 0],
                ["353.74b", 0],
                ["353.99b", 1],
                ["359.93b", 1],
                ["360b", 0],
                ["361.74b", 0],
                ["361.99b", 1],
                ["365.92b", 1],
                ["365.99b", 0],
            ]
        }
        forge.setdefault("fx", []).append(
            {"type": "gain", "gain": mod("0dB", "auto.crucible", forge_db)}
        )
    for forge_side, forge_pan in enumerate((-0.97, 0.96)):
        track(
            ("dropL", "dropR")[forge_side],
            {
                "extends": "m8-gojira layers.0.pick=.135 layers.0.pickup=.14 layers.0.scrape=.16 layers.0.click=.28 fx.0.gain=.79 fx.0.sag=.18 fx.0.presence=.7 fx.1.blend="
                + str((0.13, 0.84)[forge_side]),
                "synth": {"amp": "1ms 0 1 20ms", "pitch": mod(0, "expr.rakefall", 1)},
            },
            18.5 + 0.4 * forge_side,
            forge_pan,
            [
                "hp cutoff=58",
                "filter kind=peak cutoff=348 q=.84 gain=-4dB",
                "lp cutoff=7430",
            ],
            seed=970 + forge_side,
        )
    track(
        "sump",
        inline(
            "Falling pedal under the staircase",
            "1ms 100ms .72 12ms",
            ["sine", "tri ratio=2.003 level=-2dB", "saw ratio=1.002 level=-8dB"],
            pitch=mod(0, "expr.rakefall", 1),
        ),
        7.2,
        0,
        ["hp cutoff=33", "lp cutoff=990"],
        seed=972,
    )
    track(
        "thresher",
        inline(
            "The rising scrape inside the falling chug",
            "1ms 92ms .77 11ms",
            [
                {"wave": "saw", "name": "crownwheel", "level": "-1dB"},
                {"wave": "saw", "sync": "crownwheel", "semi": mod(7, "expr.burr", 32)},
                "pulse width=.37 ratio=2.007 level=-4dB",
            ],
            pitch=mod(0, "expr.rakefall", 1),
            filters=[{"kind": "lp", "cutoff": mod(725, "expr.burr", 2.41), "q": 1.06}],
        ),
        3.4,
        -0.05,
        [
            "hp cutoff=72",
            "distbox kind=guvnor gain=.48 tone=.64 tight=.71 mix=.68",
            "lp cutoff=5900",
        ],
        seed=973,
    )
    track(
        "bootjack",
        "metal-kit-phys",
        8.7,
        0,
        ["hp cutoff=37", "lp cutoff=6810"],
        seed=974,
    )
    for wc in tracks:
        w_db = {
            "coil": -28,
            "catch": -8,
            "left": -7,
            "right": -7,
            "motor": -9,
            "bass": -6,
            "clock": -2,
            "kick": 5.1,
            "snare": 4.8,
            "bypass": 1.8,
            "alarm": -8,
            "piston": -6,
        }.get(wc["name"])
        if w_db is None:
            continue
        wc.setdefault("auto", {})["winch"] = {
            "points": [
                ["0b", 0],
                ["103.95b", 0],
                ["104b", 1],
                ["107.91b", 1],
                ["107.99b", 0],
                ["111.94b", 0],
                ["111.99b", 1],
                ["115.89b", 1],
                [
                    "115.99b",
                    0 if wc["name"] in ("left", "right", "bass", "motor") else 1,
                ],
                [
                    "117.29b",
                    0 if wc["name"] in ("left", "right", "bass", "motor") else 1,
                ],
                ["117.46b", 1],
                ["119.89b", 1],
                ["119.99b", 0],
            ]
        }
        wc.setdefault("fx", []).append(
            {"type": "gain", "gain": mod("0dB", "auto.winch", w_db)}
        )
    for wind, arm in enumerate(("drumL", "drumR")):
        track(
            arm,
            {
                "extends": "m8-gojira layers.0.pick=.13 layers.0.pickup=.145 layers.0.scrape=.15 layers.0.click=.35 fx.0.gain=.8 fx.0.sag=.18 fx.0.presence=.75 fx.1.blend="
                + str((0.11, 0.88)[wind]),
                "synth": {"amp": "1ms 0 1 9ms", "pitch": mod(0, "expr.haul", 1)},
            },
            14.9 + wind * 0.35,
            (-0.96, 0.98)[wind],
            [
                "hp cutoff=62",
                "filter kind=peak cutoff=403 q=.9 gain=-4dB",
                "lp cutoff=7250",
            ],
            seed=1347 + wind,
        )
    track(
        "haulage",
        inline(
            "Low cable, fast release",
            "2ms 123ms .76 7ms",
            ["sine", "tri ratio=2.003 level=-1dB", "saw ratio=3.007 level=-7dB"],
            pitch=mod(0, "expr.haul", 1),
        ),
        5.3,
        0,
        ["hp cutoff=34", "lp cutoff=1210"],
        seed=1349,
    )
    track(
        "livewire",
        inline(
            "Tearing answer in the octave",
            "1ms 130ms .84 10ms",
            [
                {"wave": "saw", "name": "winchpin"},
                {"wave": "saw", "sync": "winchpin", "semi": mod(7, "expr.spool", 29)},
                "pulse width=.27 ratio=2.005 level=-5dB",
            ],
            pitch=mod(0, "expr.haul", 1),
            filters=[{"kind": "lp", "cutoff": mod(480, "expr.spool", 2.88), "q": 1.28}],
        ),
        4.2,
        0.11,
        [
            "hp cutoff=126",
            "distbox kind=guvnor gain=.45 tone=.66 tight=.58 mix=.64",
            "lp cutoff=5870",
        ],
        seed=1350,
    )
    track(
        "throatpick",
        {
            "extends": "m8-clean-2 fx.0.mix=.04 fx.1.mix=0 fx.2.mix=.03 layers.0.pick=.14 layers.0.pickup=.19",
            "synth": {"amp": "1ms 0 1 6ms", "pitch": mod(0, "expr.haul", 1)},
        },
        12.4,
        -0.22,
        [
            "hp cutoff=172",
            "distbox kind=guvnor gain=.47 tone=.56 tight=.62 mix=.76",
            "lp cutoff=5260",
        ],
        seed=1351,
    )
    track(
        "flyboot",
        "metal-kit-phys",
        10.1,
        0,
        ["hp cutoff=35", "lp cutoff=6030"],
        seed=1352,
    )
    track(
        "crankrim",
        "metal-kit-punch",
        9.2,
        0,
        ["hp cutoff=120", "lp cutoff=7410"],
        seed=1353,
    )
    for copper_voice in tracks:
        if copper_voice["name"] != "arc":
            continue
        copper_voice.setdefault("auto", {})["slack"] = {
            "points": [
                ["0b", 0],
                ["255.97b", 0],
                ["256.135b", 0],
                ["256.22b", 1],
                ["258.13b", 1],
                ["258.54b", 0],
            ]
        }
        copper_voice.setdefault("fx", []).append(
            {"type": "gain", "gain": mod("0dB", "auto.slack", -19)}
        )
    track(
        "shortwire",
        inline(
            "core below the tear",
            "1ms 149ms .79 7ms",
            ["tri", "sine ratio=2.004 level=-3dB", "saw ratio=1.002 level=-8dB"],
            pitch=mod(0, "expr.fray", 1),
        ),
        -1.6,
        0,
        ["hp cutoff=36", "lp cutoff=1270"],
        seed=2011,
    )
    track(
        "oxide",
        inline(
            "fold the top of the bass down through the filter",
            "1ms 86ms .74 7ms",
            [
                {"name": "filing", "wave": "saw"},
                {
                    "wave": "pulse",
                    "width": 0.37,
                    "sync": "filing",
                    "semi": mod(1, "expr.burnish", 25),
                },
                "saw ratio=1.994 level=-5dB",
            ],
            pitch=mod(0, "expr.fray", 1),
            filters=[
                {"kind": "lp", "cutoff": mod(465, "expr.burnish", 3.11), "q": 1.46}
            ],
        ),
        -1.4,
        0.07,
        [
            "hp cutoff=101",
            "distbox kind=guvnor gain=.49 tight=.69 tone=.6 mix=.68",
            "lp cutoff=5820",
        ],
        seed=2012,
    )
    track(
        "wirebrush",
        {
            "extends": "m8-gojira layers.0.scrape=.29 layers.0.pick=.157 layers.0.pickup=.194 layers.0.click=.26 fx.0.gain=.68 fx.0.presence=.71 fx.1.blend=.27",
            "synth": {"amp": "1ms 0 1 9ms", "pitch": mod(0, "expr.fray", 1)},
        },
        7.3,
        -0.55,
        ["hp cutoff=87", "lp cutoff=6520"],
        seed=2013,
    )
    track(
        "shunt",
        {
            "extends": "m8-clean-2 fx.0.mix=.03 fx.1.mix=0 fx.2.mix=.015 layers.0.pick=.161 layers.0.pickup=.137",
            "synth": {"amp": "1ms 0 1 9ms", "pitch": mod(0, "expr.fray", 1)},
        },
        5.9,
        0.55,
        [
            "hp cutoff=132",
            "distbox kind=guvnor gain=.36 tight=.58 tone=.51 mix=.71",
            "lp cutoff=4350",
        ],
        seed=2014,
    )
    # No chorus or room behind the answer: clear the anvil.
    track(
        "dryline",
        {
            "extends": "m8-clean-2 fx.0.mix=0 fx.1.mix=0 fx.2.mix=0 layers.0.pick=.161 layers.0.pickup=.137",
            "synth": {"amp": "1ms 0 1 9ms", "pitch": mod(0, "expr.fray", 1)},
        },
        5.9,
        0.55,
        [
            "hp cutoff=132",
            "distbox kind=guvnor gain=.36 tight=.58 tone=.51 mix=.71",
            "lp cutoff=4350",
        ],
        seed=2014,
    )
    # Keep the returning player's first pick independent of the muted answer.
    brush = next(t for t in tracks if t["name"] == "wirebrush")
    track("brushback", brush["patch"], 7.3, -0.55, brush["fx"], seed=2013)
    for stem, source, gain, pan, seed in [
        ("striker", "oxide", 2.7, -0.04, 2031),
        ("anode", "shortwire", 1.7, 0.04, 2032),
        ("throwL", "wirebrush", 10.9, -0.8, 2033),
        ("throwR", "dryline", 10.8, 0.81, 2034),
        ("snapcoil", "oxide", 3.3, -0.02, 2041),
        ("snarl", "shortwire", 1.9, 0.03, 2042),
        ("runnerL", "wirebrush", 11.2, -0.84, 2043),
        ("runnerR", "dryline", 11.3, 0.84, 2044),
        ("retort", "oxide", 3.5, 0.04, 2051),
        ("flyback", "shortwire", 2.5, -0.01, 2052),
        ("feedL", "wirebrush", 11.8, -0.91, 2053),
        ("feedR", "wirebrush", 11.6, 0.89, 2054),
        ("stokeL", "dropL", 11.4, -0.77, 2061),
        ("stokeR", "dropR", 9.2, 0.77, 2062),
        ("draught", "sump", 2.5, 0.02, 2063),
    ]:
        pickup = next(t for t in tracks if t["name"] == source)
        track(stem, pickup["patch"], gain, pan, pickup["fx"], seed=seed)
    # Post-FX so the time-based amp chains keep running. Restore the
    # downbeat before both guitars and the alarm land on the F sharp.
    for tr in tracks:
        if tr["name"] in (
            "left",
            "right",
            "bass",
            "motor",
            "ironL",
            "ironR",
            "jaw",
            "ash",
            "grit",
            "release",
        ):
            tr.setdefault("auto", {})["blackout"] = {
                "points": [
                    ["0b", 0],
                    ["391.94b", 0],
                    ["392b", 1],
                    ["399.91b", 1],
                    ["399.995b", 0],
                ]
            }
            tr.setdefault("fx", []).append(
                {"type": "gain", "gain": mod("0dB", "auto.blackout", -76)}
            )
        if tr["name"] == "lead":
            # One short E with the last G, then a sixteenth of air.
            tr.setdefault("auto", {})["snip"] = {
                "points": [
                    ["0b", 0],
                    ["399.62b", 0],
                    ["399.71b", 1],
                    ["399.988b", 1],
                    ["400b", 0],
                ]
            }
            tr.setdefault("fx", []).append(
                {"type": "gain", "gain": mod("0dB", "auto.snip", -40)}
            )
    track(
        "relay",
        inline(
            "One low answer before the amps come back",
            "1ms 126ms .72 11ms",
            [
                "sine level=-5dB",
                {"wave": "saw", "name": "carrier", "level": "-1dB"},
                {
                    "wave": "pulse",
                    "width": 0.38,
                    "sync": "carrier",
                    "semi": mod(3, "expr.swipe", 25),
                    "level": "-3dB",
                },
            ],
            pitch=mod(0, "expr.throw", 1),
            filters=[
                {"kind": "lp", "cutoff": mod(1080, "expr.swipe", 1.92), "q": 1.06}
            ],
        ),
        -7.2,
        0,
        [
            "hp cutoff=43",
            "distbox kind=guvnor gain=.75 tone=.62 tight=.68 mix=.72",
            "filter kind=peak cutoff=1530 q=1.16 gain=3.2dB",
            "lp cutoff=5900",
        ],
        seed=2071,
    )
    # Keep the old amps running on their own clocks. Back off the
    # high exchange while the low hands play it in reverse order.
    for player in tracks:
        if player["name"] in ("alarm", "hookline"):
            player["auto"] = dict(player.get("auto", {}))
            player["auto"]["freightcut"] = {
                "points": [
                    ["0b", 0],
                    ["415.99b", 0],
                    ["416.12b", 1],
                    ["431.89b", 1],
                    ["431.995b", 0],
                ]
            }
            player["fx"] = [
                *player.get("fx", []),
                {"type": "gain", "gain": mod("0dB", "auto.freightcut", -4)},
            ]
    for key, rig, level, where, roll in (
        ("windlass", "dropL", 12.5, -0.73, 2131),
        ("freight", "dropR", 17.9, 0.66, 2132),
        ("coupler", "sump", 0.4, 0, 2133),
        ("swarf", "thresher", 2.4, 0.12, 2134),
    ):
        cabinet = next(t for t in tracks if t["name"] == rig)
        track(key, cabinet["patch"], level, where, list(cabinet["fx"]), seed=roll)
    # The old layers finish on the same clock. Clear space after
    # the effects and leave the lone A G# E pickup above the gap.
    for player in tracks:
        shade = {
            "left": -38,
            "right": -38,
            "bass": -42,
            "motor": -29,
            "ironL": -54,
            "ironR": -54,
            "ash": -54,
            "jaw": -54,
            "boot": -7,
            "arc": 3.3,
            "snare": 2.6,
            "rim": 2.6,
            "clock": 2.9,
            "tail": 1.2,
        }.get(player["name"])
        if shade is not None:
            player["auto"] = dict(player.get("auto", {}))
            player["auto"]["crankcut"] = {
                "points": [
                    ["0b", 0],
                    ["432.39b", 0],
                    ["432.63b", 1],
                    ["445.96b", 1],
                    ["446.44b", 0],
                ]
            }
            player["fx"] = [
                *player.get("fx", []),
                {"type": "gain", "gain": mod("0dB", "auto.crankcut", shade)},
            ]
    for key, rig, level, where, roll in (
        ("shearL", "dropL", 15.7, -0.84, 2261),
        ("shearR", "dropR", 16.9, 0.78, 2262),
        ("deadrise", "sump", 3.1, 0, 2263),
        ("recoilSaw", "thresher", 1.1, 0.09, 2264),
        ("strut", "bootjack", 2.9, 0, 2265),
    ):
        cabinet = next(t for t in tracks if t["name"] == rig)
        rack = list(cabinet["fx"])
        if key in ("shearL", "shearR"):
            rack = [
                "hp cutoff=65",
                "distbox kind=shredmaster gain=.52 mid=.34 tone=.61 tight=.66 mix=.33",
                "filter kind=peak cutoff=1890 q=.86 gain=2.9dB",
                "filter kind=peak cutoff=357 q=1.08 gain=-2.7dB",
                "lp cutoff=6640",
            ]
        track(key, cabinet["patch"], level, where, rack, seed=roll)
    assert not lanes
    return {
        "meta": {
            "title": "Dead Man's Switch",
            "track": 2,
            "artist": "chirpers",
            "album": "Rated for Violence",
        },
        "about": "Three clenched downstrokes. The switch opens and the current plays the riff without the band.",
        "tempo": BPM,
        "event_stable": True,
        "ceiling": "-1.1dB",
        "tail": "4s",
        "tracks": tracks,
        "buses": {
            "kit": {
                "fx": [
                    "compressor threshold=-18dB ratio=3 attack=12ms release=74ms makeup=3dB",
                    "hp cutoff=32",
                    "filter kind=peak cutoff=398 q=1.2 gain=-2.8dB",
                    "reverb kind=room decay=0.47s mix=0.064 predelay=11ms",
                ]
            }
        },
        "master": {
            "auto": {
                "breath": {"points": breath},
                # Make the low G a ghost, not a fourth downstroke.
                # Keep the pick length, back the whole band off as one.
                "snip": {"points": snip},
                "hand": {"points": hand},
                "gallop": {"points": cut},
                "brake": {"points": fallgate},
                "lands": {"points": lands},
                "climb": {"points": climb},
                "catchpoints": {"points": catchpoints},
                "stairwell": {"points": stairwell},
                "choke": {"points": choke},
                "tumble": {"points": tumble},
                "wake": {"points": wake},
                "skylight": {"points": skylight},
                "teethmarks": {"points": teethmarks},
                "load": {
                    "points": [
                        ["0b", 1],
                        ["95b", 1],
                        ["96b", 0],
                        ["127.9b", 0],
                        ["128b", 1],
                        ["239b", 1],
                        ["240b", 0],
                        ["271.75b", 0],
                        ["272b", 1],
                        ["331b", 1],
                        ["332b", 0],
                        ["335.75b", 0],
                        ["336b", 0.6],
                        ["344b", 1],
                        ["491b", 1],
                        ["492b", 0],
                    ]
                },
                "ghost": {
                    "points": [
                        ["0b", 0],
                        ["209.49b", 0],
                        ["209.54b", 1],
                        ["209.70b", 1],
                        ["209.75b", 0],
                    ]
                },
                "close": {
                    "points": [
                        ["0b", 0],
                        ["448b", 0],
                        ["448.125b", 1],
                        ["488b", 1],
                        ["492b", 0.6],
                        ["496b", 0],
                    ]
                },
            },
            "fx": [
                "hp cutoff=29",
                "filter kind=peak cutoff=315 q=1 gain=-2dB",
                "compressor threshold=-14dB ratio=1.75 attack=28ms release=94ms makeup=2dB",
                {
                    "type": "filter",
                    "kind": "lowshelf",
                    "cutoff": 140,
                    "gain": mod("0dB", "auto.load", 3.3),
                },
                {
                    "type": "filter",
                    "kind": "highshelf",
                    "cutoff": 1700,
                    "gain": mod("0dB", "auto.load", -2.6),
                },
                "gain gain=6.7dB",
                "limiter ceiling=-1.3dB release=94ms",
                {"type": "gain", "gain": mod("0dB", "auto.close", 1.18)},
                {"type": "gain", "gain": mod("0dB", "auto.breath", -3.8)},
                {"type": "gain", "gain": mod("0dB", "auto.ghost", -5.4)},
                {"type": "gain", "gain": mod("0dB", "auto.snip", -14)},
                {"type": "gain", "gain": mod("0dB", "auto.hand", -6.1)},
                {"type": "gain", "gain": mod("0dB", "auto.gallop", -5.6)},
                {"type": "gain", "gain": mod("0dB", "auto.brake", -6.2)},
                {"type": "gain", "gain": mod("0dB", "auto.lands", -5.6)},
                {"type": "gain", "gain": mod("0dB", "auto.climb", -6.2)},
                {"type": "gain", "gain": mod("0dB", "auto.catchpoints", -5.7)},
                {"type": "gain", "gain": mod("0dB", "auto.stairwell", -5.8)},
                {"type": "gain", "gain": mod("0dB", "auto.choke", -19)},
                {"type": "gain", "gain": mod("0dB", "auto.tumble", -5.8)},
                {"type": "gain", "gain": mod("0dB", "auto.wake", 1.75)},
                {"type": "gain", "gain": mod("0dB", "auto.skylight", -5.47)},
                {"type": "gain", "gain": mod("0dB", "auto.teethmarks", -5.66)},
            ],
        },
    }


if __name__ == "__main__":
    out = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).resolve().parents[3] / "songs/chirpers17-t2.yaml"
    )
    out.write_text(json.dumps(build(), indent=2) + "\n")
