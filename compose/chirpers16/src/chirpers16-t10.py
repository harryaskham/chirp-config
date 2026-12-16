"""The Rain Index, 10. The Sky in Every Window — a duet with a shared middle note."""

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
        out.append(f"{pitch}/{size:.10g}b@{v:.3f}")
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
    for name in ("rain", "ebb", "horizon", "coin"):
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
        "horizon",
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
    part("horizon", "ensemble-juno", -13, -0.12, -13, ["hp cutoff=165", "lp cutoff=2280"])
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
    for name in ("window", "horizon", "keys", "choir"):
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
    for name in ("choir", "horizon", "prism", "lamp", "coin"):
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
        },
        "about": "When the bells go out, the room sings back to the bow in five and six.",
        "tempo": [{"at": "0b", "bpm": BPM, "meter": "6/4"}],
        "event_stable": True,
        "tail": "3s",
        "ceiling": "-1.2dB",
        "buses": {
            "atrium": {"fx": ["hp cutoff=290", "reverb kind=hall decay=2.68s mix=1 predelay=31ms"]},
            "silver": reverse_rain(),
            **replies,
            **eaves(by_name),
            **louvre(by_name),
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
