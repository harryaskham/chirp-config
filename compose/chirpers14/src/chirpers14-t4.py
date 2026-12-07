#!/usr/bin/env python3
"""Generate chirpers14-t4 v3: 'Analog Monosynths, Console Iron, 8-Bit SID & Timewarp' (z87).

Keeps chirpers14-t4's distinct Eb Mixolydian / C Dorian 6/8 + 4/4 groove world while showcasing
all 4 newly live z87 engines (monosynth, console, sid, timewarp):
- 10 new libguard-clean additive library patches strictly in monosynth-* (x5) and console-* (x5);
- Inline sid (sid6581, sid8580, pokey, vrc6, ay8910) and timewarp (halftime, reverse, double, melt).
"""
import json, pathlib

OUT = pathlib.Path.home() / ".config" / "chirp" / "songs" / "chirpers14-t4.yaml"


def rest(beats):
    out = []
    n = beats
    while n >= 4:
        out.append("r/4b")
        n -= 4
    if n > 0:
        out.append(f"r/{n}b")
    return " ".join(out) + (" " if out else "")


# 360 beats (~213 s) in Eb Mixolydian / C Dorian across 5 z87 movements:
# S1 (0..60b,    88 bpm, 6/8): Neve 1073 Analog Pad, Taurus Pedals, Pultec Upright, EMI Flute & Reverse Timewarp
# S2 (60..140b, 124 bpm, 4/4): Minimoog Model D, ARP Odyssey Hard-Sync, SSL Drums, API Clavinet & C64 SID 6581 Electro
# S3 (140..200b, 78 bpm, 6/8): Swung Nocturne — VCS3 Diode Ladder, Pultec Upright, Halftime/Melt Timewarp & EMI Flute
# S4 (200..280b,144 bpm, 4/4): High-Drive Pro-One Filter-FM, VRC6/POKEY/AY8910 8-Bit Arcade, Double Timewarp & SSL/API Punch
# S5 (280..360b,124->72 bpm, 4/4->6/8): Full z87 Summit -> Taurus, Neve, EMI Flute & Melt 6/8 Dawn Coda

