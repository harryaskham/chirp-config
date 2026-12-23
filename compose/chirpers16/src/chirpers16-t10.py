"""The Rain Index, 10. The Sky in Every Window — a word four minutes late."""

import json
import math
import sys
from collections import defaultdict
from pathlib import Path

BPM = 108
BAR = 6
SHEET = 5 * BAR
# Five-bar sheets, six drops against five rises. Each window sees the sky differently.
FORM = [
    ("lamp", "EEAXB", 0.22),
    ("lamp", "EAFXB", 0.35),
    ("stairs", "AXFBE", 0.45),
    ("stairs", "AFBGE", 0.59),
    ("cross", "DFGAB", 0.64),
    ("cross", "GDFBA", 0.70),
    ("street", "BAGDF", 0.78),
    ("street", "GABFA", 0.85),
    ("street", "DFGAB", 0.89),
    ("power", "BBGGA", 0.17),
    ("open", "EEAXB", 0.33),
    ("open", "AFBGA", 0.48),
    ("choir", "GDBFA", 0.60),
    ("choir", "GABFA", 0.76),
    ("sky", "DFGAB", 0.94),
    ("sky", "GDFBA", 0.96),
    ("sky", "BAGAD", 1.0),
    ("home", "GDBFA", 0.59),
    ("home", "DFGAB", 0.37),
    ("one", "GABDD", 0.18),
]
END = len(FORM) * SHEET
# Root, inner voice, chord and high dyad. Start on E under G# and F# from track 9.
HARMONY = {
    "E": ("E2", "B2", "G#3,B3,E4,F#4", "G#3,F#4"),
    "X": ("C#2", "G#2", "E3,G#3,B3,D#4", "G#3,B3"),
    "A": ("A1", "E3", "C#3,E3,B3,C#4", "B3,C#4"),
    "F": ("F#1", "C#3", "A2,E3,A3,C#4", "A3,C#4"),
    "G": ("G1", "D3", "B2,D3,A3,B3", "D4,B3"),
    "B": ("B1", "F#2", "D3,F#3,A3,C#4", "F#3,D4"),
    "D": ("D2", "A2", "F#3,A3,C#4,E4", "A3,E4"),
}
STACK = "A4,F#4,E4,C#4,B3"
RAIN = STACK.split(",")
FALL = (0, 0.75, 2, 3.5, 4.25)
EBB = (0, 0.75, 2.5, 3.25, 5)
# The new tune rises from B to C# over five bars. The last breath falls a sixth.
WINDOW = [
    [(0, "B4", 1.92), (2.25, "A4", 0.46), (3, "F#4", 2.65)],
    [(0.5, "E4", 0.84), (1.5, "F#4", 0.45), (2.25, "A4", 1.1), (3.75, "C#5", 2.11)],
    [(0, "B4", 3.36), (3.75, "F#4", 0.89), (5, "E4", 0.91)],
    [(0.25, "D4", 1.43), (2, "E4", 0.63), (3, "A4", 1.18), (4.5, "B4", 1.25)],
    [(0, "C#5", 1.29), (1.5, "B4", 0.57), (2.25, "A4", 0.66), (3.25, "C#4", 2.18)],
]


BLACKOUT = next(i for i, row in enumerate(FORM) if row[0] == "power") * SHEET
SKY = next(i for i, row in enumerate(FORM) if row[0] == "sky") * SHEET
FIRST = next(i for i, row in enumerate(FORM) if row[0] == "cross") * SHEET
# The two absent bars are played by the room. Bow three calls instead of five rows.
CALL = [
    [(0, "B3", 1.35), (2.25, "A3", 0.44), (3, "F#3", 1.73)],
    [],
    [(0.5, "E3", 0.69), (1.5, "F#3", 0.47), (2.25, "A3", 0.91), (3.75, "C#4", 0.9)],
    [],
    [(0, "C#4", 1.25), (1.5, "B3", 0.48), (2.25, "A3", 0.72), (3.25, "C#3", 1.67)],
]


def lane(points):
    return {"points": [[f"{t:g}b", value] for t, value in points]}


def ride(name, base, depth):
    return {"value": f"{base}dB", "mod": [{"src": f"auto.{name}", "amount": depth}]}


def gallery(beats, pitch, pan, grain):
    # The other side of the duet: no note events. The delayed bow excites the
    # opening chord's five sympathetic strings before a short plate.
    return {
        "pan": pan,
        "fx": [
            "hp cutoff=142",
            f"delay time={beats}b feedback=0 mix=1",
            f"pitch semitones={pitch} grain={grain}ms mix=1",
            {
                "type": "sympathetic",
                "notes": STACK,
                "decay": "1.2s",
                "tune_sounding": True,
                "mix": 0.12,
            },
            "lp cutoff=3500",
            "tape warmth=0.41 mix=0.36",
            "hp cutoff=118",
            "reverb kind=plate decay=1.45s mix=0.36 predelay=28ms",
            "duck by=cello depth=-6dB release=95ms attack=9ms",
        ],
    }


def score(events):
    out = []
    prev = 0
    for at, pitch, size, v in sorted(events):
        gap = round(at - prev, 8)
        if gap < 0 or at + size > END:
            raise ValueError((at, pitch, size, prev))
        if gap:
            out.append(f"R/{gap:.10g}b")
        key, marker, expr = pitch.partition("^")
        out.append(f"{key}/{size:.10g}b@{v:.3f}{marker}{expr}")
        prev = at + size
    if prev < END:
        out.append(f"R/{END - prev:.10g}b")
    return " ".join(out)


def panes(count):
    # Five and six swells to a bar with no envelopes on the beat.
    # Each half of a unison goes out of tune by half the pulse rate.
    # Fold it before panning so the pulse survives a mono speaker.
    heads = []
    for start in (BLACKOUT, SKY, SKY + SHEET):
        for row in (1, 3):
            t = start + row * BAR
            tune = (row == 1) == (count == 5)
            if not tune:
                # B3 from the first stroke. A3 from the second answer's bow.
                phrases = [(0, 6, 47, 0, 59)] if row == 1 else [(0, 6, 45, 14.25, 57)]
            elif row == 1:
                phrases = [
                    (0.5, 0.84, 52, 3, 54),
                    (1.5, 0.45, 54, 3, 54),
                    (2.25, 1.1, 57, 2.25, 57),
                    (3.75, 2.11, 61, 0, 59),
                ]
            else:
                phrases = [
                    (0.25, 1.43, 62, 15.75, 61),
                    (2, 0.63, 64, 12.5, 52),
                    (3, 1.18, 69, 14.25, 57),
                    (4.5, 1.25, 71, 15.75, 61),
                ]
            for at, length, key, off, midi in phrases:
                hz = 440 * 2 ** ((key - 69) / 12)
                source = 440 * 2 ** ((midi - 69) / 12)
                # Keep successive grains in phase. Use the positive
                # remainder: a negative speed also reverses the grain.
                speed = (hz % 50) / source
                pos = start + off + 0.12
                heads.append(
                    {
                        "at": f"{t + at:g}b",
                        "from": f"{pos:.9f}b",
                        "len": f"{length:g}b",
                        "speed": speed,
                        "pitch": key - midi,
                        "level": {
                            52: 1.25,
                            54: 2,
                            57: 1.4,
                            61: 1.85,
                            62: 3,
                            64: 0.81,
                            69: 1.48,
                            71: 2.9,
                        }[key]
                        * ({57: 1.15, 61: 0.85}.get(key, 1) if start >= SKY else 1)
                        if tune
                        else 1.39,
                        "fade": "45ms",
                    }
                )
    return {
        "pan": -0.76 if count == 5 else 0.76,
        "fx": [
            "width width=0",
            {"type": "rollscore", "dry": 0, "gestures": heads},
            {
                "type": "freqshift",
                "kind": "dual",
                "shift": count * BPM / (120 * BAR),
                "mix": 1,
                "spread": 0,
            },
            "width width=0",
            "hp cutoff=81",
            "lp cutoff=2400",
        ],
    }


