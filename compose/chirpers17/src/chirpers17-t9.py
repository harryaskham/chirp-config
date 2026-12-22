"""A Thousand Teeth. Two sets of jaws on one shaft. One turn per four beats."""

import json
import sys
from pathlib import Path

BPM = 144
BAR = 16
FORM = [
    ("bite", 8),
    ("missing", 16),
    ("pack", 12),
    ("crown", 16),
    ("ratchet", 12),
    ("knife", 16),
    ("glass", 8),
    ("press", 18),
    ("revolt", 12),
    ("handoff", 8),
]
START = {name: sum(m for _, m in FORM[:i]) * BAR for i, (name, _) in enumerate(FORM)}
END = sum(n for _, n in FORM) * BAR
TEETH = (0, 3, 6, 8, 10, 13)
PITCH = (29, 29, 30, 36, 29, 40)


def note(p):
    if isinstance(p, str):
        return p
    if isinstance(p, tuple):
        return ",".join(map(note, p))
    return ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "Ab", "A", "Bb", "B"][p % 12] + str(
        p // 12 - 1
    )


def mod(base, src, amt=1):
    return {"value": base, "mod": [{"src": "expr." + src, "amount": amt}]}


def arm(right):
    wire = "m8 layers.0.pick={} layers.0.pickup={} layers.0.stiff={} layers.0.coil=.24".format(
        *((0.179, 0.129, 0.38) if right else (0.097, 0.079, 0.28))
    )
    return {
        "extends": wire,
        "play": {"gate": 1, "strum": "3ms", "humanize": {"time": "0ms", "vel": 0}},
        "gain": "0dB",
        "fx": [],
    }


def cabinet(right):
    return [
        "hp cutoff=61",
        {
            "type": "pedal",
            "kind": "screamer",
            "drive": 0.16,
            "level": "2dB",
            "tone": 0.68,
            "mix": 0.65,
        },
        {
            "type": "amp",
            "model": "nolly",
            "gain": 0.69 if right else 0.62,
            "tight": 119,
            "boost": "4dB",
            "bass": 0.45,
            "mid": 0.59,
            "treble": 0.59,
            "presence": 0.62,
            "resonance": 0.61,
            "sag": 0.18,
            "bloom": 0.24,
            "ts": 0.34,
            "triode": True,
            "blocking": 0.12,
            "speaker": 103,
            "nfb": 0.43,
            "damping": 0.61,
        },
        {
            "type": "ir",
            "file": "jester/cookie-monster",
            "blend_file": "jester/darth-genocider",
            "blend": 0.63 if right else 0.24,
            "length": "83ms",
            "breakup": 0.36,
            "room": 0.061,
        },
        "width width=0",
        "hp cutoff=72",
        "filter kind=peak cutoff=344 q=1.13 gain=-3.7dB",
        "filter kind=peak cutoff=3520 q=1.5 gain=-2.2dB",
        "filter kind=highshelf cutoff=4380 gain=-2.4dB",
        "lp cutoff=9500",
    ]


WRENCH = {
    "play": {"gate": 1},
    "synth": {
        "layers": [
            {"name": "hub", "wave": "tri"},
            {
                "wave": "sine",
                "ratio": 2.003,
                "pm": [{"from": "hub", "depth": mod(0.96, "steel", 4.2)}],
                "level": "-4dB",
            },
            {"wave": "pulse", "ratio": 1.002, "width": mod(0.12, "steel", 0.28), "level": "-5dB"},
            {"wave": "saw", "ratio": 3.996, "level": "-13dB"},
        ],
        "pitch": mod(0, "bend"),
        "filters": [{"kind": "lp", "cutoff": mod(432, "steel", 3.8), "q": 1.3}],
        "amp": "a=2ms d=89ms s=.81 r=12ms",
    },
}
PIN = {
    "play": {"gate": 1},
    "synth": {
        "layers": [
            {"wave": "sine", "name": "shaft"},
            {
                "wave": "sine",
                "ratio": 1.001,
                "pm": [{"from": "shaft", "depth": mod(0.37, "rust", 2.9)}],
                "level": "-3dB",
            },
            {"wave": "tri", "ratio": 2.012, "level": "-9dB"},
        ],
        "pitch": mod(0, "bend"),
        "amp": "a=1ms d=115ms s=.29 r=41ms",
    },
}
MOTOR = {
    "play": {"gate": 1},
    "synth": {
        "layers": [
            "sine",
            {"wave": "tri", "ratio": 2.002, "level": "-7dB"},
            {"wave": "saw", "ratio": 3.998, "level": "-11dB"},
        ],
        "pitch": mod(0, "bend"),
        "filters": [{"kind": "lp", "cutoff": mod(120, "open", 3.4), "q": 0.77}],
        "amp": "a=3ms d=128ms s=.74 r=17ms",
    },
}
# A bowed fifth that opens into a steel choir, then folds into the pin's octave.
CHOIR = {
    "play": {"gate": 1},
    "synth": {
        "layers": [
            {"wave": "tri", "name": "bow"},
            {"wave": "saw", "ratio": 0.996, "level": "-6dB"},
            {"wave": "pulse", "ratio": 2.005, "level": "-8dB", "width": mod(0.19, "air", 0.26)},
            {
                "wave": "sine",
                "ratio": 2.999,
                "pm": [{"from": "bow", "depth": mod(0.33, "air", 2.5)}],
                "level": "-8dB",
            },
        ],
        "filters": [{"kind": "lp", "cutoff": mod(370, "air", 3.34), "q": 0.83}],
        "pitch": mod(0, "bend"),
        "amp": "a=46ms d=220ms s=.83 r=170ms",
    },
}
RIG = {
    "choir": (CHOIR, -12.1, -0.14, ["hp cutoff=196", "tape drive=.42 warmth=.52"]),
    "edge": ("m8-lead-guitar", -6.5, 0.32, ["hp cutoff=197", "lp cutoff=6400"]),
    "bell": ("ct-anvil", -5.6, 0.43, ["hp cutoff=320"]),
    "heel": (
        "metal-kit-phys",
        4.8,
        0,
        ["hp cutoff=83", "filter kind=peak cutoff=3100 q=1.2 gain=3dB"],
    ),
    "plate": ("metal-kit-dry", -1.1, -0.32, ["hp cutoff=600"]),
    "pin": (PIN, -8.4, -0.29, ["hp cutoff=144", "tape drive=.5 warmth=.57"]),
    "motor": (MOTOR, -4.8, 0.04, ["hp cutoff=31", "tape drive=.38 warmth=.49"]),
    "upper": (arm(False), -20, -0.89, cabinet(False)),
    "lower": (arm(True), -19.8, 0.91, cabinet(True)),
    "chain": ("m8-bass", -1.2, 0, ["hp cutoff=30", "lp cutoff=1900"]),
    "wrench": (
        WRENCH,
        -8.1,
        0.085,
        ["hp cutoff=101", "tape drive=.51 warmth=.42", "lp cutoff=6750"],
    ),
    "boot": ("prog-kit", 4.1, 0, []),
    "snap": ("metal-kit-punch", 8.7, 0, []),
    "link": ("rock-kit", -3, -0.18, ["hp cutoff=400"]),
    "drum": ("metal-kit-phys", 1.8, 0.16, ["filter kind=peak cutoff=177 q=1.1 gain=-3dB"]),
}


