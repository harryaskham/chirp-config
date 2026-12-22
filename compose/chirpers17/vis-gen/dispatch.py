#!/usr/bin/env python3
"""Dispatch. Five notes and the people carried by them change rooms at 7.5 seconds."""

import argparse
import hashlib
import json
from math import sin
from pathlib import Path

import moderngl as gl
import numpy as np
from condensation import BEGIN, score_glass
from daily import view
from drawing import ease, read
from filament import aperture
from machine import Station, score
from paternoster import PITCH, Works
from print import SCREEN, digest
from runaway import FIRST, Punch, wind
from studies import main

HERE = Path(__file__).parent
RANGE = {7: (8400, 8850), 10: (3900, 4500)}
PINS = {
    7: (
        "3f2099b26a40c0a7",
        "1b5ee47f5dd4e1b9927dacd1a36b41230c7d78a7f077a5da77b7859dd41ceace",
    ),
    10: (
        "ebc0042ccfac8d03",
        "9fc41e743301bb0a381ee612ee2142eaf88a9dae4568763ec8efa2baf87c8d2a",
    ),
}


def phrase(n, events):
    """The first five, including the roots of the two guitar chords on seven."""

    def line(name, lo, hi):
        return [
            (round(s / 800), p)
            for s, _, p, _ in events[name]
            if lo <= round(s / 800) < hi
        ]

    if n == 7:
        chords = line("drawbar", 8550, 8625)
        if [p for _, p in chords] != [31, 38, 38, 45]:
            raise ValueError("a lift has lost its fifth")
        notes = line("collector", 8550, 8625) + chords[::2]
        answer = line("dispatch", 8625, 8675)
    else:
        notes = line("reed", 4200, 4300) + line("quench", 4200, 4300)
        answer = line("quench", 4300, 4350)
    keys = [31, 34, 33, 31, 38] if n == 7 else [67, 70, 45, 43, 38]
    if [p for _, p in notes] != keys or [p for _, p in answer] != [
        p + (12 if n == 10 else 0) for p in (50, 53, 55)
    ]:
        raise ValueError("wrong five or reply")
    return [t for t, _ in notes], [t for t, _ in answer]


