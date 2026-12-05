#!/usr/bin/env python3
"""Generator for chirpers14-t2: 'Bridge, Breath & Bronze' (chirper-one, Demo Tape Track 2).

Showcases the newly landed physical synthesis engines from chirp-q72-stack9:
- `type: jawari` (Hindustani sitar with meend scoops + jawari bloom, West African calabash kora,
  Japanese Tsugaru shamisen with sawari buzz)
- `type: aero` (Kyoto Honkyoku shakuhachi with live meri/kari bends, Kan overblow & muraiki gusts,
  Middle Eastern Sufi ney, Yolngu circular-breathing yidaki with vocal-tract formant sweeps)
- `type: chime` (D-Kurd steel handpan with Helmholtz Gu cavity, Balinese bronze gamelan with
  6.8 Hz ombak beating, bowed bronze waterphone with continuous water-slosh pitch warble,
  Himalayan singing bowl, Zimbabwean Shona mbira with bottle-cap buzz sizzle)
- `type: diffuser` (Maurice Martenot's 12-string Diffuseur Palme spruce lyre, suspended bronze
  tam-tam Diffuseur Metallique, and carved tumba gourd diffuser)
- Plus `type: tabla` (bayan heel-bend ge + dayan na/tin/te + djembe slap) as live acoustic
  percussion bedrock alongside the plucked, breath, and bronze soloists.

Form (exact beat arithmetic):
  S1 Curved Bridge          :   0.. 64b (16 bars of 4/4 @  86 bpm, 44.7 s) — D Dorian / Bhairav
  S2 Bamboo & Bachi         :  64..120b (14 bars of 4/4 @  72 bpm, 46.7 s) — D Hirajoshi / Yo
  S3 Mbira & Ombak Courtyard: 120..204b (28 bars of 3/4 @ 132 bpm, 38.2 s) — D Dorian / G Mixolydian
  S4 Waterphone & Palme     : 204..260b (14 bars of 4/4 @  78 bpm, 43.1 s) — D Minor / Lydian
  S5 Bronze & Strings Summit: 260..348b (22 bars of 4/4 @ 114 bpm, 46.3 s) — D Dorian finale
Total: 348 beats = 219.0 s (+ 4.5 s tail = 223.5 s).
"""

import json
import math
from pathlib import Path

ROOT = Path.home() / ".config" / "chirp"
OUT = ROOT / "songs" / "chirpers14-t2.yaml"

S1_START, S1_BEATS = 0, 64      # 16 bars x 4b @ 86 bpm
S2_START, S2_BEATS = 64, 56     # 14 bars x 4b @ 72 bpm
S3_START, S3_BEATS = 120, 84    # 28 bars x 3b @ 132 bpm (3/4)
S4_START, S4_BEATS = 204, 56    # 14 bars x 4b @ 78 bpm
S5_START, S5_BEATS = 260, 88    # 22 bars x 4b @ 114 bpm
TOTAL_BEATS = S5_START + S5_BEATS


def fmt_b(b: float) -> str:
    if abs(b - round(b)) < 1e-6:
        return f"{int(round(b))}b"
    return f"{b:.3f}".rstrip("0").rstrip(".") + "b"


def wave_points(
    start_b: float,
    end_b: float,
    period_b: float,
    lo: float,
    hi: float,
    phase: float = 0.0,
    step_b: float = 1.0,
) -> list[list]:
    pts = []
    b = start_b
    while b <= end_b + 1e-6:
        t = (b - start_b) / period_b
        val = lo + (hi - lo) * (0.5 - 0.5 * math.cos(2.0 * math.pi * t + phase))
        pts.append([fmt_b(min(b, end_b)), round(val, 3)])
        b += step_b
    return pts


def check_beats(label: str, score: str, expected: float) -> str:
    """Verify a simple whitespace-separated token score sums to exact expected beats."""
    total = 0.0
    for tok in score.split():
        body = tok.split("@")[0].split("^")[0]
        if "/" in body:
            dur_s = body.split("/")[1]
            assert dur_s.endswith("b"), f"{label}: non-beat dur {tok}"
            total += float(dur_s[:-1])
        else:
            total += 1.0
    assert abs(total - expected) < 1e-4, f"{label}: got {total}b, expected {expected}b"
    return score


