#!/usr/bin/env python3
"""Stage generator for chirpers14-t2 v2 ('Tonewheel, Tape & Belfry') on z73 pin.
Run ONLY after tools/groove-pin adopts z73 (388d563b+) and make_z73_patches.py passes libguard.
"""
import pathlib, json

OUT = pathlib.Path.home() / ".config/chirp/songs/chirpers14-t2.yaml"

# Section layout (total 300 beats):
#   S1:   0..48  (48b, 76 bpm, 4/4)  Belfry & Tape Prelude (bell church/carillon + tron flute/choir)
#   S2:  48..108 (60b, 118 bpm, 3/4) Bourree & Chien Courtyard (hurdy vielle/nyckelharpa/tromba)
#   S3: 108..172 (64b, 104 bpm, 4/4) Tonewheel & Leslie Pocket (wheel B-3 Jimmy/Gospel + Vox + tabla)
#   S4: 172..220 (48b, 74 bpm, 4/4)  Polyphon & Bowed Nocturne (bell polyphon + tron violins + waterphone + shakuhachi)
#   S5: 220..300 (80b, 116 bpm, 4/4) Tonewheel, Bronze & Tape Summit (trade-offs quoting t1 M1a + belfry coda)

TOTAL = 300


def pad(events, total=TOTAL):
    """Build exact-beat chirp score string from list of (start_beat, dur_beat, token)."""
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
# S1 (0..48b): Belfry & Tape Prelude
# ============================================================================
# 1. Swinging English Church Bourdon (S1 + S5 coda)
ev = []
for b, n, d, v in [
    (0, "D3", 8, 0.78),
    (8, "A2", 8, 0.74),
    (16, "C3", 8, 0.76),
    (24, "D3", 8, 0.80),
    (32, "G2", 8, 0.76),
    (40, "A2", 8, 0.78),
    # S5 coda toll
    (284, "D3", 8, 0.80),
    (292, "D3", 8, 0.74),
]:
    ev.append((b, d, f"{n}@{v}"))
tracks.append({
    "name": "bell_church",
    "gain": -7.0,
    "pan": -0.22,
    "patch": ext("bell-church"),
    "score": pad(ev),
})

# 2. Flemish Carillon (S1 + S5 trade-off + climax)
ev = []
for b, n, d, v in [
    (4, "D4", 2, 0.74), (6, "F4", 2, 0.72), (8, "G4", 2, 0.76), (10, "A4", 2, 0.80),
    (12, "C5", 4, 0.82), (16, "A4", 2, 0.76), (18, "G4", 2, 0.74), (20, "F4", 4, 0.72),
    (28, "D5", 2, 0.80), (30, "C5", 2, 0.76), (32, "A4", 2, 0.78), (34, "G4", 2, 0.74),
    (36, "F4", 4, 0.76), (40, "E4", 4, 0.72), (44, "D4", 4, 0.78),
    # S5 solo trade-off (244..252) & climax (268..284)
    (244, "D5", 1, 0.84), (245, "C5", 1, 0.80), (246, "A4", 1, 0.82), (247, "G4", 1, 0.78),
    (248, "F4", 1, 0.80), (249, "G4", 1, 0.82), (250, "A4", 2, 0.86),
    (268, "D5", 2, 0.84), (270, "A4", 2, 0.80), (272, "C5", 2, 0.84), (274, "A4", 2, 0.80),
    (276, "G4", 2, 0.82), (278, "F4", 2, 0.78), (280, "A4", 4, 0.84),
    (284, "D5", 8, 0.78),
]:
    ev.append((b, d, f"{n}@{v}"))
tracks.append({
    "name": "bell_carillon",
    "gain": -8.5,
    "pan": 0.28,
    "patch": ext("bell-carillon"),
    "score": pad(ev),
})

