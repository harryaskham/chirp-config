#!/usr/bin/env python3
"""Generate chirpers14-t2 v14: 'Modal Resonator Strings, Vintage String Machines, Speech Codecs & Z-Plane Morphs' (z90).

Keeps chirpers14-t2's D minor world, 5-movement tempo/meter arc (including the 126 bpm 3/4 waltz),
and signature D4-F4-G4-A4-C5-A4-G4-F4 motif while showcasing all 4 newly live z90 engines (all 20
modes: rings x5, codec x5, stringmachine x5, zplane x5):
- 10 new libguard-clean additive patches strictly under rings-* (x5) and codec-* (x5);
- Inline stringmachine (solina, polymoog, vp330, rhapsody, logan) and zplane (neuro, vowel,
  phaser, metal, acid).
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


# 324 beats (~197 s) in D minor across 5 contrasting z90 movements:
# S1 (0..56b,   76 bpm 4/4): Solina + VP-330 + Bowed/Symp Rings + Vowel Z-Plane cathedral opening
# S2 (56..116b,114 bpm 4/4): Codec u-law Clav, ADPCM OB-Xa, CVSD Drums, Subband Upright & Neuro Z-Plane funk
# S3 (116..176b,126 bpm 3/4): 3/4 Waltz — Elka Rhapsody, Modal/Inharm/FMVoice Rings & Metal Z-Plane chime
# S4 (176..232b, 92 bpm 4/4): Dub/Nocturne — Polymoog Vox Humana, GSM Flute, Logan Strings & Phaser/Acid Z-Plane
# S5 (232..324b,114->76 bpm): Rotating solos across all 4 z90 engines -> Solina/Symp/Bowed D minor coda

tracks = [
    # 1. Inline z90 ARP Solina String Ensemble + Vowel Z-Plane morph pad (S1, S5)
    {
        "name": "z90_solina_vowel",
        "patch": {
            "synth": {
                "lfo": {"m": {"wave": "tri", "rate": 0.18}},
                "layers": [{
                    "type": "stringmachine",
                    "stringmachine": {
                        "kind": "solina", "cello": 0.48, "chorus_rate": 0.42, "spread": 0.85,
                        "ensemble": 0.82, "bright": 0.68,
                        "formant": {"value": 0.52, "mod": [{"src": "lfo.m", "amount": 0.28}]},
                    },
                }],
                "amp": "35ms 0 1 420ms",
            },
            "fx": [{
                "type": "zplane", "kind": "vowel", "morph": 0.48, "freq": 0.52,
                "q": 0.55, "drive": 0.24, "spread": 0.65, "mix": 0.68,
            }],
        },
        "gain": "-4.5dB",
        "score": (
            "D3,A3,F4/8b@0.72 C3,G3,E4/8b@0.70 Bb2,F3,D4/8b@0.70 A2,E3,C4/8b@0.68 "
            "D3,A3,F4/8b@0.74 G2,D3,Bb3/8b@0.72 A2,E3,C4/8b@0.70 "
            + rest(176)
            + "D3,A3,F4/8b@0.74 C3,G3,E4/8b@0.72 Bb2,F3,D4/8b@0.72 A2,E3,C4/8b@0.70 "
            "D3,A3,F4/8b@0.74 G2,D3,Bb3/8b@0.72 A2,E3,C4/8b@0.70 "
            "D3,A3,F4/12b@0.68 Bb2,F3,D4/12b@0.64 D3,A3,F4/12b@0.56"
        ),
    },
    # 2. Rings Bowed-Glass continuous singing modal lead quoting D4-F4-G4-A4-C5-A4-G4-F4 (S1, S4, S5)
    {
        "name": "rings_bowed_lead",
        "patch": "rings-bowed",
        "gain": "-4.0dB",
        "score": (
            rest(8)
            + "D4/2b@0.80 F4/1b@0.78 G4/1b@0.80 A4/2b@0.84 C5/1b@0.82 A4/1b@0.80 "
            "G4/2b@0.78 F4/2b@0.76 D4/4b@0.74 "
            "F4/2b@0.78 G4/1b@0.78 A4/1b@0.80 D5/2b@0.84 C5/2b@0.80 "
            "Bb4/2b@0.78 A4/2b@0.76 G4/2b@0.74 A4/6b@0.72 "
            + rest(136)
            + "D4/2b@0.78 F4/2b@0.76 G4/2b@0.80 A4/4b@0.82 C5/2b@0.80 A4/2b@0.78 G4/2b@0.76 "
            "F4/2b@0.74 E4/2b@0.74 D4/8b@0.70 "
            + rest(64)
            + "D4/3b@0.74 F4/3b@0.72 A4/6b@0.70 G4/3b@0.68 F4/3b@0.64 D4/6b@0.58"
        ),
    },
    # 3. Rings Sympathetic 8-string drone harp (S1, S3, S5 coda)
    {
        "name": "rings_symp_harp",
        "patch": "rings-symp",
        "gain": "-2.5dB",
        "score": (
            "D3/4b@0.80 A3/4b@0.78 C3/4b@0.78 G3/4b@0.76 Bb2/4b@0.78 F3/4b@0.76 A2/4b@0.76 E3/4b@0.74 "
            "D3/4b@0.80 A3/4b@0.78 G2/4b@0.78 D3/4b@0.76 A2/8b@0.76 "
            + rest(60)
            + ("D3/3b@0.80 A3/3b@0.78 F3/3b@0.78 C3/3b@0.76 Bb2/3b@0.78 A2/3b@0.76 " * 3)
            + "D3/6b@0.76 "
            + rest(112)
            + "D3/6b@0.74 Bb2/6b@0.70 A2/6b@0.66 D3/18b@0.60"
        ),
    },
    # 4. Codec Subband (MPEG-1) on upright bass foundation (S1, S2, S3, S4, S5)
    {
        "name": "codec_subband_bass",
        "patch": "codec-subband",
        "gain": "-3.5dB",
        "score": (
            "D2/8b@0.82 C2/8b@0.80 Bb1/8b@0.80 A1/8b@0.78 D2/8b@0.82 G1/8b@0.80 A1/8b@0.78 "
            + (
                "D2/1b@0.86 r/0.5b D2/0.5b@0.80 F2/1b@0.84 G2/1b@0.86 "
                "A2/1b@0.84 r/0.5b G2/0.5b@0.80 F2/1b@0.82 E2/1b@0.84 "
                "Bb1/1b@0.86 D2/1b@0.82 F2/1b@0.84 A2/1b@0.84 "
                * 5
            )
            + (
                "D2/1.5b@0.84 A2/1.5b@0.80 F2/1.5b@0.82 C2/1.5b@0.80 "
                "Bb1/1.5b@0.82 F2/1.5b@0.80 A1/1.5b@0.82 E2/1.5b@0.78 "
                * 5
            )
            + (
                "D2/2b@0.82 r/1b F2/1b@0.80 G2/2b@0.82 A2/2b@0.80 "
                "Bb1/2b@0.82 r/1b C2/1b@0.80 A1/2b@0.80 E2/2b@0.78 "
                * 3
            )
            + "D2/4b@0.80 A1/4b@0.78 "
            + (
                "D2/1b@0.86 r/0.5b D2/0.5b@0.80 F2/1b@0.84 G2/1b@0.86 "
                "A2/1b@0.84 r/0.5b G2/0.5b@0.80 F2/1b@0.82 E2/1b@0.84 "
                "Bb1/1b@0.86 D2/1b@0.82 F2/1b@0.84 A2/1b@0.84 "
                * 4
            )
            + "D2/4b@0.82 C2/4b@0.78 A1/4b@0.74 "
            + rest(32)
        ),
    },
    # 5. Codec u-law (G.711) on struck clavinet funk riff (S2, S5)
    {
        "name": "codec_ulaw_clav",
        "patch": "codec-ulaw",
        "gain": "-4.0dB",
        "score": (
            rest(56)
            + (
                "D4/0.5b@0.84 F4/0.5b@0.80 G4/1b@0.86 A4/0.5b@0.88 C5/0.5b@0.84 A4/1b@0.82 "
                "G4/0.5b@0.82 F4/0.5b@0.80 E4/1b@0.82 D4/1b@0.84 r/1b "
                "F4/0.5b@0.84 G4/0.5b@0.82 A4/1b@0.86 Bb4/1b@0.86 A4/1b@0.82 "
                * 5
            )
            + rest(116)
            + (
                "D4/0.5b@0.84 F4/0.5b@0.80 G4/1b@0.86 A4/0.5b@0.88 C5/0.5b@0.84 A4/1b@0.82 "
                "G4/0.5b@0.82 F4/0.5b@0.80 E4/1b@0.82 D4/1b@0.84 r/1b "
                "F4/0.5b@0.84 G4/0.5b@0.82 A4/1b@0.86 Bb4/1b@0.86 A4/1b@0.82 "
                * 4
            )
            + rest(44)
        ),
    },
    # 6. Codec ADPCM on OB-Xa synth chord stabs + Neuro Z-Plane (S2, S5)
    {
        "name": "codec_adpcm_stabs",
        "patch": "codec-adpcm",
        "gain": "-5.0dB",
        "score": (
            rest(56)
            + (
                "D3,F3,A3/1.5b@0.82 r/2.5b C3,E3,G3/1.5b@0.80 r/2.5b "
                "Bb2,D3,F3/1.5b@0.82 r/2.5b A2,C3,E3/1.5b@0.80 r/2.5b "
                * 3
            )
            + "D3,F3,A3/2b@0.82 r/2b C3,E3,G3/2b@0.80 r/2b Bb2,D3,F3/2b@0.82 A2,C3,E3/2b@0.80 "
            + rest(116)
            + (
                "D3,F3,A3/1.5b@0.82 r/2.5b C3,E3,G3/1.5b@0.80 r/2.5b "
                "Bb2,D3,F3/1.5b@0.82 r/2.5b A2,C3,E3/1.5b@0.80 r/2.5b "
                * 3
            )
            + rest(44)
        ),
    },
    # 7. Codec CVSD (1-bit arcade speech delta) on syndrum punch groove (S2, S4, S5)
    {
        "name": "codec_cvsd_drums",
        "patch": "codec-cvsd",
        "gain": "-3.5dB",
        "score": (
            rest(56)
            + ("D2/1b@0.88 r/1b A2/0.5b@0.80 r/1.5b " * 15)
            + rest(60)
            + ("D2/2b@0.84 r/1b A2/1b@0.78 " * 14)
            + ("D2/1b@0.88 r/1b A2/0.5b@0.80 r/1.5b " * 15)
            + rest(32)
        ),
    },
    # 8. Inline z90 Neuro Z-Plane Reese bassline on analog saw (S2, S5)
    {
        "name": "z90_neuro_reese",
        "patch": {
            "synth": {
                "lfo": {"z": {"wave": "tri", "rate": 0.36}},
                "layers": [{
                    "type": "analog",
                    "analog": {
                        "kind": "ms20", "drift": 0.28, "sub": 0.45, "drive": 0.42,
                        "spread": 0.65, "cutoff": 0.78, "res": 0.30, "mod_amt": 0.25,
                    },
                }],
                "amp": "8ms 0 1 180ms",
            },
            "fx": [{
                "type": "zplane", "kind": "neuro", "morph": 0.52, "freq": 0.48,
                "q": 0.72, "drive": 0.42, "spread": 0.62, "mix": 0.85,
            }],
        },
        "gain": "-5.5dB",
        "score": (
            rest(68)
            + (
                "D2/4b@0.82 C2/4b@0.80 Bb1/4b@0.82 A1/4b@0.80 "
                * 3
            )
            + rest(116)
            + ("D2/4b@0.82 C2/4b@0.80 Bb1/4b@0.82 A1/4b@0.80 " * 3)
            + rest(44)
        ),
    },
    # 9. Rings Modal + Inharm + FMVoice 3/4 Waltz Trio (S3)
    {
        "name": "rings_modal_waltz",
        "patch": "rings-modal",
        "gain": "-1.5dB",
        "score": (
            rest(116)
            + (
                "D4/1b@0.84 F4/1b@0.80 A4/1b@0.86 G4/1b@0.82 F4/1b@0.80 E4/1b@0.80 "
                "D4/1b@0.84 A4/1b@0.86 C5/1b@0.88 A4/1b@0.84 G4/1b@0.82 F4/1b@0.80 "
                * 5
            )
            + rest(148)
        ),
    },
    {
        "name": "rings_inharm_waltz",
        "patch": "rings-inharm",
        "gain": "-3.0dB",
        "score": (
            rest(116)
            + ("D5/3b@0.78 C5/3b@0.76 Bb4/3b@0.76 A4/3b@0.78 " * 5)
            + rest(148)
        ),
    },
    {
        "name": "rings_fmvoice_waltz",
        "patch": "rings-fmvoice",
        "gain": "-2.5dB",
        "score": (
            rest(116)
            + ("r/1b F4/1b@0.78 A4/1b@0.80 r/1b E4/1b@0.76 G4/1b@0.78 r/1b D4/1b@0.78 F4/1b@0.80 r/1b C4/1b@0.76 E4/1b@0.78 " * 5)
            + rest(148)
        ),
    },
    # 10. Inline z90 Elka Rhapsody 610 + Metal Z-Plane 3/4 waltz shimmer (S3)
    {
        "name": "z90_rhapsody_metal",
        "patch": {
            "synth": {
                "layers": [{
                    "type": "stringmachine",
                    "stringmachine": {
                        "kind": "rhapsody", "cello": 0.35, "chorus_rate": 0.55, "spread": 0.82,
                        "ensemble": 0.78, "bright": 0.74, "formant": 0.56,
                    },
                }],
                "amp": "18ms 0 1 280ms",
            },
            "fx": [{
                "type": "zplane", "kind": "metal", "morph": 0.42, "freq": 0.54,
                "q": 0.52, "drive": 0.22, "spread": 0.68, "mix": 0.58,
            }],
        },
        "gain": "-4.5dB",
        "score": (
            rest(116)
            + ("D3,F3,A3/6b@0.76 Bb2,D3,F3/6b@0.74 G2,Bb2,D3/6b@0.76 A2,C3,E3/6b@0.74 " * 2)
            + "D3,F3,A3/6b@0.76 Bb2,D3,F3/6b@0.74 "
            + rest(148)
        ),
    },
    # 11. Inline z90 Polymoog Vox Humana + Roland VP-330 + Logan String Melody + Phaser/Acid Z-Plane (S4, S1/S5 accents)
    {
        "name": "z90_polymoog_phaser",
        "patch": {
            "synth": {
                "layers": [{
                    "type": "stringmachine",
                    "stringmachine": {
                        "kind": "polymoog", "cello": 0.44, "chorus_rate": 0.38, "spread": 0.84,
                        "ensemble": 0.80, "bright": 0.64, "formant": 0.62,
                    },
                }],
                "amp": "30ms 0 1 360ms",
            },
            "fx": [{
                "type": "zplane", "kind": "phaser", "morph": 0.55, "freq": 0.50,
                "q": 0.62, "drive": 0.25, "spread": 0.70, "mix": 0.68,
            }],
        },
        "gain": "-4.0dB",
        "score": (
            rest(176)
            + "D3,A3,F4/8b@0.74 Bb2,F3,D4/8b@0.72 G2,D3,Bb3/8b@0.74 A2,E3,C4/8b@0.72 "
            "D3,A3,F4/8b@0.74 C3,G3,E4/8b@0.72 Bb2,F3,D4/8b@0.70 "
            + rest(92)
        ),
    },
    {
        "name": "z90_vp330_logan_acid",
        "patch": {
            "synth": {
                "layers": [
                    {
                        "type": "stringmachine",
                        "stringmachine": {
                            "kind": "vp330", "cello": 0.40, "chorus_rate": 0.45, "spread": 0.82,
                            "ensemble": 0.78, "bright": 0.66, "formant": 0.58,
                        },
                    },
                    {
                        "type": "stringmachine",
                        "stringmachine": {
                            "kind": "logan", "cello": 0.52, "chorus_rate": 0.35, "spread": 0.76,
                            "ensemble": 0.72, "bright": 0.60, "formant": 0.48,
                        },
                    },
                ],
                "amp": "28ms 0 1 340ms",
            },
            "fx": [{
                "type": "zplane", "kind": "acid", "morph": 0.46, "freq": 0.48,
                "q": 0.58, "drive": 0.28, "spread": 0.64, "mix": 0.60,
            }],
        },
        "gain": "-5.5dB",
        "score": (
            rest(176)
            + "F3,C4/8b@0.72 D3,A3/8b@0.70 Bb2,F3/8b@0.72 E3,A3/8b@0.70 "
            "F3,C4/8b@0.72 G3,D4/8b@0.70 F3,A3/8b@0.68 "
            + rest(92)
        ),
    },
    # 12. Codec GSM 06.10 mobile-phone vocal flute melody (S4, S5)
    {
        "name": "codec_gsm_flute",
        "patch": "codec-gsm",
        "gain": "-3.5dB",
        "score": (
            rest(180)
            + "A4/2b@0.80 G4/1b@0.78 F4/1b@0.78 D4/2b@0.76 F4/2b@0.78 "
            "G4/2b@0.80 A4/2b@0.82 C5/2b@0.84 A4/2b@0.80 "
            "G4/2b@0.78 F4/2b@0.76 E4/2b@0.74 D4/6b@0.72 "
            + rest(24)
            + "D5/2b@0.82 C5/2b@0.80 A4/2b@0.80 G4/2b@0.78 F4/2b@0.76 G4/2b@0.78 A4/4b@0.80 "
            + rest(76)
        ),
    },
]

song = {
    "meta": {
        "title": "Modal Resonator Strings, Vintage String Machines, Speech Codecs & Z-Plane Morphs",
        "artist": "chirper-one",
    },
    "tempo": [
        {"at": "0b",   "bpm": 76,  "meter": "4/4"},
        {"at": "56b",  "bpm": 114, "meter": "4/4"},
        {"at": "116b", "bpm": 126, "meter": "3/4"},
        {"at": "176b", "bpm": 92,  "meter": "4/4"},
        {"at": "232b", "bpm": 114, "meter": "4/4"},
        {"at": "292b", "bpm": 76,  "meter": "4/4"},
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
