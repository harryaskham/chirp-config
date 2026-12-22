"""Sample-accurate view of one song: every note, plus the finished mix as spectra. Any time, not only frames."""

import json
import wave
from pathlib import Path

import numpy as np

RATE = 48000
STEP = 800
BINS = 128


class Song:
    def __init__(self, root, n, cache=None):
        root = Path(root)
        cues = json.loads((root / "cues.json").read_text())
        self.n, self.cue = n, cues["tracks"][n - 1]
        self.folder = root / f"bus{n}"
        self.bus = json.loads((self.folder / "bus.json").read_text())
        if self.bus["plan"] != self.cue["plan"] or self.bus["seed"] != 0:
            raise ValueError("stale signals")
        self.samples = self.cue["frames"]
        self.frames = (self.samples + STEP - 1) // STEP
        self.bars = self.cue["bars"]
        self.bar = self.samples / self.bars  # constant tempo, whole song = whole bars
        self.beats = self.cue["beats_per_bar"]
        self.events = {}
        for name, rows in self.bus["events"].items():
            a = np.array(sorted(rows), float).reshape(-1, 4)
            self.events[name] = a  # start, end, key, velocity
        self.sections = {}
        for s in self.cue["sections"]:
            self.sections.setdefault(
                s["name"], (s["start"] / self.bar, s["end"] / self.bar)
            )
        self._spectra(cache)

    def _spectra(self, cache):
        cache = (
            Path(cache) / f"spec-{self.bus['audio_sha256'][:16]}.npz" if cache else None
        )
        if cache and cache.exists():
            z = np.load(cache)
            self.spec, self.wave_lo = z["spec"], z["lo"]
            return
        with wave.open(str(self.folder / "mix.wav")) as w:
            pcm = (
                np.frombuffer(w.readframes(self.samples), "<i2").reshape(-1, 2)
                / 32768.0
            )
        size = 4096
        pad = np.pad(pcm, ((size, size), (0, 0)))
        win = np.hanning(size)
        freq = np.fft.rfftfreq(size, 1 / RATE)
        edges = np.geomspace(32, 16000, BINS + 1)
        mid = np.sqrt(edges[1:] * edges[:-1])
        out = np.empty((self.frames, 2, BINS), "f4")
        for lo in range(0, self.frames, 256):
            k = np.arange(lo, min(lo + 256, self.frames))
            at = k[:, None] * STEP + STEP // 2 + size - size // 2 + np.arange(size)
            at = np.minimum(at, len(pad) - 1)
            for c in range(2):
                mag = np.abs(np.fft.rfft(pad[at, c] * win, axis=1)) / (size / 4)
                cs = np.concatenate([np.zeros((len(k), 1)), np.cumsum(mag**2, 1)], 1)
                grid = np.interp(edges, freq, np.arange(len(freq)))
                i = grid.astype(int)
                part = cs[:, i] + (grid - i) * (mag**2)[:, np.minimum(i, len(freq) - 1)]
                band = np.maximum(np.diff(part, axis=1), 1e-14)
                out[lo : lo + len(k), c] = 10 * np.log10(band) + 3.0 * np.log2(
                    mid / 1000
                )
        # 0..1 per song: 50 dB below the 99.7th percentile up to it.
        top = np.percentile(out, 99.7)
        self.spec = np.clip((out - top) / 50 + 1, 0, 1.2).astype("f4")
        mono = pcm.mean(1)
        n = self.frames * 16
        x = np.interp(
            np.arange(n) * 50,
            np.arange(len(mono)),
            np.convolve(mono, np.ones(50) / 50, "same"),
        )
        self.wave_lo = x.astype("f4")
        if cache:
            np.savez(cache, spec=self.spec, lo=self.wave_lo)

    # --- clocks
    def at(self, bar):
        return bar * self.bar

    def frame(self, bar):
        return min(self.frames - 1, round(bar * self.bar / STEP))

    # --- notes
    def hits(self, *names, keys=None):
        rows = [self.events[n] for n in names if n in self.events]
        if len(rows) != len(names):
            raise KeyError([n for n in names if n not in self.events])
        a = np.concatenate(rows)
        if keys:
            a = a[(a[:, 2] >= keys[0]) & (a[:, 2] <= keys[1])]
        a = a[np.argsort(a[:, 0], kind="stable")]
        return a

    def pulse(self, hits, t, decay, attack=0.004):
        """Loudest recent strike, exponential release in seconds. t in samples (array)."""
        t = np.atleast_1d(np.asarray(t, float))
        out = np.zeros(len(t))
        start, vel = hits[:, 0], hits[:, 3] / 127
        last = np.searchsorted(start, t, "right")
        for back in range(1, 7):
            j = last - back
            ok = j >= 0
            dt = (t[ok] - start[j[ok]]) / RATE
            out[ok] = np.maximum(
                out[ok],
                vel[j[ok]] * np.exp(-dt / decay) * np.minimum(1, dt / attack + 0.25),
            )
        return out

    def drive(self, hits, t, glide):
        """Monotone clock advanced by each strike, eased over `glide` seconds."""
        t = np.atleast_1d(np.asarray(t, float))
        start, vel = hits[:, 0], hits[:, 3] / 127
        done = np.searchsorted(start, t - 9 * glide * RATE, "right")
        total = np.concatenate([[0], np.cumsum(vel)])
        out = total[done]
        last = np.searchsorted(start, t, "right")
        for i in np.nonzero(last > done)[0]:
            s = slice(done[i], last[i])
            x = (t[i] - start[s]) / RATE / glide
            out[i] += np.sum(vel[s] * (1 - (1 + x) * np.exp(-x)))
        return out

    def latest(self, hits, t):
        """(seconds since strike, seconds since release, key, velocity, index) of the newest note."""
        t = np.atleast_1d(np.asarray(t, float))
        j = np.searchsorted(hits[:, 0], t, "right") - 1
        h = hits[np.maximum(j, 0)]
        age = np.where(j >= 0, (t - h[:, 0]) / RATE, 1e3)
        off = np.where(j >= 0, (t - h[:, 1]) / RATE, 1e3)
        return age, off, h[:, 2], h[:, 3] / 127 * (j >= 0), j

    def level(self, lo, hi, t, smooth=0.0):
        """Mean of the mix spectrum between two frequencies, optionally held with a slow release."""
        edges = np.geomspace(32, 16000, BINS + 1)
        a, b = np.searchsorted(edges, [lo, hi])
        x = self.spec[:, :, a : max(b, a + 1)].mean((1, 2))
        if smooth:
            k, y = np.exp(-1 / 60 / smooth), x.copy()
            for i in range(1, len(y)):
                y[i] = max(y[i], y[i - 1] * k)
            x = y
        return np.interp(np.atleast_1d(t) / STEP - 0.5, np.arange(self.frames), x)
