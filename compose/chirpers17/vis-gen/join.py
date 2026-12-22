#!/usr/bin/env python3
"""Review a cut between full-song prints, hearing the source samples, never two AAC tails."""

import argparse
import json
import subprocess
import tempfile
import wave
from pathlib import Path

from album import Reel
from inspect_cut import metadata

NAMES = {
    1: "mill-01",
    2: "relay-01",
    3: "hounds-01",
    4: "foundry-01",
    5: "knife-01",
    6: "disco-01",
    7: "transit-01",
    8: "turns-01",
    9: "fang-01",
    10: "machine-01",
}


def splice(reel, track, out, seconds=6, width=768):
    edge = reel.tracks[track - 1]["album_end"]
    duration = seconds * reel.rate
    if seconds <= 0 or duration > min(
        t["frames"] for t in reel.tracks[track - 1 : track + 1]
    ):
        raise ValueError("choose a positive number of seconds inside both prints")
    frames = seconds * reel.fps
    if width % 32:
        raise ValueError("width must be a multiple of 32")
    start = round((edge - duration) / reel.step) - round(
        reel.tracks[track - 1]["album_start"] / reel.step
    )
    # The complete left picture span may end part-way through its last exposure.
    if (
        start < 0
        or start + frames
        > (reel.tracks[track - 1]["frames"] + reel.step - 1) // reel.step
    ):
        raise ValueError("missing left picture")
    left, right = [reel.root / (NAMES[i] + ".mp4") for i in (track, track + 1)]
    for i, p in enumerate([left, right], track):
        metadata(reel, i, p)
    with tempfile.TemporaryDirectory() as tmp:
        audio = Path(tmp) / "join.wav"
        with wave.open(str(audio), "wb") as dest:
            dest.setparams((2, 2, reel.rate, 0, "NONE", ""))
            for i in (track, track + 1):
                with wave.open(str(reel.root / f"bus{i}" / "mix.wav")) as source:
                    if i == track:
                        source.setpos(source.getnframes() - duration)
                    dest.writeframesraw(source.readframes(duration))
            if dest.getnframes() != duration * 2:
                raise ValueError("short join")
        filt = f"trim=end_frame={frames},setpts=PTS-STARTPTS,scale={width}:-2:flags=area,setsar=1"
        subprocess.run(
            [
                "ffmpeg",
                "-v",
                "error",
                "-xerror",
                "-n",
                "-ss",
                str(start / reel.fps),
                "-i",
                str(left),
                "-i",
                str(right),
                "-i",
                str(audio),
                "-filter_complex",
                f"[0:v]{filt}[l];[1:v]{filt}[r];[l][r]concat=n=2:v=1:a=0[out]",
                "-map",
                "[out]",
                "-map",
                "2:a",
                "-c:v",
                "libx264",
                "-threads",
                "3",
                "-crf",
                "16",
                "-preset",
                "veryfast",
                "-c:a",
                "aac",
                "-b:a",
                "256k",
                "-movflags",
                "+faststart",
                str(out),
            ],
            check=True,
        )
    v, a = json.loads(
        subprocess.check_output(
            ["ffprobe", "-v", "error", "-show_streams", "-of", "json", str(out)]
        )
    )["streams"]
    if (
        int(v["nb_frames"]) != 2 * frames
        or v["avg_frame_rate"] != "60/1"
        or abs(float(a["duration"]) * reel.rate - 2 * duration) > 1
    ):
        raise ValueError("join clock mismatch")
    print(edge, "at picture", frames, "of", frames * 2, "(zero based)")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder", type=Path)
    p.add_argument("left", type=int, choices=sorted(NAMES)[:-1])
    p.add_argument("out", type=Path)
    p.add_argument("--seconds", type=int, default=6)
    p.add_argument("--width", type=int, default=768)
    a = p.parse_args()
    splice(Reel(a.folder), a.left, a.out, a.seconds, a.width)
