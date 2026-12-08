#!/usr/bin/env python3
"""chirpers14-t6 v4 generator — B Phrygian Cathedral & Amplifier Noir (z104 pin 4b779233).

Showcases all 20 newly live z104 modes across a 6-movement 296-beat (7/4 + 4/4 + 5/8 + 12/8)
A-B-C-D-B'-A' rondo in B Phrygian Dominant (B-C-D#-E-F#-G-A):
- 10 new libguard-clean additive patches: pipeorgan-cavaille/silbermann/bombarde/voxhumana/bourdon,
  vibepedal-univibe/vb2/vibratone/rotovibe/warped;
- 5 inline eguitar (strat/lespaul/tele/es335/jaguar) + 5 inline bassamp (svt/b15/gk800/acoustic360/darkglass)
  rigs, plus a crisp drumbox-tr909 air/hat pocket in B/B'.
"""
import json, pathlib, sys


def rest(beats):
    out = []
    rem = float(beats)
    while rem >= 4.0 - 1e-9:
        out.append("r/4b")
        rem -= 4.0
    if rem > 1e-6:
        out.append(f"r/{rem:g}b")
    return " ".join(out) + (" " if out else "")


# Section beats (296 total):
# A  :   0.. 56 (56b @ 68 bpm, 7/4)
# B  :  56..120 (64b @ 98 bpm, 4/4)
# C  : 120..170 (50b @116 bpm, 5/8)
# D  : 170..202 (32b @ 62 bpm, 12/8 — hushed zero-tremulant cathedral valley)
# B' : 202..266 (64b @ 98 bpm, 4/4 — exact repeat of B)
# A' : 266..296 (30b @ 68 bpm, 7/4 — faithful reprise of A)

A_CAV_56 = (
    "B2,F#3,D#4/7b@0.72 C3,G3,E4/7b@0.70 B2,F#3,D#4/7b@0.72 A2,E3,C4/7b@0.68 "
    "B2,F#3,D#4/7b@0.74 G2,D3,B3/7b@0.70 F#2,C#3,A#3/7b@0.72 B2,F#3,D#4/7b@0.74 "
)
A_CAV_30 = "B2,F#3,D#4/7b@0.74 C3,G3,E4/7b@0.72 B2,F#3,D#4/8b@0.74 F#2,D#3,B3/8b@0.70 "

A_UNI_56 = (
    "B4/2b@0.82 C5/1b@0.78 D#5/2b@0.84 E5/2b@0.80 "
    "D#5/2b@0.80 C5/1b@0.76 B4/2b@0.82 A4/2b@0.76 "
    "G4/2b@0.78 F#4/1b@0.76 B4/2b@0.84 C5/2b@0.80 "
    "D#5/2b@0.84 E5/1b@0.80 D#5/2b@0.82 B4/2b@0.80 "
    "B4/2b@0.84 C5/1b@0.80 D#5/2b@0.86 F#5/2b@0.84 "
    "E5/2b@0.80 D#5/1b@0.78 C5/2b@0.80 B4/2b@0.78 "
    "A4/2b@0.78 G4/1b@0.76 F#4/2b@0.80 A4/2b@0.78 "
    "B4/3b@0.84 D#5/2b@0.82 B4/2b@0.80 "
)
A_UNI_30 = (
    "B4/2b@0.82 C5/1b@0.78 D#5/2b@0.84 E5/2b@0.80 "
    "D#5/2b@0.80 C5/1b@0.76 B4/2b@0.82 A4/2b@0.76 "
    "G4/2b@0.78 F#4/1b@0.76 B4/2b@0.84 C5/2b@0.80 "
    "D#5/2b@0.84 B4/3b@0.82 B4/4b@0.78 "
)

A_B15_56 = "B1/7b@0.82 C2/7b@0.80 B1/7b@0.82 A1/7b@0.78 B1/7b@0.84 G1/7b@0.80 F#1/7b@0.82 B1/7b@0.84 "
A_B15_30 = "B1/7b@0.84 C2/7b@0.82 B1/8b@0.84 B1/8b@0.80 "

