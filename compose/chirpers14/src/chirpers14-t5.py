#!/usr/bin/env python3
"""Generator for chirpers14-t5 v8 (live z113 pin 6ae9031b):
G-Major Motorik Carnival — Bowed Lyres, Temple Reeds, Lo-Fi Tape, BBD Choruses & Clean Boosts.

Keeps chirpers14-t5's 6-movement 380-beat (195.4 s) Motorik-Carnival form (132 bpm 4/4 G Major ->
108 bpm 9/8 E Harmonic Minor -> 148 bpm 4/4 G Mixolydian -> 84 bpm 3/4 hushed Ab Lydian valley ->
132 bpm 4/4 faithful reprise -> 108 bpm 9/8 grand finale) while showcasing ALL 25 newly live z113
modes:
  - All 5 `bowedlyre` Nordic/Celtic/Aegean bowed lyres (`talharpa`, `jouhikko`, `crwth`, `rebec`,
    `cretanlyra`; backed by 5 new libguard-clean `bowedlyre-*` patches upon install)
  - All 5 inline `lofibox` lo-fi tape/vinyl processors (`shallowwater`, `genloss`, `warpedvinyl`,
    `deco`, `sp303`) with live `wobble`/`age` automation
  - All 5 inline `chorusbox` vintage BBD stereo choruses (`ce2`, `dc2`, `smallclone`, `polychorus`,
    `sch1`)
  - All 5 inline `boostbox` clean-boost & EQ pedals (`lpb1`, `microamp`, `fa1`, `ge7`,
    `superhardon`)
  - All 5 inline `templereed` sacred double-reed, triple-pipe & bamboo winds (`nadaswaram`,
    `launeddas`, `pungi`, `taepyeongso`, `suling`)
"""

from __future__ import annotations

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "songs" / "chirpers14-t5.yaml"
USE_PATCHES = True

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


BOWEDLYRE_SPECS = {
    "talharpa": {
        "kind": "talharpa", "bow": 0.68, "drone": 0.62, "ornament": 0.34,
        "wood": 0.72, "hall": 0.44, "spread": 0.72,
    },
    "jouhikko": {
        "kind": "jouhikko", "bow": 0.72, "drone": 0.56, "ornament": 0.42,
        "wood": 0.68, "hall": 0.44, "spread": 0.74,
    },
    "crwth": {
        "kind": "crwth", "bow": 0.64, "drone": 0.66, "ornament": 0.30,
        "wood": 0.76, "hall": 0.46, "spread": 0.72,
    },
    "rebec": {
        "kind": "rebec", "bow": 0.74, "drone": 0.38, "ornament": 0.46,
        "wood": 0.64, "hall": 0.44, "spread": 0.70,
    },
    "cretanlyra": {
        "kind": "cretanlyra", "bow": 0.76, "drone": 0.48, "ornament": 0.58,
        "wood": 0.66, "hall": 0.46, "spread": 0.74,
    },
}


def bowedlyre_patch(kind: str, extra_fx: list | None = None) -> dict:
    if USE_PATCHES:
        p: dict = {"extends": f"bowedlyre-{kind}"}
        if extra_fx:
            p["fx"] = extra_fx
        return p
    p = {
        "synth": {
            "layers": [{"type": "bowedlyre", "bowedlyre": BOWEDLYRE_SPECS[kind]}],
            "amp": "a=18ms d=180ms s=0.90 r=180ms",
        }
    }
    if extra_fx:
        p["fx"] = extra_fx
    return p


