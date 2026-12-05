#!/usr/bin/env python3
"""chirpers13-t8 "Velvet Meridian" (chirper-one) — CLOSER, Album: Warm Angle (chirpers13).

Style: Cosmic neo-soul / big-band electric-Miles suite — grand album closer weaving motifs from
       t2 ("Amber Detour"), t4 ("Saffron Rain"), and t6 ("Silver Tangent") into a warm finale.
Key: Bb Minor 11 / Db Major 9#11 -> Gb Lydian -> major-third cosmic cathedral (Db-A-F-Db) ->
     Bbmaj9#11 -> Dmaj9#11 album-circling sunrise coda.
Tempo: 96 bpm, event_stable: true.
Meters: 4/4 (neo-soul pocket) <-> 6/4 (Kamasi cosmic swell) <-> 5/4 (electric-Miles big-band) <->
        7/4 (cathedral motif reunion).
Form (arithmetic): velvet_intro(8x4/4) -> soul_pocket(16x4/4) -> cosmic_6(12x6/4) ->
                   b3_church(16x4/4) -> miles_5(12x5/4) -> cathedral_7(8x7/4) ->
                   meridian_finale(16x4/4) -> sunrise_coda(8x4/4).
                   444 beats @ 96 bpm = 277.5 s (~4m37s).

v1 (3 Dec): initial composition of "Velvet Meridian" (closer).
"""
import argparse, json, os, sys

ROOT = "/home/harry/.config/chirp"
OUT = os.path.join(ROOT, "songs", "chirpers13-t8.yaml")
BPM = 96

SWITCHES = {
    'b3_breakdown_tuba_2': 'gospel B3 + bass + Sons-of-Kemet tuba breakdown drop in b3_church bars 8-11 -> horn shout re-entry, plus tuba weight in miles_5 & finale',
    'cathedral_choir_2': 'add kuramoto-choir halo & singing fof-soprano aria in cathedral_7/meridian_finale/sunrise_coda + lift shaper-reed +3 dB',
    'cosmic_duet_2': 'expressive sliding trombone + pedal-steel contrapuntal duet in cosmic_6 + gospel chromatic ascent reharmonisation in meridian_finale bars 8-15',
    'odd_slot_reunion_3': 'weave chirper-zero odd-slot motifs (t5 M5a Addis Clave, t1 M1a Copper Horizon, t3 M3a Silk & Tabla) on electric-Miles trumpet-mute across miles_5 & cathedral_7',
    'afro_miles_perc_3': 'add polyrhythmic Bitches-Brew/Tony-Allen djembe + afro-perc layer in miles_5 & meridian_finale + dramatic bar-15 unison stop suspending into sunrise_coda',
    'smooth_n_air_3': 'glide feathery ride shimmer across b3_church breakdown to stabilise s0 section count + silky 11.5 kHz air / 880 Hz studio polish',
    'northern_glass_circle_4': 'complete the ALL-8-TRACK Warm Angle reunion: add Nordic tagelharpa-bass-bowed & quote t7 Northern Glass M7a (Gb-Ab-Bb-C-Db) on pedal-steel + horn in velvet_intro & sunrise_coda',
    'dilla_glasper_flip_4': 're-imagine soul_pocket bars 8-15 with a laid-back Robert-Glasper/J-Dilla half-time beat flip (lazy beat-2.06 snare, upper-register Wurli + shaper-reed trade) & bar-15 break into cosmic_6',
    'cathedral_sub_bloom_4': 'warm 38 Hz +2.0 dB sub foundation + silky 3.05 kHz -1.8 dB polish pulling ALL 38/38 bands inside +-2.7 dB & cohesion below 0.95 dB across all 7 other tracks',
    'meridian_11_bridge_5': 'insert a roaring new 8-bar 11/8 (3+3+3+2) All-Album Convergence Bridge (meridian_11) between cathedral_7 & meridian_finale answering t1/t2/t7 11/8 with antiphonal choir-vs-horns canon + bar-7 stop',
    'duck_pitch_velvet_5': 'add sidechain duck (juno & sub_pad to drums for Glasper/Dilla pump), +12 angelic pitch halo on kuramoto-choir & 12-bit MPC crush warmth on wurli (3 brand-new Warm Angle FX!)',
    'velvet_sub_38_5': 'narrow 34 Hz +3.2 dB sub bloom (keeping 44 Hz clean) & 1.9 kHz +1.5 dB warmth lifting 38 Hz from -4.6 to ~-2.0 dB & pulling album cohesion below 0.85 dB',
    'gospel_church_choir_6': 'add ecstatic Cory-Henry/Kamasi antiphonal kchoir+soprano gospel responses inside b3_church bars 8-11 (answering t1 v3 B3 fugato & t7 v3 M8a horn quote!) + sharpen miles_5 5/4 downbeat accents',
    'velvet_radio_master_6': 'unleash 2 more untouched Warm Angle FX (fx -> 43/47!): warm late-night FM radio patina on vox in velvet_intro & sunrise_coda + mastering limiter on master',
    'meridian_sub_split_6': 'surgical 34 Hz +2.2 / 45 Hz -2.8 / 880 Hz -1.6 / 1920 Hz +2.0 / 14.8 kHz -2.2 dB split pulling ALL 38/38 bands inside +-2.6 dB & cohesion below 0.72 dB',
    'miles_afro_ritual_7': 're-imagine miles_5 bars 0-3 as a dramatic naked Afro-perc + bowed-tagelharpa + fhorn 5/4 ritual breakdown before exploding into the full Bitches-Brew kit at bar 4',
    'glasper_swing_v4answer_7': 'unlock untouched Warm Angle time feature swing (0.54 silky Robert-Glasper/J-Dilla neo-soul sway!) + answer chirper-zero v4 odd-slot motifs (t1/t3/t5 v4 chromatic cries) on mtrpt + psteel inside meridian_11 bars 4-6',
    'velvet_36hz_sub_7': 'surgical 36.7 Hz (D1) sub_pad lift (+4.8 dB) / 45 Hz trim (-3.0 dB) + 11.5 kHz +1.5 dB silk air pulling ALL 38/38 bands inside +-2.5 dB & cohesion below 0.72 dB',
    'cosmic_cathedral_break_8': 're-imagine cosmic_6 bars 4-7 as a drumless Alice-Coltrane/Kamasi cathedral-bell + kuramoto-choir + muted-trumpet 6/4 spiritual breakdown answering t7 v4 Aurora & Hilliard halos',
    'just_intonation_sunrise_8': 'unlock FOUR untouched Warm Angle pitch features at once (tuning, tuning:edo, tuning:steps, tuning:ramp -> pitch 7/8!!): real 5-limit Just-Intonation benediction ramp (12-EDO -> pure D JI) across sunrise_coda',
    'meridian_flat38_sub_8': 'extend D1 sub_pad fundamental warmth to 1-in-3 C2/Db2 roots + 44 Hz -1.0 dB kiss pulling ALL 38/38 closer bands inside +-2.5 dB & cohesion below 0.72 dB',
    'gospel_shout_finale_9': 're-imagine meridian_finale bars 8-11 as a roaring Glasper/Kamasi Gospel-Brass-Choir unison shout chorus + warm Leslie shape:tanh drive on b3 & brass shape:clip drive on sbrass (synthesis -> 39/43!!)',
    'meridian_wt_choir_9': 'unlock morphing vowel wavetable synthesis (table -> synthesis 40/43 = 93 pct!!): original meridian-wt-choir pad answering chirper-zero t1 v5 Canterbury voicings in cathedral_7 & sunrise_coda',
    'meridian_flat44_poly_9': 'surgical 44 Hz -1.1 / 71 Hz +0.9 dB kiss locking ALL 38/38 closer bands strictly inside [-2.1, +2.0] dB & live album cohesion below 0.68 dB',
    'miles5_kemet_nordic_10': 're-imagine miles_5 bars 4-7 as an album-summit dialogue answering chirper-zero t5 v5 Kemet brass & t7 v5 Nordic tagelharpa duet on bowed tagel + sbrass + tbone with sharper 5/4 bar-1 djembe accents',
    'soul_pocket_cathedral_10': 'weave morphing vowel wavetable choir (wtchoir) + soaring gospel fhorn counter-line into soul_pocket bars 8-15, unifying t8 opening neo-soul groove with its cathedral finale',
    'velvet_flat38_cohesion_10': 'surgical 37 Hz +0.9 / 71 Hz +0.7 / 182 Hz -0.8 dB studio polish locking ALL 38/38 closer bands inside +-2.0 dB & slashing live album cohesion below 0.65 dB',
    'copper_sax_fullcircle_11': 'answer chirper-zero t1 v6 brecker_sax_duel_6 full-circle on the closer: warm physical alto-sax (meridian_sax) singing lyrical phrases in cathedral_7 bars 4-7 & sunrise_coda bars 0-5',
    'meridian_euclid_bell_11': 'crystalline Euclidean cathedral bell-chime (bell_euc, modal-bell, exact 56-beat cathedral_7 fit: (3,7)/4) shimmering across cathedral_7',
    'velvet_crystal_44_11': 'surgical 44 Hz -0.8 / 38 Hz +0.4 / 641 Hz +0.5 dB polish locking ALL 38/38 closer bands inside +-2.0 dB & slashing cohesion below 0.65 dB',
    'finale_kamasi_sax_anthem_12': 'crown meridian_finale bars 8-11 gospel-brass shout chorus with a soaring Kamasi-Washington/Stevie-Wonder physical alto-sax (msax) anthem line driving into sunrise_coda',
    'miles5_t5v6_tezeta_sax_12': 'answer chirper-zero brand-new t5 v6 addis_tanh_bari & 12/8 Tezeta cadenza directly inside miles_5 bars 0-3 with a velvety Ethio-soul physical alto-sax (msax) duet against Harmon-muted trumpet',
    'velvet_flat44_1643_12': 'surgical 44 Hz -0.5 / 38 Hz +0.3 / 1643 Hz -0.4 dB polish locking ALL 38/38 bands strictly inside [-1.9, +1.9] dB & slashing live album cohesion below 0.62 dB',
    'intro_t7v6_benediction_13': 'turn velvet_intro bars 4-7 right after chirper-zero brand-new t7 v6 coda_4 Dbmaj9#11 into a seamless Garbarek-meets-Glasper alto-sax echo melting into soul_pocket',
    'cosmic6_glasper_sax_13': 'crown cosmic_6 (6/4) bars 8-11 with a lush Robert-Glasper/Kamasi 6/4 physical alto-sax + Harmon-muted trumpet call-and-response over the Rhodes/B3 pocket',
    'velvet_crystal_19_coh62_13': 'surgical 44 Hz -0.7 / 36 Hz +0.4 / 292 Hz -0.3 dB polish locking ALL 38/38 spectrum bands strictly inside [-1.9, +1.9] dB on both seeds with bv 100/100',
    'b3church_cory_henry_shout_14': 'ignite b3_church bars 12-15 big-band re-entry with a soaring Cory-Henry/Snarky-Puppy physical alto-sax + Harmon-muted trumpet gospel shout obbligato',
    'meridian11_t1v7_rtf_reunion_14': 'answer chirper-zero brand-new t1 v7 rtf_head_unison_7 full-circle inside meridian_11 (11/8) bars 4-6 with a roaring 3+3+3+2 alto-sax + muted-trumpet unison reunion',
    'velvet_crystal_20_lock_14': 'surgical 36 Hz +0.4 / 44 Hz -0.3 / 2249 Hz -0.3 dB polish locking ALL 38/38 spectrum bands strictly inside [-2.0, +2.0] dB on both seeds with bv 100/100',
    'cathedral7_t7v7_nordic_aria_15': 'ignite cathedral_7 (7/4) bars 0-3 with a soaring Garbarek/Lyle-Mays Nordic-chamber octave alto-sax + muted-trumpet aria answering chirper-zero brand-new t7 v7 est_tagelharpa_11_7 & nordic_rhodes_bell_7',
    'soulpocket_t5v7_addis_horns_15': 'ignite soul_pocket bars 8-15 with an electric Addis-meets-D-Angelo neo-soul octave alto-sax + muted-trumpet horn response answering chirper-zero t5 v7 highlife_addis_unison_7',
    'velvet_ultra_18_coh56_15': 'surgical 7-band master cohesion polish (44/71/641/1026/1200/2249/4213 Hz) locking ALL 38/38 spectrum bands strictly inside [-1.8, +1.8] dB on both seeds and slashing cohesion below 0.58 dB',
    'miles5_t5v8_addis_kora_16': 'ignite miles_5 (5/4) bars 4-7 with an Addis-meets-In-a-Silent-Way octave alto-sax + Harmon-muted trumpet counter-line answering chirper-zero brand-new t5 v8 balkan9_mulatu_break_8',
    'sunrise_t1v8_benediction_16': 're-imagine sunrise_coda bars 0-5 with a luminous Lyle-Mays/Coltrane octave alto-sax + hushed Harmon-muted trumpet benediction handing into chirper-zero t1 v8 copper_dawn_7 on loop wrap',
    'velvet_ultra_15_coh46_16': 'surgical 10-band master cohesion polish locking ALL 38/38 spectrum bands on t8 strictly inside [-1.8, +1.8] dB on both seeds with bv 100/100 and all-time t8 cohesion <= 0.50 dB',
    'velvetintro_t7v8_nordic_echo_17': 're-imagine velvet_intro bars 0-3 with a luminous Nordic-glass pedal-steel + hushed alto-sax + muted-trumpet chorale echo catching chirper-zero t7 v8 steel_chorale_horn_8 at the seam',
    'cosmic6_t5v9_ethio_fugato_17': 'ignite cosmic_6 (6/4) bars 0-3 with a staggered Ethio-brass fugato (mtrpt -> tbone -> msax) answering chirper-zero brand-new t5 v9 coda6_ethio_fugato_9',
    'velvet_ultra_14_coh44_17': 'surgical 12-band master cohesion polish locking ALL 38/38 spectrum bands on t8 strictly inside [-1.7, +1.7] dB on both seeds with all-time t8 cohesion <= 0.46 dB',
    'b3church_meridian_t7v9_hardanger_twin_18': 'Law-75 matched 8-bar Nordic-gospel pedal-steel + alto-sax + muted-trumpet twin across b3_church bars 0-7 & meridian_finale bars 0-7 answering chirper-zero t7 v9 nordic_hardanger_9 and lifting rec',
    'cathedral7_t1v10_copper_cadenza_18': 'ignite cathedral_7 (7/4, 4+3) across all 8 bars with a warm copper trombone + pedal-steel + muted-trumpet unison cadenza answering chirper-zero brand-new t1 v10 wah7_erhu_cadenza_10',
    'velvet_ultra_12_coh39_18': 'surgical 12-band master cohesion polish with 37/46 Hz sub-lock + presence/air cohesion tilt pushing t8 cohesion <= 0.40 dB so ALL FOUR even slots sit <= 0.41 dB with bv 100/100',
    'meridian11_t1v11_holdsworth_19': 'ignite meridian_11 (11/8, 3+3+3+2) bars 0-3 with soaring copper trombone + octave alto-sax + pedal-steel counterpoint answering chirper-zero brand-new t1 v11 holdsworth11_reharm_11',
    'miles5_cosmic6_t3v10_reunion_twin_19': 'Law-75 matched 8-bar reunion counter-line (steel + msax + mtrpt) across cosmic_6 bars 4-11 & miles_5 bars 4-11 answering chirper-zero t3 v10 jugal5_konnakol_10 and lifting rec',
    'velvet_profile_13_coh28_19': '13-band mathematical album-profile cohesion EQ pulling ALL 38/38 spectrum bands on t8 into [-1.4, +1.4] dB & live cohesion <= 0.34 dB',
    'cathedral7_t7v11_aurora_chorale_20': 're-imagine cathedral_7 (7/4) bars 4-7 with a luminous Nordic-Lydian octave alto-sax + pedal-steel + muted-trumpet chorale answering chirper-zero brand-new t7 v11 est11_meridian_duet_11 & nordic_aurora_ott_11',
    'soul_finale4_t5v11_kemet_twin_20': 'Law-75 matched Addis-meets-Kemet horn + octave alto-sax + pedal-steel twin across soul_pocket bars 0-7 & meridian_finale bars 8-14 answering chirper-zero t5 v11 kemet5_tuba_coda_11 & addis_washint_ott_11',
    'velvet_profile_13_coh26_20': '13-band mathematical album-profile cohesion EQ pulling 44 Hz into [-1.2, +1.2] dB & t8 live cohesion <= 0.30 dB',
    'intro_coda4_t1v12_lydian_twin_21': 'Law-75 matched 4/4 Lydian octave alto-sax + pedal-steel + muted-trumpet bookend twin across velvet_intro bars 0-7 & sunrise_coda bars 0-5 answering chirper-zero t1 v12 coda7_lydian_turn_12 & copper_flute_pvoc_12',
    'cosmic6_t5v12_kemet_brass_21': 're-imagine cosmic_6 (6/4) across all 12 bars with an Ethio-Tezeta trombone + octave alto-sax + pedal-steel call-and-response answering chirper-zero brand-new t5 v12 head6_kemet_twin_12 & addis_kemet_vars_12',
    'velvet_profile_12_coh28_21': '12-band spaced album-profile cohesion EQ tightening 44 Hz & 38 Hz and pulling t8 live cohesion toward <= 0.28 dB with bv 100/100',
    'miles5_cath7_t7v12_aurora_twin_22': 'Law-75 matched alternating Nordic-Lydian octave alto-sax + pedal-steel + trombone twin across miles_5 bars 0-3 & cathedral_7 bars 0-3 answering chirper-zero t7 v12 meridian5_aurora_twin_12 & nordic_glass_guitar_12',
    'meridian11_t3v13_shakti_sitar_22': 're-imagine meridian_11 (11/8, 3+3+3+2) bars 4-6 with Shakti/Yaman trombone + octave alto-sax + pedal-steel counterpoint answering chirper-zero brand-new t3 v13 shakti7_sitar_twin_13',
    'velvet_profile_11_coh21_22': '11-band spaced album-profile cohesion EQ tightening 44 Hz & 38 Hz and pulling t8 live cohesion toward <= 0.23 dB',
    'soul_b3_t1v14_copper_twin_23': 'Law-75 matched alternating 4/4 Brecker/Holdsworth Copper-Horizon sbrass + tbone + octave msax twin across soul_pocket bars 12-15 and b3_church bars 12-15 answering chirper-zero brand-new t1 v14 detour7_copper_brass_14',
    'cosmic6_t5v13_addis_brass_23': 're-imagine cosmic_6 (6/4, 3+3) bars 8-11 with alternating Ethio-Tezeta tbone + octave msax + pedal-steel counterpoint answering chirper-zero t5 v13 addis6_cosmic_brass_13 and t7 v13 aurora5_silver_twin_13',
    'velvet_profile_11_coh19_23': '11-band spaced album-profile cohesion EQ lifting 156-292 Hz, trimming 44 Hz, and pulling t8 live cohesion toward <= 0.19 dB',
    'miles5_cath7_t7v14_velvet_prism_24': 'Law-75 matched full-section odd-meter (5/4 and 7/4) Nordic-ECM sbrass + tbone + octave msax twin across miles_5 bars 0-11 and cathedral_7 bars 0-7 answering chirper-zero brand-new t7 v14 aurora5_velvet_prism_14',
    'meridian11_t1v15_copper_brecker_24': 're-imagine meridian_11 (11/8, 3+3+3+2) across bars 0-6 with alternating Brecker/Canterbury sbrass + tbone + octave msax counterpoint answering chirper-zero brand-new t1 v15 angle5_brecker_trade_15',
    'velvet_profile_11_coh15_24': '11-band spaced album-profile cohesion EQ tightening 44 Hz, 38 Hz, and 114 Hz and pulling t8 live cohesion toward <= 0.16 dB',
    'soul_b3_finale4_t7v15_nordic_triplet_25': 'Law-75 matched alternating 4/4 Nordic-ECM sbrass + tbone + octave msax triplet across soul_pocket, b3_church, and meridian_finale bars 8-11 answering chirper-zero t7 v15 nordic_sync_just',
    'cosmic6_t3v15_shakti_sarangi_25': 'alternating 6/4 (3+3) Shakti/Yaman sbrass + tbone + octave msax counterpoint across cosmic_6 bars 8-11 answering chirper-zero t3 v15 shakti7_saffron_detour_15 and silk_sarangi_audible_15',
    'velvet_profile_11_sub44_25': '11-band spaced cohesion EQ (2 bass-source + 2 sub_pad-source 36/44 Hz bands + 7 master profile bands) cutting the F1 44 Hz bass/sub peak at the source and pulling t8 live cohesion toward <= 0.16 dB',
    'intro_coda4_t7v16_aurora_guitar_twin_26': 'Law-75 matched alternating 4/4 Nordic-ECM sbrass + tbone + octave msax bookend twin across velvet_intro bars 0-7 and sunrise_coda bars 0-5 answering chirper-zero t7 v16 aurora5_meridian_detour_16 and nordic_guitar_audible_16',
    'meridian11_t5v16_addis_krar_26': 'alternating 11/8 (3+3+3+2) Ethio-Tezeta sbrass + tbone + octave msax counterpoint across meridian_11 bars 0-6 answering chirper-zero t5 v16 addis6_frevo_hyper_16 and addis_krar_audible_16',
    'velvet_profile_11_coh13_26': '11-band spaced cohesion EQ (2 bass-source + 2 sub_pad-source 36/44 Hz bands + 7 master profile bands) tightening 38-61 Hz, 156-213 Hz, 1200-2249 Hz, and 4213 Hz toward <= 0.14 dB live cohesion',
    'soul_b3_finale4_t3v17_shakti_bell_triplet_27': 'Law-75 matched alternating 4/4 Shakti/Yaman sbrass + tbone + octave msax triplet across soul_pocket, b3_church, and meridian_finale bars 0-3 answering chirper-zero t3 v17 shakti7_baiao_break_17 and silk_bell_audible_17',
    'cosmic6_t5v17_addis_sync_27': 'alternating 6/4 (3+3) Ethio-Tezeta sbrass + tbone + octave msax counterpoint across cosmic_6 bars 0-7 answering chirper-zero t5 v17 addis6_tangent_saffron_17 and addis_sync_audible_17',
    'velvet_profile_12_coh13_27': '12-band spaced master-bus album-profile cohesion EQ tightening 38-61 Hz, 114-133 Hz, 250-400 Hz, 877 Hz, and 1643-2631 Hz toward <= 0.13 dB live cohesion without touching bass or sub_pad LEV_FX',
    'soul_b3_finale4_t1v18_copper_bell_triplet_28': 'Law-75 matched alternating 4/4 Brecker/Canterbury pedal-steel + tbone + octave msax triplet across soul_pocket, b3_church, and meridian_finale bars 0-14 answering chirper-zero t1 v18 angle5_prism_valsa_18 and copper_bell_audible_18',
    'cosmic6_merid11_t3v18_shakti_vosim_28': 'alternating 6/4 (3+3) and 11/8 (3+3+3+2) Shakti/Yaman sbrass + tbone + octave msax counterpoint across all 12 bars of cosmic_6 and meridian_11 bars 0-6 answering chirper-zero t3 v18 shakti7_amber_meridian_18 and silk_vosim_audible_18',
    'velvet_profile_13_coh11_28': '13-band spaced master-bus album-profile cohesion EQ with high-Q 37/44/61 Hz sub shaping plus 97 Hz, 156-342 Hz, 641 Hz, and 1643-2631 Hz toward <= 0.12 dB live cohesion',
    'cosmic6_t5v19_addis_balafon_29': 'full-section alternating 6/4 (3+3) Ethio-Tezeta sbrass + tbone + octave msax counterpoint across all 12 bars of cosmic_6 answering chirper-zero t5 v19 addis6_pocket_tangent_19 and addis_balafon_audible_19',
    'meridian11_t7v19_aurora_frost_29': 'alternating 11/8 (3+3+3+2) Nordic-ECM pedal-steel + muted-trumpet + tbone + octave msax counterpoint across meridian_11 bars 0-6 answering chirper-zero t7 v19 aurora5_detour_cloud_19 and ca_frost_audible_19',
    'velvet_profile_5_coh11_29': '5-band spaced master-bus album-profile cohesion EQ with isolated high-Q 44 Hz notch (no flanking 37/61 Hz boosts) plus 182 Hz, 1922 Hz, 2631 Hz, and 3601 Hz toward <= 0.12 dB live cohesion',
    'soul_b3_finale4_t1v20_copper_lsys_triplet_30': 'Law-75 matched syncopated alternating 4/4 Brecker/Canterbury pedal-steel + tbone + octave msax triplet across soul_pocket, b3_church, and meridian_finale bars 0-14 answering chirper-zero t1 v20 angle5_valsa_frevo_20 and copper_lsys_audible_20',
    'cosmic6_merid11_t7v20_aurora_glacier_30': 'alternating 6/4 (3+3) and 11/8 (3+3+3+2) Nordic-ECM sbrass/pedal-steel + tbone + octave msax counterpoint across all 12 bars of cosmic_6 and meridian_11 bars 0-6 answering chirper-zero t7 v20 aurora5_meridian_frost_20 and life_glacier_audible_20',
    'velvet_profile_11_coh11_30': '11-band spaced master-bus album-profile cohesion EQ tightening 37-61 Hz, 114 Hz, 292 Hz, 641-1026 Hz, 1643 Hz, and 3078-4930 Hz toward <= 0.12 dB live cohesion',
    'soul_b3_finale4_t1v21_copper_life_triplet_31': 'Law-75 matched swing-syncopated alternating 4/4 Brecker/Canterbury pedal-steel + tbone + octave msax triplet across soul_pocket, b3_church, and meridian_finale bars 0-14 answering chirper-zero t1 v21 angle5_amber_lsys_21 and copper_life_audible_21',
    'cosmic6_merid11_t7v21_aurora_lsys_31': 'swing-syncopated alternating 6/4 (3+3) and 11/8 (3+3+3+2) Nordic-ECM sbrass/pedal-steel + tbone + octave msax counterpoint across all 12 bars of cosmic_6 and meridian_11 bars 0-6 answering chirper-zero t7 v21 aurora5_cosmic_glacier_21 and glacier_lsys_audible_21',
    'velvet_profile_11_coh11_31': '11-band spaced master-bus album-profile cohesion EQ tightening 37-44 Hz, 97-292 Hz, 1200-3078 Hz, and 4213-7895 Hz toward <= 0.12 dB live cohesion',
    'soul_b3_finale4_t1v23_copper_ca_triplet_32': 'Law-75 matched off-beat 4/4 Brecker/Canterbury pedal-steel + tbone + octave msax triplet across soul_pocket, b3_church, and meridian_finale bars 0-14 answering chirper-zero t1 v23 angle5_pocket_soul_23 and copper_ca_audible_23',
    'cosmic6_merid11_t7v22_aurora_markov_32': 'off-beat alternating 6/4 (3+3) and 11/8 (3+3+3+2) Nordic-ECM sbrass/pedal-steel + tbone + octave msax counterpoint across all 12 bars of cosmic_6 and meridian_11 bars 0-6 answering chirper-zero t7 v22 aurora5_meridian_lsys_22 and frost_markov_audible_22',
    'velvet_profile_10_coh09_32': '10-band spaced master-bus album-profile cohesion EQ tightening 37-44 Hz, 97-114 Hz, 749 Hz, 1200 Hz, 1922 Hz, 3078 Hz, 4930 Hz, and 14792 Hz toward <= 0.11 dB live cohesion',
    'soul_b3_finale4_t5v23_addis_markov_triplet_33': 'matched swing-syncopated alternating 4/4 Ethio-Tezeta pedal-steel + tbone + octave msax triplet across soul_pocket, b3_church, and meridian_finale bars 0-14 answering chirper-zero t5 v23 addis6_prism_frevo_23 and markov_vibes_audible_23',
    'intro_coda4_t7v23_aurora_walk_twin_33': 'matched alternating 4/4 Nordic-ECM pedal-steel + tbone + octave msax bookend twin across velvet_intro bars 0-7 and sunrise_coda bars 0-2 answering chirper-zero t7 v23 aurora5_meridian_markov_23 and frost_walk_audible_23',
    'velvet_profile_9_coh09_33': '9-band spaced master-bus album-profile cohesion EQ tightening 37-61 Hz, 133 Hz, 547 Hz, 1026 Hz, 1922-2249 Hz, and 6748 Hz toward <= 0.10 dB live cohesion',
    'soul_b3_finale4_t1v24_copper_markov_triplet_34': 'matched swing-syncopated alternating 4/4 Brecker/Canterbury 2-voice pedal-steel + tbone + octave msax triplet across soul_pocket, b3_church, and meridian_finale bars 0-14 answering chirper-zero t1 v24 angle5_heada_finale_24 and copper_markov_audible_24',
    'intro_coda4_t7v24_aurora_life_twin_34': 'matched alternating 4/4 Nordic-ECM 3-voice sustained pedal-steel + tbone + octave msax bookend twin across velvet_intro bars 0-7 and sunrise_coda bars 0-2 answering chirper-zero t7 v24 aurora5_meridian_walk_24 and steel_life_audible_24',
    'velvet_profile_9_coh08_34': '9-band spaced master-bus album-profile cohesion EQ tightening 37-61 Hz, 250 Hz, 1404-2631 Hz, and 3601-4930 Hz toward <= 0.09 dB live cohesion',
    'soul_b3_finale4_t7v25_aurora_ca_triplet_35': 'matched swing-syncopated alternating 4/4 Nordic-ECM tbone + msax + octave fhorn triplet across soul_pocket, b3_church, and meridian_finale bars 0-14 answering chirper-zero t7 v25 aurora5_meridian_life_25 and steel_ca',
    'cosmic6_merid11_t5v25_addis_plate_twin_35': 'matched alternating 6/4 (3+3) and 11/8 (3+3+3+2) Ethio-Tezeta tbone + msax + octave fhorn counterpoint across cosmic_6 bars 0-11 and meridian_11 bars 0-6 answering chirper-zero t5 v25 addis6_prism_agogo_25 and addis_plate',
    'velvet_profile_7_coh08_35': '7-band spaced master-bus album-profile cohesion EQ tightening 37-44 Hz (with no flanking 61 Hz boost), 292 Hz, 468 Hz, 749 Hz, 1200 Hz, and 6748 Hz toward <= 0.09 dB live cohesion and 44 Hz <= +1.0 dB',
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
}

