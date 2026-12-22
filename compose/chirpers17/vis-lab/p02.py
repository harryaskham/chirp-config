#!/usr/bin/env python3
"""Dead Man's Switch. A block of clear resin that is given more charge than it can hold."""

import numpy as np
from lab import RATE, STEP, ease, look_at, put, shoot

# bar, azimuth, height, distance, aim xyz, fov, aperture, drift deg, push
SHOTS = [
    (0, 90, 0.10, 3.4, (0, 0, 0), 30, 0.006, 8, 0.3),
    (4, 62, 0.75, 2.5, (-0.2, 0, 0), 34, 0.010, 14, 0.2),
    (8, 118, 0.02, 1.7, (-0.45, 0, 0), 34, 0.016, -10, 0.2),
    (12, 40, 1.20, 2.7, (0, -0.05, 0), 32, 0.008, 22, 0.0),
    (16, 90, 0.00, 1.55, (0.1, 0, 0.1), 40, 0.016, 12, 0.35),
    (20, 150, 0.45, 2.3, (-0.2, 0, 0), 30, 0.012, -20, 0.0),
    (24, 20, 0.35, 2.4, (0.2, 0, 0), 30, 0.012, 16, 0.2),
    (28, 75, -0.18, 1.6, (-0.15, 0.05, 0.1), 36, 0.018, 10, 0.2),
    (32, 90, 2.30, 0.9, (0, 0, 0), 38, 0.008, 40, 0.0),
    (40, 105, 0.20, 2.2, (0, 0, 0), 36, 0.010, 24, 0.5),
    (48, 60, 0.55, 1.9, (-0.3, 0, 0), 32, 0.016, -12, 0.0),
    (52, 135, 0.10, 2.6, (0, 0, 0), 28, 0.010, -26, 0.0),
    (56, 88, 0.05, 1.25, (-0.55, 0.0, 0.2), 38, 0.018, 9, 0.1),
    (60, 25, 0.95, 2.5, (0, 0, 0), 32, 0.010, 28, 0.2),
    (68, 90, 0.00, 4.2, (0, 0, 0), 26, 0.006, 4, 1.4),
    (72, 70, 0.22, 1.4, (0.1, 0, 0), 34, 0.020, 18, 0.0),
    (76, 110, -0.10, 1.7, (-0.2, 0.05, 0), 38, 0.016, -22, 0.2),
    (80, 45, 0.80, 2.4, (0, 0, 0), 32, 0.012, 30, 0.0),
    (84, 90, 2.60, 0.4, (0, 0, 0), 36, 0.008, -50, 0.0),
    (88, 95, 0.12, 1.5, (0.3, 0, 0), 38, 0.016, 14, 0.3),
    (92, 30, 0.40, 2.3, (0, 0, 0), 33, 0.012, 34, 0.2),
    (98, 140, 0.60, 2.1, (0, 0, 0), 34, 0.012, -34, 0.2),
    (104, 90, 0.05, 1.8, (0, 0, 0), 42, 0.012, 10, 0.6),
    (108, 60, 1.10, 2.4, (0, 0, 0), 30, 0.010, 20, 0.0),
    (112, 122, 0.18, 1.6, (-0.3, 0, 0), 34, 0.018, -12, 0.2),
    (116, 80, 0.60, 2.3, (0, 0, 0), 33, 0.012, 26, 0.3),
    (120, 90, 0.00, 1.45, (0, 0, 0.1), 42, 0.014, 6, 0.2),
    (124, 90, 0.10, 3.2, (0, 0, 0), 30, 0.006, 3, 0.0),
]
# From these bars to the next shot the block stands between crossed polarisers.
POLAR = (32, 60, 84, 104, 120)
VOICES = {  # name: limb offset, colour, decay s, pulse speed (tree lengths a second), gain
    "left": (0.08, (0.32, 0.30, 1.0), 0.055, 9, 0.75),
    "right": (0.42, (0.62, 0.26, 1.0), 0.055, 9, 0.75),
    "bass": (0.75, (0.16, 0.34, 1.0), 0.11, 6, 0.7),
    "alarm": (0.27, (1.0, 0.42, 0.10), 0.10, 14, 1.3),
    "arc": (-1, (0.55, 0.62, 1.0), 0.20, 5, 1.6),
    "lead": (0.58, (1.0, 0.36, 0.62), 0.12, 10, 1.3),
    "snare": (-1, (0.80, 0.78, 1.0), 0.045, 22, 1.25),
    "kick": (0.90, (0.22, 0.40, 1.0), 0.06, 12, 0.9),
}


