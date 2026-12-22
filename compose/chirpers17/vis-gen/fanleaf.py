"""Pleated and pinned. A folded leaf, its inlaid ribs and a flight of cutouts."""

from math import pi

import numpy as np
from fold import Paper


def mesh():
    vertices = []
    indices = []
    offset = 0

    def strip(x, y, z, s, t, pen):
        nonlocal offset
        x, y, z, s, t, _ = np.broadcast_arrays(x, y, z, s, t, pen)
        nr, nc = x.shape
        grid = np.arange(nr * nc, dtype="u4").reshape(nr, nc)
        a = grid[:-1, :-1].ravel() + offset
        indices.append(
            np.stack([a, a + 1, a + nc, a + nc, a + 1, a + 1 + nc], axis=1).reshape(-1)
        )
        vertices.append(
            np.stack((x, y, z, s, t, np.full_like(x, pen)), axis=-1).reshape(-1, 6)
        )
        offset += nr * nc

    def drape(s, u, layer=0):
        # A cut away from the grain. The pleats widen from the throat outwards.
        a = s * 0.289
        ridge = np.abs(np.mod((s + 1) * 6, 2) - 1)
        lip = 1.36 - 0.132 * s * s - 0.024 * ridge + 0.091 * np.cos(pi * s * 0.5) ** 18
        r = 0.326 + (lip - 0.326) * u
        z = 0.056 * r * (ridge - 0.5) + 0.036 * np.sin(3.1 * u) + 0.015 * s * s + layer
        return r * np.sin(a), r * np.cos(a), z

    s = np.linspace(-1, 1, 97)[None, :]
    u = np.linspace(0, 1, 41)[:, None]
    strip(*drape(s, u), s, u, 0)
    # Rolled foil along both edges, a double hem following the scalloped cut.
    v = np.linspace(0, pi, 9)[:, None]
    for a in (0.034, 0.906, 0.973):
        width = 0.013 if a == 0.973 else 0.004
        t = a + width * np.cos(v)
        strip(*drape(s, t, 0.004 + 0.009 * np.sin(v)), s, t, 1)
    for j in range(7):
        a = (j - 3) / 3
        radius = 0.012 if j in (0, 3, 6) else 0.0051
        angle = np.linspace(0, 2 * pi, 11)[None, :]
        t = np.linspace(0, 1, 52)[:, None]
        x, y, z = drape(a, t)
        r = radius * (1.1 - 0.73 * t)
        strip(
            x + r * np.cos(angle),
            y,
            z + 0.005 + r * np.sin(angle),
            a,
            t,
            1 if j == 3 else 2,
        )
    # Steel tang with a thick bevel and a shallow cutting face under the fold.
    t = np.linspace(-0.15, 0.93, 72)[:, None]
    w = np.array([-1, -0.88, -0.16, 0.03, 0.83, 1])[None, :]
    r = (0.073 - 0.042 * t) * (1 - np.clip((t - 0.67) / 0.26, 0, 1) ** 2)
    z = np.array([-0.016, 0.011, 0.023, 0.018, 0.011, -0.016])[None, :]
    strip(w * r, t, z - 0.026 + 0.024 * t, w, t, 3)
    # Pierced metal rivets on the tang, concentric milled rings at its pivot.
    phi = np.linspace(0, 2 * pi, 97)[None, :]
    for y, r, height, pen in [
        (0, 0.126, 0.154, 4),
        (0, 0.079, 0.177, 5),
        (0, 0.043, 0.188, 4),
        (0.236, 0.027, 0.022, 1),
    ]:
        z = np.array([-0.019, -0.017, -0.001, 0.008, 0.012, 0.012])[:, None]
        radius = np.array([1, 1.08, 1.08, 0.95, 0.86, 0.0005])[:, None] * r
        strip(
            radius * np.cos(phi),
            y + radius * np.sin(phi),
            height + z,
            radius / r,
            phi,
            pen,
        )
    # Three curling splinters of red paper. The spine remains fastened to the hinge.
    u = np.linspace(0, 1, 69)[:, None]
    for j in range(3):
        s = np.array([-1.0, 0.0, 1.0])[None, :]
        strip(0.009 * (1 - u * 0.7) * s, 0.71 + 0.74 * u, 0.071, s, u, 6 + j)
    # Use the same folds as Sky. Add a small paper automaton to each eye.
    bird = Paper().build()
    vertices.append(
        np.column_stack([bird[:, :3], bird[:, 7], bird[:, 0], bird[:, 6] + 9])
    )
    indices.append(np.arange(offset, offset + len(bird), dtype="u4"))
    return np.concatenate(vertices).astype("f4"), np.concatenate(indices)
