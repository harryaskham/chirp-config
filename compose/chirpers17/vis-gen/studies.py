#!/usr/bin/env python3
"""Four uncaptioned camera studies. One generation of AVC; one sample-accurate audio encode."""

import argparse
import json
import subprocess
import tempfile
import wave
from pathlib import Path
from types import SimpleNamespace

import hunt
import knife
import machine
import silverprint
from album import Reel
from daily import span
from inspect_cut import alignment
from master import chapters, entries, verify_entries
from print import digest, fresh, open_context

PROGRAM = [
    (2, 52, 66, silverprint.performance, silverprint.Silver),
    (3, 25, 28, hunt.sequence, hunt.Hunt),
    (5, 34, 36, knife.score, knife.Sky),
    (10, 114, 128, machine.score, machine.Station),
]


def section(reel, track, lo, hi):
    t = reel.tracks[track - 1]
    start, stop, end = span(t, lo, hi)
    if start >= stop or stop * 800 != end:
        raise ValueError("studies require a whole number of exposures")
    return {
        "track": track,
        "title": t["title"],
        "start": start,
        "stop": stop,
        "plan": t["plan"],
    }


def soundtrack(reel, scenes, wav, meta):
    cursor = 0
    parts = []
    with wave.open(str(wav), "wb") as out:
        out.setparams((2, 2, 48000, 0, "NONE", ""))
        for scene in scenes:
            i = scene["track"]
            folder, bus = reel.bus(i)
            src = folder / "mix.wav"
            if bus["seed"] != 0 or digest(src) != bus["audio_sha256"]:
                raise ValueError(f"wrong reference for track {i}")
            n = (scene["stop"] - scene["start"]) * 800
            with wave.open(str(src), "rb") as incoming:
                if incoming.getparams()[:3] != out.getparams()[:3]:
                    raise ValueError("expected 48 kHz stereo 16-bit")
                incoming.setpos(scene["start"] * 800)
                data = incoming.readframes(n)
                if len(data) != n * 4:
                    raise ValueError("short study")
                out.writeframesraw(data)
            parts.append(
                {
                    "title": scene["title"],
                    "album_start": cursor,
                    "album_end": cursor + n,
                }
            )
            cursor += n
    chapters(SimpleNamespace(tracks=parts), meta)
    return parts


def pictures(reel, scenes, width, program):
    height = width * 9 // 16
    ctx, _ = open_context(SimpleNamespace(software=True, guard=None))
    print(ctx.info["GL_RENDERER"], flush=True)
    try:
        for scene, (number, _, _, compose, build) in zip(scenes, program, strict=True):
            print(number, scene, flush=True)
            score = compose(reel)
            camera = build(ctx, width, height, 1)
            for k in range(scene["start"], scene["stop"]):
                yield camera.draw(k, score[k])
            del camera, score
            ctx.gc()
    finally:
        ctx.release()


