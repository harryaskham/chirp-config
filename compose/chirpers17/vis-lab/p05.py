#!/usr/bin/env python3
"""Gravity Knife. One clear crystal, cut along a new plane by each heavy stroke, in a place with no down."""

import numpy as np
from lab import RATE, STEP, ease, look_at, put, shoot

# bar, azimuth, elevation, distance, fov, aperture, drift, aim offset
SHOTS = [
    (0, 90, 4, 4.4, 27, 0.02, 10, (0, 0, 0)),
    (4, 60, 16, 3.4, 30, 0.02, 16, (0, 0.1, 0)),
    (8, 118, -8, 2.4, 32, 0.03, -14, (0.2, 0, 0)),
    (12, 84, 26, 3.8, 28, 0.02, 20, (0, 0, 0)),
    (16, 100, 6, 2.0, 34, 0.035, 12, (-0.2, 0.2, 0)),
    (20, 72, -14, 3.6, 30, 0.02, -22, (0, 0, 0)),
    (24, 95, 2, 5.0, 26, 0.02, 8, (0, 0, 0)),
    (30, 64, 20, 2.6, 34, 0.03, 26, (0, 0, 0)),
    (36, 112, -4, 3.6, 32, 0.02, -18, (0, 0, 0)),
    (40, 90, 10, 1.7, 38, 0.04, 14, (0.3, -0.1, 0)),
    (44, 78, 34, 4.4, 28, 0.02, 24, (0, 0, 0)),
    (48, 104, 0, 3.0, 32, 0.03, -16, (0, 0, 0)),
    (56, 90, 0, 6.4, 24, 0.01, 3, (0, 0, 0)),
    (60, 86, 3, 1.5, 34, 0.05, 6, (0.1, 0, 0)),
    (64, 90, 8, 5.2, 28, 0.02, 12, (0, 0, 0)),
    (68, 120, -16, 3.4, 34, 0.02, -24, (0, 0, 0)),
    (72, 66, 14, 2.4, 36, 0.03, 20, (0, 0, 0)),
    (76, 90, 2, 4.0, 30, 0.02, 10, (0, 0, 0)),
    (80, 90, 0, 3.2, 28, 0.02, 0, (0, 0, 0)),
]


SEEN = {}  # the bodies only change when a cut lands


def rotate(q, v):
    return v + 2 * np.cross(q[:3], np.cross(q[:3], v) + q[3] * v)


def spin(axis, angle):
    return np.append(axis * np.sin(angle / 2), np.cos(angle / 2))


def corners(planes):
    key = planes.tobytes()
    if key not in SEEN:
        SEEN[key] = _corners(planes)
    return SEEN[key]


def _corners(planes):
    n, d = planes[:, :3], planes[:, 3]
    m = len(n)
    i, j, k = np.array(
        [(a, b, c) for a in range(m) for b in range(a) for c in range(b)]
    ).T
    A = np.stack([n[i], n[j], n[k]], 1)
    det = np.linalg.det(A)
    ok = np.abs(det) > 1e-6
    p = np.linalg.solve(A[ok], np.stack([d[i], d[j], d[k]], 1)[ok][..., None])[..., 0]
    return p[(p @ n.T <= d + 1e-6).all(1)]


def crystal():
    """An elongated twelve-sided gem: prism, crown and pavilion."""
    out = []
    for i in range(6):
        a = i * np.pi / 3 + 0.2
        out.append((np.cos(a), 0, np.sin(a), 0.74))
        for s, y, d in ((1, 0.72, 0.98), (-1, 0.62, 0.92)):
            v = np.array([np.cos(a + 0.5236), s * y * 1.6, np.sin(a + 0.5236)])
            out.append((*(v / np.linalg.norm(v)), d))
    out += [(0, 1, 0, 1.12), (0, -1, 0, 1.18)]
    return np.array(out)


