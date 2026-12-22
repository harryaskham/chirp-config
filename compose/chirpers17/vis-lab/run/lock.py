"""lock.py REEL SUMS.json: is this reel the final soundtrack? Every mix must be as long as the one its video was drawn to, match the approved hashes and its own bus.json, and share the section times."""

import hashlib, json, sys, wave
from ends import R04, moments
from pathlib import Path

R, sums = (
    Path(sys.argv[1]),
    json.loads(Path(sys.argv[2]).read_text()) if len(sys.argv) > 2 else None,
)
bad = 0
old, new = (json.loads((x / "cues.json").read_text())["tracks"] for x in (R04, R))
whole = hashlib.sha256()
want = sums["tracks"] if sums else None
if sums:
    print("list says:", sums.get("status"), sums.get("config_sha"))
for n in range(1, 11):
    with (
        wave.open(str(R / f"bus{n}/mix.wav")) as a,
        wave.open(str(R04 / f"bus{n}/mix.wav")) as b,
    ):
        same = a.getparams()[:4] == b.getparams()[:4]
        raw = a.readframes(a.getnframes())
        pcm = hashlib.sha256(raw).hexdigest()
        whole.update(raw)
        L = a.getnframes()
    bus = json.loads((R / f"bus{n}/bus.json").read_text())
    t = lambda c: [(s["name"], s["start"], s["end"]) for s in c["sections"]]
    checks = {
        "length": same and new[n - 1]["frames"] == L == old[n - 1]["frames"],
        "sections": t(new[n - 1]) == t(old[n - 1]),
        "plan": bus["plan"] == new[n - 1]["plan"],
        "seed 0": bus["seed"] == 0,
        "own hash": bus["audio_sha256"]
        in (
            pcm,
            hashlib.file_digest(
                (R / f"bus{n}/mix.wav").open("rb"), "sha256"
            ).hexdigest(),
        ),
        "approved hash": (pcm, bus["plan"], L)
        == (want[n - 1]["live_sha256"], want[n - 1]["plan"], want[n - 1]["frames"])
        if sums
        else None,
        "csv": (R / f"bus{n}/frames.csv").exists(),
    }
    fail = [k for k, v in checks.items() if v is False]
    bad += bool(fail)
    m = moments(R04 / f"bus{n}/bus.json", R / f"bus{n}/bus.json")
    print(
        f"{n:2} {pcm[:16]} plan {bus['plan']} {'ok' if not fail else 'FAILS ' + ', '.join(fail)}  notes changed: {', '.join(f'{x:.1f}-{y:.1f}' for x, y in m) or 'none'}"
    )
if sums:
    ok = whole.hexdigest() == sums["live_sha256"]
    bad += not ok
    print(
        "whole album",
        whole.hexdigest()[:16],
        "matches the approved one" if ok else "DOES NOT MATCH",
    )
print("ALL TEN FIT" if not bad else f"{bad} DO NOT FIT")
sys.exit(bad > 0)
