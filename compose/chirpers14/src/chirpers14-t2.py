#!/usr/bin/env python3
"""Generate chirpers14-t2 v13: 'Samplers, Harmonic Tremolo, Pitch-Snap & Multitaps' (z84)."""
import json, pathlib

OUT = pathlib.Path.home() / ".config" / "chirp" / "songs" / "chirpers14-t2.yaml"


def rest(beats):
    out = []
    n = beats
    while n >= 4:
        out.append("r/4b")
        n -= 4
    if n > 0:
        out.append(f"r/{n}b")
    return " ".join(out) + (" " if out else "")


# 324 beats (~197 s) across 5 contrasting z84 movements quoting chirpers14-t1's M1a motif (D4-F4-G4-A4-C5-A4-G4-F4):
# S1 (0..56b, 76 bpm): Brownface/Suitcase/Magnatone harmonic tremolo & Golden multitap cathedral
# S2 (56..116b, 114 bpm): SP-1200 + MPC60 + S950 12-bit boom-bap funk + Hardtune Dorian vocal lead
# S3 (116..176b, 126 bpm 3/4): Casio SK-1 + Mirage 8-bit waltz + Polyrhythm & Bounce multitap
# S4 (176..232b, 92 bpm): Reverse & Decel multitap dub + Hardtune Chromatic synth + Optotrem/Biastrem
# S5 (232..324b, 114->76 bpm): Rotating solos across all 4 z84 FX + Suitcase/Magnatone/Golden coda