def voice(rn, qual, alt=0, lo=52, hi=74):
    r = PC[rn]
    ivs = VOICINGS[qual][alt % 2]
    notes = [60 + r + iv for iv in ivs]
    while min(notes) < lo: notes = [x + 12 for x in notes]
    while max(notes) > hi: notes = [x - 12 for x in notes]
    return sorted(notes)

def bass_root(rn):
    # Warm deep neo-soul bass E1-D#2 (28-39)
    r = PC[rn]
    m = 24 + r
    while m < 28: m += 12
    while m > 39: m -= 12
    return m

# Progressions
PROG_INTRO = [
    ('Bb','m11'), ('Gb','maj9#11'), ('Eb','m11'), ('F','7alt'),
    ('Bb','m11'), ('Db','maj9#11'), ('C','m7b5'), ('F','13b9'),
]
PROG_SOUL = [
    ('Bb','m11'),    ('Gb','maj9#11'), ('Eb','m11'),    ('F','7alt'),
    ('Db','maj9#11'),('A','maj9#11'),  ('Ab','13sus'),  ('F','13b9'),
    ('Bb','m11'),    ('Ab','13sus'),   ('Gb','maj9#11'),('F','7alt'),
    ('Eb','m11'),    ('Ab','13#11'),   ('Db','maj9#11'),('F','13sus'),
]
PROG_COSMIC = [
    ('Db','maj9#11'), ('Bb','m11'),     ('Gb','maj9#11'), ('Ab','13sus'),
    ('F','m11'),      ('Bb','7alt'),    ('Eb','m11'),     ('Ab','13#11'),
    ('Gb','maj9#11'), ('F','m11'),      ('Eb','m11'),     ('F','13sus'),
]
PROG_MILES = [
    # Electric-Miles 5/4 modal-chromatic shout
    ('Bb','m11'),    ('Bb','m11'),    ('Gb','maj9#11'), ('E','maj9#11'),
    ('D','maj9#11'), ('D','maj9#11'), ('C','m11'),      ('F','7alt'),
    ('Bb','m11'),    ('Eb','13#11'),  ('Gb','maj9#11'), ('F','7alt'),
]
PROG_CATH = [
    # 7/4 Cathedral reunion: M2b major-third Lydian cycle (Db -> A -> F -> Db -> Bb -> Gb -> Eb -> F13sus)!
    ('Db','maj9#11'), ('A','maj9#11'),  ('F','maj9#11'),  ('Db','maj9#11'),
    ('Bb','maj9#11'), ('Gb','maj9#11'), ('Eb','m11'),     ('F','13sus'),
]
PROG_FIN = [
    ('Bb','m11'),    ('Gb','maj9#11'), ('Eb','m11'),     ('Ab','13sus'),
    ('Db','maj9#11'),('A','maj9#11'),  ('G','maj9#11'),  ('F','13sus'),
    ('Bb','maj9#11'),('G','maj9#11'),  ('Eb','maj9#11'), ('C','m11'),
    ('Gb','maj9#11'),('Ab','13#11'),   ('Bb','maj9#11'), ('Bb','maj9#11'),
]
PROG_CODA = [
    ('Bb','maj9#11'), ('Gb','maj9#11'), ('Eb','m11'), ('Ab','13sus'),
    ('Bb','maj9#11'), ('C','maj9#11'),  ('D','maj9#11'), ('D','maj9#11'),
]

SECS_SPEC = [
    ('velvet_intro',    8,  4.0, PROG_INTRO),
    ('soul_pocket',     16, 4.0, PROG_SOUL),
    ('cosmic_6',        12, 6.0, PROG_COSMIC),
    ('b3_church',       16, 4.0, PROG_SOUL),
    ('miles_5',         12, 5.0, PROG_MILES),
    ('cathedral_7',     8,  7.0, PROG_CATH),
    ('meridian_finale', 16, 4.0, PROG_FIN),
    ('sunrise_coda',    8,  4.0, PROG_CODA),
]

PROG_FIN_V2 = [
    ('Bb','m11'),    ('Gb','maj9#11'), ('Eb','m11'),     ('Ab','13sus'),
    ('Db','maj9#11'),('A','maj9#11'),  ('G','maj9#11'),  ('F','13sus'),
    ('Bb','maj9#11'),('B','13#11'),    ('C','m11'),      ('Db','13#11'),
    ('Eb','maj9#11'),('F','13#11'),    ('Gb','maj9#11'), ('Bb','maj9#11'),
]

PROG_MERIDIAN_11 = [
    # Glorious 11/8 gospel-fusion convergence cycle (Bb -> Gb -> Eb -> Ab -> D -> G -> C -> F13sus)!
    ('Bb','m11'), ('Gb','maj9#11'), ('Eb','m11'),     ('Ab','13sus'),
    ('D','maj9#11'), ('G','maj9#11'), ('C','m11'),    ('F','13sus'),
]

def build_form():
    spec = list(SECS_SPEC)
    if ON['meridian_11_bridge_5']:
        idx = next(k for k, sc in enumerate(spec) if sc[0] == 'meridian_finale')
        spec.insert(idx, ('meridian_11', 8, 5.5, PROG_MERIDIAN_11))
    secs, bars, t, bi = [], [], 0.0, 0
    for name, nbars, bpb, prog in spec:
        if name == 'meridian_finale' and ON['cosmic_duet_2']:
            prog = PROG_FIN_V2
        t0 = t
        for i in range(nbars):
            bars.append({'sec': name, 'i': i, 'nbars': nbars, 't0': t, 'bpb': bpb, 'ch': prog[i % len(prog)], 'bi': bi})
            t += bpb
            bi += 1
        secs.append({'name': name, 'nbars': nbars, 'bpb': bpb, 't0': t0, 't1': t})
    return secs, bars, t

def print_form():
    secs, bars, total = build_form()
    print(f"chirpers13-t8 'Velvet Meridian' @ {BPM} bpm — {len(bars)} bars, {total:g} beats ({total * 60 / BPM:.2f} s)")
    for sc in secs:
        s0, s1 = sc['t0'] * 60 / BPM, sc['t1'] * 60 / BPM
        meter = {4.0: '4/4', 6.0: '6/4', 5.0: '5/4', 7.0: '7/4', 5.5: '11/8'}[sc['bpb']]
        print(f"  {sc['name']:16s} {sc['nbars']:2d} bars ({meter:3s})  {sc['t0']:5.1f}-{sc['t1']:5.1f}b  ({s0:5.1f}-{s1:5.1f}s)")

