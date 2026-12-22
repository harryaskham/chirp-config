#!/usr/bin/env python3
"""No Air. On the inside of the lock, the glass remembers the next hand."""

import argparse
import hashlib
import json
from math import sin
from pathlib import Path

import moderngl as gl
import numpy as np
from bearing import Ruby, movements
from daily import view
from frostwork import faults, fern
from print import SCREEN
from studies import main

HERE = Path(__file__).parent
GONG, CHIME, DRUM, STAB, CHAIN = 5268, 5620, 5971, 6234, 6322
EVENTS = "ad64710d879cd637560906b22f827de93f85f70ea3c32b59f9b4b374d055bf84"


def ease(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


def passage(events):
    return {
        key: [e for e in events[key] if GONG <= round(e[0] / 800) < CHAIN]
        for key in (
            "intake",
            "wire",
            "glass",
            "clean",
            "clutch",
            "toms",
            "kick",
            "swarf",
            "gong",
        )
    }


def cues(section):
    k = np.arange(GONG, CHAIN)
    out = np.zeros((len(k), 24))

    def notes(name):
        for s, e, p, v in section[name]:
            yield round(s / 800), (e - s) / 800, p, v / 127

    def ring(i, decay):
        return (k >= i) * np.exp(-np.maximum(0, k - i) / decay)

    if [n for _, _, n, _ in notes("wire")] != [60, 63, 56, 55] or [
        i for i, *_ in notes("kick")
    ] != [6234, 6240]:
        raise ValueError("need four wire notes, then two false starts")
    out[:, 0] = k - GONG
    for i, d, n, v in notes("glass"):
        out[:, 1] += v * ring(i, 7)
        out[k >= i, 2] = (n - 60) / 17
    for i, d, n, v in notes("clean"):
        out[:, 3] += v * ring(i, 6)
    for i, d, n, v in notes("intake"):
        out[:, 4] += (
            v * ease((k - i + 1) / 9) * np.exp(-np.maximum(k - i - d * 0.5, 0) / 52)
        )
        out[:, 5] += v * ring(i, 12) * np.sin((k - i) * 0.26)
    for j, (i, d, n, v) in enumerate(notes("wire")):
        out[:, 6] += ease((k - i + 1) / 17) * 0.25
        out[:, 7] += v * ring(i, 33)
        out[:, 16 + j] = ease((k - i + 1) / 21)
    for i, d, n, v in notes("clutch"):
        out[:, 8] += v * ring(i, 5)
    for i, d, n, v in notes("swarf"):
        out[:, 9] += ease((k - i + 1) / 24) / 3
    for i, d, n, v in notes("toms"):
        out[:, 10 + (n == 50)] += v * ring(i, 7)
        out[:, 20] += v * ring(i, 12) * np.sin(0.39 * (k - i)) * (1 if n == 41 else -1)
    for j, (i, d, n, v) in enumerate(notes("kick")):
        out[:, 12 + j] = v * ring(i, 3.5)
        out[:, 21] += v * ring(i, 8) * np.sin(0.61 * (k - i))
    out[:, 14] = ease((k - STAB + 1) / 11)
    out[:, 15] = ease((k - 6256) / 43)
    out[:, 22] = ring(GONG, 56)
    out[:, 23] = ease((k - (CHAIN - 22)) / 13)
    return out.astype("f4")


def actions(reel):
    _, bus = reel.bus(8)
    events = bus["events"]
    seal = hashlib.sha256(
        json.dumps(events, sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest()
    if seal != EVENTS:
        raise ValueError("unverified frost performance")
    section = passage(events)
    score = cues(section)
    return [
        (s, (score[i - GONG], section) if GONG <= i < CHAIN else None)
        for i, s in enumerate(movements(reel))
    ]


def track(row):
    f = row[0]
    t = f / 60
    attack = ease(f / 92)
    rise = ease((f - 138) / 324)
    back = ease((f - 473) / 248)
    approach = ease((f - 681) / 236)
    # Follow a fern to its tip, then rack to the shadow through the film of water.
    mag = (
        0.86
        + 0.21 * attack
        + 1.32 * rise
        - 1.57 * back
        + 0.04 * approach
        + 0.026 * row[21]
    )
    x = (
        -0.17
        + 0.29 * attack
        - 0.7 * rise
        + 0.61 * back
        + 0.042 * sin(0.83 * t)
        + 0.017 * row[20]
    )
    y = -0.19 + 0.25 * attack + 0.22 * rise - 0.21 * back + 0.028 * approach
    angle = -0.141 + 0.297 * rise - 0.186 * back + 0.029 * row[21]
    eye = np.array(
        [
            0.31 + x * 1.37,
            1.64 + 2.21 * attack + 0.35 * y,
            11.63 - 4.74 * attack - 2.34 * rise + 1.14 * back,
        ]
    )
    aim = np.array([x * 1.13, 2.46 + 1.06 * attack + 0.68 * y, 0.0])
    lens = 1.83 + attack * 0.44 + rise * 0.53 - 0.29 * back
    return (eye, view(eye, aim, angle), lens, (0, 4, 0.93, t)), (x, y, mag, angle)


class Breath(Ruby):
    def __init__(self, ctx, w, h, ss):
        super().__init__(ctx, w, h, ss)

        def shader(name):
            return (HERE / name).read_text()

        self.original = self.project, self.rays
        cold = ctx.program(
            vertex_shader=SCREEN,
            fragment_shader=shader("sump.frag").replace(
                "#version 330", "#version 330\n#define INSIDE"
            ),
        )
        self.empty = cold, ctx.vertex_array(cold, [])
        self.stock = self.lens, self.fin
        print_lens = ctx.program(
            vertex_shader=SCREEN,
            fragment_shader=shader("silver.frag").replace(
                "#version 330", "#version 330\n#define COLD_LENS"
            ),
        )
        print_lens["chart"] = 2
        print_lens["history"] = 1
        self.close = print_lens, ctx.vertex_array(print_lens, [])
        cold["chart"] = 2
        self.cast = ctx.program(
            vertex_shader=shader("dendrite.vert"),
            fragment_shader=shader("dendrite.frag"),
        )
        p = ctx.program(vertex_shader=SCREEN, fragment_shader=shader("palm.frag"))
        p["chart"] = 2
        self.print = ctx.texture((1536, 2048), 4, dtype="f2")
        self.print.repeat_x = self.print.repeat_y = False
        card = ctx.framebuffer([self.print])
        card.use()
        ctx.vertex_array(p, []).render(vertices=3)
        self.print.build_mipmaps()
        bones = ctx.program(
            vertex_shader=SCREEN,
            fragment_shader=shader("palm.frag").replace(
                "#version 330", "#version 330\n#define BONE"
            ),
        )
        bones["chart"] = 2
        self.shadow = ctx.texture((768, 1024), 4, dtype="f2")
        self.shadow.repeat_x = self.shadow.repeat_y = False
        face = ctx.framebuffer([self.shadow])
        face.use()
        ctx.vertex_array(bones, []).render(vertices=3)
        self.shadow.build_mipmaps()
        self.veil = ctx.program(
            vertex_shader=SCREEN, fragment_shader=shader("rime.frag")
        )
        self.fog = ctx.vertex_array(self.veil, [])
        for unit, name in enumerate(
            ("plate", "skin", "chart", "ice", "crack", "tissue")
        ):
            self.veil[name] = unit
        # Oversample the transmitted image without raising the cost of
        # drawing the far room or changing the original ruby close-up.
        self.coldplate = ctx.texture((3 * w * ss // 2, 3 * h * ss // 2), 4, dtype="f2")
        self.coldplate.repeat_x = self.coldplate.repeat_y = False
        self.pane = ctx.framebuffer([self.coldplate])
        self.atlases = None

    def expose(self, stems, size):
        tex = self.ctx.texture(size, 4, dtype="f2")
        tex.repeat_x = tex.repeat_y = False
        fb = self.ctx.framebuffer([tex], self.ctx.depth_renderbuffer(size))
        fb.use()
        fb.clear(0, 0, 0, 2000)
        self.ctx.enable(gl.DEPTH_TEST)
        buf = self.ctx.buffer(stems.tobytes())
        vao = self.ctx.vertex_array(self.cast, [(buf, "4f 4f /i", "stem", "habit")])
        vao.render(gl.TRIANGLE_STRIP, vertices=4, instances=len(stems))
        self.ctx.disable(gl.DEPTH_TEST)
        print(len(stems), "ice segments", flush=True)
        return tex

    def draw(self, k, record):
        state, insert = record
        if k in (GONG, CHAIN):
            self.last = -2
        if insert is None:
            return super().draw(k, state)
        row, events = insert
        if self.atlases is None:
            self.atlases = (
                self.expose(fern(events["glass"]), (4096, 2400)),
                self.expose(faults(events["kick"]), (2048, 1200)),
            )
        camera, pane = track(row)
        self.lens, self.fin = self.close
        self.project, self.rays = self.empty
        self.room(state, camera)
        self.project, self.rays = self.original
        self.veil["action"].write(row.tobytes())
        self.veil["pane"].value = tuple(pane)
        self.plate.use(0)
        self.print.use(1)
        self.atlases[0].use(3)
        self.atlases[1].use(4)
        self.shadow.use(5)
        self.pane.use()
        self.fog.render(vertices=3)
        self.coldplate.build_mipmaps(max_level=6)
        data = self.develop(k, self.coldplate)
        self.lens, self.fin = self.stock
        return data


PROGRAM = [(8, 58, 74, actions, Breath)]
if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder", type=Path)
    p.add_argument("out", type=Path)
    p.add_argument("--width", type=int, default=1280)
    main(p.parse_args(), PROGRAM, "r04-inputs.json", dependencies=(), rate=14400)
