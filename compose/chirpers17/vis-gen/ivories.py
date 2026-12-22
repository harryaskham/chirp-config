#!/usr/bin/env python3
"""A Thousand Teeth. The two manuals are the near lip of a single open spiral."""

import argparse
import hashlib
import json
from math import cos, pi, sin
from pathlib import Path

import moderngl as gl
import numpy as np
from aureole import Ore
from capstan import Z, unit
from counterpoint import strings
from daily import view
from drawing import ease, read
from fang import score
from marquetry import COUNT, R, Table, joints, keyx, wrap
from parallax import loupe
from print import SCREEN, digest
from psaltery import Psaltery
from quill import quill
from studies import main

HERE = Path(__file__).parent
START, STOP = 8800, 10600
CUTS = (8800, 9200, 9500, 9700, 10100, 10500)
EVENTS = "827fae400056d8c26e6943372c2609f80c769abc1335ab54257b2b74e26b0c41"
PITCHES = (4, 5, 6, 11, 0)


def press(events):
    hands = sorted(
        (round(s / 800), i, p)
        for i, n in enumerate(("punch", "die"))
        for s, _, p, _ in events[n]
        if START <= round(s / 800) < STOP
    )
    for turn, start in enumerate((8800, 9700)):
        strokes = []
        for j, (pick, tail) in enumerate([(4, 14), (5, 13), (3, 13)]):
            side = (turn + j) % 2
            strokes.extend([(j * 16 + pick, side, 42), (j * 16 + tail, 1 - side, 47)])
        strokes.extend([(38, 0, 42), (42, 1, 47), (48, 1, 48), (51, 0, 47)])
        strokes += [(56, 1, 42), (58, 0, 40)] if turn else [(54, 1, 40)]
        got = [(k, h, p) for k, h, p in hands if start <= k < start + 900]
        if len(strokes) != len(got):
            raise ValueError("incomplete Press")
        for (slot, side, key), (k, h, p) in zip(sorted(strokes), got, strict=True):
            if (side, key) != (h, p) or abs(k - start - 6.25 * slot) > 1:
                raise ValueError("wrong wrist, pitch or dropped step")
    return [(k, 5 * h + PITCHES.index(p % 12)) for k, h, p in hands]


