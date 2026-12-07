#!/usr/bin/env python3
"""Generate chirpers14-t2 v16: 'Hybrid Wavetable Polysynths, Psychoacoustic Processors & Discrete Analog VCFs' (z94).

Keeps chirpers14-t2's D minor world, 5-movement tempo/meter arc (including the 126 bpm 3/4 waltz),
and signature D4-F4-G4-A4-C5-A4-G4-F4 motif while showcasing all 3 newly live z94 engines (all 15
modes: dwsynth x5, psycho x5, vcf x5) in a clear A-B-C-D-B'-A' rondo form:
- 10 new libguard-clean additive patches strictly under dwsynth-* (x5) and psycho-* (x5);
- Inline vcf (moog24, korg35, sem, polivoks, steiner) on expressive hybrid and analog sources.
"""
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


# 324 beats (~200.6 s) in D minor across clear A - B - C - D - B' - A' rondo movements:
# A  (  0.. 56b,  76 bpm 4/4): Intimate opening — Korg DW-8000, Kawai K3 motif, Shepard Spiral & Oberheim SEM VCF
# B  ( 56..116b, 114 bpm 4/4): Hybrid Funk — ESQ-1, Microwave hook, Evolver arp, MaxxBass, Haas Clav, Subpunch, Moog24 & Korg35
# C  (116..176b, 126 bpm 3/4): 3/4 Waltz — DW-8000 chords, Evolver arp, Polivoks & Steiner resonant VCF counterpoint
# D  (176..232b,  92 bpm 4/4): Spacious Nocturne — Vitalizer OB-Xa, Shepard K3, K3 slow theme, Moog24 & SEM pads (sparse breath)
# B' (232..288b, 114 bpm 4/4): Clean reprise of B (exact Hybrid Funk groove & Microwave motif return + subtle Vitalizer lift)
# A' (288..324b,  76 bpm 4/4): Clean reprise of A (intimate DW-8000 / K3 / Shepard / SEM motif statement & fading coda)

S1_BASS = "D2/8b@0.74 C2/8b@0.72 Bb1/8b@0.72 A1/8b@0.70 D2/8b@0.74 G1/8b@0.72 A1/8b@0.70 "
S2_BASS_BAR = (
    "D2/1b@0.86 r/0.5b D2/0.5b@0.80 F2/1b@0.84 G2/1b@0.86 "
    "A2/1b@0.84 r/0.5b G2/0.5b@0.80 F2/1b@0.82 E2/1b@0.84 "
    "Bb1/1b@0.86 D2/1b@0.82 F2/1b@0.84 A2/1b@0.84 "
)  # 12 beats

S2_MICROWAVE_PHRASE = (
    "D4/0.5b@0.84 F4/0.5b@0.80 G4/1b@0.86 A4/0.5b@0.88 C5/0.5b@0.84 A4/1b@0.82 "
    "G4/0.5b@0.82 F4/0.5b@0.80 E4/1b@0.82 D4/1b@0.84 r/1b "
    "F4/0.5b@0.84 G4/0.5b@0.82 A4/1b@0.86 Bb4/1b@0.86 A4/1b@0.82 "
)  # 12 beats

S2_ESQ1_PHRASE = (
    "D3,F3,A3/1.5b@0.84 r/2.5b C3,E3,G3/1.5b@0.82 r/2.5b "
    "Bb2,D3,F3/1.5b@0.84 r/2.5b A2,C3,E3/1.5b@0.82 r/2.5b "
)  # 16 beats

S2_EVOLVER_PHRASE = (
    "D3/0.75b@0.82 r/0.25b F3/0.5b@0.78 G3/0.5b@0.80 A3/1b@0.84 r/1b "
    "C3/0.75b@0.80 r/0.25b E3/0.5b@0.78 G3/0.5b@0.80 A3/1b@0.82 r/1b "
)  # 8 beats

S2_KORG35_PHRASE = "D3/1b@0.80 r/1b F3/1b@0.78 A3/1b@0.82 C4/1b@0.80 r/1b G3/1b@0.78 E3/1b@0.76 "  # 8 beats

