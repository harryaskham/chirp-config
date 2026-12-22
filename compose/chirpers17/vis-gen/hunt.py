#!/usr/bin/env python3
"""The Hounds Are In: bones, bog iron, blood moon. Offline joint animation on the seed-zero bus."""

import argparse
import csv
import subprocess
import time
from math import acos, atan2, cos, pi, sin
from pathlib import Path

import moderngl as gl
import numpy as np
from album import Reel
from kennel import PARTS, Cast, unit
from PIL import Image
from print import SCREEN, room

HERE = Path(__file__).parent
TAU = 2 * pi

# Time in bars, eye XYZ, aim XYZ, vertical field of view, roll, negative stock, cast size.
# One bar = 80 frames. The cut on the hand swap in Fang is deliberately not a crossfade.
SHOTS = [
    (0, 2.56, 2.06, 1.46, 1.04, 1.79, 0, 27, -9, 0, 1),
    (2, 1.8, 0.39, 4.9, 0.04, 1.26, 0, 36, 3, 0, 1),
    (4, -0.78, 0.23, 1.57, -0.38, 0.44, 0, 43, -14, 1, 1),
    (6, 4.9, 1.64, 2.14, -0.02, 1.46, 0, 28, -4, 0, 1),
    (8, 1.21, 0.68, 5.19, 0.22, 1.33, 0, 38, -5, 0, 2),
    (12, 3.4, 2.27, -1.02, 0.46, 1.51, 0, 32, 12, 2, 2),
    (14, 5.2, 0.28, 0.32, -0.02, 1.42, 0, 36, -5, 0, 2),
    (16, -2.2, 1.53, 5.5, -1.2, 1.39, 0, 39, 7, 0, 3),
    (20, -0.4, 7.9, 1.1, -0.5, 0.9, 0, 42, 21, 1, 3),
    (22, 2.08, 1.53, 1.63, 0.8, 1.63, 0, 27, 6, 0, 1),
    (24, 2.6, 0.25, 7.7, 0.13, 1.31, 0, 29, -3, 0, 3),
    (28, 3.8, 1.05, 7.1, -0.15, 1.81, 0, 42, -13, 3, 3),
    (32, 0.5, 0.24, 5.74, 0.01, 1.6, 0, 47, 9, 0, 3),
    (36, -2.0, 3.42, 3.98, -0.3, 1.57, 0, 48, 35, 2, 3),
    (38, 5.0, 1.6, -1.0, 1.01, 1.83, 0, 29, 5, 0, 2),
    (40, 1.06, 2.57, 7.35, -1.41, 1.23, -0.42, 32, -5, 0, 2),
    (43, 1.45, 2.04, 1.32, 1.12, 1.85, 0, 29, 0, 1, 1),
    (44, 1.1, 2.12, -7.84, -1.51, 1.31, 0.47, 36, 7, 2, 2),
    (47, 1.52, 2.05, -1.13, 1.11, 1.86, 0, 28, 0, 1, 1),
    (48, 4.17, 0.65, 2.58, 0.4, 1.44, 0, 32, 8, 0, 2),
    (52, -2.0, 0.73, 3.28, -0.75, 0.92, 0, 39, -17, 3, 1),
    (54, 2.75, 0.84, 5.3, 0.14, 1.26, 0, 33, 6, 2, 3),
    (56, 1.31, 2.19, 2.04, 1.08, 1.83, 0, 34, 4, 0, 1),
    (58, -3.1, 0.42, -4.2, -0.62, 0.94, -0.7, 39, -21, 1, 3),
    (60, 7.08, 1.63, 0.25, -0.64, 1.13, -0.3, 28, 0, 0, 3),
    (64, 0.13, 0.18, 4.71, -0.05, 1.51, 0, 39, -7, 3, 1),
    (66, 1.75, 2.11, 1.4, 1.08, 1.79, 0, 26, -8, 0, 1),
    (68, -3.72, 1.14, 4.73, -0.38, 1.43, 0, 42, 3, 2, 2),
    (72, 0.16, 1.82, 10.55, -0.17, 1.45, 0, 32, 0, 4, 1),
    (76, 2.32, 1.8, 1.12, 1.13, 1.8, 0, 30, 2, 4, 1),
    (80, 6.47, 1.96, 0.24, 1.12, 1.61, 0, 29, 0, 4, 3),
    (83, 2.24, 1.84, 0.53, 1.13, 1.77, 0, 21, 0, 1, 1),
    (84, 1.03, 1.43, 8.57, -0.47, 1.36, -0.6, 30, 0, 0, 3),
    (88, 4.0, 5.2, -4.9, 0.01, 1.4, -0.39, 42, 19, 3, 3),
    (92, 1.19, 0.43, 3.67, -0.56, 0.84, 0, 38, 4, 0, 2),
    (94, 0.12, 8.9, -1.51, -0.7, 0.93, 0, 39, 45, 2, 3),
    (96, -2.88, 1.56, 5.69, -0.38, 1.45, 0, 33, -3, 0, 3),
    (100, 4.93, 0.37, 0.79, 0, 1.16, 0, 39, -6, 2, 3),
    (102, 2.0, 1.79, 2.41, 0.9, 1.83, 0, 22, 8, 0, 1),
    (104, 0.33, 0.24, -5.7, 0.26, 1.19, 0, 36, 9, 1, 2),
    (108, -1.52, 0.68, 6.3, -0.48, 1.13, 0, 32, -6, 0, 3),
    (112, 3.17, 3.28, 2.79, 0.31, 1.42, 0, 35, 17, 3, 3),
    (114, 3.01, 0.46, 0.83, 0.27, 1.35, 0, 49, -15, 2, 1),
    (116, 0.84, 1.02, 6.64, 0.14, 1.55, 0, 46, 8, 0, 3),
    (120, -2.13, 4.82, 6.71, 0.24, 1.45, 0, 42, -14, 4, 3),
    (124, 5.66, 0.62, -0.23, 0.42, 1.64, 0, 38, -3, 0, 3),
    (128, 1.31, 1.99, 1.57, 1.04, 1.89, 0, 33, -5, 1, 1),
    (130, -1.04, 0.41, 3.92, -0.27, 1.43, 0, 47, -11, 2, 2),
    (132, 0.64, 1.08, 6.04, 0.1, 1.27, 0, 34, 0, 0, 1),
    (136, 1.94, 1.95, 1.71, 1.04, 1.84, 0, 31, -4, 4, 1),
    (138, 0.09, 1.6, 9.61, -0.21, 1.17, 0, 34, 0, 4, 1),
]


