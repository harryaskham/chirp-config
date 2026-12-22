#!/usr/bin/env python3
"""A Thousand Teeth. Two flocks of five hundred knives."""

from math import cos, pi, sin
from pathlib import Path

import moderngl as gl
import numpy as np
from daily import options, render, signals, view
from print import SCREEN
from quill import Rookery, quill

HERE = Path(__file__).parent
# bar, formation, yaw, elevation, bank, distance, target x, target y, stock
SHOTS = [
    (0, 0, 0, -5, 0, 10, 0, 0, 0),
    (2, 0, 58, 13, 19, 7, 3, 1, 0),
    (4, 0, -26, -6, -7, 12, -1, 0, 0),
    (6, 2, -6, 31, 9, 10, 1, 0, 0),
    (8, 2, 0, 2, 0, 16, 0, 0, 1),
    (12, 2, 52, 7, -11, 9, -2, 1, 1),
    (14, 5, 2, -5, 0, 14, 0, 0, 1),
    (16, 0, 7, 10, 3, 5, 0, 2, 1),
    (18, 5, -17, -4, 8, 9, 2, 1, 1),
    (20, 2, -12, 28, 9, 11, 0, 1, 1),
    (24, 3, 11, 9, 0, 14, 0, 0, 0),
    (26, 3, 51, 1, 29, 9, 1, 0, 0),
    (28, 1, 0, 4, -1, 18, 0, -1, 0),
    (32, 1, -42, 23, -12, 10, -3, 1, 0),
    (34, 0, 4, 1, 8, 8, 0, 0, 0),
    (36, 1, 4, -4, 0, 17, 0, 0, 2),
    (40, 1, 26, 8, 13, 12, 3, 1, 2),
    (42, 1, -11, -18, -6, 8, -1, 0, 2),
    (44, 2, -3, 1, 0, 17, 0, 0, 2),
    (48, 2, 23, 49, 27, 11, 2, 2, 2),
    (50, 5, 16, 1, -8, 14, 0, 0, 2),
    (52, 3, 0, 0, 0, 11, 2, 0, 3),
    (55, 3, 52, 0, 11, 12, 1, 0, 3),
    (58, 0, 12, -5, 8, 10, 2, -1, 3),
    (60, 2, 14, 2, -6, 6, 1, 1, 3),
    (62, 3, -1, 15, 2, 17, 0, 0, 3),
    (64, 0, 16, 21, 5, 13, 0, 0, 0),
    (66, 5, 8, 13, 7, 9, -3, 0, 0),
    (68, 3, 34, 0, 12, 8, 0, 1, 0),
    (72, 0, 0, 7, 0, 11, 0, 0, 0),
    (74, 1, 38, -7, 23, 14, 0, 1, 0),
    (76, 1, 3, 2, 0, 21, 0, -1, 0),
    (80, 4, 1, -3, 0, 18, 0, 0, 4),
    (84, 4, 23, 5, 7, 12, -1, 0, 4),
    (86, 4, 3, 16, -6, 9, 0, 0, 4),
    (88, 5, 4, 2, 0, 15, 0, 0, 1),
    (90, 2, -7, 22, 17, 11, 3, 0, 1),
    (92, 3, 49, 19, -11, 9, 1, 0, 1),
    (94, 0, 1, -3, 2, 7, 1, 1, 1),
    (96, 2, 0, 6, 0, 16, 0, 0, 1),
    (100, 5, 1, 14, 5, 10, 3, 0, 1),
    (102, 1, 19, 9, 18, 14, -2, 1, 1),
    (104, 1, 29, 7, 1, 8, -3, 1, 1),
    (106, 3, 52, 18, -9, 10, 0, 0, 2),
    (108, 1, -3, 11, 0, 19, 0, 0, 2),
    (112, 1, 17, 29, 3, 13, 2, -1, 2),
    (114, 0, 45, 4, 7, 11, 1, 0, 2),
    (116, 2, 12, -35, 14, 9, 2, 0, 2),
    (118, 5, 6, -6, 5, 14, 0, 0, 0),
    (120, 2, 0, 0, 0, 17, 0, 0, 0),
    (121, 0, 0, 0, 0, 8, 0, 0, 0),
]


def score(reel):
    root, m = reel.bus(9)
    if m["samples"] != 10080000 or m["seed"] != 0:
        raise ValueError("expected the 144 bpm seed zero performance")
    # exchange.performance integrates the unrounded CSV values before sending floats to GL.
    x = signals(root, m, "f8")

    def n(names, field="pulse"):
        return np.maximum.reduce(
            [x["track." + key + "." + field] for key in names.split()]
        )

    def bellows(names, hz, decay):
        t = np.arange(120) / 60
        return np.tanh(
            np.convolve(n(names, "hit"), np.sin(2 * pi * hz * t) * np.exp(-t / decay))[
                : m["frames"]
            ]
        )

    bar = np.arange(m["frames"]) / 100
    drive = n("upper")
    reply = n("wrench")
    boot = n("boot")
    sub = x["audio.sub"]
    sweep = np.cumsum(
        0.009
        + 0.036 * drive
        + 0.026 * n("lower")
        + 0.023 * n("chain motor")
        + 0.029 * boot
    )
    # The last four bars intentionally share the shader AND the distance origin of exchange.py.
    distance = np.cumsum(
        np.where(
            bar >= 122,
            (2.65 + 3.5 * drive + 2.5 * boot + 1.1 * sub) / 60,
            0.0,
        )
    )
    return np.column_stack(
        [
            bar,
            sweep,
            bellows("boot heel", 4.2, 0.173),
            bellows("snap drum", 6.7, 0.11),
            drive,
            n("lower"),
            boot,
            n("bell"),
            n("link"),
            n("choir edge"),
            n("pin"),
            reply,
            n("fang anvil"),
            n("heel"),
            n("motor"),
            n("tusk barb cleaver"),
            sub,
            x["audio.body"],
            x["audio.bite"],
            x["audio.air"],
            bar - 126,
            distance,
            drive,
            reply,
            boot,
            n("snap"),
            n("link"),
            n("wrench", "gate") * (n("wrench", "key") - 40) / 14,
            sub,
            x["audio.bite"],
            x["audio.air"],
            x["audio.flux"],
        ]
    ).astype("f4")


