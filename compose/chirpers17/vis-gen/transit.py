#!/usr/bin/env python3
"""Black Mass Transit. A triptych in 3/4, printed on moving glass."""

from math import pi, sin
from pathlib import Path

import numpy as np
from daily import options, render, signals
from plates import negatives
from print import SCREEN

HERE = Path(__file__).parent
# Bar, centre x and y in railway points, picture height, yaw in the plane, pan, scene, ink bath, aperture.
# 0 viaduct 1 station 2 stranded 3 double track 4 tunnel 5 sky 6 window 7 terminal 8 tail window
SHOTS = [
    (0, 590, 85, 189, -4, 279, 0, 0, 0),
    (2, 955, 255, 186, 2, -133, 0, 0, 1),
    (4, 470, 193, 554, 0, -197, 1, 0, 0),
    (6, 201, 276, 255, -7, -559, 1, 0, 2),
    (8, -505, 251, 159, 0, -346, 6, 1, 0),
    (12, -461, 183, 462, 0, 1258, 1, 1, 0),
    (16, 392, 196, 648, -7, 1055, 0, 1, 0),
    (20, 741, 199, 369, -11, 247, 0, 1, 1),
    (22, 602, 83, 179, -6, -431, 0, 0, 0),
    (24, 483, 203, 692, -11, 1567, 0, 2, 0),
    (26, 465, 237, 565, -8, 80, 8, 2, 0),
    (28, -583, 193, 457, 7, -1641, 0, 2, 2),
    (30, 729, 365, 225, -8, -629, 0, 2, 1),
    (32, 108, 163, 1144, -8, 1606, 3, 0, 0),
    (36, 38, 135, 647, -11, -1772, 3, 0, 3),
    (38, 714, 94, 275, -2, -465, 0, 0, 0),
    (40, 504, 266, 916, 0, -258, 1, 3, 0),
    (44, -529, 219, 274, 0, 742, 1, 3, 2),
    (46, -511, 258, 147, 0, -88, 6, 3, 1),
    (48, -334, 212, 627, 8, -1251, 1, 1, 0),
    (52, 296, 194, 706, -13, 1529, 3, 1, 3),
    (55, 791, 289, 274, -13, 270, 3, 1, 0),
    (56, 483, 223, 656, 0, 358, 2, 4, 0),
    (58, 446, 124, 252, 0, 46, 2, 4, 1),
    (60, 476, 234, 611, 0, 98, 2, 4, 0),
    (62, 475, 314, 813, 180, 0, 2, 4, 0),
    (64, 627, 132, 275, -10, -467, 4, 0, 0),
    (66, 963, 232, 228, -13, 56, 4, 0, 1),
    (68, 398, 172, 499, -15, 935, 4, 0, 2),
    (70, 474, 234, 597, -4, 0, 8, 0, 0),
    (72, 62, 166, 812, 6, -1198, 4, 2, 0),
    (74, 446, 233, 671, 5, 0, 8, 2, 1),
    (76, -391, 261, 163, 0, 725, 6, 2, 0),
    (78, -588, 247, 164, 0, -182, 6, 0, 3),
    (80, 451, 137, 462, 14, 1074, 4, 0, 0),
    (82, 845, 184, 387, 19, 205, 4, 0, 1),
    (84, 602, 57, 1227, 21, -512, 3, 4, 0),
    (88, 711, 253, 522, 43, 557, 3, 4, 0),
    (92, 421, 237, 789, 67, 467, 3, 4, 2),
    (94, 406, 218, 629, 72, 0, 8, 4, 0),
    (96, 623, 72, 464, 86, 814, 0, 4, 0),
    (98, 452, 95, 214, 89, -793, 0, 4, 1),
    (100, -511, 264, 182, 0, -41, 6, 1, 0),
    (104, 306, 273, 851, 0, 113, 5, 1, 0),
    (108, 327, 380, 926, 0, -52, 5, 3, 0),
    (110, 436, 129, 351, 0, 92, 5, 3, 1),
    (112, 616, 81, 196, -3, 395, 0, 0, 0),
    (114, 777, 237, 328, -8, 386, 0, 0, 2),
    (116, 448, 215, 595, -17, 962, 3, 2, 0),
    (118, 498, 241, 647, 0, 0, 8, 2, 3),
    (120, -300, 198, 629, -16, 1411, 1, 2, 0),
    (122, 419, 189, 513, -8, 732, 0, 2, 3),
    (124, 363, 131, 1099, 0, 811, 3, 3, 0),
    (128, 457, 243, 614, 0, -999, 1, 3, 0),
    (132, 707, 359, 281, 9, 363, 0, 3, 1),
    (134, 114, 207, 592, 7, -1644, 1, 3, 2),
    (136, -451, 282, 198, 0, -371, 6, 1, 0),
    (138, 274, 231, 748, 0, 499, 3, 1, 0),
    (140, -568, 252, 174, 0, 630, 6, 4, 3),
    (142, 456, 197, 433, 0, 0, 8, 4, 0),
    (144, 385, 188, 628, 0, 729, 7, 4, 0),
    (148, 517, 198, 422, 0, 0, 7, 4, 0),
    (152, 466, 253, 306, 0, -38, 7, 0, 1),
    (154, 440, 297, 146, 0, 12, 7, 0, 0),
]


