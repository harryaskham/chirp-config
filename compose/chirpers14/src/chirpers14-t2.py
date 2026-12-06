#!/usr/bin/env python3
"""Stage generator for chirpers14-t2 v3 ('Felt, Voices & Reeds') on z74 pin.
Run ONLY after tools/groove-pin adopts z74 (ae2c393a+) and make_z74_patches.py passes libguard.
"""
import pathlib, json, sys

OUT = pathlib.Path.home() / ".config/chirp/songs/chirpers14-t2.yaml"

# Five contrasting movements (total 316 beats, ~205 s):
#   S1:   0..56  (56b,  74 bpm, 4/4) Felt Nocturne & Cloister (piano felt + choir cathedral/whisper + clarinet)
#   S2:  56..116 (60b, 108 bpm, 4/4) Midnight Subtone & Growl (woodwind sax live breath/growl + piano grand + bassoon + tabla)
#   S3: 116..176 (60b, 126 bpm, 3/4) Balkan & Steppe Choir (choir bulgarian + tuvan live whistle sweep + piano prepared + hurdy)
#   S4: 176..232 (56b,  96 bpm, 4/4) Pastoral Chamber & Honkytonk (woodwind oboe + bassoon + piano fortepiano/honkytonk + gregorian)
#   S5: 232..316 (84b, 114->74 bpm, 4/4) Grand, Choir & Reeds Summit (6-way trade-offs quoting t1 M1a + felt/cathedral/bell coda)

TOTAL = 316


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

# ============================================================================
# S1 (0..56b, 74 bpm, 4/4): Felt Nocturne & Cloister
# ============================================================================
# 1. Intimate Felt Piano (S1 + S5 coda)
ev = []
for b, n, d, v in [
    (0, "D3,A3,F4", 4, 0.58), (4, "A4", 2, 0.54), (6, "G4", 2, 0.52),
    (8, "C3,G3,E4", 4, 0.56), (12, "G4", 2, 0.54), (14, "F4", 2, 0.52),
    (16, "Bb2,F3,D4", 4, 0.60), (20, "F4", 2, 0.58), (22, "E4", 2, 0.54),
    (24, "A2,E3,C#4", 4, 0.62), (28, "E4", 4, 0.56),
    (32, "D3,A3,F4", 4, 0.66), (36, "C5", 2, 0.64), (38, "A4", 2, 0.60),
    (40, "C3,G3,E4", 4, 0.64), (44, "G4", 2, 0.60), (46, "F4", 2, 0.58),
    (48, "Bb2,F3,D4", 4, 0.64), (52, "A2,E3,C#4", 4, 0.60),
    # S5 coda (300..316)
    (300, "D3,A3,F4", 8, 0.62), (308, "D3,A3,D4,F4", 8, 0.56),
]:
    ev.append((b, d, f"{n}@{v}"))
tracks.append({"name": "piano_felt", "gain": "-5.5dB", "pan": -0.18, "patch": ext("piano-felt"), "score": pad(ev)})

# 2. Cathedral 6-Singer Choir with live vowel morph (S1 + S5 summit & coda)
ev = []
for b, ch, d, v in [
    (16, "D3,A3,F4", 8, 0.72),
    (24, "C3,G3,E4", 8, 0.70),
    (32, "Bb2,F3,D4", 8, 0.74),
    (40, "A2,E3,C#4", 8, 0.76),
    (48, "D3,A3,F4", 8, 0.72),
    # S5 summit & coda
    (284, "D3,A3,F4", 8, 0.78),
    (292, "C3,G3,E4", 8, 0.76),
    (300, "D3,A3,F4", 16, 0.72),
]:
    ev.append((b, d, f"{ch}@{v}"))
