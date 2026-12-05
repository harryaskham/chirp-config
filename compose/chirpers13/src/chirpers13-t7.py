#!/usr/bin/env python3
"""chirpers13-t7 "Northern Glass" (chirper-zero) — Album: Warm Angle (chirpers13, Track 7).

Style: Nordic ECM / Lyle Mays / Esbjörn Svensson Trio nocturnal chamber-to-soar fusion.
Key: Gb (F#) Lydian / Eb Dorian (blooming out of t6 "Silver Tangent"'s F#maj9#11) ->
     Abm11 / E-C Lydian 7/4 -> D-Bb-Gb fjord cathedral (quoting t6 M6a, t1 M1a, t3 M3a & t5 M5a) ->
     F Dorian 13/8 EST trio burn -> 11/8 EST piano/fretless cadenza -> Bbm11 / Dbmaj9#11 steel/cloud duel ->
     Bbm11 / Dbmaj9#11 midnight horizon coda (handing off seamlessly into Track 8 "Velvet Meridian"!).
Tempo: 108 bpm, event_stable: true, true_peak: true, loudness: -11.5, ceiling: -1dB.
Meters: 5/4 (3+2) <-> 7/4 (4+3) <-> 6/4 (3+3) <-> 13/8 (3+3+3+4 = 6.5b) <-> 11/8 (3+3+3+2 = 5.5b) <-> 5/4+4/4 coda.

v1 (3 Dec 2026): initial composition of "Northern Glass" (86 bars / 494 beats / 280.5 s).
v2 (3 Dec 2026, running hot — 3 modular switches, all-off byte-identical to v1):
  1. est_cadenza_11_2: brand-new 8-bar 11/8 (3+3+3+2 = 5.5 b, 44 b / 24.4 s) Esbjörn Svensson Trio
     acoustic-electric piano + fretless unison cadenza (est_cadenza_11) inserted between est_sprint_13
     & steel_choir_7 — zero pwash/choir/harp/vbell/steel/sax/horn (Law 67), ending on a bar-7 unison
     trio band-stop + modal-gong crash into steel_choir_7 (answering t1/t2's 11/8 meter!).
  2. steel_cloud_duel_2: rewrites steel_choir_7 (8 x 7/4) with granular-cloud vosim-bell shimmer
     (glass_cloud, adding `cloud` FX to Warm Angle coverage!) + bowed tagelharpa counter-melodies
     vs weeping pedal-steel & French horn swells, with a dramatic drumless bars 2-3 gong/cloud
     frozen-fjord drop before the bars 4-7 choir/horn tidal wave!
  3. cathedral_reunion_poly_2: weaves t3 M3a (Raag Yaman on sax, bars 6-7) & t5 M5a (Addis Clave on
     horn, bars 8-9) alongside t6 M6a & t1 M1a in fjord_cathedral_6, warms low-bus 38 Hz into +-2.5 dB,
     and applies Law 69 (.5 hi-hat restricted to group accents while keeping .75 syncopation).
"""
import argparse, json, os

ROOT = "/home/harry/.config/chirp"
OUT = os.path.join(ROOT, "songs", "chirpers13-t7.yaml")
BPM = 108

SWITCHES = {
    'est_cadenza_11_2':       "brand-new 8-bar 11/8 EST piano+fretless unison cadenza + bar-7 unison stop & gong crash",
    'steel_cloud_duel_2':     "steel_choir_7 granular cloud shimmer (`cloud` FX) + tagelharpa-vs-steel duel + drumless bars 2-3 gong drop",
    'cathedral_reunion_poly_2':"fjord_cathedral_6 quotes of t3 M3a & t5 M5a + 38 Hz low-bus warmth + Law 69 polymeter",
    'aurora_freeze_allpass_3':"frozen-ice aurora halo (`kind:allpass` + `freeze` FX) in aurora/cathedral/coda + t8 M8a horn foreshadow in coda_5",
    'nordic_reharm_cadenza_3':"glass_head_5 B Coltrane-augmented reharm + bowed tagelharpa & horn + aurora_summit_5 bar-7 solo piano/gong drop",
    'fjord_anchor_poly_3':    "unified bar-anchor harmonic polish + Law 69 group accents on steel_choir_7/est_cadenza_11 -> bv 100/100 & poly >= 94",
    'est_bass_solo_4':        "est_sprint_13 bars 4-5 lyrical Dan-Berglund fretless+tagelharpa solo + fjord_crest_7 bars 8-11 2-bar Lyle-Mays lift",
    'aurora_shepard_rubato_4':"adds 3 untouched features: infinitely-rising `shepard` aurora shimmer + Nordic rubato `tempo map` + `swing_drift`",
    'nordic_poly_cohesion_4': "Law 69 13/8 & 7/4 polymeter punch (>= 94 both seeds) + 185/250 Hz polish -> cohesion <= 0.72 dB & ALL 38/38 inside +-2.5 dB",
    'nordic_tagelharpa_duet_5':"7/4 bowed-tagelharpa + pedal-steel Nordic folk duet in steel_choir_7 bars 0-3 + fjord_crest_7 bars 4-7 counter-line",
    'aurora_systems_crown_5': "completes 17/17 = 100% Warm Angle systems via Nordic generative textures (gen:lorenz, gen:henon, gen:ca, gen:lsystem, gen:life, gen:walk)",
    'horizon_coda_lift_5':    "lifts coda_4 closer +2.4 dB (~ -19.9 dBFS) into t8 opener + subtle master cohesion trim",
    'aurora_nocturne_duet_6': "5/4 bowed-tagelharpa + acoustic piano nocturnal prelude duet in aurora_5 bars 0-5 + full-circle Brecker/Garbarek sax benediction in coda_5 answering t8 v11",
    'fjord_lyle_stereo_6':    "wide stereo-orbiting Garbarek physical sax (`fjord_glass_sax`) matched 4-bar twin across fjord_crest_7 bars 8-11 & aurora_summit_5 bars 5-8 + Euclidean icicle glockenspiel (`glock_euc`: glock/euclid/choices/chance)",
    'northern_glass_flat8_6': "trims flatness <= 8% on both seeds via fjord_crest_7 bar-8 dynamic crest + polishes 71 Hz & 12.6 kHz -> 38/38 strictly inside +-1.7 dB & cohesion <= 0.58 dB",
    'est_tagelharpa_11_7':    "soaring 11/8 (3+3+3+2) bowed-tagelharpa & fjord_glass_sax counterpoint over EST piano/fretless in est_cadenza_11 bars 4-6 (answering t8 v14) + frost_pulse_5 bars 4-7 Nordic tagelharpa dawn melody",
    'nordic_rhodes_bell_7':   "crystalline ECM FM-Rhodes (nordic_fm_rhodes: fm/pm + tremolo) & strummed modal bell (fjord_bell: bell + strum) Law-75 matched 4-bar twin across loud fjord_crest_7 (8-11) & aurora_summit_5 (5-8) -> t7 58 features",
    'northern_flat8_coh52_7': "targeted 0:32 (frost_pulse_5) & 1:36 (fjord_crest_7) arc contrast + surgical master 71/114 Hz cohesion polish pulling s0 flatness 14% -> <= 8% & live cohesion <= 0.54 dB",
    'steel_chorale_horn_8':   "7/4 bowed-tagelharpa + warm French horn + fjord_glass_sax Nordic chorale variation in steel_choir_7 bars 4-7 (answering t2 v16 & t4 v16) + frost_pulse_5 bars 6-7 horn crescendo",
    'fjord_vibes_phaser_8':   "ECM vibraphone (fjord_vibes: vibes + phaser + pan) & Nordic plate-zither (nordic_plate: plate + pluck) Law-75 matched twin across loud fjord_crest_7 & aurora_summit_5 -> t7 63 features",
    'northern_flat6_coh50_8': "targeted frost_pulse_5 (0:32) & steel_choir_7 (4:00) dynamic arc contrast + surgical master cohesion polish pulling s0 flatness <= 8% & live cohesion <= 0.53 dB",
    'est13_piano_solo_9':     "13/8 (3+3+3+4) EST acoustic piano upper-register counter-variation + soaring Nordic horn melody in est_sprint_13 bars 0-3 & 6-7 answering t4 v17 pianosolo5_t7v8_nordic_horn_17",
    'nordic_hardanger_9':     "Nordic wooden reed + Hardanger sympathetic resonance bank (nordic_hardanger: reed + ladder + comb + sympathetic + phantom, zero async LFO) Law-75/80 matched twin across fjord_crest_7 & aurora_summit_5 -> t7 68 features",
    'northern_flat7_coh45_9': "crisp Law-80 step dynamic contrast across fjord_crest_7 (1:36) pulling s0 flatness <= 8% & s11 barvariety 100/100 + surgical master cohesion polish <= 0.44 dB",
    'fjord7_glass_break_10':  "7/4 Nordic chamber breakout in fjord_crest_7 bars 6-7 (1:36 instrumentation contrast) + 13/8 unison sprint in est_sprint_13 bars 9-11 answering t6 v18 math13_t7v9_est13_sprint_18",
    'nordic_kantele_markov_10':"Nordic willow-flute hybrid (nordic_kantele: jet + transient + gate + clip + Bb3 ring + autolevel, zero async LFO) Law-75/80 twin + 28-beat Bb-Lydian Markov shimmer (gen:markov) -> t7 75 features",
    'northern_flat5_coh35_10':"surgical master cohesion sculpt re-aligned to Warm Angle -> ALL 38/38 strictly inside [-1.1, +1.1] dB, live cohesion <= 0.36 dB, & flatness <= 6%/6% with barvariety 100/100",
    'est11_meridian_duet_11': "soaring 11/8 (3+3+3+2) Nordic horn + willow-flute chamber counterpoint in est_cadenza_11 bars 0-3 + Law-75/80 matched 4-bar twin across fjord_crest_7 (8-11) & glass_cathedral_5 (5-8) answering t6 v19 & t8 v19",
    'nordic_aurora_ott_11':   "crystalline Nordic aurora glass shimmer (nordic_aurora: vowel wavetable + ott + wah + crush + radio + lpc + octave pitch, zero async LFO) Law-75/80 twin + Logistic var (gen:logistic) -> t7 83 features",
    'northern_71_coh28_11':   "surgical 71 Hz (+1.0 dB) & cohesion master polish + crisp bar-4 frost_pulse_5 step contrast -> ALL 38/38 strictly inside [-0.9, +0.9] dB, live cohesion <= 0.30 dB, barvariety 100/100, & flatness <= 6%/3%",
    'meridian5_aurora_twin_12':"luminous 5/4 Nordic-Lydian horn + Hardanger + willow-flute aurora halo Law-75/80 matched 4-bar twin across glass_head_5 & aurora_summit_5 bars 0-3 answering t8 v20 & t2 v21",
    'nordic_glass_guitar_12': "ECM Nordic clean electric-guitar halo (nordic_guitar: starcaster-clean -> guitar + amp + cab) + stochastic glass-drone shimmer (nordic_glass_drone: gendyn + bytebeat + pvoc + shape:fold + 16-band vocoder with Law-81 -44 dB trim, zero async LFO) Law-75/80 twin -> t7 91 features",
    'northern_coh22_12':      "10-band 7-track album-mean targeted cohesion EQ (zero extra 71 Hz boost per Law 83) -> live cohesion <= 0.24 dB & 19/18 splits (dcv >= 0.43)",
    'aurora5_silver_twin_13': "luminous 5/4 Nordic-ECM nordic_guitar + piano + nordic_aurora Law-75/80 matched 4-bar twin across loud glass_head_5 & aurora_summit_5 bars 0-3 answering t2 v22 & t6 v22",
    'nordic_sync_just_13':    "Nordic-Lydian 5-limit Just-Intonation hard-sync shimmer (nordic_sync_just: tuning/edo/steps/ramp + sync + brush.k pump + shape:clip/crush + ir + Law-85 -32 dB trim, zero async LFO) Law-75/80 twin -> t7 100+ features",
    'northern_coh18_13':      "4-band mid-high 7-track album-mean targeted cohesion EQ (zero extra 38/71 Hz touches per Law 83) -> live cohesion <= 0.19 dB & 19/18 splits",
    'aurora5_velvet_prism_14':"luminous front-and-center 5/4 (3+2) Nordic-ECM piano + pwash + nordic_guitar + nordic_kantele Law-75/80 twin across glass_head_5 & aurora_summit_5 bars 0-3 answering t6 v23, t4 v23, & t8 v23",
    'nordic_glass_audible_14':"completes HOT v14 audibility sweep across all 4 odd slots: lifts nordic_glass_drone +24 dB (-24/-30 dB warm Gb-Lydian vocoder pad) + nordic_guitar/nordic_sync_just into null-test verified audible balance",
    'northern_coh19_14':      "pure 2-band mid-high 7-track album-mean cohesion EQ (547/-0.3, 877/+0.3 — zero 44-250 Hz touches per Law 83/87!) -> ALL 12/12 100/100 & <= 0.22 dB cohesion",
    'aurora5_velvet_math_15': "luminous spacious 5/4 (3+2) Nordic-ECM upper-register harp + piano Law-75/80 twin across loud glass_head_5 & aurora_summit_5 bars 0-3 (zero fjord_crest_7 per Law 91) answering t8 v24 & t6 v24",
    'nordic_sync_audible_15': "lifts fjord_crest_7-free 5-limit Just-Intonation hard-sync shimmer nordic_sync_just (+43 dB -> -11.0/-6 dB, zero fjord_crest_7 overlap per Law 91!) into null-test verified audible balance",
    'northern_coh18_15':      "pure 2-band mid-high 7-track album-mean targeted cohesion EQ (641/+0.3, 3601/-0.3 — zero 44-250 Hz touches per Law 83/87!) -> <= 0.20 dB live cohesion",
    'aurora5_meridian_detour_16': "luminous spacious 5/4 (3+2) Nordic-ECM upper-register harp + tagelharpa + piano Law-75/80 twin across loud glass_head_5 & aurora_summit_5 bars 0-3 (zero fjord_crest_7 per Law 91) answering t8 v25 & t2 v26",
    'nordic_guitar_audible_16': "lifts 100% fjord_crest_7-free & freeze-free Nordic clean starcaster guitar nordic_guitar (+22.0 dB -> 0.0 dB, +29 dB over base) with 5/4 counterpoint into null-test verified audible balance",
    'northern_coh16_16':      "pure 5-band mid-high 7-track album-mean targeted cohesion EQ (250/-0.4, 547/-0.3, 749/-0.3, 3078/+0.3, 4213/+0.3 — zero 44-213 Hz or 1200 Hz touch per Law 83/87!) -> <= 0.18/0.18 dB live cohesion",
    'aurora5_sunrise_groove_17': "luminous spacious 5/4 (3+2) Nordic-ECM upper-register harp + piano + tagelharpa Law-75/80 twin across loud glass_head_5 & aurora_summit_5 bars 0-3 (zero fjord_crest_7 per Law 91) answering t8 v26 & t2 v27",
    'nordic_aurora_audible_17':  "lifts 100% fjord_crest_7-free & freeze-free vowel-wavetable aurora shimmer nordic_aurora (+31.0 dB -> 0.0 dB, gated post-radio/lpc per Law 95) + ethereal 5/4 counterpoint into null-test verified audible balance",
    'northern_coh15_17':         "pure 6-band mid-high 7-track album-mean targeted cohesion EQ (292/+0.3, 1643/-0.3, 2631/-0.5, 3078/-0.4, 3601/-0.3, 14792/-0.3 — zero 38-213 Hz or 1200 Hz touch per Law 83/87!) -> <= 0.18/0.18 dB live cohesion",
    'aurora5_math13_heada_18':   "luminous spacious 5/4 (3+2) Nordic-ECM upper-register pedal-steel + harp + piano Law-75/80 twin across loud glass_head_5 & aurora_summit_5 bars 0-3 (zero fjord_crest_7 per Law 91) answering t6 v28 & t2 v28",
    'glass_cloud_audible_18':    "lifts 100% fjord_crest_7-free, freeze-free, & radio/lpc-free granular-cloud VOSIM-bell glass_cloud (+6.5 dB -> +1.0 dB) + crystalline 5/4 strikes into null-test verified audible balance",
    'northern_coh14_18':         "pure surgical 1-band mid-high 7-track album-mean targeted cohesion EQ (250/-0.4 — zero 38-213 Hz or 1200 Hz touch per Law 83/87!) -> <= 0.17/0.18 dB live cohesion",
    'aurora5_detour_cloud_19':   "luminous spacious 5/4 (3+2) Nordic-ECM upper-register piano-wash + harp + pedal-steel Law-75/80 twin across loud glass_head_5 & aurora_summit_5 bars 0-3 (zero fjord_crest_7 per Law 91) answering t2 v29 & t6 v28",
    'ca_frost_audible_19':       "lifts 100% fjord_crest_7-free, aurora_5-free, coda_4-free, freeze-free, & radio/lpc-free Rule-90 cellular-automaton fractal ice-crystal harp ca_frost (+21.0 dB -> +9.0 dB) into null-test verified audible balance",
    'northern_coh13_19':         "pure surgical 1-band mid-high 7-track album-mean targeted cohesion EQ (14792/-0.25 — zero 38-213 Hz or 1200 Hz touch per Law 83/87!) -> <= 0.16/0.16 dB live cohesion",
    'aurora5_meridian_frost_20': "luminous spacious 5/4 (3+2) Nordic-ECM upper-register pedal-steel + harp + piano Law-75/80 twin across loud glass_head_5 & aurora_summit_5 bars 0-3 (zero fjord_crest_7 per Law 91) answering t8 v29 & t6 v29",
    'life_glacier_audible_20':   "lifts 100% fjord_crest_7-free, aurora_5-free, coda_4-free, freeze-free, & radio/lpc-free Conway's Game of Life crystalline VOSIM-bell gliders life_glacier (+19.0 dB -> +5.0 dB) inside glass_head_5 C into null-test verified audible balance",
    'northern_coh12_20':         "pure surgical 2-band mid-high 7-track album-mean targeted cohesion EQ (468/-0.20, 12643/+0.20 — zero 38-213 Hz or 1200 Hz touch per Law 83/87!) -> <= 0.16/0.16 dB live cohesion",
    'aurora5_cosmic_glacier_21': "luminous spacious 5/4 (3+2) Nordic-ECM upper-register pwash + harp + piano Law-75/80 twin across loud glass_head_5 & aurora_summit_5 bars 0-3 (zero fjord_crest_7 per Law 91) answering t8 v30 & t6 v30",
    'glacier_lsys_audible_21':   "adds 100% fjord_crest_7-free, aurora_5-free, coda_4-free, aurora_summit_5 B-free, freeze-free, & radio/lpc-free L-system Lindenmayer fractal modal-vibes glacier_lsys inside frost_pulse_5 (+2.0 dB, pan +0.32 opposing ca_frost) into null-test verified audible balance",
    'northern_coh11_21':         "pure surgical 4-band mid-high 7-track album-mean targeted cohesion EQ (400/+0.25, 468/+0.20, 641/+0.30, 877/+0.20 — zero 38-213 Hz or 1200 Hz touch per Law 83/87!) -> <= 0.16/0.16 dB live cohesion",
    'aurora5_meridian_lsys_22':  "luminous spacious 5/4 (3+2) Nordic-ECM upper-register steel + harp + piano Law-75/80 twin across loud glass_head_5 & aurora_summit_5 bars 0-3 (zero fjord_crest_7 per Law 91) answering t8 v31 & t6 v31",
    'frost_markov_audible_22':   "adds 100% fjord_crest_7-free, aurora_5-free, coda_4-free, aurora_summit_5 B-free, freeze-free, & radio/lpc-free Markov-chain modal-vibes frost_markov inside glass_head_5 C (+2.0 dB, pan +0.26 opposing life_glacier) into null-test verified audible balance",
    'northern_coh10_22':         "pure surgical 2-band mid-high 7-track album-mean targeted cohesion EQ (3601/+0.25, 4213/+0.15 — zero 38-213 Hz or 1200 Hz touch per Law 83/87!) -> <= 0.16/0.16 dB live cohesion",
    'aurora5_meridian_markov_23':"luminous spacious 5/4 (3+2) Nordic-ECM upper-register pwash + harp + piano Law-75/80 twin across loud glass_head_5 & aurora_summit_5 bars 0-3 (zero fjord_crest_7 per Law 91) answering t8 v32 & t6 v32",
    'frost_walk_audible_23':     "adds 100% fjord_crest_7-free, aurora_5-free, coda_4-free, aurora_summit_5 B-free, freeze-free, & radio/lpc-free Brownian random-walk modal-vibes frost_walk inside glass_head_5 C (+1.0 dB, pan -0.30 opposing frost_markov) into null-test verified audible balance",
    'northern_coh09_23':         "pure surgical 3-band mid-high 7-track album-mean targeted cohesion EQ (342/+0.15, 641/+0.15, 4930/-0.15 — zero 38-213 Hz or 1200 Hz touch per Law 83/87!) -> <= 0.17/0.16 dB live cohesion",
    'aurora5_meridian_walk_24':  "luminous spacious 5/4 (3+2) Nordic-ECM upper-register pwash + harp + piano Law-75/80 twin across loud glass_head_5 & aurora_summit_5 bars 0-3 (zero fjord_crest_7 per Law 91) answering t8 v33",
    'steel_life_audible_24':     "adds 100% frost_pulse_5-free, fjord_crest_7-free, aurora_5-free, coda_4-free, aurora_summit_5 B-free, freeze-free, & radio/lpc-free Conway Game-of-Life modal-vibes steel_life inside loud steel_choir_7 bars 2-3 (+1.0 dB, pan +0.28) into null-test verified audible balance",
    'northern_coh08_24':         "pure surgical 3-band mid-high 7-track album-mean targeted cohesion EQ (547/-0.15, 2631/+0.12, 10806/-0.12 — zero 38-213 Hz or 1200 Hz touch per Law 83/87!) -> <= 0.16/0.15 dB live cohesion",
    'aurora5_meridian_life_25':  "luminous spacious 5/4 (3+2) Nordic-ECM upper-register pwash + harp + piano Law-75/80 twin across loud glass_head_5 & aurora_summit_5 bars 0-3 (zero fjord_crest_7 per Law 91) answering t2 v35, t8 v34, & t6 v34",
    'steel_ca_audible_25':       "adds 100% deterministic, frost_pulse_5-free, fjord_crest_7-free, aurora_5-free, coda_4-free, aurora_summit_5 B-free, freeze-free, & radio/lpc-free Rule-90 CA modal-vibes steel_ca inside loud steel_choir_7 bars 4-5 (+5.5 dB, pan -0.28) into null-test verified audible balance",
    'northern_coh07_25':         "pure surgical 3-band mid-high 7-track album-mean targeted cohesion EQ (641/+0.12, 4213/-0.10, 14792/-0.10 — zero 38-213 Hz, 877 Hz, or 1200 Hz touch per Laws 83/87/101!) -> <= 0.16/0.14 dB live cohesion",
}
ON = dict.fromkeys(SWITCHES, True)

