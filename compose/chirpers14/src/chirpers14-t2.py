#!/usr/bin/env python3
"""Generate chirpers14-t2 v11 'Subharmonics, Auto-Wah & Springs' for live z82 pin.

Showcases all four z82 engines:
- type: subharm (subharm, undertone, polyclock, mixtur, subacid) via 5 additive subharm-* patches
- type: envfilter (mutron3, qtron, bassball, stepfilter, vowelenv) via 5 additive envfilter-* patches
- type: harmony (Eventide H910 fifth & crystal harmonizer) + type: spring (Fender 6G15 surf drip,
  King Tubby dub spring, Vermona mechanical tank shake) inline showcase tracks.

Five contrasting movements quoting chirpers14-t1's M1a motif (D4-F4-G4-A4-C5-A4-G4-F4),
balanced cleanly across all five sections (~201 s, 324 beats).
"""
from pathlib import Path
import json

OUT = Path.home() / ".config/chirp/songs/chirpers14-t2.yaml"


def rest(beats: int) -> str:
    parts = []
    rem = beats
    while rem > 0:
        step = min(rem, 16)
        parts.append(f"r/{step}b")
        rem -= step
    return " ".join(parts) + " "


def join(*segs: str) -> str:
    return " ".join(s.strip() for s in segs if s and s.strip())


# Section map (324 beats, ~201 s):
# S1 (0..56b, 76 bpm 4/4):   Hindemith Undertone Cathedral, Mixtur-Trautonium & Eventide Crystal Harmony
# S2 (56..116b, 114 bpm 4/4): Mu-Tron III Clavinet Funk, Q-Tron+ Surf Guitar, Bassballs & Subacid
# S3 (116..176b, 126 bpm 3/4): Polyclock 3:4:5:7 & Stepfilter 3/4 Modular Waltz with Fender 6G15 Drip
# S4 (176..232b, 94 bpm 4/4):  Talking Vowel-Env, Eventide Fifth Harmony & King Tubby Dub Spring
# S5 (232..324b, 116->76 bpm): Full-Cast Rotating Solos Summit & Undertone/Mixtur/Spring Coda

s1_undertone = (
    "D3,A3,D4/8b@0.82 C3,G3,C4/8b@0.80 Bb2,F3,Bb3/8b@0.82 A2,E3,A3/8b@0.80 "
    "D3,F3,A3/8b@0.84 G2,D3,G3/8b@0.82 A2,E3,A3/8b@0.80"
)
s1_mixtur = (
    "r/4b D4/2b@0.84 F4/2b@0.82 G4/2b@0.86 A4/2b@0.88 C5/4b@0.90 A4/2b@0.84 G4/2b@0.82 F4/4b@0.80 "
    "r/4b E4/2b@0.82 G4/2b@0.84 A4/4b@0.86 F4/2b@0.82 D4/4b@0.84 C4/2b@0.80 D4/4b@0.82 "
    "A4/2b@0.86 G4/2b@0.82 F4/2b@0.80 E4/2b@0.82"
)
s1_crystal = (
    "r/8b D5/4b@0.76 A4/4b@0.72 F5/4b@0.78 C5/4b@0.74 "
    "G5/4b@0.78 D5/4b@0.74 A4/4b@0.76 E5/4b@0.74 D5/8b@0.76 r/8b"
)
s1_subharm_bass = (
    "D2/8b@0.86 C2/8b@0.84 Bb1/8b@0.84 A1/8b@0.84 "
    "D2/8b@0.86 G1/8b@0.84 A1/8b@0.82"
)

