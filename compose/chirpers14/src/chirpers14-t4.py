#!/usr/bin/env python3
"""Generate chirpers14-t4 v6: 'Feedback Mixers, 16-Bit Wavechips, Mastering M/S & Dynamic EQ, Scrap Iron & Storm Clouds' (z91).

Keeps chirpers14-t4's Eb Mixolydian / C Dorian 6/8 + 4/4 world while showcasing all 7 newly live
z91 engines (all 35 modes: noinput x5, wavechip x5, midsider x5, dyneq x5, nonlin x5, scrap x5,
weather x5):
- 20 new libguard-clean additive library patches strictly under noinput-* (x5), wavechip-* (x5),
  midsider-* (x5), and dyneq-* (x5);
- Inline scrap (x5), weather (x5), and nonlin (x5).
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


# 360 beats (~213 s) in Eb Mixolydian / C Dorian across 5 contrasting z91 movements:
# S1 (0..60b,    88 bpm 6/8): SNES SPC700, OB-Xa MSWidth, Flute Decorr, Guqin Tiltdyn, Tape/Guitar Feedback & Rain/Wind Bloom
# S2 (60..140b, 124 bpm 4/4): Amiga Paula, PC Engine HuC6280, NES DPCM, Clav Focus, Oilbarrel/Anvil Scrap & RMX16 Nonlin/Gated Funk
# S3 (140..200b, 78 bpm 6/8): Nocturne — No-Input Mixer/Matrix/Springfb, Solina SideSat, Rings Soothe, Surf/Glacier & Reverse/Blackhole
# S4 (200..280b,144 bpm 4/4): High-Drive Game Boy DMG-01, Syndrum Pultecdyn, JD-800 Deess, Prophet BSS901, Rail/Shard/Springcoil & Storm
# S5 (280..360b,124->72 bpm): Full z91 Summit -> 6/8 SPC700, Guitarfb, Flute Decorr & Blackhole/Rain Coda

tracks = [
    # 1. Midsider Elliptical vinyl bass on upright (foundation across S1..S5)
    {
        "name": "midsider_elliptical_bass",
        "patch": "midsider-elliptical",
        "gain": "-4.5dB",
        "score": (
            "Eb2/6b@0.82 Bb2/6b@0.78 Db2/6b@0.80 Ab2/6b@0.76 C2/6b@0.80 G2/6b@0.76 "
            "Bb1/6b@0.78 F2/6b@0.74 Eb2/12b@0.80 "
            + (
                "Eb2/1b@0.86 r/0.5b Eb2/0.5b@0.80 G2/1b@0.84 Bb2/1b@0.86 "
                "Db2/1b@0.84 r/0.5b Db2/0.5b@0.78 F2/1b@0.82 Ab2/1b@0.84 "
                "C2/1b@0.84 r/0.5b C2/0.5b@0.78 Eb2/1b@0.82 G2/1b@0.84 "
                "Bb1/1b@0.86 D2/1b@0.82 F2/1b@0.84 Bb2/1b@0.86 "
                * 5
            )
            + "C2/6b@0.82 Ab1/6b@0.80 Bb1/6b@0.82 G1/6b@0.78 C2/6b@0.82 Ab1/6b@0.80 "
            "Bb1/6b@0.80 G1/6b@0.78 C2/12b@0.78 "
            + (
                "C2/1b@0.86 r/0.5b C2/0.5b@0.80 Eb2/1b@0.84 G2/1b@0.86 "
                "Ab1/1b@0.84 r/0.5b Ab1/0.5b@0.78 C2/1b@0.82 Eb2/1b@0.84 "
                "Bb1/1b@0.84 r/0.5b Bb1/0.5b@0.78 D2/1b@0.82 F2/1b@0.84 "
                "Eb2/1b@0.86 G2/1b@0.82 Bb2/1b@0.84 Db3/1b@0.86 "
                * 5
            )
            + (
                "Eb2/1b@0.86 r/0.5b Eb2/0.5b@0.80 G2/1b@0.84 Bb2/1b@0.86 "
                "Db2/1b@0.84 r/0.5b Db2/0.5b@0.78 F2/1b@0.82 Ab2/1b@0.84 "
                "C2/1b@0.84 r/0.5b C2/0.5b@0.78 Eb2/1b@0.82 G2/1b@0.84 "
                "Bb1/1b@0.86 D2/1b@0.82 F2/1b@0.84 Bb2/1b@0.86 "
                * 2
            )
            + "Eb2/4b@0.82 Db2/4b@0.78 Bb1/4b@0.74 "
            + rest(36)
        ),
    },
    # 2. Wavechip SNES SPC700 Gaussian choral pad + Midsider MSWidth OB-Xa (S1, S5)
    {
        "name": "wavechip_spc700_pad",
        "patch": "wavechip-spc700",
        "gain": "-5.5dB",
        "score": (
            "Eb3,G3,Bb3/12b@0.76 Db3,F3,Ab3/12b@0.74 C3,Eb3,G3/12b@0.76 Bb2,D3,F3/12b@0.74 Eb3,G3,Bb3/12b@0.76 "
            + rest(220)
            + "Eb3,G3,Bb3/8b@0.76 Db3,F3,Ab3/8b@0.74 C3,Eb3,G3/8b@0.76 Bb2,D3,F3/8b@0.74 "
            "Ab2,C3,Eb3/8b@0.74 Bb2,D3,F3/4b@0.72 "
            "Eb3,G3,Bb3/12b@0.68 Db3,F3,Ab3/12b@0.64 Eb3,G3,Bb3/12b@0.56"
        ),
    },
    {
        "name": "midsider_mswidth_pad",
        "patch": "midsider-mswidth",
        "gain": "-7.5dB",
        "score": (
            "Eb3,Bb3/12b@0.72 Db3,Ab3/12b@0.70 C3,G3/12b@0.72 Bb2,F3/12b@0.70 Eb3,Bb3/12b@0.72 "
            + rest(220)
            + "Eb3,Bb3/16b@0.72 C3,G3/16b@0.70 Ab2,Eb3/12b@0.70 Eb3,Bb3/18b@0.64 Db3,Ab3/18b@0.56"
        ),
    },
    # 3. Midsider Decorr flute melody + Dyneq Tiltdyn Guqin + Noinput Guitarfb/Tapefeed (S1, S5 coda)
    {
        "name": "midsider_decorr_flute",
        "patch": "midsider-decorr",
        "gain": "-4.5dB",
        "score": (
            rest(6)
            + "Eb5/3b@0.80 G5/1.5b@0.78 Bb5/1.5b@0.82 Db6/3b@0.84 C6/3b@0.80 "
            "Bb5/3b@0.76 Ab5/1.5b@0.74 G5/1.5b@0.74 Eb5/6b@0.72 "
            "F5/3b@0.76 G5/1.5b@0.78 Bb5/1.5b@0.80 C6/3b@0.82 Bb5/3b@0.78 "
            "Ab5/3b@0.76 G5/3b@0.74 Eb5/6b@0.70 r/6b "
            + rest(264)
            + "Eb5/3b@0.76 Db5/1.5b@0.74 C5/1.5b@0.76 Bb4/3b@0.74 G4/3b@0.72 "
            "Ab4/3b@0.70 G4/3b@0.68 Eb4/6b@0.64 Bb4/3b@0.66 G4/3b@0.62 Eb4/6b@0.56"
        ),
    },
    {
        "name": "dyneq_tiltdyn_guqin",
        "patch": "dyneq-tiltdyn",
        "gain": "-3.5dB",
        "score": (
            "Eb3/6b@0.82 Bb3/6b@0.78 Db3/6b@0.80 Ab3/6b@0.76 C3/6b@0.80 G3/6b@0.76 "
            "Bb2/6b@0.78 F3/6b@0.74 Eb3/12b@0.80 "
            + rest(264)
            + "Eb3/12b@0.74 Db3/12b@0.68 Eb3/12b@0.60"
        ),
    },
    {
        "name": "noinput_guitar_tape",
        "patch": "noinput-guitarfb",
        "gain": "-7.5dB",
        "score": (
            "Bb3/12b@0.74 Ab3/12b@0.72 G3/12b@0.74 F3/12b@0.72 Bb3/12b@0.72 "
            + rest(264)
            + "Bb3/18b@0.68 Ab3/18b@0.58"
        ),
    },
    {
        "name": "noinput_tapefeed_drone",
        "patch": "noinput-tapefeed",
        "gain": "-8.5dB",
        "score": (
            "Eb3/24b@0.70 C3/24b@0.70 Bb2/12b@0.68 "
            + rest(264)
            + "Eb3/36b@0.60"
        ),
    },
    # 4. S2 (60..140b, 124 bpm 4/4): Amiga Paula, PC Engine HuC6280, NES DPCM, Clav Focus & Oilbarrel/Anvil Scrap + RMX16/Gated Nonlin
    {
        "name": "wavechip_paula_arp",
        "patch": "wavechip-paula",
        "gain": "-5.5dB",
        "score": (
            rest(60)
            + (
                "Eb4/2b@0.82 r/2b Db4/2b@0.80 r/2b C4/2b@0.82 r/2b Bb3/2b@0.80 r/2b "
                * 5
            )
            + rest(140)
            + ("Eb4/2b@0.82 r/2b Db4/2b@0.80 r/2b C4/2b@0.82 r/2b Bb3/2b@0.80 r/2b " * 2)
            + "Eb4/4b@0.78 Db4/4b@0.74 Bb3/4b@0.70 "
            + rest(36)
        ),
    },
    {
        "name": "wavechip_huc6280_lead",
        "patch": "wavechip-huc6280",
        "gain": "-5.5dB",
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
            + rest(48)
        ),
    },
    {
        "name": "wavechip_dpcm_bass",
        "patch": "wavechip-dpcm",
        "gain": "-5.0dB",
        "score": (
            rest(60)
            + ("Eb2/1b@0.86 r/1b Bb2/1b@0.80 r/1b Db2/1b@0.84 r/1b Ab2/1b@0.78 r/1b " * 10)
            + rest(140)
            + ("Eb2/1b@0.86 r/1b Bb2/1b@0.80 r/1b Db2/1b@0.84 r/1b Ab2/1b@0.78 r/1b " * 5)
            + rest(40)
        ),
    },
    {
        "name": "midsider_focus_clav",
        "patch": "midsider-focus",
        "gain": "-5.5dB",
        "score": (
            rest(60)
            + ("Eb3/0.5b@0.82 r/0.5b G3/0.5b@0.80 Bb3/0.5b@0.84 r/1b Ab3/1b@0.80 " * 20)
            + rest(140)
            + ("Eb3/0.5b@0.82 r/0.5b G3/0.5b@0.80 Bb3/0.5b@0.84 r/1b Ab3/1b@0.80 " * 11)
            + rest(36)
        ),
    },
    # 5. Inline z91 Scrap Oilbarrel + Anvil through RMX16 Nonlin & SSL Gated Reverb (S2, S5)
    {
        "name": "z91_scrap_oilbarrel_gated",
        "patch": {
            "synth": {
                "layers": [
                    {"type": "scrap", "scrap": {"kind": "oilbarrel", "strike": 0.78, "decay": 0.52, "rattle": 0.42, "size": 0.65, "grit": 0.35, "spread": 0.68}},
                    {"type": "scrap", "scrap": {"kind": "anvil", "strike": 0.72, "decay": 0.48, "rattle": 0.35, "size": 0.45, "grit": 0.25, "spread": 0.72}},
                ],
                "amp": "2ms 0 1 180ms",
            },
            "fx": [
                {"type": "nonlin", "kind": "gated", "time": 0.32, "tone": 0.72, "mod_depth": 0.20, "predelay": 0.05, "spread": 0.75, "mix": 0.48},
                {"type": "nonlin", "kind": "nonlin", "time": 0.28, "tone": 0.65, "mod_depth": 0.15, "predelay": 0.04, "spread": 0.70, "mix": 0.35},
            ],
        },
        "gain": "-6.0dB",
        "score": (
            rest(60)
            + ("Eb2/1b@0.88 r/1b Bb2/0.5b@0.82 r/1.5b " * 20)
            + rest(140)
            + ("Eb2/1b@0.88 r/1b Bb2/0.5b@0.82 r/1.5b " * 11)
            + rest(36)
        ),
    },
    # 6. S3 (140..200b, 78 bpm 6/8): No-Input Mixer/Matrix/Springfb, Solina SideSat, Rings Soothe, Weather Surf/Glacier/Wind & Reverse/Bloom/Blackhole
    {
        "name": "midsider_sidesat_solina",
        "patch": "midsider-sidesat",
        "gain": "-5.0dB",
        "score": (
            rest(140)
            + "C3,G3,Bb3/12b@0.78 Ab2,Eb3,G3/12b@0.76 Bb2,F3,Ab3/12b@0.78 G2,D3,F3/12b@0.76 C3,G3,Bb3/12b@0.76 "
            + rest(160)
        ),
    },
    {
        "name": "dyneq_soothe_rings",
        "patch": "dyneq-soothe",
        "gain": "-3.5dB",
        "score": (
            rest(140)
            + "C5/3b@0.80 Bb4/1.5b@0.78 G4/1.5b@0.78 Ab4/3b@0.80 G4/3b@0.78 "
            "F4/3b@0.76 G4/1.5b@0.78 Bb4/1.5b@0.80 C5/6b@0.82 "
            "Db5/3b@0.82 C5/1.5b@0.80 Bb4/1.5b@0.78 G4/3b@0.78 F4/3b@0.76 "
            "Eb4/3b@0.76 G4/3b@0.78 C5/6b@0.76 r/12b "
            + rest(160)
        ),
    },
    {
        "name": "noinput_mixer_matrix_spring",
        "patch": "noinput-mixer",
        "gain": "-5.0dB",
        "score": (
            rest(140)
            + "C3/12b@0.78 Ab2/12b@0.76 Bb2/12b@0.78 G2/12b@0.76 C3/12b@0.74 "
            + rest(160)
        ),
    },
    {
        "name": "noinput_matrix_accent",
        "patch": "noinput-matrix",
        "gain": "-8.0dB",
        "score": (
            rest(146)
            + "G3/6b@0.74 r/6b Eb3/6b@0.72 r/6b F3/6b@0.74 r/6b D3/6b@0.72 r/12b "
            + rest(160)
        ),
    },
    {
        "name": "noinput_springfb_accent",
        "patch": "noinput-springfb",
        "gain": "-8.0dB",
        "score": (
            rest(152)
            + "C4/6b@0.72 r/6b Bb3/6b@0.70 r/6b Ab3/6b@0.72 r/18b "
            + rest(160)
        ),
    },
    # 7. Inline z91 Weather (rain, wind, surf, glacier, storm) through Reverse, Bloom & Blackhole Nonlin Reverb (S1, S3, S4, S5 coda)
    {
        "name": "z91_weather_bloom_blackhole",
        "patch": {
            "synth": {
                "layers": [
                    {"type": "weather", "weather": {"kind": "rain", "intensity": 0.55, "surface": 0.45, "gust": 0.40, "pitch": 0.42, "depth": 0.65, "spread": 0.85}},
                    {"type": "weather", "weather": {"kind": "wind", "intensity": 0.50, "surface": 0.52, "gust": 0.55, "pitch": 0.55, "depth": 0.70, "spread": 0.88}},
                ],
                "amp": "120ms 0 1 500ms",
            },
            "fx": [
                {"type": "nonlin", "kind": "bloom", "time": 0.65, "tone": 0.62, "mod_depth": 0.45, "predelay": 0.12, "spread": 0.85, "mix": 0.58},
                {"type": "nonlin", "kind": "blackhole", "time": 0.75, "tone": 0.58, "mod_depth": 0.50, "predelay": 0.10, "spread": 0.90, "mix": 0.50},
            ],
        },
        "gain": "-11.5dB",
        "score": (
            "Eb3/30b@0.72 Bb2/30b@0.70 "
            + rest(264)
            + "Eb3/36b@0.66"
        ),
    },
    {
        "name": "z91_weather_surf_glacier_rev",
        "patch": {
            "synth": {
                "layers": [
                    {"type": "weather", "weather": {"kind": "surf", "intensity": 0.60, "surface": 0.48, "gust": 0.50, "pitch": 0.38, "depth": 0.72, "spread": 0.86}},
                    {"type": "weather", "weather": {"kind": "glacier", "intensity": 0.55, "surface": 0.65, "gust": 0.45, "pitch": 0.45, "depth": 0.68, "spread": 0.84}},
                ],
                "amp": "90ms 0 1 480ms",
            },
            "fx": [
                {"type": "nonlin", "kind": "reverse", "time": 0.58, "tone": 0.68, "mod_depth": 0.35, "predelay": 0.10, "spread": 0.82, "mix": 0.62},
            ],
        },
        "gain": "-10.5dB",
        "score": (
            rest(140)
            + "C3/30b@0.74 G2/30b@0.72 "
            + rest(160)
        ),
    },
    # 8. S4 (200..280b, 144 bpm 4/4): Game Boy DMG-01, Syndrum Pultecdyn, JD-800 Deess, Prophet BSS901, Scrap Rail/Shard/Springcoil & Storm
    {
        "name": "wavechip_dmg01_arp",
        "patch": "wavechip-dmg01",
        "gain": "-5.5dB",
        "score": (
            rest(200)
            + ("C4/1b@0.84 r/1b Ab3/1b@0.82 r/1b Bb3/1b@0.84 r/1b Eb4/1b@0.82 r/1b " * 10)
            + rest(80)
        ),
    },
    {
        "name": "dyneq_pultecdyn_drums",
        "patch": "dyneq-pultecdyn",
        "gain": "-4.0dB",
        "score": (
            rest(200)
            + ("C2/1b@0.88 r/0.5b G2/0.5b@0.80 C3/1b@0.82 r/1b " * 20)
            + ("Eb2/1b@0.88 r/1b Bb2/0.5b@0.80 r/1.5b " * 11)
            + rest(36)
        ),
    },
    {
        "name": "dyneq_deess_jdglass",
        "patch": "dyneq-deess",
        "gain": "-4.5dB",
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
    {
        "name": "dyneq_bss901_prophet",
        "patch": "dyneq-bss901",
        "gain": "-5.5dB",
        "score": (
            rest(200)
            + ("C3,Eb3,G3/4b@0.80 Ab2,C3,Eb3/4b@0.78 Bb2,D3,F3/4b@0.80 Eb3,G3,Bb3/4b@0.78 " * 5)
            + rest(80)
        ),
    },
    {
        "name": "z91_scrap_rail_shard_storm",
        "patch": {
            "synth": {
                "layers": [
                    {"type": "scrap", "scrap": {"kind": "rail", "strike": 0.78, "decay": 0.55, "rattle": 0.55, "size": 0.58, "grit": 0.30, "spread": 0.76}},
                    {"type": "scrap", "scrap": {"kind": "shard", "strike": 0.74, "decay": 0.50, "rattle": 0.48, "size": 0.40, "grit": 0.22, "spread": 0.80}},
                    {"type": "scrap", "scrap": {"kind": "springcoil", "strike": 0.70, "decay": 0.58, "rattle": 0.42, "size": 0.52, "grit": 0.28, "spread": 0.72}},
                    {"type": "weather", "weather": {"kind": "storm", "intensity": 0.60, "surface": 0.55, "gust": 0.62, "pitch": 0.35, "depth": 0.65, "spread": 0.85}},
                ],
                "amp": "2ms 0 1 200ms",
            },
        },
        "gain": "-7.5dB",
        "score": (
            rest(200)
            + ("C3/2b@0.82 r/2b G3/1b@0.78 r/3b " * 10)
            + rest(80)
        ),
    },
]

song = {
    "meta": {
        "title": "Feedback Mixers, 16-Bit Wavechips, Mastering M/S & Dynamic EQ, Scrap Iron & Storm Clouds",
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
    "tail": "2.8s",
    "master": {
        "fx": [
            {"type": "limiter", "ceiling": "-1.2dB"},
        ]
    },
    "tracks": tracks,
}

OUT.write_text(json.dumps(song, indent=2) + "\n")
print(f"Wrote {OUT} ({len(tracks)} tracks, 360 beats)")