# 3. Mellotron M400 Flute (S1 + S5 solo trade-off quoting M1a)
ev = []
for b, n, d, v in [
    (8, "D4", 2, 0.76), (10, "F4", 2, 0.74), (12, "G4", 2, 0.78), (14, "A4", 2, 0.82),
    (16, "C5", 3, 0.84), (19, "A4", 1, 0.76), (20, "G4", 2, 0.74), (22, "F4", 2, 0.72),
    (24, "D4", 4, 0.76),
    (32, "A4", 2, 0.80), (34, "C5", 2, 0.84), (36, "D5", 4, 0.86), (40, "C5", 2, 0.78),
    (42, "A4", 2, 0.74), (44, "A4", 4, 0.70),
    # S5 solo trade-off (236..244)
    (236, "D5", 1, 0.84), (237, "F5", 1, 0.86), (238, "G5", 1, 0.88), (239, "A5", 1, 0.90),
    (240, "C6", 1.5, 0.88), (241.5, "A5", 0.5, 0.82), (242, "G5", 1, 0.84), (243, "F5", 1, 0.80),
]:
    ev.append((b, d, f"{n}@{v}"))
tracks.append({
    "name": "tron_flute",
    "gain": -6.5,
    "pan": -0.32,
    "patch": ext("tron-flute"),
    "score": pad(ev),
})

# 4. Mellotron M400 Choir (S1 + S4 swell + S5 finale & coda)
ev = []
for b, ch, d, v in [
    (16, "D3,A3,F4", 8, 0.68),
    (24, "C3,G3,E4", 8, 0.66),
    (32, "Bb2,F3,D4", 8, 0.70),
    (40, "A2,E3,C#4", 8, 0.72),
    # S4 nocturnal halo
    (196, "D3,A3,F4", 12, 0.64),
    (208, "C3,G3,E4", 12, 0.62),
    # S5 summit & coda
    (268, "D3,A3,F4", 8, 0.74),
    (276, "C3,G3,E4", 8, 0.74),
    (284, "D3,A3,F4", 16, 0.70),
]:
    ev.append((b, d, f"{ch}@{v}"))
tracks.append({
    "name": "tron_choir",
    "gain": -9.0,
    "pan": 0.14,
    "patch": ext("tron-choir"),
    "score": pad(ev),
})

# ============================================================================
# S2 (48..108b, 118 bpm, 3/4): Bourree & Chien Courtyard
# ============================================================================
# 5. French Vielle a Roue (Hurdy-Gurdy) with live rhythmic chien buzz automation
ev = []
# 20 bars of 3/4 (48..108)
mel_s2 = [
    ("D4", 1.5), ("F4", 0.5), ("G4", 1.0),
    ("A4", 2.0), ("G4", 1.0),
    ("F4", 1.0), ("G4", 1.0), ("A4", 1.0),
    ("C5", 2.0), ("A4", 1.0),
    ("G4", 1.5), ("F4", 0.5), ("E4", 1.0),
    ("D4", 2.0), ("F4", 1.0),
    ("G4", 1.0), ("A4", 1.0), ("C5", 1.0),
    ("D5", 3.0),
    ("C5", 1.5), ("A4", 0.5), ("G4", 1.0),
    ("F4", 1.5), ("G4", 0.5), ("A4", 1.0),
    ("D4", 2.0), ("E4", 1.0),
    ("F4", 2.0), ("D4", 1.0),
]
t = 48.0
idx = 0
while t < 107.9:
    n, d = mel_s2[idx % len(mel_s2)]
    d = min(d, 108.0 - t)
    ev.append((t, d, f"{n}@0.84"))
    t = round(t + d, 6)
    idx += 1
# S5 hurdy solo trade-off (228..236)
for b, n, d, v in [
    (228, "D4", 0.75, 0.86), (228.75, "F4", 0.75, 0.84), (229.5, "G4", 0.5, 0.86),
    (230, "A4", 1.0, 0.90), (231, "C5", 1.0, 0.92),
    (232, "D5", 1.0, 0.92), (233, "C5", 0.5, 0.86), (233.5, "A4", 0.5, 0.86),
    (234, "G4", 1.0, 0.88), (235, "F4", 1.0, 0.84),
]:
    ev.append((b, d, f"{n}@{v}"))
