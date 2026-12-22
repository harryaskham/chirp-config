#!/usr/bin/env python3
"""Nothing Turns: jewellery-scale inserts in Highwire. One ruby retains six blows."""

from math import pi
from pathlib import Path

import numpy as np
from daily import options, render, view
from print import SCREEN
from turns import Lock, score

HERE = Path(__file__).parent
IN, OUT, BACK, OVER, END = [round(bar * 14400 / 164) for bar in (96, 98, 100, 102, 104)]


def strain(events, count):
    """Stored deflections, not triggers: seeking a still must not heal the ruby."""
    frame = np.arange(count) + 0.5
    bend = np.zeros(count)
    kick = np.zeros(count)
    marks = []
    for name in ("arc", "wedge", "spatter", "needlepoint"):
        for start, stop, key, velocity in events[name]:
            if not IN <= start / 800 < END:
                continue
            u = frame - start / 800
            age = np.maximum(u, 0)
            gain = velocity / 127
            if name == "arc":
                bend += gain * (key - 62) * np.sin(0.124 * age) * np.exp(-age / 15)
            elif name == "wedge":
                kick += gain * np.sin(0.68 * age) * np.exp(-age / 5.5)
            elif name == "spatter":
                kick += gain * 1.7 * np.sin(0.47 * age) * np.exp(-age / 11)
            else:
                # Assign in event order, with pitch controlling the angular offset.
                slot = len(marks)
                theta = ((slot * 5) % 6) * pi / 3 + (key - 48) * 0.048 + 0.22
                life = np.clip(u / ((stop - start) / 800 * 0.32 + 2.0), 0, 1)
                reach = (1 - (1 - life) ** 3) * (0.927 + 0.073 * gain)
                marks.append(np.column_stack((reach, np.full(count, theta))))
    if len(marks) != 6:
        raise ValueError("Highwire: expected the six Needlepoint blows")
    return np.column_stack([np.tanh(bend * 0.23), np.tanh(kick), *marks]).astype("f4")


def movements(reel):
    base = score(reel)
    events = reel.bus(8)[1]["events"]
    return np.column_stack([base, strain(events, len(base))])


def insert(k):
    if IN <= k < OUT:
        return 1, (k - IN) / (OUT - IN)
    if BACK <= k < OVER:
        return 2, (k - BACK) / (OVER - BACK)
    if OVER <= k < END:
        return 3, (k - OVER) / (END - OVER)
    return 0, 0.0


class Ruby(Lock):
    def __init__(self, ctx, w, h, ss):
        super().__init__(ctx, w, h, ss)
        self.cut = ctx.program(
            vertex_shader=SCREEN, fragment_shader=(HERE / "ruby.frag").read_text()
        )
        self.facets = ctx.vertex_array(self.cut, [])
        self.gem = ctx.texture((w * ss, h * ss), 4, dtype="f2")
        self.gem.repeat_x = self.gem.repeat_y = False
        self.setting = ctx.framebuffer([self.gem])
        self.cut["chart"] = 2

    def draw(self, k, s):
        shot, u = insert(k)
        if k in (IN, OUT, BACK, OVER, END):
            self.last = -2
        if not shot:
            return super().draw(k, s[:20])
        # Shoot the transmitted room in linear light; the glass and mount see
        # the same clock, but the gold claws, not the room, are in focus.
        x = 0.52 * (u - 0.5) + 0.13 * s[20]
        eye = np.array([x, 3.58, 8.0 + 0.56 * u])
        basis = view(eye, np.array([0.0, 3.58, 0.0]), 0.0)
        self.room(s, (eye, basis, 2.43, (0, 3, 0.79, u)))
        self.plate.use(0)
        self.cut["camera"].value = (shot, u, *s[20:22])
        self.cut["score"].value = tuple(s[:4])
        self.cut["marks"].write(s[22:].tobytes())
        self.setting.use()
        self.facets.render(vertices=3)
        self.gem.build_mipmaps(max_level=6)
        return self.develop(k, self.gem)


if __name__ == "__main__":
    render(options(__doc__, 162), 8, movements, Ruby)
