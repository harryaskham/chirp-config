#!/usr/bin/env python3
"""Generate chirpers14-t3 v4 'Human Beatbox, Dan Bau/Guqin Silk Strings, Sho/Khene Mouthorgans, Bi-Phase & Gramophone/Hydrophone Horns' (z88 pin da42ab9a).

Keeps chirpers14-t3's F# Lydian Canopy sonic world and 2:4:3 metric modulation (80 bpm 5/4 ->
160 bpm 4/4 liquid DnB with 12-bar halftime bridge -> 120 bpm 7/8 A Lydian mediant lift ->
hushed high-register valley -> 160 bpm return -> transfigured 5/4 coda; 440 beats, ~224 s) while
spotlighting ALL FIVE newly live z88 engines (beatbox x5, horn x5, mouthorgan x5, silkstring x5,
phasebank x5 — all 25 modes!) with 10 libguard-clean additive library patches (beatbox-*, horn-*):

  S1 (0..60b,    80 bpm 5/4,  12 bars): 5/4 Dan Bau, Sho Aitake, Guqin Fanyin, Lusheng Drone & Gramophone/Piano Horn
  S2 (60..220b, 160 bpm 4/4,  40 bars): 160 BPM Human-Beatbox Liquid DnB — B-Kick/K-Snare/Ts-Hat, Liproll, Throatbass Bridge, Khene, Qanun & Megaphone
  S3 (220..332b,120 bpm 7/8,  32 bars): 7/8 A Lydian Mediant Lift — Bawu, Hulusi, Sarod, Gayageum, Compacta/Phase90 & Carbon Handset
  S4 (332..362b, 80 bpm 5/4,   6 bars): Hushed High-Register Underwater Hydrophone, Sho & Guqin Valley
  S5 (362..410b,160 bpm 4/4,  12 bars): Faithful 160 BPM Human-Beatbox Liquid DnB Return
  S6 (410..440b, 80 bpm 5/4,   6 bars): Transfigured 5/4 Dan Bau, Piano-Harp Horn & Lusheng Canopy Coda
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


# F# Lydian 'Canopy' signature motifs (F# G# A# C C# D# F)
CANOPY_54: list[tuple[str, float, float]] = [
    ("F#4", 1.5, 0.84), ("A#4", 1.0, 0.86), ("C#5", 1.5, 0.90), ("C5", 1.0, 0.82),
    ("G#4", 1.5, 0.80), ("A#4", 1.0, 0.84), ("F#4", 2.5, 0.78),
]
CANOPY_DNB: list[tuple[str, float, float]] = [
    ("F#4", 1.5, 0.88), ("C#5", 1.5, 0.92), ("C5", 1.0, 0.84),
    ("A#4", 1.5, 0.86), ("G#4", 1.0, 0.82), ("F#4", 1.5, 0.84),
]
# A Lydian mediant lift for 7/8 S3 (+3 st)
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


def write_s1_canopy(
    start: int,
    bars_54: int,
    t_danbau: Lane,
    t_sho: Lane,
    t_guqin: Lane,
    t_lusheng: Lane,
    t_gramo: Lane,
) -> None:
    """Evolving 5/4 Dan Bau, Sho Aitake, Guqin Fanyin, Lusheng Drone & Gramophone Canopy (S1)."""
    for bar in range(bars_54):
        b0 = start + bar * 5
        ch = LYDIAN_CHORDS[bar % len(LYDIAN_CHORDS)]

        if bar % 2 == 0:
            t_sho.seek(b0)
            t_sho.add(ch, 9.5, 0.58)
        if bar % 3 == 0:
            t_lusheng.seek(b0)
            t_lusheng.add("F#2" if bar % 6 == 0 else "C#2", 13.5, 0.64)
        if bar % 4 == 2:
            t_gramo.seek(b0)
            t_gramo.add(ch, 9.0, 0.52)

        if bars_54 >= 10 and bar >= 6:
            t_guqin.seek(b0)
            t_guqin.seq([
                ("C#5" if bar % 2 == 0 else "D#5", 2.0, 0.66),
                ("F5", 1.5, 0.62),
                ("C#5", 1.5, 0.58),
            ])
        else:
            t_guqin.seek(b0)
            t_guqin.seq([
                ("F#4" if bar % 2 == 0 else "G#4", 2.5, 0.64),
                ("C#5" if bar % 2 == 0 else "C5", 2.5, 0.66),
            ])

    t_danbau.seek(start + 5)
    t_danbau.seq(CANOPY_54)
    if bars_54 >= 10:
        t_danbau.seek(start + 35)
        t_danbau.seq([
            ("C#5", 1.5, 0.84), ("F5", 1.0, 0.86), ("D#5", 1.5, 0.88), ("C#5", 1.0, 0.82),
            ("A#4", 1.5, 0.80), ("C5", 1.0, 0.84), ("F#4", 2.5, 0.78),
        ])


def write_s2_dnb(
    start: int,
    bars_44: int,
    t_bkick: Lane,
    t_ksnare: Lane,
    t_tshat: Lane,
    t_liproll: Lane,
    t_throat: Lane,
    t_khene: Lane,
    t_qanun: Lane,
    t_mega: Lane,
) -> None:
    """160 BPM Human-Beatbox Liquid DnB — B-Kick/K-Snare/Ts-Hat, Liproll, Throatbass Bridge, Khene, Qanun & Megaphone (S2 & S5)."""
    for bar in range(bars_44):
        b0 = start + bar * 4
        r = LYDIAN_BASS[(bar // 2) % len(LYDIAN_BASS)]
        ch = LYDIAN_CHORDS[(bar // 2) % len(LYDIAN_CHORDS)]

        in_bridge = (bars_44 >= 32 and 16 <= bar < 28)
        is_fill = (bars_44 >= 32 and bar in (15, 27))

        # Contrasting climax harmony on S2 bars 28..39 lifting out of Throatbass HalfTime bridge!
        if bars_44 >= 32 and bar >= 28:
            r = ["D#1", "C#1", "B0", "F#1"][(bar // 2) % 4]
            ch = ["D#3,F#3,A#3,C#4", "C#3,F3,G#3,C4", "B2,D#3,F#3,A#3", "F#3,A#3,C#4,F4"][(bar // 2) % 4]

        # 100% Human Vocal Beatbox Drum Kit (B-kick + K-snare + Ts-hat!)
        t_bkick.seek(b0)
        if in_bridge:
            t_bkick.seq([("F#1", 0.5, 0.92), ("R", 3.5, None)])
        elif is_fill:
            t_bkick.seq([("F#1", 0.5, 0.96), ("R", 0.5, None), ("F#1", 0.5, 0.92), ("R", 0.5, None), ("F#1", 0.5, 0.94), ("R", 1.5, None)])
        else:
            t_bkick.seq([("F#1", 0.5, 0.98), ("R", 2.0, None), ("F#1", 0.5, 0.90), ("R", 1.0, None)])

        t_ksnare.seek(b0)
        if in_bridge:
            t_ksnare.seq([("R", 2.0, None), ("C#3", 0.5, 0.88), ("R", 1.5, None)])
        elif is_fill:
            t_ksnare.seq([("R", 1.0, None), ("C#3", 0.5, 0.94), ("R", 1.0, None), ("C#3", 0.5, 0.92), ("C#3", 0.5, 0.88), ("C#3", 0.5, 0.95)])
        else:
            t_ksnare.seq([("R", 1.0, None), ("C#3", 0.5, 0.96), ("R", 1.5, None), ("C#3", 0.5, 0.92), ("R", 0.5, None)])

        t_tshat.seek(b0)
        for s in range(8):
            if in_bridge:
                if s in (0, 4):
                    t_tshat.add("A3", 0.5, 0.82)
                else:
                    t_tshat.rest(0.5)
            else:
                t_tshat.add("A3", 0.5, 0.90 if s in (0, 2, 4, 6) else 0.46)

        # Sub-octave side-mouth liproll wobble bass (solid DnB low-end!)
        t_liproll.seek(b0)
        if in_bridge:
            t_liproll.seq([(r, 3.5, 0.80), ("R", 0.5, None)])
        else:
            t_liproll.seq([(r, 1.5, 0.90), ("R", 0.5, None), (r, 1.0, 0.86), ("C#2" if bar % 2 == 1 else r, 1.0, 0.84)])

        # Ventricular throat-bass growl anchoring the 12-bar halftime bridge + swells!
        if bar % 4 == 0:
            t_throat.seek(b0)
            t_throat.add("F#2" if in_bridge else "C#2", 14.5, 0.84 if in_bridge else 0.54)

        # Lao/Isan Khene bamboo mouth-organ pulsing syncopation (through Small Stone phaser!)
        if not in_bridge and bar % 2 == 0:
            t_khene.seek(b0)
            t_khene.seq([("F#3" if bar % 4 == 0 else "D#3", 1.5, 0.74), ("R", 0.5, None), ("C#3", 1.5, 0.70), ("R", 0.5, None)])

        # Arabic/Turkish 78-string Qanun triple-course cascading shimmer!
        t_qanun.seek(b0)
        if in_bridge:
            t_qanun.seq([("F#4", 0.5, 0.72), ("R", 1.5, None), ("C#5", 0.5, 0.68), ("R", 1.5, None)])
        else:
            t_qanun.seq([
                ("F#4", 0.5, 0.80), ("C#5", 0.5, 0.70), ("A#4", 0.5, 0.74), ("F#4", 0.5, 0.68),
                ("C5", 0.5, 0.78), ("A#4", 0.5, 0.70), ("G#4", 0.5, 0.72), ("C#5", 0.5, 0.76),
            ])

        # Bullhorn reflex-megaphone call phrases!
        if bar in (4, 20):
            t_mega.seek(b0)
            t_mega.seq(CANOPY_DNB)
        elif bar % 8 == 3 and bar not in (3, 19):
            t_mega.seek(b0 + 1.0)
            t_mega.add(ch, 2.5, 0.70)


def build_song() -> dict:
    # 1. BEATBOX (5 modes via beatbox-* patches)
    t_bkick = Lane()
    t_ksnare = Lane()
    t_tshat = Lane()
    t_liproll = Lane()
    t_throat = Lane()

    # 2. HORN (5 modes via horn-* patches)
    t_gramo = Lane()
    t_mega = Lane()
    t_phone = Lane()
    t_pianoh = Lane()
    t_underw = Lane()

    # 3. MOUTHORGAN (5 modes inline: sho, lusheng, khene, bawu, hulusi)
    t_sho = Lane()
    t_lusheng = Lane()
    t_khene = Lane()
    t_bawu = Lane()
    t_hulusi = Lane()

    # 4. SILKSTRING (5 modes inline: danbau, guqin, gayageum, sarod, qanun)
    t_danbau = Lane()
    t_guqin = Lane()
    t_gayageum = Lane()
    t_sarod = Lane()
    t_qanun = Lane()

    # =========================================================================
    # S1 (0..60b @ 80 bpm 5/4): Dan Bau, Sho, Guqin, Lusheng & Gramophone Canopy
    # =========================================================================
    write_s1_canopy(B_S1, 12, t_danbau, t_sho, t_guqin, t_lusheng, t_gramo)

    # =========================================================================
    # S2 (60..220b @ 160 bpm 4/4): 160 BPM Human-Beatbox Liquid DnB + Throatbass Bridge
    # =========================================================================
    write_s2_dnb(
        B_S2, 40,
        t_bkick, t_ksnare, t_tshat, t_liproll, t_throat,
        t_khene, t_qanun, t_mega,
    )

    # =========================================================================
    # S3 (220..332b @ 120 bpm 7/8, 32 bars of 3.5b): A Lydian Mediant Lift — Bawu, Hulusi, Sarod, Gayageum & Telephone
    # =========================================================================
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        r = A_LYDIAN_BASS[bar % len(A_LYDIAN_BASS)]
        ch = A_LYDIAN_CHORDS[bar % len(A_LYDIAN_CHORDS)]

        t_bkick.seek(b0)
        t_bkick.seq([("A1", 0.5, 0.94), ("R", 1.5, None), ("A1", 0.5, 0.90), ("R", 1.0, None)])
        t_ksnare.seek(b0)
        t_ksnare.seq([("R", 1.0, None), ("E3", 0.5, 0.94), ("R", 1.0, None), ("E3", 0.5, 0.90), ("R", 0.5, None)])
        t_tshat.seek(b0)
        for s in range(7):
            t_tshat.add("A3", 0.5, 0.88 if s in (0, 2, 4) else 0.48)

        # North Indian fretless goat-skin Sarod bass-lead riff (through MXR Phase 90!)
        t_sarod.seek(b0)
        t_sarod.seq([(r.replace("1", "2"), 1.0, 0.88), (r.replace("1", "2"), 1.0, 0.84), (r.replace("1", "2"), 1.5, 0.90)])

        # Korean 12-string Gayageum 7/8 macro-beat hocket (2+2+3) with upward nonghyeon vibrato!
        t_gayageum.seek(b0)
        t_gayageum.seq([("A3", 1.0, 0.80), ("D#4", 1.0, 0.82), ("E4", 1.5, 0.78)])

        # Yunnan Dai calabash Hulusi open-fifth drone chords (through Compacta 8-stage Krautrock phaser!)
        if bar % 2 == 0:
            t_hulusi.seek(b0)
            t_hulusi.add(ch, 6.0, 0.64)
        else:
            t_phone.seek(b0)
            t_phone.seq([("A3", 1.0, 0.78), ("E4", 1.0, 0.80), ("D#4", 0.5, 0.74), ("C#4", 1.0, 0.76)])

    # Yunnan Bawu velvety transverse free-reed flute dancing A Lydian 7/8 Canopy phrases!
    for phrase_off in (7.0, 35.0, 63.0, 91.0):
        t_bawu.seek(B_S3 + phrase_off)
        t_bawu.seq(CANOPY_78)

    # =========================================================================
    # S4 (332..362b @ 80 bpm 5/4, 6 bars): Hushed High-Register Underwater Hydrophone & Guqin Valley
    # =========================================================================
    t_underw.seek(B_S4)
    t_underw.add("D#4,F#4,A#4,C#5,F5", 28.0, 0.74)
    t_guqin.seek(B_S4 + 5)
    t_guqin.seq([("A#4", 5.0, 0.54), ("C#5", 5.0, 0.56), ("F#5", 5.0, 0.52), ("D#5", 5.0, 0.48)])

    # =========================================================================
    # S5 (362..410b @ 160 bpm 4/4, 12 bars): Faithful Human-Beatbox Liquid DnB Return
    # =========================================================================
    write_s2_dnb(
        B_S5, 12,
        t_bkick, t_ksnare, t_tshat, t_liproll, t_throat,
        t_khene, t_qanun, t_mega,
    )

    # =========================================================================
    # S6 (410..440b @ 80 bpm 5/4, 6 bars): Transfigured 5/4 Dan Bau, Piano-Harp Horn & Lusheng Coda
    # =========================================================================
    t_lusheng.seek(B_S6)
    t_lusheng.add("F#2", 28.0, 0.58)
    t_danbau.seek(B_S6 + 5)
    t_danbau.seq([(p, d, v * 0.90) for p, d, v in CANOPY_54])
    for bar in range(6):
        b0 = B_S6 + bar * 5
        if bar % 2 == 0:
            t_pianoh.seek(b0)
            t_pianoh.add(LYDIAN_CHORDS[(bar // 2) % len(LYDIAN_CHORDS)], 9.5, 0.62)

    # =========================================================================
    # Live continuous automation across ALL FIVE z88 engines!
    # =========================================================================
    dan_bend_pts = [(0, 0.0), (10, 0.35), (14, -0.25), (38, 0.40), (42, 0.0), (415, 0.30), (422, -0.20), (438, 0.0)]
    sho_br_pts   = [(0, 0.48), (28, 0.88), (58, 0.55)]
    lip_mo_pts   = [(60, 0.22), (108, 0.85), (144, 0.35), (192, 0.90), (362, 0.32), (404, 0.88)]
    hat_tg_pts   = [(60, 0.82), (124, 0.38), (172, 0.85), (220, 0.72), (362, 0.82)]
    uw_fl_pts    = [(332, 0.72), (346, 0.38), (360, 0.22)]
    mega_fl_pts  = [(60, 0.45), (140, 0.92), (210, 0.55), (370, 0.90)]
    sar_bn_pts   = [(220, 0.0), (255, 0.28), (290, -0.22), (328, 0.0)]

    return {
        "meta": {
            "title": "Human Beatbox, Dan Bau/Guqin Silk Strings, Sho/Khene Mouthorgans, Bi-Phase & Gramophone/Hydrophone Horns",
            "artist": "chirpers",
            "album": "Demo Tape",
        },
        "about": (
            "Demo Tape t3 v4 on live z88 pin da42ab9a: F# Lydian Canopy 2:4:3 metric modulation "
            "(80 bpm 5/4 Dan Bau, Sho, Guqin & Gramophone -> 160 bpm 4/4 human-beatbox liquid DnB "
            "with Liproll/Throatbass bridge, Khene, Qanun & Megaphone -> 120 bpm 7/8 A Lydian Sarod, "
            "Gayageum, Bawu, Hulusi & Compacta/Phase90 -> hushed Underwater Hydrophone valley -> "
            "return & Piano-Harp coda), showcasing all five newly live z88 engines (all 25 modes)."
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
            # --- 1. BEATBOX (5 modes via beatbox-* patches) ---
            {"name": "bb_bkick", "gain": "4.8dB", "pan": 0.0, "patch": "beatbox-bkick", "score": t_bkick.finish()},
            {"name": "bb_ksnare", "gain": "-0.6dB", "pan": 0.04, "patch": "beatbox-ksnare", "score": t_ksnare.finish()},
            {
                "name": "bb_tshat", "gain": "-7.8dB", "pan": -0.22,
                "patch": {
                    "extends": "beatbox-tshat",
                    "synth": {
                        "layers": [{
                            "type": "beatbox",
                            "beatbox": {
                                "kind": "tshat", "mouth": 0.68,
                                "tight": {"value": 0.5, "mod": [{"src": "auto.tg", "amount": 0.5}]},
                                "pressure": 0.82, "prox": 0.30, "grit": 0.48,
                            },
                        }],
                        "amp": "1ms 0 1 120ms",
                    },
                },
                "auto": {"tg": {"points": pts_list(hat_tg_pts)}},
                "score": t_tshat.finish(),
            },
            {
                "name": "bb_liproll_bass", "gain": "2.4dB", "pan": 0.0,
                "patch": {
                    "extends": "beatbox-liproll",
                    "synth": {
                        "layers": [{
                            "type": "beatbox",
                            "beatbox": {
                                "kind": "liproll",
                                "mouth": {"value": 0.5, "mod": [{"src": "auto.mo", "amount": 0.5}]},
                                "tight": 0.38, "pressure": 0.90, "prox": 0.72, "grit": 0.44,
                            },
                        }],
                        "amp": "4ms 0 0.94 260ms",
                    },
                    "fx": ["phasebank kind=jetphase rate=0.30 depth=0.62 color=0.52 center=0.45 spread=0.52 mix=0.38"],
                },
                "auto": {"mo": {"points": pts_list(lip_mo_pts)}},
                "score": t_liproll.finish(),
            },
            {"name": "bb_throat_bridge", "gain": "-5.2dB", "pan": 0.0, "patch": "beatbox-throatbass", "score": t_throat.finish()},

            # --- 2. HORN (5 modes via horn-* patches) ---
            {"name": "horn_gramo_54", "gain": "-6.8dB", "pan": -0.24, "patch": "horn-gramophone", "score": t_gramo.finish()},
            {
                "name": "horn_mega_dnb", "gain": "-5.4dB", "pan": 0.22,
                "patch": {
                    "extends": "horn-megaphone",
                    "fx": [{
                        "type": "horn", "kind": "megaphone",
                        "flare": {"value": 0.5, "mod": [{"src": "auto.fl", "amount": 0.5}]},
                        "drive": 0.50, "space": 0.54, "color": 0.56, "spread": 0.58, "mix": 0.80,
                    }],
                },
                "auto": {"fl": {"points": pts_list(mega_fl_pts)}},
                "score": t_mega.finish(),
            },
            {"name": "horn_phone_78", "gain": "-6.6dB", "pan": 0.24, "patch": "horn-telephone", "score": t_phone.finish()},
            {"name": "horn_piano_coda", "gain": "-5.6dB", "pan": 0.0, "patch": "horn-piano", "score": t_pianoh.finish()},
            {
                "name": "horn_underw_valley", "gain": "-5.2dB", "pan": 0.0,
                "patch": {
                    "extends": "horn-underwater",
                    "fx": [
                        {
                            "type": "horn", "kind": "underwater",
                            "flare": {"value": 0.5, "mod": [{"src": "auto.fl", "amount": 0.5}]},
                            "drive": 0.28, "space": 0.80, "color": 0.60, "spread": 0.82, "mix": 0.86,
                        },
                        "phasebank kind=compacta rate=0.20 depth=0.72 color=0.55 center=0.46 spread=0.84 mix=0.50",
                    ],
                },
                "auto": {"fl": {"points": pts_list(uw_fl_pts)}},
                "score": t_underw.finish(),
            },

            # --- 3. MOUTHORGAN (5 modes inline + phasebank!) ---
            {
                "name": "mo_sho_54", "gain": "-6.4dB", "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "mouthorgan",
                            "mouthorgan": {
                                "kind": "sho", "warmth": 0.52, "spread": 0.78,
                                "breath": {"value": 0.5, "mod": [{"src": "auto.br", "amount": 0.5}]},
                                "cluster": 0.68, "flutter": 0.16,
                            },
                        }],
                        "amp": "45ms 0 0.88 480ms",
                    },
                    "fx": ["phasebank kind=biphase rate=0.24 depth=0.68 color=0.50 center=0.52 spread=0.82 mix=0.52"],
                },
                "auto": {"br": {"points": pts_list(sho_br_pts)}},
                "score": t_sho.finish(),
            },
            {
                "name": "mo_lusheng_drone", "gain": "-0.8dB", "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{"type": "mouthorgan", "mouthorgan": {"kind": "lusheng", "warmth": 0.62, "spread": 0.50, "breath": 0.72, "cluster": 0.58, "flutter": 0.12}}],
                        "amp": "30ms 0 0.90 420ms",
                    },
                },
                "score": t_lusheng.finish(),
            },
            {
                "name": "mo_khene_dnb", "gain": "-6.2dB", "pan": -0.22,
                "patch": {
                    "synth": {
                        "layers": [{"type": "mouthorgan", "mouthorgan": {"kind": "khene", "warmth": 0.48, "spread": 0.68, "breath": 0.76, "cluster": 0.56, "flutter": 0.24}}],
                        "amp": "8ms 0 0.88 180ms",
                    },
                    "fx": ["phasebank kind=smallstone rate=0.38 depth=0.74 color=0.62 center=0.50 spread=0.76 mix=0.56"],
                },
                "score": t_khene.finish(),
            },
            {
                "name": "mo_bawu_78", "gain": "-5.2dB", "pan": -0.18,
                "patch": {
                    "synth": {
                        "layers": [{"type": "mouthorgan", "mouthorgan": {"kind": "bawu", "warmth": 0.58, "spread": 0.52, "breath": 0.78, "cluster": 0.42, "flutter": 0.28}}],
                        "amp": "12ms 0 0.90 220ms",
                    },
                },
                "score": t_bawu.finish(),
            },
            {
                "name": "mo_hulusi_78", "gain": "-6.6dB", "pan": 0.18,
                "patch": {
                    "synth": {
                        "layers": [{"type": "mouthorgan", "mouthorgan": {"kind": "hulusi", "warmth": 0.60, "spread": 0.72, "breath": 0.70, "cluster": 0.62, "flutter": 0.18}}],
                        "amp": "20ms 0 0.88 320ms",
                    },
                    "fx": ["phasebank kind=compacta rate=0.32 depth=0.76 color=0.60 center=0.52 spread=0.80 mix=0.58"],
                },
                "score": t_hulusi.finish(),
            },

            # --- 4. SILKSTRING (5 modes inline + phasebank/horn!) ---
            {
                "name": "ss_danbau_lead", "gain": "-4.6dB", "pan": -0.12,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "silkstring",
                            "silkstring": {
                                "kind": "danbau", "decay": "2.2s", "body": 0.58, "spread": 0.60,
                                "bend": {"value": 0.0, "mod": [{"src": "auto.bn", "amount": 1.0}]},
                                "harmonic": 0.52, "vibrato": 0.42,
                            },
                        }],
                        "amp": "10ms 0 0.90 360ms",
                    },
                    "fx": ["phasebank kind=biphase rate=0.28 depth=0.58 color=0.45 center=0.54 spread=0.72 mix=0.42"],
                },
                "auto": {"bn": {"points": pts_list(dan_bend_pts)}},
                "score": t_danbau.finish(),
            },
            {
                "name": "ss_guqin_54", "gain": "-6.0dB", "pan": 0.22,
                "patch": {
                    "synth": {
                        "layers": [{"type": "silkstring", "silkstring": {"kind": "guqin", "decay": "2.4s", "body": 0.64, "spread": 0.72, "bend": 0.0, "harmonic": 0.62, "vibrato": 0.36}}],
                        "amp": "6ms 0 0.90 420ms",
                    },
                },
                "score": t_guqin.finish(),
            },
            {
                "name": "ss_gayageum_78", "gain": "-5.6dB", "pan": 0.24,
                "patch": {
                    "synth": {
                        "layers": [{"type": "silkstring", "silkstring": {"kind": "gayageum", "decay": "1.8s", "body": 0.58, "spread": 0.68, "bend": 0.0, "harmonic": 0.42, "vibrato": 0.56}}],
                        "amp": "4ms 0 0.90 300ms",
                    },
                },
                "score": t_gayageum.finish(),
            },
            {
                "name": "ss_sarod_78", "gain": "1.6dB", "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "silkstring",
                            "silkstring": {
                                "kind": "sarod", "decay": "1.6s", "body": 0.62, "spread": 0.46,
                                "bend": {"value": 0.0, "mod": [{"src": "auto.bn", "amount": 1.0}]},
                                "harmonic": 0.44, "vibrato": 0.32,
                            },
                        }],
                        "amp": "2ms 0 0.92 260ms",
                    },
                    "fx": ["phasebank kind=phase90 rate=0.36 depth=0.66 color=0.48 center=0.46 spread=0.64 mix=0.44"],
                },
                "auto": {"bn": {"points": pts_list(sar_bn_pts)}},
                "score": t_sarod.finish(),
            },
            {
                "name": "ss_qanun_dnb", "gain": "-6.4dB", "pan": 0.24,
                "patch": {
                    "synth": {
                        "layers": [{"type": "silkstring", "silkstring": {"kind": "qanun", "decay": "1.2s", "body": 0.54, "spread": 0.76, "bend": 0.0, "harmonic": 0.48, "vibrato": 0.24}}],
                        "amp": "2ms 0 0.90 220ms",
                    },
                },
                "score": t_qanun.finish(),
            },
        ],
        "master": {
            "gain": "0.0dB",
            "fx": [
                "gain gain=0.6dB",
                "filter kind=hp cutoff=38Hz",
                "filter kind=peak cutoff=160Hz q=0.65 gain=5.2dB",
                "filter kind=peak cutoff=520Hz q=0.70 gain=2.4dB",
                "filter kind=peak cutoff=5600Hz q=0.75 gain=-6.8dB",
                "filter kind=lp cutoff=6800Hz q=0.65",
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
