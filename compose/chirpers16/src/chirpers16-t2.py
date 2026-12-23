"""The Rain Index 02: Up the Downpipe. A bass line climbing against gravity."""

import json
import math
import sys
from collections import defaultdict
from pathlib import Path

BPM = 168
Q = 24  # ticks per quarter; straight, half-sixteenth and triplet cuts share a grid
BAR = 4 * Q
FORM = [
    ("roof", 8),
    ("run", 24),
    ("spray", 16),
    ("lift", 24),
    ("air", 16),
    ("runback", 24),
    ("overflow", 20),
    ("drain", 4 + 6 * 3 // 2),
]
END = sum(n for _, n in FORM) * BAR
# Upper structures stay in close position while the floor moves.
CHORD = {
    "B": ("B1", "F#2", "D3,F#3,A3,C#4"),
    "G": ("G1", "D2", "F#3,A3,B3,D4"),
    "D": ("D2", "A2", "F#3,A3,C#4,E4"),
    "F": ("F#1", "C#2", "E3,A3,C#4,F#4"),
    "E": ("E2", "B2", "G3,B3,D4,F#4"),
    "A": ("A1", "E2", "G3,B3,C#4,E4"),
    "C": ("C#2", "G2", "E3,G3,B3,D4"),
    "H": ("A1", "E2", "F#3,A3,B3,D4"),
}
CHANGES = {
    "roof": "DHBGBGEA",
    "run": "BGDHEGFA",
    "spray": "EGBCGDFH",
    "lift": "GDHBEGFA",
    "air": "EECGDDHH",
    "runback": "BGDHEGFA",
    "overflow": "GDHBEGFAEGFA",
    "drain": "BGDH",
}
# The opener falls by 3,2,3,2 semitones. Its mirror rises in the sub.
RISE = ("B1", "D2", "E2", "G2", "A2")
# Four-bar breath; hold the ninth across the snare. The second version turns up
# instead of down and leaves the resolution to the bass.
CALL = [
    ((0, "F#4", 32), (39, "A4", 8), (48, "C#5", 39)),
    ((6, "B4", 22), (36, "A4", 7), (46, "F#4", 32), (84, "D4", 8)),
    ((0, "E4", 40), (54, "F#4", 10), (69, "A4", 23)),
    ((12, "E4", 12), (30, "C#4", 44)),
]
ANSWER = [
    ((0, "B4", 23), (30, "A4", 13), (48, "D5", 43)),
    ((0, "C#5", 21), (24, "A4", 12), (42, "F#4", 29), (78, "E4", 10)),
    ((6, "F#4", 16), (27, "A4", 6), (36, "B4", 30), (72, "C#5", 14)),
    ((0, "B4", 34), (42, "A4", 17), (66, "E5", 23)),
]
KICKS = [
    (0, 10),
    (0, 7, 11),
    (0, 3, 10),
    (2, 8, 13),
    (0, 6, 9),
    (0, 10, 14),
    (0, 7, 10),
    (0, 5, 11),
]
SNARES = [(4, 12), (4, 14), (4, 12), (4, 11), (4, 13), (4, 12), (4, 12), (4, 10)]


# An octave per two bars. The five notes of the bass ascent are not on a
# regular grid: hit each one at the instant the moving pitch passes through it.
def scene(name):
    i = [key for key, _ in FORM].index(name)
    return sum(n for _, n in FORM[:i]) * BAR


TURN = 2 * BAR
AIR = scene("air")
BREAK = scene("overflow")
STEPS = tuple(n * TURN // 12 for n in (0, 3, 5, 8, 10))


def lane(points):
    return {"points": [[f"{t / Q:g}b", v] for t, v in points]}


def ride(name, value, amount):
    return {"value": value, "mod": [{"src": "auto." + name, "amount": amount}]}


def fly(notes):
    # Four turns out of the water. The plucks climb in register, thinning
    # to B, E and A. At the next B, give the note back to the sub.
    for turn in range(4):
        at = AIR + TURN * turn
        for i, (off, note) in enumerate(zip(STEPS, RISE, strict=True)):
            if turn == 3 and i % 2:
                continue
            pitch = note[:-1] + str(int(note[-1]) + turn + 1)
            notes["rung"].append((at + off, pitch, 22 if i in (0, 2) else 15, 0.8 - i * 0.042))
    notes["coil"].append((AIR, "B3", TURN * 4, 0.72))

    # Seed the staircase at the first gear change. The answer comes on the
    # other side of the second stop. The shrinking gaps open back out.
    for at in (scene("spray"), BREAK):
        for i, off in enumerate((0, 6, 15, 27, 42)):
            drum = "stick" if i % 2 else "chest"
            notes[drum].append((at + off, "B2" if drum == "chest" else "B3", 5, 0.68 + 0.06 * i))
    for turn in range(4):
        at = BREAK + turn * TURN
        for i, off in enumerate(STEPS):
            if turn or i >= 2:
                drum = "chest" if (turn + i) % 2 else "stick"
                notes[drum].append((at + off, "B2" if drum == "chest" else "B3", 6, 0.81))
                if turn > 0 and i in (0, 2, 4):
                    notes["rung"].append(
                        (at + off, RISE[i][:-1] + str(int(RISE[i][-1]) + 4 - turn), 13, 0.68)
                    )
    # Strip the old harmony and floor from the moving pitch. Put the break
    # back in, one piece at a time, after both five-note stops.
    for name in ("pipe", "vellum", "air", "reed", "wood", "glass", "wick"):
        notes[name][:] = [e for e in notes[name] if not AIR <= e[0] < AIR + TURN * 4]
    for name in ("kick", "snare", "hats", "skid", "ghost", "stitch", "zip"):
        for at, length in ((scene("spray"), BAR), (BREAK, 2 * TURN)):
            notes[name][:] = [e for e in notes[name] if not at <= e[0] < at + length]
    # Let a big low skin pull against the four. Every seventh sixteenth,
    # including the ones where the rim has dropped out. Give the last
    # two bars of each run back to the stop. The return inverts the accent.
    for name in ("roof", "run", "runback", "lift"):
        at = scene(name)
        length = (dict(FORM)[name] - 2) * BAR
        for k, start in enumerate(range(at, at + length, 7 * Q // 4)):
            if name == "lift" and start < at + 4 * BAR:
                continue
            high = (k % 4 == 1) ^ (name == "runback")
            notes["chest"].append((start, "D3" if high else "B2", 7, 0.86 if high else 0.74))
    # Behind the second throw, keep the sub for a bar, then drop it. The
    # stick line opens out under falling metal. The kick takes the five
    # offsets from the bass. Bring the reed back with the snare.
    for name in ("air", "vellum", "reed", "wick", "glass", "wood"):
        notes[name][:] = [e for e in notes[name] if not BREAK <= e[0] < BREAK + 2 * TURN]
    notes["pipe"][:] = [e for e in notes["pipe"] if not BREAK + BAR <= e[0] < BREAK + TURN]
    for i, off in enumerate((0, 18, 42, 60, 78)):
        notes["kick"].append((BREAK + TURN + off, "k", 6, 0.95 - 0.04 * i))
    # Leave the kit and the seven-step pings for two bars before the glide.
    for name in ("pipe", "vellum", "reed", "air", "zip"):
        notes[name][:] = [e for e in notes[name] if not AIR - TURN <= e[0] < AIR]
    # Give the seven its own break. After a bar of skin and stick,
    # keep the hats in four, but let the low drum take every seventh
    # sixteenth. Strip the harmony back to glass. Four long bass notes
    # arrive at widening intervals before the regular line returns.
    spray = scene("spray")
    lift = scene("lift")
    for name in ("pipe", "vellum", "zip", "kick", "snare"):
        until = lift if name in ("kick", "vellum") else spray + 8 * BAR
        notes[name][:] = [e for e in notes[name] if not spray <= e[0] < until]
    for step, note in zip((1, 4, 8, 13), ("E2", "B1", "C#2", "A1"), strict=True):
        notes["pipe"].append((spray + step * 7 * Q // 4, note, Q * 3, 0.64))
    for j, at in enumerate(range(spray, lift - BAR, 7 * Q // 4)):
        if at >= spray + BAR:
            notes["kick"].append((at, "k", 6, 0.96 if j % 4 == 0 else 0.82))
            if j % 4 in (0, 3):
                notes["stick"].append((at + 3 * Q // 4, "E3", 5, 0.74))
    # A two-bar plucked tune in the gap above the kick.
    for i in range(4):
        for j, note in enumerate(("E4", "B3", "C#4", "A3", "F#3")):
            if i == 2 and j in (0, 1):
                continue
            off = (0, 42, 72, 102, 150)[j]
            notes["rung"].append((spray + i * TURN + off, note, 26 if j % 2 else 16, 0.7))
    # Open up from the two-bar pluck into the full eight bars of reed.
    # Let the old snare count the first four bars in half time.
    for name in ("pipe", "zip", "vellum"):
        notes[name][:] = [e for e in notes[name] if not lift - BAR <= e[0] < lift]
    landing = AIR + 4 * TURN
    notes["pipe"][:] = [e for e in notes["pipe"] if not landing <= e[0] < landing + BAR]
    notes["pipe"].append((landing, "B1", Q * 2, 0.71))


def score(events):
    cursor = 0
    tokens = []
    for start, key, length, vel in sorted(events):
        assert cursor <= start < start + length <= END, (cursor, start, key, length)
        if start > cursor:
            tokens.append(f"R/{(start - cursor) / Q:.9f}b")
        tokens.append(f"{key}/{length / Q:.9f}b@{vel:.3f}")
        cursor = start + length
    if cursor < END:
        tokens.append(f"R/{(END - cursor) / Q:.9f}b")
    return " ".join(tokens)


BOW = (52, 47, 49, 45, 42)  # E3 B2 C#3 A2 F#2
HIGH = (47, 52, 50, 54, 57)  # Turn the intervals upside down about the opening pair.
SEVEN = Q * 7 // 4


def horsehair():
    # A bow catches and releases. Each slip here is a few milliseconds
    # of the real low skin: the last of the five opening drum strokes.
    # Move the contact point through the attack as the arm comes back.
    heads = []
    bps = BPM / 60
    for start, phrase in ((scene("spray"), BOW), (BREAK, HIGH)):
        skin = (start + SEVEN) / Q
        t = (start + 2 * SEVEN) / Q
        for lap in range(2):
            for i, (midi, width) in enumerate(zip(phrase, (2, 1, 2, 1, 2), strict=True)):
                freq = 440 * 2 ** ((midi - 69) / 12)
                span = width * SEVEN / Q
                dur = span - 0.19
                x = 0
                while x < dur:
                    u = x / dur
                    direction = 1 - u if (i + lap) % 2 else u
                    # Approach the note flat, vibrato on long strokes.
                    vibrato = 0.14 * math.sin(2 * math.pi * 5.1 * x / bps) * u
                    step = bps / (freq * 2 ** ((vibrato - 0.35 * math.exp(-x * 15)) / 12))
                    # Set the bow closer to the bridge on the way back.
                    # A wide scan bends short notes sharp or flat.
                    source = skin + (0.0012 + 0.00064 * direction + 0.004 * lap) * bps
                    pressure = min(1, x / 0.26, (dur - x) / 0.17) * (
                        0.73 + 0.27 * math.sin(math.pi * u)
                    )
                    # On the second pass the hand changes pressure at
                    # 3 + 2 + 2, not on the kit's offbeats.
                    if lap:
                        phase = x % 1.75
                        off = phase - (0 if phase < 0.75 else 0.75 if phase < 1.25 else 1.25)
                        pressure *= (0.4 + 0.75 * math.exp(-off * 5)) * max(
                            0.24, min(1, (1.21 - phase) * 6)
                        )
                    heads.append(
                        {
                            "at": f"{t + x:.9f}b",
                            "from": f"{source:.9f}b",
                            "len": "3ms" if lap else "4.8ms",
                            "fade": ".61ms" if lap else "1.3ms",
                            "level": round((0.53 if lap else 0.25) * pressure, 5),
                            "pan": round(0.67 * (2 * direction - 1), 4),
                        }
                    )
                    x += step
                t += span
    return {
        "fx": [
            "width width=0",
            {"type": "rollscore", "dry": 0, "gestures": heads},
            "hp cutoff=54",
            "lp cutoff=2250",
            "reverb kind=chamber decay=0.94s mix=0.23 predelay=18ms",
            "gain gain=-1dB",
            "filter kind=peak cutoff=346Hz q=1.2 gain=-4dB",
        ]
    }


def rosin():
    # The fourth strike in the break is the stick. Draw a shorter line
    # from its tip in the gaps of the second phrase, in contrary motion.
    heads = []
    bps = BPM / 60
    for start, phrase in ((scene("spray"), HIGH), (BREAK, BOW)):
        source = (start + 27) / Q
        t = (start + 10 * SEVEN) / Q
        for i, (midi, width) in enumerate(zip(phrase, (2, 1, 2, 1, 2), strict=True)):
            rate = 440 * 2 ** ((midi + 12 - 69) / 12)
            for j in range(width):
                # One pair of fingers answers three changes of pressure.
                x = 0
                while x < 0.63:
                    u = x / 0.63
                    heads.append(
                        {
                            "at": f"{t + 1 + x:.9f}b",
                            "from": f"{source + 0.0012 * bps:.9f}b",
                            "len": "2.3ms",
                            "fade": ".54ms",
                            "tone": 0.62,
                            "level": round(0.68 * (1 - u) ** 0.68 * min(1, x / 0.04), 5),
                            "pan": (0.47 if start < BREAK else -0.69) * (-1) ** (i + j),
                        }
                    )
                    x += bps / rate
                t += SEVEN / Q
    return {
        "fx": [
            "width width=0",
            {"type": "rollscore", "dry": 0, "gestures": heads},
            "hp cutoff=174",
            "lp cutoff=3200",
            "gain gain=7dB",
            "filter kind=peak cutoff=306Hz q=1.4 gain=-2dB",
        ]
    }


FORK = BREAK + 4 * TURN
SPINE = (2, 1, 2, 1, 2)
SPAN = sum(SPINE) * SEVEN
LOCK = FORK + 2 * SPAN
BACK = FORK + 4 * TURN


def pick_up(notes):
    # Leave the floor and the snare in. Two pipes share the tune
    # for fourteen beats before the reed takes the stick up an octave.
    for k, events in notes.items():
        start = (
            FORK
            if k in ("reed", "halo", "glass", "wood", "air", "vellum", "stitch", "zip")
            else LOCK
        )
        events[:] = [e for e in events if not start <= e[0] < BACK]
    t = FORK + SPAN
    for w, key in zip(SPINE, ("E5", "B4", "C#5", "A4", "F#4"), strict=True):
        notes["reed"].append((t, key, w * SEVEN - 6, 0.85))
        t += w * SEVEN


def split():
    # Freeze overlaps two half-windows. In 320 frames its second
    # harmonic at 48 kHz is 600 Hz, near the stick's first partial.
    hit = FORK - TURN + STEPS[3]
    catch = hit + 1
    centre = []
    sides = []
    pressure = [(0, 0), (FORK - 6, 0)]
    t = FORK

    def finger(mid, gap):
        for line, value in ((centre, (mid - 200) / 500), (sides, 0.5 + gap / 800)):
            if not line:
                line.append((0, value))
            line.extend([(t - 4, line[-1][1]), (t + 1, value)])

    for turn in range(2):
        for i, width in enumerate(SPINE):

            def hz(m):
                return 440 * 2 ** ((m + 12 - 69) / 12)

            # Start with the two earlier stick parts. On the second
            # lap read the other hand backwards, one octave higher.
            a = hz(BOW[i])
            b = hz(HIGH[i]) if not turn else hz(HIGH[-1 - i] + 12)
            finger((a + b) / 2, (a - b) / 2)
            length = SEVEN * width
            pressure.extend([(t - 2, 0.65), (t + 3, 1), (t + length - 6, 0.938)])
            t += length
    # With four beats left, replace the whole kit by seven swells.
    finger(440 * 2 ** (2 / 12), 7 * BPM / 60 / 8)
    pressure.extend([(LOCK - 2, 0.81), (LOCK + 6, 1), (BACK - 5, 1), (BACK + 1, 0)])
    return {
        "auto": {
            "valves": lane(centre),
            "bore": lane(sides),
            "bloom": lane(
                [
                    (0, 0.28),
                    (FORK + SPAN - 6, 0.28),
                    (FORK + SPAN + 4, 0),
                    (LOCK - 4, 0),
                    (LOCK + 3, 1),
                    (BACK, 1),
                ]
            ),
            "lean": lane(
                [(0, 0), (FORK + SPAN - 4, 0), (FORK + SPAN + 1, 1), (LOCK - 4, 1), (LOCK + 1, 0)]
            ),
            "mouth": lane(
                [
                    (0, 0.89),
                    (FORK + SPAN - 5, 0.89),
                    (FORK + SPAN + 3, 1),
                    (LOCK - 6, 1),
                    (LOCK + 4, 0.08),
                    (BACK, 0.08),
                ]
            ),
            "breath": lane(pressure),
            "catch": lane([(0, 0), (catch - 1, 0), (catch, 1), (BACK + 4, 1), (BACK + 5, 0)]),
        },
        "fx": [
            "width width=0",
            {"type": "freeze", "hold": ride("catch", 0, 1), "size": "6.675ms", "mix": 1},
            "filter kind=bp cutoff=600Hz q=13",
            "filter kind=bp cutoff=600Hz q=13",
            {"type": "freqshift", "kind": "bode", "shift": ride("valves", -400, 500), "mix": 1},
            {"type": "freqshift", "kind": "dual", "shift": ride("bore", -400, 800), "mix": 1},
            {"type": "width", "width": ride("mouth", 0, 1.23), "mono_below": 0},
            {"type": "gain", "gain": ride("breath", "-120dB", 103)},
            "drive drive=0.22 mix=0.5",
            {"type": "gain", "gain": ride("bloom", "-29dB", 11)},
            {"type": "pan", "pan": ride("lean", 0, 0.24)},
            "hp cutoff=152",
            "lp cutoff=3280",
        ],
    }


def ratchet(tracks):
    # Take the last snare before the kit stops. Keep its wires moving
    # under the four empty beats, but let the beating stick open them.
    struck = LOCK - Q // 2 + 1
    loop = struck + 2
    tr = tracks["snare"]
    tr.setdefault("sends", {})["wires"] = "0dB"
    end = BACK + 4 * BAR
    hang = lane([(0, 0), (loop - 1, 0), (loop, 1), (end, 1), (end + 1, 0)])
    drum = {
        "auto": {
            "hang": hang,
            "arc": lane(
                [
                    (0, 0),
                    (BACK, 0),
                    (BACK + BAR, 1),
                    (BACK + 2 * BAR, 0),
                    (BACK + 3 * BAR, 1),
                    (end, 0),
                ]
            ),
        },
        "fx": [
            {"type": "freeze", "size": "19ms", "hold": ride("hang", 0, 1)},
            "hp cutoff=850",
            {"type": "filter", "kind": "lp", "cutoff": ride("arc", 2600, 1.8), "q": 2.4},
            "gate threshold=-9.2dB attack=0.3ms hold=1ms release=6ms key=pawl",
            "gain gain=4dB",
        ],
    }
    # A second wire plays the first tune, seven notes then five.
    # Round off the answer to four and three. The tape chooses when it rings.
    rows = []
    bell = []
    arm = []
    keys = {"C#": 1, "D": 2, "E": 4, "F#": 6, "A": 9, "B": 11}
    pitches = [key for bar in CALL + ANSWER[:2] for _, key, _ in bar]
    for i, count in enumerate((7, 5, 4, 3)):
        # Slow the tape with the pitch. Give the final three one beat each.
        speed = max(4, count) / 7
        for j in range(count):
            start = BACK + i * BAR + BAR * j / max(4, count)
            stop = start + BAR / max(4, count)
            note = pitches.pop(0)
            midi = 12 * (int(note[-1]) + 2) + keys[note[:-1]]
            level = (440 * 2 ** ((midi - 69) / 12) - 500) / 700
            for pts, v in ((bell, level), (arm, (i + j) % 2)):
                pts.extend([(start + 0.5, v), (stop - 1, v)])
        rows.append(
            {
                "at": f"{(BACK + i * BAR) / Q:g}b",
                "from": f"{LOCK / Q:g}b",
                "len": "2.99b" if count == 3 else "3.99b",
                "speed": speed,
                "pitch": 12 * math.log2(speed),
                "level": 1,
                "fade": "4ms",
                "tone": 1,
            }
        )
    clock = {
        "gain": "-120dB",
        "fx": ["width width=0", {"type": "rollscore", "dry": 0, "gestures": rows}],
    }
    for name in ("skid", "stitch", "snare"):
        tr = tracks[name]
        tr["out"] = "grate"
    down = {
        "auto": {"step": lane([(0, 0), (BACK - 1, 0), (BACK, 1), (end - 2 * Q, 1), (end - Q, 0)])},
        "gain": ride("step", "0dB", -7),
    }
    assert not pitches
    tracks["snare"]["sends"]["chime"] = "0dB"
    chime = {
        "auto": {"hang": hang, "bell": lane(bell), "arm": lane(arm)},
        "pan": ride("arm", -0.51, 1.02),
        "fx": [
            {"type": "freeze", "size": "19ms", "hold": ride("hang", 0, 1)},
            "gain gain=-62dB",
            *["filter kind=bp cutoff=2529Hz q=34"] * 3,
            "freqshift kind=bode shift=-1200 mix=1",
            {"type": "freqshift", "kind": "bode", "shift": ride("bell", -829, 700), "mix": 1},
            "gate threshold=-9.2dB attack=0.9ms hold=1ms release=8ms key=pawl",
        ],
    }
    source = split()
    source["sends"] = {"pawl": "0dB"}
    # Keep the wooden offbeats across the pitched snare.
    tracks["wood"]["out"] = "ledge"
    lift = {"auto": down["auto"], "gain": ride("step", "0dB", 3.5)}
    return {
        "wires": drum,
        "pawl": clock,
        "split": source,
        "chime": {**chime, "sends": {"siphon": "0dB", "runoff": "0dB"}},
        "grate": down,
        "ledge": lift,
    }


def siphon(tracks):
    head = scene("drain")

    # Carry the three notes of the answer past the kit. Read the same
    # three beats at 3/4, 3/5 and 1/2 speed. The other head starts at
    # the far end, goes backwards and takes the speeds in reverse order.
    def pull(widths, direction):
        length = 0
        reads = []
        for width in widths:
            speed = 3 / width
            reads.append(
                {
                    "at": f"{head / Q + length:g}b",
                    "from": f"{head / Q - (4 if direction == 1 else 1):g}b",
                    "len": f"{width}b",
                    "speed": speed * direction,
                    "pitch": 12 * math.log2(speed),
                    "fade": "7ms",
                    "level": 1,
                }
            )
            length += width
        return {"type": "rollscore", "dry": 0, "gestures": reads}

    for name in ("pipe", "kick", "glass", "vellum"):
        tracks[name]["out"] = "basin"
    end = head + 15 * Q
    # Start on the same E, then open out to two octaves on the last E.
    fan = [(head, 0), (head + Q, 0), (head + 2 * Q, 0.53), (head + 6 * Q, 0.72), (end - Q, 1)]
    return {
        "siphon": {
            "out": "wash",
            "auto": {"fan": lane(fan)},
            "pan": ride("fan", -0.05, -0.73),
            "fx": [pull((4, 5, 6), 1), "width width=0", "gain gain=5dB"],
        },
        # The octave turns the low E at the head of the return into
        # the near unison at the top. Leave the upper note rougher.
        "runoff": {
            "out": "wash",
            "auto": {"fan": lane(fan)},
            "pan": ride("fan", 0.05, 0.67),
            "fx": [
                pull((6, 5, 4), -1),
                "width width=0",
                "gain gain=9dB",
                "wavefold kind=octave folds=.05 symmetry=0 spread=0 mix=1",
                "hp cutoff=560",
                "hp cutoff=560",
                "gain gain=-2dB",
            ],
        },
        "wash": {
            "auto": {"rim": lane([(0, 0), (end, 0), (end + Q // 2, 1)])},
            "fx": [
                "reverb kind=chamber decay=.49s predelay=19ms mix=.12",
                {"type": "gain", "gain": ride("rim", "0dB", -90)},
            ],
        },
        "basin": {
            "auto": {
                "empty": lane([(0, 0), (head, 0), (head + Q // 3, 1), (end - Q // 2, 1), (end, 0)])
            },
            "gain": ride("empty", "0dB", -9),
        },
    }


def wire_notes(source, closed=False):
    # Place a low B nineteen ticks behind each of seven glass notes. Repeat
    # the accents under the run, opening the B into its minor ninth chord.
    pitches = ("B2", "D3", "F#3", "A3", "C#4", "A3", "F#3")
    touches = (0.8, 0.57, 0.68, 0.49, 0.77, 0.62, 0.54)
    rows = [(7 * SEVEN + i * SEVEN + 19, "B2", 12 + i % 3, touches[i]) for i in range(7)]
    for j, (t, n, d, v) in enumerate(source):
        if 2 <= j < 9:
            i = j - 2
            assert t == 8 * BAR + i * SEVEN + 19
            n = "B2" if closed else pitches[i]
            v = touches[i]
            d = 12 + i % 3
        elif j >= 9:
            v = 0.63
        rows.append((t, n, d, v))
    assert len(rows) == 23
    return rows


def wire_patch():
    # The single pitched string shares a tension history with the gourd.
    return {
        "fx": ["gain gain=0.47dB"],
        "synth": {
            "amp": "a=3ms d=196ms s=.67 r=146ms",
            "pitch": ride("pull", 0, 1),
            "layers": [
                {
                    "type": "chamorro",
                    "level": ride("load", "0dB", 11),
                    "chamorro": {
                        "kind": "belembao",
                        "hagatna": 0.06,
                        "sustain": 0.79,
                        "spread": 0.21,
                        "chamorro": ride("shake", 0.19, 1),
                        "bite": ride("wand", 0.54, 1),
                        "latte": ride("mouth", 0.60, 1),
                    },
                },
                {
                    "type": "ks",
                    "ks": {"stretch": 1.7, "tune": True, "blend": ride("catch", 1, 0.01)},
                    "level": ride("twine", "-22dB", 18),
                    "decay": "1.15s",
                    "bright": 0.48,
                },
                {
                    "type": "modal",
                    "modes": "membrane",
                    "strike": 0.64,
                    "semi": -5.9,
                    "decay": "74ms",
                    "bright": 0.55,
                    "level": ride("shell", "-23dB", 20),
                },
                {"type": "noise", "color": "pink", "level": ride("rub", "-48dB", 29)},
            ],
        },
    }


def hand(rows, prior=None, reset=False):
    position = {
        "B2": 0,
        "C#3": 2,
        "D3": 3,
        "E3": 5,
        "G3": 8,
        "F#3": 7,
        "A3": 10,
        "C#4": 14,
        "F#4": 19,
        "G4": 20,
        "A4": 22,
        "B4": 24,
        "C#5": 26,
        "D5": 27,
        "E5": 29,
        "F#5": 31,
    }
    events = []
    energy = 0.0
    phase = 0.0
    aperture = 0.4
    before = 0
    prev = rows[0][0]
    for j, (time, key, dur, velocity) in enumerate(rows):
        gap = time - prev
        prev = time
        stop = position[key]
        if reset or gap > 2 * SEVEN:
            energy = 0.0
            phase = 0.0
            aperture = 0.4
            before = stop
        # A stick meeting a moving string strikes with it or against it.
        seconds = gap * 60 / (BPM * Q)
        cycles = 123.470825 * 2 ** (before / 12) * seconds
        phase = math.remainder(phase + math.tau * cycles, math.tau)
        ring = energy * math.exp(-seconds / 0.91)
        reverse = 1 if j % 2 else -1
        motion = ring * math.cos(phase) * reverse
        shift = (stop - before) / 12
        load = 0.87 * ring - 0.28 * motion - 0.31 + 0.17 * (velocity - 0.56)
        goal = 0.19 + 0.49 * velocity + 0.16 * reverse
        opening = goal + 0.53 * (aperture - goal)
        scrape = 0.17 + 0.24 * abs(shift) + 0.21 * velocity - 0.14 * motion
        tension = 0.13 * motion - 0.26 * shift + 0.1 * ring
        bite = 0.2 + 0.62 * velocity - 0.22 * motion

        def put(dt, l, p, a, b, h, r, c, w, m, time=time):
            events.append(((time + dt) / Q, l, p, a - 0.6, b - 0.54, h - 0.19, r, c, w, m))

        for dt in (-1.3, 0.12):
            put(
                dt,
                load,
                tension,
                opening,
                bite,
                0.035,
                scrape,
                -0.48 * scrape,
                0.21 * motion,
                0.4 * velocity,
            )
        put(
            0.62,
            load * 0.92,
            tension * 0.57,
            opening + 0.08 * reverse,
            bite * 0.88,
            0.045,
            scrape * 0.73,
            -0.11,
            0.13,
            0.28,
        )
        put(
            1.83,
            load * 0.64,
            0.024 + motion * 0.05,
            goal,
            bite * 0.41,
            0.081,
            0.08,
            -0.023,
            0.17 + 0.32 * ring,
            0.03,
        )
        put(3.6, 0.13 * load, -0.035 - 0.04 * shift, goal, 0.14, 0.107, -0.34, 0, 0.24, -0.41)
        if dur > 7:
            for k in range(1, 5):
                u = k / 4
                put(
                    3.6 + u * (dur - 4.1),
                    0.02 * reverse,
                    0.036 * reverse * math.sin(1.5 * math.pi * u),
                    goal + (0.53 - goal) * u,
                    0.12,
                    0.15 + 0.22 * u,
                    -0.68,
                    0,
                    0.14 * u,
                    -0.67,
                )
        put(dur + 2, 0.06 * load, -0.092, 0.29, 0.08, 0.27, -0.58, 0, -0.31, -0.77)
        put(dur + 8, -0.29, -0.12, 0.12, 0.02, 0.05, -0.86, 0, -0.64, -0.93)
        struck = velocity * (0.12 if prior == j else 1)
        energy = 0.89 * struck + 0.21 * ring - 0.09 * motion
        phase = math.atan2(energy * reverse, ring * math.sin(phase))
        before = stop
        aperture = goal + 0.11 * (struck - 0.53)
    names = ("load", "pull", "mouth", "wand", "shake", "rub", "catch", "twine", "shell")
    return {
        k: {"points": [[f"{r[0]:.8f}b", round(r[j], 6)] for r in events]}
        for j, k in enumerate(names, 1)
    }


def glasscuts():
    # The seven glass pings stand still against the low B. Accelerate them
    # on the return: shorten each gap by half a sixteenth. Walk from the left
    # of the gourd to the right, ending at an interval of 4½ sixteenths.
    cuts = []
    for lap in (0, 1):
        t = 7 * SEVEN + 30 if not lap else 8 * BAR + 30
        for i in range(7):
            cuts.append(
                {
                    "from": f"{i * SEVEN / Q + 0.002:.6f}b",
                    "at": f"{t / Q:.6f}b",
                    "len": "0.334b",
                    "pitch": 0,
                    "speed": 1,
                    "pan": round(-0.67 + i * 0.202 if lap else 0.69 - i * 0.106, 3),
                    "fade": "2ms",
                    # The sixth ping meets a fresh glass strike under the duck.
                    "level": 2.91 if lap and i == 5 else (0.87, 0.76, 0.91, 0.76, 0.84, 0.71, 1)[i],
                }
            )
            t += SEVEN - 3 * i * lap
    return cuts


def gutter(tracks, rows):
    old = next(t for t in tracks if t["name"] == "wood")
    old.setdefault("auto", {})["loan"] = {
        "points": [["0b", 0], ["27.5b", 0], ["27.9b", 1], ["56.7b", 1], ["57.15b", 0]]
    }
    old["fx"].insert(0, {"type": "gain", "gain": ride("loan", "0dB", -120)})
    glass = next(t for t in tracks if t["name"] == "glass")
    glass["sends"]["tiles"] = "0dB"
    tracks.append(
        {
            "name": "string",
            "patch": wire_patch(),
            "score": score(rows),
            "auto": {**hand(rows), "front": lane([(0, 0), (60 * Q, 0), (80 * Q, 1)])},
            "gain": ride("front", old["gain"], 4.5),
            "pan": old["pan"],
            "out": "hull",
            "sends": {"eave": "-2dB", "drain": "-3dB", "cistern": "-1dB"},
        }
    )
    wet = []
    bloom = []
    openings = []
    for j, (at, _, dur, _) in enumerate(rows):
        t = at / Q
        edge = t + dur / Q
        close = 0.38 if 160 <= t < 192 else 0.68
        end = j in (2, 6, 8, 13, 15, 19, 22)
        wet.extend(
            [
                (t - 0.05, 0),
                (edge - 0.04, 0),
                (edge + 0.13, 1 if end else 0.22),
                (edge + close, 0.74 if end else 0),
            ]
        )
        bloom.extend(
            [
                (t - 0.05, 0.12),
                (edge, 0.58 if end else 0.25),
                (edge + close - 0.05, 1 if end else 0.39),
            ]
        )
        openings.extend([(t - 0.13, 0), (t - 0.04, 1), (edge + 0.15, 1), (edge + close - 0.11, 0)])

    def lane8(points):
        return {"points": [[f"{t:.8f}b", v] for t, v in points]}

    def wall(ms, pan, hz):
        return {
            "gain": "-9dB",
            "pan": pan,
            "fx": [
                "width width=0",
                "hp cutoff=190",
                f"delay time={ms}ms feedback=.09 tone={hz} mix=1",
            ],
        }

    return {
        "hull": {
            "gain": "1.5dB",
            "fx": [
                "hp cutoff=146",
                "lp cutoff=5900",
                "filter kind=peak cutoff=1400Hz q=1.3 gain=-3dB",
                "compressor threshold=-31dB ratio=1.7 attack=12ms release=69ms",
            ],
        },
        "eave": wall(7.7, -0.86, 3740),
        "drain": wall(26.1, 0.67, 1930),
        "cistern": {
            "auto": {"tip": lane8(wet), "open": lane8(bloom)},
            "gain": ride("tip", "-19dB", 22),
            "fx": [
                "hp cutoff=195",
                {
                    "type": "plate",
                    "kind": "emt140",
                    "decay": ride("open", 0.18, 0.58),
                    "damp": ride("open", 0.69, -0.38),
                    "spread": 0.87,
                    "mix": 1,
                },
                "compressor key=hull threshold=-47dB ratio=7 attack=.8ms release=58ms",
            ],
        },
        "tiles": {
            "gain": "5.5dB",
            "auto": {"gap": lane8(openings)},
            "fx": [
                "width width=0",
                {"type": "rollscore", "dry": 0, "gestures": glasscuts()},
                "hp cutoff=286",
                "reverb kind=chamber decay=.37s mix=.19 predelay=13ms",
                {"type": "gain", "gain": ride("gap", "0dB", -2.2)},
                "compressor key=glass threshold=-36dB ratio=2 attack=4ms release=47ms",
            ],
        },
    }


# The line spans two groups of seven and an intake of two. The third
# note leaps above the first two, hanging on through the bar line.
LIP = ("D4", "C#4", "F#4", "E4", "B3")
TURN_UP = ("D4", "C#4", "F#4", "A4", "G4")
SIGH = (0, 3, 5, 10, 12)
LOW = ("D3", "C#3", "F#3", "E3", "B2")


def cut_down(notes, rows):
    # Take each old scene apart before assigning its new foreground.
    for name, part in notes.items():
        keep = []
        for event in part:
            t = event[0] / Q
            if 16 <= t < 64:
                if name not in ("wood", "ghost") and not (
                    t >= 32 and name in ("kick", "snare", "pipe")
                ):
                    continue
                if name == "ghost" and t >= 17:
                    continue
            if 64 <= t < 120:
                # Keep the break rolling, but swap the pings and chords for
                # holes. The bass takes the first half of each eight bars.
                if name in ("wood", "wick", "glass", "reed", "vellum"):
                    continue
                if (t - 64) % 32 >= 16 and name in ("pipe", "chest", "skid"):
                    continue
                if (t - 64) % 16 >= 13 and name in ("hats", "ghost", "kick"):
                    continue
            if 160 <= t < 192 and name not in ("kick", "stick", "zip", "stitch"):
                continue
            if 192 <= t < 256 and (name not in ("chest", "pipe", "skid", "hats") or t < 208):
                continue
            if 256 <= t < 288 and name not in ("snare", "ghost", "stitch", "kick"):
                continue
            if 320 <= t < 352:
                continue
            if 352 <= t < 416 and name not in ("snare", "hats", "zip", "stitch", "vellum"):
                continue
            if 416 <= t < 440 and name not in ("snare", "kick", "ghost", "hats", "pipe"):
                continue
            keep.append(event)
        part[:] = keep

    # Let the last five closed hats draw one hiss into the first breath.
    notes["hats"][:] = [e for e in notes["hats"] if e[0] < 12 * Q or e[0] >= 16 * Q]
    for j, off in enumerate((0, 12, 31, 36, 48)):
        notes["hats"].append((12 * Q + off, "h", 3, 0.45 + 0.11 * j))
    notes["hats"].append((14 * Q + 12, "oh", 17, 0.91))

    def play(part, t, n, length, v):
        notes[part].append((round(t * Q), n, round(length * Q), v))

    def pluck(t, n, v):
        rows.append((round(t * Q), n, 11 if 160 <= t < 192 else 16, v))

    reads = []
    for j, start in enumerate((16, 32, 48, 80, 192, 208, 224, 240, 320, 416)):
        rate = 2 if start == 320 else 1
        shape = TURN_UP if start in (32, 208, 240) else LIP
        for i, off in enumerate(SIGH):
            t = start + off * rate
            # Let one long exhale break short on the second note.
            length = (2.75, 1.375, 4.5, 1.75, 2.125)[i] * rate
            accent = (0.81, 0.61, 0.94, 0.76, 0.68)[i] - 0.06 * (j % 3)
            if start in (80, 224) and i >= 3:
                pluck(t, LOW[i], 0.86)
                continue
            play("reed", t, shape[i], length, accent)
            if start in (16, 32, 48, 208, 240, 320, 416) and i in (2, 4):
                # Wind the release backwards, pitched down to the same
                # stop the wand is about to strike. Vary the run-up.
                end = t + length
                lead = 1.875 if start == 320 else (1.0 if i == 2 else 1.375)
                if start == 416 and i == 2:
                    # Reach back into the steady tone for the last F sharp.
                    lead = 1.75
                reads.append(
                    {
                        "at": f"{end + 0.25}b",
                        "from": f"{end + 0.18}b",
                        "len": f"{lead}b",
                        "speed": -0.5,
                        "pitch": -12,
                        "fade": "8ms",
                        "pan": 0.49 if j % 2 else -0.52,
                        "level": 1.58 if i == 2 else 2.3,
                    }
                )
                if start >= 208:
                    pluck(end + 0.25 + lead, "G3" if shape[i] == "G4" else LOW[i], 0.78)

    for start in (16, 192, 320):
        for i, key in enumerate(("B", "G", "D", "E")):
            t = start + i * (8 if start == 320 else 4)
            if start != 192 or i > 1:
                play("vellum", t, CHORD[key][2], 2.5 + i * 0.25, 0.59)
            if start == 320:
                play("pipe", t + 0.5, CHORD[key][0], 5.5, 0.58)
    # Work back up from a descending wire into a small, fast reel.
    for j, start in enumerate((96, 112, 160, 176)):
        for i, off in enumerate(SIGH):
            if start == 112 and i >= 3:
                break
            n = LOW[i] if j % 2 == 0 else LOW[4 - i]
            pluck(start + off, n, 0.92 - 0.06 * i)
            if j >= 2:
                pluck(start + off + 1, "B2", 0.46 + 0.12 * (i % 2))
    # Sixteen beats carry the tune. The drum under it counts seven
    # sixteenths without resetting until we let the time come apart.
    for t in range(208, 256, 4):
        play("snare", t + 2, "s", 0.21, 0.9)
        play("kick", t, "k", 0.21, 0.89)
        if t % 8 == 4:
            play("kick", t + 2.75, "k", 0.21, 0.77)
    for j in range(4):
        t = 256 + 8 * j
        for i in range(j + 1):
            play("pipe", t + 2 * i, RISE[i], 1.3, 0.68)
    # Flip the foreground. Keep the snare, tear the other half of
    # the break into the tune's accents. Delay the last landing.
    for j in range(4):
        for i, off in enumerate(SIGH):
            t = 352 + 16 * j + off + (1 if j == 3 and i == 4 else 0)
            pluck(t, LOW[i], 0.91 - 0.11 * (i % 2))
            play("kick", t, "k", 0.22, 0.95)
            play("pipe", t, LOW[i][:-1] + ("1" if i == 4 else "2"), 1.44, 0.82)
            if j and i != 4:
                play("reed", t + 0.75, ("A4", "B4", "C#5", "D5")[i], 0.82, 0.62 + j * 0.06)
    for j in range(4):
        pluck(434 + 1.5 * j, LOW[3 - j], 0.63 + 0.07 * j)
    rows.sort()
    return reads


def pressure(line):
    # Couple the pitch scoop to the change of direction. Press through
    # the middle of a long note, pinching the slot as the wind runs out.
    squeeze = [(0, 0)]
    scoop = [(0, 0)]
    for j, (t, _, length, v) in enumerate(sorted(line)):
        crest = min(1, v + 0.06 * (j % 3))
        out = j % 2 == 0
        squeeze.extend(
            [
                (t, 0.43 if out else 0.58),
                (t + length * 0.22, crest * (0.81 if out else 1)),
                (t + length * 0.63, crest * (1 if out else 0.74)),
                (t + length * 0.94, 0.32 if length > Q else 0.49),
            ]
        )
        scoop.extend(
            [
                (t, -0.26 if out else 0.09),
                (t + min(5, length * 0.4), 0),
                (t + length * 0.91, -0.08 if out else 0.024),
            ]
        )
    return {"push": lane(squeeze), "scoop": lane(scoop)}


def bellows():
    return {
        "synth": {
            "amp": "8ms 135ms .91 137ms",
            "pitch": ride("scoop", 0, 1),
            "layers": [
                {
                    "type": "reed",
                    "reed": {
                        "chamber": "bandoneon",
                        "ranks": "double",
                        "detune": 4.6,
                        "bellows": ride("push", 0.28, 0.71),
                        "bite": ride("push", 0.23, 0.49),
                        "bright": ride("push", 0.16, 0.77),
                        "sag": 26,
                        "air": 0.39,
                        "valve": 0.62,
                    },
                }
            ],
        },
        "play": {"gate": 1},
    }


def song():
    notes = defaultdict(list)
    start = 0
    for section, bars in FORM:
        intro, mist, end = section == "roof", section == "air", section == "drain"
        home = section in ("run", "runback")
        high = section in ("lift", "overflow")
        cut = section == "spray"
        for i in range(bars):
            t = start + i * BAR
            row, bar = divmod(i, 8)
            last = i == bars - 1
            if end and i >= 4:
                # Six slow bars, in three. The harmony now follows the new downbeat.
                for at in (0, 48):
                    j = (i - 4) * 2 + at // 48
                    slowbar, beat = divmod(j, 3)
                    root, _, chord = CHORD["DEBGEA"[slowbar]]
                    if beat == 0:
                        notes["pipe"].append((t + at, root, 111, 0.61))
                        notes["vellum"].append((t + at, chord, 117, 0.50))
                        notes["wood"].append(
                            (
                                t + at,
                                ("D4", "F#4", "E4", "C#4", "B3", "A3")[slowbar],
                                29,
                                0.73,
                            )
                        )
                    if beat == 2 and not last:
                        notes["glass"].append((t + at, "E5" if j < 9 else "B4", 6, 0.42))
                continue
            key = CHANGES[section][i % len(CHANGES[section])]
            root, fifth, chord = CHORD[key]
            # Drop the floor just before each new scene. The closing pulse becomes
            # three slow quarters (six fast quarters), not a tempo ramp.
            stop = BAR - (30 if last and not end else 0)

            def put(name, at, key, length, vel, t=t, stop=stop):
                if at < stop:
                    notes[name].append((t + at, key, min(length, stop - at), vel))

            half = cut or (high and row == 0) or (end and i < 4)
            full = home or cut or high or intro or (end and i < 4)
            # Before each new break, pull the hook out of the floorboards.
            # Two bare bars: stopped time, then the ascent in a different colour.
            if home and i >= bars - 2:
                if not last:
                    put("vellum", 0, chord, 45, 0.61)
                    put("pipe", 0, root, 36, 0.72)
                    put("snare", 25, "s", 5, 0.74)
                else:
                    for j, at in enumerate((0, 15, 27, 36, 42)):
                        n = RISE[j][0]
                        if section == "runback":
                            put(
                                "reed",
                                at,
                                n + ("3" if j == 0 else "4"),
                                5 if j < 4 else 21,
                                0.74,
                            )
                        else:
                            put(
                                "glass",
                                at,
                                n + ("4" if j == 0 else "5"),
                                5 if j < 4 else 17,
                                0.78,
                            )
                continue
            mirror = ((home or section == "overflow") and bar == 0) or (intro and i == 2)
            if mirror:
                for j, at in enumerate((0, 18, 42, 60, 78)):
                    put(
                        "pipe",
                        at,
                        RISE[j],
                        (15, 20, 15, 14, 16)[j],
                        0.88 - 0.05 * (j % 2),
                    )
            elif mist:
                if i > 0 and (i % 2 == 0 or i > bars // 2):
                    put("pipe", 6, root, 64, 0.57)
            else:
                put("pipe", 0 if bar != 3 else 12, root, 30 if not high else 44, 0.88)
                if not high and (i + row) % 3 != 1:
                    put("pipe", 43, fifth, 12, 0.70)
                put("pipe", 60 if i % 2 == 0 else 66, root, 21, 0.81)
                if bar in (2, 6):
                    put("pipe", 87, fifth, 7, 0.65)
            if cut or (high and row > 0) or (section == "runback" and row == 2):
                # Answer the dry sub with a short torn upper octave.
                put("zip", 34 if i % 2 == 0 else 17, fifth, 16 if cut else 22, 0.68)
                if i % 4 == 2:
                    for j in range(4):
                        put("zip", 72 + 6 * j, root, 4, 0.73 - j * 0.09)

            if not cut or bar in (0, 2, 5):
                off = 0 if intro or mist or end or high else (0, 18, 12, 0)[bar % 4]
                put(
                    "vellum",
                    off,
                    chord,
                    81 if mist or end or high else 39,
                    0.62 if full else 0.53,
                )
                if home and bar in (1, 5, 6):
                    put("vellum", 66, chord, 12, 0.47)
            if mist or high or (intro and i < 4):
                put(
                    "air",
                    3,
                    ",".join(chord.split(",")[1:]),
                    89,
                    0.56 if not high else 0.68,
                )
            if high or (home and row != 0) or (mist and row == 1):
                line = ANSWER if (i // 4) % 2 or section == "overflow" else CALL
                for j, (at, pitch, dur) in enumerate(line[i % 4]):
                    if mist and j > 0:
                        continue
                    put("reed", at, pitch, dur, 0.78 if high else 0.65)
                    if section == "overflow" and i >= 8 and dur >= 20:
                        put(
                            "halo",
                            at + 3,
                            pitch[:-1] + str(int(pitch[-1]) + 1),
                            dur - 5,
                            0.54,
                        )

            # Current: 3+2+2 sixteenths. The first hit jumps sides at each
            # seven-bar reunion. The two lighter sparks disappear in the verse.
            if not end or i < 4:
                tones = chord.split(",")
                for s in range(16):
                    cycle, phase = divmod(i * 16 + s, 7)
                    if phase not in (0, 3, 5):
                        continue
                    if ((intro or mist or half) and phase) or (home and phase == 5 and row < 2):
                        continue
                    if mist and (i < 6 or cycle % 2):
                        continue
                    n = tones[(cycle + (0, 0, 0, 2, 0, 3)[phase]) % 4]
                    n = n[:-1] + str(int(n[-1]) + 1)
                    left = (phase == 0) ^ bool((i // 7) % 2)
                    put(
                        "glass" if left else "wood",
                        6 * s + (phase == 3),
                        n,
                        7 if phase == 0 else 4,
                        0.79 if phase == 0 else 0.38,
                    )
                    if phase == 0:
                        put("wick", 6 * s, "B4", 4, 0.44 if mist else 0.76)
                        # The second snare counts seven, not four. Lose its first
                        # attack on alternate cycles so the open hats answer it.
                        if full and not intro and (cycle % 4 != 1 or high):
                            put("skid", 6 * s, "rs", 4, 0.78 if cycle % 2 else 0.59)

            if full:
                # A two-step skeleton, then five independent ways of cutting it:
                # clipped pickups, half time, flams, ratchets and one missing beat.
                x = (bar + row * 3 + (1 if section == "runback" else 0)) % 8
                fill = i % 4 == 3 or last
                for j, step in enumerate((0, 7, 13) if half else KICKS[x]):
                    if (fill and step > 10) or (intro and j > 0 and i < 2):
                        continue
                    put("kick", step * 6, "k", 5, 0.98 if j == 0 else 0.84)
                for step in (8,) if half else SNARES[x]:
                    if fill and step > 10:
                        continue
                    put("snare", step * 6 + 1, "s", 5, 0.95 if step <= 8 else 0.86)
                for step in (3, 10, 15) if x % 2 else (6, 9, 14):
                    if not intro and not fill and step not in SNARES[x]:
                        put(
                            "ghost",
                            step * 6 - 1,
                            "rs" if step == 9 else "s",
                            3,
                            0.30 + 0.07 * ((i + step) % 3),
                        )
                for step in range(16):
                    if (fill and step >= 12) or step in (4, 12):
                        continue
                    if step % 2 and (half or (step + 3 * i) % 7 > 1):
                        continue
                    at = step * 6 + (step % 2)
                    put(
                        "hats",
                        at,
                        "oh" if step == 10 and x % 3 == 1 else "h",
                        3,
                        (0.66, 0.33, 0.49, 0.43)[step % 4] + 0.03 * ((i + step) % 4),
                    )
                if fill:
                    count = (8, 6, 4)[(i // 4 + row) % 3]
                    for j in range(count):
                        at = stop - 24 + j * (24 // count)
                        put(
                            "stitch",
                            at,
                            ("D4", "A3", "F#3", "B3")[(j + i) % 4],
                            2,
                            0.39 + 0.42 * (j / count),
                        )
                        if j % 3 == 0:
                            put("ghost", at, "s", 2, 0.53)
                elif cut or section == "overflow" or (section == "runback" and i % 3 == 0):
                    for j in range(5):
                        put(
                            "stitch",
                            (12, 54, 72)[i % 3] + j * 4,
                            "A3" if j % 2 else "E4",
                            3,
                            0.67 - 0.07 * j,
                        )
            elif mist and last:
                for j in range(12):
                    put("stitch", 6 + j * 5, "B3", 3, 0.20 + 0.048 * j)
        start += bars * BAR
    assert start == END
    fly(notes)
    pick_up(notes)
    for at in (scene("spray"), BREAK):
        notes["rung"][:] = [e for e in notes["rung"] if not at + TURN <= e[0] < at + 3 * TURN]
    rows = wire_notes([e for e in sorted(notes["wood"]) if 28 * Q <= e[0] < 57 * Q])
    reads = cut_down(notes, rows)
    wind = pressure(notes["reed"])
    tracks = []

    def track(name, patch, gain, pan=0, send=None, fx=()):
        tr = {
            "name": name,
            "patch": patch,
            "score": score(notes.pop(name)),
            "gain": f"{gain}dB",
            "pan": pan,
        }
        if send is not None:
            tr["sends"] = {"well": f"{send}dB"}
        if fx:
            tr["fx"] = list(fx)
        tracks.append(tr)

    def synth(layers, amp, **kw):
        return {"synth": dict(layers=layers, amp=amp, **kw)}

    pipe = synth(
        ["sine", "sine ratio=2 level=-7dB", "triangle ratio=3 level=-16dB"],
        "4ms 160ms 0.71 34ms",
        filters=["lp cutoff=460 q=0.7"],
    )
    glass = synth(
        [
            {"name": "edge", "ratio": 3.51, "audible": False},
            {
                "pm": [
                    {
                        "from": "edge",
                        "depth": {
                            "value": 0.08,
                            "mod": [{"src": "env.hit", "amount": 1.5}],
                        },
                    }
                ]
            },
        ],
        "1ms 85ms 0.19 96ms",
        env={"hit": "1ms 43ms 0 12ms"},
    )
    wick = synth([{"type": "noise", "color": "white"}], "1ms 26ms 0.07 13ms")
    track("wick", wick, -13, 0.27, -16, ["hp cutoff=7800"])
    track(
        "pipe",
        pipe,
        -7.5,
        fx=[
            {
                "type": "pump",
                "on": "kick.k",
                "depth": "-4dB",
                "attack": "1ms",
                "release": "86ms",
            }
        ],
    )
    track("zip", "acid-reese", -3, 0.03, fx=["hp cutoff=95", "lp cutoff=1950"])
    track("vellum", "wurli", -11, -0.09, -15, ["hp cutoff=145", "lp cutoff=3600"])
    track("air", "pad-glass", -15, 0.16, -12, ["hp cutoff=370", "lp cutoff=2800"])
    track(
        "reed",
        bellows(),
        -2,
        0.07,
        -19,
        [
            "hp cutoff=157",
            "lp cutoff=6400",
            "compressor threshold=-23dB ratio=1.7 attack=15ms release=94ms",
        ],
    )
    track("halo", "chamorro-piao", -8, -0.21, -10, ["lp cutoff=5200"])
    track("glass", glass, -8, -0.40, -12)
    track(
        "wood",
        "chamorro-belembao",
        -10,
        0.39,
        -14,
        [
            "hp cutoff=340",
            "filter kind=peak cutoff=1400Hz q=1.3 gain=-5dB",
            "lp cutoff=3700",
        ],
    )
    track("kick", "909", 0)
    # The breaks need the stick more than the fizz. Darken the kit, not the
    # whole mix: the air on the seven-step pulse belongs to the other clock.
    track("snare", "909", 3, 0.04, -17, ["lp cutoff=8000"])
    track("ghost", "909", 8, -0.23, -15, ["hp cutoff=225", "lp cutoff=5700"])
    track("hats", "909", 6, 0.19, fx=["lp cutoff=9500"])
    track("skid", "909", 6, 0.27, -13, ["hp cutoff=370", "lp cutoff=7000"])
    track(
        "stitch",
        "synthdrum-machinedrum",
        -7,
        -0.20,
        -12,
        ["hp cutoff=320", "lp cutoff=4200"],
    )
    rung = synth(
        [
            {"name": "shell", "ratio": 2.02, "audible": False},
            {
                "pm": [
                    {
                        "from": "shell",
                        "depth": {"value": 0.14, "mod": [{"src": "env.pluck", "amount": 1.6}]},
                    }
                ]
            },
            "triangle cents=-4 level=-11dB",
        ],
        "3ms 117ms 0.2 88ms",
        env={"pluck": "2ms 69ms 0 15ms"},
    )
    coil = synth(
        [
            {
                "type": "shepard",
                "shepard": {"octaves": 9, "cycle": "8b", "center": 396, "width": 1.05},
            }
        ],
        "85ms 603ms 0.8 93ms",
    )
    track("rung", rung, -5.5, -0.36, -16, ["hp cutoff=122", "lp cutoff=4300"])
    # Hold through the last A#. The default gate cuts 1.6 beats off this note.
    coil["play"] = {"gate": 1.0}
    track("coil", coil, -15.5, 0.04, -11, ["hp cutoff=114"])
    # Risset copies of the seven-step clock. Each hit is tuned like tape.
    # At t=0, copies start one octave apart. Four copies keep the central
    # one at concert pitch; in eight beats its rate and pitch both double.
    clack = synth(
        [
            "sine phase=0",
            "triangle ratio=2.01 level=-7dB",
            "sine ratio=5.02 level=-8dB",
            {"type": "noise", "color": "pink", "level": "-19dB"},
        ],
        "0.5ms 58ms 0.02 23ms",
        drive=0.23,
    )
    tracks.append(
        {
            "name": "ratchet",
            "at": f"{AIR / Q:g}b",
            "score": "B3/0.75b@0.94 B3/0.5b@0.58 B3/0.5b@0.72",
            "risset": {"cycle": "8b", "layers": 4, "length": "32b", "pitch": True},
            "patch": clack,
            "pan": 0.44,
            "gain": "-4dB",
            "sends": {"well": "-17dB"},
            "fx": ["hp cutoff=114", "lp cutoff=4250"],
        }
    )
    # Reverse the clock in the reply. Seven grains of metal take the
    # same space as the three strokes on the way up.
    spray = synth(
        [
            "sine ratio=5.39 phase=0 level=-5dB",
            "sine ratio=8.37 phase=0 level=-11dB",
            {"type": "noise", "color": "white", "level": "-3dB"},
        ],
        "0.2ms 34ms 0.03 26ms",
    )
    tracks.append(
        {
            "name": "spray",
            "at": f"{BREAK / Q:g}b",
            "score": " ".join(f"B4/0.25b@{v}" for v in (0.91, 0.28, 0.52, 0.8, 0.46, 0.74, 0.35)),
            "risset": {"cycle": "8b", "layers": 4, "length": "16b", "pitch": True, "down": True},
            "patch": spray,
            "pan": -0.19,
            "gain": "-3dB",
            "sends": {"flue": "-15dB"},
            "fx": ["hp cutoff=1500", "lp cutoff=8900", "duck by=stick depth=-8dB release=78ms"],
        }
    )
    chest = synth(
        [
            "sine phase=0",
            "sine ratio=1.52 level=-9dB",
            "triangle ratio=2.03 level=-10dB",
        ],
        "0.6ms 96ms 0.17 52ms",
        env={"tap": "0.2ms 35ms 0 15ms"},
        pitch={"value": 0, "mod": [{"src": "env.tap", "amount": 19}]},
        drive=0.34,
    )
    stick = synth(
        [
            "sine ratio=2.41",
            "triangle ratio=4.03 level=-9dB",
            {"type": "noise", "color": "pink", "level": "-7dB"},
        ],
        "0.4ms 53ms 0.11 26ms",
        drive=0.33,
    )
    track("chest", chest, -2, -0.09, -19, ["hp cutoff=78", "transient attack=3.2 sustain=-2"])
    track("stick", stick, -4, 0.27, -14, ["hp cutoff=295", "lp cutoff=3640"])
    by_name = {t["name"]: t for t in tracks}
    for name in ("rung", "chest", "stick"):
        tr = by_name[name]
        tr["auto"] = {
            "throw": lane(
                [
                    (0, 0),
                    (scene("spray"), 0.35),
                    (AIR, 0.5),
                    (AIR + 3 * TURN, 1),
                    (AIR + 4 * TURN, 0.3),
                    (BREAK, 0.91),
                    (BREAK + 4 * TURN, 0.33),
                    (END, 0),
                ]
            )
        }
        tr["sends"]["flue"] = ride("throw", "-24dB", 17)
    by_name["coil"]["auto"] = {
        "breath": lane(
            [
                (0, 0),
                (AIR, 0),
                (AIR + TURN, 1),
                (AIR + TURN * 2, 0.62),
                (AIR + TURN * 3, 0.94),
                (AIR + TURN * 4, 0),
            ]
        )
    }
    by_name["coil"]["fx"].append({"type": "gain", "gain": ride("breath", "-4dB", 6.5)})
    by_name["skid"]["fx"].append("filter kind=peak cutoff=2800Hz q=1.05 gain=-1.6dB")
    # The seven slices the break without stealing a note from it.
    for name in ("ghost", "hats", "vellum"):
        by_name[name]["fx"].append("duck by=chest depth=-7dB attack=2ms release=81ms")
    by_name["chest"]["auto"]["answer"] = lane(
        [
            (0, 0),
            (BREAK - BAR, 0),
            (BREAK, 1),
            (BREAK + TURN, 1),
            (BREAK + 2 * TURN, 0.4),
            (BREAK + 4 * TURN, 0.35),
            (END, 0),
        ]
    )
    by_name["chest"]["fx"].append({"type": "gain", "gain": ride("answer", "-1dB", 3)})
    # Each octave moves the plucks through the centre to the other side.
    move = [(0, 0), (AIR - BAR, 0)]
    for n in range(5):
        move.append((AIR + TURN * n, n % 2))
    move.extend([(BREAK, 1), (BREAK + TURN * 4, 0), (END, 0)])
    by_name["rung"]["auto"]["flight"] = lane(move)
    by_name["rung"]["pan"] = ride("flight", -0.68, 1.36)
    by_name["snare"]["fx"].append("transient attack=2.1 sustain=-1.8")
    by_name["air"]["fx"].append("filter kind=peak cutoff=530Hz q=1.2 gain=-2.5dB")
    # Darken the cut-up kit under the plucked five and restore it as the
    # bass figure comes back. Keep the bright rim in the other sections.
    spray_at = scene("spray")
    shade = lane(
        [
            (0, 0),
            (spray_at - Q, 0),
            (spray_at, 1),
            (spray_at + 7 * BAR, 1),
            (spray_at + 9 * BAR, 0),
            (END, 0),
        ]
    )
    for name in ("wick", "hats", "ghost", "skid", "stitch"):
        tr = by_name[name]
        tr["auto"] = {"shade": shade}
        tr["fx"].append({"type": "gain", "gain": ride("shade", "0dB", -4)})
    by_name["chest"]["sends"]["hair"] = "0dB"
    # The first answer sits behind the low string. Reach past it on
    # the return, where the reed and the full kit start up again.
    by_name["stick"]["auto"]["reach"] = lane([(0, 0), (BREAK - BAR, 0), (BREAK, 1), (END, 1)])
    by_name["stick"]["sends"]["rosin"] = ride("reach", "-10dB", 10)
    by_name["stick"]["auto"]["cup"] = lane([(0, 0), (FORK - BAR, 0), (FORK - 3 * Q, 1), (FORK, 1)])
    by_name["stick"]["sends"]["split"] = ride("cup", "-120dB", 120)
    reed_line = by_name["reed"]
    reed_line["auto"] = wind
    reed_line["sends"].update({"porch": "-9dB", "reverse": "-2dB"})
    reed_line["auto"]["close"] = lane(
        [
            (0, 0),
            (15 * Q, 0),
            (16 * Q, 1),
            (31 * Q, 1),
            (32 * Q, 0),
            (191 * Q, 0),
            (192 * Q, 1),
            (207 * Q, 1),
            (208 * Q, 0),
            (AIR + 4 * TURN, 0.41),
            (scene("runback"), 0),
            (FORK, 0),
            (FORK + SPAN, 1),
            (LOCK, 1),
            (BACK, 0),
        ]
    )
    reed_line["fx"].append({"type": "gain", "gain": ride("close", "0dB", -2)})
    reed_line.setdefault("auto", {})["body"] = lane(
        [(0, 0), (BREAK + TURN, 0), (BREAK + 2 * TURN, 1), (FORK - 1, 1), (FORK, 0)]
    )
    reed_line["auto"]["take"] = lane(
        [(0, 0), (FORK + SPAN - 8, 0), (FORK + SPAN, 1), (LOCK - 1, 1), (LOCK + Q, 0)]
    )
    reed_line["fx"].append({"type": "gain", "gain": ride("take", "0dB", 4)})
    reed_line["fx"].append(
        {
            "type": "filter",
            "kind": "peak",
            "cutoff": 392,
            "q": 1.35,
            "gain": ride("body", "0dB", -3.5),
        }
    )
    # Pull a close, dry slap out of the first 3+3+2. Leave its hall send alone.
    by_name["ghost"]["sends"]["snap"] = "0dB"
    assert not notes
    return {
        "meta": {
            "title": "Up the Downpipe",
            "artist": "chirpers",
            "album": "The Rain Index",
            "track": 2,
            "year": 2026,
        },
        "about": "The bellows breathe in seven plus seven. The break exhales in four.",
        "tempo": BPM,
        "event_stable": True,
        # Leave the room its decay before the silent guard at the end.
        "tail": "4s",
        "ceiling": "-1.2dB",
        "buses": {
            **ratchet(by_name),
            **siphon(by_name),
            **gutter(tracks, rows),
            "reverse": {
                "gain": "2dB",
                "fx": [
                    "width width=0",
                    {"type": "rollscore", "dry": 0, "gestures": reads},
                    "hp cutoff=124",
                    "lp cutoff=3100",
                    # A short hard wall. Get out before the wand takes over.
                    "delay time=11ms tone=3700 feedback=0 mix=.18",
                    "compressor key=hull threshold=-35dB ratio=5 attack=1ms release=83ms",
                ],
            },
            "porch": {
                "pan": -0.48,
                "fx": [
                    "width width=0",
                    "hp cutoff=275",
                    "delay time=16ms tone=4600 feedback=.12 mix=1",
                    (
                        "echobox kind=sde3000 time=0.27 feedback=0.28 mod_depth=0.19 "
                        "tone=0.45 spread=0.66 mix=0.39"
                    ),
                    "compressor key=reed threshold=-32dB ratio=3 attack=4ms release=154ms",
                ],
            },
            "snap": {
                "auto": {
                    "lift": {
                        "points": [
                            ["0b", 0],
                            ["14.88b", 0],
                            ["14.99b", 248 / 253],
                            ["15.65b", 248 / 253],
                            ["15.74b", 1],
                            ["16.21b", 1],
                            ["16.5b", 0],
                        ]
                    }
                },
                "gain": ride("lift", "-120dB", 133),
                "fx": [
                    "width width=0",
                    "delay time=3.75ms tone=5250 feedback=0 mix=1",
                    "hp cutoff=420",
                    {"type": "gain", "gain": ride("lift", "-120dB", 120)},
                ],
                "pan": -0.37,
            },
            "hair": horsehair(),
            "rosin": rosin(),
            "well": {
                "fx": [
                    "hp cutoff=335",
                    "reverb kind=hall decay=1.9s mix=1 predelay=24ms",
                ]
            },
            "flue": {
                "fx": [
                    "hp cutoff=275",
                    "delay time=7/32 feedback=0.36 mix=1 ping_pong=true tone=2850",
                    "tape warmth=0.5 mix=0.38",
                    "hp cutoff=224",
                    "reverb kind=plate decay=1.72s mix=0.49",
                    "duck by=reed depth=-8dB attack=8ms release=129ms",
                ]
            },
        },
        "tracks": tracks,
        "master": {
            "fx": [
                "hp cutoff=29",
                "filter kind=peak cutoff=500Hz q=1.27 gain=-5dB",
                "filter kind=peak cutoff=1440Hz q=1.25 gain=-4.1dB",
                "filter kind=highshelf cutoff=6400Hz gain=2dB",
                "width width=1.23 mono_below=170",
                "gain gain=8.6dB",
                "limiter ceiling=-1.4dB release=85ms",
            ]
        },
    }


if __name__ == "__main__":
    path = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).resolve().parents[3] / "songs/chirpers16-t2.yaml"
    )
    path.write_text(json.dumps(song(), indent=2) + "\n")
