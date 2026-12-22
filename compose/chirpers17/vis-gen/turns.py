#!/usr/bin/env python3
"""Nothing Turns. The lock stands still; the building tries to force it."""

from math import pi, sin
from pathlib import Path

import numpy as np
from daily import options, render, signals, view
from print import SCREEN

HERE = Path(__file__).parent
# Setup, lens and treatment are independent. Axial, shoe-height, view from balcony,
# catch detail, reflection, person, rim, floated, security glass, under the gantry.
# bar, camera, chemistry, envelope of the binding ring, camera direction
BREAKS = [
    (0, 3, 0, 0.19, 1),
    (2, 6, 0, 0.25, -1),
    (4, 0, 0, 0.38, 1),
    (8, 1, 0, 0.45, -1),
    (10, 11, 0, 0.32, -1),
    (12, 8, 0, 0.47, 1),
    (14, 10, 0, 0.48, 1),
    (16, 9, 1, 0.23, 1),
    (18, 12, 1, 0.19, 1),
    (20, 2, 1, 0.35, -1),
    (22, 11, 1, 0.23, 1),
    (24, 6, 1, 0.21, 1),
    (26, 4, 1, 0.31, -1),
    (28, 7, 2, 0.69, 1),
    (32, 1, 2, 0.82, -1),
    (34, 10, 2, 0.73, 1),
    (36, 3, 2, 0.67, 1),
    (38, 0, 2, 0.78, -1),
    (42, 5, 2, 0.57, 1),
    (44, 8, 3, 0.41, -1),
    (46, 12, 3, 0.28, -1),
    (48, 4, 3, 0.29, 1),
    (50, 3, 3, 0.19, 1),
    (52, 0, 0, 0.38, -1),
    (54, 11, 0, 0.49, 1),
    (56, 2, 0, 0.53, 1),
    (57, 3, 0, 0.36, -1),
    (58, 6, 0, 0.17, 1),
    (59.5, 0, 0, 0.06, 1),
    (60, 1, 4, 0.91, -1),
    (64, 5, 4, 0.84, 1),
    (66, 10, 4, 0.8, 1),
    (68, 4, 4, 0.78, 1),
    (70, 7, 4, 0.66, -1),
    (72, 0, 1, 0.43, 1),
    (73, 3, 1, 0.32, 1),
    (74, 9, 1, 0.36, -1),
    (76, 8, 1, 0.36, -1),
    (78, 12, 1, 0.33, 1),
    (80, 9, 1, 0.52, 1),
    (82, 11, 1, 0.47, -1),
    (84, 3, 1, 0.21, -1),
    (88, 2, 1, 0.33, 1),
    (90, 5, 1, 0.22, 1),
    (92, 6, 1, 0.27, 1),
    (94, 7, 3, 0.63, -1),
    (96, 11, 3, 0.62, 1),
    (98, 0, 3, 0.72, 1),
    (100, 10, 3, 0.66, -1),
    (102, 4, 3, 0.53, 1),
    (104, 3, 3, 0.17, -1),
    (106, 1, 2, 0.71, 1),
    (110, 6, 2, 0.86, -1),
    (112, 12, 2, 0.83, -1),
    (114, 2, 2, 0.82, -1),
    (116, 7, 2, 0.74, 1),
    (118, 5, 2, 0.72, 1),
    (122, 8, 1, 0.39, 1),
    (124, 3, 1, 0.29, -1),
    (126, 11, 1, 0.29, 1),
    (128, 9, 1, 0.37, 1),
    (130, 1, 1, 0.23, -1),
    (134, 7, 0, 0.32, 1),
    (136, 12, 0, 0.27, -1),
    (138, 4, 0, 0.29, -1),
    (140, 10, 0, 0.31, -1),
    (142, 6, 3, 0.22, 1),
    (146, 3, 3, 0.16, -1),
    (148, 12, 3, 0.14, 1),
    (150, 2, 3, 0.14, 1),
    (152, 0, 3, 0.12, -1),
    (154, 1, 4, 0.11, 1),
    (156, 10, 4, 0.16, 1),
    (158, 5, 4, 0.08, -1),
    (160, 0, 4, 0.03, 1),
]
# real camera and look height, dolly span, focal length in half-gate heights, lateral shift, roll.
VIEWS = [
    (0.0, 3.62, 14.0, 3.31, 3.1, 2.34, 0.0, 0.0),
    (0.4, 0.26, 10.6, 2.64, 1.9, 1.83, 1.21, 0.013),
    (-3.7, 7.7, 9.6, 2.91, 3.6, 2.25, 3.9, -0.19),
    (2.75, 3.35, 3.76, 3.51, 0.23, 3.73, 0.51, -0.08),
    (-0.5, 0.66, 8.21, -0.96, 1.45, 1.58, 0.6, 0.033),
    (0.71, 1.33, 6.79, 1.16, 0.91, 3.67, 0.87, 0.012),
    (-4.15, 1.06, 4.77, 2.38, 1.25, 2.04, 2.3, 0.17),
    (0.0, 3.8, 12.67, 3.3, 4.21, 2.31, 0.0, 0.51),
    (2.4, 2.81, 9.45, 2.55, 2.7, 2.84, -3.2, -0.01),
    (-0.36, 1.06, 12.85, 4.1, 4.29, 1.92, 1.7, 0.067),
    (-0.27, 3.74, 6.41, 3.49, 1.27, 4.28, 0.57, 0.0),
    (0.0, 3.53, 3.89, 3.61, 0.17, 2.9, 1.19, 0.069),
    (0.0, 3.57, 7.3, 3.58, 2.38, 1.49, 0.0, -0.11),
]


