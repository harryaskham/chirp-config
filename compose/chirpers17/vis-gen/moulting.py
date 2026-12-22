#!/usr/bin/env python3
"""Minefield Disco. The discarded mirror tiles of the room make one last attempt to wear the dancer."""

import argparse
import hashlib
import json
from math import cos, pi, sin
from pathlib import Path

import moderngl as gl
import numpy as np
from daily import view
from disco import shot, source
from studies import main
from tessera import Splinter, act, smooth

# An optical edit follows the nearest exposure, not floor(bars * rounded frames).
ENTRY, STEP, BURST, RETURN, OUT = [
    round(b * 14400 / 136) for b in (94, 96, 100, 101, 102)
]
EVENTS = "52f47c85d4b56f04cc00b07ba9a554afb4e6f6944219a0f350e3b7ce8973e1de"
RADIUS = 2.78
COUNT = 1224


def clip(points, n, b):
    """Intersect a convex cell with one perpendicular bisector."""
    d = points @ n - b
    if np.all(d <= 0):
        return points
    inside = d <= 0
    following = np.roll(inside, -1)
    edge = np.flatnonzero(inside != following)
    if len(edge) != 2:
        raise ValueError("bad clipping plane")
    val = np.roll(d, -1)
    u = d[edge] / (d[edge] - val[edge])
    q = points[edge] + u[:, None] * (points[(edge + 1) % len(points)] - points[edge])
    out = []
    for i, p in enumerate(points):
        if inside[i]:
            out.append(p)
        if i == edge[0]:
            out.append(q[0])
        if i == edge[1]:
            out.append(q[1])
    return np.array(out)


def cells(count):
    """Sunflower sites with small tangential errors. Stop only once the next
    bisector cannot reach the current cell. No dependency on a tessellator."""
    j = np.arange(count)
    rng = np.random.default_rng(60306)
    theta = j * (pi * (3 - np.sqrt(5))) + rng.uniform(-0.36, 0.36, count) / np.sqrt(
        1 + j
    )
    points = (
        np.column_stack((np.cos(theta), np.sin(theta)))
        * np.sqrt((j + 0.5) / count)[:, None]
    )
    theta = np.arange(144) * (2 * pi / 144)
    rim = np.column_stack((np.cos(theta), np.sin(theta)))
    for i, c in enumerate(points):
        d = points - c
        dd = np.einsum("ij,ij->i", d, d)
        poly = rim - c
        for neighbor in np.argsort(dd)[1:]:
            if dd[neighbor] > 4 * np.max(np.einsum("ij,ij->i", poly, poly)):
                break
            poly = clip(poly, d[neighbor], 0.5 * dd[neighbor])
        yield c, poly + c


def cut(count=COUNT):
    """Build solid, chamfered mirrors, not camera-facing particles.

    XYZ data for the two configurations is paired by *vertex*. The same
    fragment can be found again by its site on the original unbroken floor.
    """
    pieces = []
    sites = []
    for i, (_, poly) in enumerate(cells(count)):
        center = np.mean(poly, axis=0)
        seed = (i * 0.61803398875 + 0.113 * sin(i * 117.41)) % 1
        sites.append([*center, seed])
        local = poly - center

        def layer(size, height, inset, local=local):
            return [(x * size, z * size, height, inset) for x, z in local]

        skin = layer(0.914, 0.0, 1.0)
        edge = layer(0.984, -0.004, 0.0)
        back = layer(0.984, -0.018, 0.0)

        def facet(kind, tri, center=center, seed=seed):
            for v in tri:
                pieces.append([*center, seed, *v, kind])

        for k in range(len(poly)):
            j = k - 1
            facet(0, [(0, 0, 0, 0), skin[j], skin[k]])
            facet(3, [(0, 0, -0.018, 0), back[k], back[j]])
            for kind, a, b in [(1, skin, edge), (2, edge, back)]:
                facet(kind, [a[j], b[j], a[k], a[k], b[j], b[k]])
    return np.array(pieces, "f4"), np.array(sites, "f4")


