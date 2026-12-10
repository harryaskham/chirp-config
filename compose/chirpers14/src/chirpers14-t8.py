#!/usr/bin/env python3
"""Generate chirpers14-t8 v5: 'A Lydian-Dominant Nordic Crate, Heatbox & Freezer Fugue — Nordic Folk, Crate Kits, Heatboxes, Freezers & Bitcrushers' (live z117 pin 7f14fe03).

Upgrades chirpers14-t8 from z116 to live z117 while keeping its signature 347-beat (~188 s)
5/4 + 15/8 + 4/4 + 6/4 A-B-C-D-B'-A' rondo in A Lydian Dominant / C# Dorian / F#m9 / E Whole-Tone
and showcasing all 25 newly live z117 modes:
- 15 committed libguard-clean z117 library patches:
  - nordicfolk-* x5 (langeleik, kokle, hummel, seljefloyte, bukkehorn)
  - cratekit-* x5 (mpc3000, asr10, dustbreak, swampkit, jazzbrush)
  - heatbox-* x5 (sherman, mutator, analogheat, otoboum, frostwave)
- 5 inline freezebox sustainer pedals (ehxfreeze, superego, pluspedal, infinite, darkstar)
- 5 inline crushbox bitcrushers (biscuit, geiger, bitmap, ottobit, bugcrusher)
plus hushed E Whole-Tone sine sanctuary valley in D.
"""
import json, pathlib, sys

OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path("/tmp/lt/t8v5-probe/chirpers14-t8.yaml")


def rest(beats):
    out = []
    n = beats
    while n >= 4:
        out.append("r/4b")
        n -= 4
    if n > 0:
        out.append(f"r/{n}b")
    return " ".join(out) + (" " if out else "")


A_BASS_45 = (
    "A1/1b@0.82 C#2/1b@0.78 D#2/1b@0.80 E2/1b@0.82 G2/1b@0.80 "
    "F#1/1b@0.80 A1/1b@0.78 B1/1b@0.80 C#2/1b@0.82 E2/1b@0.78 "
    "G1/1b@0.82 B1/1b@0.78 D#2/1b@0.80 E2/1b@0.82 F#2/1b@0.78 "
) * 3

A_MOTIF_45 = (
    "A4/1.5b@0.84 C#5/1b@0.82 D#5/1.5b@0.86 E5/1b@0.84 "
    "G5/2b@0.86 F#5/1.5b@0.82 E5/1.5b@0.80 "
    "D#5/1.5b@0.82 C#5/1b@0.80 B4/1.5b@0.82 A4/1b@0.78 "
    "E4/2b@0.80 G4/1.5b@0.82 A4/1.5b@0.80 "
    "C#5/1.5b@0.84 D#5/1.5b@0.84 F#5/1.5b@0.86 E5/1b@0.82 "
    "G5/2b@0.86 E5/1.5b@0.82 D#5/1.5b@0.80 "
    "C#5/1.5b@0.82 B4/1b@0.80 A4/1.5b@0.82 G4/1b@0.78 "
    "A4/2b@0.82 C#5/1.5b@0.80 E5/1.5b@0.78 "
    "D#5/1.5b@0.82 B4/1.5b@0.80 A4/2b@0.78 "
)
A_MOTIF_60 = A_MOTIF_45 + (
    "E5/1.5b@0.82 D#5/1b@0.80 C#5/1.5b@0.82 B4/1b@0.78 "
    "G4/2b@0.80 B4/1.5b@0.82 C#5/1.5b@0.80 "
    "E5/2.5b@0.82 D#5/2.5b@0.78 "
)

