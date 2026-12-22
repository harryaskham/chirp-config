#!/usr/bin/env python3
"""Gravity Knife — cut paper, falling sky, swallow and its missing reflection."""

import csv
from math import cos, pi, sin
from pathlib import Path

import moderngl as gl
import numpy as np
from daily import options, render, view
from fold import Paper
from plummet import unpin
from print import SCREEN

HERE = Path(__file__).parent
# bar, profile angle, climb, roll, camera distance, tracking, stock, framing, flock, sweep.
# Stocks: washi, eclipse, snow, iris, prism. Framings: scope, split, pillar, cutout, wire, water, switch.
CUTS = [
    (0, 0, 0, -5, 2.84, -0.04, 1, 0, 0, 0),
    (1, 61, 8, 7, 2.21, 0.11, 0, 0, 1, -30),
    (2, 7, 24, -13, 5.02, -0.25, 0, 0, 1, 60),
    (4, 89, -4, 21, 6.53, -0.08, 1, 1, 3, -28),
    (6, 32, -18, 6, 2.69, 0.11, 1, 0, 1, 41),
    (8, -74, 27, 81, 5.28, -0.08, 2, 2, 6, 38),
    (10, -13, 14, 4, 5.1, 0.0, 2, 0, 1, -44),
    (12, 21, -29, 12, 3.38, 0.04, 0, 3, 1, 30),
    (14, 130, 8, 165, 4.17, 0.23, 1, 5, 2, -80),
    (16, 2, -6, 4, 3.24, -0.18, 0, 6, 1, 26),
    (18, 66, 25, -16, 2.64, 0.24, 1, 3, 2, -47),
    (20, 85, -5, 6, 4.63, -0.07, 0, 1, 4, 55),
    (22, 22, 11, 82, 2.56, 0.0, 2, 2, 1, -55),
    (23, -83, 5, 6, 6.34, 0.0, 1, 0, 9, 28),
    (24, -46, 28, -4, 6.36, -0.19, 3, 0, 16, 97),
    (27, 73, -22, 13, 3.94, 0.14, 3, 5, 2, -60),
    (29, -6, 48, -16, 3.15, 0.13, 2, 3, 1, -89),
    (31, 45, -5, 25, 7.18, -0.11, 0, 0, 20, 42),
    (33, 76, -9, 166, 4.82, -0.06, 3, 0, 6, -82),
    (35, 3, -19, 7, 1.51, 0.15, 1, 0, 1, 29),
    (36, 0, 0, 2, 2.87, 0.03, 0, 6, 0, 0),
    (37, 14, 26, -12, 2.93, 0.03, 0, 6, 1, 54),
    (38, 60, 7, 78, 4.95, -0.17, 1, 2, 3, -64),
    (40, 29, -26, 11, 4.29, -0.05, 4, 3, 1, -80),
    (42, 73, 19, 7, 6.34, -0.18, 4, 5, 6, 55),
    (44, -44, 16, -14, 2.57, 0.18, 1, 1, 1, -67),
    (46, 142, 8, 66, 3.76, -0.01, 0, 6, 1, 57),
    (48, 0, 64, 3, 4.33, -0.05, 2, 5, 2, 88),
    (50, -43, 62, 80, 5.72, 0.05, 2, 2, 1, 44),
    (52, -111, -34, 144, 6.0, -0.03, 4, 0, 8, 96),
    (54, -12, 15, 172, 3.19, 0.11, 4, 5, 1, -31),
    (56, 0, 0, 0, 3.7, -0.24, 2, 4, 0, 0),
    (58, 0, 0, 0, 2.8, 0.04, 2, 4, 0, 0),
    (60, 0, 0, 0, 4.36, 0.14, 1, 4, 0, 0),
    (62, 9, 21, 0, 3.56, 0.01, 1, 4, 1, 26),
    (63, 31, 21, 4, 2.4, 0.02, 2, 4, 1, 86),
    (64, -73, 33, -16, 6.89, -0.26, 3, 0, 22, 101),
    (66, 82, -4, 8, 4.12, -0.09, 3, 5, 5, -39),
    (68, 21, 11, 17, 2.98, 0.17, 4, 3, 1, -112),
    (70, -42, 32, 69, 5.09, 0.08, 0, 2, 3, 63),
    (72, -109, 38, 8, 7.72, -0.07, 3, 0, 30, 128),
    (74, 37, 19, 175, 3.96, 0.09, 0, 1, 2, 57),
    (76, 3, -5, 0, 2.71, 0.23, 1, 6, 1, -52),
    (78, 76, -11, 8, 2.61, 0.13, 1, 0, 1, 55),
    (80, 43, 42, 91, 3.33, 0.05, 2, 2, 3, -64),
    (82, 5, -4, 12, 5.28, -0.08, 0, 0, 2, 21),
    (83, 0, 0, 4, 3.0, 0.01, 1, 6, 0, 0),
]


