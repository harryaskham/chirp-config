#!/usr/bin/env python3
"""One proof reel for all ten songs, 30 fps on the continuous album sample clock.
Use full shots where they exist, otherwise make a moving score in ink and foil.
"""

import argparse
import json
import subprocess
import time
import wave
from pathlib import Path

import numpy as np
from album import Reel
from PIL import Image
from print import SCREEN, digest, driver, open_context, room
from print import fresh as fresh_path

HERE = Path(__file__).parent
# Pick, answering instrument, weight, counterstroke. Names are intentionally not inferred from level.
CAST = [
    ("jaw", "rotor hook inverter", "boot", "crack"),
    ("left", "bypass alarm motor", "kick", "snare"),
    ("fence", "throat pack", "heel", "snap"),
    ("left", "bronze bellplate swarf", "kick", "snare"),
    ("edge", "knife gleam", "boot", "crack"),
    ("left", "lead neon thumb", "kick", "snare clap"),
    ("iron", "chapel boiler", "piston", "hammer"),
    ("left", "intake wire clean", "kick", "snare"),
    ("upper", "wrench pin", "boot", "snap"),
    ("viceL", "ripcord ratchet", "shoe", "crack"),
]


def plates(reel, folder):
    # Guard against an edit accidentally reusing a replacement shot over a different performance.
    w = reel.section(9, "handoff")
    z = reel.section(10, "catch")
    bar = (z["album_end"] - z["album_start"]) // z["bars"]
    coast = reel.section(1, "coast")
    first = (
        [(0, reel.tracks[0]["album_end"], "mill-01")]
        if (folder / "mill-01.mp4").exists()
        else [
            (0, round(16 * 4 * 60 * reel.rate / reel.tracks[0]["bpm"]), "ignition-01"),
            (coast["album_start"], coast["album_end"], "coast-01"),
        ]
    )
    for start, stop, name in [
        *first,
        (reel.tracks[1]["album_start"], reel.tracks[1]["album_end"], "relay-01"),
        (reel.tracks[2]["album_start"], reel.tracks[2]["album_end"], "hounds-01"),
        (reel.tracks[3]["album_start"], reel.tracks[3]["album_end"], "foundry-01"),
        (reel.tracks[4]["album_start"], reel.tracks[4]["album_end"], "knife-01"),
        (reel.tracks[5]["album_start"], reel.tracks[5]["album_end"], "disco-01"),
        (reel.tracks[6]["album_start"], reel.tracks[6]["album_end"], "transit-01"),
        (reel.tracks[7]["album_start"], reel.tracks[7]["album_end"], "turns-01"),
        (reel.tracks[8]["album_start"], reel.tracks[8]["album_end"], "fang-01"),
        (w["album_end"] - bar * 4, z["album_start"] + bar * 4, "teeth-01"),
        (reel.tracks[9]["album_start"], reel.tracks[9]["album_end"], "machine-01"),
    ]:
        f = folder / (name + ".mp4")
        if not f.exists():
            continue
        manifest = json.loads((folder / (name + ".json")).read_text())
        deps = [
            t["plan"]
            for t in reel.tracks
            if t["album_start"] < stop and t["album_end"] > start
        ]
        mixes = [
            reel.bus(n)[1]["audio_sha256"]
            for n, t in enumerate(reel.tracks, 1)
            if t["album_start"] < stop and t["album_end"] > start
        ]
        if name == "machine-01":
            deps.insert(0, reel.tracks[8]["plan"])
            mixes.insert(0, reel.bus(9)[1]["audio_sha256"])
            if (folder / "teeth-01.mp4").exists():
                start += 4 * bar
        if (
            manifest["plans"] != deps
            or manifest["seed"] != 0
            or mixes != manifest["audio"]
            or digest(f) != manifest["movie"]
        ):
            raise ValueError(f"stale shot {name}")
        # Prefer the single continuous eight-bar exposure if it is present.
        # fang-01 includes its first half for standalone playback.
        if name == "fang-01" and (folder / "teeth-01.mp4").exists():
            stop = w["album_end"] - bar * 4
        yield round(start / 1600), round(stop / 1600), f


