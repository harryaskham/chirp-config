#!/usr/bin/env python3
"""Generate chirpers14-t3 v2 'Morricone Whistles, PVC Tubulum, Buchla Wavefolds & Abbey Road Zener' (z86 pin 91175e9f).

Keeps chirpers14-t3's unmistakable sonic world (F# Lydian, 5/4 nocturnal canopy -> 160 bpm 4/4
liquid drum-&-bass -> 116 bpm 7/8 math-funk -> hushed 5/4 valley & faithful returns; 440 beats,
~236 s) while spotlighting ALL FOUR newly live z86 engines (whistle x5, wavefold x5, tubulum x5,
varimu x5 — all 20 modes!) with 10 libguard-clean additive library patches (whistle-*, wavefold-*):

  S1 (0..60b,    72 bpm 5/4,  12 bars): 5/4 Morricone Human Whistle, Glass Bottles, Whirly & Serge/Fairchild
  S2 (60..220b, 160 bpm 4/4,  40 bars): 160 BPM Liquid Jungle — Buchla 259, PVC Tubulum, Slaptube, Slide/Pea & 1176LN/dbx160
  S3 (220..332b,116 bpm 7/8,  32 bars): 7/8 Irish Tin Whistle, Boomwhackers, Chebyshev, Octavia & Abbey Road Zener
  S4 (332..362b, 72 bpm 5/4,   6 bars): Hushed Glass-Bottle, Steam Chime & LA-2A Velvet Valley
  S5 (362..410b,160 bpm 4/4,  12 bars): Faithful 160 BPM Liquid Jungle Buchla/Tubulum Return
  S6 (410..440b, 72 bpm 5/4,   6 bars): Faithful 5/4 Morricone Whistle & Bottle Canopy Coda
"""

from __future__ import annotations

import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = ROOT / "songs" / "chirpers14-t3.yaml"

# Exact arithmetic form (beats)
B_S1 = 0
B_S2 = 60       # 12 bars of 5/4 @ 72 bpm
B_S3 = 220      # 40 bars of 4/4 @ 160 bpm
B_S4 = 332      # 32 bars of 7/8 (3.5 beats each = 112 beats @ 116 bpm)
B_S5 = 362      # 6 bars of 5/4 @ 72 bpm
B_S6 = 410      # 12 bars of 4/4 @ 160 bpm
B_END = 440     # 6 bars of 5/4 @ 72 bpm (~236 s total)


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
    ("F#5", 1.5, 0.84), ("A#5", 1.0, 0.86), ("C#6", 1.5, 0.90), ("C6", 1.0, 0.82),
    ("G#5", 1.5, 0.80), ("A#5", 1.0, 0.84), ("F#5", 2.5, 0.78),
]
CANOPY_DNB: list[tuple[str, float, float]] = [
    ("F#4", 1.5, 0.88), ("C#5", 1.5, 0.92), ("C5", 1.0, 0.84),
    ("A#4", 1.5, 0.86), ("G#4", 1.0, 0.82), ("F#4", 1.5, 0.84),
]
CANOPY_78: list[tuple[str, float, float]] = [
    ("F#5", 1.0, 0.88), ("A#5", 0.5, 0.80), ("C6", 0.5, 0.86), ("C#6", 1.5, 0.92),
    ("D#6", 1.0, 0.88), ("C#6", 0.5, 0.82), ("A#5", 0.5, 0.80), ("G#5", 1.5, 0.84),
]

LYDIAN_CHORDS = [
    "F#3,A#3,C#4,F4", "G#3,C4,D#4,F#4", "D#3,F#3,A#3,C#4", "C#3,F3,G#3,C4",
]
LYDIAN_BASS = ["F#1", "G#1", "D#1", "C#1"]


