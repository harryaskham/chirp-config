#!/usr/bin/env python3
"""Fast EGL dailies of the evaluated Blender performance. Offscreen, no desktop or audio device."""

import argparse
import hashlib
import json
import os
import subprocess
import time
from pathlib import Path

import moderngl as gl
import numpy as np
from PIL import Image

HERE = Path(__file__).parent

VERT = """#version 330
uniform mat4 poses[12], vp;
in vec3 coord, normal;
in vec2 tags;
out vec3 P,N,local;
flat out int id;
void main(){
    mat4 model=poses[int(tags.y)];
    P=(model*vec4(coord,1)).xyz;
    local=coord;
    N=mat3(model)*normal;
    id=int(tags.x);
    gl_Position=vp*vec4(P,1);
}"""
SCREEN = """#version 330
out vec2 uv;
void main(){
    vec2 xy=vec2((gl_VertexID<<1)&2,gl_VertexID&2);
    uv=xy; gl_Position=vec4(xy*2.-1.,0,1);
}"""


def room(guard):
    if guard:

        def mem(field):
            return int((guard / ("mem_info_vram_" + field)).read_text())

        free = (mem("total") - mem("used")) / 2**30
        if free < 4.15:
            raise RuntimeError(f"GPU headroom {free:.2f} GiB, yielding")
        return free
    return 0


def driver(p):
    driver = p.add_mutually_exclusive_group(required=True)
    driver.add_argument("--device", type=int, help="EGL device index")
    driver.add_argument(
        "--software", action="store_true", help="use Mesa llvmpipe (CPU)"
    )


def open_context(args):
    if args.software:
        if args.guard:
            raise ValueError("use a hardware guard with --device, not --software")
        os.environ.update(
            LIBGL_ALWAYS_SOFTWARE="1",
            GALLIUM_DRIVER="llvmpipe",
            EGL_PLATFORM="surfaceless",
        )
        ctx = gl.create_standalone_context(backend="egl")
        if "llvmpipe" not in ctx.info["GL_RENDERER"].lower():
            raise RuntimeError("Mesa llvmpipe required for software rendering")
        low = 0
    else:
        low = room(args.guard)
        if args.guard and low < 5:
            raise RuntimeError("GPU busy")
        ctx = gl.create_standalone_context(backend="egl", device_index=args.device)
    return ctx, low


def fresh(path):
    if path.is_symlink() or (path.is_file() and path.stat().st_nlink > 1):
        raise ValueError(f"linked print; render to a fresh path: {path}")


def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def label(path, buses):
    seeds = {b["seed"] for b in buses}
    if len(seeds) != 1:
        raise ValueError("seed mismatch")
    path.with_suffix(".json").write_text(
        json.dumps(
            {
                "plans": [b["plan"] for b in buses],
                "seed": next(iter(seeds)),
                "audio": [b["audio_sha256"] for b in buses],
                "movie": digest(path),
            }
        )
        + "\n"
    )


