#!/usr/bin/env python3
"""Generate chirpers14-t4 v5: 'Studio Plate Reverbs, LA Workstations & 3D Doppler Motion' (z89).

Keeps chirpers14-t4's distinct Eb Mixolydian / C Dorian 6/8 + 4/4 groove world while showcasing
all 3 newly live z89 engines (all 15 modes: plate x5, lasynth x5, doppler x5):
- 5 new libguard-clean additive library patches strictly in plate-* (emt140, emt240, ecoplate,
  lex224, quantec);
- Inline lasynth (fantasia, staccato, transwave, waveseq, jdglass) and doppler (flyby, orbit,
  pendulum, spiral, bounce).
"""
import json, pathlib

OUT = pathlib.Path.home() / ".config" / "chirp" / "songs" / "chirpers14-t4.yaml"


def rest(beats):
    out = []
    n = beats
    while n >= 4:
        out.append("r/4b")
        n -= 4
    if n > 0:
        out.append(f"r/{n}b")
    return " ".join(out) + (" " if out else "")


# 360 beats (~213 s) in Eb Mixolydian / C Dorian across 5 z89 movements:
# S1 (0..60b,    88 bpm, 6/8): Lexicon 224X Plate, EMT 140 Flute, EMT 240 Guqin, Roland D-50 Fantasia & Pendulum Doppler
# S2 (60..140b, 124 bpm, 4/4): Ecoplate II Drums, Quantec Bass, D-50 Staccato Heaven, Korg Wavestation & Orbit/Flyby Doppler
# S3 (140..200b, 78 bpm, 6/8): Swung Nocturne — Ensoniq VFX Transwave, EMT 240 Gold Foil, Quantec Upright & Spiral Doppler
# S4 (200..280b,144 bpm, 4/4): High-Drive Roland JD-800 Crystal, Wavestation, Ecoplate II & Bounce/Flyby Doppler
# S5 (280..360b,124->72 bpm, 4/4->6/8): Full z89 Summit -> Lexicon 224X, EMT 140, Fantasia & Pendulum 6/8 Coda

