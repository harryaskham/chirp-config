#!/usr/bin/env python3
"""Validate Eco's album clock, address scenes by section, never round a track before adding it."""

import csv
import hashlib
import itertools
import json
import sys
import wave
from pathlib import Path


def cuts(reel):
    """Each song starts at its nearest absolute exposure. Keep the partial last exposure."""
    edges = [round(t["album_start"] / reel.step) for t in reel.tracks]
    edges.append((reel.cues["live_frames"] + reel.step - 1) // reel.step)
    return [b - a for a, b in itertools.pairwise(edges)]


class Reel:
    def __init__(self, directory, fps=60):
        self.root = Path(directory)
        self.cues = json.loads((self.root / "cues.json").read_text())
        self.rate = self.cues["rate"]
        self.tracks = self.cues["tracks"]
        self.fps = fps
        assert self.rate == 48000 and self.rate % fps == 0
        self.step = self.rate // fps
        end = 0
        for t in self.tracks:
            assert end == t["album_start"] and end + t["frames"] == t["album_end"]
            for s in t["sections"]:
                assert s["album_start"] == end and t["album_start"] + s["start"] == end
                end = s["album_end"]
                assert t["album_start"] + s["end"] == end
            assert end == t["album_end"]
        assert end == self.cues["live_frames"]

    def bus(self, n):
        path = self.root / f"bus{n}"
        b = json.loads((path / "bus.json").read_text())
        t = self.tracks[n - 1]
        if (
            t["id"],
            t["score_sha256"],
            t["plan"],
            t["frames"],
            t["beats_per_bar"],
            self.rate,
            self.fps,
        ) != (
            b["song"],
            b["source_sha256"],
            b["plan"],
            b["samples"],
            b["beats_per_bar"],
            b["rate"],
            b["fps"],
        ):
            raise ValueError(f"stale signal bake for {t['id']}")
        if (
            hashlib.sha256((path / "mix.wav").read_bytes()).hexdigest()
            != b["audio_sha256"]
        ):
            raise ValueError(f"stale audio for {t['id']}")
        return path, b

    def section(self, n, name):
        return next(s for s in self.tracks[n - 1]["sections"] if s["name"] == name)

    def extract(self, start, stop, wav):
        """Yield global sample position, track number, local controls. Use one sample grid throughout."""
        if not 0 <= start < stop <= self.cues["live_frames"]:
            raise ValueError("clip out of range")
        next_sample = start
        seed = None
        with wave.open(str(wav), "wb") as out:
            out.setparams((2, 2, self.rate, 0, "NONE", "not compressed"))
            for n, t in enumerate(self.tracks, 1):
                off = t["album_start"]
                a, z = max(start, off), min(stop, t["album_end"])
                if a >= z:
                    continue
                folder, meta = self.bus(n)
                if seed is not None and seed != meta["seed"]:
                    raise ValueError("seed change")
                seed = meta["seed"]
                with wave.open(str(folder / "mix.wav")) as audio:
                    assert (
                        audio.getparams()[:3] == out.getparams()[:3]
                        and audio.getnframes() == t["frames"]
                    )
                    audio.setpos(a - off)
                    out.writeframesraw(audio.readframes(z - a))
                with (folder / "frames.csv").open() as src:
                    for row in csv.DictReader(src):
                        if next_sample >= z:
                            break
                        if off + int(row["sample"]) + self.step <= next_sample:
                            continue
                        assert 0 <= next_sample - off - int(row["sample"]) < self.step
                        yield next_sample, n, row
                        next_sample += self.step
            assert (
                out.getnframes() == stop - start
                and stop <= next_sample < stop + self.step
            )


if __name__ == "__main__":
    reel = Reel(sys.argv[1])
    for n, t in enumerate(reel.tracks, 1):
        _, b = reel.bus(n)
        print(
            n,
            t["title"],
            len(t["sections"]),
            "sections",
            len(b["events"]),
            "note tracks",
            b["samples"],
            "samples",
        )
    print(
        "continuous",
        reel.cues["live_frames"],
        "samples,",
        sum(len(t["sections"]) for t in reel.tracks),
        "sections",
    )
