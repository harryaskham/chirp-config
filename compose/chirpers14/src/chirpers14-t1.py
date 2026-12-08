#!/usr/bin/env python3
"""Generate chirpers14-t1 v19 — D-Dorian Atlas Rondo (z104: eguitar, bassamp, vibepedal, pipeorgan)."""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]


class Lane:
    def __init__(self):
        self.t = 0.0
        self.toks = []

    def seek(self, b: float):
        d = round(b - self.t, 6)
        if d < -1e-6:
            raise ValueError(f"backward seek {self.t} -> {b}")
        if d > 1e-6:
            self.toks.append(f"R/{fmt(d)}b")
            self.t = round(self.t + d, 6)

    def add(self, pitch: str, dur: float, vel: float):
        self.toks.append(f"{pitch}/{fmt(dur)}b@{vel:.2f}")
        self.t = round(self.t + dur, 6)

    def text(self, end_beat: float) -> str:
        if end_beat > self.t + 1e-6:
            self.seek(end_beat)
        return " ".join(self.toks)


def fmt(x: float) -> str:
    s = f"{x:.4f}".rstrip("0").rstrip(".")
    return s if s else "0"


def pts_list(pairs):
    return [[f"{fmt(b)}b", round(v, 4)] for b, v in pairs]


def build_song():
    # Six-movement true A - B - C - D - B' - A' Atlas Rondo form (364 beats, ~209 s):
    # S1 (0..64b, 108 bpm 4/4, D Dorian): A — Opening Atlas Rondo (Strat/Uni-Vibe, Tele/Vibratone, Cavaille-Coll, SVT, TR-909)
    # S2 (64..120b, 108 bpm 7/8 = 3.5b/bar x16, A Aeolian): B — Baroque/Jaco Chamber Interlude — NO drums (Silbermann, ES-335/Rotovibe, Jaguar/VB-2, Acoustic 360)
    # S3 (120..184b, 126 bpm 4/4, D Mixolydian): C — Scherzo Drive (Les Paul/Warped Vinyl, Bombarde fanfare, Darkglass + GK800R, TR-909)
    # S4 (184..232b, 76 bpm 3/4, F Lydian): D — Hushed Cathedral Sanctuary — 4x12b ambient chords (Vox Humana, Bourdon, soft ES-335, B-15 Motown pedal, zero drums)
    # S5 (232..288b, 108 bpm 7/8 = 3.5b/bar x16, A Aeolian): B' — Faithful Baroque/Jaco 7/8 Return (NO drums)
    # S6 (288..364b, 108 bpm 4/4, 18 bars + 4b clean decay, D Dorian): A' — Grand Atlas Rondo Finale (Strat/Uni-Vibe, Tele/Vibratone, Les Paul counterline, Cavaille, SVT, TR-909)
    S1, S2, S3, S4, S5, S6, END = 0, 64, 120, 184, 232, 288, 364

    # ------------------------------------------------------------------
    # 1. FIVE VINTAGE ELECTRIC GUITARS (eguitar-*) + ALL 5 VIBEPEDAL FX
    # ------------------------------------------------------------------
    t_strat = Lane()     # eguitar-strat + vibepedal univibe (live rate automation)
    t_lespaul = Lane()   # eguitar-lespaul + vibepedal warped
    t_tele = Lane()      # eguitar-tele + vibepedal vibratone
    t_es335 = Lane()     # eguitar-es335 + vibepedal rotovibe
    t_jaguar = Lane()    # eguitar-jaguar + vibepedal vb2

    # Stratocaster + Uni-Vibe: D-Dorian Atlas main theme in S1 (A) & S6 (A' finale)
    atlas_theme = [
        ("D4", 1.25, 0.86), ("F4", 0.75, 0.78), ("A4", 1.25, 0.88), ("G4", 0.75, 0.82),
        ("F4", 1.5, 0.84), ("E4", 0.75, 0.76), ("D4", 0.75, 0.82), ("C4", 1.0, 0.78),
        ("D4", 0.75, 0.84), ("A4", 1.25, 0.90), ("B4", 1.5, 0.92), ("A4", 0.5, 0.84),
        ("G4", 1.25, 0.86), ("F4", 0.75, 0.80), ("E4", 2.0, 0.82),
    ]
    for rep in range(4):
        t_strat.seek(S1 + rep * 16)
        for p, d, v in atlas_theme:
            t_strat.add(p, d, v)
    for rep in range(4):
        t_strat.seek(S6 + rep * 16)
        for p, d, v in atlas_theme:
            t_strat.add(p, d, min(0.94, v + 0.03))
    t_strat.seek(S6 + 64)
    for p, d, v in [("D4", 1.5, 0.88), ("F4", 0.5, 0.82), ("A4", 2.0, 0.92), ("D4,A4,D5", 3.5, 0.74)]:
        t_strat.add(p, d, v)

    # Les Paul Standard + Warped Vinyl: S3 (C) D-Mixolydian driving lead & S6 finale harmony
    mixo_lead = [
        ("D4", 0.75, 0.88), ("F#4", 1.25, 0.90), ("A4", 1.25, 0.92), ("C5", 0.75, 0.86),
        ("B4", 1.0, 0.88), ("A4", 0.75, 0.84), ("G4", 1.5, 0.86), ("F#4", 0.75, 0.80),
        ("E4", 0.75, 0.84), ("G4", 1.25, 0.86), ("A4", 1.0, 0.90), ("C5", 1.0, 0.92),
        ("D5", 2.0, 0.94), ("C5", 1.25, 0.86), ("A4", 0.75, 0.84),
    ]
    for rep in range(4):
        t_lespaul.seek(S3 + rep * 16)
        for p, d, v in mixo_lead:
            t_lespaul.add(p, d, v)
    for rep in range(4):
        t_lespaul.seek(S6 + rep * 16)
        for p, d, v in [
            ("A4", 2.0, 0.78), ("C5", 2.0, 0.82), ("B4", 2.0, 0.80), ("A4", 2.0, 0.76),
            ("G4", 2.0, 0.78), ("F4", 2.0, 0.76), ("A4", 2.0, 0.80), ("D5", 2.0, 0.84),
        ]:
            t_lespaul.add(p, d, v)

    # Telecaster + Vibratone spinning baffle: crisp syncopated S1 (A), S3 (C) & S6 (A') chops
    d_ch = ["D3,F3,A3,C4", "C3,E3,G3,B3", "G3,B3,D4,F4", "A3,C4,E4,G4"]
    m_ch = ["D3,F#3,A3,C4", "C3,E3,G3,B3", "G3,B3,D4,F#4", "A3,C#4,E4,G4"]
    for bar in range(16):
        b0 = S1 + bar * 4
        ch = d_ch[bar % 4]
        for off, dur, vel in [(0.0, 0.65, 0.74), (0.75, 0.5, 0.64), (1.75, 0.65, 0.70), (2.75, 0.75, 0.72)]:
            t_tele.seek(b0 + off)
            t_tele.add(ch, dur, vel)
    for bar in range(16):
        b0 = S3 + bar * 4
        ch = m_ch[bar % 4]
        for off, dur, vel in [(0.0, 0.5, 0.80), (0.75, 0.5, 0.72), (1.75, 0.65, 0.78), (3.25, 0.5, 0.74)]:
            t_tele.seek(b0 + off)
            t_tele.add(ch, dur, vel)
    for bar in range(17):
        b0 = S6 + bar * 4
        ch = d_ch[bar % 4]
        for off, dur, vel in [(0.0, 0.65, 0.76), (0.75, 0.5, 0.66), (1.75, 0.65, 0.72), (2.75, 0.75, 0.74)]:
            t_tele.seek(b0 + off)
            t_tele.add(ch, dur, vel)

    # ES-335 Semi-Hollow + Rotovibe: S2 (B) 7/8, S4 F-Lydian sanctuary shimmer & S5 (B') 7/8 return
    aeo_ch = ["A3,C4,E4,G4", "F3,A3,C4,E4", "D3,F3,A3,C4", "E3,G3,B3,D4"]
    for bar in range(16):
        t_es335.seek(S2 + bar * 3.5)
        t_es335.add(aeo_ch[bar % 4], 3.3, 0.66)
    flyd_ch = ["F3,A3,C4,E4", "G3,B3,D4,F#4", "A3,C4,E4,G4", "C3,E3,G3,B3"]
    for i in range(4):
        t_es335.seek(S4 + i * 12 + 3.0)
        t_es335.add(flyd_ch[i], 8.0, 0.24)
    for bar in range(16):
        t_es335.seek(S5 + bar * 3.5)
        t_es335.add(aeo_ch[bar % 4], 3.3, 0.68)

    # Jaguar + Boss VB-2: S2 (B) & S5 (B') 7/8 sparkling syncopated high arpeggio
    for start_b in (S2, S5):
        for bar in range(16):
            b0 = start_b + bar * 3.5
            arp = [("A4", 0.5), ("C5", 0.75), ("E5", 0.5), ("G5", 0.5), ("E5", 0.75), ("C5", 0.5)] if bar % 2 == 0 else [
                ("F4", 0.5), ("A4", 0.75), ("C5", 0.5), ("E5", 0.5), ("D5", 0.75), ("A4", 0.5)
            ]
            t_jaguar.seek(b0)
            for p, d in arp:
                t_jaguar.add(p, d, 0.66)

    # ------------------------------------------------------------------
    # 2. ALL 5 PIPEORGAN DIVISIONS INLINE (cavaille, silbermann, bombarde, voxhumana, bourdon)
    # ------------------------------------------------------------------
    t_cavaille = Lane()    # French symphonic grand chorus (live swell automation)
    t_silbermann = Lane()  # Baroque tracker fugue in S2 (B) & S5 (B') 7/8
    t_bombarde = Lane()    # En-Chamade brass reed fanfare in S3 (C)
    t_vox = Lane()         # Hushed F-Lydian Vox Humana sanctuary in S4 (D)
    t_bourdon = Lane()     # Stopped oak flutes in S4 (D) sanctuary

    # Cavaille-Coll Saint-Sulpice: S1 (A) & S6 (A') cathedral harmonic pillars
    for bar in range(16):
        t_cavaille.seek(S1 + bar * 4)
        t_cavaille.add(d_ch[bar % 4], 3.8, 0.66)
    for bar in range(18):
        t_cavaille.seek(S6 + bar * 4)
        t_cavaille.add(d_ch[bar % 4] if bar < 17 else "D3,A3,D4,F#4", 3.6, 0.72 if bar < 17 else 0.54)

    # Silbermann Baroque Principal + Mixtur: nimble 7/8 fugue subject in S2 (B) & S5 (B')
    fugue = [
        ("A4", 0.75, 0.78), ("B4", 0.75, 0.74), ("C5", 1.0, 0.82), ("E5", 1.0, 0.84),
        ("D5", 0.75, 0.80), ("C5", 0.75, 0.76), ("B4", 1.0, 0.78), ("A4", 1.0, 0.76),
        ("F4", 0.75, 0.78), ("G4", 0.75, 0.74), ("A4", 1.0, 0.82), ("C5", 1.0, 0.84),
        ("B4", 0.75, 0.80), ("G#4", 0.75, 0.76), ("A4", 2.0, 0.82),
    ]
    for start_b in (S2, S5):
        for rep in range(4):
            t_silbermann.seek(start_b + rep * 14)
            for p, d, v in fugue:
                t_silbermann.add(p, d, v)

    # Bombarde En-Chamade 16'/8' roaring reeds: S3 (C) fanfare
    for bar in range(0, 16, 2):
        b0 = S3 + bar * 4
        t_bombarde.seek(b0)
        t_bombarde.add(["D3,A3,D4", "C3,G3,C4", "G2,D3,G3", "A2,E3,A3"][(bar // 2) % 4], 3.5, 0.78)
        t_bombarde.seek(b0 + 4.0)
        t_bombarde.add(["F#3,A3,D4", "E3,G3,C4", "B3,D4,G4", "C#4,E4,A4"][(bar // 2) % 4], 3.4, 0.74)

    # Vox Humana + Bourdon: hushed 4x12-beat F-Lydian cathedral sanctuary (zero drums, ultra-smooth!)
    for i in range(4):
        t_vox.seek(S4 + i * 12)
        t_vox.add(flyd_ch[i], 11.4, 0.28)
        t_bourdon.seek(S4 + i * 12)
        t_bourdon.add(["F2,C3", "G2,D3", "A2,E3", "C2,G2"][i], 11.4, 0.30)

    # ------------------------------------------------------------------
    # 3. ALL 5 BASSAMP RIGS (svt, acoustic360, darkglass, gk800, b15) + TR-909 POCKET
    # ------------------------------------------------------------------
    t_svt = Lane()       # S1 (A) & S6 (A') rock chest growl
    t_ac360 = Lane()     # S2 (B) & S5 (B') 7/8 Jaco fretless Variamp bark
    t_dark = Lane()      # S3 (C) split-band sub + CMOS clank
    t_gk = Lane()        # S3 (C) 4x10 slap syncopated accents
    t_b15 = Lane()       # S4 (D) hushed Motown velvet pedal bass
    t_kit = Lane()       # TR-909 syncopated pocket (S1, S3, S6; silent in S2, S4, S5!)

    for bar in range(16):
        b0 = S1 + bar * 4
        r = ["D1", "C2", "G1", "A1"][bar % 4]
        t_svt.seek(b0)
        t_svt.add(r, 1.25, 0.88)
        t_svt.add(r, 0.75, 0.78)
        t_svt.add(r, 1.25, 0.86)
        t_svt.add(r, 0.65, 0.82)
    for bar in range(18):
        b0 = S6 + bar * 4
        r = ["D1", "C2", "G1", "A1"][bar % 4]
        t_svt.seek(b0)
        if bar == 17:
            t_svt.add("D1", 3.5, 0.72)
        else:
            t_svt.add(r, 1.25, 0.90)
            t_svt.add(r, 0.75, 0.80)
            t_svt.add(r, 1.25, 0.88)
            t_svt.add(r, 0.65, 0.84)

    for start_b in (S2, S5):
        for bar in range(16):
            b0 = start_b + bar * 3.5
            r = ["A1", "F1", "D2", "E1"][bar % 4]
            h = ["E2", "C2", "A2", "B1"][bar % 4]
            t_ac360.seek(b0)
            t_ac360.add(r, 1.25, 0.86)
            t_ac360.add(h, 1.25, 0.82)
            t_ac360.add(r, 0.90, 0.80)

    for bar in range(16):
        b0 = S3 + bar * 4
        r = ["D1", "C2", "G1", "A1"][bar % 4]
        t_dark.seek(b0)
        for d, v in [(0.75, 0.90), (0.75, 0.82), (0.75, 0.84), (1.0, 0.88), (0.65, 0.86)]:
            t_dark.add(r, d, v)

    for bar in range(16):
        b0 = S3 + bar * 4
        hi = ["D3", "C3", "B2", "A2"][bar % 4]
        t_gk.seek(b0 + 1.25)
        t_gk.add(hi, 0.40, 0.78)
        t_gk.seek(b0 + 3.25)
        t_gk.add(hi, 0.40, 0.82)

    for i in range(4):
        t_b15.seek(S4 + i * 12)
        t_b15.add(["F1", "G1", "A1", "C2"][i], 11.2, 0.34)

    # TR-909 syncopated pocket with 16th-note pickups & ghost snares (S1, S3, S6; silent in S2, S4, S5!)
    for start_b, n_bars in [(S1, 16), (S3, 16), (S6, 17)]:
        for bar in range(n_bars):
            b0 = start_b + bar * 4
            for off, p, v in [
                (0.0, "C2", 0.96), (0.75, "F#4", 0.56), (1.0, "D3", 0.92), (1.75, "C2", 0.84),
                (2.25, "F#4", 0.54), (2.75, "D3", 0.70), (3.0, "D3", 0.94), (3.75, "A4", 0.62),
            ]:
                t_kit.seek(b0 + off)
                t_kit.add(p, 0.20, v)

    song = {
        "meta": {
            "artist": "chirpers",
            "album": "Demo Tape",
            "title": "D-Dorian Atlas Rondo — Vintage Electric Guitars, Cathedral Pipe Organs, Photocell Vibes & Bass Amp Rigs",
            "track": 1,
            "year": 2026,
            "genre": "demo",
        },
        "about": (
            "chirpers14-t1 v19 on live z104 pin 4b779233: showcases all 20 newly live z104 modes — "
            "10 new libguard-clean additive patches (eguitar-strat/lespaul/tele/es335/jaguar + "
            "bassamp-svt/b15/gk800/acoustic360/darkglass) paired with inline vibepedal x5 "
            "(univibe, warped, vibratone, rotovibe, vb2) and inline pipeorgan x5 "
            "(cavaille, silbermann, bombarde, voxhumana, bourdon) in t1's D-Dorian Atlas Rondo."
        ),
        "event_stable": True,
        "tempo": [
            {"at": f"{S1}b", "bpm": 108, "meter": "4/4"},
            {"at": f"{S2}b", "bpm": 108, "meter": "7/8"},
            {"at": f"{S3}b", "bpm": 126, "meter": "4/4"},
            {"at": f"{S4}b", "bpm": 76, "meter": "3/4"},
            {"at": f"{S5}b", "bpm": 108, "meter": "7/8"},
            {"at": f"{S6}b", "bpm": 108, "meter": "4/4"},
        ],
        "tracks": [
            {
                "name": "eguitar-strat-univibe",
                "patch": {"extends": "eguitar-strat"},
                "gain": "-4.6dB",
                "pan": -0.24,
                "auto": {
                    "rate": {
                        "points": pts_list([
                            (0, 0.34), (64, 0.66), (232, 0.42), (304, 0.78), (360, 0.40),
                        ])
                    }
                },
                "fx": [
                    {
                        "type": "vibepedal",
                        "kind": "univibe",
                        "rate": {"value": 0.45, "mod": [{"src": "auto.rate", "amount": 0.45}]},
                        "depth": 0.74,
                        "tone": 0.68,
                        "throb": 0.72,
                        "spread": 0.76,
                        "mix": 0.72,
                    }
                ],
                "score": t_strat.text(END),
            },
            {
                "name": "eguitar-lespaul-warped",
                "patch": {"extends": "eguitar-lespaul"},
                "gain": "-5.2dB",
                "pan": 0.28,
                "fx": ["vibepedal kind=warped rate=0.38 depth=0.66 tone=0.64 throb=0.70 spread=0.74 mix=0.62"],
                "score": t_lespaul.text(END),
            },
            {
                "name": "eguitar-tele-vibratone",
                "patch": {"extends": "eguitar-tele"},
                "gain": "-6.2dB",
                "pan": 0.42,
                "fx": ["vibepedal kind=vibratone rate=0.62 depth=0.70 tone=0.72 throb=0.68 spread=0.76 mix=0.66"],
                "score": t_tele.text(END),
            },
            {
                "name": "eguitar-es335-rotovibe",
                "patch": {"extends": "eguitar-es335"},
                "gain": "-5.6dB",
                "pan": -0.40,
                "fx": ["vibepedal kind=rotovibe rate=0.44 depth=0.68 tone=0.66 throb=0.64 spread=0.74 mix=0.68"],
                "score": t_es335.text(END),
            },
            {
                "name": "eguitar-jaguar-vb2",
                "patch": {"extends": "eguitar-jaguar"},
                "gain": "-6.8dB",
                "pan": 0.48,
                "fx": ["vibepedal kind=vb2 rate=0.56 depth=0.62 tone=0.78 throb=0.58 spread=0.78 mix=0.64"],
                "score": t_jaguar.text(END),
            },
            {
                "name": "pipeorgan-cavaille-atlas",
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "pipeorgan",
                            "pipeorgan": {
                                "kind": "cavaille",
                                "chiff": 0.34,
                                "nave": 0.48,
                                "spread": 0.78,
                                "swell": {"value": 0.56, "mod": [{"src": "auto.swell", "amount": 0.40}]},
                                "mixture": 0.62,
                                "tremulant": 0.14,
                            },
                        }],
                        "amp": "a=18ms d=180ms s=0.92 r=260ms",
                    }
                },
                "gain": "-7.4dB",
                "pan": 0.0,
                "auto": {
                    "swell": {
                        "points": pts_list([
                            (0, 0.20), (60, 0.85), (232, 0.40), (300, 0.95), (356, 0.65),
                        ])
                    }
                },
                "score": t_cavaille.text(END),
            },
            {
                "name": "pipeorgan-silbermann-fugue",
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "pipeorgan",
                            "pipeorgan": {
                                "kind": "silbermann",
                                "chiff": 0.52,
                                "nave": 0.40,
                                "spread": 0.72,
                                "swell": 0.76,
                                "mixture": 0.72,
                                "tremulant": 0.08,
                            },
                        }],
                        "amp": "a=10ms d=120ms s=0.90 r=180ms",
                    }
                },
                "gain": "-6.2dB",
                "pan": -0.22,
                "score": t_silbermann.text(END),
            },
            {
                "name": "pipeorgan-bombarde-fanfare",
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "pipeorgan",
                            "pipeorgan": {
                                "kind": "bombarde",
                                "chiff": 0.44,
                                "nave": 0.50,
                                "spread": 0.80,
                                "swell": 0.84,
                                "mixture": 0.78,
                                "tremulant": 0.10,
                            },
                        }],
                        "amp": "a=14ms d=160ms s=0.92 r=240ms",
                    }
                },
                "gain": "-7.8dB",
                "pan": 0.18,
                "score": t_bombarde.text(END),
            },
            {
                "name": "pipeorgan-voxhumana-sanctuary",
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "pipeorgan",
                            "pipeorgan": {
                                "kind": "voxhumana",
                                "chiff": 0.24,
                                "nave": 0.58,
                                "spread": 0.76,
                                "swell": 0.46,
                                "mixture": 0.28,
                                "tremulant": 0.0,
                            },
                        }],
                        "amp": "a=90ms d=260ms s=0.88 r=420ms",
                    }
                },
                "gain": "-6.4dB",
                "pan": -0.18,
                "score": t_vox.text(END),
            },
            {
                "name": "pipeorgan-bourdon-flutes",
                "patch": {
                    "synth": {
                        "layers": [{
                            "type": "pipeorgan",
                            "pipeorgan": {
                                "kind": "bourdon",
                                "chiff": 0.30,
                                "nave": 0.52,
                                "spread": 0.70,
                                "swell": 0.50,
                                "mixture": 0.22,
                                "tremulant": 0.0,
                            },
                        }],
                        "amp": "a=80ms d=240ms s=0.90 r=380ms",
                    }
                },
                "gain": "-6.8dB",
                "pan": 0.20,
                "score": t_bourdon.text(END),
            },
            {
                "name": "bassamp-svt-atlas",
                "patch": {"extends": "bassamp-svt"},
                "gain": "-4.6dB",
                "pan": 0.0,
                "score": t_svt.text(END),
            },
            {
                "name": "bassamp-acoustic360-jaco",
                "patch": {"extends": "bassamp-acoustic360"},
                "gain": "-4.4dB",
                "pan": 0.08,
                "score": t_ac360.text(END),
            },
            {
                "name": "bassamp-darkglass-scherzo",
                "patch": {"extends": "bassamp-darkglass"},
                "gain": "-4.8dB",
                "pan": 0.0,
                "score": t_dark.text(END),
            },
            {
                "name": "bassamp-gk800-slap",
                "patch": {"extends": "bassamp-gk800"},
                "gain": "-6.4dB",
                "pan": -0.16,
                "score": t_gk.text(END),
            },
            {
                "name": "bassamp-b15-sanctuary",
                "patch": {"extends": "bassamp-b15"},
                "gain": "-5.4dB",
                "pan": 0.0,
                "score": t_b15.text(END),
            },
            {
                "name": "drumbox-tr909-atlas",
                "patch": {"extends": "drumbox-tr909"},
                "gain": "-4.8dB",
                "pan": 0.0,
                "score": t_kit.text(END),
            },
        ],
        "master": {
            "gain": "0.0dB",
            "fx": [
                "gain gain=-0.4dB",
                "filter kind=hp cutoff=30Hz",
                "filter kind=lowshelf cutoff=180Hz gain=2.6dB",
                "filter kind=peak cutoff=850Hz q=0.6 gain=-2.2dB",
                "filter kind=highshelf cutoff=5400Hz gain=-1.8dB",
                "limiter ceiling=-1.2dB",
            ],
        },
    }
    return song


def main():
    out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "songs/chirpers14-t1.yaml"
    song = build_song()
    text = json.dumps(song, indent=2) + "\n"
    out.write_text(text)
    print(f"Wrote {out} ({len(text)} bytes, 364 beats, {len(song['tracks'])} tracks)")


if __name__ == "__main__":
    main()
