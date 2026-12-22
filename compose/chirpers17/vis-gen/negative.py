#!/usr/bin/env python3
"""Single-generation r05. One cut-to-length silent negative per song, then copy video and encode sound once."""

import argparse
import hashlib
import json
import subprocess
import tempfile
import time
import wave
from pathlib import Path

from album import Reel, cuts
from check import inspect
from inspect_cut import alignment
from master import chapters, sound, verify_entries
from print import digest, fresh, open_context, room
from studies import check_signals

HERE = Path(__file__).resolve().parent
INPUTS = "r05-inputs.json"
CLOCK = 48000
LIVE = "112177093f640e28f7f236a11fcafe2a113d423728bfb5bcea32e1e4f244a4b7"


def require_new(*paths):
    for path in paths:
        fresh(path)
        if path.exists():
            raise FileExistsError(path)


def video(pipe, w, h, path):
    return subprocess.Popen(
        [
            "ffmpeg",
            "-v",
            "error",
            "-xerror",
            "-n",
            "-filter_threads",
            "1",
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
            "-vf",
            "vflip,format=yuv420p,setsar=1",
            "-an",
            "-c:v",
            "libx264",
            "-preset",
            "veryfast",
            "-crf",
            "17",
            "-maxrate",
            "15400k",
            "-bufsize",
            "18000k",
            "-threads",
            "3",
            "-video_track_timescale",
            str(CLOCK),
            "-movie_timescale",
            str(CLOCK),
            path,
        ],
        stdin=pipe,
    )


def packets(path, count):
    """Check every PTS, including the last cloned exposure. One grid, no gaps, no duplicates."""
    fields = json.loads(
        subprocess.check_output(
            [
                "ffprobe",
                "-v",
                "error",
                "-select_streams",
                "v:0",
                "-show_entries",
                "stream=time_base,extradata_hash:packet=pts,dts,duration,data_hash",
                "-show_data_hash",
                "sha256",
                "-of",
                "json",
                path,
            ]
        )
    )
    (stream,) = fields["streams"]
    rows = fields["packets"]
    if (
        stream["time_base"] != "1/48000"
        or sorted(p["pts"] for p in rows) != list(range(0, 800 * count, 800))
        or any(
            p["duration"] != 800 or p["dts"] != (i - 2) * 800
            for i, p in enumerate(rows)
        )
    ):
        raise ValueError(f"broken AVC clock: {path}")
    return stream["extradata_hash"], [p["data_hash"] for p in rows]


def exact(paths, lengths, movie):
    # Packet hashes include the encoder headers on IDRs. No second generation,
    # accidental Annex B conversion or B-frame loss at a splice can pass.
    parameter_sets = set()
    expected = []
    for path, n in zip(paths, lengths, strict=True):
        extra, seq = packets(path, n)
        parameter_sets.add(extra)
        expected.extend(seq)
    extra, actual = packets(movie, sum(lengths))
    if parameter_sets != {extra} or expected != actual:
        raise ValueError("changed video payload")
    return hashlib.sha256("".join(actual).encode()).hexdigest()


def copy_video(paths, wav, meta, target):
    playlist = meta.with_suffix(".ffconcat")
    # Use only controlled basenames; inputs are in the same directory.
    with playlist.open("x") as f:
        f.write("ffconcat version 1.0\n")
        for path in paths:
            if path.parent != playlist.parent or not path.stem.isalnum():
                raise ValueError("unsafe path")
            f.write(f"file {path.name}\n")
    subprocess.run(
        [
            "ffmpeg",
            "-n",
            "-v",
            "error",
            "-xerror",
            "-f",
            "concat",
            "-safe",
            "1",
            "-auto_convert",
            "0",
            "-i",
            playlist,
            "-i",
            wav,
            "-i",
            meta,
            "-map",
            "0:v:0",
            "-map",
            "1:a:0",
            "-map_metadata",
            "2",
            "-map_chapters",
            "2",
            "-c:v",
            "copy",
            "-c:a",
            "aac",
            "-b:a",
            "320k",
            "-video_track_timescale",
            str(CLOCK),
            "-movie_timescale",
            str(CLOCK),
            "-movflags",
            "+faststart",
            target,
        ],
        check=True,
    )


def clock(reel, number):
    size = cuts(reel)[number - 1]
    have = (reel.tracks[number - 1]["frames"] + 799) // 800
    if have - size not in (0, 1) and not (number == 10 and have == size - 1):
        raise ValueError("bad exposure boundary")
    return size, have


