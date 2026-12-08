#!/usr/bin/env python3
"""Generate chirpers14-t2 v17: 'EPROM Drum Machines, West-Coast LPGs, Auto-Swells, Fairground Automata & Vintage Fuzz' (z96).

Keeps chirpers14-t2's D minor world, 6-movement 4/4 + 126 bpm 3/4 waltz A-B-C-D-B'-A' rondo arc,
and signature D4-F4-G4-A4-C5-A4-G4-F4 motif while showcasing all 5 newly live z96 engines (all 25 modes):
- 15 new libguard-clean additive patches: eprom-* (x5), lpg-* (x5), swell-* (x5);
- 5 inline carousel + fuzz tracks covering all 5 automata and all 5 fuzz circuits.
"""
import json, pathlib, sys

OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else (
    pathlib.Path.home() / ".config" / "chirp" / "songs" / "chirpers14-t2.yaml"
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


# 324 beats (~201.6 s) in D minor across clear A - B - C - D - B' - A' rondo:
# A  (  0.. 56b,  76 bpm 4/4): Intimate dawn — QPAS Pad, Slowgear Guitar, Crystallo Vibes, Duckbloom Felt, Optomix Bass
# B  ( 56..116b, 114 bpm 4/4): Punchy 80s/West-Coast Funk — LinnDrum, DMX, SP-12, TR-707, Drumtraks, Buchla 292e, Serge, Vactrol Comb, Ampico+Fuzzface, Orchestrion+Tonebender, Bandorgan+Superfuzz
# C  (116..176b, 126 bpm 3/4): Paris/Amsterdam 3/4 Fairground Waltz — Gavioli+Velcro, Draaiorgel+Maestro, QPAS, Buchla 292e, Optomix
# D  (176..232b,  92 bpm 4/4): Ambient Swell Nocturne — Violinswell Nylon, Tapebloom Juno, Crystallo Vibes, Duckbloom Felt, QPAS, DMX pulse
# B' (232..288b, 114 bpm 4/4): Clean reprise of B groove (exact 56-beat return of EPROM + LPG + Fuzz/Carousel funk!)
# A' (288..324b,  76 bpm 4/4): Clean reprise of A dawn (QPAS, Slowgear, Crystallo, Duckbloom, Optomix fading coda)

A_BASS = "D2/8b@0.76 C2/8b@0.74 Bb1/8b@0.74 A1/8b@0.72 D2/8b@0.76 G1/8b@0.74 A1/8b@0.72 "  # 56b
B_BASS = (
    "D2/1b@0.84 r/0.5b D2/0.5b@0.78 F2/1b@0.82 G2/1b@0.84 "
    "A2/1b@0.82 r/0.5b G2/0.5b@0.78 F2/1b@0.80 E2/1b@0.82 "
) * 7  # 56b

B_SERGE = (
    "D4/0.5b@0.84 F4/0.5b@0.80 G4/1b@0.86 A4/0.5b@0.88 C5/0.5b@0.84 A4/1b@0.82 "
    "G4/0.5b@0.82 F4/0.5b@0.80 E4/1b@0.82 D4/1b@0.84 r/1b "
    "F4/0.5b@0.84 G4/0.5b@0.82 A4/1b@0.86 Bb4/1b@0.86 A4/1b@0.82 "
) * 4  # 48b (+ 8b phrase = 56b)
B_SERGE_56 = B_SERGE + "D4/1b@0.84 F4/1b@0.82 G4/1b@0.84 A4/1b@0.86 C5/1b@0.84 A4/1b@0.80 G4/1b@0.78 F4/1b@0.76 "

B_BUCHLA = (
    "D3,F3,A3/1b@0.82 r/1b C3,E3,G3/1b@0.80 r/1b "
    "Bb2,D3,F3/1b@0.82 r/1b A2,C3,E3/1b@0.80 r/1b "
) * 7  # 56b

B_VCOMB = (
    "D3/0.75b@0.80 r/0.25b F3/0.5b@0.76 G3/0.5b@0.78 A3/1b@0.82 r/1b "
    "C3/0.75b@0.78 r/0.25b E3/0.5b@0.76 G3/0.5b@0.78 A3/1b@0.80 r/1b "
) * 7  # 56b

B_DMX = "D2/1b@0.86 r/1b D2/0.5b@0.80 r/1.5b " * 14  # 56b
B_LINN = "r/1b G3/0.5b@0.84 r/1.5b G3/0.5b@0.82 r/0.5b " * 14  # 56b
B_SP12 = "r/0.5b E3/0.5b@0.78 r/0.5b E3/0.5b@0.76 r/1b E3/0.5b@0.80 r/0.5b " * 14  # 56b
B_TR707 = "r/1b D4/0.5b@0.78 r/2.5b " * 14  # 56b
B_DTRAKS = "r/3b A2/0.5b@0.80 A2/0.5b@0.78 " * 14  # 56b

B_AMPICO = "D3,F3,A3/1.5b@0.78 r/2.5b Bb2,D3,F3/1.5b@0.76 r/2.5b " * 7  # 56b
B_ORCH = "r/0.5b A3/0.5b@0.78 F4/0.5b@0.76 D4/0.5b@0.80 r/2b " * 14  # 56b
B_BAND = "D3/2b@0.78 r/2b C3/2b@0.76 r/2b " * 7  # 56b

tracks = [
    # 1. LPG Optomix (Make Noise dual-vactrol) — bass anchor across A..A'
    {
        "name": "lpg_optomix_bass",
        "patch": "lpg-optomix",
        "gain": "-10.5dB",
        "score": (
            A_BASS
            + B_BASS + "D2/2b@0.82 A1/2b@0.80 "
            + ("D2/1.5b@0.80 A2/1.5b@0.76 F2/1.5b@0.78 C2/1.5b@0.76 Bb1/1.5b@0.78 F2/1.5b@0.76 A1/1.5b@0.78 E2/1.5b@0.74 " * 5)
            + "D2/8b@0.74 C2/8b@0.72 Bb1/8b@0.72 A1/8b@0.70 D2/8b@0.74 G1/8b@0.72 A1/8b@0.70 "
            + B_BASS
            + "D2/8b@0.74 C2/8b@0.68 Bb1/8b@0.62 D2/12b@0.46"
        ),
    },
    # 2. LPG QPAS (Make Noise 4-core radiating stereo filter) — warm chords in A, C waltz, D, A'
    {
        "name": "lpg_qpas_pad",
        "patch": "lpg-qpas",
        "gain": "-9.0dB",
        "score": (
            "D3,A3,F4/8b@0.78 C3,G3,E4/8b@0.76 Bb2,F3,D4/8b@0.76 A2,E3,C4/8b@0.74 "
            "D3,A3,F4/8b@0.80 G2,D3,Bb3/8b@0.78 A2,E3,C4/8b@0.76 "
            + rest(60)
            + ("D3,F3,A3/3b@0.76 C3,E3,G3/3b@0.74 Bb2,D3,F3/3b@0.76 A2,C3,E3/3b@0.74 " * 5)
            + "D3,A3,F4/8b@0.74 Bb2,F3,D4/8b@0.72 G2,D3,Bb3/8b@0.74 A2,E3,C4/8b@0.72 "
            "D3,A3,F4/8b@0.74 C3,G3,E4/8b@0.72 Bb2,F3,D4/8b@0.70 "
            + rest(56)
            + "D3,A3,F4/8b@0.76 C3,G3,E4/8b@0.70 Bb2,F3,D4/8b@0.62 D3,A3,F4/12b@0.44"
        ),
    },
    # 3. Swell Slowgear (1979 Boss SG-1 on electric guitar) — lyrical motif in A and A'
    {
        "name": "swell_slowgear_motif",
        "patch": "swell-slowgear",
        "gain": "-8.0dB",
        "score": (
            rest(8)
            + "D4/2b@0.82 F4/1b@0.80 G4/1b@0.82 A4/2b@0.86 C5/1b@0.84 A4/1b@0.82 "
            "G4/2b@0.80 F4/2b@0.78 D4/4b@0.76 "
            "F4/2b@0.80 G4/1b@0.80 A4/1b@0.82 D5/2b@0.86 C5/2b@0.82 "
            "Bb4/2b@0.80 A4/2b@0.78 G4/2b@0.76 A4/6b@0.74 "
            + rest(232)
            + "D4/2b@0.80 F4/1b@0.78 G4/1b@0.80 A4/2b@0.84 C5/1b@0.82 A4/1b@0.78 "
            "G4/2b@0.74 F4/2b@0.70 D4/4b@0.64 "
            "F4/2b@0.60 G4/2b@0.56 A4/4b@0.50 F4/4b@0.44 D4/8b@0.38"
        ),
    },
    # 4. Swell Crystallo (octave-up crystalline micro-grain swell on vibes) — A, D, A'
    {
        "name": "swell_crystallo_vibes",
        "patch": "swell-crystallo",
        "gain": "-9.5dB",
        "score": (
            "D4,A4/16b@0.72 Bb3,F4/16b@0.70 D4,A4/16b@0.72 A3,E4/8b@0.68 "
            + rest(120)
            + "D4,A4/16b@0.72 G3,D4/16b@0.70 Bb3,F4/16b@0.70 A3,E4/8b@0.68 "
            + rest(56)
            + "D4,A4/16b@0.68 Bb3,F4/8b@0.58 D4,A4/12b@0.42"
        ),
    },
    # 5. Swell Duckbloom (envelope-ducked halo on felt piano) — A, D, A'
    {
        "name": "swell_duckbloom_felt",
        "patch": "swell-duckbloom",
        "gain": "-8.5dB",
        "score": (
            "D3,F3,A3/4b@0.78 r/4b C3,E3,G3/4b@0.76 r/4b Bb2,D3,F3/4b@0.76 r/4b A2,C3,E3/4b@0.74 r/4b "
            "D3,F3,A3/4b@0.78 r/4b G2,Bb2,D3/4b@0.76 r/4b A2,C3,E3/4b@0.74 r/4b "
            + rest(120)
            + "D3,F3,A3/4b@0.74 r/4b Bb2,D3,F3/4b@0.72 r/4b G2,Bb2,D3/4b@0.74 r/4b A2,C3,E3/4b@0.72 r/4b "
            "D3,F3,A3/4b@0.74 r/4b C3,E3,G3/4b@0.72 r/4b Bb2,D3,F3/4b@0.70 r/4b "
            + rest(56)
            + "D3,F3,A3/4b@0.74 r/4b C3,E3,G3/4b@0.68 r/4b Bb2,D3,F3/4b@0.60 r/4b D3,F3,A3/6b@0.46 r/6b"
        ),
    },
    # 6. Swell Violinswell (bowed nylon swell) — D nocturne solo
    {
        "name": "swell_violinswell_lead",
        "patch": "swell-violinswell",
        "gain": "-7.5dB",
        "score": (
            rest(176)
            + "D4/4b@0.80 F4/2b@0.78 G4/2b@0.82 A4/6b@0.84 r/2b "
            "C5/4b@0.82 A4/2b@0.78 G4/2b@0.78 F4/4b@0.76 D4/4b@0.74 "
            "F4/4b@0.78 G4/4b@0.80 A4/4b@0.82 G4/4b@0.76 F4/4b@0.74 D4/8b@0.70 "
            + rest(92)
        ),
    },
    # 7. Swell Tapebloom (magnetic tape swell on Juno) — D nocturne velvet wash
    {
        "name": "swell_tapebloom_juno",
        "patch": "swell-tapebloom",
        "gain": "-10.5dB",
        "score": (
            rest(176)
            + "D3,A3/16b@0.72 Bb2,F3/16b@0.70 G2,D3/16b@0.72 A2,E3/8b@0.70 "
            + rest(92)
        ),
    },
    # 8. LPG Sergeres (1975 Serge pingable VCF) — signature funk hook in B and clean B' return
    {
        "name": "lpg_sergeres_hook",
        "patch": "lpg-sergeres",
        "gain": "-9.5dB",
        "score": rest(56) + B_SERGE_56 + rest(120) + B_SERGE_56 + rest(36),
    },
    # 9. LPG Buchla 292e (1973 CdS vactrol LPG) — funky plucks in B, C 3/4 waltz, and B' return
    {
        "name": "lpg_buchla292_plucks",
        "patch": "lpg-buchla292",
        "gain": "-10.5dB",
        "score": (
            rest(56)
            + B_BUCHLA + "D3,F3,A3/2b@0.80 r/2b "
            + ("D4/1b@0.80 F4/1b@0.76 A4/1b@0.82 G4/1b@0.78 F4/1b@0.76 E4/1b@0.76 " * 10)
            + rest(56)
            + B_BUCHLA
            + rest(36)
        ),
    },
    # 10. LPG Vactrol Comb — driving resonant arp in B and B' return
    {
        "name": "lpg_vactrolcomb_arp",
        "patch": "lpg-vactrolcomb",
        "gain": "-11.0dB",
        "score": rest(56) + B_VCOMB + rest(120) + B_VCOMB + rest(36),
    },
    # 11. Eprom Oberheim DMX — booming kick in B, soft D heartbeat, and B' return
    {
        "name": "eprom_dmx_kick",
        "patch": "eprom-dmx",
        "gain": "-9.5dB",
        "score": (
            rest(56) + B_DMX + rest(4)
            + rest(60)
            + ("D2/2b@0.68 r/6b " * 7)
            + B_DMX + rest(36)
        ),
    },
    # 12. Eprom LinnDrum LM-2 — crisp 8-bit mu-law snare in B and B' return
    {
        "name": "eprom_linndrum_snare",
        "patch": "eprom-linndrum",
        "gain": "-10.5dB",
        "score": rest(56) + B_LINN + rest(120) + B_LINN + rest(36),
    },
    # 13. Eprom E-mu SP-12 — gritty 12-bit syncopated percussion in B and B' return
    {
        "name": "eprom_sp12_perc",
        "patch": "eprom-sp12",
        "gain": "-11.5dB",
        "score": rest(56) + B_SP12 + rest(120) + B_SP12 + rest(36),
    },
    # 14. Eprom Roland TR-707 — crisp Chicago-house clap in B and B' return
    {
        "name": "eprom_tr707_clap",
        "patch": "eprom-tr707",
        "gain": "-11.5dB",
        "score": rest(56) + B_TR707 + rest(120) + B_TR707 + rest(36),
    },
    # 15. Eprom Sequential Drumtraks — punchy tom fills in B and B' return
    {
        "name": "eprom_drumtraks_toms",
        "patch": "eprom-drumtraks",
        "gain": "-11.5dB",
        "score": rest(56) + B_DTRAKS + rest(120) + B_DTRAKS + rest(36),
    },
    # 16. Inline Carousel Ampico (honky-tonk player piano) + Fuzz Fuzzface (1966 Germanium) — B & B'
    {
        "name": "z96_carousel_ampico_fuzzface",
        "patch": {
            "synth": {"layers": [{"type": "carousel", "carousel": {"kind": "ampico", "crank": 0.62, "register": 0.56, "age": 0.32, "perc": 0.55, "cabinet": 0.45, "spread": 0.68}}], "amp": "4ms 0 1 180ms"},
            "fx": [{"type": "fuzz", "kind": "fuzzface", "fuzz": 0.62, "bias": 0.52, "tone": 0.58, "sag": 0.32, "spread": 0.45, "mix": 0.72}],
        },
        "gain": "-13.5dB",
        "score": rest(56) + B_AMPICO + rest(120) + B_AMPICO + rest(36),
    },
    # 17. Inline Carousel Orchestrion + Fuzz Tonebender Mk II — B & B'
    {
        "name": "z96_carousel_orch_tonebender",
        "patch": {
            "synth": {"layers": [{"type": "carousel", "carousel": {"kind": "orchestrion", "crank": 0.64, "register": 0.62, "age": 0.30, "perc": 0.58, "cabinet": 0.46, "spread": 0.70}}], "amp": "4ms 0 1 180ms"},
            "fx": [{"type": "fuzz", "kind": "tonebender", "fuzz": 0.64, "bias": 0.50, "tone": 0.62, "sag": 0.30, "spread": 0.48, "mix": 0.68}],
        },
        "gain": "-14.0dB",
        "score": rest(56) + B_ORCH + rest(120) + B_ORCH + rest(36),
    },
    # 18. Inline Carousel Bandorgan (Wurlitzer 150) + Fuzz Superfuzz — B & B'
    {
        "name": "z96_carousel_band_superfuzz",
        "patch": {
            "synth": {"layers": [{"type": "carousel", "carousel": {"kind": "bandorgan", "crank": 0.66, "register": 0.52, "age": 0.28, "perc": 0.45, "cabinet": 0.50, "spread": 0.72}}], "amp": "6ms 0 1 200ms"},
            "fx": [{"type": "fuzz", "kind": "superfuzz", "fuzz": 0.65, "bias": 0.50, "tone": 0.55, "sag": 0.35, "spread": 0.50, "mix": 0.65}],
        },
        "gain": "-14.0dB",
        "score": rest(56) + B_BAND + rest(120) + B_BAND + rest(36),
    },
    # 19. Inline Carousel Gavioli (Paris fairground organ) + Fuzz Velcro — C 3/4 waltz lead
    {
        "name": "z96_carousel_gavioli_velcro",
        "patch": {
            "synth": {"layers": [{"type": "carousel", "carousel": {"kind": "gavioli", "crank": 0.68, "register": 0.65, "age": 0.35, "perc": 0.60, "cabinet": 0.52, "spread": 0.76}}], "amp": "6ms 0 1 200ms"},
            "fx": [{"type": "fuzz", "kind": "velcro", "fuzz": 0.58, "bias": 0.44, "tone": 0.62, "sag": 0.40, "spread": 0.48, "mix": 0.45}],
        },
        "gain": "-11.0dB",
        "score": (
            rest(116)
            + (
                "D4/1b@0.84 F4/1b@0.80 A4/1b@0.86 G4/1b@0.82 F4/1b@0.80 E4/1b@0.80 "
                "D4/1b@0.84 A4/1b@0.86 C5/1b@0.88 A4/1b@0.84 G4/1b@0.82 F4/1b@0.80 "
                * 5
            )
            + rest(148)
        ),
    },
    # 20. Inline Carousel Draaiorgel (Amsterdam street organ) + Fuzz Maestro FZ-1 — C 3/4 waltz chords
    {
        "name": "z96_carousel_draai_maestro",
        "patch": {
            "synth": {"layers": [{"type": "carousel", "carousel": {"kind": "draaiorgel", "crank": 0.64, "register": 0.58, "age": 0.38, "perc": 0.48, "cabinet": 0.50, "spread": 0.74}}], "amp": "8ms 0 1 220ms"},
            "fx": [{"type": "fuzz", "kind": "maestro", "fuzz": 0.60, "bias": 0.52, "tone": 0.56, "sag": 0.30, "spread": 0.46, "mix": 0.42}],
        },
        "gain": "-12.0dB",
        "score": (
            rest(116)
            + ("D5/3b@0.78 C5/3b@0.76 Bb4/3b@0.76 A4/3b@0.78 " * 5)
            + rest(148)
        ),
    },
]

song = {
    "meta": {
        "title": "EPROM Drum Machines, West-Coast LPGs, Auto-Swells, Fairground Automata & Vintage Fuzz",
        "artist": "chirper-one",
    },
    "tempo": [
        {"at": "0b",   "bpm": 76,  "meter": "4/4"},
        {"at": "56b",  "bpm": 114, "meter": "4/4"},
        {"at": "116b", "bpm": 126, "meter": "3/4"},
        {"at": "176b", "bpm": 92,  "meter": "4/4"},
        {"at": "232b", "bpm": 114, "meter": "4/4"},
        {"at": "288b", "bpm": 76,  "meter": "4/4"},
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
print(f"Wrote {OUT} ({len(tracks)} tracks, 324 beats)")
