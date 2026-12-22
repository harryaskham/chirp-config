#!/usr/bin/env python3
"""Dead Man's Switch. A moving radiograph in five emulsions."""

from math import cos, pi, sin
from pathlib import Path

import moderngl as gl
import numpy as np
from daily import options, render, signals, view
from phalanx import expose
from print import SCREEN

HERE = Path(__file__).parent
# bar; framing; chemistry; azimuth; elevation; roll; tracking direction
SETUPS = [
    (0, 1, 0, -11, 15, -12, 1),
    (1, 2, 0, 30, -21, 8, -1),
    (2, 0, 0, 5, -11, 0, 1),
    (4, 3, 1, -2, 11, -4, 1),
    (6, 4, 1, 31, 6, 6, 1),
    (8, 5, 1, 13, -32, 14, -1),
    (10, 1, 1, 25, 17, 9, 1),
    (12, 0, 2, 3, -33, 8, -1),
    (15, 2, 2, 56, 6, 13, 1),
    (17, 6, 2, -8, -49, 25, -1),
    (20, 3, 2, 23, 27, -8, 1),
    (22, 1, 2, -7, -15, 2, -1),
    (24, 4, 3, 35, -3, 24, 1),
    (26, 5, 3, -23, 37, -1, -1),
    (28, 2, 3, 11, 0, 0, 1),
    (30, 6, 3, -12, 16, 0, -1),
    (32, 0, 4, -1, 8, 11, -1),
    (36, 7, 4, -14, 12, -7, 1),
    (38, 3, 4, 44, -32, -2, -1),
    (40, 4, 4, 6, 13, 0, 1),
    (43, 1, 4, 27, 0, 1, 1),
    (44, 0, 1, 43, 3, -6, 1),
    (46, 2, 1, 3, 29, -2, 1),
    (48, 1, 1, -13, -7, 16, -1),
    (50, 5, 1, -9, -9, 8, 1),
    (52, 3, 2, 48, 3, 0, 1),
    (54, 7, 2, -1, 7, -3, -1),
    (56, 1, 2, 5, -6, -12, 1),
    (58, 2, 2, 33, 17, -1, -1),
    (60, 0, 3, 0, 3, -2, 1),
    (62, 7, 3, 0, 0, 1, -1),
    (64, 1, 3, 0, 0, 8, 1),
    (66, 6, 3, -4, -27, 3, 1),
    (68, 2, 0, 33, 0, -1, 1),
    (69, 0, 0, -15, 41, 23, 1),
    (72, 3, 0, -19, -31, -3, -1),
    (74, 1, 0, 9, 60, 15, 1),
    (76, 2, 0, -33, 2, 1, 1),
    (78, 4, 0, 34, -35, -8, -1),
    (80, 5, 0, 15, -43, -6, 1),
    (82, 1, 0, 11, -36, 0, 1),
    (84, 0, 2, 21, 22, 14, 1),
    (86, 7, 2, 4, -1, 3, 1),
    (88, 3, 2, -33, -39, -8, -1),
    (90, 5, 2, 53, 6, 2, -1),
    (92, 6, 4, 15, 19, -11, -1),
    (96, 0, 4, 42, 28, 0, 1),
    (98, 4, 4, 24, -7, -4, 1),
    (100, 3, 4, 17, 0, 3, -1),
    (102, 1, 4, 55, 23, -17, 1),
    (104, 5, 3, 7, 34, -15, 1),
    (106, 7, 3, 0, 3, -1, -1),
    (108, 2, 3, -33, 2, 3, 1),
    (110, 1, 3, 13, -35, -11, 1),
    (112, 0, 1, -13, 6, -3, 1),
    (116, 3, 1, 22, 49, 14, -1),
    (118, 6, 1, 13, 4, 7, 1),
    (120, 5, 1, -33, 15, 12, -1),
    (122, 4, 1, 6, -15, -7, 1),
    (124, 1, 0, 15, -6, -9, 1),
    (125, 7, 0, 0, 2, 0, -1),
    (126, 2, 0, 0, 3, 1, 1),
    (127, 0, 3, 0, 0, 0, -1),
]
# x,y,depth,horizontal field width,dolly
FRAMES = [
    (-1.0, 1.0, 0.0, 34.0, 3.0),
    (6.1, 3.21, 0.0, 9.1, 1.21),
    (10.23, 3.0, 0.0, 8.17, 1.72),
    (-1.0, 1.95, 0.0, 18.0, 5.2),
    (-9.0, 0.41, 0.0, 10.66, 4.12),
    (1.45, -0.48, 0.66, 12.0, 3.1),
    (6.4, 3.0, 0.0, 17.64, 2.87),
    (-1.0, 0.71, 0.0, 31.0, 1.21),
]


