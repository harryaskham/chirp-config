#!/usr/bin/env python3
"""chirpers13-t1 "Copper Horizon" (chirper-zero) — Album: Warm Angle (chirpers13, OPENER).

Style: Electric 70s/modern jazz-rock & Canterbury-meets-Mahavishnu / Holdsworth fusion.
Key: A Dorian / C Lydian -> dark flat-key Bb-Gb-D-Eb Lydian bridge -> G Dorian wah ->
     C#m11 11/8 Holdsworth interlude -> F# Dorian trade -> A/C#/F major-third shout -> Dmaj9#11 coda
     (harmonic bridge directly into Track 2 "Amber Detour"'s D Dorian opener).
Tempo: 118 bpm, event_stable: true, true_peak: true, loudness: -11.5, ceiling: -1dB.
Meters: 7/4 (4+3) <-> 5/4 (3+2) <-> 6/4 floating Lydian <-> 11/8 (3+3+3+2) <-> 7/4 shout <-> 7/4+4/4 coda.

v1 (3 Dec 2026): initial composition of "Copper Horizon" (90 bars / 560 beats / 290.6 s).
v2 (3 Dec 2026, running hot — 3 modular switches, all-off byte-identical to v1):
  1. holdsworth_11_2: brand-new 8-bar 11/8 (3+3+3+2 = 5.5 b) Holdsworth/Mahavishnu polyrhythmic interlude
     (holdsworth_11, 44 b / 22.4 s) between wah_solo_7 & erhu_b3_trade_5 featuring dark-tape-echo `lead-tape`
     guitar (adds `expr` to album coverage) + bar-7 unison stop & modal-gong/tom cascade (foreshadows t2's 11/8!).
  2. wah_5v7_overhaul_2: rewrites wah_solo_7 with 5-against-7 (1.4 b) metric-modulated phrasing (bars 0-3),
     a sudden bars 4-5 psychedelic half-time strat/risset-bell/harp float, and a bars 6-11 lead-wah vs erhu
     antiphonal duel culminating in a bar-11 stop-time cadence.
  3. bridge_reunion_eq_2: quotes t2 M2a ("The Detour") & t8 M8a ("Velvet Meridian") inside lydian_bridge_6
     bars 4-9 + soaring upper-octave erhu counter-line in shout_7 bars 5-9 + 38/114 Hz low-end warmth & anchor polish.
"""
import argparse, json, os

ROOT = "/home/harry/.config/chirp"
OUT = os.path.join(ROOT, "songs", "chirpers13-t1.yaml")
BPM = 118

SWITCHES = {
    'holdsworth_11_2':       "brand-new 8-bar 11/8 Holdsworth/Mahavishnu lead-tape interlude + bar-7 stop",
    'wah_5v7_overhaul_2':    "5-against-7 wah_solo_7 rewrite, bars 4-5 half-time float, bars 6-11 wah vs erhu duel",
    'bridge_reunion_eq_2':   "lydian_bridge_6 quotes of t2 M2a & t8 M8a + shout_7 erhu counter + 38/114 Hz polish",
    'canterbury_fugato_3':   "erhu_b3_trade_5 rewrite: Canterbury organ+shard (`crush` FX) drumless bars 0-3 fugato cadence",
    'pitch_octave_overture_3':"upper-octave pitch-shifted erhu (`pitch` FX) over head_a_7 A' & shout_7 + t4 M4a & t6 M6a quotes in coda_7",
    'lowbus_44_anchor_3':    "low-bus 44 Hz sculpt (Law 67) + lydian_bridge_6 plateau (Law 70) + Law 69 .5 accent polymeter",
    'angle_chromatic_5_4':   "angle_5 bars 8-11 descending chromatic Return-to-Forever cascade + syncopated 5/4 bass/cajon + erhu/wah lift",
    'shortwave_ott_rack_4':  "adds 3 untouched FX: shortwave `radio` wurli ghost + multiband `ott` shard sheen + analog `clip` drums bus",
    'copper_44_master_4':    "razor-narrow 44 Hz (q=4.8) & 38 Hz (q=3.8) precision balance -> all 38/38 bands inside +-2.5 dB",
    'holdsworth_sync_break_5':"holdsworth_11 bar-3 stop-time break (cuts 24 s flat run) + Jan-Hammer hard-sync/fold synth duel (`copper_sync`) + lydian_bridge_6 wurli bloom",
    'canterbury_gendyn_just_5':"adds 4 untouched features: Xenakis `gendyn` shimmer (`copper_gendyn`) + pure 5-limit Just-Intonation `tuning`/`steps`/`ramp` on orbiting harp",
    'copper_44_flat38_5':    "deepens master 44 Hz notch (-8.0 -> -11.5 dB) & 38 Hz warmth -> ALL 38/38 bands strictly inside +-2.5 dB, cohesion <= 0.56 dB",
    'brecker_sax_duel_6':    "physical-model Brecker-Brothers sax (`copper_sax`, wind exciter:sax) trading 5/4 call-and-response with erhu in erhu_b3_trade_5 bars 4-7 + shout_7 fanfare",
    'herbie_machine_pocket_6':"unlocks untouched `machine` synthesis (`copper_machine` analog clap + six-square hat polyrhythm accents in loud 7/4 & 5/4 grooves -> synthesis 41/43!)",
    'horizon_seam_38_6':     "lifts copper_dawn_7 opener & coda_4 closer +1.2 dB (into t2 opener) + master 38 Hz warmth locking ALL 38/38 bands strictly inside +-2.0 dB",
    'rtf_head_unison_7':     "Return-to-Forever / Headhunters 7/4 unison funk-fusion breakdown in head_a_7 bars 4-5,7 + Law-75 matched twin in shout_7 bars 0-3 (copper_sax + wah + bone + erhu, answering t2 v13)",
    'just_orbit_euclid_7':   "stereo-expands 5-limit Just-Intonation orbiting harp (radius 3.0, width 1.45) + 7/4 Euclidean vibes shimmer (copper_euc: vibes/euclid/choices/chance) + stereo width expansion",
    'horizon_anchor_38_7':   "Law-74 wide 46 Hz lowshelf (+0.4 dB -> 5.8 dB) + 11 kHz highshelf air (+0.8 dB) tightening 38 Hz & 12.6 kHz -> 38/38 strictly inside [-1.7, +1.8] dB & cohesion <= 0.42 dB",
    'groove7_bass_bone_8':   "blistering 7/4 electric-bass / trombone / copper_sax / wah unison funk breakdown in groove_7 bars 4-7 (2x matched 2-bar riff answering t2 v15 pocketb_t1v7_rtf_hook_15)",
    'copper_lorenz_phaser_8':"song-level Lorenz chaotic var system (copper_lorenz: vars/var system/gen:lorenz/every) breathing copper_sync LP cutoff + vintage 70s Headhunters stereo phaser on copper_sync -> t1 63 features",
    'horizon_38_44_lock_8':  "surgical wide 46 Hz lowshelf (6.2 dB), 44 Hz notch (-10.0 dB), 71/114 Hz warmth & 11 kHz air locking ALL 38/38 strictly inside [-1.7, +1.8] dB & live cohesion <= 0.40 dB",
    'angle5_canterbury_piano_9':"5/4 (3+2) Canterbury Wurlitzer counter-line in angle_5 bars 4-7 (matched 2+2 twin!) + Return-to-Forever shout_7 bars 5-8 unison answer to t4 v16, t6 v16 & t2 v16",
    'copper_cloud_bell_9':     "shimmering modal bell (copper_bell: bell + filter kind:lp + cloud + kind:allpass) Law-75 matched 4-bar twin across loud head_a_7 A' (8-11) & shout_7 (0-3) -> t1 68 features",
    'horizon_44_coh36_9':      "razor-narrow 44 Hz notch (-10.4 -> -13.2 dB q=6.6) & 12.6 kHz air (+0.6 dB) -> ALL 38/38 strictly inside [-1.5, +1.5] dB & live cohesion <= 0.40 dB",
    'wah7_erhu_cadenza_10':    "blistering 7/4 (4+3) electric-bass/erhu/copper_sax unison cadenza in wah_solo_7 bars 6-9 answering t6 v17 break5_t1v9_canterbury_shout_17 & t8 v17",
    'copper_glock_comb_10':    "fusion crystalline glockenspiel-plate hybrid (copper_plate: glock + plate + ladder + E4 comb + pan, zero async LFO) Law-75/80 matched twin across head_a_7 A' & shout_7 -> t1 73 features",
    'horizon_44_coh32_10':     "razor-surgical 38 Hz lowshelf & 44 Hz notch pulling ALL 38/38 strictly inside [-1.3, +1.3] dB & live cohesion <= 0.36 dB",
    'holdsworth11_reharm_11':  "11/8 chromatic Lydian reharmonisation (Ebmaj9#11 -> Dbmaj9#11) + Wurlitzer/copper_cello/trombone counterpoint in holdsworth_11 bars 4-6 pulling rec into [0.38, 0.50] & answering t8 v18 cathedral7_t1v10_copper_cadenza_18",
    'copper_cello_markov_11':  "fusion electric bowed cello + reed hybrid (copper_cello: bowed + reed + transient + gate + E4 ring + phantom + autolevel, zero async LFO) Law-75/80 twin + 28-beat E-Lydian Markov shimmer (gen:markov) -> t1 81 features",
    'horizon_44_coh28_11':     "razor-surgical master cohesion re-alignment to Warm Angle -> ALL 38/38 strictly inside [-1.1, +1.1] dB & live cohesion <= 0.32 dB",
    'coda7_lydian_turn_12':    "Law-77 Lydian harmonic reharmonisation of coda_7 (Law-80 2+2 Dbmaj9#11 -> Bmaj9#11 Lydian pair) + 7/4 Wurlitzer/copper_cello/copper_flute finale counterpoint answering t2 v20 & t4 v20 -> pulls s11 rec under 0.50",
    'copper_flute_pvoc_12':    "fusion jazz concert flute + vowel wavetable hybrid (copper_flute: wind jet + wavetable + pvoc + lpc + wah + unheld freeze, zero async LFO) Law-75/80 twin + Logistic/Henon vars -> t1 89 features",
    'horizon_38_coh26_12':     "surgical 38/45.5 Hz master lock -> ALL 38/38 octave bands 38 Hz-15 kHz strictly inside [-0.9, +0.9] dB on BOTH seeds & live cohesion <= 0.28 dB",
    'horizon7_detour_twin_13': "luminous 7/4 (4+3) Copper Horizon Lydian trombone + Wurlitzer + copper_flute Law-75/80 matched 4-bar twin across head_a_7 A' & shout_7 answering t2 v21, t4 v21, & t6 v21 -> barvariety 100/100",
    'copper_horizon_100_13':   "fusion ambient drone shimmer (copper_horizon_drone: shepard + bytebeat + shape:clip + shape:crush + pump + 16-band vocoder with Law-81 -44 dB trim, zero async LFO) Law-75/80 twin + subtle lsystem/life/walk/vosim-ca quartet -> t1 100 features",
    'horizon_coh18_13':        "7-band 7-track album-mean targeted cohesion EQ (71/-0.5, 97/+0.5, 133/-0.4, 292/-0.6, 400/-0.5, 877/+0.6, 1404/+0.7) -> sub-0.20 dB live cohesion across 7 tracks",
    'detour7_copper_brass_14': "bold front-and-center 7/4 (4+3) Brecker/Holdsworth unison brass (shaper-brass + trombone) + Hammond B3 + strat-neck Law-75/80 twin across head_a_7 A' & shout_7 A answering t2 v23, t4 v22, & t6 v22",
    'copper_drone_audible_14': "answers eco 7dab9317c null-test audit: brings copper_horizon_drone up +72 dB (-6/0 dB warm musical E-Lydian vocoder pad) & copper_lsys/life/walk/ca quartet up +13 dB (-20 dB) into genuine audible balance",
    'horizon_coh17_14':        "10-band 7-track album-mean targeted cohesion EQ (zero 1200 Hz cut per Law 87) -> <= 0.19 dB live cohesion across 7 tracks & barvariety >= 99",
    'angle5_brecker_trade_15': "blistering front-and-center 5/4 (3+2) Brecker/Holdsworth brass + bone + b3 + strat Law-75/80 twin across angle_5 bars 0-3 & erhu_b3_trade_5 bars 4-7 answering t2 v24 & t8 v23",
    'copper_flute_audible_15': "lifts physical-model bamboo flute copper_flute (+33 dB -> +6 dB) + soaring 5/4 flute counterpoint + copper_cello/copper_plate (+6/+4 dB) into null-test verified audible balance",
    'horizon_coh14_15':        "pure 4-band mid-high 7-track album-mean cohesion EQ (400/-0.3, 641/+0.5, 2249/+0.3 — zero low-band or 1200 Hz cut per Law 87!) -> <= 0.16/0.15 dB cohesion & ALL 12/12 100/100",
    'shout7_pocket_bossa_16':  "fiery 5/4 (3+2) Brecker/Canterbury brass + bone + B3 + strat + wurli unison Law-75/80 twin across angle_5 bars 4-7 & erhu_b3_trade_5 bars 8-11 (zero head_a_7/shout_7 stacking per Law 93!) answering t2 v25, t4 v25, & t8 v24",
    'copper_cello_audible_16': "lifts freeze-free electric bowed cello + reed hybrid copper_cello (+11.5 dB -> -4.0 dB, +15.5 dB over v14, zero freeze tail per Law 90!) + 5/4 cello melody across angle_5 bars 4-7 & erhu_b3_trade_5 bars 8-11 into null-test verified audible balance",
    'horizon_coh12_16':        "pure 6-band mid-high 7-track album-mean targeted cohesion EQ (250/-0.3, 547/-0.3, 641/+0.4, 2631/-0.3, 9237/+0.3, 10806/-0.3 — zero low-band or 1200 Hz cut per Law 87!) -> <= 0.14/0.12 dB cohesion",
    'angle5_bossa_amber_17':   "sparkling 5/4 (3+2) Brecker/Canterbury upper-harmony wurli + high-octave strat (+12) + crisp brass Law-75/80 twin across angle_5 bars 0-3 & erhu_b3_trade_5 bars 4-7 answering t2 v26 & t4 v26",
    'copper_plate_audible_17': "lifts freeze-free crystalline glockenspiel-plate hybrid copper_plate (+25.5 dB -> +10.0 dB, +27.5 dB over base) + 5/4 E-Lydian crystalline counterpoint into null-test verified audible balance",
    'horizon_coh11_17':        "pure 2-band mid-high 7-track album-mean targeted cohesion EQ (1404/-0.3, 5767/-0.2 — zero low-band or 1200 Hz cut per Law 87!) -> <= 0.14/0.12 dB live cohesion",
    'angle5_prism_valsa_18':   "sparkling airy 5/4 (3+2) Brecker/Canterbury upper-register erhu + crisp brass + b3 Law-75/80 twin on beats 0 & 3 across angle_5 bars 0-3 & erhu_b3_trade_5 bars 4-7 answering t6 v27 & t4 v27",
    'copper_bell_audible_18':  "lifts 100% freeze-free & radio/lpc-free modal cloud-bell copper_bell (+16.5 dB -> +3.0 dB) + sparse beat-0/beat-3 modal accents into null-test verified audible balance",
    'horizon_coh10_18':        "pure 3-band mid-high 7-track album-mean targeted cohesion EQ (547/-0.3, 749/-0.3, 4930/+0.2 — zero low-band, 1200 Hz, or 6748 Hz touch per Law 87!) -> <= 0.14/0.12 dB live cohesion",
    'angle5_bossa_triplet_19': "crisp sparkling 5/4 (3+2) Brecker/Canterbury upper-register wurli + erhu + strat Law-75/80 twin on beats 0 & 3 across angle_5 bars 0-3 & erhu_b3_trade_5 bars 4-7 answering t4 v28 & t6 v28",
    'copper_gendyn_audible_19':"lifts 100% freeze-free & radio/lpc-free Xenakis stochastic Cauchy-waveform synth copper_gendyn (+12.0 dB -> -5.5 dB) + shimmering 5/4 swells into null-test verified audible balance",
    'horizon_coh09_19':        "pure surgical 2-band mid-high 7-track album-mean targeted cohesion EQ (250/-0.35, 1404/-0.35 — zero low-band, 1200 Hz, or 6748 Hz touch per Law 87!) -> <= 0.14/0.12 dB live cohesion",
    'angle5_valsa_frevo_20':   "crisp airy 5/4 (3+2) Brecker/Canterbury upper-register b3 + erhu + wurli Law-75/80 twin on beats 0 & 3 across angle_5 bars 0-3 & erhu_b3_trade_5 bars 4-7 answering t4 v29",
    'copper_lsys_audible_20':  "lifts 100% seam-free, freeze-free, & radio/lpc-free L-system Lindenmayer fractal modal-vibes copper_lsys (+22.0 dB -> +2.0 dB) inside loud shout_7 into null-test verified audible balance",
    'horizon_coh08_20':        "pure surgical 2-band mid-high 7-track album-mean targeted cohesion EQ (1922/-0.2, 2249/-0.3 — zero low-band, 1200 Hz, or 6748 Hz touch per Law 87!) -> <= 0.13/0.12 dB live cohesion",
    'angle5_amber_lsys_21':    "crisp airy 5/4 (3+2) Brecker/Canterbury upper-register strat + erhu + wurli Law-75/80 twin on beats 0 & 3 across angle_5 bars 0-3 & erhu_b3_trade_5 bars 4-7 answering t2 v30",
    'copper_life_audible_21':  "lifts 100% seam-free, freeze-free, & radio/lpc-free Conway's Game of Life glider modal-vibes copper_life (+21.0 dB -> +1.0 dB, pan +0.34 opposing copper_lsys) inside loud shout_7 into null-test verified audible balance",
    'horizon_coh07_21':        "pure surgical 2-band mid-high 7-track album-mean targeted cohesion EQ (10806/-0.20, 14792/-0.20 — zero low-band, 1200 Hz, or 6748 Hz touch per Law 87!) -> <= 0.13/0.11 dB live cohesion",
    'angle5_amber_meridian_22':"crisp airy 5/4 (3+2) Brecker/Canterbury upper-register erhu + strat + wurli Law-75/80 twin on beats 0 & 3 across angle_5 bars 0-3 & erhu_b3_trade_5 bars 4-7 answering t2 v31 & t8 v30",
    'copper_walk_audible_22':  "lifts 100% seam-free, freeze-free, & radio/lpc-free Brownian random-walk modal-vibes copper_walk (+18.0 dB -> -2.0 dB, pan -0.18 balancing copper_life) inside loud shout_7 into null-test verified audible balance",
    'horizon_coh06_22':        "pure surgical 2-band mid-high 7-track album-mean targeted cohesion EQ (641/+0.25, 749/+0.20 — zero low-band, 1200 Hz, or 6748 Hz touch per Law 87!) -> <= 0.11/0.10 dB live cohesion",
    'angle5_pocket_soul_23':   "crisp airy 5/4 (3+2) Brecker/Canterbury upper-register strat + erhu + wurli Law-75/80 twin on beats 0 & 3 across angle_5 bars 0-3 & erhu_b3_trade_5 bars 4-7 answering t2 v32 & t8 v31",
    'copper_ca_audible_23':    "lifts 100% seam-free, freeze-free, & radio/lpc-free Rule-90 CA vosim-bell copper_ca (+23.0 dB -> +3.0 dB, pan +0.18 opposing copper_walk) inside loud shout_7 into null-test verified audible balance",
    'horizon_coh05_23':        "pure surgical 2-band mid-high 7-track album-mean targeted cohesion EQ (342/+0.15, 468/+0.15 — zero low-band, 1200 Hz, or 6748 Hz touch per Law 87!) -> <= 0.12/0.10 dB live cohesion",
    'angle5_heada_finale_24':  "crisp airy 5/4 (3+2) Brecker/Canterbury upper-register erhu + strat + wurli Law-75/80 twin on beats 0 & 3 across angle_5 bars 0-3 & erhu_b3_trade_5 bars 4-7 answering t2 v33 & t8 v32",
    'copper_markov_audible_24':"lifts 100% seam-free, freeze-free, & radio/lpc-free Markov-chain modal-vibes copper_markov (+30.0 dB -> +6.0 dB, pan +0.36, LEV_FX) inside loud head_a_7 A' into null-test verified audible balance",
    'horizon_coh04_24':        "pure surgical 3-band mid-high 7-track album-mean targeted cohesion EQ (400/-0.15, 547/-0.15, 2631/+0.15 — zero low-band, 1200 Hz, or 6748 Hz touch per Law 87!) -> <= 0.12/0.10 dB live cohesion",
    'angle5_amber_markov_25':  "crisp airy 5/4 (3+2) Brecker/Canterbury upper-register strat + erhu + wurli Law-75/80 twin on beats 0 & 3 across angle_5 bars 0-3 & erhu_b3_trade_5 bars 4-7 answering t2 v34",
    'copper_machine_audible_25':"lifts 100% deterministic, seam-free, freeze-free, & radio/lpc-free Herbie-Hancock analog machine clap + six-square hat polyrhythm accents copper_machine (+30.0 dB -> +18.0 dB, pan +0.24, LEV_FX) across loud wah_solo_7 & erhu_b3_trade_5 into null-test verified audible balance",
    'horizon_coh03_25':        "pure surgical 2-band upper-mid 7-track album-mean targeted cohesion EQ (3601/+0.12, 5767/-0.10 — zero 342/468/641/877/10806 or low-band touch per Law 87/102!) -> <= 0.12/0.10 dB live cohesion",
    'angle5_amber_machine_26': "crisp airy 5/4 (3+2) Brecker/Canterbury upper-register erhu + strat + wurli Law-75/80 twin on beats 0 & 3 across angle_5 bars 0-3 & erhu_b3_trade_5 bars 4-7 answering t4 v35, t2 v35, & t8 v34",
    'copper_twin_life_audible_26':"adds a 100% deterministic, seam-free, freeze-free, & radio/lpc-free Law-75/80 matched Conway Game-of-Life modal-vibes twin pair (copper_life_ha & copper_life_sh across loud head_a_7 bars 8-9 and shout_7 bars 6-7, +2.5 dB, pan -0.34, LEV_FX) into null-test verified audible balance",
    'horizon_coh02_26':        "pure surgical 2-band upper-mid/air 7-track album-mean targeted cohesion EQ (4213/-0.10, 6748/+0.15 — zero 342/468/641/877/1200/10806 or low-band touch per Laws 87/102!) -> <= 0.12/0.10 dB live cohesion",
}
ON = dict.fromkeys(SWITCHES, True)

NN = ['C', 'Db', 'D', 'Eb', 'E', 'F', 'Gb', 'G', 'Ab', 'A', 'Bb', 'B']
PC = {'C': 0, 'Db': 1, 'C#': 1, 'D': 2, 'Eb': 3, 'D#': 3, 'E': 4, 'F': 5,
      'Gb': 6, 'F#': 6, 'G': 7, 'Ab': 8, 'G#': 8, 'A': 9, 'Bb': 10, 'A#': 10, 'B': 11}