class Knife:
    MOST = 26

    def __init__(self, stage, song, spp):
        self.s, self.song, self.spp = stage, song, spp
        self.march = stage.compute("shard.glsl")
        self.acc = stage.hdr(stage.w, stage.h, kind="f4")
        self.spare = stage.hdr(stage.w, stage.h, kind="f4")
        self.sig = stage.hdr(stage.w, stage.h, kind="u4")
        self.guide = stage.compute("shard.glsl", GUIDE=1)
        self.even = stage.compute("facet_clean.glsl")
        t = self.t = np.arange(song.frames) * STEP
        self.bar = t / song.bar
        boot, snare = song.hits("boot"), song.hits("crack")
        self.boot, self.snare = song.pulse(boot, t, 0.12), song.pulse(snare, t, 0.08)
        self.edge = song.pulse(song.hits("edge"), t, 0.10)
        self.level = song.level(80, 5000, t, 0.4)
        self.push = song.drive(boot, t, 0.09)
        # Acts: whole, cut, reassembled, cut again. (start bar, number of cuts, first cut bar, last cut bar)
        acts = [
            (0, 4, 7, 16),
            (16, 8, 16, 36),
            (36, 12, 36, 56),
            (56, 1, 58, 64),
            (64, 14, 64, 84),
        ]
        self.acts = []
        rng = np.random.default_rng(104)
        strokes = snare[snare[:, 3] >= np.percentile(snare[:, 3], 40)][:, 0]
        for a, (start, n, lo, hi) in enumerate(acts):
            own = strokes[
                (strokes >= song.at(lo) - 200) & (strokes < song.at(hi) - RATE)
            ]
            if len(own) == 0:
                own = boot[(boot[:, 0] >= song.at(lo) - 200)][:1, 0]
            pick = (
                own[np.linspace(0, len(own) - 1, min(n, len(own))).round().astype(int)]
                if n > 1
                else own[:1]
            )
            pick = np.unique(pick)
            pieces = [dict(planes=crystal(), chain=[])]
            for when in pick:
                pieces.sort(key=lambda p: -np.ptp(corners(p["planes"]), 0).prod())
                p = pieces.pop(0)
                v = corners(p["planes"])
                c = v.mean(0)
                span = np.ptp(v, 0)
                nrm = rng.normal(size=3) * 0.55 + np.eye(3)[span.argmax()]
                nrm /= np.linalg.norm(nrm)
                if a == 3:
                    nrm = np.array([0.0, 1.0, 0.0])
                off = c @ nrm + rng.uniform(-0.10, 0.10)
                slip = np.cross(nrm, rng.normal(size=3))
                slip /= np.linalg.norm(slip)
                for sign in (1, -1):
                    pieces.append(
                        dict(
                            planes=np.vstack(
                                [p["planes"], [*(-sign * nrm), -sign * off]]
                            ),
                            chain=p["chain"]
                            + [
                                (
                                    when,
                                    sign,
                                    nrm,
                                    slip,
                                    rng.uniform(0.5, 1.0),
                                    rng.normal(size=3),
                                )
                            ],
                        )
                    )
            self.acts.append((song.at(start), pick, pieces, a))
        self.pieces = stage.ctx.buffer(reserve=64 * self.MOST)
        self.planes = stage.ctx.buffer(reserve=16 * 64 * self.MOST)
        self.calm = ease(55.9, 56, self.bar) * (1 - ease(63.9, 64, self.bar))

    def pose(self, k):
        now = self.t[k] + STEP * 0.3
        start, pick, pieces, a = [x for x in self.acts if x[0] <= now + 1][-1]
        stop = next((x[0] for x in self.acts if x[0] > now + 1), self.song.samples)
        left = (stop - now) / RATE
        # Before the next act the film runs back: every piece returns to its seat.
        back = (
            1 - float(ease(0, 1.1, left))
            if a < 4
            else float(ease(0, 1, 1 - left / 2.2))
            if left < 2.2
            else 0
        )
        kick = self.push[k]
        whole = spin(
            np.array([0.21, 0.96, 0.17]) / 1.0,
            0.10 * self.bar[k] * (1 - 0.8 * self.calm[k]) + 0.018 * kick,
        )
        whole /= np.linalg.norm(whole)
        table, planes = [], []
        for p in pieces:
            live = [c for c in p["chain"] if c[0] <= now]
            seen = tuple(id(c[2]) + c[1] for c in live)
            table.append((seen, p, live))
        out, done = [], set()
        for seen, p, live in table:
            if seen in done:
                continue  # not cut apart yet: its siblings share one body
            done.add(seen)
            body = p["planes"][: 20 + len(live)]
            v = corners(body)
            c = v.mean(0)
            move, turn, heat = np.zeros(3), np.array([0, 0, 0, 1.0]), 0.0
            for when, sign, nrm, slip, amount, axis in live:
                age = (now - when) / RATE
                # A snap, then drift: high-speed film of a thing that has no weight.
                go = (
                    (0.055 * (1 - np.exp(-age / 0.05)) + 0.052 * np.log1p(age * 1.6))
                    * amount
                    * (1 - back)
                )
                move += (
                    sign * nrm * go * (1 + 0.5 * self.level[k])
                    + sign * slip * go * 0.85
                )
                angle = sign * 0.13 * np.log1p(age * 0.9) * amount * (1 - back)
                q = spin(axis / np.linalg.norm(axis), angle)
                turn = np.array(
                    [
                        *(
                            q[3] * turn[:3]
                            + turn[3] * q[:3]
                            + np.cross(q[:3], turn[:3])
                        ),
                        q[3] * turn[3] - q[:3] @ turn[:3],
                    ]
                )
                heat = max(heat, np.exp(-age / 0.22))
            # p' = W( turn(p-c) + c + move )
            q = np.array(
                [
                    *(
                        whole[3] * turn[:3]
                        + turn[3] * whole[:3]
                        + np.cross(whole[:3], turn[:3])
                    ),
                    whole[3] * turn[3] - whole[:3] @ turn[:3],
                ]
            )
            centre = rotate(whole, c + move)
            pos = centre - rotate(q, c)
            r = np.linalg.norm(v - c, axis=1).max()
            out.append((pos, heat, q, centre, r, len(planes), len(body)))
            planes.extend(body)
        n = min(len(out), self.MOST)
        data = np.zeros((n, 16), "f4")
        for i, (pos, heat, q, centre, r, first, count) in enumerate(out[:n]):
            data[i, :4], data[i, 4:8], data[i, 8:12] = [*pos, heat], q, [*centre, r]
            data[i, 12:16] = np.array([first, count, 0, 0], "i4").view("f4")
        return data, np.array(planes, "f4"), n

    def draw(self, k):
        s, bar = self.s, self.bar[k]
        data, planes, n = self.pose(k)
        self.pieces.write(data.tobytes())
        self.planes.write(planes.tobytes())
        self.pieces.bind_to_storage_buffer(1)
        self.planes.bind_to_storage_buffer(2)
        i = max(j for j, x in enumerate(SHOTS) if x[0] <= bar)
        start, az, el, dist, fov, ap, drift, aim = SHOTS[i]
        end = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else self.song.bars
        u = (bar - start) / (end - start)
        a, e = np.radians(az + drift * (u - 0.5)), np.radians(el)
        aim = np.array(aim, float)
        eye = aim + dist * (1 - 0.08 * u) * np.array(
            [np.cos(a) * np.cos(e), np.sin(e), np.sin(a) * np.cos(e)]
        )
        calm = self.calm[k]
        # The paper turns with the arrangement: white, blood orange, ink, back to white.
        dark = float(
            ease(23.9, 24, bar) * (1 - ease(35.9, 36, bar))
            + ease(63.9, 64, bar) * (1 - ease(75.9, 76, bar))
        )
        paper = (
            np.array([1.75, 1.72, 1.66]) * (1 - dark)
            + np.array([0.035, 0.05, 0.10]) * dark
        )
        paper2 = (
            np.array([0.85, 0.92, 1.02]) * (1 - dark)
            + np.array([0.004, 0.006, 0.014]) * dark
        )
        paper, paper2 = paper * (1 - 0.35 * calm), paper2 * (1 - 0.75 * calm)
        self.acc.bind_to_image(0, True, True)
        th = 0.7 * bar
        scene = dict(
            frame=k,
            spp=self.spp,
            pieces=n,
            eye=tuple(eye),
            cam=look_at(eye, aim, 0.07 * np.sin(i * 2.1)),
            lens=1 / np.tan(np.radians(fov / 2)),
            focus=dist - 0.45,
            aperture=ap,
            cauchy=0.0125,
            tintAmount=0.32,
            glass=(0.42, 0.10, 0.16),
            sun=(-0.52, 0.45, 0.72),
            paper=tuple(paper),
            paper2=tuple(paper2),
            wall=-3.6,
            dusk=dark,
            edgeInk=(1.0, 0.16, 0.03),
            flash=float(self.snare[k]),
            bead=(1.45 * np.cos(th), 0.35 * np.sin(th * 0.7), 1.45 * np.sin(th), 0.055),
        )
        put(self.march, **scene)
        for j in range(self.spp):
            put(self.march, sample_=j)
            s.run(self.march, s.w, s.h)
            s.pace(j)
        # Noise is evened out only between pixels whose light crosses the same faces.
        put(self.guide, **scene)
        self.sig.bind_to_image(1, True, True)
        s.run(self.guide, s.w, s.h)
        for stride in (1, 2, 3, 1):
            self.acc.bind_to_image(0, True, False)
            self.spare.bind_to_image(2, False, True)
            put(self.even, stride=stride, keep=1.2)
            s.run(self.even, s.w, s.h)
            self.acc, self.spare = self.spare, self.acc
        gate = float(ease(0, 0.03, bar) * (1 - ease(83.5, 83.97, bar)))
        return s.finish(
            k,
            self.acc,
            gate=gate,
            clean=0.07,
            lone=1.0,
            exposure=0.95 + 0.25 * dark,
            contrast=1.18,
            saturation=1.2,
            glow=0.05,
            vignette=0.45,
        )


if __name__ == "__main__":
    shoot(5, Knife, __doc__)
