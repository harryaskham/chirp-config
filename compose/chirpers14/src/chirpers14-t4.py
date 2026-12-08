#!/usr/bin/env python3
"""Generate chirpers14-t4 v11: 'Afro-Cuban Percussion, Studio Tube Saturators & Holographic Micro-Loopers' (z103).

Keeps chirpers14-t4's Eb Mixolydian / C Dorian 6-movement 360-beat 6/8 + 4/4 A-B-C-D-B'-A' rondo arc
while showcasing all 3 newly live z103 engines (all 15 modes):
- 10 new libguard-clean additive patches: tubebox-* (x5), latinperc-* (x5);
- 5 inline glitchbox (x5: microcosm/mood/tensor/countto5/kaoss) tracks,
  plus a crisp drumbox-tr808 sub/hi-hat pocket in B/B'.
"""
import json, pathlib, sys

OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else (
    pathlib.Path.home() / ".config" / "chirp" / "songs" / "chirpers14-t4.yaml"
)


def rest(beats):
    out = []
    n = beats
    while n >= 4:
        out.append("r/4b")
        n -= 4
    if n > 0:
        out.append(f"r/{n}b")
    return " ".join(out) + (" " if out else "")


# 360 beats (~216 s) in Eb Mixolydian / C Dorian across clear A - B - C - D - B' - A' rondo:
# A  (  0.. 60b,  84 bpm 6/8): Havana Tube Dawn — Ampex 351 bass, FATSO chords, Culture Vulture Rhodes motif, Bata, Claves, Microcosm halo
# B  ( 60..132b, 118 bpm 4/4): Salsa Timbales, Distressor Clav, Overstayer Guitar & Kaoss/Count-to-5 Drive (EXACT 72b reprise in B'!)
# C  (132..192b, 132 bpm 6/8): Rio Samba Pandeiro, Agogo, Bata & Red Panda Tensor 6/8 Scherzo
# D  (192..240b,  82 bpm 4/4): Hushed C-Dorian Chase Bliss MOOD & Tensor Midnight Valley (deliberate quiet contrast!)
# B' (240..312b, 118 bpm 4/4): Exact 72-beat reprise of B!
# A' (312..360b,  84 bpm 6/8): Faithful 48-beat prefix-reprise of A!

A_AMPEX_48 = "Eb2/6b@0.78 Bb1/6b@0.76 Db2/6b@0.76 Ab1/6b@0.76 C2/6b@0.76 G1/6b@0.74 Ab1/6b@0.78 Bb1/6b@0.76 "  # 48b
A_AMPEX_60 = A_AMPEX_48 + "Eb2/6b@0.78 Bb1/6b@0.76 "  # 60b
A_FATSO_48 = (
    "Eb3,G3,Bb3/6b@0.74 Db3,F3,Ab3/6b@0.72 C3,Eb3,G3/6b@0.74 Bb2,D3,F3/6b@0.72 "
    "Eb3,G3,Bb3/6b@0.74 Ab2,C3,Eb3/6b@0.72 Bb2,D3,F3/6b@0.72 Eb3,G3,Bb3/6b@0.74 "
)  # 48b
A_FATSO_60 = A_FATSO_48 + "Db3,F3,Ab3/6b@0.72 Bb2,D3,F3/6b@0.72 "  # 60b
A_VULT_48 = (
    "Eb4/2b@0.82 F4/1b@0.78 G4/2b@0.84 Bb4/1b@0.86 C5/3b@0.86 Bb4/3b@0.82 "
    "Ab4/2b@0.80 G4/1b@0.78 F4/2b@0.78 Eb4/1b@0.76 G4/3b@0.80 F4/3b@0.76 "
    "Eb4/2b@0.80 G4/1b@0.80 Bb4/2b@0.84 Db5/1b@0.86 C5/3b@0.84 Bb4/3b@0.80 "
    "Ab4/2b@0.78 G4/2b@0.76 F4/2b@0.76 Eb4/6b@0.76 "
)  # 48b
A_VULT_60 = A_VULT_48 + "Bb4/3b@0.80 Ab4/3b@0.76 G4/3b@0.76 F4/3b@0.74 "  # 60b
A_BATA_48 = "Eb3/1.5b@0.80 Bb3/1.5b@0.74 Eb3/1b@0.76 G3/0.5b@0.72 Bb3/1.5b@0.78 " * 8  # 48b
A_BATA_60 = A_BATA_48 + ("Eb3/1.5b@0.80 Bb3/1.5b@0.74 Eb3/1b@0.76 G3/0.5b@0.72 Bb3/1.5b@0.78 " * 2)  # 60b
A_CLAV_48 = "r/1.5b Bb4/0.5b@0.76 r/1b Bb4/0.5b@0.74 r/1.5b Bb4/0.5b@0.78 r/0.5b " * 8  # 48b
A_CLAV_60 = A_CLAV_48 + ("r/1.5b Bb4/0.5b@0.76 r/1b Bb4/0.5b@0.74 r/1.5b Bb4/0.5b@0.78 r/0.5b " * 2)  # 60b
A_MICRO_48 = "Eb4,Bb4/12b@0.70 Db4,Ab4/12b@0.68 C4,G4/12b@0.70 Ab3,Eb4/12b@0.68 "  # 48b
A_MICRO_60 = A_MICRO_48 + "Bb3,F4/12b@0.66 "  # 60b

