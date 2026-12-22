"""Dead Man's Switch, silver print. Long bones transmit a second, backwards performance."""

from pathlib import Path

import moderngl as gl
import numpy as np
from daily import options, render
from phalanx import expose
from relay import SETUPS, Plate, score

HERE = Path(__file__).parent
# The radius/ulna feed four fingers and a thumb. Equal stations meet at each joint.
PATHS = np.array(
    [[0, 0.295]] * 2
    + [[0.295, 0.55], [0.55, 0.753], [0.753, 0.902], [0.902, 1]] * 4
    + [[0.295, 0.53], [0.53, 0.661], [0.661, 0.79]],
    "f4",
)


def ease(x):
    a = np.clip(x, 0, 1)
    return a * a * (3 - 2 * a)


def mineral(length=224, size=72):
    """RG8: a mineral shell with cancellous struts and a branching live centre.

    Shared across all 21 articulated volumes. Coordinates run down the shaft,
    across the flat of the knuckle and into the plate; no screen-space noise.
    """
    x = (np.arange(length, dtype="f4")[None, None, :] + 0.5) / length
    y = ((np.arange(size, dtype="f4")[None, :, None] + 0.5) / size - 0.5) * 3.2
    z = y.transpose(1, 0, 2)
    # Asymmetric heads, a saddle at each joint and a slightly bowed shaft.
    end = np.minimum(x, 1 - x)
    tip = ease((0.31 - end) / 0.26)
    u = y - 0.102 * np.sin(5 * x) - 0.043 * np.sin(12 * x)
    v = z - 0.091 * np.sin(4 * x + 1.71)
    theta = np.arctan2(v, u)
    waist = 0.81 - 0.082 * x + 0.47 * tip + 0.041 * np.cos(3 * theta + x * 2.3)
    waist += 0.037 * np.cos(8 * theta - 4 * x) + 0.018 * np.sin(18 * theta + 7 * x)
    radial = np.sqrt((u * (1 - 0.091 * tip)) ** 2 + (v * (1 + 0.19 * tip)) ** 2)
    cap = 0.049 + 0.026 * np.exp(-((u / 0.29) ** 2)) + 0.044 * (radial / 1.15) ** 2
    skin = np.minimum(waist - radial, (end - cap) * 6.71)
    wall = 0.157 - 0.081 * tip + 0.031 * np.cos(5 * theta + 4.3 * x)
    cortex = ease((skin + 0.027) / 0.055) * (1.0 - ease((skin - wall) / 0.048))
    # Curved struts carry load from knuckles into the wall. Resist the urge
    # to make this regular: twist the cells according to distance from the joint.
    a = 69 * x + 2 * np.sin(6 * u + 2 * v) + 8 * skin
    b = 12 * u + 1.7 * np.sin(16 * x + 4 * v)
    c = 12 * v + 1.1 * np.sin(6 * u + 7 * x)
    cell = np.sin(a) * np.cos(b) + np.sin(b) * np.cos(c) + np.sin(c) * np.cos(a)
    lattice = np.exp(-((cell / 0.31) ** 2))
    fill = ease(skin / 0.077)
    stria = np.sin(29 * theta + 3 * np.sin(8 * x) + 7 * x)
    bone = 0.92 * cortex * (0.96 + 0.06 * stria) + fill * (
        0.043 + (0.091 + 0.27 * tip) * lattice
    )
    # A double copper helix, splitting under each articular surface.
    nerve = 0.0
    for sign in [-1, 1]:
        d = (u - sign * (0.14 + 0.24 * tip) * np.sin(14 * x + 1)) ** 2 + (
            v - sign * 0.127 * np.cos(14 * x)
        ) ** 2
        nerve = nerve + 0.82 * np.exp(-d / 0.013)
    nerve = fill * (nerve + 0.91 * tip * lattice + 0.056 * cortex)
    return np.rint(255 * np.clip(np.stack((bone, nerve), axis=-1), 0, 1)).astype("u1")


