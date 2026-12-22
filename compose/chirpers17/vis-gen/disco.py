#!/usr/bin/env python3
"""Minefield Disco. The floor is a bar out, then the dancers stand still and the floor performs."""

from math import cos, pi, sin, tan
from pathlib import Path

import moderngl as gl
import numpy as np
from daily import options, render, view
from masque import HEAD, LEFT, RIGHT, Costume
from print import SCREEN
from steps import dancer, sequence

HERE = Path(__file__).parent
# bar, eye yaw, horizontal radius, height, aim height, vertical FOV, roll, sweep, players, gel, lens.
# Gel: red/yellow; lilac/acid; blue/white; darkroom; solar; sodium. Lens: stage, split, streak, scan, overhead, portal.
SHOTS = [
    (0, 13, 1.52, 0.27, 0.206, 31, -9, -28, 1, 0, 0),
    (1, -16, 1.77, 1.61, 1.52, 27, 11, 46, 1, 0, 0),
    (2, 4, 2.66, 0.61, 0.94, 49, -4, -32, 3, 0, 0),
    (4, -15, 3.41, 0.32, 0.97, 44, 4, 42, 5, 1, 0),
    (6, 49, 2.76, 1.7, 1.17, 47, -17, -75, 3, 1, 1),
    (8, 8, 4.15, 1.18, 0.43, 51, 0, -16, 5, 2, 0),
    (10, -23, 3.01, 0.44, 0.93, 46, 17, 81, 3, 2, 2),
    (12, 7, 2.48, 0.27, 0.76, 48, -7, -17, 1, 0, 0),
    (14, 57, 1.36, 0.84, 0.75, 42, 9, -51, 1, 0, 3),
    (16, 23, 3.58, 1.44, 0.78, 42, 0, -40, 5, 5, 0),
    (18, 0, 0.53, 4.72, 0.0, 51, 48, 150, 5, 5, 4),
    (20, -33, 1.84, 1.14, 1.13, 41, -14, 52, 3, 0, 2),
    (22, 28, 2.61, 0.151, 0.69, 56, 6, -96, 3, 0, 0),
    (24, 1, 4.12, 0.33, 1.03, 43, 0, 18, 7, 4, 0),
    (26, -22, 1.83, 1.16, 1.54, 29, -8, -49, 1, 4, 5),
    (28, 22, 3.76, 1.61, 0.83, 48, 14, 33, 5, 1, 1),
    (30, 36, 3.51, 2.32, 0.95, 45, -9, -74, 3, 1, 0),
    (32, 33, 2.33, 0.28, 0.72, 45, -13, -77, 1, 0, 0),
    (34, -8, 3.81, 1.13, 0.11, 56, 0, 29, 3, 0, 3),
    (36, -43, 1.55, 1.62, 1.34, 34, 7, 37, 1, 1, 2),
    (38, 12, 0.19, 6.62, 0.1, 42, 31, -96, 7, 1, 4),
    (40, -16, 2.93, 1.37, 0.91, 47, -7, 33, 5, 2, 0),
    (42, 50, 1.85, 1.61, 1.47, 39, 12, -83, 1, 2, 1),
    (44, -7, 2.17, 0.23, 0.28, 42, -10, -58, 3, 5, 0),
    (46, 28, 2.89, 2.22, 0.91, 51, 13, -91, 3, 0, 2),
    (47, 0, 1.72, 1.55, 1.52, 28, 0, 18, 1, 0, 0),
    (48, 0, 4.72, 1.18, 0.0, 49, 0, 0, 1, 3, 0),
    (50, 0, 3.77, 0.53, -0.44, 51, 0, 0, 1, 3, 0),
    (52, 9, 3.25, 0.87, -0.79, 39, 177, -18, 1, 3, 0),
    (54, -3, 2.21, 1.59, -1.11, 32, 180, 6, 1, 2, 3),
    (55, 0, 3.98, 0.51, -0.08, 49, 181, 0, 3, 2, 0),
    (56, 13, 3.58, 0.99, 1.0, 44, 3, 44, 5, 0, 0),
    (57, 12, 1.42, 1.73, 1.58, 29, 12, -31, 1, 0, 0),
    (58, 31, 2.06, 1.11, 1.29, 39, -16, -63, 3, 0, 1),
    (60, 29, 3.31, 0.49, 0.92, 39, 7, 16, 5, 5, 0),
    (62, -27, 1.68, 0.37, 0.24, 36, 8, 40, 1, 5, 3),
    (64, 13, 0.42, 4.79, 0.26, 49, 25, -111, 5, 1, 4),
    (66, -18, 2.8, 0.33, 0.82, 51, -7, 68, 1, 1, 0),
    (68, 49, 1.47, 1.63, 1.37, 43, -19, -78, 1, 1, 2),
    (70, 4, 3.96, 1.77, 0.96, 41, 0, 12, 3, 2, 5),
    (72, 24, 2.49, 1.22, 1.03, 38, 9, -56, 1, 2, 3),
    (74, -16, 2.54, 0.27, 0.93, 56, 13, 48, 1, 4, 2),
    (76, 11, 4.26, 0.69, 0.9, 39, 0, -23, 7, 4, 0),
    (78, -28, 2.29, 0.3, 0.89, 44, -8, 42, 3, 4, 2),
    (79, -13, 1.91, 1.14, 1.36, 38, -8, 31, 1, 4, 0),
    (81, 44, 3.25, 2.5, 0.16, 54, 169, -55, 5, 1, 5),
    (84, -17, 3.79, 0.39, 0.71, 49, 11, 74, 7, 1, 0),
    (86, 11, 1.51, 1.47, 1.48, 32, 8, -57, 1, 0, 2),
    (88, 0, 2.67, 0.31, 0.86, 51, 0, 25, 3, 0, 1),
    (90, 45, 2.81, 1.53, 0.77, 44, -14, -88, 3, 2, 0),
    (92, 6, 3.79, 2.36, 0.08, 48, 0, 0, 5, 3, 3),
    (94, 0, 0.11, 5.17, 0.0, 57, 21, -119, 7, 0, 4),
    (96, -7, 1.56, 0.21, 0.26, 36, 0, 14, 1, 5, 0),
    (97, 34, 1.41, 0.62, 0.51, 43, -14, -41, 1, 5, 3),
    (98, 9, 3.59, 0.41, 0.69, 41, 3, -47, 3, 0, 0),
    (100, 17, 3.62, 1.31, 1.0, 44, 9, -52, 5, 1, 2),
    (102, -24, 2.44, 0.57, 1.19, 37, -16, 63, 1, 1, 5),
    (104, 9, 4.4, 0.71, 0.86, 42, -6, 33, 7, 4, 0),
    (106, -22, 2.36, 2.16, 1.04, 47, 18, -71, 3, 4, 1),
    (108, 17, 3.35, 0.21, 0.76, 47, 13, -38, 3, 0, 0),
    (110, 0, 4.82, 1.04, 0.0, 42, 0, 0, 1, 3, 0),
    (111, 0, 1.29, 1.54, 1.54, 34, 0, 0, 1, 3, 0),
]


