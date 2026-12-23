"""The Rain Index, track 6. Between Wipes — three speeds on the same glass."""

import json
import math
import sys
from collections import defaultdict
from pathlib import Path

BPM = 90
TICK = 12  # one sixteenth in clock ticks
Q, BAR = 4 * TICK, 16 * TICK
SPAN = 13  # sixteen sweeps of thirteen sixteenths
SCENES = ("parked", "low", "fast", "underpass", "low again", "clear")
END = len(SCENES) * SPAN * BAR
# Four bars, another four, then five. The thirteenth bar changes the view.
ROAD = {
    "parked": "CcAbCFaGCCAbG",
    "low": "CAEFCAbaDEFaG",
    "fast": "FaCDEFbGaAFDG",
    "underpass": "AAEEccDDFFaaG",
    "low again": "CAEFCAbaDEFaD",
    "clear": "CeFbCeFBGGFff",
}
# Bass, answering note, upper structure, clipped dyad. The last Fmaj9 gets a B natural.
VOICES = {
    "C": ("C2", "G2", "Eb3,G3,Bb3,D4", "Eb4,G4"),
    "c": ("C2", "Bb2", "Bb3,D4,Eb4,G4", "G4,Bb4"),
    "A": ("Ab1", "Eb2", "G3,Bb3,C4,Eb4", "C4,Eb4"),
    "a": ("Ab1", "C2", "Gb3,C4,Eb4,Bb4", "Gb4,Bb4"),
    "b": ("Bb1", "F2", "Ab3,C4,D4,F4", "D4,F4"),
    "D": ("D2", "A2", "F3,A3,C4,E4", "E4,A4"),
    "E": ("Eb2", "Bb2", "G3,Bb3,D4,F4", "F4,Bb4"),
    "F": ("F1", "C2", "A3,C4,Eb4,G4", "Eb4,G4"),
    "G": ("G1", "D2", "F3,A3,C4,D4", "C4,D4"),
    "e": ("E2", "B2", "G3,B3,D4,F#4", "B3,D4"),
    "B": ("B1", "F2", "A3,C4,D4,F4", "A4,C5"),
    "f": ("F1", "C2", "A3,C4,E4,B4", "E4,B4"),
}
# The handle from track 5 drags behind the downbeat, then the view opens up.
# Index within the bar, pitch and length are in sixteenth notes.
VIEW = [
    ((0, "G4", 3), (5, "Bb4", 2), (7, "C5", 4), (13, "G4", 2)),
    ((2, "Eb4", 6), (9, "C4", 3), (13, "G4", 2)),
    ((0, "Bb4", 5), (7, "F4", 1), (9, "G4", 6)),
    ((1, "A4", 3), (6, "G4", 2), (10, "Eb4", 5)),
    ((0, "D4", 2), (3, "Eb4", 5), (10, "G4", 5)),
    ((0, "C5", 6), (8, "Bb4", 2), (11, "Ab4", 3)),
    ((0, "F4", 5), (7, "D4", 2), (10, "C4", 4)),
    ((2, "Eb4", 9),),
    ((0, "A4", 3), (5, "C5", 1), (7, "E5", 6)),
    ((0, "D5", 6), (8, "Bb4", 6)),
    ((2, "A4", 4), (7, "G4", 3), (12, "C5", 2)),
    ((0, "Bb4", 3), (4, "Gb4", 5), (11, "Eb4", 4)),
    ((0, "D4", 4), (6, "C4", 4)),
]
# Quarter-note triplets are the next track's quarter notes.
HIGH = ("A4", "C5", "B4", "G4", "E4", "F4", "B4", "C5", "D5", "C5", "B4", "A4")


# One phrase, passed across the glass. The last D leads back to the first G.
# Two blades trade attacks after eight then five sixteenths. Take away the
# blades and the same hands can finally meet in the middle of the bar.
HANDLE = (
    "G4",
    "Bb4",
    "C5",
    "G4",
    "F4",
    "G4",
    "Eb4",
    "D4",
    "Eb4",
    "G4",
    "Bb4",
    "C5",
    "Bb4",
    "G4",
    "C4",
    "D4",
)
ANSWER = (
    "G4",
    "Bb4",
    "D5",
    "C5",
    "Bb4",
    "F4",
    "A4",
    "C5",
    "G4",
    "F4",
    "D4",
    "C4",
    "Eb4",
    "F4",
    "G4",
    "G3",
)
SCENE = SPAN * BAR
BRIDGE = SCENES.index("underpass")
RETURN = SCENES.index("low again")
GEAR = SCENES.index("fast")


def lower(note):
    return note[:-1] + str(int(note[-1]) - 1)


def curve(points):
    return {"points": [[f"{t / Q:g}b", value] for t, value in points]}


def move(lane, value, depth):
    return {"value": value, "mod": [{"src": "auto." + lane, "amount": depth}]}


