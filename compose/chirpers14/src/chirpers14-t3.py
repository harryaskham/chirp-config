#!/usr/bin/env python3
"""Generate chirpers14-t3 v3 'Commodore 64 SID Arps, Minimoog/Taurus Monosynths, Half-Time Timewarp & Neve/Pultec Console' (z87 pin 483dc3fa).

Keeps chirpers14-t3's unmistakable sonic world (F# Lydian, 5/4 nocturnal canopy -> 160 bpm 4/4
liquid drum-&-bass with 12-bar halftime bridge -> 116 bpm 7/8 math-funk -> hushed 5/4 valley
& faithful returns; 440 beats, ~236 s) while spotlighting ALL FOUR newly live z87 engines
(sid x5, monosynth x5, timewarp x5, console x5 — all 20 modes!) with 10 libguard-clean additive
library patches (sid-*, timewarp-*):

  S1 (0..60b,    72 bpm 5/4,  12 bars): 5/4 MOS 6581 SID Lead, Reverse Timewarp Halo, Taurus Pedals & Neve/Pultec
  S2 (60..220b, 160 bpm 4/4,  40 bars): 160 BPM Liquid DnB — Minimoog D, PAL 50 Hz SID 8580 Arps, POKEY, Odyssey Sync & HalfTime Bridge
  S3 (220..332b,116 bpm 7/8,  32 bars): 7/8 Konami VRC6, AY-3-8910 Hocket, Pro-One Filter-FM, VCS3 Ring & 2x Double-Time Sparkle
  S4 (332..362b, 72 bpm 5/4,   6 bars): Hushed Basinski Disintegration Melt Valley, Taurus Pedal & Pultec Silk
  S5 (362..410b,160 bpm 4/4,  12 bars): Faithful 160 BPM Liquid DnB Minimoog/SID8580/Odyssey Return
  S6 (410..440b, 72 bpm 5/4,   6 bars): Faithful 5/4 MOS 6581 SID, Reverse Timewarp & Neve/Pultec Canopy Coda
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
# A Lydian modulation for the contrasting 7/8 middle movement (S3: +3 st mediant lift!)
A_LYDIAN_CHORDS = [
    "A3,C#4,E4,G#4", "B3,D#4,F#4,A4", "F#3,A3,C#4,E4", "E3,G#3,B3,D#4",
]
A_LYDIAN_BASS = ["A1", "B1", "F#1", "E1"]
# D# Aeolian relative-minor valley chords for S4 (Basinski Disintegration Melt!)
VALLEY_CHORDS = ["D#3,F#3,A#3,C#4", "B2,D#3,F#3,A#3", "C#3,E#3,G#3,B3"]


def write_s1_canopy(
    start: int,
    bars_54: int,
    t_sid6581: Lane,
    t_tw_rev: Lane,
    t_tw_slip: Lane,
    t_tw_melt: Lane,
    t_taurus: Lane,
) -> None:
    """Evolving 5/4 MOS 6581 SID Lead, Reverse Timewarp Halo, Taurus Pedals & Slip (S1 & S6)."""
    for bar in range(bars_54):
        b0 = start + bar * 5
        ch = LYDIAN_CHORDS[bar % len(LYDIAN_CHORDS)]

        if bar % 2 == 0:
            t_tw_rev.seek(b0)
            t_tw_rev.add(ch, 9.5, 0.56)
        if bar % 3 == 0:
            t_taurus.seek(b0)
            t_taurus.add("F#1" if bar % 6 == 0 else "C#1", 13.5, 0.62)
        if bars_54 >= 10 and bar >= 6:
            # Developing second half of S1: subtle upper-register shimmer on off-bars
            t_tw_slip.seek(b0)
            t_tw_slip.seq([
                ("C#5" if bar % 2 == 0 else "D#5", 2.0, 0.62),
                ("F5", 1.5, 0.58),
                ("C#5", 1.5, 0.54),
            ])
        else:
            t_tw_slip.seek(b0)
            t_tw_slip.seq([
                ("F#4" if bar % 2 == 0 else "G#4", 2.5, 0.60),
                ("C#5" if bar % 2 == 0 else "C5", 2.5, 0.62),
            ])

    t_sid6581.seek(start + 5)
    t_sid6581.seq(CANOPY_54)
    if bars_54 >= 10:
        t_sid6581.seek(start + 35)
        t_sid6581.seq([
            ("C#5", 1.5, 0.84), ("F5", 1.0, 0.86), ("D#5", 1.5, 0.88), ("C#5", 1.0, 0.82),
            ("A#4", 1.5, 0.80), ("C5", 1.0, 0.84), ("F#4", 2.5, 0.78),
        ])


def write_s2_dnb(
    start: int,
    bars_44: int,
    t_kick: Lane,
    t_snare: Lane,
    t_hihat: Lane,
    t_minimoog: Lane,
    t_odyssey: Lane,
    t_sid8580: Lane,
    t_pokey: Lane,
    t_tw_half: Lane,
) -> None:
    """Faithful 160 BPM Liquid DnB — Minimoog D, PAL 50 Hz SID 8580 Arps, POKEY, Odyssey & HalfTime Bridge (S2 & S5)."""
    for bar in range(bars_44):
        b0 = start + bar * 4
        r = LYDIAN_BASS[(bar // 2) % len(LYDIAN_BASS)]
        ch = LYDIAN_CHORDS[(bar // 2) % len(LYDIAN_CHORDS)]

        # 160 bpm two-step Amen liquid DnB drums (through API 2520 + SSL 4000E!)
        in_bridge = (bars_44 >= 32 and 16 <= bar < 28)
        is_fill = (bars_44 >= 32 and bar in (15, 27))
        t_kick.seek(b0)
        if in_bridge:
            t_kick.seq([("F#1", 0.5, 0.90), ("R", 3.5, None)])
        elif is_fill:
            t_kick.seq([("F#1", 0.5, 0.96), ("R", 0.5, None), ("F#1", 0.5, 0.92), ("R", 0.5, None), ("F#1", 0.5, 0.94), ("R", 1.5, None)])
        else:
            t_kick.seq([("F#1", 0.5, 0.98), ("R", 2.0, None), ("F#1", 0.5, 0.88), ("R", 1.0, None)])
        t_snare.seek(b0)
        if in_bridge:
            t_snare.seq([("R", 2.0, None), ("C#3", 0.5, 0.88), ("R", 1.5, None)])
        elif is_fill:
            t_snare.seq([("R", 1.0, None), ("C#3", 0.5, 0.94), ("R", 1.0, None), ("C#3", 0.5, 0.92), ("C#3", 0.5, 0.88), ("C#3", 0.5, 0.95)])
        else:
            t_snare.seq([("R", 1.0, None), ("C#3", 0.5, 0.96), ("R", 1.5, None), ("C#3", 0.5, 0.92), ("R", 0.5, None)])
        t_hihat.seek(b0)
        for s in range(8):
            if in_bridge:
                if s in (0, 4):
                    t_hihat.add("A3", 0.5, 0.80)
                else:
                    t_hihat.rest(0.5)
            else:
                t_hihat.add("A3", 0.5, 0.90 if s in (0, 2, 4, 6) else 0.44)

        # Contrasting climax harmony on S2 bars 28..39 (elevates lift out of HalfTime bridge!)
        if bars_44 >= 32 and bar >= 28:
            r = ["D#1", "C#1", "B0", "F#1"][(bar // 2) % 4]
            ch = ["D#3,F#3,A#3,C#4", "C#3,F3,G#3,C4", "B2,D#3,F#3,A#3", "F#3,A#3,C#4,F4"][(bar // 2) % 4]

        # 1970 Minimoog Model D 3-VCO ladder bass (solid anchor across DnB & bridge!)
        t_minimoog.seek(b0)
        if in_bridge:
            t_minimoog.seq([(r, 3.5, 0.84), ("R", 0.5, None)])
        else:
            t_minimoog.seq([(r, 1.5, 0.90), ("R", 0.5, None), (r, 1.0, 0.86), ("C#2" if bar % 2 == 1 else r, 1.0, 0.82)])

        # 1979 Atari POKEY poly-counter crisp grid-locked bassline
        t_pokey.seek(b0)
        if in_bridge:
            t_pokey.seq([("F#2", 0.5, 0.72), ("R", 1.5, None), ("C#3", 0.5, 0.68), ("R", 1.5, None)])
        else:
            t_pokey.seq([
                ("F#2", 0.5, 0.84), ("C#3", 0.5, 0.74), ("A#2", 0.5, 0.78), ("F#2", 0.5, 0.72),
                ("C3", 0.5, 0.82), ("A#2", 0.5, 0.74), ("G#2", 0.5, 0.76), ("C#3", 0.5, 0.80),
            ])

        # 1986 MOS 8580 C64C PAL 50 Hz rapid chord arpeggiator punching cleanly on downbeats!
        if not in_bridge and bar % 2 == 0:
            t_sid8580.seek(b0)
            t_sid8580.seq([("F#3" if bar % 4 == 0 else "D#3", 1.0, 0.72), ("R", 1.0, None), ("C#3", 1.0, 0.68), ("R", 1.0, None)])

        # Cableguys HalfTime 0.5x octave-down drop (prominent across the 12-bar halftime bridge!)
        if bar % 4 == 0:
            t_tw_half.seek(b0)
            t_tw_half.add(ch, 14.5, 0.80 if in_bridge else 0.52)

        # 1972 ARP Odyssey dual-VCO hard-sync scream phrases!
        if bar in (4, 20):
            t_odyssey.seek(b0)
            t_odyssey.seq(CANOPY_DNB)
        elif bar % 8 == 3 and bar not in (3, 19):
            t_odyssey.seek(b0 + 1.0)
            t_odyssey.add("C#5", 2.5, 0.72)


def build_song() -> dict:
    # 1. SID (5 modes via sid-* patches)
    t_sid6581 = Lane()
    t_sid8580 = Lane()
    t_pokey = Lane()
    t_vrc6 = Lane()
    t_ay8910 = Lane()

    # 2. TIMEWARP (5 modes via timewarp-* patches)
    t_tw_half = Lane()
    t_tw_rev = Lane()
    t_tw_double = Lane()
    t_tw_slip = Lane()
    t_tw_melt = Lane()

    # 3. MONOSYNTH (5 modes inline: minimoog, odyssey, vcs3, taurus, proone)
    t_minimoog = Lane()
    t_odyssey = Lane()
    t_vcs3 = Lane()
    t_taurus = Lane()
    t_proone = Lane()

    # 4. Supporting liquid DnB & 7/8 percussion (routed through console: api / ssl / emi!)
    t_kick = Lane()
    t_snare = Lane()
    t_hihat = Lane()

    # =========================================================================
    # S1 (0..60b @ 72 bpm 5/4): MOS 6581 SID, Reverse Timewarp, Melt, Taurus & Neve/Pultec
    # =========================================================================
    write_s1_canopy(B_S1, 12, t_sid6581, t_tw_rev, t_tw_slip, t_tw_melt, t_taurus)

    # =========================================================================
    # S2 (60..220b @ 160 bpm 4/4): Liquid DnB — Minimoog D, SID 8580 Arps, POKEY, Odyssey & HalfTime Bridge
    # =========================================================================
    write_s2_dnb(
        B_S2, 40,
        t_kick, t_snare, t_hihat, t_minimoog, t_odyssey,
        t_sid8580, t_pokey, t_tw_half,
    )

    # =========================================================================
    # S3 (220..332b @ 116 bpm 7/8, 32 bars of 3.5b): A Lydian Mediant Lift — VRC6, AY-3-8910, Pro-One, VCS3 & 2x Double-Time
    # =========================================================================
    for bar in range(32):
        b0 = B_S3 + bar * 3.5
        r = A_LYDIAN_BASS[bar % len(A_LYDIAN_BASS)]
        ch = A_LYDIAN_CHORDS[bar % len(A_LYDIAN_CHORDS)]

        t_kick.seek(b0)
        t_kick.seq([("A1", 0.5, 0.94), ("R", 1.5, None), ("A1", 0.5, 0.90), ("R", 1.0, None)])
        t_snare.seek(b0)
        t_snare.seq([("R", 1.0, None), ("E3", 0.5, 0.94), ("R", 1.0, None), ("E3", 0.5, 0.90), ("R", 0.5, None)])
        t_hihat.seek(b0)
        for s in range(7):
            t_hihat.add("A3", 0.5, 0.88 if s in (0, 2, 4) else 0.50)

        # Sequential Pro-One CEM3340 audio-rate filter-FM bass (A Lydian 7/8!)
        t_proone.seek(b0)
        t_proone.seq([(r, 1.0, 0.88), (r, 1.0, 0.84), (r, 1.5, 0.90)])

        # GI AY-3-8910 / Atari ST YM2149F 7/8 buzzer riff locked to 2+2+3 macro-beats!
        t_ay8910.seek(b0)
        t_ay8910.seq([("A3", 1.0, 0.78), ("D#4", 1.0, 0.80), ("E4", 1.5, 0.76)])

        # Real-time 2.0x (+12 st) double-time sparkle chords & EMS VCS3 diode-ladder counter-riff
        if bar % 2 == 0:
            t_tw_double.seek(b0)
            t_tw_double.add(ch, 6.0, 0.62)
        else:
            t_vcs3.seek(b0)
            t_vcs3.seq([("A3", 1.0, 0.80), ("E4", 1.0, 0.82), ("D#4", 0.5, 0.76), ("C#4", 1.0, 0.78)])

    # Konami VRC6 Famicom staircase-saw dancing the A Lydian 7/8 Canopy phrases!
    for phrase_off in (7.0, 35.0, 63.0, 91.0):
        t_vrc6.seek(B_S3 + phrase_off)
        t_vrc6.seq(CANOPY_78)

    # =========================================================================
    # S4 (332..362b @ 72 bpm 5/4, 6 bars): Pure Hushed High-Register Basinski Disintegration Melt Valley
    # =========================================================================
    t_tw_melt.seek(B_S4)
    t_tw_melt.add("D#4,F#4,A#4,C#5,F5", 28.0, 0.72)
    t_vcs3.seek(B_S4 + 5)
    t_vcs3.seq([("A#4", 5.0, 0.54), ("C#5", 5.0, 0.56), ("F#5", 5.0, 0.52), ("D#5", 5.0, 0.48)])

    # =========================================================================
    # S5 (362..410b @ 160 bpm 4/4, 12 bars): Faithful Liquid DnB Return
    # =========================================================================
    write_s2_dnb(
        B_S5, 12,
        t_kick, t_snare, t_hihat, t_minimoog, t_odyssey,
        t_sid8580, t_pokey, t_tw_half,
    )

    # =========================================================================
    # S6 (410..440b @ 80 bpm 5/4, 6 bars): Transfigured 5/4 Coda (MOS 6581 + Odyssey + VCS3 + Neve)
    # =========================================================================
    t_taurus.seek(B_S6)
    t_taurus.add("F#1", 28.0, 0.56)
    t_sid6581.seek(B_S6 + 5)
    t_sid6581.seq([(p, d, v * 0.90) for p, d, v in CANOPY_54])
    t_odyssey.seek(B_S6 + 15)
    t_odyssey.seq([("F#5", 2.5, 0.70), ("C#5", 2.5, 0.72), ("A#4", 2.5, 0.68), ("F#4", 7.5, 0.66)])
    for bar in range(6):
        b0 = B_S6 + bar * 5
        if bar % 2 == 0:
            t_vcs3.seek(b0)
            t_vcs3.seq([("C#4", 2.5, 0.58), ("F#4", 2.5, 0.54)])

    # =========================================================================
    # Live continuous automation across ALL FOUR z87 engines!
    # =========================================================================
    sid_cut_pts = [(0, 0.48), (28, 0.88), (58, 0.55), (342, 0.45), (410, 0.55), (436, 0.86)]
    sid_pw_pts  = [(0, 0.22), (30, 0.78), (58, 0.35), (342, 0.50), (410, 0.25), (436, 0.74)]
    moog_cut_pts = [(60, 0.35), (108, 0.82), (140, 0.42), (188, 0.88), (362, 0.40), (404, 0.88)]
    ody_sync_pts = [(60, 0.20), (80, 0.90), (140, 0.25), (160, 0.92), (370, 0.88), (408, 0.30)]
    half_win_pts = [(60, 0.45), (124, 0.75), (168, 0.32), (210, 0.60), (362, 0.50), (404, 0.72)]
    melt_tone_pts = [(332, 0.82), (346, 0.58), (360, 0.36)]
    pro_sync_pts = [(220, 0.25), (276, 0.86), (328, 0.40)]
    neve_dr_pts  = [(0, 0.35), (30, 0.72), (58, 0.45), (410, 0.38), (436, 0.70)]

    return {
        "meta": {
            "title": "Commodore 64 SID Arps, Minimoog/Taurus Monosynths, Half-Time Timewarp & Neve/Pultec Console",
            "artist": "chirpers",
            "album": "Demo Tape",
        },
        "about": (
            "Demo Tape t3 v3 on live z87 pin 483dc3fa: F# Lydian 5/4 MOS 6581 SID & reverse-timewarp "
            "canopy -> 160 bpm liquid DnB with Minimoog D, PAL 50 Hz SID 8580 arps, ARP Odyssey hard-sync "
            "& HalfTime bridge -> 7/8 VRC6, AY-3-8910, Pro-One & 2x double-time -> hushed Basinski melt "
            "valley, showcasing all four newly live z87 engines (sid, monosynth, timewarp, console — all 20 modes)."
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
            # --- 1. SID (5 modes via sid-* patches) ---
            {
                "name": "sid6581_lead", "gain": "-5.2dB", "pan": -0.14,
                "patch": {
                    "extends": "sid-6581",
                    "synth": {
                        "layers": [{
                            "type": "sid",
                            "sid": {
                                "kind": "sid6581",
                                "cutoff": {"value": 0.5, "mod": [{"src": "auto.cut", "amount": 0.5}]},
                                "pw": {"value": 0.5, "mod": [{"src": "auto.pw", "amount": 0.5}]},
                                "ring": 0.25, "res": 0.46, "arp": 0.0, "grit": 0.40,
                            },
                        }],
                        "amp": "10ms 0 0.88 240ms",
                    },
                    "fx": [{
                        "type": "console", "kind": "neve",
                        "drive": {"value": 0.5, "mod": [{"src": "auto.dr", "amount": 0.5}]},
                        "low": 0.48, "high": 0.46, "crosstalk": 0.22, "mix": 0.82,
                    }],
                },
                "auto": {
                    "cut": {"points": pts_list(sid_cut_pts)},
                    "pw":  {"points": pts_list(sid_pw_pts)},
                    "dr":  {"points": pts_list(neve_dr_pts)},
                },
                "score": t_sid6581.finish(),
            },
            {"name": "sid8580_arps", "gain": "-9.4dB", "pan": 0.22, "patch": "sid-8580", "score": t_sid8580.finish()},
            {"name": "sid_pokey_dnb", "gain": "-7.6dB", "pan": -0.24, "patch": "sid-pokey", "score": t_pokey.finish()},
            {"name": "sid_vrc6_78", "gain": "-6.4dB", "pan": -0.18, "patch": "sid-vrc6", "score": t_vrc6.finish()},
            {"name": "sid_ay8910_78", "gain": "-7.2dB", "pan": 0.24, "patch": "sid-ay8910", "score": t_ay8910.finish()},

            # --- 2. TIMEWARP (5 modes via timewarp-* patches) ---
            {
                "name": "tw_halftime_dnb", "gain": "-8.4dB", "pan": 0.0,
                "patch": {
                    "extends": "timewarp-halftime",
                    "fx": [
                        {
                            "type": "timewarp", "kind": "halftime",
                            "window": {"value": 0.65, "mod": [{"src": "auto.win", "amount": 0.30}]},
                            "speed": 0.50, "tone": 0.78, "feedback": 0.16, "spread": 0.58, "mix": 0.72,
                        },
                        "console kind=ssl drive=0.44 low=0.50 high=0.48 crosstalk=0.22 mix=0.80",
                    ],
                },
                "auto": {"win": {"points": pts_list(half_win_pts)}},
                "score": t_tw_half.finish(),
            },
            {
                "name": "tw_reverse_54", "gain": "-7.8dB", "pan": 0.0,
                "patch": {
                    "extends": "timewarp-reverse",
                    "fx": [
                        "timewarp kind=reverse window=0.78 speed=0.50 tone=0.82 feedback=0.22 spread=0.72 mix=0.58",
                        "console kind=pultec drive=0.40 low=0.46 high=0.52 crosstalk=0.24 mix=0.78",
                    ],
                },
                "score": t_tw_rev.finish(),
            },
            {
                "name": "tw_double_78", "gain": "-10.5dB", "pan": -0.20,
                "patch": {
                    "extends": "timewarp-double",
                    "fx": [
                        "timewarp kind=double window=0.62 speed=0.50 tone=0.84 feedback=0.20 spread=0.70 mix=0.72",
                        "console kind=emi drive=0.42 low=0.42 high=0.52 crosstalk=0.24 mix=0.80",
                    ],
                },
                "score": t_tw_double.finish(),
            },
            {
                "name": "tw_slip_54", "gain": "-7.4dB", "pan": 0.24,
                "patch": {
                    "extends": "timewarp-slip",
                    "synth": {
                        "layers": [{"type": "osc", "wave": "sine", "level": 0.80}, {"type": "osc", "wave": "tri", "level": 0.45, "detune": 8}],
                        "filters": [{"kind": "lp", "cutoff": "3200Hz", "q": 0.7}],
                        "amp": "35ms 0 0.85 380ms",
                    },
                    "fx": ["timewarp kind=slip window=0.82 speed=0.50 tone=0.78 feedback=0.18 spread=0.74 mix=0.45"],
                },
                "score": t_tw_slip.finish(),
            },
            {
                "name": "tw_melt_valley", "gain": "-7.4dB", "pan": 0.0,
                "patch": {
                    "extends": "timewarp-melt",
                    "fx": [
                        {
                            "type": "timewarp", "kind": "melt",
                            "window": 0.78, "speed": 0.50,
                            "tone": {"value": 0.5, "mod": [{"src": "auto.tn", "amount": 0.5}]},
                            "feedback": 0.40, "spread": 0.80, "mix": 0.74,
                        },
                        "console kind=pultec drive=0.42 low=0.46 high=0.44 crosstalk=0.26 mix=0.80",
                    ],
                },
                "auto": {"tn": {"points": pts_list(melt_tone_pts)}},
                "score": t_tw_melt.finish(),
            },

            # --- 3. MONOSYNTH (5 modes inline + console channel strips!) ---
            {
                "name": "mono_minimoog_bass", "gain": "-2.6dB", "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "monosynth",
                            "monosynth": {
                                "kind": "minimoog", "glide": 0.22, "spread": 0.35,
                                "cutoff": {"value": 0.5, "mod": [{"src": "auto.cut", "amount": 0.5}]},
                                "res": 0.38, "sync": 0.42,
                            },
                        }],
                        "amp": "3ms 0 0.94 220ms",
                    },
                    "fx": ["console kind=api drive=0.54 low=0.62 high=0.44 crosstalk=0.18 mix=0.85"],
                },
                "auto": {"cut": {"points": pts_list(moog_cut_pts)}},
                "score": t_minimoog.finish(),
            },
            {
                "name": "mono_odyssey_sync", "gain": "-5.8dB", "pan": 0.20,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "monosynth",
                            "monosynth": {
                                "kind": "odyssey", "glide": 0.30, "spread": 0.62,
                                "cutoff": 0.76, "res": 0.34,
                                "sync": {"value": 0.5, "mod": [{"src": "auto.sy", "amount": 0.5}]},
                            },
                        }],
                        "amp": "8ms 0 0.90 220ms",
                    },
                    "fx": ["console kind=neve drive=0.50 low=0.42 high=0.56 crosstalk=0.24 mix=0.82"],
                },
                "auto": {"sy": {"points": pts_list(ody_sync_pts)}},
                "score": t_odyssey.finish(),
            },
            {
                "name": "mono_taurus_pedal", "gain": "-5.8dB", "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "monosynth",
                            "monosynth": {
                                "kind": "taurus", "glide": 0.32, "spread": 0.42,
                                "cutoff": 0.46, "res": 0.28, "sync": 0.48,
                            },
                        }],
                        "amp": "24ms 0 0.90 520ms",
                    },
                    "fx": ["console kind=pultec drive=0.44 low=0.68 high=0.38 crosstalk=0.22 mix=0.85"],
                },
                "score": t_taurus.finish(),
            },
            {
                "name": "mono_proone_78", "gain": "-2.6dB", "pan": 0.0,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "monosynth",
                            "monosynth": {
                                "kind": "proone", "glide": 0.18, "spread": 0.40,
                                "cutoff": 0.62, "res": 0.38,
                                "sync": {"value": 0.5, "mod": [{"src": "auto.sy", "amount": 0.5}]},
                            },
                        }],
                        "amp": "2ms 0 0.92 180ms",
                    },
                    "fx": ["console kind=emi drive=0.52 low=0.58 high=0.48 crosstalk=0.20 mix=0.84"],
                },
                "auto": {"sy": {"points": pts_list(pro_sync_pts)}},
                "score": t_proone.finish(),
            },
            {
                "name": "mono_vcs3_78", "gain": "-6.2dB", "pan": 0.26,
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "monosynth",
                            "monosynth": {
                                "kind": "vcs3", "glide": 0.28, "spread": 0.72,
                                "cutoff": 0.70, "res": 0.42, "sync": 0.54,
                            },
                        }],
                        "amp": "6ms 0 0.88 200ms",
                    },
                    "fx": ["console kind=emi drive=0.48 low=0.42 high=0.58 crosstalk=0.26 mix=0.82"],
                },
                "score": t_vcs3.finish(),
            },

            # --- 4. 160 BPM & 7/8 DRUM ANCHOR (API 2520 + SSL 4000E console punch!) ---
            {
                "name": "kick_api", "gain": "2.4dB", "pan": 0.0,
                "patch": {
                    "synth": {"layers": [{"type": "drum", "decay": "360ms", "sweep": 1.9}], "amp": "1ms 0 1 320ms"},
                    "fx": ["console kind=api drive=0.56 low=0.64 high=0.40 crosstalk=0.12 mix=0.85"],
                },
                "score": t_kick.finish(),
            },
            {
                "name": "snare_ssl", "gain": "1.0dB", "pan": 0.04,
                "patch": {
                    "synth": {"layers": [{"type": "snare", "snare": {"kind": "snare", "wires": 0.80, "shell": 0.72, "damp": 0.24}}], "amp": "1ms 0 1 200ms"},
                    "fx": ["console kind=ssl drive=0.58 low=0.44 high=0.62 crosstalk=0.16 mix=0.84"],
                },
                "score": t_snare.finish(),
            },
            {
                "name": "hihat_bronze", "gain": "-5.0dB", "pan": -0.24,
                "patch": "cymbal-hihat",
                "score": t_hihat.finish(),
            },
        ],
        "master": {
            "gain": "0.0dB",
            "fx": [
                "gain gain=-4.8dB",
                "filter kind=hp cutoff=58Hz",
                "console kind=pultec drive=0.38 low=0.38 high=0.44 crosstalk=0.22 mix=0.60",
                "filter kind=peak cutoff=680Hz q=0.65 gain=4.8dB",
                "filter kind=peak cutoff=4800Hz q=0.80 gain=-5.4dB",
                "filter kind=lp cutoff=11500Hz q=0.65",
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
