"""The Rain Index 02: Up the Downpipe. A bass line climbing against gravity."""

import json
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
                        notes["glass"].append(
                            (t + at, "E5" if j < 9 else "B4", 6, 0.42)
                        )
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
            full = home or cut or high or (intro and i >= 5) or (end and i < 4)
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
            mirror = ((home or section == "overflow") and bar == 0) or (
                intro and i == 2
            )
            if mirror:
                for j, at in enumerate((0, 18, 42, 60, 78)):
                    put(
                        "pipe",
                        at,
                        RISE[j],
                        (15, 20, 15, 14, 16)[j],
                        0.88 - 0.05 * (j % 2),
                    )
            elif mist or intro:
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
                    if ((intro or mist or half) and phase) or (
                        home and phase == 5 and row < 2
                    ):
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
                    if (fill and step > 10) or (intro and j > 0):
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
                elif (
                    cut
                    or section == "overflow"
                    or (section == "runback" and i % 3 == 0)
                ):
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
    reed = synth(
        [
            {"name": "lip", "ratio": 2.0, "audible": False},
            {
                "pm": [
                    {
                        "from": "lip",
                        "depth": {
                            "value": 0.34,
                            "mod": [{"src": "env.hiss", "amount": 1.18}],
                        },
                    }
                ]
            },
            "triangle cents=-6 level=-12dB",
            "sine ratio=2 cents=5 level=-15dB",
        ],
        "17ms 210ms 0.67 129ms",
        env={"hiss": "3ms 112ms 0.05 50ms"},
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
        reed,
        -12,
        0.07,
        -10,
        [
            "echobox kind=sde3000 time=0.27 feedback=0.28 mod_depth=0.19 tone=0.45 spread=0.66 mix=0.21"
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
    track("skid", "909", 3, 0.32, -13, ["hp cutoff=370", "lp cutoff=7000"])
    track(
        "stitch",
        "synthdrum-machinedrum",
        -7,
        -0.20,
        -12,
        ["hp cutoff=320", "lp cutoff=4200"],
    )
    assert not notes
    return {
        "meta": {
            "title": "Up the Downpipe",
            "artist": "chirpers",
            "album": "The Rain Index",
            "track": 2,
        },
        "about": "A five-drop fall turned upside down. The broken beat folds exactly in half for The Tidemark.",
        "tempo": BPM,
        "event_stable": True,
        # Leave the room its decay before the silent guard at the end.
        "tail": "4s",
        "ceiling": "-1.2dB",
        "buses": {
            "well": {
                "fx": [
                    "hp cutoff=335",
                    "reverb kind=hall decay=1.9s mix=1 predelay=24ms",
                ]
            }
        },
        "tracks": tracks,
        "master": {
            "fx": [
                "hp cutoff=29",
                "filter kind=peak cutoff=500Hz q=1.27 gain=-5dB",
                "filter kind=peak cutoff=1440Hz q=1.25 gain=-4.1dB",
                "filter kind=highshelf cutoff=6400Hz gain=2dB",
                "gain gain=8dB",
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
