"""The Rain Index, 10. The Sky in Every Window — a duet with a shared middle note."""

import json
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


def build_song():
    voices = defaultdict(list)
    light = []

    def play(name, at, note, gate, vel):
        voices[name].append((round(at, 8), note, gate, vel))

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
                    play("keys", t, "F#3,A3,D4,E4", 3.0, 0.43)
                    play("centre", t, "D4", 4.13, 0.55)
                play("floor", t, root, 3.6 if bar < 4 else 3.25, 0.47 if bar < 4 else 0.38)
                continue
            if first:
                play("keys", t, "G#3,F#4", 3.9, 0.5)
                play("window", t, "E4", 3.5, 0.60)
            elif scene in ("lamp", "open", "home") or (scene == "power" and bar % 2 == 0):
                play("keys", t + 0.125, chord, 3.54, 0.51)
            if scene in ("cross", "street", "choir", "sky"):
                for off in [0.75, 2.25, 4.75] if bright else [1.5, 4.5]:
                    play("prism", t + off, pair, 0.38, 0.68 if bright else 0.52)
            if scene in ("lamp", "stairs", "cross", "open", "choir", "sky", "home") and not first:
                play("horizon", t + 0.25, chord, 4.82, 0.42 if not bright else 0.54)
            if scene in ("open", "choir", "sky") or n in (1, 17):
                play("choir", t + 0.75, pair, 4.84, 0.48 + 0.12 * force)
            if scene in ("lamp", "cross", "power", "choir", "home"):
                play("cello", t + 1.5, cello, 2.83, 0.64 if drum else 0.56)
                if bar % 2:
                    play("cello", t + 4.75, "E3", 0.95, 0.50)
            if scene in ("stairs", "cross", "street", "open", "choir", "sky", "home"):
                for i, (off, pitch, length) in enumerate(WINDOW[bar]):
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
            if scene == "power":
                # A local blackout. Leave the old pulse to the inner voice.
                if bar == 4:
                    play("floor", t + 3, root, 2.8, 0.38)
                continue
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
                if bright:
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
                    if slot % 8 in ((0, 3, 4, 6, 7) if bright else (0, 3, 6)):
                        play("mist", t + slot / 4, "C5", 0.095, 0.67 if slot % 4 == 0 else 0.47)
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

    part("rain", "glassharp-icebell", -13, -0.41, -11, ["hp cutoff=250", "lp cutoff=3400"])
    part("ebb", "bellows-air-celesta", -8, 0.41, -12, ["hp cutoff=215", "lp cutoff=4200"])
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
    part("cello", "bellows-air-cello", -9, -0.15, -14, ["hp cutoff=80", "lp cutoff=1420"], "pos")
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
    part("mist", dust, -4.5, -0.07, -16, ["hp cutoff=4600", "lp cutoff=15200"])
    assert not voices
    return {
        "meta": {
            "title": "The Sky in Every Window",
            "artist": "chirpers",
            "album": "The Rain Index",
            "track": 10,
        },
        "about": "Falling in five, rising in six. One E at the crossing, a final D under the sky.",
        "tempo": [{"at": "0b", "bpm": BPM, "meter": "6/4"}],
        "event_stable": True,
        "tail": "3s",
        "ceiling": "-1.2dB",
        "buses": {
            "atrium": {"fx": ["hp cutoff=230", "reverb kind=hall decay=3.6s mix=1 predelay=31ms"]}
        },
        "tracks": tracks,
        "master": {
            "fx": [
                "hp cutoff=26",
                "filter kind=lowshelf cutoff=114Hz gain=2.5dB",
                "filter kind=peak cutoff=350Hz q=1.03 gain=-4.4dB",
                "filter kind=peak cutoff=1550Hz q=1.2 gain=-1.5dB",
                "gain gain=10dB",
                "limiter ceiling=-1.3dB release=110ms",
            ]
        },
    }


if __name__ == "__main__":
    default = Path(__file__).resolve().parents[3] / "songs/chirpers16-t10.yaml"
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else default
    out.write_text(json.dumps(build_song(), indent=2) + "\n")
