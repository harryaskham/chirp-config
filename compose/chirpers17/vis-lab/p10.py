#!/usr/bin/env python3
"""The Last Machine. It has no parts, only a rule, and it takes one step each time it is struck."""

import numpy as np
from lab import RATE, STEP, ease, look_at, put, shoot

N = 128


def mask(*n):
    return sum(1 << i for i in n)


# survive, born, states, face neighbours only, seed, generations per strike
RULES = {
    "crystal": (mask(*range(7)), mask(1, 3), 1, 1, 1, 1),
    "girders": (mask(*range(7)), mask(1, 3), 1, 1, 3, 1),
    "spires": (mask(*range(7)), mask(1), 1, 1, 6, 1),
    "cluster": (mask(*range(7)), mask(1, 3, 5), 1, 1, 2, 1),
    "caves": (mask(*range(13, 27)), mask(13, 14, 17, 18, 19), 1, 0, 5, 1),
    "shell": (mask(*range(7)), mask(1, 4), 1, 1, 4, 1),
    "lace": (mask(0, 1, 2, 3, 4), mask(1, 3), 2, 1, 3, 1),
    "boil": (mask(*range(12, 27)), mask(13, 14, 15, 17, 18, 19), 3, 0, 5, 1),
}
PLAN = {  # section: rule
    "catch": "crystal",
    "piston": "girders",
    "anvil": "shell",
    "crown": "spires",
    "stall": "caves",
    "floor": "lace",
    "crush": "cluster",
    "socket": "girders",
    "signal": "crystal",
    "return": "spires",
    "crownfall": "boil",
    "shear": "lace",
    "end": "crystal",
}
SHOTS = [  # yaw, pitch, roll, fov, pan, path offset x, y
    (0, 0, 0, 66, 0, 0, 0),
    (26, 8, 8, 58, -20, 0.05, -0.04),
    (90, 4, 0, 62, 16, 0, 0),
    (0, 40, 0, 74, 20, 0, -0.05),
    (-18, -10, -10, 70, 24, -0.05, 0.03),
    (0, 0, 35, 82, 0, 0, 0),
    (180, 0, 0, 54, 0, 0, 0),
    (-60, 22, 5, 56, 30, 0.04, 0),
    (12, -38, 0, 66, -14, 0, 0.05),
]


