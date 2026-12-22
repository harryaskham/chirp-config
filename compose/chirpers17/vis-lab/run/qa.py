"""qa.py NN: picture count, audio lag against the source mix, brightness and movement, plus a contact sheet. One thread."""

import json, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image

n = int(sys.argv[1])
v = sys.argv[2] if len(sys.argv) > 2 else ""
f = Path(f"final/{n:02}{v}.mp4")
R = Path.home() / ".local/state/chirp-video/rated/r04"
WANT = [11676, 11816, 11200, 12000, 11631, 11859, 11700, 14225, 12600, 13200][n - 1]
ff = ["ffmpeg", "-v", "error", "-threads", "1"]
info = json.loads(
    subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_streams", "-of", "json", f]
    )
)["streams"]
v = next(s for s in info if s["codec_type"] == "video")
a = next(s for s in info if s["codec_type"] == "audio")
out = {
    "pictures": int(v["nb_frames"]),
    "wanted": WANT,
    "size": [v["width"], v["height"]],
    "rate": v["r_frame_rate"],
    "video_s": v["duration"],
    "audio_s": a["duration"],
    "bytes": f.stat().st_size,
}


def pcm(p, at, sec=4):
    return np.frombuffer(
        subprocess.check_output(
            [
                *ff,
                "-ss",
                str(at),
                "-t",
                str(sec),
                "-i",
                p,
                "-f",
                "f32le",
                "-ac",
                "1",
                "-ar",
                "48000",
                "-",
            ]
        ),
        "f4",
    )


lag = []
for at in (12, WANT / 120, WANT / 60 - 20):
    x, y = pcm(f, at), pcm(R / f"bus{n}/mix.wav", at)
    m = min(len(x), len(y))
    X, Y = np.fft.rfft(x[:m], 2 * m), np.fft.rfft(y[:m], 2 * m)
    c = np.fft.irfft(X * Y.conj())
    i = int(c.argmax())
    lag.append(i if i < m else i - 2 * m)
    out.setdefault("match", []).append(
        round(
            float(c.max() / np.sqrt((x[:m] ** 2).sum() * (y[:m] ** 2).sum() + 1e-12)), 4
        )
    )
out["lag_samples"] = lag
w, h, k = 480, 270, 24
step = WANT / 60 / k
sheet = Image.new("RGB", (w * 4, h * 6))
prev = None
lum = []
for i in range(k):
    raw = subprocess.check_output(
        [
            *ff,
            "-ss",
            f"{(i + 0.5) * step:.3f}",
            "-i",
            f,
            "-frames:v",
            "1",
            "-vf",
            f"scale={w}:{h}",
            "-f",
            "rawvideo",
            "-pix_fmt",
            "rgb24",
            "-threads",
            "1",
            "-",
        ]
    )
    im = np.frombuffer(raw, "u1").reshape(h, w, 3)
    lum.append(round(float(im.mean()), 1))
    sheet.paste(Image.fromarray(im), (i % 4 * w, i // 4 * h))
sheet.save(f.with_suffix(".jpg"), quality=88)
out["brightness"] = lum
out["last_black_picture_missing"] = out["pictures"] == WANT - 1
out["ok"] = (
    out["pictures"] in (WANT, WANT - 1)
    and max(map(abs, lag)) <= 1
    and abs(float(v["duration"]) - out["pictures"] / 60) < 0.001
    and abs(float(v["duration"]) - float(a["duration"])) < 0.02
    and min(out["match"]) > 0.98
)
f.with_suffix(".json").write_text(json.dumps(out, indent=1))
print(json.dumps(out))
sys.exit(not out["ok"])
