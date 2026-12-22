#!/usr/bin/env python3
"""Minefield Disco. A mirrored room with a mined floor; each voice owns its own squares."""

import numpy as np
from lab import STEP, ease, look_at, put, shoot

SHOTS = [  # bar, eye xyz, aim xyz, fov, aperture, travel xyz
    (0, (0, 0.2, 5.0), (0, 0.3, 0), 50, 0.01, (0, 0, -1.0)),
    (4, (3.6, -1.1, 3.6), (0, -0.4, 0), 52, 0.015, (-1.6, 0.2, 0.4)),
    (8, (0.4, 2.0, 1.2), (0, -1.6, 0), 78, 0.0, (0.5, 0.2, 0.4)),
    (12, (-4.2, -0.9, 1.0), (0.4, -0.5, 0), 44, 0.02, (0.8, 0.1, 1.6)),
    (16, (2.0, -0.2, -2.4), (0, 0.5, 0), 60, 0.01, (-0.8, 0.5, 0.2)),
    (20, (0.1, -1.25, 4.6), (0, -1.0, 0), 38, 0.03, (0.2, 0.1, -2.2)),
    (24, (-3.4, 0.9, -3.2), (0, -0.2, 0), 50, 0.012, (1.6, -0.4, 0.2)),
    (28, (0.0, 0.45, 1.75), (0, 0.45, 0), 58, 0.006, (0.7, 0.1, 0)),
    (32, (4.4, 1.6, 0.0), (0, -0.9, 0), 56, 0.012, (-1.0, -0.6, 1.8)),
    (36, (-1.4, -1.0, 2.2), (1.0, -0.9, -1.5), 46, 0.025, (0.9, 0.1, -0.6)),
    (40, (0, 2.1, 0.02), (0, -2, 0), 88, 0.0, (0, -0.9, 0)),
    (44, (3.2, 0.2, -3.6), (0, 0.1, 0), 52, 0.012, (-2.4, 0.2, 0.4)),
    (48, (-0.6, 0.7, 1.35), (0.1, 0.5, 0), 62, 0.008, (0.9, -0.2, 0.1)),
    (52, (0, -1.2, 5.2), (0, 0.6, 0), 58, 0.01, (0, 0.1, -1.6)),
    (56, (2.4, -0.6, 2.4), (0, 0.4, 0), 40, 0.012, (-0.3, 0.1, 0.3)),
    (60, (-4.6, 0.0, -0.4), (0, 0.2, 0), 36, 0.02, (0.6, 0.0, 0.5)),
    (64, (1.6, 1.4, 1.6), (-0.6, -1.4, -0.6), 64, 0.01, (-0.9, 0.2, 0.2)),
    (68, (0, 0.5, 1.6), (0, 0.45, 0), 50, 0.006, (-0.7, 0.4, 0)),
    (72, (-3.0, -1.15, 3.8), (0.6, -0.9, -0.6), 44, 0.025, (1.8, 0.0, -0.4)),
    (76, (4.0, 1.8, 3.0), (0, -0.5, 0), 56, 0.012, (-2.2, -0.4, 0.6)),
    (80, (0.2, 2.0, -1.4), (0, -1.4, 0), 80, 0.0, (-0.6, 0, 0.8)),
    (84, (-2.2, 0.1, -2.6), (0, 0.4, 0), 58, 0.01, (0.4, 0.5, 1.4)),
    (88, (4.7, -1.0, -1.2), (0, -0.8, 0.2), 40, 0.025, (-1.2, 0.1, 1.2)),
    (92, (0, 0.1, 5.2), (0, 0.2, 0), 46, 0.01, (0, 0, -1.8)),
    (96, (1.2, -0.9, -4.4), (0, -0.2, 0), 60, 0.012, (-1.8, 0.4, 0.3)),
    (100, (0, 2.1, 0.6), (0, -1.5, 0), 84, 0.0, (0.5, -0.5, -0.8)),
    (104, (-3.8, -0.4, 3.0), (0, 0.0, 0), 50, 0.015, (2.2, 0.3, 0.3)),
    (108, (0, 0.3, 3.4), (0, 0.45, 0), 44, 0.01, (0, 0, 0.9)),
]
INKS = [  # acid, sodium, cobalt … three at a time
    ((1.0, 0.02, 0.36), (0.02, 0.55, 1.0), (0.75, 1.0, 0.04)),
    ((1.0, 0.25, 0.01), (1.0, 0.0, 0.42), (0.18, 0.05, 1.0)),
    ((0.0, 1.0, 0.45), (0.05, 0.22, 1.0), (0.9, 0.0, 0.8)),
    ((1.0, 0.0, 0.05), (1.0, 0.55, 0.05), (1.0, 0.05, 0.5)),
]
VOICES = (
    "left",
    "right",
    "bass",
    "neon",
    "spring",
    "lead",
    "floor",
    "rotor",
    "stomp",
    "tread",
    "dragL",
    "soleplate",
)


