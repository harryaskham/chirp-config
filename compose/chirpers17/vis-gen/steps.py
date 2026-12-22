"""Choreography in beat time. Hand paths are relative to each shoulder; feet in stage space."""

import csv
from math import cos, pi, sin

import numpy as np
from masque import (
    CHEST,
    HEAD,
    JOINTS,
    LEFT,
    PELVIS,
    RIGHT,
    X,
    Y,
    Z,
    limb,
    solve,
    spin,
    transform,
)

# Reach vectors in cm; brief locks, flat wrists, elbows held out on each cross.
POSITIONS = (
    np.array(
        [
            [21, -51, 19, 18, -54, 12],  # loose
            [62, 7, 4, -25, 17, 29],  # sweep
            [-7, 57, 7, 0, 59, 12],  # raise
            [-24, -16, 22, -22, -12, 28],  # box
            [37, 46, 4, 43, -37, 17],  # slash
            [3, -27, 56, 16, -18, 54],  # push
            [-13, 23, 22, -9, 26, 19],  # frame face
            [0, -24, 9, 2, -25, 6],  # hips
            [63, 1, 4, 62, 0, 7],  # wings
            [-33, 14, 19, 58, 6, -14],  # point
            [8, 54, 23, -12, -33, 12],  # call
            [-36, -29, 18, 14, 45, -11],  # rip
            [1, 4, 55, -6, -23, 16],  # jab
            [41, -38, -23, 32, -45, -17],  # fall
            [23, 21, 13, 18, 18, -14],  # wrists up
            [44, 21, 33, -34, 0, 26],  # hook
            [-22, 49, 22, -20, 48, 20],  # arch
            [-19, 1, 39, -20, 1, 39],  # close
            [34, -2, 43, 17, 47, 14],  # spread
            [23, -49, 29, -17, 11, 19],  # lean
        ],
        dtype=float,
    )
    / 100
)
# Negative numbers reflect a pose across the stage. 16 half-beat stops per two bars.
ROUTINES = np.array(
    [
        [7, 3, 1, 1, 3, 0, -1, 3, 7, 0, 4, 3, -4, 13, 8, 6],
        [4, 4, 7, 9, 7, 7, -4, 3, -4, 7, 6, 0, 8, 8, 17, 13],
        [13, 0, 12, 7, -12, 7, 3, 13, 7, 5, 5, 13, 6, 19, -19, 13],
        [8, 8, 10, 10, 16, 16, 2, 2, -8, 14, 15, -15, 2, 16, 8, 13],
        [12, 3, -12, 3, 12, 9, 1, 3, -9, -9, -1, 7, 14, 14, 17, 0],
        [4, 11, -11, 10, 13, 12, -12, 0, 8, 6, 1, -1, -4, 3, 6, 17],
        [7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 6, 6, 6, 6],
        [18, 1, 5, 4, 9, 11, -1, 14, -18, -1, 5, -4, -9, -11, 1, 14],
        [0, 12, 3, 9, 5, 6, 13, 2, -12, -12, -9, 17, 2, 11, 8, 4],
        [0, 0, 5, 7, 13, 13, 5, 7, 6, 6, 7, 7, 19, 19, -19, -19],
    ]
)
# Each dancer anticipates the next change by starting the path before the count.
PHRASES = [
    (0, 0),
    (2, 4),
    (4, 1),
    (8, 0),
    (12, 2),
    (16, 9),
    (20, 5),
    (24, 3),
    (28, 7),
    (32, 1),
    (36, 4),
    (40, 8),
    (44, 5),
    (48, 6),
    (56, 4),
    (60, 8),
    (64, 7),
    (66, 5),
    (68, 8),
    (70, 1),
    (72, 7),
    (74, 4),
    (76, 3),
    (80, 7),
    (84, 5),
    (88, 8),
    (92, 2),
    (96, 9),
    (100, 1),
    (104, 3),
    (108, 8),
    (110, 0),
]


def ease(x):
    x = min(1.0, max(0.0, x))
    return x * x * (3.0 - 2.0 * x)


def arms(beat, style):
    tick = 2.0 * beat + 0.82
    i = int(tick)

    def take(j):
        key = ROUTINES[style, j % 16]
        pair = POSITIONS[abs(key)].reshape(2, 3)
        return pair[::-1] if key < 0 else pair

    return take(i) * (1.0 - ease(tick - i)) + take(i + 1) * ease(tick - i)