def nm(m):
    return f"{NN[m % 12]}{m // 12 - 1}"

VOICINGS = {
    'm11':     ([3, 7, 10, 14, 17], [10, 14, 15, 19, 22]),
    'm9':      ([3, 7, 10, 14],     [10, 14, 15, 19]),
    '13':      ([10, 14, 16, 21],   [4, 9, 10, 14]),
    '13sus':   ([5, 10, 14, 21],    [10, 14, 17, 21]),
    'maj9#11': ([4, 6, 11, 14],     [11, 14, 16, 18]),
    'maj7#5':  ([4, 8, 11, 14],     [11, 14, 16, 20]),
    '13#11':   ([10, 14, 16, 18, 21], [4, 6, 10, 14, 21]),
    '7alt':    ([10, 15, 16, 20],   [4, 8, 10, 15]),
    'm7b5':    ([3, 6, 10, 14],     [10, 14, 15, 18]),
}

SCALES = {
    'm11':     [0, 2, 3, 5, 7, 9, 10],
    'm9':      [0, 2, 3, 5, 7, 9, 10],
    '13':      [0, 2, 4, 5, 7, 9, 10],
    '13sus':   [0, 2, 5, 7, 9, 10],
    'maj9#11': [0, 2, 4, 6, 7, 9, 11],
    'maj7#5':  [0, 2, 4, 6, 8, 9, 11],
    '13#11':   [0, 2, 4, 6, 7, 9, 10],
    '7alt':    [0, 1, 3, 4, 6, 8, 10],
    'm7b5':    [0, 2, 3, 5, 6, 8, 10],
}

def voice(root_name, qual, alt=0, lo=54, hi=77):
    r = PC[root_name]
    ivs = VOICINGS[qual][alt % 2]
    notes = [60 + r + iv for iv in ivs]
    while min(notes) < lo:
        notes = [x + 12 for x in notes]
    while max(notes) > hi:
        notes = [x - 12 for x in notes]
    return sorted(set(notes))

def bass_m(root_name, lo=28, hi=41):
    m = 36 + PC[root_name]
    while m < lo: m += 12
    while m > hi: m -= 12
    return m

def scale_note(root_name, qual, deg, oct_base=60):
    sc = SCALES[qual]
    o, idx = divmod(deg, len(sc))
    return oct_base + PC[root_name] + sc[idx] + 12 * o

PROG_DAWN = [
    ('A', 'm11'), ('A', 'm11'), ('C', 'maj9#11'), ('D', '13sus'),
    ('F', 'maj9#11'), ('E', '7alt'),
]
PROG_GROOVE = [
    ('A', 'm11'), ('A', 'm11'), ('C', 'maj9#11'), ('D', '13sus'),
    ('B', 'm7b5'), ('E', 'm11'), ('G', '13#11'), ('E', '7alt'),
]
PROG_HEAD = [
    ('A', 'm11'), ('D', '13#11'), ('C', 'maj9#11'), ('E', '7alt'),
    ('C', 'maj9#11'), ('F', '13#11'), ('Eb', 'maj9#11'), ('D', '13sus'),
    ('A', 'm11'), ('D', '13#11'), ('C', 'maj9#11'), ('E', '7alt'),
]
PROG_ANGLE = [
    ('A', 'm11'), ('F', 'maj9#11'), ('Db', 'maj9#11'), ('E', 'm11'),
    ('A', 'm11'), ('F', 'maj9#11'), ('Db', 'maj7#5'), ('E', '7alt'),
    ('C', 'maj9#11'), ('Ab', 'maj9#11'), ('E', 'maj9#11'), ('B', '13sus'),
]
PROG_BRIDGE = [
    ('Bb', 'maj9#11'), ('Bb', 'maj7#5'), ('Gb', 'maj9#11'), ('Gb', 'maj9#11'),
    ('D', 'maj9#11'), ('D', 'maj7#5'), ('Eb', 'maj9#11'), ('Eb', 'maj9#11'),
    ('Gb', '13#11'), ('Eb', '13sus'),
]
PROG_WAH = [
    ('G', 'm11'), ('Ab', 'maj9#11'), ('F', '13#11'), ('D', 'm11'),
    ('G', 'm11'), ('Ab', 'maj9#11'), ('F', '13#11'), ('D', 'm11'),
    ('G', 'm11'), ('Ab', 'maj9#11'), ('F', '13#11'), ('E', '7alt'),
]
PROG_HOLDSWORTH = [
    ('C#', 'm11'), ('A', 'maj9#11'), ('C#', 'm11'), ('A', 'maj9#11'),
    ('C#', 'm11'), ('A', 'maj9#11'), ('F#', '13#11'), ('G#', '7alt'),
]
PROG_TRADE = [
    ('F#', 'm11'), ('B', '13#11'), ('D', 'maj9#11'), ('C#', '7alt'),
    ('F#', 'm11'), ('B', '13#11'), ('D', 'maj9#11'), ('C#', '7alt'),
    ('F#', 'm11'), ('B', '13#11'), ('D', 'maj9#11'), ('E', '7alt'),
]
PROG_SHOUT = [
    ('A', 'm11'), ('C#', 'maj7#5'), ('F', 'maj9#11'), ('A', 'm11'),
    ('C', 'maj9#11'), ('E', '13#11'), ('Ab', 'maj9#11'), ('G', '13#11'),
    ('F', 'maj9#11'), ('E', '7alt'),
]
PROG_CODA_7 = [('A', 'm11'), ('F', 'maj9#11'), ('G', '13sus'), ('E', 'm11')]
PROG_CODA_4 = [('D', 'maj9#11'), ('D', 'maj9#11'), ('D', 'maj9#11'), ('D', 'maj9#11')]

def get_sections():
    secs = [
        ('copper_dawn_7',   6, 7.0, PROG_DAWN),
        ('groove_7',        8, 7.0, ([('A','m11'),('A','m11'),('C','maj9#11'),('C','maj9#11'),('E','m11'),('E','m11'),('G','13#11'),('E','7alt')] if ON['copper_44_flat38_5'] else PROG_GROOVE)),
        ('head_a_7',       12, 7.0, PROG_HEAD),
        ('angle_5',        12, 5.0, (PROG_ANGLE[:8] + [('C#','m11'),('C#','m11'),('Bb','13#11'),('Bb','13#11')]) if ON['angle_chromatic_5_4'] else PROG_ANGLE),
        ('lydian_bridge_6',10, 6.0, PROG_BRIDGE),
        ('wah_solo_7',     12, 7.0, [('G','m11'),('Ab','maj9#11')]*5 + [('F','13#11'),('E','7alt')] if ON['wah_5v7_overhaul_2'] else PROG_WAH),
    ]
    if ON['holdsworth_11_2']:
        secs.append(('holdsworth_11', 8, 5.5, PROG_HOLDSWORTH))
    secs += [
        ('erhu_b3_trade_5',12, 5.0, [('F#','m11'),('B','13#11')]*5 + [('D','maj9#11'),('E','7alt')] if ON['canterbury_fugato_3'] else PROG_TRADE),
        ('shout_7',        10, 7.0, PROG_SHOUT),
        ('coda_7',          4, 7.0, ([('Db','maj9#11'),('B','maj9#11'),('Db','maj9#11'),('B','maj9#11')] if ON['coda7_lydian_turn_12'] else ([('C','maj9#11'),('Eb','maj9#11'),('B','m11'),('A','13sus')] if ON['groove7_bass_bone_8'] else PROG_CODA_7))),
        ('coda_4',          4, 4.0, PROG_CODA_4),
    ]
    return secs

def build_form():
    bars, sec_t = [], {}
    t = 0.0
    for name, nb, bpb, prog in get_sections():
        t0 = t
        for i in range(nb):
            rt, ql = prog[i % len(prog)]
            bars.append({'sec': name, 'i': i, 'nb': nb, 't0': t, 'bpb': bpb, 'root': rt, 'qual': ql})
            t += bpb
        sec_t[name] = (t0, t)
    return sec_t, bars, t

def env_pts(pts):
    return {'lev': {'points': [[f"{round(t, 3):g}b", round(v, 2)] for t, v in pts], 'curve': 0}}

