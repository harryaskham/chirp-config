"""ends.py plan|test N: where each finished song is cut so that only its ends are drawn again, and proof that the splice is exact."""

import subprocess, sys, wave
from pathlib import Path

K = Path.home() / ".local/state/chirp-video/take1"
W = Path("album")
W.mkdir(exist_ok=True)
HEAD, TAIL = 168, 204  # 2.8 s out, 3.4 s in
# measured ms a picture on the XTX; songs that carry a state are drawn whole anyway or must be run up to their last shot
MS = {
    1: 45.7,
    2: 32,
    3: 45,
    4: 33.9,
    5: 47.3,
    6: 43.1,
    7: 35.4,
    8: 24.9,
    9: 59,
    10: 75.4,
}


def sh(*a):
    return subprocess.run(
        [str(x) for x in a], check=True, capture_output=True, text=True
    ).stdout


def film(n):
    p = NEW / f"{n:02}n.mp4"
    if p.exists() and p.stat().st_size:
        return p
    c = sorted(K.glob(f"c17b-{n:02}-*.mp4"))
    return next((p for p in c if p.stem.endswith("cut-2")), c[0])


NEW = Path("final")  # a newer full render, not yet installed, wins
SHOT = {
    3: 10880,
    4: 11520,
    8: 13522,
}  # songs with a running simulation: the ending starts at their last shot change, where a small difference in state cannot show


def packets(f):
    return [
        (round(float(a) * 60), "K" in b)
        for a, b in (
            l.split(",")[:2]
            for l in sh(
                "ffprobe",
                "-v",
                "error",
                "-select_streams",
                "v",
                "-show_entries",
                "packet=pts_time,flags",
                "-of",
                "csv=p=0",
                f,
            ).split()
        )
    ]


def wants():  # pictures each song gets in the whole film, so that every song starts on the picture nearest its exact sample
    S = [0]
    for n in range(1, 11):
        with wave.open(
            str(Path.home() / f".local/state/chirp-video/rated/r04/bus{n}/mix.wav")
        ) as w:
            S.append(S[-1] + w.getnframes())
    F = [round(x / 800) for x in S]
    return {n: F[n] - F[n - 1] for n in range(1, 11)}


def cut(n):
    p = packets(film(n))
    N = len(p)
    k = [i for i, b in p if b]
    return (
        N,
        min(i for i in k if i >= HEAD),
        max(i for i in k if i <= min(N - TAIL, SHOT.get(n, N))),
    )


def part(
    src, a, b, out
):  # copy pictures [a,b); a is a key frame, b is a key frame or the end
    sh(
        "ffmpeg",
        "-v",
        "error",
        "-y",
        "-ss",
        f"{a / 60 + 0.004:.6f}",
        "-i",
        src,
        "-map",
        "0:v",
        "-c",
        "copy",
        "-frames:v",
        b - a,
        "-bsf:v",
        "h264_mp4toannexb",
        "-f",
        "mpegts",
        out,
    )


def md5(f, a, n):
    return [
        l.split(",")[-1].strip()
        for l in sh(
            "ffmpeg",
            "-v",
            "error",
            "-threads",
            "1",
            "-ss",
            f"{max(0, a / 60 - 0.004):.6f}",
            "-i",
            f,
            "-map",
            "0:v",
            "-frames:v",
            n,
            "-f",
            "framemd5",
            "-",
        ).splitlines()
        if l[0] != "#"
    ]


if __name__ == "__main__":
    if sys.argv[1] == "plan":
        tot = 0
        for n in range(1, 11):
            N, h, t = cut(n)
            h = 0 if n == 1 else h
            e = 0 if n == 10 else N - t
            ms = (h + e) * MS[n] / 1000
            tot += ms
            print(
                f"{n:2} {film(n).stem[8:]:28} {N:6} pictures  opening 0-{h:<5} ending {t if e else N}-{N}  {h + e:5} to draw, {ms:4.0f} s"
            )
        print(f"all ends {tot / 60:.1f} min of drawing")
    elif sys.argv[1] == "keys":  # where a new full render must allow a cut
        n = int(sys.argv[2])
        N = len(packets(film(n)))
        print(HEAD, min(N - TAIL, SHOT.get(n, N)))
    elif (
        sys.argv[1] == "jobs"
    ):  # one line a job: song, first, one past last, join, seconds
        for n in range(1, 11):
            N, h, t = cut(n)
            N = wants()[n]
            if n > 1:
                print(f"{n:02} 0 {h} head {h * MS[n] / 1000 + 20:.0f}")
            if n < 10:
                print(f"{n:02} {t} {N} tail {(N - t) * MS[n] / 1000 + 45:.0f}")
    else:
        n = int(sys.argv[2])
        f = film(n)
        N, h, t = cut(n)
        parts = []
        for i, (a, b) in enumerate(((0, h), (h, t), (t, N))):
            part(f, a, b, W / f"t{i}.ts")
            parts.append(f"file 't{i}.ts'\nduration {(b - a) / 60:.9f}")
        (W / "t.txt").write_text("\n".join(parts))
        sh(
            "ffmpeg",
            "-v",
            "error",
            "-y",
            "-f",
            "concat",
            "-safe",
            "0",
            "-i",
            W / "t.txt",
            "-c",
            "copy",
            W / "t.mp4",
        )
        p = packets(W / "t.mp4")
        q = packets(f)
        print("pictures", len(p), "of", N, "; times identical:", sorted(p) == sorted(q))
        for name, at in (("opening", h), ("ending", t)):
            print(
                name,
                "splice at",
                at,
                ": 40 decoded pictures across it identical:",
                md5(W / "t.mp4", at - 20, 40) == md5(f, at - 20, 40),
            )
        for x in list(W.glob("t*")):
            x.unlink()
