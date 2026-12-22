"""seam.py: at every splice, is the new picture the same as the old one it replaces? Mean difference in grey levels, beside how much the old film moves from one picture to the next."""

from ends import *
import numpy as np


def pic(f, k):
    b = subprocess.run(
        [
            "ffmpeg",
            "-v",
            "error",
            "-threads",
            "1",
            "-ss",
            f"{max(0, k / 60 - 0.004):.6f}",
            "-i",
            str(f),
            "-frames:v",
            "1",
            "-vf",
            "scale=640:360:flags=area",
            "-f",
            "rawvideo",
            "-pix_fmt",
            "rgb24",
            "-",
        ],
        capture_output=True,
        check=True,
    ).stdout
    return np.frombuffer(b, np.uint8).astype(float)


bad = 0
for n in range(1, 11):
    for a, b, j in pieces(n, "plain" not in sys.argv):
        if not j:
            continue
        e = Path(f"final/{n:02}-{a}.mp4")
        if not e.exists():
            print(n, a, "missing")
            continue
        for name, at, k in (("start", a, 0), ("end", b - 1, b - 1 - a)):
            if (name == "start" and a == 0) or (name == "end" and b >= wants()[n]):
                continue
            old = pic(film(n), at)
            d = np.abs(pic(e, k) - old).mean()
            m = np.abs(pic(film(n), at - 1) - old).mean()
            cut = n in SHOT and name == "start"
            ok = cut or d < max(2.5, 1.2 * m)
            bad += not ok
            print(
                f"{n:2} {name:5} at {at:5}: new against old {d:5.2f}, old film moves {m:5.2f} a picture",
                " at a camera cut" if cut else "",
                "" if ok else "   LOOK AT THIS",
                flush=True,
            )
print("seams to look at:", bad)
