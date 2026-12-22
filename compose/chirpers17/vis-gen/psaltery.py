#!/usr/bin/env python3
"""A Thousand Teeth, Glass. Suspend two six-string instruments over the fall."""

from math import cos, pi, sin
from pathlib import Path

import moderngl as gl
import numpy as np
from counterpoint import WINDOWS, load, strings
from daily import options, render, view
from fang import Flight, score
from parallax import loupe

HERE = Path(__file__).parent
START, STOP = WINDOWS[9]
BARBS = 24


def section(rows, sides):
    """Parametric ring strip with a duplicated texture seam, closed by taper at each end."""
    if rows < 2 or sides < 3:
        raise ValueError("a tube requires a length and a cross section")
    j, i = np.indices((rows + 1, sides + 1))
    phase = i.ravel() * 2 * pi / sides
    verts = np.column_stack((j.ravel() / rows, np.cos(phase), np.sin(phase))).astype(
        "f4"
    )
    a = (j[:-1, :-1] * (sides + 1) + i[:-1, :-1]).ravel()
    b = a + sides + 1
    tri = np.column_stack((a, a + 1, b, b, b + 1, a + 1)).astype("u2")
    return verts, tri


def song(reel):
    events, tracks = load(reel, 9)
    notes, hands, bow = strings(events, tracks)
    # The roll from the pivot shot now folds five ranks in quick succession.
    fold = np.zeros((STOP - START, 2), "f4")
    fold[-200:] = loupe(events)[:, 2:]
    states = score(reel)
    return [
        (
            s,
            (notes[k - START], hands[k - START], bow[k - START], fold[k - START])
            if START <= k < STOP
            else None,
        )
        for k, s in enumerate(states)
    ]


def sight(k, s):
    # Hold centre for the first pair of slides. Cut to the left shoulder
    # at the downbeat of the incomplete pass. Do not cut around the missing C.
    t = (k - START + 0.5) / 800
    if k < 8400:
        az = -0.31 + 0.93 * t
        el = -0.07 + 0.21 * t
        roll = 0.038 - 0.11 * t
        distance = 10.9 - 3.1 * t
    else:
        u = 2 * t - 1
        az = -0.47 + 0.58 * u
        el = 0.22 - 0.44 * u
        roll = 0.177 - 0.29 * u
        distance = 7.63 + 2.54 * u
    distance -= 0.14 * s[2]
    eye = distance * np.array([sin(az) * cos(el), sin(el), cos(az) * cos(el)])
    return eye, view(eye, np.zeros(3), roll + 0.009 * s[3]), distance


class Psaltery(Flight):
    def __init__(self, ctx, w, h, ss):
        super().__init__(ctx, w, h, ss)
        self.glass = ctx.program(
            vertex_shader=(HERE / "psaltery.vert").read_text(),
            fragment_shader=(HERE / "leadglass.frag").read_text(),
        )
        self.glass["eclipse"] = 4
        self.heaven = ctx.texture((w, h), 4, dtype="f2")
        self.heaven.repeat_x = self.heaven.repeat_y = False
        self.sky = ctx.framebuffer([self.heaven])
        self.glass["pixel"].value = (1 / (w * ss), 1 / (h * ss))
        self.pieces = []
        for kind, rows, sides, count in [
            (0, 72, 12, 12),
            (1, 96, 8, 12),
            (2, 12, 6, 12 * BARBS),
            (3, 10, 8, 12 * 9),
            (4, 24, 12, 2),  # joint shared by all six roots
            (5, 64, 10, 2),  # open rim
            (6, 12, 8, 24),  # twelve short radial pins per pivot
        ]:
            vertices, tri = section(rows, sides)
            mesh = ctx.vertex_array(
                self.glass,
                [(ctx.buffer(vertices.tobytes()), "3f", "ring")],
                ctx.buffer(tri.tobytes()),
                index_element_size=2,
            )
            self.pieces.append((kind, count, mesh))

    def draw(self, k, record):
        s, detail = record
        if k in (START, 8400, STOP):
            self.last = -2
        if detail is None:
            return super().draw(k, s)
        eye, axis, distance = sight(k, s)
        notes, hands, bow, fold = detail
        p = self.glass
        p["eye"].value = tuple(eye)
        p["basis"].write(axis.T.tobytes())
        p["strings"].write(np.column_stack((notes, hands)).astype("f4").tobytes())
        p["bow"].value = tuple(bow)
        p["roll"].value = tuple(fold)
        p["clock"].value = tuple(s[:4])
        p["pin"] = float(s[10])
        # First develop the actual sky, both travellers and the fall. The
        # facets sample it with dispersion; only then expose the foreground.
        for i, key in enumerate(["clock", "gates", "choir", "teeth", "band"]):
            if key in self.film:
                self.film[key].value = tuple(s[4 * i : 4 * i + 4])
        self.film["cue"].value = (4, 4, (k - START) / 800, distance)
        self.noise.use(3)
        self.prev[1 - k % 2].use(2)
        self.frame.use()
        self.frame.clear(0, 0, 0, 0)
        self.raw.build_mipmaps(max_level=6)
        self.raw.use(0)
        self.film["reset"] = True
        self.sky.use()
        self.lens.render(vertices=3)
        self.heaven.use(4)
        self.frame.use()
        self.ctx.enable(gl.DEPTH_TEST)
        for kind, count, mesh in self.pieces:
            p["kind"] = kind
            mesh.render(instances=count)
        self.ctx.disable(gl.DEPTH_TEST)
        self.raw.build_mipmaps(max_level=6)
        self.raw.use(0)
        self.prints[k % 2].use()
        self.film["reset"] = k != self.last + 1
        self.lens.render(vertices=3)
        self.last = k
        return self.capture(k)


if __name__ == "__main__":
    render(options(__doc__, 126), 9, song, Psaltery)
