#!/usr/bin/env python3
"""The Bell Foundry. A bronze miniature and the weight of its sound. No title card."""

import csv
from math import cos, pi, sin, tan
from pathlib import Path

import moderngl as gl
import numpy as np
from casting import Mould
from daily import options, render, view
from print import SCREEN

HERE = Path(__file__).parent
# Bars, azimuth (degrees), radius, elevation, subject (radial distance, height),
# vertical lens angle, camera tilt, orbit through shot, mise en scène, chemical bath.
#   0 tower; 1 furnace; 2 undercroft; 3 suspended city; 4 section; 5 eclipse.
#   bath 0 bronze, 1 smoked glass, 2 alabaster, 3 cracked enamel, 4 gold leaf in black.
SHOTS = [
    (0, 117, 3.31, 0.47, 2.29, 0.39, 36, -17, 21, 1, 0),
    (1, 65, 4.62, -0.76, 1.21, 0.56, 43, 11, -24, 1, 0),
    (2, 8, 7.95, 2.75, 0.0, 1.9, 42, 0, 18, 0, 0),
    (4, 86, 5.42, 1.06, 2.43, 0.46, 39, 6, 12, 0, 1),
    (6, 273, 4.76, 0.17, 2.42, 0.4, 42, -6, -17, 0, 1),
    (8, 11, 8.68, -1.72, 0.0, 1.4, 47, -8, -51, 0, 0),
    (11, 27, 2.65, 3.67, 1.24, 2.58, 43, -16, 39, 0, 0),
    (12, -36, 3.1, -2.65, 0.0, 0.15, 64, -28, 84, 2, 0),
    (14, 51, 6.62, 6.05, 0.0, 2.7, 46, 11, -54, 0, 4),
    (16, 87, 3.84, 1.28, 2.43, 0.59, 47, 9, 11, 1, 0),
    (18, 262, 4.12, -0.024, 2.17, 0.36, 42, -18, 16, 1, 3),
    (20, 191, 7.46, 0.64, 0.0, 1.93, 41, 0, 32, 4, 1),
    (22, 4, 1.55, -1.38, 0.0, 0.37, 55, 9, 88, 2, 4),
    (23, 98, 2.7, 3.87, 1.04, 3.44, 38, 24, -29, 0, 1),
    (24, 0, 8.76, 1.24, 0, 1.9, 49, 0, 31, 0, 2),
    (26, 13, 2.97, 2.81, 1.26, 2.44, 39, 3, -33, 0, 2),
    (28, 192, 6.32, 4.13, 0, 1.74, 49, 17, 73, 4, 2),
    (30, 341, 4.39, -1.99, 0, 0.74, 58, -14, 73, 2, 3),
    (32, 74, 8.64, 3.35, 0, 1.47, 44, 9, 83, 0, 0),
    (35, 20, 3.54, 0.64, 2.23, 0.49, 45, -1, 8, 1, 0),
    (36, 43, 2.79, 5.51, 0, 4.03, 46, 11, 84, 0, 1),
    (38, 173, 2.65, -2.76, 0, 1.2, 65, 38, -81, 2, 4),
    (40, 16, 0.87, -2.27, 0, 2.12, 65, 0, 38, 3, 1),
    (42, 89, 0.46, 0.3, 2.4, 1.46, 64, 9, -38, 3, 1),
    (44, 274, 0.41, 0.95, 2.63, 0.35, 61, 178, 67, 3, 2),
    (45, 351, 0.11, -2.52, 0, 3.0, 67, 179, 55, 3, 2),
    (46, 6, 6.67, -3.47, 0.0, 0.33, 48, 162, -32, 3, 3),
    (48, 179, 7.64, 1.21, 0, 1.65, 39, 0, 12, 4, 0),
    (50, 272, 4.72, 0.7, 2.38, 0.54, 36, 14, -14, 0, 0),
    (52, 83, 5.41, -0.57, 2.43, 0.41, 38, -17, 12, 0, 4),
    (54, 33, 1.99, 3.11, 1.21, 2.62, 47, 28, 64, 0, 3),
    (56, 11, 6.44, 6.95, 0, 2.1, 46, 3, 100, 4, 2),
    (58, 51, 3.39, -2.26, 0, 0.99, 53, 67, -87, 2, 0),
    (60, 17, 0.76, -2.1, 0, 0.25, 39, 2, -26, 2, 1),
    (62, 0, 6.87, -0.08, 0, 1.89, 47, 0, 0, 5, 1),
    (64, 173, 0.61, 0.2, 2.41, 0.89, 59, 162, 69, 3, 3),
    (66, 207, 3.71, -2.73, 0, 0.47, 58, 112, -44, 3, 0),
    (68, 6, 8.71, 0.17, 0, 1.67, 46, 0, 42, 0, 2),
    (70, 40, 4.58, 2.5, 1.64, 1.38, 42, -11, 39, 0, 2),
    (72, 103, 5.51, 2.87, 2.36, 0.51, 38, -19, 49, 1, 0),
    (74, 62, 2.61, 4.17, 0, 3.84, 53, 4, 80, 0, 2),
    (76, 86, 6.75, -3.11, 0, 1.0, 55, 91, 112, 3, 2),
    (78, 11, 8.68, 4.87, 0, 1.33, 49, 0, -41, 4, 4),
    (80, 271, 4.77, 1.21, 2.21, 0.32, 41, 16, 8, 1, 0),
    (81, 119, 4.63, 0.21, 2.22, 0.47, 41, -16, -9, 1, 0),
    (82, 208, 6.47, 0.53, 0.41, 1.04, 39, 4, 42, 4, 0),
    (84, 21, 4.26, -2.16, 0, 0.47, 59, 31, -72, 2, 4),
    (86, 142, 3.3, 0.89, 2.12, 0.49, 48, -16, 48, 1, 3),
    (87, 19, 7.32, 2.73, 0.0, 1.84, 42, 0, -16, 0, 4),
    (88, 17, 7.75, 0.21, 0, 1.89, 42, -12, 51, 0, 0),
    (90, 164, 2.93, -1.31, 0.0, 0.47, 51, -35, -86, 2, 1),
    (92, 68, 2.68, 2.17, 1.28, 1.92, 49, 5, 38, 0, 0),
    (94, 221, 0.67, -2.17, 0, 2.16, 59, 155, -34, 3, 2),
    (96, 20, 8.73, 1.47, 0, 1.84, 44, 0, -28, 5, 0),
    (98, 12, 3.53, 0.39, 2.23, 0.39, 37, -7, 13, 1, 4),
    (99, 8, 7.67, 1.61, 0, 1.81, 45, 0, -7, 5, 1),
]


