"""Check the encoded apprentice print, not just the frames handed to x264."""

import hashlib
import json
import subprocess as sp
import sys
import wave
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

from flight import RATE, WAV, verify

movie, audio = map(Path, sys.argv[1:])
verify(audio, WAV)
info = json.loads(
    sp.check_output(["ffprobe", "-v", "error", "-show_streams", "-of", "json", movie])
)
v, a = info["streams"]
assert (v["width"], v["height"], v["r_frame_rate"]) == (1280, 720, "24/1")
assert a["channels"] == 2 and int(a["sample_rate"]) == RATE
assert int(v["nb_frames"]) == 540 and float(a["duration"]) == 22.5
cmd = [
    "ffmpeg",
    "-v",
    "error",
    "-xerror",
    "-threads",
    "1",
    "-filter_threads",
    "1",
    "-i",
    movie,
]
raw = sp.check_output(cmd + ["-vn", "-f", "s16le", "-"])
actual = np.frombuffer(raw, "<i2").reshape(-1, 2).astype("f")
with wave.open(str(audio)) as w:
    w.setpos(RATE * 45 // 2)
    ref = np.frombuffer(w.readframes(RATE * 45 // 2), "<i2").reshape(-1, 2).astype("f")
assert len(ref) <= len(actual) < len(ref) + 1024
checks = []
for channel in range(2):
    for pos in range(4800, len(ref) - 16000, 48000):
        d = 2400
        r = ref[pos : pos + 9600, channel].copy()
        s = actual[pos - d : pos + len(r) + d, channel].copy()
        peak = np.correlate(s, r, "valid")
        # Normalise every lag; raw dot products prefer louder bass attacks.
        energy = np.r_[0, np.cumsum(s**2, dtype=np.float64)]
        peak = peak / np.sqrt((r @ r) * (energy[len(r) :] - energy[: -len(r)]))
        lag = int(np.argmax(peak)) - d
        match = peak[d]
        checks.append([lag, round(float(match), 5)])
assert all(abs(x[0]) <= 1 and x[1] > 0.95 for x in checks), checks
n = 0
last = None
motion = []
sheet = Image.new("RGB", (320 * 4, 180 * 6))
indices = [
    1,
    22,
    54,
    84,
    90,
    105,
    140,
    166,
    180,
    200,
    231,
    250,
    269,
    290,
    311,
    325,
    337,
    345,
    351,
    361,
    392,
    431,
    480,
    535,
]
with sp.Popen(
    cmd
    + [
        "-an",
        "-vf",
        "scale=320:180:flags=area",
        "-pix_fmt",
        "rgb24",
        "-f",
        "rawvideo",
        "-",
    ],
    stdout=sp.PIPE,
) as p:
    while raw := p.stdout.read(320 * 180 * 3):
        im = np.frombuffer(raw, "u1").astype("i2")
        if last is not None:
            motion.append(float(np.abs(im - last).mean()))
        if n in indices:
            tile = Image.frombytes("RGB", (320, 180), raw)
            ImageDraw.Draw(tile).text(
                (3, 3), str(n), fill="white", stroke_width=1, stroke_fill="black"
            )
            i = indices.index(n)
            sheet.paste(tile, (320 * (i % 4), 180 * (i // 4)))
        last = im
        n += 1
    assert p.wait() == 0
assert n == 540 and min(motion) > 0
with movie.with_suffix(".jpg").open("xb") as out:
    sheet.save(out, quality=93)
result = {
    "frames": n,
    "audio_checks": checks,
    "picture_delta": list(map(float, np.percentile(motion, [0, 50, 95, 100]))),
    "biggest_cuts": (np.argsort(motion)[-8:] + 1).tolist(),
    "sha256": hashlib.sha256(movie.read_bytes()).hexdigest(),
    "bytes": movie.stat().st_size,
}
print(result)
with movie.with_suffix(".json").open("x") as out:
    json.dump(result, out, indent=1)
