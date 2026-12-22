#!/usr/bin/env python3
"""Bake a Chirp song into a portable control bus (CSV + note events + aligned WAV).
No changes to the song or live engine. Run beside songmap.py. Frame one starts at sample zero.
"""

import argparse
import csv
import hashlib
import json
import subprocess
import tempfile
from pathlib import Path

import numpy as np
import songmap
from scipy.fft import rfft
from scipy.io import wavfile

RATE = 48000
BANDS = {"sub": (24, 90), "body": (90, 400), "bite": (400, 3000), "air": (3000, 16000)}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def probe(song, pin, seed, mid):
    def run(*args):
        return subprocess.check_output(
            [pin, *args, "--rate", str(RATE), "--seed", str(seed), "-f", song],
            cwd=song.parent,
        )

    d = json.loads(run("plan", "--json"))["data"]
    run("render", "-o", mid)
    ppq, tempo, meter, tracks = songmap.read_midi(mid)
    if not tracks or len({m[1:] for m in meter}) != 1:
        raise ValueError("need named MIDI notes and constant meter")
    clock = songmap.Clock(ppq, tempo, meter)
    # MIDI rounds us/beat. Use the original tempo when constant, especially on long songs.
    bpm = d["canonical"].get("tempo")
    if isinstance(bpm, (float, int)) and len(tempo) == 1:
        clock.pts = [(0, 0, 60 / bpm)]

    def sample(tick):
        return round(clock.sec(tick / ppq) * RATE)

    events = {
        name: sorted([sample(a), sample(b), key, vel] for a, b, key, vel in notes)
        for name, notes in tracks.items()
    }
    return {
        "schema": "chirp.bus/1",
        "song": song.stem,
        "source_sha256": digest(song),
        "seed": seed,
        "pin": pin.name,
        "plan": d["plan_hash"],
        "rate": RATE,
        "samples": round(d["seconds"] * RATE),
        "ppq": ppq,
        "beats_per_bar": clock.bar_beats,
        "tempo": clock.pts,
        "event_fields": ["start_sample", "stop_sample", "key", "velocity"],
        "events": events,
    }