def run():
    fresh(args.out)
    data = np.load(args.rig / "rig.npz", allow_pickle=False)
    bus = json.loads((args.bus / "bus.json").read_text())
    if (
        str(data["plan"]) != bus["plan"]
        or int(data["fps"]) != bus["fps"]
        or str(data["audio"]) != bus["audio_sha256"]
        or hashlib.sha256((args.bus / "mix.wav").read_bytes()).hexdigest()
        != bus["audio_sha256"]
    ):
        raise ValueError("rebuild rig for this score")
    vp, models, eyes, mix = [data[k] for k in ["vp", "models", "eye", "mix"]]
    W, H = args.width, args.width * 9 // 16
    fps = bus["fps"]
    if len(models[0]) != 12 or W % 32:
        raise ValueError("expected 12 rigid parts and width divisible by 32")
    ctx, low = open_context(args)
    print(ctx.info["GL_RENDERER"], W, H, fps, flush=True)
    surf = ctx.program(
        vertex_shader=VERT, fragment_shader=(HERE / "mill.frag").read_text()
    )
    post = ctx.program(
        vertex_shader=SCREEN, fragment_shader=(HERE / "print.frag").read_text()
    )
    mesh = ctx.vertex_array(
        surf,
        [(ctx.buffer(data["mesh"].tobytes()), "3f 3f 2f", "coord", "normal", "tags")],
    )
    screen = ctx.vertex_array(post, [])
    sparks = ctx.program(
        vertex_shader=(HERE / "swarf.vert").read_text(),
        fragment_shader="""#version 330
        in vec3 heat; in vec2 at; out vec4 color;
        void main() {color=vec4(heat*(1.-abs(at.y))*(1.-at.x*.89),0.);}
    """,
    )
    swarf = ctx.vertex_array(
        sparks, [(ctx.buffer(data["bursts"].tobytes()), "4f/i", "strike")]
    )
    ctx.blend_func = gl.ONE, gl.ONE
    size = (W * args.ss, H * args.ss)
    image = ctx.texture(size, 4, dtype="f2")
    image.repeat_x = image.repeat_y = False
    z = ctx.depth_texture(size)
    scene = ctx.framebuffer([image], z)
    out = ctx.simple_framebuffer((W, H), components=3)
    # Tileable mill scale. The same marks follow a surface through every shot.
    scale = ctx.texture(
        (1024, 1024),
        1,
        np.random.default_rng(432).integers(0, 256, (1024, 1024), dtype="u1").tobytes(),
    )
    scale.build_mipmaps()
    scale.use(1)
    surf["steel"] = 1
    post["src"] = 0
    t0 = time.monotonic()
    movie = args.stills is None
    if movie:
        frames = range(len(models))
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
                f"{W}x{H}",
                "-r",
                str(fps),
                "-i",
                "-",
                "-i",
                str(args.bus / "mix.wav"),
                "-map",
                "0:v",
                "-map",
                "1:a",
                "-vf",
                f"vflip,photosensitivity=frames={fps}:threshold=0.82:skip=4,format=yuv420p",
                "-c:v",
                "libx264",
                "-preset",
                "veryfast",
                "-crf",
                "16",
                "-threads",
                "3",
                "-c:a",
                "aac",
                "-b:a",
                "256k",
                "-t",
                str(min(bus["samples"] / bus["rate"], len(models) / fps)),
                "-movflags",
                "+faststart",
                str(args.out),
            ],
            stdin=subprocess.PIPE,
        )
    else:
        frames = args.stills
        args.out.mkdir(exist_ok=True, parents=True)
    try:
        for k in frames:
            low = min(low, room(args.guard))
            surf["vp"].write(vp[k].T.tobytes())
            surf["poses"].write(models[k].transpose(0, 2, 1).tobytes())
            surf["eye"].value = tuple(eyes[k])
            for shader in (surf, post):
                for j, name in enumerate(["hits", "music", "bands"]):
                    if name in shader:
                        shader[name].value = tuple(mix[k, 4 * j : 4 * j + 4])
            scene.use()
            ctx.enable(gl.DEPTH_TEST)
            scene.clear(0.009, 0.013, 0.017, 0.0)
            mesh.render()
            sparks["vp"].write(vp[k].T.tobytes())
            sparks["now"].value = k / fps
            scene.depth_mask = False
            ctx.enable(gl.BLEND)
            swarf.render(vertices=6 * 84, instances=len(data["bursts"]))
            scene.depth_mask = True
            ctx.disable(gl.BLEND)
            image.build_mipmaps()
            image.use(0)
            out.use()
            ctx.disable(gl.DEPTH_TEST)
            screen.render(vertices=3)
            pix = out.read(components=3, alignment=1)
            if movie:
                proc.stdin.write(pix)
                if k % 300 == 0:
                    print(
                        k,
                        "of",
                        len(models),
                        round(time.monotonic() - t0, 2),
                        "s",
                        flush=True,
                    )
            else:
                Image.frombytes("RGB", (W, H), pix).transpose(
                    Image.Transpose.FLIP_TOP_BOTTOM
                ).save(args.out / f"{k:04}.png")
    finally:
        if movie:
            proc.stdin.close()
            if proc.wait():
                raise RuntimeError("ffmpeg failed")
    if movie:
        label(args.out, [bus])
    print(
        len(frames),
        "frames in",
        round(time.monotonic() - t0, 2),
        "s, low free GiB",
        round(low, 2),
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    for name in ["rig", "bus", "out"]:
        p.add_argument(name, type=Path)
    p.add_argument("--width", type=int, default=960)
    p.add_argument("--ss", type=int, choices=(1, 2), default=1)
    driver(p)
    p.add_argument(
        "--guard", type=Path, help="DRM card device directory on a shared AMD GPU"
    )
    p.add_argument(
        "--stills", type=int, nargs="+", help="zero-based frames instead of a movie"
    )
    args = p.parse_args()
    run()