def controls(reel):
    folder, b = reel.bus(6)
    if b["samples"] != 9487059 or b["seed"] != 0:
        raise ValueError("expected the 136 bpm seed zero Minefield")
    with (folder / "frames.csv").open() as f:
        rows = csv.reader(f)
        header = next(rows)
        v = np.empty((b["frames"], len(header)), "f4")
        for j, row in enumerate(rows):
            v[j] = row
        v = v.T

    def read(key):
        return v[header.index(key)]

    def pulse(names, field="pulse"):
        return np.maximum.reduce(
            [read(f"track.{name}.{field}") for name in names.split()]
        )

    def drive(notes, hz, damping):
        t = np.arange(180) / 60
        return np.tanh(
            np.convolve(
                pulse(notes, "hit"), np.exp(-t / damping) * np.sin(hz * 2 * pi * t)
            )[: len(v[0])]
        )

    kick = pulse("kick stomp")
    bass = pulse("bass floor spring")
    lead = pulse("lead beam thumb")
    clap = pulse("clap snare steel")
    travel = np.cumsum(
        0.0009 + 0.0071 * kick + 0.006 * bass + 0.002 * read("audio.air")
    )
    score = np.column_stack(
        [
            np.arange(b["frames"]) * 136 / 14400,
            travel,
            drive("kick bass spring", 2.8, 0.19),
            drive("snare clap rim", 5.2, 0.142),
            kick,
            clap,
            pulse("left dragL"),
            pulse("right dragR"),
            bass,
            lead,
            pulse("hat click rim"),
            pulse("neon crash"),
            pulse("toe shunt heel beam"),
            pulse("toms rim"),
            pulse("lead", "key"),
            pulse("vinyl thumb"),
            *[read("audio." + name) for name in ("sub", "body", "bite", "air")],
        ]
    ).astype("f4")
    return score


def company(reel):
    score = controls(reel)
    grid = np.arange(len(score))
    # Read the shadow a musical bar ahead, never a rounded frames-per-bar recurrence.
    lead = np.minimum(len(score) - 1, np.rint(grid + 14400 / 136).astype(int))
    late = np.maximum(0, np.rint(grid - 14400 / 136).astype(int))
    freeze = round(48 * 14400 / 136)
    # Real note times, including the alternating toe and heel answers. Travel is ballistic, not a loop.
    _, meta = reel.bus(6)
    triggers = []
    for name, force in [
        ("crash", 0.96),
        ("heel", 0.91),
        ("shunt", 0.62),
        ("toe", 0.67),
        ("toms", 0.49),
        ("kick", 0.34),
        ("rim", 0.24),
        ("thumb", 0.36),
    ]:
        for sample, _, _, velocity in meta["events"][name]:
            if name == "kick" and (sample < 144000 or 84.7 < sample / 48000 < 98.81):
                continue
            triggers.append((sample, force * (0.65 + 0.35 * velocity / 127)))
    events = []
    for sample, force in sorted(triggers):
        index = min(len(score) - 1, round(sample / 800))
        pose = dancer(score[index])
        foot = min((pose[LEFT + 5, :3, 3], pose[RIGHT + 5, :3, 3]), key=lambda q: q[1])
        events.append([foot[0], foot[2], sample / 48000.0, force])
    events = np.asarray(events, "f4")
    for i, s in enumerate(score):
        bar = s[0]
        frozen = 48 <= bar < 56
        real = score[freeze] if frozen else s
        if bar < 24:
            ghost = i
        elif bar < 40:
            ghost = late[i]
        elif bar < 55:
            ghost = lead[i]
        elif bar < 56:
            ghost = round(i + (lead[i] - i) * (1.0 - ease(bar - 55)))
        elif bar < 76:
            ghost = i
        else:
            ghost = lead[i]
        end = np.searchsorted(events[:, 2], i / 60.0, side="right")
        batch = np.zeros((16, 4), "f4")
        n = min(end, 16)
        batch[:n] = events[end - n : end]
        batch[:, 2] = i / 60.0 - batch[:, 2]
        # Work the two outside flanks in canon. During the return they steal the next phrase.
        offset = 0.0
        for lo, hi, beats in [
            (8, 12, -0.5),
            (24, 32, -1.0),
            (36, 44, 0.5),
            (56, 66, -1.0),
            (76, 88, 1.0),
            (92, 96, 2.0),
            (100, 108, 4.0),
        ]:
            if lo <= bar < hi:
                offset = beats * ease((bar - lo) * 2.0) * ease((hi - bar) * 2.0)
        canon = max(0, min(len(score) - 1, i + round(offset * 3600 / 136)))
        yield s, real, score[ghost], batch, score[canon] if offset else real


def sequence(reel):
    return list(company(reel))


