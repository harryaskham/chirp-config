#!/usr/bin/env python3
"""chirpers13-t2 "Amber Detour" (chirper-one) — Album: Warm Angle (chirpers13).

Style: Electric 70s/modern jazz-funk fusion (Headhunters / Heavy Weather / Snarky Puppy spirit).
Key: D Dorian -> Eb Lydian -> F Lydian third-cycles -> Dmaj9#11 Lydian sunrise coda.
Tempo: 112 bpm, straight 16ths with organic pocket humanize; event_stable: true.
Meters: 11/8 (3+3+3+2 eighths = 5.5 b) <-> 4/4 (4.0 b) <-> 6/4 (6.0 b).
Form (arithmetic): intro(8x11/8) -> groove(8x11/8) -> head_a(16x11/8) -> pocket_b(16x4/4) ->
                   vibes_bridge(12x6/4) -> solo_trade(16x4/4) -> shout(16x11/8) -> coda(6x11/8 + 4x4/4).
                   513 beats @ 112 bpm = 274.8 s (~4m35s).

v1 (3 Dec): initial composition of "Amber Detour".
"""
import argparse, json, os, sys

ROOT = "/home/harry/.config/chirp"
OUT = os.path.join(ROOT, "songs", "chirpers13-t2.yaml")
BPM = 112

SWITCHES = {
    'detour_7_2': 'insert an 8-bar 7/8 electric jazz-funk modulation interlude (with wah lead) between pocket_b and vibes_bridge',
    'solo_blowout_2': 're-imagine solo_trade with half-time breakdown, wah/trumpet duel, and a unison band-stop break before shout',
    'tenor_counter_eq_2': 'independent contrary-motion/call-and-response tenor counter-melodies in head_a/shout + 114-182/641 Hz master polish',
    'copper_quote_bridge_3': 'quote t1 Copper Horizon M1a motif on muted trumpet & tenor in 6/4 vibes_bridge bars 4-11 + deepen vibes_bridge dynamic hush (-7.5 dB)',
    'duffing_synthbass_3': 'add Headhunters/Herbie nonlinear duffing-bass funk synth-bass layer across pocket_b, detour_7 & shout (short clean, held notes growl!)',
    'pocket_chromatic_reharm_3': 'reharmonise pocket_b bars 8-15 over a chromatic bass descent (G-Gb-F-E-Eb-D-Db-C) with horn-section funk punches & strat-quack 16th chops',
    'farfisa_head_funk_4': '2-bar stop-time break in groove bars 6-7 launching into head_a + sizzling 70s farfisa combo-organ riffs & stabs across groove/head_a A2/shout A2',
    'log_drum_pocket_4': 'bouncing Amapiano/modern-fusion log-drum syncopations in pocket_b bars 0-7 & solo_trade + clean 38 Hz sub warmth (+2.6 dB)',
    'silk_foreshadow_coda_4': 'foreshadow t3 Silk and Tabla M3a (Raag Yaman D-E-F#-G#-A-B-A) on vibes + mellotron-flute + trumpet-mute in coda_11 bars 2-5 handing into t3',
    'talkbox_duffing_5': 'animate duffing-bass & farfisa with a Stevie-Wonder/Herbie formant talkbox-vowel filter (LFO vowel sweep!) + answer t5 M5a (Addis Clave) in detour_7 bars 4-7',
    'horn_soli_tag_5': 'insert a roaring 4-bar 11/8 big-band horn-soli climax tag (shout_tag) between shout & coda_11 with unison trumpet/tenor/horns/farfisa/duff + bar-3 stop-time break',
    'barberpole_vibes_arc_5': 'float a silky rising barberpole phaser on rhodes_rot inside vibes_bridge + widen intro/vibes_bridge concert dynamic hush (lr -> 10+ dB)',
    'brecker_trade_shout_6': 're-imagine shout bars 0-7 as a blistering Brecker-Brothers 11/8 trading-2s showdown (trumpet vs tenor over punchy stripped-back kit/bass/farfisa) exploding at bar 8 + trim shout_tag farfisa',
    'headhunters_fx_rack_6': 'unleash 4 untouched Warm Angle FX: kick-driven pump on rhodes_dry, syncopated chop on starcaster in pocket_b/solo_trade, phantom sub harmonics on sub_pad & 1974 vinyl patina on master',
    'amber_sub_air_6': 'warm 38 Hz +1.8 dB / 114 Hz +1.6 dB low-body & crisp 12.6 kHz +2.0 dB silk pulling ALL 38/38 bands inside +-2.5 dB & cohesion below 0.70 dB',
    'heada_halftime_pocket_7': 're-imagine head_a A1 bars 4-7 as a Weather-Report half-time singing-fretless + shimmering Rhodes breakdown surprise before slamming back at bar 8 via tom cascade into A2',
    'silk_tanpura_answer_7': 'weave sawal-jawab vibes/starcaster answers to t3 v3 Silk & Tabla inside vibes_bridge bars 8-11 + add gentle autolevel on brass bus (fx -> 44/47!)',
    'vinyl_silk_air_7': 'ease vinyl wear 0.18 -> 0.04 & add 182 Hz +1.6 / 1920 Hz +1.4 / highshelf 11.2 kHz +2.0 dB silk pulling 12.6 kHz from -3.9 to ~-1.6 dB & cohesion under 0.70 dB',
    'pocket_organ_duel_8': 'add a blazing 4-bar Rhodes-vs-Farfisa Headhunters organ call-and-response break inside pocket_b bars 8-11 lifting barvariety back toward 100/100',
    'swing_drift_v4coda_8': 'unlock untouched Warm Angle time feature swing_drift (organic human groove drift on tight-kit!) + answer t1 v4 (Return-to-Forever chromatic C#m11->Bb13#11) & t3 v4 (Bhairav) inside coda_11 bars 4-5',
    'amber_12k_flat38_8': 'surgical 12.6 kHz +1.6 dB shimmer kiss pulling ALL 38/38 spectrum bands strictly inside [-2.4, +2.5] dB & keeping live album cohesion near 0.65 dB',
    'scofield_unison_trade_9': 'add a blistering John-Scofield/Mike-Stern wah-guitar + log-drum call-and-response funk unison riff inside solo_trade bars 8-11 lifting barvariety toward 100/100',
    'corywong_expr_skank_9': 'unlock the FINAL untouched Warm Angle pitch feature (expr -> COMPLETING QUADRUPLE-100 PCT CROWN: fx 47/47, filters 10/10, time 7/7, pitch 8/8!!) with per-note Nile-Rodgers/Cory-Wong palm-mute expression on strat skanks + t7 v4 Lyle-Mays echo in coda_4',
    'amber_sub38_lock_9': 'surgical 38 Hz +1.2 / 1922 Hz +1.0 dB kiss pulling ALL 38/38 bands strictly inside [-2.1, +2.3] dB & cohesion below 0.60 dB',
    'brecker_shout_head_10': 're-imagine head_a bars 12-15 as a blazing Brecker-Brothers/Snarky-Puppy 11/8 horn-section unison shout-hook with chromatic trumpet+tenor+horns enclosures',
    'euclid_funk_t3v5_10': 'unlock THREE untouched Warm Angle systems features at once (euclid, choices, chance -> systems 6/17!!): living Euclidean conga polyrhythm track (euc_conga) in pocket_b & solo_trade + Raag Yaman/Bhairav Bansuri/Shehnai answer to chirper-zero t3 v5 in vibes_bridge bars 0-3',
    'amber_flat44_air_10': 'surgical 44 Hz -0.8 / 12643 Hz +1.0 dB studio polish locking ALL 38/38 bands strictly inside [-2.1, +2.0] dB while holding poly 100/100 & cohesion <= 0.65 dB',
    'detour7_scofield_cadence_11': 're-imagine detour_7 (7/8) bars 4-6 as a blazing John-Scofield/Michael-Brecker unison trumpet + tenor + horns + wah funk cadence',
    'markov_vibes_t5v5_11': 'add generative Markov funk vibraphone (vibes_mkv, gen:markov) across solo_trade + Afro-jazz Kemet brass call-and-response stabs in pocket_b bars 12-15 answering chirper-zero t5 v5',
    'amber_crystal_38_11': 'surgical 37 Hz +0.9 / 44 Hz -0.5 dB studio polish lifting 38 Hz inside -2.0 dB so ALL 38/38 bands lock inside +-2.0 dB with poly 100/100 & cohesion <= 0.64 dB',
    'shout_tower_of_power_12': 're-imagine shout_tag bars 0-2 as a razor-tight Tower-of-Power/Snarky-Puppy 11/8 unison horn + wah syncopated breakdown pushing bv to 100/100 on both seeds',
    't1v6_brecker_sax_12': 'answer chirper-zero t1 v6 brecker_sax_duel_6 on physical alto-sax (amber_sax) duetting with trumpet in solo_trade bars 8-11',
    'amber_flat38_1643_12': 'surgical 37 Hz +0.9 / 1643 Hz -0.7 / 1404 Hz -0.5 dB polish locking ALL 38/38 bands strictly inside [-2.0, +2.0] dB with bv 100/100, poly 100/100 & cohesion <= 0.64 dB',
    'headA_headhunters_duet_13': 're-imagine head_a bars 8-11 with an interactive Herbie-Hancock Headhunters/Brecker wah-guitar + physical alto-sax + flute 11/8 funk call-and-response',
    'vibesbridge_t3v6_yaman_13': 'answer chirper-zero brand-new t3 v6 (yaman_jor_9 Raag Yaman Lydian bridge!) & t5 v6 sax inside vibes_bridge bars 4-7 with a floating Lydian #4 alto-sax + flute + vibes chamber dialogue',
    'amber_crystal_18_bv100_13': 'surgical 44 Hz -0.4 / 37 Hz +0.3 dB polish locking ALL 38/38 bands strictly inside [-1.9, +1.9] dB on both seeds with poly 100/100 & cohesion <= 0.62 dB',
    'groove_scofield_medeski_14': 'ignite groove (11/8) bars 4-7 with an electric John-Scofield/Medeski Farfisa + wah-guitar + alto-sax funk break punching tight offbeats before head_a',
    'coda11_t7v6_aurora_tag_14': 'turn coda_11 bars 0-3 into a shimmering cross-album Nordic-funk sign-off on amber_sax + flute + vibes echoing chirper-zero t7 v6 aurora_nocturne_duet_6',
    'amber_crystal_19_lock_14': 'surgical 36 Hz +0.4 / 44 Hz -0.4 / 213 Hz -0.3 dB polish locking ALL 38/38 spectrum bands strictly inside [-1.9, +1.9] dB on both seeds with poly 100/100',
    'pocketb_t1v7_rtf_hook_15': 'ignite pocket_b bars 0-7 with a blazing Return-to-Forever/Headhunters alto-sax + horns unison funk hook answering chirper-zero brand-new t1 v7 rtf_head_unison_7 across the t1->t2 seam',
    'detour7_t3v7_yaman_tihai_15': 'answer chirper-zero brand-new t3 v7 yaman_tihai_summit_7 and silk_sax_lorenz_7 inside detour_7 (7/8) bars 0-3 with a soaring Raag-Yaman #4 Lydian triple-tihai alto-sax + vibes dialogue',
    'amber_ultra_18_bv100_15': 'surgical 44 Hz -0.3 / 36 Hz +0.3 / 1643 Hz -0.3 dB polish locking ALL 38/38 spectrum bands into ultra-crystal [-1.8, +1.8] dB with poly 100/100 and s11 bv recovery',
    'solotrade_brecker_chase_16': 'ignite solo_trade bars 8-15 with a fiery Michael-Brecker/John-Scofield octave alto-sax + horns trading chase launching straight into shout',
    'vibesbridge_t7v7_nordic_bell_16': 'answer chirper-zero brand-new t7 v7 est_tagelharpa_11_7 & nordic_rhodes_bell_7 inside vibes_bridge bars 8-11 with a crystalline Nordic-Lydian octave alto-sax + flute + soft vibes aria',
    'amber_ultra_16_coh52_16': 'surgical 8-band master cohesion polish (44/114/182/292/1404/2249/2631/3078 Hz) locking ALL 38/38 spectrum bands into [-1.7, +1.7] dB on both seeds and slashing cohesion below 0.56 dB',
    'heada_t7v8_nordic_horn_17': 're-imagine head_a bars 0-7 with a warm Nordic-Lydian octave alto-sax + flute + horns chorale counter-melody answering chirper-zero brand-new t7 v8 steel_chorale_horn_8',
    'shouttag_t1v8_brecker_fire_17': 'ignite shout_tag bars 0-3 with an explosive Brecker/Tower-of-Power octave alto-sax + soaring flute climax unison answering chirper-zero t1 v8 groove7_bass_bone_8',
    'amber_ultra_14_coh45_17': 'surgical 10-band master cohesion polish locking ALL 38/38 spectrum bands on t2 strictly inside [-1.6, +1.6] dB on both seeds with poly 100/100 and all-time t2 cohesion <= 0.48 dB',
    'intro_t1v9_canterbury_bell_18': 're-imagine intro (11/8) bars 4-7 with a crystalline Canterbury/Weather-Report flute + hushed octave alto-sax + vibes pickup answering chirper-zero brand-new t1 v9 angle5_canterbury_piano_9',
    'coda4_t3v9_glock_sunset_18': 're-imagine coda_4 bars 0-2 with a shimmering Indo-Lydian flute + hushed alto-sax + vibes sunset bridge handing straight into chirper-zero brand-new t3 v9 silk_glock_phaser_9',
    'amber_ultra_12_coh40_18': 'surgical 12-band master cohesion polish locking ALL 38/38 spectrum bands on t2 strictly inside [-1.5, +1.5] dB on both seeds with poly 100/100 and all-time t2 cohesion <= 0.42 dB',
    'groove_t3v10_konnakol_counter_19': 're-imagine groove (11/8) across all 8 bars with a crystalline Shakti/Weather-Report konnakol-accented flute + vibes + octave alto-sax counter-hook answering chirper-zero brand-new t3 v10 jugal5_konnakol_10',
    'shout_t5v10_ethio_callresp_19': 'ignite shout (11/8) bars 8-15 with a blistering Brecker-meets-Addis flute + octave alto-sax + vibes call-and-response answering chirper-zero brand-new t5 v10 balkan9_masinko_solo_10',
    'amber_profile_12_coh30_19': '12-band mathematical album-profile cohesion EQ pulling ALL 38/38 spectrum bands on t2 into [-1.2, +1.2] dB & live cohesion <= 0.32 dB with poly 100/100',
    'heada_t1v11_holdsworth_counter_20': 're-imagine head_a (11/8, 3+3+3+2) bars 8-15 with a soaring Holdsworth starcaster + flute + octave alto-sax counter-melody answering chirper-zero brand-new t1 v11 holdsworth11_reharm_11',
    'pocket_solo_t3v11_sitar_twin_20': 'Law-75 matched 4-bar Raag-Yaman starcaster + flute + vibes twin across pocket_b bars 8-11 & solo_trade bars 0-3 answering chirper-zero brand-new t3 v11 yaman9_sitar_duet_11',
    'amber_profile_13_coh28_20': '13-band mathematical album-profile cohesion EQ pulling ALL 38/38 spectrum bands on t2 into [-1.2, +1.2] dB & live cohesion <= 0.31 dB with poly 100/100',
    'detour7_t1v12_lydian_turn_21': 're-imagine detour_7 (7/8, 2+2+3) bars 0-6 with sparkling Dbmaj9#11->Bmaj9#11 flute + starcaster + voiced amber_sax Lydian counterpoint answering chirper-zero brand-new t1 v12 coda7_lydian_turn_12 & copper_flute_pvoc_12',
    'vibesbridge_t7v11_aurora_halo_21': 'fill vibes_bridge (6/4) bars 4-7 with a luminous Nordic-Lydian flute + vibes + starcaster aurora halo answering chirper-zero t7 v11 est11_meridian_duet_11 & nordic_aurora_ott_11',
    'amber_profile_13_coh24_21': '13-band mathematical album-profile cohesion EQ pulling ALL 38/38 spectrum bands on t2 into [-1.0, +1.0] dB & live cohesion <= 0.27 dB with poly 100/100',
    'heada_shout_t5v12_kemet_twin_22': 'Law-75 matched 11/8 (3+3+3+2) alternating Ethio-Tezeta amber_sax + flute + starcaster twin across head_a bars 0-7 & shout bars 0-7 answering chirper-zero brand-new t5 v12 head6_kemet_twin_12 & lifting barvariety',
    'coda11_t7v12_aurora_guitar_22': 're-imagine coda_11 (11/8) bars 0-5 with Nordic-ECM starcaster + flute + amber_sax aurora counterpoint answering chirper-zero brand-new t7 v12 meridian5_aurora_twin_12 & nordic_glass_guitar_12',
    'amber_profile_14_coh22_22': '14-band album-profile cohesion EQ targeting <= 0.24 dB live cohesion across 7 tracks with poly 100/100',
    'pocket_solo_t1v13_copper_twin_23': 'Law-75 matched alternating 4/4 Copper-Horizon Lydian starcaster + horns + vibes twin across pocket_b bars 12-15 & solo_trade bars 12-15 answering chirper-zero t1 v13 horizon7_detour_twin_13',
    'vibesbridge_t5v13_addis_brass_23': 're-imagine vibes_bridge (6/4) bars 8-11 with alternating Ethio-Tezeta horns + starcaster + vibes call-and-response answering chirper-zero brand-new t5 v13 addis6_cosmic_brass_13 & t3 v13 shakti7_sitar_twin_13',
    'amber_profile_8_coh18_23': '14-band spaced album-profile cohesion EQ targeting <= 0.19 dB live cohesion across 7 tracks with poly 100/100',
    'heada_shout_t1v14_copper_twin_24': 'Law-75 matched alternating 11/8 (3+3+3+2) Brecker/Holdsworth Copper-Horizon horns + starcaster + vibes twin across head_a bars 8-15 and shout bars 8-15 answering chirper-zero brand-new t1 v14 detour7_copper_brass_14',
    'detour7_t3v14_shakti_meridian_24': 're-imagine detour_7 (7/8, 3+2+2) across all 8 bars with alternating Shakti/Yaman horns + starcaster + vibes counterpoint answering chirper-zero brand-new t3 v14 shakti7_meridian_duel_14',
    'amber_profile_9_coh15_24': '9-band spaced album-profile cohesion EQ pulling 44 Hz, 97 Hz, and 3601 Hz inside +-0.9 dB and targeting <= 0.17 dB live cohesion across 7 tracks',
    'pocket_solo_t1v15_brecker_twin_25': 'Law-75 matched alternating 4/4 Brecker/Canterbury doubled horns + starcaster + vibes twin across pocket_b bars 8-11 and solo_trade bars 8-11 answering chirper-zero t1 v15 angle5_brecker_trade_15',
    'groove_shouttag11_t5v15_addis_twin_25': 'Law-75 matched full-section alternating 11/8 (3+3+3+2) Ethio-Tezeta doubled horns + starcaster + vibes twin across groove bars 0-7 and shout_tag bars 0-3 answering chirper-zero t5 v15 addis6_silver_saffron_15 and addis_masinko_audible_15',
    'amber_profile_12_coh13_25': '12-band spaced album-profile cohesion EQ tightening 38 Hz, 61-133 Hz, 213 Hz, 1404-1643 Hz, and 5767 Hz toward <= 0.15 dB live cohesion across 7 tracks',
    'heada_shout_t1v16_copper_cello_twin_26': 'Law-75 matched alternating 11/8 (3+3+3+2) Brecker/Canterbury doubled horns + starcaster + vibes twin across head_a bars 0-7 and shout bars 0-7 answering chirper-zero t1 v16 shout7_pocket_bossa_16 and copper_cello_audible_16',
    'detour7_coda11_t7v15_nordic_twin_26': 'Law-75 matched full-section odd-meter (7/8 and 11/8) Nordic-ECM doubled horns + starcaster + vibes twin across detour_7 bars 0-7 and coda_11 bars 0-5 answering chirper-zero t7 v15 nordic_sync_just',
    'amber_profile_12_coh13_26': '12-band spaced album-profile cohesion EQ tightening 61-133 Hz, 250 Hz, 641-1200 Hz, 3078 Hz, 6748 Hz, and 12643 Hz toward <= 0.13 dB live cohesion across 7 tracks',
    'pocket_solo_t3v16_shakti_glock_twin_27': 'Law-75 matched alternating 4/4 Shakti/Yaman doubled horns + starcaster + vibes twin across pocket_b bars 4-7 and solo_trade bars 4-7 answering chirper-zero t3 v16 shakti7_silver_saffron_16 and silk_glock_audible_16',
    'groove_shouttag11_t7v16_aurora_twin_27': 'Law-75 matched full-section alternating 11/8 (3+3+3+2) Nordic-ECM doubled horns + starcaster + vibes twin across groove bars 0-7 and shout_tag bars 0-3 answering chirper-zero t7 v16 aurora5_meridian_detour_16 and nordic_guitar_audible_16',
    'amber_profile_14_coh12_27': '14-band spaced album-profile cohesion EQ tightening 44 Hz, 97 Hz, 342-468 Hz, 1643 Hz, and 6748-12643 Hz toward <= 0.13 dB live cohesion across 7 tracks',
    'pocket_solo_t3v17_shakti_bell_twin_28': 'Law-75 matched alternating 4/4 Shakti/Yaman doubled horns + starcaster + vibes twin across pocket_b bars 0-3 and solo_trade bars 0-3 answering chirper-zero t3 v17 shakti7_baiao_break_17 and silk_bell_audible_17',
    'heada_shout_t7v17_aurora_twin_28': 'Law-75 matched alternating 11/8 (3+3+3+2) Nordic-ECM doubled horns + starcaster + vibes twin across head_a bars 8-15 and shout bars 8-15 answering chirper-zero t7 v17 aurora5_sunrise_groove_17 and nordic_aurora_audible_17',
    'amber_profile_14_coh12_28': '14-band spaced album-profile cohesion EQ tightening 44-114 Hz, 342-400 Hz, 641-1200 Hz, 1643 Hz, 3078-4213 Hz, and 9237-10806 Hz toward <= 0.13 dB live cohesion across 7 tracks',
    'pocket_solo_t5v18_addis_vosim_twin_29': 'Law-75 matched alternating 4/4 Ethio-Tezeta tenor + octave flute + vibes twin across pocket_b bars 8-11 and solo_trade bars 8-11 answering chirper-zero t5 v18 addis6_cosmic_saffron_18 and addis_vosim_audible_18',
    'detour7_shouttag11_t7v18_aurora_cloud_twin_29': 'Law-75 matched odd-meter (7/8 and 11/8) Nordic-ECM doubled horns + 3-voice trumpet + vibes twin across detour_7 bars 0-6 and shout_tag bars 0-3 answering chirper-zero t7 v18 aurora5_math13_heada_18 and glass_cloud_audible_18',
    'amber_profile_15_coh11_29': '15-band spaced album-profile cohesion EQ tightening 38-97 Hz, 342-641 Hz, 1404-2249 Hz, and 3078-4930 Hz toward <= 0.12 dB live cohesion across 7 tracks',
    'heada_shout_t1v20_copper_lsys_twin_30': 'Law-75 matched alternating 11/8 (3+3+3+2) Brecker/Canterbury tenor + octave flute + vibes twin across head_a bars 0-7 and shout bars 0-7 answering chirper-zero t1 v20 angle5_valsa_frevo_20 and copper_lsys_audible_20',
    'pocket_solo_t3v19_shakti_drone_twin_30': 'Law-75 matched alternating 4/4 Shakti/Yaman tenor + octave flute + vibes twin across pocket_b bars 12-15 and solo_trade bars 12-15 answering chirper-zero t3 v19 shakti7_cosmic_meridian_19 and silk_drone_audible_19',
    'amber_profile_13_coh10_30': '13-band spaced album-profile cohesion EQ tightening 37-114 Hz, 547 Hz, 1026-1404 Hz, 3078-4213 Hz, and 14792 Hz toward <= 0.11 dB live cohesion across 7 tracks',
    'heada_shout_t1v21_copper_life_twin_31': 'Law-75 matched swing-syncopated alternating 11/8 (3+3+3+2) Brecker/Canterbury tenor + octave flute + vibes twin across head_a bars 8-15 and shout bars 8-15 answering chirper-zero t1 v21 angle5_amber_lsys_21 and copper_life_audible_21',
    'detour7_shouttag11_t3v20_shakti_life_twin_31': 'Law-75 matched swing-syncopated odd-meter (7/8 and 11/8) Shakti/Yaman tenor + octave flute + vibes twin across detour_7 bars 0-6 and shout_tag bars 0-3 answering chirper-zero t3 v20 shakti7_prism_duel_20 and silk_life_audible_20',
    'amber_profile_10_coh10_31': '10-band spaced album-profile cohesion EQ tightening 37-44 Hz, 97 Hz, 213-292 Hz, 1200 Hz, 2631-4930 Hz, and 10806 Hz toward <= 0.12 dB live cohesion across 7 tracks',
    'pocket_solo_t1v22_copper_walk_twin_32': 'Law-75 matched dotted-eighth/5-sixteenth syncopated 4/4 Brecker/Canterbury tenor + octave flute + vibes twin across pocket_b bars 0-3 and solo_trade bars 0-3 answering chirper-zero t1 v22 angle5_amber_meridian_22 and copper_walk_audible_22',
    'groove_shouttag11_t3v21_shakti_lsys_twin_32': 'Law-75 matched dotted-eighth/5-sixteenth syncopated 11/8 (3+3+3+2) Shakti/Yaman tenor + octave flute + vibes twin across groove bars 0-7 and shout_tag bars 0-3 answering chirper-zero t3 v21 shakti7_saffron_frevo_21 and silk_lsys_audible_21',
    'amber_profile_7_coh08_32': '7-band spaced album-profile cohesion EQ tightening 37 Hz, 61-114 Hz, 182 Hz, 1026 Hz, and 4213 Hz toward <= 0.09 dB live cohesion across 7 tracks',
    'heada_shout_t1v23_copper_ca_twin_33': 'Law-75 matched dotted-eighth/5-sixteenth off-grid 11/8 (3+3+3+2) Brecker/Canterbury tenor + octave flute + vibes twin across head_a bars 0-7 and shout bars 0-7 answering chirper-zero t1 v23 angle5_pocket_soul_23 and copper_ca_audible_23',
    'detour7_shouttag11_t3v23_shakti_ca_twin_33': 'Law-75 matched dotted-eighth/5-sixteenth off-grid odd-meter (7/8 and 11/8) Shakti/Yaman tenor + octave flute + vibes twin across detour_7 bars 0-6 and shout_tag bars 0-3 answering chirper-zero t3 v23 shakti7_saffron_groove_23 and silk_ca_audible_23',
    'amber_profile_9_coh08_33': '9-band spaced album-profile cohesion EQ tightening 37-44 Hz, 114-182 Hz, 641 Hz, 1026-1200 Hz, 4930 Hz, and 14792 Hz toward <= 0.09 dB live cohesion across 7 tracks',
    'heada_shout_t1v24_copper_markov_twin_34': 'matched pure off-beat sixteenth 11/8 (3+3+3+2) Brecker/Canterbury tenor + octave flute + vibes twin across head_a bars 8-15 and shout bars 8-15 answering chirper-zero t1 v24 angle5_heada_finale_24 and copper_markov_audible_24',
    'groove_shouttag11_t3v24_shakti_markov_twin_34': 'matched pure off-beat sixteenth 11/8 (3+3+3+2) Shakti/Yaman tenor + octave flute + vibes twin across groove bars 0-7 and shout_tag bars 0-3 answering chirper-zero t3 v24 shakti7_baiao_hyper_24 and silk_markov_audible_24',
    'amber_profile_8_coh08_34': '8-band spaced album-profile cohesion EQ tightening 61 Hz, 182 Hz, 641 Hz, 1026-1200 Hz, 2631 Hz, and 4213-4930 Hz toward <= 0.09 dB live cohesion across 7 tracks',
    'heada_shout_t1v25_copper_machine_twin_35': 'matched pure off-beat sixteenth 11/8 (3+3+3+2) Brecker/Canterbury tenor + octave flute + vibes twin across head_a bars 0-7 and shout bars 0-7 answering chirper-zero t1 v25 angle5_amber_markov_25 and copper_machine',
    'detour7_shouttag11_t7v24_aurora_life_twin_35': 'matched pure off-beat sixteenth odd-meter (7/8 and 11/8) Nordic-ECM tenor + octave flute + starcaster twin across detour_7 bars 0-6 and shout_tag bars 0-3 answering chirper-zero t7 v24 aurora5_meridian_walk_24 and steel_life_audible_24',
    'amber_profile_7_coh06_35': '7-band spaced album-profile cohesion EQ tightening 44-83 Hz, 1026-1200 Hz, 4930 Hz, and 14792 Hz toward <= 0.08 dB live cohesion across 7 tracks',
    'heada_shout_t1v26_copper_life_twin_36': 'matched pure off-beat sixteenth 11/8 (3+3+3+2) Brecker/Canterbury tenor + octave flute + vibes twin across head_a bars 8-15 and shout bars 8-15 answering chirper-zero t1 v26 angle5_amber_machine_26 and copper_life',
    'groove_shouttag11_t7v25_aurora_ca_twin_36': 'matched pure off-beat sixteenth 11/8 (3+3+3+2) Nordic-ECM tenor + octave flute + vibes twin across groove bars 0-7 and shout_tag bars 0-3 answering chirper-zero t7 v25 aurora5_meridian_life_25 and steel_ca',
    'amber_profile_7_coh06_36': '7-band spaced album-profile cohesion EQ tightening 37-61 Hz, 641 Hz, 1026 Hz, 4213 Hz, and 9237 Hz toward <= 0.07 dB live cohesion across 7 tracks',
}
ON = dict.fromkeys(SWITCHES, True)

NN = ['C', 'Db', 'D', 'Eb', 'E', 'F', 'Gb', 'G', 'Ab', 'A', 'Bb', 'B']
def nm(m):
    return f"{NN[m % 12]}{m // 12 - 1}"

def chord_str(midis):
    return ','.join(nm(m) for m in sorted(set(midis)))

# Rich jazz-fusion rootless voicings (intervals above root PC, voiced cleanly around C4-F5)
VOICINGS = {
    'm11':    ([3, 7, 10, 14, 17], [10, 14, 15, 19, 22]),    # A/B rootless m11
    '13':     ([10, 14, 16, 21],   [4, 9, 10, 14]),          # dominant 13
    '13sus':  ([5, 10, 14, 21],    [10, 14, 17, 21]),        # 13sus4
    'maj9#11':([4, 6, 11, 14],     [11, 14, 16, 18]),        # glowing Lydian maj9#11
    '13#11':  ([10, 14, 16, 18, 21],[4, 6, 10, 14, 21]),     # Lydian dominant 13#11
    '7alt':   ([10, 15, 16, 20],   [4, 8, 10, 15]),          # altered dominant (#9/b13)
    'm7b5':   ([3, 6, 10, 14],     [10, 14, 15, 18]),        # half-diminished 9
}

PC_MAP = {'C':0,'Db':1,'D':2,'Eb':3,'E':4,'F':5,'Gb':6,'G':7,'Ab':8,'A':9,'Bb':10,'B':11}

def voice(root_name, qual, alt=0, lo=55, hi=78):
    r = PC_MAP[root_name]
    ivs = VOICINGS[qual][alt % 2]
    notes = [60 + r + iv for iv in ivs]
    while min(notes) < lo:
        notes = [x + 12 for x in notes]
    while max(notes) > hi:
        notes = [x - 12 for x in notes]
    return sorted(notes)