def music(events, tracks):
    """One block of vec4s per picture. Zero-based indices in keyboard.vert.

    0..9: key travel, finger curl, old band, new contacts
    10..11: forearm recoil, signed pick throw, wrist jewel, open string
    12: Vent lift, breath, onset, cabinet; 13: Wrench bend, steel, onset
    14..15: Boot, Snap, Link, Drum; Motor, Edge, Plate, Choir
    16: time, shot, wet return, stops; 17.x: integrated travel
    """
    k = np.arange(START, STOP)
    t = (k - START + 0.5) / 60
    a = np.zeros((len(k), 18, 4))
    press(events)

    def transient(b, d):
        return (k >= b) * np.exp(-np.maximum(0, k - b) / d)

    def env(b, d, seq):
        v = np.array(seq.split(">"), float)
        return (
            np.interp(k + 0.5 - b, np.linspace(0, d, len(v)), v)
            * (k >= b)
            * np.exp(-np.maximum(0, k - b - d) / 3.1)
        )

    def gate(name):
        pts = tracks[name]["auto"]["jaw"]["points"]
        return 10 ** (
            np.interp(
                k + 0.5, [float(x[:-1]) * 25 for x, v in pts], [v for x, v in pts]
            )
            / 20
        )

    # Ignore octave/fifth reinforcement on each wide attack; the bass note
    # determines the key. The palms follow the old cabinet cuts underneath.
    for side, name in enumerate(["upper", "lower"]):
        level = gate(name)
        prev = -10
        for s, end, p, v in events[name]:
            b = round(s / 800)
            if not START <= b < STOP or b - prev < 2:
                continue
            prev = b
            j = PITCHES.index(p % 12) + 5 * side
            h = transient(b, 2.8) * v / 127
            a[:, j, 0] += h * 0.69 * level
            a[:, j, 1] += (
                ease((k - b + 3) / 3) * np.exp(-np.maximum(0, k - b) / 3.11) * 0.91
            )
            a[:, j, 2] += h * level
            a[:, 10 + side, 0] -= 0.136 * h * level
    for side, name in enumerate(("punch", "die")):
        g = gate(name)
        for b, d, p, v, e in read(events, tracks, name, START, STOP):
            j = PITCHES.index(p % 12) + 5 * side
            work = transient(b, 2.6) + 0.427 * transient(b, 8.6) * g
            a[:, j, 3] += transient(b, 3.9)
            a[:, j, 1] += ease((k - b + 4) / 4.0) * np.exp(
                -np.maximum(0, k - b - d) / 2.2
            )
            a[:, j, 0] += work * v * (1.0 - 0.245 * float(e["pm"]))
            a[:, 10 + side, 1] += env(b, d, e["throw"]) * (1.0 - 2 * int(e["up"]))
            a[:, 10 + side, 2] += transient(b, 6.1)
            a[:, 10 + side, 3] += work * 0.51
    a[:, :10, :2] = np.clip(a[:, :10, :2], 0, 1)
    for b, d, p, v, e in read(events, tracks, "vent", START, STOP):
        a[:, 12, 0] += env(b, d, e["lift"]) / 5
        a[:, 12, 1] += env(b, d, e["breath"]) * v
        a[:, 12, 2] += transient(b, 11.5)
    a[:, 12, 3] = gate("vent")
    for b, d, p, v, e in read(events, tracks, "wrench", START, STOP):
        a[:, 13, 0] += env(b, d, e["bend"]) / 5
        a[:, 13, 1] += env(b, d, e["steel"])
        a[:, 13, 2] += transient(b, 8.0)
    for j, name in enumerate(
        ("boot", "snap", "link", "drum", "motor", "edge", "plate")
    ):
        for s, end, p, v in events[name]:
            b = round(s / 800)
            if START <= b < STOP:
                a[:, 14 + j // 4, j % 4] += (
                    transient(b, [4.39, 6.44, 3.0, 3.5, 10.0, 11.0, 22.0][j]) * v / 127
                )
    for s, end, p, v in events["choir"]:
        b = round(s / 800)
        if START <= b < STOP:
            a[:, 15, 3] += (
                v
                / 381
                * ease((k - b + 1) / 9)
                * np.exp(-np.maximum(0, k - end / 800) / 9.0)
            )
    a[:, 16, 0] = t
    a[:, 16, 1] = np.searchsorted(CUTS, k, side="right") - 1
    a[:, 16, 2] = ease((k - 9699) / 99)
    a[:, 16, 3] = ease((k - 9662) / 10) * (k < 9700) + ease((k - 10562) / 10)
    a[:, 17, 0] = np.cumsum(
        0.028 + 0.038 * a[:, 14, 0] + 0.058 * a[:, 15, 0] + 0.09 * a[:, 12, 1]
    )
    a[:, 17, 1] = ease((k - 10035) / 177)
    a[:, 17, 2] = ease((k - 10100) / 384)
    a[:, 17, 3] = (k - START) % 100 / 100
    return a.astype("f4")


def play(reel):
    # Psaltery.song checks a different plan. Reconstruct its four action
    # lanes from this score, keeping the v6 spectral table even on Glass.
    _, bus = reel.bus(9)
    events = bus["events"]
    file = reel.root / "chirpers17-t9.yaml"
    if (
        bus["plan"] != "04de1a3fbaf2e272"
        or digest(file) != bus["source_sha256"]
        or hashlib.sha256(
            json.dumps(events, sort_keys=True, separators=(",", ":")).encode()
        ).hexdigest()
        != EVENTS
    ):
        raise ValueError("need sealed 09v6")
    tracks = {q["name"]: q for q in json.loads(file.read_bytes())["tracks"]}
    a = music(events, tracks)
    notes, hands, bow = strings(events, tracks)
    fold = np.zeros((800, 2), "f4")
    fold[-200:] = loupe(events)[:, 2:]
    result = []
    for k, s in enumerate(score(reel)):
        j = k - 8000
        glass = (notes[j], hands[j], bow[j], fold[j]) if 0 <= j < 800 else None
        result.append(((s, glass), a[k - START] if START <= k < STOP else None))
    return result


