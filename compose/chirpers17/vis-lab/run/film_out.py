"""film_out.py NAME LABEL [join_film options]: assemble the album film straight onto disk, check it, and only then show it in Studio (one copy, hard-linked).
Built and checked in shared memory; with SWAP=1 it then takes the place of the copy already there, which stays untouched until the new one has passed.
Checks: every picture there once; in each song the sound against its mix at three places; old pictures bit-identical to their published video and new ones to their drawn piece, on both sides of every splice."""

import hashlib, json, shutil
from ends import *
import numpy as np

os.umask(0o077)
name, label, opt = sys.argv[1], sys.argv[2], sys.argv[3:]
plain = "--plain" in opt
R = Path.home() / ".local/state/chirp-video/take1"
P = Path.home() / ".local/state/chirp-eco/review/proto"
kept, shown, tmp = R / f"{name}.mp4", P / f"{name}.mp4", Path(f"final/.{name}.mp4")
SWAP = os.environ.get("SWAP") == "1"
for t in (tmp,) if SWAP else (kept, shown, shown.with_suffix(".txt"), tmp):
    assert not t.exists() and not t.is_symlink(), t
assert shutil.disk_usage(R).free - 2_900_000_000 > 32_000_000_000, "disk floor"
wav = {n: REEL / f"bus{n}/mix.wav" for n in range(1, 11)}
if "--sound" in opt:
    wav |= {
        int(x.split("=")[0]): Path(x.split("=")[1])
        for x in opt[opt.index("--sound") + 1 :]
        if "=" in x
    }
try:
    print(
        subprocess.run(
            [sys.executable, "join_film.py", str(tmp), *opt],
            check=True,
            capture_output=True,
            text=True,
        ).stdout,
        end="",
        flush=True,
    )
    size = tmp.stat().st_size
    assert size < 3_000_000_000, size
    w = wants()
    F = {n: sum(w[m] for m in range(1, n)) for n in w}
    S = 0
    worst = 0
    low = 1.0
    same = 0
    report = {}

    def pcm(f, at, sec=4):
        return np.frombuffer(
            subprocess.run(
                [
                    "ffmpeg",
                    "-v",
                    "error",
                    "-threads",
                    "1",
                    "-ss",
                    f"{at:.6f}",
                    "-t",
                    str(sec),
                    "-i",
                    str(f),
                    "-f",
                    "f32le",
                    "-ac",
                    "1",
                    "-ar",
                    "48000",
                    "-",
                ],
                capture_output=True,
                check=True,
            ).stdout,
            "f4",
        )

    for n in w:
        with wave.open(str(wav[n])) as o:
            L = o.getnframes()
        lags = []
        for at in (12, round(L / 96000), round(L / 48000) - 20):
            x, y = pcm(tmp, S / 48000 + at), pcm(wav[n], at)
            m = min(len(x), len(y))
            X, Y = np.fft.rfft(x[:m], 2 * m), np.fft.rfft(y[:m], 2 * m)
            c = np.fft.irfft(X * Y.conj())
            i = int(c.argmax())
            lags.append(i if i < m else i - 2 * m)
            low = min(
                low,
                float(
                    c.max() / np.sqrt((x[:m] ** 2).sum() * (y[:m] ** 2).sum() + 1e-12)
                ),
            )
        worst = max(worst, *map(abs, lags))
        report[n] = {
            "starts_s": round(F[n] / 60, 4),
            "sound_starts_s": round(S / 48000, 4),
            "lag_samples": lags,
        }
        S += L
        for a, b, j in pieces(n, not plain):
            src, off = (Path(f"final/{n:02}-{a}.mp4"), a) if j else (film(n), 0)
            b = min(b, len(packets(src)) + off)
            ks = {k for k, y in packets(src) if y}
            inner = (
                max([k for k in ks if a <= k + off < b] or [0]) + off
            )  # after this the old picture was encoded once more
            for at in {a, max(a, min(inner - 6, b - 6))}:
                assert md5(tmp, F[n] + at, 6) == md5(src, at - off, 6), (
                    n,
                    at,
                    "pictures differ from their source",
                )
                same += 6
    assert worst <= 1 and low > 0.98, (worst, low, report)
    import re

    sets = set()
    splices = 0  # one set of decoder parameters from start to end, looked for on both sides of every splice
    for n in w:
        for a, b, j in pieces(n, not plain):
            t = subprocess.run(
                [
                    "ffmpeg",
                    "-v",
                    "error",
                    "-ss",
                    f"{max(0, (F[n] + a) / 60 - 1.5):.6f}",
                    "-t",
                    "3",
                    "-i",
                    str(tmp),
                    "-map",
                    "0:v",
                    "-c",
                    "copy",
                    "-bsf:v",
                    "h264_mp4toannexb",
                    "-f",
                    "h264",
                    "-",
                ],
                capture_output=True,
                check=True,
            ).stdout
            sets |= {
                u.rstrip(b"\0")
                for u in re.split(b"\x00\x00\x01", t)
                if u and u[0] & 31 in (7, 8)
            }
            splices += 1
    assert len(sets) == 2, [x.hex()[:60] for x in sets]
    with tmp.open("rb") as f:
        h = hashlib.file_digest(f, "sha256").hexdigest()
except BaseException:
    tmp.unlink(missing_ok=True)
    raise
if SWAP:
    for t in (shown, shown.with_suffix(".txt"), kept):
        t.unlink()
part = R / f".{name}.part"
with tmp.open("rb") as x, part.open("xb") as y:
    shutil.copyfileobj(x, y, 1 << 22)
    y.flush()
    os.fsync(y.fileno())
with part.open("rb") as f:
    assert hashlib.file_digest(f, "sha256").hexdigest() == h, (
        "the copy on disk differs; the checked one is still in final/"
    )
part.chmod(0o400)
os.rename(part, kept)
s = round(S / 48000)
shown.with_suffix(".txt").write_text(
    f"Rated for Violence · the whole album\n{label} · {s // 60}:{s % 60:02} · rapid motion and flashing imagery\nchirpers · work in progress · 720p60\n"
)
os.link(kept, shown)
assert shown.stat().st_nlink == 2
tmp.unlink()
(R / f"{name}.json").write_text(
    json.dumps(
        {
            "bytes": size,
            "sha256": h,
            "songs": report,
            "worst_lag_samples": worst,
            "lowest_match": round(low, 4),
            "pictures_compared": same,
            "sound": {n: str(p) for n, p in wav.items()},
        },
        indent=1,
    )
)
U = f"https://pocket4.miku-owl.ts.net/studio/proto/{name}.mp4"
c = lambda *x: (
    subprocess.run(
        [
            "curl",
            "-sS",
            "--max-time",
            "12",
            "-o",
            "/dev/null",
            "-w",
            "%{http_code}",
            *x,
            U,
        ],
        capture_output=True,
        text=True,
    ).stdout
)
print(
    "chapters",
    len(
        json.loads(
            subprocess.run(
                ["ffprobe", "-v", "error", "-show_chapters", "-of", "json", str(kept)],
                capture_output=True,
                check=True,
            ).stdout
        )["chapters"]
    ),
)
print(
    f"{size} bytes, sha256 {h}\nsound at most {worst} samples off, lowest match {low:.4f}; {same} pictures compared, all identical; one set of decoder parameters across {splices} pieces\nroot free {shutil.disk_usage(R).free / 1e9:.2f} GB; links {kept.stat().st_nlink}; gate",
    c("-r", "0-127"),
    c("-r", "0-1023", "-H", "X-Listen-Code: solofury"),
    c("-r", "-1024", "-H", "X-Listen-Code: solofury"),
    U,
)
