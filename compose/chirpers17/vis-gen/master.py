#!/usr/bin/env python3
"""Assemble native-rate Rated for Violence from ten signed-off song prints. Never join AAC tails."""

import argparse
import itertools
import json
import subprocess
import tempfile
import wave
from pathlib import Path

from album import Reel
from check import inspect
from inspect_cut import alignment, metadata
from join import NAMES
from print import digest, fresh


def cuts(reel):
    """Each song starts at its nearest absolute exposure. Keep the partial last exposure."""
    edges = [round(t["album_start"] / reel.step) for t in reel.tracks]
    edges.append((reel.cues["live_frames"] + reel.step - 1) // reel.step)
    return [b - a for a, b in itertools.pairwise(edges)]


def chapters(reel, path):
    with path.open("x") as out:
        print(
            ";FFMETADATA1",
            "artist=chirpers",
            "title=Rated for Violence",
            sep="\n",
            file=out,
        )
        for t in reel.tracks:
            title = t["title"]
            for delim in ["\\", ";", "#", "=", "\n"]:
                title = title.replace(delim, "\\" + delim)
            print(
                "[CHAPTER]",
                "TIMEBASE=1/48000",
                "START=" + str(t["album_start"]),
                "END=" + str(t["album_end"]),
                "title=" + title,
                sep="\n",
                file=out,
            )


def sound(reel, wav):
    with wave.open(str(wav), "wb") as dest:
        dest.setparams((2, 2, reel.rate, 0, "NONE", ""))
        for i, t in enumerate(reel.tracks, 1):
            with wave.open(str(reel.root / f"bus{i}" / "mix.wav")) as src:
                if (
                    src.getparams()[:3] != dest.getparams()[:3]
                    or src.getnframes() != t["frames"]
                ):
                    raise ValueError("untrimmed source")
                dest.writeframesraw(src.readframes(t["frames"]))
        if dest.getnframes() != reel.cues["live_frames"]:
            raise ValueError("short album")


def encode(paths, lengths, wav, meta, movie, width, crf):
    if width <= 0 or width % 32:
        raise ValueError("width must be a positive multiple of 32")
    cmd = ["ffmpeg", "-v", "error", "-xerror", "-n", "-filter_complex_threads", "2"]
    graph = []
    outs = []
    for i, (path, n) in enumerate(zip(paths, lengths, strict=True)):
        cmd += ["-threads", "2", "-i", str(path)]
        # r04's last 35 samples cross a global picture boundary after the
        # final local picture. Extend only the last image, never the audio.
        tail = "tpad=stop=1:stop_mode=clone," if i == len(paths) - 1 else ""
        graph.append(
            f"[{i}:v:0]{tail}trim=end_frame={n},setpts=PTS-STARTPTS,scale={width}:{width * 9 // 16}:flags=lanczos,setsar=1,format=yuv420p[v{i}]"
        )
        outs.append(f"[v{i}]")
    count = len(paths)
    graph.append(
        "".join(outs) + f"concat=n={count}:v=1:a=0,settb=1/60,setpts=N[picture]"
    )
    cmd += [
        "-i",
        str(wav),
        "-i",
        str(meta),
        "-filter_complex",
        ";".join(graph),
        "-map",
        "[picture]",
        "-map",
        f"{count}:a:0",
        "-map_chapters",
        str(count + 1),
        "-map_metadata",
        str(count + 1),
        "-c:v",
        "libx264",
        "-r",
        "60",
        "-fps_mode",
        "cfr",
        "-preset",
        "veryfast",
        "-crf",
        str(crf),
        "-threads",
        "3",
        "-c:a",
        "aac",
        "-b:a",
        "320k",
        "-movie_timescale",
        "48000",
        "-movflags",
        "+faststart",
        str(movie),
    ]
    subprocess.run(cmd, check=True)


def master(reel, movie, width=1280, crf=17):
    receipt = movie.with_suffix(".master.json")
    for path in (movie, receipt):
        fresh(path)
        if path.exists():
            raise FileExistsError(path)
    lengths = cuts(reel)
    paths = []
    sources = []
    for i, n in enumerate(lengths, 1):
        path = reel.root / (NAMES[i] + ".mp4")
        have, _ = metadata(reel, i, path)
        if have - n not in (0, 1) and not (i == len(lengths) and n == have + 1):
            raise ValueError(f"impossible exposure at {i}: {n}/{have}")
        inputs = json.loads(path.with_suffix(".json").read_text())
        sources.append(dict(inputs, print=path.name, frames=n))
        paths.append(path)
        print(i, path.name, n, "of", have, flush=True)
    with tempfile.TemporaryDirectory(dir=movie.parent) as tmp:
        wav = Path(tmp) / "mix.wav"
        meta = Path(tmp) / "chapters.ffmeta"
        target = Path(tmp) / "proof.mp4"
        chapters(reel, meta)
        sound(reel, wav)
        encode(paths, lengths, wav, meta, target, width, crf)
        count, _ = inspect(reel, target, fps=60)
        sections = [
            {"name": s["name"], "start": s["album_start"], "end": s["album_end"]}
            for t in reel.tracks
            for s in t["sections"]
        ]
        checks = alignment(target, wav, sections)
        print("Album audio:", checks, flush=True)
        data = {
            "config": reel.cues["config_sha"],
            "sources": sources,
            "width": width,
            "crf": crf,
            "pictures": count,
            "movie": digest(target),
            "sound": digest(wav),
            "alignment": checks,
        }
        # Link, rather than replace: a competing run must never destroy the approved master.
        movie.hardlink_to(target)
        with receipt.open("x") as out:
            json.dump(data, out, indent=2)
            out.write("\n")
    return data


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder", type=Path)
    p.add_argument("movie", type=Path)
    p.add_argument("--width", type=int, default=1280)
    p.add_argument("--crf", type=int, default=17)
    a = p.parse_args()
    master(Reel(a.folder), a.movie, a.width, a.crf)