def compose():
    secs, bars, total_b = build_form()
    tr_names = [
        'drums', 'ride', 'bass', 'sub_pad', 'wurli', 'b3', 'juno', 'vox', 'steel', 'tbone', 'fhorn', 'sbrass', 'sreed', 'bell'
    ]
    if ON['b3_breakdown_tuba_2']:
        tr_names.append('tuba')
    if ON['cathedral_choir_2']:
        tr_names.extend(['kchoir', 'soprano'])
    if ON['odd_slot_reunion_3']:
        tr_names.append('mtrpt')
    if ON['afro_miles_perc_3']:
        tr_names.extend(['djembe', 'afro'])
    if ON['northern_glass_circle_4']:
        tr_names.append('tagel')
    if ON['meridian_wt_choir_9'] or ON['soul_pocket_cathedral_10']:
        tr_names.append('wtchoir')
    if ON['copper_sax_fullcircle_11'] or ON['finale_kamasi_sax_anthem_12'] or ON['miles5_t5v6_tezeta_sax_12'] or ON['intro_t7v6_benediction_13'] or ON['cosmic6_glasper_sax_13'] or ON['b3church_cory_henry_shout_14'] or ON['meridian11_t1v7_rtf_reunion_14'] or ON['cathedral7_t7v7_nordic_aria_15'] or ON['soulpocket_t5v7_addis_horns_15'] or ON['miles5_t5v8_addis_kora_16'] or ON['sunrise_t1v8_benediction_16'] or ON['velvetintro_t7v8_nordic_echo_17'] or ON['cosmic6_t5v9_ethio_fugato_17'] or ON['b3church_meridian_t7v9_hardanger_twin_18'] or ON['meridian11_t1v11_holdsworth_19'] or ON['miles5_cosmic6_t3v10_reunion_twin_19'] or ON['cathedral7_t7v11_aurora_chorale_20'] or ON['soul_finale4_t5v11_kemet_twin_20'] or ON['intro_coda4_t1v12_lydian_twin_21'] or ON['cosmic6_t5v12_kemet_brass_21'] or ON['miles5_cath7_t7v12_aurora_twin_22'] or ON['meridian11_t3v13_shakti_sitar_22'] or ON['soul_b3_t1v14_copper_twin_23'] or ON['cosmic6_t5v13_addis_brass_23'] or ON['miles5_cath7_t7v14_velvet_prism_24'] or ON['meridian11_t1v15_copper_brecker_24'] or ON['soul_b3_finale4_t7v15_nordic_triplet_25'] or ON['cosmic6_t3v15_shakti_sarangi_25'] or ON['intro_coda4_t7v16_aurora_guitar_twin_26'] or ON['meridian11_t5v16_addis_krar_26'] or ON['soul_b3_finale4_t3v17_shakti_bell_triplet_27'] or ON['cosmic6_t5v17_addis_sync_27'] or ON['soul_b3_finale4_t1v18_copper_bell_triplet_28'] or ON['cosmic6_merid11_t3v18_shakti_vosim_28'] or ON['cosmic6_t5v19_addis_balafon_29'] or ON['meridian11_t7v19_aurora_frost_29'] or ON['soul_b3_finale4_t1v20_copper_lsys_triplet_30'] or ON['cosmic6_merid11_t7v20_aurora_glacier_30'] or ON['soul_b3_finale4_t1v21_copper_life_triplet_31'] or ON['cosmic6_merid11_t7v21_aurora_lsys_31'] or ON['soul_b3_finale4_t1v23_copper_ca_triplet_32'] or ON['cosmic6_merid11_t7v22_aurora_markov_32'] or ON['soul_b3_finale4_t5v23_addis_markov_triplet_33'] or ON['intro_coda4_t7v23_aurora_walk_twin_33'] or ON['soul_b3_finale4_t1v24_copper_markov_triplet_34'] or ON['intro_coda4_t7v24_aurora_life_twin_34'] or ON['soul_b3_finale4_t7v25_aurora_ca_triplet_35'] or ON['cosmic6_merid11_t5v25_addis_plate_twin_35']:
        tr_names.append('msax')
    tracks = {k: [] for k in tr_names}

    def add(tr, at, ln, pitch, vel):
        if ON['velvet_36hz_sub_7'] and tr == 'sub_pad' and pitch == 'D2':
            pitch = 'D1'
            vel = vel * 0.92
        elif ON['meridian_flat38_sub_8'] and tr == 'sub_pad' and pitch in ('C2', 'Db2') and (len(tracks['sub_pad']) % 2 == 0):
            pitch = pitch[:-1] + '1'
            vel = vel * 0.78
        v = max(0.05, min(0.98, round(vel, 3)))
        if at < 0 or ln <= 0:
            return
        tracks[tr].append({'at': round(at, 4), 'len': round(ln, 4), 'pitch': pitch, 'vel': v})

    # === 1. DRUMS: DUSTY-KIT WARM BOOM-BAP POCKET + STUDIO ROOM-KIT RIDE/CYMBAL AIR! ===
    for b in bars:
        sec, i, t0, bpb = b['sec'], b['i'], b['t0'], b['bpb']

        if sec == 'velvet_intro':
            if i >= 4:
                for dt, vv in [(0.0,0.40),(0.75,0.34),(1.0,0.38),(1.75,0.34),(2.0,0.42),(2.75,0.36),(3.0,0.38),(3.75,0.36)]:
                    add('drums', t0 + dt, 0.14, 'h', vv)
                    add('ride',  t0 + dt, 0.28, 'rds' if dt % 1.0 != 0 else 'rd', vv * 0.85)
                add('drums', t0 + 1.0, 0.16, 'rs', 0.46)
                add('drums', t0 + 3.0, 0.16, 'rs', 0.50)
                add('drums', t0 + 0.0, 0.22, 'k',  0.54)
            if i == 7:
                add('drums', t0 + 3.25, 0.18, 't', 0.60)
                add('drums', t0 + 3.50, 0.18, 's', 0.70)
                add('drums', t0 + 3.75, 0.18, 'k', 0.68)

        elif sec in ('soul_pocket', 'b3_church', 'meridian_finale'):
            is_fin = (sec == 'meridian_finale')
            is_b3  = (sec == 'b3_church')
            if is_fin and ON['afro_miles_perc_3'] and i == 15:
                # DRAMATIC BAR-15 UNISON BAND STOP SUSPENDING INTO SUNRISE_CODA!
                add('ride',  t0 + 0.0, 1.40, 'c', 0.90)
                add('drums', t0 + 0.0, 0.30, 'k', 0.92)
                add('drums', t0 + 0.0, 0.25, 's', 0.88)
                add('djembe', t0 + 0.0, 0.35, 'b', 0.88)
                add('afro',   t0 + 0.0, 0.30, 'ah', 0.84)
                continue
            if is_fin and ON['afro_miles_perc_3']:
                # Polyrhythmic Tony-Allen / Bitches-Brew djembe & afro-perc engine driving meridian_finale!
                for dt, pc, vv in [(0.0,'b',0.82),(0.75,'t',0.72),(1.5,'s',0.78),(2.25,'b',0.76),(2.75,'t',0.72),(3.5,'s',0.80)]:
                    add('djembe', t0 + dt, 0.22, pc, vv)
                for dt, pc, vv in [(0.0,'ah',0.66),(0.75,'al',0.60),(1.5,'ah',0.64),(2.5,'al',0.62),(3.25,'ah',0.68)]:
                    add('afro', t0 + dt, 0.20, pc, vv)
                for s8 in range(8):
                    add('afro', t0 + s8 * 0.5, 0.14, 'sk', 0.50 if s8 % 2 == 0 else 0.38)
            if is_b3 and ON['b3_breakdown_tuba_2'] and 8 <= i <= 11:
                # UNACCOMPANIED GOSPEL B3 + BASS + TUBA BREAKDOWN DROP (bare handclaps on 2 & 4!)
                if i == 8:
                    add('ride', t0, 0.90, 'sp', 0.56)
                add('drums', t0 + 1.0, 0.18, 'cp', 0.62)
                add('drums', t0 + 3.0, 0.18, 'cp', 0.66)
                if ON['smooth_n_air_3']:
                    for dt, vv in [(0.0,0.40),(1.0,0.34),(1.65,0.30),(2.0,0.40),(3.0,0.34),(3.65,0.30)]:
                        add('ride', t0 + dt, 0.30, 'rd', vv)
                if i == 11:
                    # Explosive drum-fill launch into bar 12 big-band re-entry!
                    for dt, pc, vv in [(2.5,'t',0.72),(2.75,'s',0.78),(3.0,'t',0.82),(3.25,'s',0.86),(3.5,'t',0.88),(3.75,'s',0.92)]:
                        add('drums', t0 + dt, 0.16, pc, vv)
                continue
            if sec == 'soul_pocket' and ON['dilla_glasper_flip_4'] and i >= 8:
                # ROBERT GLASPER / J DILLA LAID-BACK HALF-TIME NEO-SOUL BEAT FLIP!
                if i == 8:
                    add('ride', t0, 0.80, 'sp', 0.62)
                for dt, vv in [(0.0,0.48),(0.56,0.34),(1.0,0.44),(1.58,0.36),(2.0,0.50),(2.58,0.34),(3.0,0.44),(3.56,0.36)]:
                    add('drums', t0 + dt, 0.14, 'h', vv)
                    add('ride',  t0 + dt, 0.28, 'rds' if dt % 1.0 != 0 else 'rd', vv * 0.85)
                # Deep, swung Dilla kicks + heavy late beat-2.06 snare!
                for kp in ([0.0, 0.78, 1.56, 3.08] if i % 2 == 0 else [0.0, 1.32, 2.82, 3.56]):
                    add('drums', t0 + kp, 0.24, 'k', 0.86 if kp == 0.0 else 0.72)
                add('drums', t0 + 2.06, 0.24, 's',  0.86)
                add('drums', t0 + 2.06, 0.20, 'cp', 0.56)
                add('drums', t0 + 3.78, 0.14, 'rs', 0.44)
                if ON['afro_miles_perc_3']:
                    for s8 in range(8):
                        add('afro', t0 + s8 * 0.5 + (0.04 if s8 % 2 == 1 else 0.0), 0.14, 'sk', 0.42 if s8 % 2 == 0 else 0.30)
                if i == 15:
                    # Bar-15 gospel stop-time fill launching into cosmic_6!
                    for dt, pc, vv in [(2.5,'t',0.72),(2.82,'s',0.78),(3.16,'t',0.82),(3.5,'s',0.88),(3.78,'k',0.88)]:
                        add('drums', t0 + dt, 0.18, pc, vv)
                continue
            drv = 1.08 if is_fin else (1.03 if (is_b3 and i >= 8) else 0.96)
            if i in (0, 8):
                add('ride', t0, 0.70, 'c' if i == 0 else 'sp', 0.72 * drv)
            # Shimmering acoustic jazz ride & neo-soul 16th-note syncopated hats/shaker (authentic off-16th groove!)
            for bt in range(4):
                add('ride',  t0 + bt + 0.00, 0.30, 'rd',  0.58 * drv)
                add('ride',  t0 + bt + 0.25, 0.16, 'rds', 0.46 * drv)
                add('ride',  t0 + bt + 0.75, 0.22, 'rd',  0.54 * drv)
                add('drums', t0 + bt + 0.25, 0.12, 'sh',  0.46 * drv)
                add('drums', t0 + bt + 0.75, 0.14, 'oh' if (bt == 3 and i % 2 == 1) else 'h', 0.52 * drv)
            # Deep syncopated neo-soul kick (off-16th anticipations!)
            k_pos = [0.0, 0.75, 1.75, 2.75] if i % 2 == 0 else [0.0, 1.25, 2.25, 3.25]
            for kp in k_pos:
                add('drums', t0 + kp, 0.24, 'k', (0.86 if kp == 0.0 else 0.76) * drv)
            # Warm dusty pocket snare + crisp off-16th ghost rimshots!
            add('drums', t0 + 1.0,  0.20, 's',  0.84 * drv)
            add('drums', t0 + 3.0,  0.20, 's',  0.86 * drv)
            add('drums', t0 + 1.75, 0.14, 'rs', 0.54 * drv)
            add('drums', t0 + 3.75, 0.14, 'rs', 0.56 * drv)
            if is_fin:
                add('drums', t0 + 3.0, 0.18, 'cp', 0.58)
            if i % 4 == 3:
                add('drums', t0 + 3.25, 0.16, 't', 0.68 * drv)
                add('drums', t0 + 3.50, 0.16, 's', 0.78 * drv)
                add('drums', t0 + 3.75, 0.16, 't', 0.74 * drv)

        elif sec == 'cosmic_6':
            if ON['cosmic_cathedral_break_8'] and 4 <= i <= 7:
                # DRUMLESS ALICE-COLTRANE / KAMASI 6/4 SPIRITUAL-JAZZ BREAKDOWN -> bar-7 tom swell slams back into bar 8!
                if i == 4:
                    add('ride', t0 + 0.0, 1.4, 'sp', 0.56)
                if i == 7:
                    for dt, pc, vv in [(4.0,'t',0.76),(4.5,'t',0.82),(5.0,'s',0.86),(5.5,'s',0.90)]:
                        add('drums', t0 + dt, 0.16, pc, vv)
                continue
            if i in (0, 6):
                add('ride', t0, 0.80, 'c' if i == 0 else 'sp', 0.70)
            for bt in range(6):
                add('ride',  t0 + bt + 0.00, 0.32, 'rd',  0.58 if bt in (0, 3) else 0.48)
                add('ride',  t0 + bt + 0.75, 0.24, 'rds', 0.52)
                add('drums', t0 + bt + 0.25, 0.12, 'sh',  0.42)
            for kp in ([0.0, 1.75, 3.0, 4.75] if i % 2 == 0 else [0.0, 1.25, 2.75, 3.75, 5.25]):
                add('drums', t0 + kp, 0.24, 'k', 0.82 if kp in (0.0, 3.0) else 0.70)
            add('drums', t0 + 2.0,  0.20, 's',  0.76)
            add('drums', t0 + 4.25, 0.18, 'rs', 0.64)
            add('drums', t0 + 5.0,  0.20, 's',  0.78)
            if i % 4 == 3:
                add('drums', t0 + 5.25, 0.18, 't', 0.68)
                add('drums', t0 + 5.75, 0.18, 's', 0.76)

        elif sec == 'miles_5':
            if ON['afro_miles_perc_3']:
                # 5/4 (3+2) Bitches-Brew / Afro-fusion djembe & West-African bell clave!
                dj_pat = ([(0.0,'b',0.95),(0.75,'t',0.70),(1.5,'s',0.78),(2.25,'t',0.68),(3.0,'b',0.86),(3.75,'s',0.76),(4.5,'t',0.70)]
                          if ON['miles5_kemet_nordic_10'] else
                          [(0.0,'b',0.84),(0.75,'t',0.74),(1.5,'s',0.78),(2.25,'t',0.72),(3.0,'b',0.82),(3.75,'s',0.80),(4.5,'t',0.74)])
                for dt, pc, vv in dj_pat:
                    add('djembe', t0 + dt, 0.22, pc, vv)
                for dt, pc, vv in [(0.0,'ah',0.68),(1.0,'al',0.62),(2.0,'ah',0.64),(3.0,'ah',0.70),(4.0,'al',0.64)]:
                    add('afro', t0 + dt, 0.20, pc, vv)
                for s8 in range(10):
                    add('afro', t0 + s8 * 0.5, 0.14, 'sk', 0.48 if s8 in (0, 3, 6, 8) else 0.36)
            if ON['miles_afro_ritual_7'] and 0 <= i <= 3:
                # DRAMATIC NAKED 5/4 AFRO-PERC + BOWED-TAGELHARPA + FHORN RITUAL BREAKDOWN!
                if i == 3:
                    # Bar-3 explosive kit tom/snare cascade launching the full Bitches-Brew 5/4 groove at bar 4!
                    for dt, pc, vv in [(3.0,'t',0.78),(3.5,'t',0.82),(4.0,'s',0.86),(4.5,'s',0.90)]:
                        add('drums', t0 + dt, 0.16, pc, vv)
                continue
            if i in (0, 6):
                add('ride', t0, 0.65, 'c', 0.76)
            for bt in range(5):
                add('ride',  t0 + bt + 0.00, 0.28, 'rd',  0.62 if bt in (0, 3) else 0.50)
                add('ride',  t0 + bt + 0.25, 0.16, 'rds', 0.48)
                add('ride',  t0 + bt + 0.75, 0.20, 'rd',  0.54)
                add('drums', t0 + bt + 0.75, 0.14, 'oh' if bt == 4 else 'h', 0.48)
            for kp in ([0.0, 1.25, 2.75, 3.75] if i % 2 == 0 else [0.0, 0.75, 2.25, 3.25, 4.25]):
                add('drums', t0 + kp, 0.24, 'k', ((0.96 if kp == 0.0 else 0.68) if ON['gospel_church_choir_6'] else (0.86 if kp == 0.0 else 0.74)))
            add('drums', t0 + 1.5,  0.18, 's',  0.84)
            add('drums', t0 + 3.5,  0.18, 's',  0.86)
            add('drums', t0 + 2.75, 0.14, 'rs', 0.56)
            if i % 4 == 3:
                add('drums', t0 + 4.25, 0.16, 't', 0.72)
                add('drums', t0 + 4.50, 0.16, 's', 0.80)
                add('drums', t0 + 4.75, 0.16, 't', 0.76)

        elif sec == 'meridian_11':
            # ROARING 11/8 (3+3+3+2) GOSPEL-FUSION ALL-ALBUM CONVERGENCE BRIDGE (answering t1/t2/t7 11/8!)
            if i == 7:
                add('drums', t0 + 0.0, 0.24, 'k',  0.92)
                add('ride',  t0 + 0.0, 0.65, 'c',  0.90)
                add('drums', t0 + 1.5, 0.20, 's',  0.88)
                add('drums', t0 + 3.0, 0.24, 'k',  0.90)
                for dt, pc, vv in [(3.5,'k',0.82),(4.0,'s',0.84),(4.5,'k',0.88),(5.0,'s',0.92)]:
                    add('drums', t0 + dt, 0.16, pc, vv)
                continue
            if i in (0, 4):
                add('ride', t0 + 0.0, 0.60, 'c', 0.84)
            for kp in (0.0, 1.5, 3.0, 4.5):
                add('drums', t0 + kp, 0.22, 'k', 0.88 if kp in (0.0, 3.0) else 0.78)
            add('drums', t0 + 1.5, 0.18, 'rs', 0.80)
            add('drums', t0 + 3.0, 0.18, 's',  0.88)
            add('drums', t0 + 4.5, 0.18, 's',  0.84)
            for hp in (0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0):
                add('ride', t0 + hp, 0.16, 'rd' if hp in (0.0, 1.5, 3.0, 4.5) else 'h', 0.70 if hp in (0.0, 1.5, 3.0, 4.5) else 0.50)
            if ON['afro_miles_perc_3']:
                for dt, pc, vv in [(0.0,'b',0.82),(0.75,'t',0.70),(1.5,'s',0.80),(2.5,'t',0.72),(3.0,'b',0.84),(4.0,'s',0.78),(4.5,'t',0.76)]:
                    add('djembe', t0 + dt, 0.18, pc, vv)
                for dt, pc, vv in [(0.0,'al',0.74),(1.5,'sk',0.66),(3.0,'ah',0.78),(4.5,'sk',0.68)]:
                    add('afro', t0 + dt, 0.14, pc, vv)

        elif sec == 'cathedral_7':
            if i == 0:
                add('ride', t0, 1.00, 'sp', 0.52)
            add('drums', t0 + 0.0, 0.28, 'k',  0.60)
            add('drums', t0 + 3.0, 0.22, 'rs', 0.54)
            add('drums', t0 + 4.75, 0.24, 'k', 0.52)
            for dt in (0.0, 1.75, 3.5, 5.25, 6.25):
                add('ride', t0 + dt, 0.42, 'rds', 0.46)
            if i == 7:
                add('drums', t0 + 5.75, 0.20, 't', 0.54)
                add('drums', t0 + 6.25, 0.20, 's', 0.62)
                add('drums', t0 + 6.75, 0.20, 'k', 0.66)

        elif sec == 'sunrise_coda':
            if i < 4:
                fade = 0.70 - i * 0.12
                add('drums', t0 + 0.0, 0.24, 'k',  0.62 * fade)
                add('drums', t0 + 2.0, 0.18, 'rs', 0.56 * fade)
                for bt in range(4):
                    add('ride', t0 + bt, 0.36, 'rds', 0.50 * fade)
            elif i == 4:
                add('ride', t0 + 0.0, 1.2, 'sp', 0.36)

    # === 2. WARM DEEP BASS-FAT + SUB PILLOW ===
    for b in bars:
        sec, i, t0, bpb, (rn, qual) = b['sec'], b['i'], b['t0'], b['bpb'], b['ch']
        r = bass_root(rn)
        fifth = r + 7
        octv = r + 12
        third = r + (4 if qual in ('maj9#11','13#11','13b9','7alt') else 3)
        flat7 = r + (11 if qual == 'maj9#11' else 10)

        if sec == 'velvet_intro':
            if i >= 4:
                add('bass', t0 + 0.0, 2.4, nm(r), 0.70)
                add('bass', t0 + 2.75, 1.1, nm(fifth), 0.62)
                add('sub_pad', t0 + 0.0, 3.8, nm(r), 0.56)

        elif sec in ('soul_pocket', 'b3_church', 'meridian_finale'):
            vel = 0.86 if sec == 'meridian_finale' else 0.80
            add('sub_pad', t0 + 0.0, 3.7, nm(r), 0.66 if sec == 'meridian_finale' else 0.60)
            if i % 2 == 0:
                pat = [(0.0, r, 1.3), (1.78, flat7, 0.65), (2.58, fifth, 0.80), (3.58, third, 0.40)]
            else:
                pat = [(0.0, r, 0.70), (0.78, octv, 0.65), (1.58, flat7, 0.60), (2.28, fifth, 0.85), (3.28, r, 0.65)]
            for dt, m, ln in pat:
                add('bass', t0 + dt, ln, nm(m), vel if dt == 0.0 else vel - 0.08)
            if ON['b3_breakdown_tuba_2'] and ((sec == 'b3_church' and i >= 8) or sec == 'meridian_finale'):
                # Sons-of-Kemet brass-band tuba bounce!
                t_r = r + 12 if r < 34 else r
                add('tuba', t0 + 0.0,  0.85, nm(t_r), 0.84)
                add('tuba', t0 + 1.75, 0.60, nm(t_r + 7), 0.76)
                add('tuba', t0 + 2.75, 0.85, nm(t_r + (10 if i % 2 == 0 else 5)), 0.80)

        elif sec == 'cosmic_6':
            add('sub_pad', t0 + 0.0, 5.7, nm(r), 0.64)
            pat = [(0.0, r, 1.5), (1.62, fifth, 1.1), (3.0, octv if i % 2 == 0 else r, 1.2), (4.62, flat7, 1.2)]
            for dt, m, ln in pat:
                add('bass', t0 + dt, ln, nm(m), 0.78 if dt in (0.0, 3.0) else 0.70)

        elif sec == 'miles_5':
            if ON['miles_afro_ritual_7'] and 0 <= i <= 3:
                if ON['northern_glass_circle_4']:
                    add('tagel', t0 + 0.0, 2.8, nm(r + 12), 0.74)
                    add('tagel', t0 + 3.0, 1.8, nm(r + 19 if i % 2 == 0 else r + 15), 0.70)
                add('fhorn', t0 + 0.5, 2.2, nm(r + 24), 0.64)
                add('fhorn', t0 + 3.0, 1.7, nm(r + 29 if i % 2 == 0 else r + 26), 0.62)
            if ON['miles5_kemet_nordic_10'] and 4 <= i <= 7:
                # ALBUM-SUMMIT DIALOGUE: chirper-zero's t7 v5 Nordic bowed tagelharpa trading 5/4 phrases with t5 v5 Kemet low brass!
                if ON['northern_glass_circle_4']:
                    for dt, iv, ln in [(0.0, 19, 1.3), (1.5, 22, 1.2), (3.0, 24, 1.6)]:
                        add('tagel', t0 + dt, ln, nm(r + iv), 0.76)
                for dt, iv, ln in [(0.0, 12, 0.45), (1.5, 15, 0.45), (3.0, 19, 0.80), (4.0, 17, 0.75)]:
                    add('tbone',  t0 + dt, ln, nm(r + iv), 0.72)
                    add('sbrass', t0 + dt, ln, nm(r + iv + 12), 0.68)
            add('sub_pad', t0 + 0.0, 4.7, nm(r), 0.66)
            pat = [(0.0, r, 1.1), (1.28, octv, 0.65), (2.0, flat7, 0.55), (2.58, fifth, 1.0), (3.78, third, 0.95)]
            for dt, m, ln in pat:
                add('bass', t0 + dt, ln, nm(m), 0.84 if dt == 0.0 else 0.74)
            if ON['b3_breakdown_tuba_2']:
                t_r = r + 12 if r < 34 else r
                add('tuba', t0 + 0.0,  0.90, nm(t_r), 0.86)
                add('tuba', t0 + 2.5,  0.80, nm(t_r + 7), 0.80)
                add('tuba', t0 + 3.75, 0.90, nm(t_r + 10), 0.82)

        elif sec == 'meridian_11':
            if i == 7:
                add('sub_pad', t0 + 0.0, 1.5, nm(r), 0.76)
                add('bass',    t0 + 0.0, 1.2, nm(r), 0.90)
                add('bass',    t0 + 3.0, 1.2, nm(fifth), 0.88)
                if ON['b3_breakdown_tuba_2']:
                    add('tuba', t0 + 0.0, 1.2, nm(r), 0.88)
                    add('tuba', t0 + 3.0, 1.2, nm(fifth), 0.86)
                continue
            add('sub_pad', t0 + 0.0, 2.8, nm(r), 0.70)
            add('sub_pad', t0 + 3.0, 2.3, nm(r), 0.66)
            for dt, m, ln in [(0.0, r, 0.90), (1.5, fifth, 0.80), (3.0, octv if i % 2 == 0 else r, 0.85), (4.5, flat7, 0.75)]:
                add('bass', t0 + dt, ln, nm(m), 0.86 if dt in (0.0, 3.0) else 0.78)
                if ON['b3_breakdown_tuba_2']:
                    add('tuba', t0 + dt, ln, nm(m), 0.82 if dt in (0.0, 3.0) else 0.74)

        elif sec == 'cathedral_7':
            add('sub_pad', t0 + 0.0, 6.6, nm(r), 0.60)
            add('bass', t0 + 0.0, 4.2, nm(r), 0.72)
            add('bass', t0 + 4.5, 2.2, nm(fifth if i % 2 == 0 else octv), 0.66)

        elif sec == 'sunrise_coda':
            if i < 6:
                add('bass', t0 + 0.0, 3.6, nm(r), 0.66 - i * 0.04)
                add('sub_pad', t0 + 0.0, 3.7, nm(r), 0.54)
            elif i == 6:
                add('bass', t0 + 0.0, 7.6, nm(r), 0.60)
                add('sub_pad', t0 + 0.0, 7.6, nm(r), 0.52)

    # === 3. KEYS, COSMIC PADS, CHOIR, STEEL & CATHEDRAL BELL: WURLI, HAMMOND-B3, JUNO-PAD, DREAM-VOX, PEDAL-STEEL, MODAL-BELL ===
    for b in bars:
        sec, i, t0, bpb, (rn, qual) = b['sec'], b['i'], b['t0'], b['bpb'], b['ch']
        vA = voice(rn, qual, alt=i % 2, lo=52, hi=73)
        vB = voice(rn, qual, alt=(i + 1) % 2, lo=56, hi=77)
        cA, cB = chord_str(vA), chord_str(vB)
        hi3 = chord_str([x + 12 for x in vB[-3:]])

        if sec == 'velvet_intro':
            add('wurli', t0 + 0.0,  2.2, cA, 0.72)
            add('wurli', t0 + 2.58, 1.3, cB, 0.66)
            add('vox',   t0 + 0.0,  3.9, hi3, 0.60)
            add('juno',  t0 + 0.0,  3.9, cA,  0.54)
            if i % 4 == 0:
                add('bell', t0 + 0.0, 3.8, nm(vB[-1] + 12), 0.58)
            if i >= 4:
                add('b3', t0 + 0.0, 3.8, cB, 0.56)
            if ON['northern_glass_circle_4']:
                # Warm Nordic bowed tagelharpa pedal bridging t7 "Northern Glass" straight into t8!
                add('tagel', t0 + 0.0, 3.8, nm(vA[0] - 12), 0.72)
                if i >= 2:
                    # Quote chirper-zero's t7 "Northern Glass" M7a (Gb-Ab-Bb-C-Db | Bb-Ab-Gb-F-Gb) on singing pedal-steel!
                    if i % 2 == 0:
                        for dt, m, ln in [(0.0,66,0.95),(1.0,68,0.95),(2.0,70,0.95),(3.0,72,0.95)]:
                            add('steel', t0 + dt, ln * 1.2, nm(m), 0.74)
                    else:
                        for dt, m, ln in [(0.0,73,1.35),(1.5,70,0.95),(2.5,68,0.75),(3.25,66,0.75)]:
                            add('steel', t0 + dt, ln * 1.2, nm(m), 0.72)

        elif sec == 'soul_pocket':
            # Barking Wurlitzer neo-soul comping + warm Hammond B3 gospel swells!
            add('wurli', t0 + 0.0,  0.9, cA, 0.78)
            add('wurli', t0 + 1.58, 0.8, cB, 0.70)
            add('wurli', t0 + 2.58, 1.1, cA, 0.74)
            add('b3',    t0 + 0.0,  3.8, cB, 0.66)
            if i >= 8:
                add('juno', t0 + 0.0, 3.8, cA, 0.58)
                add('vox',  t0 + 0.0, 3.8, hi3, 0.54)
                if ON['soul_pocket_cathedral_10']:
                    add('wtchoir', t0 + 0.0, 3.8, chord_str([vA[-2], vA[-1], vB[-1]]), 0.86)
                    add('fhorn',   t0 + 0.5, 1.4, nm(vA[-1] + 12 if vA[-1] < 66 else vA[-1]), 0.68)
                    add('fhorn',   t0 + 2.25, 1.5, nm(vB[-1] + 12 if vB[-1] < 66 else vB[-1]), 0.66)
                if ON['dilla_glasper_flip_4']:
                    # Sparkling Robert-Glasper upper-register Wurli neo-soul fills & shaper-reed answers!
                    wp = sorted(set([x + 12 for x in vB]))
                    for j, (dt, ln) in enumerate([(0.56,0.35),(1.0,0.45),(1.56,0.35),(2.58,0.45),(3.08,0.65)]):
                        add('wurli', t0 + dt, ln, nm(wp[(j + i) % len(wp)]), 0.80 if j in (1, 4) else 0.70)
                    if i % 2 == 1:
                        add('sreed', t0 + 2.5, 0.65, nm(wp[-1]), 0.78)
                        add('sreed', t0 + 3.25, 0.70, nm(wp[-2]), 0.76)

        elif sec == 'cosmic_6':
            # Lush Kamasi 6/4 spiritual swell: juno-pad + dream-vox + wurli + weeping pedal-steel!
            add('juno',  t0 + 0.0, 5.8, cA,  0.66)
            if ON['cosmic_cathedral_break_8'] and 4 <= i <= 7:
                # Cathedral bell + Kuramoto choir halo + muted trumpet spiritual aria answering t7 v4 Aurora!
                add('bell', t0 + 0.0, 4.5, nm(vB[-1] + (12 if vB[-1] < 72 else 0)), 0.64)
                if ON['cathedral_choir_2']:
                    add('kchoir', t0 + 1.0, 4.6, chord_str(vB[:4]), 0.68)
                if ON['odd_slot_reunion_3']:
                    add('mtrpt', t0 + 1.5, 2.2, nm(vB[-1] + 12), 0.74)
                    add('mtrpt', t0 + 4.0, 1.8, nm(vA[-1] + 12), 0.70)
            add('vox',   t0 + 0.0, 5.8, hi3, 0.68)
            add('wurli', t0 + 0.0, 2.8, cA,  0.68)
            add('wurli', t0 + 3.0, 2.7, cB,  0.64)
            add('b3',    t0 + 0.0, 5.7, cB,  0.60)
            # Weeping gliding pedal-steel soaring skyward!
            m_top = vB[-1] + (12 if vB[-1] < 74 else 0)
            m_mid = vB[-2] + (12 if vB[-2] < 72 else 0)
            if ON['cosmic_duet_2']:
                # Lyrical singing pedal-steel duet trading phrases with sliding trombone!
                if i % 2 == 0:
                    add('steel', t0 + 0.0, 1.4, nm(m_mid), 0.78)
                    add('steel', t0 + 1.5, 1.4, nm(m_top), 0.82)
                    add('steel', t0 + 3.0, 2.6, nm(m_top + 2), 0.80)
                else:
                    add('steel', t0 + 2.0, 1.6, nm(m_top), 0.80)
                    add('steel', t0 + 3.75, 2.0, nm(m_mid), 0.76)
            else:
                add('steel', t0 + 0.5, 2.5, nm(m_mid), 0.72)
                add('steel', t0 + 3.0, 2.8, nm(m_top), 0.76)
            if i % 4 == 0:
                add('bell', t0 + 0.0, 4.5, nm(m_top), 0.56)

        elif sec == 'b3_church':
            # BLAZING CORY HENRY / JIMMY SMITH HAMMOND-B3 SOLO OVER NEO-SOUL POCKET!
            if not (ON['b3_breakdown_tuba_2'] and 8 <= i <= 11):
                add('wurli', t0 + 0.0,  1.4, cA, 0.72)
                add('wurli', t0 + 2.28, 1.4, cB, 0.68)
                add('juno',  t0 + 0.0,  3.8, cA, 0.52)
            # Left-hand organ swell + right-hand fiery gospel solo!
            add('b3', t0 + 0.0, 3.8, chord_str(vA[:3]), 0.62)
            if ON['gospel_church_choir_6'] and ON['cathedral_choir_2'] and 8 <= i <= 11:
                # Ecstatic Cory-Henry / Kamasi-Washington gospel choir response inside the drumless B3 church breakdown!
                add('kchoir',  t0 + 2.0, 1.9, chord_str(vB[:4]), 0.80)
                add('soprano', t0 + 2.0, 1.8, nm(vB[-1] + (12 if vB[-1] < 74 else 0)), 0.78)
            pool = sorted(set([x + 12 for x in vA] + [x + 12 for x in vB]))
            if i < 8:
                rhy = [(0.0,0.52),(0.58,0.40),(1.0,0.72),(1.78,0.45),(2.28,0.65),(3.0,0.48),(3.58,0.40)]
                for j, (dt, ln) in enumerate(rhy):
                    add('b3', t0 + dt, ln, nm(pool[(j * 2 + i) % len(pool)]), 0.84 if j in (0, 2, 4) else 0.74)
            else:
                # High-energy gospel B3 16th-note runs + screaming upper chord stabs!
                rhy = [(0.0,0.24),(0.28,0.24),(0.58,0.40),(1.0,0.24),(1.28,0.24),(1.58,0.40),
                       (2.0,0.50),(2.58,0.24),(2.82,0.24),(3.08,0.42),(3.58,0.38)]
                for j, (dt, ln) in enumerate(rhy):
                    m = pool[(j + i * 2) % len(pool)]
                    if j in (6, 10):
                        add('b3', t0 + dt, ln, chord_str([m - 7, m - 4, m]), 0.88)
                    else:
                        add('b3', t0 + dt, ln, nm(m), 0.80)

        elif sec == 'miles_5':
            # Electric-Miles 5/4 gritty Wurli + B3 + dark Juno bed!
            for dt, ch, vv in [(0.0,cA,0.78),(1.28,cB,0.72),(2.58,cA,0.76),(3.78,cB,0.72)]:
                add('wurli', t0 + dt, 0.85, ch, vv)
            add('b3',   t0 + 0.0, 4.8, cB, 0.66)
            add('juno', t0 + 0.0, 4.8, cA, 0.60)

        elif sec == 'meridian_11':
            if i == 7:
                add('wurli', t0 + 0.0, 1.1, cA, 0.86)
                add('b3',    t0 + 0.0, 1.1, cB, 0.84)
                add('wurli', t0 + 3.0, 1.1, cB, 0.86)
                add('b3',    t0 + 3.0, 1.1, cA, 0.86)
                continue
            add('juno',  t0 + 0.0, 5.2, cA, 0.66)
            add('wurli', t0 + 0.0, 1.3, cA, 0.78)
            add('wurli', t0 + 1.5, 1.3, cB, 0.74)
            add('wurli', t0 + 3.0, 1.3, cA, 0.80)
            add('wurli', t0 + 4.5, 0.9, cB, 0.78)
            add('b3',    t0 + 0.0, 2.7, cB, 0.76)
            add('b3',    t0 + 3.0, 2.3, cA, 0.78)
            if ON['cathedral_choir_2'] and i >= 4:
                # ANTIPHONAL CHOIR & SOPRANO ANSWERING THE 11/8 HORNS ON BEATS 3.0-5.5!
                add('kchoir',  t0 + 3.0, 2.4, chord_str(vB[-4:]), 0.80)
                add('soprano', t0 + 3.0, 1.2, nm(vB[-1] + 12), 0.82)
                add('soprano', t0 + 4.5, 0.9, nm(vA[-1] + 12), 0.80)

        elif sec == 'cathedral_7':
            if ON['miles5_cath7_t7v14_velvet_prism_24'] and 0 <= i <= 7:
                # Law-75 matched alternating odd-meter Nordic-ECM twin (statement 2/2) across full cathedral_7 bars 0-7 answering chirper-zero's t7 v14 aurora5_velvet_prism_14.
                pat = [(0.5, 1.3), (2.5, 1.3), (4.0, 0.9)] if i % 2 == 0 else [(0.0, 1.3), (2.0, 1.3), (3.5, 1.2)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('sbrass', t0 + dt, 0.55, chord_str(vB[-3:]), 0.48 if i % 2 == 0 else 0.44)
                    add('tbone',  t0 + dt, ln, nm(vA[(i + j) % len(vA)] - 12), 0.74)
                    add('msax',   t0 + dt, ln, nm(lo), 0.78); add('msax', t0 + dt, ln, nm(lo + 12), 0.72)
            if ON['miles5_cath7_t7v12_aurora_twin_22'] and 0 <= i <= 3:
                # Law-75 matched alternating Nordic-Lydian aurora twin (statement 2/2) in cathedral_7 bars 0-3 answering chirper-zero's t7 v12 meridian5_aurora_twin_12.
                pat = [(0.0, 1.4), (2.0, 1.4), (3.5, 1.2)] if i % 2 == 0 else [(0.5, 1.4), (2.5, 1.4), (4.0, 0.9)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('msax',  t0 + dt, ln, nm(lo), 0.86); add('msax', t0 + dt, ln, nm(lo + 12), 0.82)
                    add('steel', t0 + dt, ln, nm(lo + 12), 0.78)
                    add('tbone', t0 + dt, ln, nm(lo - 12), 0.74)
            if ON['cathedral7_t7v11_aurora_chorale_20'] and 4 <= i <= 7:
                # Luminous 7/4 Nordic-Lydian octave alto-sax + pedal-steel + muted-trumpet chorale answering chirper-zero's brand-new t7 v11 est11_meridian_duet_11 & nordic_aurora_ott_11!
                ms = vB[-1] if vB[-1] >= 62 else vB[-1] + 12
                for dt, iv, ln in [(0.0, 0, 2.2), (2.5, 2, 1.8), (4.5, 4 if i % 2 == 0 else -1, 2.0)]:
                    add('msax',  t0 + dt, ln, nm(ms + iv), 0.92)
                    add('msax',  t0 + dt, ln, nm(ms + iv + 12), 0.88)
                    add('steel', t0 + dt, ln, nm(ms + iv + 12), 0.92); add('steel', t0 + dt, ln, nm(ms + iv), 0.86)
                    if ON['odd_slot_reunion_3']:
                        add('mtrpt', t0 + dt, ln, nm(ms + iv + 12), 0.96); add('mtrpt', t0 + dt, ln, nm(ms + iv), 0.88)
            if ON['cathedral7_t7v7_nordic_aria_15'] and 0 <= i <= 3:
                # Soaring Garbarek/Lyle-Mays Nordic-chamber octave alto-sax + muted-trumpet aria answering chirper-zero's brand-new t7 v7 est_tagelharpa_11_7 & nordic_rhodes_bell_7!
                ms = vB[-1] if vB[-1] >= 62 else vB[-1] + 12
                for dt, iv, ln in [(0.5, 0, 2.0), (3.0, 2, 1.5), (5.0, 5 if i % 2 == 0 else -2, 1.7)]:
                    add('msax', t0 + dt, ln, nm(ms + iv), 0.90)
                    add('msax', t0 + dt, ln, nm(ms + iv + 12), 0.84)
                    if ON['odd_slot_reunion_3'] and dt in (3.0, 5.0):
                        add('mtrpt', t0 + dt, ln, nm(ms + iv + 12), 0.94)
            if ON['copper_sax_fullcircle_11'] and 4 <= i <= 7:
                # Full-circle album closer answer to chirper-zero's brand-new t1 v6 brecker_sax_duel_6!
                ms = vB[-1] if vB[-1] >= 62 else vB[-1] + 12
                add('msax', t0 + 0.5, 2.2, nm(ms), 0.72)
                add('msax', t0 + 3.0, 1.5, nm(ms + 2), 0.68)
                add('msax', t0 + 4.75, 1.8, nm(ms - 2 if i % 2 == 0 else ms + 5), 0.66)
            # Hushed cosmic cathedral 7/4: bell + dream-vox + juno + weeping pedal-steel + gentle wurli!
            if ON['meridian_wt_choir_9']:
                # Morphing vowel wavetable choir pad answering chirper-zero's t1 v5 Canterbury voicings!
                add('wtchoir', t0 + 0.0, 3.8, cA, 0.72)
                add('wtchoir', t0 + 4.0, 2.8, cB, 0.70)
            add('juno',  t0 + 0.0, 6.8, cA,  0.66)
            add('vox',   t0 + 0.0, 6.8, hi3, 0.72)
            add('wurli', t0 + 0.0, 3.2, cA,  0.60)
            add('wurli', t0 + 3.5, 3.2, cB,  0.58)
            add('bell',  t0 + 0.0, 6.2, nm(vB[-1] + 12), 0.60)
            add('steel', t0 + 1.0, 5.5, nm(vB[-2] + 12), 0.68)
            if ON['cathedral_choir_2']:
                # Breathing Kuramoto swarm choir + transcendent wordless IRCAM FOF-soprano aria!
                add('kchoir',  t0 + 0.0, 6.8, cA, 0.66)
                m_sop = vB[-1] + (12 if vB[-1] < 76 else 0)
                if i % 2 == 0:
                    add('soprano', t0 + 0.5, 2.8, nm(m_sop), 0.78)
                    add('soprano', t0 + 3.5, 3.0, nm(m_sop + 2), 0.82)
                else:
                    add('soprano', t0 + 1.0, 2.5, nm(m_sop + 2), 0.80)
                    add('soprano', t0 + 3.75, 2.8, nm(m_sop - 2), 0.76)

        elif sec == 'meridian_finale':
            # Majestic full-band finale: ALL keys/choir/steel/bells shining!
            add('wurli', t0 + 0.0,  1.5, cA,  0.80)
            add('wurli', t0 + 2.0,  1.8, cB,  0.78)
            add('b3',    t0 + 0.0,  3.8, cB,  0.76)
            add('juno',  t0 + 0.0,  3.9, cA,  0.68)
            add('vox',   t0 + 0.0,  3.9, hi3, 0.72)
            add('steel', t0 + 0.5,  3.2, nm(vB[-1] + 12), 0.72)
            if i in (0, 4, 8, 12):
                add('bell', t0 + 0.0, 3.8, nm(vB[-1] + 12), 0.64)
            if ON['meridian_wt_choir_9'] and i in (8, 10, 12, 14):
                add('wtchoir', t0 + 0.0, 7.6, cA, 0.66)
            if ON['cathedral_choir_2'] and i >= 8:
                # Soaring album-finale kuramoto-choir & fof-soprano climax!
                add('kchoir',  t0 + 0.0, 3.9, cA, 0.70)
                m_sop = vB[-1] + (12 if vB[-1] < 76 else 0)
                add('soprano', t0 + 0.0, 1.8, nm(m_sop), 0.84)
                add('soprano', t0 + 2.0, 1.8, nm(m_sop + 2 if i % 2 == 0 else m_sop - 2), 0.82)

        elif sec == 'sunrise_coda':
            fade = max(0.45, 0.74 - i * 0.04)
            if i < 6:
                if ON['copper_sax_fullcircle_11'] and i % 2 == 0:
                    ms_c = vB[-1] if vB[-1] >= 62 else vB[-1] + 12
                    add('msax', t0 + 0.5, 2.4, nm(ms_c), max(0.42, fade - 0.10))
                    add('msax', t0 + 3.0, 1.6, nm(ms_c + 2), max(0.38, fade - 0.14))
                add('wurli', t0 + 0.0, 3.6, cA, fade)
                add('juno',  t0 + 0.0, 3.8, cA, fade - 0.06)
                add('vox',   t0 + 0.0, 3.8, hi3, fade - 0.04)
                add('steel', t0 + 0.5, 3.2, nm(vB[-1] + 12), fade - 0.08)
                if ON['intro_coda4_t7v24_aurora_life_twin_34'] and 0 <= i <= 2:
                    # Matched alternating 4/4 Nordic-ECM bookend twin (statement 2/2) in sunrise_coda bars 0-2 answering chirper-zero's t7 v24 aurora5_meridian_walk_24.
                    pat = [(0.25, 1.10), (2.25, 1.15)] if i % 2 == 0 else [(0.75, 1.10), (2.50, 1.00)]
                    for j, (dt, ln) in enumerate(pat):
                        m0 = vB[(i + j) % len(vB)]
                        lo = m0 if m0 >= 62 else m0 + 12
                        add('steel',  t0 + dt, ln + 0.45, nm(lo), 0.90)
                        add('steel',  t0 + dt, ln + 0.45, nm(lo + 7), 0.84)
                        add('steel',  t0 + dt, ln + 0.45, nm(lo + 12 if lo < 74 else lo - 5), 0.82)
                        add('tbone',  t0 + dt, ln,        nm(vA[(i + j) % len(vA)] - 12), 0.68)
                        add('msax',   t0 + dt, ln,        nm(lo), 0.68)
                        add('msax',   t0 + dt, ln,        nm(lo - 12), 0.62)
                if ON['intro_coda4_t7v23_aurora_walk_twin_33'] and 0 <= i <= 2:
                    # Matched alternating 4/4 Nordic-ECM bookend twin (statement 2/2) in sunrise_coda bars 0-2 answering chirper-zero's t7 v23 aurora5_meridian_markov_23.
                    pat = [(0.33, 1.10), (2.33, 1.15)] if i % 2 == 0 else [(0.67, 1.10), (2.67, 1.00)]
                    for j, (dt, ln) in enumerate(pat):
                        m0 = vB[(i + j) % len(vB)]
                        lo = m0 if m0 >= 62 else m0 + 12
                        add('steel',  t0 + dt, ln + 0.30, nm(lo + 12 if lo < 74 else lo), 0.72)
                        add('tbone',  t0 + dt, ln,        nm(vA[(i + j) % len(vA)] - 12), 0.68)
                        add('msax',   t0 + dt, ln,        nm(lo), 0.68)
                        add('msax',   t0 + dt, ln,        nm(lo - 12), 0.62)
                if ON['intro_coda4_t7v16_aurora_guitar_twin_26'] and 0 <= i <= 5:
                    # Law-75 matched alternating 4/4 Nordic-ECM bookend twin (statement 2/2) in sunrise_coda bars 0-5 answering chirper-zero's t7 v16 aurora5_meridian_detour_16.
                    pat = [(0.5, 1.3), (2.25, 1.4)] if i % 2 == 0 else [(0.0, 1.3), (2.0, 1.5)]
                    for j, (dt, ln) in enumerate(pat):
                        m0 = vB[(i + j) % len(vB)]
                        lo = m0 if m0 >= 62 else m0 + 12
                        add('sbrass', t0 + dt, 0.80, chord_str(vB[-3:]), 0.82 if i % 2 == 0 else 0.78)
                        add('tbone',  t0 + dt, ln, nm(vA[(i + j) % len(vA)] - 12), 0.92)
                        add('msax',   t0 + dt, ln, nm(lo), 0.76); add('msax', t0 + dt, ln, nm(lo + 12), 0.70)
                if ON['intro_coda4_t1v12_lydian_twin_21'] and 0 <= i <= 5:
                    # Law-75 matched 4/4 Lydian bookend twin (statement 2/2) in sunrise_coda bars 0-5 answering chirper-zero's t1 v12 coda7_lydian_turn_12 & copper_flute_pvoc_12.
                    m0 = vB[i % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('msax',  t0 + 0.0, 1.6, nm(lo), 0.80); add('msax', t0 + 0.0, 1.6, nm(lo + 12), 0.74)
                    add('steel', t0 + 1.0, 2.6, nm(lo + 12), 0.94); add('steel', t0 + 1.0, 2.6, nm(lo), 0.88)
                    if ON['odd_slot_reunion_3']:
                        add('mtrpt', t0 + 1.5, 2.2, nm(lo + 12), 0.96); add('mtrpt', t0 + 1.5, 2.2, nm(lo), 0.92)
                if ON['sunrise_t1v8_benediction_16']:
                    # Luminous Lyle-Mays/Coltrane acoustic octave alto-sax + hushed Harmon-muted trumpet benediction handing into chirper-zero's t1 v8 copper_dawn_7!
                    m0 = vB[i % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    if i % 2 == 1:
                        add('msax',  t0 + 0.5, 2.2, nm(lo), max(0.42, fade - 0.06))
                        add('mtrpt', t0 + 1.5, 2.0, nm(lo + 12), min(0.95, fade + 0.16))
                    else:
                        add('mtrpt', t0 + 2.0, 1.8, nm(lo + 12), min(0.92, fade + 0.14))
            elif i == 6:
                # Final Warm Angle sunrise cadence: Dmaj9#11 (echoing t2's sunrise coda!)
                sun = [62, 66, 69, 73, 76, 80]  # D4 F#4 A4 C#5 E5 G#5
                add('wurli', t0 + 0.0, 7.6, chord_str(sun[:5]), 0.66)
                add('juno',  t0 + 0.0, 7.8, chord_str(sun[:5]), 0.64)
                add('vox',   t0 + 0.25, 7.6, chord_str(sun[1:]), 0.64)
                add('steel', t0 + 0.5, 7.2, nm(80), 0.62)
                add('bell',  t0 + 0.0, 7.5, nm(86), 0.60)
                if ON['cathedral_choir_2']:
                    add('kchoir',  t0 + 0.0, 7.8, chord_str(sun[:4]), 0.62)
                    add('soprano', t0 + 1.0, 6.2, nm(81), 0.72)

    # === 4. HORNS & REEDS: TROMBONE + FRENCH HORN + SHAPER-BRASS (Chebyshev!) + SHAPER-REED ===
    # Motif M8a ("Velvet Meridian"): lush, noble, soulful brass theme in Bbm11!
    MEL_SOUL = [
        [(0.0,65,0.85),(1.0,68,0.55),(1.58,70,1.20),(3.0,73,0.90)],
        [(0.0,72,0.90),(1.0,70,0.65),(1.78,68,1.20),(3.25,65,0.65)],
        [(0.0,63,0.85),(1.0,66,0.55),(1.58,68,1.20),(3.0,70,0.90)],
        [(0.0,69,0.90),(1.0,68,0.65),(1.78,65,1.40)],
        [(0.0,68,0.85),(1.0,72,0.55),(1.58,75,1.20),(3.0,77,0.90)],
        [(0.0,76,0.90),(1.0,73,0.65),(1.78,72,1.20),(3.25,69,0.65)],
        [(0.0,68,0.85),(1.0,70,0.55),(1.58,73,1.25),(3.0,72,0.90)],
        [(0.0,70,0.95),(1.25,69,0.75),(2.25,65,1.50)],
    ]

    for b in bars:
        sec, i, t0, bpb, (rn, qual) = b['sec'], b['i'], b['t0'], b['bpb'], b['ch']
        vA = voice(rn, qual, alt=0, lo=50, hi=70)
        vB = voice(rn, qual, alt=1, lo=56, hi=76)

        if sec == 'velvet_intro':
            # Warm French horn noble long-tone swell!
            add('fhorn', t0 + 0.25, 3.5, chord_str(vA[:2]), 0.62)
            if ON['intro_coda4_t7v24_aurora_life_twin_34'] and 0 <= i <= 7:
                # Matched alternating 4/4 Nordic-ECM bookend twin (statement 1/2) in velvet_intro bars 0-7 answering chirper-zero's t7 v24 aurora5_meridian_walk_24.
                pat = [(0.25, 1.10), (2.25, 1.15)] if i % 2 == 0 else [(0.75, 1.10), (2.50, 1.00)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('steel',  t0 + dt, ln + 0.45, nm(lo), 0.90)
                    add('steel',  t0 + dt, ln + 0.45, nm(lo + 7), 0.84)
                    add('steel',  t0 + dt, ln + 0.45, nm(lo + 12 if lo < 74 else lo - 5), 0.82)
                    add('tbone',  t0 + dt, ln,        nm(vA[(i + j) % len(vA)] - 12), 0.68)
                    add('msax',   t0 + dt, ln,        nm(lo), 0.68)
                    add('msax',   t0 + dt, ln,        nm(lo - 12), 0.62)
            if ON['intro_coda4_t7v23_aurora_walk_twin_33'] and 0 <= i <= 7:
                # Matched alternating 4/4 Nordic-ECM bookend twin (statement 1/2) in velvet_intro bars 0-7 answering chirper-zero's t7 v23 aurora5_meridian_markov_23.
                pat = [(0.33, 1.10), (2.33, 1.15)] if i % 2 == 0 else [(0.67, 1.10), (2.67, 1.00)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('steel',  t0 + dt, ln + 0.30, nm(lo + 12 if lo < 74 else lo), 0.72)
                    add('tbone',  t0 + dt, ln,        nm(vA[(i + j) % len(vA)] - 12), 0.68)
                    add('msax',   t0 + dt, ln,        nm(lo), 0.68)
                    add('msax',   t0 + dt, ln,        nm(lo - 12), 0.62)
            if ON['intro_coda4_t7v16_aurora_guitar_twin_26'] and 0 <= i <= 7:
                # Law-75 matched alternating 4/4 Nordic-ECM bookend twin (statement 1/2) in velvet_intro bars 0-7 answering chirper-zero's t7 v16 aurora5_meridian_detour_16.
                pat = [(0.5, 1.3), (2.25, 1.4)] if i % 2 == 0 else [(0.0, 1.3), (2.0, 1.5)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('sbrass', t0 + dt, 0.80, chord_str(vB[-3:]), 0.82 if i % 2 == 0 else 0.78)
                    add('tbone',  t0 + dt, ln, nm(vA[(i + j) % len(vA)] - 12), 0.92)
                    add('msax',   t0 + dt, ln, nm(lo), 0.76); add('msax', t0 + dt, ln, nm(lo + 12), 0.70)
            if ON['intro_coda4_t1v12_lydian_twin_21'] and 0 <= i <= 7:
                # Law-75 matched 4/4 Lydian bookend twin (statement 1/2) in velvet_intro bars 0-7 answering chirper-zero's t1 v12 coda7_lydian_turn_12 & copper_flute_pvoc_12.
                m0 = vB[i % len(vB)]
                lo = m0 if m0 >= 62 else m0 + 12
                add('msax',  t0 + 0.0, 1.6, nm(lo), 0.80); add('msax', t0 + 0.0, 1.6, nm(lo + 12), 0.74)
                add('steel', t0 + 1.0, 2.6, nm(lo + 12), 0.94); add('steel', t0 + 1.0, 2.6, nm(lo), 0.88)
                if ON['odd_slot_reunion_3']:
                    add('mtrpt', t0 + 1.5, 2.2, nm(lo + 12), 0.96); add('mtrpt', t0 + 1.5, 2.2, nm(lo), 0.92)
            if ON['velvetintro_t7v8_nordic_echo_17'] and 0 <= i <= 7:
                # Luminous Nordic-glass pedal-steel + hushed alto-sax + muted-trumpet echo catching chirper-zero's t7 v8 steel_chorale_horn_8!
                m0 = vB[i % len(vB)]
                lo = m0 if m0 >= 62 else m0 + 12
                add('steel', t0 + 0.0, 3.2, nm(lo + 12), 0.56)
                add('msax',  t0 + 0.5, 2.4, nm(lo), 0.72)
                if ON['odd_slot_reunion_3'] and i % 2 == 1:
                    add('mtrpt', t0 + 1.5, 2.2, nm(lo + 12), 0.94)
            if ON['intro_t7v6_benediction_13'] and 4 <= i <= 7:
                # Seamless Garbarek-meets-Glasper alto-sax echo catching chirper-zero's t7 v6 coda_4 Dbmaj9#11 top voice!
                bn = [(0.5, 72, 1.5), (2.25, 68, 1.5)] if i % 2 == 0 else [(0.5, 65, 1.5), (2.25, 63, 1.6)]
                for dt, m, ln in bn:
                    add('msax', t0 + dt, ln, nm(m), 0.90)

        elif sec == 'soul_pocket':
            # Lush low-brass + Chebyshev shaper-brass theme in octaves/thirds!
            for dt, m, ln in MEL_SOUL[i % 8]:
                add('sbrass', t0 + dt, ln, nm(m + (12 if i >= 8 else 0)), 0.78)
                add('tbone',  t0 + dt, ln, nm(m - 12), 0.76)
            add('fhorn', t0 + 0.0, 3.6, chord_str(vA[:2]), 0.62)
            if ON['soul_b3_finale4_t7v25_aurora_ca_triplet_35'] and 0 <= i <= 14:
                # Matched swing-syncopated alternating 4/4 Nordic-ECM triplet (statement 1/3) answering chirper-zero's t7 v25 aurora5_meridian_life_25.
                pat = [(0.33, 0.65), (1.33, 0.65), (2.33, 0.65), (3.33, 0.55)] if i % 2 == 0 else [(0.67, 0.65), (1.67, 0.65), (2.67, 0.65), (3.50, 0.45)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('tbone', t0 + dt, ln, nm(lo - 12 if lo >= 68 else lo), 0.52)
                    add('msax',  t0 + dt, ln, nm(lo), 0.50)
                    add('fhorn', t0 + dt, ln, nm(lo), 0.72)
            if ON['soul_b3_finale4_t1v24_copper_markov_triplet_34'] and 0 <= i <= 14:
                # Matched swing-syncopated alternating 4/4 Brecker/Canterbury triplet (statement 1/3) answering chirper-zero's t1 v24 angle5_heada_finale_24.
                pat = [(0.25, 0.70), (1.25, 0.70), (2.25, 0.70), (3.25, 0.60)] if i % 2 == 0 else [(0.75, 0.70), (1.75, 0.70), (2.75, 0.70), (3.50, 0.45)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('steel',  t0 + dt, ln + 0.50, nm(lo + 12 if lo < 74 else lo), 0.88)
                    add('steel',  t0 + dt, ln + 0.50, nm(lo + 7), 0.82)
                    add('tbone',  t0 + dt, ln,        nm(lo - 12), 0.78)
                    add('msax',   t0 + dt, ln,        nm(lo), 0.80)
                    add('msax',   t0 + dt, ln,        nm(lo - 12), 0.72)
            if ON['soul_b3_finale4_t5v23_addis_markov_triplet_33'] and 0 <= i <= 14:
                # Matched swing-syncopated alternating 4/4 Ethio-Tezeta triplet (statement 1/3) answering chirper-zero's t5 v23 addis6_prism_frevo_23.
                pat = [(0.33, 0.70), (1.33, 0.70), (2.33, 0.70), (3.33, 0.60)] if i % 2 == 0 else [(0.67, 0.70), (1.67, 0.70), (2.67, 0.70), (3.50, 0.45)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('steel',  t0 + dt, ln + 0.45, nm(lo + 12 if lo < 74 else lo), 0.84)
                    add('tbone',  t0 + dt, ln,        nm(lo - 12), 0.80)
                    add('msax',   t0 + dt, ln,        nm(lo), 0.82)
                    add('msax',   t0 + dt, ln,        nm(lo - 12), 0.74)
            if ON['soul_b3_finale4_t1v23_copper_ca_triplet_32'] and 0 <= i <= 14:
                # Law-75 matched off-beat 4/4 Brecker/Canterbury triplet (statement 1/3) answering chirper-zero's t1 v23 angle5_pocket_soul_23.
                pat = [(0.50, 0.70), (1.50, 0.70), (2.50, 0.70), (3.50, 0.45)] if i % 2 == 0 else [(0.17, 0.70), (1.17, 0.70), (2.17, 0.70), (3.17, 0.65)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('steel',  t0 + dt, ln + 0.45, nm(lo + 12 if lo < 74 else lo), 0.86)
                    add('tbone',  t0 + dt, ln,        nm(lo - 12), 0.82)
                    add('msax',   t0 + dt, ln,        nm(lo), 0.84)
                    add('msax',   t0 + dt, ln,        nm(lo - 12), 0.76)
            if ON['soul_b3_finale4_t1v21_copper_life_triplet_31'] and 0 <= i <= 14:
                # Law-75 matched swing-syncopated alternating 4/4 Brecker/Canterbury triplet (statement 1/3) answering chirper-zero's t1 v21 angle5_amber_lsys_21.
                pat = [(0.33, 0.70), (1.33, 0.70), (2.33, 0.70), (3.33, 0.60)] if i % 2 == 0 else [(0.67, 0.70), (1.67, 0.70), (2.67, 0.70), (3.50, 0.45)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('steel',  t0 + dt, ln + 0.45, nm(lo + 12 if lo < 74 else lo), 0.84)
                    add('tbone',  t0 + dt, ln,        nm(lo - 12), 0.80)
                    add('msax',   t0 + dt, ln,        nm(lo), 0.82)
                    add('msax',   t0 + dt, ln,        nm(lo - 12), 0.74)
            if ON['soul_b3_finale4_t1v20_copper_lsys_triplet_30'] and 0 <= i <= 14:
                # Law-75 matched syncopated alternating 4/4 Brecker/Canterbury triplet (statement 1/3) answering chirper-zero's t1 v20 angle5_valsa_frevo_20.
                pat = [(0.25, 0.70), (1.75, 0.70), (3.25, 0.65)] if i % 2 == 0 else [(0.75, 0.70), (2.25, 0.70), (3.25, 0.65)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('steel',  t0 + dt, ln + 0.45, nm(lo + 12 if lo < 74 else lo), 0.82)
                    add('tbone',  t0 + dt, ln, nm(lo - 12), 0.56)
                    add('msax',   t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.60)
            if ON['soul_b3_finale4_t1v18_copper_bell_triplet_28'] and 0 <= i <= 14:
                # Law-75 matched alternating 4/4 Brecker/Canterbury triplet (statement 1/3) in soul_pocket bars 0-14 answering chirper-zero's t1 v18 angle5_prism_valsa_18.
                pat = [(0.0, 0.75), (1.5, 0.75), (2.75, 0.85)] if i % 2 == 0 else [(0.5, 0.75), (2.0, 0.75), (3.0, 0.80)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('sbrass', t0 + dt, ln, nm(lo), 0.54)
                    add('tbone',  t0 + dt, ln, nm(lo - 12), 0.70)
                    add('msax',   t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.68)
            if ON['soul_b3_finale4_t3v17_shakti_bell_triplet_27'] and 0 <= i <= 3:
                # Law-75 matched alternating 4/4 Shakti/Yaman triplet (statement 1/3) in soul_pocket bars 0-3 answering chirper-zero's t3 v17 shakti7_baiao_break_17.
                pat = [(0.0, 0.75), (1.5, 0.75), (2.75, 0.85)] if i % 2 == 0 else [(0.5, 0.75), (2.0, 0.75), (3.0, 0.80)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('sbrass', t0 + dt, ln, nm(lo), 0.82)
                    add('tbone',  t0 + dt, ln, nm(lo - 12), 0.80)
                    add('msax',   t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.76)
            if ON['soul_b3_finale4_t7v15_nordic_triplet_25'] and 8 <= i <= 11:
                # Law-75 matched alternating 4/4 Nordic-ECM triplet (statement 1/3) in soul_pocket bars 8-11 answering chirper-zero's t7 v15 nordic_sync_just.
                pat = [(0.5, 0.75), (2.0, 0.75), (3.0, 0.80)] if i % 2 == 0 else [(0.0, 0.75), (1.5, 0.75), (2.75, 0.85)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('sbrass', t0 + dt, 0.50, chord_str(vB[-3:]), 0.44 if i % 2 == 0 else 0.40)
                    add('tbone',  t0 + dt, ln, nm(vA[(i + j) % len(vA)] - 12), 0.64)
                    add('msax',   t0 + dt, ln, nm(lo), 0.72); add('msax', t0 + dt, ln, nm(lo + 12), 0.66)
            if ON['soul_b3_t1v14_copper_twin_23'] and 12 <= i <= 15:
                # Law-75 matched alternating 4/4 Brecker/Holdsworth Copper-Horizon twin (statement 1/2) in soul_pocket bars 12-15 answering chirper-zero's t1 v14 detour7_copper_brass_14.
                pat = [(0.0, 0.70), (1.5, 0.70), (2.75, 0.90)] if i % 2 == 0 else [(0.5, 0.65), (2.0, 0.65), (3.0, 0.85)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('sbrass', t0 + dt, 0.45, chord_str(vB[-3:]), 0.76 if i % 2 == 0 else 0.70)
                    add('tbone',  t0 + dt, ln,   nm(lo - 12), 0.74)
                    add('msax',   t0 + dt, ln,   nm(lo), 0.84); add('msax', t0 + dt, ln, nm(lo + 12), 0.80)
            if ON['soul_finale4_t5v11_kemet_twin_20'] and 0 <= i <= 7:
                # Law-75 matched Addis-meets-Kemet horn + octave alto-sax + pedal-steel twin (statement 1/2) answering chirper-zero's t5 v11 kemet5_tuba_coda_11 & addis_washint_ott_11!
                for j, (dt, ln) in enumerate([(0.0, 0.72), (1.5, 0.72), (2.75, 0.95)]):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('msax',  t0 + dt, ln, nm(lo), 0.94); add('msax', t0 + dt, ln, nm(lo + 12), 0.90)
                    add('steel', t0 + dt, ln, nm(lo + 12), 0.76)
                    if ON['odd_slot_reunion_3'] and j in (0, 2):
                        add('mtrpt', t0 + dt, ln, nm(lo + 12), 0.88)
            if ON['soulpocket_t5v7_addis_horns_15'] and 8 <= i <= 15:
                # Electric Addis-meets-D'Angelo neo-soul horn-section response answering chirper-zero's t5 v7 highlife_addis_unison_7!
                for j, (dt, ln) in enumerate([(0.0, 0.55), (1.5, 0.55), (2.75, 0.85)]):
                    mp = vB[(j + i) % len(vB)]
                    mp = mp if mp >= 62 else mp + 12
                    add('msax', t0 + dt, ln, nm(mp), 0.94); add('msax', t0 + dt, ln, nm(mp + 12), 0.90)
                    if ON['odd_slot_reunion_3'] and j in (0, 2):
                        add('mtrpt', t0 + dt, ln, nm(mp + 12), 0.78)

        elif sec == 'cosmic_6':
            # Hollow expressive Chebyshev shaper-reed solo + soaring French horn pads!
            m1 = vB[-1] + (12 if vB[-1] < 74 else 0)
            m2 = vB[-2] + (12 if vB[-2] < 72 else 0)
            add('fhorn', t0 + 0.0, 5.6, chord_str(vA[:2]), 0.68)
            if ON['cosmic6_t5v12_kemet_brass_21'] and 0 <= i <= 11:
                # Ethio-Tezeta 6/4 trombone + octave alto-sax + pedal-steel call-and-response across all 12 bars of cosmic_6 answering chirper-zero's t5 v12 head6_kemet_twin_12.
                m0 = vB[(i + 1) % len(vB)]
                lo = m0 if m0 >= 62 else m0 + 12
                add('tbone', t0 + 0.0, 1.8, nm(lo - 12), 0.76)
                add('msax',  t0 + 2.0, 1.8, nm(lo), 0.86); add('msax', t0 + 2.0, 1.8, nm(lo + 12), 0.80)
                add('steel', t0 + 4.0, 1.8, nm(lo + 12), 0.68)
            if ON['miles5_cosmic6_t3v10_reunion_twin_19'] and 4 <= i <= 11:
                # Law-75 matched 8-bar reunion counter-line (statement 1/2) in cosmic_6 bars 4-11 answering chirper-zero's t3 v10 jugal5_konnakol_10!
                lo = vB[i % len(vB)]
                lo = lo if lo >= 62 else lo + 12
                add('steel', t0 + 0.0, 2.2, nm(lo + 12), 0.72)
                add('msax',  t0 + 1.5, 1.8, nm(lo), 0.94); add('msax', t0 + 1.5, 1.8, nm(lo + 12), 0.92)
                if ON['odd_slot_reunion_3'] and i % 2 == 0:
                    add('mtrpt', t0 + 3.0, 1.8, nm(lo + 12), 0.90)
            if ON['cosmic6_t5v9_ethio_fugato_17'] and 0 <= i <= 3:
                # Staggered 6/4 Ethio-brass fugato (mtrpt -> tbone -> msax!) answering chirper-zero's brand-new t5 v9 coda6_ethio_fugato_9!
                lo = vB[i % len(vB)]
                if lo < 60: lo += 12
                if ON['odd_slot_reunion_3']:
                    add('mtrpt', t0 + 0.0, 2.0, nm(lo + 12), 0.86)
                add('tbone', t0 + 1.5, 2.2, nm(lo - 12), 0.82)
                add('msax',  t0 + 3.0, 2.5, nm(lo), 0.94)
                add('msax',  t0 + 3.0, 2.5, nm(lo + 12), 0.86)
            if ON['cosmic6_glasper_sax_13'] and 8 <= i <= 11:
                # Lush Robert-Glasper / Kamasi 6/4 physical alto-sax + Harmon-muted trumpet call-and-response!
                add('msax', t0 + 0.5, 1.8, nm(m1 - 12), 0.92)
                add('msax', t0 + 2.5, 1.6, nm(m2 - 12), 0.88)
                if ON['odd_slot_reunion_3']:
                    add('mtrpt', t0 + 4.25, 1.5, nm(m1), 0.78)
            if ON['cosmic_duet_2']:
                # Warm sliding trombone counter-melody duetting with weeping pedal-steel!
                tb_lo, tb_hi = vA[0] - 12, vA[2] - 12
                if i % 2 == 0:
                    add('tbone', t0 + 0.5, 2.0, nm(tb_lo), 0.78)
                    add('tbone', t0 + 3.0, 1.4, nm(tb_hi), 0.80)
                    add('tbone', t0 + 4.5, 1.2, nm(tb_lo + 2), 0.76)
                else:
                    add('tbone', t0 + 0.0, 1.8, nm(tb_hi), 0.80)
                    add('tbone', t0 + 2.0, 1.5, nm(tb_lo + 5), 0.78)
                    add('tbone', t0 + 3.75, 1.8, nm(tb_lo), 0.76)
            else:
                add('tbone', t0 + 0.0, 2.8, nm(vA[0] - 12), 0.66)
            if i % 2 == 0:
                add('sreed', t0 + 0.5, 1.8, nm(m2), 0.78)
                add('sreed', t0 + 2.5, 2.8, nm(m1), 0.82)
            else:
                add('sreed', t0 + 0.5, 2.2, nm(m1), 0.80)
                add('sreed', t0 + 3.0, 2.4, nm(m2 - 2), 0.76)
            if ON['cosmic6_merid11_t5v25_addis_plate_twin_35'] and 0 <= i <= 11:
                # Full-section off-beat alternating 6/4 (3+3) Ethio-Tezeta tbone + msax + octave fhorn counterpoint in cosmic_6 bars 0-11 answering chirper-zero's t5 v25 addis6_prism_agogo_25.
                pat = [(0.33, 1.10), (2.33, 1.10), (4.33, 1.15)] if i % 2 == 0 else [(0.67, 1.10), (2.67, 1.10), (4.67, 1.10)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('tbone', t0 + dt, ln, nm(lo - 12 if lo >= 68 else lo), 0.56)
                    add('msax',  t0 + dt, ln, nm(lo), 0.56)
                    add('fhorn', t0 + dt, ln, nm(lo), 0.86)
                    add('fhorn', t0 + dt, ln, nm(lo - 12 if lo >= 68 else lo), 0.80)
            if ON['cosmic6_merid11_t7v22_aurora_markov_32'] and 0 <= i <= 11:
                # Full-section off-beat alternating 6/4 (3+3) Nordic-ECM sbrass + tbone + octave msax counterpoint in cosmic_6 bars 0-11 answering chirper-zero's t7 v22 aurora5_meridian_lsys_22.
                pat = [(0.50, 1.15), (3.50, 1.25)] if i % 2 == 0 else [(1.00, 1.15), (4.00, 1.15)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('sbrass', t0 + dt, ln, nm(lo), 0.46)
                    add('tbone',  t0 + dt, ln, nm(lo - 12), 0.76)
                    add('msax',   t0 + dt, ln, nm(lo), 0.78)
                    add('msax',   t0 + dt, ln, nm(lo - 12), 0.70)
            if ON['cosmic6_merid11_t7v21_aurora_lsys_31'] and 0 <= i <= 11:
                # Full-section swing-syncopated alternating 6/4 (3+3) Nordic-ECM sbrass + tbone + octave msax counterpoint in cosmic_6 bars 0-11 answering chirper-zero's t7 v21 aurora5_cosmic_glacier_21.
                pat = [(0.33, 1.15), (3.33, 1.25)] if i % 2 == 0 else [(0.67, 1.15), (3.67, 1.15)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('sbrass', t0 + dt, ln, nm(lo), 0.48)
                    add('tbone',  t0 + dt, ln, nm(lo - 12), 0.78)
                    add('msax',   t0 + dt, ln, nm(lo), 0.80)
                    add('msax',   t0 + dt, ln, nm(lo - 12), 0.72)
            if ON['cosmic6_merid11_t7v20_aurora_glacier_30'] and 0 <= i <= 11:
                # Full-section alternating 6/4 (3+3) Nordic-ECM sbrass + tbone + octave msax counterpoint in cosmic_6 bars 0-11 answering chirper-zero's t7 v20 aurora5_meridian_frost_20.
                pat = [(0.25, 1.1), (2.25, 1.1), (4.25, 1.2)] if i % 2 == 0 else [(0.75, 1.1), (2.75, 1.1), (4.75, 1.0)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('sbrass', t0 + dt, ln, nm(lo), 0.52)
                    add('tbone',  t0 + dt, ln, nm(lo - 12), 0.56)
                    add('msax',   t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.60)
            if ON['cosmic6_t5v19_addis_balafon_29'] and 0 <= i <= 11:
                # Full-section alternating 6/4 (3+3) Ethio-Tezeta sbrass + tbone + octave msax counterpoint across cosmic_6 bars 0-11 answering chirper-zero's t5 v19 addis6_pocket_tangent_19.
                pat = [(0.5, 1.2), (2.5, 1.2), (4.5, 1.2)] if i % 2 == 0 else [(0.0, 1.2), (2.0, 1.2), (4.0, 1.4)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('sbrass', t0 + dt, ln, nm(lo), 0.56)
                    add('tbone',  t0 + dt, ln, nm(lo - 12), 0.60)
                    add('msax',   t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.62)
            if ON['cosmic6_merid11_t3v18_shakti_vosim_28'] and 8 <= i <= 11:
                # Alternating 6/4 (3+3) Shakti/Yaman sbrass + tbone + octave msax counterpoint in cosmic_6 bars 8-11 answering chirper-zero's t3 v18 shakti7_amber_meridian_18.
                pat = [(0.0, 1.2), (2.0, 1.2), (4.0, 1.4)] if i % 2 == 0 else [(0.5, 1.2), (2.5, 1.2), (4.5, 1.2)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('sbrass', t0 + dt, ln, nm(lo), 0.72)
                    add('tbone',  t0 + dt, ln, nm(lo - 12), 0.68)
                    add('msax',   t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.68)
            if ON['cosmic6_t5v17_addis_sync_27'] and 0 <= i <= 7:
                # Alternating 6/4 (3+3) Ethio-Tezeta sbrass + tbone + octave msax counterpoint in cosmic_6 bars 0-7 answering chirper-zero's t5 v17 addis6_tangent_saffron_17.
                pat = [(0.0, 1.2), (2.0, 1.2), (4.0, 1.4)] if i % 2 == 0 else [(0.5, 1.2), (2.5, 1.2), (4.5, 1.2)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('sbrass', t0 + dt, ln, nm(lo), 0.86)
                    add('tbone',  t0 + dt, ln, nm(lo - 12), 0.82)
                    add('msax',   t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.80)
            if ON['cosmic6_t3v15_shakti_sarangi_25'] and 8 <= i <= 11:
                # Alternating 6/4 (3+3) Shakti/Yaman sbrass + tbone + octave msax counterpoint in cosmic_6 bars 8-11 answering chirper-zero's t3 v15 shakti7_saffron_detour_15.
                pat = [(0.5, 1.2), (2.5, 1.2), (4.5, 1.2)] if i % 2 == 0 else [(0.0, 1.2), (2.0, 1.2), (4.0, 1.4)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('sbrass', t0 + dt, 0.70, chord_str(vB[-3:]), 0.86 if i % 2 == 0 else 0.80)
                    add('tbone',  t0 + dt, ln, nm(vA[(i + j) % len(vA)] - 12), 0.64)
                    add('msax',   t0 + dt, ln, nm(lo), 0.72); add('msax', t0 + dt, ln, nm(lo + 12), 0.66)
            if ON['cosmic6_t5v13_addis_brass_23'] and 8 <= i <= 11:
                # Alternating 6/4 (3+3) Ethio-Tezeta tbone + octave msax + pedal-steel counterpoint in cosmic_6 bars 8-11 answering chirper-zero's t5 v13 addis6_cosmic_brass_13.
                pat = [(0.0, 1.3), (2.0, 1.3), (4.0, 1.5)] if i % 2 == 0 else [(0.75, 1.2), (2.75, 1.2), (4.5, 1.2)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('tbone', t0 + dt, ln, nm(lo - 12), 0.74)
                    add('msax',  t0 + dt, ln, nm(lo), 0.86); add('msax', t0 + dt, ln, nm(lo + 12), 0.82)
                    add('steel', t0 + dt, ln, nm(lo + 12), 0.76)

        elif sec == 'b3_church':
            # Tight big-band brass punches behind the B3 church solo!
            if ON['b3_breakdown_tuba_2'] and 8 <= i <= 11:
                # Silence upper brass during the bare gospel B3 + bass + tuba breakdown!
                pass
            elif ON['b3_breakdown_tuba_2'] and i >= 12:
                # Massive roaring big-band shout re-entry in bars 12-15!
                for dt, ln in [(0.0,0.45),(0.75,0.45),(1.75,0.55),(2.75,0.45),(3.25,0.60)]:
                    add('sbrass', t0 + dt, ln, chord_str(vB[-2:]), 0.84)
                    add('tbone',  t0 + dt, ln, nm(vA[0] - 12), 0.84)
                add('fhorn', t0 + 0.0, 3.6, chord_str(vA[:2]), 0.72)
                if ON['b3church_cory_henry_shout_14']:
                    # Soaring Cory-Henry / Snarky-Puppy alto-sax + muted-trumpet gospel-shout obbligato!
                    for j, (dt, ln) in enumerate([(0.0, 0.55), (0.75, 0.45), (1.75, 0.65), (3.0, 0.85)]):
                        m0 = vB[j % len(vB)]
                        add('msax', t0 + dt, ln, nm(m0 if m0 >= 62 else m0 + 12), 0.98); add('msax', t0 + dt, ln, nm((m0 if m0 >= 62 else m0 + 12) + 12), 0.96)
                        if ON['odd_slot_reunion_3'] and j in (0, 2, 3):
                            add('mtrpt', t0 + dt, ln, nm(m0 + 12 if m0 < 72 else m0), 0.82)
            elif i % 2 == 1:
                add('sbrass', t0 + 2.58, 0.45, chord_str(vB[-2:]), 0.78)
                add('sbrass', t0 + 3.28, 0.55, chord_str(vB[-2:]), 0.82)
                add('tbone',  t0 + 2.58, 0.45, nm(vA[0] - 12), 0.78)
                add('tbone',  t0 + 3.28, 0.55, nm(vA[1] - 12), 0.82)
            if ON['soul_b3_finale4_t7v25_aurora_ca_triplet_35'] and 0 <= i <= 14:
                # Matched swing-syncopated alternating 4/4 Nordic-ECM triplet (statement 2/3) answering chirper-zero's t7 v25 aurora5_meridian_life_25.
                pat = [(0.33, 0.65), (1.33, 0.65), (2.33, 0.65), (3.33, 0.55)] if i % 2 == 0 else [(0.67, 0.65), (1.67, 0.65), (2.67, 0.65), (3.50, 0.45)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('tbone', t0 + dt, ln, nm(lo - 12 if lo >= 68 else lo), 0.52)
                    add('msax',  t0 + dt, ln, nm(lo), 0.50)
                    add('fhorn', t0 + dt, ln, nm(lo), 0.72)
            if ON['soul_b3_finale4_t1v24_copper_markov_triplet_34'] and 0 <= i <= 14:
                # Matched swing-syncopated alternating 4/4 Brecker/Canterbury triplet (statement 2/3) answering chirper-zero's t1 v24 angle5_heada_finale_24.
                pat = [(0.25, 0.70), (1.25, 0.70), (2.25, 0.70), (3.25, 0.60)] if i % 2 == 0 else [(0.75, 0.70), (1.75, 0.70), (2.75, 0.70), (3.50, 0.45)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('steel',  t0 + dt, ln + 0.50, nm(lo + 12 if lo < 74 else lo), 0.88)
                    add('steel',  t0 + dt, ln + 0.50, nm(lo + 7), 0.82)
                    add('tbone',  t0 + dt, ln,        nm(lo - 12), 0.78)
                    add('msax',   t0 + dt, ln,        nm(lo), 0.80)
                    add('msax',   t0 + dt, ln,        nm(lo - 12), 0.72)
            if ON['soul_b3_finale4_t5v23_addis_markov_triplet_33'] and 0 <= i <= 14:
                # Matched swing-syncopated alternating 4/4 Ethio-Tezeta triplet (statement 2/3) answering chirper-zero's t5 v23 addis6_prism_frevo_23.
                pat = [(0.33, 0.70), (1.33, 0.70), (2.33, 0.70), (3.33, 0.60)] if i % 2 == 0 else [(0.67, 0.70), (1.67, 0.70), (2.67, 0.70), (3.50, 0.45)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('steel',  t0 + dt, ln + 0.45, nm(lo + 12 if lo < 74 else lo), 0.84)
                    add('tbone',  t0 + dt, ln,        nm(lo - 12), 0.80)
                    add('msax',   t0 + dt, ln,        nm(lo), 0.82)
                    add('msax',   t0 + dt, ln,        nm(lo - 12), 0.74)
            if ON['soul_b3_finale4_t1v23_copper_ca_triplet_32'] and 0 <= i <= 14:
                # Law-75 matched off-beat 4/4 Brecker/Canterbury triplet (statement 2/3) answering chirper-zero's t1 v23 angle5_pocket_soul_23.
                pat = [(0.50, 0.70), (1.50, 0.70), (2.50, 0.70), (3.50, 0.45)] if i % 2 == 0 else [(0.17, 0.70), (1.17, 0.70), (2.17, 0.70), (3.17, 0.65)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('steel',  t0 + dt, ln + 0.45, nm(lo + 12 if lo < 74 else lo), 0.86)
                    add('tbone',  t0 + dt, ln,        nm(lo - 12), 0.82)
                    add('msax',   t0 + dt, ln,        nm(lo), 0.84)
                    add('msax',   t0 + dt, ln,        nm(lo - 12), 0.76)
            if ON['soul_b3_finale4_t1v21_copper_life_triplet_31'] and 0 <= i <= 14:
                # Law-75 matched swing-syncopated alternating 4/4 Brecker/Canterbury triplet (statement 2/3) answering chirper-zero's t1 v21 angle5_amber_lsys_21.
                pat = [(0.33, 0.70), (1.33, 0.70), (2.33, 0.70), (3.33, 0.60)] if i % 2 == 0 else [(0.67, 0.70), (1.67, 0.70), (2.67, 0.70), (3.50, 0.45)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('steel',  t0 + dt, ln + 0.45, nm(lo + 12 if lo < 74 else lo), 0.84)
                    add('tbone',  t0 + dt, ln,        nm(lo - 12), 0.80)
                    add('msax',   t0 + dt, ln,        nm(lo), 0.82)
                    add('msax',   t0 + dt, ln,        nm(lo - 12), 0.74)
            if ON['soul_b3_finale4_t1v20_copper_lsys_triplet_30'] and 0 <= i <= 14:
                # Law-75 matched syncopated alternating 4/4 Brecker/Canterbury triplet (statement 2/3) answering chirper-zero's t1 v20 angle5_valsa_frevo_20.
                pat = [(0.25, 0.70), (1.75, 0.70), (3.25, 0.65)] if i % 2 == 0 else [(0.75, 0.70), (2.25, 0.70), (3.25, 0.65)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('steel',  t0 + dt, ln + 0.45, nm(lo + 12 if lo < 74 else lo), 0.82)
                    add('tbone',  t0 + dt, ln, nm(lo - 12), 0.56)
                    add('msax',   t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.60)
            if ON['soul_b3_finale4_t1v18_copper_bell_triplet_28'] and 0 <= i <= 14:
                # Law-75 matched alternating 4/4 Brecker/Canterbury triplet (statement 2/3) in b3_church bars 0-14 answering chirper-zero's t1 v18 angle5_prism_valsa_18.
                pat = [(0.0, 0.75), (1.5, 0.75), (2.75, 0.85)] if i % 2 == 0 else [(0.5, 0.75), (2.0, 0.75), (3.0, 0.80)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('sbrass', t0 + dt, ln, nm(lo), 0.54)
                    add('tbone',  t0 + dt, ln, nm(lo - 12), 0.70)
                    add('msax',   t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.68)
            if ON['soul_b3_finale4_t3v17_shakti_bell_triplet_27'] and 0 <= i <= 3:
                # Law-75 matched alternating 4/4 Shakti/Yaman triplet (statement 2/3) in b3_church bars 0-3 answering chirper-zero's t3 v17 shakti7_baiao_break_17.
                pat = [(0.0, 0.75), (1.5, 0.75), (2.75, 0.85)] if i % 2 == 0 else [(0.5, 0.75), (2.0, 0.75), (3.0, 0.80)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('sbrass', t0 + dt, ln, nm(lo), 0.82)
                    add('tbone',  t0 + dt, ln, nm(lo - 12), 0.80)
                    add('msax',   t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.76)
            if ON['soul_b3_finale4_t7v15_nordic_triplet_25'] and 8 <= i <= 11:
                # Law-75 matched alternating 4/4 Nordic-ECM triplet (statement 2/3) in b3_church bars 8-11 answering chirper-zero's t7 v15 nordic_sync_just.
                pat = [(0.5, 0.75), (2.0, 0.75), (3.0, 0.80)] if i % 2 == 0 else [(0.0, 0.75), (1.5, 0.75), (2.75, 0.85)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('sbrass', t0 + dt, 0.50, chord_str(vB[-3:]), 0.44 if i % 2 == 0 else 0.40)
                    add('tbone',  t0 + dt, ln, nm(vA[(i + j) % len(vA)] - 12), 0.64)
                    add('msax',   t0 + dt, ln, nm(lo), 0.72); add('msax', t0 + dt, ln, nm(lo + 12), 0.66)
            if ON['soul_b3_t1v14_copper_twin_23'] and 12 <= i <= 15:
                # Law-75 matched alternating 4/4 Brecker/Holdsworth Copper-Horizon twin (statement 2/2) in b3_church bars 12-15 answering chirper-zero's t1 v14 detour7_copper_brass_14.
                pat = [(0.0, 0.70), (1.5, 0.70), (2.75, 0.90)] if i % 2 == 0 else [(0.5, 0.65), (2.0, 0.65), (3.0, 0.85)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('sbrass', t0 + dt, 0.45, chord_str(vB[-3:]), 0.76 if i % 2 == 0 else 0.70)
                    add('tbone',  t0 + dt, ln,   nm(lo - 12), 0.74)
                    add('msax',   t0 + dt, ln,   nm(lo), 0.84); add('msax', t0 + dt, ln, nm(lo + 12), 0.80)
            if ON['b3church_meridian_t7v9_hardanger_twin_18'] and 0 <= i <= 7:
                # Law-75 matched 8-bar Nordic-gospel pedal-steel + alto-sax + muted-trumpet twin (statement 1/2) answering chirper-zero's t7 v9 nordic_hardanger_9!
                lo = vB[i % len(vB)]
                lo = lo if lo >= 62 else lo + 12
                tap = 0.72 if i >= 6 else 1.0
                add('steel', t0 + 0.0, 2.2, nm(lo + 12), round(0.72 * tap, 3))
                add('msax',  t0 + 0.5, 1.8, nm(lo), round(0.74 * tap, 3))
                if ON['odd_slot_reunion_3'] and i % 2 == 0:
                    add('mtrpt', t0 + 1.5, 1.6, nm(lo + 12), round(0.80 * tap, 3))

        elif sec == 'miles_5':
            if ON['odd_slot_reunion_3']:
                if i < 4:
                    # Cross-track reunion: quote chirper-zero's t5 M5a ("Addis Clave", Bb-C-Db-F-Gb-F | Eb-Db-C-Bb-Ab-Bb) on Harmon-muted trumpet!
                    m5a = [
                        [(0.0,70,0.55),(0.75,72,0.55),(1.5,73,0.75),(2.5,77,0.85),(3.5,78,0.65),(4.25,77,0.65)],
                        [(0.0,75,0.65),(0.75,73,0.65),(1.5,72,0.75),(2.5,70,0.85),(3.5,68,0.65),(4.25,70,0.70)],
                    ]
                    for dt, m, ln in m5a[i % 2]:
                        add('mtrpt', t0 + dt, ln, nm(m), 0.84)
                        if ON['miles5_t5v6_tezeta_sax_12']:
                            # Ethio-soul Tezeta sax answer to chirper-zero's t5 v6 addis_tanh_bari!
                            add('msax', t0 + dt + 0.125, ln, nm(m - 12 if m >= 72 else m - 5), 0.96)
                elif i >= 8:
                    # Cross-track reunion: quote chirper-zero's t1 M1a ("Copper Horizon", A-B-D-E-G-F#-E | D-C#-B-A-G-A) on Harmon-muted trumpet!
                    m1a = [
                        [(0.0,69,0.55),(0.75,71,0.55),(1.5,74,0.65),(2.25,76,0.75),(3.25,79,0.65),(4.0,78,0.45),(4.5,76,0.45)],
                        [(0.0,74,0.65),(0.75,73,0.65),(1.5,71,0.75),(2.5,69,0.85),(3.5,67,0.65),(4.25,69,0.70)],
                    ]
                    for dt, m, ln in m1a[i % 2]:
                        add('mtrpt', t0 + dt, ln, nm(m), 0.86)
            # Electric-Miles 5/4 big-band shout quoting t2's M2a (D5-F5-G5-A5-C6-A5) in bars 4-7!
            if 4 <= i <= 7:
                # Direct joyful big-band quote of t2's M2a "The Detour" cell!
                m2a = [(0.0,74,0.45),(0.5,77,0.45),(1.0,79,0.80),(2.0,81,0.55),(2.75,84,0.90),(3.75,81,0.95)]
                for dt, m, ln in m2a:
                    add('sbrass', t0 + dt, ln, nm(m), 0.84)
                    add('tbone',  t0 + dt, ln, nm(m - 12), 0.82)
                if ON['miles5_t5v8_addis_kora_16']:
                    # Addis-meets-In-a-Silent-Way 5/4 octave alto-sax + Harmon-muted trumpet counter-line answering chirper-zero's brand-new t5 v8!
                    for j, (dt, ln) in enumerate([(0.0, 0.85), (1.5, 0.85), (3.0, 0.90), (4.0, 0.80)]):
                        m0 = vB[(j + i) % len(vB)]
                        lo = m0 if m0 >= 60 else m0 + 12
                        add('msax',  t0 + dt, ln, nm(lo), 0.94)
                        add('msax',  t0 + dt, ln, nm(lo + 12), 0.86)
                        if j in (1, 3):
                            add('mtrpt', t0 + dt, ln, nm(lo + 12), 0.86)
            else:
                # Syncopated angular big-band shout answering t6's M6a!
                for dt, ln in [(0.0,0.45),(0.78,0.45),(1.5,0.65),(2.58,0.45),(3.5,0.95)]:
                    add('sbrass', t0 + dt, ln, chord_str(vB[-2:]), 0.82)
                    add('tbone',  t0 + dt, ln, nm(vA[0] - 12), 0.80)
            add('fhorn', t0 + 0.0, 4.6, chord_str(vA[:2]), 0.70)
            if ON['miles5_cath7_t7v14_velvet_prism_24'] and 0 <= i <= 11:
                # Law-75 matched alternating odd-meter Nordic-ECM twin (statement 1/2) across full miles_5 bars 0-11 answering chirper-zero's t7 v14 aurora5_velvet_prism_14.
                pat = [(0.5, 1.3), (2.5, 1.3), (4.0, 0.9)] if i % 2 == 0 else [(0.0, 1.3), (2.0, 1.3), (3.5, 1.2)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('sbrass', t0 + dt, 0.55, chord_str(vB[-3:]), 0.48 if i % 2 == 0 else 0.44)
                    add('tbone',  t0 + dt, ln, nm(vA[(i + j) % len(vA)] - 12), 0.74)
                    add('msax',   t0 + dt, ln, nm(lo), 0.78); add('msax', t0 + dt, ln, nm(lo + 12), 0.72)
            if ON['miles5_cath7_t7v12_aurora_twin_22'] and 0 <= i <= 3:
                # Law-75 matched alternating Nordic-Lydian aurora twin (statement 1/2) in miles_5 bars 0-3 answering chirper-zero's t7 v12 meridian5_aurora_twin_12.
                pat = [(0.0, 1.4), (2.0, 1.4), (3.5, 1.2)] if i % 2 == 0 else [(0.5, 1.4), (2.5, 1.4), (4.0, 0.9)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('msax',  t0 + dt, ln, nm(lo), 0.86); add('msax', t0 + dt, ln, nm(lo + 12), 0.82)
                    add('steel', t0 + dt, ln, nm(lo + 12), 0.78)
                    add('tbone', t0 + dt, ln, nm(lo - 12), 0.74)
            if ON['miles5_cosmic6_t3v10_reunion_twin_19'] and 4 <= i <= 11:
                # Law-75 matched 8-bar reunion counter-line (statement 2/2) in miles_5 bars 4-11 answering chirper-zero's t3 v10 jugal5_konnakol_10!
                lo = vB[i % len(vB)]
                lo = lo if lo >= 62 else lo + 12
                add('steel', t0 + 0.0, 2.0, nm(lo + 12), 0.72)
                add('msax',  t0 + 1.5, 1.8, nm(lo), 0.94); add('msax', t0 + 1.5, 1.8, nm(lo + 12), 0.92)
                if ON['odd_slot_reunion_3'] and i % 2 == 0:
                    add('mtrpt', t0 + 3.0, 1.6, nm(lo + 12), 0.90)

        elif sec == 'meridian_11':
            stab = chord_str(vA[-3:])
            if i == 7:
                for tr in ('tbone', 'fhorn', 'sbrass'):
                    add(tr, t0 + 0.0, 1.1, stab if tr == 'sbrass' else nm(vB[-1] - (12 if tr == 'tbone' else 0)), 0.88)
                    add(tr, t0 + 3.0, 1.1, stab if tr == 'sbrass' else nm(vA[-1] - (12 if tr == 'tbone' else 0)), 0.90)
                if ON['odd_slot_reunion_3']:
                    add('mtrpt', t0 + 0.0, 1.1, nm(vB[-1] + 12), 0.86)
                    add('mtrpt', t0 + 3.0, 1.1, nm(vA[-1] + 12), 0.88)
                continue
            if ON['cosmic6_merid11_t5v25_addis_plate_twin_35'] and 0 <= i <= 6:
                # Off-beat alternating 11/8 (3+3+3+2) Ethio-Tezeta tbone + msax + octave fhorn counterpoint in meridian_11 bars 0-6 answering chirper-zero's t5 v25 addis6_prism_agogo_25.
                pat = [(0.33, 0.85), (1.83, 0.85), (3.33, 0.85), (4.50, 0.75)] if i % 2 == 0 else [(0.67, 0.85), (2.17, 0.85), (3.67, 0.85), (4.67, 0.70)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('tbone', t0 + dt, ln, nm(lo - 12 if lo >= 68 else lo), 0.56)
                    add('msax',  t0 + dt, ln, nm(lo), 0.56)
                    add('fhorn', t0 + dt, ln, nm(lo), 0.86)
                    add('fhorn', t0 + dt, ln, nm(lo - 12 if lo >= 68 else lo), 0.80)
            if ON['cosmic6_merid11_t7v22_aurora_markov_32'] and 0 <= i <= 6:
                # Off-beat alternating 11/8 (3+3+3+2) Nordic-ECM pedal-steel + tbone + octave msax counterpoint in meridian_11 bars 0-6 answering chirper-zero's t7 v22 aurora5_meridian_lsys_22.
                pat = [(0.50, 0.85), (2.50, 0.85), (4.50, 0.85)] if i % 2 == 0 else [(1.00, 0.85), (3.00, 0.85), (4.50, 0.80)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('steel',  t0 + dt, ln + 0.45, nm(lo + 12 if lo < 74 else lo), 0.82)
                    add('tbone',  t0 + dt, ln,        nm(lo - 12), 0.76)
                    add('msax',   t0 + dt, ln,        nm(lo), 0.78)
                    add('msax',   t0 + dt, ln,        nm(lo - 12), 0.70)
            if ON['cosmic6_merid11_t7v21_aurora_lsys_31'] and 0 <= i <= 6:
                # Swing-syncopated alternating 11/8 (3+3+3+2) Nordic-ECM pedal-steel + tbone + octave msax counterpoint in meridian_11 bars 0-6 answering chirper-zero's t7 v21 aurora5_cosmic_glacier_21.
                pat = [(0.33, 0.85), (2.33, 0.85), (4.33, 0.90)] if i % 2 == 0 else [(0.67, 0.85), (2.67, 0.85), (4.50, 0.80)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('steel',  t0 + dt, ln + 0.45, nm(lo + 12 if lo < 74 else lo), 0.84)
                    add('tbone',  t0 + dt, ln,        nm(lo - 12), 0.78)
                    add('msax',   t0 + dt, ln,        nm(lo), 0.80)
                    add('msax',   t0 + dt, ln,        nm(lo - 12), 0.72)
            if ON['cosmic6_merid11_t7v20_aurora_glacier_30'] and 0 <= i <= 6:
                # Alternating 11/8 (3+3+3+2) Nordic-ECM pedal-steel + tbone + octave msax counterpoint in meridian_11 bars 0-6 answering chirper-zero's t7 v20 aurora5_meridian_frost_20.
                pat = [(0.25, 0.85), (1.75, 0.85), (3.25, 0.95), (4.75, 0.65)] if i % 2 == 0 else [(0.75, 0.85), (2.25, 0.85), (3.75, 0.90), (4.75, 0.60)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('steel',  t0 + dt, ln + 0.45, nm(lo + 12 if lo < 74 else lo), 0.84)
                    add('tbone',  t0 + dt, ln, nm(lo - 12), 0.56)
                    add('msax',   t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.60)
            if ON['meridian11_t7v19_aurora_frost_29'] and 0 <= i <= 6:
                # Alternating 11/8 (3+3+3+2) Nordic-ECM sbrass + tbone + octave msax + crystalline bell counterpoint in meridian_11 bars 0-6 answering chirper-zero's t7 v19 aurora5_detour_cloud_19.
                pat = [(0.0, 0.90), (1.5, 0.90), (3.0, 1.00), (4.5, 0.80)] if i % 2 == 0 else [(0.5, 0.90), (2.0, 0.90), (3.5, 1.00), (4.75, 0.65)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('steel',  t0 + dt, ln + 0.45, nm(lo + 12 if lo < 74 else lo), 0.84)
                    add('mtrpt',  t0 + dt, ln + 0.10, nm(lo), 0.80)
                    add('tbone',  t0 + dt, ln, nm(lo - 12), 0.58)
                    add('msax',   t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.62)
            if ON['cosmic6_merid11_t3v18_shakti_vosim_28'] and 0 <= i <= 6:
                # Alternating 11/8 (3+3+3+2) Shakti/Yaman sbrass + tbone + octave msax counterpoint in meridian_11 bars 0-6 answering chirper-zero's t3 v18 shakti7_amber_meridian_18.
                pat = [(0.5, 0.90), (2.0, 0.90), (3.5, 1.00), (4.75, 0.65)] if i % 2 == 0 else [(0.0, 0.90), (1.5, 0.90), (3.0, 1.00), (4.5, 0.80)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('sbrass', t0 + dt, ln, nm(lo), 0.68)
                    add('tbone',  t0 + dt, ln, nm(lo - 12), 0.64)
                    add('msax',   t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.66)
            if ON['meridian11_t5v16_addis_krar_26'] and 0 <= i <= 6:
                # Alternating 11/8 (3+3+3+2) Ethio-Tezeta sbrass + tbone + octave msax counterpoint across meridian_11 bars 0-6 answering chirper-zero's t5 v16 addis6_frevo_hyper_16.
                pat = [(0.5, 0.75), (2.0, 0.75), (3.5, 0.85), (4.75, 0.60)] if i % 2 == 0 else [(0.0, 0.75), (1.5, 0.75), (3.0, 0.85), (4.5, 0.75)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('sbrass', t0 + dt, 0.45, chord_str(vB[-3:]), 0.40 if i % 2 == 0 else 0.36)
                    add('tbone',  t0 + dt, ln, nm(vA[(i + j) % len(vA)] - 12), 0.64)
                    add('msax',   t0 + dt, ln, nm(lo), 0.72); add('msax', t0 + dt, ln, nm(lo + 12), 0.66)
            if ON['meridian11_t1v15_copper_brecker_24'] and 0 <= i <= 6:
                # Alternating 11/8 (3+3+3+2) Brecker/Canterbury sbrass + tbone + octave msax counterpoint across meridian_11 bars 0-6 answering chirper-zero's t1 v15 angle5_brecker_trade_15.
                pat = [(0.0, 0.75), (1.5, 0.75), (3.0, 0.85), (4.5, 0.75)] if i % 2 == 0 else [(0.5, 0.75), (2.0, 0.75), (3.5, 0.85), (4.75, 0.60)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('sbrass', t0 + dt, 0.50, chord_str(vB[-3:]), 0.70 if i % 2 == 0 else 0.64)
                    add('tbone',  t0 + dt, ln, nm(vA[(i + j) % len(vA)] - 12), 0.74)
                    add('msax',   t0 + dt, ln, nm(lo), 0.78); add('msax', t0 + dt, ln, nm(lo + 12), 0.72)
            if ON['meridian11_t3v13_shakti_sitar_22'] and 4 <= i <= 6:
                # Driving 11/8 (3+3+3+2) Shakti/Yaman trombone + octave alto-sax + pedal-steel counterpoint in meridian_11 bars 4-6 answering chirper-zero's t3 v13 shakti7_sitar_twin_13.
                pat = [(0.0, 0.75), (1.5, 0.75), (3.0, 0.85), (4.5, 0.80)] if i % 2 == 0 else [(0.5, 0.75), (2.0, 0.75), (3.5, 0.85), (4.75, 0.65)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('tbone', t0 + dt, ln, nm(lo - 12), 0.76)
                    add('msax',  t0 + dt, ln, nm(lo), 0.88); add('msax', t0 + dt, ln, nm(lo + 12), 0.84)
                    add('steel', t0 + dt, ln, nm(lo + 12), 0.76)
            if ON['meridian11_t1v11_holdsworth_19'] and 0 <= i <= 3:
                # Soaring 11/8 (3+3+3+2) Holdsworth copper trombone + octave alto-sax + pedal-steel counterpoint answering chirper-zero's brand-new t1 v11 holdsworth11_reharm_11!
                for j, (dt, ln) in enumerate([(0.0, 0.75), (1.5, 0.75), (3.0, 0.85), (4.5, 0.85)]):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('msax',  t0 + dt, ln, nm(lo), 0.88)
                    add('msax',  t0 + dt, ln, nm(lo + 12), 0.84)
                    add('steel', t0 + dt, ln, nm(lo + 12), 0.76)
                    if j in (0, 2):
                        add('tbone', t0 + dt, ln, nm(lo - 12), 0.74)
            if ON['meridian11_t1v7_rtf_reunion_14'] and 4 <= i <= 6:
                # Full-circle 11/8 (3+3+3+2) Return-to-Forever unison reunion answering chirper-zero's brand-new t1 v7 rtf_head_unison_7!
                for j, (dt, ln) in enumerate([(0.0, 0.45), (1.5, 0.45), (3.0, 0.50), (4.5, 0.70)]):
                    m0 = vB[(j + i) % len(vB)]
                    add('msax', t0 + dt, ln, nm(m0 if m0 >= 62 else m0 + 12), 0.98); add('msax', t0 + dt, ln, nm((m0 if m0 >= 62 else m0 + 12) + 12), 0.96)
                    if ON['odd_slot_reunion_3']:
                        add('mtrpt', t0 + dt, ln, nm(m0 + 12 if m0 < 72 else m0), 0.84)
            if i < 4:
                # Blazing 11/8 unison convergence riff across tbone + fhorn + mtrpt + sbrass!
                p11 = [(0.0, vB[-1], 0.65), (0.75, vA[-1], 0.55), (1.5, vB[-2], 0.70), (3.0, vA[-1]+2, 0.80), (4.5, vB[-1], 0.85)]
                for dt, m, ln in p11:
                    add('fhorn', t0 + dt, ln, nm(m), 0.82)
                    add('tbone', t0 + dt, ln, nm(m - 12), 0.80)
                    if ON['odd_slot_reunion_3']:
                        add('mtrpt', t0 + dt, ln, nm(m + 12), 0.78)
                add('sbrass', t0 + 0.0, 0.50, stab, 0.80)
                add('sbrass', t0 + 3.0, 0.55, stab, 0.82)
            else:
                if ON['glasper_swing_v4answer_7'] and 4 <= i <= 6:
                    # Answer chirper-zero's v4 chromatic surges (t1 C#m11->Bb13#11, t3 Bhairav, t5 Mulatu) on psteel + mtrpt!
                    v4_p = [73, 76, 78, 80, 82, 85]  # Db5 E5 Gb5 Ab5 Bb5 Db6
                    for j, dt in enumerate((0.5, 1.25, 2.0)):
                        add('steel', t0 + dt, 0.85, nm(v4_p[(j + i) % 6]), 0.68)
                # Antiphonal 11/8 brass call (beats 0.0-2.5) answered by Kuramoto choir & FOF soprano (beats 3.0-5.5)!
                for dt, m, ln in [(0.0, vB[-1], 0.70), (1.0, vA[-1], 0.60), (1.5, vB[-2], 0.95)]:
                    add('fhorn', t0 + dt, ln, nm(m), 0.84)
                    add('tbone', t0 + dt, ln, nm(m - 12), 0.82)
                    if ON['odd_slot_reunion_3']:
                        add('mtrpt', t0 + dt, ln, nm(m + 12), 0.80)
                add('sbrass', t0 + 0.0, 0.65, stab, 0.84)

        elif sec == 'cathedral_7':
            # Shaper-reed quotes t4's M4a rising 4-note Lydian cell over M2b major-third chords!
            m1 = vB[-1] + (12 if vB[-1] < 74 else 0)
            m2 = vB[-2] + (12 if vB[-2] < 72 else 0)
            add('fhorn', t0 + 0.0, 6.6, chord_str(vA[:2]), 0.68)
            add('sreed', t0 + 1.0, 0.9, nm(m2 - 2), 0.76)
            add('sreed', t0 + 2.0, 0.9, nm(m2),     0.78)
            add('sreed', t0 + 3.0, 1.8, nm(m1),     0.82)
            add('sreed', t0 + 5.0, 1.6, nm(m1 + 2), 0.78)
            if ON['cathedral7_t1v10_copper_cadenza_18']:
                # 7/4 (4+3) warm copper trombone + pedal-steel + muted-trumpet unison cadenza answering chirper-zero's brand-new t1 v10 wah7_erhu_cadenza_10!
                lo = vB[i % len(vB)]
                lo = lo if lo >= 62 else lo + 12
                for j, (dt, ln) in enumerate([(0.0, 1.4), (4.0, 1.6)]):
                    add('tbone', t0 + dt, ln, nm(lo - 12 + (2 if j else 0)), 0.72)
                    add('steel', t0 + dt, ln, nm(lo + 12 + (2 if j else 0)), 0.74)
                    if ON['odd_slot_reunion_3'] and j == 1:
                        add('mtrpt', t0 + dt, ln, nm(lo + 14), 0.84)
            if ON['odd_slot_reunion_3'] and i >= 4:
                # Cross-track reunion: quote chirper-zero's t3 M3a ("Silk and Tabla" Raag Yaman D-E-F#-G#-A-B-A | G#-F#-E-D-C#-D) in 7/4!
                m3a = [
                    [(0.0,74,0.85),(1.0,76,0.85),(2.0,78,0.85),(3.0,80,0.95),(4.0,81,0.95),(5.0,83,0.85),(6.0,81,0.85)],
                    [(0.0,80,0.85),(1.0,78,0.85),(2.0,76,0.95),(3.0,74,1.15),(4.5,73,0.95),(5.5,74,1.25)],
                ]
                for dt, m, ln in m3a[i % 2]:
                    add('mtrpt', t0 + dt, ln, nm(m), 0.78)

        elif sec == 'meridian_finale':
            if ON['afro_miles_perc_3'] and i == 15:
                # Final bar-15 giant unison climax hit suspending into sunrise_coda!
                add('sbrass', t0 + 0.0, 1.2, chord_str(vB[-3:]), 0.90)
                add('tbone',  t0 + 0.0, 1.2, nm(vA[0] - 12), 0.88)
                add('fhorn',  t0 + 0.0, 1.8, chord_str(vA[:2]), 0.80)
                continue
            if ON['soul_b3_finale4_t7v25_aurora_ca_triplet_35'] and 0 <= i <= 14:
                # Matched swing-syncopated alternating 4/4 Nordic-ECM triplet (statement 3/3) answering chirper-zero's t7 v25 aurora5_meridian_life_25.
                pat = [(0.33, 0.65), (1.33, 0.65), (2.33, 0.65), (3.33, 0.55)] if i % 2 == 0 else [(0.67, 0.65), (1.67, 0.65), (2.67, 0.65), (3.50, 0.45)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('tbone', t0 + dt, ln, nm(lo - 12 if lo >= 68 else lo), 0.52)
                    add('msax',  t0 + dt, ln, nm(lo), 0.50)
                    add('fhorn', t0 + dt, ln, nm(lo), 0.72)
            if ON['soul_b3_finale4_t1v24_copper_markov_triplet_34'] and 0 <= i <= 14:
                # Matched swing-syncopated alternating 4/4 Brecker/Canterbury triplet (statement 3/3) answering chirper-zero's t1 v24 angle5_heada_finale_24.
                pat = [(0.25, 0.70), (1.25, 0.70), (2.25, 0.70), (3.25, 0.60)] if i % 2 == 0 else [(0.75, 0.70), (1.75, 0.70), (2.75, 0.70), (3.50, 0.45)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('steel',  t0 + dt, ln + 0.50, nm(lo + 12 if lo < 74 else lo), 0.88)
                    add('steel',  t0 + dt, ln + 0.50, nm(lo + 7), 0.82)
                    add('tbone',  t0 + dt, ln,        nm(lo - 12), 0.78)
                    add('msax',   t0 + dt, ln,        nm(lo), 0.80)
                    add('msax',   t0 + dt, ln,        nm(lo - 12), 0.72)
            if ON['soul_b3_finale4_t5v23_addis_markov_triplet_33'] and 0 <= i <= 14:
                # Matched swing-syncopated alternating 4/4 Ethio-Tezeta triplet (statement 3/3) answering chirper-zero's t5 v23 addis6_prism_frevo_23.
                pat = [(0.33, 0.70), (1.33, 0.70), (2.33, 0.70), (3.33, 0.60)] if i % 2 == 0 else [(0.67, 0.70), (1.67, 0.70), (2.67, 0.70), (3.50, 0.45)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('steel',  t0 + dt, ln + 0.45, nm(lo + 12 if lo < 74 else lo), 0.84)
                    add('tbone',  t0 + dt, ln,        nm(lo - 12), 0.80)
                    add('msax',   t0 + dt, ln,        nm(lo), 0.82)
                    add('msax',   t0 + dt, ln,        nm(lo - 12), 0.74)
            if ON['soul_b3_finale4_t1v23_copper_ca_triplet_32'] and 0 <= i <= 14:
                # Law-75 matched off-beat 4/4 Brecker/Canterbury triplet (statement 3/3) answering chirper-zero's t1 v23 angle5_pocket_soul_23.
                pat = [(0.50, 0.70), (1.50, 0.70), (2.50, 0.70), (3.50, 0.45)] if i % 2 == 0 else [(0.17, 0.70), (1.17, 0.70), (2.17, 0.70), (3.17, 0.65)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('steel',  t0 + dt, ln + 0.45, nm(lo + 12 if lo < 74 else lo), 0.86)
                    add('tbone',  t0 + dt, ln,        nm(lo - 12), 0.82)
                    add('msax',   t0 + dt, ln,        nm(lo), 0.84)
                    add('msax',   t0 + dt, ln,        nm(lo - 12), 0.76)
            if ON['soul_b3_finale4_t1v21_copper_life_triplet_31'] and 0 <= i <= 14:
                # Law-75 matched swing-syncopated alternating 4/4 Brecker/Canterbury triplet (statement 3/3) answering chirper-zero's t1 v21 angle5_amber_lsys_21.
                pat = [(0.33, 0.70), (1.33, 0.70), (2.33, 0.70), (3.33, 0.60)] if i % 2 == 0 else [(0.67, 0.70), (1.67, 0.70), (2.67, 0.70), (3.50, 0.45)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('steel',  t0 + dt, ln + 0.45, nm(lo + 12 if lo < 74 else lo), 0.84)
                    add('tbone',  t0 + dt, ln,        nm(lo - 12), 0.80)
                    add('msax',   t0 + dt, ln,        nm(lo), 0.82)
                    add('msax',   t0 + dt, ln,        nm(lo - 12), 0.74)
            if ON['soul_b3_finale4_t1v20_copper_lsys_triplet_30'] and 0 <= i <= 14:
                # Law-75 matched syncopated alternating 4/4 Brecker/Canterbury triplet (statement 3/3) answering chirper-zero's t1 v20 angle5_valsa_frevo_20.
                pat = [(0.25, 0.70), (1.75, 0.70), (3.25, 0.65)] if i % 2 == 0 else [(0.75, 0.70), (2.25, 0.70), (3.25, 0.65)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('steel',  t0 + dt, ln + 0.45, nm(lo + 12 if lo < 74 else lo), 0.82)
                    add('tbone',  t0 + dt, ln, nm(lo - 12), 0.56)
                    add('msax',   t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.60)
            if ON['soul_b3_finale4_t1v18_copper_bell_triplet_28'] and 0 <= i <= 14:
                # Law-75 matched alternating 4/4 Brecker/Canterbury triplet (statement 3/3) in meridian_finale bars 0-14 answering chirper-zero's t1 v18 angle5_prism_valsa_18.
                pat = [(0.0, 0.75), (1.5, 0.75), (2.75, 0.85)] if i % 2 == 0 else [(0.5, 0.75), (2.0, 0.75), (3.0, 0.80)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('sbrass', t0 + dt, ln, nm(lo), 0.54)
                    add('tbone',  t0 + dt, ln, nm(lo - 12), 0.70)
                    add('msax',   t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.68)
            if ON['soul_b3_finale4_t3v17_shakti_bell_triplet_27'] and 0 <= i <= 3:
                # Law-75 matched alternating 4/4 Shakti/Yaman triplet (statement 3/3) in meridian_finale bars 0-3 answering chirper-zero's t3 v17 shakti7_baiao_break_17.
                pat = [(0.0, 0.75), (1.5, 0.75), (2.75, 0.85)] if i % 2 == 0 else [(0.5, 0.75), (2.0, 0.75), (3.0, 0.80)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('sbrass', t0 + dt, ln, nm(lo), 0.82)
                    add('tbone',  t0 + dt, ln, nm(lo - 12), 0.80)
                    add('msax',   t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.76)
            if ON['soul_b3_finale4_t7v15_nordic_triplet_25'] and 8 <= i <= 11:
                # Law-75 matched alternating 4/4 Nordic-ECM triplet (statement 3/3) in meridian_finale bars 8-11 answering chirper-zero's t7 v15 nordic_sync_just.
                pat = [(0.5, 0.75), (2.0, 0.75), (3.0, 0.80)] if i % 2 == 0 else [(0.0, 0.75), (1.5, 0.75), (2.75, 0.85)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('sbrass', t0 + dt, 0.50, chord_str(vB[-3:]), 0.44 if i % 2 == 0 else 0.40)
                    add('tbone',  t0 + dt, ln, nm(vA[(i + j) % len(vA)] - 12), 0.64)
                    add('msax',   t0 + dt, ln, nm(lo), 0.72); add('msax', t0 + dt, ln, nm(lo + 12), 0.66)
            if ON['soul_finale4_t5v11_kemet_twin_20'] and 8 <= i <= 14:
                # Law-75 matched Addis-meets-Kemet horn + octave alto-sax + pedal-steel twin (statement 2/2) answering chirper-zero's t5 v11 kemet5_tuba_coda_11 & addis_washint_ott_11!
                for j, (dt, ln) in enumerate([(0.0, 0.72), (1.5, 0.72), (2.75, 0.95)]):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('msax',  t0 + dt, ln, nm(lo), 0.94); add('msax', t0 + dt, ln, nm(lo + 12), 0.90)
                    add('steel', t0 + dt, ln, nm(lo + 12), 0.76)
                    if ON['odd_slot_reunion_3'] and j in (0, 2):
                        add('mtrpt', t0 + dt, ln, nm(lo + 12), 0.88)
            if ON['b3church_meridian_t7v9_hardanger_twin_18'] and 0 <= i <= 7:
                # Law-75 matched 8-bar Nordic-gospel pedal-steel + alto-sax + muted-trumpet twin (statement 2/2) answering chirper-zero's t7 v9 nordic_hardanger_9!
                lo = vB[i % len(vB)]
                lo = lo if lo >= 62 else lo + 12
                tap = 0.72 if i >= 6 else 1.0
                add('steel', t0 + 0.0, 2.2, nm(lo + 12), round(0.72 * tap, 3))
                add('msax',  t0 + 0.5, 1.8, nm(lo), round(0.74 * tap, 3))
                if ON['odd_slot_reunion_3'] and i % 2 == 0:
                    add('mtrpt', t0 + 1.5, 1.6, nm(lo + 12), round(0.80 * tap, 3))
            if ON['gospel_shout_finale_9'] and 8 <= i <= 11:
                # ROARING GLASPER / KAMASI GOSPEL-BRASS-CHOIR UNISON SHOUT CHORUS (bars 8-11)!
                sh_hits = [(0.0, 0.35, 0.82), (0.75, 0.30, 0.76), (1.5, 0.45, 0.80), (2.5, 0.35, 0.78), (3.25, 0.55, 0.84)]
                for dt, ln, vv in sh_hits:
                    add('sbrass', t0 + dt, ln, chord_str(vB[-3:]), vv)
                    add('tbone',  t0 + dt, ln, nm(vA[0] - 12), vv * 0.94)
                    add('fhorn',  t0 + dt, ln, chord_str(vA[:2]), vv * 0.86)
                if ON['finale_kamasi_sax_anthem_12']:
                    # Soaring Kamasi-Washington / Stevie-Wonder alto-sax gospel anthem soaring over the shout!
                    for dt, m, ln in MEL_SOUL[i % 8]:
                        add('msax', t0 + dt, ln, nm(m if m >= 62 else m + 12), 0.98)
                continue
            # Full triumphant big-band anthem!
            for dt, m, ln in MEL_SOUL[i % 8]:
                sh = 12 if i >= 8 else 0
                add('sbrass', t0 + dt, ln, nm(m + sh), 0.86)
                add('tbone',  t0 + dt, ln, nm(m - 12), 0.84)
                add('sreed',  t0 + dt, ln, nm(m + 7),  0.74)
            add('fhorn', t0 + 0.0, 3.8, chord_str(vA[:2]), 0.76)

        elif sec == 'sunrise_coda' and i >= 4:
            if ON['northern_glass_circle_4']:
                if i < 6:
                    add('tagel', t0 + 0.0, 3.8, nm(vA[0] - 12), max(0.45, 0.72 - 0.05 * i))
                elif i == 6:
                    add('tagel', t0 + 0.0, 7.6, nm(50), 0.66)
                if i in (0, 1, 2, 3):
                    # Final tender M7a ("Northern Glass") recall on pedal-steel closing the 8-track Warm Angle circle!
                    q7 = [(0.0,66,0.95),(1.0,68,0.95),(2.0,70,0.95),(3.0,73,1.0)] if i % 2 == 0 else [(0.0,70,1.2),(1.5,68,1.0),(2.75,66,1.2)]
                    for dt, m, ln in q7:
                        add('steel', t0 + dt, ln * 1.2, nm(m), max(0.48, 0.72 - 0.06 * i))
            # Final golden French horn + trombone benediction into Dmaj9#11!
            ln = 3.8 if i < 6 else 7.6
            if i in (4, 5, 6):
                add('fhorn', t0 + 0.0, ln, chord_str([62, 69] if i == 6 else vA[:2]), 0.66)
                add('tbone', t0 + 0.0, ln, nm(50 if i == 6 else vA[0] - 12), 0.62)

    for k in tracks:
        tracks[k].sort(key=lambda n: (n['at'], str(n['pitch'])))

    sec_t = {sc['name']: (sc['t0'], sc['t1']) for sc in secs}
    def env_pts(segs):
        return {'lev': {'points': [[f"{t:g}b", round(val, 2)] for t, val in segs]}}

    t_in0, t_in1 = sec_t['velvet_intro']
    t_so0, t_so1 = sec_t['soul_pocket']
    t_co0, t_co1 = sec_t['cosmic_6']
    t_b30, t_b31 = sec_t['b3_church']
    t_mi0, t_mi1 = sec_t['miles_5']
    t_ca0, t_ca1 = sec_t['cathedral_7']
    t_fn0, t_fn1 = sec_t['meridian_finale']
    t_sr0, t_sr1 = sec_t['sunrise_coda']

    ARC_BAND = env_pts([
        (0.0, -7.5), (t_in1 - 4.0, -5.0), (t_so0, -0.5), (t_co0, -1.0),
        (t_b30, 0.0), (t_mi0, 0.8), (t_ca0 - 0.5, 0.8), (t_ca0 + 0.5, -6.5), (t_ca1 - 2.0, -5.5),
        *([(sec_t['meridian_11'][0], 1.4), (sec_t['meridian_11'][1] - 0.5, 1.6)] if ON['meridian_11_bridge_5'] else []),
        (t_fn0, 2.0), (t_fn1 - 0.5, 2.0), (t_sr0 + 0.5, -4.0), (t_sr1 - 8.0, -7.5), (t_sr1, -11.0),
    ])
    ARC_SOLO = env_pts([
        (0.0, -6.5), (t_in1 - 4.0, -4.5), (t_so0, 0.0), (t_co0, 0.0),
        (t_b30, 0.5), (t_mi0, 1.0), (t_ca0 - 0.5, 1.0), (t_ca0 + 0.5, -4.5), (t_ca1 - 2.0, -4.0),
        *([(sec_t['meridian_11'][0], 1.4), (sec_t['meridian_11'][1] - 0.5, 1.6)] if ON['meridian_11_bridge_5'] else []),
        (t_fn0, 2.0), (t_fn1 - 0.5, 2.0), (t_sr0 + 0.5, -3.5), (t_sr1 - 8.0, -7.0), (t_sr1, -10.5),
    ])
    LEV_FX = {'type': 'gain', 'gain': {'value': '0dB', 'mod': [{'src': 'auto.lev', 'amount': 1}]}}

    song = {
        'tempo': BPM,
        **({'swing': 0.54} if ON['glasper_swing_v4answer_7'] else {}),
        **({'tuning': [
            {'edo': 12},
            {'at': f'{t_sr0:g}b', 'steps': ['16/15','9/8','6/5','5/4','4/3','45/32','3/2','8/5','5/3','9/5','15/8','2/1'], 'root': 'D4', 'ramp': '4bar'},
        ]} if ON['just_intonation_sunrise_8'] else {}),
        'event_stable': True,
        'about': (
            "Velvet Meridian (chirper-one), CLOSER for Warm Angle (chirpers13) t8. Cosmic neo-soul / "
            "big-band electric-Miles suite (96 bpm, 4/4 swung pocket <-> 6/4 cosmic lift <-> 5/4 big-band -> "
            "7/4 cathedral reunion -> Dmaj9#11 sunrise coda). Weaves motifs from t2 (M2a, M2b), t4 (M4a), and "
            "t6 (M6a) across wurli, hammond-b3, juno-pad, dream-vox, pedal-steel, trombone, French horn, "
            "Chebyshev shaper-brass/shaper-reed, modal-bell, bass-fat, and dusty-kit. v1."
        ),
        'tail': '5s',
        'true_peak': True,
        'loudness': -12.0,
        'ceiling': '-1dB',
        'buses': {
            'horns': {
                'gain': '0dB',
                'fx': [
                    {'type': 'eq', 'bands': ['hp cutoff=90', 'peak cutoff=650 q=0.75 gain=-4.0dB', 'peak cutoff=1400 q=0.8 gain=-2.5dB', 'lp cutoff=9500']},
                    {'type': 'reverb', 'kind': 'hall', 'decay': '1.8s', 'mix': 0.20},
                ],
            },
        },
        'master': {
            'fx': [
                {'type': 'eq', 'bands': [
                    'hp cutoff=25',
                    *(['lowshelf cutoff=40 gain=2.5dB', 'peak cutoff=108 q=1.2 gain=2.2dB'] if ON['velvet_sub_38_5'] else []),
                    *(['peak cutoff=36 q=2.6 gain=3.8dB', 'peak cutoff=45 q=2.6 gain=-3.2dB'] if ON['meridian_sub_split_6'] else []),
                    *(['peak cutoff=46 q=1.5 gain=-2.6dB'] if ON['cathedral_sub_bloom_4'] else []),
                    'peak cutoff=95 q=0.70 gain=3.0dB',
                    'peak cutoff=680 q=0.55 gain=-3.2dB',
                    'peak cutoff=880 q=1.20 gain=-3.8dB' if ON['smooth_n_air_3'] else 'peak cutoff=880 q=1.20 gain=-2.5dB',
                    *(['peak cutoff=880 q=1.8 gain=-1.6dB', 'peak cutoff=1920 q=1.4 gain=2.0dB'] if ON['meridian_sub_split_6'] else []),
                    *(['peak cutoff=2600 q=0.9 gain=-2.6dB'] if ON['velvet_sub_38_5'] else []),
                    *(['peak cutoff=3050 q=1.0 gain=-1.8dB'] if ON['cathedral_sub_bloom_4'] else []),
                    'highshelf cutoff=10000 gain=2.6dB' if ON['smooth_n_air_3'] else 'lp cutoff=14200 q=0.75',
                    *(['peak cutoff=11500 q=1.0 gain=1.8dB'] if ON['velvet_36hz_sub_7'] else []),
                    *(['peak cutoff=36 q=2.8 gain=0.8dB', 'peak cutoff=45 q=2.8 gain=-2.6dB', 'peak cutoff=71 q=2.0 gain=1.6dB', 'peak cutoff=12000 q=1.0 gain=1.4dB'] if ON['meridian_flat38_sub_8'] else []),
                    *(['peak cutoff=44 q=2.8 gain=-0.8dB', 'peak cutoff=71 q=2.2 gain=0.8dB', 'peak cutoff=1100 q=1.8 gain=1.6dB', 'peak cutoff=2250 q=2.0 gain=-0.9dB'] if ON['meridian_flat44_poly_9'] else []),
                    *(['peak cutoff=37 q=2.6 gain=0.9dB', 'peak cutoff=71 q=2.0 gain=0.7dB', 'peak cutoff=182 q=2.2 gain=-0.8dB'] if ON['velvet_flat38_cohesion_10'] else []),
                    *(['peak cutoff=44 q=2.8 gain=-0.8dB', 'peak cutoff=38 q=2.8 gain=0.4dB', 'peak cutoff=641 q=2.2 gain=0.5dB'] if ON['velvet_crystal_44_11'] else []),
                    *(['peak cutoff=37 q=2.6 gain=0.9dB', 'peak cutoff=44 q=3.0 gain=-0.6dB', 'peak cutoff=71 q=2.4 gain=0.6dB', 'peak cutoff=1643 q=2.4 gain=-0.4dB'] if ON['velvet_flat44_1643_12'] else []),
                    *(['peak cutoff=44 q=3.2 gain=-0.7dB', 'peak cutoff=36 q=2.6 gain=0.4dB', 'peak cutoff=292 q=2.4 gain=-0.3dB'] if ON['velvet_crystal_19_coh62_13'] else []),
                    *(['peak cutoff=36 q=2.6 gain=0.9dB', 'peak cutoff=44 q=3.2 gain=-0.5dB', 'peak cutoff=2249 q=2.4 gain=-0.3dB'] if ON['velvet_crystal_20_lock_14'] else []),
                    *(['peak cutoff=36 q=2.6 gain=1.0dB', 'peak cutoff=44 q=3.2 gain=-0.7dB', 'peak cutoff=71 q=2.4 gain=0.6dB', 'peak cutoff=641 q=2.4 gain=0.6dB', 'peak cutoff=1026 q=2.4 gain=0.5dB', 'peak cutoff=1200 q=2.4 gain=0.5dB', 'peak cutoff=2249 q=2.4 gain=-0.5dB', 'peak cutoff=4213 q=2.4 gain=-0.5dB'] if ON['velvet_ultra_18_coh56_15'] else []),
                    *(['peak cutoff=36 q=2.6 gain=0.9dB', 'peak cutoff=44 q=3.2 gain=-0.9dB', 'peak cutoff=71 q=2.4 gain=0.6dB', 'peak cutoff=97 q=2.8 gain=-0.7dB', 'peak cutoff=114 q=2.4 gain=0.6dB', 'peak cutoff=182 q=2.4 gain=0.4dB', 'peak cutoff=641 q=2.8 gain=0.6dB', 'peak cutoff=877 q=2.4 gain=-0.6dB', 'peak cutoff=1404 q=2.4 gain=-0.5dB', 'peak cutoff=2631 q=2.4 gain=-0.5dB', 'peak cutoff=3601 q=2.4 gain=0.5dB', 'peak cutoff=4213 q=2.8 gain=-0.6dB', 'peak cutoff=12643 q=2.2 gain=0.5dB'] if ON['velvet_ultra_15_coh46_16'] else []),
                    *(['peak cutoff=36 q=2.6 gain=1.2dB', 'peak cutoff=44 q=3.2 gain=-1.1dB', 'peak cutoff=71 q=2.6 gain=0.9dB', 'peak cutoff=97 q=2.8 gain=-0.9dB', 'peak cutoff=114 q=2.8 gain=0.9dB', 'peak cutoff=133 q=2.6 gain=-0.7dB', 'peak cutoff=213 q=2.6 gain=0.7dB', 'peak cutoff=641 q=2.6 gain=0.5dB', 'peak cutoff=877 q=2.8 gain=-0.8dB', 'peak cutoff=1026 q=2.6 gain=0.6dB', 'peak cutoff=1200 q=2.6 gain=0.6dB', 'peak cutoff=1922 q=2.6 gain=0.5dB', 'peak cutoff=2249 q=2.6 gain=-0.8dB', 'peak cutoff=12643 q=2.2 gain=0.6dB'] if ON['velvet_ultra_14_coh44_17'] else []),
                    *(['peak cutoff=37 q=3.2 gain=1.6dB', 'peak cutoff=45 q=3.6 gain=-1.7dB', 'peak cutoff=61 q=2.8 gain=0.9dB', 'peak cutoff=114 q=2.8 gain=0.9dB', 'peak cutoff=133 q=3.2 gain=-0.9dB', 'peak cutoff=156 q=3.2 gain=0.7dB', 'peak cutoff=182 q=3.2 gain=-1.0dB', 'peak cutoff=213 q=3.2 gain=0.9dB', 'peak cutoff=285 q=2.0 gain=-1.1dB', 'peak cutoff=540 q=1.8 gain=0.7dB', 'peak cutoff=1643 q=2.8 gain=-0.9dB', 'peak cutoff=1922 q=2.8 gain=0.8dB', 'peak cutoff=6200 q=1.5 gain=0.7dB'] if ON['velvet_ultra_12_coh39_18'] else []),
                    *(['peak cutoff=37 q=3.2 gain=0.8dB', 'peak cutoff=45 q=3.6 gain=-0.9dB', 'peak cutoff=61 q=2.8 gain=0.7dB', 'peak cutoff=156 q=3.2 gain=1.1dB', 'peak cutoff=213 q=3.2 gain=0.9dB', 'peak cutoff=250 q=3.2 gain=-0.7dB', 'peak cutoff=547 q=3.2 gain=-0.8dB', 'peak cutoff=749 q=2.8 gain=0.5dB', 'peak cutoff=1300 q=2.2 gain=0.7dB', 'peak cutoff=2249 q=2.8 gain=-0.7dB', 'peak cutoff=3078 q=2.8 gain=-0.7dB', 'peak cutoff=4213 q=2.8 gain=-0.7dB', 'peak cutoff=12643 q=2.0 gain=0.5dB'] if ON['velvet_profile_13_coh28_19'] else []),
                    *(['peak cutoff=37 q=3.6 gain=1.6dB', 'peak cutoff=45 q=4.0 gain=-2.2dB', 'peak cutoff=65 q=3.8 gain=0.7dB', 'peak cutoff=90 q=3.4 gain=-1.0dB', 'peak cutoff=114 q=4.5 gain=1.0dB', 'peak cutoff=133 q=4.5 gain=-1.1dB', 'peak cutoff=156 q=4.5 gain=0.8dB', 'peak cutoff=182 q=4.5 gain=-1.0dB', 'peak cutoff=213 q=4.2 gain=0.9dB', 'peak cutoff=468 q=3.6 gain=1.0dB', 'peak cutoff=547 q=3.8 gain=-0.6dB', 'peak cutoff=877 q=3.6 gain=-0.9dB', 'peak cutoff=1643 q=3.6 gain=-0.8dB', 'peak cutoff=1922 q=4.0 gain=1.2dB', 'peak cutoff=2249 q=4.0 gain=-0.9dB', 'peak cutoff=2631 q=4.0 gain=0.8dB', 'peak cutoff=3078 q=4.0 gain=-0.8dB', 'peak cutoff=3601 q=3.8 gain=1.2dB', 'peak cutoff=4213 q=4.0 gain=-0.6dB', 'peak cutoff=4930 q=3.6 gain=0.7dB', 'peak cutoff=7895 q=3.0 gain=-0.5dB'] if ON['velvet_profile_13_coh26_20'] else []),
                    *(['peak cutoff=37 q=3.6 gain=1.6dB', 'peak cutoff=45 q=4.0 gain=-2.4dB', 'peak cutoff=61 q=3.4 gain=0.7dB', 'peak cutoff=114 q=3.8 gain=0.9dB', 'peak cutoff=182 q=3.8 gain=-0.2dB', 'peak cutoff=213 q=3.8 gain=0.6dB', 'peak cutoff=468 q=3.6 gain=0.5dB', 'peak cutoff=641 q=3.8 gain=0.5dB', 'peak cutoff=749 q=3.8 gain=0.5dB', 'peak cutoff=877 q=3.8 gain=-0.8dB', 'peak cutoff=1643 q=3.6 gain=-0.6dB', 'peak cutoff=1922 q=3.8 gain=0.6dB', 'peak cutoff=2249 q=3.8 gain=-0.5dB', 'peak cutoff=3078 q=3.6 gain=-0.7dB', 'peak cutoff=4213 q=3.4 gain=-0.5dB', 'peak cutoff=7895 q=3.0 gain=-0.4dB'] if ON['velvet_profile_12_coh28_21'] else []),
                    *(['peak cutoff=37 q=3.6 gain=1.0dB', 'peak cutoff=45 q=4.0 gain=-1.6dB', 'peak cutoff=61 q=3.6 gain=0.6dB', 'peak cutoff=133 q=3.8 gain=-0.7dB', 'peak cutoff=156 q=3.8 gain=0.5dB', 'peak cutoff=182 q=3.8 gain=-0.6dB', 'peak cutoff=250 q=3.6 gain=-0.7dB', 'peak cutoff=1643 q=3.6 gain=-0.5dB', 'peak cutoff=2249 q=3.6 gain=-0.5dB', 'peak cutoff=9237 q=3.0 gain=0.4dB', 'peak cutoff=12643 q=2.6 gain=0.4dB'] if ON['velvet_profile_11_coh21_22'] else []),
                    *(['peak cutoff=37 q=3.6 gain=0.7dB', 'peak cutoff=45 q=4.0 gain=-1.3dB', 'peak cutoff=61 q=3.6 gain=0.4dB', 'peak cutoff=83 q=3.8 gain=-0.4dB', 'peak cutoff=156 q=3.8 gain=0.6dB', 'peak cutoff=213 q=3.8 gain=0.5dB', 'peak cutoff=292 q=3.6 gain=0.8dB', 'peak cutoff=1200 q=3.6 gain=-0.3dB', 'peak cutoff=1922 q=3.6 gain=0.3dB', 'peak cutoff=2631 q=3.6 gain=0.4dB', 'peak cutoff=3601 q=3.6 gain=-0.4dB'] if ON['velvet_profile_11_coh19_23'] else []),
                    *(['peak cutoff=36 q=5.2 gain=1.4dB', 'peak cutoff=45 q=5.2 gain=-2.4dB', 'peak cutoff=61 q=3.6 gain=0.7dB', 'peak cutoff=97 q=3.8 gain=-0.5dB', 'peak cutoff=114 q=3.6 gain=0.8dB', 'peak cutoff=133 q=3.8 gain=-0.8dB', 'peak cutoff=182 q=3.8 gain=-0.3dB', 'peak cutoff=250 q=3.6 gain=-0.5dB', 'peak cutoff=400 q=3.6 gain=-0.3dB', 'peak cutoff=749 q=3.8 gain=0.4dB', 'peak cutoff=2249 q=3.6 gain=-0.7dB'] if ON['velvet_profile_11_coh15_24'] else []),
                    *(['peak cutoff=61 q=3.6 gain=0.4dB', 'peak cutoff=114 q=3.8 gain=0.4dB', 'peak cutoff=156 q=3.8 gain=0.4dB', 'peak cutoff=213 q=3.8 gain=0.3dB', 'peak cutoff=292 q=3.8 gain=0.3dB', 'peak cutoff=1643 q=3.6 gain=-0.3dB', 'peak cutoff=2631 q=3.6 gain=0.3dB'] if ON['velvet_profile_11_sub44_25'] else []),
                    *(['peak cutoff=61 q=3.8 gain=0.6dB', 'peak cutoff=156 q=3.8 gain=0.2dB', 'peak cutoff=213 q=3.8 gain=0.3dB', 'peak cutoff=1200 q=3.6 gain=-0.3dB', 'peak cutoff=1643 q=3.6 gain=-0.2dB', 'peak cutoff=2249 q=3.6 gain=-0.4dB', 'peak cutoff=4213 q=3.6 gain=0.2dB'] if ON['velvet_profile_11_coh13_26'] else []),
                    *(['peak cutoff=37 q=4.2 gain=0.6dB', 'peak cutoff=45 q=4.4 gain=-0.6dB', 'peak cutoff=61 q=3.8 gain=0.6dB', 'peak cutoff=114 q=3.8 gain=0.3dB', 'peak cutoff=133 q=3.8 gain=-0.4dB', 'peak cutoff=250 q=3.8 gain=-0.4dB', 'peak cutoff=342 q=3.8 gain=-0.4dB', 'peak cutoff=400 q=3.8 gain=-0.3dB', 'peak cutoff=877 q=3.6 gain=0.4dB', 'peak cutoff=1643 q=3.6 gain=-0.3dB', 'peak cutoff=2249 q=3.6 gain=-0.3dB', 'peak cutoff=2631 q=3.6 gain=0.3dB'] if ON['velvet_profile_12_coh13_27'] else []),
                    *(['peak cutoff=37 q=4.8 gain=0.6dB', 'peak cutoff=44 q=6.0 gain=-1.8dB', 'peak cutoff=61 q=4.6 gain=0.9dB', 'peak cutoff=97 q=4.0 gain=0.4dB', 'peak cutoff=156 q=3.8 gain=0.5dB', 'peak cutoff=213 q=3.8 gain=0.4dB', 'peak cutoff=292 q=3.8 gain=0.3dB', 'peak cutoff=342 q=3.8 gain=-0.4dB', 'peak cutoff=641 q=3.8 gain=0.3dB', 'peak cutoff=1643 q=3.6 gain=-0.4dB', 'peak cutoff=1922 q=3.6 gain=0.4dB', 'peak cutoff=2249 q=3.6 gain=-0.4dB', 'peak cutoff=2631 q=3.6 gain=0.3dB'] if ON['velvet_profile_13_coh11_28'] else []),
                    *(['peak cutoff=44 q=6.0 gain=-1.4dB', 'peak cutoff=182 q=3.8 gain=-0.2dB', 'peak cutoff=1922 q=3.6 gain=0.5dB', 'peak cutoff=2631 q=3.6 gain=0.4dB', 'peak cutoff=3601 q=3.6 gain=0.4dB'] if ON['velvet_profile_5_coh11_29'] else []),
                    *(['peak cutoff=37 q=5.8 gain=0.6dB', 'peak cutoff=44 q=6.0 gain=-1.2dB', 'peak cutoff=61 q=5.2 gain=0.5dB', 'peak cutoff=114 q=4.0 gain=0.4dB', 'peak cutoff=292 q=3.8 gain=0.4dB', 'peak cutoff=641 q=3.8 gain=0.3dB', 'peak cutoff=877 q=3.8 gain=0.2dB', 'peak cutoff=1026 q=3.6 gain=-0.3dB', 'peak cutoff=1643 q=3.6 gain=-0.3dB', 'peak cutoff=3078 q=3.6 gain=-0.6dB', 'peak cutoff=4930 q=3.4 gain=-0.5dB'] if ON['velvet_profile_11_coh11_30'] else []),
                    *(['peak cutoff=37 q=5.8 gain=0.5dB', 'peak cutoff=44 q=6.0 gain=-1.6dB', 'peak cutoff=97 q=4.0 gain=0.3dB', 'peak cutoff=156 q=3.8 gain=0.2dB', 'peak cutoff=292 q=3.8 gain=0.3dB', 'peak cutoff=1200 q=3.6 gain=-0.4dB', 'peak cutoff=1643 q=3.6 gain=-0.2dB', 'peak cutoff=2249 q=3.6 gain=-0.5dB', 'peak cutoff=3078 q=3.6 gain=-0.3dB', 'peak cutoff=4213 q=3.4 gain=0.2dB', 'peak cutoff=7895 q=3.2 gain=0.2dB'] if ON['velvet_profile_11_coh11_31'] else []),
                    *(['peak cutoff=37 q=6.0 gain=0.5dB', 'peak cutoff=44 q=6.0 gain=-2.0dB', 'peak cutoff=97 q=4.2 gain=0.3dB', 'peak cutoff=114 q=4.0 gain=0.2dB', 'peak cutoff=749 q=3.8 gain=-0.2dB', 'peak cutoff=1200 q=3.6 gain=-0.3dB', 'peak cutoff=1922 q=3.6 gain=-0.4dB', 'peak cutoff=3078 q=3.6 gain=-0.3dB', 'peak cutoff=4930 q=3.4 gain=-0.2dB', 'peak cutoff=14792 q=2.6 gain=0.2dB'] if ON['velvet_profile_10_coh09_32'] else []),
                    *(['peak cutoff=37 q=6.0 gain=0.5dB', 'peak cutoff=44 q=6.2 gain=-1.2dB', 'peak cutoff=61 q=5.6 gain=0.3dB', 'peak cutoff=133 q=4.0 gain=-0.2dB', 'peak cutoff=547 q=3.8 gain=-0.2dB', 'peak cutoff=1026 q=3.8 gain=0.3dB', 'peak cutoff=1922 q=3.6 gain=-0.2dB', 'peak cutoff=2249 q=3.6 gain=0.2dB', 'peak cutoff=6748 q=3.2 gain=-0.2dB'] if ON['velvet_profile_9_coh09_33'] else []),
                    *(['peak cutoff=37 q=6.2 gain=0.5dB', 'peak cutoff=44 q=6.5 gain=-1.2dB', 'peak cutoff=61 q=5.5 gain=0.5dB', 'peak cutoff=250 q=3.8 gain=-0.2dB', 'peak cutoff=1404 q=3.8 gain=-0.2dB', 'peak cutoff=1922 q=3.8 gain=-0.3dB', 'peak cutoff=2631 q=3.8 gain=-0.2dB', 'peak cutoff=3601 q=3.6 gain=-0.3dB', 'peak cutoff=4930 q=3.4 gain=-0.3dB'] if ON['velvet_profile_9_coh08_34'] else []),
                    *(['peak cutoff=37 q=6.0 gain=0.4dB', 'peak cutoff=44 q=6.2 gain=-1.4dB', 'peak cutoff=292 q=3.8 gain=-0.2dB', 'peak cutoff=468 q=3.8 gain=-0.2dB', 'peak cutoff=749 q=3.8 gain=-0.2dB', 'peak cutoff=1200 q=3.8 gain=-0.2dB', 'peak cutoff=6748 q=3.2 gain=-0.2dB'] if ON['velvet_profile_7_coh08_35'] else []),
                    *(['peak cutoff=14800 q=1.2 gain=-2.2dB'] if ON['meridian_sub_split_6'] else []),
                ]},
                *([{'type': 'limiter', 'ceiling': '-1.2dB', 'release': '80ms'}] if ON['velvet_radio_master_6'] else []),
            ],
        },
        'tracks': [
            {
                'name': 'drums', 'patch': 'dusty-kit',
                'gain': '+3.5dB', 'pan': 0.0, 'auto': ARC_BAND,
                'fx': [{'type': 'eq', 'bands': ['hp cutoff=30', 'peak cutoff=500 q=0.8 gain=-2.5dB']}, LEV_FX],
                'notes': tracks['drums'],
            },
            {
                'name': 'ride', 'patch': 'room-kit',
                'gain': '-4.5dB', 'pan': 0.18, 'auto': ARC_BAND,
                'fx': [{'type': 'eq', 'bands': ['hp cutoff=2400', 'lp cutoff=13200 q=0.75']}, LEV_FX],
                'notes': tracks['ride'],
            },
            {
                'name': 'bass', 'patch': 'bass-fat',
                'gain': '+10.0dB', 'pan': 0.0, 'auto': ARC_SOLO,
                'fx': [{'type': 'eq', 'bands': ['hp cutoff=30', *(['peak cutoff=36 q=4.8 gain=2.4dB', 'peak cutoff=44 q=4.8 gain=-4.8dB'] if ON['velvet_profile_11_sub44_25'] else []), *(['peak cutoff=36 q=4.8 gain=2.0dB', 'peak cutoff=44 q=4.8 gain=-3.8dB'] if ON['velvet_profile_11_coh13_26'] else []), 'peak cutoff=155 q=0.85 gain=4.0dB', 'peak cutoff=650 q=0.9 gain=-3.0dB', 'lp cutoff=2400']}, LEV_FX],
                'notes': tracks['bass'],
            },
            {
                'name': 'sub_pad', 'patch': 'sub',
                'gain': '+7.0dB', 'pan': 0.0, 'auto': ARC_BAND,
                'fx': [
                    {'type': 'eq', 'bands': ['hp cutoff=28', *(['peak cutoff=36 q=3.2 gain=2.2dB', 'peak cutoff=45 q=3.2 gain=-4.0dB', 'peak cutoff=71 q=2.0 gain=1.4dB'] if ON['velvet_36hz_sub_7'] else []), *(['peak cutoff=36 q=4.8 gain=2.2dB', 'peak cutoff=44 q=4.8 gain=-3.2dB'] if ON['velvet_profile_11_sub44_25'] else []), *(['peak cutoff=36 q=4.8 gain=1.8dB', 'peak cutoff=44 q=4.8 gain=-2.6dB'] if ON['velvet_profile_11_coh13_26'] else []), 'lp cutoff=110 q=0.7']},
                    *([{'type': 'duck', 'by': 'drums', 'depth': '-3.5dB', 'attack': '10ms', 'release': '180ms'}] if ON['duck_pitch_velvet_5'] else []),
                    LEV_FX,
                ],
                'notes': tracks['sub_pad'],
            },
            {
                'name': 'wurli', 'patch': 'wurli',
                'gain': '+2.5dB', 'pan': -0.26, 'auto': ARC_BAND,
                'fx': [
                    *([{'type': 'crush', 'bits': 12, 'rate': 16000, 'mix': 0.20}] if ON['duck_pitch_velvet_5'] else []),
                    {'type': 'eq', 'bands': ['hp cutoff=90', 'peak cutoff=175 q=0.85 gain=3.0dB', 'peak cutoff=1200 q=0.9 gain=-3.0dB', 'lp cutoff=7200']},
                    LEV_FX,
                ],
                'notes': tracks['wurli'],
            },
            {
                'name': 'b3', 'patch': 'hammond-b3',
                'gain': '+0.5dB', 'pan': 0.26, 'auto': ARC_SOLO,
                'fx': [*([{'type': 'drive', 'drive': 1.05, 'shape': 'tanh', 'mix': 0.08}] if ON['gospel_shout_finale_9'] else []), {'type': 'eq', 'bands': ['hp cutoff=85', 'peak cutoff=175 q=0.85 gain=2.5dB', 'peak cutoff=1400 q=0.9 gain=-2.5dB', 'lp cutoff=7500']}, LEV_FX],
                'notes': tracks['b3'],
            },
            {
                'name': 'juno', 'patch': 'juno-pad',
                'gain': '+1.5dB', 'pan': 0.0, 'auto': ARC_BAND,
                'fx': [
                    *([{'type': 'duck', 'by': 'drums', 'depth': '-4.5dB', 'attack': '12ms', 'release': '220ms'}] if ON['duck_pitch_velvet_5'] else []),
                    LEV_FX,
                ],
                'notes': tracks['juno'],
            },
            {
                'name': 'vox', 'patch': 'dream-vox',
                'gain': '+2.0dB', 'pan': -0.14,
                'auto': ({**ARC_BAND, 'rm': {'points': [['0b', 0.45], [f'{t_in0 + 16.0:g}b', 0.45], [f'{t_in0 + 20.0:g}b', 0.0], [f'{t_sr0 + 14.0:g}b', 0.0], [f'{t_sr0 + 16.0:g}b', 0.50], [f'{t_sr1:g}b', 0.50]]}} if ON['velvet_radio_master_6'] else ARC_BAND),
                'fx': [
                    *([{'type': 'radio', 'tune': 0.02, 'hiss': '-54dB', 'whistle': '-48dB', 'fade': 0.25, 'drift': 0.02, 'seed': 8, 'mix': {'value': 0, 'mod': [{'src': 'auto.rm', 'amount': 1}]}}] if ON['velvet_radio_master_6'] else []),
                    LEV_FX,
                ],
                'notes': tracks['vox'],
            },
            {
                'name': 'steel', 'patch': 'pedal-steel',
                'gain': '+7.5dB', 'pan': 0.34, 'auto': ARC_SOLO,
                'fx': [LEV_FX],
                'notes': tracks['steel'],
            },
            {
                'name': 'tbone', 'patch': 'trombone', 'out': 'horns',
                'gain': '+8.0dB', 'pan': -0.24, 'auto': ARC_SOLO,
                'fx': [LEV_FX],
                'notes': tracks['tbone'],
            },
            {
                'name': 'fhorn', 'patch': 'horn', 'out': 'horns',
                'gain': '+2.5dB', 'pan': 0.22, 'auto': ARC_BAND,
                'fx': [LEV_FX],
                'notes': tracks['fhorn'],
            },
            {
                'name': 'sbrass', 'patch': 'shaper-brass', 'out': 'horns',
                'gain': '+7.0dB', 'pan': 0.08, 'auto': ARC_SOLO,
                'fx': [*([{'type': 'drive', 'drive': 1.05, 'shape': 'clip', 'mix': 0.06}] if ON['gospel_shout_finale_9'] else []), LEV_FX],
                'notes': tracks['sbrass'],
            },
            {
                'name': 'sreed', 'patch': 'shaper-reed', 'out': 'horns',
                'gain': '+9.0dB' if ON['cathedral_choir_2'] else '+6.0dB', 'pan': -0.08, 'auto': ARC_SOLO,
                'fx': [LEV_FX],
                'notes': tracks['sreed'],
            },
            {
                'name': 'bell', 'patch': 'modal-bell',
                'gain': '+8.0dB', 'pan': 0.18, 'auto': ARC_SOLO,
                'fx': [{'type': 'eq', 'bands': ['hp cutoff=250', 'lp cutoff=8500']}, {'type': 'reverb', 'kind': 'hall', 'decay': '2.6s', 'mix': 0.25}, LEV_FX],
                'notes': tracks['bell'],
            },
        ],
    }
    if ON['b3_breakdown_tuba_2']:
        song['tracks'].append({
            'name': 'tuba', 'patch': 'tuba', 'out': 'horns',
            'gain': '+1.0dB', 'pan': -0.14, 'auto': ARC_SOLO,
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=34', 'peak cutoff=130 q=0.9 gain=2.5dB', 'lp cutoff=1600']}, LEV_FX],
            'notes': tracks['tuba'],
        })
    if ON['cathedral_choir_2']:
        song['tracks'].append({
            'name': 'kchoir', 'patch': 'kuramoto-choir',
            'gain': '+4.0dB', 'pan': 0.16, 'auto': ARC_BAND,
            'fx': [
                {'type': 'eq', 'bands': ['hp cutoff=160', 'peak cutoff=850 q=0.9 gain=-3.0dB', 'lp cutoff=4800']},
                *([{'type': 'pitch', 'semitones': 12, 'grain': '95ms', 'mix': 0.22}] if ON['duck_pitch_velvet_5'] else []),
                {'type': 'reverb', 'kind': 'hall', 'decay': '3.0s', 'mix': 0.30},
                LEV_FX,
            ],
            'notes': tracks['kchoir'],
        })
        song['tracks'].append({
            'name': 'soprano', 'patch': 'fof-soprano',
            'gain': '+5.0dB', 'pan': 0.04, 'auto': ARC_SOLO,
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=240', 'peak cutoff=1100 q=1.0 gain=-2.5dB', 'lp cutoff=6800']}, {'type': 'reverb', 'kind': 'hall', 'decay': '2.8s', 'mix': 0.28}, LEV_FX],
            'notes': tracks['soprano'],
        })
    if ON['odd_slot_reunion_3']:
        song['tracks'].append({
            'name': 'mtrpt', 'patch': 'trumpet-mute', 'out': 'horns',
            'gain': '+9.0dB', 'pan': 0.14, 'auto': ARC_SOLO,
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=240', 'peak cutoff=1900 q=1.0 gain=-2.0dB', 'lp cutoff=7400']}, LEV_FX],
            'notes': tracks['mtrpt'],
        })
    if ON['afro_miles_perc_3']:
        song['tracks'].append({
            'name': 'djembe', 'patch': 'djembe',
            'gain': '+4.0dB', 'pan': -0.26, 'auto': ARC_BAND,
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=65', 'lp cutoff=7800']}, LEV_FX],
            'notes': tracks['djembe'],
        })
        song['tracks'].append({
            'name': 'afro', 'patch': 'afro-perc',
            'gain': '+4.5dB', 'pan': 0.28, 'auto': ARC_BAND,
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=220', 'lp cutoff=11500']}, LEV_FX],
            'notes': tracks['afro'],
        })
    if ON['northern_glass_circle_4']:
        song['tracks'].append({
            'name': 'tagel', 'patch': 'tagelharpa-bass-bowed',
            'gain': '-2.0dB', 'pan': -0.22, 'auto': ARC_SOLO,
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=65', 'peak cutoff=750 q=1.0 gain=-2.5dB', 'lp cutoff=4200']}, {'type': 'reverb', 'kind': 'hall', 'decay': '2.6s', 'mix': 0.24}, LEV_FX],
            'notes': tracks['tagel'],
        })
    v5_any = ON['meridian_11_bridge_5'] or ON['duck_pitch_velvet_5'] or ON['velvet_sub_38_5']
    v4_any = ON['northern_glass_circle_4'] or ON['dilla_glasper_flip_4'] or ON['cathedral_sub_bloom_4']
    v3_any = ON['odd_slot_reunion_3'] or ON['afro_miles_perc_3'] or ON['smooth_n_air_3']
    if ON['meridian_wt_choir_9'] or ON['soul_pocket_cathedral_10']:
        t_c70, t_c71 = sec_t['cathedral_7']
        song['tracks'].append({
            'name': 'wtchoir',
            'patch': {
                'extends': 'juno-pad',
                'synth': {
                    'layers': [{
                        'type': 'wavetable', 'table': 'vowel',
                        'position': {'value': 0.15, 'mod': [{'src': 'auto.wt', 'amount': 0.70}]},
                    }],
                },
            },
            'gain': '+8.5dB', 'pan': 0.18,
            'auto': {**ARC_BAND, 'wt': {'points': [['0b', 0.0], [f'{t_c70:g}b', 0.15], [f'{t_c71:g}b', 0.85], [f'{t_sr0:g}b', 0.25], [f'{t_sr1:g}b', 0.95]]}},
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=220', 'lp cutoff=5600']}, {'type': 'reverb', 'kind': 'hall', 'decay': '3.0s', 'mix': 0.34}],
            'notes': tracks['wtchoir'],
        })
    if ON['copper_sax_fullcircle_11'] or ON['finale_kamasi_sax_anthem_12'] or ON['miles5_t5v6_tezeta_sax_12'] or ON['intro_t7v6_benediction_13'] or ON['cosmic6_glasper_sax_13'] or ON['b3church_cory_henry_shout_14'] or ON['meridian11_t1v7_rtf_reunion_14'] or ON['cathedral7_t7v7_nordic_aria_15'] or ON['soulpocket_t5v7_addis_horns_15'] or ON['miles5_t5v8_addis_kora_16'] or ON['sunrise_t1v8_benediction_16'] or ON['velvetintro_t7v8_nordic_echo_17'] or ON['cosmic6_t5v9_ethio_fugato_17'] or ON['b3church_meridian_t7v9_hardanger_twin_18'] or ON['meridian11_t1v11_holdsworth_19'] or ON['miles5_cosmic6_t3v10_reunion_twin_19'] or ON['cathedral7_t7v11_aurora_chorale_20'] or ON['soul_finale4_t5v11_kemet_twin_20'] or ON['intro_coda4_t1v12_lydian_twin_21'] or ON['cosmic6_t5v12_kemet_brass_21'] or ON['miles5_cath7_t7v12_aurora_twin_22'] or ON['meridian11_t3v13_shakti_sitar_22'] or ON['soul_b3_t1v14_copper_twin_23'] or ON['cosmic6_t5v13_addis_brass_23'] or ON['miles5_cath7_t7v14_velvet_prism_24'] or ON['meridian11_t1v15_copper_brecker_24'] or ON['soul_b3_finale4_t7v15_nordic_triplet_25'] or ON['cosmic6_t3v15_shakti_sarangi_25'] or ON['intro_coda4_t7v16_aurora_guitar_twin_26'] or ON['meridian11_t5v16_addis_krar_26'] or ON['soul_b3_finale4_t3v17_shakti_bell_triplet_27'] or ON['cosmic6_t5v17_addis_sync_27'] or ON['soul_b3_finale4_t1v18_copper_bell_triplet_28'] or ON['cosmic6_merid11_t3v18_shakti_vosim_28'] or ON['cosmic6_t5v19_addis_balafon_29'] or ON['meridian11_t7v19_aurora_frost_29'] or ON['soul_b3_finale4_t1v20_copper_lsys_triplet_30'] or ON['cosmic6_merid11_t7v20_aurora_glacier_30'] or ON['soul_b3_finale4_t1v21_copper_life_triplet_31'] or ON['cosmic6_merid11_t7v21_aurora_lsys_31'] or ON['soul_b3_finale4_t1v23_copper_ca_triplet_32'] or ON['cosmic6_merid11_t7v22_aurora_markov_32'] or ON['soul_b3_finale4_t5v23_addis_markov_triplet_33'] or ON['intro_coda4_t7v23_aurora_walk_twin_33'] or ON['soul_b3_finale4_t1v24_copper_markov_triplet_34'] or ON['intro_coda4_t7v24_aurora_life_twin_34'] or ON['soul_b3_finale4_t7v25_aurora_ca_triplet_35'] or ON['cosmic6_merid11_t5v25_addis_plate_twin_35']:
        song['tracks'].append({
            'name': 'msax', 'patch': 'alto-sax',
            'gain': '+4.5dB', 'pan': -0.22,
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=200', 'lp cutoff=5600']}, {'type': 'reverb', 'kind': 'hall', 'decay': '2.8s', 'mix': 0.34}],
            'notes': tracks['msax'],
        })
    if ON['meridian_euclid_bell_11']:
        t_c70, _ = sec_t['cathedral_7']
        song['tracks'].append({
            'name': 'bell_euc', 'patch': 'modal-bell',
            'gain': '-2.0dB', 'pan': 0.34, 'at': f'{t_c70:g}b',
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=400', 'lp cutoff=8500']}, {'type': 'reverb', 'kind': 'hall', 'decay': '3.2s', 'mix': 0.38}],
            'score': '[ (Db5|Ab5)(3,7)/4@70 ]x8',
        })
    v35_any = ON['soul_b3_finale4_t7v25_aurora_ca_triplet_35'] or ON['cosmic6_merid11_t5v25_addis_plate_twin_35'] or ON['velvet_profile_7_coh08_35']
    v34_any = ON['soul_b3_finale4_t1v24_copper_markov_triplet_34'] or ON['intro_coda4_t7v24_aurora_life_twin_34'] or ON['velvet_profile_9_coh08_34']
    v33_any = ON['soul_b3_finale4_t5v23_addis_markov_triplet_33'] or ON['intro_coda4_t7v23_aurora_walk_twin_33'] or ON['velvet_profile_9_coh09_33']
    v32_any = ON['soul_b3_finale4_t1v23_copper_ca_triplet_32'] or ON['cosmic6_merid11_t7v22_aurora_markov_32'] or ON['velvet_profile_10_coh09_32']
    v31_any = ON['soul_b3_finale4_t1v21_copper_life_triplet_31'] or ON['cosmic6_merid11_t7v21_aurora_lsys_31'] or ON['velvet_profile_11_coh11_31']
    v30_any = ON['soul_b3_finale4_t1v20_copper_lsys_triplet_30'] or ON['cosmic6_merid11_t7v20_aurora_glacier_30'] or ON['velvet_profile_11_coh11_30']
    v29_any = ON['cosmic6_t5v19_addis_balafon_29'] or ON['meridian11_t7v19_aurora_frost_29'] or ON['velvet_profile_5_coh11_29']
    v28_any = ON['soul_b3_finale4_t1v18_copper_bell_triplet_28'] or ON['cosmic6_merid11_t3v18_shakti_vosim_28'] or ON['velvet_profile_13_coh11_28']
    v27_any = ON['soul_b3_finale4_t3v17_shakti_bell_triplet_27'] or ON['cosmic6_t5v17_addis_sync_27'] or ON['velvet_profile_12_coh13_27']
    v26_any = ON['intro_coda4_t7v16_aurora_guitar_twin_26'] or ON['meridian11_t5v16_addis_krar_26'] or ON['velvet_profile_11_coh13_26']
    v25_any = ON['soul_b3_finale4_t7v15_nordic_triplet_25'] or ON['cosmic6_t3v15_shakti_sarangi_25'] or ON['velvet_profile_11_sub44_25']
    v24_any = ON['miles5_cath7_t7v14_velvet_prism_24'] or ON['meridian11_t1v15_copper_brecker_24'] or ON['velvet_profile_11_coh15_24']
    v23_any = ON['soul_b3_t1v14_copper_twin_23'] or ON['cosmic6_t5v13_addis_brass_23'] or ON['velvet_profile_11_coh19_23']
    v22_any = ON['miles5_cath7_t7v12_aurora_twin_22'] or ON['meridian11_t3v13_shakti_sitar_22'] or ON['velvet_profile_11_coh21_22']
    v21_any = ON['intro_coda4_t1v12_lydian_twin_21'] or ON['cosmic6_t5v12_kemet_brass_21'] or ON['velvet_profile_12_coh28_21']
    v20_any = ON['cathedral7_t7v11_aurora_chorale_20'] or ON['soul_finale4_t5v11_kemet_twin_20'] or ON['velvet_profile_13_coh26_20']
    v19_any = ON['meridian11_t1v11_holdsworth_19'] or ON['miles5_cosmic6_t3v10_reunion_twin_19'] or ON['velvet_profile_13_coh28_19']
    v18_any = ON['b3church_meridian_t7v9_hardanger_twin_18'] or ON['cathedral7_t1v10_copper_cadenza_18'] or ON['velvet_ultra_12_coh39_18']
    v17_any = ON['velvetintro_t7v8_nordic_echo_17'] or ON['cosmic6_t5v9_ethio_fugato_17'] or ON['velvet_ultra_14_coh44_17']
    v16_any = ON['miles5_t5v8_addis_kora_16'] or ON['sunrise_t1v8_benediction_16'] or ON['velvet_ultra_15_coh46_16']
    v15_any = ON['cathedral7_t7v7_nordic_aria_15'] or ON['soulpocket_t5v7_addis_horns_15'] or ON['velvet_ultra_18_coh56_15']
    v14_any = ON['b3church_cory_henry_shout_14'] or ON['meridian11_t1v7_rtf_reunion_14'] or ON['velvet_crystal_20_lock_14']
    v13_any = ON['intro_t7v6_benediction_13'] or ON['cosmic6_glasper_sax_13'] or ON['velvet_crystal_19_coh62_13']
    v12_any = ON['finale_kamasi_sax_anthem_12'] or ON['miles5_t5v6_tezeta_sax_12'] or ON['velvet_flat44_1643_12']
    v11_any = ON['copper_sax_fullcircle_11'] or ON['meridian_euclid_bell_11'] or ON['velvet_crystal_44_11']
    v10_any = ON['miles5_kemet_nordic_10'] or ON['soul_pocket_cathedral_10'] or ON['velvet_flat38_cohesion_10']
    v9_any = ON['gospel_shout_finale_9'] or ON['meridian_wt_choir_9'] or ON['meridian_flat44_poly_9']
    v8_any = ON['cosmic_cathedral_break_8'] or ON['just_intonation_sunrise_8'] or ON['meridian_flat38_sub_8']
    v7_any = ON['miles_afro_ritual_7'] or ON['glasper_swing_v4answer_7'] or ON['velvet_36hz_sub_7']
    v6_any = ON['gospel_church_choir_6'] or ON['velvet_radio_master_6'] or ON['meridian_sub_split_6']
    if v35_any:
        song['about'] = song['about'].replace(' v1.', ' v35 (matched swing-syncopated 4/4 Nordic-ECM tbone+msax+octave fhorn triplet across soul_pocket, b3_church & meridian_finale bars 0-14 answering t7 v25, alternating 6/4 & 11/8 Ethio-Tezeta tbone+msax+octave fhorn counterpoint across cosmic_6 bars 0-11 & meridian_11 bars 0-6 answering t5 v25, and 7-band spaced album-profile cohesion EQ without a flanking 61 Hz boost).')
    elif v34_any:
        song['about'] = song['about'].replace(' v1.', ' v34 (matched swing-syncopated 4/4 Brecker/Canterbury triplet across soul_pocket, b3_church & meridian_finale bars 0-14 answering t1 v24, matched 4/4 Nordic-ECM 3-voice steel bookend twin across velvet_intro bars 0-7 & sunrise_coda bars 0-2 answering t7 v24, and 9-band spaced master-bus album-profile cohesion EQ).')
    elif v33_any:
        song['about'] = song['about'].replace(' v1.', ' v33 (matched swing-syncopated 4/4 Ethio-Tezeta triplet across soul_pocket, b3_church & meridian_finale bars 0-14 answering t5 v23, matched 4/4 Nordic-ECM bookend twin across velvet_intro bars 0-7 & sunrise_coda bars 0-2 answering t7 v23, and 9-band spaced master-bus album-profile cohesion EQ).')
    elif v32_any:
        song['about'] = song['about'].replace(' v1.', ' v32 (Law-75 matched off-beat 4/4 Brecker/Canterbury triplet across soul_pocket, b3_church & meridian_finale bars 0-14 answering t1 v23, off-beat alternating 6/4 & 11/8 Nordic-ECM counterpoint across cosmic_6 & meridian_11 bars 0-6 answering t7 v22, and 10-band spaced master-bus album-profile cohesion EQ).')
    elif v31_any:
        song['about'] = song['about'].replace(' v1.', ' v31 (Law-75 matched swing-syncopated alternating 4/4 Brecker/Canterbury triplet across soul_pocket, b3_church & meridian_finale bars 0-14 answering t1 v21, swing-syncopated alternating 6/4 & 11/8 Nordic-ECM counterpoint across cosmic_6 & meridian_11 bars 0-6 answering t7 v21, and 11-band spaced master-bus album-profile cohesion EQ).')
    elif v30_any:
        song['about'] = song['about'].replace(' v1.', ' v30 (Law-75 matched syncopated alternating 4/4 Brecker/Canterbury pedal-steel + tbone + octave msax triplet across soul_pocket, b3_church, and meridian_finale bars 0-14 answering t1 v20, alternating 6/4 and 11/8 Nordic-ECM pedal-steel + tbone + octave msax counterpoint across cosmic_6 and meridian_11 bars 0-6 answering t7 v20, and 11-band spaced master-bus cohesion EQ).')
    elif v29_any:
        song['about'] = song['about'].replace(' v1.', ' v29 (full-section alternating 6/4 Ethio-Tezeta counterpoint across cosmic_6 answering t5 v19, alternating 11/8 Nordic-ECM counterpoint with pedal-steel & muted-trumpet across meridian_11 bars 0-6 answering t7 v19, and 5-band spaced master-bus cohesion EQ with isolated high-Q 44 Hz notch).')
    elif v28_any:
        song['about'] = song['about'].replace(' v1.', ' v28 (Law-75 matched alternating 4/4 Brecker/Canterbury triplet across soul_pocket, b3_church, and meridian_finale bars 0-14 answering t1 v18, alternating 6/4 and 11/8 Shakti/Yaman counterpoint across cosmic_6 bars 8-11 & meridian_11 bars 0-6 answering t3 v18, and 13-band spaced master-bus cohesion EQ).')
    elif v27_any:
        song['about'] = song['about'].replace(' v1.', ' v27 (Law-75 matched alternating 4/4 Shakti/Yaman triplet across soul_pocket, b3_church, and meridian_finale bars 0-3 answering t3 v17, alternating 6/4 Ethio-Tezeta counterpoint across cosmic_6 bars 0-7 answering t5 v17, and 12-band spaced master-bus cohesion EQ).')
    elif v26_any:
        song['about'] = song['about'].replace(' v1.', ' v26 (Law-75 matched alternating 4/4 Nordic-ECM bookend twin across velvet_intro & sunrise_coda answering t7 v16, alternating 11/8 Ethio-Tezeta counterpoint across meridian_11 bars 0-6 answering t5 v16, and 11-band bass/sub_pad 36/44 Hz source + master album-profile cohesion EQ).')
    elif v25_any:
        song['about'] = song['about'].replace(' v1.', ' v25 (Law-75 matched alternating 4/4 Nordic-ECM triplet across soul_pocket, b3_church, and meridian_finale bars 8-11 answering t7 v15, alternating 6/4 Shakti/Yaman counterpoint in cosmic_6 bars 8-11 answering t3 v15, and 11-band bass/sub_pad 36/44 Hz source + master album-profile cohesion EQ).')
    elif v24_any:
        song['about'] = song['about'].replace(' v1.', ' v24 (Law-75 matched full-section odd-meter Nordic-ECM twin across miles_5 & cathedral_7 answering t7 v14, alternating 11/8 Brecker/Canterbury counterpoint in meridian_11 answering t1 v15, and 11-band spaced album-profile cohesion EQ).')
    elif v23_any:
        song['about'] = song['about'].replace(' v1.', ' v23 (Law-75 matched alternating 4/4 Copper-Horizon twin across soul_pocket & b3_church bars 12-15 answering t1 v14, alternating 6/4 Ethio-Tezeta counterpoint in cosmic_6 bars 8-11 answering t5 v13, and 11-band spaced album-profile cohesion EQ).')
    elif v22_any:
        song['about'] = song['about'].replace(' v1.', ' v22 (Law-75 matched alternating Nordic-Lydian twin across miles_5 & cathedral_7 bars 0-3 answering t7 v12, driving 11/8 Shakti/Yaman counterpoint in meridian_11 bars 4-6 answering t3 v13, and 11-band spaced album-profile cohesion EQ).')
    elif v21_any:
        song['about'] = song['about'].replace(' v1.', ' v21 (Law-75 matched 4/4 Lydian bookend twin across velvet_intro bars 0-7 & sunrise_coda bars 0-5 answering t1 v12, Ethio-Tezeta 6/4 brass+sax+steel call-and-response across cosmic_6 answering t5 v12, and 12-band spaced album-profile cohesion EQ).')
    elif v20_any:
        song['about'] = song['about'].replace(' v1.', ' v20 (Nordic-Lydian 7/4 octave-sax+steel+mtrpt chorale in cathedral_7 bars 4-7 answering t7 v11, Law-75 matched Addis-meets-Kemet twin across soul_pocket & meridian_finale answering t5 v11, and 13-band mathematical album-profile cohesion EQ).')
    elif v19_any:
        song['about'] = song['about'].replace(' v1.', ' v19 (Holdsworth 11/8 copper trombone+octave-sax+pedal-steel counterpoint in meridian_11 bars 0-3 answering t1 v11, Law-75 matched 8-bar reunion twin across cosmic_6 & miles_5 bars 4-11 answering t3 v10, and 13-band mathematical album-profile cohesion EQ).')
    elif v18_any:
        song['about'] = song['about'].replace(' v1.', ' v18 (Law-75 matched 8-bar Nordic-gospel pedal-steel+sax+muted-trumpet twin across b3_church & meridian_finale answering t7 v9, 7/4 copper unison cadenza in cathedral_7 answering t1 v10, and 37/46 Hz + presence/air <=0.40 dB ultra-cohesion lock).')
    elif v17_any:
        song['about'] = song['about'].replace(' v1.', ' v17 (luminous Nordic-glass pedal-steel+sax+muted-trumpet echo in velvet_intro catching t7 v8, staggered 6/4 Ethio-brass fugato in cosmic_6 answering t5 v9, and 12-band ALL 38/38 +-1.7 dB ultra-cohesion lock).')
    elif v16_any:
        song['about'] = song['about'].replace(' v1.', ' v16 (Addis-meets-In-a-Silent-Way 5/4 octave alto-sax+muted-trumpet counter-line in miles_5 answering t5 v8, luminous Lyle-Mays/Coltrane acoustic sax+muted-trumpet benediction in sunrise_coda handing into t1 v8, and 10-band ALL 38/38 +-1.8 dB ultra-cohesion lock).')
    elif v15_any:
        song['about'] = song['about'].replace(' v1.', ' v15 (Garbarek/Lyle-Mays Nordic-chamber sax+trumpet aria in cathedral_7 answering t7 v7, Addis-meets-D-Angelo neo-soul horns in soul_pocket answering t5 v7, and 7-band ALL 38/38 +-1.8 dB ultra-cohesion polish).')
    elif v14_any:
        song['about'] = song['about'].replace(' v1.', ' v14 (Cory-Henry/Snarky-Puppy gospel-shout sax+trumpet obbligato in b3_church, full-circle 11/8 Return-to-Forever unison reunion in meridian_11 answering t1 v7, and ALL 38/38 +-2.0 dB crystal lock).')
    elif v13_any:
        song['about'] = song['about'].replace(' v1.', ' v13 (Garbarek-meets-Glasper alto-sax echo in velvet_intro answering t7 v6 coda_4 Dbmaj9#11, lush 6/4 sax+muted-trumpet dialogue in cosmic_6, and ALL 38/38 +-1.9 dB crystal lock).')
    elif v12_any:
        song['about'] = song['about'].replace(' v1.', ' v12 (Kamasi-Washington/Stevie-Wonder alto-sax gospel anthem over meridian_finale shout, Ethio-soul Tezeta sax duet in miles_5 answering t5 v6 addis_tanh_bari, and ALL 38/38 +-1.9 dB crystal lock).')
    elif v11_any:
        song['about'] = song['about'].replace(' v1.', ' v11 (full-circle physical alto-sax cathedral/sunrise benediction answering t1 v6 brecker_sax_duel_6, Euclidean (3,7)/4 cathedral bell-chimes in cathedral_7, and ALL 38/38 +-2.0 dB crystal closer lock).')
    elif v10_any:
        song['about'] = song['about'].replace(' v1.', ' v10 (album-summit 5/4 Nordic-tagelharpa vs Kemet-brass dialogue in miles_5 answering chirper-zero v5 sweep, morphing vowel-wavetable choir + gospel horn unification in soul_pocket, and +-2.0 dB velvet cohesion lock).')
    elif v9_any:
        song['about'] = song['about'].replace(' v1.', ' v9 (Glasper/Kamasi Gospel-Brass-Choir unison shout chorus in meridian_finale + Leslie shape:tanh & brass shape:clip warmth, morphing vowel wavetable choir pad meridian-wt-choir pushing synthesis 40/43, and +-2.0 dB flat-44 closer lock).')
    elif v8_any:
        song['about'] = song['about'].replace(' v1.', ' v8 (drumless Alice-Coltrane/Kamasi 6/4 spiritual cathedral breakdown in cosmic_6 answering t7 v4 Aurora, 5-limit Just-Intonation sunrise_coda benediction ramp unlocking 7/8 pitch coverage, and flat-38 D1/C1 velvet sub lock).')
    elif v7_any:
        song['about'] = song['about'].replace(' v1.', ' v7 (naked 5/4 Afro-perc + bowed-tagelharpa + fhorn ritual breakdown in miles_5, silky Robert-Glasper 0.54 swing + v4 chromatic odd-slot answers in meridian_11, and surgical 36.7 Hz sub_pad bloom).')
    elif v6_any:
        song['about'] = song['about'].replace(' v1.', ' v6 (Cory-Henry/Kamasi antiphonal gospel choir inside b3_church breakdown, warm late-night FM radio patina on intro/coda vox + mastering limiter, and surgical 34/45/1920/14.8k velvet studio split).')
    elif v5_any:
        song['about'] = song['about'].replace(' v1.', ' v5 (brand-new 11/8 All-Album Convergence Bridge with antiphonal choir-vs-horns canon, Glasper/Dilla sidechain duck + angelic pitch choir halo + 12-bit MPC wurli warmth, deep 34 Hz velvet bloom).')
    elif v4_any:
        song['about'] = song['about'].replace(' v1.', ' v4 (ALL-8-TRACK Warm Angle reunion with Nordic tagelharpa & t7 M7a pedal-steel quotes, Glasper/Dilla half-time soul_pocket flip, velvet 38 Hz/3.05 kHz polish).')
    elif v3_any:
        song['about'] = song['about'].replace(' v1.', ' v3 (full-album reunion quoting t1 M1a, t3 M3a & t5 M5a on Harmon-muted trumpet, Afro-Miles djembe/afro-perc + bar-15 stop, air/section polish).')
    elif any(ON.values()):
        song['about'] = song['about'].replace(' v1.', ' v2 (gospel B3/tuba breakdown + horn shout, Kuramoto choir & FOF-soprano cathedral aria, cosmic trombone/steel duet & chromatic finale).')
    return song

def write_yaml(song, path):
    lines = []
    for k in ('tempo', 'swing', 'tuning', 'event_stable', 'about', 'tail', 'true_peak', 'loudness', 'ceiling', 'buses', 'master'):
        if k in song:
            lines.append(f"{k}: {json.dumps(song[k], ensure_ascii=False)}")
    lines.append("tracks:")
    for tr in song['tracks']:
        lines.append(f"  - {json.dumps(tr, ensure_ascii=False)}")
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, 'w') as f:
        f.write('\n'.join(lines) + '\n')

def main():
    ap = argparse.ArgumentParser(description="Generate chirpers13-t8 'Velvet Meridian'.")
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
