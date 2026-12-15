"""The Rain Index, 01. A Drop Out of Place. Generate from the song's arithmetic."""

import json
import sys
from collections import defaultdict
from pathlib import Path

# A sheet of rain spans five bars. Four statements of the tune cross five downbeats.
BPM = 120
BAR = 4
CELL = 5
SHEET = CELL * BAR
FORM = [
    ("mist", 2),
    ("street", 4),
    ("zip", 3),
    ("still", 2),
    ("blue", 4),
    ("lift", 2),
    ("sun", 4),
    ("pool", 1),
]
END = sum(n for _, n in FORM) * SHEET
FALL = ("A5", "F#5", "E5", "C#5", "B4")
GAPS = (0, 0.75, 2, 3.5, 4.25)
# Close voice leading: the C# over G is deliberate. Avoid a low third in the bass register.
HARMONY = {
    "D": ("D2", "F#3,A3,C#4,E4", "A3,E4", "A1"),
    "B": ("B1", "F#3,A3,D4,C#4", "A3,F#4", "F#2"),
    "G": ("G1", "F#3,A3,B3,D4", "B3,D4", "D2"),
    "A": ("A1", "E3,G3,B3,C#4", "G3,E4", "E2"),
    "E": ("E2", "G3,B3,D4,F#4", "B3,F#4", "B1"),
    "F": ("F#1", "E3,A3,C#4,F#4", "A3,C#4", "C#2"),
}
PATHS = {
    "mist": "DGBAD",
    "street": "DFGAB",
    "zip": "BEGAD",
    "still": "BGEDA",
    "blue": "BGFED",
    "lift": "EGBAA",
    "sun": "DGBEA",
    "pool": "DGABD",
}
# A counterline in long breaths, not a quantised transposition of the falling notes.
RISE = ("B3", "D4", "F#4", "E4", "A4", "G4", "F#4", "C#4", "D4")


def lower(note, n=1):
    return note[:-1] + str(int(note[-1]) - n)


def score(events):
    cursor = 0.0
    tokens = []
    for start, pitch, length, level in sorted(events):
        rest = round(start - cursor, 6)
        if rest < 0 or start + length > END:
            raise ValueError((start, pitch, length, cursor))
        if rest:
            tokens.append(f"R/{rest:.9g}b")
        tokens.append(f"{pitch}/{length:g}b@{level:.3f}")
        cursor = start + length
    if cursor < END:
        tokens.append(f"R/{END - cursor:.9g}b")
    return " ".join(tokens)


