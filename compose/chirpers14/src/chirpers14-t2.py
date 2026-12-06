#!/usr/bin/env python3
"""Stage generator for chirpers14-t2 v6 ('Stone, Basses, Perc & Air') on z77 pin.
Run ONLY after tools/groove-pin adopts z77 (495976da+) and make_z77_patches.py passes libguard.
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

# S1 (0..56b, 76 bpm 4/4): Baschet Cristal, Bowed Crotales, Slate Lithophone & Arco Double Bass
ev = [
    (0, 8, "D4,A4@0.72"), (8, 8, "C4,G4@0.70"), (16, 8, "Bb3,F4@0.74"), (24, 8, "A3,E4@0.72"),
    (32, 8, "D4,A4@0.76"), (40, 8, "C4,G4@0.74"), (48, 8, "D4,A4@0.72"),
    (300, 12, "D4,A4@0.72"), (312, 12, "D4,A4@0.66"),
]
tracks.append({"name": "litho_cristal", "gain": "-11.5dB", "pan": -0.18, "patch": ext("litho-cristal"), "score": pad(ev)})

ev = [
    (4, 2, "D4@0.82"), (6, 2, "F4@0.84"), (8, 2, "G4@0.86"), (10, 2, "A4@0.88"),
    (12, 4, "G4@0.82"), (16, 2, "F4@0.84"), (18, 2, "E4@0.82"), (20, 4, "D4@0.86"),
    (32, 2, "A4@0.88"), (34, 2, "C5@0.90"), (36, 2, "A4@0.86"), (38, 2, "G4@0.84"),
    (40, 4, "F4@0.84"), (44, 4, "D4@0.82"),
    (232, 2, "D4@0.90"), (234, 2, "F4@0.90"), (236, 2, "G4@0.92"), (238, 2, "A4@0.92"),
]
tracks.append({"name": "litho_lithophone", "gain": "-2.0dB", "pan": 0.22, "patch": ext("litho-lithophone"), "score": pad(ev)})

ev = [
    (16, 8, "D5@0.76"), (32, 8, "A5@0.78"), (48, 8, "D5@0.74"),
    (300, 12, "D5@0.72"), (312, 12, "A5@0.68"),
]
tracks.append({"name": "litho_crotales", "gain": "-6.0dB", "pan": 0.26, "patch": ext("litho-crotales"), "score": pad(ev)})

ev = [
    (8, 8, "D2@0.82"), (16, 8, "Bb1@0.82"), (24, 8, "A1@0.84"),
    (32, 8, "D2@0.86"), (40, 8, "C2@0.84"), (48, 8, "D2@0.80"),
    (300, 12, "D2@0.80"), (312, 12, "D2@0.72"),
]
tracks.append({
    "name": "upright_arco", "gain": "-7.5dB", "pan": 0.0,
    "patch": {
        "synth": {
            "layers": [{
                "type": "upright",
                "upright": {
                    "kind": "upright", "body": 0.82, "bright": 0.48, "sustain": 0.76, "spread": 0.68,
                    "slap": 0.05, "bend": 0.0,
                    "bow": {"value": 0.55, "mod": [{"src": "lfo.b", "amount": 0.35}]},
                },
            }],
            "amp": "20ms 0 1 500ms",
            "lfo": {"b": {"rate": "0.18hz", "wave": "sine"}},
        }
    },
    "score": pad(ev),
})

# S2 (56..116b, 114 bpm 4/4): Cuban Tres, Jazz Upright / Fretless Mwah & Samba Auxperc (Guiro, Cabasa, Cuica, Vibraslap)
ev = []
walk = ["D2", "F2", "G2", "A2", "C2", "E2", "G2", "A2"]
for b in range(56, 116, 4):
    for j in range(4):
        ev.append((b + j, 0.9, f"{walk[(b + j) % len(walk)]}@0.86"))
for b in range(232, 300, 4):
    for j in range(4):
        ev.append((b + j, 0.9, f"{walk[(b + j) % len(walk)]}@0.88"))
tracks.append({"name": "upright_jazz", "gain": "-5.5dB", "pan": -0.08, "patch": ext("upright-jazz"), "score": pad(ev)})

ev = []
for b, n, d, v in [
    (64, "D3", 2, 0.84), (66, "A3", 2, 0.86), (68, "G3", 2, 0.84), (70, "F3", 2, 0.82),
    (80, "A3", 2, 0.86), (82, "C4", 2, 0.88), (84, "A3", 2, 0.84), (86, "G3", 2, 0.82),
    (96, "D3", 3, 0.86), (99, "F3", 1, 0.84), (100, "G3", 2, 0.86), (102, "A3", 2, 0.88),
    (240, "D3", 2, 0.88), (242, "F3", 2, 0.88), (244, "G3", 2, 0.90), (246, "A3", 2, 0.90),
]:
    ev.append((b, d, f"{n}@{v}"))
tracks.append({
    "name": "upright_fretless", "gain": "-10.5dB", "pan": 0.16,
    "patch": {
        "synth": {
            "layers": [{
                "type": "upright",
                "upright": {
                    "kind": "fretless", "body": 0.72, "bright": 0.68, "sustain": 0.82, "spread": 0.68,
                    "slap": 0.84,
                    "bend": {"value": 0.0, "mod": [{"src": "lfo.fl", "amount": 0.75}]},
                    "bow": 0.0,
                },
            }],
            "amp": "2ms 0 1 550ms",
            "lfo": {"fl": {"rate": "0.45hz", "wave": "sine"}},
        }
    },
    "score": pad(ev),
})

ev = []
guajeo = [("D4", 0.75), ("F4", 0.75), ("A4", 0.5), ("C5", 1.0), ("A4", 1.0)]
for start_b, end_b in [(56, 116), (232, 300)]:
    for b in range(start_b, end_b, 4):
        off = 0.0
        for n, d in guajeo:
            ev.append((b + off, d * 0.9, f"{n}@0.84"))
            off += d
tracks.append({"name": "mandolin_tres", "gain": "-4.0dB", "pan": -0.24, "patch": ext("mandolin-tres"), "score": pad(ev)})

ev_g, ev_cb, ev_cu, ev_vs = [], [], [], []
for start_b, end_b in [(56, 116), (232, 300)]:
    for b in range(start_b, end_b, 4):
        ev_g.append((b, 1.0, "G4@0.82"))
        ev_g.append((b + 1.5, 0.5, "G4@0.78"))
        ev_g.append((b + 2.5, 1.0, "G4@0.84"))
        ev_cb.append((b + 0.5, 0.5, "G4@0.76"))
        ev_cb.append((b + 2.0, 0.5, "G4@0.78"))
        ev_cb.append((b + 3.5, 0.5, "G4@0.80"))
    for b in range(start_b + 8, end_b, 8):
        ev_cu.append((b, 1.0, "G4@0.80"))
        ev_cu.append((b + 1.5, 1.0, "C5@0.84"))
        ev_cu.append((b + 3.0, 1.0, "A4@0.82"))
    for b in range(start_b + 12, end_b, 16):
        ev_vs.append((b, 3.0, "G4@0.88"))
tracks.append({"name": "auxperc_guiro", "gain": "-5.5dB", "pan": 0.24, "patch": ext("auxperc-guiro"), "score": pad(ev_g)})
tracks.append({"name": "auxperc_cabasa", "gain": "-6.0dB", "pan": -0.20, "patch": ext("auxperc-cabasa"), "score": pad(ev_cb)})
tracks.append({
    "name": "auxperc_cuica", "gain": "-8.5dB", "pan": 0.14,
    "patch": {
        "synth": {
            "layers": [{
                "type": "auxperc",
                "auxperc": {
                    "kind": "cuica", "bright": 0.68, "decay": "1.0s", "spread": 0.68,
                    "scrape": 0.85,
                    "bend": {"value": 0.0, "mod": [{"src": "lfo.w", "amount": 4.2}]},
                    "damp": 0.0,
                },
            }],
            "amp": "2ms 0 1 300ms",
            "lfo": {"w": {"rate": "1.4hz", "wave": "sine"}},
        }
    },
    "score": pad(ev_cu),
})
tracks.append({"name": "auxperc_vibraslap", "gain": "-4.0dB", "pan": -0.28, "patch": ext("auxperc-vibraslap"), "score": pad(ev_vs)})

# S3 (116..176b, 128 bpm 3/4): Mandolin F-5, Greek Bouzouki, Andean Charango, Slapbass & Tambourine
ev = []
for b, n, d, v in [
    (116, "D4", 3, 0.86), (119, "F4", 1.5, 0.84), (120.5, "G4", 1.5, 0.86),
    (122, "A4", 3, 0.90), (125, "C5", 3, 0.90), (128, "A4", 1.5, 0.84), (129.5, "G4", 1.5, 0.84),
    (131, "F4", 3, 0.86), (134, "D4", 3, 0.84), (140, "A4", 3, 0.90), (143, "D5", 3, 0.92),
    (146, "C5", 3, 0.88), (149, "A4", 3, 0.86), (152, "G4", 3, 0.86), (155, "F4", 3, 0.84),
    (158, "D4", 6, 0.86), (164, "A4", 6, 0.88), (170, "D5", 6, 0.88),
    (248, "D4", 2, 0.90), (250, "F4", 2, 0.90), (252, "A4", 2, 0.92), (254, "D5", 2, 0.92),
]:
    ev.append((b, d, f"{n}@{v}"))
tracks.append({
    "name": "mandolin_f5", "gain": "-8.0dB", "pan": -0.22,
    "patch": {
        "synth": {
            "layers": [{
                "type": "mandolin",
                "mandolin": {
                    "kind": "mandolin", "body": 0.76, "course": 0.78, "bright": 0.68, "spread": 0.74,
                    "tremolo": {"value": 0.45, "mod": [{"src": "lfo.t", "amount": 0.45}]},
                    "pick": 0.62, "mute": 0.0,
                },
            }],
            "amp": "2ms 0 1 350ms",
            "lfo": {"t": {"rate": "0.28hz", "wave": "sine"}},
        }
    },
    "score": pad(ev),
})

ev = []
for bar in range(116, 176, 6):
    ev.append((bar, 3, "D4,A4,F5@0.80"))
    ev.append((bar + 3, 3, "C4,G4,E5@0.78"))
for j, n in enumerate(["D4", "F4", "A4", "C5", "A4", "G4", "F4", "D4"]):
    ev.append((256 + j, 0.9, f"{n}@0.86"))
tracks.append({"name": "mandolin_bouzouki", "gain": "-8.0dB", "pan": 0.24, "patch": ext("mandolin-bouzouki"), "score": pad(ev)})

ev = []
for bar in range(122, 176, 3):
    ev.append((bar, 1.5, "D4,A4,F5@0.76"))
    ev.append((bar + 1.5, 1.5, "C4,G4,E5@0.74"))
tracks.append({"name": "mandolin_charango", "gain": "-10.5dB", "pan": 0.0, "patch": ext("mandolin-charango"), "score": pad(ev)})

ev_sl, ev_tb = [], []
for bar in range(116, 176, 3):
    ev_sl.append((bar, 1.0, "D2@0.88"))
    ev_sl.append((bar + 1.0, 1.0, "A1@0.82"))
    ev_sl.append((bar + 2.0, 1.0, "G1@0.84"))
    ev_tb.append((bar + 1.0, 0.5, "G4@0.80"))
    ev_tb.append((bar + 2.0, 0.75, "G4@0.86"))
tracks.append({"name": "upright_slap", "gain": "-5.0dB", "pan": -0.06, "patch": ext("upright-slap"), "score": pad(ev_sl)})
tracks.append({"name": "auxperc_tambourine", "gain": "-5.0dB", "pan": 0.20, "patch": ext("auxperc-tambourine"), "score": pad(ev_tb)})

# S4 (176..232b, 84 bpm 4/4): Angklung Bamboo Cloud, Hollow Slitdrum, Gnawa Guimbri, Mariachi Guitarron & Koa Ukulele
ev = [
    (176, 8, "D4,A4@0.78"), (184, 8, "C4,G4@0.76"), (192, 8, "Bb3,F4@0.80"),
    (200, 8, "A3,E4@0.78"), (208, 8, "D4,A4@0.82"), (216, 8, "G3,D4@0.78"), (224, 8, "A3,E4@0.80"),
    (264, 4, "D4,A4@0.82"), (268, 4, "C4,G4@0.80"), (272, 4, "D4,A4@0.84"),
]
tracks.append({"name": "litho_angklung", "gain": "-11.5dB", "pan": 0.22, "patch": ext("litho-angklung"), "score": pad(ev)})

ev_sd, ev_gm, ev_uk = [], [], []
for b in range(176, 232, 4):
    ev_sd.append((b, 1.0, "D3@0.84"))
    ev_sd.append((b + 1.5, 1.0, "A3@0.80"))
    ev_sd.append((b + 3.0, 0.75, "F3@0.82"))
    ev_gm.append((b, 1.5, "D2@0.84"))
    ev_gm.append((b + 2.0, 1.5, "G2@0.82"))
    ev_uk.append((b + 0.5, 1.5, "D4,F4,A4@0.76"))
    ev_uk.append((b + 2.5, 1.5, "C4,E4,G4@0.74"))
tracks.append({"name": "litho_slitdrum", "gain": "-6.5dB", "pan": -0.22, "patch": ext("litho-slitdrum"), "score": pad(ev_sd)})
tracks.append({"name": "upright_guimbri", "gain": "-8.0dB", "pan": 0.06, "patch": ext("upright-guimbri"), "score": pad(ev_gm)})
tracks.append({"name": "mandolin_ukulele", "gain": "-7.5dB", "pan": -0.18, "patch": ext("mandolin-ukulele"), "score": pad(ev_uk)})

ev_gt = [
    (208, 4, "D2@0.84"), (212, 4, "A1@0.82"), (216, 4, "G1@0.84"), (220, 4, "A1@0.84"),
    (224, 4, "D2@0.86"), (228, 4, "A1@0.82"),
    (284, 8, "D2@0.86"), (292, 8, "C2@0.84"),
]
tracks.append({"name": "upright_guitarron", "gain": "-6.5dB", "pan": 0.0, "patch": ext("upright-guitarron"), "score": pad(ev_gt)})

song = {
    "about": "Stone, Basses, Perc & Air (chirpers14-t2 v6, z77 pin): five contrasting Demo Tape movements showcasing newly landed litho idiophones (5 kinds), upright/fretless/world basses (5 kinds), Latin/Samba auxperc (5 kinds), double-course mandolin/folk strings (5 kinds), and 5-topology Aura studio character FX.",
    "event_stable": True,
    "tempo": [
        {"at": "0b", "bpm": 76, "meter": "4/4"},
        {"at": "56b", "bpm": 114, "meter": "4/4"},
        {"at": "116b", "bpm": 128, "meter": "3/4"},
        {"at": "176b", "bpm": 84, "meter": "4/4"},
        {"at": "232b", "bpm": 116, "meter": "4/4"},
        {"at": "300b", "bpm": 76, "meter": "4/4"},
    ],
    "tail": "4.0s",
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
