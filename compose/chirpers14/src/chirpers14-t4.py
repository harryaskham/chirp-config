#!/usr/bin/env python3
"""Generate chirpers14-t4 v16: 'Eb-Mixolydian Pacific, Glass & Synth-Pedal Scherzo — Polynesian Aerophones, Singing Glass Harps & Analog Synth Pedals' (live z116 pin 68a98dc2).

Upgrades chirpers14-t4 from z115 to live z116 while preserving its signature Eb Mixolydian / C Dorian
6-movement 360-beat 6/8 + 4/4 (84/118/132/82/118/84 bpm) A-B-C-D-B'-A' rondo and showcasing all 15 z116 modes:
- polynesia-* x5 (putorino, koauau, noseflute, toere, pate)
- synthpedal-* x5 (microsynth, bluebox, bitcommander, syb3, datacorrupter)
- glassharp-* x5 (glassharp, verrophone, glassmarimba, icebell, pyrophone)
plus REDDI/Noble bass, Compex TR-909 pocket in B/B', MiniPops-7 6/8 in C, and hushed C-Dorian sine valley in D.
"""
import json, pathlib, sys

OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path("/tmp/lt/t4v16-probe/chirpers14-t4.yaml")


def rest(beats):
    out = []
    n = beats
    while n >= 4:
        out.append("r/4b")
        n -= 4
    if n > 0:
        out.append(f"r/{n}b")
    return " ".join(out) + (" " if out else "")


