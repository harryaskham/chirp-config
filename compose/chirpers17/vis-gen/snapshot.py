#!/usr/bin/env python3
"""Materialise an independent seed-zero signal snapshot from a pinned cue sheet and Git."""

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

from album import Reel

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def main(a):
    sheet = a.cues.read_bytes()
    config = json.loads(sheet)
    rev = config["config_sha"]
    if not re.fullmatch("[0-9a-f]{40}", rev) or config["album"] != "Rated for Violence":
        raise ValueError("need versioned Rated for Violence cue sheet")
    if not a.pin.is_file():
        raise FileNotFoundError(a.pin)
    a.pin = a.pin.resolve()
    binary = hashlib.sha256(a.pin.read_bytes()).hexdigest()
    references = [
        json.loads(p.read_text()) for p in sorted(HERE.glob("r??-inputs.json"))
    ]
    reference = next((entry for entry in references if entry["config"] == rev), None)
    expected = {}
    if reference is not None:
        expected = {s["song"]: s for s in reference["signals"]}
        if reference["binary_sha256"] != binary:
            print(
                "Different executable build; verifying against reference signals",
                file=sys.stderr,
            )
    if a.out.resolve().is_relative_to(ROOT):
        raise ValueError("keep render output outside the config checkout")
    a.out.mkdir(parents=True, exist_ok=True)
    target = a.out / "cues.json"
    if target.exists() and target.read_bytes() != sheet:
        raise ValueError("use a new directory per snapshot")
    target.write_bytes(sheet)
    reel = Reel(a.out)
    inputs = []
    for n, t in enumerate(reel.tracks, 1):
        name = f"chirpers17-t{n}.yaml"
        score = subprocess.check_output(
            ["git", "show", f"{rev}:songs/{name}"], cwd=ROOT
        )
        if hashlib.sha256(score).hexdigest() != t["score_sha256"]:
            raise ValueError(f"score mismatch {name}")
        song = a.out / name
        song.write_bytes(score)
        if n not in a.tracks:
            continue
        out = a.out / f"bus{n}"
        if not out.exists():
            for src in a.reuse:
                path = src / out.name
                if not (path / "bus.json").exists():
                    continue
                data = json.loads((path / "bus.json").read_text())
                if (
                    data["source_sha256"],
                    data["plan"],
                    data["seed"],
                    data["fps"],
                    data["pin"],
                ) != (t["score_sha256"], t["plan"], 0, 60, a.pin.name):
                    continue
                shutil.copytree(path, out)
                break
            else:
                subprocess.run(
                    [
                        sys.executable,
                        str(ROOT / "tools/visbridge.py"),
                        str(song),
                        str(out),
                        "--pin",
                        str(a.pin),
                    ],
                    check=True,
                )
        _, meta = reel.bus(n)
        if meta["seed"] != 0 or meta["pin"] != a.pin.name:
            raise ValueError("seed or pin mismatch")
        print(n, meta["plan"], meta["samples"], flush=True)
        inputs.append(
            {
                "song": meta["song"],
                "plan": meta["plan"],
                "audio": meta["audio_sha256"],
                "table": hashlib.sha256((out / "frames.csv").read_bytes()).hexdigest(),
            }
        )
        if expected and inputs[-1] != expected[meta["song"]]:
            raise ValueError(
                f"reference signal mismatch for {name}; check pin and environment"
            )
    receipt = {
        "config": rev,
        "binary_sha256": binary,
        "signals": inputs,
    }
    (a.out / "inputs.json").write_text(json.dumps(receipt, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    parser.add_argument("--pin", type=Path, required=True)
    parser.add_argument("--cues", type=Path, default=HERE / "r03.json")
    parser.add_argument(
        "--tracks", type=int, choices=range(1, 11), nargs="+", default=range(1, 11)
    )
    parser.add_argument("--reuse", type=Path, nargs="+", default=[])
    main(parser.parse_args())