def prepare(reel, folder):
    # Only keep the four performance buses needed by this cut. Each 30 Hz exposure gets both 60 Hz hits.
    fields = []
    total = reel.cues["live_frames"]
    with wave.open(str(folder / "record.wav"), "wb") as out:
        out.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        for n, t in enumerate(reel.tracks, 1):
            src, b = reel.bus(n)
            if b["seed"] != 0:
                raise ValueError("use the seed zero snapshot")
            with wave.open(str(src / "mix.wav")) as sound:
                assert (
                    sound.getparams()[:3] == out.getparams()[:3]
                    and sound.getnframes() == t["frames"]
                )
                out.writeframesraw(sound.readframes(t["frames"]))
            with (src / "frames.csv").open() as f:
                import csv

                reader = csv.reader(f)
                header = next(reader)
                groups = [
                    [header.index(f"track.{k}.pulse") for k in names.split()]
                    for names in CAST[n - 1]
                ]
                more = [
                    header.index(k)
                    for k in ["audio.sub", "audio.bite", "audio.air", "audio.flux"]
                ]
                data = np.array(
                    [
                        [max(float(r[k]) for k in indices) for indices in groups]
                        + [float(r[k]) for k in more]
                        for r in reader
                    ],
                    dtype="f4",
                )
            assert len(data) == b["frames"]
            fields.append(data)
        assert out.getnframes() == total
    data = np.zeros(((total + 1599) // 1600, 16), dtype="f4")
    for n, t in enumerate(reel.tracks, 1):
        for j, section in enumerate(t["sections"]):
            lo = round(section["album_start"] / 1600)
            hi = min(len(data), round(section["album_end"] / 1600))
            if section["album_end"] == total:
                hi = len(data)
            times = np.arange(lo, hi) * 1600
            beats = (times - t["album_start"]) * t["bpm"] / (60 * 48000)
            bars = beats / t["beats_per_bar"]
            pos = (times - section["album_start"]) / (
                section["album_end"] - section["album_start"]
            )
            data[lo:hi, :4] = np.column_stack((np.full(len(pos), n), beats, bars, pos))
            data[lo:hi, 4] = j
            data[lo:hi, 5] = section["bars"]
    # Pool in global exposures, including the two halves of a frame straddling a join.
    for t, s in zip(reel.tracks, fields):
        np.maximum.at(
            data[:, 8:], (t["album_start"] + np.arange(len(s)) * reel.step) // 1600, s
        )
    assert data[:, 0].min() >= 1
    data[:, 7] = np.cumsum(
        0.005 + data[:, 8] * 0.017 + data[:, 10] * 0.016 + data[:, 12] * 0.009
    )
    return data


def main(a):
    t0 = time.monotonic()
    reel = Reel(a.folder)
    w, h = a.width, a.width * 9 // 16
    assert w % 32 == 0
    fresh_path(a.out)
    fresh_path(a.folder / "record.wav")
    fresh_path(a.folder / "record.ffmeta")
    controls = prepare(reel, a.folder)
    chapters = a.folder / "record.ffmeta"
    with chapters.open("w") as out:
        print(
            ";FFMETADATA1",
            "artist=chirpers",
            "title=Rated for Violence",
            sep="\n",
            file=out,
        )
        for t in reel.tracks:
            print(
                "[CHAPTER]",
                "TIMEBASE=1/48000",
                "START=" + str(t["album_start"]),
                "END=" + str(t["album_end"]),
                "title=" + t["title"],
                sep="\n",
                file=out,
            )
    print(len(controls), "frames", len(reel.tracks), "tracks", flush=True)
    ctx, low = open_context(a)
    shader = ctx.program(
        vertex_shader=SCREEN, fragment_shader=(HERE / "ink.frag").read_text()
    )
    screen = ctx.vertex_array(shader, [])
    fresh = ctx.texture((w, h), 3)
    fbo = ctx.framebuffer([fresh])
    past = [ctx.texture((w, h), 4, dtype="f2") for _ in range(2)]
    views = [ctx.framebuffer([t]) for t in past]
    shutter = ctx.program(
        vertex_shader=SCREEN, fragment_shader=(HERE / "shutter.frag").read_text()
    )
    shutter["history"] = 1
    expose = ctx.vertex_array(shutter, [])
    reset = True
    covers = [] if a.sheet else list(plates(reel, a.folder))
    raw = ctx.texture((w, h), 3)
    raw.repeat_x = raw.repeat_y = False
    stage = ctx.framebuffer([raw])
    finish = ctx.program(
        vertex_shader=SCREEN, fragment_shader=(HERE / "paper.frag").read_text()
    )
    grade = ctx.vertex_array(finish, [])
    if a.sheet:
        frames = [
            round(t["sections"][j]["album_start"] / 1600) + 21
            for t in reel.tracks
            for j in (1, 4, 7)
        ]
        sheet = Image.new("RGB", (5 * 256, 6 * 144))
    else:
        frames = range(len(controls))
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
                "30",
                "-i",
                "-",
                "-i",
                str(a.folder / "record.wav"),
                "-i",
                str(chapters),
                "-map",
                "0:v",
                "-map",
                "1:a",
                "-map_chapters",
                "2",
                "-map_metadata",
                "2",
                "-vf",
                "vflip,format=yuv420p",
                "-c:v",
                "libx264",
                "-preset",
                "veryfast",
                "-crf",
                "21",
                "-threads",
                "3",
                "-c:a",
                "aac",
                "-b:a",
                "224k",
                "-movflags",
                "+faststart",
                str(a.out),
            ],
            stdin=subprocess.PIPE,
        )
    reader = None
    try:
        for index, k in enumerate(frames):
            if a.sheet or k % 15 == 0:
                low = min(low, room(a.guard))
            for start, stop, file in covers:
                if k == start:
                    # Keep the bridge uninterrupted, then resume the tenth film four bars in.
                    first = (
                        2 * (start - round(reel.tracks[9]["album_start"] / 1600))
                        if file.stem == "machine-01"
                        else 0
                    )
                    reader = subprocess.Popen(
                        [
                            "ffmpeg",
                            "-v",
                            "error",
                            "-threads",
                            "2",
                            "-i",
                            str(file),
                            "-vf",
                            f"trim=start_frame={first},framestep=2,scale={w}:{h}:flags=area,vflip",
                            "-fps_mode",
                            "passthrough",
                            "-frames:v",
                            str(stop - start),
                            "-pix_fmt",
                            "rgb24",
                            "-f",
                            "rawvideo",
                            "-",
                        ],
                        stdout=subprocess.PIPE,
                    )
            if reader:
                reset = True
                pix = reader.stdout.read(w * h * 3)
                if len(pix) != w * h * 3:
                    raise RuntimeError(f"shot ran out at frame {k}")
                if any(k + 1 == stop for _, stop, _ in covers):
                    if reader.wait():
                        raise RuntimeError("plate decode failed")
                    reader = None
            else:
                for j, name in enumerate(("clock", "cut", "band", "sound")):
                    shader[name].value = tuple(controls[k, 4 * j : 4 * j + 4])
                stage.use()
                screen.render(vertices=3)
                raw.build_mipmaps(max_level=5)
                raw.use(0)
                fbo.use()
                finish["score"].value = tuple(controls[k, :4])
                finish["cue"].value = tuple(controls[k, 4:8])
                finish["band"].value = tuple(controls[k, 8:12])
                grade.render(vertices=3)
                fresh.use(0)
                past[1 - k % 2].use(1)
                views[k % 2].use()
                shutter["reset"] = reset or a.sheet
                expose.render(vertices=3)
                pix = views[k % 2].read(components=3, alignment=1)
                reset = False
            if a.sheet:
                tile = Image.frombytes("RGB", (w, h), pix).transpose(
                    Image.Transpose.FLIP_TOP_BOTTOM
                )
                sheet.paste(
                    tile.resize((256, 144), Image.Resampling.LANCZOS),
                    ((index % 5) * 256, (index // 5) * 144),
                )
            else:
                proc.stdin.write(pix)
                if k % 6000 == 0:
                    print(
                        k,
                        round(time.monotonic() - t0, 2),
                        "s, free",
                        round(low, 2),
                        flush=True,
                    )
    finally:
        if reader:
            reader.terminate()
            reader.wait()
        if not a.sheet:
            proc.stdin.close()
            if proc.wait():
                raise RuntimeError("ffmpeg failed")
    if a.sheet:
        sheet.save(a.out, quality=88)
    print(
        "done",
        len(frames),
        "frames",
        round(time.monotonic() - t0, 2),
        "s; min free",
        round(low, 2),
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder", type=Path)
    p.add_argument("out", type=Path)
    driver(p)
    p.add_argument("--guard", type=Path)
    p.add_argument("--width", type=int, default=768)
    p.add_argument("--sheet", action="store_true")
    main(p.parse_args())
