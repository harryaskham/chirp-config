"""tile.py OUT.jpg COLS WIDTH DIR...: stills side by side, in order."""

import sys
from PIL import Image
from pathlib import Path

out, cols, W = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
H = W * 9 // 16
ps = [p for d in sys.argv[4:] for p in sorted(Path(d).glob("*.png"))]
o = Image.new("RGB", (W * cols, H * -(-len(ps) // cols)))
for i, p in enumerate(ps):
    o.paste(
        Image.open(p).convert("RGB").resize((W, H), Image.LANCZOS),
        (i % cols * W, i // cols * H),
    )
o.save(out, quality=90)
