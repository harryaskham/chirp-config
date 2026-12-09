#!/usr/bin/env python3
"""Generator for chirpers14-t7 v1 (live z106 pin ef7deec9):
C-Minor Dub Sound-System & Minimalist Glass-Phase — Sub-Weight, Syncopated 2-Step & Polyrhythmic Echo Chambers.

Brand-new Demo Tape slot (Harry's 9 Dec ~02:43 request for two more songs completely different
from t1-t6 in style and instrument/FX demands):
  - M1 (0..48b, 70 bpm 4/4, C Minor): Kingston Roots-Dub Sound-System (offbeat skanks, cavernous
    echobox BBD/rack throws, deep Acoustic-360/Baxandall sub-bass, sparse rimshots & Esraj lament).
  - M2 (48..120b, 132 bpm 4/4, F Dorian): South-London UK 2-Step / Broken-Beat (swung skipped-kick
    shuffle through SPL & SSL Listen-Mic transient shapers, Q-Zone/WH10 wah stabs, Gypsy/Rubab chops).
  - M3 (120..197b, 116 bpm 11/8, Ab Lydian): Drumless Reich/Glass Polyrhythmic Phase-Shifting
    Minimalism (14 bars of 11/8 = 77b; interlocking 3+3+3+2 vs 4+4+3 Yangqin, Kantele, Bandura,
    OM-28 & Setar phase lattices through SDE-3000/TC2290 & Maag Air Band).
  - M4 (197..233b, 74 bpm 3/4, Db Phrygian): Whispered subterranean dub-fog valley (sparse Esraj,
    hushed Kantele drops, soft low sub-pedal).
  - M5 (233..305b, 132 bpm 4/4, F Dorian): Faithful UK 2-Step broken-beat return with soaring WH10.
  - M6 (305..353b, 70 bpm 4/4, C Minor): Faithful Roots-Dub mixer drop-out coda decaying cleanly.
Total: 353 beats (~216.9 s), 13 tracks.
"""

from __future__ import annotations

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "songs" / "chirpers14-t7.yaml"

# Exact arithmetic form (beats)
M1 = 0          # 12 bars of 4/4 @ 70 bpm (48b = 41.14s)
M2 = 48         # 18 bars of 4/4 @ 132 bpm (72b = 32.73s)
M3 = 120        # 14 bars of 11/8 (5.5b each = 77b @ 116 bpm = 39.83s)
M4 = 197        # 12 bars of 3/4 (36b @ 74 bpm = 29.19s)
M5 = 233        # 18 bars of 4/4 @ 132 bpm (72b = 32.73s)
M6 = 305        # 12 bars of 4/4 @ 70 bpm (48b = 41.14s; last note <= 345b)
END = 353       # 216.76 s total


def fmt(x: float) -> str:
    if abs(x - round(x)) < 1e-6:
        return str(int(round(x)))
    return f"{x:.4f}".rstrip("0").rstrip(".")


def pts_list(pairs: list[tuple[float, float]]) -> list[list]:
    return [[f"{fmt(b)}b", round(v, 3)] for b, v in pairs]


class Lane:
    """Exact-beat chronological score builder."""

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

    def add(self, pitch: str, dur: float, vel: float | None = None) -> None:
        tok = f"{pitch}/{fmt(dur)}b"
        if vel is not None:
            tok += f"@{vel:.2f}"
        self.toks.append(tok)
        self.beat = round(self.beat + dur, 6)

    def finish(self, end: float = END) -> str:
        self.seek(end)
        return " ".join(self.toks)