def build_song():
    lanes = defaultdict(list)
    sweep = []

    def play(name, time, pitch, length, level):
        lanes[name].append((time, pitch, length, level))

    base = 0
    for section, count in FORM:
        open_air = section in ("mist", "still", "pool")
        splice = section in ("zip", "lift")
        for row in range(count):
            at = base + SHEET * row
            last = row == count - 1
            tint = {
                "mist": 0.26,
                "street": 0.60,
                "zip": 0.86,
                "still": 0.13,
                "blue": 0.42,
                "lift": 0.72,
                "sun": 0.90,
                "pool": 0.24,
            }[section]
            sweep.append([f"{at}b", tint + 0.025 * row])
            # Start on the D that ends The Sky in Every Window. In the mist and
            # the first street, let the horn count out the first three drops slowly.
            if section == "mist" and not row:
                play("centre", at, "D4", 2.75, 0.56)
                for i, gap in enumerate(GAPS[:3]):
                    play("centre", at + BAR + 2 * gap, lower(FALL[i]), 1.26, 0.54 + 0.04 * i)
            if section == "street" and row in (0, 2):
                for i, pitch in enumerate(("C#4", "B3", "D4")):
                    play("centre", at + 2 * CELL + (0, 1.5, 4)[i], pitch, (1.1, 1.9, 2.74)[i], 0.58)
            # Ebb, half a beat early, looks forward to the closing duet. The celesta
            # passes E4 to the horn when its middle note meets a drop one octave up.
            if section in ("still", "sun") and not row:
                for bar6 in range(5 if section == "still" else 10):
                    start = at - 0.5 + bar6 * 6
                    for i, off in enumerate((0, 0.75, 2.5, 3.25, 5)):
                        if not bar6 % 5 and i == 2:
                            play("centre", start + off, "E4", 1.1, 0.73)
                        else:
                            play(
                                "ebb",
                                start + off,
                                lower(FALL[-1 - i]),
                                0.42,
                                0.56 + 0.13 * (i == 4),
                            )
            # One cell is absent on the way into each new texture.
            for turn in range(BAR):
                origin = at + turn * CELL
                if last and turn == BAR - 1 and not open_air:
                    continue
                for i, off in enumerate(GAPS):
                    if section == "mist" and i > row * 2 + turn:
                        continue
                    if section == "pool" and (turn or i > 3):
                        continue
                    if section == "still" and turn % 2:
                        continue
                    note = FALL[i]
                    if section == "blue":
                        note = ("F#5", "D5", "C#5", "A4", "B4")[i]
                    if splice and (row + turn) % 2:
                        note = FALL[-1 - i]
                    # On the third meeting, duck under the moving celesta and let
                    # the horn complete both lines while the bow sings above it.
                    if section == "sun" and row == 1 and turn == 2 and i == 2:
                        continue
                    when = origin + off
                    vel = (0.88, 0.61, 0.76, 0.69, 0.81)[i] * (0.84 if open_air else 1)
                    # The fourth strike is cut out and comes from the other side of the room.
                    if i == 3 or (splice and i == 1):
                        play("elsewhere", when, note, 0.26, vel)
                    else:
                        play("drop", when, note, 0.39 if open_air else 0.22, vel)
                    if splice and i == 2:
                        # Binary subdivisions collapse to the length of one click.
                        for j, dt in enumerate((0.25, 0.50, 0.625, 0.75, 0.8125, 0.875, 0.9375)):
                            play("pixel", when + dt, lower(note), 0.05, 0.86 - 0.064 * j)
                    if section == "sun" and i in ((0, 2, 4) if last else (0, 4)):
                        play("ice", when + 0.125, note, 0.31, 0.60 + 0.06 * row)
                if section in ("street", "sun") and turn in (1, 3):
                    play("pixel", origin + 2.375, lower(FALL[turn]), 0.085, 0.61)
                    play("pixel", origin + 2.5625, lower(FALL[turn]), 0.065, 0.44)
            if (section == "sun" and row in (1, 3)) or (section == "still" and row == 1):
                for j, off in enumerate((0.5, 3.25, 4.5, 6.25, 8, 10.75, 12, 14.5, 16.25)):
                    if last and j > 6:
                        break
                    note = RISE[j] if row % 2 == 0 else RISE[-1 - j]
                    play(
                        "bow",
                        at + off,
                        note,
                        (1.83, 0.77, 1.35, 1.45, 1.83, 0.98, 1.65, 0.77, 2.1)[j],
                        0.63 + 0.09 * (j % 3),
                    )
            for bar in range(CELL):
                t = at + bar * BAR
                path = PATHS[section]
                key = path[(bar + (row % 2) * 2) % len(path)]
                bass, chord, high, fifth = HARMONY[key]
                seam = last and bar == CELL - 1
                stripped = open_air or (section == "lift" and row == 0)
                # The low waterline swells behind the falling notes. Shadow the root
                # through the quiet sheets and let the sub play the gaps in loud ones.
                # A thin answering spray in 3+3+2. Its accent moves against the frame drum.
                if not seam and (section != "pool" or bar < 2):
                    for j, tick in enumerate((1, 4, 7)):
                        if open_air and j != bar % 3:
                            continue
                        strength = 0.77 if j == (bar + row) % 3 else 0.40
                        play("spray", t + tick / 2, "D5", 0.16 if splice else 0.26, strength)
                if section == "pool":
                    if bar < 3:
                        play("water", t, ("G1", "B1", "A1")[bar], 3.25, 0.54)
                elif stripped:
                    play("water", t + 0.125, bass, 3.45, 0.48 if section == "still" else 0.37)
                elif not seam:
                    play("water", t + 0.84, bass, 1.37, 0.65)
                    play("water", t + 2.83, "A2" if key in "DFA" else "B2", 0.77, 0.49)
                if section == "pool":
                    if bar == 1:
                        play("keys", t, ",".join(lower(p) for p in FALL), 3.25, 0.58)
                    if bar == CELL - 2:
                        play("drop", t + 1.5, "B4", 0.21, 0.73)
                        play("bass", t + 1.5, "D2", 1.28, 0.64)
                    continue
                if (section != "mist" or row > 0) and not (splice and bar % 2):
                    start = 0.375 if section == "blue" else 0
                    length = 2.75 if stripped else (1.2 if bar % 2 else 0.72)
                    play("keys", t + start, chord, length, 0.54 if stripped else 0.70)
                    if not stripped and not seam:
                        play("keys", t + 2.72, high, 0.38, 0.55)
                if section in ("still", "blue", "sun") and not seam:
                    play("sky", t + 0.125, high, 3.24, 0.55 + 0.05 * (bar % 2))
                if section == "still":
                    if bar in (0, 3):
                        play("ice", t + 0.875, high.split(",")[1], 0.45, 0.63)
                    continue
                if not stripped and not seam:
                    # Bass leads every other kick; the blue middle falls into half time.
                    half = section == "blue"
                    play("bass", t + (0.25 if bar % 2 else 0), bass, 1.43 if half else 0.98, 0.86)
                    if half:
                        # Draw the bass answer up through the floor. The first fifth stays
                        # in the 808. Hand another bar over to the bow on each sheet.
                        hand = bar in (1, 3, 0, 2)[: row + 1]
                        octave = fifth[:-1] + "3"
                        if hand:
                            play("bow", t + 2.75, octave, 0.57, 0.79)
                            play("bow", t + 3.5, high.split(",")[1], 0.425, 0.56)
                        else:
                            play("bass", t + 2.75, fifth, 0.56, 0.69)
                        lead = RISE[(2 * bar + row) % len(RISE)]
                        play("bow", t + 0.5, lead, 1.42 if hand else 1.91, 0.64)
                    else:
                        play("bass", t + 2.25, fifth, 0.56, 0.69)
                    if not half and bar % 2:
                        play("bass", t + 3.50, bass, 0.32, 0.64)
                    kicks = (0, 2.75) if half else ((0, 1.75, 2.5) if bar % 2 else (0, 1.5, 3.25))
                    for j, off in enumerate(kicks):
                        play("kick", t + off, "k", 0.21, (0.99, 0.79, 0.92)[j])
                    for off in (2,) if half else (1, 3):
                        play("back", t + off + 0.025, "cp" if section == "sun" else "s", 0.18, 0.86)
                    if bar in (1, 4):
                        play("back", t + 3.75, "s", 0.085, 0.34)
                if seam:
                    if section == "blue":
                        # Give the exposed bow the falling steps that lead out of B minor.
                        for i, pitch in enumerate(("A4", "F#4", "E4", "D4")):
                            play("bow", t + 1.125 + i * 0.6875, pitch, 0.49, 0.76 - 0.07 * i)
                    if splice or section == "blue":
                        for j in range(9):
                            play("frame", t + j / 8, "C#4", 0.07, 0.36 + 0.066 * j)
                    continue
                if section != "mist" or row:
                    steps = (0, 3, 6, 9, 12, 14) if splice else (2, 5, 8, 11, 14)
                    for j, tick in enumerate(steps):
                        if section == "blue" and j % 2:
                            continue
                        off = tick / 4 + (0.036 if tick % 2 else 0)
                        play(
                            "hat",
                            t + off,
                            "oh" if j == 4 and bar == 2 else "h",
                            0.115,
                            0.52 + 0.12 * ((j + bar + row) % 3),
                        )
                # A seven-sixteenth frame drum crosses bar lines, shifting with each sheet.
                for tick in range(BAR * 4):
                    k = bar * BAR * 4 + tick
                    if (k + row) % 7 == 0:
                        play("frame", t + tick / 4, "D4" if k % 2 else "A3", 0.104, 0.73)
                    if (k + 2 * row) % 5 == 1 and section != "blue":
                        play("shell", t + tick / 4, "F#4", 0.082, 0.42 + 0.28 * (k % 3 == 1))
                if section in ("zip", "lift", "sun") and bar % 2 == 0:
                    for j in range(5):
                        play("teeth", t + 3 + j / 5, "rs", 0.066, 0.44 + j * 0.094)
        base += count * SHEET
    assert base == END
    tracks = []

    def track(name, patch, gain, pan=0, room=None, fx=(), **extra):
        tr = dict(
            name=name, patch=patch, gain=f"{gain}dB", pan=pan, score=score(lanes.pop(name)), **extra
        )
        if room is not None:
            tr["sends"] = {"rain": f"{room}dB"}
        if fx:
            tr["fx"] = list(fx)
        tracks.append(tr)

    # Give the falling notes a bright impact and a softer, detuned afterimage.
    droplet = {
        "synth": {
            "layers": [
                {"name": "ring", "ratio": 2.01, "audible": False},
                {
                    "pm": [
                        {
                            "from": "ring",
                            "depth": {
                                "value": 0.06,
                                "mod": [
                                    {"src": "auto.light", "amount": 0.46},
                                    {"src": "env.pin", "amount": 1.1},
                                ],
                            },
                        }
                    ]
                },
                "sine ratio=3 level=-19dB",
            ],
            "env": {"pin": "a=1ms d=47ms s=0 r=20ms"},
            "amp": "a=1ms d=140ms s=0.33 r=175ms",
        }
    }
    track("drop", droplet, -11, -0.19, -9, auto={"light": {"points": sweep}})
    track(
        "elsewhere",
        "makonde-dimbila",
        -4,
        0.48,
        -11,
        [
            (
                "echobox kind=sde3000 time=0.34 feedback=0.32 mod_depth=0.14 "
                "tone=0.60 spread=0.78 mix=0.27"
            ),
            "filter kind=peak cutoff=2950Hz q=1.1 gain=-2.8dB",
        ],
    )
    track("ice", "glassharp-icebell", -12, 0.18, -9, ["hp cutoff=490", "lp cutoff=5100"])
    track("centre", {"extends": "tiv-korough"}, -8, 0, -11, ["hp cutoff=205", "lp cutoff=2450"])
    track("ebb", "bellows-air-celesta", -11, 0.34, -12, ["hp cutoff=210", "lp cutoff=4100"])
    track(
        "pixel",
        "selkup-tyldy",
        -5,
        -0.52,
        -14,
        ["glitchbox kind=tensor activity=0.65 size=0.26 tone=0.65 pitch=0.65 spread=0.74 mix=0.46"],
    )
    track("bow", "chamorro-belembao", -8, 0.12, -11, ["hp cutoff=165", "lp cutoff=3800"])
    track("keys", "rhodes", -10, 0.06, -16, ["hp cutoff=150", "lp cutoff=4400"])
    track("sky", "pad-glass", -13, -0.12, None, ["hp cutoff=320", "lp cutoff=3700"])
    track(
        "bass",
        "808",
        -2,
        fx=[{"type": "pump", "on": "kick.k", "depth": "-4dB", "attack": "1ms", "release": "110ms"}],
    )
    water = {
        "synth": {
            "layers": ["sine", "sine ratio=2 level=-5dB", "sine ratio=3 level=-12dB"],
            "amp": "a=96ms d=550ms s=0.66 r=355ms",
            "filters": ["lp cutoff=240 q=0.72"],
        }
    }
    track("water", water, -11.5, fx=["hp cutoff=32"])
    track("kick", "909", -1)
    track("back", "909", 1, 0.04, -15)
    track("hat", "909", 9, -0.16, fx=["lp cutoff=8300"])
    track("teeth", "909", 2, 0.36, -13)
    track("frame", "selkup-pyngyr", 0.5, -0.34, -13, ["hp cutoff=155"])
    track("shell", "chamorro-kaskabet", -10, 0.40, -13, ["hp cutoff=850", "lp cutoff=6900"])
    spray = {
        "synth": {
            "layers": [{"type": "noise", "color": "white", "level": 0.55}],
            "amp": "a=5ms d=58ms s=0.25 r=43ms",
        }
    }
    track("spray", spray, -4, 0.26, -16, ["hp cutoff=5700", "lp cutoff=11400"])
    assert not lanes
    return {
        "meta": {
            "title": "A Drop Out of Place",
            "artist": "chirpers",
            "album": "The Rain Index",
            "track": 1,
        },
        "about": "Four falls cross five bars. A horn catches the drop, a bow answers the bass.",
        "tempo": BPM,
        "event_stable": True,
        "ceiling": "-1.2dB",
        "tail": "2s",
        "buses": {
            "rain": {"fx": ["hp cutoff=260", "reverb kind=hall decay=2.7s mix=1 predelay=28ms"]}
        },
        "tracks": tracks,
        "master": {
            "fx": [
                "hp cutoff=26",
                "filter kind=lowshelf cutoff=140Hz gain=3.2dB",
                "filter kind=peak cutoff=112Hz q=1.3 gain=2.2dB",
                "filter kind=peak cutoff=710Hz q=0.78 gain=-3.5dB",
                "filter kind=peak cutoff=7650Hz q=2.5 gain=1.9dB",
                "filter kind=highshelf cutoff=5300Hz gain=0.6dB",
                "gain gain=8.5dB",
                "limiter ceiling=-1.3dB release=90ms",
            ]
        },
    }


if __name__ == "__main__":
    default = Path(__file__).resolve().parents[3] / "songs/chirpers16-t1.yaml"
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else default
    out.write_text(json.dumps(build_song(), indent=2) + "\n")
