"""ends.py plan|test N: where each finished song is cut so that only its ends are drawn again, and proof that the splice is exact."""

import os, subprocess, sys, wave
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
        SHOT.get(n) or max(i for i in k if i <= N - TAIL),
    )


def notes(f):
    from collections import Counter
    import json

    return Counter(
        (k, *map(float, x))
        for k, v in json.loads(Path(f).read_text())["events"].items()
        for x in v
    )


def moments(
    old, new
):  # stretches of seconds in which any note was added, taken away or altered; gaps under 3 s are bridged
    a, b = notes(old), notes(new)
    t = sorted((k[1] / 48000, max(k[1], k[2]) / 48000) for k in ((a - b) + (b - a)))
    out = []
    for x, y in t:
        if out and x - out[-1][1] < 3:
            out[-1][1] = max(out[-1][1], y)
        else:
            out.append([x, y])
    return [tuple(x) for x in out]


# What to draw again: every moment whose notes differ between the reel the videos were drawn to (r04) and the one named in REEL.
R04 = Path.home() / ".local/state/chirp-video/rated/r04"
REEL = Path(os.environ.get("REEL") or R04)
CHANGED = (
    {}
    if REEL == R04
    else {
        n: m
        for n in range(1, 11)
        if (m := moments(R04 / f"bus{n}/bus.json", REEL / f"bus{n}/bus.json"))
    }
)
# Shots given a new look since the videos were drawn, from one camera cut to the next: song -> bars. Song 2's stand between crossed polarisers.
LOOKS = {2: [(32, 40), (60, 68), (84, 88), (104, 108), (120, 124)]}
LINGER = 1.0  # a struck thing keeps ringing for a while


def shots(
    n,
):  # pictures where the camera cuts: the only places where old and new pictures may meet, as travel and simulations drift a little with a new mix
    import importlib

    sys.path.insert(0, str(Path.home() / ".config/chirp/compose/chirpers17/vis-lab"))
    m = importlib.import_module(f"p{n:02}")
    from score import Song

    g = Song(Path.home() / ".local/state/chirp-video/rated/r04", n, Path("cache"))
    if n == 10:  # a new machine every four bars of a section
        e = [round(x["start"] / 800) for x in g.cue["sections"]] + [g.frames]
        return {
            a for x, y in zip(e, e[1:]) for a in range(x, y, round(4 * g.bar / 800))
        }
    return {g.frame(x[0]) for x in m.SHOTS}


def pieces(
    n, patch=True
):  # the whole song as (first, one past last, None or the join it is drawn with)
    N, h, t = cut(n)
    w = wants()[n]
    k = [i for i, b in packets(film(n)) if b]
    looks = LOOKS.get(n, []) if patch and not (NEW / f"{n:02}n.mp4").exists() else []
    every = k  # these songs carry nothing over from picture to picture, so any key frame outside the shot will do
    if patch and n in CHANGED:
        c = shots(n)
        k = [
            i for i in k if any(i - d in c for d in range(4))
        ]  # at most three pictures after the cut
    new = []
    if n > 1:
        new.append([0, h, "head"])
    if patch and not (NEW / f"{n:02}n.mp4").exists():
        for a, b in CHANGED.get(n, []):
            lo = max(i for i in k if i <= a * 60)
            up = [i for i in k if i >= (b + LINGER) * 60 and i > lo]
            new.append([lo, min(up) if up else w, "-"])
    if looks:
        from score import Song

        g = Song(R04, n, Path("cache"))
        for a, b in looks:
            a, b = g.frame(a), g.frame(b)
            new.append(
                [
                    max(i for i in every if i <= a - 1),
                    min(i for i in every if i >= b + 1),
                    "-",
                ]
            )
    if n < 10:
        new.append([t, w, "tail"])
    new.sort()
    out = []
    for x in new:  # overlapping stretches are drawn as one
        if out and x[0] <= out[-1][1]:
            out[-1][1] = max(out[-1][1], x[1])
            out[-1][2] = (
                " ".join(sorted({*out[-1][2].split(), *x[2].split()} - {"-"})) or "-"
            )
        else:
            out.append(x)
    whole = []
    at = 0
    for a, b, j in out:
        if a > at:
            whole.append((at, a, None))
        whole.append((a, b, j))
        at = b
    if at < w:
        whole.append((at, w if n < 10 else N, None))
    return whole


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


def parts(
    src, a, b, stem
):  # the same for any b: the few pictures after the last key frame before b are encoded once more, with lab.py's own settings: a phone's decoder expects one set of parameters from start to end
    p = packets(src)
    keys = [k for k, y in p if y]
    assert a in keys or a == 0, (src, a)
    if b in keys or b >= len(p):
        part(src, a, b, Path(f"{stem}.ts"))
        return [(Path(f"{stem}.ts"), b - a)]
    k = max(i for i in keys if i < b)
    part(src, a, k, Path(f"{stem}.ts"))
    x = Path(f"{stem}-x.ts")
    sh(
        "ffmpeg",
        "-v",
        "error",
        "-y",
        "-threads",
        "1",
        "-ss",
        f"{max(0, k / 60 - 0.004):.6f}",
        "-i",
        src,
        "-map",
        "0:v",
        "-frames:v",
        b - k,
        "-c:v",
        "libx264",
        "-preset",
        "veryfast",
        "-crf",
        "19",
        "-maxrate",
        "15M",
        "-bufsize",
        "30M",
        "-threads",
        "1",
        "-colorspace",
        "bt709",
        "-color_primaries",
        "bt709",
        "-color_trc",
        "bt709",
        "-f",
        "mpegts",
        x,
    )
    return [(Path(f"{stem}.ts"), k - a), (x, b - k)]


def heads(f):  # the decoder parameters of one encode (its first seconds say it all)
    import re

    b = subprocess.run(
        [
            "ffmpeg",
            "-v",
            "error",
            "-t",
            "2",
            "-i",
            str(f),
            "-map",
            "0:v",
            "-c",
            "copy",
            *([] if str(f).endswith(".ts") else ["-bsf:v", "h264_mp4toannexb"]),
            "-f",
            "h264",
            "-",
        ],
        capture_output=True,
        check=True,
    ).stdout
    return {
        u.rstrip(b"\0")
        for u in re.split(b"\x00\x00\x01", b)
        if u and u[0] & 31 in (7, 8)
    }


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
    if sys.argv[1] == "changed":
        for n, m in CHANGED.items():
            print(
                n,
                ", ".join(
                    f"{int(a // 60)}:{a % 60:05.2f}-{int(b // 60)}:{b % 60:05.2f}"
                    for a, b in m
                ),
            )
    elif sys.argv[1] == "plan":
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
    ):  # one line a job: song, first, one past last, seconds, joins; `jobs plain` leaves changed notes alone
        for n in range(1, 11):
            for a, b, j in pieces(n, "plain" not in sys.argv):
                if j:
                    print(
                        f"{n:02} {a} {b} {(b - a) * MS[n] * (2.4 if n in LOOKS and j == '-' else 1) / 1000 + (20 if a else 10):.0f} {j}"
                    )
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