def sing(lanes):
    for row in (0, 1, GEAR, RETURN, RETURN + 1):
        # A reflection at the start, then the whole handle. In fast, both halves.
        # On the return they exchange the two halves.
        for turn in range((2, 8, 16, 0, 16, 4)[row]):
            line = HANDLE if (turn < 8) != (row == RETURN) else ANSWER
            for side, phase in enumerate((0, 8)):
                at = row * SCENE + (SPAN * turn + phase) * TICK
                gate = (7 if side == 0 else 4) * TICK
                hand = "right" if side else "left"
                i = (2 * turn + side) % len(line)
                note = line[i]
                if row == RETURN + 1:
                    note = note.replace("Bb", "B").replace("Eb", "E")
                lanes[hand].append((at, note, gate, 0.74))
    # The tunnel keeps the melody but has no motor. Four bars each way.
    # Each hand takes half notes. Their quarter-note answers overlap.
    for i, note in enumerate(HANDLE + ANSWER):
        at = BRIDGE * SCENE + i * Q
        name = "right" if i % 2 else "left"
        gate = Q + (8 if i % 2 else 22)
        # Stretch the distance to the next answer in the back half.
        if i >= len(HANDLE) and i % 2 == 1:
            push = (8, 12, 24, 6)[i // 2 % 4]
            at += push
            gate -= push
            note = lower(note)
        lanes[name].append((at, note, gate, 0.54 if i % 4 else 0.78))


def score(events):
    words = []
    cursor = 0
    for at, pitch, length, level in sorted(events):
        assert cursor <= at < at + length <= END, (cursor, at, pitch, length)
        if at > cursor:
            words.append(f"R/{(at - cursor) / Q:.9f}b")
        words.append(f"{pitch}/{length / Q:.9f}b@{level:.3f}")
        cursor = at + length
    if cursor < END:
        words.append(f"R/{(END - cursor) / Q:.9f}b")
    return " ".join(words)


def fold_tunnel(lanes, hand):
    # A sweep is eight sixteenths out and five back. Start a new
    # clock as soon as the two reeds have played the handle in quarters.
    start = BRIDGE * SCENE
    split = start + 4 * BAR
    turn = split + 4 * BAR
    pool = []
    for name in ("left", "right"):
        pool.extend(e for e in lanes[name] if start <= e[0] < turn)
    pool.sort()
    assert len(pool) == 32

    def fold(at, src, span, speed, pan, level):
        return {
            "at": f"{at:.9f}b",
            "from": f"{src:.9f}b",
            "len": f"{span:.9f}b",
            "speed": speed,
            "pitch": 12 if speed == 2 else 0,
            "pan": pan,
            "level": level,
            "fade": "6ms",
        }

    heads = []
    for i, (tick, _, length, _) in enumerate(pool):
        if i % 2 != hand:
            continue
        side = 1 if i % 2 else -1
        if tick < split:
            # Eight pairs. Put the same eight-to-five gaps inside each.
            pair = i // 2
            t = split / Q + (pair * SPAN + (8 if i % 2 else 0)) / 8
            heads.append(fold(t, tick / Q, 0.39 if i % 2 else 0.65, 1, -side * 0.9, 1.17))
        else:
            # Undo the right player's human delay and octave. Keep the
            # shortened gates.
            up = i % 2
            speed = 2 if up else 1
            t = turn / Q + (i - 16) / 2
            heads.append(
                fold(
                    t,
                    tick / Q,
                    min(0.43, length / Q / speed),
                    speed,
                    side * 0.92,
                    1.86 if hand else 1.36,
                )
            )
    # In the three beats that remain, a Gm7 rises out of the answer.
    # The head moves back a whole number of cycles every 20 ms, so
    # the reed holds its pitch while the air inside it slows down.
    for j, index in enumerate((0, 1, 2, 9)):
        if index % 2 != hand:
            continue
        tick, note, _, _ = pool[16 + index]
        source = {"G4": 392, "Bb3": 233.082, "D5": 587.33, "F3": 174.614}[note]
        goal = source * (2 if hand else 1)
        speed = (goal % 50) / source
        span = 3 - j / 2
        sustain = fold(turn / Q - span, tick / Q + 0.11, span - 0.08, speed, (j - 1.5) * 0.5, 1.2)
        sustain.update(pitch=12 if hand else 0, fade="85ms")
        heads.append(sustain)
    chain = ["width width=0", {"type": "rollscore", "dry": 0, "gestures": heads}]
    # Every crop below reads the output of the previous pair of heads.
    # Play all sixteen attacks in less and less time, alternating direction.
    prev = turn / Q
    span = 8
    for reverse, beats in enumerate((5, 3, 2, 1), 1):
        heads = []
        for i in range(16):
            if (i + reverse) % 2 != hand:
                continue
            at = prev + span + i * beats / 16
            source = prev + (15 - i) * span / 16
            heads.append(fold(at, source, beats / 16 * 0.86, 1, 0, 1.1))
        chain.append({"type": "rollscore", "dry": 1, "gestures": heads})
        prev += span
        span = beats
    assert prev + span + 1 == RETURN * SCENE / Q
    chain.extend(["hp cutoff=140", "lp cutoff=4900"])
    return {"fx": chain}


def drops(lanes):
    # Catch the open hat before the tunnel and leave the drummer outside.
    # Each flight inherits the last drop of the preceding flight.
    start = BRIDGE * SCENE / Q
    source = max(t / Q for t, k, _, _ in lanes["dust"] if k == "oh" and t / Q < start)
    fx = ["width width=0"]
    for generation, count in enumerate((5, 8, 13, 21)):
        at = start + generation * SPAN
        drops = []
        for j in range(count):
            donor = j == count - 1
            # Two tips of the same leaf: down from one edge or back
            # towards the other. The centre drop stays intact.
            reverse = j % 2 and not donor
            tilt = (j * 5 % 13) - 6 if not donor else 0
            rate = 2 ** (tilt / 12)
            offset = 0.133 if reverse else 0
            duration = 0.14 if donor else 0.09 / rate
            drops.append(
                {
                    "at": f"{at + j * (SPAN - (generation == 3)) / count:.9f}b",
                    "from": f"{source + offset:.9f}b",
                    "len": f"{duration:.9f}b",
                    "pitch": tilt,
                    "speed": -rate if reverse else rate,
                    "level": 1 if donor else 0.86,
                    "pan": 0 if donor else 0.94 if reverse else -0.94,
                    "fade": "4ms",
                }
            )
        source = float(drops[-1]["at"][:-1])
        if not generation:
            # Give the five tips to the gear change. Let the reeds meet
            # in still air. One drop near the end recalls the five.
            early = GEAR * SCENE / Q
            hat = max(t / Q for t, k, _, _ in lanes["dust"] if k == "oh" and t / Q < early)
            donor = drops[-1]
            drops = [
                {
                    **e,
                    "at": f"{early + j * SPAN / count:.9f}b",
                    "from": f"{hat + (0.133 if e['speed'] < 0 else 0):.9f}b",
                }
                for j, e in enumerate(drops)
            ] + [donor]
        fx.append({"type": "rollscore", "dry": int(generation > 0), "gestures": drops})
    fx.extend(
        ["hp cutoff=5400", "reverb kind=plate decay=0.64s mix=0.36 predelay=12ms", "gain gain=1dB"]
    )
    return {"fx": fx}


def pass_by(lanes, bend=2):
    split = BRIDGE * SCENE + 4 * BAR
    echo = [e for e in lanes["right"] if split <= e[0] < split + 4 * BAR]
    call = split - 2 * Q
    lanes["tail"].append((call, "D3", 2 * Q, 0.87))
    heads = []
    # A car draws level with us for half a beat. Quantise the Doppler
    # shift to a tone each way. Integrate the speed to keep phase across
    # the two ramps. Alternate who overtakes whom.
    root = 440 * 2 ** ((50 - 69) / 12)
    for i, (t, n, _, _) in enumerate(echo):
        ratio = 2 ** ({"Bb3": 8, "C4": 10, "F3": 3, "C3": -2, "G2": -7}[n] / 12)
        sign = 1 if i % 2 == 0 else -1
        for j in range(-32, 56):
            dt = 1 / 64
            x = j * dt
            side = (x - 0.125) / math.hypot(x - 0.125, 0.28)
            away = x > 0.375
            distance = max(-0.125 - x, x - 0.375, 0)
            slope = 2 ** ((-bend if away else bend) / 12) - 1
            ramp = min(distance, 0.1875)
            speed = min(2, ratio * (1 + slope * ramp / 0.1875))
            travel = distance - ramp + ramp**2 / (2 * 0.1875)
            pos = 0.97 + ratio * (x + (1 if away else -1) * slope * travel)
            # Fold at whole cycles inside the steady part of the call.
            period = BPM / 60 / root
            pos = 0.15 + (pos - 0.15) % (48 * period)
            heads.append(
                {
                    "at": f"{t / Q + x - dt:.9f}b",
                    "from": f"{call / Q + pos - speed * dt:.9f}b",
                    "len": f"{2 * dt:.9f}b",
                    "speed": speed,
                    "pitch": 12 * math.log2(speed),
                    "pan": 0.23 + sign * 0.735 * side,
                    "level": 2.15
                    * min(1, ratio**0.8)
                    * (1 - 0.85 * distance)
                    * min(1, (j + 32) / 8, (55 - j) / 8),
                    "tone": 0.64,
                    "fade": f"{dt:.9f}b",
                }
            )
    return {
        "lane": {
            "sends": {"starter": "0dB"},
            "fx": [
                "width width=0",
                {"type": "rollscore", "dry": 0, "gestures": heads},
                "hp cutoff=64",
                "lp cutoff=365",
                "gain gain=12dB",
            ],
        }
    }


def glass(tracks):
    start = BRIDGE * SCENE
    split = start + 4 * BAR
    close = split + 4 * BAR
    reed = tracks["right"]
    # Back away from the window. Compensate on the capture so the
    # next five folds carry the answer at its old strength.
    reed["auto"]["yield"] = curve([(0, 0), (split, 0), (split + Q, 1), (close, 1), (close + Q, 0)])
    reed["fx"].append({"type": "gain", "gain": move("yield", "0dB", -15)})
    reed["sends"]["vault"] = move("yield", "0dB", 15)
    horn = tracks["tail"]
    horn.setdefault("auto", {})["dash"] = curve(
        [(0, 0), (start, 0), (split, 1), (close, 1), (close + Q, 0)]
    )
    horn["pan"] = move("dash", -0.31, 0.69)
    horn["sends"]["lane"] = "0dB"
    horn["fx"].append(
        {
            "type": "filter",
            "kind": "peak",
            "cutoff": 1350,
            "q": 0.75,
            "gain": move("dash", "0dB", -7),
        }
    )
    for name in ("left", "right", "sodium"):
        voice = tracks[name]
        voice.setdefault("auto", {})["roof"] = curve(
            [
                (0, 0),
                (start - Q, 0),
                (start, 1),
                (split, 1),
                (split + Q, 0 if name == "right" else 1),
                (close, 0),
            ]
        )
        voice.setdefault("fx", []).append(
            {
                "type": "filter",
                "kind": "peak",
                "cutoff": 1380,
                "q": 1,
                "gain": move("roof", "0dB", -4.8),
            }
        )


def crank():
    # At the end of the eighth pass catch sixteen cycles of G2.
    first = RETURN * SCENE // Q - 5 * BAR // Q
    hold = first - 0.603
    gate = [(0, 0), (hold - 0.02, 0), (hold, 1), (first + 19, 1), (first + 19.15, 0)]
    power = [
        (0, 0),
        (first - 0.05, 0),
        (first + 0.08, 117 / 119.9),
        (first + 18.38, 117 / 119.9),
        (first + 18.41, 1),
        (first + 18.90, 1),
        (first + 19, 0),
    ]
    # On the third turn let the high winding take the strain.
    winding = [(0, 0), (first + 7, 0), (first + 8, 1), (first + 18, 1), (first + 19, 0)]
    # The two channels shift in opposite directions. Fold to mono:
    # their sum beats at twice the offset. Start a quarter cycle out
    # of phase so each run starts and finishes with the motor off.
    spin = [(0, 0), (first - 1.505, 0), (first - 1.495, 0.2)]
    tune = [(0, 0)]
    side = []
    handle = (0, 3, 5, 0, 7)
    sparks = []
    for i in range(1, len(handle) + 1):
        t = first + 4 * (i - 1)
        spin.extend(
            [
                (t - 0.005, 0.2 if i == 1 else 0),
                (t + 0.005, i / 5),
                (t + 2.995, i / 5),
                (t + 3.005, 0),
            ]
        )
        # Build the first four notes of Handle. Reach for D instead of F.
        for j, note in enumerate(handle[:i]):
            key = ((1 if i < 3 else 2) * 2 ** (note / 12) - 1) / 2
            a = t + 3 * j / i
            b = t + 3 * (j + 1) / i
            tune.extend([(a + 0.01, key), (b - 0.035, key)])
            side.extend([(a + 0.01, (i + j) % 2), (b - 0.035, (i + j) % 2)])
            # Catch a little of each surge at the top of the stroke.
            # Double the pitch, then squeeze the phrase onto the rim clicks.
            hit = t + (4 if i < 5 else 3) - (i - j) / 6
            # Turn the G reader a quarter period against the last D.
            crop = 0.16 - (0.375 / 196 if i == 5 and j == 3 else 0)
            sparks.append(
                {
                    "at": f"{hit:.9f}b",
                    "from": f"{(a + b) / 2 - crop:.9f}b",
                    "speed": 2,
                    "pitch": 12,
                    "len": "0.143b",
                    "level": (1.74, 1.3, 1.4, 2.32, 0.94)[j] if i == 5 else 1.23,
                    "pan": 0.61 * (-1) ** (i + j),
                    "tone": 0.84,
                    "fade": "15ms",
                }
            )
    auto = {
        k: {"points": [[f"{t:.6f}b", v] for t, v in pts]}
        for k, pts in (
            ("hold", gate),
            ("power", power),
            ("winding", winding),
            ("spin", spin),
            ("fuel", tune),
            ("turn", side),
        )
    }
    fx = [
        "width width=0",
        "lp cutoff=134",
        "lp cutoff=134",
        "hp cutoff=61",
        {"type": "freeze", "hold": move("hold", 0, 1), "size": f"{16 / 98:.9f}s"},
        {"type": "freqshift", "kind": "bode", "shift": move("fuel", 0, 196), "mix": 1},
    ]
    for _ in range(4):
        fx.extend(
            [
                {"type": "freqshift", "kind": "dual", "shift": move("spin", 0, 1.25), "mix": 1},
                "width width=0",
            ]
        )
    fx.extend(
        [
            {"type": "gain", "gain": move("power", "-100dB", 119.9)},
            {
                "type": "wavefold",
                "kind": "octave",
                "folds": 0.05,
                "symmetry": 0,
                "spread": 0,
                "mix": move("winding", 0.21, 0.1),
            },
            "hp cutoff=49",
        ]
    )
    starter = {"fx": fx, "auto": auto, "pan": move("turn", -0.31, 0.62), "sends": {"coil": "0dB"}}
    coil = {
        "fx": [
            "width width=0",
            {"type": "rollscore", "dry": 0, "gestures": sparks},
            "hp cutoff=155",
            "wavefold kind=octave folds=0.05 mix=0.28",
            "hp cutoff=125",
            "gain gain=5dB",
        ]
    }
    return {"starter": starter, "coil": coil}


def helix(ignition):
    # After the last five-note try, keep a little of its first G
    # turning. Take it to the last three bars before High water.
    def roll(reads):
        return {"type": "rollscore", "dry": 0, "gestures": reads}

    def carry(a, b, width, rate=1):
        return roll(
            [
                {
                    "at": f"{b:.9f}b",
                    "from": f"{a:.9f}b",
                    "len": f"{width:.9f}b",
                    "speed": rate,
                    "pitch": 12 * math.log2(rate),
                    "fade": "0.8ms",
                }
            ]
        )

    head = RETURN * SCENE / Q - 3.75
    end = END / Q - 2 * BAR / Q
    lead = end - 3 * BAR / Q
    turns = ((0, 3, 5, 7, 10), (0, 2, 3, 5, 7, 10), (0, 2, 4, 5, 7, 9))
    # Each rung rises. Open a lower octave underneath as the
    # upper one climbs out of reach. Meet at the G in the middle.
    ignition["starter"]["sends"]["shaft"] = "0dB"
    path = ["width width=0", "lp cutoff=238", "lp cutoff=238"]
    for _ in range(7):
        path.append(carry(head, head + 12, 0.18))
        head += 12
    ignition["shaft"] = {"fx": path, "out": "pinion", "sends": {"crown": "0dB"}}
    for octave, name in enumerate(("pinion", "crown")):
        reads = []
        rate = 2**octave
        phase = lead
        for bar, steps in enumerate(turns):
            a = lead + bar * 4
            for i, note in enumerate(steps):
                span = (14 - i) / 15 if not bar else 2 / 3
                b = a + span
                while phase < b and phase < end - 0.31:
                    # Two full periods to the next launch. The
                    # instantaneous speed sweeps up at each joint.
                    up = steps[i + 1] if i + 1 < len(steps) else 12
                    travel = (phase - a) / span
                    pitch = note + (up - note) * max(0, (travel - 0.65) / 0.35) ** 2
                    step = 2 ** (pitch / 12)
                    hop = 2 * BPM / 60 / (196 * step * rate)
                    angle = math.pi * pitch / 24
                    level = (math.cos if octave else math.sin)(angle)
                    peak = 0.14 if bar else 0.34
                    arc = (
                        min(travel / peak, 1)
                        if travel < peak
                        else max(0, 1 - (travel - peak) / 0.32)
                    )
                    swell = 0.21 + 0.79 * math.sin(math.pi / 2 * arc) ** 2
                    swell *= min(1, (end - 0.31 - phase) / 0.12)
                    if bar:
                        swell *= (1.12, 0.95, 0.95, 1.19, 1, 0.93)[i]
                    if bar == 2 and i == 5:
                        swell *= 0.73
                    if not note:
                        swell *= 1.28
                    if not bar:
                        swell *= (1.31, 1.14, 1.1, 0.89, 0.77)[i]
                    reads.append(
                        {
                            "at": f"{phase:.9f}b",
                            "from": f"{head + 1 + 0.014:.9f}b",
                            "len": f"{2 * hop:.9f}b",
                            "speed": step,
                            "pitch": pitch,
                            "fade": f"{hop:.9f}b",
                            "level": round(level * swell, 6),
                        }
                    )
                    phase += hop
                a = b
        ignition[name] = {
            "fx": [
                carry(head, head + 1, 0.18 / rate, rate),
                roll(reads),
                "hp cutoff=172",
                "gain gain=2dB" if octave else "gain gain=4.5dB",
            ],
            "out": "belt",
        }
    ignition["belt"] = {
        "auto": {"turns": curve([(lead * Q + j * BAR / 2, (j % 2) * 2 - 1) for j in range(7)])},
        "pan": move("turns", 0, 0.73),
        "gain": "0dB",
        "sends": {"burr": "0dB"},
    }
    ignition["burr"] = {
        "auto": {
            "drag": curve(
                [
                    (0, 0),
                    ((lead - 0.1) * Q, 0),
                    (lead * Q, 1),
                    ((lead + 3.89) * Q, 1),
                    ((lead + 4) * Q, 0),
                ]
            )
        },
        "fx": [
            "gain gain=21dB",
            "wavefold kind=serge folds=.61 symmetry=0 spread=0 mix=1",
            "hp cutoff=1000",
            "lp cutoff=5300",
        ],
        "gain": move("drag", "-120dB", 96),
    }


def fast_nylon(events):
    start = GEAR * SCENE + 4 * BAR
    return sorted(x for x in events if start <= x[0] < (GEAR + 1) * SCENE)


def fret(name):
    letter = name[:-1]
    return 12 * (int(name[-1]) + 1) + (
        "C",
        "Db",
        "D",
        "Eb",
        "E",
        "F",
        "Gb",
        "G",
        "Ab",
        "A",
        "Bb",
        "B",
    ).index(letter)


def stroke_patch(high):
    return {
        "synth": {
            "amp": "a=1.5ms d=160ms s=0.84 r=170ms",
            "pitch": move("bend", 0, 1),
            "layers": [
                {
                    "type": "acguitar",
                    "acguitar": {
                        "kind": "blanca",
                        "pick": 0.87 if high else 0.38,
                        "sustain": 0.73 if high else 0.81,
                        "spread": 0.35,
                        "pickpos": move("bridge", 0.5, 1),
                        "mute": move("pad", 0.07, 1),
                        "body": move("wood", 0.72, 1),
                    },
                }
            ],
        }
    }


def hands(events, reset=False, straight=False):
    events = fast_nylon(events)
    assert len(events) == 9
    parts = []
    for high, name in enumerate(("flesh", "nail")):
        last = 0
        reach = 0
        fatigue = 0
        notes = []
        gestures = []
        for i, (at, chord, length, velocity) in enumerate(events):
            strings = chord.split(",")
            n = strings[high]
            place = fret(n) - (64 if high else 59)
            # A wide stretch costs more than moving two fingers in parallel.
            spread = fret(strings[1]) - fret(strings[0])
            travel = place - last if i and not reset else 0
            hand = math.tanh((travel + reach) / 4.7)
            down = i % 2 == 0
            lead = down != bool(high)
            # The old chord onset is the centre of the two contacts.
            gap = 0.012 + 0.005 * spread + 0.003 * (i % 3)
            lag = 0 if straight else gap * (0.5 - int(lead))
            attack = at + lag * Q
            stop = at + length - Q * (0.12 * fatigue + 0.025 * (not lead) + 0.055 * max(0, hand))
            accent = velocity + (0.085 if lead else -0.027) - 0.044 * fatigue
            notes.append((attack, n, stop - attack, accent))
            pos = 0.59 + (0.086 if high else -0.064) + 0.17 * hand + (0.068 if down else -0.046)
            # The two delay lines speak sharp here. Keep the little attack glide.
            trim = 0.152 - 0.004 * (fret(n) - 60)
            damp = 0.025 + 0.082 * fatigue + 0.026 * abs(hand)
            height = 0.115 * hand - 0.043 * fatigue

            def row(t, pos, mute, body, offset, gestures=gestures, trim=trim):
                gestures.append((t / Q, pos - 0.5, mute - 0.07, body - 0.72, offset - trim))

            row(attack - 0.1 * Q, pos, damp, 0.75 - 0.2 * hand, height)
            row(attack + 0.018 * Q, pos, damp, 0.75 - 0.2 * hand, height)
            row(attack + 0.088 * Q, pos - 0.073, 0.028, 0.93 - 0.16 * fatigue, 0.41 * height)
            row(attack + 0.27 * Q, 0.56 + 0.23 * hand, 0.032, 0.72, -0.037 * hand)
            row(stop - 0.19 * Q, 0.38 + 0.26 * hand, 0.12, 0.62, -0.012 * fatigue)
            row(stop - 0.041 * Q, 0.5, 0.48 + 0.33 * fatigue, 0.5, -0.073 + 0.042 * hand)
            row(stop + 0.07 * Q, 0.5, 0.91, 0.36, -0.086)
            if not reset:
                reach = 0.38 * reach + 0.46 * travel
                fatigue = 0.48 * fatigue + 0.25 * abs(hand) + 0.25 * min(1, spread / 5)
                last = place
        auto = {
            lane: {"points": [[f"{r[0]:.9f}b", round(r[j], 7)] for r in gestures]}
            for j, lane in enumerate(("bridge", "pad", "wood", "bend"), 1)
        }
        parts.append(
            {
                "name": name,
                "patch": stroke_patch(high),
                "gain": "-11.5dB",
                "pan": 0.33,
                "score": score(notes),
                "auto": auto,
            }
        )
    return parts


def rainbox(tracks, nylon, events):
    dyads = fast_nylon(events)
    first = dyads[0][0] / Q
    last = dyads[-1][0] / Q

    def lane(points):
        return {"points": [[f"{t:.9f}b", round(v, 7)] for t, v in points]}

    nylon["auto"]["hands"] = lane(
        [(0, 0), (first - 0.23, 0), (first - 0.12, 1), (last + 1.04, 1), (last + 1.41, 0)]
    )
    nylon["fx"].append({"type": "gain", "gain": move("hands", "0dB", -120)})
    # Winding up, the pad gets five counts and the nail gets eight.
    # Unwind in the opposite order. The second delay completes thirteen.
    pads = [(0, 0)]
    picks = [(0, 0)]
    tension = [(0, 0)]
    throw = [(0, 0)]
    for i, (tick, _, length, _) in enumerate(dyads):
        a = tick / Q
        b = a + length / Q
        for j, part in enumerate((pads, picks)):
            part.extend([(a - 0.37, part[-1][1]), (a - 0.11, (i + j) % 2)])
        tension.extend(
            [
                (a - 0.03, 0.08),
                (a + 0.22, 0.93 if i % 2 else 0.63),
                (b - 0.14, 0.43),
                (b + 0.18, 0.11),
            ]
        )
        throw.extend(
            [
                (a - 0.10, 0),
                (a + 0.11, 0.08),
                (b - 0.4, 0.42),
                (b - 0.1, 1),
                (b + 0.28, 0.51),
                (b + 0.48, 0),
            ]
        )
    # Twice the sub and its double strike in unison with the returning nail.
    # Leave the kick in place; let the double give way more than the sub.
    lift = [(0, 0)]
    for tick, _, _, _ in dyads[1::4]:
        strike = tick / Q + 5 / 4
        lift.extend(
            [(strike - 0.14, 0), (strike - 0.05, 1), (strike + 0.43, 1), (strike + 0.61, 0)]
        )
    for tr in tracks:
        if tr["name"] in ("sump", "rind"):
            tr.setdefault("auto", {})["lift"] = lane(lift)
            depth = -5.5 if tr["name"] == "sump" else -7
            tr.setdefault("fx", []).append({"type": "gain", "gain": move("lift", "0dB", depth)})
    parts = hands(events)
    for j, tr in enumerate(parts):
        tr["out"] = "seat"
        tr["auto"]["reverse"] = lane((pads, picks)[j])
        tr["pan"] = (-0.24, 0.31)[j]
        tr["sends"] = {"five": move("reverse", "-1dB", -79), "eight": move("reverse", "-80dB", 79)}
        tracks.append(tr)

    def wall(time, pan, hz):
        return {
            "gain": "-11dB",
            "pan": pan,
            "fx": ["hp cutoff=258", f"delay time={time}ms mix=1 feedback=0.06 tone={hz}"],
        }

    def blade(n, pan, dest):
        return {
            "pan": pan,
            "gain": "2dB",
            "out": "corners",
            "fx": [
                "width width=0",
                "hp cutoff=240",
                f"delay time={n}/16 feedback=0 mix=1 tone=5400",
            ],
            "sends": {dest: "0dB"},
        }

    def latch(n):
        return {
            "out": "latch",
            "fx": ["width width=0", f"delay time={n}/16 feedback=0 mix=1 tone=3600"],
        }

    return {
        "seat": {
            "out": "clutch",
            "fx": [
                "hp cutoff=143",
                "lp cutoff=7600",
                "filter kind=peak cutoff=760Hz gain=-1.2dB q=1.1",
            ],
            "sends": {"screen": "0dB", "mirror": "0dB", "velvet": "0dB"},
        },
        "screen": wall(6.7, -0.84, 2970),
        "mirror": wall(16.2, 0.71, 2120),
        "velvet": {
            "auto": {"tension": lane(tension), "toss": lane(throw)},
            "gain": move("toss", "-12dB", 13),
            "fx": [
                "hp cutoff=250",
                {
                    "type": "plate",
                    "kind": "emt140",
                    "decay": move("tension", 0.14, 0.31),
                    "damp": move("tension", 0.65, -0.47),
                    "spread": 0.88,
                    "mix": 1,
                },
                "lp cutoff=5200",
                "compressor key=seat threshold=-37dB ratio=5 attack=1ms release=115ms",
            ],
        },
        "five": blade(5, -1, "plus8"),
        "eight": blade(8, 1, "plus5"),
        # The master narrows the bass with two poles. Compensate the
        # low-mid side phase on the blades, not on the through signal.
        "corners": {
            "fx": [
                "filter kind=peak cutoff=740Hz q=0.96 gain=3dB",
                "width width=0.43 mono_below=100 bass_width=1",
                "width width=2 mono_below=off",
            ],
        },
        "plus8": latch(8),
        "plus5": latch(5),
        "latch": {
            "gain": "-5dB",
            "fx": [
                "hp cutoff=172",
                "spring kind=accutronics decay=0.54 dwell=0.42 drip=0.88 tone=0.74 mix=0.39",
                "lp cutoff=4100",
                "width width=0",
            ],
        },
    }


# Two short knocks, a leap down to G, then reach back up. No second
# attack for the low end of the long slide. The finger makes that note.
KNOCK = ("C2", "C3", "G2", "Eb3", "D3")
ANSWER_LOW = ("Ab1", "Ab2", "Eb2", "C3", "Bb2")
TURN_HOME = ("G1", "G2", "D2", "Bb2", "A2")
CLEAR = ("C2", "C3", "G2", "E3", "D3")
LATE = ("C3", "C4", "G3", "Eb4", "D4")


def cut_engine(lanes):
    lanes["rind"].clear()
    # Let the first three sweeps finish. Cut to the player's hand.
    # On the way back make the whole car wait where one bar went missing.
    for name, events in lanes.items():
        keep = []
        for event in events:
            t = event[0] / Q
            if 8 <= t < 24 and (t < 16 or name not in ("away", "back", "snap", "catch")):
                continue
            if 24 <= t < 48 and name not in ("nylon", "print", "squeak", "away", "back"):
                continue
            if 48 <= t < 52:
                continue
            if 52 <= t < 104:
                if name in ("horizon", "rind", "sump"):
                    continue
                if t < 68 and name in ("left", "right", "print", "squeak", "nylon", "hub"):
                    continue
                if t >= 68 and name in ("snap", "print", "nylon", "dust") and t % 8 < 4:
                    continue
                if 84 <= t < 96 and name in ("catch", "back", "away", "squeak"):
                    continue
            if 120 <= t < 156 and name in ("tail", "squeak", "reset"):
                continue
            if 132 <= t < 148 and name in ("hub", "sump", "catch", "away", "back", "right", "left"):
                continue
            if 208 <= t < 212 and name not in ("away", "back", "squeak"):
                continue
            if 212 <= t < 260:
                if name in ("sump", "nylon", "tail", "print"):
                    continue
                if t < 228 and name in ("left", "right", "sodium", "horizon", "catch", "dust"):
                    continue
                if 228 <= t < 244 and name in ("horizon", "sodium", "dust", "squeak"):
                    continue
                if t >= 244 and name not in ("snap", "hub", "sodium", "horizon", "away", "back"):
                    continue
                if 248 <= t < 252:
                    continue
            if 260 <= t < 288:
                if name in ("sump", "left", "right", "nylon", "sodium", "catch", "squeak"):
                    continue
                if t >= 268 and name not in ("horizon", "away", "back"):
                    continue
            keep.append(event)
        events[:] = keep

    def hit(name, t, note, length, level):
        lanes[name].append((t, note, length, level))

    # Short, high, back on the bottom. Put the foot in the spaces.
    # Displace the snare slightly further on each group of four.
    for i in range(6):
        t = (6 + i) * BAR
        for off, v in (
            ((0, 0.96), (78, 0.74), (141, 0.73)) if i % 2 == 0 else ((33, 0.93), (96, 0.84))
        ):
            hit("hub", t + off, "C2", 16, v)
        for off in (52 + i % 4 * 2, 150 + i % 4):
            hit("snap", t + off, "s", 13, 0.93)
        if i >= 2:
            for off in (34, 70, 128, 165):
                hit("dust", t + off, "h", 7, 0.58)
    # Don't signal the first hole with a fill. Just the fingers leaving
    # the string, then one rim shot on the way into the next bar.
    hit("snap", 52 * Q - 18, "rs", 6, 0.68)
    for i in range(4):
        t = (13 + i) * BAR
        for off in (0, 81, 112) if i % 2 == 0 else (36, 107, 174):
            hit("hub", t + off, "C2", 15, 0.9 if off < 40 else 0.77)
    # Give the floor a voice in the gaps. Answer the scooped note with
    # the two notes spelled out by the horn, a sixteenth late.
    for i, t in enumerate((72, 80, 88, 96)):
        hit("sump", t * Q + 2, ("Ab1", "G1", "C2", "C2")[i], 81, 0.82)
        hit("sump", t * Q + 107, ("Eb2", "D2", "G1", "G1")[i], 58, 0.69)
        for off, n in zip(
            (12, 75, 108, 144),
            (
                ("Eb4", "C4", "Bb3", "Ab3"),
                ("D4", "Bb3", "A3", "G3"),
                ("G4", "Eb4", "D4", "C4"),
                ("G4", "Eb4", "D4", "C4"),
            )[i],
            strict=True,
        ):
            hit("tail", t * Q + off, n, 27, 0.86)
    # Three beats of the same tune fit on the other side of the glass.
    # Introduce the high end before the delayed restart.
    for i in range(2):
        t = (55 + i) * BAR
        hit("horizon", t + 4, "C5", 17, 0.84)
        hit("horizon", t + 45, "G4", 26, 0.72)
        hit("horizon", t + 94, "Eb5", 80, 0.67)

    def line(t, notes, stretch=1, feel=0, end=-2):
        # Two bars stretched, one bar straight. Slightly late on the
        # second attack and straight back on the rail at the last one.
        for j, (off, n, dur, v) in enumerate(
            zip(
                (0, 29 + feel, 60 + feel, 85, 108),
                notes,
                (18, 16, 18, 12, 76),
                (0.87, 0.69, 0.82, 0.60, 0.94),
                strict=True,
            )
        ):
            at = t * Q + off * stretch
            hold = dur * stretch
            hit("rind", at, n, hold, v)
            if j == 4:
                falls[at] = end

    falls = {}
    line(8, KNOCK, 2)
    line(16, KNOCK, 2, 3)
    for i, notes in enumerate((KNOCK, ANSWER_LOW, KNOCK, TURN_HOME, KNOCK, KNOCK)):
        line(24 + 4 * i, notes, feel=(i * 3) % 5)
    # Chorus. On the fourth pass slide *up* to B-flat instead of down to G.
    for i, notes in enumerate((KNOCK, ANSWER_LOW, KNOCK, TURN_HOME)):
        line(52 + 4 * i, notes, feel=2 * i, end=1 if i == 3 else -2)
    # Leave the alternating bars to the reeds and the bass drum.
    for i, notes in enumerate((ANSWER_LOW, TURN_HOME, LATE, LATE, KNOCK)):
        line(68 + 8 * i, notes, feel=i)
    # Behind the two guitars: each stroke answers the last. A long pedal
    # suddenly left in the clear, then the low end is out of the tunnel.
    for i, n in enumerate(("F2", "Ab2", "F2", "D2", "G2")):
        hit("rind", (30 + i) * BAR + 3, n, 131, 0.78)
    line(140, TURN_HOME, 2)
    # The kick lands a bar late. Fill the first space with a double-
    # length reply, then hand the high part to the bars.
    line(212, KNOCK, 2)
    line(220, KNOCK)
    line(224, ANSWER_LOW)
    line(228, TURN_HOME, 2, 3)
    line(236, KNOCK, 2)
    line(244, LATE)
    # The missing bar is no longer missing: let the bass descend through
    # two octaves and bring the drums in on the bottom note.
    for i, n in enumerate(("C4", "G3", "Eb3", "C3", "G2", "Eb2")):
        hit("rind", 248 * Q + i * 32, n, 26, 0.91 - i * 0.04)
    line(252, KNOCK, 2)
    for i, notes in enumerate((CLEAR, TURN_HOME, CLEAR, CLEAR)):
        line(260 + 4 * i, notes, feel=i)
    line(276, CLEAR, 2, 0, 2)
    hit("rind", 284 * Q, "F2", 151, 0.86)
    return falls


def fretless(events, falls):
    # The neck has no stops. Start on the side of the previous note.
    # Take pressure off a repeated fret; dig in after a leap. Hold the
    # highest pressure for the start of the glissando, then roll away.
    curves = {k: [(0, 0)] for k in ("slide", "bite", "mouth")}
    prev = 36
    for t, n, dur, v in sorted(events):
        travel = fret(n) - prev
        prev = fret(n)
        pad = min(1, abs(travel) / 9)
        start = -max(-0.7, min(0.7, travel / 16))
        goal = falls.get(t, 0)
        weight = v * (0.65 + 0.33 * pad)
        for name, vals in (
            ("slide", (start, 0, 0.037, 0, goal, goal)),
            ("bite", (0.24, weight, 0.43, 0.96 if goal else 0.62, 0.45, 0.13)),
            ("mouth", (0.04, 0.24, 0.36, 0.51 if goal else 0.31, 0.96 if goal else 0.45, 0.18)),
        ):
            for frac, x in zip((0, 0.12, 0.27, 0.42, 0.69, 0.97), vals, strict=True):
                curves[name].append((t + frac * dur - 1, round(x, 5)))
    # Don't round the right-hand end of the song to milliseconds.
    # Give the bends, pressure and vowels the same clock as the notes.
    return {
        k: {"points": [[f"{t / Q:.9f}b", value] for t, value in points]}
        for k, points in curves.items()
    }


def dashboard(solo):
    return {
        # The direct line carries the bottom. In parallel, a cabinet on
        # the floor and its early reflection in the open boot.
        "axle": {
            "fx": [
                "hp cutoff=86",
                "bassamp kind=acoustic360 drive=.58 tone=.62 punch=.72 cab=.85 spread=.41 mix=1",
                "width width=0",
                "compressor threshold=-24dB ratio=4 attack=12ms release=135ms",
                "duck by=hub depth=-3dB attack=1ms release=85ms",
            ],
            "sends": {"boot": "-9dB"},
        },
        "boot": {
            "pan": 0.38,
            "fx": ["hp cutoff=242", "delay time=17ms feedback=.13 mix=1 tone=3800"],
        },
        # Squeeze the middle of the note through two formants. Cross
        # the windscreen as the last note sinks under the finger.
        "throat": {
            "auto": {"travel": solo["mouth"]},
            "pan": move("travel", -0.46, 1.18),
            "fx": [
                "hp cutoff=183",
                {
                    "type": "wahbox",
                    "kind": "qzone",
                    "pedal": move("travel", 0.11, 0.84),
                    "q": 0.84,
                    "drive": 0.48,
                    "range": 0.72,
                    "spread": 0.31,
                    "mix": 1,
                },
                "bassamp kind=b15 drive=.5 tone=.72 punch=.58 cab=.7 mix=.84",
                "lp cutoff=3300",
                "width width=0",
                "delay time=13ms feedback=0 tone=4100 mix=.28",
            ],
        },
    }


def build():
    lanes = defaultdict(list)
    for row, scene in enumerate(SCENES):
        intro, fast, tunnel, out = (
            scene == "parked",
            scene == "fast",
            scene == "underpass",
            scene == "clear",
        )
        verse = scene.startswith("low")
        second = scene == "low again"
        assert len(ROAD[scene]) == SPAN
        for b, k in enumerate(ROAD[scene]):
            t = (row * SPAN + b) * BAR
            root, answer, chord, dyad = VOICES[k]
            # Let the rubber hang for 7 to 12 ticks against the light's straight clock.
            late = (7, 9, 11, 12, 10, 8)[(b + row) % 6]
            gap = b == SPAN - 1 and not out
            limit = BAR - Q if gap else BAR

            def add(name, off, n, dur, v, t=t, limit=limit):
                if off < limit:
                    lanes[name].append((t + off, n, min(dur, limit - off), v))

            # Take out the blades and kit in the underpass. At the far end
            # build the pickup one motor stroke at a time.
            if tunnel:
                add("sodium", 0, chord, BAR - 9, 0.48)
                if b in (0, 4, 8, 10, 12):
                    add("nylon", 4, dyad, 91, 0.59)
                if b == 9:
                    add(
                        "horizon",
                        Q + 5,
                        "C4",
                        Q * 2,
                        0.55,
                    )
                if b >= 8:
                    add("sump", 0, root, 132, 0.58)
                    for j in range(b - 7):
                        add("reset", limit - 8 * (b - 7 - j), "D3", 4, 0.32 + 0.083 * j)
                continue
            if out and b >= 9:
                # Six attacks per 90 bpm bar. The first pair of bars carries
                # the motor; the second pair hands off the tune.
                for j in range(6):
                    off = j * (2 * Q // 3)
                    if j % 3 == 0:
                        add("sump", off, root, 54, 0.66)
                    if b < 11:
                        add(
                            "catch",
                            off,
                            "C3" if j % 3 == 0 else "G3",
                            8,
                            0.74 if j % 3 == 0 else 0.53,
                        )
                    else:
                        add("horizon", off, HIGH[(b - 11) * 6 + j], 19, 0.64)
                if b == 12:
                    add("sodium", 0, chord, 119, 0.55)
                continue

            # The blades run dry for three bars at the gear change. When the
            # beat comes back its downbeat has slipped onto the blade motor.
            groove = verse or (fast and b >= 3) or (intro and b >= 7) or (out and b < 6)
            if intro or verse or out:
                # Arrest the sample on the upstroke. A different bank takes over
                # before the cut, so the delay misses the second downbeat.
                if not intro or b < 7 or b % 2 == 0:
                    add(
                        "print",
                        late,
                        chord,
                        108 if intro or out else 43,
                        0.59 if intro else 0.74,
                    )
                if verse and b % 4 != 3:
                    add("print", 2 * Q + 24 + late, dyad, 17, 0.49)
                if b in (3, 6, 7, 11):
                    add("nylon", Q + 20, dyad, 31, 0.67)
                if (second and b >= 4) or (out and b < 6):
                    add("sodium", 3, chord, 135, 0.52)
            if verse or (intro and b < 4):
                for j, (slot, n, dur) in enumerate(VIEW[b]):
                    if intro and b and j:
                        continue
                    at = slot * TICK + (4 if slot % 2 else 0)
                    add("horizon", at, n, dur * TICK - 5, 0.71 if j == 0 else 0.60)
                    if second and dur >= 4 and b >= 3:
                        add(
                            "tail",
                            at + 5,
                            n[:-1] + str(int(n[-1]) - 1),
                            dur * TICK - 8,
                            0.65,
                        )
            if fast and b < 3:
                # A glimpse of the tunnel before the motor takes the downbeat.
                # Same Ab voicing as the tunnel mouth, no sub under it.
                add("sodium", 0, VOICES["AAE"[b]][2], BAR - 9, 0.45)
                if b == 0:
                    add("nylon", 4, VOICES["A"][3], 91, 0.59)
            if fast and b >= 4:
                # Pull the handle into a descending zipper; then unwind it.
                reverse = b in (6, 9, 10, 11)
                offsets = (0, 12, 29, 52, 82) if reverse else (0, 30, 53, 70, 82)
                for j, off in enumerate(offsets):
                    if b % 2 and j == 1:
                        continue
                    add(
                        "tail",
                        off,
                        ("C4", "Bb3", "G3", "Eb3", "D3")[4 - j if reverse else j],
                        10,
                        0.74 - 0.055 * j,
                    )
                add("nylon", 2 * Q + late, dyad, 68, 0.64)
            if out and b < 8:
                # Clear the thirds: E-flat becomes E-natural before the end.
                add(
                    "horizon",
                    3,
                    ("G4", "B4", "A4", "F4", "D4", "E4", "G4", "B4")[b],
                    87,
                    0.65,
                )
            if groove:
                # Broken two and four. The snare is late even when the hats catch up.
                kicks = ((0, 7, 10), (0, 3, 11), (0, 6, 9, 14), (2, 8, 11))[(b + int(second)) % 4]
                if fast:
                    kicks = tuple(s for s in range(16) if (16 * b + s) % SPAN in (0, 8))
                for j, s in enumerate(kicks):
                    add(
                        "hub",
                        s * TICK + (3 if s % 2 and not fast else 0),
                        "C2",
                        17,
                        0.96 if not j else 0.78,
                    )
                for q in (2,) if fast else (1, 3):
                    add("snap", q * Q + 5, "s", 14, 0.93)
                    if (b + q) % 3 == 1:
                        add("snap", q * Q - 8, "rs", 5, 0.37)
                for s in (0, 2, 4, 6, 8, 10, 12, 14):
                    if (b + s) % 5 and (not fast or s % 4):
                        add(
                            "dust",
                            s * TICK + (late if s % 4 else 1),
                            "oh" if s == 10 and b % 3 == 0 else "h",
                            7,
                            0.66 if s % 4 else 0.42,
                        )
                if fast:
                    for step in kicks:
                        add("sump", step * TICK + 1, root, 45, 0.84)
                else:
                    add("sump", 1, root, 59, 0.87)
                    add("sump", 2 * Q + (late if b % 2 else 0), root, 52, 0.80)
                if not intro:
                    add("rind", Q + 24 + late, answer, 18, 0.65)
                    if fast or b % 4 == 2:
                        add("rind", BAR - 27, root, 16, 0.69)
            elif b >= 3:
                add("sump", 9, root, 110, 0.56)
            for s in range(16):
                # A blade leaves the stop at zero, hits the top at five,
                # and sets out for home at eight. Keep rolling across bars.
                turn, phase = divmod(b * 16 + s, SPAN)
                if phase == 0:
                    add("catch", s * TICK, "C3" if turn % 2 else "G2", 11, 0.8)
                    # A squeak develops on alternate strokes. The squeak and
                    # the stop trade positions on the return from the tunnel.
                    if not second and turn % 2 == 0:
                        add("squeak", s * TICK, "G5" if not out else "A5", 9, 0.69)
                    add("away", s * TICK, "G3", 54, 0.75 if fast else 0.62)
                if phase == 5 and not intro:
                    add("catch", s * TICK, "Bb3" if not out else "B3", 6, 0.56)
                if phase == 8:
                    add("back", s * TICK, "D3", 43, 0.58 if not fast else 0.77)
                    if fast or second:
                        add("catch", s * TICK, "D3", 8, 0.63)
                    if second or (fast and turn % 2 == 1):
                        add("squeak", s * TICK, "D5", 9, 0.64)
                if fast and phase in (1, 3, 5, 7, 10) and (b >= 2 or phase in (1, 3)):
                    add("reset", s * TICK, "C3" if phase < 5 else "G3", 4, 0.54)
            if gap and not intro:
                for j in range(6):
                    add("snap", limit - 24 + 4 * j, "rs", 3, 0.23 + 0.084 * j)
    sing(lanes)
    falls = cut_engine(lanes)
    mist = drops(lanes)
    traffic = pass_by(lanes)
    passage = {name: fold_tunnel(lanes, i) for i, name in enumerate(("arch", "vault"))}
    # Bare upstroke. The first hat waits for the new bass to speak.
    hit = GEAR * SCENE + 4 * SPAN * TICK
    for name in ("dust", "squeak", "reset"):
        lanes[name][:] = [n for n in lanes[name] if not hit - Q <= n[0] < hit + Q]
    # Shorten the bass just after the first bare kick. A half-beat of
    # air, then the answering note takes the weight.
    lanes["sump"] = [(t, n, 19 if t == hit + 1 else span, v) for t, n, span, v in lanes["sump"]]
    tracks = []

    def track(name, patch, gain, pan=0, send=None, fx=()):
        tr = {
            "name": name,
            "patch": patch,
            "gain": f"{gain}dB",
            "pan": pan,
            "score": score(lanes.pop(name)),
        }
        if send is not None:
            tr["sends"] = {"road": f"{send}dB"}
        if fx:
            tr["fx"] = list(fx)
        tracks.append(tr)

    def synth(about, layers, amp, **kw):
        return {"about": about, "synth": {"layers": layers, "amp": amp, **kw}}

    def blade(rise):
        return synth(
            "Filtered noise moving across the screen.",
            [{"type": "noise", "color": "white"}],
            "16ms 314ms 0.33 68ms" if rise else "6ms 396ms 0.22 58ms",
            env={"wipe": "465ms 40ms 1 46ms"},
            filters=[
                "hp cutoff=360",
                {
                    "kind": "lp",
                    "cutoff": {
                        "value": 1160 if rise else 8300,
                        "mod": [{"src": "env.wipe", "amount": 2.82 if rise else -2.82}],
                    },
                    "q": 1.2,
                },
            ],
        )

    hub = synth(
        "Crushed kick with a second harmonic for small speakers.",
        ["sine", "sine ratio=2 level=-8dB", "triangle ratio=3 level=-19dB"],
        "1ms 134ms 0.23 84ms",
        env={"knock": "0.4ms 34ms 0 14ms"},
        pitch={"value": -3, "mod": [{"src": "env.knock", "amount": 30}]},
        drive=0.31,
    )
    sump = synth(
        "Low rounded square with a centred sub.",
        ["sine", "triangle ratio=2 level=-9dB", "square ratio=1.003 level=-16dB"],
        "6ms 156ms 0.62 78ms",
        filters=["lp cutoff=430 q=0.82"],
    )
    frame = synth(
        "Muted chord cut out of an FM electric piano.",
        [
            {"name": "felt", "ratio": 1.007, "audible": False},
            {
                "pm": [
                    {
                        "from": "felt",
                        "depth": {
                            "value": 0.12,
                            "mod": [{"src": "env.hit", "amount": 2.4}],
                        },
                    }
                ]
            },
            "sine ratio=3.01 level=-15dB",
        ],
        "7ms 240ms 0.34 64ms",
        env={"hit": "1ms 84ms 0.02 30ms"},
    )
    track("hub", hub, -6, fx=["crush bits=11 rate=16000 mix=0.38"])
    track(
        "sump",
        sump,
        -7,
        fx=[
            {
                "type": "pump",
                "on": "hub",
                "depth": "-4dB",
                "attack": "1ms",
                "release": "105ms",
            }
        ],
    )
    solo = fretless(lanes["rind"], falls)
    board = synth(
        "The finger rocks across the epoxy as the note dies.",
        [
            {
                "type": "upright",
                "upright": {
                    "kind": "fretless",
                    "body": 0.66,
                    "bright": 0.76,
                    "sustain": 0.79,
                    "spread": 0.17,
                    "bend": move("slide", 0, 1),
                    "slap": move("bite", 0.04, 0.94),
                },
            }
        ],
        "2ms 0 1 48ms",
    )
    track(
        "rind",
        board,
        -11,
        0,
        fx=[
            "width width=0",
            "hp cutoff=33",
            "lp cutoff=5800",
            "compressor threshold=-21dB ratio=2.4 attack=17ms release=120ms",
            "duck by=hub depth=-3dB attack=1ms release=74ms",
        ],
    )
    neck = tracks[-1]
    neck["auto"] = solo
    neck["sends"] = {"axle": "-8dB", "throat": move("mouth", "-18dB", 13)}
    track(
        "snap",
        "909",
        4,
        0.06,
        -14,
        ["crush bits=9 rate=14000 mix=0.45", "lp cutoff=8600"],
    )
    track("dust", "909", 8, 0.32, fx=["lp cutoff=11700"])
    squeak = synth(
        "High rubber squeak, pinched down an octave in one stroke.",
        ["triangle", "sine ratio=4.92 level=-6dB", "sine ratio=7.8 level=-8dB"],
        "2ms 54ms 0 22ms",
        env={"letgo": "1ms 62ms 0 8ms"},
        pitch={"value": 0, "mod": [{"src": "env.letgo", "amount": 12}]},
    )
    track("squeak", squeak, -13, 0.28, -18, ["hp cutoff=2250"])
    track("catch", "nias-fondrahi", -4, -0.12, -16, ["hp cutoff=236", "lp cutoff=3500"])
    track("away", blade(True), -15, -0.42, -20, ["transient attack=2.4 sustain=-1"])
    track("back", blade(False), -16, 0.42, -20, ["transient attack=2.4 sustain=-1"])
    track("reset", "synthdrum-dfam", -9, -0.25, -16, ["hp cutoff=270", "lp cutoff=4000"])
    track(
        "print",
        frame,
        -14,
        -0.17,
        -16,
        [
            "hp cutoff=170",
            "tape drive=0.27 warmth=0.59",
            "crush bits=11 rate=18000 mix=0.23",
        ],
    )
    chords = list(lanes["nylon"])
    track("nylon", "acguitar-blanca", -9, 0.33, -13, ["hp cutoff=250", "lp cutoff=4200"])
    track("sodium", "juno-pad", -13, 0.04, -14, ["hp cutoff=250", "lp cutoff=2500"])
    track("horizon", "bar-vibe", -13, 0.12, -15, ["hp cutoff=294", "lp cutoff=5400"])
    track(
        "tail",
        "yami-imorod",
        -10,
        -0.31,
        -16,
        [
            "filter kind=peak cutoff=1450Hz q=1.2 gain=-2.6dB",
            "lp cutoff=4200",
            "transient attack=3.4 sustain=-1.5",
        ],
    )

    a, b, c = (i * SCENE for i in (GEAR, BRIDGE, RETURN))
    motor = curve(
        [
            (0, 1),
            (a + 4 * BAR, 1),
            (b - 3 * BAR, 0.88),
            (b - Q, 0.24),
            (b, 0),
            (b + 8 * BAR, 0),
            (c - Q, 1),
            (c + 3 * BAR, 1),
            (c + 8 * BAR, 0.86),
            (END, 1),
        ]
    )
    gleam = curve(
        [
            (0, 0.2),
            (SCENE, 0.4),
            (a - Q, 0.4),
            (a, 1),
            (a + 3 * BAR, 1),
            (a + 6 * BAR, 0.6),
            (b - Q, 1),
            (b, 0.1),
            (b + 4 * BAR, 0.45),
            (b + 8 * BAR, 0.15),
            (c, 0.7),
            (c + SCENE, 0.45),
            (END, 0),
        ]
    )
    for i, (name, key) in enumerate((("left", "away"), ("right", "back"))):
        reed = synth(
            "FM reed, a bright edge and a triangle underneath. The blade shapes the note.",
            [
                "triangle ratio=0.5 level=-4dB",
                "square ratio=1.003 level=-7dB" if i else "saw ratio=0.997 level=-7dB",
                {"name": "lip", "ratio": 2.002, "audible": False},
                {"pm": [{"from": "lip", "depth": move("gleam", 0.27, 1.85)}]},
                "sine ratio=3.01 level=-14dB",
            ],
            "17ms 215ms 0.43 128ms",
            filters=[{"kind": "lp", "cutoff": move("gleam", 1350, 2.35), "q": 0.87}],
        )
        track(
            name,
            reed,
            -9,
            0,
            -16,
            [
                {
                    "type": "vocoder",
                    "key": key,
                    "bands": 12,
                    "release": "134ms",
                    "attack": "3ms",
                    "noise": 0.02,
                    "mix": move("motor", 0, 1),
                },
                "hp cutoff=155",
                "lp cutoff=4750",
                {"type": "gain", "gain": move("motor", "-6dB", 8)},
                "transient attack=2.2 sustain=-1",
            ],
        )
        tr = tracks[-1]
        tr["auto"] = {"motor": motor, "gleam": gleam}
        tr["sends"]["lamp"] = move("gleam", "-20dB", 12)
    # Close the picture down to a single line before the tunnel breaks open.
    by_name = {tr["name"]: tr for tr in tracks}
    for name, sign in (("left", -1), ("right", 1)):
        tr = by_name[name]
        tr["pan"] = move("glass", 0, sign * 0.74)
        tr["auto"]["glass"] = curve(
            [
                (0, 0.55),
                (a, 1),
                (b - 4 * BAR, 0.7),
                (b, 0),
                (b + 4 * BAR, 0.18),
                (b + 8 * BAR, 1),
                (c, 0.7),
                (c + SCENE, 0.42),
                (END, 0),
            ]
        )
    for name in ("horizon", "print"):
        by_name[name]["fx"].append("duck by=tail depth=-4dB release=88ms")
    # Push the answer into the light as the kick falls through the blades.
    for name in ("left", "right"):
        tr = by_name[name]
        tr["auto"]["call"] = curve(
            [
                (0, 0.4),
                (Q * 6, 0.4),
                (SCENE, 0.12),
                (a - Q, 0.12),
                (a, 1),
                (a + 3 * BAR, 1),
                (a + 4 * BAR, 0.25),
                (b - Q, 0.25),
                (b, 0.56),
                (b + 4 * BAR, 0.38),
                (b + 8 * BAR, 0.9),
                (c, 0.24),
                (END, 0.18),
            ]
        )
        tr["fx"].append({"type": "gain", "gain": move("call", "-2dB", 4.4)})
        # Four motor turns are thirteen beats. Pass the foreground
        # between hands every four turns; reverse the lead at restart.
        # Six flashes between the long bass notes. Bring the blades
        # to the front for three exchanges, then let the horn finish.
        weight = [
            (0, 0),
            (67 * Q, 0),
            (68 * Q, 0.79),
            (78 * Q, 0.79),
            (79 * Q, 0),
            (a + 3 * BAR, 0),
        ]
        for scene, lead in ((a, "left"), (c, "right")):
            if scene == c:
                weight.append((scene - Q, 0))
            for group in range(int(scene == a), 4):
                open_at = scene + group * SPAN * Q
                close_at = open_at + SPAN * Q
                pressure = 1 if (name == lead) == (group % 2 == 0) else 0.61
                weight.extend([(open_at, pressure), (close_at - Q, pressure)])
            weight.append((scene + SCENE, 0))
        weight.append((END, 0))
        tr["auto"]["weight"] = curve(weight)
        tr["fx"].append({"type": "gain", "gain": move("weight", "0dB", 8.5)})
        tr["sends"]["arch" if name == "left" else "vault"] = "0dB"
    near = by_name["right"]
    near["auto"]["near"] = curve(
        [(0, 0), (b - 5 * BAR, 0), (b - BAR, 1), (b, 1), (b + Q, 0), (END, 0)]
    )
    near["fx"].append({"type": "gain", "gain": move("near", "0dB", 3.6)})
    by_name["dust"]["pan"] = 0.13
    by_name["dust"]["sends"] = {"mist": "0dB"}
    by_name["sump"]["fx"] += ["filter kind=peak cutoff=117Hz q=1.3 gain=2dB"]
    # The third attempt loses the chords. Leave the two moving lines
    # against each other until the first full bar of the restart.
    first = RETURN * SCENE - 5 * BAR
    coast = curve(
        [
            (0, 0),
            (first - Q, 0),
            (first, 0),
            (first + 7 * Q, 0),
            (first + 2 * BAR, 1),
            (first + 5 * BAR - Q, 1),
            (first + 5 * BAR, 0),
        ]
    )
    for name in ("sump", "sodium", "nylon"):
        tr = by_name[name]
        tr.setdefault("auto", {})["coast"] = coast
        tr["fx"].append(
            {"type": "gain", "gain": move("coast", "0dB", -14 if name != "sump" else -9)}
        )
    tr = by_name["sump"]
    tr["auto"]["slow"] = curve(
        [(0, 0), (first - Q, 0), (first, 1), (first + 5 * BAR - Q, 1), (first + 5 * BAR, 0)]
    )
    tr["fx"].append({"type": "gain", "gain": move("slow", "0dB", -5)})
    glass(by_name)
    # The fourth click meets the last swell and the twelfth slice.
    # Ride them together so the limiter lets go before the next slice.
    ignition = crank()
    for part in [
        *ignition.values(),
        *passage.values(),
        by_name["reset"],
        mist,
        by_name["sump"],
        by_name["sodium"],
        by_name["nylon"],
    ]:
        part["out"] = "clutch"
    helix(ignition)
    end = RETURN * SCENE - Q
    clutch = {
        "auto": {
            "ease": curve(
                [(0, 0), (end - 29.6, 0), (end - 24, 1), (end - 3, 1), (end, 0.6), (end + 4, 0)]
            )
        },
        "gain": move("ease", "0dB", -6.4),
    }
    assert not lanes
    return {
        "meta": {
            "title": "Between Wipes",
            "album": "The Rain Index",
            "track": 6,
            "year": 2026,
            "artist": "chirpers",
        },
        "about": "Four knocks and a slide down the neck. The wipers keep the missing downbeat.",
        "tempo": BPM,
        "event_stable": True,
        "tail": "5s",
        "ceiling": "-1.2dB",
        "tracks": tracks,
        "buses": {
            **rainbox(tracks, by_name["nylon"], chords),
            **dashboard(solo),
            **passage,
            **traffic,
            **ignition,
            "clutch": clutch,
            "mist": mist,
            "road": {
                "fx": [
                    "hp cutoff=310",
                    "reverb kind=room decay=1.12s mix=1 predelay=17ms",
                ]
            },
            "lamp": {
                "fx": [
                    "hp cutoff=420",
                    "delay time=5/16 feedback=0.29 mix=1 ping_pong=true tone=2800",
                    "reverb kind=plate decay=1.18s predelay=11ms mix=0.33",
                    "duck by=horizon depth=-8dB attack=5ms release=117ms",
                ]
            },
        },
        "master": {
            "fx": [
                "hp cutoff=26",
                "filter kind=peak cutoff=322Hz q=0.84 gain=-4.8dB",
                "filter kind=peak cutoff=1530Hz q=0.78 gain=-3.4dB",
                "filter kind=lowshelf cutoff=48Hz gain=-2.2dB",
                "width width=1.13 mono_below=145",
                "transient attack=2 sustain=-1.4",
                "gain gain=10.4dB",
                "limiter ceiling=-1.3dB release=113ms",
            ]
        },
    }


if __name__ == "__main__":
    target = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).resolve().parents[3] / "songs/chirpers16-t6.yaml"
    )
    target.write_text(json.dumps(build(), indent=2) + "\n")