def ease(a, b, t):
    x = min(1, max(0, (t - a) / (b - a)))
    return x * x * (3 - 2 * x)


def affine(x, y, z, angle=0, yaw=0):
    s, c, s2, c2 = sin(angle), cos(angle), sin(yaw), cos(yaw)
    return np.array(
        [
            [c * c2, -s * c2, s2, x],
            [s, c, 0, y],
            [-c * s2, s * s2, c2, z],
            [0, 0, 0, 1],
        ],
        dtype="f4",
    )


def skeleton(i, bar, stride, speed, lift, sig, offset):
    gait = stride + 0.36 * i + 0.075 * sin(bar * 2.3 + i)
    t = gait * TAU
    a, s, throat, heel = sig
    m = []
    x, z = offset
    spring = sin(t) * speed
    chest = 1.39 + 0.117 * spring + 0.089 * heel + lift
    hips = 1.41 + 0.137 * sin(t + 2.0) * speed + lift
    m.append(affine(x, chest, z, -0.082 * spring))
    m.append(affine(x - 1.31 + 0.084 * spring, hips, z, 0.134 * spring))
    m.append(affine(x + 0.084, chest + 0.068, z, -0.04 + 0.21 * throat + 0.076 * a))
    head = affine(
        x + 0.724 + 0.19 * a,
        chest + 0.399 + 0.134 * throat - 0.056 * spring,
        z,
        0.16 * throat - 0.088 * a - 0.027 * spring,
        0.075 * sin(t * 0.5) + 0.157 * s,
    )
    m.append(head)
    m.append(head @ affine(0.022, -0.059, 0, -0.024 - 0.43 * a - 0.37 * throat))
    tx, ty = x - 1.53, hips + 0.085
    for j in range(7):
        r = (
            0.18
            + 0.30 * cos(t - j * 0.64) * speed
            + 0.21 * sin(j * 0.87)
            - 0.059 * j
            + 0.28 * s
        )
        m.append(affine(tx, ty, z, r))
        tx -= 0.218 * cos(r)
        ty -= 0.218 * sin(r)
    for j in range(4):
        # Asymmetric double suspension gallop. Plant the leading paw, solve back to the joint.
        front = j < 2
        side = (-1) ** j
        phi = (gait + [0, 0.141, 0.528, 0.667][j]) % 1.0
        contact = 0.34
        u = max(0.0, (phi - contact) / (1 - contact))
        lead = 0.74 - 1.48 * phi / contact if phi < contact else -0.74 * cos(u * pi)
        hang = sin(u * pi) ** 1.4 * speed
        bx = x + (0.037 if front else -1.31 + 0.084 * spring)
        by = chest if front else hips
        bz = z + side * (0.305 + 0.025 * hang)
        footx = bx + (0.11 if front else -0.11) + lead * speed + 0.07 * side
        footy = 0.114 + 0.44 * hang + lift * (1.11 + 0.14 * cos(t + j))
        pastern = (0.14 if front else 0.55) + hang * (-1.53 if front else 0.93)
        ax = footx - 0.34 * sin(pastern)
        ay = footy + 0.34 * cos(pastern)
        ulen, vlen = (0.646, 0.579) if front else (0.712, 0.623)
        dx, dy = ax - bx, ay - by
        d = max(
            abs(ulen - vlen) + 0.001,
            min(ulen + vlen - 0.001, (dx * dx + dy * dy) ** 0.5),
        )
        alpha = atan2(dx, -dy) + (-1 if front else 1) * acos(
            (ulen**2 + d * d - vlen**2) / (2 * ulen * d)
        )
        kx, ky = bx + ulen * sin(alpha), by - ulen * cos(alpha)
        beta = atan2(ax - kx, ky - ay)
        # Stretch the lower piston slightly at full reach, never disconnect a joint.
        lower = affine(kx, ky, bz, beta)
        lower[:3, 1] *= ((kx - ax) ** 2 + (ky - ay) ** 2) ** 0.5 / vlen
        m.extend(
            (
                affine(bx, by, bz, alpha),
                lower,
                affine(ax, ay, bz, pastern),
                affine(footx, footy, bz, hang * (-0.51 if front else 0.28)),
            )
        )
    assert len(m) == PARTS
    return m


