"""assemble.py OUT [NN=suffix ...]: the ten songs end to end. Pictures are copied, sound is one encode of the source mixes laid end to end."""

import json, subprocess, sys, wave
from pathlib import Path

R = Path.home() / ".local/state/chirp-video/rated/r04"
K = Path.home() / ".local/state/chirp-video/take1"
W = Path("album")
W.mkdir(exist_ok=True)
out = Path(sys.argv[1])
pick = dict(x.split("=") for x in sys.argv[2:])
S = [0]
for n in range(1, 11):
    with wave.open(str(R / f"bus{n}/mix.wav")) as w:
        assert w.getframerate() == 48000
        S.append(S[-1] + w.getnframes())
F = [round(s / 800) for s in S]
lst = []
for n in range(1, 11):
    src = [
        p
        for p in K.glob(f"c17b-{n:02}-*.mp4")
        if p.stem.endswith("-cut-2") == (pick.get(f"{n:02}") == "b")
    ]
    assert len(src) == 1, (n, src)
    want = F[n] - F[n - 1]
    have = int(
        subprocess.check_output(
            [
                "ffprobe",
                "-v",
                "error",
                "-select_streams",
                "v",
                "-show_entries",
                "stream=nb_frames",
                "-of",
                "csv=p=0",
                src[0],
            ]
        )
    )
    part = W / f"{n:02}.mp4"
    part.unlink(missing_ok=True)
    subprocess.check_call(
        [
            "ffmpeg",
            "-v",
            "error",
            "-threads",
            "1",
            "-i",
            src[0],
            "-map",
            "0:v",
            "-c",
            "copy",
            "-frames:v",
            str(min(want, have)),
            "-video_track_timescale",
            "60000",
            part,
        ]
    )
    got = int(
        subprocess.check_output(
            [
                "ffprobe",
                "-v",
                "error",
                "-count_packets",
                "-select_streams",
                "v",
                "-show_entries",
                "stream=nb_read_packets",
                "-of",
                "csv=p=0",
                part,
            ]
        )
    )
    # The list states each length, so a short part leaves the last picture up instead of pulling the next song early.
    lst.append(f"file '{part.name}'\nduration {want / 60:.9f}")
    print(
        n,
        src[0].name,
        "pictures",
        got,
        "of",
        want,
        "starts",
        f"{F[n - 1] / 60:.4f}s",
        "sound",
        f"{S[n - 1] / 48000:.4f}s",
    )
(W / "video.txt").write_text("\n".join(lst))
(W / "audio.txt").write_text(
    "\n".join(f"file '{R}/bus{n}/mix.wav'" for n in range(1, 11))
)
subprocess.check_call(
    [
        "ffmpeg",
        "-v",
        "error",
        "-threads",
        "1",
        "-f",
        "concat",
        "-safe",
        "0",
        "-i",
        W / "video.txt",
        "-f",
        "concat",
        "-safe",
        "0",
        "-i",
        W / "audio.txt",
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
        out,
    ]
)
print(
    subprocess.check_output(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "stream=codec_type,nb_frames,duration",
            "-of",
            "csv=p=0",
            out,
        ],
        text=True,
    ),
    out.stat().st_size,
    "worst start offset ms",
    max(abs(F[i] / 60 - S[i] / 48000) * 1000 for i in range(10)),
)
