import os, re, sys

os.environ["LIBGL_ALWAYS_SOFTWARE"] = "1"
import moderngl
from lab import source

ctx = moderngl.create_context(standalone=True, backend="egl", require=430)
bad = 0
for n in sys.argv[1:]:
    try:
        ctx.compute_shader(source(n))
        print("ok", n)
    except Exception as e:
        bad = 1
        print(
            "BAD", n, *[l for l in str(e).splitlines() if "error" in l][:4], sep="\n  "
        )
sys.exit(bad)
