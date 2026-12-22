#!/usr/bin/env python3
"""Crossings: one traveller without a body, one fall that only the drilled eye can undo."""

import argparse
from functools import partial
from pathlib import Path

import parallax
import undertread
from studies import main


def program(root):
    # Leave one full bar after each interruption. The first cut carries the
    # submerged horizon into the moving mill; the last puts the eye back
    # among the other 999 teeth. These are the same shots as the full cameras.
    mill = partial(undertread.Undertread, rig=root / "wheel" / "rig.npz")
    return [
        (1, 68, 77, undertread.crossing, mill),
        (9, 84, 89, parallax.answer, parallax.Orbit),
    ]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("--width", type=int, default=768)
    args = parser.parse_args()
    main(args, program(args.folder), "r04-inputs.json", dependencies=())
