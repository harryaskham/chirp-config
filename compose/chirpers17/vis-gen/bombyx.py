"""A four-winged specimen built in millimetres / 32. No external textures."""

from math import cos, pi, sin, sqrt

import numpy as np
from PIL import Image, ImageDraw, ImageFilter


def lace(w=2048, h=1536):
    """Wing coordinates: costa to trailing edge down the plate, root at left.

    Discal cell, forking ribs, cross-veins, a capillary net and a sparse
    array of sensory hairs. The hindwing shares the engraving, not the outline.
    """
    rng = np.random.default_rng(215639)
    films = [Image.new("L", (w, h)) for _ in range(4)]
    pens = [ImageDraw.Draw(f) for f in films]

    def line(p, ch, d, alpha=255):
        xy = [(float(x * w), float(y * h)) for x, y in p]
        pens[ch].line(xy, alpha, max(1, round(d * w / 2048)), joint="curve")

    def cubic(a, b, c, d, t):
        s = 1 - t
        return tuple(
            s**3 * u + 3 * t * s * s * v + 3 * s * t * t * w + t**3 * x
            for u, v, w, x in zip(a, b, c, d, strict=True)
        )

    def branch(p, width):
        line(p, 0, width + 6, 103)
        line(p, 0, width)
        line(p, 1, max(1, width // 4))

    for i in range(64):
        u = (i + 0.5) / 64
        p = [
            (u + 0.003 * cos(i * 0.32 + v * 71) + 0.001 * sin(133 * v), v)
            for v in np.linspace(0, 1, 361)
        ]
        line(p, 2, 1, 122)
    for v in [0.008, 0.019, 0.975, 0.995]:
        branch([(0, v), (0.99, v)], 7)
    for u in [0.945, 0.971, 0.99]:
        branch([(u, 0), (u, 1)], 3)
    # A broad cell closed at half span. Three forks on each primary vein.
    for side in [-1, 1]:
        path = [
            cubic(
                (0, 0.39),
                (0.11, 0.36 + side * 0.11),
                (0.49, 0.43 + side * 0.28),
                (0.56, 0.392),
                t,
            )
            for t in np.linspace(0, 1, 123)
        ]
        branch(path, 13)
    for j in range(15):
        v = (j + 0.46) / 15
        u0 = [
            0.05,
            0.19,
            0.34,
            0.47,
            0.54,
            0.52,
            0.482,
            0.39,
            0.26,
            0.19,
            0.11,
            0.085,
            0.04,
            0.022,
            0.008,
        ][j]
        fr = (u0, 0.39 + (0.2 if j > 5 else -0.2) * sin(pi * u0 / 0.56))
        p = [
            cubic(
                fr,
                (u0 + 0.203, v + 0.099 * (0.47 - v)),
                (0.81, v + 0.049 * sin(j * 0.8)),
                (1, v),
                t,
            )
            for t in np.linspace(0, 1, 141)
        ]
        branch(p, 8)
        for q in [58, 87, 108]:
            side = -1 if q == 87 else 1
            u, b = p[q]
            end = (1, v + 0.025 * side)
            branch(
                [
                    cubic(
                        (u, b), (u + 0.086, b + 0.009 * side), (0.965, end[1]), end, t
                    )
                    for t in np.linspace(0, 1, 47)
                ],
                3,
            )
        for q in range(8, 139, 4):
            u, b = p[q]
            for side in [-1, 1]:
                vec = rng.uniform(0.011, 0.061)
                tail = b + side * rng.uniform(0.008, 0.037)
                line(
                    [(u, b), (u + 0.53 * vec, tail), (u + vec, tail + 0.014 * sin(q))],
                    2,
                    1.3,
                    int(rng.integers(100, 255)),
                )
    for i in range(3900):
        x, y = rng.random(2)
        r = rng.uniform(0.0007, 0.0031)
        pens[3].ellipse(
            ((x - r) * w, (y - r) * h, (x + r) * w, (y + r) * h),
            int(rng.integers(54, 255)),
        )
    films[0] = films[0].filter(ImageFilter.GaussianBlur(w / 1700))
    return Image.merge("RGBA", films)


def wings(nx=126, ny=176):
    """Four independent, cambered sails with scalloping and two swallow tails."""
    rows = []
    indices = []
    v, u = np.mgrid[0 : 1 : complex(ny + 1), 0 : 1 : complex(nx + 1)]
    for hind in [0, 1]:
        if not hind:
            ex = (
                1.619
                - 0.955 * v**1.38
                + 0.035 * np.sin(18 * pi * v)
                - 0.089 * np.exp(-(((v - 0.035) / 0.034) ** 2))
            )
            ey = 0.963 - 1.224 * v**0.79 + 0.025 * np.cos(18 * pi * v)
            x = 0.054 + u * ex + 0.079 * np.sin(u * pi) * np.cos(v * pi)
            y = (
                0.195
                - 0.237 * v
                + u * (ey - 0.195 + 0.237 * v)
                + 0.116 * np.sin(pi * u) * (1 - v)
            )
        else:
            tail = np.exp(-(((v - 0.72) / 0.077) ** 2))
            ex = 1.179 - 0.977 * v**1.27 + 0.028 * np.sin(16 * pi * v) + 0.073 * tail
            ey = (
                0.094
                - 0.849 * np.sin(v * pi * 0.64)
                - 0.481 * tail
                + 0.029 * np.cos(16 * pi * v)
            )
            x = 0.059 + u * ex - 0.18 * tail * u**9
            y = (
                0.093
                - 0.221 * v
                + u * (ey - 0.093 + 0.221 * v)
                - 0.085 * np.sin(u * pi)
            )
        z = (
            0.047 * np.sin(pi * u)
            + 0.032 * np.sin(4 * v - 1.2) * u
            + 0.007 * np.sin(30 * pi * v) * u**1.64
            - 0.084 * hind
        )
        idx = np.arange(u.size).reshape(u.shape)[:-1, :-1].reshape(-1, 1)
        for side in [-1, 1]:
            indices.append(
                idx + len(rows) * u.size + np.array([0, 1, nx + 1, 1, nx + 2, nx + 1])
            )
            rows.append(
                np.stack(
                    [side * x, y, z, u, v, 0 * u + side, 0 * u + hind], axis=-1
                ).reshape(-1, 7)
            )
    return np.vstack(rows).astype("f4"), np.vstack(indices).astype("u4").ravel()


def specimen():
    """Translucent shells, articulated struts and olfactory combs.

    Vertex fields: position, normal, longitudinal station, material and
    a per-part sensitivity. Rings are parallel transported on curved runs.
    """
    rng = np.random.default_rng(29156)
    parts = []
    indices = []
    count = 0

    def tube(points, radius, material, sense=0, sides=6):
        nonlocal count
        p = np.asarray(points, float)
        n = len(p)
        tang = np.gradient(p, axis=0)
        tang /= np.linalg.norm(tang, axis=1)[:, None]
        a = np.eye(3)[np.argmin(abs(tang[0]))]
        basis = []
        for t in tang:
            a = a - t * np.dot(a, t)
            a /= max(1e-8, np.linalg.norm(a))
            basis.append(a)
        b = np.cross(tang, basis)
        theta = np.arange(sides) * 2 * pi / sides
        normal = (
            np.asarray(basis)[:, None] * np.cos(theta)[None, :, None]
            + b[:, None] * np.sin(theta)[None, :, None]
        )
        r = np.broadcast_to(radius, (n,))
        pts = p[:, None, :] + normal * r[:, None, None]
        slope = np.gradient(r) / np.linalg.norm(np.gradient(p, axis=0), axis=1)
        normal -= tang[:, None, :] * slope[:, None, None]
        normal /= np.linalg.norm(normal, axis=-1, keepdims=True)
        tags = np.broadcast_to(
            np.stack(
                [np.linspace(0, 1, n), np.full(n, material), np.full(n, sense)], axis=1
            )[:, None, :],
            pts.shape,
        )
        parts.append(np.concatenate([pts, normal, tags], axis=2).reshape(-1, 9))
        i = np.arange((n - 1) * sides)
        j = i + 1 - (i % sides == sides - 1) * sides
        indices.append(
            np.stack([i, j, i + sides, i + sides, j, j + sides], axis=1) + count
        )
        count += n * sides

    def ball(x, y, z, w, h, m, sense=0):
        a = np.linspace(-pi / 2 + 0.0001, pi / 2 - 0.0001, 19)
        tube([(x, y + h * sin(q), z) for q in a], w * np.cos(a), m, sense, 24)

    def arc(p, r, m, s=0):
        a, b, c = np.array(p)
        tube(
            [
                (1 - t) ** 2 * a + 2 * (1 - t) * t * b + t * t * c
                for t in np.linspace(0, 1, 15)
            ],
            np.linspace(r, 0.3 * r, 15),
            m,
            s,
        )

    ball(0, 0.106, 0.03, 0.146, 0.254, 1)
    ball(0, 0.351, 0.04, 0.111, 0.115, 1)
    for j in range(10):
        y = -0.107 - 0.072 * j
        w = 0.088 + 0.013 * sin(0.54 * j) - 0.043 * (j / 9) ** 4
        ball(0, y, 0.01, w, 0.069, 2, j / 9)
        tube([(0, y - 0.041, 0.017), (0, y + 0.034, 0.017)], [0.014, 0.018], 4, j / 9)
    for s in [-1, 1]:
        ball(0.091 * s, 0.361, 0.077, 0.062, 0.075, 3, s)
        arc(
            [(0, -0.78, 0.034), (0.113 * s, 0.163, 0.25), (0.049 * s, 0.436, 0.079)],
            0.009,
            4,
            s,
        )
        # Ribs bridge the two tracheae. A separate pair of ganglia at every turn.
        for j in range(21):
            y = -0.711 + 0.046 * j
            arc(
                [
                    (0, y, 0.051),
                    (0.145 * s, y - 0.063, 0.049),
                    (0.025 * s, y + 0.031, -0.035),
                ],
                0.006,
                4,
                s,
            )
        for j in range(3):
            a = np.array([0.077 * s, 0.23 - 0.144 * j, 0.067])
            b = np.array([(0.26 + 0.067 * j) * s, 0.446 - 0.38 * j, 0.181])
            c = np.array([(0.46 - 0.058 * j) * s, 0.494 - 0.522 * j, -0.018])
            d = c + np.array([0.08 * s, -0.063, 0.04])
            tube([a, b, c, d], [0.022, 0.013, 0.008, 0.002], 5, s, 9)
            ball(*b, 0.018, 0.024, 5, s)
            for i in range(6):
                e = b + (c - b) * (i / 7)
                tube([e, e + [0.023 * s, -0.044, 0.013]], [0.004, 0.001], 5, s, 4)

        # Doubly pectinate antennae with swept, individually tapering rami.
        def feel(t, s=s):
            return np.array(
                [
                    s * (0.044 + 0.51 * t - 0.049 * sin(6 * t)),
                    0.416 + 0.61 * t + 0.068 * sin(3.92 * t),
                    0.082 + 0.112 * sin(pi * t),
                ]
            )

        tube(
            [feel(t) for t in np.linspace(0, 1, 46)],
            np.linspace(0.011, 0.002, 46),
            6,
            s,
        )
        for t in np.linspace(0.084, 0.984, 54):
            p = feel(t)
            length = 0.097 * sin(pi * t) ** 0.67
            for side in [-1, 1]:
                q = p + length * np.array([side * s, -side, 0.08])
                q[1] += 0.037
                tube(
                    [p, (p + q) * 0.5 + [0, 0.012, 0.013], q],
                    [0.004, 0.0027, 0.0007],
                    6,
                    s,
                    4,
                )
    t = np.linspace(0, 3.82 * pi, 81)
    r = np.linspace(0.099, 0.004, len(t))
    tube(
        np.stack([r * np.cos(t), 0.489 + r * np.sin(t), 0.08 + 0.012 * t], axis=1),
        np.linspace(0.009, 0.002, len(t)),
        4,
    )
    # Dense guard hairs are tapered silk, not noise in screen space.
    for _ in range(2100):
        u, a = rng.uniform(-0.95, 0.95), rng.uniform(0, 2 * pi)
        d = np.array([cos(a), 0, sin(a)]) * sqrt(1 - u * u)
        p = np.array([0, 0.109 + 0.251 * u, 0.03]) + 0.14 * d
        q = (
            p
            + d * rng.uniform(0.011, 0.069)
            + [0.011 * sin(a * 7), -rng.uniform(0.013, 0.098), 0.004]
        )
        tube([p, q], [rng.uniform(0.0012, 0.0036), 0.0002], 7, 0, 3)
    return np.vstack(parts).astype("f4"), np.vstack(indices).astype("u4").ravel()
