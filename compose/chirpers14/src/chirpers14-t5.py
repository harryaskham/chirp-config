#!/usr/bin/env python3
"""Generator for chirpers14-t5 v7 (live z112 pin 01b223ec):
G-Major Motorik Carnival — Ancient Horns, Soviet Synths, Island Resonators, Speaker Cabs & Panners.

Keeps chirpers14-t5's 6-movement 380-beat (195.4 s) Motorik-Carnival form (132 bpm 4/4 G Major ->
108 bpm 9/8 E Harmonic Minor -> 148 bpm 4/4 G Mixolydian -> 84 bpm 3/4 hushed Ab Lydian valley ->
132 bpm 4/4 faithful reprise -> 108 bpm 9/8 grand finale) while showcasing ALL 25 newly live z112
modes:
  - 5 new libguard-clean `worldbrass-*` patches (`shofar`, `conch`, `carnyx`, `ophicleide`, `lur`)
  - All 5 inline `cabsim` studio speaker cabinets (`greenback412`, `recto412`, `blue212`,
    `jensen112`, `ampeg810`) with live `mic_pos`/`cone_drive` automation
  - All 5 inline `eastbloc` Soviet analog synths (`polivoks`, `aelita`, `ritm2`, `altair`, `yunost`)
    with live `cutoff`/`res`/`grit` automation
  - All 5 inline `archipelago` island instruments (`sasando`, `kacapi`, `hasapi`, `trung`,
    `gambang`)
  - All 5 inline `panbox` rhythmic stereo panners & slicers (`pn2`, `sl20`, `seektrem`,
    `hummingbird`, `wobulator`)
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
    # 1. CABSIM x4 + PANBOX x4 ON GUITARS & KEYS (greenback412, recto412, blue212, jensen112;
    #    ampeg810 rides the Motorik bass; 5th panbox wobulator rides eastbloc yunost)
    # ------------------------------------------------------------------
    t_greenback = Lane()  # S1, S5 & S6 Strat lead through Greenback 4x12 (live mic_pos) + PN-2
    t_jensen = Lane()     # S2 9/8 chords & S4 hushed Ab Lydian swell through Jensen 1x12 + Seek-Trem
    t_blue212 = Lane()    # S2 9/8 arps & S5 counter-chops through Vox Blue 2x12 + SL-20 slicer
    t_recto = Lane()      # S1, S3 & S5 driving chords/riff through Mesa Recto 4x12 + Hummingbird

    g_theme = [
        ("G4", 1.25, 0.84), ("B4", 0.75, 0.78), ("D5", 1.0, 0.86), ("E5", 1.0, 0.84),
        ("F#5", 1.25, 0.88), ("D5", 0.75, 0.78), ("B4", 2.0, 0.80),
        ("A4", 1.25, 0.80), ("B4", 0.75, 0.76), ("C5", 1.0, 0.82), ("E5", 1.0, 0.86),
        ("D5", 1.0, 0.84), ("B4", 1.0, 0.80), ("G4", 2.0, 0.80),
    ]
    for start in [S1, S1 + 16, S1 + 32, S1 + 48, S5, S5 + 16, S5 + 32, S5 + 48]:
        t_greenback.seek(start)
        for p, d, v in g_theme:
            t_greenback.add(p, d, v)
    for bar in range(11):
        b0 = S6 + bar * 4.5
        t_greenback.seek(b0)
        if bar == 10:
            t_greenback.add("G4,B4,D5", 3.5, 0.62)
        else:
            seq = (
                [("C5", 1.5, 0.80), ("E5", 1.5, 0.84), ("G5", 1.5, 0.82)]
                if bar % 2 == 0
                else [("F5", 1.5, 0.84), ("D5", 1.5, 0.80), ("C5", 1.5, 0.78)]
            )
            for p, d, v in seq:
                t_greenback.add(p, d, v)

    em_ch = ["E3,G3,B3,D#4", "C3,E3,G3,B3", "A2,C3,E3,G3", "B2,D#3,F#3,A3"]
    for bar in range(16):
        t_jensen.seek(S2 + bar * 4.5)
        t_jensen.add(em_ch[bar % 4], 4.0, 0.64)
    ab_ch = ["Ab3,C4,Eb4,G4", "Bb3,D4,F4,Ab4", "F3,Ab3,C4,Eb4", "Eb3,G3,Bb3,D4"]
    for i in range(4):
        t_jensen.seek(S4 + i * 12)
        t_jensen.add(ab_ch[i], 10.6, 0.22)

    for bar in range(16):
        b0 = S2 + bar * 4.5
        arp = [
            ["E4", "G4", "B4", "D#5"],
            ["C4", "E4", "G4", "B4"],
            ["A4", "C5", "E5", "G5"],
            ["B4", "D#5", "F#5", "A5"],
        ][bar % 4]
        for i, off in enumerate([0.0, 1.0, 2.0, 3.5]):
            t_blue212.seek(b0 + off)
            t_blue212.add(arp[i], 0.75, 0.72)
    for bar in range(16):
        b0 = S5 + bar * 4
        for off in (0.5, 2.5):
            t_blue212.seek(b0 + off)
            t_blue212.add(["G4,B4", "A4,C5", "B4,D5", "C5,E5"][bar % 4], 0.45, 0.70)

    g_ch = ["G3,B3,D4", "C4,E4,G4", "D4,F#4,A4", "E3,G3,B3"]
    gmix_ch = ["G3,B3,D4,F4", "F3,A3,C4,E4", "C3,E3,G3,Bb3", "D3,F#3,A3,C4"]
    for bar in range(16):
        b0 = S1 + bar * 4
        ch = g_ch[(bar // 2) % 4]
        for off, d in [(0.0, 0.45), (0.75, 0.40), (1.5, 0.45), (2.5, 0.45), (3.25, 0.45)]:
            t_recto.seek(b0 + off)
            t_recto.add(ch, d, 0.72)
    for bar in range(16):
        b0 = S3 + bar * 4
        ch = gmix_ch[(bar // 2) % 4]
        for off, d in [(0.0, 0.65), (1.0, 0.50), (1.75, 0.50), (2.75, 0.60), (3.5, 0.40)]:
            t_recto.seek(b0 + off)
            t_recto.add(ch, d, 0.78)
    for bar in range(16):
        b0 = S5 + bar * 4
        ch = g_ch[(bar // 2) % 4]
        for off, d in [(0.0, 0.45), (0.75, 0.40), (1.5, 0.45), (2.5, 0.45), (3.25, 0.45)]:
            t_recto.seek(b0 + off)
            t_recto.add(ch, d, 0.72)

    # ------------------------------------------------------------------
    # 2. ALL 5 NEW WORLDBRASS PATCHES (shofar, conch, carnyx, ophicleide, lur)
    # ------------------------------------------------------------------
    t_shofar = Lane()      # S2 9/8 & S6 ceremonial call
    t_conch = Lane()       # S4 hushed Ab-Lydian sanctuary & S6 tide swell
    t_carnyx = Lane()      # S1 & S5 martial horn punches + S3 Mixolydian growl
    t_ophicleide = Lane()  # S2 9/8, S3 & S6 keyed conical brass bass counterline
    t_lur = Lane()         # S1, S4 & S5 Nordic twin-horn bronze choral fanfare

    shofar_98 = [
        ("E5", 1.5, 0.78), ("F#5", 1.5, 0.76), ("G5", 1.5, 0.82),
        ("F#5", 1.5, 0.76), ("E5", 1.5, 0.78), ("D#5", 1.5, 0.80),
    ]
    for rep in range(8):
        t_shofar.seek(S2 + rep * 9.0)
        for p, d, v in shofar_98:
            t_shofar.add(p, d, v)
    for rep in range(5):
        t_shofar.seek(S6 + rep * 9.0)
        for p, d, v in shofar_98:
            t_shofar.add(p, d, v)
    t_shofar.seek(S6 + 45.0)
    t_shofar.add("G5", 3.6, 0.70)

    for i in range(4):
        t_conch.seek(S4 + i * 12 + 1.5)
        t_conch.add(["Ab3", "Bb3", "F3", "Eb3"][i], 8.8, 0.24)
    for bar in range(0, 10, 2):
        t_conch.seek(S6 + bar * 4.5)
        t_conch.add(["G3", "C4", "D4", "F3", "G3"][bar // 2], 8.0, 0.56)
    t_conch.seek(S6 + 45.0)
    t_conch.add("G3", 3.8, 0.54)

    for bar in range(0, 16, 4):
        t_carnyx.seek(S1 + bar * 4 + 8.0)
        for p, d in [("B3", 1.5), ("D4", 1.5), ("E4", 2.0), ("D4", 1.5), ("B3", 1.5)]:
            t_carnyx.add(p, d, 0.72)
    for bar in range(0, 16, 2):
        t_carnyx.seek(S3 + bar * 4)
        t_carnyx.add(["G3", "F3", "C4", "D4"][(bar // 2) % 4], 3.4, 0.72)
    for bar in range(0, 16, 4):
        t_carnyx.seek(S5 + bar * 4 + 8.0)
        for p, d in [("B3", 1.5), ("D4", 1.5), ("E4", 2.0), ("D4", 1.5), ("B3", 1.5)]:
            t_carnyx.add(p, d, 0.72)

    for bar in range(16):
        t_ophicleide.seek(S2 + bar * 4.5)
        t_ophicleide.add(["E2", "C2", "A1", "B1"][bar % 4], 3.8, 0.76)
    for bar in range(16):
        b0 = S3 + bar * 4
        r = ["G2", "F2", "C3", "D3"][(bar // 2) % 4]
        t_ophicleide.seek(b0)
        t_ophicleide.add(r, 1.5, 0.80)
        t_ophicleide.seek(b0 + 2.0)
        t_ophicleide.add(r, 1.5, 0.76)
    for bar in range(11):
        t_ophicleide.seek(S6 + bar * 4.5)
        t_ophicleide.add(["G2", "C2", "D2", "E2"][bar % 4], 3.8, 0.76)

    for bar in range(0, 16, 4):
        t_lur.seek(S1 + bar * 4)
        t_lur.add(["G3,D4", "C3,G3", "D3,A3", "E3,B3"][bar // 4], 14.5, 0.56)
    for i in range(4):
        t_lur.seek(S4 + i * 12)
        t_lur.add(["Ab3,Eb4", "Bb3,F4", "F3,C4", "Eb3,Bb3"][i], 10.5, 0.22)
    for bar in range(0, 16, 4):
        t_lur.seek(S5 + bar * 4)
        t_lur.add(["G3,D4", "C3,G3", "D3,A3", "E3,B3"][bar // 4], 14.5, 0.56)

    # ------------------------------------------------------------------
    # 3. ALL 5 INLINE EASTBLOC SOVIET SYNTHS (polivoks, aelita, ritm2, altair, yunost)
    # ------------------------------------------------------------------
    t_polivoks = Lane()  # S3 148 bpm snarling Soviet op-amp acid riff (live cutoff)
    t_aelita = Lane()    # S2 9/8 & S6 massive 3-VCO brass unison drive
    t_ritm2 = Lane()     # S1 & S5 lyrical Soviet lead/bass hook
    t_altair = Lane()    # S1, S3 & S5 towering prog-rock chordal swell
    t_yunost = Lane()    # S4 Ab-Lydian cosmic ensemble + S5/S6 stereo Wobulator shimmer

    for bar in range(16):
        b0 = S3 + bar * 4
        sc = ["G3", "F3", "C4", "D4", "Bb3"]
        for k in range(4):
            t_polivoks.seek(b0 + k + 0.25)
            t_polivoks.add(sc[(bar + k * 2) % 5], 0.40, 0.74 if k % 2 == 0 else 0.62)

    for start, bars in [(S2, 16), (S6, 11)]:
        for bar in range(bars):
            b0 = start + bar * 4.5
            for off, p in [(0.0, "E3"), (0.75, "B3"), (1.5, "E3"), (2.5, "G3"), (3.25, "B3")]:
                t_aelita.seek(b0 + off)
                t_aelita.add(p, 0.40, 0.72)

    for start in (S1, S5):
        for bar in range(16):
            b0 = start + bar * 4
            for off, idx in [(0.0, 0), (0.5, 2), (1.5, 1), (2.0, 3), (3.0, 4)]:
                t_ritm2.seek(b0 + off)
                t_ritm2.add(["G3", "A3", "B3", "D4", "E4"][(idx + bar) % 5], 0.38, 0.68)

    for bar in range(0, 16, 4):
        t_altair.seek(S1 + bar * 4 + 2.0)
        t_altair.add(["B4,D5", "E5,G5", "F#5,A5", "G5,B5"][bar // 4], 12.0, 0.46)
    for bar in range(0, 16, 2):
        t_altair.seek(S3 + bar * 4)
        t_altair.add(["G3,F4", "F3,E4", "C3,Bb3", "D3,C4"][(bar // 2) % 4], 7.4, 0.56)
    for bar in range(0, 16, 4):
        t_altair.seek(S5 + bar * 4 + 2.0)
        t_altair.add(["B4,D5", "E5,G5", "F#5,A5", "G5,B5"][bar // 4], 12.0, 0.46)

    for i in range(4):
        t_yunost.seek(S4 + i * 12 + 2.0)
        t_yunost.add(["Ab4,C5", "Bb4,D5", "F4,C5", "Eb4,Bb4"][i], 8.6, 0.24)
    for bar in range(0, 10, 2):
        t_yunost.seek(S6 + bar * 4.5 + 1.5)
        t_yunost.add(["G4,B4", "E4,G4", "C5,E5", "D5,F5", "G4,D5"][bar // 2], 6.8, 0.52)
    t_yunost.seek(S6 + 45.0)
    t_yunost.add("G4,B4,D5", 3.8, 0.48)

    # ------------------------------------------------------------------
    # 4. ALL 5 INLINE ARCHIPELAGO ISLAND INSTRUMENTS (sasando, kacapi, hasapi, trung, gambang)
    # ------------------------------------------------------------------
    t_sasando = Lane()  # S1 & S5 sparkling palm-leaf tube harp arps
    t_kacapi = Lane()   # S4 hushed Ab-Lydian Sundanese boat-zither & S6 glow
    t_hasapi = Lane()   # S2 9/8 & S6 Batak boat-lute agile counter-melody
    t_trung = Lane()    # S1, S3 & S5 bamboo tube xylophone interlocking pulses
    t_gambang = Lane()  # S2 & S6 teak-wood trough xylophone carnival bounce

    for start in (S1, S5):
        for bar in range(16):
            b0 = start + bar * 4
            sc = ["G4", "A4", "B4", "D5", "E5"]
            for k in range(4):
                t_sasando.seek(b0 + k + 0.25)
                t_sasando.add(sc[(bar + k * 2) % 5], 0.55, 0.70 if k % 2 == 0 else 0.58)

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
                t_hasapi.add(mel[i], 0.55, 0.72)

    for start, bars in [(S1, 16), (S3, 16), (S5, 16)]:
        for bar in range(bars):
            b0 = start + bar * 4
            for off, p in [(0.5, "D5"), (1.25, "G5"), (2.25, "B4"), (3.5, "E5")]:
                t_trung.seek(b0 + off)
                t_trung.add(p, 0.35, 0.64)

    for start, bars in [(S2, 16), (S6, 11)]:
        for bar in range(bars):
            b0 = start + bar * 4.5
            for i, off in enumerate([0.75, 2.25, 3.75]):
                t_gambang.seek(b0 + off)
                t_gambang.add(["B4", "G4", "E4", "F#4"][(bar + i) % 4], 0.45, 0.68)

    # ------------------------------------------------------------------
    # 5. FOUNDATION: AMPEG 8x10 CABSIM BASS & TR-909 MOTORIK / 9/8 KIT (SILENT IN S4!)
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
            "title": "G-Major Motorik Carnival — Ancient Horns, Soviet Synths, Island Resonators & Speaker Cabs",
            "artist": "chirpers",
            "album": "Demo Tape",
            "track": 5,
        },
        "about": (
            "Demo Tape t5 v7 (live z112 pin 01b223ec): keeps t5's 380-beat (195.4 s) G-Major "
            "Motorik / 9/8 E-Harmonic-Minor Carnival / 4/4 G-Mixolydian / 3/4 hushed Ab-Lydian "
            "valley form while showcasing all 25 newly live z112 modes: 5 new libguard-clean "
            "worldbrass-* patches, all 5 inline cabsim speaker cabinets with live mic_pos/cone_drive "
            "automation, all 5 inline eastbloc Soviet analog synths, all 5 inline archipelago island "
            "instruments, and all 5 inline panbox stereo rhythmic panners and slicers."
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
            # --- 1. CABSIM x4 + PANBOX x4 ON GUITARS ---
            {
                "name": "cabsim-greenback412-pn2",
                "gain": "-5.2dB",
                "pan": -0.18,
                "auto": {
                    "mic": {"points": pts_list([(0, 0.30), (48, 0.86), (248, 0.40), (350, 0.90)])},
                },
                "patch": {
                    "extends": "eguitar-strat",
                    "fx": [
                        {
                            "type": "cabsim", "kind": "greenback412",
                            "mic_pos": {"value": 0.36, "mod": [{"src": "auto.mic", "amount": 0.54}]},
                            "cone_drive": 0.56, "air": 0.44, "res": 0.64, "spread": 0.70, "mix": 0.92,
                        },
                        "panbox kind=pn2 rate=0.44 depth=0.66 tone=0.66 shape=0.52 spread=0.78 mix=0.76",
                    ],
                },
                "score": t_greenback.finish(),
            },
            {
                "name": "cabsim-jensen112-seektrem",
                "gain": "-5.4dB",
                "pan": 0.22,
                "patch": {
                    "extends": "eguitar-lespaul",
                    "fx": [
                        "cabsim kind=jensen112 mic_pos=0.58 cone_drive=0.42 air=0.48 res=0.60 spread=0.68 mix=0.92",
                        "panbox kind=seektrem rate=0.48 depth=0.64 tone=0.62 shape=0.58 spread=0.76 mix=0.72",
                    ],
                },
                "score": t_jensen.finish(),
            },
            {
                "name": "cabsim-blue212-sl20",
                "gain": "-5.4dB",
                "pan": -0.24,
                "patch": {
                    "extends": "eguitar-tele",
                    "fx": [
                        "cabsim kind=blue212 mic_pos=0.72 cone_drive=0.48 air=0.46 res=0.62 spread=0.70 mix=0.92",
                        "panbox kind=sl20 rate=0.52 depth=0.70 tone=0.68 shape=0.68 spread=0.80 mix=0.74",
                    ],
                },
                "score": t_blue212.finish(),
            },
            {
                "name": "cabsim-recto412-hummingbird",
                "gain": "-5.2dB",
                "pan": 0.20,
                "auto": {
                    "drv": {"points": pts_list([(0, 0.38), (136, 0.82), (248, 0.52)])},
                },
                "patch": {
                    "extends": "eguitar-es335",
                    "fx": [
                        {
                            "type": "cabsim", "kind": "recto412",
                            "mic_pos": 0.68,
                            "cone_drive": {"value": 0.38, "mod": [{"src": "auto.drv", "amount": 0.48}]},
                            "air": 0.38, "res": 0.66, "spread": 0.72, "mix": 0.94,
                        },
                        "panbox kind=hummingbird rate=0.46 depth=0.58 tone=0.64 shape=0.64 spread=0.74 mix=0.66",
                    ],
                },
                "score": t_recto.finish(),
            },

            # --- 2. WORLDBRASS x5 (NEW LIBGUARD-CLEAN PATCHES) ---
            {"name": "worldbrass-shofar", "gain": "-5.8dB", "pan": 0.16, "patch": {"extends": "worldbrass-shofar"}, "score": t_shofar.finish()},
            {"name": "worldbrass-conch", "gain": "-5.6dB", "pan": -0.14, "patch": {"extends": "worldbrass-conch"}, "score": t_conch.finish()},
            {"name": "worldbrass-carnyx", "gain": "-5.6dB", "pan": -0.20, "patch": {"extends": "worldbrass-carnyx"}, "score": t_carnyx.finish()},
            {"name": "worldbrass-ophicleide", "gain": "-4.6dB", "pan": 0.0, "patch": {"extends": "worldbrass-ophicleide"}, "score": t_ophicleide.finish()},
            {"name": "worldbrass-lur", "gain": "-5.8dB", "pan": 0.22, "patch": {"extends": "worldbrass-lur"}, "score": t_lur.finish()},

            # --- 3. EASTBLOC x5 (INLINE WITH LIVE AUTOMATION + 5TH PANBOX WOBULATOR) ---
            {
                "name": "eastbloc-polivoks",
                "gain": "-5.6dB",
                "pan": -0.22,
                "auto": {"cut": {"points": pts_list([(136, 0.32), (168, 0.88), (200, 0.54)])}},
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "eastbloc",
                            "eastbloc": {
                                "kind": "polivoks", "detune": 0.62, "sub": 0.52, "spread": 0.72,
                                "cutoff": {"value": 0.36, "mod": [{"src": "auto.cut", "amount": 0.50}]},
                                "res": 0.56, "grit": 0.64,
                            },
                        }],
                        "amp": "a=4ms d=140ms s=0.84 r=110ms",
                    },
                },
                "score": t_polivoks.finish(),
            },
            {
                "name": "eastbloc-aelita",
                "gain": "-5.6dB",
                "pan": 0.24,
                "patch": {"synth": {"layers": [{"type": "eastbloc", "eastbloc": {"kind": "aelita", "detune": 0.68, "sub": 0.54, "spread": 0.74, "cutoff": 0.64, "res": 0.42, "grit": 0.50}}], "amp": "a=6ms d=160ms s=0.86 r=140ms"}},
                "score": t_aelita.finish(),
            },
            {
                "name": "eastbloc-ritm2",
                "gain": "-5.6dB",
                "pan": -0.16,
                "patch": {"synth": {"layers": [{"type": "eastbloc", "eastbloc": {"kind": "ritm2", "detune": 0.48, "sub": 0.60, "spread": 0.66, "cutoff": 0.62, "res": 0.40, "grit": 0.44}}], "amp": "a=5ms d=150ms s=0.84 r=120ms"}},
                "score": t_ritm2.finish(),
            },
            {
                "name": "eastbloc-altair",
                "gain": "-6.0dB",
                "pan": 0.18,
                "patch": {"synth": {"layers": [{"type": "eastbloc", "eastbloc": {"kind": "altair", "detune": 0.64, "sub": 0.44, "spread": 0.76, "cutoff": 0.60, "res": 0.44, "grit": 0.48}}], "amp": "a=18ms d=220ms s=0.88 r=220ms"}},
                "score": t_altair.finish(),
            },
            {
                "name": "eastbloc-yunost-wobulator",
                "gain": "-6.0dB",
                "pan": -0.14,
                "patch": {
                    "synth": {"layers": [{"type": "eastbloc", "eastbloc": {"kind": "yunost", "detune": 0.58, "sub": 0.34, "spread": 0.78, "cutoff": 0.68, "res": 0.36, "grit": 0.38}}], "amp": "a=24ms d=240ms s=0.88 r=240ms"},
                    "fx": ["panbox kind=wobulator rate=0.36 depth=0.66 tone=0.66 shape=0.46 spread=0.82 mix=0.78"],
                },
                "score": t_yunost.finish(),
            },

            # --- 4. ARCHIPELAGO x5 (INLINE) ---
            {
                "name": "archipelago-sasando",
                "gain": "-5.6dB",
                "pan": -0.26,
                "patch": {"synth": {"layers": [{"type": "archipelago", "archipelago": {"kind": "sasando", "sustain": 0.80, "hall": 0.48, "spread": 0.74, "pluck": 0.68, "body": 0.74, "shimmer": 0.72}}], "amp": "a=2ms d=200ms s=0.86 r=180ms"}},
                "score": t_sasando.finish(),
            },
            {
                "name": "archipelago-kacapi",
                "gain": "-5.6dB",
                "pan": 0.24,
                "patch": {"synth": {"layers": [{"type": "archipelago", "archipelago": {"kind": "kacapi", "sustain": 0.82, "hall": 0.50, "spread": 0.72, "pluck": 0.62, "body": 0.76, "shimmer": 0.68}}], "amp": "a=3ms d=220ms s=0.88 r=200ms"}},
                "score": t_kacapi.finish(),
            },
            {
                "name": "archipelago-hasapi",
                "gain": "-5.6dB",
                "pan": -0.18,
                "patch": {"synth": {"layers": [{"type": "archipelago", "archipelago": {"kind": "hasapi", "sustain": 0.72, "hall": 0.44, "spread": 0.68, "pluck": 0.70, "body": 0.70, "shimmer": 0.60}}], "amp": "a=2ms d=180ms s=0.84 r=160ms"}},
                "score": t_hasapi.finish(),
            },
            {
                "name": "archipelago-trung",
                "gain": "-6.0dB",
                "pan": 0.26,
                "patch": {"synth": {"layers": [{"type": "archipelago", "archipelago": {"kind": "trung", "sustain": 0.66, "hall": 0.46, "spread": 0.72, "pluck": 0.74, "body": 0.72, "shimmer": 0.64}}], "amp": "a=2ms d=160ms s=0.82 r=140ms"}},
                "score": t_trung.finish(),
            },
            {
                "name": "archipelago-gambang",
                "gain": "-5.8dB",
                "pan": -0.22,
                "patch": {"synth": {"layers": [{"type": "archipelago", "archipelago": {"kind": "gambang", "sustain": 0.62, "hall": 0.44, "spread": 0.70, "pluck": 0.66, "body": 0.74, "shimmer": 0.58}}], "amp": "a=2ms d=150ms s=0.80 r=130ms"}},
                "score": t_gambang.finish(),
            },

            # --- 5. MOTORIK FOUNDATION (5TH CABSIM AMPEG810 ON BASS + TR-909 KIT) ---
            {
                "name": "motorik-bass-ampeg810",
                "gain": "-2.6dB",
                "pan": 0.0,
                "patch": {
                    "extends": "bassamp-svt",
                    "fx": ["cabsim kind=ampeg810 mic_pos=0.58 cone_drive=0.46 air=0.34 res=0.68 spread=0.38 mix=0.88"],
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
