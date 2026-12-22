#!/usr/bin/env python3
"""Minefield Disco. Only the living dancer loses their mirrors."""

import numpy as np
from daily import options, render
from disco import Room, source
from steps import sequence

# Same start-of-picture convention as steps.company and disco.shot.
START, BLACK, EXIT, RETURN = [(b * 14400 + 135) // 136 for b in (47, 48, 56, 111)]
COUNT = 36 * 14


def tile():
    """A square mirror, chamfered metal bezel, black cut edge and silver backing."""
    corners = np.array([[-1, -1], [1, -1], [1, 1], [-1, 1]], "f4")

    def layer(size, z):
        return np.column_stack([corners * size, np.full(4, z)])

    top = layer(0.88, 0.0)
    edge = layer(1.0, -0.114)
    under = layer(1.0, -0.31)
    verts = []

    def quad(pts, material):
        for j in (0, 1, 2, 2, 3, 0):
            verts.append([*pts[j], material])

    quad(top, 9)
    quad(under[::-1], 12)
    for i in range(4):
        j = (i + 1) % 4
        quad([edge[i], edge[j], top[j], top[i]], 10)
        quad([under[i], under[j], edge[j], edge[i]], 11)
    return np.array(verts, "f4")


def smooth(t):
    x = np.clip(t, 0, 1)
    return x * x * (3 - 2 * x)


def scatter(events, count):
    """Three separate latches, then five waves. Clamp the pose through Black.

    The last kick contracts exactly the same history in reverse, it doesn't
    respawn new tiles or read the release pose out of a simulation cache.
    """

    def hits(name):
        return [
            v
            for v in events[name]
            if START + 0.18 * (BLACK - START) <= v[0] / 800 < BLACK
        ]

    clicks = hits("click")
    toms = hits("toms")
    final = [v for v in events["kick"] if v[0] / 800 >= RETURN - 0.5]
    if (
        len(clicks) != 3
        or [v[2] for v in toms] != [54, 50, 45, 41, 37]
        or len(final) != 1
    ):
        raise ValueError(
            "expected three clicks, five descending toms and one last kick"
        )
    k = np.arange(count) + 0.5
    t = np.minimum(k, BLACK + 0.5)
    fold = smooth((k - final[0][0] / 800) / 72.0)
    t[k >= RETURN] = BLACK + 0.5 - (BLACK - START) * fold[k >= RETURN]

    def reach(note, span):
        start, _, _, vel = note
        return smooth((t - start / 800) / span) * (0.42 + 0.58 * vel / 127)

    columns = [reach(n, 13) for n in clicks] + [reach(n, 6) for n in toms]
    rows = np.column_stack(columns).astype("f4")
    rows[(k >= EXIT) & (k < RETURN)] = 0
    return rows


def act(reel):
    states = sequence(reel)
    _, meta = reel.bus(6)
    return list(zip(states, scatter(meta["events"], len(states)), strict=True))


class Splinter(Room):
    def __init__(self, ctx, w, h, ss):
        super().__init__(ctx, w, h, ss)
        self.tiles = ctx.program(
            vertex_shader=source("tessera.vert"), fragment_shader=source("mirror.frag")
        )
        self.glints = ctx.vertex_array(
            self.tiles, [(ctx.buffer(tile().tobytes()), "3f 1f", "corner", "alloy")]
        )
        self.tiles["grainMap"] = 2
        self.motion = None

    def cast_company(self, count, head, eye, cam, lens):
        self.metal["separate"] = self.motion is not None
        super().cast_company(count, head, eye, cam, lens)
        if self.motion is None:
            return
        p = self.tiles
        p["head"].write(head.T.tobytes())
        p["camera"].write(cam.T.tobytes())
        p["lens"] = lens
        p["eye"].value = tuple(eye)
        p["locks"].value = tuple(self.motion[:3])
        p["impacts"].write(self.motion[3:].tobytes())
        for i, key in enumerate(["score", "kit", "club", "solo", "band"]):
            if key in p:
                p[key].value = tuple(self.state[4 * i : 4 * i + 4])
        p["cue"].value = self.metal["cue"].value
        self.glints.render(instances=COUNT)

    def draw(self, k, record):
        state, shatter = record
        self.state = state[0]
        self.motion = shatter if START <= k < EXIT or k >= RETURN else None
        if k in (START, BLACK, EXIT, RETURN):
            self.last = -2
        return super().draw(k, state)


if __name__ == "__main__":
    render(options(__doc__, 112), 6, act, Splinter)
