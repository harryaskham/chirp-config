#!/usr/bin/env python3
"""Generate chirpers14-t4 v4: 'Silk Strings, Bamboo Mouthorgans, Analog Phasers, Beatbox & Horns' (z88).

Keeps chirpers14-t4's distinct Eb Mixolydian / C Dorian 6/8 + 4/4 groove world while showcasing
all 5 newly live z88 engines (mouthorgan, phasebank, silkstring, beatbox, horn):
- 15 new libguard-clean additive library patches strictly in mouthorgan-* (x5), phasebank-* (x5),
  and silkstring-* (x5);
- Inline beatbox (bkick, ksnare, tshat, liproll, throatbass) and horn (gramophone, megaphone,
  piano, underwater).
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


# 360 beats (~213 s) in Eb Mixolydian / C Dorian across 5 z88 movements:
# S1 (0..60b,    88 bpm, 6/8): Japanese Sho, Dan Bau, Guqin, Hulusi, Bi-Phase Pad & Underwater Horn
# S2 (60..140b, 124 bpm, 4/4): Human Beatbox Kit, Khene/Lusheng, Small Stone/Phase 90, Jet Phaser & Qanun Funk
# S3 (140..200b, 78 bpm, 6/8): Swung Nocturne — Gayageum, Bawu, Compact Phasing A, Liproll/Throatbass & Piano Horn
# S4 (200..280b,144 bpm, 4/4): High-Drive Sarod, Qanun, Beatbox Break, Megaphone/Gramophone Horn & Jet Phaser
# S5 (280..360b,124->72 bpm, 4/4->6/8): Full z88 Summit -> Sho, Dan Bau, Guqin & Underwater Horn 6/8 Dawn Coda

tracks = [
    # 1. Mouthorgan Japanese Gagaku Sho celestial aitake chord cloud (S1, S5 coda)
    {
        "name": "mouthorgan_sho",
        "patch": "mouthorgan-sho",
        "gain": "-4.5dB",
        "score": (
            "Eb4,Bb4/12b@0.74 Db4,Ab4/12b@0.72 C4,G4/12b@0.74 Bb3,F4/12b@0.72 Eb4,Bb4/12b@0.74 "
            + rest(220)
            + "Eb4,Bb4/8b@0.74 Db4,Ab4/8b@0.72 C4,G4/8b@0.74 Bb3,F4/8b@0.72 "
            "Ab3,Eb4/8b@0.74 Bb3,F4/4b@0.72 "
            "Eb4,Bb4/12b@0.68 Db4,Ab4/12b@0.64 Eb4,Bb4/12b@0.56"
        ),
    },
    # 2. Silkstring Vietnamese Dan Bau gourd monochord melody (S1, S5 coda)
    {
        "name": "silkstring_danbau",
        "patch": "silkstring-danbau",
        "gain": "-2.5dB",
        "score": (
            rest(6)
            + "Eb4/3b@0.82 G4/1.5b@0.80 Bb4/1.5b@0.84 Db5/3b@0.86 C5/3b@0.82 "
            "Bb4/3b@0.78 Ab4/1.5b@0.76 G4/1.5b@0.76 Eb4/6b@0.74 "
            "F4/3b@0.78 G4/1.5b@0.80 Bb4/1.5b@0.82 C5/3b@0.84 Bb4/3b@0.80 "
            "Ab4/3b@0.78 G4/3b@0.76 Eb4/6b@0.72 r/6b "
            + rest(264)
            + "Eb4/3b@0.78 Db4/1.5b@0.76 C4/1.5b@0.78 Bb3/3b@0.76 G3/3b@0.74 "
            "Ab3/3b@0.72 G3/3b@0.70 Eb3/6b@0.66 Bb3/3b@0.68 G3/3b@0.64 Eb3/6b@0.58"
        ),
    },
    # 3. Silkstring Chinese 7-string Guqin scholar's zither foundation (S1, S3, S5 coda)
    {
        "name": "silkstring_guqin",
        "patch": "silkstring-guqin",
        "gain": "-2.0dB",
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
    # 4. Mouthorgan Dai calabash Hulusi & Yunnan Bawu solo winds (S1, S3)
    {
        "name": "mouthorgan_hulusi_bawu",
        "patch": "mouthorgan-hulusi",
        "gain": "-4.0dB",
        "score": (
            rest(24)
            + "Bb4/3b@0.76 C5/1.5b@0.74 Db5/1.5b@0.78 Eb5/6b@0.78 "
            "Db5/3b@0.74 C5/3b@0.72 Bb4/6b@0.72 G4/6b@0.70 Eb4/6b@0.68 "
            + rest(80)
            + "C5/3b@0.80 Bb4/1.5b@0.78 G4/1.5b@0.78 Ab4/3b@0.80 G4/3b@0.78 "
            "F4/3b@0.76 G4/1.5b@0.78 Bb4/1.5b@0.80 C5/6b@0.82 "
            "Db5/3b@0.80 C5/1.5b@0.78 Bb4/1.5b@0.76 G4/3b@0.76 F4/3b@0.74 "
            "Eb4/3b@0.74 G4/3b@0.76 C5/6b@0.74 r/12b "
            + rest(160)
        ),
    },
    # 5. Phasebank Mu-Tron Bi-Phase & Schulte Compact Phasing A analog clouds (S1, S3, S5)
    {
        "name": "phasebank_biphase",
        "patch": "phasebank-biphase",
        "gain": "-5.5dB",
        "score": (
            "Eb3,G3,Bb3/12b@0.72 Db3,F3,Ab3/12b@0.70 C3,Eb3,G3/12b@0.72 Bb2,D3,F3/12b@0.70 Eb3,G3,Bb3/12b@0.72 "
            + rest(80)
            + "C3,Eb3,G3/12b@0.74 Ab2,C3,Eb3/12b@0.72 Bb2,D3,F3/12b@0.74 G2,Bb2,D3/12b@0.72 C3,Eb3,G3/12b@0.72 "
            + rest(80)
            + "Eb3,G3,Bb3/8b@0.74 Db3,F3,Ab3/8b@0.72 C3,Eb3,G3/8b@0.74 Bb2,D3,F3/8b@0.72 "
            "Ab2,C3,Eb3/8b@0.74 Bb2,D3,F3/4b@0.72 Eb3,G3,Bb3/12b@0.68 Db3,F3,Ab3/12b@0.64 Eb3,G3,Bb3/12b@0.56"
        ),
    },
    # 6. Phasebank Roland AP-7 Jet Phaser psychedelic Minimoog bass (S2, S4, S5)
    {
        "name": "phasebank_jetphase",
        "patch": "phasebank-jetphase",
        "gain": "-4.5dB",
        "score": (
            rest(60)
            + (
                "Eb2/1b@0.86 r/0.5b Eb2/0.5b@0.80 G2/1b@0.84 Bb2/1b@0.86 "
                "Db2/1b@0.84 r/0.5b Db2/0.5b@0.78 F2/1b@0.82 Ab2/1b@0.84 "
                "C2/1b@0.84 r/0.5b C2/0.5b@0.78 Eb2/1b@0.82 G2/1b@0.84 "
                "Bb1/1b@0.86 D2/1b@0.82 F2/1b@0.84 Bb2/1b@0.86 "
                * 5
            )
            + rest(60)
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
    # 7. Mouthorgan Lao Khene & Miao Lusheng rhythmic Mor Lam brass-reed lead (S2, S5)
    {
        "name": "mouthorgan_khene",
        "patch": "mouthorgan-khene",
        "gain": "-5.5dB",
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
    # 8. Phasebank Small Stone clavinet funk stabs (S2, S4, S5)
    {
        "name": "phasebank_smallstone",
        "patch": "phasebank-smallstone",
        "gain": "-4.5dB",
        "score": (
            rest(60)
            + (
                "Eb3,G3,Bb3/2b@0.82 r/2b Db3,F3,Ab3/2b@0.80 r/2b C3,Eb3,G3/2b@0.82 r/2b Bb2,D3,F3/2b@0.80 r/2b "
                * 5
            )
            + rest(60)
            + (
                "C3,Eb3,G3/2b@0.82 r/2b Ab2,C3,Eb3/2b@0.80 r/2b Bb2,D3,F3/2b@0.82 r/2b Eb3,G3,Bb3/2b@0.80 r/2b "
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
    # 9. Silkstring Korean 12-string Gayageum nonghyeon nocturnal solo (S3)
    {
        "name": "silkstring_gayageum",
        "patch": "silkstring-gayageum",
        "gain": "-1.5dB",
        "score": (
            rest(140)
            + "C4/3b@0.84 Eb4/1.5b@0.80 G4/1.5b@0.82 Bb4/3b@0.84 G4/3b@0.80 "
            "Ab3/3b@0.82 C4/1.5b@0.80 Eb4/1.5b@0.82 G4/6b@0.80 "
            "Bb3/3b@0.82 D4/1.5b@0.80 F4/1.5b@0.82 Ab4/3b@0.84 F4/3b@0.80 "
            "G3/3b@0.80 Bb3/1.5b@0.78 D4/1.5b@0.80 F4/6b@0.78 "
            "C4/6b@0.82 G4/6b@0.78 "
            + rest(160)
        ),
    },
    # 10. Silkstring North Indian Sarod high-drive meend lead (S4, S5)
    {
        "name": "silkstring_sarod",
        "patch": "silkstring-sarod",
        "gain": "-2.5dB",
        "score": (
            rest(200)
            + (
                "C4/0.5b@0.86 Bb3/0.5b@0.82 G3/1b@0.88 F3/1b@0.84 Eb3/1b@0.84 "
                "F3/0.5b@0.84 G3/0.5b@0.82 Bb3/1b@0.88 C4/2b@0.90 "
                "Db4/1b@0.86 C4/0.5b@0.84 Bb3/0.5b@0.82 G3/1b@0.86 F3/1b@0.84 "
                "Eb3/2b@0.82 G3/1b@0.86 Bb3/1b@0.88 "
                * 5
            )
            + rest(80)
        ),
    },
    # 11. Silkstring Arabic/Turkish triple-course Qanun shimmering arpeggios (S2, S4, S5)
    {
        "name": "silkstring_qanun",
        "patch": "silkstring-qanun",
        "gain": "-3.0dB",
        "score": (
            rest(76)
            + (
                "Eb4/0.5b@0.82 G4/0.5b@0.80 Bb4/0.5b@0.84 Db5/0.5b@0.82 "
                "C5/0.5b@0.80 Bb4/0.5b@0.78 Ab4/0.5b@0.80 G4/0.5b@0.78 "
                * 16
            )
            + rest(60)
            + (
                "C5/0.5b@0.84 Eb5/0.5b@0.82 G5/0.5b@0.86 Bb5/0.5b@0.84 "
                "Ab5/0.5b@0.82 G5/0.5b@0.80 F5/0.5b@0.82 Eb5/0.5b@0.80 "
                * 20
            )
            + ("Eb4/0.5b@0.84 G4/0.5b@0.82 Bb4/0.5b@0.86 Db5/0.5b@0.84 " * 11)
            + rest(58)
        ),
    },
    # 12. Inline z88 Human Beatbox kick & liproll bass percussion (S2, S3, S4, S5)
    {
        "name": "z88_beatbox_kick",
        "patch": {
            "synth": {
                "layers": [
                    {
                        "type": "beatbox",
                        "beatbox": {
                            "kind": "bkick",
                            "mouth": 0.45,
                            "tight": 0.65,
                            "pressure": 0.88,
                            "prox": 0.72,
                            "grit": 0.35,
                        },
                    }
                ],
                "amp": "2ms 0 1 110ms",
            }
        },
        "gain": "-3.5dB",
        "score": (
            rest(60)
            + ("C2/1b@0.90 r/1b C2/0.5b@0.82 r/1.5b " * 20)
            + ("C2/3b@0.78 r/3b " * 10)
            + ("C2/1b@0.92 r/0.5b C2/0.5b@0.82 r/1b C2/0.5b@0.80 r/0.5b " * 20)
            + ("C2/1b@0.90 r/1b C2/0.5b@0.82 r/1.5b " * 11)
            + rest(36)
        ),
    },
    # 13. Inline z88 Human Beatbox K-snare & TS-hat rhythmic chops (S2, S4, S5)
    {
        "name": "z88_beatbox_snare",
        "patch": {
            "synth": {
                "layers": [
                    {
                        "type": "beatbox",
                        "beatbox": {
                            "kind": "ksnare",
                            "mouth": 0.68,
                            "tight": 0.72,
                            "pressure": 0.84,
                            "prox": 0.45,
                            "grit": 0.55,
                        },
                    }
                ],
                "amp": "2ms 0 1 90ms",
            },
            "fx": [{"type": "reflect", "kind": "tiled", "size": 0.34, "damp": 0.42, "mix": 0.22}],
        },
        "gain": "-5.0dB",
        "score": (
            rest(60)
            + ("r/1b C4/1b@0.84 r/1b C4/1b@0.86 " * 20)
            + rest(60)
            + ("r/1b C4/0.5b@0.86 r/0.5b r/1b C4/0.5b@0.88 C4/0.5b@0.74 " * 20)
            + ("r/1b C4/1b@0.86 r/1b C4/1b@0.88 " * 11)
            + rest(36)
        ),
    },
    # 14. Inline z88 Human Beatbox Throatbass sub-drone in 6/8 nocturne (S3)
    {
        "name": "z88_beatbox_throat",
        "patch": {
            "synth": {
                "layers": [
                    {
                        "type": "beatbox",
                        "beatbox": {
                            "kind": "throatbass",
                            "mouth": 0.38,
                            "tight": 0.35,
                            "pressure": 0.82,
                            "prox": 0.65,
                            "grit": 0.58,
                        },
                    }
                ],
                "amp": "25ms 0 1 240ms",
            },
            "fx": [
                {
                    "type": "horn",
                    "kind": "piano",
                    "flare": 0.62,
                    "drive": 0.25,
                    "space": 0.75,
                    "color": 0.60,
                    "spread": 0.78,
                    "mix": 0.68,
                }
            ],
        },
        "gain": "-5.0dB",
        "score": (
            rest(140)
            + "C2/12b@0.80 Ab1/12b@0.78 Bb1/12b@0.80 G1/12b@0.78 C2/12b@0.78 "
            + rest(160)
        ),
    },
    # 15. Inline z88 Horn (Underwater & Gramophone/Megaphone) on Lusheng/Compacta textures (S1, S4, S5)
    {
        "name": "z88_horn_chamber",
        "patch": {
            "synth": {
                "layers": [
                    {
                        "type": "mouthorgan",
                        "mouthorgan": {
                            "kind": "lusheng",
                            "warmth": 0.55,
                            "spread": 0.72,
                            "breath": 0.74,
                            "cluster": 0.68,
                            "flutter": 0.20,
                        },
                    }
                ],
                "amp": "24ms 0 1 260ms",
            },
            "fx": [
                {
                    "type": "horn",
                    "kind": "underwater",
                    "flare": 0.58,
                    "drive": 0.30,
                    "space": 0.78,
                    "color": 0.56,
                    "spread": 0.82,
                    "mix": 0.76,
                },
                {
                    "type": "phasebank",
                    "kind": "compacta",
                    "rate": 0.26,
                    "depth": 0.80,
                    "color": 0.68,
                    "center": 0.48,
                    "spread": 0.82,
                    "mix": 0.55,
                },
            ],
        },
        "gain": "-5.0dB",
        "score": (
            rest(12)
            + "Eb3,Bb3/12b@0.74 Db3,Ab3/12b@0.72 C3,G3/12b@0.74 Bb2,F3/12b@0.72 "
            + rest(140)
            + ("C4,G4/2b@0.80 r/2b Ab3,Eb4/2b@0.78 r/2b Bb3,F4/2b@0.80 r/2b Eb4,Bb4/2b@0.78 r/2b " * 5)
            + rest(44)
            + "Eb3,Bb3/12b@0.70 Db3,Ab3/12b@0.66 Eb3,Bb3/12b@0.58"
        ),
    },
]

song = {
    "meta": {
        "title": "Silk Strings, Bamboo Mouthorgans, Analog Phasers, Beatbox & Horns",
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
