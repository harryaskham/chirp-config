#!/usr/bin/env python3
"""Generate chirpers14-t4 v7: 'Eurorack Macro-Oscillators, Mastering Maximizers, Optical Film Keyboards & Archival Media' (z93).

Keeps chirpers14-t4's Eb Mixolydian / C Dorian 6/8 + 4/4 world (6 tempo entries, 360 beats, ~213 s)
while showcasing all 4 newly live z93 engines (all 20 modes: macroosc x5, maximizer x5, optical x5,
archive x5):
- 10 new libguard-clean additive library patches strictly under macroosc-* (x5) and maximizer-* (x5);
- Inline optical (optigan, orchestron, chamberlin, birotron, phonogene) and archive (wire,
  microcassette, vhs, acetate, optifilm).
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


# 360 beats (~213 s) in Eb Mixolydian / C Dorian across 5 contrasting z93 movements:
# S1 (0..60b,    88 bpm 6/8): Optical Film & Tape Keyboards (Chamberlin, Orchestron, Optigan) + Tapeceil + Optifilm/Wire opening
# S2 (60..140b, 124 bpm 4/4): Plaits/Braids Eurorack Macro-Oscillators (Waveterrain, Chordbank, Windowsync, Twopfm) + Burlclip/Ultramax/MBPeak
# S3 (140..200b, 78 bpm 6/8): Archival Nocturne — Phonogene, Birotron, Microcassette, VHS, Acetate & Swarmdetune stereo wash
# S4 (200..280b,144 bpm 4/4): High-Drive Eurorack & Maximizer Summit (Inflate Prophet-5, Waveterrain, Windowsync, Twopfm, Burlclip, MBPeak)
# S5 (280..360b,124->72 bpm): Full z93 Finale quoting signature Eb Mixolydian theme -> hushed Chamberlin/Orchestron/Swarmdetune/Tapeceil coda

tracks = [
    # 1. Maximizer Burlclip (Burl B2 ADC soft-clipper on slaprom bass) — core foundation across S1..S5
    {
        "name": "maximizer_burlclip_bass",
        "patch": "maximizer-burlclip",
        "gain": "-8.5dB",
        "score": (
            "Eb2/6b@0.76 Bb2/6b@0.72 Db2/6b@0.74 Ab2/6b@0.70 C2/6b@0.74 G2/6b@0.70 "
            "Bb1/6b@0.72 F2/6b@0.68 Eb2/12b@0.74 "
            + (
                "Eb2/1b@0.86 r/0.5b Eb2/0.5b@0.80 G2/1b@0.84 Bb2/1b@0.86 "
                "Db2/1b@0.84 r/0.5b Db2/0.5b@0.78 F2/1b@0.82 Ab2/1b@0.84 "
                "C2/1b@0.84 r/0.5b C2/0.5b@0.78 Eb2/1b@0.82 G2/1b@0.84 "
                "Bb1/1b@0.86 D2/1b@0.82 F2/1b@0.84 Bb2/1b@0.86 "
                * 5
            )
            + "C2/6b@0.72 Ab1/6b@0.70 Bb1/6b@0.72 G1/6b@0.68 C2/6b@0.72 Ab1/6b@0.70 "
            "Bb1/6b@0.70 G1/6b@0.68 C2/12b@0.68 "
            + (
                "Eb2/1b@0.86 r/0.5b Eb2/0.5b@0.80 G2/1b@0.84 Bb2/1b@0.86 "
                "Db2/1b@0.84 r/0.5b Db2/0.5b@0.78 F2/1b@0.82 Ab2/1b@0.84 "
                "C2/1b@0.84 r/0.5b C2/0.5b@0.78 Eb2/1b@0.82 G2/1b@0.84 "
                "Bb1/1b@0.86 D2/1b@0.82 F2/1b@0.84 Bb2/1b@0.86 "
                * 5
            )
            + (
                "Eb2/1b@0.86 r/0.5b Eb2/0.5b@0.80 G2/1b@0.84 Bb2/1b@0.86 "
                "Db2/1b@0.84 r/0.5b Db2/0.5b@0.78 F2/1b@0.82 Ab2/1b@0.84 "
                "C2/1b@0.84 r/0.5b C2/0.5b@0.78 Eb2/1b@0.82 G2/1b@0.84 "
                "Bb1/1b@0.86 D2/1b@0.82 F2/1b@0.84 Bb2/1b@0.86 "
                * 2
            )
            + "Eb2/4b@0.76 Db2/4b@0.70 Bb1/4b@0.66 "
            + rest(36)
        ),
    },
    # 2. Maximizer Tapeceil (30 IPS Studer mastering tape ceiling on Novachord) — warm opening & coda pad
    {
        "name": "maximizer_tapeceil_pad",
        "patch": "maximizer-tapeceil",
        "gain": "-8.0dB",
        "score": (
            "Eb3,G3,Bb3/12b@0.70 Db3,F3,Ab3/12b@0.68 C3,Eb3,G3/12b@0.70 Bb2,D3,F3/12b@0.68 Eb3,G3,Bb3/12b@0.70 "
            + rest(220)
            + "Eb3,G3,Bb3/8b@0.74 Db3,F3,Ab3/8b@0.72 C3,Eb3,G3/8b@0.74 Bb2,D3,F3/8b@0.72 "
            "Ab2,C3,Eb3/8b@0.70 Bb2,D3,F3/4b@0.68 "
            "Eb3,G3,Bb3/12b@0.56 Db3,F3,Ab3/12b@0.48 Eb3,G3,Bb3/12b@0.40"
        ),
    },
    # 3. Macroosc Swarmdetune (7-voice stereo Eurorack swarm pad) — S1, S3, S5 coda
    {
        "name": "macroosc_swarm_pad",
        "patch": "macroosc-swarmdetune",
        "gain": "-10.5dB",
        "score": (
            "Eb3,Bb3/12b@0.66 Db3,Ab3/12b@0.64 C3,G3/12b@0.66 Bb2,F3/12b@0.64 Eb3,Bb3/12b@0.66 "
            + rest(80)
            + "C3,G3/12b@0.64 Ab2,Eb3/12b@0.62 Bb2,F3/12b@0.64 G2,D3/12b@0.62 C3,G3/12b@0.64 "
            + rest(80)
            + "Eb3,Bb3/16b@0.72 C3,G3/16b@0.70 Ab2,Eb3/12b@0.68 Eb3,Bb3/18b@0.50 Db3,Ab3/18b@0.40"
        ),
    },
    # 4. Inline z93 Optical Chamberlin M1 + Optifilm 16mm optical soundtrack — singing Eb Mixolydian theme (S1, S3, S5 coda)
    {
        "name": "z93_chamberlin_optifilm",
        "patch": {
            "synth": {
                "lfo": {"m": {"wave": "tri", "rate": 0.24}},
                "layers": [{
                    "type": "optical",
                    "optical": {
                        "kind": "chamberlin", "grain": 0.24, "warmth": 0.56, "spread": 0.78,
                        "motor": {"value": 0.34, "mod": [{"src": "lfo.m", "amount": 0.16}]},
                        "tone": 0.66, "splice": 0.28,
                    },
                }],
                "amp": "22ms 0 1 320ms",
            },
            "fx": [{
                "type": "archive", "kind": "optifilm", "wear": 0.32, "flutter": 0.28,
                "noise": 0.14, "drive": 0.35, "spread": 0.58, "mix": 0.62,
            }],
        },
        "gain": "-9.0dB",
        "score": (
            rest(6)
            + "Eb4/3b@0.78 G4/1.5b@0.76 Bb4/1.5b@0.80 Db5/3b@0.82 C5/3b@0.78 "
            "Bb4/3b@0.74 Ab4/1.5b@0.72 G4/1.5b@0.72 Eb4/6b@0.70 "
            "F4/3b@0.74 G4/1.5b@0.76 Bb4/1.5b@0.78 C5/3b@0.80 Bb4/3b@0.76 "
            "Ab4/3b@0.74 G4/3b@0.72 Eb4/6b@0.68 r/6b "
            + rest(86)
            + "C4/3b@0.74 Eb4/1.5b@0.72 G4/1.5b@0.76 Bb4/3b@0.78 Ab4/3b@0.74 "
            "G4/3b@0.72 F4/1.5b@0.70 Eb4/1.5b@0.70 C4/6b@0.68 "
            "D4/3b@0.72 Eb4/1.5b@0.74 G4/1.5b@0.76 Ab4/3b@0.78 G4/3b@0.74 F4/6b@0.70 r/6b "
            + rest(124)
            + "Eb4/3b@0.68 G4/1.5b@0.66 Bb4/1.5b@0.70 Db5/3b@0.72 C5/3b@0.68 "
            "Bb4/3b@0.64 Ab4/1.5b@0.62 G4/1.5b@0.62 Eb4/6b@0.56 Bb4/3b@0.54 G4/3b@0.48 Eb4/6b@0.42"
        ),
    },
    # 5. Inline z93 Optical Orchestron + Webster-Chicago Wire Recorder choir halo (S1, S3, S5)
    {
        "name": "z93_orchestron_wire",
        "patch": {
            "synth": {
                "layers": [{
                    "type": "optical",
                    "optical": {
                        "kind": "orchestron", "grain": 0.28, "warmth": 0.52, "spread": 0.80,
                        "motor": 0.36, "tone": 0.62, "splice": 0.32,
                    },
                }],
                "amp": "28ms 0 1 360ms",
            },
            "fx": [{
                "type": "archive", "kind": "wire", "wear": 0.38, "flutter": 0.30,
                "noise": 0.14, "drive": 0.38, "spread": 0.55, "mix": 0.58,
            }],
        },
        "gain": "-10.5dB",
        "score": (
            "Eb3,Bb3/12b@0.68 Db3,Ab3/12b@0.66 C3,G3/12b@0.68 Bb2,F3/12b@0.66 Eb3,Bb3/12b@0.68 "
            + rest(80)
            + "C3,G3/12b@0.66 Ab2,Eb3/12b@0.64 Bb2,F3/12b@0.66 G2,D3/12b@0.64 C3,G3/12b@0.66 "
            + rest(124)
            + "Eb3,Bb3/18b@0.56 Db3,Ab3/18b@0.44"
        ),
    },
    # 6. Inline z93 Optical Optigan + Acetate 10-inch Dubplate organ comp (S1, S2, S5)
    {
        "name": "z93_optigan_acetate",
        "patch": {
            "synth": {
                "layers": [{
                    "type": "optical",
                    "optical": {
                        "kind": "optigan", "grain": 0.32, "warmth": 0.58, "spread": 0.72,
                        "motor": 0.42, "tone": 0.60, "splice": 0.40,
                    },
                }],
                "amp": "10ms 0 1 220ms",
            },
            "fx": [{
                "type": "archive", "kind": "acetate", "wear": 0.36, "flutter": 0.25,
                "noise": 0.16, "drive": 0.42, "spread": 0.50, "mix": 0.64,
            }],
        },
        "gain": "-10.0dB",
        "score": (
            "Eb3/6b@0.70 Bb3/6b@0.68 Db3/6b@0.68 Ab3/6b@0.66 C3/6b@0.68 G3/6b@0.66 "
            "Bb2/6b@0.66 F3/6b@0.64 Eb3/12b@0.68 "
            + ("Eb3,G3,Bb3/2b@0.72 r/2b Db3,F3,Ab3/2b@0.70 r/2b C3,Eb3,G3/2b@0.72 r/2b Bb2,D3,F3/2b@0.70 r/2b " * 5)
            + rest(140)
            + ("Eb3,G3,Bb3/2b@0.74 r/2b Db3,F3,Ab3/2b@0.72 r/2b C3,Eb3,G3/2b@0.74 r/2b Bb2,D3,F3/2b@0.72 r/2b " * 2)
            + rest(48)
        ),
    },
    # 7. Macroosc Waveterrain (Plaits dual-axis wavefolder) — recurring Eb Mixolydian hook (S2, S4, S5)
    {
        "name": "macroosc_waveterrain_lead",
        "patch": "macroosc-waveterrain",
        "gain": "-8.0dB",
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
                "Eb4/0.5b@0.84 F4/0.5b@0.80 G4/1b@0.86 Bb4/1b@0.88 Db5/1b@0.86 "
                "C5/0.5b@0.82 Bb4/0.5b@0.80 G4/1b@0.82 F4/2b@0.80 "
                "Ab4/1b@0.84 G4/0.5b@0.82 F4/0.5b@0.80 Eb4/1b@0.82 F4/1b@0.84 "
                "Bb4/2b@0.88 Ab4/1b@0.84 G4/1b@0.82 "
                * 4
            )
            + rest(8)
            + (
                "Eb4/0.5b@0.84 F4/0.5b@0.80 G4/1b@0.86 Bb4/1b@0.88 Db5/1b@0.86 "
                "C5/0.5b@0.82 Bb4/0.5b@0.80 G4/1b@0.82 F4/2b@0.80 "
                "Ab4/1b@0.84 G4/0.5b@0.82 F4/0.5b@0.80 Eb4/1b@0.82 F4/1b@0.84 "
                "Bb4/2b@0.88 Ab4/1b@0.84 G4/1b@0.82 "
                * 2
            )
            + rest(48)
        ),
    },
    # 8. Macroosc Chordbank (single-note 4-oscillator polyphonic chord generator) — S2, S4, S5
    {
        "name": "macroosc_chordbank_stabs",
        "patch": "macroosc-chordbank",
        "gain": "-8.5dB",
        "score": (
            rest(60)
            + ("Eb3/1.5b@0.80 r/2.5b Db3/1.5b@0.78 r/2.5b C3/1.5b@0.80 r/2.5b Bb2/1.5b@0.78 r/2.5b " * 5)
            + rest(60)
            + ("Eb3/1.5b@0.82 r/2.5b Db3/1.5b@0.80 r/2.5b C3/1.5b@0.82 r/2.5b Bb2/1.5b@0.80 r/2.5b " * 5)
            + ("Eb3/1.5b@0.82 r/2.5b Db3/1.5b@0.80 r/2.5b C3/1.5b@0.82 r/2.5b Bb2/1.5b@0.80 r/2.5b " * 2)
            + rest(48)
        ),
    },
    # 9. Macroosc Windowsync (raised-cosine windowed hard-sync formant lead) — S2, S4, S5
    {
        "name": "macroosc_windowsync_riff",
        "patch": "macroosc-windowsync",
        "gain": "-8.5dB",
        "score": (
            rest(60)
            + ("Eb4/2b@0.80 r/2b Db4/2b@0.78 r/2b C4/2b@0.80 r/2b Bb3/2b@0.78 r/2b " * 5)
            + rest(60)
            + ("Eb4/1b@0.82 G4/1b@0.80 Bb4/1b@0.84 Db5/1b@0.82 C5/1b@0.80 Bb4/1b@0.78 G4/1b@0.78 F4/1b@0.76 " * 10)
            + ("Eb4/2b@0.80 r/2b Db4/2b@0.78 r/2b C4/2b@0.80 r/2b Bb3/2b@0.78 r/2b " * 2)
            + rest(48)
        ),
    },
    # 10. Macroosc Twopfm (through-zero 2-op FM with built-in vactrol LPG) — S2, S4, S5 percussion melody
    {
        "name": "macroosc_twopfm_lpg",
        "patch": "macroosc-twopfm",
        "gain": "-7.5dB",
        "score": (
            rest(60)
            + ("Eb5/0.5b@0.80 r/0.5b Bb4/0.5b@0.76 r/0.5b G4/0.5b@0.78 r/0.5b F4/0.5b@0.76 r/0.5b " * 20)
            + rest(60)
            + ("Eb5/0.5b@0.82 r/0.5b Db5/0.5b@0.80 r/0.5b Bb4/0.5b@0.80 r/0.5b G4/0.5b@0.78 r/0.5b " * 20)
            + ("Eb5/0.5b@0.80 r/0.5b Bb4/0.5b@0.76 r/0.5b G4/0.5b@0.78 r/0.5b F4/0.5b@0.76 r/0.5b " * 8)
            + rest(48)
        ),
    },
    # 11. Maximizer MBPeak (3-band peak controller on syndrum) — S2, S4, S5 drive
    {
        "name": "maximizer_mbpeak_drums",
        "patch": "maximizer-mbpeak",
        "gain": "-8.0dB",
        "score": (
            rest(60)
            + ("Eb2/1b@0.88 r/1b Bb2/0.5b@0.80 r/1.5b " * 20)
            + rest(60)
            + ("Eb2/1b@0.88 r/0.5b Eb2/0.5b@0.78 Bb2/0.5b@0.82 r/1.5b " * 20)
            + ("Eb2/1b@0.88 r/1b Bb2/0.5b@0.80 r/1.5b " * 8)
            + rest(48)
        ),
    },
    # 12. Maximizer Ultramax (Waves L2 lookahead limiter on M1 piano) — S2, S4, S5 stabs
    {
        "name": "maximizer_ultramax_piano",
        "patch": "maximizer-ultramax",
        "gain": "-9.0dB",
        "score": (
            rest(60)
            + ("r/1b Eb3,G3,Bb3/1b@0.82 r/2b r/1b Db3,F3,Ab3/1b@0.80 r/2b " * 10)
            + rest(60)
            + ("r/1b Eb3,G3,Bb3/1b@0.84 r/2b r/1b Db3,F3,Ab3/1b@0.82 r/2b " * 10)
            + ("r/1b Eb3,G3,Bb3/1b@0.82 r/2b r/1b Db3,F3,Ab3/1b@0.80 r/2b " * 4)
            + rest(48)
        ),
    },
    # 13. Maximizer Inflate (Oxford Inflator on Prophet-5 brass) — S4, S5 climax
    {
        "name": "maximizer_inflate_brass",
        "patch": "maximizer-inflate",
        "gain": "-9.0dB",
        "score": (
            rest(200)
            + (
                "Eb3,G3,Bb3/4b@0.82 Db3,F3,Ab3/4b@0.80 C3,Eb3,G3/4b@0.82 Bb2,D3,F3/4b@0.80 "
                * 5
            )
            + "Eb3,G3,Bb3/8b@0.82 Db3,F3,Ab3/8b@0.80 C3,Eb3,G3/8b@0.82 Bb2,D3,F3/8b@0.80 "
            + rest(48)
        ),
    },
    # 14. Inline z93 Optical Birotron B90 + VHS Hi-Fi VCR Audio — S3 nocturne chords
    {
        "name": "z93_birotron_vhs",
        "patch": {
            "synth": {
                "layers": [{
                    "type": "optical",
                    "optical": {
                        "kind": "birotron", "grain": 0.30, "warmth": 0.56, "spread": 0.80,
                        "motor": 0.44, "tone": 0.58, "splice": 0.42,
                    },
                }],
                "amp": "30ms 0 1 380ms",
            },
            "fx": [{
                "type": "archive", "kind": "vhs", "wear": 0.42, "flutter": 0.36,
                "noise": 0.16, "drive": 0.38, "spread": 0.62, "mix": 0.70,
            }],
        },
        "gain": "-9.5dB",
        "score": (
            rest(140)
            + "C3,Eb3,G3/12b@0.72 Ab2,C3,Eb3/12b@0.70 Bb2,D3,F3/12b@0.72 G2,Bb2,D3/12b@0.70 C3,Eb3,G3/12b@0.70 "
            + rest(160)
        ),
    },
    # 15. Inline z93 Optical GRM Phonogene + Olympus Pearlcorder Microcassette — S3 nocturne varispeed filigree
    {
        "name": "z93_phonogene_microcassette",
        "patch": {
            "synth": {
                "layers": [{
                    "type": "optical",
                    "optical": {
                        "kind": "phonogene", "grain": 0.36, "warmth": 0.54, "spread": 0.78,
                        "motor": 0.48, "tone": 0.64, "splice": 0.46,
                    },
                }],
                "amp": "14ms 0 1 280ms",
            },
            "fx": [{
                "type": "archive", "kind": "microcassette", "wear": 0.46, "flutter": 0.40,
                "noise": 0.16, "drive": 0.42, "spread": 0.58, "mix": 0.72,
            }],
        },
        "gain": "-9.5dB",
        "score": (
            rest(140)
            + "G4/6b@0.74 Ab4/6b@0.72 Bb4/6b@0.74 G4/6b@0.70 F4/6b@0.70 Eb4/6b@0.72 "
            "D4/6b@0.70 F4/6b@0.72 Eb4/12b@0.68 "
            + rest(160)
        ),
    },
]

song = {
    "meta": {
        "title": "Eurorack Macro-Oscillators, Mastering Maximizers, Optical Film Keyboards & Archival Media",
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
