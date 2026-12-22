#!/usr/bin/env python3
"""The Last Machine, 10v36. The stretched wire returns as a crown around the passenger."""

import argparse
import hashlib
import json
from pathlib import Path

import moderngl as gl
import numpy as np
from aureole import Ore
from daily import view
from drawing import Mill, drive, ease, read
from machine import score
from print import SCREEN, digest
from studies import main

HERE = Path(__file__).parent
ENTRY = 2800
OUT = 3200
FIVE = (40, 41, 46, 47, 35)


def phase(events, tracks):
    k = np.arange(ENTRY, OUT)
    x = np.zeros((OUT - ENTRY, 10, 4))
    # time and camera; oscillator; drums; gates; five opposed ram pairs; release.
    x[:, 0, 0] = (k - ENTRY) / 60
    x[:, 0, 1] = ease((k - ENTRY) / 171)
    x[:, 0, 2] = ease((k - 2998) / 110)
    x[:, 0, 3] = ease((k - 3155) / 50)

    def pulse(i, d):
        return (k >= i) * np.exp(-np.maximum(k - i, 0.0) / d)

    def gate(name, lane):
        pairs = tracks[name]["auto"][lane]["points"]
        return np.interp(
            (k + 0.5) / 25, [float(t[:-1]) for t, v in pairs], [v for t, v in pairs]
        )

    def curve(i, d, s):
        samples = np.asarray(s.split(">"), float)
        return np.interp(k - i + 0.5, np.linspace(0, d, len(samples)), samples)

    x[:, 3, 0] = gate("mandrel", "flick")
    x[:, 3, 1] = gate("recoil", "flick")
    x[:, 3, 2] = gate("mandrel", "lean")
    rolling = []
    for name in ("mandrel", "recoil", "ripcord"):
        for i, d, n, v, e in read(events, tracks, name, ENTRY, OUT):
            env = (k >= i) * np.exp(-np.maximum(0, k - i - d) / 6)
            bend = curve(i, d, e["bend"])
            if name == "ripcord":
                x[:, 9, 0] = env * bend / -12
                continue
            if d > 70:
                rolling.append((i, n))
                x[:, 1, 0] += env * bend / 7
                x[:, 1, 1] += env * (
                    0.59 + 0.41 * curve(i, d, e["coil"]) if name == "recoil" else 1.0
                )
                x[:, 1, 2] += env * float(name == "recoil")
            else:
                x[:, 1, 3] += v * pulse(i, 7)
                if i >= 3000:
                    seat = {65: 1, 71: 3}[n]
                    x[:, 4 + seat, 2] += v * env * (0.23 + 0.77 * bend)
    if sorted(rolling) != [(2800, 65), (2900, 53), (3100, 53)]:
        raise ValueError("need the three unbroken bends")
    for j, name in enumerate(["shoe", "crack", "ratchet", "tine"]):
        for s, _, _, v in events[name]:
            i = round(s / 800)
            if ENTRY <= i < OUT:
                x[:, 2, j] += pulse(i, [6, 8, 4, 5][j]) * v / 127
    for s, _, _, v in events["throat"]:
        i = round(s / 800)
        if ENTRY <= i < OUT:
            x[:, 3, 3] += pulse(i, 10) * v / 127
    # First, the two negative strokes and the complementary three. Then
    # all five physically meet in a single bar. Strike on Axle's grid.
    a = [
        (round(s / 800), p)
        for s, _, p, _ in events["axle"]
        if 3000 <= round(s / 800) < 3100
    ]
    if len(a) != 5 or tuple(n for _, n in a) != FIVE:
        raise ValueError("expected Flick at the octave")
    # Axle is on-grid under the two holes in Mandrel. When Recoil
    # carries the bend it is Mandrel's three short notes which are heard.
    early = [
        round(s / 800) for s, *_ in events["axle"] if ENTRY <= round(s / 800) < 2900
    ]
    reply = [
        round(s / 800) for s, *_ in events["mandrel"] if 2900 <= round(s / 800) < 3000
    ]
    if len(early) != 5 or len(reply) != 3:
        raise ValueError("expected the two halves of the pick")
    for j, (i, _) in enumerate(a):
        t = early[j] if j in (1, 3) else reply[j // 2]
        if x[t - ENTRY, 3, 1 - j % 2] < 0.99:
            raise ValueError("strike outside the post-distortion cut")
        for onset in [t, i]:
            age = np.maximum(k - onset, 0)
            x[:, 4 + j, 0] += pulse(onset, 7)
            x[:, 4 + j, 1] += pulse(onset, 12) * (0.78 + 0.29 * np.sin(age * 0.52))
            x[:, 4 + j, 3] += ease((age + 1) / 8) * (k >= onset) * 0.5
    tub = [round(s / 800) for s, *_ in events["tubs"] if 3175 <= round(s / 800) < OUT]
    if len(tub) != 4:
        raise ValueError("missing roll")
    for i in tub:
        x[:, 9, 1] += pulse(i, 3.8)
        x[:, 9, 2] += ease((k - i + 1) / 5) * 0.25
    x[:, 9, 3] = np.cumsum(
        0.003 + 0.004 * x[:, 2, 2] + 0.011 * x[:, 2, 0] + 0.004 * x[:, 1, 0]
    )
    return x.astype("f4")


def conduct(reel):
    _, bus = reel.bus(10)
    path = reel.root / "chirpers17-t10.yaml"
    if bus["plan"] != "48ac7f92a5e31f41" or digest(path) != bus["source_sha256"]:
        raise ValueError("wrong Crown performance")
    packed = json.dumps(bus["events"], sort_keys=True, separators=(",", ":")).encode()
    if (
        hashlib.sha256(packed).hexdigest()
        != "957661c6040dbcf2444adf00b6c33e6defa8019e2bf769bc7d2fcc527429daa9"
    ):
        raise ValueError("wrong note events")
    tracks = {s["name"]: s for s in json.loads(path.read_bytes())["tracks"]}
    bench = drive(10, bus["events"], tracks)
    crown = phase(bus["events"], tracks)
    return [
        (
            (s, bench[k - 2400] if 2400 <= k < ENTRY else None),
            crown[k - ENTRY] if ENTRY <= k < OUT else None,
        )
        for k, s in enumerate(score(reel))
    ]


def shot(row):
    _t, evade, push, rush = map(float, row[0])
    release = float(row[9, 2])
    kick = float(row[2, 0])
    eye = np.array(
        [
            5.12 * (1 - evade) - 0.91 * push + 0.97 * rush,
            1.27 - 2.52 * evade + 1.41 * push - 0.17 * rush,
            6.73
            + 2.31 * evade
            - 2.71 * push
            - 3.44 * rush
            - 0.36 * release
            - 0.09 * kick,
        ]
    )
    aim = np.array([-0.48 * (1 - evade), -0.09 - 0.28 * (1 - evade) + 0.07 * push, 0.0])
    roll = -0.37 * (1 - evade) + 0.075 * push + 0.59 * rush + 0.118 * release
    return (
        eye,
        view(eye, aim, roll),
        0.923 - 0.046 * (1 - evade) + 0.164 * push - 0.158 * rush,
    )


class Reliquary(Mill):
    def __init__(self, ctx, w, h, ss):
        super().__init__(ctx, w, h, ss)

        def shader(path):
            return (HERE / path).read_text()

        def pair(v, f):
            return ctx.program(vertex_shader=v, fragment_shader=shader(f))

        self.alloy = pair(shader("aureole.vert"), "aureole.frag")
        self.fog = pair(SCREEN, "vespers.frag")
        self.ash = pair(shader("cinder.vert"), "cinder.frag")
        self.optic = pair(SCREEN, "nimbus.frag")
        self.chapel = ctx.vertex_array(self.fog, [])
        self.wind = ctx.vertex_array(self.ash, [])
        self.finish = ctx.vertex_array(self.optic, [])
        points, idx = Ore().assemble()
        print(
            len(points), "vertices", len(idx) // 3, "triangles on the crown", flush=True
        )
        self.wheel = ctx.vertex_array(
            self.alloy,
            [(ctx.buffer(points.tobytes()), "3f 3f 3f", "at", "normal", "tag")],
            ctx.buffer(idx.tobytes()),
        )
        self.cut = ctx.depth_texture((2048, 2048))
        self.cut.compare_func = ""
        self.cut.repeat_x = self.cut.repeat_y = False
        self.shade = ctx.framebuffer(depth_attachment=self.cut)
        size = (w * ss * 5 // 4, h * ss * 5 // 4)
        self.emulsion = ctx.texture(size, 4, dtype="f2")
        self.emulsion.repeat_x = self.emulsion.repeat_y = False
        self.cast = ctx.framebuffer([self.emulsion], ctx.depth_renderbuffer(size))
        for p in (self.alloy, self.fog, self.optic, self.ash):
            for name, unit in [
                ("shadow", 5),
                ("grain", 6),
                ("plate", 4),
                ("history", 7),
            ]:
                if name in p:
                    p[name] = unit
        self.last_ring = -2

    def draw(self, k, record):
        base, row = record
        if row is None:
            return super().draw(k, base)
        ctx = self.ctx
        eye, basis, lens = shot(row)
        source = np.array([-2.97 + 1.04 * np.sin(row[0, 0]), 4.27, 2.68])
        for p in (self.alloy, self.fog, self.ash, self.optic):
            p["cue"].write(row[: p["cue"].array_length].tobytes())
            if "basis" in p:
                p["basis"].write(basis.T.tobytes())
            if "eye" in p:
                p["eye"].value = tuple(eye)
            if "lens" in p:
                p["lens"] = lens
        self.alloy["sun"].write(view(source, np.zeros(3), 0.0).T.tobytes())
        self.grain.use(6)
        self.hdr.use(5)
        self.shade.use()
        self.shade.clear()
        ctx.enable(gl.DEPTH_TEST)
        self.alloy["depthOnly"] = True
        self.wheel.render()
        self.alloy["depthOnly"] = False
        self.cut.use(5)
        self.cast.use()
        self.cast.clear()
        ctx.disable(gl.DEPTH_TEST)
        self.chapel.render(vertices=3)
        ctx.enable(gl.DEPTH_TEST)
        self.wheel.render()
        ctx.enable(gl.BLEND)
        ctx.blend_func = gl.ONE, gl.ONE
        self.cast.depth_mask = False
        self.wind.render(gl.TRIANGLE_STRIP, vertices=4, instances=4608)
        self.cast.depth_mask = True
        ctx.disable(gl.BLEND | gl.DEPTH_TEST)
        self.emulsion.build_mipmaps(max_level=7)
        self.emulsion.use(4)
        self.prints[1 - k % 2].use(7)
        self.views[k % 2].use()
        self.optic["fresh"] = self.last_ring != k - 1
        self.finish.render(vertices=3)
        self.last_ring = k
        return self.views[k % 2].read(components=3, alignment=1)


PROGRAM = [(10, 24, 34, conduct, Reliquary)]
if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder", type=Path)
    p.add_argument("out", type=Path)
    p.add_argument("--width", type=int, default=1280)
    main(p.parse_args(), PROGRAM, "diadem-3d2858e22-inputs.json", rate=14400)