def perform(reel):
    folder, meta = reel.bus(4)
    if meta["frames"] != 12000 or meta["seed"] != 0:
        raise ValueError("need the 100-bar Foundry at 60 Hz")
    with (folder / "frames.csv").open() as f:
        rows = csv.reader(f)
        columns = next(rows)
        data = np.array(list(rows), dtype="f4").T

    def voice(*names, field="pulse"):
        return np.maximum.reduce(
            [data[columns.index(f"track.{n}.{field}")] for n in names]
        )

    def audio(name):
        return data[columns.index("audio." + name)]

    def struck(v, hz, decay, phase=0):
        t = np.arange(0.0, 4.0, 1.0 / 60)
        response = np.sin(2 * pi * hz * t + phase) * np.exp(-t / decay)
        return np.convolve(v, response)[: len(v)]

    def mallet(v):
        # Wind up *before* the attack. The head only meets the rim on the struck frame.
        t = np.arange(-8, 9) / 60
        pad = np.pad(v, 8)
        return np.maximum.reduce(
            [
                pad[16 - i : 16 - i + len(v)]
                * np.exp(-((x / (0.036 if x < 0 else 0.055)) ** 2))
                for i, x in enumerate(t)
            ]
        )

    kick = voice("kick", "boot", "thump")
    anvil = voice("snare", "stamp", "anvilback", "skins")
    west = voice("left", "pitL", "ramL", "mould", "quarryL", field="hit")
    east = voice("right", "pitR", "ramR", "rim", "quarryR", field="hit")
    plate = voice(
        "bronze", "bellplate", "countertoll", "canto", "tongue", "lip", field="hit"
    )
    heavy = voice("kick", "press", "anvil", "weight", field="hit")
    swing = np.tanh(
        struck(plate, 0.57, 1.13)
        + struck(west - east, 0.91, 0.73)
        + 0.34 * struck(heavy, 0.49, 0.85)
    )
    clapper = np.tanh(
        struck(plate, 1.17, 0.52, 0.61) + 0.34 * struck(heavy, 1.12, 0.31)
    )
    heat = np.minimum(
        1.0, np.maximum(0.0, struck(plate + 0.18 * heavy, 0.0, 0.43, pi * 0.5))
    )
    travel = np.cumsum(
        0.0031 + 0.0051 * kick + 0.004 * voice("press") + 0.003 * audio("sub")
    )
    body = voice("bellows", "wire", "wash", "bellplate", "tongue", "tundish")
    choir = voice("flame", "nave", "choirL", "quench", "quill", "torch", field="gate")
    copper = voice("bronze", "countertoll", "canto", "lip", "tenor")
    note = voice("bronze", field="key")

    def bursts(v):
        hit = np.where(v > 0, np.arange(len(v)), -60)
        return (np.arange(len(v)) - np.maximum.accumulate(hit)) / 60.0

    return np.column_stack(
        [
            np.arange(len(kick)) / 120.0,
            travel,
            swing,
            clapper,
            kick,
            anvil,
            mallet(west),
            mallet(east),
            heat,
            copper,
            choir,
            body,
            voice("press", "stamp", "shoe", "teeth"),
            voice("mould", "hiltL", "castL"),
            voice("rim", "hiltR", "castR"),
            note,
            audio("sub"),
            audio("body"),
            audio("bite"),
            audio("air"),
            bursts(west),
            bursts(east),
            bursts(plate),
            bursts(heavy),
        ]
    ).astype("f4")


