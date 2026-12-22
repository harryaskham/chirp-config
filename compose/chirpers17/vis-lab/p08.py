#!/usr/bin/env python3
"""Nothing Turns. Smoke at full Reynolds number round a plate that never moves; when the song stops, so does the air."""

import os

import numpy as np
from lab import STEP, ease, look_at, put, shoot

DRAFT = bool(
    os.environ.get("LAB_DRAFT")
)  # half-size grid, for looking without a graphics card
K = 0.5 if DRAFT else 1.0
N = tuple(int(n * K) for n in (288, 160, 192))
HALF = (1.4, 0.8, 1.0)
SHOTS = [  # bar, azimuth, elevation, distance, aim, fov, aperture, drift, mode (0 lamps, 1 laser sheet, 2 high key, 3 schlieren), gel
    (0, 90, 4, 3.6, (0, 0, 0), 32, 0.01, 8, 0, 0),
    (4, 60, 14, 2.8, (0, 0, 0), 36, 0.015, 16, 0, 0),
    (8, 122, -6, 1.7, (0.2, 0.1, 0), 44, 0.018, -18, 0, 0),
    (16, 90, 0, 3.0, (0, 0, 0), 34, 0.01, 6, 1, 0),
    (22, 70, 22, 2.3, (-0.1, 0, 0), 38, 0.015, 24, 0, 1),
    (28, 90, 3, 3.0, (0, 0, 0), 36, 0.004, -14, 3, 0),
    (36, 50, 12, 2.1, (0.1, 0, 0), 40, 0.004, 30, 3, 0),
    (40, 90, 60, 2.6, (0, 0, 0), 38, 0.01, 40, 2, 0),
    (44, 90, 0, 2.4, (0, 0.1, 0), 34, 0.01, 4, 1, 1),
    (52, 130, 8, 1.5, (0.15, 0.2, 0), 46, 0.02, -26, 0, 2),
    (56, 75, -14, 2.6, (0, 0, 0), 36, 0.012, 20, 0, 2),
    (60, 90, 5, 3.0, (0, 0, 0), 36, 0.012, 150, 2, 0),
    (66, 240, 14, 2.5, (0, 0, 0), 38, 0.004, 110, 3, 0),
    (72, 90, 0, 2.6, (0, 0, 0), 36, 0.01, 8, 1, 0),
    (78, 95, 3, 1.6, (-0.2, 0.05, 0), 46, 0.018, 14, 0, 1),
    (84, 60, 34, 2.4, (0, 0, 0), 38, 0.015, 30, 0, 0),
    (88, 112, -4, 1.4, (0.1, 0.3, 0), 46, 0.018, -20, 0, 1),
    (94, 90, 2, 2.9, (0, 0, 0), 34, 0.004, 12, 3, 0),
    (98, 90, 40, 2.8, (0, 0, 0), 36, 0.01, 34, 2, 0),
    (102, 90, 0, 3.0, (0, 0, 0), 34, 0.01, 4, 1, 2),
    (108, 65, 16, 1.9, (0, 0, 0), 42, 0.015, 30, 0, 2),
    (114, 115, 6, 2.8, (0, 0, 0), 36, 0.004, -30, 3, 0),
    (118, 90, 70, 2.4, (0, 0, 0), 40, 0.004, 50, 3, 0),
    (122, 80, -8, 1.8, (0, 0, 0), 44, 0.014, 24, 2, 0),
    (130, 90, 0, 2.5, (0, 0, 0), 34, 0.01, 6, 1, 1),
    (134, 50, 20, 2.3, (0, 0, 0), 38, 0.015, 34, 0, 0),
    (138, 130, 2, 1.3, (0.1, -0.2, 0), 50, 0.018, -22, 0, 2),
    (142, 100, 4, 1.8, (-0.1, 0, 0), 44, 0.016, -16, 0, 1),
    (148, 90, 1, 2.7, (0, 0, 0), 36, 0.004, 10, 3, 0),
    (151, 90, 0, 2.2, (0, 0, 0), 36, 0.01, 6, 1, 0),
    (154, 90, 6, 2.8, (0, 0, 0), 34, 0.012, 190, 2, 0),
]
GELS = [
    ((1.0, 0.93, 0.84), (0.42, 0.60, 1.0)),
    ((1.0, 0.10, 0.03), (0.06, 0.62, 1.0)),
    ((1.0, 0.10, 0.42), (1.0, 0.52, 0.10)),
]
LASERS = [(0.05, 1.0, 0.30), (1.0, 0.05, 0.03), (0.22, 0.16, 1.0)]
VOICES = (
    "left",
    "right",
    "bass",
    "kick",
    "snare",
    "rotor",
    "piston",
    "tow",
    "tug",
    "beater",
)