tracks.append({
    "name": "hurdy_vielle",
    "gain": -6.0,
    "pan": -0.26,
    "patch": {
        "synth": {
            "layers": [{
                "type": "hurdy",
                "hurdy": {
                    "kind": "hurdy",
                    "crank": 0.84,
                    "buzz": {"value": 0.14, "mod": [{"src": "lfo.chien", "amount": 0.74}]},
                    "drone": 0.56,
                    "drone_pitch": "D3",
                    "tangent": 0.48,
                    "rosin": 0.30,
                    "spread": 0.58,
                },
            }],
            "amp": "18ms 0 1 240ms",
            "lfo": {"chien": {"rate": "0.67hz", "wave": "tri"}},
        },
        "fx": [{"type": "diffuser", "kind": "gourd", "decay": "0.9s", "bright": 0.54, "spread": 0.45, "mix": 0.18}],
    },
    "score": pad(ev),
})

# 6. Swedish Nyckelharpa (counter-melody in S2 bars 5..20 + S5 climax)
ev = []
for b, n, d, v in [
    (60, "A4", 3, 0.76), (63, "C5", 3, 0.78), (66, "D5", 3, 0.82), (69, "C5", 3, 0.78),
    (72, "A4", 1.5, 0.80), (73.5, "G4", 1.5, 0.76), (75, "F4", 3, 0.78),
    (78, "G4", 1.5, 0.78), (79.5, "A4", 1.5, 0.82), (81, "C5", 3, 0.84),
    (84, "D5", 2, 0.84), (86, "C5", 1, 0.78), (87, "A4", 2, 0.80), (89, "G4", 1, 0.76),
    (90, "F4", 2, 0.78), (92, "E4", 1, 0.74), (93, "D4", 3, 0.80),
    (96, "A4", 3, 0.82), (99, "G4", 3, 0.78), (102, "F4", 3, 0.80), (105, "D4", 3, 0.76),
    # S5 summit counterpoint (268..284)
    (268, "A4", 2, 0.80), (270, "C5", 2, 0.82), (272, "D5", 4, 0.86),
    (276, "C5", 2, 0.82), (278, "A4", 2, 0.80), (280, "A4", 4, 0.82),
]:
    ev.append((b, d, f"{n}@{v}"))
tracks.append({
    "name": "hurdy_nyckelharpa",
    "gain": -6.5,
    "pan": 0.34,
    "patch": ext("hurdy-nyckelharpa"),
    "score": pad(ev),
})

# 7. Medieval Tromba Marina (fanfare harmonic punctuation in S2)
ev = []
for b, n, d, v in [
    (60, "D3", 3, 0.74), (72, "A3", 3, 0.78), (84, "D4", 3, 0.82), (96, "D3", 6, 0.76),
]:
    ev.append((b, d, f"{n}@{v}"))
tracks.append({
    "name": "hurdy_tromba",
    "gain": -8.5,
    "pan": 0.08,
    "patch": ext("hurdy-tromba"),
    "score": pad(ev),
})

# ============================================================================
# S3 (108..172b, 104 bpm, 4/4): Tonewheel & Leslie Pocket
# ============================================================================
# 8. Hammond B-3 Jimmy Smith (888000000 + 3rd perc + rotary Leslie)
ev = []
chords_s3 = [
    (0, "D3,F3,A3,C4", 1.5, 0.84), (1.5, "D3,F3,A3,C4", 1.0, 0.78), (3.0, "G3,B3,D4", 1.0, 0.82),
    (4, "D3,F3,A3,C4", 1.5, 0.84), (5.5, "C3,E3,G3,B3", 1.5, 0.80), (7.0, "A2,C3,E3,G3", 1.0, 0.82),
]
for bar in range(0, 64, 8):
    for off, ch, d, v in chords_s3:
        ev.append((108 + bar + off, d, f"{ch}@{v}"))
