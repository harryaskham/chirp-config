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
PLAN = {  # section: rules, one a phrase
    "catch": ("crystal", "girders"),
    "piston": ("girders", "cluster"),
    "anvil": ("shell", "crystal"),
    "crown": ("spires", "girders"),
    "stall": ("caves",),
    "floor": ("girders", "crystal"),
    "crush": ("cluster", "shell"),
    "socket": ("girders", "spires"),
    "signal": ("crystal", "caves"),
    "return": ("spires", "girders"),
    "crownfall": ("boil", "crystal"),
    "shear": ("lace", "cluster"),
    "end": ("crystal", "girders"),
}
COLD = ("stall", "signal", "socket")
HEAD = (4, 15, 9, 19)  # generations already run when a phrase opens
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
        self.far = ctx.texture3d((N // 16,) * 3, 1, dtype="f1")
        self.pool2 = stage.compute("cell_far.glsl")
        for g in (*self.grid, self.coarse, self.far):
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
        # A new machine every four bars. It never gets to finish.
        phrase = int((now - start) / self.song.bar // 4)
        start += phrase * 4 * self.song.bar
        rules = PLAN[name]
        live, born, states, faces, seed, _ = RULES[rules[phrase % len(rules)]]
        own = self.strikes[(self.strikes >= start - 480) & (self.strikes <= now)]
        head = HEAD[(phrase + a) % len(HEAD)]

        def clock(x):
            return float((x - start) / RATE)

        def grow(at, gen):
            self.grid[0].use(0)
            self.grid[1].bind_to_image(0, False, True)
            put(self.rule, now=at, gen=gen)
            self.run3(self.rule, N)
            self.grid.reverse()

        fresh = (
            self.state is None
            or self.state[0] != (a, phrase)
            or self.state[1] > len(own)
        )
        if fresh:
            put(self.rule, src=0, seedKind=seed)
            grow(-9.0, 0)
            self.state = [(a, phrase), 0]
        put(
            self.rule,
            src=0,
            seedKind=0,
            live=live,
            born=born,
            faces=faces,
            states=float(states),
        )
        if fresh:
            for i in range(head):
                grow(-3.0, i)
        while self.state[1] < len(own):
            grow(clock(own[self.state[1]]), head + self.state[1])
            self.state[1] += 1
        return clock(now), name, a

    def run3(self, prog, n):
        self.s.run(prog, n, n, -(-n // 8))

    def draw(self, k):
        now, name, a = self.advance(k)
        s, bar = self.s, self.bar[k]
        self.grid[0].use(0)
        self.coarse.bind_to_image(0, False, True)
        put(self.pool, src=0, now=now)
        self.run3(self.pool, N // 4)
        self.coarse.use(1)
        self.far.bind_to_image(0, False, True)
        put(self.pool2, src=1)
        self.run3(self.pool2, N // 16)
        self.far.use(2)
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
            far_=2,
            frame=k,
            spp=self.spp,
            eye=tuple(eye),
            cam=look_at(eye, eye + way, np.radians(roll) * (1 - 0.5 * u)),
            lens=1 / np.tan(np.radians(fov / 2)),
            focus=0.9,
            aperture=0.003,
            now=now,
            fog=0.065,
            heat=float(1.6 + 5.0 * self.kick[k]),
            sunDir=tuple(sun),
            sunInk=tuple(
                np.array([0.72 + 0.28 * warm, 0.80, 1.0 - 0.35 * warm]) * 9.0 * dim
            ),
            gone=0.0,
            path=(1.0, 1.0),
            bore=0.11,
            lamp=(
                1.0 + 0.05 * np.sin(bar * 1.7),
                1.0 + 0.05 * np.cos(bar * 1.3),
                eye[2] + 0.75 + 0.25 * np.sin(bar * 0.8),
                0.03,
            ),
            lampInk=tuple(
                np.array([0.85, 0.93, 1.0] if name not in COLD else [1.0, 0.72, 0.42])
                * (0.26 + 0.85 * self.kick[k])
            ),
            skyTop=tuple(np.array([0.05, 0.085, 0.16]) * dim),
            skyLow=tuple(np.array([0.13, 0.15, 0.19]) * dim),
            hot=(0.05, 0.42, 1.0) if name in COLD else (1.0, 0.20, 0.035),
            bead=(1.0, 1.0, eye[2] + 0.42, 0.018),
        )
        for j in range(self.spp):
            put(self.view, sample_=j)
            s.run(self.view, s.w, s.h)
            s.pace(j)
        gate = float(ease(0, 0.03, bar) * (1 - ease(131.3, 131.95, bar)))
        return s.finish(
            k,
            self.acc,
            gate=gate,
            clean=0.028,
            lone=0.7,
            exposure=1.7,
            contrast=1.2,
            saturation=1.1,
            glow=0.11,
        )


if __name__ == "__main__":
    shoot(10, Machine, __doc__)