A_CHORD_45 = "A3,C#4,E4,G4/5b@0.72 F#3,A3,C#4,E4/5b@0.70 G3,B3,D#4,F#4/5b@0.72 " * 3
A_CHORD_60 = A_CHORD_45 + "A3,C#4,E4,G4/5b@0.72 F#3,A3,C#4,E4/5b@0.70 E3,G3,B3,D#4/5b@0.70 "
A_COMP_45 = (
    "r/1.5b C#4,G4,D#5/1.5b@0.76 r/2b "
    "r/1b A3,E4,B4/2b@0.74 r/2b "
    "r/1.5b B3,F#4,D#5/1.5b@0.76 r/2b "
) * 3
A_KIT_45 = ("C2,F#2/0.5b@0.78 F#2/1b@0.70 D2/0.5b@0.76 F#2/0.5b@0.70 C2/1b@0.78 F#2/0.5b@0.70 D2,A#2/1b@0.74 " * 9)

B_KIT_75 = (
    "C2,F#2/0.5b@0.88 F#2/0.5b@0.76 D2,F#2/0.5b@0.86 F#2/0.5b@0.74 "
    "C2,F#2/0.5b@0.86 F#2/0.5b@0.78 D2,A#2/0.5b@0.86 F#2/0.5b@0.76 "
    "C2,F#2/0.5b@0.88 F#2/0.5b@0.76 D2,F#2/0.5b@0.84 F#2/0.5b@0.74 "
    "C2,F#2/0.5b@0.86 D2,F#2/0.5b@0.84 A#2/0.5b@0.80 "
) * 10
B_SWAMP_75 = (
    "C2/1b@0.88 r/1b C2/0.5b@0.84 D2/1b@0.84 r/0.5b "
    "C2/1b@0.86 F2/1b@0.82 C2/0.5b@0.82 D2/0.5b@0.84 G2/0.5b@0.82 "
) * 10
B_BASS_75 = (
    "C#1/1b@0.88 r/0.5b E1/0.5b@0.84 F#1/1b@0.86 G#1/1b@0.86 "
    "B1/1b@0.88 A#1/0.5b@0.84 G#1/0.5b@0.84 F#1/0.5b@0.84 E1/0.5b@0.84 B0/0.5b@0.86 "
) * 10
B_COMP_75 = (
    "C#3,E3,G#3,B3/0.75b@0.84 r/0.25b C#3,E3,G#3/0.5b@0.78 r/0.5b "
    "F#3,A#3,C#4/1b@0.82 r/1b "
    "B2,D#3,F#3,A3/0.75b@0.84 r/0.25b B2,D#3,F#3/0.5b@0.78 r/0.5b "
    "G#2,B2,D#3/0.75b@0.84 r/0.25b C#3,E3,G#3/0.5b@0.84 "
) * 10
B_SHIM_75 = ("r/1b C#4,G#4/1b@0.84 r/1b F#4,C#5/1b@0.82 r/1b B3,F#4/1b@0.84 G#4/0.5b@0.82 B4/0.5b@0.84 C#5/0.5b@0.86 " * 10)
B_RIFF1_75 = (
    "C#4/0.5b@0.86 E4/0.5b@0.82 F#4/0.5b@0.86 G#4/0.5b@0.88 "
    "B4/0.5b@0.88 A#4/0.5b@0.84 G#4/0.5b@0.86 F#4/0.5b@0.82 "
    "E4/0.5b@0.84 F#4/0.5b@0.84 G#4/0.5b@0.88 B4/0.5b@0.86 "
    "C#5/0.5b@0.90 B4/0.5b@0.86 G#4/0.5b@0.84 "
) * 10
B_RIFF2_75 = (
    "C#5/0.5b@0.82 B4/0.5b@0.78 G#4/0.5b@0.80 F#4/0.5b@0.78 "
    "E4/0.5b@0.80 G#4/0.5b@0.82 B4/0.5b@0.84 C#5/0.5b@0.86 "
    "E5/0.5b@0.86 D#5/0.5b@0.82 C#5/0.5b@0.84 B4/0.5b@0.80 "
    "G#4/0.5b@0.82 F#4/0.5b@0.80 E4/0.5b@0.82 "
) * 10