def view(eye, target, roll):
    look = unit(target - eye)
    right = unit(np.cross(look, [0.0, 1.0, 0.0]))
    right = right * cos(roll) + np.cross(right, look) * sin(roll)
    return np.asarray([right, np.cross(right, look), -look], dtype="f4")


def sequence(reel):
    folder, b = reel.bus(3)
    assert b["samples"] == 8960000 and b["frames"] == 11200 and b["seed"] == 0
    with (folder / "frames.csv").open() as f:
        reader = csv.reader(f)
        names = next(reader)
        values = np.array(list(reader), dtype="f4").T

    def group(*keys):
        return np.maximum.reduce(
            [values[names.index(f"track.{key}.pulse")] for key in keys]
        )

    def sound(key):
        return values[names.index("audio." + key)]

    a = group("fence", "runner", "fox", "chaser", "padlock")
    b2 = group("wire", "hare", "quarry", "knuckle", "spur")
    c = group("throat", "howl", "pack", "breath", "muzzle", "snarl")
    kit = group("heel", "drop", "ground")
    snap = group("snap", "skin", "tag")
    dust = group("dust", "shower", "scatter", "chain", "ratchet")
    bars = np.arange(b["frames"]) / 80.0
    speeds = np.array(
        [
            (0.37 + 0.63 * ease(6.0, 9.0, t))
            * (1 - 0.987 * ease(68.0, 72.0, t) * (1 - ease(83.4, 84.0, t)))
            * (1 - 0.98 * ease(135.4, 139.0, t))
            for t in bars
        ]
    )
    drive = np.cumsum((0.021 + kit * 0.005 + a * 0.002 + snap * 0.0018) * speeds)
    return np.column_stack(
        (
            bars,
            drive,
            speeds,
            kit,
            snap,
            dust,
            a,
            b2,
            c,
            sound("sub"),
            sound("bite"),
            sound("air"),
            group("hound", "wolf", "ram", "latch"),
            group("hare", "fox", "spur", "quarry"),
            group("chain", "drag", "pack"),
            group("breath", "tag", "shell"),
        )
    )


