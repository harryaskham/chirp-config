"""pulse.py: does the picture move when the music does? Frame-to-frame change against note times, at shifts of -12..+12 pictures."""

import subprocess, sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path.home() / ".config/chirp/compose/chirpers17/vis-lab"))
from score import Song

R = Path.home() / ".local/state/chirp-video/rated/r04"
K = Path.home() / ".local/state/chirp-video/take1"
W, H = 96, 54


def film(n, v):
    f = Path(f"final/{n:02}{v}.mp4")
    return f if f.exists() and f.stat().st_size else next(K.glob(f"c17b-{n:02}-*.mp4"))


for a in sys.argv[1:]:
    n = int(a[:2])
    f = film(n, a[2:])
    c = f"cache/move{a}.npy"
    if Path(c).exists():
        m = np.load(c)
    else:
        p = subprocess.Popen(
            [
                "ffmpeg",
                "-v",
                "error",
                "-threads",
                "1",
                "-skip_loop_filter",
                "all",
                "-i",
                f,
                "-vf",
                f"scale={W}:{H}:flags=area",
                "-f",
                "rawvideo",
                "-pix_fmt",
                "gray",
                "-",
            ],
            stdout=subprocess.PIPE,
        )
        prev = None
        m = []
        while len(b := p.stdout.read(W * H)) == W * H:
            x = np.frombuffer(b, np.uint8).astype("f4")
            m.append(0.0 if prev is None else float(np.abs(x - prev).mean()))
            prev = x
        m = np.array(m)
        np.save(c, m)
    s = Song(R, n, Path("cache"))
    N = len(m)
    cuts = m > np.quantile(m, 0.995)
    y = np.log1p(m)
    y[cuts] = np.median(y)
    y = y - np.convolve(np.pad(y, 30, "edge"), np.ones(61) / 61, "valid")
    y /= y.std()
    ev = np.unique(
        np.concatenate(
            [np.asarray(s.hits(v))[:, 0] for v in s.events if len(s.hits(v))]
        )
        // 800
    ).astype(int)
    ev = ev[(ev > 15) & (ev < N - 15)]
    r = np.array([y[ev + k].mean() for k in range(-12, 13)])
    b = int(r.argmax()) - 12
    rng = np.random.default_rng(1)
    null = max(
        np.array([y[(ev + q) % N][...].mean() for q in rng.integers(40, N - 40, 200)])
    )
    print(
        f"{a:4} {f.name:38} notes {len(ev):5}  strongest at {b:+d} pictures ({b * 1000 / 60:+.0f} ms)  rise {r.max():.2f}  best of 200 random shifts {null:.2f}",
        flush=True,
    )
