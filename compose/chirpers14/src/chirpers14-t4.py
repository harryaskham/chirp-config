#!/usr/bin/env python3
"""Generate chirpers14-t4 v14: 'Temple Reeds, Bowed Lyres, Analog Choruses, Clean Boosts & Lo-Fi Warble' (live z113 pin 6ae9031b).

Keeps chirpers14-t4's Eb Mixolydian / C Dorian 6-movement 360-beat 6/8 + 4/4 A-B-C-D-B'-A' rondo
while showcasing all 5 newly live z113 engines (all 25 modes):
- 15 new libguard-clean additive library patches:
  - chorusbox-* (x5: ce2, dc2, smallclone, polychorus, sch1)
  - templereed-* (x5: nadaswaram, launeddas, pungi, taepyeongso, suling)
  - boostbox-* (x5: lpb1, microamp, fa1, ge7, superhardon)
- 5 inline bowedlyre modes (talharpa, jouhikko, crwth, rebec, cretanlyra)
- 5 inline lofibox processors (shallowwater, genloss, warpedvinyl, deco, sp303)
- Plus TR-909 in B/B', MiniPops-7 6/8 in C, and a hushed C-Dorian sine sanctuary valley in D.
"""
import json, pathlib, sys

OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path("/tmp/lt/t4v14-probe/chirpers14-t4.yaml")


def rest(beats):
    out = []
    n = beats
    while n >= 4:
        out.append("r/4b")
        n -= 4
    if n > 0:
        out.append(f"r/{n}b")
    return " ".join(out) + (" " if out else "")


# 360 beats (~224 s) in Eb Mixolydian / C Dorian across clear A - B - C - D - B' - A' rondo:
# A  (  0.. 60b,  84 bpm 6/8): Aegean & Balinese Dawn (Suling, Cretan Lyra, Dimension C, Shallow Water)
# B  ( 60..132b, 118 bpm 4/4): Temple Fanfare & Nordic Bowed Drive (Nadaswaram, Taepyeongso, Talharpa, GE-7, SP-303; EXACT repeat in B')
# C  (132..192b, 132 bpm 6/8): Sardinian & Medieval 6/8 Scherzo (Launeddas, Pungi, Rebec, Crwth, Warped Vinyl, FA-1)
# D  (192..240b,  82 bpm 4/4): Hushed C-Dorian Midnight Sanctuary (Suling, Deco Rhodes, Sine Valley)
# B' (240..312b, 118 bpm 4/4): Exact 72-beat reprise of B
# A' (312..360b,  84 bpm 6/8): Faithful 48-beat prefix-reprise of A

A_BASS_48 = "Eb1/6b@0.82 Bb1/6b@0.80 Db1/6b@0.80 Ab1/6b@0.80 C2/6b@0.80 G1/6b@0.78 Ab1/6b@0.82 Bb1/6b@0.80 "
A_BASS_60 = A_BASS_48 + "Eb1/6b@0.82 Bb1/6b@0.80 "
A_PAD_48 = (
    "Eb3,G3,Bb3/6b@0.74 Db3,F3,Ab3/6b@0.72 C3,Eb3,G3/6b@0.74 Bb2,D3,F3/6b@0.72 "
    "Eb3,G3,Bb3/6b@0.74 Ab2,C3,Eb3/6b@0.72 Bb2,D3,F3/6b@0.72 Eb3,G3,Bb3/6b@0.74 "
)
A_MOTIF_48 = (
    "Eb4/2b@0.82 F4/1b@0.78 G4/2b@0.84 Bb4/1b@0.86 C5/3b@0.86 Bb4/3b@0.82 "
    "Ab4/2b@0.80 G4/1b@0.78 F4/2b@0.78 Eb4/1b@0.76 G4/3b@0.80 F4/3b@0.76 "
    "Eb4/2b@0.80 G4/1b@0.80 Bb4/2b@0.84 Db5/1b@0.86 C5/3b@0.84 Bb4/3b@0.80 "
    "Ab4/2b@0.78 G4/2b@0.76 F4/2b@0.76 Eb4/6b@0.76 "
)
A_MOTIF_60 = A_MOTIF_48 + "Bb4/3b@0.80 Ab4/3b@0.76 G4/3b@0.76 F4/3b@0.74 "
A_ARP_24 = "Eb3/1.5b@0.78 Bb3/1.5b@0.72 G3/1.5b@0.74 Bb3/1.5b@0.76 " * 4
A_ARP_48 = A_ARP_24 * 2
A_ARP_60 = A_ARP_48 + ("Eb3/1.5b@0.78 Bb3/1.5b@0.72 G3/1.5b@0.74 Bb3/1.5b@0.76 " * 2)
A_BELL_24 = "r/1.5b Bb4/1.5b@0.74 Eb5/1.5b@0.76 Db5/1.5b@0.72 " * 4
A_BELL_48 = A_BELL_24 * 2
A_BELL_60 = A_BELL_48 + ("r/1.5b Bb4/1.5b@0.74 Eb5/1.5b@0.76 Db5/1.5b@0.72 " * 2)
A_CHORD_48 = (
    "Eb4,Bb4/6b@0.68 Db4,Ab4/6b@0.66 C4,G4/6b@0.68 Bb3,F4/6b@0.66 "
    "Eb4,Bb4/6b@0.68 Ab3,Eb4/6b@0.66 Bb3,F4/6b@0.66 Eb4,Bb4/6b@0.68 "
)
A_CHORD_60 = A_CHORD_48 + "Db4,Ab4/6b@0.66 Bb3,F4/6b@0.66 "