C_ARP_56 = (
    "F#3/0.5b@0.80 A3/0.5b@0.74 C#4/0.5b@0.78 G#4/0.5b@0.82 E4/0.5b@0.78 C#4/0.5b@0.74 A3/0.5b@0.74 G#3/0.5b@0.72 "
    "D3/0.5b@0.80 F#3/0.5b@0.74 A3/0.5b@0.78 E4/0.5b@0.80 C#4/0.5b@0.76 A3/0.5b@0.74 F#3/0.5b@0.74 E3/0.5b@0.72 "
) * 7
C_MEL_56 = (
    "C#5/1b@0.78 A4/0.5b@0.74 G#4/0.5b@0.74 F#4/1b@0.76 E4/1b@0.74 "
    "A4/1b@0.78 F#4/0.5b@0.74 E4/0.5b@0.74 D4/1b@0.76 C#4/1b@0.74 "
) * 7
C_DRONE_56 = ("F#2,C#3,A3/2b@0.76 E2,B2,G#3/2b@0.74 D2,A2,F#3/2b@0.76 C#2,G#2,E#3/2b@0.74 " * 7)
C_PAD_56 = ("F#3,A3,C#4,E4,G#4/4b@0.72 D3,F#3,A3,C#4,E4/4b@0.70 " * 7)
C_BASS_56 = ("F#1/2b@0.82 C#2/2b@0.78 D2/2b@0.80 C#2/2b@0.78 " * 7)