def build_song() -> dict:
    # ------------------------------------------------------------------
    # 1. GUITARS WITH LOFIBOX x4 + CHORUSBOX x4 + BOOSTBOX x4
    #    (5th lofibox sp303 on eastbloc-yunost; 5th chorusbox sch1 on bowedlyre-cretanlyra;
    #     5th boostbox lpb1 on Motorik bass)
    # ------------------------------------------------------------------
    t_g1 = Lane()  # S1, S5 & S6 Strat lead through Shallow Water + CE-2 + Super Hard On
    t_g2 = Lane()  # S2 9/8 chords & S4 Ab Lydian swell through Gen Loss + DC-2 + FA-1
    t_g3 = Lane()  # S2 9/8 arps & S5 counter-chops through Warped Vinyl + Small Clone + Micro Amp
    t_g4 = Lane()  # S1, S3 & S5 driving chords through Deco + Polychorus + GE-7

    g_theme = [
        ("G4", 1.25, 0.84), ("B4", 0.75, 0.78), ("D5", 1.0, 0.86), ("E5", 1.0, 0.84),
        ("F#5", 1.25, 0.88), ("D5", 0.75, 0.78), ("B4", 2.0, 0.80),
        ("A4", 1.25, 0.80), ("B4", 0.75, 0.76), ("C5", 1.0, 0.82), ("E5", 1.0, 0.86),
        ("D5", 1.0, 0.84), ("B4", 1.0, 0.80), ("G4", 2.0, 0.80),
    ]
    for start in [S1, S1 + 16, S1 + 32, S1 + 48, S5, S5 + 16, S5 + 32, S5 + 48]:
        t_g1.seek(start)
        for p, d, v in g_theme:
            t_g1.add(p, d, v)
    for bar in range(11):
        b0 = S6 + bar * 4.5
        t_g1.seek(b0)
        if bar == 10:
            t_g1.add("G4,B4,D5", 3.5, 0.62)
        else:
            seq = (
                [("C5", 1.5, 0.80), ("E5", 1.5, 0.84), ("G5", 1.5, 0.82)]
                if bar % 2 == 0
                else [("F5", 1.5, 0.84), ("D5", 1.5, 0.80), ("C5", 1.5, 0.78)]
            )
            for p, d, v in seq:
                t_g1.add(p, d, v)

    em_ch = ["E3,G3,B3,D#4", "C3,E3,G3,B3", "A2,C3,E3,G3", "B2,D#3,F#3,A3"]
    for bar in range(16):
        t_g2.seek(S2 + bar * 4.5)
        t_g2.add(em_ch[bar % 4], 4.0, 0.64)
    ab_ch = ["Ab3,C4,Eb4,G4", "Bb3,D4,F4,Ab4", "F3,Ab3,C4,Eb4", "Eb3,G3,Bb3,D4"]
    for i in range(4):
        t_g2.seek(S4 + i * 12)
        t_g2.add(ab_ch[i], 10.6, 0.22)

    for bar in range(16):
        b0 = S2 + bar * 4.5
        arp = [
            ["E4", "G4", "B4", "D#5"],
            ["C4", "E4", "G4", "B4"],
            ["A4", "C5", "E5", "G5"],
            ["B4", "D#5", "F#5", "A5"],
        ][bar % 4]
        for i, off in enumerate([0.0, 1.0, 2.0, 3.5]):
            t_g3.seek(b0 + off)
            t_g3.add(arp[i], 0.75, 0.72)
    for bar in range(16):
        b0 = S5 + bar * 4
        for off in (0.5, 2.5):
            t_g3.seek(b0 + off)
            t_g3.add(["G4,B4", "A4,C5", "B4,D5", "C5,E5"][bar % 4], 0.45, 0.70)

    g_ch = ["G3,B3,D4", "C4,E4,G4", "D4,F#4,A4", "E3,G3,B3"]
    gmix_ch = ["G3,B3,D4,F4", "F3,A3,C4,E4", "C3,E3,G3,Bb3", "D3,F#3,A3,C4"]
    for bar in range(16):
        b0 = S1 + bar * 4
        ch = g_ch[(bar // 2) % 4]
        for off, d in [(0.0, 0.45), (0.75, 0.40), (1.5, 0.45), (2.5, 0.45), (3.25, 0.45)]:
            t_g4.seek(b0 + off)
            t_g4.add(ch, d, 0.72)
    for bar in range(16):
        b0 = S3 + bar * 4
        ch = gmix_ch[(bar // 2) % 4]
        for off, d in [(0.0, 0.65), (1.0, 0.50), (1.75, 0.50), (2.75, 0.60), (3.5, 0.40)]:
            t_g4.seek(b0 + off)
            t_g4.add(ch, d, 0.78)
    for bar in range(16):
        b0 = S5 + bar * 4
        ch = g_ch[(bar // 2) % 4]
        for off, d in [(0.0, 0.45), (0.75, 0.40), (1.5, 0.45), (2.5, 0.45), (3.25, 0.45)]:
            t_g4.seek(b0 + off)
            t_g4.add(ch, d, 0.72)

    # ------------------------------------------------------------------
    # 2. ALL 5 NEW BOWEDLYRE PATCHES (talharpa, jouhikko, crwth, rebec, cretanlyra)
    # ------------------------------------------------------------------
    t_talharpa = Lane()    # S1, S4 & S5 Nordic open-fifth horsehair drone bed
    t_jouhikko = Lane()    # S1, S3 & S5 Karelian bowed folk rhythm line
    t_crwth = Lane()       # S2 9/8, S3 & S6 Welsh flat-bridge drone counterpoint
    t_rebec = Lane()       # S2 9/8 & S6 medieval treble dance melody
    t_cretan = Lane()      # S4 hushed Ab-Lydian sanctuary & S6 Aegean lyra finale (+ SCH-1)

    for bar in range(0, 16, 4):
        t_talharpa.seek(S1 + bar * 4)
        t_talharpa.add(["G3,D4", "C3,G3", "D3,A3", "E3,B3"][bar // 4], 14.5, 0.56)
    for i in range(4):
        t_talharpa.seek(S4 + i * 12)
        t_talharpa.add(["Ab3,Eb4", "Bb3,F4", "F3,C4", "Eb3,Bb3"][i], 10.5, 0.22)
    for bar in range(0, 16, 4):
        t_talharpa.seek(S5 + bar * 4)
        t_talharpa.add(["G3,D4", "C3,G3", "D3,A3", "E3,B3"][bar // 4], 14.5, 0.56)

    for bar in range(0, 16, 4):
        t_jouhikko.seek(S1 + bar * 4 + 8.0)
        for p, d in [("B3", 1.5), ("D4", 1.5), ("E4", 2.0), ("D4", 1.5), ("B3", 1.5)]:
            t_jouhikko.add(p, d, 0.72)
    for bar in range(0, 16, 2):
        t_jouhikko.seek(S3 + bar * 4)
        t_jouhikko.add(["G3", "F3", "C4", "D4"][(bar // 2) % 4], 3.4, 0.72)
    for bar in range(0, 16, 4):
        t_jouhikko.seek(S5 + bar * 4 + 8.0)
        for p, d in [("B3", 1.5), ("D4", 1.5), ("E4", 2.0), ("D4", 1.5), ("B3", 1.5)]:
            t_jouhikko.add(p, d, 0.72)

    for bar in range(16):
        t_crwth.seek(S2 + bar * 4.5)
        t_crwth.add(["E2", "C2", "A1", "B1"][bar % 4], 3.8, 0.76)
    for bar in range(16):
        b0 = S3 + bar * 4
        r = ["G2", "F2", "C3", "D3"][(bar // 2) % 4]
        t_crwth.seek(b0)
        t_crwth.add(r, 1.5, 0.78)
        t_crwth.seek(b0 + 2.0)
        t_crwth.add(r, 1.5, 0.74)
    for bar in range(11):
        t_crwth.seek(S6 + bar * 4.5)
        t_crwth.add(["G2", "C2", "D2", "E2"][bar % 4], 3.8, 0.76)

    rebec_98 = [
        ("E5", 1.5, 0.76), ("F#5", 1.5, 0.74), ("G5", 1.5, 0.80),
        ("F#5", 1.5, 0.74), ("E5", 1.5, 0.76), ("D#5", 1.5, 0.78),
    ]
    for rep in range(8):
        t_rebec.seek(S2 + rep * 9.0)
        for p, d, v in rebec_98:
            t_rebec.add(p, d, v)
    for rep in range(5):
        t_rebec.seek(S6 + rep * 9.0)
        for p, d, v in rebec_98:
            t_rebec.add(p, d, v)
    t_rebec.seek(S6 + 45.0)
    t_rebec.add("G5", 3.6, 0.68)

    for i in range(4):
        t_cretan.seek(S4 + i * 12 + 1.5)
        t_cretan.add(["Ab4", "Bb4", "F4", "Eb4"][i], 8.8, 0.24)
    for bar in range(0, 10, 2):
        t_cretan.seek(S6 + bar * 4.5)
        t_cretan.add(["G4", "C5", "D5", "F4", "G4"][bar // 2], 8.0, 0.56)
    t_cretan.seek(S6 + 45.0)
    t_cretan.add("G4", 3.8, 0.54)

    # ------------------------------------------------------------------
    # 3. ALL 5 INLINE TEMPLEREED WINDS (nadaswaram, launeddas, pungi, taepyeongso, suling)
    # ------------------------------------------------------------------
    t_nadas = Lane()    # S3 148 bpm Carnatic double-reed carnival riff (live bite)
    t_laune = Lane()    # S2 9/8 & S6 Sardinian triple-pipe polyphonic drone dance
    t_pungi = Lane()    # S1 & S5 hypnotic gourd reed hook
    t_taepy = Lane()    # S1, S3 & S5 Korean conical festival fanfare
    t_suling = Lane()   # S4 hushed Ab-Lydian bamboo breath + S6 luminous coda

    for bar in range(16):
        b0 = S3 + bar * 4
        sc = ["G4", "F4", "C5", "D5", "Bb4"]
        for k in range(4):
            t_nadas.seek(b0 + k + 0.25)
            t_nadas.add(sc[(bar + k * 2) % 5], 0.40, 0.72 if k % 2 == 0 else 0.60)

    for start, bars in [(S2, 16), (S6, 11)]:
        for bar in range(bars):
            b0 = start + bar * 4.5
            for off, p in [(0.0, "E4"), (0.75, "B4"), (1.5, "E4"), (2.5, "G4"), (3.25, "B4")]:
                t_laune.seek(b0 + off)
                t_laune.add(p, 0.40, 0.70)

    for start in (S1, S5):
        for bar in range(16):
            b0 = start + bar * 4
            for off, idx in [(0.0, 0), (0.5, 2), (1.5, 1), (2.0, 3), (3.0, 4)]:
                t_pungi.seek(b0 + off)
                t_pungi.add(["G3", "A3", "B3", "D4", "E4"][(idx + bar) % 5], 0.38, 0.66)

    for bar in range(0, 16, 4):
        t_taepy.seek(S1 + bar * 4 + 2.0)
        t_taepy.add(["B4,D5", "E5,G5", "F#5,A5", "G5,B5"][bar // 4], 12.0, 0.44)
    for bar in range(0, 16, 2):
        t_taepy.seek(S3 + bar * 4)
        t_taepy.add(["G4", "F4", "C5", "D5"][(bar // 2) % 4], 7.4, 0.54)
    for bar in range(0, 16, 4):
        t_taepy.seek(S5 + bar * 4 + 2.0)
        t_taepy.add(["B4,D5", "E5,G5", "F#5,A5", "G5,B5"][bar // 4], 12.0, 0.44)

    for i in range(4):
        t_suling.seek(S4 + i * 12 + 2.0)
        t_suling.add(["Ab4", "Bb4", "F4", "Eb4"][i], 8.6, 0.24)
    for bar in range(0, 10, 2):
        t_suling.seek(S6 + bar * 4.5 + 1.5)
        t_suling.add(["G4", "E4", "C5", "D5", "G4"][bar // 2], 6.8, 0.52)
    t_suling.seek(S6 + 45.0)
    t_suling.add("G4", 3.8, 0.48)

    # ------------------------------------------------------------------
    # 4. SUPPORTING PLUCK & SYNTH COLOR (ARCHIPELAGO + EASTBLOC YUNOST WITH 5TH LOFIBOX SP303)
    # ------------------------------------------------------------------
    t_sasando = Lane()
    t_kacapi = Lane()
    t_hasapi = Lane()
    t_trung = Lane()
    t_yunost = Lane()

    for start in (S1, S5):
        for bar in range(16):
            b0 = start + bar * 4
            sc = ["G4", "A4", "B4", "D5", "E5"]
            for k in range(4):
                t_sasando.seek(b0 + k + 0.25)
                t_sasando.add(sc[(bar + k * 2) % 5], 0.55, 0.68 if k % 2 == 0 else 0.56)

    for i in range(4):
        t_kacapi.seek(S4 + i * 12 + 3.5)
        t_kacapi.add(["Eb5", "D5", "C5", "Ab4"][i], 7.2, 0.28)
    for bar in range(0, 16, 2):
        t_kacapi.seek(S5 + bar * 4 + 1.0)
        t_kacapi.add(["G4,B4", "C5,E5", "D5,F#5", "E4,G4"][(bar // 2) % 4], 2.6, 0.58)

    for start, bars in [(S2, 16), (S6, 11)]:
        for bar in range(bars):
            b0 = start + bar * 4.5
            mel = ["E4", "G4", "B4", "C5", "B4"] if bar % 2 == 0 else ["D#5", "B4", "A4", "G4", "E4"]
            for i, off in enumerate([0.0, 0.75, 1.5, 2.25, 3.25]):
                t_hasapi.seek(b0 + off)
                t_hasapi.add(mel[i], 0.55, 0.70)

    for start, bars in [(S1, 16), (S3, 16), (S5, 16)]:
        for bar in range(bars):
            b0 = start + bar * 4
            for off, p in [(0.5, "D5"), (1.25, "G5"), (2.25, "B4"), (3.5, "E5")]:
                t_trung.seek(b0 + off)
                t_trung.add(p, 0.35, 0.62)

    for i in range(4):
        t_yunost.seek(S4 + i * 12 + 2.0)
        t_yunost.add(["Ab4,C5", "Bb4,D5", "F4,C5", "Eb4,Bb4"][i], 8.6, 0.24)
    for bar in range(0, 10, 2):
        t_yunost.seek(S6 + bar * 4.5 + 1.5)
        t_yunost.add(["G4,B4", "E4,G4", "C5,E5", "D5,F5", "G4,D5"][bar // 2], 6.8, 0.52)
    t_yunost.seek(S6 + 45.0)
    t_yunost.add("G4,B4,D5", 3.8, 0.48)

    # ------------------------------------------------------------------
    # 5. FOUNDATION: MOTORIK BASS (+ 5TH BOOSTBOX LPB-1) & TR-909 KIT (SILENT IN S4)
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
            for off, p, v in [
                (0.0, "C2", 0.94), (0.75, "F#4", 0.54), (1.5, "D3", 0.90),
                (2.25, "F#4", 0.52), (3.0, "C2", 0.88), (3.5, "D3", 0.84), (4.0, "A4", 0.60),
            ]:
                t_kit.seek(b0 + off)
                t_kit.add(p, 0.16, v)

    add_motorik(S1)
    add_carnival(S2, 16)
    add_motorik(S3)
    add_motorik(S5)
    add_carnival(S6, 11)

    return {
        "meta": {
            "title": "G-Major Motorik Carnival — Bowed Lyres, Temple Reeds, Lo-Fi Tape & BBD Choruses",
            "artist": "chirpers",
            "album": "Demo Tape",
            "track": 5,
        },
        "about": (
            "Demo Tape t5 v8 (live z113 pin 6ae9031b): keeps t5's 380-beat (195.4 s) G-Major "
            "Motorik / 9/8 E-Harmonic-Minor Carnival / 4/4 G-Mixolydian / 3/4 hushed Ab-Lydian "
            "valley form while showcasing all 25 newly live z113 modes: 5 new libguard-clean "
            "bowedlyre-* patches (talharpa, jouhikko, crwth, rebec, cretanlyra), all 5 inline "
            "lofibox tape/vinyl processors with live wobble/age automation, all 5 inline chorusbox "
            "BBD stereo choruses, all 5 inline boostbox clean boosts/EQs, and all 5 inline "
            "templereed sacred winds."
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
            # --- 1. LOFIBOX x4 + CHORUSBOX x4 + BOOSTBOX x4 ON GUITARS ---
            {
                "name": "guitar-shallowwater-ce2-sho",
                "gain": "-5.4dB",
                "pan": -0.18,
                "auto": {
                    "wob": {"points": pts_list([(0, 0.28), (64, 0.78), (248, 0.36), (350, 0.84)])},
                },
                "patch": {
                    "extends": "eguitar-strat",
                    "fx": [
                        "boostbox kind=superhardon boost=0.52 mid=0.56 treble=0.68 lowcut=0.26 spread=0.64 mix=0.86",
                        "chorusbox kind=ce2 rate=0.42 depth=0.66 tone=0.64 color=0.46 spread=0.80 mix=0.78",
                        {
                            "type": "lofibox", "kind": "shallowwater",
                            "wobble": {"value": 0.32, "mod": [{"src": "auto.wob", "amount": 0.50}]},
                            "age": 0.48, "tone": 0.70, "noise": 0.14, "spread": 0.72, "mix": 0.82,
                        },
                    ],
                },
                "score": t_g1.finish(),
            },
            {
                "name": "guitar-genloss-dc2-fa1",
                "gain": "-5.6dB",
                "pan": 0.22,
                "patch": {
                    "extends": "eguitar-lespaul",
                    "fx": [
                        "boostbox kind=fa1 boost=0.48 mid=0.52 treble=0.66 lowcut=0.30 spread=0.66 mix=0.84",
                        "chorusbox kind=dc2 rate=0.38 depth=0.70 tone=0.66 color=0.44 spread=0.84 mix=0.80",
                        "lofibox kind=genloss wobble=0.54 age=0.52 tone=0.64 noise=0.14 spread=0.74 mix=0.80",
                    ],
                },
                "score": t_g2.finish(),
            },
            {
                "name": "guitar-warpedvinyl-smallclone-microamp",
                "gain": "-5.6dB",
                "pan": -0.24,
                "patch": {
                    "extends": "eguitar-tele",
                    "fx": [
                        "boostbox kind=microamp boost=0.50 mid=0.54 treble=0.64 lowcut=0.24 spread=0.64 mix=0.84",
                        "chorusbox kind=smallclone rate=0.46 depth=0.72 tone=0.62 color=0.48 spread=0.80 mix=0.78",
                        "lofibox kind=warpedvinyl wobble=0.58 age=0.46 tone=0.68 noise=0.12 spread=0.72 mix=0.80",
                    ],
                },
                "score": t_g3.finish(),
            },
            {
                "name": "guitar-deco-polychorus-ge7",
                "gain": "-5.4dB",
                "pan": 0.20,
                "auto": {
                    "age": {"points": pts_list([(0, 0.34), (136, 0.80), (248, 0.48)])},
                },
                "patch": {
                    "extends": "eguitar-es335",
                    "fx": [
                        "boostbox kind=ge7 boost=0.54 mid=0.62 treble=0.60 lowcut=0.28 spread=0.62 mix=0.86",
                        "chorusbox kind=polychorus rate=0.50 depth=0.68 tone=0.64 color=0.52 spread=0.82 mix=0.74",
                        {
                            "type": "lofibox", "kind": "deco",
                            "wobble": 0.48,
                            "age": {"value": 0.36, "mod": [{"src": "auto.age", "amount": 0.46}]},
                            "tone": 0.72, "noise": 0.12, "spread": 0.74, "mix": 0.84,
                        },
                    ],
                },
                "score": t_g4.finish(),
            },

            # --- 2. ALL 5 NEW BOWEDLYRE PATCHES (+ 5TH CHORUSBOX SCH-1 ON CRETANLYRA) ---
            {"name": "bowedlyre-talharpa", "gain": "-5.8dB", "pan": 0.22, "patch": bowedlyre_patch("talharpa"), "score": t_talharpa.finish()},
            {"name": "bowedlyre-jouhikko", "gain": "-5.8dB", "pan": -0.20, "patch": bowedlyre_patch("jouhikko"), "score": t_jouhikko.finish()},
            {"name": "bowedlyre-crwth", "gain": "-4.8dB", "pan": 0.0, "patch": bowedlyre_patch("crwth"), "score": t_crwth.finish()},
            {"name": "bowedlyre-rebec", "gain": "-6.0dB", "pan": 0.16, "patch": bowedlyre_patch("rebec"), "score": t_rebec.finish()},
            {
                "name": "bowedlyre-cretanlyra-sch1",
                "gain": "-5.8dB",
                "pan": -0.14,
                "patch": bowedlyre_patch("cretanlyra", [
                    "chorusbox kind=sch1 rate=0.40 depth=0.66 tone=0.68 color=0.46 spread=0.82 mix=0.76",
                ]),
                "score": t_cretan.finish(),
            },

            # --- 3. ALL 5 INLINE TEMPLEREED WINDS (WITH LIVE BITE AUTOMATION) ---
            {
                "name": "templereed-nadaswaram",
                "gain": "-6.2dB",
                "pan": -0.22,
                "auto": {"bt": {"points": pts_list([(136, 0.34), (168, 0.86), (200, 0.56)])}},
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "templereed",
                            "templereed": {
                                "kind": "nadaswaram", "bore": 0.72, "hall": 0.46, "spread": 0.70,
                                "breath": 0.44,
                                "bite": {"value": 0.38, "mod": [{"src": "auto.bt", "amount": 0.48}]},
                                "drone": 0.48,
                            },
                        }],
                        "amp": "a=10ms d=140ms s=0.86 r=120ms",
                    },
                },
                "score": t_nadas.finish(),
            },
            {
                "name": "templereed-launeddas",
                "gain": "-6.0dB",
                "pan": 0.24,
                "patch": {"synth": {"layers": [{"type": "templereed", "templereed": {"kind": "launeddas", "bore": 0.70, "hall": 0.46, "spread": 0.74, "breath": 0.42, "bite": 0.58, "drone": 0.56}}], "amp": "a=12ms d=160ms s=0.86 r=140ms"}},
                "score": t_laune.finish(),
            },
            {
                "name": "templereed-pungi",
                "gain": "-6.0dB",
                "pan": -0.16,
                "patch": {"synth": {"layers": [{"type": "templereed", "templereed": {"kind": "pungi", "bore": 0.74, "hall": 0.44, "spread": 0.68, "breath": 0.46, "bite": 0.56, "drone": 0.60}}], "amp": "a=10ms d=150ms s=0.84 r=130ms"}},
                "score": t_pungi.finish(),
            },
            {
                "name": "templereed-taepyeongso",
                "gain": "-6.4dB",
                "pan": 0.18,
                "patch": {"synth": {"layers": [{"type": "templereed", "templereed": {"kind": "taepyeongso", "bore": 0.72, "hall": 0.48, "spread": 0.72, "breath": 0.48, "bite": 0.62, "drone": 0.40}}], "amp": "a=14ms d=180ms s=0.88 r=180ms"}},
                "score": t_taepy.finish(),
            },
            {
                "name": "templereed-suling",
                "gain": "-5.8dB",
                "pan": -0.18,
                "patch": {"synth": {"layers": [{"type": "templereed", "templereed": {"kind": "suling", "bore": 0.68, "hall": 0.52, "spread": 0.72, "breath": 0.52, "bite": 0.44, "drone": 0.34}}], "amp": "a=18ms d=220ms s=0.88 r=220ms"}},
                "score": t_suling.finish(),
            },

            # --- 4. PLUCK & SYNTH COLOR (ARCHIPELAGO + EASTBLOC YUNOST WITH 5TH LOFIBOX SP303) ---
            {
                "name": "archipelago-sasando",
                "gain": "-5.8dB",
                "pan": -0.26,
                "patch": {"synth": {"layers": [{"type": "archipelago", "archipelago": {"kind": "sasando", "sustain": 0.80, "hall": 0.48, "spread": 0.74, "pluck": 0.68, "body": 0.74, "shimmer": 0.72}}], "amp": "a=2ms d=200ms s=0.86 r=180ms"}},
                "score": t_sasando.finish(),
            },
            {
                "name": "archipelago-kacapi",
                "gain": "-5.8dB",
                "pan": 0.24,
                "patch": {"synth": {"layers": [{"type": "archipelago", "archipelago": {"kind": "kacapi", "sustain": 0.82, "hall": 0.50, "spread": 0.72, "pluck": 0.62, "body": 0.76, "shimmer": 0.68}}], "amp": "a=3ms d=220ms s=0.88 r=200ms"}},
                "score": t_kacapi.finish(),
            },
            {
                "name": "archipelago-hasapi",
                "gain": "-5.8dB",
                "pan": -0.18,
                "patch": {"synth": {"layers": [{"type": "archipelago", "archipelago": {"kind": "hasapi", "sustain": 0.72, "hall": 0.44, "spread": 0.68, "pluck": 0.70, "body": 0.70, "shimmer": 0.60}}], "amp": "a=2ms d=180ms s=0.84 r=160ms"}},
                "score": t_hasapi.finish(),
            },
            {
                "name": "archipelago-trung",
                "gain": "-6.2dB",
                "pan": 0.26,
                "patch": {"synth": {"layers": [{"type": "archipelago", "archipelago": {"kind": "trung", "sustain": 0.66, "hall": 0.46, "spread": 0.72, "pluck": 0.74, "body": 0.72, "shimmer": 0.64}}], "amp": "a=2ms d=160ms s=0.82 r=140ms"}},
                "score": t_trung.finish(),
            },
            {
                "name": "eastbloc-yunost-sp303",
                "gain": "-6.0dB",
                "pan": -0.14,
                "patch": {
                    "synth": {"layers": [{"type": "eastbloc", "eastbloc": {"kind": "yunost", "detune": 0.58, "sub": 0.34, "spread": 0.78, "cutoff": 0.68, "res": 0.36, "grit": 0.38}}], "amp": "a=24ms d=240ms s=0.88 r=240ms"},
                    "fx": ["lofibox kind=sp303 wobble=0.44 age=0.58 tone=0.68 noise=0.14 spread=0.76 mix=0.84"],
                },
                "score": t_yunost.finish(),
            },

            # --- 5. MOTORIK FOUNDATION (5TH BOOSTBOX LPB-1 ON BASS + TR-909 KIT) ---
            {
                "name": "motorik-bass-lpb1",
                "gain": "-2.6dB",
                "pan": 0.0,
                "patch": {
                    "extends": "bassamp-svt",
                    "fx": ["boostbox kind=lpb1 boost=0.52 mid=0.50 treble=0.48 lowcut=0.12 spread=0.24 mix=0.84"],
                },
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
                "gain gain=-3.0dB",
                "filter kind=hp cutoff=28Hz",
                "filter kind=lowshelf cutoff=280Hz gain=5.2dB",
                "filter kind=peak cutoff=2600Hz q=0.65 gain=-3.4dB",
                "filter kind=highshelf cutoff=5400Hz gain=-5.2dB",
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