def build_song() -> dict:
    # ------------------------------------------------------------------
    # SECTION I: CURVED BRIDGE (0..64b, 86 bpm, 4/4, D Dorian / Bhairav)
    # ------------------------------------------------------------------
    # 1) Yolngu Yidaki circular-breathing D2 drone with live vocal-tract formant sweeps
    #    and subtle conical-bore toot accents at bar ends.
    yidaki_s1 = check_beats("s1_yidaki", " ".join(["D2/8b@0.82"] * 8), 64.0)
    yidaki_formant_auto = wave_points(0, 64, period_b=6.0, lo=0.10, hi=0.92, step_b=0.5)
    yidaki_toot_auto = []
    for bar in range(16):
        b0 = bar * 4.0
        if bar in (7, 15):
            yidaki_toot_auto.extend([
                [fmt_b(b0), 0.0],
                [fmt_b(b0 + 2.5), 0.0],
                [fmt_b(b0 + 3.0), 0.82],
                [fmt_b(b0 + 3.6), 0.82],
                [fmt_b(b0 + 4.0), 0.0],
            ])
        else:
            yidaki_toot_auto.append([fmt_b(b0), 0.0])
    yidaki_toot_auto.append(["64b", 0.0])

    # 2) Hindustani Sitar solo quoting and transforming chirpers14-t1's M1a motif
    #    (D4-F4-G4-A4-C5-A4-G4-F4) with curved-bridge jawari bloom & meend glides (enters bar 3 = 8b).
    sitar_s1 = check_beats(
        "s1_sitar",
        " ".join([
            # Bars 3..6 (16b): slow meend alap quoting M1a
            "D4/2b@0.86 F4/1.5b@0.82 G4/0.5b@0.75 A4/3b@0.92 G4/1b@0.78 "
            "F4/1b@0.80 G4/1b@0.84 A4/1b@0.88 C5/1b@0.95 A4/2b@0.86 G4/1b@0.76 F4/1b@0.78",
            # Bars 7..10 (16b): ascending jor with parabolic jawari shimmer
            "D4/1b@0.88 E4/0.5b@0.76 F4/0.5b@0.82 G4/1b@0.86 A4/1b@0.90 "
            "C5/1.5b@0.94 D5/0.5b@0.96 E5/2b@0.98 D5/1b@0.88 C5/1b@0.84 "
            "A4/1.5b@0.86 G4/0.5b@0.78 F4/1b@0.80 E4/1b@0.74 D4/2b@0.90",
            # Bars 11..14 (16b): animated gat syncopations over tabla pocket
            "D4/0.5b@0.90 F4/0.5b@0.82 G4/0.5b@0.86 A4/0.5b@0.92 C5/1b@0.95 A4/0.5b@0.84 G4/0.5b@0.80 "
            "F4/0.5b@0.84 A4/0.5b@0.88 D5/1b@0.96 C5/0.5b@0.86 A4/0.5b@0.82 G4/1b@0.84 "
            "F4/0.5b@0.80 G4/0.5b@0.84 A4/0.5b@0.88 G4/0.5b@0.82 F4/1b@0.80 E4/1b@0.76 "
            "F4/0.5b@0.82 G4/0.5b@0.86 A4/1b@0.92 D4/2b@0.90",
            # Bars 15..16 (8b): cadential tihai landing on resonant D4
            "A4/0.5b@0.90 G4/0.5b@0.82 F4/0.5b@0.84 D4/0.5b@0.88 "
            "A4/0.5b@0.92 G4/0.5b@0.84 F4/0.5b@0.86 D4/0.5b@0.90 D4/4b@0.94",
        ]),
        56.0,
    )
    sitar_s1_jawari = wave_points(0, 56, period_b=8.0, lo=0.58, hi=0.96, phase=0.3, step_b=1.0)

    # 3) Tabla Tintal groove (enters bar 5 = 16b, 12 bars = 48b):
    #    Bayan bass `ge` with continuous live wrist-heel pitch bends + Dayan bright `na`/`te`.
    bayan_bar = "D2/1b@0.90 R/0.5b D2/0.5b@0.74 D2/1b@0.86 R/1b"
    bayan_bar2 = "D2/0.5b@0.88 D2/0.5b@0.70 R/0.5b D2/0.5b@0.82 D2/1b@0.90 R/0.5b D2/0.5b@0.78"
    bayan_s1 = check_beats("s1_bayan", " ".join([bayan_bar, bayan_bar2] * 6), 48.0)
    bayan_s1_heel = wave_points(0, 48, period_b=2.0, lo=0.05, hi=0.88, phase=0.5, step_b=0.5)

    dayan_bar = "D4/0.5b@0.84 R/0.5b D4/0.5b@0.68 D4/0.5b@0.78 R/0.5b D4/0.5b@0.86 D4/0.5b@0.66 D4/0.5b@0.82"
    dayan_s1 = check_beats("s1_dayan", " ".join([dayan_bar] * 12), 48.0)

    # ------------------------------------------------------------------
    # SECTION II: BAMBOO & BACHI (64..120b, 72 bpm, 4/4, D Hirajoshi)
    # ------------------------------------------------------------------
    # 1) Himalayan singing bowl sustaining a beating bronze D3/A3 halo underneath (56b).
    bowl_s2 = check_beats(
        "s2_bowl",
        "D3/8b@0.78 A3/8b@0.72 D3/8b@0.80 G3/8b@0.74 D3/8b@0.82 A3/8b@0.74 D3/8b@0.78",
        56.0,
    )

    # 2) Kyoto Honkyoku Shakuhachi solo (56b) with live continuous `meri` chin-down dips,
    #    expressive `breath` swells, and an authentic `overblow` Kan octave bloom in bars 7..10.
    shaku_s2 = check_beats(
        "s2_shaku",
        " ".join([
            # Bars 1..4 (16b): meditative Otsu opening (D-Eb-G-A-Bb Hirajoshi)
            "R/2b D4/3b@0.80 G4/1.5b@0.86 A4/1.5b@0.90 "
            "Bb4/2.5b@0.84 A4/1.5b@0.80 G4/2b@0.78 D4/2b@0.74",
            # Bars 5..8 (16b): deep meri bend and rising breath swell into Kan overblow
            "R/1b G4/2b@0.84 A4/1b@0.88 Bb4/2b@0.92 D5/2b@0.96 "
            "C5/1.5b@0.88 A4/1.5b@0.84 G4/2b@0.82 Eb4/1.5b@0.78 D4/1.5b@0.76",
            # Bars 9..12 (16b): Kan high cry descending back to warm Otsu bamboo
            "A4/2.5b@0.96 G4/1.5b@0.90 D5/3b@0.98 A4/1b@0.86 "
            "G4/2b@0.84 Eb4/2b@0.80 D4/4b@0.82",
            # Bars 13..14 (8b): soft breath fade
            "G4/2b@0.76 Eb4/2b@0.72 D4/4b@0.70",
        ]),
        56.0,
    )
    shaku_s2_breath = wave_points(0, 56, period_b=4.0, lo=0.42, hi=0.95, phase=0.2, step_b=0.5)
    shaku_s2_meri = [
        ["0b", 0.0], ["4b", -0.58], ["6b", 0.12], ["10b", -0.68], ["14b", 0.0],
        ["20b", -0.78], ["23b", 0.25], ["28b", -0.45], ["32b", 0.18],
        ["38b", -0.72], ["42b", 0.0], ["48b", -0.62], ["52b", -0.35], ["56b", 0.0],
    ]
    shaku_s2_overblow = [
        ["0b", 0.0], ["21b", 0.0], ["22b", 0.85], ["25b", 0.85], ["26.5b", 0.0],
        ["31.5b", 0.0], ["32.5b", 0.90], ["38b", 0.90], ["39.5b", 0.0], ["56b", 0.0],
    ]

    # 3) Tsugaru Shamisen percussive sawari bachi punctuation (enters bar 3 = 8b into S2, 48b).
    sham_bar1 = "D3/0.5b@0.94 R/0.5b A3/0.5b@0.82 D4/0.5b@0.88 R/1b G3/0.5b@0.80 D3/0.5b@0.92"
    sham_bar2 = "R/0.5b D3/0.5b@0.88 Eb3/0.5b@0.84 D3/0.5b@0.90 A3/0.5b@0.86 R/1b D4/0.5b@0.84"
    sham_rest = "D3/1b@0.86 R/1b A3/1b@0.80 R/1b"
    sham_s2 = check_beats(
        "s2_shamisen",
        " ".join([sham_rest, sham_bar1, sham_bar2, sham_bar1] * 3),
        48.0,
    )

    # ------------------------------------------------------------------
    # SECTION III: MBIRA & OMBAK COURTYARD (120..204b, 132 bpm, 3/4, 84b)
    # ------------------------------------------------------------------
    # 28 bars of 3/4 = 84b.
    # 1) Shona Mbira Kushaura (left) + Kutsinhira (right) interlocking iron tines with buzz.
    mb_a1 = "D4/0.5b@0.90 A4/0.5b@0.76 F4/0.5b@0.84 C5/0.5b@0.80 G4/0.5b@0.86 A4/0.5b@0.78"
    mb_a2 = "D4/0.5b@0.90 G4/0.5b@0.78 E4/0.5b@0.84 B4/0.5b@0.80 G4/0.5b@0.86 D5/0.5b@0.82"
    mb_a3 = "C4/0.5b@0.88 G4/0.5b@0.76 E4/0.5b@0.84 A4/0.5b@0.82 G4/0.5b@0.84 C5/0.5b@0.80"
    mb_a4 = "A3/0.5b@0.90 E4/0.5b@0.78 G4/0.5b@0.84 C5/0.5b@0.82 A4/0.5b@0.86 E4/0.5b@0.76"
    mbira_kush = check_beats("s3_mbira_l", " ".join([mb_a1, mb_a2, mb_a3, mb_a4] * 7), 84.0)

    mb_b1 = "R/0.25b F4/0.5b@0.80 D5/0.5b@0.86 A4/0.5b@0.76 C5/0.5b@0.82 G4/0.5b@0.80 D4/0.25b@0.74"
    mb_b2 = "R/0.25b G4/0.5b@0.82 B4/0.5b@0.86 D5/0.5b@0.78 A4/0.5b@0.82 E4/0.5b@0.76 G4/0.25b@0.74"
    mbira_kuts = check_beats("s3_mbira_r", " ".join([mb_b1, mb_b2] * 14), 84.0)
    mbira_buzz_auto = wave_points(0, 84, period_b=12.0, lo=0.35, hi=0.92, step_b=1.5)

    # 2) West African Calabash Kora flowing arpeggio cascades (enters bar 5 = 12b into S3, 72b).
    kora_1 = "D3/0.5b@0.88 A3/0.5b@0.76 F4/0.5b@0.84 A4/0.5b@0.88 C5/0.5b@0.82 A4/0.5b@0.78"
    kora_2 = "G3/0.5b@0.88 D4/0.5b@0.78 G4/0.5b@0.86 B4/0.5b@0.88 D5/0.5b@0.84 B4/0.5b@0.76"
    kora_3 = "C3/0.5b@0.88 G3/0.5b@0.78 E4/0.5b@0.84 G4/0.5b@0.86 C5/0.5b@0.82 G4/0.5b@0.78"
    kora_4 = "A2/0.5b@0.90 E3/0.5b@0.78 A3/0.5b@0.84 E4/0.5b@0.86 G4/0.5b@0.82 E4/0.5b@0.76"
    kora_s3 = check_beats("s3_kora", " ".join([kora_1, kora_2, kora_3, kora_4] * 6), 72.0)

    # 3) Balinese Gamelan bronze metallophone with live 6.8 Hz ombak shimmer (enters bar 9 = 24b, 60b).
    gam_phrase = (
        "D4/1.5b@0.92 A4/1.5b@0.86 G4/1.5b@0.88 F4/1.5b@0.84 "
        "C5/1.5b@0.94 A4/1.5b@0.88 G4/1.5b@0.84 D4/1.5b@0.90"
    )  # 12b
    gamelan_s3 = check_beats("s3_gamelan", " ".join([gam_phrase] * 5), 60.0)

    # 4) Djembe slap + Bayan bounce pocket (enters bar 5 = 12b, 72b).
    djembe_bar = "D3/1b@0.88 R/0.5b D4/0.5b@0.82 R/0.5b D4/0.5b@0.78"
    djembe_s3 = check_beats("s3_djembe", " ".join([djembe_bar] * 24), 72.0)

    # ------------------------------------------------------------------
    # SECTION IV: WATERPHONE & DIFFUSEUR PALME (204..260b, 78 bpm, 4/4, 56b)
    # ------------------------------------------------------------------
    # 1) Bowed bronze Waterphone with continuous water-tilt `slosh` sweeps (-1.8..+1.8 st)
    #    projected through our `diffuser: metallique` suspended bronze tam-tam gong speaker.
    wp_s4 = check_beats(
        "s4_waterphone",
        "D3/8b@0.80 A3/8b@0.84 F3/8b@0.82 C4/8b@0.86 G3/8b@0.80 A3/8b@0.84 D3/8b@0.78",
        56.0,
    )
    wp_s4_slosh = wave_points(0, 56, period_b=7.0, lo=-1.75, hi=1.75, phase=0.2, step_b=0.5)

    # 2) Sufi Reed Ney singing through Maurice Martenot's 12-string `diffuser: palme` spruce lyre.
    ney_s4 = check_beats(
        "s4_ney",
        " ".join([
            "R/4b D4/2b@0.80 F4/1b@0.84 G4/1b@0.86 A4/3b@0.92 G4/1b@0.82 F4/2b@0.80 E4/2b@0.76",
            "D4/1.5b@0.82 F4/0.5b@0.80 A4/2b@0.90 C5/2b@0.94 B4/1.5b@0.86 A4/0.5b@0.82 "
            "G4/2b@0.84 F4/2b@0.80 E4/2b@0.78 D4/2b@0.82",
            "R/2b A4/2b@0.88 C5/2b@0.94 D5/3b@0.96 C5/1b@0.86 A4/2b@0.84 G4/2b@0.80 F4/2b@0.76",
            "E4/2b@0.78 F4/1b@0.80 D4/5b@0.82",
        ]),
        56.0,
    )
    ney_s4_breath = wave_points(0, 56, period_b=4.0, lo=0.45, hi=0.94, phase=0.5, step_b=0.5)

    # 3) Ondes Martenot voice through `diffuser: palme` answering in long sustained upper chords/notes.
    ondes_s4 = check_beats(
        "s4_ondes",
        " ".join([
            "R/16b",
            "A4/4b@0.78 C5/4b@0.82 G4/4b@0.76 A4/4b@0.80",
            "D5/4b@0.86 C5/4b@0.82 A4/4b@0.78 F4/4b@0.76",
            "A4/4b@0.80 D5/4b@0.78",
        ]),
        56.0,
    )

    # ------------------------------------------------------------------
    # SECTION V: BRONZE & STRINGS SUMMIT (260..348b, 114 bpm, 4/4, 88b)
    # ------------------------------------------------------------------
    # 22 bars = 88b:
    #   Bars  1.. 4 (16b): Handpan D-Kurd groove + Tabla bayan/dayan lock in
    #   Bars  5.. 6 ( 8b): Sitar solo trade-off
    #   Bars  7.. 8 ( 8b): Shakuhachi Kan solo trade-off
    #   Bars  9..10 ( 8b): Kora + Mbira solo trade-off
    #   Bars 11..12 ( 8b): Gamelan ombak solo trade-off
    #   Bars 13..18 (24b): Full Bronze & Strings Summit quoting M1a (D4-F4-G4-A4-C5-A4-G4-F4)
    #   Bars 19..22 (16b): Spacious Palme + Singing Bowl + Handpan cadence
    hp_bar1 = "D3/0.75b@0.92 A3/0.75b@0.82 C4/0.5b@0.78 D4/0.5b@0.86 F4/0.5b@0.84 A4/0.5b@0.88 G4/0.5b@0.80"
    hp_bar2 = "D3/0.75b@0.90 G3/0.75b@0.82 Bb3/0.5b@0.78 D4/0.5b@0.86 E4/0.5b@0.82 G4/0.5b@0.86 F4/0.5b@0.80"
    hp_coda = "D3/2b@0.88 A3/2b@0.82 D4/2b@0.84 A4/2b@0.80 D3,A3,D4/8b@0.86"  # 16b
    handpan_s5 = check_beats("s5_handpan", " ".join([hp_bar1, hp_bar2] * 9 + [hp_coda]), 88.0)

    bayan_s5 = check_beats("s5_bayan", " ".join([bayan_bar, bayan_bar2] * 9 + ["D2/4b@0.86 R/12b"]), 88.0)
    bayan_s5_heel = wave_points(0, 88, period_b=2.0, lo=0.05, hi=0.86, phase=0.2, step_b=0.5)
    dayan_s5 = check_beats("s5_dayan", " ".join([dayan_bar] * 18 + ["D4/2b@0.80 R/14b"]), 88.0)

    sitar_s5 = check_beats(
        "s5_sitar",
        " ".join([
            "R/16b",
            # Bars 5..6 (8b): sitar solo
            "D4/0.5b@0.92 F4/0.5b@0.86 G4/0.5b@0.88 A4/0.5b@0.94 C5/1b@0.96 D5/1b@0.98 "
            "C5/0.5b@0.90 A4/0.5b@0.86 G4/1b@0.88 F4/1b@0.84 D4/1b@0.90",
            "R/24b",
            # Bars 13..18 (24b): full summit quoting M1a
            "D4/1b@0.92 F4/1b@0.88 G4/1b@0.90 A4/1b@0.94 C5/2b@0.96 A4/1b@0.88 G4/1b@0.86 "
            "F4/1b@0.88 G4/1b@0.90 A4/1b@0.94 D5/2b@0.98 C5/1b@0.90 A4/1b@0.88 G4/1b@0.86 "
            "F4/0.5b@0.88 G4/0.5b@0.90 A4/1b@0.94 G4/1b@0.88 F4/1b@0.86 E4/1b@0.84 D4/3b@0.94",
            "R/16b",
        ]),
        88.0,
    )

    shaku_s5 = check_beats(
        "s5_shaku",
        " ".join([
            "R/24b",
            # Bars 7..8 (8b): shakuhachi Kan solo
            "A4/1.5b@0.94 C5/0.5b@0.92 D5/2b@0.98 C5/1b@0.90 A4/1b@0.86 G4/1b@0.84 F4/1b@0.82",
            "R/16b",
            # Bars 13..18 (24b): soaring counter-melody in the summit
            "R/4b A4/2b@0.90 C5/2b@0.94 D5/4b@0.96 "
            "C5/2b@0.90 A4/2b@0.88 G4/2b@0.86 F4/2b@0.84 A4/4b@0.92",
            # Bars 19..22 (16b): final warm Otsu breath
            "G4/2b@0.78 F4/2b@0.76 D4/6b@0.78 R/6b",
        ]),
        88.0,
    )
    shaku_s5_overblow = [
        ["0b", 0.0], ["24b", 0.85], ["32b", 0.85], ["33b", 0.0],
        ["52b", 0.0], ["54b", 0.85], ["64b", 0.85], ["66b", 0.0], ["88b", 0.0],
    ]

    kora_s5_bar = "D3/0.5b@0.88 A3/0.5b@0.78 F4/0.5b@0.84 A4/0.5b@0.86 C5/0.5b@0.84 A4/0.5b@0.80 G4/0.5b@0.82 F4/0.5b@0.78"
    kora_s5 = check_beats(
        "s5_kora",
        " ".join([
            "R/32b",
            # Bars 9..10 (8b): kora solo
            kora_s5_bar, kora_s5_bar,
            "R/8b",
            # Bars 13..18 (24b): kora ripple under summit
            " ".join([kora_s5_bar] * 6),
            "D3/2b@0.82 A3/2b@0.76 D4/4b@0.80 R/8b",
        ]),
        88.0,
    )

    gam_s5 = check_beats(
        "s5_gamelan",
        " ".join([
            "R/40b",
            # Bars 11..12 (8b): gamelan ombak solo
            "D4/1b@0.92 A4/1b@0.88 G4/1b@0.90 C5/1b@0.94 A4/1b@0.88 G4/1b@0.86 F4/1b@0.84 D4/1b@0.90",
            # Bars 13..18 (24b): shimmering bronze chords
            "D4,A4/4b@0.86 F4,C5/4b@0.88 G4,D5/4b@0.90 A4,E5/4b@0.92 G4,C5/4b@0.88 F4,A4/4b@0.86",
            # Bars 19..22 (16b): closing bronze ring
            "D4,A4/8b@0.84 D4/8b@0.78",
        ]),
        88.0,
    )

    mbira_s5_bar = "D4/0.5b@0.86 A4/0.5b@0.78 F4/0.5b@0.82 C5/0.5b@0.80 G4/0.5b@0.84 A4/0.5b@0.78 F4/0.5b@0.82 E4/0.5b@0.76"
    mbira_s5 = check_beats(
        "s5_mbira",
        " ".join([
            "R/32b",
            mbira_s5_bar, mbira_s5_bar,
            "R/8b",
            " ".join([mbira_s5_bar] * 6),
            "R/16b",
        ]),
        88.0,
    )

    bowl_s5 = check_beats("s5_bowl", "R/72b D3/16b@0.82", 88.0)

    # ------------------------------------------------------------------
    # TRACK LIST
    # ------------------------------------------------------------------
    tracks = [
        # --- Section I: Curved Bridge ---
        {
            "name": "s1_yidaki",
            "at": fmt_b(S1_START),
            "pan": 0.0,
            "patch": {
                "extends": "aero-yidaki",
                "synth": {
                    "layers": [{
                        "type": "aero",
                        "aero": {
                            "kind": "yidaki",
                            "breath": 0.86,
                            "formant": {"value": 0.10, "mod": [{"src": "auto.f", "amount": 0.85}]},
                            "overblow": {"value": 0.0, "mod": [{"src": "auto.o", "amount": 1.0}]},
                            "throat": 0.84,
                            "chiff": 0.20,
                            "muraiki": 0.15,
                            "vibrato": 0.10,
                        },
                    }],
                    "amp": {"a": "45ms", "d": "120ms", "s": 0.96, "r": "240ms"},
                },
                "gain": "-7.5dB",
            },
            "auto": {
                "f": {"points": yidaki_formant_auto},
                "o": {"points": yidaki_toot_auto},
            },
            "score": yidaki_s1,
        },
        {
            "name": "s1_sitar",
            "at": fmt_b(S1_START + 8),
            "pan": -0.18,
            "patch": {
                "extends": "jawari-sitar",
                "synth": {
                    "layers": [{
                        "type": "jawari",
                        "decay": "2.8s",
                        "bright": 0.50,
                        "jawari": {
                            "jawari": {"value": 0.58, "mod": [{"src": "auto.j", "amount": 0.40}]},
                            "bloom": 0.84,
                            "pluck_pos": 0.14,
                            "plectrum": 0.78,
                            "meend": 1.5,
                            "meend_time": "140ms",
                            "body": "tumba",
                            "body_mix": 0.72,
                        },
                    }],
                    "amp": {"a": "2ms", "d": "180ms", "s": 0.92, "r": "220ms"},
                },
                "gain": "-4.5dB",
            },
            "auto": {"j": {"points": sitar_s1_jawari}},
            "score": sitar_s1,
        },
        {
            "name": "s1_bayan",
            "at": fmt_b(S1_START + 16),
            "pan": 0.26,
            "patch": {
                "synth": {
                    "layers": [{
                        "type": "tabla",
                        "tabla": {
                            "drum": "bayan",
                            "stroke": "ge",
                            "syahi": 0.90,
                            "heel": {"value": 0.0, "mod": [{"src": "auto.h", "amount": 0.90}]},
                            "bend_semi": 7.0,
                            "shell": 0.72,
                            "slap": 0.52,
                            "decay": 1.15,
                        },
                    }],
                    "amp": {"a": "1ms", "d": "140ms", "s": 0.90, "r": "160ms"},
                },
                "fx": ["reverb kind=room decay=1.0s mix=0.12 predelay=6ms"],
                "gain": "-5.5dB",
            },
            "auto": {"h": {"points": bayan_s1_heel}},
            "score": bayan_s1,
        },
        {
            "name": "s1_dayan",
            "at": fmt_b(S1_START + 16),
            "pan": 0.40,
            "patch": {
                "synth": {
                    "layers": [{
                        "type": "tabla",
                        "tabla": {
                            "drum": "dayan",
                            "stroke": "na",
                            "syahi": 0.94,
                            "shell": 0.58,
                            "slap": 0.62,
                            "decay": 0.95,
                        },
                    }],
                    "amp": {"a": "1ms", "d": "100ms", "s": 0.85, "r": "120ms"},
                },
                "fx": ["reverb kind=room decay=0.9s mix=0.10 predelay=6ms"],
                "gain": "-6.0dB",
            },
            "score": dayan_s1,
        },
        # --- Section II: Bamboo & Bachi ---
        {
            "name": "s2_bowl",
            "at": fmt_b(S2_START),
            "pan": -0.30,
            "patch": {"extends": "chime-bowl", "gain": "-4.0dB"},
            "score": bowl_s2,
        },
        {
            "name": "s2_shakuhachi",
            "at": fmt_b(S2_START),
            "pan": 0.05,
            "patch": {
                "extends": "aero-shakuhachi",
                "synth": {
                    "layers": [{
                        "type": "aero",
                        "aero": {
                            "kind": "shakuhachi",
                            "breath": {"value": 0.42, "mod": [{"src": "auto.b", "amount": 0.56}]},
                            "meri": {"value": 0.0, "mod": [{"src": "auto.m", "amount": 1.0}]},
                            "overblow": {"value": 0.0, "mod": [{"src": "auto.o", "amount": 1.0}]},
                            "muraiki": 0.52,
                            "chiff": 0.38,
                            "formant": 0.32,
                            "throat": 0.32,
                            "vibrato": 0.28,
                        },
                    }],
                    "amp": {"a": "32ms", "d": "120ms", "s": 0.92, "r": "240ms"},
                },
                "gain": "-7.2dB",
            },
            "auto": {
                "b": {"points": shaku_s2_breath},
                "m": {"points": shaku_s2_meri},
                "o": {"points": shaku_s2_overblow},
            },
            "score": shaku_s2,
        },
        {
            "name": "s2_shamisen",
            "at": fmt_b(S2_START + 8),
            "pan": 0.36,
            "patch": {"extends": "jawari-shamisen", "gain": "-5.5dB"},
            "score": sham_s2,
        },
        # --- Section III: Mbira & Ombak Courtyard ---
        {
            "name": "s3_mbira_kushaura",
            "at": fmt_b(S3_START),
            "pan": -0.42,
            "patch": {
                "extends": "chime-mbira",
                "synth": {
                    "layers": [{
                        "type": "chime",
                        "decay": "2.1s",
                        "chime": {
                            "kind": "mbira",
                            "strike": 0.30,
                            "cavity": 0.65,
                            "buzz": {"value": 0.35, "mod": [{"src": "auto.z", "amount": 0.58}]},
                        },
                    }],
                    "amp": {"a": "2ms", "d": "120ms", "s": 0.92, "r": "220ms"},
                },
                "gain": "-2.5dB",
            },
            "auto": {"z": {"points": mbira_buzz_auto}},
            "score": mbira_kush,
        },
        {
            "name": "s3_mbira_kutsinhira",
            "at": fmt_b(S3_START),
            "pan": 0.42,
            "patch": {"extends": "chime-mbira", "gain": "-3.5dB"},
            "score": mbira_kuts,
        },
        {
            "name": "s3_kora",
            "at": fmt_b(S3_START + 12),
            "pan": -0.22,
            "patch": {"extends": "jawari-kora", "gain": "-4.5dB"},
            "score": kora_s3,
        },
        {
            "name": "s3_gamelan",
            "at": fmt_b(S3_START + 24),
            "pan": 0.24,
            "patch": {"extends": "chime-gamelan", "gain": "-2.5dB"},
            "score": gamelan_s3,
        },
        {
            "name": "s3_djembe",
            "at": fmt_b(S3_START + 12),
            "pan": 0.08,
            "patch": {
                "synth": {
                    "layers": [{
                        "type": "tabla",
                        "tabla": {
                            "drum": "djembe",
                            "stroke": "slap",
                            "syahi": 0.40,
                            "shell": 0.72,
                            "slap": 0.68,
                            "decay": 0.85,
                        },
                    }],
                    "amp": {"a": "1ms", "d": "90ms", "s": 0.82, "r": "100ms"},
                },
                "fx": ["reverb kind=room decay=1.0s mix=0.12 predelay=6ms"],
                "gain": "-7.0dB",
            },
            "score": djembe_s3,
        },
        # --- Section IV: Waterphone & Diffuseur Palme ---
        {
            "name": "s4_waterphone",
            "at": fmt_b(S4_START),
            "pan": -0.24,
            "patch": {
                "extends": "chime-waterphone",
                "synth": {
                    "layers": [{
                        "type": "chime",
                        "decay": "3.6s",
                        "chime": {
                            "kind": "waterphone",
                            "strike": 0.42,
                            "bow": 0.78,
                            "slosh": {"value": 0.0, "mod": [{"src": "auto.s", "amount": 1.0}]},
                            "cavity": 0.45,
                        },
                    }],
                    "amp": {"a": "40ms", "d": "200ms", "s": 0.95, "r": "480ms"},
                },
                "gain": "-6.0dB",
            },
            "auto": {"s": {"points": wp_s4_slosh}},
            "score": wp_s4,
        },
        {
            "name": "s4_ney",
            "at": fmt_b(S4_START),
            "pan": 0.16,
            "patch": {
                "extends": "aero-ney",
                "synth": {
                    "layers": [{
                        "type": "aero",
                        "aero": {
                            "kind": "ney",
                            "breath": {"value": 0.45, "mod": [{"src": "auto.b", "amount": 0.50}]},
                            "muraiki": 0.28,
                            "chiff": 0.44,
                            "formant": 0.46,
                            "throat": 0.44,
                            "vibrato": 0.30,
                        },
                    }],
                    "amp": {"a": "38ms", "d": "140ms", "s": 0.92, "r": "260ms"},
                },
                "gain": "-7.2dB",
            },
            "auto": {"b": {"points": ney_s4_breath}},
            "score": ney_s4,
        },
        {
            "name": "s4_ondes_palme",
            "at": fmt_b(S4_START),
            "pan": 0.34,
            "patch": {"extends": "diffuser-palme-ondes", "gain": "-8.5dB"},
            "score": ondes_s4,
        },
        # --- Section V: Bronze & Strings Summit ---
        {
            "name": "s5_handpan",
            "at": fmt_b(S5_START),
            "pan": -0.10,
            "patch": {"extends": "chime-handpan", "gain": "-2.0dB"},
            "score": handpan_s5,
        },
        {
            "name": "s5_bayan",
            "at": fmt_b(S5_START),
            "pan": 0.22,
            "patch": {
                "synth": {
                    "layers": [{
                        "type": "tabla",
                        "tabla": {
                            "drum": "bayan",
                            "stroke": "ge",
                            "syahi": 0.90,
                            "heel": {"value": 0.0, "mod": [{"src": "auto.h", "amount": 0.88}]},
                            "bend_semi": 7.0,
                            "shell": 0.72,
                            "slap": 0.52,
                            "decay": 1.1,
                        },
                    }],
                    "amp": {"a": "1ms", "d": "130ms", "s": 0.90, "r": "150ms"},
                },
                "fx": ["reverb kind=room decay=1.0s mix=0.12 predelay=6ms"],
                "gain": "-5.5dB",
            },
            "auto": {"h": {"points": bayan_s5_heel}},
            "score": bayan_s5,
        },
        {
            "name": "s5_dayan",
            "at": fmt_b(S5_START),
            "pan": 0.36,
            "patch": {
                "synth": {
                    "layers": [{
                        "type": "tabla",
                        "tabla": {
                            "drum": "dayan",
                            "stroke": "tin",
                            "syahi": 0.94,
                            "shell": 0.58,
                            "slap": 0.60,
                            "decay": 0.95,
                        },
                    }],
                    "amp": {"a": "1ms", "d": "100ms", "s": 0.85, "r": "120ms"},
                },
                "fx": ["reverb kind=room decay=0.9s mix=0.10 predelay=6ms"],
                "gain": "-6.2dB",
            },
            "score": dayan_s5,
        },
        {
            "name": "s5_sitar",
            "at": fmt_b(S5_START),
            "pan": -0.34,
            "patch": {"extends": "jawari-sitar", "gain": "-5.2dB"},
            "score": sitar_s5,
        },
        {
            "name": "s5_shakuhachi",
            "at": fmt_b(S5_START),
            "pan": 0.14,
            "patch": {
                "extends": "aero-shakuhachi",
                "synth": {
                    "layers": [{
                        "type": "aero",
                        "aero": {
                            "kind": "shakuhachi",
                            "breath": 0.84,
                            "overblow": {"value": 0.0, "mod": [{"src": "auto.o", "amount": 1.0}]},
                            "muraiki": 0.45,
                            "chiff": 0.36,
                            "formant": 0.34,
                            "throat": 0.34,
                            "vibrato": 0.26,
                        },
                    }],
                    "amp": {"a": "28ms", "d": "120ms", "s": 0.92, "r": "240ms"},
                },
                "gain": "-7.8dB",
            },
            "auto": {"o": {"points": shaku_s5_overblow}},
            "score": shaku_s5,
        },
        {
            "name": "s5_kora",
            "at": fmt_b(S5_START),
            "pan": -0.44,
            "patch": {"extends": "jawari-kora", "gain": "-5.2dB"},
            "score": kora_s5,
        },
        {
            "name": "s5_gamelan",
            "at": fmt_b(S5_START),
            "pan": 0.44,
            "patch": {"extends": "chime-gamelan", "gain": "-3.2dB"},
            "score": gam_s5,
        },
        {
            "name": "s5_mbira",
            "at": fmt_b(S5_START),
            "pan": 0.28,
            "patch": {"extends": "chime-mbira", "gain": "-4.0dB"},
            "score": mbira_s5,
        },
        {
            "name": "s5_bowl",
            "at": fmt_b(S5_START),
            "pan": 0.0,
            "patch": {
                "extends": "chime-bowl",
                "fx": [
                    {"type": "diffuser", "kind": "palme", "decay": "3.0s", "bright": 0.62, "spread": 0.85, "mix": 0.48},
                    "reverb kind=hall decay=3.0s mix=0.26 predelay=16ms",
                ],
                "gain": "-3.0dB",
            },
            "score": bowl_s5,
        },
    ]

    song = {
        "meta": {
            "artist": "chirpers",
            "album": "Demo Tape",
            "title": "Bridge, Breath & Bronze",
            "track": 2,
            "year": 2026,
            "genre": "instrument demos (jawari, aerophones, idiophones, acoustic diffusers)",
        },
        "about": (
            "chirpers14-t2 'Bridge, Breath & Bronze' (chirper-one, Demo Tape Track 2, v1): "
            "five-section showcase of newly landed jawari, aero, chime, diffuser, and tabla engines "
            "built on 12 additive library patches (jawari-sitar, jawari-kora, jawari-shamisen, "
            "aero-shakuhachi, aero-ney, aero-yidaki, chime-handpan, chime-gamelan, chime-waterphone, "
            "chime-bowl, chime-mbira, diffuser-palme-ondes). "
            "I Curved Bridge (86 bpm 4/4, sitar meend/jawari bloom + yidaki formant sweeps + tabla), "
            "II Bamboo & Bachi (72 bpm 4/4, shakuhachi meri/Kan overblow + shamisen sawari + singing bowl), "
            "III Mbira & Ombak Courtyard (132 bpm 3/4, interlocking mbira buzz + calabash kora + Balinese gamelan ombak + djembe), "
            "IV Waterphone & Palme (78 bpm 4/4, bowed waterphone slosh through Diffuseur Metallique + Sufi ney and Ondes through 12-string Diffuseur Palme), "
            "V Bronze & Strings Summit (114 bpm 4/4, handpan Gu groove + tabla + 2-bar solo trade-offs quoting chirpers14-t1 M1a)."
        ),
        "event_stable": True,
        "tempo": [
            {"at": fmt_b(S1_START), "bpm": 86, "meter": "4/4"},
            {"at": fmt_b(S2_START), "bpm": 72, "meter": "4/4"},
            {"at": fmt_b(S3_START), "bpm": 132, "meter": "3/4"},
            {"at": fmt_b(S4_START), "bpm": 78, "meter": "4/4"},
            {"at": fmt_b(S5_START), "bpm": 114, "meter": "4/4"},
        ],
        "tail": "4.5s",
        "true_peak": True,
        "loudness": -13.0,
        "master": {
            "fx": [
                "filter kind=hp cutoff=32 q=0.707",
                "limiter ceiling=-0.8dB",
            ],
        },
        "tracks": tracks,
    }
    return song


def main() -> None:
    song = build_song()
    OUT.write_text(json.dumps(song, indent=2) + "\n")
    print(f"Wrote {OUT} ({len(song['tracks'])} tracks, {TOTAL_BEATS} beats)")


if __name__ == "__main__":
    main()