A_MOTIF_48 = (
    "Eb4/2b@0.82 F4/1b@0.78 G4/2b@0.84 Bb4/1b@0.86 C5/3b@0.86 Bb4/3b@0.82 "
    "Ab4/2b@0.80 G4/1b@0.78 F4/2b@0.78 Eb4/1b@0.76 G4/3b@0.80 F4/3b@0.76 "
    "Eb4/2b@0.80 G4/1b@0.80 Bb4/2b@0.84 Db5/1b@0.86 C5/3b@0.84 Bb4/3b@0.80 "
    "Ab4/2b@0.78 G4/2b@0.76 F4/2b@0.76 Eb4/6b@0.76 "
)
A_MOTIF_60 = A_MOTIF_48 + "Bb4/3b@0.80 Ab4/3b@0.76 G4/3b@0.76 F4/3b@0.74 "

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
B_PERC_72 = ("Eb3/0.5b@0.86 Bb3/0.5b@0.80 Eb4/0.5b@0.84 r/0.5b Bb3/0.5b@0.82 Eb4/0.5b@0.84 G3/1b@0.82 " * 9) + rest(36)
B_SYNC_72 = rest(36) + ("r/0.5b Bb4/0.5b@0.82 r/0.5b Eb4/0.5b@0.78 Bb4/0.5b@0.84 r/0.5b Eb4/0.5b@0.80 r/0.5b " * 9)
B_909_72 = "C2/0.5b@0.88 F#5/0.5b@0.82 D2/0.5b@0.84 F#5/0.5b@0.80 C2/0.5b@0.86 F#5/0.5b@0.82 D2/0.5b@0.86 A#5/0.5b@0.82 " * 18
B_OFF_72 = rest(36) + ("r/1b Eb3,G3,Bb3/1b@0.82 r/2b r/1b Db3,F3,Ab3/1b@0.80 r/2b " * 4 + "r/1b Bb2,D3,F3/1b@0.82 r/2b ")
B_HIGH_72 = ("r/0.5b Eb4/0.5b@0.80 Bb4/0.5b@0.82 G4/0.5b@0.78 r/2b " * 9) + rest(36)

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
    # 1. Dubpre Shaka Scoop P-Bass foundation in A2, B, B' & A2'
    {
        "name": "dubpre_shakascoop_bass",
        "patch": "dubpre-shakascoop",
        "gain": "-6.5dB",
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
    # 2. Librarycut Fuzzbass drone in A1, C 6/8 & serene Coda
    {
        "name": "librarycut_fuzzbass_drone",
        "patch": "librarycut-fuzzbass",
        "gain": "-8.5dB",
        "score": (
            "Eb1/6b@0.82 Bb1/6b@0.80 Db1/6b@0.80 Ab1/6b@0.80 C2/6b@0.80 "
            + rest(102)
            + ("Eb2/3b@0.80 Db2/3b@0.76 C2/3b@0.78 Bb1/3b@0.78 " * 5)
            + rest(144)
            + "Eb2/12b@0.62 Bb1/12b@0.54 "
        ),
    },
    # 3. Librarycut Noirstr — 1969 KPM spy-thriller muted strings pad in A2 & A2'
    {
        "name": "librarycut_noirstr_pad",
        "patch": "librarycut-noirstr",
        "gain": "-11.0dB",
        "score": (
            rest(30)
            + "Eb3,G3,Bb3/6b@0.74 Ab2,C3,Eb3/6b@0.72 Bb2,D3,F3/6b@0.72 Db3,F3,Ab3/6b@0.72 Bb2,D3,F3/6b@0.72 "
            + rest(252)
            + "Eb3,G3,Bb3/6b@0.74 Db3,F3,Ab3/6b@0.72 C3,Eb3,G3/6b@0.74 Bb2,D3,F3/6b@0.72 "
            + rest(24)
        ),
    },
    # 4. Librarycut Hauntedflute — 1971 De Wolfe folk-horror alto flute motif in A, hushed D solo, A2' & Coda
    {
        "name": "librarycut_hauntedflute_motif",
        "patch": "librarycut-hauntedflute",
        "gain": "-8.5dB",
        "score": (
            A_MOTIF_60
            + rest(132)
            + "C4/2b@0.26 r/4b G4/2b@0.28 r/4b Ab4/2b@0.26 r/4b F4/2b@0.24 r/4b "
            "C4/2b@0.26 r/4b Bb4/2b@0.28 r/4b G4/2b@0.24 r/4b Eb4/2b@0.22 r/4b "
            + rest(72)
            + "Eb4/2b@0.82 F4/1b@0.78 G4/2b@0.84 Bb4/1b@0.86 C5/3b@0.86 Bb4/3b@0.82 "
            "Ab4/2b@0.80 G4/1b@0.78 F4/2b@0.78 Eb4/1b@0.76 G4/3b@0.80 F4/3b@0.76 "
            "Eb4/2b@0.80 F4/1b@0.76 G4/2b@0.82 Bb4/1b@0.84 C5/3b@0.82 Bb4/3b@0.78 "
            "Ab4/2b@0.74 G4/1b@0.72 F4/2b@0.70 Eb4/1b@0.68 Eb4/6b@0.56 "
        ),
    },
    # 5. Britishfolk Concertina — Wheatstone English concertina duet in A1, A2' & Coda return
    {
        "name": "britishfolk_concertina_a",
        "patch": "britishfolk-concertina",
        "gain": "-9.5dB",
        "score": (
            "Eb4/2b@0.82 F4/1b@0.78 G4/2b@0.84 Bb4/1b@0.86 C5/3b@0.86 Bb4/3b@0.82 "
            "Ab4/2b@0.80 G4/1b@0.78 F4/2b@0.78 Eb4/1b@0.76 G4/3b@0.80 F4/3b@0.76 "
            "Eb4/6b@0.76 "
            + rest(282)
            + "Eb4/2b@0.80 G4/1b@0.80 Bb4/2b@0.84 Db5/1b@0.86 C5/3b@0.84 Bb4/3b@0.80 "
            "Ab4/2b@0.78 G4/2b@0.76 F4/2b@0.76 Eb4/6b@0.74 "
            + "Eb4/2b@0.80 F4/1b@0.76 G4/2b@0.82 Bb4/1b@0.84 C5/3b@0.82 Bb4/3b@0.78 "
            "Ab4/2b@0.74 G4/1b@0.72 F4/2b@0.70 Eb4/1b@0.68 Eb4/6b@0.56 "
        ),
    },
    # 6. Dubpre Tubepre — 1978 Black Ark tube dub console chords in A2, B, B' & A2'
    {
        "name": "dubpre_tubepre_chords",
        "patch": "dubpre-tubepre",
        "gain": "-10.5dB",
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
    # 7. Britishfolk Hammerdulcimer — English hammered dulcimer arps in A2 & A2'
    {
        "name": "britishfolk_hammerdulcimer_arp",
        "patch": "britishfolk-hammerdulcimer",
        "gain": "-9.5dB",
        "score": rest(30) + ("Eb3/1.5b@0.78 Bb3/1.5b@0.72 G3/1.5b@0.74 Bb3/1.5b@0.76 " * 5) + rest(252) + ("Eb3/1.5b@0.78 Bb3/1.5b@0.72 G3/1.5b@0.74 Bb3/1.5b@0.76 " * 4) + rest(24),
    },
    # 8. Librarycut Occultorgan + Talkdrum Caxixi in A1 & serene Coda
    {"name": "librarycut_occultorgan_acoda", "patch": "librarycut-occultorgan", "gain": "-11.0dB", "score": "Eb3,Bb3,G4/10b@0.56 Db3,Ab3,F4/10b@0.54 C3,G3,Eb4/10b@0.56 " + rest(306) + "Eb3,G3,Bb3/12b@0.48 Eb3,G3,Bb3/12b@0.38 "},
    {"name": "talkdrum_caxixi_a2", "patch": "talkdrum-caxixi", "gain": "-10.5dB", "score": rest(30) + ("Eb4/1.5b@0.72 Bb4/1.5b@0.68 G4/1.5b@0.70 Bb4/1.5b@0.68 " * 5) + rest(252) + ("Eb4/1.5b@0.72 Bb4/1.5b@0.68 G4/1.5b@0.70 Bb4/1.5b@0.68 " * 4) + rest(24)},
    # 9. Cratekit MPC3000 + Talkdrum Dundun + Sabar + Shekere pocket in B & exact B'
    {"name": "cratekit_mpc3000_b", "patch": "cratekit-mpc3000", "gain": "-5.5dB", "score": rest(60) + B_909_72 + rest(108) + B_909_72 + rest(48)},
    {"name": "talkdrum_dundun_b", "patch": "talkdrum-dundun", "gain": "-9.0dB", "score": rest(60) + B_909_72 + rest(108) + B_909_72 + rest(48)},
    {"name": "talkdrum_sabar_b", "patch": "talkdrum-sabar", "gain": "-9.0dB", "score": rest(60) + B_PERC_72 + rest(108) + B_PERC_72 + rest(48)},
    {"name": "talkdrum_shekere_b", "patch": "talkdrum-shekere", "gain": "-9.5dB", "score": rest(60) + B_SYNC_72 + rest(108) + B_SYNC_72 + rest(48)},
    # 10. Dubpre UKstepper + Britishfolk Melodeon in B & exact B'
    {"name": "dubpre_ukstepper_riff", "patch": "dubpre-ukstepper", "gain": "-10.5dB", "score": rest(60) + B_RIFF_72 + rest(108) + B_RIFF_72 + rest(48)},
    {"name": "britishfolk_melodeon_stab", "patch": "britishfolk-melodeon", "gain": "-11.0dB", "score": rest(60) + B_STAB_72 + rest(108) + B_STAB_72 + rest(48)},
    # 11. Dubpre Tubbyhp + Rotaryiso + Soundsys x5 (subdrop, dubchord, dubsiren, spacehorn, springslap) in B & exact B'
    {"name": "dubpre_tubbyhp_b", "patch": "dubpre-tubbyhp", "gain": "-11.5dB", "score": rest(60) + B_OFF_72 + rest(108) + B_OFF_72 + rest(48)},
    {"name": "dubpre_rotaryiso_b", "patch": "dubpre-rotaryiso", "gain": "-11.5dB", "score": rest(60) + B_HIGH_72 + rest(108) + B_HIGH_72 + rest(48)},
    {"name": "soundsys_dubchord_b", "patch": "soundsys-dubchord", "gain": "-10.5dB", "score": rest(60) + B_OFF_72 + rest(108) + B_OFF_72 + rest(48)},
    {"name": "soundsys_subdrop_b", "patch": "soundsys-subdrop", "gain": "-10.0dB", "score": rest(60) + ("Eb1/9b@0.82 " * 8) + rest(108) + ("Eb1/9b@0.82 " * 8) + rest(48)},
    {"name": "soundsys_dubsiren_b", "patch": "soundsys-dubsiren", "gain": "-13.0dB", "score": rest(60) + ("Eb5/2b@0.70 r/16b " * 4) + rest(108) + ("Eb5/2b@0.70 r/16b " * 4) + rest(48)},
    {"name": "soundsys_spacehorn_b", "patch": "soundsys-spacehorn", "gain": "-12.0dB", "score": rest(60) + ("r/4b Bb3/2b@0.74 r/12b " * 4) + rest(108) + ("r/4b Bb3/2b@0.74 r/12b " * 4) + rest(48)},
    {"name": "soundsys_springslap_b", "patch": "soundsys-springslap", "gain": "-11.5dB", "score": rest(60) + ("r/8b Eb3/1b@0.76 " * 8) + rest(108) + ("r/8b Eb3/1b@0.76 " * 8) + rest(48)},
    # 12. Britishfolk Dulcitone + Tinwhistle + Librarycut Crimevibes 6/8 scherzo purely in C
    {"name": "britishfolk_dulcitone_scherzo", "patch": "britishfolk-dulcitone", "gain": "-8.5dB", "score": rest(132) + C_MEL_60 + rest(168)},
    {"name": "librarycut_crimevibes_scherzo", "patch": "librarycut-crimevibes", "gain": "-9.5dB", "score": rest(132) + C_ARP_60 + rest(168)},
    {"name": "britishfolk_tinwhistle_scherzo", "patch": "britishfolk-tinwhistle", "gain": "-10.5dB", "score": rest(132) + C_CHORD_60 + rest(168)},
    # 13. Talkdrum Tama 6/8 pulse purely in C
    {"name": "talkdrum_tama_6_8", "patch": "talkdrum-tama", "gain": "-8.5dB", "score": rest(132) + C_MP_60 + rest(168)},
    # 14. Hushed C-Dorian smooth zero-tremulant sine sanctuary valley purely in D (192..240b @ 82 bpm)
    {"name": "valley_cdorian_sine", "patch": {"synth": {"layers": ["sine"], "amp": "90ms 0 1 600ms"}}, "gain": "-18.0dB", "score": rest(192) + "C2,G2/24b@0.48 Bb1,F2/24b@0.44 " + rest(120)},
]

song = {
    "meta": {
        "artist": "The Chirpers",
        "album": "Demo Tape",
        "title": "Eb-Mixolydian Sound-System, British Folk & Library-Cut Scherzo — Sound Systems, British Folk, Library Cuts, Dub Preamps & Talking Drums",
        "track": 4,
        "year": 2026,
        "genre": "Eb-Mixolydian Sound-System Dub, British Folk, Library-Cut & Talking-Drum Rondo",
    },
    "tempo": [
        {"at": "0b", "bpm": 84, "meter": "6/8"},
        {"at": "60b", "bpm": 118, "meter": "4/4"},
        {"at": "132b", "bpm": 132, "meter": "6/8"},
        {"at": "192b", "bpm": 82, "meter": "4/4"},
        {"at": "240b", "bpm": 118, "meter": "4/4"},
        {"at": "312b", "bpm": 84, "meter": "6/8"},
    ],
    "tail": "3.0s",
    "master": {
        "fx": [
            {
                "type": "eq",
                "bands": [
                    {"kind": "lowshelf", "cutoff": "105Hz", "q": 0.707, "gain": "+5.5dB"},
                    {"kind": "highshelf", "cutoff": "5200Hz", "q": 0.707, "gain": "-6.5dB"},
                ],
            },
            {"type": "gain", "gain": "+0.4dB"},
            {"type": "limiter", "ceiling": "-1.2dB"},
        ]
    },
    "tracks": tracks,
}

OUT.write_text(json.dumps(song, indent=2) + "\n")
print(f"Wrote {OUT} ({len(tracks)} tracks, 360 beats)")
