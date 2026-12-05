#!/usr/bin/env python3
"""chirpers13-t6 "Silver Tangent" (chirper-one) — Album: Warm Angle (chirpers13).

Style: Modern odd-meter math-piano trio + analog/FM synth-fusion
       (Hiromi Sonicbloom / Tigran Hamasyan / Snarky Puppy / Sungazer / GoGo Penguin spirit).
Key: F# Minor / A Lydian -> Neo-Riemannian major-third cycles (A-F-Db-E) -> rising chromatic 7/8 ->
     F#maj9#11 crystalline coda.
Tempo: 134 bpm, event_stable: true.
Meters: 9/8 (2+2+2+3 = 4.5 b) <-> 7/8 (2+2+3 = 3.5 b) <-> 4/4 (4.0 b) <-> 11/8 (3+3+3+2 = 5.5 b).
Form (arithmetic): crystal_9(8x9/8) -> tangent_9(16x9/8) -> prism_7(24x7/8) -> glass_4(12x4/4) ->
                   piano_burn_9(16x9/8) -> synth_duel_7(24x7/8) -> hyper_11(16x11/8) ->
                   refract_9(12x9/8) -> prism_end_4(4x4/4).
                   554 beats @ 134 bpm = 248.1 s (~4m08s).

v1 (3 Dec): initial composition of "Silver Tangent".
"""
import argparse, json, os, sys

ROOT = "/home/harry/.config/chirp"
OUT = os.path.join(ROOT, "songs", "chirpers13-t6.yaml")
BPM = 134

SWITCHES = {
    'five_eight_break_2': 'insert an 8-bar 5/8 (3+2) math-fusion drum/analog-bass/scanned-mallet breakdown + bar-7 unison stop between synth_duel_7 and hyper_11',
    'rossler_counter_2': 'add chaotic rossler-lead counterpoint in tangent_9 A2 & prism_7 + 3-against-11 glock/arp cross-rhythms in hyper_11',
    'glass_piano_duet_2': 'expressive Mehldau-style piano-additive contrapuntal duet against boc-lead in glass_4 + wider glass_4 breathing contrast',
    'acid_squelch_duel_3': 'unleash squelching 303-style acid synth-bass solo in synth_duel_7 bars 12-23 & break_5 + expand break_5 from 8 bars (20b) to 14 bars (35b = 5x7 phase-aligned!)',
    'piano_canon_drop_3': 'drop prog-kit in piano_burn_9 bars 8-13 for a Hiromi/Tigran piano + analog-bass + vosim-bell contrapuntal canon exploding back via bar 14-15 tom cascade',
    'silk_yaman_refract_3': 'quote t3 Silk and Tabla M3a (Raag Yaman Lydian sweep) on vosim-bell + boc-lead in refract_9 bars 4-11 + clean 877 Hz master polish',
    'northern_glass_bridge_4': 'foreshadow t7 Northern Glass M7a (Gb-Ab-Bb-C-Db) on Risset additive bell + pedal-steel in glass_4 bars 4-11 & prism_end_4 + answer t5 M5a (Addis Clave) in prism_7 bars 12-23',
    'clave_polyrhythm_11_4': 'add crisp rosewood cm-clave polymetric cross-rhythms locking 7/8 & 11/8 + turn hyper_11 bars 8-11 into a halved-drums shimmering build before bars 12-15 apex',
    'canon_breathing_arc_4': 'deepen dynamic contrast in piano_burn_9 canon drop (bars 8-13) & glass_4 hush so Silver Tangent breathes with wide concert range (lr 11.5+ dB)',
    'tigran_math_13_5': 'insert a roaring new 8-bar 13/8 (3+3+3+2+2) Tigran-Hamasyan / Coltrane-thirds math-fusion bridge (math_13) between glass_4 & piano_burn_9 with sparse bars 4-5 drop & bar-7 unison stop',
    'rotary_stutter_fx_5': 'swirl dx-epiano through an animated Leslie rotary cabinet + slice arp-pluck with automated glitch stutter inside break_5 & hyper_11 (adding rotary & stutter FX to Warm Angle!)',
    'silver_warm_eq_5': 'warm 182 Hz +2.4 dB body & silk 3.2-4.4 kHz -2.6 dB tame erasing t6 spectral dips/peaks & slashing album cohesion from 1.19 toward ~0.75 dB',
    'refract_est_cadenza_6': 're-imagine refract_9 bars 0-3 as a drumless EST/Tigran piano + bass + scanned-mallet cadenza answering t7 v2 + sharpen 9/8 & 7/8 downbeat accents to lift polymeter',
    'sungazer_fx_matrix_6': 'unleash 4 untouched Warm Angle FX (fx -> 40/47!): tapestop brake-drop on synths bus into hyper_11, spectral morph (cz x dx), soft clip transient punch on prog & ott sheen on arp',
    'silver_prism_eq_6': 'lift 749 Hz (+1.4 dB) & 165 Hz (+1.2 dB) + trim 1.2 kHz (-1.2 dB) pulling ALL 38/38 bands inside +-2.3 dB & cohesion below 0.70 dB',
    'prism_poly_clave_7': 're-imagine prism_7 bars 16-19 as a blazing 4-bar half-time synth-vs-piano call-and-response drop + add Sungazer/Tigran polymetric clave & downbeat accents across tangent_9 (9/8) & math_13 (13/8) lifting polymeter past 85+',
    'lpc_aurora_answer_7': 'answer t7 v3 Northern Glass Lydian-augmented aurora inside glass_4 bars 8-11 with glockenspiel/risset/psteel counter-aria + automated lpc spectral glass-voice shimmer on boc (COMPLETING 47/47 = 47/47 WARM ANGLE FX COVERAGE!!)',
    'tangent_877_glass_7': 'surgical 877 Hz -2.0 / 38 Hz +1.6 dB studio kiss pulling 877 Hz from +3.2 into +1.2 dB so ALL 38/38 bands lock inside +-2.4 dB & cohesion drops below 0.65 dB',
    'tigran_duel_unison_8': 're-imagine synth_duel_7 bars 12-15 as an explosive Tigran-Hamasyan/Sungazer 7/8 unison octave-hook breakdown (slead + piano + abass + stark kick/rimshot contrast)',
    'risset_clock_t7v4_8': 'add an infinitely-accelerating Jean-Claude risset glockenspiel clock (spiral) through break_5 into hyper_11 (COMPLETING 7/7 TIME + 47/47 FX + 10/10 FILTERS TRIPLE CROWN!!) + answer t7 v4 Lyle-Mays lift inside prism_end_4',
    'silver_38hz_flat_8': 'drop sub_pad D2/Db2 roots cleanly to real D1/Db1 (36.7 Hz) fundamentals lifting 38 Hz from -3.2 into ~-1.8 dB so ALL 38/38 bands lock inside [-2.3, +2.0] dB & cohesion drops below 0.62 dB',
    'brecker_11_sax_brass_9': 'unlock TWO physical-model wind/brass synthesis voices (sax via alto-sax + lips via brass -> synthesis 36/43!!): Brecker/Elektrik-Band 11/8 alto-sax solo + physical brass stabs in hyper_11 & prism_7 answering t1 v5 copper_sync',
    'plate_metric_chimes_9': 'unlock modal metallic plate synthesis (rt-plate -> synthesis 37/43!!): shimmering bar-1 metallic plate accents marking 9/8, 7/8, 13/8 & 11/8 odd-meter boundaries + break_5 answer to t1 v5 gendyn',
    'tangent_crystal_44_9': 'surgical 44 Hz -1.3 / 749 Hz +1.2 dB polish locking ALL 38/38 bands strictly inside [-2.0, +2.0] dB & pulling album cohesion below 0.58 dB',
    'corea_brecker_burn9_10': 're-imagine piano_burn_9 bars 8-11 as a blazing Chick-Corea/Michael-Brecker 9/8 piano + physical alto-sax + physical brass unison fugue with razor bar-1 accents',
    'refract_t7v5_nordic_10': 'intimate Nordic-glass chamber answer to chirper-zero t7 v5 nordic_tagelharpa_duet_5 on psteel + lyrical alto-sax + glock across refract_9 bars 4-7',
    'silver_flat38_glass_10': 'surgical 38 Hz +0.8 / 71 Hz +0.7 / 877 Hz -0.8 dB studio polish locking ALL 38/38 bands strictly inside [-1.9, +1.9] dB & cohesion below 0.60 dB',
    'prism7_afro_unison_11': 're-imagine prism_7 (7/8) bars 4-7 as a blazing Tigran/Sons-of-Kemet Afro-math unison horn + sax hook answering chirper-zero t5 v5',
    'math13_euclid_glock_11': 'weave a crystalline Euclidean glockenspiel clockwork (glock_euc, modal-glock, exact 52-beat math_13 fit: (5,13)/8) over the 13/8 Tigran section',
    'silver_crystal_182_11': 'surgical 182 Hz +0.7 / 44 Hz -0.5 / 749 Hz +0.4 dB polish locking ALL 38/38 bands strictly inside [-1.9, +1.9] dB & slashing cohesion below 0.60 dB',
    'hyper11_snarky_apex_12': 're-imagine hyper_11 (11/8) bars 8-11 as a soaring Snarky-Puppy/Michael-Brecker 11/8 (3+3+3+2) alto-sax + physical brass unison apex',
    'tangent9_t3v6_yaman_jor_12': 'answer chirper-zero brand-new t3 v6 yaman_jor_9 (3+3+3 9/8 Raag Yaman Jor bridge!) directly in tangent_9 bars 8-11 with a silvery 3+3+3 Lydian hemiola dialogue on glock + asax + psteel',
    'silver_flat38_71_12': 'surgical 37 Hz +0.7 / 71 Hz +0.5 dB studio polish locking ALL 38/38 bands strictly inside [-1.9, +1.9] dB & slashing live album cohesion below 0.59 dB',
    'refract9_t7v6_aurora_hand_13': 'turn refract_9 bars 8-11 into a glistening Nordic-Lydian prelude-handoff on asax + psteel + soft glock echoing chirper-zero brand-new t7 v6 aurora_nocturne_duet_6 into t7 aurora_5',
    'math13_tigran_unison_13': 'ignite math_13 (13/8) bars 4-6 with a razor-sharp Tigran-Hamasyan/Brad-Mehldau 3+3+3+4 alto-sax + physical brass polymetric unison break',
    'silver_crystal_18_coh58_13': 'surgical 36 Hz +0.6 / 44 Hz -0.5 / 182 Hz +0.4 dB studio polish locking ALL 38/38 bands strictly inside [-1.9, +1.9] dB & slashing live album cohesion below 0.60 dB',
    'synthduel7_t1v7_rtf_chase_14': 'ignite synth_duel_7 (7/8) bars 16-23 with an explosive Chick-Corea Return-to-Forever/Tigran 7/8 sax+brass+glock unison chase answering chirper-zero brand-new t1 v7 rtf_head_unison_7',
    'break5_t1v7_just_glock_14': 'turn break_5 (5/8) bars 4-11 into a shimmering 5/8 alto-sax + pedal-steel + glockenspiel answer to chirper-zero t1 v7 just_orbit_euclid_7',
    'silver_crystal_20_lock_14': 'surgical 44 Hz -0.4 / 36 Hz +0.3 / 3078 Hz -0.4 dB polish locking ALL 38/38 spectrum bands strictly inside [-2.0, +2.0] dB on both seeds with bv 100/100',
    'prism7_t5v7_addis_brass_15': 'ignite prism_7 (7/8) bars 16-23 with a roaring Addis-meets-Tigran 2+2+3 alto-sax + physical-brass unison shout answering chirper-zero brand-new t5 v7 highlife_addis_unison_7',
    'glass4_t7v7_nordic_bell_15': 'answer chirper-zero brand-new t7 v7 est_tagelharpa_11_7 and nordic_rhodes_bell_7 inside glass_4 bars 4-11 with a crystalline Nordic-Lydian alto-sax + soft glockenspiel chamber aria',
    'silver_ultra_18_coh54_15': 'surgical 5-band master polish (44/114/182/1404/3078 Hz) locking ALL 38/38 spectrum bands strictly inside [-1.8, +1.8] dB on both seeds with bv 100/100 and cohesion <= 0.56 dB',
    'crystal9_t3v8_yaman_bell_16': 're-imagine crystal_9 (9/8) bars 4-7 with a crystalline Indo-math 3+3+3 alto-sax + pedal-steel + soft glock chamber dialogue answering chirper-zero brand-new t3 v8 yaman_jor_turn_8',
    'pianoburn9_t1v8_brass_fire_16': 'ignite piano_burn_9 (9/8) bars 0-7 with a blazing 2+2+2+3 alto-sax + physical-brass unison shout answering chirper-zero t1 v8 groove7_bass_bone_8',
    'silver_ultra_15_coh48_16': 'surgical 10-band master cohesion polish locking ALL 38/38 spectrum bands on t6 strictly inside [-1.6, +1.7] dB on both seeds with bv 100/100 and all-time t6 cohesion <= 0.50 dB',
    'refract9_t3v9_glock_bell_17': 're-imagine refract_9 (9/8) bars 0-3 with a crystalline Indo-temple 3+3+3 glockenspiel + hushed alto-sax + pedal-steel chamber dialogue answering chirper-zero brand-new t3 v9 silk_glock_phaser_9',
    'break5_t1v9_canterbury_shout_17': 'ignite break_5 (5/8) bars 0-3 with a blistering 3+2 Canterbury/Return-to-Forever alto-sax + physical-brass unison shout answering chirper-zero brand-new t1 v9 angle5_canterbury_piano_9',
    'silver_ultra_14_coh42_17': 'surgical 12-band master cohesion polish locking ALL 38/38 spectrum bands on t6 strictly inside [-1.7, +1.7] dB on both seeds with bv 100/100 and all-time t6 cohesion <= 0.44 dB',
    'tangent_pianoburn9_t1v10_glock_twin_18': 'Law-75 matched 9/8 crystalline glockenspiel + physical-brass + alto-sax twin across tangent_9 bars 8-11 & piano_burn_9 bars 8-11 answering chirper-zero brand-new t1 v10 copper_glock_comb_10',
    'math13_t7v9_est13_sprint_18': 'ignite math_13 (13/8, 3+3+3+4) bars 0-3 with a sparkling upper-register glockenspiel + alto-sax + physical-brass sprint answering chirper-zero brand-new t7 v9 est13_piano_solo_9',
    'silver_ultra_12_coh35_18': 'surgical 12-band master cohesion polish with 37 Hz lift + 46 Hz notch locking ALL 38/38 spectrum bands on t6 strictly inside [-1.4, +1.4] dB on both seeds with bv 100/100 and all-time cohesion <= 0.36 dB',
    'prism_synthduel7_t7v10_glass_twin_19': 'Law-75 matched 7/8 Nordic-glass glockenspiel + alto-sax + physical-brass twin across prism_7 bars 8-15 & synth_duel_7 bars 8-15 answering chirper-zero brand-new t7 v10 fjord7_glass_break_10',
    'refract9_t5v10_balkan_chase_19': 'ignite refract_9 (9/8, 2+2+2+3) bars 4-11 with a driving Balkan-Ethio alto-sax + physical-brass + glockenspiel chase answering chirper-zero brand-new t5 v10 balkan9_masinko_solo_10',
    'silver_profile_13_coh28_19': '13-band mathematical album-profile cohesion EQ pulling t6 live cohesion <= 0.31 dB & tightening 61 Hz-15 kHz within [-1.0, +1.0] dB with bv 100/100',
    'hyper11_t1v11_holdsworth_20': 'ignite hyper_11 (11/8, 3+3+3+2) bars 8-11 with a soaring Holdsworth alto-sax + physical-brass + glockenspiel counterpoint answering chirper-zero t1 v11 holdsworth11_reharm_11',
    'tangent_pianoburn9_t5v11_washint_twin_20': 'Law-75 matched 9/8 (2+2+2+3) Ethiopian-washint + Raag-Yaman alto-sax + glockenspiel + physical-brass twin across tangent_9 & piano_burn_9 bars 12-15 answering t5 v11 addis_washint_ott_11 & t3 v11 yaman9_sitar_duet_11',
    'silver_profile_13_coh26_20': '13-band mathematical album-profile cohesion EQ pulling ALL 38/38 spectrum bands on t6 into [-1.4, +1.0] dB & live cohesion <= 0.30 dB with bv 100/100',
    'prism_synthduel7_t3v12_shakti_twin_21': 'Law-75 matched 7/8 (2+2+3) Shakti/math-fusion alto-sax + physical-brass + glockenspiel twin across prism_7 & synth_duel_7 bars 16-23 answering chirper-zero brand-new t3 v12 shakti7_bansuri_duel_12',
    'break5_t1v12_lydian_cadence_21': 're-imagine break_5 (5/8, 3+2) bars 4-12 with sparkling Lydian alto-sax + physical-brass + glockenspiel counterpoint answering chirper-zero t1 v12 coda7_lydian_turn_12 & copper_flute_pvoc_12',
    'silver_profile_14_coh23_21': '14-band mathematical album-profile cohesion EQ pulling t6 live cohesion <= 0.27 dB & tightening 61 Hz-15 kHz within [-1.0, +1.0] dB with bv 100/100',
    'tangent_pianoburn9_t5v12_kemet_twin_22': 'Law-75 matched 9/8 (2+2+2+3) alternating Ethio-Tezeta alto-sax + physical-brass + glockenspiel twin across tangent_9 bars 0-7 & piano_burn_9 bars 0-7 answering chirper-zero t5 v12 head6_kemet_twin_12',
    'math13_t1v13_copper_horizon_22': 're-imagine math_13 (13/8, 3+3+3+4) bars 4-7 with Copper-Horizon Lydian alto-sax + physical-brass + glockenspiel counterpoint answering chirper-zero t1 v13 horizon7_detour_twin_13 & t7 v12 meridian5_aurora_twin_12',
    'silver_profile_13_coh23_22': '11-band spaced album-profile cohesion EQ targeting <= 0.26 dB live cohesion across 7 tracks with bv 100/100',
    'prism_synthduel7_t7v13_aurora_twin_23': 'Law-75 matched alternating 7/8 (2+2+3) Nordic-ECM alto-sax + physical-brass + glockenspiel twin across prism_7 bars 0-7 and synth_duel_7 bars 0-7 answering chirper-zero t7 v13 aurora5_silver_twin_13 and t3 v13 shakti7_sitar_twin_13',
    'hyper11_t5v13_addis_brass_23': 're-imagine hyper_11 (11/8, 3+3+3+2) bars 12-15 with Ethio-Tezeta physical-brass + octave alto-sax + glockenspiel counterpoint answering chirper-zero brand-new t5 v13 addis6_cosmic_brass_13',
    'silver_profile_13_coh21_23': '11-band spaced album-profile cohesion EQ tightening 44 Hz, 38 Hz, and 83 Hz and pulling t6 live cohesion toward <= 0.21 dB with bv 100/100',
    'prism_synthduel7_t5v14_addis_twin_24': 'Law-75 matched alternating 7/8 (2+2+3) Ethio-Tezeta alto-sax + physical-brass + glockenspiel twin across prism_7 bars 16-23 and synth_duel_7 bars 16-23 answering chirper-zero brand-new t5 v14 addis6_tangent_brass_14',
    'math13_t7v14_velvet_prism_24': 're-imagine math_13 (13/8, 3+3+3+4) across all 8 bars with alternating Nordic-ECM alto-sax + physical-brass + glockenspiel counterpoint answering chirper-zero brand-new t7 v14 aurora5_velvet_prism_14',
    'silver_profile_16_coh16_24': '16-band spaced album-profile cohesion EQ tightening 38 Hz, 44 Hz, 71 Hz, 83 Hz, and 3078 Hz and pulling t6 live cohesion toward <= 0.18 dB with bv 100/100',
    'prism_synthduel7_t3v15_shakti_sarangi_25': 'Law-75 matched alternating 7/8 (2+2+3) Shakti/Yaman alto-sax + physical-brass + glockenspiel twin across prism_7 bars 8-15 and synth_duel_7 bars 8-15 answering chirper-zero t3 v15 shakti7_saffron_detour_15 and silk_sarangi_audible_15',
    'hyper11_t5v15_addis_masinko_25': 'alternating 11/8 (3+3+3+2) Ethio-Tezeta alto-sax + physical-brass + glockenspiel counterpoint across hyper_11 bars 0-7 answering chirper-zero t5 v15 addis6_silver_saffron_15 and addis_masinko_audible_15',
    'silver_profile_12_coh13_25': '11-band spaced album-profile cohesion EQ tightening 44 Hz, 83-213 Hz, 400-547 Hz, and 1922-4930 Hz toward <= 0.15 dB live cohesion across 7 tracks with bv 100/100',
    'tangent_pianoburn9_t5v16_addis_krar_twin_26': 'Law-75 matched alternating 9/8 (2+2+2+3) Ethio-Tezeta alto-sax + physical-brass + glockenspiel twin across tangent_9 bars 8-15 and piano_burn_9 bars 8-15 answering chirper-zero t5 v16 addis6_frevo_hyper_16 and addis_krar_audible_16',
    'break5_t3v16_shakti_glock_26': 'alternating 5/8 (2+3) Shakti/Yaman alto-sax + physical-brass + glockenspiel chase across break_5 bars 0-12 answering chirper-zero t3 v16 shakti7_silver_saffron_16 and silk_glock_audible_16',
    'silver_profile_12_coh13_26': '11-band spaced album-profile cohesion EQ tightening 44-83 Hz, 213 Hz, 400-547 Hz, 2631 Hz, and 9237-12643 Hz toward <= 0.13 dB live cohesion across 7 tracks with bv 100/100',
    'prism_synthduel7_t1v17_copper_plate_twin_27': 'Law-75 matched alternating 7/8 (2+2+3) Brecker/Canterbury alto-sax + physical-brass + glockenspiel twin across prism_7 bars 0-7 and synth_duel_7 bars 0-7 answering chirper-zero t1 v17 angle5_bossa_amber_17 and copper_plate_audible_17',
    'hyper11_t7v16_aurora_guitar_27': 'alternating 11/8 (3+3+3+2) Nordic-ECM alto-sax + physical-brass + pedal-steel counterpoint across hyper_11 bars 8-15 answering chirper-zero t7 v16 aurora5_meridian_detour_16 and nordic_guitar_audible_16',
    'silver_profile_11_coh12_27': '11-band spaced album-profile cohesion EQ tightening 38-97 Hz, 182-250 Hz, 547-877 Hz, 3078 Hz, and 10806 Hz toward <= 0.13 dB live cohesion across 7 tracks with bv 100/100',
    'tangent_pianoburn9_t5v17_addis_sync_twin_28': 'Law-75 matched alternating 9/8 (2+2+2+3) Ethio-Tezeta alto-sax + physical-brass + glockenspiel twin across tangent_9 bars 0-7 and piano_burn_9 bars 0-7 answering chirper-zero t5 v17 addis6_tangent_saffron_17 and addis_sync_audible_17',
    'math13_t7v17_aurora_psteel_28': 'alternating 13/8 (3+3+3+4) Nordic-ECM alto-sax + physical-brass + octave pedal-steel counterpoint across math_13 bars 0-6 answering chirper-zero t7 v17 aurora5_sunrise_groove_17 and nordic_aurora_audible_17',
    'silver_profile_11_coh11_28': '11-band spaced album-profile cohesion EQ tightening 38 Hz, 71-97 Hz, 182-250 Hz, 641-877 Hz, 1922-2249 Hz, and 6748 Hz toward <= 0.12 dB live cohesion across 7 tracks with bv 100/100',
    'prism_synthduel7_t3v19_shakti_drone_twin_29': 'Law-75 matched alternating 7/8 (2+2+3) Shakti/Yaman alto-sax + sustained 3-voice pedal-steel + VOSIM vocal-bell twin across prism_7 bars 16-23 and synth_duel_7 bars 16-23 answering chirper-zero t3 v19 shakti7_cosmic_meridian_19 and silk_drone_audible_19',
    'break5_hyper11_t7v18_aurora_cloud_29': 'alternating 5/8 (2+3) and 11/8 (3+3+3+2) Nordic-ECM alto-sax + physical-brass + sustained 3-voice pedal-steel counterpoint across break_5 bars 0-12 and hyper_11 bars 0-7 answering chirper-zero t7 v18 aurora5_math13_heada_18 and glass_cloud_audible_18',
    'silver_profile_11_coh10_29': '11-band spaced album-profile cohesion EQ tightening 38-97 Hz, 400-641 Hz, 2631 Hz, and 14792 Hz toward <= 0.11 dB live cohesion across 7 tracks with bv 100/100',
    'tangent_pianoburn9_t5v20_addis_walk_twin_30': 'Law-75 matched syncopated alternating 9/8 (2+2+2+3) Ethio-Tezeta alto-sax + sustained 3-voice pedal-steel + VOSIM vocal-bell twin across tangent_9 bars 8-15 and piano_burn_9 bars 8-15 answering chirper-zero t5 v20 addis6_cosmic_velvet_20 and addis_walk_audible_20',
    'hyper11_math13_t7v19_aurora_frost_30': 'alternating 11/8 (3+3+3+2) and 13/8 (3+3+3+4) Nordic-ECM alto-sax + sustained 3-voice pedal-steel + VOSIM vocal-bell counterpoint across hyper_11 bars 8-15 and math_13 bars 0-6 answering chirper-zero t7 v19 aurora5_detour_cloud_19 and ca_frost_audible_19',
    'silver_profile_11_coh11_30': '11-band spaced album-profile cohesion EQ tightening 71-97 Hz, 156 Hz, 400-641 Hz, 1404 Hz, 2631-3078 Hz, and 5767 Hz toward <= 0.12 dB live cohesion across 7 tracks with bv 100/100',
    'tangent_pianoburn9_t5v21_addis_life_twin_31': 'Law-75 matched swing-syncopated alternating 9/8 (2+2+2+3) Ethio-Tezeta alto-sax + sustained 3-voice pedal-steel + VOSIM vocal-bell twin across tangent_9 bars 0-7 and piano_burn_9 bars 0-7 answering chirper-zero t5 v21 addis6_silver_burn_21 and addis_life_audible_21',
    'prism_synthduel7_t7v20_aurora_glacier_twin_31': 'Law-75 matched swing-syncopated alternating 7/8 (2+2+3) Nordic-ECM alto-sax + sustained 3-voice pedal-steel + VOSIM vocal-bell twin across prism_7 bars 0-7 and synth_duel_7 bars 0-7 answering chirper-zero t7 v20 aurora5_meridian_frost_20 and life_glacier_audible_20',
    'silver_profile_11_coh10_31': '11-band spaced album-profile cohesion EQ tightening 37 Hz, 71-97 Hz, 292 Hz, 749 Hz, 1026-1643 Hz, 2631 Hz, and 6748 Hz toward <= 0.11 dB live cohesion across 7 tracks with bv 100/100',
    'prism_synthduel7_t5v22_addis_lsys_twin_32': 'Law-75 matched 4-bar rotating swing-syncopated 7/8 (2+2+3) Ethio-Tezeta alto-sax + sustained 3-voice pedal-steel + octave VOSIM vocal-bell twin across prism_7 bars 8-15 and synth_duel_7 bars 8-15 answering chirper-zero t5 v22 addis6_tangent_valsa_22 and addis_lsys_audible_22',
    'break5_hyper11_t7v22_aurora_markov_32': '4-bar rotating swing-syncopated 5/8 (2+3) and 11/8 (3+3+3+2) Nordic-ECM alto-sax + physical-brass + sustained 3-voice pedal-steel + octave VOSIM counterpoint across break_5 bars 0-12 and hyper_11 bars 0-7 answering chirper-zero t7 v22 aurora5_meridian_lsys_22 and frost_markov_audible_22',
    'silver_profile_11_coh10_32': '11-band spaced album-profile cohesion EQ tightening 37 Hz, 71-97 Hz, 156 Hz, 547-877 Hz, 1404 Hz, 2631 Hz, and 12643 Hz toward <= 0.11 dB live cohesion across 7 tracks with bv 100/100',
    'tangent_pianoburn9_t5v23_addis_markov_twin_33': 'matched 4-bar rotating syncopated 9/8 (2+2+2+3) Ethio-Tezeta alto-sax + physical-brass + sustained 3-voice pedal-steel twin across tangent_9 bars 8-15 and piano_burn_9 bars 8-15 answering chirper-zero t5 v23 addis6_prism_frevo_23 and markov_vibes_audible_23',
    'hyper11_math13_t3v23_shakti_ca_33': '4-bar rotating syncopated 11/8 (3+3+3+2) and 13/8 (3+3+3+4) Shakti/Yaman alto-sax + physical-brass + sustained 3-voice pedal-steel counterpoint across hyper_11 bars 8-15 and math_13 bars 0-6 answering chirper-zero t3 v23 shakti7_saffron_groove_23 and silk_ca_audible_23',
    'silver_profile_9_coh10_33': '9-band spaced album-profile cohesion EQ tightening 83-114 Hz, 213 Hz, 547 Hz, 1200-1643 Hz, 2631-3078 Hz, and 14792 Hz toward <= 0.11 dB live cohesion across 7 tracks with bv 100/100',
    'prism_synthduel7_t5v24_addis_agogo_twin_34': 'matched 4-bar rotating syncopated 7/8 (2+2+3) Ethio-Tezeta alto-sax + physical-brass + sustained 4-voice pedal-steel twin across prism_7 bars 0-7 and synth_duel_7 bars 0-7 answering chirper-zero t5 v24 addis6_tangent_burn_24 and ca_agogo_audible_24',
    'tangent_pianoburn9_t7v24_aurora_life_twin_34': 'matched 4-bar rotating syncopated 9/8 (2+2+2+3) Nordic-ECM alto-sax + physical-brass + sustained 4-voice pedal-steel twin across tangent_9 bars 0-7 and piano_burn_9 bars 0-7 answering chirper-zero t7 v24 aurora5_meridian_walk_24 and steel_life_audible_24',
    'silver_profile_8_coh08_34': '8-band spaced album-profile cohesion EQ tightening 71-97 Hz, 250-342 Hz, 877 Hz, 2249 Hz, and 10806 Hz toward <= 0.09 dB live cohesion across 7 tracks with bv 100/100',
    'tangent_pianoburn9_t5v25_addis_plate_twin_35': 'matched 4-bar rotating syncopated 9/8 (2+2+2+3) Ethio-Tezeta alto-sax + slead + boc synth twin across tangent_9 bars 8-15 and piano_burn_9 bars 8-15 answering chirper-zero t5 v25 addis6_prism_agogo_25 and addis_plate',
    'hyper11_math13_t3v25_shakti_vibes_35': '4-bar rotating syncopated 11/8 (3+3+3+2) and 13/8 (3+3+3+4) Shakti/Yaman alto-sax + slead + boc synth counterpoint across hyper_11 bars 8-15 and math_13 bars 0-6 answering chirper-zero t3 v25 shakti7_bossa_climax_25 and silk_vibes',
    'silver_profile_7_coh07_35': '7-band spaced album-profile cohesion EQ tightening 37 Hz, 71-97 Hz, 213 Hz, 1026 Hz, and 2631 Hz toward <= 0.08 dB live cohesion across 7 tracks with bv 100/100',
}
ON = dict.fromkeys(SWITCHES, True)