def encode(frames, width, wav, meta, lengths, output, rate=3200):
    cmd = [
        "ffmpeg",
        "-v",
        "error",
        "-xerror",
        "-n",
        "-filter_threads",
        "1",
        "-f",
        "rawvideo",
        "-s",
        f"{width}x{width * 9 // 16}",
        "-pix_fmt",
        "rgb24",
        "-r",
        "60",
        "-i",
        "-",
        "-i",
        str(wav),
        "-i",
        str(meta),
        "-map",
        "0:v:0",
        "-map",
        "1:a:0",
        "-map_chapters",
        "2",
        "-map_metadata",
        "2",
        "-vf",
        "vflip,format=yuv420p",
        "-c:v",
        "libx264",
        "-crf",
        "16",
        "-maxrate",
        f"{rate}k",
        "-bufsize",
        f"{round(rate * 35 / 32)}k",
        "-preset",
        "fast",
        "-threads",
        "3",
        "-force_key_frames",
        "expr:" + "+".join(f"eq(n,{k})" for k in entries(lengths)),
        "-forced-idr",
        "1",
        "-c:a",
        "aac",
        "-b:a",
        "256k",
        "-movie_timescale",
        "48000",
        "-movflags",
        "+faststart",
        str(output),
    ]
    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as proc:
        n = 0
        for image in frames:
            if len(image) != width * (width * 9 // 16) * 3:
                raise ValueError("short picture")
            proc.stdin.write(image)
            n += 1
        proc.stdin.close()
        if proc.wait() or n != sum(lengths):
            raise RuntimeError("incomplete studies")


def verify(path, parts, wav):
    lengths = [(p["album_end"] - p["album_start"]) // 800 for p in parts]
    positions = verify_entries(path, lengths)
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
                str(path),
            ]
        )
    )
    v, a = probe["streams"][:2]
    if (
        int(v["nb_frames"]),
        v["avg_frame_rate"],
        a["sample_rate"],
        int(a["duration_ts"]),
    ) != (sum(lengths), "60/1", "48000", sum(lengths) * 800):
        raise ValueError("study clocks")
    for p, q in zip(parts, probe["chapters"], strict=True):
        if p["title"] != q["tags"]["title"] or any(
            abs(float(q[k + "_time"]) * 48000 - p["album_" + k]) > 1
            for k in ["start", "end"]
        ):
            raise ValueError("study metadata")
    sections = [
        {"name": p["title"], "start": p["album_start"], "end": p["album_end"]}
        for p in parts
    ]
    sync = alignment(path, wav, sections)
    if sync["windows"] != 3 * len(parts):
        raise ValueError("incomplete sync check")
    return {
        "chapter_pictures": positions,
        "pictures": sum(lengths),
        "sound": digest(wav),
        "alignment": sync,
        "movie": digest(path),
        "bytes": path.stat().st_size,
    }


def check_signals(reel, manifest="study-9dbde65b5-inputs.json", selected=None):
    # The album and these studies share a clock, not the same performances.
    pin = Path(__file__).with_name(manifest)
    data = json.loads(pin.read_text())
    if data["config"] != reel.cues["config_sha"]:
        raise ValueError("wrong study snapshot")
    verified = set()
    for want in data["signals"]:
        n = int(want["song"].split("-t")[-1])
        if selected is not None and n not in selected:
            continue
        verified.add(n)
        folder, bus = reel.bus(n)
        if (
            bus["seed"],
            bus["plan"],
            digest(folder / "mix.wav"),
            digest(folder / "frames.csv"),
        ) != (0, want["plan"], want["audio"], want["table"]):
            raise ValueError(f"wrong performance for {want['song']}")
    if selected is not None and verified != selected:
        raise ValueError("incomplete performances")
    return digest(pin)


def main(
    args,
    program=PROGRAM,
    manifest="study-9dbde65b5-inputs.json",
    dependencies=(9,),
    *,
    rate=3200,
):
    reel = Reel(args.folder)
    fingerprint = check_signals(
        reel, manifest, {i for i, *_ in program}.union(dependencies)
    )
    if args.width <= 0 or args.width % 32:
        raise ValueError("width must be a positive multiple of 32")
    path = args.out
    record = path.with_suffix(".studies.json")
    for target in (path, record):
        fresh(target)
        if target.exists():
            raise FileExistsError(target)
    scenes = [section(reel, i, a, b) for i, a, b, *_ in program]
    lengths = [s["stop"] - s["start"] for s in scenes]
    with tempfile.TemporaryDirectory(dir=path.parent) as root:
        tmp = Path(root)
        wav = tmp / "mix.wav"
        meta = tmp / "chapters.ffmeta"
        movie = tmp / "preview.mp4"
        parts = soundtrack(reel, scenes, wav, meta)
        encode(
            pictures(reel, scenes, args.width, program),
            args.width,
            wav,
            meta,
            lengths,
            movie,
            rate,
        )
        data = dict(
            config=reel.cues["config_sha"],
            inputs=fingerprint,
            scenes=scenes,
            width=args.width,
            **verify(movie, parts, wav),
        )
        print(data, flush=True)
        path.hardlink_to(movie)
        with record.open("x") as f:
            json.dump(data, f, indent=2)
            f.write("\n")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder", type=Path)
    p.add_argument("out", type=Path)
    p.add_argument("--width", type=int, default=768)
    main(p.parse_args())
