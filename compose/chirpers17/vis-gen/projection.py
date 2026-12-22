#!/usr/bin/env python3
"""Review the actual master once, including all 120 sections. Not flash-safety certification."""

import argparse
import json
import wave
from pathlib import Path

import numpy as np
from album import Reel, cuts
from check import inspect, scan
from pacing import by_bar
from PIL import Image
from print import digest


def runs(mask):
    change = np.flatnonzero(np.diff(np.r_[False, mask, False]))
    return change.reshape(-1, 2).tolist()


def measure(rgb):
    """Decimate to the same locations for each exposure; retain luma and spatial contrast."""
    return (
        (rgb[::2, ::2].astype("u2") @ np.array([54, 183, 19], dtype="u2")) >> 8
    ).astype("u1")


def last_light(pcm, x):
    """Return the end of the club shot on the same zero-based grid as the kick."""
    samples = np.pad(pcm, ((0, (-len(pcm)) % 800), (0, 0)))
    db = 10 * np.log10(np.maximum(1e-12, (samples.reshape(-1, 1600) ** 2).mean(axis=1)))
    last = int(np.flatnonzero(db > -48)[-1])
    keys = [last, last + 17, last + 48, last + 78]
    light = x[keys]
    return {
        "last": last,
        "mean": light.mean(axis=(1, 2)).round(3).tolist(),
        "peak": light.max(axis=(1, 2)).tolist(),
    }


def check_visor(q):
    a, b, c, d = q["mean"]
    if not (
        q["last"] == 11770
        and a > b * 1.8
        and b > c > d
        and q["peak"][1] > 55
        and q["peak"][3] < 10
    ):
        raise ValueError(f"check the hand in the rest: {q}")


class Review:
    def __init__(self, reel):
        self.r = reel
        self.stops = np.cumsum(cuts(reel))
        self.start = self.index = 0
        self.pictures = np.empty((max(cuts(reel)), 63, 112), "u1")
        self.rows = []
        self.sheet = Image.new(
            "RGB",
            (
                224 * max(len(t["sections"]) for t in reel.tracks),
                126 * len(reel.tracks),
            ),
        )
        self.probes = {
            round(
                (s["album_start"] + 0.43 * (s["album_end"] - s["album_start"])) / 800
            ): (j * 224, i * 126)
            for i, t in enumerate(reel.tracks)
            for j, s in enumerate(t["sections"])
        }
        if len(self.probes) != 120:
            raise ValueError("section layout")

    def __call__(self, n, rgb):
        if n in self.probes:
            self.sheet.paste(Image.fromarray(rgb), self.probes[n])
        self.pictures[n - self.start] = measure(rgb)
        if n + 1 == self.stops[self.index]:
            self.finish(self.pictures[: n + 1 - self.start])
            self.index += 1
            self.start = n + 1

    def finish(self, x):
        folder, _ = self.r.bus(self.index + 1)
        with wave.open(str(folder / "mix.wav")) as w:
            pcm = (
                np.frombuffer(w.readframes(w.getnframes()), "<i2")
                .reshape(-1, 2)
                .astype("f4")
                / 32768
            )
        bars = by_bar(x, pcm, self.r.tracks[self.index]["bars"])
        dark = runs(x.max(axis=(1, 2)) < 10)
        step = np.empty((len(x) - 1, 2), "f4")
        for j in range(1, len(x), 250):
            part = x[j - 1 : j + 250].astype("i2")
            jump = np.diff(part, axis=0)
            step[j - 1 : j - 1 + len(jump), 0] = np.mean(
                np.abs(jump) >= 64, axis=(1, 2)
            )
            step[j - 1 : j - 1 + len(jump), 1] = np.max(np.abs(jump), axis=(1, 2))
        still = runs(step[:, 1] == 0)
        # Look for large-area events less than 1/4 second apart, not just isolated cuts.
        changes = np.flatnonzero(step[:, 0] > 0.25) + 1
        clusters = changes[1:][np.diff(changes) < 15].tolist()
        row = {
            "track": self.index + 1,
            "pictures": len(x),
            "dark": dark,
            "repeated_pairs": still,
            "adjacent_large_changes": clusters,
            "bars_db_motion_peak": bars.round(5).tolist(),
        }
        print(
            row["track"],
            len(x),
            "dark",
            dark[:6],
            "repeat",
            still[:6],
            "close changes",
            len(clusters),
            "motion",
            np.round(np.percentile(bars[:, 3], [10, 50, 90]), 2),
            flush=True,
        )
        if self.index == 5:
            row["visor"] = last_light(pcm, x)
            print("Afterimage", row["visor"])
        self.rows.append(row)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("root", type=Path)
    p.add_argument("film", type=Path)
    a = p.parse_args()
    r = Reel(a.root)
    data = json.loads(a.film.with_suffix(".master.json").read_bytes())
    if data["movie"] != digest(a.film) or data["config"] != r.cues["config_sha"]:
        raise ValueError("wrong movie")
    review = Review(r)
    holds = scan(a.film, *inspect(r, a.film, 60), 60, observer=review)
    if review.index != 10:
        raise ValueError("incomplete scan")
    review.sheet.save(a.film.with_suffix(".sections.jpg"), quality=95, subsampling=0)
    with a.film.with_suffix(".projection.json").open("x") as f:
        json.dump(
            {"movie": data["movie"], "holds": holds, "tracks": review.rows}, f, indent=2
        )
        f.write("\n")
    check_visor(review.rows[5]["visor"])
