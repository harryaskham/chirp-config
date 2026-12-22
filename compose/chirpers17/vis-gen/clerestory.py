#!/usr/bin/env python3
"""The Last Machine. Six overhead drop hammers above six independent anvils."""

from math import pi
from pathlib import Path

import numpy as np
from counterpoint import WINDOWS, engine, load
from daily import options, render, view
from machine import Station, camera, score
from pylons import Capital, blocks, ease

HERE = Path(__file__).parent
START, STOP = WINDOWS[10]
SEATS = np.arange(6)
CENTRES = 3.88 - 2.66 * SEATS


def motor(reel):
    upper, lower, glass, cross = engine(*load(reel, 10))
    cues = list(zip(upper, lower, glass, cross, strict=True))
    return [
        (s, cues[k - START] if START <= k < STOP else None)
        for k, s in enumerate(score(reel))
    ]


def linkage(upper, lower):
    # The two-stroke linkage backs off against a gas spring. Even when both
    # trains fire together, the faces cannot pass through each other.
    travel = np.clip(0.65 * upper[:, 0] + 0.71 * upper[:, 1], 0, 1)
    anvil = np.clip(0.51 * lower[:, 0] + 0.827 * lower[:, 1], 0, 1)
    top = 3.44 - 1.72 * travel
    bottom = -0.74 + 1.16 * anvil
    # Solve a pair of hinge constraints: fixed pivot -> elbow -> moving die.
    ax, ay = 2.24, 4.01
    bx, by = 0.71, top + 0.06
    dx, dy = bx - ax, by - ay
    span = np.hypot(dx, dy)
    rise = np.sqrt(1.61**2 - 0.25 * span**2)
    ex, ey = (ax + bx) * 0.5 - dy * rise / span, (ay + by) * 0.5 + dx * rise / span
    return top, bottom, ex, ey


def rams(upper, lower, reveal, pull):
    top, bottom, ex, ey = linkage(upper, lower)
    hot, low = upper[:, 1], lower[:, 1]
    z = CENTRES
    parts = []

    def die(*a, **kw):
        parts.append(blocks(*a, **kw))

    def rod(side, x, y, X, Y, offset, width, kind, power):
        die(
            side * (x + X) * 0.5,
            (y + Y) * 0.5,
            z + offset,
            np.hypot(X - x, Y - y),
            width,
            0.156,
            np.arctan2(Y - y, side * (X - x)),
            kind=kind,
            power=power,
            id=SEATS,
        )

    # Staggered ribs are individual oriented castings, not ray-marched screen space rings.
    a = (np.arange(36) + 0.5) * pi / 36
    for layer in (-1, 1):
        radius = 3.18 + layer * 0.066
        die(
            radius * np.cos(a),
            1.14 + radius * np.sin(a),
            z[:, None] + layer * 0.345,
            0.284,
            0.139,
            0.163,
            a + pi / 2,
            kind=7,
            power=hot[:, None] * 0.56,
            id=SEATS[:, None],
        )
    die(
        3.18 * np.cos(a[1::3]),
        1.14 + 3.18 * np.sin(a[1::3]),
        z[:, None],
        0.117,
        0.238,
        0.773,
        a[1::3] + pi / 2,
        kind=2,
        id=SEATS[:, None],
    )
    for side in (-1, 1):
        x = side * 3.18
        die(x, -0.95, z, 0.41, 4.32, 0.73, kind=1, id=SEATS)
        die(x - side * 0.221, -0.73, z, 0.091, 3.84, 0.16, kind=8, power=low, id=SEATS)
        # Light enters the station through the actual upper and lower contact gaps.
        die(side * 1.58, bottom, z, 0.94, 0.49, 0.78, kind=2, power=low, id=SEATS)
        die(
            side * 1.58,
            bottom + 0.269,
            z,
            0.82,
            0.055,
            0.68,
            kind=8,
            power=low,
            id=SEATS,
        )
        die(
            side * 1.58, bottom - 1.71, z, 0.38, 3.13, 0.49, kind=7, power=low, id=SEATS
        )
        die(side * 1.58, -2.64, z, 0.71, 2.08, 0.76, kind=3, id=SEATS)
        y = np.arange(11) * 0.146 - 3.42
        die(
            side * 1.58,
            y,
            z[:, None],
            0.83,
            0.061,
            0.84,
            kind=7,
            power=low[:, None],
            id=SEATS[:, None],
        )
        for lip in (-0.15, 0.15):
            rod(side, 2.24, 4.01, ex, ey, lip, 0.157, 7, hot)
            rod(side, ex, ey, 0.71, top + 0.06, lip, 0.127, 2, hot)
        for x, y in [(2.24, 4.01), (ex, ey), (0.71, top + 0.06)]:
            for rot in (0, pi / 4):
                die(
                    side * x,
                    y,
                    z,
                    0.314,
                    0.314,
                    0.557,
                    rot,
                    kind=7,
                    id=SEATS,
                    power=hot,
                )
            die(
                side * x,
                y,
                z + 0.298,
                0.114,
                0.114,
                0.076,
                pi / 4,
                kind=8,
                power=hot,
                id=SEATS,
            )
        # One jaw is pulled clear where the C crosses through the right fifth.
        die(
            side * (0.88 + (0.54 * pull if side > 0 else 0.0)),
            top - 0.15,
            z,
            0.397,
            0.61,
            0.692,
            kind=7,
            power=hot,
            id=SEATS,
        )
    die(0, top, z, 1.61, 0.37, 0.73, kind=1, id=SEATS)
    die(0, top - 0.173, z + 0.31, 1.42, 0.079, 0.21, kind=8, power=hot, id=SEATS)
    # Copper windings on the outward faces: in profile the strike must read
    # even when the lip disappears edge-on. Separate windings below the road.
    turns = np.arange(5) * 0.073
    die(
        1.089 + 0.54 * pull,
        top[:, None] - 0.319 + turns,
        z[:, None],
        0.028,
        0.036,
        0.56,
        kind=8,
        power=hot[:, None],
        id=SEATS[:, None],
    )
    die(
        2.052,
        bottom[:, None] - 0.143 + turns,
        z[:, None],
        0.032,
        0.028,
        0.61,
        kind=8,
        power=low[:, None],
        id=SEATS[:, None],
    )
    # A split bank of ceramic fins around a luminous bus. The missing fourth
    # stroke is a real dormant mechanism; no oscillator animates it instead.
    x = (np.arange(21) - 10) * 0.064
    die(
        x,
        top[:, None] + 0.12,
        z[:, None],
        0.026,
        0.24 + 0.32 * np.cos(x * 2.3),
        0.81,
        kind=7,
        power=hot[:, None],
        id=SEATS[:, None],
    )
    die(
        0,
        top - 0.274,
        z,
        1.29,
        0.071,
        0.68,
        kind=8,
        power=hot + 0.63 * reveal * (SEATS == 3),
        id=SEATS,
    )
    return np.concatenate(parts).astype("f4")