# B section: 72 beats = B1 (36b) + B2 (36b) — EXACT repeat in B'
B_BASS_72 = (
    (
        "Eb1/1b@0.88 r/0.5b Eb1/0.5b@0.84 G1/1b@0.86 Ab1/1b@0.86 "
        "Bb1/1b@0.88 r/0.5b Ab1/0.5b@0.82 G1/1b@0.84 F1/1b@0.84 "
    ) * 4
    + "Eb1/1b@0.88 G1/1b@0.86 Bb1/1b@0.88 Db2/1b@0.86 "
    + (
        "C2/1b@0.88 r/0.5b C2/0.5b@0.84 Bb1/1b@0.86 Ab1/1b@0.86 "
        "G1/1b@0.88 r/0.5b F1/0.5b@0.82 Ab1/1b@0.84 Bb1/1b@0.86 "
    ) * 4
    + "Ab1/1b@0.86 Bb1/1b@0.88 Db2/1b@0.88 Eb2/1b@0.90 "
)
B_STAB_36 = (
    "Eb3,G3,Bb3/0.75b@0.84 r/0.25b Eb3,G3,Bb3/0.5b@0.78 r/0.5b Db3,F3,Ab3/1b@0.82 r/1b "
    "C3,Eb3,G3/0.75b@0.84 r/0.25b C3,Eb3,G3/0.5b@0.78 r/0.5b Bb2,D3,F3/1b@0.82 r/1b "
) * 4 + "Eb3,G3,Bb3/2b@0.84 Bb2,D3,F3/2b@0.84 "
B_STAB_72 = rest(36) + B_STAB_36
B_RIFF_72 = (
    (
        "Eb4/0.5b@0.86 F4/0.5b@0.82 G4/1b@0.88 Bb4/0.5b@0.88 C5/0.5b@0.84 Db5/1b@0.88 "
        "C5/0.5b@0.84 Bb4/0.5b@0.82 Ab4/1b@0.84 G4/1b@0.82 F4/1b@0.80 Eb4/1b@0.84 "
    ) * 4
    + "G4/1b@0.86 Bb4/1b@0.88 C5/1b@0.88 Db5/1b@0.90 "
    + (
        "Bb4/0.5b@0.88 C5/0.5b@0.84 Db5/1b@0.90 Eb5/0.5b@0.90 F5/0.5b@0.86 Eb5/1b@0.88 "
        "Db5/0.5b@0.86 C5/0.5b@0.84 Bb4/1b@0.86 Ab4/1b@0.84 G4/1b@0.82 Bb4/1b@0.86 "
    ) * 4
    + "C5/1b@0.88 Db5/1b@0.90 Eb5/2b@0.92 "
)
B_COMP_72 = "Eb3,Bb3/2b@0.80 r/2b Db3,Ab3/2b@0.78 r/2b " * 4 + "Eb3,Bb3/4b@0.82 " + "C3,G3/2b@0.80 r/2b Ab2,Eb3/2b@0.80 r/2b " * 4 + "Bb2,F3/4b@0.82 "
B_PERC_72 = (
    "Eb3/0.5b@0.86 Bb3/0.5b@0.80 Eb4/0.5b@0.84 r/0.5b Bb3/0.5b@0.82 Eb4/0.5b@0.84 G3/1b@0.82 " * 9
    + rest(36)
)
B_SYNC_72 = (
    rest(36)
    + "r/0.5b Bb4/0.5b@0.82 r/0.5b Eb4/0.5b@0.78 Bb4/0.5b@0.84 r/0.5b Eb4/0.5b@0.80 r/0.5b " * 9
)
B_909_72 = "C2/0.5b@0.88 F#5/0.5b@0.82 D2/0.5b@0.84 F#5/0.5b@0.80 C2/0.5b@0.86 F#5/0.5b@0.82 D2/0.5b@0.86 A#5/0.5b@0.82 " * 18
B_OFF_72 = rest(36) + ("r/1b Eb3,G3,Bb3/1b@0.82 r/2b r/1b Db3,F3,Ab3/1b@0.80 r/2b " * 4 + "r/1b Bb2,D3,F3/1b@0.82 r/2b ")
B_HIGH_72 = ("r/0.5b Eb4/0.5b@0.80 Bb4/0.5b@0.82 G4/0.5b@0.78 r/2b " * 9) + rest(36)

