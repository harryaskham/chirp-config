"""Watch each GPU render's threads, ffmpeg's included. Any thread allowed or seen outside 12-15 stops that render."""

import os, re, signal, subprocess, time
from pathlib import Path

OK = set(range(12, 16))
END = 1797948660
log = open("/dev/shm/take1/cores.log", "a", buffering=1)


def say(*a):
    print(time.strftime("%T", time.gmtime()), *a, file=log)


def tree(p):
    out = [p]
    for t in Path(f"/proc/{p}/task").iterdir():
        for c in (t / "children").read_text().split():
            out += tree(int(c))
    return out


def find():
    for d in Path("/proc").glob("[0-9]*"):
        try:
            a = (d / "cmdline").read_bytes().decode(errors="replace").split("\0")
        except OSError:
            continue
        if (
            a[0] == "timeout"
            and any(re.search(r"vis-lab/p\d\d\.py$", x) for x in a)
            and any(x.endswith("b.mp4") for x in a)
        ):
            return int(d.name), next(x for x in a if x.endswith(".mp4"))


cur = None
n = 0
most = 0
while time.time() < END + 120:
    f = find()
    if f != cur:
        if cur:
            say(cur[1], "ended; looks", n, "threads up to", most, "all inside 12-15")
        cur = f
        n = most = 0
        t0 = time.time()
        if f:
            say(f[1], "started, group", f[0])
    if f and time.time() - t0 > 1:
        try:
            c = 0
            for p in tree(f[0]):
                for t in os.listdir(f"/proc/{p}/task"):
                    c += 1
                    allow = os.sched_getaffinity(int(t))
                    last = int(
                        Path(f"/proc/{p}/task/{t}/stat")
                        .read_text()
                        .rsplit(")", 1)[1]
                        .split()[36]
                    )
                    if not allow <= OK or last not in OK:
                        say("STRAY", p, t, sorted(allow), last, "-> stopping")
                        os.killpg(f[0], signal.SIGTERM)
                        raise SystemExit
            n += 1
            most = max(most, c)
            if n in (20, 300):
                say(f[1], "looks", n, "threads", c, "all inside 12-15")
        except (ProcessLookupError, FileNotFoundError):
            pass
    time.sleep(0.25)
