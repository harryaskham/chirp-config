"""Rated for Violence 01 — Kill the Flywheel. Everything counted from the first pick."""

import itertools
import json
import math
import sys
from collections import defaultdict
from pathlib import Path

BPM = 148
BAR = 16  # sixteenths
FORM = [
    ("ignition", 8),
    ("piston", 16),
    ("clamps", 8),
    ("sky", 12),
    ("shear", 16),
    ("slip", 8),
    ("coast", 8),
    ("restart", 8),
    ("press", 12),
    ("burn", 16),
    ("brake", 8),
]
START = {}
END = 0
for label, bars in FORM:
    START[label] = END
    END += bars * BAR

HOOK = (0, 2, 5, 10)
ROOT = (0, 0, 1, 0)
SPLIT = (0, 2, 5, 8, 11)
SKY = (0, 8, 3, 1)


def key(n):
    return ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "G#", "A", "Bb", "B"][n % 12] + str(
        n // 12 - 1
    )


def mod(src, base, d):
    return {"value": base, "mod": [{"src": src, "amount": d}]}


def curve(pairs):
    return {"points": [[f"{t / 4:.8f}b", v] for t, v in pairs]}


def score(rows):
    words = []
    end = 0
    for t, p, d, v in sorted(rows):
        start = round(t / 4, 8)
        stop = round((t + d) / 4, 8)
        if start < end or stop <= start or stop > END / 4:
            raise ValueError((p, start, stop, end))
        if start > end:
            words.append(f"R/{start - end:.9g}b")
        note, mark, expr = p.partition("^")
        words.append(f"{note}/{stop - start:.9g}b@{v:.4f}{mark}{expr}")
        end = stop
    if end < END / 4:
        words.append(f"R/{END / 4 - end:.9g}b")
    return " ".join(words)


def axle(right):
    # Pick distance, winding and pickup aperture are not pan controls.
    pick, pu, coil, stiff = (0.144, 0.119, 0.39, 0.274) if right else (0.091, 0.074, 0.27, 0.342)
    return {
        "extends": (
            f"m8 layers.0.pick={pick} layers.0.pickup={pu} "
            f"layers.0.coil={coil} layers.0.stiff={stiff}"
        ),
        "play": {
            "gate": 1,
            "strum": "2ms" if right else "4ms",
            "humanize": {"time": "0ms", "vel": 0},
        },
        "gain": "0dB",
        "fx": [],
    }


def cabinet(right):
    first, other = (
        ("darth-genocider", "cookie-monster") if right else ("kitten-slayer", "darth-genocider")
    )
    return [
        "hp cutoff=49",
        {
            "type": "pedal",
            "kind": "screamer",
            "drive": 0.12,
            "tone": 0.48 if right else 0.61,
            "bass": 0.32,
            "level": "2dB",
            "mix": 0.64,
        },
        {
            "type": "amp",
            "model": "nolly" if right else "5150",
            "gain": 0.69 if right else 0.74,
            "tight": 99 if right else 116,
            "ts": 0.24,
            "boost": "3.5dB",
            "bass": 0.53,
            "mid": 0.64 if right else 0.58,
            "treble": 0.51,
            "presence": 0.57,
            "resonance": 0.62,
            "sag": 0.26 if right else 0.17,
            "bloom": 0.27,
            "triode": True,
            "blocking": 0.21,
            "nfb": 0.38,
            "speaker": 94 if right else 111,
            "damping": 0.44,
        },
        {
            "type": "ir",
            "file": "jester/" + first,
            "blend_file": "jester/" + other,
            "blend": 0.29,
            "length": "95ms",
            "breakup": 0.28,
            "room": 0.045,
        },
        "width width=0",
        "hp cutoff=69",
        "filter kind=peak cutoff=638 q=.91 gain=-3.7dB",
        "filter kind=peak cutoff=177 q=1.3 gain=2.2dB",
        "filter kind=peak cutoff=2900 q=1.2 gain=-2dB",
        "lp cutoff=9170",
        "gate threshold=-52dB attack=.35ms hold=13ms release=31ms",
    ]


def rotor():
    # Keep the shaft in tune. The smaller wheel runs faster inside its cycle.
    return {
        "play": {"gate": 1},
        "synth": {
            "layers": [
                {"name": "shaft", "wave": "sine", "level": "-4dB"},
                {"wave": "saw", "sync": "shaft", "semi": mod("expr.load", 4, 21), "level": "-6dB"},
                {
                    "wave": "pulse",
                    "ratio": 2.004,
                    "width": mod("expr.load", 0.47, -0.34),
                    "level": "-12dB",
                },
            ],
            "pitch": mod("expr.pull", 0, 1),
            "amp": "a=4ms d=143ms s=.78 r=39ms",
            "filters": [{"kind": "lp", "cutoff": mod("expr.load", 490, 3.1), "q": 1.18}],
        },
    }


