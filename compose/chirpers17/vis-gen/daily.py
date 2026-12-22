"""Common 60 Hz offscreen shot driver. Runs on a pinned, sample-accurate bus."""

import argparse
import csv
import os
import subprocess
import time
from math import cos, sin
from pathlib import Path

import moderngl as gl
import numpy as np
from album import Reel
from PIL import Image
from print import room


def unit(v):
    return v / np.linalg.norm(v)


def view(eye, target, roll):
    look = unit(target - eye)
    right = unit(np.cross(look, [0.0, 1.0, 0.0]))
    right = right * cos(roll) + np.cross(right, look) * sin(roll)
    return np.asarray([right, np.cross(right, look), -look], dtype="f4")


def signals(folder, meta):
    """One dense matrix, indexed without retaining the (much larger) strings."""
    with (folder / "frames.csv").open() as f:
        rows = csv.reader(f)
        header = next(rows)
        n = meta["frames"]
        data = np.empty((n, len(header)), "f4")
        count = 0
        for i, row in enumerate(rows):
            if (
                i >= n
                or len(row) != len(header)
                or int(row[0]) != i + 1
                or int(row[1]) != i * 800
            ):
                raise ValueError(f"invalid 60 Hz signal row {i}")
            data[i] = row
            count += 1
        if count != n or not np.isfinite(data).all():
            raise ValueError("truncated or non-finite 60 Hz signals")
    return dict(zip(header, data.T, strict=True))


def span(t, lo, hi):
    """Use absolute bar coordinates, never an integer frames-per-bar accumulator."""

    def sample(bar):
        return round(bar * 48000 * 60 * t["beats_per_bar"] / t["bpm"])

    if sample(t["bars"]) != t["frames"]:
        raise ValueError("expected a constant tempo track")
    start = round(sample(lo) / 800)
    end = sample(hi) if hi == t["bars"] else round(sample(hi) / 800) * 800
    return start, (end + 799) // 800, end


def render(args, track, performance, renderer):
    reel = Reel(args.folder)
    states = performance(reel)
    t = reel.tracks[track - 1]
    bars = t["bars"]
    if len(states) != (t["frames"] + 799) // 800:
        raise ValueError("wrong 60 Hz signal length")
    lo, hi = args.bars
    if not 0 <= lo < hi <= bars or args.width % 32:
        raise ValueError("bars must fit the track; width must be a multiple of 32")
    start, stop, end = span(t, lo, hi)
    if not args.stills and args.out.exists() and args.out.stat().st_nlink > 1:
        raise ValueError("linked print; render to a fresh path")
    folder, meta = reel.bus(track)
    w, h = args.width, args.width * 9 // 16
    if w * args.ss > 2880:
        raise ValueError("shared GPU preview limit")
    if args.software:
        if args.guard:
            raise ValueError("use a hardware guard with --device, not --software")
        os.environ.update(
            LIBGL_ALWAYS_SOFTWARE="1",
            GALLIUM_DRIVER="llvmpipe",
            EGL_PLATFORM="surfaceless",
        )
        ctx = gl.create_standalone_context(backend="egl")
        if "llvmpipe" not in ctx.info["GL_RENDERER"].lower():
            raise RuntimeError("Mesa llvmpipe required for software rendering")
        low = 0
    else:
        low = room(args.guard)
        if args.guard and low < 5:
            raise RuntimeError("GPU busy")
        ctx = gl.create_standalone_context(backend="egl", device_index=args.device)
    print(ctx.info["GL_RENDERER"], flush=True)
    engine = renderer(ctx, w, h, args.ss)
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
                f"atrim=start_sample={start * 800}:end_sample={end},asetpts=PTS-STARTPTS",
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
    if not args.stills and (lo, hi) == (0, bars):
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


def options(doc, bars):
    p = argparse.ArgumentParser(description=doc)
    p.add_argument("folder", type=Path)
    p.add_argument("out", type=Path)
    driver = p.add_mutually_exclusive_group(required=True)
    driver.add_argument("--device", type=int)
    driver.add_argument(
        "--software", action="store_true", help="use Mesa llvmpipe (CPU)"
    )
    p.add_argument("--guard", type=Path)
    p.add_argument("--width", type=int, default=1280)
    p.add_argument("--ss", type=int, choices=(1, 2), default=1)
    p.add_argument("--crf", type=int, default=18)
    p.add_argument(
        "--bars", type=int, nargs=2, default=(0, bars), help="zero based, end exclusive"
    )
    p.add_argument("--stills", type=int, nargs="+")
    return p.parse_args()