def song():
    # Two extra dry necks. Let the bend travel through the speaker,
    # but shut the air off after it.
    rig = RIG.copy()
    rides = {}
    for side, name in enumerate(("fang", "tusk")):
        neck = arm(side)
        neck["synth"] = {"pitch": mod(0, "tension")}
        rig[name] = (neck, -12.9 if not side else -13.1, 0.77 if side else -0.79, cabinet(side))
    # A fixed string under the jaws. The other hand can change the tuning.
    rig["anvil"] = (arm(False), -12.2, -0.61, [*cabinet(False), "lp cutoff=2750"])
    jack = arm(True)
    jack["synth"] = {"pitch": mod(0, "tension")}
    rig["jack"] = (jack, -13.4, 0.69, [*cabinet(True), "lp cutoff=4100"])
    rig["splinter"] = (
        PIN,
        -7.4,
        0.21,
        ["hp cutoff=210", "tape drive=.46 warmth=.53", "lp cutoff=3400"],
    )
    # A rising formant above Motor. Leave the bottom to the original pedal.
    throat = {
        "play": {"gate": 1},
        "synth": {
            "layers": [
                {"wave": "sine", "name": "lip", "ratio": 2.015, "audible": False},
                {"wave": "tri", "pm": [{"from": "lip", "depth": mod(0.18, "mouth", 4.7)}]},
                {
                    "wave": "pulse",
                    "ratio": 3.996,
                    "width": mod(0.08, "mouth", 0.28),
                    "level": "-8dB",
                },
            ],
            "filters": [{"kind": "lp", "q": 1.43, "cutoff": mod(740, "mouth", 2.9)}],
            "pitch": mod(0, "bend"),
            "amp": "a=1.8ms d=92ms s=.58 r=15ms",
        },
    }
    rig["howl"] = (
        throat,
        -10.6,
        -0.31,
        [
            "hp cutoff=186",
            "filter kind=peak cutoff=360 q=1 gain=-6dB",
            "tape drive=.41 warmth=.38",
            "lp cutoff=5600",
        ],
    )
    for right4, hand4 in enumerate(("cleaver", "barb")):
        wire4 = arm(right4)
        wire4["synth"] = {"pitch": mod(0, "tension")}
        rig[hand4] = (
            wire4,
            -11.8 if right4 else -13.4,
            0.81 if right4 else -0.73,
            [
                *cabinet(right4),
                "hp cutoff=220",
                "filter kind=peak cutoff=412 q=.88 gain=-5dB",
                "lp cutoff=5400",
            ],
        )
    # A bowed wire, not another bell strike. Draw the upper partial out
    # on the way into the bend and take it back as the bow stops.
    rig["bow"] = (
        {
            "play": {"gate": 1},
            "synth": {
                "layers": [
                    {"name": "hair", "wave": "sine", "ratio": 3.013, "audible": False},
                    {"wave": "sine", "pm": [{"from": "hair", "depth": mod(0.035, "bite", 1.23)}]},
                    {"wave": "tri", "ratio": 2.004, "level": "-11dB"},
                ],
                "filters": [{"kind": "lp", "cutoff": mod(1100, "bite", 1.83), "q": 0.88}],
                "pitch": mod(0, "draw"),
                "amp": "a=27ms d=165ms s=.84 r=28ms",
            },
        },
        -13.8,
        0.23,
        ["hp cutoff=289", "tape drive=.32 warmth=.48", "lp cutoff=5200"],
    )
    for right5, name5 in enumerate(("grip", "slip")):
        hand5 = arm(right5)
        hand5["synth"] = {"pitch": mod(0, "wrist5")}
        rig[name5] = (
            hand5,
            -17.7 if right5 else -17.1,
            0.65 if right5 else -0.69,
            [
                *cabinet(right5),
                "hp cutoff=150",
                "filter kind=peak cutoff=435 q=1.02 gain=-4dB",
                "lp cutoff=4210",
            ],
        )
    # Press: two wrists on a sliding die, and the air expelled on the return.
    for side6, name6 in enumerate(("punch", "die")):
        tool6 = arm(side6)
        tool6["synth"] = {"pitch": mod(0, "throw")}
        rig[name6] = (
            tool6,
            -15.8 if side6 else -16.1,
            0.74 if side6 else -0.76,
            [
                *cabinet(side6),
                "hp cutoff=126",
                "filter kind=peak cutoff=390 q=.9 gain=-3dB",
                "lp cutoff=4730",
            ],
        )
    rig["vent"] = (
        {
            "play": {"gate": 1},
            "synth": {
                "layers": [
                    {"name": "reed6", "wave": "sine", "ratio": 1.993, "audible": False},
                    {"wave": "tri", "pm": [{"from": "reed6", "depth": mod(0.09, "breath", 2.4)}]},
                    {
                        "wave": "pulse",
                        "ratio": 3.008,
                        "width": mod(0.1, "breath", 0.31),
                        "level": "-13dB",
                    },
                ],
                "pitch": mod(0, "lift"),
                "filters": [{"kind": "lp", "cutoff": mod(810, "breath", 2.31), "q": 1.07}],
                "amp": "a=11ms d=121ms s=.72 r=19ms",
            },
        },
        -13.7,
        -0.14,
        ["hp cutoff=222", "tape drive=.43 warmth=.58", "lp cutoff=2940"],
    )
    notes = {k: [] for k in rig}

    def ride(k, t, v):
        rides.setdefault(k, [(0, 0)]).append((t, v))

    def gnash(k, t, n, d, pull="1.1>0>-.1", pm=0.31):
        if k not in rides:
            rides[k] = [(0, -120)]
        add(k, t, n, d, 0.98, f"^pm={pm}^up={int(k == 'tusk')}^tension={pull}")
        for a, v in [(-0.09, -120), (-0.005, 0), (d - 0.09, 0), (d + 0.04, -120)]:
            ride(k, t + a, v)

    def add(k, t, p, d, v=1, art=""):
        notes[k].append((t, d, f"{note(p)}/{d / 4:.9f}b@{v:.4f}" + art))

    def pair(t, p, d, pm, up=0, hand="both"):
        for side, k in enumerate(("upper", "lower")):
            if hand not in ("both", k):
                continue
            add(
                k,
                t + side * 0.033,
                p,
                d * (0.964 if side else 1),
                0.978 - 0.035 * side,
                f"^pm={pm}^up={up}",
            )

    def turn(t, p, d, bend="0", steel=".92>.62>.37"):
        add("wrench", t, p, d, 0.944, f"^bend={bend}^steel={steel}")

    def bite(t, j):
        reply = j % 2
        fold = j == 5
        if fold:
            # Compress the reply from One's clean passage, pass the last B downstairs.
            for a, p, d in ((5, 71, 1.44), (12, 59, 0.67)):
                add("pin", t + a, p, d, 0.92, "^bend=.13>0>-.16^rust=.86>.22>.04")
            add("motor", t + 13.5, 47, 1.64, 0.96, "^bend=0>0>-7>-12^open=.93>.67>.32")
        if j == 6:
            for i, p in enumerate((45, 48, 47, 52)):
                add(
                    "pin",
                    t + 1 + i * 4 / 3,
                    p,
                    (0.64, 0.64, 0.44, 1.83)[i],
                    (1, 0.82, 0.97, 0.96)[i],
                    "^rust=.66>.41>.12",
                )
        for i, (a, p) in enumerate(zip(TEETH, PITCH, strict=True)):
            if i == 5:
                if not fold:
                    turn(t + a, p, 1.96, "0>0>-.07>0", ".88>.52>.18")
                continue
            d = (0.36 if j == 6 else 0.82, 1.78, 0.67, 1.45, 0.93 if fold else 2.54)[i]
            if not ((reply and i == 1) or (j % 4 == 3 and i in (2, 3))):
                pair(
                    t + a,
                    (p, p + 7) if i in (1, 4) else p,
                    d,
                    (0.91, 0.24, 0.84, 0.58, 0.08)[i],
                    i % 2,
                )
                add("chain", t + a + 0.018, p, d + 0.08, 0.94, "^pm=.33")
            if i != 3 or j % 4 == 0:
                add("boot", t + a, "k", 0.71, 0.98 if i != 2 else 0.88)
        if reply:
            turn(t + 1, 42, 2.91, "0>.8>3.3>5>5.08>5", ".46>.93>.81>.33")
            turn(t + 7, 48, 0.68, ".83>0>-.1")
            turn(t + 11, 47, 0.31 if fold else 0.81, "0>-.12")
        elif j and j != 6:
            pair(t + 2.04, 42, 0.51, 0.37, 1, "upper")
            pair(t + 5.04, 29, 0.5, 0.82, 0, "lower")
        if j % 4 == 3:
            for i, p in enumerate((52, 47, 48, 45)):
                pair(
                    t + 4 + i * 4 / 3,
                    p,
                    0.69 if i != 3 else 0.38,
                    0.21,
                    i % 2,
                    "lower" if i % 2 else "upper",
                )
        add("snap", t + 8.029, "s", 1.16, 0.99)
        for a in range(0, 12, 2):
            add(
                "link",
                t + a,
                "c" if a == 0 and j % 4 == 0 else "h",
                0.68,
                0.83 if a % 4 == 0 else 0.62,
            )
        if j % 4 == 2:
            for i, a in enumerate((7, 9, 11.65, 12.25)):
                add("drum", t + a, ("t1", "t2", "t2", "t3")[i], 0.51, 0.86 + i * 0.036)

    def pin(t, p, d, v=0.91):
        add("pin", t, p, d, v, "^rust=.76>.31>.11^bend=.18>0>-.06")

    def motor(t, p, d, bend=".33>0>0", v=0.94):
        add("motor", t, p, d, v, f"^bend={bend}^open=.89>.47>.19")

    def air(t, p, d, bend="0>.08>0", v=0.81):
        add("choir", t, p, d, v, f"^air=.22>.51>.95>.37^bend={bend}")

    def cut(t, p, d, pm=0.88, hand="both", up=0, wide=False):
        pair(t, (p, p + 7) if wide else p, d, pm, up, hand)
        add("chain", t + 0.017, p, d + 0.04, 0.96, f"^pm={pm * 0.63:.2f}")

    def kit(t, j, feet, back=(8,), step=2, hat="h", end=16, crash=False, iron=False):
        for i, a in enumerate(feet):
            add("boot", t + a, "k", 0.56, 0.99 if i % 2 == 0 else 0.88 + 0.018 * (j % 4))
            if iron and (a % 2 == 0 or i == len(feet) - 1):
                add("heel", t + a + 0.036, "k", 0.49, 0.9)
        for a in back:
            add("snap", t + a + 0.026, "s", 1.01, 0.98 if a % 4 == 0 else 0.67)
        for a in range(0, end, step):
            add(
                "link",
                t + a + 0.014 * (a % 4 != 0),
                hat if a % 4 == 0 else "h",
                0.74 if step > 1 else 0.5,
                0.81 if a % 4 == 0 else (0.6 if a % 2 == 0 else 0.44),
            )
        if crash:
            add("plate", t, "c", 1.64, 0.88)

    def roll(t, fast=False):
        for i, a in enumerate((0, 1, 2, 2.66, 3.33) if fast else (0, 1.5, 3)):
            add(
                "drum",
                t + a,
                ("t1", "t2", "t1", "t2", "t3")[i] if fast else ("t1", "t2", "t3")[i],
                0.54,
                0.78 + 0.049 * i,
            )

    def missing(t, j):
        # Thirteen places chase sixteen. The missing low stroke moves through the kit.
        cell = (0, 2, 5, 6, 9, 11)
        root = (29, 29, 30, 28)[j // 4]
        feet = []
        for a in range(BAR):
            phase = (j * BAR + a) % 13
            if phase not in cell:
                continue
            i = cell.index(phase)
            p = root + (0, 0, 1, 0, 7, -1)[i]
            if i == 1 or (j >= 8 and i == 3):
                turn(t + a, p + 12, 0.75, "5>1>0>-.3")
            elif i == 4:
                pin(t + a, p + 24, 0.89)
                if j % 2:
                    cut(t + a, p, 0.73, 0.32, "lower", 1)
            else:
                cut(
                    t + a,
                    p,
                    0.54 if i == 2 else 0.82,
                    0.94 if i == 0 else 0.62,
                    up=i % 2,
                    wide=i == 5,
                )
            if i != 1:
                feet.append(a)
        kit(t, j, feet, (4, 12) if j >= 8 else (8,), hat="rd", crash=j % 4 == 0)
        if j % 4 == 3:
            roll(t + 12, j == 15)
        if j in (4, 6, 12, 14):
            air(t + 1, (root + 19, root + 25), 11.3, "0>0>-1")
        if j >= 8:
            for a in (3, 10):
                add("bell", t + a, 54 if a == 3 else 53, 0.68, 0.69)

    def pack(t, j):
        # Twenty steps across a barline become two jaws taking turns over one pedal.
        lead = "upper" if j % 4 < 2 else "lower"
        other = "lower" if lead == "upper" else "upper"
        p = (33, 29, 30)[j // 4]
        for a in range(BAR):
            z = (j * BAR + a) % 20
            if z in (0, 10):
                cut(t + a, p, 0.95, 0.13, lead, wide=True)
            elif z in (3, 12):
                cut(t + a, p + 7, 0.62, 0.69, other, 1)
            elif z in (5, 14):
                turn(t + a, p + 19, 0.82, "7>3>0>-.2")
            elif z in (7, 16):
                cut(t + a, p + 9, 0.66, 0.42, up=1)
                pin(t + a + 0.11, p + 21, 0.78)
            elif z in (8, 18):
                motor(t + a, p + 9, 0.8, "12>9>0")
        if j == 0:
            # Pull the second answer away from the snare. Let the first
            # late note come through without a kick. Answer twice on the left.
            for slot, k in [(12, "tusk"), (32, "fang"), (52, "fang")]:
                for name in ("upper", "lower"):
                    # Let the bass keep the count. The middle fifth stutters.
                    if slot == 32:
                        continue
                    for a, v in [(-0.19, 0), (-0.02, -113), (0.87, -113), (1.08, 0)]:
                        ride(name, t + slot + a, v)
                gnash(k, t + slot + 1.012, (40, 45), 0.66, "-.1>0>-.21", 0.46)
            for home in (12, 32, 52, 150):
                for name in ("upper", "lower", "chain"):
                    if name != "chain" and home in (12, 52):
                        continue
                    for a, v in [
                        (0.51 if home == 12 else 0.37 if home in (32, 150) else 0.13, 0),
                        (0.68 if home == 12 else 0.49 if home in (32, 150) else 0.27, -21),
                        (0.86, -21),
                        (0.97, 0),
                    ]:
                        ride(name, t + home + a, v)
            for a, v in [(32.36, 0), (32.59, -9), (32.9, -9), (33.02, 0)]:
                ride("boot", t + a, v)
            for a, v in [(12.74, 0), (12.97, -120), (14.56, -120), (15.12, 0)]:
                ride("boot", t + a, v)
            # The Machine draws the bites together. Open them up here:
            # against F, two and a half apart, then a full beat apart.
            for home, gap, root, high in [(70, 0, 29, 36), (89.5, 2.5, 29, 35), (112, 4, 29, 36)]:
                gnash(
                    "fang",
                    t + home + 0.01,
                    (root, root + 7),
                    0.214 if gap == 2.5 else 0.39 if gap == 4 else 0.78,
                    "-.12>0>0",
                    0.17,
                )
                gnash(
                    "tusk",
                    t + home + gap + 0.032,
                    (high, high + 7),
                    0.326 if gap == 2.5 else 0.41 if gap == 4 else 0.64,
                    "1.6>.3>0",
                    0.29,
                )
            # The glide splits between the saw and the string. Reverse
            # their roles over F sharp and give the long F to the left.
            # Land on One's B C B F sharp. Leave the last saw to the snare.
            for slot, root in [(118, 47), (138, 48), (158, 47), (178, 42)]:
                for a, v in [(0.37, 0), (0.54, -104), (1.42, -104), (1.69, 0)]:
                    ride("motor", t + slot + a, v)
                gnash(
                    "tusk",
                    t + slot + 1.015,
                    root,
                    0.41,
                    f"{50 - root if slot == 118 else 51 - root}>1.1>.15>0>-.11",
                    0.11,
                )
            for home, gap in [(130, 4), (151, 2.5), (170, 0)]:
                gnash(
                    "fang",
                    t + home + 0.01,
                    (30, 37),
                    0.29 if gap == 2.5 else 0.68,
                    "-.12>0>0",
                    0.14,
                )
                gnash(
                    "tusk",
                    t + home + gap + 0.032,
                    (37, 44),
                    0.29 if gap == 2.5 else 0.57,
                    "1>.2>0",
                    0.17,
                )
            gnash("fang", t + 192.04, 65, 5.55, "-1.1>0>0>.19>0>-.23", 0.06)
            for a, v in [
                (193.49, 0),
                (193.91, -7),
                (194.44, -7),
                (194.83, -14),
                (195.78, -14),
                (196.04, 0),
            ]:
                ride("fang", t + a, v)
            # Tuck the first half-step under the kick; put the next left
            # attack on the foot before the two hands meet.
            for a, v in [(89.53, -6), (89.62, -6)]:
                ride("fang", t + a, v)
            for a, v in [
                (150.53, 0),
                (150.79, -6),
                (150.96, -6),
                (151.01, 2.8),
                (151.24, 2.8),
                (151.41, 0),
            ]:
                ride("boot", t + a, v)
            for a, v in [(111.31, 0), (111.56, -7), (111.93, -7), (112.02, 0)]:
                ride("drum", t + a, v)
            for a, v in [(191.74, 0), (191.99, -110), (197.68, -110), (197.97, 0)]:
                ride("edge", t + a, v)
        kit(
            t,
            j,
            (0, 3, 6, 10, 13) if j % 2 == 0 else (0, 2, 5, 7, 10, 12, 13),
            (4, 12),
            1 if j % 4 == 3 else 2,
            crash=j in (0, 8),
        )
        if j % 4 == 2:
            roll(t + 12)
        if j % 4 == 3:
            add("plate", t + 12, "c", 1.38, 0.79)

    def crown(t, j, lift=False):
        # Broad, singable reply above a half-time foot; last time the melody changes hands.
        base = (29, 32, 25, 28) if not lift else (30, 33, 29, 28)
        p = base[j // 2 % 4]
        odd = j % 2
        grid = (0, 3, 6, 10, 13) if not odd else (0, 2, 5, 8, 11, 14)
        for i, a in enumerate(grid):
            long = i in (0, 2) and not odd
            cut(
                t + a,
                p + (7 if odd and i == 3 else 0),
                2.38 if long else 0.79,
                0.12 if long else 0.84,
                wide=long,
                up=i % 2,
            )
        kit(t, j, grid, (8,) if not lift or j < 8 else (4, 12), 2, "rd", crash=not odd, iron=lift)
        line = (
            (65, 66, 72),
            (71, 68, 65),
            (68, 72, 75),
            (73, 72, 68),
            (65, 63, 61),
            (60, 61, 65),
            (64, 66, 71),
            (72, 71, 64),
        )[j % 8]
        for i, (a, d) in enumerate(((0, 5.6), (6, 2.72), (10, 5.34))):
            n = line[i] + (1 if lift and j < 4 else 0)
            if (j >= 8) != lift:
                turn(t + a + 0.07, n - 12, d, "-.52>0>.08>0")
                if i == 2:
                    add("edge", t + a, n, d, 0.91)
            else:
                add("edge", t + a + 0.04, n, d, 0.94)
                if i == 1:
                    pin(t + a, n - 12, 1.13)
        air(t, (p + 24, p + 31), 13.7 if odd else 15.7, "0>-.08>0" if odd else "-1>0>0")
        if j % 4 == 3:
            roll(t + 12, j % 8 == 7)

    def ratchet(t, j):
        # Four-on-the-floor under six syncopated teeth. Alternate who gets the downbeat.
        for i, (a, p) in enumerate(zip(TEETH, PITCH, strict=True)):
            if j >= 8:
                p = (28, 35, 34, 29, 30, 35)[i]
            if (i + j) % 2:
                turn(t + a, p + 12, 1.39, "12>7>0>-.34" if i % 3 == 0 else "-.6>0>.08")
            else:
                cut(t + a, p, 1.13, 0.55, "upper" if i < 3 else "lower", i % 2, wide=i == 3)
            motor(t + a, p, 1.42 if i % 2 == 0 else 0.78, "0>0>-1")
        kit(
            t, j, (0, 4, 8, 12) if j % 4 != 3 else (0, 4, 8, 11, 12, 14), (4, 12), 2, "h", iron=True
        )
        for a in (2, 6, 10, 14):
            add("bell", t + a, 59 if j % 2 else 54, 0.44, 0.64 if a != 14 else 0.82)
        if j % 4 == 0:
            add("plate", t, "c", 1.55, 0.81)
        if j % 4 == 3:
            roll(t + 12, True)

    def knife(t, j):
        # A five-stroke fall now splits over the snare. After four cuts the fifth waits.
        z = j % 4
        if z < 2:
            grid = (0, 3, 6, 9) if z == 0 else (0, 2, 5, 8)
            for i, (a, p) in enumerate(
                zip(grid, (35, 34, 29, 28) if j < 8 else (28, 29, 34, 35), strict=True)
            ):
                cut(
                    t + a,
                    p,
                    1.28 if i == 0 else 0.73,
                    0.77 if i != 2 else 0.13,
                    up=i % 2,
                    wide=i in (0, 2),
                )
            delay = 12 if z == 0 else 13
            turn(t + delay, 35, 2.57, "0>3>11>12" if j < 8 else "12>7>.2>0")
            kit(t, j, grid, (8,), 4, "rd", end=12, iron=True)
            if z == 0:
                add("bell", t + 11, 59, 0.71, 0.8)
        elif z == 2:
            cut(t, 29, 5.22, 0.07, wide=True)
            for a in (7, 9, 10, 13):
                cut(t + a, 30 if a == 7 else 29, 0.59, up=a % 2)
            motor(t, 29, 6.3, "12>11>5>0")
            kit(t, j, (0, 7, 9, 10, 13), (8,), 2, "rd", crash=True, iron=True)
        else:
            for i, p in enumerate((52, 47, 48, 45)):
                turn(t + i * 8 / 3, p, 1.21, "0>0>-.23")
            for a in (0, 3, 6, 8):
                cut(t + a, 28, 0.54)
            kit(t, j, (0, 3, 6, 8), (8,), 2, end=10)
            if j != 15:
                roll(t + 12, True)
        if j in (4, 5, 12, 13):
            air(t, (59, 66), 9.6, "5>3>0")

    def glass(t, j):
        # Bare pin and slow air; return the three falling octaves over a climbing floor.
        p = (29, 30, 32, 35, 36, 35, 30, 28)[j]
        # Wind the room down from three voices to a single bent note, then break the chord.
        if j < 7:
            chord = (p + 24, p + 31, p + 37) if j < 3 else (p + 31, p + 37) if j < 5 else p + 37
            air(
                t,
                chord,
                (12.5, 10.5, 8.5, 12.5, 8, 6, 3.5)[j],
                "-.33>0>0" if j < 5 else "0>2>5",
                0.39,
            )
        for i, (a, n) in enumerate(((1, 54), (7, 60), (11, 59))):
            if j == 7 and i == 2:
                continue
            pin(t + a, n + (12 if j % 2 == 0 and i == 2 else 0), 2.88 if j < 4 else 1.64, 0.61)
        if j in (1, 3, 5):
            pin(t + 14, 47, 1.21, 0.69)
        if j in (2, 3, 4):
            motor(t, p, 4.16, "0>0>-.22", 0.47)
        if j >= 4:
            add("snap", t + 8, "s", 0.76, 0.54 + 0.08 * (j - 4))
            for a in range(0, 9 if j == 7 else 16, 4 if j < 6 else 2):
                add("link", t + a, "h", 0.39, 0.48 + 0.014 * a)
        if j == 7:
            roll(t + 8.6, True)

    def press(t, j):
        if j in (8, 17):
            # A stop, not a fill: a whole quarter with no new attack.
            for a in (0, 3, 6, 8):
                cut(t + a, 29 if a != 6 else 30, 0.62)
            kit(t, j, (0, 3, 6, 8), (8,), 2, end=10, iron=True)
            turn(t + 10, 41, 1.17, "0>-7>-12")
            return
        z = j if j < 8 else j - 9
        grid = (
            (0, 1, 4, 6, 10, 11, 14),
            (0, 3, 5, 6, 9, 12, 13),
            (0, 2, 3, 6, 8, 10, 13),
            (0, 3, 6, 8, 10, 13),
        )[z % 4]
        for i, a in enumerate(grid):
            p = (29, 29, 30, 36, 29, 28, 35)[i]
            wide = a in (6, 13)
            if i == 2 and z >= 4:
                turn(t + a, p + 12, 0.82, "5>1>0")
            else:
                cut(t + a, p, 1.46 if wide else 0.62, 0.2 if wide else 0.89, up=i % 2, wide=wide)
            if j >= 9 and i in (0, 4):
                motor(t + a, p, 0.79, "7>0>-.3")
        # Let the first nine bars run on the dry wrists. Save the motor for the second drop.
        kit(
            t,
            j,
            grid,
            (8,) if z < 4 else (4, 12),
            2 if z % 2 == 0 else 1,
            "rd",
            crash=z % 4 == 0,
            iron=True,
        )
        if z % 4 == 3:
            roll(t + 12, True)
        if j >= 9:
            air(t, (53, 60, 66) if z < 4 else (52, 59, 65), 10.7, "0>0>-5")
            add("edge", t + 11, 71 if z % 2 == 0 else 65, 3.62, 0.9)

    def finish(t, j):
        if j < 4:
            bite(t, j + 4)
            return
        for i, (a, p) in enumerate(zip(TEETH, PITCH, strict=True)):
            if i == 5:
                turn(t + a, p, 2.05, "0>0>-.07>0", ".88>.52>.18")
            else:
                cut(
                    t + a,
                    p,
                    (1.21, 1.85, 0.83, 1.21, 2.61)[i],
                    0.22 if i in (1, 4) else 0.89,
                    wide=i == 1 and j < 7,
                    up=i % 2,
                )
        kit(t, j, TEETH[:-1], (8,), 2, end=12, iron=j < 7)
        if j in (4, 6):
            turn(t + 1, 42, 2.94, "0>.8>3.3>5>5.08>5")
            turn(t + 7, 48, 0.67)
            turn(t + 11, 47, 0.72)
        if j == 5:
            for i, p in enumerate((45, 48, 47, 52)):
                pin(t + 1 + 4 * i / 3, p, 0.83)

    parts = {
        "bite": bite,
        "missing": missing,
        "pack": pack,
        "crown": crown,
        "ratchet": ratchet,
        "knife": knife,
        "glass": glass,
        "press": press,
        "revolt": lambda t, j: crown(t, j, True),
        "handoff": finish,
    }
    for section, bars in FORM:
        for j in range(bars):
            parts[section](START[section] + j * BAR, j)

    def bite_off(k, t, p, d, art, vel=0.97):
        # Stop the cabinet as well as the string, after the downstroke has spoken.
        if k not in rides:
            rides[k] = [(0, -110)]
        add(k, t, p, d, vel, art)
        for delta, gain in [(-0.071, -110), (-0.003, 0), (d - 0.15, 0), (d + 0.016, -110)]:
            ride(k, t + delta, gain)

    def hollow(k, t, d, gain=-106):
        for delta, v in [(-0.115, 0), (-0.005, gain), (d - 0.09, gain), (d + 0.01, 0)]:
            ride(k, t + delta, v)

    # Ten downstrokes in twenties. Leave the bent replies and the sliding
    # right fifth without a double. Move the sixth string across the pedal.
    for index, step in enumerate(range(0, 192, 20)):
        root = (33, 29, 30)[step // 64]
        at = START["pack"] + step
        span = (1.57, 0.43, 1.16, 0.41, 1.18, 1.17, 0.40, 1.81, 1.61, 0.44)[index]
        bite_off("anvil", at + (0.094 if not index else 0.012), root, span, "^pm=.25^thump")
    # The high F passes to the right. Take Carbon's three holes from 10,
    # cut the old edge away, throw B down the neck, then play 07's five
    # backwards and answer from below in the second half.
    for j in range(16):
        c = START["crown"] + 16 * j
        if j in (0, 4, 8, 12):
            for idx, (a, n) in enumerate(((1, 54), (7, 60), (11, 59))):
                bite_off(
                    "splinter",
                    c + a + 0.014,
                    n + (12 if j == 4 else 0),
                    (0.52, 0.45, 0.38)[idx],
                    "^rust=.91>.44>.13^bend=.06>0>-.07",
                )
        if j in (0, 2, 4, 6):
            hollow("edge", c + (6.18 if not j else 5.99), 9.42, -12)
            high = (66, 72, 63, 66)[j // 2]
            bite_off(
                "jack",
                c + 6.02,
                high,
                0.69 if j in (0, 4) else 1.36,
                "^pm=.08^up=1^tension=-2>0>.15>0",
            )
            bite_off(
                "jack",
                c + 10.015,
                (60, 63, 49, 59)[j // 2],
                0.84 if j in (0, 4) else 1.09,
                "^pm=.29^tension=1.2>.3>0>-.12",
            )
        if j in (1, 3, 5, 7):
            hollow("edge", c, 5.88, -11)
            bite_off("anvil", c + 0.011, (47, 49, 36, 48)[j // 2], 1.1, "^pm=.22^thump")
        if j in (9, 11, 13):
            # Let every second slide keep its whole tail. Start the reply
            # just behind the first bend, then hit the final G on the foot.
            for hand in ("upper", "lower", "chain", "choir"):
                hollow(hand, c + 1.02, 0.36, -14)
            hollow("wrench", c + 1.035, 0.35, -11 if j != 11 else -4)
            if j != 11:
                hollow("wrench", c + 1.91, 0.87, -10 if j == 9 else -18)
            if j == 13:
                for hand in ("choir", "wrench"):
                    hollow(hand, c + 4.82, 0.16, -8)
            for hand in ("edge", "choir"):
                hollow(hand, c + 10.17, 0.8, -16)
            for hand in ("wrench", "chain"):
                hollow(hand, c + 10.55, 0.41, -5 if j == 11 else -3)
            for a, n in zip((0, 2, 5, 8.99, 10.99), (50, 43, 45, 46, 43), strict=True):
                bite_off(
                    "jack" if a in (0, 5, 10.99) else "anvil",
                    c
                    + a
                    + (
                        1.382
                        if a == 0
                        else 0.034
                        if a == 10.99
                        else 0.095
                        if a == 5 and j == 13
                        else 0.013
                    ),
                    n + (-5 if j == 11 else 0),
                    0.36 if a == 0 else 0.34 if a == 8.99 else 0.41 if a == 5 else 0.59,
                    "^pm=.3^up=1",
                )
        if j == 15:
            for part in ("wrench", "upper", "lower", "edge", "choir", "chain"):
                # Bring the air back while the last chord is still playing.
                release = 4.59 if part == "choir" else 7.43
                hollow(part, c + 8.54, release, -106 if part not in ("chain", "wrench") else -7)
            # On the last three strokes, choke the ringing skin with the free hand.
            for start, span, depth in [(14.17, 0.47, -5), (15.07, 0.24, -5), (15.79, 0.19, -8)]:
                hollow("drum", c + start, span, depth)
            bite_off("jack", c + 9.023, 48, 0.39, "^pm=.29^tension=.35>0>0")
            bite_off("anvil", c + 10.021, 47, 0.38, "^pm=.36")
            bite_off("anvil", c + 10.861, 40, 0.28, "^pm=.21")
    # Over Ratchet's square kick, let the vowel climb E to B in three
    # unequal breaths. The right hand catches it and returns five of six.
    latch4 = START["ratchet"] + 8 * BAR
    for offset4, root4, span4 in [(4.141, 2.37, 1.65), (19.04, 4, 2.27), (36.141, 5, 1.63)]:
        bite_off(
            "howl",
            latch4 + offset4,
            40,
            span4,
            f"^bend=0>{root4}>7>7>.09^mouth=.17>.81>.98>.32>.09",
        )
    for turn4 in (0, 1):
        for off4, pitch4, span4 in [
            (6.064, 59, 0.71),
            (8.923, 60, 0.49),
            (10.067, 54, 1.01),
            (13.022, 52, 0.58),
            (16.068, 47, 0.46),
            (19.016, 48, 0.43),
        ]:
            if turn4 and off4 > 18:
                continue
            bite_off(
                "barb",
                latch4 + off4 + 32 * turn4,
                pitch4,
                span4,
                "^pm=.22^up=1^tension=-.37>0>.04"
                if off4 != 10.067
                else "^pm=.1^tension=0>2>4.94>5",
            )
    # One's E B C goes down one octave per answer. The delayed fifth
    # stroke and the last tom roll still get the floor to themselves.
    knife4 = START["knife"]
    for shift4, grid4 in enumerate(
        ((1.79, 3.075, 6.09), (16.11, 18.09, 21.058), (32.09, 39.077, 41.062))
    ):
        for off4, degree4 in zip(grid4, (64, 59, 60), strict=True):
            bite_off(
                "cleaver",
                knife4 + off4,
                degree4 - 12 * shift4,
                0.92 if degree4 == 64 else 0.53,
                "^pm=.26^tension=.16>0>-.08",
            )
    # Glass. Pin lights the wire. On the second pass keep the B under
    # the bow: the missing C goes to the two picking hands on 10.
    glass5 = START["glass"]
    for bar5, key5, span5, curve5 in (
        (0, 71, 3.63, "0>0>.08>.91>1>1"),
        (1, 66, 2.01, "0>.3>4.8>5>5"),
        (2, 64, 3.94, "0>1>1>6>7>7>8>8"),
        (4, 65, 2.42, "0>0>-.1>-1>-1"),
        (5, 59, 1.88, "0>0>.91>1>1>0>0"),
        (6, 54, 1.67, "0>5>5>6>6>6>6>-2>-2"),
    ):
        bite_off(
            "bow",
            glass5 + bar5 * BAR + 11.017,
            key5,
            span5,
            f"^draw={curve5}^bite=.05>.72>.93>.32>.07",
            0.84,
        )
    # Make two passes at the teeth in half time. Break off the C the
    # second time. Then squeeze that wheel into one bar before the roll.
    for pass5, bar5 in enumerate((2, 4, 6)):
        for idx5, (step5, degree5) in enumerate(zip(TEETH, PITCH, strict=True)):
            if pass5 == 1 and idx5 == 3:
                continue
            right5 = (idx5 + pass5) % 2
            # Stay an eighth late until the two hands catch the downbeat.
            # Hold back the last E. Let the hat call that one.
            slot5 = 2 + 2 * step5 if pass5 < 2 else step5 + int(idx5 == 5)
            if pass5 == 1 and idx5 == 1:
                # Wait a sixteenth for the backbeat to clear.
                slot5 += 1
            t5 = glass5 + bar5 * BAR + slot5
            drag5 = "0>0>-.09" if idx5 != 5 else ".13>0>0>-1"
            bite_off(
                "slip" if right5 else "grip",
                t5 + 0.023,
                degree5 + (24 if pass5 == 0 else 12),
                0.18
                if pass5 == 2 and idx5 in (0, 2)
                else (0.65, 0.42, 0.57, 0.63, 0.34, 0.76)[idx5],
                f"^pm={0.81 - 0.121 * idx5:.3f}^up={right5}^wrist5={drag5}",
            )
    # Press. Give the moving G flat to the other hand. Open the distance
    # between the two wrists until the fourth takes the whole middle beat.
    for drop6 in (0, 1):
        start6 = START["press"] + 9 * BAR * drop6
        for row6, (pick6, tail6) in enumerate(((4, 14), (5, 13), (3, 13))):
            c6 = start6 + BAR * row6
            right6 = (row6 + drop6) % 2
            key6, other6 = (("punch", "die"), ("die", "punch"))[right6]
            for k6 in ("upper", "lower"):
                hollow(k6, c6 + pick6, 0.86, -4)
                hollow(k6, c6 + tail6, 1.89, -3)
            bite_off(key6, c6 + pick6 + 0.029, 42, 0.61, "^pm=.65^up=1^throw=.26>0>-.08")
            bite_off(
                other6,
                c6 + tail6 + 0.052,
                47,
                (1.39, 0.34, 0.29)[row6],
                "^pm=.17^up=0^throw=0>0>.18",
            )
            if drop6:
                hollow("edge", c6 + 10.94, 4.42, -7)
                bite_off(
                    "vent",
                    c6 + tail6 + 0.082,
                    71,
                    (1.27, 0.61, 0.37)[row6],
                    "^breath=.21>.98>.43>.1^lift=0>0>1>.9"
                    if row6 != 2
                    else "^breath=.61>.21^lift=0>0",
                )
        # Ignore the pick on eight, not the snare. The other song will
        # turn this rising fourth upside down and stretch it by one slot.
        c6 = start6 + 2 * BAR
        for k6 in ("upper", "lower", "chain"):
            hollow(k6, c6 + 6, 6.84, -1.9 if k6 != "chain" else -0.5)
        bite_off(
            "punch", c6 + 6.018, 42, 1.54 if drop6 else 1.36, "^pm=.13^up=0^throw=.04>0>0>0>.16"
        )
        bite_off("die", c6 + 10.037, 47, 1.32, "^pm=.08^up=1^throw=.17>0>-.1")
        if drop6:
            hollow("motor", c6 + 7.92, 1.26, -4)
            bite_off(
                "vent", c6 + 6.074, 66, 3.47, "^breath=.54>.17>.08>.11>.92>.18^lift=0>0>0>1>4>5"
            )
        c6 += BAR
        for k6 in ("upper", "lower", "chain"):
            hollow(k6, c6, 5.74, -1.35 if k6 != "chain" else -0.3)
            if drop6:
                hollow(k6, c6 + 7.88, 3.76, -1.8 if k6 != "chain" else -0.6)
            else:
                hollow(k6, c6 + 5.96, 1.91, -4.8 if k6 != "chain" else -5)
        # Floor sends the B back to F sharp on eight. Wait two more
        # slots to answer on the low E, then hand the roll to the toms.
        reply6 = ((0, 48), (3, 47), (8, 42), (10, 40)) if drop6 else ((0, 48), (3, 47), (6, 40))
        for j6, (step6, pitch6) in enumerate(reply6):
            key6 = ("die", "punch", "die", "punch")[j6]
            bite_off(
                key6,
                c6 + step6 + 0.026,
                pitch6,
                (1.51, 0.89, 1.43 if drop6 else 1.68, 1.26)[j6],
                f"^pm={0.22 if j6 != 1 else 0.58}^up={j6 % 2}^throw=.12>0>0",
            )
        if drop6:
            bite_off("vent", c6 + 0.061, 72, 2.38, "^breath=.1>.83>.33>.12^lift=0>0>-1>-1")
    tracks = []
    for k, events in notes.items():
        patch, gain, pan, fx = rig[k]
        score = []
        cur = 0
        for t, d, token in sorted(events + [(END, 0, "")]):
            assert t >= cur - 1e-6, (k, cur, t, token)
            if t > cur + 1e-6:
                score.append(f"R/{(t - cur) / 4:.9f}b")
            if token:
                score.append(token)
            cur = t + d
        tracks.append(
            {
                "name": k,
                "patch": patch,
                "gain": f"{gain}dB",
                "pan": pan,
                "score": " ".join(score),
                "fx": fx,
            }
        )
        if k in rides:
            points = sorted(rides[k])
            assert len({x for x, _ in points}) == len(points)
            tracks[-1]["auto"] = {"jaw": {"points": [[f"{x / 4:.8f}b", v] for x, v in points]}}
            tracks[-1]["fx"] = [
                *fx,
                {
                    "type": "gain",
                    "gain": {"value": "0dB", "mod": [{"src": "auto.jaw", "amount": 1}]},
                },
            ]
    return {
        "meta": {
            "title": "A Thousand Teeth",
            "artist": "chirpers",
            "album": "Rated for Violence",
            "track": 9,
        },
        "about": "The jaw slips one tooth on every turn. Catch the last E below.",
        "tempo": BPM,
        "event_stable": True,
        "tail": "0s",
        "ceiling": "-1.25dB",
        "tracks": tracks,
        "master": {
            "auto": {
                "entry": {
                    "points": [
                        ["0b", 1],
                        [f"{(2 * BAR - 0.89) / 4:.8f}b", 1],
                        [f"{(2 * BAR - 0.22) / 4:.8f}b", 0],
                    ]
                },
                "room": {
                    "points": [
                        [f"{i / 4:.8f}b", v]
                        for i, v in [
                            (0, 0),
                            (START["glass"] - 0.5, 0),
                            (START["glass"], 0.57),
                            (START["glass"] + 3 * BAR, 1),
                            (START["press"] - 4, 1),
                            (START["press"] - 0.5, 0),
                        ]
                    ]
                },
                "cut": {
                    "points": [["0b", 0], [f"{(END - 0.69) / 4}b", 0], [f"{(END - 0.48) / 4}b", 1]]
                },
            },
            "fx": [
                "hp cutoff=28",
                "compressor threshold=-15dB ratio=1.8 attack=22ms release=89ms makeup=2dB",
                "gain gain=4dB",
                "limiter ceiling=-1.55dB release=64ms",
                "gain gain=2.15dB",
                {
                    "type": "gain",
                    "gain": {"value": "0dB", "mod": [{"src": "auto.entry", "amount": -2.65}]},
                },
                {
                    "type": "gain",
                    "gain": {"value": "0dB", "mod": [{"src": "auto.room", "amount": -5.1}]},
                },
                {
                    "type": "gain",
                    "gain": {"value": "0dB", "mod": [{"src": "auto.cut", "amount": -120}]},
                },
            ],
        },
    }


if __name__ == "__main__":
    target = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).resolve().parents[3] / "songs/chirpers17-t9.yaml"
    )
    target.write_text(json.dumps(song(), indent=2, ensure_ascii=False) + "\n")
