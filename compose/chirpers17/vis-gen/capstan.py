"""Wound cable, strain insulators, and the pair of rolls that draw it hot."""

from itertools import pairwise
from math import cos, pi, sin
from pathlib import Path

import moderngl as gl
import numpy as np
from daily import view
from print import SCREEN

HERE = Path(__file__).parent
X, Y, Z = np.eye(3)
TAU = 2 * pi


def unit(a):
    return a / np.maximum(1e-12, np.linalg.norm(a, axis=-1, keepdims=True))


def spin(a):
    return np.array([[cos(a), -sin(a), 0], [sin(a), cos(a), 0], [0, 0, 1]])


class Foundry:
    def __init__(self):
        self.part = 0
        self.points = []
        self.tris = []
        self.offset = 0

    def grid(self, p, n, material, seed):
        rows, cols, _ = p.shape
        idx = np.arange(rows * cols).reshape(rows, cols)[:-1, :-1].ravel() + self.offset
        self.tris.append(
            (idx[:, None] + np.array([0, 1, cols, 1, cols + 1, cols])).ravel()
        )
        attr = np.broadcast_to([material, self.part, seed], p.shape)
        self.points.append(np.concatenate((p, n, attr), axis=-1).reshape(-1, 9))
        self.offset += rows * cols

    def lathe(self, anchor, axis, path, material, steps=40, seed=0.0):
        # Profile ordered from the far flange to the near one. Duplicate
        # vertices on the shoulders to retain hard milled edges.
        u = unit(np.cross(axis, Z if abs(axis[2]) < 0.91 else Y))
        v = np.cross(axis, u)
        phi = np.linspace(0, TAU, steps + 1)[:, None]
        radial = np.cos(phi) * u + np.sin(phi) * v
        for (a, r), (b, s) in pairwise(path):
            n = unit((b - a) * radial - (s - r) * axis)
            p = np.array(
                [anchor + axis * a + radial * r, anchor + axis * b + radial * s]
            )
            self.grid(p, np.stack([n, n]), material, seed)

    def collar(self, at, axis, r, d, material, steps=32, seed=0.0, bore=0.0):
        e = min(d * 0.36, r * 0.103, (r - bore) * 0.36)
        h = d * 0.5
        inner = max(0.0001, bore)
        shape = [
            (-h, inner),
            (-h, r - e),
            (-h + e, r),
            (h - e, r),
            (h, r - e),
            (h, inner),
            (-h, inner),
        ]
        self.lathe(at, axis, shape, material, steps, seed)

    def bar(self, p, size, angle, material, seed=0.0):
        # Bevel the four long corners, then turn a lip over both ends.
        x, y, z = np.array(size) * 0.5
        b = min(x, y, z) * 0.29
        r = spin(angle)
        edge = (
            np.array(
                [
                    [x - b, y, 0],
                    [-x + b, y, 0],
                    [-x, y - b, 0],
                    [-x, -y + b, 0],
                    [-x + b, -y, 0],
                    [x - b, -y, 0],
                    [x, -y + b, 0],
                    [x, y - b, 0],
                    [x - b, y, 0],
                ]
            )
            @ r.T
        )
        rings = np.array(
            [
                edge * f + z * j * Z + p
                for f, j in (
                    (0.0001, -1),
                    (0.91, -1),
                    (1, -0.83),
                    (1, 0.83),
                    (0.91, 1),
                    (0.0001, 1),
                )
            ]
        )
        a = rings[:-1, :-1]
        b = rings[:-1, 1:]
        c = rings[1:, :-1]
        d = rings[1:, 1:]
        n = unit(np.cross(b - a, c - a))
        verts = np.stack([a, b, c, b, d, c], axis=2).reshape(-1, 3)
        normals = np.repeat(n.reshape(-1, 3), 6, axis=0)
        self.points.append(
            np.column_stack(
                (
                    verts,
                    normals,
                    np.broadcast_to([material, self.part, seed], verts.shape),
                )
            )
        )
        self.tris.append(self.offset + np.arange(len(verts)))
        self.offset += len(verts)

    def tube(self, path, radius, material, seed=0.0, sides=8):
        tangent = unit(np.gradient(path, axis=0))
        # Use a fixed binormal reference which does not align with the path.
        pole = min((X, Y, Z), key=lambda v: abs(tangent @ v).max())
        u = unit(np.cross(tangent, pole))
        v = np.cross(tangent, u)
        phi = np.linspace(0, TAU, sides + 1)[None, :, None]
        n = u[:, None, :] * np.cos(phi) + v[:, None, :] * np.sin(phi)
        self.grid(
            path[:, None, :] + n * np.broadcast_to(radius, (len(path),))[:, None, None],
            n,
            material,
            seed,
        )

    def cable(self, side):
        self.part = 6 if side < 0 else 7
        # A core and six real wire lays. A strand can flare away at the cut;
        # the winding and barbs move in the same deforming frame as the core.
        q = np.linspace(0, 1, 281)
        x = 4.85 * q * side
        self.tube(x[:, None] * X, 0.046, 2, 0.0, 10)
        for i in range(6):
            phi = side * i * TAU / 6 + x * 14.6
            lay = np.column_stack((x, 0.065 * np.cos(phi), 0.065 * np.sin(phi)))
            self.tube(lay, 0.031, 1 if i in (2, 5) else 0, (i + 1) / 7)
        for j in range(4):
            base = side * (0.41 + j * 1.04)
            t = np.linspace(-1, 1, 93)
            phi = t * 3.91 * pi + 0.27 * j
            rope = np.column_stack(
                [base + 0.091 * t, 0.111 * np.cos(phi), 0.111 * np.sin(phi)]
            )
            self.tube(rope, 0.022, 2, 0.1 * j)
            for i in [-1, 1]:
                q = np.linspace(0, 1, 24)
                start = rope[0 if i < 0 else -1]
                path = (
                    start
                    + np.outer(
                        q, i * (side * 0.24 * X + (0.24 + 0.09 * j) * Y + 0.075 * Z)
                    )
                    + np.outer(q * q, 0.11 * side * X - 0.19 * Z)
                )
                self.tube(path, 0.041 * (1.0 - q**1.4) + 0.001, 3, 0.35)

    def post(self, side):
        self.part = 1 if side < 0 else 2
        self.bar(-0.36 * Z, [0.43, 8, 0.56], 0, 0)
        self.bar(-0.66 * Z, [0.84, 8, 0.23], 0, 0)
        for i in (-1, 1):
            for j in range(7):
                anchor = i * (0.76 + 0.32 * j) * Y
                self.collar(anchor + 0.013 * Z, Z, 0.087, 0.15, 1, 6, j * 0.1)
                self.collar(anchor - 0.058 * Z, Z, 0.135, 0.072, 0, 20)
                for s in (-1, 1):
                    self.bar(
                        anchor + 0.308 * s * X - 0.5 * Z, [0.087, 0.018, 0.069], 0, 1
                    )
            self.bar(1.09 * i * Y + 0.07 * Z, [0.84, 0.265, 0.43], 0, 0)
            self.collar(1.09 * i * Y + 0.31 * Z, Z, 0.104, 0.14, 2, 6)
        for j in range(-3, 4):
            p = 0.255 * j * Y
            r = 0.43 + 0.062 * cos(j * 1.11)
            self.lathe(
                p,
                Y,
                [
                    (-0.122, 0.12),
                    (-0.101, r - 0.026),
                    (-0.074, r),
                    (-0.049, r),
                    (0.042, 0.268),
                    (0.074, 0.21),
                    (0.144, 0.215),
                ],
                4,
                56,
                j * 0.11,
            )
            self.collar(p + 0.101 * Y, Y, 0.249, 0.065, 1, 40)
        self.collar(0.195 * Z, Z, 0.35, 0.53, 0, 56)
        self.collar(0.441 * Z, Z, 0.269, 0.095, 2, 48, bore=0.17)
        self.collar(0.469 * Z, Z, 0.148, 0.124, 3, 6)
        self.collar(0.544 * Z, Z, 0.064, 0.024, 5, 20)
        for j in range(16):
            a = j * pi / 8
            self.collar(
                0.301 * (cos(a) * X + sin(a) * Y) + 0.468 * Z, Z, 0.017, 0.033, 1, 8
            )

    def roll(self, side):
        self.part = 3 if side > 0 else 4
        self.collar(-0.13 * Z, Z, 1.155, 0.53, 0, 108, bore=0.858)
        self.collar(-0.09 * Z, Z, 0.819, 0.27, 2, 96, bore=0.714)
        self.collar(0.118 * Z, Z, 1.063, 0.115, 1, 96, bore=0.952)
        self.collar(0.15 * Z, Z, 0.907, 0.077, 3, 96, bore=0.862)
        self.collar(0.172 * Z, Z, 1.027, 0.021, 5, 96, bore=1.012)
        for i in range(32):
            a = TAU * (i + (0.5 if side < 0 else 0)) / 32
            r = spin(a) @ X
            self.bar(1.226 * r - 0.084 * Z, [0.215, 0.143, 0.54], a, 3, i / 32)
            self.bar(1.233 * r + 0.202 * Z, [0.133, 0.082, 0.033], a, 1, i / 32)
            self.collar(1.111 * r + 0.14 * Z, Z, 0.03, 0.042, 2, 8, i / 32)
            for j in range(3):
                self.bar(
                    0.993 * (spin(a + 0.062 * j) @ X) + 0.187 * Z,
                    [0.048 if j == 0 else 0.027, 0.011, 0.025],
                    a + 0.062 * j,
                    0,
                )
            if i % 4 == 0:
                self.bar(0.612 * r - 0.091 * Z, [0.69, 0.15, 0.29], a + 0.24, 0)
                self.bar(0.583 * r + 0.058 * Z, [0.58, 0.027, 0.052], a + 0.24, 1)
                self.collar(0.882 * r + 0.227 * Z, Z, 0.058, 0.086, 2, 6)
        self.collar(-0.18 * Z, Z, 0.43, 0.93, 0, 64)
        self.collar(0.28 * Z, Z, 0.369, 0.182, 4, 56, bore=0.216)
        self.collar(0.39 * Z, Z, 0.214, 0.19, 1, 12)
        self.collar(0.49 * Z, Z, 0.109, 0.017, 5)
        for j in range(12):
            a = j * pi / 6
            self.collar(
                0.305 * (cos(a) * X + sin(a) * Y) + 0.383 * Z, Z, 0.03, 0.065, 3, 6
            )

    def build(self, machine):
        for side in (-1, 1):
            self.cable(side)
            if machine:
                self.roll(side)
            else:
                self.post(side)
        self.part = 0
        if machine:
            # The feed rolls need bearing blocks. A return line leads
            # from the back of each bearing to the common pressure rail.
            for i in (-1, 1):
                self.bar(2.43 * i * X - 0.618 * Z, [0.46, 11.0, 0.34], 0, 0)
                self.bar(3.36 * i * X - 0.52 * Z, [0.53, 11.0, 0.39], 0, 0)
                self.bar(3.32 * i * X - 0.271 * Z, [0.073, 11.0, 0.17], 0, 2)
                for side in (-1, 1):
                    a = 2.43 * i * X + 0.57 * side * Y
                    self.collar(a - 0.354 * Z, Z, 0.23, 0.528, 2, 24)
                    self.bar(a + 0.68 * i * X - 0.316 * Z, [1.46, 0.17, 0.27], 0, 0)
                    self.bar(a + 0.71 * i * X - 0.149 * Z, [1.29, 0.032, 0.086], 0, 1)
                    self.bar(a + 0.39 * side * Y - 0.344 * Z, [0.31, 1.03, 0.34], 0, 0)
                    for b in range(3):
                        u = np.linspace(0, 1, 56)
                        pts = (
                            a
                            + np.outer(
                                u,
                                i * (1.57 + 0.24 * b) * X
                                + side * (2.76 + 0.67 * b) * Y,
                            )
                            + np.outer(np.sin(pi * u), 1.13 * i * X + 0.17 * Z)
                            - 0.154 * Z
                        )
                        self.tube(pts, 0.047 if b else 0.071, 0 if b else 2, sides=9)
                    for k in range(14):
                        at = 3.36 * i * X + (0.37 + 0.17 * k) * side * Y - 0.11 * Z
                        self.bar(
                            at,
                            [0.47, 0.071, 0.19],
                            -0.27 * side * i,
                            3 if k % 4 == 0 else 0,
                        )
                    self.bar(
                        3.71 * i * X + 1.41 * side * Y - 0.49 * Z,
                        [3.21, 0.51, 0.24],
                        0,
                        0,
                    )
                    for k in range(8):
                        self.collar(
                            (2.88 + 0.22 * k) * i * X + 1.41 * side * Y - 0.316 * Z,
                            Z,
                            0.062,
                            0.089,
                            2,
                            6,
                        )

            for i in (-1, 1):
                for j in (-1, 1):
                    p = 1.23 * i * X + 1.39 * j * Y - 0.61 * Z
                    self.bar(p, [2.72, 0.29, 0.31], 0, 0)
                    self.bar(p + 0.18 * Z, [2.73, 0.051, 0.04], 0, 2)
                    for k in range(10):
                        self.collar(
                            p + k * 0.123 * i * X + 0.19 * Z, Z, 0.032, 0.058, 1, 6
                        )
                    self.collar(
                        2.43 * i * X + 0.57 * j * Y, Z, 0.375, 0.32, 0, 48, bore=0.134
                    )
                    self.collar(
                        2.43 * i * X + 0.57 * j * Y + 0.184 * Z,
                        Z,
                        0.306,
                        0.065,
                        1,
                        48,
                        bore=0.236,
                    )
                    self.collar(
                        2.43 * i * X + 0.57 * j * Y + 0.18 * Z, Z, 0.116, 0.141, 2, 8
                    )
        else:
            for i in (-1, 1):
                for j in range(3):
                    a = np.linspace(-5, 5, 151)
                    self.tube(
                        np.column_stack(
                            [
                                a,
                                i
                                * (
                                    1.06
                                    + 0.064 * j
                                    + 0.051 * np.sin(11 * a + j)
                                    + 0.14 * a
                                ),
                                -0.86 + 0.046 * np.cos(11 * a + j),
                            ]
                        ),
                        0.019,
                        0,
                    )
        return np.concatenate(self.points).astype("f4"), np.concatenate(
            self.tris
        ).astype("u4")


