#!/usr/bin/env python3
"""Black Mass Transit. A line that runs through one endless building, in three."""

import numpy as np
from lab import RATE, STEP, ease, look_at, put, shoot

SHOTS = [  # bar, x, y, yaw, pitch, roll, fov, pan
    (0, 1.0, 0.55, 0, 4, 0, 58, 0),
    (8, 1.0, 0.16, 6, 10, 0, 64, 10),
    (12, 1.30, 0.9, -28, 2, 4, 50, 14),
    (16, 1.0, 0.8, 0, 28, 0, 78, 0),
    (20, 0.72, 0.30, 24, 6, -5, 56, -16),
    (24, 1.0, 0.75, 0, 0, 0, 46, 0),
    (32, 1.2, 0.14, -14, 14, 6, 68, 20),
    (36, 1.0, 0.5, 90, 4, 0, 62, 20),
    (40, 1.0, 1.0, 0, 3, 0, 52, 0),
    (48, 0.8, 0.5, 34, 18, -4, 58, -30),
    (52, 1.0, 0.95, 0, 52, 0, 84, 0),
    (56, 1.0, 0.12, 0, 7, 0, 60, 6),
    (60, 1.3, 1.2, -40, -14, 8, 58, 24),
    (64, 1.0, 0.7, 180, 4, 0, 60, 0),
    (68, 1.0, 0.35, -8, 5, 0, 44, 10),
    (72, 1.0, 0.6, 0, 0, 22, 70, 0),
    (78, 0.75, 0.22, 16, 8, -12, 62, -10),
    (84, 1.0, 0.85, 0, 2, 0, 50, 0),
    (92, 1.1, 1.3, -60, -10, 6, 56, 40),
    (100, 1.0, 0.5, 0, 6, 0, 42, 0),
    (106, 1.0, 1.0, 0, 70, 0, 72, 30),
    (112, 1.0, 0.13, 0, 9, 0, 66, 0),
    (118, 1.28, 0.8, -26, 4, 6, 54, 18),
    (124, 1.0, 0.8, 0, 0, -18, 64, 0),
    (128, 1.0, 1.1, 0, 30, 0, 72, 0),
    (134, 0.75, 0.4, 30, 8, -6, 56, -24),
    (140, 1.0, 0.6, 90, 6, 0, 64, 30),
    (144, 1.0, 0.95, 0, 0, 0, 48, 0),
]
VOICES = ("iron", "rust", "traction", "chapel", "wheel", "cinder", "boiler", "bogie")
INKS = {
    "ticket": ((1.0, 0.62, 0.22), (0.25, 0.45, 1.0), (0.9, 0.2, 0.1)),
    "hymn": ((1.0, 0.75, 0.35), (0.65, 0.12, 0.9), (0.2, 0.6, 1.0)),
    "tunnel": ((0.75, 1.0, 0.45), (0.05, 0.6, 0.5), (1.0, 0.55, 0.2)),
    "descent": ((0.45, 0.65, 1.0), (0.15, 0.25, 0.8), (0.8, 0.85, 1.0)),
    "ignition": ((1.0, 0.35, 0.12), (1.0, 0.08, 0.15), (1.0, 0.7, 0.3)),
    "summit": ((1.0, 0.82, 0.55), (0.35, 0.55, 1.0), (0.8, 0.2, 0.7)),
}