# B section: 72 beats (18 bars of 4/4 at 118 bpm)
B_AMPEX_72 = (
    "Eb2/1b@0.86 r/0.5b Eb2/0.5b@0.82 G2/1b@0.84 Ab2/1b@0.84 "
    "Bb2/1b@0.86 r/0.5b Ab2/0.5b@0.80 G2/1b@0.82 F2/1b@0.82 "
) * 9  # 72b
B_DIST_72 = (
    "Eb3,G3,Bb3/0.75b@0.84 r/0.25b Eb3,G3,Bb3/0.5b@0.78 r/0.5b Db3,F3,Ab3/1b@0.82 r/1b "
    "C3,Eb3,G3/0.75b@0.84 r/0.25b C3,Eb3,G3/0.5b@0.78 r/0.5b Bb2,D3,F3/1b@0.82 r/1b "
) * 9  # 72b
B_OVER_72 = (
    "Eb4/0.5b@0.86 F4/0.5b@0.82 G4/1b@0.88 Bb4/0.5b@0.88 C5/0.5b@0.84 Db5/1b@0.88 "
    "C5/0.5b@0.84 Bb4/0.5b@0.82 Ab4/1b@0.84 G4/1b@0.82 F4/1b@0.80 Eb4/1b@0.84 "
) * 9  # 72b
B_VULT_72 = "Eb3,Bb3/2b@0.80 r/2b Db3,Ab3/2b@0.78 r/2b " * 9  # 72b
B_TIMB_72 = (
    "Eb3/0.5b@0.86 Bb3/0.5b@0.80 Eb4/0.5b@0.84 r/0.5b Bb3/0.5b@0.82 Eb4/0.5b@0.84 G3/1b@0.82 "
    * 18
)  # 72b
B_AGOGO_72 = (
    "r/0.5b Bb4/0.5b@0.82 r/0.5b Eb4/0.5b@0.78 Bb4/0.5b@0.84 r/0.5b Eb4/0.5b@0.80 r/0.5b "
    * 18
)  # 72b
B_CLAV_72 = "Bb4/0.5b@0.82 r/1b Bb4/0.5b@0.80 r/1b Bb4/0.5b@0.82 r/0.5b " * 18  # 72b
B_KAOSS_72 = "r/1b Eb3,G3,Bb3/1b@0.82 r/2b r/1b Db3,F3,Ab3/1b@0.80 r/2b " * 9  # 72b
B_CT5_72 = "r/0.5b Eb4/0.5b@0.80 Bb4/0.5b@0.82 G4/0.5b@0.78 r/2b " * 18  # 72b
B_808_72 = "Eb1/0.5b@0.86 F#5/0.5b@0.80 D5/0.5b@0.78 F#5/0.5b@0.80 Eb1/0.5b@0.82 F#5/0.5b@0.80 D5/0.5b@0.78 F#5/0.5b@0.80 " * 18  # 72b

