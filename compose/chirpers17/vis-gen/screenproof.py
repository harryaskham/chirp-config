"""Re-expose ten r05 stills, or compare a finished master to the sealed reference folder.

The five-picture search is diagnostic only. The middle picture must pass at
the declared timestamp; we never shift a shot or adjust the grade to fit.
"""

import argparse
import gc
import json
import subprocess
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from album import Reel, cuts
from negative import INPUTS
from PIL import Image
from pressures import exposures
from print import digest, open_context
from reprise import camera
from studies import check_signals

# Camera release, not the revision of this verifier.
VERSION = "c3617d5ab574dc164f7dd6f6bf5ceb47c9554c8b"
SHOTS = (2883, 9820, 5921, 7800, 5140, 10610, 7760, 6032, 9640, 4260)
W, H = 1280, 720


def expose(reel, n, k):
    states_for, build, ss = camera(n, reel.root)
    states = states_for(reel)
    ctx, _ = open_context(SimpleNamespace(software=True, guard=None))
    try:
        if n == 10:
            ctx.gc_mode = "context_gc"
        lens = build(ctx, W, H, ss)
        for j in exposures(n, k, lead=5):
            data = lens.draw(j, states[j])
            if ctx.error != "GL_NO_ERROR":
                raise ValueError(f"failed to expose {n}:{j}")
        del lens
        gc.collect()
        return np.frombuffer(data, "u1").reshape(H, W, 3)[::-1].copy()
    finally:
        ctx.release()


def decode(movie, frame):
    raw = subprocess.check_output(
        [
            "ffmpeg",
            "-v",
            "error",
            "-xerror",
            "-ss",
            f"{(frame - 2) * 1000000 // 60}us",
            "-threads",
            "2",
            "-filter_threads",
            "1",
            "-i",
            movie,
            "-map",
            "0:v:0",
            "-frames:v",
            "5",
            "-fps_mode",
            "passthrough",
            "-pix_fmt",
            "rgb24",
            "-f",
            "rawvideo",
            "-",
        ]
    )
    return np.frombuffer(raw, "u1").reshape(5, H, W, 3)


def compare(ref, strip):
    # Area averages avoid rewarding a different image just for retaining grain.
    def area(frames):
        return frames.reshape(-1, H // 4, 4, W // 4, 4, 3).mean((2, 4), dtype="f4")

    if ref.shape != (H, W, 3) or strip.shape != (5, H, W, 3):
        raise ValueError("bad exposure shape")
    a, b = area(ref)[0], area(strip)
    errors = np.abs(b - a).mean((1, 2, 3))
    diff = b[2] - a
    exposure = float((diff @ np.array([0.2126, 0.7152, 0.0722])).mean())
    # Do not align before measuring error. Report a second, cropped comparison
    # to diagnose a shift in the camera independently of a one-frame slip.
    roi = a[3:-3, 3:-3]
    offsets = [
        (
            float(
                np.abs(
                    b[2, 3 + y : H // 4 - 3 + y, 3 + x : W // 4 - 3 + x] - roi
                ).mean()
            ),
            abs(x) + abs(y),
            x,
            y,
        )
        for x in range(-2, 3)
        for y in range(-2, 3)
    ]
    best, _, dx, dy = min(offsets)
    same = float(np.abs(diff[3:-3, 3:-3]).mean())
    # A centred exposure can tie its neighbours on a static hold.
    return {
        "mae": round(float(errors[2]), 4),
        "offset_mae": [round(float(e), 4) for e in errors],
        "closest": int(np.argmin(errors)) - 2,
        "temporal_gain": round(float(errors[2] - errors.min()), 4),
        "luma_bias": round(exposure, 4),
        "pixel_offset": [dx * 4, dy * 4],
        "spatial_gain": round(same - best, 4),
    }


def verify(q):
    if (
        q["mae"] > 6
        or abs(q["luma_bias"]) > 3
        or q["temporal_gain"] > 0.35
        or q["spatial_gain"] > 0.35
    ):
        raise ValueError(f"review framing or time {q}")


def run(a):
    r = Reel(a.root)
    identity = check_signals(r, INPUTS, set(range(1, 11)))
    meta = {"commit": VERSION, "inputs": identity, "shots": []}
    if a.movie:
        record = json.loads(a.movie.with_suffix(".master.json").read_bytes())
        if record["inputs"] != identity or record["movie"] != digest(a.movie):
            raise ValueError("wrong movie")
        meta["movie"] = record["movie"]
        proof = json.loads((a.reference / "witness.json").read_bytes())
        if (proof["inputs"], proof["commit"], len(proof["shots"])) != (
            identity,
            VERSION,
            10,
        ):
            raise ValueError("wrong witnesses")
    a.out.mkdir()
    sheet = Image.new("RGB", (1542, 2184), (9, 8, 9))
    for n, k in enumerate(SHOTS, 1):
        frame = sum(cuts(r)[: n - 1]) + k
        row = {"n": n, "k": k, "frame": frame}
        dest = a.out / f"plate-{n:02d}.png"
        if a.movie:
            reference = a.reference / dest.name
            if proof["shots"][n - 1] != {**row, "sha": digest(reference)}:
                raise ValueError(f"wrong still {n}")
            strip = decode(a.movie, frame)
            with Image.open(reference) as file:
                row.update(compare(np.asarray(file.convert("RGB")), strip))
            pixels = strip[2]
        else:
            pixels = expose(r, n, k)
        image = Image.fromarray(pixels)
        image.save(dest, compress_level=1)
        row["sha"] = digest(dest)
        sheet.paste(
            image.resize((768, 432), Image.Resampling.LANCZOS),
            (((n - 1) % 2) * 774, ((n - 1) // 2) * 438),
        )
        print(row, flush=True)
        meta["shots"].append(row)
    sheet.save(a.out / "ten.jpg", quality=90, subsampling=0, optimize=True)
    with (a.out / "witness.json").open("x") as f:
        json.dump(meta, f, indent=2)
        f.write("\n")
    if a.movie:
        for q in meta["shots"]:
            verify(q)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("root", type=Path)
    p.add_argument("out", type=Path)
    p.add_argument("--reference", type=Path)
    p.add_argument("--movie", type=Path)
    args = p.parse_args()
    if bool(args.movie) != bool(args.reference):
        p.error("pair --movie with --reference")
    run(args)