def bands(pcm, starts):
    # Bounded batches. Window centred at frame start, not a causal FFT with a block of lag.
    a = pcm.astype(np.float32)
    if a.ndim == 1:
        a = np.column_stack((a, a))
    if pcm.dtype.kind == "i":
        a /= float(1 << (8 * pcm.dtype.itemsize - 1))
    elif pcm.dtype.kind != "f":
        raise ValueError("expected signed or floating-point PCM")
    n = 2048
    mono = np.pad(a.mean(axis=1), n // 2)
    bins = np.fft.rfftfreq(n, 1 / RATE)
    mask = np.array(
        [(bins >= lo) & (bins < hi) for lo, hi in BANDS.values()], np.float32
    )
    window = np.hanning(n).astype(np.float32)
    spectra = []
    for i in range(0, len(starts), 256):
        x = mono[starts[i : i + 256, None] + np.arange(n)]
        spectra.append(abs(rfft(x * window)) / n)
    s = np.concatenate(spectra)
    power = np.sqrt((s * s) @ mask.T)

    def scale(v):
        return np.minimum(1, v / max(0.0001, np.quantile(v, 0.99)))

    out = {"audio." + k: scale(v) for k, v in zip(BANDS, power.T)}
    out["audio.flux"] = scale(
        np.maximum(0, np.diff(s, axis=0, prepend=np.zeros_like(s[:1]))).sum(axis=1)
    )
    ends = np.r_[starts[1:], len(a)]
    lr = np.sqrt(np.add.reduceat(a * a, starts, axis=0) / (ends - starts)[:, None])
    out["audio.pan"] = (lr[:, 1] - lr[:, 0]) / (0.001 + lr.sum(axis=1))
    out["audio.rms"] = np.sqrt((lr * lr).mean(axis=1))
    out["audio.peak"] = np.maximum.reduceat(abs(a).max(axis=1), starts)
    return out


def notes(events, starts, ends):
    # An onset belongs to its containing exposure, even if the note ends before the next frame.
    on, off, key, vel = np.array(events).T
    count = np.searchsorted(on, ends, side="left")
    last = np.maximum(0, count - 1)
    dt = np.where(count > 0, np.maximum(0, starts - on[last]) / RATE, 1e4)
    hit = np.zeros(len(starts))
    ix = np.searchsorted(ends, on, side="right")
    ok = ix < len(starts)
    np.maximum.at(hit, ix[ok], vel[ok] / 127.0)
    gate = np.zeros(len(starts))
    for a, b, v in zip(ix, np.searchsorted(starts, off), vel):
        gate[a:b] = np.maximum(gate[a:b], v / 127.0)
    return {
        "hit": hit,
        "gate": gate,
        "key": np.where(count, key[last], 0),
        "count": count,
        "pulse": vel[last] / 127.0 * np.exp(-dt / 0.078),
    }


def bake(meta, wav, out, fps):
    rate, pcm = wavfile.read(wav)
    total = meta["samples"]
    if rate != RATE or len(pcm) < total or (pcm.ndim == 2 and pcm.shape[1] != 2):
        raise ValueError(
            f"need mono/stereo at {RATE} Hz, >= {total} samples; got {rate}, {pcm.shape}"
        )
    pcm = pcm[:total]
    if RATE % fps:
        raise ValueError("use a whole number of samples per exposure")
    starts = np.arange(0, total, RATE // fps)
    ends = np.r_[starts[1:], total]
    beat, sec, spb = np.array(meta["tempo"]).T
    t = starts / RATE
    i = np.maximum(0, np.searchsorted(sec, t, side="right") - 1)
    beats = beat[i] + (t - sec[i]) / spb[i]
    cols = {
        "frame": np.arange(1, len(t) + 1),
        "sample": starts,
        "beat": beats,
        "bar": beats / meta["beats_per_bar"],
    }
    cols.update(bands(pcm, starts))
    for name, ns in meta["events"].items():
        for k, v in notes(ns, starts, ends).items():
            cols[f"track.{name}.{k}"] = v
    out.mkdir(parents=True, exist_ok=True)
    wavfile.write(out / "mix.wav", rate, pcm)
    with (out / "frames.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(cols)
        w.writerows(zip(*(np.round(x, 7) for x in cols.values())))
    (out / "bus.json").write_text(
        json.dumps(
            dict(meta, fps=fps, frames=len(t), audio_sha256=digest(out / "mix.wav"))
        )
        + "\n"
    )


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("song", type=Path)
    p.add_argument("out", type=Path)
    p.add_argument(
        "--pin",
        type=Path,
        default=Path((Path(__file__).parent / "groove-pin").read_text().strip()),
    )
    p.add_argument(
        "--wav", type=Path, help="matching full render from zero, otherwise render it"
    )
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--fps", type=int, default=60, choices=(24, 25, 30, 48, 50, 60, 120))
    args = p.parse_args()
    song = args.song.resolve()
    with tempfile.TemporaryDirectory() as tmp:
        meta = probe(song, args.pin.resolve(), args.seed, Path(tmp) / "notes.mid")
        audio = args.wav or Path(tmp) / "mix.wav"
        if not args.wav:
            subprocess.run(
                [
                    args.pin.resolve(),
                    "render",
                    "--threads",
                    "4",
                    "--rate",
                    str(RATE),
                    "--seed",
                    str(args.seed),
                    "-f",
                    song,
                    "-o",
                    audio,
                ],
                cwd=song.parent,
                check=True,
            )
        if digest(song) != meta["source_sha256"]:
            raise ValueError("song changed while rendering; use a snapshot")
        bake(meta, audio, args.out, args.fps)
        print(
            meta["song"],
            meta["samples"],
            "samples;",
            len(meta["events"]),
            "voices ->",
            args.out,
        )


if __name__ == "__main__":
    main()