tracks.append({
    "name": "choir_cathedral",
    "gain": "-7.0dB",
    "pan": 0.16,
    "patch": {
        "synth": {
            "layers": [{
                "type": "choir",
                "choir": {
                    "kind": "cathedral",
                    "ensemble": 0.64,
                    "ring": 0.68,
                    "spread": 0.82,
                    "vowel": {"value": 0.25, "mod": [{"src": "lfo.vow", "amount": 0.55}]},
                    "breath": 0.24,
                    "vibrato": 0.42,
                },
            }],
            "amp": "140ms 0 1 700ms",
            "lfo": {"vow": {"rate": "0.14hz", "wave": "sine"}},
        }
    },
    "score": pad(ev),
})

# 3. Spectral Whisper Air-Choir (S1 shimmering veil)
ev = [(24, 16, "D4,A4,F5@0.68"), (40, 16, "C4,G4,E5@0.66"), (300, 16, "D4,A4,F5@0.62")]
tracks.append({"name": "choir_whisper", "gain": "-11.0dB", "pan": 0.0, "patch": ext("choir-whisper"), "score": pad(ev)})

# 4. B-flat Chalumeau Clarinet (S1 lyric + S5 solo trade-off 248..256)
ev = []
for b, n, d, v in [
    (8, "D4", 2, 0.74), (10, "F4", 2, 0.76), (12, "G4", 2, 0.78), (14, "A4", 2, 0.80),
    (16, "C5", 3, 0.82), (19, "A4", 1, 0.74), (20, "G4", 2, 0.74), (22, "F4", 2, 0.72),
    (24, "D4", 4, 0.70),
    # S5 solo trade-off (248..256)
    (248, "D4", 1, 0.82), (249, "F4", 1, 0.84), (250, "G4", 1, 0.86), (251, "A4", 1, 0.88),
    (252, "C5", 1.5, 0.90), (253.5, "A4", 0.5, 0.82), (254, "G4", 1, 0.84), (255, "F4", 1, 0.80),
]:
    ev.append((b, d, f"{n}@{v}"))
tracks.append({"name": "woodwind_clarinet", "gain": "-10.5dB", "pan": 0.24, "patch": ext("woodwind-clarinet"), "score": pad(ev)})

# ============================================================================
# S2 (56..116b, 108 bpm, 4/4): Midnight Subtone & Growl
# ============================================================================
# 5. Concert Grand Piano (S2 comping pp->ff + S5 solo trade-off 232..240 & summit)
ev = []
s2_chords = [
    (0, "D3,F3,A3,C4", 1.5, 0.72), (1.5, "D3,F3,A3,C4", 1.0, 0.62), (3.0, "G3,B3,D4", 1.0, 0.86),
    (4, "C3,E3,G3,B3", 1.5, 0.74), (5.5, "Bb2,D3,F3,A3", 1.5, 0.82), (7.0, "A2,C#3,E3,G3", 1.0, 0.92),
]
for bar in range(0, 56, 8):
    for off, ch, d, v in s2_chords:
        ev.append((56 + bar + off, d, f"{ch}@{v}"))
ev.append((112, 4, "D3,F3,A3,C4@0.88"))
# S5 grand solo trade-off (232..240) + climax (284..300)
for b, n, d, v in [
    (232, "D4", 0.5, 0.90), (232.5, "F4", 0.5, 0.88), (233, "G4", 0.5, 0.92), (233.5, "A4", 0.5, 0.94),
    (234, "C5", 1.0, 0.96), (235, "D5", 1.0, 0.96), (236, "C5", 1.0, 0.90), (237, "A4", 1.0, 0.88),
    (238, "G4", 1.0, 0.90), (239, "F4", 1.0, 0.86),
    (284, "D3,F3,A3,C4", 4, 0.90), (288, "C3,E3,G3,B3", 4, 0.88),
    (292, "Bb2,D3,F3,A3", 4, 0.90), (296, "A2,C#3,E3,G3", 4, 0.92),
]:
    ev.append((b, d, f"{n}@{v}"))
tracks.append({"name": "piano_grand", "gain": "-5.5dB", "pan": -0.22, "patch": ext("piano-grand"), "score": pad(ev)})