tracks = [
    # 1. Dubpre Shaka Scoop + Librarycut Fuzzbass anchoring A, B, C, B' & A'
    {
        "name": "dubpre_shakascoop_bass",
        "patch": "dubpre-shakascoop",
        "gain": "-6.5dB",
        "score": (
            rest(20)
            + (
                "F#1/1b@0.80 A1/1b@0.78 B1/1b@0.80 C#2/1b@0.82 E2/1b@0.78 "
                "G1/1b@0.82 B1/1b@0.78 D#2/1b@0.80 E2/1b@0.82 F#2/1b@0.78 "
                "A1/1b@0.82 C#2/1b@0.78 D#2/1b@0.80 E2/1b@0.82 G2/1b@0.80 "
            ) * 2
            + "F#1/1b@0.80 A1/1b@0.78 B1/1b@0.80 C#2/1b@0.82 E2/1b@0.78 "
            + "E1/2b@0.82 G1/1.5b@0.80 B1/1.5b@0.80 "
            + B_BASS_75 + C_BASS_56 + rest(36) + B_BASS_75 + A_BASS_45
        ),
    },
    # 2. Britishfolk Concertina — Wheatstone English chromatic concertina carrying A, C & A'
    {"name": "britishfolk_concertina_theme", "patch": "britishfolk-concertina", "gain": "-8.5dB", "score": A_MOTIF_60 + rest(75) + C_MEL_56 + rest(111) + A_MOTIF_45},
    # 3. Librarycut Hauntedflute — 1971 De Wolfe folk-horror alto flute in A, hushed D & A'
    {
        "name": "librarycut_hauntedflute_duet",
        "patch": "librarycut-hauntedflute",
        "gain": "-10.5dB",
        "score": (
            A_MOTIF_60
            + rest(131)
            + "E4/3b@0.26 r/3b F#4/3b@0.28 r/3b G#4/3b@0.26 r/3b A#4/3b@0.26 r/3b C5/3b@0.24 r/3b G#4/3b@0.22 r/3b "
            + rest(75) + A_MOTIF_45
        ),
    },
    # 4. Dubpre Tubepre — 1978 Black Ark tube dub console on Wurli entering after 20b prelude, C & A'
    {
        "name": "dubpre_tubepre_chords",
        "patch": "dubpre-tubepre",
        "gain": "-10.0dB",
        "score": (
            rest(20)
            + "F#3,A3,C#4,E4/5b@0.70 G3,B3,D#4,F#4/5b@0.72 A3,C#4,E4,G4/5b@0.72 F#3,A3,C#4,E4/5b@0.70 "
            + "G3,B3,D#4,F#4/5b@0.72 A3,C#4,E4,G4/5b@0.72 F#3,A3,C#4,E4/5b@0.70 E3,G3,B3,D#4/5b@0.70 "
            + rest(75) + C_PAD_56 + rest(111) + A_CHORD_45
        ),
    },
    # 5. Librarycut Noirstr — 1969 KPM spy-thriller muted strings entering after 20b prelude & A'
    {
        "name": "librarycut_noirstr_bed",
        "patch": "librarycut-noirstr",
        "gain": "-11.0dB",
        "score": (
            rest(20)
            + "F#3,A3,C#4,E4/5b@0.70 G3,B3,D#4,F#4/5b@0.72 A3,C#4,E4,G4/5b@0.72 F#3,A3,C#4,E4/5b@0.70 "
            + "G3,B3,D#4,F#4/5b@0.72 A3,C#4,E4,G4/5b@0.72 F#3,A3,C#4,E4/5b@0.70 E3,G3,B3,D#4/5b@0.70 "
            + rest(242) + A_CHORD_45
        ),
    },
    # 6. Britishfolk Hammerdulcimer — English trapezoidal hammered dulcimer entering after 20b prelude, C & A'
    {
        "name": "britishfolk_hammerdulcimer_comp",
        "patch": "britishfolk-hammerdulcimer",
        "gain": "-9.0dB",
        "score": (
            rest(20)
            + ("r/1b A3,E4,B4/2b@0.74 r/2b r/1.5b B3,F#4,D#5/1.5b@0.76 r/2b r/1.5b C#4,G4,D#5/1.5b@0.76 r/2b " * 2)
            + "r/1b A3,E4,B4/2b@0.74 r/2b r/1.5b G3,D#4,B4/2b@0.74 r/1.5b "
            + rest(75) + C_ARP_56 + rest(111) + A_COMP_45
        ),
    },
    # 7. Inline Talkdrum Tama + Caxixi West African talking drum & woven shaker in A (after 20b) & A'
    {
        "name": "z118_talkdrum_tama_a",
        "patch": {"synth": {"layers": [{"type": "talkdrum", "talkdrum": {"kind": "tama", "squeeze": 0.56, "strike": 0.68, "rattle": 0.54, "cavity": 0.68, "damp": 0.22, "spread": 0.68}}], "amp": "3ms 0 1 200ms"}},
        "gain": "-8.0dB",
        "score": rest(20) + ("A2/0.5b@0.78 E3/1b@0.72 D3/0.5b@0.76 A2/0.5b@0.70 C#3/1b@0.78 E3/0.5b@0.70 B2/1b@0.74 " * 8) + rest(242) + ("A2/0.5b@0.78 E3/1b@0.72 D3/0.5b@0.76 A2/0.5b@0.70 C#3/1b@0.78 E3/0.5b@0.70 B2/1b@0.74 " * 9),
    },
    {
        "name": "z118_talkdrum_caxixi_a",
        "patch": {"synth": {"layers": [{"type": "talkdrum", "talkdrum": {"kind": "caxixi", "squeeze": 0.42, "strike": 0.66, "rattle": 0.70, "cavity": 0.62, "damp": 0.20, "spread": 0.72}}], "amp": "2ms 0 1 160ms"}},
        "gain": "-10.5dB",
        "score": rest(20) + ("A4/0.5b@0.72 E4/1b@0.66 A4/0.5b@0.70 E4/0.5b@0.66 A4/1b@0.72 E4/0.5b@0.66 B4/1b@0.70 " * 8) + rest(242) + ("A4/0.5b@0.72 E4/1b@0.66 A4/0.5b@0.70 E4/0.5b@0.66 A4/1b@0.72 E4/0.5b@0.66 B4/1b@0.70 " * 9),
    },
    # 8. Soundsys Subdrop — UK 18-inch scoop-bin sub drop accents in A, B, B' & A'
    {
        "name": "soundsys_subdrop_weight",
        "patch": "soundsys-subdrop",
        "gain": "-10.0dB",
        "score": rest(20) + ("A1/5b@0.76 " * 8) + ("C#1/7.5b@0.82 " * 10) + rest(92) + ("C#1/7.5b@0.82 " * 10) + ("A1/5b@0.76 " * 9),
    },
    # 9. Cratekit MPC3000 + Inline Talkdrum Dundun & Sabar & Shekere driving 15/8 in B & exact B'
    {"name": "cratekit_mpc3000_b", "patch": "cratekit-mpc3000", "gain": "-6.0dB", "score": rest(60) + B_KIT_75 + rest(92) + B_KIT_75 + rest(45)},
    {
        "name": "z118_talkdrum_dundun_b",
        "patch": {"synth": {"layers": [{"type": "talkdrum", "talkdrum": {"kind": "dundun", "squeeze": 0.58, "strike": 0.72, "rattle": 0.64, "cavity": 0.72, "damp": 0.20, "spread": 0.68}}], "amp": "3ms 0 1 200ms"}},
        "gain": "-8.5dB",
        "score": rest(60) + B_SWAMP_75 + rest(92) + B_SWAMP_75 + rest(45),
    },
    {
        "name": "z118_talkdrum_sabar_shekere_b",
        "patch": {"synth": {"layers": [
            {"type": "talkdrum", "talkdrum": {"kind": "sabar", "squeeze": 0.48, "strike": 0.76, "rattle": 0.58, "cavity": 0.66, "damp": 0.18, "spread": 0.70}},
            {"type": "talkdrum", "talkdrum": {"kind": "shekere", "squeeze": 0.44, "strike": 0.66, "rattle": 0.72, "cavity": 0.64, "damp": 0.22, "spread": 0.74}},
        ], "amp": "2ms 0 1 170ms"}},
        "gain": "-9.5dB",
        "score": rest(60) + B_KIT_75 + rest(92) + B_KIT_75 + rest(45),
    },
    # 10. Librarycut Fuzzbass + Dubpre UKstepper driving B & exact B'
    {"name": "librarycut_fuzzbass_b", "patch": "librarycut-fuzzbass", "gain": "-9.5dB", "score": rest(60) + B_BASS_75 + rest(92) + B_BASS_75 + rest(45)},
    {"name": "dubpre_ukstepper_lead", "patch": "dubpre-ukstepper", "gain": "-10.5dB", "score": rest(60) + B_RIFF1_75 + rest(92) + B_RIFF1_75 + rest(45)},
    # 11. Soundsys Dubchord + Dubsiren + Spacehorn + Springslap in B & exact B'
    {"name": "soundsys_dubchord_b", "patch": "soundsys-dubchord", "gain": "-10.5dB", "score": rest(60) + B_COMP_75 + rest(92) + B_COMP_75 + rest(45)},
    {"name": "soundsys_dubsiren_b", "patch": "soundsys-dubsiren", "gain": "-13.0dB", "score": rest(60) + ("C#5/1.5b@0.72 r/6b " * 10) + rest(92) + ("C#5/1.5b@0.72 r/6b " * 10) + rest(45)},
    {"name": "soundsys_spacehorn_b", "patch": "soundsys-spacehorn", "gain": "-12.0dB", "score": rest(60) + ("r/3.5b G#3/2b@0.74 r/2b " * 10) + rest(92) + ("r/3.5b G#3/2b@0.74 r/2b " * 10) + rest(45)},
    {"name": "soundsys_springslap_b", "patch": "soundsys-springslap", "gain": "-11.5dB", "score": rest(60) + ("r/5.5b C#3/1b@0.78 r/1b " * 10) + rest(92) + ("r/5.5b C#3/1b@0.78 r/1b " * 10) + rest(45)},
    # 12. Dubpre Tubbyhp + Rotaryiso + Librarycut Occultorgan + Britishfolk Melodeon in B & exact B'
    {"name": "dubpre_tubbyhp_b", "patch": "dubpre-tubbyhp", "gain": "-11.0dB", "score": rest(60) + B_SHIM_75 + rest(92) + B_SHIM_75 + rest(45)},
    {"name": "dubpre_rotaryiso_b", "patch": "dubpre-rotaryiso", "gain": "-11.5dB", "score": rest(60) + B_COMP_75 + rest(92) + B_COMP_75 + rest(45)},
    {"name": "librarycut_occultorgan_b", "patch": "librarycut-occultorgan", "gain": "-11.5dB", "score": rest(60) + B_RIFF2_75 + rest(92) + B_RIFF2_75 + rest(45)},
    {"name": "britishfolk_melodeon_b", "patch": "britishfolk-melodeon", "gain": "-11.0dB", "score": rest(60) + B_SHIM_75 + rest(92) + B_SHIM_75 + rest(45)},
    # 13. Britishfolk Dulcitone + Tinwhistle + Librarycut Crimevibes purely in C & hushed D whispers
    {"name": "britishfolk_dulcitone_c", "patch": "britishfolk-dulcitone", "gain": "-9.0dB", "score": rest(135) + C_DRONE_56 + rest(156)},
    {"name": "librarycut_crimevibes_c", "patch": "librarycut-crimevibes", "gain": "-10.0dB", "score": rest(135) + C_ARP_56 + rest(156)},
    {
        "name": "britishfolk_tinwhistle_cd",
        "patch": "britishfolk-tinwhistle",
        "gain": "-11.0dB",
        "score": rest(135) + C_MEL_56 + "E4/6b@0.24 r/6b G#4/6b@0.22 r/6b C5/6b@0.22 r/6b " + rest(120),
    },
    # 14. Hushed E Whole-Tone smooth zero-tremulant sine sanctuary valley purely in D (191..227b @ 66 bpm 6/4)
    {"name": "valley_wholetone_sine", "patch": {"synth": {"layers": ["sine"], "amp": "90ms 0 1 600ms"}}, "gain": "-18.0dB", "score": rest(191) + "E2,B2/18b@0.48 D2,A#2/18b@0.44 " + rest(120)},
]

