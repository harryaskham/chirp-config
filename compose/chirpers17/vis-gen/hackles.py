#!/usr/bin/env python3
"""Hackles. Corridor on the sealed Hounds v27, between the wire and Pack."""

import argparse
import json
from math import cos, sin
from pathlib import Path

import moderngl as gl
import numpy as np
from daily import view
from drawing import Fence, corner, ease, read
from print import SCREEN
from studies import main
from wildwood import coppice
from wirehair import EYE, Dog

HERE = Path(__file__).parent
IN, OUT = 5760, 6720
CUTS = (IN, 5920, 6160, 6400, 6560, 6666)


def beats(events):
    return [round(a / 800) for a, *_ in events["snap"] if IN <= round(a / 800) < OUT]


def snarl(events, tracks):
    k = np.arange(IN, OUT)
    t = (k - IN + 0.5) / 60
    a = np.zeros((len(t), 9, 4))
    a[:, 0, 0] = t

    def notes(name):
        return list(read(events, tracks, name, IN, OUT))

    def impulse(b, d):
        return (k >= b) * np.exp(-np.maximum(0, k - b) / d)

    def contour(b, d, lane):
        p = np.array(lane.split(">"), float)
        return (
            np.interp(k + 0.5 - b, np.linspace(0, d, len(p)), p)
            * (k >= b)
            * np.exp(-np.maximum(0.0, k - b - d) / 6)
        )

    def lane(name, key):
        pts = tracks[name]["auto"][key]["points"]
        # 180 bpm in four: 20 pictures per beat.
        return np.interp(
            k + 0.5,
            [float(b.removesuffix("b")) * 20 for b, _ in pts],
            [v for _, v in pts],
        )

    voice = notes("pack")
    air = notes("breath")
    hammers = notes("knuckle")
    roll = beats(events)
    if (
        [p for b, d, p, v, e in voice] != [57, 52] * 3
        or len(air) != 15
        or len(hammers) != 15
    ):
        raise ValueError("wrong kennel")
    if roll != list(range(6400, 6560, 10)) + list(range(6560, 6670, 5)):
        raise ValueError("wrong roll")
    for j, (b, d, p, v, e) in enumerate(air):
        a[:, 0, 1] += v * contour(b, d, e["grit"])
        a[:, 0, 2] += contour(b, d, e["scoop"])
        a[:, 0, 3] += impulse(b, 9) * v
    for b, d, p, v, e in voice:
        a[:, 1, 0] += v * contour(b, d, e["mouth"])
        a[:, 1, 1] += contour(b, d, e["fall"])
        a[:, 1, 2] += impulse(b, 12.0)
        a[:, 1, 3] += impulse(b, 39) * (1 if p == 57 else -1)
    for j, (b, d, p, v, e) in enumerate(hammers):
        a[:, 2, j % 2] += impulse(b, 5) * v
        a[:, 2, 2] += contour(b, d, e["recoil"]) * v / 13
        a[:, 2, 3] += contour(b, d, e["hit"]) * v
    for b, d, p, v, e in notes("padlock"):
        a[:, 3, 0] += contour(b, d, e["snarl"]) * v
        a[:, 3, 1] += contour(b, d, e["slip"]) * v * 0.25
    for b, d, p, v, e in notes("throat"):
        a[:, 3, 2] += contour(b, d, e["grit"]) * v
        a[:, 3, 3] += contour(b, d, e["scoop"]) * v * 0.36
    for b, d, p, v, e in notes("drag"):
        a[:, 4, 0] += contour(b, d, e["slack"]) * v
        a[:, 4, 1] += contour(b, d, e["slide"]) * v * 0.2
    for s, end, p, v in events["chain"]:
        b = round(s / 800)
        if IN <= b < OUT:
            a[:, 4, 2 + int(p != 42)] += impulse(b, 9) * v / 127
    for j, (b, d, p, v, e) in enumerate(notes("snap")):
        a[:, 5, 0] += ease((k - b + 1) / 4.5)
        a[:, 5, 1] += impulse(b, 2.26) * v
        a[:, 5, 2] += impulse(b, 5.4) * v * (-1) ** j
        a[:, 5, 3] += impulse(b, 12) * np.sin((k - b) * 0.58) * v
    a[:, 6, 0] = 1 - lane("breath", "muzzle")
    a[:, 6, 1] = lane("padlock", "near")
    a[:, 6, 2] = lane("throat", "lips")
    a[:, 6, 3] = ease((k - 6665) / 21)
    # The pawls accelerate, not the shutter. The last clack leaves only one eye.
    a[:, 7, 0] = np.searchsorted(roll, k, side="right")
    a[:, 7, 1] = ease((k - 6560) / 105)
    a[:, 7, 2] = ease((k - 6666) / 50)
    a[:, 7, 3] = np.searchsorted(CUTS, k, side="right") - 1
    a[:, 8, 0] = np.clip(
        0.127
        + (0.105 + 0.075 * a[:, 6, 0]) * a[:, 0, 1]
        + 0.625 * a[:, 1, 0]
        + 0.28 * a[:, 3, 0]
        + (0.12 + 0.143 * a[:, 6, 2]) * a[:, 3, 2]
        + 0.116 * a[:, 4, 0]
        + 0.15 * a[:, 5, 1],
        0,
        0.92,
    )
    a[:, 8, 1] = (
        0.06 * np.sin(1.47 * t)
        + 0.084 * a[:, 1, 3]
        + 0.067 * a[:, 3, 1]
        - 0.034 * a[:, 3, 3]
        + 0.031 * a[:, 5, 2]
    )
    a[:, 8, 2] = (
        0.093 * np.sin(1.09 * t)
        + 0.062 * a[:, 0, 2]
        + 0.081 * a[:, 4, 1]
        + 0.027 * a[:, 5, 3]
    )
    a[:, 8, 3] = (
        0.063 * np.cos(1.64 * t)
        + 0.086 * (a[:, 2, 1] - a[:, 2, 0])
        + 0.12 * a[:, 1, 0]
        + 0.051 * a[:, 1, 1]
        + 0.032 * a[:, 5, 2]
    )
    a[:, 8] *= 1 - ease((k - 6649) / 17)[:, None]
    return a.astype("f4")


