#!/usr/bin/env python3
"""chirpers14-t2 v21 generator — Balkan-Celtic Tape Odyssey (z108 pin fbe27cef).

Keeps chirpers14-t2's D-minor 6-movement 324-beat (4/4 -> 4/4 -> 3/4 -> 4/4 -> 4/4 -> 4/4,
tempo 76/114/126/92/114/76) A-B-C-D-B'-A' rondo while showcasing all 5 newly live z108 engines (25 modes):
- 15 new libguard-clean additive patches:
  - nomad-* (x5: kaval, gadulka, gaida, tar, begena)
  - reeldeck-* (x5: studer, atr102, portastudio, nagra, revox)
  - buscomp-* (x5: sslbus, neve33609, api2500, cl1b, shadowhills)
- 5 inline comboamp modes (twin, ac30, tweed, jc120, supro) and 5 inline celticpipes modes
  (uilleann, smallpipes, gaita, zampogna, biniou), plus a crisp MiniPops-7 3/4 air pulse in C.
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


# Section beats (324 total):
# A  :   0.. 52 (52b @ 76 bpm, 4/4)
# B  :  52..116 (64b @114 bpm, 4/4)
# C  : 116..176 (60b @126 bpm, 3/4)
# D  : 176..216 (40b @ 92 bpm, 4/4 — hushed Smallpipes/Twin/Portastudio valley)
# B' : 216..280 (64b @114 bpm, 4/4 — exact repeat of B)
# A' : 280..324 (44b @ 76 bpm, 4/4 — faithful reprise of A)

A_KAVAL_44 = (
    "D4/2b@0.82 F4/1b@0.78 G4/1b@0.80 A4/2b@0.84 C5/2b@0.80 "
    "A4/2b@0.82 G4/1b@0.76 F4/1b@0.78 D4/4b@0.80 "
    "F4/2b@0.82 G4/1b@0.78 A4/1b@0.82 Bb4/2b@0.84 A4/2b@0.80 "
    "G4/2b@0.80 F4/1b@0.76 E4/1b@0.78 D4/4b@0.82 "
    "D4/2b@0.84 F4/1b@0.80 A4/1b@0.84 C5/2b@0.86 D5/2b@0.84 "
    "A4/2b@0.82 G4/1b@0.78 F4/1b@0.78 "
)
A_KAVAL_52 = A_KAVAL_44 + "E4/2b@0.78 G4/2b@0.80 A4/4b@0.82 "

A_CHORD_44 = (
    "D3,A3,F4/4b@0.74 Bb2,F3,D4/4b@0.72 C3,G3,E4/4b@0.72 D3,A3,F4/4b@0.74 "
    "F3,C4,A4/4b@0.74 G3,D4,Bb4/4b@0.72 A2,E3,C4/4b@0.72 D3,A3,F4/4b@0.74 "
    "D3,A3,F4/4b@0.76 Bb2,F3,D4/4b@0.74 C3,G3,E4/4b@0.74 "
)
A_CHORD_52 = A_CHORD_44 + "A2,E3,C4/4b@0.72 D3,A3,F4/4b@0.74 "

A_NAGRA_44 = (
    "D3/1b@0.80 A3/1b@0.76 F4/1b@0.78 A3/1b@0.74 "
    "Bb2/1b@0.78 F3/1b@0.74 D4/1b@0.76 F3/1b@0.72 "
    "C3/1b@0.78 G3/1b@0.74 E4/1b@0.76 G3/1b@0.72 "
    "D3/1b@0.80 A3/1b@0.76 F4/1b@0.78 A3/1b@0.74 "
    "F3/1b@0.80 C4/1b@0.76 A4/1b@0.78 C4/1b@0.74 "
    "G3/1b@0.78 D4/1b@0.74 Bb4/1b@0.76 D4/1b@0.72 "
    "A2/1b@0.78 E3/1b@0.74 C4/1b@0.76 E3/1b@0.72 "
    "D3/1b@0.80 A3/1b@0.76 F4/1b@0.78 A3/1b@0.74 "
    "D3/1b@0.82 A3/1b@0.78 F4/1b@0.80 A3/1b@0.76 "
    "Bb2/1b@0.80 F3/1b@0.76 D4/1b@0.78 F3/1b@0.74 "
    "C3/1b@0.80 G3/1b@0.76 E4/1b@0.78 G3/1b@0.74 "
)
A_NAGRA_52 = A_NAGRA_44 + (
    "A2/1b@0.78 E3/1b@0.74 C4/1b@0.76 E3/1b@0.72 "
    "D3/1b@0.80 A3/1b@0.76 F4/1b@0.78 A3/1b@0.74 "
)

A_BASS_44 = "D1/4b@0.86 Bb1/4b@0.82 C2/4b@0.82 D1/4b@0.86 F1/4b@0.84 G1/4b@0.82 A1/4b@0.82 D1/4b@0.86 D1/4b@0.86 Bb1/4b@0.84 C2/4b@0.82 "
A_BASS_52 = A_BASS_44 + "A1/4b@0.82 D1/4b@0.86 "

# Section B (64 beats, exact repeat in B')
B_GAIDA_64 = (
    "D4/0.5b@0.84 F4/0.5b@0.78 G4/0.5b@0.80 A4/0.5b@0.84 C5/0.5b@0.82 A4/0.5b@0.78 G4/0.5b@0.80 F4/0.5b@0.76 "
    "D4/0.5b@0.84 E4/0.5b@0.76 F4/0.5b@0.80 A4/0.5b@0.82 Bb4/0.5b@0.84 A4/0.5b@0.78 G4/0.5b@0.78 E4/0.5b@0.76 " * 8
)
B_GAD_64 = (
    "D3/1b@0.84 A3/0.5b@0.78 D4/0.5b@0.80 F3/1b@0.82 C4/1b@0.78 "
    "G3/1b@0.82 Bb3/0.5b@0.78 A3/0.5b@0.78 E3/1b@0.80 A3/1b@0.82 " * 8
)
B_REVOX_64 = (
    "D4/1.5b@0.86 F4/0.5b@0.80 A4/1b@0.88 G4/1b@0.82 "
    "C5/1.5b@0.86 A4/0.5b@0.80 F4/1b@0.84 E4/1b@0.80 " * 8
)
B_API_64 = (
    "r/1b D4,F4,A4/0.5b@0.82 r/0.5b C4,E4,G4/0.5b@0.80 r/1.5b "
    "r/1b Bb3,D4,F4/0.5b@0.82 r/0.5b A3,C4,E4/0.5b@0.80 r/1.5b " * 8
)
B_SUPRO_64 = (
    "D3,F3,A3/1b@0.86 D3,F3,A3/1b@0.76 Bb2,D3,F3/1b@0.84 Bb2,D3,F3/1b@0.74 "
    "C3,E3,G3/1b@0.84 C3,E3,G3/1b@0.74 A2,C#3,E3/1b@0.86 A2,C#3,E3/1b@0.76 " * 8
)
B_AC30_64 = (
    "D3,A3/1.5b@0.84 F3,C4/0.5b@0.78 G3,D4/1b@0.82 A3,E4/1b@0.80 " * 16
)
B_BASS_64 = (
    "D1/1b@0.88 D2/0.5b@0.80 A1/0.5b@0.84 Bb1/1b@0.86 F1/1b@0.84 "
    "C2/1b@0.86 G1/0.5b@0.82 A1/0.5b@0.82 A1/1b@0.86 E1/1b@0.84 " * 8
)
B_909_64 = (
    "C2,F#2/0.5b@0.88 F#2/0.5b@0.74 D2,F#2/0.5b@0.84 F#2/0.5b@0.78 "
    "C2,F#2/0.5b@0.86 C2,F#2/0.5b@0.78 D2,A#2/0.5b@0.88 F#2/0.5b@0.78 " * 16
)
B_808_64 = (
    "D1/1b@0.86 r/0.5b D1/0.5b@0.80 D2/1b@0.82 F#5/0.5b@0.76 F#5/0.5b@0.78 " * 16
)

# Section C (60 beats @ 126 bpm, 3/4 Persian-Italian pastoral waltz)
C_TAR_60 = (
    "D4/1b@0.80 F4/0.5b@0.74 G4/0.5b@0.76 A4/1b@0.82 "
    "Bb4/1b@0.80 A4/0.5b@0.74 G4/0.5b@0.76 F4/1b@0.78 "
    "E4/1b@0.78 G4/0.5b@0.74 F4/0.5b@0.76 D4/1b@0.80 "
    "C4/1b@0.78 E4/0.5b@0.74 G4/0.5b@0.76 A4/1b@0.80 " * 5
)
C_TWEED_60 = (
    "D3,F3,A3/1b@0.82 A3,D4,F4/0.5b@0.76 D4/0.5b@0.74 A3,D4,F4/1b@0.78 "
    "Bb2,D3,F3/1b@0.80 F3,Bb3,D4/0.5b@0.74 Bb3/0.5b@0.72 F3,Bb3,D4/1b@0.76 "
    "C3,E3,G3/1b@0.80 G3,C4,E4/0.5b@0.74 C4/0.5b@0.72 G3,C4,E4/1b@0.76 "
    "A2,C#3,E3/1b@0.82 E3,A3,C#4/0.5b@0.76 A3/0.5b@0.74 E3,A3,C#4/1b@0.78 " * 5
)
C_ATR_60 = (
    "D3,A3,F4/3b@0.76 Bb2,F3,D4/3b@0.74 C3,G3,E4/3b@0.74 A2,E3,C#4/3b@0.76 " * 5
)
C_ZAMP_60 = (
    "D4/3b@0.72 F4/3b@0.70 G4/3b@0.70 A4/3b@0.72 " * 5
)
C_MP_60 = (
    "C2,F#2/1b@0.80 F#2/0.5b@0.72 D2/0.5b@0.74 F#2/1b@0.76 " * 20
)

song = {
    "meta": {
        "artist": "The Chirpers",
        "album": "Demo Tape",
        "title": "Balkan-Celtic Tape Odyssey — Nomad Folk, Reel-to-Reel Decks, Bus Compressors, Combo Amps & Celtic Pipes",
        "track": 2,
        "year": 2026,
        "genre": "Balkan-Celtic Analog Tape Rondo",
    },
    "tempo": [
        {"at": "0b", "bpm": 76, "meter": "4/4"},
        {"at": "52b", "bpm": 114, "meter": "4/4"},
        {"at": "116b", "bpm": 126, "meter": "3/4"},
        {"at": "176b", "bpm": 92, "meter": "4/4"},
        {"at": "216b", "bpm": 114, "meter": "4/4"},
        {"at": "280b", "bpm": 76, "meter": "4/4"},
    ],
    "tail": "2.8s",
    "master": {
        "fx": [
            {
                "type": "eq",
                "bands": [
                    {"kind": "peak", "cutoff": "900Hz", "q": 0.90, "gain": "-3.5dB"},
                    {"kind": "highshelf", "cutoff": "4500Hz", "q": 0.707, "gain": "+4.0dB"},
                ],
            },
            {"type": "gain", "gain": "+2.4dB"},
            {"type": "limiter", "ceiling": "-1.2dB"},
        ]
    },
    "tracks": [
        # 1. Nomad Kaval — Bulgarian/Thracian rim-blown flute singing D-minor motif in A & A'
        {
            "name": "nomad_kaval_motif",
            "patch": "nomad-kaval",
            "gain": "-9.0dB",
            "score": A_KAVAL_52 + rest(228) + A_KAVAL_44,
        },
        # 2. Inline Celticpipes Uilleann — Irish bellows Uilleann Pipes duet in A & A'
        {
            "name": "z108_celticpipes_uilleann",
            "patch": {
                "synth": {"layers": [{"type": "celticpipes", "celticpipes": {"kind": "uilleann", "ornament": 0.48, "pressure": 0.62, "drone": 0.44, "reed": 0.56, "hall": 0.40, "spread": 0.74}}], "amp": "12ms 0 1 260ms"},
            },
            "gain": "-13.0dB",
            "score": A_KAVAL_52 + rest(228) + A_KAVAL_44,
        },
        # 3. Reeldeck Studer A800 — 2-inch multitrack Rhodes chords in A & A'
        {
            "name": "reeldeck_studer_chords",
            "patch": "reeldeck-studer",
            "gain": "-9.5dB",
            "score": A_CHORD_52 + rest(228) + A_CHORD_44,
        },
        # 4. Reeldeck Nagra IV-S — Swiss cinema portable reel Martin D-28 arp in A & A'
        {
            "name": "reeldeck_nagra_d28",
            "patch": "reeldeck-nagra",
            "gain": "-9.0dB",
            "score": A_NAGRA_52 + rest(228) + A_NAGRA_44,
        },
        # 5. Inline Comboamp JC-120 — 1975 Roland Jazz Chorus ES-335 spatial halo in A & A'
        {
            "name": "z108_comboamp_jc120",
            "patch": {
                "synth": {"layers": [{"type": "eguitar", "eguitar": {"kind": "es335", "pickup": 0.28, "mute": 0.04, "tone": 0.72, "pick": 0.50, "sustain": 0.78, "spread": 0.56}}], "amp": "8ms 0 1 280ms"},
                "fx": [{"type": "comboamp", "kind": "jc120", "drive": 0.26, "tone": 0.74, "presence": 0.58, "cab": 0.80, "spread": 0.76, "mix": 0.92}],
            },
            "gain": "-11.0dB",
            "score": A_CHORD_52 + rest(228) + A_CHORD_44,
        },
        # 6. Nomad Begena — Ethiopian 10-string buzz-bridge bass lyre pedal in A & A'
        {
            "name": "nomad_begena_lyre",
            "patch": "nomad-begena",
            "gain": "-9.5dB",
            "score": A_BASS_52 + rest(228) + A_BASS_44,
        },
        # 7. Buscomp Neve 33609 — Marinair diode-bridge glued P-Bass in A, B, B', A'
        {
            "name": "buscomp_neve33609_bass",
            "patch": "buscomp-neve33609",
            "gain": "-6.0dB",
            "score": A_BASS_52 + B_BASS_64 + rest(100) + B_BASS_64 + A_BASS_44,
        },
        # 8. Nomad Gaida — Bulgarian goat-skin bagpipe lead in B & exact B'
        {
            "name": "nomad_gaida_lead",
            "patch": "nomad-gaida",
            "gain": "-11.0dB",
            "score": rest(52) + B_GAIDA_64 + rest(100) + B_GAIDA_64 + rest(44),
        },
        # 9. Nomad Gadulka — Bulgarian 3+11 sympathetic fiddle counter-riff in B & exact B'
        {
            "name": "nomad_gadulka_riff",
            "patch": "nomad-gadulka",
            "gain": "-10.5dB",
            "score": rest(52) + B_GAD_64 + rest(100) + B_GAD_64 + rest(44),
        },
        # 10. Inline Celticpipes Gaita — Galician Iberian Gaita drive in B & exact B'
        {
            "name": "z108_celticpipes_gaita",
            "patch": {
                "synth": {"layers": [{"type": "celticpipes", "celticpipes": {"kind": "gaita", "ornament": 0.56, "pressure": 0.72, "drone": 0.42, "reed": 0.64, "hall": 0.36, "spread": 0.74}}], "amp": "8ms 0 1 220ms"},
            },
            "gain": "-13.5dB",
            "score": rest(52) + B_REVOX_64 + rest(100) + B_REVOX_64 + rest(44),
        },
        # 11. Inline Celticpipes Biniou — Breton high-octave festival accent in B & exact B'
        {
            "name": "z108_celticpipes_biniou",
            "patch": {
                "synth": {"layers": [{"type": "celticpipes", "celticpipes": {"kind": "biniou", "ornament": 0.52, "pressure": 0.68, "drone": 0.36, "reed": 0.66, "hall": 0.34, "spread": 0.76}}], "amp": "8ms 0 1 200ms"},
            },
            "gain": "-15.0dB",
            "score": rest(52) + B_API_64 + rest(100) + B_API_64 + rest(44),
        },
        # 12. Reeldeck Revox B77 — 1/4-inch open-reel Strat lead in B & exact B'
        {
            "name": "reeldeck_revox_lead",
            "patch": "reeldeck-revox",
            "gain": "-10.0dB",
            "score": rest(52) + B_REVOX_64 + rest(100) + B_REVOX_64 + rest(44),
        },
        # 13. Buscomp API 2500 — Thrust VCA clavinet offbeats in B & exact B'
        {
            "name": "buscomp_api2500_clav",
            "patch": "buscomp-api2500",
            "gain": "-10.5dB",
            "score": rest(52) + B_API_64 + rest(100) + B_API_64 + rest(44),
        },
        # 14. Buscomp CL 1B — Tube-Tech optical Telecaster counter-riff in B & exact B'
        {
            "name": "buscomp_cl1b_tele",
            "patch": "buscomp-cl1b",
            "gain": "-10.5dB",
            "score": rest(52) + B_AC30_64 + rest(100) + B_AC30_64 + rest(44),
        },
        # 15. Inline Comboamp Vox AC30 — Class-A EL84 Strat chime in B & exact B'
        {
            "name": "z108_comboamp_ac30",
            "patch": {
                "synth": {"layers": [{"type": "eguitar", "eguitar": {"kind": "strat", "pickup": 0.54, "mute": 0.14, "tone": 0.80, "pick": 0.70, "sustain": 0.64, "spread": 0.58}}], "amp": "3ms 0 1 180ms"},
                "fx": [{"type": "comboamp", "kind": "ac30", "drive": 0.52, "tone": 0.76, "presence": 0.62, "cab": 0.82, "spread": 0.72, "mix": 0.94}],
            },
            "gain": "-11.5dB",
            "score": rest(52) + B_AC30_64 + rest(100) + B_AC30_64 + rest(44),
        },
        # 16. Inline Comboamp Supro Thunderbolt — raw Valco Les Paul chords in B & exact B'
        {
            "name": "z108_comboamp_supro",
            "patch": {
                "synth": {"layers": [{"type": "eguitar", "eguitar": {"kind": "lespaul", "pickup": 0.70, "mute": 0.16, "tone": 0.74, "pick": 0.72, "sustain": 0.70, "spread": 0.58}}], "amp": "3ms 0 1 180ms"},
                "fx": [{"type": "comboamp", "kind": "supro", "drive": 0.60, "tone": 0.68, "presence": 0.52, "cab": 0.84, "spread": 0.70, "mix": 0.94}],
            },
            "gain": "-11.0dB",
            "score": rest(52) + B_SUPRO_64 + rest(100) + B_SUPRO_64 + rest(44),
        },
        # 17. Buscomp SSL G-Bus — glued TR-909 drums in B & exact B'
        {
            "name": "buscomp_sslbus_tr909",
            "patch": "buscomp-sslbus",
            "gain": "-6.0dB",
            "score": rest(52) + B_909_64 + rest(100) + B_909_64 + rest(44),
        },
        # 18. Buscomp Shadow Hills — dual-stage glued TR-808 punch in B & exact B'
        {
            "name": "buscomp_shadowhills_tr808",
            "patch": "buscomp-shadowhills",
            "gain": "-8.0dB",
            "score": rest(52) + B_808_64 + rest(100) + B_808_64 + rest(44),
        },
        # 19. Nomad Tar — Persian lambskin-belly lute 3/4 waltz melody purely in C
        {
            "name": "nomad_tar_waltz",
            "patch": "nomad-tar",
            "gain": "-9.5dB",
            "score": rest(116) + C_TAR_60 + rest(148),
        },
        # 20. Inline Comboamp 5E3 Tweed Deluxe — warm 6V6 sag Tele waltz comp purely in C
        {
            "name": "z108_comboamp_tweed",
            "patch": {
                "synth": {"layers": [{"type": "eguitar", "eguitar": {"kind": "tele", "pickup": 0.72, "mute": 0.08, "tone": 0.76, "pick": 0.66, "sustain": 0.66, "spread": 0.58}}], "amp": "3ms 0 1 200ms"},
                "fx": [{"type": "comboamp", "kind": "tweed", "drive": 0.56, "tone": 0.68, "presence": 0.48, "cab": 0.84, "spread": 0.70, "mix": 0.94}],
            },
            "gain": "-11.5dB",
            "score": rest(116) + C_TWEED_60 + rest(148),
        },
        # 21. Reeldeck Ampex ATR-102 — 30 IPS mastering Prophet-5 waltz chords purely in C
        {
            "name": "reeldeck_atr102_waltz",
            "patch": "reeldeck-atr102",
            "gain": "-10.5dB",
            "score": rest(116) + C_ATR_60 + rest(148),
        },
        # 22. Inline Celticpipes Zampogna — Southern Italian pastoral 3/4 twin-chanter duet purely in C
        {
            "name": "z108_celticpipes_zampogna",
            "patch": {
                "synth": {"layers": [{"type": "celticpipes", "celticpipes": {"kind": "zampogna", "ornament": 0.36, "pressure": 0.56, "drone": 0.46, "reed": 0.54, "hall": 0.42, "spread": 0.74}}], "amp": "14ms 0 1 260ms"},
            },
            "gain": "-14.0dB",
            "score": rest(116) + C_ZAMP_60 + rest(148),
        },
        # 23. Crisp MiniPops-7 air/hat waltz pulse purely in C 3/4
        {
            "name": "drumbox_minipops_waltz",
            "patch": "drumbox-minipops",
            "gain": "-8.0dB",
            "score": rest(116) + C_MP_60 + rest(148),
        },
        # 24. Reeldeck Portastudio — warm hushed 4-track cassette Juno halo purely in D valley
        {
            "name": "reeldeck_portastudio_valley",
            "patch": "reeldeck-portastudio",
            "gain": "-15.5dB",
            "score": rest(176) + "D2,A2/16b@0.54 Bb1,F2/16b@0.52 A1,E2/8b@0.50 " + rest(108),
        },
        # 25. Inline Celticpipes Smallpipes — intimate hushed Northumbrian chamber breath purely in D valley
        {
            "name": "z108_celticpipes_smallpipes",
            "patch": {
                "synth": {"layers": [{"type": "celticpipes", "celticpipes": {"kind": "smallpipes", "ornament": 0.32, "pressure": 0.40, "drone": 0.38, "reed": 0.42, "hall": 0.48, "spread": 0.72}}], "amp": "18ms 0 1 320ms"},
            },
            "gain": "-16.0dB",
            "score": rest(176) + "D4/4b@0.48 r/4b F4/4b@0.46 r/4b A4/4b@0.46 r/4b G4/4b@0.44 r/4b D4/4b@0.42 r/4b " + rest(108),
        },
        # 26. Inline Comboamp Twin Reverb — crystalline sparse Fender Blackface chimes purely in D valley
        {
            "name": "z108_comboamp_twin_valley",
            "patch": {
                "synth": {"layers": [{"type": "eguitar", "eguitar": {"kind": "jaguar", "pickup": 0.44, "mute": 0.0, "tone": 0.68, "pick": 0.42, "sustain": 0.80, "spread": 0.56}}], "amp": "8ms 0 1 300ms"},
                "fx": [{"type": "comboamp", "kind": "twin", "drive": 0.22, "tone": 0.68, "presence": 0.52, "cab": 0.82, "spread": 0.72, "mix": 0.92}],
            },
            "gain": "-15.5dB",
            "score": rest(176) + "r/4b A4/2b@0.44 r/6b F4/2b@0.42 r/6b E4/2b@0.42 r/6b D4/2b@0.40 r/6b A3/2b@0.38 r/4b " + rest(108),
        },
    ],
}

out_path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path("/tmp/lt/t2v21-probe/chirpers14-t2.yaml")
out_path.write_text(json.dumps(song, indent=2) + "\n")
print(f"Wrote {out_path} ({len(song['tracks'])} tracks, 324 beats)")