def shot(state, real, ghost):
    bar, _travel, bounce, snap, kick, clap = state[:6].tolist()
    i = max(j for j, v in enumerate(SHOTS) if v[0] <= bar)
    start, angle, r, h, y, fov, roll, sweep, count, gel, process = SHOTS[i]
    end = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else 112
    t = (bar - start) / (end - start)
    x = t - 0.5
    az = (angle + x * sweep) * pi / 180
    r *= 1.0 - 0.162 * x - 0.025 * kick
    eye = np.array([r * sin(az), h + 0.065 * sin(x * pi) + 0.027 * snap, r * cos(az)])
    aim = np.array([0.0, y, 0.0])
    if r > 1 and r < 2.48 and abs(y) > 1.03:
        shoulder = (real if y > 0 else ghost)[HEAD, :3, 3]
        aim[0] = 0.84 * shoulder[0]
        aim[1] += 0.78 * (abs(shoulder[1]) - 1.56) * (1 if y > 0 else -1)
    if 55.0 <= bar < 56.0:
        roll = 180 * (1.0 - t * t * (3.0 - 2.0 * t))
    a = roll * pi / 180 + 0.023 * bounce + 0.017 * snap
    if process == 4:
        a += az
    lens = (1.0 + 0.021 * kick + 0.014 * clap) / tan(fov * pi / 360.0)
    cam = view(eye, aim, a)
    return eye, cam, lens, count, (gel, process, t, i)


def source(name):
    return (
        (HERE / name)
        .read_text()
        .replace("#include night", (HERE / "night.glsl").read_text())
    )


