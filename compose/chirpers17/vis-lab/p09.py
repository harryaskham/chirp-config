#!/usr/bin/env python3
"""A Thousand Teeth. Twenty-eight rings of thirty-six; every ring listens to one voice."""

import numpy as np
from lab import STEP, ease, look_at, put, shoot

RINGS, TEETH, GAP = 28, 36, 0.30
SHOTS = [  # bar, eye r, eye angle, z (rings), look z ahead, aim r, fov, aperture, travel (rings), roll
    (0, 0.10, 0, -2.6, 5.0, 0.0, 60, 0.010, 1.5, 0.2),
    (4, 0.06, 40, 2.0, 1.4, 0.85, 50, 0.014, 0.6, -0.3),
    (8, 0.15, 200, 0.0, 4.0, 0.0, 74, 0.008, 5.0, 0.5),
    (14, 0.14, 300, 6.0, 0.5, 0.90, 46, 0.014, 0.8, 0.2),
    (18, 0.05, 90, 1.0, 5.0, 0.0, 50, 0.010, 4.0, -0.6),
    (24, 0.35, 130, 9.0, 0.8, 0.60, 58, 0.014, 2.0, 0.4),
    (28, 0.20, 0, 3.0, 4.0, 0.1, 66, 0.010, 4.0, 0.3),
    (32, 0.12, 220, 8.0, 1.3, 0.95, 44, 0.014, 0.6, -0.2),
    (36, 0.0, 0, -1.5, 5.0, 0.0, 64, 0.008, 6.0, 0.9),
    (42, 0.40, 60, 5.0, 0.9, 0.55, 54, 0.016, 2.2, -0.4),
    (46, 0.18, 170, 10.0, -4.0, 0.0, 62, 0.012, -4.0, 0.5),
    (52, 0.09, 20, 4.0, 1.2, 0.92, 48, 0.014, 0.9, 0.3),
    (58, 0.10, 280, 0.0, 4.5, 0.0, 78, 0.008, 6.5, -0.8),
    (64, 0.14, 110, 7.0, 1.1, 0.96, 40, 0.014, 0.5, 0.1),
    (72, 0.05, 0, 2.0, 5.0, 0.0, 40, 0.012, 1.0, 0.15),
    (80, 0.30, 240, 1.0, 3.0, 0.2, 68, 0.010, 5.0, 0.6),
    (86, 0.1, 330, 6.0, 1.5, 0.85, 48, 0.014, 0.9, -0.3),
    (92, 0.0, 0, 9.0, -5.0, 0.0, 70, 0.008, -6.0, -0.9),
    (98, 0.25, 80, 3.0, 2.5, 0.3, 60, 0.012, 3.5, 0.4),
    (104, 0.12, 190, 5.0, 1.2, 0.94, 44, 0.014, 0.8, 0.2),
    (108, 0.12, 0, 0.0, 5.0, 0.0, 80, 0.008, 9.0, 1.2),
    (114, 0.44, 140, 8.0, 0.7, 0.70, 50, 0.016, 1.8, -0.4),
    (118, 0.05, 0, 1.0, 5.0, 0.0, 58, 0.010, 14.0, 0.8),
]
VOICES = (
    "upper",
    "lower",
    "chain",
    "heel",
    "boot",
    "motor",
    "choir",
    "bell",
    "pin",
    "wrench",
    "link",
    "edge",
    "snap",
    "drum",
)


