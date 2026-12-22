#!/usr/bin/env python3
"""A Thousand Teeth / The Last Machine. An upper C goes missing; the floor never misses."""

import argparse
from pathlib import Path

from clerestory import Clerestory, motor
from psaltery import Psaltery, song
from studies import main


def glass(ctx, width, height, ss):
    # A single sample flickers against the subpixel barbs at the end of a fold.
    return Psaltery(ctx, width, height, 2 * ss)


PROGRAM = [
    (9, 80, 88, song, glass),
    (10, 96, 104, motor, Clerestory),
]

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("--width", type=int, default=768)
    main(parser.parse_args(), PROGRAM, "glass-d419064e1-inputs.json")