def reverse_rain():
    # The glass harp's bright second partial is slightly sharp. Pull it
    # onto D5 from five directions. All the strikes land on the horn.
    drops = []
    for i, (off, note) in enumerate(zip(FALL, (69, 66, 64, 61, 59), strict=True)):
        speed = 2 ** ((74 - note - 12) / 12) / 1.01
        length = 0.53 / speed
        drops.append(
            {
                "at": f"{END - BAR - length:.9f}b",
                "from": f"{END - 2 * BAR + off + 0.53:g}b",
                "len": f"{length:.9f}b",
                "speed": -speed,
                "pitch": 12 * math.log2(speed),
                "pan": (i - 2) * 0.43,
                "level": 0.38 + i * 0.035,
                "fade": "6ms",
            }
        )
    return {
        "fx": [
            "width width=0",
            {"type": "rollscore", "dry": 0, "gestures": drops},
            "hp cutoff=360",
            "lp cutoff=1950",
        ]
    }


def takeoff(count):
    # Both clocks accelerate together. Choose the length so that
    # both land on beat four, after 22 groups of five and six.
    bps = BPM / 60
    end = SKY + 2 * SHEET + 3.5 * BAR
    first = count * bps / BAR
    last = 110 * count / 6
    slope = (last - first) / (22 * count)
    start = end - bps * math.log(last / first) / slope
    heads = []

    def flick(t, level):
        # The down-slope of the kick, from just after the initial click.
        heads.append(
            {
                "at": f"{t:.9f}b",
                "from": f"{end - 9.5 + 0.0108:.9f}b",
                "len": "4.4ms",
                "fade": "1.55ms",
                "pan": -0.56 if count == 5 else 0.56,
                "level": level,
            }
        )

    for i in range(22 * count):
        t = start + bps * math.log1p(i * slope / first) / slope
        # Leave a hole for the last bass note as the roll crosses it.
        distance = min(1, abs(t - end + 0.68) / 0.68)
        flick(t, (2.9 - 1.95 * i / (22 * count)) * (0.16 + 0.84 * distance**2))
    for off, hz, span in [(0, 110, 1.18), (1.5, 110 * 2 ** (2 / 12), 1.25)]:
        n = round(hz * count / 6 * span / bps)
        for j in range(n):
            flick(end + off + j * bps / (hz * count / 6), 1.5 * min(1, (n - j) / 11))
    return {
        "fx": [
            {"type": "rollscore", "dry": 0, "gestures": heads},
            "hp cutoff=60",
            "lp cutoff=720",
            "gain gain=-5.5dB" if count == 5 else "gain gain=-4dB",
        ]
    }


def reveal(voices):
    # First let the room and bass play without the kit. On the next
    # sheet swap clocks. Five plucks under six kicks.
    trade = SKY + 2 * SHEET + 3 * BAR
    for i in range(4):
        t = SKY + i // 2 * SHEET + (1 + 2 * (i % 2)) * BAR
        for name, events in voices.items():
            if name in ("rain", "ebb", "horizon", "coin") or (
                i >= 2 and name in ("window", "clap", "mist")
            ):
                continue
            events[:] = [e for e in events if not t <= e[0] < t + BAR]
        if i == 0:
            voices["floor"].append((t, "F#1", 5.96, 0.84))
            continue
        count = 6 if i == 1 else 5
        note = ("F#1", "A1", "D2", "B1")[i]
        for j in range(count):
            voices["floor"].append((t + j * BAR / count, note, 0.26, 0.68))
        if i >= 2:
            for j in range(6):
                voices["kick"].append((t + j, "k", 0.16, 0.81))
    # The bass takes row four, then gives the last two notes to the foot.
    for name in ("floor", "window", "kick", "under", "mist", "clap", "log", "prism"):
        voices[name][:] = [e for e in voices[name] if not trade <= e[0] < trade + BAR]
    for i, (off, n, gate) in enumerate(WINDOW[3]):
        if i < 2:
            voices["floor"].append((trade + off, n[:-1] + "2", gate, 0.63))
    return {"flight": takeoff(5), "lift": takeoff(6)}


def open_sky(by_name):
    # Keep two clocks running behind the glass: the pad's chorus and
    # the wire harp's tape cuts. Dip the players after those effects.
    levels = [(0, 0)]
    for base in (SKY, SKY + SHEET):
        for row in (1, 3):
            t = base + row * BAR
            levels.extend([(t - 0.22, 0), (t, 1), (t + BAR - 0.13, 1), (t + BAR, 0)])
    for name in ("rain", "ebb", "coin"):
        tr = by_name[name]
        tr.setdefault("auto", {})["veil"] = lane(levels)
        tr["fx"].append(
            {"type": "gain", "gain": ride("veil", 0, -80 if name in ("horizon", "coin") else -36)}
        )
    by_name["kick"].setdefault("sends", {}).update({"flight": "0dB", "lift": "0dB"})
    # One held F# plays both clocks. Line up its peaks with the two panes.
    floor = by_name["floor"]
    t = SKY + BAR
    ripple = [(0, 0), (t - 0.1, 0)]
    for i in range(241):
        phase = math.tau * i / 240
        ripple.append(
            (t + i / 40, (2 - math.cos(5 * phase - 0.82) - math.cos(6 * phase - 0.35)) / 4)
        )
    ripple.append((t + 6.12, 0))
    floor.setdefault("auto", {})["ripple"] = lane(ripple)
    floor["fx"].append({"type": "gain", "gain": ride("ripple", 0, -17)})
    mist = by_name["mist"]
    mist.setdefault("auto", {})["lift"] = lane(
        [(0, 0), (SKY - 1, 0), (SKY, 1), (SKY + 2 * SHEET, 1), (SKY + 2 * SHEET + 1, 0)]
    )
    mist["fx"].append(
        {"type": "filter", "kind": "highshelf", "cutoff": 10200, "gain": ride("lift", 0, 4.5)}
    )


