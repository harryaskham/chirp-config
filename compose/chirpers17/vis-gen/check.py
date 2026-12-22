#!/usr/bin/env python3
"""Decode one proof reel, check timing, flag holds and make a visual index. Not a flash-safety test."""

import argparse
import json
import subprocess
from pathlib import Path

import numpy as np
from album import Reel
from PIL import Image


def inspect(reel, movie, fps=30):
    probe = json.loads(
        subprocess.check_output(
            [
                "ffprobe",
                "-v",
                "error",
                "-show_streams",
                "-show_chapters",
                "-of",
                "json",
                str(movie),
            ]
        )
    )
    (video,) = [s for s in probe["streams"] if s["codec_type"] == "video"]
    (audio,) = [s for s in probe["streams"] if s["codec_type"] == "audio"]
    total = reel.cues["live_frames"]
    step = reel.rate // fps
    if float(video["start_time"]) != 0.0 or float(audio["start_time"]) != 0.0:
        raise ValueError("nonzero clock origin")
    count = (total + step - 1) // step
    if video["avg_frame_rate"] != f"{fps}/1" or int(video["nb_frames"]) != count:
        raise ValueError("picture length or rate mismatch")
    if (
        audio["sample_rate"] != "48000"
        or abs(float(audio["duration"]) * reel.rate - total) > 1
    ):
        raise ValueError("wrong audio clock")
    picks = []
    for i, (t, c) in enumerate(zip(reel.tracks, probe["chapters"], strict=True), 1):
        if t["title"] != c["tags"]["title"] or any(
            abs(float(c[f"{edge}_time"]) * reel.rate - t[f"album_{edge}"]) > 1
            for edge in ("start", "end")
        ):
            raise ValueError(f"chapter mismatch: {t['title']}")
        bar = t["frames"] / t["bars"]
        start = t["album_start"]
        picks.append(round((start + ({1: 16, 10: 4}.get(i, 0) + 0.83) * bar) / step))
        picks.extend(
            round((start + t["frames"] * f) / step) for f in (0.21, 0.54, 0.87)
        )
    print("Clock and ten chapter names match:", count, "pictures,", total, "samples")
    return count, picks


def scan(movie, count, picks, fps=30, observer=None):
    limit = round(14 * fps / 30)
    # Low-resolution luma rejects tiny changes in grain. Compare against the beginning
    # of a hold, not just adjacent frames, so a slow sustained pan is not mistaken for one.
    w, h = 224, 126
    sheet = Image.new("RGB", (4 * w, 10 * h))
    holds = []
    anchor = None
    since = 0
    n = 0
    with subprocess.Popen(
        [
            "ffmpeg",
            "-v",
            "error",
            "-xerror",
            "-threads",
            "3",
            "-filter_threads",
            "1",
            "-i",
            str(movie),
            "-map",
            "0:v",
            "-vf",
            f"scale={w}:{h}:flags=area",
            "-pix_fmt",
            "rgb24",
            "-f",
            "rawvideo",
            "-",
        ],
        stdout=subprocess.PIPE,
    ) as proc:
        while raw := proc.stdout.read(w * h * 3):
            if observer is not None:
                observer(n, np.frombuffer(raw, np.uint8).reshape(h, w, 3))
            if n in picks:
                j = picks.index(n)
                sheet.paste(
                    Image.frombytes("RGB", (w, h), raw), (w * (j % 4), h * (j // 4))
                )
            frame = (
                np.frombuffer(raw, np.uint8).reshape(h, w, 3)[::2, ::2].astype(np.int16)
            )
            if anchor is None or np.abs(frame - anchor).mean() > 2.3:
                if n - since >= limit:
                    holds.append((since, n))
                since, anchor = n, frame
            n += 1
        if proc.wait() or n != count:
            raise RuntimeError(f"decode stopped at {n}/{count}")
    if n - since >= limit:
        holds.append((since, n))
    sheet.save(movie.with_suffix(".index.jpg"), quality=93)
    print(n, "decoded;", len(holds), f"possible holds of {limit} pictures or longer")
    for a, b in sorted(holds, key=lambda pair: pair[0] - pair[1])[:16]:
        print(f"{a / fps:.2f}–{b / fps:.2f} s ({b - a} frames)")
    return holds


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder", type=Path)
    p.add_argument("movie", type=Path)
    p.add_argument("--fps", type=int, choices=[30, 60], default=30)
    a = p.parse_args()
    raise SystemExit(
        bool(scan(a.movie, *inspect(Reel(a.folder), a.movie, a.fps), a.fps))
    )