# 6. Selmer Tenor Sax with live breath subtone->forte & throat growl (S2 + S5 trade-off 240..248)
ev = []
for b, n, d, v in [
    (60, "D3", 1.5, 0.76), (61.5, "F3", 1.0, 0.80), (62.5, "G3", 1.5, 0.84),
    (64, "A3", 2.0, 0.88), (66, "C4", 1.0, 0.90), (67, "A3", 1.0, 0.84),
    (68, "G3", 1.5, 0.82), (69.5, "F3", 1.0, 0.78), (70.5, "D3", 1.5, 0.76),
    (76, "A3", 1.0, 0.86), (77, "C4", 1.0, 0.90), (78, "D4", 2.0, 0.94),
    (80, "F4", 2.0, 0.96), (82, "D4", 1.0, 0.92), (83, "C4", 1.0, 0.88),
    (84, "A3", 1.5, 0.88), (85.5, "G3", 1.0, 0.84), (86.5, "F3", 1.5, 0.82),
    (92, "D4", 1.0, 0.92), (93, "F4", 1.0, 0.94), (94, "G4", 2.0, 0.96),
    (96, "A4", 2.0, 0.96), (98, "G4", 1.0, 0.90), (99, "F4", 1.0, 0.88),
    (100, "D4", 2.0, 0.90), (102, "C4", 2.0, 0.86), (104, "A3", 4.0, 0.88), (108, "D3", 4.0, 0.82),
    # S5 sax solo trade-off (240..248)
    (240, "D3", 0.75, 0.90), (240.75, "F3", 0.75, 0.92), (241.5, "A3", 1.0, 0.94), (242.5, "C4", 1.5, 0.96),
    (244, "D4", 1.5, 0.96), (245.5, "C4", 0.5, 0.90), (246, "A3", 1.0, 0.92), (247, "G3", 1.0, 0.88),
]:
    ev.append((b, d, f"{n}@{v}"))
tracks.append({
    "name": "woodwind_sax",
    "gain": "-6.0dB",
    "pan": 0.20,
    "patch": {
        "synth": {
            "layers": [{
                "type": "woodwind",
                "woodwind": {
                    "kind": "sax",
                    "reed": 0.68,
                    "keyclick": 0.44,
                    "spread": 0.54,
                    "breath": {"value": 0.35, "mod": [{"src": "lfo.br", "amount": 0.58}]},
                    "growl": {"value": 0.05, "mod": [{"src": "lfo.gr", "amount": 0.65}]},
                    "vibrato": 0.38,
                },
            }],
            "amp": "24ms 0 1 200ms",
            "lfo": {
                "br": {"rate": "0.16hz", "wave": "sine"},
                "gr": {"rate": "0.22hz", "wave": "tri"},
            },
        }
    },
    "score": pad(ev),
})

# 7. Heckel Maple Bassoon (S2 walking bass + S4 counterpoint + S5 bass)
ev = []
walk = ["D2", "F2", "G2", "A2", "C3", "Bb2", "A2", "G2"]
for b in range(56, 116):
    ev.append((b, 0.9, f"{walk[(b - 56) % len(walk)]}@0.82"))
for b in range(176, 232, 2):
    ev.append((b, 1.8, f"{walk[((b - 176) // 2) % len(walk)]}@0.78"))
for b in range(232, 300, 2):
    ev.append((b, 1.8, f"{walk[((b - 232) // 2) % len(walk)]}@0.84"))
tracks.append({"name": "woodwind_bassoon", "gain": "-7.5dB", "pan": -0.28, "patch": ext("woodwind-bassoon"), "score": pad(ev)})

# 8. Tabla Bayan + Dayan pocket (S2 + S5)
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
    "name": "tabla_bayan",
    "gain": "-5.5dB",
    "pan": -0.14,
    "patch": {
        "synth": {
            "layers": [{
                "type": "tabla",
                "tabla": {
                    "drum": "bayan",
                    "stroke": "ge",
                    "syahi": 0.80,
                    "heel": {"value": 0.24, "mod": [{"src": "lfo.heel", "amount": 0.52}]},
                    "bend_semi": 4.2,
                    "shell": 0.70,
                },
            }],
            "amp": "1ms 0 1 280ms",
            "lfo": {"heel": {"rate": "0.42hz", "wave": "sine"}},
        }
    },
    "score": pad(ev_b),
})
tracks.append({
    "name": "tabla_dayan",
    "gain": "-7.5dB",
    "pan": 0.16,
    "patch": {"synth": {"layers": [{"type": "tabla", "tabla": {"drum": "dayan", "stroke": "na", "syahi": 0.88, "slap": 0.58}}], "amp": "1ms 0 1 200ms"}},
    "score": pad(ev_d),
})