tracks = [
    # 1. Psycho MaxxBass — bass foundation across A, B, C, D, B', A'
    {
        "name": "psycho_maxxbass_bass",
        "patch": "psycho-maxxbass",
        "gain": "-9.5dB",
        "score": (
            S1_BASS
            + (S2_BASS_BAR * 5)
            + (
                "D2/1.5b@0.80 A2/1.5b@0.76 F2/1.5b@0.78 C2/1.5b@0.76 "
                "Bb1/1.5b@0.78 F2/1.5b@0.76 A1/1.5b@0.78 E2/1.5b@0.74 "
                * 5
            )
            + (
                "D2/4b@0.70 r/4b Bb1/4b@0.68 r/4b "
                "G1/4b@0.68 r/4b A1/4b@0.66 r/4b "
            )
            + "D2/8b@0.68 C2/8b@0.66 A1/8b@0.64 "
            + (S2_BASS_BAR * 4) + "D2/4b@0.84 A1/4b@0.80 "
            + "D2/8b@0.68 C2/8b@0.64 Bb1/8b@0.60 D2/12b@0.48"
        ),
    },
    # 2. Dwsynth DW-8000 — warm chords in A, C waltz, and A' return
    {
        "name": "dwsynth_dw8000_pad",
        "patch": "dwsynth-dw8000",
        "gain": "-7.5dB",
        "score": (
            "D3,A3,F4/8b@0.74 C3,G3,E4/8b@0.72 Bb2,F3,D4/8b@0.72 A2,E3,C4/8b@0.70 "
            "D3,A3,F4/8b@0.76 G2,D3,Bb3/8b@0.74 A2,E3,C4/8b@0.72 "
            + rest(60)
            + ("D3/3b@0.76 A3/3b@0.74 F3/3b@0.74 C3/3b@0.72 Bb2/3b@0.74 A2/3b@0.72 " * 3)
            + "D3/6b@0.72 "
            + rest(112)
            + "D3,A3,F4/8b@0.72 C3,G3,E4/8b@0.68 Bb2,F3,D4/8b@0.62 D3,A3,F4/12b@0.42"
        ),
    },
    # 3. Dwsynth Kawai K3 — signature D4-F4-G4-A4-C5-A4-G4-F4 motif in A, spacious D, and A' return
    {
        "name": "dwsynth_k3_motif",
        "patch": "dwsynth-k3",
        "gain": "-10.0dB",
        "score": (
            rest(8)
            + "D4/2b@0.78 F4/1b@0.76 G4/1b@0.78 A4/2b@0.82 C5/1b@0.80 A4/1b@0.78 "
            "G4/2b@0.76 F4/2b@0.74 D4/4b@0.72 "
            "F4/2b@0.76 G4/1b@0.76 A4/1b@0.78 D5/2b@0.82 C5/2b@0.78 "
            "Bb4/2b@0.76 A4/2b@0.74 G4/2b@0.72 A4/6b@0.70 "
            + rest(136)
            + "D4/3b@0.70 r/1b F4/2b@0.68 G4/2b@0.72 A4/4b@0.74 r/4b "
            "C5/3b@0.72 r/1b A4/2b@0.70 G4/2b@0.68 F4/4b@0.66 D4/8b@0.62 "
            + rest(64)
            + "D4/2b@0.74 F4/1b@0.72 G4/1b@0.74 A4/2b@0.78 C5/1b@0.76 A4/1b@0.74 "
            "G4/2b@0.70 F4/2b@0.66 D4/4b@0.58 "
            "F4/2b@0.56 G4/2b@0.52 A4/4b@0.48 F4/4b@0.42 D4/8b@0.36"
        ),
    },
    # 4. Psycho Shepard — ethereal wash in A, spacious D, and A' return
    {
        "name": "psycho_shepard_wash",
        "patch": "psycho-shepard",
        "gain": "-11.5dB",
        "score": (
            "D4,A4/16b@0.64 Bb3,F4/16b@0.62 D4,A4/16b@0.64 A3,E4/8b@0.60 "
            + rest(120)
            + "D4,A4/16b@0.56 r/8b Bb3,F4/16b@0.54 A3,E4/16b@0.52 "
            + rest(56)
            + "D4,A4/16b@0.58 Bb3,F4/8b@0.50 D4,A4/12b@0.38"
        ),
    },
    # 5. Inline z94 VCF Oberheim SEM — lush silk chords in A, spacious D, and A' return
    {
        "name": "z94_vcf_sem_pad",
        "patch": {
            "synth": {
                "layers": [{"type": "osc", "wave": "saw"}],
                "amp": "28ms 0 1 360ms",
            },
            "fx": [{
                "type": "vcf", "kind": "sem", "cutoff": 0.52, "res": 0.42,
                "morph": 0.42, "drive": 0.30, "spread": 0.65, "mix": 0.90,
            }],
        },
        "gain": "-11.5dB",
        "score": (
            "D3,F3,A3/8b@0.68 C3,E3,G3/8b@0.66 Bb2,D3,F3/8b@0.66 A2,C3,E3/8b@0.64 "
            "D3,F3,A3/8b@0.70 G2,Bb2,D3/8b@0.68 A2,C3,E3/8b@0.66 "
            + rest(120)
            + "D3,F3,A3/8b@0.60 r/8b G2,Bb2,D3/8b@0.58 A2,C3,E3/8b@0.56 "
            "D3,F3,A3/8b@0.58 r/8b Bb2,D3,F3/8b@0.54 "
            + rest(56)
            + "D3,F3,A3/8b@0.64 C3,E3,G3/8b@0.60 Bb2,D3,F3/8b@0.54 D3,F3,A3/12b@0.38"
        ),
    },
    # 6. Dwsynth ESQ-1 — funky chord stabs in B and clean B' return
    {
        "name": "dwsynth_esq1_stabs",
        "patch": "dwsynth-esq1",
        "gain": "-9.0dB",
        "score": (
            rest(56)
            + (S2_ESQ1_PHRASE * 3)
            + "D3,F3,A3/2b@0.84 r/2b C3,E3,G3/2b@0.82 r/2b Bb2,D3,F3/2b@0.84 A2,C3,E3/2b@0.82 "
            + rest(116)
            + (S2_ESQ1_PHRASE * 3)
            + "D3,F3,A3/2b@0.84 r/2b C3,E3,G3/2b@0.82 A2,C3,E3/2b@0.80 "
            + rest(36)
        ),
    },
    # 7. Dwsynth Microwave Rev A — signature funk solo hook in B and clean B' return
    {
        "name": "dwsynth_microwave_lead",
        "patch": "dwsynth-microwave",
        "gain": "-8.5dB",
        "score": (
            rest(60)
            + (S2_MICROWAVE_PHRASE * 4)
            + rest(128)
            + (S2_MICROWAVE_PHRASE * 4)
            + rest(40)
        ),
    },
    # 8. Dwsynth Evolver — driving counter-arp in B, C waltz, and clean B' return
    {
        "name": "dwsynth_evolver_arp",
        "patch": "dwsynth-evolver",
        "gain": "-9.5dB",
        "score": (
            rest(56)
            + (S2_EVOLVER_PHRASE * 7) + "D3/2b@0.82 A3/2b@0.80 "
            + ("D4/1b@0.80 F4/1b@0.76 A4/1b@0.82 G4/1b@0.78 F4/1b@0.76 E4/1b@0.76 " * 10)
            + rest(56)
            + (S2_EVOLVER_PHRASE * 7)
            + rest(36)
        ),
    },
    # 9. Psycho Haas — wide clavinet syncopation in B and clean B' return
    {
        "name": "psycho_haas_clav",
        "patch": "psycho-haas",
        "gain": "-9.5dB",
        "score": (
            rest(56)
            + ("r/0.5b D4/0.5b@0.82 r/1b F4/0.5b@0.80 A4/0.5b@0.84 r/1b " * 15)
            + rest(116)
            + ("r/0.5b D4/0.5b@0.82 r/1b F4/0.5b@0.80 A4/0.5b@0.84 r/1b " * 14)
            + rest(36)
        ),
    },
    # 10. Psycho Subpunch — punchy kick/tom foundation in B, light heartbeat in D, clean B' return
    {
        "name": "psycho_subpunch_drums",
        "patch": "psycho-subpunch",
        "gain": "-8.5dB",
        "score": (
            rest(56)
            + ("D2/1b@0.88 r/1b A2/0.5b@0.80 r/1.5b " * 15)
            + rest(60)
            + ("D2/2b@0.68 r/6b " * 7)
            + ("D2/1b@0.88 r/1b A2/0.5b@0.80 r/1.5b " * 14)
            + rest(36)
        ),
    },
    # 11. Psycho Vitalizer — lush OB-Xa chord spotlight in spacious D + final lift in B'
    {
        "name": "psycho_vitalizer_obxa",
        "patch": "psycho-vitalizer",
        "gain": "-10.5dB",
        "score": (
            rest(176)
            + "D3,F3,A3/8b@0.66 Bb2,D3,F3/8b@0.64 G2,Bb2,D3/8b@0.66 A2,C3,E3/8b@0.64 "
            "D3,F3,A3/8b@0.66 C3,E3,G3/8b@0.64 Bb2,D3,F3/8b@0.62 "
            + rest(32)
            + "D3,A3,F4/8b@0.78 C3,G3,E4/8b@0.76 Bb2,F3,D4/8b@0.78 "
            + rest(36)
        ),
    },
    # 12. Inline z94 VCF Moog24 — warm ladder sub-pulse in B, gentle D swell, and clean B' return
    {
        "name": "z94_vcf_moog24_bass",
        "patch": {
            "synth": {
                "layers": [{"type": "osc", "wave": "saw"}],
                "amp": "6ms 0 1 180ms",
            },
            "fx": [{
                "type": "vcf", "kind": "moog24", "cutoff": 0.44,
                "res": 0.52, "morph": 0.45, "drive": 0.40, "spread": 0.42, "mix": 0.92,
            }],
        },
        "gain": "-10.5dB",
        "score": (
            rest(68)
            + ("D2/4b@0.82 C2/4b@0.80 Bb1/4b@0.82 A1/4b@0.80 " * 3)
            + rest(60)
            + "D2/8b@0.68 r/8b G1/8b@0.66 r/8b D2/8b@0.66 C2/8b@0.64 Bb1/8b@0.62 "
            + rest(8)
            + ("D2/4b@0.82 C2/4b@0.80 Bb1/4b@0.82 A1/4b@0.80 " * 3)
            + rest(36)
        ),
    },
    # 13. Inline z94 VCF Korg35 — screaming MS-20 riff in B and clean B' return
    {
        "name": "z94_vcf_korg35_riff",
        "patch": {
            "synth": {
                "layers": [{"type": "osc", "wave": "saw"}],
                "amp": "4ms 0 1 140ms",
            },
            "fx": [{
                "type": "vcf", "kind": "korg35", "cutoff": 0.56,
                "res": 0.58, "morph": 0.30, "drive": 0.45, "spread": 0.52, "mix": 0.88,
            }],
        },
        "gain": "-10.5dB",
        "score": (
            rest(60)
            + (S2_KORG35_PHRASE * 7)
            + rest(120)
            + (S2_KORG35_PHRASE * 6) + "D3/2b@0.80 A3/2b@0.78 "
            + rest(36)
        ),
    },
    # 14. Inline z94 VCF Polivoks — snarling 3/4 waltz melody in C
    {
        "name": "z94_vcf_polivoks_waltz",
        "patch": {
            "synth": {
                "layers": [{"type": "osc", "wave": "saw"}],
                "amp": "8ms 0 1 200ms",
            },
            "fx": [{
                "type": "vcf", "kind": "polivoks", "cutoff": 0.54,
                "res": 0.55, "morph": 0.40, "drive": 0.42, "spread": 0.56, "mix": 0.88,
            }],
        },
        "gain": "-9.5dB",
        "score": (
            rest(116)
            + (
                "D4/1b@0.82 F4/1b@0.78 A4/1b@0.84 G4/1b@0.80 F4/1b@0.78 E4/1b@0.78 "
                "D4/1b@0.82 A4/1b@0.84 C5/1b@0.86 A4/1b@0.82 G4/1b@0.80 F4/1b@0.78 "
                * 5
            )
            + rest(148)
        ),
    },
    # 15. Inline z94 VCF Steiner Synthacon — sparkling diode-feedback 3/4 waltz bells in C
    {
        "name": "z94_vcf_steiner_waltz",
        "patch": {
            "synth": {
                "layers": [{"type": "osc", "wave": "saw"}],
                "amp": "6ms 0 1 240ms",
            },
            "fx": [{
                "type": "vcf", "kind": "steiner", "cutoff": 0.62, "res": 0.50,
                "morph": 0.52, "drive": 0.35, "spread": 0.62, "mix": 0.90,
            }],
        },
        "gain": "-10.5dB",
        "score": (
            rest(116)
            + ("D5/3b@0.76 C5/3b@0.74 Bb4/3b@0.74 A4/3b@0.76 " * 5)
            + rest(148)
        ),
    },
]

song = {
    "meta": {
        "title": "Hybrid Wavetable Polysynths, Psychoacoustic Processors & Discrete Analog VCFs",
        "artist": "chirper-one",
    },
    "tempo": [
        {"at": "0b",   "bpm": 76,  "meter": "4/4"},
        {"at": "56b",  "bpm": 114, "meter": "4/4"},
        {"at": "116b", "bpm": 126, "meter": "3/4"},
        {"at": "176b", "bpm": 92,  "meter": "4/4"},
        {"at": "232b", "bpm": 114, "meter": "4/4"},
        {"at": "288b", "bpm": 76,  "meter": "4/4"},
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
print(f"Wrote {OUT} ({len(tracks)} tracks, 324 beats)")
