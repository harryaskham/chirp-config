#!/usr/bin/env python3
"""The Hounds Are In. Four million hunters with no eyes, following chemistry across a wet plate."""

import numpy as np
from lab import STEP, ease, look_at, put, shoot

W, H = 2560, 1440
AGENTS = 256 * 16384
# bar, look-at lure (or None = plate centre), azimuth, elevation deg, distance, fov, aperture, drift, light table
SHOTS = [
    (0, 0, 20, 35, 0.63, 30, 0.0027, 14, 0.0),
    (4, None, 80, 58, 1.95, 36, 0.0018, 10, 0.2),
    (8, 1, 140, 30, 0.48, 30, 0.0032, -16, 0.0),
    (12, None, 0, 90, 1.72, 40, 0.0, 12, 1.0),
    (16, 2, 250, 33, 0.71, 28, 0.0032, 18, 0.1),
    (22, None, 300, 39, 1.61, 40, 0.0018, -14, 0.0),
    (28, None, 40, 28, 1.15, 46, 0.0027, 26, 0.0),
    (34, 3, 110, 36, 0.57, 30, 0.0032, 14, 0.5),
    (40, None, 200, 78, 1.55, 40, 0.0, 30, 1.0),
    (44, 0, 10, 29, 0.46, 28, 0.0036, -20, 0.0),
    (48, None, 160, 41, 1.72, 38, 0.0018, 16, 0.1),
    (54, 1, 280, 31, 0.52, 32, 0.0036, 22, 0.0),
    (60, None, 60, 90, 1.95, 40, 0.0, -24, 1.0),
    (64, 2, 330, 34, 0.8, 30, 0.0027, -10, 0.6),
    (72, None, 100, 26, 1.03, 42, 0.0036, 12, 0.35),
    (80, None, 180, 50, 2.3, 32, 0.0014, 6, 0.1),
    (84, 3, 230, 30, 0.48, 30, 0.0036, 18, 0.0),
    (90, None, 20, 40, 1.61, 40, 0.0018, -20, 0.2),
    (96, None, 270, 90, 1.49, 42, 0.0, 40, 1.0),
    (100, 0, 70, 29, 0.44, 30, 0.004, 20, 0.0),
    (106, None, 320, 35, 1.38, 44, 0.0023, -26, 0.1),
    (112, 1, 190, 31, 0.48, 30, 0.0036, -18, 0.0),
    (116, None, 120, 29, 1.26, 50, 0.0027, 34, 0.0),
    (122, None, 0, 88, 1.84, 42, 0.0, -30, 1.0),
    (128, 2, 40, 31, 0.57, 32, 0.0036, 22, 0.1),
    (132, None, 240, 40, 1.95, 36, 0.0018, 12, 0.3),
    (136, None, 240, 60, 2.53, 32, 0.0009, 6, 0.6),
]
VOICES = (
    "fence",
    "wire",
    "throat",
    "collar",
    "winch",
    "rasp",
    "plate",
    "ratchet",
    "pack",
    "howl",
    "hound",
    "wolf",
)


