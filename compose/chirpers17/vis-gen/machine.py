#!/usr/bin/env python3
"""The Last Machine. The skyline takes its orders from underneath the road."""

from math import pi, sin
from pathlib import Path
from tempfile import TemporaryDirectory

import moderngl as gl
import numpy as np
from daily import options, render, signals, view
from exchange import performance
from filament import winding
from print import SCREEN
from pylons import Capital, casting, ease

HERE = Path(__file__).parent
# Camera: eye XYZ, aim XYZ, focal, roll in degrees, dolly distance, lateral movement, emulsion.
SHOTS = [
    (4, 0, 1.3, 10, 0, 1.0, -16, 1.84, 0, 7.0, 0.0, 0),
    (6, 1.9, 0.54, 10, 0, 2.3, -9, 2.17, -4, 5, -2, 0),
    (8, -1, 2, 4, 6, 2, -2, 1.64, 8, 3.6, 0, 0),
    (10, 0.5, -2, 5, -5, -2, -6, 2.21, -17, 5.0, 1.0, 0),
    (12, 0, 8, 6, 0, 0, -11, 2.41, 2, 4.7, 3, 0),
    (14, 1.2, 2, -8, 5, 4, -15, 3.27, 11, 2, 0.7, 0),
    (16, 0, 1.81, 10, 0, 1.0, -18, 2.1, 0, 11, 0, 0),
    (19, 2, -1.8, 3, 0, 0.3, -12, 1.73, -7, 1, 1, 0),
    (20, 3, 0.82, 8, 6, 3, 2, 2.26, -3, 3, 1, 1),
    (22, -1.3, 1.11, 6, -6, 1.0, 1, 2.0, 12, 2, 0, 1),
    (24, 1.0, -5, 6, 0, 0, -14, 2.31, 1, 8, -4, 1),
    (26, 0, 0.61, -8, 0, 0.3, -13, 2.26, 0, 3.0, 0, 1),
    (28, 0, 0, 7, 0, 0, -16, 2.16, 0, 6, 0, 2),
    (32, -3.0, 5.0, -4, 2, 4, -16, 2.61, 16, 4.0, 3, 2),
    (34, 2.0, -2.0, -6, -3, 0, -16, 1.63, -33, 7.0, -1, 2),
    (36, 0.0, 4.0, 10, 0, 1.0, -14, 2.66, 0, 6, 0, 2),
    (38, 1.0, 1.0, -2, 0.0, 0.0, -17, 1.81, -3, 7.0, -1, 2),
    (40, -0.91, 1.17, 5, 0, 0.91, -5, 3.77, -2, 1, 1, 3),
    (42, 0.42, -0.97, 4, 0, -0.61, -4, 3.49, 0, 3, -1, 3),
    (44, 0.2, 0.87, 3, 0, 0.66, -6, 4.43, 0, 2, -0.4, 3),
    (46, 0, 0.68, 6, 0, 0.73, -12, 2.18, 0, -5, 0, 3),
    (48, 0, -2.2, 10, 0, -1.0, -16, 1.62, 180, 11, 0, 0),
    (50, -1, -3.0, 1, -5, -3.0, -5, 1.39, 156, 2, 2, 0),
    (52, 2, -7.0, 4, 0, 1.0, -11, 2.0, 189, 4.0, -3.0, 0),
    (54, 0, -3.0, 6, 0, 0, -18, 2.61, 180, 8, 0, 0),
    (58, -3.0, -0.91, -6, -4.0, -3.0, -15, 2.36, 142, 4, 1, 0),
    (60, -1.0, -0.85, 8, 6, 0, -5, 2.66, -8, 4, -1, 1),
    (62, 1.0, 5.0, 1, -4, 3, -4, 1.89, 6, 3, -1, 1),
    (64, 0, 1, 3, 0, 0, -16, 1.51, 0, 10, 0, 1),
    (66, 0.0, 0.4, -8, 0, 0.3, -14, 2.79, 8, 3, 0, 1),
    (68, 1.9, 1.0, 10, 6, 0, -7, 2.29, 14, 8, -1, 0),
    (70, 0, 8, 5, 0, 0, -8, 1.76, 0, 8, 1, 0),
    (72, 1, 1.0, -7, 0, 0, -16, 1.97, 0, -4, 0, 0),
    (74, -1.9, 2.0, 3, -5, 2, -8, 1.84, -9, 6, 2, 0),
    (76, 0.0, 1.42, 10, 0, 0, -16, 1.8, 0, 8, 0, 0),
    (80, 0.0, 0.28, 3, 0, 0.3, -8, 2.78, 0, 1.71, 0.83, 3),
    (82, -2.0, 1.0, 0.6, 0, 0.3, -8, 3.7, 0, 1.0, 0.4, 3),
    (84, 0, -0.3, 1, 0, -0.5, -8, 2.41, 0, 2.0, 0, 3),
    (86, 1.7, -1.0, 0, 0, 0.81, -8, 2.79, 0, 1.0, -1, 3),
    (88, 0.0, -2.0, 9, 0.0, 1.1, -16, 2.13, 0, 9, 0, 2),
    (92, -3, -1.0, 1, -4, -3, -12, 2.11, 12, 3.0, 1.0, 2),
    (94, 1.0, 3.0, 1, 6.0, 5.0, -8, 1.8, 15, 2, -1, 2),
    (96, 0.0, -1.0, 11, 0, 0, -16, 2.11, 0, 6, 0, 2),
    (100, 2.0, -7.0, -2, 1.0, 1.0, -16, 2.68, 7, 3, -2, 2),
    (102, 0, 0, -7, 0, 0, -17, 1.76, 0, 3, 0, 2),
    (104, 0.0, 1.0, 7, 0, 1.0, -16, 2.0, 0, -6, 0, 1),
    (108, 2.0, -3.0, 1, -2, 1.0, -16, 2.33, -7, 7, 1, 1),
    (110, 0.0, 0.88, 5, 0, 5.0, -14, 2.39, 3, 4, -3, 1),
    (112, 2.0, -2.0, 7, 0.0, 0, -16, 2.11, 5, 11, -2, 0),
    (114, -1.0, -3.0, 0, -3, -3.0, -11, 1.57, -8, 4.0, 3, 0),
    (116, 1.0, -2.0, -5, 1.0, 0, -15, 1.99, 0, 4, 0, 0),
    (118, 0.0, 1.0, 6, 0.0, 0, -16, 2.3, 0, 9, 0, 0),
    (120, 2.0, 2.0, 1, 4.0, 2.0, -16, 2.45, -16, 8, -1.0, 1),
    (122, 0.0, 1.0, -7, 0, 0, -15, 1.68, 17, -3, 0, 1),
    (124, 0.0, 0.0, 5, 0, 0, -16, 2.16, 0, 5, 0, 4),
    (126, -2.0, -2.0, -6, 3.0, -2.0, -15, 2.79, -9, 3, 1, 4),
    (128, 0, 0.0, -4, 0, 0.0, -16, 1.61, 0, 5, 0, 4),
    (130, 0, 0.0, -7, 0, 0.0, -16, 2.32, 0, 4, 0, 4),
]


