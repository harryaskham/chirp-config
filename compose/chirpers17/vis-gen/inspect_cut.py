#!/usr/bin/env python3
"""Check a finished song daily. Spot rapid changes; not a safety certification."""

import argparse
import hashlib
import json
import subprocess
import wave
from collections import deque
from pathlib import Path

import numpy as np
from album import Reel
from PIL import Image


def metadata(reel, track, movie):
    _, bus = reel.bus(track)
    t = reel.tracks[track - 1]
    label = json.loads(movie.with_suffix(".json").read_text())
    plans = [t["plan"]]
    mixes = [bus["audio_sha256"]]
    if track == 10:
        plans.insert(0, reel.tracks[8]["plan"])
        mixes.insert(0, reel.bus(9)[1]["audio_sha256"])
    if label["plans"] != plans or label["audio"] != mixes or label["seed"] != 0:
        raise ValueError("unmatched take")
    with movie.open("rb") as f:
        if hashlib.file_digest(f, "sha256").hexdigest() != label["movie"]:
            raise ValueError("movie changed")
    probe = json.loads(
        subprocess.check_output(
            ["ffprobe", "-v", "error", "-show_streams", "-of", "json", str(movie)]
        )
    )
    v, a = probe["streams"]
    if (v["codec_type"], v["avg_frame_rate"], int(v["nb_frames"])) != (
        "video",
        "60/1",
        bus["frames"],
    ):
        raise ValueError("picture clock")
    if (a["codec_type"], int(a["sample_rate"])) != ("audio", 48000) or abs(
        48000 * float(a["duration"]) - bus["samples"]
    ) > 1:
        raise ValueError("sound clock")
    if any(float(s["start_time"]) != 0 for s in (v, a)):
        raise ValueError("non-zero start")
    return bus["frames"], t


def lag(reference, region):
    """Normalise every offset separately, so a louder neighbour can't win by level."""
    from scipy.signal import correlate

    length = len(reference)
    energy = np.concatenate(([0.0], np.cumsum(region * region)))
    dots = correlate(region, reference, mode="valid", method="fft")
    similarity = dots / (
        np.linalg.norm(reference)
        * np.sqrt(np.maximum(1.0, energy[length:] - energy[:-length]))
    )
    i = int(similarity.argmax())
    return i - (len(region) - length) // 2, float(similarity[i])


def audio_windows(stream, starts):
    """Keep the most recent 300 ms of signed 16-bit stereo, not the whole album.

    Each start is the first reference sample, 2400 after its left handle begins.
    Windows may touch, coincide, or overlap (including the clamped song edges).
    """
    stop = 0
    tail = b""
    for start in starts:
        if start < 2400 or start + 12000 < stop:
            raise ValueError("unordered correlation windows")
        while stop < start + 12000:
            n = min(16384, start + 12000 - stop)
            block = stream.read(4 * n)
            if len(block) != 4 * n:
                raise ValueError("short correlation window")
            tail = (tail + block)[-57600:]
            stop += n
        yield np.frombuffer(tail, "<i2").reshape(-1, 2)
    # Still decode the tail: a corrupt packet after the last probe must fail.
    while stream.read(65536):
        pass


def audible(w, section, start):
    """Move a silent correlation probe to the nearest audible 0.2 s in the same passage."""
    lo = max(2400, section["start"])
    hi = min(w.getnframes() - 12000, section["end"] - 9600)
    for d in range(0, 48001, 4800):
        for candidate in (start - d, start + d) if d else (start,):
            if not lo <= candidate <= hi:
                continue
            w.setpos(candidate)
            signal = (
                np.frombuffer(w.readframes(9600), "<i2").reshape(-1, 2).mean(axis=1)
            )
            if np.linalg.norm(signal) >= 10000:
                return candidate
    return start


