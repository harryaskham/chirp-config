#!/usr/bin/env python3
"""A Thousand Teeth. In the drilled pivot, the fall runs up instead of down."""

from pathlib import Path

import numpy as np
from daily import options, render
from fang import Flight, score
from print import SCREEN

HERE = Path(__file__).parent
START, STOP = 8600, 8800


def ease(u):
    t = np.clip(u, 0, 1)
    return t * t * (3 - 2 * t)


def loupe(events):
    """Two bars. Three pitches linger on the facet. The five-stroke roll tips it away."""
    frames = np.arange(START, STOP) + 0.5

    def notes(name):
        return [
            (a / 800, p, v / 127)
            for a, _, p, v in events[name]
            if START <= a / 800 < STOP
        ]

    pin, drum = notes("pin"), notes("drum")
    if [p for _, p, _ in pin] != [54, 60, 71, 54, 60] or [p for _, p, _ in drum] != [
        54,
        50,
        54,
        50,
        45,
    ]:
        raise ValueError("expected the two-bar Pin answer and five-stroke fill")
    lift, tilt, throw, stress = np.zeros((4, len(frames)))
    prev = 0
    for at, pitch, v in pin:
        h = (pitch - 54) / 17
        lift += (h - prev) * ease((frames - at) / 12)
        prev = h
        age = np.maximum(0, frames - at)
        tilt += v * np.sin(age * 0.37) * np.exp(-age * 0.116)
    for at, pitch, v in drum:
        age = np.maximum(0, frames - at)
        throw += ease(age / 11) / len(drum)
        stress += v * np.sin(age * 0.49) * np.exp(-age * 0.159)
    return np.column_stack((lift, tilt, throw, stress)).astype("f4")


def answer(reel):
    rows = score(reel)
    cues = loupe(reel.bus(9)[1]["events"])
    return [
        (s, cues[k - START] if START <= k < STOP else None) for k, s in enumerate(rows)
    ]


class Orbit(Flight):
    def __init__(self, ctx, w, h, ss):
        super().__init__(ctx, w, h, ss)
        self.scope = ctx.program(
            vertex_shader=SCREEN, fragment_shader=(HERE / "oculus.frag").read_text()
        )
        self.scope["chart"] = 3
        self.macro = ctx.vertex_array(self.scope, [])
        self.detail = None

    def cast(self, s, mode):
        blades = super().cast(s, mode)
        if self.detail is not None:
            blades[0, 3] = 0.0
        return blades

    def draw(self, k, record):
        s, self.detail = record
        if k in (START, STOP):
            self.last = -2
        return super().draw(k, s)

    def capture(self, k):
        if self.detail is None:
            return super().capture(k)
        self.gate.use()
        self.prev[k % 2].use(0)
        self.scope["phase"] = (k + 0.5 - START) / (STOP - START)
        self.scope["cues"].value = tuple(self.detail)
        self.macro.render(vertices=3)
        return self.gate.read(components=3, alignment=1)


if __name__ == "__main__":
    render(options(__doc__, 126), 9, answer, Orbit)
