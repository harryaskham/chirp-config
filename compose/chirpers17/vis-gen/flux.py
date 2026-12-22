#!/usr/bin/env python3
"""Kill the Flywheel v27. Read the new left and right pickups in the surface of a magnetic fluid."""

import argparse
import json
from functools import partial
from pathlib import Path

import moderngl as gl
import numpy as np
from print import SCREEN, digest
from studies import main
from undertread import Undertread, crossing

HERE = Path(__file__).parent
ENTER = 7572
LEAVE = 7784
REPLIES = {
    "yoke": [(0, 41), (5, 42), (26, 41)],
    "fork": [(2, 41), (5, 53), (26, 41), (26.75, 52)],
    "solenoid": [(16, 53), (18, 53), (21, 54)],
}


def lane(points):
    """Exposure-average a linear automation lane. Lift is per note; choke and feed are not."""
    x = np.array([float(t.removesuffix("b")) * 3600 / 148 for t, _ in points])
    y = np.array([v for _, v in points])
    frames = np.arange(ENTER, LEAVE + 1)
    if x[0] != 0 or not np.all(np.diff(x) > 0):
        raise ValueError("bad automation clock")
    grid = np.union1d(frames, x)
    values = np.interp(grid, x, y)
    integral = np.r_[0, np.cumsum(np.diff(grid) * (values[1:] + values[:-1]) * 0.5)]
    return np.diff(integral[np.searchsorted(grid, frames)])


def control(events, tracks):
    """Three independent drives. An absent fourth solenoid attack must never be inferred from a guitar."""
    frames = np.arange(ENTER, LEAVE) + 0.5
    banks = []
    for name, layout in REPLIES.items():
        track = tracks[name]
        notes = events[name]
        tokens = [s for s in track["score"].split() if not s.startswith("R/")]
        auto = track["auto"]
        gate = 1 - lane(auto["choke"]["points"])
        feed = lane(auto["feed"]["points"]) if "feed" in auto else 0
        drive, shine, lift, heat = np.zeros((4, len(frames)))
        for (offset, key), (first, last, n, v), token in zip(
            layout, notes, tokens, strict=True
        ):
            if (
                n != key
                or abs(first / 800 - (312 + offset / 4) * 3600 / 148) > 0.92
                or last <= first
            ):
                raise ValueError("wrong contact on " + name)
            t = (frames - first / 800) / (last / 800 - first / 800)
            fields = dict(k.split("=", 1) for k in token.split("^")[1:])

            def curve(attr, t=t, fields=fields):
                knots = np.array(fields[attr].split(">"), dtype=float)
                return np.interp(t, np.linspace(0, 1, len(knots)), knots)

            age = frames - 0.5 - round(first / 800)
            u = np.maximum(0, age)
            # Close rapidly and release under spring tension. The two simultaneous
            # hits need separate catches even when they share the same picture.
            struck = (age >= 0) * v / 127
            kick = np.exp(-u / 7.2) * struck
            stop = (t >= 0) * np.exp(-np.maximum(0, frames - last / 800) / 3.7)
            drive += kick * (0.90 + 0.25 * np.sin(u * 0.82))
            shine += kick * (1 + 0.32 * (key % 12 == 6))
            if name == "solenoid":
                lift += stop * curve("pull") / 7
                heat += stop * curve("load")
            else:
                lift += stop * (curve("lift") + 0.078 * (key - 41))
                heat += stop * (1 - curve("pm"))
        banks.append(
            np.column_stack(
                [
                    np.clip(drive * 0.87 + 0.29 * gate, 0, 1),
                    shine * (1 - 0.19 * feed),
                    lift,
                    heat,
                ]
            )
        )
    return np.stack(banks, axis=1).astype("f4")


def alignment(reel):
    _, bus = reel.bus(1)
    src = reel.root / "chirpers17-t1.yaml"
    if bus["plan"] != "5c54d39842dafd1e" or digest(src) != bus["source_sha256"]:
        raise ValueError("need v27 Restart")
    tracks = {track["name"]: track for track in json.loads(src.read_text())["tracks"]}
    strikes = control(bus["events"], tracks)
    return [
        (s, strikes[k - ENTER] if ENTER <= k < LEAVE else None)
        for k, s in enumerate(crossing(reel))
    ]


def grid(length, sides):
    """Wrapped tube. Parameter seams are shared in the index buffer."""
    u, a = np.mgrid[0 : length + 1, 0:sides]
    points = np.column_stack((u.ravel() / length, a.ravel() / sides)).astype("f4")
    start = (u[:-1] * sides + a[:-1]).ravel()
    next_ring = (u[:-1] * sides + (a[:-1] + 1) % sides).ravel()
    indices = np.column_stack(
        [start, next_ring, start + sides, start + sides, next_ring, next_ring + sides]
    )
    return points, indices.astype("u4")


class Inductor(Undertread):
    def __init__(self, ctx, w, h, ss, rig):
        super().__init__(ctx, w, h, ss, rig)
        # A separate macro plate. The mill lens then exposes them together,
        # including the ordinary shutter limit in the same output space.
        source = (
            (HERE / "bloom.frag")
            .read_text()
            .replace("#version 330", "#version 330\n#define INDUCTOR")
        )
        self.lens = ctx.program(vertex_shader=SCREEN, fragment_shader=source)
        self.lens["history"] = 2
        self.lens["resolveLOD"] = float(np.log2(ss))
        self.lens["macro"] = 5
        self.full = ctx.vertex_array(self.lens, [])
        self.iron = ctx.program(
            vertex_shader=(HERE / "poles.vert").read_text(),
            fragment_shader=(HERE / "oil.frag").read_text(),
        )
        self.iron["steel"] = 1
        self.field = ctx.texture((w * 2, h * 2), 4, dtype="f2")
        self.field.repeat_x = self.field.repeat_y = False
        self.lab = ctx.framebuffer(
            [self.field], ctx.depth_renderbuffer(self.field.size)
        )
        self.parts = []
        for n, m in [(104, 192), (31, 120), (420, 10), (16, 12), (20, 32)]:
            uv, index = grid(n, m)
            self.parts.append(
                ctx.vertex_array(
                    self.iron,
                    [(ctx.buffer(uv.tobytes()), "2f", "chart")],
                    ctx.buffer(index.tobytes()),
                )
            )

    def draw(self, k, record):
        state, coils = record
        self.lens["fieldFocus"].value = max(
            0.0, min(1.0, (k - ENTER) / 15, (LEAVE - k - 1) / 15)
        )
        if coils is not None:
            self.lab.use()
            self.lab.clear()
            self.ctx.enable(gl.DEPTH_TEST)
            self.iron["drive"].write(coils.tobytes())
            self.iron["age"].value = (
                k - ENTER,
                LEAVE - k,
                (k - ENTER) / (LEAVE - ENTER),
            )
            self.steel.use(1)
            for i, (part, copies) in enumerate(
                zip(self.parts, [2, 2, 2, 48, 32], strict=True)
            ):
                self.iron["kind"] = i
                part.render(instances=copies)
            self.ctx.disable(gl.DEPTH_TEST)
            self.field.build_mipmaps(max_level=6)
            self.field.use(5)
        return super().draw(k, state)


def program(root):
    return [(1, 76, 82, alignment, partial(Inductor, rig=root / "wheel" / "rig.npz"))]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("--width", type=int, default=768)
    args = parser.parse_args()
    main(args, program(args.folder), "restart-c3eed8107-inputs.json", dependencies=())