def score(reel):
    root, m = reel.bus(8)
    if m["samples"] != 11379512 or m["seed"] != 0:
        raise ValueError("expected the 164 BPM take")
    values = signals(root, m)

    def part(names, field="pulse"):
        return np.maximum.reduce(
            [values["track." + n + "." + field] for n in names.split()]
        )

    def ring(names, hz, decay):
        t = np.arange(180) / 60
        return np.tanh(
            np.convolve(
                part(names, "hit"), np.exp(-t / decay) * np.sin(2 * pi * hz * t)
            )[: m["frames"]]
        )

    bars = np.arange(m["frames"]) * 164 / 14400
    kick = part("kick boot")
    hat = part("clock clang")
    solo = part("solo arc")
    clear = part("glass clean wire")
    travel = np.cumsum(
        0.00038 + 0.0037 * kick + 0.0041 * part("bass clutch") + 0.0024 * solo
    )
    return np.column_stack(
        [
            bars,
            travel,
            ring("kick clutch toms", 3.1, 0.21),
            ring("snare clang", 6.3, 0.14),
            kick,
            part("snare toms"),
            part("left"),
            part("right"),
            hat,
            solo,
            clear,
            part("intake crash"),
            part("glass", "key"),
            part("clutch ratchet"),
            part("clean", "key"),
            part("floor"),
            *[values["audio." + k] for k in ("sub", "body", "bite", "air")],
        ]
    ).astype("f4")


def lens(state):
    bar, travel, bounce, snap, kick = state[:5].tolist()
    j = max(i for i, x in enumerate(BREAKS) if x[0] <= bar)
    start, cam, gel, size, direction = BREAKS[j]
    end = BREAKS[j + 1][0] if j + 1 < len(BREAKS) else 162
    t = (bar - start) / (end - start)
    x, y, z, h, span, l, slide, roll = VIEWS[cam]
    eye = np.array(
        [
            x * direction + slide * (t - 0.5),
            y + 0.024 * snap + 0.032 * sin(travel),
            z + span * (0.5 - t) - 0.105 * kick,
        ]
    )
    aim = np.array(
        [
            2.98 * direction if cam == 3 else (-2.4 * direction if cam == 6 else 0.0),
            h + 0.023 * bounce,
            0.0,
        ]
    )
    if gel == 4:
        if cam == 1:
            # Ride the first breath out from the lock, then rock gently in the backwash.
            z = eye[2]
            eye[2] = z - 2.71 * (1.0 - t) ** 3
            eye[1] += 0.27 * t
        if cam == 7:
            size *= 1.0 - 0.89 * t * t
        if cam == 10:
            aim[0] = -0.26 * sin(pi * t)
    else:
        l *= 1.0 + 0.061 * snap + 0.031 * bounce
        eye[0] += 0.091 * snap
        if cam == 3:
            aim[1] += 0.61 * sin(pi * (t - 0.5))
    turn = roll * direction + 0.019 * snap
    if cam == 7:
        turn *= sin(pi * (t - 0.5))
    base = view(eye, aim, turn)
    return eye, base, l, (cam, gel, size, t)


class Lock:
    def __init__(self, ctx, w, h, ss):
        self.ctx = ctx
        self.last = -2
        self.project = ctx.program(
            vertex_shader=SCREEN, fragment_shader=(HERE / "sump.frag").read_text()
        )
        self.rays = ctx.vertex_array(self.project, [])
        self.plate = ctx.texture((w * ss, h * ss), 4, dtype="f2")
        self.plate.repeat_x = self.plate.repeat_y = False
        self.scene = ctx.framebuffer([self.plate])
        self.lens = ctx.program(
            vertex_shader=SCREEN, fragment_shader=(HERE / "silver.frag").read_text()
        )
        self.fin = ctx.vertex_array(self.lens, [])
        self.chart = ctx.texture(
            (512, 512),
            1,
            np.random.default_rng(8164)
            .integers(0, 256, (512, 512), dtype="u1")
            .tobytes(),
        )
        self.chart.use(2)
        self.proofs = [ctx.texture((w, h), 4, dtype="f2") for _ in range(2)]
        self.outputs = [ctx.framebuffer([x]) for x in self.proofs]
        self.lens["history"] = 1
        for p in [self.project, self.lens]:
            p["chart"] = 2

    def room(self, s, camera):
        eye, basis, f, cue = camera
        p = self.project
        p["eye"].value = tuple(eye)
        p["basis"].write(basis.T.tobytes())
        p["focal"] = f
        for p in [self.project, self.lens]:
            for i, key in enumerate(["score", "strike", "heat", "tune", "band"]):
                if key in p:
                    p[key].value = tuple(s[4 * i : 4 * i + 4])
            p["cue"].value = cue
        self.scene.use()
        self.rays.render(vertices=3)
        self.plate.build_mipmaps(max_level=6)

    def draw(self, k, s):
        self.room(s, lens(s))
        return self.develop(k, self.plate)

    def develop(self, k, image):
        image.use(0)
        self.proofs[1 - k % 2].use(1)
        self.outputs[k % 2].use()
        self.lens["reset"] = self.last != k - 1
        self.fin.render(vertices=3)
        self.last = k
        return self.outputs[k % 2].read(components=3, alignment=1)


if __name__ == "__main__":
    render(options(__doc__, 162), 8, score, Lock)
