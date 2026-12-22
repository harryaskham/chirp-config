"""The Last Machine. One wound string across the empty causeway, driven from the pinned score."""

import json

import numpy as np
from pylons import ease


def aperture(points, frames):
    """Integrate the actual Shutter lane, including both ramps inside each exposure."""
    knots = np.array([float(beat.removesuffix("b")) * 25 for beat, _ in points])
    levels = np.array([power for _, power in points])
    if (
        knots[0] != 0
        or levels[0] != 0
        or levels[-1] != 0
        or not (np.diff(knots) > 0).all()
    ):
        raise ValueError("expected a closed Shutter between strokes")
    t = np.arange(frames + 1)
    grid = np.union1d(t, knots)
    brightness = np.interp(grid, knots, levels)
    integral = np.r_[
        0, np.cumsum(np.diff(grid) * (brightness[1:] + brightness[:-1]) * 0.5)
    ]
    return np.diff(integral[np.searchsorted(grid, t)])


def winding(root, meta, state):
    events = meta["events"]
    if not events.get("shutter"):
        return state
    source = root / "chirpers17-t10.yaml"
    (track,) = (
        item
        for item in json.loads(source.read_text())["tracks"]
        if item["name"] == "shutter"
    )
    points = track["auto"]["beam"]["points"]
    return np.column_stack((state, excite(events, points, len(state)))).astype("f4")


def excite(events, points, frames):
    # The same wire is pulled three times, first by the field, then a jaw,
    # finally the hand saw. Ring across the gaps; only light follows the shutter.
    t = np.arange(frames)
    beam = aperture(points, frames)
    tension = np.zeros(frames)
    draw = np.zeros(frames)
    echo = np.zeros(frames)
    heat = np.zeros(frames)
    side = np.zeros(frames)
    if len(events["shutter"]) != 3:
        raise ValueError("expected three jams")
    for (a, b, _, _), name in zip(
        events["shutter"], ["field", "jawL", "ripcord"], strict=True
    ):
        if not 11499 <= a / 800 < b / 800 <= 12400:
            raise ValueError("expected Shear")
        # Pair by note identity near the start of the bar, not gate size.
        (pull,) = (n for n in events[name] if abs(n[0] - a) < 800 * 12 and n[2] == 42)
        age = (800 * t - pull[0]) / 48000
        u = np.clip(age * 48000 / (pull[1] - pull[0]), 0, 1)
        # Three pulls of the same fifth; accelerate the inflection too.
        steps = {
            "field": [0, 0, 0.37, 1.91, 4.87, 6.93, 7],
            "jawL": [0, 0.37, 1.91, 4.87, 6.93, 7],
            "ripcord": [0, 0.47, 4.87, 7],
        }[name]
        rise = np.interp(u, np.linspace(0, 1, len(steps)), steps) / 7
        let_go = ease(b / 800 - 7, b / 800 + 9, t)
        tension += ease(a / 800 - 21, a / 800, t) * (1 - let_go)
        draw += rise * (1 - let_go)
        echo += (
            np.sin(age * 29)
            * np.exp(-4.9 * np.maximum(0, age))
            * (age >= 0)
            * (1 - let_go)
        )
    # The road is gone by End. Now the four notes catch the wire from
    # opposite walls. An octave drop on the last B takes the copper with it.
    strikes = events.get("striker", [])
    if strikes:
        for j, (a, b, key, v) in enumerate(strikes):
            if not 12400 <= a / 800 < b / 800 < 12790:
                raise ValueError("expected Alarm")
            age = (t - round(a / 800)) / 60
            live = (age >= 0) * (1 - ease(b / 800 + 4, b / 800 + 19, t))
            strike = (v / 127) * np.exp(-4 * np.maximum(0, age)) * live
            heat += strike
            side += (-1 if j % 2 else 1) * strike
            echo += np.sin(32 * age) * strike
            draw += strike * (key - 57) / 15
        start = strikes[0][0] / 800
        end = strikes[-1][1] / 800
        tension += ease(start - 18, start, t) * (1 - ease(end, end + 20, t))
        draw -= ease(strikes[-1][0] / 800, end, t) * (1 - ease(end, end + 20, t))
    data = np.column_stack((tension, draw, echo, beam, heat, side))
    data[12800:] = 0
    return data