tracks = [
    # 1. Tubebox Ampex 351 — glowing 1958 tube tape preamp bass in A, B, B', A'
    {
        "name": "tubebox_ampex351_bass",
        "patch": "tubebox-ampex351",
        "gain": "-8.5dB",
        "score": (
            A_AMPEX_60
            + B_AMPEX_72
            + rest(108)
            + B_AMPEX_72
            + A_AMPEX_48
        ),
    },
    # 2. Tubebox FATSO — Empirical Labs FATSO Sr. velvet Prophet-5 chords entering mid-A (beat 24), C 6/8 & A'
    {
        "name": "tubebox_fatso_chords",
        "patch": "tubebox-fatso",
        "gain": "-10.5dB",
        "score": (
            rest(24)
            + "Eb3,G3,Bb3/6b@0.74 Ab2,C3,Eb3/6b@0.72 Bb2,D3,F3/6b@0.72 Eb3,G3,Bb3/6b@0.74 "
            + "Db3,F3,Ab3/6b@0.72 Bb2,D3,F3/6b@0.72 "
            + rest(72)
            + ("Eb3,G3,Bb3/3b@0.68 Db3,F3,Ab3/3b@0.66 C3,Eb3,G3/3b@0.68 Bb2,D3,F3/3b@0.66 " * 5)
            + rest(120)
            + A_FATSO_48
        ),
    },
    # 3. Tubebox Culture Vulture — Thermionic valve Rhodes singing Eb Mixolydian motif in A, B, sparse hushed D solo, B', A'
    {
        "name": "tubebox_vulture_motif",
        "patch": "tubebox-vulture",
        "gain": "-8.0dB",
        "score": (
            A_VULT_60
            + B_VULT_72
            + rest(60)
            + "C4/2b@0.46 r/4b G4/2b@0.48 r/4b Ab4/2b@0.46 r/4b F4/2b@0.44 r/4b "
            "C4/2b@0.46 r/4b Bb4/2b@0.48 r/4b G4/2b@0.44 r/4b Eb4/2b@0.40 r/4b "
            + B_VULT_72
            + A_VULT_48
        ),
    },
    # 4. Tubebox Distressor — EL8 harmonic-smash clavinet funk comps in B & exact B'
    {
        "name": "tubebox_distressor_clav",
        "patch": "tubebox-distressor",
        "gain": "-9.5dB",
        "score": rest(60) + B_DIST_72 + rest(108) + B_DIST_72 + rest(48),
    },
    # 5. Tubebox Overstayer — M-A-S discrete harmonic guitar riff in B & exact B'
    {
        "name": "tubebox_overstayer_guitar",
        "patch": "tubebox-overstayer",
        "gain": "-9.0dB",
        "score": rest(60) + B_OVER_72 + rest(108) + B_OVER_72 + rest(48),
    },
    # 6. Latinperc Bata — Yoruba two-headed cedar hourglass talking drum purely in C 6/8 scherzo
    {
        "name": "latinperc_bata_pulse",
        "patch": "latinperc-bata",
        "gain": "-11.0dB",
        "score": (
            rest(132)
            + ("Eb3/1b@0.78 Bb3/0.5b@0.72 G3/1b@0.74 Bb3/0.5b@0.76 Eb3/1.5b@0.78 G3/1.5b@0.74 " * 10)
            + rest(168)
        ),
    },
    # 7. Latinperc Claves — Cuban grenadilla rosewood 3-2 Son clave in B & exact B'
    {
        "name": "latinperc_claves_son",
        "patch": "latinperc-claves",
        "gain": "-9.5dB",
        "score": rest(60) + B_CLAV_72 + rest(108) + B_CLAV_72 + rest(48),
    },
    # 8. Latinperc Timbales — Afro-Cuban brass-shell timbales & cascara in B & exact B'
    {
        "name": "latinperc_timbales_salsa",
        "patch": "latinperc-timbales",
        "gain": "-8.5dB",
        "score": rest(60) + B_TIMB_72 + rest(108) + B_TIMB_72 + rest(48),
    },
    # 9. Latinperc Agogo — Brazilian/Yoruba forged-iron conical bells in B, C 6/8 & exact B'
    {
        "name": "latinperc_agogo_bells",
        "patch": "latinperc-agogo",
        "gain": "-9.5dB",
        "score": (
            rest(60)
            + B_AGOGO_72
            + ("Bb4/0.5b@0.84 Eb4/0.5b@0.78 Bb4/0.5b@0.84 G4/0.5b@0.80 Eb4/0.5b@0.80 Bb4/0.5b@0.84 " * 20)
            + rest(48)
            + B_AGOGO_72
            + rest(48)
        ),
    },
    # 10. Latinperc Pandeiro — Brazilian Samba frame drum + platinela jingles purely in C 6/8 scherzo
    {
        "name": "latinperc_pandeiro_samba",
        "patch": "latinperc-pandeiro",
        "gain": "-10.5dB",
        "score": (
            rest(132)
            + ("Eb3/0.5b@0.78 Bb3/0.5b@0.72 G3/0.5b@0.74 Eb4/0.5b@0.76 Bb3/0.5b@0.72 G3/0.5b@0.70 " * 20)
            + rest(168)
        ),
    },
    # 11. Inline Glitchbox Microcosm — 2020 Hologram dreamy slow stereo mosaic halo in A & A'
    {
        "name": "z103_glitchbox_microcosm",
        "patch": {
            "synth": {"layers": [{"type": "epiano", "epiano": {"kind": "rhodes"}}], "amp": "22ms 0 1 340ms"},
            "fx": [{"type": "glitchbox", "kind": "microcosm", "activity": 0.24, "size": 0.86, "tone": 0.68, "pitch": 0.72, "spread": 0.82, "mix": 0.40}],
        },
        "gain": "-10.5dB",
        "score": A_MICRO_60 + rest(252) + A_MICRO_48,
    },
    # 12. Inline Glitchbox Kaoss — 2006 Korg Kaoss Pad KP3 rhythmic resonant XY synth stabs in B & B'
    {
        "name": "z103_glitchbox_kaoss",
        "patch": {
            "synth": {"layers": [{"type": "analog", "analog": {"kind": "prophet5", "cutoff": 0.76, "res": 0.26, "drive": 0.28, "spread": 0.52}}], "amp": "5ms 0 1 180ms"},
            "fx": [{"type": "glitchbox", "kind": "kaoss", "activity": 0.70, "size": 0.44, "tone": 0.78, "pitch": 0.68, "spread": 0.76, "mix": 0.58}],
        },
        "gain": "-10.5dB",
        "score": rest(60) + B_KAOSS_72 + rest(108) + B_KAOSS_72 + rest(48),
    },
    # 13. Inline Glitchbox Count to 5 — Montreal Assembly octave+fifth bird-chirp guitar in B & B'
    {
        "name": "z103_glitchbox_countto5",
        "patch": {
            "synth": {"layers": [{"type": "guitar", "guitar": {"kind": "electric", "pickup": 0.54, "body": 0.46}}], "amp": "4ms 0 1 200ms"},
            "fx": [{"type": "glitchbox", "kind": "countto5", "activity": 0.68, "size": 0.50, "tone": 0.82, "pitch": 0.76, "spread": 0.80, "mix": 0.60}],
        },
        "gain": "-10.5dB",
        "score": rest(60) + B_CT5_72 + rest(108) + B_CT5_72 + rest(48),
    },
    # 14. Inline Glitchbox Tensor — 2018 Red Panda reverse tape micro-slicer purely in C 6/8 scherzo
    {
        "name": "z103_glitchbox_tensor",
        "patch": {
            "synth": {"layers": [{"type": "analog", "analog": {"kind": "juno", "cutoff": 0.74, "res": 0.24, "drive": 0.24, "spread": 0.56}}], "amp": "10ms 0 1 240ms"},
            "fx": [{"type": "glitchbox", "kind": "tensor", "activity": 0.62, "size": 0.60, "tone": 0.78, "pitch": 0.70, "spread": 0.80, "mix": 0.66}],
        },
        "gain": "-11.5dB",
        "score": (
            rest(132)
            + ("Eb5/1.5b@0.76 Db5/1.5b@0.72 C5/1.5b@0.74 Bb4/1.5b@0.72 Ab4/1.5b@0.72 G4/1.5b@0.70 F4/1.5b@0.70 Eb4/1.5b@0.72 " * 5)
            + rest(168)
        ),
    },
    # 15. Inline Glitchbox MOOD — 2019 Chase Bliss Drolo half/double-speed slip sparkle in C 6/8 scherzo
    {
        "name": "z103_glitchbox_mood",
        "patch": {
            "synth": {"layers": [{"type": "epiano", "epiano": {"kind": "rhodes"}}], "amp": "12ms 0 1 280ms"},
            "fx": [{"type": "glitchbox", "kind": "mood", "activity": 0.62, "size": 0.56, "tone": 0.76, "pitch": 0.74, "spread": 0.80, "mix": 0.62}],
        },
        "gain": "-11.5dB",
        "score": (
            rest(132)
            + ("Eb4/3b@0.74 Bb4/3b@0.70 Db5/3b@0.72 C5/3b@0.70 " * 5)
            + rest(168)
        ),
    },
    # 16. Pure quiet C-Dorian Ampex-351 tube-warmth midnight halo in D valley (smooth zero-tremulant contrast!)
    {
        "name": "tubebox_ampex351_valley",
        "patch": {
            "synth": {"layers": [{"type": "osc", "wave": "sine"}], "amp": "60ms 0 1 500ms"},
            "fx": [{"type": "tubebox", "kind": "ampex351", "drive": 0.48, "bias": 0.30, "tone": 0.42, "lowcut": 0.10, "spread": 0.56, "mix": 0.85}],
        },
        "gain": "-13.5dB",
        "score": rest(192) + "C2,G2/16b@0.56 Ab1,Eb2/16b@0.54 G1,D2/16b@0.52 " + rest(120),
    },
    # 16. Drumbox TR-808 — deep sub-kick & sparkling metallic hi-hat pocket in B & exact B'
    {
        "name": "drumbox_tr808_pocket",
        "patch": "drumbox-tr808",
        "gain": "-7.5dB",
        "score": rest(60) + B_808_72 + rest(108) + B_808_72 + rest(48),
    },
]

song = {
    "meta": {
        "title": "Afro-Cuban Percussion, Studio Tube Saturators & Holographic Micro-Loopers",
        "artist": "chirper-one",
    },
    "tempo": [
        {"at": "0b",   "bpm": 84,  "meter": "6/8"},
        {"at": "60b",  "bpm": 118, "meter": "4/4"},
        {"at": "132b", "bpm": 132, "meter": "6/8"},
        {"at": "192b", "bpm": 82,  "meter": "4/4"},
        {"at": "240b", "bpm": 118, "meter": "4/4"},
        {"at": "312b", "bpm": 84,  "meter": "6/8"},
    ],
    "tail": "2.8s",
    "master": {
        "fx": [
            {"type": "gain", "gain": "+2.4dB"},
            {"type": "limiter", "ceiling": "-1.2dB"},
        ]
    },
    "tracks": tracks,
}

OUT.write_text(json.dumps(song, indent=2) + "\n")
print(f"Wrote {OUT} ({len(tracks)} tracks, 360 beats)")