def score(reel):
    root, m = reel.bus(10)
    if m["samples"] != 10560000 or m["seed"] != 0:
        raise ValueError("expected Last Machine at 144 bpm")
    x = signals(root, m)

    def part(names, field="pulse"):
        return np.maximum.reduce(
            [x["track." + key + "." + field] for key in names.split()]
        )

    def spring(names, hz, decay):
        t = np.arange(130) / 60
        return np.tanh(
            np.convolve(
                part(names, "hit"), np.sin(2 * pi * hz * t) * np.exp(-t / decay)
            )[: m["frames"]]
        )

    k = np.arange(m["frames"])
    bar = k / 100
    power = part("axle rotor")
    shoe = part("shoe boot")
    crack = part("crack wall")
    spin = (
        0.011
        + 0.041 * power
        + 0.029 * shoe
        + 0.036 * part("spring")
        + 0.047 * part("sprag")
    )
    spin *= 1.0 - 0.93 * ease(41.0, 45.0, bar) + 0.93 * ease(47.0, 48.0, bar)
    spin *= 1.0 - 0.87 * ease(79.0, 81.0, bar) + 0.87 * ease(87.0, 88.0, bar)
    spin *= 1.0 - ease(128.0, 131.0, bar)
    s = np.column_stack(
        [
            bar,
            np.cumsum(spin),
            spring("shoe ram", 3.4, 0.28),
            spring("crack slap", 6.8, 0.148),
            part("viceL jawL"),
            part("viceR jawR"),
            shoe,
            crack,
            part("spring jumper"),
            part("ram"),
            part("knife"),
            part("halo choir"),
            part("relay morse"),
            part("nerve field"),
            part("ratchet"),
            part("clapper tine"),
            *[x["audio." + key] for key in ("sub", "body", "bite", "air")],
        ]
    )
    future = np.minimum(
        k
        + np.rint(12.5 * ease(38.0, 43.0, bar) + 12.5 * ease(79.0, 88.0, bar)).astype(
            int
        ),
        len(k) - 1,
    )
    reverse = s[future][:, [2, 4, 5, 6, 7, 12, 11, 15]]
    bridge = np.zeros((len(k), 12), "f4")
    with TemporaryDirectory() as tmp:
        bridge[:400] = np.asarray(
            list(performance(reel, Path(tmp) / "splice.wav"))[400:]
        ).reshape(400, 12)
    stroke = part("viceL", "hit")
    # Quantise on the picture grid, not floor(sample/800). The first closing
    # stroke is fractionally ahead of the downbeat on the seed-zero bus.
    detents = np.rint(np.array([e[0] for e in m["events"]["viceL"]]) / 800).astype(int)
    stops = np.searchsorted(detents[detents >= 12800], k, side="right")
    # Pinion is absent before v29. Carry pitch and time since each attack,
    # even after gate-off, so the upper skyline can shed the corresponding ribs.
    pinion = np.zeros((len(k), 3))
    for onset, _, key, velocity in m["events"].get("pinion", []):
        j = round(onset / 800)
        age = np.arange(min(len(k) - j, 81)) / 60.0
        pinion[j : j + len(age), :] = np.column_stack(
            (
                age,
                np.full(len(age), (key - 35) / 29.0),
                (velocity / 127.0) * np.exp(-age * 3.4),
            )
        )
    states = np.column_stack(
        (s, reverse, bridge, stops, stroke, pinion, part("brass"))
    ).astype("f4")
    return winding(reel.root, m, states)


