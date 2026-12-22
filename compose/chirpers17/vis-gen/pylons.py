"""The Last Machine: an inverted power station, two counterweights and a causeway.
One chamfered casting. All scales below are metres. +Y up, Z towards camera.
"""

from math import pi

import numpy as np


def casting():
    # One cube with face planes inset along two axes. Separate edge and corner normals.
    vertices = []
    indices = []

    def poly(points, normal):
        i = len(vertices)
        for p in points:
            vertices.append([*p, *normal])
        for j in range(1, len(points) - 1):
            indices.extend((i, i + j, i + j + 1))

    def xyz(i, a, b, c):
        return np.roll([a, b, c], i)

    for i in range(3):
        for s in (-1, 1):
            poly(
                [xyz(i, 2 * s, b, c) for b, c in [(-1, -1), (1, -1), (1, 1), (-1, 1)]],
                xyz(i, s, 0, 0),
            )
            for t in (-1, 1):
                poly(
                    [
                        xyz(i, 2 * s, t, -1),
                        xyz(i, 2 * s, t, 1),
                        xyz(i, s, 2 * t, 1),
                        xyz(i, s, 2 * t, -1),
                    ],
                    xyz(i, s, t, 0),
                )
    for x in (-1, 1):
        for y in (-1, 1):
            for z in (-1, 1):
                poly([(2 * x, y, z), (x, 2 * y, z), (x, y, 2 * z)], (x, y, z))
    return np.array(vertices, "f4"), np.array(indices, "u2")


def blocks(x, y, z, w, h, d, roll=0.0, yaw=0.0, kind=0.0, power=0.0, id=0.0, tilt=0.0):
    """Broadcast arrays, preserve part IDs across shots. Width, height and depth are full extents."""
    return np.column_stack(
        [
            a.ravel()
            for a in np.broadcast_arrays(
                x, y, z, w, h, d, roll, yaw, tilt, kind, power, id
            )
        ]
    )


def ease(lo, hi, t):
    u = np.clip((t - lo) / (hi - lo), 0, 1)
    return u * u * (3 - 2 * u)


