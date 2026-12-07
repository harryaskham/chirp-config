#!/usr/bin/env python3
"""Generate chirpers14-t4 v1: 'Midnight Arcade, Swung Dub & Living Forest' (all 8 live z85 engines).

A sharp contrast against t1/t2 (D minor 4/4+3/4) AND t3 (F# Lydian 5/4+7/8+160bpm DnB):
- Key: Eb Mixolydian / C Dorian (Eb, F, G, Ab, Bb, C, Db) — warm nocturnal brassy-blues modal groove.
- Meters & tempos: 6/8 swung forest-dub (88 bpm) -> 4/4 Berlin trance & 16-bit arcade electro
  (124 bpm) -> 6/8 swung hearth/cello ballad (78 bpm) -> 4/4 high-drive PC-98/OPZ synth-funk
  (144 bpm) -> 6/8 nocturnal rainforest coda (72 bpm).
- Showcases all 8 live z85 engines via 20 additive patches (bio-*, fmchip-*, stepgate-*,
  ensemble-*) plus inline microsound (glass/cello), cymbal (hihat), flanger (tzf/jet), and
  spectra (sieve).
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


# 360 beats (~204 s) in Eb Mixolydian / C Dorian across 5 contrasting movements:
# S1 (0..60b,    88 bpm, 6/8): Nocturnal Forest 6/8 Intro (bio whale/birdsong/brook + Solina + Microsound glass/TZF + CE-1 bass)
# S2 (60..140b, 124 bpm, 4/4): Berlin Trance & 16-Bit Electro (Stepgate trance/chopper + YM2612 slap bass + YM2151 + OPNA + Cymbal hihat)
# S3 (140..200b, 78 bpm, 6/8): Swung Hearthlight Cello Dub (Bio hearth + Stepgate dub + Microsound cello/Jet flanger + CE-1 + Trichorus)
# S4 (200..280b,144 bpm, 4/4): PC-98 / OPZ Spectra Funk Drive (Spectra sieve on OPZ + Stepgate polyrhythm + YM2612 + YM2151 + Bio cicada)
# S5 (280..360b,124->72 bpm, 4/4->6/8): Eb Mixolydian Finale & 6/8 Rainforest Dawn Coda

tracks = [
    # 1. Bio Whale deep Eb Mixolydian ocean bed (S1, S3, S5 coda)
    {
        "name": "bio_whale",
        "patch": "bio-whale",
        "gain": "-5.0dB",
        "score": (
            "Eb2/12b@0.74 Db2/12b@0.72 C2/12b@0.72 Bb1/12b@0.70 Eb2/12b@0.74 "
            + rest(80)
            + "C2/12b@0.72 Ab1/12b@0.70 Bb1/12b@0.72 G1/12b@0.70 C2/12b@0.72 "
            + rest(124)
            + "Eb2/12b@0.70 Db2/12b@0.66 Eb2/12b@0.58"
        ),
    },
    # 2. Bio Birdsong Eb Mixolydian calls (S1, S5 coda)
    {
        "name": "bio_birdsong",
        "patch": "bio-birdsong",
        "gain": "-4.5dB",
        "score": (
            rest(6)
            + "Eb5/3b@0.78 G5/1.5b@0.76 Bb5/1.5b@0.80 Db6/3b@0.82 C6/3b@0.78 "
            "Bb5/3b@0.74 Ab5/1.5b@0.72 G5/1.5b@0.72 Eb5/6b@0.70 "
            "F5/3b@0.74 G5/1.5b@0.76 Bb5/1.5b@0.78 C6/3b@0.80 Bb5/3b@0.76 "
            "Ab5/3b@0.74 G5/3b@0.72 Eb5/6b@0.68 r/6b "
            + rest(264)
            + "Eb5/3b@0.74 G5/1.5b@0.72 Bb5/1.5b@0.76 Db6/3b@0.76 C6/3b@0.72 "
            "Bb5/3b@0.68 G5/3b@0.64 Eb5/6b@0.58 r/6b Bb5/3b@0.64 Eb5/3b@0.56"
        ),
    },
    # 3. Bio Brook 6/8 stream (S1, S3, S5 coda)
    {
        "name": "bio_brook",
        "patch": "bio-brook",
        "gain": "-7.0dB",
        "score": (
            "Eb4/12b@0.68 Bb4/12b@0.66 Db5/12b@0.66 C5/12b@0.64 Eb4/12b@0.66 "
            + rest(80)
            + "C4/12b@0.64 Ab4/12b@0.62 Bb4/12b@0.64 G4/12b@0.62 C4/12b@0.62 "
            + rest(124)
            + "Eb4/12b@0.64 Bb4/12b@0.60 Eb4/12b@0.54"
        ),
    },
    # 4. Bio Hearth crackling 6/8 firelight (S3)
    {
        "name": "bio_hearth",
        "patch": "bio-hearth",
        "gain": "-6.5dB",
        "score": (
            rest(140)
            + "C3/12b@0.72 Ab2/12b@0.70 Bb2/12b@0.72 G2/12b@0.70 C3/12b@0.70 "
            + rest(160)
        ),
    },
    # 5. Bio Cicada summer chorus (S1, S4)
    {
        "name": "bio_cicada",
        "patch": "bio-cicada",
        "gain": "-9.5dB",
        "score": (
            rest(24)
            + "Bb4/12b@0.64 Eb4/12b@0.62 r/12b "
            + rest(140)
            + "Bb4/16b@0.62 r/16b Eb4/16b@0.60 r/16b C5/16b@0.60 "
            + rest(80)
        ),
    },
    # 6. Ensemble Solina 1974 3-phase ribbon chords (S1, S5)
    {
        "name": "ensemble_solina",
        "patch": "ensemble-solina",
        "gain": "-5.5dB",
        "score": (
            "Eb3,G3,Bb3,Db4/12b@0.70 Db3,F3,Ab3,C4/12b@0.68 C3,Eb3,G3,Bb3/12b@0.68 "
            "Bb2,D3,F3,Ab3/12b@0.66 Eb3,G3,Bb3,Db4/12b@0.70 "
            + rest(220)
            + "Eb3,G3,Bb3,Db4/8b@0.72 Db3,F3,Ab3,C4/8b@0.70 C3,Eb3,G3,Bb3/8b@0.72 Bb2,D3,F3,Ab3/8b@0.70 "
            "Ab2,C3,Eb3,G3/8b@0.72 Bb2,D3,F3,Ab3/4b@0.70 "
            "Eb3,G3,Bb3,Db4/12b@0.68 Db3,F3,Ab3,C4/12b@0.64 Eb3,G3,Bb3,Db4/12b@0.58"
        ),
    },
    # 7. FMchip YM2612 Sega Genesis slap bass (S2, S4, S5)
    {
        "name": "ym2612_bass",
        "patch": "fmchip-ym2612",
        "gain": "-4.0dB",
        "score": (
            rest(60)
            + (
                "Eb2/1b@0.86 r/0.5b Eb2/0.5b@0.80 G2/1b@0.82 Bb2/1b@0.84 "
                "Db2/1b@0.84 r/0.5b Db2/0.5b@0.78 F2/1b@0.80 Ab2/1b@0.82 "
                "C2/1b@0.84 r/0.5b C2/0.5b@0.78 Eb2/1b@0.80 G2/1b@0.82 "
                "Bb1/1b@0.86 D2/1b@0.82 F2/1b@0.84 Bb2/1b@0.86 "
                * 5
            )
            + rest(60)
            + (
                "C2/1b@0.86 r/0.5b C2/0.5b@0.80 Eb2/1b@0.82 G2/1b@0.84 "
                "Ab1/1b@0.84 r/0.5b Ab1/0.5b@0.78 C2/1b@0.80 Eb2/1b@0.82 "
                "Bb1/1b@0.84 r/0.5b Bb1/0.5b@0.78 D2/1b@0.80 F2/1b@0.82 "
                "Eb2/1b@0.86 G2/1b@0.82 Bb2/1b@0.84 Db3/1b@0.86 "
                * 5
            )
            + (
                "Eb2/1b@0.86 r/0.5b Eb2/0.5b@0.80 G2/1b@0.82 Bb2/1b@0.84 "
                "Db2/1b@0.84 r/0.5b Db2/0.5b@0.78 F2/1b@0.80 Ab2/1b@0.82 "
                "C2/1b@0.84 r/0.5b C2/0.5b@0.78 Eb2/1b@0.80 G2/1b@0.82 "
                "Bb1/1b@0.86 D2/1b@0.82 F2/1b@0.84 Bb2/1b@0.86 "
                * 2
            )
            + "Eb2/4b@0.82 Db2/4b@0.78 Bb1/4b@0.74 "
            + rest(36)
        ),
    },
    # 8. FMchip YM2151 OPM Arcade stereo lead (S2, S4, S5)
    {
        "name": "ym2151_lead",
        "patch": "fmchip-ym2151",
        "gain": "-4.5dB",
        "score": (
            rest(68)
            + (
                "Eb4/0.5b@0.84 F4/0.5b@0.80 G4/1b@0.86 Bb4/1b@0.88 Db5/1b@0.86 "
                "C5/0.5b@0.82 Bb4/0.5b@0.80 G4/1b@0.82 F4/2b@0.80 "
                "Ab4/1b@0.84 G4/0.5b@0.82 F4/0.5b@0.80 Eb4/1b@0.82 F4/1b@0.84 "
                "Bb4/2b@0.88 Ab4/1b@0.84 G4/1b@0.82 "
                * 4
            )
            + rest(8)
            + rest(60)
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
    # 9. FMchip OPNA PC-98 + OPL2 AdLib counter-arps (S2, S4)
    {
        "name": "opna_arps",
        "patch": "fmchip-opna",
        "gain": "-6.0dB",
        "score": (
            rest(76)
            + (
                "Eb5/0.5b@0.76 G5/0.5b@0.74 Bb5/0.5b@0.78 Db6/0.5b@0.76 "
                "C6/0.5b@0.74 Bb5/0.5b@0.72 Ab5/0.5b@0.74 G5/0.5b@0.76 "
                "F5/0.5b@0.74 Ab5/0.5b@0.76 C6/0.5b@0.78 Bb5/0.5b@0.76 "
                "G5/0.5b@0.76 Bb5/0.5b@0.78 Db6/0.5b@0.80 Eb6/0.5b@0.78 "
                * 8
            )
            + rest(60)
            + (
                "C5/0.5b@0.76 Eb5/0.5b@0.74 G5/0.5b@0.78 Bb5/0.5b@0.76 "
                "Ab5/0.5b@0.74 G5/0.5b@0.72 F5/0.5b@0.74 Eb5/0.5b@0.76 "
                * 20
            )
            + rest(80)
        ),
    },
    # 10. Stepgate Trance pumping Berlin stereo pad (S2, S5)
    {
        "name": "stepgate_trance",
        "patch": "stepgate-trance",
        "gain": "-5.0dB",
        "score": (
            rest(60)
            + (
                "Eb3,G3,Bb3/4b@0.76 Db3,F3,Ab3/4b@0.74 C3,Eb3,G3/4b@0.76 Bb2,D3,F3/4b@0.74 "
                * 5
            )
            + rest(140)
            + (
                "Eb3,G3,Bb3/4b@0.78 Db3,F3,Ab3/4b@0.76 C3,Eb3,G3/4b@0.78 Bb2,D3,F3/4b@0.76 "
                * 2
            )
            + "Eb3,G3,Bb3,Db4/12b@0.72 "
            + rest(36)
        ),
    },
    # 11. Stepgate Polyrhythm Euclidean stereo matrix (S4)
    {
        "name": "stepgate_poly",
        "patch": "stepgate-polyrhythm",
        "gain": "-5.5dB",
        "score": (
            rest(200)
            + (
                "C3,Eb3,G3,Bb3/4b@0.76 Ab2,C3,Eb3,G3/4b@0.74 Bb2,D3,F3,Ab3/4b@0.76 Eb3,G3,Bb3,Db4/4b@0.74 "
                * 5
            )
            + rest(80)
        ),
    },
    # 12. Stepgate Dub swung 6/8 off-beat clavinet stabs (S3)
    {
        "name": "stepgate_dub",
        "patch": "stepgate-dub",
        "gain": "-5.0dB",
        "score": (
            rest(140)
            + "C3,Eb3,G3,Bb3/12b@0.76 Ab2,C3,Eb3,G3/12b@0.74 Bb2,D3,F3,Ab3/12b@0.76 "
            "G2,Bb2,D3,F3/12b@0.74 C3,Eb3,G3,Bb3/12b@0.74 "
            + rest(160)
        ),
    },
    # 13. Ensemble CE-1 JFET fretless 6/8 bass (S1, S3)
    {
        "name": "ensemble_ce1",
        "patch": "ensemble-ce1",
        "gain": "-3.5dB",
        "score": (
            "Eb2/6b@0.78 Bb2/6b@0.74 Db2/6b@0.76 Ab2/6b@0.72 C2/6b@0.76 G2/6b@0.72 "
            "Bb1/6b@0.74 F2/6b@0.70 Eb2/12b@0.76 "
            + rest(80)
            + "C2/3b@0.82 r/1.5b Eb2/1.5b@0.78 G2/3b@0.80 Bb2/3b@0.78 "
            "Ab1/3b@0.80 r/1.5b C2/1.5b@0.78 Eb2/3b@0.80 G2/3b@0.78 "
            "Bb1/3b@0.82 r/1.5b D2/1.5b@0.78 F2/3b@0.80 Ab2/3b@0.78 "
            "G1/3b@0.80 r/1.5b Bb1/1.5b@0.76 D2/3b@0.78 F2/3b@0.76 "
            "C2/6b@0.80 G2/6b@0.74 "
            + rest(160)
        ),
    },
    # 14. Ensemble Trichorus Dytronics flute lead (S3, S5)
    {
        "name": "ensemble_trichorus",
        "patch": "ensemble-trichorus",
        "gain": "-5.0dB",
        "score": (
            rest(146)
            + "C5/3b@0.78 Bb4/1.5b@0.76 G4/1.5b@0.76 Ab4/3b@0.78 G4/3b@0.76 "
            "F4/3b@0.74 G4/1.5b@0.76 Bb4/1.5b@0.78 C5/6b@0.80 "
            "Db5/3b@0.80 C5/1.5b@0.78 Bb4/1.5b@0.76 G4/3b@0.76 F4/3b@0.74 "
            "Eb4/3b@0.74 G4/3b@0.76 C5/6b@0.74 "
            + rest(14)
            + rest(116)
            + "Eb5/3b@0.76 Db5/1.5b@0.74 C5/1.5b@0.76 Bb4/3b@0.74 G4/3b@0.72 "
            "Ab4/3b@0.70 G4/3b@0.68 Eb4/6b@0.64 Bb4/3b@0.66 G4/3b@0.62 Eb4/6b@0.56"
        ),
    },
    # 15. Inline z85 Cymbal kit (Turkish B20 bronze live-pedal hihat) (S2, S3, S4, S5)
    {
        "name": "z85_cymbal_kit",
        "patch": {
            "synth": {
                "lfo": {"op": {"wave": "tri", "rate": 0.58}},
                "layers": [
                    {
                        "type": "cymbal",
                        "cymbal": {
                            "kind": "hihat",
                            "open": {"value": 0.28, "mod": [{"src": "lfo.op", "amount": 0.26}]},
                            "pos": 0.48,
                            "shimmer": 0.52,
                            "size": 0.44,
                            "stick": 0.68,
                            "trash": 0.20,
                        },
                    }
                ],
                "amp": "2ms 0 1 110ms",
            },
            "fx": [{"type": "reflect", "kind": "booth", "size": 0.34, "damp": 0.44, "mix": 0.16}],
        },
        "gain": "-8.5dB",
        "score": (
            rest(60)
            + ("A4/0.5b@0.70 A4/0.5b@0.52 A4/0.5b@0.74 A4/0.5b@0.50 " * 40)
            + ("A4/1.5b@0.66 A4/1.5b@0.52 A4/1.5b@0.62 A4/1.5b@0.50 " * 10)
            + ("A4/0.5b@0.72 A4/0.5b@0.54 A4/0.5b@0.76 A4/0.5b@0.52 " * 40)
            + ("A4/0.5b@0.72 A4/0.5b@0.54 A4/0.5b@0.76 A4/0.5b@0.52 " * 22)
            + rest(36)
        ),
    },
    # 16. Inline z85 Microsound Glass + TZF Through-Zero Flanger (S1, S5)
    {
        "name": "z85_microsound_tzf",
        "patch": {
            "synth": {
                "lfo": {"dn": {"wave": "tri", "rate": 0.30}},
                "layers": [
                    {
                        "type": "microsound",
                        "microsound": {
                            "kind": "glass",
                            "density": {"value": 0.74, "mod": [{"src": "lfo.dn", "amount": 0.22}]},
                            "size": 0.50,
                            "spray": 0.40,
                            "freeze": 0.22,
                            "shimmer": 0.38,
                            "tone": 0.80,
                        },
                    }
                ],
                "amp": "35ms 0 1 320ms",
            },
            "fx": [
                {"type": "flanger", "kind": "tzf", "rate": 0.24, "depth": 0.74, "manual": 0.50, "feedback": 0.46, "spread": 0.84, "warmth": 0.34, "mix": 0.68},
            ],
        },
        "gain": "-4.5dB",
        "score": (
            rest(12)
            + "Eb4,Bb4/6b@0.74 Db4,Ab4/6b@0.72 C4,G4/6b@0.74 Bb3,F4/6b@0.72 "
            "Ab3,Eb4/12b@0.72 Eb4,Bb4/12b@0.72 "
            + rest(264)
            + "Eb4,Bb4/12b@0.72 Db4,Ab4/12b@0.68 Eb4,Bb4/12b@0.58"
        ),
    },
    # 17. Inline z85 Microsound Cello Cloud + Flanger Jet (S3)
    {
        "name": "z85_cello_jet",
        "patch": {
            "synth": {
                "layers": [
                    {
                        "type": "microsound",
                        "microsound": {
                            "kind": "cello",
                            "density": 0.78,
                            "size": 0.62,
                            "spray": 0.30,
                            "freeze": 0.25,
                            "shimmer": 0.20,
                            "tone": 0.68,
                        },
                    }
                ],
                "amp": "60ms 0 1 360ms",
            },
            "fx": [
                {"type": "flanger", "kind": "jet", "rate": 0.30, "depth": 0.76, "manual": 0.50, "feedback": -0.52, "spread": 0.88, "warmth": 0.38, "mix": 0.60},
            ],
        },
        "gain": "-4.5dB",
        "score": (
            rest(140)
            + "C3,G3/12b@0.76 Ab2,Eb3/12b@0.74 Bb2,F3/12b@0.76 G2,D3/12b@0.74 C3,G3/12b@0.74 "
            + rest(160)
        ),
    },
    # 18. Inline z85 Spectra Sieve on FMchip OPZ 8-waveform metallic synth (S4, S5)
    {
        "name": "z85_spectra_opz",
        "patch": {
            "synth": {
                "layers": [
                    {
                        "type": "fmchip",
                        "fmchip": {
                            "kind": "opz",
                            "dac_grit": 0.46,
                            "spread": 0.78,
                            "index": 0.74,
                            "feedback": 0.76,
                            "morph": 0.68,
                        },
                    }
                ],
                "amp": "12ms 0 1 200ms",
            },
            "fx": [
                {"type": "spectra", "kind": "sieve", "amount": 0.72, "tune": 0.52, "tilt": 0.18, "spread": 0.80, "feedback": 0.52, "mix": 0.72},
            ],
        },
        "gain": "-9.5dB",
        "score": (
            rest(200)
            + (
                "C4/2b@0.76 Eb4/2b@0.78 G4/2b@0.80 Bb4/2b@0.80 "
                "Ab4/2b@0.78 G4/2b@0.76 F4/2b@0.74 Eb4/2b@0.76 "
                * 5
            )
            + "Eb4/2b@0.78 G4/2b@0.80 Bb4/2b@0.82 Db5/2b@0.80 C5/2b@0.78 Bb4/2b@0.76 Eb4/4b@0.74 "
            + rest(64)
        ),
    },
]

song = {
    "meta": {
        "title": "Midnight Arcade, Swung Dub & Living Forest",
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