def controls(n, events, tracks):
    start, stop = RANGE[n]
    k = np.arange(start, stop)
    t = (k - start) / 60
    a = np.zeros((len(t), 12, 4))
    a[:, 7, 0] = t
    a[:, 7, 1] = n == 10

    def pulse(b, d):
        return (k >= b) * np.exp(-np.maximum(0, k - b) / d)

    def pad(b, d):
        return ease((k - b + 1) / d)

    def note(name):
        return [
            (round(s / 800), p, v / 127)
            for s, _, p, v in events[name]
            if start <= round(s / 800) < stop
        ]

    def knots(b, d, s):
        v = np.array(s.split(">"), float)
        return np.interp(k - b + 0.5, np.linspace(0, d, len(v)), v)

    def lane(name, key):
        pts = tracks[name]["auto"][key]["points"]
        if key == "uncouple":
            pts = [(b, 1 - y) for b, y in pts]
        return aperture(pts, stop)[start:]

    def flare(i, b, power, tint):
        h = power * pulse(b, 8.1)
        a[:, i, 1] += h
        a[:, i, 2] += power * pulse(b, 18) * np.sin((k - b) * 0.275)
        a[:, i, 3] = np.where(h > 0.06, tint, a[:, i, 3])

    beat, reply = phrase(n, events)
    for i, b in enumerate(beat):
        flare(i, b, 1.0, float(i >= (3 if n == 7 else 2)))
        a[:, i, 0] -= 0.265 * pad(b, 9)
        if n == 10:
            a[:, 10, 3] += pad(b, 6)
    for i, b in enumerate(reply):
        flare(4 - 2 * i, b, 1.0, 0.52)
        a[:, 4 - 2 * i, 0] += 0.25 * pad(b, 9)
        a[:, 9, 3] += pulse(b, 10)
    names = (
        ["wheel", "hammer", "piston", "boiler"]
        if n == 7
        else ["shoe", "crack", "ram", "winch"]
    )
    for j, name in enumerate(names):
        for b, p, v in note(name):
            a[:, 8, j] += pulse(b, 6 + j * 3) * v
    if n == 7:
        a[:, 7, 2] = ease((k - 8708) / 126)
        for i in range(5):
            a[:, i, 0] += (1 - pad(8401 + 14 * i, 68)) * (
                1.54 + 0.161 * i
            ) + 0.061 * np.sin(t * 1.31 + i)
            a[:, i, 0] *= 1 - a[:, 7, 2]
        for j, (b, p, v) in enumerate(note("wheel")):
            a[:, 5 + j % 6 // 4, j % 6 % 4] += v * pulse(b, 6)
        for b, d, p, v, e in read(events, tracks, "dispatch", start, stop):
            for j, key in enumerate(["wind", "door", "valve"]):
                a[:, 9, j] += knots(b, d, e[key]) * pulse(b, d * 1.51)
        for b, d, p, v, e in read(events, tracks, "collector", start, stop):
            a[:, 10, 0] += knots(b, d, e["lurch"]) * pulse(b, d)
        a[:, 10, 1] = lane("collector", "uncouple")
        a[:, 10, 2] = lane("dispatch", "uncouple")
        for i in range(5):
            flare(i, 8675, 0.82, 0.13)
        for i, (b, p, v) in enumerate(note("signal")):
            flare([1, 3, 2][i], b, v * 0.75, 0.57)
        a[:, 11, 0] = np.cumsum(0.003 + 0.011 * a[:, 8, 0] + 0.007 * a[:, 8, 2])
        a[:, 11, 1] = ease((k - 8675) / 49)
    else:
        a[:, 7, 2] = ease((k - 3900) / 76)
        a[:, 7, 3] = ease((k - 4371) / 125)
        for j, (b, p, v) in enumerate(
            [(b, p, v) for b, p, v in note("axle") if 4000 <= b < 4200]
        ):
            a[:, 5 + j % 6 // 4, j % 6 % 4] += v * pulse(b, 7.4)
        notes = list(read(events, tracks, "quench", start, 4200)) + list(
            read(events, tracks, "reed", start, 4200)
        )
        if [p for b, d, p, v, e in notes] != [62, 50, 62]:
            raise ValueError("lost the crossing")
        for j, (b, d, p, v, e) in enumerate(notes):
            bend = knots(b, d, e["bend"])
            gate = pad(b, 7) * (1 - pad(b + d, 24))
            a[:, 9, j] = bend * gate
            a[:, j * 2, 0] += gate * ((p - 56) / 10 + bend * 0.12)
            a[:, j * 2, 1] += gate * (0.38 + 0.29 * abs(bend) / 7)
            if j == 2:
                a[:, 10, 0] = gate * knots(b, d, e["air"])
        a[:, 10, 1] = lane("quench", "vent")
        a[:, 10, 2] = lane("reed", "vent")
        for b, p, v in note("filament"):
            flare(2 if p == 43 else 3, b, v, 0.38)
        for b, p, v in note("tubs"):
            for i in range(5):
                flare(i, b, v, 0.85)
        a[:, 11, 0] = np.cumsum(0.006 + 0.013 * a[:, 8, 0])
        a[:, 11, 1] = ease((k - 3996) / 73)
        a[:, 11, 2] = ease((k - 4318) / 59)
        for i in range(5):
            a[:, i, 0] += 0.069 * np.sin(t * 2 + i) * a[:, 7, 2] + a[:, 7, 3] * (
                -2.24 if i != 2 else 2.05
            )
    return a.astype("f4")


def route(reel, n):
    _, bus = reel.bus(n)
    src = reel.root / f"chirpers17-t{n}.yaml"
    events = bus["events"]
    identity = hashlib.sha256(
        json.dumps(events, sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest()
    if PINS[n] != (bus["plan"], identity) or digest(src) != bus["source_sha256"]:
        raise ValueError("wrong cars")
    tracks = {r["name"]: r for r in json.loads(src.read_bytes())["tracks"]}
    rows = controls(n, events, tracks)
    if n == 7:
        extra = np.zeros((bus["frames"], 8), "f4")
        extra[FIRST:BEGIN] = wind(events, tracks)
        base = np.column_stack((score_glass(reel), extra))
    else:
        base = score(reel)
    lo, hi = RANGE[n]
    return [(s, rows[k - lo] if lo <= k < hi else None) for k, s in enumerate(base)]


def ignition(reel):
    return route(reel, 7)


def stall(reel):
    return route(reel, 10)


def viewpoint(k, a):
    _t, m, h, end = map(float, a[7])
    x, y, z = 0.0, 0.39, 6.92
    aim = -0.104
    roll = 0.0
    target = 0.0
    if not m:
        pull = float(ease((k - 8400) / 143))
        u = 1 - pull
        x = -2.67 * u + 0.18 * (1 - h)
        y += 0.77 * u
        z -= 3.32 * u
        aim += 0.86 * u
        target = -1.63 * u
        roll = -0.156 * u
        if 8700 <= k:
            x += 1.54 * sin(np.pi * h)
            roll = 0.072 * sin(np.pi * h)
            z -= 0.92 * sin(np.pi * h)
    elif k < 4000:
        x = -2.82 * h
        y += 2.31 * h
        z += 1.13 * h
        roll = -0.16 * h
    elif k < 4200:
        v = (k - 4000) / 200
        x = -3.69 + 7.51 * v
        target = -2.11 + 4.03 * v
        y = -0.67 + 0.31 * sin(v * 3.81)
        z = 2.42 + 1.49 * sin(v * 3.14)
        aim = 0.25 - 0.37 * v
        roll = 0.21 - 0.44 * v
    else:
        u = (k - 4200) / 300
        x = 0.16 * sin(4.0 * u) + 0.27 * end
        z += 1.56 - 5.81 * end
        y += 0.34 * u - 0.81 * end
        aim -= 0.54 + 0.072 * end
        roll = -0.061 * end
    eye = np.array([x, y, z])
    return eye, view(eye, np.array([target, aim, 0]), roll), 1.72


class Lift:
    def __init__(self, ctx, w, h, ss):
        self.original = self.source(ctx, w, h, ss)
        self.ctx = ctx
        self.last = -2

        def src(name):
            return (HERE / name).read_text()

        def stage(mesh, frag):
            p = ctx.program(
                vertex_shader=src("elevator.vert"), fragment_shader=src(frag)
            )
            v, i = mesh()
            return p, ctx.vertex_array(
                p,
                [(ctx.buffer(v.tobytes()), "3f 3f 3f", "point", "normal", "tag")],
                index_buffer=ctx.buffer(i.tobytes()),
            )

        self.iron = stage(Works().bank, "elevator.frag")
        self.window = stage(Works().windows, "belljar.frag")

        def flat(name):
            p = ctx.program(vertex_shader=SCREEN, fragment_shader=src(name))
            return p, ctx.vertex_array(p, [])

        self.back = flat("concours.frag")
        self.finish = flat("lockgate.frag")
        self.map = ctx.depth_texture((2048, 1536))
        self.map.compare_func = ""
        self.map.repeat_x = self.map.repeat_y = False
        self.shadow = ctx.framebuffer(depth_attachment=self.map)

        def surface(size, depth=False):
            q = ctx.texture(size, 4, dtype="f2")
            q.repeat_x = q.repeat_y = False
            return q, ctx.framebuffer(
                [q], depth_attachment=ctx.depth_renderbuffer(size) if depth else None
            )

        self.raw, self.frame = surface((w * 5 // 4, h * 5 // 4), True)
        self.glass, self.bath = surface(self.raw.size, True)
        self.hist = [surface((w, h)) for _ in range(2)]
        self.grain = ctx.texture(
            (512, 512),
            1,
            np.random.default_rng(73727).integers(0, 256, (512, 512), "u1").tobytes(),
        )
        for p, _ in (self.iron, self.window, self.back, self.finish):
            for name, unit in [
                ("plate", 0),
                ("chart", 1),
                ("depths", 2),
                ("pane", 3),
                ("history", 4),
            ]:
                if name in p:
                    p[name] = unit
            if "pitch" in p:
                p["pitch"] = PITCH

    def draw(self, k, record):
        s, a = record
        if a is None:
            if self.source is Punch:
                for i, image in enumerate(self.original.images, 2):
                    image.use(i)
                self.original.noise.use(9)
            else:
                self.original.noise.use(3)
            return self.original.draw(k, s)
        eye, axis, lens = viewpoint(k, a)
        ctx = self.ctx
        sun = view(np.array([-0.6 + 0.31 * sin(a[7, 0]), 0.83, 1.17]), np.zeros(3), 0)
        self.grain.use(1)
        for p, _ in (self.iron, self.window, self.back, self.finish):
            p["score"].write(a[: p["score"].array_length].tobytes())
            for name, mat in [("basis", axis), ("sun", sun)]:
                if name in p:
                    p[name].write(mat.T.tobytes())
            if "eye" in p:
                p["eye"] = tuple(eye)
            if "lens" in p:
                p["lens"] = lens
        m = bool(a[7, 1])
        p, field = self.iron
        self.raw.use(2)
        ctx.enable(gl.DEPTH_TEST)
        p["passID"] = 0
        self.shadow.use()
        self.shadow.clear()
        field.render()
        self.map.use(2)
        self.frame.use()
        self.frame.clear()
        ctx.disable(gl.DEPTH_TEST)
        self.back[1].render(vertices=3)
        ctx.enable(gl.DEPTH_TEST)
        p["passID"] = 1
        field.render()
        if m:
            p["passID"] = 2
            field.render()
        self.raw.build_mipmaps(max_level=5)
        self.raw.use(0)
        self.bath.use()
        self.bath.clear()
        p, windows = self.window
        p["passID"] = 1
        windows.render()
        if m:
            p["passID"] = 2
            windows.render()
        ctx.disable(gl.DEPTH_TEST)
        self.glass.build_mipmaps(max_level=5)
        self.glass.use(3)
        self.hist[1 - k % 2][0].use(4)
        out = self.hist[k % 2][1]
        out.use()
        self.finish[0]["reset"] = k != self.last + 1 or k in (4000, 4200)
        self.finish[1].render(vertices=3)
        self.last = k
        return out.read(components=3, alignment=1)


class Depart(Lift):
    source = Punch


class Arrive(Lift):
    source = Station


PROGRAM = [(7, 112, 118, ignition, Depart), (10, 39, 45, stall, Arrive)]
if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder", type=Path)
    p.add_argument("out", type=Path)
    p.add_argument("--width", type=int, default=1280)
    main(p.parse_args(), PROGRAM, "dispatch-2100aa2c6-inputs.json", rate=14400)
