"""join_film.py OUT [--songs 1-10] [--sound N=FILE.wav ...]: opening + body + ending of every song, end to end, over one encode of the mixes laid end to end.
Pictures are copied, never encoded again. Each song starts on the picture nearest its exact sample."""

import argparse, wave
from ends import *

R = Path.home() / ".local/state/chirp-video/rated/r04"
p = argparse.ArgumentParser()
p.add_argument("out", type=Path)
p.add_argument("--songs", default="1-10")
p.add_argument(
    "--plain", action="store_true", help="joins only, changed notes left as they were"
)
p.add_argument(
    "--partly",
    action="store_true",
    help="for tests: use the old pictures where new ones are missing",
)
p.add_argument("--sound", nargs="*", default=[])
a = p.parse_args()
lo, hi = map(int, a.songs.split("-"))
songs = range(lo, hi + 1)
wav = {n: REEL / f"bus{n}/mix.wav" for n in songs} | {
    int(x.split("=")[0]): Path(x.split("=")[1]) for x in a.sound
}
S = [0]
real = {}
for n in songs:
    with wave.open(str(wav[n])) as w, wave.open(str(R / f"bus{n}/mix.wav")) as o:
        assert (
            w.getframerate(),
            w.getnchannels(),
            w.getsampwidth(),
            w.getnframes(),
        ) == (o.getframerate(), o.getnchannels(), o.getsampwidth(), o.getnframes()), (
            n,
            "this mix does not fit its video",
        )
        S.append(S[-1] + w.getnframes())
F = [round(s / 800) for s in S]
lines = []
joined = 0
H = set()
for i, n in enumerate(songs):
    src = film(n)
    want = F[i + 1] - F[i]
    have = 0
    plan = []
    for x, y, j in pieces(n, not a.plain):
        e = Path(f"final/{n:02}-{x}.mp4")
        new = bool(j and e.exists() and e.stat().st_size)
        joined += new
        if j and not new:
            assert a.partly, (n, x, j, "is not drawn yet")
        if new:
            assert len(packets(e)) == y - x, (
                n,
                x,
                "wrong length",
                len(packets(e)),
                y - x,
            )
        if not new:
            y = (
                len(packets(src))
                if y >= want and n == songs[-1]
                else min(y, len(packets(src)))
            )  # an old ending is only ever used whole
        for o, c in parts(
            e if new else src, 0 if new else x, y - x if new else y, W / f"{n:02}-{x}"
        ):
            assert len(packets(o)) == c, (n, x, o)
            have += c
            H |= heads(o)
            plan.append([o, c])
    plan[-1][1] += (
        want - have
    )  # or one fewer: the last picture then stays up a moment longer
    lines += [f"file '{o.name}'\nduration {c / 60:.9f}" for o, c in plan]
    print(
        f"{n:2} from {F[i] / 60:9.4f} s, sound from {S[i] / 48000:9.4f} s, {want} pictures in {len(plan)} pieces, {src.name}",
        flush=True,
    )
assert len(H) == 2, (
    "the pieces need different decoder settings",
    [x.hex()[:60] for x in H],
)
(W / "v.txt").write_text("\n".join(lines))
(W / "a.txt").write_text("\n".join(f"file '{wav[n].resolve()}'" for n in songs))
T = [
    "Kill the Flywheel",
    "Dead Man's Switch",
    "The Hounds Are In",
    "The Bell Foundry",
    "Gravity Knife",
    "Minefield Disco",
    "Black Mass Transit",
    "Nothing Turns",
    "A Thousand Teeth",
    "The Last Machine",
]  # chapter marks, for the player's own menu
(W / "c.txt").write_text(
    ";FFMETADATA1\ntitle=Rated for Violence\nartist=chirpers\n"
    + "".join(
        f"[CHAPTER]\nTIMEBASE=1/48000\nSTART={S[i]}\nEND={S[i + 1]}\ntitle={T[n - 1]}\n"
        for i, n in enumerate(songs)
    )
)
sh(
    "ffmpeg",
    "-v",
    "error",
    "-n",
    "-threads",
    "1",
    "-f",
    "concat",
    "-safe",
    "0",
    "-i",
    W / "v.txt",
    "-f",
    "concat",
    "-safe",
    "0",
    "-i",
    W / "a.txt",
    "-i",
    W / "c.txt",
    "-map_metadata",
    "2",
    "-map_chapters",
    "2",
    "-map",
    "0:v",
    "-map",
    "1:a",
    "-c:v",
    "copy",
    "-c:a",
    "aac",
    "-b:a",
    "256k",
    "-movflags",
    "+faststart",
    a.out,
)
for f in W.glob("*.ts"):
    f.unlink()
q = sorted(packets(a.out))
assert [k for k, _ in q] == list(range(len(q))) and abs(len(q) - F[-1]) <= 1, (
    "a picture is missing or doubled"
)
print(
    len(q),
    "pictures of",
    F[-1],
    "; new pieces used:",
    joined,
    "; bytes",
    a.out.stat().st_size,
    "; worst start error %.1f ms"
    % max(abs(F[i] / 60 - S[i] / 48000) * 1000 for i in range(len(songs))),
)