class Maw:
    def __init__(self, stage, song, spp):
        self.s, self.song, self.spp = stage, song, spp
        self.march = stage.compute("maw.glsl")
        self.acc = stage.hdr(stage.w, stage.h, kind="f4")
        self.buf = stage.ctx.buffer(reserve=RINGS * 16)
        t = self.t = np.arange(song.frames) * STEP
        bar = self.bar = t / song.bar
        self.rows = [song.hits(v) for v in VOICES]
        self.turns = np.array([song.drive(h, t, 0.05) for h in self.rows])
        self.pulse = np.array([song.pulse(h, t, 0.09) for h in self.rows])
        self.slow = np.array([song.pulse(h, t, 0.30) for h in self.rows])
        self.sub, self.level = (
            song.level(32, 100, t, 0.12),
            song.level(100, 6000, t, 0.3),
        )
        self.snap = song.pulse(song.hits("snap"), t, 0.06)
        self.calm = (
            ease(79.9, 81, bar) * (1 - ease(87.7, 88, bar))
            if song.bars == 126
            else bar * 0
        )

    def rings(self, k):
        r = np.zeros((RINGS, 4), "f4")
        calm = self.calm[k]
        for i in range(RINGS):
            v = i % len(VOICES)
            r[i, 0] = (1 if i % 2 else -1) * self.turns[v][
                k
            ] * 2 * np.pi / TEETH * 0.5 + i * 0.4
            r[i, 1] = (0.12 + 0.88 * self.slow[v][k]) * (1 - 0.55 * calm)
            r[i, 2] = self.pulse[v][k] * (1 - 0.6 * calm)
            # A swallow travels down the throat behind each bass note.
            back = max(0, k - int(i * 1.6))
            r[i, 3] = (
                1.0 - 0.20 * self.sub[back] + 0.05 * np.sin(i * 0.9 + self.bar[k] * 0.8)
            )
        return r

    def draw(self, k):
        s, bar = self.s, self.bar[k]
        i = max(j for j, x in enumerate(SHOTS) if x[0] <= bar)
        start, er, ea, z, ahead, ar, fov, ap, go, roll = SHOTS[i]
        end = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else self.song.bars
        u = (bar - start) / (end - start)
        a = np.radians(ea + 26 * u)
        zz = (z + go * u + 6) * GAP
        eye = np.array([er * np.cos(a), er * np.sin(a), zz])
        aim = np.array([ar * np.cos(a + 0.25), ar * np.sin(a + 0.25), zz + ahead * GAP])
        eye += (
            0.008 * self.pulse[4][k] * np.array([np.sin(k * 2.3), np.cos(k * 1.7), 0])
        )
        self.buf.write(self.rings(k).tobytes())
        self.buf.bind_to_storage_buffer(1)
        self.acc.bind_to_image(0, True, True)
        near = float(np.linalg.norm(aim - eye))
        b = 0.55 * bar
        hot = float(self.level[k])
        put(
            self.march,
            frame=k,
            spp=self.spp,
            eye=tuple(eye),
            cam=look_at(eye, aim, roll * (u - 0.3)),
            lens=1 / np.tan(np.radians(fov / 2)),
            focus=min(near, 1.3),
            aperture=ap,
            gap=GAP,
            count=float(TEETH),
            swallow=0.0,
            wet=1.0,
            within=0.0,
            lampA=(0.25 * np.cos(b), 0.30, zz + 0.25),
            lampB=(-0.30, -0.25 * np.sin(b), zz + 1.7),
            inkA=tuple(np.array([1.0, 0.95, 0.86]) * (0.50 + 0.9 * self.snap[k])),
            inkB=tuple(np.array([0.30, 0.55, 1.0]) * (0.55 + 0.8 * hot)),
            inner=(1.0, 0.10, 0.03),
            bead=(
                0.10 * np.sin(b),
                0.08 * np.cos(b * 0.7),
                zz + 2.4 * GAP * (1 if ahead > 0 else -1),
                0.035,
            ),
        )
        for j in range(self.spp):
            put(self.march, sample_=j)
            s.run(self.march, s.w, s.h)
            s.pace(j)
        gate = float(ease(0, 0.04, bar) * (1 - ease(125.3, 125.95, bar)))
        return s.finish(
            k,
            self.acc,
            gate=gate,
            clean=0.04,
            exposure=1.9,
            contrast=1.18,
            saturation=1.1,
            glow=0.07,
        )


if __name__ == "__main__":
    shoot(9, Maw, __doc__)
