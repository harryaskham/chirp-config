"""One enamel knife, a thousand impressions. Formation centre-lines in world space."""

from math import cos, pi, sin

import numpy as np


def quill():
    # The section is a hollow-ground kite. Two bands at the base surround the pivot.
    rows = []
    faces = []

    def tube(path, n, material):
        start = len(rows)
        for j, section in enumerate(path):
            for k in range(n):
                a = 2 * pi * k / n
                point, normal, u, v = section(a)
                rows.append((*point, *normal, u, v, material))
                if j:
                    h = start + j * n + k
                    next_h = start + j * n + (k + 1) % n
                    faces.extend([h - n, next_h - n, h, next_h - n, next_h, h])

    def facet(y, r, w, sweep):
        def point(a):
            x = r * sin(a)
            z = w * cos(a)
            return (x + sweep, y, z), (sin(a) * 0.63, y * 0.21, cos(a)), sin(a), y

        return point

    tube(
        [
            facet(*s)
            for s in [
                (0.091, 0.067, 0.038, 0.0),
                (0.32, 0.133, 0.072, 0.017),
                (0.68, 0.124, 0.067, 0.085),
                (0.89, 0.061, 0.045, 0.14),
                (1.15, 0.004, 0.004, 0.312),
            ]
        ],
        6,
        0.0,
    )

    def pivot(z, r, nz):
        def point(a):
            return (r * cos(a), r * sin(a), z), (cos(a), sin(a), nz), cos(a), sin(a)

        return point

    tube(
        [
            pivot(s[0], s[1] * 0.64, s[2])
            for s in [
                (-0.051, 0.068, -1.0),
                (-0.051, 0.163, -1.0),
                (0.011, 0.181, 0.0),
                (0.064, 0.159, 1.0),
                (0.064, 0.068, 1.0),
                (-0.051, 0.068, -1.0),
            ]
        ],
        10,
        1.0,
    )
    return np.asarray(rows, "f4"), np.asarray(faces, "u2")