class Hunt:
    def __init__(self, stage, song, spp):
        self.s, self.song, self.spp = stage, song, spp
        ctx = stage.ctx
        self.move = stage.compute("hunt_agents.glsl")
        self.mix = stage.compute("hunt_diffuse.glsl")
        self.view = stage.compute("hunt_view.glsl")
        self.agents = ctx.buffer(reserve=AGENTS * 16)
        self.drop = ctx.texture_array((W, H, 3), 1, dtype="u4")
        self.scent = [ctx.texture((W, H), 4, dtype="f2") for _ in range(2)]
        for t in self.scent:
            t.repeat_x = t.repeat_y = True
        self.acc = stage.hdr(stage.w, stage.h, kind="f4")
        t = self.t = np.arange(song.frames) * STEP
        self.bar = t / song.bar
        self.voices = [song.hits(v) for v in VOICES]
        self.heel, self.snap = (
            song.pulse(song.hits("heel"), t, 0.09),
            song.pulse(song.hits("snap"), t, 0.05),
        )
        self.level = song.level(60, 6000, t, 0.25)
        self.sub = song.level(32, 100, t, 0.1)
        # The lures only move when their voice is played.
        self.run = [song.drive(v, t, 0.10) for v in self.voices]
        self.calm = ease(69, 73, self.bar) * (1 - ease(83.7, 84, self.bar))
        self.end = ease(136, 139.8, self.bar)
        self.done = None

    def lures(self, k):
        out = []
        for i, r in enumerate(self.run):
            a = i * 2.39996 + 0.050 * r[k] * (1 if i % 2 else -1)
            q = 0.17 + 0.27 * (0.5 + 0.5 * np.sin(i * 1.7 + 0.021 * r[k]))
            out.append(
                ((0.5 + q * np.cos(a) * 0.95) * W, (0.5 + q * np.sin(a) * 1.35) * H)
            )
        return np.array(out)

    def step(self, k, start=False):
        ctx = self.s.ctx
        at = self.lures(k)
        lure, bait = np.zeros((12, 4), "f4"), np.zeros((12, 4), "f4")
        lure[:, :2] = bait[:, :2] = at
        now = float(self.t[k])
        for i, v in enumerate(self.voices):
            age, _, key, vel, _ = (float(x[0]) for x in self.song.latest(v, now))
            lure[i, 2] = 26 + 1.1 * (84 - min(key, 84))
            lure[i, 3] = vel if age < 1.6 / 60 else 0
            bait[i, 2] = 30
            bait[i, 3] = 1.3 * vel * np.exp(-age / 0.35)
        quiet, end = self.calm[k], self.end[k]
        go = (1 - 0.72 * quiet) * (1 - 0.93 * end)
        self.agents.bind_to_storage_buffer(0)
        ticks = 1 if start else 3
        for j in range(ticks):
            put(
                self.move,
                scent=0,
                tick=k * 3 + j,
                start=int(start),
                lure=lure,
                pace=(
                    go * (1.1 + 2.4 * self.heel[k]),
                    go * (1.5 + 1.8 * self.level[k]),
                    11.0 + 9 * self.sub[k],
                    0.46,
                ),
                will=(0.42, 0.9, 0.10 + 0.5 * quiet, 0.10 * self.snap[k] * (j == 0)),
                wind=(0.0, 0.0),
            )
            self.drop.bind_to_image(0, True, True)
            self.scent[0].use(0)
            self.s.run(self.move, AGENTS, 1, group=256)
            if start:
                return
            self.scent[1].bind_to_image(1, False, True)
            put(
                self.mix,
                scent=0,
                keep=(0.905, 0.93, 0.90, 0.95),
                weight=0.62,
                spread=0.42,
                bait=bait * [1, 1, 1, j == 0],
            )
            self.s.run(self.mix, W, H)
            self.scent.reverse()
        ctx.memory_barrier()

    def advance(self, k):
        if self.done is None or k < self.done or k > self.done + 900:
            first = max(0, k - 420)
            for t in self.scent:
                t.write(bytes(W * H * 8))
            self.drop.write(bytes(W * H * 12))
            self.step(first, True)
            self.done = first - 1
        while self.done < k:
            self.done += 1
            self.step(self.done)
            if self.done % 40 == 0:
                self.s.ctx.finish()

    def draw(self, k):
        self.advance(k)
        s, bar = self.s, self.bar[k]
        self.scent[0].build_mipmaps()
        self.scent[0].filter = (9987, 9729)
        i = max(j for j, x in enumerate(SHOTS) if x[0] <= bar)
        start, who, az, el, dist, fov, ap, drift, table = SHOTS[i]
        end = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else self.song.bars
        u = (bar - start) / (end - start)
        plate = np.array([3.2, 1.8])
        if who is None:
            c = plate / 2
        else:  # follow the lure, slightly late
            back = [self.lures(max(0, k - d))[who] for d in range(0, 48, 4)]
            c = np.mean(back, 0) / (W, H) * plate
        aim = np.array([c[0], 0.01, c[1]])
        a, e = np.radians(az + drift * (u - 0.5)), np.radians(min(el, 89.5))
        d = dist * (0.92 - 0.26 * u)
        eye = aim + d * np.array(
            [np.cos(a) * np.cos(e), np.sin(e), np.sin(a) * np.cos(e)]
        )
        la = np.radians(az + 118)
        lamp = np.array([np.cos(la), 0.34, np.sin(la)])
        lamp /= np.linalg.norm(lamp)
        self.scent[0].use(0)
        self.acc.bind_to_image(0, True, True)
        b = self.lures(k)[8] / (W, H) * plate
        put(
            self.view,
            scent=0,
            frame=k,
            spp=self.spp,
            eye=tuple(eye),
            cam=look_at(eye, aim),
            lens=1 / np.tan(np.radians(fov / 2)),
            focus=float(d),
            aperture=ap,
            plate=tuple(plate),
            tall=0.036 + 0.022 * self.sub[k],
            table=table * (0.8 + 0.6 * self.heel[k]),
            lamp=(1 - 0.55 * table) * (0.85 + 1.0 * self.snap[k]),
            charge=1.6 + 2.2 * self.snap[k],
            lampDir=tuple(lamp),
            skin=(0.93, 0.70, 0.07),
            prey=(0.80, 0.86, 0.90),
            spark=(1.0, 0.55, 0.10),
            bead=(b[0], 0.05, b[1], 0.018),
        )
        for j in range(self.spp):
            put(self.view, sample_=j)
            s.run(self.view, s.w, s.h)
            s.pace(j)
        s.ctx.finish()
        self.scent[0].filter = (9729, 9729)
        gate = float(ease(0, 0.05, bar) * (1 - ease(139.4, 139.95, bar)))
        return s.finish(
            k,
            self.acc,
            gate=gate,
            clean=0.045,
            exposure=1.35,
            contrast=1.15,
            saturation=1.1,
        )


if __name__ == "__main__":
    shoot(3, Hunt, __doc__)
