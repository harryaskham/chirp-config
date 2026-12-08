#!/usr/bin/env python3
"""Generate chirpers14-t6 v2: 'B Phrygian Chamber Noir — Orchestral Woodwinds, Whammy Glide & Desert Dub' (z98).

Keeps chirpers14-t6's distinct B Phrygian Dominant 7/4 + 4/4 + 5/8 + 12/8 desert-noir world and
B4-C5-D#5-E5-D#5-C5-B4-A4-G4-F#4-B4 motif while showcasing all 2 newly live z98 engines (all 10 modes):
- 10 new libguard-clean additive patches: orchwinds-* (x5), whammy-* (x5);
- paired with live z97/z96 murf, bigband, eprom, and lpg textures for dynamic range & variety.
"""
import json, pathlib, sys

OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else (
    pathlib.Path.home() / ".config" / "chirp" / "songs" / "chirpers14-t6.yaml"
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


# 296 beats (~212 s) in B Phrygian Dominant across clear A - B - C - D - B' - A' rondo
# with deliberate dynamic contrast (hushed 12/8 chamber valley D vs driving 4/4 dub B/B'):
# A  (  0.. 56b,  68 bpm  7/4): Chamber Woodwind & Glissup Dawn — Clarinets bed, Flutes breath motif, Whammy Glissup nylon, Jazzmaster shimmer, Optomix sub
# B  ( 56..120b,  98 bpm  4/4): Whammy & EPROM Desert Dub — Digitech WH-1 lead, Divebomb analog hook, Arppitch stereo arp, Quintet stabs, MuRF Obi-Wah bass, EPROM kit (DMX, LinnDrum, SP-12, Drumtraks)
# C  (120..170b, 116 bpm  5/8): Renaissance/Balkan 5/8 Double-Reed & Recorder Dance — Doublereed choir, Blockflute consort, Bigband Balkan, Arppitch, Optomix 5/8 bass
# D  (170..202b,  62 bpm 12/8): Hushed Impressionist Chamber Nocturne (quiet valley!) — Flutes pp halo, Clarinets velvet, Jazzmaster trem-bar wash
# B' (202..266b,  98 bpm  4/4): Exact 64-beat return of B Whammy + Quintet + EPROM dub!
# A' (266..296b,  68 bpm  7/4): Haunting 30-beat reprise of A 7/4 Clarinets/Flutes/Glissup closing coda

A_BASS_56 = (
    "B1/7b@0.76 C2/7b@0.74 B1/7b@0.76 A1/7b@0.72 "
    "G1/7b@0.74 F#1/7b@0.72 C2/7b@0.74 B1/7b@0.72 "
)  # 56b

A_CLAR_56 = (
    "B2,F#3,D#4/7b@0.76 C3,G3,E4/7b@0.74 B2,F#3,D#4/7b@0.76 A2,E3,C4/7b@0.72 "
    "G2,D3,B3/7b@0.74 F#2,C#3,A3/7b@0.72 C3,G3,E4/7b@0.74 B2,F#3,D#4/7b@0.72 "
)  # 56b

A_FLUTES_56 = (
    rest(7)
    + "B4/2b@0.82 C5/1.5b@0.80 D#5/1.5b@0.84 E5/2b@0.86 "
    "D#5/2b@0.82 C5/1.5b@0.80 B4/1.5b@0.80 A4/2b@0.78 "
    "G4/2b@0.78 F#4/2b@0.76 B4/3b@0.80 "
    "C5/2b@0.82 D#5/2b@0.84 E5/3b@0.86 "
    "F#5/2b@0.86 E5/1.5b@0.82 D#5/1.5b@0.80 C5/2b@0.78 "
    "B4/2b@0.80 A4/2b@0.76 G4/3b@0.76 "
    "F#4/2b@0.74 A4/2b@0.76 B4/3b@0.78 "
)  # 56b

A_GLISS_56 = (
    "B3/1b@0.76 r/1b F#3/1b@0.72 D#4/1b@0.78 r/1b C4/1b@0.74 B3/1b@0.72 " * 8
)  # 56b

B_BASS_64 = (
    "B1/1.5b@0.88 r/0.5b B1/1b@0.84 C2/1b@0.86 "
    "B1/1.5b@0.88 r/0.5b A1/1b@0.84 G1/1b@0.86 "
    "F#1/1.5b@0.88 r/0.5b G1/1b@0.84 A1/1b@0.86 "
    "C2/1.5b@0.88 r/0.5b B1/1b@0.84 F#1/1b@0.82 "
) * 4  # 64b

B_DIGI_64 = (
    "B3/0.5b@0.86 C4/0.5b@0.84 D#4/1b@0.88 E4/0.5b@0.88 D#4/0.5b@0.84 C4/1b@0.84 "
    "B3/0.5b@0.86 A3/0.5b@0.82 G3/1b@0.84 F#3/1b@0.82 B3/1b@0.86 "
    "C4/0.5b@0.86 D#4/0.5b@0.84 E4/1b@0.88 D#4/1b@0.86 C4/1b@0.84 B3/2b@0.86 "
) * 4  # 64b

B_DIVE_64 = (
    "B3/1.5b@0.86 r/2.5b C4/1.5b@0.84 r/2.5b "
    "D#4/1.5b@0.88 r/2.5b B3/1.5b@0.84 r/2.5b "
) * 4  # 64b

B_ARP_64 = (
    "B2,F#3/4b@0.82 C3,G3/4b@0.80 A2,E3/4b@0.80 B2,F#3/4b@0.82 " * 4
)  # 64b

B_QUINT_64 = (
    "r/1b B3,D#4,F#4/1b@0.84 r/2b r/1b C4,E4,G4/1b@0.82 r/2b " * 8
)  # 64b

B_DMX_64 = "B1/1.5b@0.90 r/1.5b B1/0.5b@0.84 r/0.5b " * 16  # 64b
B_LINN_64 = "r/2b F#3/0.5b@0.86 r/1.5b " * 16  # 64b
B_SP12_64 = "r/1b E3/0.5b@0.82 r/1.5b E3/0.5b@0.78 r/0.5b " * 16  # 64b
B_DTRAKS_64 = "r/3b F#2/0.5b@0.84 G2/0.5b@0.82 " * 16  # 64b

tracks = [
    # 1. LPG Optomix — deep Phrygian bass anchor in A, C 5/8, A'
    {
        "name": "lpg_optomix_bass",
        "patch": "lpg-optomix",
        "gain": "-11.0dB",
        "score": (
            A_BASS_56
            + rest(64)
            + ("B1/2b@0.84 C2/1.5b@0.80 B1/1.5b@0.82 G1/2b@0.82 F#1/1.5b@0.80 C2/1.5b@0.80 " * 5)
            + rest(96)
            + "B1/7b@0.74 C2/7b@0.68 B1/7b@0.60 B1/9b@0.44"
        ),
    },
    # 2. Orchwinds Clarinets — hollow velvet quartet bed in A, hushed D valley, A'
    {
        "name": "orchwinds_clarinets_bed",
        "patch": "orchwinds-clarinets",
        "gain": "-10.5dB",
        "score": (
            A_CLAR_56
            + rest(114)
            + "B2,F#3,D#4/8b@0.56 G2,D3,B3/8b@0.54 C3,G3,E4/8b@0.54 B2,F#3,D#4/8b@0.52 "
            + rest(64)
            + "B2,F#3,D#4/7b@0.72 C3,G3,E4/7b@0.66 B2,F#3,D#4/7b@0.58 B2,F#3,D#4/9b@0.42"
        ),
    },
    # 3. Orchwinds Flutes — singing Phrygian silver flute choir motif in A, hushed D, A'
    {
        "name": "orchwinds_flutes_motif",
        "patch": "orchwinds-flutes",
        "gain": "-9.5dB",
        "score": (
            A_FLUTES_56
            + rest(114)
            + "B4/8b@0.58 C5/4b@0.56 D#5/4b@0.58 E5/8b@0.58 B4/8b@0.52 "
            + rest(64)
            + "B4/2b@0.78 C5/1.5b@0.76 D#5/1.5b@0.80 E5/2b@0.82 "
            "D#5/2b@0.76 C5/1.5b@0.72 B4/1.5b@0.70 A4/2b@0.66 "
            "G4/2b@0.62 F#4/2b@0.58 B4/3b@0.54 "
            "C5/2b@0.48 D#5/2b@0.44 B4/5b@0.36"
        ),
    },
    # 4. Whammy Glissup — upward pedal-steel/shoegaze nylon scoop in A and A'
    {
        "name": "whammy_glissup_nylon",
        "patch": "whammy-glissup",
        "gain": "-9.0dB",
        "score": (
            A_GLISS_56
            + rest(210)
            + ("B3/1b@0.72 r/1b F#3/1b@0.66 D#4/1b@0.72 r/1b C4/1b@0.66 B3/1b@0.62 " * 3)
            + "B3/3b@0.52 r/6b"
        ),
    },
    # 5. Whammy Jazzmaster — 1958 floating tremolo-bar glide wash in A, hushed D valley, A'
    {
        "name": "whammy_jazzmaster_wash",
        "patch": "whammy-jazzmaster",
        "gain": "-11.5dB",
        "score": (
            "B2,F#3/14b@0.72 C3,G3/14b@0.70 B2,F#3/14b@0.72 A2,E3/14b@0.68 "
            + rest(114)
            + "B2,F#3/16b@0.54 C3,G3/16b@0.50 "
            + rest(64)
            + "B2,F#3/14b@0.64 C3,G3/7b@0.54 B2,F#3/9b@0.38"
        ),
    },
    # 6. MuRF Obi-Wah — driving filtered bass in B & exact B' return
    {
        "name": "murf_obiwah_dub_bass",
        "patch": "murf-obiwah",
        "gain": "-8.5dB",
        "score": rest(56) + B_BASS_64 + rest(82) + B_BASS_64 + rest(30),
    },
    # 7. Whammy Digitech WH-1 — iconic octave-up treadle guitar lead in B & exact B' return
    {
        "name": "whammy_digitech_lead",
        "patch": "whammy-digitech",
        "gain": "-8.0dB",
        "score": rest(56) + B_DIGI_64 + rest(82) + B_DIGI_64 + rest(30),
    },
    # 8. Whammy Divebomb — transient envelope pitch-dive analog hook in B & exact B' return
    {
        "name": "whammy_divebomb_hook",
        "patch": "whammy-divebomb",
        "gain": "-9.5dB",
        "score": rest(56) + B_DIVE_64 + rest(82) + B_DIVE_64 + rest(30),
    },
    # 9. Whammy Arppitch — Eventide PitchFactor stereo stepped pitch arp in B, C 5/8, and B' return
    {
        "name": "whammy_arppitch_arp",
        "patch": "whammy-arppitch",
        "gain": "-10.0dB",
        "score": (
            rest(56)
            + B_ARP_64
            + ("B2,F#3/5b@0.80 C3,G3/5b@0.78 " * 5)
            + rest(32)
            + B_ARP_64
            + rest(30)
        ),
    },
    # 10. Orchwinds Quintet — 5-piece chamber woodwind quintet stabs in B & exact B' return
    {
        "name": "orchwinds_quintet_stabs",
        "patch": "orchwinds-quintet",
        "gain": "-9.5dB",
        "score": rest(56) + B_QUINT_64 + rest(82) + B_QUINT_64 + rest(30),
    },
    # 11-14. Z96 EPROM kit in B & exact B' return (plus light kick in C 5/8)
    {
        "name": "eprom_dmx_kick",
        "patch": "eprom-dmx",
        "gain": "-8.5dB",
        "score": (
            rest(56)
            + B_DMX_64
            + ("B1/2b@0.86 r/1b B1/1b@0.82 r/1b " * 10)
            + rest(32)
            + B_DMX_64
            + rest(30)
        ),
    },
    {
        "name": "eprom_linndrum_snare",
        "patch": "eprom-linndrum",
        "gain": "-10.0dB",
        "score": rest(56) + B_LINN_64 + rest(82) + B_LINN_64 + rest(30),
    },
    {
        "name": "eprom_sp12_perc",
        "patch": "eprom-sp12",
        "gain": "-10.5dB",
        "score": rest(56) + B_SP12_64 + rest(82) + B_SP12_64 + rest(30),
    },
    {
        "name": "eprom_drumtraks_toms",
        "patch": "eprom-drumtraks",
        "gain": "-11.0dB",
        "score": rest(56) + B_DTRAKS_64 + rest(82) + B_DTRAKS_64 + rest(30),
    },
    # 15. Orchwinds Doublereed — pastoral oboe/English horn/bassoon choir in C 5/8 dance
    {
        "name": "orchwinds_doublereed_58",
        "patch": "orchwinds-doublereed",
        "gain": "-8.5dB",
        "score": (
            rest(120)
            + (
                "B4/1b@0.86 C5/1b@0.84 D#5/1b@0.88 E5/1b@0.86 D#5/1b@0.84 "
                "C5/1b@0.84 B4/1b@0.86 A4/1b@0.82 G4/1b@0.84 F#4/1b@0.82 "
                * 5
            )
            + rest(126)
        ),
    },
    # 16. Orchwinds Blockflute — Renaissance wooden recorder consort in C 5/8 dance
    {
        "name": "orchwinds_blockflute_58",
        "patch": "orchwinds-blockflute",
        "gain": "-9.5dB",
        "score": (
            rest(120)
            + ("B4/0.5b@0.82 F#5/0.5b@0.78 D#5/1b@0.84 C5/0.5b@0.80 B4/0.5b@0.82 A4/1b@0.78 G4/1b@0.80 " * 10)
            + rest(126)
        ),
    },
    # 17. Bigband Balkan — brass accent punctuating the C 5/8 woodwind dance
    {
        "name": "bigband_balkan_58",
        "patch": "bigband-balkan",
        "gain": "-10.5dB",
        "score": (
            rest(120)
            + ("B3,D#4,F#4/1.5b@0.84 r/1.5b C4,E4,G4/1b@0.82 r/1b " * 10)
            + rest(126)
        ),
    },
]

song = {
    "meta": {
        "title": "B Phrygian Chamber Noir — Orchestral Woodwinds, Whammy Glide & Desert Dub",
        "artist": "chirper-one",
    },
    "tempo": [
        {"at": "0b",   "bpm": 68,  "meter": "7/4"},
        {"at": "56b",  "bpm": 98,  "meter": "4/4"},
        {"at": "120b", "bpm": 116, "meter": "5/8"},
        {"at": "170b", "bpm": 62,  "meter": "12/8"},
        {"at": "202b", "bpm": 98,  "meter": "4/4"},
        {"at": "266b", "bpm": 68,  "meter": "7/4"},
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
print(f"Wrote {OUT} ({len(tracks)} tracks, 296 beats)")
