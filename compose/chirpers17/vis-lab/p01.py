#!/usr/bin/env python3
"""Kill the Flywheel. Ferrofluid on a wheel that turns once a bar and remembers what it heard for one turn."""

import os

import numpy as np
from lab import STEP, ease, look_at, put, shoot

# bar, azimuth deg, height, distance, aim angle on wheel, field of view, aperture, co-rotate, drift
SHOTS = [
    (0, 14, 0.62, 1.30, 4, 30, 0.020, 0, 12),
    (4, 70, 1.30, 2.60, None, 34, 0.010, 0, 14),
    (8, 200, 0.42, 1.10, 203, 30, 0.022, 1, 6),
    (12, 0, 4.30, 0.40, None, 34, 0.010, 0, 20),
    (16, 310, 0.85, 1.55, 305, 26, 0.022, 0, 9),
    (20, 140, 1.15, 2.70, None, 30, 0.012, 0, -16),
    (24, 90, 0.10, -0.92, 262, 62, 0.008, 0, 40),
    (28, 250, 0.70, 1.20, 246, 26, 0.024, 1, 5),
    (32, 40, 2.05, 2.05, None, 38, 0.010, 0, 30),
    (38, 330, 0.30, 1.35, 326, 32, 0.020, 0, -12),
    (44, 180, 0.95, 1.40, 176, 22, 0.024, 1, 4),
    (48, 100, 2.90, 1.60, None, 34, 0.010, 0, -24),
    (52, 270, -0.12, -0.80, 88, 70, 0.008, 0, 60),
    (56, 15, 0.72, 1.45, 10, 27, 0.022, 0, 8),
    (60, 120, 0.95, 2.50, None, 28, 0.014, 0, 12),
    (64, 210, 0.46, 1.15, 207, 27, 0.024, 1, 6),
    (68, 0, 1.55, 3.00, None, 27, 0.012, 0, 10),
    (72, 60, 0.62, 1.35, 56, 25, 0.024, 0, 7),
    (76, 0, 4.60, 0.05, None, 30, 0.008, 0, 4),
    (80, 285, 0.60, 1.30, 281, 28, 0.022, 0, 6),
    (84, 160, 0.95, 2.10, None, 38, 0.012, 0, 22),
    (88, 345, 0.36, 1.12, 341, 28, 0.024, 1, 5),
    (92, 230, 3.30, 1.10, None, 34, 0.010, 0, -26),
    (96, 75, 0.05, -0.90, 250, 66, 0.008, 0, -50),
    (100, 190, 0.90, 1.40, 186, 24, 0.024, 0, 10),
    (104, 30, 1.35, 2.30, None, 33, 0.012, 0, -20),
    (108, 300, 0.60, 1.20, 296, 24, 0.024, 1, 5),
    (112, 135, 1.10, 2.60, None, 30, 0.012, 0, 16),
    (116, 0, 0.52, 1.25, -3, 29, 0.022, 0, 8),
]
ANGLES = 1024
WAVES = 14  # shock waves alive at once
RIDE = 0.25  # share of the wheel's turn a riding camera keeps


