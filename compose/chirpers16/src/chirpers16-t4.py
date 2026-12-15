"""The Rain Index, 04. Coin-Op Weather: eleven small teeth turn a four-beat wheel."""

import json
import sys
from collections import defaultdict
from pathlib import Path

BPM = 126
S = 12  # ticks per sixteenth
BEAT, BAR = 4 * S, 16 * S
TEETH = 11
ROWS = (
    "slot",
    "coin",
    "coin2",
    "change",
    "fog",
    "motor",
    "coin3",
    "coin4",
    "change2",
    "refund",
)
END = len(ROWS) * TEETH * BAR
# Two four-bar sentences and a three-bar question. The lost bar is the coin.
HARMONY = {
    "slot": "ADADAGFDGDE",
    "coin": "ADGFADCFBGE",
    "coin2": "ADGFADCFBGE",
    "change": "CBFACDFABGE",
    "fog": "FFCCDDGGADE",
    "motor": "DGCDGFCADEE",
    "coin3": "ADGFADCFBGE",
    "coin4": "ADGFCDGFBGE",
    "change2": "CBFACDFABbX",
    "refund": "ACFfbXcfcXc",
}
# bass, short answer, stab, cut-up top note
VOICING = {
    "A": ("A1", "E2", "G3,B3,C4,E4", "E5"),
    "D": ("D2", "A2", "F#3,C4,E4,A4", "F#5"),
    "G": ("G1", "D2", "B3,D4,F#4,A4", "D5"),
    "C": ("C2", "G2", "G3,B3,D4,E4", "G4"),
    "F": ("F1", "C2", "A3,C4,E4,B4", "E5"),
    "E": ("E2", "B2", "G3,B3,D4,A4", "B4"),
    "B": ("B1", "F#2", "A3,C4,E4,F#4", "A4"),
    "f": ("F1", "C2", "Ab3,C4,Eb4,G4", "Eb5"),
    "b": ("Bb1", "F2", "Ab3,C4,D4,F4", "D5"),
    "X": ("G1", "D2", "G3,B3,D4,F4", "B4"),
    "c": ("C2", "G2", "G3,Bb3,D4,Eb4", "G4"),
}
# 0, 3, 6, 8 out of eleven. A thumb on the lid cuts the decay off the last note.
CATCH = ("E5", "C5", "B4", "G4")
LIFT = ("A4", "C5", "D5", "F#5")
# The long tune ignores the ratchet: two linked breaths ending on a suspended fourth.
TUNE = [
    ((0, "C5", 6), (7, "B4", 2), (10, "G4", 5)),
    ((2, "A4", 3), (6, "F#4", 8)),
    ((0, "B4", 4), (5, "D5", 3), (9, "A4", 6)),
    ((0, "G4", 6), (8, "E4", 7)),
    ((0, "E4", 5), (6, "G4", 3), (10, "C5", 5)),
    ((0, "B4", 5), (6, "A4", 3), (10, "F#4", 5)),
    ((0, "E4", 7), (8, "D4", 2), (11, "G4", 4)),
    ((1, "A4", 9),),
    ((0, "C5", 4), (6, "B4", 3), (10, "A4", 5)),
    ((0, "D5", 8), (10, "B4", 4)),
    ((0, "A4", 9),),
]


def score(events):
    out = []
    cursor = 0
    for t, key, dur, v in sorted(events):
        assert cursor <= t < t + dur <= END, (cursor, t, key, dur)
        if t > cursor:
            out.append(f"R/{(t - cursor) / BEAT:.9f}b")
        out.append(f"{key}/{dur / BEAT:.9f}b@{v:.3f}")
        cursor = t + dur
    if cursor < END:
        out.append(f"R/{(END - cursor) / BEAT:.9f}b")
    return " ".join(out)