# S5 B-3 solo trade-off (220..228) & summit (268..284)
for b, n, d, v in [
    (220, "D4", 0.5, 0.88), (220.5, "F4", 0.5, 0.86), (221, "G4", 0.5, 0.88), (221.5, "G#4", 0.5, 0.86),
    (222, "A4", 1.0, 0.92), (223, "C5", 1.0, 0.90),
    (224, "D5", 1.0, 0.94), (225, "C5", 0.5, 0.88), (225.5, "A4", 0.5, 0.88),
    (226, "G4", 1.0, 0.90), (227, "F4", 1.0, 0.86),
    (268, "D3,F3,A3,C4", 4, 0.82), (272, "C3,E3,G3,B3", 4, 0.82),
    (276, "Bb2,D3,F3,A3", 4, 0.84), (280, "A2,C#3,E3,G3", 4, 0.86),
]:
    ev.append((b, d, f"{n}@{v}"))
tracks.append({
    "name": "wheel_b3_jimmy",
    "gain": -6.5,
    "pan": -0.24,
    "patch": ext("wheel-b3-jimmy"),
    "score": pad(ev),
})

# 9. Hammond B-3 Gospel Lead (888888888 + live swell/upper drawbar bloom in S3 bars 9..16)
ev = []
for b, n, d, v in [
    (140, "D4", 1.0, 0.88), (141, "F4", 0.5, 0.84), (141.5, "G4", 0.5, 0.86),
    (142, "A4", 1.5, 0.92), (143.5, "C5", 0.5, 0.90),
    (144, "D5", 2.0, 0.94), (146, "C5", 1.0, 0.88), (147, "A4", 1.0, 0.86),
    (148, "G4", 1.0, 0.88), (149, "F4", 1.0, 0.86), (150, "G4", 1.0, 0.88), (151, "A4", 1.0, 0.90),
    (152, "C5", 1.5, 0.92), (153.5, "D5", 0.5, 0.94), (154, "F5", 2.0, 0.96),
    (156, "D5", 1.0, 0.92), (157, "C5", 1.0, 0.90), (158, "A4", 1.0, 0.88), (159, "G4", 1.0, 0.86),
    (160, "A4", 2.0, 0.92), (162, "C5", 2.0, 0.94), (164, "D5", 4.0, 0.96),
    (168, "C5", 2.0, 0.88), (170, "A4", 2.0, 0.84),
]:
    ev.append((b, d, f"{n}@{v}"))
tracks.append({
    "name": "wheel_b3_gospel",
    "gain": -6.0,
    "pan": 0.24,
    "patch": {
        "synth": {
            "layers": [{
                "type": "wheel",
                "wheel": {
                    "kind": "b3",
                    "registration": "888888888",
                    "upper": {"value": 0.45, "mod": [{"src": "lfo.bars", "amount": 0.45}]},
                    "swell": {"value": 0.65, "mod": [{"src": "lfo.sw", "amount": 0.30}]},
                    "drive": 0.54,
                    "perc": "second",
                    "perc_decay": 0.20,
                    "perc_level": 0.65,
                    "click": 0.52,
                    "leakage": 0.26,
                    "scanner": "c3",
                },
            }],
            "amp": "2ms 0 1 40ms",
            "lfo": {
                "bars": {"rate": "0.18hz", "wave": "sine"},
                "sw": {"rate": "0.28hz", "wave": "tri"},
            },
        },
        "fx": [{"type": "rotary", "speed": 6.2, "depth": 0.72, "mix": 0.78}],
    },
    "score": pad(ev),
})

# 10. Vox Continental Combo Organ (punchy transistor stabs in S3 bars 1..8)
ev = []
for bar in range(0, 32, 4):
    for off, n, d, v in [(0.5, "A4", 0.5, 0.82), (2.0, "C5", 0.5, 0.84), (3.5, "G4", 0.5, 0.80)]:
        ev.append((108 + bar + off, d, f"{n}@{v}"))
tracks.append({
    "name": "wheel_vox",
    "gain": -8.0,
    "pan": 0.38,
    "patch": ext("wheel-vox-continental"),
    "score": pad(ev),
})

