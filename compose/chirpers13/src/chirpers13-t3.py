#!/usr/bin/env python3
"""chirpers13-t3 "Silk and Tabla" (chirper-zero) — Album: Warm Angle (chirpers13, Track 3).

Style: Indo-jazz / Shakti-meets-Bitches-Brew modal fusion (John McLaughlin / Zakir Hussain / Miles Davis / Trilok Gurtu spirit).
Key: D Lydian (Raag Yaman, blooming out of t2's Dmaj9#11) -> F# Phrygian-Maj (Bhairav) -> B Dorian / G-Eb Lydian ->
     dark flat-key Ab-F-Db sanctuary -> E Dorian Bitches-Brew -> 15/8 Shakti konnakol -> C# Dorian Jugalbandi ->
     D-F#-Bb-E summit -> Emaj9#11 coda (handing off directly into Track 4 "Saffron Rain"'s E Lydian opener).
Tempo: 126 bpm, event_stable: true, true_peak: true, loudness: -11.5, ceiling: -1dB.
Meters: 7/4 (Rupak Taal 3+2+2) <-> 5/4 (Jhaptal 2+3) <-> 6/4 sanctuary <-> 4/4 electric Miles <-> 15/8 (4+4+4+3) <-> 7/4+4/4 coda.

v1 (3 Dec 2026): initial composition of "Silk and Tabla" (94 bars / 540 beats / 263.6 s).
v2 (3 Dec 2026, running hot — 3 modular switches, all-off byte-identical to v1):
  1. tihai_15_2: brand-new 8-bar 15/8 (4+4+4+3 = 7.5 b, 60 b / 28.6 s) Shakti acoustic konnakol & tabla-tihai
     interlude (tihai_15) between bitches_brew_4 & jugalbandi_5 — zero rhodes/harmonium/brush-swish (pure dry
     tabla + orbiting kora + fretless + dizi/erhu sprint + dramatic bar-7 triple-tihai unison stop!).
  2. miles_brew_rewrite_2: rewrites bitches_brew_4 with Harmon-muted trumpet (trumpet-mute through E3-tuned
     ring modulation, adding `ring` FX to Warm Angle coverage!) trading smoky phrases against starcaster + rhodes,
     plus a drumless bars 4-5 waterphone + fretless + ring-mod trumpet space suspension.
  3. neighbour_echo_poly_2: bridges BOTH neighbours by quoting t2 M2a ("The Detour") on shakuhachi (sanctuary_6
     bars 0-3) & t4 M4a ("Saffron Rain") on dizi+erhu (sanctuary_6 bars 4-7), lifts low-bus 38 Hz warmth into
     +-2.5 dB, and sharpens 7/4 Rupak accents (0, 3, 5) to push BOTH seeds polymeter >= 90.
"""
import argparse, json, os

ROOT = "/home/harry/.config/chirp"
OUT = os.path.join(ROOT, "songs", "chirpers13-t3.yaml")
BPM = 126

SWITCHES = {
    'tihai_15_2':           "brand-new 8-bar 15/8 Shakti konnakol/kora/tabla-tihai interlude + bar-7 triple-tihai stop",
    'miles_brew_rewrite_2': "Bitches-Brew ring-mod muted trumpet (adds `ring` FX) + drumless bars 4-5 space suspension",
    'neighbour_echo_poly_2':"sanctuary_6 quotes of t2 M2a & t4 M4a + 38 Hz low-bus warmth + 7/4 Rupak polymeter punch",
    'tanpura_comb_3':       "resonant D4 tanpura-comb shimmer (`comb` filter) in alap/sanctuary/coda + t5 M5a counter in yaman_summit_7",
    'sawal_jawab_duel_3':   "jugalbandi_5 rewrite: 4-bar naked tabla+kora+erhu duel -> unified 8-bar Shakti sawal-jawab + tihai_15 swell",
    'phantom_sub_poly_3':   "psychoacoustic `phantom` sub-harmonics + 38/97 Hz low-bus polish + Law 69 jugalbandi_5 polymeter",
    'bhairav_reharm_m7a_4': "2-bar Raag Bhairav reharm in shakti_head_7 B (bars 4-7) + t7 M7a quote in sanctuary_6 bars 8-9",
    'himalayan_pvoc_vocoder_4': "adds 3 untouched FX: phase-vocoder `pvoc` blur mist + D-Lydian `vocoder` tanpura + `autolevel` winds_bus",
    'rupak_poly_lock_4':    "crisp 7/4 Rupak & 5/4 Jhaptal polymeter punch (s0 >= 94) + subtle cohesion polish",
    'shehnai_bansuri_duel_5':"adds untouched `reed` (Shehnai + `shape:tanh`) & `jet` (bamboo Bansuri) Indo-jazz call-and-response across alap/head/jhaptal/jugalbandi/summit/coda",
    'sargam_thali_vars_5':  "adds untouched `table` (vowel Sargam pad modulated by song-level `vars: silk_breath`) + struck bronze `plate` temple thali downbeats",
    'rupak_poly96_cohesion_5':"Law 69 Jhaptal 5/4 & Rupak 7/4 accent sharpening (s0 poly >= 96 alongside s11 100.0) + cohesion <= 0.62 dB polish",
    'yaman_jor_9_bridge_6':   "brand-new 8-bar 9/8 (4.5 b: 3+3+3 hemiola) Raag Yaman Jor acoustic bridge (kora + piano + finger-tabla + bansuri/shehnai twin) between sanctuary_6 & bitches_brew_4",
    'jhaptal_euclid_kora_6':  "generative stereo-opposite Euclidean kora (`kora_euclid`: euclid + choices + chance) across Rupak & Jhaptal + matched shehnai counter-theme in yaman_summit_7",
    'rupak_poly100_coda_6':   "sharpens 7/4 Rupak & 5/4 Jhaptal tabla/kick accent contrast -> s0 polymeter >= 96 (aim 100/100) + gentle +1.2 dB coda_4 lift & cohesion <= 0.62 dB",
    'yaman_tihai_summit_7':   "15/16-subdivided acoustic Shakti triple-tihai crescendo in yaman_summit_7 bars 5-6 (kora + piano + dizi + shehnai_reed) + Yaman #4 bar-9 summit resolution answering t4 v13 / t2 v13 / t6 v12",
    'silk_sax_lorenz_7':      "lyrical Indo-fusion physical tenor sax (silk_sax: wind exciter:sax, Lorenz var system silk_lorenz) + Karplus-Strong sitar shimmer (silk_sitar: ks) matched 4-bar twin across shakti_head_7 A' & yaman_summit_7 A (answering t4 v13)",
    'silk_97_coh56_7':        "surgical 6-band master cohesion EQ (95/118/292/877/3600 Hz + 11 kHz) slashing v6's 97 Hz +2.1 dB peak deviation & 0.72 dB cohesion straight under +-1.6 dB & <= 0.55 dB while locking 100/100 polymeter & barvariety",
    'yaman_jor_turn_8':       "contrasting 9/8 (3+3+3) harmonic turn in yaman_jor_9 bars 4-7 (Bbmaj9#11 -> C13#11 -> Gmaj9#11 -> A13sus) + silk_sax/bansuri_jet dialogue in yaman_jor_9 & tihai_15 (answering t2 v15 & t4 v15)",
    'silk_vibes_orbit_8':     "crystalline Indo-Jobim modal vibes (silk_vibes: vibes/kind:lp/kind:allpass) & shimmering temple modal bell (silk_bell: bell/cloud) Law-75 matched 4-bar twin across loud shakti_head_7 A' & yaman_summit_7 A -> t3 61 features",
    'silk_flat8_coh50_8':     "targeted tihai_15 (3:04) & yaman_summit_7 (4:00) dynamic contrast + surgical 38/114/156 Hz master cohesion polish -> flatness <= 9%/9%, live cohesion <= 0.52 dB & 38/38 inside [-1.4, +1.4] dB",
    'bhairav_cadenza_9':      "6/4 Raag Bhairav solo kora + bansuri_jet chamber cadenza in sanctuary_6 bars 2-5 + explosive yaman_summit_7 bars 7-9 silk_sax/bansuri unison climax answering t6 v16 & t2 v17",
    'silk_glock_phaser_9':    "Indo-temple glockenspiel (silk_glock: glock + ladder + phaser + pan + D-Lydian sympathetic resonance) Law-75 matched 4-bar twin across loud shakti_head_7 A' & yaman_summit_7 A -> t3 66 features",
    'silk_flat7_coh46_9':     "targeted tihai_15 (3:04) & yaman_summit_7 (4:00) step dynamic contrast + 44/114/342/720/2400 Hz master cohesion polish -> flatness <= 8%/8%, cohesion <= 0.48 dB & 38/38 inside [-1.3, +1.3] dB",
    'jugal5_konnakol_10':     "5/4 (2+3) Shakti konnakol/bansuri_jet/kora/silk_sax call-and-response variation in jugalbandi_5 bars 4-7 answering t2 v18, t4 v18, & t6 v17",
    'silk_sarangi_markov_10': "bowed sarangi + temple gong (silk_sarangi: bowed + gong + transient + gate + clip) Law-75/80 twin + 28-beat Raag Yaman Markov shimmer (gen:markov) -> t3 72 features",
    'silk_flat5_coh38_10':    "crisp Law-80 step contrast on ARC_BAND + ARC_SOLO across 0:48/3:04/4:00 slashing flatness <= 6%/6% + 38 Hz master polish -> 38/38 in [-1.2, +1.2] dB & cohesion <= 0.39 dB",
    'yaman9_sitar_duet_11':   "sparkling 9/8 (3+3+3) acoustic sitar-guitar (starcaster + kora + silk_sarangi) counter-melody across yaman_jor_9 bars 0-7 answering t2 v19 groove_t3v10_konnakol_counter_19 & t4 v19 bossa_climax5_t3v10_konnakol_twin_19",
    'silk_sitar_ott_11':      "Indo-fusion rudra-veena shimmer (silk_rudra: ott + wah + crush + radio + lpc + octave pitch + unheld freeze, zero async LFO) Law-75/80 twin + subtle 28-beat Rule-90 CA shimmer (gen:ca) -> t3 80 features",
    'silk_flat3_coh28_11':    "deepens yaman_summit_7 Law-80 step contrast (4:00 & 4:16 -> flatness <= 6%/6%!) + surgical master cohesion re-alignment -> ALL 38/38 strictly inside [-1.0, +1.0] dB & live cohesion <= 0.31 dB",
    'shakti7_bansuri_duel_12':"vibrant 7/4 (3+2+2) Shakti/Yaman bamboo-flute (bansuri_jet) + rudra-veena + shehnai call-and-response in shakti_head_7 bars 0-3 & yaman_summit_7 bars 7-8 answering t2 v20, t4 v20, & t6 v20",
    'silk_shakti_vars_12':    "stochastic Indo-fusion drone shimmer (silk_shakti_drone: gendyn + shepard + bytebeat, zero async LFO) Law-75/80 twin + subtle Raag Yaman lsystem/life/walk trio + Logistic/Henon vars -> t3 88 features",
    'silk_coh25_flat5_12':    "surgical cohesion master lock (38/45/156/4213 Hz) -> ALL 38/38 strictly inside [-0.9, +0.9] dB & live cohesion <= 0.28 dB + bar-3 yaman_summit_7 lift",
    'shakti7_sitar_twin_13':  "vibrant 7/4 (3+2+2) Shakti/Yaman bansuri_jet + starcaster sitar-guitar + silk_rudra Law-75/80 matched 4-bar twin across loud shakti_head_7 A' & yaman_summit_7 A answering t4 v21 & t6 v21 -> barvariety 100/100",
    'silk_sync_just_13':      "Indo-fusion 5-limit Just-Intonation hard-sync drone (silk_sync_just: tuning/edo/steps/ramp + sync + fold/clip/crush + brush.k pump, zero async LFO) + vosim-bell shimmer (vosim + swing_drift) Law-75/80 twin -> t3 99+ features",
    'silk_coh20_flat6_13':    "12-band 7-track album-mean targeted cohesion EQ -> live cohesion <= 0.22 dB across 7 tracks & ALL 38/38 strictly inside [-0.9, +0.9] dB",
    'shakti7_meridian_duel_14':"fiery front-and-center 7/4 (3+2+2) Shakti/Yaman shehnai_reed + dizi + erhu + kora Law-75/80 twin across shakti_head_7 A' & yaman_summit_7 A answering t4 v23, t8 v22, & t2 v23",
    'silk_sync_audible_14':   "answers eco features.md note: lifts silk_sync_just +10 dB (-24/-24 dB warm Just-Intonation tanpura-synth) + silk_vosim/shakti_drone/gen trio +10..12 dB into null-test verified audible balance",
    'silk_coh18_flat6_14':    "11-band 7-track album-mean targeted cohesion EQ (zero aggressive 1200 Hz lift per Law 87) -> <= 0.20 dB live cohesion & ALL 12/12 100/100",
    'shakti7_saffron_detour_15':"fiery front-and-center 7/4 (3+2+2) Shakti/Yaman bansuri_jet + silk_sitar + silk_sax + kora Law-75/80 twin STRICTLY across LOUD shakti_head_7 A' & yaman_summit_7 A (zero jhaptal_5 per Law 90) answering t4 v24 & t2 v24",
    'silk_sarangi_audible_15':"lifts freeze-free bowed sarangi + temple gong silk_sarangi (+17.0 dB -> 0.0 dB, zero freeze tail per Law 90) with 7/4 Raag Yaman counterpoint into null-test verified audible balance",
    'silk_coh15_15':          "pure 4-band mid-high 7-track album-mean targeted cohesion EQ (250/+0.3, 342/+0.3, 1643/+0.3, 14792/-0.3 — zero low-band or 1200 Hz lift per Law 87!) -> <= 0.16/0.16 dB live cohesion",
    'shakti7_silver_saffron_16': "fiery front-and-center 7/4 (3+2+2) Raag Yaman/Shakti shehnai_reed + dizi + starcaster + kora Law-75/80 twin STRICTLY across LOUD shakti_head_7 A' & yaman_summit_7 A (zero jhaptal_5 per Law 90) answering t6 v25, t4 v25, & t8 v25",
    'silk_glock_audible_16':  "lifts freeze-free modal glockenspiel + ladder + phaser + Raag Yaman sympathetic strings silk_glock (+17.0 dB -> +4.0 dB, zero freeze tail per Law 90) with 7/4 counterpoint into null-test verified audible balance",
    'silk_coh13_16':          "pure 5-band mid-high 7-track album-mean targeted cohesion EQ (400/-0.3, 641/+0.3, 877/+0.3, 1404/-0.2, 3601/+0.3 — zero low-band or 1200 Hz touch per Law 87!) -> <= 0.14/0.15 dB live cohesion",
    'shakti7_baiao_break_17': "airy fiery 7/4 (3+2+2) Raag Yaman/Shakti bansuri_jet + dizi + kora Law-75/80 twin STRICTLY across LOUD shakti_head_7 A' & yaman_summit_7 A (zero jhaptal_5 per Law 90) answering t4 v26 & t6 v26",
    'silk_bell_audible_17':   "lifts 100% jhaptal_5-free & freeze-free sparse bronze modal temple bell silk_bell (+16.0 dB -> +3.0 dB, zero 4-note chord wash per Law 94) + crisp 7/4 Raag Yaman strikes into null-test verified audible balance",
    'silk_coh12_17':          "pure 4-band mid-high 7-track album-mean targeted cohesion EQ (547/-0.2, 749/-0.3, 3601/-0.2, 5767/+0.2 — zero 38-213 Hz or 1200 Hz touch per Law 87!) -> <= 0.15/0.14 dB live cohesion",
    'shakti7_amber_meridian_18': "airy fiery 7/4 (3+2+2) Raag Yaman/Shakti shehnai_reed + starcaster + kora Law-75/80 twin + syncopated tabla flourishes strictly in loud shakti_head_7 A' & yaman_summit_7 A (zero jhaptal_5 per Law 90) answering t2 v28 & t8 v27",
    'silk_vosim_audible_18':     "lifts 100% jhaptal_5-free, freeze-free, & radio/lpc-free VOSIM vocal-bell silk_vosim (+22.0 dB -> 0.0 dB, +30 dB over base) + crisp 7/4 Raag Yaman strikes into null-test verified audible balance",
    'silk_coh11_18':             "pure 2-band mid-high 7-track album-mean targeted cohesion EQ (7895/+0.25, 10806/+0.2 — zero 38-213 Hz or 1200 Hz touch per Law 87!) -> <= 0.15/0.15 dB live cohesion",
    'shakti7_cosmic_meridian_19':"airy fiery 7/4 (3+2+2) Raag Yaman/Shakti bansuri_jet + dizi + piano Law-75/80 twin + syncopated tabla flourishes strictly in loud shakti_head_7 A' & yaman_summit_7 A (zero jhaptal_5 per Law 90) answering t8 v28 & t4 v28",
    'silk_drone_audible_19':     "lifts 100% jhaptal_5-free, freeze-free, & radio/lpc-free 3-layer hybrid gendyn+shepard+bytebeat Shakti drone silk_shakti_drone (+11.5 dB -> -11.5 dB, +17.5 dB over base) + luminous 7/4 swells into null-test verified audible balance",
    'silk_coh10_19':             "pure surgical 2-band mid-high 7-track album-mean targeted cohesion EQ (468/-0.35, 641/+0.25 — zero 38-213 Hz or 1200 Hz touch per Law 87!) -> <= 0.15/0.14 dB live cohesion",
    'shakti7_prism_duel_20':     "airy fiery 7/4 (3+2+2) Raag Yaman/Shakti kora + shehnai_reed + starcaster Law-75/80 twin + syncopated tabla flourishes strictly in loud shakti_head_7 A' & yaman_summit_7 A (zero jhaptal_5 per Law 90) answering t6 v29",
    'silk_life_audible_20':      "lifts 100% jhaptal_5-free, seam-free, freeze-free, & radio/lpc-free Conway's Game of Life glider modal-vibes silk_life (+22.0 dB -> 0.0 dB, +28.0 dB over base) inside loud shakti_head_7 A' into null-test verified audible balance",
    'silk_coh09_20':             "pure surgical 2-band mid-high 7-track album-mean targeted cohesion EQ (1404/-0.25, 1922/-0.25 — zero 38-213 Hz or 1200 Hz touch per Law 87!) -> <= 0.15/0.14 dB live cohesion",
    'shakti7_saffron_frevo_21':  "airy fiery 7/4 (3+2+2) Raag Yaman/Shakti kora + bansuri_jet + starcaster Law-75/80 twin + syncopated tabla flourishes strictly in loud shakti_head_7 A' & yaman_summit_7 A (zero jhaptal_5 per Law 90) answering t4 v30",
    'silk_lsys_audible_21':      "lifts 100% jhaptal_5-free, seam-free, freeze-free, & radio/lpc-free L-system Lindenmayer fractal modal-vibes silk_lsys (+22.0 dB -> 0.0 dB, +28.0 dB over base, pan -0.32 opposing silk_life) inside loud shakti_head_7 A' into null-test verified audible balance",
    'silk_coh08_21':             "pure surgical 2-band mid-high 7-track album-mean targeted cohesion EQ (4930/-0.20, 6748/-0.25 — zero 38-213 Hz or 1200 Hz touch per Law 87!) -> <= 0.15/0.14 dB live cohesion",
    'shakti7_saffron_detour_22': "airy fiery 7/4 (3+2+2) Raag Yaman/Shakti kora + bansuri_jet + starcaster Law-75/80 twin + syncopated tabla flourishes strictly in loud shakti_head_7 A' & yaman_summit_7 A (zero jhaptal_5 per Law 90) answering t4 v31 & t2 v31",
    'silk_walk_audible_22':      "lifts 100% jhaptal_5-free, seam-free, freeze-free, & radio/lpc-free Brownian random-walk modal-vibes silk_walk (+18.0 dB -> -4.0 dB, +24.0 dB over base, pan 0.0 centered between silk_lsys & silk_life) inside loud shakti_head_7 A' into null-test verified audible balance",
    'silk_coh07_22':             "pure surgical 3-band mid-high 7-track album-mean targeted cohesion EQ (641/+0.25, 4213/+0.20, 10806/-0.20 — zero 38-213 Hz or 1200 Hz touch per Law 87!) -> <= 0.14/0.13 dB live cohesion",
    'shakti7_saffron_groove_23': "airy fiery 7/4 (3+2+2) Raag Yaman/Shakti kora + bansuri_jet + starcaster Law-75/80 twin + syncopated tabla flourishes strictly in loud shakti_head_7 A' & yaman_summit_7 A (zero jhaptal_5 per Law 90) answering t4 v32 & t2 v32",
    'silk_ca_audible_23':        "lifts 100% jhaptal_5-free, seam-free, freeze-free, & radio/lpc-free Rule-90 CA modal-vibes silk_ca (+30.0 dB -> +6.0 dB, pan +0.34, LEV_FX) inside loud shakti_head_7 A' into null-test verified audible balance",
    'silk_coh06_23':             "pure surgical 3-band mid-high 7-track album-mean targeted cohesion EQ (342/+0.20, 547/-0.20, 14792/-0.20 — zero 38-213 Hz or 1200 Hz touch per Law 87!) -> <= 0.14/0.13 dB live cohesion",
    'shakti7_baiao_hyper_24':    "airy fiery 7/4 (3+2+2) Raag Yaman/Shakti kora + bansuri_jet + starcaster Law-75/80 twin + syncopated tabla flourishes strictly in loud shakti_head_7 A' & yaman_summit_7 A (zero jhaptal_5 per Law 90) answering t4 v33, t2 v33, & t6 v33",
    'silk_markov_audible_24':    "lifts 100% jhaptal_5-free, seam-free, freeze-free, & radio/lpc-free Markov-chain modal-vibes silk_markov (+21.5 dB -> +6.0 dB, pan +0.32, LEV_FX) inside loud shakti_head_7 A' into null-test verified audible balance",
    'silk_coh05_24':             "pure surgical 3-band mid-high 7-track album-mean targeted cohesion EQ (468/+0.15, 641/+0.20, 749/+0.20 — zero 38-213 Hz or 1200 Hz touch per Law 87!) -> <= 0.14/0.13 dB live cohesion",
    'shakti7_bossa_climax_25':   "airy fiery 7/4 (3+2+2) Raag Yaman/Shakti kora + bansuri_jet + starcaster Law-75/80 twin + syncopated tabla flourishes strictly in loud shakti_head_7 A' & yaman_summit_7 A (zero jhaptal_5 per Law 90) answering t4 v34 & t2 v34",
    'silk_vibes_audible_25':     "lifts 100% deterministic, jhaptal_5-free, seam-free, & freeze-free matched Law-75/80 Indo-Jobim modal vibes twin silk_vibes (+8.5 dB -> -3.0 dB, pan +0.42, LEV_FX) across loud shakti_head_7 A' & yaman_summit_7 A into null-test verified audible balance",
    'silk_coh04_25':             "pure surgical 3-band mid-high 7-track album-mean targeted cohesion EQ (547/-0.15, 2631/+0.20, 5767/+0.15 — zero 38-213 Hz or 1200 Hz touch per Law 87!) -> <= 0.14/0.12 dB live cohesion",
    'shakti7_silver_baiao_26':   "airy fiery 7/4 (3+2+2) Raag Yaman/Shakti kora + bansuri_jet + starcaster Law-75/80 twin + syncopated tabla flourishes strictly in loud shakti_head_7 A' & yaman_summit_7 A (zero jhaptal_5 per Law 90) answering t6 v35 & t4 v35",
    'thali_plate_audible_26':    "lifts 100% deterministic, jhaptal_5-free, seam-free, freeze-free, & radio/lpc-free bronze modal percussion plate thali_plate (+6.0 dB -> -1.0 dB, pan +0.26, perc_bus, LEV_FX) across loud rupak_groove_7, shakti_head_7, yaman_summit_7, & tihai_15 into null-test verified audible balance",
    'silk_coh03_26':             "pure surgical 3-band upper-mid/air 7-track album-mean targeted cohesion EQ (2249/-0.10, 4930/-0.10, 7895/+0.10 — zero 38-213 Hz or 1200 Hz touch per Law 87!) -> <= 0.12/0.11 dB live cohesion",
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
    '7b9':     ([4, 7, 10, 13],     [10, 13, 16, 19]),
    '7alt':    ([10, 15, 16, 20],   [4, 8, 10, 15]),
}