def score(reel):
    root, meta = reel.bus(2)
    if meta["samples"] != 9452308 or meta["seed"] != 0:
        raise ValueError("expected Dead Man at 156 bpm")
    x = signals(root, meta)

    def part(names, field="pulse"):
        return np.maximum.reduce([x["track." + s + "." + field] for s in names.split()])

    def ring(names, hz, life):
        t = np.arange(120) / 60
        return np.tanh(
            np.convolve(
                part(names, "hit"), np.sin(2 * pi * hz * t) * np.exp(-t / life)
            )[: meta["frames"]]
        )

    bar = np.arange(meta["frames"]) * 156 / 14400
    motion = np.cumsum(0.001 + 0.013 * part("motor piston") + 0.022 * part("kick iron"))
    return np.column_stack(
        [
            bar,
            motion,
            ring("kick piston", 4.1, 0.169),
            ring("snare crash toms", 7.8, 0.11),
            part("kick iron"),
            part("snare toms"),
            part("left"),
            part("right"),
            part("clock"),
            part("alarm catch"),
            part("arc contact tripwire"),
            part("coil piston"),
            part("lead hookline"),
            part("bypass"),
            part("motor"),
            part("lead", "key"),
            *[x["audio." + k] for k in ("sub", "body", "bite", "air")],
        ]
    ).astype("f4")


def camera(s):
    bar, move, bounce, snap, kick = s[:5].tolist()
    # Use the exposure nearest the cut, including when a partial starts there.
    i = max(j for j, r in enumerate(SETUPS) if r[0] <= bar + 78 / 14400)
    start, shot, bath, az, el, roll, direction = SETUPS[i]
    end = SETUPS[i + 1][0] if i + 1 < len(SETUPS) else 128
    u = max(0.0, (bar - start) / (end - start))
    v = (u - 0.5) * direction
    x, y, z, width, track = FRAMES[shot]
    if shot == 7:
        width *= 1.06
    if 60 <= bar < 68 and shot == 1:
        x -= 0.73
    if shot in (0, 3, 5):
        el += 12.0 * sin(pi * v)
    a, b = pi * (az + 17.0 * v) / 180, pi * el / 180
    rot = view(
        np.array([sin(a) * cos(b), sin(b), cos(a) * cos(b)]),
        np.zeros(3),
        roll * pi / 180 + 0.017 * snap,
    )
    aim = x + track * v, y + 0.093 * bounce + 0.27 * sin(move * 0.74), z
    return (
        rot,
        aim,
        width * (1.0 - 0.21 * v - 0.071 * kick - 0.031 * snap),
        (shot, bath, u, direction),
    )


class Plate:
    def __init__(self, ctx, w, h, ss):
        self.ctx = ctx
        self.last = -2
        self.p = ctx.program(
            vertex_shader=(HERE / "dose.vert").read_text(),
            fragment_shader=(HERE / "dose.frag").read_text(),
        )
        self.lines = ctx.buffer(reserve=4096 * 40)
        self.field = ctx.vertex_array(
            self.p, [(self.lines, "4f 4f 2f /i", "a", "b", "kind")]
        )
        self.dose = ctx.texture((w * ss, h * ss), 4, dtype="f2")
        self.dose.repeat_x = self.dose.repeat_y = False
        self.target = ctx.framebuffer([self.dose])
        self.chart = ctx.texture(
            (512, 512),
            1,
            np.random.default_rng(2156)
            .integers(0, 256, (512, 512), dtype="u1")
            .tobytes(),
        )
        self.chart.use(2)
        self.lens = ctx.program(
            vertex_shader=SCREEN, fragment_shader=(HERE / "developer.frag").read_text()
        )
        self.project = ctx.vertex_array(self.lens, [])
        self.lens["chart"] = 2
        self.lens["history"] = 1
        self.hist = [ctx.texture((w, h), 4, dtype="f2") for _ in range(2)]
        self.prints = [ctx.framebuffer([h]) for h in self.hist]

    def volumes(self, state):
        return expose(state)

    def develop(self, state, axis, aim, width):
        """Optional second pass into the same optical density channels."""

    def draw(self, k, s):
        volumes = self.volumes(s)
        self.lines.write(volumes.tobytes())
        axis, aim, width, cue = camera(s)
        p = self.p
        p["axis"].write(axis.T.tobytes())
        p["center"].value = aim
        p["width"] = width
        self.target.use()
        self.target.clear(0.0, 0.0, 0.0, 0.0)
        self.ctx.enable(gl.BLEND)
        self.ctx.blend_func = (gl.ONE, gl.ONE)
        self.field.render(mode=gl.TRIANGLE_STRIP, vertices=4, instances=len(volumes))
        self.develop(s, axis, aim, width)
        self.ctx.disable(gl.BLEND)
        self.dose.build_mipmaps(max_level=6)
        self.dose.use(0)
        self.hist[1 - k % 2].use(1)
        self.prints[k % 2].use()
        p = self.lens
        p["cue"].value = cue
        p["reset"] = k != self.last + 1
        for i, key in enumerate(["phase", "hit", "relay", "melody", "band"]):
            p[key].value = tuple(s[4 * i : 4 * i + 4])
        self.project.render(vertices=3)
        self.last = k
        return self.prints[k % 2].read(components=3, alignment=1)


if __name__ == "__main__":
    render(options(__doc__, 128), 2, score, Plate)
