#!/usr/bin/env python3
"""Dead Man's Switch. An actinic print leaves the specimen on the plate."""

import argparse
import hashlib
import json
from math import sin
from pathlib import Path

import moderngl as gl
import numpy as np
from bombyx import lace, specimen, wings
from daily import view
from drawing import ease, read
from print import SCREEN, digest
from silverprint import Silver, performance
from studies import main

HERE = Path(__file__).parent
LOCK, SHEAR, TRILL, LAND = 9600, 9969, 10310, 10338
EVENTS = "1cb48d4bf6093068732a7680cc2abdb8cf9ab3ab576476ade31c275e91ee0fda"


def impulses(events, tracks):
    k = np.arange(LOCK, LAND)
    a = np.zeros((len(k), 8, 4))

    def hit(t, d):
        return (k >= t) * np.exp(-np.maximum(0, k - t) / d)

    def shape(t, d, s):
        v = np.array(s.split(">"), float)
        return (
            np.interp(k - t + 0.5, np.linspace(0, d, len(v)), v)
            * (k >= t)
            * np.exp(-np.maximum(k - t - d, 0) / 3.1)
        )

    def notes(name):
        return [
            (round(s / 800), n, v / 127)
            for s, _, n, v in events[name]
            if LOCK <= round(s / 800) < LAND
        ]

    a[:, 0, 0] = (k - LOCK) / 60
    a[:, 0, 1] = ease((k - LOCK) / 361)
    a[:, 0, 2] = ease((k - SHEAR) / 316)
    a[:, 0, 3] = ease((k - TRILL + 1) / 28)
    wind = notes("windlass")
    couple = notes("coupler")
    if len(wind) != 16 or [x[:2] for x in wind] != [x[:2] for x in couple]:
        raise ValueError("unpaired winding")
    for j, (t, d, n, v, e) in enumerate(read(events, tracks, "coupler", LOCK, LAND)):
        a[:, 1, j % 2] += v * hit(t, 7.8)
        a[:, 1, 2] += shape(t, d, e["rakefall"])
        a[:, 1, 3] += ease((k - t + 1) / 12) / 16
    for j, name in enumerate(("swarf", "recoilSaw")):
        for t, d, n, v, e in read(events, tracks, name, LOCK, LAND):
            a[:, 2, j] += shape(t, d, e["burr"])
            a[:, 2, j + 2] += shape(t, d, e["rakefall"])
    for j, name in enumerate(("shearL", "shearR", "deadrise", "strut")):
        for t, n, v in notes(name):
            a[:, 3, j] = np.maximum(a[:, 3, j], v * hit(t, 4.2 + j * 0.56))
    arcs = notes("arc")
    if [n for t, n, v in arcs] != [57, 56, 52, 47, 45, 42]:
        raise ValueError("wrong two arcs")
    for j, (t, n, v) in enumerate(arcs):
        a[:, 4, j // 3] += hit(t, 6.3)
        a[:, 4, 2] += ease((k - t + 1) / 14) / 6
        a[:, 4, 3] += hit(t, 11) * (n - 49) / 8
    for j, name in enumerate(("freight", "kick", "snare", "hookline")):
        for t, n, v in notes(name):
            a[:, 5, j] += v * hit(t, 7.5 if j == 3 else 4.9)
    high = [(t, n) for t, n, v in notes("hookline") if t >= TRILL]
    if high != [(TRILL, 81), (10321, 80), (10327, 76)]:
        raise ValueError("lost the high answer")
    for t, n in high:
        a[:, 6, 0] += ease((k - t + 1) / 7) * (83 - n) / 12
        a[:, 6, 1] += hit(t, 4.1)
    a[:, 6, 2] = ease((k - SHEAR + 26) / 89)
    a[:, 6, 3] = ease((k - 10246) / 41)
    a[:, 7, 0] = np.cumsum(0.021 + 0.043 * a[:, 3, 2] + 0.156 * a[:, 4, :2].sum(1))
    a[:, 7, 1] = np.cumsum(0.009 + 0.122 * a[:, 5, 0] + 0.067 * a[:, 2, 0])
    a[:, 7, 2] = ease((k - 10087) / 38) * (1 - ease((k - 10145) / 16))
    a[:, 7, 3] = ease((k - 9773) / 32) * (1 - ease((k - 9937) / 32))
    return a.astype("f4")


def pin(reel):
    _, b = reel.bus(2)
    p = reel.root / "chirpers17-t2.yaml"
    if b["plan"] != "916f2d1b1a5c8480" or digest(p) != b["source_sha256"]:
        raise ValueError("wrong emulsion")
    if (
        hashlib.sha256(
            json.dumps(b["events"], sort_keys=True, separators=(",", ":")).encode()
        ).hexdigest()
        != EVENTS
    ):
        raise ValueError("different Switch events")
    tracks = {t["name"]: t for t in json.loads(p.read_bytes())["tracks"]}
    a = impulses(b["events"], tracks)
    return [
        (s, a[k - LOCK] if LOCK <= k < LAND else None)
        for k, s in enumerate(performance(reel))
    ]


def lens(k, a):
    t, w, s, l = map(float, a[0])
    r = float(a[1, 2])
    kick = float(a[5, 1])
    lift = float(a[6, 0])
    q = float(a[6, 3])
    if k < SHEAR:
        return (
            2.21 + 3.26 * w - 0.064 * kick,
            -0.57 * (1 - w) + 0.056 * sin(t),
            0.231 * (1 - w) - 0.104 * w,
            -0.267 * (1 - w) + 0.108 * w + 0.009 * r,
        ), (0.63 * (1 - w) - 0.086 * w, 0.31 * (1 - w) + 0.015 * r)
    if k < 10154:
        return (
            3.12 + 0.87 * s - 0.056 * kick,
            0.108 + 0.32 * s,
            -0.03,
            0.156 - 0.41 * s,
        ), (-0.397 + 0.51 * s, -0.26 + 0.28 * s)
    return (
        4.91 - 0.52 * s + 0.82 * q - 0.48 * l,
        0.064 * (1 - s) + 0.074 * l,
        -0.066 + 0.148 * lift,
        0.189 * (1 - s) - 0.043 * l,
    ), (0.27 * (1 - s), 0.02 + 0.26 * l)


class Carbon(Silver):
    def __init__(self, ctx, w, h, ss):
        super().__init__(ctx, w, h, ss)

        def src(f):
            return (HERE / f).read_text()

        def pair(v, f, mesh, layout, attrs):
            p = ctx.program(
                vertex_shader=src(v).replace("// pose", src("imago.glsl")),
                fragment_shader=src(f),
            )
            a, i = mesh()
            vao = ctx.vertex_array(
                p,
                [(ctx.buffer(a.tobytes()), layout, *attrs)],
                index_buffer=ctx.buffer(i.tobytes()),
            )
            return p, vao

        self.sails = pair(
            "silk.vert", "silk.frag", wings, "3f 2f 2f", ("point", "coord", "side")
        )
        self.frame = pair(
            "seta.vert", "seta.frag", specimen, "3f 3f 3f", ("point", "normal", "tag")
        )
        atlas = lace()
        self.engraved = ctx.texture(atlas.size, 4, atlas.tobytes())
        self.engraved.build_mipmaps()
        self.engraved.repeat_x = self.engraved.repeat_y = False
        self.sails[0]["atlas"] = 5
        self.pollen = ctx.program(
            vertex_shader=src("pollen.vert").replace("// pose", src("imago.glsl")),
            fragment_shader=src("pollen.frag"),
        )
        self.flakes = ctx.vertex_array(self.pollen, [])
        self.leads = ctx.program(
            vertex_shader=src("fusewire.vert").replace("// pose", src("imago.glsl")),
            fragment_shader=src("fusewire.frag"),
        )
        self.conductors = ctx.vertex_array(self.leads, [])
        self.baths = []
        for i in range(2):
            tex = ctx.texture((w * 3 // 2, h * 3 // 2), 4, dtype="f2")
            tex.repeat_x = tex.repeat_y = False
            self.baths.append((tex, ctx.framebuffer([tex])))
        self.bath = ctx.program(vertex_shader=SCREEN, fragment_shader=src("fixer.frag"))
        self.screen = ctx.vertex_array(self.bath, [])
        for i, name in [
            (0, "hand"),
            (1, "history"),
            (2, "grain"),
            (6, "body"),
            (7, "shade"),
        ]:
            self.bath[name] = i
        self.previous = -2

    def draw(self, k, state):
        s, a = state
        if a is None:
            self.chart.use(2)
            return super().draw(k, s)
        ctx = self.ctx
        crop, tilt = lens(k, a)
        t = float(a[0, 0])
        # Keep the articulated hand and the live relay behind the specimen.
        axis = view(
            np.array([-0.28 + 0.46 * sin(0.51 * t), 0.19 * sin(0.45 * t), 1]),
            np.zeros(3),
            -0.26 + 0.033 * t,
        )
        aim = (5.94 + 0.34 * sin(t), 2.69 + 0.163 * sin(t * 2), 0.0)
        width = crop[0] * 2.87
        lines = self.volumes(s)
        self.lines.write(lines.tobytes())
        self.p["axis"].write(axis.T.tobytes())
        self.p["center"] = aim
        self.p["width"] = width
        self.target.use()
        self.target.clear()
        ctx.enable(gl.BLEND)
        ctx.blend_func = (gl.ONE, gl.ONE)
        self.field.render(mode=gl.TRIANGLE_STRIP, vertices=4, instances=len(lines))
        self.develop(s, axis, aim, width)
        self.dose.build_mipmaps(max_level=5)
        self.dose.use(0)
        self.engraved.use(5)
        self.chart.use(2)
        for i, (tex, fbo) in enumerate(self.baths):
            fbo.use()
            fbo.clear()
            for p, g in [
                self.sails,
                self.frame,
                (self.pollen, self.flakes),
                (self.leads, self.conductors),
            ]:
                if i and p in (self.pollen, self.leads):
                    continue
                score = p["music"]
                score.write(a[: score.array_length].tobytes())
                p["crop"] = crop
                p["tilt"] = tilt
                p["negative"] = float(i)
                if p is self.pollen:
                    g.render(mode=gl.TRIANGLE_STRIP, vertices=4, instances=6700)
                elif p is self.leads:
                    g.render(mode=gl.TRIANGLE_STRIP, vertices=640, instances=30)
                else:
                    g.render()
            tex.build_mipmaps(max_level=6)
            tex.use(6 + i)
        ctx.disable(gl.BLEND)
        self.prints[k % 2].use()
        self.hist[1 - k % 2].use(1)
        self.bath["music"].write(a.tobytes())
        self.bath["reset"] = k != self.previous + 1 or k in (SHEAR, 10154)
        self.screen.render(vertices=3)
        self.previous = k
        return self.prints[k % 2].read(components=3, alignment=1)


PROGRAM = [(2, 102, 114, pin, Carbon)]
if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder", type=Path)
    p.add_argument("out", type=Path)
    p.add_argument("--width", type=int, default=1280)
    main(p.parse_args(), PROGRAM, "r04-inputs.json", dependencies=(), rate=14400)