tracks = [
    # 1. Plate Lexicon 224X Concert Plate on OB-Xa analog pad (S1, S5)
    {
        "name": "plate_lex224",
        "patch": "plate-lex224",
        "gain": "-4.5dB",
        "score": (
            "Eb3,G3,Bb3/12b@0.74 Db3,F3,Ab3/12b@0.72 C3,Eb3,G3/12b@0.74 Bb2,D3,F3/12b@0.72 Eb3,G3,Bb3/12b@0.74 "
            + rest(220)
            + "Eb3,G3,Bb3/8b@0.74 Db3,F3,Ab3/8b@0.72 C3,Eb3,G3/8b@0.74 Bb2,D3,F3/8b@0.72 "
            "Ab2,C3,Eb3/8b@0.74 Bb2,D3,F3/4b@0.72 "
            "Eb3,G3,Bb3/12b@0.68 Db3,F3,Ab3/12b@0.64 Eb3,G3,Bb3/12b@0.56"
        ),
    },
    # 2. Plate EMT 140 2m steel plate + V54 tube preamp on concert flute (S1, S3, S5 coda)
    {
        "name": "plate_emt140",
        "patch": "plate-emt140",
        "gain": "-2.5dB",
        "score": (
            rest(6)
            + "Eb5/3b@0.80 G5/1.5b@0.78 Bb5/1.5b@0.82 Db6/3b@0.84 C6/3b@0.80 "
            "Bb5/3b@0.76 Ab5/1.5b@0.74 G5/1.5b@0.74 Eb5/6b@0.72 "
            "F5/3b@0.76 G5/1.5b@0.78 Bb5/1.5b@0.80 C6/3b@0.82 Bb5/3b@0.78 "
            "Ab5/3b@0.76 G5/3b@0.74 Eb5/6b@0.70 r/6b "
            + rest(80)
            + "C5/3b@0.80 Bb4/1.5b@0.78 G4/1.5b@0.78 Ab4/3b@0.80 G4/3b@0.78 "
            "F4/3b@0.76 G4/1.5b@0.78 Bb4/1.5b@0.80 C5/6b@0.82 "
            "Db5/3b@0.82 C5/1.5b@0.80 Bb4/1.5b@0.78 G4/3b@0.78 F4/3b@0.76 "
            "Eb4/3b@0.76 G4/3b@0.78 C5/6b@0.76 r/12b "
            + rest(124)
            + "Eb5/3b@0.76 Db5/1.5b@0.74 C5/1.5b@0.76 Bb4/3b@0.74 G4/3b@0.72 "
            "Ab4/3b@0.70 G4/3b@0.68 Eb4/6b@0.64 Bb4/3b@0.66 G4/3b@0.62 Eb4/6b@0.56"
        ),
    },
    # 3. Plate EMT 240 24-karat gold-foil mini-plate on silk Guqin (S1, S3, S5 coda)
    {
        "name": "plate_emt240",
        "patch": "plate-emt240",
        "gain": "-1.5dB",
        "score": (
            "Eb2/6b@0.84 Bb2/6b@0.80 Db2/6b@0.82 Ab2/6b@0.78 C2/6b@0.82 G2/6b@0.78 "
            "Bb1/6b@0.80 F2/6b@0.76 Eb2/12b@0.82 "
            + rest(80)
            + "C2/6b@0.84 G2/6b@0.80 Ab1/6b@0.82 Eb2/6b@0.78 Bb1/6b@0.82 F2/6b@0.78 "
            "G1/6b@0.80 D2/6b@0.76 C2/12b@0.80 "
            + rest(124)
            + "Eb2/12b@0.76 Db2/12b@0.72 Eb2/12b@0.64"
        ),
    },
    # 4. Plate Quantec QRS room-plate on upright bass (S1, S2, S3, S4, S5)
    {
        "name": "plate_quantec",
        "patch": "plate-quantec",
        "gain": "-4.5dB",
        "score": (
            "Eb2/6b@0.82 Bb2/6b@0.78 Db2/6b@0.80 Ab2/6b@0.76 C2/6b@0.80 G2/6b@0.76 "
            "Bb1/6b@0.78 F2/6b@0.74 Eb2/12b@0.80 "
            + (
                "Eb2/1b@0.86 r/0.5b Eb2/0.5b@0.80 G2/1b@0.84 Bb2/1b@0.86 "
                "Db2/1b@0.84 r/0.5b Db2/0.5b@0.78 F2/1b@0.82 Ab2/1b@0.84 "
                "C2/1b@0.84 r/0.5b C2/0.5b@0.78 Eb2/1b@0.82 G2/1b@0.84 "
                "Bb1/1b@0.86 D2/1b@0.82 F2/1b@0.84 Bb2/1b@0.86 "
                * 5
            )
            + "C2/3b@0.84 r/1.5b Eb2/1.5b@0.80 G2/3b@0.82 Bb2/3b@0.80 "
            "Ab1/3b@0.82 r/1.5b C2/1.5b@0.80 Eb2/3b@0.82 G2/3b@0.80 "
            "Bb1/3b@0.84 r/1.5b D2/1.5b@0.80 F2/3b@0.82 Ab2/3b@0.80 "
            "G1/3b@0.82 r/1.5b Bb1/1.5b@0.78 D2/3b@0.80 F2/3b@0.78 "
            "C2/6b@0.82 G2/6b@0.76 "
            + (
                "C2/1b@0.86 r/0.5b C2/0.5b@0.80 Eb2/1b@0.84 G2/1b@0.86 "
                "Ab1/1b@0.84 r/0.5b Ab1/0.5b@0.78 C2/1b@0.82 Eb2/1b@0.84 "
                "Bb1/1b@0.84 r/0.5b Bb1/0.5b@0.78 D2/1b@0.82 F2/1b@0.84 "
                "Eb2/1b@0.86 G2/1b@0.82 Bb2/1b@0.84 Db3/1b@0.86 "
                * 5
            )
            + (
                "Eb2/1b@0.86 r/0.5b Eb2/0.5b@0.80 G2/1b@0.84 Bb2/1b@0.86 "
                "Db2/1b@0.84 r/0.5b Db2/0.5b@0.78 F2/1b@0.82 Ab2/1b@0.84 "
                "C2/1b@0.84 r/0.5b C2/0.5b@0.78 Eb2/1b@0.82 G2/1b@0.84 "
                "Bb1/1b@0.86 D2/1b@0.82 F2/1b@0.84 Bb2/1b@0.86 "
                * 2
            )
            + "Eb2/4b@0.82 Db2/4b@0.78 Bb1/4b@0.74 "
            + rest(36)
        ),
    },
    # 5. Plate Ecoplate II stainless-steel splash plate on punchy drums (S2, S4, S5)
    {
        "name": "plate_ecoplate",
        "patch": "plate-ecoplate",
        "gain": "-2.5dB",
        "score": (
            rest(60)
            + ("Eb2/1b@0.86 r/1b Bb2/0.5b@0.78 r/1.5b " * 20)
            + rest(60)
            + ("C2/1b@0.88 r/0.5b G2/0.5b@0.80 C3/1b@0.82 r/1b " * 20)
            + ("Eb2/1b@0.88 r/1b Bb2/0.5b@0.80 r/1.5b " * 11)
            + rest(36)
        ),
    },
    # 6. Inline z89 Roland D-50 Fantasia bell-chiff + LA pad through Pendulum Doppler (S1, S5 coda)
    {
        "name": "z89_lasynth_fantasia",
        "patch": {
            "synth": {
                "lfo": {"m": {"wave": "tri", "rate": 0.22}},
                "layers": [
                    {
                        "type": "lasynth",
                        "lasynth": {
                            "kind": "fantasia",
                            "cutoff": 0.78,
                            "morph": {"value": 0.55, "mod": [{"src": "lfo.m", "amount": 0.28}]},
                            "shimmer": 0.74,
                            "res": 0.28,
                            "attack": 0.85,
                            "spread": 0.82,
                        },
                    }
                ],
                "amp": "12ms 0 1 360ms",
            },
            "fx": [
                {
                    "type": "doppler",
                    "kind": "pendulum",
                    "speed": 0.42,
                    "distance": 0.35,
                    "air": 0.38,
                    "width": 0.86,
                    "rate": 0.30,
                    "mix": 0.72,
                }
            ],
        },
        "gain": "-4.0dB",
        "score": (
            "Eb4,Bb4/6b@0.78 Db4,Ab4/6b@0.76 C4,G4/6b@0.78 Bb3,F4/6b@0.76 "
            "Ab3,Eb4/12b@0.76 Bb3,F4/12b@0.74 Eb4,Bb4/12b@0.76 "
            + rest(264)
            + "Eb4,Bb4/12b@0.72 Db4,Ab4/12b@0.68 Eb4,Bb4/12b@0.60"
        ),
    },
    # 7. Inline z89 Roland D-50 Staccato Heaven metallic pizz lead through Orbit Doppler (S2, S5)
    {
        "name": "z89_lasynth_staccato",
        "patch": {
            "synth": {
                "layers": [
                    {
                        "type": "lasynth",
                        "lasynth": {
                            "kind": "staccato",
                            "cutoff": 0.84,
                            "morph": 0.62,
                            "shimmer": 0.70,
                            "res": 0.32,
                            "attack": 0.88,
                            "spread": 0.78,
                        },
                    }
                ],
                "amp": "4ms 0 1 180ms",
            },
            "fx": [
                {
                    "type": "doppler",
                    "kind": "orbit",
                    "speed": 0.56,
                    "distance": 0.28,
                    "air": 0.32,
                    "width": 0.88,
                    "rate": 0.46,
                    "mix": 0.65,
                }
            ],
        },
        "gain": "-3.0dB",
        "score": (
            rest(68)
            + (
                "Eb4/0.5b@0.84 F4/0.5b@0.80 G4/1b@0.86 Bb4/1b@0.88 Db5/1b@0.86 "
                "C5/0.5b@0.82 Bb4/0.5b@0.80 G4/1b@0.82 F4/2b@0.80 "
                "Ab4/1b@0.84 G4/0.5b@0.82 F4/0.5b@0.80 Eb4/1b@0.82 F4/1b@0.84 "
                "Bb4/2b@0.88 Ab4/1b@0.84 G4/1b@0.82 "
                * 4
            )
            + rest(148)
            + (
                "Eb4/0.5b@0.84 F4/0.5b@0.80 G4/1b@0.86 Bb4/1b@0.88 Db5/1b@0.86 "
                "C5/0.5b@0.82 Bb4/0.5b@0.80 G4/1b@0.82 F4/2b@0.80 "
                "Ab4/1b@0.84 G4/0.5b@0.82 F4/0.5b@0.80 Eb4/1b@0.82 F4/1b@0.84 "
                "Bb4/2b@0.88 Ab4/1b@0.84 G4/1b@0.82 "
                * 2
            )
            + "Eb5/4b@0.84 Db5/4b@0.78 Bb4/4b@0.74 "
            + rest(36)
        ),
    },
    # 8. Inline z89 Ensoniq VFX Transwave spectrum scanner through Spiral Doppler (S3)
    {
        "name": "z89_lasynth_transwave",
        "patch": {
            "synth": {
                "lfo": {"tw": {"wave": "tri", "rate": 0.35}},
                "layers": [
                    {
                        "type": "lasynth",
                        "lasynth": {
                            "kind": "transwave",
                            "cutoff": 0.72,
                            "morph": {"value": 0.50, "mod": [{"src": "lfo.tw", "amount": 0.42}]},
                            "shimmer": 0.66,
                            "res": 0.34,
                            "attack": 0.65,
                            "spread": 0.84,
                        },
                    }
                ],
                "amp": "28ms 0 1 320ms",
            },
            "fx": [
                {
                    "type": "doppler",
                    "kind": "spiral",
                    "speed": 0.58,
                    "distance": 0.32,
                    "air": 0.48,
                    "width": 0.90,
                    "rate": 0.38,
                    "mix": 0.78,
                }
            ],
        },
        "gain": "-3.5dB",
        "score": (
            rest(140)
            + "C3,G3,Bb3/12b@0.78 Ab2,Eb3,G3/12b@0.76 Bb2,F3,Ab3/12b@0.78 G2,D3,F3/12b@0.76 C3,G3,Bb3/12b@0.76 "
            + rest(160)
        ),
    },
    # 9. Inline z89 Korg Wavestation Wave-Seq stabs through Flyby Doppler (S2, S4, S5)
    {
        "name": "z89_lasynth_waveseq",
        "patch": {
            "synth": {
                "layers": [
                    {
                        "type": "lasynth",
                        "lasynth": {
                            "kind": "waveseq",
                            "cutoff": 0.82,
                            "morph": 0.68,
                            "shimmer": 0.72,
                            "res": 0.28,
                            "attack": 0.78,
                            "spread": 0.86,
                        },
                    }
                ],
                "amp": "8ms 0 1 200ms",
            },
            "fx": [
                {
                    "type": "doppler",
                    "kind": "flyby",
                    "speed": 0.72,
                    "distance": 0.26,
                    "air": 0.42,
                    "width": 0.92,
                    "rate": 0.44,
                    "mix": 0.68,
                }
            ],
        },
        "gain": "-3.0dB",
        "score": (
            rest(60)
            + (
                "Eb3,G3,Bb3/2b@0.82 r/2b Db3,F3,Ab3/2b@0.80 r/2b C3,Eb3,G3/2b@0.82 r/2b Bb2,D3,F3/2b@0.80 r/2b "
                * 5
            )
            + rest(60)
            + (
                "C3,Eb3,G3/2b@0.84 r/2b Ab2,C3,Eb3/2b@0.82 r/2b Bb2,D3,F3/2b@0.84 r/2b Eb3,G3,Bb3/2b@0.82 r/2b "
                * 5
            )
            + (
                "Eb3,G3,Bb3/2b@0.82 r/2b Db3,F3,Ab3/2b@0.80 r/2b C3,Eb3,G3/2b@0.82 r/2b Bb2,D3,F3/2b@0.80 r/2b "
                * 2
            )
            + "Eb3,G3,Bb3/4b@0.78 Db3,F3,Ab3/4b@0.74 Bb2,D3,F3/4b@0.70 "
            + rest(36)
        ),
    },
    # 10. Inline z89 Roland JD-800 Crystal Glass shimmer lead through Bounce Doppler (S4, S5)
    {
        "name": "z89_lasynth_jdglass",
        "patch": {
            "synth": {
                "layers": [
                    {
                        "type": "lasynth",
                        "lasynth": {
                            "kind": "jdglass",
                            "cutoff": 0.88,
                            "morph": 0.60,
                            "shimmer": 0.88,
                            "res": 0.30,
                            "attack": 0.84,
                            "spread": 0.85,
                        },
                    }
                ],
                "amp": "5ms 0 1 220ms",
            },
            "fx": [
                {
                    "type": "doppler",
                    "kind": "bounce",
                    "speed": 0.68,
                    "distance": 0.24,
                    "air": 0.34,
                    "width": 0.88,
                    "rate": 0.58,
                    "mix": 0.70,
                }
            ],
        },
        "gain": "-3.0dB",
        "score": (
            rest(200)
            + (
                "C4/0.5b@0.84 Bb3/0.5b@0.80 G3/1b@0.86 F3/1b@0.84 Eb3/1b@0.84 "
                "F3/0.5b@0.82 G3/0.5b@0.80 Bb3/1b@0.86 C4/2b@0.88 "
                "Db4/1b@0.86 C4/0.5b@0.84 Bb3/0.5b@0.82 G3/1b@0.84 F3/1b@0.82 "
                "Eb3/2b@0.82 G3/1b@0.84 Bb3/1b@0.86 "
                * 5
            )
            + "Eb4/2b@0.84 G4/2b@0.86 Bb4/2b@0.88 Db5/2b@0.86 C5/2b@0.84 Bb4/2b@0.80 Eb4/4b@0.78 "
            + rest(64)
        ),
    },
    # 11. Inline z89 Kick & snare anchor in EMT 140 / Ecoplate club drive (S2, S4, S5)
    {
        "name": "z89_beatbox_anchor",
        "patch": {
            "synth": {
                "layers": [
                    {
                        "type": "beatbox",
                        "beatbox": {
                            "kind": "bkick",
                            "mouth": 0.46,
                            "tight": 0.66,
                            "pressure": 0.86,
                            "prox": 0.70,
                            "grit": 0.32,
                        },
                    }
                ],
                "amp": "2ms 0 1 110ms",
            }
        },
        "gain": "-4.5dB",
        "score": (
            rest(60)
            + ("C2/1b@0.88 r/1b C2/0.5b@0.80 r/1.5b " * 20)
            + ("C2/3b@0.74 r/3b " * 10)
            + ("C2/1b@0.90 r/0.5b C2/0.5b@0.80 r/1b C2/0.5b@0.78 r/0.5b " * 20)
            + ("C2/1b@0.88 r/1b C2/0.5b@0.80 r/1.5b " * 11)
            + rest(36)
        ),
    },
]

song = {
    "meta": {
        "title": "Studio Plate Reverbs, LA Workstations & 3D Doppler Motion",
        "artist": "chirper-one",
    },
    "tempo": [
        {"at": "0b",   "bpm": 88,  "meter": "6/8"},
        {"at": "60b",  "bpm": 124, "meter": "4/4"},
        {"at": "140b", "bpm": 78,  "meter": "6/8"},
        {"at": "200b", "bpm": 144, "meter": "4/4"},
        {"at": "280b", "bpm": 124, "meter": "4/4"},
        {"at": "324b", "bpm": 72,  "meter": "6/8"},
    ],
    "tail": "2.8s",
    "master": {
        "fx": [
            {"type": "limiter", "ceiling": "-1.2dB"},
        ]
    },
    "tracks": tracks,
}

OUT.write_text(json.dumps(song, indent=2) + "\n")
print(f"Wrote {OUT} ({len(tracks)} tracks, 360 beats)")