def build_song() -> dict:
    # ------------------------------------------------------------------
    # 1. DUB SKANK & UK 2-STEP CHORD / LEAD VOICES (WAHBOX + ECHOBOX)
    # ------------------------------------------------------------------
    t_skank = Lane()     # wahbox-crybaby + echobox memoryman (Kingston offbeat skanks M1 & M6)
    t_qzone = Lane()     # wahbox-qzone + transbox drawmer (UK 2-Step syncopated F-Dorian stabs M2 & M5)
    t_wh10 = Lane()      # wahbox-wh10 + echobox dm2 (F-Dorian 2-Step lead hook M2 & M5)
    t_gypsy = Lane()     # acguitar-gypsy + echobox tc2290 (swung 2-Step broken chops M2 & M5)

    cm_dub = ["C4,Eb4,G4", "Ab3,C4,Eb4", "F3,Ab3,C4", "G3,B3,D4"]
    # M1 & M6: classic Kingston roots-dub offbeat double-chop skanks (beats 1.5, 1.75, 3.5)
    for bar in range(12):
        b0 = M1 + bar * 4
        ch = cm_dub[(bar // 2) % 4]
        for off, dur, vel in [(0.5, 0.20, 0.78), (1.5, 0.20, 0.84), (1.75, 0.15, 0.60), (2.5, 0.20, 0.76), (3.5, 0.22, 0.86)]:
            t_skank.seek(b0 + off)
            t_skank.add(ch, dur, vel)
    for bar in range(10):  # M6 dub mixer dropout coda (ends by 345b)
        b0 = M6 + bar * 4
        ch = cm_dub[(bar // 2) % 4]
        fade = 1.0 - max(0, bar - 5) * 0.14
        hits = [(0.5, 0.20, 0.78), (1.5, 0.20, 0.84), (2.5, 0.20, 0.74), (3.5, 0.22, 0.84)] if bar < 8 else [(1.5, 0.22, 0.62), (3.5, 0.20, 0.50)]
        for off, dur, vel in hits:
            t_skank.seek(b0 + off)
            t_skank.add(ch, dur, vel * fade)

    # M2 & M5: UK 2-Step F-Dorian swung chords (0, 0.75, 2.25, 3.5)
    fdor_ch = ["F3,Ab3,C4,Eb4", "G3,Bb3,D4,F4", "Eb3,G3,Bb3,D4", "C3,Eb3,G3,Bb3"]
    for start_m in (M2, M5):
        for bar in range(18):
            b0 = start_m + bar * 4
            ch = fdor_ch[(bar // 2) % 4]
            for off, dur, vel in [(0.0, 0.45, 0.84), (0.75, 0.35, 0.72), (2.25, 0.50, 0.86), (3.5, 0.35, 0.76)]:
                t_qzone.seek(b0 + off)
                t_qzone.add(ch, dur, vel)

    # M2 & M5: UK 2-Step wah-lead vocal call
    step_hook = [
        ("C5", 0.75, 0.82), ("Eb5", 0.75, 0.86), ("D5", 0.50, 0.78), ("C5", 1.0, 0.84), ("Bb4", 1.0, 0.76),
        ("Ab4", 0.75, 0.80), ("G4", 0.75, 0.76), ("F4", 1.5, 0.82), ("G4", 1.0, 0.78),
        ("Bb4", 0.75, 0.84), ("C5", 0.75, 0.86), ("F5", 1.5, 0.90), ("Eb5", 1.0, 0.82),
        ("D5", 0.75, 0.80), ("C5", 0.75, 0.78), ("Bb4", 1.0, 0.76), ("F4", 1.5, 0.80),
    ]
    for start_m in (M2, M5):
        for rep in range(4):
            t_wh10.seek(start_m + 4 + rep * 16)
            for p, d, v in step_hook:
                t_wh10.add(p, d, v)

    # M2 & M5: Selmer Gypsy rhythmic broken-beat ghost guitar chops
    for start_m in (M2, M5):
        for bar in range(18):
            b0 = start_m + bar * 4
            notes = [["F4", "Ab4", "C5", "D5"], ["G4", "Bb4", "D5", "F5"],
                     ["Eb4", "G4", "Bb4", "C5"], ["C4", "Eb4", "G4", "Bb4"]][(bar // 2) % 4]
            for i, off in enumerate([0.25, 1.25, 1.75, 2.75, 3.25]):
                t_gypsy.seek(b0 + off)
                t_gypsy.add(notes[i % 4], 0.30, 0.74 if i in (0, 3) else 0.62)

    # ------------------------------------------------------------------
    # 2. REICH/GLASS 11/8 PHASE-SHIFTING MINIMALIST CHAMBER & DUB-FOG VALLEY
    # ------------------------------------------------------------------
    t_yangqin = Lane()   # cimbalom yangqin + mastereq maag (3+3+3+2 11/8 phase voice A)
    t_kantele = Lane()   # cimbalom kantele + echobox sde3000 (4+4+3 11/8 phase voice B + M4 valley)
    t_bandura = Lane()   # cimbalom bandura + mastereq gml8200 (11/8 harmonic pulse + M1/M6 dub chime)
    t_om28 = Lane()      # acguitar-om28 + echobox pcm42 (interlocking 5-note shifting cell in M3 11/8)
    t_esraj = Lane()     # ragastring esraj + mastereq massive (M1/M6 dub lament & M4 Db-Phrygian fog)
    t_setar = Lane()     # ragastring setar + echobox tc2290 (M3 11/8 sparkling accents & M4 droplets)

    # M3 (120..197b, 14 bars of 11/8 = 5.5b each, Ab Lydian): Reich/Glass phase-shifting cells
    ab_lyd_cell = ["Ab4", "C5", "D5", "Eb5", "G5", "Eb5", "D5", "C5", "Bb4", "D5", "G4"]  # 11 eighth notes
    for bar in range(14):
        b0 = M3 + bar * 5.5
        shift = (bar // 2) % 11  # deterministic Reich phase rotation every 2 bars
        for i in range(11):
            t_yangqin.seek(b0 + i * 0.5)
            p = ab_lyd_cell[(i + shift) % 11]
            vel = 0.80 if i in (0, 3, 6, 9) else 0.62  # 3+3+3+2 accent lattice
            t_yangqin.add(p, 0.44, vel)

    kantele_cell = ["Eb5", "G5", "Ab5", "D5", "C5", "G4", "Bb4", "Eb5", "F5", "D5", "C5"]
    for bar in range(14):
        b0 = M3 + bar * 5.5
        shift = (bar * 2) % 11
        for i in range(11):
            t_kantele.seek(b0 + i * 0.5)
            p = kantele_cell[(i + shift) % 11]
            vel = 0.78 if i in (0, 4, 8) else 0.56  # counter-phased 4+4+3 accent lattice!
            t_kantele.add(p, 0.45, vel)
    # M4 (197..233b, 3/4 Db Phrygian hushed valley): whisper-quiet kantele rain drops
    db_phr_drops = ["Db5", "Ebb5", "Ab4", "Gb4", "F4", "Db5", "Bb4", "Ab4", "Gb4", "F4", "Eb4", "Db4"]
    for bar in range(12):
        t_kantele.seek(M4 + bar * 3.0 + (0.5 if bar % 2 else 0.0))
        t_kantele.add(db_phr_drops[bar], 2.2, 0.24)

    # Bandura: M1 sparse dub harp chords, M3 11/8 pedal chords (AbMaj7#11 -> Bb/Ab -> Fm9 -> EbMaj7), M6 coda
    for bar in range(0, 12, 2):
        t_bandura.seek(M1 + bar * 4)
        t_bandura.add(cm_dub[(bar // 2) % 4], 6.5, 0.58)
    m3_ch = ["Ab3,C4,D4,G4", "Bb3,D4,F4,Ab4", "F3,Ab3,C4,G4", "Eb3,G3,Bb3,D4"]
    for bar in range(14):
        b0 = M3 + bar * 5.5
        ch = m3_ch[(bar // 2) % 4]
        t_bandura.seek(b0)
        t_bandura.add(ch, 2.5, 0.74)
        t_bandura.seek(b0 + 3.0)
        t_bandura.add(ch, 2.2, 0.66)
    for bar in range(0, 10, 2):
        t_bandura.seek(M6 + bar * 4)
        t_bandura.add(cm_dub[(bar // 2) % 4], 6.0 if bar < 8 else 4.2, 0.54 - bar * 0.04)

    # OM-28 fingerstyle: 5-eighth-note polymetric cycle against 11/8 in M3!
    om_5 = ["Ab3", "Eb4", "G4", "C5", "D5"]
    idx = 0
    for bar in range(14):
        b0 = M3 + bar * 5.5
        for i in range(11):
            t_om28.seek(b0 + i * 0.5)
            t_om28.add(om_5[idx % 5], 0.45, 0.74 if idx % 5 == 0 else 0.58)
            idx += 1

    # Bowed Esraj: haunted dub lament in M1, hushed Db-Phrygian fog in M4, receding M6 coda
    esraj_m1 = [("G4", 3.5, 0.66), ("Eb4", 2.5, 0.62), ("D4", 2.0, 0.58), ("C4", 4.0, 0.64),
                ("Ab4", 3.5, 0.68), ("G4", 2.5, 0.62), ("F4", 2.0, 0.60), ("G4", 4.0, 0.64)]
    for rep in range(2):
        t_esraj.seek(M1 + rep * 24)
        for p, d, v in esraj_m1:
            t_esraj.add(p, d, v)
    t_esraj.seek(M4 + 3)
    for p, d, v in [("Ab4", 6.0, 0.28), ("Gb4", 6.0, 0.26), ("F4", 6.0, 0.24), ("Eb4", 6.0, 0.22), ("Db4", 6.0, 0.20)]:
        t_esraj.add(p, d, v)
    t_esraj.seek(M6 + 4)
    for p, d, v in [("G4", 6.0, 0.54), ("Eb4", 6.0, 0.48), ("D4", 6.0, 0.42), ("C4", 8.0, 0.34)]:
        t_esraj.add(p, d, v)

    # Setar: M1 sparse dub echoes, M3 11/8 top filigree, M4 fog droplets
    for bar in range(1, 12, 2):
        t_setar.seek(M1 + bar * 4 + 2.0)
        t_setar.add(["C5", "Eb5", "G5", "D5"][(bar // 2) % 4], 1.8, 0.56)
    for bar in range(14):
        b0 = M3 + bar * 5.5
        t_setar.seek(b0 + 1.5)
        t_setar.add(["G5", "D5", "Eb5", "Ab5"][bar % 4], 1.2, 0.64)
        t_setar.seek(b0 + 4.0)
        t_setar.add(["C5", "Bb4", "Ab4", "G4"][bar % 4], 1.2, 0.58)
    for bar in range(0, 12, 3):
        t_setar.seek(M4 + bar * 3 + 1.5)
        t_setar.add(["Ab5", "Gb5", "F5", "Db5"][bar // 3], 2.0, 0.22)

    # ------------------------------------------------------------------
    # 3. SOUND-SYSTEM SUB-BASS & DUB / 2-STEP PERCUSSION RIGS
    # ------------------------------------------------------------------
    t_sub = Lane()       # ebass pbass + bassamp acoustic360 + mastereq baxandall (massive dub/2-step sub)
    t_dubkit = Lane()    # drumbox-tr808 + transbox spl (Kingston one-drop M1/M6 & UK 2-Step M2/M5)
    t_rims = Lane()      # drumbox-tr909 + transbox listenmic (swung 2-Step rim/hat ghosts M2/M5 & dub fills)

    # Sub-bass: deep heavy C1/Ab1/F1/G1 dub stepper (M1/M6), bouncy F1/G1/Eb1/C1 2-Step (M2/M5), soft Ab1 pedal (M3), whisper Db1 (M4)
    dub_roots = ["C1", "Ab1", "F1", "G1"]
    for bar in range(12):
        b0 = M1 + bar * 4
        r = dub_roots[(bar // 2) % 4]
        t_sub.seek(b0)
        t_sub.add(r, 1.5, 0.94)
        t_sub.seek(b0 + 2.0)
        t_sub.add(r, 0.75, 0.84)
        t_sub.seek(b0 + 3.0)
        t_sub.add(r, 0.85, 0.90)
    step_roots = ["F1", "G1", "Eb1", "C1"]
    for bar in range(18):
        b0 = M2 + bar * 4
        r = step_roots[(bar // 2) % 4]
        t_sub.seek(b0)
        t_sub.add(r, 0.75, 0.96)
        t_sub.seek(b0 + 1.25)
        t_sub.add(r, 0.50, 0.82)
        t_sub.seek(b0 + 2.75)
        t_sub.add(r, 0.75, 0.92)
    m3_roots = ["Ab1", "Bb1", "F1", "Eb1"]
    for bar in range(14):
        b0 = M3 + bar * 5.5
        r = m3_roots[(bar // 2) % 4]
        t_sub.seek(b0)
        t_sub.add(r, 2.75, 0.74)
        t_sub.seek(b0 + 3.0)
        t_sub.add(r, 2.25, 0.68)
    for bar in range(0, 12, 4):
        t_sub.seek(M4 + bar * 3)
        t_sub.add(["Db1", "Ab1", "Db1"][bar // 4], 9.0, 0.30)
    for bar in range(18):
        b0 = M5 + bar * 4
        r = step_roots[(bar // 2) % 4]
        t_sub.seek(b0)
        t_sub.add(r, 0.75, 0.96)
        t_sub.seek(b0 + 1.25)
        t_sub.add(r, 0.50, 0.82)
        t_sub.seek(b0 + 2.75)
        t_sub.add(r, 0.75, 0.92)
    for bar in range(10):
        b0 = M6 + bar * 4
        r = dub_roots[(bar // 2) % 4]
        fade = 1.0 - max(0, bar - 6) * 0.16
        t_sub.seek(b0)
        t_sub.add(r, 1.5, 0.92 * fade)
        if bar < 9:
            t_sub.seek(b0 + 2.0)
            t_sub.add(r, 0.75, 0.80 * fade)
            t_sub.seek(b0 + 3.0)
            t_sub.add(r, 0.85, 0.86 * fade)

    # TR-808 (+ SPL): M1/M6 authentic Kingston One-Drop (kick+snare on beat 3, crisp 16th hats); M2/M5 authentic UK 2-Step (kick on 0 & 2.75, snare on 1 & 3!)
    for bar in range(12):
        b0 = M1 + bar * 4
        for off, p, v in [(0.0, "F#4", 0.54), (0.5, "F#4", 0.48), (1.0, "F#4", 0.56), (1.5, "F#4", 0.50),
                          (2.0, "C2,D3", 0.96), (2.5, "F#4", 0.52), (3.0, "F#4", 0.56), (3.5, "A4", 0.62), (3.75, "C2", 0.72)]:
            t_dubkit.seek(b0 + off)
            t_dubkit.add(p, 0.22, v)
    for start_m in (M2, M5):
        for bar in range(18):
            b0 = start_m + bar * 4
            # Signature UK 2-Step Garage skipped-kick rhythm (0, 2.75 kick; 1, 3 crisp snare; swung 16ths)
            for off, p, v in [(0.0, "C2", 0.98), (0.5, "F#4", 0.56), (0.75, "F#4", 0.46),
                              (1.0, "D3", 0.94), (1.5, "F#4", 0.54), (1.75, "D3", 0.50),
                              (2.25, "F#4", 0.58), (2.75, "C2", 0.94), (3.0, "D3", 0.96),
                              (3.5, "A4", 0.66), (3.75, "F#4", 0.48)]:
                t_dubkit.seek(b0 + off)
                t_dubkit.add(p, 0.20, v)
    for bar in range(9):  # M6 dub one-drop fades out before beat 341
        b0 = M6 + bar * 4
        fade = 1.0 - max(0, bar - 5) * 0.15
        for off, p, v in [(0.0, "F#4", 0.52), (1.0, "F#4", 0.54), (2.0, "C2", 0.94), (2.5, "F#4", 0.50), (3.5, "A4", 0.58)]:
            t_dubkit.seek(b0 + off)
            t_dubkit.add(p, 0.22, v * fade)

    # TR-909 ghost rimshots (+ SSL Listen-Mic + echobox): M1 dub echo hits, M2/M5 2-Step ghost shuffle, M6 echo tail
    for bar in range(1, 12, 2):
        t_rims.seek(M1 + bar * 4 + 3.0)
        t_rims.add("D3", 0.20, 0.80)
    for start_m in (M2, M5):
        for bar in range(18):
            b0 = start_m + bar * 4
            for off, p, v in [(0.25, "F#4", 0.54), (1.25, "D3", 0.62), (2.0, "F#4", 0.56), (2.5, "D3", 0.68), (3.25, "F#4", 0.52)]:
                t_rims.seek(b0 + off)
                t_rims.add(p, 0.18, v)
    for bar in range(1, 8, 2):
        t_rims.seek(M6 + bar * 4 + 3.0)
        t_rims.add("D3", 0.20, 0.70)

    return {
        "meta": {
            "title": "C-Minor Dub Sound-System & Minimalist Glass-Phase — Sub-Weight, Syncopated 2-Step & Polyrhythmic Echo Chambers",
            "artist": "chirpers",
            "album": "Demo Tape",
            "track": 7,
        },
        "about": (
            "Demo Tape t7 v1 (live z106 pin ef7deec9): brand-new slot in C Minor / F Dorian / "
            "Ab Lydian / Db Phrygian contrasting sharply with t1-t6 by fusing 70 bpm Kingston "
            "roots-dub sound-system negative space (one-drop sub-weight, offbeat Crybaby skanks, "
            "automated BBD echo throws), 132 bpm swung South-London UK 2-Step broken-beat "
            "(skipped-kick SPL/Listen-Mic shuffle, Q-Zone/WH10/Gypsy chops), and 116 bpm 11/8 "
            "drumless Reich/Glass phase-shifting chamber minimalism (Yangqin, Kantele, Bandura, "
            "OM-28 & Setar 3+3+3+2 vs 4+4+3 vs 5-note phase lattices); 353 beats (~216.8 s)."
        ),
        "event_stable": True,
        "tempo": [
            {"at": f"{M1}b", "bpm": 70, "meter": "4/4"},
            {"at": f"{M2}b", "bpm": 132, "meter": "4/4"},
            {"at": f"{M3}b", "bpm": 116, "meter": "11/8"},
            {"at": f"{M4}b", "bpm": 74, "meter": "3/4"},
            {"at": f"{M5}b", "bpm": 132, "meter": "4/4"},
            {"at": f"{M6}b", "bpm": 70, "meter": "4/4"},
        ],
        "tracks": [
            # --- 1. DUB SKANK & UK 2-STEP CHORD / LEAD VOICES ---
            {
                "name": "dub-crybaby-memoryman",
                "gain": "-4.6dB",
                "pan": -0.20,
                "auto": {
                    "ped": {"points": pts_list([(0, 0.34), (24, 0.82), (46, 0.40), (315, 0.78), (344, 0.30)])},
                    "fb":  {"points": pts_list([(0, 0.56), (40, 0.68), (320, 0.54), (342, 0.20)])},
                },
                "patch": {
                    "extends": "wahbox-crybaby",
                    "fx": [
                        {
                            "type": "wahbox", "kind": "crybaby",
                            "pedal": {"value": 0.22, "mod": [{"src": "auto.ped", "amount": 0.64}]},
                            "q": 0.68, "drive": 0.42, "range": 0.78, "spread": 0.68, "mix": 0.90,
                        },
                        {
                            "type": "echobox", "kind": "memoryman",
                            "time": 0.68,
                            "feedback": {"value": 0.16, "mod": [{"src": "auto.fb", "amount": 0.56}]},
                            "mod_depth": 0.48, "tone": 0.56, "spread": 0.82, "mix": 0.48,
                        },
                    ],
                },
                "score": t_skank.finish(),
            },
            {
                "name": "twostep-qzone-drawmer",
                "gain": "-4.6dB",
                "pan": 0.22,
                "patch": {
                    "extends": "wahbox-qzone",
                    "fx": [
                        "wahbox kind=qzone pedal=0.58 q=0.70 drive=0.46 range=0.78 spread=0.68 mix=0.92",
                        "transbox kind=drawmer attack=0.78 sustain=0.32 tone=0.72 drive=0.38 spread=0.52 mix=0.88",
                    ],
                },
                "score": t_qzone.finish(),
            },
            {
                "name": "twostep-wh10-dm2",
                "gain": "-4.4dB",
                "pan": -0.14,
                "auto": {
                    "ped": {"points": pts_list([(52, 0.26), (88, 0.90), (118, 0.36), (240, 0.30), (284, 0.92)])},
                },
                "patch": {
                    "extends": "wahbox-wh10",
                    "fx": [
                        {
                            "type": "wahbox", "kind": "wh10",
                            "pedal": {"value": 0.20, "mod": [{"src": "auto.ped", "amount": 0.72}]},
                            "q": 0.74, "drive": 0.54, "range": 0.86, "spread": 0.66, "mix": 0.94,
                        },
                        "echobox kind=dm2 time=0.44 feedback=0.40 mod_depth=0.32 tone=0.52 spread=0.70 mix=0.34",
                    ],
                },
                "score": t_wh10.finish(),
            },
            {
                "name": "twostep-gypsy-tc2290",
                "gain": "-5.2dB",
                "pan": 0.26,
                "patch": {
                    "extends": "acguitar-gypsy",
                    "fx": [
                        "echobox kind=tc2290 time=0.46 feedback=0.36 mod_depth=0.54 tone=0.82 spread=0.78 mix=0.34",
                    ],
                },
                "score": t_gypsy.finish(),
            },

            # --- 2. REICH/GLASS 11/8 MINIMALIST PHASE LATTICE & DUB-FOG VALLEY ---
            {
                "name": "phase-yangqin-maag",
                "gain": "-4.4dB",
                "pan": -0.28,
                "patch": {
                    "synth": {
                        "layers": [{"type": "cimbalom", "cimbalom": {
                            "kind": "yangqin", "courses": 0.74, "body": 0.64, "spread": 0.78,
                            "hammer": 0.78, "damp": 0.16, "shimmer": 0.78,
                        }}],
                        "amp": "a=1.5ms d=190ms s=0.84 r=200ms",
                    },
                    "fx": [
                        "mastereq kind=maag low=0.50 mid=0.52 air=0.82 drive=0.28 spread=0.50 mix=0.90",
                        "transbox kind=envelope attack=0.76 sustain=0.46 tone=0.76 drive=0.28 spread=0.52 mix=0.84",
                    ],
                },
                "score": t_yangqin.finish(),
            },
            {
                "name": "phase-kantele-sde3000",
                "gain": "-4.6dB",
                "pan": 0.28,
                "patch": {
                    "synth": {
                        "layers": [{"type": "cimbalom", "cimbalom": {
                            "kind": "kantele", "courses": 0.70, "body": 0.68, "spread": 0.80,
                            "hammer": 0.62, "damp": 0.12, "shimmer": 0.82,
                        }}],
                        "amp": "a=2ms d=220ms s=0.86 r=240ms",
                    },
                    "fx": [
                        "echobox kind=sde3000 time=0.58 feedback=0.40 mod_depth=0.36 tone=0.76 spread=0.82 mix=0.34",
                    ],
                },
                "score": t_kantele.finish(),
            },
            {
                "name": "phase-bandura-gml8200",
                "gain": "-4.6dB",
                "pan": -0.10,
                "patch": {
                    "synth": {
                        "layers": [{"type": "cimbalom", "cimbalom": {
                            "kind": "bandura", "courses": 0.68, "body": 0.74, "spread": 0.76,
                            "hammer": 0.56, "damp": 0.14, "shimmer": 0.66,
                        }}],
                        "amp": "a=3ms d=220ms s=0.88 r=240ms",
                    },
                    "fx": [
                        "mastereq kind=gml8200 low=0.58 mid=0.48 air=0.70 drive=0.26 spread=0.48 mix=0.88",
                    ],
                },
                "score": t_bandura.finish(),
            },
            {
                "name": "phase-om28-pcm42",
                "gain": "-4.8dB",
                "pan": 0.18,
                "patch": {
                    "extends": "acguitar-om28",
                    "fx": [
                        "echobox kind=pcm42 time=0.52 feedback=0.36 mod_depth=0.44 tone=0.68 spread=0.76 mix=0.30",
                    ],
                },
                "score": t_om28.finish(),
            },
            {
                "name": "dub-esraj-massive",
                "gain": "-4.8dB",
                "pan": 0.12,
                "patch": {
                    "synth": {
                        "layers": [{"type": "ragastring", "ragastring": {
                            "kind": "esraj", "tarab": 0.80, "body": 0.74, "spread": 0.78,
                            "gamaka": 0.52, "jawari": 0.56, "damp": 0.10,
                        }}],
                        "amp": "a=26ms d=240ms s=0.88 r=280ms",
                    },
                    "fx": [
                        "mastereq kind=massive low=0.60 mid=0.52 air=0.68 drive=0.42 spread=0.54 mix=0.88",
                        "chamber kind=musikverein decay=0.48 damp=0.46 spin=0.24 predelay=0.12 spread=0.76 mix=0.24",
                    ],
                },
                "score": t_esraj.finish(),
            },
            {
                "name": "phase-setar-tc2290",
                "gain": "-5.6dB",
                "pan": -0.24,
                "patch": {
                    "synth": {
                        "layers": [{"type": "ragastring", "ragastring": {
                            "kind": "setar", "tarab": 0.74, "body": 0.64, "spread": 0.74,
                            "gamaka": 0.40, "jawari": 0.74, "damp": 0.14,
                        }}],
                        "amp": "a=2ms d=190ms s=0.82 r=200ms",
                    },
                    "fx": [
                        "echobox kind=tc2290 time=0.54 feedback=0.38 mod_depth=0.52 tone=0.82 spread=0.78 mix=0.34",
                    ],
                },
                "score": t_setar.finish(),
            },

            # --- 3. SOUND-SYSTEM SUB-BASS & DUB / 2-STEP PERCUSSION RIGS ---
            {
                "name": "sub-acoustic360-baxandall",
                "gain": "-0.8dB",
                "pan": 0.0,
                "patch": {
                    "extends": "bassamp-b15",
                    "fx": [
                        "bassamp kind=acoustic360 drive=0.36 tone=0.42 punch=0.58 cab=0.88 spread=0.20 mix=0.92",
                        "mastereq kind=baxandall low=0.72 mid=0.44 air=0.36 drive=0.32 spread=0.18 mix=0.88",
                        "transbox kind=nycomp attack=0.62 sustain=0.60 tone=0.48 drive=0.38 spread=0.20 mix=0.82",
                    ],
                },
                "score": t_sub.finish(),
            },
            {
                "name": "kit-tr808-spl",
                "gain": "-0.6dB",
                "pan": 0.0,
                "auto": {
                    "atk": {"points": pts_list([(0, 0.70), (64, 0.88), (250, 0.90), (320, 0.68)])},
                },
                "patch": {
                    "extends": "drumbox-tr808",
                    "fx": [
                        {
                            "type": "transbox", "kind": "spl",
                            "attack": {"value": 0.56, "mod": [{"src": "auto.atk", "amount": 0.36}]},
                            "sustain": 0.50, "tone": 0.72, "drive": 0.38, "spread": 0.42, "mix": 0.88,
                        },
                    ],
                },
                "score": t_dubkit.finish(),
            },
            {
                "name": "rims-tr909-listenmic",
                "gain": "-3.8dB",
                "pan": 0.10,
                "patch": {
                    "extends": "drumbox-tr909",
                    "fx": [
                        "transbox kind=listenmic attack=0.76 sustain=0.66 tone=0.70 drive=0.50 spread=0.64 mix=0.86",
                        "echobox kind=dm2 time=0.62 feedback=0.46 mod_depth=0.34 tone=0.54 spread=0.78 mix=0.36",
                    ],
                },
                "score": t_rims.finish(),
            },
        ],
        "master": {
            "gain": "0.0dB",
            "fx": [
                "gain gain=-1.8dB",
                "filter kind=hp cutoff=26Hz",
                "filter kind=lowshelf cutoff=145Hz gain=7.2dB",
                "filter kind=peak cutoff=840Hz q=0.55 gain=-4.2dB",
                "filter kind=highshelf cutoff=5400Hz gain=1.8dB",
                "limiter ceiling=-1.2dB",
            ],
        },
    }


def main() -> None:
    song = build_song()
    out = json.dumps(song, indent=2) + "\n"
    OUT.write_text(out)
    print(f"Wrote {OUT} ({len(out)} bytes, {END} beats, {len(song['tracks'])} tracks)")


if __name__ == "__main__":
    main()