# C section: 60 beats @ 132 bpm 6/8
C_MEL_60 = (
    "Eb4/1.5b@0.82 G4/1.5b@0.80 Bb4/1.5b@0.84 C5/1.5b@0.82 "
    "Db5/1.5b@0.84 C5/1.5b@0.80 Bb4/1.5b@0.82 Ab4/1.5b@0.78 "
    "G4/1.5b@0.80 F4/1.5b@0.78 Eb4/1.5b@0.80 G4/1.5b@0.82 "
    "Bb4/1.5b@0.84 Ab4/1.5b@0.80 G4/1.5b@0.78 F4/1.5b@0.78 "
    "Eb4/3b@0.82 Bb4/3b@0.84 "
) * 2
C_CHORD_60 = ("Eb3,G3,Bb3/3b@0.74 Db3,F3,Ab3/3b@0.72 C3,Eb3,G3/3b@0.74 Bb2,D3,F3/3b@0.72 ") * 5
C_ARP_60 = ("Eb4/1b@0.80 G4/0.5b@0.74 Bb4/1b@0.82 C5/0.5b@0.76 Db5/1b@0.82 Bb4/0.5b@0.76 G4/1b@0.78 F4/0.5b@0.74 ") * 10
C_MP_60 = ("C2,F#2/1.5b@0.80 F#2/1.5b@0.72 D2/1.5b@0.76 F#2/1.5b@0.74 ") * 10