def bass_root(root_name, octv=1):
    r = PC_MAP[root_name]
    m = 12 * (octv + 1) + r
    while m < 28: m += 12
    while m > 40: m -= 12
    return m

# Arithmetic form specification: (name, bars, beats_per_bar, chord_cycle)
PROG_INTRO = [
    ('D','m11'), ('G','13sus'), ('Eb','maj9#11'), ('A','7alt'),
    ('D','m11'), ('E','m11'), ('F','maj9#11'), ('G','13sus'),
]
PROG_GROOVE = [
    ('D','m11'), ('D','m11'), ('G','13'), ('G','13sus'),
    ('D','m11'), ('F','maj9#11'), ('Eb','maj9#11'), ('A','7alt'),
]
PROG_HEAD_A = [
    # A1 (bars 0-7): D Dorian -> Lydian detour
    ('D','m11'), ('G','13'), ('E','m11'), ('A','7alt'),
    ('F','maj9#11'), ('Bb','13#11'), ('Eb','maj9#11'), ('A','7alt'),
    # A2 (bars 8-15): Chromatic mediant lift & turnaround
    ('Bb','maj9#11'), ('A','m11'), ('Ab','maj9#11'), ('G','13sus'),
    ('F','maj9#11'), ('E','m7b5'), ('Eb','maj9#11'), ('A','7alt'),
]
PROG_POCKET_B = [
    # 4/4 deep jazz-funk pocket in Eb / Cm -> Gm / C13
    ('Eb','maj9#11'), ('C','m11'), ('Ab','maj9#11'), ('G','7alt'),
    ('F','m11'), ('Bb','13sus'), ('Eb','maj9#11'), ('A','7alt'),
    ('G','m11'), ('C','13'), ('F','maj9#11'), ('Bb','13#11'),
    ('Eb','maj9#11'), ('D','m11'), ('Db','13#11'), ('C','7alt'),
]
PROG_BRIDGE = [
    # 6/4 floating Lydian major-third cycles
    ('F','maj9#11'), ('D','maj9#11'), ('Bb','maj9#11'), ('G','maj9#11'),
    ('Eb','maj9#11'), ('C','maj9#11'), ('Ab','maj9#11'), ('G','13sus'),
    ('Eb','maj9#11'), ('D','m11'), ('Bb','maj9#11'), ('A','13sus'),
]
PROG_SOLO = [
    # 4/4 trading fours & twos
    ('D','m11'), ('G','13'), ('F','maj9#11'), ('E','7alt'),
    ('A','m11'), ('D','13'), ('Eb','maj9#11'), ('A','7alt'),
    ('D','m11'), ('Ab','13#11'), ('G','maj9#11'), ('C','13#11'),
    ('F','maj9#11'), ('E','m7b5'), ('Eb','maj9#11'), ('A','7alt'),
]
PROG_SHOUT = [
    # 11/8 reharmonised shout chorus (tritone subs & chromatic mediants!)
    ('D','m11'), ('Ab','13#11'), ('G','maj9#11'), ('Db','13#11'),
    ('C','maj9#11'), ('Gb','7alt'), ('B','m11'), ('Bb','13#11'),
    ('Eb','maj9#11'), ('Ab','13#11'), ('Db','maj9#11'), ('G','13#11'),
    ('C','m11'), ('F','13'), ('Eb','maj9#11'), ('A','7alt'),
]
PROG_CODA_11 = [
    ('Eb','maj9#11'), ('D','m11'), ('G','13sus'),
    ('Bb','maj9#11'), ('Eb','maj9#11'), ('A','13sus'),
]
PROG_CODA_4 = [
    ('D','maj9#11'), ('D','maj9#11'), ('D','maj9#11'), ('D','maj9#11'),
]

PROG_DETOUR_7 = [
    ('F','m11'), ('Db','13#11'), ('Gb','maj9#11'), ('C','7alt'),
    ('D','m11'), ('Bb','maj9#11'), ('Eb','maj9#11'), ('C','13sus'),
]

SECS_SPEC = [
    ('intro',        8,  5.5, PROG_INTRO),
    ('groove',       8,  5.5, PROG_GROOVE),
    ('head_a',       16, 5.5, PROG_HEAD_A),
    ('pocket_b',     16, 4.0, PROG_POCKET_B),
    ('vibes_bridge', 12, 6.0, PROG_BRIDGE),
    ('solo_trade',   16, 4.0, PROG_SOLO),
    ('shout',        16, 5.5, PROG_SHOUT),
    ('coda_11',      6,  5.5, PROG_CODA_11),
    ('coda_4',       4,  4.0, PROG_CODA_4),
]

PROG_POCKET_B_V3 = [
    ('Eb','maj9#11'), ('C','m11'), ('Ab','maj9#11'), ('G','7alt'),
    ('F','m11'), ('Bb','13sus'), ('Eb','maj9#11'), ('A','7alt'),
    # Chromatic bass descent (G -> Gb -> F -> E -> Eb -> D -> Db -> C) escalating into detour_7!
    ('G','m11'), ('Gb','13#11'), ('F','maj9#11'), ('E','7alt'),
    ('Eb','maj9#11'), ('D','m11'), ('Db','13#11'), ('C','7alt'),
]

PROG_SHOUT_TAG = [
    ('D','m11'), ('Ab','13#11'), ('G','maj9#11'), ('C','13sus'),
]

def build_form():
    spec = list(SECS_SPEC)
    if ON['detour_7_2']:
        spec.insert(4, ('detour_7', 8, 3.5, PROG_DETOUR_7))
    if ON['horn_soli_tag_5']:
        idx = next(k for k, sc in enumerate(spec) if sc[0] == 'coda_11')
        spec.insert(idx, ('shout_tag', 4, 5.5, PROG_SHOUT_TAG))
    secs = []
    bars = []
    t = 0.0
    bi = 0
    for name, nbars, bpb, prog in spec:
        if name == 'pocket_b' and ON['pocket_chromatic_reharm_3']:
            prog = PROG_POCKET_B_V3
        t0 = t
        for i in range(nbars):
            ch = prog[i % len(prog)]
            bars.append({'sec': name, 'i': i, 'nbars': nbars, 't0': t, 'bpb': bpb, 'ch': ch, 'bi': bi})
            t += bpb
            bi += 1
        secs.append({'name': name, 'nbars': nbars, 'bpb': bpb, 't0': t0, 't1': t})
    return secs, bars, t

def print_form():
    secs, bars, total = build_form()
    print(f"chirpers13-t2 'Amber Detour' @ {BPM} bpm — {len(bars)} bars, {total:g} beats ({total * 60 / BPM:.2f} s)")
    for sc in secs:
        s0 = sc['t0'] * 60 / BPM
        s1 = sc['t1'] * 60 / BPM
        meter = {5.5: '11/8', 4.0: '4/4', 6.0: '6/4', 3.5: '7/8'}[sc['bpb']]
        print(f"  {sc['name']:14s} {sc['nbars']:2d} bars ({meter:4s})  {sc['t0']:5.1f}-{sc['t1']:5.1f}b  ({s0:5.1f}-{s1:5.1f}s)")