class Breakdown:
    def __init__(self, stage, song, spp):
        self.s, self.song, self.spp = stage, song, spp
        raw = np.fromfile("/dev/shm/take1/cache/tree.raw", "i4", 4)
        vol = np.fromfile("/dev/shm/take1/cache/tree.raw", "f2", offset=16)
        self.tree = stage.ctx.texture3d(
            tuple(int(v) for v in raw[:3]), 4, vol.tobytes(), dtype="f2"
        )
        self.tree.repeat_x = self.tree.repeat_y = self.tree.repeat_z = False
        self.limbs = int(raw[3])
        self.march = stage.compute("arc.glsl")
        self.acc = stage.hdr(stage.w, stage.h, kind="f4")
        self.rows = {n: song.hits(n) for n in VOICES}
        t = np.arange(song.frames) * STEP
        bar = self.bar = t / song.bar
        # It cracks on the snare: growth is the snare count, not the clock.
        g = song.drive(self.rows["snare"], t, 0.012)
        self.grown = 0.06 + 0.94 * (
            0.35 * g / g[-1] + 0.65 * np.clip(bar / 116, 0, 1) ** 1.2
        )
        self.flash = song.pulse(self.rows["snare"], t, 0.05)
        self.air = song.level(2500, 12000, t, 0.06)
        self.sub = song.level(32, 100, t, 0.12)
        self.calm = ease(60, 60.4, bar) * (1 - ease(67.9, 68, bar))

        self.bend = song.pulse(
            np.concatenate([self.rows["bass"], self.rows["kick"]]), t, 0.16
        )

    def blows(self, k):
        """The newest struck notes as waves of strain: pitch chooses the place, loudness the size."""
        now, out = k * STEP + STEP * 0.4, []
        for name, size, speed in (
            ("snare", 8.0, 2.4),
            ("alarm", 5.0, 1.8),
            ("lead", 5.0, 1.4),
            ("arc", 6.0, 1.0),
            ("kick", 4.0, 2.0),
        ):
            h = self.rows[name]
            j = np.searchsorted(h[:, 0], now, "right")
            for r in h[max(0, j - 4) : j]:
                age = (now - r[0]) / RATE
                where = (
                    0.0 if name in ("snare", "kick") else 0.1 + 0.8 * (r[2] % 12) / 11
                )
                out.append((age, size * r[3] / 127 * np.exp(-age / 0.35), where, speed))
        out = sorted(out, key=lambda e: -e[1])[:12]
        a = np.zeros((12, 4), "f4")
        if out:
            a[: len(out)] = out
        return a

    def strikes(self, k):
        now = k * STEP + STEP * 0.4
        out = []
        for name, (limb, ink, decay, speed, gain) in VOICES.items():
            h = self.rows[name]
            j = np.searchsorted(h[:, 0], now, "right")
            for r in h[max(0, j - 5) : j]:
                age = (now - r[0]) / RATE
                live = gain * r[3] / 127 * np.exp(-max(0, age - 1 / speed) / decay)
                own = limb if limb < 0 else (limb + 0.083 * (r[2] % 12)) % 1
                out.append((live, age, own, speed, ink, decay))
        out.sort(key=lambda e: -e[0])
        out = out[:24]
        a, b = np.zeros((24, 4), "f4"), np.zeros((24, 4), "f4")
        for i, (live, age, limb, speed, ink, decay) in enumerate(out):
            gain = live if live > 0.004 else 0
            a[i] = (
                age,
                gain and live / np.exp(-max(0, age - 1 / speed) / decay),
                limb,
                speed,
            )
            b[i] = *ink, decay
        return a, b

    def draw(self, k):
        s, song, bar = self.s, self.song, self.bar[k]
        i = max(j for j, x in enumerate(SHOTS) if x[0] <= bar)
        start, az, y, dist, aim, fov, ap, drift, push = SHOTS[i]
        end = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else song.bars
        u = (bar - start) / (end - start)
        az = np.radians(az + drift * (u - 0.5))
        dist -= push * (u - 0.5)
        aim = np.array(aim, float)
        eye = np.array([np.cos(az) * dist, y, np.sin(az) * dist]) + aim * 0.4
        shots, inks = self.strikes(k)
        self.tree.use(0)
        self.acc.bind_to_image(0, True, True)
        trip = 1 - ease(127.0, 127.6, bar)
        put(
            self.march,
            tree=0,
            frame=k,
            spp=self.spp,
            eye=tuple(eye),
            cam=look_at(eye, aim, 0.05 * np.sin(i * 1.7)),
            lens=1 / np.tan(np.radians(fov / 2)),
            focus=float(np.linalg.norm(eye - aim)) - 0.15,
            aperture=ap,
            shots=shots * [1, trip, 1, 1],
            inks=inks,
            grown=float(self.grown[k]),
            limbs=float(self.limbs),
            scar=1.0,
            edge=float(
                (0.55 + 1.6 * self.air[k] + 0.5 * self.calm[k])
                * trip
                * (0.4 if start in POLAR else 1.0)
            ),
            flash=float(self.flash[k] * trip),
            floorY=-0.62,
            edgeInk=(0.12, 0.42, 1.0),
            edgeInk2=(1.0, 0.44, 0.12),
            bead=(-1.12, 0.0, 0.0, 0.055),
            bias=0.0,
            polar=float(trip) if start in POLAR else 0.0,
            lamp=tuple(-(eye - aim * 0.4) / np.linalg.norm(eye - aim * 0.4)),
            load=(
                float(1.6 + 2.4 * self.bend[k] + 2.0 * self.calm[k] * (bar - 60) / 8),
                float(1.6 * np.sin(bar * 0.4)),
                float(1.0 + 3.0 * self.calm[k] * (bar - 60) / 8),
                float(1.3 + 0.9 * self.grown[k]),
            ),
            blows=self.blows(k),
        )
        for j in range(self.spp):
            put(self.march, sample_=j)
            s.run(self.march, s.w, s.h)
            s.pace(j)
        return s.finish(
            k,
            self.acc,
            clean=0.03,
            exposure=2.2,
            glow=0.12,
            contrast=1.16,
            saturation=1.12,
        )


if __name__ == "__main__":
    shoot(2, Breakdown, __doc__)
