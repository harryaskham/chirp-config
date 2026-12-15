"""The Rain Index, track 6. Between Wipes — three speeds on the same glass."""

import json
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
                if b in (5, 7):
                    # Save the horn for the lower, dragging second voice.
                    add("tail", 5, lower(HANDLE[(b - 1) * 2]), Q * 3, 0.54)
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
                # Six attacks per 90 bpm bar. The first pair of bars is just
                # sub and drum; the second pair hands off the tune.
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
    track("rind", "dx-lately-bass", -7, 0.03, fx=["hp cutoff=130", "lp cutoff=1900"])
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
    by_name["dust"]["pan"] = 0.13
    by_name["sump"]["fx"] += ["filter kind=peak cutoff=117Hz q=1.3 gain=2dB"]
    assert not lanes
    return {
        "meta": {
            "title": "Between Wipes",
            "album": "The Rain Index",
            "track": 6,
            "artist": "chirpers",
        },
        "about": "Two reeds learn the wiper motor’s tune. Under the bridge they sing it freely.",
        "tempo": BPM,
        "event_stable": True,
        "tail": "5s",
        "ceiling": "-1.2dB",
        "tracks": tracks,
        "buses": {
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
