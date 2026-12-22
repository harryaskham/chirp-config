#!/usr/bin/env python3
"""The Bell Foundry. Bronze presses a face into wax; the hollow looks back."""

import argparse
import hashlib
import json
from math import sin
from pathlib import Path

import moderngl as gl
import numpy as np
from burin import engrave, mesh
from daily import view
from drawing import ease, read
from nodes import Filings, response
from print import SCREEN, digest
from studies import main

HERE = Path(__file__).parent
ENTER, REVERSE, EXIT = 7200, 7680, 7920
CHORD = (57, 60, 59, 64)
EVENTS = "828666e08af9275d4fa369d071681b7f17d2ab6c0801a81183cec23cd67cecb5"


def tools(events, tracks):
    k = np.arange(ENTER, EXIT)
    a = np.zeros((len(k), 8, 4))
    a[:, 0, 0] = (k - ENTER) / 60
    a[:, 0, 1] = ease((k - ENTER + 9) / 243)
    a[:, 0, 2] = ease((k - 7548) / 122)
    a[:, 0, 3] = k >= REVERSE

    def notes(name):
        return [
            (round(s / 800), p, v / 127)
            for s, _, p, v in events[name]
            if ENTER <= round(s / 800) < EXIT
        ]

    def pulse(t, d):
        return (k >= t) * np.exp(-np.maximum(k - t, 0) / d)

    strikes = notes("bronze")
    expected = [CHORD[(j + j // 4) % 4] for j in range(24)]
    if [p for _, p, _ in strikes] != expected:
        raise ValueError("rotated cantus missing")
    for t, n, vel in strikes:
        j = CHORD.index(n)
        a[:, 1, j] += vel * pulse(t, 9.6)
        a[:, 2, j] += ease((k - t + 1) / 19) / 4 if t < REVERSE else 0.0
    a[:, 3, 0] = sum(v * pulse(t, 5.4) for t, n, v in notes("kick"))
    a[:, 3, 1] = sum(v * pulse(t, 6.4) for t, n, v in notes("snare"))
    a[:, 3, 2] = sum(v * pulse(t, 4.7) for t, n, v in notes("teeth"))
    a[:, 3, 3] = sum(v * pulse(t, 21) for t, n, v in notes("bellplate"))
    for j, name in enumerate(["wire", "flame", "keel", "stepper"]):
        for t, n, v in notes(name):
            a[:, 4, j] += v * pulse(t, 7)
            if j < 2 and t >= REVERSE:
                a[:, 7, 2] += ease((k - t + 1) / 7) * (0.073 * (n - 67))

    def shaped(t, d, s):
        v = np.array(s.split(">"), float)
        return (
            np.interp(k - t + 0.5, np.linspace(0, d, len(v)), v)
            * (k >= t)
            * np.exp(-np.maximum(0, k - t - d) / 4)
        )

    strokes = list(read(events, tracks, "taper", ENTER, EXIT))
    if len(strokes) != 6:
        raise ValueError("missing curls")
    for i, (t, d, n, v, e) in enumerate(strokes):
        a[:, 5, 0] += shaped(t, d, e["curl"])
        a[:, 5, 1] += v * pulse(t, 6)
        a[:, 5, 2] += ease((k - t + 1) / 8) / 6
    head = notes("clapperhead")
    if len(head) != 1:
        raise ValueError("expected one blow")
    a[:, 5, 3] = pulse(head[0][0], 13)
    for t, d, n, v, e in read(events, tracks, "bowedrim", ENTER, EXIT):
        a[:, 6, 0] += shaped(t, d, e["push"])
        a[:, 6, 1] += shaped(t, d, e["lift"])
    for t, n, v in notes("weight"):
        if t >= REVERSE:
            a[:, 6, 2] += ease((k - t + 1) / 16) / 8
            a[:, 6, 3] += pulse(t, 13) * v
    a[:, 7, 0] = ease((k - REVERSE + 1) / 34)
    a[:, 7, 1] = ease((k - 7860) / 60)
    a[:, 7, 3] = np.cumsum(a[:, 4, 2]) * 0.003
    return a.astype("f4")


def press(reel):
    _, bus = reel.bus(4)
    source = reel.root / "chirpers17-t4.yaml"
    if bus["plan"] != "c7f2f51baf33c2a6" or bus["source_sha256"] != digest(source):
        raise ValueError("expected the v38 mould")
    if (
        hashlib.sha256(
            json.dumps(bus["events"], sort_keys=True, separators=(",", ":")).encode()
        ).hexdigest()
        != EVENTS
    ):
        raise ValueError("different Foundry events")
    tracks = {x["name"]: x for x in json.loads(source.read_bytes())["tracks"]}
    a = tools(bus["events"], tracks)
    return [
        (s, a[k - ENTER] if ENTER <= k < EXIT else None)
        for k, s in enumerate(response(reel))
    ]


def camera(a):
    t, open_, bow, back = map(float, a[0])
    end = float(a[7, 1])
    wake = float(a[7, 0])
    p = float(a[6, 2])
    kick = float(a[3, 0])
    hit = float(a[5, 1])
    lift = float(a[6, 1])
    if not back:
        eye = np.array(
            [
                -0.96 * (1 - open_) + 0.36 * open_ - 0.32 * bow,
                0.47 * (1 - open_) - 0.24 * open_ + 0.23 * bow,
                1.59 + 1.6 * open_ - 0.81 * bow - 0.049 * kick - 0.061 * hit,
            ]
        )
        target = np.array(
            [
                -0.323 * (1 - open_) + 0.016 * sin(t),
                0.141 * (1 - open_) + 0.108 * bow + 0.021 * lift,
                0.16,
            ]
        )
        roll = -0.279 * (1 - open_) + 0.066 * open_ - 0.062 * bow
        lens = 1.31 + 0.125 * bow
    else:
        eye = np.array(
            [
                0.13 * wake - 0.67 * p + 0.083 * end,
                0.056 * sin(t * 3.21) + 0.37 * p,
                3.49 - 0.473 * wake - 1.19 * p - 0.33 * end - 0.063 * kick,
            ]
        )
        target = np.array([-0.19 * p, -0.063 + 0.171 * wake + 0.024 * end, -0.041])
        roll = 0.248 * p + 0.24 * end
        lens = 1.27 + 0.102 * p
    return eye, view(eye, target, roll), lens


class Wax(Filings):
    def __init__(self, ctx, w, h, ss):
        super().__init__(ctx, w, h, ss)

        def shader(f):
            return (HERE / f).read_text()

        def program(v, f):
            return ctx.program(vertex_shader=v, fragment_shader=shader(f))

        def texture(size):
            tx = ctx.texture(size, 4, dtype="f2")
            tx.repeat_x = tx.repeat_y = False
            return tx

        cuts = engrave()
        size = cuts.size
        stencil = ctx.texture(size, 4, cuts.tobytes())
        stencil.use(4)
        bake = program(SCREEN, "gesso.frag")
        bake["burin"] = 4
        bake["grainMap"] = 2
        self.die = texture(size)
        self.leaf = texture(size)
        tmp = ctx.framebuffer([self.die, self.leaf])
        tmp.use()
        ctx.vertex_array(bake, []).render(vertices=3)
        for tx in (self.die, self.leaf):
            tx.build_mipmaps(max_level=6)
        tmp.release()
        stencil.release()
        self.face = program(shader("orant.vert"), "orant.frag")
        self.lens = program(SCREEN, "funeral.frag")
        self.printing = ctx.vertex_array(self.lens, [])
        self.face["die"] = 4
        self.face["leaf"] = 5
        self.face["grainMap"] = 2
        self.face["sunMap"] = 6
        self.lens["grainMap"] = 2
        self.lens["imageMap"] = 0
        self.lens["previous"] = 1
        p, i = mesh(496, 310)
        self.relief = ctx.vertex_array(
            self.face, [(ctx.buffer(p.tobytes()), "2f", "tex")], ctx.buffer(i.tobytes())
        )
        self.sun = ctx.depth_texture((2048, 1536))
        self.sun.repeat_x = self.sun.repeat_y = False
        self.sun.compare_func = ""
        self.canopy = ctx.framebuffer(depth_attachment=self.sun)
        sz = (w * ss * 5 // 4, h * ss * 5 // 4)
        self.hdr = texture(sz)
        self.body = ctx.framebuffer([self.hdr], ctx.depth_renderbuffer(sz))
        self.last_die = -2

    def draw(self, k, state):
        base, a = state
        if a is None:
            return super().draw(k, base)
        eye, basis, lens = camera(a)
        turn = a[0, 3]
        lamp = np.array(
            [
                -0.79 + 1.52 * a[0, 1] - 0.331 * a[0, 2]
                if not turn
                else -1.46 + 0.961 * a[6, 2],
                0.714 + 0.34 * sin(a[0, 0]),
                0.429 + 0.112 * a[3, 0],
            ]
        )
        self.face["sun"].write(view(lamp, np.zeros(3), 0.0).T.tobytes())
        self.face["eye"].value = tuple(eye)
        self.face["basis"].write(basis.T.tobytes())
        self.face["lens"] = lens
        for s in (self.face, self.lens):
            s["score"].write(a[: s["score"].array_length].tobytes())
        ctx = self.ctx
        ctx.enable(gl.DEPTH_TEST)
        self.die.use(4)
        self.leaf.use(5)
        self.hdr.use(6)
        self.canopy.use()
        self.canopy.clear()
        self.face["depthOnly"] = True
        self.relief.render()
        self.body.use()
        self.body.clear()
        self.sun.use(6)
        self.face["depthOnly"] = False
        self.relief.render()
        ctx.disable(gl.DEPTH_TEST)
        self.hdr.build_mipmaps(max_level=7)
        self.hdr.use(0)
        self.views[k % 2].use()
        self.past[1 - k % 2].use(1)
        self.lens["reset"] = k == REVERSE or k != self.last_die + 1
        self.printing.render(vertices=3)
        self.last_die = k
        return self.views[k % 2].read(components=3, alignment=1)


PROGRAM = [(4, 58, 68, press, Wax)]
if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder", type=Path)
    p.add_argument("out", type=Path)
    p.add_argument("--width", type=int, default=1280)
    main(p.parse_args(), PROGRAM, "r04-inputs.json", dependencies=(), rate=14400)
