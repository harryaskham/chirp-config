#!/usr/bin/env python3
"""Generate chirpers14-t4 v13: 'Saxophone Choir, Discrete Preamps, Carved Archtops, World Mallets, Latin Strings & Stomp Compressors' (z109 pin e31c1553).

Keeps chirpers14-t4's Eb Mixolydian / C Dorian 6-movement 360-beat 6/8 + 4/4 A-B-C-D-B'-A' rondo arc
while showcasing all 6 newly live z109 engines (all 30 modes):
- 15 new libguard-clean additive patches:
  - saxfamily-* (x5: soprano, alto, tenor, baritone, basssax)
  - preamp-* (x5: redd47, ua610, v76, avalon737, portico)
  - archtop-* (x5: gibsonl5, whitefalcon, tricone, weissenborn, fryingpan)
- 15 inline z109 modes:
  - worldmallet (x5: ranat, amadinda, txalaparta, kulintang, bianzhong)
  - latinstring (x5: cuatro, cavaquinho, bandurria, caipira, requinto)
  - stompcomp (x5: dynacomp, ross, cs2, squeezer, cali76)
- Plus a hushed zero-tremulant C-Dorian sine valley in D for dramatic contrast.
"""
import json, pathlib, sys

OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path("/tmp/lt/t4v13-probe/chirpers14-t4.yaml")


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
# A  (  0.. 60b,  84 bpm 6/8): Noir Jazz & Imperial Bronze Dawn
# B  ( 60..132b, 118 bpm 4/4): Horn Section, Stomp-Squash Funk & Latin Carnival (EXACT 72b reprise in B')
# C  (132..192b, 132 bpm 6/8): Pacific Lap-Steel, World Mallet & Rondalla 6/8 Scherzo
# D  (192..240b,  82 bpm 4/4): Hushed C-Dorian Midnight Valley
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

# B section: 72 beats = B1 (36b, tight brass/stomp pocket) + B2 (36b, full soaring horn/carnival lift) — EXACT repeat in B'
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
    "Eb3/0.5b@0.86 Bb3/0.5b@0.80 Eb4/0.5b@0.84 r/0.5b Bb3/0.5b@0.82 Eb4/0.5b@0.84 G3/1b@0.82 "
    * 9
    + rest(36)
)
B_SYNC_72 = (
    rest(36)
    + "r/0.5b Bb4/0.5b@0.82 r/0.5b Eb4/0.5b@0.78 Bb4/0.5b@0.84 r/0.5b Eb4/0.5b@0.80 r/0.5b "
    * 9
)
B_909_72 = "C2/0.5b@0.88 F#5/0.5b@0.82 D2/0.5b@0.84 F#5/0.5b@0.80 C2/0.5b@0.86 F#5/0.5b@0.82 D2/0.5b@0.86 A#5/0.5b@0.82 " * 18
B_OFF_72 = rest(36) + ("r/1b Eb3,G3,Bb3/1b@0.82 r/2b r/1b Db3,F3,Ab3/1b@0.80 r/2b " * 4 + "r/1b Bb2,D3,F3/1b@0.82 r/2b ")
B_HIGH_72 = ("r/0.5b Eb4/0.5b@0.80 Bb4/0.5b@0.82 G4/0.5b@0.78 r/2b " * 9) + rest(36)

