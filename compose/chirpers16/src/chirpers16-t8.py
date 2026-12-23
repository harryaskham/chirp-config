"""The Rain Index, 08. One Stair Missing — six steps to the street."""

import json
import math
import sys
from collections import defaultdict
from pathlib import Path

BPM = 162
STEP = 9 / 4  # A single beat of The Negative of Rain at 72 bpm.
FLIGHT = 9 * 4
# Eighteen flights. On the landing the kicks turn to face the other way.
FORM = [
    ("tiles", "FDGCFDGAF", 0.25),
    ("run", "FDGCFDGCA", 0.64),
    ("skip", "DAGFDGCAA", 0.77),
    ("rail", "AGDFAAEBA", 0.38),
    ("double", "AEQXAEQBA", 0.93),
    ("hole", "XXABQQABX", 0.27),
    ("race", "QABXQABEX", 0.98),
    ("turn", "AEXBQABXX", 0.66),
    ("below", "XXABQABXX", 0.16),
]
END = len(FORM) * 2 * FLIGHT
# Index by bass note. X and Q stand for C# and F# minor.
KEYS = {
    "F": ("F1", "C2", "A3,C4,E4,B4", "A3,E4"),
    "G": ("G1", "D2", "B3,D4,E4,A4", "B3,E4"),
    "A": ("A1", "E2", "G#3,B3,C#4,E4", "C#4,E4"),
    "D": ("D2", "A2", "F3,A3,C4,E4", "A3,C4"),
    "C": ("C2", "G2", "G3,B3,D4,E4", "B3,E4"),
    "B": ("B1", "F#2", "F#3,A3,C#4,D#4", "A3,D#4"),
    "X": ("C#2", "G#2", "E3,G#3,B3,D#4", "G#3,B3"),
    "Q": ("F#1", "C#2", "A3,C#4,E4,G#4", "A3,E4"),
    "E": ("E1", "B1", "G#3,B3,E4,F#4", "B3,F#4"),
}
# Begin with six notes of High water. Sharpen C, G and F on the far side.
WEST = ["A4", "C5", "B4", "G4", "E4", "F4"]
EAST = ["A4", "C#5", "B4", "G#4", "E4", "F#4"]
KICKS = [(0, 4, 8, 10), (0, 2, 5, 9), (0, 5, 6, 11), (0, 3, 8)]


def score(events):
    out = []
    prev = 0
    for at, note, length, velocity in sorted(events):
        gap = round(at - prev, 9)
        if gap < 0 or at + length > END:
            raise ValueError((note, at, length, prev))
        if gap:
            out.append(f"R/{gap:.11g}b")
        key, marker, extra = note.partition("^")
        out.append(f"{key}/{length:.11g}b@{velocity:.3f}{marker}{extra}")
        prev = at + length
    if prev < END:
        out.append(f"R/{END - prev:.11g}b")
    return " ".join(out)


# One strike feeds every read head, including the dry melody.
def tine():
    metal = {"kind": "mbira", "strike": 0.30, "cavity": 0.64, "buzz": 0.68}
    patch = {
        "synth": {
            "layers": [{"type": "chime", "decay": "2.1s", "chime": metal}],
            "amp": "a=2ms d=120ms s=0.92 r=220ms",
        }
    }
    return {
        "tempo": BPM,
        "tail": "0s",
        "tracks": [{"name": "iron", "patch": patch, "score": "E4/2b@0.94"}],
    }


def head(amp, **options):
    layer = {"type": "sample", "song": "stair", "root": "E4", **options}
    return {"synth": {"layers": [layer], "amp": amp}}


def remember(parts, play):
    # Clear the floor for E and the first complete statement of the tune.
    for name, hits in parts.items():
        if name != "rail":
            hits[:] = [h for h in hits if not 80 <= h[0] < 99]
        if name in ("bed", "negative"):
            hits[:] = [h for h in hits if not 360 <= h[0] < 396]
    # Quarter speed in the hollow middle, half speed at the later returns.
    for start, stretch, row in [(81, 1, WEST), (360, 4, EAST), (432, 2, EAST), (558, 2, EAST)]:
        # Fifteen shrinking intervals, 15+14+...+1 units in three beats.
        for i in range(15):
            # On the way down, unwind the steps in the opposite direction.
            k = 14 - i if start == 558 else i
            elapsed = k * (31 - k) / 80
            if start == 558:
                elapsed = 3 - elapsed
            at = start + stretch * (0.75 + elapsed)
            play("clack", at, row[(5 - k) % 6], 0.046, 0.88 - 0.025 * k)
    # Six chords from the other end of the rail. Answer the sub a stride later.
    for i, key in enumerate("XABQAX"):
        at = 378 + i * 3
        bass, _, _, pair = KEYS[key]
        lo, hi = pair.split(",")
        play("floor", at, bass, 1.09, 0.54)
        play("wake", at, lo, 2.44, 0.74)
        play("choir", at + 1.2, hi, 1.52, 0.79)
        play("clack", at + 1.2, hi, 0.066, 0.83)
        play("swell", at + 2, EAST[(5 - i) % 6], 0.82, 0.73)
    # Harmonise the holes, changing the chord by one scale step each time.
    struck = {hit[0] for hit in parts["rail"]}
    gaps = [n * STEP for n in range(16 * 16) if n * STEP not in struck]
    for i, flight in enumerate((1, 3, 4, 5, 6, 8, 9, 11, 13, 14)):
        at = gaps[flight]
        row = WEST if at < 252 else EAST
        play("clack", at, row[1], 0.064, 0.71)
        play("wake", at + 0.25, row[i % 6], 1.28, 0.72)
        play("choir", at + 0.75, row[(i + 2) % 6], 1.18, 0.70)
        play("swell", at + 1.25, row[(i + 4) % 6], 0.78, 0.77)


def pitch(note):
    # Semitones from C4.
    return (
        (int(note[-1]) - 4) * 12
        + {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}[note[0]]
        + note.count("#")
    )


def cut(at, source, span, semi, speed, level, pan, fade=9):
    return {
        "at": f"{at:g}b",
        "from": f"{source:g}b",
        "len": f"{span:g}b",
        "pitch": semi,
        "speed": speed,
        "level": level,
        "pan": pan,
        "fade": f"{fade}ms",
    }


def live_chords():
    # Heads launch every 20 ms on this pin. Keep the fundamental in
    # phase from one grain to the next by skipping whole cycles.
    # Let upper partials beat; this is a buzzing piece of iron.
    def hz(key):
        return 440 * 2 ** ((pitch(key) - 9) / 12)

    heads = []
    for t, k, root in [(81, 1, "E4"), (432, 2, "A4"), (558, 2, "E4")]:
        third = "G4" if t == 81 else "G#4"
        for dt, key, start, cycles, pan, level in [
            (1, "B3", 0.08, 4, -0.95, 1.45),
            (1.75, "E4", 0.11, 6, 0.94, 1.65),
            (3.25, third, 0.48, 6, 0.04, 1.3),
        ]:
            rate = (hz(key) - 50 * cycles) / hz(root)
            # The third runs backwards, ending in the attack.
            if dt == 3.25:
                rate = -rate
                start = 0.15 + 0.79 * k * abs(rate)
            heads.append(
                cut(
                    t + dt * k,
                    t + start,
                    (4.04 - dt) * k,
                    pitch(key) - pitch(root),
                    rate,
                    level,
                    pan,
                    25,
                )
            )
    return {
        "fx": [
            {"type": "rollscore", "dry": 0, "gestures": heads},
            "hp cutoff=125",
            "lp cutoff=4100",
            "width width=1.12 mono_below=155",
            "gain gain=-4.8dB",
        ]
    }


TURN = 2 * FLIGHT * next(i for i, row in enumerate(FORM) if row[0] == "turn")
STRIDE = BPM / 135


