"""Glass / Return, d419064e1. The fourth voice goes missing, never the beat.

The events are sample addresses from the two pinned seed-zero performances.
Slots name physical parts, not successive note indices: an omission must leave
an actual empty seat. The two source grids are 144 bpm, 25 exposures per beat.
"""

import json
from dataclasses import dataclass

import numpy as np
from filament import aperture
from print import digest

TEETH = (0, 3, 6, 8, 10, 13)
WINDOWS = {9: (8000, 8800), 10: (9600, 10400)}


@dataclass(frozen=True)
class Stroke:
    slot: int
    at: float
    key: int
    force: float
    voice: str


def passage(events, names, lo, hi):
    return sorted(
        (a / 800, b / 800, p, v / 127, name)
        for name in names.split()
        for a, b, p, v in events[name]
        if lo <= round(a / 800) < hi
    )


def order(events, number, lower=False):
    """Return the 6,5,6 (or continuous six) articulations with their measured microtiming."""
    if number == 9 and not lower:
        names = "grip slip"
        patterns = [(8200, 2, 2), (8400, 2, 2), (8600, 1, 0)]
        degrees = (5, 5, 6, 0, 5, 4)
    elif number == 10:
        names = "axle" if lower else "spline detent halo"
        patterns = [(10000, 1, 0), (10100, 1, 0), (10200, 1, 0)]
        degrees = (4, 5, 0, 6, 5, 5) if lower else (4, 11, 4, 0, 11, 6)
    else:
        raise ValueError("need the glass hands or the two registers of Return")
    strikes = []
    for i, (start, stretch, delay) in enumerate(patterns):
        played = passage(events, names, start, start + 100 * stretch)
        slots = [j for j in range(6) if lower or i != 1 or j != 3]
        if len(played) != len(slots):
            raise ValueError(f"{names} phrase {i} has {len(played)} strokes")
        for j, (a, _, key, force, voice) in zip(slots, played, strict=True):
            late = number == 9 and (i, j) in ((1, 1), (2, 5))
            target = start + 6.25 * (delay + stretch * TEETH[j] + late)
            if abs(a - target) > 1 or key % 12 != degrees[j]:
                raise ValueError(
                    f"{voice} wrong seat {j}: expected {target}, got {a} key {key}"
                )
            strikes.append(Stroke(j, a, key, force, voice))
    return strikes


def load(reel, number):
    _, meta = reel.bus(number)
    file = reel.root / f"chirpers17-t{number}.yaml"
    if (
        digest(file) != meta["source_sha256"]
        or meta["plan"] != {9: "d0eb2c927415a358", 10: "49382d08bbb75650"}[number]
    ):
        raise ValueError("need the sealed Glass and Return proof inputs")
    tracks = {t["name"]: t for t in json.loads(file.read_text())["tracks"]}
    return meta["events"], tracks


def hammer(strokes, start, stop):
    """Two independent responses per seat. The linkage recoils, the light rings longer."""
    field = np.zeros((stop - start, 6, 2), "f4")
    for hit in strokes:
        k = round(hit.at) - start
        if not 0 <= k < len(field):
            raise ValueError("strike outside the shot")
        a = np.arange(min(65, len(field) - k), dtype=float)
        f = hit.force
        field[k : k + len(a), hit.slot, 0] += f * np.exp(-a * 0.097) * np.cos(a * 0.304)
        field[k : k + len(a), hit.slot, 1] += f * np.exp(-a * 0.067)
    return field


def draw_bow(notes, score, frames):
    """Read draw and bite from the patch's per-note expression, absent from MIDI."""
    tokens = [word for word in score.split() if not word.startswith("R/")]
    if [p for _, _, p, _, _ in notes] != [71, 66, 64, 65, 59, 54]:
        raise ValueError("expected the six Bow gestures")
    out = np.zeros((len(frames), 3), "f4")
    for (start, end, key, amp, _), token in zip(notes, tokens, strict=True):
        fields = dict(field.split("=", 1) for field in token.split("^")[1:])
        u = (frames - start) / (end - start)
        gate = (u >= 0) * np.exp(-np.maximum(0, frames - end) / 5.0)

        def lane(name, fields=fields, u=u):
            values = np.asarray(fields[name].split(">"), float)
            return np.interp(u, np.linspace(0, 1, len(values)), values)

        draw = lane("draw")
        bite = lane("bite")
        out[:, 0] += gate * draw
        out[:, 1] += gate * amp * bite
        out[:, 2] += gate * (key - 60 + draw) / 12
    return out


def strings(events, tracks):
    lo, hi = WINDOWS[9]
    frames = np.arange(lo, hi) + 0.5
    bow = draw_bow(passage(events, "bow", lo, hi), tracks["bow"]["score"], frames)
    notes = order(events, 9)
    # In addition to ringing the string, a pick displaces the rib nearer the corresponding hand.
    direction = np.zeros((hi - lo, 6), "f4")
    for hit in notes:
        a = frames - hit.at
        direction[:, hit.slot] += (
            (a >= 0)
            * np.exp(-np.maximum(a, 0) / 17)
            * (-1 if hit.voice == "grip" else 1)
        )
    return hammer(notes, lo, hi), direction, bow


def engine(events, tracks):
    lo, hi = WINDOWS[10]
    low = hammer(order(events, 10, True), lo, hi)
    high = order(events, 10)
    # Three ascents before the reversal. Do not merge the two independent B3 attacks.
    rise = passage(events, "spline detent halo", lo, 9900)
    if [key for a, b, key, v, name in rise] != [40, 47, 48, 52, 59, 59, 64, 71, 72]:
        raise ValueError("expected E B C / E B B / E B C")
    for i, (a, _, key, v, name) in enumerate(rise):
        high.append(Stroke((i // 3) * 2 + (i % 3 != 0), a, key, v, name))

    def lane(name, key):
        return aperture(tracks[name]["auto"][key]["points"], hi)[lo:hi]

    return hammer(high, lo, hi), low, lane("halo", "glass"), lane("jawR", "crossing")
