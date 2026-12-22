#!/usr/bin/env python3
"""The Bell Foundry. The bell is never seen: only its modes, standing in a pool of the metal it will be cast from."""

import os

import numpy as np
from lab import RATE, STEP, ease, look_at, put, shoot
from scipy.special import jv

DRAFT = bool(
    os.environ.get("LAB_DRAFT")
)  # coarse and short, for looking at cameras without a graphics card
WARM = 60 if DRAFT else 260
SHOTS = [  # bar, azimuth, elevation, distance, fov, aperture, drift, aim radius
    (0, 40, 21, 1.85, 34, 0.012, 12, 0.3),
    (4, 0, 89, 1.15, 46, 0.0, 30, 0),
    (8, 110, 30, 0.75, 50, 0.01, -26, 0.2),
    (12, 200, 18, 1.3, 36, 0.016, 12, 0.4),
    (16, 300, 40, 2.0, 32, 0.008, 24, 0),
    (20, 60, 26, 0.62, 58, 0.012, -30, 0.45),
    (24, 0, 89, 0.8, 50, 0.0, -60, 0.3),
    (28, 150, 21, 1.5, 32, 0.012, 22, 0.1),
    (32, 250, 46, 1.0, 50, 0.006, -44, 0),
    (36, 20, 17, 0.95, 46, 0.014, 24, 0.5),
    (40, 0, 89, 1.2, 46, 0.0, 24, 0),
    (44, 100, 60, 0.9, 54, 0.004, 44, 0.2),
    (48, 330, 15, 2.6, 26, 0.01, -14, 0),
    (52, 190, 25, 0.58, 62, 0.012, 32, 0.4),
    (56, 70, 89, 2.3, 44, 0.0, -50, 0),
    (60, 0, 31, 0.8, 56, 0.01, 54, 0),
    (64, 280, 20, 1.65, 30, 0.014, 18, 0.3),
    (68, 140, 89, 0.7, 54, 0.0, 50, 0.35),
    (72, 10, 23, 0.7, 50, 0.014, -30, 0.3),
    (76, 0, 50, 1.2, 52, 0.006, 64, 0),
    (80, 220, 19, 1.0, 44, 0.012, 26, 0.3),
    (84, 90, 89, 1.3, 50, 0.0, 90, 0),
    (88, 320, 28, 0.62, 60, 0.012, -34, 0.35),
    (92, 40, 22, 1.7, 34, 0.01, 24, 0),
    (96, 0, 89, 2.9, 44, 0.0, 10, 0),
]
BELL = ("left", "right", "bronze", "press", "stack", "slag", "wheelroom", "hall")