song = {
    "meta": {
        "artist": "The Chirpers",
        "album": "Demo Tape",
        "title": "A Lydian-Dominant Sound-System, British Folk & Library-Cut Fugue — Sound Systems, British Folk, Library Cuts, Dub Preamps & Talking Drums",
        "track": 8,
        "year": 2026,
        "genre": "Sound-System Dub, British Folk, Library-Cut & Talking-Drum 15/8 Rondo",
    },
    "tempo": [
        {"at": "0b", "bpm": 102, "meter": "5/4"},
        {"at": "60b", "bpm": 144, "meter": "15/8"},
        {"at": "135b", "bpm": 124, "meter": "4/4"},
        {"at": "191b", "bpm": 66, "meter": "6/4"},
        {"at": "227b", "bpm": 144, "meter": "15/8"},
        {"at": "302b", "bpm": 102, "meter": "5/4"},
    ],
    "tail": "3.0s",
    "master": {
        "fx": [
            {
                "type": "eq",
                "bands": [
                    {"kind": "lowshelf", "cutoff": "95Hz", "q": 0.707, "gain": "+4.5dB"},
                    {"kind": "highshelf", "cutoff": "5800Hz", "q": 0.707, "gain": "-5.5dB"},
                ],
            },
            {"type": "gain", "gain": "+2.6dB"},
            {"type": "limiter", "ceiling": "-1.2dB"},
        ]
    },
    "tracks": tracks,
}

OUT.write_text(json.dumps(song, indent=2) + "\n")
print(f"Wrote {OUT} ({len(tracks)} tracks, 347 beats)")