def write_s1_canopy(
    start: int,
    bars_54: int,
    t_wh_human: Lane,
    t_wh_steam: Lane,
    t_tb_bottle: Lane,
    t_tb_whirly: Lane,
    t_wf_serge: Lane,
) -> None:
    """Faithful 5/4 Morricone Whistle, Glass Bottles, Whirly & Serge/Fairchild Canopy (S1 & S6)."""
    for bar in range(bars_54):
        b0 = start + bar * 5
        ch = LYDIAN_CHORDS[bar % len(LYDIAN_CHORDS)]

        if bar % 2 == 0:
            t_wf_serge.seek(b0)
            t_wf_serge.add(ch, 9.5, 0.58)
        if bar % 3 == 0:
            t_wh_steam.seek(b0)
            t_wh_steam.add("F#3" if bar % 6 == 0 else "C#3", 13.0, 0.44)
        # Tuned glass-bottle Helmholtz 5/4 arpeggio
        t_tb_bottle.seek(b0)
        t_tb_bottle.seq([
            ("F#4" if bar % 2 == 0 else "G#4", 1.5, 0.64),
            ("A#4", 1.0, 0.58),
            ("C#5" if bar % 2 == 0 else "C5", 1.5, 0.66),
            ("F#4", 1.0, 0.54),
        ])
        if bar % 2 == 1:
            t_tb_whirly.seek(b0 + 0.5)
            t_tb_whirly.add("C#4" if bar % 4 == 1 else "F#4", 4.0, 0.52)

    t_wh_human.seek(start + 5)
    t_wh_human.seq(CANOPY_54)
    if bars_54 >= 10:
        t_wh_human.seek(start + 30)
        t_wh_human.seq(CANOPY_54)


