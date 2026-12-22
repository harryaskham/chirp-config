#!/usr/bin/env python3
"""The missing commuter in Black Mass Transit, only on the wet side of the glass."""

from pathlib import Path

import moderngl as gl
import numpy as np
from daily import options, render
from transit import Negative, score

HERE = Path(__file__).parent
BEGIN = 7500
END = 7800


def travel(notes):
    """One integrated path, not a local clock that restarts on each pitch."""
    notes = [e for e in notes if BEGIN * 800 <= e[0] < END * 800]
    if len(notes) != 4 or [e[0] for e in notes] != [
        800 * k for k in range(BEGIN, END, 75)
    ]:
        raise ValueError("Air: expected four sustained Boiler notes")
    if [e[2] - notes[0][2] for e in notes] != [0, 3, 2, 7]:
        raise ValueError("Air: missing final fifth")
    t = np.arange(END - BEGIN) + 0.5
    accel = np.zeros_like(t)
    silver = np.zeros_like(t)
    shock = np.zeros_like(t)
    for j, (sample, release, pitch, velocity) in enumerate(notes):
        u = t - (sample / 800 - BEGIN)
        age = np.maximum(0, u)
        gate = np.clip((release / 800 - BEGIN - t) / 7, 0, 1) * np.clip(age / 12, 0, 1)
        if j < 3:
            accel += gate * (pitch - notes[0][2] - 2) * (velocity / 85) * 0.016
        else:
            accel += gate * (pitch - notes[0][2]) * velocity * 0.000201
        shock += np.sin(age * 0.45) * np.exp(-age / 14) * velocity / 85
        # The witness develops on the semitone retreat. Leave before the camera cuts.
        if j in (1, 2):
            silver += (
                np.clip(age / 32, 0, 1) ** 2
                * (3 - 2 * np.clip(age / 32, 0, 1))
                * (0.32 if j == 1 else 0.68)
            )
    speed = np.empty_like(t)
    v = -0.21
    for k, a in enumerate(accel):
        v = v * 0.956 + a
        speed[k] = v
    distance = np.cumsum(speed)
    # Upper row of the sash. The body moves with the free drops, not with the camera.
    ascent = np.maximum(distance - distance[224], 0) * np.clip((t - 225) / 4, 0, 1)
    return np.column_stack([distance, speed, shock, silver, ascent]).astype("f4")


def score_glass(reel):
    _, meta = reel.bus(7)
    rows = np.zeros((meta["frames"], 5), "f4")
    rows[BEGIN:END] = travel(meta["events"]["boiler"])
    return np.column_stack([score(reel), rows])


def seeds(n=3072):
    """Uniform nucleation plus a few heavy paths through the empty right pane."""
    rng = np.random.default_rng(7221)
    weight = rng.random(n) ** 6
    x = rng.uniform(-32, 32, n)
    y = rng.uniform(0, 150, n)
    radius = 0.21 + weight**2 * 1.32
    mobility = weight**3 * rng.uniform(0.64, 1.18, n)
    idx = np.arange(0, n, 109)
    x[idx] = rng.uniform(-21, 21, len(idx))
    y[idx] = rng.uniform(33, 116, len(idx))
    radius[idx] = rng.uniform(1.5, 2.65, len(idx))
    mobility[idx] = rng.uniform(0.74, 1.2, len(idx))
    return np.asarray(
        np.column_stack([x, y, radius, mobility, rng.uniform(0, 6.283185, n)]), "f4"
    )


def drops(seed, row):
    """Ellipsoidal caps and pinched trails. Analytic paths allow random-access rendering."""
    distance, speed, shake = row[:3]
    x, y, r, mu, phase = seed.T
    d = distance * mu
    X = x + mu * (1.15 * np.sin(d * 0.16 + phase) + 0.47 * shake)
    Y = (y + d) % 150 - 10
    main = np.column_stack([X, Y, r, r * (1 + abs(speed) * mu * 0.23), r])
    free = mu > 0.28
    trails = []
    for i in range(1, 9):
        a = i / 9
        # Unwind exactly at reversal; no tail on the wrong side of a resting bead.
        shift = mu[free] * speed * i * 0.87
        trail = r[free] * (0.57 - 0.45 * a)
        tx = x[free] + mu[free] * (
            1.15 * np.sin((d[free] - shift) * 0.16 + phase[free]) + 0.47 * shake
        )
        trails.append(
            np.column_stack(
                [tx, Y[free] - shift, trail, trail + 0.53 * abs(speed), trail * 0.69]
            )
        )
    return np.ascontiguousarray(np.vstack([main, *trails]), dtype="f4")


class Rain(Negative):
    def __init__(self, ctx, w, h, ss):
        super().__init__(ctx, w, h, ss)
        self.seeds = seeds()
        self.relief = ctx.texture((256, 520), 1, dtype="f2")
        self.relief.repeat_x = self.relief.repeat_y = False
        self.atlas = ctx.framebuffer([self.relief])
        self.beads = ctx.program(
            vertex_shader=(HERE / "beads.vert").read_text(),
            fragment_shader=(HERE / "beads.frag").read_text(),
        )
        self.points = ctx.buffer(
            reserve=drops(self.seeds, np.zeros(5)).nbytes, dynamic=True
        )
        self.spray = ctx.vertex_array(
            self.beads, [(self.points, "2f 2f 1f /i", "centre", "radii", "depth")]
        )

    def draw(self, k, state):
        wet = BEGIN <= k < END
        if wet:
            self.points.write(drops(self.seeds, state[20:]).tobytes())
            self.atlas.use()
            self.atlas.clear()
            # A depth maximum forms a continuous contact patch at overlapping menisci.
            self.ctx.enable(gl.BLEND)
            self.ctx.blend_equation = gl.MAX
            try:
                self.spray.render(
                    gl.TRIANGLE_STRIP, vertices=4, instances=self.points.size // 20
                )
            finally:
                self.ctx.blend_equation = gl.FUNC_ADD
                self.ctx.disable(gl.BLEND)
            self.relief.use(8)
            self.house["water"] = 8
            self.house["humidity"].value = tuple(state[21:25])
            self.last = -2 if k == BEGIN else self.last
        elif k == END:
            self.last = -2
        self.house["rain"] = wet
        return super().draw(k, state)


if __name__ == "__main__":
    render(options(__doc__, 156), 7, score_glass, Rain)