def eaves(tracks):
    # Where the kick starts learning to sing: two Gs, each with a
    # reply from the horn that took the missing E at the crossing.
    start = SKY + 2 * SHEET + 2 * BAR
    drum = []
    horn = []
    for i, count in enumerate((5, 6)):
        t = start + i * BAR / 2
        # The fifth and sixth harmonics of the kick are roughly B and D.
        # Put the horn five then six cycles ahead inside three beats.
        hz = 440 * 2 ** (-38 / 12)
        for j in range(round(hz * 1.53)):
            drum.append(
                {
                    "at": f"{t + j * BPM / 60 / hz:.9f}b",
                    "from": f"{start - 1.75 + 0.0108:.9f}b",
                    "len": "4.4ms",
                    "fade": "1.55ms",
                    "level": min(1, (j + 1) / 4, (round(hz * 1.53) - j) / 8),
                }
            )
        base = 440 * 2 ** (-5 / 12)
        target = (hz + BPM / 60 / (BAR / 2)) * count
        horn.append(
            {
                "at": f"{t:g}b",
                "from": f"{start - 9.22 + (0.0028, 0.00235)[i]:.6f}b",
                "len": "2.85b",
                "speed": (target % 50) / base,
                "pitch": 12 * math.log2(target / base),
                "fade": "72ms",
                "level": 1,
            }
        )
    tracks["kick"].setdefault("sends", {})["eaves"] = "0dB"
    tracks["centre"].setdefault("sends", {})["blare"] = "0dB"
    out = lane([(0, 0), (start + 2.9, 0), (start + 3, 1)])
    mid = {"value": hz * 5, "mod": [{"src": "auto.out", "amount": math.log2(6 / 5)}]}
    for name in (
        "window",
        "coin",
        "prism",
        "lamp",
        "rain",
        "ebb",
        "log",
        "mist",
        "choir",
    ):
        tracks[name]["out"] = "shutter"
    curtain = lane(
        [
            (0, 0),
            (start - 0.12, 0),
            (start, 1),
            (start + 5.75, 1),
            (start + 6, 0),
            (start + 11.91, 0),
            (start + 12, 0.55),
            (start + 14, 0.55),
            (start + 17.25, 0),
        ]
    )
    for name in ("kick", "clap", "floor", "under"):
        tracks[name]["out"] = "balcony"
    reentry = lane(
        [
            (0, 0),
            (start - 0.09, 0),
            (start, 0.48),
            (start + 2.75, 0.48),
            (start + 3, 1),
            (start + 5.75, 1),
            (start + 6, 0),
            (start + 11.96, 0),
            (start + 12, 0.39),
            (start + 14.5, 0.39),
            (start + 17.5, 0),
        ]
    )
    return {
        "balcony": {"auto": {"reentry": reentry}, "gain": ride("reentry", 0, -9)},
        "shutter": {"auto": {"curtain": curtain}, "gain": ride("curtain", 0, -6)},
        "eaves": {
            "out": "porch",
            "sends": {"lintel": "0dB"},
            "fx": [{"type": "rollscore", "dry": 0, "gestures": drum}],
        },
        "porch": {"fx": ["hp cutoff=31", "lp cutoff=95", "gain gain=5dB"]},
        "lintel": {
            "auto": {"out": out},
            "pan": {"value": -0.25, "mod": [{"src": "auto.out", "amount": 0.50}]},
            "fx": [
                {"type": "filter", "kind": "bp", "cutoff": mid, "q": 25},
                {"type": "filter", "kind": "bp", "cutoff": mid, "q": 25},
                {"type": "gain", "gain": ride("out", -39.5, 6.9)},
            ],
        },
        "blare": {
            "auto": {"out": out},
            "pan": {"value": 0.25, "mod": [{"src": "auto.out", "amount": -0.50}]},
            "fx": [
                "width width=0",
                "filter kind=bp cutoff=329.63 q=8",
                {"type": "rollscore", "dry": 0, "gestures": horn},
                {"type": "gain", "gain": ride("out", -14.5, 1.4)},
            ],
        },
    }


def louvre(tracks):
    # Turn the opening stack into a harmonic series. A half-overlap
    # loop snaps its five keys to partials 18, 20, 24, 27 and 32.
    # Run up an octave, so 36 is the second partial of the low B.
    tracks["keys"]["sends"]["slats"] = "0dB"
    at = END - 3 * BAR
    start = at + BAR / 10
    span = BAR * 3 / 4
    reply = BAR * 2 / 3
    unit = 27.56
    hop = BPM / 60 / unit
    loop = []
    for j in range(math.ceil((span + reply) / hop)):
        loop.append(
            {
                "at": f"{start + j * hop:.9f}b",
                "from": f"{at + 0.10:.9f}b",
                "len": f"{2 * hop:.9f}b",
                "speed": 2,
                "pitch": 12,
                "fade": f"{hop:.9f}b",
            }
        )
    # Sweep one resonant band across the chord. Space the crossings
    # at 120 then 162. The piano's own second partial makes the sixth.
    lines = (18, 20, 24, 27, 32, 36)
    tilt = []
    boost = []
    for i, run in enumerate((lines[-2::-1], lines)):
        w = (reply if i else span) / len(run)
        for j, k in enumerate(run):
            t = start + i * span + j * w
            r = lines.index(k)
            before = math.log2((lines[r - 1] if r else 16) / 18)
            after = math.log2((lines[r + 1] if r + 1 < len(lines) else 41) / 18)
            mid = math.log2(k / 18)
            lo, hi = (before + mid) / 2, (after + mid) / 2
            left, right = (lo, hi) if i else (hi, lo)
            tilt.extend(
                [
                    (t, left),
                    (t + 0.40 * w, mid),
                    (t + 0.62 * w, mid),
                    (t + w - 0.001, right),
                ]
            )
            gain = {18: 0, 20: 2, 24: 2, 27: 3, 32: 3, 36: 16}[k] / 16
            boost.extend([(t + (0.31 if k == 36 else 0.22) * w, gain), (t + 0.77 * w, gain)])
    auto = {
        "sweep": lane(tilt),
        "cover": lane(boost),
        "out": lane([(0, 0), (start + span + reply - 0.26, 0), (start + span + reply - 0.03, 1)]),
        "arc": lane([(start, -1), (start + span, 1), (start + span + reply, -1)]),
    }
    band = {
        "type": "filter",
        "kind": "bp",
        "q": 24,
        "cutoff": {"value": unit * 18, "mod": [{"src": "auto.sweep", "amount": 1}]},
    }
    return {
        "slats": {
            "auto": auto,
            "gain": ride("out", 0, -120),
            "pan": {"value": 0, "mod": [{"src": "auto.arc", "amount": 0.6}]},
            "fx": [
                "width width=0",
                {"type": "rollscore", "dry": 0, "gestures": loop},
                band,
                band,
                {"type": "gain", "gain": ride("cover", -49, 16)},
            ],
        }
    }


def motor(name, base, amount):
    return {"value": base, "mod": [{"src": f"auto.{name}", "amount": amount}]}


def valve(turn, effort=1):
    # Inhale just before the meeting. Pressure recovers as the tongue
    # withdraws. The lips lag the jet; the hand cups the horn on release.
    across = (0, 1, 2, 3, 4, 4, 3, 2, 1, 0, 1, 2)[turn] / 4
    reach = 0.68 + 0.25 * across
    flip = 1 if turn % 2 == 0 else -1
    pressure = 0
    lift = 0
    aperture = 0.23
    old = 0
    path = []
    for i in range(161):
        beat = i / 100

        def step(x):
            return 0.5 + 0.5 * math.tanh(x)

        push = step((beat - 0.04) / 0.04) * (1 - step((beat - 1.10 - 0.03 * flip) / 0.086))
        accent = math.exp(-(((beat - 0.14 - 0.026 * flip) / 0.106) ** 2))
        # A soft second push travels later in each round of five calls.
        surge = math.exp(-(((beat - 0.51 - 0.39 * across) / 0.154) ** 2))
        flutter = math.sin(
            2 * math.pi * (beat * (2.71 + 0.35 * across) + 0.26 * beat**2) + turn * 1.83
        )
        swell = reach * (0.68 + 0.23 * accent + 0.19 * surge + 0.038 * flutter) * push
        if beat < 0.24:
            swell *= effort
        head = pressure
        pressure += 0.27 * (swell - pressure)
        lift += 0.067 * (pressure - lift)
        rate = pressure - head
        aperture += 0.094 * (0.08 + 0.9 * pressure - 0.42 * lift - aperture)
        turbulence = min(1, abs(rate) * 7.6 + push * 0.19 + accent * 0.18)
        tone = 0.225 + 0.51 * aperture + 0.29 * pressure + 0.026 * flutter * push
        bell = 0.22 + 0.51 * lift + 0.16 * surge - 0.12 * accent * flip
        air = 0.13 + 0.8 * turbulence
        # Relax the lip as the pressure falls; keep a memory of the last
        # few pulses. Separate this from the built-in vibrato and attack.
        old += 0.118 * (0.26 * rate + 0.06 * (pressure - lift) - old)
        pitch = old * 2.1 - 0.092 * (1 - push) + flip * 0.019 * surge
        gain = -8 * (1 - push) + 1.1 * surge - 1.2 * accent
        path.append((beat, tone, bell, air, pitch, gain, pressure))
    return path


def line(vals):
    return {"points": [[f"{t:.6f}b", round(v, 7)] for t, v in vals]}