def growl(reel):
    base = corner(reel)
    tracks = {
        t["name"]: t
        for t in json.loads((reel.root / "chirpers17-t3.yaml").read_bytes())["tracks"]
    }
    rows = snarl(reel.bus(3)[1]["events"], tracks)
    return [
        (record, rows[k - IN] if IN <= k < OUT else None)
        for k, record in enumerate(base)
    ]


def turn(a):
    yaw, tilt, nod = map(float, a[8, 1:])
    u, v = sin(yaw), cos(yaw)
    s, c = sin(tilt), cos(tilt)
    p, q = sin(nod), cos(nod)
    return (
        np.asarray([[v, 0, u], [0, 1, 0], [-u, 0, v]])
        @ np.asarray([[c, -s, 0], [s, c, 0], [0, 0, 1]])
        @ np.asarray([[1, 0, 0], [0, q, p], [0, -p, q]])
    )


def camera(k, a):
    t = a[0, 0]
    shake = 0.031 * a[2, 2] + 0.018 * a[5, 3]
    roll = 0.027 * sin(t * 1.72)
    lens = 1.68
    if k < 5920:
        u = (k - IN) / 160
        eye = [3.18 + 0.58 * u, -0.24 + 0.69 * u, 1.34 + 1.68 * u]
        aim = [0.13, 0.024 + 0.19 * u, 1.04 - 0.54 * u]
        lens = 2.311 - 0.507 * u
        roll += -0.19 + 0.24 * u
    elif k < 6160:
        u = (k - 5920) / 240
        eye = [-4.39 + 0.68 * u, 1.14 - 0.81 * u, 2.54 + 1.31 * u]
        aim = [-0.19, 0.17, 0.25]
        lens = 1.45 + 0.318 * u
        roll += 0.162 - 0.174 * u
    elif k < 6400:
        u = (k - 6160) / 240
        eye = [
            1.37 * sin(u * 3.84 - 0.9),
            0.54 + 0.87 * u,
            4.83 + 0.99 * sin(np.pi * u),
        ]
        aim = [0.0, -0.051, 0.2]
        roll *= -1.3
        lens = 1.408
    elif k < 6560:
        u = (k - 6400) / 160
        eye = [-0.05 + 0.18 * u, 0.745 + 0.23 * u, 4.94 - 1.67 * u]
        aim = [0.0, 0.18, 0.11]
        roll = 0.017 * a[5, 2]
        lens = 1.53
    elif k < 6666:
        u = float(a[7, 1])
        aim = EYE + [0, 0, 0.073]
        eye = aim + np.array([2.37 - 1.94 * u, 0.52 - 0.44 * u, 2.54 - 1.66 * u])
        roll = 0.216 - 0.42 * u
        lens = 1.69
    else:
        u = float(a[7, 2])
        aim = EYE + [0.0, 0.0, 0.08]
        eye = aim + np.array([0.174 - 0.036 * u, 0.031, 0.398 - 0.059 * u])
        roll = -0.211
        lens = 1.81
    eye = np.array(eye)
    axis = view(eye, np.array(aim), roll + shake * 0.86)
    return eye, axis, lens + shake


