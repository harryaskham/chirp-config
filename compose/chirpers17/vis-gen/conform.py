#!/usr/bin/env python3
"""Read-only camera plan for the alternate takes. Never assemble or replace a master."""

import argparse
import json
import re
from pathlib import Path
from types import SimpleNamespace

from album import cuts

HERE = Path(__file__).parent
# Camera, local exposure ranges to screen (handles included). These are not splice points:
# the warm-up, graded shutter, audio and chapter rounding belong to full performances.
SCREEN = {
    1: ("undertread", [(6616, 7492)]),
    2: ("actinic", [(4800, 6092), (9415, 10523)]),
    3: ("hunt", [(2000, 2240)]),
    4: ("effigy", [(2880, 3360), (6960, 8160), (8280, 8640)]),
    5: ("knife", [(4708, 4985)]),
    6: ("moulting", [(4871, 5506), (9741, 10800)]),
    7: ("runaway", [(7125, 7875)]),
    8: ("hoarfrost", [(5093, 6498), (8429, 9132)]),
    9: ("psaltery", [(8000, 8800), (12200, 12600)]),
    10: ("clerestory", [(0, 400), (9600, 10400), (11400, 12800)]),
}


def identity(t):
    return t["version"], t["plan"], t["score_sha256"]


def grid(t):
    return {
        k: t[k]
        for k in (
            "id",
            "title",
            "bpm",
            "beats_per_bar",
            "bars",
            "album_start",
            "album_end",
            "frames",
            "trim_tail_frames",
            "sections",
        )
    }