class Hall:
    G = 16

    def __init__(self, stage, song, spp):
        self.s, self.song, self.spp = stage, song, spp
        self.march = stage.compute("hall.glsl")
        self.acc = stage.hdr(stage.w, stage.h, kind="f4")
        self.mines = stage.ctx.texture((self.G, self.G), 4, dtype="f4")
        self.mines.filter = (9728, 9728)
        t = self.t = np.arange(song.frames) * STEP
        bar = self.bar = t / song.bar
        self.kick, self.snare = (
            song.pulse(song.hits("kick"), t, 0.12),
            song.pulse(song.hits("snare", "clap"), t, 0.07),
        )
        self.hat, self.sub = (
            song.pulse(song.hits("hat"), t, 0.05),
            song.level(32, 100, t, 0.1),
        )
        self.air = song.level(2500, 12000, t, 0.08)
        shots = song.hits("kick", "snare")
        self.edgehits, self.fire = shots[:, 0], song.pulse(shots, t, 0.13)
        rng = np.random.default_rng(136)
        cells = rng.permutation(self.G**2)
        # Each voice owns a constellation of squares; its pitch picks which of them goes off.
        self.rows = []
        for i, v in enumerate(VOICES):
            h = song.hits(v)
            own = cells[i * 21 : (i + 1) * 21]
            pick = own[
                (h[:, 2].astype(int) * 5 + np.arange(len(h)) // 4 * 3) % len(own)
            ]
            self.rows.append((h, pick, (i * 0.27) % 1.0))
        self.black = ease(47.9, 48, bar) * (1 - ease(55.9, 56, bar))
        turn = 0.012 + 0.020 * self.kick + 0.006 * self.hat
        self.spin = np.cumsum(turn * (1 - 0.75 * self.black))

    def floor(self, k):
        now = self.t[k] + STEP * 0.3
        m = np.zeros((self.G**2, 4), "f4")
        m[:, 2] = np.arange(self.G**2) % 7 / 7
        for h, pick, hue in self.rows:
            hi = np.searchsorted(h[:, 0], now, "right")
            for j in range(max(0, hi - 26), hi):
                age = (now - h[j, 0]) / 48000
                if age > 1.6:
                    continue
                v = h[j, 3] / 127
                # Thrown up at once, falls, bounces once on its spring.
                y = (
                    v
                    * (np.exp(-age / 0.42) * abs(np.cos(age * 7.0)) ** 0.7)
                    * min(1, age / 0.016 + 0.3)
                )
                g = v * np.exp(-age / 0.16)
                c = pick[j]
                m[c, 0] = max(m[c, 0], 1.25 * y)
                if g > m[c, 1]:
                    m[c, 1], m[c, 2] = g, hue
        return m.reshape(self.G, self.G, 4)

    def draw(self, k):
        s, bar = self.s, self.bar[k]
        self.mines.write(self.floor(k).tobytes())
        i = max(j for j, x in enumerate(SHOTS) if x[0] <= bar)
        start, eye, aim, fov, ap, go = SHOTS[i]
        end = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else self.song.bars
        u = (bar - start) / (end - start)
        eye, aim = (
            np.array(eye, float) + (u - 0.3) * np.array(go, float),
            np.array(aim, float),
        )
        eye += 0.02 * self.kick[k] * np.array([np.sin(k * 2.2), np.cos(k * 1.9), 0])
        eye = np.clip(eye, [-5.3, -1.35, -5.3], [5.3, 2.2, 5.3])
        ink = INKS[
            (0, 0, 1, 1, 2, 0, 3, 2, 1, 0, 3, 2, 0, 3)[
                max(j for j, x in enumerate(self.edges) if x <= bar + 1e-6)
            ]
        ]
        black = self.black[k]
        self.mines.use(0)
        self.acc.bind_to_image(0, True, True)
        gate = float(ease(0, 0.02, bar) * (1 - ease(111.4, 111.5, bar)))
        put(
            self.march,
            mines=0,
            frame=k,
            spp=self.spp,
            eye=tuple(eye),
            cam=look_at(eye, aim, 0.06 * np.sin(i * 2.3 + u)),
            lens=1 / np.tan(np.radians(fov / 2)),
            focus=float(np.linalg.norm(aim - eye)) * 0.8,
            aperture=ap,
            room=(5.6, 2.4, 5.6),
            globe=(0.0, 0.45, 0.0, 0.78),
            spin=float(self.spin[k]),
            facets=26.0,
            gust=float(np.searchsorted(self.edgehits, self.t[k], "right")),
            beams=float((0.10 + 1.5 * self.fire[k]) * (1 - 0.6 * black)),
            smoke=1.0,
            strobe=float(self.snare[k] ** 2 * (1 - black) * 0.55),
            wash=float(0.35 + 0.5 * self.sub[k]) * (1 - 0.7 * black),
            shatter=float(0.10 * self.kick[k]),
            inkA=ink[0],
            inkB=ink[1],
            inkC=ink[2],
            bead=(1.7 * np.cos(bar * 0.4), 0.45, 1.7 * np.sin(bar * 0.4), 0.09),
        )
        for j in range(self.spp):
            put(self.march, sample_=j)
            s.run(self.march, s.w, s.h)
            s.pace(j)
        return s.finish(
            k,
            self.acc,
            gate=gate,
            clean=0.03,
            exposure=2.6,
            contrast=1.2,
            saturation=1.25,
            glow=0.12,
        )

    @property
    def edges(self):
        return [s["start"] / self.song.bar for s in self.song.cue["sections"]]


if __name__ == "__main__":
    shoot(6, Hall, __doc__)