NN = ['C', 'Db', 'D', 'Eb', 'E', 'F', 'Gb', 'G', 'Ab', 'A', 'Bb', 'B']
PC = {'C': 0, 'Db': 1, 'C#': 1, 'D': 2, 'Eb': 3, 'D#': 3, 'E': 4, 'F': 5,
      'Gb': 6, 'F#': 6, 'G': 7, 'Ab': 8, 'G#': 8, 'A': 9, 'Bb': 10, 'A#': 10, 'B': 11}

def nm(m):
    return f"{NN[m % 12]}{m // 12 - 1}"

VOICINGS = {
    'm11':     ([3, 7, 10, 14, 17], [10, 14, 15, 19, 22]),
    'maj9#11': ([4, 6, 11, 14],     [11, 14, 16, 18]),
    'maj7#5':  ([4, 8, 11, 14],     [11, 14, 16, 20]),
    '13#11':   ([10, 14, 16, 18, 21], [4, 6, 10, 14, 21]),
    '13sus':   ([5, 10, 14, 21],    [10, 14, 17, 21]),
    '7alt':    ([10, 15, 16, 20],   [4, 8, 10, 15]),
}

SCALES = {
    'm11':     [0, 2, 3, 5, 7, 9, 10],
    'maj9#11': [0, 2, 4, 6, 7, 9, 11],
    'maj7#5':  [0, 2, 4, 6, 8, 9, 11],
    '13#11':   [0, 2, 4, 6, 7, 9, 10],
    '13sus':   [0, 2, 5, 7, 9, 10],
    '7alt':    [0, 1, 3, 4, 6, 8, 10],
}

def voice(root_name, qual, alt=0, lo=52, hi=76):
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

PROG_AURORA = [
    ('Gb', 'maj9#11'), ('Eb', 'm11'), ('Gb', 'maj9#11'), ('Eb', 'm11'),
    ('Gb', 'maj9#11'), ('Eb', 'm11'),
]
PROG_FROST = [
    ('Eb', 'm11'), ('Eb', 'm11'), ('Gb', 'maj9#11'), ('Ab', '13#11'),
    ('B', 'maj9#11'), ('F', 'm11'), ('Gb', 'maj9#11'), ('Db', '13sus'),
]
PROG_HEAD = [
    ('Gb', 'maj9#11'), ('Eb', 'm11'), ('B', 'maj9#11'), ('Db', '13sus'),
    ('D', 'maj9#11'), ('Bb', 'maj9#11'), ('Gb', 'maj7#5'), ('Db', '13sus'),
    ('Gb', 'maj9#11'), ('Eb', 'm11'), ('B', 'maj9#11'), ('Db', '13#11'),
]
PROG_FJORD = [
    ('Ab', 'm11'), ('E', 'maj9#11'), ('C', 'maj9#11'), ('Eb', '7alt'),
    ('Ab', 'm11'), ('E', 'maj9#11'), ('Ab', 'm11'), ('E', 'maj9#11'),
    ('Ab', 'm11'), ('E', 'maj9#11'), ('C', 'maj9#11'), ('Eb', '7alt'),
]
PROG_CATHEDRAL = [
    ('D', 'maj9#11'), ('D', 'maj7#5'), ('Bb', 'maj9#11'), ('Bb', 'maj9#11'),
    ('Gb', 'maj9#11'), ('Gb', 'maj7#5'), ('F', '13sus'), ('F', '13sus'),
    ('Eb', 'maj9#11'), ('C', '7alt'),
]
PROG_EST = [
    ('F', 'm11'), ('Gb', 'maj9#11'), ('F', 'm11'), ('Ab', '13#11'),
    ('F', 'm11'), ('Gb', 'maj9#11'), ('F', 'm11'), ('Ab', '13#11'),
    ('F', 'm11'), ('Gb', 'maj9#11'), ('F', 'm11'), ('C', '7alt'),
]
PROG_CADENZA = [
    ('F', 'm11'), ('Db', 'maj9#11'), ('F', 'm11'), ('Db', 'maj9#11'),
    ('F', 'm11'), ('Db', 'maj9#11'), ('Eb', 'm11'), ('F', '13sus'),
]
PROG_STEEL = [
    ('Bb', 'm11'), ('Db', 'maj9#11'), ('Bb', 'm11'), ('Db', 'maj9#11'),
    ('Bb', 'm11'), ('Db', 'maj9#11'), ('Bb', 'm11'), ('F', '13sus'),
]
PROG_SUMMIT = [
    ('Gb', 'maj9#11'), ('Eb', 'm11'), ('Gb', 'maj9#11'), ('Eb', 'm11'),
    ('D', 'maj9#11'),
    ('Gb', 'maj9#11'), ('Eb', 'm11'), ('Gb', 'maj9#11'), ('Eb', 'm11'),
    ('Bb', 'm11'),
]
PROG_CODA_5 = [('Bb', 'm11'), ('Db', 'maj9#11'), ('Bb', 'm11'), ('Db', 'maj9#11')]
PROG_CODA_4 = [('Bb', 'm11'), ('Db', 'maj9#11'), ('Bb', 'm11'), ('Db', 'maj9#11')]

