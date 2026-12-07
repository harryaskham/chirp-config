#!/usr/bin/env python3
"""Generate chirpers14-t3 v7 'Scrapyard Foundry, Elemental Weather, NonLin Reverbs, 16-Bit Wavechips, No-Input Feedback & Mastering M/S / DynEQ' (z91 pin e298d581).

Keeps chirpers14-t3's F# Lydian Canopy sonic world and 2:4:3 metric modulation (80 bpm 5/4 ->
160 bpm 4/4 industrial/wavechip DnB with 12-bar halftime bridge -> 120 bpm 7/8 A Lydian mediant
lift -> hushed polar glacier & blackhole valley -> 160 bpm return -> transfigured 5/4 coda;
440 beats, ~224 s) while spotlighting ALL SEVEN newly live z91 engines (nonlin x5, scrap x5,
weather x5, noinput x5, midsider x5, wavechip x5, dyneq x5 — all 35 modes!) with 15 libguard-clean
additive patches strictly in chirper-zero namespaces (nonlin-*, scrap-*, weather-*).
"""

from __future__ import annotations

import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = ROOT / "songs" / "chirpers14-t3.yaml"

# Exact arithmetic form (beats)
B_S1 = 0
B_S2 = 60       # 12 bars of 5/4 @ 80 bpm
B_S3 = 220      # 40 bars of 4/4 @ 160 bpm
B_S4 = 332      # 32 bars of 7/8 (3.5 beats each = 112 beats @ 120 bpm)
B_S5 = 362      # 6 bars of 5/4 @ 80 bpm
B_S6 = 410      # 12 bars of 4/4 @ 160 bpm
B_END = 440     # 6 bars of 5/4 @ 80 bpm (~224 s total)


class Lane:
    """Exact-beat score builder."""

    def __init__(self) -> None:
        self.toks: list[str] = []
        self.beat: float = 0.0

    def _fmt(self, b: float) -> str:
        s = f"{b:.4f}".rstrip("0").rstrip(".")
        return s or "0"

    def rest(self, dur: float) -> None:
        if dur > 1e-6:
            self.toks.append(f"R/{self._fmt(dur)}b")
            self.beat += dur

    def seek(self, target: float) -> None:
        d = target - self.beat
        if d < -1e-5:
            raise ValueError(f"Lane backward seek: {self.beat:.4f} -> {target:.4f}")
        self.rest(d)

    def add(self, pitch: str, dur: float, vel: float | None = None) -> None:
        if pitch in ("_", "R"):
            self.rest(dur)
            return
        d = self._fmt(dur)
        if vel is not None:
            self.toks.append(f"{pitch}/{d}b@{vel:.2f}")
        else:
            self.toks.append(f"{pitch}/{d}b")
        self.beat += dur

    def seq(self, items: list[tuple[str, float, float | None]]) -> None:
        for p, d, v in items:
            self.add(p, d, v)

    def finish(self, end: float = B_END) -> str:
        self.seek(end)
        return " ".join(self.toks)


def pts_list(pts: list[tuple[float, float]]) -> list[list[object]]:
    return [[f"{b:g}b", round(float(v), 3)] for b, v in pts]


# F# Lydian 'Canopy' signature motifs
CANOPY_54: list[tuple[str, float, float]] = [
    ("F#4", 1.5, 0.84), ("A#4", 1.0, 0.86), ("C#5", 1.5, 0.90), ("C5", 1.0, 0.82),
    ("G#4", 1.5, 0.80), ("A#4", 1.0, 0.84), ("F#4", 2.5, 0.78),
]
CANOPY_DNB: list[tuple[str, float, float]] = [
    ("F#4", 1.5, 0.88), ("C#5", 1.5, 0.92), ("C5", 1.0, 0.84),
    ("A#4", 1.5, 0.86), ("G#4", 1.0, 0.82), ("F#4", 1.5, 0.84),
]
CANOPY_78: list[tuple[str, float, float]] = [
    ("A4", 1.0, 0.88), ("C#5", 0.5, 0.80), ("D#5", 0.5, 0.86), ("E5", 1.5, 0.92),
    ("F#5", 1.0, 0.88), ("E5", 0.5, 0.82), ("C#5", 0.5, 0.80), ("B4", 1.5, 0.84),
]