class Room:
    viewpoint = staticmethod(shot)

    def optics(self):
        return source("lens.frag")

    def house(self):
        return source("club.frag")

    def __init__(self, ctx, w, h, ss):
        self.ctx = ctx
        size = (w * ss, h * ss)
        self.last = -2
        self.ground = ctx.program(vertex_shader=SCREEN, fragment_shader=self.house())
        self.bg = ctx.vertex_array(self.ground, [])
        self.metal = ctx.program(
            vertex_shader=source("mirror.vert"), fragment_shader=source("mirror.frag")
        )
        v, i = Costume().build()
        print(len(i) // 3, "triangles per dancer", len(SHOTS), "setups", flush=True)
        self.cast = ctx.vertex_array(
            self.metal,
            [(ctx.buffer(v.tobytes()), "3f 3f 2f", "point", "normal", "tag")],
            ctx.buffer(i.tobytes()),
        )
        self.dust = ctx.program(
            vertex_shader=source("fallout.vert"),
            fragment_shader="""#version 330
        in vec3 emission;
        out vec4 color;
        void main(){if(dot(emission,vec3(1.))<.013)discard;color=vec4(emission,1.);}
        """,
        )
        self.traces = ctx.vertex_array(self.dust, [])
        self.chem = ctx.program(vertex_shader=SCREEN, fragment_shader=self.optics())
        self.grade = ctx.vertex_array(self.chem, [])
        self.signal = ctx.texture(size, 4, dtype="f2")
        self.signal.repeat_x = self.signal.repeat_y = False
        self.stage = ctx.framebuffer([self.signal], ctx.depth_renderbuffer(size))
        self.film = [ctx.texture((w, h), 4, dtype="f2") for _ in range(2)]
        self.output = [ctx.framebuffer([x]) for x in self.film]
        self.noise = ctx.texture(
            (512, 512),
            1,
            np.random.default_rng(603)
            .integers(0, 256, (512, 512), dtype="u1")
            .tobytes(),
        )
        self.noise.use(2)
        for p in [self.ground, self.metal, self.chem]:
            if "grainMap" in p:
                p["grainMap"] = 2
        self.chem["history"] = 1

    def cast_company(self, count, head, eye, cam, lens):
        self.cast.render(instances=count * 2)

    def draw(self, k, state):
        s, live, reflection, rain, wings = state
        a = dancer(live)
        b = a if np.array_equal(reflection, live) else dancer(reflection)
        eye, cam, lens, count, cue = self.viewpoint(s, a, b)
        ctx = self.ctx
        for p in [self.ground, self.metal, self.chem, self.dust]:
            for i, key in enumerate(["score", "kit", "club", "solo", "band"]):
                if key in p:
                    p[key].value = tuple(s[i * 4 : i * 4 + 4])
            if "eye" in p:
                p["eye"].value = tuple(eye)
            if "camera" in p:
                p["camera"].write(cam.T.tobytes())
            if "lens" in p:
                p["lens"].value = lens
            p["cue"].value = cue
        self.ground["feet"].value = tuple(
            a[[LEFT + 5, RIGHT + 5], :3, 3][:, [0, 2]].ravel()
        )
        self.ground["count"].value = count
        flank = a if count == 1 or np.array_equal(live, wings) else dancer(wings)
        self.metal["joints"].write(
            np.concatenate([a, b, flank]).transpose(0, 2, 1).tobytes()
        )
        self.stage.use()
        self.stage.clear(depth=1.0)
        ctx.disable(gl.DEPTH_TEST)
        self.bg.render(vertices=3)
        ctx.enable(gl.DEPTH_TEST)
        self.cast_company(count, a[HEAD], eye, cam, lens)
        self.dust["rig"].write(a.transpose(0, 2, 1).tobytes())
        self.dust["rain"].write(rain.tobytes())
        self.traces.render(gl.TRIANGLE_STRIP, vertices=4, instances=4896)
        ctx.disable(gl.DEPTH_TEST)
        self.signal.build_mipmaps(max_level=6)
        self.signal.use(0)
        self.film[1 - k % 2].use(1)
        self.output[k % 2].use()
        self.chem["reset"] = self.last != k - 1
        self.grade.render(vertices=3)
        self.last = k
        return self.output[k % 2].read(components=3, alignment=1)


if __name__ == "__main__":
    render(options(__doc__, 112), 6, sequence, Room)
