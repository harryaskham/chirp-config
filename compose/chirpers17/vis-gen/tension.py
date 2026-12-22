"""Final light and rig cues for the two outside tracks. Time is always local 60 Hz."""

from pathlib import Path

import numpy as np
from drawing import read
from flux import Inductor
from machine import Station
from pylons import Capital, blocks

HERE = Path(__file__).parent


def curve(field, age, duration):
    knots = np.array(field.split(">"), float)
    return np.interp(age + 0.5, np.linspace(0, duration, len(knots)), knots)


def film(events, tracks, count):
    """Two picks disturb the oil; a third, much narrower catch on the vent."""
    out = np.zeros((count, 3, 4), "f4")
    for j, name in enumerate(("swage", "mandrel", "relief")):
        beats, gains = zip(*tracks[name]["auto"]["choke"]["points"], strict=True)
        times = [float(b.removesuffix("b")) * 3600 / 148 for b in beats]
        for k, d, key, v, e in read(events, tracks, name, 2700, 3100):
            age = np.arange(int(d) + 20)
            gate = 1.0 - np.interp(k + age + 0.5, times, gains)
            pitch = curve(e["draw" if j < 2 else "pull"], age, d)
            if j == 2:
                force = 0.45 + 0.66 * curve(e["load"], age, d)
            else:
                force = 1.0 - 0.34 * float(e["pm"])
            residual = np.exp(-np.maximum(0.0, age - d + 0.5) / 4.1)
            strength = v * force * (0.35 * gate + 0.65 * residual)
            direction = -1 if int(e.get("up", 0)) else 1
            yaw = (
                (key - 41) * np.pi / 6.0
                + direction * (age * 0.067 + pitch * 0.34)
                + j * 1.93
            )
            advance = 0.19 * age + 0.23 * pitch
            out[k : k + len(age), j] = np.column_stack((strength, yaw, pitch, advance))
    return out


def fronts(events, tracks, count):
    """The reflected fronts are a separate timing lane, never a second screen effect."""
    lane = np.zeros((count, 4), "f4")
    lane[5600:6400, 3] = 1.0
    for k, d, key, v, e in read(events, tracks, "ballast", 6000, 6400):
        age = np.arange(min(48, 6400 - k))
        bend = curve(e["bend"], age, d)
        speed = 1.0 + 0.03 * (key - 29)
        extent = speed * age + np.cumsum(0.13 * bend)
        strength = (
            v * (0.68 + 0.031 * float(e["bend"].split(">")[0])) * np.exp(-age / 21.0)
        )
        lane[k : k + len(age), :2] = np.column_stack((extent, strength))
    for name, field, gain in [
        ("broach", "bore", 0.54),
        ("wreck", "bite", 0.79),
        ("shiver", "fin", 0.24),
    ]:
        for k, d, _, v, e in read(events, tracks, name, 6000, 6400):
            age = np.arange(int(d) + 4)
            lane[k : k + len(age), 2] += (
                v
                * gain
                * curve(e[field], age, d)
                * np.exp(-np.maximum(age - d, 0.0) / 2)
            )
    mirror = np.zeros_like(lane)
    mirror[:-12] = lane[12:]
    return np.stack([lane, mirror], axis=1)


def patch(shader, filename, anchor, action):
    if shader.count("void main(){") != 1 or shader.count(anchor) != 1:
        raise ValueError("lost lighting stage")
    code = (HERE / filename).read_text()
    return shader.replace("void main(){", code + "\nvoid main(){").replace(
        anchor, action + "\n    " + anchor
    )


class Tempered(Inductor):
    def material(self):
        return patch(
            super().material(),
            "strain.glsl",
            "float fog=",
            "lit=temper(lit,P,local,n,v,oil,wear,id);",
        )

    def draw(self, k, record):
        base, coils, row = record
        self.surface["strain"].write(row.tobytes())
        return super().draw(k, (base, coils))


def cables(anchors, side, pressure, drive_angle):
    """Wound triples between the first nine plungers on each bank.

    Centre each span on the actual moving head, not its unloaded position.
    Ends are pinned. An arriving shock first pulls each loop taut then lets
    it bow past equilibrium. The two outside strands exchange positions.
    """
    age, drive, chatter, _ = pressure
    z = anchors[:, 2, None, None]
    x = anchors[:, 0, None, None] - 0.56 * np.sign(anchors[:, 0, None, None])
    y = anchors[:, 1, None, None] - side * 4.61
    # Every other one of the 18 anchors is on the opposite wall.
    depth = 0.5 * (z[:-2] + z[2:])
    wave = np.sqrt((depth + 8.0) ** 2 + (0.71 * y[:-2]) ** 2) - 0.63 * age
    tension = drive / (1.0 + 0.91 * wave**2)
    energy = tension + 0.19 * chatter
    u = np.linspace(0.0, 1.0, 13)[None, :, None]
    phase = np.array([0.0, 2.094395, 4.188790])[None, None, :] + u * 11.5 + depth * 0.6
    sag = 4.0 * u * (1.0 - u)

    def join(v):
        return v[:-2] * (1.0 - u) + v[2:] * u

    px = (
        join(x)
        + 0.073 * np.sin(phase)
        + sag * (0.21 + 0.24 * energy) * np.sin(2.3 * depth + 3.14 * u + drive_angle)
    )
    py = (
        join(y)
        + 0.073 * np.cos(phase)
        + side
        * sag
        * (0.88 - 0.66 * tension + 0.16 * np.sin(4.0 * u + depth) * chatter)
    )
    pz = join(z)

    def mid(v):
        return 0.5 * (v[:, :-1] + v[:, 1:])

    dx, dy, dz = [np.diff(v, axis=1) for v in (px, py, pz)]
    # Vertex rotations are x, then y, then z. Map the long Z axis to
    # each tangent; a small overlap closes the bevels at the seams.
    norm = np.sqrt(dx * dx + dy * dy + dz * dz)
    wire = blocks(
        mid(px),
        mid(py),
        mid(pz),
        0.061,
        0.061,
        norm + 0.031,
        yaw=np.arctan2(dx, -dz),
        tilt=np.arcsin(dy / norm),
        kind=7,
        power=0.08 + energy,
        id=np.arange(3),
    )
    joints = blocks(
        x,
        y,
        z,
        0.31,
        0.41,
        0.27,
        kind=8,
        power=0.13 + 0.22 * chatter,
        id=np.arange(len(x))[:, None, None],
    )
    return [wire, joints]


class Grid(Capital):
    def city(self, state):
        parts = super().city(state)
        heads = [
            p[:18]
            for p in parts
            if len(p) == 24 and p[0, 9] == 2 and np.isclose(p[0, 4], 9.84)
        ]
        if len(heads) != 2:
            raise ValueError("expected two banks")
        for h, side, pressure in zip(heads, (1, -1), self.current, strict=True):
            parts.extend(cables(h, side, pressure, state[1]))
        return parts


class Conduit(Station):
    def __init__(self, *args):
        super().__init__(*args)
        self.layout = Grid()

    def material(self):
        return patch(
            super().material(),
            "blackout.glsl",
            "float fog=",
            "c=blackout(c,m,P,local,scale,id,power,ice,fire,rim,fine,exposed,glint);",
        )

    def draw(self, k, record):
        s, self.layout.current = record
        self.build["fault"].write(self.layout.current.tobytes())
        return super().draw(k, s)