def walker(t, j, decouple):
    height = 1.52 - 0.31 * j
    stride = np.sin(t * 8.0 + j * 1.34)
    z = 3.0 - t * 0.108 - j * 1.97
    turn = np.pi * j * decouple
    x = (-0.43 if j else 0.37) + 0.033 * stride - 1.03 * np.sin(turn)
    floor = 0.033 - 0.274 * j * decouple
    # Widen towards the hem. Curl the tips out on the front of each step.
    y = np.linspace(0.28, 0.79, 22)
    hem = np.clip(0.57 - y, 0.0, 1.0)
    coat = blocks(
        0.014 * np.cos(y * 18.0 + t * 8.0),
        y,
        hem * 0.26,
        0.274 + hem * 0.472 + 0.077 * np.exp(-(((y - 0.747) / 0.053) ** 2)),
        0.042,
        0.197 + hem * 0.36,
        kind=5,
    )
    parts = [
        coat,
        blocks(0.0, 0.823, 0.0, 0.109, 0.121, 0.121, kind=5),
        blocks(0.0, 0.93, 0.0, 0.314, 0.014, 0.302, kind=5),
    ]
    for i in range(8):
        width = 0.163 + 0.041 * np.sin(i * 0.47)
        parts.append(
            blocks(
                0.007 * i - 0.027,
                0.851 + 0.019 * i,
                0.0,
                width,
                0.029,
                width * 1.08,
                kind=5,
            )
        )
    parts.append(blocks(0.0, 0.984, 0.0, 0.183, 0.037, 0.196, kind=5))
    for side in (-1, 1):
        parts.extend(
            [
                blocks(
                    0.171 * side,
                    0.714,
                    -0.026 * stride * side,
                    0.084,
                    0.138,
                    0.111,
                    roll=0.251 * side,
                    tilt=0.32 * stride * side,
                    kind=5,
                ),
                blocks(
                    0.204 * side,
                    0.582,
                    -0.075 * stride * side,
                    0.076,
                    0.176,
                    0.097,
                    tilt=0.36 * stride * side,
                    kind=5,
                ),
                blocks(
                    0.211 * side,
                    0.479,
                    -0.114 * stride * side,
                    0.062,
                    0.073,
                    0.067,
                    kind=5,
                ),
                blocks(
                    0.074 * side,
                    0.223,
                    0.053 * stride * side,
                    0.086,
                    0.21,
                    0.096,
                    tilt=0.36 * stride * side,
                    kind=5,
                ),
                blocks(
                    0.081 * side,
                    0.093,
                    0.123 * stride * side,
                    0.057,
                    0.18,
                    0.081,
                    tilt=0.37 * stride * side,
                    kind=5,
                ),
                blocks(
                    0.081 * side,
                    0.024,
                    0.157 * stride * side - 0.037,
                    0.071,
                    0.048,
                    0.147,
                    kind=5,
                ),
            ]
        )
    parts.extend(
        [
            blocks(
                0.223,
                0.343,
                -0.132 * stride,
                0.128,
                0.15,
                0.289,
                tilt=0.16 * stride,
                kind=5,
            ),
            blocks(0.223, 0.437, -0.129 * stride, 0.036, 0.079, 0.091, kind=5),
            blocks(
                0.223,
                0.344,
                -0.132 * stride,
                0.13,
                0.011,
                0.291,
                tilt=0.16 * stride,
                kind=2,
            ),
        ]
    )
    model = np.concatenate(parts).astype("f8")
    model[:, [0, 1, 2, 3, 4, 5]] *= height
    model[:, 0:2] = model[:, 0:2] @ np.array(
        [[np.cos(turn), np.sin(turn)], [-np.sin(turn), np.cos(turn)]]
    )
    model[:, :3] += [x, floor, z]
    model[:, 6] += turn
    return model


def filament(row):
    """Three individually bowed strands between glazed bobbins. Roll each link onto its tangent."""
    t = row[0]
    strain, draw, echo, beam, heat, side = row[46:52]
    # Cradles below the bridge. With the road gone the wire is stretched
    # across the full diameter of the iris. Don't drag it into the final count.
    alarm = t >= 124
    z = -11.82 if alarm else -10.65
    h = 1.92 if alarm else (1.85 if t >= 118 else -1.93)
    gap = 5.78 if alarm else 4.67
    centre = h - (1.0 - strain) * 8.2
    u = np.linspace(-1.0, 1.0, 97)
    parts = []
    for j in [-1, 0, 1]:
        span = gap * u
        mode = np.cos(0.5 * pi * u)
        loop = 2.92 * draw - 1.37 if not alarm else 1.47 * draw - 1.4
        bow = loop * mode
        wave = mode * (
            0.47 * echo * np.sin(pi * u * 3.0) + 0.35 * side * np.sin(pi * u * 2.0)
        )
        flex = (0.031 + 0.258 * mode**2) * np.sin(u * 14 + draw * 4 + t * 9.2)
        y = centre + bow + wave + j * flex
        x = (span[:-1] + span[1:]) * 0.5
        power = 0.13 + 0.31 * strain + 0.9 * beam + heat * 0.49
        # Two unequal charges run along the braid; the moving pinch stays
        # local, not a flash across the whole screen.
        node = (x / gap - 0.88 * side - 0.71 * draw + 0.29) * 10
        power = power * (0.6 - 0.14 * abs(j)) + 0.85 * np.exp(-(node**2)) * strain
        dx = np.diff(span)
        dy = np.diff(y)
        r = 0.088 if j == 0 else 0.033
        parts.append(
            blocks(
                x,
                (y[:-1] + y[1:]) * 0.5,
                z + 0.047 * j,
                np.hypot(dx, dy) + 0.008,
                r,
                r,
                np.arctan2(dy, dx),
                kind=6,
                power=power,
                id=j,
            )
        )
    # Glazed collars and back plates. Tilt the jaws open on opposite sides.
    for hand in (-1, 1):
        x = gap * hand
        parts.append(
            blocks(x + 0.61 * hand, centre, z, 1.21, 0.19, 0.24, kind=2, power=0.4)
        )
        j = np.arange(8)
        parts.append(
            blocks(
                x + hand * (0.11 + 0.114 * j),
                centre,
                z,
                0.064,
                0.42 - 0.017 * j,
                0.41 - 0.017 * j,
                kind=3,
                power=0.27 + beam * 0.3,
                id=j,
            )
        )
        for jaw in (-1, 1):
            parts.append(
                blocks(
                    x + 0.47 * hand,
                    centre + jaw * (0.41 + 0.16 * heat),
                    z,
                    0.98,
                    0.13,
                    0.45,
                    roll=jaw * hand * (-0.18 + 0.25 * side),
                    kind=2,
                    power=0.63,
                )
            )
    return parts