def camera(k, a):
    """Six setups. +Z is up in the well, +Y up the page above the keys."""
    push = a[14, 0]
    tilt = a[14, 1] * 0.014 + a[14, 3] * 0.009
    if k < 9200:
        u = (k - 8800) / 400
        eye = [-2.13 + 4.47 * u, -4.53 + 1.61 * u, 8.24 - 0.61 * sin(pi * u)]
        aim = [0.21 - 0.46 * u, -0.873 + 0.79 * u, 0.3]
        roll = 0.098 - 0.196 * u
        lens = 1.31
    elif k < 9500:
        u = (k - 9200) / 300
        eye = [-5.94 + 2.41 * u, 2.51 + 1.39 * u, 1.83 + 0.86 * u]
        aim = [0.21 - u, -1.19, 0.47]
        roll = 1.21 + 0.31 * u
        lens = 1.54
    elif k < 9700:
        u = (k - 9500) / 200
        lead = wrap([keyx(14), -0.36, 1.06])
        eye = lead + np.array([5.46 - u * 1.23, -1.58 - 0.79 * u, 1.29 - 0.98 * u])
        aim = lead + np.array([-1.07, -0.76 + 0.53 * u, 0.03])
        back = unit(eye - aim)
        x = unit(np.cross(Z, back))
        y = np.cross(back, x)
        return eye, np.stack([x, y, back]), 1.32 + 0.19 * u + tilt
    elif k < 10100:
        u = (k - 9700) / 400
        eye = [2.76 - 5.74 * u, -0.52 - 3.98 * u, 7.56 + 3.71 * u * u]
        aim = [0.0, -0.61 + u * 1.69, 0.24]
        roll = -0.17 + 0.316 * u
        lens = 1.19
    elif k < 10500:
        u = (k - 10100) / 400
        v = float(ease(min(1.0, u * 2.1)))
        d = 13.0 + 10.0 * v
        angle = -0.24 + u * 4.85
        eye = [d * sin(angle), R - d * cos(angle), 11.1 + 14.0 * v - 54.0 * u**2]
        aim = [0.0, 1.0 + (R - 1.0) * v, -7.76 * v - 43.0 * u**2]
        roll = 0.147 - 0.39 * sin(u * 3.31)
        lens = 1.19 - 0.18 * v
    else:
        u = (k - 10500) / 100
        angle = 2.24 + u * 0.796
        eye = [sin(angle) * 3.4, R - 3.4 * cos(angle), 4.0 - u * 15]
        aim = [0.0, R, -23.0 - u * 14]
        roll = -0.46 + 0.658 * u
        lens = 0.876
    eye = np.asarray(eye)
    return eye, view(eye, np.asarray(aim), roll + tilt), lens + 0.012 * push