class Melt:
    N = 256 if DRAFT else 1024

    def __init__(self, stage, song, spp):
        self.s, self.song, self.spp = stage, song, spp
        ctx = stage.ctx
        self.sim, self.view = stage.compute("melt_sim.glsl"), stage.compute("melt.glsl")
        self.throw = stage.compute("sparks.glsl")
        self.pool = [ctx.texture((self.N, self.N), 4, dtype="f4") for _ in range(2)]
        for t in self.pool:
            t.repeat_x = t.repeat_y = False
        x = np.linspace(0, 60, 2048)
        table = np.array([jv(m, x) for m in range(16)], "f4")
        self.bessel = ctx.texture((2048, 16), 1, table.tobytes(), dtype="f4")
        self.bessel.filter = (9729, 9729)
        self.bessel.repeat_x = self.bessel.repeat_y = False
        self.sparks = ctx.texture((stage.w, stage.h), 1, dtype="u4")
        self.acc = stage.hdr(stage.w, stage.h, kind="f4")
        t = self.t = np.arange(song.frames) * STEP
        self.bar = t / song.bar
        self.voices = [song.hits(v) for v in BELL]
        self.big = song.hits("boot", "anvil", "weight")
        self.snare = song.hits("snare")
        self.kick, self.hot = (
            song.pulse(self.big, t, 0.14),
            song.pulse(self.snare, t, 0.10),
        )
        self.sub, self.level = (
            song.level(32, 100, t, 0.1),
            song.level(100, 6000, t, 0.3),
        )
        self.calm = ease(39.9, 41, self.bar) * (1 - ease(47.5, 48, self.bar))
        self.done = None

    def where(self, i, key):
        a = i * 2.39996 + key * 0.5236
        r = 0.12 + 0.62 * ((i * 0.61803) % 1)
        return r * np.cos(a), r * np.sin(a)

    def blows(self, k):
        """Strikes that land inside this picture."""
        lo, hi = self.t[k], self.t[k] + STEP
        hit = np.zeros((8, 4), "f4")
        n = 0
        for h, size, power in ((self.big, 0.075, -0.16), (self.snare, 0.05, 0.13)):
            for j in np.nonzero((h[:, 0] >= lo) & (h[:, 0] < hi))[0][:4]:
                x, z = self.where(j, h[j, 2])
                hit[n] = x, z, size, power * h[j, 3] / 127
                n += 1
        return hit

    def step(self, k):
        hit = self.blows(k)
        for j in range(6):
            self.pool[0].use(0)
            self.pool[1].bind_to_image(0, False, True)
            put(
                self.sim,
                prev=0,
                tick=j,
                start=0,
                dt=0.86,
                drag=0.006,
                freeze=0.0035 * (1 + 1.4 * self.calm[k]),
                swirl=0.9,
                pour=float(0.10 * self.kick[k] * (1 - self.calm[k])),
                clock=float(k / 60),
                hit=hit if j == 0 else hit * [1, 1, 1, 0],
            )
            self.s.run(self.sim, self.N, self.N)
            self.pool.reverse()

    def advance(self, k):
        if self.done is None or k < self.done or k > self.done + 700:
            self.pool[1].bind_to_image(0, False, True)
            put(self.sim, start=1)
            self.s.run(self.sim, self.N, self.N)
            self.pool.reverse()
            self.done = max(0, k - WARM) - 1
        while self.done < k:
            self.done += 1
            self.step(self.done)

    def standing(self, k):
        now = self.t[k] + STEP / 2
        out = np.zeros((8, 4), "f4")
        for i, v in enumerate(self.voices):
            age, off, key, vel, _ = (float(x[0]) for x in self.song.latest(v, now))
            key = int(round(key))
            m = (key * 5 + i) % 9 + (2 if i % 2 else 0)
            kr = 7 + 0.62 * max(0, key - 24)
            env = (
                vel
                * np.exp(-age / 0.55)
                * min(1, age / 0.03)
                * (np.exp(-max(off, 0) / 0.18))
            )
            beat = np.cos(2 * np.pi * (5.0 + 0.09 * (key % 12)) * age)
            out[i] = m, min(kr, 58), 0.62 * env * beat, i * 0.7 + 0.12 * now / RATE
        return out

    def draw(self, k):
        self.advance(k)
        s, bar = self.s, self.bar[k]
        i = max(j for j, x in enumerate(SHOTS) if x[0] <= bar)
        start, az, el, dist, fov, ap, drift, ar = SHOTS[i]
        end = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else self.song.bars
        u = (bar - start) / (end - start)
        a, e = np.radians(az + drift * (u - 0.5)), np.radians(el)
        aim = np.array([ar * np.cos(a), 0.0, ar * np.sin(a)])
        eye = aim + dist * (1 - 0.07 * u) * np.array(
            [np.cos(a) * np.cos(e), np.sin(e), np.sin(a) * np.cos(e)]
        )
        cam = look_at(eye, aim)
        now = self.t[k]
        rows = np.concatenate([self.big, self.snare])
        near = np.nonzero((rows[:, 0] <= now) & (rows[:, 0] > now - 1.5 * RATE))[0]
        near = near[np.argsort(-rows[near, 0])][:16]
        throw = np.zeros((16, 4), "f4")
        for n, j in enumerate(near):
            g, snare = (j, 0) if j < len(self.big) else (j - len(self.big), 1)
            x, z = self.where(g, rows[j, 2])
            throw[n] = (
                x,
                z,
                (now - rows[j, 0]) / RATE,
                (0.30 + 0.45 * snare) * (rows[j, 3] / 127) ** 2,
            )
        lens = 1 / np.tan(np.radians(fov / 2))
        self.sparks.bind_to_image(1, True, True)
        put(
            self.throw,
            throw_=throw,
            eye=tuple(eye),
            cam=cam,
            lens=lens,
            shutter=0.012,
            gravity=6.5,
            focus=dist,
            aperture=ap,
        )
        s.run(self.throw, 24000, 1, group=256)
        self.pool[0].use(0)
        self.bessel.use(1)
        self.acc.bind_to_image(0, True, True)
        th = 0.35 * bar
        put(
            self.view,
            pool=0,
            bessel=1,
            frame=k,
            spp=self.spp,
            eye=tuple(eye),
            cam=cam,
            lens=lens,
            focus=dist * 0.98,
            aperture=ap,
            mode=self.standing(k),
            tall=0.15,
            fire=1.5 + 0.9 * self.kick[k],
            kiln=0.7 + 0.9 * self.level[k],
            rimHot=1.0,
            bead=(
                0.45 * np.cos(th),
                0.20 + 0.05 * self.sub[k],
                0.45 * np.sin(th),
                0.05,
            ),
            glowAir=0.0,
        )
        for j in range(self.spp):
            put(self.view, sample_=j)
            s.run(self.view, s.w, s.h)
            s.pace(j)
        gate = float(ease(0, 0.05, bar) * (1 - ease(99.0, 99.95, bar)))
        return s.finish(
            k,
            self.acc,
            gate=gate,
            clean=0.04,
            exposure=1.0,
            contrast=1.2,
            saturation=1.28,
            glow=0.10,
        )


if __name__ == "__main__":
    shoot(4, Melt, __doc__)