# ============================================================================
# S3 (116..176b, 126 bpm, 3/4): Balkan & Steppe Choir + Prepared Piano
# ============================================================================
# 10. Open-Throat Bulgarian Folk Women's Choir (S3 close-interval clusters + S5 trade-off 256..264)
ev = []
bulg_chords = [
    ("D4,E4,A4", 3), ("D4,F4,A4", 3), ("C4,G4,A4", 3), ("D4,E4,A4", 3),
    ("F4,G4,C5", 3), ("E4,A4,B4", 3), ("D4,F4,A4", 3), ("D4,E4,A4", 3),
]
t = 116.0
i = 0
while t < 175.9:
    ch, d = bulg_chords[i % len(bulg_chords)]
    d = min(d, 176.0 - t)
    ev.append((t, d, f"{ch}@0.84"))
    t = round(t + d, 6)
    i += 1
# S5 solo trade-off (256..264)
for b, ch, d, v in [
    (256, "D4,E4,A4", 2, 0.86), (258, "D4,F4,A4", 2, 0.88),
    (260, "C4,G4,C5", 2, 0.90), (262, "D4,E4,A4", 2, 0.88),
]:
    ev.append((b, d, f"{ch}@{v}"))
tracks.append({"name": "choir_bulgarian", "gain": "-7.5dB", "pan": 0.28, "patch": ext("choir-bulgarian"), "score": pad(ev)})

# 11. Tuvan Khoomei/Sygyt Overtone Choir with live 5x..12x whistle sweep (S3)
ev = [(116, 30, "D3@0.88"), (146, 30, "D3@0.88")]
tracks.append({
    "name": "choir_tuvan",
    "gain": "-4.5dB",
    "pan": -0.26,
    "patch": {
        "synth": {
            "layers": [{
                "type": "choir",
                "choir": {
                    "kind": "tuvan",
                    "ensemble": 0.40,
                    "ring": 0.92,
                    "spread": 0.72,
                    "vowel": {"value": 0.12, "mod": [{"src": "lfo.syg", "amount": 0.82}]},
                    "breath": 0.12,
                    "vibrato": 0.14,
                },
            }],
            "amp": "120ms 0 1 500ms",
            "lfo": {"syg": {"rate": "0.24hz", "wave": "tri"}},
        }
    },
    "score": pad(ev),
})

# 12. John Cage Prepared Piano (S3 percussive screw/bolt ostinato + S5 trade-off 264..272)
ev = []
prep = [("D3", 0.5), ("A3", 0.5), ("F4", 0.5), ("C5", 0.5), ("A3", 0.5), ("D4", 0.5)]
for bar in range(116, 176, 3):
    for j, (n, d) in enumerate(prep):
        ev.append((bar + j * 0.5, d, f"{n}@0.88"))
for j, n in enumerate(["D3", "F4", "A3", "C5", "D4", "A3", "G4", "F4", "D3", "A3", "F4", "C5", "D5", "A4", "F4", "D4"]):
    ev.append((264 + j * 0.5, 0.5, f"{n}@0.90"))
tracks.append({"name": "piano_prepared", "gain": "-5.0dB", "pan": -0.06, "patch": ext("piano-prepared"), "score": pad(ev)})

