#!/usr/bin/env python3
"""Stage generator for chirpers14-t2 v4 ('Bows, Vectors & Shimmer') on z75 pin.
Run ONLY after tools/groove-pin adopts z75 (89f83b5c+) and make_z75_patches.py passes libguard.
"""
import pathlib, json, sys

OUT = pathlib.Path.home() / ".config/chirp/songs/chirpers14-t2.yaml"
TOTAL = 324


def pad(events, total=TOTAL):
    ev = sorted(events, key=lambda x: x[0])
    out = []
    cur = 0.0
    for s, d, tok in ev:
        gap = round(s - cur, 6)
        assert gap >= -1e-6, f"overlap at {s} (cur={cur}, tok={tok})"
        if gap > 1e-6:
            out.append(f"r/{gap:g}b")
            cur += gap
        if "@" in tok:
            note, vel = tok.split("@", 1)
            out.append(f"{note}/{d:g}b@{vel}")
        else:
            out.append(f"{tok}/{d:g}b")
        cur = round(cur + d, 6)
    rem = round(total - cur, 6)
    assert rem >= -1e-6, f"overflow: cur={cur} > {total}"
    if rem > 1e-6:
        out.append(f"r/{rem:g}b")
    return " ".join(out)


def ext(patch_name, **over):
    d = {"extends": patch_name}
    d.update(over)
    return d


tracks = []

# S1 (0..56b, 72 bpm, 4/4): Eno Shimmer & Sul Tasto
ev = [
    (0, 4, "D3,A3,F4@0.66"), (4, 2, "A4@0.60"), (6, 2, "G4@0.58"),
    (8, 4, "C3,G3,E4@0.64"), (12, 2, "G4@0.60"), (14, 2, "F4@0.58"),
    (16, 4, "Bb2,F3,D4@0.68"), (20, 2, "F4@0.62"), (22, 2, "E4@0.60"),
    (24, 4, "A2,E3,C#4@0.68"), (28, 4, "E4@0.62"),
    (32, 4, "D3,A3,F4@0.72"), (36, 4, "C5@0.66"),
    (40, 4, "C3,G3,E4@0.70"), (44, 4, "A4@0.64"),
    (48, 8, "D3,A3,F4@0.68"),
    (300, 8, "D3,A3,F4@0.68"), (308, 8, "C3,G3,E4@0.64"), (316, 8, "D3,A3,D4,F4@0.60"),
]
tracks.append({"name": "shimmer_eno_piano", "gain": "-3.5dB", "pan": -0.16, "patch": ext("shimmer-eno-piano"), "score": pad(ev)})

ev = [
    (8, 8, "D3,A3,F4@0.72"), (16, 8, "Bb2,F3,D4@0.74"), (24, 8, "A2,E3,C#4@0.76"),
    (32, 8, "D3,A3,F4@0.80"), (40, 8, "C3,G3,E4@0.78"), (48, 8, "D3,A3,F4@0.74"),
    (232, 8, "D3,A3,F4@0.82"), (284, 8, "D3,A3,F4@0.86"), (292, 8, "C3,G3,E4@0.84"),
    (300, 12, "D3,A3,F4@0.76"), (312, 12, "D3,A3,F4@0.68"),
]
tracks.append({
    "name": "strings_symphony",
    "gain": "-5.5dB",
    "pan": 0.14,
    "patch": {
        "synth": {
            "layers": [{
                "type": "strings",
                "strings": {
                    "kind": "symphony",
                    "ensemble": 0.64,
                    "rosin": 0.44,
                    "spread": 0.82,
                    "bow_pos": {"value": 0.16, "mod": [{"src": "lfo.bow", "amount": 0.68}]},
                    "swell": {"value": 0.55, "mod": [{"src": "lfo.sw", "amount": 0.38}]},
                    "vibrato": 0.50,
                },
            }],
            "amp": "130ms 0 1 650ms",
            "lfo": {"bow": {"rate": "0.11hz", "wave": "sine"}, "sw": {"rate": "0.18hz", "wave": "tri"}},
        }
    },
    "score": pad(ev),
})