def build():
    lanes = defaultdict(list)
    for row, section in enumerate(ROWS):
        start = row * TEETH * BAR
        assert len(HARMONY[section]) == TEETH
        opening = section == "slot"
        hook = section.startswith("coin")
        shuffle = section.startswith("change")
        soft = section == "fog"
        closing = section == "refund"
        reprise = section in ("coin3", "coin4", "change2")
        # At 126, the previous track's quarter is three eighths. Tip those
        # slow drops out one by one before the quarter-note motor catches.
        if opening or soft:
            ebb = ("B3", "C#4", "E4", "F#4", "A4", "G4", "E4", "D4")
            for i, k in enumerate(ebb if opening else reversed(ebb)):
                lanes["tape"].append((start + i * BEAT * 3 // 2, k, BEAT, 0.62))
        for bar, key in enumerate(HARMONY[section]):
            t = start + BAR * bar
            root, reply, chord, splash = VOICING[key]
            # Swing only the offbeat fingers; the kick and the escapement stay put.
            swing = (0, 2, 4, 5, 6, 7, 6, 5, 4, 2, 0)[bar]
            fill = bar in (3, 7, 10)
            stop = BAR - BEAT if bar == 10 and section not in ("coin", "coin3") else BAR

            def hit(track, at, pitch, length, vel, t=t, stop=stop):
                if at < stop:
                    lanes[track].append((t + at, pitch, min(stop - at, length), vel))

            # Two breath marks. Spend the last bar paying the coin back in
            # half-lengths against the missing kick. The answer moves down an octave.
            if bar == 10 and section in ("coin2", "coin4"):
                for j, k in enumerate((0, 36, 66, 90, 108, 120)):
                    note = ("E5", "C5", "B4", "G4", "C5", "E5")[j]
                    if reprise:
                        note = note[:-1] + str(int(note[-1]) - 1)
                    hit("copper", k, note, 8, 0.77 - j * 0.064)
                continue
            drive = (
                hook
                or (opening and bar >= 7)
                or (closing and bar < 4)
                or (section == "motor" and bar > 1)
            )
            if shuffle:
                # The motor coasts: eleven-step kick, a finger tapping on the
                # case every fifth sixteenth and a tiny pinched double-stroke.
                for s in range(16):
                    u = bar * 16 + s
                    # In the second exchange the answer falls a step earlier;
                    # pinch an extra kick out of every second revolution.
                    if u % TEETH in (0, 5 if reprise else 6):
                        hit("tread", s * S, "A1", 17, 0.85 if u % TEETH == 0 else 0.68)
                    if reprise and u % (2 * TEETH) == 8:
                        hit("tread", s * S, "E2", 10, 0.59)
                    if u % 5 == 0:
                        hit("palm", s * S + 1, "rs", 6, 0.69)
                    if u % TEETH in (3, 8, 9):
                        hit("tin", s * S, "B3", 5, 0.61 if u % TEETH != 9 else 0.43)
            if drive:
                for q in range(4):
                    if section == "coin3" and bar == 10 and q >= 2:
                        continue
                    if fill and q == 3:
                        continue
                    hit("tread", q * BEAT, "A1", 17, (0.96, 0.83, 0.91, 0.87)[q])
                    if q % 2:
                        hit("palm", q * BEAT + 1, "cp", 12, 0.85)
                    hit(
                        "tin",
                        q * BEAT + 2 * S + swing,
                        "F#3" if q == 2 else "E3",
                        7,
                        0.55 if q % 2 else 0.71,
                    )
                if not opening and not closing:
                    for j in (1, 5, 7, 9, 13, 15):
                        if (j + bar + row) % 4:
                            hit(
                                "brush",
                                j * S + swing,
                                "C4",
                                4,
                                0.38 + 0.08 * ((j + row) % 3),
                            )
            if not (
                (opening and bar < 5) or (soft and bar < 8) or (closing and bar > 8)
            ):
                if soft or (closing and bar >= 4):
                    hit("round", 0, root, BAR - 31, 0.52)
                elif shuffle:
                    for j in (0, 6, 13):
                        hit("spring", j * S, reply if j == 6 else root, 2 * S, 0.69)
                    hit("round", S, root, 5 * S, 0.72)
                else:
                    hit("round", 2 * S + swing, root, 5 * S, 0.86)
                    hit("round", 10 * S + swing, root, 3 * S, 0.72)
                    hit("spring", (8 if bar % 2 else 7) * S, reply, S * 2, 0.77)
                    if bar in (2, 5, 8):
                        hit("spring", 14 * S, root, S, 0.59)
            shelter = soft or opening or closing or section in ("coin2", "coin4")
            if shelter and bar < 10 and (not opening or bar >= 2):
                hit(
                    "awning",
                    0,
                    ",".join(chord.split(",")[1:]),
                    BAR - 21,
                    0.62 if soft else 0.48,
                )
            if hook or section == "motor":
                steps = (2, 10) if bar % 2 else (2, 7, 14)
                for j, k in enumerate(steps):
                    hit(
                        "stamp",
                        k * S + swing,
                        chord,
                        7 if j else 17,
                        0.63 if j else 0.74,
                    )
            if section in ("coin2", "coin4", "coin3") or (soft and bar >= 4):
                for j, (k, n, dur) in enumerate(TUNE[bar]):
                    if section == "coin3" and j > 0:
                        continue
                    hit("canary", k * S, n, dur * S - 2, 0.71 if not soft else 0.57)
                    if section == "coin4" and j == 0:
                        hit(
                            "tape",
                            k * S + 6,
                            n[:-1] + str(int(n[-1]) - 1),
                            dur * S - 2,
                            0.64,
                        )
            # 16 turns of 11 steps make 11 bars. Cross the bar rather than
            # resetting. At each reunion there is one new way of spending it.
            for s in range(16):
                turn, phase = divmod(bar * 16 + s, TEETH)
                if phase not in (0, 3, 6, 8):
                    continue
                j = (0, 3, 6, 8).index(phase)
                if (
                    (opening and bar < 3)
                    or (closing and bar > 4)
                    or (soft and (bar < 6 or j > 0))
                ):
                    continue
                if shuffle and j in (1, 3):
                    continue
                if (opening or section in ("motor", "coin3")) and j == 2:
                    continue
                if phase == 0:
                    hit("token", s * S, "D3" if turn % 2 else "A2", 10, 0.80)
                line = LIFT if turn % 4 == 3 and not closing else CATCH
                note = line[j]
                if shuffle:
                    note = splash if not j else line[3 - j]
                if reprise and turn % 2 and j in (1, 2):
                    note = note[:-1] + str(int(note[-1]) - 1)
                hit(
                    "copper" if j % 2 == 0 else "nickel",
                    s * S,
                    note,
                    16 if not j else 7,
                    (0.77, 0.48, 0.56, 0.44)[j],
                )
            if (fill and drive) or (shuffle and bar % 2):
                # One beat sampled as a grid of notes. On the return the
                # gaps open rather than close, while the little gong rings on.
                offsets = (0, 15, 27, 36, 42) if not reprise else (0, 6, 15, 27, 42)
                for j, off in enumerate(offsets):
                    hit(
                        "skip",
                        stop - BEAT + off,
                        splash,
                        4,
                        0.39 + 0.09 * j if not reprise else 0.77 - 0.08 * j,
                    )
                hit("rim", stop - BEAT, splash, 18, 0.58)
            if soft and bar in (4, 7, 10):
                hit("rim", 0, splash, 27, 0.52)
            if closing and bar >= 4:
                # Pass the handle to track 5: a G, held open, then Bb and C.
                n = ("E4", "Eb4", "D4", "G4", "Bb4", "C5", "G4")[bar - 4]
                hit("tape", 0, n, BEAT * 2, 0.66)
                if bar in (6, 8, 10):
                    hit("rim", BEAT, n, 18, 0.57)
    tracks = []

    def track(name, patch, gain, pan=0, send=None, fx=()):
        tr = {
            "name": name,
            "patch": patch,
            "score": score(lanes.pop(name)),
            "gain": f"{gain}dB",
            "pan": pan,
        }
        if send is not None:
            tr["sends"] = {"alley": f"{send}dB"}
        if fx:
            tr["fx"] = list(fx)
        tracks.append(tr)

    def synth(about, layers, amp, **kw):
        return {"about": about, "synth": {"layers": layers, "amp": amp, **kw}}

    tread = synth(
        "Rubber kick with a pitch kink and a short papery click.",
        [
            "sine",
            "triangle ratio=2 level=-13dB",
            {"type": "noise", "color": "pink", "level": "-31dB"},
        ],
        "1ms 159ms 0.09 56ms",
        env={"kink": "0.2ms 31ms 0 15ms"},
        pitch={"value": 0, "mod": [{"src": "env.kink", "amount": 26}]},
        drive=0.24,
    )
    bass = synth(
        "Round bass under the syncopated spring.",
        ["sine", "sine ratio=2 level=-9dB", "sine ratio=3 level=-16dB"],
        "5ms 93ms 0.74 42ms",
    )
    copper = synth(
        "Half-damped coin with a falling contact pitch.",
        ["sine", "sine ratio=2.42 level=-9dB", "sine ratio=3.96 level=-16dB"],
        "1ms 75ms 0.21 60ms",
        env={"tip": "1ms 22ms 0 10ms"},
        pitch={"value": 0, "mod": [{"src": "env.tip", "amount": 2.1}]},
    )
    canary = synth(
        "A soft pulse lead opens its filter on the first eighth.",
        [
            {
                "wave": "pulse",
                "width": {"value": 0.37, "mod": [{"src": "lfo.air", "amount": 0.16}]},
            },
            "triangle cents=8 level=-7dB",
        ],
        "21ms 235ms 0.53 164ms",
        lfo={"air": {"wave": "triangle", "rate": "4.3hz"}},
        env={"light": "86ms 259ms 0.19 165ms"},
        filters=[
            {
                "kind": "lp",
                "cutoff": {"value": 834, "mod": [{"src": "env.light", "amount": 1.68}]},
                "q": 0.78,
            }
        ],
    )
    track("tread", tread, -5)
    track(
        "round",
        bass,
        -7,
        fx=[
            {
                "type": "pump",
                "on": "tread",
                "depth": "-5dB",
                "attack": "2ms",
                "release": "110ms",
            }
        ],
    )
    track("spring", "cz-bass", -5, 0.06, fx=["hp cutoff=79", "lp cutoff=1750"])
    track(
        "palm",
        "909",
        5,
        0.12,
        -13,
        ["filter kind=peak cutoff=1640Hz q=1.75 gain=-4.6dB", "lp cutoff=6900"],
    )
    track("tin", "nias-druri", -10, -0.18, fx=["hp cutoff=4700", "lp cutoff=13300"])
    track(
        "brush", "yami-iranmeylek", -9, 0.31, fx=["hp cutoff=3400", "lp cutoff=10300"]
    )
    track("token", "yami-vakong", -4, 0.13, -16, ["hp cutoff=160", "lp cutoff=3500"])
    track("stamp", "house-chord", -4, -0.09, fx=["hp cutoff=226", "lp cutoff=4300"])
    track("awning", "juno-pad", -12, 0.12, -15, ["hp cutoff=220", "lp cutoff=2400"])
    track("copper", copper, -13, -0.33, -11)
    track("nickel", "yami-sira", -9, 0.38, -13, ["lp cutoff=5600"])
    track("skip", "chip-metal", -11, 0.24, -15, ["hp cutoff=710", "lp cutoff=6300"])
    track("rim", "nias-faritia", -8, -0.27, -8, ["lp cutoff=6950"])
    track(
        "canary",
        canary,
        -14,
        -0.05,
        -12,
        [
            "filter kind=peak cutoff=370Hz q=1.1 gain=-2dB",
            "delay time=3/16 mix=0.16 feedback=0.29",
        ],
    )
    track("tape", "tape-piano", -6, 0.16, -13)
    assert not lanes
    return {
        "meta": {
            "title": "Coin-Op Weather",
            "artist": "chirpers",
            "album": "The Rain Index",
            "track": 4,
        },
        "about": "Eleven teeth over four quarters. The coin returns as a little tune in C minor.",
        "tempo": BPM,
        "ceiling": "-1.2dB",
        "tail": "4s",
        "event_stable": True,
        "buses": {
            "alley": {
                "fx": [
                    "hp cutoff=370",
                    "reverb kind=plate decay=1.65s mix=1 predelay=13ms",
                ]
            }
        },
        "tracks": tracks,
        "master": {
            "fx": [
                "hp cutoff=27",
                "filter kind=peak cutoff=520Hz q=1 gain=-3.4dB",
                "filter kind=peak cutoff=1650Hz q=1.18 gain=-2.3dB",
                "gain gain=8.5dB",
                "limiter ceiling=-1.4dB release=98ms",
            ]
        },
    }


if __name__ == "__main__":
    out = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).resolve().parents[3] / "songs/chirpers16-t4.yaml"
    )
    out.write_text(json.dumps(build(), indent=2) + "\n")