def exposure_clock(count):
    # A shot begins at the nearest exposure, just as daily.span does. The
    # actual notes and WAV remain on the start-of-exposure sample grid.
    return (np.arange(count) + 0.5) * 104 / (240 * 60)


def score(reel):
    folder, b = reel.bus(5)
    if b["seed"] != 0 or b["samples"] != 9304615:
        raise ValueError("expected Gravity Knife, seed zero")
    with (folder / "frames.csv").open() as f:
        rows = csv.reader(f)
        header = next(rows)
        data = np.array(list(rows), dtype="f4").T

    def field(k):
        return data[header.index(k)]

    def voice(names, key="pulse"):
        return np.maximum.reduce([field(f"track.{n}.{key}") for n in names.split()])

    def spring(notes, hz, decay):
        t = np.arange(180) / 60
        return np.tanh(
            np.convolve(
                voice(notes, "hit"), np.exp(-t / decay) * np.sin(2 * pi * hz * t)
            )[: b["frames"]]
        )

    foot = voice("boot piston")
    wind = voice("spring runner wrist")
    lift = voice("gleam halo tip needle drop")
    arm = voice("knife tip heel skid hook filing")
    flap = spring("boot jaw wrist shank", 1.71, 0.28)
    ring = spring("knife filing crack tip", 3.7, 0.39)
    bar = exposure_clock(b["frames"])
    drift = np.cumsum(
        0.0017
        + 0.0021 * wind
        + 0.0081 * foot
        + 0.0047 * voice("edge")
        + 0.0012 * field("audio.body")
    )
    stroke = np.cumsum(0.018 + 0.074 * foot + 0.052 * wind + 0.031 * lift)
    states = np.column_stack(
        [
            bar,
            drift,
            stroke,
            flap,
            foot,
            voice("crack"),
            voice("edge jaw"),
            voice("tang back"),
            arm,
            wind,
            lift,
            ring,
            field("audio.sub"),
            field("audio.body"),
            field("audio.bite"),
            field("audio.air"),
            voice("knife", "key"),
            voice("wheel pan"),
            voice("drop tooth hilt"),
            voice("ratchet catcher spur shank filing wrist"),
        ]
    ).astype("f4")

    return unpin(with_reflection(states), b["events"])


def with_reflection(states):
    index = np.arange(len(states))
    shift, missing = zip(*(undertow(b) for b in states[:, 0]), strict=True)
    offset = np.rint(np.array(shift) * 3600 / 104).astype(int)
    other = states[np.clip(index + offset, 0, len(states) - 1), :12]
    return np.column_stack((states, other, missing)).astype("f4")


def pose(state):
    bar, _drift, stroke, flap, foot, _snare, _, _, _, _, _lift, ring = state[
        :12
    ].tolist()
    i = max(k for k, cut in enumerate(CUTS) if cut[0] <= bar)
    start, a, b, r, d, x, stock, frame, flock, sweep = CUTS[i]
    t = (bar - start) / ((CUTS[i + 1][0] if i + 1 < len(CUTS) else 84) - start)
    angle = (a + (t - 0.5) * sweep) * pi / 180
    elev = (b + 6.4 * sin(bar * 2.7) + 3.1 * flap) * pi / 180
    distance = d * (1.0 + 0.27 * (0.5 - t) - 0.039 * foot)
    roll = r * pi / 180 + 0.081 * sin(bar * 2.1) + 0.035 * ring
    eye = (
        np.array([sin(angle) * cos(elev), sin(elev), cos(angle) * cos(elev)]) * distance
    )
    centre = np.array([x, 0.057 * sin(stroke), 0])
    rot = view(eye, centre, roll)
    return eye, rot, (stock, frame, t, i), flock


def undertow(bar):
    """Offset in beats, then which birds the water keeps. Never delay the edit."""
    if bar < 27:
        return -0.5, False
    if bar < 42:
        return 0.0, True
    if bar < 48:
        return 0.5, False
    if bar < 54:
        return 1.0, True
    if bar < 66:
        return 1.0, False
    return 0.0, True