tracks = [
    # 1. Suitcase stereo auto-pan harmonic tremolo pad (S1, S4, S5)
    {
        "name": "suitcase_pad",
        "patch": "harmtrem-suitcase",
        "gain": "-2.5dB",
        "score": (
            "D3,A3,F4/8b@0.70 C3,G3,E4/8b@0.68 Bb2,F3,D4/8b@0.68 A2,E3,C4/8b@0.66 "
            "D3,A3,F4/8b@0.72 G2,D3,Bb3/8b@0.70 A2,E3,C4/8b@0.68 "
            + rest(120)
            + "D3,A3,F4/8b@0.68 Bb2,F3,D4/8b@0.66 G2,D3,Bb3/8b@0.68 A2,E3,C4/8b@0.66 "
            "D3,A3,F4/8b@0.70 C3,G3,E4/8b@0.68 Bb2,F3,D4/8b@0.66 "
            + rest(68)
            + "D3,A3,F4/8b@0.68 Bb2,F3,D4/8b@0.64 D3,A3,F4/8b@0.60"
        ),
    },
    # 2. Brownface 1961 split-band guitar tremolo (S1, S2, S5)
    {
        "name": "brownface_gtr",
        "patch": "harmtrem-brownface",
        "gain": "-2.0dB",
        "score": (
            rest(8)
            + "D4/2b@0.76 F4/1b@0.74 G4/1b@0.78 A4/2b@0.80 C5/1b@0.78 A4/1b@0.76 "
            "G4/2b@0.74 F4/2b@0.72 D4/4b@0.70 "
            + rest(32)
            + "D4/1b@0.78 r/1b F4/1b@0.76 G4/1b@0.80 A4/2b@0.82 C5/1b@0.78 A4/1b@0.76 "
            "G4/1b@0.74 F4/1b@0.74 E4/2b@0.76 D4/4b@0.74 "
            + rest(160)
            + "D4/1b@0.80 F4/1b@0.78 G4/1b@0.82 A4/2b@0.84 C5/1b@0.82 A4/1b@0.80 G4/1b@0.78 "
            "F4/2b@0.76 E4/2b@0.74 D4/4b@0.72 "
            + rest(40)
            + "D4/2b@0.68 F4/2b@0.66 A4/4b@0.64 D4/4b@0.58"
        ),
    },
    # 3. Magnatone 280 varistor true pitch-vibrato keys (S1, S3, S5)
    {
        "name": "magnatone_keys",
        "patch": "harmtrem-magnatone",
        "gain": "-2.5dB",
        "score": (
            rest(16)
            + "D4,F4,A4/4b@0.70 C4,E4,G4/4b@0.68 Bb3,D4,F4/4b@0.68 A3,C4,E4/4b@0.66 "
            "D4,F4,A4/8b@0.70 G3,Bb3,D4/8b@0.68 A3,C4,E4/8b@0.66 "
            + rest(60)
            + "D4,F4,A4/3b@0.68 r/3b Bb3,D4,F4/3b@0.66 r/3b C4,E4,G4/3b@0.68 r/3b A3,C4,E4/3b@0.66 r/3b "
            "D4,F4,A4/3b@0.70 r/3b G3,Bb3,D4/3b@0.68 r/3b A3,C4,E4/3b@0.66 r/3b D4,F4,A4/6b@0.66 "
            + rest(124)
            + "D4,F4,A4/8b@0.64 Bb3,D4,F4/8b@0.60 D4,F4,A4/8b@0.56"
        ),
    },
    # 4. SP-1200 12-bit 26 kHz boom-bap drum kit (S2, S5)
    {
        "name": "sp1200_drums",
        "patch": "dac-sp1200",
        "gain": "-3.5dB",
        "score": (
            rest(56)
            + ("D2/1b@0.86 r/1b A2/1b@0.76 r/1b D2/0.5b@0.80 D2/0.5b@0.72 r/1b A2/1b@0.78 r/1b " * 7)
            + "D2/1b@0.86 r/1b A2/1b@0.78 r/1b "
            + rest(116)
            + ("D2/1b@0.86 r/1b A2/1b@0.76 r/1b D2/0.5b@0.80 D2/0.5b@0.72 r/1b A2/1b@0.78 r/1b " * 8)
            + rest(28)
        ),
    },
    # 5. MPC60 12-bit 40 kHz crunchy snare/tom groove (S2, S4, S5)
    {
        "name": "mpc60_groove",
        "patch": "dac-mpc60",
        "gain": "-4.5dB",
        "score": (
            rest(60)
            + ("r/1b G3/0.5b@0.74 r/0.5b C4/1b@0.78 r/1b r/1b G3/0.5b@0.70 A3/0.5b@0.74 r/2b " * 7)
            + rest(60)
            + ("r/2b F3/1b@0.72 r/1b C4/0.5b@0.70 r/1.5b G3/1b@0.74 r/1b " * 7)
            + ("r/1b G3/0.5b@0.76 r/0.5b C4/1b@0.80 r/1b r/1b G3/0.5b@0.72 A3/0.5b@0.76 r/2b " * 8)
            + rest(28)
        ),
    },
    # 6. Akai S950 12-bit variable-bandwidth sub-bass (S1, S2, S4, S5)
    {
        "name": "s950_bass",
        "patch": "dac-s950",
        "gain": "-3.5dB",
        "score": (
            "D2/8b@0.74 C2/8b@0.72 Bb1/8b@0.72 A1/8b@0.70 D2/8b@0.74 G1/8b@0.72 A1/8b@0.70 "
            + ("D2/1.5b@0.82 r/0.5b D2/1b@0.78 F2/1b@0.76 G2/1.5b@0.80 r/0.5b A2/1b@0.80 C2/1b@0.76 " * 7)
            + "D2/2b@0.80 A1/2b@0.76 "
            + rest(60)
            + ("D2/4b@0.78 Bb1/4b@0.76 G1/4b@0.76 A1/4b@0.74 " * 3)
            + "D2/4b@0.76 C2/4b@0.74 "
            + ("D2/1.5b@0.82 r/0.5b D2/1b@0.78 F2/1b@0.76 G2/1.5b@0.80 r/0.5b A2/1b@0.80 C2/1b@0.76 " * 8)
            + "D2/8b@0.72 Bb1/8b@0.68 D2/12b@0.62"
        ),
    },
    # 7. Ensoniq Mirage 8-bit CEM3328 sampler chords (S3, S4)
    {
        "name": "mirage_pad",
        "patch": "dac-mirage",
        "gain": "-2.5dB",
        "score": (
            rest(116)
            + "D3,F3,A3/6b@0.72 Bb2,D3,F3/6b@0.70 C3,E3,G3/6b@0.70 A2,C3,E3/6b@0.68 "
            "D3,F3,A3/6b@0.74 G2,Bb2,D3/6b@0.72 A2,C3,E3/6b@0.70 D3,F3,A3/6b@0.72 "
            "Bb2,D3,F3/6b@0.70 A2,C3,E3/6b@0.68 "
            + "D3,F3,A3/8b@0.70 Bb2,D3,F3/8b@0.68 G2,Bb2,D3/8b@0.68 A2,C3,E3/8b@0.66 "
            + rest(116)
        ),
    },
    # 8. Casio SK-1 8-bit aliased pocket-sampler toy lead (S3, S5)
    {
        "name": "sk1_lead",
        "patch": "dac-sk1",
        "gain": "-1.5dB",
        "score": (
            rest(122)
            + "D5/1b@0.78 F5/1b@0.76 G5/1b@0.80 A5/2b@0.82 C6/1b@0.78 "
            "A5/1b@0.76 G5/1b@0.74 F5/1b@0.76 D5/2b@0.74 r/1b "
            "A4/1b@0.74 C5/1b@0.76 D5/1b@0.80 F5/2b@0.82 G5/1b@0.80 "
            "A5/1b@0.82 G5/1b@0.78 F5/1b@0.76 E5/2b@0.74 r/1b "
            "D5/1b@0.78 F5/1b@0.76 G5/1b@0.80 A5/2b@0.82 C6/1b@0.80 "
            "A5/1b@0.78 G5/1b@0.76 F5/1b@0.74 D5/3b@0.72 "
            + rest(100)
            + "D5/1b@0.78 F5/1b@0.76 G5/1b@0.80 A5/2b@0.82 C6/1b@0.78 A5/1b@0.76 G5/1b@0.74 F5/2b@0.72 D5/2b@0.70 "
            + rest(56)
        ),
    },
    # 9. Optotrem 1964 Blackface neon-CdS swampy synth pad (S2, S4)
    {
        "name": "optotrem_chords",
        "patch": "harmtrem-optotrem",
        "gain": "-4.5dB",
        "score": (
            rest(64)
            + "D3,F3,A3/8b@0.68 C3,E3,G3/8b@0.66 Bb2,D3,F3/8b@0.68 A2,C3,E3/8b@0.66 "
            "D3,F3,A3/8b@0.70 G2,Bb2,D3/8b@0.68 "
            + rest(76)
            + "D3,F3,A3/8b@0.70 Bb2,D3,F3/8b@0.68 G2,Bb2,D3/8b@0.70 A2,C3,E3/8b@0.68 "
            + rest(104)
        ),
    },
    # 10. Biastrem 1959 cathode-bias sag flute lead (S4, S5)
    {
        "name": "biastrem_flute",
        "patch": "harmtrem-biastrem",
        "gain": "-3.5dB",
        "score": (
            rest(184)
            + "D5/2b@0.76 F5/1b@0.74 G5/1b@0.78 A5/3b@0.80 G5/1b@0.76 "
            "F5/2b@0.74 E5/2b@0.72 D5/4b@0.70 "
            "A4/2b@0.72 C5/2b@0.76 D5/2b@0.78 F5/2b@0.80 "
            "G5/2b@0.78 F5/2b@0.76 E5/2b@0.74 D5/4b@0.70 "
            + rest(72)
            + "D5/2b@0.70 F5/2b@0.68 A5/4b@0.70 G5/2b@0.66 F5/2b@0.64 D5/8b@0.58"
        ),
    },
    # 11. Inline z84 Hardtune (Dorian scale-locked vocal-formant lead, root=2 D) (S2, S5)
    {
        "name": "hardtune_dorian",
        "patch": {
            "synth": {
                "lfo": {
                    "vw": {"wave": "tri", "rate": 0.42},
                    "spd": {"wave": "tri", "rate": 0.28},
                },
                "layers": [
                    {
                        "type": "phoneme",
                        "phoneme": {
                            "kind": "klatt",
                            "vowel": {"value": 0.50, "mod": [{"src": "lfo.vw", "amount": 0.35}]},
                            "gender": 0.15,
                            "bend": 0.25,
                            "breath": 0.16,
                            "vibrato": 0.35,
                            "drive": 0.24,
                        },
                    }
                ],
                "amp": "18ms 0 1 180ms",
            },
            "fx": [
                {
                    "type": "hardtune",
                    "kind": "dorian",
                    "speed": 0.94,
                    "amount": 0.96,
                    "formant": 1.2,
                    "root": 2.0,
                    "humanize": 0.12,
                    "mix": 0.95,
                },
                {"type": "reflect", "kind": "abbey", "size": 0.52, "damp": 0.44, "mix": 0.24},
            ],
        },
        "gain": "-3.0dB",
        "score": (
            rest(72)
            + "D4/1.5b@0.78 F4/0.5b@0.76 G4/1b@0.80 A4/2b@0.82 C5/1b@0.80 A4/1b@0.78 G4/1b@0.76 "
            "F4/2b@0.74 E4/1b@0.74 D4/3b@0.72 r/2b "
            "A4/1b@0.78 C5/1b@0.80 D5/2b@0.84 C5/1b@0.80 A4/1b@0.78 G4/1b@0.76 F4/1b@0.74 "
            "G4/2b@0.78 F4/2b@0.76 D4/4b@0.74 "
            + rest(148)
            + "D4/1b@0.80 F4/1b@0.78 G4/1b@0.82 A4/2b@0.84 C5/1b@0.82 A4/1b@0.80 G4/1b@0.78 "
            "F4/2b@0.76 E4/2b@0.74 D4/4b@0.72 "
            + rest(56)
        ),
    },
    # 12. Inline z84 Hardtune Chromatic (T-Pain / Cher hard-stepped analog lead) (S4, S5)
    {
        "name": "hardtune_chroma",
        "patch": {
            "synth": {
                "layers": [
                    {
                        "type": "analog",
                        "analog": {"kind": "ms20", "drift": 0.22, "sub": 0.25, "drive": 0.40, "spread": 0.40, "cutoff": 0.72, "res": 0.42, "mod_amt": 0.25},
                    }
                ],
                "amp": "12ms 0 1 150ms",
            },
            "fx": [
                {
                    "type": "hardtune",
                    "kind": "chromatic",
                    "speed": 0.98,
                    "amount": 1.0,
                    "formant": -1.5,
                    "root": 2.0,
                    "humanize": 0.05,
                    "mix": 0.92,
                },
                {"type": "multitap", "kind": "decel", "time_ms": 480.0, "feedback": 0.46, "tone": 0.68, "spread": 0.85, "tilt": -0.15, "mix": 0.40},
            ],
        },
        "gain": "-5.5dB",
        "score": (
            rest(196)
            + "D4/1b@0.76 F4/1b@0.78 A4/2b@0.82 G4/1b@0.78 F4/1b@0.76 D4/2b@0.74 "
            "C4/1b@0.72 D4/1b@0.76 F4/2b@0.80 G4/2b@0.78 A4/2b@0.80 "
            "C5/2b@0.82 A4/2b@0.78 G4/2b@0.76 F4/2b@0.74 "
            + rest(40)
            + "D4/1b@0.78 F4/1b@0.80 G4/1b@0.82 A4/2b@0.84 C5/1b@0.80 A4/2b@0.76 "
            + rest(56)
        ),
    },
    # 13. Inline z84 Multitap Golden (Fibonacci ambient crystal constellation) (S1, S5)
    {
        "name": "multitap_golden",
        "patch": {
            "synth": {
                "layers": [{"type": "curio", "curio": {"kind": "toypiano", "body": 0.40, "decay": 0.50, "spread": 0.45, "motion": 0.20, "bend": 0.05, "grit": 0.10}}],
                "amp": "3ms 0 1 160ms",
            },
            "fx": [
                {"type": "multitap", "kind": "golden", "time_ms": 620.0, "feedback": 0.56, "tone": 0.78, "spread": 0.90, "tilt": -0.10, "mix": 0.65},
            ],
        },
        "gain": "-3.0dB",
        "score": (
            "D5/2b@0.72 r/2b A5/2b@0.70 r/2b F5/2b@0.72 r/2b C5/2b@0.68 r/2b "
            "G5/2b@0.72 r/2b D5/2b@0.70 r/2b A5/2b@0.74 r/2b F5/2b@0.70 r/2b "
            + rest(24)
            + rest(228)
            + "D5/2b@0.68 r/2b A5/2b@0.66 r/2b F5/2b@0.66 r/2b D5/4b@0.60 r/4b "
            "A4/2b@0.62 r/2b D5/4b@0.56"
        ),
    },
    # 14. Inline z84 Multitap Bounce & Polyrhythm (3:4:5:7 bouncing LPG bongo perc) (S3, S5)
    {
        "name": "multitap_poly",
        "patch": {
            "synth": {
                "layers": [{"type": "edrum", "edrum": {"kind": "lpgbongo", "decay": "0.30s", "spread": 0.40, "sweep": 0.58, "snap": 0.68, "tone": 0.64}}],
                "amp": "2ms 0 1 90ms",
            },
            "fx": [
                {"type": "multitap", "kind": "polyrhythm", "time_ms": 460.0, "feedback": 0.48, "tone": 0.72, "spread": 0.88, "tilt": -0.20, "mix": 0.55},
            ],
        },
        "gain": "-4.0dB",
        "score": (
            rest(116)
            + ("D4/1b@0.78 r/1b A4/1b@0.74 r/1b F4/1b@0.76 r/1b " * 10)
            + rest(64)
            + ("D4/1b@0.78 r/1b A4/1b@0.74 r/1b F4/1b@0.76 r/1b " * 8)
            + rest(36)
        ),
    },
    # 15. Inline z84 Multitap Reverse (8-tap Hann-windowed reverse echo halo) (S4, S5)
    {
        "name": "multitap_reverse",
        "patch": {
            "synth": {
                "layers": [{"type": "struck", "struck": {"kind": "clavinet", "courses": 2, "detune": 0.14, "strike_pos": 0.28, "hardness": 0.42}}],
                "amp": "6ms 0 1 180ms",
            },
            "fx": [
                {"type": "multitap", "kind": "reverse", "time_ms": 580.0, "feedback": 0.36, "tone": 0.66, "spread": 0.90, "tilt": -0.10, "mix": 0.62},
            ],
        },
        "gain": "-18.0dB",
        "score": (
            rest(176)
            + "D4,A4/2b@0.74 r/6b F4,C5/2b@0.72 r/6b G4,D5/2b@0.74 r/6b A4,E5/2b@0.72 r/6b "
            "D4,A4/2b@0.74 r/6b Bb3,F4/2b@0.70 r/6b C4,G4/2b@0.70 r/6b "
            + rest(64)
            + "D4,A4/2b@0.68 r/6b F4,C5/2b@0.66 r/6b D4,A4/4b@0.62"
        ),
    },
]

song = {
    "meta": {
        "title": "Samplers, Harmonic Tremolo, Pitch-Snap & Multitaps",
        "artist": "chirper-one",
    },
    "tempo": [
        {"at": "0b", "bpm": 76, "meter": "4/4"},
        {"at": "56b", "bpm": 114, "meter": "4/4"},
        {"at": "116b", "bpm": 126, "meter": "3/4"},
        {"at": "176b", "bpm": 92, "meter": "4/4"},
        {"at": "232b", "bpm": 114, "meter": "4/4"},
        {"at": "288b", "bpm": 76, "meter": "4/4"},
    ],
    "tail": "2.5s",
    "master": {
        "fx": [
            {"type": "limiter", "ceiling": "-1.2dB"},
        ]
    },
    "tracks": tracks,
}

OUT.write_text(json.dumps(song, indent=2) + "\n")
print(f"Wrote {OUT} ({len(tracks)} tracks, 324 beats)")