tracks = [
    # 1. Boostbox LPB-1 — 1968 EHX dark vintage booster thickening P-Bass in A2 (beat 30..60), B, B', A2' (312..336)
    {
        "name": "boostbox_lpb1_bass",
        "patch": "boostbox-lpb1",
        "gain": "-6.0dB",
        "score": (
            rest(30)
            + "Eb1/6b@0.82 Bb1/6b@0.80 Db1/6b@0.80 Ab1/6b@0.80 Bb1/6b@0.82 "
            + B_BASS_72
            + rest(108)
            + B_BASS_72
            + "Eb1/6b@0.82 Bb1/6b@0.80 Db1/6b@0.80 Bb1/6b@0.80 "
            + rest(24)
        ),
    },
    # 2. Inline Bowedlyre Talharpa — Nordic Viking horsehair-string drone pedal in A1, C 6/8 & serene Coda
    {
        "name": "z113_bowedlyre_talharpa",
        "patch": {"synth": {"layers": [{"type": "bowedlyre", "bowedlyre": {"kind": "talharpa", "bow": 0.64, "drone": 0.56, "ornament": 0.30, "wood": 0.68, "hall": 0.44, "spread": 0.72}}], "amp": "14ms 0 1 280ms"}},
        "gain": "-10.5dB",
        "score": (
            "Eb1/6b@0.82 Bb1/6b@0.80 Db1/6b@0.80 Ab1/6b@0.80 C2/6b@0.80 "
            + rest(102)
            + ("Eb2/3b@0.80 Db2/3b@0.76 C2/3b@0.78 Bb1/3b@0.78 " * 5)
            + rest(144)
            + "Eb2/12b@0.66 Bb1/12b@0.60 "
        ),
    },
    # 3. Boostbox Super Hard On — 5-MOhm MOSFET bright Prophet-5 pad in A2 & A2'
    {
        "name": "boostbox_superhardon_pad",
        "patch": "boostbox-superhardon",
        "gain": "-12.5dB",
        "score": (
            rest(30)
            + "Eb3,G3,Bb3/6b@0.74 Ab2,C3,Eb3/6b@0.72 Bb2,D3,F3/6b@0.72 Db3,F3,Ab3/6b@0.72 Bb2,D3,F3/6b@0.72 "
            + rest(252)
            + "Eb3,G3,Bb3/6b@0.74 Db3,F3,Ab3/6b@0.72 C3,Eb3,G3/6b@0.74 Bb2,D3,F3/6b@0.72 "
            + rest(24)
        ),
    },
    # 4. Templereed Suling — Balinese end-blown bamboo flute singing motif in A, hushed D solo, A2' & Coda
    {
        "name": "templereed_suling_motif",
        "patch": "templereed-suling",
        "gain": "-9.0dB",
        "score": (
            A_MOTIF_60
            + rest(132)
            + "C4/2b@0.42 r/4b G4/2b@0.44 r/4b Ab4/2b@0.42 r/4b F4/2b@0.40 r/4b "
            "C4/2b@0.42 r/4b Bb4/2b@0.44 r/4b G4/2b@0.40 r/4b Eb4/2b@0.38 r/4b "
            + rest(72)
            + "Eb4/2b@0.82 F4/1b@0.78 G4/2b@0.84 Bb4/1b@0.86 C5/3b@0.86 Bb4/3b@0.82 "
            "Ab4/2b@0.80 G4/1b@0.78 F4/2b@0.78 Eb4/1b@0.76 G4/3b@0.80 F4/3b@0.76 "
            "Eb4/6b@0.62 r/6b Bb4/6b@0.56 Eb4/6b@0.52 "
        ),
    },
    # 5. Inline Bowedlyre Cretanlyra — Aegean mulberry singing bowed lyre duet in A1 & A2'
    {
        "name": "z113_bowedlyre_cretanlyra",
        "patch": {"synth": {"layers": [{"type": "bowedlyre", "bowedlyre": {"kind": "cretanlyra", "bow": 0.62, "drone": 0.42, "ornament": 0.44, "wood": 0.66, "hall": 0.46, "spread": 0.74}}], "amp": "12ms 0 1 260ms"}},
        "gain": "-12.0dB",
        "score": (
            "Eb4/2b@0.82 F4/1b@0.78 G4/2b@0.84 Bb4/1b@0.86 C5/3b@0.86 Bb4/3b@0.82 "
            "Ab4/2b@0.80 G4/1b@0.78 F4/2b@0.78 Eb4/1b@0.76 G4/3b@0.80 F4/3b@0.76 "
            "Eb4/6b@0.76 "
            + rest(282)
            + "Eb4/2b@0.80 G4/1b@0.80 Bb4/2b@0.84 Db5/1b@0.86 C5/3b@0.84 Bb4/3b@0.80 "
            "Ab4/2b@0.78 G4/2b@0.76 F4/2b@0.76 Eb4/6b@0.74 "
            + rest(24)
        ),
    },
    # 6. Chorusbox DC-2 — 1985 Boss Dimension C spatial Rhodes chords in A2, B, B', A2'
    {
        "name": "chorusbox_dc2_rhodes",
        "patch": "chorusbox-dc2",
        "gain": "-9.5dB",
        "score": (
            rest(30)
            + "Eb4,Bb4/6b@0.68 Ab3,Eb4/6b@0.66 Bb3,F4/6b@0.66 Db4,Ab4/6b@0.66 Bb3,F4/6b@0.66 "
            + B_COMP_72
            + rest(108)
            + B_COMP_72
            + "Eb4,Bb4/6b@0.68 Db4,Ab4/6b@0.66 C4,G4/6b@0.68 Bb3,F4/6b@0.66 "
            + rest(24)
        ),
    },
    # 7. Chorusbox CE-2 — 1979 Boss warm MN3007 Strat arpeggios purely in A2 (beat 30..60)
    {
        "name": "chorusbox_ce2_strat",
        "patch": "chorusbox-ce2",
        "gain": "-10.0dB",
        "score": rest(30) + ("Eb3/1.5b@0.78 Bb3/1.5b@0.72 G3/1.5b@0.74 Bb3/1.5b@0.76 " * 5) + rest(300),
    },
    # 8. Chorusbox SCH-1 — 1984 Arion sparkling ES-335 halo in A2 & A2'
    {
        "name": "chorusbox_sch1_es335",
        "patch": "chorusbox-sch1",
        "gain": "-10.5dB",
        "score": (
            rest(30)
            + "Eb4,Bb4/6b@0.68 Ab3,Eb4/6b@0.66 Bb3,F4/6b@0.66 Db4,Ab4/6b@0.66 Bb3,F4/6b@0.66 "
            + rest(252)
            + "Eb4,Bb4/6b@0.68 Db4,Ab4/6b@0.66 C4,G4/6b@0.68 Bb3,F4/6b@0.66 "
            + rest(24)
        ),
    },
    # 9. Inline Lofibox Shallow Water — Fairfield K-Field random-walk LPG chime purely in A1 (beat 0..30)
    {
        "name": "z113_lofibox_shallowwater",
        "patch": {
            "synth": {"layers": [{"type": "epiano", "epiano": {"kind": "wurli"}}], "amp": "6ms 0 1 260ms"},
            "fx": [{"type": "lofibox", "kind": "shallowwater", "wobble": 0.54, "age": 0.48, "tone": 0.52, "noise": 0.03, "spread": 0.74, "mix": 0.90}],
        },
        "gain": "-11.0dB",
        "score": ("r/1.5b Bb4/1.5b@0.74 Eb5/1.5b@0.76 Db5/1.5b@0.72 " * 5) + rest(330),
    },
    # 10. Inline Lofibox Deco — Strymon 1/4-inch tape doubletracker in A1, hushed D & serene Coda
    {
        "name": "z113_lofibox_deco",
        "patch": {
            "synth": {"layers": [{"type": "epiano", "epiano": {"kind": "rhodes"}}], "amp": "12ms 0 1 320ms"},
            "fx": [{"type": "lofibox", "kind": "deco", "wobble": 0.36, "age": 0.44, "tone": 0.56, "noise": 0.02, "spread": 0.78, "mix": 0.88}],
        },
        "gain": "-11.5dB",
        "score": (
            "Eb3,Bb3,G4/10b@0.56 Db3,Ab3,F4/10b@0.54 C3,G3,Eb4/10b@0.56 "
            + rest(162)
            + "C3,G3,Eb4/24b@0.32 Bb2,F3,D4/24b@0.30 "
            + rest(96)
            + "Eb3,G3,Bb3/12b@0.52 Eb3,G3,Bb3/12b@0.42 "
        ),
    },
    # 11. Inline Lofibox SP-303 — Roland Dr. Sample Vinyl Sim pumping TR-909 drums in B & exact B'
    {
        "name": "z113_lofibox_sp303_drums",
        "patch": {
            "synth": {"layers": [{"type": "drumbox", "drumbox": {"kind": "tr909"}}], "amp": "1ms 0 1 140ms"},
            "fx": [{"type": "lofibox", "kind": "sp303", "wobble": 0.24, "age": 0.56, "tone": 0.58, "noise": 0.03, "spread": 0.60, "mix": 0.86}],
        },
        "gain": "-5.0dB",
        "score": rest(60) + B_909_72 + rest(108) + B_909_72 + rest(48),
    },
    # 12. Templereed Nadaswaram — South Indian Carnatic temple double-reed lead in B & exact B'
    {
        "name": "templereed_nadaswaram_riff",
        "patch": "templereed-nadaswaram",
        "gain": "-11.5dB",
        "score": rest(60) + B_RIFF_72 + rest(108) + B_RIFF_72 + rest(48),
    },
    # 13. Templereed Taepyeongso — Korean festival brass-flared horn stabs in B & exact B'
    {
        "name": "templereed_taepyeongso_stab",
        "patch": "templereed-taepyeongso",
        "gain": "-12.5dB",
        "score": rest(60) + B_STAB_72 + rest(108) + B_STAB_72 + rest(48),
    },
    # 14. Inline Bowedlyre Jouhikko — Finnish Karelian alder bowed lyre drive in B & exact B'
    {
        "name": "z113_bowedlyre_jouhikko",
        "patch": {"synth": {"layers": [{"type": "bowedlyre", "bowedlyre": {"kind": "jouhikko", "bow": 0.72, "drone": 0.52, "ornament": 0.34, "wood": 0.66, "hall": 0.36, "spread": 0.72}}], "amp": "8ms 0 1 200ms"}},
        "gain": "-11.5dB",
        "score": rest(60) + B_PERC_72 + rest(108) + B_PERC_72 + rest(48),
    },
    # 15. Boostbox GE-7 — 1981 Boss 7-band EQ Les Paul mid-punch in B & exact B'
    {
        "name": "boostbox_ge7_lespaul",
        "patch": "boostbox-ge7",
        "gain": "-10.5dB",
        "score": rest(60) + B_OFF_72 + rest(108) + B_OFF_72 + rest(48),
    },
    # 16. Boostbox Micro Amp — 1978 MXR crisp op-amp Clavinet syncopation in B & exact B'
    {
        "name": "boostbox_microamp_clav",
        "patch": "boostbox-microamp",
        "gain": "-10.5dB",
        "score": rest(60) + B_SYNC_72 + rest(108) + B_SYNC_72 + rest(48),
    },
    # 17. Chorusbox Small Clone — 1980 EHX watery Jaguar rhythm in B & exact B'
    {
        "name": "chorusbox_smallclone_jag",
        "patch": "chorusbox-smallclone",
        "gain": "-11.0dB",
        "score": rest(60) + B_HIGH_72 + rest(108) + B_HIGH_72 + rest(48),
    },
    # 18. Chorusbox PolyChorus — 1978 EHX swirling Juno pad in B & exact B'
    {
        "name": "chorusbox_polychorus_juno",
        "patch": "chorusbox-polychorus",
        "gain": "-11.5dB",
        "score": rest(60) + B_STAB_72 + rest(108) + B_STAB_72 + rest(48),
    },
    # 19. Inline Lofibox Gen Loss MKII — Chase Bliss degraded magnetic tape synth in B & exact B'
    {
        "name": "z113_lofibox_genloss",
        "patch": {
            "synth": {"layers": [{"type": "analog", "analog": {"kind": "juno"}}], "amp": "8ms 0 1 220ms"},
            "fx": [{"type": "lofibox", "kind": "genloss", "wobble": 0.56, "age": 0.62, "tone": 0.50, "noise": 0.03, "spread": 0.72, "mix": 0.90}],
        },
        "gain": "-12.0dB",
        "score": rest(60) + B_COMP_72 + rest(108) + B_COMP_72 + rest(48),
    },
    # 20. Templereed Launeddas — Sardinian triple-pipe cane clarinet purely in C 6/8 scherzo
    {
        "name": "templereed_launeddas_scherzo",
        "patch": "templereed-launeddas",
        "gain": "-9.0dB",
        "score": rest(132) + C_MEL_60 + rest(168),
    },
    # 21. Templereed Pungi — Rajasthani bottle-gourd double-pipe purely in C 6/8 scherzo
    {
        "name": "templereed_pungi_scherzo",
        "patch": "templereed-pungi",
        "gain": "-10.5dB",
        "score": rest(132) + C_CHORD_60 + rest(168),
    },
    # 22. Inline Bowedlyre Rebec — 13th-century medieval pear-shaped fiddle purely in C 6/8 scherzo
    {
        "name": "z113_bowedlyre_rebec",
        "patch": {"synth": {"layers": [{"type": "bowedlyre", "bowedlyre": {"kind": "rebec", "bow": 0.70, "drone": 0.36, "ornament": 0.42, "wood": 0.64, "hall": 0.42, "spread": 0.74}}], "amp": "10ms 0 1 220ms"}},
        "gain": "-9.5dB",
        "score": rest(132) + C_ARP_60 + rest(168),
    },
    # 23. Inline Bowedlyre Crwth — Medieval Welsh 6-string flat-bridge box lyre purely in C 6/8
    {
        "name": "z113_bowedlyre_crwth",
        "patch": {"synth": {"layers": [{"type": "bowedlyre", "bowedlyre": {"kind": "crwth", "bow": 0.64, "drone": 0.60, "ornament": 0.32, "wood": 0.68, "hall": 0.44, "spread": 0.74}}], "amp": "12ms 0 1 260ms"}},
        "gain": "-10.5dB",
        "score": rest(132) + C_CHORD_60 + rest(168),
    },
    # 24. Boostbox FA-1 — 1984 Boss JFET belt-clip preamp on Telecaster purely in C 6/8 scherzo
    {
        "name": "boostbox_fa1_tele",
        "patch": "boostbox-fa1",
        "gain": "-9.5dB",
        "score": rest(132) + C_ARP_60 + rest(168),
    },
    # 25. Inline Lofibox Warped Vinyl — Chase Bliss warped-record shimmer purely in C 6/8 scherzo
    {
        "name": "z113_lofibox_warpedvinyl",
        "patch": {
            "synth": {"layers": [{"type": "eguitar", "eguitar": {"kind": "strat", "pickup": 0.44, "mute": 0.06, "tone": 0.72, "pick": 0.56, "sustain": 0.74, "spread": 0.54}}], "amp": "4ms 0 1 240ms"},
            "fx": [{"type": "lofibox", "kind": "warpedvinyl", "wobble": 0.58, "age": 0.50, "tone": 0.54, "noise": 0.03, "spread": 0.76, "mix": 0.90}],
        },
        "gain": "-11.0dB",
        "score": rest(132) + C_MEL_60 + rest(168),
    },
    # 26. MiniPops-7 6/8 pulse purely in C
    {
        "name": "drumbox_minipops_6_8",
        "patch": {"synth": {"layers": [{"type": "drumbox", "drumbox": {"kind": "minipops"}}], "amp": "2ms 0 1 160ms"}},
        "gain": "-8.5dB",
        "score": rest(132) + C_MP_60 + rest(168),
    },
    # 27. Hushed C-Dorian smooth zero-tremulant sine sanctuary valley purely in D (192..240b @ 82 bpm)
    {
        "name": "valley_cdorian_sine",
        "patch": {"synth": {"layers": ["sine"], "amp": "90ms 0 1 600ms"}},
        "gain": "-15.5dB",
        "score": rest(192) + "C2,G2/24b@0.52 Bb1,F2/24b@0.48 " + rest(120),
    },
]

