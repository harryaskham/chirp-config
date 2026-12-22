#!/usr/bin/env python3
"""Wired through the fence in Corner; drawn through the mill in Anvil."""

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from capstan import Drawbench
from hunt import Hunt, sequence
from machine import Station, score
from print import digest
from studies import main

RANGE = {3: (5440, 5760), 10: (2400, 2800)}
PLANS = {3: "e48bcced450a75d0", 10: "fa08a5a37df19aa6"}
EVENTS = {
    3: "9a489238b5bca07706571b249365cc566cb3e228e0fc6eb545fc5073552639c6",
    10: "cac91b6fe4caeb960c3906e19b36ff237d4ebfe829e8957fb4ee22067799375f",
}


def ease(x):
    t = np.clip(x, 0, 1)
    return t * t * (3 - 2 * t)


def lane(track, frames):
    points = track["auto"]["letgo"]["points"]
    beats, gains = zip(*points, strict=True)
    return np.interp(
        (frames + 0.5) / 20, [float(b.removesuffix("b")) for b in beats], gains
    )


def read(events, tracks, name, start, stop):
    """Only for monophonic lines. Do not count score rests as note events."""
    tokens = [q for q in tracks[name]["score"].split() if not q.startswith("R/")]
    for (s, e, p, v), token in zip(events[name], tokens, strict=True):
        k = round(s / 800)
        if start <= k < stop:
            expr = dict(word.split("=") for word in token.split("^")[1:])
            yield k, (e - s) / 800, p, v / 127, expr


def drive(track, events, tracks):
    """Causal, directly addressable score. All clocks here are song pictures."""
    start, stop = RANGE[track]
    k = np.arange(start, stop)
    out = np.zeros((len(k), 16))
    # clock: seconds, machine, jaw impulse, ringing of the wire
    # feed: per-side clutch, signed deflection, accumulated travel
    # strain: gap, heat, higher response, single stray pick
    # tool: first/second/third impact and final withdrawal
    out[:, 0] = (k - start) / 60
    out[:, 1] = float(track == 10)

    def pulse(t, life):
        return np.where(k >= t, np.exp(-np.maximum(0, k - t) / life), 0)

    def contour(t, duration, expr, name):
        knots = np.array(expr[name].split(">"), float)
        return np.interp(k - t + 0.5, np.linspace(0, duration, len(knots)), knots)

    def catch(t, v, i):
        out[:, 2] += v * pulse(t, 6)
        out[:, 3] += v * pulse(t, 16) * np.sin((k - t) * 0.74)
        out[:, 12 + i] += v * pulse(t, 12)

    if track == 3:
        for i, name in enumerate(["fence", "wire"]):
            gate = 1 - lane(tracks[name], k)
            hits = sum(
                pulse(round(s / 800), 8) * v / 127
                for s, _, _, v in events[name]
                if start <= round(s / 800) < stop
            )
            out[:, 4 + i] = gate * (0.18 + 0.82 * hits)
        strokes = list(read(events, tracks, "burr", start, stop))
        if len(strokes) != 3 or any(
            n != 42 or abs(t - start - 80 * i - 37.5) > 0.75
            for i, (t, _, n, _, _) in enumerate(strokes)
        ):
            raise ValueError("expected three catches on F sharp")
        for i, (t, dur, _, v, expr) in enumerate(strokes):
            catch(t, v, i)
            bend = contour(t, dur, expr, "snag")
            grit = contour(t, dur, expr, "grit")
            envelope = (k >= t) * np.exp(-np.maximum(k - t - dur, 0) / 7)
            out[:, 6] += bend * envelope / 12
            out[:, 9] += grit * envelope
            out[:, 7] += ease((k - t + 1) / dur) * [0.63, -0.46, 1.38][i]
            if i == 2:
                out[:, 8] = ease((k - t - dur * 0.48) / 20)
        out[:, 10] = sum(
            pulse(round(s / 800), 4) * v / 127
            for s, _, _, v in events["snap"]
            if start <= round(s / 800) < stop
        )
        out[:, 15] = ease((k - start - 218) / 75)
    else:
        out[:, 8] = 1 - ease((k - start + 1) / 45)
        out[:, 15] = ease((k - start - 312) / 82)
        strikes = list(read(events, tracks, "clapper", start, stop))
        hits = [t for t, _, n, _, _ in strikes if n == 59 and t < start + 300]
        if len(hits) != 3 or any(
            abs(t - 2447 - 100 * i) > 1 for i, t in enumerate(hits)
        ):
            raise ValueError("expected the three early B strikes")
        for i, t in enumerate(hits):
            catch(t, 1, i)
        for t, dur, n, v, _ in strikes:
            out[:, 10] += v * pulse(t, 5)
        feed = []
        for j, name in enumerate(["quench", "press"]):
            for t, dur, n, v, expr in read(events, tracks, name, start, stop):
                env = (k >= t) * np.exp(-np.maximum(0, k - t - dur) / 5)
                bend = contour(t, dur, expr, "bend")
                thrust = contour(t, dur, expr, "thrust") if j else 1.0
                out[:, 4 + j] += v * pulse(t, 8)
                out[:, 6] += env * bend / 12
                out[:, 7] += ease((k - t + 1) / (dur + 4)) * (0.33 if n < 50 else 0.82)
                out[:, 9] += env * (0.21 + 0.39 * thrust)
                if t < start + 300 and (t - start) % 100 < 41:
                    feed.append((t, n))
        if [n for t, n in sorted(feed)] != [42, 42, 41] * 3:
            raise ValueError("wrong press exchange")
        for t, _, _, v, _ in read(events, tracks, "pawl", start, stop):
            out[:, 11] += v * pulse(t, 5)
    return out.astype("f4")


def part(reel, track, base):
    _, bus = reel.bus(track)
    file = reel.root / f"chirpers17-t{track}.yaml"
    if bus["plan"] != PLANS[track] or digest(file) != bus["source_sha256"]:
        raise ValueError("unverified wire performance")
    tracks = {t["name"]: t for t in json.loads(file.read_bytes())["tracks"]}
    events = json.dumps(bus["events"], sort_keys=True, separators=(",", ":")).encode()
    if hashlib.sha256(events).hexdigest() != EVENTS[track]:
        raise ValueError("stale wire note events")
    controls = drive(track, bus["events"], tracks)
    start, stop = RANGE[track]
    return [
        (s, controls[k - start] if start <= k < stop else None)
        for k, s in enumerate(base(reel))
    ]


def corner(reel):
    return part(reel, 3, sequence)


def anvil(reel):
    return part(reel, 10, score)


class Fence(Drawbench):
    source = Hunt
    span = RANGE[3]


class Mill(Drawbench):
    source = Station
    span = RANGE[10]


PROGRAM = [(3, 66, 72, corner, Fence), (10, 24, 29, anvil, Mill)]
if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder", type=Path)
    p.add_argument("out", type=Path)
    p.add_argument("--width", type=int, default=1280)
    main(p.parse_args(), PROGRAM, "drawing-526175fa2-inputs.json", rate=14400)