def procession(parts, absent):
    # The holes in sixteen flights give sixteen pitches. At the old tempo
    # the distance from the first to the last is exactly half a flight.
    assert 2 * (len(absent) - 1) * STRIDE == FLIGHT
    rail = {t: key for t, key, _, _ in parts["rail"]}
    heads = []
    for i, note in enumerate(absent + absent[-2::-1]):
        t = TURN + i * STRIDE
        # The west bank's white notes have gone. Retune the sharpened
        # keys instead. Take the last matching stroke with time to ring.
        key = {"C5": "C#5", "F4": "F#4", "G4": "G#4"}.get(note, note)
        # A reversed cut needs history for its pickup and the read offset.
        latest = t - (0.78 if i <= 15 else 1.36)
        last = max(at for at, n in rail.items() if n == key and at <= latest)
        semi = pitch(note) - pitch(key)
        speed = 2 ** (semi / 12)
        pan = 0.83 if i % 2 else -0.83
        if i <= 15:
            heads.append(cut(t, last, 0.64, semi, speed, 2.71, pan, 3))
        else:
            # Let the attack arrive at the heel, rather than leave it.
            heads.append(cut(t - 0.64, last + 0.64 * speed, 0.64, semi, -speed, 3.1, pan, 3))
    for name in ("ribbon", "stab", "back", "lift", "dust", "bed", "negative"):
        parts[name][:] = [e for e in parts[name] if not TURN <= e[0] < TURN + FLIGHT]
    # Restore one clap just beyond the pivot to seed the descent.
    play_at = TURN + FLIGHT / 2 + 0.083
    parts["back"].append((play_at, "cp", 0.145, 0.83))
    for name in ("boot", "left", "right", "floor"):
        parts[name][:] = [e for e in parts[name] if not TURN <= e[0] < TURN + FLIGHT / 2]
    # The sub changes key under each reversed clap. The final stride
    # crosses the clap on the landing and finds the band again.
    for i, root in enumerate(("B1", "C2", "F1", "E1", "A1")):
        steps = 5 - i
        t = TURN + FLIGHT / 2 - STRIDE * steps * (steps + 1) / 2
        parts["floor"].append((t, root, STRIDE * steps * 0.68, 0.48 + i * 0.05))
    return {
        "fx": [
            {"type": "rollscore", "dry": 0, "gestures": heads},
            "hp cutoff=170",
            "reverb kind=room decay=0.8s mix=0.14 predelay=19ms",
            "gain gain=3dB",
        ]
    }


def shoes(parts):
    # One clap, with its air, before the band stops. Fit a triangle
    # of five strides into the ascent, then walk the gaps backwards
    # using a fresh clap after the pivot.
    top = TURN + FLIGHT / 2
    snaps = [t for t, key, _, _ in parts["back"] if key == "cp"]
    before = max(t for t in snaps if t < TURN)
    after = min(t for t in snaps if t > top)
    events = []
    for i in range(1, 6):
        gap = STRIDE * i * (i + 1) / 2
        # Five fans of hat strokes, losing one stroke per landing.
        # Widen the intervals on the way up and close them on the way back.
        for n in range(i):
            delay = 0.22 + n * (n + 1) * 0.035
            level = 0.65 - 0.048 * n
            for t in (top - gap + delay, top + gap - delay):
                parts["dust"].append((round(t, 8), "C5", 0.055, level))
        duration = 0.36 + 0.074 * i
        rate = 2 ** (-i / 12)
        events.append(
            cut(
                top - gap + 0.84 - duration,
                before + duration * rate,
                duration,
                -i,
                -rate,
                1.12,
                -0.8,
                3,
            )
        )
        events.append(cut(top + gap - 0.36, after, duration, -i, rate, 1.12, 0.8, 3))
    return {
        "fx": [
            {"type": "rollscore", "dry": 0, "gestures": events},
            "hp cutoff=260",
            "lp cutoff=6200",
            "reverb kind=chamber decay=1.6s mix=.31 predelay=19ms",
            "gain gain=3dB",
        ]
    }


def flight_curve(points):
    return {"points": [[f"{u:.7f}b", v] for u, v in points]}


def ride(name, base, depth):
    return {"value": base, "mod": [{"src": "auto." + name, "amount": depth}]}