def build():
    events = defaultdict(list)
    teeth = []
    air = []

    def hit(name, t, p, d, v):
        events[name].append((t, p, d, v))

    def horn(t, p, d, rise=0, v=0.85):
        # The rotary alarm catches halfway, then hauls into the top note.
        slide = f"0>{0.13 * rise:.3f}>{0.62 * rise:.3f}>{rise}>%s" % round(rise - 0.07, 3)
        hit("rotor", t, key(53 + p) + f"^pull={slide}^load=.11>.81>.38>.97>.53", d, v)

    def grind(t, p, d, pull):
        # One octave below the alarm, open the teeth late in the bend.
        bend = f"0>0>0>{pull * 0.28:.2f}>{pull * 0.83:.2f}>{pull}>{pull}>%s" % round(pull - 0.16, 2)
        hit("rotor", t, key(41 + p) + f"^pull={bend}^load=.22>.17>.28>.39>.63>.57>.42>.31", d, 0.98)

    def saw(t, p, d, up=False):
        # The alarm hands its last two notes to the low strings.
        hit("rasp", t, key(p) + "," + key(p + 7) + f"^pm=.065^up={int(up)}^thump", d, 0.94)

    def steal(t, p, d, pull=0, up=False, v=0.94):
        # Bend behind the beat and settle a shade under pitch before the next pick.
        if pull:
            bend = f"0>0>{pull * 0.22:.2f}>{pull:.2f}>{pull - 0.04:.2f}>{pull:.2f}"
        else:
            bend = "-.17>.08>0>0>-.04"
        hit("hook", t + 0.037, key(p) + f"^haul={bend}^up={int(up)}^pm=.036", d, v)

    def answer(t, high=False, clipped=False):
        # B C F: two close picks and a leap. Bring the C back to B by hand.
        lift = 12 if high else 0
        for x, p, d, pull in ((0, 71, 1.25, 0), (2, 72, 1.56, -1), (5, 77, 4.51, 0)):
            if clipped and x == 2:
                d = 0.67
            steal(t + x, p + lift, d, pull, x == 2)

    def low(b, up=False, hold=False):
        # B C F gets a second answer in the bass. Keep the last F open.
        for x, p, d in ((0, 35, 0.77), (2, 36, 2.37 if hold else 0.85), (5, 41, 1.66)):
            hit(
                "drive",
                b + x + 0.014,
                key(p + (12 if up else 0)) + ("^pop^pm=.09" if x == 5 else "^pm=.43"),
                d,
                0.94,
            )

    def rake(t, back=False):
        # A dead stroke with the hand travelling up the wound string.
        # Recut the pick into a decelerating trail across the stereo field.
        for h, name in enumerate(("jaw", "pawl")):
            hit(
                name, t + 0.043 * h, key(41 if h else 29) + "^move^thump^dead^pm=.31^up", 0.55, 0.91
            )
        for i, at in enumerate((0.65, 0.97, 1.36, 1.9, 2.61, 3.48)):
            reverse = back != (i % 2 == 1)
            teeth.append(
                {
                    "at": f"{(t + at) / 4:.9f}b",
                    "from": f"{(t + (0.38 if reverse else 0.04)) / 4:.9f}b",
                    "len": f"{(0.24 + 0.038 * i) / 4:.9f}b",
                    "speed": (-1 if reverse else 1) * 2 ** ((7 - i * 2) / 12),
                    "pitch": 7 - i * 2,
                    "level": 2.84,
                    "pan": (0.76 - 0.29 * i) * (-1 if back else 1),
                    "fade": "3ms",
                }
            )

    flashes = [[(0, 0)], [(0, 0)]]

    def sparks(t, start, stop, back=False):
        # One pinch per player. Feed the left pick into the bearing and spin it down.
        for i, p in enumerate((start, stop)):
            right = bool(i) != back
            pick = t + i + 0.038 * right
            # Push the pinched string forward, then clamp it before the other wrist answers.
            end = 0.41 if not i else 0.67
            flashes[right].extend(
                [
                    (pick - 0.16, 0),
                    (pick - 0.02, 0.86 if not i else 1),
                    (pick + end, 0.68),
                    (pick + end + 0.12, 0),
                ]
            )
            hit(
                "pawl" if right else "jaw",
                pick,
                key(p) + "^ph^pm=.057" + ("^up" if i else ""),
                0.41 if not i else 0.67,
                0.98,
            )
            if not right:
                teeth.append(
                    {
                        "at": f"{(t + 1.52) / 4:.9f}b",
                        "from": f"{(pick + 0.31) / 4:.9f}b",
                        "len": f"{0.36 / 4:.9f}b",
                        "speed": -(2 ** (-5 / 12)),
                        "pitch": -5,
                        "pan": 0.18 if back else -0.18,
                        "level": 2.23,
                        "fade": "3ms",
                    }
                )

    throw = [(0, 0.5)]

    def across(t, p, back=False, short=False):
        # Hold the high B still. Let the return spring overshoot the other stop.
        for i, n in enumerate((71, p)):
            q = t + i
            side = 0.93 if bool(i) != back else 0.07
            d = 0.49 if not i or short else 1.18
            throw.extend([(q - 0.08, side), (q + d * 0.54, side), (q + d * 0.94, 0.5)])
            bend = "0>0>0" if not i else "1.7>.38>-.27>.12>0>-.11"
            load = ".1>.78>.4>.13" if not i else ".1>.96>.42>.81>.36>.18"
            hit("spring", q, key(n) + f"^pull={bend}^load={load}", d, 0.89 if not i else 0.99)

    def tooth(t, off, n, units, role, accent=False, *, bass=True):
        # Off the nut, hand down, hand back. Keep pick noise through the gap.
        p = 29 + n
        wide = role in ("open", "lift")
        dead = role == "dead"
        v = 0.46 if dead else 0.96 if accent else 0.79
        for i, name in enumerate(("jaw", "pawl")):
            lag = (0.031 + 0.035 * math.sin(t * 0.71)) if i else 0.019 * math.sin(t * 0.41)
            if t == 0:
                lag = 0.048 * i
            vel = v + (0.041 * math.sin(t * 0.73 + i * 2.1) if t else -0.035 * i)
            chord = key(p)
            if wide:
                chord += "," + key(p + 7 + (5 if i and role == "lift" else 0))
            pm = 0.06 if wide else 0.89 + 0.074 * math.cos(t * 1.63 + i)
            if (
                (t < START["clamps"] or START["press"] <= t < START["burn"])
                and not wide
                and not dead
            ):
                pm = (
                    (0.15, 0.49, 0.23, 0.57)[int(t // BAR + i + off) % 4]
                    if off in (5, 10)
                    else 0.54 + 0.24 * math.cos(t * 0.81 + 1.6 * i)
                )
            if label == "slip" and j == 5 and off == 5 and i:
                # Stay open on the left. Catch two quiet dead strokes
                # on the right a hair after the heel, then lift again.
                hit(name, t + lag, chord + "^pm=.07", 3.63, 0.97)
                for x, up in [(5.081, 0), (6.57, 1)]:
                    hit(name, t + x, key(p) + f"^up={up}^dead^pm=.18^thump", 0.49, 0.89)
                continue
            if t < 4 * BAR and off == 2:
                # The second F bites twice: one open string rings against
                # a hard upstroke. Catch its winding on the way down.
                cycle = int(t // BAR)
                ring = i == cycle % 2
                expr = "^pm=.054" if ring else "^pm=.73^up^thump"
                hit(name, t + lag, chord + expr, (1.64 if ring else 0.46), 0.99 if ring else 0.94)
                if not ring:
                    if cycle == 3:
                        hit(name, t + 0.59, key(29) + "^up^pm=.17", 0.93, 0.96)
                    else:
                        hit(
                            name,
                            t + 0.59,
                            key(41) + "^dead^move^up^pm=.24",
                            0.55,
                            (0.96, 0.56, 0.79)[cycle],
                        )
                if not i:
                    sweep = ((4, -3, -10), (-4,), (-1, -8), (-5, -7, -12))[cycle]
                    for q, shift in enumerate(sweep):
                        teeth.append(
                            {
                                "at": f"{(t + 0.49 + q * 0.37) / 4:.9f}b",
                                "from": f"{(t + 0.03 + q * 0.08) / 4:.9f}b",
                                "len": f"{0.32 / 4:.9f}b",
                                "speed": 2 ** (shift / 12),
                                "pitch": shift,
                                "level": (2.18, 1.34, 1.74, 1.93)[cycle] - 0.24 * q,
                                "pan": (0.78 - 0.22 * q) * (1 if ring else -1),
                                "fade": "2ms",
                            }
                        )
                continue
            if label == "sky" and j in (0, 2) and off == 0:
                # The foot sets off the ratchet. Short low pick an entire
                # sixteenth later, fifth on the upstroke, then the octave.
                # The players exchange the figure under the second bend.
                if i != j // 2:
                    hit(name, t + 1.01, key(p) + "^pm=.71^thump", 0.51, 0.99)
                    hit(name, t + 3.03, key(p) + "," + key(p + 12) + "^pm=.13^thump", 2.19, 0.91)
                else:
                    hit(name, t + 1.88, key(p) + "," + key(p + 7) + "^pm=.07^up^thump", 5.35, 0.98)
                continue
            if label == "sky" and j == 2 and off == 6:
                if not i:
                    hit(name, t + lag, "F1^pm=.23^up^thump", 1.12, 0.98)
                continue
            if label == "sky" and j < 4:
                # One hand lets the fifth grind under the bend to just
                # short of the backbeat. The other catches the foot.
                if i == j % 2 and off in (0, 6):
                    if off == 0:
                        hit(
                            name,
                            t + lag,
                            key(p) + "," + key(p + 7) + "^pm=.12^thump",
                            4.87 if j % 2 else 7.23,
                            vel,
                        )
                    continue
                if off == 6:
                    hit(name, t + lag, "F1^pm=.23^up^thump", 1.12, 0.98)
                    continue
            if label == "burn" and j < 8:
                # The first hand holds the chord while the other chews three
                # low Fs. At the half bar the chord changes hands. Two picks
                # answer the three, with the last one locked to the foot.
                lead = j // 2 % 2
                if off in (0, 8):
                    held = i == (lead if off == 0 else 1 - lead)
                    span = (6.86 if off == 0 else 5.84) if held else 2.27
                    if j in (1, 3) and off == 0:
                        # Let the fifth hang over all three low picks on the first pass.
                        span = (7.21 if j == 1 else 1.53) if held else 1.05
                    if j == 2 and held and off == 0:
                        span = 4.38
                    if j in (5, 6) and off == 0:
                        span = 0.83
                    if j == 5 and off == 8 and held:
                        # Take the right wrist off the fifth. Walk the bottom
                        # string under the left hand in three falling steps.
                        hit(name, t + lag, chord + "^pm=.12^thump", 1.43, vel)
                        hit(name, t + 2 + lag, "C2^pm=.48^up", 0.78, 0.95)
                        hit(name, t + 4.037, "B1^pm=.21^thump", 0.68, 0.98)
                        hit(name, t + 5.034, "G#1^pm=.08^up^thump", 0.88, 0.98)
                        continue
                    if j == 4 and not held and off == 0:
                        span = 1.62
                    if off == 0 and j == 2:
                        # Land the first chord square. On the echo set the
                        # ratchet against the three low Fs.
                        # Catch the high hook on the rising fifth this time.
                        if held:
                            hit(
                                name,
                                t + 1.88,
                                key(p) + "," + key(p + 7) + "^pm=.07^up^thump",
                                span - 1.88,
                                vel,
                            )
                        else:
                            hit(name, t + 1.01, key(p) + "^pm=.71^thump", 0.51, 0.99)
                        continue
                    hit(name, t + lag, chord + "^pm=.08", span, vel)
                elif off == 6 and i != lead:
                    if j == 4:
                        # Steal the alarm's B three octaves down. Keep
                        # the other wrist holding F across the change.
                        hit(name, t - 4 + lag, "B1,F#2^pm=.12^thump", 1.27, 0.99)
                    else:
                        hit(name, t - 3 + lag, "F1^pm=.56^thump", 1.38, 0.92)
                    hit(name, t - 1 + lag, "F1^pm=.84^up", 0.49, 0.87)
                    # Flick the third F up on the open string, before the hand swap.
                    if j != 2:
                        flick = "F1^pm=.04^up^thump" if j < 2 else "F1^pm=.27^thump"
                        hit(name, t + lag, flick, 1.58 if j < 2 else 1.18, 0.98)
                elif off == 6 and j == 2:
                    hit(name, t + lag, "F1^pm=.04^up^thump", 1.58, 0.98)
                elif off == 13 and i == lead:
                    hit(name, t - 2 + lag, "F1^pm=.51^up", 0.78, 0.91)
                    hit(name, t + lag, "F1^pm=.32^thump", 0.54 if j >= 4 else 1.32, 0.98)
                continue
            expr = f"^pm={pm:.3f}^up={int(off % 4 in (1, 2))}"
            if dead:
                expr += "^dead"
            hit(name, t + lag, chord + expr, units * (1 - 0.041 * i), vel)
        if not dead and bass and label == "burn" and j < 4 and off == 0:
            # Across the first four chords the root drops out of the way:
            # two dry bass attacks alternate with one open stroke on F.
            if j == 2:
                # Let the foot set the spring. Flick the low octave up
                # in the gap before the dry pick, then roll down to F.
                hit("drive", t + 0.014, "G#1^pm=.36", 0.41, 0.94)
                hit("drive", t + 0.56, "G#2^pm=.08^pop=.96", 0.93, 0.99)
                hit("drive", t + 1.67, "G1^pm=.24^pop=.47", 0.91, 0.94)
            else:
                hit("drive", t + 0.014, key(p) + "^pm=.53", 1.43 if j % 2 else 2.45, 0.97)
            if j == 2:
                hit("drive", t + 3.014, "F1^pm=.08^pop=.51", 2.18, 0.97)
                hit("inverter", t + 3.073, "F2^oil=.8>.34>.13>.19>.84>.33>.08", 2.34, 0.93)
            elif j == 0:
                hit("drive", t + 3.014, "F1^pm=.59", 0.96, 0.96)
                hit("drive", t + 5.014, "F1^pm=.74", 0.46, 0.88)
                hit("inverter", t + 3.073, "F2^oil=.93>.71>.42>.14", 0.87, 0.96)
                hit("inverter", t + 5.073, "F3^oil=.87>.54>.13", 0.41, 0.86)
            bass = False
        if not dead and label == "burn" and j in (1, 3) and off == 0:
            # Let the first low F run under the upstroke. Lift the hand
            # before the third pick so the foot can land on its own.
            hold = 2.61 if j == 1 else 1.94
            hit("drive", t + 3.014, "F1^pm=.18^pop=.53", hold, 0.94)
            # The folded octave opens into the second stroke, not the first.
            oil = ".23>.44>.67>.34>.27>.51>.94>.16" if j == 1 else ".22>.71>.37>.29>.87>.08"
            hit("inverter", t + 3.073, "F2^oil=" + oil, hold - 0.09, 0.93)
            if j == 3:
                # Answer the sprung octave with two short descending
                # teeth on the folded synth. Release before the horn.
                hit("inverter", t + 5.04, "F3^oil=.37>.91>.52>.08", 0.39, 0.91)
                hit("inverter", t + 6.05, "C3^oil=.87>.52>.38>.09", 0.83, 0.98)
        if not dead and bass and label == "burn" and j in (1, 2, 3) and off in (6, 8, 13):
            # While the pick trades sides, carry a low pedal through
            # its rests. Change the last note on the third pass.
            span = {6: 1.04 if j == 2 else 1.29, 8: 3.93, 13: 2.11}[off]
            pitch = key(p) if off != 13 or j != 3 else "F#1"
            # In the last gallop the kick comes through on its own
            # before the F catches up with the left hand.
            delay = 0.17 if j == 3 and off == 6 else 0.014
            hit("drive", t + delay, pitch + "^pm=.12^pop=.37", span - (delay - 0.014), 0.94)
            bass = False
        if not dead and bass:
            hit(
                "drive",
                t + 0.014,
                key(p) + ("^pm=.13" if wide else "^pm=.68"),
                units + 0.024,
                0.92 if accent else 0.74,
            )
        if role in ("lift", "lock"):
            # A rectified clone of the low F isn't a bass line: give the
            # inverter the octave and let the pick carry the fundamental.
            if label == "burn" and j < 8:
                spin = 1.48 if j in (1, 3) else 0.74 if j in (5, 6) else 7.64
                if j in (0, 2):
                    spin = 2.43
                if j == 4:
                    # Open the folder behind the snare. Echo the
                    # second bass note with a short, higher C.
                    spin = 3.58
                    hit("inverter", t + 4.17, "C4^oil=.99>.96>.53>.26>.83>.11", 1.23, 0.98)
                    hit("inverter", t + 6.11, "F2^oil=.94>.46>.17>.07", 1.49, 0.88)
                hit("inverter", t, key(p + 12) + "^oil=.92>.61>.13>.42>.93>.16", spin, 0.85)
            else:
                hit("inverter", t, key(p + 12) + "^oil=.92>.61>.13", units, 0.9 if accent else 0.71)

    def strike(t, duration, reverse=False):
        # Catch the tooth of a real pick and turn it into a second rotor.
        for i in range(6):
            semi = (0, 1, 3, 5, 6, 6)[i]
            speed = 2 ** (semi / 12)
            rev = reverse != (i % 3 == 2)
            start = t + (i + 0.0) * duration / 6
            offset = 0.47 if rev else 0.16
            teeth.append(
                {
                    "at": f"{start / 4:.9f}b",
                    "from": f"{(t - 2 + offset) / 4:.9f}b",
                    "len": f"{duration / 6 * 0.92 / 4:.9f}b",
                    "speed": -speed if rev else speed,
                    "pitch": semi,
                    "fade": "3ms",
                    "level": 1.75 if rev else 1.3,
                    "pan": (-1) ** i * (0.27 + i * 0.11),
                }
            )

    def drums(b, j, section, kicks, fill=False):
        if section == "shear" and 7 <= j <= 10:
            for x in kicks:
                hit("boot", b + x, "k", 0.51, 0.95 if x in (0, 8) else 0.81)
            hit("crack", b + 8.054, "rs" if j == 10 else "s", 0.63, 0.87)
            for x, tom in [(4, "ft"), (12, "ft2"), (14, "t2")] if j in (7, 9) else [(4, "t2")]:
                hit("shell", b + x + 0.07, tom, 0.93, 0.78)
            return
        fast = section in ("shear", "burn")
        slow = section in ("press", "slip")
        if section == "burn" and j in (1, 2, 3, 7):
            kicks = [*kicks, 3, 5]
        if section == "slip" and j == 5:
            kicks = [*kicks, 10, 11.5]
        for x in sorted(set(kicks)):
            hit("boot", b + x, "k", 0.51, 0.97 if x % 4 == 0 else 0.86)
        for x in [4, 12] if fast else [8]:
            if section == "slip" and j == 5:
                hit("shell", b + x + 0.024, "ft2", 0.81, 0.97)
                hit("crack", b + x + 0.054, "rs", 0.43, 0.83)
            else:
                hit("crack", b + x + 0.054, "s" if j % 4 != 3 else "rs", 0.68, 0.98)
        if j % 4 == 1 and not slow:
            hit("crack", b + 14.84, "g", 0.47, 0.47)
        for x in range(0, 16, 2 if fast or section == "piston" else 4):
            if fill and x >= 10:
                continue
            bell = "x" if slow else "rd" if fast else "hh"
            voice = (
                ("c" if (j // 4) % 2 == 0 else "x")
                if x == 0 and j % 4 == 0
                else ("h" if x % 4 else bell)
            )
            if section == "burn" and j < 8:
                # First crash hangs. The wrist catches the top of the gallop,
                # then two dry hats step aside for the spring.
                if x == 0 and j in (0, 4):
                    hit("iron", b + 0.011, voice, 0.69, 0.84)
                elif x in ((4, 12) if j in (5, 6) else (0, 6, 8, 12)):
                    hit("iron", b + x + 0.033, "h" if x != 8 else "hh", 0.54, 0.64)
                continue
            if section == "slip" and 3 <= j <= 6:
                # Catch the crash with one hand. A narrow pick takes over.
                if (j, x) in ((3, 0), (4, 0), (4, 12), (5, 4), (6, 0)):
                    hit("iron", b + x + 0.011, "x" if x == 0 else "h", 0.57, 0.78)
                continue
            if section == "press":
                # The first crash hangs. Catch the second with the heel of the hand.
                metal = (
                    {0: "c", 4: "x"},
                    {0: "h", 12: "hh"},
                    {0: "x", 4: "h", 12: "h"},
                    {0: "hh"},
                )[j % 4]
                if x in metal and not (j == 6 and x == 12):
                    hit(
                        "iron",
                        b + x + 0.011,
                        metal[x],
                        0.69,
                        0.92 if not x and j % 4 == 0 else 0.71,
                    )
                continue
            hit("iron", b + x + (0.065 if x % 4 else 0.011), voice, 0.69, 0.52 if x % 4 else 0.84)
        if fill:
            for i, p in enumerate(("t1", "t2", "ft", "ft2")):
                hit("shell", b + 11 + 1.25 * i, p, 0.72, 0.72 + i * 0.07)

    for label, count in FORM:
        for j in range(count):
            b = START[label] + j * BAR
            turn = j % 4
            last = j == count - 1
            air.append(
                (b, 1 if label in ("sky", "coast", "burn") else 0.13 if label == "press" else 0.45)
            )
            if label == "coast":
                # The contactor is open. Reap the last pick below. The
                # generator whine and the feet know the old tempo.
                if j == 1:
                    horn(b, 6, BAR * 0.78, -1, 0.54)
                elif j in (2, 4):
                    horn(b, (6, 3, 1)[j // 2], 1.6 * BAR, -1, 0.54)
                if j >= 4:
                    for x in range(0, 16, 4):
                        hit("shell", b + x, "ft2" if x == 0 else "ft", 0.58, 0.52 + 0.05 * (j - 4))
                continue
            if label == "restart":
                count_in = min(4, j + 1) if j < 6 else (3 if j == 6 else 1)
                for i, x in enumerate(HOOK[:count_in]):
                    hit("inverter", b + x, key(41 + ROOT[i]) + "^oil=.16>.94>.2", 0.93, 0.82)
                    # Let the boots disappear as the snare comes in.
                    if 2 <= j <= 3 or j in (4, 5) and not x:
                        hit("boot", b + x, "k", 0.48, 0.86)
                if j >= 4:
                    # Four, six, an answering roll, then four falling blows.
                    for x in (
                        (0, 4, 8, 12),
                        (0, 4, 7, 8, 12, 14),
                        tuple(range(16)),
                        (0, 2, 3, 5),
                    )[j - 4]:
                        hit(
                            "crack",
                            b + x,
                            "s",
                            0.55,
                            (0.48 + 0.09 * (j - 4) + 0.011 * x if not last else 0.91 - 0.069 * x),
                        )
                if j == 4:
                    horn(b, 0, BAR * 1.81, 6, 0.87)
                if j == 6:
                    # The string picks up the rotor on its top B, pulling it to C.
                    steal(b, 71, BAR * 0.94, 1)
                if last:
                    hit("iron", b + 7, "st", 0.5, 0.93)
                continue
            if label == "press":
                # The audience gets a whole half-bar to answer each pair.
                pat = [(0, 0, 1.56, "lock"), (4, 0, 1.04, "lock"), (10, 1, 2.9, "open")]
                if turn == 1:
                    pat = [(0, 0, 2.3, "lock"), (6, 6, 5.4, "lift")]
                    if j == 1:
                        # Let the first answer lean against the continuing low F.
                        pat[0] = (0, 0, 5.36, "open")
                if turn == 2:
                    pat = [(x, ROOT[i], 0.9 if i < 3 else 2.2, "lock") for i, x in enumerate(HOOK)]
                    if j == 6:
                        # Open the bottom F into fifth and octave. Stop both before the next pair.
                        pat[-1] = (10, 0, 5.48, "lift")
                if turn == 3:
                    pat = [(0, 0, 1.25, "lock"), (2, 0, 0.82, "lock"), (5, 1, 1.24, "lock")]
                if j in (0, 4, 8):
                    # Answer each pair with a higher, shorter retort.
                    steal(b + 6, (65, 71, 72)[j // 4], 3.2, (6, 1, -1)[j // 4])
                if turn == 1:
                    # Two quick slips of the motor, then the high string answers back.
                    p = (0, 6, 7)[j // 4]
                    horn(b + 7.85, p, 1.47, 0.31, 0.89)
                    horn(b + 9.91, p, 1.72, (6, 1, -1)[j // 4], 0.94)
                    steal(b + 12.21, (71, 72, 71)[j // 4], 2.82, (-6, -1, 1)[j // 4], True, 0.99)
                elif turn == 3:
                    if j == 3:
                        horn(b + 8, 6, 6.9, -6)
                    else:
                        steal(b + 7, 72, 2.7, -1)
                        steal(b + 10, 65, 3.6, 0, True)
                if j == 10:
                    answer(b + 5)
                if j in (0, 4, 8):
                    # Three missing fourth notes. The first is a foot, then string with it.
                    if j == 0:
                        hit("boot", b + 14, "k", 0.61, 0.82)
                    else:
                        pat.append((14, 6 if j == 4 else 0, 1.21, "lock"))
                if turn == 3:
                    if j == 11:
                        # Drop the band out, save the backbeat for a scrape into the return.
                        pat = []
                        rake(b + 12, True)
                    else:
                        low(b + 8, j == 7)
                if turn == 1:
                    pat[-1] = (6, 6, 1.31, "lift")
                    pat.append((10, 6, 3.2, "open"))
            elif label in ("sky", "burn"):
                root = SKY[turn]
                if label == "sky" and turn in (1, 3):
                    sparks(b + 14, 60 if turn == 1 else 54, 59 if turn == 1 else 53, j % 8 >= 4)
                if label == "burn" and 4 <= j < 8:
                    sparks(b + 14, 59, 60, turn % 2 == 1)
                if label == "burn" and j >= 12:
                    # Tag the falling bass note in advance, then leave room for the chord.
                    sparks(b + 7, 59, (63, 61, 59, 53)[turn], turn % 2 == 1)
                pat = [
                    (0, root, 3.13 if label == "burn" else 5.4, "lift"),
                    (6, 0, 0.79, "mute"),
                    (9 if label == "sky" else 8, root, 2.23 if label == "sky" else 2.92, "open"),
                    (13, 0, 0.77, "mute"),
                ]
                if label == "burn" and j >= 8:
                    pat = [
                        (x, ROOT[i], 1.12 if i < 3 else 4.25, "lift" if i == 3 else "lock")
                        for i, x in enumerate(HOOK)
                    ]
                if label == "burn" and 8 <= j < 12:
                    pat[-1] = (10, 0, 1.15, "lift")
                    pat.append((13, 0, 1.77, "open"))
                # Break through in contrary motion. The top pedals B while
                # the two players walk the fourth hit down Eb, Db, B, F.
                if label == "burn" and j >= count - 4:
                    pat[-1] = (10, (10, 8, 6, 0)[turn], 1.24, "lift")
                    pat.append((13, (10, 8, 6, 0)[turn], 2.11, "open"))
                    if turn == 3:
                        horn(b, 6 + 12, 10, -12)
                        continue_top = False
                    else:
                        horn(b + 10, 6 + 12, 4.62, 0)
                        continue_top = False
                else:
                    continue_top = True
                # Wind the alarm in the holes. First time the bend springs
                # off the chord. When the gallop comes back, wait for the
                # third F and throw the call across to the other hand.
                if j < 4:
                    continue_top = False
                    if label == "sky":
                        if not j % 2:
                            grind(b + 0.72, 0 if j == 0 else 3, 6.63, 6 if j == 0 else 3)
                            saw(b + 8.74, 35 if j == 0 else 34, 0.97, True)
                            saw(b + 10.12, 36 if j == 0 else 35, 5.39)
                            horn(b + 10.24, 7 if j == 0 else 6, 5.42, v=0.47)
                        else:
                            if j == 1:
                                # Hold the Db above the low strings. Pull the
                                # teeth in twice, catch the beater on the turn.
                                hit(
                                    "rotor",
                                    b + 0.72,
                                    "C#3^pull=0>0>-.12>-.42>-.91>-1"
                                    "^load=.13>.08>.62>1>.27>.09>.38>.83>.24",
                                    8.03,
                                    0.69,
                                )
                            else:
                                grind(b + 0.72, 1, 4.29, -1)
                            saw(b + 10.12, 32 if j == 1 else 29, 1.94)
                    elif j == 0:
                        grind(b + 7.03, 0, 7.81, 6)
                    elif j == 2:
                        grind(b + 7.03, 3, 2.92, 3)
                        saw(b + 11.41, 34, 0.47, True)
                        saw(b + 14.03, 35, 1.61)
                    else:
                        steal(b + 0.93, 73 if j == 1 else 66, 1.71, -1)
                        steal(b + 7.32, 68 if j == 1 else 65, 2.28 if j == 1 else 3.24, 0, True)
                # Broad refrain with a short-short-long lift against the chugs.
                for x, p, d, pull in [
                    [(0, 0, 5, 6), (6, 6, 1.42, 0), (8, 7, 7, 0)],
                    [(0, 8, 10, -1), (11, 3, 3.5, 0)],
                    [(0, 3, 4, 0), (5, 5, 2.4, 0), (8, 6, 6.8, 0)],
                    [(0, 1, 9, -1), (11, 0, 3.8, 0)],
                ][turn]:
                    if continue_top:
                        # Choke the high calls on the second pass. Let the
                        # third low pick finish in the clear.
                        if label == "burn" and j == 1 and x == 0:
                            # Let the rising F hang. Clip its answer as it falls to C.
                            d = 3.67
                        if label == "burn" and j == 2 and x == 5:
                            d = 0.42
                        if label == "burn" and j == 3 and x == 0:
                            d = 4.62
                        if label == "burn" and j == 5 and x == 0:
                            # Snap the alarm shut with both wrists. Answer
                            # an octave down, then give the rest to the motor.
                            for tick, pitch, length, shift in [
                                (3, "C#4", 1.36, -1),
                                (5, "C4", 0.51, 0),
                                (6, "F4", 1.24, 0),
                            ]:
                                hit(
                                    "winch",
                                    b + tick + 0.037,
                                    pitch + f"^pull=0>0>{shift}>-.02^load=.35>.95>.68>.22",
                                    length,
                                    0.98,
                                )
                            # A dry bend keeps the motor out of the snare room.
                            hit(
                                "winch",
                                b + 8.041,
                                "C#3^pull=0>0>0>-1.40>-4.15>-5>-5>-5.16"
                                "^load=.22>.17>.28>.39>.63>.57>.42>.31",
                                6.91,
                                0.98,
                            )
                            hit("inverter", b + 10.06, "C3^oil=.31>.87>.64>.09", 0.76, 0.97)
                            hit("inverter", b + 12.03, "B2^oil=.48>.94>.27>.08", 0.69, 0.93)
                            hit("inverter", b + 13.04, "G#2^oil=.21>.86>.94>.47>.11", 1.36, 0.99)
                        if (
                            label == "sky"
                            and 4 <= j < 8
                            or label == "burn"
                            and (j in (1, 3, 5, 7) or j >= 8 and x >= 8)
                        ):
                            steal(b + x, 65 + p, d - 0.17, pull, x % 2)
                        else:
                            horn(b + x, p + (12 if label == "burn" and j >= 8 else 0), d, pull)
                if label == "sky" and 8 <= j < 12:
                    # Hold common tones as the roots move underneath.
                    steal(b + 3, (72, 68, 70, 66)[turn], 10.92, -1 if turn == 3 else 0)
                if label == "burn" and j == 0:
                    answer(b + 2, clipped=True)
                if label == "burn" and j == 4:
                    # Finish the low B and folded C with the high F.
                    # Throw C back down to B over the second snare.
                    steal(b + 7, 77, 4.36)
                    steal(b + 12.21, 72, 1.46, -1, True, 0.98)
                if label == "sky" and turn in (1, 3) or label == "burn" and 4 <= j < 8:
                    pat[-1] = (13, 0, 0.42, "mute")
                if label == "sky" and turn in (1, 3):
                    # The bass rises while the chord falls. No root double.
                    for x, delta, length in (
                        (0, 0, 2.92),
                        (3, 7, 1.39),
                        (5, 12, 1.45),
                        (9, 12, 0.91),
                        (11, 7, 0.78),
                        (13, 0, 1.26),
                    ):
                        hit(
                            "drive",
                            b + x + 0.014,
                            key(29 + root + delta) + ("^pop^pm=.14" if delta == 12 else "^pm=.39"),
                            length,
                            0.88,
                        )
                if label == "burn" and 4 <= j < 8:
                    low(b, hold=j == 4)
                    for x, p in ((8, 41 + root), (10, 36), (13, 35)):
                        span = 2.27 if x == 10 and j == 4 else 1.17
                        hit("drive", b + x + 0.014, key(p) + "^pm=.38", span, 0.94)
            elif label == "piston":
                pat = []
                for x in range(BAR):
                    # 13 against 16. The snare doesn't follow the guitar.
                    idx = (BAR * j + x) % 13
                    if idx in SPLIT:
                        i = SPLIT.index(idx)
                        n = (0, 0, 1, 0, 6)[i]
                        pat.append(
                            (
                                x,
                                n,
                                0.78 if last and x == BAR - 1 else 1.09 if i != 4 else 1.52,
                                "lock" if i == 0 else "open" if i == 4 else "mute",
                            )
                        )
                if j in (3, 11):
                    horn(b + 6, 1, 7.8, -1)
                if 8 <= j <= 10:
                    # Fold the rising alarm back on itself. Let the third
                    # tooth speak first. A short reverse, then open air.
                    q = pat[2][0]
                    steal(b + q + 1.12, (65, 71, 72)[j - 8], 0.58, 0, True)
                    steal(
                        b + q + 2.48,
                        (71, 72, 71)[j - 8],
                        (1.27, 1.31, 1.07)[j - 8],
                        (-1, -1, -6)[j - 8],
                    )
                if j in (7, 15):
                    steal(b + 6, 66, 7.8, -1)
                if 4 <= j < 7 or 12 <= j < 15:
                    # Second hand plays the clamp accents over the cycle of thirteen.
                    for x, p in zip(HOOK, (65, 65, 66, 65), strict=True):
                        steal(b + x, p, 0.8 if x != 10 else 3.8, 6 if x == 10 else 0, x == 2, 0.82)
            elif label == "shear" and 7 <= j <= 10:
                # The saw slips. A low ratchet takes over from the scrape,
                # alternating two closed picks with a long return stroke.
                pat = [(0, 0, 0.65, "lock"), (2, 0, 0.72, "lock"), (5, 1, 1.89, "open")]
                if j in (7, 9):
                    pat.extend([(8, 0, 0.64, "mute"), (9, 0, 0.73, "lock"), (11, 6, 2.22, "lift")])
                elif j == 8:
                    pat.extend([(8, 0, 0.67, "lock"), (10, 6, 3.21, "open")])
                    steal(b + 9, 77, 4.97, -6)
                else:
                    horn(b, 6, 13.45, -5)
                    pat.extend([(7, 0, 0.68, "mute"), (9, 0, 1.19, "lock"), (12, 0, 2.69, "open")])
            elif label == "shear":
                pat = []
                for x in range(BAR):
                    if x % 4 in (0, 1, 3) and (j + x) % 5 and x != 15:
                        n = (0, 1, 0, 3, 0, 6, 0, 1)[(j * 3 + x // 2) % 8]
                        pat.append((x, n, 0.73, "lock" if x % 4 == 0 else "mute"))
                if turn == 3:
                    # The rakes are picked gestures, not a loop under the riff.
                    pat = [event for event in pat if event[0] < 9]
                    sparks(b + 10, 60, 59, j >= 8)
                    rake(b + 12, j >= 8)
                if turn == 2:
                    horn(b, 6, 13.45, -5)
                if turn == 0:
                    answer(b, j == 12)
                if turn == 1:
                    for x, p in enumerate(((77, 76, 72, 71), (71, 72, 76, 77))[j // 4 % 2]):
                        steal(b + x * 3, p, 2.42, 0, x % 2)
            elif label == "slip":
                pat = [(x, ROOT[i], 1.4, "lock") for i, x in enumerate(HOOK)]
                if j >= 4:
                    pat = pat[: 8 - j]
                if last:
                    pat = [(0, 0, 1.1, "lock"), (8, 0, 6.45, "open")]
                if j in (1, 3):
                    horn(b + 7, 6, 7, -6)
                if j == 4:
                    t = b + 11.78
                    rake(t, True)
                    # Speed up the scrape. The right hand has to get
                    # back to the low F before the next downstroke.
                    for cut in teeth[-6:]:
                        delta = 4 * float(cut["at"][:-1]) - t
                        cut["at"] = f"{(t + delta * 0.76) / 4:.9f}b"
                        cut["len"] = f"{float(cut['len'][:-1]) * 0.76:.9f}b"
                if j == 5:
                    # Stop halfway down. Answer with the falling third
                    # after the two heel strokes, before the bare plucks.
                    pat = pat[:2] + [(5, 1, 8.36, "open")]
                    horn(b + 6.21, 6, 1.62, -3, 0.91)
                    horn(b + 12.13, 3, 2.82, -3, 0.94)
                if j == 6:
                    rake(b + 10)
            else:
                pat = [(x, ROOT[i], (0.97, 0.81, 1.56, 1.4)[i], "lock") for i, x in enumerate(HOOK)]
                if turn == 1:
                    pat.extend([(12, 0, 0.65, "dead"), (14, 3, 1.43, "open")])
                if turn == 3:
                    pat[-1] = (10, 6, 4.31, "lift")
                if turn % 2 == 0:
                    if (label == "ignition" and j >= 4) or (label == "clamps" and j < 4):
                        steal(b + 12, 65, 3.61, 6)
                    else:
                        horn(b + 12, 0, 3.61, 6)
                    strike(b + 12, 3.96, j >= 4)
                if label == "clamps" and j in (1, 3, 5, 7):
                    answer(b + 3)
                    if j >= 3:
                        low(b + 8, j == 5)
                        sparks(b + 11, 59, 60, j == 5)
                        pat = [event for event in pat if event[0] < 8]
                        pat.extend(
                            [(8, 6, 0.82, "mute"), (10, 7, 0.42, "mute"), (13, 12, 1.56, "lift")]
                        )
                if label == "clamps" and j == 6:
                    # Give the last tooth of the six-cut gesture to a scrape.
                    for i, name in enumerate(("jaw", "pawl")):
                        hit(
                            name,
                            b + 14.31 + 0.032 * i,
                            key(29 + 12 * i) + "^move^dead^up^pm=.13",
                            0.61,
                            0.94,
                        )
                    teeth[-1]["from"] = f"{(b + 14.44) / 4:.9f}b"
                    teeth[-1]["level"] = 2.84
                if label == "brake" and last:
                    pat[-1] = (10, 0, 1.31, "lock")
                    horn(b + 10, 6, 1.31)
                if label == "ignition" and j == 0:
                    for x in HOOK:
                        hit("boot", b + x, "k", 0.66, 0.94)
                    for x, n, d, r in pat:
                        tooth(b + x, x, n, d, r, True)
                    continue
            for i, (x, n, d, role) in enumerate(pat):
                solo_bass = (
                    label == "clamps"
                    and j in (3, 5, 7)
                    and x >= 8
                    or label == "sky"
                    and turn in (1, 3)
                    or label == "burn"
                    and 4 <= j < 8
                )
                tooth(b + x, x, n, d, role, i == 0 or x == 10, bass=not solo_bass)
            kicks = [
                x
                for x, n, d, role in pat
                if role != "dead" and (label != "shear" or x % 4 != 1 or j % 2)
            ]
            drums(b, j, label, kicks, turn == 3 and not last and label not in ("press", "slip"))

    # Two high hits over the piston, then throw the pinches back a bar later.
    for i, n in enumerate((75, 73, 71, 65)):
        across(START["piston"] + (4 + 2 * i) * BAR + 13.34, n, i % 2, True)
    for i in range(5):
        across(START["sky"] + (2 + 2 * i) * BAR + 1.31, 71 if not i % 2 else 65, i % 4 < 2, True)
    for i in range(4):
        # Throw the first B across the bar line before the kit hits.
        offset = -0.66 if i == 0 else 1.14
        across(START["burn"] + (5 + i) * BAR + offset, 72, not i % 2, True)
    for i, n in enumerate((75, 73, 71, 65)):
        across(START["burn"] + (12 + i) * BAR + 13.57, n, not i % 2)

    # As power goes, slow a captured open F to half speed. Count the
    # widening gaps. Stop the friction before the toms.
    c = START["coast"]
    t = c
    touches = []
    for i in range(11):
        n = -i
        span = 1.5 + i * 0.62
        teeth.append(
            {
                "at": f"{t / 4:.8f}b",
                "len": f"{span * 0.79 / 4:.8f}b",
                "from": f"{(c - 7.81) / 4:.8f}b",
                "pitch": n,
                "speed": 2 ** (n / 12),
                "level": 2.56,
                "pan": 0.74 * math.sin(i * 2.2),
                "fade": "7ms",
            }
        )
        if i >= 7:
            # Slip two short strokes inside the slowing tooth. Close before the gap.
            touches.append(t + 1.31)
        t += span
    wheel_stop = t
    # The hand remembers the spring's tempo when the motor runs down.
    touches.extend(c + j * BAR + off for j, off in [(3, 13.34), (4, 1.31), (5, 13.34), (6, 1.31)])
    grip = [(0, 0)]
    for i, q in enumerate(touches):
        # Pick through the dying motor. Let the hand relax in the clear.
        pressure = 1 if i < 4 else 0 if i == 4 else 0.48
        grip.extend([(q - 0.36, 0), (q - 0.07, pressure), (q + 1.73, pressure), (q + 2.19, 0)])
        for up in (0, 1):
            mute = 0.94 if up else 0.68
            hit(
                "finger",
                q + up,
                f"B4^pm={mute}^up={up}",
                0.42 if up else 0.51,
                0.91 if up else 0.97,
            )
    # A sprung clutch follows the kick. The shoe slips on the way
    # up and catches when the shaft takes its weight. The last F
    # of a pair can run on without another hit of the beater.
    for label, count in FORM:
        if label in ("coast", "restart"):
            continue
        coupled = label in ("ignition", "piston", "press", "brake")
        for j in range(count):
            b = START[label] + BAR * j
            strikes = sorted(t for t, _, _, _ in events["boot"] if b <= t < b + BAR)
            for i, t in enumerate(strikes):
                gap = (strikes[i + 1] if i + 1 < len(strikes) else b + BAR) - t
                x = t - b
                down = i == 0 or x == 10
                press = label == "press"
                v = 1 if down or press else 0.84
                hit(
                    "ram",
                    t + (0.036 if t == START["press"] else 0.008),
                    "F1^drop=33>11>2.4>.47>0>-.32>-.72^push=1>.82>.47>.19>.08",
                    (0.83 if gap <= 2 else 0.93) if coupled else 0.71,
                    v if coupled else (0.74 if down else 0.59),
                )
                # Four blows, three, two, then the bare spring.
                # Lose a little more of the flywheel on each rev.
                if label == "slip":
                    if i >= max(0, 4 - j // 2) or j == 7:
                        continue
                    v *= 1 - 0.058 * j
                elif label == "clamps":
                    if x not in (0, 5) or j > 5:
                        continue
                    v *= 0.87 - 0.045 * j
                elif not coupled:
                    continue
                if label == "ignition" and j == 0 and i < 2:
                    continue
                n = next(
                    (
                        k
                        for k in range(26, 55)
                        if any(
                            abs(t - u) < 0.1 and p.split("^")[0] == key(k)
                            for u, p, _, _ in events["drive"]
                        )
                    ),
                    29,
                )
                length = min(gap - 0.73, 2.31 if press else 1.89 if i % 2 else 1.17)
                if x == 0 and press and j % 4 in (0, 1):
                    length = 1.53 if j % 4 == 0 else 3.52
                if press and gap <= 2:
                    length = 0.73
                if i % 3 == 1 and not press and j % 2:
                    length = min(length, 0.71)
                if label == "slip" and x in (5, 10):
                    length = 2.35 - 0.16 * j
                if label == "brake" and j == count - 1 and x == 10:
                    length = 1.29
                load = ".17>.97>.84>.51>.65>.21>.08" if length > 1.5 else ".86>.91>.42>.29>.07"
                pull = "1.8>.16>0>.04>-.19>-.41>-1.08" if length > 1.5 else ".8>0>-.13>-.29"
                hit("clutch", t + 0.044, key(n) + f"^drop={pull}^push={load}", length, v)
                if (press and (down or gap > 2.5)) or (
                    not press and x in (0, 5, 10) and j % 4 != 3
                ):
                    spring = (
                        "-5.94>-2.88>-.1>0>.09>-.1>-.43"
                        if x == 10
                        else ".02>.18>0>-.13>-.34>-2.1>-5.9"
                    )
                    hit(
                        "belt",
                        t + 0.081,
                        key(n + 12) + f"^drop={spring}^push={load}",
                        min(gap - 0.64, 2.72 if press and x != 0 else 1.63 if press else 1.29),
                        v * (0.96 if down else 0.94) if not coupled else (0.96 if down else 0.79),
                    )
            if not strikes or (j == 0 and label == "ignition"):
                continue
            if label == "slip" and j == 5:
                hit(
                    "plate",
                    b + 8.063,
                    "D3^drop=9.4>2>.38>0>-.18>-.7^push=1>.92>.51>.4>.14>.05",
                    0.61,
                    0.95,
                )
                continue
            slow_saw = label == "shear" and 7 <= j <= 10
            for x in (4, 12) if label in ("shear", "burn") and not slow_saw else (8,):
                hit(
                    "plate",
                    b + x + 0.063,
                    key((51, 50, 51, 48)[j % 4])
                    + "^drop=9.4>2>.38>0>-.18>-.7^push=1>.92>.51>.4>.14>.05",
                    0.51 if label == "burn" and j in (1, 2) and x == 4 else 1.64,
                    (0.93 if j % 2 else 1) if coupled else 0.71 if j % 2 else 0.79,
                )
    # On the second turn of the press, let the drive belt slip.
    # Three teeth chatter C sharp, C, F in the space behind the
    # right wrist. Pull the next C sharp down to the low G sharp.
    bite = START["press"] + 4 * BAR
    for x, p, length, pull in (
        (2, 41, 1.53, "0>0>0>1.8>5.6>6"),
        (8, 47, 1.33, "0>-.2>-1.8>-6"),
        (12, 35, 1.57, "0>0>-.16>1"),
        (18, 49, 1.03, "0>0>-.16>-1"),
        (20, 48, 0.42, "0>.11>0"),
        (32, 49, 1.37, "0>0>-.16>-1"),
        (34, 48, 1.18, "0>.11>0"),
        (39, 41, 1.65, "0>0>-2.3>-4"),
        (42, 49, 2.32, "0>0>-.37>-1.4>-4.85>-5"),
        (45, 48, 0.54, ".15>0>-.18"),
    ):
        hit(
            "tooth",
            bite + x + 0.027,
            key(p) + f"^pull={pull}^load=.14>.81>.97>.62>.28",
            length,
            0.97,
        )
    # Hand the F back to the right wrist. A dead stop, an octave
    # scrape and a long open pair answer the three different Cs.
    for name in ("pawl", "inverter"):
        line = []
        for t0, word, length, vel in events[name]:
            u = round(t0 - bite)
            if u == 42:
                length = 1.04 if name == "inverter" else 0.76
            if u == 37 and name == "pawl":
                word = "F2^pm=.06^up=1^thump=.85"
                length = 2.03
            line.append((t0, word, length, vel))
        events[name] = line
    hit("pawl", bite + 21.026, "F1,C2^pm=.23^up=1^thump=.97", 0.53, 0.99)
    # Sustain the low F as the two upper voices break apart.
    hit("pawl", bite + 46.018, "F1,F2^pm=.09^up=1^thump=.98", 1.41, 0.99)
    hit("inverter", bite + 46.008, "F2^oil=.04>.95>.86>.08", 1.24, 0.96)
    tracks = []

    def part(name, patch, gain, pan=0, **settings):
        tracks.append(
            {
                "name": name,
                "patch": patch,
                "gain": f"{gain}dB",
                "pan": pan,
                "score": score(events.pop(name)),
                **settings,
            }
        )

    for right, name in enumerate(("jaw", "pawl")):
        grind = [(0, 0)]
        for j in range(4):
            t = j * BAR + 2
            # Lean into the ringing F then catch the cabinet tail with the hand.
            grind.extend(
                [
                    (t - 0.17, 0),
                    (t - 0.04, 1 if right == j % 2 else 0.31),
                    (t + 1.44, 0.79),
                    (t + 1.94, -3.2),
                    (t + 2.64, -3.2),
                    (t + 2.89, 0),
                ]
            )
        t = START["shear"] + BAR * 7
        grind.extend(
            [(t - 0.5, 0), (t - 0.08, 0.91), (t + BAR * 4 - 0.61, 0.91), (t + BAR * 4 - 0.14, 0)]
        )
        part(
            name,
            axle(right),
            -21,
            0.91 if right else -0.91,
            auto={"flash": curve(flashes[right]), "grind": curve(grind)},
            fx=cabinet(right)
            + [
                {"type": "gain", "gain": mod("auto.flash", "0dB", 7.4)},
                {"type": "gain", "gain": mod("auto.grind", "0dB", 3.6)},
            ],
            out="steel",
            sends={"bearing": "0dB"} if not right else {},
        )
    part(
        "drive",
        {"extends": "m8-bass layers.0.buzz=0.18+expr.pop*0.57"},
        -2,
        fx=[
            "hp cutoff=31",
            "filter kind=peak cutoff=87 q=1 gain=3.8dB",
            "lp cutoff=3200",
            {"type": "pump", "on": "boot.k", "depth": "-3.5dB", "attack": "1ms", "release": "86ms"},
        ],
    )
    part(
        "inverter",
        {
            "synth": {
                "layers": [
                    "saw",
                    {
                        "wave": "pulse",
                        "ratio": 1.008,
                        "width": mod("expr.oil", 0.18, 0.43),
                        "level": "-5dB",
                    },
                ],
                "filters": [{"kind": "lp", "cutoff": mod("expr.oil", 165, 3.55), "q": 1.8}],
                "amp": "1ms 155ms .69 27ms",
            }
        },
        -9.8,
        fx=["wavefold kind=lockhart folds=.44 tone=.52 mix=.61", "hp cutoff=91", "lp cutoff=3700"],
        out="steel",
    )
    part(
        "rotor",
        rotor(),
        -13.3,
        auto={
            "idle": curve(
                [(0, 0), (c - 1, 0), (c, 1), (START["restart"], 1), (START["restart"] + 2, 0)]
            )
        },
        fx=[
            "wavefold kind=serge folds=.37 tone=.56 mix=.57",
            "hp cutoff=155",
            {"type": "gain", "gain": mod("auto.idle", "0dB", -4.1)},
        ],
        sends={"hangar": "-10dB"},
    )
    part(
        "boot",
        "prog-kit",
        1,
        fx=[
            "transient attack=3.1 sustain=-1.5",
            "filter kind=peak cutoff=215 q=1 gain=-3dB",
            "filter kind=peak cutoff=2900 q=1.3 gain=3dB",
        ],
    )
    part(
        "crack",
        "rock-kit",
        1.7,
        fx=["filter kind=peak cutoff=3370 q=1 gain=3dB"],
        sends={"hangar": "-13dB", "parallel": "-4dB"},
    )
    part("iron", "prog-kit", -4.5, fx=["hp cutoff=430"])
    part("shell", "rock-kit", -5.8, fx=["hp cutoff=86"], sends={"parallel": "-8dB"})
    part(
        "hook",
        {
            "extends": "m8-lead-guitar",
            "synth": {
                "pitch": {
                    "value": 0,
                    "mod": [{"src": "expr.haul", "amount": 1}, {"src": "lfo.vib", "amount": 0.19}],
                }
            },
            "play": {"legato": True, "glide": "23ms", "humanize": {"time": "0ms", "vel": 0}},
        },
        -1.9,
        0.06,
        fx=[
            "hp cutoff=232",
            "filter kind=peak cutoff=423 q=.9 gain=-4.7dB",
            "filter kind=peak cutoff=2520 q=1.1 gain=-2.6dB",
            "lp cutoff=6450",
        ],
    )
    returner = rotor()
    returner["synth"]["amp"] = "a=.9ms d=47ms s=.53 r=17ms"
    returner["synth"]["layers"][2]["ratio"] = 3.013
    returner["synth"]["filters"][0]["cutoff"] = mod("expr.load", 910, 2.38)
    part(
        "spring",
        returner,
        -10.8,
        auto={"throw": curve(throw)},
        fx=[
            "hp cutoff=260",
            "lp cutoff=5500",
            {"type": "pan", "pan": mod("auto.throw", -0.96, 1.92)},
        ],
    )
    part(
        "finger",
        axle(False),
        -10.8,
        -0.23,
        auto={"grip": curve(grip)},
        fx=[
            "hp cutoff=355",
            "filter kind=peak cutoff=1930 q=1.1 gain=3.2dB",
            "lp cutoff=4900",
            {"type": "gain", "gain": mod("auto.grip", "0dB", 9.2)},
        ],
    )
    # Let go of the low F in the space after the two chugs. Catch it at B
    # behind the guitar's answer, then pass the same shape up an octave.
    fling = [(0, 0)]
    for j in (12, 13):
        launch = START["burn"] + j * BAR
        fling.extend([(launch + 8, 0), (launch + 9, 1), (launch + 10, 1), (launch + 11, 0)])
        for i, x in enumerate((3.36, 9.27 if j == 12 else 9.23)):
            n = 41 + 12 * (j - 12) + 6 * i
            hit(
                "catch",
                launch + x,
                key(n) + "^pull=-.21>.28>.12>0>-.06^load=.38>1>.57>.32>.16",
                0.33 if i else 0.34,
                0.99 if i else 0.91,
            )
        # Land on Db with the chord. Let the spring carry B down to F.
        if j == 13:
            hit("catch", launch + 10.041, "C#4^pull=.21>0>0>-.11^load=.63>1>.32>.17", 0.31, 0.34)
    catch = rotor()
    catch["synth"]["amp"] = "a=.6ms d=28ms s=.68 r=3ms"
    catch["synth"]["layers"][1]["semi"] = mod("expr.load", 12, 14)
    part(
        "catch",
        catch,
        3.4,
        0.08,
        auto={"fling": curve(fling)},
        fx=[
            "hp cutoff=265",
            "filter kind=peak cutoff=1270 q=1.1 gain=5dB",
            "lp cutoff=3800",
            {"type": "gain", "gain": mod("auto.fling", "0dB", 0.8)},
        ],
    )

    def sprung(layers, amp, cutoff, amount, q=0.8):
        return {
            "play": {"gate": 1},
            "synth": {
                "layers": layers,
                "amp": amp,
                "pitch": mod("expr.drop", 0, 1),
                "filters": [{"kind": "lp", "cutoff": mod("expr.push", cutoff, amount), "q": q}],
            },
        }

    part(
        "ram",
        sprung(
            [
                {"wave": "sine", "name": "cone"},
                {
                    "wave": "sine",
                    "ratio": 2.02,
                    "level": "-9dB",
                    "pm": [{"from": "cone", "depth": mod("expr.push", 0.11, 1.1)}],
                },
                {"type": "noise", "color": "pink", "level": mod("expr.push", "-48dB", 29)},
            ],
            "a=.13ms d=92ms s=.12 r=41ms",
            265,
            3.6,
        ),
        -2.7,
        fx=["tape drive=.47 warmth=.6", "filter kind=peak cutoff=58 q=1.3 gain=2.2dB"],
    )
    part(
        "clutch",
        sprung(
            [
                {"name": "wheel", "wave": "sine"},
                {
                    "wave": "triangle",
                    "ratio": 2.005,
                    "level": "-6dB",
                    "pm": [{"from": "wheel", "depth": mod("expr.push", 0.64, 3.84)}],
                },
                {"wave": "saw", "ratio": 1.004, "level": "-10dB"},
            ],
            "a=2.5ms d=105ms s=.85 r=28ms",
            204,
            3.8,
            1.16,
        ),
        -5.1,
        fx=[
            "hp cutoff=32",
            "tape drive=.7 warmth=.44",
            {"type": "pump", "on": "boot.k", "depth": "-4dB", "attack": "1ms", "release": "65ms"},
        ],
    )
    part(
        "belt",
        sprung(
            [
                {"name": "rim", "wave": "pulse", "width": mod("expr.push", 0.08, 0.37)},
                {"wave": "saw", "sync": "rim", "semi": mod("expr.push", 7, 17), "level": "-3dB"},
                {"wave": "saw", "ratio": 1.496, "level": "-5dB"},
            ],
            "a=5ms d=129ms s=.74 r=42ms",
            411,
            3.1,
            1.09,
        ),
        -9.7,
        -0.21,
        fx=["hp cutoff=102", "wavefold kind=serge folds=.31 tone=.4 mix=.4", "lp cutoff=3950"],
        sends={"hangar": "-14dB"},
    )
    part(
        "plate",
        sprung(
            [
                {"wave": "sine", "level": "-4dB"},
                {"wave": "triangle", "ratio": 1.62, "level": "-11dB"},
                {"wave": "sine", "ratio": 2.34, "level": "-14dB"},
                {"type": "noise", "color": "white", "level": mod("expr.push", "-13dB", 16)},
            ],
            "a=.29ms d=101ms s=.14 r=72ms",
            1640,
            2.38,
        ),
        -3.5,
        0.09,
        fx=[
            "hp cutoff=109",
            "tape drive=.79 warmth=.31",
            "filter kind=peak cutoff=163 q=.81 gain=3.8dB",
        ],
        sends={"parallel": "-7dB", "hangar": "-10dB"},
    )
    rasp = axle(False)
    rasp["extends"] = (
        "m8 layers.0.pick=.18 layers.0.pickup=.11 layers.0.coil=.47 layers.0.stiff=.24"
    )
    part(
        "rasp",
        rasp,
        -21.2,
        0.07,
        fx=cabinet(False)
        + ["hp cutoff=76", "filter kind=peak cutoff=2400 q=.72 gain=-4.8dB", "lp cutoff=3680"],
        out="steel",
    )
    for track in tracks:
        k = track["name"]
        delta = {
            "jaw": -3.6,
            "pawl": -3.6,
            "iron": -5.3,
            "crack": -1.7,
            "boot": 6.7,
            "drive": 2.1,
            "hook": 4.1,
            "rotor": 2.4,
            "inverter": 1.5,
        }.get(k)
        if delta is None:
            continue
        track.setdefault("auto", {})["bite"] = curve(
            [
                (0, 1),
                (START["clamps"] - 1, 1),
                (START["clamps"], 0.79),
                (START["sky"], 0.47),
                (START["shear"], 0.66),
                (START["slip"], 1.19 if k == "iron" else 0.89),
                (START["slip"] + BAR * 4, 1.36 if k == "iron" else 0.74),
                (START["coast"] - BAR, 1.03 if k == "iron" else 0.48),
                (START["coast"] - 1, 0),
                (START["press"] - 0.1, 0),
                (START["press"], 1),
                (START["burn"] - BAR, 1),
                (START["burn"] - BAR + 1, 0),
                (START["burn"] - 0.23, 0),
                (START["burn"], 0.36 if k in ("jaw", "pawl") else 0.57),
                (START["brake"] - 1, 0.36 if k in ("jaw", "pawl") else 0.57),
                (START["brake"], 0.94),
            ]
        )
        if k in ("hook", "jaw", "pawl", "inverter", "iron", "boot"):
            # Two free hands. Give the quick upstroke a shade less
            # pressure than the caught pitch. Duck under the second.
            moves = [(0, 0)]
            for j, q in enumerate((4, 7, 7)):
                t = START["piston"] + BAR * (8 + j) + q
                moves.extend(
                    [
                        (t + 0.75, 0),
                        (t + 1.05, 0.73),
                        (t + 1.87, 0.73),
                        (t + 2.31, 1),
                        (t + 3.56, 1),
                        (t + 3.86, 0),
                    ]
                )
            track["auto"]["snap"] = curve(moves)
            track["fx"].append(
                {"type": "gain", "gain": mod("auto.snap", "0dB", 6.8 if k == "hook" else -3.8)}
            )
        if k in ("jaw", "pawl"):
            track["fx"].append(
                {
                    "type": "filter",
                    "kind": "highshelf",
                    "cutoff": 1700,
                    "gain": mod("auto.bite", "0dB", -3.9),
                }
            )
        track["fx"].append({"type": "gain", "gain": mod("auto.bite", "0dB", delta)})
    # Keep the folder shut until the third pick.
    for tr in tracks:
        if tr["name"] == "belt":
            shutter = [(0, -1), (5.114, -1), (5.148, 0)]
        else:
            continue
        tr.setdefault("auto", {})["shutter"] = curve(shutter)
        tr["fx"].append({"type": "gain", "gain": mod("auto.shutter", "0dB", 100)})
    # Cut the wash under the rimshot as the wide chord turns.
    # At the high catch the beater, not the sprung cone, owns Db.
    # Open the picking side over the last F. Keep the held chord on the left.
    tip = [(0, 0)]
    for j in (0, 1, 2):
        last_pick = START["burn"] + j * BAR + 6
        tip.extend((last_pick + x, v) for x, v in ((-0.12, 0), (0.04, 1), (0.48, 0.86), (1.47, 0)))
    right = next(track for track in tracks if track["name"] == "pawl")
    right.setdefault("auto", {})["tip"] = curve(tip)
    right["fx"].append({"type": "gain", "gain": mod("auto.tip", "0dB", 5.7)})
    rim = START["burn"] + 3 * BAR + 12
    land = START["burn"] + 13 * BAR + 10
    for tr in tracks:
        k = tr["name"]
        tail = {
            "iron": -6,
            "jaw": -4,
            "pawl": -4,
            "drive": -3,
            "inverter": -4,
            "rotor": -4,
            "hook": -4,
            "shell": -4,
            "crack": 3,
            "plate": 3,
        }.get(k, 0)
        root = {"boot": 2.3, "drive": 2.1, "ram": -8, "catch": 4.7}.get(k, 0)
        if not tail and not root:
            continue
        lane = [(0, 0)]
        if tail:
            if tail < 0:
                lane.extend(
                    [(rim - 0.55, 0), (rim - 0.23, tail), (rim + 0.02, tail), (rim + 0.09, 0)]
                )
            else:
                lane.extend(
                    [(rim - 0.09, 0), (rim + 0.02, tail), (rim + 0.33, tail), (rim + 0.64, 0)]
                )
        if root:
            lane.extend([(land - 0.1, 0), (land, root), (land + 0.54, root), (land + 0.92, 0)])
        tr.setdefault("auto", {})["seat"] = curve([(t, v / 10) for t, v in lane])
        tr["fx"].append({"type": "gain", "gain": mod("auto.seat", "0dB", 10)})
    # Leave the guitar its own space behind the cymbal. The chokes follow
    # the time of the hand, not the natural release length of the kit.
    for tr in tracks:
        k = tr["name"]
        if k not in ("iron", "hook", "jaw", "pawl", "rotor", "crack", "plate"):
            continue
        palm = [(0, 0)]
        if k in ("jaw", "hook", "rotor"):
            # Let the held notes breathe between the strokes, then
            # snap back against the right hand. Keep the pick dry.
            for x in (8, 10, 11.5):
                t = START["slip"] + 5 * BAR + x
                palm.extend([(t - 0.71, 0), (t - 0.46, -8), (t - 0.02, -8), (t + 0.27, 0)])
        if k == "crack":
            t = START["slip"] + 5 * BAR + 8
            palm.extend([(t + 0.46, 0), (t + 0.83, -24), (t + 5, -24), (t + 7, 0)])
        if k == "iron":
            s = START["slip"]
            for j, x, span in (
                (3, 0, 2.3),
                (4, 0, 3.36),
                (4, 12, 0.68),
                (5, 4, 0.81),
                (6, 0, 0.62),
            ):
                t = s + j * BAR + x
                palm.extend(
                    [(t - 0.19, palm[-1][1]), (t, 0), (t + span, 0), (t + span + 0.24, -42)]
                )
            palm.extend([(s + 7 * BAR - 0.28, -42), (s + 7 * BAR, 0)])
        for j in range(12):
            b = START["press"] + j * BAR
            if k == "iron":
                for x, span in (
                    [(0, 3.25), (4, 0.42)],
                    [(0, 0.93), (12, 0.71)],
                    [(0, 1.8), (4, 0.6), (12, 1.16)],
                    [(0, 0.56)],
                )[j % 4]:
                    t = b + x
                    if j == 6 and x == 12:
                        continue
                    palm.extend(
                        [(t - 0.12, palm[-1][1]), (t, 0), (t + span, 0), (t + span + 0.32, -36)]
                    )
            else:
                lift = {
                    "jaw": 2.8,
                    "pawl": 2.8,
                    "hook": 1.3,
                    "rotor": 1.1,
                    "crack": -4 if j % 2 else -1,
                    "plate": 1.5,
                }[k]
                palm.extend([(b - 0.17, palm[-1][1]), (b, lift)])
                if j % 4 == 1:
                    speak = {
                        "jaw": -2.7,
                        "pawl": -2.7,
                        "hook": 2.4,
                        "rotor": 4.6,
                        "crack": -6,
                        "plate": 0.3,
                    }[k]
                    palm.extend(
                        [(b + 7.39, lift), (b + 7.82, speak), (b + 14.6, speak), (b + 15.22, lift)]
                    )
        palm.extend([(START["burn"] - 0.12, palm[-1][1]), (START["burn"], 0)])
        tr.setdefault("auto", {})["palm"] = curve([(t, v / 40) for t, v in palm])
        tr["fx"].append({"type": "gain", "gain": mod("auto.palm", "0dB", 40)})
    # Cut a breath in the long reply. Snap the string back just
    # behind the beater and leave the falling bends to choke by hand.
    for track in tracks:
        if track["name"] not in ("rotor", "rasp"):
            continue
        airgap = [(0, 0)]
        for j in (0, 2):
            t = START["sky"] + j * BAR + 13
            airgap.extend((t + x, v) for x, v in [(-0.81, 0), (-0.48, 1), (0.13, 1), (0.5, 0)])
        if track["name"] == "rotor":
            t = START["sky"] + BAR + 6
            airgap.extend((t + x, v) for x, v in [(-0.81, 0), (-0.48, 1), (0.13, 1), (0.5, 0)])
        track.setdefault("auto", {})["foot"] = curve(sorted(airgap))
        track["fx"].append({"type": "gain", "gain": mod("auto.foot", "0dB", -9.6)})
    # Lean into the foot as the last two chords answer.
    boot = next(tr for tr in tracks if tr["name"] == "boot")
    heel = [(0, 0)]
    for j in (1, 3):
        t = START["sky"] + j * BAR + 6
        heel.extend((t + x, v) for x, v in [(-0.16, 0), (-0.05, 1), (0.35, 1), (0.74, 0)])
    for x in (10, 11.5):
        t = START["slip"] + 5 * BAR + x
        heel.extend((t + dx, v) for dx, v in [(-0.19, 0), (-0.04, 1.43), (0.36, 1.43), (0.73, 0)])
    heel.sort()
    boot["auto"]["heel"] = curve(heel)
    boot["fx"].append({"type": "gain", "gain": mod("auto.heel", "0dB", 3.8)})
    # Plant the foot just ahead of the two low guitar replies.
    stamp = [(0, 0)]
    for j, x in [(1, 6), (2, 6), (2, 8), (3, 6)]:
        t = START["burn"] + j * BAR + x
        stamp.extend((t + dx, v) for dx, v in [(-0.15, 0), (-0.02, 1.02), (0.37, 1.02), (0.67, 0)])
    assert "stamp" not in boot["auto"]
    boot["auto"]["stamp"] = curve(stamp)
    boot["fx"].append({"type": "gain", "gain": mod("auto.stamp", "0dB", 3.8)})
    ram = next(tr for tr in tracks if tr["name"] == "ram")
    bounce = [(0, 0)]
    for j, x in [(1, 8), (2, 8), (3, 6)]:
        t = START["burn"] + j * BAR + x
        bounce.extend(
            (t + dx, v)
            for dx, v in [(-0.39, 0), (-0.19, -1), (-0.014, -1), (0.06, 1), (0.38, 1), (0.58, 0)]
        )
    assert "bounce" not in ram.get("auto", {})
    ram.setdefault("auto", {})["bounce"] = curve(bounce)
    ram["fx"].append({"type": "gain", "gain": mod("auto.bounce", "0dB", 4.2)})
    # Catch the tails before the three late hits, not the pick itself.
    for track in tracks:
        name = track["name"]
        if name not in ("jaw", "pawl", "drive", "inverter", "boot", "ram"):
            continue
        catchup = [(0, 0)]
        for dx in (37, 40, 54):
            t = START["burn"] + dx
            if name in ("boot", "ram") and dx == 37:
                continue
            # The middle kick of the last gallop is a short pickup,
            # not another downbeat. Leave the last F room to answer.
            span = 0.79 if dx == 40 else 0.73 if dx == 54 else 0.59
            if dx == 54 and name in ("boot", "ram"):
                catchup.extend([(t - 1.14, 0), (t - 1.02, 0.24), (t - 0.79, 0.24)])
            lead = 0.24 if dx == 54 and name in ("boot", "ram") else 0
            catchup.extend([(t - span, lead), (t - span + 0.19, 1), (t - 0.06, 1), (t + 0.016, 0)])
        assert "catchup" not in track.get("auto", {})
        track.setdefault("auto", {})["catchup"] = curve(catchup)
        gain = -13 if name in ("boot", "ram") else -10 if name in ("drive", "inverter") else -6
        track["fx"].append({"type": "gain", "gain": mod("auto.catchup", "0dB", gain)})
    for track in tracks:
        name = track["name"]
        if name not in ("inverter", "drive", "iron"):
            continue
        assert "clutch" not in track.get("auto", {})
        snap = [(0, 0)]
        for section, j in [("sky", 0), ("sky", 2), ("burn", 2)]:
            t = START[section] + j * BAR
            snap.extend(
                [
                    (t - 0.18, 0),
                    (t - 0.02, 1),
                    (t + 0.68, 1),
                    (t + (1.5 if name == "inverter" else 1.07), 0),
                ]
            )
        track.setdefault("auto", {})["clutch"] = curve(snap)
        track["fx"].append(
            {
                "type": "gain",
                "gain": mod(
                    "auto.clutch", "0dB", {"drive": -3.2, "inverter": -16, "iron": -10}[name]
                ),
            }
        )
    t = START["burn"] + 4 * BAR
    for track in tracks:
        # A single handoff: clear the low chord, then the C and the throw.
        parts = {
            "pawl": [
                (2, 1.32, 7.2),
                (3.58, 0.53, -9),
                (5.3, 0.67, -8),
                (10.34, 0.61, -6.8),
                (11.66, 0.55, -9),
            ],
            "jaw": [
                (2, 1.32, -5.4),
                (3.63, 1.66, -6.2),
                (5.58, 0.43, -8),
                (11.01, 0.49, 6.8),
                (11.69, 0.54, -10),
                (13, 0.63, 6.3),
            ],
            "drive": [(5.22, 0.81, -12), (12.32, 0.71, -6.7)],
            "boot": [(6, 0.68, 4.1), (13, 0.61, 2.3)],
            "ram": [(6, 0.78, 3.9), (13, 0.61, 2.2)],
            "inverter": [(1.91, 1.92, -6.1), (4.17, 1.37, 8.4)],
            "hook": [(7, 1.45, 2.4), (10.34, 0.63, -4), (12.21, 0.62, 13.3), (13.01, 0.59, 12.8)],
            "rotor": [
                (1.89, 1.43, -6.1),
                (3.58, 1.67, -10.2),
                (10.31, 0.69, -7.7),
                (11.59, 1.98, -13.2),
            ],
        }.get(track["name"])
        if not parts:
            continue
        points = [(0, 0)]
        for start, length, level in parts:
            x = t + start
            points.extend([(x - 0.14, 0), (x, level), (x + length - 0.19, level), (x + length, 0)])
        assert "relay" not in track.get("auto", {})
        track.setdefault("auto", {})["relay"] = curve(points)
        track["fx"].append({"type": "gain", "gain": mod("auto.relay", "0dB", 1)})
    t = START["burn"] + 5 * BAR
    for track in tracks:
        # Keep the two high C pickups, but close the hand as each
        # downbeat lands. Let the kick punch through the second F.
        shapes = {
            # Pick twice into the spaces between the low singles.
            "jaw": [
                (-0.02, 0.79, 4.8),
                (11.01, 0.64, 7.9),
                (13.012, 0.60, 5.2),
                (15.00, 0.34, 4.4),
                (15.46, 0.54, -10.0),
                (16.12, 0.77, 4.6),
            ],
            "pawl": [
                (-0.86, 0.42, 4.2),
                (-0.31, 0.28, -6.5),
                (0.13, 0.73, 4.4),
                (5.01, 0.64, 1.7),
                (6.01, 0.91, 4.4),
                (14.03, 0.64, 4.8),
                (16, 0.82, 4.4),
            ],
            "hook": [(0, 0.77, 7.8), (0.91, 14.65, -36)],
            "spring": [(-0.58, 0.61, -10)],
            "drive": [(5.23, 0.81, -10)],
            "ram": [(6, 0.71, 5.1)],
            "boot": [(6, 0.71, 5.2)],
            "inverter": [(0, 0.77, 7), (16, 0.81, 6.9)],
        }.get(track["name"])
        if shapes:
            points = [(0, 0)]
            for off, d, gain in shapes:
                x = t + off
                points.extend([(x - 0.11, 0), (x, gain), (x + d - 0.14, gain), (x + d, 0)])
            assert all(a[0] < b[0] for a, b in itertools.pairwise(points))
            assert "snag" not in track.get("auto", {})
            track.setdefault("auto", {})["snag"] = curve(points)
            track["fx"].append({"type": "gain", "gain": mod("auto.snag", "0dB", 1)})
    part(
        "winch",
        rotor(),
        -13.3,
        auto={
            "contact": curve([(0, 1), (t + 2.4, 1), (t + 2.75, 0), (t + 15.95, 0), (t + 16.15, 1)]),
            "catch": curve(
                [
                    (0, -120),
                    (t + 2.8, -120),
                    (t + 3, 3.5),
                    (t + 3.40, 3.5),
                    (t + 3.64, -9),
                    (t + 4.41, -8.5),
                    (t + 5, 0.7),
                    (t + 5.43, 0.7),
                    (t + 5.72, -8),
                    (t + 6, 3.1),
                    (t + 6.57, 3.1),
                    (t + 6.92, -6),
                    (t + 7.42, -17),
                    (t + 7.91, 0),
                    (t + 13.55, 0),
                    (t + 13.99, -6.5),
                    (t + 14.64, -6.5),
                    (t + 15.44, -15),
                    (t + 15.92, -120),
                ]
            ),
        },
        fx=[
            "wavefold kind=serge folds=.37 tone=.56 mix=.57",
            "hp cutoff=155",
            {"type": "gain", "gain": mod("auto.catch", "0dB", 1)},
            # Close a second time on the fold's power-up tick.
            {"type": "gain", "gain": mod("auto.contact", "0dB", -120)},
        ],
    )
    # Turn the top alarm into a short, beating double saw. Keep
    # the buckling pitch but bring the sync peak closer to the axle.
    burr = rotor()
    core = burr["synth"]
    core["layers"][1].update(semi=mod("expr.load", 3, 11), level="-4dB")
    core["layers"].append({"wave": "saw", "ratio": 1.017, "level": "-8dB"})
    core["filters"][0].update(q=0.69, cutoff=mod("expr.load", 630, 2.64))
    core["amp"] = "a=1.8ms d=108ms s=.64 r=16ms"
    part(
        "tooth",
        burr,
        -8.8,
        -0.11,
        auto={
            # The folder ticks at power-up. A second contact opens
            # before the musical gate and shuts after its release.
            "isolator": curve([(0, 1), (bite, 1), (bite + 1, 0), (bite + 49, 0), (bite + 50, 1)]),
            "engage": curve(
                [(0, 0), (bite + 1.68, 0), (bite + 1.94, 1), (bite + 47.53, 1), (bite + 47.94, 0)]
            ),
        },
        fx=[
            "wavefold kind=serge folds=.43 tone=.53 mix=.48",
            "hp cutoff=125",
            "lp cutoff=4250",
            {"type": "gain", "gain": mod("auto.engage", "-100dB", 100)},
            {"type": "gain", "gain": mod("auto.isolator", "0dB", -120)},
        ],
    )
    # Carve a slot round each of the second wrist's replies. Leave the
    # first side wide open and the room on the belt untouched.
    for track in tracks:
        if track["name"] not in ("tooth", "pawl", "inverter", "clutch"):
            continue
        points = [(0, 0)]
        for x, stop in [
            (3.66, 4),
            (9.61, 10),
            (13.74, 14),
            (21.53, 22),
            (40.81, 42),
            (44.47, 45),
            (45.68, 46),
            (47.61, 48),
        ]:
            points.extend(
                [(bite + x - 0.17, 0), (bite + x, 1), (bite + stop - 0.09, 1), (bite + stop, 0)]
            )
        assert "splitter" not in track.get("auto", {})
        track.setdefault("auto", {})["splitter"] = curve(points)
        track.setdefault("fx", []).append(
            {"type": "gain", "gain": mod("auto.splitter", "0dB", -28)}
        )
    # Let the alarm finish. Split F# F across the next bar:
    # up on the far side of the double F, down just before the snare.
    # The other hand opens at the octave and falls into the F.
    for right, name in enumerate(("spanner", "keyway")):
        for reply in (16, 48):
            if right:
                hit(name, reply + 3.73, "F#1,C#2^pm=.37^thump^up", 0.39, 0.94)
                hit(name, reply + 6.97, "F1,F2^pm=.41^thump", 0.58, 1)
            elif reply == 16:
                hit(name, reply + 6.914, "F1,C2^pm=.09^thump", 0.53, 0.96)
            else:
                hit(name, reply + 3.81, "F#2^pm=.04^haul=0>0>.07>-.18>-.82>-1", 2.12, 0.91)
                hit(name, reply + 6.89, "F1,C2^pm=.14^thump", 0.46, 0.96)
        hand = axle(right)
        hand["synth"] = {"pitch": mod("expr.haul", 0, 1)}
        part(
            name,
            hand,
            -16.9 if right else -17.8,
            0.78 if right else -0.78,
            auto={
                "vise": curve(
                    [
                        (0, 1),
                        (19.14, 1),
                        (19.62, 0),
                        (20.12, 0),
                        (20.34, 1),
                        (22.57, 1),
                        (22.86, 0),
                        (23.43, 0),
                        (23.75, 1),
                        (51.12, 1),
                        (51.6, 0),
                        (52.10, 0),
                        (52.38, 0.32),
                        (52.90, 0.32),
                        (53.17, 0),
                        (53.85, 0),
                        (54.13, 1),
                        (54.54, 1),
                        (54.83, 0),
                        (55.43, 0),
                        (55.75, 1),
                    ]
                )
            },
            fx=cabinet(right) + [{"type": "gain", "gain": mod("auto.vise", "0dB", -120)}],
        )
    # Lift the fretting hand a shade early so the low F before
    # each snare has space. Leave the scrape in the room alone.
    for track in tracks:
        if track["name"] not in ("drive", "ram", "clutch", "inverter", "pawl"):
            continue
        pads = [(0, 0)]
        for reply in (16, 48):
            pads.extend(
                [(reply + 2.93, 0), (reply + 3.16, 1), (reply + 4.54, 1), (reply + 4.88, 0)]
            )
            pads.extend([(reply + 5.84, 0), (reply + 6.14, 1), (reply + 7.61, 1), (reply + 7.9, 0)])
        assert "unload" not in track.get("auto", {})
        track.setdefault("auto", {})["unload"] = curve(pads)
        track.setdefault("fx", []).append({"type": "gain", "gain": mod("auto.unload", "0dB", -21)})
    assert not events
    # The two wrists get one stroke each. Reverse their jobs the
    # second time. Catch the fourth turn on the two low accents.
    motor_start = START["piston"]
    for flank, wrench in enumerate(("drift", "punch")):
        cutoff = [(0, 1)]
        for pass_no, offset in enumerate((16, 44)):
            low_pick = pass_no != flank
            tick = motor_start + offset + (4 - pass_no if low_pick else 0)
            phrase = "F1,C2^pm=.13^thump" if low_pick else "F#2,C#3^pm=.39^thump^up"
            hit(wrench, tick + 0.032 + flank * 0.017, phrase, 0.54 if low_pick else 0.43, 0.98)
            cutoff.extend(
                [
                    (tick - 0.12, 1),
                    (tick, 0),
                    (tick + (0.205 if low_pick else 0.48), 0),
                    (tick + (0.33 if low_pick else 0.72), 1),
                ]
            )
        part(
            wrench,
            axle(flank),
            -15.5 if flank else -15.4,
            0.8 if flank else -0.8,
            auto={"clampdown": curve(cutoff)},
            fx=cabinet(flank) + [{"type": "gain", "gain": mod("auto.clampdown", "0dB", -120)}],
        )
    # One bar of the kick retelling the reply through a sync oscillator.
    # Stop steel after the glue. The send to the bearing keeps its timing.
    lone = motor_start + 64
    cut_steel = curve([(0, 0), (lone - 0.19, 0), (lone, 1), (lone + 15.75, 1), (lone + 15.96, 0)])
    gates = [(0, 1)]
    for advance, root, width in [
        (0, "F#2", 0.34),
        (2, "F2,F3", 0.38),
        (4, "F#2,F#3", 1.26),
        (6, "F2", 1.06),
        (8, "B2", 0.30),
        (10, "F#2,F#3", 1.25),
        (12, "F2", 0.64),
        (14, "F1", 1.58),
    ]:
        pick = lone + advance
        hit("ratchet", pick + 0.021, root + "^load=.47>.99>.63>.12^pull=.1>0>0>-.32", width, 0.97)
        gates.extend(
            [(pick - 0.16, 1), (pick, 0), (pick + width - 0.15, 0), (pick + width + 0.04, 1)]
        )
    part(
        "ratchet",
        rotor(),
        -6.3,
        auto={"decouple": curve(gates)},
        fx=[
            "hp cutoff=59",
            "tape drive=.82 warmth=.39",
            "filter kind=peak cutoff=1480 q=1.3 gain=4dB",
            "lp cutoff=4850",
            {"type": "gain", "gain": mod("auto.decouple", "0dB", -120)},
        ],
    )
    for old_voice in tracks:
        if old_voice["name"] not in ("hook", "spring", "clutch"):
            continue
        assert "freewheel" not in old_voice.get("auto", {})
        old_voice.setdefault("auto", {})["freewheel"] = cut_steel
        old_voice.setdefault("fx", []).append(
            {"type": "gain", "gain": mod("auto.freewheel", "0dB", -96)}
        )
    # Bass and kick answer the spaces in the high line.
    for dry in tracks:
        if dry["name"] not in ("drive", "ram", "boot", "iron"):
            continue
        brace = [(0, 0)]
        pulses = (16, 64, 66, 68, 74) if dry["name"] == "iron" else (21, 47, 65, 67, 73, 78)
        for brace_step in pulses:
            mark = motor_start + brace_step
            brace.extend([(mark - 0.04, 0), (mark + 0.02, 1), (mark + 0.35, 1), (mark + 0.68, 0)])
        assert "brace" not in dry.get("auto", {})
        dry.setdefault("auto", {})["brace"] = curve(brace)
        dry.setdefault("fx", []).append(
            {
                "type": "gain",
                "gain": mod("auto.brace", "0dB", 2.2 if dry["name"] == "iron" else 1.45),
            }
        )
    # Make each short shove leave a hole on the upstroke.
    for player in tracks:
        if player["name"] not in ("drive", "ram", "boot", "pawl"):
            continue
        backbeat = [(0, 0)]
        for offbeat in (66, 68, 74):
            beat = motor_start + offbeat
            backbeat.extend(
                [(beat - 0.62, 0), (beat - 0.48, 1), (beat - 0.075, 1), (beat - 0.01, 0)]
            )
        assert "backbeat" not in player.get("auto", {})
        player.setdefault("auto", {})["backbeat"] = curve(backbeat)
        player.setdefault("fx", []).append(
            {"type": "gain", "gain": mod("auto.backbeat", "0dB", -4.8)}
        )
    # Four calls. Bend the low F up to the first answer, B. Reverse
    # the bend in the middle. Let the pin take over mid-phrase.
    rack = START["clamps"]
    for lap in range(4):
        turn_at = rack + lap * 32
        bent = ("F2", "B2", "F2", "F1")[lap]
        pull = (
            "0>0>.16>1.3>4.8>6>5.92",
            "0>.18>0>-.7>-5>-6>-6.18",
            "0>0>4.1>6.08>5.72>6",
            "0>0>0>1.4>5.9>6>6.1",
        )[lap]
        hit("chuck", turn_at + 12.047, bent + "^pm=.09^haul=" + pull, 2.76, 0.98)
        if lap == 2:
            hit("whistle", turn_at + 12.052, "F3^pull=" + pull + "^load=.12>.93>.49>.24", 2.19, 0.9)
        answer_at = turn_at + 16
        for slot, note, span in [(4, 47, 0.38), (5, 48, 1.28)]:
            if lap < 2:
                hit(
                    "chuck",
                    answer_at + slot + 0.04,
                    key(note) + "^pm=.16^haul=.17>0>-.14",
                    span,
                    0.96,
                )
            else:
                hit(
                    "whistle",
                    answer_at + slot + 0.04,
                    key(note + 12) + "^pull=.14>0>0^load=.27>1>.21",
                    span,
                    0.96,
                )
        if lap < 2:
            hit(
                "whistle",
                answer_at + (10.012 if not lap else 11.012),
                "F4^pull=-.15>0>0>-.19^load=.06>.94>.51>.21",
                1.32 if not lap else 0.36,
                0.96,
            )
        else:
            hit(
                "whistle",
                answer_at + 12.021,
                ("F4" if lap == 2 else "F5") + "^pull=.12>0>-.08^load=1>.7>.38",
                0.32,
                0.99,
            )
        if lap == 3:
            hit("whistle", answer_at + 14.61, "B5^pull=-.21>0>0>.11^load=1>.87>.54>.19", 0.68, 0.97)
    chuck = axle(True)
    chuck["synth"] = {"pitch": mod("expr.haul", 0, 1)}

    def choke(voice):
        # Stop the metal after the amp. Leave the first tom to carry the high F.
        pads = [(0, 1)]
        for t, _, length, _ in sorted(events[voice]):
            pads.extend([(t - 0.11, 1), (t, 0), (t + length - 0.09, 0), (t + length + 0.04, 1)])
        return {"choke": curve(pads)}

    clamp = {"type": "gain", "gain": mod("auto.choke", "0dB", -96)}
    part("chuck", chuck, -13.4, -0.19, auto=choke("chuck"), fx=cabinet(True) + [clamp])
    whistle = rotor()
    whistle["synth"]["layers"] = [
        {"wave": "pulse", "width": mod("expr.load", 0.09, 0.22), "level": "-6dB"},
        {"wave": "sine", "ratio": 2.002, "level": "-12dB"},
    ]
    part(
        "whistle",
        whistle,
        -5.1,
        0.22,
        auto=choke("whistle"),
        fx=["hp cutoff=251", "tape drive=.49 warmth=.62", "lp cutoff=4850", clamp],
    )

    def lift(points):
        changes = [(0, 0)]
        for start, end in points:
            changes.extend(
                [
                    (rack + start - 0.24, 0),
                    (rack + start - 0.04, 1),
                    (rack + end - 0.24, 1),
                    (rack + end - 0.04, 0),
                ]
            )
        return curve(changes)

    # Keep the room returns ringing. The second half loses a beat of
    # powered steel so the rim and hat have the machine to themselves.
    for hand in tracks:
        if hand["name"] == "hook":
            points = [(12, 128)]
        elif hand["name"] in ("ram", "boot", "drive"):
            points = [(88, 92), (120, 124)]
        else:
            continue
        assert "coastdown" not in hand.get("auto", {})
        hand.setdefault("auto", {})["coastdown"] = lift(points)
        hand.setdefault("fx", []).append(
            {"type": "gain", "gain": mod("auto.coastdown", "0dB", -96)}
        )
    # Shear. The right hand crowds four strokes into a beat. A fixed
    # low string carries them until the snare. Give the same shape to
    # the left in twice the space. No bed under the slow answer.
    cut_at = START["shear"]
    for j, root in enumerate((29, 32, 29, 30)):
        bar_start = cut_at + j * BAR
        hit("anvil", bar_start + 0.006, key(root) + "^pm=.18", 3.89, 0.98)
        for i, (x, p) in enumerate(
            zip((0, 1, 1.5, 3), (0, 7, 6, 0) if j % 2 == 0 else (0, 6, 7, 0), strict=True)
        ):
            pick = key(root + 12 + p) + f"^pm={0.41 if i == 3 else 0.71}^up={i % 2}"
            hit(
                "shuttle",
                bar_start + x + 0.022,
                pick,
                0.195 if x == 1 else 0.34 if x == 1.5 else 0.37,
                0.98,
            )
            hit(
                "counter",
                bar_start + 4 + 2 * x + 0.038,
                key(root + p) + f"^pm={0.24 if i == 3 else 0.37}^up={i % 2}",
                0.294 if x else 0.34,
                0.94,
            )
    for k, right, gain, pan in [
        ("anvil", False, -16, -0.12),
        ("shuttle", True, -14, 0.79),
        ("counter", False, -15.2, -0.74),
    ]:
        chain = cabinet(right)
        pads = choke(k)
        if k == "anvil":
            chain.append("lp cutoff=640")
            swell = [(0, 0)]
            for j in range(4):
                bar_start = cut_at + j * BAR
                swell.extend(
                    [
                        (bar_start, 0),
                        (bar_start + 0.35, 0),
                        (bar_start + 0.72, -8),
                        (bar_start + 0.94, -12),
                        (bar_start + 1.29, -5),
                        (bar_start + 1.72, -5),
                        (bar_start + 2.28, -9),
                        (bar_start + 2.75, -18),
                        (bar_start + 3, -18),
                        (bar_start + 3.14, -4),
                        (bar_start + 3.52, -7),
                        (bar_start + 3.82, -18),
                        (bar_start + 4.1, 0),
                    ]
                )
            pads["floor"] = curve(swell)
            chain.append({"type": "gain", "gain": mod("auto.floor", "0dB", 1)})
        else:
            chain.append("lp cutoff=2300" if right else "lp cutoff=1550")
            # Leave room for the high reply in the first two bars.
            welcome = [(0, 0)]
            for j in range(4):
                bar_start = cut_at + j * BAR
                if k == "shuttle":
                    welcome.extend(
                        [
                            (bar_start - 0.19, 0),
                            (bar_start - 0.07, -4 if j < 2 else 0),
                            (bar_start + 0.58, -4),
                            (bar_start + 0.94, -8),
                            (bar_start + 1.28, -8),
                            (bar_start + 1.47, 1),
                            (bar_start + 1.89, 1),
                            (bar_start + 2.18, 0),
                        ]
                    )
                else:
                    welcome.extend(
                        [
                            (bar_start + 4.7, 0),
                            (bar_start + 5.91, 3),
                            (bar_start + 6.23, 3),
                            (bar_start + 6.37, -9),
                            (bar_start + 6.85, 0),
                            (bar_start + 7.24, 0),
                            (bar_start + 7.38, -8),
                            (bar_start + 8.1, 0),
                            (bar_start + 10.18, 0),
                            (bar_start + 10.43, -9),
                            (bar_start + 11.05, 0),
                        ]
                    )
            pads["welcome"] = curve(welcome)
            chain.append({"type": "gain", "gain": mod("auto.welcome", "0dB", 1)})
        part(k, axle(right), gain, pan, auto=pads, fx=chain + [clamp])
    # Let the scrape rattle up to the third tom. Leave one pulse
    # falling out of tune in place of the last two retriggers.
    teeth[:] = [g for g in teeth if not 62 < float(g["at"][:-1]) * 4 - cut_at < 64]
    hit("sparkplug", cut_at + 62.76, "B3^pull=6>0>-1>-12^load=.94>.37>.14", 0.86, 0.94)
    coil = rotor()
    coil["synth"]["layers"] = [
        {"wave": "pulse", "width": mod("expr.load", 0.14, 0.27), "level": "-3dB"}
    ]
    part(
        "sparkplug",
        coil,
        -6.1,
        0.26,
        auto=choke("sparkplug"),
        fx=["hp cutoff=135", "tape drive=.48 warmth=.61", clamp],
    )
    for hand in tracks:
        if hand["name"] not in ("pawl", "drive", "ram", "inverter"):
            continue
        lane = [(0, 0)]
        for j in range(4):
            bar_start = cut_at + j * BAR
            amount = {
                "pawl": -84,
                "drive": -8,
                "ram": -5,
                "inverter": -16,
            }[hand["name"]]
            lane.extend(
                [
                    (bar_start - 0.17, 0),
                    (bar_start - 0.015, amount),
                    (bar_start + 3.81, amount),
                    (bar_start + 4, 0),
                    (bar_start + 4.67, 0),
                    (bar_start + 4.92, amount),
                    (bar_start + 8.58, amount),
                    (bar_start + 8.92, 0),
                ]
            )
        assert "gear" not in hand["auto"] and not hand.get("sends")
        hand["auto"]["gear"] = curve(lane)
        hand["fx"].append({"type": "gain", "gain": mod("auto.gear", "0dB", 1)})
    # Slip. Keep the two inside teeth of the slow answer. At first
    # the right string can hold its fret, the pulse has to hop. Then
    # the string catches the second stroke and finally takes both.
    slip_at = START["slip"]
    for lap25, root25 in enumerate((29, 29, 30, 29)):
        lug_at = slip_at + BAR * lap25
        hit("lug", lug_at + 0.024, key(root25) + "^pm=.26", 1.01, 0.94)
        near25, far25 = (60, 59) if lap25 % 2 == 0 else (59, 60)
        slot25 = 12.3 if lap25 % 2 == 0 else 5.13
        for shift25, note25 in [(0, near25), (1, far25)]:
            hit(
                "reed",
                lug_at + slot25 + shift25 + 0.028,
                key(note25) + "^pull=.15>0>0^load=.96>.56>.15",
                0.39 if not shift25 else 0.77,
                0.98,
            )
    # Split C B at 103⅓ seconds. In 10 One turns it around later.
    hit("reed", slip_at + 59.556, "C4^pull=.13>0>0^load=.93>.28", 0.51, 0.94)
    hit("lug", slip_at + 60.556, "B3^pm=.25", 1.97, 0.93)
    hit("lug", slip_at + 64.025, "F1^pm=.19", 1.02, 0.98)
    hit("reed", slip_at + 69.028, "C4^pull=.2>0>-.05^load=.84>.72>.36", 0.58, 0.96)
    hit("lug", slip_at + 70.025, "B2^pm=.37^up=1", 0.94, 0.95)
    hit("reed", slip_at + 100.027, "B3^pull=.23>0>0^load=.99>.76>.24", 0.56, 0.97)
    hit("lug", slip_at + 101.025, "C3^pm=.34", 1.72, 0.99)
    # Leave the fourth beat of bar seven. The guitar races the hat,
    # then stops dead to leave a beat of hiss before the wheels lock.
    hit("lug", slip_at + 113.124, "C4^pm=.39^up=1", 0.52, 0.97)
    hit("lug", slip_at + 114.124, "B3^pm=.11", 0.88, 0.96)
    part(
        "lug",
        axle(True),
        -13.9,
        0.55,
        auto=choke("lug"),
        fx=cabinet(True) + ["lp cutoff=2850", clamp],
    )
    reed25 = rotor()
    reed25["synth"]["layers"] = [
        {"wave": "pulse", "width": mod("expr.load", 0.055, 0.12), "level": "-3dB"}
    ]
    reed25["synth"]["amp"] = "a=1ms d=85ms s=.41 r=93ms"
    part(
        "reed",
        reed25,
        -6.4,
        -0.42,
        fx=["hp cutoff=204", "tape drive=.37 warmth=.52", "lp cutoff=4570"],
    )
    # Brake. The first call leaves three fret marks under the alarm.
    # At the second call the far guitar pulls F sharp into a fixed B.
    # Let B C trail the foot up high; hold F back a full sixteenth.
    drum26 = START["brake"]
    contact26 = axle(False)
    contact26["synth"] = {"pitch": mod("expr.haul", 0, 1)}
    for offset26, pitch26, length26 in [
        (12.142, 47, 0.32),
        (13.166, 48, 0.39),
        (14.173, 41, 0.71),
        (32.095, 35, 0.67),
        (34.09, 36, 0.62),
        (37.112, 41, 1.24),
    ]:
        hit("brush", drum26 + offset26, key(pitch26) + "^pm=.24^haul=.26>0>-.11", length26, 0.95)
    part(
        "brush",
        contact26,
        -13.1,
        -0.78,
        auto={
            **choke("brush"),
            "flick": curve(
                [
                    (0, 0),
                    (drum26 + 12.88, 0),
                    (drum26 + 13.08, 1),
                    (drum26 + 13.77, 1),
                    (drum26 + 14, 0),
                ]
            ),
        },
        fx=cabinet(False)
        + ["hp cutoff=155", clamp, {"type": "gain", "gain": mod("auto.flick", "0dB", -5)}],
    )
    # The pulse does not bend. Narrow the slot in the wheel, then open it.
    held26 = rotor()
    held26["synth"]["layers"] = [
        {"wave": "pulse", "width": mod("expr.load", 0.044, 0.29), "level": "-4dB"},
        {"wave": "sine", "ratio": 3.993, "level": "-14dB"},
    ]
    held26["synth"]["amp"] = "a=5ms d=88ms s=.72 r=17ms"
    hit("beacon", drum26 + 42.116, "B3^load=.23>.85>.11>.26>.97>.22>.08", 5.14, 0.94)
    part(
        "beacon",
        held26,
        -8.2,
        -0.55,
        auto=choke("beacon"),
        fx=["hp cutoff=218", "tape drive=.36 warmth=.43", "lp cutoff=5200", clamp],
    )
    far26 = axle(True)
    far26["synth"] = {"pitch": mod("expr.haul", 0, 1)}
    hit("tow", drum26 + 44.093, "F#2^pm=.09^haul=0>0>.42>3.6>5.08>5>4.92", 3.23, 0.99)
    for shift26, root26, cut26 in [(48.224, 59, 0.49), (50.238, 60, 0.46), (54.091, 41, 0.67)]:
        hit("tow", drum26 + shift26, key(root26) + "^pm=.25^up=1^haul=-.31>0>.06", cut26, 0.97)
    part(
        "tow",
        far26,
        -11.7,
        0.87,
        auto=choke("tow"),
        fx=cabinet(True)
        + ["hp cutoff=171", "filter kind=peak cutoff=380 q=1 gain=-5dB", "lp cutoff=3500", clamp],
    )
    # Restart. Two hands make three marks on the wheel. The solenoid
    # trips those contacts an octave higher and misses the fourth.
    restart27 = START["restart"] + 2 * BAR
    strikes27 = tuple(zip(HOOK, ROOT, strict=True))
    for right27, hand27 in enumerate(("yoke", "fork")):
        neck27 = axle(right27)
        neck27["synth"] = {"pitch": mod("expr.lift", 0, 1)}
        for i27, (at27, shift27) in enumerate(strikes27):
            # Throw F across the stage. Let the two Fs grind a semitone
            # apart across an octave before the solenoid takes the pick.
            if i27 < 2 and right27 != i27:
                continue
            p27 = 53 if right27 and i27 == 2 else 41 + shift27
            hit(
                hand27,
                restart27 + at27 + (BAR if i27 == 3 else 0) + 0.074 + 0.025 * right27,
                key(p27)
                + f"^pm={(0.72, 0.81, 0.23, 0.09)[i27]}^up={int(i27 == 1)}^lift="
                + ("-.3>0>.05>0" if right27 else ".41>.13>0>-.12"),
                (0.52, 0.48, 1.21, 0.44 if right27 else 1.82)[i27] - 0.04 * right27,
                0.97,
            )
        # Piston plays six blows at four times the speed. Take its
        # last two here: a high E cuts across the low F on the left.
        if right27:
            hit(hand27, restart27 + 26.849, "E3^pm=.16^up=1^lift=.21>0>-.19", 0.83, 0.99)
        part(
            hand27,
            neck27,
            -13.5 if right27 else -13.1,
            0.78 if right27 else -0.77,
            auto={
                **choke(hand27),
                "feed": curve(
                    [
                        (0, 1),
                        (restart27 + 3, 1),
                        (restart27 + 4, 0.24),
                        (restart27 + 7, 0.24),
                        (restart27 + 15, 0),
                    ]
                ),
            },
            fx=cabinet(right27)
            + [
                "hp cutoff=109",
                "filter kind=peak cutoff=369 q=1.12 gain=-4dB",
                "lp cutoff=5700",
                clamp,
                {"type": "gain", "gain": mod("auto.feed", "0dB", -3.1)},
            ],
        )
    solenoid27 = rotor()
    solenoid27["synth"]["layers"] = [
        {"name": "pin", "wave": "tri", "ratio": 2.003, "audible": False},
        {"wave": "sine", "pm": [{"from": "pin", "depth": mod("expr.load", 0.32, 3.7)}]},
        {"wave": "pulse", "width": mod("expr.load", 0.04, 0.23), "level": "-8dB", "ratio": 3.98},
    ]
    solenoid27["synth"]["amp"] = "a=.8ms d=45ms s=.48 r=11ms"
    for i27, (at27, shift27) in enumerate(strikes27[:3]):
        pull27 = ("7>1>0>0", "0>0>-.2", "0>0>5>5>-.14")[i27]
        hit(
            "solenoid",
            restart27 + BAR + at27 + 0.074,
            key(53 + shift27) + f"^pull={pull27}^load=.95>.5>.28>.12",
            (0.67, 0.42, 1.67)[i27],
            0.98,
        )
    part(
        "solenoid",
        solenoid27,
        -8.1,
        0.12,
        auto=choke("solenoid"),
        fx=["hp cutoff=145", "tape drive=.56 warmth=.49", "lp cutoff=4900", clamp],
    )
    # Relief. Leave the parked lead down. Split its B C F into two
    # exhalations. Let the low strings take the weight between them.
    relief28 = rotor()
    relief28["synth"]["layers"] = [
        {"name": "lip28", "wave": "sine", "ratio": 2.986, "audible": False},
        {"wave": "sine", "pm": [{"from": "lip28", "depth": mod("expr.load", 0.04, 1.31)}]},
        {"wave": "tri", "ratio": 2.007, "level": "-11dB"},
        {"wave": "pulse", "width": mod("expr.load", 0.21, -0.16), "level": "-18dB"},
    ]
    relief28["synth"]["amp"] = "a=6ms d=66ms s=.73 r=15ms"
    relief28["synth"]["filters"] = [
        {"kind": "lp", "cutoff": mod("expr.load", 999, 2.04), "q": 1.14}
    ]
    for lap28 in (0, 1):
        b28 = rack + (4 + 2 * lap28) * BAR
        for tooth28, slot28 in enumerate((2, 10)):
            name28 = ("B4", "F4", "F4", "B4")[2 * lap28 + tooth28]
            slur28 = ("-.34>0>.18>1>1>.88", ".19>0>0>-.15", ".18>0>0>-1>-.94", "-.31>0>.14>.06")[
                2 * lap28 + tooth28
            ]
            hit(
                "relief",
                b28 + slot28 + 0.053,
                name28 + f"^pull={slur28}^load=.13>.89>.46>.17>.09",
                (1.15, 0.84, 1.08, 0.98)[2 * lap28 + tooth28],
                0.96,
            )
        # Breathe through the jaws on five. Fall a fret the second
        # time; catch up with the left just before the snare.
        hand28, other28 = (("swage", "mandrel"), ("mandrel", "swage"))[lap28]
        hit(
            hand28,
            b28 + 5.046,
            "F#2^pm=.19^draw=" + (".12>0>-.04>-.99>-1" if lap28 else ".28>.04>0>-.11"),
            1.91,
            0.99,
        )
        hit(
            other28,
            b28 + (6.071 if lap28 else 6.514),
            ("F2" if lap28 else "F#2") + "^pm=.71^up=1^draw=.19>0>0",
            0.48,
            0.87,
        )
        # Crush sends the first seven back in reverse. Close the last
        # two teeth at twelve and fifteen underneath the alarm and rake.
        if lap28:
            hit(other28, b28 + 12.077, "F2^pm=.17^draw=0>0>2>5.89>6", 1.43, 0.97)
            hit(hand28, b28 + 15.048, "B1^pm=.81^up=1^draw=.18>0>0", 0.34, 0.96)
        # Steal the next two whistles for the strings. On the last
        # pass choke the C and give the end to the old F B squeal.
        hit(other28, b28 + 18.052, "F2^pm=.73^draw=.29>0>-.07", 0.51, 0.94)
        hit(hand28, b28 + 26.039, "C3^pm=.21^up=1^draw=.13>0>-.17", 0.37 if lap28 else 0.65, 0.97)
    for side28, tag28 in enumerate(("swage", "mandrel")):
        guitar28 = axle(side28)
        guitar28["synth"] = {"pitch": mod("expr.draw", 0, 1)}
        part(
            tag28,
            guitar28,
            -11.9 if side28 else -12.3,
            0.68 if side28 else -0.73,
            auto=choke(tag28),
            fx=cabinet(side28)
            + [
                "hp cutoff=111",
                "filter kind=peak cutoff=396 q=1.13 gain=-4dB",
                "lp cutoff=4440",
                clamp,
            ],
        )
    part(
        "relief",
        relief28,
        -10.1,
        -0.12,
        auto=choke("relief"),
        fx=["hp cutoff=262", "tape drive=.47 warmth=.49", "lp cutoff=3730", clamp],
    )
    assert not events
    teeth.sort(key=lambda g: float(g["at"][:-1]))
    return {
        "meta": {
            "title": "Kill the Flywheel",
            "artist": "chirpers",
            "track": 1,
            "album": "Rated for Violence",
        },
        "about": "Four clamps, a rising alarm. The wheel keeps turning after the contactor opens.",
        "tempo": BPM,
        "event_stable": True,
        "tail": "0s",
        "ceiling": "-1.3dB",
        "tracks": tracks,
        "buses": {
            "steel": {
                "auto": {"uncouple": cut_steel, "airgap": lift([(88, 92), (120, 128)])},
                "fx": [
                    "glue threshold=-17dB ratio=2 attack=24ms release=87ms mix=.58",
                    {"type": "gain", "gain": mod("auto.uncouple", "0dB", -96)},
                    {"type": "gain", "gain": mod("auto.airgap", "0dB", -96)},
                ],
            },
            "parallel": {
                "fx": [
                    "hp cutoff=109",
                    "compressor threshold=-33dB ratio=9 attack=3ms release=78ms makeup=9dB",
                    "tape drive=.57",
                ]
            },
            "bearing": {
                "auto": {
                    "friction": curve(
                        [(0, 0), (c - 1, 0), (c, 1), (wheel_stop, 0.42), (wheel_stop + 1, 0)]
                    ),
                },
                "fx": [
                    "width width=0",
                    {"type": "rollscore", "dry": 0, "gestures": teeth},
                    "hp cutoff=125",
                    {
                        "type": "ringbank",
                        "kind": "gonkulator",
                        "freq": mod("auto.friction", 0.17, 0.44),
                        "lfo": 0.07,
                        "drive": 0.71,
                        "tone": 0.62,
                        "mix": 0.55,
                    },
                    "lp cutoff=5800",
                    {"type": "gain", "gain": mod("auto.friction", "0dB", -1.75)},
                ],
            },
            "hangar": {
                "auto": {"door": curve(air)},
                "fx": [
                    "hp cutoff=325",
                    "reverb kind=plate decay=1.26s mix=1 predelay=29ms",
                    "lp cutoff=4800",
                    "compressor key=rotor threshold=-33dB ratio=4 attack=3ms release=130ms",
                    {"type": "gain", "gain": mod("auto.door", "-8dB", 10)},
                ],
            },
        },
        "master": {
            "auto": {
                # A stop before the two short chords, a catch in the middle.
                # Give the snare its own crest under the falling fourth.
                "notch": curve(
                    [(0, 0)]
                    + [
                        (t + x, g)
                        for x, g in [
                            (-0.45, 0),
                            (-0.32, -5),
                            (-0.08, -6.3),
                            (0.01, 1.22),
                            (0.23, 1.22),
                            (0.33, 2.31),
                            (0.88, 2.31),
                            (1.06, 0),
                            (3.50, 0),
                            (3.67, -2.8),
                            (3.98, -2.8),
                            (4.05, 1.0),
                            (4.35, 1.0),
                            (4.69, 0),
                            (4.91, 0),
                            (5.04, 1.56),
                            (5.57, 1.56),
                            (5.71, -3.1),
                            (5.92, -4.6),
                            (6.01, 1.32),
                            (6.23, 1.32),
                            (6.37, 2.16),
                            (6.94, 2.16),
                            (7.14, 0),
                            (7.82, 0),
                            (8, 0.53),
                            (8.92, 0.53),
                            (9.18, 0),
                            (10.38, 0),
                            (10.54, -3.1),
                            (10.9, -4.6),
                            (11.01, 1.32),
                            (11.55, 1.32),
                            (11.68, 0),
                            (11.88, -2.2),
                            (12, 1.12),
                            (12.18, 1.12),
                            (12.32, 2.47),
                            (12.54, 2.47),
                            (12.68, -0.82),
                            (12.9, -1.7),
                            (13.01, 0.84),
                            (13.68, 0.84),
                            (13.84, -2.3),
                            (13.97, -2.3),
                            (14.04, 0.91),
                            (14.49, 0.91),
                            (14.72, -2.8),
                            (14.89, -2.8),
                            (15, 1.1),
                            (15.30, 1.1),
                            (15.38, 0),
                            # Clamp the end of C, then open on the low chord.
                            (15.51, -10),
                            (15.91, -11),
                            (16, 0.71),
                            (16.82, 0.71),
                            (17, 0),
                        ]
                    ]
                ),
                # Lean out the heat around the alarm, not the kick or the bass root.
                "file": curve(
                    [
                        (0, 0),
                        (START["slip"] - BAR, 0),
                        (START["slip"], 1),
                        (START["coast"] - BAR, 1),
                        (START["coast"], 0),
                        (START["restart"], 0),
                        (START["restart"] + BAR, 0.65),
                        (START["press"], 0.75),
                        (START["burn"] - BAR, 0.56),
                        (START["burn"] - BAR + 0.4, 0),
                    ]
                ),
                "surge": curve(
                    [
                        (0, 0),
                        (START["clamps"] + 6 * BAR, 0),
                        (START["sky"] - 1, 0),
                        (START["sky"], 1),
                        (START["shear"] - BAR, 1),
                        (START["shear"], 0.57),
                        (START["slip"] - BAR, 0.57),
                        (START["slip"], 0),
                        (START["press"] - 1, 0),
                        (START["press"], 0.43),
                        (START["burn"] - BAR, 0.43),
                        (START["burn"] - BAR + 0.4, 0),
                        # Leave the scrape and wide return clear of the ride.
                        (END, 0),
                    ]
                ),
                "vent": curve(
                    [
                        (0, 0),
                        (START["clamps"], 0),
                        (START["sky"], 0.46),
                        (START["shear"], 0.46),
                        (START["slip"], 0),
                        (START["press"], 0),
                        (START["burn"] - BAR, 0),
                        (START["burn"], 0.71),
                        (START["burn"] + 7 * BAR, 0.84),
                        (START["burn"] + 11 * BAR, 1),
                        (START["brake"] - 2, 1),
                        (START["brake"], 0),
                    ]
                ),
                "hiss": curve(
                    [
                        (0, 0),
                        (START["restart"], 0),
                        (START["restart"] + 3 * BAR, 0.88),
                        (START["press"], 1),
                        (START["burn"] - BAR, 1),
                        (START["burn"], 0),
                    ]
                ),
                "brake": curve([(0, 0), (END - 4.1, 0), (END - 3.85, 1)]),
                # Push the last roll back in the room. Open it before the first downstroke.
                "distance": curve(
                    [
                        (0, 0),
                        (START["restart"] + 3 * BAR, 0),
                        (START["restart"] + 4 * BAR, 1),
                        (START["restart"] + 6 * BAR, 0.89),
                        (START["press"] - 10, 0.57),
                        (START["press"] - 0.7, 0),
                    ]
                ),
                "clear": curve(
                    [
                        (0, 0),
                        (4 * BAR, 0),
                        (START["piston"], 0.38),
                        (START["sky"], 1),
                        (START["shear"], 0.59),
                        (c, 0.28),
                        (START["restart"], 0.97),
                        (START["press"], 0.76),
                        (START["burn"], 1),
                        (START["burn"] + 12 * BAR, 0),
                    ]
                ),
            },
            "fx": [
                "hp cutoff=28",
                {
                    "type": "filter",
                    "kind": "peak",
                    "cutoff": 356,
                    "q": 1.02,
                    "gain": mod("auto.clear", "0dB", -3.7),
                },
                {
                    "type": "filter",
                    "kind": "peak",
                    "cutoff": 377,
                    "q": 1.44,
                    "gain": mod("auto.vent", "0dB", -4.65),
                },
                {
                    "type": "filter",
                    "kind": "highshelf",
                    "cutoff": 6500,
                    "gain": mod("auto.hiss", "0dB", -3.7),
                },
                {
                    "type": "filter",
                    "kind": "highshelf",
                    "cutoff": 5790,
                    "gain": mod("auto.file", "0dB", -3.1),
                },
                "glue threshold=-14dB ratio=2 attack=22ms release=97ms mix=.78",
                "gain gain=4dB",
                "limiter ceiling=-1.6dB release=62ms",
                # Lift the first refrain after the limiter so the snare keeps its edge.
                {"type": "gain", "gain": mod("auto.surge", "1.65dB", 0.83)},
                {"type": "gain", "gain": mod("auto.distance", "0dB", -3.9)},
                {"type": "gain", "gain": mod("auto.notch", "0dB", 1)},
                {"type": "gain", "gain": mod("auto.brake", "0dB", -120)},
            ],
        },
    }


if __name__ == "__main__":
    path = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).resolve().parents[3] / "songs/chirpers17-t1.yaml"
    )
    path.write_text(json.dumps(build(), indent=2) + "\n")
