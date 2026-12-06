#!/usr/bin/env python3
"""Stage generator for chirpers14-t2 v5 ('Polysynths, Lutes & Hand Drums') on z76 pin.
Run ONLY after tools/groove-pin adopts z76 (d52cefdb+) and make_z76_patches.py passes libguard.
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

# S1 (0..56b, 76 bpm 4/4): Theorbo Granular Cloud, CS-80 & Fretless Oud
ev = [
    (0, 8, "D2,A2,D3@0.76"), (8, 8, "C2,G2,C3@0.74"),
    (16, 8, "Bb1,F2,Bb2@0.78"), (24, 8, "A1,E2,A2@0.76"),
    (32, 8, "D2,A2,D3@0.80"), (40, 8, "C2,G2,C3@0.78"),
    (48, 8, "D2,A2,D3@0.76"),
    (300, 12, "D2,A2,D3@0.74"), (312, 12, "D2,A2,D3@0.68"),
]
tracks.append({"name": "granular_theorbo", "gain": "-2.5dB", "pan": -0.14, "patch": ext("granular-theorbo-cloud"), "score": pad(ev)})

ev = [
    (8, 8, "D3,A3,F4@0.74"), (16, 8, "Bb2,F3,D4@0.76"), (24, 8, "A2,E3,C#4@0.78"),
    (32, 8, "D3,A3,F4@0.82"), (40, 8, "C3,G3,E4@0.80"), (48, 8, "D3,A3,F4@0.74"),
    (284, 8, "D3,A3,F4@0.84"), (292, 8, "C3,G3,E4@0.82"),
    (300, 12, "D3,A3,F4@0.74"), (312, 12, "D3,A3,F4@0.68"),
]
tracks.append({
    "name": "analog_cs80", "gain": "-9.5dB", "pan": 0.14,
    "patch": {
        "synth": {
            "layers": [{
                "type": "analog",
                "analog": {
                    "kind": "cs80", "drift": 0.55, "sub": 0.25, "drive": 0.34, "spread": 0.84,
                    "cutoff": {"value": 0.56, "mod": [{"src": "lfo.sw", "amount": 0.32}]},
                    "res": 0.30, "mod_amt": 0.45,
                },
            }],
            "amp": "90ms 0 1 650ms",
            "lfo": {"sw": {"rate": "0.16hz", "wave": "sine"}},
        }
    },
    "score": pad(ev),
})

ev = [
    (4, 2, "D4@0.80"), (6, 2, "F4@0.82"), (8, 2, "G4@0.84"), (10, 2, "A4@0.86"),
    (12, 4, "G4@0.82"), (16, 2, "F4@0.82"), (18, 2, "E4@0.80"), (20, 4, "D4@0.84"),
    (32, 2, "A4@0.86"), (34, 2, "C5@0.88"), (36, 2, "A4@0.84"), (38, 2, "G4@0.82"),
    (40, 4, "F4@0.82"), (44, 4, "D4@0.80"),
    (232, 2, "D4@0.88"), (234, 2, "F4@0.88"), (236, 2, "G4@0.90"), (238, 2, "A4@0.92"),
]
tracks.append({
    "name": "lute_oud", "gain": "-2.0dB", "pan": 0.22,
    "patch": {
        "synth": {
            "layers": [{
                "type": "lute",
                "lute": {
                    "kind": "oud", "body": 0.78, "pluck": 0.68, "courses": 0.80, "spread": 0.72,
                    "bend": {"value": 0.0, "mod": [{"src": "lfo.maq", "amount": 0.55}]},
                    "tremolo": 0.0, "bright": 0.60,
                },
            }],
            "amp": "2ms 0 1 520ms",
            "lfo": {"maq": {"rate": "0.42hz", "wave": "sine"}},
        }
    },
    "score": pad(ev),
})

# S2 (56..116b, 114 bpm 4/4): Analog Polysynth Lab (Prophet-5, OB-Xa, MS-20, Juno) + Cajon/Conga
ev = []
for b in range(56, 112, 8):
    ev.append((b, 4, "D3,A3,F4@0.82"))
    ev.append((b + 4, 4, "C3,G3,E4@0.80"))
ev.append((112, 4, "D3,A3,F4@0.84"))
for b, n, d, v in [(240, "D4", 1, 0.88), (241, "F4", 1, 0.88), (242, "G4", 1, 0.90), (243, "A4", 1, 0.92), (244, "C5", 2, 0.92), (246, "A4", 2, 0.88)]:
    ev.append((b, d, f"{n}@{v}"))
tracks.append({
    "name": "analog_prophet5", "gain": "-9.5dB", "pan": -0.22,
    "patch": {
        "synth": {
            "layers": [{
                "type": "analog",
                "analog": {
                    "kind": "prophet5", "drift": 0.50, "sub": 0.30, "drive": 0.44, "spread": 0.76,
                    "cutoff": {"value": 0.48, "mod": [{"src": "lfo.c", "amount": 0.42}]},
                    "res": 0.36,
                    "mod_amt": {"value": 0.30, "mod": [{"src": "lfo.s", "amount": 0.55}]},
                },
            }],
            "amp": "10ms 0 1 420ms",
            "lfo": {"c": {"rate": "0.24hz", "wave": "sine"}, "s": {"rate": "0.38hz", "wave": "tri"}},
        }
    },
    "score": pad(ev),
})

ev = []
bass_line = ["D2", "D2", "F2", "G2", "A2", "G2", "F2", "E2"]
for b in range(56, 116, 4):
    for j in range(4):
        ev.append((b + j, 0.85, f"{bass_line[(b + j) % len(bass_line)]}@0.84"))
for b in range(232, 300, 4):
    for j in range(4):
        ev.append((b + j, 0.85, f"{bass_line[(b + j) % len(bass_line)]}@0.86"))
tracks.append({"name": "analog_ms20_bass", "gain": "-11.0dB", "pan": 0.0, "patch": ext("analog-ms20"), "score": pad(ev)})

ev = [
    (64, 8, "D4,A4,F5@0.76"), (72, 8, "C4,G4,E5@0.74"),
    (80, 8, "Bb3,F4,D5@0.78"), (88, 8, "A3,E4,C#5@0.78"),
    (96, 8, "D4,A4,F5@0.80"), (104, 12, "C4,G4,E5@0.78"),
    (284, 8, "D4,A4,F5@0.82"), (292, 8, "C4,G4,E5@0.80"),
]
tracks.append({"name": "analog_juno_pad", "gain": "-7.5dB", "pan": 0.24, "patch": ext("analog-juno"), "score": pad(ev)})

ev = [
    (72, 4, "D4,A4@0.76"), (88, 4, "Bb3,F4@0.78"), (104, 4, "A3,E4@0.80"),
    (248, 2, "D4@0.86"), (250, 2, "F4@0.86"), (252, 2, "A4@0.88"), (254, 2, "C5@0.90"),
]
tracks.append({"name": "analog_obxa_brass", "gain": "-10.5dB", "pan": -0.16, "patch": ext("analog-obxa"), "score": pad(ev)})

# Hand percussion rhythm section: Cajon + Conga + Djembe + Darbuka + Udu
ev_cj, ev_cg = [], []
for start_b, end_b in [(56, 116), (232, 300)]:
    for b in range(start_b, end_b, 4):
        ev_cj.append((b, 0.5, "C3@0.88"))
        ev_cj.append((b + 1.0, 0.5, "G3@0.86"))
        ev_cj.append((b + 2.0, 0.5, "C3@0.84"))
        ev_cj.append((b + 2.5, 0.5, "C3@0.76"))
        ev_cj.append((b + 3.0, 0.5, "G3@0.90"))
        ev_cg.append((b + 0.5, 0.5, "D3@0.78"))
        ev_cg.append((b + 1.5, 0.5, "F3@0.82"))
        ev_cg.append((b + 3.5, 0.5, "A3@0.84"))
tracks.append({"name": "handperc_cajon", "gain": "-3.5dB", "pan": -0.12, "patch": ext("handperc-cajon"), "score": pad(ev_cj)})
tracks.append({
    "name": "handperc_conga", "gain": "-3.5dB", "pan": 0.18,
    "patch": {
        "synth": {
            "layers": [{
                "type": "handperc",
                "handperc": {
                    "kind": "conga", "shell": 0.78, "skin": 0.68, "decay": "0.70s", "spread": 0.68,
                    "artic": {"value": 0.35, "mod": [{"src": "lfo.a", "amount": 0.50}]},
                    "hand": 0.14, "snare": 0.0,
                },
            }],
            "amp": "1ms 0 1 380ms",
            "lfo": {"a": {"rate": "0.65hz", "wave": "tri"}},
        }
    },
    "score": pad(ev_cg),
})

# S3 (116..176b, 126 bpm 3/4): Silk Road Lutes & Hand-Drum Circle (Pipa, Balalaika, Shamisen, Djembe, Darbuka)
ev = []
for b, n, d, v in [
    (116, "D4", 3, 0.86), (119, "F4", 1.5, 0.84), (120.5, "G4", 1.5, 0.86),
    (122, "A4", 3, 0.90), (125, "C5", 3, 0.90), (128, "A4", 1.5, 0.84), (129.5, "G4", 1.5, 0.84),
    (131, "F4", 3, 0.86), (134, "D4", 3, 0.84), (140, "A4", 3, 0.90), (143, "D5", 3, 0.92),
    (146, "C5", 1.5, 0.86), (147.5, "A4", 1.5, 0.86), (149, "G4", 3, 0.86), (152, "F4", 3, 0.84),
    (155, "E4", 3, 0.84), (158, "D4", 6, 0.86), (164, "A4", 6, 0.88), (170, "D5", 6, 0.88),
    (256, "D4", 2, 0.90), (258, "F4", 2, 0.90), (260, "A4", 2, 0.92), (262, "D5", 2, 0.92),
]:
    ev.append((b, d, f"{n}@{v}"))
tracks.append({"name": "lute_pipa", "gain": "-3.5dB", "pan": -0.24, "patch": ext("lute-pipa"), "score": pad(ev)})

ev = []
bal = ["D4", "A4", "F4", "D4", "G4", "A4"]
for bar in range(116, 176, 3):
    for j in range(6):
        ev.append((bar + j * 0.5, 0.45, f"{bal[j]}@0.82"))
for j, n in enumerate(["D4", "F4", "A4", "C5", "A4", "G4", "F4", "D4"]):
    ev.append((264 + j, 0.85, f"{n}@0.88"))
tracks.append({"name": "lute_balalaika", "gain": "-7.5dB", "pan": 0.24, "patch": ext("lute-balalaika"), "score": pad(ev)})

ev = []
for bar in range(122, 176, 6):
    ev.append((bar, 1.0, "D3@0.88"))
    ev.append((bar + 1.5, 1.0, "A3@0.86"))
    ev.append((bar + 3.0, 1.0, "G3@0.86"))
    ev.append((bar + 4.5, 1.0, "F3@0.84"))
tracks.append({"name": "lute_shamisen", "gain": "-5.5dB", "pan": 0.0, "patch": ext("lute-shamisen"), "score": pad(ev)})

ev_dj, ev_db = [], []
for bar in range(116, 176, 3):
    ev_dj.append((bar, 0.75, "D2@0.88"))
    ev_dj.append((bar + 1.5, 0.75, "A2@0.82"))
    ev_db.append((bar + 0.5, 0.45, "G3@0.80"))
    ev_db.append((bar + 1.0, 0.45, "D4@0.84"))
    ev_db.append((bar + 2.0, 0.45, "G3@0.78"))
    ev_db.append((bar + 2.5, 0.45, "D4@0.86"))
tracks.append({"name": "handperc_djembe", "gain": "-3.5dB", "pan": -0.14, "patch": ext("handperc-djembe"), "score": pad(ev_dj)})
tracks.append({"name": "handperc_darbuka", "gain": "-4.5dB", "pan": 0.16, "patch": ext("handperc-darbuka"), "score": pad(ev_db)})

# S4 (176..232b, 84 bpm 4/4): Liquid Udu & Granular Cloud Cathedral (reverse, scatter, freeze)
ev = []
for b in range(176, 232, 4):
    ev.append((b, 1.0, "D2@0.86"))
    ev.append((b + 1.5, 1.0, "F2@0.80"))
    ev.append((b + 3.0, 0.75, "A2@0.78"))
tracks.append({
    "name": "handperc_udu", "gain": "-4.0dB", "pan": -0.18,
    "patch": {
        "synth": {
            "layers": [{
                "type": "handperc",
                "handperc": {
                    "kind": "udu", "shell": 0.86, "skin": 0.58, "decay": "0.82s", "spread": 0.72,
                    "artic": 0.22,
                    "hand": {"value": 0.45, "mod": [{"src": "lfo.u", "amount": 0.42}]},
                    "snare": 0.0,
                },
            }],
            "amp": "2ms 0 1 480ms",
            "lfo": {"u": {"rate": "0.35hz", "wave": "sine"}},
        }
    },
    "score": pad(ev),
})

ev = [
    (176, 8, "D4,A4,F5@0.80"), (184, 8, "C4,G4,E5@0.78"),
    (192, 8, "Bb3,F4,D5@0.82"), (200, 8, "A3,E4,C#5@0.80"),
    (208, 8, "D4,A4,F5@0.84"), (216, 8, "G3,D4,B4@0.80"), (224, 8, "A3,E4,C#5@0.82"),
    (272, 4, "D5@0.86"), (276, 4, "A4@0.86"), (280, 4, "D5,A5@0.88"),
]
tracks.append({
    "name": "granular_reverse_juno", "gain": "-6.0dB", "pan": 0.20,
    "patch": {
        "synth": {"layers": [{"type": "analog", "analog": {"kind": "juno", "drift": 0.40, "sub": 0.35, "drive": 0.28, "spread": 0.82, "cutoff": 0.70, "res": 0.28, "mod_amt": 0.45}}], "amp": "45ms 0 1 600ms"},
        "fx": [{"type": "granular", "kind": "reverse", "size": 0.65, "spread": 0.85, "feedback": 0.32, "density": 0.70, "pitch": 0.0, "freeze": 0.0, "mix": 0.56}],
    },
    "score": pad(ev),
})

song = {
    "about": "Polysynths, Lutes & Hand Drums (chirpers14-t2 v5, z76 pin): five contrasting Demo Tape movements showcasing newly landed analog polysynths (5 kinds), plucked world lutes (5 kinds), acoustic hand percussion (5 kinds), and stereo granular cloud FX.",
    "event_stable": True,
    "tempo": [
        {"at": "0b", "bpm": 76, "meter": "4/4"},
        {"at": "56b", "bpm": 114, "meter": "4/4"},
        {"at": "116b", "bpm": 126, "meter": "3/4"},
        {"at": "176b", "bpm": 84, "meter": "4/4"},
        {"at": "232b", "bpm": 116, "meter": "4/4"},
        {"at": "300b", "bpm": 76, "meter": "4/4"},
    ],
    "tail": "4.5s",
    "true_peak": True,
    "loudness": -13.0,
    "master": {
        "fx": [
            "filter kind=hp cutoff=32 q=0.707",
            {"type": "reverb", "decay": "1.9s", "damp": 0.45, "mix": 0.10},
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
