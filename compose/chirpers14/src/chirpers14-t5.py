#!/usr/bin/env python3
"""Generator for chirpers14-t5 v5 (live z109 pin e31c1553):
G-Major Motorik Carnival — World Mallets, Latin Strings, Stompbox Compressors, Saxophones, Archtops & Tube Preamps.

Keeps chirpers14-t5's 6-movement 380-beat (195.4 s) Motorik-Carnival form (132 bpm 4/4 G Major ->
108 bpm 9/8 E Harmonic Minor -> 148 bpm 4/4 G Mixolydian -> 84 bpm 3/4 hushed Ab Lydian valley ->
132 bpm 4/4 faithful reprise -> 108 bpm 9/8 grand finale) while showcasing ALL 30 newly live z109
modes:
  - 15 new libguard-clean additive patches:
    - `worldmallet-*` x5 (`ranat`, `amadinda`, `txalaparta`, `kulintang`, `bianzhong`)
    - `latinstring-*` x5 (`cuatro`, `cavaquinho`, `bandurria`, `caipira`, `requinto`)
    - `stompcomp-*` x5 (`dynacomp`, `ross`, `cs2`, `squeezer`, `cali76`) paired with all 5 inline `preamp`
      tube studio preamplifiers (`redd47`, `v76`, `portico`, `ua610`, `avalon737`)
  - All 5 inline `saxfamily` solo jazz/concert horns (`soprano`, `alto`, `tenor`, `baritone`, `basssax`)
  - All 5 inline `archtop` carved jazz/hollowbody/resonator/lap-steel guitars (`gibsonl5`, `whitefalcon`,
    `tricone`, `weissenborn`, `fryingpan`)
"""

from __future__ import annotations

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "songs" / "chirpers14-t5.yaml"

# Exact arithmetic form (380 beats, ~195.4 s)
S1, S2, S3, S4, S5, S6, END = 0, 64, 136, 200, 248, 320, 380


def fmt(x: float) -> str:
    if abs(x - round(x)) < 1e-6:
        return str(int(round(x)))
    return f"{x:.4f}".rstrip("0").rstrip(".")


def pts_list(pairs: list[tuple[float, float]]) -> list[list]:
    return [[f"{fmt(b)}b", round(v, 3)] for b, v in pairs]


class Lane:
    def __init__(self) -> None:
        self.toks: list[str] = []
        self.beat: float = 0.0

    def seek(self, target: float) -> None:
        d = round(target - self.beat, 6)
        if d < -1e-6:
            raise ValueError(f"backward seek {self.beat} -> {target}")
        if d > 1e-6:
            self.toks.append(f"R/{fmt(d)}b")
            self.beat = round(self.beat + d, 6)

    def add(self, pitch: str, dur: float, vel: float) -> None:
        self.toks.append(f"{pitch}/{fmt(dur)}b@{vel:.2f}")
        self.beat = round(self.beat + dur, 6)

    def finish(self, end: float = END) -> str:
        self.seek(end)
        return " ".join(self.toks)