def camera(row):
    t, m, _impact, ring, *_ = row
    exit = row[15]
    if not m:
        u = t * 60 / 320
        eye = np.array(
            [
                -1.78 + 3.36 * u,
                0.42 - 0.79 * u,
                5.21 - 0.98 * np.sin(pi * u) + 0.16 * exit,
            ]
        )
        aim = np.array([-0.61 + 0.98 * u, 0.07 - 0.31 * exit, 0])
        roll = -0.167 + 0.28 * u + 0.014 * ring
        lens = 2.12 + 0.18 * np.sin(pi * u)
    else:
        u = t * 60 / 400
        eye = np.array(
            [
                1.59 - 2.39 * u,
                -0.36 + 0.99 * u,
                5.41 - 0.84 * np.sin(pi * u) + 1.21 * exit,
            ]
        )
        aim = np.array([0.37 - 0.63 * u, -0.24 + 0.29 * np.sin(pi * u), 0])
        roll = 0.109 + 1.46 * u * u * (3 - 2 * u) + 0.014 * ring
        lens = 2.12 + 0.21 * np.sin(pi * u)
    return eye, view(eye, aim, roll), lens


class Drawbench:
    def __init__(self, ctx, w, h, ss):
        self.ctx = ctx
        self.original = self.source(ctx, w, h, ss)

        def shader(name):
            return (HERE / name).read_text()

        def program(vert, frag):
            return ctx.program(vertex_shader=vert, fragment_shader=shader(frag))

        self.tool = program(shader("hawser.vert"), "hawser.frag")
        self.back = program(SCREEN, "spindrift.frag")
        self.stock = program(SCREEN, "halation.frag")
        self.spark = program(shader("shavings.vert"), "shavings.frag")
        self.screen = ctx.vertex_array(self.back, [])
        self.grade = ctx.vertex_array(self.stock, [])
        self.dust = ctx.vertex_array(self.spark, [])
        points, indices = Foundry().build(self.span[0] == 2400)
        self.bench = ctx.vertex_array(
            self.tool,
            [(ctx.buffer(points.tobytes()), "3f 3f 3f", "at", "normal", "tag")],
            ctx.buffer(indices.tobytes()),
        )
        print(
            len(points),
            "vertices",
            len(indices) // 3,
            "triangles on the drawbench",
            flush=True,
        )
        self.map = ctx.depth_texture((1536, 1536))
        self.map.repeat_x = self.map.repeat_y = False
        self.map.compare_func = ""
        self.sun = ctx.framebuffer(depth_attachment=self.map)
        self.tool["shadow"] = 5
        self.grain = ctx.texture(
            (512, 512),
            1,
            np.random.default_rng(3271035)
            .integers(0, 256, size=(512, 512), dtype="u1")
            .tobytes(),
        )
        self.grain.build_mipmaps()
        self.tool["scratches"] = 6
        size = (w * ss, h * ss)
        self.hdr = ctx.texture(size, 4, dtype="f2")
        self.hdr.repeat_x = self.hdr.repeat_y = False
        self.frame = ctx.framebuffer([self.hdr], ctx.depth_renderbuffer(size))
        self.back["negative"] = 4
        self.stock["light"] = 4
        self.stock["memory"] = 7
        self.prints = [ctx.texture((w, h), 4, dtype="f2") for _ in range(2)]
        self.views = [ctx.framebuffer([t]) for t in self.prints]
        self.last = -2

    def draw(self, k, record):
        s, row = record
        if k in self.span:
            self.original.last = -2
        data = self.original.draw(k, s)
        if row is None:
            return data
        ctx = self.ctx
        plate = (self.original.past if self.span[0] == 5440 else self.original.prev)[
            k % 2
        ]
        eye, basis, lens = camera(row)
        sun = view(np.array([-0.47 + 0.31 * sin(row[0]), 0.86, 0.59]), np.zeros(3), 0)
        for p in (self.tool, self.back, self.stock, self.spark):
            actuators = p["clockwork"]
            actuators.write(row[: 4 * actuators.array_length].tobytes())
            if "basis" in p:
                p["basis"].write(basis.T.tobytes())
                p["eye"].value = tuple(eye)
                p["lens"] = lens
        self.tool["sun"].write(sun.T.tobytes())
        self.grain.use(6)
        self.hdr.use(5)
        self.sun.use()
        self.sun.clear()
        ctx.enable(gl.DEPTH_TEST)
        self.tool["depthOnly"] = True
        self.bench.render()
        self.tool["depthOnly"] = False
        self.map.use(5)
        self.frame.use()
        self.frame.clear()
        ctx.disable(gl.DEPTH_TEST)
        plate.repeat_x = plate.repeat_y = False
        plate.build_mipmaps(max_level=5)
        plate.use(4)
        self.screen.render(vertices=3)
        ctx.enable(gl.DEPTH_TEST)
        self.bench.render()
        ctx.enable(gl.BLEND)
        ctx.blend_func = gl.ONE, gl.ONE
        self.frame.depth_mask = False
        self.dust.render(gl.TRIANGLE_STRIP, vertices=4, instances=1536)
        self.frame.depth_mask = True
        ctx.disable(gl.BLEND | gl.DEPTH_TEST)
        self.hdr.build_mipmaps(max_level=6)
        self.hdr.use(4)
        self.views[k % 2].use()
        self.prints[1 - k % 2].use(7)
        self.stock["fresh"] = self.last != k - 1
        self.grade.render(vertices=3)
        self.last = k
        return self.views[k % 2].read(components=3, alignment=1)