# Section B (64 beats, exact repeat in B')
B_BOMB_64 = (
    "B3,D#4,F#4/4b@0.86 C4,E4,G4/4b@0.84 D#4,F#4,B4/4b@0.88 A3,C4,E4/4b@0.82 " * 4
)
B_VIBR_64 = (
    "B4/1b@0.86 C5/0.5b@0.80 D#5/1.5b@0.88 E5/1b@0.84 "
    "D#5/1b@0.84 C5/0.5b@0.78 B4/1.5b@0.86 A4/1b@0.80 " * 8
)
B_ROTO_64 = (
    "B3/0.5b@0.78 r/0.5b F#4/0.5b@0.80 G4/0.5b@0.78 B3/0.5b@0.80 D#4/0.5b@0.82 E4/0.5b@0.78 F#4/0.5b@0.80 " * 16
)
B_LP_64 = (
    "B2,F#3/1.5b@0.88 B2,F#3/0.5b@0.80 C3,G3/1b@0.86 D#3,A#3/1b@0.84 "
    "E3,B3/1.5b@0.86 D#3,A#3/0.5b@0.80 C3,G3/1b@0.84 B2,F#3/1b@0.86 " * 8
)
B_STRAT_64 = (
    "r/1b D#4,F#4,B4/0.5b@0.82 r/0.5b E4,G4,C5/0.5b@0.80 r/1.5b "
    "r/1b C4,E4,A4/0.5b@0.80 r/0.5b B3,D#4,F#4/0.5b@0.84 r/1.5b " * 8
)
B_TELE_64 = (
    "B4/0.5b@0.84 F#4/0.5b@0.78 G4/0.5b@0.82 A4/0.5b@0.80 B4/0.5b@0.86 C5/0.5b@0.82 D#5/0.5b@0.86 E5/0.5b@0.82 " * 16
)
B_SVT_64 = (
    "B1/1b@0.88 B1/0.5b@0.80 F#2/0.5b@0.84 C2/1b@0.86 G2/1b@0.84 "
    "B1/1b@0.88 A1/0.5b@0.82 G1/0.5b@0.82 F#1/1b@0.86 A1/1b@0.84 " * 8
)
B_DKG_64 = (
    "B1/0.5b@0.82 r/0.5b B2/0.5b@0.84 r/0.5b C2/0.5b@0.82 r/0.5b D#2/0.5b@0.84 r/0.5b " * 16
)
B_909_64 = (
    "C2,F#2/0.5b@0.86 F#2/0.5b@0.70 D2,F#2/0.5b@0.82 F#2/0.5b@0.74 "
    "C2,F#2/0.5b@0.84 C2,F#2/0.5b@0.76 D2,A#2/0.5b@0.86 F#2/0.5b@0.74 " * 16
)

# Section C (50 beats @ 116 bpm, 5/8 agile Baroque-Jaco scherzo)
C_SILB_50 = (
    "B3/1b@0.80 C4/0.5b@0.74 D#4/1b@0.82 E4/1b@0.78 F#4/1.5b@0.82 "
    "G4/1b@0.80 F#4/0.5b@0.74 E4/1b@0.78 D#4/1b@0.80 B3/1.5b@0.80 " * 5
)
C_JAG_50 = (
    "B4/0.5b@0.78 D#5/0.5b@0.76 F#5/0.5b@0.80 E5/0.5b@0.76 D#5/0.5b@0.78 "
    "C5/0.5b@0.76 B4/0.5b@0.78 A4/0.5b@0.74 G4/0.5b@0.76 F#4/0.5b@0.78 " * 10
)
C_WARP_50 = (
    "B3,D#4,F#4/2.5b@0.72 C4,E4,G4/2.5b@0.70 A3,C4,E4/2.5b@0.70 B3,D#4,F#4/2.5b@0.72 " * 5
)
C_GK_50 = (
    "B1/1b@0.82 F#2/0.5b@0.76 B2/1b@0.80 C2/1b@0.80 G2/1.5b@0.78 "
    "A1/1b@0.80 E2/0.5b@0.76 G1/1b@0.78 F#1/1b@0.80 A1/1.5b@0.78 " * 5
)
C_AC360_50 = (
    "F#2/1.5b@0.78 G2/1b@0.76 A2/1.5b@0.78 B2/1b@0.80 " * 10
)