def pose(state):
    (
        bar,
        stride,
        speed,
        heel,
        snap,
        _dust,
        a,
        b,
        call,
        sub,
        _bite,
        _air,
        hound,
        hare,
        chain,
        tag,
    ) = map(float, state)
    idx = max(i for i, s in enumerate(SHOTS) if s[0] <= bar)
    start, x, y, z, tx, ty, tz, fov, roll, style, count = SHOTS[idx]
    end = SHOTS[idx + 1][0] if idx + 1 < len(SHOTS) else 140
    u = (bar - start) / (end - start)
    glide = 0.5 - u
    eye = np.array([x, y, z], float)
    aim = np.array([tx, ty, tz], float)
    eye += glide * np.array(
        [0.54 if abs(z) > 3 else 0.18, 0.18, 0.32 if z > 0 else -0.32]
    )
    eye[1] += 0.032 * snap * sin(212.0 * bar) + 0.032 * sub
    eye[0] += 0.033 * snap * cos(111.0 * bar)
    if 138 <= bar < 140:
        eye[2] += u * u * 4.7
    camera = view(eye, aim, roll * pi / 180 + 0.025 * snap + 0.08 * glide)
    lens = (
        1.0 / np.tan(fov * pi / 360) * (1 + 0.032 * heel + 0.018 * sub + 0.07 * glide)
    )
    pack = []
    offsets = []
    for i in range(count):
        if i == 0:
            pos = (0.028 * sin(bar * 3.0), 0.0)
        elif i == 1:
            pos = (-1.35 + 0.88 * sin(0.72 * bar) + 0.35 * hare, -2.24)
        else:
            pos = (-2.89 + 1.37 * sin(0.61 * bar), -4.36)
        if 40 <= bar < 48 and i:
            pos = (
                -3.25 + 1.24 * cos((bar - 40) * pi * 0.5) + 0.32 * hare,
                -1.54 if bar < 44 else 1.54,
            )
        if 40 <= bar < 48 and not i:
            pos = (0.38 + 0.31 * tag, 0.0)
        if 80 <= bar < 84 and i:
            pos = (-1.32, -1.43 if i == 1 else 1.43)
        offsets.append(pos)
        jump = 0.28 * hare if i == 1 else 0.0
        for centre in (29.0, 32.86, 36.94, 118.68, 122.72, 126.82):
            jump += max(0.0, 1.0 - ((bar - centre - 0.37 * i) / 0.55) ** 2) ** 2 * (
                0.61 if i == 0 else 1.21
            )
        notes = (
            [a, b, max(hound, hare)][i],
            snap,
            call if i == 0 else max(hare, chain),
            heel,
        )
        pack += skeleton(i, bar, stride, speed, jump, notes, pos)
    bones = np.array(pack, dtype="f4")
    return (
        eye,
        camera,
        lens,
        bones,
        count,
        (style, u, idx, bar),
        np.asarray(offsets + [(99, 99)] * (3 - count), "f4"),
    )