def telegram(events, frames, columns=128):
    """Draw the nerve impulses on a time × path texture. No hidden playhead."""
    pos = (np.arange(columns) + 0.5) / columns
    voltage = np.zeros((frames, columns), dtype="f4")
    # Conduction time in pictures; negative numbers return from the contact.
    for names, duration, gain in [
        ("pawL pawR", 20, 0.6),
        ("wiretap livewire", 15, 0.92),
        ("brass", 32, 0.91),
        ("tripwire", 11, 1.0),
        ("contact", -19, 1.0),
        ("blade sinker", -14, 0.67),
        ("dryline", -26, 1.0),
        ("shortwire", -10, 1.0),
        ("striker", -13, 1.0),
        ("knuckle", -17, 0.77),
        ("cab retort", -12, 0.82),
        ("relay", -18, 1.0),
        ("coupler", -17, 0.65),
        ("spike", 12, 1.0),
        ("return", -12, 1.0),
    ]:
        for name in names.split():
            for sample, _, note, vel in events.get(name, []):
                k = round(sample / 800)
                stop = min(frames, k + abs(duration) + 11)
                if k >= stop:
                    continue
                t = np.arange(stop - k)[:, None]
                head = abs(duration) * (pos if duration > 0 else 1 - pos)
                lag = t - head
                sharpness = 1.02 + np.clip((72 - note) / 26, 0, 2)
                v = np.exp(-((lag / np.where(lag > 0, sharpness * 1.71, 1.2)) ** 2))
                voltage[k:stop] += v * (vel / 127) * gain
    return np.tanh(voltage)


def performance(reel):
    src = score(reel)
    _, meta = reel.bus(2)
    # The quiet Fuse is subtraction film. The opaque core is lost, not the
    # current it carried. Return to bone when the hand closes again.
    bar = src[:, 0]
    clear = ease((bar - 60.0) / 1.51) * (1 - ease((bar - 66.41) / 1.59))
    return np.column_stack((src, clear, telegram(meta["events"], len(src))))


class Silver(Plate):
    def __init__(self, ctx, w, h, ss):
        super().__init__(ctx, w, h, ss)
        self.projector = ctx.program(
            vertex_shader=(HERE / "marrow.vert").read_text(),
            fragment_shader=(HERE / "marrow.frag").read_text(),
        )
        self.skeleton = ctx.buffer(reserve=len(PATHS) * 9 * 4)
        self.slab = ctx.vertex_array(
            self.projector, [(self.skeleton, "4f 3f 2f /i", "base", "tip", "path")]
        )
        atlas = mineral()
        self.material = ctx.texture3d(atlas.shape[2::-1], 2, atlas.tobytes())
        self.material.repeat_x = self.material.repeat_y = self.material.repeat_z = False
        self.projector["atlas"] = 3
        self.electrode = ctx.texture((128, 1), 1, dtype="f4")
        self.electrode.repeat_x = False
        self.projector["nerves"] = 4
        self.projector["now"] = 0.5
        self.shot = None

    def volumes(self, state):
        shafts = []
        lines = expose(state, shafts)
        poses = np.column_stack((shafts, PATHS)).astype("f4")
        self.skeleton.write(poses.tobytes())
        return lines

    def develop(self, state, axis, aim, width):
        self.material.use(3)
        self.electrode.write(state[21:].astype("f4").tobytes())
        self.electrode.use(4)
        p = self.projector
        p["center"].value = aim
        p["axis"].write(axis.T.tobytes())
        p["width"] = width
        p["subtraction"] = float(state[20])
        self.slab.render(mode=gl.TRIANGLE_STRIP, vertices=4, instances=len(PATHS))

    def draw(self, k, state):
        shot = max(s[0] for s in SETUPS if s[0] <= float(state[0]) + 78 / 14400)
        if self.shot != shot:
            self.shot = shot
            self.last = -2
        return super().draw(k, state)


if __name__ == "__main__":
    render(options(__doc__, 128), 2, performance, Silver)