def camera(frame):
    bar, travel, swing, _bob, kick, snare = map(float, frame[:6])
    i = max(j for j, a in enumerate(SHOTS) if bar >= a[0])
    start, angle, r, h, x, y, field, roll, delta, world, stock = SHOTS[i]
    end = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else 100.0
    u = (bar - start) / (end - start)
    phase = 0.5 - u
    a = (angle + delta * (u - 0.5)) * pi / 180.0
    radial = np.array([sin(a), 0, cos(a)])
    r *= 1 + 0.16 * phase - 0.026 * kick
    eye = r * radial + np.array(
        [0.0, h + 0.32 * phase + 0.024 * snare * sin(171 * bar), 0.0]
    )
    target = x * radial + np.array([0.04 * swing, y, 0])
    turn = roll * pi / 180.0 - 0.074 * phase + 0.012 * snare
    if world == 3:
        turn += 0.26 * phase
    if 43.0 <= bar < 44.0 or 94.0 <= bar < 95.0:
        # Stand underneath the suspension bridge on the two corresponding passages.
        angle = 0.114 * travel + u * 0.2
        along = np.array([-sin(angle), 0.0, cos(angle)])
        side = np.array([cos(angle), 0.0, sin(angle)])
        target = along * 1.11 + np.array([0.0, 3.113, 0.0])
        eye = (
            along * (0.11 + 0.19 * u)
            + np.array([0.0, 2.92, 0.0])
            + side * (0.3 * u - 0.19)
        )
        turn = pi if bar > 90.0 else 0.11
        field = 56
    R = view(eye, target, turn)
    lens = (1 + 0.021 * kick + 0.024 * frame[16]) / tan(pi * field / 360)
    focus = np.linalg.norm(eye - target)
    return eye, R, lens, (world, stock, u, focus)


def shader(name):
    return (HERE / name).read_text()


