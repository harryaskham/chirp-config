import sys
from pathlib import Path
from PIL import Image

src = [
    p
    for a in sys.argv[2:]
    for p in (sorted(Path(a).glob("*.png")) if Path(a).is_dir() else [Path(a)])
]
n = len(src)
c = 2 if n <= 4 else 3 if n <= 12 else 4
w = 1536 // c
h = w * 9 // 16
o = Image.new("RGB", (w * c, h * -(-n // c)))
for i, p in enumerate(src):
    o.paste(
        Image.open(p).convert("RGB").resize((w, h), Image.LANCZOS),
        (i % c * w, i // c * h),
    )
o.save(sys.argv[1], quality=92)