def voice(track, hits, effort=1):
    tr = track
    # Fade back to v6 parameters between notes. The final two notes
    # keep the original tone, phrasing and sends.
    rows = [(0, 0.54, 0.56, 0.42, 0, 0, 0)]
    for j, at in hits:
        rows.append((at - 0.04, *rows[0][1:]))
        rows.extend((at + t, *v) for t, *v in valve(j, effort))
        rows.append((at + 1.76, *rows[0][1:]))
    for k, name in enumerate(("flare", "cup", "jet", "scoop", "tongue", "breath"), 1):
        tr.setdefault("auto", {})[name] = line([(r[0], r[k] - rows[0][k]) for r in rows])
    core = {
        "kind": "korough",
        "gboko": 0.44,
        "sustain": 0.68,
        "spread": 0.5,
        # Seed the control smoothers at the old attack, not zero.
        "tiv": motor("flare", 0.54, 1),
        "benue": motor("cup", 0.56, 1),
        "bite": motor("jet", 0.42, 1),
    }
    tr["patch"] = {
        "synth": {
            "pitch": motor("scoop", 0, 1),
            "layers": [{"type": "tiv", "tiv": core}],
            "amp": "a=8ms d=190ms s=0.80 r=180ms",
        },
        "fx": ["gain gain=-0.5dB"],
    }
    tr["fx"].append({"type": "gain", "gain": motor("tongue", "0dB", 1)})


def crossings():
    sheets = [FIRST + i * SHEET for i in range(5)] + [SKY - 2 * SHEET, SKY - SHEET]
    return list(enumerate(t + 2.5 for t in sheets))


def aperture(tracks):
    hits = crossings()
    tr = tracks["centre"]
    voice(tr, hits)
    bow = tracks["cello"]
    # Window's glow shares the original light curve. Pass the pressure
    # to the bow without also closing the lead's filter.
    move = bow["auto"]["pos"]["points"] = list(bow["auto"]["pos"]["points"])
    stops = {float(t[:-1]): v for t, v in move}
    doors = []
    throw = []
    fall = []
    under = []
    openings = []
    reflected = []
    for j, at in hits:
        # Rain comes forward one fifth of the way on each pass.
        width = (1, 2, 3, 4, 5, 4, 2)[j] / 5
        doors.extend(
            [
                (at - 0.24, 0),
                (at + 0.03, width * 0.62),
                (at + 0.59, width),
                (at + 1.33, width),
                (at + 1.5 + width * 0.9, 0),
            ]
        )
        throw.extend([(at - 0.13, 0), (at - 0.03, 1), (at + 1.84, 1), (at + 2, 0)])
        # The open end of the horn goes into the room at the second push.
        fall.extend(
            [
                (at - 0.02, 0.04),
                (at + 0.22, 0.37),
                (at + 0.51 + 0.39 * width, 0.91),
                (at + 1.25, 0.67),
                (at + 1.58, 0.12),
                (at + 2.5, 0.28),
            ]
        )
        openings.extend(
            [
                (at - 0.04, 0),
                (at + 0.24, 0.19),
                (at + 1.03, 0.42),
                (at + 1.43, 1),
                (at + 1.79, 0.75),
                (at + 3.32, 0),
            ]
        )
        if at < FIRST + 2 * SHEET or at > BLACKOUT:
            # A held cello note started one beat ahead of the lip.
            # Leave the v6 rail, lean towards the bridge with air pressure,
            # then let go slowly. Rejoin the old lane before the next bow.
            t = at - 2.5
            a, b = stops[t], stops[t + BAR]

            def prev(y, a=a, b=b):
                return a + (b - a) * y / BAR

            excursion = [(at - 0.32, prev(2.18)), (at - 0.047, 0.345)]
            lag = 0
            for dt, *_, pressure in valve(j):
                lag += 0.092 * (pressure - lag)
                excursion.append((at + dt, 0.343 - 0.31 * lag))
            excursion.extend([(at + 1.92, 0.38), (at + 2.16, prev(4.66))])
            move.extend(line(excursion)["points"])
            under.extend(
                [
                    (at - 0.11, 0),
                    (at + 0.08, 0.4),
                    (at + 1.11, 0.82),
                    (at + 1.39, 1),
                    (at + 2.03, 0),
                ]
            )
        # Read across the valve opening in contrary motion. Count five
        # fragments down to the left and six up to the right in two beats.
        for sign, notes in [(-1, (7, 2, 0, -3, -5)), (1, (-5, -3, 0, 2, 7, 9))]:
            step = 2 / len(notes)
            for k, n in enumerate(notes):
                f = k / (len(notes) - 1)
                # Keep the reverse head inside the sounding part. Adjacent
                # 20 ms grains meet a whole number of E4 cycles apart.
                loc = 0.07 + 0.72 * f if sign == 1 else 1.03 - 0.65 * f
                target = 2 ** (n / 12)
                base = 440 * 2 ** (-5 / 12)
                turns = round((target - 0.56) * base / 50)
                speed = sign * (target - 50 * turns / base)
                reflected.append(
                    {
                        "at": f"{at + 1.28 + k * step:.8f}b",
                        "from": f"{at + loc:.8f}b",
                        "len": f"{step * 0.91:.8f}b",
                        "fade": f"{step * 0.32:.8f}b",
                        "pitch": n,
                        "speed": speed,
                        "level": (0.43 + 0.56 * width) * (0.92 - 0.31 * f),
                        "pan": sign * (0.14 + 0.78 * f),
                    }
                )
    move.sort(key=lambda p: float(p[0][:-1]))
    for name, sign in [("rain", -1), ("ebb", 1)]:
        bell = tracks[name]
        bell["auto"]["door"] = line(doors)
        bell["pan"] = motor("door", bell["pan"], 0.41 * sign)
        bell["fx"].append(
            {
                "type": "filter",
                "kind": "peak",
                "cutoff": 1220,
                "q": 0.84,
                "gain": ride("door", 0, -10),
            }
        )
    tr["auto"]["send"] = line(throw)
    tr["sends"]["atrium"] = ride("send", -10, -48)
    for name in ("stone", "sill", "rainbow", "lint"):
        tr["sends"][name] = ride("send", -120, 120)
    bow["auto"]["pass"] = line(under)
    bow["sends"]["lint"] = ride("pass", -65, 63)
    tr["sends"]["lint"]["mod"].append({"src": "auto.breath", "amount": 3.4})
    return {
        "stone": {
            "gain": "-12dB",
            "pan": -0.78,
            "fx": ["hp cutoff=270", "delay time=12.5ms feedback=0.09 mix=1 tone=2200"],
        },
        "sill": {
            "gain": "-14dB",
            "pan": 0.86,
            "fx": ["hp cutoff=370", "delay time=23.4ms feedback=0.07 mix=1 tone=1460"],
        },
        "rainbow": {
            "gain": "-8dB",
            "fx": [
                "width width=0",
                {"type": "rollscore", "dry": 0, "gestures": reflected},
                "hp cutoff=240",
                "lp cutoff=3400",
            ],
        },
        "lint": {
            "auto": {"fall": line(fall), "gap": line(openings)},
            "gain": ride("gap", -15, 15),
            "fx": [
                "hp cutoff=233",
                "lp cutoff=4100",
                {
                    "type": "plate",
                    "kind": "emt140",
                    "decay": motor("fall", 0.17, 0.28),
                    "damp": motor("fall", 0.57, -0.38),
                    "mix": 1,
                    "spread": 0.94,
                },
                "hp cutoff=226",
                "lp cutoff=3500",
                "compressor key=centre threshold=-33dB ratio=5 attack=3ms release=180ms",
            ],
        },
    }


# One line, a long wait for its last word. Two tape heads learn to
# sing the first bar of Window back before the band can.
ASK = ("l-iy1-v", "ah0", "l-ay1-t")
DARK = ("w-eh1-n", "ih1-t-s", "d-aa1-r-k")
GONE = ("w-eh1-n", "ay1", "g-ow1")
HOME = ("t-ey1-k", "m-iy0", "hh-ow1-m")
TUNE = ("B3", "A3", "F#3")