class Capital:
    def __init__(self):
        rng = np.random.default_rng(10132)
        # Fifty-four towers per side. Window patterns are per-building, not per frame.
        j = np.arange(108)
        side = np.where(j % 2 == 0, 1.0, -1.0)
        self.site = (
            side * (10.8 + ((j // 2) % 3) * 4.9 + rng.uniform(-0.61, 0.61, len(j))),
            (j // 6) * -4.85 + 11.0,
        )
        self.heights = rng.uniform(3.0, 23.0, len(j))
        self.cables = rng.uniform(-1.0, 1.0, (3, 97))
        self.street = []
        for i in [-1, 1]:
            self.street.extend(
                [
                    blocks(
                        i * 0.913, -0.021, 0.0, 0.053, 0.077, 25.0, kind=4, power=0.61
                    ),
                    blocks(i * 1.06, -0.113, 0.0, 0.163, 0.221, 25.0, kind=2),
                    blocks(
                        i * 1.04, -0.217, 0.0, 0.033, 0.047, 25.0, kind=4, power=0.31
                    ),
                ]
            )
        self.street.append(blocks(0.0, -0.093, 0.0, 2.0, 0.17, 25.0, kind=1))
        j = np.arange(63)
        self.street.append(
            blocks(0.0, 0.011, 12.0 - j * 0.39, 1.9, 0.018, 0.061, kind=2)
        )
        self.street.append(
            blocks(0.0, -0.197, 12.0 - j * 0.39, 1.9, 0.041, 0.054, kind=2)
        )
        for side in [-1, 1]:
            self.street.append(
                blocks(
                    side * 1.042, 0.23, 12.0 - j[::4] * 0.39, 0.037, 0.51, 0.047, kind=2
                )
            )
            self.street.append(
                blocks(side * 1.042, 0.49, 0.0, 0.051, 0.035, 25.0, kind=2)
            )

    def city(self, s):
        (
            t,
            travel,
            heave,
            _shake,
            viceL,
            viceR,
            shoe,
            crack,
            _spring,
            _ram,
            _knife,
            halo,
            relay,
            nerve,
            _ratchet,
            clapper,
            _sub,
            _body,
            _bite,
            _air,
        ) = s[:20]
        # The lower city starts in step, anticipates the load, then becomes the only one carrying it.
        mirror = s[20:28]
        split = ease(39.0, 48.0, t)
        rise = ease(88.0, 104.0, t)
        fall = ease(104.0, 112.0, t)
        allparts = list(self.street) if t < 124.0 else []
        x, z = self.site
        i = np.arange(len(x))
        for side in [1, -1]:
            if side < 0:
                forced, left, right, impact, wall, signal, crown, chime = mirror
            else:
                forced, left, right, impact, wall, signal, crown, chime = (
                    heave,
                    viceL,
                    viceR,
                    shoe,
                    crack,
                    relay,
                    halo,
                    clapper,
                )
            bank = np.where(x > 0, left, right)
            march = np.sin(i * 0.681 + travel * 0.91)
            breach = side * (0.87 + 0.67 * march + bank * 0.481) + 0.32 * forced
            if side == 1:
                breach += rise * 4.5 + fall * (3.1 + 3.7 * march)
            else:
                breach += split * (0.71 * march + signal * 1.7) + fall * 1.61
            height = self.heights
            dist = x + 0.27 * bank * np.sign(x)
            y = breach + side * (height * 0.5)
            allparts.append(
                blocks(
                    dist,
                    y,
                    z,
                    3.42,
                    height,
                    3.54,
                    kind=0,
                    power=0.22 + 0.51 * bank + 0.14 * march,
                    id=i,
                )
            )
            allparts.append(
                blocks(
                    dist,
                    breach + side * 0.21,
                    z,
                    3.81,
                    0.59,
                    3.84,
                    kind=1,
                    power=0.12 + 0.47 * impact,
                    id=i,
                )
            )
            allparts.append(
                blocks(
                    dist - np.sign(x) * 1.74,
                    y,
                    z,
                    0.16,
                    height * 0.89,
                    0.21,
                    kind=4,
                    power=0.34 + 0.41 * impact,
                    id=i,
                )
            )
            allparts.append(
                blocks(
                    dist - np.sign(x) * 2.0,
                    breach + side * 0.26,
                    z,
                    0.77,
                    0.079,
                    3.61,
                    kind=4,
                    power=0.21 + 0.76 * wall,
                    id=i,
                )
            )
            # Twelve ported engines on either side of the centreline, alternating banks.
            j = np.arange(24)
            slab = np.where(j % 2 == 0, 1.0, -1.0)
            depth = 7.5 - (j // 2) * 5.2
            load = np.where(slab > 0, left, right)
            dist = slab * (6.78 + 0.41 * np.sin(travel * 0.51 + j * 0.76) - load * 0.51)
            stroke = np.sin(0.65 * travel - j * 1.15)
            dist += slab * (0.54 + 0.92 * ease(114.0, 124.0, t))
            opening = side * (
                3.6 + 1.37 * stroke - 1.13 * load - 0.83 * impact + 0.26 * forced
            )
            if side == 1:
                opening += rise * 4.91 + fall * (3.8 + 3.6 * stroke)
            else:
                opening += split * (0.61 + 1.07 * signal + 0.69 * stroke)
            allparts.append(
                blocks(
                    dist,
                    side * 11.0,
                    depth,
                    3.63,
                    11.0,
                    3.34,
                    kind=0,
                    power=0.16 + impact * 0.21,
                    id=j + 130,
                )
            )
            allparts.append(
                blocks(
                    dist,
                    opening + side * 4.92,
                    depth,
                    1.34,
                    9.84,
                    1.51,
                    kind=2,
                    power=load,
                    id=j,
                )
            )
            for a in [-1, 1]:
                allparts.append(
                    blocks(
                        dist + a * 0.91,
                        opening + side * 4.51,
                        depth,
                        0.14,
                        8.92,
                        0.171,
                        kind=4,
                        power=0.11 + 0.91 * load,
                        id=j,
                    )
                )
            for k in range(4):
                allparts.append(
                    blocks(
                        dist,
                        opening + side * (0.17 + 0.349 * k),
                        depth,
                        3.1 - 0.27 * k,
                        0.267,
                        2.74 - 0.27 * k,
                        kind=1 if k != 1 else 4,
                        power=0.53 + 0.42 * wall,
                        id=j + k,
                    )
                )
            # Fins, hydraulic return lines and three thrust collars.
            for off in [-1.0, 1.0]:
                for n in range(3):
                    allparts.append(
                        blocks(
                            dist + off * 1.19,
                            opening + side * (1.67 + n * 0.68),
                            depth,
                            0.29,
                            0.21,
                            2.23,
                            kind=2,
                            power=0.36 + load,
                            id=j,
                        )
                    )
                allparts.append(
                    blocks(
                        dist + off * 1.21,
                        opening + side * 4.0,
                        depth,
                        0.09,
                        5.23,
                        0.21,
                        kind=2,
                        id=j,
                    )
                )
                allparts.append(
                    blocks(
                        dist + off * 0.51,
                        opening + side * 3.17,
                        depth + 0.91,
                        0.031,
                        3.4,
                        0.033,
                        kind=4,
                        power=0.19 + crown,
                        id=j,
                    )
                )
            # Fingers almost meet at the horizon. Small errors in phase accumulate as they recede.
            allparts.append(
                blocks(
                    dist - slab * 1.49,
                    opening,
                    depth,
                    4.61,
                    0.36,
                    0.85,
                    kind=2,
                    power=0.37 + signal,
                    id=j,
                )
            )
            allparts.append(
                blocks(
                    dist - slab * 3.46,
                    opening + 0.61 * side,
                    depth,
                    0.47,
                    1.82,
                    1.0,
                    kind=4,
                    power=0.41 + 0.62 * chime,
                    id=j,
                )
            )
            if side < 0 and 79.0 <= t < 88.0:
                # In Signal the lower mechanism sends up its own small city on each syllable.
                j = np.arange(45)
                step = 0.41 * np.sin(j * 1.83 + travel) + 0.52
                h = 0.11 + step * (2.91 * signal + 0.21 * relay + 1.41 * nerve) * split
                allparts.append(
                    blocks(
                        -4.4 + j * 0.2,
                        h * 0.5,
                        -8.0,
                        0.102,
                        h,
                        0.14,
                        kind=4,
                        power=0.23 + signal,
                        id=j,
                    )
                )
        return allparts

    def make(self, state):
        s = state.tolist()
        (
            t,
            drive,
            heave,
            shake,
            left,
            right,
            kick,
            snare,
            spring,
            _ram,
            knife,
            halo,
            _relay,
            _nerve,
            ratchet,
            _clapper,
            _sub,
            _body,
            _bite,
            air,
        ) = s[:20]
        parts = self.city(s)
        if len(s) > 46 and s[46] > 0:
            parts.extend(filament(s))
        # The pinion notes knock a bank of filaments upwards. Pitch chooses
        # the side and the angle; Brass lights their trailing ends.
        age, note, charge, brass = s[42:46]
        if charge > 0:
            j = np.arange(84)
            u = j / 83.0
            strip = (j % 2) * 2.0 - 1.0
            progress = np.maximum(0.0, age - 0.211 * u)
            x = (
                (note - 0.5) * 6.0
                + strip * (0.27 + u * 3.31)
                + progress * strip * (0.6 + 2.3 * note)
            )
            y = (
                1.71
                + 0.13 * np.sin(j * 4.0)
                + u * u * 2.11
                + progress * (7.1 + 6.7 * note)
                + progress * progress * 2.1
            )
            z = -12.2 + np.cos(j * 3.61) * 1.92 + progress * 1.42
            angle = strip * (u * 0.49 + 0.18 + progress * 2.3) + note * 0.17
            h = 0.57 + 0.53 * progress + 0.31 * np.cos(j * 0.61)
            parts.append(
                blocks(x, y, z, 0.067, h, 0.093, angle, kind=2, power=charge, id=j)
            )
            parts.append(
                blocks(
                    x + 0.47 * h * np.sin(angle),
                    y - 0.47 * h * np.cos(angle),
                    z,
                    0.061,
                    0.092,
                    0.09,
                    angle,
                    kind=4,
                    power=charge * 1.81 + 0.37 * brass,
                    id=j,
                )
            )
        decouple = ease(40.0, 47.0, t)
        fall = ease(104.0, 111.0, t)
        slip = ease(112.0, 120.0, t)
        home = ease(120.0, 128.0, t)
        # The crown is also the first wheel. 13 vanes inside 24 shoes; the lower arc gains a tooth.
        for ring, (count, radius, width, thickness) in enumerate(
            [
                (96, 7.92, 0.61, 0.46),
                (24, 6.91, 1.66, 0.91),
                (13, 5.08, 1.47, 2.16),
                (39, 2.66, 0.23, 2.1),
                (52, 1.26, 0.121, 0.44),
            ]
        ):
            ids = np.arange(count)
            serial = ids + ring * 120
            d = drive * (0.198, 0.277, -0.483, 0.511, -0.81)[ring]
            a = ids * 2 * pi / count + d
            lower = ease(0.37, -0.37, np.sin(a))
            clicks = s[40]
            # Four, three, two, one. One ratchet at a time cuts the remaining light.
            a += clicks * 0.062 * (-1.0 if ring % 2 else 1.0)
            radius *= 1.0 - (0.047 if ring == 4 else 0.036) * min(clicks, 10)
            if t >= 128.0 and ring == 4:
                thickness += 0.082 * clicks + 0.69 * ease(9.0, 10.0, clicks)
            a += lower * decouple * (0.162 + 0.18 * s[20]) * (1.0 - home * 0.67)
            gravity = (1.0 - lower) * fall * (1.0 - slip) * (1.0 + 0.2 * charge)
            radius = (
                radius
                + 0.071 * heave
                + (1.11 if ring == 2 else 0.13) * kick
                + 0.31 * halo
                + gravity * 2.6
            )
            x = radius * np.cos(a)
            y = (
                radius * np.sin(a)
                + 0.33 * heave
                + gravity * (1.3 + np.sin(ids * 3.1 + t * 4.7)) * 3.11
            )
            z = (
                -18.0
                + ring * 0.81
                + np.cos(5.0 * a + t * 0.71) * (0.47 + 1.83 * spring)
                + 0.18 * shake
            )
            roll = (
                a
                - pi * 0.5
                + (0.0, 0.0, 0.184, -0.43, 0.0)[ring]
                + 0.71 * gravity * np.sin(serial * 8.0)
            )
            tilt = gravity * serial * 0.13 + 0.11 * shake + 0.19 * knife
            power = (
                0.2
                + 0.26 * np.sin(a * 5.0 + t * 3.0)
                + 0.65 * (left if ring % 2 else right)
                + 0.37 * halo
            )
            if ring >= 3:
                power += 0.41 * s[41]
            parts.append(
                blocks(
                    x,
                    y,
                    z,
                    width,
                    thickness,
                    1.91,
                    roll,
                    kind=1 if ring != 2 else 2,
                    power=power,
                    id=serial,
                    tilt=tilt,
                )
            )
            parts.append(
                blocks(
                    x,
                    y,
                    z + 0.98,
                    width * 0.73,
                    thickness * 0.76,
                    0.11,
                    roll,
                    kind=3,
                    power=power,
                    id=serial,
                    tilt=tilt,
                )
            )
            if ring in (1, 2, 3):
                parts.append(
                    blocks(
                        x,
                        y,
                        z + 1.13,
                        width * 0.21,
                        thickness * 0.47,
                        0.15,
                        roll,
                        kind=4,
                        power=0.48 + power,
                        id=serial,
                        tilt=tilt,
                    )
                )
        # Dropped conductive fibres streak away from each hard stop.
        a, b, c = self.cables
        u = np.remainder(a + drive * 0.067, 1.0)
        parts.append(
            blocks(
                b * 8.0,
                u * 16.0 - 8.0,
                c * 13.0 - 7.0,
                0.012,
                0.13 + 0.26 * snare,
                0.014,
                roll=0.21 * b,
                kind=4,
                power=0.16 + 0.69 * ratchet + 0.3 * air,
                id=a * 44.0,
            )
        )
        # A hinge on the left parapet rolls the smaller passenger underneath it.
        if t < 124.0:
            parts.extend(walker(t, j, decouple) for j in range(2))
        return np.concatenate(parts).astype("f4")
