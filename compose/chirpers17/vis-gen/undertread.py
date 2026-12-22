#!/usr/bin/env python3
"""Kill the Flywheel. A third crossing, visible only in the surface of the nave."""

from pathlib import Path

import numpy as np
from daily import options, render, span
from ignition import Mill, performance
from print import SCREEN

HERE = Path(__file__).parent
STEP = 1 / 32
PATCH = 192
WIDTH, HEIGHT = 192, 384
ORIGIN = (-3, -4)


def drops(events, lo, hi):
    """Eight heel/toe pairs walk away from camera. The lower voice changes banks."""

    def taps(name):
        return [
            (round(a / 800), key, v / 127)
            for a, _, key, v in events[name]
            if lo <= round(a / 800) < hi
        ]

    finger = taps("finger")
    shell = taps("shell")
    if len(finger) != 16 or [p for _, p, _ in shell] != [38, 41, 41, 41] * 4:
        raise ValueError("expected eight paired steps and sixteen low answers")
    for j in range(8):
        heel, toe = finger[2 * j : 2 * j + 2]
        side = 1 if j % 2 else -1
        if not 5 <= toe[0] - heel[0] <= 7 or not heel[1] == toe[1] == 71:
            raise ValueError("expected a paired Finger attack")
        x = -1.73 + 0.319 * j + side * 0.132
        z = -3.02 + j * 0.683
        yield heel[0], 0, x, z, heel[2]
        yield toe[0], 1, x + 0.13, z + 0.28, toe[2]
    for j, (k, p, v) in enumerate(shell):
        # Backward propagation terminates on the nearest exposure of each hit.
        # The four phrases descend the pool in progressively tighter steps.
        yield (
            k,
            2,
            (-1 if p == 38 else 1) * (1.51 - 0.164 * (j % 4)),
            1.87 - j * 0.181,
            v,
        )


def response(kind):
    """One compact wave-equation Green's function per contact, 60 Hz, 32 cells/m.

    At Courant number .49 the five-point stencil is stable. No front can
    reach the patch edge within the decay window. Store displacement and
    contact film, not normals; superpose before taking spatial derivatives.
    """
    if kind not in (0, 1, 2):
        raise ValueError(kind)
    axis = (np.arange(PATCH, dtype="f4") - PATCH // 2) * STEP
    z, x = np.meshgrid(axis, axis, indexing="ij")
    u = 0.91 * x - 0.414 * z
    v = 0.414 * x + 0.91 * z
    if kind == 2:
        d = np.hypot(u, v) / 0.132
    elif kind == 0:
        d = ((u / 0.097) ** 4 + (v / 0.095) ** 4) ** 0.25
    else:
        d = np.hypot((u + 0.016 * v) / 0.123, v / 0.162)
    # Contact lip. No bitmap: a cleated rubber sole turns in the film of oil.
    stripe = np.cos(101 * v - 33 * np.abs(u))
    sole = np.clip((1.16 - d) * 4, 0, 1) * (0.78 + 0.22 * stripe)
    if kind == 2:
        sole = np.exp(-(((d - 0.86) / 0.29) ** 2)) * 0.42
    pulse = -np.exp(-(d**2)) * (0.036 if kind < 2 else 0.049)
    field = pulse.copy()
    last = field.copy()
    out = []
    for age in range(100):
        envelope = min(1.0, (99 - age) / 18.0)
        optical = sole * np.exp(-age / (31 if kind < 2 else 6))
        out.append(
            np.stack([field * envelope, optical * envelope], axis=-1).astype("f4")
        )
        h = field[1:-1, 1:-1]
        lap = (
            field[2:, 1:-1]
            + field[:-2, 1:-1]
            + field[1:-1, 2:]
            + field[1:-1, :-2]
            - 4 * h
        )
        last[1:-1, 1:-1] = h + 0.974 * (h - last[1:-1, 1:-1]) + 0.49**2 * lap
        field, last = last, field
    return np.asarray(out)


class Cistern:
    def __init__(self, marks):
        self.marks = tuple(marks)
        self.kernels = [response(i) for i in range(3)]

    def plate(self, k):
        result = np.zeros((HEIGHT, WIDTH, 2), "f4")
        for frame, kind, x, z, velocity in self.marks:
            age = (frame - k) if kind == 2 else (k - frame)
            if kind == 2 and age < 0:
                # The event itself is the focus, followed by a very short contact fade.
                if age <= -7:
                    continue
                velocity *= 1 + age / 7
                age = 0
            if not 0 <= age < 100:
                continue
            left = round((x - ORIGIN[0]) / STEP) - PATCH // 2
            top = round((z - ORIGIN[1]) / STEP) - PATCH // 2
            a, b = max(0, left), min(WIDTH, left + PATCH)
            c, d = max(0, top), min(HEIGHT, top + PATCH)
            if b <= a or d <= c:
                continue
            result[c:d, a:b] += (
                self.kernels[kind][age, c - top : d - top, a - left : b - left]
                * velocity
            )
        return result


def crossing(reel):
    states = performance(reel)
    lo, hi, _ = span(reel.tracks[0], 68, 76)
    water = Cistern(drops(reel.bus(1)[1]["events"], lo, hi))
    return [(row, water if lo <= i < hi else None) for i, row in enumerate(states)]


class Undertread(Mill):
    def __init__(self, ctx, w, h, ss, rig):
        super().__init__(ctx, w, h, ss, rig)
        code = (
            (HERE / "coast.frag")
            .read_text()
            .replace(
                "#version 330", "#version 330\n" + (HERE / "meniscus.glsl").read_text()
            )
        )
        self.nave = ctx.program(vertex_shader=SCREEN, fragment_shader=code)
        self.flood = ctx.vertex_array(self.nave, [])
        self.nave["bed"] = 4
        self.tray = ctx.texture((WIDTH, HEIGHT), 2, dtype="f4")
        self.tray.repeat_x = self.tray.repeat_y = False

    def draw(self, k, state):
        s, water = state
        if water is not None:
            self.tray.write(water.plate(k).tobytes())
            self.tray.use(4)
        return super().draw(k, s)


if __name__ == "__main__":
    args = options(__doc__, 120)
    render(
        args, 1, crossing, lambda *a: Undertread(*a, args.folder / "wheel" / "rig.npz")
    )