def plan(sheet):
    """Compare track by track. An unchanged length is not permission to reuse a shot."""
    base = json.loads((HERE / "r04.json").read_bytes())
    study = json.loads((HERE / "glass-d419064e1.json").read_bytes())
    restart = json.loads((HERE / "restart-c3eed8107.json").read_bytes())
    piston = json.loads((HERE / "piston-2f62fd834.json").read_bytes())
    winding = json.loads((HERE / "drawing-526175fa2.json").read_bytes())
    pleat = json.loads((HERE / "pleat-bbad94915.json").read_bytes())
    diadem = json.loads((HERE / "diadem-3d2858e22.json").read_bytes())
    dispatch = json.loads((HERE / "dispatch-2100aa2c6.json").read_bytes())
    ivories = json.loads((HERE / "ivories-ece9a92b5.json").read_bytes())
    final = json.loads((HERE / "r05.json").read_bytes())
    for k in ["album", "rate", "pin", "seeds", "live_frames", "excluded_frames"]:
        if any(
            s[k] != base[k]
            for s in (
                sheet,
                study,
                restart,
                piston,
                winding,
                pleat,
                diadem,
                dispatch,
                ivories,
                final,
            )
        ):
            raise ValueError("unsupported " + k)
    if not re.fullmatch("[0-9a-f]{40}", sheet["config_sha"]):
        raise ValueError("need full revision")
    rows = sheet["tracks"]
    if len(rows) != len(SCREEN):
        raise ValueError("ten tracks required")
    timing = cuts(SimpleNamespace(cues=sheet, tracks=rows, step=800))
    offset = 0
    report = []
    for i, (old, new, t, n) in enumerate(
        zip(base["tracks"], study["tracks"], rows, timing, strict=True), 1
    ):
        if grid(t) != grid(old) or grid(new) != grid(old):
            raise ValueError(f"{i:02d} timing or structure changed; recut first")
        candidate = identity(t) == identity(new)
        original = identity(t) == identity(old)
        camera, marks = SCREEN[i]
        review = []
        source = study if candidate else base
        if i in (1, 10) and identity(t) == identity(final["tracks"][i - 1]):
            source = final
            camera = "reprise"
            if i == 1:
                marks = [(2724, 3114), (6616, 7492), (7395, 7978)]
                review.append(
                    "Rebake 120 bars of Clamps and test Restart against the v28 rig"
                )
            else:
                marks = [
                    (0, 400),
                    (1500, 2100),
                    (2400, 3400),
                    (3900, 4500),
                    (5600, 6400),
                    (9600, 10400),
                    (11400, 12800),
                ]
                review.append(
                    "Check five changes of apparatus, both banks on Floor and the first Ballast drop"
                )
        elif i == 1 and identity(t) == identity(restart["tracks"][0]):
            camera = "flux"
            marks = [(6616, 7492), (7395, 7978)]
            review.append("rebake all 120 bars of the mill; check the v27 rig seal")
        elif i == 5 and identity(t) == identity(pleat["tracks"][4]):
            camera = "pleat"
            marks = [(4708, 5815)]
        elif i == 9 and identity(t) == identity(ivories["tracks"][8]):
            camera = "ivories"
            marks = [(8000, 8800), (8600, 10700), (12200, 12600)]
            review.append(
                "Check the Glass roll into Press; rebuild both sides of the bridge on 09v6"
            )
        elif i in (7, 10) and identity(t) == identity(dispatch["tracks"][i - 1]):
            source = dispatch
            camera = "dispatch"
            if i == 7:
                marks = [(7125, 7875), (8400, 8850)]
                review.append("Check Fare and the wet pane on v27 before Ignition")
            else:
                marks = [
                    (0, 400),
                    (1500, 2100),
                    (2400, 3400),
                    (3900, 4500),
                    (9600, 10400),
                    (11400, 12800),
                ]
                review.append(
                    "Stall uses the station. Reconform Piston, Diadem and Return before combining cameras"
                )
        elif i == 10 and identity(t) == identity(diadem["tracks"][9]):
            source = diadem
            camera = "diadem"
            marks = [
                (0, 400),
                (1500, 2100),
                (2400, 3400),
                (9600, 10400),
                (11400, 12800),
            ]
            review.append(
                "Anvil into Crown on v36. Keep the station tail; reconform Piston and Return separately"
            )
        elif i == 10 and identity(t) == identity(piston["tracks"][9]):
            source = piston
            camera = "discharge"
            marks = [(0, 400), (1500, 2100), (9600, 10400), (11400, 12800)]
            review.append(
                "v34 Piston proof only: recheck the v33 Return presses before combining cameras"
            )
        elif i in (3, 10) and identity(t) == identity(winding["tracks"][i - 1]):
            source = winding
            camera = "drawing"
            if i == 3:
                camera = "hackles"
                marks = [(2000, 2240), (5280, 5760), (5680, 6880)]
                review.append(
                    "Corridor follows Corner without dropping Fence; check the submerged Pursuit turn on v27"
                )
            else:
                marks = [
                    (0, 400),
                    (1500, 2100),
                    (2400, 2900),
                    (9600, 10400),
                    (11400, 12800),
                ]
                review.append(
                    "Anvil uses Mill alone: reconform Piston and Return on v35 before combining cameras"
                )
        elif not candidate:
            if not original:
                review.append("new score: verify controls and reblock")
                if i == 1:
                    review.append("rebake all 120 bars of the mill")
                camera = None
                marks = []
            elif i == 7:
                camera = "condensation"
                marks = [(7500, 7875)]
            elif i == 9:
                camera = "parallax"
                marks = [(8400, 8900), (12200, 12600)]
            elif i == 10:
                camera = "machine"
                marks = [(0, 400)]
            else:
                marks = []
        if (
            i == 10
            and camera is not None
            and identity(rows[8]) != identity(source["tracks"][8])
        ):
            review.append(
                "09 changed: recompute integrated bridge and recheck first 400 pictures"
            )
        if any(not 0 <= a < b <= n for a, b in marks):
            raise ValueError("screening mark outside chapter")
        report.append(
            {
                "track": i,
                "title": t["title"],
                "version": t["version"],
                "plan": t["plan"],
                "changed_from_r04": not original,
                "camera": camera,
                "review": review,
                "chapter_picture": offset,
                "length": n,
                "screen_local": marks,
                "screen_album": [(offset + a, offset + b) for a, b in marks],
            }
        )
        offset += n
    return {
        "config": sheet["config_sha"],
        "purpose": "candidate cameras only; not a release or render authorization",
        "live_samples": sheet["live_frames"],
        "pictures": offset,
        "tracks": report,
    }


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("cues", type=Path)
    print(json.dumps(plan(json.loads(p.parse_args().cues.read_bytes())), indent=2))