class Machine:
    def __init__(self, stage, song, spp):
        self.s, self.song, self.spp = stage, song, spp
        self.rule, self.pool = (
            stage.compute("cell_step.glsl"),
            stage.compute("cell_coarse.glsl"),
        )
        self.view = stage.compute("cell_view.glsl")
        ctx = stage.ctx
        self.grid = [ctx.texture3d((N, N, N), 4, dtype="f2") for _ in range(2)]
        self.coarse = ctx.texture3d((N // 4,) * 3, 1, dtype="f1")
        for g in (*self.grid, self.coarse):
            g.filter = (9728, 9728)
        self.acc = stage.hdr(stage.w, stage.h, kind="f4")
        t = self.t = np.arange(song.frames) * STEP
        self.bar = t / song.bar
        hits = (
            song.hits("boot", "crack", "slap")
            if "slap" in song.events
            else song.hits("boot", "crack")
        )
        # Merge strikes nearer than 70 ms: one blow, one generation.
        s = hits[:, 0]
        self.strikes = s[np.concatenate([[True], np.diff(s) > 0.07 * RATE])]
        self.kick, self.level = song.pulse(hits, t, 0.10), song.level(100, 6000, t, 0.3)
        self.sub = song.level(32, 100, t, 0.1)
        self.sections = [
            (x["start"], x["name"], x["bars"]) for x in song.cue["sections"]
        ]
        self.state = None
        bar = self.bar
        self.z = np.cumsum(0.0035 + 0.0075 * self.level + 0.010 * self.kick) * 1.0
        self.close = ease(124, 131.5, bar)

    def advance(self, k):
        now = self.t[k] + STEP * 0.5
        a = max(i for i, x in enumerate(self.sections) if x[0] <= now)
        start, name, _ = self.sections[a]
        live, born, states, faces, seed, each = RULES[PLAN[name]]
        own = self.strikes[(self.strikes >= start - 480) & (self.strikes <= now)]
        clock = lambda x: float((x - start) / RATE)
        if self.state is None or self.state[0] != a or self.state[1] > len(own):
            self.grid[1].bind_to_image(0, False, True)
            put(self.rule, src=0, seedKind=seed, now=0.0)
            self.run3(self.rule, N)
            self.grid.reverse()
            self.state = [a, 0]
        put(
            self.rule,
            src=0,
            seedKind=0,
            live=live,
            born=born,
            faces=faces,
            states=float(states),
        )
        while self.state[1] < len(own):
            for _ in range(each):
                self.grid[0].use(0)
                self.grid[1].bind_to_image(0, False, True)
                put(self.rule, now=clock(own[self.state[1]]), gen=self.state[1])
                self.run3(self.rule, N)
                self.grid.reverse()
            self.state[1] += 1
        return clock(now), name, a

    def run3(self, prog, n):
        self.s.run(prog, n, n, -(-n // 8))

    def draw(self, k):
        now, _, a = self.advance(k)
        s, bar = self.s, self.bar[k]
        self.grid[0].use(0)
        self.coarse.bind_to_image(0, False, True)
        put(self.pool, src=0, now=now)
        self.run3(self.pool, N // 4)
        self.coarse.use(1)
        i = int(bar // 4)
        yaw, pitch, roll, fov, pan, px, py = SHOTS[(i * 4 + a) % len(SHOTS)]
        u = bar / 4 % 1
        yaw, pitch = np.radians(yaw + pan * (u - 0.5)), np.radians(pitch)
        # The seeds sit at the middle of each tile; the line runs along the tile corners, the last place to close.
        eye = np.array([1.0 + px, 1.0 + py, self.z[k] % 2.0])
        eye[:2] += 0.004 * self.kick[k] * np.array([np.sin(k * 2.2), np.cos(k * 1.8)])
        way = np.array(
            [np.sin(yaw) * np.cos(pitch), np.sin(pitch), np.cos(yaw) * np.cos(pitch)]
        )
        th = np.radians(38 + 9 * a)
        sun = np.array([np.cos(th) * 0.55, 0.62, np.sin(th)])
        sun /= np.linalg.norm(sun)
        self.acc.bind_to_image(0, True, True)
        warm = (np.sin(a * 1.9) + 1) / 2
        dim = 1 - 0.9 * self.close[k]
        put(
            self.view,
            cells=0,
            coarse=1,
            frame=k,
            spp=self.spp,
            eye=tuple(eye),
            cam=look_at(eye, eye + way, np.radians(roll) * (1 - 0.5 * u)),
            lens=1 / np.tan(np.radians(fov / 2)),
            focus=0.9,
            aperture=0.003,
            now=now,
            fog=0.10,
            heat=float(1.6 + 5.0 * self.kick[k]),
            sunDir=tuple(sun),
            sunInk=tuple(
                np.array([0.72 + 0.28 * warm, 0.80, 1.0 - 0.35 * warm]) * 9.0 * dim
            ),
            gone=0.0,
            path=(1.0, 1.0),
            bore=0.11,
            skyTop=tuple(np.array([0.05, 0.085, 0.16]) * dim),
            skyLow=tuple(np.array([0.13, 0.15, 0.19]) * dim),
            hot=(1.0, 0.20, 0.035),
            bead=(1.0, 1.0, eye[2] + 0.42, 0.018),
        )
        for j in range(self.spp):
            put(self.view, sample_=j)
            s.run(self.view, s.w, s.h)
            s.ctx.finish()
        gate = float(ease(0, 0.03, bar) * (1 - ease(131.3, 131.95, bar)))
        return s.finish(
            k,
            self.acc,
            gate=gate,
            exposure=1.7,
            contrast=1.2,
            saturation=1.1,
            glow=0.11,
        )


if __name__ == "__main__":
    shoot(10, Machine, __doc__)