def build_song() -> dict:
    # ------------------------------------------------------------------
    # 1. ALL 5 NEW STOMPCOMP PATCHES + ALL 5 INLINE PREAMP STUDIO UNITS
    # ------------------------------------------------------------------
    t_dyna = Lane()      # stompcomp-dynacomp + preamp redd47 (S1 & S5 Motorik lead + S6 9/8 finale)
    t_ross = Lane()      # stompcomp-ross + preamp v76 (S2 9/8 chords & S4 hushed Ab Lydian)
    t_cs2 = Lane()       # stompcomp-cs2 + preamp portico (S2 9/8 snappy arps & S5 counter)
    t_squeezer = Lane()  # stompcomp-squeezer + preamp ua610 (S1 & S5 funk-motorik chops)
    t_cali76 = Lane()    # stompcomp-cali76 + preamp avalon737 (S3 148 bpm Mixolydian crunch)

    g_theme = [
        ("G4", 1.25, 0.84), ("B4", 0.75, 0.78), ("D5", 1.0, 0.86), ("E5", 1.0, 0.84),
        ("F#5", 1.25, 0.88), ("D5", 0.75, 0.78), ("B4", 2.0, 0.80),
        ("A4", 1.25, 0.80), ("B4", 0.75, 0.76), ("C5", 1.0, 0.82), ("E5", 1.0, 0.86),
        ("D5", 1.0, 0.84), ("B4", 1.0, 0.80), ("G4", 2.0, 0.80),
    ]
    for start in [S1, S1 + 16, S1 + 32, S1 + 48, S5, S5 + 16, S5 + 32, S5 + 48]:
        t_dyna.seek(start)
        for p, d, v in g_theme:
            t_dyna.add(p, d, v)
    for bar in range(11):
        b0 = S6 + bar * 4.5
        t_dyna.seek(b0)
        if bar == 10:
            t_dyna.add("G4,B4,D5", 3.5, 0.62)
        else:
            seq = [("C5", 1.5, 0.80), ("E5", 1.5, 0.84), ("G5", 1.5, 0.82)] if bar % 2 == 0 else [("F5", 1.5, 0.84), ("D5", 1.5, 0.80), ("C5", 1.5, 0.78)]
            for p, d, v in seq:
                t_dyna.add(p, d, v)

    em_ch = ["E3,G3,B3,D#4", "C3,E3,G3,B3", "A2,C3,E3,G3", "B2,D#3,F#3,A3"]
    for bar in range(16):
        t_ross.seek(S2 + bar * 4.5)
        t_ross.add(em_ch[bar % 4], 4.0, 0.64)
    ab_ch = ["Ab3,C4,Eb4,G4", "Bb3,D4,F4,Ab4", "F3,Ab3,C4,Eb4", "Eb3,G3,Bb3,D4"]
    for i in range(4):
        t_ross.seek(S4 + i * 12)
        t_ross.add(ab_ch[i], 10.8, 0.24)

    for bar in range(16):
        b0 = S2 + bar * 4.5
        arp = [["E4", "G4", "B4", "D#5"], ["C4", "E4", "G4", "B4"], ["A4", "C5", "E5", "G5"], ["B4", "D#5", "F#5", "A5"]][bar % 4]
        for i, off in enumerate([0.0, 1.0, 2.0, 3.5]):
            t_cs2.seek(b0 + off)
            t_cs2.add(arp[i], 0.75, 0.72)
    for bar in range(16):
        b0 = S5 + bar * 4
        for off in (0.5, 2.5):
            t_cs2.seek(b0 + off)
            t_cs2.add(["G4,B4", "A4,C5", "B4,D5", "C5,E5"][bar % 4], 0.45, 0.70)

    g_ch = ["G3,B3,D4", "C4,E4,G4", "D4,F#4,A4", "E3,G3,B3"]
    for start in (S1, S5):
        for bar in range(16):
            b0 = start + bar * 4
            ch = g_ch[(bar // 2) % 4]
            for off, d in [(0.0, 0.45), (0.75, 0.40), (1.5, 0.45), (2.5, 0.45), (3.25, 0.45)]:
                t_squeezer.seek(b0 + off)
                t_squeezer.add(ch, d, 0.72)

    gmix_ch = ["G3,B3,D4,F4", "F3,A3,C4,E4", "C3,E3,G3,Bb3", "D3,F#3,A3,C4"]
    for bar in range(16):
        b0 = S3 + bar * 4
        ch = gmix_ch[(bar // 2) % 4]
        for off, d in [(0.0, 0.65), (1.0, 0.50), (1.75, 0.50), (2.75, 0.60), (3.5, 0.40)]:
            t_cali76.seek(b0 + off)
            t_cali76.add(ch, d, 0.78)

    # ------------------------------------------------------------------
    # 2. ALL 5 NEW WORLDMALLET PATCHES (ranat, amadinda, txalaparta, kulintang, bianzhong)
    # ------------------------------------------------------------------
    t_ranat = Lane()       # S1, S3 & S5 Thai hardwood rapid bursts
    t_amadinda = Lane()    # S1, S3 & S5 Ugandan royal interlocking log polyrhythms
    t_txalaparta = Lane()  # S2 & S6 Basque 9/8 dual-plank vertical drive
    t_kulintang = Lane()   # S2 & S6 Mindanao 9/8 bronze kettle-gong carnival hook
    t_bianzhong = Lane()   # S4 hushed Ab-Lydian dual-tone imperial bells & S6 cadence

    for start, bars, sc in [(S1, 16, ["G4", "A4", "B4", "D5", "E5"]), (S3, 16, ["G4", "A4", "B4", "D5", "F5"]), (S5, 16, ["G4", "A4", "B4", "D5", "E5"])]:
        for bar in range(bars):
            b0 = start + bar * 4
            for k in range(4):
                t_ranat.seek(b0 + k + 0.25)
                t_ranat.add(sc[(bar + k * 2) % 5], 0.35, 0.70 if k % 2 == 0 else 0.58)

    for start, bars in [(S1, 16), (S3, 16), (S5, 16)]:
        for bar in range(bars):
            b0 = start + bar * 4
            for off, idx in [(0.0, 0), (0.5, 2), (1.5, 1), (2.0, 3), (3.0, 4)]:
                t_amadinda.seek(b0 + off)
                t_amadinda.add(["G3", "A3", "B3", "D4", "E4"][(idx + bar) % 5], 0.35, 0.72)

    for start, bars in [(S2, 16), (S6, 11)]:
        for bar in range(bars):
            b0 = start + bar * 4.5
            for off, p in [(0.0, "E3"), (0.75, "B3"), (1.5, "E3"), (2.5, "G3"), (3.25, "B3")]:
                t_txalaparta.seek(b0 + off)
                t_txalaparta.add(p, 0.35, 0.76)

    for start, bars in [(S2, 16), (S6, 10)]:
        for bar in range(bars):
            b0 = start + bar * 4.5
            mel = ["E4", "G4", "B4", "C5", "B4"] if bar % 2 == 0 else ["D#5", "B4", "A4", "G4", "E4"]
            for i, off in enumerate([0.0, 0.75, 1.5, 2.25, 3.25]):
                t_kulintang.seek(b0 + off)
                t_kulintang.add(mel[i], 0.55, 0.74)

    for i in range(4):
        t_bianzhong.seek(S4 + i * 12 + 1.5)
        t_bianzhong.add(["Ab4", "Bb4", "C5", "Eb5"][i], 8.5, 0.28)
    for bar in range(0, 10, 2):
        t_bianzhong.seek(S6 + bar * 4.5)
        t_bianzhong.add(["G4", "C5", "D5", "F5", "G4"][bar // 2], 4.0, 0.62)

    # ------------------------------------------------------------------
    # 3. ALL 5 NEW LATINSTRING PATCHES (cuatro, cavaquinho, bandurria, caipira, requinto)
    # ------------------------------------------------------------------
    t_cuatro = Lane()     # S1 & S5 Venezuelan Llanero syncopated joropo strums
    t_cavaq = Lane()      # S1, S3 & S5 Brazilian bright carnival sparkle
    t_bandurria = Lane()  # S2 & S6 Spanish 12-string shimmering 9/8 tremolos
    t_caipira = Lane()    # S3 148 bpm G-Mixolydian 10-string octave bloom
    t_requinto = Lane()   # S2 9/8 Bolero counter-line & S4 hushed Ab-Lydian sigh

    for start in (S1, S5):
        for bar in range(16):
            b0 = start + bar * 4
            ch = g_ch[(bar // 2) % 4]
            for off in (0.5, 1.25, 2.25, 3.5):
                t_cuatro.seek(b0 + off)
                t_cuatro.add(ch, 0.35, 0.70)

    for start in (S1, S3, S5):
        for bar in range(16):
            b0 = start + bar * 4
            notes = ["G4", "B4", "D5", "E5"] if start != S3 else ["G4", "B4", "D5", "F5"]
            for i, off in enumerate([0.25, 1.25, 2.0, 3.0]):
                t_cavaq.seek(b0 + off)
                t_cavaq.add(notes[(bar + i) % 4], 0.32, 0.68)

    for start, bars in [(S2, 16), (S6, 11)]:
        for bar in range(bars):
            b0 = start + bar * 4.5
            for i, off in enumerate([0.0, 1.5, 3.0]):
                t_bandurria.seek(b0 + off)
                t_bandurria.add(["E4,G4", "B4,D#5", "C5,E5"][(bar + i) % 3], 1.2, 0.66)

    for bar in range(16):
        b0 = S3 + bar * 4
        t_caipira.seek(b0)
        t_caipira.add(gmix_ch[(bar // 2) % 4], 1.75, 0.74)
        t_caipira.seek(b0 + 2.0)
        t_caipira.add(gmix_ch[(bar // 2) % 4], 1.75, 0.68)

    for bar in range(0, 16, 2):
        b0 = S2 + bar * 4.5
        t_requinto.seek(b0 + 1.5)
        for p, d in [("B4", 1.5), ("C5", 1.5), ("B4", 1.5), ("G4", 1.5), ("F#4", 1.5)]:
            t_requinto.add(p, d, 0.70)
    for i in range(4):
        t_requinto.seek(S4 + i * 12 + 3.0)
        t_requinto.add(["Eb5", "D5", "C5", "Ab4"][i], 7.5, 0.24)

    # ------------------------------------------------------------------
    # 4. ALL 5 INLINE SAXFAMILY HORNS (soprano, alto, tenor, baritone, basssax)
    # ------------------------------------------------------------------
    t_soprano = Lane()   # S2 9/8 soaring carnival melody & S6 finale
    t_alto = Lane()      # S1 & S5 Motorik brass riff & S6 finale
    t_tenor = Lane()     # S1/S5 harmony & S4 hushed midnight subtone ballad
    t_bari = Lane()      # S2 9/8 & S6 punchy low-A carnival honk
    t_basssax = Lane()   # S3 148 bpm Mixolydian cavernous bass-sax drive

    sop_98 = [("E5", 1.5, 0.80), ("F#5", 1.5, 0.78), ("G5", 1.5, 0.84), ("F#5", 1.5, 0.78), ("E5", 1.5, 0.80), ("D#5", 1.5, 0.82)]
    for rep in range(8):
        t_soprano.seek(S2 + rep * 9.0)
        for p, d, v in sop_98:
            t_soprano.add(p, d, v)
    for rep in range(5):
        t_soprano.seek(S6 + rep * 9.0)
        for p, d, v in sop_98:
            t_soprano.add(p, d, v)

    for start in (S1, S5):
        for bar in range(0, 16, 4):
            t_alto.seek(start + bar * 4 + 8.0)
            for p, d in [("B4", 1.5), ("D5", 1.5), ("E5", 2.0), ("D5", 1.5), ("B4", 1.5)]:
                t_alto.add(p, d, 0.74)

    for i in range(4):
        t_tenor.seek(S4 + i * 12)
        t_tenor.add(["C4", "D4", "Eb4", "G4"][i], 9.5, 0.26)
    for bar in range(0, 10, 2):
        t_tenor.seek(S6 + bar * 4.5 + 1.5)
        t_tenor.add(["G4", "E4", "C4", "D4", "G4"][bar // 2], 2.8, 0.70)

    for start, bars in [(S2, 16), (S6, 11)]:
        for bar in range(bars):
            b0 = start + bar * 4.5
            r = ["E2", "C2", "A2", "B2"][bar % 4]
            t_bari.seek(b0)
            t_bari.add(r, 1.3, 0.82)
            t_bari.seek(b0 + 1.5)
            t_bari.add(r, 1.3, 0.76)
            t_bari.seek(b0 + 3.0)
            t_bari.add(r, 1.2, 0.78)

    for bar in range(16):
        b0 = S3 + bar * 4
        r = ["G1", "F1", "C2", "D2"][(bar // 2) % 4]
        t_basssax.seek(b0)
        t_basssax.add(r, 1.5, 0.86)
        t_basssax.seek(b0 + 2.0)
        t_basssax.add(r, 1.5, 0.82)

    # ------------------------------------------------------------------
    # 5. ALL 5 INLINE ARCHTOP GUITARS (gibsonl5, whitefalcon, tricone, weissenborn, fryingpan)
    # ------------------------------------------------------------------
    t_l5 = Lane()       # S1 & S4 warm jazz archtop comping
    t_falcon = Lane()   # S1 & S5 Filter'Tron Bigsby shimmer chords
    t_tricone = Lane()  # S2 9/8 German-silver metallic resonator stabs
    t_weiss = Lane()    # S4 hushed Hawaiian koa lap-steel glide
    t_fpan = Lane()     # S3 148 bpm Rickenbacker horseshoe lap-steel lead

    for bar in range(0, 16, 2):
        t_l5.seek(S1 + bar * 4)
        t_l5.add(g_ch[(bar // 2) % 4], 3.5, 0.64)
    for i in range(4):
        t_l5.seek(S4 + i * 12 + 0.5)
        t_l5.add(ab_ch[i], 9.0, 0.24)

    for start in (S1, S5):
        for bar in range(1, 16, 2):
            t_falcon.seek(start + bar * 4)
            t_falcon.add(g_ch[(bar // 2) % 4], 3.4, 0.68)

    for bar in range(16):
        b0 = S2 + bar * 4.5
        t_tricone.seek(b0 + 2.25)
        t_tricone.add(em_ch[bar % 4], 1.75, 0.66)

    for i in range(4):
        t_weiss.seek(S4 + i * 12 + 4.5)
        t_weiss.add(["G4", "F4", "Eb4", "C4"][i], 6.5, 0.26)

    fp_mel = [("G4", 1.0, 0.82), ("Bb4", 0.5, 0.78), ("B4", 1.5, 0.86), ("D5", 1.0, 0.84), ("F5", 1.5, 0.88), ("D5", 0.5, 0.80), ("B4", 2.0, 0.82)]
    for rep in range(8):
        t_fpan.seek(S3 + rep * 8)
        for p, d, v in fp_mel:
            t_fpan.add(p, d, v)

    # ------------------------------------------------------------------
    # 6. FOUNDATION: BASS & MOTORIK / 9/8 DRUMS (SILENT IN S4 VALLEY!)
    # ------------------------------------------------------------------
    t_bass = Lane()
    t_kit = Lane()

    for bar in range(16):
        b0 = S1 + bar * 4
        r = ["G1", "C2", "D2", "E1"][(bar // 2) % 4]
        for k in range(8):
            t_bass.seek(b0 + k * 0.5)
            t_bass.add(r, 0.42, 0.88 if k % 2 == 0 else 0.74)
    for bar in range(16):
        b0 = S3 + bar * 4
        r = ["G1", "F1", "C2", "D2"][(bar // 2) % 4]
        for k in range(4):
            t_bass.seek(b0 + k)
            t_bass.add(r, 0.82, 0.86)
    for bar in range(16):
        b0 = S5 + bar * 4
        r = ["G1", "C2", "D2", "E1"][(bar // 2) % 4]
        for k in range(8):
            t_bass.seek(b0 + k * 0.5)
            t_bass.add(r, 0.42, 0.88 if k % 2 == 0 else 0.74)

    # Relentless Neu!/Can Motorik 4/4 (S1, S3, S5) + bouncy 9/8 carnival pulse (S2, S6)
    def add_motorik(start: float) -> None:
        for bar in range(16):
            b0 = start + bar * 4
            for off, p, v in [
                (0.0, "C2", 0.96), (0.5, "C2,F#4", 0.78), (1.0, "D3", 0.94), (1.5, "C2,F#4", 0.82),
                (2.0, "C2", 0.94), (2.5, "F#4", 0.62), (2.75, "C2", 0.76), (3.0, "D3", 0.96), (3.5, "A4", 0.68),
            ]:
                t_kit.seek(b0 + off)
                t_kit.add(p, 0.16, v)

    def add_carnival(start: float, bars: int) -> None:
        for bar in range(bars):
            b0 = start + bar * 4.5
            for off, p, v in [(0.0, "C2", 0.94), (0.75, "F#4", 0.54), (1.5, "D3", 0.90), (2.25, "F#4", 0.52), (3.0, "C2", 0.88), (3.5, "D3", 0.84), (4.0, "A4", 0.60)]:
                t_kit.seek(b0 + off)
                t_kit.add(p, 0.16, v)

    add_motorik(S1)
    add_carnival(S2, 16)
    add_motorik(S3)
    add_motorik(S5)
    add_carnival(S6, 11)

    return {
        "meta": {
            "title": "G-Major Motorik Carnival — World Mallets, Latin Strings, Stompbox Compressors, Saxophones, Archtops & Tube Preamps",
            "artist": "chirpers",
            "album": "Demo Tape",
            "track": 5,
        },
        "about": (
            "Demo Tape t5 v5 (live z109 pin e31c1553): keeps t5's 380-beat (195.4 s) G-Major "
            "Motorik / 9/8 E-Harmonic-Minor Carnival / 4/4 G-Mixolydian / 3/4 hushed Ab-Lydian "
            "valley form while showcasing all 30 newly live z109 modes: 15 new libguard-clean "
            "patches (worldmallet-* x5, latinstring-* x5, stompcomp-* x5) paired with all 5 inline "
            "preamp tube studio preamps, all 5 inline saxfamily horns, and all 5 inline archtop guitars."
        ),
        "event_stable": True,
        "tempo": [
            {"at": f"{S1}b", "bpm": 132, "meter": "4/4"},
            {"at": f"{S2}b", "bpm": 108, "meter": "9/8"},
            {"at": f"{S3}b", "bpm": 148, "meter": "4/4"},
            {"at": f"{S4}b", "bpm": 84,  "meter": "3/4"},
            {"at": f"{S5}b", "bpm": 132, "meter": "4/4"},
            {"at": f"{S6}b", "bpm": 108, "meter": "9/8"},
        ],
        "tracks": [
            # --- 1. STOMPCOMP x5 (NEW PATCHES) + PREAMP x5 (INLINE) ---
            {
                "name": "stompcomp-dynacomp-redd47",
                "gain": "-5.0dB",
                "pan": -0.18,
                "auto": {
                    "sus": {"points": pts_list([(0, 0.56), (48, 0.86), (248, 0.62), (350, 0.88)])},
                },
                "patch": {
                    "extends": "stompcomp-dynacomp",
                    "fx": [
                        {
                            "type": "stompcomp", "kind": "dynacomp",
                            "sustain": {"value": 0.52, "mod": [{"src": "auto.sus", "amount": 0.42}]},
                            "attack": 0.36, "tone": 0.68, "grit": 0.46, "spread": 0.68, "mix": 0.92,
                        },
                        "preamp kind=redd47 gain=0.58 silk=0.60 air=0.60 hpf=0.22 spread=0.46 mix=0.90",
                    ],
                },
                "score": t_dyna.finish(),
            },
            {
                "name": "stompcomp-ross-v76",
                "gain": "-5.4dB",
                "pan": 0.22,
                "patch": {
                    "extends": "stompcomp-ross",
                    "fx": [
                        "stompcomp kind=ross sustain=0.74 attack=0.40 tone=0.70 grit=0.40 spread=0.68 mix=0.92",
                        "preamp kind=v76 gain=0.52 silk=0.58 air=0.62 hpf=0.20 spread=0.48 mix=0.90",
                    ],
                },
                "score": t_ross.finish(),
            },
            {
                "name": "stompcomp-cs2-portico",
                "gain": "-5.4dB",
                "pan": -0.24,
                "patch": {
                    "extends": "stompcomp-cs2",
                    "fx": [
                        "stompcomp kind=cs2 sustain=0.64 attack=0.56 tone=0.76 grit=0.36 spread=0.70 mix=0.92",
                        "preamp kind=portico gain=0.54 silk=0.64 air=0.64 hpf=0.24 spread=0.48 mix=0.90",
                    ],
                },
                "score": t_cs2.finish(),
            },
            {
                "name": "stompcomp-squeezer-ua610",
                "gain": "-5.4dB",
                "pan": 0.24,
                "patch": {
                    "extends": "stompcomp-squeezer",
                    "fx": [
                        "stompcomp kind=squeezer sustain=0.68 attack=0.32 tone=0.62 grit=0.54 spread=0.66 mix=0.92",
                        "preamp kind=ua610 gain=0.60 silk=0.62 air=0.52 hpf=0.22 spread=0.46 mix=0.90",
                    ],
                },
                "score": t_squeezer.finish(),
            },
            {
                "name": "stompcomp-cali76-avalon737",
                "gain": "-5.2dB",
                "pan": -0.20,
                "patch": {
                    "extends": "stompcomp-cali76",
                    "fx": [
                        "stompcomp kind=cali76 sustain=0.68 attack=0.48 tone=0.74 grit=0.42 spread=0.70 mix=0.92",
                        "preamp kind=avalon737 gain=0.52 silk=0.56 air=0.72 hpf=0.24 spread=0.50 mix=0.90",
                    ],
                },
                "score": t_cali76.finish(),
            },

            # --- 2. WORLDMALLET x5 (NEW PATCHES) ---
            {"name": "worldmallet-ranat", "gain": "-5.8dB", "pan": -0.26, "patch": {"extends": "worldmallet-ranat"}, "score": t_ranat.finish()},
            {"name": "worldmallet-amadinda", "gain": "-5.6dB", "pan": 0.26, "patch": {"extends": "worldmallet-amadinda"}, "score": t_amadinda.finish()},
            {"name": "worldmallet-txalaparta", "gain": "-5.6dB", "pan": -0.20, "patch": {"extends": "worldmallet-txalaparta"}, "score": t_txalaparta.finish()},
            {"name": "worldmallet-kulintang", "gain": "-5.6dB", "pan": 0.20, "patch": {"extends": "worldmallet-kulintang"}, "score": t_kulintang.finish()},
            {"name": "worldmallet-bianzhong", "gain": "-5.8dB", "pan": 0.08, "patch": {"extends": "worldmallet-bianzhong"}, "score": t_bianzhong.finish()},

            # --- 3. LATINSTRING x5 (NEW PATCHES) ---
            {"name": "latinstring-cuatro", "gain": "-5.8dB", "pan": 0.28, "patch": {"extends": "latinstring-cuatro"}, "score": t_cuatro.finish()},
            {"name": "latinstring-cavaquinho", "gain": "-6.0dB", "pan": -0.28, "patch": {"extends": "latinstring-cavaquinho"}, "score": t_cavaq.finish()},
            {"name": "latinstring-bandurria", "gain": "-5.8dB", "pan": 0.24, "patch": {"extends": "latinstring-bandurria"}, "score": t_bandurria.finish()},
            {"name": "latinstring-caipira", "gain": "-5.4dB", "pan": -0.22, "patch": {"extends": "latinstring-caipira"}, "score": t_caipira.finish()},
            {"name": "latinstring-requinto", "gain": "-5.6dB", "pan": -0.14, "patch": {"extends": "latinstring-requinto"}, "score": t_requinto.finish()},

            # --- 4. SAXFAMILY x5 (INLINE) ---
            {
                "name": "saxfamily-soprano",
                "gain": "-5.6dB",
                "pan": 0.16,
                "patch": {"synth": {"layers": [{"type": "saxfamily", "saxfamily": {"kind": "soprano", "bell": 0.72, "reed": 0.64, "spread": 0.68, "air": 0.34, "bite": 0.64, "growl": 0.24}}], "amp": "a=16ms d=200ms s=0.88 r=200ms"}},
                "score": t_soprano.finish(),
            },
            {
                "name": "saxfamily-alto",
                "gain": "-5.6dB",
                "pan": -0.16,
                "patch": {"synth": {"layers": [{"type": "saxfamily", "saxfamily": {"kind": "alto", "bell": 0.72, "reed": 0.62, "spread": 0.68, "air": 0.36, "bite": 0.64, "growl": 0.28}}], "amp": "a=18ms d=200ms s=0.88 r=200ms"}},
                "score": t_alto.finish(),
            },
            {
                "name": "saxfamily-tenor",
                "gain": "-5.4dB",
                "pan": 0.12,
                "patch": {"synth": {"layers": [{"type": "saxfamily", "saxfamily": {"kind": "tenor", "bell": 0.74, "reed": 0.60, "spread": 0.68, "air": 0.44, "bite": 0.56, "growl": 0.26}}], "amp": "a=24ms d=220ms s=0.88 r=240ms"}},
                "score": t_tenor.finish(),
            },
            {
                "name": "saxfamily-baritone",
                "gain": "-4.6dB",
                "pan": -0.10,
                "patch": {"synth": {"layers": [{"type": "saxfamily", "saxfamily": {"kind": "baritone", "bell": 0.76, "reed": 0.62, "spread": 0.64, "air": 0.34, "bite": 0.68, "growl": 0.36}}], "amp": "a=14ms d=200ms s=0.86 r=180ms"}},
                "score": t_bari.finish(),
            },
            {
                "name": "saxfamily-basssax",
                "gain": "-4.2dB",
                "pan": 0.0,
                "patch": {"synth": {"layers": [{"type": "saxfamily", "saxfamily": {"kind": "basssax", "bell": 0.78, "reed": 0.58, "spread": 0.48, "air": 0.32, "bite": 0.64, "growl": 0.34}}], "amp": "a=16ms d=220ms s=0.88 r=200ms"}},
                "score": t_basssax.finish(),
            },

            # --- 5. ARCHTOP x5 (INLINE) ---
            {
                "name": "archtop-gibsonl5",
                "gain": "-5.6dB",
                "pan": -0.22,
                "patch": {"synth": {"layers": [{"type": "archtop", "archtop": {"kind": "gibsonl5", "chamber": 0.74, "sustain": 0.76, "spread": 0.70, "glide": 0.32, "tone": 0.58, "pick": 0.52}}], "amp": "a=4ms d=220ms s=0.84 r=220ms"}},
                "score": t_l5.finish(),
            },
            {
                "name": "archtop-whitefalcon",
                "gain": "-5.6dB",
                "pan": 0.22,
                "patch": {"synth": {"layers": [{"type": "archtop", "archtop": {"kind": "whitefalcon", "chamber": 0.72, "sustain": 0.78, "spread": 0.72, "glide": 0.46, "tone": 0.70, "pick": 0.62}}], "amp": "a=4ms d=220ms s=0.84 r=220ms"}},
                "score": t_falcon.finish(),
            },
            {
                "name": "archtop-tricone",
                "gain": "-5.8dB",
                "pan": -0.24,
                "patch": {"synth": {"layers": [{"type": "archtop", "archtop": {"kind": "tricone", "chamber": 0.76, "sustain": 0.78, "spread": 0.70, "glide": 0.48, "tone": 0.72, "pick": 0.66}}], "amp": "a=3ms d=220ms s=0.84 r=200ms"}},
                "score": t_tricone.finish(),
            },
            {
                "name": "archtop-weissenborn",
                "gain": "-5.6dB",
                "pan": 0.20,
                "patch": {"synth": {"layers": [{"type": "archtop", "archtop": {"kind": "weissenborn", "chamber": 0.78, "sustain": 0.84, "spread": 0.72, "glide": 0.64, "tone": 0.60, "pick": 0.54}}], "amp": "a=10ms d=240ms s=0.86 r=260ms"}},
                "score": t_weiss.finish(),
            },
            {
                "name": "archtop-fryingpan",
                "gain": "-5.2dB",
                "pan": 0.14,
                "patch": {"synth": {"layers": [{"type": "archtop", "archtop": {"kind": "fryingpan", "chamber": 0.66, "sustain": 0.82, "spread": 0.70, "glide": 0.58, "tone": 0.72, "pick": 0.66}}], "amp": "a=4ms d=220ms s=0.86 r=220ms"}},
                "score": t_fpan.finish(),
            },

            # --- 6. MOTORIK FOUNDATION ---
            {
                "name": "motorik-bass-svt",
                "gain": "-2.6dB",
                "pan": 0.0,
                "patch": {"extends": "bassamp-svt"},
                "score": t_bass.finish(),
            },
            {
                "name": "motorik-kit-tr909",
                "gain": "-2.4dB",
                "pan": 0.0,
                "patch": {"extends": "drumbox-tr909"},
                "score": t_kit.finish(),
            },
        ],
        "master": {
            "gain": "0.0dB",
            "fx": [
                "gain gain=-3.2dB",
                "filter kind=hp cutoff=28Hz",
                "filter kind=lowshelf cutoff=280Hz gain=5.4dB",
                "filter kind=peak cutoff=2600Hz q=0.65 gain=-3.6dB",
                "filter kind=highshelf cutoff=5400Hz gain=-5.4dB",
                "limiter ceiling=-1.2dB",
            ],
        },
    }


def main() -> None:
    song = build_song()
    text = json.dumps(song, indent=2) + "\n"
    OUT.write_text(text)
    print(f"Wrote {OUT} ({len(text)} bytes, {END} beats, {len(song['tracks'])} tracks)")


if __name__ == "__main__":
    main()