def dancer(state):
    (
        bar,
        _,
        bounce,
        snap,
        kick,
        clap,
        pick,
        answer,
        _bass,
        lead,
        hat,
        _neon,
        feature,
        tom,
        *_,
    ) = state.tolist()
    beat = 4.0 * bar
    style = next(mode for start, mode in reversed(PHRASES) if bar >= start)
    a = pi * beat
    step = cos(a)
    swing = sin(a)
    swing2 = sin(a * 0.5)
    arms_up = style in (3, 7)
    low = style in (2, 9)
    weight = 0.119 * step + 0.047 * (pick - answer)
    groove = sin(pi * 0.5 * beat)
    if style in (1, 4, 7):
        weight += 0.143 * groove
    if style == 9:
        weight += 0.084 * sin(a * 0.25)
    dy = 0.044 * sin(2.0 * a - 0.87) - 0.049 * kick - 0.045 * bounce - 0.03 * tom
    crouch = (0.22 + 0.091 * swing2 if low else 0.039) + 0.16 * max(
        0.0, sin(a * 0.25)
    ) * (style == 5)
    rise = 0.12 * max(0.0, sin(a)) ** 2 if arms_up else 0.0
    if style == 6:
        weight = 0.18 * step + 0.045 * snap
        rise = 0.05 * max(0.0, bounce)
        crouch = 0.135 + 0.115 * step
    hip = X * weight + Y * (0.922 + dy - crouch + rise * 0.61) + Z * 0.037 * swing
    turn = 0.164 * swing2 + 0.088 * step
    # One revolution over two counts, then lock on the incoming downbeat.
    for mark in [10.5, 23.5, 29.5, 43.5, 62.5, 75.5, 84.5, 93.5, 107.5]:
        if mark <= bar < mark + 0.5:
            turn += 2 * pi * ease(2.0 * (bar - mark))
    root = spin(Y, turn)
    hip_angle = root @ spin(Z, -0.125 * step - 0.085 * snap)
    frame = (
        root
        @ spin(Y, 0.32 * swing + 0.23 * (pick - answer) + lead * 0.14)
        @ spin(Z, 0.164 * step + 0.105 * snap)
        @ spin(X, 0.49 * crouch - 0.158 * swing2 + 0.128 * bounce)
    )
    centre = hip + hip_angle @ Y * 0.152
    crown = centre + frame @ Y * 0.49
    rig = np.empty((JOINTS, 4, 4), "f4")
    rig[PELVIS] = transform(hip, hip_angle)
    rig[CHEST] = transform(centre, frame)
    rig[HEAD] = transform(
        crown,
        frame
        @ spin(Y, -0.39 * swing + 0.16 * swing2 - 0.13 * lead)
        @ spin(X, 0.081 + 0.132 * bounce + 0.117 * clap)
        @ spin(Z, -0.14 * step),
    )
    arms_path = arms(beat, style)
    for i, s in enumerate([-1, 1]):
        b = LEFT if i == 0 else RIGHT
        shoulder = centre + frame @ (Y * 0.245 + X * 0.201 * s)
        target = arms_path[i] * [s, 1.0, 1.0]
        thrust = pick if i == 0 else answer
        target += (
            Z * (0.122 * thrust - 0.061)
            + X * s * (0.062 * lead + 0.029 * snap)
            + Y * (0.057 * snap + 0.076 * feature)
        )
        if style == 6:
            target = (
                X * s * (0.24 + 0.21 * step) + Y * (-0.28 + 0.35 * s * swing) + Z * 0.22
            )
        pole = frame @ (X * s * 0.56 - Y * 0.76 - Z * 0.43)
        elbow, wrist = solve(shoulder, shoulder + frame @ target, pole, 0.345, 0.304)
        rig[b] = limb(shoulder, elbow, frame @ Z)
        rig[b + 1] = limb(elbow, wrist, frame @ Z)
        palm = (
            rig[b + 1, :3, :3]
            @ spin(X, -0.56 * snap - 0.23 * thrust)
            @ spin(Z, s * (0.42 * clap + 0.142 * hat))
        )
        rig[b + 2] = transform(wrist, palm)
        joint = hip + hip_angle @ X * s * 0.107
        # One foot stays put while the other travels. Change the stride every four beats.
        lift = max(0.0, s * swing) ** 2
        spread = 0.287 if low else 0.239
        if style in (4, 8):
            spread += 0.123 * max(0.0, -swing2)
        back = 0.03 + 0.14 * s * cos(a * 0.5)
        if style in (1, 4, 7):
            spread += s * 0.123 * groove
        if style == 9:
            back -= s * 0.126 * cos(a * 0.25)
        travel = 0.129 * swing2 * lift
        h = 0.119 + rise + 0.174 * lift + 0.094 * tom * lift
        if style in (5, 7, 8):
            h += 0.212 * lift
            back += lift * 0.313
        if style in (0, 1, 2, 3):
            h -= lift * 0.106
        if style == 6:
            h += 0.1 * lift
        foot = root @ (X * s * (spread + travel) + Y * h + Z * back)
        knee, ankle = solve(
            joint, foot, root @ (Z + X * s * (0.44 + 0.29 * swing2)), 0.452, 0.451
        )
        rig[b + 3] = limb(joint, knee, root @ Z)
        rig[b + 4] = limb(knee, ankle, root @ Z)
        rig[b + 5] = transform(
            ankle, root @ spin(Y, s * 0.21 + 0.22 * lift) @ spin(X, 0.31 * lift)
        )
    return rig
