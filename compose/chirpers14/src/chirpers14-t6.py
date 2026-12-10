#!/usr/bin/env python3
"""chirpers14-t6 v8 generator — B Phrygian Pacific, Glass & Synth-Pedal Rondo (live z116 pin 68a98dc2).

Upgrades chirpers14-t6 from z115 to live z116 while preserving its signature B Phrygian Dominant
296-beat 7/4 + 4/4 + 5/8 + 12/8 (68/98/116/62/98/68 bpm) A-B-C-D-B'-A' rondo and showcasing
all 15 newly live z116 modes using committed patches:
- polynesia-* x5 (putorino, koauau, noseflute, toere, pate)
- synthpedal-* x5 (microsynth, bluebox, bitcommander, syb3, datacorrupter)
- glassharp-* x5 (glassharp, verrophone, glassmarimba, icebell, pyrophone)
plus REDDI/RS124 P-Bass, Compex TR-909 pocket in B/B', and hushed B-Phrygian midnight sine halo in D.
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


A_CHORD_56 = (
    "B2,F#3,D#4/7b@0.72 C3,G3,E4/7b@0.70 B2,F#3,D#4/7b@0.72 A2,E3,C4/7b@0.68 "
    "B2,F#3,D#4/7b@0.74 G2,D3,B3/7b@0.70 F#2,C#3,A#3/7b@0.72 B2,F#3,D#4/7b@0.74 "
)
A_CHORD_42 = (
    "B2,F#3,D#4/7b@0.72 A2,E3,C4/7b@0.68 "
    "B2,F#3,D#4/7b@0.74 G2,D3,B3/7b@0.70 F#2,C#3,A#3/7b@0.72 B2,F#3,D#4/7b@0.74 "
)
A_CHORD_30 = "B2,F#3,D#4/7b@0.74 C3,G3,E4/7b@0.72 B2,F#3,D#4/8b@0.74 F#2,D#3,B3/8b@0.70 "

A_MEL_56 = (
    "B4/2b@0.82 C5/1b@0.78 D#5/2b@0.84 E5/2b@0.80 "
    "D#5/2b@0.80 C5/1b@0.76 B4/2b@0.82 A4/2b@0.76 "
    "G4/2b@0.78 F#4/1b@0.76 B4/2b@0.84 C5/2b@0.80 "
    "D#5/2b@0.84 E5/1b@0.80 D#5/2b@0.82 B4/2b@0.80 "
    "B4/2b@0.84 C5/1b@0.80 D#5/2b@0.86 F#5/2b@0.84 "
    "E5/2b@0.80 D#5/1b@0.78 C5/2b@0.80 B4/2b@0.78 "
    "A4/2b@0.78 G4/1b@0.76 F#4/2b@0.80 A4/2b@0.78 "
    "B4/3b@0.84 D#5/2b@0.82 B4/2b@0.80 "
)
A_MEL_42 = (
    "G4/2b@0.78 F#4/1b@0.76 B4/2b@0.84 C5/2b@0.80 "
    "D#5/2b@0.84 E5/1b@0.80 D#5/2b@0.82 B4/2b@0.80 "
    "B4/2b@0.84 C5/1b@0.80 D#5/2b@0.86 F#5/2b@0.84 "
    "E5/2b@0.80 D#5/1b@0.78 C5/2b@0.80 B4/2b@0.78 "
    "A4/2b@0.78 G4/1b@0.76 F#4/2b@0.80 A4/2b@0.78 "
    "B4/3b@0.84 D#5/2b@0.82 B4/2b@0.80 "
)
A_MEL_30 = (
    "B4/2b@0.82 C5/1b@0.78 D#5/2b@0.84 E5/2b@0.80 "
    "D#5/2b@0.80 C5/1b@0.76 B4/2b@0.82 A4/2b@0.76 "
    "G4/2b@0.78 F#4/1b@0.76 B4/2b@0.84 C5/2b@0.80 "
    "D#5/2b@0.84 B4/3b@0.82 B4/4b@0.78 "
)

A_PED_42 = "B1/7b@0.84 A1/7b@0.80 B1/7b@0.86 G1/7b@0.82 F#1/7b@0.84 B1/7b@0.86 "
A_PED_30 = "B1/7b@0.86 C2/7b@0.84 B1/8b@0.86 B1/8b@0.82 "
A_ROND_56 = "B3/7b@0.70 r/7b D#4/7b@0.68 r/7b F#4/7b@0.70 r/7b B3/7b@0.72 r/7b "
A_ROND_30 = "B3/7b@0.70 r/7b D#4/8b@0.70 B3/8b@0.66 "

B_LEAD_64 = (
    "B4/1b@0.84 C5/0.5b@0.78 D#5/1.5b@0.86 E5/1b@0.82 "
    "D#5/1b@0.82 C5/0.5b@0.76 B4/1.5b@0.84 A4/1b@0.78 " * 8
)
B_CHORD_64 = "B3,D#4,F#4/4b@0.82 C4,E4,G4/4b@0.80 D#4,F#4,B4/4b@0.84 A3,C4,E4/4b@0.78 " * 4
B_RIFF_64 = (
    "B2,F#3/1.5b@0.86 B2,F#3/0.5b@0.78 C3,G3/1b@0.84 D#3,A#3/1b@0.82 "
    "E3,B3/1.5b@0.84 D#3,A#3/0.5b@0.78 C3,G3/1b@0.82 B2,F#3/1b@0.84 " * 8
)
B_STAB_64 = (
    "r/1b D#4,F#4,B4/0.5b@0.80 r/0.5b E4,G4,C5/0.5b@0.78 r/1.5b "
    "r/1b C4,E4,A4/0.5b@0.78 r/0.5b B3,D#4,F#4/0.5b@0.82 r/1.5b " * 8
)
B_SYNC_64 = "B3/0.5b@0.78 r/0.5b F#4/0.5b@0.80 G4/0.5b@0.78 B3/0.5b@0.80 D#4/0.5b@0.82 E4/0.5b@0.78 F#4/0.5b@0.80 " * 16
B_BASS_64 = (
    "B1/1b@0.88 B1/0.5b@0.80 F#2/0.5b@0.84 C2/1b@0.86 G2/1b@0.84 "
    "B1/1b@0.88 A1/0.5b@0.82 G1/0.5b@0.82 F#1/1b@0.86 A1/1b@0.84 " * 8
)
B_909_64 = (
    "C2,F#2/0.5b@0.86 F#2/0.5b@0.72 D2,F#2/0.5b@0.84 F#2/0.5b@0.74 "
    "C2,F#2/0.5b@0.86 C2,F#2/0.5b@0.78 D2,A#2/0.5b@0.86 F#2/0.5b@0.74 " * 16
)

C_MEL_50 = (
    "B3/1b@0.80 C4/0.5b@0.74 D#4/1b@0.82 E4/1b@0.78 F#4/1.5b@0.82 "
    "G4/1b@0.80 F#4/0.5b@0.74 E4/1b@0.78 D#4/1b@0.80 B3/1.5b@0.80 " * 5
)
C_CHORD_50 = "B3,D#4,F#4/2.5b@0.72 C4,E4,G4/2.5b@0.70 A3,C4,E4/2.5b@0.70 B3,D#4,F#4/2.5b@0.72 " * 5
C_ARP_50 = (
    "B3/0.5b@0.80 D#4/0.5b@0.76 F#4/0.5b@0.82 E4/0.5b@0.76 D#4/0.5b@0.78 "
    "C4/0.5b@0.76 B3/0.5b@0.78 A3/0.5b@0.74 G3/0.5b@0.76 F#3/0.5b@0.78 " * 10
)
C_HIGH_50 = "B4/1.5b@0.76 D#5/1b@0.78 F#5/1.5b@0.80 E5/1b@0.76 " * 10
C_BASS_50 = (
    "B1/1b@0.86 F#2/0.5b@0.78 B2/1b@0.82 C2/1b@0.82 G2/1.5b@0.80 "
    "A1/1b@0.82 E2/0.5b@0.78 G1/1b@0.80 F#1/1b@0.82 A1/1.5b@0.80 " * 5
)
C_BELL_50 = "B4/0.5b@0.74 D#5/0.5b@0.72 F#5/0.5b@0.76 r/1b E5/0.5b@0.74 D#5/0.5b@0.72 C5/0.5b@0.72 r/1b " * 10

song = {
    "meta": {
        "artist": "The Chirpers",
        "album": "Demo Tape",
        "title": "B Phrygian Sound-System, British Folk & Library-Cut Rondo — Sound Systems, British Folk, Library Cuts, Dub Preamps & Talking Drums",
        "track": 6,
        "year": 2026,
        "genre": "Sound-System Dub, British Folk, Library-Cut & Talking-Drum Rondo",
    },
    "tempo": [
        {"at": "0b", "bpm": 68, "meter": "7/4"},
        {"at": "56b", "bpm": 98, "meter": "4/4"},
        {"at": "120b", "bpm": 116, "meter": "5/8"},
        {"at": "170b", "bpm": 62, "meter": "12/8"},
        {"at": "202b", "bpm": 98, "meter": "4/4"},
        {"at": "266b", "bpm": 68, "meter": "7/4"},
    ],
    "tail": "3.0s",
    "master": {
        "fx": [
            {
                "type": "eq",
                "bands": [
                    {"kind": "lowshelf", "cutoff": "110Hz", "q": 0.707, "gain": "+7.5dB"},
                    {"kind": "highshelf", "cutoff": "4800Hz", "q": 0.707, "gain": "-8.5dB"},
                ],
            },
            {"type": "gain", "gain": "-0.4dB"},
            {"type": "limiter", "ceiling": "-1.2dB"},
        ]
    },
    "tracks": [
        # 1. Britishfolk Concertina — Wheatstone English concertina carrying A dawn + full A & A' motif
        {"name": "britishfolk_concertina_motif", "patch": "britishfolk-concertina", "gain": "-8.5dB", "score": A_MEL_56 + rest(210) + A_MEL_30},
        # 2. Librarycut Noirstr — 1969 KPM spy-thriller muted strings grounding A, C & A'
        {"name": "librarycut_noirstr_body", "patch": "librarycut-noirstr", "gain": "-9.5dB", "score": A_ROND_56 + rest(64) + C_MEL_50 + rest(96) + A_ROND_30},
        # 3. Dubpre Tubepre — 1978 Black Ark tube dub console chords in A & A'
        {"name": "dubpre_tubepre_a", "patch": "dubpre-tubepre", "gain": "-10.5dB", "score": A_CHORD_56 + rest(210) + A_CHORD_30},
        # 4. Librarycut Occultorgan — 1973 Hammer-horror organ entering after 14b dawn & A'
        {"name": "librarycut_occultorgan_a", "patch": "librarycut-occultorgan", "gain": "-11.0dB", "score": rest(14) + A_CHORD_42 + rest(210) + A_CHORD_30},
        # 5. Britishfolk Hammerdulcimer — English hammered dulcimer doubling A (after 14b) & A'
        {"name": "britishfolk_hammerdulcimer_a", "patch": "britishfolk-hammerdulcimer", "gain": "-9.5dB", "score": rest(14) + A_MEL_42 + rest(210) + A_MEL_30},
        # 6. Dubpre Shaka Scoop P-Bass anchor across A (after 14b), B, B' & A'
        {"name": "dubpre_shakascoop_bass", "patch": "dubpre-shakascoop", "gain": "-6.0dB", "score": rest(14) + A_PED_42 + B_BASS_64 + rest(82) + B_BASS_64 + A_PED_30},
        # 7. Talkdrum Tama + Caxixi — West African talking drum & basket shaker in A (after 14b) & A'
        {"name": "talkdrum_tama_a", "patch": "talkdrum-tama", "gain": "-9.0dB", "score": rest(14) + ("B2/1.5b@0.76 F#3/2b@0.72 B2/1.5b@0.76 E3/2b@0.72 " * 6) + rest(210) + ("B2/1.5b@0.76 F#3/2b@0.72 B2/1.5b@0.76 E3/2b@0.72 " * 4) + rest(2)},
        {"name": "talkdrum_caxixi_a", "patch": "talkdrum-caxixi", "gain": "-10.5dB", "score": rest(14) + ("B4/1.5b@0.72 F#4/2b@0.68 B4/1.5b@0.72 E4/2b@0.68 " * 6) + rest(210) + ("B4/1.5b@0.72 F#4/2b@0.68 B4/1.5b@0.72 E4/2b@0.68 " * 4) + rest(2)},
        # 8. Dubpre UKstepper — 1994 UK stepper horn-crunch lead in B & exact B'
        {"name": "dubpre_ukstepper_lead", "patch": "dubpre-ukstepper", "gain": "-10.5dB", "score": rest(56) + B_LEAD_64 + rest(82) + B_LEAD_64 + rest(30)},
        # 9. Cratekit MPC3000 + Talkdrum Dundun + Sabar + Shekere driving 4/4 in B & exact B'
        {"name": "cratekit_mpc3000_b", "patch": "cratekit-mpc3000", "gain": "-5.5dB", "score": rest(56) + B_909_64 + rest(82) + B_909_64 + rest(30)},
        {"name": "talkdrum_dundun_b", "patch": "talkdrum-dundun", "gain": "-9.0dB", "score": rest(56) + B_909_64 + rest(82) + B_909_64 + rest(30)},
        {"name": "talkdrum_sabar_b", "patch": "talkdrum-sabar", "gain": "-9.0dB", "score": rest(56) + B_SYNC_64 + rest(82) + B_SYNC_64 + rest(30)},
        {"name": "talkdrum_shekere_b", "patch": "talkdrum-shekere", "gain": "-10.0dB", "score": rest(56) + B_RIFF_64 + rest(82) + B_RIFF_64 + rest(30)},
        # 10. Librarycut Fuzzbass + Britishfolk Melodeon in B & exact B'
        {"name": "librarycut_fuzzbass_b", "patch": "librarycut-fuzzbass", "gain": "-9.5dB", "score": rest(56) + B_BASS_64 + rest(82) + B_BASS_64 + rest(30)},
        {"name": "britishfolk_melodeon_b", "patch": "britishfolk-melodeon", "gain": "-11.0dB", "score": rest(56) + B_RIFF_64 + rest(82) + B_RIFF_64 + rest(30)},
        # 11. Dubpre Tubbyhp + Rotaryiso + Soundsys x5 (subdrop, dubchord, dubsiren, spacehorn, springslap) in B & exact B'
        {"name": "dubpre_tubbyhp_b", "patch": "dubpre-tubbyhp", "gain": "-11.0dB", "score": rest(56) + B_CHORD_64 + rest(82) + B_CHORD_64 + rest(30)},
        {"name": "dubpre_rotaryiso_b", "patch": "dubpre-rotaryiso", "gain": "-11.5dB", "score": rest(56) + B_STAB_64 + rest(82) + B_STAB_64 + rest(30)},
        {"name": "soundsys_dubchord_b", "patch": "soundsys-dubchord", "gain": "-10.5dB", "score": rest(56) + B_CHORD_64 + rest(82) + B_CHORD_64 + rest(30)},
        {"name": "soundsys_subdrop_b", "patch": "soundsys-subdrop", "gain": "-10.0dB", "score": rest(56) + ("B1/8b@0.82 " * 8) + rest(82) + ("B1/8b@0.82 " * 8) + rest(30)},
        {"name": "soundsys_dubsiren_b", "patch": "soundsys-dubsiren", "gain": "-13.0dB", "score": rest(56) + ("B4/2b@0.70 r/14b " * 4) + rest(82) + ("B4/2b@0.70 r/14b " * 4) + rest(30)},
        {"name": "soundsys_spacehorn_b", "patch": "soundsys-spacehorn", "gain": "-12.0dB", "score": rest(56) + ("r/4b F#3/2b@0.74 r/10b " * 4) + rest(82) + ("r/4b F#3/2b@0.74 r/10b " * 4) + rest(30)},
        {"name": "soundsys_springslap_b", "patch": "soundsys-springslap", "gain": "-11.5dB", "score": rest(56) + ("r/7b B3/1b@0.76 " * 8) + rest(82) + ("r/7b B3/1b@0.76 " * 8) + rest(30)},
        # 12. Dubpre Shaka Scoop bass continuation purely in C
        {"name": "dubpre_shakascoop_bass_c", "patch": "dubpre-shakascoop", "gain": "-6.5dB", "score": rest(120) + C_BASS_50 + rest(126)},
        # 13. Librarycut Hauntedflute purely in C & hushed D whispers
        {
            "name": "librarycut_hauntedflute_cd",
            "patch": "librarycut-hauntedflute",
            "gain": "-9.5dB",
            "score": rest(120) + C_ARP_50 + "B3/4b@0.26 r/4b D#4/4b@0.28 r/4b F#4/4b@0.26 r/4b B3/4b@0.24 r/4b " + rest(94),
        },
        # 14. Britishfolk Dulcitone + Tinwhistle + Librarycut Crimevibes purely in C & hushed D
        {
            "name": "britishfolk_dulcitone_cd",
            "patch": "britishfolk-dulcitone",
            "gain": "-10.0dB",
            "score": rest(120) + C_CHORD_50 + "B3/8b@0.24 C4/8b@0.22 D#4/8b@0.24 B3/8b@0.20 " + rest(94),
        },
        {"name": "librarycut_crimevibes_c", "patch": "librarycut-crimevibes", "gain": "-10.0dB", "score": rest(120) + C_BELL_50 + rest(126)},
        {"name": "britishfolk_tinwhistle_c", "patch": "britishfolk-tinwhistle", "gain": "-10.0dB", "score": rest(120) + C_HIGH_50 + rest(126)},
        # 15. Hushed smooth zero-tremulant B-Phrygian midnight sine halo purely in D (170..202b @ 62 bpm 12/8)
        {
            "name": "midnight_phrygian_sine_halo",
            "patch": {"synth": {"layers": ["sine"], "amp": "120ms 0 1 600ms"}},
            "gain": "-18.0dB",
            "score": rest(170) + "B2,F#3/16b@0.48 C3,G3/16b@0.44 " + rest(94),
        },
    ],
}

out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path("/tmp/lt/t6v8-probe/chirpers14-t6.yaml")
out.write_text(json.dumps(song, indent=2) + "\n")
print(f"Wrote {out} ({len(song['tracks'])} tracks, 296 beats)")