class Sky:
    def __init__(self, ctx, w, h, ss):
        self.ctx = ctx

        def source(f):
            return (HERE / f).read_text()

        self.sky = ctx.program(
            vertex_shader=SCREEN, fragment_shader=source("ridge.frag")
        )
        self.field = ctx.vertex_array(self.sky, [])
        self.paper = ctx.program(
            vertex_shader=source("swift.vert"), fragment_shader=source("swift.frag")
        )
        bird = Paper().build()
        self.fold = ctx.vertex_array(
            self.paper,
            [
                (
                    ctx.buffer(bird.tobytes()),
                    "3f 3f 2f 3f",
                    "point",
                    "corner",
                    "tag",
                    "shaft",
                )
            ],
        )
        self.finish = ctx.program(
            vertex_shader=SCREEN, fragment_shader=source("shear.frag")
        )
        self.process = ctx.vertex_array(self.finish, [])
        self.exposure = ctx.program(
            vertex_shader=SCREEN, fragment_shader=source("shutter.frag")
        )
        self.exposure["history"] = 1
        self.expose = ctx.vertex_array(self.exposure, [])
        self.past = [ctx.texture((w, h), 4, dtype="f2") for _ in range(2)]
        self.views = [ctx.framebuffer([t]) for t in self.past]
        self.out = ctx.texture((w, h), 3)
        self.proof = ctx.framebuffer([self.out])
        size = (w * ss, h * ss)
        self.texture = ctx.texture(size, 4, dtype="f2")
        self.texture.repeat_x = self.texture.repeat_y = False
        self.main = ctx.framebuffer([self.texture], ctx.depth_renderbuffer(size))
        self.echo = ctx.texture(size, 4, dtype="f2")
        self.echo.repeat_x = self.echo.repeat_y = False
        self.river = ctx.framebuffer([self.echo], ctx.depth_renderbuffer(size))
        self.finish["river"] = 3
        self.grain = ctx.texture(
            (1024, 1024),
            1,
            np.random.default_rng(511)
            .integers(0, 256, (1024, 1024), dtype="u1")
            .tobytes(),
        )
        self.grain.build_mipmaps()
        self.grain.use(2)
        self.last = -2
        self.shot = None
        for p in [self.sky, self.finish, self.paper]:
            if "grainMap" in p:
                p["grainMap"] = 2
        print(len(bird) // 3, "folds;", len(CUTS), "shots", flush=True)

    def draw(self, k, state):
        ctx = self.ctx
        eye, rot, cut, count = pose(state)
        for p in [self.sky, self.paper, self.finish]:
            for i, key in enumerate(("flight", "hands", "wire", "band", "key")):
                if key in p:
                    p[key].value = tuple(state[i * 4 : i * 4 + 4])
            if "cue" in p:
                p["cue"].value = cut
            if "eye" in p:
                p["eye"].value = tuple(eye)
            if "camera" in p:
                p["camera"].write(rot.T.tobytes())

        self.paper["ages"].value = (
            tuple(state[33:37]) if len(state) > 33 else (-1.0,) * 4
        )
        self.paper["dive"].value = (
            tuple(state[37:41]) if len(state) > 33 else (0.0,) * 4
        )

        def sheet(target, voices, missing):
            target.use()
            target.clear(depth=1.0)
            ctx.disable(gl.DEPTH_TEST)
            self.field.render(vertices=3)
            if count:
                self.paper["lost"] = missing
                for j, key in enumerate(("flight", "hands", "wire")):
                    self.paper[key].value = tuple(voices[j * 4 : j * 4 + 4])
                ctx.enable(gl.DEPTH_TEST)
                self.fold.render(instances=count)
                ctx.disable(gl.DEPTH_TEST)

        sheet(self.main, state, False)
        if cut[1] == 5:
            sheet(self.river, state[20:32], bool(state[32]))
            self.echo.build_mipmaps(max_level=6)
        self.echo.use(3)
        self.texture.build_mipmaps(max_level=6)
        self.texture.use(0)
        self.proof.use()
        self.process.render(vertices=3)
        self.out.use(0)
        self.past[1 - k % 2].use(1)
        self.views[k % 2].use()
        # Integrate within the shot, never drag the previous sheet across a cut.
        self.exposure["reset"] = self.last != k - 1 or self.shot != cut[3]
        self.expose.render(vertices=3)
        self.last = k
        self.shot = cut[3]
        return self.views[k % 2].read(components=3, alignment=1)


if __name__ == "__main__":
    render(options(__doc__, 84), 5, score, Sky)
