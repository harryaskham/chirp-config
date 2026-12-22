#!/usr/bin/env python3
"""Kill the Flywheel: full-length print of the evaluated mill, including the submerged inspection."""

from pathlib import Path
from tempfile import TemporaryDirectory

import moderngl as gl
import numpy as np
from daily import options, render, signals, span
from exchange import coast
from print import SCREEN

HERE = Path(__file__).parent


def performance(reel):
    folder, bus = reel.bus(1)
    if bus["samples"] != 9340541 or bus["seed"] != 0:
        raise ValueError("unexpected mill performance")
    x = signals(folder, bus)
    with np.load(folder.parent / "wheel" / "rig.npz", allow_pickle=False) as data:
        if (
            str(data["plan"]),
            str(data["audio"]),
            int(data["fps"]),
            data["models"].shape,
        ) != (bus["plan"], bus["audio_sha256"], 60, (bus["frames"], 12, 4, 4)):
            raise ValueError("re-evaluate all 120 bars of flywheel.py on this bus")
        mix = data["mix"]
    lo, hi, _ = span(reel.tracks[0], 68, 76)
    below = np.zeros_like(mix)
    with TemporaryDirectory() as tmp:
        move = np.asarray(list(coast(reel, Path(tmp) / "nave.wav")), "f4").reshape(
            -1, 12
        )
    if len(move) != hi - lo:
        raise ValueError("coast picture count")
    below[:, 0] = -1
    below[lo:hi] = move

    def pulse(name):
        return x["track." + name + ".pulse"]

    def recoil(name, hz, tau):
        t = np.arange(96) / 60
        return np.tanh(
            np.convolve(
                x["track." + name + ".hit"],
                np.sin(2 * np.pi * hz * t) * np.exp(-t / tau),
            )[: len(mix)]
        )

    # Brake v26: the two triplets rake opposite sides before Beacon and Tow.
    # Keep old pinned takes reproducible, with no ghost contact on those buses.
    quiet = np.zeros(len(mix))
    brush = x.get("track.brush.pulse", quiet)
    count = x.get("track.brush.count", quiet)
    return np.column_stack(
        (
            mix,
            x["bar"],
            recoil("ram", 4.0, 0.19),
            recoil("crack", 6.0, 0.129),
            pulse("inverter"),
            pulse("plate"),
            pulse("pawl"),
            pulse("rotor"),
            pulse("clutch"),
            below,
            brush * np.where(count <= 3, 1.0, -1.0),
            x.get("track.beacon.pulse", quiet),
            x.get("track.tow.pulse", quiet),
            x.get("track.tow.gate", quiet)
            * (x.get("track.tow.key", quiet) - 41.0)
            / 19.0,
        )
    ).astype("f4")


class Mill:
    def __init__(self, ctx, w, h, ss, rig):
        self.ctx = ctx
        self.last = -2

        def shader(name):
            return (HERE / name).read_text()

        self.surface = ctx.program(
            vertex_shader=shader("lathe.vert"), fragment_shader=shader("mill.frag")
        )
        self.lens = ctx.program(
            vertex_shader=SCREEN, fragment_shader=shader("bloom.frag")
        )
        self.nave = ctx.program(
            vertex_shader=SCREEN, fragment_shader=shader("coast.frag")
        )
        self.sparks = ctx.program(
            vertex_shader=shader("swarf.vert"),
            fragment_shader="""#version 330
        in vec3 heat;in vec2 at;out vec4 color;
        void main(){color=vec4(heat*(1.-abs(at.y))*(1.-at.x*.89),0.);}
        """,
        )
        self.flood = ctx.vertex_array(self.nave, [])
        self.full = ctx.vertex_array(self.lens, [])
        with np.load(rig, allow_pickle=False) as data:
            self.eye = data["eye"]
            self.mats = data["models"]
            self.proj = data["vp"]
            self.mesh = ctx.vertex_array(
                self.surface,
                [
                    (
                        ctx.buffer(data["mesh"].tobytes()),
                        "3f 3f 2f",
                        "coord",
                        "normal",
                        "tags",
                    )
                ],
            )
            self.contacts = data["bursts"]
            self.buffer = ctx.buffer(reserve=self.contacts.nbytes)
            self.trail = ctx.vertex_array(
                self.sparks, [(self.buffer, "4f/i", "strike")]
            )
        size = (w * ss, h * ss)
        self.image = ctx.texture(size, 4, dtype="f2")
        self.image.repeat_x = self.image.repeat_y = False
        self.scene = ctx.framebuffer([self.image], ctx.depth_renderbuffer(size))
        self.steel = ctx.texture(
            (1024, 1024),
            1,
            np.random.default_rng(432)
            .integers(0, 256, (1024, 1024), dtype="u1")
            .tobytes(),
        )
        self.steel.build_mipmaps()
        self.steel.use(1)
        self.surface["steel"] = 1
        self.lens["history"] = 2
        self.ocean = ctx.simple_framebuffer((w, h), components=3)
        self.prev = [ctx.texture((w, h), 4, dtype="f2") for _ in range(2)]
        self.pages = [ctx.framebuffer([v]) for v in self.prev]
        ctx.blend_func = gl.ONE, gl.ONE

    def draw(self, k, s):
        if s[20] >= 0:
            self.ocean.use()
            for key, v in zip(
                ("score", "kit", "audio"), s[20:32].reshape(3, 4), strict=True
            ):
                self.nave[key].value = tuple(v)
            self.flood.render(vertices=3)
            return self.ocean.read(components=3, alignment=1)
        p = self.surface
        vp = self.proj[k].T.tobytes()
        p["vp"].write(vp)
        p["poses"].write(self.mats[k].transpose(0, 2, 1).tobytes())
        p["eye"].value = tuple(self.eye[k])
        for prog in (p, self.lens):
            for j, key in enumerate(("hits", "music", "bands", "pulse", "reply")):
                if key in prog:
                    prog[key].value = tuple(s[4 * j : 4 * j + 4])
            if "brake" in prog:
                prog["brake"].value = tuple(s[32:36])
        self.scene.use()
        self.scene.clear(0.009, 0.013, 0.017, 0.0)
        self.ctx.enable(gl.DEPTH_TEST)
        self.mesh.render()
        now = k / 60.0
        age = now - self.contacts[:, 0]
        live = self.contacts[(age >= -0.014) & (age < 0.55)]
        if len(live):
            self.buffer.write(live.tobytes())
            self.sparks["vp"].write(vp)
            self.sparks["now"].value = now
            self.scene.depth_mask = False
            self.ctx.enable(gl.BLEND)
            self.trail.render(vertices=504, instances=len(live))
            self.ctx.disable(gl.BLEND)
            self.scene.depth_mask = True
        self.ctx.disable(gl.DEPTH_TEST)
        self.image.build_mipmaps(max_level=6)
        self.image.use(0)
        self.prev[1 - k % 2].use(2)
        self.pages[k % 2].use()
        self.lens["reset"] = k != self.last + 1
        self.last = k
        self.full.render(vertices=3)
        return self.pages[k % 2].read(components=3, alignment=1)


if __name__ == "__main__":
    args = options(__doc__, 120)
    render(args, 1, performance, lambda *a: Mill(*a, args.folder / "wheel" / "rig.npz"))