tracks = [
    # 1. Preamp UA 610 — Putnam 610 tube-fattened P-Bass in A, B, B', A'
    {
        "name": "preamp_ua610_bass",
        "patch": "preamp-ua610",
        "gain": "-6.0dB",
        "score": A_BASS_60 + B_BASS_72 + rest(108) + B_BASS_72 + A_BASS_48,
    },
    # 2. Saxfamily Basssax — 1924 Conn Bb bass saxophone chest pedal in A & A'
    {
        "name": "saxfamily_basssax_pedal",
        "patch": "saxfamily-basssax",
        "gain": "-11.0dB",
        "score": A_BASS_60 + rest(252) + A_BASS_48,
    },
    # 3. Preamp Avalon 737 — 10 kHz air Prophet-5 pad entering mid-A (beat 24), C 6/8 & A'
    {
        "name": "preamp_avalon737_pad",
        "patch": "preamp-avalon737",
        "gain": "-11.0dB",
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
    # 4. Saxfamily Tenor — 1957 Selmer Mark VI tenor sax singing motif in A, sparse hushed D solo, A'
    {
        "name": "saxfamily_tenor_motif",
        "patch": "saxfamily-tenor",
        "gain": "-9.5dB",
        "score": (
            A_MOTIF_60
            + rest(132)
            + "C4/2b@0.42 r/4b G4/2b@0.44 r/4b Ab4/2b@0.42 r/4b F4/2b@0.40 r/4b "
            "C4/2b@0.42 r/4b Bb4/2b@0.44 r/4b G4/2b@0.40 r/4b Eb4/2b@0.38 r/4b "
            + rest(72)
            + A_MOTIF_48
        ),
    },
    # 5. Preamp REDD.47 — EMI Abbey Road EF86 Rhodes chords in A, B, B', A'
    {
        "name": "preamp_redd47_rhodes",
        "patch": "preamp-redd47",
        "gain": "-9.5dB",
        "score": A_CHORD_60 + B_COMP_72 + rest(108) + B_COMP_72 + A_CHORD_48,
    },
    # 6. Archtop Gibson L-5 — 1934 carved-spruce Wes jazz archtop arpeggio in A & first half of A'
    {
        "name": "archtop_gibsonl5_jazz",
        "patch": "archtop-gibsonl5",
        "gain": "-9.5dB",
        "score": A_ARP_60 + rest(252) + A_ARP_24 + rest(24),
    },
    # 7. Preamp Telefunken V76 — German 4-pentode Martin D-28 arp in A & first half of A'
    {
        "name": "preamp_v76_d28",
        "patch": "preamp-v76",
        "gain": "-10.5dB",
        "score": A_ARP_60 + rest(252) + A_ARP_24 + rest(24),
    },
    # 8. Inline Worldmallet Bianzhong — Warring States dual-tone bronze imperial bell shimmer in A & first half of A'
    {
        "name": "z109_worldmallet_bianzhong",
        "patch": {
            "synth": {"layers": [{"type": "worldmallet", "worldmallet": {"kind": "bianzhong", "mallet": 0.60, "damp": 0.14, "shimmer": 0.72, "resonator": 0.62, "hall": 0.42, "spread": 0.74}}], "amp": "4ms 0 1 320ms"},
        },
        "gain": "-12.5dB",
        "score": A_BELL_60 + rest(252) + A_BELL_24 + rest(24),
    },
    # 9. Inline Latinstring Requinto — Mexican Bolero sweet high-fourth nylon guitar in A & first half of A'
    {
        "name": "z109_latinstring_requinto",
        "patch": {
            "synth": {"layers": [{"type": "latinstring", "latinstring": {"kind": "requinto", "pickpos": 0.48, "mute": 0.06, "course": 0.56, "body": 0.62, "hall": 0.34, "spread": 0.72}}], "amp": "4ms 0 1 260ms"},
        },
        "gain": "-11.5dB",
        "score": A_BELL_60 + rest(252) + A_BELL_24 + rest(24),
    },
    # 10. Inline Stompcomp Ross — 1978 Ross Grey Box singing sustain ES-335 halo in A & A'
    {
        "name": "z109_stompcomp_ross",
        "patch": {
            "synth": {"layers": [{"type": "eguitar", "eguitar": {"kind": "es335", "pickup": 0.34, "mute": 0.04, "tone": 0.70, "pick": 0.52, "sustain": 0.78, "spread": 0.56}}], "amp": "6ms 0 1 280ms"},
            "fx": [{"type": "stompcomp", "kind": "ross", "sustain": 0.72, "attack": 0.40, "tone": 0.68, "grit": 0.36, "spread": 0.68, "mix": 0.90}],
        },
        "gain": "-11.5dB",
        "score": A_CHORD_60 + rest(252) + A_CHORD_48,
    },
    # 11. Preamp Portico 5012 — Rupert Neve Silk transformer TR-909 drums in B & exact B'
    {
        "name": "preamp_portico_tr909",
        "patch": "preamp-portico",
        "gain": "-5.5dB",
        "score": rest(60) + B_909_72 + rest(108) + B_909_72 + rest(48),
    },
    # 12. Saxfamily Alto — Selmer Mark VI Eb alto lead riff in B & exact B'
    {
        "name": "saxfamily_alto_riff",
        "patch": "saxfamily-alto",
        "gain": "-10.0dB",
        "score": rest(60) + B_RIFF_72 + rest(108) + B_RIFF_72 + rest(48),
    },
    # 13. Saxfamily Baritone — Low-A baritone funk horn punch in B & exact B'
    {
        "name": "saxfamily_baritone_punch",
        "patch": "saxfamily-baritone",
        "gain": "-10.5dB",
        "score": rest(60) + B_STAB_72 + rest(108) + B_STAB_72 + rest(48),
    },
    # 14. Archtop White Falcon — 1955 Gretsch Filter'Tron twang stabs in B & exact B'
    {
        "name": "archtop_whitefalcon_stabs",
        "patch": "archtop-whitefalcon",
        "gain": "-10.0dB",
        "score": rest(60) + B_OFF_72 + rest(108) + B_OFF_72 + rest(48),
    },
    # 15. Archtop Tricone — 1928 National metal tri-resonator syncopation in B & exact B'
    {
        "name": "archtop_tricone_sync",
        "patch": "archtop-tricone",
        "gain": "-10.5dB",
        "score": rest(60) + B_SYNC_72 + rest(108) + B_SYNC_72 + rest(48),
    },
    # 16. Inline Latinstring Cuatro — Venezuelan joropo percussive comp in B & exact B'
    {
        "name": "z109_latinstring_cuatro",
        "patch": {
            "synth": {"layers": [{"type": "latinstring", "latinstring": {"kind": "cuatro", "pickpos": 0.72, "mute": 0.20, "course": 0.58, "body": 0.58, "hall": 0.28, "spread": 0.72}}], "amp": "3ms 0 1 180ms"},
        },
        "gain": "-11.0dB",
        "score": rest(60) + B_STAB_72 + rest(108) + B_STAB_72 + rest(48),
    },
    # 17. Inline Latinstring Cavaquinho — Brazilian carnival bright 4-steel sparkle in B & exact B'
    {
        "name": "z109_latinstring_cavaquinho",
        "patch": {
            "synth": {"layers": [{"type": "latinstring", "latinstring": {"kind": "cavaquinho", "pickpos": 0.80, "mute": 0.16, "course": 0.64, "body": 0.54, "hall": 0.28, "spread": 0.74}}], "amp": "2ms 0 1 160ms"},
        },
        "gain": "-11.5dB",
        "score": rest(60) + B_HIGH_72 + rest(108) + B_HIGH_72 + rest(48),
    },
    # 18. Inline Worldmallet Txalaparta — Basque wooden plank percussion drive in B & exact B'
    {
        "name": "z109_worldmallet_txalaparta",
        "patch": {
            "synth": {"layers": [{"type": "worldmallet", "worldmallet": {"kind": "txalaparta", "mallet": 0.78, "damp": 0.26, "shimmer": 0.44, "resonator": 0.60, "hall": 0.30, "spread": 0.74}}], "amp": "2ms 0 1 180ms"},
        },
        "gain": "-10.0dB",
        "score": rest(60) + B_PERC_72 + rest(108) + B_PERC_72 + rest(48),
    },
    # 19. Inline Stompcomp Dyna Comp — 1972 MXR Script funk Strat squash in B & exact B'
    {
        "name": "z109_stompcomp_dynacomp",
        "patch": {
            "synth": {"layers": [{"type": "eguitar", "eguitar": {"kind": "strat", "pickup": 0.64, "mute": 0.16, "tone": 0.80, "pick": 0.72, "sustain": 0.60, "spread": 0.54}}], "amp": "3ms 0 1 180ms"},
            "fx": [{"type": "stompcomp", "kind": "dynacomp", "sustain": 0.76, "attack": 0.32, "tone": 0.70, "grit": 0.48, "spread": 0.68, "mix": 0.92}],
        },
        "gain": "-10.5dB",
        "score": rest(60) + B_OFF_72 + rest(108) + B_OFF_72 + rest(48),
    },
    # 20. Inline Stompcomp Boss CS-2 — 1981 VCA snappy Telecaster chime in B & exact B'
    {
        "name": "z109_stompcomp_cs2",
        "patch": {
            "synth": {"layers": [{"type": "eguitar", "eguitar": {"kind": "tele", "pickup": 0.74, "mute": 0.14, "tone": 0.82, "pick": 0.74, "sustain": 0.62, "spread": 0.54}}], "amp": "3ms 0 1 180ms"},
            "fx": [{"type": "stompcomp", "kind": "cs2", "sustain": 0.72, "attack": 0.56, "tone": 0.78, "grit": 0.42, "spread": 0.68, "mix": 0.92}],
        },
        "gain": "-11.0dB",
        "score": rest(60) + B_HIGH_72 + rest(108) + B_HIGH_72 + rest(48),
    },
    # 21. Inline Stompcomp Orange Squeezer — 1973 JFET jazz-funk clavinet squish in B & exact B'
    {
        "name": "z109_stompcomp_squeezer",
        "patch": {
            "synth": {"layers": [{"type": "struck", "struck": {"kind": "clavinet"}}], "amp": "2ms 0 1 160ms"},
            "fx": [{"type": "stompcomp", "kind": "squeezer", "sustain": 0.74, "attack": 0.36, "tone": 0.66, "grit": 0.56, "spread": 0.66, "mix": 0.92}],
        },
        "gain": "-11.0dB",
        "score": rest(60) + B_STAB_72 + rest(108) + B_STAB_72 + rest(48),
    },
    # 22. Inline Stompcomp Cali76 — 2012 studio FET StingRay punch in B & exact B'
    {
        "name": "z109_stompcomp_cali76",
        "patch": {
            "synth": {"layers": [{"type": "ebass", "ebass": {"kind": "stingray"}}], "amp": "3ms 0 1 200ms"},
            "fx": [{"type": "stompcomp", "kind": "cali76", "sustain": 0.68, "attack": 0.48, "tone": 0.72, "grit": 0.44, "spread": 0.56, "mix": 0.90}],
        },
        "gain": "-8.5dB",
        "score": rest(60) + B_BASS_72 + rest(108) + B_BASS_72 + rest(48),
    },
    # 23. Saxfamily Soprano — straight Bb soprano sax soaring 6/8 melody in C + closing 24b coda
    {
        "name": "saxfamily_soprano_scherzo",
        "patch": "saxfamily-soprano",
        "gain": "-10.5dB",
        "score": (
            rest(132)
            + ("Eb4/1b@0.78 G4/0.5b@0.72 Bb4/1b@0.76 Db5/0.5b@0.74 C5/1.5b@0.78 Bb4/1.5b@0.74 " * 10)
            + rest(144)
            + "Bb4/3b@0.74 C5/3b@0.76 Db5/3b@0.74 Bb4/3b@0.70 Ab4/3b@0.68 G4/3b@0.64 Eb4/6b@0.60 "
        ),
    },
    # 24. Archtop Weissenborn — 1922 Hawaiian koa lap steel weeping 6/8 harmony in C + closing 24b coda
    {
        "name": "archtop_weissenborn_scherzo",
        "patch": "archtop-weissenborn",
        "gain": "-10.5dB",
        "score": (
            rest(132)
            + ("Eb4/3b@0.74 Db4/3b@0.70 C4/3b@0.72 Bb3/3b@0.70 " * 5)
            + rest(144)
            + "Eb4/6b@0.68 Db4/6b@0.64 Bb3/6b@0.60 Eb3/6b@0.56 "
        ),
    },
    # 25. Archtop Fryingpan — 1932 Rickenbacker horseshoe lap steel counter-melody purely in C 6/8
    {
        "name": "archtop_fryingpan_scherzo",
        "patch": "archtop-fryingpan",
        "gain": "-11.0dB",
        "score": (
            rest(132)
            + ("Eb5/1.5b@0.74 Db5/1.5b@0.70 C5/1.5b@0.72 Bb4/1.5b@0.70 Ab4/1.5b@0.70 G4/1.5b@0.68 F4/1.5b@0.68 Eb4/1.5b@0.70 " * 5)
            + rest(168)
        ),
    },
    # 26. Inline Worldmallet Ranat — Thai boat-xylophone crisp 6/8 cascade purely in C
    {
        "name": "z109_worldmallet_ranat",
        "patch": {
            "synth": {"layers": [{"type": "worldmallet", "worldmallet": {"kind": "ranat", "mallet": 0.72, "damp": 0.16, "shimmer": 0.56, "resonator": 0.58, "hall": 0.34, "spread": 0.74}}], "amp": "2ms 0 1 200ms"},
        },
        "gain": "-10.5dB",
        "score": (
            rest(132)
            + ("Bb4/0.5b@0.80 Eb4/0.5b@0.74 Bb4/0.5b@0.80 G4/0.5b@0.76 Eb4/0.5b@0.76 Bb4/0.5b@0.80 " * 20)
            + rest(168)
        ),
    },
    # 27. Inline Worldmallet Amadinda — Ugandan royal banana-log interlocking 6/8 purely in C
    {
        "name": "z109_worldmallet_amadinda",
        "patch": {
            "synth": {"layers": [{"type": "worldmallet", "worldmallet": {"kind": "amadinda", "mallet": 0.68, "damp": 0.20, "shimmer": 0.50, "resonator": 0.62, "hall": 0.32, "spread": 0.72}}], "amp": "3ms 0 1 220ms"},
        },
        "gain": "-10.5dB",
        "score": (
            rest(132)
            + ("Eb3/0.5b@0.78 Bb3/0.5b@0.72 G3/0.5b@0.74 Eb4/0.5b@0.76 Bb3/0.5b@0.72 G3/0.5b@0.70 " * 20)
            + rest(168)
        ),
    },
    # 28. Inline Worldmallet Kulintang — Mindanao bossed bronze kettle-gong accents purely in C 6/8
    {
        "name": "z109_worldmallet_kulintang",
        "patch": {
            "synth": {"layers": [{"type": "worldmallet", "worldmallet": {"kind": "kulintang", "mallet": 0.66, "damp": 0.16, "shimmer": 0.74, "resonator": 0.60, "hall": 0.36, "spread": 0.76}}], "amp": "3ms 0 1 240ms"},
        },
        "gain": "-11.5dB",
        "score": (
            rest(132)
            + ("Eb4/1.5b@0.76 Bb4/1.5b@0.74 Db5/1.5b@0.74 Ab4/1.5b@0.72 " * 10)
            + rest(168)
        ),
    },
    # 29. Inline Latinstring Bandurria & Caipira — Spanish 12-string & Brazilian 10-string 6/8 purely in C
    {
        "name": "z109_latinstring_bandurria",
        "patch": {
            "synth": {"layers": [{"type": "latinstring", "latinstring": {"kind": "bandurria", "pickpos": 0.68, "mute": 0.08, "course": 0.80, "body": 0.56, "hall": 0.32, "spread": 0.74}}], "amp": "3ms 0 1 200ms"},
        },
        "gain": "-11.5dB",
        "score": (
            rest(132)
            + ("r/0.5b G4/0.5b@0.76 Bb4/0.5b@0.78 Eb5/0.5b@0.80 Db5/0.5b@0.76 Bb4/0.5b@0.74 " * 20)
            + rest(168)
        ),
    },
    {
        "name": "z109_latinstring_caipira",
        "patch": {
            "synth": {"layers": [{"type": "latinstring", "latinstring": {"kind": "caipira", "pickpos": 0.56, "mute": 0.08, "course": 0.82, "body": 0.62, "hall": 0.34, "spread": 0.74}}], "amp": "4ms 0 1 240ms"},
        },
        "gain": "-11.0dB",
        "score": (
            rest(132)
            + ("Eb2/3b@0.78 Bb1/3b@0.74 Db2/3b@0.76 Ab1/3b@0.74 " * 5)
            + rest(168)
        ),
    },
    # 31. Hushed C-Dorian Midnight Valley — quiet smooth zero-tremulant sine halo purely in D (192..240b)
    {
        "name": "valley_sine_halo",
        "patch": {
            "synth": {"layers": ["sine"], "amp": "60ms 0 1 500ms"},
        },
        "gain": "-15.0dB",
        "score": rest(192) + "C2,G2/16b@0.54 Ab1,Eb2/16b@0.52 G1,D2/16b@0.50 " + rest(120),
    },
]

song = {
    "meta": {
        "artist": "The Chirpers",
        "album": "Demo Tape",
        "title": "Saxophone Choir, Discrete Preamps, Carved Archtops, World Mallets, Latin Strings & Stomp Compressors",
        "track": 4,
        "year": 2026,
        "genre": "Noir Jazz, Stomp Funk & World-Mallet Rondo",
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
            {"type": "gain", "gain": "+2.2dB"},
            {"type": "limiter", "ceiling": "-1.2dB"},
        ]
    },
    "tracks": tracks,
}

OUT.write_text(json.dumps(song, indent=2) + "\n")
print(f"Wrote {OUT} ({len(tracks)} tracks, 360 beats)")
