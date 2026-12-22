"""watch.py UNTIL_UNIX: while film.sh draws, stop everything if a thread leaves cores 13-15, the music's reserve drops under 60 s, or its log goes quiet."""

import os, subprocess, sys, time
from pathlib import Path

OK = {13, 14, 15}
S = Path.home() / ".local/state/chirp-eco/sampler/groove-sample-1222.log"
low = 999.0
looks = 0
most = 0
seen = set()


def tree(p):
    out = [p]
    for t in Path(f"/proc/{p}/task").iterdir():
        for c in (t / "children").read_text().split():
            out += tree(int(c))
    return out


def stop(why):
    print(time.strftime("%T", time.gmtime()), "STOP:", why, flush=True)
    subprocess.run(["/dev/shm/take1/stop.sh"])
    sys.exit(1)


started = False
gone = 0
while time.time() < float(sys.argv[1]):
    r = float(S.read_text().splitlines()[-1].split()[3])
    low = min(low, r)
    if r < 60:
        stop(f"music reserve {r} s")
    if time.time() - S.stat().st_mtime > 20:
        stop("playback log is stale")
    for p in subprocess.run(
        ["pgrep", "-f", r"^timeout .*vis-lab/p[0-9]+\.py"],
        capture_output=True,
        text=True,
    ).stdout.split():
        try:
            if time.time() - Path(f"/proc/{p}").stat().st_ctime < 1.5:
                continue
            c = 0
            for q in tree(int(p)):
                if q == int(p):
                    continue
                for t in os.listdir(f"/proc/{q}/task"):
                    c += 1
                    a = os.sched_getaffinity(int(t))
                    if not a <= OK:
                        stop(f"thread {t} allowed on {sorted(a)}")
            looks += 1
            most = max(most, c)
            seen.add(p)
        except (ProcessLookupError, FileNotFoundError):
            pass
    run = (
        subprocess.run(
            ["pgrep", "-f", r"^bash (\./)?film\.sh"], capture_output=True
        ).returncode
        == 0
    )
    started |= run
    gone = 0 if run else gone + 1
    if started and gone > 4:
        break
    time.sleep(1)
print(
    f"watch over: {looks} looks at {len(seen)} renders, up to {most} threads, all on 13-15; lowest music reserve {low:.0f} s",
    flush=True,
)
