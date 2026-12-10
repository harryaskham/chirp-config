#!/usr/bin/env python3
"""chirpers14-t2 v23 generator — D-Minor Mediterranean Harpsichord & Studio Limiter Odyssey (live z115 pin efd14ad5).

Keeps chirpers14-t2's signature D-minor 6-movement 324-beat (76/114/126/92/114/76 bpm)
A-B-C-D-B'-A' rondo while upgrading from z112 to all 20 live z115 modes:
- medstring-* x5 patches (portuguesa, laud, battente, lavta, tzouras)
- limitbox-* x5 patches (rs124, altec436, stalevel, compex, la3a)
- dibox-* x5 patches (countryman, radialj48, reddi, noble, fishman)
- earlykeys-* x5 patches (virginal, muselar, lautenwerck, tangentpiano, clavicytherium)
plus TR-909 pocket through Compex in B/B', MiniPops-7 3/4 pulse in C, and hushed smooth D valley halo.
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
B_POWER_64 = "D3,A3/1.5b@0.84 F3,C4/0.5b@0.78 G3,D4/1b@0.82 A3,E4/1b@0.80 " * 16
B_BASS_64 = (
    "D1/1b@0.88 D2/0.5b@0.80 A1/0.5b@0.84 Bb1/1b@0.86 F1/1b@0.84 "
    "C2/1b@0.86 G1/0.5b@0.82 A1/0.5b@0.82 A1/1b@0.86 E1/1b@0.84 " * 8
)
B_909_64 = (
    "C2,F#2/0.5b@0.88 F#2/0.5b@0.74 D2,F#2/0.5b@0.84 F#2/0.5b@0.78 "
    "C2,F#2/0.5b@0.86 C2,F#2/0.5b@0.78 D2,A#2/0.5b@0.88 F#2/0.5b@0.78 " * 16
)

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
C_PAD_60 = "D3,A3,F4/3b@0.76 Bb2,F3,D4/3b@0.74 C3,G3,E4/3b@0.74 A2,E3,C#4/3b@0.76 " * 5
C_MP_60 = "C2,F#2/1b@0.80 F#2/0.5b@0.72 D2/0.5b@0.74 F#2/0.76 " * 20
# Fix missing unit on F#2/0.76 -> F#2/0.5b@0.76!
C_MP_60 = "C2,F#2/1b@0.80 F#2/0.5b@0.72 D2/0.5b@0.74 F#2/0.5b@0.76 r/0.5b " * 20

song = {
    "meta": {
        "artist": "The Chirpers",
        "album": "Demo Tape",
        "title": "D-Minor Mediterranean Harpsichord & Studio Limiter Odyssey — Medstrings, Early Keys, Studio Limiters & Active DIs",
        "track": 2,
        "year": 2026,
        "genre": "Mediterranean Plucked, Early Keyboard & Studio Hardware Rondo",
    },
    "tempo": [
        {"at": "0b", "bpm": 76, "meter": "4/4"},
        {"at": "52b", "bpm": 114, "meter": "4/4"},
        {"at": "116b", "bpm": 126, "meter": "3/4"},
        {"at": "176b", "bpm": 92, "meter": "4/4"},
        {"at": "216b", "bpm": 114, "meter": "4/4"},
        {"at": "280b", "bpm": 76, "meter": "4/4"},
    ],
    "tail": "3.0s",
    "master": {
        "fx": [
            {"type": "gain", "gain": "+2.2dB"},
            {"type": "limiter", "ceiling": "-1.2dB"},
        ]
    },
    "tracks": [
        # 1. Medstring Portuguesa — Lisbon fado 12-string motif in A & A'
        {"name": "medstring_portuguesa_motif", "patch": "medstring-portuguesa", "gain": "-8.0dB", "score": A_MEL_52 + rest(228) + A_MEL_44},
        # 2. Earlykeys Clavicytherium — upright baroque harpsichord filigree in A & A'
        {"name": "earlykeys_clavicytherium_a", "patch": "earlykeys-clavicytherium", "gain": "-10.5dB", "score": A_MEL_52 + rest(228) + A_MEL_44},
        # 3. Dibox Fishman — acoustic body-imaging DI arps in A & A'
        {"name": "dibox_fishman_arp", "patch": "dibox-fishman", "gain": "-9.5dB", "score": A_ARP_52 + rest(228) + A_ARP_44},
        # 4. Limitbox RS124 — Abbey Road vari-mu warm chord bed in A & A'
        {"name": "limitbox_rs124_chords", "patch": "limitbox-rs124", "gain": "-10.5dB", "score": A_CHORD_52 + rest(228) + A_CHORD_44},
        # 5. Dibox Noble — warm dual-tube bass & chord DI in A, B, B' & A'
        {"name": "dibox_noble_foundation", "patch": "dibox-noble", "gain": "-9.5dB", "score": A_BASS_52 + B_BASS_64 + rest(100) + B_BASS_64 + A_BASS_44},
        # 6. Dibox REDDI — 6N1P tube P-Bass foundation in A, B, B' & A'
        {"name": "dibox_reddi_bass", "patch": "dibox-reddi", "gain": "-8.0dB", "score": A_BASS_52 + B_BASS_64 + rest(100) + B_BASS_64 + A_BASS_44},
        # 7. Limitbox Sta-Level — velvet tube leveling glue in A & A'
        {"name": "limitbox_stalevel_pad", "patch": "limitbox-stalevel", "gain": "-12.0dB", "score": A_CHORD_52 + rest(228) + A_CHORD_44},
        # 8. Medstring Tzouras — snappy Greek bouzouki lead in B & exact B'
        {"name": "medstring_tzouras_lead", "patch": "medstring-tzouras", "gain": "-9.0dB", "score": rest(52) + B_LEAD_64 + rest(100) + B_LEAD_64 + rest(44)},
        # 9. Medstring Battente — Calabrian driving folk-guitar riff in B & exact B'
        {"name": "medstring_battente_riff", "patch": "medstring-battente", "gain": "-9.5dB", "score": rest(52) + B_RIFF_64 + rest(100) + B_RIFF_64 + rest(44)},
        # 10. Earlykeys Virginal — crisp Flemish plucked hook in B & exact B'
        {"name": "earlykeys_virginal_hook", "patch": "earlykeys-virginal", "gain": "-9.5dB", "score": rest(52) + B_HOOK_64 + rest(100) + B_HOOK_64 + rest(44)},
        # 11. Earlykeys Tangentpiano — sparkling hammered stabs in B & exact B'
        {"name": "earlykeys_tangentpiano_stab", "patch": "earlykeys-tangentpiano", "gain": "-10.5dB", "score": rest(52) + B_STAB_64 + rest(100) + B_STAB_64 + rest(44)},
        # 12. Dibox Countryman — tight JFET active DI chords in B & exact B'
        {"name": "dibox_countryman_chords", "patch": "dibox-countryman", "gain": "-10.5dB", "score": rest(52) + B_CHORD_64 + rest(100) + B_CHORD_64 + rest(44)},
        # 13. Dibox Radial J48 — clean 48V phantom DI power-chords in B & exact B'
        {"name": "dibox_radialj48_power", "patch": "dibox-radialj48", "gain": "-10.5dB", "score": rest(52) + B_POWER_64 + rest(100) + B_POWER_64 + rest(44)},
        # 14. Limitbox Altec 436B — British Beatle-era pumping crunch in B & exact B'
        {"name": "limitbox_altec436_crunch", "patch": "limitbox-altec436", "gain": "-11.0dB", "score": rest(52) + B_CHORD_64 + rest(100) + B_CHORD_64 + rest(44)},
        # 15. Limitbox Compex — slamming 1974 FET drum-bus punch on TR-909 pocket in B & exact B'
        {
            "name": "limitbox_compex_tr909",
            "patch": {
                "synth": {"layers": [{"type": "drumbox", "drumbox": {"kind": "tr909"}}], "amp": "1ms 0 1 140ms"},
                "fx": [{"type": "limitbox", "kind": "compex", "drive": 0.68, "release": 0.34, "tone": 0.72, "iron": 0.70, "spread": 0.44, "mix": 0.88}],
            },
            "gain": "-5.5dB",
            "score": rest(52) + B_909_64 + rest(100) + B_909_64 + rest(44),
        },
        # 16. Medstring Laud — Iberian 12-string pastoral waltz melody purely in C 3/4
        {"name": "medstring_laud_waltz", "patch": "medstring-laud", "gain": "-8.5dB", "score": rest(116) + C_MEL_60 + rest(148)},
        # 17. Medstring Lavta — Aegean Ottoman lute counter-chime purely in C 3/4
        {"name": "medstring_lavta_waltz", "patch": "medstring-lavta", "gain": "-9.0dB", "score": rest(116) + C_CHIME_60 + rest(148)},
        # 18. Earlykeys Muselar — hollow Flemish harpsichord waltz chords purely in C 3/4
        {"name": "earlykeys_muselar_waltz", "patch": "earlykeys-muselar", "gain": "-10.0dB", "score": rest(116) + C_CHIME_60 + rest(148)},
        # 19. Earlykeys Lautenwerck — gut-strung lute-harpsichord pad in C & hushed D whispers
        {
            "name": "earlykeys_lautenwerck_cd",
            "patch": "earlykeys-lautenwerck",
            "gain": "-10.0dB",
            "score": rest(116) + C_PAD_60 + "D4/4b@0.24 r/4b F4/4b@0.26 r/4b A4/4b@0.24 r/4b G4/4b@0.22 r/4b D4/4b@0.22 r/4b " + rest(108),
        },
        # 20. Limitbox LA-3A — solid-state electro-luminescent leveling pad purely in C 3/4
        {"name": "limitbox_la3a_waltz", "patch": "limitbox-la3a", "gain": "-11.0dB", "score": rest(116) + C_PAD_60 + rest(148)},
        # 21. MiniPops-7 3/4 air pulse purely in C
        {
            "name": "drumbox_minipops_3_4",
            "patch": {"synth": {"layers": [{"type": "drumbox", "drumbox": {"kind": "minipops"}}], "amp": "2ms 0 1 160ms"}},
            "gain": "-8.5dB",
            "score": rest(116) + C_MP_60 + rest(148),
        },
        # 22. Hushed D-minor smooth zero-tremulant sine sanctuary valley purely in D (176..216b @ 92 bpm)
        {
            "name": "valley_sanctuary_sine",
            "patch": {"synth": {"layers": ["sine"], "amp": "90ms 0 1 600ms"}},
            "gain": "-18.0dB",
            "score": rest(176) + "D2,A2/20b@0.48 Bb1,F2/20b@0.44 " + rest(108),
        },
    ],
}

out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path("/tmp/lt/t2v23-probe/chirpers14-t2.yaml")
out.write_text(json.dumps(song, indent=2) + "\n")
print(f"Wrote {out} ({len(song['tracks'])} tracks, 324 beats)")