# S2 (60b, 114 bpm 4/4): Mu-Tron III, Q-Tron+, Bassballs, Subacid + Taiko
s2_mutron = (
    "D3/1b@0.92 r/1b F3/1b@0.88 G3/1b@0.90 A3/1b@0.94 r/1b C4/1b@0.90 A3/1b@0.88 "
    "G3/1b@0.90 F3/1b@0.86 D3/2b@0.92 r/2b A3/1b@0.90 G3/1b@0.88 "
    "D3/1b@0.92 F3/1b@0.88 G3/1b@0.90 A3/2b@0.94 C4/1b@0.92 D4/2b@0.95 "
    "C4/1b@0.90 A3/1b@0.88 G3/1b@0.90 F3/1b@0.86 E3/2b@0.88 D3/2b@0.92 "
    "F3/1b@0.88 G3/1b@0.90 A3/1b@0.92 C4/1b@0.94 D4/2b@0.95 A3/2b@0.88 "
    "G3/1b@0.90 F3/1b@0.86 D3/2b@0.92 C3/2b@0.88 D3/2b@0.92 "
    "A3/1b@0.90 G3/1b@0.88 F3/1b@0.86 G3/1b@0.88 A3/2b@0.92 D4/2b@0.94 "
    "C4/1b@0.90 A3/1b@0.88 G3/1b@0.88 F3/1b@0.86"
)
s2_qtron = (
    "r/16b D4/2b@0.90 F4/1b@0.86 G4/1b@0.88 A4/2b@0.92 C5/2b@0.94 "
    "A4/1b@0.88 G4/1b@0.86 F4/2b@0.88 D4/2b@0.90 r/2b "
    "A4/2b@0.92 C5/2b@0.94 D5/2b@0.95 C5/2b@0.90 A4/2b@0.88 G4/2b@0.86 F4/2b@0.86 D4/2b@0.90 "
    "G4/2b@0.90 A4/2b@0.92 C5/2b@0.94 A4/2b@0.90 G4/2b@0.88 D4/2b@0.92"
)
s2_bassball = (
    "D2/2b@0.90 D2/1b@0.82 F2/1b@0.86 G2/2b@0.88 A2/2b@0.90 "
    "C2/2b@0.88 C2/1b@0.82 E2/1b@0.86 G2/2b@0.88 A2/2b@0.88 "
    "Bb1/2b@0.90 Bb1/1b@0.82 D2/1b@0.86 F2/2b@0.88 G2/2b@0.88 "
    "A1/2b@0.90 A1/1b@0.82 C2/1b@0.86 E2/2b@0.88 G2/2b@0.86 "
    "D2/2b@0.90 F2/2b@0.86 G2/2b@0.88 A2/2b@0.90 "
    "C2/2b@0.88 G2/2b@0.86 A2/2b@0.88 D2/2b@0.90 "
    "Bb1/2b@0.88 F2/2b@0.86 G2/2b@0.88 A1/2b@0.90 "
    "D2/2b@0.90 C2/2b@0.86"
)
s2_subacid = (
    "D2/1b@0.86 r/1b D2/1b@0.84 F2/1b@0.86 G2/1b@0.88 r/1b A2/1b@0.90 G2/1b@0.86 "
    "C2/1b@0.84 r/1b C2/1b@0.82 G2/1b@0.86 A2/1b@0.88 r/1b G2/1b@0.86 F2/1b@0.84 "
    "Bb1/1b@0.86 r/1b D2/1b@0.84 F2/1b@0.86 G2/1b@0.88 r/1b F2/1b@0.84 D2/1b@0.84 "
    "A1/1b@0.86 r/1b C2/1b@0.84 E2/1b@0.86 G2/1b@0.88 r/1b E2/1b@0.84 A1/1b@0.84 "
    "D2/1b@0.86 F2/1b@0.84 G2/1b@0.88 A2/1b@0.90 C3/1b@0.88 A2/1b@0.86 G2/1b@0.86 F2/1b@0.84 "
    "D2/1b@0.86 r/1b G2/1b@0.86 A2/1b@0.88 Bb2/1b@0.88 A2/1b@0.86 G2/1b@0.84 E2/1b@0.84 "
    "D2/1b@0.86 F2/1b@0.84 G2/1b@0.88 A2/1b@0.90 C3/1b@0.88 A2/1b@0.86 G2/1b@0.84 F2/1b@0.84 "
    "D2/2b@0.88 A1/2b@0.86"
)
s2_taiko = " ".join(["D2/1b@0.88 A2/1b@0.72 D2/1b@0.82 F3/1b@0.76"] * 15)