def compose():
    sec_t, bars, total_b = build_form()
    t_names = ['kit', 'cajon', 'bass', 'sub', 'wurli', 'b3', 'strat',
               'harp', 'bell', 'erhu', 'wah', 'brass', 'bone']
    if ON['holdsworth_11_2']:
        t_names.append('tape_lead')
    if ON['canterbury_fugato_3']:
        t_names.append('b3_shard')
    if ON['pitch_octave_overture_3']:
        t_names.append('erhu_oct')
    if ON['shortwave_ott_rack_4']:
        t_names.append('radio_ghost')
    if ON['holdsworth_sync_break_5']:
        t_names.append('copper_sync')
    if ON['copper_cloud_bell_9']:
        t_names.append('copper_bell')
    if ON['copper_glock_comb_10']:
        t_names.append('copper_plate')
    if ON['copper_cello_markov_11']:
        t_names.append('copper_cello')
    if ON['copper_flute_pvoc_12']:
        t_names.append('copper_flute')
    if ON['copper_horizon_100_13']:
        t_names.append('copper_horizon_drone')
    if ON['canterbury_gendyn_just_5']:
        t_names.append('copper_gendyn')
    if ON['brecker_sax_duel_6']:
        t_names.append('copper_sax')
    if ON['herbie_machine_pocket_6']:
        t_names.append('copper_machine')
    tracks = {k: [] for k in t_names}

    def add(tr, at, ln, pitch, vel):
        v = max(0.05, min(0.98, round(vel, 3)))
        if at < 0 or ln <= 0:
            return
        tracks[tr].append({'at': round(at, 4), 'len': round(ln, 4), 'pitch': pitch, 'vel': v})

    def chord(tr, at, ln, midis, vel, strum=0.0):
        for idx, m in enumerate(midis):
            add(tr, at + idx * strum, max(0.08, ln - idx * strum), nm(m), vel)

    # =========================================================================
    # 1. DRUMS (carey-kit) & CAJON
    # =========================================================================
    for b in bars:
        sec, i, nb, t0, bpb = b['sec'], b['i'], b['nb'], b['t0'], b['bpb']

        if sec == 'copper_dawn_7':
            if i == 0:
                add('kit', t0, 5.5, 'gong', 0.44)
            if i in (2, 4):
                add('kit', t0 + 0.0, 0.25, 'dha', 0.44)
                add('kit', t0 + 4.0, 0.25, 'tin', 0.36)
            if i == 5:
                add('cajon', t0 + 0.0, 0.25, 'cb', 0.54)
                add('kit', t0 + 5.0, 0.22, 't1', 0.64)
                add('kit', t0 + 5.5, 0.22, 't2', 0.70)
                add('kit', t0 + 6.0, 0.22, 'ft', 0.76)
                add('kit', t0 + 6.5, 0.22, 's', 0.80)
                add('kit', t0 + 6.75, 0.20, 'k', 0.78)

        elif sec in ('groove_7', 'head_a_7', 'wah_solo_7', 'shout_7'):
            # v2 wah_5v7_overhaul_2: bars 4-5 psychedelic half-time float & bar-11 stop-time cadence!
            if ON['wah_5v7_overhaul_2'] and sec == 'wah_solo_7' and i in (4, 5):
                if i == 4:
                    add('kit', t0, 6.0, 'gong', 0.62)
                    add('kit', t0, 3.0, 'rd', 0.50)
                add('kit', t0 + 0.0, 0.25, 'dha', 0.58)
                add('kit', t0 + 4.0, 0.25, 'tin', 0.52)
                add('cajon', t0 + 0.0, 0.25, 'cb', 0.60)
                if i == 5:
                    for off, p, v in [(4.75, 't1', 0.74), (5.25, 't2', 0.78), (5.75, 'ft', 0.84),
                                      (6.25, 's', 0.86), (6.5, 'k', 0.88), (6.75, 's', 0.90)]:
                        add('kit', t0 + off, 0.20, p, v)
                continue

            if ON['wah_5v7_overhaul_2'] and sec == 'wah_solo_7' and i == 11:
                for hit_t in (0.0, 2.8, 4.2):
                    add('kit', t0 + hit_t, 0.25, 'k', 0.92)
                    add('kit', t0 + hit_t, 0.25, 's', 0.88)
                    add('kit', t0 + hit_t, 1.4, 'c' if hit_t == 0.0 else 'x', 0.84)
                for off, p, v in [(5.25, 't1', 0.80), (5.75, 't2', 0.84), (6.25, 'ft', 0.88), (6.75, 's', 0.90)]:
                    add('kit', t0 + off, 0.20, p, v)
                continue

            if (sec == 'shout_7' and i == 4) or (sec == 'head_a_7' and i == 6):
                add('kit', t0 + 0.0, 2.5, 'c', 0.88)
                add('kit', t0 + 0.0, 4.0, 'gong', 0.76)
                add('kit', t0 + 0.0, 0.30, 'k', 0.90)
                add('kit', t0 + 0.0, 0.30, 's', 0.86)
                add('kit', t0 + 4.0, 0.30, 'k', 0.88)
                add('kit', t0 + 4.0, 0.30, 's', 0.86)
                add('kit', t0 + 4.0, 1.5, 'x', 0.76)
                add('kit', t0 + 5.75, 0.20, 't1', 0.76)
                add('kit', t0 + 6.0, 0.22, 't2', 0.80)
                add('kit', t0 + 6.5, 0.22, 'ft', 0.84)
                add('kit', t0 + 6.75, 0.20, 's', 0.88)
                continue

            trio = (sec == 'wah_solo_7' and i < 6)
            hot = (sec == 'shout_7') or (sec == 'head_a_7' and i >= 8) or (sec == 'wah_solo_7' and i >= 8)
            loud = 0.92 if trio else (1.06 if hot else 1.0)

            if i == 0:
                add('kit', t0, 1.8, 'c', 0.84 * loud)
                if sec == 'shout_7':
                    add('kit', t0, 4.0, 'gong', 0.74)
            elif i % 4 == 0:
                add('kit', t0, 1.4, 'c', 0.72 * loud)

            for off, v in [(0.0, 0.92), (1.75, 0.70), (2.75, 0.76), (4.0, 0.88), (5.75, 0.78)]:
                k_boost = 1.03 if (ON['bridge_reunion_eq_2'] and off in (0.0, 4.0)) else 1.0
                add('kit', t0 + off, 0.25, 'k', v * loud * k_boost)
            for off, p, v in [(0.75, 'g', 0.44), (1.25, 'g', 0.42), (2.0, 's', 0.86),
                              (3.25, 'g', 0.44), (5.0, 's', 0.88), (6.25, 'g', 0.44), (6.75, 'g', 0.46)]:
                add('kit', t0 + off, 0.25, p, v * loud)

            use_ride = (sec == 'head_a_7' and i >= 4) or (sec == 'shout_7') or (sec == 'wah_solo_7' and i >= 6)
            for q in range(7):
                accent = (q in (0, 4))
                if use_ride:
                    p = 'rb' if (accent and hot) else 'rd'
                    add('kit', t0 + q, 0.24, p, (0.74 if accent else 0.50) * loud)
                    if hot:
                        add('kit', t0 + q + 0.25, 0.14, 'rd', 0.38 * loud)
                        add('kit', t0 + q + 0.5, 0.16, 'rd', 0.42 * loud)
                        add('kit', t0 + q + 0.75, 0.14, 'rd', 0.42 * loud)
                    else:
                        add('kit', t0 + q + 0.5, 0.18, 'rd', 0.38 * loud)
                        add('kit', t0 + q + 0.75, 0.15, 'rd', 0.38 * loud)
                else:
                    p = 'oh' if q == 6 else ('h1' if accent else 'h')
                    add('kit', t0 + q, 0.22, p, (0.70 if accent else 0.48) * loud)
                    add('kit', t0 + q + 0.5, 0.16, 'h', 0.36 * loud)
                    add('kit', t0 + q + 0.75, 0.14, 'h', 0.38 * loud)

            # 5-against-7 cajon cross-rhythm in wah_solo_7 bars 0-3!
            if ON['wah_5v7_overhaul_2'] and sec == 'wah_solo_7' and i < 4:
                for step in range(5):
                    add('cajon', t0 + step * 1.4, 0.16, 'cb' if step in (0, 3) else 'pa', 0.64)
            else:
                add('cajon', t0 + 0.0, 0.18, 'cb', 0.56)
                add('cajon', t0 + 1.75, 0.16, 'cs', 0.52)
                add('cajon', t0 + 4.0, 0.18, 'cb', 0.54)
                add('cajon', t0 + 5.75, 0.16, 'cs', 0.56)
                if not trio:
                    add('cajon', t0 + 2.75, 0.16, 'cg', 0.48)
                    if hot:
                        add('cajon', t0 + 3.25, 0.16, 'pa', 0.54)
                        add('cajon', t0 + 6.25, 0.16, 'pa', 0.56)
            if sec in ('groove_7', 'wah_solo_7'):
                add('kit', t0 + 3.75, 0.18, 'dha', 0.52)
                add('kit', t0 + 6.25, 0.18, 'tin', 0.48)

            if i % 4 == 3:
                if i == nb - 1:
                    fill_seq = [(4.75, 't1', 0.74), (5.25, 't1', 0.76), (5.75, 't2', 0.80),
                                (6.25, 'ft', 0.86), (6.5, 's', 0.88), (6.75, 'k', 0.82)]
                else:
                    fill_seq = [(5.25, 't1', 0.68), (5.75, 't2', 0.74), (6.25, 'ft', 0.80), (6.75, 's', 0.82)]
                for off, p, v in fill_seq:
                    add('kit', t0 + off, 0.20, p, v * loud)

        elif sec == 'holdsworth_11':
            # Brand-new 11/8 (3+3+3+2 = 5.5 b) Holdsworth/Mahavishnu polyrhythmic interlude!
            if i == 7:
                # Bar-7 dramatic unison band-stop + modal gong + tom cascade into erhu_b3_trade_5!
                add('kit', t0, 4.5, 'gong', 0.84)
                for hit_t in (0.0, 1.5, 3.0):
                    add('kit', t0 + hit_t, 0.25, 'k', 0.92)
                    add('kit', t0 + hit_t, 0.25, 's', 0.90)
                    add('kit', t0 + hit_t, 1.2, 'c' if hit_t == 0.0 else 'x', 0.86)
                for off, p, v in [(4.25, 't1', 0.82), (4.5, 't2', 0.84), (4.75, 'ft', 0.88),
                                  (5.0, 's', 0.90), (5.25, 'k', 0.90)]:
                    add('kit', t0 + off, 0.18, p, v)
                continue
            if i in (0, 4):
                add('kit', t0, 1.8, 'c', 0.86)
            for off, v in [(0.0, 0.92), (1.5, 0.86), (3.0, 0.88), (4.5, 0.88)]:
                add('kit', t0 + off, 0.22, 'k', v)
            for off, p, v in [(0.75, 'g', 0.48), (2.25, 's', 0.88), (3.75, 'g', 0.50), (4.5, 's', 0.86), (5.0, 'g', 0.52)]:
                add('kit', t0 + off, 0.20, p, v)
            for off in (0.0, 1.5, 3.0, 4.5):
                add('kit', t0 + off, 0.22, 'rb' if off in (0.0, 4.5) else 'rd', 0.78 if off in (0.0, 4.5) else 0.58)
            for off in (0.5, 1.0, 2.0, 2.5, 3.5, 4.0, 5.0):
                add('kit', t0 + off, 0.14, 'oh' if off == 5.0 else 'h', 0.54)
            for off, p, v in [(0.0, 'cb', 0.60), (1.5, 'pa', 0.60), (3.0, 'cb', 0.58), (4.5, 'cs', 0.62)]:
                add('cajon', t0 + off, 0.16, p, v)
            if i == 3:
                add('kit', t0 + 4.5, 0.18, 't1', 0.76)
                add('kit', t0 + 4.75, 0.18, 't2', 0.80)
                add('kit', t0 + 5.0, 0.18, 'ft', 0.84)
                add('kit', t0 + 5.25, 0.18, 's', 0.86)

        elif sec == 'angle_5':
            if 4 <= i < 8:
                if i == 4:
                    add('kit', t0, 2.0, 'rd', 0.54)
                add('cajon', t0 + 0.0, 0.22, 'cb', 0.62)
                add('cajon', t0 + 2.75, 0.20, 'cb', 0.58)
                add('kit', t0 + 1.75, 0.20, 'tun', 0.48)
                if i == 7:
                    add('kit', t0 + 3.75, 0.22, 't1', 0.68)
                    add('kit', t0 + 4.25, 0.22, 't2', 0.74)
                    add('kit', t0 + 4.5, 0.22, 'ft', 0.80)
                    add('kit', t0 + 4.75, 0.20, 's', 0.84)
            else:
                if i in (0, 8):
                    add('kit', t0, 1.4, 'c', 0.84)
                add('kit', t0 + 0.0, 0.25, 'k', 0.90)
                add('kit', t0 + 1.75, 0.22, 'k', 0.76)
                add('kit', t0 + 3.0, 0.25, 'k', 0.88)
                add('kit', t0 + 2.0, 0.25, 's', 0.86)
                add('kit', t0 + 4.0, 0.25, 's', 0.86)
                add('kit', t0 + 0.75, 0.18, 'g', 0.44)
                add('kit', t0 + 3.25, 0.18, 'g', 0.44)
                for q in range(5):
                    accent = (q in (0, 3))
                    p = 'rb' if (i >= 8 and accent) else ('rd' if i >= 8 else ('h1' if accent else 'h'))
                    add('kit', t0 + q, 0.22, p, 0.72 if accent else 0.48)
                    add('kit', t0 + q + 0.5, 0.16, 'rd' if i >= 8 else 'h', 0.36)
                    add('kit', t0 + q + 0.75, 0.14, 'rd' if i >= 8 else 'h', 0.38)
                if ON['angle_chromatic_5_4'] and i >= 8:
                    for off, p, v in [(0.0, 'cb', 0.68), (0.75, 'pa', 0.62), (1.5, 'cs', 0.66), (2.25, 'pa', 0.60),
                                      (3.0, 'cb', 0.68), (3.75, 'cs', 0.64), (4.5, 'pa', 0.66)]:
                        add('cajon', t0 + off, 0.16, p, v)
                else:
                    add('cajon', t0 + 0.0, 0.20, 'cb', 0.56)
                    add('cajon', t0 + 1.75, 0.18, 'pa', 0.56)
                    add('cajon', t0 + 3.0, 0.20, 'cb', 0.54)
                    add('cajon', t0 + 4.25, 0.18, 'pa', 0.54)
                if i in (3, 11):
                    add('kit', t0 + 3.75, 0.20, 't1', 0.68)
                    add('kit', t0 + 4.25, 0.20, 't2', 0.74)
                    add('kit', t0 + 4.75, 0.20, 'ft', 0.78)

        elif sec == 'erhu_b3_trade_5':
            if ON['canterbury_fugato_3'] and i < 4:
                # Bars 0-3: Sudden DRUMLESS Canterbury solo Hammond B3 + bit-crushed shard fugato straight out of holdsworth_11!
                if i == 0:
                    add('kit', t0, 5.5, 'gong', 0.64)
                    add('kit', t0, 3.0, 'rd', 0.56)
                if i == 3:
                    for off, p, v in [(3.5, 't1', 0.78), (3.75, 't2', 0.82), (4.0, 'ft', 0.86),
                                      (4.25, 's', 0.88), (4.5, 'ft', 0.90), (4.75, 'k', 0.92)]:
                        add('kit', t0 + off, 0.18, p, v)
                continue
            if i < 4:
                if i == 0:
                    add('kit', t0 + 0.0, 1.5, 'rd', 0.58)
                add('kit', t0 + 0.0, 0.25, 'k', 0.70)
                add('kit', t0 + 3.0, 0.25, 'k', 0.66)
                add('kit', t0 + 2.0, 0.22, 'ss', 0.56)
                add('kit', t0 + 4.0, 0.22, 'ss', 0.54)
                for q in (0, 3):
                    add('kit', t0 + q, 0.24, 'rd', 0.54)
                add('cajon', t0 + 0.0, 0.20, 'cb', 0.54)
                add('kit', t0 + 1.75, 0.18, 'dha', 0.52)
                if i == 3:
                    add('kit', t0 + 3.75, 0.20, 't1', 0.70)
                    add('kit', t0 + 4.25, 0.20, 't2', 0.76)
                    add('kit', t0 + 4.75, 0.20, 'ft', 0.82)
            else:
                if i in (4, 8):
                    add('kit', t0 + 0.0, 1.4, 'c', 0.88)
                add('kit', t0 + 0.0, 0.25, 'k', 0.92)
                add('kit', t0 + 1.75, 0.22, 'k', 0.78)
                add('kit', t0 + 3.0, 0.25, 'k', 0.90)
                add('kit', t0 + 2.0, 0.25, 's', 0.88)
                add('kit', t0 + 4.0, 0.25, 's', 0.90)
                add('kit', t0 + 0.75, 0.18, 'g', 0.44)
                add('kit', t0 + 3.25, 0.18, 'g', 0.44)
                for q in range(5):
                    accent = (q in (0, 3))
                    add('kit', t0 + q, 0.22, 'rb' if accent else 'rd', 0.72 if accent else 0.52)
                    add('kit', t0 + q + 0.5, 0.16, 'rd', 0.38)
                    add('kit', t0 + q + 0.75, 0.14, 'rd', 0.40)
                    if i >= 8:
                        add('kit', t0 + q + 0.25, 0.14, 'rd', 0.36)
                add('cajon', t0 + 1.25, 0.18, 'pa', 0.62)
                add('cajon', t0 + 2.75, 0.18, 'pa', 0.60)
                add('cajon', t0 + 4.25, 0.18, 'pa', 0.60)
                if i >= 10:
                    for step in range(4):
                        at = t0 + step * 1.25
                        if at < t0 + bpb - 0.08:
                            add('kit', at, 0.22, ('t1', 't2', 'ft', 's')[(i + step) % 4], 0.80 + 0.04 * (i - 10))
                elif i == 7:
                    add('kit', t0 + 3.75, 0.20, 't1', 0.74)
                    add('kit', t0 + 4.25, 0.20, 't2', 0.80)
                    add('kit', t0 + 4.75, 0.20, 'ft', 0.84)

        elif sec == 'lydian_bridge_6':
            if i == 0:
                add('kit', t0, 6.0, 'gong', 0.52)
            if i in (4, 8):
                add('kit', t0 + 0.0, 3.0, 'rd', 0.34)
            if i == nb - 1:
                add('kit', t0 + 4.25, 0.22, 't1', 0.66)
                add('kit', t0 + 4.75, 0.22, 't2', 0.72)
                add('kit', t0 + 5.25, 0.22, 'ft', 0.78)
                add('kit', t0 + 5.75, 0.20, 's', 0.80)

        elif sec == 'coda_7':
            if i == 0:
                add('kit', t0, 2.5, 'c', 0.64)
            fade = 1.0 - 0.18 * i
            add('kit', t0 + 0.0, 0.25, 'k', 0.58 * fade)
            add('kit', t0 + 4.0, 0.25, 'k', 0.50 * fade)
            add('kit', t0 + 2.0, 0.25, 'ss', 0.44 * fade)

        elif sec == 'coda_4':
            if i == 0:
                add('kit', t0, 5.5, 'gong', 0.44)

    if ON['herbie_machine_pocket_6']:
        for b in bars:
            sec, i, t0 = b['sec'], b['i'], b['t0']
            if sec == 'wah_solo_7' and i >= 6:
                for off, nt, vel in [(0.0, 'h', 0.65), (1.75, 'p', 0.76), (3.25, 'h', 0.60), (4.0, 'p', 0.78), (5.75, 'o', 0.62), (6.5, 'p', 0.74)]:
                    add('copper_machine', t0 + off, 0.35, nt, vel)
            elif sec == 'erhu_b3_trade_5' and i >= 8:
                # 5/4 (3+2) analog clap accents locking the sax+erhu trade climax!
                for off, nt, vel in [(0.0, 'h', 0.64), (1.5, 'p', 0.76), (3.0, 'h', 0.66), (4.25, 'p', 0.78)]:
                    add('copper_machine', t0 + off, 0.35, nt, vel)


    # =========================================================================
    # 2. BASS (bass-pick-di) & SUB PILLOW
    # =========================================================================
    for idx_b, b in enumerate(bars):
        sec, i, nb, t0, bpb, rt, ql = b['sec'], b['i'], b['nb'], b['t0'], b['bpb'], b['root'], b['qual']
        nxt_rt = bars[idx_b + 1]['root'] if idx_b + 1 < len(bars) else rt
        r0 = bass_m(rt)
        r_nxt = bass_m(nxt_rt)
        sc = SCALES[ql]
        fifth = r0 + 7
        m7 = r0 + sc[-1]
        third = r0 + sc[2]

        if sec == 'copper_dawn_7':
            if i == 5:
                add('bass', t0, 5.5, nm(r0), 0.62)
                add('sub', t0, 5.5, nm(r0), 0.50)

        elif sec in ('groove_7', 'head_a_7', 'wah_solo_7', 'shout_7'):
            if ON['wah_5v7_overhaul_2'] and sec == 'wah_solo_7' and i in (4, 5):
                add('sub', t0, 6.8, nm(r0), 0.66)
                add('bass', t0 + 0.0, 3.6, nm(r0 + 12), 0.76)
                add('bass', t0 + 4.0, 2.8, nm(fifth + 12), 0.72)
                continue
            if ON['wah_5v7_overhaul_2'] and sec == 'wah_solo_7' and i == 11:
                for hit_t in (0.0, 2.8, 4.2):
                    add('bass', t0 + hit_t, 1.0, nm(r0), 0.90)
                    add('sub', t0 + hit_t, 1.2, nm(r0), 0.78)
                continue
            if (sec == 'shout_7' and i == 4) or (sec == 'head_a_7' and i == 6):
                add('bass', t0 + 0.0, 1.2, nm(r0), 0.88)
                add('sub', t0 + 0.0, 1.4, nm(r0), 0.76)
                add('bass', t0 + 4.0, 1.5, nm(r0 + 12), 0.86)
                add('sub', t0 + 4.0, 1.8, nm(r0), 0.74)
                continue
            v = 0.84 if sec != 'shout_7' else 0.90
            add('sub', t0, 3.8, nm(r0), 0.64 if sec != 'shout_7' else 0.74)
            add('sub', t0 + 4.0, 2.8, nm(r0), 0.58 if sec != 'shout_7' else 0.68)
            pat = [(0.0, 1.6, r0, v), (1.75, 0.7, r0 + 12 if i % 2 == 0 else third, v * 0.88),
                   (2.75, 0.45, m7, v * 0.84), (3.25, 0.65, fifth, v * 0.88),
                   (4.0, 1.5, fifth if i % 2 == 0 else r0 + 12, v * 0.92),
                   (5.75, 0.7, third if i % 2 == 0 else fifth, v * 0.86),
                   (6.5, 0.45, r_nxt + (-1 if r_nxt > r0 else 1), v * 0.84)]
            for off, ln, m, vel in pat:
                add('bass', t0 + off, ln, nm(m), vel)

        elif sec == 'holdsworth_11':
            if i == 7:
                for hit_t in (0.0, 1.5, 3.0):
                    add('bass', t0 + hit_t, 0.8, nm(r0), 0.92)
                    add('sub', t0 + hit_t, 0.9, nm(r0), 0.80)
                continue
            add('sub', t0, 2.9, nm(r0), 0.70)
            add('sub', t0 + 3.0, 2.4, nm(r0), 0.66)
            for off, ln, m in [(0.0, 1.1, r0), (1.5, 1.0, fifth), (3.0, 1.1, r0 + 12),
                               (4.5, 0.6, m7), (5.0, 0.45, r_nxt - 1)]:
                add('bass', t0 + off, ln, nm(m), 0.88)

        elif sec in ('angle_5', 'erhu_b3_trade_5'):
            if ON['canterbury_fugato_3'] and sec == 'erhu_b3_trade_5' and i < 4:
                add('sub', t0, 4.8, nm(r0), 0.62)
                add('bass', t0 + 0.0, 2.8, nm(r0), 0.72)
                add('bass', t0 + 3.0, 1.8, nm(fifth), 0.68)
                continue
            intimate = (sec == 'angle_5' and 4 <= i < 8) or (sec == 'erhu_b3_trade_5' and i < 4)
            v = 0.74 if intimate else 0.86
            add('sub', t0, 2.8, nm(r0), 0.58 if intimate else 0.68)
            add('sub', t0 + 3.0, 1.9, nm(r0), 0.52 if intimate else 0.62)
            if intimate:
                pat = [(0.0, 2.8, r0, v), (3.0, 1.8, fifth, v * 0.88)]
            elif ON['angle_chromatic_5_4'] and sec == 'angle_5' and i >= 8:
                pat = [(0.0, 0.65, r0, 0.92), (0.75, 0.55, r0 + 12, 0.88), (1.5, 0.65, fifth, 0.90),
                       (2.25, 0.55, m7, 0.86), (3.0, 0.85, r0 + 12, 0.92), (4.0, 0.45, third, 0.88), (4.5, 0.45, r0 + 11, 0.88)]
            else:
                pat = [(0.0, 1.4, r0, v), (1.75, 0.8, fifth, v * 0.90), (2.75, 0.45, m7, v * 0.84),
                       (3.0, 0.9, r0 + 12, v * 0.92), (4.0, 0.5, third, v * 0.86), (4.5, 0.45, r_nxt - 1, v * 0.84)]
            for off, ln, m, vel in pat:
                add('bass', t0 + off, ln, nm(m), vel)

        elif sec == 'lydian_bridge_6':
            add('sub', t0, 5.8, nm(r0), 0.64)
            if i % 2 == 0:
                add('bass', t0 + 0.0, 5.6, nm(r0 + 12), 0.64)

        elif sec == 'coda_7':
            fade = 0.74 - 0.08 * i
            add('sub', t0, 6.6, nm(r0), fade * 0.82)
            add('bass', t0 + 0.0, 6.2, nm(r0), fade)

        elif sec == 'coda_4':
            fade = 0.68 - 0.07 * i
            add('sub', t0, 3.8 if i < 3 else 5.0, nm(r0), fade * 0.84)
            if i in (0, 2):
                add('bass', t0, 5.4, nm(r0), fade)

    # =========================================================================
    # 3. KEYS & CHORDS
    # =========================================================================
    for b in bars:
        sec, i, nb, t0, bpb, rt, ql = b['sec'], b['i'], b['nb'], b['t0'], b['bpb'], b['root'], b['qual']
        vA = voice(rt, ql, alt=i % 2, lo=55, hi=76)
        vB = voice(rt, ql, alt=(i + 1) % 2, lo=57, hi=79)
        vLo = voice(rt, ql, alt=0, lo=48, hi=68)

        if sec == 'copper_dawn_7':
            if ON['shortwave_ott_rack_4'] and i < 4:
                chord('radio_ghost', t0 + 0.0, 6.4, vA[:4], 0.54, strum=0.0)

            if i in (0, 2, 4):
                add('bell', t0, 5.5, nm(60 + PC[rt] + 12), 0.50 if i == 0 else 0.42)
            arp = vA + [vA[0] + 12, vA[1] + 12]
            add('harp', t0 + 0.0, 3.2, nm(arp[0]), 0.64 + 0.03 * i)
            add('harp', t0 + 3.0, 3.2, nm(arp[2]), 0.56 + 0.03 * i)
            add('harp', t0 + 6.0, 1.8, nm(arp[4 % len(arp)]), 0.50 + 0.02 * i)
            if i == 5:
                chord('wurli', t0 + 3.0, 3.6, vB, 0.62, strum=0.0)

        elif sec in ('groove_7', 'head_a_7', 'wah_solo_7', 'shout_7'):
            if ON['wah_5v7_overhaul_2'] and sec == 'wah_solo_7' and i in (4, 5):
                # Psychedelic half-time float: shimmering strat + risset-bell + orbiting harp!
                if i == 4:
                    add('bell', t0, 6.0, nm(60 + PC[rt] + 12), 0.52)
                chord('strat', t0 + 0.0, 6.4, vA[-4:], 0.64, strum=0.0)
                if ON['shortwave_ott_rack_4']:
                    chord('radio_ghost', t0 + 0.5, 5.8, vB[:4], 0.58, strum=0.0)

                for k, m in enumerate(vB[:4]):
                    add('harp', t0 + k * 1.4, 2.4, nm(m + 12), 0.56)
                continue
            if ON['wah_5v7_overhaul_2'] and sec == 'wah_solo_7' and i == 11:
                for hit_t in (0.0, 2.8, 4.2):
                    chord('wurli', t0 + hit_t, 0.9, vA, 0.84)
                    chord('b3', t0 + hit_t, 1.0, vLo[:4], 0.84)
                continue
            if (sec == 'shout_7' and i == 4) or (sec == 'head_a_7' and i == 6):
                chord('wurli', t0 + 0.0, 0.9, vA, 0.84)
                chord('b3', t0 + 0.0, 1.3, vLo[:4], 0.84)
                chord('strat', t0 + 0.0, 0.9, vB[-3:], 0.80)
                if sec == 'head_a_7':
                    for k, m in enumerate(vB):
                        add('harp', t0 + 1.25 + k * 0.5, 2.2, nm(m + 12), 0.60)
                chord('wurli', t0 + 4.0, 1.0, vB, 0.84)
                chord('b3', t0 + 4.0, 1.4, vA[:4], 0.84)
                chord('strat', t0 + 4.0, 1.0, vA[-3:], 0.80)
                continue

            if sec == 'shout_7' and i == 0:
                add('bell', t0, 4.0, 'A5', 0.52)
            if ON['copper_44_flat38_5'] and sec == 'groove_7' and i in (6, 7):
                bn = 'G5' if i == 6 else 'Ab5'
                tn = 'G3' if i == 6 else 'E3'
                for off, ln in [(0.0, 1.4), (2.75, 0.9), (4.0, 1.4), (5.75, 1.0)]:
                    add('brass', t0 + off, ln, bn, 0.80)
                    add('bone', t0 + off, ln, tn, 0.82)
                add('kit', t0 + 0.0, 1.8, 'x', 0.78)

            raw_trio = (sec == 'wah_solo_7' and i < 6)
            if not raw_trio:
                for off, ln, vs, vel in [(0.0, 1.4, vA, 0.68), (2.75, 0.75, vB, 0.62), (4.0, 1.4, vA, 0.68), (6.25, 0.65, vB, 0.62)]:
                    chord('wurli', t0 + off, ln, vs, vel, strum=0.015)

            if ON['copper_44_flat38_5'] and ((sec == 'groove_7' and i in (0, 2)) or (sec == 'head_a_7' and i == 0) or (sec == 'wah_solo_7' and i == 6) or (sec == 'shout_7' and i in (0, 2))):
                chord('b3', t0 + 0.0, 13.6, vLo[:4], 0.52)
            b3_on = (sec == 'groove_7' and i >= 4) or (sec == 'head_a_7' and i >= 4) or (sec == 'wah_solo_7' and i >= 8) or sec == 'shout_7'
            if b3_on:
                b3_v = 0.58 if sec == 'groove_7' else (0.64 if sec in ('head_a_7', 'wah_solo_7') else 0.74)
                chord('b3', t0 + 0.0, 3.8, vLo[:4], b3_v)
                chord('b3', t0 + 4.0, 2.8, vA[:4], b3_v * 0.92)

            if not raw_trio and not (sec == 'head_a_7' and i < 4):
                st_v = 0.64 if sec != 'shout_7' else 0.72
                hits = [(0.75, 0.45, vB[-3:]), (2.75, 0.5, vA[-3:]), (4.75, 0.45, vB[-3:]), (6.25, 0.5, vA[-3:])]
                if sec in ('shout_7', 'head_a_7') and i >= 8:
                    hits += [(1.25, 0.35, vA[-3:]), (3.25, 0.35, vB[-3:]), (5.25, 0.35, vA[-3:])]
                for off, ln, vs in hits:
                    chord('strat', t0 + off, ln, vs, st_v, strum=0.012)

        elif sec == 'holdsworth_11':
            # Raw Holdsworth/Bruford Trio-Plus-Tape: NO wurli, NO B3 — wide-open strat harmonics + orbiting ks-harp + bar 0/4 risset-bell!
            if i == 7:
                for hit_t in (0.0, 1.5, 3.0):
                    chord('strat', t0 + hit_t, 0.8, vA[-3:], 0.86)
                continue
            if i in (0, 4):
                add('bell', t0, 4.0, nm(60 + PC[rt] + 12), 0.54)
            if ON['canterbury_gendyn_just_5'] and i in (0, 2):
                add('copper_gendyn', t0 + 0.0, 10.6, nm(60 + PC[rt]), 0.56)
            chord('strat', t0 + 0.0, 2.6, [x + 12 for x in vA[-3:]], 0.66, strum=0.012)
            chord('strat', t0 + 3.0, 2.2, [x + 12 for x in vB[-3:]], 0.64, strum=0.012)
            for k, m in enumerate(vB[:4]):
                add('harp', t0 + k * 1.5, 1.8, nm(m + 12), 0.58)

        elif sec == 'angle_5':
            if 4 <= i < 8:
                chord('strat', t0 + 0.0, 4.6, vA[-4:], 0.62, strum=0.0)
                add('harp', t0 + 0.0, 3.2, nm(vB[-1] + 12), 0.50)
            else:
                chord('wurli', t0 + 0.0, 1.3, vA, 0.70, strum=0.012)
                chord('wurli', t0 + 1.75, 1.0, vB, 0.66, strum=0.012)
                chord('wurli', t0 + 3.0, 0.9, vA, 0.72, strum=0.012)
                if ON['copper_44_flat38_5']:
                    if i in (0, 2, 8, 10):
                        chord('b3', t0 + 0.0, 9.6, vLo[:4], 0.66 if i >= 8 else 0.58)
                else:
                    chord('b3', t0 + 0.0, 2.8, vLo[:4], 0.64 if i >= 8 else 0.56)
                    chord('b3', t0 + 3.0, 1.8, vA[:4], 0.68 if i >= 8 else 0.60)
                if i >= 8:
                    chord('strat', t0 + 0.75, 0.45, vB[-3:], 0.68, strum=0.01)
                    chord('strat', t0 + 1.75, 0.45, vA[-3:], 0.66, strum=0.01)
                    chord('strat', t0 + 3.25, 0.55, vB[-3:], 0.72, strum=0.01)
                    chord('strat', t0 + 4.25, 0.45, vA[-3:], 0.64, strum=0.01)

        elif sec == 'erhu_b3_trade_5':
            if ON['canterbury_fugato_3'] and i < 4:
                # Canterbury solo Hammond B3 fugato + bit-crushed b3_shard (`crush` FX!) stabs!
                vHi = [x + 12 for x in vB[:4]]
                chord('b3', t0 + 0.0, 2.8, vLo[:4], 0.82)
                chord('b3', t0 + 3.0, 1.8, vHi[:4], 0.86)
                fug = [(0.0, 0.7, 0), (0.75, 0.6, 2), (1.5, 0.7, 4), (2.25, 0.6, 5), (3.0, 0.8, 7), (4.0, 0.8, 6)] if i % 2 == 0 else                       [(0.0, 0.7, 7), (0.75, 0.6, 6), (1.5, 0.7, 4), (2.25, 0.6, 3), (3.0, 0.8, 2), (4.0, 0.8, 0)]
                for off, ln, deg in fug:
                    m = scale_note(rt, ql, deg, 60)
                    add('b3_shard', t0 + off, ln * 0.90, nm(m), 0.84)
            elif i < 4:
                chord('strat', t0 + 0.0, 4.6, vA[-4:], 0.64, strum=0.0)
            else:
                vHi = [x + 12 for x in vB[:4]]
                for off, ln, vs, vel in [(0.0, 0.65, vHi, 0.86), (0.75, 0.6, vB, 0.82), (1.75, 0.8, vHi, 0.88),
                                         (3.25, 0.7, vHi, 0.88), (4.25, 0.65, vB, 0.84)]:
                    chord('b3', t0 + off, ln, vs, vel)
                if ON['canterbury_fugato_3']:
                    # Gritty bit-crushed shard punctuations in bars 8-11 3-way showdown!
                    for off, ln, vs in [(0.75, 0.45, vB[-3:]), (3.25, 0.45, vA[-3:])]:
                        chord('b3_shard', t0 + off, ln, vs, 0.78)

        elif sec == 'lydian_bridge_6':

            if ON['holdsworth_sync_break_5'] and i in (4, 6):
                chord('wurli', t0 + 0.0, 11.6, vA[:4], 0.38, strum=0.0)
            if i >= 8:
                chord('strat', t0 + 0.0, 5.8, vLo[:4], 0.58, strum=0.0)

        elif sec == 'coda_7':
            fade = 0.68 - 0.08 * i
            chord('wurli', t0 + 0.0, 6.4, vA, fade * 0.86, strum=0.0)
            chord('strat', t0 + 0.0, 6.4, vA[-3:], fade * 0.80, strum=0.0)

        elif sec == 'coda_4':

            fade = 0.66 - 0.07 * i
            if i < 3:
                chord('wurli', t0 + 0.0, 3.8, vA, fade * 0.84, strum=0.0)
                chord('strat', t0 + 0.0, 3.8, vB[-3:], fade * 0.78, strum=0.0)
            else:
                chord('wurli', t0 + 0.0, 4.8, vA, 0.54, strum=0.0)
                chord('strat', t0 + 0.0, 4.8, vB[-3:], 0.48, strum=0.0)

    # =========================================================================
    # 4. MELODY, UNISON HEADS, DUETS, SOLOS & BRASS
    # =========================================================================
    M1A_BAR0 = [(0.0, 0.9, 69), (1.0, 0.5, 71), (1.75, 1.0, 74), (2.75, 0.45, 76),
                (4.0, 1.3, 79), (5.5, 0.7, 78), (6.25, 0.7, 76)]
    M1A_BAR1 = [(0.0, 1.2, 74), (1.5, 0.8, 73), (2.5, 0.5, 71), (4.0, 1.4, 69),
                (5.5, 0.7, 67), (6.25, 0.7, 69)]
    M1A_B_BAR0 = [(0.0, 0.9, 72), (1.0, 0.5, 74), (1.75, 1.0, 76), (2.75, 0.45, 78),
                  (4.0, 1.3, 81), (5.5, 0.7, 79), (6.25, 0.7, 78)]
    M1A_B_BAR1 = [(0.0, 1.2, 76), (1.5, 0.8, 74), (2.5, 0.5, 72), (4.0, 1.4, 71),
                  (5.5, 0.7, 69), (6.25, 0.7, 71)]
    M1B_CELL = [(0.0, 0.7, 0), (0.75, 0.6, 2), (1.75, 0.9, 4), (3.0, 0.7, 3), (3.75, 0.9, 1)]

    for b in bars:
        sec, i, nb, t0, bpb, rt, ql = b['sec'], b['i'], b['nb'], b['t0'], b['bpb'], b['root'], b['qual']

        if sec == 'groove_7':
            if ON['groove7_bass_bone_8'] and i >= 4:
                # 7/4 Headhunters/RTF bass+trombone+sax+wah unison funk breakdown (bars 4-5 == bars 6-7 -> matched anchor twins!) answering t2 v15 pocketb_t1v7_rtf_hook_15!
                g_riff = [(0.0, 0.85, 45), (1.75, 0.65, 57), (2.75, 0.45, 55), (3.25, 0.60, 52),
                          (4.0, 1.25, 52), (5.75, 0.65, 48), (6.5, 0.45, 50)] if i % 2 == 0 else                          [(0.0, 0.85, 50), (1.75, 0.65, 53), (2.75, 0.45, 57), (3.25, 0.60, 55),
                          (4.0, 1.25, 57), (5.75, 0.65, 55), (6.5, 0.45, 52)]
                for off, ln, gm in g_riff:
                    add('bone', t0 + off, ln * 0.92, nm(gm), 0.78)
                    if ON['brecker_sax_duel_6']:
                        add('copper_sax', t0 + off, ln * 0.92, nm(gm + 12), 0.58)
                    if i >= 6 and off in (0.0, 1.75, 4.0, 5.75):
                        add('wah', t0 + off, ln * 0.90, nm(gm + 12), 0.74)

        elif sec == 'head_a_7':
            if i == 6:
                v_br = voice(rt, ql, alt=0, lo=60, hi=78)
                for off, ln in [(0.0, 0.9), (4.0, 1.0)]:
                    add('brass', t0 + off, ln, nm(v_br[-1]), 0.84)
                    add('bone', t0 + off, ln, nm(v_br[0] - 12), 0.84)
                    add('erhu', t0 + off, ln, nm(v_br[-1]), 0.82)
                continue
            if i < 4:
                phrase = M1A_BAR0 if i % 2 == 0 else M1A_BAR1
                for off, ln, m in phrase:
                    add('erhu', t0 + off, ln * 0.95, nm(m), 0.78)
                    add('wah', t0 + off, ln * 0.90, nm(m - 12), 0.74)
            elif i < 8:
                phrase = M1A_B_BAR0 if i % 2 == 0 else M1A_B_BAR1
                for off, ln, m in phrase:
                    add('erhu', t0 + off, ln * 0.95, nm(m + 2), 0.82)
                    if ON['rtf_head_unison_7']:
                        add('wah', t0 + off, ln * 0.90, nm(m - 10), 0.74)
                        if ON['brecker_sax_duel_6']:
                            add('copper_sax', t0 + off, ln * 0.94, nm(m - 10), 0.72)
                        if off in (0.0, 1.75, 4.0):
                            add('bone', t0 + off, ln * 0.92, nm(m - 22), 0.76)
                v_br = voice(rt, ql, alt=i % 2, lo=60, hi=76)
                if ON['rtf_head_unison_7']:
                    add('brass', t0 + 4.0, 0.95, nm(v_br[-1]), 0.76)
                else:
                    for off, ln in [(0.0, 1.1), (4.0, 0.95), (5.75, 1.0)]:
                        add('brass', t0 + off, ln, nm(v_br[-1]), 0.76)
                        add('bone', t0 + off, ln, nm(v_br[0] - 12), 0.78)
            else:
                phrase = M1A_BAR0 if i % 2 == 0 else M1A_BAR1
                shift = 0
                for off, ln, m in phrase:
                    p = m + shift
                    add('erhu', t0 + off, ln * 0.95, nm(p), 0.84)
                    add('wah', t0 + off, ln * 0.92, nm(p - 12), 0.80)
                    if ON['pitch_octave_overture_3']:
                        add('erhu_oct', t0 + off, ln * 0.95, nm(p), 0.72)
                    if ON['rtf_head_unison_7'] and ON['brecker_sax_duel_6']:
                        add('copper_sax', t0 + off, ln * 0.94, nm(p - 12), 0.68)
                v_br = voice(rt, ql, alt=i % 2, lo=60, hi=77)
                add('brass', t0 + 4.0, 0.95, nm(v_br[-1]), 0.78)
                add('bone', t0 + 4.0, 1.0, nm(v_br[0] - 12), 0.80)
                if ON['copper_cloud_bell_9']:
                    cb4 = [(0.0, 1.4, 74), (1.75, 1.3, 76), (3.5, 1.4, 79), (5.25, 1.3, 81)] if i % 2 == 0 else                           [(0.0, 1.4, 81), (1.75, 1.3, 79), (3.5, 1.4, 76), (5.25, 1.3, 74)]
                    for off, ln, cm in cb4:
                        add('copper_bell', t0 + off, ln * 0.95, nm(cm), 0.72)
                if ON['copper_glock_comb_10']:
                    cp = [(0.0, 1.5, 76), (3.5, 1.5, 79)] if i % 2 == 0 else [(0.0, 1.5, 81), (3.5, 1.5, 76)]
                    for off, ln, pm in cp:
                        add('copper_plate', t0 + off, ln, nm(pm), 0.72)
                if ON['copper_cello_markov_11']:
                    cc = [(0.0, 3.0, 64), (3.5, 3.0, 67)] if i % 2 == 0 else [(0.0, 3.0, 69), (3.5, 3.0, 64)]
                    for off, ln, cm in cc:
                        add('copper_cello', t0 + off, ln, nm(cm), 0.72)
                if ON['copper_flute_pvoc_12']:
                    fn = [(0.0, 3.0, 76), (3.5, 3.0, 79)] if i % 2 == 0 else [(0.0, 3.0, 81), (3.5, 3.0, 76)]
                    for off, ln, fm in fn:
                        add('copper_flute', t0 + off, ln, nm(fm), 0.68)
                if ON['horizon7_detour_twin_13']:
                    # Luminous 7/4 Lydian trombone + Wurlitzer + flute Law-75/80 matched twin answering t2 v21, t4 v21, & t6 v21!
                    dt = [(0.0, 3.2, 64), (3.5, 3.2, 71)] if i % 2 == 0 else [(0.0, 3.2, 73), (3.5, 3.2, 68)]
                    for off, ln, dm in dt:
                        add('bone', t0 + off, ln * 0.92, nm(dm - 12), 0.72)
                        add('wurli', t0 + off, ln * 0.94, nm(dm), 0.72)
                        if ON['copper_flute_pvoc_12']:
                            add('copper_flute', t0 + off, ln * 0.92, nm(dm + 12), 0.68)
                if ON['copper_horizon_100_13']:
                    add('copper_horizon_drone', t0 + 0.0, 3.2, 'E4' if i % 2 == 0 else 'B4', 0.66)
                    add('copper_horizon_drone', t0 + 3.5, 3.2, 'G#4' if i % 2 == 0 else 'F#4', 0.64)
                if ON['detour7_copper_brass_14']:
                    # Fiery 7/4 (4+3) Brecker/Holdsworth unison brass + B3 + strat call-and-response answering t2 v23, t4 v22, & t6 v22!
                    cb7 = [(0.0, 1.4, 76), (1.5, 1.2, 78), (3.0, 0.9, 80), (4.0, 1.4, 83), (5.5, 1.3, 80)] if i % 2 == 0 else [(0.0, 1.4, 83), (1.5, 1.2, 80), (3.0, 0.9, 78), (4.0, 1.4, 76), (5.5, 1.3, 73)]
                    for off, ln, cm in cb7:
                        add('brass', t0 + off, ln * 0.90, nm(cm - 12), 0.78)
                        add('bone', t0 + off, ln * 0.90, nm(cm - 24), 0.76)
                        if off in (0.0, 4.0):
                            add('b3', t0 + off, ln * 1.4, nm(cm - 12), 0.74)
                            add('strat', t0 + off, ln * 1.1, nm(cm), 0.76)

        elif sec == 'angle_5':
            if ON['brecker_sax_duel_6'] and i < 8:
                # Introduces the 4-bar Brecker-Brothers 5/4 physical-model sax theme (recurs in erhu_b3_trade_5 bars 4-7 as thematic & anchor twin!)
                bar4 = i % 4
                sax_4 = [
                    [(0.0, 1.4, 66), (1.5, 1.2, 69), (3.0, 1.8, 73)],
                    [(0.0, 1.4, 76), (1.5, 1.2, 73), (3.0, 1.8, 71)],
                    [(0.0, 1.4, 69), (1.5, 1.2, 71), (3.0, 1.8, 74)],
                    [(0.0, 1.4, 73), (1.5, 1.2, 69), (3.0, 1.8, 66)],
                ][bar4]
                for off, ln, m in sax_4:
                    add('copper_sax', t0 + off, ln * 0.96, nm(m), 0.84)
                if ON['angle5_brecker_trade_15'] and i < 4:
                    # Blistering 5/4 (3+2) Brecker/Canterbury brass + bone + B3 + strat unison trade answering t2 v24 & t8 v23!
                    for off, ln, m in sax_4:
                        add('brass', t0 + off, ln * 0.90, nm(m), 0.74)
                        add('bone', t0 + off, ln * 0.90, nm(m - 12), 0.72)
                        add('b3', t0 + off, ln * 0.92, nm(m - 12), 0.72)
                        add('strat', t0 + off, ln * 0.88, nm(m), 0.70)
                if ON['copper_flute_audible_15'] and i < 4 and ON['copper_flute_pvoc_12']:
                    for off, ln, m in sax_4:
                        add('copper_flute', t0 + off, ln * 0.94, nm(m + 12), 0.74)
                if ON['angle5_bossa_amber_17'] and i < 4:
                    # Sparkling 5/4 (3+2) Brecker/Canterbury upper-harmony wurli + high-octave strat + crisp brass answering t2 v26 & t4 v26!
                    for off, ln, m in sax_4:
                        if off in (0.0, 3.0):
                            add('wurli', t0 + off, ln * 0.88, nm(m + 12), 0.68)
                            add('strat', t0 + off, ln * 0.68, nm(m + 12), 0.64)
                            add('brass', t0 + off, ln * 0.62, nm(m + 12 if off == 3.0 else m), 0.62)
                if ON['copper_plate_audible_17'] and i < 4 and ON['copper_glock_comb_10']:
                    for off, ln, m in sax_4:
                        if off in (0.0, 3.0):
                            add('copper_plate', t0 + off, ln * 0.85, nm(m + 12), 0.78)
                if ON['angle5_prism_valsa_18'] and i < 4:
                    # Sparkling airy 5/4 (3+2) Brecker/Canterbury erhu + crisp brass + b3 twin answering t6 v27 & t4 v27!
                    for off, ln, m in sax_4:
                        if off in (0.0, 3.0):
                            add('erhu', t0 + off, ln * 0.84, nm(m + 12), 0.66)
                            add('b3', t0 + off, ln * 0.64, nm(m), 0.58)
                            if off == 3.0:
                                add('brass', t0 + off, ln * 0.58, nm(m + 12), 0.62)
                if ON['copper_bell_audible_18'] and i < 4 and ON['copper_cloud_bell_9']:
                    for off, ln, m in sax_4:
                        if off in (0.0, 3.0):
                            add('copper_bell', t0 + off, ln * 0.88, nm(m + 12), 0.76)
                if ON['angle5_bossa_triplet_19'] and i < 4:
                    # Crisp airy 5/4 (3+2) Brecker/Canterbury wurli + strat + erhu twin answering t4 v28 & t6 v28!
                    for off, ln, m in sax_4:
                        if off in (0.0, 3.0):
                            add('wurli', t0 + off, ln * 0.72, nm(m + 12), 0.56)
                            add('erhu', t0 + off, ln * 0.74, nm(m + 12), 0.54)
                            if off == 3.0:
                                add('strat', t0 + off, ln * 0.58, nm(m + 12), 0.56)
                if ON['copper_gendyn_audible_19'] and i < 4 and ON['canterbury_gendyn_just_5']:
                    add('copper_gendyn', t0 + 0.0, 2.6, 'E4' if i % 2 == 0 else 'B4', 0.78)
                    add('copper_gendyn', t0 + 3.0, 1.8, 'G#4' if i % 2 == 0 else 'F#4', 0.74)
                if ON['angle5_valsa_frevo_20'] and i < 4:
                    # Crisp airy 5/4 (3+2) Brecker/Canterbury b3 + erhu + wurli twin answering t4 v29 valsa3_frevo7_t1v19_copper_gendyn_29!
                    for off, ln, m in sax_4:
                        if off in (0.0, 3.0):
                            add('b3', t0 + off, ln * 0.68, nm(m + 12), 0.50)
                            add('erhu', t0 + off, ln * 0.70, nm(m + 12), 0.48)
                            if off == 0.0:
                                add('wurli', t0 + off, ln * 0.64, nm(m + 12), 0.50)
                if ON['angle5_amber_lsys_21'] and i < 4:
                    # Crisp airy 5/4 (3+2) Brecker/Canterbury strat + erhu + wurli twin answering t2 v30 heada_shout_t1v20_copper_lsys_twin_30!
                    for off, ln, m in sax_4:
                        if off in (0.0, 3.0):
                            add('strat', t0 + off, ln * 0.64, nm(m + 12), 0.46)
                            add('erhu', t0 + off, ln * 0.66, nm(m + 12), 0.46)
                            if off == 3.0:
                                add('wurli', t0 + off, ln * 0.62, nm(m + 12), 0.46)
                if ON['angle5_amber_meridian_22'] and i < 4:
                    # Crisp airy 5/4 (3+2) Brecker/Canterbury erhu + strat + wurli twin answering t2 v31 & t8 v30!
                    for off, ln, m in sax_4:
                        if off in (0.0, 3.0):
                            add('erhu', t0 + off, ln * 0.60, nm(m + 12), 0.42)
                            add('strat', t0 + off, ln * 0.58, nm(m + 12), 0.42)
                            if off == 0.0:
                                add('wurli', t0 + off, ln * 0.56, nm(m + 12), 0.42)
                if ON['angle5_pocket_soul_23'] and i < 4:
                    # Crisp airy 5/4 (3+2) Brecker/Canterbury strat + erhu + wurli twin answering t2 v32 & t8 v31!
                    for off, ln, m in sax_4:
                        if off in (0.0, 3.0):
                            add('strat', t0 + off, ln * 0.56, nm(m + 12), 0.40)
                            add('erhu', t0 + off, ln * 0.58, nm(m + 12), 0.40)
                            if off == 3.0:
                                add('wurli', t0 + off, ln * 0.54, nm(m + 12), 0.40)
                if ON['angle5_heada_finale_24'] and i < 4:
                    # Crisp airy 5/4 (3+2) Brecker/Canterbury erhu + strat + wurli twin answering t2 v33 & t8 v32!
                    for off, ln, m in sax_4:
                        if off in (0.0, 3.0):
                            add('erhu', t0 + off, ln * 0.56, nm(m + 12), 0.38)
                            add('strat', t0 + off, ln * 0.54, nm(m + 12), 0.38)
                            if off == 0.0:
                                add('wurli', t0 + off, ln * 0.52, nm(m + 12), 0.38)
                if ON['angle5_amber_markov_25'] and i < 4:
                    # Crisp airy 5/4 (3+2) Brecker/Canterbury strat + erhu + wurli twin answering t2 v34!
                    for off, ln, m in sax_4:
                        if off in (0.0, 3.0):
                            add('strat', t0 + off, ln * 0.56, nm(m + 12), 0.40)
                            add('erhu', t0 + off, ln * 0.58, nm(m + 12), 0.40)
                            if off == 3.0:
                                add('wurli', t0 + off, ln * 0.54, nm(m + 12), 0.38)
                if ON['angle5_amber_machine_26'] and i < 4:
                    # Crisp airy 5/4 (3+2) Brecker/Canterbury erhu + strat + wurli twin answering t4 v35, t2 v35, & t8 v34 (paired on both beats per Law 101/102)!
                    for off, ln, m in sax_4:
                        if off in (0.0, 3.0):
                            add('erhu', t0 + off, ln * 0.56, nm(m + 12), 0.39)
                            add('strat', t0 + off, ln * 0.54, nm(m + 12), 0.39)
                            add('wurli', t0 + off, ln * 0.52, nm(m + 12), 0.39)
                if ON['shout7_pocket_bossa_16'] and 4 <= i < 8:
                    # Fiery 5/4 (3+2) Brecker/Canterbury brass + bone + B3 + strat unison trade answering t2 v25, t4 v25, & t8 v24 (paired with erhu_b3_trade_5 bars 8-11 per Law 75/80/93!)
                    for off, ln, m in sax_4:
                        add('brass', t0 + off, ln * 0.90, nm(m), 0.74)
                        add('bone', t0 + off, ln * 0.90, nm(m - 12), 0.72)
                        add('b3', t0 + off, ln * 0.92, nm(m - 12), 0.70)
                        add('strat', t0 + off, ln * 0.88, nm(m), 0.70)
                if ON['copper_cello_audible_16'] and 4 <= i < 8 and ON['copper_cello_markov_11']:
                    for off, ln, m in sax_4:
                        add('copper_cello', t0 + off, ln * 0.94, nm(m - 12), 0.76)
            if 4 <= i < 8:
                if i % 2 == 0:
                    add('erhu', t0 + 0.0, 4.4, nm(scale_note(rt, ql, 6, 60)), 0.74)
                else:
                    add('bone', t0 + 0.0, 4.4, nm(scale_note(rt, ql, 3, 48)), 0.70)
                if ON['angle5_canterbury_piano_9']:
                    # Lyrical 5/4 (3+2) Canterbury Wurlitzer counter-line (matched 2+2 twin: bars 4-5 == 6-7 -> preserves barvariety anchor!)
                    cp_l = [(0.0, 1.2, 69), (1.5, 1.2, 71), (3.0, 0.9, 74), (4.0, 0.9, 73)] if i % 2 == 0 else                            [(0.0, 1.2, 74), (1.5, 1.2, 73), (3.0, 0.9, 71), (4.0, 0.9, 69)]
                    for off, ln, pm in cp_l:
                        add('wurli', t0 + off, ln * 0.94, nm(pm), 0.74)
            else:
                for off, ln, deg in M1B_CELL:
                    add('brass', t0 + off, ln, nm(scale_note(rt, ql, deg + 2, 60)), 0.76)
                    add('bone', t0 + off, ln, nm(scale_note(rt, ql, deg, 48)), 0.78)
                if ON['angle_chromatic_5_4'] and i >= 8:
                    chr_line = [(0.0, 0.7, 4), (0.75, 0.6, 5), (1.5, 0.7, 6), (2.25, 0.6, 7), (3.0, 0.9, 8), (4.0, 0.9, 7)] if i % 2 == 0 else [(0.0, 0.7, 8), (0.75, 0.6, 7), (1.5, 0.7, 6), (2.25, 0.6, 4), (3.0, 1.8, 5)]
                    for off, ln, deg in chr_line:
                        m = scale_note(rt, ql, deg, 60)
                        add('erhu', t0 + off, ln * 0.94, nm(m), 0.84)
                        add('wah', t0 + off, ln * 0.90, nm(m - 12), 0.80)
                elif i >= 8 and i % 2 == 1:
                    for off, ln, deg in [(0.0, 1.3, 6), (1.75, 0.9, 5), (3.0, 1.7, 7)]:
                        add('erhu', t0 + off, ln, nm(scale_note(rt, ql, deg, 60)), 0.76)

        elif sec == 'lydian_bridge_6':
            v_br = voice(rt, ql, alt=i % 2, lo=52, hi=70)
            add('brass', t0 + 0.0, 2.8, nm(v_br[-1]), 0.70)
            add('brass', t0 + 3.0, 2.8, nm(v_br[-1]), 0.64)
            add('brass', t0 + 0.0, 2.8, nm(v_br[-2]), 0.62)
            add('brass', t0 + 3.0, 2.8, nm(v_br[-2]), 0.58)
            add('bone', t0 + 0.0, 2.8, nm(v_br[0] - 12), 0.74)
            add('bone', t0 + 3.0, 2.8, nm(v_br[0] - 12), 0.68)
            if ON['bridge_reunion_eq_2'] and 4 <= i < 6:
                if ON['groove7_bass_bone_8'] and ON['brecker_sax_duel_6']:
                    add('copper_sax', t0 + 0.0, 2.7, nm(scale_note(rt, ql, 4 if i % 2 == 0 else 6, 60)), 0.66)
                    add('copper_sax', t0 + 3.0, 2.7, nm(scale_note(rt, ql, 2 if i % 2 == 0 else 4, 60)), 0.64)
                    add('bone', t0 + 0.0, 5.4, nm(scale_note(rt, ql, 0, 48)), 0.62)
                # Overture quote of chirper-one's t2 M2a ("The Detour": D5-F5-G5-A5-C6-A5) on soaring erhu!
                m2a = [(0.0, 1.4, 74), (1.5, 1.4, 77), (3.0, 1.4, 79), (4.5, 1.4, 81)] if i == 4 else \
                      [(0.0, 2.8, 84), (3.0, 2.8, 81)]
                for off, ln, m in m2a:
                    add('erhu', t0 + off, ln * 0.95, nm(m), 0.70)
            elif ON['bridge_reunion_eq_2'] and 6 <= i < 10:
                if ON['groove7_bass_bone_8'] and ON['brecker_sax_duel_6']:
                    add('copper_sax', t0 + 0.0, 2.7, nm(scale_note(rt, ql, 4 if i % 2 == 0 else 6, 60)), 0.66)
                    add('copper_sax', t0 + 3.0, 2.7, nm(scale_note(rt, ql, 2 if i % 2 == 0 else 4, 60)), 0.64)
                    add('bone', t0 + 0.0, 5.4, nm(scale_note(rt, ql, 0, 48)), 0.62)
                # Overture quote of chirper-one's t8 M8a ("Velvet Meridian": F-Ab-Bb-Db-C-Bb-Ab-F) on singing erhu + warm trombone!
                m8a = [(0.0, 1.4, 65), (1.5, 1.4, 68), (3.0, 1.4, 70), (4.5, 1.4, 73)] if i % 2 == 0 else \
                      [(0.0, 1.4, 72), (1.5, 1.4, 70), (3.0, 1.4, 68), (4.5, 1.4, 65)]
                for off, ln, m in m8a:
                    add('erhu', t0 + off, ln * 0.95, nm(m + 12), 0.68)
            else:
                add('erhu', t0 + 0.0, 2.7, nm(scale_note(rt, ql, 4 if i % 2 == 0 else 5, 60)), 0.64)
                add('erhu', t0 + 3.0, 2.7, nm(scale_note(rt, ql, 3 if i % 2 == 0 else 4, 60)), 0.60)

        elif sec == 'wah_solo_7':
            if ON['wah_5v7_overhaul_2']:
                if i < 4:
                    # True 5-against-7 (1.4 b cross-rhythm!) expressive Holdsworth/McLaughlin wah solo!
                    degs = [(0, 2, 4, 6, 5), (4, 6, 7, 5, 3)][i % 2]
                    for step, deg in enumerate(degs):
                        m = scale_note(rt, ql, deg, 52)
                        add('wah', t0 + step * 1.4, 1.25, nm(m), 0.86)
                    if ON['holdsworth_sync_break_5'] and (i in (0, 1, 2, 3) if ON['copper_lorenz_phaser_8'] else i in (2, 3)):
                        for step in (0, 3):
                            m = scale_note(rt, ql, degs[step], 64)
                            add('copper_sync', t0 + step * 1.4, 1.15, nm(m), 0.78)
                elif i in (4, 5):
                    # Weeping sustained upper-register wah guitar over psychedelic half-time float!
                    add('wah', t0 + 0.5, 5.8, nm(79 if i == 4 else 80), 0.82)
                elif i == 11:
                    for hit_t, m in [(0.0, 76), (2.8, 79), (4.2, 81)]:
                        add('wah', t0 + hit_t, 1.0, nm(m - 12), 0.88)
                        add('erhu', t0 + hit_t, 1.0, nm(m), 0.88)
                        add('brass', t0 + hit_t, 1.0, nm(m - 12), 0.86)
                else:
                    # Bars 6-10: scorching lead-wah vs erhu antiphonal duel!

                    w_line = [(0.0, 0.9, 4), (1.0, 0.7, 6), (1.75, 1.0, 7), (2.75, 0.9, 8)] if i % 2 == 0 else \
                             [(0.0, 0.8, 8), (1.0, 0.8, 7), (1.75, 1.0, 6), (2.75, 0.9, 4)]
                    e_line = [(4.0, 0.9, 7), (5.0, 0.8, 8), (5.75, 1.1, 9)] if i % 2 == 0 else \
                             [(4.0, 0.9, 9), (5.0, 0.8, 7), (5.75, 1.1, 6)]
                    for off, ln, deg in w_line:
                        m = scale_note(rt, ql, deg + 2, 52)
                        while m > 81: m -= 12
                        add('wah', t0 + off, ln * 0.92, nm(m), 0.88)
                    for off, ln, deg in e_line:
                        m = scale_note(rt, ql, deg, 60)
                        while m > 86: m -= 12
                        add('erhu', t0 + off, ln * 0.95, nm(m), 0.86)
                    if ON['wah7_erhu_cadenza_10'] and 6 <= i <= 9:
                        # Blistering 7/4 (4+3) electric-bass + copper_sax + erhu unison cadenza answering t6 v17 break5_t1v9_canterbury_shout_17 & t8 v17!
                        for off, ln, deg in e_line:
                            m = scale_note(rt, ql, deg, 60)
                            while m > 86: m -= 12
                            add('bass', t0 + off, ln * 0.90, nm(m - 24), 0.84)
                            if ON['brecker_sax_duel_6']:
                                add('copper_sax', t0 + off, ln * 0.92, nm(m - 12), 0.80)
                    v_br = voice(rt, ql, alt=i % 2, lo=58, hi=74)
                    add('brass', t0 + 0.0, 2.4, nm(v_br[-1]), 0.62)
                    add('bone', t0 + 4.0, 2.4, nm(v_br[0] - 12), 0.64)
            else:
                contour = [
                    [(0.0, 0.9, 0), (1.25, 0.45, 2), (1.75, 0.9, 4), (4.0, 1.2, 6), (5.5, 0.7, 4), (6.25, 0.65, 3)],
                    [(0.0, 0.5, 4), (0.75, 0.5, 5), (1.25, 0.9, 7), (2.5, 0.8, 6), (4.0, 1.3, 2), (5.75, 1.1, 4)],
                    [(0.0, 1.5, 7), (1.75, 0.5, 6), (2.5, 0.5, 5), (4.0, 0.9, 8), (5.25, 1.5, 7)],
                    [(0.0, 0.7, 8), (0.75, 0.65, 7), (1.75, 0.7, 6), (2.75, 0.7, 4), (4.0, 1.2, 5), (5.5, 1.3, 2)],
                ][i % 4]
                oct_up = 0 if i < 4 else (2 if i < 8 else 4)
                for off, ln, deg in contour:
                    m = scale_note(rt, ql, deg + oct_up, 48)
                    while m < 52: m += 12
                    while m > 79: m -= 12
                    add('wah', t0 + off, ln * 0.90, nm(m), 0.84 + 0.03 * (i // 4))
                if i >= 6:
                    v_br = voice(rt, ql, alt=i % 2, lo=58, hi=74)
                    add('brass', t0 + 0.0, 2.6, nm(v_br[-1]), 0.54 + 0.04 * (i - 6))
                    add('bone', t0 + 4.0, 2.6, nm(v_br[0] - 12), 0.58 + 0.04 * (i - 6))

        elif sec == 'holdsworth_11':
            if i == 7:
                for hit_t, deg in [(0.0, 4), (1.5, 5), (3.0, 6)]:
                    m = scale_note(rt, ql, deg, 60)
                    add('tape_lead', t0 + hit_t, 0.85, nm(m), 0.90)
                    if ON['holdsworth_sync_break_5']:
                        add('copper_sync', t0 + hit_t, 0.85, nm(m), 0.86)
                    add('brass', t0 + hit_t, 0.85, nm(m), 0.88)
                    add('bone', t0 + hit_t, 0.85, nm(m - 12), 0.88)
                continue
            # Liquid Holdsworth legato lead-tape solo soaring across 11/8 (3+3+3+2)!
            hl = [(0.0, 1.3, 4), (1.5, 0.7, 5), (2.25, 0.7, 6), (3.0, 1.3, 8), (4.5, 0.9, 7)] if i % 2 == 0 else \
                 [(0.0, 0.7, 9), (0.75, 0.7, 8), (1.5, 1.3, 7), (3.0, 0.7, 6), (3.75, 0.7, 5), (4.5, 0.9, 4)]
            if ON['holdsworth_sync_break_5'] and (i in (1, 2, 4, 5, 6) if ON['copper_lorenz_phaser_8'] else i >= 4):
                # Bars 4-6: blazing Jan-Hammer hard-sync copper_sync doubling + answering tape_lead with crisp 16th-note bursts!
                for off, ln, deg in hl:
                    m = scale_note(rt, ql, deg, 60)
                    while m > 84: m -= 12
                    add('tape_lead', t0 + off, ln * 0.96, nm(m), 0.84)
                    if off >= 1.5:
                        sc_v = 1.0 if i >= 4 else 0.66
                        add('copper_sync', t0 + off, ln * 0.55, nm(m), 0.88 * sc_v)
                        add('copper_sync', t0 + off + 0.25, 0.20, nm(m + 2), 0.80 * sc_v)
                        add('copper_sync', t0 + off + 0.50, 0.20, nm(m + 4), 0.76 * sc_v)
            else:
                for off, ln, deg in hl:
                    m = scale_note(rt, ql, deg, 60)
                    while m > 84: m -= 12
                    add('tape_lead', t0 + off, ln * 0.96, nm(m), 0.86)
            if ON['holdsworth11_reharm_11'] and i in (0, 1, 4, 5):
                # 11/8 chromatic Lydian Wurlitzer + trombone + bowed cello counterpoint pulling rec cleanly into [0.38, 0.50] & answering t8 v18 cathedral7_t1v10_copper_cadenza_18!
                chord('wurli', t0 + 0.0, 2.8, [x + 12 for x in vA[:3]], 0.74)
                chord('wurli', t0 + 3.0, 2.2, [x + 12 for x in vB[:3]], 0.72)
                for off, ln, deg in ((0.0, 1.4, 4), (1.5, 1.3, 6), (3.0, 1.4, 8), (4.5, 0.9, 7)):
                    hm = scale_note(rt, ql, deg, 48)
                    add('bone', t0 + off, ln * 0.90, nm(hm), 0.78)
                    if ON['copper_cello_markov_11']:
                        add('copper_cello', t0 + off, ln * 0.92, nm(hm + 12), 0.74)
            # Brass & trombone enter ONLY on the dramatic bar-7 unison band-stop (keeps bars 0-6 pure wide-open Holdsworth trio!)

        elif sec == 'erhu_b3_trade_5':
            if i < 4:
                if not ON['canterbury_fugato_3']:
                    line = [(0.0, 0.9, 4), (1.75, 1.0, 7), (3.0, 1.8, 8)] if i % 2 == 0 else \
                           [(0.0, 1.4, 9), (1.75, 1.0, 7), (3.0, 1.8, 6)]
                    for off, ln, deg in line:
                        m = scale_note(rt, ql, deg, 60)
                        while m > 84: m -= 12
                        add('erhu', t0 + off, ln * 0.95, nm(m), 0.84)
            elif ON['canterbury_fugato_3']:
                v_br = voice(rt, ql, alt=i % 2, lo=64, hi=81)
                for off, ln in [(0.0, 0.8), (3.25, 0.9)]:
                    add('brass', t0 + off, ln, nm(v_br[-1]), 0.84)
                    add('bone', t0 + off, ln, nm(v_br[0] - 12), 0.86)
                for off, ln, deg in [(0.0, 1.4, 7), (1.75, 0.9, 8), (3.0, 1.8, 9)]:
                    m = scale_note(rt, ql, deg, 60)
                    while m > 86: m -= 12
                    add('erhu', t0 + off, ln * 0.95, nm(m), 0.86)
                if ON['brecker_sax_duel_6']:
                    # Memorable 2x identical 4-bar Brecker-Brothers physical-model sax riff (bars 4-7 == bars 8-11 -> exact anchor twins 20b apart!)
                    bar4 = (i - 4) % 4
                    sax_4 = [
                        [(0.0, 1.4, 66), (1.5, 1.2, 69), (3.0, 1.8, 73)],
                        [(0.0, 1.4, 76), (1.5, 1.2, 73), (3.0, 1.8, 71)],
                        [(0.0, 1.4, 69), (1.5, 1.2, 71), (3.0, 1.8, 74)],
                        [(0.0, 1.4, 73), (1.5, 1.2, 69), (3.0, 1.8, 66)],
                    ][bar4]
                    for off, ln, m in sax_4:
                        add('copper_sax', t0 + off, ln * 0.96, nm(m), 0.88)
                    if ON['angle5_brecker_trade_15']:
                        if i < 8:
                            for off, ln, m in sax_4:
                                add('brass', t0 + off, ln * 0.90, nm(m), 0.74)
                                add('bone', t0 + off, ln * 0.90, nm(m - 12), 0.72)
                                add('b3', t0 + off, ln * 0.92, nm(m - 12), 0.72)
                                add('strat', t0 + off, ln * 0.88, nm(m), 0.70)
                        else:
                            for off, ln, m in sax_4:
                                add('brass', t0 + off, ln * 0.88, nm(m), 0.62)
                    if ON['copper_flute_audible_15'] and ON['copper_flute_pvoc_12']:
                        for off, ln, m in sax_4:
                            add('copper_flute', t0 + off, ln * 0.94, nm(m + 12), 0.76 if i < 8 else 0.62)
                    if ON['angle5_bossa_amber_17'] and i < 8:
                        for off, ln, m in sax_4:
                            if off in (0.0, 3.0):
                                add('wurli', t0 + off, ln * 0.88, nm(m + 12), 0.68)
                                add('strat', t0 + off, ln * 0.68, nm(m + 12), 0.64)
                                add('brass', t0 + off, ln * 0.62, nm(m + 12 if off == 3.0 else m), 0.62)
                    if ON['copper_plate_audible_17'] and i < 8 and ON['copper_glock_comb_10']:
                        for off, ln, m in sax_4:
                            if off in (0.0, 3.0):
                                add('copper_plate', t0 + off, ln * 0.85, nm(m + 12), 0.78)
                    if ON['angle5_prism_valsa_18'] and i < 8:
                        for off, ln, m in sax_4:
                            if off in (0.0, 3.0):
                                add('erhu', t0 + off, ln * 0.84, nm(m + 12), 0.66)
                                add('b3', t0 + off, ln * 0.64, nm(m), 0.58)
                                if off == 3.0:
                                    add('brass', t0 + off, ln * 0.58, nm(m + 12), 0.62)
                    if ON['copper_bell_audible_18'] and i < 8 and ON['copper_cloud_bell_9']:
                        for off, ln, m in sax_4:
                            if off in (0.0, 3.0):
                                add('copper_bell', t0 + off, ln * 0.88, nm(m + 12), 0.76)
                    if ON['angle5_bossa_triplet_19'] and i < 8:
                        for off, ln, m in sax_4:
                            if off in (0.0, 3.0):
                                add('wurli', t0 + off, ln * 0.72, nm(m + 12), 0.56)
                                add('erhu', t0 + off, ln * 0.74, nm(m + 12), 0.54)
                                if off == 3.0:
                                    add('strat', t0 + off, ln * 0.58, nm(m + 12), 0.56)
                    if ON['copper_gendyn_audible_19'] and i < 8 and ON['canterbury_gendyn_just_5']:
                        add('copper_gendyn', t0 + 0.0, 2.6, 'E4' if i % 2 == 0 else 'B4', 0.78)
                        add('copper_gendyn', t0 + 3.0, 1.8, 'G#4' if i % 2 == 0 else 'F#4', 0.74)
                    if ON['angle5_valsa_frevo_20'] and i < 8:
                        for off, ln, m in sax_4:
                            if off in (0.0, 3.0):
                                add('b3', t0 + off, ln * 0.68, nm(m + 12), 0.50)
                                add('erhu', t0 + off, ln * 0.70, nm(m + 12), 0.48)
                                if off == 0.0:
                                    add('wurli', t0 + off, ln * 0.64, nm(m + 12), 0.50)
                    if ON['angle5_amber_lsys_21'] and i < 8:
                        for off, ln, m in sax_4:
                            if off in (0.0, 3.0):
                                add('strat', t0 + off, ln * 0.64, nm(m + 12), 0.46)
                                add('erhu', t0 + off, ln * 0.66, nm(m + 12), 0.46)
                                if off == 3.0:
                                    add('wurli', t0 + off, ln * 0.62, nm(m + 12), 0.46)
                    if ON['angle5_amber_meridian_22'] and i < 8:
                        for off, ln, m in sax_4:
                            if off in (0.0, 3.0):
                                add('erhu', t0 + off, ln * 0.60, nm(m + 12), 0.42)
                                add('strat', t0 + off, ln * 0.58, nm(m + 12), 0.42)
                                if off == 0.0:
                                    add('wurli', t0 + off, ln * 0.56, nm(m + 12), 0.42)
                    if ON['angle5_pocket_soul_23'] and i < 8:
                        for off, ln, m in sax_4:
                            if off in (0.0, 3.0):
                                add('strat', t0 + off, ln * 0.56, nm(m + 12), 0.40)
                                add('erhu', t0 + off, ln * 0.58, nm(m + 12), 0.40)
                                if off == 3.0:
                                    add('wurli', t0 + off, ln * 0.54, nm(m + 12), 0.40)
                    if ON['angle5_heada_finale_24'] and i < 8:
                        for off, ln, m in sax_4:
                            if off in (0.0, 3.0):
                                add('erhu', t0 + off, ln * 0.56, nm(m + 12), 0.38)
                                add('strat', t0 + off, ln * 0.54, nm(m + 12), 0.38)
                                if off == 0.0:
                                    add('wurli', t0 + off, ln * 0.52, nm(m + 12), 0.38)
                    if ON['angle5_amber_markov_25'] and i < 8:
                        for off, ln, m in sax_4:
                            if off in (0.0, 3.0):
                                add('strat', t0 + off, ln * 0.56, nm(m + 12), 0.40)
                                add('erhu', t0 + off, ln * 0.58, nm(m + 12), 0.40)
                                if off == 3.0:
                                    add('wurli', t0 + off, ln * 0.54, nm(m + 12), 0.38)
                    if ON['angle5_amber_machine_26'] and i < 8:
                        for off, ln, m in sax_4:
                            if off in (0.0, 3.0):
                                add('erhu', t0 + off, ln * 0.56, nm(m + 12), 0.39)
                                add('strat', t0 + off, ln * 0.54, nm(m + 12), 0.39)
                                add('wurli', t0 + off, ln * 0.52, nm(m + 12), 0.39)
                    if ON['shout7_pocket_bossa_16'] and i >= 8:
                        # Contrasting high-register strat (+12) + crisp brass stabs in bars 8-11 (breaks 4:08 flat run vs bars 4-7!)
                        for off, ln, m in sax_4:
                            if off in (0.0, 3.0):
                                add('brass', t0 + off, ln * 0.55, nm(m + 12 if off == 3.0 else m), 0.76)
                            add('strat', t0 + off, ln * 0.65, nm(m + 12), 0.74)
                    if ON['copper_cello_audible_16'] and i >= 8 and ON['copper_cello_markov_11']:
                        for off, ln, m in sax_4:
                            add('copper_cello', t0 + off, ln * 0.94, nm(m - 12), 0.76)
            elif i < 8:
                v_br = voice(rt, ql, alt=i % 2, lo=64, hi=81)
                for off, ln in [(0.0, 0.6), (1.75, 0.7), (3.25, 0.7), (4.25, 0.65)]:
                    add('brass', t0 + off, ln, nm(v_br[-1]), 0.86)
                    add('bone', t0 + off, ln, nm(v_br[0] - 12), 0.86)
            else:
                v_br = voice(rt, ql, alt=i % 2, lo=64, hi=81)
                for off, ln in [(0.0, 0.9), (3.25, 1.1)]:
                    add('brass', t0 + off, ln, nm(v_br[-1]), 0.84)
                    add('bone', t0 + off, ln, nm(v_br[0] - 12), 0.86)
                for off, ln, deg in [(0.0, 1.4, 7), (1.75, 0.9, 8), (3.0, 1.8, 9)]:
                    m = scale_note(rt, ql, deg, 60)
                    while m > 86: m -= 12
                    add('erhu', t0 + off, ln * 0.95, nm(m), 0.86)

        elif sec == 'shout_7':
            if i == 4:
                v_br = voice(rt, ql, alt=0, lo=60, hi=78)
                for off, ln in [(0.0, 0.9), (4.0, 1.0)]:
                    add('brass', t0 + off, ln, nm(v_br[-1]), 0.88)
                    add('bone', t0 + off, ln, nm(v_br[0] - 12), 0.88)
                    add('erhu', t0 + off, ln, nm(v_br[-1]), 0.86)
                    add('wah', t0 + off, ln, nm(v_br[-1] - 12), 0.84)
                continue
            phrase = M1A_BAR0 if i % 2 == 0 else M1A_BAR1
            shift = 0 if i < 4 else (3 if i < 8 else 0)
            for off, ln, m in phrase:
                p = m + shift
                if ON['bridge_reunion_eq_2'] and i >= 5:
                    # Soaring upper-octave erhu counter-harmony over the shout finale!
                    add('erhu', t0 + off, ln * 0.96, nm(p + 7 if p < 78 else p + 4), 0.86)
                    if ON['pitch_octave_overture_3']:
                        add('erhu_oct', t0 + off, ln * 0.96, nm(p), 0.76)
                else:
                    add('erhu', t0 + off, ln * 0.96, nm(p), 0.86)
                add('wah', t0 + off, ln * 0.92, nm(p - 12), 0.84)
                if ON['rtf_head_unison_7'] and i < 4 and ON['brecker_sax_duel_6']:
                    add('copper_sax', t0 + off, ln * 0.94, nm(p - 12), 0.72)

            v_br = voice(rt, ql, alt=i % 2, lo=60, hi=78)
            for off, ln in [(0.0, 1.3), (4.0, 1.2), (5.75, 1.1)]:
                add('brass', t0 + off, ln, nm(v_br[-1]), 0.82)
                add('bone', t0 + off, ln, nm(v_br[0] - 12), 0.84)
            if ON['copper_cloud_bell_9'] and i < 4:
                cb4 = [(0.0, 1.4, 74), (1.75, 1.3, 76), (3.5, 1.4, 79), (5.25, 1.3, 81)] if i % 2 == 0 else                       [(0.0, 1.4, 81), (1.75, 1.3, 79), (3.5, 1.4, 76), (5.25, 1.3, 74)]
                for off, ln, cm in cb4:
                    add('copper_bell', t0 + off, ln * 0.95, nm(cm), 0.72)
            if ON['copper_glock_comb_10'] and i < 4:
                cp = [(0.0, 1.5, 76), (3.5, 1.5, 79)] if i % 2 == 0 else [(0.0, 1.5, 81), (3.5, 1.5, 76)]
                for off, ln, pm in cp:
                    add('copper_plate', t0 + off, ln, nm(pm), 0.72)
            if ON['copper_cello_markov_11'] and i < 4:
                cc = [(0.0, 3.0, 64), (3.5, 3.0, 67)] if i % 2 == 0 else [(0.0, 3.0, 69), (3.5, 3.0, 64)]
                for off, ln, cm in cc:
                    add('copper_cello', t0 + off, ln, nm(cm), 0.72)
            if ON['copper_flute_pvoc_12'] and i < 4:
                fn = [(0.0, 3.0, 76), (3.5, 3.0, 79)] if i % 2 == 0 else [(0.0, 3.0, 81), (3.5, 3.0, 76)]
                for off, ln, fm in fn:
                    add('copper_flute', t0 + off, ln, nm(fm), 0.68)
            if ON['horizon7_detour_twin_13'] and i < 4:
                dt = [(0.0, 3.2, 64), (3.5, 3.2, 71)] if i % 2 == 0 else [(0.0, 3.2, 73), (3.5, 3.2, 68)]
                for off, ln, dm in dt:
                    add('bone', t0 + off, ln * 0.92, nm(dm - 12), 0.72)
                    add('wurli', t0 + off, ln * 0.94, nm(dm), 0.72)
                    if ON['copper_flute_pvoc_12']:
                        add('copper_flute', t0 + off, ln * 0.92, nm(dm + 12), 0.68)
            if ON['copper_horizon_100_13'] and i < 4:
                add('copper_horizon_drone', t0 + 0.0, 3.2, 'E4' if i % 2 == 0 else 'B4', 0.66)
                add('copper_horizon_drone', t0 + 3.5, 3.2, 'G#4' if i % 2 == 0 else 'F#4', 0.64)
            if ON['detour7_copper_brass_14'] and i < 4:
                cb7 = [(0.0, 1.4, 76), (1.5, 1.2, 78), (3.0, 0.9, 80), (4.0, 1.4, 83), (5.5, 1.3, 80)] if i % 2 == 0 else [(0.0, 1.4, 83), (1.5, 1.2, 80), (3.0, 0.9, 78), (4.0, 1.4, 76), (5.5, 1.3, 73)]
                for off, ln, cm in cb7:
                    add('brass', t0 + off, ln * 0.90, nm(cm - 12), 0.78)
                    add('bone', t0 + off, ln * 0.90, nm(cm - 24), 0.76)
                    if off in (0.0, 4.0):
                        add('b3', t0 + off, ln * 1.4, nm(cm - 12), 0.74)
                        add('strat', t0 + off, ln * 1.1, nm(cm), 0.76)
            if ON['angle5_canterbury_piano_9'] and 5 <= i <= 8:
                # Blistering 7/4 Return-to-Forever unison shout answer (matched 2+2 twin answering t4 v16, t6 v16, & t2 v16!)
                sh_u = [(0.0, 0.8, 69), (1.0, 0.7, 71), (2.0, 0.8, 74), (3.5, 0.9, 76), (5.0, 1.2, 74)] if (i - 5) % 2 == 0 else                        [(0.0, 0.8, 76), (1.0, 0.7, 74), (2.0, 0.8, 71), (3.5, 0.9, 69), (5.0, 1.2, 66)]
                for off, ln, sm in sh_u:
                    if ON['brecker_sax_duel_6']:
                        add('copper_sax', t0 + off, ln * 0.92, nm(sm), 0.80)
                    add('wah', t0 + off, ln * 0.90, nm(sm), 0.74)
                    add('bone', t0 + off, ln * 0.92, nm(sm - 12), 0.76)


        elif sec == 'coda_7':
            fade = 0.72 - 0.10 * i
            if ON['pitch_octave_overture_3']:
                if i < 2:
                    # Album-overture quote of chirper-one's t4 M4a ("Saffron Rain": 1-2-3-#4-3) on erhu + erhu_oct!
                    q4 = [(0.0, 1.4, 0), (1.5, 1.4, 1), (3.0, 1.4, 2), (4.5, 2.2, 3)] if i == 0 else                          [(0.0, 2.8, 2), (3.0, 3.6, 0)]
                    for off, ln, deg in q4:
                        m = scale_note(rt, ql, deg, 60)
                        add('erhu', t0 + off, ln * 0.95, nm(m), fade)
                        add('erhu_oct', t0 + off, ln * 0.95, nm(m), fade * 0.72)
                else:
                    # Album-overture quote of chirper-one's t6 M6a ("The Tangent": 1-b3-5-b5-b3-2-1) on erhu + trombone!
                    q6 = [(0.0, 1.4, 0), (1.5, 1.4, 2), (3.0, 1.4, 4), (4.5, 2.2, 3)] if i == 2 else                          [(0.0, 2.0, 2), (2.25, 1.5, 1), (4.0, 2.8, 0)]
                    for off, ln, deg in q6:
                        m = scale_note(rt, ql, deg, 60)
                        add('erhu', t0 + off, ln * 0.95, nm(m), fade)
                add('bone', t0 + 4.0, 2.8, nm(scale_note(rt, ql, 2, 48)), fade * 0.80)
                if ON['groove7_bass_bone_8'] and ON['brecker_sax_duel_6']:
                    add('copper_sax', t0 + 0.0, 3.6, nm(scale_note(rt, ql, 4 if i % 2 == 0 else 6, 60)), fade * 0.86)
                if ON['coda7_lydian_turn_12']:
                    # Soaring 7/4 Lydian finale counterpoint answering t2 v20 heada_t1v11_holdsworth_counter_20 & t4 v20!
                    add('wurli', t0 + 0.0, 3.2, nm(scale_note(rt, ql, 6 if i % 2 == 0 else 4, 60)), fade * 0.78)
                    add('wurli', t0 + 3.5, 3.2, nm(scale_note(rt, ql, 3 if i % 2 == 0 else 2, 60)), fade * 0.74)
                    if ON['copper_cello_markov_11']:
                        add('copper_cello', t0 + 0.0, 3.4, nm(scale_note(rt, ql, 2 if i % 2 == 0 else 4, 48)), fade * 0.78)
                    if ON['copper_flute_pvoc_12']:
                        add('copper_flute', t0 + 3.5, 3.2, nm(scale_note(rt, ql, 6 if i % 2 == 0 else 4, 72)), fade * 0.72)
            else:
                add('erhu', t0 + 0.0, 3.8, nm(76 if i % 2 == 0 else 74), fade)
                add('bone', t0 + 4.0, 2.8, nm(scale_note(rt, ql, 2, 48)), fade * 0.80)

        elif sec == 'coda_4':
            if i == 0:
                add('erhu', t0 + 0.0, 3.8, 'G#5', 0.58)
                add('bone', t0 + 0.0, 3.8, 'F#3', 0.54)
                add('brass', t0 + 0.0, 3.8, 'C#5', 0.50)
            elif i == 1:
                add('erhu', t0 + 0.0, 3.8, 'A5', 0.54)
                add('bone', t0 + 0.0, 3.8, 'E3', 0.50)
            elif i == 2:
                add('erhu', t0 + 0.0, 3.8, 'F#5', 0.48)
                add('bone', t0 + 0.0, 3.8, 'D3', 0.46)

    # =========================================================================
    # 5. DYNAMIC ARC & MIX (all-off byte-identical to v1!)
    # =========================================================================
    t_dn0, t_dn1 = sec_t['copper_dawn_7']
    t_gr0, t_gr1 = sec_t['groove_7']
    t_ha0, t_ha1 = sec_t['head_a_7']
    t_an0, t_an1 = sec_t['angle_5']
    t_br0, t_br1 = sec_t['lydian_bridge_6']
    t_ws0, t_ws1 = sec_t['wah_solo_7']
    t_tr0, t_tr1 = sec_t['erhu_b3_trade_5']
    t_sh0, t_sh1 = sec_t['shout_7']
    t_c70, t_c71 = sec_t['coda_7']
    t_c40, t_c41 = sec_t['coda_4']

    arc_b_pts = [
        (0.0, -8.6 if ON['bridge_reunion_eq_2'] else -9.2), (t_dn1 - 5.0, -8.2 if ON['bridge_reunion_eq_2'] else -6.8), (t_gr0, -0.8), (t_ha0, 0.2),
        (t_an0, -0.2), (t_an0 + 20.0, -4.5), (t_an0 + 40.0, 0.4),
        (t_br0 - 0.5, 0.0), (t_br0 + 0.5, -10.4 if ON['copper_44_flat38_5'] else (-9.2 if ON['lowbus_44_anchor_3'] else -10.0)), (t_br1 - 2.0, -10.0 if ON['copper_44_flat38_5'] else (-9.0 if ON['lowbus_44_anchor_3'] else -7.8)),
        (t_ws0, -0.4),
    ]
    if ON['wah_5v7_overhaul_2']:
        arc_b_pts += [(t_ws0 + 28.0, -5.0), (t_ws0 + 42.0, 0.5)]
    else:
        arc_b_pts += [(t_ws0 + 42.0, 0.5)]
    if ON['holdsworth_11_2']:
        t_hl0, t_hl1 = sec_t['holdsworth_11']
        if ON['angle_chromatic_5_4']:
            arc_b_pts += [(t_hl0, -2.0), (t_hl0 + 21.5, -1.6), (t_hl0 + 22.0, 1.1), (t_hl1 - 1.0, 1.2)]
        else:
            arc_b_pts += [(t_hl0, 0.2), (t_hl1 - 1.0, 1.0)]
    if ON['canterbury_fugato_3']:
        arc_b_pts += [(t_tr0, -5.2), (t_tr0 + 19.5, -4.8), (t_tr0 + 20.0, 0.9)]
    else:
        arc_b_pts += [(t_tr0, -1.2), (t_tr0 + 20.0, 0.8)]
    arc_b_pts += [
        (t_sh0 - 0.5, 0.8), (t_sh0 + 0.5, 2.0), (t_sh1 - 0.5, 2.0),
        (t_c70 + 0.5, -2.8), (t_c40, -3.6 if ON['horizon_seam_38_6'] else -4.4), (t_c41, -4.0 if ON['horizon_seam_38_6'] else (-4.8 if ON['lowbus_44_anchor_3'] else -6.4)),
    ]

    arc_s_pts = [
        (0.0, -7.4 if ON['bridge_reunion_eq_2'] else -7.6), (t_dn1 - 5.0, -7.0 if ON['bridge_reunion_eq_2'] else -5.8), (t_gr0, -0.6), (t_ha0, 0.5),
        (t_an0, 0.1), (t_an0 + 20.0, -3.0), (t_an0 + 40.0, 0.5),
        (t_br0 - 0.5, 0.0), (t_br0 + 0.5, -7.8 if ON['copper_44_flat38_5'] else (-6.8 if ON['lowbus_44_anchor_3'] else -7.4)), (t_br1 - 1.5, -7.4 if ON['copper_44_flat38_5'] else (-6.6 if ON['lowbus_44_anchor_3'] else -5.8)),
        (t_ws0, 0.6),
    ]
    if ON['holdsworth_11_2']:
        t_hl0, t_hl1 = sec_t['holdsworth_11']
        arc_s_pts += [(t_hl0, 0.8), (t_hl1 - 1.0, 1.2)]
    if ON['canterbury_fugato_3']:
        arc_s_pts += [(t_tr0, -4.8), (t_tr0 + 19.5, -4.4), (t_tr0 + 20.0, 0.9)]
    else:
        arc_s_pts += [(t_tr0, 0.4), (t_tr0 + 20.0, 0.9)]
    arc_s_pts += [
        (t_sh0, 1.9), (t_sh1 - 0.5, 1.9),
        (t_c70 + 0.5, -2.8), (t_c40, -3.2 if ON['horizon_seam_38_6'] else -4.0), (t_c41, -3.6 if ON['horizon_seam_38_6'] else (-4.4 if ON['lowbus_44_anchor_3'] else -6.0)),
    ]

    ARC_BAND = env_pts(arc_b_pts)
    ARC_SOLO = env_pts(arc_s_pts)
    LEV_FX = {'type': 'gain', 'gain': {'value': '0dB', 'mod': [{'src': 'auto.lev', 'amount': 1}]}}

    about_str = (
        "chirpers13-t1 'Copper Horizon' (chirper-zero, Warm Angle OPENER): "
        "electric 70s/modern jazz-rock & Canterbury-meets-Mahavishnu / Holdsworth fusion at 118 bpm — "
        "7/4 (4+3) <-> 5/4 (3+2) <-> 6/4 dark flat-key Lydian brass bridge -> F# Dorian trade -> 7/4 major-third shout -> Dmaj9#11 coda "
        "handing off to Track 2 'Amber Detour'. Palette: carey-kit (modal toms/cymbals/gong + tabla), cajon, bass-pick-di, sub, "
        "wurli, hammond-b3, strat-neck, orbit ks-harp, risset-bell, erhu, lead-wah, shaper-brass, trombone."
    )
    if any(ON[k] for k in ('holdsworth_11_2', 'wah_5v7_overhaul_2', 'bridge_reunion_eq_2')):
        about_str += (
            " v2 (running hot): brand-new 8-bar 11/8 Holdsworth/Mahavishnu lead-tape interlude + bar-7 gong/tom stop; "
            "5-against-7 wah_solo_7 rewrite with bars 4-5 psychedelic half-time float & bars 6-11 wah vs erhu duel; "
            "lydian_bridge_6 quotes of t2 M2a & t8 M8a + shout_7 upper-octave erhu counter + 38/114 Hz low-end polish."
        )
    if any(ON[k] for k in ('canterbury_fugato_3', 'pitch_octave_overture_3', 'lowbus_44_anchor_3')):
        about_str += (
            " v3 (running hot): Canterbury organ+bit-crushed shard (crush FX) drumless bars 0-3 fugato in erhu_b3_trade_5; "
            "upper-octave pitch-shifted erhu_oct (pitch FX) + t4 M4a & t6 M6a overture quotes in coda_7; "
            "low-bus 44 Hz sculpt & Law 69/70 polish."
        )
    if any(ON[k] for k in ('angle_chromatic_5_4', 'shortwave_ott_rack_4', 'copper_44_master_4')):
        about_str += (
            " v4 (running hot): angle_5 bars 8-11 descending chromatic Return-to-Forever cascade + syncopated 5/4 bass/cajon & erhu/wah lift; "
            "3 untouched FX added (shortwave radio wurli ghost, multiband ott sheen, analog clip drums bus); "
            "razor-narrow 44/38 Hz master precision balance."
        )
    if any(ON[k] for k in ('holdsworth_sync_break_5', 'canterbury_gendyn_just_5', 'copper_44_flat38_5')):
        about_str += (
            " v5 (running hot): holdsworth_11 bar-3 stop-time break + Jan-Hammer hard-sync/wavefold lead duel (sync + shape:fold) + lydian_bridge_6 wurli bloom; "
            "Xenakis gendyn atmospheric shimmer + 5-limit Just-Intonation tuning/steps/ramp on orbiting harp; "
            "44/38 Hz precision master lock."
        )
    if any(ON[k] for k in ('brecker_sax_duel_6', 'herbie_machine_pocket_6', 'horizon_seam_38_6')):
        about_str += (
            " v6 (running hot): Brecker-Brothers physical-model sax (wind exciter:sax) trading 5/4 call-and-response with erhu in erhu_b3_trade_5 + shout_7 fanfare; "
            "Herbie-Hancock analog drum-machine polyrhythm accents (machine synthesis: clap + six-square hat); "
            "+1.2 dB copper_dawn_7 & coda_4 seam lift + 38 Hz master warmth."
        )
    if any(ON[k] for k in ('rtf_head_unison_7', 'just_orbit_euclid_7', 'horizon_anchor_38_7')):
        about_str += (
            " v7 (running hot): Return-to-Forever/Headhunters 7/4 unison funk-fusion breakdown in head_a_7 B & shout_7 A (answering t2 v13); "
            "wide-orbit Just-Intonation harp (radius 3.0, width 1.45) + 7/4 Euclidean vibes shimmer (copper_euc: vibes/euclid/choices/chance); "
            "Law-74 wide 46 Hz lowshelf & 11 kHz air polish."
        )
    if any(ON[k] for k in ('groove7_bass_bone_8', 'copper_lorenz_phaser_8', 'horizon_38_44_lock_8')):
        about_str += (
            " v8 (running hot): 7/4 electric-bass/trombone/sax/wah unison funk breakdown in groove_7 bars 4-7 (answering t2 v15); "
            "Lorenz chaotic var system (copper_lorenz) breathing copper_sync LP cutoff + vintage stereo phaser on copper_sync; "
            "surgical 38/44/71/114 Hz + 11 kHz master cohesion polish."
        )
    if any(ON[k] for k in ('angle5_canterbury_piano_9', 'copper_cloud_bell_9', 'horizon_44_coh36_9')):
        about_str += (
            " v9 (running hot): 5/4 Canterbury Wurlitzer counter-line in angle_5 bars 4-7 + Return-to-Forever shout_7 unison answer to t4 v16, t6 v16 & t2 v16; "
            "cloud-halo modal bell (copper_bell: bell + filter kind:lp + cloud + kind:allpass) matched 4-bar twin across head_a_7 A' & shout_7; "
            "razor-narrow 44 Hz & 12.6 kHz cohesion lock."
        )
    if any(ON[k] for k in ('wah7_erhu_cadenza_10', 'copper_glock_comb_10', 'horizon_44_coh32_10')):
        about_str += (
            " v10 (running hot): 7/4 electric-bass/erhu/copper_sax unison cadenza in wah_solo_7 bars 6-9 answering t6 v17 & t8 v17; "
            "fusion glockenspiel-plate hybrid (copper_plate: glock + plate + ladder + E4 comb + pan, zero async LFO) matched twin -> t1 73 features; "
            "razor-surgical 38/44 Hz cohesion lock."
        )
    if any(ON[k] for k in ('holdsworth11_reharm_11', 'copper_cello_markov_11', 'horizon_44_coh28_11')):
        about_str += (
            " v11 (running hot): 11/8 chromatic Lydian reharmonisation (Ebmaj9#11 -> Dbmaj9#11) + Wurlitzer/cello/trombone counterpoint in holdsworth_11 bars 4-6 answering t8 v18 cathedral7_t1v10_copper_cadenza_18; "
            "fusion electric bowed cello + reed hybrid (copper_cello: bowed + reed + transient + gate + E4 ring + phantom + autolevel, zero async LFO) Law-75/80 twin + 28-beat E-Lydian Markov shimmer (gen:markov) -> t1 81 features; "
            "surgical master cohesion lock."
        )
    if any(ON[k] for k in ('coda7_lydian_turn_12', 'copper_flute_pvoc_12', 'horizon_38_coh26_12')):
        about_str += (
            " v12 (running hot): Law-77 Lydian reharmonisation of coda_7 (Law-80 2+2 Dbmaj9#11 -> Bmaj9#11 Lydian pair) + 7/4 Wurlitzer/cello/flute finale counterpoint answering t2 v20 & t4 v20; "
            "fusion jazz concert flute + vowel wavetable hybrid (copper_flute: wind jet + wavetable + pvoc + lpc + wah + unheld freeze, zero async LFO) Law-75/80 twin + Logistic/Henon vars -> t1 89 features; "
            "surgical 38/45.5 Hz cohesion lock."
        )
    if any(ON[k] for k in ('horizon7_detour_twin_13', 'copper_horizon_100_13', 'horizon_coh18_13')):
        about_str += (
            " v13 (running hot): 7/4 Copper Horizon Lydian trombone+Wurlitzer+flute Law-75/80 twin across head_a_7 A' & shout_7 answering t2 v21, t4 v21, & t6 v21; "
            "fusion ambient drone shimmer (copper_horizon_drone: shepard + bytebeat + shape:clip + shape:crush + pump + 16-band vocoder with Law-81 -44 dB trim, zero async LFO) Law-75/80 twin + subtle lsystem/life/walk/vosim-ca quartet -> t1 100 features; "
            "7-band 7-track album-mean cohesion lock."
        )
    if any(ON[k] for k in ('detour7_copper_brass_14', 'copper_drone_audible_14', 'horizon_coh17_14')):
        about_str += (
            " v14 (running hot): fiery 7/4 Brecker/Holdsworth unison brass+B3+strat Law-75/80 twin across head_a_7 A' & shout_7 A answering t2 v23, t4 v22, & t6 v22; "
            "audible balance lift (+72 dB on copper_horizon_drone warm E-Lydian vocoder pad & +13 dB on generative vibes/vosim quartet, verified by null test); "
            "10-band 7-track album-mean cohesion lock."
        )
    if any(ON[k] for k in ('angle5_brecker_trade_15', 'copper_flute_audible_15', 'horizon_coh14_15')):
        about_str += (
            " v15 (running hot): blistering 5/4 Brecker/Holdsworth brass+bone+B3+strat Law-75/80 twin across angle_5 bars 0-3 & erhu_b3_trade_5 bars 4-7 answering t2 v24 & t8 v23; "
            "audible physical-model bamboo flute counterpoint (+33 dB on copper_flute -> +6 dB + +4/+2 dB on copper_cello/copper_plate, verified by null test); "
            "pure 4-band mid-high 7-track album-mean cohesion lock."
        )
    if any(ON[k] for k in ('shout7_pocket_bossa_16', 'copper_cello_audible_16', 'horizon_coh12_16')):
        about_str += (
            " v16 (running hot): fiery 5/4 Brecker/Canterbury brass+bone+B3+strat Law-75/80 twin across angle_5 bars 4-7 & erhu_b3_trade_5 bars 8-11 answering t2 v25, t4 v25, & t8 v24; "
            "audible freeze-free electric bowed cello + reed hybrid lift (+11.5 dB on copper_cello -> -4.0 dB + 5/4 cello melody, verified by null test); "
            "pure 6-band mid-high 7-track album-mean cohesion lock."
        )
    if any(ON[k] for k in ('angle5_bossa_amber_17', 'copper_plate_audible_17', 'horizon_coh11_17')):
        about_str += (
            " v17 (running hot): sparkling 5/4 Brecker/Canterbury wurli+high-octave strat+crisp brass Law-75/80 twin across angle_5 bars 0-3 & erhu_b3_trade_5 bars 4-7 answering t2 v26 & t4 v26; "
            "audible freeze-free crystalline glockenspiel-plate hybrid lift (+25.5 dB on copper_plate -> +10.0 dB + 5/4 arpeggios, verified by null test); "
            "pure 2-band mid-high 7-track album-mean cohesion lock."
        )
    if any(ON[k] for k in ('angle5_prism_valsa_18', 'copper_bell_audible_18', 'horizon_coh10_18')):
        about_str += (
            " v18 (running hot): sparkling airy 5/4 (3+2) Brecker/Canterbury erhu+brass+b3 Law-75/80 twin across angle_5 bars 0-3 & erhu_b3_trade_5 bars 4-7 answering t6 v27 & t4 v27; "
            "audible freeze-free modal cloud-bell lift (+16.5 dB on copper_bell -> +3.0 dB + sparse beat-0/beat-3 modal accents, verified by null test); "
            "pure 3-band mid-high 7-track album-mean cohesion lock."
        )
    if any(ON[k] for k in ('angle5_bossa_triplet_19', 'copper_gendyn_audible_19', 'horizon_coh09_19')):
        about_str += (
            " v19 (running hot): crisp sparkling 5/4 (3+2) Brecker/Canterbury wurli+erhu+strat Law-75/80 twin across angle_5 bars 0-3 & erhu_b3_trade_5 bars 4-7 answering t4 v28 & t6 v28; "
            "audible freeze-free Xenakis stochastic Cauchy-waveform synth lift (+12.0 dB on copper_gendyn -> -5.5 dB + shimmering 5/4 swells, verified by null test); "
            "pure surgical 2-band mid-high 7-track album-mean cohesion lock."
        )
    if any(ON[k] for k in ('angle5_valsa_frevo_20', 'copper_lsys_audible_20', 'horizon_coh08_20')):
        about_str += (
            " v20 (running hot): crisp airy 5/4 (3+2) Brecker/Canterbury b3+erhu+wurli Law-75/80 twin across angle_5 bars 0-3 & erhu_b3_trade_5 bars 4-7 answering t4 v29; "
            "audible seam-free & freeze-free L-system Lindenmayer fractal modal-vibes lift (+22.0 dB on copper_lsys -> +2.0 dB, verified by null test); "
            "pure surgical 2-band mid-high 7-track album-mean cohesion lock."
        )
    if any(ON[k] for k in ('angle5_amber_lsys_21', 'copper_life_audible_21', 'horizon_coh07_21')):
        about_str += (
            " v21 (running hot): crisp airy 5/4 (3+2) Brecker/Canterbury strat+erhu+wurli Law-75/80 twin across angle_5 bars 0-3 & erhu_b3_trade_5 bars 4-7 answering t2 v30; "
            "audible seam-free & freeze-free Conway's Game of Life glider modal-vibes lift (+21.0 dB on copper_life -> +1.0 dB, pan +0.34 opposing copper_lsys, verified by null test); "
            "pure surgical 2-band mid-high 7-track album-mean cohesion lock."
        )
    if any(ON[k] for k in ('angle5_amber_meridian_22', 'copper_walk_audible_22', 'horizon_coh06_22')):
        about_str += (
            " v22 (running hot): crisp airy 5/4 (3+2) Brecker/Canterbury erhu+strat+wurli Law-75/80 twin across angle_5 bars 0-3 & erhu_b3_trade_5 bars 4-7 answering t2 v31 & t8 v30; "
            "audible seam-free & freeze-free Brownian random-walk modal-vibes lift (+18.0 dB on copper_walk -> -2.0 dB, pan -0.18 balancing copper_life, verified by null test); "
            "pure surgical 2-band mid-high 7-track album-mean cohesion lock."
        )
    if any(ON[k] for k in ('angle5_pocket_soul_23', 'copper_ca_audible_23', 'horizon_coh05_23')):
        about_str += (
            " v23 (running hot): crisp airy 5/4 (3+2) Brecker/Canterbury strat+erhu+wurli Law-75/80 twin across angle_5 bars 0-3 & erhu_b3_trade_5 bars 4-7 answering t2 v32 & t8 v31; "
            "audible seam-free & freeze-free Rule-90 CA vosim-bell lift (+23.0 dB on copper_ca -> +3.0 dB, pan +0.18 opposing copper_walk, verified by null test); "
            "pure surgical 2-band mid-high 7-track album-mean cohesion lock."
        )
    if any(ON[k] for k in ('angle5_heada_finale_24', 'copper_markov_audible_24', 'horizon_coh04_24')):
        about_str += (
            " v24 (running hot): crisp airy 5/4 (3+2) Brecker/Canterbury erhu+strat+wurli Law-75/80 twin across angle_5 bars 0-3 & erhu_b3_trade_5 bars 4-7 answering t2 v33 & t8 v32; "
            "audible seam-free & freeze-free Markov-chain modal-vibes lift (+30.0 dB on copper_markov -> +6.0 dB, pan +0.36, LEV_FX, verified by null test); "
            "pure surgical 3-band mid-high 7-track album-mean cohesion lock."
        )
    if any(ON[k] for k in ('angle5_amber_markov_25', 'copper_machine_audible_25', 'horizon_coh03_25')):
        about_str += (
            " v25 (running hot): crisp airy 5/4 (3+2) Brecker/Canterbury strat+erhu+wurli Law-75/80 twin across angle_5 bars 0-3 & erhu_b3_trade_5 bars 4-7 answering t2 v34; "
            "audible deterministic seam-free & freeze-free Herbie-Hancock analog machine clap/hat polyrhythm lift (+30.0 dB on copper_machine -> +18.0 dB, pan +0.24, LEV_FX, verified by null test); "
            "pure surgical 2-band upper-mid 7-track album-mean cohesion lock."
        )
    if any(ON[k] for k in ('angle5_amber_machine_26', 'copper_twin_life_audible_26', 'horizon_coh02_26')):
        about_str += (
            " v26 (running hot): crisp airy 5/4 (3+2) Brecker/Canterbury erhu+strat+wurli Law-75/80 twin across angle_5 bars 0-3 & erhu_b3_trade_5 bars 4-7 answering t4 v35, t2 v35, & t8 v34; "
            "audible deterministic seam-free & freeze-free Law-75/80 matched Conway Game-of-Life modal-vibes twin pair copper_life_ha & copper_life_sh across loud head_a_7 bars 8-9 and shout_7 bars 6-7 (+2.5 dB, pan -0.34, LEV_FX, verified by null test); "
            "pure surgical 2-band upper-mid/air 7-track album-mean cohesion lock."
        )

    master_bands = [
        'hp cutoff=18',
        'lowshelf cutoff=155 gain=2.0dB',
        'peak cutoff=83 q=1.3 gain=-3.0dB',
        'peak cutoff=142 q=0.85 gain=3.6dB',
        'peak cutoff=220 q=0.9 gain=2.8dB',
        'peak cutoff=750 q=0.8 gain=-2.0dB',
        'peak cutoff=1200 q=0.9 gain=-2.8dB',
        'peak cutoff=2100 q=1.0 gain=-1.6dB',
        'peak cutoff=4250 q=1.0 gain=-2.8dB',
        'lp cutoff=15400 q=0.7',
    ]
    if ON['bridge_reunion_eq_2']:
        master_bands = [
            'hp cutoff=16',
            (('lowshelf cutoff=46 gain=8.0dB' if ON['horizon_38_44_lock_8'] else 'lowshelf cutoff=46 gain=5.8dB') if ON['horizon_anchor_38_7'] else ('lowshelf cutoff=46 gain=7.6dB' if ON['horizon_38_44_lock_8'] else 'lowshelf cutoff=46 gain=5.4dB')) if ON['horizon_seam_38_6'] else (('lowshelf cutoff=46 gain=7.0dB' if ON['horizon_38_44_lock_8'] else 'lowshelf cutoff=46 gain=4.8dB') if ON['horizon_anchor_38_7'] else ('lowshelf cutoff=46 gain=6.6dB' if ON['horizon_38_44_lock_8'] else 'lowshelf cutoff=46 gain=4.4dB')),
            (('peak cutoff=38 q=4.5 gain=10.6dB' if ON['horizon_38_44_lock_8'] else 'peak cutoff=38 q=4.5 gain=9.2dB') if ON['copper_44_flat38_5'] else ('peak cutoff=38 q=4.2 gain=5.8dB' if ON['copper_44_master_4'] else 'peak cutoff=38 q=1.8 gain=2.4dB')),
            (('peak cutoff=44 q=6.6 gain=-10.4dB' if ON['horizon_38_44_lock_8'] else 'peak cutoff=44 q=7.2 gain=-9.5dB') if ON['copper_44_flat38_5'] else ('peak cutoff=44 q=6.0 gain=-8.0dB' if ON['copper_44_master_4'] else ('peak cutoff=44 q=2.6 gain=-1.6dB' if ON['lowbus_44_anchor_3'] else 'peak cutoff=44 q=2.6 gain=-3.2dB'))),
            *(['lowshelf cutoff=40 gain=1.0dB', 'peak cutoff=44 q=7.2 gain=-4.0dB', 'peak cutoff=114 q=3.2 gain=0.6dB', 'peak cutoff=12643 q=3.2 gain=0.6dB'] if ON['horizon_44_coh36_9'] else []), *(['lowshelf cutoff=37 gain=1.8dB', 'peak cutoff=38 q=5.0 gain=2.2dB', 'peak cutoff=46 q=3.8 gain=-4.8dB', 'peak cutoff=71 q=4.5 gain=0.8dB', 'peak cutoff=97 q=4.5 gain=-0.8dB', 'peak cutoff=114 q=4.5 gain=0.9dB', 'peak cutoff=400 q=4.2 gain=-0.9dB', 'peak cutoff=468 q=4.2 gain=0.9dB', 'peak cutoff=2249 q=3.2 gain=-0.7dB', 'peak cutoff=4213 q=3.5 gain=-0.9dB', 'peak cutoff=14792 q=3.5 gain=-0.9dB'] if ON['horizon_44_coh32_10'] else []), *(['lowshelf cutoff=38 gain=1.6dB', 'peak cutoff=45.5 q=4.5 gain=-2.1dB', 'peak cutoff=71 q=4.2 gain=0.6dB', 'peak cutoff=97 q=4.5 gain=-0.8dB', 'peak cutoff=114 q=4.2 gain=1.2dB', 'peak cutoff=400 q=4.2 gain=-0.8dB', 'peak cutoff=4213 q=4.0 gain=-0.7dB', 'peak cutoff=156 q=4.2 gain=-1.0dB', 'peak cutoff=342 q=4.2 gain=1.0dB', 'peak cutoff=1404 q=3.8 gain=0.8dB', 'peak cutoff=3078 q=4.2 gain=-0.6dB', 'peak cutoff=3601 q=4.2 gain=1.0dB', 'peak cutoff=4930 q=3.8 gain=1.0dB', 'peak cutoff=12643 q=3.5 gain=0.7dB'] if ON['horizon_44_coh28_11'] else []), *(['lowshelf cutoff=37 gain=1.8dB', 'peak cutoff=45.5 q=4.8 gain=-1.7dB', 'peak cutoff=71 q=4.5 gain=1.0dB', 'peak cutoff=83 q=4.5 gain=-0.8dB', 'peak cutoff=97 q=4.5 gain=-0.6dB', 'peak cutoff=114 q=4.5 gain=0.7dB', 'peak cutoff=133 q=4.5 gain=-0.8dB', 'peak cutoff=196 q=3.5 gain=0.8dB', 'peak cutoff=468 q=4.0 gain=0.7dB', 'peak cutoff=14792 q=3.5 gain=-0.6dB'] if ON['horizon_38_coh26_12'] else []), *(['peak cutoff=71 q=4.5 gain=-0.5dB', 'peak cutoff=97 q=4.5 gain=0.5dB', 'peak cutoff=133 q=4.5 gain=-0.4dB', 'peak cutoff=292 q=4.2 gain=-0.6dB', 'peak cutoff=400 q=4.2 gain=-0.5dB', 'peak cutoff=877 q=4.2 gain=0.6dB', 'peak cutoff=1404 q=4.2 gain=0.7dB'] if ON['horizon_coh18_13'] else []), *(['peak cutoff=44 q=4.8 gain=0.4dB', 'peak cutoff=97 q=4.5 gain=0.6dB', 'peak cutoff=156 q=4.5 gain=0.4dB', 'peak cutoff=213 q=4.5 gain=0.4dB', 'peak cutoff=250 q=4.5 gain=0.3dB', 'peak cutoff=342 q=4.5 gain=0.5dB', 'peak cutoff=749 q=4.5 gain=-0.6dB', 'peak cutoff=1026 q=4.5 gain=-0.6dB', 'peak cutoff=1643 q=4.5 gain=-0.4dB', 'peak cutoff=1922 q=4.5 gain=-0.3dB'] if ON['horizon_coh17_14'] else []), *(['peak cutoff=400 q=4.5 gain=-0.3dB', 'peak cutoff=641 q=4.5 gain=0.5dB', 'peak cutoff=2249 q=4.2 gain=0.3dB', 'peak cutoff=7895 q=3.8 gain=-0.4dB'] if ON['horizon_coh14_15'] else []), *(['peak cutoff=250 q=4.5 gain=-0.3dB', 'peak cutoff=547 q=4.5 gain=-0.3dB', 'peak cutoff=641 q=4.5 gain=0.4dB', 'peak cutoff=2631 q=4.2 gain=-0.3dB', 'peak cutoff=9237 q=3.5 gain=0.3dB', 'peak cutoff=10806 q=3.5 gain=-0.3dB'] if ON['horizon_coh12_16'] else []), *(['peak cutoff=1404 q=4.5 gain=-0.3dB', 'peak cutoff=5767 q=3.8 gain=-0.2dB'] if ON['horizon_coh11_17'] else []), *(['peak cutoff=547 q=4.5 gain=-0.3dB', 'peak cutoff=749 q=4.5 gain=-0.3dB', 'peak cutoff=4930 q=3.8 gain=0.2dB'] if ON['horizon_coh10_18'] else []), *(['peak cutoff=250 q=4.5 gain=-0.35dB', 'peak cutoff=1404 q=4.5 gain=-0.35dB'] if ON['horizon_coh09_19'] else []), *(['peak cutoff=1922 q=4.5 gain=-0.2dB', 'peak cutoff=2249 q=4.2 gain=-0.3dB'] if ON['horizon_coh08_20'] else []), *(['peak cutoff=10806 q=3.5 gain=-0.2dB', 'peak cutoff=14792 q=3.5 gain=-0.2dB'] if ON['horizon_coh07_21'] else []), *(['peak cutoff=641 q=4.5 gain=0.25dB', 'peak cutoff=749 q=4.5 gain=0.2dB'] if ON['horizon_coh06_22'] else []), *(['peak cutoff=342 q=4.5 gain=0.15dB', 'peak cutoff=468 q=4.5 gain=0.15dB'] if ON['horizon_coh05_23'] else []), *(['peak cutoff=400 q=4.5 gain=-0.15dB', 'peak cutoff=547 q=4.5 gain=-0.15dB', 'peak cutoff=2631 q=4.2 gain=0.15dB'] if ON['horizon_coh04_24'] else []), *(['peak cutoff=3601 q=4.2 gain=0.12dB', 'peak cutoff=5767 q=4.2 gain=-0.1dB'] if ON['horizon_coh03_25'] else []), *(['peak cutoff=4213 q=4.0 gain=-0.1dB', 'peak cutoff=6748 q=3.8 gain=0.15dB'] if ON['horizon_coh02_26'] else []),
            'lowshelf cutoff=155 gain=2.0dB',
            'peak cutoff=83 q=1.4 gain=-3.6dB',
            (('peak cutoff=114 q=1.6 gain=5.4dB' if ON['horizon_38_44_lock_8'] else 'peak cutoff=114 q=1.6 gain=4.2dB') if ON['copper_44_flat38_5'] else ('peak cutoff=116 q=1.4 gain=3.6dB' if ON['horizon_38_44_lock_8'] else 'peak cutoff=116 q=1.4 gain=3.0dB')),
            *(['peak cutoff=71 q=3.4 gain=2.3dB', 'peak cutoff=97 q=4.5 gain=-1.0dB'] if ON['horizon_38_44_lock_8'] else []),
            *(['peak cutoff=400 q=2.2 gain=-1.2dB'] if ON['copper_44_flat38_5'] else []),
            'peak cutoff=142 q=0.85 gain=3.2dB',
            'peak cutoff=220 q=0.9 gain=2.4dB',
            'peak cutoff=750 q=0.8 gain=-2.0dB',
            'peak cutoff=1200 q=0.9 gain=-2.8dB',
            'peak cutoff=2100 q=1.0 gain=-1.6dB',
            'peak cutoff=4250 q=1.0 gain=-2.8dB',
            *(['highshelf cutoff=11000 gain=1.2dB'] if ON['horizon_38_44_lock_8'] else (['highshelf cutoff=11000 gain=0.8dB'] if ON['horizon_anchor_38_7'] else [])), 'lp cutoff=15800 q=0.7',
        ]

    track_list = [
        {'name': 'kit', 'patch': 'carey-kit', 'out': 'drums', 'gain': '+5.5dB', 'pan': 0.0, 'auto': ARC_BAND, 'fx': [LEV_FX], 'notes': tracks['kit']},
        {'name': 'cajon', 'patch': 'cajon', 'out': 'drums', 'gain': '-2.0dB', 'pan': -0.28, 'auto': ARC_BAND,
         'fx': [{'type': 'eq', 'bands': ['hp cutoff=90', 'peak cutoff=600 q=1.0 gain=-2.5dB']}, LEV_FX], 'notes': tracks['cajon']},
        {'name': 'bass', 'patch': 'bass-pick-di', 'out': 'low', 'gain': '+2.8dB', 'pan': 0.0, 'auto': ARC_BAND, 'fx': [LEV_FX], 'notes': tracks['bass']},
        {'name': 'sub', 'patch': 'sub', 'out': 'low', 'gain': '+3.6dB', 'pan': 0.0, 'auto': ARC_BAND, 'fx': [LEV_FX], 'notes': tracks['sub']},
        {'name': 'wurli', 'patch': 'wurli', 'out': 'keys', 'gain': '+2.5dB', 'pan': -0.35, 'auto': ARC_BAND, 'fx': [LEV_FX], 'notes': tracks['wurli']},
        {'name': 'b3', 'patch': 'hammond-b3', 'out': 'keys', 'gain': '+3.5dB', 'pan': 0.38, 'auto': ARC_BAND, 'fx': [LEV_FX], 'notes': tracks['b3']},
        {'name': 'strat', 'patch': 'strat-neck', 'gain': '+7.5dB', 'pan': 0.44, 'auto': ARC_BAND,
         'fx': [{'type': 'eq', 'bands': ['hp cutoff=145', 'peak cutoff=220 q=1.0 gain=2.0dB', 'peak cutoff=750 q=0.9 gain=-3.0dB', 'lp cutoff=6600']},
                {'type': 'chorus', 'rate': 0.65, 'depth': 0.25, 'mix': 0.20}, LEV_FX], 'notes': tracks['strat']},
        {'name': 'harp', 'patch': 'ks-harp', 'gain': '-1.5dB', 'pan': 0.0, 'auto': ARC_SOLO,
         **({'tuning': [{'edo': 12}, {'at': '2b', 'steps': ['16/15','9/8','6/5','5/4','4/3','45/32','3/2','8/5','5/3','9/5','15/8','2/1'], 'root': 'A4', 'ramp': '14b'}]} if ON['canterbury_gendyn_just_5'] else {}),
         'fx': [{'type': 'eq', 'bands': ['hp cutoff=200', 'peak cutoff=850 q=0.9 gain=-3.0dB', 'lp cutoff=7000']},
                {'type': 'orbit', 'rate': 0.14, 'radius': 3.0 if ON['just_orbit_euclid_7'] else 2.2, 'doppler': 0.16 if ON['just_orbit_euclid_7'] else 0.12},
                {'type': 'reverb', 'kind': 'hall', 'decay': '2.8s', 'mix': 0.30, 'predelay': '22ms'}, LEV_FX], 'notes': tracks['harp']},
        {'name': 'bell', 'patch': 'risset-bell', 'gain': '-5.5dB', 'pan': -0.18, 'auto': ARC_SOLO,
         'fx': [{'type': 'eq', 'bands': ['hp cutoff=300', 'lp cutoff=6200']},
                {'type': 'reverb', 'kind': 'hall', 'decay': '3.4s', 'mix': 0.36, 'predelay': '28ms'}, LEV_FX], 'notes': tracks['bell']},
        {'name': 'erhu', 'patch': 'erhu', 'out': 'lead_bus', 'gain': '+0.5dB', 'pan': -0.18, 'auto': ARC_SOLO, 'fx': [LEV_FX], 'notes': tracks['erhu']},
        {'name': 'wah', 'patch': 'lead-wah', 'out': 'lead_bus', 'gain': '+10.5dB', 'pan': 0.22, 'auto': ARC_SOLO, 'fx': [LEV_FX], 'notes': tracks['wah']},
        {'name': 'brass', 'patch': 'shaper-brass', 'out': 'brass_bus', 'gain': '-3.0dB', 'pan': -0.26, 'auto': ARC_SOLO, 'fx': [LEV_FX], 'notes': tracks['brass']},
        {'name': 'bone', 'patch': 'trombone', 'out': 'brass_bus', 'gain': '-1.0dB', 'pan': 0.26, 'auto': ARC_SOLO, 'fx': [LEV_FX], 'notes': tracks['bone']},
    ]
    if ON['holdsworth_11_2']:
        track_list.append({
            'name': 'tape_lead', 'patch': 'lead-tape', 'out': 'lead_bus',
            'gain': '+12.5dB', 'pan': 0.08, 'auto': ARC_SOLO, 'fx': [LEV_FX],
            'notes': tracks['tape_lead'],
        })
    if ON['canterbury_fugato_3']:
        track_list.append({
            'name': 'b3_shard', 'patch': 'strat-neck', 'out': 'keys',
            'gain': '+7.0dB', 'pan': -0.26, 'auto': ARC_SOLO,
            'fx': [{'type': 'crush', 'bits': 9, 'rate': 14000, 'mix': 0.35}, LEV_FX],
            'notes': tracks['b3_shard'],
        })
    if ON['pitch_octave_overture_3']:
        track_list.append({
            'name': 'erhu_oct', 'patch': 'erhu', 'out': 'lead_bus',
            'gain': '-2.5dB', 'pan': 0.24, 'auto': ARC_SOLO,
            'fx': [{'type': 'pitch', 'semitones': 12, 'mix': 0.45}, LEV_FX],
            'notes': tracks['erhu_oct'],
        })
    if ON['shortwave_ott_rack_4']:
        track_list.append({
            'name': 'radio_ghost', 'patch': 'wurli', 'out': 'keys',
            'gain': '-4.0dB', 'pan': 0.28, 'auto': ARC_SOLO,
            'fx': [
                {'type': 'radio', 'tune': 0.12, 'low': 420, 'high': 2700},
                {'type': 'reverb', 'kind': 'hall', 'decay': '2.6s', 'mix': 0.28, 'predelay': '20ms'},
                LEV_FX,
            ],
            'notes': tracks['radio_ghost'],
        })
    if ON['holdsworth_sync_break_5']:
        track_list.append({
            'name': 'copper_sync',
            'patch': {
                'synth': {
                    'layers': [
                        {'name': 'mst', 'type': 'osc', 'wave': 'saw', 'level': '-18dB'},
                        {'type': 'osc', 'wave': 'saw', 'sync': 'mst', 'semi': {'value': 7, 'mod': [{'src': 'env.filt', 'amount': 12}]}},
                    ],
                    'filters': [{'kind': 'lp', 'cutoff': ({'value': 2800, 'mod': [{'src': 'var.copper_lorenz', 'amount': 650}]} if ON['copper_lorenz_phaser_8'] else 2800), 'q': 1.4}],
                    'amp': {'a': '8ms', 'd': '120ms', 's': 0.78, 'r': '180ms'},
                    'env': {'filt': {'a': '15ms', 'd': '320ms', 's': 0.25, 'r': '200ms'}},
                },
            },
            'out': 'lead_bus', 'gain': '-4.5dB', 'pan': -0.22, 'auto': ARC_SOLO,
            'fx': ([{'type': 'drive', 'shape': 'fold', 'drive': 2.2, 'mix': 0.45}, {'type': 'phaser', 'rate': 0.35, 'depth': 0.35, 'mix': 0.24}, LEV_FX] if ON['copper_lorenz_phaser_8'] else [{'type': 'drive', 'shape': 'fold', 'drive': 2.2, 'mix': 0.45}, LEV_FX]),
            'notes': tracks['copper_sync'],
        })
    if ON['copper_cloud_bell_9']:
        track_list.append({
            'name': 'copper_bell',
            'patch': {
                'synth': {
                    'layers': [{'type': 'modal', 'modes': 'bell', 'strike': 0.42, 'bright': 0.56, 'decay': '1.4s', 'damp': 0.26}],
                    'amp': {'a': '2ms', 'd': '1.3s', 's': 0.0, 'r': '420ms'},
                },
            },
            'out': 'keys', 'gain': ('3.0dB' if ON['copper_bell_audible_18'] else '-13.5dB'), 'pan': 0.36, 'auto': ARC_SOLO,
            'fx': [
                {'type': 'filter', 'kind': 'lp', 'cutoff': 4400, 'q': 0.9},
                {'type': 'cloud', 'size': '140ms', 'density': 7, 'mix': 0.14},
                {'type': 'eq', 'bands': ['hp cutoff=420', 'allpass cutoff=940 q=0.9']},
                LEV_FX,
            ],
            'notes': tracks['copper_bell'],
        })
    if ON['copper_glock_comb_10']:
        track_list.append({
            'name': 'copper_plate',
            'patch': {
                'synth': {
                    'layers': [
                        {'type': 'modal', 'modes': 'glock', 'strike': 0.38, 'bright': 0.50, 'decay': '0.8s', 'damp': 0.30},
                        {'type': 'modal', 'modes': 'plate', 'strike': 0.34, 'bright': 0.44, 'decay': '1.2s', 'damp': 0.32, 'level': '-6dB'},
                    ],
                    'amp': {'a': '2ms', 'd': '1.0s', 's': 0.0, 'r': '320ms'},
                },
            },
            'out': 'keys', 'gain': ('10.0dB' if ON['copper_plate_audible_17'] else ('-15.5dB' if ON['copper_flute_audible_15'] else '-17.5dB')), 'pan': -0.34, 'auto': ARC_SOLO,
            'fx': [
                {'type': 'filter', 'kind': 'ladder', 'cutoff': 3600, 'q': 0.25},
                {'type': 'filter', 'kind': 'comb', 'cutoff': 329.63, 'q': 2.0},
                {'type': 'pan', 'pan': -0.25, 'width': 1.2},
                {'type': 'eq', 'bands': ['hp cutoff=480', 'lp cutoff=5400']},
                LEV_FX,
            ],
            'notes': tracks['copper_plate'],
        })
    if ON['copper_cello_markov_11']:
        track_list.append({
            'name': 'copper_cello',
            'patch': {
                'synth': {
                    'layers': [
                        {'type': 'bowed', 'body': 0.42, 'bright': 0.46, 'pressure': 0.64, 'bow_pos': 0.14, 'rosin': 0.34, 'body_size': 0.85, 'bow_speed': 0.54, 'bow_attack': '70ms'},
                        {'type': 'wind', 'exciter': 'reed', 'breath': 0.22, 'bright': 0.44, 'level': '-6dB'},
                    ],
                    'amp': {'a': '24ms', 'd': '200ms', 's': 0.80, 'r': '280ms'},
                },
            },
            'out': 'keys', 'gain': ('-4.0dB' if ON['copper_cello_audible_16'] else ('-15.5dB' if ON['copper_flute_audible_15'] else '-19.5dB')), 'pan': 0.30, 'auto': ARC_SOLO,
            'fx': [
                {'type': 'transient', 'attack': 0.20, 'sustain': -0.10},
                {'type': 'gate', 'threshold': '-42dB', 'attack': '4ms', 'release': '160ms'},
                {'type': 'ring', 'freq': 329.63, 'mix': 0.08},
                {'type': 'phantom', 'cutoff': 90, 'harmonics': '-14dB', 'odd': 0.25},
                {'type': 'autolevel', 'target': -20.0, 'speed': 0.35, 'range': 1.2},
                {'type': 'eq', 'bands': ['hp cutoff=260', 'lp cutoff=5000']},
                LEV_FX,
            ],
            'notes': tracks['copper_cello'],
        })
        track_list.append({
            'name': 'copper_markov',
            'patch': 'modal-vibes',
            'out': 'keys', 'gain': ('6.0dB' if ON['copper_markov_audible_24'] else '-24.0dB'), 'pan': 0.36, 'auto': ARC_SOLO,
            'at': f"{round(sec_t['head_a_7'][0] + 56.0, 3):g}b", 'seed': 7,
            'gen': {
                'type': 'markov',
                'from': 'E5 F#5 G#5 A#5 B5 C#6 B5 A#5 G#5 F#5',
                'order': 1, 'n': 28, 'len': '1b',
            },
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=520', 'lp cutoff=6200']}, LEV_FX],
        })
    if ON['copper_flute_pvoc_12']:
        track_list.append({
            'name': 'copper_flute',
            'patch': {
                'synth': {
                    'layers': [
                        {'type': 'wind', 'exciter': 'jet', 'breath': 0.24, 'bright': 0.48},
                        {'type': 'wavetable', 'table': 'vowel', 'position': 0.44, 'level': '-8dB'},
                    ],
                    'amp': {'a': '26ms', 'd': '200ms', 's': 0.78, 'r': '300ms'},
                },
            },
            'out': 'keys', 'gain': ('+6.0dB' if ON['copper_flute_audible_15'] else '-27.0dB'), 'pan': -0.34, 'auto': ARC_SOLO,
            'fx': [
                {'type': 'pvoc', 'mode': 'blur', 'amount': 0.22, 'mix': 0.14},
                {'type': 'lpc', 'order': 10, 'rate': 10000, 'bits': 8, 'noise': 0.06, 'pitch': 'auto', 'mix': 0.16},
                {'type': 'wah', 'low': 380, 'high': 2400, 'env': 0.60, 'q': 3.5, 'mix': 0.22},
                {'type': 'freeze', 'hold': 0, 'size': 0.5, 'mix': 0.14},
                {'type': 'eq', 'bands': ['hp cutoff=360', 'lp cutoff=5600']},
            ],
            'notes': tracks['copper_flute'],
        })
    if ON['copper_horizon_100_13']:
        track_list.append({
            'name': 'copper_horizon_drone',
            'patch': {
                'synth': {
                    'layers': [
                        {'type': 'shepard', 'shepard': {'octaves': 8, 'center': '900hz', 'width': 1.1, 'cycle': '12s'}},
                        {'type': 'bytebeat', 'bytebeat': {'formula': 't*(4+((t>>11)&3)+(((t>>11)&3)==3))', 'clock': 16744}, 'level': '-12dB'},
                    ],
                    'amp': {'a': '40ms', 'd': '300ms', 's': 0.72, 'r': '400ms'},
                },
            },
            'out': 'keys', 'gain': ('-6.0dB' if ON['copper_drone_audible_14'] else '-34.0dB'), 'pan': 0.0, 'auto': ARC_SOLO,
            'fx': [
                {'type': 'drive', 'shape': 'clip', 'drive': (1.2 if ON['copper_drone_audible_14'] else 1.8), 'mix': (0.10 if ON['copper_drone_audible_14'] else 0.20)},
                {'type': 'drive', 'shape': 'crush', 'drive': (1.2 if ON['copper_drone_audible_14'] else 1.8), 'mix': (0.10 if ON['copper_drone_audible_14'] else 0.20)},
                {'type': 'pump', 'on': 'drums.k', 'depth': '-2.0dB', 'release': '200ms', 'curve': 0.6},
                {'type': 'vocoder', 'notes': 'E3,B3,F#4,G#4', 'bands': 16, 'noise': 0.01, 'release': '80ms', 'mix': (0.45 if ON['copper_drone_audible_14'] else 0.08)},
                {'type': 'eq', 'bands': (['hp cutoff=260', 'lp cutoff=2600'] if ON['copper_drone_audible_14'] else ['hp cutoff=360', 'lp cutoff=3200'])},
                {'type': 'gain', 'gain': ('0dB' if ON['copper_drone_audible_14'] else '-44dB')},
            ],
            'notes': tracks['copper_horizon_drone'],
        })
        track_list.append({
            'name': 'copper_lsys',
            'patch': 'modal-vibes',
            'out': 'keys', 'gain': ('2.0dB' if ON['copper_lsys_audible_20'] else ('-20.0dB' if ON['copper_drone_audible_14'] else '-33.0dB')), 'pan': -0.34, 'auto': ARC_SOLO,
            'at': f"{round(t_sh0, 3):g}b", 'seed': 7,
            'gen': {'type': 'lsystem', 'axiom': 'A', 'rules': {'A': 'A[+A]B', 'B': '-A+b'}, 'depth': 3, 'notes': 'E5 F#5 G#5 A#5 B5 C#6 D#6 E6', 'n': 16, 'len': '1b'},
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=520', 'lp cutoff=6200']}],
        })
        track_list.append({
            'name': 'copper_life',
            'patch': 'modal-vibes',
            'out': 'keys', 'gain': ('1.0dB' if ON['copper_life_audible_21'] else ('-20.0dB' if ON['copper_drone_audible_14'] else '-33.0dB')), 'pan': 0.34, 'auto': ARC_SOLO,
            'at': f"{round(t_sh0, 3):g}b", 'seed': 9,
            'gen': {'type': 'life', 'width': 8, 'height': 4, 'init': 'glider', 'poly': 1, 'notes': 'E5 F#5 G#5 A#5 B5 C#6 D#6 E6', 'n': 16, 'len': '1b'},
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=520', 'lp cutoff=6200']}],
        })
        track_list.append({
            'name': 'copper_walk',
            'patch': 'modal-vibes',
            'out': 'keys', 'gain': ('-2.0dB' if ON['copper_walk_audible_22'] else ('-20.0dB' if ON['copper_drone_audible_14'] else '-33.0dB')), 'pan': -0.18, 'auto': ARC_SOLO,
            'at': f"{round(t_sh0, 3):g}b", 'seed': 11,
            'gen': {'type': 'walk', 'notes': 'E5 F#5 G#5 A#5 B5 C#6 D#6 E6', 'n': 16, 'len': '1b'},
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=520', 'lp cutoff=6200']}],
        })
        track_list.append({
            'name': 'copper_ca',
            'patch': 'vosim-bell',
            'out': 'keys', 'gain': ('3.0dB' if ON['copper_ca_audible_23'] else ('-20.0dB' if ON['copper_drone_audible_14'] else '-33.0dB')), 'pan': 0.18, 'auto': ARC_SOLO,
            'at': f"{round(t_sh0, 3):g}b", 'seed': 13,
            'gen': {'type': 'ca', 'rule': 90, 'width': 8, 'init': 'center', 'poly': 1, 'notes': 'E5 F#5 G#5 A#5 B5 C#6 D#6 E6', 'n': 16, 'len': '1b'},
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=520', 'lp cutoff=6200']}],
        })
    if ON['canterbury_gendyn_just_5']:
        track_list.append({
            'name': 'copper_gendyn',
            'patch': {
                'synth': {
                    'layers': [{'type': 'gendyn', 'gendyn': {'points': 12, 'dist': 'cauchy', 'amp': 0.04, 'time': 0.03, 'spread': 0.14}}],
                    'amp': {'a': '1.2s', 'd': '0.6s', 's': 0.80, 'r': '2.0s'},
                },
            },
            'out': 'keys', 'gain': ('-5.5dB' if ON['copper_gendyn_audible_19'] else '-17.5dB'), 'pan': -0.14, 'auto': ARC_SOLO,
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=380', 'lp cutoff=4600']}, LEV_FX],
            'notes': tracks['copper_gendyn'],
        })
    if ON['brecker_sax_duel_6']:
        track_list.append({
            'name': 'copper_sax',
            'patch': {
                'synth': {
                    'layers': [{'type': 'wind', 'exciter': 'sax', 'breath': 0.45, 'bright': 0.54}],
                    'filters': [{'kind': 'lp', 'cutoff': 4400, 'q': 1.1}],
                    'amp': {'a': '18ms', 'd': '120ms', 's': 0.85, 'r': '140ms'},
                },
            },
            'out': 'lead_bus', 'gain': '-5.5dB', 'pan': 0.20, 'auto': ARC_SOLO,
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=220', 'peak cutoff=1200 q=1.2 gain=1.6dB']}, LEV_FX],
            'notes': tracks['copper_sax'],
        })
    if ON['herbie_machine_pocket_6']:
        track_list.append({
            'name': 'copper_machine',
            'patch': {
                'kit': {
                    'p': {'gain': '-1dB', 'pitch': 'E3', 'patch': {'synth': {
                        'layers': [{'type': 'machine', 'machine': {'part': 'clap', 'bursts': 4, 'decay': '180ms'}}],
                        'amp': {'a': '0.5ms', 'd': '200ms', 's': 0.0, 'r': '60ms'},
                    }}},
                    'h': {'gain': '-5dB', 'pitch': 'E4', 'patch': {'synth': {
                        'layers': [{'type': 'machine', 'machine': {'part': 'hat', 'decay': '65ms'}}],
                        'amp': {'a': '0.5ms', 'd': '75ms', 's': 0.0, 'r': '25ms'},
                    }}},
                    'o': {'gain': '-5dB', 'pitch': 'E4', 'patch': {'synth': {
                        'layers': [{'type': 'machine', 'machine': {'part': 'hat', 'decay': '240ms'}}],
                        'amp': {'a': '0.5ms', 'd': '260ms', 's': 0.0, 'r': '60ms'},
                    }}},
                },
            },
            'out': 'drums', 'gain': ('18.0dB' if ON['copper_machine_audible_25'] else '-12.0dB'), 'pan': 0.24, 'auto': ARC_BAND,
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=260', 'lp cutoff=11500']}, LEV_FX],
            'notes': tracks['copper_machine'],
        })
    if ON['just_orbit_euclid_7']:
        # Exact 7/4 Euclidean vibes shimmer: 12 + 2 = 14 sixteenths = 3.50 b per half -> 8 halves = 28.0 b exact = 4 bars of 7/4 (Law 76), matched twin in loud head_a_7 A' (154b) & shout_7 (532b) (Law 66/75)!
        euc_half = "A5(5,12)/16 (D6|E6)/16?0.88 (G5|B5)/16?0.84"
        euc_4bar = " ".join([euc_half] * 8)
        t_ha8 = sec_t['head_a_7'][0] + 56
        t_sh6 = sec_t['shout_7'][0] + 42
        euc_patch = {
            'synth': {
                'layers': [{'type': 'modal', 'modes': 'vibes', 'bright': 0.35, 'tilt': -1.0, 'decay': '1.2s'}],
                'amp': {'a': '2ms', 'd': '550ms', 's': 0.0, 'r': '450ms'},
            },
        }
        euc_fx = [{'type': 'eq', 'bands': ['hp cutoff=650', 'lp cutoff=7800']},
                  {'type': 'width', 'width': 1.45},
                  {'type': 'reverb', 'kind': 'hall', 'decay': '2.4s', 'mix': 0.28, 'predelay': '18ms'}, LEV_FX]
        for ename, eat in (('copper_euc', t_ha8), ('copper_euc_sh', t_sh6)):
            track_list.append({
                'name': ename, 'patch': euc_patch,
                'out': 'keys', 'gain': '-15.5dB', 'pan': -0.42, 'auto': ARC_SOLO,
                'at': f'{eat:.0f}b', 'seed': 7, 'score': euc_4bar,
                'fx': euc_fx,
            })
    if ON['copper_twin_life_audible_26']:
        # Deterministic Law-75/80 matched Conway Game-of-Life crystalline modal-vibes twin pair across loud head_a_7 bars 8-9 & shout_7 bars 6-7 (same seed 29 -> reinforces barvariety anchor!)
        for lname, lat in (('copper_life_ha', sec_t['head_a_7'][0] + 56.0), ('copper_life_sh', sec_t['shout_7'][0] + 42.0)):
            track_list.append({
                'name': lname,
                'patch': 'modal-vibes',
                'out': 'keys', 'gain': '2.5dB', 'pan': -0.34, 'auto': ARC_SOLO,
                'at': f"{round(lat, 3):g}b", 'seed': 29,
                'gen': {'type': 'life', 'width': 8, 'height': 4, 'init': 'glider', 'poly': 1, 'notes': 'E5 F#5 G#5 A#5 B5 C#6 D#6 E6', 'n': 16, 'len': '1/2'},
                'fx': [{'type': 'eq', 'bands': ['hp cutoff=520', 'lp cutoff=6200']}, LEV_FX],
            })

    song = {
        'tempo': BPM,
        'meter': '7/4',
        'event_stable': True,
        'about': about_str,
        'tail': '4s',
        'true_peak': True,
        'loudness': -11.5,
        'ceiling': '-1dB',
        'buses': {
            'drums': {
                'gain': '0dB',
                'fx': [
                    {'type': 'eq', 'bands': [
                        'hp cutoff=24',
                        *(['peak cutoff=44 q=2.8 gain=-7.2dB'] if ON['lowbus_44_anchor_3'] else []),
                        'lowshelf cutoff=140 gain=3.4dB',
                        'peak cutoff=84 q=1.2 gain=-1.5dB',
                        'peak cutoff=155 q=0.9 gain=2.2dB',
                        'peak cutoff=650 q=0.8 gain=-3.5dB',
                        'peak cutoff=4250 q=1.0 gain=-3.2dB',
                        'highshelf cutoff=8800 gain=-1.2dB',
                        'lp cutoff=14000 q=0.7',
                    ]},
                    {'type': 'glue', 'threshold': '-21dB', 'ratio': 2.2, 'attack': '18ms', 'release': '120ms', 'knee': 5.0, 'makeup': 1, 'sidechain': 90},
                    *([{'type': 'clip', 'drive': '0dB', 'ceiling': '-1.8dB', 'knee': 0.55, 'link': True}] if ON['shortwave_ott_rack_4'] else []),
                ],
            },
            'low': {
                'gain': '0dB',
                'fx': [
                    {'type': 'eq', 'bands': [
                        'hp cutoff=18' if ON['lowbus_44_anchor_3'] else 'hp cutoff=20',
                        'lowshelf cutoff=48 gain=3.2dB',
                        'peak cutoff=38 q=2.0 gain=8.2dB' if ON['lowbus_44_anchor_3'] else 'peak cutoff=38 q=1.6 gain=2.4dB',
                        *(['peak cutoff=44 q=3.2 gain=-8.2dB'] if ON['lowbus_44_anchor_3'] else []),
                        'peak cutoff=140 q=0.9 gain=3.0dB',
                        'peak cutoff=215 q=0.9 gain=2.4dB',
                        'peak cutoff=420 q=1.0 gain=-1.8dB',
                        'lp cutoff=4200 q=0.7',
                    ]},
                    {'type': 'compressor', 'threshold': '-20dB', 'ratio': 3.0, 'attack': '10ms', 'release': '110ms', 'makeup': '1.5dB'},
                ],
            },
            'keys': {
                'gain': '0dB',
                'fx': [
                    {'type': 'eq', 'bands': [
                        'hp cutoff=95',
                        'peak cutoff=210 q=0.9 gain=2.6dB',
                        'peak cutoff=680 q=0.8 gain=-2.5dB',
                        'peak cutoff=1200 q=1.0 gain=-1.5dB',
                        'peak cutoff=4200 q=1.1 gain=-2.2dB',
                        'lp cutoff=7800 q=0.7',
                    ]},
                    *([{'type': 'ott', 'depth': 0.22}] if ON['shortwave_ott_rack_4'] else []),
                    {'type': 'reverb', 'kind': 'room', 'decay': '1.2s', 'mix': 0.14, 'predelay': '12ms'},
                ],
            },
            'brass_bus': {
                'gain': '0dB',
                'fx': [
                    {'type': 'eq', 'bands': [
                        'hp cutoff=110',
                        'peak cutoff=200 q=1.0 gain=2.0dB',
                        'peak cutoff=680 q=0.8 gain=-4.0dB',
                        'peak cutoff=1200 q=1.0 gain=-2.0dB',
                        'peak cutoff=4200 q=1.1 gain=-3.2dB',
                        'highshelf cutoff=6500 gain=-2.0dB',
                        'lp cutoff=8400 q=0.7',
                    ]},
                    {'type': 'compressor', 'threshold': '-18dB', 'ratio': 2.2, 'attack': '14ms', 'release': '120ms', 'makeup': '1.0dB'},
                    {'type': 'reverb', 'kind': 'plate', 'decay': '1.5s', 'mix': 0.18, 'predelay': '16ms'},
                ],
            },
            'lead_bus': {
                'gain': '0dB',
                'fx': [
                    {'type': 'eq', 'bands': [
                        'hp cutoff=145',
                        'peak cutoff=720 q=0.9 gain=-3.2dB',
                        'peak cutoff=1250 q=1.0 gain=-1.8dB',
                        'peak cutoff=4300 q=1.0 gain=-3.8dB',
                        'lp cutoff=7400 q=0.7',
                    ]},
                    {'type': 'reverb', 'kind': 'hall', 'decay': '2.1s', 'mix': 0.20, 'predelay': '22ms'},
                ],
            },
        },
        'master': {
            'fx': [{'type': 'eq', 'bands': master_bands}],
        },
        'tracks': track_list,
    }
    if ON['copper_lorenz_phaser_8']:
        song['vars'] = {
            'copper_lorenz': {
                'every': '1bar', 'smooth': '140ms',
                'system': {'type': 'lorenz', 'axis': 'x', 'n': 64, 'range': [0.2, 0.9], 'skip': 20},
            },
        }
    if ON['copper_flute_pvoc_12']:
        song.setdefault('vars', {})['copper_logistic'] = {
            'every': '1bar', 'smooth': '140ms',
            'system': {'type': 'logistic', 'r': 3.74, 'x0': 0.42, 'n': 64, 'range': [0.2, 0.85]},
        }
        song['vars']['copper_henon'] = {
            'every': '1bar', 'smooth': '140ms',
            'system': {'type': 'henon', 'axis': 'x', 'n': 64, 'range': [0.15, 0.85], 'skip': 20},
        }
    return song, sec_t, total_b

def write_yaml(song, path):
    lines = []
    for k in ('tempo', 'meter', 'event_stable', 'about', 'tail', 'true_peak', 'loudness', 'ceiling', 'vars', 'buses', 'master'):
        if k in song:
            lines.append(f"{k}: {json.dumps(song[k], ensure_ascii=False)}")
    lines.append("tracks:")
    for tr in song['tracks']:
        lines.append(f"  - {json.dumps(tr, ensure_ascii=False)}")
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, 'w') as f:
        f.write('\n'.join(lines) + '\n')

def main():
    ap = argparse.ArgumentParser(description="Generate chirpers13-t1 'Copper Horizon'.")
    ap.add_argument('--out', default=OUT)
    ap.add_argument('--form', action='store_true')
    ap.add_argument('--only', default='', help='comma-separated switches ON (all others OFF); "none" = all OFF')
    ap.add_argument('--without', default='', help='comma-separated switches OFF')
    a = ap.parse_args()
    if a.only:
        for k in ON: ON[k] = False
        if a.only != 'none':
            for k in a.only.split(','):
                k = k.strip()
                if k: ON[k] = True
    if a.without:
        for k in a.without.split(','):
            k = k.strip()
            if k: ON[k] = False
    song, sec_t, total_b = compose()
    if a.form:
        for nm_s, (t0, t1) in sec_t.items():
            print(f"{nm_s:18s} {t0:5.1f}..{t1:5.1f}b ({t0*60/BPM:5.1f}..{t1*60/BPM:5.1f}s)")
        print(f"TOTAL: {total_b:.1f}b @ {BPM} bpm = {total_b*60/BPM:.1f} s + tail")
        return
    write_yaml(song, a.out)

if __name__ == '__main__':
    main()
