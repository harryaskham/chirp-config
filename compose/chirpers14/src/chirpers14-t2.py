#!/usr/bin/env python3
"""chirpers14-t2 v22 generator — Soviet-Archipelago Odyssey — Eastbloc Synths, Archipelago Instruments, World Brass, Panboxes & Cab Sims (z112 pin 01b223ec).

Keeps chirpers14-t2's D-minor 6-movement 324-beat (4/4 -> 4/4 -> 3/4 -> 4/4 -> 4/4 -> 4/4,
tempo 76/114/126/92/114/76) A-B-C-D-B'-A' rondo while showcasing all 5 newly live z112 engines (all 25 modes):
- 15 new libguard-clean additive library patches:
  - panbox-* (x5: pn2, sl20, seektrem, hummingbird, wobulator)
  - eastbloc-* (x5: polivoks, aelita, ritm2, altair, yunost)
  - archipelago-* (x5: sasando, kacapi, hasapi, trung, gambang)
- 5 inline worldbrass modes (shofar, conch, carnyx, ophicleide, lur)
- 5 inline cabsim cabinets (greenback412, recto412, blue212, jensen112, ampeg810)
plus a TR-909 pocket in B/B', MiniPops-7 3/4 pulse in C, and hushed smooth D valley halo.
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
# D  : 176..216 (40b @ 92 bpm, 4/4 — hushed Conch/Yunost/Kacapi sanctuary valley)
# B' : 216..280 (64b @114 bpm, 4/4 — exact repeat of B)
# A' : 280..324 (44b @ 76 bpm, 4/4 — faithful reprise of A)

A_MEL_44 = (
    "D4/2b@0.82 F4/1b@0.78 G4/1b@0.80 A4/2b@0.84 C5/2b@0.80 "
    "A4/2b@0.82 G4/1b@0.76 F4/1b@0.78 D4/4b@0.80 "
    "F4/2b@0.82 G4/1b@0.78 A4/1b@0.82 Bb4/2b@0.84 A4/2b@0.80 "
    "G4/2b@0.80 F4/1b@0.76 E4/1b@0.78 D4/4b@0.82 "
    "D4/2b@0.84 F4/1b@0.80 A4/1b@0.84 C5/2b@0.86 D5/2b@0.84 "
    "A4/2b@0.82 G4/1b@0.78 F4/1b@0.78 "
)
A_MEL_52 = A_MEL_44 + "E4/2b@0.78 G4/2b@0.80 A4/4b@0.82 "

A_CHORD_44 = (
    "D3,A3,F4/4b@0.74 Bb2,F3,D4/4b@0.72 C3,G3,E4/4b@0.72 D3,A3,F4/4b@0.74 "
    "F3,C4,A4/4b@0.74 G3,D4,Bb4/4b@0.72 A2,E3,C4/4b@0.72 D3,A3,F4/4b@0.74 "
    "D3,A3,F4/4b@0.76 Bb2,F3,D4/4b@0.74 C3,G3,E4/4b@0.74 "
)
A_CHORD_52 = A_CHORD_44 + "A2,E3,C4/4b@0.72 D3,A3,F4/4b@0.74 "

A_ARP_44 = (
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
A_ARP_52 = A_ARP_44 + (
    "A2/1b@0.78 E3/1b@0.74 C4/1b@0.76 E3/1b@0.72 "
    "D3/1b@0.80 A3/1b@0.76 F4/1b@0.78 A3/1b@0.74 "
)

A_BASS_44 = "D1/4b@0.86 Bb1/4b@0.82 C2/4b@0.82 D1/4b@0.86 F1/4b@0.84 G1/4b@0.82 A1/4b@0.82 D1/4b@0.86 D1/4b@0.86 Bb1/4b@0.84 C2/4b@0.82 "
A_BASS_52 = A_BASS_44 + "A1/4b@0.82 D1/4b@0.86 "

# Section B (64 beats, exact repeat in B')
B_LEAD_64 = (
    "D4/0.5b@0.84 F4/0.5b@0.78 G4/0.5b@0.80 A4/0.5b@0.84 C5/0.5b@0.82 A4/0.5b@0.78 G4/0.5b@0.80 F4/0.5b@0.76 "
    "D4/0.5b@0.84 E4/0.5b@0.76 F4/0.5b@0.80 A4/0.5b@0.82 Bb4/0.5b@0.84 A4/0.5b@0.78 G4/0.5b@0.78 E4/0.5b@0.76 " * 8
)
B_RIFF_64 = (
    "D3/1b@0.84 A3/0.5b@0.78 D4/0.5b@0.80 F3/1b@0.82 C4/1b@0.78 "
    "G3/1b@0.82 Bb3/0.5b@0.78 A3/0.5b@0.78 E3/1b@0.80 A3/1b@0.82 " * 8
)
B_HOOK_64 = (
    "D4/1.5b@0.86 F4/0.5b@0.80 A4/1b@0.88 G4/1b@0.82 "
    "C5/1.5b@0.86 A4/0.5b@0.80 F4/1b@0.84 E4/1b@0.80 " * 8
)
B_STAB_64 = (
    "r/1b D4,F4,A4/0.5b@0.82 r/0.5b C4,E4,G4/0.5b@0.80 r/1.5b "
    "r/1b Bb3,D4,F4/0.5b@0.82 r/0.5b A3,C4,E4/0.5b@0.80 r/1.5b " * 8
)
B_CHORD_64 = (
    "D3,F3,A3/1b@0.86 D3,F3,A3/1b@0.76 Bb2,D3,F3/1b@0.84 Bb2,D3,F3/1b@0.74 "
    "C3,E3,G3/1b@0.84 C3,E3,G3/1b@0.74 A2,C#3,E3/1b@0.86 A2,C#3,E3/1b@0.76 " * 8
)
B_POWER_64 = (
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

# Section C (60 beats @ 126 bpm, 3/4 Archipelago-Altair pastoral waltz)
C_MEL_60 = (
    "D4/1b@0.80 F4/0.5b@0.74 G4/0.5b@0.76 A4/1b@0.82 "
    "Bb4/1b@0.80 A4/0.5b@0.74 G4/0.5b@0.76 F4/1b@0.78 "
    "E4/1b@0.78 G4/0.5b@0.74 F4/0.5b@0.76 D4/1b@0.80 "
    "C4/1b@0.78 E4/0.5b@0.74 G4/0.5b@0.76 A4/1b@0.80 " * 5
)
C_CHIME_60 = (
    "D3,F3,A3/1b@0.82 A3,D4,F4/0.5b@0.76 D4/0.5b@0.74 A3,D4,F4/1b@0.78 "
    "Bb2,D3,F3/1b@0.80 F3,Bb3,D4/0.5b@0.74 Bb3/0.5b@0.72 F3,Bb3,D4/1b@0.76 "
    "C3,E3,G3/1b@0.80 G3,C4,E4/0.5b@0.74 C4/0.5b@0.72 G3,C4,E4/1b@0.76 "
    "A2,C#3,E3/1b@0.82 E3,A3,C#4/0.5b@0.76 A3/0.5b@0.74 E3,A3,C#4/1b@0.78 " * 5
)
C_PAD_60 = (
    "D3,A3,F4/3b@0.76 Bb2,F3,D4/3b@0.74 C3,G3,E4/3b@0.74 A2,E3,C#4/3b@0.76 " * 5
)
C_HORN_60 = (
    "D4/3b@0.70 F4/3b@0.68 G4/3b@0.68 A4/3b@0.70 " * 5
)
C_MP_60 = (
    "C2,F#2/1b@0.80 F#2/0.5b@0.72 D2/0.5b@0.74 F#2/1b@0.76 " * 20
)

song = {
    "meta": {
        "artist": "The Chirpers",
        "album": "Demo Tape",
        "title": "Soviet-Archipelago Odyssey — Eastbloc Synths, Archipelago Instruments, World Brass, Panboxes & Cab Sims",
        "track": 2,
        "year": 2026,
        "genre": "Soviet-Archipelago Analog & Acoustic Rondo",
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
            {"type": "gain", "gain": "+2.2dB"},
            {"type": "limiter", "ceiling": "-1.2dB"},
        ]
    },
    "tracks": [
        # 1. Archipelago Sasando — Rote Island lontar-palm harp singing D-minor motif in A & A'
        {
            "name": "archipelago_sasando_motif",
            "patch": "archipelago-sasando",
            "gain": "-8.5dB",
            "score": A_MEL_52 + rest(228) + A_MEL_44,
        },
        # 2. Inline Worldbrass Lur — Nordic Bronze Age curved ceremonial horn duet in A & A'
        {
            "name": "z112_worldbrass_lur",
            "patch": {"synth": {"layers": [{"type": "worldbrass", "worldbrass": {"kind": "lur", "overblow": 0.56, "breath": 0.34, "buzz": 0.28, "bell": 0.64, "hall": 0.46, "spread": 0.74}}], "amp": "14ms 0 1 280ms"}},
            "gain": "-13.0dB",
            "score": A_MEL_52 + rest(228) + A_MEL_44,
        },
        # 3. Panbox PN-2 — 1990 Boss ping-pong Rhodes chords in A & A'
        {
            "name": "panbox_pn2_rhodes",
            "patch": "panbox-pn2",
            "gain": "-9.5dB",
            "score": A_CHORD_52 + rest(228) + A_CHORD_44,
        },
        # 4. Archipelago Kacapi — Sundanese carved boat zither arps in A, hushed D & A'
        {
            "name": "archipelago_kacapi_arp",
            "patch": "archipelago-kacapi",
            "gain": "-9.0dB",
            "score": (
                A_ARP_52
                + rest(124)
                + "D4/4b@0.40 r/4b F4/4b@0.42 r/4b A4/4b@0.40 r/4b G4/4b@0.38 r/4b D4/4b@0.38 r/4b "
                + rest(64)
                + A_ARP_44
            ),
        },
        # 5. Panbox Wobulator — Lovetone warm harmonic panner on ES-335 in A & A'
        {
            "name": "panbox_wobulator_es335",
            "patch": "panbox-wobulator",
            "gain": "-11.0dB",
            "score": A_CHORD_52 + rest(228) + A_CHORD_44,
        },
        # 6. Eastbloc Yunost-21 — Soviet cosmic polyphonic ensemble chords in A, hushed D & A'
        {
            "name": "eastbloc_yunost_pad",
            "patch": "eastbloc-yunost",
            "gain": "-13.0dB",
            "score": A_CHORD_52 + rest(124) + "D3,A3,F4/20b@0.34 Bb2,F3,D4/20b@0.32 " + rest(64) + A_CHORD_44,
        },
        # 7. Inline Cabsim Jensen 1x12 — 1965 Fender Deluxe clean Strat arps in A & A'
        {
            "name": "z112_cabsim_jensen112",
            "patch": {
                "synth": {"layers": [{"type": "eguitar", "eguitar": {"kind": "strat", "pickup": 0.38, "mute": 0.06, "tone": 0.70, "pick": 0.56, "sustain": 0.72, "spread": 0.54}}], "amp": "4ms 0 1 220ms"},
                "fx": [{"type": "cabsim", "kind": "jensen112", "mic_pos": 0.62, "cone_drive": 0.32, "air": 0.44, "res": 0.60, "spread": 0.70, "mix": 0.94}],
            },
            "gain": "-10.5dB",
            "score": A_ARP_52 + rest(228) + A_ARP_44,
        },
        # 8. Eastbloc Ritm-2 — Kirov warm lyrical sub-bass in A & A'
        {
            "name": "eastbloc_ritm2_sub",
            "patch": "eastbloc-ritm2",
            "gain": "-10.5dB",
            "score": A_BASS_52 + rest(228) + A_BASS_44,
        },
        # 9. Inline Worldbrass Ophicleide — 19th-c. keyed conical bass horn in A, B, B' & A'
        {
            "name": "z112_worldbrass_ophicleide",
            "patch": {"synth": {"layers": [{"type": "worldbrass", "worldbrass": {"kind": "ophicleide", "overblow": 0.48, "breath": 0.30, "buzz": 0.34, "bell": 0.58, "hall": 0.40, "spread": 0.68}}], "amp": "10ms 0 1 240ms"}},
            "gain": "-11.5dB",
            "score": A_BASS_52 + B_BASS_64 + rest(100) + B_BASS_64 + A_BASS_44,
        },
        # 10. Inline Cabsim Ampeg 8x10 — 1969 SVT sealed bass cabinet on P-Bass in A, B, B' & A'
        {
            "name": "z112_cabsim_ampeg810",
            "patch": {
                "synth": {"layers": [{"type": "ebass", "ebass": {"kind": "pbass"}}], "amp": "4ms 0 1 220ms"},
                "fx": [{"type": "cabsim", "kind": "ampeg810", "mic_pos": 0.54, "cone_drive": 0.42, "air": 0.34, "res": 0.66, "spread": 0.58, "mix": 0.94}],
            },
            "gain": "-6.0dB",
            "score": A_BASS_52 + B_BASS_64 + rest(100) + B_BASS_64 + A_BASS_44,
        },
        # 11. Eastbloc Polivoks — 1982 Formanta snarling op-amp lead in B & exact B'
        {
            "name": "eastbloc_polivoks_lead",
            "patch": "eastbloc-polivoks",
            "gain": "-11.0dB",
            "score": rest(52) + B_LEAD_64 + rest(100) + B_LEAD_64 + rest(44),
        },
        # 12. Eastbloc Aelita — 1986 Murom 3-VCO massive unison riff in B & exact B'
        {
            "name": "eastbloc_aelita_riff",
            "patch": "eastbloc-aelita",
            "gain": "-11.5dB",
            "score": rest(52) + B_RIFF_64 + rest(100) + B_RIFF_64 + rest(44),
        },
        # 13. Inline Worldbrass Carnyx — Celtic Iron Age bronze boar war-horn hook in B & exact B'
        {
            "name": "z112_worldbrass_carnyx",
            "patch": {"synth": {"layers": [{"type": "worldbrass", "worldbrass": {"kind": "carnyx", "overblow": 0.72, "breath": 0.38, "buzz": 0.46, "bell": 0.70, "hall": 0.38, "spread": 0.74}}], "amp": "8ms 0 1 200ms"}},
            "gain": "-13.0dB",
            "score": rest(52) + B_HOOK_64 + rest(100) + B_HOOK_64 + rest(44),
        },
        # 14. Inline Worldbrass Shofar — ancient ceremonial ram's horn stabs in B & exact B'
        {
            "name": "z112_worldbrass_shofar",
            "patch": {"synth": {"layers": [{"type": "worldbrass", "worldbrass": {"kind": "shofar", "overblow": 0.76, "breath": 0.36, "buzz": 0.40, "bell": 0.72, "hall": 0.36, "spread": 0.74}}], "amp": "8ms 0 1 180ms"}},
            "gain": "-14.0dB",
            "score": rest(52) + B_STAB_64 + rest(100) + B_STAB_64 + rest(44),
        },
        # 15. Archipelago Hasapi — Toba Batak slender carved boat-lute hook in B & exact B'
        {
            "name": "archipelago_hasapi_hook",
            "patch": "archipelago-hasapi",
            "gain": "-9.5dB",
            "score": rest(52) + B_HOOK_64 + rest(100) + B_HOOK_64 + rest(44),
        },
        # 16. Panbox SL-20 — Boss split-band rhythmic harmonic slicer pad in B & exact B'
        {
            "name": "panbox_sl20_slicer",
            "patch": "panbox-sl20",
            "gain": "-11.5dB",
            "score": rest(52) + B_CHORD_64 + rest(100) + B_CHORD_64 + rest(44),
        },
        # 17. Panbox Hummingbird — Vox Repeat Percussion razor chopper Jaguar in B & exact B'
        {
            "name": "panbox_hummingbird_chop",
            "patch": "panbox-hummingbird",
            "gain": "-11.5dB",
            "score": rest(52) + B_STAB_64 + rest(100) + B_STAB_64 + rest(44),
        },
        # 18. Inline Cabsim Greenback 4x12 — 1968 Marshall 1960A Les Paul drive in B & exact B'
        {
            "name": "z112_cabsim_greenback412",
            "patch": {
                "synth": {"layers": [{"type": "eguitar", "eguitar": {"kind": "lespaul", "pickup": 0.72, "mute": 0.14, "tone": 0.74, "pick": 0.70, "sustain": 0.70, "spread": 0.54}}], "amp": "3ms 0 1 180ms"},
                "fx": [{"type": "cabsim", "kind": "greenback412", "mic_pos": 0.68, "cone_drive": 0.56, "air": 0.38, "res": 0.64, "spread": 0.72, "mix": 0.94}],
            },
            "gain": "-11.0dB",
            "score": rest(52) + B_CHORD_64 + rest(100) + B_CHORD_64 + rest(44),
        },
        # 19. Inline Cabsim Recto 4x12 — 1995 Mesa Vintage 30 power-chords in B & exact B'
        {
            "name": "z112_cabsim_recto412",
            "patch": {
                "synth": {"layers": [{"type": "eguitar", "eguitar": {"kind": "jaguar", "pickup": 0.74, "mute": 0.16, "tone": 0.76, "pick": 0.74, "sustain": 0.64, "spread": 0.54}}], "amp": "3ms 0 1 170ms"},
                "fx": [{"type": "cabsim", "kind": "recto412", "mic_pos": 0.72, "cone_drive": 0.60, "air": 0.34, "res": 0.62, "spread": 0.74, "mix": 0.94}],
            },
            "gain": "-11.0dB",
            "score": rest(52) + B_POWER_64 + rest(100) + B_POWER_64 + rest(44),
        },
        # 20. TR-909 pocket purely in B & exact B'
        {
            "name": "drumbox_tr909_pocket",
            "patch": {"synth": {"layers": [{"type": "drumbox", "drumbox": {"kind": "tr909"}}], "amp": "1ms 0 1 140ms"}},
            "gain": "-5.5dB",
            "score": rest(52) + B_909_64 + rest(100) + B_909_64 + rest(44),
        },
        # 21. Archipelago Trung — Vietnamese Highland bamboo tube xylophone purely in C 3/4 waltz
        {
            "name": "archipelago_trung_waltz",
            "patch": "archipelago-trung",
            "gain": "-9.0dB",
            "score": rest(116) + C_MEL_60 + rest(148),
        },
        # 22. Archipelago Gambang — Javanese teak-wood trough xylophone purely in C 3/4 waltz
        {
            "name": "archipelago_gambang_waltz",
            "patch": "archipelago-gambang",
            "gain": "-9.0dB",
            "score": rest(116) + C_CHIME_60 + rest(148),
        },
        # 23. Eastbloc Altair-231 — 1986 Estradin prog-rock analog chords purely in C 3/4 waltz
        {
            "name": "eastbloc_altair_waltz",
            "patch": "eastbloc-altair",
            "gain": "-11.5dB",
            "score": rest(116) + C_PAD_60 + rest(148),
        },
        # 24. Panbox Seek-Trem — 8-step analog sequencer Telecaster purely in C 3/4 waltz
        {
            "name": "panbox_seektrem_waltz",
            "patch": "panbox-seektrem",
            "gain": "-10.5dB",
            "score": rest(116) + C_CHIME_60 + rest(148),
        },
        # 25. Inline Cabsim Blue 2x12 — 1963 Vox Alnico Blue sparkling guitar chime purely in C 3/4
        {
            "name": "z112_cabsim_blue212",
            "patch": {
                "synth": {"layers": [{"type": "eguitar", "eguitar": {"kind": "tele", "pickup": 0.64, "mute": 0.08, "tone": 0.78, "pick": 0.64, "sustain": 0.70, "spread": 0.56}}], "amp": "4ms 0 1 220ms"},
                "fx": [{"type": "cabsim", "kind": "blue212", "mic_pos": 0.68, "cone_drive": 0.36, "air": 0.48, "res": 0.60, "spread": 0.74, "mix": 0.94}],
            },
            "gain": "-10.5dB",
            "score": rest(116) + C_MEL_60 + rest(148),
        },
        # 26. Inline Worldbrass Conch — Pacific/Andean Triton sea-shell pututu horn in C & hushed D
        {
            "name": "z112_worldbrass_conch",
            "patch": {"synth": {"layers": [{"type": "worldbrass", "worldbrass": {"kind": "conch", "overblow": 0.44, "breath": 0.42, "buzz": 0.24, "bell": 0.56, "hall": 0.52, "spread": 0.74}}], "amp": "22ms 0 1 320ms"}},
            "gain": "-13.5dB",
            "score": rest(116) + C_HORN_60 + "D3/10b@0.38 r/10b F3/10b@0.36 r/10b " + rest(108),
        },
        # 27. MiniPops-7 3/4 air pulse purely in C
        {
            "name": "drumbox_minipops_3_4",
            "patch": {"synth": {"layers": [{"type": "drumbox", "drumbox": {"kind": "minipops"}}], "amp": "2ms 0 1 160ms"}},
            "gain": "-8.5dB",
            "score": rest(116) + C_MP_60 + rest(148),
        },
        # 28. Hushed D-minor smooth zero-tremulant sine sanctuary valley purely in D (176..216b @ 92 bpm)
        {
            "name": "valley_sanctuary_sine",
            "patch": {"synth": {"layers": ["sine"], "amp": "90ms 0 1 600ms"}},
            "gain": "-15.5dB",
            "score": rest(176) + "D2,A2/20b@0.52 Bb1,F2/20b@0.48 " + rest(108),
        },
    ],
}

out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path("/tmp/lt/t2v22-probe/chirpers14-t2.yaml")
out.write_text(json.dumps(song, indent=2) + "\n")
print(f"Wrote {out} ({len(song['tracks'])} tracks, 324 beats)")