def camera(s):
    bar, sweep, boom, snap = s[:4].tolist()
    j = max(i for i, v in enumerate(SHOTS) if v[0] <= bar)
    start, mode, yaw, height, bank, radius, x, y, gel = SHOTS[j]
    end = SHOTS[j + 1][0] if j + 1 < len(SHOTS) else 122
    u = (bar - start) / (end - start)
    v = u - 0.5
    az = pi * (yaw + v * 14.0) / 180
    el = pi * (height + 3.0 * sin(sweep * 0.39)) / 180
    zoom = radius * (1.0 - v * 0.27 - 0.026 * boom)
    if start == 121:
        zoom *= 1.0 - u * 0.57
    target = np.array([x + v * 1.41, y + 0.066 * snap, 0.0])
    eye = target + zoom * np.array([cos(el) * sin(az), sin(el), cos(el) * cos(az)])
    axis = view(eye, target, pi * bank / 180 + 0.013 * snap + 0.023 * sin(sweep))
    return eye, axis, (mode, gel, u, zoom)


class Flight:
    def __init__(self, ctx, w, h, ss):
        self.ctx = ctx
        self.last = -2
        self.stock = Rookery()
        self.handoff = ctx.program(
            vertex_shader=SCREEN, fragment_shader=(HERE / "teeth.frag").read_text()
        )
        self.bridge = ctx.vertex_array(self.handoff, [])
        self.gate = ctx.simple_framebuffer((w, h), components=3)
        self.vert = ctx.program(
            vertex_shader=(HERE / "flock.vert").read_text(),
            fragment_shader=(HERE / "flock.frag").read_text(),
        )
        points, tri = quill()
        self.instances = ctx.buffer(reserve=1000 * 32)
        self.field = ctx.vertex_array(
            self.vert,
            [
                (ctx.buffer(points.tobytes()), "3f 3f 3f", "pos", "normal", "tags"),
                (self.instances, "4f 4f /i", "root", "turn"),
            ],
            ctx.buffer(tri.tobytes()),
            index_element_size=2,
        )
        self.atlas = ctx.depth_texture((1024, 1024))
        self.atlas.compare_func = ""
        self.atlas.repeat_x = self.atlas.repeat_y = False
        self.light = ctx.framebuffer(depth_attachment=self.atlas)
        self.vert["shadow"] = 1
        self.raw = ctx.texture((w * ss, h * ss), 4, dtype="f2")
        self.raw.repeat_x = self.raw.repeat_y = False
        self.frame = ctx.framebuffer(
            [self.raw], depth_attachment=ctx.depth_renderbuffer((w * ss, h * ss))
        )
        self.film = ctx.program(
            vertex_shader=SCREEN, fragment_shader=(HERE / "roost.frag").read_text()
        )
        self.lens = ctx.vertex_array(self.film, [])
        self.noise = ctx.texture(
            (512, 512),
            1,
            np.random.default_rng(904)
            .integers(0, 256, (512, 512), dtype="u1")
            .tobytes(),
        )
        self.noise.use(3)
        self.film["chart"] = 3
        self.film["history"] = 2
        self.prev = [ctx.texture((w, h), 4, dtype="f2") for _ in range(2)]
        self.prints = [ctx.framebuffer([t]) for t in self.prev]

    def cast(self, s, mode):
        return self.stock.pose(s, mode)

    def draw(self, k, s):
        if k >= 12200:
            self.gate.use()
            for key, v in zip(
                ("score", "kit", "audio"), s[20:].reshape(3, 4), strict=True
            ):
                self.handoff[key].value = tuple(v)
            self.bridge.render(vertices=3)
            return self.gate.read(components=3, alignment=1)
        eye, axis, cue = camera(s)
        self.instances.write(self.cast(s, cue[0]).tobytes())
        p = self.vert
        p["eye"].value = tuple(eye)
        p["basis"].write(axis.T.tobytes())
        sun = np.array([-0.78 + 0.31 * sin(s[1] * 0.24), 0.69, 0.61])
        p["sun"].write(view(sun, np.zeros(3), 0.0).T.tobytes())
        for p in (self.vert, self.film):
            for i, key in enumerate(["clock", "gates", "choir", "teeth", "band"]):
                if key in p:
                    p[key].value = tuple(s[4 * i : 4 * i + 4])
            p["cue"].value = cue
        self.ctx.enable(gl.DEPTH_TEST)
        self.raw.use(1)
        self.light.use()
        self.light.clear()
        self.vert["depthOnly"] = True
        self.field.render(instances=1000)
        self.atlas.use(1)
        self.frame.use()
        self.frame.clear(0.0, 0.0, 0.0, 0.0)
        self.vert["depthOnly"] = False
        self.field.render(instances=1000)
        self.ctx.disable(gl.DEPTH_TEST)
        self.raw.build_mipmaps(max_level=6)
        self.raw.use(0)
        self.prev[1 - k % 2].use(2)
        self.prints[k % 2].use()
        self.film["reset"] = k != self.last + 1
        self.lens.render(vertices=3)
        self.last = k
        return self.capture(k)

    def capture(self, k):
        return self.prints[k % 2].read(components=3, alignment=1)


if __name__ == "__main__":
    render(options(__doc__, 126), 9, score, Flight)