class Air:
    def __init__(self, stage, song, spp):
        self.s, self.song, self.spp = stage, song, spp
        ctx = stage.ctx
        self.move, self.press = (
            stage.compute("air_move.glsl"),
            stage.compute("air_press.glsl"),
        )
        self.shade, self.view = (
            stage.compute("air_light.glsl"),
            stage.compute("air_view.glsl"),
        )

        def vol(size, parts, kind):
            t = ctx.texture3d(size, parts, dtype=kind)
            t.repeat_x = t.repeat_y = t.repeat_z = False
            return t

        self.vel = [vol(N, 4, "f2") for _ in range(2)]
        self.dye = [vol(N, 4, "f2") for _ in range(2)]
        self.pre = vol(N, 2, "f4")
        self.lit = vol(tuple(n // 2 for n in N), 2, "f2")
        self.acc = stage.hdr(stage.w, stage.h, kind="f4")
        t = self.t = np.arange(song.frames) * STEP
        bar = self.bar = t / song.bar
        self.rows = [song.hits(v) for v in VOICES]
        self.kick, self.snare = (
            song.pulse(song.hits("kick"), t, 0.10),
            song.pulse(song.hits("snare"), t, 0.06),
        )
        self.air_, self.sub = (
            song.level(2500, 12000, t, 0.08),
            song.level(32, 100, t, 0.1),
        )
        # The clock of the air. It runs down to nothing in the rest and for good at the end.
        self.flow = (1 - ease(60.0, 61.2, bar) * (1 - ease(71.9, 72.0, bar))) * (
            1 - ease(154.0, 155.6, bar)
        )
        self.done = None

    def jets(self, k):
        now = self.t[k] + STEP / 2
        pos, vel, ink = (
            np.zeros((10, 4), "f4"),
            np.zeros((10, 4), "f4"),
            np.zeros((10, 4), "f4"),
        )
        n = np.array(N, float)
        for i, h in enumerate(self.rows):
            age, _, key, v, _ = (float(x[0]) for x in self.song.latest(h, now))
            push = 0.16 + v * np.exp(-age / 0.11)
            if self.calm(k):
                push = 0.0
            side = 1 if i % 2 else -1
            y = 0.5 + 0.30 * np.sin(i * 2.4 + (key % 12) * 0.52)
            z = 0.5 + 0.26 * np.cos(i * 1.9 + (key % 12) * 0.52)
            start = np.array([0.5 - 0.46 * side, y, z])
            aim = np.array([0.5, 0.5 + 0.1 * np.sin(i), 0.5]) - start
            if i in (3, 4):  # drums blow from below and above, onto the plate's edges
                start = np.array(
                    [0.5 + 0.22 * np.cos(key), 0.06 if i == 3 else 0.94, 0.5]
                )
                aim = np.array([0.0, 1.0 if i == 3 else -1.0, 0.0])
            aim /= np.linalg.norm(aim)
            pos[i] = *(start * n), (4.6 + 2.6 * (i in (2, 3))) * K
            vel[i] = *(aim * 8.0 * K * push), 0.15 * push
            ink[i, :3] = [
                (1, 1, 1),
                (0.92, 0.95, 1.0),
                (0.75, 0.82, 1.0),
                (1, 0.96, 0.9),
                (1, 1, 1),
            ][i % 5]
        return pos, vel, ink

    def calm(self, k):
        return self.flow[k] < 0.6 and self.bar[k] < 80

    def step(self, k):
        f = float(self.flow[k])
        if f < 0.004:
            return
        s = self.s
        slab, half = self.plate()
        pos, vel, ink = self.jets(k)
        # Three short steps: a jet must not outrun its own nozzle, or it lays down beads.
        for part in range(3):
            self.substep(k + part / 3, f, slab, half, pos, vel, ink)

    def substep(self, k, f, slab, half, pos, vel, ink):
        s = self.s
        self.vel[0].use(0)
        self.dye[0].use(1)
        self.vel[1].bind_to_image(0, False, True)
        self.dye[1].bind_to_image(1, False, True)
        put(
            self.move,
            vel=0,
            dye=1,
            dt=0.5 * f,
            confine=0.30,
            lift=0.002,
            fade=1 - 0.0038 * f,
            clock=k / 60,
            jetPos=pos,
            jetVel=vel,
            jetInk=ink,
        )
        put(self.move, slab=slab, slabHalf=half, still=1 - f)
        self.run3(self.move)
        self.vel.reverse()
        self.dye.reverse()
        self.vel[0].bind_to_image(0, True, True)
        self.pre.bind_to_image(1, True, True)
        put(self.press, slab=slab, slabHalf=half, mode=0)
        self.run3(self.press)
        put(self.press, mode=1)
        for j in range(14):
            put(self.press, parity=j % 2)
            self.run3(self.press)
        put(self.press, mode=2)
        self.run3(self.press)

    def run3(self, prog, size=N):
        self.s.run(prog, size[0], size[1], -(-size[2] // 8))

    def plate(self):
        n = np.array(N, float)
        return tuple(n * 0.5), (5.0 * K, 42.0 * K, 32.0 * K)

    def advance(self, k):
        if self.done is None or k < self.done or k > self.done + 500:
            zero = bytes(N[0] * N[1] * N[2] * 8)
            for t in (*self.vel, *self.dye, self.pre):
                t.write(zero)
            first = k - 1
            while first > 0 and np.sum(self.flow[first:k]) < (50 if DRAFT else 200):
                first -= 1
            self.done = max(0, first) - 1
        while self.done < k:
            self.done += 1
            self.step(self.done)
            if self.done % 3 == 0:
                self.s.ctx.finish()

    def draw(self, k):
        self.advance(k)
        s, bar = self.s, self.bar[k]
        i = max(j for j, x in enumerate(SHOTS) if x[0] <= bar)
        start, az, el, dist, aim, fov, ap, drift, mode, gel = SHOTS[i]
        end = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else self.song.bars
        u = (bar - start) / (end - start)
        a, e = np.radians(az + drift * (u - 0.5)), np.radians(el)
        aim = np.array(aim, float)
        eye = aim + dist * (1 - 0.06 * u) * np.array(
            [np.cos(a) * np.cos(e), np.sin(e), np.sin(a) * np.cos(e)]
        )
        slab, half = self.plate()
        A, B = np.array([-0.62, 0.70, 0.35]), np.array([0.80, 0.18, -0.57])
        A, B = A / np.linalg.norm(A), B / np.linalg.norm(B)
        thick = (0.50, 0.16, 1.0, 0.5)[mode]
        self.dye[0].use(0)
        self.lit.bind_to_image(0, False, True)
        put(
            self.shade,
            dye=0,
            lampA=tuple(A),
            lampB=tuple(B),
            slab=slab,
            slabHalf=half,
            thick=thick * 0.55,
        )
        self.run3(self.shade, tuple(n // 2 for n in N))
        self.lit.use(1)
        self.vel[0].use(2)
        self.acc.bind_to_image(0, True, True)
        snap = float(self.snare[k])
        inks = [
            dict(
                inkA=GELS[gel][0],
                inkB=GELS[gel][1],
                back=(0.006, 0.008, 0.012),
                amb=1.2,
                sheetPower=0.0,
                stain=0.0,
            ),
            dict(
                inkA=(0.016, 0.026, 0.055),
                inkB=(0.035, 0.055, 0.12),
                back=(0.0008, 0.0012, 0.002),
                amb=0.4,
                sheetPower=1.0,
                stain=0.0,
            ),
            dict(
                inkA=(1.0, 0.99, 0.97),
                inkB=(0.75, 0.80, 0.88),
                back=(0.86, 0.85, 0.82),
                amb=0.10,
                sheetPower=0.0,
                stain=1.0,
            ),
        ][min(mode, 2)]
        lamp = np.array(
            [1.0 + 0.9 * self.air_[k] + 2.4 * snap, 1.0 + 2.4 * self.kick[k]]
        ) * (0.5 if mode == 2 else 1)
        th = 0.2 * bar if self.flow[k] > 0.01 else 0.2 * bar
        put(
            self.view,
            dye=0,
            light=1,
            vel=2,
            frame=k,
            spp=self.spp,
            eye=tuple(eye),
            cam=look_at(eye, aim),
            lens=1 / np.tan(np.radians(fov / 2)),
            focus=dist,
            aperture=ap,
            half_=HALF,
            lampA=tuple(A),
            lampB=tuple(B),
            slab=slab,
            slabHalf=half,
            thick=thick,
            dark=0.0,
            sheet=float(0.5 + 0.36 * np.sin(bar * np.pi / 4)),
            laser=LASERS[gel],
            knife=float(mode == 3) * (1.3 + 0.9 * self.kick[k]) / K,
            bead=(0.75 * np.cos(th), 0.25, 0.75 * np.sin(th), 0.05),
            **{
                **inks,
                "inkA": tuple(np.array(inks["inkA"]) * lamp[0]),
                "inkB": tuple(np.array(inks["inkB"]) * lamp[1]),
            },
        )
        put(self.view, sheetPower=inks["sheetPower"] * float(5.5 + 7.0 * self.kick[k]))
        for j in range(self.spp):
            put(self.view, sample_=j)
            s.run(self.view, s.w, s.h)
            s.pace(j)
        gate = float(ease(0, 0.05, bar) * (1 - ease(161.3, 161.95, bar)))
        return s.finish(
            k,
            self.acc,
            gate=gate,
            clean=0.03,
            exposure=(1.05, 1.35, 1.15, 1.5)[mode],
            contrast=1.16,
            saturation=1.05,
            glow=0.06,
        )


if __name__ == "__main__":
    shoot(8, Air, __doc__)
