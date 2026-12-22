#!/usr/bin/env python3
"""Gravity Knife, Flick: open the fan, play the spaces, release the missing swallow."""

import argparse
import hashlib
import json
from pathlib import Path

import moderngl as gl
import numpy as np
from fanleaf import mesh
from knife import Sky, score
from print import SCREEN, digest
from studies import main

HERE = Path(__file__).parent
ENTRY, OPEN, TURN, FLY, OUT = (round(x * 14400 / 104) for x in range(36, 41))
ORDER = (28, 29, 34, 35, 23)
REPLIES = (1, 3, 0, 2, 4)


def ease(x):
    t = np.clip(x, 0, 1)
    return t * t * (3 - 2 * t)


def envelope(track, name, k):
    points = track["auto"][name]["points"]
    return np.interp(
        (k + 0.5) * 104 / 3600,
        [float(b.removesuffix("b")) for b, _ in points],
        [v for _, v in points],
    )


def gestures(events, tracks):
    k = np.arange(ENTRY, OUT)
    rows = np.zeros((len(k), 13, 4))

    def notes(name):
        toks = [t for t in tracks[name]["score"].split() if not t.startswith("R/")]
        for (s, e, n, v), t in zip(events[name], toks, strict=True):
            yield (
                round(s / 800),
                (e - s) / 800,
                n,
                v / 127,
                dict(w.split("=") for w in t.split("^")[1:]),
            )

    def pulse(i, width):
        return (k >= i) * np.exp(-np.maximum(k - i, 0) / width)

    def arc(i, d, text):
        values = np.array(text.split(">"), float)
        return np.interp(k - i + 0.5, np.linspace(0, d, len(values)), values)

    blades = list(notes("detent"))
    answers = list(notes("splinter"))
    if tuple(t[2] for t in blades) != ORDER * 2 or len(answers) != 5:
        raise ValueError("need two octave-down fans and five answers")
    rows[:, 0, 0] = (k - ENTRY) / 60
    rows[:, 0, 1] = ease((k - OPEN + 1) / 23)
    rows[:, 0, 2] = ease((k - TURN + 1) / 22)
    rows[:, 0, 3] = ease((k - FLY + 1) / 87)
    rows[:, 1, 0] = envelope(tracks["edge"], "holster", k)
    rows[:, 1, 1] = envelope(tracks["spring"], "holster", k)
    gate = 1 - envelope(tracks["detent"], "socket", k)
    for j, (i, d, n, v, expr) in enumerate(blades):
        if abs(i - ((37 + j // 5) * 16 + [0, 2, 5, 6, 10][j % 5]) * 900 / 104) > 2:
            raise ValueError("detent out of time")
        # The old cameras stop at the nearest picture too. Never pre-light the first exposure.
        col = 2 + j % 5
        rows[:, col, j // 5] = ease((k - i + 1) / (15 if j < 5 else 11))
        rows[:, col, 2] += (
            pulse(i, 7) * v * (0.67 + 0.55 * arc(i, d, expr["catch"]) * gate)
        )
        rows[:, col, 3] += (
            pulse(i, 13) * np.sin((k - i) * 0.57) * 0.12
            + arc(i, d, expr["wrench"]) * pulse(i, d) * 0.17
        )
        rows[:, 1, 2] += v * pulse(i, 8) * np.sin((k - i) * 0.27)
        if j % 5 == 4:
            rows[:, 1, 3] += pulse(i, 18)
    lock = 1 - envelope(tracks["splinter"], "splintercut", k)
    for j, ((i, d, n, v, expr), seat) in enumerate(zip(answers, REPLIES, strict=True)):
        tap = seat + 5 * (j >= 2)
        if not 0 <= i - blades[tap][0] < 10:
            raise ValueError("answer did not catch the blade")
        age = np.maximum(0, k - i)
        rows[:, 7 + seat, 0] = (k - i) / 60
        rows[:, 7 + seat, 1] = pulse(i, 19) * v * (0.71 + 0.49 * lock)
        bend = arc(i, d, expr["lift"])
        rows[:, 7 + seat, 2] = np.where(k >= i, bend - bend[0], 0) * np.exp(
            -np.maximum(0, age - d) / 19
        )
        rows[:, 7 + seat, 3] = (
            ease((age + 1) / 9) * (k >= i) * (1 - ease((age - 12) / 33))
        )
    boot = [
        round(s / 800) for s, *_ in events["boot"] if ENTRY <= round(s / 800) < OPEN
    ]
    if len(boot) != 5:
        raise ValueError("need five opening kicks")
    for j, i in enumerate(boot):
        rows[:, 12, 0] += pulse(i, 11)
        rows[:, 12, 1] += ease((k - i + 1) / 9) / 5
    rattle = [
        round(s / 800) for s, *_ in events["crack"] if FLY <= round(s / 800) < OUT
    ]
    if len(rattle) != 5:
        raise ValueError("need the last roll")
    for i in rattle:
        rows[:, 12, 2] += pulse(i, 7)
        rows[:, 12, 3] += ease((k - i + 1) / 8) / 5
    return rows.astype("f4")


def fan(reel):
    _, b = reel.bus(5)
    path = reel.root / "chirpers17-t5.yaml"
    if b["plan"] != "fb4317fbd36e81da" or digest(path) != b["source_sha256"]:
        raise ValueError("not the verified Flick take")
    packed = json.dumps(b["events"], sort_keys=True, separators=(",", ":")).encode()
    if (
        hashlib.sha256(packed).hexdigest()
        != "d52c41d890aff31c2257287319c645ad12050851f868c96c1996e5b72b24fb4f"
    ):
        raise ValueError("Flick event timings changed")
    tr = {t["name"]: t for t in json.loads(path.read_bytes())["tracks"]}
    rows = gestures(b["events"], tr)
    return [
        (s, rows[i - ENTRY] if ENTRY <= i < OUT else None)
        for i, s in enumerate(score(reel))
    ]


class Lacquer(Sky):
    def __init__(self, ctx, w, h, ss):
        super().__init__(ctx, w, h, ss)

        def source(name):
            return (HERE / name).read_text()

        self.leaf = ctx.program(
            vertex_shader=source("pleat.vert"), fragment_shader=source("lacquer.frag")
        )
        self.ground = ctx.program(
            vertex_shader=SCREEN, fragment_shader=source("washi.frag")
        )
        self.paperback = ctx.vertex_array(self.ground, [])
        a, b = mesh()
        print(len(a), "vertices", len(b) // 3, "triangles per plate", flush=True)
        self.fan = ctx.vertex_array(
            self.leaf,
            [(ctx.buffer(a.tobytes()), "3f 3f", "point", "tag")],
            ctx.buffer(b.tobytes()),
        )
        self.shade = ctx.depth_texture((2048, 1280))
        self.shade.compare_func = ""
        self.shade.repeat_x = self.shade.repeat_y = False
        self.sun = ctx.framebuffer(depth_attachment=self.shade)
        size = (2 * w * ss, 2 * h * ss)
        self.sheet = ctx.texture(size, 4, dtype="f2")
        self.sheet.repeat_x = self.sheet.repeat_y = False
        self.wood = ctx.framebuffer([self.sheet], ctx.depth_renderbuffer(size))
        self.ink = ctx.program(
            vertex_shader=SCREEN, fragment_shader=source("overprint.frag")
        )
        self.press = ctx.vertex_array(self.ink, [])
        for p in (self.leaf, self.ground, self.ink):
            for name, unit in [
                ("history", 1),
                ("stock", 2),
                ("stencil", 4),
                ("printSheet", 5),
            ]:
                if name in p:
                    p[name] = unit

    def draw(self, k, record):
        state, row = record
        if k in (ENTRY, OUT):
            self.last = -2
        if row is None:
            return super().draw(k, state)
        ctx = self.ctx
        for p in (self.leaf, self.ground, self.ink):
            if "act" in p:
                p["act"].write(row[: p["act"].array_length].tobytes())
            if "hands" in p:
                p["hands"].value = tuple(state[4:8])
            if "wire" in p:
                p["wire"].value = tuple(state[8:12])
        self.texture.use(4)
        self.sun.use()
        self.sun.clear()
        ctx.enable(gl.DEPTH_TEST)
        self.leaf["shadow"] = True
        self.fan.render(instances=5)
        self.shade.use(4)
        self.wood.use()
        self.wood.clear()
        ctx.disable(gl.DEPTH_TEST)
        self.paperback.render(vertices=3)
        ctx.enable(gl.DEPTH_TEST)
        self.leaf["shadow"] = False
        self.fan.render(instances=5)
        ctx.disable(gl.DEPTH_TEST)
        self.sheet.build_mipmaps(max_level=5)
        self.sheet.use(5)
        self.past[1 - k % 2].use(1)
        self.views[k % 2].use()
        self.ink["reset"] = getattr(self, "last_fan", -2) != k - 1 or k in (
            ENTRY,
            TURN,
            FLY,
        )
        self.press.render(vertices=3)
        self.last_fan = k
        return self.views[k % 2].read(components=3, alignment=1)


PROGRAM = [(5, 34, 42, fan, Lacquer)]
if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder", type=Path)
    p.add_argument("out", type=Path)
    p.add_argument("--width", type=int, default=1280)
    main(
        p.parse_args(),
        PROGRAM,
        "pleat-bbad94915-inputs.json",
        dependencies=(),
        rate=14400,
    )