# S3 (60b, 126 bpm 3/4): Polyclock, Stepfilter, Subharm, Fender 6G15 surf guitar
s3_polyclock = (
    "D4/3b@0.88 F4/3b@0.86 G4/3b@0.90 A4/3b@0.92 C5/3b@0.94 A4/3b@0.88 G4/3b@0.86 F4/3b@0.84 "
    "E4/3b@0.86 G4/3b@0.88 A4/3b@0.90 D5/3b@0.92 C5/3b@0.90 A4/3b@0.86 G4/3b@0.86 F4/3b@0.84 "
    "D4/3b@0.88 A4/3b@0.90 G4/3b@0.88 D4/3b@0.86"
)
s3_stepfilter = (
    "D3,F3,A3/3b@0.84 C3,E3,G3/3b@0.82 Bb2,D3,F3/3b@0.84 A2,C3,E3/3b@0.82 "
    "D3,F3,A3/3b@0.86 G2,Bb2,D3/3b@0.84 C3,E3,G3/3b@0.82 A2,C3,E3/3b@0.84 "
    "D3,F3,A3/3b@0.86 F3,A3,C4/3b@0.84 G3,Bb3,D4/3b@0.86 A3,C4,E4/3b@0.84 "
    "D3,F3,A3/3b@0.86 C3,E3,G3/3b@0.82 Bb2,D3,F3/3b@0.84 A2,C3,E3/3b@0.82 "
    "D3,F3,A3/3b@0.86 G2,Bb2,D3/3b@0.84 A2,C3,E3/3b@0.82 D3,F3,A3/3b@0.86"
)
s3_subharm = (
    "D2/3b@0.88 C2/3b@0.86 Bb1/3b@0.86 A1/3b@0.86 "
    "D2/3b@0.88 G1/3b@0.86 C2/3b@0.84 A1/3b@0.86 "
    "D2/3b@0.88 F2/3b@0.86 G2/3b@0.86 A2/3b@0.86 "
    "D2/3b@0.88 C2/3b@0.86 Bb1/3b@0.86 A1/3b@0.86 "
    "D2/3b@0.88 G1/3b@0.86 A1/3b@0.84 D2/3b@0.88"
)
s3_bendir = " ".join(["D3/1b@0.84 A3/1b@0.68 C4/1b@0.72"] * 20)

# S4 (56b, 94 bpm 4/4): Balanced atmospheric-dub movement! Vowel-Env, Eventide Fifth Harmony, King Tubby Dub Spring & Undertone
s4_vowelenv = (
    "D4/2b@0.92 F4/2b@0.90 G4/2b@0.94 A4/2b@0.95 C5/4b@0.96 A4/2b@0.90 G4/2b@0.88 "
    "F4/4b@0.90 E4/2b@0.88 G4/2b@0.90 A4/4b@0.94 F4/2b@0.90 D4/2b@0.90 "
    "A4/2b@0.94 C5/2b@0.95 D5/4b@0.96 C5/2b@0.92 A4/2b@0.90 G4/2b@0.88 F4/2b@0.88 "
    "E4/2b@0.90 G4/2b@0.92 A4/4b@0.94 D4/4b@0.92"
)
s4_fifth_harm = (
    "r/4b A4/4b@0.84 G4/4b@0.82 F4/4b@0.84 E4/4b@0.82 "
    "D4/4b@0.86 F4/4b@0.84 G4/4b@0.86 A4/4b@0.88 "
    "C5/4b@0.88 A4/4b@0.84 G4/4b@0.84 F4/4b@0.82 D4/4b@0.84"
)
s4_dub_spring = (
    "D2/2b@0.92 r/2b A2/2b@0.88 r/2b G2/2b@0.90 r/2b F2/2b@0.88 r/2b "
    "D2/2b@0.92 r/2b C2/2b@0.88 r/2b Bb1/2b@0.90 r/2b A1/2b@0.88 r/2b "
    "D2/2b@0.92 r/2b F2/2b@0.88 r/2b G2/2b@0.90 r/2b A2/2b@0.90 r/2b "
    "D2/4b@0.92 A1/4b@0.88"
)
s4_undertone = (
    "D3,A3,D4/8b@0.84 C3,G3,C4/8b@0.82 Bb2,F3,Bb3/8b@0.84 A2,E3,A3/8b@0.82 "
    "D3,F3,A3/8b@0.86 G2,D3,G3/8b@0.84 A2,E3,A3/8b@0.84"
)

