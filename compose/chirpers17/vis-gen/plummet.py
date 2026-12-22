"""Gravity Knife. Four flights of primaries abandon the near wing, then spring back."""

import numpy as np


def unpin(states, events):
    if "plummet" not in events:
        return states
    ((a, b, pitch, _),) = events["plummet"]
    picks = events["barb"]
    weights = events["counterweight"]
    if (
        len(picks) != 4
        or not len(weights) == 2
        or not a < picks[0][0] < picks[-1][0] < b < weights[0][0]
    ):
        raise ValueError("expected four ledges and a two-string catch")
    t = np.arange(len(states)) * 800
    active = (t >= a - 400) & (states[:, 0] < 36)
    if (
        not active.any()
        or states[active, 0].min() < 34
        or weights[-1][1] >= t[active][-1]
    ):
        raise ValueError("expected Sky, last two bars")
    ages = np.full((len(states), 4), -1.0, dtype="f4")
    control = np.zeros_like(ages)
    # Fall to the pitch of each plucked ledge; stop there until the next sweep.
    u = (t - a) / (b - a)
    fall = np.zeros(len(t))
    last = pitch
    for i, (sample, _, note, _) in enumerate(picks):
        if note >= last:
            raise ValueError("non-descending Sky")
        x = np.clip(8 * u - 2 * i, 0, 1)
        fall += (last - note) * x * x * (3 - 2 * x)
        last = note
        ages[active, i] = (t[active] - round(sample / 800) * 800) / 48000
    control[active, 0] = 1
    control[active, 1] = fall[active] / (pitch - last)
    for i, (sample, *_) in enumerate(weights):
        control[active, 2 + i] = np.clip(
            (t[active] - round(sample / 800) * 800) / 16000, 0, 1
        )
    return np.column_stack((states, ages, control))
