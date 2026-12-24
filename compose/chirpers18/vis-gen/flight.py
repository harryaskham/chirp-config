"""Inside Lane, bars 13–24. Read only the specified seed-zero stereo master."""

import argparse
import hashlib
import json
import re
import subprocess as sp
import wave
from fractions import Fraction
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

ROOT = Path(__file__).resolve().parent
ART = ROOT / "art"
RATE = 48000
FPS = 24
START, LENGTH = 48, 48  # quarter notes, 4/4
YAML = "85cffacb3e0690798045208db3fbc46b74be8243194a1bf2dd6e3761e9a07d0c"
WAV = "0916df389db5ab62cdbf0b26b2830944abea23e3996b9c9a2aa706f9b00ce8e1"
PARTS = [
    "wrist",
    "light",
    "intake",
    "bloom",
    "iris",
    "long",
    "thread",
    "valve",
    "under",
    "step",
    "paper",
    "sand",
    "thumb",
    "heel",
]
FILES = [
    "lights.jpg",
    "terrace.jpg",
    "estuary.png",
    "ember.jpg",
    "sickle.png",
    "mirror.png",
    "upstairs.jpg",
]


def verify(path, expected):
    with open(path, "rb") as f:
        if hashlib.file_digest(f, "sha256").hexdigest() != expected:
            raise ValueError(f"wrong revision: {path}")


def score(data):
    if data["meta"]["title"] != "Inside Lane":
        raise ValueError("not the opener")
    parts = {t["name"]: t["score"] for t in data["tracks"]}
    for k, name in enumerate(PARTS):
        at = Fraction(-START)
        for token in parts[name].split():
            m = re.fullmatch(r"([^/]+)/([\d.]+)b(?:@([\d.]+))?", token)
            if not m:
                raise ValueError(token)
            notes, length, velocity = m.groups()
            d = Fraction(length)
            if notes != "R" and at + d > -8 and at < LENGTH:
                yield k, float(at), float(d), float(velocity), ord(notes[0])
            at += d
        if at < LENGTH:
            raise ValueError(f"short part: {name}")


def texture(path, actor):
    image = Image.open(path).convert("RGBA")
    if image.size != (1376, 768):
        raise ValueError((path, image.size))
    if not actor:
        return image
    rgba = np.array(image)
    r, g, b = rgba[:, :, :3].astype("f").transpose(2, 0, 1)
    key = g - np.maximum(r, b)
    alpha = Image.fromarray(np.clip((70 - key) * 4.6, 0, 255).astype("uint8"))
    rgba[:, :, 3] = np.array(alpha.filter(ImageFilter.MinFilter(3)))
    rgba[:, :, 1] = np.minimum(g, np.maximum(r, b) + 4)
    return Image.fromarray(rgba).convert("RGBa")  # premultiplied


def setup(f, rows):
    f.write(f"{len(rows)}\n".encode())
    for k, t, d, v, p in rows:
        f.write(f"{k} {t:.10f} {d:.10f} {v:.6f} {p}\n".encode())
    for i, name in enumerate(FILES):
        plate = texture(ART / name, 3 <= i <= 5)
        for j in range(4 if 3 <= i <= 5 else 1):
            f.write(plate.tobytes())
            if 3 <= i <= 5:
                plate = plate.reduce(2)


def read_picture(pipe):
    pixels = pipe.read(1280 * 720 * 3)
    if len(pixels) != 1280 * 720 * 3:
        raise ValueError("short frame")
    return pixels


def main():
    p = argparse.ArgumentParser()
    p.add_argument("song", type=Path)
    p.add_argument("wav", type=Path)
    p.add_argument("out", type=Path)
    p.add_argument("--frames", type=int, nargs="+", help="still frames, not a movie")
    p.add_argument(
        "--mute", choices=PARTS, action="append", default=[], help="visual only"
    )
    args = p.parse_args()
    verify(args.song, YAML)
    verify(args.wav, WAV)
    data = json.loads(args.song.read_bytes())
    rows = [e for e in score(data) if PARTS[e[0]] not in args.mute]
    beat = Fraction(60, data["tempo"])
    frames = round(beat * LENGTH * FPS)
    start = round(beat * START * RATE)
    samples = round(beat * (START + LENGTH) * RATE) - start
    with wave.open(str(args.wav)) as w:
        if (w.getnchannels(), w.getsampwidth(), w.getframerate()) != (2, 2, RATE):
            raise ValueError("expected stereo s16le 48k")
        if w.getnframes() < start + samples:
            raise ValueError("short master")
    if any(n < 0 or n >= frames for n in args.frames or []):
        raise ValueError("picture outside excerpt")
    print("events", len(rows), "samples", start, samples, "frames", frames, flush=True)
    indices = args.frames or range(frames)
    cmd = [str(ROOT / "flight"), str(float(beat * FPS)), *map(str, indices)]
    with sp.Popen(cmd, stdin=sp.PIPE, stdout=sp.PIPE) as draw:
        setup(draw.stdin, rows)
        draw.stdin.close()
        if args.frames:
            args.out.mkdir(exist_ok=True)
            for n in indices:
                plate = Image.frombytes("RGB", (1280, 720), read_picture(draw.stdout))
                with (args.out / f"{n:04d}.jpg").open("xb") as f:
                    plate.save(f, quality=94, subsampling=0)
        else:
            command = [
                "ffmpeg",
                "-nostdin",
                "-v",
                "error",
                "-n",
                "-filter_threads",
                "1",
                "-f",
                "rawvideo",
                "-video_size",
                "1280x720",
                "-pixel_format",
                "rgb24",
                "-framerate",
                str(FPS),
                "-i",
                "-",
                "-threads",
                "1",
                "-i",
                str(args.wav),
                "-map",
                "0:v",
                "-map",
                "1:a",
                "-af",
                f"atrim=start_sample={start}:end_sample={start + samples},asetpts=PTS-STARTPTS",
                "-c:a",
                "aac",
                "-b:a",
                "320k",
                "-c:v",
                "libx264",
                "-threads:v",
                "1",
                "-vf",
                "scale=out_color_matrix=bt709,format=yuv420p",
                "-colorspace",
                "bt709",
                "-preset",
                "veryfast",
                "-crf",
                "15",
                "-movflags",
                "+faststart",
                str(args.out),
            ]
            with sp.Popen(command, stdin=draw.stdout) as encode:
                draw.stdout.close()
                if encode.wait():
                    raise RuntimeError("encoding failed")
        if draw.wait():
            raise RuntimeError("camera failed")


if __name__ == "__main__":
    main()
