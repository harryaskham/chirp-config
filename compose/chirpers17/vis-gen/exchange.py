#!/usr/bin/env python3
"""A Thousand Teeth → The Last Machine. On the exposed E the world rolls, not the clock."""

import argparse
import subprocess
import time
from pathlib import Path

from album import Reel
from PIL import Image
from print import SCREEN, driver, fresh, label, open_context, room


def performance(reel, wav):
    left = reel.section(9, "handoff")
    right = reel.section(10, "catch")
    boundary = right["album_start"]
    assert left["album_end"] == boundary
    bar = (right["album_end"] - boundary) // right["bars"]
    assert bar * left["bars"] == boundary - left["album_start"]
    start, stop = boundary - bar * 4, boundary + bar * 4
    distance = 0
    for tick, n, row in reel.extract(start, stop, wav):

        def part(name, prop="pulse", row=row):
            return float(row["track." + name + "." + prop])

        def audio(name, row=row):
            return float(row["audio." + name])

        string, reply, kick, snare, hats = (
            ("upper", "wrench", "boot", "snap", "link")
            if n == 9
            else ("viceL", "ripcord", "shoe", "crack", "ratchet")
        )
        since = (tick - boundary) / bar
        drive = part(string)
        answer = part(reply)
        air = audio("air")
        distance += (
            2.65 + 3.5 * drive + 2.5 * part(kick) + 1.1 * audio("sub")
        ) / reel.fps
        bend = part(reply, "gate") * (part(reply, "key") - 40) / 14
        yield (
            (since, distance, drive, answer),
            (part(kick), part(snare), part(hats), bend),
            (audio("sub"), audio("bite"), air, audio("flux")),
        )


def coast(reel, wav):
    section = reel.section(1, "coast")
    lo = section["start"]
    hi = section["end"]
    strike = None
    for sample, _, row in reel.extract(lo, hi, wav):
        x = (sample - lo) / (hi - lo)

        def get(name, prop="pulse", r=row):
            return float(r["track." + name + "." + prop])

        # Sign chooses the bank. Offset the age by one so that zero is a
        # dry pool even at the exact instant of a tap on the negative side.
        if get("shell", "hit") > 0:
            strike = sample, (-1 if get("shell", "key") < 40 else 1)
        wake = (
            0.0
            if strike is None
            else strike[1] * (1 + (sample - strike[0]) / reel.rate)
        )
        yield (
            (x, x * section["bars"], get("rotor", "gate"), get("rotor", "key")),
            (get("finger"), get("shell"), wake, get("rotor")),
            tuple(float(row["audio." + k]) for k in ("sub", "bite", "air", "flux")),
        )


def main(a):
    reel = Reel(a.folder)
    fresh(a.out)
    wav = a.out.with_suffix(".wav")
    fresh(wav)
    moves = list((coast if a.coast else performance)(reel, wav))
    w, h = a.width, a.width * 9 // 16
    assert w % 32 == 0
    ctx, low = open_context(a)
    print(ctx.info["GL_RENDERER"], flush=True)
    shader = ctx.program(
        vertex_shader=SCREEN,
        fragment_shader=Path(__file__)
        .with_name("coast.frag" if a.coast else "teeth.frag")
        .read_text(),
    )
    screen = ctx.vertex_array(shader, [])
    fbo = ctx.simple_framebuffer((w, h), components=3)
    fbo.use()
    if a.stills:
        a.out.mkdir(exist_ok=True)
    else:
        proc = subprocess.Popen(
            [
                "ffmpeg",
                "-v",
                "error",
                "-y",
                "-f",
                "rawvideo",
                "-pix_fmt",
                "rgb24",
                "-s",
                f"{w}x{h}",
                "-r",
                str(reel.fps),
                "-i",
                "-",
                "-i",
                str(wav),
                "-vf",
                f"vflip,photosensitivity=frames={reel.fps}:threshold=0.82:skip=4,format=yuv420p",
                "-c:v",
                "libx264",
                "-preset",
                "fast",
                "-crf",
                "18",
                "-threads",
                "3",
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
    t0 = time.monotonic()
    try:
        for k in a.stills or range(len(moves)):
            low = min(low, room(a.guard))
            for name, vec in zip(("score", "kit", "audio"), moves[k]):
                shader[name].value = vec
            screen.render(vertices=3)
            data = fbo.read(components=3, alignment=1)
            if a.stills:
                Image.frombytes("RGB", (w, h), data).transpose(
                    Image.Transpose.FLIP_TOP_BOTTOM
                ).save(a.out / f"{k:04}.png")
            else:
                proc.stdin.write(data)
    finally:
        if not a.stills:
            proc.stdin.close()
            if proc.wait():
                raise RuntimeError("ffmpeg failed")
    if not a.stills:
        label(a.out, [reel.bus(n)[1] for n in ([1] if a.coast else [9, 10])])
    print(
        len(a.stills or moves),
        "frames in",
        round(time.monotonic() - t0, 2),
        "s; min free",
        round(low, 2),
        "GiB",
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder", type=Path)
    p.add_argument("out", type=Path)
    driver(p)
    p.add_argument("--guard", type=Path)
    p.add_argument("--width", type=int, default=1280)
    p.add_argument("--stills", type=int, nargs="+")
    p.add_argument("--coast", action="store_true")
    main(p.parse_args())