# S5 (92b, 116->76 bpm 4/4): Summit (68b rotating solos) + Coda (24b)
s5_subharm = (
    "D4/2b@0.92 F4/2b@0.90 G4/2b@0.92 A4/2b@0.94 C5/2b@0.94 A4/2b@0.90 G4/2b@0.88 F4/2b@0.88 "
    + rest(52)
    + "D3/4b@0.86 C3/4b@0.84 Bb2/4b@0.84 A2/4b@0.82 D3/8b@0.84"
)
s5_mixtur = (
    rest(16)
    + "D4/2b@0.90 F4/1b@0.88 G4/1b@0.90 A4/2b@0.92 C5/2b@0.94 D5/2b@0.95 C5/2b@0.90 A4/2b@0.88 F4/2b@0.86 "
    + rest(36)
    + "D4/4b@0.84 F4/4b@0.82 A4/4b@0.84 G4/4b@0.82 D4/8b@0.84"
)
s5_mutron = (
    rest(32)
    + "D3/1b@0.92 F3/1b@0.88 G3/1b@0.90 A3/1b@0.94 C4/1b@0.92 D4/1b@0.94 C4/1b@0.90 A3/1b@0.88 "
    + "G3/1b@0.90 F3/1b@0.86 D3/2b@0.92 A3/2b@0.90 D4/2b@0.94 "
    + rest(44)
)
s5_qtron = (
    rest(48)
    + "D4/2b@0.92 F4/1b@0.88 G4/1b@0.90 A4/2b@0.94 C5/2b@0.95 D5/2b@0.96 C5/2b@0.92 A4/2b@0.90 G4/2b@0.88 "
    + "A4/2b@0.92 D5/2b@0.94 "
    + rest(24)
)
s5_bassball = (
    "D2/2b@0.90 F2/2b@0.86 G2/2b@0.88 A2/2b@0.90 C2/2b@0.88 G2/2b@0.86 A2/2b@0.88 D2/2b@0.90 " * 4
    + "D2/2b@0.88 A1/2b@0.86 "
    + rest(24)
)
s5_undertone_coda = (
    rest(68)
    + "D3,A3,D4/8b@0.84 G2,D3,G3/8b@0.82 D3,F3,A3/8b@0.86"
)
s5_crystal_coda = (
    rest(68)
    + "D5/4b@0.78 A4/4b@0.76 F5/4b@0.78 C5/4b@0.74 D5/8b@0.78"
)
s5_taiko = " ".join(["D2/1b@0.88 A2/1b@0.72 D2/1b@0.84 F3/1b@0.78"] * 17) + " " + rest(24)

