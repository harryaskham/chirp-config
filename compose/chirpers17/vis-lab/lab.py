"""Offscreen compute stage: linear HDR in, graded 60 Hz pictures out. One GL context, one process, guarded memory."""

import argparse
import contextlib
import ctypes
import os
import re
import subprocess
import time
from pathlib import Path

import join
import moderngl as gl
import numpy as np
from PIL import Image
from score import RATE, STEP, Song

HERE = Path(__file__).parent
FLOOR = 4.15 * 2**30


def source(name, **define):
    def grow(text):
        return re.sub(
            r'#include "(.+?)"', lambda m: grow((HERE / m[1]).read_text()), text
        )

    text = grow((HERE / name).read_text())
    head = "".join(f"#define {k} {v}\n" for k, v in define.items())
    return text.replace("\n", "\n" + head, 1)


def put(prog, **values):
    """Set the uniforms this program kept; a misspelt one is an error only if no program ever has it."""
    for k, v in join.camera(values).items():
        if k in prog:
            if isinstance(v, np.ndarray):
                prog[k].write(v.astype("f4").tobytes())
            else:
                prog[k].value = v


class Stage:
    LOOK = {
        "exposure": 1.0,
        "glow": 0.06,
        "grain": 0.05,
        "gate": 1.0,
        "fringe": 0.004,
        "vignette": 0.6,
        "contrast": 1.12,
        "saturation": 1.1,
        "tint": (1.0, 1.0, 1.0),
        "spread": 0.62,
        "aniso": (1.0, 1.0),
    }

    def __init__(self, ctx, w, h):
        self.ctx, self.w, self.h = ctx, w, h
        self.clock, self.clean_on, self.lit = None, True, False
        self.flush = ctypes.CDLL("libOpenGL.so.0").glFlush
        self.cleaner = ctx.compute_shader(source("clean.glsl"))
        self.light = self.hdr(w, h)
        self.out = ctx.texture((w, h), 4)
        self.post = ctx.compute_shader(source("post.glsl"))
        self.pyramid = ctx.compute_shader(source("bloom.glsl"))
        self.mips = []
        a, b = w, h
        for _ in range(7):
            a, b = max(2, a // 2), max(2, b // 2)
            self.mips.append(self.hdr(a, b))

    def hdr(self, w, h, parts=4, kind="f2"):
        t = self.ctx.texture((w, h), parts, dtype=kind)
        t.repeat_x = t.repeat_y = False
        return t

    def compute(self, name, **define):
        return self.ctx.compute_shader(source(name, **define))

    def run(self, prog, w, h, d=1, group=8):
        if self.clock is None:
            prog.run(-(-w // group), -(-h // group), d)
            self.ctx.memory_barrier()
            return
        self.ctx.finish()
        t = time.perf_counter()
        prog.run(-(-w // group), -(-h // group), d)
        self.ctx.memory_barrier()
        self.ctx.finish()
        self.clock.setdefault(prog.glo, []).append(1000 * (time.perf_counter() - t))

    def pace(self, j, deep=6):
        """Hand each sample over as its own small job, so the desktop can get in between; wait only now and then."""
        if j % deep == deep - 1:
            self.ctx.finish()
        else:
            self.flush()

    def finish(self, frame, light=None, **look):
        look = {**self.LOOK, **look}
        if self.lit:  # at a join the picture never goes dark
            look["gate"] = 1.0
        light = light or self.light
        clean, lone = look.pop("clean", 0) * self.clean_on, look.pop("lone", 0.0)
        if clean:
            light.use(0)
            self.light.bind_to_image(0, False, True)
            put(self.cleaner, src=0, sigma=clean, lone=lone)
            self.run(self.cleaner, self.w, self.h)
            light = self.light
        prev = light
        put(self.pyramid, src=0, spread=look["spread"], aniso=look["aniso"], up=0)
        for i, m in enumerate(self.mips):
            put(self.pyramid, first=int(i == 0))
            prev.use(0)
            m.bind_to_image(0, True, True)
            self.run(self.pyramid, *m.size)
            prev = m
        put(self.pyramid, up=1)
        for lo, hi in zip(self.mips[:0:-1], self.mips[-2::-1], strict=True):
            lo.use(0)
            hi.bind_to_image(0, True, True)
            self.run(self.pyramid, *hi.size)
        light.use(0)
        self.mips[0].use(1)
        self.out.bind_to_image(0, False, True)
        put(self.post, src=0, bloom=1, frame=frame, **look)
        self.run(self.post, self.w, self.h)
        return self.out.read()


def vram(guard):
    if guard is None:
        return float("inf")
    return int((guard / "mem_info_vram_total").read_text()) - int(
        (guard / "mem_info_vram_used").read_text()
    )


def look_at(eye, aim, roll=0.0):
    """Rows: right, up, back."""
    eye, aim = np.asarray(eye, float), np.asarray(aim, float)
    f = (aim - eye) / np.linalg.norm(aim - eye)
    r = np.cross(f, [0, 1, 0] if abs(f[1]) < 0.999 else [0, 0, 1])
    r /= np.linalg.norm(r)
    u = np.cross(r, f)
    c, s = np.cos(roll), np.sin(roll)
    return np.array([r * c + u * s, u * c - r * s, -f], "f4")


def ease(a, b, x):
    x = np.clip((x - a) / (b - a), 0, 1)
    return x * x * (3 - 2 * x)


def pin():
    """Hold every thread, the driver's too, to the cores in LAB_CPUS. Mesa resets the affinity of its own threads."""
    cpus = {int(x) for x in os.environ.get("LAB_CPUS", "").split(",") if x}
    for tid in os.listdir("/proc/self/task") if cpus else ():
        with contextlib.suppress(ProcessLookupError):
            if os.sched_getaffinity(int(tid)) != cpus:
                os.sched_setaffinity(int(tid), cpus)


def shoot(track, Piece, doc=""):
    p = argparse.ArgumentParser(description=doc)
    p.add_argument("reel", type=Path)
    p.add_argument("out", type=Path)
    p.add_argument("--device", type=int, help="EGL device index; software when absent")
    p.add_argument("--guard", type=Path)
    p.add_argument("--width", type=int, default=1280)
    p.add_argument("--spp", type=int, default=8)
    p.add_argument("--bars", type=float, nargs=2)
    p.add_argument(
        "--span", type=int, nargs=2, help="pictures, first and one past last"
    )
    p.add_argument(
        "--keys",
        type=int,
        nargs="*",
        default=(),
        help="pictures the finished file must be cuttable at",
    )
    p.add_argument("--stills", type=float, nargs="+", help="bars")
    p.add_argument(
        "--step", type=int, default=1, help="draw every Nth picture (rough cut)"
    )
    p.add_argument(
        "--join",
        nargs="*",
        default=(),
        choices=("head", "tail"),
        help="open from, or close on, the mirrored ball",
    )
    p.add_argument("--crf", type=int, default=19)
    p.add_argument(
        "--budget",
        type=float,
        default=50,
        help="seconds; close the clip cleanly after this",
    )
    p.add_argument("--profile", action="store_true")
    p.add_argument("--raw-noise", action="store_true", help="skip the noise filter")
    p.add_argument("--rate", default="15M", help="ceiling for the picture bit rate")
    p.add_argument("--cache", type=Path, default=Path("/dev/shm/take1/cache"))
    a = p.parse_args()
    if a.out.is_symlink() or a.out.is_file():
        raise FileExistsError(a.out)
    song = Song(a.reel, track, a.cache)
    if a.device is None:
        os.environ["LIBGL_ALWAYS_SOFTWARE"] = "1"
        ctx = gl.create_context(standalone=True, backend="egl", require=430)
    else:
        ctx = gl.create_context(
            standalone=True, backend="egl", require=430, device_index=a.device
        )
        if "7900" not in ctx.info["GL_RENDERER"]:
            raise RuntimeError(f"wrong device {ctx.info['GL_RENDERER']}")
    print(ctx.info["GL_RENDERER"], flush=True)
    w, h = a.width, a.width * 9 // 16
    stage = Stage(ctx, w, h)
    stage.clock, stage.clean_on = {} if a.profile else None, not a.raw_noise
    pin()
    piece = Piece(stage, song, a.spp)
    pin()
    enc = raw = None
    if a.stills:
        a.out.mkdir(parents=True, exist_ok=True)
        frames = [song.frame(b) for b in a.stills]
    else:
        lo, hi = a.bars or (0, song.bars)
        first, last = song.frame(lo), song.frame(hi) + (hi == song.bars)
        if a.span:
            first, last = a.span
        frames = range(first, last, a.step)
        cut = f"atrim=start_sample={first * STEP}:end_sample={min(last * STEP, song.samples)},asetpts=PTS-STARTPTS"
        raw = a.out.suffix == ".raw"
        enc = (
            None
            if raw
            else subprocess.Popen(
                [
                    "ffmpeg",
                    "-v",
                    "error",
                    "-f",
                    "rawvideo",
                    "-pix_fmt",
                    "rgba",
                    "-s",
                    f"{w}x{h}",
                    "-r",
                    str(60 / a.step),
                ]
                + [
                    "-i",
                    "-",
                    "-i",
                    str(song.folder / "mix.wav"),
                    "-af",
                    cut,
                    "-vf",
                    "vflip,format=yuv420p",
                ]
                + [
                    "-c:v",
                    "libx264",
                    "-preset",
                    "veryfast",
                    "-crf",
                    str(a.crf),
                    "-maxrate",
                    a.rate,
                    "-bufsize",
                    "30M",
                    "-filter_threads",
                    "1",
                    "-threads",
                    "3",  # one could not keep up with fine detail
                ]
                + (
                    [
                        "-force_key_frames",
                        ",".join(f"{(k - 0.25) / 60:.6f}" for k in a.keys),
                    ]
                    if a.keys
                    else []
                )
                + [
                    "-colorspace",
                    "bt709",
                    "-color_primaries",
                    "bt709",
                    "-color_trc",
                    "bt709",
                ]
                + [
                    "-c:a",
                    "aac",
                    "-b:a",
                    "256k",
                    "-movflags",
                    "+faststart",
                    str(a.out),
                ],
                stdin=subprocess.PIPE,
            )
        )
    if raw:  # one process at a time: keep the pictures, encode after
        sink = open(a.out, "wb")
    elif enc:
        sink = enc.stdin
    else:
        sink = None
    t0, low = time.monotonic(), float("inf")
    try:
        for i, k in enumerate(frames):
            low = min(low, vram(a.guard))
            if low < FLOOR:
                raise MemoryError("VRAM floor")
            join.weight = join.at(k, song.frames, "head" in a.join, "tail" in a.join)
            stage.lit = join.weight > 0
            pix = piece.draw(k)
            if i % 8 == 0:
                pin()
            if sink and time.monotonic() - t0 > a.budget:
                print("budget: stopped at picture", i, "of", len(frames), flush=True)
                frames = frames[: i + 1]
                sink.write(pix)
                break
            if sink:
                sink.write(pix)
            else:
                Image.frombytes("RGBA", (w, h), pix).convert("RGB").transpose(
                    Image.Transpose.FLIP_TOP_BOTTOM
                ).save(a.out / f"{k:05}.png")
            if i % 60 == 0:
                print(i, "/", len(frames), f"{time.monotonic() - t0:.1f}s", flush=True)
    finally:
        if sink:
            sink.close()
            if enc and enc.wait():
                raise RuntimeError("encoder failed")
    dt = time.monotonic() - t0
    for name, v in (stage.clock or {}).items():
        print(
            f"program {name}: {len(v) / len(frames):.0f} runs a picture, median {np.median(v):.2f} ms, max {max(v):.2f}"
        )
    print(
        f"{len(frames)} pictures {dt:.1f}s {1000 * dt / len(frames):.1f} ms each, free {low / 2**30:.2f} GiB"
    )


__all__ = ["RATE", "STEP", "Stage", "ease", "look_at", "put", "shoot"]