class Mask:
    def __init__(self, ctx, w, h, ss):
        self.source = Fence(ctx, w, h, ss)
        self.ctx = ctx
        self.last = -2

        def pair(vertex, fragment):
            return ctx.program(
                vertex_shader=SCREEN if vertex is None else (HERE / vertex).read_text(),
                fragment_shader=(HERE / fragment).read_text(),
            )

        self.dog = pair("jawbone.vert", "jawbone.frag")
        v, i = Dog().build()
        self.mask = ctx.vertex_array(
            self.dog,
            [(ctx.buffer(v.tobytes()), "3f 3f 3f", "point", "normal", "tag")],
            index_buffer=ctx.buffer(i.tobytes()),
        )
        self.sky = pair(None, "briar.frag")
        self.paper = ctx.vertex_array(self.sky, [])
        trees = coppice()
        self.trees = ctx.texture(trees.size, 3, trees.tobytes())
        self.trees.repeat_y = False
        self.trees.build_mipmaps()
        self.sky["wood"] = 12
        self.fog = pair("exhale.vert", "exhale.frag")
        self.plume = ctx.vertex_array(self.fog, [])
        self.print = pair(None, "gash.frag")
        self.screen = ctx.vertex_array(self.print, [])
        self.map = ctx.depth_texture((2048, 2048))
        self.map.repeat_x = self.map.repeat_y = False
        self.map.compare_func = ""
        self.sun = ctx.framebuffer(depth_attachment=self.map)

        def surface(size, z=False):
            tex = ctx.texture(size, 4, dtype="f2")
            tex.repeat_x = tex.repeat_y = False
            return tex, ctx.framebuffer(
                [tex], depth_attachment=ctx.depth_renderbuffer(size) if z else None
            )

        self.raw, self.frame = surface((w * 5 // 4, h * 5 // 4), True)
        self.hist = [surface((w, h)) for _ in range(2)]
        self.noise = ctx.texture(
            (1024, 1024),
            1,
            np.random.default_rng(70703).integers(0, 256, (1024, 1024), "u1").tobytes(),
        )
        self.noise.build_mipmaps()
        for p in [self.sky, self.dog, self.fog, self.print]:
            for name, i in [
                ("chart", 8),
                ("depths", 9),
                ("image", 10),
                ("history", 11),
            ]:
                if name in p:
                    p[name] = i

    def draw(self, k, row):
        base, a = row
        if a is None:
            return self.source.draw(k, base)
        ctx = self.ctx
        eye, axis, lens = camera(k, a)
        rot = turn(a)
        sun = view(np.array([-0.68 + 0.17 * sin(a[0, 0]), 0.671, 0.69]), np.zeros(3), 0)
        self.noise.use(8)
        self.trees.use(12)
        for p in [self.dog, self.sky, self.fog, self.print]:
            p["music"].write(a[: p["music"].array_length].tobytes())
            if "eye" in p:
                p["eye"] = tuple(eye)
            if "lens" in p:
                p["lens"] = lens
            for key, mat in [("basis", axis), ("turn", rot), ("sun", sun)]:
                if key in p:
                    p[key].write(mat.T.astype("f4").tobytes())
        ctx.enable(gl.DEPTH_TEST)
        self.raw.use(9)
        self.sun.use()
        self.sun.clear()
        self.dog["shadow"] = True
        self.mask.render()
        ctx.disable(gl.DEPTH_TEST)
        self.map.use(9)
        self.frame.use()
        self.frame.clear()
        self.paper.render(vertices=3)
        ctx.enable(gl.DEPTH_TEST)
        self.dog["shadow"] = False
        self.mask.render()
        ctx.enable(gl.BLEND)
        ctx.blend_func = gl.ONE, gl.ONE
        self.frame.depth_mask = False
        self.plume.render(vertices=6, instances=2032)
        self.frame.depth_mask = True
        ctx.disable(gl.BLEND | gl.DEPTH_TEST)
        self.raw.build_mipmaps(max_level=6)
        self.raw.use(10)
        self.hist[1 - k % 2][0].use(11)
        out = self.hist[k % 2][1]
        out.use()
        self.print["reset"] = self.last + 1 != k or k in CUTS
        self.screen.render(vertices=3)
        self.last = k
        return out.read(components=3, alignment=1)


PROGRAM = [(3, 71, 86, growl, Mask)]
if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder", type=Path)
    p.add_argument("out", type=Path)
    p.add_argument("--width", type=int, default=1280)
    main(
        p.parse_args(),
        PROGRAM,
        "drawing-526175fa2-inputs.json",
        dependencies=(),
        rate=14400,
    )