def forecast(parts, absent, below=False):
    holes = [i * STEP for i in range(32) if i * STEP not in {x[0] for x in parts["rail"]}]
    # Take the bass out from under both gaps. The two F1s at the
    # doors become two sets of eight answers, one per old stride.
    if not below:
        for name in ("floor", "bed", "negative"):
            parts[name][:] = [
                x for x in parts[name] if not any(h - 1 <= x[0] < h + 8 * STRIDE for h in holes)
            ]
    root = 440 * 2 ** ((pitch("F1") - 9) / 12)
    heads = []
    carrier = [(0, 0)]
    # Each read is an octave below the implied bass. The two products
    # of the ring are adjacent members of its harmonic series.
    pivot = TURN + FLIGHT / 2
    # At the turn, read the F1 six strides before the landing. Rectify the
    # pair to expose its spacing. Let that take the place of the old sub.
    if below:
        parts["floor"][:] = [x for x in parts["floor"] if not pivot <= x[0] < pivot + FLIGHT / 2]
    for i in reversed(range(16)) if below else range(16):
        key = absent[i]
        start = pivot + (15 - i) * STRIDE if below else holes[i // 8] + (i % 8) * STRIDE
        semi = pitch(key) - 36 - pitch("F1")
        speed = 2 ** (semi / 12)
        # Take two flights in the same time. The bass doubles back,
        # but both bright tones have to go up, then both have to go down.
        ranks = (1, 3, 6, 8, 6, 7, 8, 11, 10, 11, 7, 8, 9, 6, 5, 1)
        rank = ranks[i]
        f = 2 * root * speed
        hz = f * (rank + 0.5)
        value = math.log2(hz / 80) / 5
        carrier.extend([(start - 0.03, value), (start + 1.08, value)])
        reach = min(i, 15 - i) / 7
        pos = (1 if i % 2 else -1) * 0.61 * reach
        gain = (1.56 - 0.3 * reach) * (1 if i < 8 else 1.08)
        if i in (0, 15):
            gain = 1.19
        if i in (8, 9):
            gain = 1.78
        if below:
            heads.append(cut(start, pivot - 6 * STRIDE + 0.48, 1.035, semi, speed, 1.65, 0, 31))
            continue
        heads.append(
            cut(
                start,
                i // 8 * FLIGHT + 0.62,
                1.04,
                semi,
                speed,
                gain,
                pos,
                44,
            )
        )
    return {
        "auto": {"lift": flight_curve(carrier)},
        "fx": [
            "filter kind=bp cutoff=43.65Hz q=6",
            "filter kind=bp cutoff=43.65Hz q=6",
            {"type": "rollscore", "dry": 0, "gestures": heads},
            {"type": "ring", "freq": ride("lift", 80, 5), "mix": 1},
            "hp cutoff=55",
            "gain gain=-26dB",
            *(
                [
                    "wavefold kind=octave folds=0.05 symmetry=0 spread=0 mix=1",
                    "hp cutoff=51",
                    "lp cutoff=198",
                    "lp cutoff=198",
                    "gain gain=2dB",
                ]
                if below
                else []
            ),
        ],
    }


def balance_steps(tracks):
    voices = {tr["name"]: tr for tr in tracks}
    voices["floor"].setdefault("sends", {})["well"] = "0dB"
    voices["floor"]["sends"]["cellar"] = "0dB"
    for name in ("boot", "wake", "choir", "swell", "floor"):
        tr = voices[name]
        tr.setdefault("auto", {})["hush"] = flight_curve(
            [(0, 0), (51.45, 0), (51.75, 1), (54, 1), (54.34, 0)]
        )
        tr.setdefault("fx", []).append({"type": "gain", "gain": ride("hush", "0dB", -7.5)})
    for name in ("wake", "choir", "swell", "rail"):
        tr = voices[name]
        tr["auto"]["stone"] = flight_curve([(0, 0), (359, 0), (360, 1), (396, 1), (397, 0)])
        tr["fx"].append(
            {
                "type": "filter",
                "kind": "peak",
                "cutoff": 355,
                "q": 1.2,
                "gain": ride("stone", "0dB", -3.4),
            }
        )
    for name in ("boot", "floor", "left", "right"):
        tr = voices[name]
        tr.setdefault("auto", {})["top"] = flight_curve(
            [(0, 0), (521.75, 0), (522, 1), (539.72, 1), (540, 0)]
        )
        tr.setdefault("fx", []).append({"type": "gain", "gain": ride("top", "0dB", -2.5)})


def riser(lost):
    # The last of the returning strokes is the first missing note, B.
    # Let the ring answer in five on the way out. Split the distance
    # between the lines into five pulses, four, three, two and one.
    lost["sends"] = {"riser": "0dB"}
    # Come in one slow step early. Give the landing back to the rail.
    start = TURN + FLIGHT * 1.5 - STEP
    unit = STEP * 3 / 5
    stem = []
    tone = []
    # Bring the multiplier to a zero crossing on the first downbeat.
    rate = [
        (start - 2.701, math.log2(5) / 3),
        (start - 2.7, math.log2(5.57) / 3),
        (start - 0.001, math.log2(5.57) / 3),
    ]
    for i, note in enumerate(("C#4", "B3", "E4", "F#4", "G#4")):
        a = start + i * unit
        f = 440 * 2 ** ((pitch(note) - 9) / 12)
        speed = 0
        stem.append(
            cut(a, TURN + FLIGHT - 0.1, unit, 12 * math.log2(500 / 493.883), speed, 1, 0, 14)
        )
        for pts, v in ((tone, f / 600), (rate, math.log2(5 - i) / 3)):
            pts.extend([(a, v), (a + unit - 0.001, v)])
    return {
        "riser": {
            "sends": {"ferry": "0dB"},
            "pan": -0.48,
            "auto": {"tone": flight_curve(tone), "rate": flight_curve(rate)},
            "fx": [
                "width width=0",
                "filter kind=bp cutoff=493.883 q=12",
                {"type": "rollscore", "gestures": stem, "dry": 0},
                {"type": "freqshift", "kind": "bode", "shift": ride("tone", -500, 1000), "mix": 1},
                {"type": "ring", "freq": ride("rate", 1, 3), "mix": 1},
                "gain gain=-20.5dB",
            ],
        },
        "ferry": {
            "pan": 0.73,
            "auto": {"drop": flight_curve([(0, 0), (569.25, 0), (571.5, 0.6)])},
            "gain": ride("drop", "5dB", -6.5),
            "fx": [
                "width width=0",
                {
                    "type": "rollscore",
                    "dry": 0,
                    "gestures": [
                        cut(
                            start + 5 * unit + 0.085,
                            start + 5 * unit - 0.051,
                            5 * STEP - 0.13,
                            12 * math.log2(0.6),
                            -0.6,
                            1,
                            0,
                            22,
                        )
                    ],
                },
            ],
        },
    }


def inlay(tracks, lost):
    # Answer the descending whistle in contrary motion. On the
    # missing step leave the E to the felt hammers by themselves.
    relay = riser(lost)
    relay["ferry"]["out"] = "porch"
    start = TURN + 1.5 * FLIGHT + 2 * STEP
    centre = start + 2 * STEP
    relay["porch"] = {
        "auto": {
            "yield": flight_curve(
                [
                    (0, 0),
                    (centre - 0.03, 0),
                    (centre + 0.01, 1),
                    (centre + STEP - 0.01, 1),
                    (centre + STEP + 0.03, 0),
                ]
            )
        },
        "gain": ride("yield", "0dB", -120),
    }
    piano = next(t for t in tracks if t["name"] == "negative")
    piano["sends"]["ivory"] = "0dB"
    # Reflect the actual E across a fixed axis. A cent of mistuning
    # moves the reflected line the other way. The distance between
    # the two lines sets the count, not a second rhythm track.
    reads = []
    bias = []
    register = []
    balance = []
    lean = []
    for i, n in enumerate(("C#5", "B4", "E4", "F#5", "G#5")):
        a = start + i * STEP
        b = a + STEP
        reverse = i >= 2
        source = start - STEP + (STEP - 0.006 if reverse else 0.064)
        f = 440 * 2 ** ((pitch(n) - 9) / 12)
        power = (1.22, 1.21, 1.14, 1.14, 0.69)[i]
        reads.append(cut(a, source, STEP - 0.07, 0, -1 if reverse else 1, power, 0, 18))
        offset = (17, 6, 33, -25, -15)[i]
        reads[-1]["from"] = f"{source + offset * 2.7 / 48000:.9f}b"
        for lane, v in (
            (bias, (0.6 * (i + 1) - 0.27) / 3),
            (register, (f - 329.628) / 540),
            (lean, 1 if i == 2 else 0),
        ):
            lane.extend([(a, v), (b - 0.002, v)])
        shape = [(0, 0), (0.33, 0.11), (0.75, 0.28), (1.25, 0.55), (1.85, 0.85)]
        if reverse:
            shape = [(STEP - 0.07 - t, v) for t, v in reversed(shape)]
            shape.insert(0, (0, 1))
        balance.extend([(a + t, v) for t, v in shape] + [(b - 0.015, 0 if reverse else 1)])
    relay["ivory"] = {
        "auto": {
            k: flight_curve(v)
            for k, v in [("bias", bias), ("register", register), ("level", balance), ("lean", lean)]
        },
        "fx": [
            "width width=0",
            "filter kind=bp cutoff=329.63 q=9",
            "filter kind=bp cutoff=329.63 q=9",
            {"type": "rollscore", "dry": 0, "gestures": reads},
            {"type": "gain", "gain": ride("level", "0dB", 21)},
            {"type": "freqshift", "kind": "bode", "shift": ride("bias", 0, 3), "mix": 1},
            "freqshift kind=bode shift=-659.256 mix=.5",
            {"type": "freqshift", "kind": "bode", "shift": ride("register", 0, 540), "mix": 1},
        ],
        "gain": ride("lean", "-31dB", 5),
        "pan": ride("lean", -0.63, 1.28),
    }
    return relay


def wire_hz(k):
    step = {"G#3": -13, "A3": -12, "B3": -10, "C4": -9, "C#4": -8, "D#4": -6, "E4": -5, "F#4": -3}
    return 440 * 2 ** (step[k] / 12)


def pressure(notes, hand, carry=True):
    # Keep the fundamental and next mode at the hammer, not the released voice's gain.
    # A note held by the other finger also sets the bridge in motion.
    motion = {}
    out = []
    for at, keys, dur, vel in notes:
        now = at / (BPM / 60)
        key = keys.split(",")[hand]
        f = wire_hz(key)
        speed = 0.0
        energy = 0.0
        for k, (last, v, length) in motion.items():
            dt = now - last
            ring = v * math.exp(-dt * 1.24 - max(0, dt - length) * 1.12)
            if ring < 0.001:
                continue
            phase = math.tau * wire_hz(k) * dt
            if k == key:
                speed = ring * (math.cos(phase) + 0.38 * math.cos(phase * 2.003))
                energy += ring
            else:
                # Motion transferred through the bridge, strongest at a shared partial.
                cents = min(
                    abs(1200 * math.log2(f * m / (wire_hz(k) * n)))
                    for m in range(1, 5)
                    for n in range(1, 5)
                )
                energy += ring * (0.12 + 0.43 * math.exp(-cents / 38))
        rebound = min(1, energy * 6) if carry else 0.0
        incoming = vel - 0.98 * speed if carry else vel
        force = max(0.1, min(0.96, incoming * 0.91 + rebound * 0.65))
        out.append((at, key, dur, vel, force, rebound))
        for k in keys.split(","):
            motion[k] = (now, vel, dur / (BPM / 60))
    return out


def action(notes, hand, write, carry=True):
    # Hard contact drives the wire and opens the lid. On the rebound the key has
    # less travel. Ease the damper up again as the next hammer gets close.
    felt = []
    bite = []
    lift = []
    played = []
    for t, k, d, v, force, r in pressure(notes, hand, carry):
        played.append((t, k, d, v))
        felt.extend(
            [
                (t - 0.035, force),
                (t + 0.03, force),
                (t + 0.25, 0.28 * force),
                (t + d - 0.03, 0.18 * force),
            ]
        )
        bite.extend(
            [
                (t - 0.035, force),
                (t + 0.025, force),
                (t + 0.13, 0.34 * force),
                (t + d, 0.08 * force),
            ]
        )
        lift.extend(
            [
                (t - 0.035, 0.76 + 0.20 * r),
                (t + d - 0.12, 0.85 + 0.12 * r),
                (t + d + 0.04, 0.18 + 0.55 * r),
            ]
        )
    cloth = {
        "kind": "felt",
        "hardness": 0.51,
        "detune": 0.58,
        "mech": 0.86,
        "spread": 0.45,
        "lid": ride("felt", 0.29, 0.70),
        "pedal": ride("lift", 0, 1),
    }
    wire = {
        "kind": "dulcimer",
        "courses": 3,
        "strike_pos": 0.146,
        "hardness": 0.45,
        "detune": 1.85,
        "damper": 0.72,
        "mech": 0.39,
        "decay": 0.67,
    }
    patch = {
        "synth": {
            "layers": [
                {"type": "piano", "piano": cloth},
                {"type": "struck", "struck": wire, "level": ride("bite", "-19dB", 24)},
            ],
            "amp": "1ms 0 1 1050ms",
        }
    }
    return {
        "name": ("jack", "lever")[hand],
        "patch": patch,
        "score": write(played),
        "auto": {
            "felt": flight_curve(felt),
            "bite": flight_curve(bite),
            "lift": flight_curve(lift),
        },
        "pan": (-0.16, 0.19)[hand],
        "gain": "-11dB",
        "out": "spruce",
        "fx": [{"type": "filter", "kind": "lp", "cutoff": ride("felt", 1290, 2.48), "q": 0.64}],
    }


def bridge():
    return {
        "gain": "-1.4dB",
        "fx": [
            "hp cutoff=112",
            {
                "type": "sympathetic",
                "notes": "G#3 A3 B3 C4 C#4 D#4 E4 F#4",
                "tune_sounding": True,
                "mix": 0.059,
                "decay": "2.8s",
            },
            "soundboard kind=grand size=0.49 damp=0.41 air=0.47 wood=0.58 spread=0.72 mix=0.013",
            "lp cutoff=5800",
        ],
    }


def stairwell(notes):
    # Two walls, heard across the landing, then through the open stair.
    walls = {}
    for name, pan, lag, roof in [("plaster", -0.79, 10.7, 4900), ("lath", 0.87, 23.4, 3280)]:
        walls[name] = {
            "pan": pan,
            "fx": ["hp cutoff=185", f"lp cutoff={roof}", f"delay time={lag}ms feedback=0 mix=1"],
        }
    send = []
    openings = []
    for i, (t, _, d, _) in enumerate(notes):
        release = t + d
        end = i == len(notes) - 1 or notes[i + 1][0] - t > 4.1
        rise = 1 if end else 0.44 if notes[i + 1][1] == notes[i][1] else 0.18
        send.extend(
            [(t - 0.02, 0), (t + 0.08, rise), (release - 0.54, 0.84 * rise), (release + 0.19, 0)]
        )
        openings.extend(
            [
                (t - 0.03, 0.12),
                (t + 0.41, rise),
                (release + 0.07, rise),
                (release + 1.59, rise * 0.53),
            ]
        )
    walls["brass"] = {
        "auto": {"gap": flight_curve(openings)},
        "fx": [
            "hp cutoff=245",
            "lp cutoff=5600",
            {
                "type": "plate",
                "kind": "emt140",
                "drive": 0.42,
                "damp": ride("gap", 0.52, -0.29),
                "decay": ride("gap", 0.16, 0.23),
                "predelay": 0.044,
                "spread": 0.88,
                "mix": 1,
            },
            "hp cutoff=258",
            "lp cutoff=4750",
            {
                "type": "compressor",
                "key": "spruce",
                "threshold": "-37dB",
                "ratio": 5,
                "attack": "1.2ms",
                "release": "184ms",
            },
        ],
    }
    body = bridge()
    body["auto"] = {"throw": flight_curve(send)}
    body["sends"] = {"plaster": "-15dB", "lath": "-17dB", "brass": ride("throw", "-11dB", 13)}
    return {"spruce": body, **walls}


def back_patch():
    wood = {
        "kind": "upright",
        "body": 0.72,
        "bright": 0.79,
        "sustain": 0.78,
        "spread": 0.26,
        "slap": ride("snap", 0.21, 1),
        "bow": ride("hair", 0.08, 1),
        "bend": ride("slide", 0, 1),
    }
    return {
        "synth": {
            "amp": "a=8ms d=320ms s=.84 r=170ms",
            "layers": [
                {"type": "upright", "upright": wood, "level": ride("force", "-7dB", 12)},
                {
                    "wave": "sine",
                    "level": ride("core", "-1.5dB", 10),
                },
                {
                    "type": "modal",
                    "modes": "bar",
                    "semi": 12,
                    "decay": "65ms",
                    "strike": 0.3,
                    "bright": 0.16,
                    "level": ride("knock", "-20dB", 18),
                },
                {"type": "noise", "color": "brown", "level": ride("skin", "-33dB", 18)},
                {"wave": "sine", "ratio": 3.002, "level": ride("force", "-14dB", 13)},
                {"wave": "sine", "ratio": 2.0004, "level": ride("core", "-9dB", 8)},
            ],
        },
        "fx": ["gain gain=-1.51dB"],
    }


def pulls(rows, prior=None, reset=False):
    points = []
    after = 0
    old = None
    fret = 0
    load = 0
    for i, (a, n, d, v) in enumerate(rows):
        base = "E1" if pitch(n) < pitch("A1") else "A1"
        stop = pitch(n) - pitch(base)
        if reset or a - after > 3:
            old = None
            fret = stop
            load = 0
        travel = abs(fret - stop)
        same = old == base
        palm = load * math.exp(-(a - after) / 5) * (0.95 if same else 0.72)
        finger = (-1) ** i
        rise = 0.18 + 0.59 * palm - 0.012 * travel
        slide = math.copysign(min(0.14, 0.021 * travel), fret - stop) if travel else 0.019
        for dt, force, hair, bend, slap, wire, key, rub in [
            (-0.21, -0.39, 0, 0, 0, -0.2, -0.5, -0.65),
            (
                -0.07,
                rise,
                0.04,
                slide,
                0.19 + 0.63 * palm,
                0.11 + 0.23 * palm,
                0.16 + 0.31 * palm,
                0.14 + 0.06 * travel,
            ),
            (
                0.012,
                rise,
                0.04,
                slide,
                0.19 + 0.63 * palm,
                0.11 + 0.23 * palm,
                0.16 + 0.31 * palm,
                0.14 + 0.06 * travel,
            ),
            (0.066, rise * 0.9, 0.09, slide * 0.4, 0.15 + 0.22 * palm, 0.05, 0.01, 0.05),
            (0.152, 0.17, 0.08, 0.01 * finger, 0.02, -0.04, -0.36, -0.11),
            (0.34, 0.13, 0.12, 0.013 * finger, 0, -0.12, -0.73, -0.48),
            (0.69, 0.045, 0.23 + 0.1 * finger, -0.008 * finger, -0.1, -0.15, -0.73, -0.66),
            (0.92, -0.033, 0.24 - 0.1 * finger, 0.013 * finger, -0.12, -0.18, -0.73, -0.49),
            (d, -0.18, 0.07, -0.046, -0.16, -0.28, -0.68, -0.16),
            (d + 0.23, -0.36, 0, -0.1, -0.2, -0.46, -0.81, -0.22),
            (d + 0.55, -0.55, 0, 0, -0.21, -0.67, -0.85, -0.81),
        ]:
            # The next pull starts against tension left by the previous finger.
            # It takes the fingertip about 50 ms to seat and set its own weight.
            contact = min(1, max(0, (0.152 - dt) / 0.085)) if -0.07 <= dt else 0
            tension = (palm - 0.31) * contact if i else 0
            points.append(
                (
                    a + dt,
                    force + tension * 0.76,
                    hair,
                    bend,
                    slap,
                    wire + tension * 0.88,
                    key + tension * 0.56,
                    rub,
                )
            )
        after = a + d
        load = (
            (0.9 + 0.14 * (not stop) + 0.14 * palm + 0.09 * finger)
            * v
            * (0.05 if prior == i else 1)
        )
        old = base
        fret = stop
    return {
        name: flight_curve([(row[0], round(row[j], 7)) for row in points])
        for j, name in enumerate(("force", "hair", "slide", "snap", "core", "knock", "skin"), 1)
    }


def open_strings(tracks, rows, high=False):
    voices = {t["name"]: t for t in tracks}
    # Hand the six calls over, then give the next downbeat back to the sub.
    for name, g in [("floor", -120), ("wake", -4.5)]:
        t = voices[name]
        t["auto"]["foot"] = flight_curve(
            [(0, 0), (377.5, 0), (377.98, 1), (395.85, 1), (395.99, 0)]
        )
        t["fx"].append({"type": "gain", "gain": ride("foot", "0dB", g)})
    room = {
        "belly": {
            # The last pull is lighter against the raised damper.
            "auto": {
                "weight": flight_curve(
                    [
                        (0, 0),
                        (377.94, 0),
                        (378, 0.81),
                        (380, 0.81),
                        (381, 0.55),
                        (383, 0.55),
                        (384, 1),
                        (386, 1),
                        (387, 0.92),
                        (392, 0.92),
                        (393, 0),
                        (396, 0),
                    ]
                )
            },
            "gain": ride("weight", "0dB", 2.65),
            "fx": [
                "hp cutoff=29",
                "lp cutoff=3780",
                "filter kind=peak cutoff=244Hz q=1.32 gain=-2.9dB",
                "compressor threshold=-24dB ratio=1.75 attack=16ms release=89ms",
            ],
        }
    }
    sends = {"wall": "-2dB", "flag": "-3dB", "basin": "-4dB"}
    spill = []
    damp = []
    # Three periods in the length of one bass cycle. Retune the bank by changing
    # which damper is up. Give each wire its own pair of air and board modes.
    for i, (a, n, _, _) in enumerate(rows):
        target = 440 * 2 ** ((pitch(n) - 9) / 12) * (4 if high else 3)
        key = f"damper{i}"
        sends[key] = "0dB"
        arrival = a + STRIDE
        hush = a + (3.27 if i == 5 else 2.92)
        opened = flight_curve([(0, 0), (a - 0.033, 0), (a, 1), (a + 1.09, 1), (a + 1.26, 0)])
        shade = flight_curve(
            [
                (0, 0),
                (arrival - 0.09, 0),
                (arrival + 0.04, 0.93),
                (a + 1.8, 1),
                (hush - 0.24, 0.99 if i == 5 else 0.93),
                (hush, 0),
            ]
        )
        room[key] = {
            "auto": {"input": opened, "release": shade},
            "pan": (-1) ** i * (0.52 - 0.087 * i),
            "gain": ride("release", "-112dB", (91, 89, 87, 88, 87, 92)[i]),
            "fx": [
                {"type": "gain", "gain": ride("input", "-114dB", 114)},
                "width width=0",
                f"filter kind=bp cutoff={target:.6f}Hz q=8",
                {
                    "type": "sympathetic",
                    "notes": f"{target:.6f}hz {target * 1.0019:.6f}hz",
                    "tune_sounding": True,
                    "decay": "3.1s",
                    "mix": 1,
                },
                "hp cutoff=115",
                "soundboard kind=grand size=.44 wood=.62 damp=.53 air=.36 mix=.17",
                "compressor key=spruce threshold=-40dB ratio=6 attack=1ms release=76ms",
            ],
        }
        spill.extend(
            [
                (a - 0.05, 0),
                (a + 0.94, 0),
                (a + 1.25, 1 if i in (1, 3, 5) else 0.39),
                (a + 2.39, 0.83 if i in (1, 3, 5) else 0.23),
                (a + 2.92, 0),
            ]
        )
        damp.extend([(a - 0.05, 0), (a + 0.72, 0.14), (a + 2.1, 1 if i in (1, 3, 5) else 0.42)])
    for name, ms, pan, f in [("wall", 8.4, -0.71, 2310), ("flag", 23.5, 0.84, 3650)]:
        room[name] = {
            "pan": pan,
            "gain": "-10dB",
            "fx": [
                "hp cutoff=97",
                "width width=0",
                f"delay time={ms}ms feedback=.12 tone={f} mix=1",
            ],
        }
    room["basin"] = {
        "auto": {"pedal": flight_curve(spill), "breath": flight_curve(damp)},
        "gain": ride("pedal", "-19dB", 21),
        "fx": [
            "hp cutoff=117",
            {
                "type": "plate",
                "kind": "emt140",
                "spread": 0.91,
                "mix": 1,
                "decay": ride("breath", 0.15, 0.51),
                "damp": ride("breath", 0.77, -0.42),
            },
            "compressor key=belly threshold=-46dB ratio=7 attack=.9ms release=63ms",
        ],
    }
    tracks.append(
        {
            "name": "maple",
            "gain": voices["floor"]["gain"],
            "patch": back_patch(),
            "score": score(rows),
            "auto": pulls(rows),
            "out": "belly",
            "sends": sends,
        }
    )
    return room


# Six pulls, heard through a heavy door. First on the white notes,
# then on the other side of the landing, where the roots are sharp.
PULL = ("C3", "A2", "B2", "F2", "A2", "C3")
WIRE = ("C#3", "A2", "B2", "F#2", "A2", "C#3")
TAPS = (0, 2 / 3, 2, 5, 5 + 2 / 3, 7)
SPAN = FLIGHT // 3


def escape(parts, play):
    f = FLIGHT

    def clear(a, b, keep=""):
        for name, events in parts.items():
            if name not in keep.split():
                events[:] = [e for e in events if not a <= e[0] < b]

    # Keep the bass under the opening tape read. Take the wall away.
    parts["ribbon"].clear()
    clear(9, 15, "heel")
    clear(15, f)
    clear(f, 2 * f, "floor boot back heel clack wake choir swell")
    clear(2 * f, 2 * f + 9, "lift")
    clear(2 * f + 9, 3 * f, "clack rail spring")
    clear(3 * f, 4 * f, "left right back knock spring")
    clear(4 * f, 5 * f, "heel back dust lift")
    clear(5 * f, 6 * f, "knock dust left right spring")
    # Two hands. Let the first chord hang before the brass returns.
    clear(6 * f, 7 * f, "negative back")
    clear(7 * f, 8 * f, "negative floor left right")
    clear(8 * f, 9 * f, "floor back boot dust rail heel spring")
    clear(9 * f, 9 * f + SPAN, "floor lift boot edit stab")
    clear(9 * f + SPAN, 10 * f, "heel knock")
    # Throw the iron acceleration a flight ahead of the bass player.
    # End it with the shoes. Five unaccompanied breaths, then a hole.
    clear(9 * f + 27, 10 * f)
    parts["clack"][:] = [
        (a - 27 if 360 <= a < 378 else a, n, d, v) for a, n, d, v in parts["clack"]
    ]
    clear(10 * f, 10 * f + f / 2)
    clear(11 * f, 12 * f, "negative floor clack wake choir swell")
    clear(424, 432, "negative")
    # No downbeat on the kick. One pickup, then double the speed of the feet.
    clear(12 * f, 13 * f, "rail clack")
    clear(13 * f, 14 * f, "rail left right boot back dust floor lift heel stab spring")
    # Leave the hands on the last clap for the descent at 135.
    clear(15 * f, 15 * f + SPAN, "floor rail back heel")
    clear(15 * f + SPAN, 15 * f + f / 2, "rail back")

    # Catch the rail in five, without a floor under it. Keep the two
    # pickup tines and let the upper part return to finish the line.
    clear(580.5, 603)
    # Close the last two hammers with the rail. Lift the hand at
    # the next footfall instead of dragging it across that step.
    parts["negative"][:] = [
        (at, p, STEP if at == END - 5 * STEP else dur, v) for at, p, dur, v in parts["negative"]
    ]
    grit = [(0, 0)]
    hand = [(0, 0)]
    chips = []

    def tongue(t, n, d, v, force, lift=0):
        # Lean into the baffle, then let the air come through. The long
        # notes settle late; the little pickups come in from above.
        low = d > 1
        shape = f"{force * 0.42:.4f}>{force:.4f}>{force * 0.81:.4f}>{0.17 if low else 0.31}"
        scoop = "-0.61>-0.09>0.08>0>-0.32" if low else "0.22>0>-0.19"
        play("ribbon", t, n + f"^edge={shape}^scoop={scoop}", d, v)
        grit.extend([(t - 0.02, 0), (t + d * 0.24, force), (t + d * 0.9, 0.47 * force), (t + d, 0)])
        hand.extend([(t - 0.021, 0), (t + 0.14 * d, lift), (t + 0.91 * d, lift), (t + d, 0)])

    def line(t, pitches=PULL, rate=1, strength=0.86, answer=0, last=6):
        for j, n in enumerate(pitches[:last]):
            start = t + TAPS[j] * rate
            dur = (0.49, 0.73, 1.86, 0.38, 0.94, 1.57)[j] * rate
            v = (0.9, 0.57, 0.82, 0.94, 0.64, 0.83)[j]
            tongue(
                start,
                n,
                dur,
                v,
                strength * (1, 0.47, 0.83, 0.99, 0.64, 0.9)[j],
                answer if j in (2, 5) else 0,
            )

    def feet(t, pitches, rate=1, bass=False, miss=False):
        for j, off in enumerate(TAPS):
            if miss and j == 0:
                continue
            start = t + off * rate
            if j in (1, 4):
                play("back", start, "rs", 0.105, 0.78)
            else:
                play("boot", start, "k", 0.13, 0.91 if j in (0, 3) else 0.73)
            if bass:
                note = pitches[j][:-1] + str(int(pitches[j][-1]) - 1)
                play(
                    "floor",
                    start,
                    note,
                    (0.53, 0.62, 2.46, 0.42, 0.82, 2.18)[j] * rate,
                    0.76 if j % 3 == 0 else 0.57,
                )

    # Take two short slices of the held B. The last one on the
    # other side of each triplet runs back into the bite of the reed.
    def hiccup(t, steps):
        for j in range(steps):
            reverse = j % 3 == 2
            semi = (0, -2, -6, 0, 1, 5)[j % 6]
            rate = 2 ** (semi / 12)
            at = t + 9 + j / 3
            src = t + (3.31 if reverse else 2.18) + 0.11 * (j % 2)
            chips.append(
                {
                    "at": f"{at:.9f}b",
                    "from": f"{src:.9f}b",
                    "len": "0.24b",
                    "pitch": semi,
                    "speed": -rate if reverse else rate,
                    "level": 1.38 if reverse else 0.93,
                    "pan": (-1) ** j * (0.27 + 0.056 * j),
                    "fade": "6ms",
                }
            )

    line(15, strength=0.63)
    line(15 + SPAN, strength=1, answer=1)
    hiccup(15 + SPAN, 6)
    line(f + SPAN, answer=0.9)
    line(f + 2 * SPAN, PULL[3:] + PULL[:3], strength=0.74)
    line(2 * f, answer=0.65)
    line(3 * f, rate=2, strength=0.76, answer=0.93)
    line(3 * f + 2 * SPAN, last=3)
    # Hand the first half to the low drum and the second to the shoe.
    for j in range(3):
        t = 4 * f + j * SPAN
        # Keep the displaced handclap but replace the old rim doubles.
        parts["back"][:] = [e for e in parts["back"] if not t <= e[0] < t + SPAN or e[1] == "cp"]
        feet(t, PULL, bass=True)
        if j != 1:
            line(t, strength=0.96, answer=0.8)
            hiccup(t, 9 if j == 2 else 3)
    line(5 * f + SPAN, PULL[::-1], answer=1)
    line(6 * f + SPAN, rate=2, strength=0.53)
    line(7 * f, WIRE, strength=0.68, answer=0.8)
    line(7 * f + 2 * SPAN, WIRE, answer=1)
    for j in range(3):
        t = 8 * f + j * SPAN
        line(t, WIRE if j != 1 else WIRE[::-1], strength=1, answer=0.9)
        hiccup(t, 3 * (j + 1))
    line(9 * f + SPAN, WIRE, last=3)
    line(9 * f + 2 * SPAN, WIRE, last=2)
    # The intervals straighten before the upright comes in. Leave
    # that sixth pitch out. Let the bass give us the C sharp.
    for j, n in enumerate(WIRE[:-1]):
        tongue(10 * f + 3 * j, n, 1.85, 0.84, 0.88 - 0.09 * j)
    line(11 * f + SPAN, WIRE, strength=0.63, answer=0.77)
    start = 12 * f
    tongue(start - 0.5, "B2", 0.36, 0.91, 0.93)
    for j in range(6):
        at = start + j * SPAN / 2
        feet(at, WIRE, 0.5, True, miss=j == 0)
        if j in (0, 1, 4, 5):
            line(at, WIRE, 0.5, 1, 0.65)
    line(13 * f, WIRE, strength=0.98, answer=1)
    line(13 * f + SPAN, WIRE, rate=2, strength=0.91)
    line(15 * f, WIRE, strength=0.64, last=3)
    # Answer the last high G sharp before taking the tine's place.
    tongue(576 + STEP + 0.5, "G#3", 0.49, 0.63, 0.56)
    for i, n in enumerate(("G#3", "F#3", "E3", "B2", "C#3")):
        tongue(580.5 + i * STEP, n, 1.19 if i < 4 else 2.09, 0.82, 0.81 - i * 0.092)
    for i, n in enumerate(WIRE[:-1]):
        tongue(591.75 + i * STEP, n, 1.07, 0.73, 0.73 - i * 0.09, 0.86 if i == 4 else 0)
    return grit, hand, chips


def bari():
    def pressure(base, depth):
        return {"value": base, "mod": [{"src": "expr.edge", "amount": depth}]}

    return {
        "play": {"gate": 1},
        "synth": {
            "layers": [
                {
                    "type": "saxfamily",
                    "saxfamily": {
                        "kind": "baritone",
                        "bell": 0.87,
                        "reed": 0.68,
                        "spread": 0.14,
                        "bite": pressure(0.08, 0.88),
                        "growl": pressure(0.04, 0.62),
                        "air": pressure(0.69, -0.52),
                    },
                }
            ],
            "amp": "7ms 117ms .91 61ms",
            "pitch": {"value": 0, "mod": [{"src": "expr.scoop", "amount": 1}]},
        },
    }


def doors(track, air):
    grit, hand, chips = air
    track["auto"] = {"baffle": flight_curve(grit), "hand": flight_curve(hand)}
    track["sends"] = {
        "chute": "0dB",
        "grille": ride("baffle", "-17dB", 15),
        "concrete": ride("hand", "-62dB", 58),
    }
    # The close mic drives a small parallel speaker. Let the delayed
    # slap out at the ends of the calls. The steps get the dry feed.
    return {
        "grille": {
            "pan": -0.19,
            "sends": {"yard": "-16dB"},
            "fx": [
                "width width=0",
                "hp cutoff=330",
                "tape drive=.71 mix=1",
                "lp cutoff=3150",
                "compressor threshold=-28dB ratio=3 attack=6ms release=90ms",
            ],
        },
        "concrete": {
            "pan": 0.39,
            "sends": {"yard": "-6dB"},
            "fx": [
                "hp cutoff=220",
                "delay time=123.45679ms feedback=.23 tone=3600 mix=1",
                "compressor key=ribbon threshold=-34dB ratio=6 attack=2ms release=83ms",
            ],
        },
        "chute": {
            "sends": {"yard": "-9dB"},
            "fx": [
                "width width=0",
                {"type": "rollscore", "dry": 0, "gestures": chips},
                "hp cutoff=245",
                "lp cutoff=4900",
                "transient attack=2.6 sustain=-1.4",
            ],
        },
        "yard": {
            "fx": [
                "hp cutoff=314",
                "reverb kind=room decay=.84s predelay=17ms mix=1",
                "lp cutoff=4200",
            ]
        },
    }


def build_song():
    parts = defaultdict(list)
    arc = []
    absent = []

    def play(part, at, note, dur, vel):
        parts[part].append((round(at, 8), note, dur, vel))

    for section, (name, harmony, energy) in enumerate(FORM):
        low = name in ("tiles", "rail", "hole", "below")
        hot = name in ("skip", "double", "race")
        for half in range(2):
            start = (section * 2 + half) * FLIGHT
            # Sixteen steps end exactly at the next flight. There is one missing stair.
            missing = (section * 3 + half * 5 + 2) % 16
            for i in range(16):
                t = start + i * STEP
                direction = -1 if name in ("rail", "turn") else 1
                frame = EAST if section >= 4 or (section == 3 and half) else WEST
                pitch = frame[direction * i % len(frame)]
                if name == "below":
                    # After two pickup notes the last six measures are in the next track's five.
                    count = half * 16 + i
                    pitch = (
                        ("B4", "G#4")[count]
                        if count < 2
                        else ("G#4", "F#4", "E4", "B3", "C#4")[(count - 2) % 5]
                    )
                if name != "below" and i == missing:
                    absent.append(pitch)
                if name == "below" or i != missing:
                    length = 0.84 if low else 0.29
                    if t == 432:
                        length = 0.84
                    if 81 <= t < 99:
                        length = 1.63 if i in (4, 6, 9, 11) else 0.81
                    play("rail", t, pitch, length, 0.74 if i % 4 == 0 else 0.55)
                    if name not in ("hole", "below"):
                        play("knock", t, "B2" if i % 2 else "F#3", 0.16, 0.72)
                elif not low:
                    # A bassless flutter where the next step ought to be.
                    for n in range(3):
                        play("spring", t + (n + 1) / 6, frame[(i - n) % 6], 0.094, 0.64 - n * 0.09)
                if name == "below" and count >= 2 and (count - 2) % 5 == 0:
                    colour = "XABQAX"[(count - 2) // 5]
                    root, _, chord, _ = KEYS[colour]
                    play("bed", t, chord, STEP * 4.45, 0.40)
                    play("floor", t, root, STEP * 4.63, 0.47)
                    play("negative", t, "G#3,B3" if colour == "X" else KEYS[colour][3], 2.5, 0.50)
                if name == "below" and count < 22 and count % 5 in (2, 4):
                    play("boot", t, "k", 0.25, 0.54)
            if name == "below":
                continue
            # A pair of shoes still walking at 135. Thirty strides, sixteen rail notes
            # and nine fast bars all fit this flight. The two walkers part at the hole.
            if name in ("tiles", "skip", "double", "race", "turn"):
                for stride in range(30):
                    if name == "turn" and half and stride >= 15:
                        break
                    foot = start + stride * 6 / 5
                    if name != "tiles" or half or not stride % 2:
                        play("heel", foot, "F3" if stride % 3 else "C3", 0.26, 0.75)
                    if hot and stride % 5 not in (1, 4):
                        play("heel", foot + 0.6, "C4", 0.13, 0.58)
            for bar in range(9):
                t = start + bar * 4
                arc.append([f"{t}b", round(energy * (0.75 + 0.25 * (bar % 3) / 2), 4)])
                root, fifth, chord, dyad = KEYS[harmony[bar]]
                landing = bar == 8
                left = (section + half + bar) % 2
                row = EAST if section >= 4 or (section == 3 and half) else WEST
                # Switch the hands with each bar, not the panning.
                if name != "hole" or half:
                    gaps = (bar + 2 * half + section) % 6
                    for slot in range(12):
                        if (
                            slot % 6 == gaps
                            or (low and slot % 3)
                            or (not hot and slot in (2, 7, 10))
                        ):
                            continue
                        if landing and slot >= 6:
                            continue
                        pos = (slot + 3 * (bar % 2)) % 6
                        hand = "left" if (slot + left) % 2 else "right"
                        play(
                            hand,
                            t + slot / 3,
                            row[pos],
                            0.148 if hot else 0.225,
                            (0.81 if slot % 3 == 0 else 0.53) * (0.78 if low else 1),
                        )
                if landing:
                    # One beat cut into equal shards. Lengthen by one shard each time round.
                    shards = 3 + (section * 2 + half) % 5
                    for k in range(shards):
                        play("edit", t + 2 + k / shards, row[(5 - k) % 6], 0.081, 0.83 - 0.05 * k)
                    if name not in ("tiles", "hole"):
                        play("back", t + 3.75, "rs", 0.085, 0.73)
                    continue
                if low or name == "turn":
                    play("bed", t + 0.125, chord, 3.46, 0.44 if low else 0.59)
                if name in ("rail", "hole", "turn") or (name == "tiles" and bar < 4):
                    play("negative", t + 0.25, dyad, 2.14, 0.54)
                if name in ("run", "skip", "double", "race", "turn"):
                    for k in (2, 7, 10) if hot else (2, 8):
                        play("stab", t + k / 3, dyad if k != 7 else chord, 0.21, 0.64)
                if name in ("run", "rail", "double", "race", "turn"):
                    phrase = [
                        [(0.25, 1, 1.35), (2.25, 2, 1.54)],
                        [(0, 3, 0.77), (1, 4, 0.56), (2, 5, 1.74)],
                        [(0.5, 0, 0.82), (1.5, 2, 0.52), (2.25, 1, 1.46)],
                        [(0.25, 3, 0.92), (1.5, 4, 2.17)],
                    ][bar % 4]
                    for n, (off, idx, span) in enumerate(phrase):
                        if name == "run" and not half and n:
                            continue
                        pitch = row[idx]
                        if name == "turn" and half:
                            pitch = pitch[:-1] + str(int(pitch[-1]) - 1)
                        play("ribbon", t + off, pitch, span, 0.72 - 0.06 * n)
                if low:
                    if name != "hole" or half:
                        play("floor", t, root, 3.62, 0.47)
                else:
                    play("floor", t, root, 1.31, 0.79)
                    play("floor", t + 2, root, 1.55, 0.66)
                    play("lift", t + 1.45, fifth, 0.43, 0.69)
                    if hot:
                        play("lift", t + 3.66, root, 0.25, 0.70)
                if not low or (name == "tiles" and half):
                    for slot in KICKS[(bar + half) % 4]:
                        if not hot and slot in (2, 6, 10):
                            continue
                        nudge = 0.061 if slot in (4, 5, 8) and half else 0
                        play("boot", t + slot / 3 + nudge, "k", 0.192, 0.88 if not slot else 0.73)
                    clap = 1.91 if name == "race" else 2.083
                    play("back", t + clap, "cp", 0.145, 0.83)
                    if hot:
                        # Two dry shoe clicks just ahead of the clap, then a ghost snare.
                        for off in (1.25, 1.5):
                            play("back", t + off, "rs", 0.091, 0.68 if off == 1.25 else 0.56)
                        if bar % 2:
                            play("back", t + 3.52, "s", 0.12, 0.54)
                if hot:
                    # Three taps per beat on a sixteenth grid against the thirds. Open a gap
                    # on alternate sides of the backbeat; in Skip, leave the inner pair out.
                    for group in range(4):
                        taps = (0, 1, 3) if (group + bar) % 2 else (0, 2, 3)
                        if name == "skip" and group in (1, 2):
                            continue
                        for cell in taps:
                            idx = group * 4 + cell
                            if (idx + 16 * bar) % 9 == 0:
                                continue
                            play("dust", t + idx / 4, "C5", 0.092, 0.62 if cell == 0 else 0.42)
                elif name not in ("rail", "hole"):
                    for k in [1, 3, 5, 6, 7]:
                        # The left foot is late in Run, early in Turn. Harps keep strict thirds.
                        lean = -0.083 if name == "turn" else 0.093
                        shift = lean * (1 if half else 0.72) if k % 2 else 0
                        play("dust", t + k / 2 + shift, "C5", 0.136, 0.63 if k % 2 else 0.42)
    remember(parts, play)
    well = forecast(parts, absent)
    lost = procession(parts, absent)
    cellar = forecast(parts, absent, below=True)
    shoes_bus = shoes(parts)
    air = escape(parts, play)
    tracks = []

    def part(name, patch, gain, pan=0, send=None, fx=(), auto=None):
        lane = {
            "name": name,
            "patch": patch,
            "score": score(parts.pop(name)),
            "gain": f"{gain}dB",
            "pan": pan,
        }
        if send is not None:
            lane["sends"] = {"shaft": f"{send}dB"}
        if fx:
            lane["fx"] = list(fx)
        if auto:
            lane["auto"] = {auto: {"points": arc}}
        tracks.append(lane)

    part(
        "left",
        "radiolab-wireharp",
        -14,
        -0.41,
        -13,
        ["hp cutoff=280", "filter kind=peak cutoff=1470Hz q=1.1 gain=-6dB", "lp cutoff=3550"],
    )
    part("right", "folkharp-paraguayan", -12, 0.37, -14, ["hp cutoff=280", "lp cutoff=4200"])
    part("knock", {"extends": "tiv-indyer"}, -5, -0.075, -15, ["hp cutoff=120", "lp cutoff=2100"])
    part(
        "rail",
        head("a=3ms d=165ms s=0.91 r=172ms"),
        -4,
        0,
        fx=["hp cutoff=180", "lp cutoff=3900", "transient attack=-3 sustain=3"],
    )
    # One player steps forward as the band falls away, then retreats.
    mark = [
        [f"{at}b", v]
        for at, v in [
            (0, 0),
            (79, 0),
            (80, 1),
            (98, 1),
            (99, 0),
            (355, 0),
            (360, 0.45),
            (376, 0.45),
            (378, 0),
            (558, 0),
            (575, 1),
            (590, 0.3),
            (648, 0.3),
        ]
    ]
    tracks[-1]["auto"] = {"front": {"points": mark}}
    tracks[-1]["fx"].append(
        {"type": "gain", "gain": {"value": "0dB", "mod": [{"src": "auto.front", "amount": 6.5}]}}
    )
    tracks[-1]["sends"] = {"echo": "0dB", "lost": "0dB"}
    heel = {
        "synth": {
            "layers": [
                "sine",
                "sine ratio=1.82 level=-6dB",
                "sine ratio=3.11 level=-11dB",
                {"type": "noise", "color": "white", "level": 0.085},
            ],
            "amp": "a=1ms d=48ms s=0.09 r=55ms",
            "filters": ["hp cutoff=104", "lp cutoff=2300"],
        }
    }
    part("heel", heel, -5, 0.16, -17)
    part(
        "spring",
        "glassharp-glassmarimba",
        -5,
        0.22,
        -13,
        ["hp cutoff=440", "delay time=3/16 feedback=0.26 mix=0.26 ping_pong=true tone=3500"],
    )
    part(
        "edit",
        "dx-epiano",
        -2,
        -0.23,
        -12,
        [
            "hp cutoff=315",
            (
                "glitchbox kind=tensor activity=0.73 size=0.27 tone=0.62 "
                "pitch=0.61 spread=0.81 mix=0.36"
            ),
        ],
    )
    part("stab", "analog-juno", -9, 0.18, -16, ["hp cutoff=260", "lp cutoff=2640"])
    part("bed", "juno-pad", -10, -0.06, -13, ["hp cutoff=165", "lp cutoff=2250"])
    # From the rail and from the hole, let two hammers play the same dyads.
    # Keep the felt events intact for the electronic reflection at the turn.
    spans = [(6 * FLIGHT, 8 * FLIGHT), (11 * FLIGHT, 12 * FLIGHT)]
    touches = sorted(n for n in parts["negative"] if any(a <= n[0] < b for a, b in spans))
    part("negative", "piano-felt", -11, 0.12, -13, ["hp cutoff=155", "lp cutoff=2400"])
    strip = tracks[-1]
    strip["auto"] = {
        "cover": flight_curve(
            [(0, 0)] + [p for a, b in spans for p in [(a - 0.08, 0), (a, 1), (b, 1), (b + 0.08, 0)]]
        )
    }
    strip["fx"].append({"type": "gain", "gain": ride("cover", "0dB", -120)})
    part(
        "ribbon",
        bari(),
        -5,
        0.035,
        fx=["hp cutoff=72", "compressor threshold=-22dB ratio=2.2 attack=24ms release=81ms"],
    )
    return_paths = doors(tracks[-1], air)
    sub = {
        "synth": {
            "layers": ["sine", "sine ratio=2 level=-6.2dB", "sine ratio=3 level=-13dB"],
            "amp": "a=26ms d=510ms s=0.77 r=225ms",
            "filters": ["lp cutoff=195 q=0.68"],
        }
    }
    calls = sorted(row for row in parts["floor"] if 378 <= row[0] < 396)
    part(
        "floor",
        sub,
        -8,
        fx=[
            "hp cutoff=26",
            {"type": "pump", "on": "boot.k", "depth": "-3dB", "attack": "1ms", "release": "95ms"},
        ],
    )
    part("lift", "bbd-juno-bass", -4, fx=["hp cutoff=52", "lp cutoff=880"])
    part("boot", "909", -1)
    part("back", "909", 5.5, 0.08, -16, ["lp cutoff=5100"])
    tracks[-1]["sends"]["shoes"] = "0dB"
    noise = {
        "synth": {
            "layers": [{"type": "noise", "color": "white", "level": 0.5}],
            "amp": "a=1ms d=31ms s=0.17 r=38ms",
        }
    }
    part("dust", noise, -2.5, -0.09, -17, ["hp cutoff=3900", "lp cutoff=14300"])
    # Contact resets the clock. The two slow heads start 73 and 117 ms in.
    # The reverse head starts a gate length back, subject to the tape boundary.
    part(
        "clack",
        head("a=1ms d=17ms s=0.23 r=10ms"),
        3,
        -0.1,
        fx=["hp cutoff=520", "transient attack=3 sustain=-1"],
    )
    part(
        "wake",
        head("a=24ms d=260ms s=0.84 r=78ms", start="73ms", speed=0.092),
        0,
        -0.83,
        fx=["hp cutoff=120", "lp cutoff=3200"],
    )
    part(
        "choir",
        head("a=79ms d=200ms s=0.9 r=65ms", start="117ms", speed=0.057),
        2,
        0.83,
        fx=["hp cutoff=230", "lp cutoff=4200"],
    )
    part(
        "swell",
        head("a=12ms d=90ms s=1 r=51ms", start="65ms", reverse=True),
        -3,
        0,
        fx=["hp cutoff=170", "lp cutoff=3900"],
    )
    for lane in tracks[-3:]:
        lane["sends"] = {"stairs": "-5dB"}
        # Let the chord open with the click train; shorten the answer under the kick.
        lane["auto"] = {
            "bloom": {
                "points": [
                    [f"{at}b", v]
                    for at, v in [
                        (0, 0.25),
                        (81, 0),
                        (84.8, 1),
                        (85.25, 0),
                        (100, 0.25),
                        (350, 0.25),
                        (360, 0),
                        (376, 1),
                        (378, 0.48),
                        (397, 0.25),
                        (432, 0),
                        (440, 1),
                        (441, 0.1),
                        (520, 0.25),
                        (558, 1),
                        (566, 0),
                    ]
                ]
            }
        }
        lane["fx"].append(
            {"type": "gain", "gain": {"value": "-2dB", "mod": [{"src": "auto.bloom", "amount": 4}]}}
        )
    balance_steps(tracks)
    for voice in tracks:
        if voice["name"] == "floor":
            voice["auto"]["under"] = flight_curve(
                [(0, 0), (539.97, 0), (540, 1), (540.95, 1), (541.3, 0)]
            )
            voice["fx"].append({"type": "gain", "gain": ride("under", "0dB", -5)})
        if voice["name"] == "boot":
            voice["auto"]["feather"] = flight_curve(
                [(0, 0), (51.7, 0), (51.94, 1), (58.75, 1), (59, 0)]
            )
            voice["fx"].append(
                {
                    "type": "filter",
                    "kind": "peak",
                    "cutoff": 49,
                    "q": 1.1,
                    "gain": ride("feather", "0dB", -3.5),
                }
            )
    # Leave the opening F1 and first three pairs alone. Soften the top steps.
    well["auto"]["high"] = flight_curve([(0, 0), (9.04, 0), (9.3, 1), (62, 1), (63, 0)])
    well["fx"].append(
        {
            "type": "filter",
            "kind": "peak",
            "cutoff": 1380,
            "q": 1.6,
            "gain": ride("high", "0dB", -2.65),
        }
    )
    assert not parts
    tracks.extend(action(touches, i, score) for i in range(2))
    return {
        "meta": {
            "title": "One Stair Missing",
            "artist": "chirpers",
            "album": "The Rain Index",
            "track": 8,
            "year": 2026,
        },
        "about": "Six steps on a baritone sax. The feet learn to skip. The upright walks straight.",
        "tempo": BPM,
        "songs": {"stair": tine()},
        "event_stable": True,
        "tail": "3s",
        "ceiling": "-1.2dB",
        "buses": {
            **return_paths,
            **inlay(tracks, lost),
            **stairwell(touches),
            **open_strings(tracks, calls),
            "well": well,
            "cellar": cellar,
            "echo": live_chords(),
            "lost": lost,
            "shoes": shoes_bus,
            "shaft": {
                "auto": {"close": flight_curve([(0, 0), (646, 0), (648, 1)])},
                "fx": [
                    "hp cutoff=245",
                    "reverb kind=hall decay=2.1s mix=1 predelay=19ms",
                    {"type": "width", "mono_below": 0, "width": ride("close", 1, -0.88)},
                ],
            },
            "stairs": {
                "fx": [
                    "hp cutoff=330",
                    "delay time=1/16 feedback=0.29 mix=1 ping_pong=true tone=2600",
                    "tape drive=0.26",
                    "width width=1.38 mono_below=330",
                    {
                        "type": "pump",
                        "on": "rail",
                        "depth": "-12dB",
                        "attack": "1ms",
                        "release": "315ms",
                    },
                ]
            },
        },
        "tracks": tracks,
        "master": {
            "fx": [
                "hp cutoff=26",
                "filter kind=lowshelf cutoff=112Hz gain=1.8dB",
                "filter kind=peak cutoff=400Hz q=1.05 gain=-3.8dB",
                "filter kind=peak cutoff=1560Hz q=1.3 gain=-3.6dB",
                # The body spreads at the stairwell; keep sub and shoe clicks close.
                {
                    "type": "width",
                    "width": 1,
                    "mono_below": 115,
                    "bands": [[150, 0.6], [420, 1.18], [1700, 1.47], [5500, 0.88]],
                },
                "transient attack=2 sustain=-0.6",
                "gain gain=6.3dB",
                "limiter ceiling=-1.3dB release=58ms",
            ]
        },
    }


if __name__ == "__main__":
    default = Path(__file__).resolve().parents[3] / "songs/chirpers16-t8.yaml"
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else default
    out.write_text(json.dumps(build_song(), indent=2) + "\n")