class Foundry:
    def __init__(self, ctx, w, h, ss):
        self.ctx = ctx
        v, i = Mould().build()
        print(len(i) // 3, "triangles", len(SHOTS), "cuts", flush=True)
        vertices = ctx.buffer(v.tobytes())
        indices = ctx.buffer(i.tobytes())
        self.program = ctx.program(
            vertex_shader=shader("cast.vert"), fragment_shader=shader("cast.frag")
        )
        self.model = ctx.vertex_array(
            self.program,
            [(vertices, "3f 3f 2f 3f", "point", "normal", "tag", "centre")],
            indices,
        )
        self.occluders = ctx.program(
            vertex_shader=shader("cast.vert").replace(
                "#version 330", "#version 330\n#define SHADOW"
            ),
            fragment_shader="#version 330\nvoid main(){}",
        )
        self.blockers = ctx.vertex_array(
            self.occluders,
            [(vertices, "3f 12x 2f 3f", "point", "tag", "centre")],
            indices,
        )
        self.depth = ctx.depth_texture((2048, 2048))
        self.depth.repeat_x = self.depth.repeat_y = False
        self.shadows = ctx.framebuffer(depth_attachment=self.depth)
        self.program["shadowMap"] = 3
        self.sky = ctx.program(
            vertex_shader=SCREEN, fragment_shader=shader("smoke.frag")
        )
        self.back = ctx.vertex_array(self.sky, [])
        self.drops = ctx.program(
            vertex_shader=shader("splatter.vert"),
            fragment_shader=shader("splatter.frag"),
        )
        self.sparks = ctx.vertex_array(self.drops, [])
        self.fx = ctx.program(
            vertex_shader=SCREEN, fragment_shader=shader("patina.frag")
        )
        self.finish = ctx.vertex_array(self.fx, [])
        self.shutter = ctx.program(
            vertex_shader=SCREEN, fragment_shader=shader("shutter.frag")
        )
        self.shutter["history"] = 1
        self.expose = ctx.vertex_array(self.shutter, [])
        self.past = [ctx.texture((w, h), 4, dtype="f2") for _ in range(2)]
        self.views = [ctx.framebuffer([t]) for t in self.past]
        self.frame = ctx.texture((w, h), 3)
        self.proof = ctx.framebuffer([self.frame])
        self.last = -2
        size = w * ss, h * ss
        self.light = ctx.texture(size, 4, dtype="f2")
        self.light.repeat_x = self.light.repeat_y = False
        self.main = ctx.framebuffer([self.light], ctx.depth_renderbuffer(size))
        self.noise = ctx.texture(
            (1024, 1024),
            1,
            np.random.default_rng(9138)
            .integers(0, 256, (1024, 1024), dtype="u1")
            .tobytes(),
        )
        self.noise.build_mipmaps()
        self.noise.use(2)
        for p in (self.program, self.sky, self.fx):
            if "grainMap" in p:
                p["grainMap"] = 2

    def powder(self):
        """Optional granular pass with the same depth and shadow buffers."""

    def draw(self, k, state):
        ctx = self.ctx
        eye, orientation, lens, cue = camera(state)
        for p in (self.program, self.sky, self.fx, self.occluders, self.drops):
            for j, key in enumerate(("beat", "kit", "peal", "trade", "audio", "ages")):
                if key in p:
                    p[key].value = tuple(state[j * 4 : j * 4 + 4])
            if "eye" in p:
                p["eye"].value = tuple(eye)
            if "camera" in p:
                p["camera"].write(orientation.T.tobytes())
            if "lens" in p:
                p["lens"].value = lens
            if "cue" in p:
                p["cue"].value = cue
        self.shadows.use()
        self.shadows.clear(depth=1.0)
        ctx.enable(gl.DEPTH_TEST)
        self.blockers.render()
        self.depth.use(3)
        self.main.use()
        self.main.clear(depth=1.0)
        ctx.disable(gl.DEPTH_TEST)
        self.back.render(vertices=3)
        ctx.enable(gl.DEPTH_TEST)
        self.model.render()
        self.powder()
        ctx.enable(gl.BLEND)
        ctx.blend_func = gl.ONE, gl.ONE, gl.ZERO, gl.ONE
        self.main.depth_mask = False
        self.sparks.render(vertices=6, instances=3904)
        self.main.depth_mask = True
        ctx.disable(gl.BLEND)
        ctx.disable(gl.DEPTH_TEST)
        self.light.build_mipmaps(max_level=7)
        self.light.use(0)
        self.proof.use()
        self.finish.render(vertices=3)
        self.frame.use(0)
        self.past[1 - k % 2].use(1)
        self.views[k % 2].use()
        self.shutter["reset"] = self.last != k - 1
        self.expose.render(vertices=3)
        self.last = k
        return self.views[k % 2].read(components=3, alignment=1)


if __name__ == "__main__":
    render(options(__doc__, 100), 4, perform, Foundry)