song = {
    "meta": {
        "artist": "The Chirpers",
        "album": "Demo Tape",
        "title": "B Phrygian Cathedral & Amplifier Noir — Symphonic Pipe Organs, Optical Vibe Pedals, Electric Guitars & Bass Rigs",
        "track": 6,
        "year": 2026,
        "genre": "Cathedral Phrygian Progressive Noir",
    },
    "tempo": [
        {"at": "0b", "bpm": 68, "meter": "7/4"},
        {"at": "56b", "bpm": 98, "meter": "4/4"},
        {"at": "120b", "bpm": 116, "meter": "5/8"},
        {"at": "170b", "bpm": 62, "meter": "12/8"},
        {"at": "202b", "bpm": 98, "meter": "4/4"},
        {"at": "266b", "bpm": 68, "meter": "7/4"},
    ],
    "master": {
        "fx": [
            {"type": "gain", "gain": "+2.2dB"},
            {"type": "limiter", "ceiling": "-1.2dB"},
        ]
    },
    "tracks": [
        # 1. Pipeorgan Cavaille-Coll — 1862 Saint-Sulpice French symphonic swell chorus in A & A'
        {
            "name": "pipeorgan_cavaille_chorus",
            "patch": "pipeorgan-cavaille",
            "gain": "-9.5dB",
            "score": A_CAV_56 + rest(210) + A_CAV_30,
        },
        # 2. Pipeorgan Vox Humana — short-resonator vocal reed matching A's opening in both A & A'
        {
            "name": "pipeorgan_voxhumana_halo",
            "patch": "pipeorgan-voxhumana",
            "gain": "-11.0dB",
            "score": (
                "B3/7b@0.72 C4/7b@0.70 B3/7b@0.72 A3/7b@0.68 "
                "B3/7b@0.74 G3/7b@0.70 F#3/7b@0.72 B3/7b@0.74 "
                + rest(210)
                + "B3/7b@0.72 C4/7b@0.70 B3/8b@0.72 A3/8b@0.68 "
            ),
        },
        # 3. Vibepedal Uni-Vibe — 1969 Shin-Ei photocell heartbeat swirl singing B Phrygian motif in A & A'
        {
            "name": "vibepedal_univibe_motif",
            "patch": "vibepedal-univibe",
            "gain": "-8.0dB",
            "score": A_UNI_56 + rest(210) + A_UNI_30,
        },
        # 4. Inline Bassamp Ampeg B-15 Portaflex — Motown 1x15 velvet flip-top bass in A & A'
        {
            "name": "z104_bassamp_b15",
            "patch": {
                "synth": {"layers": [{"type": "ebass", "ebass": {"kind": "pbass"}}], "amp": "6ms 0 1 240ms"},
                "fx": [{"type": "bassamp", "kind": "b15", "drive": 0.42, "tone": 0.56, "punch": 0.52, "cab": 0.88, "spread": 0.54, "mix": 0.92}],
            },
            "gain": "-8.5dB",
            "score": A_B15_56 + rest(210) + A_B15_30,
        },
        # 5. Pipeorgan Bombarde — French En-Chamade 16'/8' cathedral brass fanfare in B & B'
        {
            "name": "pipeorgan_bombarde_brass",
            "patch": "pipeorgan-bombarde",
            "gain": "-11.0dB",
            "score": rest(56) + B_BOMB_64 + rest(82) + B_BOMB_64 + rest(30),
        },
        # 6. Vibepedal Vibratone — 1967 Fender spinning foam-baffle guitar lead in B & B'
        {
            "name": "vibepedal_vibratone_lead",
            "patch": "vibepedal-vibratone",
            "gain": "-9.0dB",
            "score": rest(56) + B_VIBR_64 + rest(82) + B_VIBR_64 + rest(30),
        },
        # 7. Vibepedal Rotovibe — 1988 Dunlop optical clavinet comp in B & B'
        {
            "name": "vibepedal_rotovibe_clav",
            "patch": "vibepedal-rotovibe",
            "gain": "-10.5dB",
            "score": rest(56) + B_ROTO_64 + rest(82) + B_ROTO_64 + rest(30),
        },
        # 8. Inline Eguitar Les Paul — 1959 PAF mahogany power-fifth riff in B & B'
        {
            "name": "z104_eguitar_lespaul",
            "patch": {
                "synth": {"layers": [{"type": "eguitar", "eguitar": {"kind": "lespaul", "pickup": 0.78, "mute": 0.14, "tone": 0.80, "pick": 0.74, "sustain": 0.78, "spread": 0.72}}], "amp": "3ms 0 1 200ms"},
            },
            "gain": "-9.0dB",
            "score": rest(56) + B_LP_64 + rest(82) + B_LP_64 + rest(30),
        },
        # 9. Inline Eguitar Stratocaster — 1954 Alnico V quack offbeat stabs in B & B'
        {
            "name": "z104_eguitar_strat",
            "patch": {
                "synth": {"layers": [{"type": "eguitar", "eguitar": {"kind": "strat", "pickup": 0.48, "mute": 0.22, "tone": 0.84, "pick": 0.68, "sustain": 0.62, "spread": 0.74}}], "amp": "3ms 0 1 180ms"},
            },
            "gain": "-10.0dB",
            "score": rest(56) + B_STRAT_64 + rest(82) + B_STRAT_64 + rest(30),
        },
        # 10. Inline Eguitar Telecaster — 1952 brass-saddle ashtray twang arp in B & B'
        {
            "name": "z104_eguitar_tele",
            "patch": {
                "synth": {"layers": [{"type": "eguitar", "eguitar": {"kind": "tele", "pickup": 0.90, "mute": 0.16, "tone": 0.86, "pick": 0.76, "sustain": 0.64, "spread": 0.70}}], "amp": "3ms 0 1 180ms"},
            },
            "gain": "-11.0dB",
            "score": rest(56) + B_TELE_64 + rest(82) + B_TELE_64 + rest(30),
        },
        # 11. Inline Bassamp Ampeg SVT — 1969 6x6550 + 8x10 stadium rock growl in B & B'
        {
            "name": "z104_bassamp_svt",
            "patch": {
                "synth": {"layers": [{"type": "ebass", "ebass": {"kind": "pbass"}}], "amp": "4ms 0 1 180ms"},
                "fx": [{"type": "bassamp", "kind": "svt", "drive": 0.64, "tone": 0.68, "punch": 0.66, "cab": 0.86, "spread": 0.60, "mix": 0.92}],
            },
            "gain": "-8.0dB",
            "score": rest(56) + B_SVT_64 + rest(82) + B_SVT_64 + rest(30),
        },
        # 12. Inline Bassamp Darkglass B7K — split-band clean sub + CMOS clank accent in B & B'
        {
            "name": "z104_bassamp_darkglass",
            "patch": {
                "synth": {"layers": [{"type": "ebass", "ebass": {"kind": "stingray"}}], "amp": "3ms 0 1 160ms"},
                "fx": [{"type": "bassamp", "kind": "darkglass", "drive": 0.72, "tone": 0.78, "punch": 0.64, "cab": 0.80, "spread": 0.62, "mix": 0.90}],
            },
            "gain": "-11.5dB",
            "score": rest(56) + B_DKG_64 + rest(82) + B_DKG_64 + rest(30),
        },
        # 13. Crisp TR-909 drum pocket in B & B' for upper-band air & album cohesion
        {
            "name": "drumbox_tr909_pocket",
            "patch": "drumbox-tr909",
            "gain": "-10.5dB",
            "score": rest(56) + B_909_64 + rest(82) + B_909_64 + rest(30),
        },
        # 14. Pipeorgan Silbermann — 1714 Baroque tracker Principal chorus purely in C 5/8 scherzo
        {
            "name": "pipeorgan_silbermann_scherzo",
            "patch": "pipeorgan-silbermann",
            "gain": "-11.0dB",
            "score": rest(120) + C_SILB_50 + rest(126),
        },
        # 15. Inline Eguitar Jaguar — 1962 24" short-scale bright claw shimmer purely in C 5/8 scherzo
        {
            "name": "z104_eguitar_jaguar",
            "patch": {
                "synth": {"layers": [{"type": "eguitar", "eguitar": {"kind": "jaguar", "pickup": 0.84, "mute": 0.12, "tone": 0.88, "pick": 0.72, "sustain": 0.66, "spread": 0.76}}], "amp": "3ms 0 1 180ms"},
            },
            "gain": "-11.5dB",
            "score": rest(120) + C_JAG_50 + rest(126),
        },
        # 16. Vibepedal Warped Vinyl — 2014 Chase Bliss Juno pad purely in C 5/8 scherzo
        {
            "name": "vibepedal_warped_pad",
            "patch": "vibepedal-warped",
            "gain": "-11.5dB",
            "score": rest(120) + C_WARP_50 + rest(126),
        },
        # 17. Inline Bassamp Gallien-Krueger 800RB — 1982 bi-amp 4x10 horn punch purely in C 5/8 scherzo
        {
            "name": "z104_bassamp_gk800",
            "patch": {
                "synth": {"layers": [{"type": "ebass", "ebass": {"kind": "rick4001"}}], "amp": "4ms 0 1 180ms"},
                "fx": [{"type": "bassamp", "kind": "gk800", "drive": 0.48, "tone": 0.76, "punch": 0.68, "cab": 0.84, "spread": 0.60, "mix": 0.90}],
            },
            "gain": "-10.5dB",
            "score": rest(120) + C_GK_50 + rest(126),
        },
        # 18. Inline Bassamp Acoustic 360/361 — 1968 Jaco Variamp midrange bark purely in C 5/8 scherzo
        {
            "name": "z104_bassamp_acoustic360",
            "patch": {
                "synth": {"layers": [{"type": "ebass", "ebass": {"kind": "walbass"}}], "amp": "6ms 0 1 220ms"},
                "fx": [{"type": "bassamp", "kind": "acoustic360", "drive": 0.50, "tone": 0.64, "punch": 0.78, "cab": 0.86, "spread": 0.62, "mix": 0.92}],
            },
            "gain": "-11.5dB",
            "score": rest(120) + C_AC360_50 + rest(126),
        },
        # 19. Pipeorgan Bourdon — hushed zero-tremulant Baroque wooden nave pedal in D valley (170..202b)
        {
            "name": "pipeorgan_bourdon_valley",
            "patch": "pipeorgan-bourdon",
            "gain": "-15.5dB",
            "score": rest(170) + "B1,F#2/16b@0.56 G1,D2/16b@0.52 " + rest(94),
        },
        # 20. Inline Eguitar ES-335 — 1958 semi-hollow dark jazz archtop sparse breathing notes in D valley
        {
            "name": "z104_eguitar_es335_valley",
            "patch": {
                "synth": {"layers": [{"type": "eguitar", "eguitar": {"kind": "es335", "pickup": 0.14, "mute": 0.0, "tone": 0.34, "pick": 0.28, "sustain": 0.84, "spread": 0.66}}], "amp": "12ms 0 1 320ms"},
            },
            "gain": "-12.5dB",
            "score": rest(170) + "B3/2b@0.54 r/6b D#4/2b@0.52 r/6b E4/2b@0.50 r/6b F#4/2b@0.48 r/6b " + rest(94),
        },
        # 21. Vibepedal Boss VB-2 — pure MN3007 analog BBD vibrato Rhodes sparse chime in D valley
        {
            "name": "vibepedal_vb2_valley",
            "patch": "vibepedal-vb2",
            "gain": "-14.5dB",
            "score": rest(170) + "r/4b F#4/2b@0.46 r/6b G4/2b@0.44 r/6b D#4/2b@0.44 r/6b B3/2b@0.42 r/2b " + rest(94),
        },
    ],
}

out_path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path("/tmp/lt/t6-v4/chirpers14-t6.yaml")
out_path.write_text(json.dumps(song, indent=2) + "\n")
print(f"Wrote {out_path} ({len(song['tracks'])} tracks, 296 beats)")
