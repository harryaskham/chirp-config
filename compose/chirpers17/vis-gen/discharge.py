"""The Last Machine v34. A descending octave migrates from ceiling to road."""

import argparse
import json
from pathlib import Path

import numpy as np
from daily import view
from machine import Station, camera, score
from print import digest
from pylons import Capital, blocks
from studies import main

HERE = Path(__file__).parent
START, STOP = 1600, 2000
PICK = {
    "recoil": [
        (0, 65),
        (2, 65),
        (5, 66),
        (10, 65),
        (18, 53),
        (26, 53),
        (32, 53),
        (34, 48),
        (37, 53),
    ]
    + [
        (58 + a / 4, p)
        for a, p in zip((0, 3, 6, 8, 10, 13), (65, 65, 66, 72, 65, 64), strict=True)
    ],
    "mandrel": [(16, 53), (21, 54), (48, 41), (50, 41), (53, 42)],
    "bleeder": [(12.75, 59), (29, 47), (40, 41), (46.5, 35)],
}
X = (np.arange(6) - 2.5) * 0.934


def drives(events, tracks):
    # Six stations over the road. Two registers, no synthesized fourth stroke.
    out = np.zeros((400, 2, 6, 4))
    chimes = np.zeros(400)
    for voice, layout in PICK.items():
        notes = events[voice]
        tokens = [s for s in tracks[voice]["score"].split() if not s.startswith("R/")]
        phrase = [
            (n, t)
            for n, t in zip(notes, tokens, strict=True)
            if START - 0.5 <= n[0] / 800 < STOP - 0.5
        ]
        for (slot, note), ((sample, end, key, velocity), token) in zip(
            layout, phrase, strict=True
        ):
            if note != key or abs(sample / 800 - START - slot * 6.25) > 0.7:
                raise ValueError("wrong Piston note: " + voice)
            k = round(sample / 800) - START
            age = np.arange(min(400 - k, 45))
            dur = (end - sample) / 800
            params = dict(s.split("=") for s in token.split("^")[1:])
            bend = np.array(params["bend"].split(">"), float)
            pitch = np.interp(age + 0.5, np.linspace(0, dur, len(bend)), bend)
            if voice == "bleeder":
                chimes[k : k + len(age)] = np.exp(-age / 11) * velocity / 127
                continue
            low = int(voice == "mandrel")
            fast = slot >= 58
            site = (
                layout.index((slot, note)) - 9
                if fast
                else (0, 2, 5, 10).index(slot % 16)
            )
            power = velocity / 127 * np.exp(-age / (5.2 if fast else 10.0))
            force = np.exp(-np.maximum(0, age - dur) / 5.4)
            bend = (key - 53 + pitch) / 12
            motion = np.exp(-age / 8.0) * np.sin(0.58 * age)
            out[k : k + len(age), low, site] = np.column_stack(
                (power, force, bend * force, motion)
            )
    return out, chimes


def cue(reel):
    _, m = reel.bus(10)
    path = reel.root / "chirpers17-t10.yaml"
    if m["plan"] != "594ee81926cc08be" or digest(path) != m["source_sha256"]:
        raise ValueError("expected v34 Piston")
    tracks = {s["name"]: s for s in json.loads(path.read_bytes())["tracks"]}
    part, bells = drives(m["events"], tracks)
    return [
        (
            s,
            (k - START, part[k - START], bells[k - START])
            if START <= k < STOP
            else None,
        )
        for k, s in enumerate(score(reel))
    ]


