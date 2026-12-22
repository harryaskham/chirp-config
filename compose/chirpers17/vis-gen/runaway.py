#!/usr/bin/env python3
"""Black Mass Transit: a ticket punched out of the image. The missing fare develops on the pane."""

import argparse
import json
from pathlib import Path

import numpy as np
from condensation import BEGIN, Rain, score_glass
from filament import aperture
from print import SCREEN, digest
from studies import main

HERE = Path(__file__).parent
FIRST = 7200


def wind(events, tracks):
    """Take the stamp from the two hands, including both sides of the final opposed bend."""
    t = np.arange(FIRST, BEGIN) + 0.5
    step = events["stepper"]
    right = events["flyback"]
    whistle = events["relief"]
    if [n[2] for n in step] != [31, 34, 33, 31, 38] or [n[2] for n in whistle] != [
        69,
        68,
        65,
        62,
    ]:
        raise ValueError("expected the runaway fare and four calls")
    if any(
        r[2] - l[2] != 12 or abs(r[0] - l[0]) > 400
        for l, r in zip(step, right, strict=True)
    ):
        raise ValueError("misaligned jaws")
    beats = np.array([n[0] for n in step]) / 20000
    if abs(beats[0] - 297.1425) > 0.006 or not np.allclose(
        np.diff(beats) * 48, [42, 33, 24, 15], atol=0.21
    ):
        raise ValueError("expected an accelerating last bar")

    def ease(z):
        z = np.clip(z, 0, 1)
        return z * z * (3 - 2 * z)

    calls, rebound, advance, stamp, shock = np.zeros((5, len(t)))
    for a, _, pitch, velocity in whistle[:3]:
        age = np.maximum(t - a / 800, 0)
        calls += ease(age / 11)
        rebound += (
            0.35
            * np.sin(age * (0.38 + (pitch - 65) * 0.04))
            * np.exp(-age / 13)
            * velocity
            / 100
        )
    for i, (a, _, _, v) in enumerate(step):
        age = t - a / 800
        # The metal closes on the pulse. The stock advances in the preceding gap.
        if i:
            advance += ease((age + 5) / 5)
        stamp += ease((age + 1.0) / 2.0)
        shock += (
            np.sin(np.maximum(0, age) * 0.92)
            * np.exp(-np.maximum(age, 0) / 3.1)
            * v
            / 127
        )

    def lane(name):
        return aperture(tracks[name]["auto"][name + "stop"]["points"], BEGIN)[FIRST:]

    def bend(name, attr, note):
        knots = [
            token.split("^" + attr + "=")[-1].split("^")[0]
            for token in tracks[name]["score"].split()
            if "^" + attr + "=" in token
        ][-1]
        values = np.array(knots.split(">"), float)
        return np.interp(
            t, np.linspace(note[0] / 800, note[1] / 800, len(values)), values
        )

    up = bend("relief", "valve", whistle[-1])
    down = bend("flyback", "haul", right[-1])
    split = (up - down) / 12
    return np.column_stack(
        [calls, rebound, advance, stamp, lane("stepper"), lane("flyback"), shock, split]
    ).astype("f4")


def fare(reel):
    _, bus = reel.bus(7)
    src = reel.root / "chirpers17-t7.yaml"
    if bus["plan"] != "af80cefd35e49ab3" or digest(src) != bus["source_sha256"]:
        raise ValueError("need Transit v26")
    tracks = {v["name"]: v for v in json.loads(src.read_text())["tracks"]}
    controls = np.zeros((bus["frames"], 8), "f4")
    controls[FIRST:BEGIN] = wind(bus["events"], tracks)
    return np.column_stack([score_glass(reel), controls])


class Punch(Rain):
    def __init__(self, ctx, w, h, ss):
        super().__init__(ctx, w, h, ss)
        self.sheet = ctx.texture((w * ss, h * ss), 4, dtype="f2")
        self.sheet.repeat_x = self.sheet.repeat_y = False
        self.impression = ctx.framebuffer([self.sheet])
        self.ticket = ctx.program(
            vertex_shader=SCREEN, fragment_shader=(HERE / "fare.frag").read_text()
        )
        self.ticket["passenger"] = self.house["passenger"].value
        self.ticket["stock"] = 9
        self.tool = ctx.vertex_array(self.ticket, [])

    def develop(self, k, state):
        if not FIRST <= k < BEGIN:
            return self.stage
        if k in (FIRST, FIRST + 150):
            self.last = -2
        self.ticket["registers"].value = tuple(state[25:29])
        self.ticket["strike"].value = tuple(state[29:33])
        self.ticket["score"].value = tuple(state[:4])
        self.stage.use(0)
        self.impression.use()
        self.tool.render(vertices=3)
        return self.sheet


PROGRAM = [(7, 95, 105, fare, Punch)]
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("--width", type=int, default=768)
    main(parser.parse_args(), PROGRAM, "fare-d419064e1-inputs.json", dependencies=())