ev = [(16, 8, "D5@0.68"), (32, 8, "A4@0.70"), (48, 8, "D5@0.68"), (300, 12, "D5@0.64"), (312, 12, "A4@0.58")]
tracks.append({"name": "shimmer_prism_bell", "gain": "-7.5dB", "pan": 0.24, "patch": ext("shimmer-prism-bell"), "score": pad(ev)})

# S2 (56..116b, 112 bpm, 4/4): 2D Vector Joystick Lab + Solina
ev = []
for b in range(56, 112, 8):
    ev.append((b, 4, "D3,A3,F4@0.82"))
    ev.append((b + 4, 4, "C3,G3,E4@0.80"))
ev.append((112, 4, "D3,A3,F4@0.84"))
for b, n, d, v in [
    (240, "D4", 1, 0.88), (241, "F4", 1, 0.88), (242, "G4", 1, 0.90), (243, "A4", 1, 0.92),
    (244, "C5", 2, 0.92), (246, "A4", 1, 0.88), (247, "G4", 1, 0.86),
]:
    ev.append((b, d, f"{n}@{v}"))
tracks.append({
    "name": "vector_prophet",
    "gain": "-7.0dB",
    "pan": -0.22,
    "patch": {
        "synth": {
            "layers": [{
                "type": "vector",
                "vector": {
                    "kind": "prophet",
                    "orbit": 0.40,
                    "rate": 0.45,
                    "res": 0.34,
                    "spread": 0.80,
                    "vx": {"value": 0.50, "mod": [{"src": "lfo.x", "amount": 0.45}]},
                    "vy": {"value": 0.50, "mod": [{"src": "lfo.y", "amount": 0.45}]},
                    "cutoff": {"value": 0.36, "mod": [{"src": "lfo.cut", "amount": 0.52}]},
                },
            }],
            "amp": "30ms 0 1 420ms",
            "lfo": {
                "x": {"rate": "0.24hz", "wave": "sine"},
                "y": {"rate": "0.37hz", "wave": "tri"},
                "cut": {"rate": "0.18hz", "wave": "sine"},
            },
        }
    },
    "score": pad(ev),
})

ev = []
arp = ["D4", "F4", "A4", "C5", "A4", "G4", "F4", "E4"]
for b in range(60, 116, 4):
    for j in range(4):
        ev.append((b + j, 0.85, f"{arp[(b + j) % len(arp)]}@0.84"))
for j, n in enumerate(["D4", "F4", "G4", "A4", "C5", "D5", "C5", "A4"]):
    ev.append((248 + j, 0.9, f"{n}@0.90"))
tracks.append({"name": "vector_ppg", "gain": "-7.5dB", "pan": 0.24, "patch": ext("vector-ppg"), "score": pad(ev)})

ev = [
    (72, 8, "D4,A4,F5@0.74"), (80, 8, "C4,G4,E5@0.72"),
    (88, 8, "Bb3,F4,D5@0.76"), (96, 8, "A3,E4,C#5@0.76"),
    (104, 12, "D4,A4,F5@0.76"), (284, 8, "D4,A4,F5@0.80"), (292, 8, "C4,G4,E5@0.78"),
]
tracks.append({"name": "strings_solina", "gain": "-10.5dB", "pan": 0.0, "patch": ext("strings-solina"), "score": pad(ev)})

ev_b, ev_d = [], []
for start_b, end_b in [(56, 116), (232, 300)]:
    for b in range(start_b, end_b, 4):
        ev_b.append((b, 1.0, "D2@0.86"))
        ev_b.append((b + 1.5, 0.75, "D2@0.76"))
        ev_b.append((b + 2.5, 0.75, "D2@0.80"))
        ev_d.append((b + 0.5, 0.5, "D4@0.74"))
        ev_d.append((b + 1.0, 0.5, "D4@0.86"))
        ev_d.append((b + 2.0, 0.5, "D4@0.76"))
        ev_d.append((b + 3.0, 0.5, "D4@0.88"))