song = {
    "meta": {
        "artist": "The Chirpers",
        "album": "Demo Tape",
        "title": "Temple Reeds, Bowed Lyres, Analog Choruses, Clean Boosts & Lo-Fi Warble",
        "track": 4,
        "year": 2026,
        "genre": "Temple-Nordic Chorus & Lo-Fi Rondo",
    },
    "tempo": [
        {"at": "0b", "bpm": 84, "meter": "6/8"},
        {"at": "60b", "bpm": 118, "meter": "4/4"},
        {"at": "132b", "bpm": 132, "meter": "6/8"},
        {"at": "192b", "bpm": 82, "meter": "4/4"},
        {"at": "240b", "bpm": 118, "meter": "4/4"},
        {"at": "312b", "bpm": 84, "meter": "6/8"},
    ],
    "tail": "2.8s",
    "master": {
        "fx": [
            {
                "type": "eq",
                "bands": [
                    {"kind": "peak", "cutoff": "1400Hz", "q": 0.85, "gain": "+2.2dB"},
                    {"kind": "highshelf", "cutoff": "5500Hz", "q": 0.707, "gain": "-6.0dB"},
                ],
            },
            {"type": "gain", "gain": "+2.2dB"},
            {"type": "limiter", "ceiling": "-1.2dB"},
        ]
    },
    "tracks": tracks,
}

OUT.write_text(json.dumps(song, indent=2) + "\n")
print(f"Wrote {OUT} ({len(tracks)} tracks, 360 beats)")