def write_s2_dnb(
    start: int,
    bars_44: int,
    t_kick: Lane,
    t_snare: Lane,
    t_hihat: Lane,
    t_tb_tubulum: Lane,
    t_tb_slaptube: Lane,
    t_wf_buchla: Lane,
    t_wf_lockhart: Lane,
    t_wh_slide: Lane,
    t_wh_pea: Lane,
) -> None:
    """Faithful 160 BPM Liquid Jungle — Buchla 259, Blue-Man PVC Tubulum & 1176LN/dbx160 (S2 & S5)."""
    for bar in range(bars_44):
        b0 = start + bar * 4
        r = LYDIAN_BASS[(bar // 2) % len(LYDIAN_BASS)]
        ch = LYDIAN_CHORDS[(bar // 2) % len(LYDIAN_CHORDS)]

        # 160 bpm two-step Amen liquid DnB drums (through 1176LN British Mode!)
        in_bridge = (bars_44 >= 32 and 16 <= bar < 28)
        t_kick.seek(b0)
        if in_bridge:
            t_kick.seq([("F#1", 0.5, 0.86), ("R", 3.5, None)])
        else:
            t_kick.seq([("F#1", 0.5, 0.94), ("R", 2.0, None), ("F#1", 0.5, 0.90), ("R", 1.0, None)])
        t_snare.seek(b0)
        if in_bridge:
            t_snare.seq([("R", 2.0, None), ("C#3", 0.5, 0.82), ("R", 1.5, None)])
        else:
            t_snare.seq([("R", 1.0, None), ("C#3", 0.5, 0.90), ("R", 1.5, None), ("C#3", 0.5, 0.86), ("C#3", 0.5, 0.62 if bar % 2 == 1 else 0.0)])
        t_hihat.seek(b0)
        for s in range(8):
            if in_bridge and s % 2 == 1:
                t_hihat.rest(0.5)
            else:
                t_hihat.add("A3", 0.5, 0.80 if s in (0, 2, 4, 6) else 0.62)

        # Closed-end steel conduit slaptube bass pipes (through dbx 160 VU punch!)
        t_tb_slaptube.seek(b0)
        if in_bridge:
            t_tb_slaptube.seq([(r, 3.5, 0.82), ("R", 0.5, None)])
        else:
            t_tb_slaptube.seq([(r, 1.5, 0.90), ("R", 0.5, None), (r, 1.0, 0.86), ("C#2" if bar % 2 == 1 else r, 1.0, 0.82)])

        # Blue Man Group paddle-struck PVC tubulum interlocking break percussion
        if not in_bridge:
            t_tb_tubulum.seek(b0)
            t_tb_tubulum.seq([
                ("F#2", 0.5, 0.84), ("C#3", 0.5, 0.72), ("A#2", 0.5, 0.78), ("F#2", 0.5, 0.70),
                ("C3", 0.5, 0.82), ("A#2", 0.5, 0.72), ("G#2", 0.5, 0.76), ("C#3", 0.5, 0.80),
            ])

        # Buchla 259 wavefolded bass-lead & Lockhart liquid chords
        if not in_bridge:
            t_wf_buchla.seek(b0)
            t_wf_buchla.seq([(r, 2.0, 0.84), ("C#2" if bar % 2 == 0 else "D#2", 1.5, 0.80), ("R", 0.5, None)])
        if bar % 4 == 0:
            t_wf_lockhart.seek(b0)
            t_wf_lockhart.add(ch, 14.5, 0.68 if in_bridge else 0.54)

        # Jungle-rave Acme Thunderer pea-whistle fills & brass slide-whistle swoops!
        if bar % 8 == 7:
            t_wh_pea.seek(b0 + 2.0)
            t_wh_pea.seq([("F#5", 0.5, 0.72), ("R", 0.25, None), ("F#5", 0.5, 0.78), ("R", 0.75, None)])
        if bar in (4, 20):
            t_wh_slide.seek(b0)
            t_wh_slide.seq(CANOPY_DNB)
        elif bar % 8 == 3 and bar not in (3, 19):
            t_wh_slide.seek(b0 + 1.0)
            t_wh_slide.add("C#5", 2.5, 0.68)


def build_song() -> dict:
    # 1. WHISTLE (5 modes via whistle-* patches)
    t_wh_human = Lane()
    t_wh_slide = Lane()
    t_wh_tin = Lane()
    t_wh_steam = Lane()
    t_wh_pea = Lane()

    # 2. WAVEFOLD (5 modes via wavefold-* patches)
    t_wf_buchla = Lane()
    t_wf_serge = Lane()
    t_wf_lockhart = Lane()
    t_wf_cheby = Lane()
    t_wf_octave = Lane()

    # 3. TUBULUM (5 modes inline: tubulum, boomwhacker, bottle, whirly, slaptube)
    t_tb_tubulum = Lane()
    t_tb_boom = Lane()
    t_tb_bottle = Lane()
    t_tb_whirly = Lane()
    t_tb_slaptube = Lane()

    # 4. Supporting liquid DnB & 7/8 percussion (compressed through varimu: fet76 / dbx160 / zener!)
    t_kick = Lane()
    t_snare = Lane()
    t_hihat = Lane()

    # =========================================================================
    # S1 (0..60b @ 72 bpm 5/4): Morricone Whistle, Glass Bottles & Serge/Fairchild
    # =========================================================================
    write_s1_canopy(B_S1, 12, t_wh_human, t_wh_steam, t_tb_bottle, t_tb_whirly, t_wf_serge)

    # =========================================================================
    # S2 (60..220b @ 160 bpm 4/4): Liquid Jungle — Buchla, PVC Tubulum & 1176LN
    # =========================================================================
    write_s2_dnb(
        B_S2, 40,
        t_kick, t_snare, t_hihat, t_tb_tubulum, t_tb_slaptube,
        t_wf_buchla, t_wf_lockhart, t_wh_slide, t_wh_pea,
    )

    # =========================================================================
    # S3 (220..332b @ 116 bpm 7/8, 32 bars of 3.5b): Tin Whistle, Boomwhackers & Octavia/Zener
    # =========================================================================
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        r = LYDIAN_BASS[bar % len(LYDIAN_BASS)]
        ch = LYDIAN_CHORDS[bar % len(LYDIAN_CHORDS)]

        t_kick.seek(b0)
        t_kick.seq([("F#1", 0.5, 0.90), ("R", 1.5, None), ("F#1", 0.5, 0.86), ("R", 1.0, None)])
        t_snare.seek(b0)
        t_snare.seq([("R", 1.0, None), ("C#3", 0.5, 0.88), ("R", 1.0, None), ("C#3", 0.5, 0.84), ("R", 0.5, None)])
        t_hihat.seek(b0)
        for s in range(7):
            t_hihat.add("A3", 0.5, 0.78 if s in (0, 2, 4) else 0.58)

        t_tb_slaptube.seek(b0)
        t_tb_slaptube.seq([(r, 1.0, 0.86), (r, 1.0, 0.82), (r, 1.5, 0.88)])

        # 7/8 tuned plastic Boomwhacker hocket riff!
        t_tb_boom.seek(b0)
        t_tb_boom.seq([
            ("F#3", 0.5, 0.82), ("A#3", 0.5, 0.76), ("C4", 0.5, 0.84), ("C#4", 0.5, 0.78),
            ("A#3", 0.5, 0.76), ("G#3", 0.5, 0.74), ("F#3", 0.5, 0.80),
        ])

        # Chebyshev polynomial sculpted chords & Octavia rectified octave-up lead (through Abbey Road Zener!)
        t_wf_cheby.seek(b0)
        t_wf_cheby.add(ch, 3.0, 0.62)
        if bar % 2 == 1:
            t_wf_octave.seek(b0)
            t_wf_octave.seq([("F#3", 1.0, 0.82), ("C#4", 1.0, 0.84), ("C4", 0.5, 0.78), ("A#3", 1.0, 0.80)])

    # Irish penny tin whistle dancing the 7/8 Canopy phrases (with 2nd-register overblow!)
    for phrase_off in (7.0, 35.0, 63.0, 91.0):
        t_wh_tin.seek(B_S3 + phrase_off)
        t_wh_tin.seq(CANOPY_78)

    # =========================================================================
    # S4 (332..362b @ 72 bpm 5/4, 6 bars): Hushed Glass-Bottle, Steam & LA-2A Velvet Valley
    # =========================================================================
    t_wh_steam.seek(B_S4)
    t_wh_steam.add("F#3", 28.0, 0.34)
    for bar in range(6):
        b0 = B_S4 + bar * 5
        t_tb_bottle.seek(b0)
        t_tb_bottle.seq([("F#4", 2.5, 0.38), ("C#5", 2.5, 0.36)])
        if bar % 2 == 1:
            t_tb_whirly.seek(b0)
            t_tb_whirly.add("A#3", 4.5, 0.36)
    t_wh_human.seek(B_S4 + 10)
    t_wh_human.seq([(p, d, v * 0.65) for p, d, v in CANOPY_54])

    # =========================================================================
    # S5 (362..410b @ 160 bpm 4/4, 12 bars): Faithful Liquid Jungle Return
    # =========================================================================
    write_s2_dnb(
        B_S5, 12,
        t_kick, t_snare, t_hihat, t_tb_tubulum, t_tb_slaptube,
        t_wf_buchla, t_wf_lockhart, t_wh_slide, t_wh_pea,
    )

    # =========================================================================
    # S6 (410..440b @ 72 bpm 5/4, 6 bars): Faithful 5/4 Morricone Whistle Canopy Coda
    # =========================================================================
    write_s1_canopy(B_S6, 6, t_wh_human, t_wh_steam, t_tb_bottle, t_tb_whirly, t_wf_serge)

    # =========================================================================
    # Live continuous automation across ALL FOUR z86 engines!
    # =========================================================================
    wh_br_pts = [(0, 0.62), (25, 0.88), (55, 0.68), (342, 0.56), (410, 0.65), (435, 0.84)]
    slide_gl_pts = [(60, 0.0), (72, -6.0), (75, 5.5), (96, 0.0), (140, -7.0), (144, 6.0), (370, -5.0), (375, 5.0), (410, 0.0)]
    buchla_f_pts = [(60, 0.25), (108, 0.90), (156, 0.40), (204, 0.94), (362, 0.35), (404, 0.94)]
    buchla_s_pts = [(60, -0.55), (120, 0.65), (180, -0.60), (362, -0.40), (404, 0.70)]
    whirly_m_pts = [(0, 0.25), (30, 0.92), (58, 0.35), (332, 0.20), (358, 0.85), (410, 0.30), (435, 0.90)]
    zener_dr_pts = [(220, 0.35), (276, 0.85), (328, 0.50)]

    return {
        "meta": {
            "title": "Morricone Whistles, PVC Tubulum, Buchla Wavefolds & Abbey Road Zener",
            "artist": "chirpers",
            "album": "Demo Tape",
        },
        "about": (
            "Demo Tape t3 v2 on live z86 pin 91175e9f: F# Lydian 5/4 Morricone canopy -> "
            "160 bpm liquid DnB -> 7/8 Celtic tin whistle & boomwhacker math-funk -> hushed "
            "glass-bottle valley, showcasing all four newly live z86 engines (whistle, wavefold, "
            "tubulum, varimu — all 20 modes)."
        ),
        "event_stable": True,
        "tempo": [
            {"at": f"{B_S1}b", "bpm": 72, "meter": "5/4"},
            {"at": f"{B_S2}b", "bpm": 160, "meter": "4/4"},
            {"at": f"{B_S3}b", "bpm": 116, "meter": "7/8"},
            {"at": f"{B_S4}b", "bpm": 72, "meter": "5/4"},
            {"at": f"{B_S5}b", "bpm": 160, "meter": "4/4"},
            {"at": f"{B_S6}b", "bpm": 72, "meter": "5/4"},
        ],
        "tracks": [
            # --- 1. WHISTLE (5 modes via whistle-* patches) ---
            {
                "name": "wh_human_lead", "gain": "-5.5dB", "pan": -0.14,
                "patch": {
                    "extends": "whistle-human",
                    "synth": {
                        "layers": [{
                            "type": "whistle",
                            "whistle": {
                                "kind": "human",
                                "breath": {"value": 0.5, "mod": [{"src": "auto.br", "amount": 0.5}]},
                                "glide": 0.0, "trill": 0.45, "chiff": 0.34, "warmth": 0.38, "spread": 0.36,
                            },
                        }],
                        "amp": "18ms 0 0.88 260ms",
                    },
                    "fx": ["varimu kind=la2a drive=0.52 release=0.55 color=0.45 link=0.85 sc_hp=0.25 mix=0.80"],
                },
                "auto": {"br": {"points": pts_list(wh_br_pts)}},
                "score": t_wh_human.finish(),
            },
            {
                "name": "wh_slide_dnb", "gain": "-6.0dB", "pan": 0.22,
                "patch": {
                    "extends": "whistle-slide",
                    "synth": {
                        "layers": [{
                            "type": "whistle",
                            "whistle": {
                                "kind": "slide", "breath": 0.82,
                                "glide": {"value": 0.0, "mod": [{"src": "auto.gl", "amount": 1.0}]},
                                "trill": 0.25, "chiff": 0.30, "warmth": 0.30, "spread": 0.32,
                            },
                        }],
                        "amp": "12ms 0 0.90 220ms",
                    },
                },
                "auto": {"gl": {"points": pts_list(slide_gl_pts)}},
                "score": t_wh_slide.finish(),
            },
            {"name": "wh_tin_78", "gain": "-5.8dB", "pan": -0.20, "patch": "whistle-tin", "score": t_wh_tin.finish()},
            {
                "name": "wh_steam_horizon", "gain": "-7.8dB", "pan": 0.0,
                "patch": {
                    "extends": "whistle-steam",
                    "fx": ["varimu kind=la2a drive=0.48 release=0.68 color=0.48 link=0.90 sc_hp=0.20 mix=0.85"],
                },
                "score": t_wh_steam.finish(),
            },
            {"name": "wh_pea_rave", "gain": "-8.2dB", "pan": 0.32, "patch": "whistle-pea", "score": t_wh_pea.finish()},

            # --- 2. WAVEFOLD (5 modes via wavefold-* patches) ---
            {
                "name": "wf_buchla_bass", "gain": "-3.2dB", "pan": 0.0,
                "patch": {
                    "extends": "wavefold-buchla",
                    "fx": [
                        {
                            "type": "wavefold", "kind": "buchla",
                            "folds": {"value": 0.5, "mod": [{"src": "auto.fl", "amount": 0.5}]},
                            "symmetry": {"value": 0.0, "mod": [{"src": "auto.sy", "amount": 1.0}]},
                            "tone": 0.72, "res": 0.30, "spread": 0.45, "mix": 0.92,
                        },
                        "varimu kind=dbx160 drive=0.62 release=0.30 color=0.45 link=0.85 sc_hp=0.20 mix=0.85",
                    ],
                },
                "auto": {
                    "fl": {"points": pts_list(buchla_f_pts)},
                    "sy": {"points": pts_list(buchla_s_pts)},
                },
                "score": t_wf_buchla.finish(),
            },
            {
                "name": "wf_serge_pad", "gain": "-6.0dB", "pan": 0.0,
                "patch": {
                    "extends": "wavefold-serge",
                    "fx": [
                        "wavefold kind=serge folds=0.58 symmetry=0.0 tone=0.64 res=0.24 spread=0.68 mix=0.90",
                        "varimu kind=fairchild drive=0.55 release=0.62 color=0.55 link=0.90 sc_hp=0.25 mix=0.85",
                    ],
                },
                "score": t_wf_serge.finish(),
            },
            {"name": "wf_lockhart_dnb", "gain": "-6.8dB", "pan": 0.0, "patch": "wavefold-lockhart", "score": t_wf_lockhart.finish()},
            {
                "name": "wf_cheby_78", "gain": "-6.4dB", "pan": -0.22,
                "patch": {
                    "extends": "wavefold-cheby",
                    "fx": [
                        "wavefold kind=cheby folds=0.66 symmetry=0.28 tone=0.72 res=0.28 spread=0.62 mix=0.90",
                        {"type": "varimu", "kind": "zener", "drive": {"value": 0.5, "mod": [{"src": "auto.dr", "amount": 0.5}]}, "release": 0.42, "color": 0.58, "link": 0.85, "sc_hp": 0.25, "mix": 0.85},
                    ],
                },
                "auto": {"dr": {"points": pts_list(zener_dr_pts)}},
                "score": t_wf_cheby.finish(),
            },
            {
                "name": "wf_octave_78", "gain": "-6.2dB", "pan": 0.26,
                "patch": {
                    "extends": "wavefold-octave",
                    "fx": [
                        "wavefold kind=octave folds=0.62 symmetry=0.14 tone=0.74 res=0.26 spread=0.46 mix=0.92",
                        "varimu kind=zener drive=0.65 release=0.38 color=0.62 link=0.85 sc_hp=0.30 mix=0.85",
                    ],
                },
                "score": t_wf_octave.finish(),
            },

            # --- 3. TUBULUM (5 modes inline) ---
            {
                "name": "tb_tubulum_dnb", "gain": "-5.2dB", "pan": -0.28,
                "patch": {
                    "synth": {"layers": [{"type": "tubulum", "tubulum": {"kind": "tubulum", "decay": "0.55s", "spread": 0.78, "excite": 0.78, "tone": 0.62, "motion": 0.42}}], "amp": "2ms 0 0.92 260ms"},
                    "fx": ["varimu kind=fet76 drive=0.68 release=0.25 color=0.52 link=0.85 sc_hp=0.30 mix=0.80"],
                },
                "score": t_tb_tubulum.finish(),
            },
            {
                "name": "tb_slaptube_bass", "gain": "-2.8dB", "pan": 0.0,
                "patch": {
                    "synth": {"layers": [{"type": "tubulum", "tubulum": {"kind": "slaptube", "decay": "0.75s", "spread": 0.30, "excite": 0.82, "tone": 0.56, "motion": 0.35}}], "amp": "2ms 0 0.94 320ms"},
                    "fx": ["varimu kind=dbx160 drive=0.65 release=0.28 color=0.48 link=0.90 sc_hp=0.15 mix=0.85"],
                },
                "score": t_tb_slaptube.finish(),
            },
            {
                "name": "tb_boom_78", "gain": "-5.5dB", "pan": 0.24,
                "patch": {
                    "synth": {"layers": [{"type": "tubulum", "tubulum": {"kind": "boomwhacker", "decay": "0.45s", "spread": 0.74, "excite": 0.76, "tone": 0.66, "motion": 0.38}}], "amp": "2ms 0 0.92 220ms"},
                    "fx": ["varimu kind=zener drive=0.58 release=0.36 color=0.50 link=0.85 sc_hp=0.30 mix=0.80"],
                },
                "score": t_tb_boom.finish(),
            },
            {
                "name": "tb_bottle_54", "gain": "-5.8dB", "pan": -0.18,
                "patch": {
                    "synth": {"layers": [{"type": "tubulum", "tubulum": {"kind": "bottle", "decay": "1.15s", "spread": 0.82, "excite": 0.66, "tone": 0.64, "motion": 0.52}}], "amp": "8ms 0 0.88 520ms"},
                    "fx": ["varimu kind=la2a drive=0.46 release=0.62 color=0.42 link=0.88 sc_hp=0.25 mix=0.80"],
                },
                "score": t_tb_bottle.finish(),
            },
            {
                "name": "tb_whirly_54", "gain": "-6.8dB", "pan": 0.28,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "tubulum",
                            "tubulum": {
                                "kind": "whirly", "decay": "1.4s", "spread": 0.88,
                                "excite": 0.72, "tone": 0.62,
                                "motion": {"value": 0.5, "mod": [{"src": "auto.mo", "amount": 0.5}]},
                            },
                        }],
                        "amp": "40ms 0 0.86 580ms",
                    },
                },
                "auto": {"mo": {"points": pts_list(whirly_m_pts)}},
                "score": t_tb_whirly.finish(),
            },

            # --- 4. 160 BPM & 7/8 DRUM ANCHOR (1176LN British Mode + dbx160!) ---
            {
                "name": "kick_dbx", "gain": "-1.6dB", "pan": 0.0,
                "patch": {
                    "synth": {"layers": [{"type": "drum", "decay": "360ms", "sweep": 1.9}], "amp": "1ms 0 1 320ms"},
                    "fx": ["varimu kind=dbx160 drive=0.68 release=0.26 color=0.44 link=0.95 sc_hp=0.10 mix=0.85"],
                },
                "score": t_kick.finish(),
            },
            {
                "name": "snare_1176", "gain": "-4.2dB", "pan": 0.04,
                "patch": {
                    "synth": {"layers": [{"type": "snare", "snare": {"kind": "snare", "wires": 0.80, "shell": 0.72, "damp": 0.24}}], "amp": "1ms 0 1 200ms"},
                    "fx": ["varimu kind=fet76 drive=0.76 release=0.22 color=0.58 link=0.85 sc_hp=0.35 mix=0.82"],
                },
                "score": t_snare.finish(),
            },
            {
                "name": "hihat_bronze", "gain": "-6.8dB", "pan": -0.24,
                "patch": "cymbal-hihat",
                "score": t_hihat.finish(),
            },
        ],
        "master": {
            "gain": "0.0dB",
            "fx": [
                "gain gain=-8.0dB",
                "filter kind=hp cutoff=32Hz",
                "varimu kind=fairchild drive=0.40 release=0.52 color=0.45 link=0.95 sc_hp=0.35 mix=0.62",
                "filter kind=lowshelf cutoff=250Hz gain=2.2dB",
                "filter kind=highshelf cutoff=2800Hz gain=-3.4dB",
                "limiter ceiling=-1.3dB",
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
