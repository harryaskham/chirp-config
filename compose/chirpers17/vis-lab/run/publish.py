"""publish.py NN: one checked song to root and Studio (one copy, hard-linked). Only after Eco has cleared its exact size."""

import hashlib, json, os, shutil, subprocess, sys
from pathlib import Path

os.umask(0o077)
n = int(sys.argv[1])
v = sys.argv[2] if len(sys.argv) > 2 else ""
f = Path(f"final/{n:02}{v}.mp4")
q = json.loads(f.with_suffix(".json").read_text())
assert q["ok"] and q["bytes"] == f.stat().st_size
T = [
    "Kill the Flywheel",
    "Dead Man's Switch",
    "The Hounds Are In",
    "The Bell Foundry",
    "Gravity Knife",
    "Minefield Disco",
    "Black Mass Transit",
    "Nothing Turns",
    "A Thousand Teeth",
    "The Last Machine",
][n - 1]
name = (
    f"c17b-{n:02}-"
    + T.lower().replace(" ", "-").replace("'", "")
    + ("-cut-2" if v == "b" else "")
)
R = Path.home() / ".local/state/chirp-video/take1"
P = Path.home() / ".local/state/chirp-eco/review/proto"
R.mkdir(parents=True, exist_ok=True)
kept, shown = R / f"{name}.mp4", P / f"{name}.mp4"
for t in (kept, shown, shown.with_suffix(".txt")):
    assert not t.exists() and not t.is_symlink(), t
left = shutil.disk_usage(R).free - q["bytes"]
done = sum(
    p.stat().st_size for p in R.glob("c17b-*.mp4") if p.name[5:7] not in ("06", "07")
)
assert left > 32_000_000_000 and (
    n in (6, 7) or q["bytes"] <= 450_000_000 and done + q["bytes"] <= 2_400_000_000
)
print("root after", left, "FLAG ECO: under 60.2 GB" if left < 60_201_000_000 else "")
tmp = R / f".{name}.part"
with f.open("rb") as a, tmp.open("xb") as b:
    shutil.copyfileobj(a, b)
    b.flush()
    os.fsync(b.fileno())
h = [hashlib.file_digest(p.open("rb"), "sha256").hexdigest() for p in (f, tmp)]
assert h[0] == h[1]
tmp.chmod(0o400)
os.rename(tmp, kept)
s = round(q["wanted"] / 60)
shown.with_suffix(".txt").write_text(
    f"Rated for Violence · {T}\nComplete song · {s // 60}:{s % 60:02} · rapid motion and flashing imagery\nchirpers · work in progress · 720p60\n"
)
os.link(kept, shown)
assert shown.stat().st_nlink == 2
(R / f"{name}.json").write_text(json.dumps({**q, "sha256": h[0]}, indent=1))
U = f"https://pocket4.miku-owl.ts.net/studio/proto/{name}.mp4"
c = lambda *x: (
    subprocess.run(
        [
            "curl",
            "-sS",
            "--max-time",
            "12",
            "-o",
            "/dev/null",
            "-w",
            "%{http_code}",
            *x,
            U,
        ],
        capture_output=True,
        text=True,
    ).stdout
)
codes = (
    c("-r", "0-127"),
    c("-r", "0-1023", "-H", "X-Listen-Code: solofury"),
    c("-r", "-1024", "-H", "X-Listen-Code: solofury"),
)
print(name, q["bytes"], h[0][:16], codes, U)
assert codes == ("401", "206", "206")
