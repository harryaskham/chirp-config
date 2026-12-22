"""An impossible pack: the animal below the water doubles back. All time is song-local."""

import numpy as np

# Four latest contact positions per frame, in the same moving world as the marsh.
RINGS = 4


def curve(x, lo, hi):
    u = np.clip((x - lo) / (hi - lo), 0, 1)
    return u * u * (3 - 2 * u)


def score(events, frames):
    """A contact on the nearest picture; both sustained parts use note length, not gate samples."""
    lanes = np.zeros((frames, 8 + 4 * RINGS), dtype="f4")
    picks = events.get("spoor", [])
    if not picks:
        return lanes, []
    ((a, b, *_),) = events["scent"]
    ((c, d, *_),) = events["tendon"]
    start = round(picks[0][0] / 800)
    # Turn when the first high note returns, not after a fixed number of seconds.
    return_note = next(
        (sample for sample, _, key, _ in picks[1:] if key == picks[0][2]), None
    )
    if return_note is None:
        raise ValueError("missing high return in Pursuit")
    pivot = round(return_note / 800)
    if (
        not 24 * 80 < start < pivot < a / 800 < c / 800 < d / 800 < 28 * 80 <= frames
        or not a < b < 28 * 64000
    ):
        raise ValueError("expected Pursuit before the vault")
    t = np.arange(frames)
    onsets = []
    for sample, _, key, vel in picks:
        k = round(sample / 800)
        if k >= 28 * 80 or (onsets and onsets[-1] >= k):
            raise ValueError("expected separate pick strokes in Pursuit")
        onsets.append(k)
        stop = min(28 * 80, k + 36)
        lanes[k:stop, 0] = (vel / 127) * np.exp(-np.arange(stop - k) / 5.2)
        lanes[k:stop, 1] = np.clip((key - 52) / 9, 0, 1)
    lanes[:, 2] = curve(t * 800, a, a + 3200) * (1 - curve(t * 800, b - 3200, b))
    # Tendon's 2+2+1+2 semitone descent spans a fifth. Trace it through the rests.
    u = (t * 800 - c) / (d - c)
    lanes[:, 3] = (
        sum(
            h * curve(u, l, r)
            for l, r, h in [
                (0.09, 0.29, 2),
                (0.30, 0.45, 2),
                (0.51, 0.65, 1),
                (0.72, 0.87, 2),
            ]
        )
        / 7
    )
    lanes[:, 4] = curve(t, start - 10, start + 48)
    lanes[:, 5] = curve(t, start, pivot)
    lanes[:, 6] = curve(t, pivot - 18, pivot + 27)
    lanes[:, 7] = curve(t, c / 800, 28 * 80)
    lanes[28 * 80 :] = 0
    return lanes, onsets


def current(bones, lane):
    """Rotate only the lead skeleton, about its sternum. Leave every joint length intact."""
    if lane[4] == 0:
        return bones
    angle = np.pi * lane[6]
    c, s = np.cos(angle), np.sin(angle)
    pivot = -0.62
    x = 1.26 * lane[5] - 3.72 * lane[3] - 2.48 * lane[7]
    turn = np.array(
        [
            [c, 0, -s, x + pivot * (1 - c)],
            [0, 1, 0, 0],
            [s, 0, c, -s * pivot],
            [0, 0, 0, 1],
        ],
        dtype="f4",
    )
    result = bones.copy()
    result[0] = turn @ result[0]
    return result


def with_trail(base, events, pose):
    """Place a disturbance below a paw on each pick, then advect it at the speed of the water."""
    from kennel import LEGS, PARTS

    lanes, starts = score(events, len(base))
    if not starts:
        return base
    result = np.column_stack((base, lanes))
    rings = result[:, 24:].reshape(len(base), RINGS, 4)
    for j, k in enumerate(starts):
        pack = pose(result[k])[3].reshape(-1, PARTS, 4, 4)
        dog = current(pack, lanes[k])[0]
        pads = dog[LEGS + 3 :: 4, :3, 3]
        x, _, z = pads[pads[:, 1].argmin()]
        stop = min(
            k + 36, 28 * 80, starts[j + RINGS] if j + RINGS < len(starts) else len(base)
        )
        ripple = rings[k:stop, j % RINGS]
        ripple[:, 0] = x - 4.68 * (base[k:stop, 1] - base[k, 1])
        ripple[:, 1] = z
        ripple[:, 2] = np.arange(stop - k) / 60
        ripple[:, 3] = (0.44 + 0.56 * lanes[k, 1]) * lanes[k, 0]
    return result
