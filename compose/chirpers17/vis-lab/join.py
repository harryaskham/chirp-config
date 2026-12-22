"""Joins between songs. A song's last seconds drift in on the mirrored ball until it stands in the middle of the picture at one fixed size;
the next song opens on its own ball, same place, same size, and draws back. The world changes; the ball does not."""

import numpy as np

SIZE = 0.40  # radius of the ball at the join, in half picture heights
LENS = 1 / np.tan(np.radians(15.0))
IN, OUT = 3.4, 2.8  # seconds in at the end of a song, out at the start of the next
weight = 0.0  # 0 = the piece's own camera, 1 = at the join
approach = None  # direction from the ball to the camera at the join, when the straight line would be blocked


def at(k, frames, head, tail):
    """How far into a join picture k is. It rests for an instant at the join itself."""
    w = 0.0
    if head:
        w = max(w, 1 - k / 60 / OUT)
    if tail:
        w = max(w, 1 - (frames - 1 - k) / 60 / IN)
    w = min(max(w, 0.0), 1.0)
    return w * w * w * (w * (6 * w - 15) + 10)


def unit(v):
    return v / np.linalg.norm(v)


def camera(values):
    """Bend a piece's camera toward its ball. Everything else in `values` is left alone."""
    if weight <= 0 or not {"eye", "cam", "lens", "bead"} <= values.keys():
        return values
    eye, ball = np.array(values["eye"], float), np.array(values["bead"][:3], float)
    r, cam = values["bead"][3], np.array(values["cam"], float)
    away = eye - ball
    far = np.linalg.norm(away)
    lens = float(values["lens"]) * (1 - weight) + LENS * weight
    # A sphere at distance D shows as a disc of radius lens * r / sqrt(D^2 - r^2).
    near = r * np.sqrt(1 + (LENS / SIZE) ** 2)
    dist = np.exp(np.log(far) * (1 - weight) + np.log(near) * weight)
    side = away / far
    if approach is not None:
        side = unit(side * (1 - weight) + unit(np.array(approach, float)) * weight)
    # The ball is centred well before the camera arrives, so it never leaves the picture on the way in.
    turn = min(1.0, weight * 2.2)
    turn = turn * turn * (3 - 2 * turn)
    ahead = unit(-cam[2] * (1 - turn) - side * turn)
    up = unit(cam[1] * (1 - turn) + np.array([0, 1.0, 0]) * turn)
    right = unit(np.cross(ahead, up))
    out = dict(values)
    out["eye"] = tuple(ball + side * dist)
    out["cam"] = np.array([right, np.cross(right, ahead), -ahead], "f4")
    out["lens"] = lens
    out["rim"] = float(weight)  # a little light round the ball, only near a join
    if "focus" in values:
        out["focus"] = float(values["focus"]) * (1 - turn) + (dist - 0.6 * r) * turn
    if "aperture" in values:
        out["aperture"] = float(values["aperture"]) * (1 - weight) + 0.10 * r * weight
    return out