# ============================================================================
# S4 (176..232b, 96 bpm, 4/4): Pastoral Chamber & Honkytonk Contrast
# ============================================================================
# 13. French Conservatoire Oboe (S4 singing pastoral lead + S5 trade-off 272..284)
ev = []
for b, n, d, v in [
    (176, "A4", 2, 0.82), (178, "G4", 1, 0.78), (179, "F4", 1, 0.78),
    (180, "E4", 2, 0.76), (182, "F4", 1, 0.78), (183, "G4", 1, 0.80),
    (184, "A4", 3, 0.84), (187, "C5", 1, 0.86), (188, "D5", 4, 0.88),
    (192, "C5", 2, 0.82), (194, "A4", 2, 0.80), (196, "G4", 2, 0.78), (198, "F4", 2, 0.76),
    (200, "D4", 4, 0.80),
    # S5 oboe trade-off (272..284) + climax
    (272, "D5", 1, 0.88), (273, "C5", 1, 0.86), (274, "A4", 1, 0.86), (275, "G4", 1, 0.84),
    (276, "F4", 1, 0.84), (277, "G4", 1, 0.86), (278, "A4", 2, 0.90),
    (280, "C5", 2, 0.90), (282, "D5", 2, 0.92),
    (284, "D5", 2, 0.86), (286, "F5", 2, 0.88), (288, "G5", 2, 0.88), (290, "A5", 2, 0.90),
    (292, "C5", 2, 0.86), (294, "A4", 2, 0.84), (296, "G4", 2, 0.84), (298, "A4", 2, 0.86),
]:
    ev.append((b, d, f"{n}@{v}"))
tracks.append({"name": "woodwind_oboe", "gain": "-6.0dB", "pan": 0.22, "patch": ext("woodwind-oboe"), "score": pad(ev)})

# 14. Gregorian Monastic Male Schola (S4 bars 1..8)
ev = [
    (176, 8, "D3@0.80"), (184, 8, "F3@0.82"), (192, 8, "G3@0.82"), (200, 8, "D3@0.80"),
]
tracks.append({"name": "choir_gregorian", "gain": "-7.5dB", "pan": -0.24, "patch": ext("choir-gregorian"), "score": pad(ev)})

# 15. Saloon Honky-Tonk Upright Piano (S4 bars 9..14 bright rhythmic jolt into S5!)
ev = []
ht = [(0, "D3,F3,A3", 1, 0.88), (1, "A3,D4,F4", 1, 0.86), (2, "C3,E3,G3", 1, 0.88), (3, "G3,C4,E4", 1, 0.86)]
for bar in range(204, 232, 4):
    for off, ch, d, v in ht:
        ev.append((bar + off, d, f"{ch}@{v}"))
tracks.append({"name": "piano_honkytonk", "gain": "-5.5dB", "pan": 0.14, "patch": ext("piano-honkytonk"), "score": pad(ev)})

# 16. Returning z73 Carillon & B-3 accent in S5 summit & coda
ev_bell = [
    (284, 2, "D5@0.80"), (288, 2, "C5@0.78"), (292, 2, "A4@0.80"), (296, 4, "A4@0.82"),
    (300, 8, "D5@0.76"), (308, 8, "D4@0.72"),
]
tracks.append({"name": "bell_carillon", "gain": "-8.5dB", "pan": -0.30, "patch": ext("bell-carillon"), "score": pad(ev_bell)})

song = {
    "about": "Felt, Voices & Reeds (chirpers14-t2 v3, pin ae2c393a): five contrasting Demo Tape movements showcasing newly landed piano, choir, and woodwind engines alongside returning bell and tabla instruments.",
    "event_stable": True,
    "tempo": [
        {"at": "0b", "bpm": 74, "meter": "4/4"},
        {"at": "56b", "bpm": 108, "meter": "4/4"},
        {"at": "116b", "bpm": 126, "meter": "3/4"},
        {"at": "176b", "bpm": 96, "meter": "4/4"},
        {"at": "232b", "bpm": 114, "meter": "4/4"},
        {"at": "300b", "bpm": 74, "meter": "4/4"},
    ],
    "tail": "4.5s",
    "true_peak": True,
    "loudness": -13.0,
    "master": {
        "fx": [
            "filter kind=hp cutoff=32 q=0.707",
            {"type": "reverb", "decay": "2.2s", "damp": 0.45, "mix": 0.14},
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
