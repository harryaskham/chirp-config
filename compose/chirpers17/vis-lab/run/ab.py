import sys
from PIL import Image
import numpy as np

out, *fs = sys.argv[1:]
a = [Image.open(f).convert("RGB") for f in fs]
for v, x in zip(fs, a):
    g = np.asarray(x, float).mean(2)
    m = np.median(
        np.stack(
            [np.roll(np.roll(g, i, 0), j, 1) for i in (-1, 0, 1) for j in (-1, 0, 1)]
        ),
        0,
    )
    print(
        v,
        "speckle",
        round(float(np.abs(g - m).mean()), 3),
        "over 40:",
        int((np.abs(g - m) > 40).sum()),
        "mean",
        round(g.mean(), 2),
    )
s = Image.new("RGB", (1280, 720 * len(a)))
[s.paste(x.resize((1280, 720), 0), (0, 720 * i)) for i, x in enumerate(a)]
s.save(out, quality=92)