def latches(events):
    """Every actuator has its own trigger. Sample on the same clock as the source print."""

    def notes(name, start, end):
        return [
            (round(a / 800), n, v / 127)
            for a, _, n, v in events[name]
            if start <= round(a / 800) < end
        ]

    notches = notes("click", ENTRY, STEP)
    drums = notes("toms", ENTRY, STEP)
    chords = notes("neon", STEP, BURST)
    sweep = notes("beam", STEP, BURST)
    thrust = notes("sidekick", STEP, BURST + 1)
    spring = notes("spring", BURST, OUT)
    if len(notches) != 10 or [n for _, n, _ in drums] != [54, 50, 45, 41, 37]:
        raise ValueError("wrong Run break")
    if [n for _, n, _ in chords] != [57, 60, 59, 64, 57, 59, 60, 64, 57, 60] or [
        n for _, n, _ in sweep
    ] != [69, 72, 71, 76]:
        raise ValueError("wrong Step answers")
    if [t for t, _, _ in thrust] != [10429, 10535, 10588] or len(spring) != 7:
        raise ValueError("missing heel")
    k = np.arange(ENTRY, OUT)

    def impulse(hits, decay):
        return sum(
            v * (k >= t) * np.exp(-np.maximum(0, k - t) / decay) for t, _, v in hits
        )

    def pull(hits, duration):
        return sum(smooth((k - t + 1) / duration) for t, _, _ in hits)

    # Conical layers unbolt on the five Toms. Cross the footlights on
    # Neon, not on every kick. Beam's high answer opens a narrow sightline.
    broken = pull(notches, 6) / len(notches)
    ranks = [smooth((k - t + 1) / 8) for t, _, _ in drums]
    climb = pull(chords[:4], 44) * 0.25
    rotate = pull(chords, 24) * 0.093 + pull(sweep, 21) * 0.147
    shape = sum(
        ((n - 57) / 7) * v * (k >= t) * np.exp(-np.maximum(0, k - t) / 18)
        for t, n, v in chords
    )
    twist = pull(sweep, 18) / len(sweep)
    thumb = impulse(notes("thumb", STEP, BURST), 5)
    # Two lateral checks, then both shoes at once. Tails overlap at the cut.
    sides = [impulse([hit], 21) for hit in thrust]
    collapse = pull(spring, 25) / len(spring)
    # Five packed vec4s in bauble.glsl, facet.frag and club.frag.
    return np.column_stack(
        [
            k - STEP,
            broken,
            impulse(notches, 5),
            impulse(drums, 9),
            *ranks,
            climb,
            rotate,
            shape,
            twist,
            thumb,
            *sides,
            collapse,
            impulse(spring, 8),
            impulse(sweep, 9),
        ]
    ).astype("f4")


def company(reel):
    _, m = reel.bus(6)
    if m["plan"] != "f1d8919572b96597":
        raise ValueError("need 06v38")
    # The r04 manifest locks the PCM and control table, but these mirrors
    # also depend on individual note velocities, lengths and sample times.
    data = json.dumps(m["events"], sort_keys=True, separators=(",", ":")).encode()
    if hashlib.sha256(data).hexdigest() != EVENTS:
        raise ValueError("stale 06v38 event list")
    drive = latches(m["events"])
    return [
        (state, drive[k - ENTRY] if ENTRY <= k < OUT else None)
        for k, state in enumerate(act(reel))
    ]


def portrait(k, s, real, ghost):
    if not ENTRY <= k < OUT:
        return shot(s, real, ghost)
    if k < STEP:
        t = (k - ENTRY) / (STEP - ENTRY)
        az = 0.7 - 1.6 * t
        eye = np.array([0.62 * sin(az), 6.42 - 0.95 * t, 0.69 * cos(az)])
        aim = np.zeros(3)
        lens = 1.92
        roll = 0.59 - 1.46 * t
        count = 3
        gel = 5
        process = 4
    elif k < BURST:
        # No per-beat camera shake here: make them watch the floor draw shut.
        t = (k - STEP) / (BURST - STEP)
        az = -0.159 + 0.271 * smooth(t)
        eye = np.array([4.7 * sin(az), 1.44 - 0.51 * t, (5.41 - 0.38 * t) * cos(az)])
        aim = np.array([0.0, 0.71 + 0.104 * smooth(t * 3), 0.0])
        lens = 2.32
        roll = 0.014 - 0.025 * t
        count = 1
        gel = 5
        process = 0
    else:
        t = (k - BURST) / (OUT - BURST)
        az = 0.41 - 1.83 * t
        r = 3.96 - 0.81 * smooth(t) + 0.29 * s[4]
        eye = np.array([r * sin(az), 0.28 + 1.76 * t * t, r * cos(az)])
        aim = np.array([0.0, 0.91, 0.0])
        lens = 2.17 + 0.094 * s[2]
        roll = 0.17 - 0.38 * t
        count = 5
        gel = 1
        process = 2
        if k >= RETURN:
            t = (k - RETURN) / (OUT - RETURN)
            eye = np.array([-0.38 + 0.51 * t, 1.06 - 0.18 * t, 6.37 - 0.54 * t])
            aim = np.array([0.0, -0.068 - 0.295 * smooth(t), 0.0])
            roll = 0.0
            lens = 1.99
            count = 3
            gel = 2
            process = 0
    return eye, view(eye, aim, roll), lens, count, (gel, process, t, 0)