def silent(reel, args, path, n, identity):
    from reprise import camera

    record = path.with_suffix(".json")
    require_new(path, record)
    rows, build, ss = camera(n, reel.root)
    size, have = clock(reel, n)
    states = rows(reel)
    if len(states) != have:
        raise ValueError("stale controls")
    ctx, low = open_context(args)
    if n == 10:
        ctx.gc_mode = "context_gc"
    renderer = ctx.info["GL_RENDERER"]
    print(n, renderer, ss, flush=True)
    if not args.software and "7900 XTX" not in renderer:
        raise ValueError("unexpected device")
    w, h = 1280, 720
    cam = build(ctx, w, h, ss)
    begin = time.monotonic()
    with tempfile.TemporaryDirectory(dir=path.parent) as tmp:
        target = Path(tmp) / "song.mp4"
        proc = video(subprocess.PIPE, w, h, target)
        try:
            for k in range(size):
                low = min(low, room(args.guard))
                if k < have:
                    data = cam.draw(k, states[k])
                    if len(data) != w * h * 3 or ctx.error != "GL_NO_ERROR":
                        raise ValueError(f"bad frame {k}")
                proc.stdin.write(data)
                if k % 800 == 0:
                    print(
                        n,
                        k,
                        size,
                        round(time.monotonic() - begin, 2),
                        "s",
                        round(low, 3),
                        "GiB free",
                        flush=True,
                    )
        finally:
            proc.stdin.close()
            status = proc.wait()
        if status:
            raise RuntimeError("encoder failed")
        ctx.release()
        result = {
            "track": n,
            "frames": size,
            "ss": ss,
            "inputs": identity,
            "plan": reel.tracks[n - 1]["plan"],
            "bytes": target.stat().st_size,
            "movie": digest(target),
            "min_free_gib": low,
            "renderer": renderer,
        }
        path.hardlink_to(target)
        with record.open("x") as f:
            json.dump(result, f, indent=2)
        print(result, flush=True)


def assemble(reel, paths, movie, identity):
    receipt = movie.with_suffix(".master.json")
    require_new(movie, receipt)
    lengths = cuts(reel)
    records = []
    for n, (path, count) in enumerate(zip(paths, lengths, strict=True), 1):
        entry = json.loads(path.with_suffix(".json").read_bytes())
        if (
            entry["track"],
            entry["frames"],
            entry["inputs"],
            entry["plan"],
            entry["movie"],
        ) != (n, count, identity, reel.tracks[n - 1]["plan"], digest(path)):
            raise ValueError(f"unverified picture source {n}")
        records.append(entry)
    with tempfile.TemporaryDirectory(dir=movie.parent) as tmp:
        tmp = Path(tmp)
        wav = tmp / "sound.wav"
        meta = tmp / "chapters.ffmeta"
        target = tmp / "proof.mp4"
        sound(reel, wav)
        chapters(reel, meta)
        with wave.open(str(wav)) as f:
            raw = hashlib.sha256(f.readframes(f.getnframes())).hexdigest()
        if raw != LIVE:
            raise ValueError("wrong album PCM")
        links = []
        for p in paths:
            alias = tmp / p.name
            alias.hardlink_to(p)
            links.append(alias)
        copy_video(links, wav, meta, target)
        keys = verify_entries(target, lengths)
        count, _ = inspect(reel, target, fps=60)
        proof = exact(paths, lengths, target)
        print(count, "unchanged video packets", proof, flush=True)
        sections = [
            {"name": s["name"], "start": s["album_start"], "end": s["album_end"]}
            for t in reel.tracks
            for s in t["sections"]
        ]
        sync = alignment(target, wav, sections)
        if sync["windows"] != len(sections) * 3 or sync["max_lag_samples"]:
            raise ValueError("incomplete or shifted AAC check")
        result = {
            "config": reel.cues["config_sha"],
            "inputs": identity,
            "sources": records,
            "width": 1280,
            "crf": 17,
            "preset": "veryfast",
            "maxrate_kbps": 15400,
            "chapter_pictures": keys,
            "pictures": count,
            "packets": proof,
            "movie": digest(target),
            "bytes": target.stat().st_size,
            "sound": digest(wav),
            "pcm": raw,
            "alignment": sync,
        }
        movie.hardlink_to(target)
        with receipt.open("x") as f:
            json.dump(result, f, indent=2)
            f.write("\n")
        print(sync, result["movie"], result["bytes"])


def run(args):
    reel = Reel(args.folder)
    n = args.song
    if digest(args.folder / "cues.json") != digest(HERE / "r05.json"):
        raise ValueError("wrong cue sheet")
    identity = check_signals(
        reel, INPUTS, ({9, 10} if n in (9, 10) else {n}) if n else set(range(1, 11))
    )
    paths = [args.out / f"song{i:02d}.mp4" for i in range(1, 11)]
    args.out.mkdir(exist_ok=True)
    if n:
        if not args.software and (args.device is None or not args.guard):
            raise ValueError("choose --software or guarded EGL")
        silent(reel, args, paths[n - 1], n, identity)
    else:
        assemble(reel, paths, args.out / "rated05.mp4", identity)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("out", type=Path)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--song", type=int, choices=range(1, 11))
    mode.add_argument("--assemble", action="store_true")
    parser.add_argument("--guard", type=Path)
    device = parser.add_mutually_exclusive_group()
    device.add_argument("--device", type=int)
    device.add_argument("--software", action="store_true")
    run(parser.parse_args())