def leave(voices):
    def expose(t, bars, keep=""):
        for name, events in voices.items():
            if name not in keep.split():
                events[:] = [e for e in events if not t <= e[0] < t + bars * BAR]

    # Calls, answers and whole bars of air. Give the chorus to a
    # different part of the band each time. Save the tutti for D.
    street = FIRST + 2 * SHEET
    home = SKY + 3 * SHEET
    expose(BAR, 1, "lamp")
    expose(2 * BAR, 3)
    expose(SHEET, 5, "keys floor lamp")
    expose(2 * SHEET, 5, "rain floor log clap")
    expose(3 * SHEET, 5, "coin under clap mist window")
    expose(FIRST, 5, "centre rain ebb cello floor")
    expose(FIRST + SHEET, 5, "centre rain ebb cello keys prism kick floor")
    expose(street, 5, "centre log mist under")
    expose(street + SHEET, 5, "centre coin prism clap log floor under")
    expose(street + 2 * SHEET, 2, "centre ebb rain")
    expose(street + 2 * SHEET + 2 * BAR, 2, "floor clap")
    expose(BLACKOUT - BAR, 6)
    expose(BLACKOUT + SHEET, 5, "choir")
    expose(BLACKOUT + 2 * SHEET, 5, "choir floor keys lamp")
    expose(SKY - 2 * SHEET, 5, "cello rain ebb centre kick floor")
    expose(SKY - SHEET, 4, "cello centre mist prism coin clap")
    expose(SKY - BAR, 1)
    expose(SKY, 5, "cello kick floor rain ebb under centre")
    expose(SKY + SHEET, 5, "cello window clap mist kick floor centre log")
    expose(home, 2)
    expose(home + 2 * BAR, 3, "keys rain ebb floor")
    expose(home + SHEET, 2, "keys centre")
    expose(home + SHEET + 2 * BAR, 3)
    voices["horizon"].clear()
    # The drums borrow the syllables. Lose the downbeat between lines.
    for j in range(10):
        t = street + j * BAR
        root, inner, *_ = HARMONY[FORM[t // SHEET][1][j % 5]]
        for i, (off, _, _) in enumerate(CALL[0]):
            if j in (0, 4, 9) and i != 2:
                continue
            voices["kick"].append((t + off, "k", 0.16, (0.91, 0.63, 0.99)[i]))
            if j < 5:
                voices["floor"].append(
                    (t + off, inner if i == 1 else root, (1.53, 0.48, 2.58)[i], 0.72)
                )

    shutter = []
    left = []
    right = []

    def syllable(at, ph, p, length, vel, push, tail=0.17):
        lean = f"{push * 0.36:.3f}>{push:.3f}>{tail:.3f}"
        bend = "-0.41>0.04>0>-0.33" if length > 1 else "-0.22>0.04>0"
        note = f"{p}^ph={ph}^lean={lean}^scoop={bend}"
        voices["horizon"].append((at, note, length, vel))

    def sing(t, words=ASK, notes=TUNE, effort=0.85, scale=1, send=0.65):
        for k, (ph, n, (off, _, _)) in enumerate(zip(words, notes, CALL[0], strict=True)):
            dur = (1.88, 0.55, 2.53)[k] * scale
            syllable(
                t + off * scale,
                ph,
                n,
                dur,
                (0.82, 0.67, 0.92)[k],
                effort * (1, 0.71, 0.95)[k],
                0.4 if k == 0 else 0.16,
            )
        a = t + 3 * scale
        shutter.extend(
            [
                (a - 0.21, 0),
                (a + 0.28 * scale, send),
                (a + 2.26 * scale, send),
                (a + 2.66 * scale, 0),
            ]
        )
        return a

    def fans(src, at, runs, wide=1):
        # Left: B A F# E C#. Right: C# E F# A B C#. Swap the
        # direction of travel through the diphthong every bar.
        for side, line, notes in ((-1, left, (5, 3, 0, -2, -5)), (1, right, (-5, -2, 0, 3, 5, 7))):
            for j in range(runs):
                step = BAR / len(notes)
                # Step further apart as the crowd takes over. Throw the
                # clipped middle bar wide, then walk back in for the voice.
                near, far = (
                    ((0.57, 0.96) if j == 1 else (0.42, 0.86)) if at == BLACKOUT else (0.32, 0.80)
                )
                for i, n in enumerate(notes):
                    start = at + j * BAR + i * step
                    backward = (j + int(side > 0)) % 2
                    dur = step * (0.71 if not j % 2 else 0.49)
                    line.append(
                        {
                            "at": f"{start:.8f}b",
                            "from": f"{src + (1.88 if backward else 0.31):.8f}b",
                            "len": f"{dur:.8f}b",
                            "speed": (-1 if backward else 1) * 2 ** (n / 12),
                            "pitch": n,
                            "level": (0.89 if backward else 0.65) * (1 if i == 0 else 0.78),
                            "pan": side * wide * (near + (far - near) * (i / (len(notes) - 1))),
                            "fade": "26ms",
                        }
                    )

    sing(2 * BAR, effort=0.68, send=0)
    src = sing(4 * BAR, effort=0.97)
    fans(src, SHEET, 1, 0.6)
    sing(SHEET + 2 * BAR, DARK, ("A3", "F#3", "E3"))
    sing(SHEET + 4 * BAR, GONE, ("E3", "F#3", "A3"))
    sing(2 * SHEET + BAR)
    sing(2 * SHEET + 3 * BAR, DARK, ("C#4", "B3", "A3"))
    sing(FIRST + 2 * BAR, scale=2)
    sing(FIRST + SHEET + 2 * BAR, HOME, ("E3", "F#3", "B3"), scale=2)
    for i in (0, 2, 4, 6, 8):
        if i == 4:
            src = sing(street + i * BAR, effort=1)
            fans(src, street + (i + 1) * BAR, 1)
        elif i % 4 == 0:
            sing(street + i * BAR)
        else:
            sing(street + i * BAR, GONE, ("A3", "B3", "C#4"))
    sing(BLACKOUT - 3 * BAR, DARK, ("C#4", "A3", "F#3"), effort=0.55)
    src = sing(BLACKOUT - BAR, effort=0.59, send=0)
    fans(src, BLACKOUT, 3)
    sing(BLACKOUT + 3 * BAR, DARK, ("A3", "F#3", "E3"), effort=0.47, send=0)
    sing(BLACKOUT + 2 * SHEET, HOME, ("E3", "F#3", "A3"), scale=2, effort=0.55)
    sing(BLACKOUT + 2 * SHEET + 3 * BAR, scale=2, effort=0.63)
    sing(SKY - 2 * SHEET + 2 * BAR, effort=0.84)
    sing(SKY - SHEET + BAR, GONE, ("C#4", "B3", "A3"))
    src = sing(SKY - 3 * BAR, effort=0.97)
    fans(src, SKY - 2 * BAR, 1)
    for i in (1, 3, 6, 8):
        if i in (1, 6):
            sing(SKY + i * BAR, effort=0.96)
        else:
            sing(SKY + i * BAR, HOME, ("E3", "F#3", "A3"))
    sing(SKY + 2 * SHEET, effort=1)
    # The word held back for four minutes. Take the octave under Window.
    for i, (off, _, length) in enumerate(WINDOW[-1]):
        ph = (*ASK, "aa1-n")[i]
        pitch = ("C#4", "B3", "A3", "D4")[i]
        syllable(home - BAR + off, ph, pitch, length if i != 3 else BAR + 1.95, 0.94, 0.96)
    # Once the word comes out, take the band away. Answer from its
    # middle vowel with Rain in the original rhythm, not with the bells.
    for i, (off, pitch) in enumerate(zip(FALL, (7, 4, 2, -1, -3), strict=True)):
        reverse = i % 2
        (right if reverse else left).append(
            {
                "at": f"{home + BAR + off:g}b",
                "from": f"{home + (2.35 if reverse else 0.42):g}b",
                "len": f"{(0.56, 0.91, 1.27, 0.54, 1.58)[i]}b",
                "pitch": pitch,
                "speed": (-1 if reverse else 1) * 2 ** (pitch / 12),
                "pan": (0.52 if reverse else -0.52) * (1 - i / 5),
                "level": 1.14 if reverse else 0.83,
                "fade": "41ms",
            }
        )
    sing(home + 2 * BAR, HOME, ("E3", "F#3", "A3"), effort=0.69)
    sing(home + SHEET + 2 * BAR, effort=0.58, send=0)
    syllable(home + SHEET + 3 * BAR, "aa1-n", "D3", BAR + 0.76, 0.75, 0.54)
    return shutter, left, right


def throat():
    def hand(base, amount):
        return {"value": base, "mod": [{"src": "expr.lean", "amount": amount}]}

    return {
        "play": {"gate": 1, "mono": True, "glide": "62ms", "glide_smooth": True},
        "synth": {
            "amp": "13ms 0s 1 110ms",
            "layers": [
                {
                    "type": "voice",
                    "tract": 1.09,
                    "ring": 0.29,
                    "join": True,
                    "inhale": 0.42,
                    "even": 1,
                    "vary": 0.29,
                    "effort_tilt": 1,
                    "diction": 3,
                    "effort": hand(0.14, 0.69),
                    "breath": hand(0.48, -0.42),
                    "speech": hand(0.68, -0.58),
                    "pulse_vary": 0.55,
                    "pulse_rate": 4.67,
                    "ph_early": 0.51,
                    "ph_soft": 0.27,
                    "consonant_level": 0.89,
                    "formant_tune": 0.25,
                }
            ],
            "lfo": {
                "sway": {
                    "wave": "sine",
                    "rate": "4.71hz",
                    "delay": "283ms",
                    "fade": "425ms",
                    "wander": 0.49,
                    "retrig": True,
                }
            },
            "pitch": {
                "value": 0,
                "mod": [{"src": "expr.scoop", "amount": 1}, {"src": "lfo.sway", "amount": 0.18}],
            },
        },
    }


def windows(track, air):
    shutter, left, right = air
    track["auto"]["shutter"] = lane(shutter)
    # Ride up into the band, then start backing away from the mic
    # on the turn to D. Leave dynamics within the words to the singer.
    home = SKY + 3 * SHEET
    track["auto"]["crowd"] = lane(
        [
            (0, 0),
            (SHEET, 0),
            (2 * SHEET, 0.55),
            (3 * SHEET, 0),
            (FIRST, 0.64),
            (FIRST + 2 * SHEET, 0.87),
            (BLACKOUT - 2 * BAR, 0.59),
            (BLACKOUT - BAR, 0),
            (BLACKOUT + 2 * SHEET, 0),
            (SKY - 2 * SHEET, 0.68),
            (SKY, 0.83),
            (home - BAR, 1),
            (home - 0.2, 1),
            (home + 1, 0),
            (home + 2 * BAR, 0.51),
            (home + SHEET, 0),
        ]
    )
    track["gain"] = ride("crowd", -6, 4.5)
    track["sends"] = {
        "landing": ride("shutter", -56, 48),
        "inward": "0dB",
        "outward": "0dB",
        "plaster": "-17dB",
    }

    def head(gestures):
        return {
            "gain": "-1dB",
            "sends": {"plaster": "-12dB"},
            "fx": [
                "width width=0",
                {"type": "rollscore", "dry": 0, "gestures": gestures},
                "hp cutoff=154",
                "tape warmth=.62 mix=.74",
                "lp cutoff=4650",
            ],
        }

    return {
        "inward": head(left),
        "outward": head(right),
        "landing": {
            "pan": -0.28,
            "sends": {"plaster": "-9dB"},
            "fx": [
                "hp cutoff=224",
                "delay time=3/16 mix=1 feedback=.32 tone=3400 ping_pong=true",
                "compressor key=horizon threshold=-32dB ratio=3 attack=3ms release=115ms",
            ],
        },
        "plaster": {
            "fx": [
                "hp cutoff=245",
                "plate kind=emt240 decay=.43 damp=.44 drive=.56 predelay=.067 spread=.94 mix=1",
                "lp cutoff=4800",
                "compressor key=horizon threshold=-38dB ratio=5 attack=3ms release=217ms",
            ]
        },
    }


def build_song():
    voices = defaultdict(list)
    light = []

    def play(name, at, note, gate, vel):
        voices[name].append((round(at, 8), note, gate, vel))

    def call(t, bar, level):
        for i, (off, note, gate) in enumerate(CALL[bar]):
            play("cello", t + off, note, gate, level * (0.83 if i else 1.0))

    # The uncut tune now takes ten bars in the choir. Its final low C# arrives
    # while the bells are still climbing. 108 becomes 54 against the mbira's 72.
    for bar, row in enumerate(WINDOW):
        for off, note, gate in row:
            at = BLACKOUT + SHEET + 2 * (bar * BAR + off)
            play("choir", at, note, gate * 1.68, 0.57)

    for n, (scene, changes, force) in enumerate(FORM):
        base = n * SHEET
        bright = scene in ("street", "sky")
        drum = bright or scene in ("stairs", "cross", "choir")
        meeting = scene in ("cross", "street", "choir", "sky", "home")
        # The two arcs cross at 2.5. Hand both E4s to the same player in the centre.
        if meeting:
            play("centre", base + 2.5, "E4", 1.28, 0.78)
        if meeting or scene == "stairs":
            for row in range(6):
                for i, offset in enumerate(FALL):
                    if (meeting and row == 0 and i == 2) or (scene == "stairs" and row % 2):
                        continue
                    t = base + 0.5 + row * 5 + offset
                    play("rain", t, RAIN[i], 0.196 if bright else 0.236, 0.78 if not i else 0.60)
        if meeting or scene == "open":
            for row in range(5):
                for i, offset in enumerate(EBB):
                    if meeting and row == 0 and i == 2:
                        continue
                    t = base + row * BAR + offset
                    play(
                        "ebb",
                        t,
                        RAIN[4 - i],
                        0.45 if not bright else 0.28,
                        0.72 if i == 4 else 0.57,
                    )
        # Eleven-step Coin counted on a contact mic, speeding into a six-stroke cut.
        if scene in ("stairs", "street", "sky"):
            for tick in range(110):
                phase = tick % 11
                if phase in (0, 3, 6, 8):
                    note = {0: "E5", 3: "C#5", 6: "B4", 8: "A4"}[phase]
                    play("coin", base + tick / 4, note, 0.116, 0.63 if not phase else 0.46)
            for i in range(6):
                play(
                    "coin",
                    base + 28 + i * (13 - i) / 64,
                    "B4" if i % 2 else "C#5",
                    0.058,
                    0.73 - 0.055 * i,
                )
        # The slow steps turn into the dots of a larger compound metre.
        if scene not in ("power", "one"):
            for step in range(20):
                k = base + step * 1.5
                if scene == "lamp" or scene == "open" or bright or scene == "home":
                    play("lamp", k, "E4" if step % 2 else "B3", 0.26, 0.49 if step % 4 else 0.74)
        if drum:
            # Seven sixteenths on a log, moving around the six-beat phrase.
            for tick in range(0, 120, 7):
                play(
                    "log",
                    base + tick / 4,
                    "A2" if tick % 3 else "D3",
                    0.19,
                    0.63 if tick % 2 else 0.82,
                )
        for bar, key in enumerate(changes):
            t = base + bar * BAR
            root, cello, chord, pair = HARMONY[key]
            light.append([f"{t}b", round(force * (0.86 + 0.035 * bar), 5)])
            first = n == 0 and bar == 0
            # Peel the keys off the opening track's last stack, far enough apart to count.
            if scene == "one":
                if bar == 0:
                    play("keys", t, chord, 3.42, 0.51)
                    play("choir", t, pair, 4.58, 0.46)
                if bar == 1:
                    play("cello", t, "E3", 4.3, 0.53)
                    play("window", t + 1.5, "B4", 2.28, 0.53)
                if bar == 2:
                    play("keys", t, STACK, 4.57, 0.48)
                if bar == 3:
                    for i, offset in enumerate(FALL):
                        play("rain", t + offset, RAIN[i], 0.51, 0.75 - i * 0.05)
                if bar == 4:
                    play("keys", t, "F#3,A3,E4", 3.0, 0.43)
                    play("centre", t - 1, "C#4", 0.86, 0.49)
                    play("centre", t, "D4", 4.13, 0.55)
                play("floor", t, root, 3.6 if bar < 4 else 3.25, 0.47 if bar < 4 else 0.38)
                continue
            if scene == "power":
                call(t, bar, 0.93)
                continue
            if scene == "sky" and n != 16:
                call(t, bar, 0.82)
            if first:
                play("keys", t, "G#3,F#4", 3.9, 0.5)
                play("window", t, "E4", 3.5, 0.60)
            elif scene in ("lamp", "open", "home"):
                play("keys", t + 0.125, chord, 3.54, 0.51)
            if scene in ("cross", "street", "choir", "sky"):
                for off in [0.75, 2.25, 4.75] if bright else [1.5, 4.5]:
                    play("prism", t + off, pair, 0.38, 0.68 if bright else 0.52)
            if scene in ("lamp", "stairs", "cross", "open", "choir", "sky", "home") and not first:
                play("horizon", t + 0.25, chord, 4.82, 0.42 if not bright else 0.54)
            if scene in ("choir", "sky") or n in (1, 17):
                play("choir", t + 0.75, pair, 4.84, 0.48 + 0.12 * force)
            if scene in ("lamp", "cross", "choir", "home"):
                play("cello", t + 1.5, cello, 2.83, 0.64 if drum else 0.56)
                if bar % 2:
                    play("cello", t + 4.75, "E3", 0.95, 0.50)
            if scene in ("stairs", "cross", "street", "open", "choir", "sky", "home"):
                for i, (off, pitch, length) in enumerate(WINDOW[bar]):
                    if n == 14 or (n == 15 and CALL[bar]) or (n == 10 and bar < 2):
                        continue
                    if scene == "stairs" and i > n - 2:
                        continue
                    if scene == "street" and (n == 7 or (n == 8 and bar < 3)):
                        continue
                    if n == 18 and i:
                        continue
                    if scene in ("open", "home"):
                        pitch = pitch[:-1] + str(int(pitch[-1]) - 1)
                    if n == 16 and bar == 4 and i == 3:
                        pitch = "D5"
                    play("window", t + off, pitch, length, 0.73 if not i else 0.63)
            if not drum:
                play("floor", t, root, 5.46, 0.45 if scene != "home" else 0.5)
            else:
                play("floor", t, root, 2.17, 0.76 if bright else 0.64)
                play("floor", t + 3, root, 2.48, 0.67 if bright else 0.56)
                if bright or scene == "cross":
                    play("under", t + 2.375, cello, 0.43, 0.71)
                    if bar % 2:
                        play("under", t + 5.61, root, 0.28, 0.61)
                # Open a break to frame the first crossing and the last turn up to D5.
                if (n == 13 and bar == 4) or (n in (4, 16) and not bar):
                    continue
                if n in (14, 15) and CALL[bar]:
                    # Bow and foot lock. In the rests the drums keep the 5+6 illusion.
                    hits = [off for off, _, _ in CALL[bar]]
                elif bright:
                    hits = (0, 1.75, 3, 4.25, 5.5) if bar % 2 else (0, 1.25, 2.625, 4.5)
                else:
                    hits = (0, 3) if bar % 2 else (0, 3.75)
                for off in hits:
                    play("kick", t + off, "k", 0.16, 0.94 if off == 0 else 0.73)
                for off in (1.54, 4.54) if bright else (3.0625,):
                    play("clap", t + off, "cp", 0.17, 0.79)
                if bright:
                    for off in (2.75, 3.125, 5.75):
                        play("clap", t + off, "rs", 0.083, 0.60)
            if scene not in ("home", "open"):
                for slot in range(24):
                    # Open a half bar in the hiss for the answering voices.
                    # On the second pass, swap the missing half bar.
                    if n in (14, 15) and not CALL[bar] and (slot < 12) == (n == 14):
                        continue
                    if slot % 8 in ((0, 3, 4, 6, 7) if bright else (0, 3, 6)):
                        play("mist", t + slot / 4, "C5", 0.095, 0.67 if slot % 4 == 0 else 0.47)
    # Remove the old lighting before the first stroke. Give the echo the whole gap.
    for name, events in voices.items():
        if name in (
            "window",
            "floor",
            "under",
            "kick",
            "log",
            "clap",
            "mist",
            "coin",
            "prism",
            "lamp",
        ):
            events[:] = [e for e in events if not BLACKOUT - 1.5 <= e[0] < BLACKOUT]
    replies = reveal(voices)
    rung = SKY + 2 * SHEET + 2 * BAR
    voices["floor"][:] = [e for e in voices["floor"] if not rung <= e[0] < rung + BAR]
    air = leave(voices)
    tracks = []

    def part(name, patch, gain, pan=0, send=None, fx=(), auto=None):
        track = {
            "name": name,
            "patch": patch,
            "gain": f"{gain}dB",
            "pan": pan,
            "score": score(voices.pop(name)),
        }
        if fx:
            track["fx"] = list(fx)
        if send is not None:
            track["sends"] = {"atrium": f"{send}dB"}
        if auto:
            track["auto"] = {auto: {"points": light}}
        tracks.append(track)

    part(
        "rain",
        "glassharp-icebell",
        -14,
        -0.55,
        -14,
        ["hp cutoff=270", "filter kind=peak cutoff=1560Hz q=1.15 gain=-3dB", "lp cutoff=3400"],
    )
    part(
        "ebb",
        "bellows-air-celesta",
        -9,
        0.55,
        -14,
        ["hp cutoff=235", "filter kind=peak cutoff=1600Hz q=1.15 gain=-3dB", "lp cutoff=4200"],
    )
    part("centre", {"extends": "tiv-korough"}, -6, 0, -10, ["hp cutoff=235", "lp cutoff=2450"])
    part("lamp", "chime-mbira", -3, 0.18, -13, ["hp cutoff=230", "lp cutoff=3150"])
    part(
        "coin",
        "radiolab-wireharp",
        -15,
        -0.26,
        -15,
        [
            "hp cutoff=310",
            "lp cutoff=2700",
            (
                "glitchbox kind=tensor activity=0.61 size=0.22 tone=0.62 "
                "pitch=0.52 spread=0.79 mix=0.37"
            ),
        ],
    )
    part("keys", "piano-felt", -12, 0.08, -12, ["hp cutoff=135", "lp cutoff=3650"])
    part(
        "cello",
        "bellows-air-cello",
        -10,
        -0.04,
        None,
        ["hp cutoff=115", "lp cutoff=1780", "transient attack=1.8 sustain=-1.4"],
        "pos",
    )
    part(
        "choir",
        "felt-voices-reeds-choir_cathedral",
        -16,
        0.09,
        -10,
        ["hp cutoff=220", "lp cutoff=3800"],
    )
    part(
        "horizon",
        throat(),
        -6,
        0,
        None,
        [
            "hp cutoff=104",
            "compressor threshold=-22dB ratio=2.6 attack=16ms release=106ms",
            "lp cutoff=9500",
        ],
    )
    tracks[-1]["auto"] = {}
    part("prism", "dx-epiano", -3, 0.24, -14, ["hp cutoff=185", "lp cutoff=4750"])
    singing = {
        "synth": {
            "layers": [
                "sine",
                "sine ratio=2.0013 level=-9dB",
                "sine ratio=2.997 level=-17dB",
                {"wave": "triangle", "ratio": 1.003, "level": "-11dB"},
            ],
            "filters": [
                {
                    "kind": "lp",
                    "cutoff": {"value": 725, "mod": [{"src": "auto.glow", "amount": 1.85}]},
                    "q": 0.85,
                }
            ],
            "amp": "a=45ms d=460ms s=0.77 r=325ms",
        }
    }
    part(
        "window",
        singing,
        -11,
        0.025,
        -10,
        ["hp cutoff=163", "delay time=3/16 feedback=0.31 mix=0.20 ping_pong=true tone=2700"],
        "glow",
    )
    part("log", {"extends": "tiv-indyer"}, -5, -0.17, -16, ["hp cutoff=105", "lp cutoff=2350"])
    sub = {
        "synth": {
            "layers": ["sine", "sine ratio=2 level=-6dB", "sine ratio=3 level=-14dB"],
            "amp": "a=39ms d=630ms s=0.75 r=345ms",
            "filters": ["lp cutoff=200 q=0.76"],
        }
    }
    part(
        "floor",
        sub,
        -9,
        fx=[
            "hp cutoff=26",
            {"type": "pump", "on": "kick.k", "depth": "-3dB", "attack": "1ms", "release": "120ms"},
        ],
    )
    part("under", "808", -5, fx=["hp cutoff=39"])
    part("kick", "909", -1)
    part("clap", "909", 5, 0.085, -15, ["lp cutoff=6500"])
    dust = {
        "synth": {
            "layers": [{"type": "noise", "color": "white", "level": 0.49}],
            "amp": "a=5ms d=57ms s=0.3 r=60ms",
        }
    }
    part("mist", dust, -9.8, -0.035, -21, ["hp cutoff=4600", "lp cutoff=14700"])
    assert not voices
    by_name = {t["name"]: t for t in tracks}
    bow = by_name["cello"]
    # A pinhole at the first crossing, a pair of open arches at the blackout,
    # then the same room against drums. Close both returns before the final verse.
    bow["auto"]["arches"] = lane(
        [
            (0, 0),
            (FIRST - 0.5, 0),
            (FIRST, 0.9),
            (FIRST + 4.5, 0.9),
            (FIRST + 5, 0),
            (BLACKOUT - 1, 0),
            (BLACKOUT, 1),
            (BLACKOUT + SHEET, 1),
            (BLACKOUT + SHEET + 1, 0),
            (SKY - 1, 0),
            (SKY, 1),
            (SKY + 2 * SHEET, 1),
            (SKY + 2 * SHEET + 1, 0),
        ]
    )
    bow["sends"] = {"five": ride("arches", -72, 75.5), "six": ride("arches", -72, 76)}
    bow["auto"]["roof"] = lane(
        [(0, 0), (SKY - 1, 0), (SKY, 1), (SKY + 2 * SHEET, 1), (SKY + 2 * SHEET + 1, 0)]
    )
    for name in ("west", "east"):
        bow["sends"][name] = ride("roof", 0, 10.5)
    # When the answering voices come near, move the old hall behind them.
    for name in ("window", "keys", "choir"):
        tr = by_name[name]
        tr.setdefault("auto", {})["near"] = lane(
            [
                (0, 0),
                (FIRST, 0.35),
                (BLACKOUT - 2, 0.4),
                (BLACKOUT, 1),
                (BLACKOUT + 2 * SHEET, 1),
                (SKY, 0.25),
                (SKY + 3 * SHEET, 0),
                (END - BAR, 1),
            ]
        )
        tr["sends"]["atrium"] = ride("near", -11, -17)
        tr["fx"].append("filter kind=peak cutoff=406Hz q=1.05 gain=-3dB")
    # Let the middle note cut through both bells, rather than turning the horn up.
    for name in ("rain", "ebb"):
        by_name[name]["fx"].append("duck by=centre depth=-5dB attack=4ms release=95ms")
    by_name["rain"]["sends"]["silver"] = "0dB"
    # The first two sheets of Sky are calls. Make space inside the
    # response bars. Leave the third sheet for the full tune.
    holes = [(0, 0)]
    for base in (SKY, SKY + SHEET):
        for row in (1, 3):
            t = base + row * BAR
            holes.extend([(t - 0.25, 0), (t, 1), (t + BAR - 0.25, 1), (t + BAR, 0)])
    holes.append((END, 0))
    for name in ("choir", "prism", "lamp", "coin"):
        tr = by_name[name]
        tr.setdefault("auto", {})["opening"] = lane(holes)
        tr.setdefault("fx", []).append({"type": "gain", "gain": ride("opening", 0, -7)})
    by_name["mist"]["fx"] += ["transient attack=3.2 sustain=-2.8"]
    by_name["clap"]["fx"] += ["transient attack=2 sustain=-3.4", "lp cutoff=7350"]
    by_name["floor"]["fx"] += ["gain gain=-1.5dB"]
    # Move the bow towards the fingerboard and back with each new stroke.
    pos = bow["auto"]["pos"]["points"]
    for start in (BLACKOUT, SKY, SKY + SHEET):
        for bar, row in enumerate(CALL):
            if not row:
                continue
            t = start + bar * BAR
            pos[:] = [p for p in pos if p[0] != f"{t}b"]
            for off, _, gate in row:
                pos.extend(lane([(t + off, 0.86), (t + off + gate * 0.83, 0.2)])["points"])
    pos.sort(key=lambda p: float(p[0][:-1]))
    for name, db in (("cello", 3), ("choir", 1.5), ("centre", 2.3)):
        tr = by_name[name]
        tr.setdefault("auto", {})["front"] = lane(
            [
                (0, 0),
                (FIRST - 1, 0),
                (FIRST, 0.6),
                (FIRST + 6, 0.6),
                (FIRST + 7, 0),
                (BLACKOUT - 1, 0),
                (BLACKOUT, 1),
                (SKY - 2, 1),
                (SKY, 0.5),
                (SKY + SHEET * 2, 0.5),
                (SKY + SHEET * 2 + 1, 0),
                (END - BAR - 1, 0),
                (END - BAR, 0.8),
            ]
        )
        tr["fx"].append({"type": "gain", "gain": ride("front", 0, db)})
    open_sky(by_name)
    return {
        "meta": {
            "title": "The Sky in Every Window",
            "artist": "chirpers",
            "album": "The Rain Index",
            "track": 10,
            "year": 2026,
        },
        "about": "Leave a light. The two stairwells sing back in five and six.",
        "tempo": [{"at": "0b", "bpm": BPM, "meter": "6/4"}],
        "event_stable": True,
        "tail": "3s",
        "ceiling": "-1.2dB",
        "buses": {
            "atrium": {"fx": ["hp cutoff=290", "reverb kind=hall decay=2.68s mix=1 predelay=31ms"]},
            "silver": reverse_rain(),
            **replies,
            **windows(by_name["horizon"], air),
            **eaves(by_name),
            **louvre(by_name),
            **aperture(by_name),
            "west": panes(5),
            "east": panes(6),
            "five": gallery(5, 7, -0.82, 74),
            "six": gallery(6, 12, 0.82, 58),
        },
        "tracks": tracks,
        "master": {
            "fx": [
                "hp cutoff=26",
                "filter kind=lowshelf cutoff=114Hz gain=2.5dB",
                "filter kind=peak cutoff=350Hz q=1.03 gain=-3.5dB",
                "filter kind=peak cutoff=1550Hz q=1.2 gain=-1.5dB",
                "width width=1.18 mono_below=155",
                "transient attack=2.1 sustain=-0.9",
                "gain gain=8.7dB",
                "limiter ceiling=-1.3dB release=138ms",
            ]
        },
    }


if __name__ == "__main__":
    default = Path(__file__).resolve().parents[3] / "songs/chirpers16-t10.yaml"
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else default
    out.write_text(json.dumps(build_song(), indent=2) + "\n")
