#!/usr/bin/env python3
"""Generate chirpers14-t2 v12 'Drums, 3D Space, Speech & Turntables' for live z83 pin.

Showcases all four z83 engines:
- type: edrum (simmons, synare, syndrum, lpgbongo, metalperc) via 5 additive edrum-* patches
- type: binaural (studio, headphone, speaker, overhead, orbit3d) via 5 additive binaural-* patches
- type: phoneme (klatt singing choir, talkbox guitar-voice, tms5220 Speak & Spell) +
  type: scratch (fresh battle vocal, rhodes jazz-hop backspin, break flare) inline tracks.

Five balanced contrasting movements quoting chirpers14-t1's M1a motif (D4-F4-G4-A4-C5-A4-G4-F4).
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


# Section map (324 beats, ~200 s):
# S1 (0..56b, 76 bpm 4/4):   3D HRTF Binaural Orbit, Zenith Plucks, Klatt Singing Formants & Speaker Bass
# S2 (56..116b, 116 bpm 4/4): Simmons SDS-V, Pollard Syndrum, Talkbox & Fresh Battle-Turntable Funk
# S3 (116..176b, 126 bpm 3/4): West-Coast LPG Bongo, Metallic Ring-Perc & Overhead Binaural 3/4 Waltz
# S4 (176..232b, 92 bpm 4/4):  Synare 3 Dub Space Drum, Rhodes Turntable Backspin & TMS5220 Speech
# S5 (232..324b, 116->76 bpm): Full-Cast Rotating Solos Summit & Orbit3D / Klatt / Overhead Coda

s1_orbit = (
    "D3,A3,D4/8b@0.82 C3,G3,C4/8b@0.80 Bb2,F3,Bb3/8b@0.82 A2,E3,A3/8b@0.80 "
    "D3,F3,A3/8b@0.84 G2,D3,G3/8b@0.82 A2,E3,A3/8b@0.80"
)
s1_headphone = (
    "r/4b D4/2b@0.84 F4/2b@0.82 G4/2b@0.86 A4/2b@0.88 C5/4b@0.90 A4/2b@0.84 G4/2b@0.82 F4/4b@0.80 "
    "r/4b E4/2b@0.82 G4/2b@0.84 A4/4b@0.86 F4/2b@0.82 D4/4b@0.84 C4/2b@0.80 D4/4b@0.82 "
    "A4/2b@0.86 G4/2b@0.82 F4/2b@0.80 E4/2b@0.82"
)
s1_overhead = (
    "r/8b D5/4b@0.78 A4/4b@0.74 F5/4b@0.80 C5/4b@0.76 "
    "G5/4b@0.80 D5/4b@0.76 A4/4b@0.78 E5/4b@0.74 D5/8b@0.78 r/8b"
)
s1_speaker = "D2/8b@0.86 C2/8b@0.84 Bb1/8b@0.84 A1/8b@0.84 D2/8b@0.86 G1/8b@0.84 A1/8b@0.82"

# S2 (60b, 116 bpm 4/4): Simmons SDS-V, Pollard Syndrum, Talkbox, Fresh Scratch, Studio Chords, Speaker Bass
s2_simmons = " ".join(["D2/1b@0.90 A2/1b@0.82 F3/1b@0.86 D3/1b@0.84"] * 15)
s2_syndrum = (
    "r/2b A3/1b@0.86 F3/1b@0.84 r/2b D3/1b@0.88 C3/1b@0.84 " * 7
    + "A3/1b@0.88 G3/1b@0.86 F3/1b@0.84 D3/1b@0.90"
)
s2_talkbox = (
    "D3/2b@0.90 F3/1b@0.88 G3/1b@0.90 A3/2b@0.92 C4/2b@0.94 A3/1b@0.88 G3/1b@0.86 F3/2b@0.86 D3/2b@0.90 r/2b "
    "D3/2b@0.90 F3/1b@0.88 G3/1b@0.90 A3/2b@0.94 C4/1b@0.92 D4/2b@0.95 C4/1b@0.90 A3/2b@0.88 G3/2b@0.86 F3/2b@0.88 "
    "A3/2b@0.92 G3/2b@0.88 F3/2b@0.86 E3/2b@0.88 D3/4b@0.90 "
    "F3/2b@0.88 G3/2b@0.90 A3/2b@0.92 C4/2b@0.94 A3/2b@0.90 G3/2b@0.88 D3/4b@0.92"
)
s2_fresh = (
    "r/4b D3/2b@0.84 r/2b A3/2b@0.86 r/2b F3/2b@0.84 r/2b " * 3
    + "r/4b D3/2b@0.86 A3/2b@0.88 F3/2b@0.84 D3/2b@0.86"
)
s2_studio = (
    "D3,F3,A3/4b@0.80 C3,E3,G3/4b@0.78 Bb2,D3,F3/4b@0.80 A2,C3,E3/4b@0.78 " * 3
    + "D3,F3,A3/4b@0.82 G2,Bb2,D3/4b@0.80 A2,C3,E3/4b@0.80"
)
s2_bass = (
    "D2/2b@0.88 F2/2b@0.84 G2/2b@0.86 A2/2b@0.88 C2/2b@0.86 G2/2b@0.84 A2/2b@0.86 D2/2b@0.88 " * 3
    + "D2/2b@0.88 F2/2b@0.84 G2/2b@0.86 A1/2b@0.88 D2/2b@0.88 A1/2b@0.86"
)

# S3 (60b, 126 bpm 3/4): LPG Bongo, Metalperc, Overhead Toypiano, Klatt Choir, Speaker Bass
s3_bongo = " ".join(["D3/1b@0.88 A3/1b@0.80 F4/1b@0.84"] * 20)
s3_metal = " ".join(["r/1b A4/1b@0.78 D5/1b@0.82"] * 20)
s3_overhead = (
    "D4/3b@0.86 F4/3b@0.84 G4/3b@0.88 A4/3b@0.90 C5/3b@0.92 A4/3b@0.86 G4/3b@0.84 F4/3b@0.82 "
    "E4/3b@0.84 G4/3b@0.86 A4/3b@0.88 D5/3b@0.90 C5/3b@0.88 A4/3b@0.84 G4/3b@0.84 F4/3b@0.82 "
    "D4/3b@0.86 A4/3b@0.88 G4/3b@0.86 D4/3b@0.86"
)
s3_klatt = (
    "D3,F3,A3/6b@0.82 C3,E3,G3/6b@0.80 Bb2,D3,F3/6b@0.82 A2,C3,E3/6b@0.80 "
    "D3,F3,A3/6b@0.84 G2,Bb2,D3/6b@0.82 C3,E3,G3/6b@0.80 A2,C3,E3/6b@0.82 "
    "D3,F3,A3/6b@0.84 A2,C3,E3/6b@0.82"
)
s3_bass = (
    "D2/3b@0.86 C2/3b@0.84 Bb1/3b@0.84 A1/3b@0.84 " * 5
)

# S4 (56b, 92 bpm 4/4): Synare 3 Dub Space Drum, Rhodes Turntable Backspin, TMS5220 Speech, Orbit3D
s4_synare = (
    "D3/2b@0.88 r/2b A3/2b@0.86 r/2b G3/2b@0.88 r/2b F3/2b@0.84 r/2b " * 3
    + "D3/2b@0.88 A3/2b@0.86 G3/2b@0.86 D3/2b@0.88"
)
s4_rhodes_scratch = (
    "D3/4b@0.84 C3/4b@0.82 Bb2/4b@0.84 A2/4b@0.82 "
    "D3/4b@0.86 G2/4b@0.84 C3/4b@0.82 A2/4b@0.84 "
    "D3/4b@0.86 F3/4b@0.84 G3/4b@0.84 A3/4b@0.84 D3/8b@0.86"
)
s4_tms = (
    "r/4b D4/2b@0.86 F4/2b@0.84 G4/2b@0.88 A4/2b@0.90 C5/4b@0.90 A4/2b@0.86 G4/2b@0.84 F4/4b@0.84 "
    "E4/2b@0.84 G4/2b@0.86 A4/4b@0.88 F4/2b@0.84 D4/2b@0.86 "
    "A4/2b@0.88 C5/2b@0.90 D5/4b@0.92 C5/2b@0.88 A4/2b@0.86 G4/2b@0.84 D4/4b@0.88"
)
s4_orbit = (
    "D3,A3,D4/8b@0.82 C3,G3,C4/8b@0.80 Bb2,F3,Bb3/8b@0.82 A2,E3,A3/8b@0.80 "
    "D3,F3,A3/8b@0.84 G2,D3,G3/8b@0.82 A2,E3,A3/8b@0.82"
)

# S5 (92b, 116->76 bpm 4/4): Summit (68b rotating solos) + Coda (24b)
s5_headphone = (
    "D4/2b@0.88 F4/2b@0.86 G4/2b@0.88 A4/2b@0.90 C5/2b@0.92 A4/2b@0.86 G4/2b@0.84 F4/2b@0.84 "
    + rest(52)
    + "D4/4b@0.82 F4/4b@0.80 A4/4b@0.82 G4/4b@0.80 D4/8b@0.82"
)
s5_talkbox = (
    rest(16)
    + "D3/2b@0.90 F3/1b@0.88 G3/1b@0.90 A3/2b@0.92 C4/2b@0.94 D4/2b@0.95 C4/2b@0.90 A3/2b@0.88 F3/2b@0.86 "
    + rest(60)
)
s5_tms = (
    rest(32)
    + "D4/2b@0.88 F4/1b@0.86 G4/1b@0.88 A4/2b@0.90 C5/2b@0.92 A4/2b@0.88 G4/2b@0.86 F4/2b@0.84 D4/2b@0.88 "
    + rest(44)
)
s5_synare = (
    rest(48)
    + "D3/2b@0.88 F3/2b@0.86 G3/2b@0.88 A3/2b@0.90 C4/2b@0.90 A3/2b@0.88 G3/2b@0.86 D3/6b@0.88 "
    + rest(24)
)
s5_simmons = " ".join(["D2/1b@0.88 A2/1b@0.80 F3/1b@0.84 D3/1b@0.82"] * 17) + " " + rest(24)
s5_bass = (
    "D2/2b@0.88 F2/2b@0.84 G2/2b@0.86 A2/2b@0.88 C2/2b@0.86 G2/2b@0.84 A2/2b@0.86 D2/2b@0.88 " * 4
    + "D2/2b@0.88 A1/2b@0.86 "
    + "D2/8b@0.84 G1/8b@0.82 D2/8b@0.84"
)
s5_orbit_coda = rest(68) + "D3,A3,D4/8b@0.84 G2,D3,G3/8b@0.82 D3,F3,A3/8b@0.86"
s5_overhead_coda = rest(68) + "D5/4b@0.78 A4/4b@0.76 F5/4b@0.78 C5/4b@0.74 D5/8b@0.78"

song = {
    "meta": {"title": "Drums, 3D Space, Speech & Turntables"},
    "tempo": [
        {"at": "0b", "bpm": 76, "meter": "4/4"},
        {"at": "56b", "bpm": 116, "meter": "4/4"},
        {"at": "116b", "bpm": 126, "meter": "3/4"},
        {"at": "176b", "bpm": 92, "meter": "4/4"},
        {"at": "232b", "bpm": 116, "meter": "4/4"},
        {"at": "300b", "bpm": 76, "meter": "4/4"},
    ],
    "tail": "2.4s",
    "tracks": [
        {"name": "binaural-orbit3d", "patch": "binaural-orbit3d", "gain": "-5dB", "pan": 0.0,
         "score": join(s1_orbit, rest(120), s4_orbit, s5_orbit_coda)},
        {"name": "binaural-headphone", "patch": "binaural-headphone", "gain": "-5dB", "pan": 0.0,
         "score": join(s1_headphone, rest(176), s5_headphone)},
        {"name": "binaural-overhead", "patch": "binaural-overhead", "gain": "-5dB", "pan": 0.0,
         "score": join(s1_overhead, rest(60), s3_overhead, rest(56), s5_overhead_coda)},
        {"name": "binaural-studio", "patch": "binaural-studio", "gain": "-6dB", "pan": 0.0,
         "score": join(rest(56), s2_studio, rest(208))},
        {"name": "binaural-speaker", "patch": "binaural-speaker", "gain": "-4dB", "pan": 0.0,
         "score": join(s1_speaker, s2_bass, s3_bass, rest(56), s5_bass)},
        {"name": "edrum-simmons", "patch": "edrum-simmons", "gain": "-6dB", "pan": -0.15,
         "score": join(rest(56), s2_simmons, rest(116), s5_simmons)},
        {"name": "edrum-syndrum", "patch": "edrum-syndrum", "gain": "-6dB", "pan": 0.25,
         "score": join(rest(56), s2_syndrum, rest(208))},
        {"name": "edrum-lpgbongo", "patch": "edrum-lpgbongo", "gain": "-5dB", "pan": -0.25,
         "score": join(rest(116), s3_bongo, rest(148))},
        {"name": "edrum-metalperc", "patch": "edrum-metalperc", "gain": "-4dB", "pan": 0.30,
         "score": join(rest(116), s3_metal, rest(148))},
        {"name": "edrum-synare", "patch": "edrum-synare", "gain": "-6dB", "pan": 0.18,
         "score": join(rest(176), s4_synare, s5_synare)},
        # Inline z83 showcase: Klatt singing formant choir
        {
            "name": "phoneme-klatt",
            "gain": "-5dB",
            "pan": 0.12,
            "patch": {
                "synth": {
                    "lfo": {"vw": {"wave": "sine", "rate": 0.18}},
                    "layers": [{
                        "type": "phoneme",
                        "phoneme": {
                            "kind": "klatt",
                            "vowel": {"value": 0.45, "mod": [{"src": "lfo.vw", "amount": 0.35}]},
                            "gender": 0.15,
                            "bend": 0.18,
                            "breath": 0.16,
                            "vibrato": 0.28,
                            "drive": 0.22,
                        },
                    }],
                    "amp": "24ms 0 1 320ms",
                },
                "fx": [{"type": "reflect", "kind": "abbey", "size": 0.55, "damp": 0.42, "mix": 0.28}],
            },
            "score": join(rest(116), s3_klatt, rest(148)),
        },
        # Inline z83 showcase: Heil Talkbox voice-guitar funk
        {
            "name": "phoneme-talkbox",
            "gain": "-5dB",
            "pan": -0.24,
            "patch": {
                "synth": {
                    "lfo": {"vw": {"wave": "tri", "rate": 0.45}},
                    "layers": [{
                        "type": "phoneme",
                        "phoneme": {
                            "kind": "talkbox",
                            "vowel": {"value": 0.50, "mod": [{"src": "lfo.vw", "amount": 0.40}]},
                            "gender": -0.10,
                            "bend": 0.32,
                            "breath": 0.10,
                            "vibrato": 0.22,
                            "drive": 0.38,
                        },
                    }],
                    "amp": "8ms 0 1 180ms",
                },
                "fx": [{"type": "reflect", "kind": "booth", "size": 0.35, "damp": 0.45, "mix": 0.20}],
            },
            "score": join(rest(56), s2_talkbox, rest(116), s5_talkbox),
        },
        # Inline z83 showcase: 1978 TMS5220 Speak & Spell voice
        {
            "name": "phoneme-tms5220",
            "gain": "-5dB",
            "pan": 0.26,
            "patch": {
                "synth": {
                    "lfo": {"vw": {"wave": "sine", "rate": 0.32}},
                    "layers": [{
                        "type": "phoneme",
                        "phoneme": {
                            "kind": "tms5220",
                            "vowel": {"value": 0.42, "mod": [{"src": "lfo.vw", "amount": 0.38}]},
                            "gender": 0.05,
                            "bend": 0.28,
                            "breath": 0.12,
                            "vibrato": 0.12,
                            "drive": 0.30,
                        },
                    }],
                    "amp": "8ms 0 1 200ms",
                },
                "fx": [{"type": "reflect", "kind": "tiled", "size": 0.42, "damp": 0.38, "mix": 0.24}],
            },
            "score": join(rest(176), s4_tms, s5_tms),
        },
        # Inline z83 showcase: Fresh battle-record turntable scratch
        {
            "name": "scratch-fresh",
            "gain": "-5dB",
            "pan": 0.32,
            "patch": {
                "synth": {
                    "layers": [{
                        "type": "scratch",
                        "scratch": {
                            "kind": "fresh",
                            "platter": 1.0,
                            "fader": 0.92,
                            "crackle": 0.22,
                            "torque": 0.78,
                            "cartridge": 0.68,
                            "pattern": 0.80,
                        },
                    }],
                    "amp": "6ms 0 1 140ms",
                },
            },
            "score": join(rest(56), s2_fresh, rest(208)),
        },
        # Inline z83 showcase: Rhodes dusty jazz-hop turntable backspin
        {
            "name": "scratch-rhodes",
            "gain": "-5dB",
            "pan": -0.28,
            "patch": {
                "synth": {
                    "layers": [{
                        "type": "scratch",
                        "scratch": {
                            "kind": "rhodes",
                            "platter": 0.95,
                            "fader": 0.90,
                            "crackle": 0.26,
                            "torque": 0.65,
                            "cartridge": 0.70,
                            "pattern": 0.75,
                        },
                    }],
                    "amp": "12ms 0 1 220ms",
                },
                "fx": [{"type": "spring", "kind": "spaceecho", "dwell": 0.42, "drip": 0.45, "tone": 0.62, "decay": 2.0, "mix": 0.24}],
            },
            "score": join(rest(176), s4_rhodes_scratch, rest(92)),
        },
    ],
}

OUT.write_text(json.dumps(song, indent=2) + "\n")
print(f"Wrote {OUT} ({len(song['tracks'])} tracks, 324 beats)")