class Bauble(Splinter):
    def optics(self):
        return super().optics().replace("#version 330", "#version 330\n#define MIRRORS")

    def house(self):
        return super().house().replace("#version 330", "#version 330\n#define MIRRORS")

    def __init__(self, ctx, w, h, ss):
        super().__init__(ctx, w, h, ss)
        pieces, sites = cut()
        print(len(sites), "cells", len(pieces) // 3, "glass triangles", flush=True)

        def program(name):
            vertex = source(name + ".vert").replace(
                "#include spin", source("bauble.glsl")
            )
            return ctx.program(
                vertex_shader=vertex, fragment_shader=source(name + ".frag")
            )

        self.prism = program("facet")
        self.spots = program("glitter")
        self.shards = ctx.vertex_array(
            self.prism,
            [(ctx.buffer(pieces.tobytes()), "3f 4f 1f", "site", "corner", "material")],
        )
        self.flares = ctx.vertex_array(
            self.spots, [(ctx.buffer(sites.tobytes()), "3f /i", "site")]
        )
        self.count = len(sites)
        self.clean = ctx.texture(self.signal.size, 4, dtype="f2")
        self.clean.repeat_x = self.clean.repeat_y = False
        self.negative = ctx.framebuffer([self.clean])
        self.prism["house"] = 4
        self.prism["grainMap"] = 2
        self.triggers = None
        self.k = -1

    def viewpoint(self, *args):
        return portrait(self.k, *args)

    def cast_company(self, count, head, eye, cam, lens):
        if self.triggers is None:
            return super().cast_company(count, head, eye, cam, lens)
        ctx = self.ctx
        for p in (self.spots, self.prism):
            p["eye"].value = tuple(eye)
            p["camera"].write(cam.T.tobytes())
            p["lens"] = lens
            p["seq"].write(self.triggers.tobytes())
            p["radius"] = RADIUS
            for key in ["score", "kit", "club", "solo", "band", "cue"]:
                if key in p:
                    p[key].value = (
                        self.ground[key].value
                        if key in self.ground
                        else self.metal[key].value
                    )
        ctx.disable(gl.DEPTH_TEST)
        ctx.enable(gl.BLEND)
        ctx.blend_func = gl.ONE, gl.ONE
        self.flares.render(gl.TRIANGLE_STRIP, vertices=4, instances=self.count)
        ctx.disable(gl.BLEND)
        ctx.enable(gl.DEPTH_TEST)
        super().cast_company(count, head, eye, cam, lens)
        ctx.copy_framebuffer(self.negative, self.stage)
        self.stage.use()
        self.clean.build_mipmaps(max_level=5)
        self.clean.use(4)
        self.shards.render()

    def draw(self, k, record):
        state, self.triggers = record
        self.ground["dim"].value = self.triggers is not None
        if self.triggers is not None:
            self.ground["field"].write(self.triggers.tobytes())
        self.k = k
        if k in (ENTRY, STEP, BURST, RETURN, OUT):
            self.last = -2
        return super().draw(k, state)


def polished(ctx, width, height, ss):
    # Resolve the narrow bevels before the lens, including the three
    # exposed faces of any sheet passing close to the camera.
    return Bauble(ctx, width, height, ss * 2)


PROGRAM = [(6, 92, 102, company, polished)]
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("--width", type=int, default=1280)
    main(parser.parse_args(), PROGRAM, "r04-inputs.json", dependencies=(), rate=14400)
