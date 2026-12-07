#!/usr/bin/env python3
"""Generate chirpers14-t2 v15: 'Hardware ROMplers, Vacuum-Tube Pioneers, Studio Monitors, Spectral Resynth & Acoustic Soundboards' (z92).

Keeps chirpers14-t2's D minor world, 5-movement tempo/meter arc (including the 126 bpm 3/4 waltz),
and signature D4-F4-G4-A4-C5-A4-G4-F4 motif while showcasing all 5 newly live z92 engines (all 25
modes: rompler x5, pioneer x5, monitor x5, resynth x5, soundboard x5):
- 15 new libguard-clean additive patches strictly under rompler-* (x5), pioneer-* (x5), monitor-* (x5);
- Inline resynth (k5000, fs1r, acxel, synclavier, neuron) and soundboard (violin, dreadnought,
  grand, cello, calabash).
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


# 324 beats (~197 s) in D minor across 5 contrasting z92 movements:
# S1 (0..56b,   76 bpm 4/4): Tube Pioneers (Novachord, Photo-ANS, Telharmonium, Ondioline) + K5000/Grand Soundboard cathedral opening
# S2 (56..116b,114 bpm 4/4): 1988-1991 Hardware ROMplers (M1 Organ, M1 Piano, Slaprom, Orch Hit, Universe) + Boombox/Auratone/Carstereo groove
# S3 (116..176b,126 bpm 3/4): 3/4 Waltz — Spectral Resynth (FS1R, Acxel, Synclavier, Neuron) + Violin/Dreadnought/Calabash Soundboards
# S4 (176..232b, 92 bpm 4/4): Late-Night Studio Translation — NS-10M, Auratone, Cello Soundboard, Clavioline & Photo-ANS nocturne
# S5 (232..324b,114->76 bpm): Full z92 Finale (M1 Piano, Clavioline, Club PA, Orch Hit, Carstereo, K5000) -> Novachord/ANS/Grand coda

tracks = [
    # 1. 1939 Hammond Novachord 163-tube polyphonic pad (S1, S4, S5 coda)
    {
        "name": "pioneer_novachord_pad",
        "patch": "pioneer-novachord",
        "gain": "-5.5dB",
        "score": (
            "D3,A3,F4/8b@0.66 C3,G3,E4/8b@0.64 Bb2,F3,D4/8b@0.64 A2,E3,C4/8b@0.62 "
            "D3,A3,F4/8b@0.70 G2,D3,Bb3/8b@0.68 A2,E3,C4/8b@0.66 "
            + rest(120)
            + "D3,A3,F4/8b@0.68 Bb2,F3,D4/8b@0.66 G2,D3,Bb3/8b@0.68 A2,E3,C4/8b@0.66 "
            "D3,A3,F4/8b@0.68 C3,G3,E4/8b@0.66 Bb2,F3,D4/8b@0.64 "
            + "D3,A3,F4/8b@0.76 C3,G3,E4/8b@0.74 Bb2,F3,D4/8b@0.74 A2,E3,C4/8b@0.72 "
            "D3,A3,F4/8b@0.76 G2,D3,Bb3/8b@0.74 A2,E3,C4/8b@0.72 "
            "D3,A3,F4/12b@0.52 Bb2,F3,D4/12b@0.46 D3,A3,F4/12b@0.38"
        ),
    },
    # 2. 1958 Evgeny Murzin Photo-ANS glass-plate spectral halo (S1, S4, S5 coda)
    {
        "name": "pioneer_photoans_halo",
        "patch": "pioneer-photoans",
        "gain": "-11.0dB",
        "score": (
            "D4,A4/8b@0.62 C4,G4/8b@0.60 Bb3,F4/8b@0.60 A3,E4/8b@0.58 "
            "D4,A4/8b@0.64 G3,D4/8b@0.62 A3,E4/8b@0.60 "
            + rest(120)
            + "D4,A4/8b@0.62 Bb3,F4/8b@0.60 G3,D4/8b@0.62 A3,E4/8b@0.60 "
            "D4,A4/8b@0.62 C4,G4/8b@0.60 Bb3,F4/8b@0.58 "
            + rest(56)
            + "D4,A4/12b@0.52 Bb3,F4/12b@0.44 D4,A4/12b@0.36"
        ),
    },
    # 3. 1897 Thaddeus Cahill Telharmonium dynamo counterline (S1, S3)
    {
        "name": "pioneer_telharmonium",
        "patch": "pioneer-telharmonium",
        "gain": "-11.0dB",
        "score": (
            "D3/4b@0.76 A3/4b@0.74 C3/4b@0.74 G3/4b@0.72 Bb2/4b@0.74 F3/4b@0.72 A2/4b@0.72 E3/4b@0.70 "
            "D3/4b@0.76 A3/4b@0.74 G2/4b@0.74 D3/4b@0.72 A2/8b@0.72 "
            + rest(60)
            + ("D3/3b@0.76 A3/3b@0.74 F3/3b@0.74 C3/3b@0.72 Bb2/3b@0.74 A2/3b@0.72 " * 3)
            + "D3/6b@0.72 "
            + rest(148)
        ),
    },
    # 4. 1941 Ondioline knee-lever solo quoting signature D4-F4-G4-A4-C5-A4-G4-F4 motif (S1, S4, S5 coda)
    {
        "name": "pioneer_ondioline_lead",
        "patch": "pioneer-ondioline",
        "gain": "-6.0dB",
        "score": (
            rest(8)
            + "D4/2b@0.82 F4/1b@0.80 G4/1b@0.82 A4/2b@0.86 C5/1b@0.84 A4/1b@0.82 "
            "G4/2b@0.80 F4/2b@0.78 D4/4b@0.76 "
            "F4/2b@0.80 G4/1b@0.80 A4/1b@0.82 D5/2b@0.86 C5/2b@0.82 "
            "Bb4/2b@0.80 A4/2b@0.78 G4/2b@0.76 A4/6b@0.74 "
            + rest(136)
            + "D4/2b@0.80 F4/2b@0.78 G4/2b@0.82 A4/4b@0.84 C5/2b@0.82 A4/2b@0.80 G4/2b@0.78 "
            "F4/2b@0.76 E4/2b@0.76 D4/8b@0.72 "
            + rest(64)
            + "D4/3b@0.78 F4/3b@0.76 A4/6b@0.74 G4/3b@0.72 F4/3b@0.68 D4/6b@0.62"
        ),
    },
    # 5. 1947 Clavioline nasal tube solo lead (S2, S4, S5)
    {
        "name": "pioneer_clavioline_solo",
        "patch": "pioneer-clavioline",
        "gain": "-5.0dB",
        "score": (
            rest(64)
            + "D4/1b@0.84 F4/0.5b@0.80 G4/0.5b@0.82 A4/1b@0.86 C5/1b@0.86 A4/1b@0.82 G4/1b@0.80 F4/1b@0.78 D4/1b@0.80 "
            + rest(8)
            + "F4/1b@0.82 G4/0.5b@0.80 A4/0.5b@0.82 D5/1b@0.88 C5/1b@0.84 Bb4/1b@0.82 A4/1b@0.80 G4/1b@0.78 A4/1b@0.80 "
            + rest(116)
            + "A4/2b@0.82 G4/1b@0.80 F4/1b@0.80 D4/2b@0.78 F4/2b@0.80 G4/2b@0.82 A4/2b@0.84 C5/2b@0.86 A4/2b@0.82 "
            + rest(24)
            + "D4/1b@0.84 F4/0.5b@0.80 G4/0.5b@0.82 A4/1b@0.86 C5/1b@0.86 A4/1b@0.82 G4/1b@0.80 F4/1b@0.78 D4/1b@0.80 "
            + "F4/1b@0.82 G4/0.5b@0.80 A4/0.5b@0.82 D5/1b@0.88 C5/1b@0.84 A4/2b@0.82 D4/2b@0.78 "
            + rest(52)
        ),
    },
    # 6. Monitor Carstereo (trunk sub upright bass) foundation across all 5 movements
    {
        "name": "monitor_carstereo_bass",
        "patch": "monitor-carstereo",
        "gain": "-8.0dB",
        "score": (
            "D2/8b@0.82 C2/8b@0.80 Bb1/8b@0.80 A1/8b@0.78 D2/8b@0.82 G1/8b@0.80 A1/8b@0.78 "
            + rest(60)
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
    # 7. 1989 Slaprom metallic slap-bass groove (S2, S5)
    {
        "name": "rompler_slaprom_bass",
        "patch": "rompler-slaprom",
        "gain": "-7.5dB",
        "score": (
            rest(56)
            + (
                "D2/1b@0.86 r/0.5b D2/0.5b@0.82 F2/1b@0.84 G2/1b@0.86 "
                "A2/1b@0.84 r/0.5b G2/0.5b@0.80 F2/1b@0.82 E2/1b@0.84 "
                "Bb1/1b@0.86 D2/1b@0.82 F2/1b@0.84 A2/1b@0.84 "
                * 5
            )
            + rest(116)
            + (
                "D2/1b@0.86 r/0.5b D2/0.5b@0.82 F2/1b@0.84 G2/1b@0.86 "
                "A2/1b@0.84 r/0.5b G2/0.5b@0.80 F2/1b@0.82 E2/1b@0.84 "
                "Bb1/1b@0.86 D2/1b@0.82 F2/1b@0.84 A2/1b@0.84 "
                * 4
            )
            + rest(44)
        ),
    },
    # 8. 1988 Korg M1 Organ 2 percussive house bass-chord bounce (S2, S5)
    {
        "name": "rompler_m1organ_groove",
        "patch": "rompler-m1organ",
        "gain": "-8.5dB",
        "score": (
            rest(56)
            + (
                "D3/0.75b@0.84 r/0.25b F3/0.5b@0.80 G3/0.5b@0.82 A3/1b@0.86 r/1b "
                "C3/0.75b@0.82 r/0.25b E3/0.5b@0.80 G3/0.5b@0.82 A3/1b@0.84 r/1b "
                "Bb2/0.75b@0.84 r/0.25b D3/0.5b@0.80 F3/0.5b@0.82 A3/1b@0.84 r/1b "
                * 5
            )
            + rest(116)
            + (
                "D3/0.75b@0.84 r/0.25b F3/0.5b@0.80 G3/0.5b@0.82 A3/1b@0.86 r/1b "
                "C3/0.75b@0.82 r/0.25b E3/0.5b@0.80 G3/0.5b@0.82 A3/1b@0.84 r/1b "
                "Bb2/0.75b@0.84 r/0.25b D3/0.5b@0.80 F3/0.5b@0.82 A3/1b@0.84 r/1b "
                * 4
            )
            + rest(44)
        ),
    },
    # 9. 1988 Korg M1 Piano 16' bright house chord stabs quoting D minor harmony (S2, S5)
    {
        "name": "rompler_m1piano_stabs",
        "patch": "rompler-m1piano",
        "gain": "-8.5dB",
        "score": (
            rest(56)
            + (
                "D3,F3,A3/1.5b@0.84 r/2.5b C3,E3,G3/1.5b@0.82 r/2.5b "
                "Bb2,D3,F3/1.5b@0.84 r/2.5b A2,C3,E3/1.5b@0.82 r/2.5b "
                * 3
            )
            + "D3,F3,A3/2b@0.84 r/2b C3,E3,G3/2b@0.82 r/2b Bb2,D3,F3/2b@0.84 A2,C3,E3/2b@0.82 "
            + rest(116)
            + (
                "D3,F3,A3/1.5b@0.84 r/2.5b C3,E3,G3/1.5b@0.82 r/2.5b "
                "Bb2,D3,F3/1.5b@0.84 r/2.5b A2,C3,E3/1.5b@0.82 r/2.5b "
                * 3
            )
            + rest(44)
        ),
    },
    # 10. 1988 Korg M1 00 Universe chiff-into-choir pad (S2, S5)
    {
        "name": "rompler_universe_pad",
        "patch": "rompler-universe",
        "gain": "-6.0dB",
        "score": (
            rest(60)
            + "D4,A4/8b@0.78 C4,G4/8b@0.76 Bb3,F4/8b@0.76 A3,E4/8b@0.74 D4,A4/8b@0.78 G3,D4/8b@0.76 A3,E4/8b@0.74 "
            + rest(116)
            + "D4,A4/8b@0.78 C4,G4/8b@0.76 Bb3,F4/8b@0.76 A3,E4/8b@0.74 D4,A4/8b@0.78 G3,D4/8b@0.76 "
            + rest(44)
        ),
    },
    # 11. 1982 Fairlight / JV-1080 symphonic Orchestra Hit dramatic punctuation (S2, S5)
    {
        "name": "rompler_orchhit_hits",
        "patch": "rompler-orchhit",
        "gain": "-8.5dB",
        "score": (
            rest(56)
            + ("D3,A3,D4/1b@0.86 r/15b " * 3)
            + "Bb2,F3,D4/1b@0.84 r/7b A2,E3,C4/1b@0.84 r/3b "
            + rest(116)
            + ("D3,A3,D4/1b@0.86 r/15b " * 3)
            + "D3,A3,D4/2b@0.82 "
            + rest(42)
        ),
    },
    # 12. Monitor Boombox twin-driver portable syndrum groove (S2, S4, S5)
    {
        "name": "monitor_boombox_drums",
        "patch": "monitor-boombox",
        "gain": "-7.5dB",
        "score": (
            rest(56)
            + ("D2/1b@0.88 r/1b A2/0.5b@0.80 r/1.5b " * 15)
            + rest(60)
            + ("D2/2b@0.82 r/1b A2/1b@0.76 " * 14)
            + ("D2/1b@0.88 r/1b A2/0.5b@0.80 r/1.5b " * 15)
            + rest(32)
        ),
    },
    # 13. Monitor Auratone 5C mono mix-check cube struck clavinet riff (S2, S4, S5)
    {
        "name": "monitor_auratone_clav",
        "patch": "monitor-auratone",
        "gain": "-7.5dB",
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
    # 14. Monitor NS-10M studio nearfield OB-Xa chords (S4 nocturne)
    {
        "name": "monitor_ns10_obxa",
        "patch": "monitor-ns10",
        "gain": "-9.0dB",
        "score": (
            rest(176)
            + "D3,F3,A3/8b@0.76 Bb2,D3,F3/8b@0.74 G2,Bb2,D3/8b@0.76 A2,C3,E3/8b@0.74 "
            "D3,F3,A3/8b@0.76 C3,E3,G3/8b@0.74 Bb2,D3,F3/8b@0.72 "
            + rest(92)
        ),
    },
    # 15. Monitor ClubPA folded-horn Prophet-5 brass finale (S5)
    {
        "name": "monitor_clubpa_brass",
        "patch": "monitor-clubpa",
        "gain": "-8.0dB",
        "score": (
            rest(232)
            + "D3,A3,F4/4b@0.82 C3,G3,E4/4b@0.80 Bb2,F3,D4/4b@0.82 A2,E3,C4/4b@0.80 "
            "D3,A3,F4/4b@0.84 G2,D3,Bb3/4b@0.82 A2,E3,C4/4b@0.80 D3,A3,F4/4b@0.82 "
            "D3,A3,F4/4b@0.84 C3,G3,E4/4b@0.82 Bb2,F3,D4/4b@0.82 A2,E3,C4/4b@0.80 "
            "D3,A3,F4/8b@0.80 "
            + rest(36)
        ),
    },
    # 16. Inline z92 Resynth K5000S + Steinway Grand Soundboard cathedral resonance (S1, S5 coda)
    {
        "name": "z92_k5000_grand",
        "patch": {
            "synth": {
                "lfo": {"m": {"wave": "tri", "rate": 0.22}},
                "layers": [{
                    "type": "resynth",
                    "resynth": {
                        "kind": "k5000", "harmonics": 0.78, "unvoiced": 0.16, "spread": 0.78,
                        "morph": {"value": 0.46, "mod": [{"src": "lfo.m", "amount": 0.30}]},
                        "formant": 0.54, "stretch": 0.18,
                    },
                }],
                "amp": "28ms 0 1 380ms",
            },
            "fx": [{
                "type": "soundboard", "kind": "grand", "size": 0.45, "damp": 0.35,
                "air": 0.65, "wood": 0.62, "spread": 0.74, "mix": 0.72,
            }],
        },
        "gain": "-9.5dB",
        "score": (
            "D3,F3,A3/8b@0.68 C3,E3,G3/8b@0.66 Bb2,D3,F3/8b@0.66 A2,C3,E3/8b@0.64 "
            "D3,F3,A3/8b@0.70 G2,Bb2,D3/8b@0.68 A2,C3,E3/8b@0.66 "
            + rest(236)
            + "D3,F3,A3/12b@0.52 Bb2,D3,F3/12b@0.46 D3,F3,A3/8b@0.38"
        ),
    },
    # 17. Inline z92 Resynth FS1R + Stradivarius Violin Soundboard 3/4 waltz lead (S3)
    {
        "name": "z92_fs1r_violin_waltz",
        "patch": {
            "synth": {
                "layers": [{
                    "type": "resynth",
                    "resynth": {
                        "kind": "fs1r", "harmonics": 0.80, "unvoiced": 0.24, "spread": 0.74,
                        "morph": 0.58, "formant": 0.60, "stretch": 0.20,
                    },
                }],
                "amp": "10ms 0 1 240ms",
            },
            "fx": [{
                "type": "soundboard", "kind": "violin", "size": 0.50, "damp": 0.38,
                "air": 0.62, "wood": 0.70, "spread": 0.72, "mix": 0.74,
            }],
        },
        "gain": "-7.5dB",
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
    # 18. Inline z92 Resynth Synclavier II + Martin Dreadnought Soundboard 3/4 chime arps (S3)
    {
        "name": "z92_synclavier_dread_waltz",
        "patch": {
            "synth": {
                "layers": [{
                    "type": "resynth",
                    "resynth": {
                        "kind": "synclavier", "harmonics": 0.82, "unvoiced": 0.14, "spread": 0.76,
                        "morph": 0.52, "formant": 0.55, "stretch": 0.32,
                    },
                }],
                "amp": "4ms 0 1 220ms",
            },
            "fx": [{
                "type": "soundboard", "kind": "dreadnought", "size": 0.48, "damp": 0.42,
                "air": 0.58, "wood": 0.58, "spread": 0.70, "mix": 0.72,
            }],
        },
        "gain": "-8.0dB",
        "score": (
            rest(116)
            + ("D5/3b@0.80 C5/3b@0.78 Bb4/3b@0.78 A4/3b@0.80 " * 5)
            + rest(148)
        ),
    },
    # 19. Inline z92 Resynth Acxel + West-African Calabash Gourd Soundboard 3/4 pulse (S3)
    {
        "name": "z92_acxel_calabash_waltz",
        "patch": {
            "synth": {
                "layers": [{
                    "type": "resynth",
                    "resynth": {
                        "kind": "acxel", "harmonics": 0.76, "unvoiced": 0.18, "spread": 0.72,
                        "morph": 0.48, "formant": 0.52, "stretch": 0.24,
                    },
                }],
                "amp": "8ms 0 1 200ms",
            },
            "fx": [{
                "type": "soundboard", "kind": "calabash", "size": 0.52, "damp": 0.46,
                "air": 0.64, "wood": 0.46, "spread": 0.68, "mix": 0.76,
            }],
        },
        "gain": "-8.5dB",
        "score": (
            rest(116)
            + ("r/1b F4/1b@0.78 A4/1b@0.80 r/1b E4/1b@0.76 G4/1b@0.78 r/1b D4/1b@0.78 F4/1b@0.80 r/1b C4/1b@0.76 E4/1b@0.78 " * 5)
            + rest(148)
        ),
    },
    # 20. Inline z92 Resynth Hartmann Neuron + Luthier Cello Soundboard nocturne chords (S3, S4)
    {
        "name": "z92_neuron_cello",
        "patch": {
            "synth": {
                "layers": [{
                    "type": "resynth",
                    "resynth": {
                        "kind": "neuron", "harmonics": 0.74, "unvoiced": 0.20, "spread": 0.80,
                        "morph": 0.54, "formant": 0.48, "stretch": 0.26,
                    },
                }],
                "amp": "26ms 0 1 340ms",
            },
            "fx": [{
                "type": "soundboard", "kind": "cello", "size": 0.46, "damp": 0.40,
                "air": 0.60, "wood": 0.52, "spread": 0.74, "mix": 0.76,
            }],
        },
        "gain": "-8.5dB",
        "score": (
            rest(116)
            + ("D3,F3,A3/6b@0.76 Bb2,D3,F3/6b@0.74 G2,Bb2,D3/6b@0.76 A2,C3,E3/6b@0.74 " * 2)
            + "D3,F3,A3/6b@0.76 Bb2,D3,F3/6b@0.74 "
            + "F3,C4/8b@0.74 D3,A3/8b@0.72 Bb2,F3/8b@0.74 E3,A3/8b@0.72 "
            "F3,C4/8b@0.74 G3,D4/8b@0.72 F3,A3/8b@0.70 "
            + rest(92)
        ),
    },
]

song = {
    "meta": {
        "title": "Hardware ROMplers, Vacuum-Tube Pioneers, Studio Monitors, Spectral Resynth & Acoustic Soundboards",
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