class Flywheel:
    def __init__(self, stage, song, spp):
        self.s, self.song, self.spp = stage, song, spp
        self.bake = stage.compute("ferro_bake.glsl")
        self.march = stage.compute("ferro.glsl")
        self.acc = stage.hdr(stage.w, stage.h, kind="f4")
        self.relief = stage.ctx.texture(
            (1024, 384) if os.environ.get("LAB_DRAFT") else (3072, 1024), 4, dtype="f2"
        )
        self.roof = stage.ctx.texture((192, 64), 1, dtype="f2")
        self.crown = stage.compute("ferro_ceiling.glsl")
        self.store = stage.ctx.texture((128, ANGLES), 4, dtype="f4")
        for t in (self.relief, self.store, self.roof):
            t.repeat_x = t.repeat_y = True
        self.store.repeat_x = False
        t = np.arange(song.frames) * STEP
        bar = t / song.bar
        # One turn a bar. It coasts, stops dead, is kicked round by ten detents, and is braked at the end.
        speed = 1 - 0.86 * ease(68, 75.5, bar) * (1 - ease(76, 76.01, bar))
        speed = np.where((bar >= 76) & (bar < 84), 0, speed)
        speed *= 1 - ease(113.5, 119.6, bar)
        turn = np.cumsum(speed) * STEP / song.bar
        click = song.hits("inverter")
        a, b = song.at(76), song.at(84)
        click = click[(click[:, 0] >= a - 480) & (click[:, 0] < b)]
        self.detents = len(click)
        step = song.drive(click, t, 0.022)
        turn += step / max(step[-1], 1e-9) * 2.0
        self.turn = turn + 1.0  # one silent turn before the first note
        kick = song.hits("boot")
        snare = song.hits("crack")
        iron = song.hits("iron")
        rows = [
            np.c_[h[:, 0], power * (h[:, 3] / 127) ** 1.3, np.full(len(h), wide), off]
            for h, power, wide, off in (
                (kick, 1.0, 0.030, np.zeros(len(kick))),
                (snare, 0.8, 0.018, np.full(len(snare), 0.06)),
                (iron, 0.5, 0.011, np.where(np.arange(len(iron)) % 2, 0.03, -0.05)),
            )
        ]
        self.blows = np.concatenate(rows)
        self.blows = self.blows[np.argsort(self.blows[:, 0], kind="stable")]
        self.kick = song.pulse(kick, t, 0.16)
        self.snare = song.pulse(snare, t, 0.11)
        self.iron = song.pulse(iron, t, 0.07)
        self.sub = song.level(32, 95, t, 0.12)
        self.air = song.level(3500, 14000, t, 0.05)
        self.bar = bar
        self.quiet = ease(68, 70, bar) * (1 - ease(83.6, 84, bar))

    def shot(self, k):
        """Which shot, how the camera shares the wheel's turn, and where the sound is written: always in front of the lens."""
        bar = self.bar[k]
        i = max(j for j, s in enumerate(SHOTS) if s[0] <= bar)
        ride = RIDE * SHOTS[i][7]
        first = self.turn[self.song.frame(SHOTS[i][0])]
        front = SHOTS[i][1] if SHOTS[i][4] is None else SHOTS[i][4]
        if SHOTS[i][3] < 0:  # from inside the ring, the far wall is in front
            front = SHOTS[i][4]
        return i, ride, first, front / 360 - 0.02

    def memory(self, k):
        """For each place on the wheel: when did it last pass the write head, and what was playing?"""
        _, ride, first, front = self.shot(k)
        # Metal at m stands at angle m + turn; the head stands at front + ride * (turn - first). They meet where this equals -m.
        past = self.turn[: k + 1]
        meet = past * (1 - ride) + ride * first - front
        m = (np.arange(ANGLES) + 0.5) / ANGLES
        lag = (meet[-1] + m) % 1.0
        when = np.interp(meet[-1] - lag, meet, np.arange(k + 1), left=-1)
        i = np.clip(np.rint(when).astype(int), 0, k)
        out = np.zeros((ANGLES, 128, 4), "f4")
        live = (when >= 0)[:, None]
        spec = self.song.spec
        out[:, :, 0] = spec[i, 0] * live
        out[:, :, 1] = spec[i, 1] * live
        out[:, :, 2] = (self.turn[k] - self.turn[i])[:, None]
        return out

    def waves(self, k):
        """Each blow starts a wave in the metal where the head stood; it runs both ways round and dies in half a second."""
        now = k * STEP
        j = np.searchsorted(self.blows[:, 0], now, "right")
        out = np.zeros((WAVES, 4), "f4")
        _, ride, first, front = self.shot(k)
        for n, (at, power, wide, off) in enumerate(self.blows[max(0, j - WAVES) : j]):
            turn = self.turn[min(k, int(at // STEP))]
            head = front + ride * (turn - first)
            out[n] = ((head + off - turn) % 1.0, (now - at) / 48000, power, wide)
        return out

    def camera(self, bar, turn):
        i = max(j for j, s in enumerate(SHOTS) if s[0] <= bar)
        start, az, y, dist, aim, fov, ap, ride, drift = SHOTS[i]
        end = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else self.song.bars
        u = (bar - start) / (end - start)
        spin = (u - 0.5) * drift
        if (
            ride
        ):  # travel with the material: the spikes hold still and the studio sweeps past
            spin += (turn - self.turn[self.song.frame(start)]) * 360 * RIDE
        az = np.radians(az + spin)
        if aim is None:
            target = np.array([0, -0.05, 0.0])
            eye = np.array([np.cos(az) * dist, y, np.sin(az) * dist])
        else:
            t = np.radians(aim + spin * (1 if ride else 0.45))
            target = np.array([np.cos(t), 0.10, np.sin(t)]) * [1.06, 1, 1.06]
            eye = np.array([np.cos(az) * (1 + dist), y, np.sin(az) * (1 + dist)])
        roll = np.radians(5) * np.sin(i * 2.4) * (0.4 + u)
        return eye, target, fov, ap, roll, u, i

    def draw(self, k):
        s, song = self.s, self.song
        bar = self.bar[k]
        self.store.write(self.memory(k).tobytes())
        self.store.use(0)
        self.relief.bind_to_image(0, False, True)
        reach = 0.25 + 0.10 * self.kick[k]
        put(
            self.bake,
            store=0,
            cells=(64.0, 20.0),
            swell=float(self.sub[k]),
            critical=0.36,
            reach=reach,
        )
        put(self.bake, forget=1.25, calm=float(1 - 0.45 * self.quiet[k]))
        self.bake["shock"].write(self.waves(k).tobytes())
        s.run(self.bake, *self.relief.size)
        self.relief.use(0)
        self.roof.bind_to_image(0, False, True)
        put(self.crown, relief=0)
        s.run(self.crown, *self.roof.size)
        self.roof.use(1)
        eye, aim, fov, ap, roll, u, shot = self.camera(bar, self.turn[k])
        eye = eye + 0.006 * self.kick[k] * np.array(
            [np.sin(k * 2.1), np.cos(k * 2.7), np.sin(k * 1.7)]
        )
        cam = look_at(eye, aim, roll)
        self.relief.use(0)
        self.acc.bind_to_image(0, True, True)
        _, ride, first, front = self.shot(k)
        head = 2 * np.pi * (front + ride * (self.turn[k] - first))
        gap = 1.62 + 0.03 * self.kick[k]
        put(
            self.march,
            relief=0,
            ceiling_=1,
            frame=k,
            spp=self.spp,
            eye=tuple(eye),
            cam=cam,
            lens=1 / np.tan(np.radians(fov / 2)),
            focus=float(np.linalg.norm(aim - eye)) * 0.97,
            aperture=ap,
            top=reach * 1.45 + 0.07,
            floorY=-0.72,
            key=(
                5.0 + 5.0 * float(self.snare[k]),
                7.0 + 9.0 * float(self.air[k]),
                6.0 + 14.0 * float(self.iron[k]),
                3.0 + 9.0 * float(self.kick[k]),
            ),
            warm=(1.0, 0.86, 0.70),
            bead=(gap * np.cos(head), 0.0, gap * np.sin(head), 0.055),
            oil=1.0,
        )
        for j in range(self.spp):
            at = (j + 0.5) / self.spp * 0.10  # 1/600 s: high-speed film, not cinema
            next_ = self.turn[min(k + 1, len(self.turn) - 1)]
            put(
                self.march,
                sample_=j,
                turn=float(-(self.turn[k] + (next_ - self.turn[k]) * at) * 2 * np.pi),
            )
            s.run(self.march, s.w, s.h)
            s.pace(j)
        gate = float(ease(0, 0.02, bar) * (1 - ease(119.55, 119.98, bar)))
        return s.finish(
            k,
            self.acc,
            gate=gate,
            clean=0.018,
            exposure=1.7,
            contrast=1.18,
            saturation=1.15,
        )


if __name__ == "__main__":
    shoot(1, Flywheel, __doc__)