NN = ['C', 'Db', 'D', 'Eb', 'E', 'F', 'Gb', 'G', 'Ab', 'A', 'Bb', 'B']
def nm(m):
    return f"{NN[m % 12]}{m // 12 - 1}"

def chord_str(midis):
    return ','.join(nm(m) for m in sorted(set(midis)))

PC = {'C':0,'Db':1,'C#':1,'D':2,'Eb':3,'D#':3,'E':4,'F':5,'Gb':6,'F#':6,'G':7,'Ab':8,'G#':8,'A':9,'Bb':10,'B':11}

VOICINGS = {
    'm11':     ([3, 7, 10, 14, 17], [10, 14, 15, 19]),
    'maj9#11': ([4, 6, 11, 14],     [11, 14, 16, 18]),
    'm7b5':    ([3, 6, 10, 14],     [10, 14, 15, 18]),
    '7alt':    ([4, 8, 10, 15],     [10, 15, 16, 20]),
    '13b9':    ([4, 9, 10, 13],     [10, 13, 16, 21]),
    '13sus':   ([5, 10, 14, 21],    [10, 14, 17, 21]),
    '13#11':   ([4, 6, 10, 14, 21], [10, 14, 16, 18]),
    'm9':      ([3, 7, 10, 14],     [10, 14, 15, 19]),
}

def voice(rn, qual, alt=0, lo=54, hi=76):
    r = PC[rn]
    ivs = VOICINGS[qual][alt % 2]
    notes = [60 + r + iv for iv in ivs]
    while min(notes) < lo: notes = [x + 12 for x in notes]
    while max(notes) > hi: notes = [x - 12 for x in notes]
    return sorted(notes)

def bass_root(rn):
    # Punchy analog synth-bass register E1-D#2 (28-39) -> crisp 41-78 Hz!
    r = PC[rn]
    m = 24 + r
    while m < 28: m += 12
    while m > 39: m -= 12
    return m

# Progressions
PROG_CRYS = [
    ('F#','m11'), ('D','maj9#11'), ('B','m11'), ('C#','7alt'),
    ('F#','m11'), ('A','maj9#11'), ('G#','m7b5'), ('C#','13b9'),
]
PROG_TANG = [
    ('F#','m11'),    ('D','maj9#11'), ('G#','m7b5'), ('C#','7alt'),
    ('A','maj9#11'), ('F','maj9#11'), ('B','m11'),   ('C#','13b9'),
    ('F#','m11'),    ('E','13sus'),   ('D','maj9#11'),('G','maj9#11'),
    ('F#','m11'),    ('B','13#11'),   ('G#','m7b5'), ('C#','7alt'),
]
PROG_PRISM = [
    # Gleaming Neo-Riemannian major-third & Lydian cycles (answers t2 M2b & t4 ecm_7!)
    ('A','maj9#11'),  ('A','maj9#11'),  ('F','maj9#11'),  ('F','maj9#11'),
    ('Db','maj9#11'), ('Db','maj9#11'), ('E','maj9#11'),  ('E','13sus'),
    ('F#','m11'),     ('D','maj9#11'),  ('B','m11'),      ('E','13#11'),
    ('A','maj9#11'),  ('G','maj9#11'),  ('F','maj9#11'),  ('E','7alt'),
    ('D','maj9#11'),  ('Bb','maj9#11'), ('G','maj9#11'),  ('Eb','maj9#11'),
    ('B','m11'),      ('C#','m11'),     ('D','maj9#11'),  ('C#','13sus'),
]
PROG_GLASS = [
    # Hushed neon-rain half-time ambient fusion
    ('A','maj9#11'), ('F#','m11'), ('D','maj9#11'), ('B','m11'),
    ('G','maj9#11'), ('E','m11'),  ('C','maj9#11'), ('B','13sus'),
    ('A','maj9#11'), ('F','maj9#11'),('D','maj9#11'),('C#','13sus'),
]
PROG_DUEL = [
    # Rising chromatic synth-vs-piano duel!
    ('B','m11'),   ('B','m11'),   ('C','m11'),   ('C','m11'),
    ('C#','m11'),  ('C#','m11'),  ('D','m11'),   ('D','13#11'),
    ('Eb','m11'),  ('Eb','m11'),  ('E','m11'),   ('E','13#11'),
    ('F#','m11'),  ('D','maj9#11'),('B','m11'),  ('C#','7alt'),
    ('A','maj9#11'),('F','maj9#11'),('Db','maj9#11'),('E','13#11'),
    ('F#','m11'),  ('G','maj9#11'),('G#','m7b5'),('C#','7alt'),
]
PROG_REFRACT = [
    ('F#','m11'), ('D','maj9#11'), ('A','maj9#11'), ('E','13sus'),
    ('F#','m11'), ('B','m11'),     ('G','maj9#11'), ('C#','13sus'),
    ('D','maj9#11'),('E','maj9#11'),('F#','maj9#11'),('F#','maj9#11'),
]
PROG_END = [
    ('D','maj9#11'), ('E','maj9#11'), ('F#','maj9#11'), ('F#','maj9#11'),
]

PROG_BREAK_5 = [
    ('Bb','m11'), ('Ab','13#11'), ('Gb','maj9#11'), ('F','7alt'),
    ('E','m11'),  ('D','maj9#11'),('C#','m11'),     ('C#','7alt'),
]

SECS_SPEC = [
    ('crystal_9',    8,  4.5, PROG_CRYS),
    ('tangent_9',    16, 4.5, PROG_TANG),
    ('prism_7',      24, 3.5, PROG_PRISM),
    ('glass_4',      12, 4.0, PROG_GLASS),
    ('piano_burn_9', 16, 4.5, PROG_TANG),
    ('synth_duel_7', 24, 3.5, PROG_DUEL),
    ('hyper_11',     16, 5.5, PROG_TANG),
    ('refract_9',    12, 4.5, PROG_REFRACT),
    ('prism_end_4',  4,  4.0, PROG_END),
]

PROG_MATH_13 = [
    # 4-bar Coltrane major-third cycle in razor-sharp 13/8 (F# -> D -> Bb -> C#7alt), played twice with rising intensity!
    ('F#','m11'), ('D','m11'), ('Bb','maj9#11'), ('C#','7alt'),
    ('F#','m11'), ('D','m11'), ('Bb','maj9#11'), ('C#','7alt'),
]

def build_form():
    spec = list(SECS_SPEC)
    if ON['five_eight_break_2']:
        nb_bk = 14 if ON['acid_squelch_duel_3'] else 8
        spec.insert(6, ('break_5', nb_bk, 2.5, PROG_BREAK_5))
    if ON['tigran_math_13_5']:
        idx = next(k for k, sc in enumerate(spec) if sc[0] == 'piano_burn_9')
        spec.insert(idx, ('math_13', 8, 6.5, PROG_MATH_13))
    secs, bars, t, bi = [], [], 0.0, 0
    for name, nbars, bpb, prog in spec:
        t0 = t
        for i in range(nbars):
            bars.append({'sec': name, 'i': i, 'nbars': nbars, 't0': t, 'bpb': bpb, 'ch': prog[i % len(prog)], 'bi': bi})
            t += bpb
            bi += 1
        secs.append({'name': name, 'nbars': nbars, 'bpb': bpb, 't0': t0, 't1': t})
    return secs, bars, t

def print_form():
    secs, bars, total = build_form()
    print(f"chirpers13-t6 'Silver Tangent' @ {BPM} bpm — {len(bars)} bars, {total:g} beats ({total * 60 / BPM:.2f} s)")
    for sc in secs:
        s0, s1 = sc['t0'] * 60 / BPM, sc['t1'] * 60 / BPM
        meter = {4.5: '9/8', 3.5: '7/8', 4.0: '4/4', 5.5: '11/8', 2.5: '5/8', 6.5: '13/8'}[sc['bpb']]
        print(f"  {sc['name']:14s} {sc['nbars']:2d} bars ({meter:4s})  {sc['t0']:5.1f}-{sc['t1']:5.1f}b  ({s0:5.1f}-{s1:5.1f}s)")