class Concert:
    def __init__(self, ctx, w, h, ss):
        self.ctx = ctx
        self.source = Psaltery(ctx, w, h, ss)
        self.last = -2

        def pair(vert, frag):
            return ctx.program(
                vertex_shader=(HERE / vert).read_text() if vert else SCREEN,
                fragment_shader=(HERE / frag).read_text(),
            )

        self.board = pair("keyboard.vert", "pearl.frag")
        self.sky = pair(None, "well.frag")
        self.ribbon = pair("cantus.vert", "cantus.frag")
        self.lens = pair(None, "reservoir.frag")
        self.silk = pair("binding.vert", "binding.frag")
        self.weave = ctx.vertex_array(self.silk, [])
        self.ray = ctx.vertex_array(self.sky, [])
        self.plate = ctx.vertex_array(self.lens, [])
        self.lace = ctx.vertex_array(self.ribbon, [])

        def mesh(v, i):
            return ctx.vertex_array(
                self.board,
                [(ctx.buffer(v.tobytes()), "3f 3f 3f", "point", "normal", "tag")],
                index_buffer=ctx.buffer(i.tobytes()),
            )

        player = Ore()
        player.traveller()
        figure = np.concatenate(player.points).astype("f4")
        figure[:, 7] += 40
        self.player = mesh(figure, np.concatenate(player.tris).astype("u4"))
        self.keys = mesh(*Table().key(True))
        self.remote = mesh(*Table().key(False))
        self.hands = mesh(*Table().hands())
        self.arch = mesh(*Table().buttress())
        v, i = quill()
        v[:, 6:] = np.column_stack([v[:, 8] + 9, v[:, 8] * 0 + 42, v[:, 6]])
        self.knife = mesh(v, i.astype("u4"))
        self.map = ctx.depth_texture((2048, 1536))
        self.map.repeat_x = self.map.repeat_y = False
        self.map.compare_func = ""
        self.sun = ctx.framebuffer(depth_attachment=self.map)

        def surface(size, z=False):
            tex = ctx.texture(size, 4, dtype="f2")
            tex.repeat_x = tex.repeat_y = False
            return tex, ctx.framebuffer(
                [tex], depth_attachment=ctx.depth_renderbuffer(size) if z else None
            )

        self.raw, self.frame = surface((w * 9 // 8, h * 9 // 8), True)
        self.hist = [surface((w, h)) for _ in range(2)]
        self.wood = ctx.texture(
            (768, 768),
            1,
            np.random.default_rng(99146).integers(0, 256, (768, 768), "u1").tobytes(),
        )
        self.wood.build_mipmaps()
        for program in (self.board, self.sky, self.ribbon, self.lens):
            for name, n in [("wood", 6), ("depths", 7), ("screen", 8), ("past", 9)]:
                if name in program:
                    program[name] = n

    def draw(self, k, state):
        base, a = state
        if a is None:
            return self.source.draw(k, base)
        eye, axis, lens = camera(k, a)
        ctx = self.ctx
        sun = view(
            np.array([-0.361 + 0.217 * sin(a[16, 0]), 0.51, 0.741]), np.zeros(3), 0
        )
        for p in (self.board, self.sky, self.ribbon, self.lens, self.silk):
            if "music" in p:
                p["music"].write(a[: p["music"].array_length].tobytes())
            if "eye" in p:
                p["eye"] = tuple(eye)
            if "lens" in p:
                p["lens"] = lens
            for key, m in [("basis", axis), ("sun", sun)]:
                if key in p:
                    p[key].write(m.T.astype("f4").tobytes())
        self.wood.use(6)
        self.board["bone"].write(joints(a).tobytes())
        late = k >= 10100

        def scene(shadow):
            self.board["shadow"] = shadow
            self.board["skip"] = 0
            self.player.render()
            self.hands.render()
            self.keys.render(instances=28)
            if not shadow:
                total = COUNT if late else 116
                self.board["skip"] = 28
                self.remote.render(instances=total - 28)
                self.board["skip"] = 0
                self.arch.render(instances=total // 8)
                self.knife.render(instances=total)
            else:
                self.knife.render(instances=28)

        self.raw.use(7)
        ctx.enable(gl.DEPTH_TEST)
        self.sun.use()
        self.sun.clear()
        scene(True)
        self.map.use(7)
        self.frame.use()
        self.frame.clear()
        ctx.disable(gl.DEPTH_TEST)
        self.ray.render(vertices=3)
        ctx.enable(gl.DEPTH_TEST)
        scene(False)
        if k >= 9700:
            self.weave.render(vertices=6, instances=(896 if late else 192) * 9)
        ctx.enable(gl.BLEND)
        ctx.blend_func = gl.ONE, gl.ONE
        self.frame.depth_mask = False
        self.lace.render(vertices=6, instances=7400 if late else 2350)
        self.frame.depth_mask = True
        ctx.disable(gl.BLEND | gl.DEPTH_TEST)
        self.raw.build_mipmaps(max_level=6)
        self.raw.use(8)
        self.hist[1 - k % 2][0].use(9)
        out = self.hist[k % 2][1]
        out.use()
        self.lens["reset"] = k in CUTS or k != self.last + 1
        self.plate.render(vertices=3)
        self.last = k
        return out.read(components=3, alignment=1)


PROGRAM = [(9, 86, 107, play, Concert)]
if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder", type=Path)
    p.add_argument("out", type=Path)
    p.add_argument("--width", type=int, default=1280)
    main(
        p.parse_args(),
        PROGRAM,
        "ivories-ece9a92b5-inputs.json",
        dependencies=(),
        rate=14400,
    )
