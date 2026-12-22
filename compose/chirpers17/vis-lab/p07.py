#!/usr/bin/env python3
"""Black Mass Transit. A line that runs through one endless building, in three."""

import numpy as np
from lab import RATE, STEP, ease, look_at, put, shoot

SHOTS = [  # bar, x, y, yaw, pitch, roll, fov, pan
    (0, 1.0, 0.55, 0, 4, 0, 58, 0),
    (8, 1.0, 0.14, 45, 9, 0, 70, 24),
    (12, 1.3, 0.9, -28, 2, 4, 50, 14),
    (16, 1.0, 0.8, 0, 30, 0, 82, 0),
    (20, 0.72, 0.3, 24, 6, -5, 56, -16),
    (24, 1.0, 0.75, 0, 0, 0, 42, 0),
    (28, 1.0, 0.62, -45, 2, 0, 66, -30),
    (32, 1.2, 0.12, -14, 14, 8, 72, 20),
    (36, 1.0, 0.5, 90, 4, 0, 66, 50),
    (40, 1.0, 1.0, 0, 3, 0, 50, 0),
    (44, 1.0, 0.9, 45, -16, 10, 74, 40),
    (48, 0.8, 0.5, 34, 18, -4, 58, -30),
    (52, 1.0, 0.5, 0, 58, 0, 88, 60),
    (56, 1.0, 0.11, 0, 7, 0, 64, 6),
    (60, 1.3, 1.2, -40, -14, 8, 58, 24),
    (64, 1.0, 0.7, 180, 4, 0, 60, 0),
    (68, 1.0, 0.35, -45, 4, -6, 60, 20),
    (72, 1.0, 0.6, 0, 0, 24, 74, 0),
    (76, 1.0, 1.15, 45, -24, 0, 78, -30),
    (80, 0.75, 0.2, 16, 8, -12, 64, -10),
    (84, 1.0, 0.85, 0, 2, 0, 46, 0),
    (88, 1.0, 0.3, -45, 16, 0, 72, 36),
    (92, 1.1, 1.3, -60, -10, 6, 58, 44),
    (96, 1.0, 0.13, 20, 8, 0, 70, -40),
    (100, 1.0, 0.5, 0, 6, 0, 40, 0),
    (104, 1.0, 0.8, 45, 3, -10, 64, 30),
    (108, 1.0, 1.0, 0, 64, 0, 80, 50),
    (112, 1.0, 0.12, 0, 9, 0, 68, 0),
    (116, 1.28, 0.8, -26, 4, 6, 54, 18),
    (120, 1.0, 0.6, -135, 6, 0, 66, -24),
    (124, 1.0, 0.8, 0, 0, -20, 68, 0),
    (128, 1.0, 0.7, 45, 24, 0, 78, 40),
    (132, 0.75, 0.4, 30, 8, -6, 56, -24),
    (136, 1.0, 0.15, -45, 6, 0, 74, 30),
    (140, 1.0, 0.6, 90, 6, 0, 66, 40),
    (144, 1.0, 0.95, 0, 0, 0, 46, 0),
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
        go = 0.028 * (0.35 + 1.25 * self.level) + 0.040 * self.piston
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
                    z - 1.0 + (17 * age if v % 2 else 16 - 17 * age),
                    life,
                    2.6,
                    lane,
                )
                n += 1
        # The headlamp runs on ahead, wherever the window faces, and always down a clear aisle.
        aisle = 1 + 2 * round(1.9 * way[0])
        lamp = (aisle + 0.35 * np.sin(bar * 0.7), 1.35, z + 4.2 * way[2], 0.07)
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
            fog=0.060 + 0.05 * self.calm[k],
            lampOn=float((0.8 + 1.5 * self.hammer[k]) * (1 - 0.75 * dark)),
            windows=float(0.30 + 1.1 * self.level[k]) * (1 - 0.85 * dark),
            train=train,
            lampPos=lamp,
            inkA=ink[0],
            inkB=ink[1],
            inkC=ink[2],
            sky=tuple(np.array(ink[1]) * 0.03 + 0.003),
            bead=(1.0, 0.62, z + 2.6, 0.05),
        )
        for j in range(self.spp):
            put(self.march, sample_=j)
            s.run(self.march, s.w, s.h)
            s.pace(j)
        return s.finish(
            k,
            self.acc,
            gate=gate,
            clean=0.032,
            exposure=4.0,
            contrast=1.30,
            saturation=1.12,
            glow=0.10,
        )


if __name__ == "__main__":
    shoot(7, Transit, __doc__)