def camera(row):
    t, drive, kick, shake = row[:4].tolist()
    j = max(i for i, r in enumerate(SHOTS) if r[0] <= t)
    start, x, y, z, ax, ay, az, lens, roll, dolly, pan, gel = SHOTS[j]
    end = SHOTS[j + 1][0] if j + 1 < len(SHOTS) else 132
    u = (t - start) / (end - start)
    v = u - 0.5
    if start == 46:
        roll += 180.0 * u * u * (3.0 - 2 * u)
    if start == 58:
        roll *= 1.0 - u * u
    if start in (28, 96, 104):
        y = 1.63
        ay = 0.77
    if start == 34:
        y = -3.12
        ay = -1.03
        dolly = 2.7
    if start == 66:
        y = 1.01
    if start == 42:
        x = -2.46
        y = -0.97
        z = 1.86
        ax = -1.61
        ay = -0.22
        az = -3.9
        pan = -0.34
        dolly = 0.71
        lens = 3.1
    if start in (40, 44):
        z += 1.6
        ay = 0.81
    if start == 84:
        y = -1.24
        ay = -0.89
    if start == 86:
        x = 1.91
        y = -1.09
        ay = -0.97
    if start >= 124:
        y = 0.93 * sin(pi * u)
        ax *= 0.51
    eye = np.array(
        [x + pan * v + 0.041 * shake, y + 0.097 * kick, z - dolly * v - 0.24 * row[6]]
    )
    if start < 124:
        eye[0] = np.clip(eye[0], -2.62, 2.62)
    aim = np.array([ax + 0.15 * sin(drive * 0.43), ay + 0.091 * shake, az])
    if start >= 128:
        # Stop-motion push: one detent per closing stroke. Hold between strokes.
        eye[:] = [
            0.23 * sin(row[40] * 3.71),
            0.17 * sin(row[40] * 1.73),
            -3.1 - 0.796 * row[40],
        ]
        aim[:] = [0.0, 0.0, -16.0]
        lens = 1.72
        roll = -1.39 * row[40]
    basis = view(eye, aim, roll * pi / 180 + 0.008 * shake)
    return eye, basis, (lens * (1.0 + 0.021 * kick), gel, u, start)


