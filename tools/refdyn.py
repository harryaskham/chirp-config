#!/usr/bin/env python3
"""refdyn: the dynamics of a record, to set a render beside its references (chirp-eco, 11 Dec, for Crooked Wax:
compose/chirpers15/study-dynamics.md). Measured, not heard.

  env -u LD_LIBRARY_PATH OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 tools/refdyn.py OUT.json FILE.wav...

Set OMP_NUM_THREADS=1: without it numpy fanned out to ~14 threads on a loaded machine and one file took >15 min
(1.6 s with it). Per file: tempo, space (quiet frames), per-band hold/gaps/cut-offs, bar-level drops,
darkness (centroid, band shares), timing (deviation from a fitted 16th grid, swing of the off-16ths).
numpy/scipy only; mono, 22.05 kHz, 1024/256 STFT (11.6 ms hop).
"""
import json
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")

import numpy as np
import scipy.io.wavfile as wf
import scipy.ndimage as nd
import scipy.signal as ss

SR = 22050
NFFT, HOP = 1024, 256
FPS = SR / HOP
BANDS = {"sub": (30, 120), "low": (120, 400), "mid": (400, 3000), "high": (3000, 11000)}


def load(p):
    sr, x = wf.read(p, mmap=True)
    if x.dtype.kind == "i":
        x = x.astype(np.float32) / float(np.iinfo(x.dtype).max)
    else:
        x = x.astype(np.float32)
    if x.ndim > 1:
        x = x.mean(1)
    g = np.gcd(SR, sr)
    if sr != SR:
        x = ss.resample_poly(x, SR // g, sr // g).astype(np.float32)
    return x


def db(p):
    return 10 * np.log10(p + 1e-12)


def stft_pow(x):
    n = 1 + (len(x) - NFFT) // HOP
    idx = np.arange(NFFT)[None, :] + HOP * np.arange(n)[:, None]
    w = np.hanning(NFFT).astype(np.float32)
    out = np.empty((n, NFFT // 2 + 1), np.float32)
    for a in range(0, n, 4096):
        out[a:a + 4096] = np.abs(np.fft.rfft(x[idx[a:a + 4096]] * w, axis=1)) ** 2
    return out


def tempo_fit(flux, lo=70, hi=180):
    o = flux - nd.uniform_filter1d(flux, int(FPS))
    o = np.maximum(o, 0)
    ac = np.correlate(o, o, "full")[len(o) - 1:]
    lags = np.arange(len(ac))
    best, bb = 0, 0
    for bpm in np.arange(lo, hi, 0.25):
        L = 60 * FPS / bpm
        s = sum(np.interp(L * k, lags, ac) for k in (1, 2, 4))
        if s > best:
            best, bb = s, bpm
    return bb


def onsets(flux):
    f = flux - nd.uniform_filter1d(flux, int(FPS * 0.5))
    pk, _ = ss.find_peaks(f, distance=max(1, int(0.05 * FPS)))
    if len(pk) == 0:
        return np.array([]), np.array([])
    thr = np.percentile(f[pk], 60)
    pk = pk[f[pk] >= thr]
    # sub-frame refinement (parabolic)
    t = []
    for p in pk:
        if 0 < p < len(f) - 1:
            a, b, c = f[p - 1], f[p], f[p + 1]
            d = 0.5 * (a - c) / (a - 2 * b + c) if (a - 2 * b + c) != 0 else 0
            t.append((p + np.clip(d, -0.5, 0.5)) / FPS)
        else:
            t.append(p / FPS)
    return np.array(t), f[pk]


def grid_stats(t, w, bpm):
    """Refine bpm (+-1.5) by 16th-grid phase coherence; then per-4-bar-window phase; deviations in ms."""
    if len(t) < 32:
        return {}
    best = (0, bpm)
    for b in np.arange(bpm - 1.5, bpm + 1.5, 0.01):
        P = 60 / b / 4
        R = abs(np.sum(w * np.exp(2j * np.pi * t / P))) / np.sum(w)
        if R > best[0]:
            best = (R, b)
    R, b = best
    P = 60 / b / 4
    win = 16 * P * 4  # 4 bars
    dev, odd = [], []
    for a in np.arange(t[0], t[-1], win):
        m = (t >= a) & (t < a + win)
        if m.sum() < 6:
            continue
        ph = np.angle(np.sum(w[m] * np.exp(2j * np.pi * t[m] / P)))
        # grid position k: nearest 16th after removing the window's phase
        g = (t[m] - ph / (2 * np.pi) * P) / P
        k = np.round(g)
        d = (g - k) * P * 1000
        dev += list(d)
        odd += list((k.astype(int) % 2))
    dev, odd = np.array(dev), np.array(odd)
    sw = float(np.median(dev[odd == 1]) - np.median(dev[odd == 0])) if (odd == 1).sum() > 8 and (odd == 0).sum() > 8 else None
    return {"bpm_fit": round(float(b), 2), "grid_R": round(float(R), 3), "dev_med_abs_ms": round(float(np.median(np.abs(dev))), 1),
            "dev_p90_abs_ms": round(float(np.percentile(np.abs(dev), 90)), 1), "offbeat16_late_ms": None if sw is None else round(sw, 1),
            "offbeat16_share": round(float(odd.mean()), 3)}


def analyse(path):
    x = load(path)
    S = stft_pow(x)
    fr = np.fft.rfftfreq(NFFT, 1 / SR)
    full = db(S.sum(1))
    # trim lead-in/tail below -60 dBFS-ish relative to p95
    p95 = np.percentile(full, 95)
    on = np.where(full > p95 - 45)[0]
    S = S[on[0]:on[-1] + 1]
    full = db(S.sum(1))
    p95 = np.percentile(full, 95)
    dur = len(full) / FPS
    res = {"file": path.split("/")[-1], "dur_s": round(dur, 1)}
    res["space_lt12"] = round(float(np.mean(full < p95 - 12)), 3)
    res["space_lt20"] = round(float(np.mean(full < p95 - 20)), 3)
    res["dr_p95_p10"] = round(float(p95 - np.percentile(full, 10)), 1)
    # darkness
    P = S.sum(0)
    res["centroid_hz"] = round(float(np.sum(fr * P) / np.sum(P)), 0)
    cen = (S * fr[None, :]).sum(1) / (S.sum(1) + 1e-12)
    res["centroid_med_hz"] = round(float(np.median(cen[full > p95 - 20])), 0)
    tot = P.sum()
    res["share_sub"] = round(float(P[(fr >= 20) & (fr < 120)].sum() / tot), 3)
    res["share_high3k"] = round(float(P[fr >= 3000].sum() / tot), 4)
    # bands
    B = {}
    for k, (lo, hi) in BANDS.items():
        e = db(S[:, (fr >= lo) & (fr < hi)].sum(1))
        bp95 = np.percentile(e, 95)
        runmax = nd.maximum_filter1d(e, int(FPS))
        hold = np.mean((e > runmax - 6) & (e > bp95 - 20))
        gaps = np.mean(e < bp95 - 20)
        # cut-offs: a fall >= 12 dB within 3 frames (35 ms) from within 10 dB of the 1 s max
        fall = e[:-3] - e[3:]
        cut = (fall >= 12) & (e[:-3] > runmax[:-3] - 10)
        cuts, _ = ss.find_peaks(cut.astype(float), distance=3)
        B[k] = {"e": e, "hold": hold, "gaps": gaps, "cuts_per_min": len(cuts) / (dur / 60), "p95": bp95}
        res[f"{k}_hold"] = round(float(hold), 3)
        res[f"{k}_gaps"] = round(float(gaps), 3)
        res[f"{k}_cuts_min"] = round(float(len(cuts) / (dur / 60)), 1)
    # tempo + timing
    L = np.log1p(np.sqrt(S) * 10)
    flux = np.maximum(np.diff(L, axis=0), 0).sum(1)
    flux = np.concatenate([[0], flux])
    bpm = tempo_fit(flux)
    t, w = onsets(flux)
    g = grid_stats(t, w, bpm)
    res["bpm"] = g.get("bpm_fit", bpm)
    res.update({k: v for k, v in g.items() if k != "bpm_fit"})
    res["onsets_per_beat"] = round(float(len(t) / (dur * res["bpm"] / 60)), 2)
    # beat-level modulation depth per band, bar-level dynamics
    bf = 60 / res["bpm"] * FPS
    nb = int(len(full) / bf)
    for k in BANDS:
        e = B[k]["e"]
        depth = [np.percentile(e[int(i * bf):int((i + 1) * bf)], 90) - np.percentile(e[int(i * bf):int((i + 1) * bf)], 10)
                 for i in range(nb) if int((i + 1) * bf) <= len(e)]
        res[f"{k}_beatdepth_db"] = round(float(np.median(depth)), 1)
    barf = 4 * bf
    nbar = int(len(full) / barf)
    bars = {k: np.array([db(np.mean(10 ** (B[k]["e"][int(i * barf):int((i + 1) * barf)] / 10))) for i in range(nbar)]) for k in BANDS}
    bfull = np.array([db(np.mean(10 ** (full[int(i * barf):int((i + 1) * barf)] / 10))) for i in range(nbar)])
    res["bars"] = nbar
    res["bar_std_db"] = round(float(np.std(bfull)), 2)
    res["drop_bars_6db"] = int(np.sum(bfull < np.median(bfull) - 6))
    for k in ("sub", "high"):
        res[f"{k}_out_bars_12db"] = int(np.sum(bars[k] < np.median(bars[k]) - 12))
    # 4-bar map: letters for bands present (within 9 dB of the band's median bar level)
    m = []
    for i in range(0, nbar, 4):
        s = ""
        for k, c in (("sub", "S"), ("low", "L"), ("mid", "M"), ("high", "H")):
            v = db(np.mean(10 ** (bars[k][i:i + 4] / 10)))
            s += c if v > np.median(bars[k]) - 9 else "."
        m.append(s)
    res["map4"] = " ".join(m)
    return res


if __name__ == "__main__":
    out = []
    for p in sys.argv[2:]:
        r = analyse(p)
        print(json.dumps({k: v for k, v in r.items() if k != "map4"}), flush=True)
        out.append(r)
    json.dump(out, open(sys.argv[1], "w"), indent=1)
