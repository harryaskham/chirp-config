#!/usr/bin/env python3
"""The Bell Foundry. Two passes of Flame over different beds of iron filings."""

from pathlib import Path

import numpy as np
from daily import options, render
from foundry import Foundry, perform, shader

HERE = Path(__file__).parent
STARTS = (3120, 8400)
LENGTH = 240
GRAINS = 16384


def partials(events, start):
    """Smoothed mode weights on the two anthem close-ups; they share a melody, not a harmony."""
    k = start + np.arange(LENGTH) + 0.5
    modes = np.zeros((LENGTH, 5))
    for name in ("flame", "bronze"):
        for on, off, note, vel in events[name]:
            if not start <= on / 800 < start + LENGTH:
                continue
            age = k - on / 800
            weight = (
                np.clip(age / 4, 0, 1)
                * np.exp(-np.maximum(k - off / 800, 0) / 31)
                * vel
                / 127
            )
            if name == "flame":
                slot = {64: 0, 67: 1, 71: 2, 69: 3}[note]
                modes[:, slot] += weight
            else:
                modes[:, 4] += weight * np.cos((note - 60) * np.pi / 6)
    if not np.all(np.max(np.abs(modes), axis=0) > 0.24):
        raise ValueError("the two anthem phrases are missing")
    return modes.astype("f4")


def settle(weights, count=GRAINS):
    """A damped surface flow down the gradient of squared modal displacement.

    Periodic in azimuth, reflecting boundaries at the two gilded rails.
    Grain diameter and texture remain attached to a particle, including across
    the seam. This is an art-directed Chladni model, not a shell FEM solver.
    """
    rng = np.random.default_rng(4517)
    x = rng.uniform(-np.pi, np.pi, count).astype("f4")
    y = rng.uniform(0, 1, count).astype("f4")
    vx = np.zeros_like(x)
    vy = vx.copy()
    size = rng.uniform(0.0042, 0.0103, count).astype("f4")
    roll = rng.uniform(0, 6.283185, count).astype("f4")
    slip = rng.uniform(0.73, 1.19, count).astype("f4")
    for k, (a, b, c, d, e) in enumerate(weights):
        # Two circumferential modes, crossed with two longitudinal ones.
        xx = x * 12
        yy = y * (2 * np.pi)
        sx, cx, sy, cy = np.sin(xx), np.cos(xx), np.sin(yy), np.cos(yy)
        tx = 2 * sx * cx
        ux = 2 * cx * cx - 1
        # Weight rather than rotate the basis. At a held note the node is at rest.
        A = 0.33 + a - 0.21 * d
        B = b - 0.55 * d
        C = 0.57 * c + 0.49 * e
        D = 0.49 * d - 0.23 * e
        h = (A * cx + B * sx) * sy + (C * tx + D * ux) * cy
        hx = (-A * sx + B * cx) * sy + 2 * (C * ux - D * tx) * cy
        hy = (A * cx + B * sx) * cy - (C * tx + D * ux) * sy
        jitter = rng.standard_normal((2, count), dtype="f4") * (
            0.00031 + 0.00095 * np.minimum(1, np.abs(h))
        )
        vx = 0.66 * vx - 0.0119 * slip * h * hx + jitter[0]
        vy = 0.66 * vy - 0.0188 * slip * h * hy + jitter[1]
        x += np.clip(vx, -0.023, 0.023)
        y += np.clip(vy, -0.034, 0.034)
        edge = (y < 0) | (y > 1)
        vy[edge] *= -0.51
        y[edge] = 1 - np.abs(1 - np.abs(y[edge]))
        z = 1.91 + 1.04 * y
        jump = np.abs(h) * (0.009 + 0.009 * np.sin(roll + k * 0.67))
        yield np.column_stack((x, z, size, roll, jump)).astype("f4", copy=False)


def response(reel):
    base = perform(reel)
    events = reel.bus(4)[1]["events"]
    states = [(s, None) for s in base]
    for k in STARTS:
        for i, g in enumerate(settle(partials(events, k))):
            states[k + i] = (base[k + i], g)
    return states


def octahedron():
    rows = []
    for h in (-1, 1):
        for a, b in [(1, 1), (-1, 1), (-1, -1), (1, -1)]:
            for v in [(a, 0, 0), (0, b, 0), (0, 0, h)]:
                rows.append([*v, a, b, h])
    return np.asarray(rows, "f4")


class Filings(Foundry):
    def __init__(self, ctx, w, h, ss):
        super().__init__(ctx, w, h, ss)
        src = shader("cast.vert").replace(
            "#version 330", "#version 330\n#define FILING"
        )
        self.motes = ctx.program(
            vertex_shader=src, fragment_shader=(HERE / "iron.frag").read_text()
        )
        self.motes["shadowMap"] = 3
        self.position = ctx.buffer(reserve=GRAINS * 20, dynamic=True)
        self.iron = ctx.vertex_array(
            self.motes,
            [
                (ctx.buffer(octahedron().tobytes()), "3f 3f", "point", "normal"),
                (self.position, "3f 2f /i", "bed", "phase"),
            ],
        )
        self.dust = None

    def powder(self):
        if self.dust is None:
            return
        for u in (
            "beat",
            "kit",
            "eye",
            "camera",
            "lens",
            "cue",
            "peal",
            "trade",
            "audio",
        ):
            if u in self.motes:
                self.motes[u].write(self.program[u].read())
        self.position.write(self.dust.tobytes())
        self.iron.render(instances=GRAINS)

    def draw(self, k, state):
        base, self.dust = state
        if k in STARTS or k - LENGTH in STARTS:
            self.last = -2
        return super().draw(k, base)


if __name__ == "__main__":
    render(options(__doc__, 100), 4, response, Filings)