class Transit:
    def __init__(self, stage, song, spp):
        self.s, self.song, self.spp = stage, song, spp
        self.march = stage.compute("nave.glsl")
        self.acc = stage.hdr(stage.w, stage.h, kind="f4")
        t = self.t = np.arange(song.frames) * STEP
        bar = self.bar = t / song.bar
        self.hammer, self.piston = (
            song.pulse(song.hits("hammer"), t, 0.10),
            song.pulse(song.hits("piston"), t, 0.14),
        )
        self.sub, self.level = (
            song.level(32, 100, t, 0.12),
            song.level(100, 6000, t, 0.35),
        )
        self.calm = ease(83.9, 86, bar) * (1 - ease(111.9, 112, bar))
        self.dark = ease(99.9, 101, bar) * (1 - ease(111.9, 112, bar))
        go = 0.022 * (0.45 + 1.0 * self.level) + 0.026 * self.piston
        self.z = np.cumsum(go * (1 - 0.72 * self.calm) * (1 - ease(150, 155.8, bar)))
        self.push = song.drive(song.hits("piston"), t, 0.12)
        self.rows = [song.hits(v) for v in VOICES]

    def draw(self, k):
        s, bar = self.s, self.bar[k]
        name = next(
            x["name"]
            for x in reversed(self.song.cue["sections"])
            if x["start"] <= self.t[k] + 1
        )
        ink = INKS.get(name, INKS["ticket"] if bar < 40 else INKS["summit"])
        i = max(j for j, x in enumerate(SHOTS) if x[0] <= bar)
        start, x, y, yaw, pitch, roll, fov, pan = SHOTS[i]
        end = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else self.song.bars
        u = (bar - start) / (end - start)
        # In three: the car leans once a bar.
        lean = np.sin(2 * np.pi * bar)
        z = self.z[k]
        eye = np.array([x + 0.03 * lean, y + 0.012 * self.piston[k], z])
        yaw, pitch = np.radians(yaw + pan * (u - 0.5)), np.radians(pitch)
        way = np.array(
            [np.sin(yaw) * np.cos(pitch), np.sin(pitch), np.cos(yaw) * np.cos(pitch)]
        )
        now = self.t[k]
        train = np.zeros((12, 4), "f4")
        n = 0
        for v, h in enumerate(self.rows):
            hi = np.searchsorted(h[:, 0], now, "right")
            for j in range(max(0, hi - 2), hi):
                age = (now - h[j, 0]) / RATE
                life = h[j, 3] / 127 * np.exp(-age / 0.5)
                if life < 0.02 or n > 11:
                    continue
                lane = (0.72, 1.28, 0.86, 1.14)[(v + int(h[j, 2])) % 4]
                train[n] = (
                    z + 0.4 + (15 * age if v % 2 else 15 - 15 * age),
                    life,
                    2.2,
                    lane,
                )
                n += 1
        self.acc.bind_to_image(0, True, True)
        gate = float(ease(0, 0.1, bar) * (1 - ease(155.0, 155.95, bar)))
        dark = self.dark[k]
        mass = (
            1.06 + 0.10 * np.sin(bar / 13) + 0.035 * self.sub[k] + 0.05 * self.hammer[k]
        )
        put(
            self.march,
            frame=k,
            spp=self.spp,
            eye=tuple(eye),
            cam=look_at(eye, eye + way, np.radians(roll) + 0.035 * lean),
            lens=1 / np.tan(np.radians(fov / 2)),
            focus=3.0,
            aperture=0.006,
            inversion=float(mass),
            fog=0.075 + 0.05 * self.calm[k],
            lampOn=float((0.8 + 1.5 * self.hammer[k]) * (1 - 0.75 * dark)),
            windows=float(0.30 + 1.1 * self.level[k]) * (1 - 0.85 * dark),
            train=train,
            lampPos=(1.0 + 0.35 * np.sin(bar * 0.7), 1.45, z + 4.2, 0.07),
            inkA=ink[0],
            inkB=ink[1],
            inkC=ink[2],
            sky=tuple(np.array(ink[1]) * 0.03 + 0.003),
            bead=(1.0, 0.62, z + 2.6, 0.05),
        )
        for j in range(self.spp):
            put(self.march, sample_=j)
            s.run(self.march, s.w, s.h)
            s.ctx.finish()
        return s.finish(
            k,
            self.acc,
            gate=gate,
            exposure=2.9,
            contrast=1.24,
            saturation=1.12,
            glow=0.10,
        )


if __name__ == "__main__":
    shoot(7, Transit, __doc__)