class Hunt:
    def __init__(self, ctx, w, h, ss):
        self.ctx = ctx

        def shader(file):
            return (HERE / file).read_text()

        self.scenery = ctx.program(
            vertex_shader=SCREEN, fragment_shader=shader("marsh.frag")
        )
        self.world = ctx.vertex_array(self.scenery, [])
        self.actor = ctx.program(
            vertex_shader=shader("race.vert"), fragment_shader=shader("race.frag")
        )
        sculpt = Cast().build()
        print(len(sculpt) // 3, "triangles per animal", flush=True)
        mesh = ctx.buffer(sculpt.tobytes())
        self.cast = ctx.vertex_array(
            self.actor, [(mesh, "3f 3f 2f", "point", "normal", "tag")]
        )
        self.map = ctx.depth_texture((1536, 1536))
        self.map.repeat_x = self.map.repeat_y = False
        self.shadow = ctx.framebuffer(depth_attachment=self.map)
        self.shadow_program = ctx.program(
            vertex_shader=shader("shadow.vert"),
            fragment_shader="#version 330\nvoid main(){}",
        )
        self.shadow_cast = ctx.vertex_array(
            self.shadow_program, [(mesh, "3f 12x 2f", "point", "tag")]
        )
        self.actor["depthMap"] = 3
        self.scenery["depthMap"] = 3
        self.post = ctx.program(
            vertex_shader=SCREEN, fragment_shader=shader("bite.frag")
        )
        self.press = ctx.vertex_array(self.post, [])
        size = w * ss, h * ss
        self.light = ctx.texture(size, 4, dtype="f2")
        self.light.repeat_x = self.light.repeat_y = False
        self.main = ctx.framebuffer([self.light], ctx.depth_renderbuffer(size))
        self.frame = ctx.texture((w, h), 3)
        self.proof = ctx.framebuffer([self.frame])
        self.shutter = ctx.program(
            vertex_shader=SCREEN, fragment_shader=shader("shutter.frag")
        )
        self.shutter["history"] = 1
        self.expose = ctx.vertex_array(self.shutter, [])
        self.past = [ctx.texture((w, h), 4, dtype="f2") for _ in range(2)]
        self.views = [ctx.framebuffer([t]) for t in self.past]
        self.noise = ctx.texture(
            (1024, 1024),
            1,
            np.random.default_rng(1379)
            .integers(0, 256, (1024, 1024), dtype="u1")
            .tobytes(),
        )
        self.noise.build_mipmaps()
        self.noise.use(2)
        self.scenery["scaleMap"] = 2
        self.actor["scaleMap"] = 2
        self.last = -2

    def draw(self, k, state):
        eye, camera, lens, bones, count, cut, centres = pose(state)
        ctx = self.ctx
        for prog in (self.scenery, self.actor, self.post):
            for j, name in enumerate(("clock", "kit", "band", "calls")):
                if name in prog:
                    prog[name].value = tuple(state[4 * j : 4 * j + 4])
            if "cut" in prog:
                prog["cut"].value = cut
            if "eye" in prog:
                prog["eye"].value = tuple(eye)
            if "lens" in prog:
                prog["lens"].value = lens
            if "camera" in prog:
                prog["camera"].write(camera.T.tobytes())
        self.post["level"].value = tuple(camera[:, 1])
        self.post["lens"].value = lens
        self.shadow_program["bones"].write(
            bones.transpose(0, 2, 1).tobytes() + bytes((3 - count) * PARTS * 64)
        )
        self.shadow.use()
        self.shadow.clear(depth=1.0)
        ctx.enable(gl.DEPTH_TEST)
        self.shadow_cast.render(instances=count)
        self.map.use(3)
        self.scenery["centres"].write(centres.tobytes())
        self.actor["bones"].write(
            bones.transpose(0, 2, 1).tobytes() + bytes((3 - count) * PARTS * 64)
        )
        self.main.use()
        self.main.clear(depth=1.0)
        ctx.disable(gl.DEPTH_TEST)
        self.world.render(vertices=3)
        ctx.enable(gl.DEPTH_TEST)
        self.actor["mirror"].value = -1.0
        self.cast.render(instances=count)
        if state[0] < 139.0:
            self.actor["mirror"].value = 1.0
            self.cast.render(instances=count)
        ctx.disable(gl.DEPTH_TEST)
        self.light.build_mipmaps(max_level=6)
        self.light.use(0)
        self.proof.use()
        self.press.render(vertices=3)
        self.frame.use(0)
        self.past[1 - k % 2].use(1)
        self.views[k % 2].use()
        self.shutter["reset"] = self.last != k - 1
        self.expose.render(vertices=3)
        self.last = k
        return self.views[k % 2].read(components=3, alignment=1)


def main(args):
    reel = Reel(args.folder)
    states = sequence(reel)
    lo, hi = args.bars
    if not 0 <= lo < hi <= 140 or args.width % 32:
        raise ValueError("bars must fit 0..140; width must be a multiple of 32")
    start, stop = lo * 80, hi * 80
    folder, meta = reel.bus(3)
    w, h = args.width, args.width * 9 // 16
    if w * args.ss > 2880:
        raise ValueError("shared GPU preview limit")
    low = room(args.guard)
    if args.guard and low < 5:
        raise RuntimeError("GPU busy")
    ctx = gl.create_standalone_context(backend="egl", device_index=args.device)
    print(ctx.info["GL_RENDERER"], flush=True)
    engine = Hunt(ctx, w, h, args.ss)
    frames = args.stills or range(start, stop)
    if args.stills:
        args.out.mkdir(parents=True, exist_ok=True)
    else:
        proc = subprocess.Popen(
            [
                "ffmpeg",
                "-y",
                "-v",
                "error",
                "-f",
                "rawvideo",
                "-pix_fmt",
                "rgb24",
                "-s",
                f"{w}x{h}",
                "-r",
                "60",
                "-i",
                "-",
                "-i",
                str(folder / "mix.wav"),
                "-af",
                f"atrim=start_sample={start * 800}:end_sample={stop * 800},asetpts=PTS-STARTPTS",
                "-vf",
                "vflip,format=yuv420p",
                "-c:v",
                "libx264",
                "-preset",
                "veryfast",
                "-crf",
                str(args.crf),
                "-threads",
                "3",
                "-c:a",
                "aac",
                "-b:a",
                "256k",
                "-movflags",
                "+faststart",
                str(args.out),
            ],
            stdin=subprocess.PIPE,
        )
    t0 = time.monotonic()
    try:
        for i, k in enumerate(frames):
            low = min(low, room(args.guard))
            pix = engine.draw(k, states[k])
            if args.stills:
                Image.frombytes("RGB", (w, h), pix).transpose(
                    Image.Transpose.FLIP_TOP_BOTTOM
                ).save(args.out / f"{k:05}.png")
            else:
                proc.stdin.write(pix)
            if i % 800 == 0:
                print(
                    i,
                    "/",
                    len(frames),
                    round(time.monotonic() - t0, 2),
                    "seconds, min free GiB",
                    round(low, 2),
                    flush=True,
                )
    finally:
        if not args.stills:
            proc.stdin.close()
            if proc.wait():
                raise RuntimeError("encoder failed")
    if not args.stills:
        from print import label

        label(args.out, [meta])
    print(
        "done",
        len(frames),
        "frames",
        round(time.monotonic() - t0, 2),
        "seconds, min free GiB",
        round(low, 2),
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder", type=Path)
    p.add_argument("out", type=Path)
    p.add_argument("--device", type=int, required=True)
    p.add_argument("--guard", type=Path)
    p.add_argument("--width", type=int, default=1280)
    p.add_argument("--ss", type=int, choices=(1, 2), default=1)
    p.add_argument("--crf", type=int, default=18)
    p.add_argument(
        "--bars", type=int, nargs=2, default=(0, 140), help="zero based, end exclusive"
    )
    p.add_argument("--stills", type=int, nargs="+")
    main(p.parse_args())