tracks.append({
    "name": "tabla_bayan", "gain": "-5.5dB", "pan": -0.14,
    "patch": {"synth": {"layers": [{"type": "tabla", "tabla": {"drum": "bayan", "stroke": "ge", "syahi": 0.80, "heel": 0.35, "bend_semi": 4.0, "shell": 0.70}}], "amp": "1ms 0 1 280ms"}},
    "score": pad(ev_b),
})
tracks.append({
    "name": "tabla_dayan", "gain": "-7.5dB", "pan": 0.16,
    "patch": {"synth": {"layers": [{"type": "tabla", "tabla": {"drum": "dayan", "stroke": "na", "syahi": 0.88, "slap": 0.58}}], "amp": "1ms 0 1 200ms"}},
    "score": pad(ev_d),
})

# S3 (116..176b, 128 bpm, 3/4): Chamber, Pizzicato & Tremolo Scherzo
ev = []
pizz = ["D3", "A3", "F4", "D4", "A3", "G3"]
for bar in range(116, 176, 3):
    for j in range(6):
        ev.append((bar + j * 0.5, 0.45, f"{pizz[j]}@0.88"))
for j, n in enumerate(["D3", "F3", "A3", "D4", "F4", "A4", "G4", "F4", "D4", "C4", "A3", "G3", "F3", "A3", "D4", "F4"]):
    ev.append((256 + j * 0.5, 0.45, f"{n}@0.90"))
tracks.append({"name": "strings_pizzicato", "gain": "-8.0dB", "pan": -0.22, "patch": ext("strings-pizzicato"), "score": pad(ev)})

ev = []
for b, n, d, v in [
    (122, "D4", 2, 0.82), (124, "F4", 1, 0.80), (125, "G4", 2, 0.84), (127, "A4", 1, 0.84),
    (128, "C5", 3, 0.88), (131, "A4", 1.5, 0.82), (132.5, "G4", 1.5, 0.80), (134, "F4", 3, 0.82),
    (140, "D4", 2, 0.84), (142, "A4", 1, 0.86), (143, "C5", 2, 0.88), (145, "D5", 1, 0.90),
    (146, "F5", 3, 0.90), (149, "D5", 2, 0.84), (151, "C5", 1, 0.82), (152, "A4", 3, 0.84),
    (158, "G4", 3, 0.82), (161, "F4", 3, 0.80), (164, "E4", 3, 0.80), (167, "D4", 6, 0.82),
    (264, "D4", 1, 0.88), (265, "F4", 1, 0.88), (266, "G4", 1, 0.90), (267, "A4", 1, 0.92),
    (268, "C5", 1.5, 0.92), (269.5, "A4", 0.5, 0.86), (270, "G4", 1, 0.88), (271, "F4", 1, 0.84),
]:
    ev.append((b, d, f"{n}@{v}"))
tracks.append({"name": "strings_chamber", "gain": "-8.0dB", "pan": 0.24, "patch": ext("strings-chamber"), "score": pad(ev)})

ev = [(140, 12, "D4,A4,F5@0.76"), (152, 12, "C4,G4,E5@0.78"), (164, 12, "D4,A4,F5@0.80")]
tracks.append({"name": "strings_tremolo", "gain": "-8.5dB", "pan": 0.0, "patch": ext("strings-tremolo"), "score": pad(ev)})

