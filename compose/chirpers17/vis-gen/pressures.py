#!/usr/bin/env python3
"""Software witness strips for r05. Check the oil and city cannot be replaced with their dry takes."""

import argparse
import gc
import json
import subprocess
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from album import Reel, cuts
from negative import INPUTS
from print import digest, open_context
from reprise import camera
from studies import check_signals

MARKS = {
    1: [2739, 2755, 2764, 2883, 2957, 2992, 2999, 3010],
    10: [5988, 6000, 6016, 6084, 6100, 6180, 6200, 6307, 6362],
}


def exposures(n, k, *, lead=3):
    # The mill's limiter stores 91% of the preceding shutter load. At the
    # fast inspection slit a cold proof lies about the exposure for several
    # frames. Let the inherited term drop below .006 before the comparison.
    history = 56 if (n, k) == (1, 2883) else lead
    return range(max(0, k - history), k + 1)


def witness(reel, n):
    rows, build, ss = camera(n, reel.root)
    states = rows(reel)
    ctx, _ = open_context(SimpleNamespace(software=True, guard=None))
    if "llvmpipe" not in ctx.info["GL_RENDERER"].lower():
        raise ValueError("expected software")
    if n == 10:
        ctx.gc_mode = "context_gc"
    images = []
    try:
        for live in [True, False]:
            proof = []
            obj = build(ctx, 1280, 720, ss)
            for k in MARKS[n]:
                for j in exposures(n, k):
                    state = states[j]
                    if not live:
                        if n == 1:
                            base, coil, oil = state
                            state = (base, coil, np.zeros_like(oil))
                        else:
                            cls, (s, front) = state
                            still = front.copy()
                            still[:, :3] = 0
                            state = (cls, (s, still))
                    data = obj.draw(j, state)
                    if ctx.error != "GL_NO_ERROR":
                        raise ValueError(f"failed at {n}:{j}")
                pixels = np.frombuffer(data, "u1").reshape(720, 1280, 3)[::-1]
                proof.append(reduce(pixels))
            images.append(np.array(proof))
            del obj
            gc.collect()
            ctx.gc()
    finally:
        ctx.release()
    return images


def reduce(pixels):
    return pixels.reshape(180, 4, 320, 4, 3).mean(axis=(1, 3)).astype("f4")


def decode(movie, positions):
    start = positions[0] // 60
    expr = "+".join(f"eq(n\\,{k - start * 60})" for k in positions)
    raw = subprocess.check_output(
        [
            "ffmpeg",
            "-v",
            "error",
            "-xerror",
            "-threads",
            "2",
            "-filter_threads",
            "1",
            "-ss",
            str(start),
            "-i",
            movie,
            "-map",
            "0:v:0",
            "-vf",
            "select=" + expr,
            "-frames:v",
            str(len(positions)),
            "-fps_mode",
            "passthrough",
            "-pix_fmt",
            "rgb24",
            "-f",
            "rawvideo",
            "-",
        ]
    )
    return np.array(
        [
            reduce(p)
            for p in np.frombuffer(raw, "u1").reshape(len(positions), 720, 1280, 3)
        ]
    )


def match(live, dry, actual):
    # Restricted to the pixels at which the moving front actually arrives.
    diff = live - dry
    mask = np.max(np.abs(diff), axis=-1) > 12
    if mask.sum() < 30:
        raise ValueError("response too small")
    direction = diff[mask]
    weight = float(np.sum(direction * (actual - dry)[mask]) / np.sum(direction**2))
    err = float(np.mean(np.abs(actual - live)))
    return {
        "changed": int(mask.sum()),
        "fraction": round(weight, 4),
        "mae": round(err, 4),
    }


def measure(n, k, live, dry, actual):
    # In the breath before the second Ballast, neither city should be
    # carrying a front. Test absence instead of rewarding a phantom hit.
    if (n, k) == (10, 6084):
        if not np.array_equal(live, dry):
            raise ValueError("false pressure in the gap")
        return {
            "changed": 0,
            "fraction": None,
            "mae": round(float(np.mean(np.abs(live - actual))), 4),
        }
    return match(live, dry, actual)


def verify(q):
    if q["mae"] > 6 or (q["fraction"] is not None and not 0.52 < q["fraction"] < 1.48):
        raise ValueError(f"wrong response {q}")


def main(a):
    r = Reel(a.root)
    sha = check_signals(r, INPUTS, {1, 9, 10})
    if a.make:
        if a.file.exists():
            raise FileExistsError(a.file)
        strips = {str(n): np.stack(witness(r, n)) for n in MARKS}
        with a.file.open("xb") as f:
            np.savez_compressed(f, sha=sha, marks=json.dumps(MARKS), **strips)
        for n, seq in MARKS.items():
            for k, src, mute in zip(seq, *strips[str(n)], strict=True):
                print(n, k, measure(n, k, src, mute, src), flush=True)
    else:
        record = json.loads(a.movie.with_suffix(".master.json").read_bytes())
        if record["movie"] != digest(a.movie) or record["inputs"] != sha:
            raise ValueError("wrong master")
        result = []
        with np.load(a.file, allow_pickle=False) as ref:
            if str(ref["sha"]) != sha or str(ref["marks"]) != json.dumps(MARKS):
                raise ValueError("wrong strips")
            for n, seq in MARKS.items():
                chapter = sum(cuts(r)[: n - 1])
                printed = decode(a.movie, [chapter + k for k in seq])
                for k, src, mute, actual in zip(
                    seq, *ref[str(n)], printed, strict=True
                ):
                    q = dict(track=n, frame=k, **measure(n, k, src, mute, actual))
                    result.append(q)
                    print(q, flush=True)
        for q in result:
            verify(q)
        with a.movie.with_suffix(".pressure.json").open("x") as f:
            json.dump(result, f, indent=2)
            f.write("\n")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("root", type=Path)
    p.add_argument("file", type=Path)
    mode = p.add_mutually_exclusive_group(required=True)
    mode.add_argument("--make", action="store_true")
    mode.add_argument("--movie", type=Path)
    main(p.parse_args())