def score(reel):
    root, meta = reel.bus(7)
    if meta["beats_per_bar"] != 3 or meta["frames"] != 11700:
        raise ValueError("expected the 156-bar waltz")
    values = signals(root, meta)

    def read(key):
        return values[key]

    def note(names, prop="pulse"):
        return np.maximum.reduce(
            [read("track." + n + "." + prop) for n in names.split()]
        )

    def spring(names, hz, decay):
        u = np.arange(130) / 60
        return np.tanh(
            np.convolve(
                note(names, "hit"), np.exp(-u / decay) * np.sin(2 * pi * hz * u)
            )[: meta["frames"]]
        )

    bar = np.arange(meta["frames"]) / 75
    piston = note("piston shoe")
    wheel = note("wheel bogie")
    hammer = note("hammer drum")
    strings = note("iron rust")
    motion = (
        1.0
        - np.clip((bar - 54) * 0.5, 0, 1)
        + np.clip((bar - 62) * 0.5, 0, 1)
        - np.clip((bar - 99), 0, 1)
        + np.clip((bar - 111.5) * 2.0, 0, 1)
        - np.clip((bar - 141) / 7, 0, 1)
    )
    pace = (
        2.7
        + 3.9 * wheel
        + 3.4 * piston
        + 2.7 * strings
        + 3.9 * read("audio.sub")
        + 2.1 * hammer
    ) * motion
    rush = np.interp(
        bar,
        [0, 8, 24, 30, 38, 48, 67, 71, 83, 98, 111, 119, 140, 146],
        [
            1.0,
            1.0,
            1.72,
            1.89,
            1.19,
            1.32,
            1.47,
            1.76,
            1.69,
            2.21,
            1.0,
            1.94,
            1.31,
            1.0,
        ],
    )
    distance = np.cumsum(pace * rush)
    rows = np.column_stack(
        [
            bar,
            distance,
            spring("wheel bogie", 4.6, 0.147),
            spring("hammer piston shoe", 7.0, 0.124),
            wheel,
            hammer,
            piston,
            strings,
            note("boiler chapel"),
            note("signal guard"),
            note("cinder arc spark"),
            note("traction flange"),
            note("boiler", "key"),
            note("steam whistle"),
            note("port starboard shoe"),
            motion,
            *[read("audio." + c) for c in ("sub", "body", "bite", "air")],
        ]
    )
    return np.asarray(rows, "f4")


def camera(s):
    bar, _, a, b = s[:4].tolist()
    i = max(j for j, r in enumerate(SHOTS) if r[0] <= bar)
    start, x, y, height, angle, pan, phase, gel, mask = SHOTS[i]
    stop = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else 156
    t = (bar - start) / (stop - start)
    if phase == 2 and start == 62:
        angle = 180 * t * t * (3.0 - 2.0 * t)
    if phase == 3 and 84 <= bar < 100:
        angle += 8.0 * t
    if phase == 8:
        angle += 7 * sin(t * pi) + 3.0 * float(s[6])
    if 100 <= bar < 112:
        a = b = 0.0
    x += pan * (t - 0.5)
    y += height * (0.0031 * a + 0.008 * b + 0.022 * sin(pi * (t - 0.5)))
    height *= 1.0 - 0.114 * (t - 0.5) - 0.009 * float(s[4]) - 0.011 * float(s[8])
    return (x, y, height, angle * pi / 180.0 + 0.0034 * b), (phase, gel, mask, t)


class Negative:
    def __init__(self, ctx, w, h, ss):
        self.ctx = ctx
        self.last = -2
        self.house = ctx.program(
            vertex_shader=SCREEN, fragment_shader=(HERE / "palace.frag").read_text()
        )
        self.glass = ctx.vertex_array(self.house, [])
        self.stage = ctx.texture((w * ss, h * ss), 4, dtype="f2")
        self.stage.repeat_x = self.stage.repeat_y = False
        self.frame = ctx.framebuffer([self.stage])
        self.images = []
        for i, (name, make) in enumerate(negatives().items(), 2):
            art = make()
            tex = ctx.texture(art.size, 4, art.tobytes())
            tex.build_mipmaps()
            tex.repeat_y = False
            self.house[name] = i
            tex.use(i)
            self.images.append(tex)
        self.noise = ctx.texture(
            (512, 512),
            1,
            np.random.default_rng(7507)
            .integers(0, 256, (512, 512), dtype="u1")
            .tobytes(),
        )
        self.noise.use(9)
        self.house["stock"] = 9
        self.lens = ctx.program(
            vertex_shader=SCREEN, fragment_shader=(HERE / "intaglio.frag").read_text()
        )
        self.lens["history"] = 1
        self.lens["stock"] = 9
        self.print = ctx.vertex_array(self.lens, [])
        self.film = [ctx.texture((w, h), 4, dtype="f2") for _ in range(2)]
        self.output = [ctx.framebuffer([f]) for f in self.film]
        print(len(self.images), "glass negatives", len(SHOTS), "setups", flush=True)

    def develop(self, k, state):
        return self.stage

    def draw(self, k, state):
        cam, cut = camera(state)
        for p in [self.house, self.lens]:
            for i, key in enumerate(["score", "rods", "hall", "air", "band"]):
                if key in p:
                    p[key].value = tuple(state[4 * i : 4 * i + 4])
            p["cut"].value = cut
        self.house["cam"].value = cam
        self.frame.use()
        self.glass.render(vertices=3)
        negative = self.develop(k, state)
        negative.build_mipmaps(max_level=5)
        negative.use(0)
        self.film[1 - k % 2].use(1)
        self.output[k % 2].use()
        self.lens["reset"] = self.last != k - 1
        self.print.render(vertices=3)
        self.last = k
        return self.output[k % 2].read(components=3, alignment=1)


if __name__ == "__main__":
    render(options(__doc__, 156), 7, score, Negative)
