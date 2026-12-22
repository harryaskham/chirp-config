"""look.py FILE OUT.jpg COLS N [from to]: N stills spread evenly over a video (or between two pictures)."""

import io, subprocess, sys
from PIL import Image
from ends import packets

f, out, cols, n = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
a, b = (
    (int(sys.argv[5]), int(sys.argv[6])) if len(sys.argv) > 6 else (0, len(packets(f)))
)
W = 1536 // cols
H = W * 9 // 16
o = Image.new("RGB", (W * cols, H * -(-n // cols)))
for i in range(n):
    k = a + int((i + 0.5) * (b - a) / n)
    r = subprocess.run(
        [
            "ffmpeg",
            "-v",
            "error",
            "-threads",
            "1",
            "-ss",
            f"{max(0, k / 60 - 0.004):.6f}",
            "-i",
            f,
            "-frames:v",
            "1",
            "-vf",
            f"scale={W}:{H}",
            "-f",
            "image2pipe",
            "-c:v",
            "png",
            "-",
        ],
        capture_output=True,
        check=True,
    ).stdout
    o.paste(Image.open(io.BytesIO(r)), (i % cols * W, i // cols * H))
o.save(out, quality=88)