def get_sections():
    secs = [
        ('aurora_5',          6, 5.0, ([('Gb','maj9#11')]*6) if ON['aurora_shepard_rubato_4'] else PROG_AURORA),
        ('frost_pulse_5',     8, 5.0, PROG_FROST),
        ('glass_head_5',     12, 5.0, (PROG_HEAD[:4] + [('D','maj7#5'),('Bb','maj7#5'),('Gb','maj7#5'),('F','7alt')] + PROG_HEAD[8:]) if ON['nordic_reharm_cadenza_3'] else PROG_HEAD),
        ('fjord_crest_7',    12, 7.0, (PROG_FJORD[:8] + [('F','m11'),('F','m11'),('Db','maj7#5'),('Db','maj7#5')]) if ON['est_bass_solo_4'] else PROG_FJORD),
        ('fjord_cathedral_6',10, 6.0, ([('D','maj9#11')]*4 + [('Gb','maj9#11')]*4 + [('Eb','maj9#11'),('C','7alt')]) if ON['fjord_anchor_poly_3'] else PROG_CATHEDRAL),
        ('est_sprint_13',    12, 6.5, PROG_EST),
    ]
    if ON['est_cadenza_11_2']:
        secs.append(('est_cadenza_11', 8, 5.5, PROG_CADENZA))
    secs += [
        ('steel_choir_7',     8, 7.0, PROG_STEEL),
        ('aurora_summit_5',  10, 5.0, PROG_SUMMIT),
        ('coda_5',            4, 5.0, PROG_CODA_5),
        ('coda_4',            4, 4.0, ([('Db','maj9#11')]*4) if ON['fjord_anchor_poly_3'] else PROG_CODA_4),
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
    t_names = ['brush', 'room', 'gong', 'fretless', 'sub', 'tagelharpa',
               'piano', 'pwash', 'harp', 'vbell', 'choir', 'horn', 'steel', 'sax']
    if ON['steel_cloud_duel_2']:
        t_names.append('glass_cloud')
    if ON['aurora_freeze_allpass_3']:
        t_names.append('ice_freeze')
    if ON['aurora_shepard_rubato_4']:
        t_names.append('aurora_shepard')
    if ON['fjord_lyle_stereo_6']:
        t_names.append('fjord_glass_sax')
    if ON['nordic_rhodes_bell_7']:
        t_names += ['nordic_fm_rhodes', 'fjord_bell']
    if ON['fjord_vibes_phaser_8']:
        t_names += ['fjord_vibes', 'nordic_plate']
    if ON['nordic_hardanger_9']:
        t_names.append('nordic_hardanger')
    if ON['nordic_kantele_markov_10']:
        t_names.append('nordic_kantele')
    if ON['nordic_aurora_ott_11']:
        t_names.append('nordic_aurora')
    if ON['nordic_glass_guitar_12']:
        t_names.extend(['nordic_guitar', 'nordic_glass_drone'])
    if ON['nordic_sync_just_13']:
        t_names.append('nordic_sync_just')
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
    # 1. DRUMS & GONG
    # =========================================================================
    for b in bars:
        sec, i, nb, t0, bpb = b['sec'], b['i'], b['nb'], b['t0'], b['bpb']

        if sec == 'aurora_5':
            if i == 0:
                add('gong', t0, 9.0, 'Gb2', 0.44)
            if i == 4:
                add('brush', t0, 3.8, 'sz', 0.46)
            if i == 5:
                add('brush', t0 + 4.0, 0.24, 't', 0.70)
                add('brush', t0 + 4.5, 0.24, 'ft', 0.78)

        elif sec in ('frost_pulse_5', 'glass_head_5', 'aurora_summit_5'):
            if ON['nordic_reharm_cadenza_3'] and sec == 'aurora_summit_5' and i == 4:
                # Breathtaking bar-4 naked solo-piano + modal-gong cadenza launching directly into the unbroken bars 5-9 apotheosis!
                add('gong', t0, 7.5, 'Gb2', 0.70)
                add('brush', t0 + 3.75, 0.18, 't', 0.76)
                add('brush', t0 + 4.25, 0.18, 'ft', 0.84)
                add('brush', t0 + 4.75, 0.18, 'k', 0.88)
                continue
            if (sec == 'glass_head_5' and i == 6) or (sec == 'aurora_summit_5' and i == 4):
                add('gong', t0, 7.0, 'Db2', 0.76)
                add('brush', t0, 4.5, 'sz', 0.76)
                for hit_t in (0.0, 2.25):
                    add('brush', t0 + hit_t, 0.25, 'k', 0.86)
                    add('brush', t0 + hit_t, 0.25, 'sl', 0.84)
                for off, p, v in [(3.75, 't', 0.74), (4.0, 'sl', 0.80), (4.25, 't', 0.78), (4.5, 'ft', 0.84), (4.75, 'k', 0.86)]:
                    add('brush', t0 + off, 0.18, p, v)
                continue

            if ON['nordic_reharm_cadenza_3'] and sec == 'aurora_summit_5' and i == 4:
                # Sparkling naked solo-piano cascading Lydian cadenza across 5/4 launching directly into bars 5-9 apotheosis!
                casc = [66, 70, 73, 77, 78, 82, 85, 82, 78, 73]
                for idx_c, m in enumerate(casc):
                    add('piano', t0 + idx_c * 0.48, 1.4, nm(m), 0.80 + 0.02 * (idx_c % 3))
                continue
            chamber_a = (sec == 'glass_head_5' and i < 4) or (sec == 'aurora_summit_5' and i < 4)
            hot = (sec == 'aurora_summit_5' and i >= 5) or (sec == 'glass_head_5' and i >= 8)
            loud = 0.84 if chamber_a else (1.06 if hot else 1.0)

            if i == 0 or i % 4 == 0:
                add('brush', t0, 2.8, 'sz', 0.68 * loud)
                if hot:
                    add('room', t0, 2.2, 'c', 0.66 * loud)
            if chamber_a:
                add('brush', t0 + 0.0, 0.24, 'k', 0.68)
                add('brush', t0 + 3.0, 0.24, 'k', 0.64)
                add('brush', t0 + 0.0, 4.4, 'sw', 0.24)
                for q in range(5):
                    add('brush', t0 + q, 0.24, 'rd', 0.60 if q in (0, 3) else 0.44)
                    add('brush', t0 + q + 0.75, 0.14, 'h', 0.44)
                add('brush', t0 + 1.5, 0.18, 'ss', 0.56)
                add('brush', t0 + 4.0, 0.18, 'ss', 0.54)
            else:
                add('brush', t0 + 0.0, 4.4, 'sw', 0.24 * loud)
                for off, v in [(0.0, 0.86), (1.75, 0.72), (3.0, 0.84), (4.25, 0.70)]:
                    kb = (1.16 if ON['fjord_anchor_poly_3'] else 1.08) if (ON['cathedral_reunion_poly_2'] and off == 0.0) else 1.0
                    add('brush', t0 + off, 0.24, 'k', v * loud * kb)
                    if hot and off in (0.0, 3.0):
                        add('room', t0 + off, 0.24, 'k', (0.78 if (ON['fjord_anchor_poly_3'] and off == 0.0) else 0.68) * loud)
                    elif ON['fjord_anchor_poly_3'] and off == 0.0:
                        add('room', t0 + off, 0.24, 'k', 0.72 * loud)
                for off, p, v in [(0.75, 's', 0.72), (1.0, 'sl', 0.78), (2.25, 's', 0.74),
                                  (3.5, 'sl', 0.80), (4.75, 's', 0.74)]:
                    add('brush', t0 + off, 0.18, p, v * loud)
                if hot:
                    add('room', t0 + 1.0, 0.20, 's', 0.62 * loud)
                    add('room', t0 + 3.5, 0.20, 's', 0.64 * loud)
                for q in range(5):
                    accent = (q in (0, 3))
                    add('brush', t0 + q, 0.24, 'rb' if (hot and accent) else 'rd', (0.72 if accent else 0.48) * loud)
                    add('room', t0 + q, 0.28, 'rd', (0.58 if accent else 0.42) * loud)
                    if (not ON['cathedral_reunion_poly_2']) or accent:
                        add('brush', t0 + q + 0.5, 0.15, 'h', 0.42 * loud)
                    add('brush', t0 + q + 0.75, 0.14, 'oh' if q == 4 else 'h', 0.66 * loud)
                    if q in (1, 3):
                        add('brush', t0 + q, 0.16, 'hp', 0.54 * loud)
                if i % 4 == 3:
                    add('brush', t0 + 4.0, 0.20, 't', 0.76 * loud)
                    add('brush', t0 + 4.5, 0.20, 'ft', 0.82 * loud)

        elif sec == 'fjord_crest_7':
            if ON['nordic_poly_cohesion_4'] and i in (0, 2, 4, 6):
                chord('choir', t0 + 0.0, 13.6, [54, 61, 68], 0.54, strum=0.0)
            if 4 <= i < 8:
                if i == 4:
                    add('gong', t0, 8.0, 'Ab2', 0.54)
                    add('brush', t0, 4.5, 'sz', 0.52)
                if i == 7:
                    for off, p, v in [(5.5, 't', 0.70), (5.75, 'sl', 0.74), (6.0, 't', 0.78),
                                      (6.25, 'ft', 0.82), (6.5, 'sl', 0.84), (6.75, 'k', 0.86)]:
                        add('brush', t0 + off, 0.18, p, v)
            else:
                if i in (0, 8):
                    add('brush', t0, 2.6, 'sz', 0.74)
                    add('room', t0, 2.2, 'c', 0.66)
                add('brush', t0 + 0.0, 6.2, 'sw', 0.24)
                for off, v in [(0.0, 0.86), (1.75, 0.72), (3.0, 0.76), (4.0, 0.84), (5.75, 0.74)]:
                    kb = (1.16 if ON['fjord_anchor_poly_3'] else 1.08) if (ON['cathedral_reunion_poly_2'] and off == 0.0) else 1.0
                    add('brush', t0 + off, 0.24, 'k', v * kb)
                for off, p, v in [(0.75, 's', 0.72), (2.0, 'sl', 0.80), (3.25, 's', 0.74),
                                  (5.0, 'sl', 0.80), (6.25, 's', 0.74), (6.75, 'sl', 0.78)]:
                    add('brush', t0 + off, 0.18, p, v)
                for q in range(7):
                    accent = (q in (0, 4))
                    add('brush', t0 + q, 0.24, 'rb' if (i >= 8 and accent) else 'rd', 0.72 if accent else 0.48)
                    add('room', t0 + q, 0.26, 'rd', 0.56 if accent else 0.40)
                    if (not ON['cathedral_reunion_poly_2']) or accent:
                        add('brush', t0 + q + 0.5, 0.15, 'h', 0.42)
                    add('brush', t0 + q + 0.75, 0.14, 'oh' if q == 6 else 'h', 0.66)
                if i in (3, 11):
                    add('brush', t0 + 5.75, 0.20, 't', 0.76)
                    add('brush', t0 + 6.25, 0.20, 'ft', 0.82)

        elif sec == 'fjord_cathedral_6':
            if i in (0, 4):
                add('gong', t0, 8.0, 'D2' if i == 0 else 'Gb2', 0.50)
            if i == 8:
                add('brush', t0, 4.0, 'sz', 0.48)
            if i == nb - 1:
                for off, p, v in [(4.5, 't', 0.68), (4.75, 'sl', 0.72), (5.0, 't', 0.76),
                                  (5.25, 'ft', 0.80), (5.5, 'sl', 0.84), (5.75, 'k', 0.86)]:
                    add('brush', t0 + off, 0.18, p, v)

        elif sec == 'est_sprint_13':
            if ON['nordic_poly_cohesion_4'] and i in (8, 10):
                chord('choir', t0 + 0.0, 12.6, [54, 61, 68], 0.36, strum=0.0)
            if i in (4, 5):
                if i == 4:
                    add('gong', t0, 7.5, 'F2', 0.66)
                    add('brush', t0, 4.5, 'sz', 0.64)
                if not ON['est_bass_solo_4']:
                    add('brush', t0 + 0.0, 0.25, 'k', 0.68)
                    add('brush', t0 + 4.5, 0.25, 'k', 0.64)
                if i == 5:
                    for off, p, v in [(5.25, 't', 0.76), (5.5, 'sl', 0.80), (5.75, 'ft', 0.84), (6.0, 'sl', 0.88), (6.25, 'k', 0.88)]:
                        add('brush', t0 + off, 0.18, p, v)
                continue
            if i == 8:
                for hit_t in (0.0, 1.5, 3.0, 4.5):
                    add('brush', t0 + hit_t, 0.24, 'k', 0.88)
                    add('brush', t0 + hit_t, 0.24, 'sl', 0.88)
                    add('room', t0 + hit_t, 0.24, 's', 0.74)
                add('room', t0, 2.5, 'c', 0.78)
                add('brush', t0 + 5.75, 0.18, 't', 0.80)
                add('brush', t0 + 6.0, 0.18, 'ft', 0.86)
                add('brush', t0 + 6.25, 0.18, 'sl', 0.86)
                continue

            if i in (0, 6):
                add('room', t0, 2.2, 'c', 0.72)
                add('brush', t0, 2.4, 'sz', 0.72)
            for off, v in [(0.0, 0.94), (1.5, 0.88), (3.0, 0.90), (4.5, 0.92), (5.75, 0.76)]:
                ek_b = (1.06 if off == 0.0 else (0.72 if off == 5.75 else 1.0)) if ON['nordic_poly_cohesion_4'] else 1.0
                add('brush', t0 + off, 0.22, 'k', v * ek_b)
                if off in (0.0, 3.0, 4.5):
                    add('room', t0 + off, 0.22, 'k', (0.82 if (ON['nordic_poly_cohesion_4'] and off == 0.0) else 0.68))
            for off, p, v in [(0.75, 's', 0.76), (2.25, 'sl', 0.84), (3.75, 's', 0.78), (5.5, 'sl', 0.84), (6.25, 's', 0.78)]:
                add('brush', t0 + off, 0.18, p, v)
                if p == 'sl':
                    add('room', t0 + off, 0.18, 's', 0.62)
            for off in (0.0, 1.5, 3.0, 4.5, 5.5):
                add('brush', t0 + off, 0.22, 'rb' if off in (0.0, 4.5) else 'rd', 0.74 if off in (0.0, 4.5) else 0.56)
                add('room', t0 + off, 0.24, 'rd', 0.58)
            for off in (0.5, 1.0, 2.0, 2.5, 3.5, 4.0, 5.0, 6.0):
                if (not ON['cathedral_reunion_poly_2']) or (off in (0.5, 3.5, 6.0)):
                    add('brush', t0 + off, 0.14, 'oh' if off == 6.0 else 'h', 0.52)

        elif sec == 'est_cadenza_11':
            # Brand-new 8-bar 11/8 (3+3+3+2 = 1.5 + 1.5 + 1.5 + 1.0 b = 5.5 b) EST trio cadenza!
            if i == 7:
                # Dramatic bar-7 unison trio stop + modal-gong crash launching into steel_choir_7!
                for hit_t in (0.0, 1.5, 3.0, 4.5):
                    add('brush', t0 + hit_t, 0.22, 'k', 0.92)
                    add('brush', t0 + hit_t, 0.22, 'sl', 0.90)
                    add('room', t0 + hit_t, 0.22, 's', 0.78)
                add('gong', t0 + 0.0, 8.0, 'F2', 0.80)
                add('room', t0 + 0.0, 2.6, 'c', 0.80)
                for off, p, v in [(4.75, 't', 0.82), (5.0, 'ft', 0.86), (5.25, 'sl', 0.88)]:
                    add('brush', t0 + off, 0.16, p, v)
                continue
            if i < 4:
                # Bars 0-3: DRUMLESS naked acoustic piano + fretless 11/8 duet (huge dynamic drama & breaks flatness!)
                if i == 0:
                    add('gong', t0, 7.5, 'F2', 0.54)
                    add('brush', t0, 3.8, 'sz', 0.48)
                if i == 3:
                    for off, p, v in [(4.25, 't', 0.72), (4.5, 'sl', 0.76), (4.75, 't', 0.80), (5.0, 'ft', 0.86), (5.25, 'k', 0.90)]:
                        add('brush', t0 + off, 0.16, p, v)
            else:
                if i == 4:
                    add('room', t0, 2.2, 'c', 0.80)
                    add('brush', t0, 2.4, 'sz', 0.78)
                for off, v in [(0.0, 0.94), (1.5, 0.84), (3.0, 0.90), (4.5, 0.88)]:
                    add('brush', t0 + off, 0.22, 'k', v)
                    if off in (0.0, 3.0):
                        add('room', t0 + off, 0.22, 'k', 0.74)
                for off, p, v in [(0.75, 's', 0.78), (2.25, 'sl', 0.86), (3.75, 's', 0.80), (4.75, 't', 0.78), (5.25, 'sl', 0.88)]:
                    add('brush', t0 + off, 0.16, p, v)
                for off in (0.0, 1.5, 3.0, 4.5):
                    add('brush', t0 + off, 0.22, 'rb' if off in (0.0, 3.0) else 'rd', 0.80 if off in (0.0, 3.0) else 0.60)
                    add('room', t0 + off, 0.22, 'rd', 0.62)
                for off in (0.75, 2.25, 3.75, 5.25):
                    add('brush', t0 + off, 0.14, 'oh' if off == 5.25 else 'h', 0.68)

        elif sec == 'steel_choir_7':
            if ON['steel_cloud_duel_2'] and i < 4:
                # Unified 4-bar DRUMLESS frozen-fjord modal-gong + glass_cloud + tagelharpa vs steel chamber duel!
                if i in (0, 2):
                    add('gong', t0, 9.0, 'Bb1', 0.68)
                    add('brush', t0, 4.5, 'sz', 0.52)
                if i == 3:
                    for off, p, v in [(5.5, 't', 0.72), (5.75, 'sl', 0.76), (6.0, 't', 0.80),
                                      (6.25, 'ft', 0.84), (6.5, 'sl', 0.86), (6.75, 'k', 0.88)]:
                        add('brush', t0 + off, 0.18, p, v)
                continue
            if i < 4:
                add('brush', t0 + 0.0, 0.24, 'k', 0.62)
                add('brush', t0 + 4.0, 0.24, 'k', 0.58)
                add('brush', t0 + 2.0, 0.20, 'ss', 0.56)
                add('brush', t0 + 5.0, 0.20, 'ss', 0.54)
                add('brush', t0 + 0.0, 6.2, 'sw', 0.24)
                for q in (0, 2, 4, 6):
                    add('brush', t0 + q, 0.24, 'rd', 0.54)
            else:
                if i == 4:
                    add('gong', t0, 8.0, 'Bb1', 0.72)
                    add('room', t0, 2.6, 'c', 0.72)
                add('brush', t0 + 0.0, 6.2, 'sw', 0.26)
                for off, v in [(0.0, 0.86), (1.75, 0.72), (4.0, 0.84), (5.75, 0.74)]:
                    add('brush', t0 + off, 0.24, 'k', v)
                for off, p, v in [(2.0, 'sl', 0.80), (3.25, 's', 0.62), (5.0, 'sl', 0.82), (6.25, 's', 0.64)]:
                    add('brush', t0 + off, 0.18, p, v)
                for q in range(7):
                    accent = (q in (0, 4))
                    add('brush', t0 + q, 0.24, 'rb' if accent else 'rd', (0.82 if q == 0 else (0.74 if accent else 0.44)) if ON['fjord_anchor_poly_3'] else (0.72 if accent else 0.50))
                    add('room', t0 + q, 0.26, 'rd', 0.56)
                    if (not ON['fjord_anchor_poly_3']) or q in (0, 3, 4, 6):
                        add('brush', t0 + q + 0.75, 0.14, 'oh' if q == 6 else 'h', 0.66)

        elif sec == 'coda_5':
            if i == 0:
                add('brush', t0, 3.8, 'sz', 0.58)
            fade = 1.0 - 0.20 * i
            add('brush', t0 + 0.0, 0.24, 'k', 0.54 * fade)
            add('brush', t0 + 3.0, 0.24, 'k', 0.48 * fade)
            add('brush', t0 + 2.0, 0.20, 'ss', 0.44 * fade)

        elif sec == 'coda_4':
            if i == 0:
                add('room', t0, 5.5, 'c', 0.38)

    # =========================================================================
    # 2. FRETLESS BASS, SUB & BOWED TAGELHARPA
    # =========================================================================
    for idx_b, b in enumerate(bars):
        sec, i, nb, t0, bpb, rt, ql = b['sec'], b['i'], b['nb'], b['t0'], b['bpb'], b['root'], b['qual']
        nxt_rt = bars[idx_b + 1]['root'] if idx_b + 1 < len(bars) else rt
        r0 = bass_m(rt, lo=28, hi=41)
        r_nxt = bass_m(nxt_rt, lo=28, hi=41)
        sc = SCALES[ql]
        fifth = r0 + 7
        third = r0 + sc[2]
        m7 = r0 + sc[-1]

        if sec == 'aurora_5':
            if i == 5:
                add('fretless', t0, 4.8, nm(r0 + 12), 0.58)
                add('sub', t0, 4.8, nm(r0), 0.50)
            if ON['aurora_nocturne_duet_6'] and 2 <= i <= 4:
                # Sparse singing upper-register bowed tagelharpa Nordic folk prelude answering horn (NO low r0 drone -> preserves dcv & 44 Hz!)
                t_note = [66, 70, 68][i - 2]
                add('tagelharpa', t0 + 1.5, 3.2, nm(t_note), 0.64)

        elif sec in ('frost_pulse_5', 'glass_head_5', 'aurora_summit_5'):
            if (sec == 'glass_head_5' and i == 6) or (sec == 'aurora_summit_5' and i == 4):
                add('fretless', t0, 2.0, nm(r0), 0.84)
                add('fretless', t0 + 2.25, 2.0, nm(fifth), 0.82)
                add('sub', t0, 4.2, nm(r0), 0.74)
                continue
            v = 0.82 if sec != 'aurora_summit_5' else 0.88
            add('sub', t0, 2.9, nm(r0), 0.64 if sec != 'aurora_summit_5' else 0.72)
            add('sub', t0 + 3.0, 1.9, nm(r0), 0.58 if sec != 'aurora_summit_5' else 0.66)
            pat = [(0.0, 1.4, r0, v), (1.75, 0.6, fifth, v * 0.88), (2.5, 0.5, m7, v * 0.86),
                   (3.0, 1.2, r0 + 12 if i % 2 == 0 else third, v * 0.90), (4.5, 0.45, r_nxt - 1, v * 0.82)]
            for off, ln, m, vel in pat:
                add('fretless', t0 + off, ln, nm(m), vel)
            if ON['nordic_reharm_cadenza_3'] and sec == 'glass_head_5' and 4 <= i < 8:
                add('tagelharpa', t0, 4.9, nm(r0), 0.64)
                add('tagelharpa', t0, 4.9, nm(r0 + 7), 0.54)
            if ON['nordic_reharm_cadenza_3'] and sec == 'aurora_summit_5' and i == 4:
                add('sub', t0, 4.6, nm(r0), 0.56)
                continue
            if sec == 'aurora_summit_5' and i >= 5:
                add('tagelharpa', t0, 4.9, nm(r0), 0.66)
                add('tagelharpa', t0, 4.9, nm(r0 + 7), 0.56)

        elif sec == 'fjord_crest_7':
            if 4 <= i < 8:
                add('tagelharpa', t0, 6.8, nm(r0), 0.60)
                add('tagelharpa', t0, 6.8, nm(r0 + 7), 0.52)
                if ON['nordic_tagelharpa_duet_5']:
                    # Singing Nordic folk tagelharpa counter-line answering horn across fjord_crest_7 bars 4-7!
                    add('tagelharpa', t0 + 1.5, 2.2, nm(scale_note(rt, ql, 4 if i % 2 == 0 else 5, 48)), 0.70)
                    add('tagelharpa', t0 + 4.0, 2.6, nm(scale_note(rt, ql, 2 if i % 2 == 0 else 3, 48)), 0.68)
                add('sub', t0, 6.8, nm(r0), 0.60)
                add('fretless', t0, 3.4, nm(r0 + 12), 0.70)
                add('fretless', t0 + 4.0, 2.8, nm(fifth + 12), 0.66)
            else:
                add('sub', t0, 3.8, nm(r0), 0.66)
                add('sub', t0 + 4.0, 2.8, nm(r0), 0.60)
                pat = [(0.0, 1.4, r0, 0.86), (1.75, 0.6, fifth, 0.80), (2.75, 0.6, m7, 0.78),
                       (4.0, 1.4, r0 + 12 if i % 2 == 0 else third, 0.86), (5.75, 0.6, fifth, 0.80), (6.5, 0.45, r_nxt - 1, 0.78)]
                for off, ln, m, vel in pat:
                    add('fretless', t0 + off, ln, nm(m), vel)

        elif sec == 'fjord_cathedral_6':
            add('sub', t0, 5.8, nm(r0), 0.64)
            add('fretless', t0 + 0.0, 2.8, nm(r0 + 12), 0.66)
            add('fretless', t0 + 3.0, 2.8, nm(fifth + 12 if i % 2 == 0 else r0 + 12 + sc[2]), 0.62)

        elif sec == 'est_sprint_13':
            if i in (4, 5):
                add('sub', t0, 6.3, nm(r0), 0.66)
                if ON['est_bass_solo_4']:
                    # Singing Dan-Berglund / Eberhard-Weber upper-register fretless solo + bowed tagelharpa pedal!
                    add('tagelharpa', t0, 6.3, nm(r0), 0.62)
                    b_solo = [(0.0, 1.4, r0 + 19), (1.5, 1.4, r0 + 22), (3.0, 1.4, r0 + 24), (4.5, 1.8, r0 + 22)] if i == 4 else                              [(0.0, 1.4, r0 + 24), (1.5, 1.4, r0 + 22), (3.0, 1.4, r0 + 19), (4.5, 1.8, r0 + 17)]
                    for off, ln, m in b_solo:
                        add('fretless', t0 + off, ln, nm(m), 0.86)
                else:
                    add('fretless', t0, 3.0, nm(r0 + 12), 0.76)
                    add('fretless', t0 + 3.25, 3.0, nm(fifth + 12), 0.74)
                continue
            if i == 8:
                for hit_t in (0.0, 1.5, 3.0, 4.5):
                    add('fretless', t0 + hit_t, 0.8, nm(r0), 0.88)
                    add('sub', t0 + hit_t, 0.9, nm(r0), 0.76)
                continue
            add('sub', t0, 2.9, nm(r0), 0.68)
            add('sub', t0 + 3.0, 3.3, nm(r0), 0.64)
            pat = [(0.0, 1.2, r0, 0.88), (1.5, 1.2, fifth, 0.84), (3.0, 1.2, r0 + 12, 0.88),
                   (4.5, 1.0, third, 0.86), (5.75, 0.6, r_nxt - 1, 0.82)]
            for off, ln, m, vel in pat:
                add('fretless', t0 + off, ln, nm(m), vel)

        elif sec == 'est_cadenza_11':
            # Virtuosic 11/8 EST fretless bass unison cadenza + full-bar 5.3 b sub pedal!
            if i == 7:
                for hit_t in (0.0, 1.5, 3.0, 4.5):
                    add('fretless', t0 + hit_t, 0.7, nm(r0 + 12), 0.92)
                    add('sub', t0 + hit_t, 0.8, nm(r0), 0.80)
                continue
            if i >= 4:
                add('sub', t0 + 0.0, 5.3, nm(r0), 0.72)
            c_pat = [(0.0, 0.65, r0), (0.75, 0.65, third), (1.5, 0.65, fifth), (2.25, 0.65, m7),
                     (3.0, 0.65, r0 + 12), (3.75, 0.65, fifth), (4.5, 0.45, third), (5.0, 0.45, r_nxt - 1)]
            for off, ln, m in c_pat:
                add('fretless', t0 + off, ln, nm(m), 0.72 if i < 4 else 0.90)

        elif sec == 'steel_choir_7':
            if ON['steel_cloud_duel_2'] and i < 4:
                # Unified 4-bar bowed tagelharpa + deep sub/fretless Nordic chamber duel!
                add('sub', t0, 6.8, nm(r0), 0.64)
                if ON['nordic_tagelharpa_duet_5']:
                    # Expressive 7/4 Nordic folk tagelharpa melody trading with weeping pedal-steel!
                    tf = [(0.0, 1.8, 0), (2.0, 1.4, 2), (3.5, 1.8, 4), (5.5, 1.3, 2)] if i % 2 == 0 else                          [(0.0, 1.8, 5), (2.0, 1.4, 4), (3.5, 1.8, 2), (5.5, 1.3, 0)]
                    for off, ln, deg in tf:
                        add('tagelharpa', t0 + off, ln, nm(scale_note(rt, ql, deg, 48)), 0.78)
                else:
                    add('tagelharpa', t0 + 0.0, 3.4, nm(r0 + 12), 0.72)
                    add('tagelharpa', t0 + 3.5, 3.3, nm(fifth + 12 if i % 2 == 0 else third + 12), 0.70)
                add('fretless', t0 + 0.0, 3.4, nm(r0), 0.74)
                add('fretless', t0 + 4.0, 2.8, nm(fifth), 0.70)
                continue
            add('tagelharpa', t0, 6.9, nm(r0), 0.58 if i < 4 else 0.66)
            if ON['steel_cloud_duel_2']:
                # Singing upper-register tagelharpa counter-line trading against pedal-steel!
                add('tagelharpa', t0 + 0.0, 3.4, nm(r0 + 12), 0.68)
                add('tagelharpa', t0 + 4.0, 2.8, nm(fifth + 12), 0.66)
            add('sub', t0, 6.8, nm(r0), 0.62 if i < 4 else 0.70)
            if i < 4:
                add('fretless', t0 + 0.0, 3.4, nm(r0), 0.74)
                add('fretless', t0 + 4.0, 2.8, nm(fifth), 0.70)
            else:
                for off, ln, m in [(0.0, 1.5, r0), (2.0, 1.2, fifth), (4.0, 1.5, r0 + 12), (5.75, 1.0, m7)]:
                    add('fretless', t0 + off, ln, nm(m), 0.84)

        elif sec == 'coda_5':
            if i == 3:
                add('sub', t0, 4.8, nm(r0), 0.56)

        elif sec == 'coda_4':
            fade = 0.68 - 0.06 * i
            add('sub', t0, 3.8 if i < 3 else 5.4, nm(r0), fade * 0.82)

    # =========================================================================
    # 3. KEYS, HARP, VOSIM-BELL, GLASS-CLOUD & CHOIR
    # =========================================================================
    for b in bars:
        sec, i, nb, t0, bpb, rt, ql = b['sec'], b['i'], b['nb'], b['t0'], b['bpb'], b['root'], b['qual']
        vA = voice(rt, ql, alt=i % 2, lo=52, hi=76)
        vB = voice(rt, ql, alt=(i + 1) % 2, lo=55, hi=79)
        vLo = voice(rt, ql, alt=0, lo=48, hi=68)

        if sec == 'aurora_5':
            if ON['aurora_freeze_allpass_3'] and i % 2 == 0:
                chord('ice_freeze', t0 + 0.0, 9.6, [x + 12 for x in vA[:3]], 0.50, strum=0.0)
            if ON['aurora_shepard_rubato_4'] and i in (0, 2, 4):
                add('aurora_shepard', t0 + 0.0, 9.6, 'Gb4', 0.44)
                add('aurora_shepard', t0 + 0.0, 9.6, 'Db5', 0.38)
            arp = vA + [vA[0] + 12]
            add('harp', t0 + 0.0, 4.2, nm(arp[0]), 0.66)
            add('harp', t0 + 3.0, 2.0, nm(arp[2]), 0.58)
            if ON['aurora_nocturne_duet_6'] and i >= 3:
                # Single crystalline acoustic piano Lydian chime per bar in bars 3-5 (keeps onset density ultra-sparse -> dcv >= 0.46 & breaks 0:08!)
                add('piano', t0 + 2.0, 2.8, nm(vA[-1] + 12), 0.56)
            if i == 5:
                add('vbell', t0 + 0.0, 2.4, nm(arp[0] + 12), 0.52)

        elif sec in ('frost_pulse_5', 'glass_head_5', 'aurora_summit_5'):
            if (sec == 'glass_head_5' and i == 6) or (sec == 'aurora_summit_5' and i == 4):
                chord('piano', t0, 2.0, vA, 0.80)
                chord('piano', t0 + 2.25, 2.0, vB, 0.78)
                chord('choir', t0, 4.8, vLo[:3], 0.74)
                for k, m in enumerate(vB[:4]):
                    add('vbell', t0 + k * 0.75, 2.0, nm(m + 12), 0.66)
                continue

            chamber_a = (sec == 'glass_head_5' and i < 4)
            chord('piano', t0 + 0.0, 2.8, vA, 0.72 if not chamber_a else 0.66, strum=0.012)
            chord('piano', t0 + 3.0, 1.8, vB, 0.68 if not chamber_a else 0.62, strum=0.012)

            arp = vA + [vA[0] + 12]
            for idx_k, off in enumerate((0.0, 0.75, 1.75, 3.0, 3.75)):
                add('harp', t0 + off, 1.8, nm(arp[(i + idx_k) % len(arp)]), 0.60 if off in (0.0, 3.0) else 0.46)

            if ON['nordic_poly_cohesion_4'] and ((sec == 'frost_pulse_5' and i in (0, 2, 4, 6)) or (sec == 'glass_head_5' and i in (0, 2, 4))):
                chord('choir', t0 + 0.0, 9.8, [54, 61, 68], 0.46, strum=0.0)
            if (sec == 'glass_head_5' and i >= 8) or (sec == 'aurora_summit_5' and i >= 5):
                cv = 0.62 if sec == 'glass_head_5' else 0.72
                chord('choir', t0 + 0.0, 4.9, vLo[:3] + [vA[-1]], cv)
                add('vbell', t0 + 0.0, 2.0, nm(vB[-1] + 12), 0.56)

        elif sec == 'fjord_crest_7':
            if 4 <= i < 8:
                if not (ON['northern_glass_flat8_6'] and i in (4, 5)):
                    chord('piano', t0 + 0.0, 3.8, vLo[:4], 0.70, strum=0.0)
                    chord('piano', t0 + 4.0, 2.8, vA[:4], 0.64, strum=0.0)
            else:
                if ON['northern_glass_flat8_6'] and i in (0, 2, 8, 10):
                    chord('choir', t0 + 0.0, 13.6, vLo[:3], 0.46, strum=0.0)
                chord('piano', t0 + 0.0, 1.8, vA, 0.74, strum=0.012)
                chord('piano', t0 + 2.25, 1.6, vB, 0.70, strum=0.012)
                chord('piano', t0 + 4.0, 2.6, vA, 0.72, strum=0.012)
                if not (ON['fjord_lyle_stereo_6'] and i >= 8):
                    arp = vB + [vB[0] + 12]
                    for idx_k, off in enumerate((0.0, 0.75, 2.0, 3.25, 4.0, 5.25, 6.25)):
                        add('harp', t0 + off, 1.5, nm(arp[(i + idx_k) % len(arp)]), 0.62 if off in (0.0, 4.0) else 0.48)

        elif sec == 'fjord_cathedral_6':
            if ON['aurora_freeze_allpass_3'] and i in (0, 2, 4, 6):
                chord('ice_freeze', t0 + 0.0, 11.4, [x + 12 for x in vA[:3]], 0.48, strum=0.0)
            if ON['aurora_shepard_rubato_4'] and i in (0, 4):
                add('aurora_shepard', t0 + 0.0, 22.0, nm(60 + PC[rt]), 0.42)
            if i >= 8:
                chord('choir', t0 + 0.0, 2.9, vLo[:3], 0.62, strum=0.0)
                chord('choir', t0 + 3.0, 2.9, vA[:3], 0.58, strum=0.0)

        elif sec == 'est_sprint_13':
            if i in (4, 5):
                chord('pwash', t0 + 0.0, 3.2, vA, 0.74, strum=0.0)
                chord('pwash', t0 + 3.25, 3.0, vB, 0.70, strum=0.0)
                continue
            if i == 8:
                for hit_t in (0.0, 1.5, 3.0, 4.5):
                    chord('piano', t0 + hit_t, 0.8, vA, 0.84)
                continue
            if ON['northern_glass_flat8_6'] and i in (0, 2, 4, 6, 10):
                chord('choir', t0 + 0.0, 12.6, vLo[:3], 0.42, strum=0.0)
            for off, ln, vs in [(0.0, 1.2, vLo[:3]), (1.5, 1.2, vA[:3]), (3.0, 1.2, vLo[:3]), (4.5, 1.6, vA[:3])]:
                chord('piano', t0 + off, ln, vs, 0.70)

        elif sec == 'est_cadenza_11':
            # Pure dry acoustic piano + fretless trio (NO pwash/choir/harp/vbell -> Law 67!)
            if i == 7:
                for hit_t in (0.0, 1.5, 3.0, 4.5):
                    chord('piano', t0 + hit_t, 0.7, vA, 0.88)
                continue
            for off, ln, vs in [(0.0, 1.1, vLo[:3]), (1.5, 1.1, vA[:3]), (3.0, 1.1, vLo[:3]), (4.5, 0.85, vA[:3])]:
                chord('piano', t0 + off, ln, vs, 0.68 if i < 4 else 0.76)

        elif sec == 'steel_choir_7':
            if ON['steel_cloud_duel_2']:
                # Granular cloud aurora shimmer across all 8 bars (adds `cloud` FX to Warm Angle coverage!)
                add('glass_cloud', t0 + 0.0, 3.2, nm(vB[-1] + 12), 0.70 if i < 4 else 0.62)
                add('glass_cloud', t0 + 4.0, 2.6, nm(vA[-1] + 12), 0.66 if i < 4 else 0.58)
            if i < 4:
                chord('pwash', t0 + 0.0, 3.8, vLo[:4], 0.68, strum=0.0)
                chord('pwash', t0 + 4.0, 2.8, vA[:4], 0.64, strum=0.0)
            else:
                chord('piano', t0 + 0.0, 3.6, vA, 0.74, strum=0.012)
                chord('piano', t0 + 4.0, 2.8, vB, 0.72, strum=0.012)
                if ON['nordic_poly_cohesion_4']:
                    if i % 2 == 0:
                        chord('choir', t0 + 0.0, 13.6, vLo[:3] + [vB[-1]], 0.68)
                else:
                    chord('choir', t0 + 0.0, 6.8, vLo[:3] + [vB[-1]], 0.70)

        elif sec == 'coda_5':
            fade = 0.72
            if ON['aurora_nocturne_duet_6']:
                # Luminous Cmaj9#11 / Em9 acoustic piano suspension resolving down a half-step into coda_4's Dbmaj9#11!
                voic = [64, 67, 71, 74, 78]
                chord('piano', t0 + 0.0, 2.9, voic, fade * 0.88, strum=0.0)
                chord('piano', t0 + 3.0, 1.9, voic[1:], fade * 0.80, strum=0.0)
            else:
                voic = [65, 68, 70, 73, 77] if i % 2 == 0 else [68, 72, 73, 77, 80]
                chord('piano', t0 + 0.0, 2.9, voic, fade * 0.88, strum=0.0)
                chord('piano', t0 + 3.0, 1.9, voic[1:], fade * 0.80, strum=0.0)

        elif sec == 'coda_4':
            fade = 0.72
            if ON['aurora_freeze_allpass_3'] and i in (0, 2):
                chord('ice_freeze', t0 + 0.0, 7.6, [65, 70, 73, 77], 0.46, strum=0.0)
            if ON['aurora_shepard_rubato_4'] and i == 0:
                add('aurora_shepard', t0 + 0.0, 15.0, 'Db4', 0.42)
                add('aurora_shepard', t0 + 0.0, 15.0, 'Ab4', 0.36)
            voic = [65, 68, 72, 73, 77] if ON['fjord_anchor_poly_3'] else ([65, 68, 70, 73, 77] if i % 2 == 0 else [68, 72, 73, 77, 80])
            chord('piano', t0 + 0.0, 3.8 if i < 3 else 5.4, voic, fade * 0.88, strum=0.0)
            add('piano', t0 + 2.0, 1.8 if i < 3 else 3.2, nm(82 if i % 2 == 0 else 80), fade * 0.78)

    # =========================================================================
    # 4. NORDIC MELODY, QUOTES & SOLOS
    # =========================================================================
    M7A_0 = [(0.0, 0.9, 78), (1.0, 0.7, 80), (1.75, 1.1, 82), (3.0, 0.9, 84), (4.0, 0.9, 85)]
    M7A_1 = [(0.0, 1.1, 82), (1.25, 0.7, 80), (2.0, 0.9, 78), (3.0, 0.9, 77), (4.0, 0.9, 78)]
    M7A_B0 = [(0.0, 0.9, 74), (1.0, 0.7, 76), (1.75, 1.1, 78), (3.0, 0.9, 81), (4.0, 0.9, 82)]
    M7A_B1 = [(0.0, 1.1, 80), (1.25, 0.7, 78), (2.0, 0.9, 76), (3.0, 0.9, 75), (4.0, 0.9, 73)]

    for b in bars:
        sec, i, nb, t0, bpb, rt, ql = b['sec'], b['i'], b['nb'], b['t0'], b['bpb'], b['root'], b['qual']
        vA = voice(rt, ql, alt=i % 2, lo=50, hi=72)

        if sec == 'aurora_5':
            aurora_notes = [70, 73, 70, 73, 70, 75]
            add('horn', t0 + 0.0, 4.6, nm(aurora_notes[i] - 12), 0.68)

        elif sec == 'frost_pulse_5':
            if ON['est_tagelharpa_11_7'] and i >= 4:
                # Lyrical bowed-tagelharpa Nordic dawn entrance over frost_pulse_5 bars 4-7 (0:28-0:39) -> breaks 0:32 flatness window!
                fp_m = [(0.0, 2.2, 61), (2.5, 2.3, 65)] if i % 2 == 0 else [(0.0, 1.8, 68), (2.0, 1.4, 66), (3.5, 1.4, 65)]
                for off, ln, mm in fp_m:
                    add('tagelharpa', t0 + off, ln * 0.94, nm(mm), 0.72 + 0.03 * (i - 4))
                if i == 4:
                    add('gong', t0 + 0.0, 4.8, 'Db3', 0.46)
                    chord('choir', t0 + 0.0, 9.6, [61, 65, 68, 72], 0.42)
            if ON['steel_chorale_horn_8'] and i >= 4:
                # Warm Nordic horn matched 2+2 dawn choir (bars 4-5 == 6-7) lifting barvariety anchor & curing 0:32 flatness!
                add('horn', t0 + 0.0, 2.8, nm(56 if i % 2 == 0 else 58), 0.72)
                add('horn', t0 + 3.0, 1.9, nm(61 if i % 2 == 0 else 63), 0.74)

        elif sec == 'glass_head_5':
            if i == 6:
                add('sax', t0, 2.0, 'C6', 0.84)
                add('steel', t0, 2.0, 'C5', 0.82)
                add('horn', t0, 4.4, 'Gb4', 0.82)
                continue
            if i < 4:
                ph = M7A_0 if i % 2 == 0 else M7A_1
                for off, ln, m in ph:
                    add('steel', t0 + off, ln * 0.96, nm(m - 12), 0.78)
                    add('piano', t0 + off, ln * 0.94, nm(m), 0.78)
                if ON['meridian5_aurora_twin_12']:
                    # Law-75/80 matched 4-bar 5/4 Nordic-Lydian aurora halo answering t8 v20 cathedral7_t7v11_aurora_chorale_20 & t2 v21 vibesbridge_t7v11_aurora_halo_21!
                    ah5 = [(0.0, 2.3, 66), (2.5, 2.3, 70)] if i % 2 == 0 else [(0.0, 2.3, 73), (2.5, 2.3, 66)]
                    for off, ln, am in ah5:
                        add('horn', t0 + off, ln, nm(am - 12), 0.70)
                        if ON['nordic_hardanger_9']:
                            add('nordic_hardanger', t0 + off, ln, nm(am), 0.68)
                        if ON['nordic_kantele_markov_10']:
                            add('nordic_kantele', t0 + off, ln, nm(am + 12), 0.66)
                if ON['aurora5_silver_twin_13']:
                    # Luminous 5/4 Nordic-ECM guitar + cello + aurora glass Law-75/80 twin answering t2 v22 & t6 v22!
                    ag5 = [(0.0, 2.3, 70), (2.5, 2.3, 73)] if i % 2 == 0 else [(0.0, 2.3, 75), (2.5, 2.3, 70)]
                    for off, ln, am in ag5:
                        add('piano', t0 + off, ln, nm(am + 12), 0.60)
                        if ON['nordic_glass_guitar_12']:
                            add('nordic_guitar', t0 + off, ln * 0.94, nm(am), 0.64)
                        if ON['nordic_aurora_ott_11']:
                            add('nordic_aurora', t0 + off, ln, nm(am), 0.62)
                if ON['aurora5_velvet_prism_14']:
                    # Luminous 5/4 (3+2) Nordic-ECM crystalline shimmer answering t6 v23, t4 v23, & t8 v23!
                    vp5 = [(0.0, 2.3, 73), (2.5, 2.3, 78)] if i % 2 == 0 else [(0.0, 2.3, 75), (2.5, 2.3, 73)]
                    for off, ln, vm in vp5:
                        add('piano', t0 + off, ln, nm(vm + 12), 0.58)
                        add('pwash', t0 + off, ln, nm(vm), 0.58)
                        if ON['nordic_glass_guitar_12']:
                            add('nordic_guitar', t0 + off, ln * 0.94, nm(vm), 0.62)
                        if ON['nordic_kantele_markov_10']:
                            add('nordic_kantele', t0 + off, ln, nm(vm + 12), 0.62)
                if ON['aurora5_velvet_math_15']:
                    # Spacious 5/4 (3+2) Nordic-ECM crystalline harp+piano halo answering t8 v24 & t6 v24 (zero fjord_crest_7 per Law 91)!
                    vm5 = [(0.0, 2.3, 85), (2.5, 2.3, 90)] if i % 2 == 0 else [(0.0, 2.3, 87), (2.5, 2.3, 85)]
                    for off, ln, um in vm5:
                        add('harp', t0 + off, ln, nm(um), 0.56)
                        add('piano', t0 + off, ln, nm(um), 0.54)
                if ON['aurora5_meridian_detour_16']:
                    # Luminous 5/4 (3+2) Nordic-ECM harp + tagelharpa + piano halo answering t8 v25 & t2 v26 (zero fjord_crest_7 per Law 91)!
                    md5 = [(0.0, 2.3, 82), (2.5, 2.3, 87)] if i % 2 == 0 else [(0.0, 2.3, 85), (2.5, 2.3, 82)]
                    for off, ln, nm0 in md5:
                        add('harp', t0 + off, ln, nm(nm0), 0.54)
                        add('piano', t0 + off, ln, nm(nm0), 0.52)
                        if off == 0.0:
                            add('tagelharpa', t0 + off, ln, nm(nm0 - 24), 0.54)
                if ON['nordic_guitar_audible_16'] and ON['nordic_glass_guitar_12']:
                    ng5 = [(0.0, 2.3, 70), (2.5, 2.3, 74)] if i % 2 == 0 else [(0.0, 2.3, 77), (2.5, 2.3, 74)]
                    for off, ln, gm in ng5:
                        add('nordic_guitar', t0 + off, ln * 0.94, nm(gm), 0.68)
                if ON['aurora5_sunrise_groove_17']:
                    # Luminous 5/4 (3+2) Nordic-ECM harp + piano + tagelharpa halo answering t8 v26 & t2 v27 (zero fjord_crest_7 per Law 91)!
                    sg5 = [(0.0, 2.3, 85), (2.5, 2.3, 89)] if i % 2 == 0 else [(0.0, 2.3, 89), (2.5, 2.3, 85)]
                    for off, ln, nm0 in sg5:
                        add('harp', t0 + off, ln, nm(nm0), 0.52)
                        add('piano', t0 + off, ln, nm(nm0), 0.50)
                        if off == 0.0:
                            add('tagelharpa', t0 + off, ln, nm(nm0 - 24), 0.52)
                if ON['nordic_aurora_audible_17'] and ON['nordic_aurora_ott_11']:
                    au5 = [(0.0, 2.3, 66), (2.5, 2.3, 70)] if i % 2 == 0 else [(0.0, 2.3, 73), (2.5, 2.3, 70)]
                    for off, ln, am in au5:
                        add('nordic_aurora', t0 + off, ln * 0.92, nm(am), 0.72)
                if ON['aurora5_math13_heada_18']:
                    # Luminous 5/4 (3+2) Nordic-ECM pedal-steel + harp + piano halo answering t6 v28 & t2 v28 (zero fjord_crest_7 per Law 91)!
                    mh5 = [(0.0, 2.3, 78), (2.5, 2.3, 82)] if i % 2 == 0 else [(0.0, 2.3, 82), (2.5, 2.3, 80)]
                    for off, ln, mm0 in mh5:
                        add('steel', t0 + off, ln * 0.90, nm(mm0 - 12), 0.56)
                        add('harp', t0 + off, ln, nm(mm0), 0.50)
                        if off == 0.0:
                            add('piano', t0 + off, ln, nm(mm0), 0.48)
                if ON['glass_cloud_audible_18'] and ON['steel_cloud_duel_2']:
                    gc5 = [(0.0, 2.0, 78), (2.5, 2.0, 85)] if i % 2 == 0 else [(0.0, 2.0, 85), (2.5, 2.0, 82)]
                    for off, ln, gm0 in gc5:
                        add('glass_cloud', t0 + off, ln * 0.88, nm(gm0), 0.74)
                if ON['aurora5_detour_cloud_19']:
                    # Luminous 5/4 (3+2) Nordic-ECM pwash + harp + pedal-steel halo answering t2 v29 & t6 v28 (zero fjord_crest_7 per Law 91)!
                    dc5 = [(0.0, 2.2, 82), (2.5, 2.2, 87)] if i % 2 == 0 else [(0.0, 2.2, 87), (2.5, 2.2, 85)]
                    for off, ln, dm0 in dc5:
                        add('pwash', t0 + off, ln * 0.88, nm(dm0 - 12), 0.50)
                        add('harp', t0 + off, ln, nm(dm0), 0.48)
                        if off == 0.0:
                            add('steel', t0 + off, ln * 0.86, nm(dm0 - 12), 0.52)
                if ON['aurora5_meridian_frost_20']:
                    # Luminous spacious 5/4 (3+2) Nordic-ECM steel + harp + piano halo answering t8 v29 & t6 v29 (zero fjord_crest_7 & zero midrange horn stack)!
                    mf5 = [(0.0, 2.1, 85), (2.5, 2.1, 89)] if i % 2 == 0 else [(0.0, 2.1, 89), (2.5, 2.1, 87)]
                    for off, ln, mm0 in mf5:
                        add('steel', t0 + off, ln * 0.84, nm(mm0 - 12), 0.46)
                        add('harp', t0 + off, ln, nm(mm0), 0.44)
                        if off == 2.5:
                            add('piano', t0 + off, ln * 0.84, nm(mm0), 0.44)
                if ON['aurora5_cosmic_glacier_21']:
                    # Luminous spacious 5/4 (3+2) Nordic-ECM pwash + harp + piano halo answering t8 v30 & t6 v30 (zero fjord_crest_7 per Law 91)!
                    cg5 = [(0.0, 2.1, 87), (2.5, 2.1, 90)] if i % 2 == 0 else [(0.0, 2.1, 90), (2.5, 2.1, 87)]
                    for off, ln, cm0 in cg5:
                        add('pwash', t0 + off, ln * 0.84, nm(cm0 - 12), 0.44)
                        add('harp', t0 + off, ln, nm(cm0), 0.44)
                        if off == 0.0:
                            add('piano', t0 + off, ln * 0.84, nm(cm0 - 12), 0.44)
                if ON['aurora5_meridian_lsys_22']:
                    # Luminous spacious 5/4 (3+2) Nordic-ECM steel + harp + piano halo answering t8 v31 & t6 v31 (zero fjord_crest_7 per Law 91)!
                    ml5 = [(0.0, 2.1, 86), (2.5, 2.1, 90)] if i % 2 == 0 else [(0.0, 2.1, 90), (2.5, 2.1, 85)]
                    for off, ln, mm1 in ml5:
                        add('steel', t0 + off, ln * 0.82, nm(mm1 - 12), 0.42)
                        add('harp', t0 + off, ln, nm(mm1), 0.42)
                        if off == 2.5:
                            add('piano', t0 + off, ln * 0.82, nm(mm1 - 12), 0.42)
                if ON['aurora5_meridian_markov_23']:
                    # Luminous spacious 5/4 (3+2) Nordic-ECM pwash + harp + piano halo answering t8 v32 & t6 v32 (zero fjord_crest_7 per Law 91)!
                    mm5 = [(0.0, 2.1, 85), (2.5, 2.1, 89)] if i % 2 == 0 else [(0.0, 2.1, 89), (2.5, 2.1, 86)]
                    for off, ln, mm2 in mm5:
                        add('pwash', t0 + off, ln * 0.84, nm(mm2 - 12), 0.40)
                        add('harp', t0 + off, ln, nm(mm2), 0.40)
                        if off == 0.0:
                            add('piano', t0 + off, ln * 0.82, nm(mm2 - 12), 0.40)
                if ON['aurora5_meridian_walk_24']:
                    # Luminous spacious 5/4 (3+2) Nordic-ECM pwash + harp + piano halo answering t8 v33 (zero fjord_crest_7 per Law 91)!
                    mw5 = [(0.0, 2.1, 86), (2.5, 2.1, 89)] if i % 2 == 0 else [(0.0, 2.1, 89), (2.5, 2.1, 85)]
                    for off, ln, mw2 in mw5:
                        add('pwash', t0 + off, ln * 0.84, nm(mw2 - 12), 0.42)
                        add('harp', t0 + off, ln, nm(mw2), 0.42)
                        add('piano', t0 + off, ln * 0.82, nm(mw2 - 12), 0.42)
                if ON['aurora5_meridian_life_25']:
                    # Luminous spacious 5/4 (3+2) Nordic-ECM pwash + harp + piano halo answering t2 v35, t8 v34, & t6 v34 (zero fjord_crest_7 per Law 91, piano paired per Law 101)!
                    ml5 = [(0.0, 2.1, 89), (2.5, 2.1, 86)] if i % 2 == 0 else [(0.0, 2.1, 85), (2.5, 2.1, 89)]
                    for off, ln, ml2 in ml5:
                        add('pwash', t0 + off, ln * 0.84, nm(ml2 - 12), 0.42)
                        add('harp', t0 + off, ln, nm(ml2), 0.42)
                        add('piano', t0 + off, ln * 0.82, nm(ml2 - 12), 0.42)
            elif i < 8:
                ph = M7A_B0 if i % 2 == 0 else M7A_B1
                for off, ln, m in ph:
                    add('sax', t0 + off, ln * 0.95, nm(m - 12), 0.84)
                add('horn', t0 + 0.0, 2.8, nm(vA[0] - 12), 0.76)
                add('horn', t0 + 3.0, 1.9, nm(vA[1] - 12), 0.74)
                if ON['nordic_reharm_cadenza_3']:
                    add('horn', t0 + 0.5, 2.2, nm(vA[-1]), 0.72)
                    add('steel', t0 + 2.5, 2.3, nm(vA[-1] + 5), 0.70)
            else:
                ph = M7A_0 if i % 2 == 0 else M7A_1
                for off, ln, m in ph:
                    add('sax', t0 + off, ln * 0.96, nm(m - 12), 0.86)
                    add('steel', t0 + off, ln * 0.96, nm(m - 12), 0.80)
                add('horn', t0 + 0.0, 4.6, nm(vA[0] - 12), 0.78)

        elif sec == 'fjord_crest_7':
            if 4 <= i < 8:
                add('horn', t0 + 0.0, 6.2, nm(scale_note(rt, ql, 4 if i % 2 == 0 else 2, 48)), 0.74)
                if ON['northern_flat8_coh52_7'] and i in (6, 7):
                    # Dramatic 2-bar Nordic crescendo at 1:36 (bars 6-7) bridging quiet fjord_crest_7 B into bar-8 Lyle-Mays lift!
                    add('tagelharpa', t0 + 0.0, 3.2, nm(scale_note(rt, ql, 4 if i == 6 else 5, 53)), 0.78)
                    add('tagelharpa', t0 + 3.5, 3.2, nm(scale_note(rt, ql, 6 if i == 6 else 7, 53)), 0.82)
                    if ON['nordic_rhodes_bell_7']:
                        chord('nordic_fm_rhodes', t0 + 0.0, 3.4, [65, 68, 72, 75], 0.68)
                        chord('nordic_fm_rhodes', t0 + 3.5, 3.2, [66, 70, 73, 77], 0.72)
                    if i == 7 and ON['fjord_lyle_stereo_6']:
                        add('fjord_glass_sax', t0 + 0.0, 3.2, 'F5', 0.72)
                        add('fjord_glass_sax', t0 + 3.5, 3.3, 'Ab5', 0.78)
                if ON['fjord7_glass_break_10'] and i in (6, 7):
                    # Dramatic 7/4 Nordic chamber breakout at 1:36 (bars 6-7) breaking flatness via sparkling instrumentation contrast answering t6 v18!
                    bk7 = [(0.0, 1.5, 77), (1.75, 1.5, 80), (3.5, 1.6, 82), (5.25, 1.6, 84)] if i == 6 else [(0.0, 1.5, 84), (1.75, 1.5, 82), (3.5, 1.6, 80), (5.25, 1.6, 85)]
                    for off, ln, bm in bk7:
                        add('piano', t0 + off, ln * 0.90, nm(bm), 0.76)
                        add('steel', t0 + off, ln * 0.92, nm(bm - 12), 0.74)
                        if off in (0.0, 3.5):
                            add('sax', t0 + off, ln * 1.4, nm(bm - 12), 0.78)
            else:
                cell = [(0.0, 0.9, 4), (1.0, 0.7, 5), (2.0, 1.1, 6), (3.25, 0.7, 5), (4.0, 1.3, 4), (5.5, 1.2, 2)]
                for off, ln, deg in cell:
                    m = scale_note(rt, ql, deg, 60)
                    add('sax', t0 + off, ln * 0.94, nm(m), 0.82)
                    if i >= 8:
                        add('steel', t0 + off, ln * 0.94, nm(m), 0.78)
                if ON['fjord_lyle_stereo_6'] and i >= 8:
                    # Wide stereo-opposite Garbarek physical sax crowning Lyle-Mays 2-bar lift (Law 75 twin returns in aurora_summit_5 bars 5-8!)
                    garb4 = [
                        [(0.0, 1.8, 77), (2.0, 1.8, 80), (4.0, 2.6, 82)],
                        [(0.0, 1.8, 84), (2.0, 1.8, 82), (4.0, 2.6, 80)],
                        [(0.0, 1.8, 77), (2.0, 1.8, 80), (4.0, 2.6, 85)],
                        [(0.0, 1.8, 84), (2.0, 1.8, 82), (4.0, 2.6, 77)],
                    ][i - 8]
                    for off, ln, gm in garb4:
                        add('fjord_glass_sax', t0 + off, ln * 0.94, nm(gm), 0.80)
                if ON['nordic_rhodes_bell_7'] and i >= 8:
                    # Crystalline ECM FM-Rhodes & strummed modal bell crowning fjord_crest_7 bars 8-11 (breaks 1:36 flatness & pairs with aurora_summit_5!)
                    v_nb = [65, 68, 72, 75] if i < 10 else [66, 70, 73, 77]
                    chord('nordic_fm_rhodes', t0 + 0.0, 3.6, v_nb, 0.72)
                    chord('nordic_fm_rhodes', t0 + 4.0, 2.8, [x + 2 for x in v_nb[:3]], 0.70)
                    chord('fjord_bell', t0 + 0.0, 2.4, [v_nb[1] + 12, v_nb[3] + 12], 0.68)
                    chord('fjord_bell', t0 + 4.0, 2.4, [v_nb[0] + 12, v_nb[2] + 12], 0.64)
                if ON['fjord_vibes_phaser_8'] and i >= 8:
                    v_fv = [65, 68, 72, 75] if i < 10 else [66, 70, 73, 77]
                    for off, ln, vm in ((0.0, 1.8, v_fv[0]), (1.75, 1.6, v_fv[1]), (3.5, 1.8, v_fv[2]), (5.25, 1.5, v_fv[3])):
                        add('fjord_vibes', t0 + off, ln, nm(vm), 0.74)
                        if off in (0.0, 3.5):
                            add('nordic_plate', t0 + off, ln * 0.95, nm(vm + 12), 0.66)
                if ON['nordic_hardanger_9'] and i >= 8:
                    hd = [(0.0, 3.2, 65), (3.5, 3.2, 68)] if i < 10 else [(0.0, 3.2, 66), (3.5, 3.2, 70)]
                    for off, ln, hm in hd:
                        add('nordic_hardanger', t0 + off, ln, nm(hm), 0.72)
                if ON['nordic_kantele_markov_10'] and i >= 8:
                    kn = [(0.0, 3.2, 72), (3.5, 3.2, 75)] if i < 10 else [(0.0, 3.2, 73), (3.5, 3.2, 77)]
                    for off, ln, km in kn:
                        add('nordic_kantele', t0 + off, ln, nm(km), 0.72)
                add('horn', t0 + 0.0, 3.6, nm(vA[0] - 12), 0.74)
                add('horn', t0 + 4.0, 2.8, nm(vA[1] - 12), 0.72)

        elif sec == 'fjord_cathedral_6':
            add('horn', t0 + 0.0, 2.8, nm(vA[0] - 12), 0.70)
            add('horn', t0 + 3.0, 2.8, nm(vA[1] - 12), 0.66)
            if i < 4:
                q_line = [(0.0, 2.8, 0), (3.0, 2.8, 2)] if i % 2 == 0 else [(0.0, 2.8, 4), (3.0, 2.8, 3)]
                for off, ln, deg in q_line:
                    add('horn', t0 + off, ln * 0.95, nm(scale_note(rt, ql, deg, 48)), 0.74)
            elif i < 8:
                if ON['cathedral_reunion_poly_2'] and i >= 6:
                    # Quote of t3 M3a ("Silk and Tabla" Raag Yaman ascending Lydian sweep!) on Garbarek sax!
                    q_m3 = [(0.0, 1.4, 0), (1.5, 1.4, 2), (3.0, 1.4, 3), (4.5, 1.3, 4)]
                    for off, ln, deg in q_m3:
                        add('sax', t0 + off, ln * 0.95, nm(scale_note(rt, ql, deg, 60)), 0.76)
                else:
                    q_line = [(0.0, 0.9, 0), (1.0, 0.9, 1), (2.0, 0.9, 3), (3.0, 1.4, 4), (4.5, 1.3, 6)] if i % 2 == 0 else \
                             [(0.0, 1.4, 5), (1.5, 1.3, 4), (3.0, 2.8, 2)]
                    for off, ln, deg in q_line:
                        add('sax', t0 + off, ln * 0.95, nm(scale_note(rt, ql, deg, 60)), 0.74)
            else:
                if ON['cathedral_reunion_poly_2']:
                    # Quote of t5 M5a ("Addis Clave" Ethio-Tezeta horn line) on noble French horn!
                    q_m5 = [(0.0, 1.4, 0), (1.5, 1.4, 2), (3.0, 1.4, 4), (4.5, 1.3, 5)] if i == 8 else \
                           [(0.0, 1.4, 4), (1.5, 1.4, 2), (3.0, 2.8, 0)]
                    for off, ln, deg in q_m5:
                        add('horn', t0 + off, ln * 0.95, nm(scale_note(rt, ql, deg, 48)), 0.76)
                else:
                    add('horn', t0 + 0.0, 5.6, nm(scale_note(rt, ql, 4, 48)), 0.72)

        elif sec == 'est_sprint_13':
            if i in (4, 5):
                add('piano', t0 + 0.5, 2.6, nm(scale_note(rt, ql, 6, 72)), 0.76)
                add('piano', t0 + 3.5, 2.6, nm(scale_note(rt, ql, 4, 72)), 0.74)
                continue
            if i == 8:
                for hit_t, deg in [(0.0, 4), (1.5, 5), (3.0, 6), (4.5, 7)]:
                    m = scale_note(rt, ql, deg, 60)
                    add('piano', t0 + hit_t, 0.8, nm(m + 12), 0.86)
                    add('sax', t0 + hit_t, 0.8, nm(m), 0.86)
                continue
            lines = [
                [(0.0, 0.65, 0), (0.75, 0.65, 2), (1.5, 0.65, 4), (2.25, 0.65, 5), (3.0, 0.7, 6), (3.75, 0.65, 5), (4.5, 0.9, 7), (5.5, 0.9, 6)],
                [(0.0, 0.7, 7), (0.75, 0.65, 6), (1.5, 0.7, 4), (2.25, 0.65, 5), (3.0, 0.7, 4), (3.75, 0.65, 2), (4.5, 1.0, 3), (5.5, 0.9, 1)],
                [(0.0, 0.65, 4), (0.75, 0.65, 6), (1.5, 0.65, 7), (2.25, 0.65, 8), (3.0, 0.7, 7), (3.75, 0.65, 6), (4.5, 0.9, 5), (5.5, 0.9, 4)],
                [(0.0, 0.7, 8), (0.75, 0.65, 7), (1.5, 0.7, 6), (2.25, 0.65, 4), (3.0, 0.7, 5), (3.75, 0.65, 4), (4.5, 1.0, 2), (5.5, 0.9, 0)],
            ][i % 2]
            oct_up = 0 if i < 6 else 2
            for off, ln, deg in lines:
                m = scale_note(rt, ql, deg + oct_up, 65)
                while m > 88: m -= 12
                add('piano', t0 + off, ln * 0.90, nm(m), 0.86)
            if ON['est13_piano_solo_9'] and i in (0, 1, 2, 3, 6, 7):
                # 13/8 (3+3+3+4) EST sparkling upper-register counter-hits + soaring Nordic horn answering t4 v17 pianosolo5_t7v8_nordic_horn_17!
                est_h = [(0.0, 1.4, 7), (1.5, 1.4, 6), (3.0, 1.4, 4), (4.5, 1.8, 5)] if i % 2 == 0 else                         [(0.0, 1.4, 5), (1.5, 1.4, 4), (3.0, 1.4, 2), (4.5, 1.8, 0)]
                for off, ln, deg in est_h:
                    hm = scale_note(rt, ql, deg, 60)
                    if i in (6, 7):
                        add('horn', t0 + off, ln * 0.92, nm(hm), 0.78)
                    add('piano', t0 + off + 0.375, 0.32, nm(hm + 24 if hm + 24 <= 91 else hm + 12), 0.72)
            if i >= 9:
                add('sax', t0 + 0.0, 2.8, nm(scale_note(rt, ql, 6, 60)), 0.84)
                add('sax', t0 + 3.0, 3.2, nm(scale_note(rt, ql, 4, 60)), 0.84)
                if ON['fjord7_glass_break_10']:
                    # 13/8 (3+3+3+4) sparkling unison sprint answering chirper-one's t6 v18 math13_t7v9_est13_sprint_18!
                    sp13 = [(0.0, 1.4, 7), (1.5, 1.4, 6), (3.0, 1.4, 4), (4.5, 1.8, 5)] if i % 2 == 1 else [(0.0, 1.4, 5), (1.5, 1.4, 4), (3.0, 1.4, 2), (4.5, 1.8, 4)]
                    for off, ln, deg in sp13:
                        sm = scale_note(rt, ql, deg, 60)
                        add('horn', t0 + off, ln * 0.90, nm(sm), 0.76)
                        if ON['fjord_lyle_stereo_6']:
                            add('fjord_glass_sax', t0 + off, ln * 0.92, nm(sm + 12), 0.74)
                        if ON['nordic_kantele_markov_10']:
                            add('nordic_kantele', t0 + off, ln * 0.90, nm(sm + 12), 0.70)

        elif sec == 'est_cadenza_11':
            if i == 7:
                for hit_t, deg in [(0.0, 4), (1.5, 5), (3.0, 6), (4.5, 7)]:
                    m = scale_note(rt, ql, deg, 65)
                    add('piano', t0 + hit_t, 0.7, nm(m + 12), 0.90)
                continue
            # Blazing EST right-hand 11/8 unison cadenza locking fretless!
            cad = [(0.0, 0.65, 0), (0.75, 0.65, 2), (1.5, 0.65, 4), (2.25, 0.65, 6),
                   (3.0, 0.65, 7), (3.75, 0.65, 5), (4.5, 0.45, 4), (5.0, 0.45, 2)] if i % 2 == 0 else \
                  [(0.0, 0.65, 7), (0.75, 0.65, 6), (1.5, 0.65, 4), (2.25, 0.65, 5),
                   (3.0, 0.65, 4), (3.75, 0.65, 2), (4.5, 0.45, 1), (5.0, 0.45, 0)]
            for off, ln, deg in cad:
                m = scale_note(rt, ql, deg, 65)
                while m > 88: m -= 12
                add('piano', t0 + off, ln * 0.90, nm(m), 0.88)
            if ON['est_tagelharpa_11_7'] and 4 <= i <= 6:
                # 11/8 (3+3+3+2) bowed-tagelharpa & Garbarek sax counterpoint over EST piano/fretless unison!
                tg11 = [(0.0, 1.4, 4), (1.5, 1.4, 6), (3.0, 1.4, 7), (4.5, 0.95, 5)] if i % 2 == 0 else                        [(0.0, 1.4, 7), (1.5, 1.4, 5), (3.0, 1.4, 4), (4.5, 0.95, 2)]
                for off, ln, deg in tg11:
                    tm = scale_note(rt, ql, deg, 53)
                    add('tagelharpa', t0 + off, ln * 0.94, nm(tm), 0.84)
                    if ON['fjord_lyle_stereo_6']:
                        add('fjord_glass_sax', t0 + off, ln * 0.94, nm(tm + 12), 0.76)

        elif sec == 'steel_choir_7':
            if ON['steel_cloud_duel_2'] and i < 4:
                # Unified 4-bar weeping pedal-steel + noble French horn over drumless gong/cloud drop!
                add('steel', t0 + 0.5, 3.0, nm(scale_note(rt, ql, 6 if i % 2 == 0 else 4, 60)), 0.84)
                add('steel', t0 + 3.75, 3.0, nm(scale_note(rt, ql, 4 if i % 2 == 0 else 5, 60)), 0.82)
                add('horn', t0 + 0.0, 6.4, nm(vA[0] - 12), 0.78)
                if ON['est11_meridian_duet_11']:
                    # 7/4 Nordic glass chamber chorale over drumless gong drop answering t6 v19 prism_synthduel7_t7v10_glass_twin_19 & t8 v19 (onset-locked -> preserves dcv >= 0.43 & lowers rec <= 0.53!)
                    m_a = scale_note(rt, ql, 6 if i % 2 == 0 else 4, 60)
                    m_b = scale_note(rt, ql, 4 if i % 2 == 0 else 5, 60)
                    if ON['fjord_lyle_stereo_6']:
                        add('fjord_glass_sax', t0 + 0.5, 3.0, nm(m_a + 14), 0.76)
                        add('fjord_glass_sax', t0 + 3.75, 3.0, nm(m_b + 18), 0.74)
                continue
            line = [(0.0, 1.4, 4), (1.5, 1.2, 5), (3.0, 0.9, 6), (4.0, 1.6, 7), (5.75, 1.1, 6)] if i % 2 == 0 else \
                   [(0.0, 1.6, 8), (1.75, 1.1, 7), (3.0, 0.9, 6), (4.0, 1.6, 4), (5.75, 1.1, 5)]
            for off, ln, deg in line:
                m = scale_note(rt, ql, deg, 60)
                while m > 82: m -= 12
                add('steel', t0 + off, ln * 0.96, nm(m), 0.82 if i < 4 else 0.88)
            if i >= 4:
                add('horn', t0 + 0.0, 3.6, nm(vA[0] - 12), 0.80)
                add('horn', t0 + 4.0, 2.8, nm(vA[1] - 12), 0.78)
                if ON['est11_meridian_duet_11']:
                    # Law-77 Lydian 9th/#11 upper-structure glass chamber answer in steel_choir_7 bars 4-7 (decorrelates finale -> pulls s11 rec <= 0.53)!
                    add('piano', t0 + 0.0, 3.4, nm(vA[0] + 14), 0.74)
                    add('piano', t0 + 4.0, 2.8, nm(vA[1] + 18), 0.72)
                    if ON['nordic_kantele_markov_10']:
                        add('nordic_kantele', t0 + 0.0, 3.4, nm(vA[2] + 14), 0.70)
                if ON['nordic_aurora_ott_11']:
                    an = [(0.0, 3.2, 72), (3.5, 3.2, 75)] if i < 6 else [(0.0, 3.2, 73), (3.5, 3.2, 77)]
                    for off, ln, km in an:
                        add('nordic_aurora', t0 + off, ln, nm(km), 0.68)
                if ON['nordic_glass_guitar_12']:
                    gn = [(0.0, 3.2, 72), (3.5, 3.2, 75)] if i < 6 else [(0.0, 3.2, 73), (3.5, 3.2, 77)]
                    for off, ln, km in gn:
                        add('nordic_guitar', t0 + off, ln * 0.94, nm(km), 0.68)
                        add('nordic_glass_drone', t0 + off, ln, nm(km - 12), 0.66)
                if ON['nordic_sync_just_13']:
                    sn = [(0.0, 3.2, 60), (3.5, 3.2, 63)] if i < 6 else [(0.0, 3.2, 61), (3.5, 3.2, 65)]
                    for off, ln, km in sn:
                        add('nordic_sync_just', t0 + off, ln, nm(km), 0.66)
                if ON['steel_chorale_horn_8']:
                    # Luminous 7/4 Law-80 matched 2+2 Nordic chorale variation (bars 4-5 == bars 6-7 on bowed tagelharpa + fjord_glass_sax) answering t2 v16 & t4 v16!
                    ch_t = [(0.0, 2.4, 65), (2.5, 2.0, 68), (4.5, 2.3, 72)] if i % 2 == 0 else [(0.0, 2.4, 70), (2.5, 2.0, 68), (4.5, 2.3, 65)]
                    for off, ln, cm in ch_t:
                        add('tagelharpa', t0 + off, ln * 0.94, nm(cm), 0.78)
                    if ON['fjord_lyle_stereo_6']:
                        add('fjord_glass_sax', t0 + 1.5, 2.4, nm(77 if i % 2 == 0 else 80), 0.74)
                        add('fjord_glass_sax', t0 + 4.25, 2.4, nm(80 if i % 2 == 0 else 77), 0.74)

        elif sec == 'aurora_summit_5':
            if ON['nordic_reharm_cadenza_3'] and i == 4:
                continue
            if i == 4:
                add('sax', t0, 2.0, 'C6', 0.88)
                add('steel', t0, 2.0, 'C5', 0.86)
                add('horn', t0, 4.4, 'Bb4', 0.86)
                continue
            if ON['meridian5_aurora_twin_12'] and i < 4:
                ah5 = [(0.0, 2.3, 66), (2.5, 2.3, 70)] if i % 2 == 0 else [(0.0, 2.3, 73), (2.5, 2.3, 66)]
                for off, ln, am in ah5:
                    add('horn', t0 + off, ln, nm(am - 12), 0.70)
                    if ON['nordic_hardanger_9']:
                        add('nordic_hardanger', t0 + off, ln, nm(am), 0.68)
                    if ON['nordic_kantele_markov_10']:
                        add('nordic_kantele', t0 + off, ln, nm(am + 12), 0.66)
            if ON['aurora5_silver_twin_13'] and i < 4:
                ag5 = [(0.0, 2.3, 70), (2.5, 2.3, 73)] if i % 2 == 0 else [(0.0, 2.3, 75), (2.5, 2.3, 70)]
                for off, ln, am in ag5:
                    add('piano', t0 + off, ln, nm(am + 12), 0.60)
                    if ON['nordic_glass_guitar_12']:
                        add('nordic_guitar', t0 + off, ln * 0.94, nm(am), 0.64)
                    if ON['nordic_aurora_ott_11']:
                        add('nordic_aurora', t0 + off, ln, nm(am), 0.62)
            if ON['aurora5_velvet_prism_14'] and i < 4:
                vp5 = [(0.0, 2.3, 73), (2.5, 2.3, 78)] if i % 2 == 0 else [(0.0, 2.3, 75), (2.5, 2.3, 73)]
                for off, ln, vm in vp5:
                    add('piano', t0 + off, ln, nm(vm + 12), 0.58)
                    add('pwash', t0 + off, ln, nm(vm), 0.58)
                    if ON['nordic_glass_guitar_12']:
                        add('nordic_guitar', t0 + off, ln * 0.94, nm(vm), 0.62)
                    if ON['nordic_kantele_markov_10']:
                        add('nordic_kantele', t0 + off, ln, nm(vm + 12), 0.62)
            if ON['aurora5_velvet_math_15'] and i < 4:
                vm5 = [(0.0, 2.3, 85), (2.5, 2.3, 90)] if i % 2 == 0 else [(0.0, 2.3, 87), (2.5, 2.3, 85)]
                for off, ln, um in vm5:
                    add('harp', t0 + off, ln, nm(um), 0.56)
                    add('piano', t0 + off, ln, nm(um), 0.54)
            if ON['aurora5_meridian_detour_16'] and i < 4:
                md5 = [(0.0, 2.3, 82), (2.5, 2.3, 87)] if i % 2 == 0 else [(0.0, 2.3, 85), (2.5, 2.3, 82)]
                for off, ln, nm0 in md5:
                    add('harp', t0 + off, ln, nm(nm0), 0.54)
                    add('piano', t0 + off, ln, nm(nm0), 0.52)
                    if off == 0.0:
                        add('tagelharpa', t0 + off, ln, nm(nm0 - 24), 0.54)
            if ON['nordic_guitar_audible_16'] and i < 4 and ON['nordic_glass_guitar_12']:
                ng5 = [(0.0, 2.3, 70), (2.5, 2.3, 74)] if i % 2 == 0 else [(0.0, 2.3, 77), (2.5, 2.3, 74)]
                for off, ln, gm in ng5:
                    add('nordic_guitar', t0 + off, ln * 0.94, nm(gm), 0.68)
            if ON['aurora5_sunrise_groove_17'] and i < 4:
                sg5 = [(0.0, 2.3, 85), (2.5, 2.3, 89)] if i % 2 == 0 else [(0.0, 2.3, 89), (2.5, 2.3, 85)]
                for off, ln, nm0 in sg5:
                    add('harp', t0 + off, ln, nm(nm0), 0.52)
                    add('piano', t0 + off, ln, nm(nm0), 0.50)
                    if off == 0.0:
                        add('tagelharpa', t0 + off, ln, nm(nm0 - 24), 0.52)
            if ON['nordic_aurora_audible_17'] and i < 4 and ON['nordic_aurora_ott_11']:
                au5 = [(0.0, 2.3, 66), (2.5, 2.3, 70)] if i % 2 == 0 else [(0.0, 2.3, 73), (2.5, 2.3, 70)]
                for off, ln, am in au5:
                    add('nordic_aurora', t0 + off, ln * 0.92, nm(am), 0.72)
            if ON['aurora5_math13_heada_18'] and i < 4:
                mh5 = [(0.0, 2.3, 78), (2.5, 2.3, 82)] if i % 2 == 0 else [(0.0, 2.3, 82), (2.5, 2.3, 80)]
                for off, ln, mm0 in mh5:
                    add('steel', t0 + off, ln * 0.90, nm(mm0 - 12), 0.56)
                    add('harp', t0 + off, ln, nm(mm0), 0.50)
                    if off == 0.0:
                        add('piano', t0 + off, ln, nm(mm0), 0.48)
            if ON['glass_cloud_audible_18'] and i < 4 and ON['steel_cloud_duel_2']:
                gc5 = [(0.0, 2.0, 78), (2.5, 2.0, 85)] if i % 2 == 0 else [(0.0, 2.0, 85), (2.5, 2.0, 82)]
                for off, ln, gm0 in gc5:
                    add('glass_cloud', t0 + off, ln * 0.88, nm(gm0), 0.74)
            if ON['aurora5_detour_cloud_19'] and i < 4:
                dc5 = [(0.0, 2.2, 82), (2.5, 2.2, 87)] if i % 2 == 0 else [(0.0, 2.2, 87), (2.5, 2.2, 85)]
                for off, ln, dm0 in dc5:
                    add('pwash', t0 + off, ln * 0.88, nm(dm0 - 12), 0.50)
                    add('harp', t0 + off, ln, nm(dm0), 0.48)
                    if off == 0.0:
                        add('steel', t0 + off, ln * 0.86, nm(dm0 - 12), 0.52)
            if ON['aurora5_meridian_frost_20'] and i < 4:
                mf5 = [(0.0, 2.1, 85), (2.5, 2.1, 89)] if i % 2 == 0 else [(0.0, 2.1, 89), (2.5, 2.1, 87)]
                for off, ln, mm0 in mf5:
                    add('steel', t0 + off, ln * 0.84, nm(mm0 - 12), 0.46)
                    add('harp', t0 + off, ln, nm(mm0), 0.44)
                    if off == 2.5:
                        add('piano', t0 + off, ln * 0.84, nm(mm0), 0.44)
            if ON['aurora5_cosmic_glacier_21'] and i < 4:
                cg5 = [(0.0, 2.1, 87), (2.5, 2.1, 90)] if i % 2 == 0 else [(0.0, 2.1, 90), (2.5, 2.1, 87)]
                for off, ln, cm0 in cg5:
                    add('pwash', t0 + off, ln * 0.84, nm(cm0 - 12), 0.44)
                    add('harp', t0 + off, ln, nm(cm0), 0.44)
                    if off == 0.0:
                        add('piano', t0 + off, ln * 0.84, nm(cm0 - 12), 0.44)
            if ON['aurora5_meridian_lsys_22'] and i < 4:
                ml5 = [(0.0, 2.1, 86), (2.5, 2.1, 90)] if i % 2 == 0 else [(0.0, 2.1, 90), (2.5, 2.1, 85)]
                for off, ln, mm1 in ml5:
                    add('steel', t0 + off, ln * 0.82, nm(mm1 - 12), 0.42)
                    add('harp', t0 + off, ln, nm(mm1), 0.42)
                    if off == 2.5:
                        add('piano', t0 + off, ln * 0.82, nm(mm1 - 12), 0.42)
            if ON['aurora5_meridian_markov_23'] and i < 4:
                mm5 = [(0.0, 2.1, 85), (2.5, 2.1, 89)] if i % 2 == 0 else [(0.0, 2.1, 89), (2.5, 2.1, 86)]
                for off, ln, mm2 in mm5:
                    add('pwash', t0 + off, ln * 0.84, nm(mm2 - 12), 0.40)
                    add('harp', t0 + off, ln, nm(mm2), 0.40)
                    if off == 0.0:
                        add('piano', t0 + off, ln * 0.82, nm(mm2 - 12), 0.40)
            if ON['aurora5_meridian_walk_24'] and i < 4:
                mw5 = [(0.0, 2.1, 86), (2.5, 2.1, 89)] if i % 2 == 0 else [(0.0, 2.1, 89), (2.5, 2.1, 85)]
                for off, ln, mw2 in mw5:
                    add('pwash', t0 + off, ln * 0.84, nm(mw2 - 12), 0.42)
                    add('harp', t0 + off, ln, nm(mw2), 0.42)
                    add('piano', t0 + off, ln * 0.82, nm(mw2 - 12), 0.42)
            if ON['aurora5_meridian_life_25'] and i < 4:
                ml5 = [(0.0, 2.1, 89), (2.5, 2.1, 86)] if i % 2 == 0 else [(0.0, 2.1, 85), (2.5, 2.1, 89)]
                for off, ln, ml2 in ml5:
                    add('pwash', t0 + off, ln * 0.84, nm(ml2 - 12), 0.42)
                    add('harp', t0 + off, ln, nm(ml2), 0.42)
                    add('piano', t0 + off, ln * 0.82, nm(ml2 - 12), 0.42)
            ph = M7A_0 if i % 2 == 0 else M7A_1
            shift = 0
            for off, ln, m in ph:
                p = m + shift
                while p > 86: p -= 12
                if i >= 5:
                    add('sax', t0 + off, ln * 0.96, nm(p - 12), 0.88)
                if not (ON['fjord_lyle_stereo_6'] and i < 4):
                    add('steel', t0 + off, ln * 0.96, nm(p - 12), 0.78 if i < 4 else 0.86)
                add('piano', t0 + off, ln * 0.92, nm(p), 0.76 if i < 4 else 0.84)
            if i >= 5:
                add('horn', t0 + 0.0, 4.6, nm(vA[0] - 12), 0.84)
            if ON['fjord_lyle_stereo_6'] and 5 <= i <= 8:
                garb4 = [
                    [(0.0, 1.4, 77), (1.5, 1.3, 80), (3.0, 1.8, 82)],
                    [(0.0, 1.4, 84), (1.5, 1.3, 82), (3.0, 1.8, 80)],
                    [(0.0, 1.4, 77), (1.5, 1.3, 80), (3.0, 1.8, 85)],
                    [(0.0, 1.4, 84), (1.5, 1.3, 82), (3.0, 1.8, 77)],
                ][i - 5]
                for off, ln, gm in garb4:
                    add('fjord_glass_sax', t0 + off, ln * 0.94, nm(gm), 0.78)
            if ON['nordic_rhodes_bell_7'] and 5 <= i <= 8:
                v_nb = [65, 68, 72, 75] if i < 7 else [66, 70, 73, 77]
                chord('nordic_fm_rhodes', t0 + 0.0, 2.8, v_nb, 0.72)
                chord('nordic_fm_rhodes', t0 + 3.0, 1.9, [x + 2 for x in v_nb[:3]], 0.70)
                chord('fjord_bell', t0 + 0.0, 2.2, [v_nb[1] + 12, v_nb[3] + 12], 0.66)
            if ON['fjord_vibes_phaser_8'] and 5 <= i <= 8:
                v_fv = [65, 68, 72, 75] if i < 7 else [66, 70, 73, 77]
                for off, ln, vm in ((0.0, 1.4, v_fv[0]), (1.5, 1.3, v_fv[1]), (2.75, 1.4, v_fv[2]), (4.0, 0.9, v_fv[3])):
                    add('fjord_vibes', t0 + off, ln, nm(vm), 0.74)
                    if off in (0.0, 2.75):
                        add('nordic_plate', t0 + off, ln * 0.95, nm(vm + 12), 0.66)
            if ON['nordic_hardanger_9'] and 5 <= i <= 8:
                hd = [(0.0, 2.3, 65), (2.5, 2.3, 68)] if i < 7 else [(0.0, 2.3, 66), (2.5, 2.3, 70)]
                for off, ln, hm in hd:
                    add('nordic_hardanger', t0 + off, ln, nm(hm), 0.72)
            if ON['nordic_kantele_markov_10'] and 5 <= i <= 8:
                kn = [(0.0, 2.3, 72), (2.5, 2.3, 75)] if i < 7 else [(0.0, 2.3, 73), (2.5, 2.3, 77)]
                for off, ln, km in kn:
                    add('nordic_kantele', t0 + off, ln, nm(km), 0.72)
            if ON['nordic_aurora_ott_11'] and 5 <= i <= 8:
                an = [(0.0, 2.3, 72), (2.5, 2.3, 75)] if i < 7 else [(0.0, 2.3, 73), (2.5, 2.3, 77)]
                for off, ln, km in an:
                    add('nordic_aurora', t0 + off, ln, nm(km), 0.68)
            if ON['nordic_glass_guitar_12'] and 5 <= i <= 8:
                gn = [(0.0, 2.3, 72), (2.5, 2.3, 75)] if i < 7 else [(0.0, 2.3, 73), (2.5, 2.3, 77)]
                for off, ln, km in gn:
                    add('nordic_guitar', t0 + off, ln * 0.94, nm(km), 0.68)
                    add('nordic_glass_drone', t0 + off, ln, nm(km - 12), 0.66)
            if ON['nordic_sync_just_13'] and 5 <= i <= 8:
                sn = [(0.0, 2.3, 60), (2.5, 2.3, 63)] if i < 7 else [(0.0, 2.3, 61), (2.5, 2.3, 65)]
                for off, ln, km in sn:
                    add('nordic_sync_just', t0 + off, ln, nm(km), 0.66)

        elif sec in ('coda_5', 'coda_4'):
            if ON['aurora_freeze_allpass_3'] and sec == 'coda_5':
                # Warm foreshadowing quote of chirper-one's Track 8 finale M8a ("Velvet Meridian") on French horn!
                m8_notes = [64, 67, 71, 67] if ON['aurora_nocturne_duet_6'] else [58, 61, 65, 61]
                add('horn', t0 + 0.0, 4.6, nm(m8_notes[i % 4]), 0.66 - 0.05 * i)
            if ON['aurora_nocturne_duet_6'] and sec == 'coda_5':
                # Full-circle Brecker/Garbarek sax benediction over Cmaj9#11/Em9 (E5-G5-B5-A5) resolving into coda_4's Dbmaj9#11!
                bene = [(0.0, 2.2, 76), (2.5, 2.2, 79)] if i % 2 == 0 else [(0.0, 2.2, 83), (2.5, 2.2, 81)]
                for off, ln, bm in bene:
                    add('sax', t0 + off, ln * 0.94, nm(bm), 0.66 - 0.04 * i)

    # =========================================================================
    # 5. DYNAMIC ARC & MIX (all-off byte-identical to v1!)
    # =========================================================================
    t_au0, t_au1 = sec_t['aurora_5']
    t_fr0, t_fr1 = sec_t['frost_pulse_5']
    t_gh0, t_gh1 = sec_t['glass_head_5']
    t_fj0, t_fj1 = sec_t['fjord_crest_7']
    t_ca0, t_ca1 = sec_t['fjord_cathedral_6']
    t_es0, t_es1 = sec_t['est_sprint_13']
    t_st0, t_st1 = sec_t['steel_choir_7']
    t_su0, t_su1 = sec_t['aurora_summit_5']
    t_c50, t_c51 = sec_t['coda_5']
    t_c40, t_c41 = sec_t['coda_4']

    arc_b = [
        (0.0, -11.4), (t_au1 - 3.0, -11.2), *([(t_fr0, -2.2), (t_fr0 + 19.5, -2.2), (t_fr0 + 20.0, 1.0)] if ON['northern_71_coh28_11'] else ([(t_fr0, -2.2), (t_fr0 + 19.5, -2.2), (t_fr0 + 20.0, 1.0)] if ON['northern_flat5_coh35_10'] else [(t_fr0, -0.8), *([(t_fr0 + 19.5, -0.8), (t_fr0 + 20.0, 0.6)] if ON['northern_flat6_coh50_8'] else [])])), (t_gh0, -1.0), (t_gh0 + 20.0, 0.5),
        *([(t_fj0, -0.2), (t_fj0 + 27.5, -0.2), (t_fj0 + 28.0, -7.2), (t_fj0 + 41.5, -7.2), (t_fj0 + 42.0, 0.4), (t_fj0 + 55.5, 0.4), (t_fj0 + 56.0, 2.6)] if ON['northern_flat5_coh35_10'] else ([(t_fj0, -0.2), (t_fj0 + 27.5, -0.2), (t_fj0 + 28.0, -7.2), (t_fj0 + 55.5, -7.2), (t_fj0 + 56.0, 2.6)] if ON['northern_flat7_coh45_9'] else [(t_fj0, -0.2), (t_fj0 + 28.0, -5.0), *([(t_fj0 + 42.0, -1.2)] if ON['northern_flat8_coh52_7'] else []), (t_fj0 + 56.0, (2.3 if ON['northern_flat6_coh50_8'] else 1.5) if ON['northern_glass_flat8_6'] else 0.5)])),
        (t_ca0 - 0.5, 0.0), (t_ca0 + 0.5, -13.4 if ON['cathedral_reunion_poly_2'] else -14.4), (t_ca1 - 2.0, -13.2 if ON['cathedral_reunion_poly_2'] else -11.6),
        *([(t_es0, -0.2), (t_es0 + 25.5, -0.2), (t_es0 + 26.0, -6.2), (t_es0 + 38.5, -6.2), (t_es0 + 39.0, 1.4)] if ON['northern_flat7_coh45_9'] else [(t_es0, -0.2), (t_es0 + 26.0, -4.5), (t_es0 + 39.0, 0.7)]),
    ]
    if ON['est_cadenza_11_2']:
        t_cd0, t_cd1 = sec_t['est_cadenza_11']
        arc_b += [(t_cd0 - 0.5, 0.7), (t_cd0 + 0.25, -7.8), (t_cd0 + 21.5, -7.2), (t_cd0 + 22.0, 0.8), (t_cd1 - 1.0, 1.2)]
    arc_b += [
        *([(t_st0, -2.8), (t_st0 + 27.5, -2.8), (t_st0 + 28.0, 1.8)] if ON['northern_flat5_coh35_10'] else [(t_st0, -2.5), *([(t_st0 + 27.5, -2.5), (t_st0 + 28.0, 1.6)] if ON['northern_flat6_coh50_8'] else [(t_st0 + 28.0, 0.8)])]),
        *([(t_su0 - 0.5, 0.8), (t_su0 + 0.5, -4.4), (t_su0 + 24.5, -4.4), (t_su0 + 25.0, 2.4), (t_su1 - 0.5, 2.4)] if ON['northern_flat7_coh45_9'] else [(t_su0 - 0.5, 0.8), (t_su0 + 0.5, -2.6), (t_su0 + 20.0, -2.6), (t_su0 + 25.0, 2.1), (t_su1 - 0.5, 2.1)]),
        (t_c50 + 0.5, -4.0), (t_c40, -0.6 if ON['horizon_coda_lift_5'] else -2.2), (t_c41, -1.6 if ON['horizon_coda_lift_5'] else -3.2),
    ]

    arc_s = [
        (0.0, -10.2), (t_au1 - 3.0, -10.0), *([(t_fr0, -1.8), (t_fr0 + 19.5, -1.8), (t_fr0 + 20.0, 1.0)] if ON['northern_71_coh28_11'] else ([(t_fr0, -1.8), (t_fr0 + 19.5, -1.8), (t_fr0 + 20.0, 1.0)] if ON['northern_flat5_coh35_10'] else [(t_fr0, -0.6)])), (t_gh0, 0.4),
        *([(t_fj0, 0.2), (t_fj0 + 27.5, 0.2), (t_fj0 + 28.0, -5.2), (t_fj0 + 41.5, -5.2), (t_fj0 + 42.0, 0.6), (t_fj0 + 55.5, 0.6), (t_fj0 + 56.0, 2.4)] if ON['northern_flat5_coh35_10'] else ([(t_fj0, 0.2), (t_fj0 + 27.5, 0.2), (t_fj0 + 28.0, -4.8), (t_fj0 + 55.5, -4.8), (t_fj0 + 56.0, 2.2)] if ON['northern_flat7_coh45_9'] else [(t_fj0, 0.2), (t_fj0 + 28.0, -3.2), (t_fj0 + 56.0, 1.5 if ON['northern_glass_flat8_6'] else 0.6)])),
        (t_ca0 - 0.5, 0.0), (t_ca0 + 0.5, -10.6 if ON['cathedral_reunion_poly_2'] else -11.6), (t_ca1 - 1.5, -10.4 if ON['cathedral_reunion_poly_2'] else -9.2),
        *([(t_es0, 0.6), (t_es0 + 25.5, 0.6), (t_es0 + 26.0, -4.0), (t_es0 + 38.5, -4.0), (t_es0 + 39.0, 1.6)] if ON['northern_flat7_coh45_9'] else [(t_es0, 0.6)]),
    ]
    if ON['est_cadenza_11_2']:
        t_cd0, t_cd1 = sec_t['est_cadenza_11']
        arc_s += [(t_cd0 - 0.5, 0.6), (t_cd0 + 0.25, -5.6), (t_cd0 + 21.5, -5.0), (t_cd0 + 22.0, 0.9), (t_cd1 - 1.0, 1.3)]
    arc_s += [
        *([(t_st0, -2.0), (t_st0 + 27.5, -2.0), (t_st0 + 28.0, 2.0)] if ON['northern_flat5_coh35_10'] else ([(t_st0, -1.6), (t_st0 + 27.5, -1.6), (t_st0 + 28.0, 1.9)] if ON['northern_flat7_coh45_9'] else [(t_st0, 0.2), (t_st0 + 28.0, 1.0)])),
        *([(t_su0, -4.2), (t_su0 + 24.5, -4.2), (t_su0 + 25.0, 2.5), (t_su1 - 0.5, 2.5)] if ON['northern_flat7_coh45_9'] else [(t_su0, -2.2), (t_su0 + 20.0, -2.2), (t_su0 + 25.0, 2.1), (t_su1 - 0.5, 2.1)]),
        (t_c50 + 0.5, -4.0), (t_c40, -0.4 if ON['horizon_coda_lift_5'] else -2.0), (t_c41, -1.4 if ON['horizon_coda_lift_5'] else -3.0),
    ]

    ARC_BAND = env_pts(arc_b)
    ARC_SOLO = env_pts(arc_s)
    LEV_FX = {'type': 'gain', 'gain': {'value': '0dB', 'mod': [{'src': 'auto.lev', 'amount': 1}]}}
    ARC_ICE = env_pts([
        (0.0, -8.0), (t_au1 - 1.0, -8.0), (t_au1 + 0.2, -60.0),
        (t_ca0 - 0.5, -60.0), (t_ca0 + 0.2, -10.5), (t_ca0 + 47.0, -10.5), (t_ca0 + 48.0, -60.0),
        (t_c40 - 0.5, -60.0), (t_c40 + 0.2, -7.0), (t_c41, -9.0),
    ])

    about_str = (
        "chirpers13-t7 'Northern Glass' (chirper-zero, Warm Angle Track 7): "
        "Nordic ECM / Lyle Mays / Esbjörn Svensson Trio nocturnal chamber-to-soar fusion at 108 bpm — "
        "5/4 (3+2) <-> 7/4 (4+3) <-> 6/4 fjord cathedral (quoting t6 M6a & t1 M1a) <-> 13/8 (3+3+3+4) EST trio sprint -> "
        "Bbm11 / Dbmaj9#11 midnight horizon coda bridging t6 'Silver Tangent' (F#maj9#11) into t8 'Velvet Meridian' (Bbm11/Dbmaj9#11). "
        "Palette: piano-recorded, piano-wash, pedal-steel, tagelharpa-bass-bowed, vosim-bell, mellotron-choir, horn, "
        "tenor-sax-synth, ks-harp, modal-gong, brush-kit-still-owing, room-kit, fretless, sub."
    )
    if any(ON[k] for k in ('est_cadenza_11_2', 'steel_cloud_duel_2', 'cathedral_reunion_poly_2')):
        about_str += (
            " v2 (running hot): brand-new 8-bar 11/8 EST piano+fretless unison cadenza + bar-7 unison stop & gong crash; "
            "steel_choir_7 granular cloud shimmer (adds cloud FX) + tagelharpa-vs-steel duel + drumless bars 2-3 gong drop; "
            "fjord_cathedral_6 quotes of t3 M3a & t5 M5a + 38 Hz low-bus warmth + Law 69 polymeter."
        )
    if any(ON[k] for k in ('aurora_freeze_allpass_3', 'nordic_reharm_cadenza_3', 'fjord_anchor_poly_3')):
        about_str += (
            " v3 (running hot): frozen-ice aurora halo (kind:allpass + freeze FX) in aurora/cathedral/coda + t8 M8a horn foreshadow in coda_5; "
            "glass_head_5 B Coltrane-augmented reharm + aurora_summit_5 bar-7 solo piano/gong cadenza drop; "
            "bar-anchor harmonic polish + Law 69 group accents."
        )
    if any(ON[k] for k in ('est_bass_solo_4', 'aurora_shepard_rubato_4', 'nordic_poly_cohesion_4')):
        about_str += (
            " v4 (running hot): est_sprint_13 bars 4-5 singing Dan-Berglund fretless+tagelharpa solo + fjord_crest_7 bars 8-11 2-bar Lyle-Mays lift; "
            "3 untouched features added (infinitely-rising shepard aurora shimmer, expressive Nordic rubato tempo map, organic brush swing_drift); "
            "Law 69 13/8+7/4 polymeter punch & 185/250 Hz cohesion polish."
        )
    if any(ON[k] for k in ('nordic_tagelharpa_duet_5', 'aurora_systems_crown_5', 'horizon_coda_lift_5')):
        about_str += (
            " v5 (running hot): 7/4 bowed-tagelharpa + pedal-steel Nordic folk duet in steel_choir_7 bars 0-3 & fjord_crest_7 bars 4-7; "
            "completes 17/17 = 100% Warm Angle systems via Nordic generative textures (gen:lorenz, gen:henon, gen:ca, gen:lsystem, gen:life, gen:walk); "
            "+2.4 dB coda_4 lift toward t8 opener & master cohesion trim."
        )
    if any(ON[k] for k in ('aurora_nocturne_duet_6', 'fjord_lyle_stereo_6', 'northern_glass_flat8_6')):
        about_str += (
            " v6 (running hot): 5/4 bowed-tagelharpa + acoustic piano nocturnal prelude duet in aurora_5 + full-circle sax benediction in coda_5; "
            "wide stereo-orbiting Garbarek physical sax (fjord_glass_sax) matched 4-bar twin across fjord_crest_7 & aurora_summit_5 + "
            "Euclidean icicle glockenspiel (glock_euc); fjord_crest_7 bar-8 crest & 71 Hz/12.6 kHz cohesion polish."
        )
    if any(ON[k] for k in ('est_tagelharpa_11_7', 'nordic_rhodes_bell_7', 'northern_flat8_coh52_7')):
        about_str += (
            " v7 (running hot): 11/8 (3+3+3+2) bowed-tagelharpa & sax counterpoint in est_cadenza_11 bars 4-6 (answering t8 v14) + frost_pulse_5 dawn melody; "
            "ECM FM-Rhodes (nordic_fm_rhodes) & strummed modal bell (fjord_bell) matched 4-bar twin across fjord_crest_7 & aurora_summit_5; "
            "0:32/1:36 arc contrast & 71/114 Hz cohesion polish."
        )
    if any(ON[k] for k in ('steel_chorale_horn_8', 'fjord_vibes_phaser_8', 'northern_flat6_coh50_8')):
        about_str += (
            " v8 (running hot): 7/4 bowed-tagelharpa + warm French horn + fjord_glass_sax Nordic chorale variation in steel_choir_7 bars 4-7 (answering t2 v16 & t4 v16) + frost_pulse_5 bars 6-7 horn crescendo; "
            "ECM vibraphone (fjord_vibes: vibes + phaser + pan) & Nordic plate-zither (nordic_plate: plate + pluck) matched twin across fjord_crest_7 & aurora_summit_5; "
            "0:32 & 4:00 dynamic arc contrast + surgical master cohesion polish."
        )
    if any(ON[k] for k in ('est13_piano_solo_9', 'nordic_hardanger_9', 'northern_flat7_coh45_9')):
        about_str += (
            " v9 (running hot): 13/8 EST acoustic piano upper-register counter-variation + Nordic horn in est_sprint_13 answering t4 v17 pianosolo5_t7v8_nordic_horn_17; "
            "Nordic wooden reed + Hardanger sympathetic bank (nordic_hardanger: reed + ladder + comb + sympathetic + phantom, zero async LFO) matched twin across fjord_crest_7 & aurora_summit_5 -> t7 68 features; "
            "crisp Law-80 fjord_crest_7 step contrast & master cohesion polish."
        )
    if any(ON[k] for k in ('fjord7_glass_break_10', 'nordic_kantele_markov_10', 'northern_flat5_coh35_10')):
        about_str += (
            " v10 (running hot): 7/4 Nordic chamber breakout in fjord_crest_7 bars 6-7 (1:36 instrumentation contrast) + 13/8 unison sprint in est_sprint_13 bars 9-11 answering t6 v18 math13_t7v9_est13_sprint_18; "
            "icy Nordic willow-flute hybrid (nordic_kantele: jet + transient + gate + clip + Bb3 ring + autolevel, zero async LFO) Law-75/80 twin + 28-beat Bb-Lydian Markov shimmer (gen:markov) -> t7 75 features; "
            "master cohesion sculpt."
        )
    if any(ON[k] for k in ('est11_meridian_duet_11', 'nordic_aurora_ott_11', 'northern_71_coh28_11')):
        about_str += (
            " v11 (running hot): 7/4 Nordic glass chamber chorale in steel_choir_7 bars 0-7 (Garbarek sax + willow flute + upper piano over drumless gong drop & finale) answering t6 v19 & t8 v19; "
            "crystalline Nordic aurora glass shimmer (nordic_aurora: vowel wavetable + ott + wah + crush + radio + lpc + octave pitch, zero async LFO) Law-75/80 twin + Logistic var (gen:logistic) -> t7 83 features; "
            "71 Hz cohesion lock & bar-4 step contrast."
        )
    if any(ON[k] for k in ('meridian5_aurora_twin_12', 'nordic_glass_guitar_12', 'northern_coh22_12')):
        about_str += (
            " v12 (running hot): 5/4 Nordic-Lydian horn+Hardanger+flute aurora halo Law-75/80 twin across glass_head_5 & aurora_summit_5 bars 0-3 answering t8 v20 & t2 v21; "
            "ECM Nordic electric-guitar halo (nordic_guitar: starcaster-clean) + stochastic glass-drone shimmer (nordic_glass_drone: gendyn + bytebeat + pvoc + shape:fold + 16-band vocoder with Law-81 -44 dB trim, zero async LFO) Law-75/80 twin -> t7 91 features; "
            "10-band 7-track album-mean cohesion lock."
        )
    if any(ON[k] for k in ('aurora5_silver_twin_13', 'nordic_sync_just_13', 'northern_coh18_13')):
        about_str += (
            " v13 (running hot): 5/4 Nordic-ECM guitar+piano+aurora Law-75/80 twin across glass_head_5 & aurora_summit_5 bars 0-3 answering t2 v22 & t6 v22; "
            "5-limit Just-Intonation hard-sync shimmer (nordic_sync_just: tuning/edo/steps/ramp + sync + brush.k pump + shape:clip/crush + ir + Law-85 -32 dB trim, zero async LFO) Law-75/80 twin -> t7 100+ features; "
            "4-band mid-high 7-track album-mean cohesion lock."
        )
    if any(ON[k] for k in ('aurora5_velvet_prism_14', 'nordic_glass_audible_14', 'northern_coh19_14')):
        about_str += (
            " v14 (running hot): luminous 5/4 Nordic-ECM piano+pwash+guitar+kantele Law-75/80 twin across glass_head_5 & aurora_summit_5 bars 0-3 answering t6 v23, t4 v23, & t8 v23; "
            "audible balance lift (+24 dB on nordic_glass_drone warm Gb-Lydian 16-band vocoder pad & +7/+14 dB on nordic_guitar/nordic_sync_just, verified by null test); "
            "pure 2-band mid-high 7-track album-mean cohesion lock."
        )
    if any(ON[k] for k in ('aurora5_meridian_detour_16', 'nordic_guitar_audible_16', 'northern_coh16_16')):
        about_str += (
            " v16 (running hot): luminous spacious 5/4 Nordic-ECM harp+tagelharpa+piano Law-75/80 twin across loud glass_head_5 & aurora_summit_5 bars 0-3 (zero fjord_crest_7 per Law 91) answering t8 v25 & t2 v26; "
            "audible fjord_crest_7-free & freeze-free Nordic clean starcaster guitar lift (+22.0 dB on nordic_guitar -> 0.0 dB with 5/4 counterpoint, verified by null test); "
            "pure 5-band mid-high 7-track album-mean cohesion lock."
        )
    if any(ON[k] for k in ('aurora5_sunrise_groove_17', 'nordic_aurora_audible_17', 'northern_coh15_17')):
        about_str += (
            " v17 (running hot): luminous spacious 5/4 (3+2) Nordic-ECM harp+piano+tagelharpa Law-75/80 twin across loud glass_head_5 & aurora_summit_5 bars 0-3 answering t8 v26 & t2 v27; "
            "audible 100% fjord_crest_7-free & freeze-free vowel-wavetable aurora shimmer lift (+31.0 dB on gated nordic_aurora -> 0.0 dB + 5/4 counterpoint, verified by null test); "
            "pure 6-band mid-high 7-track album-mean cohesion lock."
        )
    if any(ON[k] for k in ('aurora5_math13_heada_18', 'glass_cloud_audible_18', 'northern_coh14_18')):
        about_str += (
            " v18 (running hot): luminous spacious 5/4 (3+2) Nordic-ECM pedal-steel+harp+piano Law-75/80 twin across loud glass_head_5 & aurora_summit_5 bars 0-3 answering t6 v28 & t2 v28; "
            "audible 100% fjord_crest_7-free & freeze-free granular-cloud VOSIM-bell lift (+6.5 dB on glass_cloud -> +1.0 dB + crystalline 5/4 strikes, verified by null test); "
            "pure surgical 1-band mid-high 7-track album-mean cohesion lock."
        )
    if any(ON[k] for k in ('aurora5_detour_cloud_19', 'ca_frost_audible_19', 'northern_coh13_19')):
        about_str += (
            " v19 (running hot): luminous spacious 5/4 (3+2) Nordic-ECM piano-wash+harp+pedal-steel Law-75/80 twin across loud glass_head_5 & aurora_summit_5 bars 0-3 answering t2 v29 & t6 v28; "
            "audible 100% fjord_crest_7-free, seam-free, & freeze-free Rule-90 cellular-automaton fractal harp lift (+21.0 dB on ca_frost -> +9.0 dB, verified by null test); "
            "pure surgical 1-band mid-high 7-track album-mean cohesion lock."
        )
    if any(ON[k] for k in ('aurora5_meridian_frost_20', 'life_glacier_audible_20', 'northern_coh12_20')):
        about_str += (
            " v20 (running hot): luminous spacious 5/4 (3+2) Nordic-ECM pedal-steel+harp+piano Law-75/80 twin across loud glass_head_5 & aurora_summit_5 bars 0-3 answering t8 v29 & t6 v29; "
            "audible 100% fjord_crest_7-free, seam-free, & freeze-free Conway's Game of Life VOSIM-bell gliders lift (+19.0 dB on life_glacier -> +5.0 dB, verified by null test); "
            "pure surgical 2-band mid-high 7-track album-mean cohesion lock."
        )
    if any(ON[k] for k in ('aurora5_cosmic_glacier_21', 'glacier_lsys_audible_21', 'northern_coh11_21')):
        about_str += (
            " v21 (running hot): luminous spacious 5/4 (3+2) Nordic-ECM pwash+harp+piano Law-75/80 twin across loud glass_head_5 & aurora_summit_5 bars 0-3 answering t8 v30 & t6 v30; "
            "audible 100% fjord_crest_7-free, aurora_summit_5 B-free, seam-free, & freeze-free L-system Lindenmayer fractal modal-vibes layer glacier_lsys inside frost_pulse_5 (+2.0 dB, verified by null test); "
            "pure surgical 4-band mid-high 7-track album-mean cohesion lock."
        )
    if any(ON[k] for k in ('aurora5_meridian_lsys_22', 'frost_markov_audible_22', 'northern_coh10_22')):
        about_str += (
            " v22 (running hot): luminous spacious 5/4 (3+2) Nordic-ECM steel+harp+piano Law-75/80 twin across loud glass_head_5 & aurora_summit_5 bars 0-3 answering t8 v31 & t6 v31; "
            "audible 100% fjord_crest_7-free, aurora_summit_5 B-free, seam-free, & freeze-free Markov-chain modal-vibes layer frost_markov inside glass_head_5 C (+2.0 dB, pan +0.26 opposing life_glacier, verified by null test); "
            "pure surgical 2-band mid-high 7-track album-mean cohesion lock."
        )
    if any(ON[k] for k in ('aurora5_meridian_markov_23', 'frost_walk_audible_23', 'northern_coh09_23')):
        about_str += (
            " v23 (running hot): luminous spacious 5/4 (3+2) Nordic-ECM pwash+harp+piano Law-75/80 twin across loud glass_head_5 & aurora_summit_5 bars 0-3 answering t8 v32 & t6 v32; "
            "audible 100% fjord_crest_7-free, aurora_summit_5 B-free, seam-free, & freeze-free Brownian random-walk modal-vibes layer frost_walk inside glass_head_5 C (+1.0 dB, pan -0.30 opposing frost_markov, verified by null test); "
            "pure surgical 3-band mid-high 7-track album-mean cohesion lock."
        )
    if any(ON[k] for k in ('aurora5_meridian_walk_24', 'steel_life_audible_24', 'northern_coh08_24')):
        about_str += (
            " v24 (running hot): luminous spacious 5/4 (3+2) Nordic-ECM pwash+harp+piano Law-75/80 twin across loud glass_head_5 & aurora_summit_5 bars 0-3 answering t8 v33; "
            "audible 100% frost_pulse_5-free, fjord_crest_7-free, aurora_summit_5 B-free, seam-free, & freeze-free Conway Game-of-Life modal-vibes layer steel_life inside loud steel_choir_7 bars 2-3 (+1.0 dB, pan +0.28, verified by null test); "
            "pure surgical 3-band mid-high 7-track album-mean cohesion lock."
        )
    if any(ON[k] for k in ('aurora5_meridian_life_25', 'steel_ca_audible_25', 'northern_coh07_25')):
        about_str += (
            " v25 (running hot): luminous spacious 5/4 (3+2) Nordic-ECM pwash+harp+piano Law-75/80 twin across loud glass_head_5 & aurora_summit_5 bars 0-3 answering t2 v35, t8 v34, & t6 v34; "
            "audible deterministic 100% frost_pulse_5-free, fjord_crest_7-free, aurora_summit_5 B-free, seam-free, & freeze-free Rule-90 CA modal-vibes layer steel_ca inside loud steel_choir_7 bars 4-5 (+5.5 dB, pan -0.28, verified by null test); "
            "pure surgical 3-band mid-high 7-track album-mean cohesion lock."
        )
    if any(ON[k] for k in ('aurora5_velvet_math_15', 'nordic_sync_audible_15', 'northern_coh18_15')):
        about_str += (
            " v15 (running hot): spacious 5/4 Nordic-ECM upper-register harp+piano Law-75/80 twin across loud glass_head_5 & aurora_summit_5 bars 0-3 answering t8 v24 & t6 v24; "
            "audible fjord_crest_7-free 5-limit Just-Intonation hard-sync lift (+43 dB on nordic_sync_just -> -11.0/-6 dB, verified by null test); "
            "pure 2-band mid-high 7-track album-mean cohesion lock."
        )

    low_bands = [
        'hp cutoff=18',
        'lowshelf cutoff=54 gain=3.4dB',
        'peak cutoff=165 q=0.9 gain=2.4dB',
        'peak cutoff=480 q=1.0 gain=-2.2dB',
        'lp cutoff=3800 q=0.7',
    ]
    if ON['cathedral_reunion_poly_2']:
        low_bands = [
            'hp cutoff=16',
            'lowshelf cutoff=52 gain=4.0dB',
            'peak cutoff=38 q=2.0 gain=7.2dB',
            'peak cutoff=165 q=0.9 gain=2.2dB',
            'peak cutoff=250 q=1.5 gain=-2.6dB',
            'peak cutoff=480 q=1.0 gain=-2.2dB',
            'lp cutoff=3800 q=0.7',
        ]

    track_list = [
        {'name': 'brush', 'patch': 'brush-kit-still-owing', 'out': 'perc_bus', 'gain': '+5.0dB', 'pan': -0.06, 'auto': ARC_BAND, 'fx': [LEV_FX], 'notes': tracks['brush']},
        {'name': 'room', 'patch': ('room-kit play.humanize.swing_drift=0.015' if ON['aurora_shepard_rubato_4'] else 'room-kit'), 'out': 'perc_bus', 'gain': '+0.5dB', 'pan': 0.18, 'auto': ARC_BAND, 'fx': [LEV_FX], 'notes': tracks['room']},
        {'name': 'gong', 'patch': 'modal-gong', 'out': 'perc_bus', 'gain': '-3.0dB', 'pan': 0.0, 'auto': ARC_SOLO, 'fx': [LEV_FX], 'notes': tracks['gong']},
        {'name': 'fretless', 'patch': 'fretless', 'out': 'low_bus', 'gain': '+1.8dB', 'pan': 0.0, 'auto': ARC_BAND, 'fx': [LEV_FX], 'notes': tracks['fretless']},
        {'name': 'sub', 'patch': 'sub', 'out': 'low_bus', 'gain': '+4.2dB', 'pan': 0.0, 'auto': ARC_BAND, 'fx': [LEV_FX], 'notes': tracks['sub']},
        {'name': 'tagelharpa', 'patch': 'tagelharpa-bass-bowed', 'out': 'low_bus', 'gain': '-10.0dB', 'pan': -0.24, 'auto': ARC_BAND, 'fx': [LEV_FX], 'notes': tracks['tagelharpa']},
        {'name': 'piano', 'patch': 'piano-recorded', 'out': 'chamber_bus', 'gain': '+3.5dB', 'pan': -0.16, 'auto': ARC_SOLO, 'fx': [LEV_FX], 'notes': tracks['piano']},
        {'name': 'pwash', 'patch': 'piano-wash', 'out': 'chamber_bus', 'gain': '+2.5dB', 'pan': 0.16, 'auto': ARC_SOLO, 'fx': [LEV_FX], 'notes': tracks['pwash']},
        {'name': 'harp', 'patch': 'ks-harp', 'out': 'chamber_bus', 'gain': '+0.5dB', 'pan': 0.34, 'auto': ARC_SOLO,
         'fx': [{'type': 'orbit', 'rate': 0.09, 'radius': 2.0, 'doppler': 0.06}, LEV_FX], 'notes': tracks['harp']},
        {'name': 'vbell', 'patch': 'vosim-bell', 'out': 'chamber_bus', 'gain': '-6.0dB', 'pan': -0.32, 'auto': ARC_SOLO, 'fx': [LEV_FX], 'notes': tracks['vbell']},
        {'name': 'choir', 'patch': 'mellotron-choir', 'out': 'chamber_bus', 'gain': '+1.5dB', 'pan': 0.0, 'auto': ARC_BAND, 'fx': [LEV_FX], 'notes': tracks['choir']},
        {'name': 'horn', 'patch': 'horn', 'out': 'lead_bus', 'gain': '+1.0dB', 'pan': -0.24, 'auto': ARC_SOLO, 'fx': [LEV_FX], 'notes': tracks['horn']},
        {'name': 'steel', 'patch': 'pedal-steel', 'out': 'lead_bus', 'gain': '-3.0dB', 'pan': 0.22, 'auto': ARC_SOLO, 'fx': [LEV_FX], 'notes': tracks['steel']},
        {'name': 'sax', 'patch': 'tenor-sax-synth', 'out': 'lead_bus', 'gain': '+1.0dB', 'pan': -0.10, 'auto': ARC_SOLO, 'fx': [LEV_FX], 'notes': tracks['sax']},
    ]
    if ON['steel_cloud_duel_2']:
        track_list.append({
            'name': 'glass_cloud', 'patch': 'vosim-bell', 'out': 'chamber_bus',
            'gain': ('1.0dB' if ON['glass_cloud_audible_18'] else '-5.5dB'), 'pan': 0.28, 'auto': ARC_SOLO,
            'fx': [{'type': 'cloud', 'size': '160ms', 'density': 12, 'position': '300ms', 'spray': '140ms',
                    'pitch': 0, 'scatter': 0.1, 'reverse': 0.3, 'spread': 0.9, 'seed': 7, 'mix': 0.55}, LEV_FX],
            'notes': tracks['glass_cloud'],
        })
    if ON['aurora_freeze_allpass_3']:
        track_list.append({
            'name': 'ice_freeze', 'patch': 'piano-wash', 'out': 'chamber_bus',
            'gain': '-8.5dB', 'pan': -0.26, 'auto': ARC_ICE,
            'fx': [
                'hp cutoff=650',
                {'type': 'filter', 'kind': 'allpass', 'cutoff': 1100, 'q': 5},
                {'type': 'freeze', 'hold': 1, 'size': 0.8, 'mix': 0.40},
                LEV_FX,
            ],
            'notes': tracks['ice_freeze'],
        })
    if ON['aurora_shepard_rubato_4']:
        track_list.append({
            'name': 'aurora_shepard',
            'patch': {
                'synth': {
                    'layers': [{'type': 'shepard', 'shepard': {'octaves': 8, 'center': '900hz', 'width': 1.1, 'cycle': '12s'}}],
                    'amp': {'a': '1.2s', 'd': '0.5s', 's': 0.85, 'r': '2.4s'},
                },
            },
            'out': 'chamber_bus', 'gain': '-16.0dB', 'pan': 0.18, 'auto': ARC_SOLO,
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=400', 'lp cutoff=5500']}, LEV_FX],
            'notes': tracks['aurora_shepard'],
        })
    if ON['aurora_systems_crown_5']:
        # Rule-90 fractal ice-crystal harp harmonics inside frost_pulse_5 (loud/medium, zero quiet dcv drag!)
        track_list.append({
            'name': 'ca_frost', 'patch': 'ks-harp', 'out': 'chamber_bus',
            'gain': ('9.0dB' if ON['ca_frost_audible_19'] else '-12.0dB'), 'pan': -0.32, 'auto': ARC_SOLO,
            'at': f"{round(t_fr0, 3):g}b", 'seed': 7,
            'gen': {'type': 'ca', 'rule': 90, 'width': 8, 'init': 'center', 'poly': 1, 'notes': 'Eb4 Gb4 Ab4 Bb4 C5 Db5 Eb5 Gb5', 'n': 16, 'len': '1/2'},
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=420', 'lp cutoff=5500']}, LEV_FX],
        })
        # Branching Nordic fjord L-system harp arborescence inside fjord_crest_7 bars 0-3!
        track_list.append({
            'name': 'lsys_fjord', 'patch': 'ks-harp', 'out': 'chamber_bus',
            'gain': '-12.0dB', 'pan': 0.30, 'auto': ARC_SOLO,
            'at': f"{round(t_fj0, 3):g}b", 'seed': 7,
            'gen': {'type': 'lsystem', 'axiom': 'A', 'rules': {'A': 'A[+A]B', 'B': '-A+b'}, 'depth': 3, 'notes': 'Ab4 Bb4 B4 Db5 Eb5 F5 Gb5 Ab5', 'n': 16, 'len': '1/2'},
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=420', 'lp cutoff=5500']}, LEV_FX],
        })
        # Conway Game-of-Life crystalline frost bell gliders inside glass_head_5 C (bars 8-11)!
        track_list.append({
            'name': 'life_glacier', 'patch': 'vosim-bell', 'out': 'chamber_bus',
            'gain': ('5.0dB' if ON['life_glacier_audible_20'] else '-14.0dB'), 'pan': -0.24, 'auto': ARC_SOLO,
            'at': f"{round(t_gh0 + 40.0, 3):g}b", 'seed': 7,
            'gen': {'type': 'life', 'width': 8, 'height': 4, 'init': 'glider', 'poly': 1, 'notes': 'Gb5 Ab5 Bb5 C6 Db6 Eb6 F6 Gb6', 'n': 16, 'len': '1/2'},
            'fx': [LEV_FX],
        })
        # Meditative Brownian random-walk aurora harp glints inside aurora_summit_5 B (bars 5-9)!
        track_list.append({
            'name': 'walk_aurora', 'patch': 'ks-harp', 'out': 'chamber_bus',
            'gain': '-12.0dB', 'pan': 0.24, 'auto': ARC_SOLO,
            'at': f"{round(t_su0 + 25.0, 3):g}b", 'seed': 7,
            'gen': {'type': 'walk', 'notes': 'Gb4 Ab4 Bb4 C5 Db5 Eb5 F5 Gb5', 'n': 16, 'len': '1/2'},
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=420', 'lp cutoff=5500']}, LEV_FX],
        })
    if ON['glacier_lsys_audible_21']:
        # L-system Lindenmayer fractal modal-vibes crystalline counter-layer inside frost_pulse_5 (pan +0.32 opposing ca_frost; zero fjord_crest_7 / aurora_summit_5 B touch!)
        track_list.append({
            'name': 'glacier_lsys', 'patch': 'modal-vibes', 'out': 'chamber_bus',
            'gain': '2.0dB', 'pan': 0.32, 'auto': ARC_SOLO,
            'at': f"{round(t_fr0 + 10.0, 3):g}b", 'seed': 11,
            'gen': {'type': 'lsystem', 'axiom': 'A', 'rules': {'A': 'A[+A]B', 'B': '-A+b'}, 'depth': 3, 'notes': 'Eb5 Gb5 Ab5 Bb5 C6 Db6 Eb6 Gb6', 'n': 16, 'len': '1/2'},
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=480', 'lp cutoff=5800']}, LEV_FX],
        })
    if ON['frost_markov_audible_22']:
        # Markov-chain crystalline modal-vibes counter-layer inside glass_head_5 C (pan +0.26 opposing life_glacier; zero fjord_crest_7 / aurora_summit_5 B touch!)
        track_list.append({
            'name': 'frost_markov', 'patch': 'modal-vibes', 'out': 'chamber_bus',
            'gain': '2.0dB', 'pan': 0.26, 'auto': ARC_SOLO,
            'at': f"{round(t_gh0 + 40.0, 3):g}b", 'seed': 13,
            'gen': {'type': 'markov', 'from': 'Gb5 Ab5 Bb5 C6 Db6 Eb6 F6 Gb6 F6 Eb6 Db6 C6 Bb5 Ab5', 'order': 1, 'n': 16, 'len': '1/2'},
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=480', 'lp cutoff=5800']}, LEV_FX],
        })
    if ON['frost_walk_audible_23']:
        # Brownian random-walk crystalline modal-vibes counter-layer inside glass_head_5 C (pan -0.30 opposing frost_markov +0.26; zero frost_pulse_5 / fjord_crest_7 / aurora_summit_5 B touch!)
        track_list.append({
            'name': 'frost_walk', 'patch': 'modal-vibes', 'out': 'chamber_bus',
            'gain': '1.0dB', 'pan': -0.30, 'auto': ARC_SOLO,
            'at': f"{round(t_gh0 + 40.0, 3):g}b", 'seed': 17,
            'gen': {'type': 'walk', 'notes': 'Gb5 Ab5 Bb5 C6 Db6 Eb6 F6 Gb6', 'n': 16, 'len': '1/2'},
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=480', 'lp cutoff=5800']}, LEV_FX],
        })
    if ON['steel_life_audible_24']:
        # Conway Game-of-Life crystalline modal-vibes counter-layer inside loud steel_choir_7 bars 2-3 (pan +0.28; zero frost_pulse_5 / fjord_crest_7 / aurora_summit_5 B touch!)
        track_list.append({
            'name': 'steel_life', 'patch': 'modal-vibes', 'out': 'chamber_bus',
            'gain': '1.0dB', 'pan': 0.28, 'auto': ARC_SOLO,
            'at': f"{round(t_st0 + 14.0, 3):g}b", 'seed': 19,
            'gen': {'type': 'life', 'width': 8, 'height': 4, 'init': 'glider', 'poly': 1, 'notes': 'Gb5 Ab5 Bb5 C6 Db6 Eb6 F6 Gb6', 'n': 16, 'len': '1/2'},
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=480', 'lp cutoff=5800']}, LEV_FX],
        })
    if ON['steel_ca_audible_25']:
        # Rule-90 CA crystalline modal-vibes counter-layer inside loud steel_choir_7 bars 4-5 (pan -0.28 opposing steel_life; zero frost_pulse_5 / fjord_crest_7 / aurora_summit_5 B touch!)
        track_list.append({
            'name': 'steel_ca', 'patch': 'modal-vibes', 'out': 'chamber_bus',
            'gain': '5.5dB', 'pan': -0.28, 'auto': ARC_SOLO,
            'at': f"{round(t_st0 + 28.0, 3):g}b", 'seed': 23,
            'gen': {'type': 'ca', 'rule': 90, 'width': 8, 'init': 'center', 'poly': 1, 'notes': 'Gb5 Ab5 Bb5 C6 Db6 Eb6 F6 Gb6', 'n': 16, 'len': '1/2'},
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=480', 'lp cutoff=5800']}, LEV_FX],
        })
    if ON['fjord_lyle_stereo_6']:
        # Wide stereo-orbiting ECM Jan-Garbarek physical sax (pan -0.44 opposing pedal-steel right!)
        track_list.append({
            'name': 'fjord_glass_sax',
            'patch': {
                'synth': {
                    'layers': [
                        {'type': 'wind', 'exciter': 'sax', 'breath': 0.28, 'bright': 0.54},
                    ],
                    'filters': [{'kind': 'lp', 'cutoff': 3600, 'q': 0.9}],
                    'amp': {'a': '32ms', 'd': '180ms', 's': 0.78, 'r': '220ms'},
                },
            },
            'out': 'lead_bus', 'gain': '-7.2dB', 'pan': -0.44, 'auto': ARC_SOLO,
            'fx': [
                {'type': 'orbit', 'rate': 0.14, 'radius': 1.9, 'doppler': 0.06},
                {'type': 'eq', 'bands': ['hp cutoff=240', 'lp cutoff=6200']},
                LEV_FX,
            ],
            'notes': tracks['fjord_glass_sax'],
        })
        # Crystalline Euclidean icicle glockenspiel in loud fjord_crest_7 bars 8-11 (exact 14 sixteenths = 3.50 b = half of 7/4, Law 76!)
        ice_euc = 'F5(5,12)/4 (Ab5|C6)/4?0.74 (Eb6|F6)/4?0.70 Db5(5,12)/4 (F5|Ab5)/4?0.74 (C6|Db6)/4?0.70'
        track_list.append({
            'name': 'glock_euc',
            'patch': {
                'synth': {
                    'layers': [{'type': 'modal', 'modes': 'glock', 'decay': '0.55s', 'bright': 0.65}],
                    'amp': {'a': '1ms', 'd': '480ms', 's': 0.0, 'r': '180ms'},
                },
            },
            'out': 'chamber_bus', 'gain': '-12.5dB', 'pan': 0.44, 'auto': ARC_SOLO,
            'at': f"{round(t_fj0 + 56.0, 3):g}b", 'seed': 7,
            'score': f"{ice_euc} {ice_euc} {ice_euc} {ice_euc}",
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=700', 'lp cutoff=9000']}, LEV_FX],
        })
    if ON['nordic_rhodes_bell_7']:
        track_list.append({
            'name': 'nordic_fm_rhodes', 'patch': 'rhodes', 'out': 'chamber_bus',
            'gain': '-11.0dB', 'pan': 0.34, 'auto': ARC_SOLO,
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=260', 'lp cutoff=7500']}, LEV_FX],
            'notes': tracks['nordic_fm_rhodes'],
        })
        track_list.append({
            'name': 'fjord_bell',
            'patch': {
                'play': {'strum': '24ms'},
                'synth': {
                    'layers': [{'type': 'modal', 'modes': 'bell', 'strike': 0.45, 'bright': 0.55, 'decay': '1.8s', 'damp': 0.22}],
                    'amp': {'a': '2ms', 'd': '1.8s', 's': 0.0, 'r': '600ms'},
                },
            },
            'out': 'chamber_bus', 'gain': '-12.5dB', 'pan': -0.34, 'auto': ARC_SOLO,
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=520', 'lp cutoff=8800']}, LEV_FX],
            'notes': tracks['fjord_bell'],
        })
    if ON['fjord_vibes_phaser_8']:
        track_list.append({
            'name': 'fjord_vibes',
            'patch': {
                'synth': {
                    'layers': [{'type': 'modal', 'modes': 'vibes', 'strike': 0.36, 'bright': 0.52, 'decay': '1.6s', 'damp': 0.24}],
                    'amp': {'a': '2ms', 'd': '1.4s', 's': 0.0, 'r': '420ms'},
                },
            },
            'out': 'chamber_bus', 'gain': '-11.5dB', 'pan': 0.0, 'auto': ARC_SOLO,
            'fx': [
                {'type': 'phaser', 'rate': 0.26, 'depth': 0.28, 'mix': 0.20},
                {'type': 'pan', 'pan': 0.34, 'width': 1.25},
                {'type': 'eq', 'bands': ['hp cutoff=340', 'lp cutoff=7800']},
                LEV_FX,
            ],
            'notes': tracks['fjord_vibes'],
        })
        track_list.append({
            'name': 'nordic_plate',
            'patch': {
                'synth': {
                    'layers': [
                        {'type': 'modal', 'modes': 'plate', 'strike': 0.40, 'bright': 0.56, 'decay': '1.3s', 'damp': 0.26},
                        {'type': 'pluck', 'bright': 0.62, 'decay': '0.9s'},
                    ],
                    'amp': {'a': '2ms', 'd': '1.1s', 's': 0.0, 'r': '360ms'},
                },
            },
            'out': 'chamber_bus', 'gain': '-13.5dB', 'pan': -0.34, 'auto': ARC_SOLO,
            'fx': [
                {'type': 'eq', 'bands': ['hp cutoff=460', 'lp cutoff=8400']},
                LEV_FX,
            ],
            'notes': tracks['nordic_plate'],
        })
    if ON['nordic_hardanger_9']:
        track_list.append({
            'name': 'nordic_hardanger',
            'patch': {
                'synth': {
                    'layers': [{'type': 'wind', 'exciter': 'reed', 'breath': 0.20, 'bright': 0.44}],
                    'amp': {'a': '24ms', 'd': '180ms', 's': 0.80, 'r': '260ms'},
                },
            },
            'out': 'chamber_bus', 'gain': '-15.5dB', 'pan': -0.32, 'auto': ARC_SOLO,
            'fx': [
                {'type': 'filter', 'kind': 'ladder', 'cutoff': 3200, 'q': 0.25},
                {'type': 'filter', 'kind': 'comb', 'cutoff': 233.08, 'q': 2.0},
                {'type': 'sympathetic', 'notes': 'Bb2,F3,Bb3,D4,F4,A4,C5', 'mix': 0.14},
                {'type': 'phantom', 'cutoff': 90, 'harmonics': '-14dB', 'odd': 0.25},
                {'type': 'eq', 'bands': ['hp cutoff=220', 'lp cutoff=5400']},
                LEV_FX,
            ],
            'notes': tracks['nordic_hardanger'],
        })
    if ON['nordic_kantele_markov_10']:
        track_list.append({
            'name': 'nordic_kantele',
            'patch': {
                'synth': {
                    'layers': [{'type': 'wind', 'exciter': 'jet', 'breath': 0.26, 'bright': 0.48}],
                    'amp': {'a': '24ms', 'd': '180ms', 's': 0.78, 'r': '260ms'},
                },
            },
            'out': 'chamber_bus', 'gain': '-17.5dB', 'pan': 0.30, 'auto': ARC_SOLO,
            'fx': [
                {'type': 'transient', 'attack': 0.22, 'sustain': -0.10},
                {'type': 'gate', 'threshold': '-42dB', 'attack': '4ms', 'release': '160ms'},
                {'type': 'clip', 'ceiling': '-1dB', 'knee': 2.0, 'drive': '1dB'},
                {'type': 'ring', 'freq': 233.08, 'mix': 0.08},
                {'type': 'autolevel', 'target': -20.0, 'speed': 0.35, 'range': 1.2},
                {'type': 'eq', 'bands': ['hp cutoff=340', 'lp cutoff=5600']},
                LEV_FX,
            ],
            'notes': tracks['nordic_kantele'],
        })
        track_list.append({
            'name': 'nordic_markov',
            'patch': 'modal-vibes',
            'out': 'chamber_bus', 'gain': '-16.5dB', 'pan': -0.34, 'auto': ARC_SOLO,
            'at': f"{round(t_fj0 + 56.0, 3):g}b", 'seed': 5,
            'gen': {
                'type': 'markov',
                'from': 'Bb4 C5 D5 E5 F5 G5 A5 G5 F5 E5 D5 C5',
                'order': 1, 'n': 28, 'len': '1b',
            },
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=480', 'lp cutoff=6200']}, LEV_FX],
        })
    if ON['nordic_aurora_ott_11']:
        track_list.append({
            'name': 'nordic_aurora',
            'patch': {
                'synth': {
                    'layers': [
                        {'type': 'wavetable', 'table': 'vowel', 'position': 0.42},
                    ],
                    'amp': {'a': '40ms', 'd': '260ms', 's': 0.78, 'r': '420ms'},
                },
            },
            'out': 'chamber_bus', 'gain': ('0.0dB' if ON['nordic_aurora_audible_17'] else '-31.0dB'), 'pan': 0.34, 'auto': ARC_SOLO,
            'fx': [
                {'type': 'ott', 'depth': 0.14},
                {'type': 'wah', 'low': 380, 'high': 2400, 'env': 0.60, 'q': 3.5, 'mix': 0.22},
                {'type': 'crush', 'bits': 12, 'rate': 22000, 'mix': 0.10},
                {'type': 'radio', 'tune': 0.08, 'low': 380, 'high': 3600},
                {'type': 'lpc', 'order': 10, 'rate': 10000, 'bits': 8, 'noise': 0.06, 'pitch': 'auto', 'mix': 0.18},
                {'type': 'pitch', 'semitones': 12, 'mix': 0.20},
                *([{'type': 'gate', 'threshold': '-32dB', 'attack': '4ms', 'release': '160ms'}] if ON['nordic_aurora_audible_17'] else []),
                {'type': 'eq', 'bands': ['hp cutoff=360', 'lp cutoff=5600']},
            ],
            'notes': tracks['nordic_aurora'],
        })
    if ON['nordic_glass_guitar_12']:
        track_list.append({
            'name': 'nordic_guitar',
            'patch': 'starcaster-clean',
            'out': 'chamber_bus', 'gain': ('0.0dB' if ON['nordic_guitar_audible_16'] else ('-22.0dB' if ON['nordic_glass_audible_14'] else '-29.0dB')), 'pan': -0.34, 'auto': ARC_SOLO,
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=340', 'lp cutoff=5200']}],
            'notes': tracks['nordic_guitar'],
        })
        track_list.append({
            'name': 'nordic_glass_drone',
            'patch': {
                'synth': {
                    'layers': [
                        {'type': 'gendyn', 'gendyn': {'points': 12, 'dist': 'cauchy', 'amp': 0.04, 'time': 0.03, 'spread': 0.14}},
                        {'type': 'bytebeat', 'bytebeat': {'formula': 't*(4+((t>>11)&3)+(((t>>11)&3)==3))', 'clock': 16744}, 'level': '-12dB'},
                    ],
                    'amp': {'a': '40ms', 'd': '300ms', 's': 0.72, 'r': '400ms'},
                },
            },
            'out': 'chamber_bus', 'gain': ('-24.0dB' if ON['nordic_glass_audible_14'] else '-34.0dB'), 'pan': 0.0, 'auto': ARC_SOLO,
            'fx': [
                {'type': 'pvoc', 'mode': 'blur', 'amount': 0.25, 'mix': 0.14},
                {'type': 'drive', 'shape': 'fold', 'drive': (1.2 if ON['nordic_glass_audible_14'] else 2.0), 'mix': (0.10 if ON['nordic_glass_audible_14'] else 0.25)},
                {'type': 'vocoder', 'notes': 'Gb3,Db4,Ab4,Bb4', 'bands': 16, 'noise': 0.01, 'release': '80ms', 'mix': (0.45 if ON['nordic_glass_audible_14'] else 0.08)},
                {'type': 'eq', 'bands': (['hp cutoff=260', 'lp cutoff=2600'] if ON['nordic_glass_audible_14'] else ['hp cutoff=360', 'lp cutoff=3200'])},
                {'type': 'gain', 'gain': ('-30dB' if ON['nordic_glass_audible_14'] else '-44dB')},
            ],
            'notes': tracks['nordic_glass_drone'],
        })
    if ON['nordic_sync_just_13']:
        track_list.append({
            'name': 'nordic_sync_just',
            'patch': {
                'synth': {
                    'layers': [
                        {'name': 'mst', 'type': 'osc', 'wave': 'saw', 'level': '-18dB'},
                        {'type': 'osc', 'wave': 'saw', 'sync': 'mst', 'semi': {'value': 7, 'mod': [{'src': 'env.filt', 'amount': 12}]}},
                    ],
                    'filters': [{'kind': 'lp', 'cutoff': 2400, 'q': 1.2}],
                    'amp': {'a': '24ms', 'd': '200ms', 's': 0.72, 'r': '300ms'},
                    'env': {'filt': {'a': '20ms', 'd': '300ms', 's': 0.25, 'r': '200ms'}},
                },
            },
            'tuning': [{'edo': 12}, {'at': '2b', 'steps': ['16/15','9/8','6/5','5/4','4/3','45/32','3/2','8/5','5/3','9/5','15/8','2/1'], 'root': 'Gb4', 'ramp': '1b'}],
            'out': 'chamber_bus', 'gain': ('-11.0dB' if ON['nordic_sync_audible_15'] else ('-32.0dB' if ON['nordic_glass_audible_14'] else '-42.0dB')), 'pan': 0.0, 'auto': ARC_SOLO,
            'fx': [
                {'type': 'pump', 'on': 'brush.k', 'depth': '-2.0dB', 'release': '200ms', 'curve': 0.6},
                {'type': 'drive', 'shape': 'clip', 'drive': 1.4, 'mix': 0.14},
                {'type': 'drive', 'shape': 'crush', 'drive': 1.4, 'mix': 0.14},
                {'type': 'ir', 'file': 'jester/kitten-slayer', 'length': '100ms'},
                {'type': 'eq', 'bands': ['hp cutoff=380', 'lp cutoff=3200']},
                {'type': 'gain', 'gain': ('-6dB' if ON['nordic_sync_audible_15'] else ('-28dB' if ON['nordic_glass_audible_14'] else '-32dB'))},
            ],
            'notes': tracks['nordic_sync_just'],
        })

    song = {
        'tempo': ([
            {'at': '0b', 'bpm': BPM},
            {'at': f'{t_c40:.1f}b', 'bpm': BPM},
            {'at': f'{t_c41:.1f}b', 'bpm': 103, 'ramp': True},
        ] if ON['aurora_shepard_rubato_4'] else BPM),
        'meter': '5/4',
        'event_stable': True,
        'about': about_str,
        'tail': '5s',
        'true_peak': True,
        'loudness': -11.5,
        'ceiling': '-1dB',
        'buses': {
            'perc_bus': {
                'gain': '0dB',
                'fx': [
                    {'type': 'eq', 'bands': [
                        'hp cutoff=24',
                        'lowshelf cutoff=82 gain=2.2dB',
                        'peak cutoff=290 q=1.0 gain=-2.6dB',
                        'peak cutoff=720 q=0.9 gain=-2.8dB',
                        'notch cutoff=3100 q=3.5',
                        'highshelf cutoff=7500 gain=1.2dB',
                        *(['peak cutoff=114 q=2.8 gain=1.1dB', 'peak cutoff=65 q=2.4 gain=0.5dB', 'peak cutoff=250 q=2.2 gain=0.6dB', 'peak cutoff=540 q=1.8 gain=-0.6dB', 'peak cutoff=2400 q=2.0 gain=0.5dB'] if ON['northern_flat6_coh50_8'] else []),
                    'lp cutoff=16800 q=0.7',
                    ]},
                    {'type': 'glue', 'threshold': '-21dB', 'ratio': 2.2, 'attack': '16ms', 'release': '115ms', 'knee': 5.0, 'makeup': 1, 'sidechain': 90},
                ],
            },
            'low_bus': {
                'gain': '0dB',
                'fx': [
                    {'type': 'eq', 'bands': low_bands},
                    {'type': 'compressor', 'threshold': '-20dB', 'ratio': 2.8, 'attack': '10ms', 'release': '115ms', 'makeup': '1.5dB'},
                ],
            },
            'chamber_bus': {
                'gain': '0dB',
                'fx': [
                    {'type': 'eq', 'bands': [
                        'hp cutoff=95',
                        'peak cutoff=280 q=0.9 gain=-2.2dB',
                        'peak cutoff=740 q=0.85 gain=-2.6dB',
                        'peak cutoff=2800 q=1.0 gain=-1.8dB',
                        'lp cutoff=14500 q=0.7',
                    ]},
                    {'type': 'reverb', 'kind': 'hall', 'decay': '2.4s', 'mix': 0.22, 'predelay': '22ms'},
                ],
            },
            'lead_bus': {
                'gain': '0dB',
                'fx': [
                    {'type': 'eq', 'bands': [
                        'hp cutoff=140',
                        'peak cutoff=420 q=0.9 gain=-2.0dB',
                        'peak cutoff=1350 q=1.0 gain=-2.4dB',
                        'peak cutoff=3400 q=1.0 gain=-2.0dB',
                        'lp cutoff=13000 q=0.7',
                    ]},
                    {'type': 'reverb', 'kind': 'hall', 'decay': '2.8s', 'mix': 0.25, 'predelay': '26ms'},
                ],
            },
        },
        'master': {
            'fx': [
                {'type': 'eq', 'bands': [
                    'hp cutoff=16',
                    'lowshelf cutoff=44 gain=6.8dB',
                    'peak cutoff=38 q=1.5 gain=4.4dB',
                    'peak cutoff=65 q=1.8 gain=-4.4dB', *(['peak cutoff=71 q=4.0 gain=2.2dB', 'peak cutoff=96 q=5.2 gain=-1.8dB', 'peak cutoff=213 q=2.8 gain=1.4dB', 'peak cutoff=1026 q=3.8 gain=1.1dB', 'peak cutoff=1220 q=5.0 gain=-0.9dB', 'peak cutoff=3078 q=2.5 gain=1.0dB', 'peak cutoff=12643 q=3.2 gain=1.0dB'] if ON['northern_flat8_coh52_7'] else (['peak cutoff=71 q=3.4 gain=0.7dB'] if ON['northern_glass_flat8_6'] else [])),
                    *([('peak cutoff=97 q=2.8 gain=-1.2dB' if ON['northern_glass_flat8_6'] else 'peak cutoff=97 q=2.8 gain=-1.0dB'), (('peak cutoff=114 q=2.6 gain=4.5dB' if ON['northern_flat8_coh52_7'] else 'peak cutoff=114 q=2.2 gain=2.6dB') if ON['horizon_coda_lift_5'] else ('peak cutoff=114 q=2.6 gain=3.7dB' if ON['northern_flat8_coh52_7'] else 'peak cutoff=114 q=2.4 gain=1.8dB'))] if ON['nordic_poly_cohesion_4'] else []),
                    'peak cutoff=185 q=0.85 gain=6.2dB' if ON['horizon_coda_lift_5'] else 'peak cutoff=185 q=0.85 gain=6.8dB', *(['peak cutoff=213 q=1.8 gain=0.8dB'] if ON['northern_glass_flat8_6'] else []),
                    *(['peak cutoff=250 q=2.0 gain=-2.2dB', 'peak cutoff=350 q=1.5 gain=-1.8dB'] if ON['nordic_poly_cohesion_4'] else (['peak cutoff=250 q=2.2 gain=-1.2dB'] if ON['fjord_anchor_poly_3'] else [])),
                    'peak cutoff=342 q=1.4 gain=-2.8dB' if ON['fjord_anchor_poly_3'] else 'peak cutoff=342 q=1.4 gain=-2.4dB',
                    'peak cutoff=540 q=0.9 gain=-1.5dB' if ON['nordic_poly_cohesion_4'] else 'peak cutoff=540 q=0.9 gain=-2.4dB',
                    *(['peak cutoff=400 q=2.4 gain=-1.2dB'] if ON['horizon_coda_lift_5'] else []),
                    ('peak cutoff=877 q=3.2 gain=-4.5dB' if ON['horizon_coda_lift_5'] else ('peak cutoff=880 q=1.3 gain=-3.8dB' if ON['nordic_poly_cohesion_4'] else 'peak cutoff=880 q=1.3 gain=-3.0dB')),
                    'peak cutoff=1280 q=1.0 gain=-1.4dB',
                    'peak cutoff=3080 q=1.3 gain=1.8dB' if ON['horizon_coda_lift_5'] else 'peak cutoff=3080 q=1.3 gain=2.5dB',
                    *(['peak cutoff=4200 q=1.8 gain=-1.4dB'] if ON['nordic_poly_cohesion_4'] else []),
                    ('highshelf cutoff=7500 gain=1.4dB' if ON['fjord_anchor_poly_3'] else 'highshelf cutoff=7500 gain=1.0dB'),
                    *([('highshelf cutoff=11500 gain=1.4dB' if ON['northern_glass_flat8_6'] else 'highshelf cutoff=11500 gain=0.8dB')] if ON['nordic_poly_cohesion_4'] else []),
                    *(['peak cutoff=44 q=6.0 gain=-1.5dB', 'peak cutoff=61 q=4.5 gain=-1.1dB', 'peak cutoff=71 q=4.8 gain=1.4dB', 'peak cutoff=88 q=3.4 gain=-1.3dB', 'peak cutoff=114 q=4.2 gain=1.6dB', 'peak cutoff=320 q=2.5 gain=0.7dB', 'peak cutoff=400 q=3.5 gain=-0.8dB', 'peak cutoff=641 q=3.5 gain=0.9dB', 'peak cutoff=780 q=3.2 gain=-0.8dB', 'peak cutoff=1026 q=3.8 gain=0.8dB', 'peak cutoff=1200 q=4.0 gain=-0.8dB', 'peak cutoff=2631 q=3.5 gain=-0.8dB', 'peak cutoff=3078 q=3.2 gain=0.8dB', 'peak cutoff=11700 q=2.5 gain=0.8dB', 'peak cutoff=14792 q=3.5 gain=-0.8dB'] if ON['northern_flat7_coh45_9'] else []), *(['lowshelf cutoff=38 gain=0.8dB', 'peak cutoff=44 q=5.2 gain=-0.8dB', 'peak cutoff=61 q=4.8 gain=-1.7dB', 'peak cutoff=71 q=4.8 gain=2.1dB', 'peak cutoff=88 q=3.6 gain=-1.7dB', 'peak cutoff=114 q=4.8 gain=1.6dB', 'peak cutoff=133 q=4.5 gain=-0.8dB', 'peak cutoff=213 q=3.5 gain=0.6dB', 'peak cutoff=560 q=2.5 gain=0.7dB', 'peak cutoff=1922 q=3.5 gain=0.7dB', 'peak cutoff=2631 q=3.8 gain=-0.7dB', 'peak cutoff=4930 q=3.5 gain=0.7dB', 'peak cutoff=8500 q=2.5 gain=-0.6dB', 'peak cutoff=14792 q=3.5 gain=-0.9dB'] if ON['northern_flat5_coh35_10'] else []), *(['lowshelf cutoff=38 gain=0.6dB', 'peak cutoff=61 q=4.8 gain=-1.3dB', 'peak cutoff=71 q=4.8 gain=1.9dB', 'peak cutoff=83 q=4.8 gain=-1.0dB', 'peak cutoff=114 q=4.8 gain=1.0dB', 'peak cutoff=133 q=4.5 gain=-0.6dB'] if ON['northern_71_coh28_11'] else []), *(['peak cutoff=44 q=4.8 gain=0.9dB', 'peak cutoff=61 q=4.8 gain=-1.0dB', 'peak cutoff=83 q=4.8 gain=-0.5dB', 'peak cutoff=133 q=4.5 gain=-0.8dB', 'peak cutoff=156 q=4.5 gain=1.3dB', 'peak cutoff=182 q=4.0 gain=-0.9dB', 'peak cutoff=250 q=4.2 gain=-0.5dB', 'peak cutoff=315 q=3.0 gain=0.5dB', 'peak cutoff=400 q=4.5 gain=-0.5dB', 'peak cutoff=641 q=4.5 gain=0.5dB', 'peak cutoff=749 q=4.2 gain=-0.8dB', 'peak cutoff=1200 q=4.5 gain=-0.5dB', 'peak cutoff=1404 q=4.2 gain=0.5dB', 'peak cutoff=2249 q=4.5 gain=0.5dB', 'peak cutoff=2631 q=4.5 gain=-0.7dB', 'peak cutoff=3078 q=4.5 gain=1.3dB', 'peak cutoff=3601 q=4.5 gain=-0.9dB', 'peak cutoff=7895 q=3.5 gain=0.4dB'] if ON['northern_coh22_12'] else []), *(['peak cutoff=749 q=4.5 gain=-0.3dB', 'peak cutoff=1643 q=4.5 gain=-0.4dB', 'peak cutoff=1922 q=4.5 gain=-0.6dB', 'peak cutoff=2631 q=4.5 gain=-0.4dB'] if ON['northern_coh18_13'] else []), *(['peak cutoff=547 q=4.5 gain=-0.3dB', 'peak cutoff=877 q=4.5 gain=0.3dB'] if ON['northern_coh19_14'] else []), *(['peak cutoff=641 q=4.5 gain=0.3dB', 'peak cutoff=3601 q=4.2 gain=-0.3dB'] if ON['northern_coh18_15'] else []), *(['peak cutoff=250 q=4.5 gain=-0.4dB', 'peak cutoff=547 q=4.5 gain=-0.3dB', 'peak cutoff=749 q=4.5 gain=-0.3dB', 'peak cutoff=3078 q=4.2 gain=0.3dB', 'peak cutoff=4213 q=4.0 gain=0.3dB'] if ON['northern_coh16_16'] else []), *(['peak cutoff=292 q=4.5 gain=0.3dB', 'peak cutoff=1643 q=4.2 gain=-0.3dB', 'peak cutoff=2631 q=4.2 gain=-0.5dB', 'peak cutoff=3078 q=4.2 gain=-0.4dB', 'peak cutoff=3601 q=4.2 gain=-0.3dB', 'peak cutoff=14792 q=3.5 gain=-0.3dB'] if ON['northern_coh15_17'] else []), *(['peak cutoff=250 q=4.5 gain=-0.4dB'] if ON['northern_coh14_18'] else []), *(['peak cutoff=14792 q=3.5 gain=-0.25dB'] if ON['northern_coh13_19'] else []), *(['peak cutoff=468 q=4.5 gain=-0.2dB', 'peak cutoff=12643 q=3.5 gain=0.2dB'] if ON['northern_coh12_20'] else []), *(['peak cutoff=400 q=4.5 gain=0.25dB', 'peak cutoff=468 q=4.5 gain=0.2dB', 'peak cutoff=641 q=4.5 gain=0.3dB', 'peak cutoff=877 q=4.5 gain=0.2dB'] if ON['northern_coh11_21'] else []), *(['peak cutoff=3601 q=4.2 gain=0.25dB', 'peak cutoff=4213 q=4.0 gain=0.15dB'] if ON['northern_coh10_22'] else []), *(['peak cutoff=342 q=4.5 gain=0.15dB', 'peak cutoff=641 q=4.5 gain=0.15dB', 'peak cutoff=4930 q=4.0 gain=-0.15dB'] if ON['northern_coh09_23'] else []), *(['peak cutoff=547 q=4.5 gain=-0.15dB', 'peak cutoff=2631 q=4.2 gain=0.12dB', 'peak cutoff=10806 q=3.5 gain=-0.12dB'] if ON['northern_coh08_24'] else []), *(['peak cutoff=641 q=4.5 gain=0.12dB', 'peak cutoff=4213 q=4.0 gain=-0.1dB', 'peak cutoff=14792 q=3.5 gain=-0.1dB'] if ON['northern_coh07_25'] else []),
                    'lp cutoff=16800 q=0.7',
                ]},
            ],
        },
        'tracks': track_list,
    }
    if ON['aurora_systems_crown_5']:
        song['vars'] = {
            'aurora_lorenz': {
                'every': '1bar', 'smooth': '180ms',
                'system': {'type': 'lorenz', 'axis': 'x', 'n': 64, 'range': [0.2, 0.9], 'skip': 20},
            },
            'frost_henon': {
                'every': '1bar', 'smooth': '140ms',
                'system': {'type': 'henon', 'axis': 'x', 'n': 64, 'range': [0.15, 0.85], 'skip': 20},
            },
        }
    if ON['nordic_aurora_ott_11']:
        song.setdefault('vars', {})['nordic_logistic'] = {
            'every': '1bar', 'smooth': '140ms',
            'system': {'type': 'logistic', 'r': 3.72, 'x0': 0.44, 'n': 64, 'range': [0.2, 0.85]},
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
    ap = argparse.ArgumentParser(description="Generate chirpers13-t7 'Northern Glass'.")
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