class Furnace(Capital):
    current = None

    def make(self, state):
        city = super().make(state)
        if self.current is None:
            return city
        presses = rams(*self.current)
        if 100 <= state[0] < 103:
            # Open a maintenance section along the camera side. Remove only
            # the near facades and the outermost half of each vault, not the
            # moving linkages or the two independent rows of striking faces.
            city = city[city[:, 0] < 3.0]
            presses = presses[presses[:, 0] < 2.94]
        return np.concatenate((city, presses))


def along(s):
    bar, _, boom, snap = s[:4]
    if not 96 <= bar < 104:
        return camera(s)
    if bar < 100:
        # The first three ascents reveal the height. Ride under the first vault.
        u = (bar - 96) / 4
        eye = [-1.41 + 2.11 * u, 0.61 + 0.671 * u, 9.71 - 5.22 * u]
        aim = [0.23, 1.83 + 0.55 * u, -3.51]
        roll = -0.144 + 0.17 * u
        lens = 1.87
    elif bar < 103:
        # All three answers in one held composition. The lower register
        # never leaves the bottom edge, including the empty fourth seat.
        u = (bar - 100) / 3
        eye = [12.64 - 0.86 * u, 1.91 - 1.37 * u, -0.12 - 4.31 * u]
        aim = [0.0, 1.07, -2.82]
        roll = -0.061 + 0.071 * u
        lens = 2.21
    else:
        u = bar - 103
        # The clean tail is one kick, not another train. Back out through
        # the rings and let the road straighten while the afterimage dies.
        drift = ease(0, 1, u)
        eye = [-0.53 * (1 - drift), 0.83, -3.8 + 10.6 * drift]
        aim = [0, 1.11, -16.0]
        roll = -0.46 * (1 - drift)
        lens = 2.03
    eye = np.asarray(eye) + [0.037 * snap, 0.057 * boom, -0.081 * boom]
    gel = 3 if 100 <= bar < 103 else 2
    return eye, view(eye, np.asarray(aim), roll + 0.006 * snap), (lens, gel, u, 96)


class Clerestory(Station):
    capacity = 8200
    viewpoint = staticmethod(along)

    def material(self):
        return (
            super()
            .material()
            .replace(
                "#version 330", "#version 330\n" + (HERE / "copper.glsl").read_text()
            )
        )

    def __init__(self, *args):
        super().__init__(*args)
        self.layout = Furnace()

    def draw(self, k, record):
        state, self.layout.current = record
        if self.layout.current is not None:
            upper, lower, _, _ = self.layout.current
            top, bottom, _, _ = linkage(upper, lower)
            lights = np.column_stack((top, upper[:, 1], bottom, lower[:, 1])).astype(
                "f4"
            )
            self.build["contacts"].write(lights.tobytes())
        if k in (START, 10000, 10300, STOP):
            self.last = -2
        return super().draw(k, state)


if __name__ == "__main__":
    render(options(__doc__, 132), 10, motor, Clerestory, lead=9)