LYDIAN_CHORDS = [
    "F#3,A#3,C#4,F4", "G#3,C4,D#4,F#4", "D#3,F#3,A#3,C#4", "C#3,F3,G#3,C4",
]
LYDIAN_BASS = ["F#1", "G#1", "D#1", "C#1"]

A_LYDIAN_CHORDS = [
    "A3,C#4,E4,G#4", "B3,D#4,F#4,A4", "F#3,A3,C#4,E4", "E3,G#3,B3,D#4",
]
A_LYDIAN_BASS = ["A1", "B1", "F#1", "E1"]


def write_s2_dnb(
    start: int,
    bars_44: int,
    t_kick: Lane,
    t_gated: Lane,
    t_hat: Lane,
    t_barrel: Lane,
    t_anvil: Lane,
    t_rail: Lane,
    t_dpcm: Lane,
    t_paula: Lane,
    t_huc: Lane,
    t_rmx: Lane,
    t_rev: Lane,
    t_guitarfb: Lane,
    t_storm: Lane,
) -> None:
    """160 BPM Industrial Foundry & 16-Bit Wavechip DnB with 12-bar No-Input/Reverse/Storm Bridge (S2 & S5)."""
    for bar in range(bars_44):
        b0 = start + bar * 4
        r = LYDIAN_BASS[(bar // 2) % len(LYDIAN_BASS)]
        ch = LYDIAN_CHORDS[(bar // 2) % len(LYDIAN_CHORDS)]

        in_bridge = (bars_44 >= 32 and 16 <= bar < 28)
        is_fill = (bars_44 >= 32 and bar in (15, 27))

        if bars_44 >= 32 and bar >= 28:
            r = ["D#1", "C#1", "B0", "F#1"][(bar // 2) % 4]
            ch = ["D#3,F#3,A#3,C#4", "C#3,F3,G#3,C4", "B2,D#3,F#3,A#3", "F#3,A#3,C#4,F4"][(bar // 2) % 4]

        t_kick.seek(b0)
        if in_bridge:
            t_kick.seq([("F#1", 0.5, 0.90), ("R", 3.5, None)])
        elif is_fill:
            t_kick.seq([("F#1", 0.5, 0.96), ("R", 0.5, None), ("F#1", 0.5, 0.92), ("R", 0.5, None), ("F#1", 0.5, 0.94), ("R", 1.5, None)])
        else:
            t_kick.seq([("F#1", 0.5, 0.98), ("R", 2.0, None), ("F#1", 0.5, 0.90), ("R", 1.0, None)])

        t_gated.seek(b0)
        if in_bridge:
            t_gated.seq([("R", 2.0, None), ("C#3", 0.5, 0.86), ("R", 1.5, None)])
        elif is_fill:
            t_gated.seq([("R", 1.0, None), ("C#3", 0.5, 0.94), ("R", 1.0, None), ("C#3", 0.5, 0.90), ("C#3", 0.5, 0.88), ("C#3", 0.5, 0.96)])
        else:
            t_gated.seq([("R", 1.0, None), ("C#3", 0.5, 0.96), ("R", 1.5, None), ("C#3", 0.5, 0.90), ("R", 0.5, None)])

        t_hat.seek(b0)
        for s in range(8):
            if in_bridge:
                if s in (0, 4):
                    t_hat.add("A3", 0.5, 0.76)
                else:
                    t_hat.rest(0.5)
            else:
                t_hat.add("A3", 0.5, 0.86 if s in (0, 2, 4, 6) else 0.44)

        # Scrapyard foundry punctuation: oilbarrel bass-toms, anvil offbeats & rail chains!
        if not in_bridge and bar % 2 == 0:
            t_barrel.seek(b0)
            t_barrel.seq([("F#2", 0.5, 0.88), ("R", 2.0, None), ("C#2", 0.5, 0.82), ("R", 1.0, None)])
        if not in_bridge and bar % 2 == 1:
            t_anvil.seek(b0 + 1.5)
            t_anvil.add("F#4", 0.5, 0.78)
            t_rail.seek(b0 + 3.0)
            t_rail.add("C#4", 0.5, 0.76)

        # 1-bit NES DPCM + 4-bit triangle sub DnB bassline
        t_dpcm.seek(b0)
        if in_bridge:
            t_dpcm.seq([(r, 3.5, 0.84), ("R", 0.5, None)])
        else:
            t_dpcm.seq([(r, 1.5, 0.94), ("R", 0.5, None), (r, 1.0, 0.88), ("C#2" if bar % 2 == 1 else r, 1.0, 0.86)])

        # Amiga Paula 50 Hz PAL tracker liquid chords + PC-Engine HuC6280 syncopated stabs
        if bar % 4 == 0:
            t_paula.seek(b0)
            t_paula.add(ch, 14.5, 0.58 if not in_bridge else 0.72)
        if not in_bridge and bar % 2 == 0:
            t_huc.seek(b0)
            t_huc.seq([("F#4" if bar % 4 == 0 else "D#4", 0.5, 0.74), ("R", 1.5, None), ("C#4", 0.5, 0.72), ("R", 1.5, None)])

        # Bridge showcase: No-Input guitarfb singing overtone + NonLin Reverse swell + Storm thunder!
        if in_bridge and bar in (16, 20, 24):
            t_guitarfb.seek(b0)
            t_guitarfb.add("C#4" if bar == 20 else "F#4", 12.0, 0.66)
            t_rev.seek(b0)
            t_rev.add(ch, 10.0, 0.68)
            t_storm.seek(b0)
            t_storm.add("F#2", 14.0, 0.60)

        # NonLin RMX16 plateau call phrases
        if bar in (4, 28):
            t_rmx.seek(b0)
            t_rmx.seq(CANOPY_DNB)


def build_song() -> dict:
    # 1. NONLIN (5 modes via nonlin-* patches!)
    t_rmx = Lane()
    t_rev = Lane()
    t_bloom = Lane()
    t_gated = Lane()
    t_blackhole = Lane()

    # 2. SCRAP (5 modes via scrap-* patches!)
    t_barrel = Lane()
    t_anvil = Lane()
    t_springcoil = Lane()
    t_rail = Lane()
    t_shard = Lane()

    # 3. WEATHER (5 modes via weather-* patches!)
    t_rain = Lane()
    t_wind = Lane()
    t_storm = Lane()
    t_surf = Lane()
    t_glacier = Lane()

    # 4. WAVECHIP (5 modes inline: paula, spc700, huc6280, dmg01, dpcm!)
    t_paula = Lane()
    t_spc = Lane()
    t_huc = Lane()
    t_dmg = Lane()
    t_dpcm = Lane()

    # 5. NOINPUT (5 modes inline: mixer, guitarfb, tapefeed, matrix, springfb!)
    t_mixer = Lane()
    t_guitarfb = Lane()
    t_tapefeed = Lane()
    t_matrix = Lane()
    t_springfb = Lane()

    # 6. Core DnB kick & hat (treated with midsider + dyneq!)
    t_kick = Lane()
    t_hat = Lane()

    # =========================================================================
    # S1 (0..60b @ 80 bpm 5/4): Rain, Wind, Bloom, SNES SPC700 & Pyrex Shard Canopy
    # =========================================================================
    t_rain.seek(B_S1)
    t_rain.add("F#3", 58.0, 0.64)
    t_wind.seek(B_S1 + 10)
    t_wind.add("C#3", 46.0, 0.60)
    for bar in range(12):
        b0 = B_S1 + bar * 5
        ch = LYDIAN_CHORDS[bar % len(LYDIAN_CHORDS)]
        if bar % 2 == 0:
            t_bloom.seek(b0)
            t_bloom.add(ch, 9.5, 0.62)
        t_shard.seek(b0)
        t_shard.seq([
            ("F#5" if bar % 2 == 0 else "C#5", 2.5, 0.66),
            ("A#5" if bar % 3 == 0 else "D#5", 2.5, 0.62),
        ])
    t_spc.seek(B_S1 + 5)
    t_spc.seq(CANOPY_54)
    t_spc.seek(B_S1 + 35)
    t_spc.seq([
        ("C#5", 1.5, 0.84), ("F5", 1.0, 0.86), ("D#5", 1.5, 0.88), ("C#5", 1.0, 0.82),
        ("A#4", 1.5, 0.80), ("C5", 1.0, 0.84), ("F#4", 2.5, 0.78),
    ])

    # =========================================================================
    # S2 (60..220b @ 160 bpm 4/4): Scrapyard Foundry & Wavechip DnB + Bridge
    # =========================================================================
    write_s2_dnb(
        B_S2, 40,
        t_kick, t_gated, t_hat, t_barrel, t_anvil, t_rail,
        t_dpcm, t_paula, t_huc, t_rmx, t_rev, t_guitarfb, t_storm,
    )

    # =========================================================================
    # S3 (220..332b @ 120 bpm 7/8, 32 bars): A Lydian DMG01, Springcoil & No-Input Feedback Matrix!
    # =========================================================================
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        r = A_LYDIAN_BASS[bar % len(A_LYDIAN_BASS)]
        ch = A_LYDIAN_CHORDS[bar % len(A_LYDIAN_CHORDS)]

        t_kick.seek(b0)
        t_kick.seq([("A1", 0.5, 0.94), ("R", 1.5, None), ("A1", 0.5, 0.90), ("R", 1.0, None)])
        t_gated.seek(b0)
        t_gated.seq([("R", 1.0, None), ("E3", 0.5, 0.94), ("R", 1.0, None), ("E3", 0.5, 0.90), ("R", 0.5, None)])
        t_hat.seek(b0)
        for s in range(7):
            t_hat.add("A3", 0.5, 0.84 if s in (0, 2, 4) else 0.46)

        t_dmg.seek(b0)
        t_dmg.seq([(r, 1.0, 0.90), (r, 1.0, 0.86), (r, 1.5, 0.92)])

        if bar % 2 == 0:
            t_springcoil.seek(b0)
            t_springcoil.seq([("A3", 1.0, 0.80), ("E4", 1.5, 0.78), ("R", 1.0, None)])

        # Rotate the 4 remaining No-Input feedback architectures cleanly across S3!
        if bar % 8 == 0:
            t_mixer.seek(b0)
            t_mixer.add(ch, 12.0, 0.62)
        elif bar % 8 == 2:
            t_tapefeed.seek(b0)
            t_tapefeed.add("A3", 12.0, 0.60)
        elif bar % 8 == 4:
            t_matrix.seek(b0)
            t_matrix.add("E3", 12.0, 0.58)
        elif bar % 8 == 6:
            t_springfb.seek(b0)
            t_springfb.add("C#4", 12.0, 0.60)

    for phrase_off in (7.0, 35.0, 63.0, 91.0):
        t_rmx.seek(B_S3 + phrase_off)
        t_rmx.seq(CANOPY_78)

    # =========================================================================
    # S4 (332..362b @ 80 bpm 5/4, 6 bars): Hushed Polar Glacier, Blackhole & Distant Surf Valley
    # =========================================================================
    t_glacier.seek(B_S4)
    t_glacier.add("D#3", 28.0, 0.68)
    t_blackhole.seek(B_S4 + 5)
    t_blackhole.add("D#4,F#4,A#4,C#5", 22.0, 0.62)

    # =========================================================================
    # S5 (362..410b @ 160 bpm 4/4, 12 bars): Faithful Industrial & Wavechip DnB Return
    # =========================================================================
    write_s2_dnb(
        B_S5, 12,
        t_kick, t_gated, t_hat, t_barrel, t_anvil, t_rail,
        t_dpcm, t_paula, t_huc, t_rmx, t_rev, t_guitarfb, t_storm,
    )

    # =========================================================================
    # S6 (410..440b @ 80 bpm 5/4, 6 bars): Transfigured 5/4 Coastal Surf, Rain, Bloom & SPC700 Coda
    # =========================================================================
    t_surf.seek(B_S6)
    t_surf.add("F#2", 28.0, 0.62)
    t_spc.seek(B_S6 + 5)
    t_spc.seq([(p, d, v * 0.90) for p, d, v in CANOPY_54])
    for bar in range(6):
        b0 = B_S6 + bar * 5
        if bar % 2 == 0:
            t_bloom.seek(b0)
            t_bloom.add(LYDIAN_CHORDS[(bar // 2) % len(LYDIAN_CHORDS)], 9.5, 0.60)

    # Live continuous automation across z91 engines!
    rain_sf_pts = [(0, 0.18), (32, 0.88), (58, 0.35)]
    paula_mp_pts = [(60, 0.15), (120, 0.88), (180, 0.30), (362, 0.22), (408, 0.90)]
    mix_eq_pts = [(220, 0.20), (268, 0.85), (325, 0.35)]
    blm_tm_pts = [(0, 0.45), (40, 0.88), (410, 0.50), (438, 0.92)]

    return {
        "meta": {
            "title": "Scrapyard Foundry, Elemental Weather, NonLin Reverbs, 16-Bit Wavechips, No-Input Feedback & Mastering M/S / DynEQ",
            "artist": "chirpers",
            "album": "Demo Tape",
        },
        "about": (
            "Demo Tape t3 v7 on live z91 pin e298d581: F# Lydian Canopy 2:4:3 metric modulation "
            "showcasing all seven newly live z91 engines (all 35 modes: nonlin x5, scrap x5, "
            "weather x5, wavechip x5, noinput x5, midsider x5, dyneq x5) with 15 libguard-clean "
            "additive patches (nonlin-*, scrap-*, weather-*)."
        ),
        "event_stable": True,
        "tempo": [
            {"at": f"{B_S1}b", "bpm": 80, "meter": "5/4"},
            {"at": f"{B_S2}b", "bpm": 160, "meter": "4/4"},
            {"at": f"{B_S3}b", "bpm": 120, "meter": "7/8"},
            {"at": f"{B_S4}b", "bpm": 80, "meter": "5/4"},
            {"at": f"{B_S5}b", "bpm": 160, "meter": "4/4"},
            {"at": f"{B_S6}b", "bpm": 80, "meter": "5/4"},
        ],
        "tracks": [
            # --- 1. WEATHER (5 modes via weather-* patches!) ---
            {
                "name": "wt_rain_54", "gain": "-9.2dB", "pan": 0.0,
                "patch": {
                    "extends": "weather-rain",
                    "synth": {
                        "layers": [{
                            "type": "weather",
                            "weather": {
                                "kind": "rain", "intensity": 0.62,
                                "surface": {"value": 0.5, "mod": [{"src": "auto.sf", "amount": 0.5}]},
                                "gust": 0.42, "pitch": 0.38, "depth": 0.55, "spread": 0.88,
                            },
                        }],
                        "amp": "90ms 0 0.86 680ms",
                    },
                    "fx": ["midsider kind=mswidth width=0.72 mono_hz=0.30 air=0.45 mid_focus=0.40 mix=0.75"],
                },
                "auto": {"sf": {"points": pts_list(rain_sf_pts)}},
                "score": t_rain.finish(),
            },
            {"name": "wt_wind_54", "gain": "-10.5dB", "pan": -0.18, "patch": "weather-wind", "score": t_wind.finish()},
            {"name": "wt_storm_bridge", "gain": "-7.8dB", "pan": 0.0, "patch": "weather-storm", "score": t_storm.finish()},
            {"name": "wt_surf_coda", "gain": "-9.8dB", "pan": 0.0, "patch": "weather-surf", "score": t_surf.finish()},
            {"name": "wt_glacier_valley", "gain": "-16.5dB", "pan": 0.0, "patch": "weather-glacier", "score": t_glacier.finish()},

            # --- 2. NONLIN (5 modes via nonlin-* patches!) ---
            {
                "name": "nl_rmx16_call", "gain": "-5.2dB", "pan": 0.16,
                "patch": {
                    "extends": "nonlin-rmx16",
                    "fx": [
                        "nonlin kind=nonlin time=0.38 tone=0.70 mod_depth=0.28 predelay=0.14 spread=0.82 mix=0.72",
                        "dyneq kind=soothe thresh=0.42 depth=0.55 freq=0.52 speed=0.45 boost=0.0 mix=0.65",
                    ],
                },
                "score": t_rmx.finish(),
            },
            {"name": "nl_reverse_bridge", "gain": "-6.4dB", "pan": -0.18, "patch": "nonlin-reverse", "score": t_rev.finish()},
            {
                "name": "nl_bloom_54", "gain": "-7.6dB", "pan": 0.0,
                "patch": {
                    "extends": "nonlin-bloom",
                    "fx": [{
                        "type": "nonlin", "kind": "bloom",
                        "time": {"value": 0.5, "mod": [{"src": "auto.tm", "amount": 0.5}]},
                        "tone": 0.64, "mod_depth": 0.56, "predelay": 0.22, "spread": 0.88, "mix": 0.80,
                    }],
                },
                "auto": {"tm": {"points": pts_list(blm_tm_pts)}},
                "score": t_bloom.finish(),
            },
            {"name": "nl_gated_snare", "gain": "-0.6dB", "pan": 0.04, "patch": "nonlin-gated", "score": t_gated.finish()},
            {
                "name": "nl_blackhole_valley", "gain": "-15.5dB", "pan": 0.0,
                "patch": {
                    "extends": "nonlin-blackhole",
                    "fx": [
                        "nonlin kind=blackhole time=0.84 tone=0.62 mod_depth=0.66 predelay=0.24 spread=0.92 mix=0.86",
                        "midsider kind=focus width=0.74 mono_hz=0.32 air=0.48 mid_focus=0.55 mix=0.72",
                    ],
                },
                "score": t_blackhole.finish(),
            },

            # --- 3. SCRAP (5 modes via scrap-* patches!) ---
            {"name": "sc_oilbarrel", "gain": "-1.8dB", "pan": -0.14, "patch": "scrap-oilbarrel", "score": t_barrel.finish()},
            {"name": "sc_anvil", "gain": "-6.2dB", "pan": 0.24, "patch": "scrap-anvil", "score": t_anvil.finish()},
            {"name": "sc_springcoil", "gain": "-5.6dB", "pan": -0.22, "patch": "scrap-springcoil", "score": t_springcoil.finish()},
            {"name": "sc_rail", "gain": "-6.0dB", "pan": 0.22, "patch": "scrap-rail", "score": t_rail.finish()},
            {"name": "sc_shard_54", "gain": "-7.4dB", "pan": 0.20, "patch": "scrap-shard", "score": t_shard.finish()},

            # --- 4. WAVECHIP (5 modes inline + midsider/dyneq!) ---
            {
                "name": "wc_paula_dnb", "gain": "-5.2dB", "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "wavechip",
                            "wavechip": {
                                "kind": "paula", "grit": 0.34, "spread": 0.78,
                                "morph": {"value": 0.5, "mod": [{"src": "auto.mp", "amount": 0.5}]},
                                "tone": 0.72, "arp": 0.45,
                            },
                        }],
                        "amp": "12ms 0 0.88 320ms",
                    },
                    "fx": ["midsider kind=sidesat width=0.68 mono_hz=0.35 air=0.52 mid_focus=0.45 mix=0.75"],
                },
                "auto": {"mp": {"points": pts_list(paula_mp_pts)}},
                "score": t_paula.finish(),
            },
            {
                "name": "wc_spc700_54", "gain": "-4.6dB", "pan": -0.12,
                "patch": {
                    "synth": {
                        "layers": [{"type": "wavechip", "wavechip": {"kind": "spc700", "grit": 0.28, "spread": 0.76, "morph": 0.52, "tone": 0.68, "arp": 0.0}}],
                        "amp": "18ms 0 0.88 380ms",
                    },
                    "fx": ["dyneq kind=tiltdyn thresh=0.40 depth=0.55 freq=0.50 speed=0.45 boost=0.30 mix=0.70"],
                },
                "score": t_spc.finish(),
            },
            {
                "name": "wc_huc6280", "gain": "-5.8dB", "pan": 0.22,
                "patch": {
                    "synth": {
                        "layers": [{"type": "wavechip", "wavechip": {"kind": "huc6280", "grit": 0.36, "spread": 0.74, "morph": 0.60, "tone": 0.74, "arp": 0.0}}],
                        "amp": "4ms 0 0.88 200ms",
                    },
                },
                "score": t_huc.finish(),
            },
            {
                "name": "wc_dmg01_78", "gain": "2.4dB", "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{"type": "wavechip", "wavechip": {"kind": "dmg01", "grit": 0.42, "spread": 0.45, "morph": 0.48, "tone": 0.66, "arp": 0.0}}],
                        "amp": "4ms 0 0.94 180ms",
                    },
                    "fx": ["dyneq kind=bss901 thresh=0.38 depth=0.60 freq=0.48 speed=0.50 boost=0.35 mix=0.72"],
                },
                "score": t_dmg.finish(),
            },
            {
                "name": "wc_dpcm_bass", "gain": "3.6dB", "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{"type": "wavechip", "wavechip": {"kind": "dpcm", "grit": 0.36, "spread": 0.20, "morph": 0.35, "tone": 0.60, "arp": 0.0}}],
                        "amp": "4ms 0 0.94 200ms",
                    },
                    "fx": ["midsider kind=elliptical width=0.52 mono_hz=0.45 air=0.25 mid_focus=0.50 mix=0.85"],
                },
                "score": t_dpcm.finish(),
            },

            # --- 5. NOINPUT (5 modes inline + midsider:decorr!) ---
            {
                "name": "ni_mixer_78", "gain": "-6.2dB", "pan": -0.18,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "noinput",
                            "noinput": {
                                "kind": "mixer", "bloom": 0.30, "spread": 0.76, "gain": 0.68,
                                "eq": {"value": 0.5, "mod": [{"src": "auto.eq", "amount": 0.5}]},
                                "chaos": 0.30,
                            },
                        }],
                        "amp": "22ms 0 0.86 380ms",
                    },
                    "fx": ["midsider kind=decorr width=0.78 mono_hz=0.30 air=0.42 mid_focus=0.40 mix=0.75"],
                },
                "auto": {"eq": {"points": pts_list(mix_eq_pts)}},
                "score": t_mixer.finish(),
            },
            {
                "name": "ni_guitarfb", "gain": "-6.6dB", "pan": 0.16,
                "patch": {
                    "synth": {
                        "layers": [{"type": "noinput", "noinput": {"kind": "guitarfb", "bloom": 0.36, "spread": 0.74, "gain": 0.72, "eq": 0.54, "chaos": 0.28}}],
                        "amp": "30ms 0 0.86 440ms",
                    },
                },
                "score": t_guitarfb.finish(),
            },
            {
                "name": "ni_tapefeed", "gain": "-6.8dB", "pan": 0.18,
                "patch": {
                    "synth": {
                        "layers": [{"type": "noinput", "noinput": {"kind": "tapefeed", "bloom": 0.28, "spread": 0.76, "gain": 0.68, "eq": 0.48, "chaos": 0.34}}],
                        "amp": "24ms 0 0.86 400ms",
                    },
                },
                "score": t_tapefeed.finish(),
            },
            {
                "name": "ni_matrix", "gain": "-6.8dB", "pan": -0.16,
                "patch": {
                    "synth": {
                        "layers": [{"type": "noinput", "noinput": {"kind": "matrix", "bloom": 0.26, "spread": 0.74, "gain": 0.66, "eq": 0.52, "chaos": 0.38}}],
                        "amp": "20ms 0 0.86 360ms",
                    },
                },
                "score": t_matrix.finish(),
            },
            {
                "name": "ni_springfb", "gain": "-6.8dB", "pan": 0.14,
                "patch": {
                    "synth": {
                        "layers": [{"type": "noinput", "noinput": {"kind": "springfb", "bloom": 0.30, "spread": 0.76, "gain": 0.70, "eq": 0.50, "chaos": 0.32}}],
                        "amp": "24ms 0 0.86 400ms",
                    },
                },
                "score": t_springfb.finish(),
            },

            # --- 6. Core DnB Kick & Hat (with dyneq:pultecdyn & dyneq:deess!) ---
            {
                "name": "dnb_kick_pultec", "gain": "2.6dB", "pan": 0.0,
                "patch": {
                    "extends": "snare-ludwig-kick",
                    "fx": ["dyneq kind=pultecdyn thresh=0.38 depth=0.62 freq=0.45 speed=0.52 boost=0.45 mix=0.78"],
                },
                "score": t_kick.finish(),
            },
            {
                "name": "dnb_hat_deess", "gain": "-11.4dB", "pan": -0.22,
                "patch": {
                    "synth": {
                        "layers": [{"type": "noise", "level": 0.80}],
                        "filters": [{"kind": "hp", "cutoff": "6200Hz", "q": 0.8}],
                        "amp": "1ms 0 1 55ms",
                    },
                    "fx": ["dyneq kind=deess thresh=0.35 depth=0.65 freq=0.58 speed=0.60 boost=0.0 mix=0.80"],
                },
                "score": t_hat.finish(),
            },
        ],
        "master": {
            "gain": "0.0dB",
            "fx": [
                "gain gain=-1.6dB",
                "filter kind=hp cutoff=38Hz",
                "filter kind=peak cutoff=120Hz q=0.75 gain=5.8dB",
                "filter kind=peak cutoff=480Hz q=0.70 gain=2.2dB",
                "filter kind=peak cutoff=4800Hz q=0.80 gain=-6.2dB",
                "filter kind=lp cutoff=6600Hz q=0.65",
                "limiter ceiling=-1.2dB",
            ],
        },
    }


def main() -> None:
    song = build_song()
    out = json.dumps(song, indent=2) + "\n"
    OUT.write_text(out)
    print(f"Wrote {OUT} ({len(out)} bytes, {B_END} beats, {len(song['tracks'])} tracks)")


if __name__ == "__main__":
    main()