class Station:
    capacity = 6000
    viewpoint = staticmethod(camera)

    def material(self):
        return (HERE / "station.frag").read_text()

    def __init__(self, ctx, w, h, ss):
        self.ctx = ctx
        self.layout = Capital()
        self.last = -2
        self.handoff = ctx.program(
            vertex_shader=SCREEN, fragment_shader=(HERE / "teeth.frag").read_text()
        )
        self.bridge = ctx.vertex_array(self.handoff, [])
        self.gate = ctx.simple_framebuffer((w, h), components=3)
        self.build = ctx.program(
            vertex_shader=(HERE / "station.vert").read_text(),
            fragment_shader=self.material(),
        )
        points, tri = casting()
        self.matrices = ctx.buffer(reserve=48 * self.capacity)
        self.field = ctx.vertex_array(
            self.build,
            [
                (ctx.buffer(points.tobytes()), "3f 3f", "corner", "normal"),
                (
                    self.matrices,
                    "3f 3f 3f 3f /i",
                    "origin",
                    "dimensions",
                    "rotor",
                    "info",
                ),
            ],
            ctx.buffer(tri.tobytes()),
            index_element_size=2,
        )
        self.raw = ctx.texture((w * ss, h * ss), 4, dtype="f2")
        self.raw.repeat_x = self.raw.repeat_y = False
        self.frame = ctx.framebuffer(
            [self.raw], depth_attachment=ctx.depth_renderbuffer((w * ss, h * ss))
        )
        self.film = ctx.program(
            vertex_shader=SCREEN, fragment_shader=(HERE / "abyss.frag").read_text()
        )
        self.lens = ctx.vertex_array(self.film, [])
        self.noise = ctx.texture(
            (512, 512),
            1,
            np.random.default_rng(10132)
            .integers(0, 256, (512, 512), dtype="u1")
            .tobytes(),
        )
        self.noise.use(3)
        self.film["chart"] = 3
        self.film["history"] = 2
        self.build["chart"] = 3
        self.build["shadow"] = 1
        self.map = ctx.depth_texture((1536, 1536))
        self.map.repeat_x = self.map.repeat_y = False
        self.map.compare_func = ""
        self.sun = ctx.framebuffer(depth_attachment=self.map)
        self.prev = [ctx.texture((w, h), 4, dtype="f2") for _ in range(2)]
        self.prints = [ctx.framebuffer([v]) for v in self.prev]

    def draw(self, k, s):
        if k < 400:
            self.gate.use()
            for key, v in zip(
                ("score", "kit", "audio"), s[28:40].reshape(3, 4), strict=True
            ):
                self.handoff[key].value = tuple(v)
            self.bridge.render(vertices=3)
            return self.gate.read(components=3, alignment=1)
        eye, axis, cue = self.viewpoint(s)
        blocks = self.layout.make(s)
        self.matrices.write(blocks.tobytes())
        for p in (self.build, self.film):
            for i, key in enumerate(
                ["clock", "hits", "load", "call", "band", "answer", "delay"]
            ):
                if key in p:
                    p[key].value = tuple(s[4 * i : 4 * i + 4])
            p["cue"].value = cue
            if "eye" in p:
                p["eye"].value = tuple(eye)
            if "basis" in p:
                p["basis"].write(axis.T.tobytes())
        self.ctx.enable(gl.DEPTH_TEST)
        sun = view(
            np.array(
                [
                    0.29 + 0.39 * sin(s[1] * 0.23),
                    0.43 - 0.86 * ease(40.0, 48.0, s[0]),
                    -1.0,
                ]
            ),
            np.zeros(3),
            0.0,
        )
        self.build["sun"].write(sun.T.tobytes())
        self.build["wire"].value = (
            tuple(s[[46, 47, 49, 50]]) if len(s) > 46 else (0.0,) * 4
        )
        self.build["depthOnly"] = True
        self.raw.use(1)
        self.sun.use()
        self.sun.clear()
        self.field.render(instances=len(blocks))
        self.build["depthOnly"] = False
        self.map.use(1)
        self.frame.use()
        self.frame.clear(0.0, 0.0, 0.0, 0.0)
        self.field.render(instances=len(blocks))
        self.ctx.disable(gl.DEPTH_TEST)
        self.raw.build_mipmaps(max_level=6)
        self.raw.use(0)
        self.prev[1 - k % 2].use(2)
        self.prints[k % 2].use()
        self.film["reset"] = k != self.last + 1
        self.lens.render(vertices=3)
        self.last = k
        return self.prints[k % 2].read(components=3, alignment=1)


if __name__ == "__main__":
    render(options(__doc__, 132), 10, score, Station, lead=9)
