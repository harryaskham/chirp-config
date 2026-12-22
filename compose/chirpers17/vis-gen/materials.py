#!/usr/bin/env python3
"""Four physical responses, original r04 performances. No cards or new audio edits."""

import argparse
from pathlib import Path

import bearing
import condensation
import nodes
import tessera
from studies import main

PROGRAM = [
    (4, 24, 28, nodes.response, nodes.Filings),
    (6, 46, 52, tessera.act, tessera.Splinter),
    (7, 100, 105, condensation.score_glass, condensation.Rain),
    (8, 96, 104, bearing.movements, bearing.Ruby),
]

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("--width", type=int, default=768)
    main(parser.parse_args(), PROGRAM, "r04-inputs.json", dependencies=())