# 11. Tabla Bayan + Dayan pocket (S3 + S5)
ev_b, ev_d = [], []
for start_b, end_b in [(108, 172), (220, 284)]:
    for b in range(start_b, end_b, 4):
        ev_b.append((b, 1.0, "D2@0.86"))
        ev_b.append((b + 1.5, 0.75, "D2@0.76"))
        ev_b.append((b + 2.5, 0.75, "D2@0.80"))
        ev_d.append((b + 0.5, 0.5, "D4@0.74"))
        ev_d.append((b + 1.0, 0.5, "D4@0.86"))
        ev_d.append((b + 2.0, 0.5, "D4@0.76"))
        ev_d.append((b + 3.0, 0.5, "D4@0.88"))
        ev_d.append((b + 3.5, 0.5, "D4@0.72"))
tracks.append({
    "name": "tabla_bayan",
    "gain": -5.5,
    "pan": -0.14,
    "patch": {
        "synth": {
            "layers": [{
                "type": "tabla",
                "tabla": {
                    "drum": "bayan",
                    "stroke": "ge",
                    "syahi": 0.78,
                    "heel": {"value": 0.25, "mod": [{"src": "lfo.heel", "amount": 0.52}]},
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
    "gain": -7.5,
    "pan": 0.18,
    "patch": {
        "synth": {
            "layers": [{
                "type": "tabla",
                "tabla": {"drum": "dayan", "stroke": "na", "syahi": 0.88, "slap": 0.58},
            }],
            "amp": "1ms 0 1 200ms",
        }
    },
    "score": pad(ev_d),
})

# ============================================================================
# S4 (172..220b, 74 bpm, 4/4): Polyphon & Bowed Nocturne
# ============================================================================
# 13. 1895 Leipzig Polyphon Disc Music Box (S4 + S5 coda)
ev = []
arp = ["D5", "F5", "A5", "D6", "C6", "A5", "G5", "F5", "E5", "G5", "C6", "A5", "F5", "E5", "D5", "A4"]
for bar in range(0, 48, 8):
    for i, n in enumerate(arp):
        ev.append((172 + bar + i * 0.5, 0.5, f"{n}@0.76"))
for i, n in enumerate(["D5", "F5", "A5", "D6", "C6", "A5", "F5", "D5"]):
    ev.append((284 + i * 1.0, 1.0, f"{n}@0.72"))
tracks.append({
    "name": "bell_polyphon",
    "gain": -8.5,
    "pan": 0.30,
    "patch": ext("bell-polyphon"),
    "score": pad(ev),
})

# 14. Mellotron M400 Violins (S4 through Diffuseur Palme)
ev = []
for b, ch, d, v in [
    (176, "D4,A4", 8, 0.72),
    (184, "C4,G4", 8, 0.70),
    (192, "Bb3,F4", 8, 0.72),
    (200, "A3,E4", 8, 0.74),
    (208, "D4,F4,A4", 12, 0.72),
]:
    ev.append((b, d, f"{ch}@{v}"))
tracks.append({
    "name": "tron_violins",
    "gain": -7.5,
    "pan": -0.28,
    "patch": ext("tron-violins"),
    "score": pad(ev),
})

# 15. Bowed Waterphone through Diffuseur Metallique (S4 eerie glissando)
ev = []
for b, n, d, v in [
    (180, "A4", 6, 0.70), (192, "F4", 6, 0.68), (204, "E5", 6, 0.72), (212, "D5", 6, 0.68),
]:
    ev.append((b, d, f"{n}@{v}"))
tracks.append({
    "name": "chime_waterphone",
    "gain": -9.5,
    "pan": 0.0,
    "patch": ext("chime-waterphone"),
    "score": pad(ev),
})

# 16. Shakuhachi (S4 breath counterline + S5 solo trade-off 260..268)
ev = []
for b, n, d, v in [
    (184, "D5", 4, 0.74), (188, "C5", 2, 0.70), (190, "A4", 4, 0.72),
    (200, "F4", 4, 0.72), (204, "G4", 4, 0.74), (208, "A4", 6, 0.76),
    # S5 Kan overblow trade-off (260..268)
    (260, "D5", 1.5, 0.86), (261.5, "F5", 1.0, 0.88), (262.5, "G5", 1.5, 0.90),
    (264, "A5", 2.0, 0.92), (266, "G5", 1.0, 0.86), (267, "F5", 1.0, 0.82),
]:
    ev.append((b, d, f"{n}@{v}"))
tracks.append({
    "name": "aero_shakuhachi",
    "gain": -6.5,
    "pan": -0.18,
    "patch": ext("aero-shakuhachi"),
    "score": pad(ev),
})

# ============================================================================
# S5 (220..300b, 116 bpm, 4/4): Tonewheel, Bronze & Tape Summit
# ============================================================================
# 17. Handpan Gu Groove (S5 bedrock 220..284)
ev = []
hp = [(0, "D3", 0.5, 0.82), (0.5, "A3", 0.5, 0.72), (1.0, "F4", 0.5, 0.76), (1.5, "A3", 0.5, 0.70),
      (2.0, "G4", 0.5, 0.80), (2.5, "A3", 0.5, 0.72), (3.0, "C4", 0.5, 0.76), (3.5, "A3", 0.5, 0.70)]
for bar in range(220, 284, 4):
    for off, n, d, v in hp:
        ev.append((bar + off, d, f"{n}@{v}"))
tracks.append({
    "name": "chime_handpan",
    "gain": -7.0,
    "pan": 0.22,
    "patch": ext("chime-handpan"),
    "score": pad(ev),
})

# 18. Hindustani Sitar (S5 solo trade-off 252..260 + climax quoting M1a)
ev = []
for b, n, d, v in [
    (252, "D4", 1.0, 0.88), (253, "F4", 1.0, 0.86), (254, "G4", 1.0, 0.88), (255, "A4", 1.0, 0.90),
    (256, "C5", 1.5, 0.92), (257.5, "A4", 0.5, 0.86), (258, "G4", 1.0, 0.86), (259, "F4", 1.0, 0.84),
    (268, "D4", 1.0, 0.86), (269, "F4", 1.0, 0.86), (270, "G4", 1.0, 0.88), (271, "A4", 1.0, 0.90),
    (272, "C5", 2.0, 0.92), (274, "A4", 1.0, 0.88), (275, "G4", 1.0, 0.86),
    (276, "F4", 2.0, 0.86), (278, "G4", 1.0, 0.86), (279, "A4", 1.0, 0.88), (280, "D5", 4.0, 0.90),
]:
    ev.append((b, d, f"{n}@{v}"))
tracks.append({
    "name": "jawari_sitar",
    "gain": -6.5,
    "pan": -0.22,
    "patch": ext("jawari-sitar"),
    "score": pad(ev),
})

for tr in tracks:
    if isinstance(tr.get("gain"), (int, float)):
        tr["gain"] = f"{tr['gain']}dB"

song = {
    "about": "Tonewheel, Tape & Belfry (chirpers14-t2 v2, pin 388d563b): five contrasting Demo Tape movements showcasing wheel, hurdy, tron, and bell alongside returning jawari, aero, chime, diffuser, and tabla instruments.",
    "event_stable": True,
    "tempo": [
        {"at": "0b", "bpm": 76, "meter": "4/4"},
        {"at": "48b", "bpm": 118, "meter": "3/4"},
        {"at": "108b", "bpm": 104, "meter": "4/4"},
        {"at": "172b", "bpm": 74, "meter": "4/4"},
        {"at": "220b", "bpm": 116, "meter": "4/4"},
        {"at": "284b", "bpm": 76, "meter": "4/4"},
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
    import sys
    if "--dry-run" in sys.argv:
        print(f"DRY-RUN OK: {len(tracks)} tracks, {TOTAL} beats")
    else:
        OUT.write_text(json.dumps(song, indent=2) + "\n")
        print(f"Wrote {OUT} ({len(tracks)} tracks, {TOTAL} beats)")