def alignment(movie, wav, sections):
    checks = []
    with wave.open(str(wav)) as w:
        windows = []
        for section in sections:
            for pos in (0.12, 0.45, 0.81):
                start = round(
                    section["start"] + pos * (section["end"] - section["start"])
                )
                start = max(2400, min(start, w.getnframes() - 12000))
                if start + 12000 > w.getnframes():
                    raise ValueError("short correlation window")
                windows.append((audible(w, section, start), section["name"]))
        windows.sort()
        cmd = [
            "ffmpeg",
            "-v",
            "error",
            "-xerror",
            "-i",
            str(movie),
            "-map",
            "0:a:0",
            "-c:a",
            "pcm_s16le",
            "-f",
            "s16le",
            "-",
        ]
        with subprocess.Popen(cmd, stdout=subprocess.PIPE) as proc:
            decoded = audio_windows(proc.stdout, (k for k, _ in windows))
            for (start, name), pcm in zip(windows, decoded, strict=True):
                w.setpos(start)
                x = np.frombuffer(w.readframes(9600), "<i2").reshape(-1, 2).mean(axis=1)
                if np.linalg.norm(x) < 10000:
                    continue
                delta, score = lag(x, pcm.mean(axis=1))
                if abs(delta) > 1 or score < 0.9:
                    raise ValueError(
                        f"check {name} at {start}: lag {delta}, correlation {score:.3f}"
                    )
                checks.append((abs(delta), score))
            if proc.wait():
                raise RuntimeError("audio decode failed")
    if not checks:
        raise ValueError("no usable audio windows")
    return {
        "windows": len(checks),
        "max_lag_samples": max(d for d, _ in checks),
        "weakest": round(min(s for _, s in checks), 6),
    }


def review(reel, track, movie):
    count, t = metadata(reel, track, movie)
    w, h = 160, 90
    times = {
        round(s["start"] / 800) + min(19, (s["end"] - s["start"]) // 1600)
        for s in t["sections"]
    }
    times.update(round(k) for k in np.linspace(0, count - 2, 24))
    rows = (len(times) + 5) // 6
    board = Image.new("RGB", (w * 6, h * rows))
    stats = []
    recent = deque(maxlen=60)
    old = None
    run = longest = 0
    last = 0
    index = 0
    # Pipe directly: keep disk use bounded even at delivery resolution.
    with subprocess.Popen(
        [
            "ffmpeg",
            "-v",
            "error",
            "-xerror",
            "-threads",
            "3",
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
            if len(raw) != w * h * 3:
                raise RuntimeError("truncated frame")
            k = len(stats)
            if k in times:
                board.paste(
                    Image.frombytes("RGB", (w, h), raw), (index % 6 * w, index // 6 * h)
                )
                index += 1
            rgb = np.frombuffer(raw, np.uint8).reshape(-1, 3).astype("i2")
            y = (rgb[:, 0] * 2 + rgb[:, 1] * 7 + rgb[:, 2]) // 10
            if old is None:
                old = y
            change = y - old
            rising = int((change > 44).sum())
            falling = int((change < -44).sum())
            direction = 1 if rising > falling else -1
            reversal = max(rising, falling) > w * h * 0.25 and last != direction
            if reversal:
                last = direction
            recent.append(int(reversal))
            if np.mean(np.abs(change)) < 0.6:
                run += 1
            else:
                run = 0
            longest = max(longest, run)
            stats.append(
                [
                    np.mean(y),
                    np.mean(np.abs(change)),
                    max(rising, falling) / (w * h),
                    sum(recent),
                ]
            )
            old = y
        if proc.wait() or len(stats) != count:
            raise RuntimeError(f"incomplete decode {len(stats)} / {count}")
    data = np.array(stats)
    report = {
        "pictures": count,
        "audio": alignment(movie, reel.root / f"bus{track}" / "mix.wav", t["sections"]),
        "source_frames": t["frames"],
        "longest_low_motion": longest,
        "max_large_reversals_in_60": int(data[:, 3].max()),
        "peak_at_seconds": round(float(data[:, 3].argmax()) / 60, 3),
        "sections": {},
    }
    for section in t["sections"]:
        segment = data[round(section["start"] / 800) : round(section["end"] / 800)]
        report["sections"][section["name"]] = {
            "luma": round(float(segment[:, 0].mean()), 2),
            "motion": round(float(segment[:, 1].mean()), 2),
            "peak_area": round(float(segment[:, 2].max()), 3),
        }
    movie.with_suffix(".inspection.json").write_text(
        json.dumps(report, indent=2) + "\n"
    )
    board.save(movie.with_suffix(".index.jpg"), quality=94)
    print(json.dumps(report))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder", type=Path)
    p.add_argument("track", type=int, choices=range(1, 11))
    p.add_argument("movie", type=Path)
    args = p.parse_args()
    review(Reel(args.folder), args.track, args.movie)