# S4 (176..232b, 84 bpm, 4/4): Aurora Crystal & Sub-Cathedral
ev = [
    (176, 8, "D4,A4,F5@0.76"), (184, 8, "C4,G4,E5@0.74"),
    (192, 8, "Bb3,F4,D5@0.78"), (200, 8, "A3,E4,C#5@0.76"),
    (208, 8, "D4,A4,F5@0.80"), (216, 8, "G3,D4,B4@0.78"), (224, 8, "A3,E4,C#5@0.80"),
    (272, 2, "D5@0.84"), (274, 2, "C5@0.82"), (276, 2, "A4@0.84"), (278, 2, "G4@0.82"),
    (280, 4, "D5,A5@0.86"),
]
tracks.append({"name": "vector_crystal", "gain": "-5.5dB", "pan": 0.20, "patch": ext("vector-crystal"), "score": pad(ev)})

ev = [
    (176, 16, "D3,A3@0.78"), (192, 16, "Bb2,F3@0.80"),
    (208, 12, "G2,D3@0.78"), (220, 12, "A2,E3@0.80"),
]
tracks.append({
    "name": "vector_fairlight_sub", "gain": "-5.5dB", "pan": -0.22,
    "patch": {
        "synth": {"layers": [{"type": "vector", "vector": {"kind": "fairlight", "orbit": 0.55, "rate": 0.28, "res": 0.24, "spread": 0.78, "cutoff": 0.72}}], "amp": "90ms 0 1 650ms"},
        "fx": [{"type": "shimmer", "kind": "sub", "decay": "6.5s", "size": 0.80, "mod_depth": 0.34, "shimmer": 0.76, "tone": 0.62, "mix": 0.56}],
    },
    "score": pad(ev),
})

ev = [
    (184, 4, "A4@0.80"), (188, 4, "G4@0.78"), (192, 4, "F4@0.80"), (196, 4, "D4@0.78"),
    (208, 4, "D5@0.82"), (212, 4, "C5@0.80"), (216, 4, "A4@0.82"), (220, 4, "G4@0.80"),
    (284, 4, "D5@0.84"), (288, 4, "F5@0.86"), (292, 4, "G5@0.86"), (296, 4, "A5@0.88"),
]
tracks.append({
    "name": "vector_wavestation_fifth", "gain": "-7.5dB", "pan": -0.14,
    "patch": {
        "synth": {"layers": [{"type": "vector", "vector": {"kind": "wavestation", "orbit": 0.72, "rate": 0.42, "res": 0.24, "spread": 0.82, "cutoff": 0.82}}], "amp": "55ms 0 1 600ms"},
        "fx": [{"type": "shimmer", "kind": "fifth", "decay": "5.5s", "size": 0.72, "mod_depth": 0.35, "shimmer": 0.68, "tone": 0.74, "mix": 0.48}],
    },
    "score": pad(ev),
})

song = {
    "about": "Bows, Vectors & Shimmer (chirpers14-t2 v4, pin 89f83b5c): five contrasting Demo Tape movements showcasing newly landed strings, 2D vector, and 5-mode FDN shimmer reverb FX alongside returning felt piano, carillon, and tabla.",
    "event_stable": True,
    "tempo": [
        {"at": "0b", "bpm": 72, "meter": "4/4"},
        {"at": "56b", "bpm": 112, "meter": "4/4"},
        {"at": "116b", "bpm": 128, "meter": "3/4"},
        {"at": "176b", "bpm": 84, "meter": "4/4"},
        {"at": "232b", "bpm": 116, "meter": "4/4"},
        {"at": "300b", "bpm": 72, "meter": "4/4"},
    ],
    "tail": "5.5s",
    "true_peak": True,
    "loudness": -13.0,
    "master": {
        "fx": [
            "filter kind=hp cutoff=32 q=0.707",
            {"type": "reverb", "decay": "2.0s", "damp": 0.45, "mix": 0.10},
            "limiter ceiling=-1.3dB",
        ]
    },
    "tracks": tracks,
}

if __name__ == "__main__":
    if "--dry-run" in sys.argv:
        print(f"DRY-RUN OK: {len(tracks)} tracks, {TOTAL} beats")
    else:
        OUT.write_text(json.dumps(song, indent=2) + "\n")
        print(f"Wrote {OUT} ({len(tracks)} tracks, {TOTAL} beats)")