class Rookery:
    def __init__(self):
        self.i = np.arange(1000)
        self.seed = np.random.default_rng(904).uniform(-1.0, 1.0, (5, 1000))

    def pose(self, s, mode):
        (
            bar,
            advance,
            bump,
            _snap,
            upper,
            lower,
            boot,
            bell,
            link,
            vowel,
            pin,
            _wrench,
            fang,
            heel,
            motor,
            tusk,
            sub,
            _body,
            _bite,
            _air,
        ) = s[:20].tolist()
        # 2 birds x 2 wings x 5 ranks x 50 blades, or the same stock smelted into ten crowns.
        i = self.i
        side = 1.0 - 2.0 * ((i // 50) % 2)
        bird = i // 500
        row = (i // 100) % 5
        v = (i % 50 + 0.5) / 50
        rank = row / 4
        a, b, c, h, _e = self.seed
        t = bar * 5 / 3
        beat = bar * 4
        voice = np.where(side > 0, upper, lower)
        flick = np.sin(beat * 2 * pi - 7.0 * v + rank * 2.4)
        drift = np.sin(advance * 0.71 + v * 11.0 + a * 1.1)
        size = 1.0 + 0.17 * b + 0.24 * voice
        roll = 0.13 * c + flick * 0.18 * link
        pitch = 0.171 * b + 0.33 * bump
        glow = 0.067 + 0.74 * voice + 0.11 * h + 0.72 * bell
        if mode == 0:
            # Guillotine combs. Opposite strokes of the two guitars rake the upper and lower banks.
            bank = i // 100
            side = np.where(i % 2 == 0, 1.0, -1.0)
            voice = np.where(side > 0, upper, lower)
            x = (
                ((i // 2) % 50 - 24.5) * 0.469
                + 0.23 * side
                + 0.15 * np.sin(advance * 0.6 + bank)
            )
            y = side * (
                3.11
                + 1.17 * np.sin(x * 0.68 + 0.73 * bank + advance * 0.73)
                - 0.98 * voice
                - 0.26 * boot
                + 0.44 * a
            )
            z = 1.8 - 1.24 * bank + 0.36 * b
            angle = (side + 1.0) * pi * 0.5 - 0.33 * side + 0.14 * drift
            size *= 1.89 + 0.77 * sub
            pitch += 0.19 * side
            roll += 0.38 * drift
        elif mode in (1, 4):
            age = beat - 1.4 * bird - 0.63 * v
            flap = np.sin(age * pi * 0.5 + rank * 0.61)
            wing = (0.61 + 0.34 * boot + 0.22 * fang) * flap
            scale = 1.0 - bird * 0.49
            x = side * scale * (0.31 + v * (7.1 - rank * 1.8) + 0.09 * row) + (
                0.49 + 6.42 * bird
            ) * np.sin(0.53 * t - 0.31 * bird)
            y = (
                scale
                * (0.38 + 2.67 * np.sin(v * pi * 0.86) - 2.4 * rank + wing * v * 2.31)
                + 0.47 * np.cos(advance * 0.63)
                + 1.24
                - bird * 4.77
            )
            z = -bird * 2.9 - 0.63 * row + 2.1 * v * flap + 0.19 * b
            angle = pi - side * (0.19 + 1.67 * v + 0.16 * flap + 0.23 * voice)
            size *= scale * (1.11 + v + 0.29 * rank)
            pitch += 0.36 * flap
            roll += 0.61 * drift + 0.47 * wing
            if mode == 4:
                # The still interval. The flight surface comes apart, one rank at a time.
                f = np.clip((bar - 80.0 - 0.64 * row - v * 1.45) / 2.7, 0.0, 1.0)
                f = f * f * (3.0 - 2.0 * f)
                x += f * (9.0 * a + 0.77 * drift)
                y += f * (6.0 * b + v * 2.31)
                z += f * (7.0 * c + 0.23 * pin)
                pitch += f * (1.7 * t + 2.0 * a)
                angle += f * (4.0 * h + 0.73 * t)
                roll += f * (t * 2.46 + c * 3.0)
                size *= 1.0 - 0.59 * f
                glow += f * pin * (1.0 - v)
        elif mode in (2, 5):
            wheel = i // 100
            k = i % 100
            little = np.where(wheel < 5, 1.0, -1.0)
            layer = wheel % 5 if mode == 5 else wheel
            a0 = (
                k * 0.02 * pi
                + advance * (0.23 + 0.051 * layer) * np.where(layer % 2 == 0, 1.0, -1.0)
                + 0.021 * bell
            )
            radius = (
                2.59 + 0.83 * layer + 0.43 * np.sin(7.0 * a0 + advance) + 0.27 * bump
            )
            if mode == 5:
                radius *= 0.63
            x = radius * np.cos(a0)
            y = radius * np.sin(a0)
            z = 2.03 - layer * 0.57 + 0.63 * np.cos(a0 * 5.0 - t)
            if mode == 5:
                x += little * (3.46 + 0.61 * boot)
                y += little * 0.52 * sin(t)
            angle = pi * 0.5 + a0 + 0.51 + 0.21 * voice + 0.18 * np.cos(a0 * 7.0 + beat)
            pitch += 0.52 * np.cos(4.0 * a0 + advance)
            roll += 0.53 * flick
            size *= 0.91 + 0.36 * vowel + 0.071 * layer
            if mode == 5:
                size *= 0.61
            # One missing socket; send the offending blade across the entire machine.
            x[0] = 7.0 * sin(advance * 0.49)
            y[0] = 2.21 * cos(t)
            z[0] = 3.91
            size[0] = 2.79
            glow[0] = 2.37
            angle[0] = t * 3.1
            roll[0] = 0.28 * sin(advance)
        else:
            # An undulating spine with a comb of quills on each vertebra.
            wave = advance * 0.59 + v * 2.0 * pi + bird * 2.51
            x = v * 20.0 - 10.0
            y = 2.13 * np.sin(wave) + side * (0.31 + 0.28 * row) - 1.69 * bird
            z = 1.91 * np.cos(wave) + 0.096 * a - 0.36 * row - 3.31 * bird
            angle = (
                pi * (side - 1.0) * 0.5
                - 0.69 * side
                + 0.49 * np.cos(wave)
                + 0.31 * heel * side
            )
            pitch += 0.39 * side
            roll += np.cos(wave)
            size *= 1.24 + 0.29 * heel + 0.28 * motor
            glow += 0.61 * tusk
        return np.column_stack((x, y, z, size, angle, pitch, roll, glow)).astype("f4")