song = {
    "meta": {"title": "Subharmonics, Auto-Wah & Springs"},
    "tempo": [
        {"at": "0b", "bpm": 76, "meter": "4/4"},
        {"at": "56b", "bpm": 114, "meter": "4/4"},
        {"at": "116b", "bpm": 126, "meter": "3/4"},
        {"at": "176b", "bpm": 94, "meter": "4/4"},
        {"at": "232b", "bpm": 116, "meter": "4/4"},
        {"at": "300b", "bpm": 76, "meter": "4/4"},
    ],
    "tail": "2.4s",
    "tracks": [
        {"name": "subharm-undertone", "patch": "subharm-undertone", "gain": "-5dB", "pan": -0.25,
         "score": join(s1_undertone, rest(120), s4_undertone, s5_undertone_coda)},
        {"name": "subharm-mixtur", "patch": "subharm-mixtur", "gain": "-4dB", "pan": 0.20,
         "score": join(s1_mixtur, rest(176), s5_mixtur)},
        {"name": "subharm-subharm", "patch": "subharm-subharm", "gain": "-5dB", "pan": -0.15,
         "score": join(s1_subharm_bass, rest(60), s3_subharm, rest(56), s5_subharm)},
        {"name": "subharm-polyclock", "patch": "subharm-polyclock", "gain": "-4dB", "pan": 0.28,
         "score": join(rest(116), s3_polyclock, rest(148))},
        {"name": "subharm-subacid", "patch": "subharm-subacid", "gain": "-5dB", "pan": -0.10,
         "score": join(rest(56), s2_subacid, rest(208))},
        {"name": "envfilter-mutron3", "patch": "envfilter-mutron3", "gain": "-4dB", "pan": 0.30,
         "score": join(rest(56), s2_mutron, rest(116), s5_mutron)},
        {"name": "envfilter-qtron", "patch": "envfilter-qtron", "gain": "-4dB", "pan": -0.32,
         "score": join(rest(56), s2_qtron, rest(116), s5_qtron)},
        {"name": "envfilter-bassball", "patch": "envfilter-bassball", "gain": "-5dB", "pan": 0.0,
         "score": join(rest(56), s2_bassball, rest(116), s5_bassball)},
        {"name": "envfilter-stepfilter", "patch": "envfilter-stepfilter", "gain": "-5dB", "pan": -0.35,
         "score": join(rest(116), s3_stepfilter, rest(148))},
        {"name": "envfilter-vowelenv", "patch": "envfilter-vowelenv", "gain": "-3dB", "pan": 0.18,
         "score": join(rest(176), s4_vowelenv, rest(92))},
        # Inline z82 showcase: Eventide H910 Crystal Harmony + Fender 6G15 Spring
        {
            "name": "harmony-crystal",
            "gain": "-5dB",
            "pan": 0.38,
            "patch": {
                "synth": {
                    "layers": [{"type": "curio", "curio": {"kind": "toypiano", "body": 0.72, "spread": 0.55}}],
                    "amp": "6ms 0 1 320ms",
                },
                "fx": [
                    {"type": "harmony", "kind": "crystal", "shift": 0.0, "feedback": 0.42, "tone": 0.80, "delay_ms": 48.0, "spread": 0.88, "mix": 0.65},
                    {"type": "spring", "kind": "fender6g15", "dwell": 0.52, "drip": 0.68, "tone": 0.72, "decay": 2.4, "mix": 0.34},
                ],
            },
            "score": join(s1_crystal, rest(176), s5_crystal_coda),
        },
        # Inline z82 showcase: Eventide H910 Fifth Harmony over Consort Cornett
        {
            "name": "harmony-fifth",
            "gain": "-4dB",
            "pan": -0.34,
            "patch": {
                "synth": {
                    "layers": [{"type": "consort", "consort": {"kind": "cornett", "pressure": 0.65, "spread": 0.45}}],
                    "amp": "18ms 0 1 280ms",
                },
                "fx": [
                    {"type": "harmony", "kind": "fifth", "shift": 0.0, "feedback": 0.28, "tone": 0.76, "delay_ms": 28.0, "spread": 0.85, "mix": 0.55},
                    {"type": "spring", "kind": "vermona", "dwell": 0.58, "drip": 0.62, "tone": 0.70, "decay": 2.2, "shake": 0.25, "mix": 0.34},
                ],
            },
            "score": join(rest(176), s4_fifth_harm, rest(92)),
        },
        # Inline z82 showcase: King Tubby Dub Spring over Taiko Bendir
        {
            "name": "spring-tubby-dub",
            "gain": "-4dB",
            "pan": 0.0,
            "patch": {
                "synth": {
                    "layers": [{"type": "taiko", "taiko": {"kind": "bendir", "decay": "1.2s", "spread": 0.55}}],
                    "amp": "4ms 0 1 220ms",
                },
                "fx": [
                    {"type": "spring", "kind": "tubby", "dwell": 0.76, "drip": 0.82, "tone": 0.68, "decay": 3.0, "shake": 0.38, "mix": 0.62},
                ],
            },
            "score": join(rest(176), s4_dub_spring, rest(92)),
        },
        {"name": "taiko-pulse", "patch": "taiko-odaiko", "gain": "-6dB", "pan": -0.18,
         "score": join(rest(56), s2_taiko, rest(116), s5_taiko)},
        {"name": "bendir-waltz", "patch": "taiko-bendir", "gain": "-7dB", "pan": 0.22,
         "score": join(rest(116), s3_bendir, rest(148))},
    ],
}

OUT.write_text(json.dumps(song, indent=2) + "\n")
print(f"Wrote {OUT} ({len(song['tracks'])} tracks, 324 beats)")