tracks = [
    # 1. Console Neve 1073 warm Marinair iron pad (S1, S5)
    {
        "name": "console_neve",
        "patch": "console-neve",
        "gain": "-8.5dB",
        "score": (
            "Eb3,G3,Bb3,Db4/12b@0.74 Db3,F3,Ab3,C4/12b@0.72 C3,Eb3,G3,Bb3/12b@0.74 "
            "Bb2,D3,F3,Ab3/12b@0.72 Eb3,G3,Bb3,Db4/12b@0.74 "
            + rest(220)
            + "Eb3,G3,Bb3,Db4/8b@0.76 Db3,F3,Ab3,C4/8b@0.74 C3,Eb3,G3,Bb3/8b@0.76 Bb2,D3,F3,Ab3/8b@0.74 "
            "Ab2,C3,Eb3,G3/8b@0.76 Bb2,D3,F3,Ab3/4b@0.74 "
            "Eb3,G3,Bb3,Db4/12b@0.70 Db3,F3,Ab3,C4/12b@0.66 Eb3,G3,Bb3,Db4/12b@0.58"
        ),
    },
    # 2. Monosynth Moog Taurus I seismic sub-bass pedals (S1, S3, S5 coda)
    {
        "name": "monosynth_taurus",
        "patch": "monosynth-taurus",
        "gain": "-9.5dB",
        "score": (
            "Eb1/12b@0.78 Db1/12b@0.76 C1/12b@0.76 Bb0/12b@0.74 Eb1/12b@0.78 "
            + rest(80)
            + "C1/12b@0.76 Ab0/12b@0.74 Bb0/12b@0.76 G0/12b@0.74 C1/12b@0.76 "
            + rest(124)
            + "Eb1/12b@0.74 Db1/12b@0.70 Eb1/12b@0.62"
        ),
    },
    # 3. Console Pultec EQP-1A low-end-trick upright bass (S1, S3)
    {
        "name": "console_pultec",
        "patch": "console-pultec",
        "gain": "-7.5dB",
        "score": (
            "Eb2/6b@0.82 Bb2/6b@0.78 Db2/6b@0.80 Ab2/6b@0.76 C2/6b@0.80 G2/6b@0.76 "
            "Bb1/6b@0.78 F2/6b@0.74 Eb2/12b@0.80 "
            + rest(80)
            + "C2/3b@0.84 r/1.5b Eb2/1.5b@0.80 G2/3b@0.82 Bb2/3b@0.80 "
            "Ab1/3b@0.82 r/1.5b C2/1.5b@0.80 Eb2/3b@0.82 G2/3b@0.80 "
            "Bb1/3b@0.84 r/1.5b D2/1.5b@0.80 F2/3b@0.82 Ab2/3b@0.80 "
            "G1/3b@0.82 r/1.5b Bb1/1.5b@0.78 D2/3b@0.80 F2/3b@0.78 "
            "C2/6b@0.82 G2/6b@0.76 "
            + rest(160)
        ),
    },
    # 4. Console EMI TG12345 Abbey Road germanium concert flute (S1, S3, S5 coda)
    {
        "name": "console_emi",
        "patch": "console-emi",
        "gain": "-5.0dB",
        "score": (
            rest(6)
            + "Eb5/3b@0.80 G5/1.5b@0.78 Bb5/1.5b@0.82 Db6/3b@0.84 C6/3b@0.80 "
            "Bb5/3b@0.76 Ab5/1.5b@0.74 G5/1.5b@0.74 Eb5/6b@0.72 "
            "F5/3b@0.76 G5/1.5b@0.78 Bb5/1.5b@0.80 C6/3b@0.82 Bb5/3b@0.78 "
            "Ab5/3b@0.76 G5/3b@0.74 Eb5/6b@0.70 r/6b "
            + rest(80)
            + "C5/3b@0.80 Bb4/1.5b@0.78 G4/1.5b@0.78 Ab4/3b@0.80 G4/3b@0.78 "
            "F4/3b@0.76 G4/1.5b@0.78 Bb4/1.5b@0.80 C5/6b@0.82 "
            "Db5/3b@0.82 C5/1.5b@0.80 Bb4/1.5b@0.78 G4/3b@0.78 F4/3b@0.76 "
            "Eb4/3b@0.76 G4/3b@0.78 C5/6b@0.76 r/12b "
            + rest(124)
            + "Eb5/3b@0.76 Db5/1.5b@0.74 C5/1.5b@0.76 Bb4/3b@0.74 G4/3b@0.72 "
            "Ab4/3b@0.70 G4/3b@0.68 Eb4/6b@0.64 Bb4/3b@0.66 G4/3b@0.62 Eb4/6b@0.56"
        ),
    },
    # 5. Monosynth Minimoog Model D 3-VCO funk/electro bass (S2, S4, S5)
    {
        "name": "monosynth_minimoog",
        "patch": "monosynth-minimoog",
        "gain": "-5.5dB",
        "score": (
            rest(60)
            + (
                "Eb2/1b@0.88 r/0.5b Eb2/0.5b@0.82 G2/1b@0.84 Bb2/1b@0.86 "
                "Db2/1b@0.86 r/0.5b Db2/0.5b@0.80 F2/1b@0.82 Ab2/1b@0.84 "
                "C2/1b@0.86 r/0.5b C2/0.5b@0.80 Eb2/1b@0.82 G2/1b@0.84 "
                "Bb1/1b@0.88 D2/1b@0.84 F2/1b@0.86 Bb2/1b@0.88 "
                * 5
            )
            + rest(60)
            + (
                "C2/1b@0.88 r/0.5b C2/0.5b@0.82 Eb2/1b@0.84 G2/1b@0.86 "
                "Ab1/1b@0.86 r/0.5b Ab1/0.5b@0.80 C2/1b@0.82 Eb2/1b@0.84 "
                "Bb1/1b@0.86 r/0.5b Bb1/0.5b@0.80 D2/1b@0.82 F2/1b@0.84 "
                "Eb2/1b@0.88 G2/1b@0.84 Bb2/1b@0.86 Db3/1b@0.88 "
                * 5
            )
            + (
                "Eb2/1b@0.88 r/0.5b Eb2/0.5b@0.82 G2/1b@0.84 Bb2/1b@0.86 "
                "Db2/1b@0.86 r/0.5b Db2/0.5b@0.80 F2/1b@0.82 Ab2/1b@0.84 "
                "C2/1b@0.86 r/0.5b C2/0.5b@0.80 Eb2/1b@0.82 G2/1b@0.84 "
                "Bb1/1b@0.88 D2/1b@0.84 F2/1b@0.86 Bb2/1b@0.88 "
                * 2
            )
            + "Eb2/4b@0.84 Db2/4b@0.78 Bb1/4b@0.74 "
            + rest(36)
        ),
    },
    # 6. Monosynth ARP Odyssey hard-oscillator sync screaming lead (S2, S5)
    {
        "name": "monosynth_odyssey",
        "patch": "monosynth-odyssey",
        "gain": "-7.5dB",
        "score": (
            rest(68)
            + (
                "Eb4/0.5b@0.84 F4/0.5b@0.80 G4/1b@0.86 Bb4/1b@0.88 Db5/1b@0.86 "
                "C5/0.5b@0.82 Bb4/0.5b@0.80 G4/1b@0.82 F4/2b@0.80 "
                "Ab4/1b@0.84 G4/0.5b@0.82 F4/0.5b@0.80 Eb4/1b@0.82 F4/1b@0.84 "
                "Bb4/2b@0.88 Ab4/1b@0.84 G4/1b@0.82 "
                * 4
            )
            + rest(148)
            + (
                "Eb4/0.5b@0.84 F4/0.5b@0.80 G4/1b@0.86 Bb4/1b@0.88 Db5/1b@0.86 "
                "C5/0.5b@0.82 Bb4/0.5b@0.80 G4/1b@0.82 F4/2b@0.80 "
                "Ab4/1b@0.84 G4/0.5b@0.82 F4/0.5b@0.80 Eb4/1b@0.82 F4/1b@0.84 "
                "Bb4/2b@0.88 Ab4/1b@0.84 G4/1b@0.82 "
                * 2
            )
            + "Eb5/4b@0.84 Db5/4b@0.78 Bb4/4b@0.74 "
            + rest(36)
        ),
    },
    # 7. Monosynth EMS VCS3 diode-ladder & ring-mod nocturnal cloud (S3)
    {
        "name": "monosynth_vcs3",
        "patch": "monosynth-vcs3",
        "gain": "-10.5dB",
        "score": (
            rest(140)
            + "C3,G3/12b@0.76 Ab2,Eb3/12b@0.74 Bb2,F3/12b@0.76 G2,D3/12b@0.74 C3,G3/12b@0.74 "
            + rest(160)
        ),
    },
    # 8. Monosynth Sequential Pro-One CEM3340 audio-rate filter-FM snarl (S4, S5)
    {
        "name": "monosynth_proone",
        "patch": "monosynth-proone",
        "gain": "-7.0dB",
        "score": (
            rest(200)
            + (
                "C4/0.5b@0.84 Bb3/0.5b@0.80 G3/1b@0.86 F3/1b@0.84 Eb3/1b@0.84 "
                "F3/0.5b@0.82 G3/0.5b@0.80 Bb3/1b@0.86 C4/2b@0.88 "
                "Db4/1b@0.86 C4/0.5b@0.84 Bb3/0.5b@0.82 G3/1b@0.84 F3/1b@0.82 "
                "Eb3/2b@0.82 G3/1b@0.84 Bb3/1b@0.86 "
                * 5
            )
            + rest(80)
        ),
    },
    # 9. Console SSL 4000E punchy VCA electronic drums (S2, S4, S5)
    {
        "name": "console_ssl",
        "patch": "console-ssl",
        "gain": "-6.0dB",
        "score": (
            rest(60)
            + ("Eb2/1b@0.84 r/1b Bb2/0.5b@0.76 r/1.5b " * 20)
            + rest(60)
            + ("C2/1b@0.86 r/0.5b G2/0.5b@0.78 C3/1b@0.80 r/1b " * 20)
            + ("Eb2/1b@0.86 r/1b Bb2/0.5b@0.78 r/1.5b " * 11)
            + rest(36)
        ),
    },
    # 10. Console API 2520/550A forward-midrange clavinet funk stabs (S2, S4, S5)
    {
        "name": "console_api",
        "patch": "console-api",
        "gain": "-6.0dB",
        "score": (
            rest(60)
            + (
                "Eb3,G3,Bb3/2b@0.80 r/2b Db3,F3,Ab3/2b@0.78 r/2b C3,Eb3,G3/2b@0.80 r/2b Bb2,D3,F3/2b@0.78 r/2b "
                * 5
            )
            + rest(60)
            + (
                "C3,Eb3,G3/2b@0.82 r/2b Ab2,C3,Eb3/2b@0.80 r/2b Bb2,D3,F3/2b@0.82 r/2b Eb3,G3,Bb3/2b@0.80 r/2b "
                * 5
            )
            + (
                "Eb3,G3,Bb3/2b@0.82 r/2b Db3,F3,Ab3/2b@0.80 r/2b C3,Eb3,G3/2b@0.82 r/2b Bb2,D3,F3/2b@0.80 r/2b "
                * 2
            )
            + "Eb3,G3,Bb3/4b@0.78 Db3,F3,Ab3/4b@0.74 Bb2,D3,F3/4b@0.70 "
            + rest(36)
        ),
    },
    # 11. Inline z87 SID 6581 C64 PAL arpeggio synth (S2, S5)
    {
        "name": "z87_sid6581",
        "patch": {
            "synth": {
                "lfo": {"pw": {"wave": "tri", "rate": 0.65}},
                "layers": [
                    {
                        "type": "sid",
                        "sid": {
                            "kind": "sid6581",
                            "cutoff": 0.78,
                            "pw": {"value": 0.48, "mod": [{"src": "lfo.pw", "amount": 0.34}]},
                            "ring": 0.25,
                            "res": 0.45,
                            "arp": 0.85,
                            "grit": 0.40,
                        },
                    }
                ],
                "amp": "4ms 0 1 120ms",
            },
            "fx": [{"type": "reflect", "kind": "tiled", "size": 0.40, "damp": 0.38, "mix": 0.22}],
        },
        "gain": "-9.5dB",
        "score": (
            rest(76)
            + (
                "Eb4/2b@0.78 Db4/2b@0.76 C4/2b@0.78 Bb3/2b@0.76 "
                * 8
            )
            + rest(140)
            + ("Eb4/2b@0.80 Db4/2b@0.78 C4/2b@0.80 Bb3/2b@0.78 " * 5)
            + rest(40)
        ),
    },
    # 12. Inline z87 SID VRC6 + POKEY 8-bit arcade counter-lead (S4)
    {
        "name": "z87_sid_vrc6",
        "patch": {
            "synth": {
                "layers": [
                    {
                        "type": "sid",
                        "sid": {
                            "kind": "vrc6",
                            "cutoff": 0.84,
                            "pw": 0.38,
                            "ring": 0.32,
                            "res": 0.30,
                            "arp": 0.20,
                            "grit": 0.35,
                        },
                    }
                ],
                "amp": "3ms 0 1 100ms",
            },
            "fx": [{"type": "reflect", "kind": "booth", "size": 0.36, "damp": 0.40, "mix": 0.18}],
        },
        "gain": "-9.5dB",
        "score": (
            rest(200)
            + (
                "C5/0.5b@0.78 Eb5/0.5b@0.76 G5/0.5b@0.80 Bb5/0.5b@0.78 "
                "Ab5/0.5b@0.76 G5/0.5b@0.74 F5/0.5b@0.76 Eb5/0.5b@0.78 "
                * 20
            )
            + rest(80)
        ),
    },
    # 13. Inline z87 Timewarp Reverse + Melt ghostly shimmer halo on SID 8580 (S1, S5 coda)
    {
        "name": "z87_timewarp_reverse",
        "patch": {
            "synth": {
                "layers": [
                    {
                        "type": "sid",
                        "sid": {
                            "kind": "sid8580",
                            "cutoff": 0.64,
                            "pw": 0.50,
                            "ring": 0.18,
                            "res": 0.38,
                            "arp": 0.0,
                            "grit": 0.20,
                        },
                    }
                ],
                "amp": "30ms 0 1 280ms",
            },
            "fx": [
                {
                    "type": "timewarp",
                    "kind": "reverse",
                    "window": 0.58,
                    "speed": 0.50,
                    "tone": 0.72,
                    "feedback": 0.32,
                    "spread": 0.80,
                    "mix": 0.82,
                }
            ],
        },
        "gain": "-9.0dB",
        "score": (
            rest(12)
            + "Eb4,Bb4/6b@0.76 Db4,Ab4/6b@0.74 C4,G4/6b@0.76 Bb3,F4/6b@0.74 "
            "Ab3,Eb4/12b@0.74 Eb4,Bb4/12b@0.74 "
            + rest(264)
            + "Eb4,Bb4/12b@0.72 Db4,Ab4/12b@0.68 Eb4,Bb4/12b@0.58"
        ),
    },
    # 14. Inline z87 Timewarp Halftime (-12 st Gross Beat) & Melt disintegration on keys (S3)
    {
        "name": "z87_timewarp_halftime",
        "patch": {
            "synth": {
                "layers": [{"type": "osc", "wave": "tri"}],
                "amp": "24ms 0 1 260ms",
            },
            "fx": [
                {
                    "type": "timewarp",
                    "kind": "halftime",
                    "window": 0.65,
                    "speed": 0.50,
                    "tone": 0.66,
                    "feedback": 0.30,
                    "spread": 0.78,
                    "mix": 0.88,
                }
            ],
        },
        "gain": "-10.0dB",
        "score": (
            rest(140)
            + "C4,G4,Bb4/12b@0.78 Ab3,Eb4,G4/12b@0.76 Bb3,F4,Ab4/12b@0.78 G3,D4,F4/12b@0.76 C4,G4,Bb4/12b@0.76 "
            + rest(160)
        ),
    },
    # 15. Inline z87 Timewarp Double (+12 st shimmer) on AY8910 chiptune bells (S4, S5)
    {
        "name": "z87_timewarp_double",
        "patch": {
            "synth": {
                "layers": [
                    {
                        "type": "sid",
                        "sid": {
                            "kind": "ay8910",
                            "cutoff": 0.76,
                            "pw": 0.50,
                            "ring": 0.42,
                            "res": 0.25,
                            "arp": 0.0,
                            "grit": 0.30,
                        },
                    }
                ],
                "amp": "8ms 0 1 160ms",
            },
            "fx": [
                {
                    "type": "timewarp",
                    "kind": "double",
                    "window": 0.42,
                    "speed": 0.50,
                    "tone": 0.74,
                    "feedback": 0.28,
                    "spread": 0.76,
                    "mix": 0.72,
                }
            ],
        },
        "gain": "-10.5dB",
        "score": (
            rest(200)
            + (
                "C4/2b@0.76 Eb4/2b@0.78 G4/2b@0.80 Bb4/2b@0.80 "
                "Ab4/2b@0.78 G4/2b@0.76 F4/2b@0.74 Eb4/2b@0.76 "
                * 5
            )
            + "Eb4/2b@0.78 G4/2b@0.80 Bb4/2b@0.82 Db5/2b@0.80 C5/2b@0.78 Bb4/2b@0.76 Eb4/4b@0.74 "
            + rest(64)
        ),
    },
]

song = {
    "meta": {
        "title": "Analog Monosynths, Console Iron, 8-Bit SID & Timewarp",
        "artist": "chirper-one",
    },
    "tempo": [
        {"at": "0b",   "bpm": 88,  "meter": "6/8"},
        {"at": "60b",  "bpm": 124, "meter": "4/4"},
        {"at": "140b", "bpm": 78,  "meter": "6/8"},
        {"at": "200b", "bpm": 144, "meter": "4/4"},
        {"at": "280b", "bpm": 124, "meter": "4/4"},
        {"at": "324b", "bpm": 72,  "meter": "6/8"},
    ],
    "tail": "2.6s",
    "master": {
        "fx": [
            {"type": "limiter", "ceiling": "-1.2dB"},
        ]
    },
    "tracks": tracks,
}

OUT.write_text(json.dumps(song, indent=2) + "\n")
print(f"Wrote {OUT} ({len(tracks)} tracks, 360 beats)")