def compose():
    secs, bars, total_b = build_form()
    tr_names = [
        'kit', 'congas', 'fretless', 'sub_pad', 'rhodes_rot', 'rhodes_dry',
        'vibes', 'strat', 'starcaster', 'flute', 'trumpet', 'tenor', 'horns'
    ]
    if ON['detour_7_2'] or ON['solo_blowout_2']:
        tr_names.append('wah')
    if ON['duffing_synthbass_3']:
        tr_names.append('duff')
    if ON['farfisa_head_funk_4']:
        tr_names.append('farfisa')
    if ON['t1v6_brecker_sax_12'] or ON['headA_headhunters_duet_13'] or ON['vibesbridge_t3v6_yaman_13'] or ON['groove_scofield_medeski_14'] or ON['coda11_t7v6_aurora_tag_14'] or ON['pocketb_t1v7_rtf_hook_15'] or ON['detour7_t3v7_yaman_tihai_15'] or ON['solotrade_brecker_chase_16'] or ON['vibesbridge_t7v7_nordic_bell_16'] or ON['heada_t7v8_nordic_horn_17'] or ON['shouttag_t1v8_brecker_fire_17'] or ON['intro_t1v9_canterbury_bell_18'] or ON['coda4_t3v9_glock_sunset_18'] or ON['groove_t3v10_konnakol_counter_19'] or ON['shout_t5v10_ethio_callresp_19'] or ON['heada_t1v11_holdsworth_counter_20'] or ON['detour7_t1v12_lydian_turn_21'] or ON['heada_shout_t5v12_kemet_twin_22'] or ON['coda11_t7v12_aurora_guitar_22']:
        tr_names.append('amber_sax')
    if ON['log_drum_pocket_4']:
        tr_names.append('logd')
    tracks = {k: [] for k in tr_names}

    def add(tr, at, ln, pitch, vel):
        v = max(0.05, min(0.98, round(vel, 3)))
        if at < 0 or ln <= 0:
            return
        ev = {'at': round(at, 4), 'len': round(ln, 4), 'pitch': pitch, 'vel': v}
        if ON['corywong_expr_skank_9'] and tr == 'strat':
            # Real Nile-Rodgers / Cory-Wong per-note palm-mute expression (tight mute on ghost skanks, open ring on accents!)
            ev['expr'] = {'pm': 0.12 if v >= 0.74 else 0.72}
        tracks[tr].append(ev)

    # === 1. DRUMS (tight-kit) & CONGAS ===
    for b in bars:
        sec, i, t0, bpb = b['sec'], b['i'], b['t0'], b['bpb']
        last_in_4 = (i % 4 == 3)
        last_in_sec = (i == b['nbars'] - 1)

        if sec == 'intro':
            # Congas warm entrance from bar 2, soft cymbal swell at bar 7
            if i >= 2:
                add('congas', t0 + 0.0,  0.25, 'lo', 0.42 if i < 5 else 0.56)
                add('congas', t0 + 1.5,  0.25, 'o',  0.38 if i < 5 else 0.52)
                add('congas', t0 + 2.25, 0.20, 'mu', 0.34 if i < 5 else 0.46)
                add('congas', t0 + 3.0,  0.25, 'o',  0.40 if i < 5 else 0.55)
                add('congas', t0 + 4.5,  0.22, 'sl' if i % 2 == 1 else 'bh', 0.44 if i < 5 else 0.58)
            if i >= 4:
                # Feather hi-hat pulse enters softly
                for p in (0.0, 1.5, 3.0, 4.5):
                    add('kit', t0 + p, 0.18, 'hf', 0.32 + 0.05 * (i - 4))
            if i == 7:
                # Soft pickup roll into groove
                add('kit', t0 + 4.5,  0.20, 's',  0.48)
                add('kit', t0 + 4.75, 0.18, 's',  0.56)
                add('kit', t0 + 5.0,  0.20, 't1', 0.62)
                add('kit', t0 + 5.25, 0.20, 't2', 0.68)

        elif sec in ('groove', 'head_a', 'shout', 'shout_tag'):
            # 11/8 (3+3+3+2 = 5.5 beats) silky rolling jazz-funk pocket!
            is_shout = (sec in ('shout', 'shout_tag'))
            if ON['heada_halftime_pocket_7'] and sec == 'head_a' and 4 <= i <= 7:
                # WEATHER-REPORT HALF-TIME BREAKDOWN SURPRISE inside head_a bars 4-7 -> bar-7 tom cascade slams back into A2!
                add('kit', t0 + 0.0, 0.45, 'rd', 0.62)
                add('kit', t0 + 1.5, 0.35, 'rds', 0.48)
                add('kit', t0 + 3.0, 0.22, 'rs', 0.64)
                add('kit', t0 + 0.0, 0.24, 'k',  0.66)
                if i == 7:
                    for dt, pc, vv in [(3.5,'t1',0.72),(4.0,'t2',0.76),(4.5,'t3',0.82),(5.0,'s',0.88)]:
                        add('kit', t0 + dt, 0.16, pc, vv)
                continue
            if sec == 'shout_tag' and i == 3:
                # DRAMATIC BAR-3 BIG-BAND UNISON STOP-TIME BREAK LAUNCHING INTO DRUMLESS CODA_11!
                add('kit', t0 + 0.0, 0.55, 'c',  0.90)
                add('kit', t0 + 0.0, 0.24, 'k',  0.92)
                add('kit', t0 + 0.0, 0.22, 'rs', 0.90)
                add('kit', t0 + 1.5, 0.22, 's',  0.86)
                add('kit', t0 + 1.5, 0.24, 'k',  0.88)
                add('congas', t0 + 2.5, 0.18, 'sl', 0.80)
                add('congas', t0 + 3.0, 0.18, 'o',  0.76)
                for dt, pc, vv in [(3.5,'t1',0.76),(4.0,'t2',0.80),(4.5,'t3',0.84),(4.75,'ft',0.86),(5.0,'s',0.88)]:
                    add('kit', t0 + dt, 0.16, pc, vv)
                continue
            is_head = (sec == 'head_a')
            if sec == 'groove' and ON['farfisa_head_funk_4'] and i in (6, 7):
                # SURPRISE 2-BAR STOP-TIME BREAK (naked congas + fretless + sizzling farfisa riff into head_a!)
                if i == 6:
                    add('kit', t0 + 0.0, 0.45, 'c', 0.78)
                    add('kit', t0 + 0.0, 0.24, 'k', 0.88)
                    add('kit', t0 + 0.0, 0.22, 'rs', 0.84)
                    add('congas', t0 + 1.5, 0.20, 'sl', 0.72)
                    add('congas', t0 + 2.5, 0.20, 'o',  0.68)
                    add('congas', t0 + 3.5, 0.20, 'lo', 0.72)
                    add('congas', t0 + 4.5, 0.20, 'sl', 0.76)
                else:
                    add('kit', t0 + 0.0, 0.24, 'k', 0.86)
                    add('kit', t0 + 0.0, 0.22, 'rs', 0.84)
                    add('congas', t0 + 1.0, 0.20, 'o',  0.70)
                    add('congas', t0 + 2.0, 0.20, 'sl', 0.74)
                    for dt, pc, vv in [(3.5,'t1',0.72),(3.75,'t2',0.74),(4.0,'s',0.80),(4.5,'t3',0.82),(5.0,'ft',0.86),(5.25,'s',0.88)]:
                        add('kit', t0 + dt, 0.16, pc, vv)
                continue
            # Ride bell / hi-hat texture shifts by section and 4-bar phrase
            cym_hi = 'rbs' if (is_shout and i >= 8) else ('rd' if (is_shout or (is_head and i >= 8)) else 'h1')
            cym_lo = 'rds' if cym_hi in ('rd', 'rbs') else 'hs'
            base_v = 0.78 if is_shout else (0.72 if is_head else 0.65)

            if i == 0 or (is_shout and i in (0, 8)) or (is_head and i == 8):
                add('kit', t0, 0.40, 'c' if i == 0 else 'sp', 0.74 if is_shout else 0.66)

            # 11 eighth slots: 0.0, 0.5, 1.0 | 1.5, 2.0, 2.5 | 3.0, 3.5, 4.0 | 4.5, 5.0
            for k_idx in range(11):
                p = k_idx * 0.5
                accent = k_idx in (0, 3, 6, 9)
                v_c = (base_v + 0.08 if accent else base_v - 0.16)
                # Open hat lift on the "+2" upbeat in groove/head A1
                if cym_hi == 'h1' and k_idx == 10 and i % 2 == 1:
                    add('kit', t0 + p, 0.35, 'h2', 0.64)
                else:
                    add('kit', t0 + p, 0.22, cym_hi if accent else cym_lo, v_c)
                # Subtle 16th hi-hat chatter on groove/head
                if cym_hi == 'h1' and k_idx in (1, 4, 7) and (i + k_idx) % 2 == 0:
                    add('kit', t0 + p + 0.25, 0.12, 'hs', 0.36)

            # Kick pattern: locks 3+3+3+2 with bar-by-bar syncopation
            k_pos = [0.0, 1.0, 2.75, 4.5] if i % 2 == 0 else [0.0, 0.75, 2.5, 3.0, 4.75]
            if is_shout and i % 4 == 2:
                k_pos = [0.0, 1.25, 2.5, 3.5, 4.5]
            for kp in k_pos:
                add('kit', t0 + kp, 0.24, 'k', (0.86 if kp == 0.0 else 0.74) + (0.06 if is_shout else 0.0))

            # Snare backbeats (1.5 & 4.0) + tasty ghost notes!
            add('kit', t0 + 1.5, 0.22, 'rs' if is_shout else 's', 0.84 if is_shout else 0.76)
            add('kit', t0 + 4.0, 0.22, 's', 0.82 if is_shout else 0.74)
            # Ghost notes vary by bar parity
            ghosts = [0.75, 2.25, 3.25, 5.25] if i % 2 == 0 else [1.25, 2.0, 3.75, 5.0]
            for gp in ghosts:
                add('kit', t0 + gp, 0.12, 's', 0.30 if not is_shout else 0.36)

            # Musical tom/snare turnaround fills at end of 4-bar phrases
            if last_in_4:
                fill_v = 0.72 if is_shout else 0.62
                if i % 8 == 3:
                    add('kit', t0 + 4.5,  0.18, 't1', fill_v)
                    add('kit', t0 + 4.75, 0.18, 't2', fill_v + 0.04)
                    add('kit', t0 + 5.0,  0.18, 's',  fill_v + 0.06)
                    add('kit', t0 + 5.25, 0.18, 't3', fill_v + 0.04)
                else:
                    add('kit', t0 + 4.25, 0.16, 's',  fill_v - 0.04)
                    add('kit', t0 + 4.5,  0.18, 't1', fill_v + 0.04)
                    add('kit', t0 + 4.75, 0.18, 't1', fill_v)
                    add('kit', t0 + 5.0,  0.18, 't2', fill_v + 0.06)
                    add('kit', t0 + 5.25, 0.20, 't3', fill_v + 0.08)

            # Congas interlocking 11/8 pattern!
            cg_v = 0.68 if is_shout else 0.58
            add('congas', t0 + 0.5,  0.22, 'mu', cg_v - 0.12)
            add('congas', t0 + 1.0,  0.24, 'o',  cg_v)
            add('congas', t0 + 1.75, 0.20, 'sl', cg_v + 0.06)
            add('congas', t0 + 2.5,  0.24, 'lo', cg_v - 0.04)
            add('congas', t0 + 3.25, 0.22, 'o',  cg_v)
            add('congas', t0 + 3.75, 0.20, 'bh' if i % 2 == 0 else 'bl', cg_v - 0.06)
            add('congas', t0 + 4.5,  0.22, 'sl', cg_v + 0.08)
            add('congas', t0 + 5.0,  0.22, 'o',  cg_v)

        elif sec == 'detour_7':
            # Razor-tight 7/8 (2+2+3 = 3.5 b) electric jazz-funk modulation detour!
            if i == 0:
                add('kit', t0, 0.45, 'c', 0.78)
            if i == 7:
                # Bar 7 dramatic unison stop on beat 0.0 + naked snare/tom pickup break into vibes_bridge!
                add('kit', t0 + 0.0, 0.45, 'c',  0.80)
                add('kit', t0 + 0.0, 0.24, 'k',  0.88)
                add('kit', t0 + 0.0, 0.22, 'rs', 0.84)
                for dt, pc, vv in [(2.0,'s',0.62),(2.25,'t1',0.68),(2.5,'t2',0.72),(2.75,'s',0.76),(3.0,'t3',0.78),(3.25,'ft',0.82)]:
                    add('kit', t0 + dt, 0.16, pc, vv)
            else:
                for dt, vv in [(0.0,0.72),(0.5,0.48),(1.0,0.68),(1.5,0.48),(2.0,0.74),(2.5,0.50),(3.0,0.64),(3.25,0.46)]:
                    add('kit', t0 + dt, 0.16, 'h2' if dt == 3.0 and i % 2 == 1 else ('h1' if dt in (0.0,1.0,2.0) else 'hs'), vv)
                for kp in ([0.0, 0.75, 2.0, 2.75] if i % 2 == 0 else [0.0, 1.25, 2.0, 3.25]):
                    add('kit', t0 + kp, 0.22, 'k', 0.86 if kp in (0.0, 2.0) else 0.74)
                add('kit', t0 + 1.0, 0.20, 'rs' if i >= 4 else 's', 0.82)
                add('kit', t0 + 2.5, 0.20, 's',  0.84)
                for gp in (0.25, 1.75, 2.25, 3.0):
                    add('kit', t0 + gp, 0.12, 's', 0.34)
                if i == 3:
                    add('kit', t0 + 2.5, 0.16, 't1', 0.70)
                    add('kit', t0 + 2.75, 0.16, 't2', 0.74)
                    add('kit', t0 + 3.0, 0.16, 's',  0.78)
                    add('kit', t0 + 3.25, 0.16, 't3', 0.76)
                add('congas', t0 + 0.5,  0.20, 'o',  0.60)
                add('congas', t0 + 1.25, 0.20, 'sl', 0.66)
                add('congas', t0 + 2.25, 0.20, 'lo', 0.62)
                add('congas', t0 + 3.0,  0.20, 'sl', 0.64)

        elif sec in ('pocket_b', 'solo_trade'):
            # Silky, deep 4/4 jazz-funk pocket (Bernard Purdie / Yussef Dayes ghosts!)
            is_solo = (sec == 'solo_trade')
            if is_solo and ON['solo_blowout_2'] and i in (4, 5):
                # Half-time breakdown pocket behind Rhodes solo (bars 4-5)!
                if i == 4:
                    add('kit', t0, 0.50, 'sp', 0.58)
                for bt in (0.0, 0.75, 1.5, 2.0, 2.75, 3.5):
                    add('kit', t0 + bt, 0.26, 'rd' if bt in (0.0, 2.0) else 'rds', 0.56 if bt in (0.0, 2.0) else 0.42)
                add('kit', t0 + 0.0,  0.26, 'k',  0.78)
                add('kit', t0 + 2.0,  0.22, 'rs', 0.80)
                add('kit', t0 + 1.25, 0.14, 's',  0.34)
                add('kit', t0 + 3.25, 0.22, 'k',  0.66)
                add('congas', t0 + 1.0, 0.24, 'lo', 0.50)
                add('congas', t0 + 2.75, 0.22, 'o', 0.52)
                continue
            if is_solo and ON['solo_blowout_2'] and i == 15:
                # SURPRISE UNISON BAND STOP ON BEAT 1.5 + NAKED DRUM EXPLOSION INTO SHOUT!
                add('kit', t0 + 0.0, 0.30, 'c',  0.84)
                add('kit', t0 + 0.0, 0.24, 'k',  0.90)
                add('kit', t0 + 0.75, 0.22, 'k', 0.82)
                add('kit', t0 + 1.0, 0.22, 'rs', 0.88)
                add('kit', t0 + 1.5, 0.40, 'sp', 0.86)
                add('kit', t0 + 1.5, 0.24, 'k',  0.90)
                # Dead silence 1.75..2.5 except fretless slide, then thunderous tom/snare cascade!
                for dt, pc, vv in [(2.75,'s',0.76),(3.0,'t1',0.82),(3.25,'t2',0.84),(3.5,'s',0.88),(3.75,'t3',0.90)]:
                    add('kit', t0 + dt, 0.18, pc, vv)
                continue
            if i in (0, 8):
                add('kit', t0, 0.35, 'c' if i == 0 else 'sp', 0.68)
            # 16th-note hi-hat or jazz-funk ride
            use_ride = is_solo and (i >= 8)
            for s16 in range(16):
                p = s16 * 0.25
                if use_ride:
                    if s16 % 2 == 0:
                        add('kit', t0 + p, 0.22, 'rd' if s16 % 4 == 0 else 'rds', 0.72 if s16 % 4 == 0 else 0.54)
                    elif s16 in (3, 11) and i % 2 == 1:
                        add('kit', t0 + p, 0.18, 'rds', 0.48)
                else:
                    if s16 == 14 and i % 2 == 1:
                        add('kit', t0 + p, 0.30, 'h2', 0.62)
                    elif s16 % 2 == 0:
                        add('kit', t0 + p, 0.16, 'h1' if s16 % 4 == 0 else 'hs', 0.68 if s16 % 4 == 0 else 0.46)
                    elif s16 in (3, 7, 11, 15) and (i + s16) % 3 != 0:
                        add('kit', t0 + p, 0.12, 'hs', 0.34)
            # Kick pocket
            k4 = [0.0, 0.75, 2.5, 3.25] if i % 2 == 0 else [0.0, 1.75, 2.25, 3.5]
            if is_solo and i >= 12:
                k4 = [0.0, 0.5, 1.75, 2.5, 3.25]
            for kp in k4:
                add('kit', t0 + kp, 0.22, 'k', 0.84 if kp == 0.0 else 0.72)
            # Backbeat snare + Purdie ghosts
            add('kit', t0 + 1.0, 0.22, 's', 0.80 if not is_solo else 0.84)
            add('kit', t0 + 3.0, 0.22, 'rs' if (is_solo and i % 2 == 1) else 's', 0.82)
            for gp in ([0.5, 1.75, 2.25, 3.75] if i % 2 == 0 else [0.75, 1.5, 2.75, 3.5]):
                add('kit', t0 + gp, 0.12, 's', 0.30)
            if last_in_4:
                add('kit', t0 + 3.25, 0.16, 's',  0.58)
                add('kit', t0 + 3.5,  0.18, 't1', 0.66)
                add('kit', t0 + 3.75, 0.18, 't2', 0.70)
            if last_in_sec and is_solo:
                add('kit', t0 + 3.0,  0.18, 's',  0.84)
                add('kit', t0 + 3.25, 0.16, 't1', 0.76)
                add('kit', t0 + 3.5,  0.18, 't2', 0.80)
                add('kit', t0 + 3.75, 0.18, 't3', 0.84)
            # Conga tumbao
            add('congas', t0 + 0.5,  0.22, 'mu', 0.44)
            add('congas', t0 + 1.0,  0.22, 'sl', 0.62)
            add('congas', t0 + 1.75, 0.22, 'o',  0.54)
            add('congas', t0 + 2.5,  0.22, 'lo', 0.56)
            add('congas', t0 + 3.0,  0.22, 'sl', 0.60)
            add('congas', t0 + 3.5,  0.20, 'bh' if i % 2 == 0 else 'o', 0.52)

        elif sec == 'vibes_bridge':
            # Spacious 6/4 ECM-tinged floating groove: ride shimmer + warm sidestick + gentle kick
            if i == 0:
                add('kit', t0, 0.60, 'sp', 0.50)
            for bt in range(6):
                add('kit', t0 + bt, 0.35, 'rd' if bt in (0, 3) else 'rds', 0.54 if bt in (0, 3) else 0.40)
                if bt in (1, 4):
                    add('kit', t0 + bt + 0.5, 0.25, 'rds', 0.34)
            add('kit', t0 + 0.0, 0.28, 'k',  0.58)
            add('kit', t0 + 3.5, 0.28, 'k',  0.50 if i % 2 == 0 else 0.56)
            add('kit', t0 + 2.0, 0.20, 'ss', 0.60)
            add('kit', t0 + 5.0, 0.20, 'ss', 0.56 if i % 2 == 0 else 0.64)
            add('congas', t0 + 1.5, 0.25, 'o',  0.42)
            add('congas', t0 + 4.5, 0.25, 'lo', 0.44)
            if i == 11:
                add('kit', t0 + 5.0,  0.20, 's',  0.52)
                add('kit', t0 + 5.5,  0.20, 't1', 0.58)
                add('kit', t0 + 5.75, 0.20, 't2', 0.64)

        elif sec == 'coda_11':
            # Gently winding down out of shout (drumless Raag Yaman twilight in bars 2-5 under silk_foreshadow_coda_4!)
            if ON['silk_foreshadow_coda_4'] and i >= 2:
                if i == 2:
                    add('kit', t0, 0.70, 'sp', 0.42)
                continue
            fade = max(0.45, 1.0 - i * 0.09)
            for k_idx in (0, 3, 6, 9):
                add('kit', t0 + k_idx * 0.5, 0.35, 'rd' if k_idx == 0 else 'rds', 0.58 * fade)
            add('kit', t0 + 0.0, 0.25, 'k',  0.64 * fade)
            add('kit', t0 + 2.5, 0.25, 'k',  0.52 * fade)
            add('kit', t0 + 1.5, 0.20, 'ss', 0.62 * fade)
            add('kit', t0 + 4.0, 0.20, 'ss', 0.58 * fade)
            add('congas', t0 + 1.0, 0.25, 'o',  0.48 * fade)
            add('congas', t0 + 3.0, 0.25, 'lo', 0.46 * fade)
            add('congas', t0 + 4.5, 0.22, 'o',  0.44 * fade)

        elif sec == 'coda_4':
            if i == 0:
                add('kit', t0, 0.80, 'rd', 0.46)
                add('kit', t0, 0.30, 'k',  0.48)
                add('congas', t0 + 1.5, 0.30, 'lo', 0.36)
            elif i == 1:
                add('kit', t0 + 2.0, 0.50, 'rds', 0.34)

    # === 2. FRETLESS BASS (singing Jaco/Pino mwah pocket + melodic counterlines!) ===
    for b in bars:
        sec, i, t0, bpb, (rn, qual) = b['sec'], b['i'], b['t0'], b['bpb'], b['ch']
        r = bass_root(rn, 2)
        fifth = r + 7
        octv = r + 12
        third = r + (4 if qual in ('maj9#11','13','13#11','7alt') else 3)
        flat7 = r + (11 if qual == 'maj9#11' else 10)
        ninth = r + 14

        if sec == 'intro':
            if i >= 4:
                # Singing warm fretless entry
                add('fretless', t0 + 0.0,  2.2, nm(r),     0.68)
                add('fretless', t0 + 2.5,  1.2, nm(fifth), 0.62)
                add('fretless', t0 + 4.0,  1.2, nm(flat7 if i % 2 == 0 else ninth), 0.64)
            elif i == 3:
                # Graceful pickup slide into bar 4
                add('fretless', t0 + 4.5, 0.9, nm(r), 0.54)

        elif sec in ('groove', 'head_a', 'shout', 'shout_tag'):
            if sec == 'shout_tag' and i == 3:
                add('sub_pad',  t0 + 0.0, 1.4, nm(r), 0.78)
                add('fretless', t0 + 0.0, 0.9, nm(r), 0.90)
                add('fretless', t0 + 1.5, 0.9, nm(fifth), 0.88)
                if ON['duffing_synthbass_3']:
                    add('duff', t0 + 0.0, 1.3, nm(r + 12), 0.90)
                    add('duff', t0 + 1.5, 1.1, nm(fifth + 12), 0.88)
                continue
            # Warm studio sub pillow locking root downbeats (pure 36-70 Hz weight, zero mud)
            add('sub_pad', t0 + 0.0, 2.8, nm(r), 0.72 if sec in ('shout', 'shout_tag') else 0.66)
            add('sub_pad', t0 + 3.0, 2.3, nm(r), 0.66 if sec in ('shout', 'shout_tag') else 0.60)
            if ON['heada_halftime_pocket_7'] and sec == 'head_a' and 4 <= i <= 7:
                # Singing Jaco-Pastorius upper-register fretless counter-melody over the half-time breakdown!
                add('fretless', t0 + 0.0, 1.5, nm(r), 0.68)
                add('fretless', t0 + 1.5, 1.4, nm(r + 19), 0.66)
                add('fretless', t0 + 3.0, 1.2, nm(r + 22), 0.68)
                add('fretless', t0 + 4.25, 1.1, nm(r + 17), 0.64)
                continue
            # Funky melodic 11/8 bass line (3+3+3+2) with bar-by-bar variation
            vel = 0.84 if sec in ('shout', 'shout_tag') else 0.78
            if i % 2 == 0:
                pat = [(0.0, r, 0.85), (1.0, octv, 0.45), (1.5, flat7, 0.45),
                       (2.25, fifth, 0.50), (3.0, r, 0.70), (3.75, third, 0.45),
                       (4.5, fifth, 0.45), (5.0, flat7, 0.45)]
            else:
                pat = [(0.0, r, 0.65), (0.75, third, 0.45), (1.5, fifth, 0.70),
                       (2.5, octv, 0.45), (3.0, ninth, 0.45), (3.5, octv, 0.45),
                       (4.25, flat7, 0.45), (4.75, fifth, 0.65)]
            for dt, m, ln in pat:
                add('fretless', t0 + dt, ln, nm(m), vel if dt == 0.0 else vel - 0.08)


        elif sec == 'detour_7':
            if i == 7:
                # Bar 7 unison stop hit + naked singing fretless slide into vibes_bridge!
                add('sub_pad',  t0 + 0.0, 1.2, nm(r), 0.72)
                add('fretless', t0 + 0.0, 0.9, nm(r), 0.86)
                add('fretless', t0 + 1.5, 0.45, nm(fifth), 0.78)
                add('fretless', t0 + 2.0, 0.45, nm(flat7), 0.80)
                add('fretless', t0 + 2.5, 0.90, nm(octv),  0.84)
                if ON['duffing_synthbass_3']:
                    add('duff', t0 + 0.0, 1.35, nm(r + 12), 0.88)
            else:
                add('sub_pad', t0 + 0.0, 3.3, nm(r), 0.70)
                pat = [(0.0, r, 0.65), (0.75, octv, 0.45), (1.25, flat7, 0.45), (2.0, fifth, 0.65), (2.75, third, 0.60)]
                for dt, m, ln in pat:
                    add('fretless', t0 + dt, ln, nm(m), 0.84 if dt in (0.0, 2.0) else 0.74)
                if ON['duffing_synthbass_3']:
                    dr = r + 12
                    add('duff', t0 + 0.0, 0.30, nm(dr), 0.84)
                    add('duff', t0 + 1.0, 0.25, nm(dr + 7), 0.76)
                    add('duff', t0 + 2.0, 1.35 if i in (3, 6) else 0.35, nm(dr + 10 if i % 2 == 0 else dr), 0.86)

        elif sec in ('pocket_b', 'solo_trade'):
            if sec == 'solo_trade' and ON['solo_blowout_2'] and i in (4, 5):
                # Half-time bass breakdown with singing Jaco high-register counter-notes!
                add('sub_pad', t0 + 0.0, 3.6, nm(r), 0.62)
                add('fretless', t0 + 0.0,  1.6, nm(r), 0.76)
                add('fretless', t0 + 2.0,  0.8, nm(octv + 7), 0.74)
                add('fretless', t0 + 3.0,  0.8, nm(octv + 10), 0.76)
                continue
            if sec == 'solo_trade' and ON['solo_blowout_2'] and i == 15:
                # Unison stop + NAKED FRETLESS FUNK BREAKDOWN RUN into shout!
                add('sub_pad',  t0 + 0.0, 1.6, nm(r), 0.72)
                add('fretless', t0 + 0.0, 0.6, nm(r), 0.86)
                add('fretless', t0 + 0.75, 0.5, nm(fifth), 0.82)
                add('fretless', t0 + 1.5, 0.4, nm(octv), 0.88)
                for dt, m in [(2.0, octv+3),(2.25, octv+5),(2.5, octv+7),(2.75, octv+10),(3.0, octv+7),(3.25, octv+5),(3.5, octv+3),(3.75, octv)]:
                    add('fretless', t0 + dt, 0.24, nm(m), 0.84)
                continue
            add('sub_pad', t0 + 0.0, 2.2, nm(r), 0.68)
            add('sub_pad', t0 + 2.5, 1.4, nm(r), 0.60)
            # Deep 4/4 funk pocket with melodic fills
            vel = 0.80 if sec == 'solo_trade' else 0.78
            if i % 2 == 0:
                pat = [(0.0, r, 0.65), (0.75, fifth, 0.45), (1.5, octv, 0.45),
                       (2.0, flat7, 0.45), (2.5, fifth, 0.45), (3.25, third, 0.60)]
            else:
                pat = [(0.0, r, 0.65), (1.0, r, 0.40), (1.5, third, 0.45),
                       (2.0, fifth, 0.45), (2.75, octv, 0.45), (3.25, ninth, 0.35), (3.625, flat7, 0.35)]
            for dt, m, ln in pat:
                add('fretless', t0 + dt, ln, nm(m), vel if dt == 0.0 else vel - 0.08)
            if ON['log_drum_pocket_4'] and sec == 'pocket_b' and i < 8:
                # Bouncing South-African-Amapiano-meets-jazz-funk pitched log-drum syncopations!
                lr_n = r + 12
                for dt, off, vv in [(0.75, 0, 0.82), (1.75, 7, 0.76), (2.25, 10, 0.80), (3.5, 0 if i % 2 == 0 else 5, 0.86)]:
                    add('logd', t0 + dt, 0.28, nm(lr_n + off), vv)
            if ON['duffing_synthbass_3'] and sec == 'pocket_b' and i >= 8:
                dr = r + 12
                add('duff', t0 + 0.0,  0.28, nm(dr), 0.82)
                add('duff', t0 + 0.75, 0.22, nm(dr + 10), 0.74)
                add('duff', t0 + 1.5,  0.28, nm(dr + 7), 0.78)
                add('duff', t0 + 2.25, 1.55 if i in (3, 7, 11, 15) else 0.30, nm(dr + (5 if i % 2 == 0 else 0)), 0.84)

        elif sec == 'vibes_bridge':
            add('sub_pad', t0 + 0.0, 5.6, nm(r), 0.56)
            # SOARING JACO PASTORIUS SINGING FRETLESS MELODY IN HIGH REGISTER!
            # Root on beat 1, then lyrical upper-octave singing phrase on beats 2-6
            add('fretless', t0 + 0.0, 1.4, nm(r), 0.70)
            hi_r = r + 24
            mel = [
                [(1.5, hi_r + 7, 1.3), (3.0, hi_r + 11, 1.4), (4.5, hi_r + 9, 1.2)],
                [(1.5, hi_r + 6, 1.2), (3.0, hi_r + 7,  1.0), (4.25, hi_r + 11, 1.4)],
                [(1.5, hi_r + 9, 1.3), (3.0, hi_r + 7,  1.2), (4.5, hi_r + 4, 1.3)],
                [(1.5, hi_r + 4, 1.0), (2.75, hi_r + 6, 1.2), (4.25, hi_r + 7, 1.4)],
            ][i % 4]
            for dt, m, ln in mel:
                add('fretless', t0 + dt, ln, nm(m), 0.74)

        elif sec == 'coda_11':
            fade = max(0.50, 0.78 - i * 0.05)
            add('sub_pad', t0 + 0.0, 4.8, nm(r), 0.56 * fade)
            add('fretless', t0 + 0.0, 2.2, nm(r), fade)
            add('fretless', t0 + 2.5, 1.4, nm(fifth), fade - 0.06)
            add('fretless', t0 + 4.25, 1.1, nm(octv if i % 2 == 0 else flat7), fade - 0.08)

        elif sec == 'coda_4':
            if i == 0:
                add('sub_pad', t0 + 0.0, 6.5, nm(r), 0.54)
                add('fretless', t0 + 0.0, 3.8, nm(r), 0.66)
            elif i == 1:
                # Warm fifth harmonic echo of the opening motif!
                add('fretless', t0 + 0.5, 1.2, nm(r + 24), 0.56)
                add('fretless', t0 + 2.0, 1.8, nm(r + 31), 0.58)
            elif i == 2:
                add('fretless', t0 + 0.0, 5.5, nm(r), 0.52)

    # === 3. KEYS: RHODES-ROTARY (lush swirl) + RHODES-DRY (crisp funk comp/solo) + MODAL-VIBES + FLUTE ===
    for b in bars:
        sec, i, t0, bpb, (rn, qual) = b['sec'], b['i'], b['t0'], b['bpb'], b['ch']
        vA = voice(rn, qual, alt=i % 2, lo=55, hi=76)
        vB = voice(rn, qual, alt=(i + 1) % 2, lo=57, hi=79)
        cA, cB = chord_str(vA), chord_str(vB)

        if sec == 'intro':
            # Lush, shimmering solo rhodes-rotary + crystalline modal-vibes droplets!
            add('rhodes_rot', t0 + 0.0,  2.8, cA, 0.66)
            add('rhodes_rot', t0 + 3.0,  2.2, cB, 0.58)
            # Graceful arpeggiated modal-vibes shimmer on top
            for j, m in enumerate(vB[:4]):
                add('vibes', t0 + 0.5 + j * 1.0, 1.8, nm(m + 12 if j >= 2 else m), 0.44 + 0.04 * j)
            if ON['intro_t1v9_canterbury_bell_18'] and 4 <= i <= 7:
                # Crystalline Canterbury / Weather-Report flute + hushed octave alto-sax pickup answering chirper-zero's brand-new t1 v9 angle5_canterbury_piano_9!
                m0 = vB[i % len(vB)]
                lo = m0 if m0 >= 62 else m0 + 12
                add('flute',     t0 + 0.5, 2.0, nm(lo + 12), 0.88)
                add('flute',     t0 + 3.0, 1.8, nm(lo + 14), 0.86)
                add('amber_sax', t0 + 1.5, 2.0, nm(lo), 0.84)
                add('amber_sax', t0 + 1.5, 2.0, nm(lo + 12), 0.78)

        elif sec == 'groove':
            # Warm rhodes-rotary comping locked into 11/8 syncopation
            add('rhodes_rot', t0 + 0.0,  1.2, cA, 0.68)
            add('rhodes_rot', t0 + 1.75, 0.9, cB, 0.60)
            add('rhodes_rot', t0 + 3.0,  1.1, cA, 0.64)
            add('rhodes_rot', t0 + 4.5,  0.8, cB, 0.62)
            # Subtle starcaster-clean chord chime on even bars
            if i % 2 == 0:
                add('starcaster', t0 + 1.5, 2.2, chord_str(vB[1:]), 0.52)
            else:
                add('starcaster', t0 + 3.0, 1.8, chord_str(vA[1:]), 0.50)
            if ON['groove_shouttag11_t7v25_aurora_ca_twin_36'] and 0 <= i <= 7:
                # Matched pure off-beat sixteenth 11/8 (3+3+3+2) Nordic-ECM twin (statement 1/2) in groove bars 0-7 answering chirper-zero's t7 v25 aurora5_meridian_life_25.
                pat = [(0.25, 0.55), (1.25, 0.55), (2.25, 0.55), (3.75, 0.55), (4.75, 0.55)] if i % 2 == 0 else [(0.75, 0.55), (1.75, 0.55), (2.75, 0.55), (4.25, 0.55), (4.75, 0.50)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('tenor', t0 + dt, ln,        nm(lo - 12 if lo >= 70 else lo), 0.56)
                    add('flute', t0 + dt, ln + 0.15, nm(lo + 12 if lo < 74 else lo), 0.84)
                    add('flute', t0 + dt, ln + 0.15, nm(lo), 0.78)
                    add('vibes', t0 + dt, ln + 0.18, nm(lo + 12 if lo < 74 else lo), 0.36)
            if ON['groove_shouttag11_t3v24_shakti_markov_twin_34'] and 0 <= i <= 7:
                # Matched pure off-beat sixteenth 11/8 (3+3+3+2) Shakti/Yaman twin (statement 1/2) in groove bars 0-7 answering chirper-zero's t3 v24 shakti7_baiao_hyper_24.
                pat = [(0.25, 0.55), (1.25, 0.55), (2.25, 0.55), (3.75, 0.55), (4.75, 0.55)] if i % 2 == 0 else [(0.75, 0.55), (1.75, 0.55), (2.75, 0.55), (4.25, 0.55), (4.75, 0.50)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('tenor', t0 + dt, ln,        nm(lo), 0.72)
                    add('flute', t0 + dt, ln + 0.15, nm(lo + 12 if lo < 74 else lo), 0.84)
                    add('flute', t0 + dt, ln + 0.15, nm(lo), 0.86)
                    add('vibes', t0 + dt, ln + 0.18, nm(lo + 12 if lo < 74 else lo), 0.48)
            if ON['groove_shouttag11_t3v21_shakti_lsys_twin_32'] and 0 <= i <= 7:
                # Law-75 matched dotted-eighth/5-sixteenth syncopated 11/8 (3+3+3+2) Shakti/Yaman twin (statement 1/2) in groove bars 0-7 answering chirper-zero's t3 v21 shakti7_saffron_frevo_21.
                pat = [(0.25, 0.55), (1.00, 0.55), (2.25, 0.60), (3.00, 0.60), (4.25, 0.65)] if i % 2 == 0 else [(0.75, 0.55), (1.50, 0.55), (2.75, 0.60), (3.50, 0.60), (4.75, 0.55)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('tenor', t0 + dt, ln, nm(lo - 12 if lo >= 68 else lo), 0.54)
                    add('flute', t0 + dt, ln + 0.15, nm(lo + 12 if lo < 74 else lo), 0.92)
                    add('flute', t0 + dt, ln + 0.15, nm(lo), 0.86)
                    add('vibes', t0 + dt, ln + 0.20, nm(lo + 12 if lo < 74 else lo), 0.54)
            if ON['groove_shouttag11_t7v16_aurora_twin_27'] and 0 <= i <= 7:
                # Law-75 matched full-section alternating 11/8 (3+3+3+2) Nordic-ECM twin (statement 1/2) in groove bars 0-7 answering chirper-zero's t7 v16 aurora5_meridian_detour_16.
                pat = [(0.5, 0.75), (2.0, 0.75), (3.5, 0.85), (4.75, 0.65)] if i % 2 == 0 else [(0.0, 0.80), (1.5, 0.80), (3.0, 0.85), (4.5, 0.75)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('horns',      t0 + dt, 0.50, chord_str(vB[-3:]), 0.68 if i % 2 == 0 else 0.62)
                    add('horns',      t0 + dt, 0.50, nm(lo + 12 if lo < 74 else lo), 0.64)
                    add('starcaster', t0 + dt, ln, nm(lo), 0.70)
                    add('vibes',      t0 + dt, ln + 0.15, nm(lo + 12 if lo < 76 else lo), 0.66)
            if ON['groove_shouttag11_t5v15_addis_twin_25'] and 0 <= i <= 7:
                # Law-75 matched full-section alternating 11/8 (3+3+3+2) Ethio-Tezeta twin (statement 1/2) in groove bars 0-7 answering chirper-zero's t5 v15 addis6_silver_saffron_15.
                pat = [(0.0, 0.85), (1.5, 0.85), (3.0, 0.85), (4.5, 0.85)] if i % 2 == 0 else [(0.5, 0.80), (2.0, 0.80), (3.5, 0.85), (4.75, 0.70)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('horns',      t0 + dt, ln, chord_str(vB[-3:]), 0.86 if i % 2 == 0 else 0.82)
                    add('horns',      t0 + dt, ln, chord_str(vA[:3]), 0.82)
                    add('starcaster', t0 + dt, ln, nm(lo), 0.84)
                    add('vibes',      t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.64)
            if ON['groove_t3v10_konnakol_counter_19']:
                # Crystalline Shakti/Weather-Report 11/8 (2+3+3+3) konnakol-accented flute + vibes + alto-sax counter-hook answering chirper-zero's t3 v10 jugal5_konnakol_10!
                for j, (dt, ln) in enumerate([(0.0, 0.55), (1.0, 0.75), (2.5, 0.75), (4.0, 0.90)]):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('vibes',     t0 + dt, ln, nm(lo + 12), 0.70)
                    add('flute',     t0 + dt, ln, nm(lo + 12), 0.94)
                    add('amber_sax', t0 + dt, ln, nm(lo), 0.96)
                    add('amber_sax', t0 + dt, ln, nm(lo + 12), 0.94)
            if ON['groove_scofield_medeski_14'] and 4 <= i <= 7:
                # Electric Scofield / Medeski 11/8 Farfisa + wah + alto-sax funk break!
                for dt, iv, ln in [(0.75, 0, 0.30), (1.75, 3, 0.30), (3.0, 5, 0.40), (4.25, 7, 0.35)]:
                    mx = vA[0] + 12 + iv
                    add('amber_sax', t0 + dt, ln, nm(mx - (12 if mx > 76 else 0)), 0.90)
                    if ON['detour_7_2'] or ON['solo_blowout_2']:
                        add('wah', t0 + dt, 0.22, nm(mx), 0.64)
                if ON['farfisa_head_funk_4']:
                    add('farfisa', t0 + 0.0, 0.55, chord_str(vB[-3:]), 0.36)
                    add('farfisa', t0 + 3.0, 0.55, chord_str(vA[-3:]), 0.34)
            if ON['farfisa_head_funk_4'] and i in (6, 7):
                # Sizzling Canterbury/70s Farfisa riff answering the bare stop-time break!
                fp = sorted(set([x + 12 for x in vB]))
                for j, (dt, ln) in enumerate([(1.5,0.40),(2.0,0.40),(2.5,0.65),(3.5,0.40),(4.0,0.40),(4.5,0.85)]):
                    add('farfisa', t0 + dt, ln, nm(fp[(j + i) % len(fp)]), 0.84 if j in (2, 5) else 0.74)

        elif sec == 'head_a':
            # Spacious rhodes-rotary comp leaving room for horns + vibes sparkles on A2
            add('rhodes_rot', t0 + 0.0,  1.4, cA, 0.64)
            add('rhodes_rot', t0 + 2.25, 1.1, cB, 0.56)
            add('rhodes_rot', t0 + 4.5,  0.85, cA, 0.60)
            if i >= 8:
                # Shimmering vibes extensions on A2!
                add('vibes', t0 + 0.0, 2.4, nm(vB[-1] + 12), 0.52)
                add('vibes', t0 + 3.0, 2.0, nm(vA[-2] + 12), 0.48)
                add('starcaster', t0 + 1.5, 2.0, chord_str(vB[1:]), 0.50)
                if ON['farfisa_head_funk_4']:
                    # Reedy, fluttering 70s Farfisa syncopated funk stabs & counter-answers in head_a A2!
                    fch = chord_str(vB[-3:])
                    add('farfisa', t0 + 0.0,  0.40, fch, 0.74)
                    add('farfisa', t0 + 1.5,  0.35, fch, 0.70)
                    add('farfisa', t0 + 3.0,  0.45, fch, 0.76)
                    add('farfisa', t0 + 4.5,  0.75, nm(vB[-1] + 12), 0.80)

        elif sec == 'pocket_b':
            # Crisp dry stereo rhodes funk comping + Nile Rodgers strat-quack 16th skanks!
            if i % 2 == 0:
                add('rhodes_dry', t0 + 0.0,  0.65, cA, 0.72)
                add('rhodes_dry', t0 + 0.75, 0.55, cB, 0.62)
                add('rhodes_dry', t0 + 2.25, 0.85, cA, 0.68)
                add('rhodes_dry', t0 + 3.5,  0.40, cB, 0.64)
            else:
                add('rhodes_dry', t0 + 0.5,  0.65, cB, 0.68)
                add('rhodes_dry', t0 + 1.75, 0.65, cA, 0.64)
                add('rhodes_dry', t0 + 2.5,  0.90, cB, 0.70)
            # Funky strat-quack 16th-note skank chops (short, percussive, airy!)
            top3 = chord_str([x + (12 if x < 62 else 0) for x in vA[-3:]])
            if ON['pocket_organ_duel_8'] and ON['farfisa_head_funk_4'] and 8 <= i <= 11:
                # BLAZING HEADHUNTERS RHODES-VS-FARFISA 4-BAR CALL-AND-RESPONSE ORGAN DUEL inside pocket_b bars 8-11!
                fp = sorted(set([x + (12 if x < 64 else 0) for x in vB]))
                if i % 2 == 0:
                    for j, (dt, ln) in enumerate([(0.0,0.45),(0.5,0.45),(1.0,0.75)]):
                        add('rhodes_dry', t0 + dt, ln, cB, 0.84 if j == 2 else 0.76)
                    for j, (dt, ln) in enumerate([(2.0,0.40),(2.5,0.40),(3.0,0.85)]):
                        add('farfisa', t0 + dt, ln, nm(fp[(j + i) % len(fp)]), 0.64 if j == 2 else 0.58)
                else:
                    for j, (dt, ln) in enumerate([(0.25,0.40),(0.75,0.40),(1.5,0.70)]):
                        add('farfisa', t0 + dt, ln, nm(fp[(j + 2) % len(fp)]), 0.62)
                    for j, (dt, ln) in enumerate([(2.25,0.45),(2.75,0.45),(3.25,0.65)]):
                        add('rhodes_dry', t0 + dt, ln, cA, 0.82)
            if ON['pocket_chromatic_reharm_3'] and i >= 8:
                for sp, vv in [(0.25,0.68),(0.75,0.74),(1.25,0.64),(1.75,0.76),(2.25,0.68),(2.75,0.76),(3.5,0.72),(3.75,0.78)]:
                    add('strat', t0 + sp, 0.14, top3, vv)
            else:
                skank_pos = [0.25, 0.75, 1.5, 2.25, 2.75, 3.5] if i % 2 == 0 else [0.5, 1.25, 1.75, 2.5, 3.25, 3.75]
                for sp in skank_pos:
                    add('strat', t0 + sp, 0.14, top3, 0.64 if sp in (0.75, 2.25, 1.75, 3.25) else 0.46)

        elif sec == 'detour_7':
            # Razor-sharp 7/8 electric funk Rhodes + Nile Rodgers Strat + Headhunters WAH lead!
            top3 = chord_str([x + (12 if x < 62 else 0) for x in vB[-3:]])
            if i == 7:
                # Unison band stop on beat 0.0!
                add('rhodes_dry', t0 + 0.0, 0.55, cA, 0.84)
                add('strat',      t0 + 0.0, 0.30, top3, 0.80)
                add('wah',        t0 + 0.0, 0.65, nm(vB[-1] + 12), 0.86)
            else:
                if ON['detour7_shouttag11_t7v24_aurora_life_twin_35']:
                    # Matched pure off-beat sixteenth 7/8 Nordic-ECM twin (statement 1/2) in detour_7 bars 0-6 answering chirper-zero's t7 v24 aurora5_meridian_walk_24.
                    pat = [(0.25, 0.55), (1.25, 0.55), (2.25, 0.65)] if i % 2 == 0 else [(0.75, 0.55), (1.75, 0.55), (2.75, 0.55)]
                    for j, (dt, ln) in enumerate(pat):
                        m0 = vA[(i + j) % len(vA)]
                        lo = m0 if m0 >= 62 else m0 + 12
                        add('tenor',      t0 + dt, ln,        nm(lo), 0.72)
                        add('flute',      t0 + dt, ln + 0.15, nm(lo + 12 if lo < 74 else lo), 0.84)
                        add('flute',      t0 + dt, ln + 0.15, nm(lo), 0.86)
                        add('starcaster', t0 + dt, ln + 0.18, nm(lo + 12 if j % 2 == 0 else lo), 0.76)
                if ON['detour7_shouttag11_t3v23_shakti_ca_twin_33']:
                    # Law-75 matched dotted-eighth/5-sixteenth off-grid odd-meter Shakti/Yaman twin (statement 1/2) in detour_7 bars 0-6 answering chirper-zero's t3 v23 shakti7_saffron_groove_23.
                    pats = [[(0.25, 0.55), (1.00, 0.55), (2.25, 0.65)], [(0.75, 0.55), (1.50, 0.55), (2.75, 0.55)]]
                    for j, (dt, ln) in enumerate(pats[i % 2]):
                        m0 = vB[(i + j) % len(vB)]
                        lo = m0 if m0 >= 62 else m0 + 12
                        add('tenor', t0 + dt, ln,        nm(lo), 0.74)
                        add('flute', t0 + dt, ln + 0.15, nm(lo + 12 if lo < 74 else lo), 0.86)
                        add('flute', t0 + dt, ln + 0.15, nm(lo), 0.88)
                        add('vibes', t0 + dt, ln + 0.18, nm(lo + 12 if lo < 74 else lo), 0.60)
                if ON['detour7_shouttag11_t3v20_shakti_life_twin_31']:
                    # Law-75 matched swing-syncopated odd-meter Shakti/Yaman twin (statement 1/2) in detour_7 bars 0-6 answering chirper-zero's t3 v20 shakti7_prism_duel_20.
                    pat = [(0.33, 0.65), (1.58, 0.65), (2.67, 0.72)] if i % 2 == 0 else [(0.67, 0.65), (1.83, 0.65), (2.83, 0.60)]
                    for j, (dt, ln) in enumerate(pat):
                        m0 = vA[(i + j) % len(vA)]
                        lo = m0 if m0 >= 62 else m0 + 12
                        add('tenor', t0 + dt, ln, nm(lo - 12 if lo >= 68 else lo), 0.56)
                        add('flute', t0 + dt, ln + 0.15, nm(lo + 12 if lo < 74 else lo), 0.94)
                        add('flute', t0 + dt, ln + 0.15, nm(lo), 0.88)
                        add('vibes', t0 + dt, ln + 0.20, nm(lo + 12 if lo < 74 else lo), 0.56)
                if ON['detour7_shouttag11_t7v18_aurora_cloud_twin_29']:
                    # Law-75 matched odd-meter Nordic-ECM twin (statement 1/2) in detour_7 bars 0-6 answering chirper-zero's t7 v18 aurora5_math13_heada_18.
                    pat = [(0.0, 0.65), (1.25, 0.65), (2.25, 0.80)] if i % 2 == 0 else [(0.25, 0.65), (1.5, 0.65), (2.5, 0.80)]
                    for j, (dt, ln) in enumerate(pat):
                        m0 = vA[(i + j) % len(vA)]
                        lo = m0 if m0 >= 62 else m0 + 12
                        add('horns',      t0 + dt, ln, nm(lo), 0.68)
                        add('horns',      t0 + dt, ln, nm(lo - 12), 0.60)
                        add('trumpet',    t0 + dt, ln + 0.35, nm(lo + 12 if lo < 74 else lo), 0.98)
                        add('trumpet',    t0 + dt, ln + 0.35, nm(lo + 7), 0.94)
                        add('trumpet',    t0 + dt, ln + 0.35, nm(lo), 0.92)
                        add('vibes',      t0 + dt, ln + 0.20, nm(lo + 12 if lo < 74 else lo), 0.62)
                if ON['detour7_coda11_t7v15_nordic_twin_26']:
                    # Law-75 matched full-section odd-meter Nordic-ECM twin (statement 1/2) in detour_7 answering chirper-zero's t7 v15 nordic_sync_just.
                    pat = [(0.25, 0.65), (1.5, 0.65), (2.5, 0.80)] if i % 2 == 0 else [(0.0, 0.65), (1.25, 0.65), (2.25, 0.80)]
                    for j, (dt, ln) in enumerate(pat):
                        m0 = vB[(i + j) % len(vB)]
                        lo = m0 if m0 >= 62 else m0 + 12
                        add('horns',      t0 + dt, 0.50, chord_str(vB[-3:]), 0.80 if i % 2 == 0 else 0.74)
                        add('horns',      t0 + dt, 0.50, nm(lo + 12 if lo < 74 else lo), 0.76)
                        add('starcaster', t0 + dt, ln, nm(lo), 0.36)
                        add('vibes',      t0 + dt, ln + 0.15, nm(lo + 12 if lo < 76 else lo), 0.36)
                if ON['detour7_t3v14_shakti_meridian_24']:
                    # Alternating 7/8 (3+2+2) Shakti/Yaman horns + starcaster + vibes counterpoint across detour_7 answering chirper-zero's t3 v14 shakti7_meridian_duel_14.
                    pat = [(0.0, 0.70), (1.5, 0.65), (2.5, 0.85)] if i % 2 == 0 else [(0.5, 0.60), (1.75, 0.60), (2.75, 0.70)]
                    for j, (dt, ln) in enumerate(pat):
                        m0 = vB[(i + j) % len(vB)]
                        lo = m0 if m0 >= 62 else m0 + 12
                        add('horns',      t0 + dt, 0.48, chord_str(vB[-3:]), 0.80 if i % 2 == 0 else 0.72)
                        add('starcaster', t0 + dt, ln,   nm(lo + 12 if j % 2 == 0 else lo), 0.76)
                        add('vibes',      t0 + dt, ln,   nm(lo + 12), 0.58)
                if ON['detour7_t1v12_lydian_turn_21']:
                    # Sparkling 7/8 (2+2+3) Dbmaj9#11->Bmaj9#11 Lydian counterpoint answering chirper-zero's brand-new t1 v12 coda7_lydian_turn_12 & copper_flute_pvoc_12!
                    lyd = [73, 75, 77, 79, 80, 82] if i % 2 == 0 else [71, 73, 75, 77, 78, 80]
                    for j, (dt, ln) in enumerate([(0.0, 0.72), (1.0, 0.72), (2.0, 0.95)]):
                        m0 = lyd[(i + j) % len(lyd)]
                        add('flute',      t0 + dt, ln, nm(m0 + 12 if m0 < 76 else m0), 0.92)
                        add('starcaster', t0 + dt, ln, nm(m0 - 12 if m0 >= 76 else m0), 0.76)
                        add('amber_sax',  t0 + dt, ln + 0.15, nm(m0 - 12 if m0 >= 76 else m0), 0.98)
                        add('amber_sax',  t0 + dt, ln + 0.15, nm(m0 - 5 if m0 >= 76 else m0 + 7), 0.94)
                        add('amber_sax',  t0 + dt, ln + 0.15, nm(m0), 0.96)
                if ON['detour7_t3v7_yaman_tihai_15'] and 0 <= i <= 3:
                    # Soaring Raag-Yaman (#4 Lydian) triple-tihai alto-sax + vibes dialogue answering chirper-zero's brand-new t3 v7 yaman_tihai_summit_7 & silk_sax_lorenz_7!
                    # D Lydian / Yaman: D E F# G# A B C# (G# = +6 #4 signature!)
                    ym = [62, 64, 66, 68, 69, 71, 73, 74]
                    for j, (dt, ln) in enumerate([(0.0, 0.42), (1.0, 0.42), (2.0, 0.45), (2.5, 0.85)]):
                        mp = ym[(j * 2 + i) % len(ym)]
                        add('amber_sax', t0 + dt, ln, nm(mp), 0.96); add('amber_sax', t0 + dt, ln, nm(mp + 12), 0.94)
                        add('vibes',     t0 + dt, ln + 0.15, nm(mp + 12), 0.44)
                if ON['detour7_scofield_cadence_11'] and 4 <= i <= 6:
                    # BLAZING SCOFIELD / BRECKER 7/8 (2+2+3) UNISON HORN + GUITAR FUNK CADENCE!
                    for dt, iv, ln in [(0.0, 0, 0.40), (0.5, 3, 0.35), (1.0, 5, 0.40), (1.75, 7, 0.35), (2.25, 10, 0.45), (3.0, 12, 0.42)]:
                        mn = vB[0] + 12 + iv
                        add('trumpet', t0 + dt, ln, nm(mn), 0.80)
                        add('tenor',   t0 + dt, ln, nm(mn - 12), 0.72)
                        add('wah',     t0 + dt, ln, nm(mn), 0.74)
                    for dt in (0.0, 1.0, 2.25):
                        add('horns', t0 + dt, 0.36, chord_str(vB[-3:]), 0.78)
                add('rhodes_dry', t0 + 0.0,  0.75, cA, 0.74)
                add('rhodes_dry', t0 + 1.25, 0.65, cB, 0.66)
                add('rhodes_dry', t0 + 2.0,  1.10, cA, 0.72)
                for sp in (0.25, 0.75, 1.5, 2.25, 2.75):
                    add('strat', t0 + sp, 0.14, top3, 0.62 if sp in (0.75, 2.25) else 0.48)
                # Expressive Headhunters 7/8 wah-lead riff!
                pool = sorted(set([x + (12 if x < 64 else 0) for x in vB]))
                wah_rhy = [(0.0,0.42),(0.5,0.42),(1.0,0.42),(1.75,0.45),(2.25,0.45),(2.75,0.65)]
                for j, (dt, ln) in enumerate(wah_rhy):
                    add('wah', t0 + dt, ln, nm(pool[(j + i) % len(pool)]), 0.82 if j in (0, 3, 5) else 0.72)

        elif sec == 'vibes_bridge':
            # LUSH FLOATING 6/4: rhodes-rotary pads + cascading vibes arpeggios + starcaster swells + mellotron flute halo!
            add('rhodes_rot', t0 + 0.0, 5.6, cA, 0.62)
            if ON['euclid_funk_t3v5_10'] and 0 <= i <= 3:
                # Answer chirper-zero's brand-new t3 v5 (Bismillah-Khan Shehnai + Bansuri Raag Yaman/Bhairav duet) on flute + vibes!
                bh_pool = [74, 75, 78, 79, 81, 82] if i % 2 == 1 else [74, 76, 78, 80, 81, 83]
                for j, dt in enumerate((0.5, 1.5, 2.5, 4.0)):
                    add('flute', t0 + dt, 0.85, nm(bh_pool[(j + i) % 6]), 0.84)
                add('vibes', t0 + 3.0, 1.8, nm(bh_pool[3]), 0.64)
            if ON['vibesbridge_t5v13_addis_brass_23'] and 8 <= i <= 11:
                # Alternating 6/4 Ethio-Tezeta horns + starcaster + vibes call-and-response in vibes_bridge bars 8-11 answering chirper-zero's t5 v13 addis6_cosmic_brass_13.
                pat = [(0.0, 1.3), (2.0, 1.3), (4.0, 1.5)] if i % 2 == 0 else [(0.75, 1.2), (2.75, 1.2), (4.5, 1.3)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('horns',      t0 + dt, 1.15, chord_str(vB[-3:]), 0.98 if i % 2 == 0 else 0.94); add('horns', t0 + dt, 1.15, chord_str(vA[:3]), 0.94 if i % 2 == 0 else 0.90)
                    add('starcaster', t0 + dt, ln,   nm(lo + 12), 0.80)
                    add('vibes',      t0 + dt, ln,   nm(lo + 12 if j % 2 == 0 else lo), 0.88)
            if ON['vibesbridge_t7v11_aurora_halo_21'] and 4 <= i <= 7:
                # Luminous 6/4 Nordic-Lydian flute + vibes + starcaster aurora halo answering chirper-zero's t7 v11 est11_meridian_duet_11 & nordic_aurora_ott_11!
                for j, (dt, ln) in enumerate([(0.0, 1.5), (2.0, 1.5), (4.0, 1.6)]):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('flute',      t0 + dt, ln, nm(lo + 12), 0.98); add('flute', t0 + dt, ln, nm(lo), 0.92)
                    add('vibes',      t0 + dt, ln, nm(lo + 12), 0.64)
                    add('starcaster', t0 + dt, ln, nm(lo), 0.94); add('starcaster', t0 + dt, ln, nm(lo + 12), 0.88)
            if ON['vibesbridge_t7v7_nordic_bell_16'] and 8 <= i <= 11:
                # Crystalline Nordic-Lydian octave alto-sax + flute + soft vibes aria answering chirper-zero's brand-new t7 v7 est_tagelharpa_11_7 & nordic_rhodes_bell_7!
                for j, (dt, ln) in enumerate([(0.5, 1.4), (2.5, 1.3), (4.25, 1.5)]):
                    m0 = vB[(j + i) % len(vB)]
                    mp = m0 if m0 >= 62 else m0 + 12
                    add('amber_sax', t0 + dt, ln, nm(mp), 0.92); add('amber_sax', t0 + dt, ln, nm(mp + 12), 0.88)
                    if j in (0, 2):
                        add('flute', t0 + dt, ln, nm(mp + 12), 0.82)
                        add('vibes', t0 + dt, ln + 0.2, nm(mp + 12), 0.44)
            if ON['vibesbridge_t3v6_yaman_13'] and 4 <= i <= 7:
                # Floating Lydian #4 alto-sax + flute + vibes chamber dialogue answering chirper-zero's t3 v6 yaman_jor_9 & t5 v6!
                ym = [(0.0, 62, 1.8), (2.0, 66, 1.6), (4.0, 69, 1.8)] if i % 2 == 0 else [(0.0, 68, 1.6), (2.0, 66, 1.8), (4.0, 62, 1.8)]
                for dt, m, ln in ym:
                    add('amber_sax', t0 + dt, ln, nm(m), 0.74)
                    add('flute', t0 + dt + 0.5, 0.9, nm(m + 12), 0.88)
                add('vibes', t0 + 1.5, 2.2, nm(74 if i % 2 == 0 else 78), 0.58)
            if ON['silk_tanpura_answer_7'] and 8 <= i <= 11:
                # Sawal-jawab call-and-response answering chirper-zero's t3 v3 Silk & Tabla (Raag Yaman Lydian lift D-E-F#-G#-A-B)!
                y_pool = [74, 76, 78, 80, 81, 83]
                for j, dt in enumerate((0.5, 1.0, 1.5, 2.25)):
                    add('vibes', t0 + dt, 0.65, nm(y_pool[(j + i) % 6]), 0.76)
                for j, dt in enumerate((3.25, 3.75, 4.5, 5.0)):
                    add('starcaster', t0 + dt, 0.65, nm(y_pool[(5 - j + i) % 6]), 0.84)
            # Cascading crystalline vibes arpeggio across all 6 beats
            arp = vA + [x + 12 for x in vB[:2]]
            for j in range(6):
                m = arp[(j + i) % len(arp)]
                add('vibes', t0 + j * 1.0, 2.4, nm(m + (12 if m < 65 else 0)), 0.56 if j in (0, 3) else 0.46)
                if j in (1, 4):
                    add('vibes', t0 + j * 1.0 + 0.5, 1.4, nm(arp[(j + i + 2) % len(arp)] + 12), 0.40)
            # Wide shimmering starcaster-clean chord swell on beat 3
            add('starcaster', t0 + 0.0 if i % 2 == 0 else 3.0, 4.5 if i % 2 == 0 else 2.8, chord_str(vB[1:]), 0.54)
            # Airy mellotron-flute warm Lydian fifth halo (bars 0-11 under copper_quote_bridge_3, else 4-11)
            if i >= (0 if ON['copper_quote_bridge_3'] else 4):
                hi_n = vB[-1] + (12 if vB[-1] < 72 else 0)
                add('flute', t0 + 0.25, 5.2, f"{nm(hi_n - 7)},{nm(hi_n)}", 0.58 if ON['copper_quote_bridge_3'] else 0.52)

        elif sec == 'solo_trade':
            # Dry rhodes comping (and bars 4-7: RHODES TAKES THE SOLO!!)
            if 4 <= i <= 7:
                # Subtle left-hand shell comp on rhodes_rot while rhodes_dry solos!
                add('rhodes_rot', t0 + 0.0, 1.6, chord_str(vA[:3]), 0.56)
                add('rhodes_rot', t0 + 2.25, 1.4, chord_str(vB[:3]), 0.52)
                # Sparkling melodic Rhodes solo + modal-vibes accent doublings!
                solo_bars = [
                    # bar 4 (Am11): cascading pentatonic/Dorian sweep
                    [(0.25, 76, 0.35, 0.80), (0.75, 79, 0.25, 0.76), (1.0, 81, 0.45, 0.84),
                     (1.5, 83, 0.25, 0.78), (1.75, 81, 0.25, 0.74), (2.0, 79, 0.50, 0.82),
                     (2.75, 76, 0.35, 0.76), (3.25, 74, 0.55, 0.80)],
                    # bar 5 (D13): crisp blues-fusion enclosures
                    [(0.0, 78, 0.40, 0.84), (0.5, 81, 0.30, 0.78), (1.0, 83, 0.25, 0.82),
                     (1.25, 84, 0.25, 0.76), (1.5, 86, 0.60, 0.88), (2.25, 83, 0.35, 0.78),
                     (2.75, 81, 0.40, 0.80), (3.5, 78, 0.40, 0.76)],
                    # bar 6 (Ebmaj9#11): shimmering Lydian #11 arpeggio leap!
                    [(0.0, 79, 0.45, 0.84), (0.5, 81, 0.35, 0.86), (1.0, 86, 0.55, 0.88),
                     (1.75, 84, 0.25, 0.78), (2.0, 81, 0.45, 0.82), (2.5, 79, 0.45, 0.78),
                     (3.0, 77, 0.40, 0.76), (3.5, 74, 0.45, 0.78)],
                    # bar 7 (A7alt): fiery altered descent landing on D!
                    [(0.0, 79, 0.25, 0.84), (0.25, 80, 0.25, 0.82), (0.5, 84, 0.40, 0.88),
                     (1.0, 82, 0.25, 0.80), (1.25, 80, 0.25, 0.78), (1.5, 79, 0.40, 0.84),
                     (2.0, 76, 0.35, 0.78), (2.5, 73, 0.45, 0.80), (3.25, 74, 0.65, 0.86)],
                ]
                for dt, m, ln, vv in solo_bars[i - 4]:
                    add('rhodes_dry', t0 + dt, ln, nm(m), vv)
                    if vv >= 0.84:
                        add('vibes', t0 + dt, ln + 0.6, nm(m), 0.56)
            else:
                if ON['solo_blowout_2'] and i == 15:
                    # Unison band stop on beats 0.0, 0.75, 1.5 -> dead space before shout!
                    add('rhodes_dry', t0 + 0.0,  0.45, cA, 0.84)
                    add('rhodes_dry', t0 + 0.75, 0.45, cB, 0.82)
                    add('rhodes_dry', t0 + 1.5,  0.45, cA, 0.88)
                else:
                    add('rhodes_dry', t0 + 0.0,  0.75, cA, 0.66)
                    add('rhodes_dry', t0 + 1.5,  0.70, cB, 0.60)
                    add('rhodes_dry', t0 + 2.75, 0.90, cA, 0.64)
                    top3 = chord_str([x + (12 if x < 62 else 0) for x in vB[-3:]])
                    for sp in (0.75, 1.75, 2.5, 3.5):
                        add('strat', t0 + sp, 0.14, top3, 0.52)
                    if ON['solo_blowout_2']:
                        pool = sorted(set([x + (12 if x < 66 else 0) for x in vB]))
                        if 0 <= i <= 3:
                            # Staccato funk-wah counter-jabs answering tenor sax!
                            add('wah', t0 + 2.5,  0.35, nm(pool[-1]), 0.76)
                            add('wah', t0 + 3.0,  0.45, nm(pool[-2]), 0.78)
                        elif 8 <= i <= 11:
                            if ON['scofield_unison_trade_9'] and ON['log_drum_pocket_4']:
                                # Blistering John-Scofield / Mike-Stern log-drum + wah-guitar call-and-response unison funk accents!
                                for dt, p_ld, vv in [(0.0,'D3',0.64),(0.75,'A3',0.58),(1.5,'G3',0.62),(2.5,'F3',0.60),(3.25,'A3',0.66)]:
                                    add('logd', t0 + dt, 0.24, p_ld, vv)
                            # Blazing antiphonal wah-lead fusion duel trading with trumpet!
                            for j, (dt, ln) in enumerate([(0.0,0.22),(0.25,0.22),(1.5,0.25),(1.75,0.25),(2.0,0.45),(3.5,0.42)]):
                                add('wah', t0 + dt, ln, nm(pool[(j + i * 2) % len(pool)]), 0.84 if j in (4, 5) else 0.76)

        elif sec in ('shout', 'shout_tag'):
            if sec == 'shout_tag':
                if i == 3:
                    add('rhodes_dry', t0 + 0.0, 0.85, cA, 0.86)
                    add('rhodes_dry', t0 + 1.5, 0.95, cB, 0.84)
                    if ON['farfisa_head_funk_4']:
                        add('farfisa', t0 + 0.0, 0.90, chord_str(vB[-3:]), 0.88)
                        add('farfisa', t0 + 1.5, 0.90, chord_str(vA[-3:]), 0.86)
                    continue
                add('rhodes_dry', t0 + 0.0, 0.75, cA, 0.78)
                add('rhodes_dry', t0 + 1.5, 0.75, cB, 0.76)
                add('rhodes_dry', t0 + 3.0, 0.80, cA, 0.80)
                add('rhodes_dry', t0 + 4.5, 0.85, cB, 0.82)
                if ON['farfisa_head_funk_4']:
                    fp = sorted(set([x + 12 for x in vB]))
                    for j, dt in enumerate((0.0, 0.75, 1.5, 2.25, 3.0, 4.5)):
                        add('farfisa', t0 + dt, 0.42, nm(fp[(j + i) % len(fp)]), (0.58 if j in (0, 2, 4) else 0.50) if ON['brecker_trade_shout_6'] else (0.72 if j in (0, 2, 4) else 0.62))
                continue
            # Gleaming full-band rhodes_rot + starcaster + vibes chord shimmer!
            add('rhodes_rot', t0 + 0.0,  1.4, cA, 0.70)
            add('rhodes_rot', t0 + 1.5,  1.2, cB, 0.66)
            add('rhodes_rot', t0 + 3.0,  1.3, cA, 0.68)
            add('rhodes_rot', t0 + 4.5,  0.85, cB, 0.70)
            add('starcaster', t0 + 0.0 if i % 2 == 0 else 1.5, 2.4, chord_str(vB[1:]), 0.56)
            add('vibes', t0 + 0.0, 2.2, nm(vB[-1] + 12), 0.54)
            add('vibes', t0 + 4.5, 1.0, nm(vA[-1] + 12), 0.50)

        elif sec == 'coda_11':
            fade = max(0.48, 0.68 - i * 0.03)
            add('rhodes_rot', t0 + 0.0, 2.8, cA, fade)
            add('rhodes_rot', t0 + 3.0, 2.2, cB, fade - 0.05)
            add('vibes', t0 + 0.5, 2.6, nm(vB[-1] + 12), fade - 0.08)
            add('vibes', t0 + 3.5, 2.0, nm(vA[-2] + 12), fade - 0.10)
            if i >= 2:
                add('starcaster', t0 + 0.0, 4.5, chord_str(vB[1:]), 0.44)

        elif sec == 'coda_4':
            # Warm Dmaj9#11 Lydian sunrise resolution!
            sun = [62, 66, 69, 73, 76, 80]  # D4 F#4 A4 C#5 E5 G#5
            if ON['corywong_expr_skank_9'] and i == 0:
                # Subtle glowing echo of chirper-zero's t7 v4 Lyle-Mays lift (Fm11 -> Dbmaj7#5) on vibes before sunrise resolves!
                for dt, m in [(0.5, 77), (1.5, 80), (2.5, 73), (3.25, 81)]:
                    add('vibes', t0 + dt, 1.4, nm(m), 0.56)
            if ON['coda4_t3v9_glock_sunset_18'] and i <= 2:
                # Shimmering Indo-Lydian flute + hushed alto-sax sunset bridge handing straight into chirper-zero's brand-new t3 v9 silk_glock_phaser_9!
                sc = [66, 69, 73, 76, 80]  # F#4 A4 C#5 E5 G#5 (Dmaj9#11 Yaman Lydian!)
                m0 = sc[i % len(sc)]
                add('flute',     t0 + 0.5, 2.2, nm(m0 + 12), 0.80 - 0.12 * i)
                add('amber_sax', t0 + 1.5, 2.0, nm(m0), 0.78 - 0.12 * i)
            if i == 0:
                add('rhodes_rot', t0 + 0.0, 7.5, chord_str(sun[:5]), 0.64)
                add('starcaster', t0 + 0.25, 7.0, chord_str(sun[1:]), 0.52)
                for j, m in enumerate(sun):
                    add('vibes', t0 + j * 0.5, 4.5, nm(m + (12 if j >= 3 else 0)), 0.54 - j * 0.03)
                add('flute', t0 + 1.0, 6.5, f"{nm(76)},{nm(81)}", 0.50)
            elif i == 2:
                add('rhodes_rot', t0 + 0.0, 7.0, chord_str(sun[1:]), 0.50)
                add('vibes', t0 + 0.0, 5.5, nm(81), 0.46)
                add('vibes', t0 + 1.5, 5.0, nm(86), 0.42)

    # === 4. HORNS: TRUMPET-MUTE, TENOR-SAX-SYNTH & HORN-SECTION ===
    # Shared album motif "The Detour": 11/8 lyrical hook (D5-F5-G5-A5-C6-B5-A5 -> Lydian #11 lift!)
    HEAD_A1 = [
        # bar 0 (Dm11)
        [(0.5, 74, 0.45), (1.0, 77, 0.45), (1.5, 79, 0.90), (2.75, 81, 0.65), (3.5, 84, 0.85), (4.5, 81, 0.80)],
        # bar 1 (G13)
        [(0.0, 79, 0.65), (0.75, 81, 0.65), (1.5, 83, 1.30), (3.25, 81, 0.60), (4.0, 79, 1.10)],
        # bar 2 (Em11)
        [(0.5, 76, 0.45), (1.0, 79, 0.45), (1.5, 81, 0.90), (2.75, 83, 0.70), (3.5, 86, 0.90), (4.5, 83, 0.80)],
        # bar 3 (A7alt) -> turnaround rest for horn-section stab!
        [(0.0, 81, 0.65), (0.75, 79, 0.60), (1.5, 77, 0.75), (2.5, 76, 1.20)],
        # bar 4 (Fmaj9#11) -> luminous B natural (#11)!
        [(0.5, 76, 0.45), (1.0, 79, 0.45), (1.5, 81, 0.85), (2.5, 83, 1.20), (4.0, 81, 1.10)],
        # bar 5 (Bb13#11)
        [(0.5, 79, 0.50), (1.25, 76, 0.60), (2.0, 79, 0.80), (3.0, 81, 0.90), (4.25, 79, 0.95)],
        # bar 6 (Ebmaj9#11) -> signature warm Eb Lydian color!
        [(0.0, 77, 0.60), (0.75, 79, 0.65), (1.5, 81, 1.40), (3.25, 82, 0.60), (4.0, 81, 1.10)],
        # bar 7 (A7alt) -> tension release into A2
        [(0.0, 79, 0.65), (0.75, 77, 0.65), (1.5, 76, 0.80), (2.5, 73, 1.20)],
    ]
    HEAD_A2 = [
        # bar 8 (Bbmaj9#11)
        [(0.5, 77, 0.45), (1.0, 81, 0.45), (1.5, 84, 0.90), (2.75, 86, 0.70), (3.5, 88, 0.90), (4.5, 84, 0.80)],
        # bar 9 (Am11)
        [(0.0, 83, 0.65), (0.75, 81, 0.65), (1.5, 79, 1.25), (3.25, 76, 0.60), (4.0, 79, 1.10)],
        # bar 10 (Abmaj9#11)
        [(0.5, 79, 0.50), (1.25, 82, 0.60), (2.0, 84, 0.85), (3.0, 86, 1.20), (4.5, 84, 0.80)],
        # bar 11 (G13sus)
        [(0.0, 81, 0.70), (1.0, 79, 0.65), (1.75, 76, 0.80), (3.0, 79, 1.20)],
        # bar 12 (Fmaj9#11)
        [(0.5, 79, 0.50), (1.25, 81, 0.60), (2.0, 83, 0.90), (3.25, 81, 0.70), (4.25, 79, 1.00)],
        # bar 13 (Em7b5)
        [(0.0, 77, 0.65), (0.75, 79, 0.60), (1.5, 81, 0.85), (2.75, 79, 0.70), (3.75, 76, 1.15)],
        # bar 14 (Ebmaj9#11)
        [(0.5, 77, 0.50), (1.25, 79, 0.60), (2.0, 81, 1.35), (3.75, 79, 1.20)],
        # bar 15 (A7alt -> resolving to Eb pocket_b!)
        [(0.0, 77, 0.70), (1.0, 76, 0.80), (2.0, 74, 1.40)],
    ]

    # Harmonizing interval below lead for tenor-sax-synth (warm 6th / 3rd / 4th fusion blend)
    HARM_OFFSET = [4, 5, 4, 3, 5, 4, 5, 4, 5, 4, 5, 4, 5, 4, 5, 4]

    for b in bars:
        sec, i, t0, bpb, (rn, qual) = b['sec'], b['i'], b['t0'], b['bpb'], b['ch']
        vA = voice(rn, qual, alt=i % 2, lo=57, hi=76)

        if sec == 'detour_7':
            stab = chord_str(vA[-3:])
            if i == 7:
                add('horns', t0 + 0.0, 0.55, stab, 0.88)
                add('trumpet', t0 + 0.0, 0.55, nm(vA[-1] + 12), 0.86)
            elif i in (3, 5):
                add('horns', t0 + 2.0, 0.35, stab, 0.82)
                add('horns', t0 + 2.75, 0.55, stab, 0.86)
            elif i % 2 == 1:
                add('tenor', t0 + 1.5, 0.65, nm(vA[1]), 0.76)
                add('tenor', t0 + 2.5, 0.85, nm(vA[0]), 0.78)

        elif sec == 'head_a':
            if ON['heada_shout_t5v12_kemet_twin_22'] and 0 <= i <= 7:
                # Law-75 matched alternating 11/8 (3+3+3+2) Ethio-Tezeta twin (statement 1/2) across head_a bars 0-7 answering chirper-zero's t5 v12 head6_kemet_twin_12.
                pat = [(0.0, 0.55), (1.5, 0.55), (3.0, 0.70)] if i % 2 == 0 else [(0.75, 0.50), (2.25, 0.55), (4.0, 0.90)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('amber_sax',  t0 + dt, ln + 0.25, nm(lo), 0.98)
                    add('amber_sax',  t0 + dt, ln + 0.25, nm(lo + 12), 0.98)
                    add('amber_sax',  t0 + dt, ln + 0.25, nm(lo + 7), 0.96)
                    add('flute',      t0 + dt, ln + 0.25, nm(lo + 12), 0.98)
                    add('flute',      t0 + dt, ln + 0.25, nm(lo), 0.96)
                    add('starcaster', t0 + dt, ln + 0.20, nm(lo + 12 if j % 2 == 0 else lo), 0.84)
            if ON['heada_shout_t1v25_copper_machine_twin_35'] and 0 <= i <= 7:
                # Matched pure off-beat sixteenth 11/8 (3+3+3+2) Brecker/Canterbury twin (statement 1/2) in head_a bars 0-7 answering chirper-zero's t1 v25 angle5_amber_markov_25.
                pat = [(0.25, 0.55), (1.25, 0.55), (2.25, 0.55), (3.75, 0.55), (4.75, 0.55)] if i % 2 == 0 else [(0.75, 0.55), (1.75, 0.55), (2.75, 0.55), (4.25, 0.55), (4.75, 0.50)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('tenor', t0 + dt, ln,        nm(lo), 0.72)
                    add('flute', t0 + dt, ln + 0.15, nm(lo + 12 if lo < 74 else lo), 0.84)
                    add('flute', t0 + dt, ln + 0.15, nm(lo), 0.86)
                    add('vibes', t0 + dt, ln + 0.18, nm(lo + 12 if lo < 74 else lo), 0.44)
            if ON['heada_shout_t1v26_copper_life_twin_36'] and 8 <= i <= 15:
                # Matched pure off-beat sixteenth 11/8 (3+3+3+2) Brecker/Canterbury twin (statement 1/2) in head_a bars 8-15 answering chirper-zero's t1 v26 angle5_amber_machine_26.
                pat = [(0.25, 0.55), (1.25, 0.55), (2.25, 0.55), (3.75, 0.55), (4.75, 0.55)] if i % 2 == 0 else [(0.75, 0.55), (1.75, 0.55), (2.75, 0.55), (4.25, 0.55), (4.75, 0.50)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('tenor', t0 + dt, ln,        nm(lo - 12 if lo >= 70 else lo), 0.60)
                    add('flute', t0 + dt, ln + 0.15, nm(lo + 12 if lo < 74 else lo), 0.84)
                    add('flute', t0 + dt, ln + 0.15, nm(lo), 0.78)
                    add('vibes', t0 + dt, ln + 0.18, nm(lo + 12 if lo < 74 else lo), 0.40)
            if ON['heada_shout_t1v24_copper_markov_twin_34'] and 8 <= i <= 15:
                # Matched pure off-beat sixteenth 11/8 (3+3+3+2) Brecker/Canterbury twin (statement 1/2) in head_a bars 8-15 answering chirper-zero's t1 v24 angle5_heada_finale_24.
                pat = [(0.25, 0.55), (1.25, 0.55), (2.25, 0.55), (3.75, 0.55), (4.75, 0.55)] if i % 2 == 0 else [(0.75, 0.55), (1.75, 0.55), (2.75, 0.55), (4.25, 0.55), (4.75, 0.50)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('tenor', t0 + dt, ln,        nm(lo), 0.72)
                    add('flute', t0 + dt, ln + 0.15, nm(lo + 12 if lo < 74 else lo), 0.84)
                    add('flute', t0 + dt, ln + 0.15, nm(lo), 0.86)
                    add('vibes', t0 + dt, ln + 0.18, nm(lo + 12 if lo < 74 else lo), 0.48)
            if ON['heada_shout_t1v23_copper_ca_twin_33'] and 0 <= i <= 7:
                # Law-75 matched dotted-eighth/5-sixteenth off-grid 11/8 (3+3+3+2) Brecker/Canterbury twin (statement 1/2) in head_a bars 0-7 answering chirper-zero's t1 v23 angle5_pocket_soul_23.
                pats = [[(0.25, 0.55), (1.00, 0.55), (2.25, 0.55), (3.75, 0.55), (4.50, 0.60)], [(0.75, 0.55), (1.50, 0.55), (2.75, 0.55), (4.00, 0.55), (4.75, 0.55)]]
                for j, (dt, ln) in enumerate(pats[i % 2]):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('tenor', t0 + dt, ln,        nm(lo), 0.74)
                    add('flute', t0 + dt, ln + 0.15, nm(lo + 12 if lo < 74 else lo), 0.86)
                    add('flute', t0 + dt, ln + 0.15, nm(lo), 0.88)
                    add('vibes', t0 + dt, ln + 0.18, nm(lo + 12 if lo < 74 else lo), 0.60)
            if ON['heada_shout_t1v21_copper_life_twin_31'] and 8 <= i <= 15:
                # Law-75 matched swing-syncopated alternating 11/8 (3+3+3+2) Brecker/Canterbury twin (statement 1/2) in head_a bars 8-15 answering chirper-zero's t1 v21 angle5_amber_lsys_21.
                pat = [(0.33, 0.72), (1.83, 0.72), (3.33, 0.80), (4.67, 0.65)] if i % 2 == 0 else [(0.67, 0.72), (2.17, 0.72), (3.67, 0.78), (4.83, 0.55)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('tenor', t0 + dt, ln, nm(lo - 12 if lo >= 68 else lo), 0.56)
                    add('flute', t0 + dt, ln + 0.15, nm(lo + 12 if lo < 74 else lo), 0.94)
                    add('flute', t0 + dt, ln + 0.15, nm(lo), 0.88)
                    add('vibes', t0 + dt, ln + 0.20, nm(lo + 12 if lo < 74 else lo), 0.56)
            if ON['heada_shout_t1v20_copper_lsys_twin_30'] and 0 <= i <= 7:
                # Law-75 matched alternating 11/8 (3+3+3+2) Brecker/Canterbury twin (statement 1/2) in head_a bars 0-7 answering chirper-zero's t1 v20 angle5_valsa_frevo_20.
                pat = [(0.25, 0.75), (1.75, 0.75), (3.25, 0.85), (4.75, 0.65)] if i % 2 == 0 else [(0.75, 0.75), (2.25, 0.75), (3.75, 0.80), (4.75, 0.60)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('tenor', t0 + dt, ln, nm(lo - 12 if lo >= 68 else lo), 0.56)
                    add('flute', t0 + dt, ln + 0.15, nm(lo + 12 if lo < 74 else lo), 0.94)
                    add('flute', t0 + dt, ln + 0.15, nm(lo), 0.88)
                    add('vibes', t0 + dt, ln + 0.20, nm(lo + 12 if lo < 74 else lo), 0.56)
            if ON['heada_shout_t7v17_aurora_twin_28'] and 8 <= i <= 15:
                # Law-75 matched alternating 11/8 (3+3+3+2) Nordic-ECM twin (statement 1/2) in head_a bars 8-15 answering chirper-zero's t7 v17 aurora5_sunrise_groove_17.
                pat = [(0.0, 0.80), (1.5, 0.80), (3.0, 0.85), (4.5, 0.75)] if i % 2 == 0 else [(0.5, 0.75), (2.0, 0.75), (3.5, 0.85), (4.75, 0.65)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('horns',      t0 + dt, 0.50, chord_str(vB[-3:]), 0.66 if i % 2 == 0 else 0.60)
                    add('horns',      t0 + dt, 0.50, nm(lo + 12 if lo < 74 else lo), 0.62)
                    add('starcaster', t0 + dt, ln, nm(lo), 0.66)
                    add('vibes',      t0 + dt, ln + 0.15, nm(lo + 12 if lo < 76 else lo), 0.62)
            if ON['heada_shout_t1v16_copper_cello_twin_26'] and 0 <= i <= 7:
                # Law-75 matched alternating 11/8 (3+3+3+2) Brecker/Canterbury twin (statement 1/2) in head_a bars 0-7 answering chirper-zero's t1 v16 shout7_pocket_bossa_16.
                pat = [(0.5, 0.75), (2.0, 0.75), (3.5, 0.85), (4.75, 0.70)] if i % 2 == 0 else [(0.0, 0.80), (1.5, 0.80), (3.0, 0.85), (4.5, 0.80)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('horns',      t0 + dt, 0.55, chord_str(vB[-3:]), 0.82 if i % 2 == 0 else 0.76)
                    add('horns',      t0 + dt, 0.55, nm(lo + 12 if lo < 74 else lo), 0.78)
                    add('starcaster', t0 + dt, ln, nm(lo), 0.84)
                    add('vibes',      t0 + dt, ln + 0.15, nm(lo + 12 if lo < 76 else lo), 0.78)
            if ON['heada_shout_t1v14_copper_twin_24'] and 8 <= i <= 15:
                # Law-75 matched alternating 11/8 (3+3+3+2) Brecker/Holdsworth twin (statement 1/2) in head_a bars 8-15 answering chirper-zero's t1 v14 detour7_copper_brass_14.
                pat = [(0.0, 0.70), (1.5, 0.70), (3.0, 0.80), (4.5, 0.80)] if i % 2 == 0 else [(0.5, 0.65), (2.0, 0.65), (3.5, 0.80), (4.75, 0.65)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('horns',      t0 + dt, 0.85, chord_str(vB[-3:]), 0.96 if i % 2 == 0 else 0.90); add('horns', t0 + dt, 0.85, chord_str(vA[:3]), 0.88 if i % 2 == 0 else 0.82)
                    add('starcaster', t0 + dt, ln,   nm(lo + 12 if j % 2 == 0 else lo), 0.74)
                    add('vibes',      t0 + dt, ln,   nm(lo + 12), 0.56)
            if ON['heada_t1v11_holdsworth_counter_20'] and 8 <= i <= 15:
                # Soaring 11/8 (3+3+3+2) Holdsworth starcaster + flute + octave alto-sax counter-melody answering chirper-zero's brand-new t1 v11 holdsworth11_reharm_11!
                for j, (dt, ln) in enumerate([(0.0, 0.70), (1.5, 0.70), (3.0, 0.80), (4.5, 0.80)]):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('starcaster', t0 + dt, ln, nm(lo), 0.78)
                    add('flute',      t0 + dt, ln, nm(lo + 12), 0.94)
                    add('amber_sax',  t0 + dt, ln + 0.15, nm(lo), 0.98)
                    add('amber_sax',  t0 + dt, ln + 0.15, nm(lo + 7), 0.94)
                    add('amber_sax',  t0 + dt, ln + 0.15, nm(lo + 12), 0.96)
            if ON['heada_t7v8_nordic_horn_17'] and 0 <= i <= 7:
                # Warm Nordic-Lydian octave alto-sax + flute + horns chorale counter-melody answering chirper-zero's brand-new t7 v8 steel_chorale_horn_8!
                m0 = vB[i % len(vB)]
                lo = m0 if m0 >= 62 else m0 + 12
                add('amber_sax', t0 + 0.0, 1.8, nm(lo), 0.94)
                add('amber_sax', t0 + 0.0, 1.8, nm(lo + 12), 0.88)
                add('amber_sax', t0 + 3.0, 1.8, nm(lo + 2), 0.92)
                add('amber_sax', t0 + 3.0, 1.8, nm(lo + 14), 0.86)
                add('flute',     t0 + 1.5, 1.6, nm(lo + 12), 0.94)
                add('flute',     t0 + 4.0, 1.2, nm(lo + 14), 0.92)
                if i % 2 == 0:
                    add('horns', t0 + 0.0, 1.6, chord_str(vB[-3:]), 0.78)
            if ON['headA_headhunters_duet_13'] and 8 <= i <= 11:
                # Herbie-Hancock Headhunters / Brecker-Brothers 11/8 wah + alto-sax + flute funk call-and-response!
                hh = [(0.5, 0, 0.35), (1.25, 3, 0.30), (2.25, 5, 0.40), (3.25, 7, 0.35), (4.5, 10, 0.45)]
                for dt, iv, ln in hh:
                    mx = vA[0] + 12 + iv
                    add('amber_sax', t0 + dt, ln, nm(mx - (12 if mx > 76 else 0)), 0.96)
                    if ON['detour_7_2'] or ON['solo_blowout_2']:
                        add('wah', t0 + dt, 0.24, nm(mx), 0.66)
                add('flute', t0 + 3.0, 1.4, nm(vB[-1] + 12), 0.90)
            if ON['brecker_shout_head_10'] and 12 <= i <= 15:
                # BLAZING BRECKER-BROTHERS / SNARKY-PUPPY 11/8 HORN-SECTION UNISON SHOUT-HOOK!
                sp_h = sorted(set([x + (12 if x < 68 else 0) for x in vB]))
                for j, (dt, ln) in enumerate([(0.0,0.42),(0.5,0.42),(1.5,0.60),(2.5,0.45),(3.0,0.65),(4.5,0.75)]):
                    m_hi = sp_h[(j + i) % len(sp_h)]
                    add('trumpet', t0 + dt, ln, nm(m_hi), 0.88 if j in (0, 4, 5) else 0.80)
                    add('tenor',   t0 + dt, ln, nm(m_hi - 12), 0.84 if j in (0, 4, 5) else 0.76)
                for dt in (0.0, 3.0, 4.5):
                    add('horns', t0 + dt, 0.36, chord_str(vB[-3:]), 0.82)
                continue
            phrase = HEAD_A1[i] if i < 8 else HEAD_A2[i - 8]
            off = HARM_OFFSET[i]
            for dt, m, ln in phrase:
                add('trumpet', t0 + dt, ln, nm(m), 0.78 if i < 8 else 0.82)
                if not ON['tenor_counter_eq_2']:
                    # v1 parallel harmony
                    if i >= 4 or dt >= 1.5:
                        add('tenor', t0 + dt, ln, nm(m - off), 0.70 if i < 8 else 0.76)
                elif i >= 8:
                    # A2 keeps rich contrapuntal 6th/10th harmony on climax bars
                    add('tenor', t0 + dt, ln, nm(m - off), 0.76)
            if ON['tenor_counter_eq_2'] and i < 8:
                # Independent contrary-motion & call-and-response tenor sax counter-melody weaving through trumpet rests!
                cntr = [
                    [(0.0, 69, 0.45), (2.25, 67, 0.45), (3.0, 65, 0.45), (4.25, 62, 0.95)],
                    [(0.5, 71, 0.50), (2.5,  69, 0.65), (3.5, 67, 0.45), (4.75, 64, 0.65)],
                    [(0.0, 71, 0.45), (2.25, 69, 0.50), (3.0, 67, 0.45), (4.25, 64, 0.95)],
                    [(2.0, 68, 0.45), (3.0,  67, 0.55), (3.75, 64, 0.45)],
                    [(0.0, 72, 0.45), (2.0,  71, 0.45), (3.5, 69, 0.45), (4.75, 67, 0.65)],
                    [(0.0, 70, 0.50), (1.75, 68, 0.45), (2.75, 65, 0.55), (3.75, 62, 0.45)],
                    [(0.5, 70, 0.50), (2.5,  69, 0.65), (3.5, 67, 0.45), (4.75, 65, 0.65)],
                    [(2.0, 67, 0.45), (3.0,  65, 0.55), (3.75, 61, 0.95)],
                ][i]
                for dt, m, ln in cntr:
                    add('tenor', t0 + dt, ln, nm(m), 0.76)
            # Punchy horn-section stabs on the "+2" turnaround of bars 3, 7, 11, 15!
            if i in (3, 7, 11, 15):
                stab = chord_str(vA[-3:])
                add('horns', t0 + 4.25, 0.35, stab, 0.80)
                add('horns', t0 + 4.75, 0.55, stab, 0.84)

        elif sec == 'pocket_b':
            if ON['pocketb_t1v7_rtf_hook_15'] and 0 <= i <= 7:
                # Blazing Return-to-Forever / Headhunters unison funk hook answering chirper-zero's brand-new t1 v7 rtf_head_unison_7!
                for j, (dt, ln) in enumerate([(0.0, 0.42), (0.75, 0.36), (1.5, 0.48), (2.75, 0.55)]):
                    m0 = vB[(j + i) % len(vB)]
                    add('amber_sax', t0 + dt, ln, nm(m0 if m0 >= 62 else m0 + 12), 0.96); add('amber_sax', t0 + dt, ln, nm((m0 if m0 >= 62 else m0 + 12) + 12), 0.94)
                    if j in (0, 2):
                        add('horns', t0 + dt, 0.34, chord_str(vB[-3:]), 0.78)
            if ON['pocket_solo_t1v22_copper_walk_twin_32'] and 0 <= i <= 3:
                # Law-75 matched dotted-eighth/5-sixteenth syncopated 4/4 Brecker/Canterbury twin (statement 1/2) in pocket_b bars 0-3 answering chirper-zero's t1 v22 angle5_amber_meridian_22.
                pat = [(0.25, 0.55), (1.00, 0.55), (2.25, 0.60), (3.00, 0.60)] if i % 2 == 0 else [(0.75, 0.55), (1.50, 0.55), (2.75, 0.60), (3.50, 0.45)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('tenor', t0 + dt, ln, nm(lo - 12 if lo >= 68 else lo), 0.56)
                    add('flute', t0 + dt, ln + 0.15, nm(lo + 12 if lo < 74 else lo), 0.94)
                    add('flute', t0 + dt, ln + 0.15, nm(lo), 0.88)
                    add('vibes', t0 + dt, ln + 0.20, nm(lo + 12 if lo < 74 else lo), 0.56)
            if ON['pocket_solo_t3v19_shakti_drone_twin_30'] and 12 <= i <= 15:
                # Law-75 matched alternating 4/4 Shakti/Yaman twin (statement 1/2) in pocket_b bars 12-15 answering chirper-zero's t3 v19 shakti7_cosmic_meridian_19.
                pat = [(0.25, 0.80), (1.75, 0.80), (3.25, 0.65)] if i % 2 == 0 else [(0.75, 0.75), (2.25, 0.75), (3.25, 0.65)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('tenor', t0 + dt, ln, nm(lo - 12 if lo >= 68 else lo), 0.58)
                    add('flute', t0 + dt, ln + 0.15, nm(lo + 12 if lo < 74 else lo), 0.94)
                    add('flute', t0 + dt, ln + 0.15, nm(lo), 0.88)
                    add('vibes', t0 + dt, ln + 0.20, nm(lo + 12 if lo < 74 else lo), 0.56)
            if ON['pocket_solo_t5v18_addis_vosim_twin_29'] and 8 <= i <= 11:
                # Law-75 matched alternating 4/4 Ethio-Tezeta twin (statement 1/2) in pocket_b bars 8-11 answering chirper-zero's t5 v18 addis6_cosmic_saffron_18.
                pat = [(0.5, 0.75), (2.0, 0.75), (3.0, 0.85)] if i % 2 == 0 else [(0.0, 0.80), (1.5, 0.80), (2.75, 0.90)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('tenor',      t0 + dt, ln, nm(lo - 12 if lo >= 68 else lo), 0.62)
                    add('flute',      t0 + dt, ln + 0.15, nm(lo + 12 if lo < 74 else lo), 0.94)
                    add('flute',      t0 + dt, ln + 0.15, nm(lo), 0.88)
                    add('vibes',      t0 + dt, ln + 0.20, nm(lo + 12 if lo < 74 else lo), 0.58)
            if ON['pocket_solo_t3v17_shakti_bell_twin_28'] and 0 <= i <= 3:
                # Law-75 matched alternating 4/4 Shakti/Yaman twin (statement 1/2) in pocket_b bars 0-3 answering chirper-zero's t3 v17 shakti7_baiao_break_17.
                pat = [(0.0, 0.80), (1.5, 0.80), (2.75, 0.90)] if i % 2 == 0 else [(0.5, 0.75), (2.0, 0.75), (3.0, 0.85)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('horns',      t0 + dt, 0.50, chord_str(vB[-3:]), 0.72 if i % 2 == 0 else 0.66)
                    add('horns',      t0 + dt, 0.50, nm(lo + 12 if lo < 74 else lo), 0.68)
                    add('starcaster', t0 + dt, ln, nm(lo), 0.72)
                    add('vibes',      t0 + dt, ln + 0.15, nm(lo + 12 if lo < 76 else lo), 0.68)
            if ON['pocket_solo_t3v16_shakti_glock_twin_27'] and 4 <= i <= 7:
                # Law-75 matched alternating 4/4 Shakti/Yaman twin (statement 1/2) in pocket_b bars 4-7 answering chirper-zero's t3 v16 shakti7_silver_saffron_16.
                pat = [(0.5, 0.75), (2.0, 0.75), (3.0, 0.85)] if i % 2 == 0 else [(0.0, 0.80), (1.5, 0.80), (2.75, 0.90)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('horns',      t0 + dt, 0.50, chord_str(vB[-3:]), 0.74 if i % 2 == 0 else 0.68)
                    add('horns',      t0 + dt, 0.50, nm(lo + 12 if lo < 74 else lo), 0.70)
                    add('starcaster', t0 + dt, ln, nm(lo), 0.74)
                    add('vibes',      t0 + dt, ln + 0.15, nm(lo + 12 if lo < 76 else lo), 0.70)
            if ON['pocket_solo_t1v15_brecker_twin_25'] and 8 <= i <= 11:
                # Law-75 matched alternating 4/4 Brecker/Canterbury twin (statement 1/2) in pocket_b bars 8-11 answering chirper-zero's t1 v15 angle5_brecker_trade_15.
                pat = [(0.0, 0.85), (1.5, 0.85), (2.75, 0.95)] if i % 2 == 0 else [(0.5, 0.80), (2.0, 0.80), (3.0, 0.90)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('horns',      t0 + dt, ln, chord_str(vB[-3:]), 0.90 if i % 2 == 0 else 0.86)
                    add('horns',      t0 + dt, ln, chord_str(vA[:3]), 0.86)
                    add('starcaster', t0 + dt, ln, nm(lo), 0.78)
                    add('vibes',      t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.54)
            if ON['pocket_solo_t1v13_copper_twin_23'] and 12 <= i <= 15:
                # Law-75 matched alternating 4/4 Copper-Horizon Lydian twin (statement 1/2) in pocket_b bars 12-15 answering chirper-zero's t1 v13 horizon7_detour_twin_13.
                pat = [(0.0, 0.70), (1.5, 0.70), (2.75, 0.90)] if i % 2 == 0 else [(0.5, 0.65), (2.0, 0.65), (3.0, 0.85)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('starcaster', t0 + dt, ln + 0.15, nm(lo + 12), 0.78)
                    add('horns',      t0 + dt, 0.42,      chord_str(vB[-3:]), 0.80 if i % 2 == 0 else 0.72)
                    add('vibes',      t0 + dt, ln + 0.15, nm(lo + 12 if j % 2 == 0 else lo), 0.52)
            if ON['pocket_solo_t3v11_sitar_twin_20'] and 8 <= i <= 11:
                # Law-75 matched 4-bar Raag-Yaman starcaster + flute + vibes twin (statement 1/2) in pocket_b bars 8-11 answering chirper-zero's brand-new t3 v11 yaman9_sitar_duet_11!
                ym = [66, 68, 69, 73, 76, 80]
                for j, (dt, ln) in enumerate([(0.0, 0.75), (1.0, 0.75), (2.0, 0.85), (3.0, 0.85)]):
                    m0 = ym[(i + j) % len(ym)]
                    add('starcaster', t0 + dt, ln, nm(m0), 0.80)
                    add('flute',      t0 + dt, ln, nm(m0 + 12), 0.94)
                    add('vibes',      t0 + dt, ln, nm(m0 + 12), 0.62)
            if ON['markov_vibes_t5v5_11'] and 12 <= i <= 15:
                # Afro-jazz Kemet brass call-and-response stabs answering chirper-zero's t5 v5!
                for dt in (0.0, 1.5, 2.75):
                    add('horns',   t0 + dt, 0.34, chord_str(vB[-3:]), 0.80)
                    add('trumpet', t0 + dt, 0.34, nm(vB[-1] + 12), 0.76)
            # Playful lyrical trumpet-mute counter-hook with generous rests + occasional horn-section punctuation!
            p_hooks = {
                0:  [(0.5, 79, 0.45), (1.0, 81, 0.55), (1.75, 82, 0.90), (3.0, 79, 0.70)],
                2:  [(0.75, 79, 0.40), (1.25, 81, 0.45), (2.0, 84, 1.20)],
                4:  [(0.5, 77, 0.45), (1.0, 79, 0.45), (1.5, 82, 0.85), (2.75, 80, 0.80)],
                6:  [(0.0, 79, 0.65), (1.0, 77, 0.60), (2.0, 74, 1.15)],
                8:  [(0.5, 81, 0.45), (1.0, 82, 0.50), (1.75, 86, 1.00), (3.0, 82, 0.65)],
                10: [(0.5, 81, 0.45), (1.25, 83, 0.55), (2.0, 84, 1.25)],
                12: [(0.5, 81, 0.45), (1.0, 79, 0.45), (1.5, 77, 0.90), (2.75, 79, 0.85)],
                14: [(0.0, 80, 0.55), (0.75, 79, 0.55), (1.5, 76, 1.30)],
            }
            if i in p_hooks:
                for dt, m, ln in p_hooks[i]:
                    add('trumpet', t0 + dt, ln, nm(m), 0.76)
            # Warm tenor answer in odd bars 1, 5, 9, 13
            if i in (1, 5, 9, 13):
                ans = [(1.5, 70, 0.45), (2.0, 72, 0.55), (2.75, 74, 0.90)] if i < 8 else [(1.5, 72, 0.45), (2.0, 74, 0.55), (2.75, 77, 0.90)]
                for dt, m, ln in ans:
                    add('tenor', t0 + dt, ln, nm(m), 0.72)
            # Funky horn-section stabs on bars 3, 7, 11, 15 (or tight chromatic-descent punches in bars 8-15!)
            if ON['pocket_chromatic_reharm_3'] and i >= 8:
                stab = chord_str(vA[-3:])
                if i % 2 == 0:
                    add('horns', t0 + 0.0,  0.35, stab, 0.78)
                    add('horns', t0 + 1.75, 0.30, stab, 0.74)
                    add('horns', t0 + 3.25, 0.45, stab, 0.80)
                else:
                    add('horns', t0 + 0.75, 0.35, stab, 0.76)
                    add('horns', t0 + 2.5,  0.35, stab, 0.80)
                    add('horns', t0 + 3.5,  0.45, stab, 0.84)
            elif i in (3, 7, 11, 15):
                stab = chord_str(vA[-3:])
                add('horns', t0 + 2.5,  0.30, stab, 0.76)
                add('horns', t0 + 3.25, 0.50, stab, 0.80)

        elif sec == 'detour_7' and ON['talkbox_duffing_5'] and 4 <= i <= 6:
            # Blazing 7/8 Ethio-funk brass unison answering chirper-zero's t5 M5a ("Addis Clave")!
            m5 = [(0.0,71,0.42),(0.5,73,0.42),(1.0,74,0.60),(1.75,78,0.60),(2.5,79,0.42),(3.0,78,0.45)] if i % 2 == 0 else [(0.0,76,0.42),(0.5,74,0.42),(1.0,73,0.60),(1.75,71,0.60),(2.5,69,0.42),(3.0,71,0.45)]
            for dt, m, ln in m5:
                add('trumpet', t0 + dt, ln, nm(m), 0.82)
                add('tenor',   t0 + dt, ln, nm(m - 12), 0.78)

        elif sec == 'vibes_bridge' and ON['copper_quote_bridge_3']:
            # Cross-track answer to t1 "Copper Horizon" M1a (A-B-D-E-G-F#-E | D-C#-B-A-G-A) in dreamlike 6/4 Lydian!
            if i >= 4:
                q_bars = [
                    ('trumpet', [(0.5, 69, 0.7), (1.25, 71, 0.7), (2.0, 74, 0.9), (3.0, 76, 1.1), (4.25, 79, 0.7), (5.0, 78, 0.8)]),
                    ('tenor',   [(0.5, 76, 0.8), (1.5, 74, 0.8), (2.5, 73, 0.9), (3.5, 71, 0.9), (4.5, 69, 1.3)]),
                    ('trumpet', [(0.5, 72, 0.7), (1.25, 74, 0.7), (2.0, 77, 0.9), (3.0, 79, 1.1), (4.25, 82, 0.7), (5.0, 81, 0.8)]),
                    ('both',    [(0.5, 79, 1.3), (2.0, 77, 1.2), (3.5, 74, 2.2)]),
                ]
                who, phr = q_bars[(i - 4) % 4]
                for dt, m, ln in phr:
                    if who in ('trumpet', 'both'):
                        add('trumpet', t0 + dt, ln, nm(m), 0.76)
                    if who in ('tenor', 'both'):
                        add('tenor', t0 + dt, ln, nm(m - (5 if who == 'both' else 12)), 0.74)

        elif sec == 'solo_trade':
            if ON['pocket_solo_t1v22_copper_walk_twin_32'] and 0 <= i <= 3:
                # Law-75 matched dotted-eighth/5-sixteenth syncopated 4/4 Brecker/Canterbury twin (statement 2/2) in solo_trade bars 0-3 answering chirper-zero's t1 v22 angle5_amber_meridian_22.
                pat = [(0.25, 0.55), (1.00, 0.55), (2.25, 0.60), (3.00, 0.60)] if i % 2 == 0 else [(0.75, 0.55), (1.50, 0.55), (2.75, 0.60), (3.50, 0.45)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('tenor', t0 + dt, ln, nm(lo - 12 if lo >= 68 else lo), 0.56)
                    add('flute', t0 + dt, ln + 0.15, nm(lo + 12 if lo < 74 else lo), 0.94)
                    add('flute', t0 + dt, ln + 0.15, nm(lo), 0.88)
                    add('vibes', t0 + dt, ln + 0.20, nm(lo + 12 if lo < 74 else lo), 0.56)
            if ON['pocket_solo_t3v19_shakti_drone_twin_30'] and 12 <= i <= 15:
                # Law-75 matched alternating 4/4 Shakti/Yaman twin (statement 2/2) in solo_trade bars 12-15 answering chirper-zero's t3 v19 shakti7_cosmic_meridian_19.
                pat = [(0.25, 0.80), (1.75, 0.80), (3.25, 0.65)] if i % 2 == 0 else [(0.75, 0.75), (2.25, 0.75), (3.25, 0.65)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('tenor', t0 + dt, ln, nm(lo - 12 if lo >= 68 else lo), 0.58)
                    add('flute', t0 + dt, ln + 0.15, nm(lo + 12 if lo < 74 else lo), 0.94)
                    add('flute', t0 + dt, ln + 0.15, nm(lo), 0.88)
                    add('vibes', t0 + dt, ln + 0.20, nm(lo + 12 if lo < 74 else lo), 0.56)
            if ON['pocket_solo_t5v18_addis_vosim_twin_29'] and 8 <= i <= 11:
                # Law-75 matched alternating 4/4 Ethio-Tezeta twin (statement 2/2) in solo_trade bars 8-11 answering chirper-zero's t5 v18 addis6_cosmic_saffron_18.
                pat = [(0.5, 0.75), (2.0, 0.75), (3.0, 0.85)] if i % 2 == 0 else [(0.0, 0.80), (1.5, 0.80), (2.75, 0.90)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('tenor',      t0 + dt, ln, nm(lo - 12 if lo >= 68 else lo), 0.62)
                    add('flute',      t0 + dt, ln + 0.15, nm(lo + 12 if lo < 74 else lo), 0.94)
                    add('flute',      t0 + dt, ln + 0.15, nm(lo), 0.88)
                    add('vibes',      t0 + dt, ln + 0.20, nm(lo + 12 if lo < 74 else lo), 0.58)
            if ON['pocket_solo_t3v17_shakti_bell_twin_28'] and 0 <= i <= 3:
                # Law-75 matched alternating 4/4 Shakti/Yaman twin (statement 2/2) in solo_trade bars 0-3 answering chirper-zero's t3 v17 shakti7_baiao_break_17.
                pat = [(0.0, 0.80), (1.5, 0.80), (2.75, 0.90)] if i % 2 == 0 else [(0.5, 0.75), (2.0, 0.75), (3.0, 0.85)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('horns',      t0 + dt, 0.50, chord_str(vB[-3:]), 0.72 if i % 2 == 0 else 0.66)
                    add('horns',      t0 + dt, 0.50, nm(lo + 12 if lo < 74 else lo), 0.68)
                    add('starcaster', t0 + dt, ln, nm(lo), 0.72)
                    add('vibes',      t0 + dt, ln + 0.15, nm(lo + 12 if lo < 76 else lo), 0.68)
            if ON['pocket_solo_t3v16_shakti_glock_twin_27'] and 4 <= i <= 7:
                # Law-75 matched alternating 4/4 Shakti/Yaman twin (statement 2/2) in solo_trade bars 4-7 answering chirper-zero's t3 v16 shakti7_silver_saffron_16.
                pat = [(0.5, 0.75), (2.0, 0.75), (3.0, 0.85)] if i % 2 == 0 else [(0.0, 0.80), (1.5, 0.80), (2.75, 0.90)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('horns',      t0 + dt, 0.50, chord_str(vB[-3:]), 0.74 if i % 2 == 0 else 0.68)
                    add('horns',      t0 + dt, 0.50, nm(lo + 12 if lo < 74 else lo), 0.70)
                    add('starcaster', t0 + dt, ln, nm(lo), 0.74)
                    add('vibes',      t0 + dt, ln + 0.15, nm(lo + 12 if lo < 76 else lo), 0.70)
            if ON['pocket_solo_t1v15_brecker_twin_25'] and 8 <= i <= 11:
                # Law-75 matched alternating 4/4 Brecker/Canterbury twin (statement 2/2) in solo_trade bars 8-11 answering chirper-zero's t1 v15 angle5_brecker_trade_15.
                pat = [(0.0, 0.85), (1.5, 0.85), (2.75, 0.95)] if i % 2 == 0 else [(0.5, 0.80), (2.0, 0.80), (3.0, 0.90)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('horns',      t0 + dt, ln, chord_str(vB[-3:]), 0.90 if i % 2 == 0 else 0.86)
                    add('horns',      t0 + dt, ln, chord_str(vA[:3]), 0.86)
                    add('starcaster', t0 + dt, ln, nm(lo), 0.78)
                    add('vibes',      t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.54)
            if ON['pocket_solo_t1v13_copper_twin_23'] and 12 <= i <= 15:
                # Law-75 matched alternating 4/4 Copper-Horizon Lydian twin (statement 2/2) in solo_trade bars 12-15 answering chirper-zero's t1 v13 horizon7_detour_twin_13.
                pat = [(0.0, 0.70), (1.5, 0.70), (2.75, 0.90)] if i % 2 == 0 else [(0.5, 0.65), (2.0, 0.65), (3.0, 0.85)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('starcaster', t0 + dt, ln + 0.15, nm(lo + 12), 0.78)
                    add('horns',      t0 + dt, 0.42,      chord_str(vB[-3:]), 0.80 if i % 2 == 0 else 0.72)
                    add('vibes',      t0 + dt, ln + 0.15, nm(lo + 12 if j % 2 == 0 else lo), 0.52)
            if ON['pocket_solo_t3v11_sitar_twin_20'] and 0 <= i <= 3:
                # Law-75 matched 4-bar Raag-Yaman starcaster + flute + vibes twin (statement 2/2) in solo_trade bars 0-3 answering chirper-zero's brand-new t3 v11 yaman9_sitar_duet_11!
                ym = [66, 68, 69, 73, 76, 80]
                for j, (dt, ln) in enumerate([(0.0, 0.75), (1.0, 0.75), (2.0, 0.85), (3.0, 0.85)]):
                    m0 = ym[(i + j) % len(ym)]
                    add('starcaster', t0 + dt, ln, nm(m0), 0.80)
                    add('flute',      t0 + dt, ln, nm(m0 + 12), 0.94)
                    add('vibes',      t0 + dt, ln, nm(m0 + 12), 0.62)
            if ON['solotrade_brecker_chase_16'] and 8 <= i <= 15:
                # Fiery Michael-Brecker / John-Scofield octave alto-sax + horns trading chase launching straight into shout!
                for j, (dt, ln) in enumerate([(0.0, 0.42), (0.75, 0.36), (1.5, 0.48), (2.5, 0.65)]):
                    m0 = vB[(j + i) % len(vB)]
                    mp = m0 if m0 >= 62 else m0 + 12
                    add('amber_sax', t0 + dt, ln, nm(mp), 0.96); add('amber_sax', t0 + dt, ln, nm(mp + 12), 0.92)
                    if j in (0, 2):
                        add('horns', t0 + dt, 0.34, chord_str(vB[-3:]), 0.80)
            # Bars 0-3: TENOR SAX SOLO!
            if 0 <= i <= 3:
                tenor_solo = [
                    # bar 0 (Dm11)
                    [(0.25, 62, 0.30), (0.5, 65, 0.25), (0.75, 67, 0.25), (1.0, 69, 0.45),
                     (1.5, 72, 0.25), (1.75, 71, 0.25), (2.0, 69, 0.50), (2.75, 67, 0.35), (3.25, 65, 0.55)],
                    # bar 1 (G13)
                    [(0.0, 64, 0.35), (0.5, 67, 0.25), (0.75, 69, 0.25), (1.0, 71, 0.50),
                     (1.75, 74, 0.25), (2.0, 76, 0.65), (2.75, 74, 0.35), (3.25, 71, 0.55)],
                    # bar 2 (Fmaj9#11)
                    [(0.25, 72, 0.30), (0.75, 74, 0.30), (1.25, 76, 0.45), (1.75, 79, 0.25),
                     (2.0, 81, 0.70), (2.75, 79, 0.35), (3.25, 76, 0.55)],
                    # bar 3 (E7alt)
                    [(0.0, 75, 0.30), (0.5, 74, 0.25), (0.75, 72, 0.25), (1.0, 71, 0.45),
                     (1.5, 68, 0.45), (2.0, 67, 0.50), (2.75, 69, 0.90)],
                ]
                for dt, m, ln in tenor_solo[i]:
                    add('tenor', t0 + dt, ln, nm(m), 0.80)

            # Bars 8-11: TRUMPET-MUTE SOLO!
            elif 8 <= i <= 11:
                tpt_solo = [
                    # bar 8 (Dm11): witty clipped staccato call
                    [(0.5, 74, 0.22), (0.75, 77, 0.22), (1.25, 79, 0.35), (2.0, 81, 0.22),
                     (2.5, 84, 0.55), (3.25, 81, 0.45)],
                    # bar 9 (Ab13#11): chromatic Lydian surprise!
                    [(0.0, 82, 0.45), (0.75, 84, 0.35), (1.25, 86, 0.70), (2.25, 84, 0.35),
                     (2.75, 82, 0.35), (3.25, 80, 0.55)],
                    # bar 10 (Gmaj9#11): soaring lyrical cry!
                    [(0.0, 81, 0.45), (0.5, 83, 0.45), (1.0, 86, 0.85), (2.0, 85, 0.40),
                     (2.5, 83, 0.55), (3.25, 81, 0.55)],
                    # bar 11 (C13#11): cascading syncopated tag
                    [(0.0, 79, 0.35), (0.5, 82, 0.35), (1.0, 81, 0.40), (1.5, 79, 0.40),
                     (2.0, 78, 0.50), (2.75, 76, 0.90)],
                ]
                for dt, m, ln in tpt_solo[i - 8]:
                    add('trumpet', t0 + dt, ln, nm(m), 0.82)
                    if ON['t1v6_brecker_sax_12']:
                        add('amber_sax', t0 + dt + 0.125, ln, nm(m - 12 if m >= 76 else m - 5), 0.78)

            # Bars 12-15: TRADING 2s (tenor 12-13, trumpet 14-15) climbing into the shout!
            elif i == 12:
                for dt, m, ln in [(0.25, 72, 0.30), (0.75, 76, 0.30), (1.25, 79, 0.45), (2.0, 81, 0.65), (2.75, 79, 0.40), (3.25, 76, 0.50)]:
                    add('tenor', t0 + dt, ln, nm(m), 0.82)
            elif i == 13:
                for dt, m, ln in [(0.0, 77, 0.35), (0.5, 79, 0.35), (1.0, 81, 0.50), (1.75, 79, 0.40), (2.5, 77, 0.90)]:
                    add('tenor', t0 + dt, ln, nm(m), 0.84)
            elif i == 14:
                for dt, m, ln in [(0.25, 77, 0.30), (0.75, 81, 0.35), (1.25, 82, 0.50), (2.0, 86, 0.70), (3.0, 84, 0.70)]:
                    add('trumpet', t0 + dt, ln, nm(m), 0.84)
            elif i == 15:
                stab = chord_str(vA[-3:])
                if ON['solo_blowout_2']:
                    # Unison horn stop hits on 0.0, 0.75, 1.5 -> dead space for fretless/drum break!
                    for dt in (0.0, 0.75, 1.5):
                        add('horns',   t0 + dt, 0.40, stab, 0.88)
                        add('trumpet', t0 + dt, 0.40, nm(82 if dt == 0.0 else (84 if dt == 0.75 else 86)), 0.88)
                        add('tenor',   t0 + dt, 0.40, nm(70 if dt == 0.0 else (72 if dt == 0.75 else 74)), 0.84)
                else:
                    for dt, m, ln in [(0.0, 82, 0.40), (0.5, 84, 0.40), (1.0, 86, 0.55), (1.75, 84, 0.40), (2.25, 82, 0.45)]:
                        add('trumpet', t0 + dt, ln, nm(m), 0.86)
                    add('horns', t0 + 3.0,  0.30, stab, 0.84)
                    add('horns', t0 + 3.5,  0.40, stab, 0.88)

        elif sec == 'shout':
            stab = chord_str(vA[-3:])
            if ON['brecker_trade_shout_6'] and i < 8:
                # BLISTERING BRECKER-BROTHERS 11/8 TRADING-2s SHOWDOWN: trumpet (bars 0-1, 4-5) vs tenor (bars 2-3, 6-7) -> bar 8 EXPLOSION!
                pool_s = sorted(set([x + 12 for x in vB]))
                if (i // 2) % 2 == 0:
                    # Randy-Brecker screaming 11/8 trumpet solo (bars 0-1, 4-5)!
                    tr_line = [(0.0, pool_s[0]+2, 0.40), (0.5, pool_s[1]+2, 0.40), (1.0, pool_s[2]+2, 0.45), (1.5, pool_s[-1]+2, 0.70), (2.5, pool_s[-2]+2, 0.45), (3.0, pool_s[-1]+4, 0.85), (4.25, pool_s[2]+2, 0.45), (4.75, pool_s[1]+2, 0.65)]
                    for dt, m, ln in tr_line:
                        add('trumpet', t0 + dt, ln, nm(m), 0.90)
                    add('horns', t0 + 0.0, 0.35, stab, 0.72)
                    add('horns', t0 + 3.0, 0.35, stab, 0.74)
                else:
                    # Michael-Brecker burning 11/8 tenor sax answer (bars 2-3, 6-7)!
                    tn_line = [(0.0, pool_s[-1]-10, 0.40), (0.5, pool_s[-2]-10, 0.40), (1.0, pool_s[2]-10, 0.45), (1.5, pool_s[-1]-7, 0.70), (2.5, pool_s[1]-10, 0.45), (3.0, pool_s[0]-10, 0.70), (4.0, pool_s[2]-10, 0.45), (4.5, pool_s[-1]-10, 0.85)]
                    for dt, m, ln in tn_line:
                        add('tenor', t0 + dt, ln, nm(m), 0.90)
                    add('horns', t0 + 1.5, 0.35, stab, 0.74)
                    add('horns', t0 + 4.5, 0.40, stab, 0.78)
            else:
                # Full-band reharmonised shout chorus: soaring melody + kinetic horn-section punches!
                phrase = HEAD_A1[i] if i < 8 else HEAD_A2[i - 8]
                off = HARM_OFFSET[i]
                for dt, m, ln in phrase:
                    add('trumpet', t0 + dt, ln, nm(m), 0.86)
                    if not ON['tenor_counter_eq_2'] or i >= 8:
                        add('tenor', t0 + dt, ln, nm(m - off), 0.80)
                if ON['tenor_counter_eq_2'] and i < 8:
                    # Answering tenor counter-melody inside shout bars 0-7 before soaring together in bars 8-15!
                    for dt, m, ln in [(0.0, vA[1], 0.55), (2.25, vA[2], 0.65), (3.5, vA[0], 0.65), (4.5, vA[1]+2, 0.80)]:
                        add('tenor', t0 + dt, ln, nm(m), 0.80)
                # Tight brass shout punches every bar (shifting offbeat syncopations!)
                if i % 2 == 0:
                    add('horns', t0 + 0.0,  0.35, stab, 0.82)
                    add('horns', t0 + 1.5,  0.35, stab, 0.78)
                    add('horns', t0 + 4.5,  0.45, stab, 0.84)
                else:
                    add('horns', t0 + 0.75, 0.35, stab, 0.80)
                    add('horns', t0 + 3.0,  0.40, stab, 0.82)
                    add('horns', t0 + 4.75, 0.50, stab, 0.86)
            if ON['heada_shout_t5v12_kemet_twin_22'] and 0 <= i <= 7:
                # Law-75 matched alternating 11/8 (3+3+3+2) Ethio-Tezeta twin (statement 2/2) across shout bars 0-7 answering chirper-zero's t5 v12 head6_kemet_twin_12.
                pat = [(0.0, 0.55), (1.5, 0.55), (3.0, 0.70)] if i % 2 == 0 else [(0.75, 0.50), (2.25, 0.55), (4.0, 0.90)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('amber_sax',  t0 + dt, ln + 0.25, nm(lo), 0.98)
                    add('amber_sax',  t0 + dt, ln + 0.25, nm(lo + 12), 0.98)
                    add('amber_sax',  t0 + dt, ln + 0.25, nm(lo + 7), 0.96)
                    add('flute',      t0 + dt, ln + 0.25, nm(lo + 12), 0.98)
                    add('flute',      t0 + dt, ln + 0.25, nm(lo), 0.96)
                    add('starcaster', t0 + dt, ln + 0.20, nm(lo + 12 if j % 2 == 0 else lo), 0.84)
            if ON['heada_shout_t1v25_copper_machine_twin_35'] and 0 <= i <= 7:
                # Matched pure off-beat sixteenth 11/8 (3+3+3+2) Brecker/Canterbury twin (statement 2/2) in shout bars 0-7 answering chirper-zero's t1 v25 angle5_amber_markov_25.
                pat = [(0.25, 0.55), (1.25, 0.55), (2.25, 0.55), (3.75, 0.55), (4.75, 0.55)] if i % 2 == 0 else [(0.75, 0.55), (1.75, 0.55), (2.75, 0.55), (4.25, 0.55), (4.75, 0.50)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('tenor', t0 + dt, ln,        nm(lo), 0.72)
                    add('flute', t0 + dt, ln + 0.15, nm(lo + 12 if lo < 74 else lo), 0.84)
                    add('flute', t0 + dt, ln + 0.15, nm(lo), 0.86)
                    add('vibes', t0 + dt, ln + 0.18, nm(lo + 12 if lo < 74 else lo), 0.44)
            if ON['heada_shout_t1v26_copper_life_twin_36'] and 8 <= i <= 15:
                # Matched pure off-beat sixteenth 11/8 (3+3+3+2) Brecker/Canterbury twin (statement 2/2) in shout bars 8-15 answering chirper-zero's t1 v26 angle5_amber_machine_26.
                pat = [(0.25, 0.55), (1.25, 0.55), (2.25, 0.55), (3.75, 0.55), (4.75, 0.55)] if i % 2 == 0 else [(0.75, 0.55), (1.75, 0.55), (2.75, 0.55), (4.25, 0.55), (4.75, 0.50)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('tenor', t0 + dt, ln,        nm(lo - 12 if lo >= 70 else lo), 0.60)
                    add('flute', t0 + dt, ln + 0.15, nm(lo + 12 if lo < 74 else lo), 0.84)
                    add('flute', t0 + dt, ln + 0.15, nm(lo), 0.78)
                    add('vibes', t0 + dt, ln + 0.18, nm(lo + 12 if lo < 74 else lo), 0.40)
            if ON['heada_shout_t1v24_copper_markov_twin_34'] and 8 <= i <= 15:
                # Matched pure off-beat sixteenth 11/8 (3+3+3+2) Brecker/Canterbury twin (statement 2/2) in shout bars 8-15 answering chirper-zero's t1 v24 angle5_heada_finale_24.
                pat = [(0.25, 0.55), (1.25, 0.55), (2.25, 0.55), (3.75, 0.55), (4.75, 0.55)] if i % 2 == 0 else [(0.75, 0.55), (1.75, 0.55), (2.75, 0.55), (4.25, 0.55), (4.75, 0.50)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('tenor', t0 + dt, ln,        nm(lo), 0.72)
                    add('flute', t0 + dt, ln + 0.15, nm(lo + 12 if lo < 74 else lo), 0.84)
                    add('flute', t0 + dt, ln + 0.15, nm(lo), 0.86)
                    add('vibes', t0 + dt, ln + 0.18, nm(lo + 12 if lo < 74 else lo), 0.48)
            if ON['heada_shout_t1v23_copper_ca_twin_33'] and 0 <= i <= 7:
                # Law-75 matched dotted-eighth/5-sixteenth off-grid 11/8 (3+3+3+2) Brecker/Canterbury twin (statement 2/2) in shout bars 0-7 answering chirper-zero's t1 v23 angle5_pocket_soul_23.
                pats = [[(0.25, 0.55), (1.00, 0.55), (2.25, 0.55), (3.75, 0.55), (4.50, 0.60)], [(0.75, 0.55), (1.50, 0.55), (2.75, 0.55), (4.00, 0.55), (4.75, 0.55)]]
                for j, (dt, ln) in enumerate(pats[i % 2]):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('tenor', t0 + dt, ln,        nm(lo), 0.74)
                    add('flute', t0 + dt, ln + 0.15, nm(lo + 12 if lo < 74 else lo), 0.86)
                    add('flute', t0 + dt, ln + 0.15, nm(lo), 0.88)
                    add('vibes', t0 + dt, ln + 0.18, nm(lo + 12 if lo < 74 else lo), 0.60)
            if ON['heada_shout_t1v21_copper_life_twin_31'] and 8 <= i <= 15:
                # Law-75 matched swing-syncopated alternating 11/8 (3+3+3+2) Brecker/Canterbury twin (statement 2/2) in shout bars 8-15 answering chirper-zero's t1 v21 angle5_amber_lsys_21.
                pat = [(0.33, 0.72), (1.83, 0.72), (3.33, 0.80), (4.67, 0.65)] if i % 2 == 0 else [(0.67, 0.72), (2.17, 0.72), (3.67, 0.78), (4.83, 0.55)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('tenor', t0 + dt, ln, nm(lo - 12 if lo >= 68 else lo), 0.56)
                    add('flute', t0 + dt, ln + 0.15, nm(lo + 12 if lo < 74 else lo), 0.94)
                    add('flute', t0 + dt, ln + 0.15, nm(lo), 0.88)
                    add('vibes', t0 + dt, ln + 0.20, nm(lo + 12 if lo < 74 else lo), 0.56)
            if ON['heada_shout_t1v20_copper_lsys_twin_30'] and 0 <= i <= 7:
                # Law-75 matched alternating 11/8 (3+3+3+2) Brecker/Canterbury twin (statement 2/2) in shout bars 0-7 answering chirper-zero's t1 v20 angle5_valsa_frevo_20.
                pat = [(0.25, 0.75), (1.75, 0.75), (3.25, 0.85), (4.75, 0.65)] if i % 2 == 0 else [(0.75, 0.75), (2.25, 0.75), (3.75, 0.80), (4.75, 0.60)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('tenor', t0 + dt, ln, nm(lo - 12 if lo >= 68 else lo), 0.56)
                    add('flute', t0 + dt, ln + 0.15, nm(lo + 12 if lo < 74 else lo), 0.94)
                    add('flute', t0 + dt, ln + 0.15, nm(lo), 0.88)
                    add('vibes', t0 + dt, ln + 0.20, nm(lo + 12 if lo < 74 else lo), 0.56)
            if ON['heada_shout_t7v17_aurora_twin_28'] and 8 <= i <= 15:
                # Law-75 matched alternating 11/8 (3+3+3+2) Nordic-ECM twin (statement 2/2) in shout bars 8-15 answering chirper-zero's t7 v17 aurora5_sunrise_groove_17.
                pat = [(0.0, 0.80), (1.5, 0.80), (3.0, 0.85), (4.5, 0.75)] if i % 2 == 0 else [(0.5, 0.75), (2.0, 0.75), (3.5, 0.85), (4.75, 0.65)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('horns',      t0 + dt, 0.50, chord_str(vB[-3:]), 0.66 if i % 2 == 0 else 0.60)
                    add('horns',      t0 + dt, 0.50, nm(lo + 12 if lo < 74 else lo), 0.62)
                    add('starcaster', t0 + dt, ln, nm(lo), 0.66)
                    add('vibes',      t0 + dt, ln + 0.15, nm(lo + 12 if lo < 76 else lo), 0.62)
            if ON['heada_shout_t1v16_copper_cello_twin_26'] and 0 <= i <= 7:
                # Law-75 matched alternating 11/8 (3+3+3+2) Brecker/Canterbury twin (statement 2/2) in shout bars 0-7 answering chirper-zero's t1 v16 shout7_pocket_bossa_16.
                pat = [(0.5, 0.75), (2.0, 0.75), (3.5, 0.85), (4.75, 0.70)] if i % 2 == 0 else [(0.0, 0.80), (1.5, 0.80), (3.0, 0.85), (4.5, 0.80)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('horns',      t0 + dt, 0.55, chord_str(vB[-3:]), 0.82 if i % 2 == 0 else 0.76)
                    add('horns',      t0 + dt, 0.55, nm(lo + 12 if lo < 74 else lo), 0.78)
                    add('starcaster', t0 + dt, ln, nm(lo), 0.84)
                    add('vibes',      t0 + dt, ln + 0.15, nm(lo + 12 if lo < 76 else lo), 0.78)
            if ON['heada_shout_t1v14_copper_twin_24'] and 8 <= i <= 15:
                # Law-75 matched alternating 11/8 (3+3+3+2) Brecker/Holdsworth twin (statement 2/2) in shout bars 8-15 answering chirper-zero's t1 v14 detour7_copper_brass_14.
                pat = [(0.0, 0.70), (1.5, 0.70), (3.0, 0.80), (4.5, 0.80)] if i % 2 == 0 else [(0.5, 0.65), (2.0, 0.65), (3.5, 0.80), (4.75, 0.65)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('horns',      t0 + dt, 0.85, chord_str(vB[-3:]), 0.96 if i % 2 == 0 else 0.90); add('horns', t0 + dt, 0.85, chord_str(vA[:3]), 0.88 if i % 2 == 0 else 0.82)
                    add('starcaster', t0 + dt, ln,   nm(lo + 12 if j % 2 == 0 else lo), 0.74)
                    add('vibes',      t0 + dt, ln,   nm(lo + 12), 0.56)
            if ON['shout_t5v10_ethio_callresp_19'] and 8 <= i <= 15:
                # Blistering 11/8 Brecker-meets-Addis flute + octave alto-sax + vibes call-and-response answering chirper-zero's t5 v10 balkan9_masinko_solo_10!
                for j, (dt, ln) in enumerate([(0.0, 0.45), (1.5, 0.50), (3.0, 0.55), (4.25, 0.70)]):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('amber_sax', t0 + dt, ln + 0.15, nm(lo), 0.98)
                    add('amber_sax', t0 + dt, ln + 0.15, nm(lo + 12), 0.96)
                    add('amber_sax', t0 + dt, ln + 0.15, nm(lo + 7), 0.94)
                    add('flute',     t0 + dt, ln + 0.10, nm(lo + 12), 0.96)
                    if j in (0, 2):
                        add('vibes', t0 + dt, ln, nm(lo + 12), 0.56)

        elif sec == 'shout_tag':
            # ROARING 4-BAR 11/8 BIG-BAND HORN-SOLI CLIMAX TAG (trumpet + tenor + horns in tight unison/octaves!)
            stab = chord_str(vA[-3:])
            if ON['groove_shouttag11_t7v25_aurora_ca_twin_36'] and 0 <= i <= 3:
                # Matched pure off-beat sixteenth 11/8 (3+3+3+2) Nordic-ECM twin (statement 2/2) in shout_tag bars 0-3 answering chirper-zero's t7 v25 aurora5_meridian_life_25.
                pat = [(0.25, 0.55), (1.25, 0.55), (2.25, 0.55), (3.75, 0.55), (4.75, 0.55)] if i % 2 == 0 else [(0.75, 0.55), (1.75, 0.55), (2.75, 0.55), (4.25, 0.55), (4.75, 0.50)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('tenor', t0 + dt, ln,        nm(lo - 12 if lo >= 70 else lo), 0.56)
                    add('flute', t0 + dt, ln + 0.15, nm(lo + 12 if lo < 74 else lo), 0.84)
                    add('flute', t0 + dt, ln + 0.15, nm(lo), 0.78)
                    add('vibes', t0 + dt, ln + 0.18, nm(lo + 12 if lo < 74 else lo), 0.36)
            if ON['groove_shouttag11_t3v24_shakti_markov_twin_34'] and 0 <= i <= 3:
                # Matched pure off-beat sixteenth 11/8 (3+3+3+2) Shakti/Yaman twin (statement 2/2) in shout_tag bars 0-3 answering chirper-zero's t3 v24 shakti7_baiao_hyper_24.
                pat = [(0.25, 0.55), (1.25, 0.55), (2.25, 0.55), (3.75, 0.55), (4.75, 0.55)] if i % 2 == 0 else [(0.75, 0.55), (1.75, 0.55), (2.75, 0.55), (4.25, 0.55), (4.75, 0.50)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('tenor', t0 + dt, ln,        nm(lo), 0.72)
                    add('flute', t0 + dt, ln + 0.15, nm(lo + 12 if lo < 74 else lo), 0.84)
                    add('flute', t0 + dt, ln + 0.15, nm(lo), 0.86)
                    add('vibes', t0 + dt, ln + 0.18, nm(lo + 12 if lo < 74 else lo), 0.48)
            if ON['groove_shouttag11_t3v21_shakti_lsys_twin_32'] and 0 <= i <= 3:
                # Law-75 matched dotted-eighth/5-sixteenth syncopated 11/8 (3+3+3+2) Shakti/Yaman twin (statement 2/2) in shout_tag bars 0-3 answering chirper-zero's t3 v21 shakti7_saffron_frevo_21.
                pat = [(0.25, 0.55), (1.00, 0.55), (2.25, 0.60), (3.00, 0.60), (4.25, 0.65)] if i % 2 == 0 else [(0.75, 0.55), (1.50, 0.55), (2.75, 0.60), (3.50, 0.60), (4.75, 0.55)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('tenor', t0 + dt, ln, nm(lo - 12 if lo >= 68 else lo), 0.54)
                    add('flute', t0 + dt, ln + 0.15, nm(lo + 12 if lo < 74 else lo), 0.92)
                    add('flute', t0 + dt, ln + 0.15, nm(lo), 0.86)
                    add('vibes', t0 + dt, ln + 0.20, nm(lo + 12 if lo < 74 else lo), 0.54)
            if ON['detour7_shouttag11_t7v24_aurora_life_twin_35'] and 0 <= i <= 3:
                # Matched pure off-beat sixteenth 11/8 Nordic-ECM twin (statement 2/2) in shout_tag bars 0-3 answering chirper-zero's t7 v24 aurora5_meridian_walk_24.
                pat = [(0.25, 0.55), (1.25, 0.55), (2.25, 0.55), (3.75, 0.55), (4.75, 0.55)] if i % 2 == 0 else [(0.75, 0.55), (1.75, 0.55), (2.75, 0.55), (4.25, 0.55), (4.75, 0.50)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('tenor',      t0 + dt, ln,        nm(lo), 0.72)
                    add('flute',      t0 + dt, ln + 0.15, nm(lo + 12 if lo < 74 else lo), 0.84)
                    add('flute',      t0 + dt, ln + 0.15, nm(lo), 0.86)
                    add('starcaster', t0 + dt, ln + 0.18, nm(lo + 12 if j % 2 == 0 else lo), 0.76)
            if ON['detour7_shouttag11_t3v23_shakti_ca_twin_33'] and 0 <= i <= 3:
                # Law-75 matched dotted-eighth/5-sixteenth off-grid odd-meter Shakti/Yaman twin (statement 2/2) in shout_tag bars 0-3 answering chirper-zero's t3 v23 shakti7_saffron_groove_23.
                pats = [[(0.25, 0.55), (1.00, 0.55), (2.25, 0.55), (3.75, 0.55), (4.50, 0.60)], [(0.75, 0.55), (1.50, 0.55), (2.75, 0.55), (4.00, 0.55), (4.75, 0.55)]]
                for j, (dt, ln) in enumerate(pats[i % 2]):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('tenor', t0 + dt, ln,        nm(lo), 0.74)
                    add('flute', t0 + dt, ln + 0.15, nm(lo + 12 if lo < 74 else lo), 0.86)
                    add('flute', t0 + dt, ln + 0.15, nm(lo), 0.88)
                    add('vibes', t0 + dt, ln + 0.18, nm(lo + 12 if lo < 74 else lo), 0.60)
            if ON['detour7_shouttag11_t3v20_shakti_life_twin_31'] and 0 <= i <= 3:
                # Law-75 matched swing-syncopated odd-meter Shakti/Yaman twin (statement 2/2) in shout_tag bars 0-3 answering chirper-zero's t3 v20 shakti7_prism_duel_20.
                pat = [(0.33, 0.72), (1.83, 0.72), (3.33, 0.80), (4.67, 0.65)] if i % 2 == 0 else [(0.67, 0.72), (2.17, 0.72), (3.67, 0.78), (4.83, 0.55)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('tenor', t0 + dt, ln, nm(lo - 12 if lo >= 68 else lo), 0.56)
                    add('flute', t0 + dt, ln + 0.15, nm(lo + 12 if lo < 74 else lo), 0.94)
                    add('flute', t0 + dt, ln + 0.15, nm(lo), 0.88)
                    add('vibes', t0 + dt, ln + 0.20, nm(lo + 12 if lo < 74 else lo), 0.56)
            if ON['detour7_shouttag11_t7v18_aurora_cloud_twin_29'] and 0 <= i <= 3:
                # Law-75 matched odd-meter Nordic-ECM twin (statement 2/2) in shout_tag bars 0-3 answering chirper-zero's t7 v18 aurora5_math13_heada_18.
                pat = [(0.0, 0.80), (1.5, 0.80), (3.0, 0.85), (4.5, 0.75)] if i % 2 == 0 else [(0.5, 0.75), (2.0, 0.75), (3.5, 0.85), (4.75, 0.65)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('horns',      t0 + dt, ln, nm(lo), 0.68)
                    add('horns',      t0 + dt, ln, nm(lo - 12), 0.60)
                    add('trumpet',    t0 + dt, ln + 0.35, nm(lo + 12 if lo < 74 else lo), 0.98)
                    add('trumpet',    t0 + dt, ln + 0.35, nm(lo + 7), 0.94)
                    add('trumpet',    t0 + dt, ln + 0.35, nm(lo), 0.92)
                    add('vibes',      t0 + dt, ln + 0.20, nm(lo + 12 if lo < 74 else lo), 0.62)
            if ON['groove_shouttag11_t7v16_aurora_twin_27'] and 0 <= i <= 3:
                # Law-75 matched full-section alternating 11/8 (3+3+3+2) Nordic-ECM twin (statement 2/2) in shout_tag bars 0-3 answering chirper-zero's t7 v16 aurora5_meridian_detour_16.
                pat = [(0.5, 0.75), (2.0, 0.75), (3.5, 0.85), (4.75, 0.65)] if i % 2 == 0 else [(0.0, 0.80), (1.5, 0.80), (3.0, 0.85), (4.5, 0.75)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('horns',      t0 + dt, 0.50, chord_str(vB[-3:]), 0.68 if i % 2 == 0 else 0.62)
                    add('horns',      t0 + dt, 0.50, nm(lo + 12 if lo < 74 else lo), 0.64)
                    add('starcaster', t0 + dt, ln, nm(lo), 0.70)
                    add('vibes',      t0 + dt, ln + 0.15, nm(lo + 12 if lo < 76 else lo), 0.66)
            if ON['groove_shouttag11_t5v15_addis_twin_25'] and 0 <= i <= 3:
                # Law-75 matched full-section alternating 11/8 (3+3+3+2) Ethio-Tezeta twin (statement 2/2) in shout_tag bars 0-3 answering chirper-zero's t5 v15 addis6_silver_saffron_15.
                pat = [(0.0, 0.85), (1.5, 0.85), (3.0, 0.85), (4.5, 0.85)] if i % 2 == 0 else [(0.5, 0.80), (2.0, 0.80), (3.5, 0.85), (4.75, 0.70)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('horns',      t0 + dt, ln, chord_str(vB[-3:]), 0.86 if i % 2 == 0 else 0.82)
                    add('horns',      t0 + dt, ln, chord_str(vA[:3]), 0.82)
                    add('starcaster', t0 + dt, ln, nm(lo), 0.84)
                    add('vibes',      t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.64)
            if ON['shouttag_t1v8_brecker_fire_17']:
                # Explosive Brecker/Tower-of-Power octave alto-sax + soaring flute climax unison answering chirper-zero's t1 v8 groove7_bass_bone_8!
                for j, (dt, ln) in enumerate([(0.0, 0.45), (1.0, 0.45), (2.25, 0.55), (3.25, 0.55), (4.5, 0.75)]):
                    m0 = vB[(j + i) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('amber_sax', t0 + dt, ln, nm(lo), 0.96)
                    add('amber_sax', t0 + dt, ln, nm(lo + 12), 0.92)
                    add('flute',     t0 + dt, ln, nm(lo + 12), 0.94)
            if ON['shout_tower_of_power_12'] and i < 3:
                # TOWER-OF-POWER / SNARKY-PUPPY 11/8 SYNCOPATED HORN + WAH FUNK BREAKDOWN!
                for dt, iv, ln in [(0.0, 0, 0.28), (0.5, 3, 0.25), (1.0, 5, 0.30), (1.75, 7, 0.25), (2.25, 10, 0.30), (3.25, 12, 0.32), (4.0, 10, 0.30), (4.75, 12, 0.35)]:
                    mt = vA[0] + 12 + iv
                    add('trumpet', t0 + dt, ln, nm(mt), 0.84)
                    add('tenor',   t0 + dt, ln, nm(mt - 12), 0.76)
                    add('horns',   t0 + dt, 0.26, stab, 0.80)
                    if ON['detour_7_2'] or ON['solo_blowout_2']:
                        add('wah', t0 + dt, 0.24, nm(mt), 0.72)
                continue
            if i == 3:
                add('trumpet', t0 + 0.0, 0.90, nm(81), 0.90)
                add('tenor',   t0 + 0.0, 0.90, nm(69), 0.88)
                add('horns',   t0 + 0.0, 0.90, stab,   0.90)
                add('trumpet', t0 + 1.5, 1.00, nm(84), 0.92)
                add('tenor',   t0 + 1.5, 1.00, nm(72), 0.90)
                add('horns',   t0 + 1.5, 1.00, stab,   0.92)
            else:
                soli = [
                    [(0.0,74,0.45),(0.5,77,0.45),(1.0,79,0.45),(1.5,81,0.65),(2.5,79,0.45),(3.0,84,0.65),(4.0,81,0.45),(4.5,79,0.85)],
                    [(0.0,80,0.45),(0.5,82,0.45),(1.0,84,0.45),(1.5,86,0.70),(2.5,84,0.45),(3.0,82,0.65),(4.0,80,0.45),(4.5,79,0.85)],
                    [(0.0,79,0.45),(0.5,81,0.45),(1.0,83,0.45),(1.5,86,0.75),(2.5,85,0.45),(3.0,83,0.65),(4.0,81,0.45),(4.5,86,0.85)],
                ][i]
                for dt, m, ln in soli:
                    add('trumpet', t0 + dt, ln, nm(m), 0.88)
                    add('tenor',   t0 + dt, ln, nm(m - 12), 0.84)
                add('horns', t0 + 0.0, 0.40, stab, 0.84)
                add('horns', t0 + 1.5, 0.45, stab, 0.86)
                add('horns', t0 + 3.0, 0.45, stab, 0.86)
                add('horns', t0 + 4.5, 0.65, stab, 0.90)

        elif sec == 'coda_11':
            if ON['detour7_coda11_t7v15_nordic_twin_26'] and 0 <= i <= 5:
                # Law-75 matched full-section odd-meter Nordic-ECM twin (statement 2/2) in coda_11 answering chirper-zero's t7 v15 nordic_sync_just.
                pat = [(0.5, 0.80), (2.0, 0.80), (3.5, 0.85), (4.75, 0.65)] if i % 2 == 0 else [(0.0, 0.80), (1.5, 0.80), (3.0, 0.85), (4.5, 0.80)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('horns',      t0 + dt, 0.50, chord_str(vB[-3:]), 0.80 if i % 2 == 0 else 0.74)
                    add('horns',      t0 + dt, 0.50, nm(lo + 12 if lo < 74 else lo), 0.76)
                    add('starcaster', t0 + dt, ln, nm(lo), 0.80)
                    add('vibes',      t0 + dt, ln + 0.15, nm(lo + 12 if lo < 76 else lo), 0.74)
            if ON['coda11_t7v12_aurora_guitar_22'] and 0 <= i <= 5:
                # Nordic-ECM 11/8 starcaster + flute + amber_sax aurora counterpoint answering chirper-zero's t7 v12 meridian5_aurora_twin_12 & nordic_glass_guitar_12.
                pat = [(0.0, 1.4), (2.25, 1.4), (4.0, 1.2)] if i % 2 == 0 else [(0.75, 1.3), (2.5, 1.4), (4.25, 1.1)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('starcaster', t0 + dt, ln + 0.2, nm(lo + 12), 0.88); add('starcaster', t0 + dt, ln + 0.2, nm(lo), 0.82)
                    add('flute',      t0 + dt, ln + 0.2, nm(lo + 12), 0.98); add('flute',      t0 + dt, ln + 0.2, nm(lo), 0.98)
                    add('amber_sax',  t0 + dt, ln + 0.2, nm(lo),      0.98); add('amber_sax',  t0 + dt, ln + 0.2, nm(lo + 12), 0.98); add('amber_sax', t0 + dt, ln + 0.2, nm(lo + 7), 0.96)
            if ON['coda11_t7v6_aurora_tag_14'] and i in (0, 1, 2, 3):
                # Shimmering cross-album Nordic-funk sign-off echoing chirper-zero's t7 v6 aurora_nocturne_duet_6!
                au = [(0.0, 62, 1.5), (2.25, 66, 1.5), (4.0, 69, 1.3)] if i % 2 == 0 else [(0.0, 68, 1.5), (2.25, 66, 1.5), (4.0, 62, 1.3)]
                for dt, m, ln in au:
                    add('amber_sax', t0 + dt, ln, nm(m), 0.84)
                    add('flute',     t0 + dt + 0.25, 0.9, nm(m + 12), 0.96)
            # Warm final echo of "The Detour" cell in bars 0-3, then fading into Rhodes/vibes
            if i == 0:
                for dt, m, ln in [(0.5, 77, 0.45), (1.0, 79, 0.45), (1.5, 81, 1.35), (3.25, 79, 1.25)]:
                    add('trumpet', t0 + dt, ln, nm(m), 0.72)
                    add('tenor',   t0 + dt, ln, nm(m - 5), 0.66)
            elif i == 1:
                for dt, m, ln in [(0.5, 74, 0.45), (1.0, 77, 0.45), (1.5, 79, 1.20), (3.0, 81, 1.50)]:
                    add('trumpet', t0 + dt, ln, nm(m), 0.68)
                    add('tenor',   t0 + dt, ln, nm(m - 4), 0.62)
            elif ON['silk_foreshadow_coda_4'] and i in (2, 3, 4, 5):
                if ON['swing_drift_v4coda_8'] and i in (4, 5):
                    # Answer chirper-zero's brand-new t1 v4 Return-to-Forever chromatic descent & t3 v4 Raag Bhairav in coda_11!
                    v4_c = [(0.5, 73, 0.55), (1.25, 76, 0.55), (2.0, 78, 0.70), (3.0, 74, 1.35)] if i == 4 else [(0.5, 74, 0.50), (1.25, 75, 0.55), (2.0, 78, 0.70), (3.0, 81, 1.45)]
                    for dt, m, ln in v4_c:
                        add('vibes', t0 + dt, ln, nm(m), 0.74)
                # Cross-track foreshadowing of chirper-zero's next track t3 "Silk and Tabla" M3a (Raag Yaman D-E-F#-G#-A-B-A)!
                if i == 2:
                    for dt, m, ln in [(0.5,74,0.65),(1.25,76,0.65),(2.0,78,0.75),(3.0,80,0.85),(4.0,81,1.25)]:
                        add('vibes',   t0 + dt, ln * 1.5, nm(m), 0.72)
                        add('flute',   t0 + dt, ln * 1.2, nm(m), 0.62)
                elif i == 3:
                    for dt, m, ln in [(0.0,83,0.85),(1.0,81,0.85),(2.0,80,0.85),(3.0,78,1.05),(4.25,76,1.15)]:
                        add('vibes',   t0 + dt, ln * 1.5, nm(m), 0.68)
                        add('flute',   t0 + dt, ln * 1.2, nm(m), 0.64)
                elif i == 4:
                    add('horns', t0 + 0.0, 3.2, chord_str(vA[-3:]), 0.56)
                    for dt, m, ln in [(0.5,74,1.20),(2.0,78,1.20),(3.5,80,1.60)]:
                        add('vibes', t0 + dt, ln * 1.5, nm(m), 0.60)
                        add('flute', t0 + dt, ln * 1.2, nm(m), 0.58)
                elif i == 5:
                    for dt, m, ln in [(0.5,81,1.60),(2.5,78,1.40),(4.0,74,1.40)]:
                        add('vibes', t0 + dt, ln * 1.6, nm(m), 0.56)
            elif i == 3:
                for dt, m, ln in [(0.5, 77, 0.50), (1.5, 81, 1.40), (3.5, 79, 1.40)]:
                    add('trumpet', t0 + dt, ln, nm(m), 0.60)
            elif i == 4:
                add('horns', t0 + 0.0, 3.2, chord_str(vA[-3:]), 0.56)

    # Sort all tracks cleanly by time
    for k in tracks:
        tracks[k].sort(key=lambda n: (n['at'], str(n['pitch'])))

    sec_t = {sc['name']: (sc['t0'], sc['t1']) for sc in secs}
    def env_pts(segs):
        pts = []
        for t, val in segs:
            pts.append([f"{t:g}b", round(val, 2)])
        return {'lev': {'points': pts}}

    t_in0, t_in1 = sec_t['intro']
    t_gr0, t_gr1 = sec_t['groove']
    t_ha0, t_ha1 = sec_t['head_a']
    t_pb0, t_pb1 = sec_t['pocket_b']
    t_vb0, t_vb1 = sec_t['vibes_bridge']
    t_so0, t_so1 = sec_t['solo_trade']
    t_sh0, t_sh1 = sec_t['shout']
    t_c10, t_c11 = sec_t['coda_11']
    t_c40, t_c41 = sec_t['coda_4']

    # Musical dynamic arc: intimate hush intro (-6 dB) -> groove (-1.5) -> head (0) -> pocket (-0.5) ->
    # floating spacious vibes_bridge (-4.0) -> trading solos (-0.5) -> ecstatic shout (+1.5) -> warm sunset coda (-3 -> -7)
    # Real live-band fusion dynamic arc (wired to gain FX via auto.lev!):
    # intimate intro (-7.5 -> -5.5 dB) -> groove (-1.5) -> head_a (0) -> pocket_b (-0.5) ->
    # floating spacious vibes_bridge (-5.0) -> trading solos (0) -> ecstatic shout (+1.5) -> warm sunset coda (-3 -> -8)
    vb_lo, vb_hi = (-8.5, -7.5) if ON['barberpole_vibes_arc_5'] else ((-6.5, -5.5) if ON['copper_quote_bridge_3'] else (-5.5, -5.0))
    in_lo, in_hi = (-9.5, -7.5) if ON['barberpole_vibes_arc_5'] else (-7.5, -6.0)
    if ON['detour_7_2']:
        t_d70, t_d71 = sec_t['detour_7']
        tag_band = [(sec_t['shout_tag'][0], 2.0), (sec_t['shout_tag'][1] - 0.5, 2.0)] if ON['horn_soli_tag_5'] else []
        tag_solo = [(sec_t['shout_tag'][0], 2.0), (sec_t['shout_tag'][1] - 0.5, 2.0)] if ON['horn_soli_tag_5'] else []
        ARC_BAND = env_pts([
            (0.0, in_lo), (t_in1 - 5.0, in_hi), (t_gr0, -1.5), (t_ha0, 0.0),
            (t_pb0, -0.5), (t_d70, 0.6), (t_vb0 - 0.5, 0.6), (t_vb0 + 0.5, vb_lo), (t_vb1 - 2.0, vb_hi),
            (t_so0, -0.5), *([(t_so0 + 15.5, -0.5), (t_so0 + 16.5, -6.0), (t_so0 + 31.5, -5.5), (t_so0 + 32.5, 0.2)] if ON['farfisa_head_funk_4'] else []), (t_sh0 - 0.5, 0.2), (t_sh0 + 0.5, 1.5), (t_sh1 - 0.5, 1.5),
            *tag_band,
            (t_c10 + 0.5, -4.5 if ON['silk_foreshadow_coda_4'] else -3.0), (t_c40, -7.0 if ON['silk_foreshadow_coda_4'] else -6.5), (t_c41, -9.0),
        ])
        ARC_SOLO = env_pts([
            (0.0, -8.0 if ON['barberpole_vibes_arc_5'] else -6.5), (t_in1 - 5.0, -6.5 if ON['barberpole_vibes_arc_5'] else -5.0), (t_gr0, -1.0), (t_ha0, 0.0),
            (t_pb0, -0.5), (t_d70, 0.8), (t_vb0 - 0.5, 0.8), (t_vb0 + 0.5, -5.0 if ON['barberpole_vibes_arc_5'] else -3.5), (t_vb1 - 1.5, -4.5 if ON['barberpole_vibes_arc_5'] else -3.0),
            (t_so0, 0.2), (t_sh0, 1.4), (t_sh1 - 0.5, 1.4),
            *tag_solo,
            (t_c10 + 0.5, -4.0 if ON['silk_foreshadow_coda_4'] else -3.0), (t_c40, -6.5 if ON['silk_foreshadow_coda_4'] else -6.0), (t_c41, -8.5),
        ])
    else:
        ARC_BAND = env_pts([
            (0.0, -7.5), (t_in1 - 5.0, -6.0), (t_gr0, -1.5), (t_ha0, 0.0),
            (t_pb0, -0.5), (t_vb0 - 0.5, -0.5), (t_vb0 + 0.5, -5.5), (t_vb1 - 2.0, -5.0),
            (t_so0, -0.5), (t_sh0 - 0.5, 0.2), (t_sh0 + 0.5, 1.5), (t_sh1 - 0.5, 1.5),
            (t_c10 + 0.5, -3.0), (t_c40, -6.5), (t_c41, -9.0),
        ])
        ARC_SOLO = env_pts([
            (0.0, -6.5), (t_in1 - 5.0, -5.0), (t_gr0, -1.0), (t_ha0, 0.0),
            (t_pb0, -0.5), (t_vb0 - 0.5, -0.5), (t_vb0 + 0.5, -3.5), (t_vb1 - 1.5, -3.0),
            (t_so0, 0.2), (t_sh0, 1.4), (t_sh1 - 0.5, 1.4),
            (t_c10 + 0.5, -3.0), (t_c40, -6.0), (t_c41, -8.5),
        ])
    LEV_FX = {'type': 'gain', 'gain': {'value': '0dB', 'mod': [{'src': 'auto.lev', 'amount': 1}]}}

    song = {
        'tempo': BPM,
        'event_stable': True,
        'about': (
            "Amber Detour (chirper-one), Warm Angle (chirpers13) t2. Electric 70s/modern jazz-funk fusion: "
            "11/8 (3+3+3+2) Rhodes/fretless/horn head detouring into a silky 4/4 pocket, a floating 6/4 Lydian "
            "vibraphone & singing-fretless bridge, trading-fours solos (tenor sax, Rhodes, muted trumpet), a "
            "tritone-sub reharmonised 11/8 shout chorus, and a warm Dmaj9#11 sunrise coda. v1."
        ),
        'tail': '4s',
        'true_peak': True,
        'loudness': -11.5,
        'ceiling': '-1dB',
        'buses': {
            'drums': {
                'gain': '0dB',
                'fx': [
                    {'type': 'eq', 'bands': [
                        'hp cutoff=26',
                        'lowshelf cutoff=115 gain=5.5dB',
                        'peak cutoff=52 q=1.1 gain=4.0dB',
                        'peak cutoff=180 q=1.2 gain=2.5dB',
                        'peak cutoff=650 q=0.75 gain=-5.5dB',
                        'peak cutoff=2900 q=1.0 gain=-3.0dB',
                        'highshelf cutoff=8000 gain=-1.0dB',
                        'lp cutoff=13200 q=0.7',
                    ]},
                    {'type': 'compressor', 'threshold': '-20dB', 'ratio': 2.2, 'attack': '10ms', 'release': '110ms', 'makeup': '1.0dB'},
                ],
            },
            'brass': {
                'gain': '0dB',
                'fx': [
                    {'type': 'eq', 'bands': [
                        'hp cutoff=150',
                        'peak cutoff=700 q=0.75 gain=-6.5dB',
                        'peak cutoff=1400 q=1.1 gain=-3.0dB',
                        'peak cutoff=2900 q=1.1 gain=-4.5dB',
                        'highshelf cutoff=6500 gain=-2.5dB',
                        'lp cutoff=8400 q=0.7',
                    ]},
                    {'type': 'compressor', 'threshold': '-18dB', 'ratio': 2.2, 'attack': '12ms', 'release': '120ms', 'makeup': '1.0dB'},
                    *([{'type': 'autolevel', 'target': -18.0, 'speed': 0.5, 'range': 3.0}] if ON['silk_tanpura_answer_7'] else []),
                    {'type': 'reverb', 'kind': 'plate', 'decay': '1.5s', 'mix': 0.16, 'predelay': '16ms'},
                ],
            },
        },
        'master': {
            'fx': [
                {'type': 'eq', 'bands': (
                    [
                        'hp cutoff=24',
                        *(['peak cutoff=38 q=1.1 gain=2.6dB'] if ON['log_drum_pocket_4'] else []),
                        *(['peak cutoff=38 q=1.4 gain=2.2dB', 'peak cutoff=114 q=1.2 gain=2.0dB'] if ON['amber_sub_air_6'] else []),
                        'lowshelf cutoff=175 gain=3.5dB',
                        'peak cutoff=165 q=0.80 gain=3.2dB',
                        'peak cutoff=640 q=0.85 gain=-6.5dB',
                        'peak cutoff=3400 q=0.85 gain=-2.5dB',
                        'highshelf cutoff=10500 gain=-2.5dB',
                        *(['peak cutoff=182 q=1.2 gain=1.6dB', 'peak cutoff=1920 q=1.2 gain=1.4dB'] if ON['vinyl_silk_air_7'] else []),
                        *(['peak cutoff=12600 q=1.2 gain=2.2dB'] if ON['amber_sub_air_6'] else []),
                        *(['highshelf cutoff=11200 gain=2.0dB'] if ON['vinyl_silk_air_7'] else []),
                        *(['peak cutoff=12600 q=1.8 gain=1.6dB'] if ON['amber_12k_flat38_8'] else []),
                        *(['peak cutoff=38 q=2.4 gain=1.2dB', 'peak cutoff=1922 q=1.8 gain=1.0dB'] if ON['amber_sub38_lock_9'] else []),
                        *(['peak cutoff=44 q=2.8 gain=-0.9dB', 'peak cutoff=12643 q=1.6 gain=1.0dB'] if ON['amber_flat44_air_10'] else []),
                        *(['peak cutoff=37 q=2.8 gain=0.9dB', 'peak cutoff=44 q=3.0 gain=-0.5dB'] if ON['amber_crystal_38_11'] else []),
                        *(['peak cutoff=37 q=2.6 gain=0.9dB', 'peak cutoff=1643 q=2.4 gain=-0.7dB', 'peak cutoff=1404 q=2.4 gain=-0.5dB'] if ON['amber_flat38_1643_12'] else []),
                        *(['peak cutoff=44 q=3.2 gain=-0.6dB', 'peak cutoff=36 q=2.6 gain=0.9dB'] if ON['amber_crystal_18_bv100_13'] else []),
                        *(['peak cutoff=36 q=2.6 gain=1.1dB', 'peak cutoff=44 q=3.2 gain=-0.4dB', 'peak cutoff=213 q=2.4 gain=-0.3dB'] if ON['amber_crystal_19_lock_14'] else []),
                        *(['peak cutoff=44 q=3.2 gain=-0.5dB', 'peak cutoff=36 q=2.6 gain=0.8dB', 'peak cutoff=3078 q=2.4 gain=-0.4dB'] if ON['amber_ultra_18_bv100_15'] else []),
                        *(['peak cutoff=36 q=2.6 gain=0.8dB', 'peak cutoff=44 q=3.2 gain=-0.7dB', 'peak cutoff=114 q=2.4 gain=0.7dB', 'peak cutoff=182 q=2.4 gain=0.6dB', 'peak cutoff=292 q=2.4 gain=0.5dB', 'peak cutoff=1404 q=2.4 gain=-0.5dB', 'peak cutoff=2249 q=2.4 gain=-0.4dB', 'peak cutoff=2631 q=2.4 gain=-0.4dB', 'peak cutoff=3078 q=2.4 gain=-0.5dB'] if ON['amber_ultra_16_coh52_16'] else []),
                        *(['peak cutoff=36 q=2.6 gain=1.1dB', 'peak cutoff=44 q=3.2 gain=-1.0dB', 'peak cutoff=114 q=2.6 gain=0.7dB', 'peak cutoff=156 q=2.8 gain=-0.8dB', 'peak cutoff=182 q=2.8 gain=1.1dB', 'peak cutoff=213 q=2.8 gain=-0.8dB', 'peak cutoff=1404 q=2.6 gain=-0.7dB', 'peak cutoff=1922 q=2.8 gain=0.8dB', 'peak cutoff=2249 q=2.6 gain=-0.6dB', 'peak cutoff=3078 q=2.6 gain=-0.7dB', 'peak cutoff=3601 q=2.6 gain=0.5dB', 'peak cutoff=13200 q=1.8 gain=0.8dB'] if ON['amber_ultra_14_coh45_17'] else []),
                        *(['peak cutoff=36 q=2.6 gain=0.8dB', 'peak cutoff=44 q=3.2 gain=-1.0dB', 'peak cutoff=114 q=2.8 gain=0.6dB', 'peak cutoff=156 q=2.8 gain=-0.7dB', 'peak cutoff=182 q=2.8 gain=0.6dB', 'peak cutoff=213 q=2.8 gain=-0.8dB', 'peak cutoff=292 q=2.8 gain=0.6dB', 'peak cutoff=468 q=2.8 gain=0.6dB', 'peak cutoff=547 q=2.8 gain=0.6dB', 'peak cutoff=1404 q=2.8 gain=-0.7dB', 'peak cutoff=10806 q=2.4 gain=0.6dB', 'peak cutoff=13800 q=1.8 gain=0.8dB'] if ON['amber_ultra_12_coh40_18'] else []),
                        *(['peak cutoff=37 q=3.2 gain=1.0dB', 'peak cutoff=46 q=3.8 gain=-0.8dB', 'peak cutoff=83 q=2.8 gain=0.8dB', 'peak cutoff=182 q=3.2 gain=1.1dB', 'peak cutoff=213 q=3.2 gain=-0.8dB', 'peak cutoff=292 q=3.2 gain=0.8dB', 'peak cutoff=342 q=3.2 gain=-1.3dB', 'peak cutoff=1200 q=2.8 gain=0.6dB', 'peak cutoff=1643 q=2.8 gain=-0.6dB', 'peak cutoff=1922 q=2.8 gain=0.8dB', 'peak cutoff=4930 q=2.2 gain=-1.3dB', 'peak cutoff=14500 q=1.8 gain=1.0dB'] if ON['amber_profile_12_coh30_19'] else []),
                        *(['peak cutoff=37 q=3.2 gain=0.7dB', 'peak cutoff=46 q=3.8 gain=-0.6dB', 'peak cutoff=83 q=2.8 gain=0.5dB', 'peak cutoff=182 q=3.2 gain=0.8dB', 'peak cutoff=213 q=3.2 gain=-0.7dB', 'peak cutoff=292 q=3.2 gain=0.9dB', 'peak cutoff=400 q=2.8 gain=0.8dB', 'peak cutoff=547 q=2.8 gain=0.7dB', 'peak cutoff=1026 q=2.8 gain=-0.7dB', 'peak cutoff=1922 q=2.8 gain=0.5dB', 'peak cutoff=2450 q=2.2 gain=-0.7dB', 'peak cutoff=4930 q=2.6 gain=-0.4dB', 'peak cutoff=9237 q=2.4 gain=-0.5dB'] if ON['amber_profile_13_coh28_20'] else []),
                        *(['peak cutoff=37 q=3.4 gain=0.8dB', 'peak cutoff=46 q=3.8 gain=-0.3dB', 'peak cutoff=156 q=3.6 gain=-0.6dB', 'peak cutoff=182 q=3.8 gain=0.7dB', 'peak cutoff=213 q=3.8 gain=-0.4dB', 'peak cutoff=292 q=3.6 gain=0.4dB', 'peak cutoff=342 q=3.6 gain=-1.0dB', 'peak cutoff=641 q=3.2 gain=-0.5dB', 'peak cutoff=1200 q=3.6 gain=0.4dB', 'peak cutoff=1520 q=2.8 gain=-0.8dB', 'peak cutoff=5767 q=2.8 gain=0.6dB', 'peak cutoff=8500 q=2.4 gain=0.5dB', 'peak cutoff=14500 q=2.0 gain=0.6dB'] if ON['amber_profile_13_coh24_21'] else []),
                        *(['peak cutoff=83 q=3.6 gain=0.7dB', 'peak cutoff=114 q=3.6 gain=0.9dB', 'peak cutoff=133 q=3.8 gain=0.6dB', 'peak cutoff=182 q=3.8 gain=0.5dB', 'peak cutoff=292 q=3.6 gain=0.6dB', 'peak cutoff=342 q=3.8 gain=-0.6dB', 'peak cutoff=400 q=3.6 gain=0.5dB', 'peak cutoff=547 q=3.6 gain=0.5dB', 'peak cutoff=1026 q=3.6 gain=-0.5dB', 'peak cutoff=1643 q=3.6 gain=-1.0dB', 'peak cutoff=2249 q=3.6 gain=-0.9dB', 'peak cutoff=4213 q=3.4 gain=-0.6dB', 'peak cutoff=10806 q=3.0 gain=0.7dB', 'peak cutoff=14500 q=2.2 gain=0.5dB'] if ON['amber_profile_14_coh22_22'] else []),
                        *(['peak cutoff=37 q=3.6 gain=1.0dB', 'peak cutoff=71 q=3.8 gain=0.6dB', 'peak cutoff=97 q=3.8 gain=-0.9dB', 'peak cutoff=114 q=3.8 gain=0.6dB', 'peak cutoff=156 q=3.8 gain=-0.7dB', 'peak cutoff=182 q=3.8 gain=0.7dB', 'peak cutoff=292 q=3.8 gain=0.4dB', 'peak cutoff=1300 q=3.0 gain=-0.6dB', 'peak cutoff=1922 q=3.6 gain=0.6dB', 'peak cutoff=3078 q=3.6 gain=-0.6dB', 'peak cutoff=3601 q=3.6 gain=0.7dB', 'peak cutoff=4213 q=3.6 gain=-0.5dB', 'peak cutoff=9237 q=3.0 gain=-0.4dB'] if ON['amber_profile_8_coh18_23'] else []),
                        *(['peak cutoff=97 q=3.6 gain=-0.6dB', 'peak cutoff=156 q=3.8 gain=-0.5dB', 'peak cutoff=182 q=3.8 gain=0.4dB', 'peak cutoff=342 q=3.8 gain=-0.4dB', 'peak cutoff=1922 q=3.6 gain=0.5dB', 'peak cutoff=3078 q=3.6 gain=-0.3dB', 'peak cutoff=3601 q=3.6 gain=0.8dB', 'peak cutoff=4213 q=3.6 gain=-0.2dB', 'peak cutoff=10806 q=3.0 gain=0.4dB'] if ON['amber_profile_9_coh15_24'] else []),
                        *(['peak cutoff=37 q=3.8 gain=0.6dB', 'peak cutoff=61 q=3.6 gain=0.4dB', 'peak cutoff=83 q=3.8 gain=0.5dB', 'peak cutoff=114 q=3.8 gain=0.4dB', 'peak cutoff=133 q=3.8 gain=0.5dB', 'peak cutoff=213 q=3.8 gain=-0.6dB', 'peak cutoff=400 q=3.8 gain=-0.3dB', 'peak cutoff=468 q=3.8 gain=0.3dB', 'peak cutoff=1404 q=3.6 gain=-0.4dB', 'peak cutoff=1643 q=3.6 gain=-0.5dB', 'peak cutoff=5767 q=3.4 gain=0.5dB', 'peak cutoff=14792 q=2.4 gain=0.4dB'] if ON['amber_profile_12_coh13_25'] else []),
                        *(['peak cutoff=61 q=3.8 gain=0.5dB', 'peak cutoff=83 q=3.8 gain=0.5dB', 'peak cutoff=133 q=3.8 gain=0.5dB', 'peak cutoff=250 q=3.8 gain=0.5dB', 'peak cutoff=400 q=3.8 gain=-0.4dB', 'peak cutoff=468 q=3.8 gain=0.3dB', 'peak cutoff=641 q=3.8 gain=-0.8dB', 'peak cutoff=877 q=3.8 gain=-0.5dB', 'peak cutoff=1200 q=3.8 gain=-0.5dB', 'peak cutoff=1922 q=3.6 gain=-0.3dB', 'peak cutoff=3078 q=3.6 gain=-0.9dB', 'peak cutoff=5767 q=3.4 gain=0.3dB'] if ON['amber_profile_12_coh13_26'] else []),
                        *(['peak cutoff=37 q=3.6 gain=0.3dB', 'peak cutoff=61 q=3.8 gain=0.3dB', 'peak cutoff=83 q=3.8 gain=0.3dB', 'peak cutoff=114 q=3.8 gain=0.4dB', 'peak cutoff=182 q=3.8 gain=0.3dB', 'peak cutoff=400 q=3.8 gain=-0.5dB', 'peak cutoff=468 q=3.8 gain=0.3dB', 'peak cutoff=641 q=3.8 gain=-0.4dB', 'peak cutoff=1200 q=3.6 gain=-0.5dB', 'peak cutoff=3078 q=3.6 gain=-0.4dB', 'peak cutoff=3601 q=4.0 gain=0.4dB', 'peak cutoff=4213 q=3.6 gain=-0.4dB', 'peak cutoff=6748 q=3.4 gain=-0.6dB', 'peak cutoff=12643 q=2.8 gain=-0.3dB'] if ON['amber_profile_14_coh12_27'] else []),
                        *(['peak cutoff=45 q=4.2 gain=-0.4dB', 'peak cutoff=61 q=3.8 gain=0.4dB', 'peak cutoff=97 q=3.8 gain=-0.7dB', 'peak cutoff=114 q=3.8 gain=0.4dB', 'peak cutoff=342 q=3.8 gain=0.4dB', 'peak cutoff=400 q=3.8 gain=-0.5dB', 'peak cutoff=641 q=3.8 gain=-0.6dB', 'peak cutoff=877 q=3.6 gain=-0.4dB', 'peak cutoff=1200 q=3.6 gain=-0.4dB', 'peak cutoff=1643 q=3.6 gain=0.3dB', 'peak cutoff=3078 q=3.6 gain=-0.6dB', 'peak cutoff=4213 q=3.6 gain=-0.4dB', 'peak cutoff=9237 q=3.2 gain=0.4dB', 'peak cutoff=10806 q=3.0 gain=-0.4dB'] if ON['amber_profile_14_coh12_28'] else []),
                        *(['peak cutoff=37 q=3.8 gain=0.3dB', 'peak cutoff=45 q=4.2 gain=-0.4dB', 'peak cutoff=61 q=3.8 gain=0.3dB', 'peak cutoff=83 q=3.8 gain=0.4dB', 'peak cutoff=97 q=3.8 gain=-0.5dB', 'peak cutoff=342 q=3.8 gain=0.4dB', 'peak cutoff=468 q=3.8 gain=0.6dB', 'peak cutoff=641 q=3.8 gain=-0.5dB', 'peak cutoff=1404 q=3.6 gain=0.3dB', 'peak cutoff=1922 q=3.6 gain=-0.4dB', 'peak cutoff=2249 q=3.6 gain=0.3dB', 'peak cutoff=3078 q=3.6 gain=-0.5dB', 'peak cutoff=3601 q=3.8 gain=0.6dB', 'peak cutoff=4213 q=3.6 gain=-0.4dB', 'peak cutoff=4930 q=3.6 gain=0.4dB'] if ON['amber_profile_15_coh11_29'] else []),
                        *(['peak cutoff=37 q=5.2 gain=0.3dB', 'peak cutoff=44 q=5.5 gain=-0.5dB', 'peak cutoff=71 q=4.0 gain=-0.4dB', 'peak cutoff=83 q=4.2 gain=0.3dB', 'peak cutoff=97 q=4.2 gain=-0.3dB', 'peak cutoff=114 q=4.0 gain=0.4dB', 'peak cutoff=547 q=3.8 gain=0.3dB', 'peak cutoff=1026 q=3.6 gain=-0.4dB', 'peak cutoff=1404 q=3.6 gain=0.2dB', 'peak cutoff=3078 q=3.6 gain=-0.4dB', 'peak cutoff=3601 q=3.8 gain=0.4dB', 'peak cutoff=4213 q=3.6 gain=-0.4dB', 'peak cutoff=14792 q=2.6 gain=0.4dB'] if ON['amber_profile_13_coh10_30'] else []),
                        *(['peak cutoff=37 q=5.5 gain=0.2dB', 'peak cutoff=44 q=5.5 gain=-0.2dB', 'peak cutoff=97 q=4.0 gain=-0.3dB', 'peak cutoff=213 q=3.8 gain=-0.3dB', 'peak cutoff=292 q=3.8 gain=-0.2dB', 'peak cutoff=1200 q=3.6 gain=0.3dB', 'peak cutoff=2631 q=3.6 gain=0.3dB', 'peak cutoff=3601 q=3.8 gain=0.2dB', 'peak cutoff=4930 q=3.6 gain=0.5dB', 'peak cutoff=10806 q=3.0 gain=-0.3dB'] if ON['amber_profile_10_coh10_31'] else []),
                        *(['peak cutoff=37 q=5.5 gain=0.3dB', 'peak cutoff=61 q=4.2 gain=0.2dB', 'peak cutoff=83 q=4.2 gain=0.2dB', 'peak cutoff=114 q=4.0 gain=0.3dB', 'peak cutoff=182 q=3.8 gain=0.3dB', 'peak cutoff=1026 q=3.6 gain=-0.5dB', 'peak cutoff=4213 q=3.6 gain=-0.2dB'] if ON['amber_profile_7_coh08_32'] else []),
                        *(['peak cutoff=37 q=5.5 gain=0.3dB', 'peak cutoff=44 q=5.5 gain=-0.2dB', 'peak cutoff=114 q=4.0 gain=0.2dB', 'peak cutoff=182 q=3.8 gain=0.2dB', 'peak cutoff=641 q=3.8 gain=-0.2dB', 'peak cutoff=1026 q=3.8 gain=-0.2dB', 'peak cutoff=1200 q=3.8 gain=0.4dB', 'peak cutoff=4930 q=3.6 gain=0.3dB', 'peak cutoff=14792 q=2.6 gain=0.2dB'] if ON['amber_profile_9_coh08_33'] else []),
                        *(['peak cutoff=61 q=4.2 gain=0.3dB', 'peak cutoff=182 q=3.8 gain=0.2dB', 'peak cutoff=641 q=3.8 gain=-0.2dB', 'peak cutoff=1026 q=4.0 gain=-0.4dB', 'peak cutoff=1200 q=4.0 gain=0.4dB', 'peak cutoff=2631 q=3.8 gain=-0.2dB', 'peak cutoff=4213 q=3.8 gain=-0.4dB', 'peak cutoff=4930 q=3.6 gain=0.2dB'] if ON['amber_profile_8_coh08_34'] else []),
                        *(['peak cutoff=44 q=5.5 gain=-0.2dB', 'peak cutoff=61 q=4.4 gain=0.2dB', 'peak cutoff=83 q=4.4 gain=0.2dB', 'peak cutoff=1026 q=4.0 gain=-0.2dB', 'peak cutoff=1200 q=4.0 gain=0.3dB', 'peak cutoff=4930 q=3.6 gain=0.2dB', 'peak cutoff=14792 q=2.6 gain=0.2dB'] if ON['amber_profile_7_coh06_35'] else []),
                        *(['peak cutoff=37 q=5.8 gain=0.3dB', 'peak cutoff=44 q=5.5 gain=-0.2dB', 'peak cutoff=61 q=4.4 gain=0.2dB', 'peak cutoff=641 q=3.8 gain=-0.2dB', 'peak cutoff=1026 q=4.0 gain=-0.2dB', 'peak cutoff=4213 q=3.8 gain=-0.2dB', 'peak cutoff=9237 q=3.0 gain=0.2dB'] if ON['amber_profile_7_coh06_36'] else []),
                        'lp cutoff=15500 q=0.7',
                    ] if ON['tenor_counter_eq_2'] else [
                        'hp cutoff=24',
                        'lowshelf cutoff=175 gain=3.5dB',
                        'peak cutoff=650 q=0.75 gain=-4.5dB',
                        'peak cutoff=3400 q=0.85 gain=-2.5dB',
                        'highshelf cutoff=10500 gain=-2.5dB',
                        'lp cutoff=15500 q=0.7',
                    ]
                )},
                *(['vinyl crackle=0.16 dust=0.14 noise=-68dB rumble=0.10 warp=2 wear=0.04 seed=2' if ON['vinyl_silk_air_7'] else 'vinyl crackle=0.16 dust=0.14 noise=-68dB rumble=0.10 warp=2 wear=0.18 seed=2'] if ON['headhunters_fx_rack_6'] else []),
            ],
        },
        'tracks': [
            {
                'name': 'kit', 'patch': ('tight-kit play.humanize.swing_drift=0.04' if ON['swing_drift_v4coda_8'] else 'tight-kit'), 'out': 'drums',
                'params': {'air': -2.0}, 'gain': '+6.5dB', 'pan': 0.0, 'auto': ARC_BAND,
                'fx': [LEV_FX],
                'notes': tracks['kit'],
            },
            {
                'name': 'congas', 'patch': 'congas', 'out': 'drums',
                'gain': '+6.5dB', 'pan': 0.26, 'auto': ARC_BAND,
                'fx': [{'type': 'eq', 'bands': ['hp cutoff=90', 'peak cutoff=680 q=0.9 gain=-4.5dB', 'lp cutoff=7000']}, LEV_FX],
                'notes': tracks['congas'],
            },
            {
                'name': 'fretless', 'patch': 'fretless',
                'gain': '+1.5dB', 'pan': 0.0, 'auto': ARC_SOLO,
                'fx': [{'type': 'eq', 'bands': [
                    'hp cutoff=30',
                    'lowshelf cutoff=130 gain=4.5dB',
                    'peak cutoff=175 q=1.1 gain=3.0dB',
                    'peak cutoff=680 q=0.8 gain=-7.5dB',
                    'lp cutoff=2400',
                ]}, LEV_FX],
                'notes': tracks['fretless'],
            },
            {
                'name': 'sub_pad', 'patch': 'sub',
                'gain': '+3.0dB', 'pan': 0.0, 'auto': ARC_BAND,
                'fx': [
                    {'type': 'eq', 'bands': ['hp cutoff=26', 'lp cutoff=115 q=0.7']},
                    *([{'type': 'phantom', 'cutoff': 110, 'harmonics': '-6dB'}] if ON['headhunters_fx_rack_6'] else []),
                    LEV_FX,
                ],
                'notes': tracks['sub_pad'],
            },
            {
                'name': 'rhodes_rot', 'patch': 'rhodes-rotary',
                'gain': '+15.0dB', 'pan': -0.28,
                'auto': ({**ARC_BAND, 'bp': {'points': [['0b', 0.0], [f'{t_vb0 - 0.5:g}b', 0.0], [f'{t_vb0 + 0.5:g}b', 0.45], [f'{t_vb1 - 0.5:g}b', 0.45], [f'{t_vb1 + 0.5:g}b', 0.0]]}} if ON['barberpole_vibes_arc_5'] else ARC_BAND),
                'fx': [
                    *([{'type': 'barberpole', 'bands': 4, 'low': 180, 'spacing': 1.0, 'cycle': '8bar', 'q': 2.2, 'spread': 0.4, 'mix': {'value': 0, 'mod': [{'src': 'auto.bp', 'amount': 1}]}}] if ON['barberpole_vibes_arc_5'] else []),
                    {'type': 'eq', 'bands': ['hp cutoff=95', 'lowshelf cutoff=210 gain=4.5dB', 'peak cutoff=182 q=1.2 gain=3.5dB', 'peak cutoff=700 q=0.7 gain=-7.0dB', 'peak cutoff=1350 q=1.0 gain=-3.0dB', 'lp cutoff=6800']},
                    LEV_FX,
                ],
                'notes': tracks['rhodes_rot'],
            },
            {
                'name': 'rhodes_dry', 'patch': 'rhodes',
                'gain': '+11.0dB', 'pan': -0.16, 'auto': ARC_SOLO,
                'fx': [
                    *([{'type': 'pump', 'on': 'kit.k', 'depth': '-3.5dB', 'attack': '2ms', 'release': '180ms', 'curve': 0.6}] if ON['headhunters_fx_rack_6'] else []),
                    {'type': 'eq', 'bands': ['hp cutoff=95', 'lowshelf cutoff=210 gain=4.0dB', 'peak cutoff=182 q=1.2 gain=3.0dB', 'peak cutoff=700 q=0.7 gain=-6.5dB', 'peak cutoff=1350 q=1.0 gain=-2.5dB', 'lp cutoff=7200']},
                    LEV_FX,
                ],
                'notes': tracks['rhodes_dry'],
            },
            {
                'name': 'vibes', 'patch': 'modal-vibes',
                'gain': '+8.0dB', 'pan': 0.34, 'auto': ARC_SOLO,
                'fx': [
                    {'type': 'eq', 'bands': ['hp cutoff=220', 'peak cutoff=750 q=0.8 gain=-4.5dB', 'lp cutoff=7600']},
                    {'type': 'reverb', 'kind': 'plate', 'decay': '2.0s', 'mix': 0.22, 'predelay': '18ms'},
                    LEV_FX,
                ],
                'notes': tracks['vibes'],
            },
            {
                'name': 'strat', 'patch': ('strat-quack synth.layers.0.mute=expr.pm*0.25' if ON['corywong_expr_skank_9'] else 'strat-quack'),
                'gain': '+8.5dB', 'pan': 0.42,
                'auto': ({**ARC_BAND, 'cp': {'points': [['0b', 0.0], [f'{t_pb0 - 0.5:g}b', 0.0], [f'{t_pb0 + 0.5:g}b', 0.50], [f'{t_pb1 - 0.5:g}b', 0.50], [f'{t_pb1 + 0.5:g}b', 0.0], [f'{t_so0 - 0.5:g}b', 0.0], [f'{t_so0 + 0.5:g}b', 0.50], [f'{t_so1 - 0.5:g}b', 0.50], [f'{t_so1 + 0.5:g}b', 0.0]]}} if ON['headhunters_fx_rack_6'] else ARC_BAND),
                'fx': [
                    *([{'type': 'chop', 'slices': 8, 'pattern': '0 . 2 2 _ 5 r6 7', 'mix': {'value': 0, 'mod': [{'src': 'auto.cp', 'amount': 1}]}}] if ON['headhunters_fx_rack_6'] else []),
                    {'type': 'eq', 'bands': ['hp cutoff=180', 'peak cutoff=750 q=0.9 gain=-4.5dB', 'peak cutoff=2800 q=1.2 gain=-3.0dB', 'lp cutoff=6800']},
                    LEV_FX,
                ],
                'notes': tracks['strat'],
            },
            {
                'name': 'starcaster', 'patch': 'starcaster-clean',
                'gain': '+14.0dB', 'pan': 0.18, 'auto': ARC_BAND,
                'fx': [{'type': 'eq', 'bands': ['hp cutoff=150', 'peak cutoff=720 q=0.9 gain=-4.5dB', 'lp cutoff=6500']}, LEV_FX],
                'notes': tracks['starcaster'],
            },
            {
                'name': 'flute', 'patch': 'mellotron-flute',
                'gain': '+6.5dB', 'pan': -0.14, 'auto': ARC_SOLO,
                'fx': [
                    {'type': 'eq', 'bands': ['hp cutoff=260', 'peak cutoff=800 q=0.9 gain=-3.5dB', 'lp cutoff=5200']},
                    {'type': 'reverb', 'kind': 'hall', 'decay': '2.2s', 'mix': 0.24},
                    LEV_FX,
                ],
                'notes': tracks['flute'],
            },
            {
                'name': 'trumpet', 'patch': 'trumpet-mute', 'out': 'brass',
                'gain': '+20.0dB', 'pan': -0.20, 'auto': ARC_SOLO,
                'fx': [LEV_FX],
                'notes': tracks['trumpet'],
            },
            {
                'name': 'tenor', 'patch': 'tenor-sax-synth', 'out': 'brass',
                'gain': '+20.5dB', 'pan': 0.22, 'auto': ARC_SOLO,
                'fx': [LEV_FX],
                'notes': tracks['tenor'],
            },
            {
                'name': 'horns', 'patch': 'horn-section', 'out': 'brass',
                'gain': '+18.0dB', 'pan': 0.0, 'auto': ARC_BAND,
                'fx': [LEV_FX],
                'notes': tracks['horns'],
            },
        ],
    }
    if ON['detour_7_2'] or ON['solo_blowout_2']:
        song['tracks'].append({
            'name': 'wah', 'patch': 'lead-wah',
            'gain': '+8.5dB', 'pan': 0.24, 'auto': ARC_SOLO,
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=180', 'peak cutoff=680 q=0.9 gain=-3.0dB', 'lp cutoff=6200']}, LEV_FX],
            'notes': tracks['wah'],
        })
    if ON['duffing_synthbass_3']:
        d_tr = {
            'name': 'duff', 'patch': 'duffing-bass',
            'gain': '+2.0dB' if ON['talkbox_duffing_5'] else '0.0dB', 'pan': -0.14, 'auto': ARC_BAND,
            'fx': [
                *([{'type': 'formant', 'q': 4.5, 'mix': 0.45, 'vowel': {'value': 2, 'mod': [{'src': 'lfo.v', 'amount': 2}]}}] if ON['talkbox_duffing_5'] else []),
                {'type': 'eq', 'bands': ['hp cutoff=65', 'peak cutoff=340 q=1.1 gain=2.0dB', 'lp cutoff=2600']},
                LEV_FX,
            ],
            'notes': tracks['duff'],
        }
        if ON['talkbox_duffing_5']:
            d_tr['lfo'] = {'v': {'wave': 'sine', 'rate': '1/2'}}
        song['tracks'].append(d_tr)
    if ON['farfisa_head_funk_4']:
        f_tr = {
            'name': 'farfisa', 'patch': 'farfisa',
            'gain': '+14.0dB' if ON['talkbox_duffing_5'] else '+15.0dB', 'pan': -0.26, 'auto': ARC_SOLO,
            'fx': [
                *([{'type': 'formant', 'q': 4.0, 'mix': 0.40, 'vowel': {'value': 2, 'mod': [{'src': 'lfo.v', 'amount': 2}]}}] if ON['talkbox_duffing_5'] else []),
                {'type': 'eq', 'bands': ['hp cutoff=220', 'peak cutoff=1800 q=1.0 gain=-2.5dB', 'lp cutoff=5600']},
                LEV_FX,
            ],
            'notes': tracks['farfisa'],
        }
        if ON['talkbox_duffing_5']:
            f_tr['lfo'] = {'v': {'wave': 'sine', 'rate': '1/2'}}
        song['tracks'].append(f_tr)
    if ON['log_drum_pocket_4']:
        song['tracks'].append({
            'name': 'logd', 'patch': 'log-drum', 'out': 'drums',
            'gain': '+4.0dB', 'pan': 0.14, 'auto': ARC_BAND,
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=40', 'lp cutoff=1900']}, LEV_FX],
            'notes': tracks['logd'],
        })
    if ON['euclid_funk_t3v5_10']:
        # Living generative Euclidean conga polyrhythm (unlocks euclid + choices + chance -> Warm Angle systems 6/17!!)
        song['tracks'].append({
            'name': 'euc_conga', 'patch': 'congas', 'out': 'drums',
            'gain': '-2.5dB', 'pan': -0.34, 'at': f'{t_pb0:g}b',
            'score': '[ o(5,16)/16@78 (lo|o|sl)/16@70?0.65 . (o|lo)/16@74 sl/16@68?0.55 . (lo|o)/16@72 . ]x16',
        })
    if ON['markov_vibes_t5v5_11']:
        t_st0, _ = sec_t['solo_trade']
        song['tracks'].append({
            'name': 'vibes_mkv', 'patch': 'modal-vibes',
            'gain': '-2.0dB', 'pan': 0.36, 'at': f'{t_st0:g}b',
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=340', 'lp cutoff=7800']}],
            'gen': {'type': 'markov', 'from': 'D5 F5 G5 A5 C6 D6 C6 A5 G5 F5', 'order': 1, 'n': 48, 'len': '1/2'},
        })
    if ON['t1v6_brecker_sax_12'] or ON['headA_headhunters_duet_13'] or ON['vibesbridge_t3v6_yaman_13'] or ON['groove_scofield_medeski_14'] or ON['coda11_t7v6_aurora_tag_14'] or ON['pocketb_t1v7_rtf_hook_15'] or ON['detour7_t3v7_yaman_tihai_15'] or ON['solotrade_brecker_chase_16'] or ON['vibesbridge_t7v7_nordic_bell_16'] or ON['heada_t7v8_nordic_horn_17'] or ON['shouttag_t1v8_brecker_fire_17'] or ON['intro_t1v9_canterbury_bell_18'] or ON['coda4_t3v9_glock_sunset_18'] or ON['groove_t3v10_konnakol_counter_19'] or ON['shout_t5v10_ethio_callresp_19'] or ON['heada_t1v11_holdsworth_counter_20'] or ON['detour7_t1v12_lydian_turn_21'] or ON['heada_shout_t5v12_kemet_twin_22'] or ON['coda11_t7v12_aurora_guitar_22']:
        song['tracks'].append({
            'name': 'amber_sax', 'patch': 'alto-sax', 'out': 'brass',
            'gain': '+14.0dB', 'pan': 0.26,
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=220', 'lp cutoff=6200']}, {'type': 'reverb', 'kind': 'plate', 'decay': '1.6s', 'mix': 0.22}],
            'notes': tracks['amber_sax'],
        })
    v36_any = ON['heada_shout_t1v26_copper_life_twin_36'] or ON['groove_shouttag11_t7v25_aurora_ca_twin_36'] or ON['amber_profile_7_coh06_36']
    v35_any = ON['heada_shout_t1v25_copper_machine_twin_35'] or ON['detour7_shouttag11_t7v24_aurora_life_twin_35'] or ON['amber_profile_7_coh06_35']
    v34_any = ON['heada_shout_t1v24_copper_markov_twin_34'] or ON['groove_shouttag11_t3v24_shakti_markov_twin_34'] or ON['amber_profile_8_coh08_34']
    v33_any = ON['heada_shout_t1v23_copper_ca_twin_33'] or ON['detour7_shouttag11_t3v23_shakti_ca_twin_33'] or ON['amber_profile_9_coh08_33']
    v32_any = ON['pocket_solo_t1v22_copper_walk_twin_32'] or ON['groove_shouttag11_t3v21_shakti_lsys_twin_32'] or ON['amber_profile_7_coh08_32']
    v31_any = ON['heada_shout_t1v21_copper_life_twin_31'] or ON['detour7_shouttag11_t3v20_shakti_life_twin_31'] or ON['amber_profile_10_coh10_31']
    v30_any = ON['heada_shout_t1v20_copper_lsys_twin_30'] or ON['pocket_solo_t3v19_shakti_drone_twin_30'] or ON['amber_profile_13_coh10_30']
    v29_any = ON['pocket_solo_t5v18_addis_vosim_twin_29'] or ON['detour7_shouttag11_t7v18_aurora_cloud_twin_29'] or ON['amber_profile_15_coh11_29']
    v28_any = ON['pocket_solo_t3v17_shakti_bell_twin_28'] or ON['heada_shout_t7v17_aurora_twin_28'] or ON['amber_profile_14_coh12_28']
    v27_any = ON['pocket_solo_t3v16_shakti_glock_twin_27'] or ON['groove_shouttag11_t7v16_aurora_twin_27'] or ON['amber_profile_14_coh12_27']
    v26_any = ON['heada_shout_t1v16_copper_cello_twin_26'] or ON['detour7_coda11_t7v15_nordic_twin_26'] or ON['amber_profile_12_coh13_26']
    v25_any = ON['pocket_solo_t1v15_brecker_twin_25'] or ON['groove_shouttag11_t5v15_addis_twin_25'] or ON['amber_profile_12_coh13_25']
    v24_any = ON['heada_shout_t1v14_copper_twin_24'] or ON['detour7_t3v14_shakti_meridian_24'] or ON['amber_profile_9_coh15_24']
    v23_any = ON['pocket_solo_t1v13_copper_twin_23'] or ON['vibesbridge_t5v13_addis_brass_23'] or ON['amber_profile_8_coh18_23']
    v22_any = ON['heada_shout_t5v12_kemet_twin_22'] or ON['coda11_t7v12_aurora_guitar_22'] or ON['amber_profile_14_coh22_22']
    v21_any = ON['detour7_t1v12_lydian_turn_21'] or ON['vibesbridge_t7v11_aurora_halo_21'] or ON['amber_profile_13_coh24_21']
    v20_any = ON['heada_t1v11_holdsworth_counter_20'] or ON['pocket_solo_t3v11_sitar_twin_20'] or ON['amber_profile_13_coh28_20']
    v19_any = ON['groove_t3v10_konnakol_counter_19'] or ON['shout_t5v10_ethio_callresp_19'] or ON['amber_profile_12_coh30_19']
    v18_any = ON['intro_t1v9_canterbury_bell_18'] or ON['coda4_t3v9_glock_sunset_18'] or ON['amber_ultra_12_coh40_18']
    v17_any = ON['heada_t7v8_nordic_horn_17'] or ON['shouttag_t1v8_brecker_fire_17'] or ON['amber_ultra_14_coh45_17']
    v16_any = ON['solotrade_brecker_chase_16'] or ON['vibesbridge_t7v7_nordic_bell_16'] or ON['amber_ultra_16_coh52_16']
    v15_any = ON['pocketb_t1v7_rtf_hook_15'] or ON['detour7_t3v7_yaman_tihai_15'] or ON['amber_ultra_18_bv100_15']
    v14_any = ON['groove_scofield_medeski_14'] or ON['coda11_t7v6_aurora_tag_14'] or ON['amber_crystal_19_lock_14']
    v13_any = ON['headA_headhunters_duet_13'] or ON['vibesbridge_t3v6_yaman_13'] or ON['amber_crystal_18_bv100_13']
    v12_any = ON['shout_tower_of_power_12'] or ON['t1v6_brecker_sax_12'] or ON['amber_flat38_1643_12']
    v11_any = ON['detour7_scofield_cadence_11'] or ON['markov_vibes_t5v5_11'] or ON['amber_crystal_38_11']
    v10_any = ON['brecker_shout_head_10'] or ON['euclid_funk_t3v5_10'] or ON['amber_flat44_air_10']
    v9_any = ON['scofield_unison_trade_9'] or ON['corywong_expr_skank_9'] or ON['amber_sub38_lock_9']
    v8_any = ON['pocket_organ_duel_8'] or ON['swing_drift_v4coda_8'] or ON['amber_12k_flat38_8']
    v7_any = ON['heada_halftime_pocket_7'] or ON['silk_tanpura_answer_7'] or ON['vinyl_silk_air_7']
    v6_any = ON['brecker_trade_shout_6'] or ON['headhunters_fx_rack_6'] or ON['amber_sub_air_6']
    v5_any = ON['talkbox_duffing_5'] or ON['horn_soli_tag_5'] or ON['barberpole_vibes_arc_5']
    v4_any = ON['farfisa_head_funk_4'] or ON['log_drum_pocket_4'] or ON['silk_foreshadow_coda_4']
    v3_any = ON['copper_quote_bridge_3'] or ON['duffing_synthbass_3'] or ON['pocket_chromatic_reharm_3']
    if v36_any:
        song['about'] = song['about'].replace(' v1.', ' v36 (matched pure off-beat sixteenth 11/8 Brecker/Canterbury twin across head_a & shout bars 8-15 answering t1 v26, Nordic-ECM 11/8 twin across groove bars 0-7 & shout_tag bars 0-3 answering t7 v25, and 7-band spaced album-profile cohesion EQ).')
    elif v35_any:
        song['about'] = song['about'].replace(' v1.', ' v35 (matched pure off-beat sixteenth 11/8 Brecker/Canterbury twin across head_a & shout bars 0-7 answering t1 v25, pure off-beat sixteenth 7/8 & 11/8 Nordic-ECM twin across detour_7 & shout_tag answering t7 v24, and 7-band spaced album-profile cohesion EQ).')
    elif v34_any:
        song['about'] = song['about'].replace(' v1.', ' v34 (matched pure off-beat sixteenth 11/8 Brecker/Canterbury twin across head_a & shout bars 8-15 answering t1 v24, pure off-beat sixteenth 11/8 Shakti/Yaman twin across groove & shout_tag answering t3 v24, and 8-band spaced album-profile cohesion EQ).')
    elif v33_any:
        song['about'] = song['about'].replace(' v1.', ' v33 (Law-75 matched dotted-eighth/5-sixteenth off-grid 11/8 Brecker/Canterbury twin across head_a & shout bars 0-7 answering t1 v23, dotted-eighth/5-sixteenth off-grid 7/8 & 11/8 Shakti/Yaman twin across detour_7 & shout_tag answering t3 v23, and 9-band spaced album-profile cohesion EQ).')
    elif v32_any:
        song['about'] = song['about'].replace(' v1.', ' v32 (Law-75 matched dotted-eighth/5-sixteenth syncopated 4/4 Brecker/Canterbury twin across pocket_b & solo_trade bars 0-3 answering t1 v22, Law-75 matched dotted-eighth/5-sixteenth syncopated 11/8 Shakti/Yaman twin across groove bars 0-7 & shout_tag bars 0-3 answering t3 v21, and 7-band spaced album-profile cohesion EQ).')
    elif v31_any:
        song['about'] = song['about'].replace(' v1.', ' v31 (Law-75 matched swing-syncopated alternating 11/8 Brecker/Canterbury twin across head_a & shout bars 8-15 answering t1 v21, Law-75 matched swing-syncopated odd-meter Shakti/Yaman twin across detour_7 & shout_tag bars 0-3 answering t3 v20, and 10-band spaced album-profile cohesion EQ).')
    elif v30_any:
        song['about'] = song['about'].replace(' v1.', ' v30 (Law-75 matched alternating 11/8 Brecker/Canterbury twin across head_a & shout bars 0-7 answering t1 v20, Law-75 matched alternating 4/4 Shakti/Yaman twin across pocket_b & solo_trade bars 12-15 answering t3 v19, and 13-band spaced album-profile cohesion EQ).')
    elif v29_any:
        song['about'] = song['about'].replace(' v1.', ' v29 (Law-75 matched alternating 4/4 Ethio-Tezeta twin across pocket_b & solo_trade bars 8-11 answering t5 v18, Law-75 matched odd-meter Nordic-ECM twin across detour_7 & shout_tag answering t7 v18, and 15-band spaced album-profile cohesion EQ).')
    elif v28_any:
        song['about'] = song['about'].replace(' v1.', ' v28 (Law-75 matched alternating 4/4 Shakti/Yaman twin across pocket_b & solo_trade bars 0-3 answering t3 v17, Law-75 matched alternating 11/8 Nordic-ECM twin across head_a & shout bars 8-15 answering t7 v17, and 14-band spaced album-profile cohesion EQ).')
    elif v27_any:
        song['about'] = song['about'].replace(' v1.', ' v27 (Law-75 matched alternating 4/4 Shakti/Yaman twin across pocket_b & solo_trade bars 4-7 answering t3 v16, Law-75 matched full-section alternating 11/8 Nordic-ECM twin across groove & shout_tag answering t7 v16, and 14-band spaced album-profile cohesion EQ).')
    elif v26_any:
        song['about'] = song['about'].replace(' v1.', ' v26 (Law-75 matched alternating 11/8 Brecker/Canterbury twin across head_a & shout bars 0-7 answering t1 v16, Law-75 matched full-section odd-meter Nordic-ECM twin across detour_7 & coda_11 answering t7 v15, and 12-band spaced album-profile cohesion EQ).')
    elif v25_any:
        song['about'] = song['about'].replace(' v1.', ' v25 (Law-75 matched alternating 4/4 Brecker/Canterbury twin across pocket_b & solo_trade bars 8-11 answering t1 v15, Law-75 matched full-section alternating 11/8 Ethio-Tezeta twin across groove & shout_tag answering t5 v15, and 12-band spaced album-profile cohesion EQ).')
    elif v24_any:
        song['about'] = song['about'].replace(' v1.', ' v24 (Law-75 matched alternating 11/8 Brecker/Holdsworth twin across head_a & shout bars 8-15 answering t1 v14, 7/8 Shakti/Yaman counterpoint in detour_7 answering t3 v14, and 9-band spaced album-profile cohesion EQ).')
    elif v23_any:
        song['about'] = song['about'].replace(' v1.', ' v23 (Law-75 matched alternating 4/4 Copper-Horizon twin across pocket_b & solo_trade bars 12-15 answering t1 v13, 6/4 Ethio-Tezeta horns+starcaster+vibes call-and-response in vibes_bridge bars 8-11 answering t5 v13, and 14-band spaced album-profile cohesion EQ).')
    elif v22_any:
        song['about'] = song['about'].replace(' v1.', ' v22 (Law-75 matched alternating 11/8 Ethio-Tezeta twin across head_a & shout bars 0-7 answering t5 v12, Nordic-ECM starcaster+flute+amber_sax aurora counterpoint across coda_11 bars 0-5 answering t7 v12, and 14-band album-profile cohesion EQ).')
    elif v21_any:
        song['about'] = song['about'].replace(' v1.', ' v21 (Dbmaj9#11->Bmaj9#11 7/8 Lydian flute+starcaster+sax turn in detour_7 bars 0-6 answering t1 v12, Nordic-Lydian 6/4 flute+vibes+starcaster aurora halo in vibes_bridge bars 4-7 answering t7 v11, and 13-band mathematical album-profile cohesion EQ).')
    elif v20_any:
        song['about'] = song['about'].replace(' v1.', ' v20 (Holdsworth 11/8 starcaster+flute+octave-sax counter-melody in head_a bars 8-15 answering t1 v11, Law-75 matched Raag-Yaman starcaster+flute+vibes twin across pocket_b & solo_trade answering t3 v11, and 13-band mathematical album-profile cohesion EQ).')
    elif v19_any:
        song['about'] = song['about'].replace(' v1.', ' v19 (Shakti/Weather-Report 11/8 konnakol flute+vibes+sax counter-hook in groove answering t3 v10, Brecker-meets-Addis 11/8 call-and-response in shout bars 8-15 answering t5 v10, and 12-band mathematical album-profile cohesion EQ).')
    elif v18_any:
        song['about'] = song['about'].replace(' v1.', ' v18 (crystalline Canterbury flute+octave-sax pickup in intro answering t1 v9, shimmering Indo-Lydian flute+sax sunset bridge in coda_4 handing into t3 v9, and 12-band ALL 38/38 +-1.5 dB ultra-cohesion lock).')
    elif v17_any:
        song['about'] = song['about'].replace(' v1.', ' v17 (warm Nordic-Lydian octave alto-sax+flute+horns chorale in head_a answering t7 v8, explosive Brecker/Tower-of-Power octave sax+flute climax in shout_tag answering t1 v8, and 10-band ALL 38/38 +-1.6 dB ultra-cohesion lock).')
    elif v16_any:
        song['about'] = song['about'].replace(' v1.', ' v16 (fiery Brecker/Scofield octave alto-sax+horns trading chase in solo_trade, Nordic-Lydian alto-sax+flute+vibes aria in vibes_bridge answering t7 v7, and 8-band ALL 38/38 +-1.7 dB ultra-cohesion polish).')
    elif v15_any:
        song['about'] = song['about'].replace(' v1.', ' v15 (Return-to-Forever unison funk hook in pocket_b answering t1 v7, Raag-Yaman #4 Lydian triple-tihai alto-sax+vibes dialogue in detour_7 answering t3 v7, and ultra-crystal +-1.8 dB spectrum polish).')
    elif v14_any:
        song['about'] = song['about'].replace(' v1.', ' v14 (electric Scofield/Medeski 11/8 Farfisa+wah+sax funk break in groove, cross-album Nordic-funk aurora sign-off in coda_11 answering t7 v6, and ALL 38/38 +-1.9 dB crystal lock).')
    elif v13_any:
        song['about'] = song['about'].replace(' v1.', ' v13 (Herbie-Headhunters/Brecker 11/8 wah+alto-sax+flute call-and-response in head_a, floating Raag Yaman Lydian sax+flute+vibes chamber dialogue in vibes_bridge answering t3 v6 & t5 v6, and ALL 38/38 +-1.9 dB crystal lock).')
    elif v12_any:
        song['about'] = song['about'].replace(' v1.', ' v12 (Tower-of-Power/Snarky-Puppy 11/8 unison horn+wah breakdown in shout_tag pushing bv 100/100, physical alto-sax duet in solo_trade answering t1 v6 brecker_sax_duel_6, and ALL 38/38 +-2.0 dB crystal lock).')
    elif v11_any:
        song['about'] = song['about'].replace(' v1.', ' v11 (Scofield/Brecker 7/8 unison horn + guitar funk cadence in detour_7, generative Markov vibraphone in solo_trade + Afro-jazz Kemet stabs in pocket_b answering t5 v5, and +-2.0 dB crystal 38/44 lock).')
    elif v10_any:
        song['about'] = song['about'].replace(' v1.', ' v10 (Brecker/Snarky-Puppy 11/8 horn-section unison shout-hook in head_a, living generative Euclidean/choices/chance conga polyrhythm unlocking Warm Angle systems 6/17 + t3 v5 Raag Bansuri/Shehnai answer, and +-2.0 dB flat-44 air lock).')
    elif v9_any:
        song['about'] = song['about'].replace(' v1.', ' v9 (Scofield wah-guitar + log-drum funk call-and-response in solo_trade, per-note Cory-Wong palm-mute expr on strat completing 8/8 pitch + Quadruple-100 Crown, and 38/1922 Hz studio lock).')
    elif v8_any:
        song['about'] = song['about'].replace(' v1.', ' v8 (blazing Headhunters Rhodes-vs-Farfisa call-and-response break in pocket_b bars 8-11, organic kit swing_drift + t1/t3 v4 chromatic coda answer, and 12.6 kHz flat-38 studio shimmer).')
    elif v7_any:
        song['about'] = song['about'].replace(' v1.', ' v7 (Weather-Report half-time singing-fretless breakdown in head_a bars 4-7, t3 v3 Silk & Tabla sawal-jawab vibes/starcaster answers + brass autolevel, and 12.6 kHz vinyl silk air).')
    elif v6_any:
        song['about'] = song['about'].replace(' v1.', ' v6 (Brecker-Brothers 11/8 trading-2s shout showdown, Headhunters FX rack — kick pump, chopped starcaster, phantom sub harmonics & 1974 vinyl patina — plus 38/114/12.6k studio polish).')
    elif v5_any:
        song['about'] = song['about'].replace(' v1.', ' v5 (formant talkbox duffing-bass & Farfisa + t5 M5a detour_7 answer, roaring 4-bar 11/8 big-band horn-soli tag, rising barberpole vibes_bridge + deep concert arc).')
    elif v4_any:
        song['about'] = song['about'].replace(' v1.', ' v4 (groove stop-time + 70s Farfisa funk riffs, Amapiano log-drum pocket, t3 Silk & Tabla M3a foreshadowing in coda_11).')
    elif v3_any:
        song['about'] = song['about'].replace(' v1.', ' v3 (t1 Copper Horizon M1a quote in vibes_bridge, Headhunters duffing-bass funk layer, chromatic pocket_b reharm).')
    elif any(ON.values()):
        song['about'] = song['about'].replace(' v1.', ' v2 (7/8 wah-lead detour, half-time/band-stop solo blowout, independent tenor counterpoint).')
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
    ap = argparse.ArgumentParser(description="Generate chirpers13-t2 'Amber Detour'.")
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
    song = compose()
    write_yaml(song, a.out)

if __name__ == '__main__':
    main()