SCALES = {
    'm11':     [0, 2, 3, 5, 7, 9, 10],
    'maj9#11': [0, 2, 4, 6, 7, 9, 11],
    'maj7#5':  [0, 2, 4, 6, 8, 9, 11],
    '13#11':   [0, 2, 4, 6, 7, 9, 10],
    '13sus':   [0, 2, 5, 7, 9, 10],
    '7b9':     [0, 1, 4, 5, 7, 8, 10],
    '7alt':    [0, 1, 3, 4, 6, 8, 10],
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

PROG_ALAP = [
    ('D', 'maj9#11'), ('D', 'maj9#11'), ('A', '13sus'), ('G', 'maj9#11'),
    ('D', 'maj9#11'), ('A', '13sus'),
]
PROG_RUPAK = [
    ('D', 'maj9#11'), ('D', 'maj9#11'), ('G', 'maj9#11'), ('A', '13#11'),
    ('B', 'm11'), ('E', '13#11'), ('G', 'maj9#11'), ('A', '13sus'),
]
PROG_HEAD = [
    ('D', 'maj9#11'), ('G', '13#11'), ('E', 'm11'), ('A', '13#11'),
    ('F#', '7b9'), ('G', 'maj9#11'), ('F#', '7b9'), ('A', '13sus'),
    ('D', 'maj9#11'), ('G', '13#11'), ('E', 'm11'), ('A', '13#11'),
]
PROG_JHAPTAL = [
    ('B', 'm11'), ('G', 'maj9#11'), ('Eb', 'maj9#11'), ('F#', '7b9'),
    ('B', 'm11'), ('G', 'maj9#11'), ('Eb', 'maj9#11'), ('F#', '7b9'),
    ('B', 'm11'), ('G', 'maj9#11'), ('Eb', 'maj7#5'), ('A', '13sus'),
]
PROG_SANCTUARY = [
    ('Ab', 'maj9#11'), ('Ab', 'maj7#5'), ('F', 'maj9#11'), ('F', 'maj9#11'),
    ('Db', 'maj9#11'), ('Db', 'maj7#5'), ('C', '13sus'), ('C', '13sus'),
    ('Bb', 'maj9#11'), ('B', '13sus'),
]
PROG_BREW = [
    ('E', 'm11'), ('E', 'm11'), ('F', 'maj9#11'), ('G', '13#11'),
    ('E', 'm11'), ('E', 'm11'), ('F', 'maj9#11'), ('D', '13sus'),
    ('E', 'm11'), ('E', 'm11'), ('F', 'maj9#11'), ('G', '13#11'),
    ('E', 'm11'), ('A', '13#11'), ('F', 'maj9#11'), ('B', '7alt'),
]
PROG_TIHAI = [
    ('E', 'm11'), ('F#', '7b9'), ('E', 'm11'), ('F#', '7b9'),
    ('E', 'm11'), ('F#', '7b9'), ('G', 'maj9#11'), ('G#', '7b9'),
]
PROG_JUGAL = [
    ('C#', 'm11'), ('F#', '13#11'), ('A', 'maj9#11'), ('G#', '7b9'),
    ('C#', 'm11'), ('F#', '13#11'), ('A', 'maj9#11'), ('G#', '7b9'),
    ('C#', 'm11'), ('F#', '13#11'), ('A', 'maj9#11'), ('A', '13#11'),
]
PROG_SUMMIT = [
    ('D', 'maj9#11'), ('F#', 'maj7#5'), ('Bb', 'maj9#11'), ('D', 'maj9#11'),
    ('G', 'maj9#11'), ('B', '13#11'), ('Eb', 'maj9#11'), ('A', '13#11'),
    ('B', '13sus'), ('E', 'maj9#11'),
]
PROG_CODA_7 = [('A', 'maj9#11'), ('F#', 'm11'), ('B', '13sus'), ('E', 'maj9#11')]
PROG_CODA_4 = [('E', 'maj9#11'), ('E', 'maj9#11'), ('E', 'maj9#11'), ('E', 'maj9#11')]

PROG_JOR_9 = [('D', 'maj9#11'), ('E', 'm11'), ('F#', 'm11'), ('A', '13sus')]

def get_sections():
    secs = [
        ('alap_7',         6, 7.0, PROG_ALAP),
        ('rupak_groove_7', 8, 7.0, PROG_RUPAK),
        ('shakti_head_7', 12, 7.0, (PROG_HEAD[:4] + [('F#','7b9'),('F#','7b9'),('Eb','maj7#5'),('Eb','maj7#5')] + PROG_HEAD[8:]) if ON['bhairav_reharm_m7a_4'] else PROG_HEAD),
        ('jhaptal_5',     12, 5.0, PROG_JHAPTAL),
    ]
    if ON['yaman_jor_9_bridge_6']:
        secs.append(('sanctuary_6', 6, 6.0, PROG_SANCTUARY))
        secs.append(('yaman_jor_9', 8, 4.5, (PROG_JOR_9 + [('Bb','maj9#11'),('C','13#11'),('G','maj9#11'),('A','13sus')]) if ON['yaman_jor_turn_8'] else PROG_JOR_9))
        secs.append(('bitches_brew_4', 13, 4.0, PROG_BREW))
    else:
        secs.append(('sanctuary_6', 10, 6.0, PROG_SANCTUARY))
        secs.append(('bitches_brew_4', 16, 4.0, PROG_BREW))
    secs += [
    ]
    if ON['tihai_15_2']:
        secs.append(('tihai_15', 8, 7.5, PROG_TIHAI))
    secs += [
        ('jugalbandi_5',  12, 5.0, [('C#','m11'),('F#','13#11')]*5 + [('A','maj9#11'),('A','13#11')] if ON['sawal_jawab_duel_3'] else PROG_JUGAL),
        ('yaman_summit_7',10, 7.0, PROG_SUMMIT),
        ('coda_7',         4, 7.0, PROG_CODA_7),
        ('coda_4',         4, 4.0, PROG_CODA_4),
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
    t_names = ['tabla', 'brush', 'fretless', 'sub', 'rhodes', 'harmonium',
               'kora', 'starcaster', 'piano', 'dizi', 'shakuhachi', 'erhu', 'waterphone']
    if ON['miles_brew_rewrite_2']:
        t_names.append('miles_trpt')
    if ON['tanpura_comb_3']:
        t_names.append('tanpura_comb')
    if ON['shehnai_bansuri_duel_5']:
        t_names += ['shehnai_reed', 'bansuri_jet']
    if ON['sargam_thali_vars_5']:
        t_names += ['sargam_table', 'thali_plate']
    if ON['silk_sax_lorenz_7']:
        t_names += ['silk_sax', 'silk_sitar']
    if ON['silk_vibes_orbit_8']:
        t_names += ['silk_vibes', 'silk_bell']
    if ON['silk_glock_phaser_9']:
        t_names.append('silk_glock')
    if ON['silk_sarangi_markov_10']:
        t_names.append('silk_sarangi')
    if ON['silk_sitar_ott_11']:
        t_names.append('silk_rudra')
    if ON['silk_shakti_vars_12']:
        t_names.append('silk_shakti_drone')
    if ON['silk_sync_just_13']:
        t_names.extend(['silk_sync_just', 'silk_vosim'])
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
    # 1. TABLA & BRUSH KIT
    # =========================================================================
    for b in bars:
        sec, i, nb, t0, bpb = b['sec'], b['i'], b['nb'], b['t0'], b['bpb']

        if sec == 'alap_7':
            if i in (2, 4) and not ON['yaman_tihai_summit_7']:
                add('tabla', t0 + 0.0, 0.4, 'gem', 0.44)
                add('tabla', t0 + 3.0, 0.3, 'tun', 0.40)
            if i == 5:
                for off, p, v in [(0.0, 'dha', 0.58), (3.0, 'tin', 0.52), (5.0, 'te', 0.64),
                                  (5.25, 're', 0.68), (5.5, 'ke', 0.70), (5.75, 'te', 0.72),
                                  (6.0, 'dha', 0.76), (6.5, 'dhin', 0.80), (6.75, 'na', 0.76)]:
                    add('tabla', t0 + off, 0.20, p, v)

        elif sec == 'yaman_jor_9':
            # Compound 9/8 (3+3+3 = 0.0, 1.5, 3.0 b = 6-sixteenth hemiola pulse!) with bar-7 tihai into bitches_brew_4!
            if i == 7:
                for off, p, v in [(0.0, 'dha', 0.92), (1.5, 'dhin', 0.88), (3.0, 'dha', 0.92),
                                  (3.5, 'te', 0.76), (3.75, 're', 0.78), (4.0, 'ke', 0.82), (4.25, 'dha', 0.90)]:
                    add('tabla', t0 + off, 0.18, p, v)
                for off in (0.0, 1.5, 3.0):
                    add('brush', t0 + off, 0.22, 'k', 0.86)
            else:
                for off, p, v in [(0.0, 'dha', 0.94), (0.75, 'ke', 0.46), (1.5, 'dhin', 0.88),
                                  (2.25, 'na', 0.46), (3.0, 'dha', 0.90), (3.75, 'ge', 0.46)]:
                    add('tabla', t0 + off, 0.20, p, v * (0.88 if i < 4 else 0.98))
                for off, v in [(0.0, 0.88), (1.5, 0.78), (3.0, 0.82)]:
                    add('brush', t0 + off, 0.22, 'k', v * (0.84 if i < 4 else 0.96))
                if i in (0, 4):
                    add('brush', t0 + 0.0, 2.8, 'sz', 0.42)

        elif sec in ('rupak_groove_7', 'shakti_head_7', 'yaman_summit_7'):
            if (sec == 'shakti_head_7' and i == 6) or (sec == 'yaman_summit_7' and i == 4):
                for hit_t in (0.0, 2.25, 4.5):
                    add('tabla', t0 + hit_t, 0.25, 'dha', 0.90)
                    add('tabla', t0 + hit_t + 0.5, 0.20, 'te', 0.78)
                    add('tabla', t0 + hit_t + 0.75, 0.20, 're', 0.80)
                    add('tabla', t0 + hit_t + 1.0, 0.22, 'dha', 0.88)
                    add('brush', t0 + hit_t, 0.30, 'k', 0.88)
                    add('brush', t0 + hit_t, 0.40, 'sl', 0.86)
                add('brush', t0 + 0.0, 3.0, 'sz', 0.72)
                add('tabla', t0 + 6.0, 0.20, 'te', 0.80)
                add('tabla', t0 + 6.25, 0.20, 're', 0.82)
                add('tabla', t0 + 6.5, 0.20, 'ke', 0.84)
                add('tabla', t0 + 6.75, 0.20, 'te', 0.88)
                continue

            acoustic_a = (sec == 'shakti_head_7' and i < 4)
            hot = (sec == 'yaman_summit_7') or (sec == 'shakti_head_7' and i >= 8)
            loud = 0.92 if acoustic_a else (1.06 if hot else 1.0)

            rupak = [(0.0, 'dha', 0.92), (0.75, 'ke', 0.70), (1.0, 'tin', 0.76), (1.75, 're', 0.72),
                     (2.0, 'na', 0.78), (2.75, 'ge', 0.78), (3.0, 'dhin', 0.94), (3.75, 'te', 0.74),
                     (4.0, 'na', 0.78), (4.75, 'gem', 0.82), (5.0, 'dhin', 0.92), (5.75, 're', 0.74),
                     (6.25, 'ke', 0.72), (6.75, 'te', 0.78)]
            for off, p, v in rupak:
                p_boost = ((1.30 if ON['rupak_poly100_coda_6'] else 1.24) if ON['rupak_poly96_cohesion_5'] else 1.12) if (ON['neighbour_echo_poly_2'] and off == 0.0) else (
                          ((1.15 if ON['rupak_poly100_coda_6'] else 1.10) if ON['rupak_poly96_cohesion_5'] else 1.05) if (ON['neighbour_echo_poly_2'] and off in (3.0, 5.0)) else (
                          ((0.50 if ON['rupak_poly100_coda_6'] else 0.62) if ON['rupak_poly96_cohesion_5'] else 0.80) if (ON['neighbour_echo_poly_2'] and off in (0.75, 1.75, 3.75, 5.75, 6.25)) else (
                          (0.80 if ON['rupak_poly100_coda_6'] else 1.0) if (ON['neighbour_echo_poly_2'] and off in (1.0, 2.0, 4.0)) else 1.0)))
                add('tabla', t0 + off, 0.20, p, v * loud * p_boost)

            if acoustic_a:
                for off, v in [(0.0, 0.68), (3.0, 0.64), (5.0, 0.62)]:
                    add('brush', t0 + off, 0.24, 'k', v * (1.10 if ON['neighbour_echo_poly_2'] else 1.0))
                add('brush', t0 + 0.0, 2.8, 'sw', 0.36)
                add('brush', t0 + 3.0, 2.8, 'sw', 0.34)
                for off in (0.75, 2.75, 4.75, 6.25):
                    add('brush', t0 + off, 0.16, 'h', 0.44)
            else:
                if i == 0 or i % 4 == 0:
                    add('brush', t0, 2.4, 'sz', 0.70 * loud)
                add('brush', t0 + 0.0, 3.2, 'sw', 0.30 * loud)
                add('brush', t0 + 3.5, 3.2, 'sw', 0.28 * loud)
                for off, v in [(0.0, 0.88), (2.75, 0.74), (3.0, 0.84), (5.0, 0.82)]:
                    k_boost = ((1.26 if ON['rupak_poly_lock_4'] else 1.20) if ON['phantom_sub_poly_3'] else 1.12) if (ON['neighbour_echo_poly_2'] and off == 0.0) else (
                              ((0.46 if ON['rupak_poly_lock_4'] else 0.56) if ON['phantom_sub_poly_3'] else 0.68) if (ON['neighbour_echo_poly_2'] and off == 2.75) else (
                              (1.12 if ON['rupak_poly_lock_4'] else 1.06) if (ON['neighbour_echo_poly_2'] and off in (3.0, 5.0)) else 1.0))
                    add('brush', t0 + off, 0.24, 'k', v * loud * k_boost)
                for off, p, v in [(0.75, 's', 0.56), (2.0, 'sl', 0.78), (3.25, 's', 0.58),
                                  (4.0, 'sl', 0.74), (5.25, 's', 0.56), (6.0, 'sl', 0.76), (6.75, 's', 0.60)]:
                    sl_sc = (0.78 if p == 's' else 0.86) if ON['rupak_poly100_coda_6'] else 1.0
                    add('brush', t0 + off, 0.20, p, v * loud * sl_sc)

                for q in range(7):
                    accent = (q in (0, 3, 5))
                    p = 'rb' if (accent and hot) else ('oh' if q == 6 else 'rd')
                    vel_q = ((0.94 if ON['rupak_poly96_cohesion_5'] else 0.88) if (q == 0 and ON['rupak_poly_lock_4']) else (0.84 if q == 0 else ((0.82 if ON['rupak_poly96_cohesion_5'] else 0.78) if (accent and ON['rupak_poly_lock_4']) else (0.76 if accent else ((0.18 if ON['rupak_poly96_cohesion_5'] else 0.34) if ON['rupak_poly_lock_4'] else 0.42))))) if ON['neighbour_echo_poly_2'] else (0.72 if accent else 0.48)
                    add('brush', t0 + q, 0.24, p, vel_q * loud)
                    if (not ON['neighbour_echo_poly_2']) or accent:
                        if (not ON['rupak_poly_lock_4']) or (q == 0):
                            add('brush', t0 + q + 0.5, 0.16, 'h', 0.38 * loud)
                        add('brush', t0 + q + 0.75, 0.14, 'h', (0.48 if ON['rupak_poly_lock_4'] else (0.46 if ON['neighbour_echo_poly_2'] else 0.42)) * loud)
                    if q in (2, 5):
                        add('brush', t0 + q, 0.18, 'hp', 0.54 * loud)

            if i % 4 == 3:
                for off, p, v in [(5.25, 'te', 0.78), (5.5, 're', 0.80), (5.75, 'ke', 0.82),
                                  (6.0, 'te', 0.84), (6.25, 'dha', 0.88), (6.75, 'gem', 0.86)]:
                    add('tabla', t0 + off, 0.18, p, v * loud)
                if not acoustic_a:
                    add('brush', t0 + 5.75, 0.22, 't', 0.76 * loud)
                    add('brush', t0 + 6.25, 0.22, 'ft', 0.82 * loud)

        elif sec == 'jhaptal_5':
            if 4 <= i < 8:
                for off, p, v in [(0.0, 'dhin', 0.74), (1.0, 'na', 0.62), (2.0, 'dhin', 0.72),
                                  (3.75, 'tin', 0.68), (4.25, 'na', 0.64)]:
                    add('tabla', t0 + off, 0.22, p, v)
                add('brush', t0 + 0.0, 2.5, 'sw', 0.28)
                if i == 7:
                    for off, p, v in [(3.5, 'te', 0.74), (3.75, 're', 0.76), (4.0, 'ke', 0.80),
                                      (4.25, 'te', 0.82), (4.5, 'dha', 0.88), (4.75, 'gem', 0.86)]:
                        add('tabla', t0 + off, 0.18, p, v)
            else:
                if i in (0, 8):
                    add('brush', t0, 2.2, 'sz', 0.70)
                add('brush', t0 + 0.0, 2.4, 'sw', 0.30)
                add('brush', t0 + 2.5, 2.4, 'sw', 0.28)
                for off, p, v in [(0.0, 'dhin', 0.88), (0.75, 'ke', 0.72), (1.0, 'na', 0.78),
                                  (1.75, 'ge', 0.78), (2.0, 'dhin', 0.90), (2.75, 'te', 0.74),
                                  (3.0, 'dhin', 0.84), (3.75, 're', 0.74), (4.25, 'na', 0.74), (4.75, 'te', 0.78)]:
                    p_b = (1.20 if ON['rupak_poly96_cohesion_5'] else 1.12) if (ON['neighbour_echo_poly_2'] and off == 0.0) else (
                          (1.12 if ON['rupak_poly96_cohesion_5'] else 1.05) if (ON['neighbour_echo_poly_2'] and off == 2.0) else (
                          (0.72 if ON['rupak_poly96_cohesion_5'] else 0.82) if (ON['neighbour_echo_poly_2'] and off in (0.75, 1.75, 2.75, 3.75)) else 1.0))
                    add('tabla', t0 + off, 0.18, p, v * p_b)
                add('brush', t0 + 0.0, 0.24, 'k', 0.96 if ON['rupak_poly96_cohesion_5'] else (0.94 if ON['rupak_poly_lock_4'] else 0.88))
                add('brush', t0 + 1.75, 0.22, 'k', 0.50 if ON['rupak_poly96_cohesion_5'] else (0.56 if ON['rupak_poly_lock_4'] else 0.72))
                add('brush', t0 + 2.0, 0.24, 'k', 0.94 if ON['rupak_poly96_cohesion_5'] else (0.90 if ON['rupak_poly_lock_4'] else 0.86))
                add('brush', t0 + 3.75, 0.22, 'k', 0.50 if ON['rupak_poly96_cohesion_5'] else (0.56 if ON['rupak_poly_lock_4'] else 0.72))
                add('brush', t0 + 1.0, 0.22, 'sl', 0.78)
                add('brush', t0 + 3.0, 0.22, 'sl', 0.80)
                add('brush', t0 + 4.25, 0.18, 's', 0.56)
                for q in range(5):
                    accent = (q in (0, 2))
                    p = 'rb' if (i >= 8 and accent) else ('oh' if q == 4 else 'rd')
                    vel_q = ((0.92 if ON['rupak_poly96_cohesion_5'] else 0.84) if q == 0 else ((0.82 if ON['rupak_poly96_cohesion_5'] else 0.76) if accent else (0.20 if ON['rupak_poly96_cohesion_5'] else 0.40))) if ON['neighbour_echo_poly_2'] else (0.70 if accent else 0.46)
                    add('brush', t0 + q, 0.22, p, vel_q)
                    if (not ON['neighbour_echo_poly_2']) or accent:
                        add('brush', t0 + q + 0.5, 0.16, 'h', 0.38)
                        add('brush', t0 + q + 0.75, 0.14, 'h', 0.46 if ON['neighbour_echo_poly_2'] else 0.42)

        elif sec == 'sanctuary_6':
            if i in (0, 4, 8):
                add('brush', t0 + 0.0, 4.0, 'sz', 0.42)
            if i == 8:
                add('tabla', t0 + 0.0, 0.35, 'gem', 0.52)
                add('tabla', t0 + 3.0, 0.30, 'tun', 0.48)
            if i == nb - 1:
                for off, p, v in [(4.25, 'te', 0.68), (4.5, 're', 0.72), (4.75, 'ke', 0.76),
                                  (5.0, 'te', 0.78), (5.25, 'dha', 0.84), (5.5, 't', 0.78), (5.75, 'ft', 0.82)]:
                    add('tabla' if p in ('te', 're', 'ke', 'dha') else 'brush', t0 + off, 0.20, p, v)

        elif sec == 'bitches_brew_4':
            if i in (4, 5):
                if ON['miles_brew_rewrite_2']:
                    # Eerie drumless space suspension (no brush kick/swish — only bar-4 sz breath & bar-5 tabla/tom re-entry!)
                    if i == 4:
                        add('brush', t0, 4.5, 'sz', 0.52)
                    if i == 5:
                        for off, p, v in [(2.75, 'te', 0.74), (3.0, 're', 0.78), (3.25, 'ke', 0.82),
                                          (3.5, 'dha', 0.86), (3.75, 'sl', 0.88)]:
                            add('tabla' if p != 'sl' else 'brush', t0 + off, 0.20, p, v)
                    continue
                if i == 4:
                    add('brush', t0, 3.8, 'sz', 0.62)
                add('brush', t0 + 0.0, 3.6, 'sw', 0.32)
                add('brush', t0 + 0.0, 0.25, 'k', 0.66)
                if i == 5:
                    add('brush', t0 + 3.0, 0.22, 't', 0.74)
                    add('brush', t0 + 3.5, 0.22, 'ft', 0.80)
                    add('brush', t0 + 3.75, 0.20, 'sl', 0.84)
                continue
            if i == 12:
                add('brush', t0 + 0.0, 2.5, 'sz', 0.74)
                add('brush', t0 + 0.0, 0.25, 'k', 0.90)
                add('brush', t0 + 0.0, 0.25, 'sl', 0.88)
                add('tabla', t0 + 0.0, 0.25, 'dha', 0.90)
                add('brush', t0 + 2.25, 0.25, 'k', 0.86)
                add('tabla', t0 + 2.25, 0.25, 'dha', 0.88)
                add('tabla', t0 + 3.25, 0.18, 'te', 0.80)
                add('tabla', t0 + 3.5, 0.18, 're', 0.82)
                add('tabla', t0 + 3.75, 0.18, 'ke', 0.86)
                continue

            if i in (0, 6, 8):
                add('brush', t0, 2.2, 'sz', 0.68)
            add('brush', t0 + 0.0, 3.6, 'sw', 0.30)
            add('brush', t0 + 0.0, 0.24, 'k', 0.88)
            add('brush', t0 + 1.75, 0.22, 'k', 0.74)
            add('brush', t0 + 2.75, 0.22, 'k', 0.76)
            add('brush', t0 + 1.0, 0.22, 'sl', 0.80)
            add('brush', t0 + 3.0, 0.22, 'sl', 0.82)
            add('brush', t0 + 0.75, 0.18, 's', 0.56)
            add('brush', t0 + 2.25, 0.18, 's', 0.58)
            add('brush', t0 + 3.75, 0.18, 's', 0.60)
            for q in range(4):
                p = 'oh' if (q == 3) else ('rb' if (i >= 8 and q in (0, 2)) else 'rd')
                add('brush', t0 + q, 0.22, p, 0.70 if q in (0, 2) else 0.48)
                add('brush', t0 + q + 0.5, 0.16, 'h', 0.40)
                add('brush', t0 + q + 0.75, 0.14, 'h', 0.44)
            if i >= 8:
                for off, p, v in [(0.0, 'dha', 0.86), (0.75, 'ke', 0.70), (1.0, 'dhin', 0.82),
                                  (1.75, 're', 0.72), (2.0, 'dhin', 0.84), (2.75, 'te', 0.74),
                                  (3.0, 'dha', 0.86), (3.25, 'tin', 0.72), (3.75, 'na', 0.76)]:
                    add('tabla', t0 + off, 0.18, p, v)
            if i in (3, 7, 11, 15):
                add('brush', t0 + 3.25, 0.20, 't', 0.76)
                add('brush', t0 + 3.5, 0.20, 'ft', 0.82)

        elif sec == 'tihai_15':
            # Brand-new 15/8 (4+4+4+3 = 7.5 b) Shakti acoustic konnakol & tabla-tihai sprint!
            # ZERO brush swish/kit -> pure razor-dry acoustic tabla + minimal rim pulse (Law 67 anti-recurrence!)
            if i == 7:
                # Dramatic bar-7 triple-tihai (0.0, 2.5, 5.0 = 3 x 2.5 b = 7.5 b!) launching straight into jugalbandi_5!
                for hit_t in (0.0, 2.5, 5.0):
                    add('tabla', t0 + hit_t, 0.22, 'dha', 0.94)
                    add('tabla', t0 + hit_t + 0.5, 0.18, 'te', 0.82)
                    add('tabla', t0 + hit_t + 0.75, 0.18, 're', 0.84)
                    add('tabla', t0 + hit_t + 1.0, 0.18, 'ke', 0.84)
                    add('tabla', t0 + hit_t + 1.25, 0.18, 'te', 0.86)
                    add('tabla', t0 + hit_t + 1.5, 0.22, 'dha', 0.92)
                    add('brush', t0 + hit_t, 0.25, 'k', 0.90)
                add('brush', t0 + 0.0, 3.0, 'sz', 0.76)
                add('tabla', t0 + 7.0, 0.18, 'gem', 0.90)
                add('tabla', t0 + 7.25, 0.18, 'dha', 0.92)
                continue
            # 15/8 = 2.0 + 2.0 + 2.0 + 1.5 b konnakol tabla groove!
            konnakol = [
                (0.0, 'dha', 0.98), (0.5, 'te', 0.66), (0.75, 're', 0.68), (1.0, 'ke', 0.70), (1.5, 'te', 0.68),
                (2.0, 'dhin', 0.90), (2.5, 'na', 0.66), (2.75, 'ge', 0.70), (3.0, 'te', 0.68), (3.5, 're', 0.66),
                (4.0, 'dha', 0.92), (4.5, 'tin', 0.68), (4.75, 'ke', 0.66), (5.0, 'te', 0.68), (5.5, 'na', 0.68),
                (6.0, 'gem', 0.92), (6.5, 'dha', 0.84), (7.0, 'tun', 0.70),
            ]
            for off, p, v in konnakol:
                add('tabla', t0 + off, 0.18, p, v)
            # Crisp 4+4+4+3 brush rim/kick punctuation (no swish!)
            add('brush', t0 + 0.0, 0.24, 'k', 0.94)
            add('brush', t0 + 4.0, 0.22, 'k', 0.76)
            for off in (1.0, 3.0, 5.0, 6.5):
                add('brush', t0 + off, 0.18, 'ss', 0.68)

        elif sec == 'jugalbandi_5':
            if i < 4:
                if ON['sawal_jawab_duel_3']:
                    # Bars 0-3: NAKED unaccompanied Zakir-Hussain tabla solo + orbiting kora + erhu (ZERO brush kit!)
                    for off, p, v in [(0.0, 'dha', 0.88), (0.75, 'te', 0.72), (1.0, 're', 0.74), (1.5, 'ke', 0.74),
                                      (2.0, 'dhin', 0.88), (2.75, 'ge', 0.76), (3.25, 'tin', 0.74), (4.0, 'dha', 0.84), (4.5, 'na', 0.76)]:
                        add('tabla', t0 + off, 0.18, p, v)
                    if i == 3:
                        for off, p, v in [(3.5, 'te', 0.80), (3.75, 're', 0.82), (4.0, 'ke', 0.84),
                                          (4.25, 'te', 0.86), (4.5, 'dha', 0.90), (4.75, 'gem', 0.92)]:
                            add('tabla', t0 + off, 0.16, p, v)
                else:
                    add('brush', t0 + 0.0, 0.25, 'k', 0.68)
                    add('brush', t0 + 2.0, 0.25, 'k', 0.64)
                    add('brush', t0 + 1.0, 0.22, 'ss', 0.60)
                    add('brush', t0 + 3.0, 0.22, 'ss', 0.58)
                    add('brush', t0 + 0.0, 4.4, 'sw', 0.28)
                    for q in (0, 2, 4):
                        add('brush', t0 + q, 0.24, 'rd', 0.50)
                    for off, p, v in [(0.0, 'dhin', 0.76), (1.75, 'ke', 0.66), (2.0, 'dhin', 0.74), (3.75, 'tin', 0.68)]:
                        add('tabla', t0 + off, 0.20, p, v)
            else:
                if i in (4, 8):
                    add('brush', t0, 2.2, 'sz', 0.72)
                add('brush', t0 + 0.0, 4.5, 'sw', 0.24 if ON['phantom_sub_poly_3'] else 0.30)
                add('brush', t0 + 0.0, 0.24, 'k', 0.92 if ON['phantom_sub_poly_3'] else 0.88)
                add('brush', t0 + 2.0, 0.24, 'k', 0.86)
                add('brush', t0 + 3.75, 0.22, 'k', 0.74)
                add('brush', t0 + 1.0, 0.22, 'sl', 0.80)
                add('brush', t0 + 3.0, 0.22, 'sl', 0.82)
                for q in range(5):
                    accent = (q in (0, 2))
                    add('brush', t0 + q, 0.22, 'rb' if accent else ('oh' if q == 4 else 'rd'), 0.72 if accent else 0.48)
                    if (not ON['phantom_sub_poly_3']) or accent:
                        add('brush', t0 + q + 0.5, 0.15, 'h', 0.40)
                    add('brush', t0 + q + 0.75, 0.14, 'h', 0.44)
                sprint = [(0.0, 'dha', 0.88), (0.75, 'te', 0.76), (1.0, 're', 0.78),
                          (1.25, 'ke', 0.78), (1.75, 'te', 0.78), (2.0, 'dha', 0.90),
                          (2.75, 'na', 0.78), (3.0, 'dhin', 0.86), (3.25, 'gem', 0.84),
                          (4.25, 're', 0.80), (4.5, 'ke', 0.80), (4.75, 'te', 0.84)]
                for off, p, v in sprint:
                    sp_b = (1.10 if off in (0.0, 2.0) else 0.85) if ON['phantom_sub_poly_3'] else 1.0
                    add('tabla', t0 + off, 0.16, p, v * sp_b)

        elif sec == 'coda_7':
            if i == 0:
                add('brush', t0, 3.2, 'sz', 0.54)
            fade = 1.0 - 0.18 * i
            add('brush', t0 + 0.0, 0.25, 'k', 0.56 * fade)
            add('brush', t0 + 3.0, 0.25, 'k', 0.48 * fade)
            add('brush', t0 + 2.0, 0.25, 'ss', 0.46 * fade)
            add('tabla', t0 + 0.0, 0.30, 'dha', 0.54 * fade)
            add('tabla', t0 + 3.0, 0.28, 'tun', 0.48 * fade)

        elif sec == 'coda_4':
            if i == 0:
                add('brush', t0, 5.5, 'sz', 0.36)

    # =========================================================================
    # 2. FRETLESS BASS & SUB PILLOW
    # =========================================================================
    for idx_b, b in enumerate(bars):
        sec, i, nb, t0, bpb, rt, ql = b['sec'], b['i'], b['nb'], b['t0'], b['bpb'], b['root'], b['qual']
        nxt_rt = bars[idx_b + 1]['root'] if idx_b + 1 < len(bars) else rt
        r0 = bass_m(rt)
        r_nxt = bass_m(nxt_rt)
        sc = SCALES[ql]
        fifth = r0 + 7
        third = r0 + sc[2]
        m7 = r0 + sc[-1]

        if sec == 'alap_7':
            if i == 5:
                add('fretless', t0, 5.8, nm(r0 + 12), 0.62)
                add('sub', t0, 5.8, nm(r0), 0.52)

        elif sec == 'yaman_jor_9':
            add('fretless', t0 + 0.0, 1.4, nm(r0 + 12), 0.76)
            add('fretless', t0 + 1.5, 1.4, nm(fifth + 12), 0.70)
            add('fretless', t0 + 3.0, 1.4, nm(r0 + 12), 0.74)

        elif sec in ('rupak_groove_7', 'shakti_head_7', 'yaman_summit_7'):
            if (sec == 'shakti_head_7' and i == 6) or (sec == 'yaman_summit_7' and i == 4):
                for hit_t in (0.0, 2.25, 4.5):
                    add('fretless', t0 + hit_t, 1.1, nm(r0), 0.88)
                    add('sub', t0 + hit_t, 1.2, nm(r0), 0.78)
                continue
            v = 0.84 if sec != 'yaman_summit_7' else 0.90
            add('sub', t0, 2.9, nm(r0), 0.64 if sec != 'yaman_summit_7' else 0.72)
            add('sub', t0 + 3.0, 3.8, nm(r0), 0.58 if sec != 'yaman_summit_7' else 0.66)
            pat = [(0.0, 1.4, r0, v), (1.75, 0.7, fifth, v * 0.88), (2.75, 0.45, r0 + 12, v * 0.90),
                   (3.0, 1.3, fifth if i % 2 == 0 else third, v * 0.90), (4.75, 0.45, m7, v * 0.84),
                   (5.25, 1.1, r0 + 12 if i % 2 == 0 else fifth, v * 0.88), (6.5, 0.45, r_nxt - 1, v * 0.82)]
            for off, ln, m, vel in pat:
                add('fretless', t0 + off, ln, nm(m), vel)

        elif sec in ('jhaptal_5', 'jugalbandi_5'):
            intimate = (sec == 'jhaptal_5' and 4 <= i < 8) or (sec == 'jugalbandi_5' and i < 4)
            v = 0.74 if intimate else 0.86
            if not (ON['sawal_jawab_duel_3'] and sec == 'jugalbandi_5' and i < 4):
                add('sub', t0, 1.9, nm(r0), 0.56 if intimate else 0.68)
                add('sub', t0 + 2.0, 2.8, nm(r0), 0.52 if intimate else 0.62)
            if intimate:
                add('fretless', t0 + 0.0, 2.0, nm(r0), v)
                add('fretless', t0 + 2.0, 2.6, nm(fifth), v * 0.90)
            else:
                pat = [(0.0, 1.3, r0, v), (1.75, 0.45, fifth, v * 0.88), (2.25, 1.1, r0 + 12, v * 0.92),
                       (3.75, 0.45, third, v * 0.86), (4.25, 0.45, m7, v * 0.86), (4.75, 0.25, r_nxt - 1, v * 0.82)]
                for off, ln, m, vel in pat:
                    add('fretless', t0 + off, ln, nm(m), vel)

        elif sec == 'sanctuary_6':
            add('sub', t0, 5.8, nm(r0), 0.66)
            add('fretless', t0 + 0.0, 2.8, nm(r0 + 12), 0.66)
            add('fretless', t0 + 3.0, 2.8, nm(r0 + 19 if i % 2 == 0 else r0 + 12 + sc[2]), 0.62)

        elif sec == 'bitches_brew_4':
            if i in (4, 5):
                add('sub', t0, 3.8, nm(r0), 0.66)
                add('fretless', t0 + 0.0, 2.4, nm(r0 + 12), 0.78)
                add('fretless', t0 + 2.5, 1.4, nm(r0 + 19), 0.74)
                continue
            if i == 12:
                add('sub', t0, 1.4, nm(r0), 0.78)
                add('fretless', t0, 1.2, nm(r0), 0.88)
                add('fretless', t0 + 2.25, 1.2, nm(r0 + 12), 0.88)
                continue
            add('sub', t0, 3.8, nm(r0), 0.68)
            pat = [(0.0, 1.2, r0, 0.88), (1.75, 0.45, m7, 0.82), (2.25, 0.8, r0 + 12, 0.90),
                   (3.25, 0.45, fifth, 0.86), (3.75, 0.25, third, 0.84)]
            for off, ln, m, vel in pat:
                add('fretless', t0 + off, ln, nm(m), vel)

        elif sec == 'tihai_15':
            if i == 7:
                for hit_t in (0.0, 2.5, 5.0):
                    add('fretless', t0 + hit_t, 1.2, nm(r0), 0.90)
                    add('sub', t0 + hit_t, 1.3, nm(r0), 0.80)
                continue
            add('sub', t0 + 0.0, 7.2, nm(r0), 0.72)
            for off, ln, m in [(0.0, 1.6, r0), (2.0, 1.6, fifth), (4.0, 1.6, r0 + 12), (6.0, 1.3, m7)]:
                add('fretless', t0 + off, ln, nm(m), 0.86)

        elif sec == 'coda_7':
            fade = 0.70 - 0.08 * i
            add('sub', t0, 6.6, nm(r0), fade * 0.82)
            add('fretless', t0 + 0.0, 3.0, nm(r0), fade)
            add('fretless', t0 + 3.0, 3.4, nm(fifth), fade * 0.86)

        elif sec == 'coda_4':
            fade = 0.60 - 0.07 * i
            add('sub', t0, 3.8 if i < 3 else 5.0, nm(r0), fade * 0.78)

    # =========================================================================
    # 3. HARMONIC BED & PLUCKED
    # =========================================================================
    for b in bars:
        sec, i, nb, t0, bpb, rt, ql = b['sec'], b['i'], b['nb'], b['t0'], b['bpb'], b['root'], b['qual']
        vA = voice(rt, ql, alt=i % 2, lo=54, hi=76)
        vB = voice(rt, ql, alt=(i + 1) % 2, lo=56, hi=79)
        vLo = voice(rt, ql, alt=0, lo=48, hi=68)

        if sec == 'alap_7':
            if ON['tanpura_comb_3']:
                add('tanpura_comb', t0 + 0.0, 6.8, 'D3', 0.54)
                add('tanpura_comb', t0 + 3.0, 3.8, 'A3', 0.48)
            if ON['himalayan_pvoc_vocoder_4'] and i in (0, 4):
                add('waterphone', t0 + 0.5, 6.2, 'D4' if i == 0 else 'A4', 0.44)
            add('harmonium', t0 + 0.0, 6.8, 'D3', 0.56 + 0.02 * i)
            add('harmonium', t0 + 0.0, 6.8, 'A3', 0.50 + 0.02 * i)
            if i >= 2:
                add('harmonium', t0 + 0.0, 6.8, nm(vA[1]), 0.44 + 0.02 * i)
            arp = vA + [vA[0] + 12]
            add('kora', t0 + 0.0, 3.2, nm(arp[0]), 0.66 + 0.03 * i)
            add('kora', t0 + 3.0, 2.4, nm(arp[2]), 0.60 + 0.03 * i)
            add('kora', t0 + 5.0, 2.0, nm(arp[3 % len(arp)]), 0.56 + 0.02 * i)

        elif sec == 'yaman_jor_9':
            chord('piano', t0 + 0.0, 1.4, vA[:4], 0.72, strum=0.012)
            chord('piano', t0 + 1.5, 1.4, vB[:3], 0.66, strum=0.010)
            chord('piano', t0 + 3.0, 1.4, vA[:4], 0.70, strum=0.012)
            arp = vA + [vA[0] + 12]
            for idx_k, off in enumerate((0.0, 0.75, 1.5, 2.25, 3.0, 3.75)):
                add('kora', t0 + off, 1.1, nm(arp[(i + idx_k) % len(arp)]), 0.74 if off in (0.0, 1.5, 3.0) else 0.48)
            if ON['tanpura_comb_3'] and i % 2 == 0:
                add('tanpura_comb', t0 + 0.0, 8.8, 'D3', 0.48)

        elif sec in ('rupak_groove_7', 'shakti_head_7', 'yaman_summit_7'):
            if (sec == 'shakti_head_7' and i == 6) or (sec == 'yaman_summit_7' and i == 4):
                for hit_t in (0.0, 2.25, 4.5):
                    chord('rhodes', t0 + hit_t, 0.9, vA, 0.80)
                    chord('starcaster', t0 + hit_t, 0.9, vB[-3:], 0.78)
                for k, m in enumerate(vB + [vB[0] + 12]):
                    add('kora', t0 + 0.75 + k * 0.5, 1.8, nm(m + 12), 0.70)
                continue

            acoustic_a = (sec == 'shakti_head_7' and i < 4)
            if not acoustic_a:
                for off, ln, vs, vel in [(0.0, 1.6, vA, 0.68), (2.75, 1.4, vB, 0.64), (5.0, 1.5, vA, 0.66)]:
                    chord('rhodes', t0 + off, ln, vs, vel, strum=0.015)

            arp = vA + [vA[0] + 12, vA[1] + 12]
            for idx_k, off in enumerate((0.0, 0.75, 1.75, 3.0, 3.75, 5.25, 6.25)):
                add('kora', t0 + off, 1.3, nm(arp[(i + idx_k) % len(arp)]), 0.66 if off in (0.0, 3.0) else 0.54)

            if ON['sargam_thali_vars_5']:
                if (sec == 'rupak_groove_7' and i in (0, 2, 4, 6)) or (sec == 'shakti_head_7' and i in (4, 8, 10)) or (sec == 'yaman_summit_7' and i in (0, 2, 6, 8)):
                    add('sargam_table', t0 + 0.0, 13.6, nm(60 + PC[rt]), 0.46)
                    add('sargam_table', t0 + 0.0, 13.6, nm(67 + PC[rt]), 0.40)
                if (sec == 'rupak_groove_7' and i == 0) or (sec == 'shakti_head_7' and i in (4, 8)) or (sec == 'yaman_summit_7' and i == 0):
                    add('thali_plate', t0 + 0.0, 3.2, nm(72 + PC[rt]), 0.62)
            if (sec == 'shakti_head_7' and i >= 4) or sec == 'yaman_summit_7':
                hv = 0.54 if sec == 'shakti_head_7' else 0.64
                chord('harmonium', t0 + 0.0, 6.8, vLo[:3], hv)

            if sec == 'rupak_groove_7' or (sec == 'yaman_summit_7' and i >= 5):
                chord('starcaster', t0 + 1.75, 1.0, vB[-3:], 0.62, strum=0.015)
                chord('starcaster', t0 + 4.75, 1.2, vA[-3:], 0.64, strum=0.015)

        elif sec == 'jhaptal_5':
            if 4 <= i < 8:
                add('harmonium', t0 + 0.0, 4.8, nm(vLo[0]), 0.44)
                arp = vA + [vA[0] + 12]
                for idx_k, off in enumerate((0.0, 1.25, 2.5, 3.75)):
                    add('kora', t0 + off, 1.8, nm(arp[(i + idx_k) % len(arp)]), 0.66)
            else:
                chord('rhodes', t0 + 0.0, 1.6, vA, 0.70, strum=0.012)
                chord('rhodes', t0 + 2.25, 2.2, vB, 0.68, strum=0.012)
                arp = vA + [vA[0] + 12]
                for idx_k, off in enumerate((0.0, 0.75, 2.0, 2.75, 3.75, 4.25)):
                    add('kora', t0 + off, 1.2, nm(arp[(i + idx_k) % len(arp)]), 0.68 if off in (0.0, 2.0) else 0.54)
                for off, ln, vs in [(0.75, 0.6, vB[-3:]), (2.0, 0.8, vA[-3:]), (3.75, 0.7, vB[-3:])]:
                    chord('starcaster', t0 + off, ln, vs, 0.68, strum=0.012)

        elif sec == 'sanctuary_6':
            if ON['tanpura_comb_3'] and i < 4:
                add('tanpura_comb', t0 + 0.0, 5.8, nm(vLo[0]), 0.44)
            if i in (0, 4, 8):
                add('waterphone', t0 + 0.0, 5.8, nm(60 + PC[rt]), 0.48)
            chord('starcaster', t0 + 0.0, 2.9, vLo[:4], 0.62, strum=0.0)
            chord('starcaster', t0 + 3.0, 2.9, vA[:4], 0.56, strum=0.0)

        elif sec == 'bitches_brew_4':
            if i in (4, 5):
                if i == 4:
                    add('waterphone', t0 + 0.0, 6.0, 'E4', 0.50)
                if not ON['miles_brew_rewrite_2']:
                    chord('rhodes', t0 + 0.0, 3.6, vB, 0.64, strum=0.0)
                continue
            if i == 12:
                chord('rhodes', t0 + 0.0, 1.0, vA, 0.82)
                chord('rhodes', t0 + 2.25, 1.0, vB, 0.82)
                continue
            chord('rhodes', t0 + 0.0, 1.5, vA, 0.70, strum=0.012)
            chord('rhodes', t0 + 2.25, 1.3, vB, 0.66, strum=0.012)
            if i >= 8:
                chord('harmonium', t0 + 0.0, 3.8, vLo[:3], 0.52)

        elif sec == 'tihai_15':
            # Pure dry Shakti acoustic harp-pluck texture (NO rhodes, NO harmonium -> Law 67 anti-recurrence!)
            if ON['sargam_thali_vars_5'] and i == 0:
                add('thali_plate', t0 + 0.0, 3.2, 'E5', 0.66)
            if i == 7:
                for hit_t in (0.0, 2.5, 5.0):
                    chord('kora', t0 + hit_t, 1.2, [x + 12 for x in vA[:3]], 0.84, strum=0.015)
                    if ON['sargam_thali_vars_5']:
                        add('thali_plate', t0 + hit_t, 2.0, 'E5', 0.68)
                continue
            arp = vA + [vA[0] + 12, vA[1] + 12]
            for idx_k, off in enumerate((0.0, 0.5, 1.0, 2.0, 2.5, 3.0, 4.0, 4.5, 5.0, 6.0, 6.5)):
                add('kora', t0 + off, 1.1, nm(arp[(i + idx_k) % len(arp)]), 0.78 if off in (0.0, 2.0, 4.0, 6.0) else 0.56)
            if i >= 4:
                # Crisp Shakti starcaster 4+4+4+3 harmonic stabs on bars 4-6 (breaks 3:04 flat spot + accentuates 15/8!)
                for off in (0.0, 2.0, 4.0, 6.0):
                    chord('starcaster', t0 + off, 0.7, [x + 12 for x in vB[-3:]], 0.72 if off == 0.0 else 0.64, strum=0.01)

        elif sec == 'jugalbandi_5':
            if i < 4:
                arp = vA + [vA[0] + 12]
                for idx_k, off in enumerate((0.0, 1.75, 3.5)):
                    add('kora', t0 + off, 2.0, nm(arp[(i + idx_k) % len(arp)]), 0.74 if ON['sawal_jawab_duel_3'] else 0.64)
                if not ON['sawal_jawab_duel_3']:
                    chord('harmonium', t0 + 0.0, 4.8, vLo[:3], 0.50)
            elif i < 8 and not ON['sawal_jawab_duel_3']:
                pass
            else:
                chord('rhodes', t0 + 0.0, 1.6, vA, 0.74, strum=0.01)
                chord('rhodes', t0 + 2.25, 2.2, vB, 0.72, strum=0.01)
                chord('harmonium', t0 + 0.0, 4.8, [x + 12 for x in vLo[:3]], 0.58)
                arp = vB + [vB[0] + 12]
                for idx_k, off in enumerate((0.0, 0.75, 2.0, 3.25, 4.25)):
                    add('kora', t0 + off, 1.2, nm(arp[(i + idx_k) % len(arp)]), 0.66)

        elif sec == 'coda_7':
            fade = 0.70 - 0.07 * i
            if ON['tanpura_comb_3']:
                add('tanpura_comb', t0 + 0.0, 6.6, 'E3', fade * 0.56)
            chord('piano', t0 + 0.0, 3.4, vLo[:4] + [vA[-1]], fade * 0.88, strum=0.0)
            chord('piano', t0 + 3.0, 3.8, vA[:4] + [vB[-1]], fade * 0.80, strum=0.0)

        elif sec == 'coda_4':
            fade = 0.64 - 0.08 * i
            voic = [52, 59, 63, 66, 70] if i % 2 == 0 else [52, 56, 61, 66, 70]
            chord('piano', t0 + 0.0, 3.8 if i < 3 else 5.2, voic, fade * 0.86, strum=0.0)

    # =========================================================================
    # 4. MELODY, SHAKTI UNISON HEADS, DUETS & SOLOS
    # =========================================================================
    M3A_BAR0 = [(0.0, 0.9, 74), (1.0, 0.5, 76), (1.75, 0.75, 78), (2.5, 0.5, 80),
                (3.0, 1.3, 81), (4.75, 0.5, 83), (5.25, 1.4, 81)]
    M3A_BAR1 = [(0.0, 1.1, 80), (1.25, 0.7, 78), (2.25, 0.7, 76), (3.0, 1.3, 74),
                (4.75, 0.5, 73), (5.25, 1.4, 74)]
    M3A_BH_0 = [(0.0, 0.9, 78), (1.0, 0.5, 79), (1.75, 0.75, 82), (2.5, 0.5, 83),
                (3.0, 1.3, 85), (4.75, 0.5, 86), (5.25, 1.4, 85)]
    M3A_BH_1 = [(0.0, 1.1, 83), (1.25, 0.7, 82), (2.25, 0.7, 79), (3.0, 1.3, 78),
                (4.75, 0.5, 76), (5.25, 1.4, 78)]
    M3B_CELL = [(0.0, 0.75, 4), (0.75, 0.75, 5), (2.0, 0.9, 6), (3.25, 0.7, 4), (4.25, 0.7, 2)]

    for b in bars:
        sec, i, nb, t0, bpb, rt, ql = b['sec'], b['i'], b['nb'], b['t0'], b['bpb'], b['root'], b['qual']

        if sec == 'alap_7':
            alap_notes = [74, 78, 80, 81, 78, 76]
            add('shakuhachi', t0 + 0.5, 5.4, nm(alap_notes[i]), 0.66 + 0.03 * i)
            if ON['shehnai_bansuri_duel_5'] and i in (1, 3, 5):
                add('bansuri_jet', t0 + 3.0, 3.6, nm(alap_notes[i] + 12 if alap_notes[i] < 78 else alap_notes[i]), 0.58)

        elif sec == 'yaman_jor_9':
            bar4 = i % 4
            jor_ph = [
                [(0.0, 1.4, 74), (1.5, 1.3, 78), (3.0, 1.4, 80)],
                [(0.0, 1.4, 81), (1.5, 1.3, 78), (3.0, 1.4, 76)],
                [(0.0, 1.4, 78), (1.5, 1.3, 80), (3.0, 1.4, 83)],
                [(0.0, 1.4, 81), (1.5, 1.3, 78), (3.0, 1.4, 74)],
            ][bar4]
            lead_v = ('bansuri_jet' if bar4 % 2 == 0 else 'shehnai_reed') if ON['shehnai_bansuri_duel_5'] else 'dizi'
            for off, ln, m in jor_ph:
                add(lead_v, t0 + off, ln * 0.94, nm(m), 0.80 if i < 4 else 0.86)
                if ON['yaman9_sitar_duet_11'] and i >= 6:
                    # Sparkling 9/8 (3+3+3) sitar-guitar counter-melody answering t2 v19 groove_t3v10_konnakol_counter_19 & t4 v19 bossa_climax5_t3v10_konnakol_twin_19 (zero extra offbeats -> preserves dcv)!
                    add('starcaster', t0 + off, ln * 0.90, nm(m - 12), 0.78)
                    if ON['silk_sarangi_markov_10'] and off == 0.0:
                        add('silk_sarangi', t0 + off, 2.8, nm(m - 12), 0.74)
            if i >= 4:
                add('dizi', t0 + 0.0, 1.8, nm(jor_ph[0][2]), 0.74)
            if ON['yaman_jor_turn_8'] and i >= 4:
                j_turn = [
                    [(0.0, 1.4, 70), (1.5, 1.3, 74), (3.0, 1.4, 77)],
                    [(0.0, 1.4, 79), (1.5, 1.3, 76), (3.0, 1.4, 72)],
                    [(0.0, 1.4, 74), (1.5, 1.3, 78), (3.0, 1.4, 81)],
                    [(0.0, 1.4, 79), (1.5, 1.3, 76), (3.0, 1.4, 74)],
                ][i - 4]
                if ON['silk_sax_lorenz_7']:
                    for off, ln, jm in j_turn:
                        add('silk_sax', t0 + off, ln * 0.94, nm(jm), 0.78)

        elif sec == 'shakti_head_7':
            if i == 6:
                for hit_t, m in [(0.0, 82), (2.25, 83), (4.5, 85)]:
                    add('dizi', t0 + hit_t, 1.0, nm(m), 0.84)
                    add('erhu', t0 + hit_t, 1.0, nm(m - 12), 0.84)
                continue
            if i < 4:
                phrase = M3A_BAR0 if i % 2 == 0 else M3A_BAR1
                for off, ln, m in phrase:
                    add('dizi', t0 + off, ln * 0.94, nm(m), 0.80)
                    add('erhu', t0 + off, ln * 0.96, nm(m - 12), 0.78)
                if ON['shehnai_bansuri_duel_5'] and i in (1, 3):
                    # Soulful Shehnai echo at the tail of each 2-bar M3a statement!
                    add('shehnai_reed', t0 + 3.0, 1.5, 'D5', 0.72)
                    add('shehnai_reed', t0 + 4.75, 1.9, 'F#5', 0.74)
                if ON['shakti7_bansuri_duel_12']:
                    # Vibrant 7/4 Shakti/Yaman bamboo-flute + rudra-veena call-and-response answering t2 v20 pocket_solo_t3v11_sitar_twin_20, t4 v20 valsa3_t3v11_sitar_modinha_20, & t6 v20!
                    if ON['shehnai_bansuri_duel_5']:
                        add('bansuri_jet', t0 + 0.0, 2.8, 'A5' if i % 2 == 0 else 'B5', 0.76)
                        add('bansuri_jet', t0 + 3.0, 3.2, 'F#5' if i % 2 == 0 else 'D5', 0.74)
                    if ON['silk_sitar_ott_11']:
                        add('silk_rudra', t0 + 0.0, 1.5, 'D4' if i % 2 == 0 else 'A4', 0.72)
                        add('silk_rudra', t0 + 3.5, 1.5, 'F#4' if i % 2 == 0 else 'E4', 0.70)
            elif i < 8:
                phrase = M3A_BH_0 if i % 2 == 0 else M3A_BH_1
                sh_off = (-3 if (ON['bhairav_reharm_m7a_4'] and i >= 6) else 0)
                for off, ln, m in phrase:
                    add('erhu', t0 + off, ln * 0.95, nm(m - 12 + sh_off), 0.82)
                    add('starcaster', t0 + off, ln * 0.90, nm(m - 12 + sh_off), 0.76)
                if ON['bhairav_reharm_m7a_4'] and i != 6:
                    # Antiphonal Raag Bhairav dizi + muted-trumpet counter-cry on beats 3-6!
                    add('dizi', t0 + 3.0, 1.5, nm(85 + sh_off), 0.78)
                    add('dizi', t0 + 4.75, 1.8, nm(83 + sh_off), 0.76)
                    if ON['miles_brew_rewrite_2']:
                        add('miles_trpt', t0 + 3.0, 3.2, nm(73 + sh_off), 0.76)
            else:
                phrase = M3A_BAR0 if i % 2 == 0 else M3A_BAR1
                for off, ln, m in phrase:
                    add('dizi', t0 + off, ln * 0.95, nm(m), 0.84)
                    add('erhu', t0 + off, ln * 0.96, nm(m - 12), 0.82)
                    add('starcaster', t0 + off, ln * 0.90, nm(m - 12), 0.78)
                    if ON['silk_sax_lorenz_7']:
                        add('silk_sax', t0 + off, ln * 0.95, nm(m - 12), 0.74)
                if ON['silk_sax_lorenz_7']:
                    for s_off, s_m in ((0.0, 62), (1.80, 69), (3.05, 66), (4.80, 68), (5.55, 74), (6.08, 69)):
                        add('silk_sitar', t0 + s_off, 1.4, nm(s_m), 0.66)
                if ON['silk_vibes_orbit_8'] and i >= 8:
                    v_vb = [62, 66, 69, 73] if i % 2 == 0 else [64, 68, 71, 74]
                    chord('silk_vibes', t0 + 0.0, 2.8, v_vb, 0.70, strum=0.02)
                    chord('silk_vibes', t0 + 3.0, 3.4, [x + 2 for x in v_vb[:3]], 0.68, strum=0.02)
                    add('silk_bell', t0 + 0.0, 2.6, nm(v_vb[2] + 12), 0.64)
                    add('silk_bell', t0 + 3.0, 2.6, nm(v_vb[0] + 12), 0.60)
                if ON['silk_glock_phaser_9'] and i >= 8:
                    sg4 = [(0.0, 1.3, 74), (1.75, 1.2, 78), (3.5, 1.3, 81), (5.25, 1.2, 85)] if i % 2 == 0 else                           [(0.0, 1.3, 85), (1.75, 1.2, 81), (3.5, 1.3, 78), (5.25, 1.2, 74)]
                    for off, ln, gm in sg4:
                        add('silk_glock', t0 + off, ln * 0.90, nm(gm), 0.70)
                if ON['silk_sarangi_markov_10'] and i >= 8:
                    sr_n = [(0.0, 3.2, 62), (3.5, 3.2, 66)] if i % 2 == 0 else [(0.0, 3.2, 69), (3.5, 3.2, 62)]
                    for off, ln, sm in sr_n:
                        add('silk_sarangi', t0 + off, ln, nm(sm), 0.72)
                if ON['silk_sitar_ott_11'] and i >= 8:
                    st_n = [(0.0, 1.5, 62), (3.5, 1.5, 66)] if i % 2 == 0 else [(0.0, 1.5, 69), (3.5, 1.5, 62)]
                    for off, ln, sm in st_n:
                        add('silk_rudra', t0 + off, ln, nm(sm), 0.70)
                if ON['silk_shakti_vars_12'] and i >= 8:
                    add('silk_shakti_drone', t0 + 0.0, 3.0, 'D4' if i % 2 == 0 else 'A4', 0.66)
                    add('silk_shakti_drone', t0 + 3.5, 3.0, 'F#4' if i % 2 == 0 else 'E4', 0.64)
                if ON['shakti7_sitar_twin_13'] and i >= 8:
                    # Vibrant 7/4 Shakti/Yaman bansuri + sitar-guitar + rudra Law-75/80 matched twin answering t4 v21 & t6 v21!
                    st13 = [(0.0, 3.2, 62), (3.5, 3.2, 69)] if i % 2 == 0 else [(0.0, 3.2, 73), (3.5, 3.2, 66)]
                    for off, ln, sm in st13:
                        add('kora', t0 + off, ln * 0.94, nm(sm), 0.72)
                        if ON['shehnai_bansuri_duel_5']:
                            add('bansuri_jet', t0 + off, ln * 0.92, nm(sm + 12), 0.70)
                        if ON['silk_sitar_ott_11']:
                            add('silk_rudra', t0 + off, ln * 0.92, nm(sm), 0.68)
                if ON['silk_sync_just_13'] and i >= 8:
                    add('silk_sync_just', t0 + 0.0, 3.2, 'D4' if i % 2 == 0 else 'A4', 0.66)
                    add('silk_sync_just', t0 + 3.5, 3.2, 'F#4' if i % 2 == 0 else 'E4', 0.64)
                    add('silk_vosim', t0 + 0.0, 2.8, 'D5' if i % 2 == 0 else 'A5', 0.66)
                    add('silk_vosim', t0 + 3.5, 2.8, 'F#5' if i % 2 == 0 else 'E5', 0.64)
                if ON['shakti7_meridian_duel_14'] and i >= 8:
                    # Fiery 7/4 (3+2+2) Shakti/Yaman shehnai_reed + dizi + erhu + kora call-and-response answering t4 v23, t8 v22, & t2 v23!
                    md7 = [(0.0, 1.4, 74), (1.5, 1.3, 78), (3.0, 1.8, 81), (5.0, 1.8, 80)] if i % 2 == 0 else [(0.0, 1.4, 81), (1.5, 1.3, 78), (3.0, 1.8, 76), (5.0, 1.8, 74)]
                    for off, ln, mm in md7:
                        add('dizi', t0 + off, ln * 0.90, nm(mm), 0.74)
                        add('erhu', t0 + off, ln * 0.92, nm(mm - 12), 0.74)
                        if off in (0.0, 3.0):
                            add('kora', t0 + off, ln * 1.1, nm(mm - 12), 0.74)
                            if ON['shehnai_bansuri_duel_5']:
                                add('shehnai_reed', t0 + off, ln * 0.92, nm(mm), 0.74)
                if ON['shakti7_saffron_detour_15'] and i >= 8:
                    # Fiery 7/4 (3+2+2) Shakti/Yaman bansuri + sitar + sax + kora answer to t4 v24 & t2 v24 (strictly loud sections per Law 90)!
                    sd7 = [(0.0, 2.8, 74), (3.0, 1.8, 78), (5.0, 1.8, 81)] if i % 2 == 0 else [(0.0, 2.8, 81), (3.0, 1.8, 78), (5.0, 1.8, 76)]
                    for off, ln, sm in sd7:
                        add('kora', t0 + off, ln * 0.96, nm(sm - 12), 0.72)
                        if ON['shehnai_bansuri_duel_5']:
                            add('bansuri_jet', t0 + off, ln * 0.90, nm(sm), 0.72)
                        if ON['silk_sax_lorenz_7']:
                            add('silk_sitar', t0 + off, ln * 0.90, nm(sm - 12), 0.72)
                            if off in (0.0, 5.0):
                                add('silk_sax', t0 + off, ln * 0.92, nm(sm - 12), 0.72)
                if ON['silk_sarangi_audible_15'] and i >= 8 and ON['silk_sarangi_markov_10']:
                    add('silk_sarangi', t0 + 0.0, 2.8, 'D4' if i % 2 == 0 else 'A4', 0.74)
                    add('silk_sarangi', t0 + 3.0, 3.6, 'F#4' if i % 2 == 0 else 'E4', 0.74)
                if ON['shakti7_silver_saffron_16'] and i >= 8:
                    # Fiery 7/4 (3+2+2) Raag Yaman/Shakti shehnai + dizi + starcaster + kora answer to t6 v25, t4 v25, & t8 v25 (strictly loud sections per Law 90)!
                    ss7 = [(0.0, 2.8, 78), (3.0, 1.8, 81), (5.0, 1.8, 85)] if i % 2 == 0 else [(0.0, 2.8, 85), (3.0, 1.8, 81), (5.0, 1.8, 78)]
                    for off, ln, ym in ss7:
                        add('dizi', t0 + off, ln * 0.90, nm(ym), 0.72)
                        add('kora', t0 + off, ln * 0.94, nm(ym - 12), 0.70)
                        if off in (0.0, 5.0):
                            add('starcaster', t0 + off, ln * 0.92, nm(ym - 12), 0.72)
                            if ON['shehnai_bansuri_duel_5']:
                                add('shehnai_reed', t0 + off, ln * 0.90, nm(ym), 0.72)
                if ON['silk_glock_audible_16'] and i >= 8 and ON['silk_glock_phaser_9']:
                    add('silk_glock', t0 + 0.0, 1.8, 'D5' if i % 2 == 0 else 'A5', 0.76)
                    add('silk_glock', t0 + 3.0, 3.2, 'F#5' if i % 2 == 0 else 'E5', 0.74)
                if ON['shakti7_baiao_break_17'] and i >= 8:
                    # Airy fiery 7/4 (3+2+2) Raag Yaman/Shakti bansuri + dizi + kora answer to t4 v26 & t6 v26 (strictly loud sections per Law 90 & 94)!
                    bb7 = [(0.0, 2.6, 81), (5.0, 1.8, 86)] if i % 2 == 0 else [(0.0, 2.6, 86), (5.0, 1.8, 81)]
                    for off, ln, ym in bb7:
                        add('kora', t0 + off, ln * 0.88, nm(ym - 12), 0.68)
                        add('dizi', t0 + off, ln * 0.86, nm(ym), 0.68)
                        if ON['shehnai_bansuri_duel_5']:
                            add('bansuri_jet', t0 + off, ln * 0.86, nm(ym), 0.68)
                    for toff, tp, tv in ((1.75, 'te', 0.84), (2.25, 're', 0.86), (2.5, 'ke', 0.84), (4.25, 'te', 0.86), (4.5, 're', 0.88), (5.25, 'te', 0.88), (5.5, 're', 0.90), (5.75, 'ke', 0.88), (6.75, 'dha', 0.92)):
                        add('tabla', t0 + toff, 0.18, tp, tv)
                if ON['silk_bell_audible_17'] and i >= 8 and ON['silk_vibes_orbit_8']:
                    add('silk_bell', t0 + 0.0, 2.0, 'A5' if i % 2 == 0 else 'D6', 0.78)
                    add('silk_bell', t0 + 3.0, 1.8, 'F#5' if i % 2 == 0 else 'B5', 0.74)
                    add('silk_bell', t0 + 5.0, 1.8, 'E5' if i % 2 == 0 else 'A5', 0.74)
                if ON['shakti7_amber_meridian_18'] and i >= 8:
                    # Airy 7/4 (3+2+2) Raag Yaman/Shakti shehnai + starcaster + kora answer to t2 v28 & t8 v27 (strictly loud sections per Law 90 & 94)!
                    am7 = [(0.0, 2.4, 78), (5.0, 1.8, 83)] if i % 2 == 0 else [(0.0, 2.4, 83), (5.0, 1.8, 78)]
                    for off, ln, ym in am7:
                        add('kora', t0 + off, ln * 0.86, nm(ym - 12), 0.64)
                        add('starcaster', t0 + off, ln * 0.82, nm(ym - 12), 0.62)
                        if ON['shehnai_bansuri_duel_5']:
                            add('shehnai_reed', t0 + off, ln * 0.84, nm(ym), 0.66)
                    for toff, tp, tv in ((1.25, 'te', 0.84), (1.5, 're', 0.86), (3.25, 'ke', 0.86), (3.5, 'te', 0.88), (6.25, 'dha', 0.90)):
                        add('tabla', t0 + toff, 0.16, tp, tv)
                if ON['silk_vosim_audible_18'] and i >= 8 and ON['silk_sync_just_13']:
                    add('silk_vosim', t0 + 0.0, 1.9, 'F#5' if i % 2 == 0 else 'A5', 0.78)
                    add('silk_vosim', t0 + 3.0, 1.7, 'D5' if i % 2 == 0 else 'F#5', 0.74)
                    add('silk_vosim', t0 + 5.0, 1.7, 'A5' if i % 2 == 0 else 'E5', 0.76)
                if ON['shakti7_cosmic_meridian_19'] and i >= 8:
                    # Airy fiery 7/4 (3+2+2) Raag Yaman/Shakti bansuri_jet + dizi + piano answer to t8 v28 & t4 v28 (strictly loud sections per Law 90 & 94)!
                    cm7 = [(0.0, 2.3, 81), (5.0, 1.8, 86)] if i % 2 == 0 else [(0.0, 2.3, 86), (5.0, 1.8, 81)]
                    for off, ln, ym in cm7:
                        add('dizi', t0 + off, ln * 0.84, nm(ym), 0.62)
                        add('piano', t0 + off, ln * 0.78, nm(ym - 12), 0.58)
                        if ON['shehnai_bansuri_duel_5']:
                            add('bansuri_jet', t0 + off, ln * 0.84, nm(ym), 0.64)
                    for toff, tp, tv in ((0.75, 'te', 0.82), (2.25, 're', 0.84), (4.25, 'ke', 0.84), (4.5, 'te', 0.86), (6.5, 'dha', 0.88)):
                        add('tabla', t0 + toff, 0.16, tp, tv)
                if ON['silk_drone_audible_19'] and i >= 8 and ON['silk_shakti_vars_12']:
                    add('silk_shakti_drone', t0 + 0.0, 2.6, 'D4' if i % 2 == 0 else 'A4', 0.78)
                    add('silk_shakti_drone', t0 + 3.5, 2.6, 'F#4' if i % 2 == 0 else 'E4', 0.74)
                if ON['shakti7_prism_duel_20'] and i >= 8:
                    # Airy fiery 7/4 (3+2+2) Raag Yaman/Shakti kora + shehnai_reed + starcaster answer to t6 v29 (strictly loud sections per Law 90 & 94)!
                    pd7 = [(0.0, 2.2, 78), (5.0, 1.8, 81)] if i % 2 == 0 else [(0.0, 2.2, 81), (5.0, 1.8, 78)]
                    for off, ln, ym in pd7:
                        add('kora', t0 + off, ln * 0.84, nm(ym), 0.60)
                        add('starcaster', t0 + off, ln * 0.76, nm(ym - 12), 0.56)
                        if ON['shehnai_bansuri_duel_5']:
                            add('shehnai_reed', t0 + off, ln * 0.82, nm(ym), 0.60)
                    for toff, tp, tv in ((1.25, 'te', 0.80), (2.75, 're', 0.82), (4.75, 'ke', 0.84), (6.25, 'dha', 0.86)):
                        add('tabla', t0 + toff, 0.16, tp, tv)
                if ON['shakti7_saffron_frevo_21'] and i >= 8:
                    # Airy fiery 7/4 (3+2+2) Raag Yaman/Shakti kora + bansuri_jet + starcaster answer to t4 v30 (strictly loud sections per Law 90 & 94)!
                    sf7 = [(0.0, 2.2, 81), (5.0, 1.8, 86)] if i % 2 == 0 else [(0.0, 2.2, 86), (5.0, 1.8, 81)]
                    for off, ln, ym in sf7:
                        add('kora', t0 + off, ln * 0.82, nm(ym), 0.56)
                        add('starcaster', t0 + off, ln * 0.74, nm(ym - 12), 0.52)
                        if ON['shehnai_bansuri_duel_5']:
                            add('bansuri_jet', t0 + off, ln * 0.80, nm(ym), 0.58)
                    for toff, tp, tv in ((0.75, 'te', 0.78), (2.25, 're', 0.80), (4.25, 'ke', 0.82), (5.75, 'dha', 0.84)):
                        add('tabla', t0 + toff, 0.16, tp, tv)
                if ON['shakti7_saffron_detour_22'] and i >= 8:
                    # Airy fiery 7/4 (3+2+2) Raag Yaman/Shakti kora + bansuri_jet + starcaster answer to t4 v31 & t2 v31 (strictly loud sections per Law 90 & 94)!
                    sd7 = [(0.0, 2.2, 83), (3.0, 1.8, 86)] if i % 2 == 0 else [(0.0, 2.2, 86), (3.0, 1.8, 83)]
                    for off, ln, ym in sd7:
                        add('kora', t0 + off, ln * 0.80, nm(ym), 0.54)
                        add('starcaster', t0 + off, ln * 0.72, nm(ym - 12), 0.50)
                        if ON['shehnai_bansuri_duel_5']:
                            add('bansuri_jet', t0 + off, ln * 0.78, nm(ym), 0.56)
                    for toff, tp, tv in ((1.0, 'te', 0.76), (2.5, 're', 0.78), (4.5, 'ke', 0.80), (6.0, 'dha', 0.82)):
                        add('tabla', t0 + toff, 0.16, tp, tv)
                if ON['shakti7_saffron_groove_23'] and i >= 8:
                    # Airy fiery 7/4 (3+2+2) Raag Yaman/Shakti kora + bansuri_jet + starcaster answer to t4 v32 & t2 v32 (strictly loud sections per Law 90 & 94)!
                    sg7 = [(0.0, 2.2, 81), (3.0, 1.8, 86)] if i % 2 == 0 else [(0.0, 2.2, 86), (3.0, 1.8, 81)]
                    for off, ln, ym in sg7:
                        add('kora', t0 + off, ln * 0.78, nm(ym), 0.52)
                        add('starcaster', t0 + off, ln * 0.70, nm(ym - 12), 0.48)
                        if ON['shehnai_bansuri_duel_5']:
                            add('bansuri_jet', t0 + off, ln * 0.76, nm(ym), 0.54)
                    for toff, tp, tv in ((0.5, 'te', 0.74), (2.0, 're', 0.76), (4.0, 'ke', 0.78), (5.5, 'dha', 0.80)):
                        add('tabla', t0 + toff, 0.16, tp, tv)
                if ON['shakti7_baiao_hyper_24'] and i >= 8:
                    # Airy fiery 7/4 (3+2+2) Raag Yaman/Shakti kora + bansuri_jet + starcaster answer to t4 v33, t2 v33, & t6 v33 (strictly loud sections per Law 90 & 94)!
                    bh7 = [(0.0, 2.1, 83), (3.0, 1.8, 86)] if i % 2 == 0 else [(0.0, 2.1, 86), (3.0, 1.8, 81)]
                    for off, ln, ym in bh7:
                        add('kora', t0 + off, ln * 0.76, nm(ym), 0.50)
                        add('starcaster', t0 + off, ln * 0.68, nm(ym - 12), 0.46)
                        if ON['shehnai_bansuri_duel_5']:
                            add('bansuri_jet', t0 + off, ln * 0.74, nm(ym), 0.52)
                    for toff, tp, tv in ((1.5, 'te', 0.72), (3.5, 're', 0.74), (5.0, 'ke', 0.76), (6.5, 'dha', 0.78)):
                        add('tabla', t0 + toff, 0.16, tp, tv)
                if ON['shakti7_bossa_climax_25'] and i >= 8:
                    # Airy fiery 7/4 (3+2+2) Raag Yaman/Shakti kora + bansuri_jet + starcaster answer to t4 v34 & t2 v34 (strictly loud sections per Law 90 & 94)!
                    bc7 = [(0.0, 2.0, 81), (3.0, 1.8, 86)] if i % 2 == 0 else [(0.0, 2.0, 86), (3.0, 1.8, 83)]
                    for off, ln, ym in bc7:
                        add('kora', t0 + off, ln * 0.74, nm(ym), 0.48)
                        add('starcaster', t0 + off, ln * 0.66, nm(ym - 12), 0.44)
                        if ON['shehnai_bansuri_duel_5']:
                            add('bansuri_jet', t0 + off, ln * 0.72, nm(ym), 0.50)
                    for toff, tp, tv in ((1.0, 'te', 0.70), (2.5, 're', 0.72), (4.5, 'ke', 0.74), (6.0, 'dha', 0.76)):
                        add('tabla', t0 + toff, 0.16, tp, tv)
                if ON['shakti7_silver_baiao_26'] and i >= 8:
                    # Airy fiery 7/4 (3+2+2) Raag Yaman/Shakti kora + bansuri_jet + starcaster answer to t6 v35 & t4 v35 (strictly loud sections per Law 90 & 94)!
                    sb7 = [(0.0, 2.0, 83), (3.0, 1.8, 86)] if i % 2 == 0 else [(0.0, 2.0, 86), (3.0, 1.8, 81)]
                    for off, ln, ym in sb7:
                        add('kora', t0 + off, ln * 0.72, nm(ym), 0.46)
                        add('starcaster', t0 + off, ln * 0.64, nm(ym - 12), 0.42)
                        if ON['shehnai_bansuri_duel_5']:
                            add('bansuri_jet', t0 + off, ln * 0.70, nm(ym), 0.48)
                    for toff, tp, tv in ((1.5, 'te', 0.68), (3.5, 're', 0.70), (5.0, 'ke', 0.72), (6.5, 'dha', 0.74)):
                        add('tabla', t0 + toff, 0.16, tp, tv)
                if ON['yaman9_sitar_duet_11'] and i >= 8:
                    du = [(0.0, 1.5, 74), (1.75, 1.4, 78), (3.5, 1.5, 81), (5.25, 1.4, 78)] if i % 2 == 0 else [(0.0, 1.5, 81), (1.75, 1.4, 78), (3.5, 1.5, 74), (5.25, 1.4, 69)]
                    for off, ln, dm in du:
                        add('kora', t0 + off, ln * 0.85, nm(dm), 0.72)
                        if off in (0.0, 3.5):
                            add('starcaster', t0 + off, ln * 1.1, nm(dm - 12), 0.74)

        elif sec == 'jhaptal_5':
            if 4 <= i < 8:
                add('shakuhachi', t0 + 0.0, 2.2, nm(scale_note(rt, ql, 4 if i % 2 == 0 else 5, 60)), 0.74)
                add('shakuhachi', t0 + 2.5, 2.2, nm(scale_note(rt, ql, 2 if i % 2 == 0 else 3, 60)), 0.70)
                if ON['shehnai_bansuri_duel_5']:
                    # Intimate Bansuri-vs-Shehnai raga chamber call-and-response over naked tabla + kora!
                    if i % 2 == 0:
                        add('bansuri_jet', t0 + 0.0, 2.2, nm(scale_note(rt, ql, 6, 72)), 0.72)
                        add('shehnai_reed', t0 + 2.5, 2.2, nm(scale_note(rt, ql, 4, 60)), 0.72)
                    else:
                        add('shehnai_reed', t0 + 0.0, 2.2, nm(scale_note(rt, ql, 5, 60)), 0.72)
                        add('bansuri_jet', t0 + 2.5, 2.2, nm(scale_note(rt, ql, 7, 72)), 0.72)
            else:
                for off, ln, deg in M3B_CELL:
                    m = scale_note(rt, ql, deg, 60)
                    add('dizi', t0 + off, ln * 0.92, nm(m + 12 if m < 72 else m), 0.78)
                    if i >= 8:
                        add('erhu', t0 + off, ln * 0.95, nm(m), 0.78)
                if ON['silk_sax_lorenz_7'] and i >= 8:
                    for j_off, j_m in ((0.0, 62), (0.50, 66), (1.05, 69), (1.50, 74), (2.05, 69), (2.50, 73), (3.05, 74), (3.55, 78), (4.05, 74), (4.55, 69)):
                        add('silk_sitar', t0 + j_off, 0.42, nm(j_m), 0.72)

        elif sec == 'sanctuary_6':
            if ON['neighbour_echo_poly_2'] and i < 4:
                # Quote chirper-one's t2 M2a ("The Detour" contour: 1-b3-4-5-b7-5) on breathy shakuhachi!
                q2 = [(0.0, 1.4, 0), (1.5, 1.4, 2), (3.0, 1.4, 3), (4.5, 1.4, 4)] if i % 2 == 0 else \
                     [(0.0, 2.8, 6), (3.0, 2.8, 4)]
                for off, ln, deg in q2:
                    add('shakuhachi', t0 + off, ln * 0.95, nm(scale_note(rt, ql, deg, 60)), 0.70)
                add('erhu', t0 + 3.0, 2.8, nm(scale_note(rt, ql, 4, 60)), 0.62)
                if ON['bhairav_cadenza_9'] and i in (2, 3):
                    # Delicate 6/4 Raag Bhairav solo kora + bansuri_jet ornament (Db-E-F-Ab-G) keeping sanctuary hushed for dcv!
                    bc = [(0.0, 1.4, 61), (1.5, 1.4, 64), (3.0, 1.4, 65), (4.5, 1.4, 68)] if i == 2 else [(0.0, 2.6, 67), (3.0, 2.8, 64)]
                    for off, ln, bm in bc:
                        add('kora', t0 + off, ln * 0.94, nm(bm), 0.66)
                        if ON['shehnai_bansuri_duel_5'] and off in (0.0, 3.0):
                            add('bansuri_jet', t0 + off, ln * 0.94, nm(bm + 12), 0.62)
            elif ON['neighbour_echo_poly_2'] and 4 <= i < 8:
                # Quote chirper-one's t4 M4a ("Saffron Rain" rising Lydian 1-2-3-#4-3) on radiant dizi + erhu!
                q4 = [(0.0, 1.4, 0), (1.5, 1.4, 1), (3.0, 1.4, 2), (4.5, 1.4, 3)] if i % 2 == 0 else \
                     [(0.0, 2.8, 2), (3.0, 2.8, 0)]
                for off, ln, deg in q4:
                    m = scale_note(rt, ql, deg, 60)
                    add('dizi', t0 + off, ln * 0.94, nm(m + 12), 0.68)
                    add('erhu', t0 + off, ln * 0.95, nm(m), 0.64)
                if ON['bhairav_cadenza_9'] and i in (4, 5):
                    add('kora', t0 + 1.5, 1.4, nm(68 if i == 4 else 67), 0.66)
                    add('kora', t0 + 4.5, 1.4, nm(64 if i == 4 else 61), 0.64)
            elif ON['bhairav_reharm_m7a_4'] and i >= 8:
                # Foreshadowing quote of t7 M7a ("Northern Glass": Gb-Ab-Bb-C-Db) on singing dizi + erhu!
                q7 = [(0.0, 1.4, 66), (1.5, 1.4, 68), (3.0, 1.4, 70), (4.5, 1.4, 72)] if i == 8 else                      [(0.0, 2.8, 73), (3.0, 2.8, 70)]
                for off, ln, m in q7:
                    add('dizi', t0 + off, ln * 0.94, nm(m + 12), 0.66)
                    add('erhu', t0 + off, ln * 0.95, nm(m), 0.64)
            else:
                add('shakuhachi', t0 + 0.0, 2.8, nm(scale_note(rt, ql, 4 if i % 2 == 0 else 3, 60)), 0.68)
                add('erhu', t0 + 3.0, 2.8, nm(scale_note(rt, ql, 6 if i % 2 == 0 else 5, 60)), 0.66)

        elif sec == 'bitches_brew_4':
            if i in (4, 5):
                if ON['miles_brew_rewrite_2']:
                    # Haunting ring-modulated electric-Miles muted trumpet cries over drumless waterphone space!
                    add('miles_trpt', t0 + 0.25, 3.4, nm(76 if i == 4 else 79), 0.84)
                    add('starcaster', t0 + 2.0, 1.8, nm(71 if i == 4 else 74), 0.68)
                else:
                    add('starcaster', t0 + 0.5, 3.2, nm(76 if i == 4 else 79), 0.76)
                continue
            if i == 12:
                add('starcaster', t0 + 0.0, 1.0, 'E5', 0.86)
                add('dizi', t0 + 0.0, 1.0, 'E6', 0.84)
                add('starcaster', t0 + 2.25, 1.0, 'G5', 0.86)
                add('dizi', t0 + 2.25, 1.0, 'G6', 0.84)
                if ON['miles_brew_rewrite_2']:
                    add('miles_trpt', t0 + 0.0, 1.0, 'E5', 0.88)
                    add('miles_trpt', t0 + 2.25, 1.0, 'G5', 0.88)
                continue
            lines = [
                [(0.0, 0.65, 0), (0.75, 0.45, 2), (1.25, 0.7, 4), (2.25, 0.7, 6), (3.25, 0.65, 5)],
                [(0.0, 0.45, 4), (0.75, 0.45, 5), (1.25, 0.7, 7), (2.0, 0.7, 6), (2.75, 0.6, 4), (3.5, 0.45, 2)],
                [(0.0, 0.9, 7), (1.25, 0.45, 6), (1.75, 0.45, 5), (2.25, 0.75, 8), (3.25, 0.7, 7)],
                [(0.0, 0.5, 8), (0.75, 0.45, 7), (1.25, 0.7, 5), (2.25, 0.6, 3), (3.25, 0.65, 1)],
            ][i % 4]
            oct_up = 0 if i < 4 else (2 if i < 8 else (3 if i < 12 else 5))
            if ON['miles_brew_rewrite_2']:
                # Trading fiery phrases: bars 0-3 & 8-11 muted ring-mod trumpet answers starcaster; 6-7 & 13-15 full duel!
                if i % 2 == 0 or i >= 13:
                    for off, ln, deg in lines:
                        m = scale_note(rt, ql, deg + oct_up, 52)
                        while m < 56: m += 12
                        while m > 81: m -= 12
                        add('starcaster', t0 + off, ln * 0.90, nm(m), 0.84 + 0.02 * (i // 4))
                if i % 2 == 1 or i >= 13:
                    m_line = [(0.0, 1.1, 4), (1.5, 0.8, 6), (2.5, 1.3, 7)] if i % 4 == 1 else \
                             [(0.0, 0.9, 7), (1.25, 0.9, 5), (2.25, 1.4, 4)]
                    for off, ln, deg in m_line:
                        m = scale_note(rt, ql, deg + (2 if i >= 8 else 0), 60)
                        while m > 81: m -= 12
                        add('miles_trpt', t0 + off, ln * 0.95, nm(m), 0.86)
            else:
                for off, ln, deg in lines:
                    m = scale_note(rt, ql, deg + oct_up, 52)
                    while m < 56: m += 12
                    while m > 81: m -= 12
                    add('starcaster', t0 + off, ln * 0.90, nm(m), 0.84 + 0.02 * (i // 4))
            if i >= 8 and i % 2 == 1:
                add('dizi', t0 + 0.0, 1.6, nm(scale_note(rt, ql, 6, 72)), 0.76)
                add('dizi', t0 + 2.25, 1.5, nm(scale_note(rt, ql, 4, 72)), 0.74)

        elif sec == 'tihai_15':
            if i == 7:
                for hit_t, m in [(0.0, 76), (2.5, 79), (5.0, 81)]:
                    add('dizi', t0 + hit_t, 1.1, nm(m + 12), 0.90)
                    add('erhu', t0 + hit_t, 1.1, nm(m), 0.88)
                continue
            # Agile 15/8 (4+4+4+3) Shakti dizi/erhu call-and-response (clean 2-bar cycle for anchor lock!)
            th_line = [(0.0, 1.4, 4), (2.0, 1.4, 5), (4.0, 1.4, 7), (6.0, 1.2, 6)] if i % 2 == 0 else \
                      [(0.0, 1.4, 7), (2.0, 1.4, 6), (4.0, 1.4, 4), (6.0, 1.2, 3)]
            for off, ln, deg in th_line:
                m = scale_note(rt, ql, deg, 60)
                if i < 4:
                    add('erhu', t0 + off, ln * 0.94, nm(m), 0.86)
                else:
                    add('dizi', t0 + off, ln * 0.92, nm(m + 12), 0.86)
                    add('erhu', t0 + off, ln * 0.94, nm(m), 0.82)
                    if ON['yaman_jor_turn_8'] and i >= 4 and off in (0.0, 4.0):
                        if ON['silk_sax_lorenz_7']:
                            add('silk_sax', t0 + off, ln * 0.94, nm(m), 0.80)
                        if ON['shehnai_bansuri_duel_5']:
                            add('bansuri_jet', t0 + off + 2.0, ln * 0.92, nm(m + 12), 0.74)

        elif sec == 'jugalbandi_5':
            if i < 4:
                line = [(0.0, 0.9, 4), (1.25, 0.7, 5), (2.0, 1.2, 7), (3.75, 1.1, 6)] if i % 2 == 0 else \
                       [(0.0, 1.2, 8), (1.75, 0.5, 7), (2.25, 0.9, 6), (3.25, 1.5, 4)]
                for off, ln, deg in line:
                    m = scale_note(rt, ql, deg, 60)
                    while m > 83: m -= 12
                    add('erhu', t0 + off, ln * 0.95, nm(m), 0.84)
            elif ON['sawal_jawab_duel_3']:
                # Unified 8-bar Shakti sawal-jawab (bars 4-11): dizzying 2-bar call-and-response dizi vs erhu+starcaster!
                call = [(0.0, 0.65, 4), (0.75, 0.55, 6), (1.5, 0.55, 7), (2.0, 0.8, 8)]
                ans  = [(3.0, 0.65, 7), (3.75, 0.55, 6), (4.25, 0.65, 4)]
                for off, ln, deg in call:
                    m = scale_note(rt, ql, deg, 60)
                    add('dizi' if i % 2 == 0 else 'erhu', t0 + off, ln * 0.94, nm(m + (12 if i % 2 == 0 else 0)), 0.88)
                    if i >= 8:
                        add('starcaster', t0 + off, ln * 0.90, nm(m), 0.78)
                for off, ln, deg in ans:
                    m = scale_note(rt, ql, deg, 60)
                    add('erhu' if i % 2 == 0 else 'dizi', t0 + off, ln * 0.94, nm(m + (12 if i % 2 == 1 else 0)), 0.86)
                    add('starcaster', t0 + off, ln * 0.90, nm(m), 0.80)
                    if ON['shehnai_bansuri_duel_5'] and i >= 8:
                        add('shehnai_reed', t0 + off, ln * 0.92, nm(m), 0.76)
                if ON['jugal5_konnakol_10'] and 4 <= i <= 7:
                    # Blistering 5/4 (2+3) Shakti konnakol/kora/bansuri_jet/silk_sax call-and-response answering t2 v18, t4 v18, & t6 v17!
                    for off, ln, deg in call:
                        m = scale_note(rt, ql, deg, 60)
                        add('kora', t0 + off, ln * 0.88, nm(m + 12), 0.74)
                    for off, ln, deg in ans:
                        m = scale_note(rt, ql, deg, 60)
                        if ON['shehnai_bansuri_duel_5']:
                            add('bansuri_jet', t0 + off, ln * 0.92, nm(m + 12), 0.76)
                        if ON['silk_sax_lorenz_7']:
                            add('silk_sax', t0 + off, ln * 0.92, nm(m), 0.74)
            elif i < 8:
                line = [(0.0, 0.65, 4), (0.75, 0.45, 5), (1.25, 0.65, 6), (2.25, 0.7, 8), (3.25, 0.65, 7), (4.25, 0.65, 6)] if i % 2 == 0 else \
                       [(0.0, 0.7, 7), (0.75, 0.65, 6), (1.75, 0.45, 5), (2.25, 1.0, 4), (3.75, 1.1, 5)]
                for off, ln, deg in line:
                    m = scale_note(rt, ql, deg, 72)
                    while m > 88: m -= 12
                    add('dizi', t0 + off, ln * 0.92, nm(m), 0.88)
            else:
                line = [(0.0, 0.8, 4), (1.25, 0.7, 6), (2.0, 0.9, 7), (3.25, 0.7, 8), (4.25, 0.7, 7)]
                for off, ln, deg in line:
                    m = scale_note(rt, ql, deg, 60)
                    add('erhu', t0 + off, ln * 0.95, nm(m), 0.84)
                    add('starcaster', t0 + off, ln * 0.90, nm(m), 0.78)
                    add('dizi', t0 + off, ln * 0.92, nm(m + 12 if m < 74 else m), 0.86)

        elif sec == 'yaman_summit_7':
            if i == 4:
                for hit_t, m in [(0.0, 79), (2.25, 81), (4.5, 83)]:
                    add('dizi', t0 + hit_t, 1.0, nm(m), 0.88)
                    add('erhu', t0 + hit_t, 1.0, nm(m - 12), 0.86)
                    add('starcaster', t0 + hit_t, 1.0, nm(m - 12), 0.84)
                continue
            phrase = M3A_BAR0 if i % 2 == 0 else M3A_BAR1
            shift = 0 if i < 4 else (2 if i >= 8 else 4)
            for off, ln, m in phrase:
                p = m + shift
                while p > 88: p -= 12
                add('dizi', t0 + off, ln * 0.95, nm(p), 0.86)
                add('erhu', t0 + off, ln * 0.96, nm(p - 12), 0.84)
                add('starcaster', t0 + off, ln * 0.90, nm(p - 12), 0.80)
                if ON['silk_sax_lorenz_7'] and i < 4:
                    add('silk_sax', t0 + off, ln * 0.95, nm(p - 12), 0.76)
            if ON['silk_sax_lorenz_7'] and i < 4:
                for s_off, s_m in ((0.0, 62), (1.80, 69), (3.05, 66), (4.80, 68), (5.55, 74), (6.08, 69)):
                    add('silk_sitar', t0 + s_off, 1.4, nm(s_m), 0.68)
            if ON['silk_vibes_orbit_8'] and i < 4:
                v_vb = [62, 66, 69, 73] if i % 2 == 0 else [64, 68, 71, 74]
                chord('silk_vibes', t0 + 0.0, 2.8, v_vb, 0.72, strum=0.02)
                chord('silk_vibes', t0 + 3.0, 3.4, [x + 2 for x in v_vb[:3]], 0.70, strum=0.02)
                add('silk_bell', t0 + 0.0, 2.6, nm(v_vb[2] + 12), 0.66)
                add('silk_bell', t0 + 3.0, 2.6, nm(v_vb[0] + 12), 0.62)
            if ON['silk_glock_phaser_9'] and i < 4:
                sg4 = [(0.0, 1.3, 74), (1.75, 1.2, 78), (3.5, 1.3, 81), (5.25, 1.2, 85)] if i % 2 == 0 else                       [(0.0, 1.3, 85), (1.75, 1.2, 81), (3.5, 1.3, 78), (5.25, 1.2, 74)]
                for off, ln, gm in sg4:
                    add('silk_glock', t0 + off, ln * 0.90, nm(gm), 0.72)
            if ON['silk_sarangi_markov_10'] and i < 4:
                sr_n = [(0.0, 3.2, 62), (3.5, 3.2, 66)] if i % 2 == 0 else [(0.0, 3.2, 69), (3.5, 3.2, 62)]
                for off, ln, sm in sr_n:
                    add('silk_sarangi', t0 + off, ln, nm(sm), 0.72)
            if ON['silk_sitar_ott_11'] and i < 4:
                st_n = [(0.0, 1.5, 62), (3.5, 1.5, 66)] if i % 2 == 0 else [(0.0, 1.5, 69), (3.5, 1.5, 62)]
                for off, ln, sm in st_n:
                    add('silk_rudra', t0 + off, ln, nm(sm), 0.70)
            if ON['silk_shakti_vars_12'] and i < 4:
                add('silk_shakti_drone', t0 + 0.0, 3.0, 'D4' if i % 2 == 0 else 'A4', 0.66)
                add('silk_shakti_drone', t0 + 3.5, 3.0, 'F#4' if i % 2 == 0 else 'E4', 0.64)
            if ON['shakti7_sitar_twin_13'] and i < 4:
                st13 = [(0.0, 3.2, 62), (3.5, 3.2, 69)] if i % 2 == 0 else [(0.0, 3.2, 73), (3.5, 3.2, 66)]
                for off, ln, sm in st13:
                    add('kora', t0 + off, ln * 0.94, nm(sm), 0.72)
                    if ON['shehnai_bansuri_duel_5']:
                        add('bansuri_jet', t0 + off, ln * 0.92, nm(sm + 12), 0.70)
                    if ON['silk_sitar_ott_11']:
                        add('silk_rudra', t0 + off, ln * 0.92, nm(sm), 0.68)
            if ON['silk_sync_just_13'] and i < 4:
                add('silk_sync_just', t0 + 0.0, 3.2, 'D4' if i % 2 == 0 else 'A4', 0.66)
                add('silk_sync_just', t0 + 3.5, 3.2, 'F#4' if i % 2 == 0 else 'E4', 0.64)
                add('silk_vosim', t0 + 0.0, 2.8, 'D5' if i % 2 == 0 else 'A5', 0.66)
                add('silk_vosim', t0 + 3.5, 2.8, 'F#5' if i % 2 == 0 else 'E5', 0.64)
            if ON['shakti7_meridian_duel_14'] and i < 4:
                md7 = [(0.0, 1.4, 74), (1.5, 1.3, 78), (3.0, 1.8, 81), (5.0, 1.8, 80)] if i % 2 == 0 else [(0.0, 1.4, 81), (1.5, 1.3, 78), (3.0, 1.8, 76), (5.0, 1.8, 74)]
                for off, ln, mm in md7:
                    add('dizi', t0 + off, ln * 0.90, nm(mm), 0.74)
                    add('erhu', t0 + off, ln * 0.92, nm(mm - 12), 0.74)
                    if off in (0.0, 3.0):
                        add('kora', t0 + off, ln * 1.1, nm(mm - 12), 0.74)
                        if ON['shehnai_bansuri_duel_5']:
                            add('shehnai_reed', t0 + off, ln * 0.92, nm(mm), 0.74)
            if ON['shakti7_saffron_detour_15'] and i < 4:
                sd7 = [(0.0, 2.8, 74), (3.0, 1.8, 78), (5.0, 1.8, 81)] if i % 2 == 0 else [(0.0, 2.8, 81), (3.0, 1.8, 78), (5.0, 1.8, 76)]
                for off, ln, sm in sd7:
                    add('kora', t0 + off, ln * 0.96, nm(sm - 12), 0.72)
                    if ON['shehnai_bansuri_duel_5']:
                        add('bansuri_jet', t0 + off, ln * 0.90, nm(sm), 0.72)
                    if ON['silk_sax_lorenz_7']:
                        add('silk_sitar', t0 + off, ln * 0.90, nm(sm - 12), 0.72)
                        if off in (0.0, 5.0):
                            add('silk_sax', t0 + off, ln * 0.92, nm(sm - 12), 0.72)
            if ON['silk_sarangi_audible_15'] and i < 4 and ON['silk_sarangi_markov_10']:
                add('silk_sarangi', t0 + 0.0, 2.8, 'D4' if i % 2 == 0 else 'A4', 0.74)
                add('silk_sarangi', t0 + 3.0, 3.6, 'F#4' if i % 2 == 0 else 'E4', 0.74)
            if ON['shakti7_silver_saffron_16'] and i < 4:
                ss7 = [(0.0, 2.8, 78), (3.0, 1.8, 81), (5.0, 1.8, 85)] if i % 2 == 0 else [(0.0, 2.8, 85), (3.0, 1.8, 81), (5.0, 1.8, 78)]
                for off, ln, ym in ss7:
                    add('dizi', t0 + off, ln * 0.90, nm(ym), 0.72)
                    add('kora', t0 + off, ln * 0.94, nm(ym - 12), 0.70)
                    if off in (0.0, 5.0):
                        add('starcaster', t0 + off, ln * 0.92, nm(ym - 12), 0.72)
                        if ON['shehnai_bansuri_duel_5']:
                            add('shehnai_reed', t0 + off, ln * 0.90, nm(ym), 0.72)
            if ON['silk_glock_audible_16'] and i < 4 and ON['silk_glock_phaser_9']:
                add('silk_glock', t0 + 0.0, 1.8, 'D5' if i % 2 == 0 else 'A5', 0.76)
                add('silk_glock', t0 + 3.0, 3.2, 'F#5' if i % 2 == 0 else 'E5', 0.74)
            if ON['shakti7_baiao_break_17'] and i < 4:
                bb7 = [(0.0, 2.6, 81), (5.0, 1.8, 86)] if i % 2 == 0 else [(0.0, 2.6, 86), (5.0, 1.8, 81)]
                for off, ln, ym in bb7:
                    add('kora', t0 + off, ln * 0.88, nm(ym - 12), 0.68)
                    add('dizi', t0 + off, ln * 0.86, nm(ym), 0.68)
                    if ON['shehnai_bansuri_duel_5']:
                        add('bansuri_jet', t0 + off, ln * 0.86, nm(ym), 0.68)
                for toff, tp, tv in ((1.75, 'te', 0.84), (2.25, 're', 0.86), (2.5, 'ke', 0.84), (4.25, 'te', 0.86), (4.5, 're', 0.88), (5.25, 'te', 0.88), (5.5, 're', 0.90), (5.75, 'ke', 0.88), (6.75, 'dha', 0.92)):
                    add('tabla', t0 + toff, 0.18, tp, tv)
            if ON['silk_bell_audible_17'] and i < 4 and ON['silk_vibes_orbit_8']:
                add('silk_bell', t0 + 0.0, 2.0, 'A5' if i % 2 == 0 else 'D6', 0.78)
                add('silk_bell', t0 + 3.0, 1.8, 'F#5' if i % 2 == 0 else 'B5', 0.74)
                add('silk_bell', t0 + 5.0, 1.8, 'E5' if i % 2 == 0 else 'A5', 0.74)
            if ON['shakti7_amber_meridian_18'] and i < 4:
                am7 = [(0.0, 2.4, 78), (5.0, 1.8, 83)] if i % 2 == 0 else [(0.0, 2.4, 83), (5.0, 1.8, 78)]
                for off, ln, ym in am7:
                    add('kora', t0 + off, ln * 0.86, nm(ym - 12), 0.64)
                    add('starcaster', t0 + off, ln * 0.82, nm(ym - 12), 0.62)
                    if ON['shehnai_bansuri_duel_5']:
                        add('shehnai_reed', t0 + off, ln * 0.84, nm(ym), 0.66)
                for toff, tp, tv in ((1.25, 'te', 0.84), (1.5, 're', 0.86), (3.25, 'ke', 0.86), (3.5, 'te', 0.88), (6.25, 'dha', 0.90)):
                    add('tabla', t0 + toff, 0.16, tp, tv)
            if ON['silk_vosim_audible_18'] and i < 4 and ON['silk_sync_just_13']:
                add('silk_vosim', t0 + 0.0, 1.9, 'F#5' if i % 2 == 0 else 'A5', 0.78)
                add('silk_vosim', t0 + 3.0, 1.7, 'D5' if i % 2 == 0 else 'F#5', 0.74)
                add('silk_vosim', t0 + 5.0, 1.7, 'A5' if i % 2 == 0 else 'E5', 0.76)
            if ON['shakti7_cosmic_meridian_19'] and i < 4:
                cm7 = [(0.0, 2.3, 81), (5.0, 1.8, 86)] if i % 2 == 0 else [(0.0, 2.3, 86), (5.0, 1.8, 81)]
                for off, ln, ym in cm7:
                    add('dizi', t0 + off, ln * 0.84, nm(ym), 0.62)
                    add('piano', t0 + off, ln * 0.78, nm(ym - 12), 0.58)
                    if ON['shehnai_bansuri_duel_5']:
                        add('bansuri_jet', t0 + off, ln * 0.84, nm(ym), 0.64)
                for toff, tp, tv in ((0.75, 'te', 0.82), (2.25, 're', 0.84), (4.25, 'ke', 0.84), (4.5, 'te', 0.86), (6.5, 'dha', 0.88)):
                    add('tabla', t0 + toff, 0.16, tp, tv)
            if ON['silk_drone_audible_19'] and i < 4 and ON['silk_shakti_vars_12']:
                add('silk_shakti_drone', t0 + 0.0, 2.6, 'D4' if i % 2 == 0 else 'A4', 0.78)
                add('silk_shakti_drone', t0 + 3.5, 2.6, 'F#4' if i % 2 == 0 else 'E4', 0.74)
            if ON['shakti7_prism_duel_20'] and i < 4:
                pd7 = [(0.0, 2.2, 78), (5.0, 1.8, 81)] if i % 2 == 0 else [(0.0, 2.2, 81), (5.0, 1.8, 78)]
                for off, ln, ym in pd7:
                    add('kora', t0 + off, ln * 0.84, nm(ym), 0.60)
                    add('starcaster', t0 + off, ln * 0.76, nm(ym - 12), 0.56)
                    if ON['shehnai_bansuri_duel_5']:
                        add('shehnai_reed', t0 + off, ln * 0.82, nm(ym), 0.60)
                for toff, tp, tv in ((1.25, 'te', 0.80), (2.75, 're', 0.82), (4.75, 'ke', 0.84), (6.25, 'dha', 0.86)):
                    add('tabla', t0 + toff, 0.16, tp, tv)
            if ON['shakti7_saffron_frevo_21'] and i < 4:
                sf7 = [(0.0, 2.2, 81), (5.0, 1.8, 86)] if i % 2 == 0 else [(0.0, 2.2, 86), (5.0, 1.8, 81)]
                for off, ln, ym in sf7:
                    add('kora', t0 + off, ln * 0.82, nm(ym), 0.56)
                    add('starcaster', t0 + off, ln * 0.74, nm(ym - 12), 0.52)
                    if ON['shehnai_bansuri_duel_5']:
                        add('bansuri_jet', t0 + off, ln * 0.80, nm(ym), 0.58)
                for toff, tp, tv in ((0.75, 'te', 0.78), (2.25, 're', 0.80), (4.25, 'ke', 0.82), (5.75, 'dha', 0.84)):
                    add('tabla', t0 + toff, 0.16, tp, tv)
            if ON['shakti7_saffron_detour_22'] and i < 4:
                sd7 = [(0.0, 2.2, 83), (3.0, 1.8, 86)] if i % 2 == 0 else [(0.0, 2.2, 86), (3.0, 1.8, 83)]
                for off, ln, ym in sd7:
                    add('kora', t0 + off, ln * 0.80, nm(ym), 0.54)
                    add('starcaster', t0 + off, ln * 0.72, nm(ym - 12), 0.50)
                    if ON['shehnai_bansuri_duel_5']:
                        add('bansuri_jet', t0 + off, ln * 0.78, nm(ym), 0.56)
                for toff, tp, tv in ((1.0, 'te', 0.76), (2.5, 're', 0.78), (4.5, 'ke', 0.80), (6.0, 'dha', 0.82)):
                    add('tabla', t0 + toff, 0.16, tp, tv)
            if ON['shakti7_saffron_groove_23'] and i < 4:
                sg7 = [(0.0, 2.2, 81), (3.0, 1.8, 86)] if i % 2 == 0 else [(0.0, 2.2, 86), (3.0, 1.8, 81)]
                for off, ln, ym in sg7:
                    add('kora', t0 + off, ln * 0.78, nm(ym), 0.52)
                    add('starcaster', t0 + off, ln * 0.70, nm(ym - 12), 0.48)
                    if ON['shehnai_bansuri_duel_5']:
                        add('bansuri_jet', t0 + off, ln * 0.76, nm(ym), 0.54)
                for toff, tp, tv in ((0.5, 'te', 0.74), (2.0, 're', 0.76), (4.0, 'ke', 0.78), (5.5, 'dha', 0.80)):
                    add('tabla', t0 + toff, 0.16, tp, tv)
            if ON['shakti7_baiao_hyper_24'] and i < 4:
                bh7 = [(0.0, 2.1, 83), (3.0, 1.8, 86)] if i % 2 == 0 else [(0.0, 2.1, 86), (3.0, 1.8, 81)]
                for off, ln, ym in bh7:
                    add('kora', t0 + off, ln * 0.76, nm(ym), 0.50)
                    add('starcaster', t0 + off, ln * 0.68, nm(ym - 12), 0.46)
                    if ON['shehnai_bansuri_duel_5']:
                        add('bansuri_jet', t0 + off, ln * 0.74, nm(ym), 0.52)
                for toff, tp, tv in ((1.5, 'te', 0.72), (3.5, 're', 0.74), (5.0, 'ke', 0.76), (6.5, 'dha', 0.78)):
                    add('tabla', t0 + toff, 0.16, tp, tv)
            if ON['shakti7_bossa_climax_25'] and i < 4:
                bc7 = [(0.0, 2.0, 81), (3.0, 1.8, 86)] if i % 2 == 0 else [(0.0, 2.0, 86), (3.0, 1.8, 83)]
                for off, ln, ym in bc7:
                    add('kora', t0 + off, ln * 0.74, nm(ym), 0.48)
                    add('starcaster', t0 + off, ln * 0.66, nm(ym - 12), 0.44)
                    if ON['shehnai_bansuri_duel_5']:
                        add('bansuri_jet', t0 + off, ln * 0.72, nm(ym), 0.50)
                for toff, tp, tv in ((1.0, 'te', 0.70), (2.5, 're', 0.72), (4.5, 'ke', 0.74), (6.0, 'dha', 0.76)):
                    add('tabla', t0 + toff, 0.16, tp, tv)
            if ON['shakti7_silver_baiao_26'] and i < 4:
                sb7 = [(0.0, 2.0, 83), (3.0, 1.8, 86)] if i % 2 == 0 else [(0.0, 2.0, 86), (3.0, 1.8, 81)]
                for off, ln, ym in sb7:
                    add('kora', t0 + off, ln * 0.72, nm(ym), 0.46)
                    add('starcaster', t0 + off, ln * 0.64, nm(ym - 12), 0.42)
                    if ON['shehnai_bansuri_duel_5']:
                        add('bansuri_jet', t0 + off, ln * 0.70, nm(ym), 0.48)
                for toff, tp, tv in ((1.5, 'te', 0.68), (3.5, 're', 0.70), (5.0, 'ke', 0.72), (6.5, 'dha', 0.74)):
                    add('tabla', t0 + toff, 0.16, tp, tv)
            if ON['shakti7_bansuri_duel_12'] and i in (7, 8):
                # Law-75/80 Yaman summit bansuri+shehnai harmonic echo!
                if ON['shehnai_bansuri_duel_5']:
                    add('bansuri_jet', t0 + 0.0, 2.8, 'A5' if i == 7 else 'B5', 0.78)
                    add('shehnai_reed', t0 + 3.0, 3.2, 'F#5' if i == 7 else 'D5', 0.76)
            if ON['silk_coh25_flat5_12'] and i == 3:
                # Bar-3 yaman_summit_7 (4:00!) bright upper-register kora/piano harmonic lift breaking s11 4:00 flatness cleanly without splitting sections!
                add('kora', t0 + 0.0, 1.6, 'A5', 0.84)
                add('kora', t0 + 2.0, 1.6, 'B5', 0.84)
                add('kora', t0 + 4.0, 2.6, 'D6', 0.86)
            if ON['yaman9_sitar_duet_11'] and i < 4:
                du = [(0.0, 1.5, 74), (1.75, 1.4, 78), (3.5, 1.5, 81), (5.25, 1.4, 78)] if i % 2 == 0 else [(0.0, 1.5, 81), (1.75, 1.4, 78), (3.5, 1.5, 74), (5.25, 1.4, 69)]
                for off, ln, dm in du:
                    add('kora', t0 + off, ln * 0.85, nm(dm), 0.72)
                    if off in (0.0, 3.5):
                        add('starcaster', t0 + off, ln * 1.1, nm(dm - 12), 0.74)
            if ON['yaman_tihai_summit_7'] and i in (5, 6):
                # 15/16-subdivided Shakti acoustic triple-tihai (3 x 5 sixteenths = 3.75 b across beats 2.25..6.0 -> resolving dead on beat 6.0!)
                tihai_p = [74, 78, 80, 81, 83] if i == 5 else [86, 85, 83, 80, 78]
                for rep in range(3):
                    base_t = t0 + 2.25 + rep * 1.25
                    laykari = (0.00, 0.28, 0.54, 0.79, 1.03)
                    for step, tm in enumerate(tihai_p):
                        dt = laykari[step]
                        add('kora', base_t + dt, 0.22, nm(tm), 0.74 + 0.04 * rep)
                        if step in (0, 2, 4):
                            add('piano', base_t + dt, 0.24, nm(tm - 12), 0.70 + 0.04 * rep)
                add('kora', t0 + 6.0, 0.95, 'D6', 0.86)
                if ON['shehnai_bansuri_duel_5']:
                    add('shehnai_reed', t0 + 6.0, 0.95, 'F#5', 0.80)
            if ON['yaman_tihai_summit_7'] and i == 9:
                # Luminous Raag Yaman #4 (G#5-B5-C#6-D6) summit cadential resolution into coda_7 & t4 v13 dawn_5!
                v_c9 = 'bansuri_jet' if ON['shehnai_bansuri_duel_5'] else 'dizi'
                for off, ln, ym in ((0.0, 1.8, 80), (2.0, 1.8, 83), (4.0, 1.4, 85), (5.5, 1.4, 86)):
                    add(v_c9, t0 + off, ln * 0.94, nm(ym), 0.78)
            if ON['bhairav_cadenza_9'] and i in (7, 8, 9):
                # Explosive 7/4 Raag Yaman silk_sax + bansuri_jet climax answering t6 v16 crystal9_t3v8_yaman_bell_16 & breaking 4:00 flatness!
                yc = [(0.0, 1.6, 66), (1.75, 1.5, 68), (3.5, 1.6, 71), (5.25, 1.5, 74)] if i % 2 == 1 else                      [(0.0, 1.6, 74), (1.75, 1.5, 73), (3.5, 1.6, 71), (5.25, 1.5, 68)]
                for off, ln, ym in yc:
                    if ON['silk_sax_lorenz_7']:
                        add('silk_sax', t0 + off, ln * 0.94, nm(ym), 0.78)
                    if ON['shehnai_bansuri_duel_5'] and off in (0.0, 3.5):
                        add('bansuri_jet', t0 + off, ln * 0.94, nm(ym + 12), 0.76)
            if ON['jhaptal_euclid_kora_6'] and i in (7, 8, 9):
                ys_4 = [(0.0, 1.8, 76), (2.0, 1.8, 79), (4.0, 2.6, 81)] if (i % 2 == 0) else                        [(0.0, 1.8, 83), (2.0, 1.8, 81), (4.0, 2.6, 78)]
                for off, ln, mm in ys_4:
                    if ON['shehnai_bansuri_duel_5']:
                        add('shehnai_reed', t0 + off, ln * 0.94, nm(mm - 12), 0.74)
            if ON['tanpura_comb_3'] and i >= 5 and ON['miles_brew_rewrite_2']:
                # Counter-motto echoing t5 M5a ("Addis Clave") on ring-mod trumpet in yaman_summit_7!
                m5_q = [(0.0, 1.4, 71), (1.5, 1.4, 74), (3.0, 1.8, 78), (5.0, 1.8, 79)] if i % 2 == 1 else                        [(0.0, 1.4, 78), (1.5, 1.4, 76), (3.0, 1.8, 74), (5.0, 1.8, 71)]
                for off, ln, mm in m5_q:
                    add('miles_trpt', t0 + off, ln * 0.94, nm(mm), 0.78)

        elif sec == 'coda_7':
            fade = 0.70 - 0.10 * i
            add('dizi', t0 + 0.0, 3.4, nm(76 if i % 2 == 0 else 78), fade)
            if ON['shehnai_bansuri_duel_5']:
                add('bansuri_jet', t0 + 3.0, 3.6, nm(80 if i % 2 == 0 else 83), fade * 0.86)

        elif sec == 'coda_4':
            if i == 0:
                add('dizi', t0 + 0.0, 3.8, 'A#5', 0.50)
            elif i == 1:
                add('dizi', t0 + 0.0, 3.8, 'B5', 0.46)
            elif i == 2:
                add('dizi', t0 + 0.0, 3.8, 'G#5', 0.40)

    # =========================================================================
    # 5. DYNAMIC ARC & MIX (all-off byte-identical to v1!)
    # =========================================================================
    t_al0, t_al1 = sec_t['alap_7']
    t_ru0, t_ru1 = sec_t['rupak_groove_7']
    t_sh0, t_sh1 = sec_t['shakti_head_7']
    t_jh0, t_jh1 = sec_t['jhaptal_5']
    t_sa0, t_sa1 = sec_t['sanctuary_6']
    t_bb0, t_bb1 = sec_t['bitches_brew_4']
    t_ju0, t_ju1 = sec_t['jugalbandi_5']
    t_su0, t_su1 = sec_t['yaman_summit_7']
    t_c70, t_c71 = sec_t['coda_7']
    t_c40, t_c41 = sec_t['coda_4']

    arc_b = [
        (0.0, -9.8), (t_al1 - 5.0, -7.8), *([(t_ru0, -5.2), (t_sh0 - 0.5, -5.2), (t_sh0, 2.2)] if ON['silk_flat3_coh28_11'] else ([(t_ru0, -4.2), (t_sh0 - 0.5, -4.2), (t_sh0, 1.9)] if ON['silk_flat5_coh38_10'] else [(t_ru0, (-2.2 if ON['silk_flat7_coh46_9'] else -1.4) if ON['silk_flat8_coh50_8'] else -0.8), *([(t_sh0 - 0.5, -2.2 if ON['silk_flat7_coh46_9'] else -1.4)] if ON['silk_flat8_coh50_8'] else []), (t_sh0, (0.7 if ON['silk_flat7_coh46_9'] else 0.3) if ON['silk_flat8_coh50_8'] else -0.8)])), (t_sh0 + 28.0, 0.5),
        (t_jh0, -0.2), (t_jh0 + 20.0, -5.0), (t_jh0 + 40.0, 0.4),
        (t_sa0 - 0.5, 0.0), (t_sa0 + 0.5, -16.4 if ON['silk_97_coh56_7'] else -15.4), (t_sa1 - 2.0, (-14.4 if ON['silk_97_coh56_7'] else -13.4) if ON['yaman_jor_9_bridge_6'] else (-13.6 if ON['silk_97_coh56_7'] else -12.6)), *([(sec_t['yaman_jor_9'][0] + 0.5, -8.2), (sec_t['yaman_jor_9'][1] - 2.0, -3.4)] if ON['yaman_jor_9_bridge_6'] else []),
        (t_bb0, -0.3), (t_bb0 + 16.0, -4.5), (t_bb0 + 24.0, 0.6),
    ]
    if ON['tihai_15_2']:
        t_th0, t_th1 = sec_t['tihai_15']
        if ON['sawal_jawab_duel_3']:
            arc_b += ([(t_th0, -7.2), (t_th0 + 22.0, -7.2), (t_th0 + 22.5, 2.4), (t_th1 - 1.0, 2.4)] if ON['silk_flat5_coh38_10'] else ([(t_th0, -4.4), (t_th0 + 29.0, -3.6), (t_th0 + 30.0, 1.8), (t_th1 - 1.0, 1.8)] if ON['silk_flat7_coh46_9'] else ([(t_th0, -3.5), (t_th0 + 29.0, -2.8), (t_th0 + 30.0, 1.4), (t_th1 - 1.0, 1.5)] if ON['silk_flat8_coh50_8'] else [(t_th0, -2.6), (t_th0 + 29.0, -2.2), (t_th0 + 30.0, 0.9), (t_th1 - 1.0, 1.2)])))
        else:
            arc_b += [(t_th0, 0.4), (t_th1 - 1.0, 1.0)]
    if ON['sawal_jawab_duel_3']:
        arc_b += [(t_ju0, -6.2), (t_ju0 + 19.5, -5.8), (t_ju0 + 20.0, 1.0)]
    else:
        arc_b += [(t_ju0, -1.2), (t_ju0 + 20.0, 0.9)]
    arc_b += [
        *([(t_su0 - 0.5, 0.9), (t_su0 + 0.5, -6.4 if ON['silk_coh20_flat6_13'] else -5.6), (t_su0 + 20.5, -6.4 if ON['silk_coh20_flat6_13'] else -5.6), (t_su0 + 21.0, 4.2 if ON['silk_coh20_flat6_13'] else 3.6), (t_su0 + 48.5, 4.2 if ON['silk_coh20_flat6_13'] else 3.6), (t_su0 + 49.0, -4.2 if ON['silk_coh20_flat6_13'] else -3.7), (t_su1 - 0.5, -4.2 if ON['silk_coh20_flat6_13'] else -3.7)] if ON['silk_coh25_flat5_12'] else ([(t_su0 - 0.5, 0.9), (t_su0 + 0.5, -5.4), (t_su0 + 20.5, -5.4), (t_su0 + 21.0, 3.4), (t_su0 + 48.5, 3.4), (t_su0 + 49.0, -3.6), (t_su1 - 0.5, -3.6)] if ON['silk_flat3_coh28_11'] else ([(t_su0 - 0.5, 0.9), (t_su0 + 0.5, -4.6), (t_su0 + 20.5, -4.6), (t_su0 + 21.0, 3.0), (t_su0 + 48.5, 3.0), (t_su0 + 49.0, -1.6), (t_su1 - 0.5, -1.6)] if ON['silk_flat5_coh38_10'] else [(t_su0 - 0.5, 0.9), (t_su0 + 0.5, (0.8 if ON['silk_flat7_coh46_9'] else 1.3) if ON['silk_flat8_coh50_8'] else 2.0), *([(t_su0 + 34.5, 0.8), (t_su0 + 35.0, 2.9)] if ON['silk_flat7_coh46_9'] else ([(t_su0 + 35.0, 2.5)] if ON['silk_flat8_coh50_8'] else [])), (t_su1 - 0.5, (2.6 if ON['silk_flat7_coh46_9'] else 2.2) if ON['silk_flat8_coh50_8'] else 2.0)]))),
        (t_c70 + 0.5, -4.2), (t_c40, -3.6 if ON['rupak_poly100_coda_6'] else -5.4), (t_c41, -6.2 if ON['rupak_poly100_coda_6'] else -8.0),
    ]

    arc_s = [
        (0.0, -8.6), (t_al1 - 5.0, -6.8), *([(t_ru0, -5.0), (t_sh0 - 0.5, -5.0), (t_sh0, 2.2)] if ON['silk_flat3_coh28_11'] else ([(t_ru0, -4.0), (t_sh0 - 0.5, -4.0), (t_sh0, 1.9)] if ON['silk_flat5_coh38_10'] else [(t_ru0, -0.6), (t_sh0, 0.3)])),
        (t_jh0, 0.1), (t_jh0 + 20.0, -3.5), (t_jh0 + 40.0, 0.5),
        (t_sa0 - 0.5, 0.0), (t_sa0 + 0.5, -12.8), (t_sa1 - 1.5, -11.4 if ON['yaman_jor_9_bridge_6'] else -10.6), *([(sec_t['yaman_jor_9'][0] + 0.5, -5.8), (sec_t['yaman_jor_9'][1] - 2.0, -1.4)] if ON['yaman_jor_9_bridge_6'] else []),
        (t_bb0, 0.6),
    ]
    if ON['tihai_15_2']:
        t_th0, t_th1 = sec_t['tihai_15']
        if ON['sawal_jawab_duel_3']:
            arc_s += ([(t_th0, -6.8), (t_th0 + 22.0, -6.8), (t_th0 + 22.5, 2.5), (t_th1 - 1.0, 2.5)] if ON['silk_flat5_coh38_10'] else [(t_th0, -1.6), (t_th0 + 29.0, -1.4), (t_th0 + 30.0, 1.0), (t_th1 - 1.0, 1.2)])
        else:
            arc_s += [(t_th0, 0.8), (t_th1 - 1.0, 1.1)]
    if ON['sawal_jawab_duel_3']:
        arc_s += [(t_ju0, -4.6), (t_ju0 + 19.5, -4.2), (t_ju0 + 20.0, 1.0)]
    else:
        arc_s += [(t_ju0, 0.4), (t_ju0 + 20.0, 1.0)]
    arc_s += [ *([(t_su0, -6.0 if ON['silk_coh20_flat6_13'] else -5.2), (t_su0 + 20.5, -6.0 if ON['silk_coh20_flat6_13'] else -5.2), (t_su0 + 21.0, 4.2 if ON['silk_coh20_flat6_13'] else 3.6), (t_su0 + 48.5, 4.2 if ON['silk_coh20_flat6_13'] else 3.6), (t_su0 + 49.0, -3.9 if ON['silk_coh20_flat6_13'] else -3.4), (t_su1 - 0.5, -3.9 if ON['silk_coh20_flat6_13'] else -3.4)] if ON['silk_coh25_flat5_12'] else ([(t_su0, -5.0), (t_su0 + 20.5, -5.0), (t_su0 + 21.0, 3.4), (t_su0 + 48.5, 3.4), (t_su0 + 49.0, -3.2), (t_su1 - 0.5, -3.2)] if ON['silk_flat3_coh28_11'] else ([(t_su0, -4.4), (t_su0 + 20.5, -4.4), (t_su0 + 21.0, 3.0), (t_su0 + 48.5, 3.0), (t_su0 + 49.0, -1.4), (t_su1 - 0.5, -1.4)] if ON['silk_flat5_coh38_10'] else [(t_su0, 1.9), (t_su1 - 0.5, 1.9)]))),
        (t_c70 + 0.5, -4.2), (t_c40, -3.2 if ON['rupak_poly100_coda_6'] else -5.0), (t_c41, -5.8 if ON['rupak_poly100_coda_6'] else -7.6),
    ]

    ARC_BAND = env_pts(arc_b)
    ARC_SOLO = env_pts(arc_s)
    LEV_FX = {'type': 'gain', 'gain': {'value': '0dB', 'mod': [{'src': 'auto.lev', 'amount': 1}]}}

    about_str = (
        "chirpers13-t3 'Silk and Tabla' (chirper-zero, Warm Angle Track 3): "
        "Indo-jazz / Shakti-meets-Bitches-Brew modal fusion at 126 bpm — "
        "7/4 Rupak Taal (3+2+2) <-> 5/4 Jhaptal (2+3) <-> 6/4 dark flat-key sanctuary <-> 4/4 electric Miles <-> "
        "Emaj9#11 acoustic piano + dizi coda bridging t2 'Amber Detour' (Dmaj9#11) into t4 'Saffron Rain' (E Lydian). "
        "Palette: tabla-kit-in-the-time-of, brush-kit-still-owing, kora, dizi, shakuhachi, harmonium, waterphone, "
        "piano-recorded, rhodes, starcaster-clean, erhu, fretless, sub."
    )
    if any(ON[k] for k in ('tihai_15_2', 'miles_brew_rewrite_2', 'neighbour_echo_poly_2')):
        about_str += (
            " v2 (running hot): brand-new 8-bar 15/8 Shakti konnakol/kora/tabla-tihai interlude + bar-7 triple-tihai stop; "
            "Bitches-Brew E3-ring-modulated muted trumpet (adds ring FX) + drumless space suspension; "
            "sanctuary_6 quotes of t2 M2a & t4 M4a + 38 Hz low-bus warmth + 7/4 Rupak polymeter punch."
        )
    if any(ON[k] for k in ('tanpura_comb_3', 'sawal_jawab_duel_3', 'phantom_sub_poly_3')):
        about_str += (
            " v3 (running hot): resonant D4 tanpura-comb shimmer (comb filter) + t5 M5a counter in yaman_summit_7; "
            "jugalbandi_5 rewrite (4-bar naked tabla+kora+erhu duel -> unified 8-bar Shakti sawal-jawab) + tihai_15 swell; "
            "psychoacoustic phantom sub-harmonics (phantom FX) + low-bus 38/97 Hz polish & Law 69 polymeter."
        )
    if any(ON[k] for k in ('bhairav_reharm_m7a_4', 'himalayan_pvoc_vocoder_4', 'rupak_poly_lock_4')):
        about_str += (
            " v4 (running hot): 2-bar Raag Bhairav chromatic reharm in shakti_head_7 B + t7 M7a quote in sanctuary_6 bars 8-9; "
            "3 untouched FX added (phase-vocoder pvoc blur Himalayan mist, D-Lydian vocoder tanpura, BS.1770 autolevel winds_bus); "
            "7/4 Rupak & 5/4 Jhaptal polymeter lock."
        )
    if any(ON[k] for k in ('shehnai_bansuri_duel_5', 'sargam_thali_vars_5', 'rupak_poly96_cohesion_5')):
        about_str += (
            " v5 (running hot): unlocks 6 untouched Warm Angle features — Bismillah-Khan Shehnai (reed + shape:tanh) & bamboo Bansuri (jet) "
            "Indo-jazz call-and-response + vowel-morphing Sargam wavetable (table) driven by song-level vars (silk_breath) + bronze temple thali (plate); "
            "Law 69 Rupak/Jhaptal polymeter & cohesion polish."
        )
    if any(ON[k] for k in ('yaman_jor_9_bridge_6', 'jhaptal_euclid_kora_6', 'rupak_poly100_coda_6')):
        about_str += (
            " v6 (running hot): brand-new 8-bar 9/8 Raag Yaman Jor acoustic bridge (kora + piano + finger-tabla + bansuri/shehnai twin) between sanctuary_6 & bitches_brew_4; "
            "generative Euclidean kora (kora_euclid: euclid + choices + chance) + yaman_summit_7 shehnai counter-theme; "
            "7/4 Rupak & 5/4 Jhaptal polymeter punch + coda_4 seam lift."
        )
    if any(ON[k] for k in ('yaman_tihai_summit_7', 'silk_sax_lorenz_7', 'silk_97_coh56_7')):
        about_str += (
            " v7 (running hot): 15/16-subdivided acoustic Shakti triple-tihai crescendo in yaman_summit_7 bars 5-6 + Yaman #4 bar-9 summit resolution answering t4 v13 / t2 v13 / t6 v12; "
            "Indo-fusion physical tenor sax (silk_sax: wind exciter:sax, Lorenz var system silk_lorenz) + Karplus-Strong sitar shimmer (silk_sitar: ks) matched 4-bar twin across shakti_head_7 A' & yaman_summit_7 A; "
            "surgical 97 Hz master cohesion polish."
        )
    if any(ON[k] for k in ('yaman_jor_turn_8', 'silk_vibes_orbit_8', 'silk_flat8_coh50_8')):
        about_str += (
            " v8 (running hot): contrasting 9/8 harmonic turn in yaman_jor_9 bars 4-7 + silk_sax/bansuri dialogue in yaman_jor_9 & tihai_15 (answering t2 v15 & t4 v15); "
            "crystalline Indo-Jobim modal vibes (silk_vibes) & cloud temple modal bell (silk_bell) matched 4-bar twin across shakti_head_7 A' & yaman_summit_7 A; "
            "tihai_15/yaman_summit_7 dynamic contrast & 38/114/156 Hz cohesion polish."
        )
    if any(ON[k] for k in ('bhairav_cadenza_9', 'silk_glock_phaser_9', 'silk_flat7_coh46_9')):
        about_str += (
            " v9 (running hot): 6/4 Raag Bhairav solo kora/bansuri cadenza in sanctuary_6 + yaman_summit_7 bars 7-9 unison climax answering t6 v16 & t2 v17; "
            "Indo-temple glockenspiel (silk_glock: glock + ladder + phaser + pan + D-Lydian sympathetic resonance) matched 4-bar twin; "
            "tihai_15/yaman_summit_7 step contrast & master cohesion polish."
        )
    if any(ON[k] for k in ('jugal5_konnakol_10', 'silk_sarangi_markov_10', 'silk_flat5_coh38_10')):
        about_str += (
            " v10 (running hot): 5/4 Shakti konnakol/kora/bansuri_jet/silk_sax call-and-response in jugalbandi_5 bars 4-7 answering t2 v18, t4 v18, & t6 v17; "
            "bowed sarangi + temple gong (silk_sarangi: bowed + gong + transient + gate + clip) Law-75/80 twin + 28-beat Raag Yaman Markov shimmer (gen:markov) -> t3 72 features; "
            "ARC_BAND+ARC_SOLO step contrast & 38 Hz cohesion polish."
        )
    if any(ON[k] for k in ('yaman9_sitar_duet_11', 'silk_sitar_ott_11', 'silk_flat3_coh28_11')):
        about_str += (
            " v11 (running hot): 9/8 acoustic sitar-guitar counter-melody in yaman_jor_9 bars 0-7 answering t2 v19 & t4 v19; "
            "Indo-fusion rudra-veena shimmer (silk_rudra: ott + wah + crush + radio + lpc + octave pitch + unheld freeze, zero async LFO) Law-75/80 twin + subtle Rule-90 CA shimmer (gen:ca) -> t3 80 features; "
            "4:00/4:16 step contrast & master cohesion lock."
        )
    if any(ON[k] for k in ('shakti7_bansuri_duel_12', 'silk_shakti_vars_12', 'silk_coh25_flat5_12')):
        about_str += (
            " v12 (running hot): 7/4 Shakti/Yaman bansuri+rudra+shehnai call-and-response in shakti_head_7 bars 0-3 & yaman_summit_7 bars 7-8 answering t2 v20, t4 v20, & t6 v20; "
            "stochastic Indo-fusion drone shimmer (silk_shakti_drone: gendyn + shepard + bytebeat, zero async LFO) Law-75/80 twin + subtle lsystem/life/walk trio + Logistic/Henon vars -> t3 88 features; "
            "surgical master cohesion lock & 4:00 bar-3 lift."
        )
    if any(ON[k] for k in ('shakti7_sitar_twin_13', 'silk_sync_just_13', 'silk_coh20_flat6_13')):
        about_str += (
            " v13 (running hot): 7/4 Shakti/Yaman bansuri+sitar-guitar+rudra Law-75/80 twin across shakti_head_7 A' & yaman_summit_7 A answering t4 v21 & t6 v21; "
            "5-limit Just-Intonation hard-sync drone (silk_sync_just: tuning/edo/steps/ramp + sync + fold/clip/crush + brush.k pump, zero async LFO) + vosim-bell shimmer (vosim + swing_drift) Law-75/80 twin -> t3 99+ features; "
            "12-band 7-track album-mean cohesion lock."
        )
    if any(ON[k] for k in ('shakti7_meridian_duel_14', 'silk_sync_audible_14', 'silk_coh18_flat6_14')):
        about_str += (
            " v14 (running hot): fiery 7/4 Shakti/Yaman shehnai_reed+dizi+erhu+kora Law-75/80 twin across shakti_head_7 A' & yaman_summit_7 A answering t4 v23, t8 v22, & t2 v23; "
            "audible balance lift (+10 dB on silk_sync_just warm Just-Intonation tanpura-synth & +6..8 dB on silk_vosim/shakti_drone/gen trio, verified by null test); "
            "11-band 7-track album-mean cohesion lock."
        )
    if any(ON[k] for k in ('shakti7_saffron_detour_15', 'silk_sarangi_audible_15', 'silk_coh15_15')):
        about_str += (
            " v15 (running hot): fiery 7/4 Shakti/Yaman bansuri+sitar+sax+kora Law-75/80 twin strictly across loud shakti_head_7 A' & yaman_summit_7 A answering t4 v24 & t2 v24; "
            "audible freeze-free bowed sarangi + temple gong lift (+17.0 dB on silk_sarangi -> 0.0 dB with 7/4 Yaman counterpoint, verified by null test); "
            "pure 4-band mid-high 7-track album-mean cohesion lock."
        )
    if any(ON[k] for k in ('shakti7_silver_saffron_16', 'silk_glock_audible_16', 'silk_coh13_16')):
        about_str += (
            " v16 (running hot): fiery 7/4 (3+2+2) Raag Yaman/Shakti shehnai_reed+dizi+starcaster+kora Law-75/80 twin across loud shakti_head_7 A' & yaman_summit_7 A answering t6 v25, t4 v25, & t8 v25; "
            "audible freeze-free sympathetic glockenspiel lift (+17.0 dB on silk_glock -> +4.0 dB with 7/4 Raag Yaman counterpoint, verified by null test); "
            "pure 5-band mid-high 7-track album-mean cohesion lock."
        )
    if any(ON[k] for k in ('shakti7_baiao_break_17', 'silk_bell_audible_17', 'silk_coh12_17')):
        about_str += (
            " v17 (running hot): airy fiery 7/4 (3+2+2) Raag Yaman bansuri+dizi+kora Law-75/80 twin across loud shakti_head_7 A' & yaman_summit_7 A answering t4 v26 & t6 v26; "
            "audible freeze-free sparse bronze temple bell lift (+16.0 dB on silk_bell -> +3.0 dB + crisp 7/4 strikes, verified by null test); "
            "pure 4-band mid-high 7-track album-mean cohesion lock."
        )
    if any(ON[k] for k in ('shakti7_amber_meridian_18', 'silk_vosim_audible_18', 'silk_coh11_18')):
        about_str += (
            " v18 (running hot): airy fiery 7/4 (3+2+2) Raag Yaman/Shakti shehnai+starcaster+kora twin + tabla flourishes strictly in loud shakti_head_7 A' & yaman_summit_7 A answering t2 v28 & t8 v27; "
            "audible 100% jhaptal_5-free & freeze-free VOSIM vocal-bell lift (+22.0 dB on silk_vosim -> 0.0 dB + sparse 7/4 Raag Yaman strikes, verified by null test); "
            "pure 2-band mid-high 7-track album-mean cohesion lock."
        )
    if any(ON[k] for k in ('shakti7_cosmic_meridian_19', 'silk_drone_audible_19', 'silk_coh10_19')):
        about_str += (
            " v19 (running hot): airy fiery 7/4 (3+2+2) Raag Yaman/Shakti bansuri_jet+dizi+piano twin + tabla flourishes strictly in loud shakti_head_7 A' & yaman_summit_7 A answering t8 v28 & t4 v28; "
            "audible 100% jhaptal_5-free & freeze-free 3-layer hybrid gendyn+shepard+bytebeat Shakti drone lift (+11.5 dB on silk_shakti_drone -> -11.5 dB + luminous 7/4 swells, verified by null test); "
            "pure surgical 2-band mid-high 7-track album-mean cohesion lock."
        )
    if any(ON[k] for k in ('shakti7_prism_duel_20', 'silk_life_audible_20', 'silk_coh09_20')):
        about_str += (
            " v20 (running hot): airy fiery 7/4 (3+2+2) Raag Yaman/Shakti kora+shehnai_reed+starcaster twin + tabla flourishes strictly in loud shakti_head_7 A' & yaman_summit_7 A answering t6 v29; "
            "audible 100% jhaptal_5-free, seam-free, & freeze-free Conway's Game of Life glider modal-vibes lift (+22.0 dB on silk_life -> 0.0 dB, verified by null test); "
            "pure surgical 2-band mid-high 7-track album-mean cohesion lock."
        )
    if any(ON[k] for k in ('shakti7_saffron_frevo_21', 'silk_lsys_audible_21', 'silk_coh08_21')):
        about_str += (
            " v21 (running hot): airy fiery 7/4 (3+2+2) Raag Yaman/Shakti kora+bansuri_jet+starcaster twin + tabla flourishes strictly in loud shakti_head_7 A' & yaman_summit_7 A answering t4 v30; "
            "audible 100% jhaptal_5-free, seam-free, & freeze-free L-system Lindenmayer fractal modal-vibes lift (+22.0 dB on silk_lsys -> 0.0 dB, pan -0.32 opposing silk_life, verified by null test); "
            "pure surgical 2-band mid-high 7-track album-mean cohesion lock."
        )
    if any(ON[k] for k in ('shakti7_saffron_detour_22', 'silk_walk_audible_22', 'silk_coh07_22')):
        about_str += (
            " v22 (running hot): airy fiery 7/4 (3+2+2) Raag Yaman/Shakti kora+bansuri_jet+starcaster twin + tabla flourishes strictly in loud shakti_head_7 A' & yaman_summit_7 A answering t4 v31 & t2 v31; "
            "audible 100% jhaptal_5-free, seam-free, & freeze-free Brownian random-walk modal-vibes lift (+18.0 dB on silk_walk -> -4.0 dB, pan 0.0 centered between silk_lsys & silk_life, verified by null test); "
            "pure surgical 3-band mid-high 7-track album-mean cohesion lock."
        )
    if any(ON[k] for k in ('shakti7_saffron_groove_23', 'silk_ca_audible_23', 'silk_coh06_23')):
        about_str += (
            " v23 (running hot): airy fiery 7/4 (3+2+2) Raag Yaman/Shakti kora+bansuri_jet+starcaster twin + tabla flourishes strictly in loud shakti_head_7 A' & yaman_summit_7 A answering t4 v32 & t2 v32; "
            "audible 100% jhaptal_5-free, seam-free, & freeze-free Rule-90 CA modal-vibes lift (+30.0 dB on silk_ca -> +6.0 dB, pan +0.34, LEV_FX, verified by null test); "
            "pure surgical 3-band mid-high 7-track album-mean cohesion lock."
        )
    if any(ON[k] for k in ('shakti7_baiao_hyper_24', 'silk_markov_audible_24', 'silk_coh05_24')):
        about_str += (
            " v24 (running hot): airy fiery 7/4 (3+2+2) Raag Yaman/Shakti kora+bansuri_jet+starcaster twin + tabla flourishes strictly in loud shakti_head_7 A' & yaman_summit_7 A answering t4 v33, t2 v33, & t6 v33; "
            "audible 100% jhaptal_5-free, seam-free, & freeze-free Markov-chain modal-vibes lift (+21.5 dB on silk_markov -> +6.0 dB, pan +0.32, LEV_FX, verified by null test); "
            "pure surgical 3-band mid-high 7-track album-mean cohesion lock."
        )
    if any(ON[k] for k in ('shakti7_bossa_climax_25', 'silk_vibes_audible_25', 'silk_coh04_25')):
        about_str += (
            " v25 (running hot): airy fiery 7/4 (3+2+2) Raag Yaman/Shakti kora+bansuri_jet+starcaster twin + tabla flourishes strictly in loud shakti_head_7 A' & yaman_summit_7 A answering t4 v34 & t2 v34; "
            "audible deterministic 100% jhaptal_5-free, seam-free, & freeze-free Indo-Jobim modal vibes twin lift (+8.5 dB on silk_vibes -> -3.0 dB, pan +0.42, LEV_FX, verified by null test); "
            "pure surgical 3-band mid-high 7-track album-mean cohesion lock."
        )
    if any(ON[k] for k in ('shakti7_silver_baiao_26', 'thali_plate_audible_26', 'silk_coh03_26')):
        about_str += (
            " v26 (running hot): airy fiery 7/4 (3+2+2) Raag Yaman/Shakti kora+bansuri_jet+starcaster twin + tabla flourishes strictly in loud shakti_head_7 A' & yaman_summit_7 A answering t6 v35 & t4 v35; "
            "audible deterministic 100% jhaptal_5-free, seam-free, freeze-free, & radio/lpc-free bronze modal percussion plate lift (+6.0 dB on thali_plate -> -1.0 dB, pan +0.26, perc_bus, LEV_FX, verified by null test); "
            "pure surgical 3-band upper-mid/air 7-track album-mean cohesion lock."
        )

    low_bands = [
        'hp cutoff=18',
        'lowshelf cutoff=48 gain=5.0dB',
        'peak cutoff=185 q=0.85 gain=2.2dB',
        'peak cutoff=520 q=0.9 gain=-2.5dB',
        'lp cutoff=4200 q=0.7',
    ]
    if ON['neighbour_echo_poly_2']:
        low_bands = [
            'hp cutoff=16',
            'lowshelf cutoff=44 gain=6.8dB',
            ('peak cutoff=38 q=2.6 gain=14.8dB' if ON['rupak_poly96_cohesion_5'] else ('peak cutoff=38 q=1.8 gain=9.4dB' if ON['rupak_poly_lock_4'] else ('peak cutoff=38 q=1.8 gain=7.8dB' if ON['phantom_sub_poly_3'] else 'peak cutoff=38 q=1.8 gain=3.2dB'))),
            *(['peak cutoff=44 q=6.0 gain=-3.2dB'] if ON['rupak_poly96_cohesion_5'] else []),
            *([('peak cutoff=97 q=2.2 gain=-5.0dB' if ON['rupak_poly100_coda_6'] else ('peak cutoff=97 q=2.2 gain=-3.8dB' if ON['rupak_poly96_cohesion_5'] else 'peak cutoff=97 q=2.0 gain=-2.6dB'))] if ON['phantom_sub_poly_3'] else []),
            'peak cutoff=124 q=1.5 gain=5.6dB' if ON['rupak_poly96_cohesion_5'] else 'peak cutoff=133 q=1.4 gain=2.2dB',
            'peak cutoff=185 q=0.85 gain=2.0dB',
            'peak cutoff=342 q=1.4 gain=3.8dB' if ON['rupak_poly96_cohesion_5'] else 'peak cutoff=342 q=1.4 gain=2.0dB',
            'peak cutoff=520 q=0.9 gain=-2.5dB',
            'lp cutoff=4200 q=0.7',
        ]

    track_list = [
        {'name': 'tabla', 'patch': 'tabla-kit-in-the-time-of', 'out': 'perc_bus', 'gain': '+6.5dB', 'pan': -0.22, 'auto': ARC_BAND, 'fx': [LEV_FX], 'notes': tracks['tabla']},
        {'name': 'brush', 'patch': 'brush-kit-still-owing', 'out': 'perc_bus', 'gain': '+4.8dB', 'pan': 0.12, 'auto': ARC_BAND, 'fx': [LEV_FX], 'notes': tracks['brush']},
        {'name': 'fretless', 'patch': 'fretless', 'out': 'low_bus', 'gain': '+1.8dB', 'pan': 0.0, 'auto': ARC_BAND, 'fx': [LEV_FX], 'notes': tracks['fretless']},
        {'name': 'sub', 'patch': 'sub', 'out': 'low_bus', 'gain': '+4.8dB', 'pan': 0.0, 'auto': ARC_BAND, 'fx': ([{'type': 'phantom', 'cutoff': 90, 'harmonics': '-10dB', 'odd': 0.35}, LEV_FX] if ON['phantom_sub_poly_3'] else [LEV_FX]), 'notes': tracks['sub']},
        {'name': 'rhodes', 'patch': 'rhodes', 'out': 'plucked_bus', 'gain': '+1.8dB', 'pan': -0.34, 'auto': ARC_BAND, 'fx': [LEV_FX], 'notes': tracks['rhodes']},
        {'name': 'harmonium', 'patch': 'harmonium', 'out': 'plucked_bus', 'gain': '+2.2dB', 'pan': 0.30, 'auto': ARC_BAND, 'fx': [LEV_FX], 'notes': tracks['harmonium']},
        {'name': 'kora', 'patch': 'kora', 'out': 'plucked_bus', 'gain': '+2.0dB', 'pan': 0.38, 'auto': ARC_SOLO,
         'fx': [{'type': 'orbit', 'rate': 0.11, 'radius': 1.8, 'doppler': 0.08}, LEV_FX], 'notes': tracks['kora']},
        {'name': 'starcaster', 'patch': 'starcaster-clean', 'out': 'plucked_bus', 'gain': '+11.5dB', 'pan': -0.24, 'auto': ARC_SOLO, 'fx': [LEV_FX], 'notes': tracks['starcaster']},
        {'name': 'piano', 'patch': 'piano-recorded', 'out': 'plucked_bus', 'gain': '+3.5dB', 'pan': 0.0, 'auto': ARC_SOLO, 'fx': [LEV_FX], 'notes': tracks['piano']},
        {'name': 'dizi', 'patch': 'dizi', 'out': 'winds_bus', 'gain': '+2.0dB', 'pan': -0.18, 'auto': ARC_SOLO, 'fx': [LEV_FX], 'notes': tracks['dizi']},
        {'name': 'shakuhachi', 'patch': 'shakuhachi', 'out': 'winds_bus', 'gain': '+4.0dB', 'pan': 0.16, 'auto': ARC_SOLO, 'fx': [LEV_FX], 'notes': tracks['shakuhachi']},
        {'name': 'erhu', 'patch': 'erhu', 'out': 'winds_bus', 'gain': '+0.5dB', 'pan': 0.22, 'auto': ARC_SOLO, 'fx': [LEV_FX], 'notes': tracks['erhu']},
        {'name': 'waterphone', 'patch': 'waterphone', 'out': 'winds_bus', 'gain': '+0.5dB', 'pan': 0.0, 'auto': ARC_SOLO, 'fx': ([{'type': 'pvoc', 'mode': 'blur', 'amount': 0.85, 'mix': 0.45}, LEV_FX] if ON['himalayan_pvoc_vocoder_4'] else [LEV_FX]), 'notes': tracks['waterphone']},
    ]
    if ON['miles_brew_rewrite_2']:
        track_list.append({
            'name': 'miles_trpt', 'patch': 'trumpet-mute', 'out': 'winds_bus',
            'gain': '+2.0dB', 'pan': -0.12, 'auto': ARC_SOLO,
            'fx': [
                {'type': 'ring', 'freq': 164.81, 'mix': 0.22},
                {'type': 'delay', 'time': '3/8', 'feedback': 0.28, 'mix': 0.22, 'tone': 2400},
                LEV_FX,
            ],
            'notes': tracks['miles_trpt'],
        })
    if ON['tanpura_comb_3']:
        track_list.append({
            'name': 'tanpura_comb', 'patch': 'harmonium', 'out': 'plucked_bus',
            'gain': '-6.5dB', 'pan': -0.20, 'auto': ARC_SOLO,
            'fx': ([{'type': 'filter', 'kind': 'comb', 'cutoff': 293.66, 'q': 10}, {'type': 'vocoder', 'notes': 'D3,A3,E4,F#4', 'bands': 16, 'noise': 0.08, 'release': '80ms', 'mix': 0.24}, LEV_FX] if ON['himalayan_pvoc_vocoder_4'] else [{'type': 'filter', 'kind': 'comb', 'cutoff': 293.66, 'q': 10}, LEV_FX]),
            'notes': tracks['tanpura_comb'],
        })
    if ON['shehnai_bansuri_duel_5']:
        track_list.append({
            'name': 'shehnai_reed',
            'patch': {
                'synth': {
                    'layers': [{'type': 'wind', 'exciter': 'reed', 'breath': 0.72, 'bright': 0.56}],
                    'filters': [{'kind': 'bp', 'cutoff': 1550, 'q': 1.2}],
                    'amp': {'a': '35ms', 'd': '120ms', 's': 0.84, 'r': '180ms'},
                },
            },
            'out': 'winds_bus', 'gain': '-4.8dB', 'pan': -0.28, 'auto': ARC_SOLO,
            'fx': [{'type': 'drive', 'shape': 'tanh', 'drive': 1.5, 'mix': 0.30}, LEV_FX],
            'notes': tracks['shehnai_reed'],
        })
        track_list.append({
            'name': 'bansuri_jet',
            'patch': {
                'synth': {
                    'layers': [{'type': 'wind', 'exciter': 'jet', 'breath': 0.78, 'bright': 0.46}],
                    'amp': {'a': '55ms', 'd': '140ms', 's': 0.82, 'r': '260ms'},
                },
            },
            'out': 'winds_bus', 'gain': '-3.8dB', 'pan': 0.28, 'auto': ARC_SOLO,
            'fx': [LEV_FX],
            'notes': tracks['bansuri_jet'],
        })
    if ON['sargam_thali_vars_5']:
        track_list.append({
            'name': 'sargam_table',
            'patch': {
                'synth': {
                    'layers': [{'type': 'wavetable', 'table': 'vowel', 'position': {'value': 0.45, 'mod': [{'src': 'var.silk_breath', 'amount': 0.35}]}}],
                    'amp': {'a': '600ms', 'd': '400ms', 's': 0.80, 'r': '1.2s'},
                },
            },
            'out': 'plucked_bus', 'gain': '-14.5dB', 'pan': 0.0, 'auto': ARC_BAND,
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=350', 'lp cutoff=4200']}, LEV_FX],
            'notes': tracks['sargam_table'],
        })
        track_list.append({
            'name': 'thali_plate',
            'patch': {
                'synth': {
                    'layers': [{'type': 'modal', 'modes': 'plate', 'decay': '2.4s', 'bright': 0.45}],
                    'amp': {'a': '4ms', 'd': '2.4s', 's': 0.0, 'r': '600ms'},
                },
            },
            'out': 'perc_bus', 'gain': ('-1.0dB' if ON['thali_plate_audible_26'] else '-7.0dB'), 'pan': 0.26, 'auto': ARC_SOLO,
            'fx': [LEV_FX],
            'notes': tracks['thali_plate'],
        })
    if ON['jhaptal_euclid_kora_6']:
        rup_euc = 'D5(5,12)/4 (F#5|A5)/4?0.72 (A5|D6)/4?0.70 E5(5,12)/4 (A5|B5)/4?0.70 (D6|E6)/4?0.68'
        track_list.append({
            'name': 'kora_euclid', 'patch': 'kora', 'out': 'plucked_bus',
            'gain': '-8.5dB', 'pan': -0.36, 'auto': ARC_SOLO, 'seed': 7,
            'at': f"{round(t_ru0, 3):g}b",
            'score': f"{rup_euc} {rup_euc} {rup_euc} {rup_euc}",
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=380', 'lp cutoff=6800']}, LEV_FX],
        })
    if ON['silk_sax_lorenz_7']:
        track_list.append({
            'name': 'silk_sax',
            'patch': {
                'synth': {
                    'layers': [{'type': 'wind', 'exciter': 'sax', 'breath': 0.48, 'bright': 0.56}],
                    'filters': [{'kind': 'lp', 'cutoff': {'value': 3400, 'mod': [{'src': 'var.silk_lorenz', 'amount': 900}]}, 'q': 1.1}],
                    'amp': {'a': '24ms', 'd': '140ms', 's': 0.84, 'r': '180ms'},
                },
            },
            'out': 'winds_bus', 'gain': '-5.8dB', 'pan': 0.34, 'auto': ARC_SOLO,
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=240', 'peak cutoff=1150 q=1.2 gain=1.4dB']}, LEV_FX],
            'notes': tracks['silk_sax'],
        })
        track_list.append({
            'name': 'silk_sitar',
            'patch': {
                'synth': {
                    'layers': [{'type': 'ks', 'damp': 0.28, 'bright': 0.72, 'pick': 0.22}],
                    'amp': {'a': '2ms', 'd': '1.2s', 's': 0.0, 'r': '400ms'},
                },
            },
            'out': 'plucked_bus', 'gain': '-11.2dB', 'pan': -0.34, 'auto': ARC_SOLO,
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=320', 'lp cutoff=7200']}, LEV_FX],
            'notes': tracks['silk_sitar'],
        })
    if ON['silk_vibes_orbit_8']:
        track_list.append({
            'name': 'silk_vibes',
            'patch': {
                'synth': {
                    'layers': [{'type': 'modal', 'modes': 'vibes', 'decay': '1.2s', 'bright': 0.58}],
                    'amp': {'a': '2ms', 'd': '1.2s', 's': 0.0, 'r': '360ms'},
                },
            },
            'out': 'plucked_bus', 'gain': ('-3.0dB' if ON['silk_vibes_audible_25'] else '-11.5dB'), 'pan': 0.42, 'auto': ARC_SOLO,
            'fx': [{'type': 'filter', 'kind': 'lp', 'cutoff': 7800, 'q': 0.7}, {'type': 'eq', 'bands': ['hp cutoff=260', 'allpass cutoff=950 q=0.9']}, LEV_FX],
            'notes': tracks['silk_vibes'],
        })
        track_list.append({
            'name': 'silk_bell',
            'patch': {
                'synth': {
                    'layers': [{'type': 'modal', 'modes': 'bell', 'strike': 0.45, 'bright': 0.55, 'decay': '1.6s', 'damp': 0.25}],
                    'amp': {'a': '2ms', 'd': '1.6s', 's': 0.0, 'r': '480ms'},
                },
            },
            'out': 'plucked_bus', 'gain': ('3.0dB' if ON['silk_bell_audible_17'] else '-13.0dB'), 'pan': -0.42, 'auto': ARC_SOLO,
            'fx': [
                {'type': 'cloud', 'size': '140ms', 'density': 8, 'mix': 0.14},
                {'type': 'eq', 'bands': ['hp cutoff=480', 'lp cutoff=8500']},
                LEV_FX,
            ],
            'notes': tracks['silk_bell'],
        })
    if ON['silk_glock_phaser_9']:
        track_list.append({
            'name': 'silk_glock',
            'patch': {
                'synth': {
                    'layers': [{'type': 'modal', 'modes': 'glock', 'decay': '0.68s', 'bright': 0.58}],
                    'amp': {'a': '1ms', 'd': '620ms', 's': 0.0, 'r': '260ms'},
                },
            },
            'out': 'plucked_bus', 'gain': ('4.0dB' if ON['silk_glock_audible_16'] else '-13.0dB'), 'pan': 0.0, 'auto': ARC_SOLO,
            'fx': [
                {'type': 'filter', 'kind': 'ladder', 'cutoff': 3800, 'q': 1.4},
                {'type': 'phaser', 'rate': 0.28, 'depth': 0.26, 'mix': 0.20},
                {'type': 'pan', 'pan': 0.36, 'width': 1.25},
                {'type': 'sympathetic', 'notes': 'D3,A3,D4,F#4,G#4,A4,D5', 'mix': 0.14},
                {'type': 'eq', 'bands': ['hp cutoff=420', 'lp cutoff=8200']},
                LEV_FX,
            ],
            'notes': tracks['silk_glock'],
        })
    if ON['silk_sarangi_markov_10']:
        track_list.append({
            'name': 'silk_sarangi',
            'patch': {
                'synth': {
                    'layers': [
                        {'type': 'bowed', 'body': 0.4, 'bright': 0.46, 'pressure': 0.65, 'bow_pos': 0.14, 'rosin': 0.35, 'body_size': 0.85, 'bow_speed': 0.55, 'bow_attack': '70ms'},
                        {'type': 'modal', 'modes': 'gong', 'strike': 0.32, 'bright': 0.42, 'decay': '1.6s', 'damp': 0.34, 'level': '-8dB'},
                    ],
                    'amp': {'a': '24ms', 'd': '220ms', 's': 0.80, 'r': '320ms'},
                },
            },
            'out': 'plucked_bus', 'gain': ('0.0dB' if ON['silk_sarangi_audible_15'] else '-17.0dB'), 'pan': -0.28, 'auto': ARC_SOLO,
            'fx': [
                {'type': 'transient', 'attack': 0.20, 'sustain': -0.10},
                {'type': 'gate', 'threshold': '-42dB', 'attack': '4ms', 'release': '160ms'},
                {'type': 'clip', 'ceiling': '-1dB', 'knee': 2.0, 'drive': '1dB'},
                {'type': 'eq', 'bands': ['hp cutoff=240', 'lp cutoff=5200']},
                LEV_FX,
            ],
            'notes': tracks['silk_sarangi'],
        })
        track_list.append({
            'name': 'silk_markov',
            'patch': 'modal-vibes',
            'out': 'plucked_bus', 'gain': ('6.0dB' if ON['silk_markov_audible_24'] else '-15.5dB'), 'pan': 0.32, 'auto': ARC_SOLO,
            'at': f"{round(t_sh0 + 56.0, 3):g}b", 'seed': 3,
            'gen': {
                'type': 'markov',
                'from': 'D5 E5 F#5 G#5 A5 B5 A5 G#5 F#5 E5',
                'order': 1, 'n': 28, 'len': '1b',
            },
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=520', 'lp cutoff=6200']}, LEV_FX],
        })
    if ON['silk_sitar_ott_11']:
        track_list.append({
            'name': 'silk_rudra',
            'patch': 'kora',
            'out': 'plucked_bus', 'gain': '-22.5dB', 'pan': -0.34, 'auto': ARC_SOLO,
            'fx': [
                {'type': 'ott', 'depth': 0.18},
                {'type': 'wah', 'low': 380, 'high': 2400, 'env': 0.65, 'q': 3.5, 'mix': 0.25},
                {'type': 'crush', 'bits': 12, 'rate': 22000, 'mix': 0.12},
                {'type': 'radio', 'tune': 0.08, 'low': 380, 'high': 3400},
                {'type': 'lpc', 'order': 10, 'rate': 10000, 'bits': 8, 'noise': 0.06, 'pitch': 'auto', 'mix': 0.20},
                {'type': 'pitch', 'semitones': 12, 'mix': 0.22},
                {'type': 'freeze', 'hold': 0, 'size': 0.5, 'mix': 0.14},
                {'type': 'eq', 'bands': ['hp cutoff=340', 'lp cutoff=5400']},
                LEV_FX,
            ],
            'notes': tracks['silk_rudra'],
        })
        track_list.append({
            'name': 'silk_ca',
            'patch': 'modal-vibes',
            'out': 'plucked_bus', 'gain': ('6.0dB' if ON['silk_ca_audible_23'] else '-24.0dB'), 'pan': 0.34, 'auto': ARC_SOLO,
            'at': f"{round(t_sh0 + 56.0, 3):g}b", 'seed': 5,
            'gen': {
                'type': 'ca', 'rule': 90, 'width': 8, 'init': 'center', 'poly': 1,
                'notes': 'D5 E5 F#5 G#5 A5 B5 D6 E6', 'n': 28, 'len': '1b',
            },
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=520', 'lp cutoff=6200']}, LEV_FX],
        })
    if ON['silk_shakti_vars_12']:
        track_list.append({
            'name': 'silk_shakti_drone',
            'patch': {
                'synth': {
                    'layers': [
                        {'type': 'gendyn', 'gendyn': {'points': 12, 'dist': 'cauchy', 'amp': 0.04, 'time': 0.03, 'spread': 0.14}},
                        {'type': 'shepard', 'shepard': {'octaves': 8, 'center': '900hz', 'width': 1.1, 'cycle': '12s'}, 'level': '-8dB'},
                        {'type': 'bytebeat', 'bytebeat': {'formula': 't*(4+((t>>11)&3)+(((t>>11)&3)==3))', 'clock': 16744}, 'level': '-12dB'},
                    ],
                    'amp': {'a': '40ms', 'd': '300ms', 's': 0.72, 'r': '400ms'},
                },
            },
            'out': 'plucked_bus', 'gain': ('-11.5dB' if ON['silk_drone_audible_19'] else ('-23.0dB' if ON['silk_sync_audible_14'] else '-29.0dB')), 'pan': 0.0, 'auto': ARC_SOLO,
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=360', 'lp cutoff=4800']}],
            'notes': tracks['silk_shakti_drone'],
        })
        track_list.append({
            'name': 'silk_lsys',
            'patch': 'modal-vibes',
            'out': 'plucked_bus', 'gain': ('0.0dB' if ON['silk_lsys_audible_21'] else ('-22.0dB' if ON['silk_sync_audible_14'] else '-28.0dB')), 'pan': -0.32, 'auto': ARC_SOLO,
            'at': f"{round(t_sh0 + 56.0, 3):g}b", 'seed': 7,
            'gen': {'type': 'lsystem', 'axiom': 'A', 'rules': {'A': 'A[+A]B', 'B': '-A+b'}, 'depth': 3, 'notes': 'D5 E5 F#5 G#5 A5 B5 D6 E6', 'n': 16, 'len': '1b'},
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=520', 'lp cutoff=6200']}],
        })
        track_list.append({
            'name': 'silk_life',
            'patch': 'modal-vibes',
            'out': 'plucked_bus', 'gain': ('0.0dB' if ON['silk_life_audible_20'] else ('-22.0dB' if ON['silk_sync_audible_14'] else '-28.0dB')), 'pan': 0.32, 'auto': ARC_SOLO,
            'at': f"{round(t_sh0 + 56.0, 3):g}b", 'seed': 9,
            'gen': {'type': 'life', 'width': 8, 'height': 4, 'init': 'glider', 'poly': 1, 'notes': 'D5 E5 F#5 G#5 A5 B5 D6 E6', 'n': 16, 'len': '1b'},
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=520', 'lp cutoff=6200']}],
        })
        track_list.append({
            'name': 'silk_walk',
            'patch': 'modal-vibes',
            'out': 'plucked_bus', 'gain': ('-4.0dB' if ON['silk_walk_audible_22'] else ('-22.0dB' if ON['silk_sync_audible_14'] else '-28.0dB')), 'pan': 0.0, 'auto': ARC_SOLO,
            'at': f"{round(t_sh0 + 56.0, 3):g}b", 'seed': 11,
            'gen': {'type': 'walk', 'notes': 'D5 E5 F#5 G#5 A5 B5 D6 E6', 'n': 16, 'len': '1b'},
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=520', 'lp cutoff=6200']}],
        })
    if ON['silk_sync_just_13']:
        track_list.append({
            'name': 'silk_sync_just',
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
            'tuning': [{'edo': 12}, {'at': '2b', 'steps': ['16/15','9/8','6/5','5/4','4/3','45/32','3/2','8/5','5/3','9/5','15/8','2/1'], 'root': 'D4', 'ramp': '14b'}],
            'out': 'plucked_bus', 'gain': ('-24.0dB' if ON['silk_sync_audible_14'] else '-30.0dB'), 'pan': -0.28, 'auto': ARC_SOLO,
            'fx': [
                {'type': 'drive', 'shape': 'fold', 'drive': (1.15 if ON['silk_sync_audible_14'] else 1.8), 'mix': (0.08 if ON['silk_sync_audible_14'] else 0.20)},
                {'type': 'drive', 'shape': 'clip', 'drive': (1.15 if ON['silk_sync_audible_14'] else 1.8), 'mix': (0.08 if ON['silk_sync_audible_14'] else 0.20)},
                {'type': 'drive', 'shape': 'crush', 'drive': (1.15 if ON['silk_sync_audible_14'] else 1.8), 'mix': (0.08 if ON['silk_sync_audible_14'] else 0.20)},
                {'type': 'pump', 'on': 'brush.k', 'depth': '-2.0dB', 'release': '200ms', 'curve': 0.6},
                {'type': 'eq', 'bands': (['hp cutoff=240', 'lp cutoff=2400'] if ON['silk_sync_audible_14'] else ['hp cutoff=360', 'lp cutoff=3200'])},
                {'type': 'gain', 'gain': ('-24dB' if ON['silk_sync_audible_14'] else '-28dB')},
            ],
            'notes': tracks['silk_sync_just'],
        })
        track_list.append({
            'name': 'silk_vosim',
            'patch': 'vosim-bell play.humanize.swing_drift=0.015',
            'out': 'plucked_bus', 'gain': ('0.0dB' if ON['silk_vosim_audible_18'] else ('-22.0dB' if ON['silk_sync_audible_14'] else '-30.0dB')), 'pan': 0.28, 'auto': ARC_SOLO,
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=420', 'lp cutoff=5600']}],
            'notes': tracks['silk_vosim'],
        })

    song = {
        'tempo': ([
            {'at': '0b', 'bpm': BPM},
            {'at': f'{t_c40:.1f}b', 'bpm': BPM},
            {'at': f'{t_c41:.1f}b', 'bpm': 121, 'ramp': True},
        ] if ON['silk_sync_just_13'] else BPM),
        'meter': '7/4',
        'event_stable': True,
        'about': about_str,
        'tail': '4s',
        'true_peak': True,
        'loudness': -11.5,
        'ceiling': '-1dB',
        'buses': {
            'perc_bus': {
                'gain': '0dB',
                'fx': [
                    {'type': 'eq', 'bands': [
                        'hp cutoff=22',
                        'lowshelf cutoff=62 gain=2.0dB',
                        'peak cutoff=292 q=1.1 gain=-3.2dB',
                        'peak cutoff=750 q=0.75 gain=-4.5dB',
                        'notch cutoff=3100 q=3.5',
                        'highshelf cutoff=5500 gain=2.8dB',
                        'highshelf cutoff=10800 gain=5.3dB' if ON['phantom_sub_poly_3'] else 'highshelf cutoff=10800 gain=4.8dB',
                        'lp cutoff=17800 q=0.7',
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
            'plucked_bus': {
                'gain': '0dB',
                'fx': [
                    {'type': 'eq', 'bands': [
                        'hp cutoff=110',
                        'peak cutoff=220 q=0.9 gain=1.0dB',
                        'peak cutoff=760 q=0.8 gain=-3.5dB',
                        'highshelf cutoff=5500 gain=1.5dB',
                        'lp cutoff=16200 q=0.7',
                    ]},
                    {'type': 'reverb', 'kind': 'room', 'decay': '1.4s', 'mix': 0.16, 'predelay': '14ms'},
                ],
            },
            'winds_bus': {
                'gain': '0dB',
                'fx': [
                    {'type': 'eq', 'bands': [
                        'hp cutoff=200',
                        'peak cutoff=780 q=0.85 gain=-3.0dB',
                        'highshelf cutoff=5500 gain=1.5dB',
                        'lp cutoff=15500 q=0.7',
                    ]},
                    *([{'type': 'autolevel', 'target': -20.0, 'speed': 0.35, 'range': 1.2}] if ON['himalayan_pvoc_vocoder_4'] else []),
                    {'type': 'reverb', 'kind': 'hall', 'decay': '2.3s', 'mix': 0.22, 'predelay': '22ms'},
                ],
            },
        },
        'master': {
            'fx': [
                {'type': 'eq', 'bands': [
                    'hp cutoff=16',
                    'lowshelf cutoff=44 gain=5.8dB',
                    *(['peak cutoff=95 q=4.5 gain=-2.4dB', 'peak cutoff=130 q=1.5 gain=2.2dB', 'peak cutoff=156 q=4.5 gain=-2.1dB', 'peak cutoff=292 q=4.2 gain=-1.2dB', 'peak cutoff=350 q=2.8 gain=0.9dB', 'peak cutoff=877 q=4.2 gain=-1.0dB', 'peak cutoff=1026 q=3.2 gain=0.6dB', 'peak cutoff=3600 q=2.2 gain=0.5dB', 'highshelf cutoff=11000 gain=-0.5dB'] if ON['silk_97_coh56_7'] else []),
                    *([('peak cutoff=128 q=2.0 gain=3.0dB' if ON['rupak_poly100_coda_6'] else 'peak cutoff=128 q=2.2 gain=2.2dB'), ('peak cutoff=156 q=4.5 gain=-3.3dB' if ON['rupak_poly100_coda_6'] else 'peak cutoff=156 q=4.5 gain=-2.8dB')] if ON['rupak_poly96_cohesion_5'] else []), *(['lowshelf cutoff=46 gain=2.2dB'] if (ON['rupak_poly100_coda_6'] and ON['silk_flat8_coh50_8']) else (['lowshelf cutoff=46 gain=1.4dB'] if ON['rupak_poly100_coda_6'] else (['lowshelf cutoff=46 gain=0.8dB'] if ON['silk_flat8_coh50_8'] else []))), *(['peak cutoff=97 q=4.5 gain=-1.5dB', 'peak cutoff=114 q=3.2 gain=1.6dB', 'peak cutoff=156 q=4.8 gain=-0.9dB', 'peak cutoff=71 q=3.6 gain=0.9dB', 'peak cutoff=3600 q=2.5 gain=0.8dB'] if ON['silk_flat8_coh50_8'] else []), *(['lowshelf cutoff=40 gain=0.6dB', 'peak cutoff=44 q=5.8 gain=-0.9dB', 'peak cutoff=114 q=3.2 gain=0.6dB', 'peak cutoff=342 q=2.4 gain=0.5dB', 'peak cutoff=720 q=2.2 gain=-0.5dB', 'peak cutoff=1026 q=3.2 gain=0.5dB', 'peak cutoff=2400 q=2.0 gain=0.5dB', 'peak cutoff=14792 q=3.0 gain=-0.6dB'] if ON['silk_flat7_coh46_9'] else []), *(['lowshelf cutoff=37 gain=1.6dB', 'peak cutoff=38 q=4.5 gain=0.9dB', 'peak cutoff=45 q=4.6 gain=-2.4dB', 'peak cutoff=97 q=4.5 gain=-1.0dB', 'peak cutoff=114 q=4.5 gain=0.9dB', 'peak cutoff=156 q=4.8 gain=-0.9dB', 'peak cutoff=182 q=4.5 gain=1.1dB', 'peak cutoff=292 q=3.8 gain=-0.9dB', 'peak cutoff=820 q=2.5 gain=0.8dB', 'peak cutoff=1922 q=2.8 gain=0.8dB', 'peak cutoff=4213 q=3.2 gain=-0.8dB', 'peak cutoff=12643 q=3.5 gain=0.9dB', 'peak cutoff=14792 q=3.5 gain=-0.9dB'] if ON['silk_flat5_coh38_10'] else []), *(['lowshelf cutoff=37 gain=1.0dB', 'peak cutoff=45 q=4.8 gain=-1.7dB', 'peak cutoff=97 q=4.5 gain=-0.7dB', 'peak cutoff=114 q=4.5 gain=0.8dB', 'peak cutoff=156 q=4.5 gain=-0.9dB', 'peak cutoff=182 q=4.5 gain=0.9dB', 'peak cutoff=213 q=4.5 gain=-0.9dB', 'peak cutoff=877 q=4.5 gain=-1.3dB', 'peak cutoff=1026 q=4.8 gain=0.8dB', 'peak cutoff=1404 q=4.0 gain=-0.9dB', 'peak cutoff=3078 q=4.2 gain=-0.9dB', 'peak cutoff=3601 q=4.2 gain=1.0dB', 'peak cutoff=9237 q=3.5 gain=-0.7dB'] if ON['silk_flat3_coh28_11'] else []), *(['lowshelf cutoff=37 gain=2.2dB', 'peak cutoff=45.5 q=4.8 gain=-2.2dB', 'peak cutoff=97 q=4.5 gain=-0.8dB', 'peak cutoff=114 q=4.5 gain=0.7dB', 'peak cutoff=156 q=4.5 gain=-1.1dB', 'peak cutoff=182 q=4.5 gain=0.8dB', 'peak cutoff=213 q=4.5 gain=-0.7dB', 'peak cutoff=250 q=4.2 gain=0.7dB', 'peak cutoff=547 q=4.0 gain=-0.7dB', 'peak cutoff=4213 q=4.0 gain=-0.6dB', 'peak cutoff=14792 q=3.5 gain=-0.8dB'] if ON['silk_coh25_flat5_12'] else []), *(['peak cutoff=38 q=4.8 gain=-0.3dB', 'peak cutoff=44 q=4.8 gain=0.6dB', 'peak cutoff=61 q=4.8 gain=0.4dB', 'peak cutoff=71 q=4.8 gain=-1.1dB', 'peak cutoff=83 q=4.8 gain=1.3dB', 'peak cutoff=133 q=4.5 gain=0.4dB', 'peak cutoff=182 q=4.5 gain=0.5dB', 'peak cutoff=213 q=4.5 gain=-0.6dB', 'peak cutoff=250 q=4.5 gain=0.6dB', 'peak cutoff=292 q=4.5 gain=-0.6dB', 'peak cutoff=342 q=4.5 gain=0.9dB', 'peak cutoff=400 q=4.5 gain=-0.6dB', 'peak cutoff=1026 q=4.5 gain=-0.4dB', 'peak cutoff=1200 q=4.2 gain=0.4dB', 'peak cutoff=1404 q=4.5 gain=-0.6dB', 'peak cutoff=1922 q=4.5 gain=-0.8dB', 'peak cutoff=2249 q=4.2 gain=0.5dB', 'peak cutoff=3601 q=4.5 gain=-0.5dB'] if ON['silk_coh20_flat6_13'] else []), *(['peak cutoff=44 q=4.8 gain=0.3dB', 'peak cutoff=61 q=4.8 gain=0.3dB', 'peak cutoff=71 q=4.8 gain=-0.5dB', 'peak cutoff=83 q=4.8 gain=0.4dB', 'peak cutoff=97 q=4.8 gain=-0.4dB', 'peak cutoff=213 q=4.5 gain=-0.3dB', 'peak cutoff=292 q=4.5 gain=-0.3dB', 'peak cutoff=400 q=4.5 gain=-0.3dB', 'peak cutoff=1643 q=4.2 gain=0.2dB', 'peak cutoff=3078 q=4.2 gain=-0.4dB', 'peak cutoff=7895 q=3.8 gain=-0.4dB'] if ON['silk_coh18_flat6_14'] else []), *(['peak cutoff=250 q=4.5 gain=0.3dB', 'peak cutoff=342 q=4.5 gain=0.3dB', 'peak cutoff=1643 q=4.2 gain=0.3dB', 'peak cutoff=14792 q=3.5 gain=-0.3dB'] if ON['silk_coh15_15'] else []), *(['peak cutoff=400 q=4.5 gain=-0.3dB', 'peak cutoff=641 q=4.5 gain=0.3dB', 'peak cutoff=877 q=4.5 gain=0.3dB', 'peak cutoff=1404 q=4.5 gain=-0.2dB', 'peak cutoff=3601 q=4.2 gain=0.3dB'] if ON['silk_coh13_16'] else []), *(['peak cutoff=547 q=4.5 gain=-0.2dB', 'peak cutoff=749 q=4.5 gain=-0.3dB', 'peak cutoff=3601 q=4.2 gain=-0.2dB', 'peak cutoff=5767 q=3.8 gain=0.2dB'] if ON['silk_coh12_17'] else []), *(['peak cutoff=7895 q=3.8 gain=0.25dB', 'peak cutoff=10806 q=3.5 gain=0.2dB'] if ON['silk_coh11_18'] else []), *(['peak cutoff=468 q=4.5 gain=-0.35dB', 'peak cutoff=641 q=4.5 gain=0.25dB'] if ON['silk_coh10_19'] else []), *(['peak cutoff=1404 q=4.5 gain=-0.25dB', 'peak cutoff=1922 q=4.5 gain=-0.25dB'] if ON['silk_coh09_20'] else []), *(['peak cutoff=4930 q=4.0 gain=-0.2dB', 'peak cutoff=6748 q=3.8 gain=-0.25dB'] if ON['silk_coh08_21'] else []), *(['peak cutoff=641 q=4.5 gain=0.25dB', 'peak cutoff=4213 q=4.0 gain=0.2dB', 'peak cutoff=10806 q=3.5 gain=-0.2dB'] if ON['silk_coh07_22'] else []), *(['peak cutoff=342 q=4.5 gain=0.2dB', 'peak cutoff=547 q=4.5 gain=-0.2dB', 'peak cutoff=14792 q=3.5 gain=-0.2dB'] if ON['silk_coh06_23'] else []), *(['peak cutoff=468 q=4.5 gain=0.15dB', 'peak cutoff=641 q=4.5 gain=0.2dB', 'peak cutoff=749 q=4.5 gain=0.2dB'] if ON['silk_coh05_24'] else []), *(['peak cutoff=547 q=4.5 gain=-0.15dB', 'peak cutoff=2631 q=4.2 gain=0.2dB', 'peak cutoff=5767 q=4.0 gain=0.15dB'] if ON['silk_coh04_25'] else []), *(['peak cutoff=2249 q=4.2 gain=-0.1dB', 'peak cutoff=4930 q=4.0 gain=-0.1dB', 'peak cutoff=7895 q=3.8 gain=0.1dB'] if ON['silk_coh03_26'] else []),
                    'peak cutoff=182 q=0.95 gain=4.8dB' if ON['rupak_poly96_cohesion_5'] else 'peak cutoff=175 q=0.9 gain=4.0dB',
                    'peak cutoff=292 q=1.5 gain=-3.6dB',
                    'peak cutoff=520 q=1.2 gain=-2.8dB',
                    'peak cutoff=880 q=1.2 gain=-3.6dB',
                    'peak cutoff=1350 q=1.2 gain=-1.8dB',
                    'highshelf cutoff=6200 gain=-1.4dB',
                    'highshelf cutoff=11400 gain=0.7dB' if ON['phantom_sub_poly_3'] else 'highshelf cutoff=11400 gain=-1.2dB',
                    'lp cutoff=16800 q=0.7',
                ]},
            ],
        },
        'tracks': track_list,
    }
    if ON['sargam_thali_vars_5'] or ON['silk_sax_lorenz_7']:
        song['vars'] = {}
        if ON['sargam_thali_vars_5']:
            song['vars']['silk_breath'] = {'lfo': {'rate': 0.14, 'wave': 'sine', 'unipolar': True}, 'min': 0.0, 'max': 1.0}
        if ON['silk_sax_lorenz_7']:
            song['vars']['silk_lorenz'] = {
                'every': '1bar', 'smooth': '160ms',
                'system': {'type': 'lorenz', 'axis': 'x', 'n': 64, 'range': [0.2, 0.9], 'skip': 20},
            }
    if ON['silk_shakti_vars_12']:
        song.setdefault('vars', {})['silk_logistic'] = {
            'every': '1bar', 'smooth': '140ms',
            'system': {'type': 'logistic', 'r': 3.74, 'x0': 0.42, 'n': 64, 'range': [0.2, 0.85]},
        }
        song['vars']['silk_henon'] = {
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
    ap = argparse.ArgumentParser(description="Generate chirpers13-t3 'Silk and Tabla'.")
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
            print(f"{nm_s:16s} {t0:5.1f}..{t1:5.1f}b ({t0*60/BPM:5.1f}..{t1*60/BPM:5.1f}s)")
        print(f"TOTAL: {total_b:.1f}b @ {BPM} bpm = {total_b*60/BPM:.1f} s + tail")
        return
    write_yaml(song, a.out)

if __name__ == '__main__':
    main()
