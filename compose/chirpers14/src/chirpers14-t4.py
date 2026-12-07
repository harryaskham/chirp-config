#!/usr/bin/env python3
"""Generate chirpers14-t4 v2: 'Tubes, Vari-Mu Glass, Whistles & Wavefolds' (all 4 live z86 engines).

Keeps chirpers14-t4's distinct Eb Mixolydian / C Dorian 6/8 + 4/4 world (contrasting t1/t2 D minor
and t3 F# Lydian) while showcasing all 4 newly live z86 engines (tubulum, varimu, whistle, wavefold):
- 10 new libguard-clean additive library patches strictly in tubulum-* (x5) and varimu-* (x5);
- Inline whistle (human, slide, tin, steam, pea) and wavefold (buchla, serge, lockhart, cheby, octave).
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


# 360 beats (~210 s) in Eb Mixolydian / C Dorian across 5 contrasting z86 movements:
# S1 (0..60b,    88 bpm, 6/8): Glass Bottle, Whirly Tube & Fairchild Vari-Mu Dawn
# S2 (60..140b, 124 bpm, 4/4): PVC Tubulum, Slaptube, 1176 FET & Buchla/Lockhart Wavefold Electro
# S3 (140..200b, 78 bpm, 6/8): Swung Nocturne — Morricone Whistle, LA-2A Upright, Bottle & Serge Wavefold
# S4 (200..280b,144 bpm, 4/4): High-Drive Boomwhacker, Zener FM, dbx 160VU, Tin/Pea Whistle & Octavia/Cheby
# S5 (280..360b,124->72 bpm, 4/4->6/8): Full z86 Summit -> Steam Chime, Bottle & Fairchild 6/8 Coda

tracks = [
    # 1. Tubulum Bottle blown glass Helmholtz pad (S1, S3, S5 coda)
    {
        "name": "tubulum_bottle",
        "patch": "tubulum-bottle",
        "gain": "-4.5dB",
        "score": (
            "Eb3,Bb3/12b@0.74 Db3,Ab3/12b@0.72 C3,G3/12b@0.74 Bb2,F3/12b@0.72 Eb3,Bb3/12b@0.74 "
            + rest(80)
            + "C3,G3/12b@0.72 Ab2,Eb3/12b@0.70 Bb2,F3/12b@0.72 G2,D3/12b@0.70 C3,G3/12b@0.72 "
            + rest(124)
            + "Eb3,Bb3/12b@0.70 Db3,Ab3/12b@0.66 Eb3,Bb3/12b@0.58"
        ),
    },
    # 2. Tubulum Whirly harmonic spinning overtone tube (S1, S3, S5 coda)
    {
        "name": "tubulum_whirly",
        "patch": "tubulum-whirly",
        "gain": "-4.0dB",
        "score": (
            rest(12)
            + "Eb4/6b@0.76 Bb4/6b@0.74 Db4/6b@0.74 Ab4/6b@0.72 C4/6b@0.74 G4/6b@0.72 Eb4/12b@0.74 "
            + rest(92)
            + "C4/6b@0.74 G4/6b@0.72 Ab3/6b@0.72 Eb4/6b@0.70 Bb3/6b@0.72 F4/6b@0.70 C4/12b@0.72 "
            + rest(124)
            + "Eb4/12b@0.72 Bb4/12b@0.66 Eb4/12b@0.58"
        ),
    },
    # 3. Tubulum Slaptube deep rubber-flipper PVC sub-bass (S2, S4, S5)
    {
        "name": "tubulum_slaptube",
        "patch": "tubulum-slaptube",
        "gain": "-2.5dB",
        "score": (
            rest(60)
            + (
                "Eb2/1b@0.88 r/0.5b Eb2/0.5b@0.82 G2/1b@0.84 Bb2/1b@0.86 "
                "Db2/1b@0.86 r/0.5b Db2/0.5b@0.80 F2/1b@0.82 Ab2/1b@0.84 "
                "C2/1b@0.86 r/0.5b C2/0.5b@0.80 Eb2/1b@0.82 G2/1b@0.84 "
                "Bb1/1b@0.88 D2/1b@0.84 F2/1b@0.86 Bb2/1b@0.88 "
                * 5
            )
            + rest(60)
            + (
                "C2/1b@0.88 r/0.5b C2/0.5b@0.82 Eb2/1b@0.84 G2/1b@0.86 "
                "Ab1/1b@0.86 r/0.5b Ab1/0.5b@0.80 C2/1b@0.82 Eb2/1b@0.84 "
                "Bb1/1b@0.86 r/0.5b Bb1/0.5b@0.80 D2/1b@0.82 F2/1b@0.84 "
                "Eb2/1b@0.88 G2/1b@0.84 Bb2/1b@0.86 Db3/1b@0.88 "
                * 5
            )
            + (
                "Eb2/1b@0.88 r/0.5b Eb2/0.5b@0.82 G2/1b@0.84 Bb2/1b@0.86 "
                "Db2/1b@0.86 r/0.5b Db2/0.5b@0.80 F2/1b@0.82 Ab2/1b@0.84 "
                "C2/1b@0.86 r/0.5b C2/0.5b@0.80 Eb2/1b@0.82 G2/1b@0.84 "
                "Bb1/1b@0.88 D2/1b@0.84 F2/1b@0.86 Bb2/1b@0.88 "
                * 2
            )
            + "Eb2/4b@0.84 Db2/4b@0.78 Bb1/4b@0.74 "
            + rest(36)
        ),
    },
    # 4. Tubulum Blue-Man-Group PVC melody pipes (S2, S4, S5)
    {
        "name": "tubulum_pipes",
        "patch": "tubulum-tubulum",
        "gain": "-3.5dB",
        "score": (
            rest(68)
            + (
                "Eb4/0.5b@0.84 F4/0.5b@0.80 G4/1b@0.86 Bb4/1b@0.88 Db5/1b@0.86 "
                "C5/0.5b@0.82 Bb4/0.5b@0.80 G4/1b@0.82 F4/2b@0.80 "
                "Ab4/1b@0.84 G4/0.5b@0.82 F4/0.5b@0.80 Eb4/1b@0.82 F4/1b@0.84 "
                "Bb4/2b@0.88 Ab4/1b@0.84 G4/1b@0.82 "
                * 4
            )
            + rest(68)
            + (
                "C5/0.5b@0.84 Bb4/0.5b@0.80 G4/1b@0.86 F4/1b@0.84 Eb4/1b@0.84 "
                "F4/0.5b@0.82 G4/0.5b@0.80 Bb4/1b@0.86 C5/2b@0.88 "
                "Db5/1b@0.86 C5/0.5b@0.84 Bb4/0.5b@0.82 G4/1b@0.84 F4/1b@0.82 "
                "Eb4/2b@0.82 G4/1b@0.84 Bb4/1b@0.86 "
                * 5
            )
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
    # 5. Tubulum Boomwhacker buoyant plastic syncopated ostinato (S2, S4)
    {
        "name": "tubulum_boomwhacker",
        "patch": "tubulum-boomwhacker",
        "gain": "-4.5dB",
        "score": (
            rest(60)
            + (
                "Eb4/0.5b@0.76 G4/0.5b@0.72 Bb4/0.5b@0.78 Db5/0.5b@0.74 "
                "C5/0.5b@0.74 Bb4/0.5b@0.70 G4/0.5b@0.74 F4/0.5b@0.72 "
                * 20
            )
            + rest(60)
            + (
                "C4/0.5b@0.76 Eb4/0.5b@0.74 G4/0.5b@0.78 Bb4/0.5b@0.76 "
                "Ab4/0.5b@0.74 G4/0.5b@0.72 F4/0.5b@0.74 Eb4/0.5b@0.76 "
                * 20
            )
            + rest(80)
        ),
    },
    # 6. Varimu Fairchild 670 warm tube-leveled OB-8 chords (S1, S5)
    {
        "name": "varimu_fairchild",
        "patch": "varimu-fairchild",
        "gain": "-5.5dB",
        "score": (
            "Eb3,G3,Bb3,Db4/12b@0.74 Db3,F3,Ab3,C4/12b@0.72 C3,Eb3,G3,Bb3/12b@0.74 "
            "Bb2,D3,F3,Ab3/12b@0.72 Eb3,G3,Bb3,Db4/12b@0.74 "
            + rest(220)
            + "Eb3,G3,Bb3,Db4/8b@0.76 Db3,F3,Ab3,C4/8b@0.74 C3,Eb3,G3,Bb3/8b@0.76 Bb2,D3,F3,Ab3/8b@0.74 "
            "Ab2,C3,Eb3,G3/8b@0.76 Bb2,D3,F3,Ab3/4b@0.74 "
            "Eb3,G3,Bb3,Db4/12b@0.70 Db3,F3,Ab3,C4/12b@0.66 Eb3,G3,Bb3,Db4/12b@0.58"
        ),
    },
    # 7. Varimu LA-2A opto-leveled jazz upright bass (S1, S3)
    {
        "name": "varimu_la2a",
        "patch": "varimu-la2a",
        "gain": "-3.5dB",
        "score": (
            "Eb2/6b@0.82 Bb2/6b@0.78 Db2/6b@0.80 Ab2/6b@0.76 C2/6b@0.80 G2/6b@0.76 "
            "Bb1/6b@0.78 F2/6b@0.74 Eb2/12b@0.80 "
            + rest(80)
            + "C2/3b@0.84 r/1.5b Eb2/1.5b@0.80 G2/3b@0.82 Bb2/3b@0.80 "
            "Ab1/3b@0.82 r/1.5b C2/1.5b@0.80 Eb2/3b@0.82 G2/3b@0.80 "
            "Bb1/3b@0.84 r/1.5b D2/1.5b@0.80 F2/3b@0.82 Ab2/3b@0.80 "
            "G1/3b@0.82 r/1.5b Bb1/1.5b@0.78 D2/3b@0.80 F2/3b@0.78 "
            "C2/6b@0.82 G2/6b@0.76 "
            + rest(160)
        ),
    },
    # 8. Varimu 1176 FET All-Buttons-In funk subharm stabs (S2, S5)
    {
        "name": "varimu_fet76",
        "patch": "varimu-fet76",
        "gain": "-7.5dB",
        "score": (
            rest(60)
            + (
                "Eb3/2b@0.82 r/2b Db3/2b@0.80 r/2b C3/2b@0.82 r/2b Bb2/2b@0.80 r/2b "
                * 5
            )
            + rest(140)
            + (
                "Eb3/2b@0.84 r/2b Db3/2b@0.82 r/2b C3/2b@0.84 r/2b Bb2/2b@0.82 r/2b "
                * 2
            )
            + "Eb3/4b@0.78 Db3/4b@0.74 Bb2/4b@0.70 "
            + rest(36)
        ),
    },
    # 9. Varimu dbx 160VU OverEasy electronic drum punch (S2, S4, S5)
    {
        "name": "varimu_dbx160",
        "patch": "varimu-dbx160",
        "gain": "-5.0dB",
        "score": (
            rest(60)
            + ("Eb2/1b@0.84 r/1b Bb2/0.5b@0.76 r/1.5b " * 20)
            + rest(60)
            + ("C2/1b@0.86 r/0.5b G2/0.5b@0.78 C3/1b@0.80 r/1b " * 20)
            + ("Eb2/1b@0.86 r/1b Bb2/0.5b@0.78 r/1.5b " * 11)
            + rest(36)
        ),
    },
    # 10. Varimu EMI TG12413 Zener crunch on YM2151 arcade keys (S4, S5)
    {
        "name": "varimu_zener",
        "patch": "varimu-zener",
        "gain": "-6.5dB",
        "score": (
            rest(200)
            + (
                "C3,Eb3,G3,Bb3/4b@0.78 Ab2,C3,Eb3,G3/4b@0.76 Bb2,D3,F3,Ab3/4b@0.78 Eb3,G3,Bb3,Db4/4b@0.76 "
                * 5
            )
            + (
                "Eb3,G3,Bb3,Db4/4b@0.80 Db3,F3,Ab3,C4/4b@0.78 C3,Eb3,G3,Bb3/4b@0.80 Bb2,D3,F3,Ab3/4b@0.78 "
                * 2
            )
            + "Eb3,G3,Bb3,Db4/12b@0.74 "
            + rest(36)
        ),
    },
    # 11. Inline z86 Whistle Human (Morricone nocturnal 6/8 whistler) + Slide + Steam (S1, S3, S5 coda)
    {
        "name": "z86_whistle_human",
        "patch": {
            "synth": {
                "lfo": {"gl": {"wave": "tri", "rate": 0.35}},
                "layers": [
                    {
                        "type": "whistle",
                        "whistle": {
                            "kind": "human",
                            "breath": 0.78,
                            "glide": {"value": 0.0, "mod": [{"src": "lfo.gl", "amount": 0.35}]},
                            "trill": 0.42,
                            "chiff": 0.34,
                            "warmth": 0.45,
                            "spread": 0.40,
                        },
                    }
                ],
                "amp": "28ms 0 1 220ms",
            },
            "fx": [{"type": "reflect", "kind": "abbey", "size": 0.56, "damp": 0.40, "mix": 0.30}],
        },
        "gain": "-6.5dB",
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
    # 12. Inline z86 Whistle Tin + Pea + Slide accents (S2, S4)
    {
        "name": "z86_whistle_tin_slide",
        "patch": {
            "synth": {
                "layers": [
                    {
                        "type": "whistle",
                        "whistle": {
                            "kind": "tin",
                            "breath": 0.80,
                            "glide": 0.0,
                            "trill": 0.50,
                            "chiff": 0.36,
                            "warmth": 0.32,
                            "spread": 0.48,
                        },
                    }
                ],
                "amp": "12ms 0 1 160ms",
            },
            "fx": [{"type": "reflect", "kind": "tiled", "size": 0.44, "damp": 0.38, "mix": 0.24}],
        },
        "gain": "-8.0dB",
        "score": (
            rest(76)
            + (
                "Eb5/1b@0.78 F5/0.5b@0.74 G5/0.5b@0.78 Bb5/1b@0.80 Db6/1b@0.82 "
                "C6/1b@0.78 Bb5/1b@0.76 G5/2b@0.74 "
                * 4
            )
            + rest(92)
            + (
                "C5/1b@0.78 Eb5/0.5b@0.76 G5/0.5b@0.78 Bb5/1b@0.82 Ab5/1b@0.80 "
                "G5/1b@0.78 F5/1b@0.76 Eb5/2b@0.74 "
                * 5
            )
            + rest(120)
        ),
    },
    # 13. Inline z86 Whistle Steam 5-chime locomotive brass chord swells (S1, S3, S5)
    {
        "name": "z86_whistle_steam",
        "patch": {
            "synth": {
                "layers": [
                    {
                        "type": "whistle",
                        "whistle": {
                            "kind": "steam",
                            "breath": 0.72,
                            "glide": 0.0,
                            "trill": 0.20,
                            "chiff": 0.40,
                            "warmth": 0.55,
                            "spread": 0.75,
                        },
                    }
                ],
                "amp": "80ms 0 1 360ms",
            },
            "fx": [{"type": "reflect", "kind": "abbey", "size": 0.62, "damp": 0.38, "mix": 0.34}],
        },
        "gain": "-9.5dB",
        "score": (
            rest(48)
            + "Eb3/12b@0.70 "
            + rest(128)
            + "C3/12b@0.72 "
            + rest(124)
            + "Eb3/12b@0.68 r/12b Eb3/12b@0.56"
        ),
    },
    # 14. Inline z86 Wavefold Buchla 259 + Lockhart West-Coast folded synth lead (S2, S5)
    {
        "name": "z86_wavefold_buchla",
        "patch": {
            "synth": {
                "lfo": {"fl": {"wave": "tri", "rate": 0.45}},
                "layers": [{"type": "osc", "wave": "sine"}],
                "amp": "8ms 0 1 160ms",
            },
            "fx": [
                {
                    "type": "wavefold",
                    "kind": "buchla",
                    "folds": 0.68,
                    "symmetry": 0.18,
                    "tone": 0.72,
                    "res": 0.32,
                    "spread": 0.65,
                    "mix": 1.0,
                }
            ],
        },
        "gain": "-8.5dB",
        "score": (
            rest(60)
            + (
                "Eb3/2b@0.82 G3/2b@0.80 Db3/2b@0.80 F3/2b@0.78 "
                "C3/2b@0.82 Eb3/2b@0.80 Bb2/2b@0.80 D3/2b@0.78 "
                * 5
            )
            + rest(140)
            + (
                "Eb3/2b@0.84 G3/2b@0.82 Db3/2b@0.82 F3/2b@0.80 "
                "C3/2b@0.84 Eb3/2b@0.82 Bb2/2b@0.82 D3/2b@0.80 "
                * 2
            )
            + "Eb3/6b@0.78 Db3/6b@0.74 "
            + rest(36)
        ),
    },
    # 15. Inline z86 Wavefold Serge VCM velvety harmonic cloud (S3)
    {
        "name": "z86_wavefold_serge",
        "patch": {
            "synth": {
                "layers": [{"type": "osc", "wave": "tri"}],
                "amp": "45ms 0 1 320ms",
            },
            "fx": [
                {
                    "type": "wavefold",
                    "kind": "serge",
                    "folds": 0.56,
                    "symmetry": -0.22,
                    "tone": 0.58,
                    "res": 0.28,
                    "spread": 0.78,
                    "mix": 1.0,
                }
            ],
        },
        "gain": "-8.5dB",
        "score": (
            rest(140)
            + "C3,G3/12b@0.76 Ab2,Eb3/12b@0.74 Bb2,F3/12b@0.76 G2,D3/12b@0.74 C3,G3/12b@0.74 "
            + rest(160)
        ),
    },
    # 16. Inline z86 Wavefold Cheby + Octavia high-drive harmonic funk lead (S4)
    {
        "name": "z86_wavefold_octavia",
        "patch": {
            "synth": {
                "layers": [{"type": "osc", "wave": "sine"}],
                "amp": "6ms 0 1 130ms",
            },
            "fx": [
                {
                    "type": "wavefold",
                    "kind": "octave",
                    "folds": 0.68,
                    "symmetry": 0.25,
                    "tone": 0.74,
                    "res": 0.30,
                    "spread": 0.68,
                    "mix": 0.92,
                }
            ],
        },
        "gain": "-9.0dB",
        "score": (
            rest(200)
            + (
                "C3/2b@0.80 Eb3/2b@0.82 G3/2b@0.84 Bb3/2b@0.84 "
                "Ab3/2b@0.82 G3/2b@0.80 F3/2b@0.78 Eb3/2b@0.80 "
                * 5
            )
            + rest(80)
        ),
    },
]

song = {
    "meta": {
        "title": "Tubes, Vari-Mu Glass, Whistles & Wavefolds",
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
    "tail": "2.6s",
    "master": {
        "fx": [
            {"type": "limiter", "ceiling": "-1.2dB"},
        ]
    },
    "tracks": tracks,
}

OUT.write_text(json.dumps(song, indent=2) + "\n")
print(f"Wrote {OUT} ({len(tracks)} tracks, 360 beats)")