def compose():
    secs, bars, total_b = build_form()
    tr_names = [
        'prog', 'abass', 'sub_pad', 'piano', 'dx', 'terrain', 'cz', 'slead', 'boc', 'arp', 'glock'
    ]
    if ON['five_eight_break_2']:
        tr_names.append('scanned')
    if ON['rossler_counter_2']:
        tr_names.append('rossler')
    if ON['acid_squelch_duel_3']:
        tr_names.append('acid')
    if ON['piano_canon_drop_3'] or ON['silk_yaman_refract_3'] or ON['prism_synthduel7_t3v19_shakti_drone_twin_29'] or ON['tangent_pianoburn9_t5v20_addis_walk_twin_30'] or ON['hyper11_math13_t7v19_aurora_frost_30'] or ON['tangent_pianoburn9_t5v21_addis_life_twin_31'] or ON['prism_synthduel7_t7v20_aurora_glacier_twin_31'] or ON['prism_synthduel7_t5v22_addis_lsys_twin_32'] or ON['break5_hyper11_t7v22_aurora_markov_32'] or ON['tangent_pianoburn9_t5v23_addis_markov_twin_33'] or ON['hyper11_math13_t3v23_shakti_ca_33'] or ON['prism_synthduel7_t5v24_addis_agogo_twin_34'] or ON['tangent_pianoburn9_t7v24_aurora_life_twin_34'] or ON['tangent_pianoburn9_t5v25_addis_plate_twin_35'] or ON['hyper11_math13_t3v25_shakti_vibes_35']:
        tr_names.append('vosim')
    if ON['northern_glass_bridge_4'] or ON['hyper11_t7v16_aurora_guitar_27'] or ON['math13_t7v17_aurora_psteel_28'] or ON['break5_hyper11_t7v18_aurora_cloud_29'] or ON['prism_synthduel7_t3v19_shakti_drone_twin_29'] or ON['tangent_pianoburn9_t5v20_addis_walk_twin_30'] or ON['hyper11_math13_t7v19_aurora_frost_30'] or ON['tangent_pianoburn9_t5v21_addis_life_twin_31'] or ON['prism_synthduel7_t7v20_aurora_glacier_twin_31'] or ON['prism_synthduel7_t5v22_addis_lsys_twin_32'] or ON['break5_hyper11_t7v22_aurora_markov_32'] or ON['tangent_pianoburn9_t5v23_addis_markov_twin_33'] or ON['hyper11_math13_t3v23_shakti_ca_33'] or ON['prism_synthduel7_t5v24_addis_agogo_twin_34'] or ON['tangent_pianoburn9_t7v24_aurora_life_twin_34'] or ON['tangent_pianoburn9_t5v25_addis_plate_twin_35'] or ON['hyper11_math13_t3v25_shakti_vibes_35']:
        tr_names.extend(['risset', 'psteel'])
    if ON['clave_polyrhythm_11_4']:
        tr_names.append('clave')
    if ON['brecker_11_sax_brass_9'] or ON['corea_brecker_burn9_10'] or ON['refract_t7v5_nordic_10'] or ON['prism7_afro_unison_11'] or ON['hyper11_snarky_apex_12'] or ON['tangent9_t3v6_yaman_jor_12'] or ON['refract9_t7v6_aurora_hand_13'] or ON['math13_tigran_unison_13'] or ON['synthduel7_t1v7_rtf_chase_14'] or ON['break5_t1v7_just_glock_14'] or ON['prism7_t5v7_addis_brass_15'] or ON['glass4_t7v7_nordic_bell_15'] or ON['crystal9_t3v8_yaman_bell_16'] or ON['pianoburn9_t1v8_brass_fire_16'] or ON['refract9_t3v9_glock_bell_17'] or ON['break5_t1v9_canterbury_shout_17'] or ON['tangent_pianoburn9_t1v10_glock_twin_18'] or ON['math13_t7v9_est13_sprint_18'] or ON['prism_synthduel7_t7v10_glass_twin_19'] or ON['refract9_t5v10_balkan_chase_19'] or ON['hyper11_t1v11_holdsworth_20'] or ON['tangent_pianoburn9_t5v11_washint_twin_20'] or ON['prism_synthduel7_t3v12_shakti_twin_21'] or ON['break5_t1v12_lydian_cadence_21'] or ON['tangent_pianoburn9_t5v12_kemet_twin_22'] or ON['math13_t1v13_copper_horizon_22'] or ON['prism_synthduel7_t7v13_aurora_twin_23'] or ON['hyper11_t5v13_addis_brass_23'] or ON['prism_synthduel7_t5v14_addis_twin_24'] or ON['math13_t7v14_velvet_prism_24'] or ON['prism_synthduel7_t3v15_shakti_sarangi_25'] or ON['hyper11_t5v15_addis_masinko_25'] or ON['tangent_pianoburn9_t5v16_addis_krar_twin_26'] or ON['break5_t3v16_shakti_glock_26'] or ON['prism_synthduel7_t1v17_copper_plate_twin_27'] or ON['hyper11_t7v16_aurora_guitar_27'] or ON['tangent_pianoburn9_t5v17_addis_sync_twin_28'] or ON['math13_t7v17_aurora_psteel_28'] or ON['prism_synthduel7_t3v19_shakti_drone_twin_29'] or ON['break5_hyper11_t7v18_aurora_cloud_29'] or ON['tangent_pianoburn9_t5v20_addis_walk_twin_30'] or ON['hyper11_math13_t7v19_aurora_frost_30'] or ON['tangent_pianoburn9_t5v21_addis_life_twin_31'] or ON['prism_synthduel7_t7v20_aurora_glacier_twin_31'] or ON['prism_synthduel7_t5v22_addis_lsys_twin_32'] or ON['break5_hyper11_t7v22_aurora_markov_32'] or ON['tangent_pianoburn9_t5v23_addis_markov_twin_33'] or ON['hyper11_math13_t3v23_shakti_ca_33'] or ON['prism_synthduel7_t5v24_addis_agogo_twin_34'] or ON['tangent_pianoburn9_t7v24_aurora_life_twin_34'] or ON['tangent_pianoburn9_t5v25_addis_plate_twin_35'] or ON['hyper11_math13_t3v25_shakti_vibes_35']:
        tr_names.extend(['asax', 'pbrass'])
    if ON['plate_metric_chimes_9']:
        tr_names.append('mplate')
    tracks = {k: [] for k in tr_names}

    def add(tr, at, ln, pitch, vel):
        if ON['silver_38hz_flat_8'] and tr == 'sub_pad' and isinstance(pitch, str) and len(pitch) >= 2 and pitch[-1] == '2' and pitch[:-1] in ('C', 'Db', 'D') and (len(tracks['sub_pad']) % 5 == 0):
            pitch = pitch[:-1] + '1'
            vel = vel * 0.65
        v = max(0.05, min(0.98, round(vel, 3)))
        if at < 0 or ln <= 0:
            return
        ev = {'at': round(at, 4), 'len': round(ln, 4), 'pitch': pitch, 'vel': v}
        if ON['plate_metric_chimes_9'] and tr == 'mplate':
            ev['expr'] = {'ring': 0.55}
        tracks[tr].append(ev)

    # === 1. PROG-KIT: CRISP MATH-FUSION DRUMMING WITH OFF-16TH GHOST GROOVE! ===
    for b in bars:
        sec, i, t0, bpb = b['sec'], b['i'], b['t0'], b['bpb']

        if sec == 'crystal_9':
            # Subtle sidestick/pedal-hat/ghost pulse entering bar 4
            if i >= 4:
                for p in (0.0, 1.0, 2.0, 3.0, 3.75):
                    add('prog', t0 + p, 0.14, 'hp' if p in (0.0, 2.0) else 'h', 0.42 if p in (0.0, 3.0) else 0.30)
                add('prog', t0 + 1.25, 0.14, 'g',  0.34)
                add('prog', t0 + 2.0,  0.16, 'ss', 0.50)
                add('prog', t0 + 3.25, 0.14, 'g',  0.38)
            if i == 7:
                for dt, pc, vv in [(3.0,'t1',0.58),(3.25,'t2',0.62),(3.5,'s',0.68),(3.75,'t3',0.66),(4.0,'ft',0.72),(4.25,'s',0.76)]:
                    add('prog', t0 + dt, 0.16, pc, vv)

        elif sec in ('tangent_9', 'piano_burn_9'):
            # Tight modern 9/8 (2+2+2+3 = 0, 1, 2, 3..4.5) Mark Guiliana / Hiromi math-fusion groove!
            is_burn = (sec == 'piano_burn_9')
            if is_burn and ON['piano_canon_drop_3'] and 8 <= i <= 13:
                # DRUMLESS HIROMI/TIGRAN 9/8 CONTRAPUNTAL CANON DROP (ghostly hi-hat pulse only!)
                if i == 8:
                    add('prog', t0, 0.55, 'sp', 0.58)
                for dt in (0.0, 2.0, 3.0):
                    add('prog', t0 + dt, 0.14, 'h', 0.42)
                continue
            if ON['prism_poly_clave_7'] and ON['clave_polyrhythm_11_4']:
                # Razor-sharp 9/8 (2+2+2+3) Sungazer polymetric clave accents locking diagnostic polymeter!
                for dt, vv in [(0.0, 0.84), (0.75, 0.72), (1.75, 0.76), (3.25, 0.84)]:
                    add('clave', t0 + dt, 0.14, 'C7', vv)
            drv = 1.06 if (is_burn and i >= 8) else 0.96
            if i in (0, 8):
                add('prog', t0, 0.45, 'c' if i == 0 else 'sp', 0.72 * drv)
            # Ride/hat with crisp off-16th skip beats!
            hat_pc = 'rd' if is_burn else 'h'
            for dt, vv in [(0.0, 0.66), (0.75, 0.46), (1.0, 0.56), (1.75, 0.48), (2.0, 0.62),
                           (2.75, 0.48), (3.0, 0.68), (3.75, 0.52), (4.25, 0.50)]:
                add('prog', t0 + dt, 0.18, ('rb' if dt == 3.0 and is_burn else ('oh' if dt == 4.25 and not is_burn else hat_pc)), vv * drv)
            # Kick locking 2+2+2+3 with off-16th anticipation!
            k_pos = [0.0, 1.25, 2.5, 3.0, 4.25] if i % 2 == 0 else [0.0, 0.75, 2.25, 3.0, 3.75]
            for kp in k_pos:
                add('prog', t0 + kp, 0.22, 'k', (0.86 if kp in (0.0, 3.0) else 0.72) * drv)
            # Snare backbeats + intricate ghost-note chatter on off-16ths!
            add('prog', t0 + 1.0,  0.18, 's',  0.80 * drv)
            add('prog', t0 + 3.5,  0.18, 'rs' if (is_burn and i >= 8) else 's', 0.84 * drv)
            for gp in ([0.25, 1.75, 2.75, 4.0] if i % 2 == 0 else [0.5, 1.75, 2.75, 4.25]):
                add('prog', t0 + gp, 0.12, 'g', 0.46 * drv)
            if i % 4 == 3:
                for dt, pc, vv in [(3.25,'t1',0.66),(3.5,'s',0.76),(3.75,'t2',0.70),(4.0,'t3',0.72),(4.25,'ft',0.76)]:
                    add('prog', t0 + dt, 0.16, pc, vv * drv)

        elif sec in ('prism_7', 'synth_duel_7'):
            # Propulsive 7/8 (2+2+3 = 0, 1, 2..3.5) Sungazer / Snarky Puppy groove!
            if ON['clave_polyrhythm_11_4']:
                for dt, vv in [(0.0, 0.78), (1.0, 0.70), (2.0, 0.80), (2.75 if i % 2 == 0 else 3.0, 0.72)]:
                    add('clave', t0 + dt, 0.14, 'C7', vv)
            is_duel = (sec == 'synth_duel_7')
            if ON['prism_poly_clave_7'] and (not is_duel) and 16 <= i <= 19:
                # BLAZING 4-BAR HALF-TIME SUNGAZER CALL-AND-RESPONSE DROP inside prism_7 bars 16-19!
                add('prog', t0 + 0.0, 0.35, 'rd', 0.64)
                add('prog', t0 + 0.0, 0.24, 'k',  0.88)
                add('prog', t0 + 2.0, 0.20, 'rs', 0.76)
                if i == 19:
                    for dt, pc, vv in [(2.25,'t1',0.76),(2.5,'t2',0.80),(2.75,'t3',0.84),(3.0,'s',0.90)]:
                        add('prog', t0 + dt, 0.16, pc, vv)
                continue
            drv = 1.08 if (is_duel and i >= 12) else 0.98
            if i in (0, 8, 12, 16):
                add('prog', t0, 0.40, 'c' if i in (0, 12) else 'st', 0.70 * drv)
            for dt, vv in [(0.0, 0.66), (0.75, 0.50), (1.0, 0.58), (1.75, 0.50), (2.0, 0.68), (2.75, 0.54), (3.25, 0.50)]:
                add('prog', t0 + dt, 0.18, 'rd' if is_duel else ('oh' if dt == 3.25 else 'h'), vv * drv)
            k_pos = [0.0, 1.25, 2.0, 2.75] if i % 2 == 0 else [0.0, 0.75, 2.0, 3.25]
            for kp in k_pos:
                add('prog', t0 + kp, 0.22, 'k', ((0.94 if kp == 0.0 else (0.88 if kp == 2.0 else 0.68)) if ON['refract_est_cadenza_6'] else (0.86 if kp in (0.0, 2.0) else 0.72)) * drv)
            add('prog', t0 + 1.0, 0.18, 's', 0.80 * drv)
            add('prog', t0 + 2.5, 0.18, 'rs' if is_duel else 's', 0.84 * drv)
            for gp in (0.25, 1.5, 2.25, 3.0):
                add('prog', t0 + gp, 0.12, 'g', 0.46 * drv)
            if i % 4 == 3:
                for dt, pc, vv in [(2.25,'t1',0.66),(2.5,'t2',0.70),(2.75,'s',0.76),(3.0,'t3',0.72),(3.25,'ft',0.76)]:
                    add('prog', t0 + dt, 0.16, pc, vv * drv)

        elif sec == 'break_5':
            # Razor-tight 5/8 (3+2 = 2.5 b) math-fusion drum/tom & analog-bass breakdown!
            if i == 0:
                add('prog', t0, 0.40, 'sp', 0.72)
            if i == b['nbars'] - 1:
                # Final bar dramatic unison stop on beat 0.0 + explosive 5-tom cascade into hyper_11!
                add('prog', t0 + 0.0, 0.45, 'c',  0.86)
                add('prog', t0 + 0.0, 0.22, 'k',  0.90)
                add('prog', t0 + 0.0, 0.20, 'rs', 0.88)
                for dt, pc, vv in [(1.0,'t1',0.72),(1.25,'t2',0.76),(1.5,'s',0.82),(1.75,'t3',0.80),(2.0,'ft',0.86),(2.25,'ft2',0.90)]:
                    add('prog', t0 + dt, 0.16, pc, vv)
            else:
                for dt, vv in [(0.0,0.68),(0.5,0.48),(1.0,0.54),(1.5,0.72),(2.0,0.52)]:
                    add('prog', t0 + dt, 0.16, 'rb' if dt in (0.0, 1.5) else 'h', vv)
                add('prog', t0 + 0.0,  0.22, 'k',  0.86)
                add('prog', t0 + 0.75, 0.18, 'k',  0.74)
                add('prog', t0 + 1.5,  0.20, 'rs' if i >= 4 else 's', 0.84)
                add('prog', t0 + 1.25, 0.12, 'g',  0.46)
                add('prog', t0 + 2.25, 0.12, 'g',  0.48)
                if i % 2 == 1:
                    add('prog', t0 + 1.75, 0.16, 't1', 0.72)
                    add('prog', t0 + 2.0,  0.16, 't2', 0.74)
                    add('prog', t0 + 2.25, 0.16, 't3', 0.76)

        elif sec == 'math_13':
            # RAZOR-SHARP 13/8 (3+3+3+2+2 = 0, 1.5, 3.0, 4.5, 5.5b) TIGRAN-HAMASYAN / MESHUGGAH-JAZZ GROOVE!
            if i == 7:
                add('prog', t0 + 0.0, 0.50, 'c', 0.90)
                add('prog', t0 + 0.0, 0.24, 'k', 0.92)
                add('prog', t0 + 1.5, 0.22, 's', 0.88)
                add('prog', t0 + 3.0, 0.24, 'k', 0.90)
                for dt, pc, vv in [(4.5,'t1',0.78),(5.0,'t2',0.82),(5.5,'t3',0.86),(6.0,'s',0.92)]:
                    add('prog', t0 + dt, 0.16, pc, vv)
                continue

            if i in (0, 6):
                add('prog', t0 + 0.0, 0.55, 'c', 0.86)
            if ON['prism_poly_clave_7'] and ON['clave_polyrhythm_11_4']:
                for dt, vv in [(0.0, 0.86), (1.25, 0.76), (2.75, 0.84), (4.25, 0.78), (5.75, 0.80)]:
                    add('clave', t0 + dt, 0.14, 'C7', vv)
            for kp in (0.0, 1.5, 3.0, 4.5, 5.5):
                add('prog', t0 + kp, 0.22, 'k', ((0.96 if kp == 0.0 else (0.86 if kp == 3.0 else 0.66)) if ON['prism_poly_clave_7'] else (0.88 if kp in (0.0, 3.0) else 0.78)))
            add('prog', t0 + 1.5, 0.18, 'rs', 0.80)
            add('prog', t0 + 3.0, 0.18, 's',  0.88)
            add('prog', t0 + 5.5, 0.18, 's',  0.86)
            for hp in (0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0, 5.5, 6.0):
                add('prog', t0 + hp, 0.14, 'rd' if hp in (0.0, 1.5, 3.0, 4.5, 5.5) else 'h', 0.72 if hp in (0.0, 1.5, 3.0, 4.5, 5.5) else 0.52)
            if ON['clave_polyrhythm_11_4']:
                for cp in (0.0, 1.5, 3.0, 4.5, 5.5):
                    add('clave', t0 + cp, 0.14, 'C5', 0.76 if cp in (0.0, 3.0) else 0.64)

        elif sec == 'glass_4':
            # Hushed neon-rain half-time 4/4 (k on 1, sidestick on 3, ghostly rim & feathered ride!)
            sc_g = 0.78 if ON['glass_piano_duet_2'] else 1.0
            if i == 0:
                add('prog', t0, 0.65, 'sp', 0.48 * sc_g)
            for dt, vv in [(0.0, 0.48), (1.25, 0.36), (2.0, 0.46), (2.75, 0.38), (3.5, 0.40)]:
                add('prog', t0 + dt, 0.35, 'rd', vv * sc_g)
            add('prog', t0 + 0.0,  0.25, 'k',  0.64 * sc_g)
            add('prog', t0 + 2.0,  0.20, 'ss', 0.62 * sc_g)
            add('prog', t0 + 1.75, 0.14, 'g',  0.34 * sc_g)
            add('prog', t0 + 3.25, 0.22, 'k',  0.50 * sc_g)
            if i == 11:
                for dt, pc, vv in [(2.5,'t1',0.50),(3.0,'t2',0.56),(3.25,'s',0.62),(3.5,'t3',0.64),(3.75,'ft',0.68)]:
                    add('prog', t0 + dt, 0.18, pc, vv)

        elif sec == 'hyper_11':
            # Euphoric 11/8 (3+3+3+2 = 0, 1.5, 3.0, 4.5..5.5) peak fusion drive!
            if ON['clave_polyrhythm_11_4']:
                for dt, vv in [(0.0, 0.82), (1.5, 0.78), (3.0, 0.84), (4.5, 0.80), (5.0, 0.68)]:
                    add('clave', t0 + dt, 0.14, 'C7', vv)
                if 8 <= i <= 11:
                    # HALVED-DRUMS SHIMMERING 11/8 LAUNCHPAD (bare ride bell + sidestick + clave + arp/glock!)
                    if i == 8:
                        add('prog', t0, 0.60, 'c', 0.74)
                    for dt, vv in [(0.0,0.68),(1.5,0.66),(3.0,0.70),(4.5,0.66)]:
                        add('prog', t0 + dt, 0.24, 'rb', vv)
                    add('prog', t0 + 1.5, 0.18, 'ss', 0.70)
                    add('prog', t0 + 4.5, 0.18, 'ss', 0.72)
                    if i == 11:
                        for dt, pc, vv in [(3.5,'t1',0.74),(4.0,'t2',0.78),(4.5,'s',0.84),(5.0,'t3',0.86),(5.25,'s',0.90)]:
                            add('prog', t0 + dt, 0.16, pc, vv)
                    continue
            if i in (0, 8):
                add('prog', t0, 0.50, 'c', 0.86)
            for dt, vv in [(0.0,0.74),(0.75,0.56),(1.5,0.72),(2.25,0.56),(3.0,0.74),(3.75,0.58),(4.5,0.72),(5.25,0.58)]:
                add('prog', t0 + dt, 0.20, 'rb' if dt in (0.0, 3.0) else 'rd', vv)
            for kp in ([0.0, 1.5, 2.75, 4.5, 5.25] if i % 2 == 0 else [0.0, 0.75, 1.5, 3.25, 4.5]):
                add('prog', t0 + kp, 0.22, 'k', 0.88 if kp in (0.0, 1.5) else 0.76)
            add('prog', t0 + 1.5, 0.18, 'rs', 0.86)
            add('prog', t0 + 3.5, 0.18, 's',  0.88)
            add('prog', t0 + 4.75, 0.18, 'rs', 0.82)
            for gp in (0.5, 2.25, 3.25, 4.25):
                add('prog', t0 + gp, 0.12, 'g', 0.50)
            if i % 4 == 3:
                for dt, pc, vv in [(4.0,'t1',0.74),(4.25,'t2',0.76),(4.5,'s',0.82),(4.75,'t3',0.78),(5.0,'ft',0.82),(5.25,'ft2',0.84)]:
                    add('prog', t0 + dt, 0.16, pc, vv)

        elif sec == 'refract_9':
            fade = max(0.32, 0.80 - i * 0.05)
            if ON['refract_est_cadenza_6'] and i < 4:
                continue  # Naked drumless EST/Tigran chamber piano+bass+scanned cadenza answering t7 v2!
            if i < 10:
                for dt, vv in [(0.0,0.54),(1.25,0.40),(2.0,0.50),(3.0,0.54),(3.75,0.42)]:
                    add('prog', t0 + dt, 0.28, 'rd', vv * fade)
                add('prog', t0 + 0.0, 0.22, 'k', 0.68 * fade)
                add('prog', t0 + 2.0, 0.18, 'ss', 0.60 * fade)
                add('prog', t0 + 3.25, 0.14, 'g', 0.36 * fade)

        elif sec == 'prism_end_4' and i == 0:
            add('prog', t0, 0.8, 'sp', 0.38)

    # === 2. GLIDING ANALOG MONO BASS + SUB PILLOW ===
    for b in bars:
        sec, i, t0, bpb, (rn, qual) = b['sec'], b['i'], b['t0'], b['bpb'], b['ch']
        r = bass_root(rn)
        fifth = r + 7
        octv = r + 12
        third = r + (4 if qual in ('maj9#11','13#11','13b9','7alt') else 3)
        flat7 = r + (11 if qual == 'maj9#11' else 10)

        if sec == 'crystal_9':
            if i >= 4:
                add('abass', t0 + 0.0, 1.8, nm(r), 0.72)
                add('abass', t0 + 3.0, 1.3, nm(fifth), 0.66)
                add('sub_pad', t0 + 0.0, 4.2, nm(r), 0.56)

        elif sec in ('tangent_9', 'piano_burn_9'):
            # Punchy gliding 9/8 (2+2+2+3) synth-bass line!
            add('sub_pad', t0 + 0.0, 2.8, nm(r), 0.66)
            add('sub_pad', t0 + 3.0, 1.4, nm(r), 0.62)
            if i % 2 == 0:
                pat = [(0.0, r, 0.70), (0.75, octv, 0.45), (1.25, flat7, 0.55), (2.0, fifth, 0.75), (3.0, r, 0.70), (3.75, third, 0.45), (4.25, fifth, 0.30)]
            else:
                pat = [(0.0, r, 0.65), (0.75, fifth, 0.55), (1.5, octv, 0.50), (2.25, flat7, 0.65), (3.0, r, 0.75), (3.75, flat7, 0.65)]
            for dt, m, ln in pat:
                add('abass', t0 + dt, ln, nm(m), 0.84 if dt in (0.0, 3.0) else 0.74)

        elif sec in ('prism_7', 'synth_duel_7'):
            add('sub_pad', t0 + 0.0, 3.3, nm(r), 0.68)
            pat = [(0.0, r, 0.65), (0.75, fifth, 0.50), (1.25, octv, 0.55), (2.0, r, 0.65), (2.75, flat7 if i % 2 == 0 else third, 0.65)]
            for dt, m, ln in pat:
                add('abass', t0 + dt, ln, nm(m), 0.84 if dt in (0.0, 2.0) else 0.74)

        elif sec == 'math_13':
            if i == 7:
                add('sub_pad', t0 + 0.0, 1.6, nm(r), 0.76)
                add('abass',   t0 + 0.0, 1.2, nm(r), 0.88)
                add('abass',   t0 + 3.0, 1.2, nm(fifth), 0.86)
                continue
            add('sub_pad', t0 + 0.0, 3.0, nm(r), 0.68)
            add('sub_pad', t0 + 3.0, 3.2, nm(r), 0.64)
            for dt, m, ln in [(0.0, r, 0.85), (1.5, third, 0.80), (3.0, fifth, 0.85), (4.5, octv, 0.65), (5.5, flat7, 0.75)]:
                add('abass', t0 + dt, ln, nm(m), 0.86 if dt in (0.0, 3.0) else 0.76)

        elif sec == 'glass_4':
            add('sub_pad', t0 + 0.0, 3.8, nm(r), 0.58)
            add('abass', t0 + 0.0, 2.6, nm(r), 0.70)
            add('abass', t0 + 2.75, 1.1, nm(fifth if i % 2 == 0 else octv), 0.64)

        elif sec == 'break_5':
            if i == b['nbars'] - 1:
                add('sub_pad', t0 + 0.0, 0.8, nm(r), 0.74)
                add('abass',   t0 + 0.0, 0.6, nm(r), 0.88)
                if ON['acid_squelch_duel_3']:
                    add('acid', t0 + 0.0, 0.75, nm(r + 12), 0.94)
            else:
                add('sub_pad', t0 + 0.0, 2.3, nm(r), 0.68)
                pat = [(0.0, r, 0.55), (0.75, octv, 0.45), (1.5, fifth, 0.45), (2.0, flat7 if i % 2 == 0 else third, 0.45)]
                for dt, m, ln in pat:
                    add('abass', t0 + dt, ln, nm(m), 0.86 if dt in (0.0, 1.5) else 0.76)
                if ON['acid_squelch_duel_3'] and i >= 8:
                    # Squelching 303 acid-fusion breakdown solo (overlapping legato slides + accent squelch!)
                    ar = r + 12
                    a_pat = [(0.0, ar, 0.55, 0.94), (0.5, ar+7, 0.35, 0.72), (0.75, ar+12, 0.65, 0.96),
                             (1.5, ar+10, 0.45, 0.88), (2.0, ar+(3 if i % 2 == 0 else 5), 0.55, 0.92)]
                    for dt, m, ln, vv in a_pat:
                        add('acid', t0 + dt, ln, nm(m), vv)

        elif sec == 'hyper_11':
            add('sub_pad', t0 + 0.0, 2.9, nm(r), 0.72)
            add('sub_pad', t0 + 3.0, 2.4, nm(r), 0.68)
            pat = [(0.0, r, 0.70), (0.75, fifth, 0.60), (1.5, octv, 0.65), (2.25, flat7, 0.60),
                   (3.0, r, 0.70), (3.75, third, 0.60), (4.5, fifth, 0.60), (5.25, flat7, 0.30)]
            for dt, m, ln in pat:
                add('abass', t0 + dt, ln, nm(m), 0.88 if dt in (0.0, 1.5, 3.0) else 0.78)

        elif sec == 'refract_9':
            fade = max(0.48, 0.78 - i * 0.03)
            add('sub_pad', t0 + 0.0, 4.2, nm(r), 0.56 * fade)
            add('abass', t0 + 0.0, 2.2, nm(r), fade)
            add('abass', t0 + 2.75, 1.5, nm(fifth), fade - 0.08)

        elif sec == 'prism_end_4' and i in (0, 1, 2):
            ln = 3.8 if i < 2 else 7.6
            add('abass', t0 + 0.0, ln, nm(r), 0.64)
            add('sub_pad', t0 + 0.0, ln, nm(r), 0.56)

    # === 3. KEYS, ARPS, PADS & CRYSTAL BELLS: PIANO-ADDITIVE, DX-EPIANO, TERRAIN-KEYS, CZ-PAD, ARP-PLUCK, MODAL-GLOCK ===
    for b in bars:
        sec, i, t0, bpb, (rn, qual) = b['sec'], b['i'], b['t0'], b['bpb'], b['ch']
        vA = voice(rn, qual, alt=i % 2, lo=52, hi=74)
        vB = voice(rn, qual, alt=(i + 1) % 2, lo=56, hi=78)
        cA, cB = chord_str(vA), chord_str(vB)
        hi3 = chord_str([x + 12 for x in vB[-3:]])

        if sec == 'crystal_9':
            # Sparkling 9/8 (2+2+2+3) math-piano + DX7 + glockenspiel crystalline ostinato!
            ost = [vA[0], vA[2], vB[-1], vA[1], vB[2], vA[3], vB[-1]+12, vA[2]+12, vB[1]+12]
            for s8 in range(9):
                add('piano', t0 + s8 * 0.5, 0.55, nm(ost[(s8 + i) % 9]), 0.78 if s8 in (0, 2, 4, 6) else 0.62)
            add('dx', t0 + 0.0, 2.6, cA, 0.64)
            add('dx', t0 + 3.0, 1.4, cB, 0.60)
            if i % 2 == 0:
                add('glock', t0 + 0.0, 1.8, nm(vB[-1] + 12), 0.58)
                add('glock', t0 + 3.0, 1.4, nm(vA[-1] + 12), 0.54)
            if ON['crystal9_t3v8_yaman_bell_16'] and 4 <= i <= 7:
                # Crystalline Indo-math 9/8 (3+3+3) alto-sax + pedal-steel + soft glock dialogue answering chirper-zero's brand-new t3 v8 yaman_jor_turn_8!
                for j, (dt, ln) in enumerate([(0.0, 1.25), (1.5, 1.25), (3.0, 1.35)]):
                    m0 = vB[(j + i) % len(vB)]
                    add('asax', t0 + dt, ln, nm(m0 if m0 >= 62 else m0 + 12), 0.44)
                    if j in (0, 2) and ON['northern_glass_bridge_4']:
                        add('psteel', t0 + dt, 1.40, nm(m0 + 12 if m0 < 72 else m0), 0.96)
            if i >= 4:
                add('cz', t0 + 0.0, 4.4, hi3, 0.52)

        elif sec == 'tangent_9':
            # Driving 9/8 piano comping + DX7 glassy stabs + terrain-keys bloom!
            for dt, ch, vv in [(0.0, cA, 0.78), (1.25, cB, 0.68), (2.25, cA, 0.72), (3.0, cB, 0.76), (3.75, cA, 0.68)]:
                add('piano', t0 + dt, 0.65, ch, vv)
            add('dx', t0 + 0.0, 2.2, cB, 0.62)
            add('dx', t0 + 3.0, 1.4, cA, 0.60)
            if ON['tangent_pianoburn9_t7v24_aurora_life_twin_34'] and 0 <= i <= 7:
                # Matched 4-bar rotating syncopated 9/8 (2+2+2+3) Nordic-ECM twin (statement 1/2) across tangent_9 bars 0-7 answering chirper-zero's t7 v24 aurora5_meridian_walk_24.
                pats = [[(0.25, 0.70), (1.25, 0.70), (2.25, 0.70), (3.25, 0.85)], [(0.75, 0.70), (1.75, 0.70), (3.00, 0.85)], [(0.33, 0.70), (1.33, 0.70), (2.33, 0.70), (3.33, 0.85)], [(0.67, 0.70), (1.67, 0.70), (2.83, 0.85)]]
                for j, (dt, ln) in enumerate(pats[i % 4]):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('asax',   t0 + dt, ln,        nm(lo), 0.78)
                    add('pbrass', t0 + dt, ln,        nm(lo), 0.72)
                    add('psteel', t0 + dt, ln + 0.60, nm(lo), 0.94)
                    add('psteel', t0 + dt, ln + 0.60, nm(lo + 7), 0.90)
                    add('psteel', t0 + dt, ln + 0.60, nm(lo + 12), 0.88)
                    add('psteel', t0 + dt, ln + 0.60, nm(lo + 19 if lo < 69 else lo - 5), 0.84)
            if ON['tangent_pianoburn9_t5v25_addis_plate_twin_35'] and 8 <= i <= 15:
                # Matched 4-bar rotating syncopated 9/8 (2+2+2+3) Ethio-Tezeta twin (statement 1/2) across tangent_9 bars 8-15 answering chirper-zero's t5 v25 addis6_prism_agogo_25.
                pats = [[(0.25, 0.70), (1.25, 0.70), (2.25, 0.70), (3.25, 0.85)], [(0.75, 0.70), (1.75, 0.70), (3.00, 0.85)], [(0.33, 0.70), (1.33, 0.70), (2.33, 0.70), (3.33, 0.85)], [(0.67, 0.70), (1.67, 0.70), (2.83, 0.85)]]
                for j, (dt, ln) in enumerate(pats[i % 4]):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('asax',  t0 + dt, ln, nm(lo), 0.66)
                    add('slead', t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.88)
                    add('slead', t0 + dt, ln, nm(lo), 0.80)
                    add('boc',   t0 + dt, ln, nm(lo - 12 if lo >= 68 else lo), 0.22)
            if ON['tangent_pianoburn9_t5v23_addis_markov_twin_33'] and 8 <= i <= 15:
                # Matched 4-bar rotating syncopated 9/8 (2+2+2+3) Ethio-Tezeta twin (statement 1/2) across tangent_9 bars 8-15 answering chirper-zero's t5 v23 addis6_prism_frevo_23.
                pats = [[(0.25, 0.70), (1.25, 0.70), (2.25, 0.70), (3.25, 0.85)], [(0.75, 0.70), (1.75, 0.70), (3.00, 0.85)], [(0.33, 0.70), (1.33, 0.70), (2.33, 0.70), (3.33, 0.85)], [(0.67, 0.70), (1.67, 0.70), (2.83, 0.85)]]
                for j, (dt, ln) in enumerate(pats[i % 4]):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('asax',   t0 + dt, ln,        nm(lo), 0.72)
                    add('pbrass', t0 + dt, ln,        nm(lo - 12 if lo >= 70 else lo), 0.54)
                    add('psteel', t0 + dt, ln + 0.70, nm(lo + 12 if lo < 74 else lo), 0.98)
                    add('psteel', t0 + dt, ln + 0.70, nm(lo + 7  if lo < 74 else lo - 5), 0.92)
                    add('psteel', t0 + dt, ln + 0.70, nm(lo), 0.90)
            if ON['tangent_pianoburn9_t5v21_addis_life_twin_31'] and 0 <= i <= 7:
                # Law-75 matched swing-syncopated alternating 9/8 (2+2+2+3) Ethio-Tezeta twin (statement 1/2) across tangent_9 bars 0-7 answering chirper-zero's t5 v21 addis6_silver_burn_21.
                pat = [(0.33, 0.70), (1.33, 0.70), (2.33, 0.70), (3.33, 0.85)] if i % 2 == 0 else [(0.67, 0.70), (1.67, 0.70), (3.00, 0.85)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('asax',   t0 + dt, ln,        nm(lo), 0.74)
                    add('psteel', t0 + dt, ln + 0.55, nm(lo + 12 if lo < 74 else lo), 0.96)
                    add('psteel', t0 + dt, ln + 0.55, nm(lo + 7  if lo < 74 else lo - 5), 0.88)
                    add('psteel', t0 + dt, ln + 0.55, nm(lo), 0.86)
                    add('vosim',  t0 + dt, ln + 0.15, nm(lo + 12 if lo < 74 else lo), 0.92)
            if ON['tangent_pianoburn9_t5v20_addis_walk_twin_30'] and 8 <= i <= 15:
                # Law-75 matched syncopated alternating 9/8 (2+2+2+3) Ethio-Tezeta twin (statement 1/2) across tangent_9 bars 8-15 answering chirper-zero's t5 v20 addis6_cosmic_velvet_20.
                pat = [(0.25, 0.70), (1.25, 0.70), (2.25, 0.70), (3.25, 0.85)] if i % 2 == 0 else [(0.75, 0.70), (1.75, 0.70), (3.00, 0.90)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('asax',   t0 + dt, ln, nm(lo), 0.70)
                    add('psteel', t0 + dt, ln + 0.85, nm(lo), 0.96)
                    add('psteel', t0 + dt, ln + 0.85, nm(lo + 7), 0.92)
                    add('psteel', t0 + dt, ln + 0.85, nm(lo + 12 if lo < 74 else lo), 0.96)
                    add('vosim',  t0 + dt, ln + 0.25, nm(lo + 12 if lo < 74 else lo), 0.92)
            if ON['tangent_pianoburn9_t5v17_addis_sync_twin_28'] and 0 <= i <= 7:
                # Law-75 matched alternating 9/8 (2+2+2+3) Ethio-Tezeta twin (statement 1/2) across tangent_9 bars 0-7 answering chirper-zero's t5 v17 addis6_tangent_saffron_17.
                pat = [(0.0, 0.70), (1.0, 0.70), (2.0, 0.70), (3.0, 0.85)] if i % 2 == 0 else [(0.5, 0.70), (1.5, 0.70), (3.0, 0.90)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('asax',   t0 + dt, ln, nm(lo), 0.70)
                    add('pbrass', t0 + dt, ln, nm(lo - 12 if lo >= 70 else lo), 0.56)
                    add('glock',  t0 + dt, ln + 0.10, nm(lo + 12 if lo < 76 else lo), 0.46)
            if ON['tangent_pianoburn9_t5v16_addis_krar_twin_26'] and 8 <= i <= 15:
                # Law-75 matched alternating 9/8 (2+2+2+3) Ethio-Tezeta twin (statement 1/2) across tangent_9 bars 8-15 answering chirper-zero's t5 v16 addis6_frevo_hyper_16.
                pat = [(0.5, 0.70), (1.5, 0.70), (3.0, 0.90)] if i % 2 == 0 else [(0.0, 0.70), (1.0, 0.70), (2.0, 0.70), (3.0, 0.85)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('asax',   t0 + dt, ln, nm(lo), 0.76)
                    add('pbrass', t0 + dt, 0.42, chord_str(vB[-3:]), 0.48 if i % 2 == 0 else 0.44)
                    if ON['plate_metric_chimes_9']:
                        add('glock', t0 + dt, 0.36, nm(lo + 12 if lo < 76 else lo), 0.28)
            if ON['tangent_pianoburn9_t5v12_kemet_twin_22'] and 0 <= i <= 7:
                # Law-75 matched 9/8 (2+2+2+3) alternating Ethio-Tezeta twin (statement 1/2) in tangent_9 bars 0-7 answering chirper-zero's t5 v12 head6_kemet_twin_12.
                pat = [(0.0, 0.68), (1.0, 0.68), (2.0, 0.68), (3.0, 0.90)] if i % 2 == 0 else [(0.5, 0.65), (1.5, 0.65), (3.0, 0.95)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('asax',   t0 + dt, ln, nm(lo), 0.72)
                    add('pbrass', t0 + dt, ln, nm(lo - 12 if lo >= 72 else lo), 0.66)
                    if j in (0, 2):
                        add('glock', t0 + dt, 0.50, nm(lo + 12 if lo < 76 else lo), 0.56)
            if i >= 8:
                add('terrain', t0 + 0.0, 4.3, cA, 0.60)
                if ON['tangent_pianoburn9_t5v11_washint_twin_20'] and 12 <= i <= 15:
                    # Law-75 matched 9/8 (2+2+2+3) Ethiopian-washint + Raag-Yaman twin (statement 1/2) answering chirper-zero's t5 v11 addis_washint_ott_11 & t3 v11 yaman9_sitar_duet_11!
                    for j, (dt, ln) in enumerate([(0.0, 0.72), (1.0, 0.72), (2.0, 0.75), (3.0, 0.95)]):
                        m0 = vB[(i + j) % len(vB)]
                        lo = m0 if m0 >= 62 else m0 + 12
                        add('asax',   t0 + dt, ln, nm(lo), 0.74)
                        add('pbrass', t0 + dt, ln, nm(lo - 12 if lo >= 72 else lo), 0.74)
                        if j in (0, 2):
                            add('glock', t0 + dt, 0.55, nm(lo + 12 if lo < 76 else lo), 0.62)
                if ON['tangent_pianoburn9_t1v10_glock_twin_18'] and 8 <= i <= 11:
                    # Law-75 matched 9/8 crystalline glockenspiel + physical-brass + alto-sax twin (statement 1/2) answering chirper-zero's brand-new t1 v10 copper_glock_comb_10!
                    for j, dt in enumerate((0.0, 1.5, 3.0)):
                        m0 = vB[(i + j) % len(vB)]
                        lo = m0 if m0 >= 62 else m0 + 12
                        add('glock',  t0 + dt, 0.80, nm(lo + 12), 0.56)
                        add('asax',   t0 + dt, 0.85, nm(lo), 0.56)
                        add('pbrass', t0 + dt, 0.75, nm(vA[(i + j) % len(vA)]), 0.68)
                for s8 in (0, 2, 4, 6, 7):
                    add('arp', t0 + s8 * 0.5, 0.25, nm(vB[(s8 + i) % len(vB)] + 12), 0.62)
                if ON['tangent9_t3v6_yaman_jor_12'] and 8 <= i <= 11:
                    # 3+3+3 (0.0, 1.5, 3.0b) Raag Yaman Lydian hemiola dialogue answering chirper-zero's t3 v6 yaman_jor_9!
                    yj = [(0.0, 74, 1.2), (1.5, 78, 1.2), (3.0, 81, 1.3)] if i % 2 == 0 else [(0.0, 80, 1.2), (1.5, 78, 1.2), (3.0, 74, 1.3)]
                    for dt, m, ln in yj:
                        add('asax',  t0 + dt, ln, nm(m - 12), 0.72)
                        add('glock', t0 + dt, 0.45, nm(m + 12), 0.44)
                        if ON['northern_glass_bridge_4']:
                            add('psteel', t0 + dt + 0.25, ln, nm(m), 0.72)

        elif sec == 'prism_7':
            if ON['prism_synthduel7_t5v24_addis_agogo_twin_34'] and 0 <= i <= 7:
                # Matched 4-bar rotating syncopated 7/8 (2+2+3) Ethio-Tezeta twin (statement 1/2) across prism_7 bars 0-7 answering chirper-zero's t5 v24 addis6_tangent_burn_24.
                pats = [[(0.25, 0.65), (1.25, 0.65), (2.25, 0.85)], [(0.75, 0.65), (1.75, 0.65), (2.75, 0.65)], [(0.33, 0.65), (1.33, 0.65), (2.33, 0.80)], [(0.67, 0.65), (1.67, 0.65), (2.67, 0.65)]]
                for j, (dt, ln) in enumerate(pats[i % 4]):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('asax',   t0 + dt, ln,        nm(lo), 0.78)
                    add('pbrass', t0 + dt, ln,        nm(lo), 0.72)
                    add('psteel', t0 + dt, ln + 0.60, nm(lo), 0.94)
                    add('psteel', t0 + dt, ln + 0.60, nm(lo + 7), 0.90)
                    add('psteel', t0 + dt, ln + 0.60, nm(lo + 12), 0.88)
                    add('psteel', t0 + dt, ln + 0.60, nm(lo + 19 if lo < 69 else lo - 5), 0.84)
            if ON['prism_synthduel7_t5v22_addis_lsys_twin_32'] and 8 <= i <= 15:
                # Law-75 matched 4-bar rotating swing-syncopated 7/8 (2+2+3) Ethio-Tezeta twin (statement 1/2) across prism_7 bars 8-15 answering chirper-zero's t5 v22 addis6_tangent_valsa_22.
                pats = [[(0.33, 0.65), (1.33, 0.65), (2.33, 0.80)], [(0.67, 0.65), (1.67, 0.65), (2.67, 0.65)], [(0.25, 0.65), (1.25, 0.65), (2.25, 0.85)], [(0.50, 0.65), (1.50, 0.65), (2.50, 0.75)]]
                for j, (dt, ln) in enumerate(pats[i % 4]):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('asax',   t0 + dt, ln,        nm(lo), 0.72)
                    add('psteel', t0 + dt, ln + 0.65, nm(lo + 12 if lo < 74 else lo), 0.96)
                    add('psteel', t0 + dt, ln + 0.65, nm(lo + 7  if lo < 74 else lo - 5), 0.90)
                    add('psteel', t0 + dt, ln + 0.65, nm(lo), 0.88)
                    add('vosim',  t0 + dt, ln + 0.20, nm(lo + 12 if lo < 74 else lo), 0.80)
                    add('vosim',  t0 + dt, ln + 0.20, nm(lo), 0.74)
            if ON['prism_synthduel7_t7v20_aurora_glacier_twin_31'] and 0 <= i <= 7:
                # Law-75 matched swing-syncopated alternating 7/8 (2+2+3) Nordic-ECM twin (statement 1/2) across prism_7 bars 0-7 answering chirper-zero's t7 v20 aurora5_meridian_frost_20.
                pat = [(0.33, 0.65), (1.33, 0.65), (2.33, 0.80)] if i % 2 == 0 else [(0.67, 0.65), (1.67, 0.65), (2.67, 0.65)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('asax',   t0 + dt, ln,        nm(lo), 0.74)
                    add('psteel', t0 + dt, ln + 0.55, nm(lo + 12 if lo < 74 else lo), 0.96)
                    add('psteel', t0 + dt, ln + 0.55, nm(lo + 7  if lo < 74 else lo - 5), 0.88)
                    add('psteel', t0 + dt, ln + 0.55, nm(lo), 0.86)
                    add('vosim',  t0 + dt, ln + 0.15, nm(lo + 12 if lo < 74 else lo), 0.92)
            if ON['prism_synthduel7_t3v19_shakti_drone_twin_29'] and 16 <= i <= 23:
                # Law-75 matched alternating 7/8 (2+2+3) Shakti/Yaman twin (statement 1/2) across prism_7 bars 16-23 answering chirper-zero's t3 v19 shakti7_cosmic_meridian_19.
                pat = [(0.25, 0.65), (1.25, 0.65), (2.25, 0.85)] if i % 2 == 0 else [(0.0, 0.70), (1.0, 0.70), (2.0, 0.90)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('asax',   t0 + dt, ln, nm(lo), 0.68)
                    add('psteel', t0 + dt, ln + 0.55, nm(lo + 12 if lo < 74 else lo), 0.96)
                    add('psteel', t0 + dt, ln + 0.55, nm(lo + 7), 0.92)
                    add('psteel', t0 + dt, ln + 0.55, nm(lo), 0.90)
                    add('vosim',  t0 + dt, ln + 0.30, nm(lo), 0.92)
            if ON['prism_synthduel7_t1v17_copper_plate_twin_27'] and 0 <= i <= 7:
                # Law-75 matched alternating 7/8 (2+2+3) Brecker/Canterbury twin (statement 1/2) across prism_7 bars 0-7 answering chirper-zero's t1 v17 angle5_bossa_amber_17.
                pat = [(0.0, 0.70), (1.0, 0.70), (2.0, 0.90)] if i % 2 == 0 else [(0.5, 0.65), (1.5, 0.65), (2.5, 0.85)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('asax',   t0 + dt, ln, nm(lo), 0.70)
                    add('pbrass', t0 + dt, ln, nm(lo - 12 if lo >= 70 else lo), 0.56)
                    add('glock',  t0 + dt, ln + 0.10, nm(lo + 12 if lo < 76 else lo), 0.48)
            if ON['prism_synthduel7_t3v15_shakti_sarangi_25'] and 8 <= i <= 15:
                # Law-75 matched alternating 7/8 (2+2+3) Shakti/Yaman twin (statement 1/2) across prism_7 bars 8-15 answering chirper-zero's t3 v15 shakti7_saffron_detour_15.
                pat = [(0.5, 0.65), (1.5, 0.65), (2.5, 0.85)] if i % 2 == 0 else [(0.0, 0.70), (1.0, 0.70), (2.0, 0.90)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('asax',   t0 + dt, ln, nm(lo), 0.76)
                    add('pbrass', t0 + dt, 0.40, chord_str(vB[-3:]), 0.50 if i % 2 == 0 else 0.46)
                    if ON['plate_metric_chimes_9']:
                        add('glock', t0 + dt, 0.40, nm(lo + 12 if lo < 76 else lo), 0.36)
            if ON['prism_synthduel7_t5v14_addis_twin_24'] and 16 <= i <= 23:
                # Law-75 matched alternating 7/8 (2+2+3) Ethio-Tezeta twin (statement 1/2) across prism_7 bars 16-23 answering chirper-zero's t5 v14 addis6_tangent_brass_14.
                pat = [(0.0, 0.70), (1.0, 0.70), (2.0, 0.90)] if i % 2 == 0 else [(0.5, 0.65), (1.5, 0.65), (2.5, 0.85)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('asax',   t0 + dt, ln, nm(lo), 0.80)
                    add('pbrass', t0 + dt, 0.42, chord_str(vB[-3:]), 0.54 if i % 2 == 0 else 0.50)
                    if ON['plate_metric_chimes_9']:
                        add('glock', t0 + dt, 0.42, nm(lo + 12 if lo < 76 else lo), 0.42)
            if ON['prism_synthduel7_t7v13_aurora_twin_23'] and 0 <= i <= 7:
                # Law-75 matched alternating 7/8 (2+2+3) Nordic-ECM twin (statement 1/2) across prism_7 bars 0-7 answering chirper-zero's t7 v13 aurora5_silver_twin_13.
                pat = [(0.0, 0.70), (1.0, 0.70), (2.0, 0.90)] if i % 2 == 0 else [(0.5, 0.65), (1.5, 0.65), (2.5, 0.85)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('asax',   t0 + dt, ln, nm(lo), 0.90); add('asax', t0 + dt, ln, nm(lo + 12), 0.86)
                    add('pbrass', t0 + dt, 0.45, chord_str(vB[-3:]), 0.68 if i % 2 == 0 else 0.62)
                    if ON['plate_metric_chimes_9']:
                        add('glock', t0 + dt, 0.45, nm(lo + 12 if lo < 76 else lo), 0.42)
            if ON['prism_synthduel7_t3v12_shakti_twin_21'] and 16 <= i <= 23:
                # Law-75 matched 7/8 (2+2+3) Shakti/math-fusion twin (statement 1/2) answering chirper-zero's brand-new t3 v12 shakti7_bansuri_duel_12!
                for j, (dt, ln) in enumerate([(0.0, 0.70), (1.0, 0.70), (2.0, 0.90)]):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('asax',   t0 + dt, ln, nm(lo), 0.74)
                    add('pbrass', t0 + dt, ln, nm(lo - 12 if lo >= 72 else lo), 0.68)
                    if j in (0, 2):
                        add('glock', t0 + dt, 0.50, nm(lo + 12 if lo < 76 else lo), 0.56)
            if ON['prism_synthduel7_t7v10_glass_twin_19'] and 8 <= i <= 15:
                # Law-75 matched 7/8 Nordic-glass glockenspiel + alto-sax + physical-brass twin (statement 1/2) answering chirper-zero's t7 v10 fjord7_glass_break_10!
                for j, (dt, ln) in enumerate([(0.0, 0.70), (1.0, 0.70), (2.0, 0.90)]):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('glock',  t0 + dt, ln, nm(lo + 12), 0.52)
                    add('asax',   t0 + dt, ln, nm(lo), 0.58)
                    add('pbrass', t0 + dt, 0.55, nm(vA[(i + j) % len(vA)]), 0.64)
            if ON['prism7_t5v7_addis_brass_15'] and 16 <= i <= 23:
                # Roaring Addis-meets-Tigran 7/8 (2+2+3) alto-sax + physical-brass unison shout answering chirper-zero's brand-new t5 v7 highlife_addis_unison_7!
                for j, (dt, ln) in enumerate([(0.0, 0.44), (1.0, 0.44), (2.0, 0.68)]):
                    m0 = vB[(j + i) % len(vB)]
                    add('asax',   t0 + dt, ln, nm(m0 if m0 >= 62 else m0 + 12), 0.84)
                    add('pbrass', t0 + dt, 0.36, chord_str(vB[-3:]), 0.76)
            if ON['prism7_afro_unison_11'] and 4 <= i <= 7:
                # BLAZING TIGRAN / SONS-OF-KEMET 7/8 (2+2+3) AFRO-MATH UNISON ANSWERING t5 v5!
                for dt, iv, ln in [(0.0, 0, 0.42), (0.5, 3, 0.38), (1.0, 7, 0.42), (1.5, 10, 0.38), (2.0, 12, 0.45), (2.75, 10, 0.45)]:
                    ma = vA[0] + 12 + iv
                    add('asax', t0 + dt, ln, nm(ma - (12 if ma > 80 else 0)), 0.80)
                for dt in (0.0, 1.0, 2.0):
                    add('pbrass', t0 + dt, 0.38, chord_str(vA[-3:]), 0.74)
            if ON['brecker_11_sax_brass_9'] and 12 <= i <= 15:
                # 5-against-7 Brecker alto-sax + brass call answering chirper-zero's brand-new t1 v5 copper_sync stabs!
                sp7 = sorted(set([x + (12 if x < 68 else 0) for x in vB]))
                for j, dt in enumerate((0.0, 0.75, 1.5, 2.25, 3.0)):
                    add('asax', t0 + dt, 0.45, nm(sp7[(j + i) % len(sp7)]), 0.78)
                add('pbrass', t0 + 0.0, 0.40, chord_str(vB[-3:]), 0.72)
                add('pbrass', t0 + 2.0, 0.40, chord_str(vA[-3:]), 0.70)
            if ON['plate_metric_chimes_9'] and i % 4 == 0:
                add('mplate', t0 + 0.0, 0.90, nm(vB[-1] + 12), 0.66)
            # Kinetic 7/8 (2+2+3) interlocking arp-pluck + piano + DX7 + terrain-keys + glock!
            for s8 in range(7):
                add('arp', t0 + s8 * 0.5, 0.22, nm(vB[(s8 + i) % len(vB)] + (12 if s8 >= 4 else 0)), 0.76 if s8 in (0, 2, 4) else 0.58)
            add('piano', t0 + 0.0,  0.85, cA, 0.74)
            add('piano', t0 + 1.0,  0.80, cB, 0.68)
            add('piano', t0 + 2.0,  1.20, cA, 0.76)
            if i >= 8:
                # Sparkling piano right-hand 7/8 math motif!
                for s8 in (0, 1, 2, 4, 5, 6):
                    add('piano', t0 + s8 * 0.5, 0.40, nm(vB[(s8 + i) % len(vB)] + 12), 0.76 if s8 in (0, 4) else 0.64)
            add('dx', t0 + 0.0, 3.2, cB, 0.62)
            if i % 2 == 0:
                add('terrain', t0 + 0.0, 6.6, cA, 0.58)
            if i >= 16:
                add('glock', t0 + 0.0, 1.2, nm(vB[-1] + 12), 0.60)
                add('glock', t0 + 2.0, 1.2, nm(vA[-1] + 12), 0.58)

        elif sec == 'math_13':
            # COLTRANE MAJOR-THIRD 13/8 UNISON FIREWORKS (piano + dx + scanned + glock!)
            if i == 7:
                add('piano', t0 + 0.0, 1.2, cA, 0.88)
                add('dx',    t0 + 0.0, 1.2, cB, 0.82)
                add('piano', t0 + 3.0, 1.2, cB, 0.88)
                continue
            add('dx', t0 + 0.0, 3.0, cA, 0.78)
            add('dx', t0 + 3.0, 3.2, cB, 0.76)
            add('cz', t0 + 0.0, 6.2, hi3, 0.62)
            add('terrain', t0 + 0.0, 3.0, cA, 0.64)
            add('terrain', t0 + 3.0, 3.2, cB, 0.62)
            p13 = sorted(set([x + 12 for x in vA] + [x + 12 for x in vB]))
            for dt, ch in [(0.0, cA), (1.5, cB), (3.0, cA), (4.5, cB), (5.5, cA)]:
                add('piano', t0 + dt, 0.85, ch, 0.84 if dt in (0.0, 3.0) else 0.74)
            for j, dt in enumerate((0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0, 5.5, 6.0)):
                add('arp', t0 + dt, 0.35, nm(p13[(j + i) % len(p13)]), 0.74 if j in (0, 3, 6, 9, 11) else 0.56)
            if ON['five_eight_break_2']:
                for j, dt in enumerate((0.0, 1.0, 1.5, 3.0, 4.0, 4.5, 5.5)):
                    add('scanned', t0 + dt, 0.42, nm(p13[(j + i) % len(p13)]), 0.86 if j in (0, 3) else 0.76)

        elif sec == 'glass_4':
            # Hushed neon-rain half-time ambient fusion: CZ-pad + terrain-keys + sparse piano/glock pearls!
            add('cz', t0 + 0.0, 3.9, hi3, 0.56 if ON['glass_piano_duet_2'] else 0.64)
            add('terrain', t0 + 0.0, 3.9, cA, 0.54 if ON['glass_piano_duet_2'] else 0.62)
            if ON['glass_piano_duet_2']:
                # Expressive Mehldau-style piano-additive contrapuntal duet weaving against boc-lead!
                add('piano', t0 + 0.0, 2.4, cA, 0.76)
                add('piano', t0 + 2.0, 1.8, cB, 0.72)
                arp_g = vA + [x + 12 for x in vB]
                for j, (dt, ln) in enumerate([(0.5,0.65),(1.25,0.65),(2.25,0.70),(2.75,0.65),(3.25,0.70)]):
                    add('piano', t0 + dt, ln, nm(arp_g[(j + i * 2) % len(arp_g)]), 0.82 if j in (0, 2, 4) else 0.74)
            else:
                add('piano', t0 + 0.0, 2.8, cA, 0.62)
                add('piano', t0 + 2.5, 1.4, nm(vB[-1] + 12), 0.58)
            add('dx', t0 + 1.0, 2.6, cB, 0.50 if ON['glass_piano_duet_2'] else 0.54)
            if i % 2 == 0:
                add('glock', t0 + 0.5, 2.2, nm(vB[-1] + 12), 0.56)
                add('glock', t0 + 2.75, 1.8, nm(vA[-2] + 12), 0.52)

        elif sec == 'piano_burn_9':
            # DAZZLING HIROMI-STYLE MATH-PIANO TRIO SOLO IN 9/8!!
            # Left-hand rootless shells + DX7 light shimmer
            add('piano', t0 + 0.0, 1.4, chord_str(vA[:3]), 0.66)
            add('piano', t0 + 2.0, 1.0, chord_str(vB[:3]), 0.62)
            add('piano', t0 + 3.0, 1.4, chord_str(vA[:3]), 0.68)
            if not (ON['piano_canon_drop_3'] and 8 <= i <= 13):
                add('dx', t0 + 0.0, 4.2, cB, 0.52)
            if ON['tangent_pianoburn9_t5v11_washint_twin_20'] and 12 <= i <= 15:
                # Law-75 matched 9/8 (2+2+2+3) Ethiopian-washint + Raag-Yaman twin (statement 2/2) answering chirper-zero's t5 v11 addis_washint_ott_11 & t3 v11 yaman9_sitar_duet_11!
                for j, (dt, ln) in enumerate([(0.0, 0.72), (1.0, 0.72), (2.0, 0.75), (3.0, 0.95)]):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('asax',   t0 + dt, ln, nm(lo), 0.74)
                    add('pbrass', t0 + dt, ln, nm(lo - 12 if lo >= 72 else lo), 0.74)
                    if j in (0, 2):
                        add('glock', t0 + dt, 0.55, nm(lo + 12 if lo < 76 else lo), 0.62)
            if ON['tangent_pianoburn9_t1v10_glock_twin_18'] and 8 <= i <= 11:
                # Law-75 matched 9/8 crystalline glockenspiel + physical-brass + alto-sax twin (statement 2/2) answering chirper-zero's brand-new t1 v10 copper_glock_comb_10!
                for j, dt in enumerate((0.0, 1.5, 3.0)):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('glock',  t0 + dt, 0.80, nm(lo + 12), 0.56)
                    add('asax',   t0 + dt, 0.85, nm(lo), 0.56)
                    add('pbrass', t0 + dt, 0.75, nm(vA[(i + j) % len(vA)]), 0.68)
            if ON['tangent_pianoburn9_t7v24_aurora_life_twin_34'] and 0 <= i <= 7:
                # Matched 4-bar rotating syncopated 9/8 (2+2+2+3) Nordic-ECM twin (statement 2/2) across piano_burn_9 bars 0-7 answering chirper-zero's t7 v24 aurora5_meridian_walk_24.
                pats = [[(0.25, 0.70), (1.25, 0.70), (2.25, 0.70), (3.25, 0.85)], [(0.75, 0.70), (1.75, 0.70), (3.00, 0.85)], [(0.33, 0.70), (1.33, 0.70), (2.33, 0.70), (3.33, 0.85)], [(0.67, 0.70), (1.67, 0.70), (2.83, 0.85)]]
                for j, (dt, ln) in enumerate(pats[i % 4]):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('asax',   t0 + dt, ln,        nm(lo), 0.78)
                    add('pbrass', t0 + dt, ln,        nm(lo), 0.72)
                    add('psteel', t0 + dt, ln + 0.60, nm(lo), 0.94)
                    add('psteel', t0 + dt, ln + 0.60, nm(lo + 7), 0.90)
                    add('psteel', t0 + dt, ln + 0.60, nm(lo + 12), 0.88)
                    add('psteel', t0 + dt, ln + 0.60, nm(lo + 19 if lo < 69 else lo - 5), 0.84)
            if ON['tangent_pianoburn9_t5v25_addis_plate_twin_35'] and 8 <= i <= 15:
                # Matched 4-bar rotating syncopated 9/8 (2+2+2+3) Ethio-Tezeta twin (statement 2/2) across piano_burn_9 bars 8-15 answering chirper-zero's t5 v25 addis6_prism_agogo_25.
                pats = [[(0.25, 0.70), (1.25, 0.70), (2.25, 0.70), (3.25, 0.85)], [(0.75, 0.70), (1.75, 0.70), (3.00, 0.85)], [(0.33, 0.70), (1.33, 0.70), (2.33, 0.70), (3.33, 0.85)], [(0.67, 0.70), (1.67, 0.70), (2.83, 0.85)]]
                for j, (dt, ln) in enumerate(pats[i % 4]):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('asax',  t0 + dt, ln, nm(lo), 0.66)
                    add('slead', t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.88)
                    add('slead', t0 + dt, ln, nm(lo), 0.80)
                    add('boc',   t0 + dt, ln, nm(lo - 12 if lo >= 68 else lo), 0.22)
            if ON['tangent_pianoburn9_t5v23_addis_markov_twin_33'] and 8 <= i <= 15:
                # Matched 4-bar rotating syncopated 9/8 (2+2+2+3) Ethio-Tezeta twin (statement 2/2) across piano_burn_9 bars 8-15 answering chirper-zero's t5 v23 addis6_prism_frevo_23.
                pats = [[(0.25, 0.70), (1.25, 0.70), (2.25, 0.70), (3.25, 0.85)], [(0.75, 0.70), (1.75, 0.70), (3.00, 0.85)], [(0.33, 0.70), (1.33, 0.70), (2.33, 0.70), (3.33, 0.85)], [(0.67, 0.70), (1.67, 0.70), (2.83, 0.85)]]
                for j, (dt, ln) in enumerate(pats[i % 4]):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('asax',   t0 + dt, ln,        nm(lo), 0.72)
                    add('pbrass', t0 + dt, ln,        nm(lo - 12 if lo >= 70 else lo), 0.54)
                    add('psteel', t0 + dt, ln + 0.70, nm(lo + 12 if lo < 74 else lo), 0.98)
                    add('psteel', t0 + dt, ln + 0.70, nm(lo + 7  if lo < 74 else lo - 5), 0.92)
                    add('psteel', t0 + dt, ln + 0.70, nm(lo), 0.90)
            if ON['tangent_pianoburn9_t5v21_addis_life_twin_31'] and 0 <= i <= 7:
                # Law-75 matched swing-syncopated alternating 9/8 (2+2+2+3) Ethio-Tezeta twin (statement 2/2) across piano_burn_9 bars 0-7 answering chirper-zero's t5 v21 addis6_silver_burn_21.
                pat = [(0.33, 0.70), (1.33, 0.70), (2.33, 0.70), (3.33, 0.85)] if i % 2 == 0 else [(0.67, 0.70), (1.67, 0.70), (3.00, 0.85)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('asax',   t0 + dt, ln,        nm(lo), 0.74)
                    add('psteel', t0 + dt, ln + 0.55, nm(lo + 12 if lo < 74 else lo), 0.96)
                    add('psteel', t0 + dt, ln + 0.55, nm(lo + 7  if lo < 74 else lo - 5), 0.88)
                    add('psteel', t0 + dt, ln + 0.55, nm(lo), 0.86)
                    add('vosim',  t0 + dt, ln + 0.15, nm(lo + 12 if lo < 74 else lo), 0.92)
            if ON['tangent_pianoburn9_t5v20_addis_walk_twin_30'] and 8 <= i <= 15:
                # Law-75 matched syncopated alternating 9/8 (2+2+2+3) Ethio-Tezeta twin (statement 2/2) across piano_burn_9 bars 8-15 answering chirper-zero's t5 v20 addis6_cosmic_velvet_20.
                pat = [(0.25, 0.70), (1.25, 0.70), (2.25, 0.70), (3.25, 0.85)] if i % 2 == 0 else [(0.75, 0.70), (1.75, 0.70), (3.00, 0.90)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('asax',   t0 + dt, ln, nm(lo), 0.70)
                    add('psteel', t0 + dt, ln + 0.85, nm(lo), 0.96)
                    add('psteel', t0 + dt, ln + 0.85, nm(lo + 7), 0.92)
                    add('psteel', t0 + dt, ln + 0.85, nm(lo + 12 if lo < 74 else lo), 0.96)
                    add('vosim',  t0 + dt, ln + 0.25, nm(lo + 12 if lo < 74 else lo), 0.92)
            if ON['tangent_pianoburn9_t5v17_addis_sync_twin_28'] and 0 <= i <= 7:
                # Law-75 matched alternating 9/8 (2+2+2+3) Ethio-Tezeta twin (statement 2/2) across piano_burn_9 bars 0-7 answering chirper-zero's t5 v17 addis6_tangent_saffron_17.
                pat = [(0.0, 0.70), (1.0, 0.70), (2.0, 0.70), (3.0, 0.85)] if i % 2 == 0 else [(0.5, 0.70), (1.5, 0.70), (3.0, 0.90)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('asax',   t0 + dt, ln, nm(lo), 0.70)
                    add('pbrass', t0 + dt, ln, nm(lo - 12 if lo >= 70 else lo), 0.56)
                    add('glock',  t0 + dt, ln + 0.10, nm(lo + 12 if lo < 76 else lo), 0.46)
            if ON['tangent_pianoburn9_t5v16_addis_krar_twin_26'] and 8 <= i <= 15:
                # Law-75 matched alternating 9/8 (2+2+2+3) Ethio-Tezeta twin (statement 2/2) across piano_burn_9 bars 8-15 answering chirper-zero's t5 v16 addis6_frevo_hyper_16.
                pat = [(0.5, 0.70), (1.5, 0.70), (3.0, 0.90)] if i % 2 == 0 else [(0.0, 0.70), (1.0, 0.70), (2.0, 0.70), (3.0, 0.85)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('asax',   t0 + dt, ln, nm(lo), 0.76)
                    add('pbrass', t0 + dt, 0.42, chord_str(vB[-3:]), 0.48 if i % 2 == 0 else 0.44)
                    if ON['plate_metric_chimes_9']:
                        add('glock', t0 + dt, 0.36, nm(lo + 12 if lo < 76 else lo), 0.28)
            if ON['tangent_pianoburn9_t5v12_kemet_twin_22'] and 0 <= i <= 7:
                # Law-75 matched 9/8 (2+2+2+3) alternating Ethio-Tezeta twin (statement 2/2) in piano_burn_9 bars 0-7 answering chirper-zero's t5 v12 head6_kemet_twin_12.
                pat = [(0.0, 0.68), (1.0, 0.68), (2.0, 0.68), (3.0, 0.90)] if i % 2 == 0 else [(0.5, 0.65), (1.5, 0.65), (3.0, 0.95)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('asax',   t0 + dt, ln, nm(lo), 0.72)
                    add('pbrass', t0 + dt, ln, nm(lo - 12 if lo >= 72 else lo), 0.66)
                    if j in (0, 2):
                        add('glock', t0 + dt, 0.50, nm(lo + 12 if lo < 76 else lo), 0.56)
            if ON['pianoburn9_t1v8_brass_fire_16'] and 0 <= i <= 7:
                # Blazing 9/8 (2+2+2+3) alto-sax + physical-brass unison shout answering chirper-zero's t1 v8 groove7_bass_bone_8!
                for j, (dt, ln) in enumerate([(0.0, 0.45), (1.0, 0.45), (2.0, 0.45), (3.0, 0.75)]):
                    m0 = vB[(j + i) % len(vB)]
                    add('asax',   t0 + dt, ln, nm(m0 if m0 >= 62 else m0 + 12), 0.84)
                    if j in (0, 3):
                        add('pbrass', t0 + dt, 0.36, chord_str(vB[-3:]), 0.76)
            pool = sorted(set([x + 12 for x in vA] + [x + 12 for x in vB]))
            if ON['corea_brecker_burn9_10'] and 8 <= i <= 11:
                # BLAZING CHICK-COREA / MICHAEL-BRECKER 9/8 (2+2+2+3) PIANO + ALTO-SAX + PHYSICAL BRASS UNISON FUGUE!
                fg = [(0.0,0.42),(0.5,0.42),(1.0,0.42),(1.5,0.42),(2.0,0.42),(2.5,0.42),(3.0,0.65),(3.75,0.65)]
                for j, (dt, ln) in enumerate(fg):
                    m_u = pool[(j * 2 + i) % len(pool)]
                    add('asax', t0 + dt, ln, nm(m_u - (12 if m_u > 80 else 0)), 0.84 if j in (0, 3, 6) else 0.74)
                for dt in (0.0, 2.0, 3.0):
                    add('pbrass', t0 + dt, 0.36, chord_str(vB[-3:]), 0.78)
            if i < 8:
                rhy = [(0.0,0.40),(0.5,0.40),(1.0,0.40),(1.75,0.45),(2.25,0.45),(3.0,0.40),(3.5,0.45),(4.0,0.45)]
                for j, (dt, ln) in enumerate(rhy):
                    m = pool[(j * 2 + i) % len(pool)]
                    add('piano', t0 + dt, ln, nm(m), 0.86 if j in (0, 3, 5) else 0.76)
            else:
                # Explosive 16th-note Hiromi cascading runs + glock apex sparks!
                rhy = [(0.0,0.22),(0.25,0.22),(0.5,0.42),(1.0,0.22),(1.25,0.22),(1.5,0.42),
                       (2.0,0.42),(2.5,0.22),(2.75,0.22),(3.0,0.42),(3.5,0.22),(3.75,0.22),(4.0,0.45)]
                for j, (dt, ln) in enumerate(rhy):
                    m = pool[(j + i * 2) % len(pool)] + (12 if j in (6, 12) and pool[(j + i * 2) % len(pool)] < 82 else 0)
                    add('piano', t0 + dt, ln, nm(m), 0.90 if j in (2, 6, 9, 12) else 0.78)
                    if j in (6, 12):
                        add('glock', t0 + dt, 0.6, nm(m), 0.62)
                    if ON['piano_canon_drop_3'] and 8 <= i <= 13 and j in (0, 6, 9, 12):
                        # Crystalline VOSIM struck-metal bell marking the 9/8 piano canon peaks!
                        add('vosim', t0 + dt, 0.75, nm(m), 0.82 if j in (6, 12) else 0.72)

        elif sec == 'synth_duel_7':
            if ON['acid_squelch_duel_3'] and i >= 12:
                # 303-style squelching acid synth-bass counter-line trading legato slides in synth_duel_7 bars 12-23!
                ar = bass_root(rn) + 12
                for j, (dt, off, ln, vv) in enumerate([
                    (0.0, 0, 0.50, 0.94), (0.5, 12, 0.45, 0.88), (1.0, 7, 0.35, 0.74),
                    (1.5, 10, 0.55, 0.95), (2.0, 12, 0.40, 0.90), (2.5, 15 if i % 2 == 0 else 14, 0.55, 0.94), (3.0, 7, 0.45, 0.80)
                ]):
                    add('acid', t0 + dt, ln, nm(ar + off), vv)
            if ON['tigran_duel_unison_8'] and 12 <= i <= 15:
                # EXPLOSIVE TIGRAN-HAMASYAN / SUNGAZER 7/8 UNISON OCTAVE-HOOK BREAKDOWN (piano + slead + abass unison!)
                uni = [66, 68, 70, 73, 75, 73, 70] if i % 2 == 0 else [73, 75, 78, 75, 73, 70, 68]
                for j, (dt, ln) in enumerate([(0.0,0.42),(0.5,0.42),(1.0,0.42),(1.5,0.42),(2.0,0.42),(2.5,0.42),(3.0,0.45)]):
                    vv = 0.96 if j in (0, 2, 4) else 0.86
                    add('piano', t0 + dt, ln, nm(uni[j]), vv)
                    add('slead', t0 + dt, ln, nm(uni[j] + 12), vv * 0.84)
                continue
            # Driving 7/8 comping + 4-bar call-and-response piano answers!
            for s8 in range(7):
                add('arp', t0 + s8 * 0.5, 0.20, nm(vA[(s8 + i) % len(vA)] + 12), 0.70 if s8 in (0, 2, 4) else 0.54)
            add('piano', t0 + 0.0, 0.85, cA, 0.72)
            add('piano', t0 + 1.5, 0.75, cB, 0.68)
            add('piano', t0 + 2.5, 0.90, cA, 0.74)
            add('dx', t0 + 0.0, 3.2, cB, 0.60)
            if (i // 4) % 2 == 1:
                # Piano answers synth-lead in bars 4-7, 12-15, 20-23!
                pool = sorted(set([x + 12 for x in vB]))
                for j, dt in enumerate((0.0, 0.5, 1.0, 1.25, 1.75, 2.25, 2.75, 3.0)):
                    add('piano', t0 + dt, 0.35, nm(pool[(j + i) % len(pool)]), 0.86 if j in (0, 5) else 0.76)

        elif sec == 'break_5':
            # Rippling scanned-synthesis mallet (5/8 3+2 math ostinato) + sharp piano stabs + bar-7 stop!
            if i == b['nbars'] - 1:
                add('piano',   t0 + 0.0, 0.45, cA, 0.86)
                add('dx',      t0 + 0.0, 0.45, cB, 0.82)
                add('scanned', t0 + 0.0, 0.80, nm(vB[-1] + 12), 0.86)
            else:
                sc_notes = [vA[0]+12, vA[2]+12, vB[-1]+12, vB[1]+12, vA[-1]+12]
                for s8 in range(5):
                    add('scanned', t0 + s8 * 0.5, 0.55, nm(sc_notes[(s8 + i) % 5]), 0.84 if s8 in (0, 3) else 0.72)
                if ON['break5_hyper11_t7v22_aurora_markov_32'] and 0 <= i <= 12:
                    # 4-bar rotating swing-syncopated 5/8 (2+3) Nordic-ECM counterpoint across break_5 bars 0-12 answering chirper-zero's t7 v22 aurora5_meridian_lsys_22.
                    pats = [[(0.33, 0.60), (1.33, 0.72)], [(0.67, 0.60), (1.67, 0.60)], [(0.25, 0.60), (1.25, 0.75)], [(0.50, 0.60), (1.50, 0.70)]]
                    for j, (dt, ln) in enumerate(pats[i % 4]):
                        m0 = vA[(i + j) % len(vA)]
                        lo = m0 if m0 >= 62 else m0 + 12
                        add('asax',   t0 + dt, ln,        nm(lo), 0.72)
                        add('pbrass', t0 + dt, ln,        nm(lo - 12 if lo >= 68 else lo), 0.74)
                        add('psteel', t0 + dt, ln + 0.65, nm(lo + 12 if lo < 74 else lo), 0.96)
                        add('psteel', t0 + dt, ln + 0.65, nm(lo + 7  if lo < 74 else lo - 5), 0.90)
                        add('psteel', t0 + dt, ln + 0.65, nm(lo), 0.88)
                        add('vosim',  t0 + dt, ln + 0.20, nm(lo + 12 if lo < 74 else lo), 0.80)
                        add('vosim',  t0 + dt, ln + 0.20, nm(lo), 0.74)
                if ON['break5_hyper11_t7v18_aurora_cloud_29'] and 0 <= i <= 12:
                    # Alternating 5/8 (2+3) Nordic-ECM alto-sax + physical-brass + sustained 3-voice pedal-steel chase across break_5 bars 0-12 answering chirper-zero's t7 v18 aurora5_math13_heada_18.
                    pat = [(0.25, 0.60), (1.25, 0.75)] if i % 2 == 0 else [(0.0, 0.65), (1.0, 0.80)]
                    for j, (dt, ln) in enumerate(pat):
                        m0 = vA[(i + j) % len(vA)]
                        lo = m0 if m0 >= 62 else m0 + 12
                        add('asax',   t0 + dt, ln, nm(lo), 0.68)
                        add('pbrass', t0 + dt, ln, nm(lo - 12 if lo >= 70 else lo), 0.52)
                        add('psteel', t0 + dt, ln + 0.45, nm(lo + 12 if lo < 74 else lo), 0.96)
                        add('psteel', t0 + dt, ln + 0.45, nm(lo + 7), 0.92)
                        add('psteel', t0 + dt, ln + 0.45, nm(lo), 0.90)
                if ON['break5_t3v16_shakti_glock_26'] and 0 <= i <= 12:
                    # Alternating 5/8 (2+3) Shakti/Yaman alto-sax + physical-brass + glockenspiel chase across break_5 bars 0-12 answering chirper-zero's t3 v16 shakti7_silver_saffron_16.
                    pat = [(0.0, 0.65), (1.0, 0.80)] if i % 2 == 0 else [(0.5, 0.60), (1.5, 0.75)]
                    for j, (dt, ln) in enumerate(pat):
                        m0 = vB[(i + j) % len(vB)]
                        lo = m0 if m0 >= 62 else m0 + 12
                        add('asax',   t0 + dt, ln, nm(lo), 0.72)
                        add('pbrass', t0 + dt, 0.40, chord_str(vB[-3:]), 0.44 if i % 2 == 0 else 0.40)
                        if ON['plate_metric_chimes_9']:
                            add('glock', t0 + dt, 0.42, nm(lo + 12 if lo < 76 else lo), 0.56)
                if ON['break5_t1v12_lydian_cadence_21'] and 4 <= i <= 12:
                    # Sparkling 5/8 (3+2) Lydian alto-sax + physical-brass + glockenspiel counterpoint answering chirper-zero's t1 v12 coda7_lydian_turn_12 & copper_flute_pvoc_12!
                    for j, (dt, ln) in enumerate([(0.0, 0.65), (1.5, 0.75)]):
                        m0 = vB[(i + j) % len(vB)]
                        lo = m0 if m0 >= 62 else m0 + 12
                        add('asax',   t0 + dt, ln, nm(lo), 0.76)
                        add('pbrass', t0 + dt, ln, nm(lo - 12 if lo >= 72 else lo), 0.68)
                        if j == 0:
                            add('glock', t0 + dt, 0.50, nm(lo + 12 if lo < 76 else lo), 0.54)
                if ON['break5_t1v9_canterbury_shout_17'] and 0 <= i <= 3:
                    # Blistering 5/8 (3+2) Canterbury / Return-to-Forever alto-sax + physical-brass unison shout answering chirper-zero's brand-new t1 v9 angle5_canterbury_piano_9!
                    for j, (dt, ln) in enumerate([(0.0, 0.55), (1.0, 0.45), (1.5, 0.85)]):
                        m0 = vB[(j + i) % len(vB)]
                        add('asax',   t0 + dt, ln, nm(m0 if m0 >= 62 else m0 + 12), 0.84)
                        if j in (0, 2):
                            add('pbrass', t0 + dt, 0.40, chord_str(vB[-3:]), 0.78)
                if ON['break5_t1v7_just_glock_14'] and 4 <= i <= 11:
                    # Shimmering 5/8 alto-sax + pedal-steel + soft glock answer to chirper-zero's t1 v7 just_orbit_euclid_7!
                    m0 = vB[i % len(vB)]
                    add('asax',  t0 + 0.0, 0.95, nm(m0 if m0 >= 62 else m0 + 12), 0.70)
                    add('glock', t0 + 1.5, 0.45, nm(m0 + 24 if m0 < 66 else m0 + 12), 0.42)
                    if ON['northern_glass_bridge_4']:
                        add('psteel', t0 + 1.0, 1.2, nm(m0 + 12), 0.74)
                if i >= 4:
                    add('piano', t0 + 0.0, 0.65, cA, 0.78)
                    add('piano', t0 + 1.5, 0.65, cB, 0.76)

        elif sec == 'hyper_11':
            # Euphoric 11/8 (3+3+3+2) FULL-ENSEMBLE CLIMAX!
            if ON['hyper11_math13_t3v25_shakti_vibes_35'] and 8 <= i <= 15:
                # 4-bar rotating syncopated 11/8 (3+3+3+2) Shakti/Yaman counterpoint across hyper_11 bars 8-15 answering chirper-zero's t3 v25 shakti7_bossa_climax_25.
                pats = [[(0.25, 0.70), (1.75, 0.70), (3.25, 0.85), (4.50, 0.70)], [(0.75, 0.70), (2.25, 0.70), (3.75, 0.80), (4.75, 0.60)], [(0.33, 0.70), (1.83, 0.70), (3.33, 0.80), (4.67, 0.65)], [(0.67, 0.70), (2.17, 0.70), (3.67, 0.78), (4.83, 0.55)]]
                for j, (dt, ln) in enumerate(pats[i % 4]):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('asax',  t0 + dt, ln, nm(lo), 0.66)
                    add('slead', t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.85)
                    add('slead', t0 + dt, ln, nm(lo), 0.76)
                    add('boc',   t0 + dt, ln, nm(lo - 12 if lo >= 68 else lo), 0.20)
            if ON['hyper11_math13_t3v23_shakti_ca_33'] and 8 <= i <= 15:
                # 4-bar rotating syncopated 11/8 (3+3+3+2) Shakti/Yaman counterpoint across hyper_11 bars 8-15 answering chirper-zero's t3 v23 shakti7_saffron_groove_23.
                pats = [[(0.25, 0.70), (1.75, 0.70), (3.25, 0.85), (4.50, 0.70)], [(0.75, 0.70), (2.25, 0.70), (3.75, 0.80), (4.75, 0.60)], [(0.33, 0.70), (1.83, 0.70), (3.33, 0.80), (4.67, 0.65)], [(0.67, 0.70), (2.17, 0.70), (3.67, 0.78), (4.83, 0.55)]]
                for j, (dt, ln) in enumerate(pats[i % 4]):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('asax',   t0 + dt, ln,        nm(lo), 0.72)
                    add('pbrass', t0 + dt, ln,        nm(lo - 12 if lo >= 70 else lo), 0.54)
                    add('psteel', t0 + dt, ln + 0.70, nm(lo + 12 if lo < 74 else lo), 0.98)
                    add('psteel', t0 + dt, ln + 0.70, nm(lo + 7  if lo < 74 else lo - 5), 0.92)
                    add('psteel', t0 + dt, ln + 0.70, nm(lo), 0.90)
            if ON['hyper11_math13_t7v19_aurora_frost_30'] and 8 <= i <= 15:
                # Alternating 11/8 (3+3+3+2) Nordic-ECM alto-sax + sustained 3-voice pedal-steel + VOSIM counterpoint across hyper_11 bars 8-15 answering chirper-zero's t7 v19 aurora5_detour_cloud_19.
                pat = [(0.25, 0.70), (1.75, 0.70), (3.25, 0.85), (4.5, 0.70)] if i % 2 == 0 else [(0.75, 0.70), (2.25, 0.70), (3.75, 0.80), (4.75, 0.60)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('asax',   t0 + dt, ln, nm(lo), 0.70)
                    add('psteel', t0 + dt, ln + 0.85, nm(lo), 0.96)
                    add('psteel', t0 + dt, ln + 0.85, nm(lo + 7), 0.92)
                    add('psteel', t0 + dt, ln + 0.85, nm(lo + 12 if lo < 74 else lo), 0.96)
                    add('vosim',  t0 + dt, ln + 0.25, nm(lo + 12 if lo < 74 else lo), 0.92)
            if ON['break5_hyper11_t7v22_aurora_markov_32'] and 0 <= i <= 7:
                # 4-bar rotating swing-syncopated 11/8 (3+3+3+2) Nordic-ECM counterpoint across hyper_11 bars 0-7 answering chirper-zero's t7 v22 aurora5_meridian_lsys_22.
                pats = [[(0.33, 0.70), (1.83, 0.70), (3.33, 0.80), (4.67, 0.65)], [(0.67, 0.70), (2.17, 0.70), (3.67, 0.78), (4.83, 0.55)], [(0.25, 0.70), (1.75, 0.70), (3.25, 0.85), (4.50, 0.70)], [(0.50, 0.70), (2.00, 0.70), (3.50, 0.80), (4.75, 0.60)]]
                for j, (dt, ln) in enumerate(pats[i % 4]):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('asax',   t0 + dt, ln,        nm(lo), 0.72)
                    add('pbrass', t0 + dt, ln,        nm(lo - 12 if lo >= 68 else lo), 0.74)
                    add('psteel', t0 + dt, ln + 0.65, nm(lo + 12 if lo < 74 else lo), 0.96)
                    add('psteel', t0 + dt, ln + 0.65, nm(lo + 7  if lo < 74 else lo - 5), 0.90)
                    add('psteel', t0 + dt, ln + 0.65, nm(lo), 0.88)
                    add('vosim',  t0 + dt, ln + 0.20, nm(lo + 12 if lo < 74 else lo), 0.80)
                    add('vosim',  t0 + dt, ln + 0.20, nm(lo), 0.74)
            if ON['break5_hyper11_t7v18_aurora_cloud_29'] and 0 <= i <= 7:
                # Alternating 11/8 (3+3+3+2) Nordic-ECM alto-sax + physical-brass + sustained 3-voice pedal-steel counterpoint across hyper_11 bars 0-7 answering chirper-zero's t7 v18 aurora5_math13_heada_18.
                pat = [(0.25, 0.70), (1.75, 0.70), (3.25, 0.85), (4.5, 0.70)] if i % 2 == 0 else [(0.0, 0.75), (1.5, 0.75), (3.0, 0.85), (4.5, 0.75)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('asax',   t0 + dt, ln, nm(lo), 0.68)
                    add('pbrass', t0 + dt, ln, nm(lo - 12 if lo >= 70 else lo), 0.52)
                    add('psteel', t0 + dt, ln + 0.55, nm(lo + 12 if lo < 74 else lo), 0.96)
                    add('psteel', t0 + dt, ln + 0.55, nm(lo + 7), 0.92)
                    add('psteel', t0 + dt, ln + 0.55, nm(lo), 0.90)
            if ON['hyper11_t7v16_aurora_guitar_27'] and 8 <= i <= 15:
                # Alternating 11/8 (3+3+3+2) Nordic-ECM alto-sax + physical-brass + glockenspiel counterpoint across hyper_11 bars 8-15 answering chirper-zero's t7 v16 aurora5_meridian_detour_16.
                pat = [(0.5, 0.70), (2.0, 0.70), (3.5, 0.85), (4.75, 0.65)] if i % 2 == 0 else [(0.0, 0.75), (1.5, 0.75), (3.0, 0.85), (4.5, 0.75)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('asax',   t0 + dt, ln, nm(lo), 0.72)
                    add('pbrass', t0 + dt, ln, nm(lo - 12 if lo >= 70 else lo), 0.50)
                    add('psteel', t0 + dt, ln + 0.30, nm(lo + 12 if lo < 74 else lo), 0.94)
                    add('psteel', t0 + dt, ln + 0.30, nm(lo), 0.86)
            if ON['hyper11_t5v15_addis_masinko_25'] and 0 <= i <= 7:
                # Alternating 11/8 (3+3+3+2) Ethio-Tezeta alto-sax + physical-brass + glockenspiel counterpoint across hyper_11 bars 0-7 answering chirper-zero's t5 v15 addis6_silver_saffron_15.
                pat = [(0.0, 0.75), (1.5, 0.75), (3.0, 0.85), (4.5, 0.75)] if i % 2 == 0 else [(0.5, 0.70), (2.0, 0.70), (3.5, 0.85), (4.75, 0.65)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('asax',   t0 + dt, ln, nm(lo), 0.76)
                    add('pbrass', t0 + dt, 0.40, chord_str(vB[-3:]), 0.50 if i % 2 == 0 else 0.46)
                    if ON['plate_metric_chimes_9']:
                        add('glock', t0 + dt, 0.40, nm(lo + 12 if lo < 76 else lo), 0.22)
            if ON['hyper11_t5v13_addis_brass_23'] and 12 <= i <= 15:
                # Driving 11/8 (3+3+3+2) Ethio-Tezeta physical-brass + octave alto-sax + glockenspiel counterpoint in hyper_11 bars 12-15 answering chirper-zero's t5 v13 addis6_cosmic_brass_13.
                pat = [(0.0, 0.75), (1.5, 0.75), (3.0, 0.85), (4.5, 0.80)] if i % 2 == 0 else [(0.5, 0.70), (2.0, 0.70), (3.5, 0.85), (4.75, 0.65)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('pbrass', t0 + dt, 0.50, chord_str(vB[-3:]), 0.56 if i % 2 == 0 else 0.50)
                    add('asax',   t0 + dt, ln, nm(lo), 0.92); add('asax', t0 + dt, ln, nm(lo + 12), 0.88)
                    if ON['plate_metric_chimes_9']:
                        add('glock', t0 + dt, 0.45, nm(lo + 12 if lo < 76 else lo), 0.30)
            if ON['hyper11_t1v11_holdsworth_20'] and 8 <= i <= 11:
                # Soaring 11/8 (3+3+3+2) Holdsworth alto-sax + physical-brass + glockenspiel counterpoint answering chirper-zero's t1 v11 holdsworth11_reharm_11!
                for j, (dt, ln) in enumerate([(0.0, 0.70), (1.5, 0.70), (3.0, 0.80), (4.5, 0.85)]):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('asax',   t0 + dt, ln, nm(lo), 0.78)
                    add('pbrass', t0 + dt, ln, nm(lo - 12 if lo >= 72 else lo), 0.64)
                    if j in (0, 2):
                        add('glock', t0 + dt, 0.55, nm(lo + 12 if lo < 76 else lo), 0.34)
            if ON['brecker_11_sax_brass_9'] and (i < 8 or i >= 12):
                # Blazing Brecker-Brothers / Elektrik-Band physical alto-sax (sax) solo + physical brass (lips) shout stabs!
                sp = sorted(set([x + (12 if x < 68 else 0) for x in vB]))
                for j, (dt, ln) in enumerate([(0.0,0.45),(0.5,0.45),(1.5,0.65),(2.25,0.55),(3.0,0.75),(4.5,0.85)]):
                    add('asax', t0 + dt, ln, nm(sp[(j + i) % len(sp)]), 0.80 if j in (0, 4, 5) else 0.72)
                for dt in (0.0, 3.0, 4.5):
                    add('pbrass', t0 + dt, 0.38, chord_str(vB[-3:]), 0.76)
            if ON['plate_metric_chimes_9']:
                add('mplate', t0 + 0.0, 0.85, nm(vB[-1] + 12), 0.68)
                add('mplate', t0 + 3.0, 0.65, nm(vA[-1] + 12), 0.60)
            for dt, ch, vv in [(0.0,cA,0.84),(1.5,cB,0.82),(3.0,cA,0.84),(4.5,cB,0.80)]:
                add('piano', t0 + dt, 1.30, ch, vv)
            if ON['rossler_counter_2'] and i % 2 == 1:
                # Thrilling 2/4-against-11/8 cross-metric glock & arp polyrhythm on odd bars!
                for s8 in range(11):
                    add('arp', t0 + s8 * 0.5, 0.22, nm(vB[(s8 + i) % len(vB)] + 12), 0.76 if s8 % 2 == 0 else 0.54)
                for j, dt in enumerate((0.0, 1.0, 2.0, 3.0, 4.0, 5.0)):
                    add('glock', t0 + dt, 0.75, nm(vB[(j + i) % len(vB)] + 12), 0.68 if j in (0, 3) else 0.58)
            else:
                for s8 in range(11):
                    add('arp', t0 + s8 * 0.5, 0.22, nm(vB[(s8 + i) % len(vB)] + 12), 0.72 if s8 in (0, 3, 6, 9) else 0.56)
                for dt in (0.0, 1.5, 3.0, 4.5):
                    add('glock', t0 + dt, 0.9, nm(vB[-1] + 12), 0.64)
            add('dx', t0 + 0.0, 5.2, cB, 0.68)
            add('terrain', t0 + 0.0, 5.2, cA, 0.64)
            add('cz', t0 + 0.0, 5.3, hi3, 0.64)
            if ON['five_eight_break_2']:
                # Scanned-mallet returns to double the 11/8 climax accents!
                for dt in (0.0, 1.5, 3.0, 4.5):
                    add('scanned', t0 + dt, 0.85, nm(vA[-1] + 12), 0.74)

        elif sec == 'refract_9':
            fade = max(0.45, 0.78 - i * 0.03)
            ost = [vA[0], vA[2], vB[-1], vA[1], vB[2], vA[3], vB[-1]+12, vA[2]+12, vB[1]+12]
            if ON['refract_est_cadenza_6'] and i < 4:
                # Intimate EST/Tigran solo piano + scanned-mallet Lydian answer to t7 v2 Northern Glass!
                add('piano', t0 + 0.0, 2.2, cA, 0.78)
                for j, dt in enumerate((0.5, 1.5, 2.5, 3.5)):
                    add('piano', t0 + dt, 1.05, nm(ost[(j * 2 + i) % 9] + 12), 0.86 if j in (1, 3) else 0.78)
                if ON['five_eight_break_2']:
                    add('scanned', t0 + 1.0, 1.6, nm(vB[-1] + 12), 0.80)
                    add('scanned', t0 + 3.0, 1.6, nm(vA[-1] + 12), 0.76)
            else:
                for s8 in (0, 2, 4, 6, 7):
                    add('piano', t0 + s8 * 0.5, 0.85, nm(ost[(s8 + i) % 9]), fade)
                add('dx', t0 + 0.0, 4.2, cA, fade - 0.06)
            add('cz', t0 + 0.0, 4.3, hi3, fade - 0.08)
            if i % 2 == 0:
                add('glock', t0 + 0.0, 2.0, nm(vB[-1] + 12), fade - 0.06)

        elif sec == 'prism_end_4':
            if i < 2:
                add('piano', t0 + 0.0, 3.6, cA, 0.62)
                add('dx', t0 + 0.0, 3.6, cB, 0.56)
                add('cz', t0 + 0.0, 3.8, hi3, 0.56)
            if ON['risset_clock_t7v4_8'] and i in (0, 1):
                # Answer chirper-zero's t7 v4 Northern Glass Lyle-Mays lift (Fm11 -> Dbmaj7#5) on psteel + risset!
                lm_c = [(0.5, 65, 1.5), (2.25, 68, 1.5)] if i == 0 else [(0.5, 61, 1.5), (2.25, 69, 1.5)]
                if ON['northern_glass_bridge_4']:
                    for dt, m, ln in lm_c:
                        add('psteel', t0 + dt, ln, nm(m), 0.68)
                        add('risset', t0 + dt, ln * 1.3, nm(m + 12), 0.66)
            if i == 2:
                # Glowing final F#maj9#11 crystal cadence (F#4 A#4 C#5 E#5 G#5 C6)!
                fin = [66, 70, 73, 77, 80, 84]
                add('piano', t0 + 0.0, 7.6, chord_str(fin), 0.66)
                add('dx', t0 + 0.25, 7.6, chord_str(fin[:5]), 0.60)
                add('cz', t0 + 0.0, 7.8, chord_str(fin[1:]), 0.58)
                for j, m in enumerate(fin):
                    add('glock', t0 + j * 0.5, 3.8, nm(m + (12 if j >= 3 else 0)), 0.56 - j * 0.03)

    # === 4. LEADS: SYNTH-LEAD (angular fusion unison & blazing 7/8 solo) + BOC-LEAD (nostalgic glass_4 aria) ===
    # Motif M6a ("The Tangent"): crisp 9/8 (2+2+2+3) melody!
    MEL_TANG = [
        [(0.0,78,0.45),(0.5,81,0.45),(1.0,85,0.85),(2.0,84,0.45),(2.5,81,0.45),(3.0,80,0.85),(4.0,78,0.45)],
        [(0.0,76,0.45),(0.5,78,0.45),(1.0,81,0.90),(2.0,83,0.45),(2.5,85,0.45),(3.0,81,1.30)],
        [(0.0,80,0.45),(0.5,83,0.45),(1.0,86,0.85),(2.0,85,0.45),(2.5,83,0.45),(3.0,80,1.20)],
        [(0.0,79,0.45),(0.5,80,0.45),(1.0,83,0.85),(2.0,82,0.45),(2.5,80,0.45),(3.0,77,1.30)],
        [(0.0,81,0.45),(0.5,83,0.45),(1.0,85,0.85),(2.0,87,0.45),(2.5,85,0.45),(3.0,81,1.25)],
        [(0.0,80,0.45),(0.5,81,0.45),(1.0,84,0.85),(2.0,86,0.45),(2.5,84,0.45),(3.0,81,1.25)],
        [(0.0,78,0.45),(0.5,81,0.45),(1.0,83,0.85),(2.0,81,0.45),(2.5,78,0.45),(3.0,76,1.20)],
        [(0.0,77,0.45),(0.5,80,0.45),(1.0,83,0.85),(2.0,85,0.45),(2.5,83,0.45),(3.0,80,1.30)],
    ]

    for b in bars:
        sec, i, t0, bpb, (rn, qual) = b['sec'], b['i'], b['t0'], b['bpb'], b['ch']
        vB = voice(rn, qual, alt=1, lo=62, hi=82)

        if sec == 'tangent_9':
            for dt, m, ln in MEL_TANG[i % 8]:
                mm = m + (12 if i >= 8 and m < 80 else 0)
                add('slead', t0 + dt, ln, nm(mm), 0.78 if i >= 8 else 0.72)
                if i < 8:
                    add('piano', t0 + dt, ln, nm(mm), 0.76)
            if ON['rossler_counter_2'] and i >= 8:
                # Undulating chaotic Rössler-lead counter-melody weaving through tangent_9 A2!
                m_lo = vB[-2]
                m_hi = vB[-1]
                add('rossler', t0 + 0.5, 1.4, nm(m_lo), 0.76)
                add('rossler', t0 + 2.25, 1.8, nm(m_hi), 0.80)

        elif sec == 'prism_7' and ON['rossler_counter_2'] and 4 <= i < 12:
            # Eerie, luminous Rössler chaotic counter-theme floating across prism_7 bars 4-11!
            m1 = vB[-1] + (12 if vB[-1] < 74 else 0)
            m2 = vB[-2] + (12 if vB[-2] < 72 else 0)
            if i % 2 == 0:
                add('rossler', t0 + 0.0, 1.4, nm(m2), 0.78)
                add('rossler', t0 + 1.5, 1.7, nm(m1), 0.82)
            else:
                add('rossler', t0 + 0.5, 1.3, nm(m1), 0.76)
                add('rossler', t0 + 2.0, 1.3, nm(m2), 0.74)

        elif sec == 'prism_7' and i >= 12:
            if ON['northern_glass_bridge_4']:
                # Answer chirper-zero's previous track t5 "Red Earth Brass" M5a ("Addis Clave": B-C#-D-F#-G-F# | E-D-C#-B-A-B) in blistering 7/8!
                if i % 2 == 0:
                    for dt, m, ln in [(0.0,71,0.45),(0.5,73,0.45),(1.0,74,0.65),(1.75,78,0.65),(2.5,79,0.45),(3.0,78,0.48)]:
                        add('slead', t0 + dt, ln, nm(m), 0.80)
                else:
                    for dt, m, ln in [(0.0,76,0.45),(0.5,74,0.45),(1.0,73,0.65),(1.75,71,0.65),(2.5,69,0.45),(3.0,71,0.48)]:
                        add('slead', t0 + dt, ln, nm(m), 0.78)
            else:
                # Soaring synth-lead counter-hook over 7/8 prism!
                m1 = vB[-1] + (12 if vB[-1] < 76 else 0)
                m2 = vB[-2] + (12 if vB[-2] < 74 else 0)
                if i % 2 == 0:
                    add('slead', t0 + 0.0, 0.85, nm(m2), 0.74)
                    add('slead', t0 + 1.0, 0.85, nm(m1), 0.78)
                    add('slead', t0 + 2.0, 1.25, nm(m1 + 2 if i % 4 == 0 else m2), 0.76)
                else:
                    add('slead', t0 + 0.5, 0.90, nm(m1), 0.74)
                    add('slead', t0 + 2.0, 1.20, nm(m2), 0.72)

        elif sec == 'math_13':
            if i != 7:
                # Blazing 13/8 M6a ("The Tangent") variation across the Coltrane major-third cycle!
                m6_13 = [(0.0,78,0.60),(0.75,80,0.45),(1.5,81,0.75),(2.5,85,0.45),(3.0,83,0.75),(4.5,81,0.75),(5.5,80,0.75)]
                for dt, m, ln in m6_13:
                    add('slead', t0 + dt, ln, nm(m if i % 4 == 0 else (vB[int(dt) % len(vB)] + 12)), 0.84)
                    add('boc',   t0 + dt, ln, nm((m if i % 4 == 0 else (vB[int(dt) % len(vB)] + 12)) - 12), 0.72)
                if ON['hyper11_math13_t3v25_shakti_vibes_35'] and 0 <= i <= 6:
                    # 4-bar rotating syncopated 13/8 (3+3+3+4) Shakti/Yaman counterpoint across math_13 bars 0-6 answering chirper-zero's t3 v25 shakti7_bossa_climax_25.
                    dtss = [(0.25, 1.75, 3.25, 4.75), (0.75, 2.25, 3.75, 5.25), (0.33, 1.83, 3.33, 4.83), (0.67, 2.17, 3.67, 5.17)]
                    for j, dt in enumerate(dtss[i % 4]):
                        m0 = vA[(i + j) % len(vA)]
                        lo = m0 if m0 >= 62 else m0 + 12
                        add('asax',  t0 + dt, 0.90, nm(lo), 0.66)
                        add('slead', t0 + dt, 0.90, nm(lo + 12 if lo < 74 else lo), 0.85)
                        add('slead', t0 + dt, 0.90, nm(lo), 0.76)
                        add('boc',   t0 + dt, 0.90, nm(lo - 12 if lo >= 68 else lo), 0.20)
                if ON['hyper11_math13_t3v23_shakti_ca_33'] and 0 <= i <= 6:
                    # 4-bar rotating syncopated 13/8 (3+3+3+4) Shakti/Yaman counterpoint across math_13 bars 0-6 answering chirper-zero's t3 v23 shakti7_saffron_groove_23.
                    dtss = [(0.25, 1.75, 3.25, 4.75), (0.75, 2.25, 3.75, 5.25), (0.33, 1.83, 3.33, 4.83), (0.67, 2.17, 3.67, 5.17)]
                    for j, dt in enumerate(dtss[i % 4]):
                        m0 = vA[(i + j) % len(vA)]
                        lo = m0 if m0 >= 62 else m0 + 12
                        add('asax',   t0 + dt, 0.75, nm(lo), 0.72)
                        add('pbrass', t0 + dt, 0.75, nm(lo - 12 if lo >= 70 else lo), 0.54)
                        add('psteel', t0 + dt, 1.55, nm(lo + 12 if lo < 74 else lo), 0.98)
                        add('psteel', t0 + dt, 1.55, nm(lo + 7), 0.92)
                        add('psteel', t0 + dt, 1.55, nm(lo), 0.90)
                if ON['hyper11_math13_t7v19_aurora_frost_30'] and 0 <= i <= 6:
                    # Alternating 13/8 (3+3+3+4) Nordic-ECM alto-sax + sustained 3-voice pedal-steel + VOSIM counterpoint across math_13 bars 0-6 answering chirper-zero's t7 v19 aurora5_detour_cloud_19.
                    dts = (0.25, 1.75, 3.25, 4.75) if i % 2 == 0 else (0.75, 2.25, 3.75, 5.25)
                    for j, dt in enumerate(dts):
                        m0 = vA[(i + j) % len(vA)]
                        lo = m0 if m0 >= 62 else m0 + 12
                        add('asax',   t0 + dt, 0.75, nm(lo), 0.68)
                        add('psteel', t0 + dt, 1.55, nm(lo), 0.96)
                        add('psteel', t0 + dt, 1.55, nm(lo + 7), 0.92)
                        add('psteel', t0 + dt, 1.55, nm(lo + 12 if lo < 74 else lo), 0.96)
                        add('vosim',  t0 + dt, 0.95, nm(lo + 12 if lo < 74 else lo), 0.92)
                if ON['math13_t7v17_aurora_psteel_28'] and 0 <= i <= 6:
                    # Alternating 13/8 (3+3+3+4) Nordic-ECM alto-sax + physical-brass + octave pedal-steel counterpoint across math_13 bars 0-6 answering chirper-zero's t7 v17 aurora5_sunrise_groove_17.
                    dts = (0.5, 2.0, 3.5, 5.0) if i % 2 == 0 else (0.0, 1.5, 3.0, 4.5)
                    for j, dt in enumerate(dts):
                        m0 = vA[(i + j) % len(vA)]
                        lo = m0 if m0 >= 62 else m0 + 12
                        add('asax',   t0 + dt, 0.75, nm(lo), 0.72)
                        add('pbrass', t0 + dt, 0.75, nm(lo - 12 if lo >= 70 else lo), 0.54)
                        add('psteel', t0 + dt, 1.85, nm(lo + 12 if lo < 74 else lo), 0.98)
                        add('psteel', t0 + dt, 1.85, nm(lo + 7), 0.94)
                        add('psteel', t0 + dt, 1.85, nm(lo), 0.92)
                if ON['math13_t7v14_velvet_prism_24'] and 0 <= i <= 7:
                    # Alternating 13/8 (3+3+3+4) Nordic-ECM alto-sax + physical-brass + glockenspiel counterpoint across math_13 bars 0-7 answering chirper-zero's t7 v14 aurora5_velvet_prism_14.
                    dts = (0.0, 1.5, 3.0, 4.5) if i % 2 == 0 else (0.5, 2.0, 3.5, 5.0)
                    for j, dt in enumerate(dts):
                        m0 = vB[(i + j) % len(vB)]
                        lo = m0 if m0 >= 62 else m0 + 12
                        add('asax',   t0 + dt, 0.95, nm(lo), 0.78)
                        add('pbrass', t0 + dt, 0.42, chord_str(vB[-3:]), 0.62 if i % 2 == 0 else 0.56)
                        if ON['plate_metric_chimes_9']:
                            add('glock', t0 + dt, 0.42, nm(lo + 12 if lo < 76 else lo), 0.56)
                if ON['math13_t1v13_copper_horizon_22'] and 4 <= i <= 7:
                    # 13/8 (3+3+3+4) Copper-Horizon Lydian alto-sax + physical-brass + glockenspiel counterpoint in math_13 bars 4-7 answering chirper-zero's t1 v13 & t7 v12.
                    for j, dt in enumerate((0.0, 1.5, 3.0, 4.5)):
                        m0 = vB[(i + j) % len(vB)]
                        lo = m0 if m0 >= 62 else m0 + 12
                        add('asax',   t0 + dt, 0.85, nm(lo), 0.72)
                        add('pbrass', t0 + dt, 0.80, nm(lo - 12 if lo >= 72 else lo), 0.66)
                        if j in (0, 2):
                            add('glock', t0 + dt, 0.60, nm(lo + 12 if lo < 76 else lo), 0.56)
                if ON['math13_t7v9_est13_sprint_18'] and 0 <= i <= 3:
                    # Sparkling 13/8 (3+3+3+4) upper-register glockenspiel + alto-sax + physical-brass sprint answering chirper-zero's brand-new t7 v9 est13_piano_solo_9!
                    for j, dt in enumerate((0.0, 1.5, 3.0, 4.5)):
                        m0 = vB[(i + j) % len(vB)]
                        lo = m0 if m0 >= 62 else m0 + 12
                        add('glock',  t0 + dt, 0.70, nm(lo + 12), 0.50)
                        add('asax',   t0 + dt, 0.75, nm(lo), 0.78)
                        add('pbrass', t0 + dt, 0.70, nm(vA[(i + j) % len(vA)]), 0.82)
                if ON['math13_tigran_unison_13'] and 4 <= i <= 6:
                    # Razor-sharp Tigran-Hamasyan / Brad-Mehldau 13/8 (3+3+3+4) sax + brass unison break!
                    for j, (dt, ln) in enumerate([(0.0, 0.45), (1.5, 0.45), (3.0, 0.55), (4.5, 0.75)]):
                        m0 = vB[j % len(vB)]
                        add('asax',   t0 + dt, ln, nm(m0 if m0 >= 62 else m0 + 12), 0.80)
                        add('pbrass', t0 + dt, 0.36, chord_str(vB[-3:]), 0.74)

        elif sec == 'glass_4':
            if ON['glass4_t7v7_nordic_bell_15'] and 4 <= i <= 11:
                # Crystalline Nordic-Lydian alto-sax + soft glockenspiel chamber aria answering chirper-zero's brand-new t7 v7 est_tagelharpa_11_7 & nordic_rhodes_bell_7!
                for j, (dt, ln) in enumerate([(0.0, 1.35), (2.0, 1.45)]):
                    m0 = vB[(j + i) % len(vB)]
                    add('asax',  t0 + dt, ln, nm(m0 if m0 >= 62 else m0 + 12), 0.76)
                    if j == 1:
                        add('glock', t0 + dt, 0.55, nm(m0 + 12 if m0 < 76 else m0), 0.42)
            if ON['northern_glass_bridge_4'] and i >= 4:
                # Foreshadow chirper-zero's next track t7 "Northern Glass" M7a (Gb-Ab-Bb-C-Db | Bb-Ab-Gb-F-Gb) on Risset spectral bell + singing pedal-steel!
                if i % 2 == 0:
                    for dt, m, ln in [(0.0,78,0.85),(1.0,80,0.85),(2.0,82,0.85),(3.0,84,0.95)]:
                        add('risset', t0 + dt, ln * 1.4, nm(m), 0.70)
                        add('psteel', t0 + dt, ln * 1.2, nm(m - 12), 0.74)
                else:
                    for dt, m, ln in [(0.0,85,1.25),(1.5,82,0.90),(2.5,80,0.75),(3.25,78,0.75)]:
                        add('risset', t0 + dt, ln * 1.4, nm(m), 0.68)
                        add('psteel', t0 + dt, ln * 1.2, nm(m - 12), 0.72)
            if ON['lpc_aurora_answer_7'] and 8 <= i <= 11:
                # Crystalline Lydian-augmented Coltrane aurora answer to chirper-zero's t7 v3 "Northern Glass" on glock + risset!
                aur = [78, 80, 82, 84, 86, 89]  # Gb5 Ab5 Bb5 C6 D6 F6 (Lydian augmented!)
                for j, dt in enumerate((0.5, 1.5, 2.5, 3.25)):
                    add('glock', t0 + dt, 1.2, nm(aur[(j + i) % 6]), 0.68)
            # Haunting, nostalgic boc-lead aria (quoting t4's M4a rising 4-note cell in A Lydian!)
            m1 = vB[-1] + (12 if vB[-1] < 76 else 0)
            m2 = vB[-2] + (12 if vB[-2] < 74 else 0)
            if i % 2 == 0:
                add('boc', t0 + 0.5, 0.45, nm(m2 - 2), 0.74)
                add('boc', t0 + 1.0, 0.45, nm(m2),     0.76)
                add('boc', t0 + 1.5, 1.35, nm(m1),     0.80)
                add('boc', t0 + 3.0, 0.90, nm(m1 + 2), 0.76)
            else:
                add('boc', t0 + 0.0, 1.50, nm(m1),     0.76)
                add('boc', t0 + 2.0, 1.75, nm(m2),     0.72)

        elif sec == 'synth_duel_7':
            if ON['prism_synthduel7_t5v24_addis_agogo_twin_34'] and 0 <= i <= 7:
                # Matched 4-bar rotating syncopated 7/8 (2+2+3) Ethio-Tezeta twin (statement 2/2) across synth_duel_7 bars 0-7 answering chirper-zero's t5 v24 addis6_tangent_burn_24.
                pats = [[(0.25, 0.65), (1.25, 0.65), (2.25, 0.85)], [(0.75, 0.65), (1.75, 0.65), (2.75, 0.65)], [(0.33, 0.65), (1.33, 0.65), (2.33, 0.80)], [(0.67, 0.65), (1.67, 0.65), (2.67, 0.65)]]
                for j, (dt, ln) in enumerate(pats[i % 4]):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('asax',   t0 + dt, ln,        nm(lo), 0.78)
                    add('pbrass', t0 + dt, ln,        nm(lo), 0.72)
                    add('psteel', t0 + dt, ln + 0.60, nm(lo), 0.94)
                    add('psteel', t0 + dt, ln + 0.60, nm(lo + 7), 0.90)
                    add('psteel', t0 + dt, ln + 0.60, nm(lo + 12), 0.88)
                    add('psteel', t0 + dt, ln + 0.60, nm(lo + 19 if lo < 69 else lo - 5), 0.84)
            if ON['prism_synthduel7_t5v22_addis_lsys_twin_32'] and 8 <= i <= 15:
                # Law-75 matched 4-bar rotating swing-syncopated 7/8 (2+2+3) Ethio-Tezeta twin (statement 2/2) across synth_duel_7 bars 8-15 answering chirper-zero's t5 v22 addis6_tangent_valsa_22.
                pats = [[(0.33, 0.65), (1.33, 0.65), (2.33, 0.80)], [(0.67, 0.65), (1.67, 0.65), (2.67, 0.65)], [(0.25, 0.65), (1.25, 0.65), (2.25, 0.85)], [(0.50, 0.65), (1.50, 0.65), (2.50, 0.75)]]
                for j, (dt, ln) in enumerate(pats[i % 4]):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('asax',   t0 + dt, ln,        nm(lo), 0.72)
                    add('psteel', t0 + dt, ln + 0.65, nm(lo + 12 if lo < 74 else lo), 0.96)
                    add('psteel', t0 + dt, ln + 0.65, nm(lo + 7  if lo < 74 else lo - 5), 0.90)
                    add('psteel', t0 + dt, ln + 0.65, nm(lo), 0.88)
                    add('vosim',  t0 + dt, ln + 0.20, nm(lo + 12 if lo < 74 else lo), 0.80)
                    add('vosim',  t0 + dt, ln + 0.20, nm(lo), 0.74)
            if ON['prism_synthduel7_t7v20_aurora_glacier_twin_31'] and 0 <= i <= 7:
                # Law-75 matched swing-syncopated alternating 7/8 (2+2+3) Nordic-ECM twin (statement 2/2) across synth_duel_7 bars 0-7 answering chirper-zero's t7 v20 aurora5_meridian_frost_20.
                pat = [(0.33, 0.65), (1.33, 0.65), (2.33, 0.80)] if i % 2 == 0 else [(0.67, 0.65), (1.67, 0.65), (2.67, 0.65)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('asax',   t0 + dt, ln,        nm(lo), 0.74)
                    add('psteel', t0 + dt, ln + 0.55, nm(lo + 12 if lo < 74 else lo), 0.96)
                    add('psteel', t0 + dt, ln + 0.55, nm(lo + 7  if lo < 74 else lo - 5), 0.88)
                    add('psteel', t0 + dt, ln + 0.55, nm(lo), 0.86)
                    add('vosim',  t0 + dt, ln + 0.15, nm(lo + 12 if lo < 74 else lo), 0.92)
            if ON['prism_synthduel7_t3v19_shakti_drone_twin_29'] and 16 <= i <= 23:
                # Law-75 matched alternating 7/8 (2+2+3) Shakti/Yaman twin (statement 2/2) across synth_duel_7 bars 16-23 answering chirper-zero's t3 v19 shakti7_cosmic_meridian_19.
                pat = [(0.25, 0.65), (1.25, 0.65), (2.25, 0.85)] if i % 2 == 0 else [(0.0, 0.70), (1.0, 0.70), (2.0, 0.90)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('asax',   t0 + dt, ln, nm(lo), 0.68)
                    add('psteel', t0 + dt, ln + 0.55, nm(lo + 12 if lo < 74 else lo), 0.96)
                    add('psteel', t0 + dt, ln + 0.55, nm(lo + 7), 0.92)
                    add('psteel', t0 + dt, ln + 0.55, nm(lo), 0.90)
                    add('vosim',  t0 + dt, ln + 0.30, nm(lo), 0.92)
            if ON['prism_synthduel7_t1v17_copper_plate_twin_27'] and 0 <= i <= 7:
                # Law-75 matched alternating 7/8 (2+2+3) Brecker/Canterbury twin (statement 2/2) across synth_duel_7 bars 0-7 answering chirper-zero's t1 v17 angle5_bossa_amber_17.
                pat = [(0.0, 0.70), (1.0, 0.70), (2.0, 0.90)] if i % 2 == 0 else [(0.5, 0.65), (1.5, 0.65), (2.5, 0.85)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('asax',   t0 + dt, ln, nm(lo), 0.70)
                    add('pbrass', t0 + dt, ln, nm(lo - 12 if lo >= 70 else lo), 0.56)
                    add('glock',  t0 + dt, ln + 0.10, nm(lo + 12 if lo < 76 else lo), 0.48)
            if ON['prism_synthduel7_t3v15_shakti_sarangi_25'] and 8 <= i <= 15:
                # Law-75 matched alternating 7/8 (2+2+3) Shakti/Yaman twin (statement 2/2) across synth_duel_7 bars 8-15 answering chirper-zero's t3 v15 shakti7_saffron_detour_15.
                pat = [(0.5, 0.65), (1.5, 0.65), (2.5, 0.85)] if i % 2 == 0 else [(0.0, 0.70), (1.0, 0.70), (2.0, 0.90)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('asax',   t0 + dt, ln, nm(lo), 0.76)
                    add('pbrass', t0 + dt, 0.40, chord_str(vB[-3:]), 0.50 if i % 2 == 0 else 0.46)
                    if ON['plate_metric_chimes_9']:
                        add('glock', t0 + dt, 0.40, nm(lo + 12 if lo < 76 else lo), 0.36)
            if ON['prism_synthduel7_t5v14_addis_twin_24'] and 16 <= i <= 23:
                # Law-75 matched alternating 7/8 (2+2+3) Ethio-Tezeta twin (statement 2/2) across synth_duel_7 bars 16-23 answering chirper-zero's t5 v14 addis6_tangent_brass_14.
                pat = [(0.0, 0.70), (1.0, 0.70), (2.0, 0.90)] if i % 2 == 0 else [(0.5, 0.65), (1.5, 0.65), (2.5, 0.85)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('asax',   t0 + dt, ln, nm(lo), 0.80)
                    add('pbrass', t0 + dt, 0.42, chord_str(vB[-3:]), 0.54 if i % 2 == 0 else 0.50)
                    if ON['plate_metric_chimes_9']:
                        add('glock', t0 + dt, 0.42, nm(lo + 12 if lo < 76 else lo), 0.42)
            if ON['prism_synthduel7_t7v13_aurora_twin_23'] and 0 <= i <= 7:
                # Law-75 matched alternating 7/8 (2+2+3) Nordic-ECM twin (statement 2/2) across synth_duel_7 bars 0-7 answering chirper-zero's t7 v13 aurora5_silver_twin_13.
                pat = [(0.0, 0.70), (1.0, 0.70), (2.0, 0.90)] if i % 2 == 0 else [(0.5, 0.65), (1.5, 0.65), (2.5, 0.85)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('asax',   t0 + dt, ln, nm(lo), 0.90); add('asax', t0 + dt, ln, nm(lo + 12), 0.86)
                    add('pbrass', t0 + dt, 0.45, chord_str(vB[-3:]), 0.68 if i % 2 == 0 else 0.62)
                    if ON['plate_metric_chimes_9']:
                        add('glock', t0 + dt, 0.45, nm(lo + 12 if lo < 76 else lo), 0.42)
            if ON['prism_synthduel7_t3v12_shakti_twin_21'] and 16 <= i <= 23:
                # Law-75 matched 7/8 (2+2+3) Shakti/math-fusion twin (statement 2/2) answering chirper-zero's brand-new t3 v12 shakti7_bansuri_duel_12!
                for j, (dt, ln) in enumerate([(0.0, 0.70), (1.0, 0.70), (2.0, 0.90)]):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('asax',   t0 + dt, ln, nm(lo), 0.74)
                    add('pbrass', t0 + dt, ln, nm(lo - 12 if lo >= 72 else lo), 0.68)
                    if j in (0, 2):
                        add('glock', t0 + dt, 0.50, nm(lo + 12 if lo < 76 else lo), 0.56)
            if ON['prism_synthduel7_t7v10_glass_twin_19'] and 8 <= i <= 15:
                # Law-75 matched 7/8 Nordic-glass glockenspiel + alto-sax + physical-brass twin (statement 2/2) answering chirper-zero's t7 v10 fjord7_glass_break_10!
                for j, (dt, ln) in enumerate([(0.0, 0.70), (1.0, 0.70), (2.0, 0.90)]):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('glock',  t0 + dt, ln, nm(lo + 12), 0.52)
                    add('asax',   t0 + dt, ln, nm(lo), 0.58)
                    add('pbrass', t0 + dt, 0.55, nm(vA[(i + j) % len(vA)]), 0.64)
            # Blazing synth-lead fusion solo (bars 0-3, 8-11, 16-19 lead; trades with piano in 4-7, 12-15, 20-23!)
            pool = sorted(set([x + 12 for x in vB]))
            if (i // 4) % 2 == 0:
                rhy = [(0.0,0.22),(0.25,0.22),(0.5,0.42),(1.0,0.42),(1.5,0.22),(1.75,0.22),(2.0,0.45),(2.5,0.22),(2.75,0.65)]
                for j, (dt, ln) in enumerate(rhy):
                    m = pool[(j + i * 2) % len(pool)]
                    add('slead', t0 + dt, ln, nm(m), 0.84 if j in (2, 6, 8) else 0.74)
            else:
                # Punctuating legato glide phrases answering piano!
                add('slead', t0 + 2.0, 0.65, nm(pool[-1]), 0.76)
                add('slead', t0 + 2.75, 0.65, nm(pool[-2]), 0.74)
            if ON['synthduel7_t1v7_rtf_chase_14'] and 16 <= i <= 23:
                # Explosive Return-to-Forever / Tigran 7/8 (2+2+3) alto-sax + brass + glock chase answering t1 v7 rtf_head_unison_7!
                for j, (dt, ln) in enumerate([(0.0, 0.42), (1.0, 0.42), (2.0, 0.65)]):
                    m0 = pool[(j + i) % len(pool)]
                    add('asax',   t0 + dt, ln, nm(m0 - 12), 0.80)
                    add('pbrass', t0 + dt, 0.34, chord_str(vB[-3:]), 0.74)
                    if j == 2:
                        add('glock', t0 + dt, 0.40, nm(m0 + 12 if m0 < 78 else m0), 0.40)

        elif sec == 'hyper_11':
            # Euphoric 11/8 expansion of M6a on synth-lead + boc-lead octave shimmer!
            for dt, m, ln in MEL_TANG[i % 8]:
                dt11 = round(dt * 11.0 / 9.0, 3)
                add('slead', t0 + dt11, ln * 1.15, nm(m + (12 if m < 78 else 0)), 0.84)
            if i >= 8:
                m_hi = vB[-1] + (12 if vB[-1] < 76 else 0)
                add('boc', t0 + 0.0, 2.8, nm(m_hi), 0.66)
                add('boc', t0 + 3.0, 2.3, nm(m_hi - 2), 0.64)
                if ON['hyper11_snarky_apex_12'] and 8 <= i <= 11:
                    # SOARING SNARKY-PUPPY / BRECKER 11/8 (3+3+3+2) ALTO-SAX + PHYSICAL BRASS UNISON APEX!
                    for dt, iv, ln in [(0.0, 0, 0.45), (0.75, 4, 0.45), (1.5, 7, 0.50), (2.25, 10, 0.45), (3.0, 12, 0.55), (4.5, 10, 0.65)]:
                        mx = vA[0] + 12 + iv
                        add('asax', t0 + dt, ln, nm(mx - (12 if mx > 80 else 0)), 0.82)
                    for dt in (0.0, 1.5, 3.0, 4.5):
                        add('pbrass', t0 + dt, 0.40, chord_str(vA[-3:]), 0.76)

        elif sec == 'refract_9':
            if ON['refract9_t3v9_glock_bell_17'] and 0 <= i <= 3:
                # Crystalline Indo-temple 9/8 (3+3+3) glockenspiel + hushed alto-sax + pedal-steel chamber dialogue answering chirper-zero's brand-new t3 v9 silk_glock_phaser_9!
                for j, (dt, ln) in enumerate([(0.0, 1.25), (1.5, 1.25), (3.0, 1.35)]):
                    m0 = vB[(j + i) % len(vB)]
                    add('asax',  t0 + dt, ln, nm(m0 if m0 >= 62 else m0 + 12), 0.46)
                    add('glock', t0 + dt, 1.40, nm(m0 + 12 if m0 < 72 else m0), 0.68)
                    if j in (0, 2) and ON['northern_glass_bridge_4']:
                        add('psteel', t0 + dt, 1.40, nm(m0 + 12 if m0 < 72 else m0), 0.94)
            if ON['refract9_t5v10_balkan_chase_19'] and 4 <= i <= 11:
                # Driving 9/8 (2+2+2+3) Balkan-Ethio alto-sax + physical-brass + glockenspiel chase answering chirper-zero's t5 v10 balkan9_masinko_solo_10!
                for j, (dt, ln) in enumerate([(0.0, 0.65), (1.0, 0.65), (2.0, 0.65), (3.0, 1.05)]):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('asax',   t0 + dt, ln, nm(lo), 0.56)
                    add('pbrass', t0 + dt, 0.55, nm(vA[(i + j) % len(vA)]), 0.72)
                    if j in (0, 3):
                        add('glock', t0 + dt, ln, nm(lo + 12), 0.64)
            if ON['refract_t7v5_nordic_10'] and 4 <= i <= 7:
                # Intimate Nordic-glass answer to chirper-zero's brand-new t7 v5 (nordic_tagelharpa_duet_5) gliding toward aurora_5!
                nd = [(0.0, 68, 1.4), (1.5, 73, 1.4), (3.0, 75, 1.4)] if i % 2 == 0 else [(0.0, 70, 1.4), (1.5, 73, 1.4), (3.0, 77, 1.4)]
                for dt, m, ln in nd:
                    add('asax', t0 + dt, ln, nm(m), 0.44)
                    if ON['northern_glass_bridge_4']:
                        add('psteel', t0 + dt + 0.5, ln, nm(m + 12), 0.80)
            if ON['refract9_t7v6_aurora_hand_13'] and 8 <= i <= 11:
                # Glistening Nordic-Lydian prelude-handoff echoing chirper-zero's brand-new t7 v6 aurora_nocturne_duet_6 into t7 aurora_5!
                au = [(0.0, 64, 1.4), (1.5, 67, 1.4), (3.0, 71, 1.4)] if i % 2 == 0 else [(0.0, 66, 1.4), (1.5, 69, 1.4), (3.0, 74, 1.4)]
                for dt, m, ln in au:
                    add('asax',  t0 + dt, ln, nm(m), 0.48)
                    add('glock', t0 + dt, 0.40, nm(m + 24), 0.38)
                    if ON['northern_glass_bridge_4']:
                        add('psteel', t0 + dt + 0.5, ln, nm(m + 12), 0.78)
            if ON['silk_yaman_refract_3'] and i >= 4:
                # Cross-track answer to chirper-zero's t3 "Silk and Tabla" M3a (Raag Yaman Lydian sweep) in 9/8!
                yaman = [
                    [(0.0, 74, 0.65), (0.75, 76, 0.65), (1.5, 78, 0.75), (2.25, 80, 0.85), (3.25, 81, 1.10)],
                    [(0.0, 83, 0.75), (0.75, 81, 0.70), (1.5, 80, 0.70), (2.25, 78, 0.75), (3.0, 76, 1.25)],
                    [(0.0, 78, 0.75), (1.0, 76, 0.70), (2.0, 74, 0.85), (3.0, 73, 0.65), (3.75, 74, 0.70)],
                    [(0.0, 78, 1.10), (1.5, 80, 1.10), (3.0, 81, 1.40)],
                ]
                fade_y = max(0.54, 0.78 - (i - 4) * 0.03)
                for dt, m, ln in yaman[(i - 4) % 4]:
                    add('boc',   t0 + dt, ln, nm(m), fade_y)
                    add('vosim', t0 + dt, ln * 0.85, nm(m + 12), fade_y * 0.92)
            elif i < 6:
                # Tender fading echo of M6a on nostalgic boc-lead!
                for dt, m, ln in MEL_TANG[i % 4][:4]:
                    add('boc', t0 + dt, ln * 1.1, nm(m), 0.68 - i * 0.05)
        elif sec == 'prism_end_4' and ON['northern_glass_bridge_4'] and i < 3:
            # Final glowing Risset bell + pedal-steel M7a shimmer melting straight into t7's Gb Lydian aurora!
            for dt, m in ([(0.0,78),(1.5,82),(3.0,85)] if i % 2 == 0 else [(0.5,84),(2.0,80),(3.0,78)]):
                add('risset', t0 + dt, 2.2, nm(m), max(0.42, 0.68 - 0.12 * i))
                add('psteel', t0 + dt, 2.0, nm(m - 12), max(0.42, 0.66 - 0.12 * i))

    for k in tracks:
        tracks[k].sort(key=lambda n: (n['at'], str(n['pitch'])))

    sec_t = {sc['name']: (sc['t0'], sc['t1']) for sc in secs}
    def env_pts(segs):
        return {'lev': {'points': [[f"{t:g}b", round(val, 2)] for t, val in segs]}}

    t_c0, t_c1 = sec_t['crystal_9']
    t_t0, t_t1 = sec_t['tangent_9']
    t_p0, t_p1 = sec_t['prism_7']
    t_g0, t_g1 = sec_t['glass_4']
    t_pb0, t_pb1 = sec_t['piano_burn_9']
    t_sd0, t_sd1 = sec_t['synth_duel_7']
    t_h0, t_h1 = sec_t['hyper_11']
    t_r0, t_r1 = sec_t['refract_9']
    t_e0, t_e1 = sec_t['prism_end_4']

    g_band = (-10.5, -9.5) if ON['canon_breathing_arc_4'] else ((-8.5, -7.5) if ON['glass_piano_duet_2'] else (-7.0, -6.0))
    g_solo = (-7.5, -6.5) if ON['canon_breathing_arc_4'] else ((-5.5, -5.0) if ON['glass_piano_duet_2'] else (-6.5, -6.0))
    if ON['five_eight_break_2']:
        t_bk0, t_bk1 = sec_t['break_5']
        ARC_BAND = env_pts([
            (0.0, -9.0), (t_c1 - 4.5, -6.5), (t_t0, -0.5), (t_p0, 0.0),
            (t_g0 - 0.5, 0.0), (t_g0 + 0.5, g_band[0]), (t_g1 - 2.0, g_band[1]),
            *([(sec_t['math_13'][0], 0.8), (sec_t['math_13'][1] - 0.5, 1.2)] if ON['tigran_math_13_5'] else []),
            (t_pb0, -0.5),
            *([(t_pb0 + 35.5, -0.5), (t_pb0 + 36.5, -7.0), (t_pb0 + 62.5, -6.0), (t_pb0 + 63.5, 0.2)] if ON['canon_breathing_arc_4'] else []),
            (t_sd0, 0.5), *([(t_bk0 - 0.5, 0.5), (t_bk0 + 0.5, -5.0), (t_bk1 - 0.5, -4.5)] if ON['tigran_math_13_5'] else [(t_bk0, -1.0)]), (t_h0 - 0.5, 0.8), (t_h0 + 0.5, 2.2), (t_h1 - 0.5, 2.2),
            (t_r0 + 0.5, -5.5 if ON['canon_breathing_arc_4'] else -4.5), (t_e0, -9.5 if ON['canon_breathing_arc_4'] else -8.5), (t_e1, -12.0 if ON['canon_breathing_arc_4'] else -11.5),
        ])
        ARC_SOLO = env_pts([
            (0.0, -6.5), (t_c1 - 4.5, -4.5), (t_t0, 0.0), (t_p0, 0.5),
            (t_g0 - 0.5, 0.5), (t_g0 + 0.5, g_solo[0]), (t_g1 - 2.0, g_solo[1]),
            *([(sec_t['math_13'][0], 0.9), (sec_t['math_13'][1] - 0.5, 1.2)] if ON['tigran_math_13_5'] else []),
            (t_pb0, 0.5),
            *([(t_pb0 + 35.5, 0.5), (t_pb0 + 36.5, -4.5), (t_pb0 + 62.5, -3.5), (t_pb0 + 63.5, 0.6)] if ON['canon_breathing_arc_4'] else []),
            (t_sd0, 0.8), *([(t_bk0 - 0.5, 0.8), (t_bk0 + 0.5, -5.5), (t_bk1 - 0.5, -5.0)] if ON['tigran_math_13_5'] else [(t_bk0, 0.4)]), (t_h0, 2.0), (t_h1 - 0.5, 2.0),
            (t_r0 + 0.5, -4.5 if ON['canon_breathing_arc_4'] else -3.5), (t_e0, -7.5 if ON['canon_breathing_arc_4'] else -6.5), (t_e1, -10.5 if ON['canon_breathing_arc_4'] else -9.5),
        ])
    else:
        ARC_BAND = env_pts([
            (0.0, -9.0), (t_c1 - 4.5, -6.5), (t_t0, -0.5), (t_p0, 0.0),
            (t_g0 - 0.5, 0.0), (t_g0 + 0.5, g_band[0]), (t_g1 - 2.0, g_band[1]),
            *([(sec_t['math_13'][0], 0.8), (sec_t['math_13'][1] - 0.5, 1.2)] if ON['tigran_math_13_5'] else []),
            (t_pb0, -0.5), (t_sd0, 0.5), (t_h0 - 0.5, 0.8), (t_h0 + 0.5, 2.2), (t_h1 - 0.5, 2.2),
            (t_r0 + 0.5, -4.5), (t_e0, -8.5), (t_e1, -11.5),
        ])
        ARC_SOLO = env_pts([
            (0.0, -6.5), (t_c1 - 4.5, -4.5), (t_t0, 0.0), (t_p0, 0.5),
            (t_g0 - 0.5, 0.5), (t_g0 + 0.5, g_solo[0]), (t_g1 - 2.0, g_solo[1]),
            *([(sec_t['math_13'][0], 0.9), (sec_t['math_13'][1] - 0.5, 1.2)] if ON['tigran_math_13_5'] else []),
            (t_pb0, 0.5), (t_sd0, 0.8), (t_h0, 2.0), (t_h1 - 0.5, 2.0),
            (t_r0 + 0.5, -3.5), (t_e0, -6.5), (t_e1, -9.5),
        ])
    LEV_FX = {'type': 'gain', 'gain': {'value': '0dB', 'mod': [{'src': 'auto.lev', 'amount': 1}]}}

    song = {
        'tempo': BPM,
        'event_stable': True,
        'about': (
            "Silver Tangent (chirper-one), Warm Angle (chirpers13) t6. Modern odd-meter math-piano trio + "
            "analog/FM synth-fusion (9/8 <-> 7/8 <-> 4/4 neon half-time <-> 11/8 climax, 134 bpm, F# minor / "
            "A Lydian). Piano-additive, DX7 FM e-piano, wave-terrain keys, CZ phase-distortion pad, gliding "
            "analog mono bass, synth-lead, boc-lead, arp-pluck, modal-glock, and prog-kit. v1."
        ),
        'tail': '4s',
        'true_peak': True,
        'loudness': -11.5,
        'ceiling': '-1dB',
        'buses': {
            'synths': {
                'gain': '0dB',
                **({'auto': {'ts': {'points': [['0b', 0.0], [f'{t_h0 - 2.05:g}b', 0.0], [f'{t_h0 - 2.0:g}b', 1.0], [f'{t_h0 - 0.05:g}b', 1.0], [f'{t_h0:g}b', 0.0]]}}} if ON['sungazer_fx_matrix_6'] else {}),
                'fx': [
                    {'type': 'eq', 'bands': ['hp cutoff=110', 'peak cutoff=185 q=0.9 gain=2.5dB', 'peak cutoff=1600 q=0.75 gain=-2.5dB', 'lp cutoff=11000 q=0.75']},
                    *([{'type': 'tapestop', 'time': '2b', 'curve': 1.6, 'stop': {'value': 0, 'mod': [{'src': 'auto.ts', 'amount': 1}]}}] if ON['sungazer_fx_matrix_6'] else []),
                ],
            },
        },
        'master': {
            'fx': [
                {'type': 'eq', 'bands': [
                    'hp cutoff=25',
                    'peak cutoff=125 q=0.62 gain=5.0dB',
                    *(['peak cutoff=44 q=1.5 gain=-2.6dB', 'peak cutoff=182 q=1.1 gain=2.6dB', 'peak cutoff=400 q=0.9 gain=-2.4dB', 'peak cutoff=740 q=2.8 gain=2.0dB', 'peak cutoff=885 q=3.5 gain=-2.2dB'] if ON['silver_warm_eq_5'] else []),
                    'peak cutoff=890 q=1.15 gain=-4.8dB' if ON['silk_yaman_refract_3'] else 'peak cutoff=920 q=1.10 gain=-3.2dB',
                    *(['peak cutoff=340 q=0.7 gain=-2.0dB', 'peak cutoff=749 q=1.8 gain=1.6dB', 'peak cutoff=2000 q=0.8 gain=2.2dB'] if ON['silver_prism_eq_6'] else []),
                    *(['peak cutoff=44 q=2.6 gain=-1.8dB', 'peak cutoff=877 q=2.4 gain=-2.2dB'] if ON['tangent_877_glass_7'] else []),
                    *(['peak cutoff=71 q=2.0 gain=1.2dB', 'peak cutoff=877 q=2.2 gain=-0.8dB'] if ON['silver_38hz_flat_8'] else []),
                    *(['peak cutoff=44 q=2.6 gain=-1.3dB', 'peak cutoff=749 q=2.0 gain=1.2dB'] if ON['tangent_crystal_44_9'] else []),
                    *(['peak cutoff=37 q=2.6 gain=1.0dB', 'peak cutoff=71 q=2.0 gain=0.9dB', 'peak cutoff=877 q=2.4 gain=-0.9dB'] if ON['silver_flat38_glass_10'] else []),
                    *(['peak cutoff=182 q=2.4 gain=0.7dB', 'peak cutoff=44 q=2.8 gain=-0.5dB', 'peak cutoff=749 q=2.2 gain=0.4dB'] if ON['silver_crystal_182_11'] else []),
                    *(['peak cutoff=37 q=2.6 gain=0.7dB', 'peak cutoff=71 q=2.4 gain=0.5dB'] if ON['silver_flat38_71_12'] else []),
                    *(['peak cutoff=36 q=2.6 gain=1.4dB', 'peak cutoff=44 q=3.2 gain=-0.4dB', 'peak cutoff=182 q=2.4 gain=0.4dB'] if ON['silver_crystal_18_coh58_13'] else []),
                    *(['peak cutoff=44 q=3.2 gain=-0.5dB', 'peak cutoff=36 q=2.6 gain=0.8dB', 'peak cutoff=3078 q=2.4 gain=-0.4dB'] if ON['silver_crystal_20_lock_14'] else []),
                    *(['peak cutoff=36 q=2.6 gain=0.9dB', 'peak cutoff=44 q=3.2 gain=-0.7dB', 'peak cutoff=71 q=2.4 gain=0.6dB', 'peak cutoff=114 q=2.4 gain=0.6dB', 'peak cutoff=182 q=2.4 gain=0.4dB', 'peak cutoff=1404 q=2.4 gain=-0.5dB', 'peak cutoff=3078 q=2.4 gain=-0.3dB'] if ON['silver_ultra_18_coh54_15'] else []),
                    *(['peak cutoff=36 q=2.6 gain=1.2dB', 'peak cutoff=44 q=3.2 gain=-1.1dB', 'peak cutoff=71 q=2.4 gain=0.6dB', 'peak cutoff=114 q=2.4 gain=0.6dB', 'peak cutoff=182 q=2.4 gain=0.5dB', 'peak cutoff=1404 q=2.4 gain=-0.5dB', 'peak cutoff=3078 q=2.6 gain=-0.6dB', 'peak cutoff=3601 q=2.4 gain=0.7dB', 'peak cutoff=5767 q=2.4 gain=-0.5dB', 'peak cutoff=7895 q=2.4 gain=-0.5dB', 'peak cutoff=12643 q=2.2 gain=0.6dB'] if ON['silver_ultra_15_coh48_16'] else []),
                    *(['peak cutoff=36 q=2.6 gain=1.4dB', 'peak cutoff=44 q=3.2 gain=-1.1dB', 'peak cutoff=71 q=2.6 gain=0.7dB', 'peak cutoff=114 q=2.6 gain=0.7dB', 'peak cutoff=182 q=2.6 gain=0.7dB', 'peak cutoff=749 q=2.6 gain=0.6dB', 'peak cutoff=877 q=2.6 gain=-0.6dB', 'peak cutoff=1404 q=2.6 gain=-0.7dB', 'peak cutoff=2249 q=2.6 gain=-0.6dB', 'peak cutoff=3078 q=2.6 gain=-0.8dB', 'peak cutoff=3601 q=2.6 gain=0.8dB', 'peak cutoff=12643 q=2.2 gain=0.8dB'] if ON['silver_ultra_14_coh42_17'] else []),
                    *(['peak cutoff=37 q=3.2 gain=3.0dB', 'peak cutoff=46 q=3.8 gain=-2.8dB', 'peak cutoff=71 q=2.8 gain=0.8dB', 'peak cutoff=90 q=2.6 gain=-1.1dB', 'peak cutoff=342 q=2.8 gain=0.7dB', 'peak cutoff=400 q=2.8 gain=0.4dB', 'peak cutoff=877 q=2.8 gain=-1.0dB', 'peak cutoff=3078 q=2.8 gain=-0.8dB', 'peak cutoff=3601 q=2.8 gain=1.1dB', 'peak cutoff=4213 q=2.8 gain=-0.8dB', 'peak cutoff=4930 q=2.8 gain=0.7dB', 'peak cutoff=14000 q=1.8 gain=1.0dB'] if ON['silver_ultra_12_coh35_18'] else []),
                    *(['peak cutoff=71 q=2.6 gain=0.6dB', 'peak cutoff=110 q=2.2 gain=0.6dB', 'peak cutoff=182 q=2.8 gain=0.5dB', 'peak cutoff=213 q=3.2 gain=-0.9dB', 'peak cutoff=468 q=3.2 gain=-1.5dB', 'peak cutoff=641 q=3.0 gain=-0.6dB', 'peak cutoff=760 q=2.4 gain=1.0dB', 'peak cutoff=1643 q=2.8 gain=0.5dB', 'peak cutoff=2631 q=2.8 gain=0.6dB', 'peak cutoff=4213 q=2.8 gain=-0.6dB', 'peak cutoff=5767 q=2.6 gain=-0.8dB', 'peak cutoff=9237 q=2.6 gain=-0.6dB', 'peak cutoff=14800 q=1.8 gain=0.6dB'] if ON['silver_profile_13_coh28_19'] else []),
                    *(['peak cutoff=37 q=3.2 gain=1.4dB', 'peak cutoff=46 q=3.8 gain=-0.7dB', 'peak cutoff=83 q=2.8 gain=-0.5dB', 'peak cutoff=182 q=3.0 gain=0.7dB', 'peak cutoff=292 q=3.0 gain=0.5dB', 'peak cutoff=400 q=3.0 gain=0.5dB', 'peak cutoff=468 q=3.2 gain=-0.5dB', 'peak cutoff=547 q=3.4 gain=1.1dB', 'peak cutoff=749 q=3.0 gain=0.6dB', 'peak cutoff=1404 q=2.8 gain=-0.9dB', 'peak cutoff=2100 q=2.2 gain=-0.9dB', 'peak cutoff=3078 q=2.8 gain=-0.9dB', 'peak cutoff=6748 q=2.4 gain=0.6dB'] if ON['silver_profile_13_coh26_20'] else []),
                    *(['peak cutoff=37 q=3.4 gain=1.8dB', 'peak cutoff=45 q=3.8 gain=-1.1dB', 'peak cutoff=71 q=3.4 gain=0.9dB', 'peak cutoff=83 q=3.8 gain=-0.5dB', 'peak cutoff=114 q=3.6 gain=0.7dB', 'peak cutoff=468 q=3.6 gain=-0.4dB', 'peak cutoff=641 q=3.8 gain=-0.7dB', 'peak cutoff=749 q=3.8 gain=0.7dB', 'peak cutoff=877 q=3.8 gain=-0.8dB', 'peak cutoff=1643 q=3.4 gain=0.5dB', 'peak cutoff=2631 q=3.4 gain=0.4dB', 'peak cutoff=3078 q=3.8 gain=-0.6dB', 'peak cutoff=3601 q=3.6 gain=0.4dB', 'peak cutoff=4213 q=3.8 gain=-0.6dB', 'peak cutoff=4930 q=3.4 gain=0.6dB', 'peak cutoff=5767 q=3.6 gain=-0.5dB', 'peak cutoff=8500 q=2.6 gain=-0.5dB'] if ON['silver_profile_14_coh23_21'] else []),
                    *(['peak cutoff=37 q=3.4 gain=1.4dB', 'peak cutoff=45 q=3.8 gain=-1.1dB', 'peak cutoff=71 q=3.6 gain=0.8dB', 'peak cutoff=114 q=3.6 gain=0.6dB', 'peak cutoff=182 q=3.8 gain=0.5dB', 'peak cutoff=342 q=3.6 gain=-0.7dB', 'peak cutoff=547 q=3.8 gain=0.7dB', 'peak cutoff=641 q=3.8 gain=-0.8dB', 'peak cutoff=877 q=3.8 gain=-0.7dB', 'peak cutoff=1404 q=3.6 gain=-0.5dB', 'peak cutoff=2249 q=3.8 gain=-0.6dB', 'peak cutoff=3078 q=3.8 gain=-0.5dB', 'peak cutoff=3601 q=3.6 gain=0.8dB', 'peak cutoff=4213 q=3.8 gain=-0.5dB', 'peak cutoff=5767 q=3.6 gain=-0.4dB', 'peak cutoff=6748 q=3.4 gain=0.5dB', 'peak cutoff=10806 q=2.8 gain=0.5dB'] if ON['silver_profile_13_coh23_22'] else []),
                    *(['peak cutoff=37 q=3.4 gain=1.1dB', 'peak cutoff=45 q=4.0 gain=-0.9dB', 'peak cutoff=61 q=3.6 gain=-0.3dB', 'peak cutoff=71 q=3.4 gain=0.5dB', 'peak cutoff=83 q=3.6 gain=-0.6dB', 'peak cutoff=114 q=3.6 gain=0.3dB', 'peak cutoff=133 q=3.8 gain=-0.3dB', 'peak cutoff=213 q=3.8 gain=-0.3dB', 'peak cutoff=547 q=3.8 gain=0.3dB', 'peak cutoff=2249 q=3.6 gain=-0.4dB', 'peak cutoff=3078 q=3.6 gain=-0.4dB', 'peak cutoff=4213 q=3.6 gain=-0.3dB', 'peak cutoff=7895 q=3.2 gain=-0.3dB'] if ON['silver_profile_13_coh21_23'] else []),
                    *(['peak cutoff=37 q=3.4 gain=1.4dB', 'peak cutoff=45 q=4.0 gain=-1.2dB', 'peak cutoff=71 q=3.4 gain=0.6dB', 'peak cutoff=83 q=3.8 gain=-1.1dB', 'peak cutoff=97 q=3.6 gain=0.5dB', 'peak cutoff=182 q=3.8 gain=0.5dB', 'peak cutoff=400 q=3.6 gain=0.6dB', 'peak cutoff=468 q=3.8 gain=-0.8dB', 'peak cutoff=547 q=3.8 gain=0.4dB', 'peak cutoff=641 q=3.8 gain=-0.8dB', 'peak cutoff=749 q=3.8 gain=0.4dB', 'peak cutoff=877 q=3.6 gain=-0.7dB', 'peak cutoff=1404 q=3.6 gain=-0.3dB', 'peak cutoff=2249 q=3.4 gain=-0.5dB', 'peak cutoff=3078 q=3.6 gain=-0.5dB', 'peak cutoff=14792 q=2.4 gain=0.5dB'] if ON['silver_profile_16_coh16_24'] else []),
                    *(['peak cutoff=37 q=3.6 gain=0.6dB', 'peak cutoff=45 q=4.2 gain=-0.5dB', 'peak cutoff=71 q=3.6 gain=0.4dB', 'peak cutoff=83 q=4.0 gain=-0.6dB', 'peak cutoff=97 q=3.8 gain=0.5dB', 'peak cutoff=250 q=3.8 gain=0.3dB', 'peak cutoff=468 q=3.8 gain=-0.4dB', 'peak cutoff=641 q=3.8 gain=-0.5dB', 'peak cutoff=1922 q=3.4 gain=-0.5dB', 'peak cutoff=3601 q=3.6 gain=0.3dB', 'peak cutoff=4930 q=3.4 gain=0.3dB', 'peak cutoff=10806 q=2.8 gain=0.3dB'] if ON['silver_profile_12_coh13_25'] else []),
                    *(['peak cutoff=37 q=3.6 gain=0.5dB', 'peak cutoff=45 q=4.2 gain=-0.4dB', 'peak cutoff=71 q=3.6 gain=0.5dB', 'peak cutoff=83 q=4.0 gain=-0.6dB', 'peak cutoff=97 q=3.8 gain=0.5dB', 'peak cutoff=213 q=3.8 gain=-0.3dB', 'peak cutoff=400 q=3.8 gain=0.4dB', 'peak cutoff=468 q=3.8 gain=-0.4dB', 'peak cutoff=547 q=3.8 gain=0.5dB', 'peak cutoff=641 q=3.8 gain=-0.3dB', 'peak cutoff=1922 q=3.4 gain=-0.3dB', 'peak cutoff=9237 q=3.0 gain=-0.3dB'] if ON['silver_profile_12_coh13_26'] else []),
                    *(['peak cutoff=37 q=3.6 gain=0.5dB', 'peak cutoff=45 q=4.2 gain=-0.4dB', 'peak cutoff=71 q=3.8 gain=0.5dB', 'peak cutoff=83 q=3.8 gain=-0.9dB', 'peak cutoff=97 q=3.8 gain=0.5dB', 'peak cutoff=182 q=3.8 gain=0.3dB', 'peak cutoff=250 q=3.8 gain=-0.3dB', 'peak cutoff=547 q=3.8 gain=0.3dB', 'peak cutoff=877 q=3.6 gain=-0.4dB', 'peak cutoff=3078 q=3.6 gain=-0.3dB', 'peak cutoff=10806 q=3.0 gain=0.3dB'] if ON['silver_profile_11_coh12_27'] else []),
                    *(['peak cutoff=37 q=3.6 gain=0.4dB', 'peak cutoff=71 q=3.8 gain=0.6dB', 'peak cutoff=83 q=3.8 gain=-0.5dB', 'peak cutoff=97 q=3.8 gain=0.6dB', 'peak cutoff=182 q=3.8 gain=0.3dB', 'peak cutoff=250 q=3.8 gain=0.4dB', 'peak cutoff=641 q=3.8 gain=-0.4dB', 'peak cutoff=877 q=3.6 gain=-0.7dB', 'peak cutoff=1922 q=3.6 gain=-0.4dB', 'peak cutoff=2249 q=3.6 gain=-0.3dB', 'peak cutoff=6748 q=3.4 gain=0.3dB'] if ON['silver_profile_11_coh11_28'] else []),
                    *(['peak cutoff=37 q=3.6 gain=0.2dB', 'peak cutoff=45 q=4.2 gain=-0.2dB', 'peak cutoff=61 q=3.8 gain=-0.2dB', 'peak cutoff=71 q=3.8 gain=0.3dB', 'peak cutoff=83 q=3.8 gain=-0.8dB', 'peak cutoff=97 q=3.8 gain=0.5dB', 'peak cutoff=400 q=3.8 gain=0.2dB', 'peak cutoff=547 q=3.8 gain=0.2dB', 'peak cutoff=641 q=3.8 gain=-0.2dB', 'peak cutoff=2631 q=3.6 gain=-0.4dB', 'peak cutoff=14792 q=2.6 gain=0.4dB'] if ON['silver_profile_11_coh10_29'] else []),
                    *(['peak cutoff=71 q=4.2 gain=0.5dB', 'peak cutoff=83 q=4.4 gain=-0.4dB', 'peak cutoff=97 q=4.2 gain=0.5dB', 'peak cutoff=156 q=3.8 gain=0.3dB', 'peak cutoff=400 q=3.8 gain=0.5dB', 'peak cutoff=547 q=4.0 gain=0.4dB', 'peak cutoff=641 q=4.2 gain=-0.8dB', 'peak cutoff=1404 q=3.6 gain=-0.4dB', 'peak cutoff=2631 q=3.8 gain=-0.9dB', 'peak cutoff=3078 q=3.8 gain=-0.5dB', 'peak cutoff=5767 q=3.4 gain=-0.3dB'] if ON['silver_profile_11_coh11_30'] else []),
                    *(['peak cutoff=37 q=5.2 gain=0.4dB', 'peak cutoff=71 q=4.4 gain=0.4dB', 'peak cutoff=83 q=4.8 gain=-0.4dB', 'peak cutoff=97 q=4.4 gain=0.5dB', 'peak cutoff=292 q=3.8 gain=0.2dB', 'peak cutoff=749 q=3.2 gain=-0.8dB', 'peak cutoff=1026 q=3.8 gain=0.4dB', 'peak cutoff=1404 q=4.0 gain=-0.4dB', 'peak cutoff=1643 q=4.0 gain=0.4dB', 'peak cutoff=2631 q=3.0 gain=-0.7dB', 'peak cutoff=6748 q=3.4 gain=0.3dB'] if ON['silver_profile_11_coh10_31'] else []),
                    *(['peak cutoff=37 q=5.2 gain=0.3dB', 'peak cutoff=71 q=4.4 gain=0.4dB', 'peak cutoff=83 q=4.8 gain=-0.5dB', 'peak cutoff=97 q=4.4 gain=0.5dB', 'peak cutoff=156 q=3.6 gain=0.5dB', 'peak cutoff=547 q=4.0 gain=0.4dB', 'peak cutoff=641 q=3.8 gain=-0.6dB', 'peak cutoff=877 q=3.8 gain=0.7dB', 'peak cutoff=1404 q=4.0 gain=-0.3dB', 'peak cutoff=2631 q=3.0 gain=-1.1dB', 'peak cutoff=12643 q=3.0 gain=-0.2dB'] if ON['silver_profile_11_coh10_32'] else []),
                    *(['peak cutoff=83 q=4.4 gain=-0.5dB', 'peak cutoff=114 q=4.2 gain=-0.4dB', 'peak cutoff=213 q=3.8 gain=-0.3dB', 'peak cutoff=547 q=3.6 gain=0.3dB', 'peak cutoff=1200 q=3.6 gain=0.3dB', 'peak cutoff=1643 q=3.4 gain=0.3dB', 'peak cutoff=2631 q=4.0 gain=-0.3dB', 'peak cutoff=3078 q=3.8 gain=0.3dB', 'peak cutoff=14792 q=2.6 gain=-0.2dB'] if ON['silver_profile_9_coh10_33'] else []),
                    *(['peak cutoff=71 q=4.2 gain=0.2dB', 'peak cutoff=83 q=4.4 gain=-0.3dB', 'peak cutoff=97 q=4.2 gain=0.3dB', 'peak cutoff=250 q=4.0 gain=-0.4dB', 'peak cutoff=342 q=4.0 gain=-0.3dB', 'peak cutoff=877 q=3.8 gain=0.2dB', 'peak cutoff=2249 q=3.6 gain=0.2dB', 'peak cutoff=10806 q=3.0 gain=0.2dB'] if ON['silver_profile_8_coh08_34'] else []),
                    *(['peak cutoff=37 q=5.6 gain=0.3dB', 'peak cutoff=71 q=4.4 gain=0.3dB', 'peak cutoff=83 q=4.6 gain=-0.3dB', 'peak cutoff=97 q=4.4 gain=0.3dB', 'peak cutoff=213 q=3.6 gain=-0.2dB', 'peak cutoff=1026 q=3.8 gain=-0.2dB', 'peak cutoff=2631 q=3.8 gain=-0.2dB'] if ON['silver_profile_7_coh07_35'] else []),
                    *(['peak cutoff=3400 q=0.85 gain=-2.8dB'] if ON['silver_warm_eq_5'] else []),
                    'peak cutoff=5800 q=0.65 gain=-4.8dB',
                    'lp cutoff=14500 q=0.75',
                ]},
            ],
        },
        'tracks': [
            {
                'name': 'prog', 'patch': 'prog-kit',
                'gain': '+8.5dB', 'pan': 0.0, 'auto': ARC_BAND,
                'fx': [
                    {'type': 'eq', 'bands': ['hp cutoff=30', 'peak cutoff=130 q=0.85 gain=3.5dB', 'peak cutoff=5600 q=0.75 gain=-4.0dB', 'lp cutoff=12800']},
                    *([{'type': 'clip', 'ceiling': '-8.0dB', 'knee': 0.7, 'link': True}] if ON['sungazer_fx_matrix_6'] else []),
                    LEV_FX,
                ],
                'notes': tracks['prog'],
            },
            {
                'name': 'abass', 'patch': 'analog-bass',
                'gain': '+8.5dB', 'pan': 0.0, 'auto': ARC_SOLO,
                'fx': [{'type': 'eq', 'bands': ['hp cutoff=30', 'peak cutoff=155 q=0.85 gain=4.5dB', 'peak cutoff=650 q=0.9 gain=-3.0dB', 'lp cutoff=2400']}, LEV_FX],
                'notes': tracks['abass'],
            },
            {
                'name': 'sub_pad', 'patch': 'sub',
                'gain': '+5.5dB', 'pan': 0.0, 'auto': ARC_BAND,
                'fx': [{'type': 'eq', 'bands': ['hp cutoff=28', 'lp cutoff=110 q=0.7']}, LEV_FX],
                'notes': tracks['sub_pad'],
            },
            {
                'name': 'piano', 'patch': 'piano-additive',
                'gain': '-3.0dB', 'pan': -0.18, 'auto': ARC_SOLO,
                'fx': [{'type': 'eq', 'bands': ['hp cutoff=90', 'peak cutoff=185 q=0.85 gain=3.5dB', 'peak cutoff=620 q=0.8 gain=-3.0dB', 'lp cutoff=8800']}, LEV_FX],
                'notes': tracks['piano'],
            },
            {
                'name': 'dx', 'patch': 'dx-epiano', 'out': 'synths',
                'gain': '+5.0dB', 'pan': 0.28,
                'auto': ({**ARC_BAND, 'rot': {'points': [['0b', 0.22], [f'{t_g0:g}b', 0.16], [f'{t_h0:g}b', 0.68], [f'{t_r0:g}b', 0.18], [f'{t_e1:g}b', 0.15]]}} if ON['rotary_stutter_fx_5'] else ARC_BAND),
                'fx': [
                    *([{'type': 'rotary', 'speed': {'value': 0, 'mod': [{'src': 'auto.rot', 'amount': 1}]}, 'doppler': 0.55, 'depth': 0.55, 'spread': 0.85, 'mix': 0.45}] if ON['rotary_stutter_fx_5'] else []),
                    LEV_FX,
                ],
                'notes': tracks['dx'],
            },
            {
                'name': 'terrain', 'patch': 'terrain-keys', 'out': 'synths',
                'gain': '+2.0dB', 'pan': -0.34, 'auto': ARC_BAND,
                'fx': [{'type': 'reverb', 'kind': 'hall', 'decay': '2.0s', 'mix': 0.20}, LEV_FX],
                'notes': tracks['terrain'],
            },
            {
                'name': 'cz', 'patch': 'cz-pad', 'out': 'synths',
                'gain': '+10.5dB', 'pan': 0.0, 'auto': ARC_BAND,
                'fx': [
                    *([{'type': 'morph', 'mode': 'cross', 'key': 'dx', 'amount': 0.35}] if ON['sungazer_fx_matrix_6'] else []),
                    LEV_FX,
                ],
                'notes': tracks['cz'],
            },
            {
                'name': 'arp', 'patch': 'arp-pluck', 'out': 'synths',
                'gain': '+31.5dB', 'pan': 0.36,
                'auto': ({**ARC_BAND, 'st': {'points': [['0b', 0.0], [f'{t_h0 - 0.5:g}b', 0.0], [f'{t_h0 + 0.5:g}b', 0.55], [f'{t_h1 - 0.5:g}b', 0.55], [f'{t_h1 + 0.5:g}b', 0.0]]}} if ON['rotary_stutter_fx_5'] else ARC_BAND),
                'fx': [
                    *([{'type': 'stutter', 'slice': '1/16', 'repeats': 3, 'chance': 0.40, 'reverse': True, 'seed': 6, 'mix': {'value': 0, 'mod': [{'src': 'auto.st', 'amount': 1}]}}] if ON['rotary_stutter_fx_5'] else []),
                    *([{'type': 'ott', 'depth': 0.28, 'time': 0.3}] if ON['sungazer_fx_matrix_6'] else []),
                    LEV_FX,
                ],
                'notes': tracks['arp'],
            },
            {
                'name': 'glock', 'patch': 'modal-glock',
                'gain': '+9.5dB', 'pan': -0.28, 'auto': ARC_SOLO,
                'fx': [{'type': 'eq', 'bands': ['hp cutoff=350', 'lp cutoff=9500']}, {'type': 'reverb', 'kind': 'hall', 'decay': '1.8s', 'mix': 0.22}, LEV_FX],
                'notes': tracks['glock'],
            },
            {
                'name': 'slead', 'patch': 'synth-lead', 'out': 'synths',
                'gain': '+9.5dB', 'pan': 0.06, 'auto': ARC_SOLO,
                'fx': [{'type': 'eq', 'bands': ['hp cutoff=180', 'peak cutoff=2400 q=1.0 gain=-2.5dB', 'lp cutoff=7200']}, LEV_FX],
                'notes': tracks['slead'],
            },
            {
                'name': 'boc', 'patch': 'boc-lead', 'out': 'synths',
                'gain': '+12.0dB', 'pan': -0.06,
                'auto': ({**ARC_SOLO, 'lm': {'points': [['0b', 0.0], [f'{t_g0 + 31.5:g}b', 0.0], [f'{t_g0 + 32.0:g}b', 0.28], [f'{t_g1 - 0.5:g}b', 0.28], [f'{t_g1:g}b', 0.0]]}} if ON['lpc_aurora_answer_7'] else ARC_SOLO),
                'fx': [
                    *([{'type': 'lpc', 'pitch': 'A3', 'bits': 6, 'mix': {'value': 0, 'mod': [{'src': 'auto.lm', 'amount': 1}]}}] if ON['lpc_aurora_answer_7'] else []),
                    LEV_FX,
                ],
                'notes': tracks['boc'],
            },
        ],
    }
    if ON['five_eight_break_2']:
        song['tracks'].append({
            'name': 'scanned', 'patch': 'scanned-mallet',
            'gain': '+7.0dB', 'pan': 0.22, 'auto': ARC_SOLO,
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=180', 'lp cutoff=8200']}, {'type': 'reverb', 'kind': 'room', 'decay': '1.2s', 'mix': 0.16}, LEV_FX],
            'notes': tracks['scanned'],
        })
    if ON['rossler_counter_2']:
        song['tracks'].append({
            'name': 'rossler', 'patch': 'rossler-lead', 'out': 'synths',
            'gain': '+5.5dB', 'pan': -0.26, 'auto': ARC_SOLO,
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=220', 'peak cutoff=1800 q=1.0 gain=-2.5dB', 'lp cutoff=6200']}, {'type': 'reverb', 'kind': 'hall', 'decay': '2.0s', 'mix': 0.22}, LEV_FX],
            'notes': tracks['rossler'],
        })
    if ON['acid_squelch_duel_3']:
        song['tracks'].append({
            'name': 'acid', 'patch': 'acid', 'out': 'synths',
            'gain': '+0.5dB', 'pan': 0.16, 'auto': ARC_SOLO,
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=85', 'peak cutoff=1100 q=1.0 gain=2.0dB', 'lp cutoff=5800']}, LEV_FX],
            'notes': tracks['acid'],
        })
    if ON['piano_canon_drop_3'] or ON['silk_yaman_refract_3'] or ON['prism_synthduel7_t3v19_shakti_drone_twin_29'] or ON['tangent_pianoburn9_t5v20_addis_walk_twin_30'] or ON['hyper11_math13_t7v19_aurora_frost_30'] or ON['tangent_pianoburn9_t5v21_addis_life_twin_31'] or ON['prism_synthduel7_t7v20_aurora_glacier_twin_31'] or ON['prism_synthduel7_t5v22_addis_lsys_twin_32'] or ON['break5_hyper11_t7v22_aurora_markov_32'] or ON['tangent_pianoburn9_t5v23_addis_markov_twin_33'] or ON['hyper11_math13_t3v23_shakti_ca_33'] or ON['prism_synthduel7_t5v24_addis_agogo_twin_34'] or ON['tangent_pianoburn9_t7v24_aurora_life_twin_34'] or ON['tangent_pianoburn9_t5v25_addis_plate_twin_35'] or ON['hyper11_math13_t3v25_shakti_vibes_35']:
        song['tracks'].append({
            'name': 'vosim', 'patch': 'vosim-bell',
            'gain': '+7.5dB', 'pan': -0.22, 'auto': ARC_SOLO,
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=260', 'peak cutoff=2600 q=1.0 gain=-2.5dB', 'lp cutoff=8800']}, LEV_FX],
            'notes': tracks['vosim'],
        })
    if ON['northern_glass_bridge_4'] or ON['hyper11_t7v16_aurora_guitar_27'] or ON['math13_t7v17_aurora_psteel_28'] or ON['break5_hyper11_t7v18_aurora_cloud_29'] or ON['prism_synthduel7_t3v19_shakti_drone_twin_29'] or ON['tangent_pianoburn9_t5v20_addis_walk_twin_30'] or ON['hyper11_math13_t7v19_aurora_frost_30'] or ON['tangent_pianoburn9_t5v21_addis_life_twin_31'] or ON['prism_synthduel7_t7v20_aurora_glacier_twin_31'] or ON['prism_synthduel7_t5v22_addis_lsys_twin_32'] or ON['break5_hyper11_t7v22_aurora_markov_32'] or ON['tangent_pianoburn9_t5v23_addis_markov_twin_33'] or ON['hyper11_math13_t3v23_shakti_ca_33'] or ON['prism_synthduel7_t5v24_addis_agogo_twin_34'] or ON['tangent_pianoburn9_t7v24_aurora_life_twin_34'] or ON['tangent_pianoburn9_t5v25_addis_plate_twin_35'] or ON['hyper11_math13_t3v25_shakti_vibes_35']:
        song['tracks'].append({
            'name': 'risset', 'patch': 'risset-bell',
            'gain': '+7.5dB', 'pan': 0.24, 'auto': ARC_SOLO,
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=240', 'peak cutoff=3200 q=1.0 gain=-2.5dB', 'lp cutoff=8800']}, {'type': 'reverb', 'kind': 'hall', 'decay': '2.4s', 'mix': 0.24}, LEV_FX],
            'notes': tracks['risset'],
        })
        song['tracks'].append({
            'name': 'psteel', 'patch': 'pedal-steel', 'out': 'synths',
            'gain': '+8.0dB', 'pan': -0.20, 'auto': ARC_SOLO,
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=180', 'peak cutoff=1600 q=1.0 gain=-2.0dB', 'lp cutoff=5600']}, {'type': 'reverb', 'kind': 'hall', 'decay': '2.4s', 'mix': 0.26}, LEV_FX],
            'notes': tracks['psteel'],
        })
    if ON['clave_polyrhythm_11_4']:
        song['tracks'].append({
            'name': 'clave', 'patch': 'cm-clave',
            'gain': '+6.0dB', 'pan': -0.32, 'auto': ARC_BAND,
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=600', 'lp cutoff=6500']}, LEV_FX],
            'notes': tracks['clave'],
        })
    if ON['risset_clock_t7v4_8']:
        # Infinitely-accelerating Jean-Claude Risset clock floating across break_5 into hyper_11 (completing 7/7 time coverage!)
        t_sp0 = sec_t.get('break_5', sec_t['hyper_11'])[0]
        song['tracks'].append({
            'name': 'spiral', 'patch': 'glock',
            'gain': '+4.0dB', 'pan': 0.24, 'at': f'{t_sp0:g}b',
            'risset': {'cycle': '4bar', 'layers': 3, 'length': '8bar', 'pitch': False},
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=500', 'lp cutoff=8500']}, {'type': 'reverb', 'kind': 'hall', 'decay': '2.4s', 'mix': 0.26}],
            'score': 'Gb5/0.5b@78 Ab5/0.5b@68 Bb5/0.5b@74 Db6/0.5b@72 Eb6/0.5b@76 Db6/0.5b@70 Bb5/0.5b@72 Ab5/0.5b@68',
        })
    if ON['brecker_11_sax_brass_9'] or ON['corea_brecker_burn9_10'] or ON['refract_t7v5_nordic_10'] or ON['prism7_afro_unison_11'] or ON['hyper11_snarky_apex_12'] or ON['tangent9_t3v6_yaman_jor_12'] or ON['refract9_t7v6_aurora_hand_13'] or ON['math13_tigran_unison_13'] or ON['synthduel7_t1v7_rtf_chase_14'] or ON['break5_t1v7_just_glock_14'] or ON['prism7_t5v7_addis_brass_15'] or ON['glass4_t7v7_nordic_bell_15'] or ON['crystal9_t3v8_yaman_bell_16'] or ON['pianoburn9_t1v8_brass_fire_16'] or ON['refract9_t3v9_glock_bell_17'] or ON['break5_t1v9_canterbury_shout_17'] or ON['tangent_pianoburn9_t1v10_glock_twin_18'] or ON['math13_t7v9_est13_sprint_18'] or ON['prism_synthduel7_t7v10_glass_twin_19'] or ON['refract9_t5v10_balkan_chase_19'] or ON['hyper11_t1v11_holdsworth_20'] or ON['tangent_pianoburn9_t5v11_washint_twin_20'] or ON['prism_synthduel7_t3v12_shakti_twin_21'] or ON['break5_t1v12_lydian_cadence_21'] or ON['tangent_pianoburn9_t5v12_kemet_twin_22'] or ON['math13_t1v13_copper_horizon_22'] or ON['prism_synthduel7_t7v13_aurora_twin_23'] or ON['hyper11_t5v13_addis_brass_23'] or ON['prism_synthduel7_t5v14_addis_twin_24'] or ON['math13_t7v14_velvet_prism_24'] or ON['prism_synthduel7_t3v15_shakti_sarangi_25'] or ON['hyper11_t5v15_addis_masinko_25'] or ON['tangent_pianoburn9_t5v16_addis_krar_twin_26'] or ON['break5_t3v16_shakti_glock_26'] or ON['prism_synthduel7_t1v17_copper_plate_twin_27'] or ON['hyper11_t7v16_aurora_guitar_27'] or ON['tangent_pianoburn9_t5v17_addis_sync_twin_28'] or ON['math13_t7v17_aurora_psteel_28'] or ON['prism_synthduel7_t3v19_shakti_drone_twin_29'] or ON['break5_hyper11_t7v18_aurora_cloud_29'] or ON['tangent_pianoburn9_t5v20_addis_walk_twin_30'] or ON['hyper11_math13_t7v19_aurora_frost_30'] or ON['tangent_pianoburn9_t5v21_addis_life_twin_31'] or ON['prism_synthduel7_t7v20_aurora_glacier_twin_31'] or ON['prism_synthduel7_t5v22_addis_lsys_twin_32'] or ON['break5_hyper11_t7v22_aurora_markov_32'] or ON['tangent_pianoburn9_t5v23_addis_markov_twin_33'] or ON['hyper11_math13_t3v23_shakti_ca_33'] or ON['prism_synthduel7_t5v24_addis_agogo_twin_34'] or ON['tangent_pianoburn9_t7v24_aurora_life_twin_34'] or ON['tangent_pianoburn9_t5v25_addis_plate_twin_35'] or ON['hyper11_math13_t3v25_shakti_vibes_35']:
        song['tracks'].extend([
            {
                'name': 'asax', 'patch': 'alto-sax',
                'gain': '+10.5dB', 'pan': -0.24, 'auto': ARC_SOLO,
                'fx': [{'type': 'eq', 'bands': ['hp cutoff=200', 'lp cutoff=7800']}, {'type': 'reverb', 'kind': 'hall', 'decay': '1.8s', 'mix': 0.22}],
                'notes': tracks['asax'],
            },
            {
                'name': 'pbrass', 'patch': 'brass',
                'gain': '+6.0dB', 'pan': 0.28, 'auto': ARC_BAND,
                'fx': [{'type': 'eq', 'bands': ['hp cutoff=160', 'lp cutoff=6800']}, {'type': 'reverb', 'kind': 'room', 'decay': '1.3s', 'mix': 0.18}],
                'notes': tracks['pbrass'],
            },
        ])
    if ON['plate_metric_chimes_9']:
        song['tracks'].append({
            'name': 'mplate', 'patch': 'rt-plate',
            'gain': '+6.0dB', 'pan': -0.34, 'auto': ARC_BAND,
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=600', 'lp cutoff=9500']}, {'type': 'reverb', 'kind': 'hall', 'decay': '2.0s', 'mix': 0.24}],
            'notes': tracks['mplate'],
        })
    v7_any = ON['prism_poly_clave_7'] or ON['lpc_aurora_answer_7'] or ON['tangent_877_glass_7']
    v6_any = ON['refract_est_cadenza_6'] or ON['sungazer_fx_matrix_6'] or ON['silver_prism_eq_6']
    v5_any = ON['tigran_math_13_5'] or ON['rotary_stutter_fx_5'] or ON['silver_warm_eq_5']
    v4_any = ON['northern_glass_bridge_4'] or ON['clave_polyrhythm_11_4'] or ON['canon_breathing_arc_4']
    v3_any = ON['acid_squelch_duel_3'] or ON['piano_canon_drop_3'] or ON['silk_yaman_refract_3']
    if ON['math13_euclid_glock_11']:
        t_m13, _ = sec_t['math_13']
        song['tracks'].append({
            'name': 'glock_euc', 'patch': 'modal-glock',
            'gain': '+2.5dB', 'pan': 0.34, 'at': f'{t_m13:g}b',
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=480', 'lp cutoff=8800']}, {'type': 'reverb', 'kind': 'hall', 'decay': '1.9s', 'mix': 0.28}],
            'score': '[ (F5|C6)(5,13)/8@78 ]x8',
        })
    v35_any = ON['tangent_pianoburn9_t5v25_addis_plate_twin_35'] or ON['hyper11_math13_t3v25_shakti_vibes_35'] or ON['silver_profile_7_coh07_35']
    v34_any = ON['prism_synthduel7_t5v24_addis_agogo_twin_34'] or ON['tangent_pianoburn9_t7v24_aurora_life_twin_34'] or ON['silver_profile_8_coh08_34']
    v33_any = ON['tangent_pianoburn9_t5v23_addis_markov_twin_33'] or ON['hyper11_math13_t3v23_shakti_ca_33'] or ON['silver_profile_9_coh10_33']
    v32_any = ON['prism_synthduel7_t5v22_addis_lsys_twin_32'] or ON['break5_hyper11_t7v22_aurora_markov_32'] or ON['silver_profile_11_coh10_32']
    v31_any = ON['tangent_pianoburn9_t5v21_addis_life_twin_31'] or ON['prism_synthduel7_t7v20_aurora_glacier_twin_31'] or ON['silver_profile_11_coh10_31']
    v30_any = ON['tangent_pianoburn9_t5v20_addis_walk_twin_30'] or ON['hyper11_math13_t7v19_aurora_frost_30'] or ON['silver_profile_11_coh11_30']
    v29_any = ON['prism_synthduel7_t3v19_shakti_drone_twin_29'] or ON['break5_hyper11_t7v18_aurora_cloud_29'] or ON['silver_profile_11_coh10_29']
    v28_any = ON['tangent_pianoburn9_t5v17_addis_sync_twin_28'] or ON['math13_t7v17_aurora_psteel_28'] or ON['silver_profile_11_coh11_28']
    v27_any = ON['prism_synthduel7_t1v17_copper_plate_twin_27'] or ON['hyper11_t7v16_aurora_guitar_27'] or ON['silver_profile_11_coh12_27']
    v26_any = ON['tangent_pianoburn9_t5v16_addis_krar_twin_26'] or ON['break5_t3v16_shakti_glock_26'] or ON['silver_profile_12_coh13_26']
    v25_any = ON['prism_synthduel7_t3v15_shakti_sarangi_25'] or ON['hyper11_t5v15_addis_masinko_25'] or ON['silver_profile_12_coh13_25']
    v24_any = ON['prism_synthduel7_t5v14_addis_twin_24'] or ON['math13_t7v14_velvet_prism_24'] or ON['silver_profile_16_coh16_24']
    v23_any = ON['prism_synthduel7_t7v13_aurora_twin_23'] or ON['hyper11_t5v13_addis_brass_23'] or ON['silver_profile_13_coh21_23']
    v22_any = ON['tangent_pianoburn9_t5v12_kemet_twin_22'] or ON['math13_t1v13_copper_horizon_22'] or ON['silver_profile_13_coh23_22']
    v21_any = ON['prism_synthduel7_t3v12_shakti_twin_21'] or ON['break5_t1v12_lydian_cadence_21'] or ON['silver_profile_14_coh23_21']
    v20_any = ON['hyper11_t1v11_holdsworth_20'] or ON['tangent_pianoburn9_t5v11_washint_twin_20'] or ON['silver_profile_13_coh26_20']
    v19_any = ON['prism_synthduel7_t7v10_glass_twin_19'] or ON['refract9_t5v10_balkan_chase_19'] or ON['silver_profile_13_coh28_19']
    v18_any = ON['tangent_pianoburn9_t1v10_glock_twin_18'] or ON['math13_t7v9_est13_sprint_18'] or ON['silver_ultra_12_coh35_18']
    v17_any = ON['refract9_t3v9_glock_bell_17'] or ON['break5_t1v9_canterbury_shout_17'] or ON['silver_ultra_14_coh42_17']
    v16_any = ON['crystal9_t3v8_yaman_bell_16'] or ON['pianoburn9_t1v8_brass_fire_16'] or ON['silver_ultra_15_coh48_16']
    v15_any = ON['prism7_t5v7_addis_brass_15'] or ON['glass4_t7v7_nordic_bell_15'] or ON['silver_ultra_18_coh54_15']
    v14_any = ON['synthduel7_t1v7_rtf_chase_14'] or ON['break5_t1v7_just_glock_14'] or ON['silver_crystal_20_lock_14']
    v13_any = ON['refract9_t7v6_aurora_hand_13'] or ON['math13_tigran_unison_13'] or ON['silver_crystal_18_coh58_13']
    v12_any = ON['hyper11_snarky_apex_12'] or ON['tangent9_t3v6_yaman_jor_12'] or ON['silver_flat38_71_12']
    v11_any = ON['prism7_afro_unison_11'] or ON['math13_euclid_glock_11'] or ON['silver_crystal_182_11']
    v10_any = ON['corea_brecker_burn9_10'] or ON['refract_t7v5_nordic_10'] or ON['silver_flat38_glass_10']
    v9_any = ON['brecker_11_sax_brass_9'] or ON['plate_metric_chimes_9'] or ON['tangent_crystal_44_9']
    v8_any = ON['tigran_duel_unison_8'] or ON['risset_clock_t7v4_8'] or ON['silver_38hz_flat_8']
    if v35_any:
        song['about'] = song['about'].replace(' v1.', ' v35 (matched 4-bar rotating 9/8 Ethio-Tezeta asax+slead+boc twin across tangent_9 & piano_burn_9 bars 8-15 answering t5 v25, 4-bar rotating 11/8 & 13/8 Shakti/Yaman asax+slead+boc counterpoint across hyper_11 bars 8-15 & math_13 bars 0-6 answering t3 v25, and 7-band spaced album-profile cohesion EQ).')
    elif v34_any:
        song['about'] = song['about'].replace(' v1.', ' v34 (matched 4-bar rotating 7/8 Ethio-Tezeta twin across prism_7 & synth_duel_7 bars 0-7 answering t5 v24, matched 4-bar rotating 9/8 Nordic-ECM twin across tangent_9 & piano_burn_9 bars 0-7 answering t7 v24, and 8-band spaced album-profile cohesion EQ).')
    elif v33_any:
        song['about'] = song['about'].replace(' v1.', ' v33 (matched 4-bar rotating 9/8 Ethio-Tezeta twin across tangent_9 & piano_burn_9 bars 8-15 answering t5 v23, 4-bar rotating 11/8 and 13/8 Shakti/Yaman counterpoint across hyper_11 bars 8-15 & math_13 bars 0-6 answering t3 v23, and 9-band spaced album-profile cohesion EQ).')
    elif v32_any:
        song['about'] = song['about'].replace(' v1.', ' v32 (Law-75 matched 4-bar rotating 7/8 Ethio-Tezeta twin across prism_7 & synth_duel_7 bars 8-15 answering t5 v22, 4-bar rotating 5/8 and 11/8 Nordic-ECM counterpoint across break_5 bars 0-12 & hyper_11 bars 0-7 answering t7 v22, and 11-band spaced album-profile cohesion EQ).')
    elif v31_any:
        song['about'] = song['about'].replace(' v1.', ' v31 (Law-75 matched swing-syncopated alternating 9/8 Ethio-Tezeta twin across tangent_9 & piano_burn_9 bars 0-7 answering t5 v21, Law-75 matched swing-syncopated alternating 7/8 Nordic-ECM twin across prism_7 & synth_duel_7 bars 0-7 answering t7 v20, and 11-band spaced album-profile cohesion EQ).')
    elif v30_any:
        song['about'] = song['about'].replace(' v1.', ' v30 (Law-75 matched syncopated alternating 9/8 Ethio-Tezeta twin across tangent_9 & piano_burn_9 bars 8-15 answering t5 v20, alternating 11/8 and 13/8 Nordic-ECM counterpoint across hyper_11 bars 8-15 & math_13 bars 0-6 answering t7 v19, and 11-band spaced album-profile cohesion EQ).')
    elif v29_any:
        song['about'] = song['about'].replace(' v1.', ' v29 (Law-75 matched alternating 7/8 Shakti/Yaman twin across prism_7 & synth_duel_7 bars 16-23 answering t3 v19, alternating 5/8 and 11/8 Nordic-ECM counterpoint with sustained 3-voice pedal-steel across break_5 & hyper_11 bars 0-7 answering t7 v18, and 11-band spaced album-profile cohesion EQ).')
    elif v28_any:
        song['about'] = song['about'].replace(' v1.', ' v28 (Law-75 matched alternating 9/8 Ethio-Tezeta twin across tangent_9 & piano_burn_9 bars 0-7 answering t5 v17, alternating 13/8 Nordic-ECM counterpoint with octave pedal-steel across math_13 bars 0-6 answering t7 v17, and 11-band spaced album-profile cohesion EQ).')
    elif v27_any:
        song['about'] = song['about'].replace(' v1.', ' v27 (Law-75 matched alternating 7/8 Brecker/Canterbury twin across prism_7 & synth_duel_7 bars 0-7 answering t1 v17, alternating 11/8 Nordic-ECM counterpoint across hyper_11 bars 8-15 answering t7 v16, and 11-band spaced album-profile cohesion EQ).')
    elif v26_any:
        song['about'] = song['about'].replace(' v1.', ' v26 (Law-75 matched alternating 9/8 Ethio-Tezeta twin across tangent_9 & piano_burn_9 bars 8-15 answering t5 v16, alternating 5/8 Shakti/Yaman chase across break_5 bars 0-12 answering t3 v16, and 11-band spaced album-profile cohesion EQ).')
    elif v25_any:
        song['about'] = song['about'].replace(' v1.', ' v25 (Law-75 matched alternating 7/8 Shakti/Yaman twin across prism_7 & synth_duel_7 bars 8-15 answering t3 v15, alternating 11/8 Ethio-Tezeta counterpoint across hyper_11 bars 0-7 answering t5 v15, and 11-band spaced album-profile cohesion EQ).')
    elif v24_any:
        song['about'] = song['about'].replace(' v1.', ' v24 (Law-75 matched alternating 7/8 Ethio-Tezeta twin across prism_7 & synth_duel_7 bars 16-23 answering t5 v14, alternating 13/8 Nordic-ECM counterpoint across math_13 answering t7 v14, and 16-band spaced album-profile cohesion EQ).')
    elif v23_any:
        song['about'] = song['about'].replace(' v1.', ' v23 (Law-75 matched alternating 7/8 Nordic-ECM twin across prism_7 & synth_duel_7 bars 0-7 answering t7 v13, driving 11/8 Ethio-Tezeta counterpoint in hyper_11 bars 12-15 answering t5 v13, and 11-band spaced album-profile cohesion EQ).')
    elif v22_any:
        song['about'] = song['about'].replace(' v1.', ' v22 (Law-75 matched alternating 9/8 Ethio-Tezeta twin across tangent_9 & piano_burn_9 bars 0-7 answering t5 v12, Copper-Horizon Lydian 13/8 counterpoint in math_13 bars 4-7 answering t1 v13 & t7 v12, and 11-band spaced album-profile cohesion EQ).')
    elif v21_any:
        song['about'] = song['about'].replace(' v1.', ' v21 (Law-75 matched 7/8 Shakti alto-sax+physical-brass+glockenspiel twin across prism_7 & synth_duel_7 bars 16-23 answering t3 v12, sparkling 5/8 Lydian counterpoint in break_5 bars 4-12 answering t1 v12, and 14-band mathematical album-profile cohesion EQ).')
    elif v20_any:
        song['about'] = song['about'].replace(' v1.', ' v20 (Holdsworth 11/8 alto-sax+physical-brass+glockenspiel counterpoint in hyper_11 bars 8-11 answering t1 v11, Law-75 matched 9/8 washint+Yaman twin across tangent_9 & piano_burn_9 bars 12-15 answering t5 v11 & t3 v11, and 13-band mathematical album-profile cohesion EQ).')
    elif v19_any:
        song['about'] = song['about'].replace(' v1.', ' v19 (Law-75 matched 7/8 Nordic-glass glock+sax+brass twin across prism_7 & synth_duel_7 answering t7 v10, driving 9/8 Balkan-Ethio chase in refract_9 bars 4-11 answering t5 v10, and 13-band mathematical album-profile cohesion EQ).')
    elif v18_any:
        song['about'] = song['about'].replace(' v1.', ' v18 (Law-75 matched 9/8 crystalline glock+brass+sax twin across tangent_9 & piano_burn_9 answering t1 v10, sparkling 13/8 sprint in math_13 answering t7 v9, and 37/46 Hz 12-band ALL 38/38 +-1.4 dB ultra-cohesion lock).')
    elif v17_any:
        song['about'] = song['about'].replace(' v1.', ' v17 (Indo-temple 9/8 glockenspiel+alto-sax+pedal-steel dialogue in refract_9 answering t3 v9, blistering 5/8 Canterbury/RTF alto-sax+brass unison shout in break_5 answering t1 v9, and 12-band ALL 38/38 +-1.7 dB ultra-cohesion lock).')
    elif v16_any:
        song['about'] = song['about'].replace(' v1.', ' v16 (Indo-math 9/8 alto-sax+pedal-steel dialogue in crystal_9 answering t3 v8, blazing 9/8 alto-sax+brass unison shout in piano_burn_9 answering t1 v8, and 10-band ALL 38/38 +-1.6 dB ultra-cohesion lock).')
    elif v15_any:
        song['about'] = song['about'].replace(' v1.', ' v15 (Addis-meets-Tigran 7/8 sax+brass unison shout in prism_7 answering t5 v7, crystalline Nordic-Lydian sax+glock chamber aria in glass_4 answering t7 v7, and 5-band ALL 38/38 +-1.8 dB ultra-cohesion polish).')
    elif v14_any:
        song['about'] = song['about'].replace(' v1.', ' v14 (explosive Return-to-Forever/Tigran 7/8 sax+brass+glock chase in synth_duel_7 answering t1 v7 rtf_head_unison_7, shimmering 5/8 sax+steel+glock break in break_5, and ALL 38/38 +-2.0 dB crystal lock).')
    elif v13_any:
        song['about'] = song['about'].replace(' v1.', ' v13 (glistening Nordic-Lydian prelude-handoff in refract_9 echoing t7 v6 aurora_nocturne_duet_6, razor-sharp Tigran 13/8 sax+brass unison break in math_13, and ALL 38/38 +-1.9 dB crystal lock).')
    elif v12_any:
        song['about'] = song['about'].replace(' v1.', ' v12 (Snarky-Puppy/Brecker 11/8 sax+brass unison apex in hyper_11, silvery 3+3+3 Raag Yaman Jor hemiola answer to t3 v6 in tangent_9, and ALL 38/38 +-2.0 dB crystal lock).')
    elif v11_any:
        song['about'] = song['about'].replace(' v1.', ' v11 (Tigran/Sons-of-Kemet 7/8 Afro-math horn+sax unison in prism_7 answering t5 v5, crystalline Euclidean (5,13)/8 glockenspiel clockwork across math_13, and ALL 38/38 +-1.9 dB crystal lock).')
    elif v10_any:
        song['about'] = song['about'].replace(' v1.', ' v10 (Chick-Corea/Michael-Brecker 9/8 piano + physical alto-sax + brass unison fugue in piano_burn_9, Nordic-glass chamber answer to t7 v5 in refract_9, and crystal +-2.0 dB 38/71/877 Hz glass lock).')
    elif v9_any:
        song['about'] = song['about'].replace(' v1.', ' v9 (Brecker/Elektrik-Band physical alto-sax [sax] + brass [lips] 11/8 & 7/8 fusion blaze answering t1 v5 copper_sync, modal metallic plate [plate] odd-meter chimes pushing synthesis 37/43, and crystal +-2.0 dB 44/749 Hz polish).')
    elif v8_any:
        song['about'] = song['about'].replace(' v1.', ' v8 (explosive Tigran-Hamasyan 7/8 unison octave-hook breakdown in synth_duel_7, infinitely-accelerating Jean-Claude risset clock completing 7/7 time + t7 v4 Lyle-Mays answer, and D1 36.7 Hz flat-38 sub bloom).')
    elif v7_any:
        song['about'] = song['about'].replace(' v1.', ' v7 (half-time Sungazer call-and-response drop in prism_7 + razor 9/8 & 13/8 polymetric clave, Lydian-augmented aurora answer to t7 v3 + automated lpc shimmer on boc completing 47/47 Warm Angle FX, and surgical 877/38 Hz glass polish).')
    elif v6_any:
        song['about'] = song['about'].replace(' v1.', ' v6 (drumless EST/Tigran chamber cadenza in refract_9 answering t7 v2, Sungazer FX matrix — tapestop brake-drop into hyper_11, spectral morph cz x dx, soft clip prog & ott arp — plus 749/165 Hz prism polish).')
    elif v5_any:
        song['about'] = song['about'].replace(' v1.', ' v5 (brand-new 13/8 Coltrane-thirds Tigran math-fusion bridge, animated Leslie rotary dx-epiano & reverse-glitch stutter arp, warm 182 Hz / silky 3.4 kHz studio balance).')
    elif v4_any:
        song['about'] = song['about'].replace(' v1.', ' v4 (Risset bell + pedal-steel t7 M7a foreshadow & t5 M5a prism_7 answer, cm-clave 7/8 & 11/8 polyrhythms + halved hyper_11 build, deep concert dynamic arc).')
    elif v3_any:
        song['about'] = song['about'].replace(' v1.', ' v3 (303 acid duel + 14-bar 5/8 break, drumless 9/8 piano/vosim canon, t3 Silk and Tabla M3a quote in refract_9).')
    elif any(ON.values()):
        song['about'] = song['about'].replace(' v1.', ' v2 (5/8 scanned-mallet breakdown + stop, Rössler chaotic counterpoint + 3:11 climax, glass_4 piano duet).')
    return song

def write_yaml(song, path):
    lines = []
    for k in ('tempo', 'event_stable', 'about', 'tail', 'true_peak', 'loudness', 'ceiling', 'buses', 'master'):
        lines.append(f"{k}: {json.dumps(song[k], ensure_ascii=False)}")
    lines.append("tracks:")
    for tr in song['tracks']:
        lines.append(f"  - {json.dumps(tr, ensure_ascii=False)}")
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, 'w') as f:
        f.write('\n'.join(lines) + '\n')

def main():
    ap = argparse.ArgumentParser(description="Generate chirpers13-t6 'Silver Tangent'.")
    ap.add_argument('--out', default=OUT)
    ap.add_argument('--form', action='store_true')
    for k, desc in SWITCHES.items():
        ap.add_argument(f'--without-{k}', action='store_true', help=desc)
        ap.add_argument(f'--with-{k}', action='store_true', help=f"force {k} on")
    a = ap.parse_args()
    for k in SWITCHES:
        if getattr(a, f'without_{k}'): ON[k] = False
        if getattr(a, f'with_{k}'): ON[k] = True
    if a.form:
        print_form()
        return
    write_yaml(compose(), a.out)

if __name__ == '__main__':
    main()