def leader(x, lo, hi, energy, side, age):
    """Branched dielectric breakdown. Parent displacements are inherited by both daughters."""
    rng = np.random.default_rng(713 + round(100 * x) + int(age) // 2)
    y = np.linspace(lo, hi, 65)
    u = np.linspace(0, 1, 65)
    delta = np.zeros((2, 65))
    for stride in (32, 16, 8, 4, 2, 1):
        j = np.arange(stride, 65, 2 * stride)
        delta[:, j] = 0.5 * (delta[:, j - stride] + delta[:, j + stride]) + rng.normal(
            0, 0.073 * (stride / 8) ** 0.56, (2, len(j))
        )
    coords = np.column_stack([x + delta[0], y, -2.0 + delta[1]])

    def links(p, width, power):
        d = np.diff(p, axis=0)
        q = (p[1:] + p[:-1]) * 0.5
        roll = np.arctan2(-d[:, 0], d[:, 1])
        tilt = np.arctan2(d[:, 2], np.linalg.norm(d[:, :2], axis=1))
        return blocks(
            *q.T,
            width,
            np.linalg.norm(d, axis=1) + width * 0.44,
            width,
            roll,
            kind=10,
            power=power,
            id=side,
            tilt=tilt,
        )

    pieces = [links(coords, 0.021 + 0.022 * energy, energy)]
    for j, sign in [(19, -1), (32, 1), (45, -1), (52, 1)]:
        t = u[:13] * 5.33
        offsets = np.column_stack(
            (sign * t * 0.34, t * 0.31 * side, 0.15 * t)
        ) + rng.normal(0, 0.028, (13, 3))
        offsets[0] = 0
        pieces.append(links(coords[j] + offsets, 0.013, energy * (1 - t[1:]) * 0.48))
    return pieces


def insulators(current):
    age, hands, bell = current
    parts = []
    # Two banks facing one another. Pitch offset changes physical travel, not
    # colour. Small sections of the stack remain in place as the tips slide.
    energ = hands[:, :, 0]
    tip = []
    for row, side in enumerate((1, -1)):
        strike, hold, bend, bounce = hands[row].T
        length = 0.51 + 0.50 * hold + 0.182 * bend + 0.084 * bounce
        base = 2.26 + 2.12 * side
        y = base - length * side
        tip.append(y)
        parts.extend(
            [
                blocks(
                    0.0,
                    base + 0.115 * side,
                    -2.0,
                    6.17,
                    0.241,
                    0.58,
                    kind=7,
                    power=bell,
                ),
                blocks(
                    X,
                    base - length * 0.5 * side,
                    -2.0,
                    0.114,
                    length,
                    0.114,
                    kind=8,
                    power=strike,
                    id=side,
                ),
                blocks(X, y, -2.0, 0.19, 0.12, 0.19, kind=9, power=strike, id=side),
            ]
        )
        # Porcelain sheds. The last discs shrink around the exposed electrode.
        j = np.arange(16)[None, None, :]
        l = np.arange(6)[:, None, None]
        a = j * np.pi / 8
        r = np.array([0.306, 0.267, 0.231, 0.193, 0.151, 0.082])[None, :, None]
        parts.append(
            blocks(
                X[l] + r * np.cos(a),
                base - side * (0.071 + np.arange(6)[None, :, None] * 0.082),
                -2.0 + r * np.sin(a),
                0.056,
                0.051,
                r * 0.41,
                yaw=a,
                kind=7,
                power=strike[l],
                id=side,
            )
        )
        # A narrow chrome collector and black mica rings at each collar.
        parts.append(
            blocks(
                X[l] + 0.108 * np.cos(a),
                y[l] + 0.052 * side,
                -2.0 + 0.108 * np.sin(a),
                0.038,
                0.106,
                0.045,
                yaw=a,
                kind=8,
                power=strike[l],
                id=side,
            )
        )
    volts = energ.max(axis=0)
    for j in np.flatnonzero(volts > 0.103):
        side = 1 if energ[0, j] > energ[1, j] else -1
        parts.extend(leader(X[j], tip[1][j], tip[0][j], volts[j], side, age))
    # Pairs of steel hangers and amber depth marks on the load-bearing rails.
    for side in (-1, 1):
        parts.append(
            blocks(
                side * 3.04, 2.26, -2.0, 0.098, 7.0, 0.36, kind=8, id=side, power=bell
            )
        )
        parts.append(
            blocks(
                side * 3.04,
                np.arange(33) * 0.125 + 0.21,
                -1.81,
                0.128,
                0.021,
                0.022,
                kind=9,
                power=bell,
                id=side,
            )
        )
        # Carry the overhead weight out to the buildings, not just the floor.
        # Lock the opposite end of the flying braces into the *lower* skyline.
        for bank in (-1, 1):
            j = np.arange(23)
            a = j * np.pi / 44
            y = 2.26 + bank * (0.28 + 1.76 * np.sin(a))
            x = side * (3.22 + 1.89 * (1.0 - np.cos(a)))
            parts.append(
                blocks(
                    x,
                    y,
                    -2.12,
                    0.46,
                    0.149,
                    0.58,
                    -side * bank * a,
                    kind=8,
                    power=bell,
                    id=bank,
                )
            )
            parts.append(
                blocks(
                    x,
                    y,
                    -1.794,
                    0.22,
                    0.069,
                    0.098,
                    -side * bank * a,
                    kind=9,
                    power=0.071 + 0.56 * bell,
                    id=bank,
                )
            )
            parts.append(
                blocks(
                    side * 3.04,
                    2.26 + bank * 2.19,
                    -2.0,
                    0.41,
                    0.52,
                    0.73,
                    kind=8,
                    power=bell,
                    id=bank,
                )
            )
            parts.append(
                blocks(
                    side * 3.04,
                    2.26 + bank * 2.19,
                    -1.617,
                    0.21,
                    0.317,
                    0.068,
                    kind=9,
                    power=0.13 + 0.72 * bell,
                    id=bank,
                )
            )
        # Each incoming note leaves its own shock of heat in the rail.
        y = 2.26 + side * 2.237
        power = energ[0 if side > 0 else 1]
        parts.append(
            blocks(X, y, -1.687, 0.77, 0.161, 0.078, kind=8, power=power, id=side)
        )
        v = np.arange(9)[None, :] - 4
        parts.append(
            blocks(
                X[:, None] + 0.075 * v,
                y,
                -1.642,
                0.045,
                0.118 - 0.014 * abs(v),
                0.028,
                kind=9,
                power=power[:, None] + 0.058,
                id=side,
            )
        )
    return np.concatenate(parts)


class Gantry(Capital):
    current = None

    def make(self, state):
        town = super().make(state)
        if self.current is None:
            return town
        return np.concatenate((town, insulators(self.current))).astype("f4")


def traverse(s):
    t = s[0]
    if not 16 <= t < 20:
        return camera(s)
    u = (t - 16) * 0.25
    # Keep the two witnesses in the lower edge until the last answer. Take
    # the camera up through the contact height as the octave descends.
    eye = np.array([-2.51 + 4.97 * u, 1.04 + 2.06 * u + 0.052 * s[2], 4.37 - 1.21 * u])
    aim = np.array([-0.46 + 0.88 * u, 2.19 + 0.09 * u, -2.0])
    axis = view(eye, aim, -0.113 + 0.17 * u)
    return eye, axis, (1.76 - 0.23 * u + 0.026 * s[2], 3, u, 16)


class Storm(Station):
    capacity = 9200
    viewpoint = staticmethod(traverse)

    def material(self):
        return (
            super()
            .material()
            .replace(
                "#version 330", "#version 330\n" + (HERE / "plasma.glsl").read_text()
            )
        )

    def __init__(self, *args):
        super().__init__(*args)
        self.layout = Gantry()

    def draw(self, k, record):
        state, self.layout.current = record
        if k in (START, STOP):
            self.last = -2
        if self.layout.current is not None:
            _, hands, _ = self.layout.current
            self.build["charge"].write(
                np.column_stack((hands[0, :, 0], hands[1, :, 0])).astype("f4").tobytes()
            )
        return super().draw(k, state)


PROGRAM = [(10, 15, 21, cue, Storm)]
if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder", type=Path)
    p.add_argument("out", type=Path)
    p.add_argument("--width", type=int, default=768)
    main(p.parse_args(), PROGRAM, "piston-2f62fd834-inputs.json")
