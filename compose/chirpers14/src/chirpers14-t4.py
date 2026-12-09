#!/usr/bin/env python3
"""Generate chirpers14-t4 v12: 'Budapest Dulcimers, Studio Mastering EQs, Transient Shapers & Wah Pedals' (z106).

Keeps chirpers14-t4's Eb Mixolydian / C Dorian 6-movement 360-beat 6/8 + 4/4 A-B-C-D-B'-A' rondo arc
while showcasing all 4 newly live z106 engines (all 20 modes):
- 15 new libguard-clean additive patches:
  - mastereq-* (x5: maag, massive, baxandall, sonicmax, gml8200)
  - cimbalom-* (x5: cimbalom, yangqin, bandura, kantele, psaltery)
  - transbox-* (x5: spl, listenmic, nycomp, drawmer, envelope)
- 5 inline wahbox modes (crybaby, vox846, wh10, morley, qzone),
  plus a quiet zero-tremulant C-Dorian mastereq-baxandall sine valley in D.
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


# 360 beats (~226 s) in Eb Mixolydian / C Dorian across clear A - B - C - D - B' - A' rondo:
# A  (  0.. 60b,  84 bpm 6/8): Danube Dulcimer Dawn — Drawmer P-Bass, Massive Passive pad (from b24), Concert Cimbalom & Maag Rhodes motif, Bandura, Psaltery, Vox V846 halo
# B  ( 60..132b, 118 bpm 4/4): Transient Smash & Wah Funk — SPL TR-909, Listen-Mic TR-808, NY-Comp Timbales, SonicMax Clav, Envelope Tele, Crybaby & WH10 Wahs (EXACT 72b reprise in B')
# C  (132..192b, 132 bpm 6/8): Silk-Road & Nordic 6/8 Scherzo — Yangqin, Kantele, GML-8200 Martin D-28, Baxandall Juno, Morley & Q-Zone Wahs
# D  (192..240b,  82 bpm 4/4): Hushed C-Dorian Midnight Valley — smooth sine halo + sparse Concert Cimbalom & Maag Rhodes notes (deliberate quiet contrast)
# B' (240..312b, 118 bpm 4/4): Exact 72-beat reprise of B
# A' (312..360b,  84 bpm 6/8): Faithful 48-beat prefix-reprise of A

A_BASS_48 = "Eb1/6b@0.82 Bb1/6b@0.80 Db1/6b@0.80 Ab1/6b@0.80 C2/6b@0.80 G1/6b@0.78 Ab1/6b@0.82 Bb1/6b@0.80 "  # 48b
A_BASS_60 = A_BASS_48 + "Eb1/6b@0.82 Bb1/6b@0.80 "  # 60b
A_PAD_48 = (
    "Eb3,G3,Bb3/6b@0.74 Db3,F3,Ab3/6b@0.72 C3,Eb3,G3/6b@0.74 Bb2,D3,F3/6b@0.72 "
    "Eb3,G3,Bb3/6b@0.74 Ab2,C3,Eb3/6b@0.72 Bb2,D3,F3/6b@0.72 Eb3,G3,Bb3/6b@0.74 "
)  # 48b
A_MOTIF_48 = (
    "Eb4/2b@0.82 F4/1b@0.78 G4/2b@0.84 Bb4/1b@0.86 C5/3b@0.86 Bb4/3b@0.82 "
    "Ab4/2b@0.80 G4/1b@0.78 F4/2b@0.78 Eb4/1b@0.76 G4/3b@0.80 F4/3b@0.76 "
    "Eb4/2b@0.80 G4/1b@0.80 Bb4/2b@0.84 Db5/1b@0.86 C5/3b@0.84 Bb4/3b@0.80 "
    "Ab4/2b@0.78 G4/2b@0.76 F4/2b@0.76 Eb4/6b@0.76 "
)  # 48b
A_MOTIF_60 = A_MOTIF_48 + "Bb4/3b@0.80 Ab4/3b@0.76 G4/3b@0.76 F4/3b@0.74 "  # 60b
A_BANDURA_48 = "Eb3/1.5b@0.78 Bb3/1.5b@0.72 G3/1.5b@0.74 Bb3/1.5b@0.76 " * 8  # 48b
A_BANDURA_60 = A_BANDURA_48 + ("Eb3/1.5b@0.78 Bb3/1.5b@0.72 G3/1.5b@0.74 Bb3/1.5b@0.76 " * 2)  # 60b
A_PSALT_48 = "r/1.5b Bb4/1.5b@0.74 Eb5/1.5b@0.76 Db5/1.5b@0.72 " * 8  # 48b
A_PSALT_60 = A_PSALT_48 + ("r/1.5b Bb4/1.5b@0.74 Eb5/1.5b@0.76 Db5/1.5b@0.72 " * 2)  # 60b
A_VOX_48 = "Eb4,Bb4/12b@0.70 Db4,Ab4/12b@0.68 C4,G4/12b@0.70 Ab3,Eb4/12b@0.68 "  # 48b
A_VOX_60 = A_VOX_48 + "Bb3,F4/12b@0.66 "  # 60b

# B section: 72 beats (18 bars of 4/4 at 118 bpm)
B_BASS_72 = (
    "Eb1/1b@0.88 r/0.5b Eb1/0.5b@0.84 G1/1b@0.86 Ab1/1b@0.86 "
    "Bb1/1b@0.88 r/0.5b Ab1/0.5b@0.82 G1/1b@0.84 F1/1b@0.84 "
) * 9  # 72b
B_CLAV_72 = (
    "Eb3,G3,Bb3/0.75b@0.84 r/0.25b Eb3,G3,Bb3/0.5b@0.78 r/0.5b Db3,F3,Ab3/1b@0.82 r/1b "
    "C3,Eb3,G3/0.75b@0.84 r/0.25b C3,Eb3,G3/0.5b@0.78 r/0.5b Bb2,D3,F3/1b@0.82 r/1b "
) * 9  # 72b
B_TELE_72 = (
    "Eb4/0.5b@0.86 F4/0.5b@0.82 G4/1b@0.88 Bb4/0.5b@0.88 C5/0.5b@0.84 Db5/1b@0.88 "
    "C5/0.5b@0.84 Bb4/0.5b@0.82 Ab4/1b@0.84 G4/1b@0.82 F4/1b@0.80 Eb4/1b@0.84 "
) * 9  # 72b
B_RHODES_72 = "Eb3,Bb3/2b@0.80 r/2b Db3,Ab3/2b@0.78 r/2b " * 9  # 72b
B_TIMB_72 = (
    "Eb3/0.5b@0.86 Bb3/0.5b@0.80 Eb4/0.5b@0.84 r/0.5b Bb3/0.5b@0.82 Eb4/0.5b@0.84 G3/1b@0.82 "
    * 18
)  # 72b
B_YANG_72 = (
    "r/0.5b Bb4/0.5b@0.82 r/0.5b Eb4/0.5b@0.78 Bb4/0.5b@0.84 r/0.5b Eb4/0.5b@0.80 r/0.5b "
    * 18
)  # 72b
B_909_72 = "C2/0.5b@0.88 F#5/0.5b@0.82 D2/0.5b@0.84 F#5/0.5b@0.80 C2/0.5b@0.86 F#5/0.5b@0.82 D2/0.5b@0.86 A#5/0.5b@0.82 " * 18  # 72b
B_808_72 = "Eb1/1b@0.86 r/0.5b Eb1/0.5b@0.80 D2/1b@0.82 F#5/0.5b@0.78 F#5/0.5b@0.80 " * 18  # 72b
B_CRY_72 = "r/1b Eb3,G3,Bb3/1b@0.82 r/2b r/1b Db3,F3,Ab3/1b@0.80 r/2b " * 9  # 72b
B_WH10_72 = "r/0.5b Eb4/0.5b@0.80 Bb4/0.5b@0.82 G4/0.5b@0.78 r/2b " * 18  # 72b

tracks = [
    # 1. Transbox Drawmer — DS201 frequency-keyed P-Bass foundation in A, B, B', A'
    {
        "name": "transbox_drawmer_bass",
        "patch": "transbox-drawmer",
        "gain": "-6.5dB",
        "score": A_BASS_60 + B_BASS_72 + rest(108) + B_BASS_72 + A_BASS_48,
    },
    # 2. Mastereq Massive — Manley Massive Passive Prophet-5 chords entering mid-A (beat 24), C 6/8 & A'
    {
        "name": "mastereq_massive_chords",
        "patch": "mastereq-massive",
        "gain": "-10.5dB",
        "score": (
            rest(24)
            + "Eb3,G3,Bb3/6b@0.74 Ab2,C3,Eb3/6b@0.72 Bb2,D3,F3/6b@0.72 Eb3,G3,Bb3/6b@0.74 "
            + "Db3,F3,Ab3/6b@0.72 Bb2,D3,F3/6b@0.72 "
            + rest(72)
            + ("Eb3,G3,Bb3/3b@0.68 Db3,F3,Ab3/3b@0.66 C3,Eb3,G3/3b@0.68 Bb2,D3,F3/3b@0.66 " * 5)
            + rest(120)
            + A_PAD_48
        ),
    },
    # 3. Cimbalom Concert — 1874 Schunda Hungarian 125-string cimbalom lead motif in A, sparse hushed D solo, A'
    {
        "name": "cimbalom_concert_motif",
        "patch": "cimbalom-cimbalom",
        "gain": "-8.5dB",
        "score": (
            A_MOTIF_60
            + rest(132)
            + "C4/2b@0.44 r/4b G4/2b@0.46 r/4b Ab4/2b@0.44 r/4b F4/2b@0.42 r/4b "
            "C4/2b@0.44 r/4b Bb4/2b@0.46 r/4b G4/2b@0.42 r/4b Eb4/2b@0.38 r/4b "
            + rest(72)
            + A_MOTIF_48
        ),
    },
    # 4. Mastereq Maag — EQ4 40 kHz Air Band Rhodes in A (complement), B, B', A'
    {
        "name": "mastereq_maag_rhodes",
        "patch": "mastereq-maag",
        "gain": "-9.0dB",
        "score": (
            A_VOX_60
            + B_RHODES_72
            + rest(108)
            + B_RHODES_72
            + A_VOX_48
        ),
    },
    # 5. Mastereq SonicMax — BBE 482i phase-aligned clavinet funk comps in B & exact B'
    {
        "name": "mastereq_sonicmax_clav",
        "patch": "mastereq-sonicmax",
        "gain": "-9.5dB",
        "score": rest(60) + B_CLAV_72 + rest(108) + B_CLAV_72 + rest(48),
    },
    # 6. Transbox Envelope — dual-band transient-shaped Telecaster riff in B & exact B'
    {
        "name": "transbox_envelope_tele",
        "patch": "transbox-envelope",
        "gain": "-9.0dB",
        "score": rest(60) + B_TELE_72 + rest(108) + B_TELE_72 + rest(48),
    },
    # 7. Transbox SPL — Transient Designer 4 punchy TR-909 drums + sparkling air hats in B & exact B'
    {
        "name": "transbox_spl_tr909",
        "patch": "transbox-spl",
        "gain": "-6.0dB",
        "score": rest(60) + B_909_72 + rest(108) + B_909_72 + rest(48),
    },
    # 8. Transbox ListenMic — 1979 SSL 4000E Talkback drum smash TR-808 in B & exact B'
    {
        "name": "transbox_listenmic_tr808",
        "patch": "transbox-listenmic",
        "gain": "-7.5dB",
        "score": rest(60) + B_808_72 + rest(108) + B_808_72 + rest(48),
    },
    # 9. Transbox NYComp — New York parallel drum-buss timbales in B & exact B'
    {
        "name": "transbox_nycomp_timbales",
        "patch": "transbox-nycomp",
        "gain": "-9.0dB",
        "score": rest(60) + B_TIMB_72 + rest(108) + B_TIMB_72 + rest(48),
    },
    # 10. Cimbalom Bandura — Ukrainian 65-string concert bandura pulse in A & A'
    {
        "name": "cimbalom_bandura_harp",
        "patch": "cimbalom-bandura",
        "gain": "-10.5dB",
        "score": A_BANDURA_60 + rest(252) + A_BANDURA_48,
    },
    # 11. Cimbalom Psaltery — medieval spruce-box psaltery upper shimmer in A & A'
    {
        "name": "cimbalom_psaltery_bell",
        "patch": "cimbalom-psaltery",
        "gain": "-11.5dB",
        "score": A_PSALT_60 + rest(252) + A_PSALT_48,
    },
    # 12. Cimbalom Yangqin — Chinese curved-bamboo yangqin in B, C 6/8 scherzo & exact B'
    {
        "name": "cimbalom_yangqin_run",
        "patch": "cimbalom-yangqin",
        "gain": "-9.5dB",
        "score": (
            rest(60)
            + B_YANG_72
            + ("Bb4/0.5b@0.82 Eb4/0.5b@0.76 Bb4/0.5b@0.82 G4/0.5b@0.78 Eb4/0.5b@0.78 Bb4/0.5b@0.82 " * 20)
            + rest(48)
            + B_YANG_72
            + rest(48)
        ),
    },
    # 13. Cimbalom Kantele — Finnish birch concert kantele shimmering 6/8 cascade purely in C
    {
        "name": "cimbalom_kantele_scherzo",
        "patch": "cimbalom-kantele",
        "gain": "-10.0dB",
        "score": (
            rest(132)
            + ("Eb4/1b@0.78 G4/0.5b@0.72 Bb4/1b@0.76 Db5/0.5b@0.74 C5/1.5b@0.78 Bb4/1.5b@0.74 " * 10)
            + rest(168)
        ),
    },
    # 14. Mastereq GML 8200 — Class-A surgical mastering EQ on Martin D-28 purely in C 6/8
    {
        "name": "mastereq_gml8200_d28",
        "patch": "mastereq-gml8200",
        "gain": "-9.5dB",
        "score": (
            rest(132)
            + ("Eb3/0.5b@0.78 Bb3/0.5b@0.72 G3/0.5b@0.74 Eb4/0.5b@0.76 Bb3/0.5b@0.72 G3/0.5b@0.70 " * 20)
            + rest(168)
        ),
    },
    # 15. Mastereq Baxandall — Dangerous BAX shelving Juno arpeggio purely in C 6/8
    {
        "name": "mastereq_baxandall_juno",
        "patch": "mastereq-baxandall",
        "gain": "-11.0dB",
        "score": (
            rest(132)
            + ("Eb5/1.5b@0.74 Db5/1.5b@0.70 C5/1.5b@0.72 Bb4/1.5b@0.70 Ab4/1.5b@0.70 G4/1.5b@0.68 F4/1.5b@0.68 Eb4/1.5b@0.70 " * 5)
            + rest(168)
        ),
    },
    # 16. Inline Wahbox Vox V846 — 1967 Clyde McCoy Halo warm vocal Rhodes halo in A & A'
    {
        "name": "z106_wahbox_vox846",
        "lfo": {"wah": "sine rate=0.25Hz"},
        "patch": {
            "synth": {"layers": [{"type": "epiano", "epiano": {"kind": "rhodes"}}], "amp": "18ms 0 1 320ms"},
            "fx": [{"type": "wahbox", "kind": "vox846", "pedal": {"value": 0.50, "mod": [{"src": "lfo.wah", "amount": 0.22}]}, "q": 0.56, "drive": 0.28, "range": 0.68, "spread": 0.72, "mix": 0.72}],
        },
        "gain": "-11.5dB",
        "score": A_VOX_60 + rest(252) + A_VOX_48,
    },
    # 17. Inline Wahbox Crybaby — 1967 Red Fasel iron-core funk wah guitar stabs in B & exact B'
    {
        "name": "z106_wahbox_crybaby",
        "lfo": {"wah": "sine rate=0.95Hz"},
        "patch": {
            "synth": {"layers": [{"type": "eguitar", "eguitar": {"kind": "strat", "pickup": 0.62, "mute": 0.14, "tone": 0.80, "pick": 0.72, "sustain": 0.60, "spread": 0.54}}], "amp": "4ms 0 1 180ms"},
            "fx": [{"type": "wahbox", "kind": "crybaby", "pedal": {"value": 0.54, "mod": [{"src": "lfo.wah", "amount": 0.34}]}, "q": 0.64, "drive": 0.42, "range": 0.78, "spread": 0.66, "mix": 0.88}],
        },
        "gain": "-10.0dB",
        "score": rest(60) + B_CRY_72 + rest(108) + B_CRY_72 + rest(48),
    },
    # 18. Inline Wahbox WH10 — 1987 Ibanez high-Q screaming op-amp wah synth in B & exact B'
    {
        "name": "z106_wahbox_wh10",
        "lfo": {"wah": "sine rate=1.20Hz"},
        "patch": {
            "synth": {"layers": [{"type": "analog", "analog": {"kind": "prophet5", "cutoff": 0.76, "res": 0.24, "drive": 0.28, "spread": 0.52}}], "amp": "4ms 0 1 180ms"},
            "fx": [{"type": "wahbox", "kind": "wh10", "pedal": {"value": 0.56, "mod": [{"src": "lfo.wah", "amount": 0.34}]}, "q": 0.68, "drive": 0.44, "range": 0.82, "spread": 0.70, "mix": 0.86}],
        },
        "gain": "-10.5dB",
        "score": rest(60) + B_WH10_72 + rest(108) + B_WH10_72 + rest(48),
    },
    # 19. Inline Wahbox Morley — 1974 electro-optical clean bass-wah pulse purely in C 6/8
    {
        "name": "z106_wahbox_morley",
        "lfo": {"wah": "sine rate=0.55Hz"},
        "patch": {
            "synth": {"layers": [{"type": "ebass", "ebass": {"kind": "stingray"}}], "amp": "4ms 0 1 200ms"},
            "fx": [{"type": "wahbox", "kind": "morley", "pedal": {"value": 0.50, "mod": [{"src": "lfo.wah", "amount": 0.26}]}, "q": 0.52, "drive": 0.30, "range": 0.62, "spread": 0.54, "mix": 0.82}],
        },
        "gain": "-9.0dB",
        "score": (
            rest(132)
            + ("Eb2/3b@0.82 Bb1/3b@0.78 Db2/3b@0.80 Ab1/3b@0.78 " * 5)
            + rest(168)
        ),
    },
    # 20. Inline Wahbox Q-Zone — dual-formant vocal sculptor sparkle purely in C 6/8
    {
        "name": "z106_wahbox_qzone",
        "lfo": {"wah": "sine rate=0.40Hz"},
        "patch": {
            "synth": {"layers": [{"type": "epiano", "epiano": {"kind": "rhodes"}}], "amp": "10ms 0 1 260ms"},
            "fx": [{"type": "wahbox", "kind": "qzone", "pedal": {"value": 0.54, "mod": [{"src": "lfo.wah", "amount": 0.28}]}, "q": 0.66, "drive": 0.34, "range": 0.76, "spread": 0.74, "mix": 0.84}],
        },
        "gain": "-11.5dB",
        "score": (
            rest(132)
            + ("Eb4/3b@0.74 Bb4/3b@0.70 Db5/3b@0.72 C5/3b@0.70 " * 5)
            + rest(168)
        ),
    },
    # 21. Smooth quiet C-Dorian Baxandall sine midnight valley in D (zero-tremulant contrast)
    {
        "name": "mastereq_baxandall_valley",
        "patch": {
            "synth": {"layers": [{"type": "osc", "wave": "sine"}], "amp": "60ms 0 1 500ms"},
            "fx": [{"type": "mastereq", "kind": "baxandall", "low": 0.62, "mid": 0.44, "air": 0.28, "drive": 0.16, "spread": 0.54, "mix": 0.86}],
        },
        "gain": "-14.0dB",
        "score": rest(192) + "C2,G2/16b@0.54 Ab1,Eb2/16b@0.52 G1,D2/16b@0.50 " + rest(120),
    },
]

song = {
    "meta": {
        "title": "Budapest Dulcimers, Studio Mastering EQs, Transient Shapers & Wah Pedals",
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
