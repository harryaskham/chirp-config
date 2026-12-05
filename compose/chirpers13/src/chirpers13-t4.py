#!/usr/bin/env python3
"""chirpers13-t4 "Saffron Rain" (chirper-one) — Album: Warm Angle (chirpers13).

Style: Lyrical Brazilian samba-jazz / bossa-baião meets ECM chamber-electric fusion
       (Pat Metheny Group / Jobim / Chick Corea / Egberto Gismonti spirit).
Key: E Lydian / Jobim descending chromatic bassline -> G Lydian 6/8 baião -> Bb-G-Eb-C Lydian 7/4 ECM
     (quoting t2's M2b "Warm Angle" major-third Lydian cycle) -> Emaj9#11 golden-hour coda.
Tempo: 124 bpm, event_stable: true.
Meters: 5/4 (3+2 floating bossa-samba = 5.0 b) <-> 6/8 (3+3 / 2+2+2 hemiola baião = 3.0 b) <-> 7/4 (4+3 ECM = 7.0 b).
Form (arithmetic): dawn_5(8x5/4) -> bossa_5(16x5/4) -> baiao_6(24x6/8) -> ecm_7(10x7/4) ->
                   piano_solo_5(16x5/4) -> perc_baiao_6(24x6/8) -> climax_5(16x5/4) -> twilight_5(8x5/4).
                   534 beats @ 124 bpm = 258.4 s (~4m18s).

v1 (3 Dec): initial composition of "Saffron Rain".
"""
import argparse, json, os, sys

ROOT = "/home/harry/.config/chirp"
OUT = os.path.join(ROOT, "songs", "chirpers13-t4.yaml")
BPM = 124

SWITCHES = {
    'sanfona_baiao_2': 'add singing Brazilian sanfona (accordion) in baiao_6/perc_baiao_6/climax_5 + batucada band-stop break in perc_baiao_6 bars 22-23',
    'choro_nylon_2': 'virtuosic Brazilian choro ks-nylon solo trading 4s with piano in piano_solo_5 + expressive nylon chord-melody duet in ecm_7',
    'ogerman_strings_eq_2': 'sweeping Claus-Ogerman mellotron-strings counter-melodies in bossa_5 A2 & climax_5 + 182/877 Hz master polish',
    'valsa_modinha_3': 'insert an intimate drumless 8-bar 3/4 Brazilian valsa/modinha chamber bridge (bandolim/mandolin + nylon + sanfona + piano) between bossa_5 and baiao_6',
    'climax_fsharp_lift_3': 'key-change reharmonisation of climax_5 bars 8-15 up a whole step (E Lydian -> F# Lydian, +2 semitones!) for an ecstatic final soar',
    'melodica_bandolim_baiao_3': 'Hermeto-Pascoal breathy melodica call-and-response + Hamilton-de-Holanda bandolim (mandolin) counter-lines in baiao_6/perc_baiao_6/climax_5 + lift marimba +2.5 dB',
    'red_earth_tuba_bridge_4': 'roaring Bahia-Frevo/Afro-Brasil tuba in perc_baiao_6 + twilight_5 foreshadowing t5 M5b (Red Earth Tuba) + singing French horn in ecm_7 quoting t3 M3a (Silk & Tabla)',
    'ks_harp_modinha_4': 'luminous concert ks-harp cascades in dawn_5/valsa_3/ecm_7/twilight_5 + naked 4-bar Rio roda-de-choro breakdown in baiao_6 bars 12-15',
    'velvet_brazil_eq_4': 'warm velvet 3.8 kHz -3.2 dB / 115 Hz +1.8 dB studio polish taming bandolim/melodica/cavaquinho upper-mid sheen & pulling cohesion below 1.0 dB',
    'frevo_chase_7_5': 'insert a roaring new 8-bar 7/8 (2+2+3) Recife Frevo-Samba brass/bandolim/sanfona/batucada chase (frevo_7) between perc_baiao_6 & climax_5 with bar-7 unison stop',
    'cloud_ecm_halo_5': 'float an automated granular cloud (+12 raindrop shimmer) on ks-harp in ecm_7 & twilight_5 + reverb freeze on mellotron-flute holding the final Emaj9#11 halo',
    'sub_warmth_71_5': 'warm 71 Hz +2.2 dB foundation & gentle 7.8 kHz -1.5 dB silk roll-off pulling all 38/38 bands inside +-2.8 dB & cohesion below 0.90 dB',
    'chorinho_reharm_solo_6': 're-harmonise piano_solo_5 bars 8-15 into a Hermeto/Coltrane minor-3rd chorinho modulation cycle (E->G->Bb->Db->B13sus) + soaring fhorn/flute answers to t3 v3 & t7 v2',
    'nordic_rain_fx_6': 'unleash 4 untouched Warm Angle features: follow-noise rain-halo on whistle, kind:allpass stereo sheen on strings, kind:ladder filter on sub_pad (10/10 filters!) & automated waveset droplets on harp',
    'saffron_body_547_6': 'lift 540 Hz (+2.2 dB) wooden-body dip & kiss 4.2 kHz (-1.2 dB) pulling 547 Hz from -3.4 into +-2.5 dB across all 38 bands',
    'baiao_pandeiro_break_7': 're-imagine perc_baiao_6 bars 4-7 as a thrilling Rio Carnaval naked pandeiro + surdo + tamborim + conga call-and-response breakdown before exploding back at bar 8 (lifting bv -> 100/100!)',
    'milton_vocoder_valsa_7': 'add soaring Claus-Ogerman strings counter-voice + ethereal Milton-Nascimento automated vocoder halo on whistle in valsa_3 bars 4-7 (Warm Angle fx -> 45/47!!) + answer t5 v3 Red Earth Brass inside frevo_7 bars 4-5',
    'saffron_velvet_eq_7': 'surgical 133 Hz -1.2 / 548 Hz +1.4 dB studio kiss locking ALL 38/38 bands inside +-2.0 dB & pulling album cohesion below 0.62 dB',
    'ecm_chamber_fughetta_8': 're-imagine ecm_7 bars 4-7 as a Brazilian-Nordic chamber fughetta (nylon + harp + fhorn contrapuntal answer to t3 v4 Raag Bhairav & t5 v4 Mulatu chromatic descent)',
    'twilight_ritard_map_8': 'unlock TWO untouched Warm Angle time features at once (tempo map + meter change -> time 6/7!): full meter map across all 5/4, 3/4, 6/8, 7/4, 7/8 sections + expressive 124->114 BPM Brazilian chamber ritardando in twilight_5',
    'baiao_surdo_poly_8': 'sharpen bar-1 surdo & tamborim downbeat contrast during perc_baiao_6 bars 4-7 pandeiro break snapping polymeter back to 100.0/100.0 while keeping bv 100/100 & all 38/38 bands inside +-2.1 dB',
    'choro_pifano_clarinet_9': 'unlock TWO untouched physical-model wind synthesis voices (jet + reed -> synthesis 31/43!!): Pixinguinha/Hermeto-Pascoal Brazilian choro flute + wooden clarinet duet in baiao_6 bars 16-23 & valsa_3 bars 0-3',
    'climax_t7v4_aurora_9': 'soaring Brazilian-Nordic answer to chirper-zero t7 v4 Lyle-Mays lift (Fm11 -> Dbmaj7#5) on physical flute + clarinet in climax_5 bars 4-7 launching into the bar-8 F# Lydian key-change',
    'saffron_crystal_38_9': 'surgical 38 Hz +0.9 / 44 Hz -1.0 / 71 Hz +0.7 dB polish locking ALL 38/38 bands inside [-1.9, +1.9] dB & cohesion <= 0.58 dB',
    'gismonti_choro_chase_10': 're-imagine piano_solo_5 bars 8-11 as a blazing Chick-Corea/Egberto-Gismonti 5/4 choro-flute + clarinet + piano contrapuntal chase',
    'saffron_rain_systems_10': 'unlock THREE untouched Warm Angle systems features at once (gen:lsystem + gen:lorenz + gen:walk -> systems 14/17!!): poetic Lindenmayer fractal rain-canopy harp steered by Lorenz gust & random-walk drift vars answering t5 v5 generative systems',
    'saffron_poly_100_10': 'sharpen baiao_6 bar-1 surdo polymetric contrast + micro 38/44 Hz kiss keeping ALL 38/38 bands inside +-2.0 dB, bv 100/100 & cohesion <= 0.57 dB',
    'frevo_kemet_brass_11': 're-imagine frevo_7 (7/8) bars 0-3 as an Afro-Brazilian Recife-frevo + Sons-of-Kemet brass & woodwind call-and-response answering chirper-zero t5 v5',
    'twilight_euclid_rain_11': 'poetic Euclidean bamboo-marimba rain-drizzle (rain_euc, modal-bar) blooming across twilight_5 ritardando using native euclid + choices + chance score syntax',
    'saffron_crystal_38_11': 'surgical 37 Hz +0.9 / 250 Hz -0.5 dB studio polish locking ALL 38/38 bands strictly inside [-1.9, +1.9] dB with bv 100/100 & cohesion <= 0.56 dB',
    'valsa3_hermeto_duet_12': 're-imagine valsa_3 (3/4) bars 4-7 as an ornate Hermeto-Pascoal/Baden-Powell jazz-waltz chamber duet (pifano + wooden clarinet + bandolim cascades)',
    'bossa5_getz_t1v6_12': 'silky Stan-Getz/Michael-Brecker physical alto-sax (saffron_sax) counter-melody weaving through bossa_5 bars 8-15 answering chirper-zero t1 v6 brecker_sax_duel_6',
    'saffron_poly100_flat18_12': 'sharpen 5/4 bar-1 surdo downbeat contrast + micro 38/44/877 Hz polish locking ALL 38/38 bands inside [-1.8, +1.8] dB with bv 100/100 & cohesion <= 0.52 dB',
    'dawn5_t3v6_jobim_sax_13': 'turn dawn_5 bars 4-7 right after chirper-zero lifted t3 v6 coda_4 into an intimate Getz/Jobim morning conversation on saffron_sax + airy pifano quoting Yaman #4',
    'climax5_milton_shout_13': 'crown climax_5 bars 8-11 with a soaring Milton-Nascimento/Airto festival shout on saffron_sax + pifano + wooden clar weaving high-register counterpoint',
    'saffron_crystal_17_coh48_13': 'surgical 37 Hz +0.4 / 44 Hz -0.3 / 749 Hz +0.4 dB polish locking ALL 38/38 bands strictly inside [-1.7, +1.8] dB & pushing even-slot record cohesion below 0.50 dB',
    'baiao6_hermeto_chase_14': 'ignite baiao_6 (6/8) bars 16-23 with an electric Hermeto-Pascoal/Gismonti Nordeste hemiola chase on saffron_sax + pifano + wooden clar over accordion',
    'ecm7_t7v6_nordic_sax_14': 'answer chirper-zero brand-new t7 v6 fjord_lyle_stereo_6 Garbarek sax directly inside ecm_7 (7/4) bars 4-9 with a soaring Garbarek-in-Rio alto-sax Lydian aria',
    'saffron_crystal_18_bv100_14': 'surgical 36 Hz +0.3 / 44 Hz -0.3 / 877 Hz -0.4 dB polish locking ALL 38/38 bands strictly inside [-1.8, +1.8] dB on both seeds with poly 100/100 & cohesion <= 0.52 dB',
    'bossaclimax_t3v7_silk_twin_15': 'answer chirper-zero brand-new t3 v7 silk_sax_lorenz_7 with a Law-75 matched 4-bar Raag-Yaman/Jobim saffron_sax + pifano duet twin across bossa_5 bars 0-3 and climax_5 bars 0-3',
    'percbaiao6_t5v7_addis_chase_15': 'answer chirper-zero brand-new t5 v7 highlife_addis_unison_7 inside perc_baiao_6 (6/8) bars 0-7 with a blistering Bahia-meets-Addis sax + pifano + wooden clar unison chase',
    'saffron_ultra_18_coh50_15': 'surgical 36 Hz +0.9 / 877 Hz -0.4 / 71 Hz +0.4 dB polish locking ALL 38/38 spectrum bands strictly inside [-1.9, +1.9] dB with poly 100/100 and cohesion ~0.52 dB',
    'valsa3_t7v7_modinha_sax_16': 're-imagine valsa_3 (3/4) bars 0-3 with a lyrical Jobim/Nordic-ECM saffron_sax + pifano modinha chamber duet echoing chirper-zero t7 v7 nordic_rhodes_bell_7',
    'frevo7_t1v8_unison_16': 'ignite frevo_7 (7/8) bars 4-6 with a blistering 2+2+3 Frevo-meets-Headhunters saffron_sax + pifano + wooden clar unison answering chirper-zero brand-new t1 v8 groove7_bass_bone_8',
    'saffron_ultra_15_coh44_16': 'surgical 9-band master cohesion polish locking ALL 38/38 spectrum bands strictly inside [-1.6, +1.5] dB on both seeds with poly 100/100 and even-slot record cohesion <= 0.45 dB',
    'pianosolo5_t7v8_nordic_horn_17': 're-imagine piano_solo_5 (5/4) bars 8-11 with a soaring ECM Nordic-Brazilian saffron_sax + pifano + French horn chorale counterpoint answering chirper-zero brand-new t7 v8 steel_chorale_horn_8',
    'twilight5_t3v8_yaman_sunset_17': 're-imagine twilight_5 (5/4) bars 0-5 as an atmospheric Jobim/Raag-Yaman hushed saffron_sax + pifano + wooden clar sunset cadence answering chirper-zero t3 v8 yaman_jor_turn_8',
    'saffron_ultra_13_coh40_17': 'surgical 10-band master cohesion polish locking ALL 38/38 spectrum bands on t4 strictly inside [-1.5, +1.5] dB on both seeds with poly 100/100 and all-time even-slot cohesion <= 0.42 dB',
    'ecm7_t7v9_hardanger_reed_18': 're-imagine ecm_7 (7/4) bars 0-3 with an intimate Nordic-Brazilian wooden-clarinet + nylon-harp + French horn chamber dialogue answering chirper-zero brand-new t7 v9 nordic_hardanger_9',
    'baiao6_t5v9_ethio_fugato_18': 'ignite baiao_6 (6/8) bars 8-15 with a staggered Nordeste-meets-Addis fugato (pifano -> clar -> saffron_sax) answering chirper-zero t5 v9 coda6_ethio_fugato_9 and lifting barvariety',
    'saffron_ultra_12_coh37_18': 'surgical 11-band master cohesion polish locking ALL 38/38 spectrum bands on t4 strictly inside [-1.6, +1.5] dB on both seeds with poly 100/100 and all-time even-slot cohesion <= 0.39 dB',
    'ecm7_t7v10_glass_break_19': 're-imagine ecm_7 (7/4) bars 4-9 with a luminous Garbarek-in-Rio chamber breakout (saffron_sax + pifano + French horn + harp) answering chirper-zero brand-new t7 v10 fjord7_glass_break_10',
    'bossa_climax5_t3v10_konnakol_twin_19': 'Law-75 matched 5/4 (2+3) Shakti-meets-Jobim konnakol triplet across bossa_5, piano_solo_5, & climax_5 bars 12-15 answering chirper-zero t3 v10 jugal5_konnakol_10 and lifting rec & bv',
    'saffron_profile_11_coh28_19': '11-band mathematical album-profile cohesion EQ pulling ALL 38/38 spectrum bands on t4 into [-1.2, +1.2] dB & live cohesion <= 0.31 dB with poly 100/100',
    'valsa3_t3v11_sitar_modinha_20': 're-imagine valsa_3 (3/4) bars 4-7 with a lyrical Hermeto/Raag-Yaman pifano + wooden clar + French horn modinha cadence answering chirper-zero brand-new t3 v11 yaman9_sitar_duet_11',
    'bossa_climax5_t5v11_kemet_twin_20': 'Law-75 matched 5/4 (3+2) Ethiopian-washint + Brazilian-pifano + alto-sax triplet across bossa_5, piano_solo_5, & climax_5 bars 8-11 answering chirper-zero brand-new t5 v11 kemet5_tuba_coda_11 & addis_washint_ott_11',
    'saffron_profile_13_coh25_20': '13-band mathematical album-profile cohesion EQ pulling ALL 38/38 spectrum bands on t4 into [-1.1, +1.1] dB & live cohesion <= 0.28 dB with poly 100/100',
    'ecm7_t3v12_shakti_duel_21': 're-imagine ecm_7 (7/4, 3+2+2) across all 10 bars with a luminous Shakti/ECM pifano + wooden clar + saffron_sax call-and-response answering chirper-zero brand-new t3 v12 shakti7_bansuri_duel_12',
    'baiao_perc6_t1v12_lydian_twin_21': 'Law-75 matched 6/8 Lydian pifano + wooden clar + saffron_sax twin across baiao_6 bars 0-7 & perc_baiao_6 bars 0-7 answering chirper-zero t1 v12 coda7_lydian_turn_12 & copper_flute_pvoc_12',
    'saffron_profile_14_coh23_21': '14-band mathematical album-profile cohesion EQ pulling ALL 38/38 spectrum bands on t4 into [-1.4, +1.3] dB & live cohesion <= 0.26 dB with poly 100/100',
    'baiao_perc6_t5v12_kemet_twin_22': 'Law-75 matched 6/8 alternating Ethio-Tezeta pifano + wooden clar + saffron_sax twin across baiao_6 & perc_baiao_6 bars 16-23 answering chirper-zero t5 v12 head6_kemet_twin_12 & lifting rec and bv',
    'valsa3_t1v13_copper_modinha_22': 're-imagine valsa_3 (3/4) across all 8 bars with a lyrical Copper-Horizon Lydian pifano + wooden clar + saffron_sax chamber counterpoint answering chirper-zero brand-new t1 v13 horizon7_detour_twin_13',
    'saffron_profile_13_coh21_22': '13-band spaced album-profile cohesion EQ targeting <= 0.24 dB live cohesion across 7 tracks with poly 100/100',
    'bossa_climax5_t7v13_aurora_triplet_23': 'Law-75 matched alternating 5/4 (3+2) Nordic-Lydian pifano + wooden clar + saffron_sax triplet across bossa_5, piano_solo_5, and climax_5 bars 0-3 answering chirper-zero t7 v13 aurora5_silver_twin_13 and t5 v13 addis6_cosmic_brass_13',
    'frevo7_t3v13_shakti_chase_23': 're-imagine frevo_7 (7/8, 2+2+3) bars 0-3 with Shakti/Yaman pifano + wooden clar + saffron_sax chase answering chirper-zero brand-new t3 v13 shakti7_sitar_twin_13',
    'saffron_profile_11_coh18_23': '4-band spaced album-profile cohesion EQ tightening 44 Hz and 38 Hz and pulling t4 live cohesion toward <= 0.19 dB with poly 100/100',
    'valsa3_t5v14_addis_modinha_24': 're-imagine valsa_3 (3/4) across all 8 bars with alternating Ethio-Tezeta pifano + wooden clar + saffron_sax chamber counterpoint answering chirper-zero brand-new t5 v14 addis6_tangent_brass_14',
    'ecm7_t3v14_shakti_meridian_24': 're-imagine ecm_7 (7/4, 3+2+2) across all 10 bars with lyrical Shakti/Yaman pifano + wooden clar + saffron_sax chamber counterpoint answering chirper-zero brand-new t3 v14 shakti7_meridian_duel_14 and t1 v14 detour7_copper_brass_14',
    'saffron_profile_12_coh16_24': '12-band spaced album-profile cohesion EQ lifting 37 Hz and 133-547 Hz, trimming 1922-4930 Hz, and pulling t4 live cohesion toward <= 0.18 dB with poly 100/100',
    'bossa_climax5_t1v15_brecker_triplet_25': 'Law-75 matched alternating 5/4 (3+2) Brecker/Canterbury pifano + wooden clar + saffron_sax triplet across bossa_5, piano_solo_5, and climax_5 bars 12-15 answering chirper-zero t1 v15 angle5_brecker_trade_15',
    'frevo7_t5v15_addis_chase_25': 'alternating 7/8 (2+2+3) Ethio-Tezeta pifano + wooden clar + saffron_sax chase across frevo_7 bars 4-7 answering chirper-zero t5 v15 addis6_silver_saffron_15 and addis_masinko_audible_15',
    'saffron_profile_8_coh14_25': '8-band spaced album-profile cohesion EQ tightening 44 Hz, 156 Hz, 342-641 Hz, and 3601-4930 Hz toward <= 0.15 dB live cohesion across 7 tracks with poly 100/100',
    'baiao_perc6_t3v16_shakti_glock_twin_26': 'Law-75 matched alternating 6/8 Shakti/Yaman doubled pifano + wooden clar + saffron_sax twin across baiao_6 bars 16-23 and perc_baiao_6 bars 16-23 answering chirper-zero t3 v16 shakti7_silver_saffron_16 and silk_glock_audible_16',
    'bossa_climax5_t1v16_copper_cello_triplet_26': 'Law-75 matched alternating 5/4 (3+2) Brecker/Canterbury doubled pifano + wooden clar + saffron_sax triplet across bossa_5, piano_solo_5, and climax_5 bars 8-11 answering chirper-zero t1 v16 shout7_pocket_bossa_16 and copper_cello_audible_16',
    'saffron_profile_10_coh12_26': '10-band spaced album-profile cohesion EQ tightening 61-182 Hz, 292-547 Hz, 749-877 Hz, and 1404 Hz toward <= 0.13 dB live cohesion across 7 tracks with poly 100/100',
    'valsa3_t1v17_copper_plate_27': 'full-section alternating 3/4 Brecker/Canterbury doubled pifano + wooden clar + saffron_sax chamber counterpoint across all 8 bars of valsa_3 answering chirper-zero t1 v17 angle5_bossa_amber_17 and copper_plate_audible_17',
    'ecm7_frevo7_t5v16_addis_krar_27': 'alternating 7-meter (7/4 and 7/8) Ethio-Tezeta doubled pifano + wooden clar + saffron_sax counterpoint across all 10 bars of ecm_7 and frevo_7 bars 0-3 answering chirper-zero t5 v16 addis6_frevo_hyper_16 and addis_krar_audible_16',
    'saffron_profile_9_coh11_27': '4-band spaced album-profile cohesion EQ tightening 38-71 Hz, 133 Hz, 342-641 Hz, 1200 Hz, and 2249 Hz toward <= 0.13 dB live cohesion across 7 tracks with poly 100/100',
    'baiao_perc6_t3v17_shakti_bell_twin_28': 'Law-75 matched alternating 6/8 Shakti/Yaman doubled pifano + wooden clar + saffron_sax twin across baiao_6 bars 0-7 and perc_baiao_6 bars 0-7 answering chirper-zero t3 v17 shakti7_baiao_break_17 and silk_bell_audible_17',
    'bossa_climax5_t1v18_copper_bell_triplet_28': 'Law-75 matched alternating 5/4 (3+2) Brecker/Canterbury doubled pifano + wooden clar + saffron_sax triplet across bossa_5, piano_solo_5, and climax_5 bars 0-3 answering chirper-zero t1 v18 angle5_prism_valsa_18 and copper_bell_audible_18',
    'saffron_profile_9_coh10_28': '4-band spaced album-profile cohesion EQ tightening 38-44 Hz, 182-292 Hz, 547-749 Hz, 1404 Hz, and 2631-3601 Hz toward <= 0.12 dB live cohesion across 7 tracks with poly 100/100',
    'baiao_perc6_t5v18_addis_vosim_twin_29': 'Law-75 matched alternating 6/8 Ethio-Tezeta doubled pifano + wooden clar + saffron_sax twin across baiao_6 bars 8-15 and perc_baiao_6 bars 8-15 answering chirper-zero t5 v18 addis6_cosmic_saffron_18 and addis_vosim_audible_18',
    'valsa3_frevo7_t1v19_copper_gendyn_29': 'alternating 3/4 and 7/8 Brecker/Canterbury doubled pifano + wooden clar + saffron_sax counterpoint across all 8 bars of valsa_3 and frevo_7 bars 4-7 answering chirper-zero t1 v19 angle5_bossa_triplet_19 and copper_gendyn_audible_19',
    'saffron_profile_13_coh10_29': '13-band spaced album-profile cohesion EQ tightening 38 Hz, 61-83 Hz, 133-182 Hz, 342-877 Hz, 1643 Hz, 2631 Hz, and 14792 Hz toward <= 0.11 dB live cohesion across 7 tracks with poly 100/100',
    'ecm7_frevo7_t3v20_shakti_life_30': 'alternating 7-meter (7/4 and 7/8) Shakti/Yaman doubled pifano + wooden clar + saffron_sax counterpoint across all 10 bars of ecm_7 and frevo_7 bars 0-3 answering chirper-zero t3 v20 shakti7_prism_duel_20 and silk_life_audible_20',
    'baiao_perc6_t5v19_addis_balafon_twin_30': 'Law-75 matched syncopated alternating 6/8 Ethio-Tezeta doubled pifano + wooden clar + saffron_sax twin across baiao_6 bars 0-7 and perc_baiao_6 bars 0-7 answering chirper-zero t5 v19 addis6_pocket_tangent_19 and addis_balafon_audible_19',
    'saffron_profile_4_coh09_30': '4-band spaced album-profile cohesion EQ tightening 37-44 Hz, 156 Hz, and 3601 Hz toward <= 0.10 dB live cohesion across 7 tracks with poly 100/100',
    'baiao_perc6_t3v21_shakti_lsys_twin_31': 'Law-75 matched swing-syncopated alternating 6/8 Shakti/Yaman doubled pifano + wooden clar + saffron_sax twin across baiao_6 bars 16-23 and perc_baiao_6 bars 16-23 answering chirper-zero t3 v21 shakti7_saffron_frevo_21 and silk_lsys_audible_21',
    'valsa3_frevo7_t5v20_addis_walk_31': 'swing-syncopated 4-bar rotating 3/4 and 7/8 Ethio-Tezeta doubled pifano + wooden clar + saffron_sax counterpoint across all 8 bars of valsa_3 and frevo_7 bars 4-7 answering chirper-zero t5 v20 addis6_cosmic_velvet_20 and addis_walk_audible_20',
    'saffron_profile_7_coh08_31': '7-band spaced album-profile cohesion EQ tightening 37 Hz, 133 Hz, 250 Hz, 468 Hz, 877 Hz, 2249 Hz, and 3078 Hz toward <= 0.10 dB live cohesion across 7 tracks with poly 100/100',
    'bossa_climax5_t3v22_shakti_walk_triplet_32': 'Law-75 matched 4-bar rotating syncopated 5/4 (3+2) Shakti/Yaman doubled pifano + wooden clar + saffron_sax triplet across bossa_5, piano_solo_5, and climax_5 bars 0-3 answering chirper-zero t3 v22 shakti7_saffron_detour_22 and silk_walk_audible_22',
    'ecm7_frevo7_t5v22_addis_lsys_32': '4-bar rotating 7-meter (7/4 and 7/8) Ethio-Tezeta doubled pifano + wooden clar + saffron_sax counterpoint across all 10 bars of ecm_7 and frevo_7 bars 0-3 answering chirper-zero t5 v22 addis6_tangent_valsa_22 and addis_lsys_audible_22',
    'saffron_profile_8_coh09_32': '8-band spaced album-profile cohesion EQ tightening 37-61 Hz, 133-182 Hz, 749 Hz, and 1643-2631 Hz toward <= 0.10 dB live cohesion across 7 tracks with poly 100/100',
    'baiao_perc6_t3v23_shakti_ca_twin_33': 'matched 4-bar rotating syncopated 6/8 Shakti/Yaman doubled pifano + wooden clar + saffron_sax twin across baiao_6 bars 0-7 and perc_baiao_6 bars 0-7 answering chirper-zero t3 v23 shakti7_saffron_groove_23 and silk_ca_audible_23',
    'valsa3_frevo7_t5v23_addis_markov_33': '4-bar rotating syncopated 3/4 and 7/8 Ethio-Tezeta doubled pifano + wooden clar + saffron_sax counterpoint across all 8 bars of valsa_3 and frevo_7 bars 4-7 answering chirper-zero t5 v23 addis6_prism_frevo_23 and markov_vibes_audible_23',
    'saffron_profile_8_coh08_33': '8-band spaced album-profile cohesion EQ tightening 61-97 Hz, 182 Hz, 468 Hz, 877 Hz, 4930 Hz, and 14792 Hz toward <= 0.10 dB live cohesion across 7 tracks with poly 100/100',
    'bossa_climax5_t3v24_shakti_markov_triplet_34': 'matched 4-bar rotating syncopated 5/4 (3+2) Shakti/Yaman pifano + wooden clar + saffron_sax triplet across bossa_5, piano_solo_5, and climax_5 bars 0-3 answering chirper-zero t3 v24 shakti7_baiao_hyper_24 and silk_markov_audible_24',
    'ecm7_frevo7_t5v24_addis_agogo_34': '4-bar rotating 7-meter (7/4 and 7/8) Ethio-Tezeta pifano + wooden clar + saffron_sax counterpoint across all 10 bars of ecm_7 and frevo_7 bars 0-3 answering chirper-zero t5 v24 addis6_tangent_burn_24 and ca_agogo_audible_24',
    'saffron_profile_7_coh06_34': '7-band spaced album-profile cohesion EQ tightening 44 Hz, 114 Hz, 250-292 Hz, 547-749 Hz, and 1026 Hz toward <= 0.08 dB live cohesion across 7 tracks with poly 100/100',
    'baiao_perc6_t3v25_shakti_vibes_twin_35': 'matched 4-bar rotating syncopated 6/8 Shakti/Yaman single pifano + wooden clar + saffron_sax twin across baiao_6 bars 16-23 and perc_baiao_6 bars 16-23 answering chirper-zero t3 v25 shakti7_bossa_climax_25 and silk_vibes',
    'valsa3_frevo7_t1v25_copper_machine_35': '4-bar rotating syncopated 3/4 and 7/8 Brecker/Canterbury wooden clar + saffron_sax + ks-harp counterpoint across all 8 bars of valsa_3 and frevo_7 bars 4-7 answering chirper-zero t1 v25 angle5_amber_markov_25 and copper_machine',
    'saffron_profile_8_coh06_35': '8-band spaced album-profile cohesion EQ tightening 37-61 Hz, 133 Hz, 292 Hz, 468-641 Hz, 3078 Hz, and 12643 Hz toward <= 0.07 dB live cohesion across 7 tracks with poly 100/100',
}
ON = dict.fromkeys(SWITCHES, True)

NN = ['C', 'Db', 'D', 'Eb', 'E', 'F', 'Gb', 'G', 'Ab', 'A', 'Bb', 'B']
def nm(m):
    return f"{NN[m % 12]}{m // 12 - 1}"

def chord_str(midis):
    return ','.join(nm(m) for m in sorted(set(midis)))

PC_MAP = {'C':0,'Db':1,'C#':1,'D':2,'Eb':3,'D#':3,'E':4,'F':5,'Gb':6,'F#':6,'G':7,'Ab':8,'G#':8,'A':9,'Bb':10,'B':11}

VOICINGS = {
    'maj9#11': ([4, 6, 11, 14],      [11, 14, 16, 18]),
    'm11':     ([3, 7, 10, 14, 17],  [10, 14, 15, 19]),
    'm69':     ([3, 7, 9, 14],       [9, 14, 15, 19]),
    'm7b5':    ([3, 6, 10, 14],      [10, 14, 15, 18]),
    '13sus':   ([5, 10, 14, 21],     [10, 14, 17, 21]),
    '13b9':    ([4, 9, 10, 13],      [10, 13, 16, 21]),
    '13#11':   ([4, 6, 10, 14, 21],  [10, 14, 16, 18]),
    '7alt':    ([4, 8, 10, 15],      [10, 15, 16, 20]),
}

def voice(rn, qual, alt=0, lo=54, hi=76):
    r = PC_MAP[rn]
    ivs = VOICINGS[qual][alt % 2]
    notes = [60 + r + iv for iv in ivs]
    while min(notes) < lo: notes = [x + 12 for x in notes]
    while max(notes) > hi: notes = [x - 12 for x in notes]
    return sorted(notes)

def bass_root(rn):
    # Warm acoustic/electric bass register E1-D#2 (28-39) for deep 41-78 Hz foundation!
    r = PC_MAP[rn]
    m = 24 + r
    while m < 28: m += 12
    while m > 39: m -= 12
    return m

# Harmonic progressions
PROG_DAWN = [
    ('E','maj9#11'), ('C#','m11'), ('A','maj9#11'), ('B','13sus'),
    ('E','maj9#11'), ('G#','m11'), ('F#','m11'),    ('B','13sus'),
]
PROG_BOSSA = [
    # Jobim-inspired descending chromatic bassline in E!
    ('E','maj9#11'), ('D#','m7b5'), ('D','m11'),    ('C#','7alt'),
    ('F#','m11'),    ('B','13b9'),  ('G#','m11'),   ('C#','7alt'),
    ('F#','m11'),    ('A','m69'),   ('G#','m11'),   ('G','13#11'),
    ('F#','m11'),    ('B','13sus'), ('E','maj9#11'),('B','13sus'),
]
PROG_SOLO_6 = PROG_BOSSA[:8] + [
    # Hermeto Pascoal / Coltrane minor-3rd chorinho modulation leap (E -> G -> Bb -> Db -> B13sus)!
    ('G','maj9#11'), ('C','13#11'), ('Bb','maj9#11'), ('Eb','13#11'),
    ('Db','maj9#11'),('F#','m11'),  ('B','13b9'),     ('B','13sus'),
]
PROG_BAIAO = [
    # Bright G Lydian 6/8 baião (24 bars = 3 x 8)
    ('G','maj9#11'), ('G','maj9#11'), ('E','m11'),    ('E','m11'),
    ('C','maj9#11'), ('D','13sus'),   ('B','m11'),    ('E','7alt'),
    ('A','m11'),     ('D','13#11'),   ('G','maj9#11'),('F#','m7b5'),
    ('B','13b9'),    ('E','m11'),     ('C','maj9#11'),('D','13sus'),
    ('G','maj9#11'), ('F','maj9#11'), ('E','m11'),    ('A','13#11'),
    ('C','maj9#11'), ('B','m11'),     ('A','m11'),    ('D','13sus'),
]
PROG_ECM = [
    # 7/4 luminous major-third Lydian cycles (directly quoting t2's M2b "Warm Angle"!)
    ('Bb','maj9#11'), ('G','maj9#11'), ('Eb','maj9#11'), ('C','maj9#11'), ('Ab','maj9#11'),
    ('E','maj9#11'),  ('C#','m11'),    ('A','maj9#11'),  ('F#','m11'),    ('B','13sus'),
]
PROG_PERC = [
    # First 12 bars modal E Dorian/Lydian percussion vamp, next 12 rising chromatic build!
    ('E','m11'), ('E','m11'), ('A','13#11'), ('A','13#11'),
    ('E','m11'), ('E','m11'), ('D','maj9#11'), ('C','maj9#11'),
    ('E','m11'), ('G','maj9#11'), ('A','13#11'), ('B','13sus'),
    ('A','maj9#11'), ('A','maj9#11'), ('Bb','maj9#11'), ('Bb','maj9#11'),
    ('B','maj9#11'), ('B','maj9#11'), ('C','maj9#11'),  ('C','maj9#11'),
    ('D','13#11'),   ('C#','7alt'),   ('F#','m11'),     ('B','13sus'),
]
PROG_TWILIGHT = [
    ('E','maj9#11'), ('A','m69'), ('G#','m11'), ('C#','m11'),
    ('F#','m11'),    ('B','13sus'),('E','maj9#11'),('E','maj9#11'),
]

SECS_SPEC = [
    ('dawn_5',       8,  5.0, PROG_DAWN),
    ('bossa_5',      16, 5.0, PROG_BOSSA),
    ('baiao_6',      24, 3.0, PROG_BAIAO),
    ('ecm_7',        10, 7.0, PROG_ECM),
    ('piano_solo_5', 16, 5.0, PROG_BOSSA),
    ('perc_baiao_6', 24, 3.0, PROG_PERC),
    ('climax_5',     16, 5.0, PROG_BOSSA),
    ('twilight_5',   8,  5.0, PROG_TWILIGHT),
]

PROG_VALSA = [
    # Romantic 3/4 Brazilian valsa/modinha modulating smoothly E Lydian -> G Lydian!
    ('E','maj9#11'), ('G#','7alt'),   ('C#','m11'),     ('F#','13#11'),
    ('A','maj9#11'), ('D','13#11'),   ('G','maj9#11'),  ('D','13sus'),
]
PROG_CLIMAX_V3 = [
    # Bars 0-7 in radiant E Lydian, then BAR 8 LIFTS UP A WHOLE STEP TO F# LYDIAN!
    ('E','maj9#11'),  ('D#','m7b5'),   ('D','m11'),      ('C#','7alt'),
    ('F#','m11'),     ('B','13b9'),    ('G#','m11'),     ('C#','7alt'),
    # Whole-step lift (+2 semitones: E -> F# Lydian!)
    ('G#','m11'),     ('B','m69'),     ('Bb','m11'),     ('A','13#11'),
    ('G#','m11'),     ('C#','13sus'),  ('F#','maj9#11'), ('B','13sus'),
]

PROG_FREVO_7 = [
    ('E','maj9#11'), ('G','13#11'), ('C','maj9#11'), ('B','13sus'),
    ('A','maj9#11'), ('F','maj9#11'), ('D','13#11'), ('B','13sus'),
]

def build_form():
    spec = [(nm_s, nb_s, bpb_s, (PROG_SOLO_6 if (nm_s == 'piano_solo_5' and ON['chorinho_reharm_solo_6']) else pr_s)) for nm_s, nb_s, bpb_s, pr_s in SECS_SPEC]
    if ON['valsa_modinha_3']:
        spec.insert(2, ('valsa_3', 8, 3.0, PROG_VALSA))
    if ON['frevo_chase_7_5']:
        idx = next(k for k, sc in enumerate(spec) if sc[0] == 'climax_5')
        spec.insert(idx, ('frevo_7', 8, 3.5, PROG_FREVO_7))
    secs, bars, t, bi = [], [], 0.0, 0
    for name, nbars, bpb, prog in spec:
        if name == 'climax_5' and ON['climax_fsharp_lift_3']:
            prog = PROG_CLIMAX_V3
        t0 = t
        for i in range(nbars):
            bars.append({'sec': name, 'i': i, 'nbars': nbars, 't0': t, 'bpb': bpb, 'ch': prog[i % len(prog)], 'bi': bi})
            t += bpb
            bi += 1
        secs.append({'name': name, 'nbars': nbars, 'bpb': bpb, 't0': t0, 't1': t})
    return secs, bars, t

def print_form():
    secs, bars, total = build_form()
    print(f"chirpers13-t4 'Saffron Rain' @ {BPM} bpm — {len(bars)} bars, {total:g} beats ({total * 60 / BPM:.2f} s)")
    for sc in secs:
        s0, s1 = sc['t0'] * 60 / BPM, sc['t1'] * 60 / BPM
        meter = '3/4' if sc['name'] == 'valsa_3' else {5.0: '5/4', 3.0: '6/8', 7.0: '7/4', 3.5: '7/8'}[sc['bpb']]
        print(f"  {sc['name']:14s} {sc['nbars']:2d} bars ({meter:3s})  {sc['t0']:5.1f}-{sc['t1']:5.1f}b  ({s0:5.1f}-{s1:5.1f}s)")

def compose():
    secs, bars, total_b = build_form()
    tr_names = [
        'samba', 'room', 'congas', 'bass', 'sub_pad',
        'nylon', 'cava', 'piano', 'marimba', 'whistle', 'flute', 'strings'
    ]
    if ON['sanfona_baiao_2']:
        tr_names.append('sanfona')
    if ON['valsa_modinha_3'] or ON['melodica_bandolim_baiao_3']:
        tr_names.append('bandolim')
    if ON['melodica_bandolim_baiao_3']:
        tr_names.append('melodica')
    if ON['red_earth_tuba_bridge_4']:
        tr_names.extend(['tuba', 'fhorn'])
    if ON['choro_pifano_clarinet_9'] or ON['climax_t7v4_aurora_9'] or ON['gismonti_choro_chase_10'] or ON['frevo_kemet_brass_11'] or ON['valsa3_hermeto_duet_12'] or ON['dawn5_t3v6_jobim_sax_13'] or ON['climax5_milton_shout_13'] or ON['baiao6_hermeto_chase_14'] or ON['bossaclimax_t3v7_silk_twin_15'] or ON['percbaiao6_t5v7_addis_chase_15'] or ON['valsa3_t7v7_modinha_sax_16'] or ON['frevo7_t1v8_unison_16'] or ON['pianosolo5_t7v8_nordic_horn_17'] or ON['twilight5_t3v8_yaman_sunset_17'] or ON['ecm7_t7v9_hardanger_reed_18'] or ON['baiao6_t5v9_ethio_fugato_18'] or ON['ecm7_t7v10_glass_break_19'] or ON['bossa_climax5_t3v10_konnakol_twin_19'] or ON['valsa3_t3v11_sitar_modinha_20'] or ON['bossa_climax5_t5v11_kemet_twin_20'] or ON['ecm7_t3v12_shakti_duel_21'] or ON['baiao_perc6_t1v12_lydian_twin_21'] or ON['baiao_perc6_t5v12_kemet_twin_22'] or ON['valsa3_t1v13_copper_modinha_22'] or ON['bossa_climax5_t7v13_aurora_triplet_23'] or ON['frevo7_t3v13_shakti_chase_23'] or ON['valsa3_t5v14_addis_modinha_24'] or ON['ecm7_t3v14_shakti_meridian_24'] or ON['bossa_climax5_t1v15_brecker_triplet_25'] or ON['frevo7_t5v15_addis_chase_25'] or ON['baiao_perc6_t3v16_shakti_glock_twin_26'] or ON['bossa_climax5_t1v16_copper_cello_triplet_26'] or ON['valsa3_t1v17_copper_plate_27'] or ON['ecm7_frevo7_t5v16_addis_krar_27'] or ON['baiao_perc6_t3v17_shakti_bell_twin_28'] or ON['bossa_climax5_t1v18_copper_bell_triplet_28'] or ON['baiao_perc6_t5v18_addis_vosim_twin_29'] or ON['valsa3_frevo7_t1v19_copper_gendyn_29'] or ON['ecm7_frevo7_t3v20_shakti_life_30'] or ON['baiao_perc6_t5v19_addis_balafon_twin_30'] or ON['baiao_perc6_t3v21_shakti_lsys_twin_31'] or ON['valsa3_frevo7_t5v20_addis_walk_31'] or ON['bossa_climax5_t3v22_shakti_walk_triplet_32'] or ON['ecm7_frevo7_t5v22_addis_lsys_32'] or ON['baiao_perc6_t3v23_shakti_ca_twin_33'] or ON['valsa3_frevo7_t5v23_addis_markov_33'] or ON['bossa_climax5_t3v24_shakti_markov_triplet_34'] or ON['ecm7_frevo7_t5v24_addis_agogo_34'] or ON['baiao_perc6_t3v25_shakti_vibes_twin_35'] or ON['valsa3_frevo7_t1v25_copper_machine_35']:
        tr_names.extend(['pifano', 'clar'])
    if ON['bossa5_getz_t1v6_12'] or ON['dawn5_t3v6_jobim_sax_13'] or ON['climax5_milton_shout_13'] or ON['baiao6_hermeto_chase_14'] or ON['ecm7_t7v6_nordic_sax_14'] or ON['bossaclimax_t3v7_silk_twin_15'] or ON['percbaiao6_t5v7_addis_chase_15'] or ON['valsa3_t7v7_modinha_sax_16'] or ON['frevo7_t1v8_unison_16'] or ON['pianosolo5_t7v8_nordic_horn_17'] or ON['twilight5_t3v8_yaman_sunset_17'] or ON['baiao6_t5v9_ethio_fugato_18'] or ON['ecm7_t7v10_glass_break_19'] or ON['bossa_climax5_t3v10_konnakol_twin_19'] or ON['bossa_climax5_t5v11_kemet_twin_20'] or ON['ecm7_t3v12_shakti_duel_21'] or ON['baiao_perc6_t1v12_lydian_twin_21'] or ON['baiao_perc6_t5v12_kemet_twin_22'] or ON['valsa3_t1v13_copper_modinha_22'] or ON['bossa_climax5_t7v13_aurora_triplet_23'] or ON['frevo7_t3v13_shakti_chase_23'] or ON['valsa3_t5v14_addis_modinha_24'] or ON['ecm7_t3v14_shakti_meridian_24'] or ON['bossa_climax5_t1v15_brecker_triplet_25'] or ON['frevo7_t5v15_addis_chase_25'] or ON['baiao_perc6_t3v16_shakti_glock_twin_26'] or ON['bossa_climax5_t1v16_copper_cello_triplet_26'] or ON['valsa3_t1v17_copper_plate_27'] or ON['ecm7_frevo7_t5v16_addis_krar_27'] or ON['baiao_perc6_t3v17_shakti_bell_twin_28'] or ON['bossa_climax5_t1v18_copper_bell_triplet_28'] or ON['baiao_perc6_t5v18_addis_vosim_twin_29'] or ON['valsa3_frevo7_t1v19_copper_gendyn_29'] or ON['ecm7_frevo7_t3v20_shakti_life_30'] or ON['baiao_perc6_t5v19_addis_balafon_twin_30'] or ON['baiao_perc6_t3v21_shakti_lsys_twin_31'] or ON['valsa3_frevo7_t5v20_addis_walk_31'] or ON['bossa_climax5_t3v22_shakti_walk_triplet_32'] or ON['ecm7_frevo7_t5v22_addis_lsys_32'] or ON['baiao_perc6_t3v23_shakti_ca_twin_33'] or ON['valsa3_frevo7_t5v23_addis_markov_33'] or ON['bossa_climax5_t3v24_shakti_markov_triplet_34'] or ON['ecm7_frevo7_t5v24_addis_agogo_34'] or ON['baiao_perc6_t3v25_shakti_vibes_twin_35'] or ON['valsa3_frevo7_t1v25_copper_machine_35']:
        tr_names.append('saffron_sax')
    if ON['ks_harp_modinha_4'] or ON['valsa3_frevo7_t1v25_copper_machine_35']:
        tr_names.append('harp')
    tracks = {k: [] for k in tr_names}

    def add(tr, at, ln, pitch, vel):
        v = max(0.05, min(0.98, round(vel, 3)))
        if at < 0 or ln <= 0:
            return
        tracks[tr].append({'at': round(at, 4), 'len': round(ln, 4), 'pitch': pitch, 'vel': v})

    # === 1. PERCUSSION: SAMBA-KIT + CONGAS + FEATHERED ROOM-KIT ===
    for b in bars:
        sec, i, t0, bpb = b['sec'], b['i'], b['t0'], b['bpb']

        if sec == 'dawn_5':
            # Whispering ganzá + soft pandeiro entering from bar 2
            if i >= 2:
                for p in range(10):
                    add('samba', t0 + p * 0.5, 0.18, 'gz', 0.34 if p % 2 == 0 else 0.24)
                add('samba', t0 + 0.0, 0.22, 'pt', 0.44)
                add('samba', t0 + 2.5, 0.22, 'pd', 0.38)
                add('samba', t0 + 4.0, 0.22, 'pt', 0.42)
            if i == 7:
                add('samba', t0 + 3.5, 0.20, 'tm', 0.52)
                add('samba', t0 + 4.0, 0.20, 'tm', 0.56)
                add('samba', t0 + 4.5, 0.20, 'sm', 0.62)

        elif sec in ('bossa_5', 'piano_solo_5', 'climax_5'):
            # Buoyant 5/4 (3+2) Brazilian samba-jazz groove!
            is_clim = (sec == 'climax_5')
            is_solo = (sec == 'piano_solo_5')
            drv = 1.08 if is_clim else (1.03 if (is_solo and i >= 8) else 0.94)

            if i in (0, 8):
                add('room', t0, 0.45, 'c' if i == 0 else 'sp', 0.60 * drv)

            # Authentic Brazilian ganzá 16th balanço (accents on +0.25/+0.75 off-sixteenths, whisper on grid!)
            for bt in range(5):
                add('samba', t0 + bt + 0.00, 0.12, 'gz', 0.24 * drv)
                add('samba', t0 + bt + 0.25, 0.14, 'gz', 0.48 * drv)
                add('samba', t0 + bt + 0.75, 0.14, 'gz', 0.54 * drv)
            # Surdo breathing 5/4 Brazilian anticipation (1, 1.75 pickup -> 2.75 -> 4.25!)
            add('samba', t0 + 0.0,  0.28, 'sm', (0.80 if ON['saffron_poly100_flat18_12'] else 0.62) * drv)
            add('samba', t0 + 1.75, 0.36, 'sd', 0.78 * drv)
            add('samba', t0 + 3.25, 0.28, 'sm', 0.60 * drv)
            add('samba', t0 + 4.25, 0.36, 'sd', 0.74 * drv)
            # Partido-alto 5/4 tamborim + pandeiro off-16th syncopation!
            tm_pos = [0.25, 1.25, 2.25, 2.75, 3.75, 4.75] if i % 2 == 0 else [0.75, 1.5, 2.25, 3.25, 4.25, 4.75]
            for tp in tm_pos:
                add('samba', t0 + tp, 0.16, 'tm' if (is_clim or (is_solo and i >= 8)) else 'pd', 0.62 * drv)
            add('samba', t0 + 0.75, 0.20, 'pt', 0.56 * drv)
            add('samba', t0 + 3.75, 0.20, 'pt', 0.54 * drv)

            # Feathered acoustic room-kit: silky samba-jazz ride with 16th skip-beats + bossa clave!
            for rp, piece, vv in ([(0.0,'rd',0.58),(0.75,'rds',0.52),(1.5,'rd',0.54),(2.25,'rds',0.48),(2.75,'rd',0.56),(3.75,'rds',0.50),(4.5,'rds',0.46)]):
                add('room', t0 + rp, 0.26, piece, vv * drv)
            # Bossa-in-5 sidestick clave on authentic Brazilian off-16ths!
            ss_pos = [0.75, 1.75, 3.25, 4.25] if i % 2 == 0 else [0.75, 2.25, 3.75]
            for sp in ss_pos:
                add('room', t0 + sp, 0.18, 'rs' if (is_clim and sp in (1.75, 2.25)) else 'ss', 0.72 * drv)
            # Syncopated Brazilian samba-jazz kick locking surdo anticipations!
            for kp in ([0.0, 0.75, 2.25, 3.75] if i % 2 == 0 else [0.0, 1.75, 2.75, 4.25]):
                add('room', t0 + kp, 0.24, 'k', (0.74 if kp == 0.0 else 0.68) * drv)
            # Musical acoustic tom/snare turnaround every 4 bars
            if i % 4 == 3:
                add('room', t0 + 4.0,  0.18, 't1', 0.60 * drv)
                add('room', t0 + 4.25, 0.18, 't2', 0.64 * drv)
                add('room', t0 + 4.5,  0.18, 's',  0.66 * drv)
                add('room', t0 + 4.75, 0.18, 't3', 0.68 * drv)

            # Warm congas off-16th Brazilian counter-pulse
            add('congas', t0 + 0.25, 0.22, 'o',  0.54 * drv)
            add('congas', t0 + 1.25, 0.20, 'sl', 0.60 * drv)
            add('congas', t0 + 2.75, 0.22, 'lo', 0.58 * drv)
            add('congas', t0 + 3.75, 0.20, 'bh' if i % 2 == 0 else 'sl', 0.56 * drv)

        elif sec in ('baiao_6', 'perc_baiao_6'):
            # Joyous 6/8 (3.0 beats = 6 eighth-notes) Brazilian baião / afro-samba flipping 3+3 vs 2+2+2 hemiola!
            is_perc = (sec == 'perc_baiao_6')
            if ON['baiao_pandeiro_break_7'] and is_perc and 4 <= i <= 7:
                # THRILLING RIO CARNAVAL NAKED PANDEIRO + SURDO + TAMBORIM + CONGA CALL-AND-RESPONSE BREAKDOWN!
                if i % 2 == 0:
                    p_ev = [(0.0,'sd',0.95),(0.5,'pd',0.76),(0.75,'pd',0.66),(1.0,'tm',0.76),(1.5,'sd',0.78),(2.0,'pd',0.78),(2.5,'tm',0.80)] if ON['baiao_surdo_poly_8'] else [(0.0,'sd',0.86),(0.5,'pd',0.82),(0.75,'pd',0.74),(1.0,'tm',0.84),(1.5,'sd',0.88),(2.0,'pd',0.84),(2.5,'tm',0.86)]
                    for dt, pc, vv in p_ev:
                        add('samba', t0 + dt, 0.16, pc, vv)
                    add('congas', t0 + 1.25, 0.18, 'sl', 0.78)
                    add('congas', t0 + 2.25, 0.18, 'o',  0.76)
                else:
                    p_ev2 = [(0.0,'sd',0.94),(0.25,'tm',0.70),(0.75,'pd',0.74),(1.25,'pd',0.74),(1.5,'tm',0.78),(2.0,'sd',0.82),(2.5,'tm',0.82),(2.75,'tm',0.76)] if ON['baiao_surdo_poly_8'] else [(0.0,'pd',0.80),(0.25,'tm',0.78),(0.75,'sd',0.84),(1.25,'pd',0.82),(1.5,'tm',0.86),(2.0,'sd',0.90),(2.5,'tm',0.88),(2.75,'tm',0.84)]
                    for dt, pc, vv in p_ev2:
                        add('samba', t0 + dt, 0.16, pc, vv)
                    add('congas', t0 + 0.5,  0.18, 'o',  0.78)
                    add('congas', t0 + 1.75, 0.18, 'sl', 0.82)
                    if i == 7:
                        for dt, pc, vv in [(1.5,'t1',0.76),(2.0,'t2',0.82),(2.5,'t3',0.88)]:
                            add('room', t0 + dt, 0.16, pc, vv)
                continue
            if is_perc and ON['sanfona_baiao_2'] and i in (22, 23):
                # THRILLING BATUCADA-TO-SILENCE BAND-STOP BREAK LAUNCHING INTO CLIMAX_5!
                if i == 22:
                    add('room',  t0 + 0.0, 0.50, 'c',  0.86)
                    add('room',  t0 + 0.0, 0.24, 'k',  0.88)
                    add('samba', t0 + 0.0, 0.32, 'sd', 0.95 if ON['saffron_poly_100_10'] else 0.88)
                    add('samba', t0 + 0.0, 0.16, 'tm', 0.84)
                    # Dead space 0.5..1.5, then naked tamborim + surdo + conga call!
                    for dt, pc, vv in [(1.5,'tm',0.80),(1.75,'tm',0.76),(2.0,'tm',0.82),(2.5,'sd',0.86),(2.75,'tm',0.84)]:
                        add('samba', t0 + dt, 0.16, pc, vv)
                    add('congas', t0 + 1.5, 0.20, 'sl', 0.76)
                    add('congas', t0 + 2.25, 0.20, 'o', 0.74)
                else:
                    # Bar 23 explosive batucada tom/tamborim/surdo crescendo into climax_5!
                    for dt, pc, vv in [(0.0,'tm',0.82),(0.25,'tm',0.78),(0.5,'sm',0.82),(0.75,'tm',0.84),
                                       (1.0,'sd',0.86),(1.25,'tm',0.84),(1.5,'tm',0.88),(1.75,'tm',0.86),
                                       (2.0,'sd',0.90),(2.25,'tm',0.88),(2.5,'sd',0.92),(2.75,'tm',0.90)]:
                        add('samba', t0 + dt, 0.15, pc, vv)
                    for dt, pc, vv in [(1.5,'t1',0.76),(1.75,'t2',0.80),(2.0,'s',0.84),(2.25,'t2',0.82),(2.5,'t3',0.86),(2.75,'s',0.90)]:
                        add('room', t0 + dt, 0.16, pc, vv)
                    add('congas', t0 + 0.5, 0.18, 'sl', 0.80)
                    add('congas', t0 + 1.5, 0.18, 'lo', 0.82)
                    add('congas', t0 + 2.5, 0.18, 'sl', 0.86)
                continue
            if not is_perc and ON['ks_harp_modinha_4'] and 12 <= i <= 15:
                # NAKED 4-BAR RIO RODA-DE-CHORO BREAKDOWN: room-kit drops out -> bare pandeiro + tamborim + congas!
                add('samba', t0 + 0.0,  0.18, 'pd', 0.72)
                add('samba', t0 + 0.75, 0.14, 'gz', 0.68)
                add('samba', t0 + 1.5,  0.18, 'pd', 0.74)
                add('samba', t0 + 2.25, 0.14, 'tm', 0.70 if i % 2 == 0 else 0.56)
                add('samba', t0 + 2.75, 0.14, 'gz', 0.72)
                add('congas', t0 + 0.5,  0.20, 'o',  0.66)
                add('congas', t0 + 1.25, 0.18, 'sl', 0.72)
                add('congas', t0 + 2.5,  0.20, 'lo', 0.68)
                if i == 15:
                    for dt, pc, vv in [(1.5,'t1',0.70),(1.75,'t2',0.74),(2.0,'s',0.78),(2.5,'t3',0.82),(2.75,'s',0.86)]:
                        add('room', t0 + dt, 0.15, pc, vv)
                continue
            hemiola = (i % 4 in (2, 3))  # 2+2+2 hemiola on bars 2-3 of each 4-bar phrase!
            if i in (0, 8, 12, 16):
                add('room', t0, 0.40, 'sp' if i != 0 else 'c', 0.64)

            # Surdo & baião kick!
            if not hemiola:
                add('samba', t0 + 0.0,  0.30, 'sd', 0.82)
                add('samba', t0 + 0.75, 0.20, 'sm', 0.66)
                add('samba', t0 + 1.5,  0.30, 'sd', 0.78)
                add('samba', t0 + 2.5,  0.22, 'sm', 0.68)
                add('room',  t0 + 0.0,  0.22, 'k',  0.78)
                add('room',  t0 + 1.5,  0.22, 'k',  0.72)
            else:
                # 2+2+2 hemiola! (0.0, 1.0, 2.0)
                for p in (0.0, 1.0, 2.0):
                    add('samba', t0 + p, 0.28, 'sd' if p != 1.0 else 'sm', 0.80)
                    add('room',  t0 + p, 0.22, 'k', 0.74)

            # Tamborim + pandeiro + ganzá interlocking with Brazilian off-16th balanço!
            for bt in range(3):
                add('samba', t0 + bt + 0.00, 0.12, 'gz', 0.28)
                add('samba', t0 + bt + 0.25, 0.14, 'gz', 0.48)
                add('samba', t0 + bt + 0.75, 0.14, 'gz', 0.54)
            tm6 = [0.25, 0.75, 1.75, 2.25, 2.75] if not hemiola else [0.25, 1.25, 1.75, 2.25]
            for tp in tm6:
                add('samba', t0 + tp, 0.15, 'tm', 0.68 if is_perc else 0.60)
            add('samba', t0 + 0.5, 0.18, 'pd', 0.52)
            add('samba', t0 + 2.0, 0.18, 'pt', 0.56)

            # Ride + snappy sidestick/snare + tom conversation in perc_baiao_6 bars 8-11!
            for s8 in range(6):
                if s8 in (0, 2, 3, 5):
                    add('room', t0 + s8 * 0.5, 0.22, 'rd' if s8 in (0, 3) else 'rds', 0.64 if s8 in (0, 3) else 0.46)
            add('room', t0 + (1.25 if not hemiola else 0.75), 0.18, 'rs' if is_perc else 'ss', 0.72)
            add('room', t0 + 2.75, 0.16, 'ss', 0.62)
            if is_perc and 8 <= i <= 11:
                # Singing melodic tom solo trading with congas!
                add('room', t0 + 0.5,  0.20, 't1', 0.72)
                add('room', t0 + 1.25, 0.20, 't2', 0.74)
                add('room', t0 + 2.0,  0.20, 't1' if i % 2 == 0 else 't3', 0.76)
                add('room', t0 + 2.5,  0.20, 't2', 0.74)
            elif i % 4 == 3:
                add('room', t0 + 2.0,  0.16, 't1', 0.64)
                add('room', t0 + 2.25, 0.16, 't2', 0.66)
                add('room', t0 + 2.5,  0.16, 't3', 0.68)

            # Congas baião tumbao
            add('congas', t0 + 0.5,  0.20, 'sl', 0.64)
            add('congas', t0 + 1.25, 0.20, 'o',  0.58)
            add('congas', t0 + 2.0,  0.20, 'lo', 0.62)
            add('congas', t0 + 2.5,  0.18, 'bh' if i % 2 == 0 else 'bl', 0.56)

        elif sec == 'frevo_7':
            # BLISTERING 7/8 (2+2+3 = 0, 1, 2..3.5) RECIFE FREVO-SAMBA STREET CHASE!
            if i == 7:
                add('room',  t0 + 0.0, 0.55, 'c',  0.88)
                add('room',  t0 + 0.0, 0.24, 'k',  0.90)
                add('samba', t0 + 0.0, 0.30, 'sd', 0.90)
                add('samba', t0 + 0.0, 0.16, 'tm', 0.86)
                for dt, pc, vv in [(1.5,'tm',0.82),(1.75,'tm',0.80),(2.0,'sd',0.86),(2.25,'tm',0.84),(2.5,'sd',0.88),(2.75,'tm',0.88),(3.0,'sd',0.92),(3.25,'tm',0.90)]:
                    add('samba', t0 + dt, 0.14, pc, vv)
                for dt, pc, vv in [(2.0,'t1',0.78),(2.5,'t2',0.82),(3.0,'t3',0.86),(3.25,'s',0.90)]:
                    add('room', t0 + dt, 0.15, pc, vv)
                continue
            if i in (4, 5):
                # SPARSE RECIFE CALL-AND-RESPONSE BREAK: hollow surdo pulse + open air before the bar-6 eruption!
                add('samba', t0 + 0.0, 0.30, 'sd', 0.84)
                add('samba', t0 + 2.0, 0.25, 'sm', 0.72)
                continue
            if i in (0, 6):
                add('room', t0, 0.45, 'c', 0.82)
            for dt, pc, vv in [(0.0,'sd',0.84),(0.25,'tm',0.76),(0.5,'tm',0.78),(1.0,'sm',0.74),(1.25,'tm',0.76),(1.5,'tm',0.80),(2.0,'sd',0.86),(2.25,'tm',0.78),(2.5,'tm',0.80),(2.75,'tm',0.84),(3.0,'tm',0.82),(3.25,'tm',0.80)]:
                add('samba', t0 + dt, 0.16, pc, vv)
            for dt, vv in [(0.0,0.72),(0.5,0.58),(1.0,0.70),(1.5,0.60),(2.0,0.74),(2.5,0.62),(3.0,0.72)]:
                add('samba', t0 + dt, 0.14, 'pd' if dt in (0.0, 1.0, 2.0, 3.0) else 'gz', vv)
            for kp in (0.0, 1.0, 2.0, 3.0):
                add('room', t0 + kp, 0.20, 'k', 0.84 if kp in (0.0, 2.0) else 0.74)
            add('room', t0 + 1.0, 0.16, 'rs', 0.82)
            add('room', t0 + 2.5, 0.16, 's',  0.84)
            add('congas', t0 + 0.5, 0.18, 'sl', 0.76)
            add('congas', t0 + 1.5, 0.18, 'o',  0.72)
            add('congas', t0 + 2.75, 0.18, 'sl', 0.78)

        elif sec == 'ecm_7':
            # Whispering ECM 7/4 breath: feathered ride swells + delicate pandeiro/sidestick
            if ON['cloud_ecm_halo_5'] and i < 6:
                # PURE CHAMBER ECM HUSH: drums drop out completely for bars 0-5 while cloud-harp raindrop shimmer floats in open 7/4 air!
                if i == 0:
                    add('room', t0, 0.85, 'c', 0.42)
                continue
            if i == 0:
                add('room', t0, 0.70, 'sp', 0.44)
            for bt in (0.0, 2.0, 4.0, 5.5):
                add('room', t0 + bt, 0.45, 'rd' if bt in (0.0, 4.0) else 'rds', 0.44 if bt in (0.0, 4.0) else 0.34)
            add('room', t0 + 0.0, 0.30, 'k',  0.48)
            add('room', t0 + 4.0, 0.22, 'ss', 0.46)
            add('samba', t0 + 1.5, 0.25, 'pd', 0.34)
            add('samba', t0 + 5.0, 0.25, 'pt', 0.36)
            if i == 9:
                add('room', t0 + 5.5, 0.22, 't1', 0.46)
                add('room', t0 + 6.0, 0.22, 't2', 0.52)
                add('room', t0 + 6.5, 0.22, 's',  0.56)

        elif sec == 'twilight_5':
            fade = max(0.32, 0.78 - i * 0.08)
            if i < 6:
                for s8 in (0, 2, 4, 6, 8):
                    add('samba', t0 + s8 * 0.5, 0.20, 'gz', 0.40 * fade)
                add('samba', t0 + 0.0, 0.30, 'sm', 0.52 * fade)
                add('samba', t0 + 2.5, 0.35, 'sd', 0.56 * fade)
                add('room',  t0 + 0.0, 0.40, 'rds', 0.46 * fade)
                add('room',  t0 + 3.0, 0.22, 'ss',  0.48 * fade)
            elif i == 6:
                add('samba', t0 + 0.0, 0.35, 'pd', 0.34)
                add('room',  t0 + 0.0, 0.60, 'rds', 0.36)

    # === 2. BASS (bass-di + warm pure sub pillow on downbeats) ===
    for b in bars:
        sec, i, t0, bpb, (rn, qual) = b['sec'], b['i'], b['t0'], b['bpb'], b['ch']
        r = bass_root(rn)
        fifth = r + 7
        octv = r + 12
        third = r + (4 if qual in ('maj9#11', '13#11', '13b9', '7alt') else 3)
        flat7 = r + (11 if qual == 'maj9#11' else 10)

        if sec == 'dawn_5':
            if i >= 4:
                add('bass', t0 + 0.0, 2.2, nm(r), 0.68)
                add('bass', t0 + 3.0, 1.6, nm(fifth), 0.62)
                add('sub_pad', t0 + 0.0, 4.5, nm(r), 0.54)

        elif sec in ('bossa_5', 'piano_solo_5', 'climax_5'):
            # Authentic Brazilian 5/4 bossa-samba bass (root -> anticipated fifth -> melodic walk!)
            vel = 0.84 if sec == 'climax_5' else 0.78
            add('sub_pad', t0 + 0.0, 2.6, nm(r), 0.68 if sec == 'climax_5' else 0.62)
            add('sub_pad', t0 + 3.0, 1.9, nm(r), 0.60)
            if i % 2 == 0:
                pat = [(0.0, r, 0.70), (0.75, fifth, 0.90), (1.75, r, 0.90), (2.75, octv, 0.50), (3.25, fifth, 0.90), (4.25, flat7, 0.65)]
            else:
                pat = [(0.0, r, 0.70), (1.25, third, 0.55), (1.75, fifth, 0.95), (2.75, r, 0.95), (3.75, fifth, 0.50), (4.25, third, 0.65)]
            for dt, m, ln in pat:
                add('bass', t0 + dt, ln, nm(m), vel if dt == 0.0 else vel - 0.08)

        elif sec == 'valsa_3':
            # Intimate acoustic bass anchoring beat 1 of the 3/4 Brazilian valsa/modinha!
            add('sub_pad', t0 + 0.0, 2.7, nm(r), 0.50)
            add('bass', t0 + 0.0, 1.8, nm(r), 0.72)
            add('bass', t0 + 2.0, 0.8, nm(fifth if i % 2 == 0 else third), 0.64)

        elif sec in ('baiao_6', 'perc_baiao_6'):
            if sec == 'perc_baiao_6' and ON['sanfona_baiao_2'] and i in (22, 23):
                if i == 22:
                    add('bass', t0 + 0.0, 0.70, nm(r), 0.88)
                    add('sub_pad', t0 + 0.0, 0.80, nm(r), 0.74)
                else:
                    # Pickup bass walk on last 3 eighths into E!
                    add('bass', t0 + 1.5, 0.45, nm(r), 0.82)
                    add('bass', t0 + 2.0, 0.45, nm(r + 2), 0.84)
                    add('bass', t0 + 2.5, 0.48, nm(r + 5), 0.88)
                continue
            if sec == 'baiao_6' and ON['ks_harp_modinha_4'] and 12 <= i <= 15:
                # Bare roda-de-choro breakdown: acoustic bass rests until bar-15 pickup!
                if i == 15:
                    add('bass', t0 + 2.0, 0.45, nm(r), 0.78)
                    add('bass', t0 + 2.5, 0.48, nm(fifth), 0.84)
                continue
            # Bouncy 6/8 baião bass locking surdo/hemiola!
            hemiola = (i % 4 in (2, 3))
            add('sub_pad', t0 + 0.0, 2.8, nm(r), 0.66)
            if sec == 'perc_baiao_6' and ON['red_earth_tuba_bridge_4']:
                # ROARING BAHIA-FREVO / AFRO-BRASIL TUBA (answering t5 "Red Earth Brass" M5b!)
                if not hemiola:
                    tpat = [(0.0, r, 0.65), (0.75, fifth, 0.55), (1.5, r, 0.65), (2.25, octv if i % 2 == 0 else flat7, 0.55)]
                else:
                    tpat = [(0.0, r, 0.75), (1.0, fifth, 0.75), (2.0, octv, 0.75)]
                for dt, m, ln in tpat:
                    add('tuba', t0 + dt, ln, nm(m), 0.84 if dt == 0.0 else 0.76)
            if not hemiola:
                pat = [(0.0, r, 0.65), (0.75, fifth, 0.65), (1.5, r, 0.60), (2.25, octv if i % 2 == 0 else flat7, 0.65)]
            else:
                pat = [(0.0, r, 0.80), (1.0, fifth, 0.80), (2.0, third if i % 2 == 0 else octv, 0.85)]
            for dt, m, ln in pat:
                add('bass', t0 + dt, ln, nm(m), 0.80 if dt == 0.0 else 0.72)

        elif sec == 'frevo_7':
            if i == 7:
                add('bass', t0 + 0.0, 0.75, nm(r), 0.88)
                add('sub_pad', t0 + 0.0, 0.80, nm(r), 0.76)
                if ON['red_earth_tuba_bridge_4']:
                    add('tuba', t0 + 0.0, 0.80, nm(r), 0.88)
                continue
            add('sub_pad', t0 + 0.0, 3.2, nm(r), 0.70)
            for dt, m, ln in [(0.0, r, 0.65), (1.0, fifth, 0.65), (2.0, r, 0.65), (2.75, octv if i % 2 == 0 else flat7, 0.65)]:
                add('bass', t0 + dt, ln, nm(m), 0.84 if dt in (0.0, 2.0) else 0.76)
                if ON['red_earth_tuba_bridge_4']:
                    add('tuba', t0 + dt, ln, nm(m), 0.84 if dt in (0.0, 2.0) else 0.76)

        elif sec == 'ecm_7':
            # Deep spacious ECM pedal roots + lyrical fifths
            add('sub_pad', t0 + 0.0, 6.5, nm(r), 0.58)
            add('bass', t0 + 0.0, 3.6, nm(r), 0.72)
            add('bass', t0 + 4.0, 2.6, nm(fifth if i % 2 == 0 else octv), 0.66)

        elif sec == 'twilight_5':
            fade = max(0.45, 0.74 - i * 0.05)
            if i < 6:
                add('bass', t0 + 0.0, 2.6, nm(r), fade)
                add('bass', t0 + 3.0, 1.7, nm(fifth), fade - 0.08)
                add('sub_pad', t0 + 0.0, 4.5, nm(r), 0.54 * fade)
            if ON['red_earth_tuba_bridge_4'] and i in (0, 1, 2, 3):
                # Warm 5/4 (3+2) M5b ("Red Earth Tuba") foreshadowing right before t5 launches!
                for dt, m, ln, vv in [(0.0, r, 1.1, 0.72), (1.5, fifth, 0.9, 0.66), (3.0, flat7 if i % 2 == 0 else third, 0.9, 0.68), (4.0, r, 0.85, 0.64)]:
                    add('tuba', t0 + dt, ln, nm(m), vv * (1.0 - 0.08 * i))
            elif i == 6:
                add('bass', t0 + 0.0, 8.5, nm(r), 0.60)
                add('sub_pad', t0 + 0.0, 8.5, nm(r), 0.52)

    # === 3. STRINGS/PLUCKS/KEYS: KS-NYLON + CAVAQUINHO + PIANO-RECORDED + MODAL-MARIMBA + MELLOTRON-STRINGS ===
    for b in bars:
        sec, i, t0, bpb, (rn, qual) = b['sec'], b['i'], b['t0'], b['bpb'], b['ch']
        vA = voice(rn, qual, alt=i % 2, lo=52, hi=74)
        vB = voice(rn, qual, alt=(i + 1) % 2, lo=55, hi=77)
        cA, cB = chord_str(vA), chord_str(vB)
        top3 = chord_str([x + (12 if x < 62 else 0) for x in vB[-3:]])

        if sec == 'dawn_5':
            # Sunlit solo fingerpicked ks-nylon bossa in 5/4 + gentle piano pearls from bar 4!
            if ON['twilight5_t3v8_yaman_sunset_17'] and 4 <= i <= 7:
                # Law-75 matched 4-bar bookend twin with twilight_5 bars 0-3 (answering chirper-zero's t3 v8 yaman_jor_turn_8!)
                j_tw = i - 4
                m0 = vB[j_tw % len(vB)]
                lo = m0 if m0 >= 62 else m0 + 12
                add('saffron_sax', t0 + 0.5, 2.2, nm(lo), 0.50)
                add('pifano',      t0 + 2.5, 1.8, nm(lo + 12 if lo < 74 else lo), 0.58)
                if j_tw % 2 == 0:
                    add('clar',    t0 + 1.5, 2.0, nm(vA[1]), 0.52)
            if ON['ks_harp_modinha_4']:
                hp_p = sorted(set([x for x in vA] + [x + 12 for x in vB]))
                for j, dt in enumerate((0.5, 1.5, 2.5, 3.75)):
                    add('harp', t0 + dt, 1.8, nm(hp_p[(j + i) % len(hp_p)]), 0.64 if j in (0, 2) else 0.52)
            arp = [vA[0], vA[1], vA[2], vA[3], vB[-1]]
            for dt, m in [(0.0, arp[0]), (0.5, arp[1]), (1.0, arp[2]), (1.5, arp[3]),
                          (2.25, arp[4]), (3.0, arp[1]), (3.5, arp[2]), (4.25, arp[3])]:
                add('nylon', t0 + dt, 1.1, nm(m), 0.74 if dt in (0.0, 2.25) else 0.62)
            add('nylon', t0 + 0.0,  1.6, cA, 0.58)
            if ON['dawn5_t3v6_jobim_sax_13'] and 4 <= i <= 7:
                # Intimate Stan-Getz/Jobim morning duet answering chirper-zero's lifted t3 v6 coda_4 & Raag Yaman #4!
                ms = vB[-1] if vB[-1] >= 62 else vB[-1] + 12
                add('saffron_sax', t0 + 0.5,  1.8, nm(ms), 0.72)
                add('pifano',      t0 + 2.5,  1.8, nm(ms + 12 + (1 if i % 2 == 0 else -2)), 0.80)
            add('nylon', t0 + 3.0,  1.5, cB, 0.54)
            if i >= 4:
                add('piano', t0 + 0.0,  2.8, cA, 0.58)
                add('piano', t0 + 3.0,  1.8, nm(vB[-1] + 12), 0.62)
                add('piano', t0 + 4.0,  1.0, nm(vA[-2] + 12), 0.56)

        elif sec in ('bossa_5', 'climax_5'):
            is_clim = (sec == 'climax_5')
            # Authentic syncopated nylon-guitar bossa comping in 5/4!
            add('nylon', t0 + 0.0,  0.9, cA, 0.72)
            add('nylon', t0 + 1.0,  0.7, cB, 0.62)
            add('nylon', t0 + 2.25, 0.9, cA, 0.68)
            add('nylon', t0 + 3.5,  0.8, cB, 0.66)
            add('nylon', t0 + 4.5,  0.45, cA, 0.60)
            # Warm concert grand piano voicing & lyrical right-hand answers
            add('piano', t0 + 0.0,  2.4, cA, 0.70 if is_clim else 0.62)
            add('piano', t0 + 2.5,  2.2, cB, 0.66 if is_clim else 0.58)
            if i % 2 == 1:
                add('piano', t0 + 3.5, 0.7, nm(vB[-1] + 12), 0.66)
                add('piano', t0 + 4.25, 0.7, nm(vA[-1] + 12), 0.62)
            # Cavaquinho + marimba + mellotron-strings join in climax_5 (and subtle marimba in bossa_5 A2)!
            if is_clim or i >= 8:
                for j, dt in enumerate((0.5, 1.5, 2.75, 3.75, 4.5)):
                    add('marimba', t0 + dt, 0.65, nm(vB[j % len(vB)] + 12), 0.64 if is_clim else 0.52)
            if ON['pianosolo5_t7v8_nordic_horn_17'] and 8 <= i <= 11:
                # Law-75 matched 4-bar triplet across bossa_5, piano_solo_5, and climax_5 bars 8-11: ECM Nordic-Brazilian saffron_sax + pifano + horn chorale answering t7 v8!
                m0 = vB[i % len(vB)]
                lo = m0 if m0 >= 62 else m0 + 12
                add('saffron_sax', t0 + 0.0, 2.2, nm(lo), 0.78)
                add('saffron_sax', t0 + 2.5, 2.0, nm(lo + 2), 0.74)
                add('pifano',      t0 + 1.5, 1.8, nm(lo + 12 if lo < 74 else lo), 0.88)
                if ON['red_earth_tuba_bridge_4']:
                    add('fhorn',   t0 + 0.0, 3.0, nm(vA[1]), 0.62)
            if ON['bossa_climax5_t3v24_shakti_markov_triplet_34'] and 0 <= i <= 3:
                # Matched 4-bar rotating syncopated 5/4 (3+2) Shakti/Yaman triplet across bossa_5, piano_solo_5, and climax_5 bars 0-3 answering chirper-zero's t3 v24 shakti7_baiao_hyper_24.
                pats = [[(0.25, 1.00), (1.75, 1.00), (3.25, 1.10)], [(0.75, 1.00), (2.25, 1.00), (3.75, 0.95)], [(0.33, 1.00), (1.83, 1.00), (3.33, 1.10)], [(0.67, 1.00), (2.17, 1.00), (3.67, 1.00)]]
                for j, (dt, ln) in enumerate(pats[i % 4]):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('pifano',      t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.68)
                    add('clar',        t0 + dt, ln, nm(lo), 0.78)
                    add('saffron_sax', t0 + dt, ln, nm(lo - 12 if lo >= 70 else lo), 0.74)
            if ON['bossa_climax5_t3v22_shakti_walk_triplet_32'] and 0 <= i <= 3:
                # Law-75 matched 4-bar rotating syncopated 5/4 (3+2) Shakti/Yaman triplet across bossa_5, piano_solo_5, and climax_5 bars 0-3 answering chirper-zero's t3 v22 shakti7_saffron_detour_22.
                pats = [[(0.25, 1.05), (1.75, 1.05), (3.25, 1.15)], [(0.75, 1.05), (2.25, 1.05), (3.75, 1.00)], [(0.33, 1.05), (1.83, 1.05), (3.33, 1.15)], [(0.67, 1.05), (2.17, 1.05), (3.67, 1.05)]]
                for j, (dt, ln) in enumerate(pats[i % 4]):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('pifano',      t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.62)
                    add('pifano',      t0 + dt, ln, nm(lo), 0.56)
                    add('clar',        t0 + dt, ln, nm(lo), 0.72)
                    add('saffron_sax', t0 + dt, ln, nm(lo - 12 if lo >= 70 else lo), 0.74)
            if ON['bossa_climax5_t1v18_copper_bell_triplet_28'] and 0 <= i <= 3:
                # Law-75 matched alternating 5/4 (3+2) Brecker/Canterbury triplet across bossa_5, piano_solo_5, and climax_5 bars 0-3 answering chirper-zero's t1 v18 angle5_prism_valsa_18.
                pat = [(0.5, 1.20), (2.0, 1.20), (3.5, 1.25)] if i % 2 == 0 else [(0.0, 1.25), (1.75, 1.15), (3.25, 1.35)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('pifano',      t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.78)
                    add('pifano',      t0 + dt, ln, nm(lo), 0.72)
                    add('clar',        t0 + dt, ln, nm(lo), 0.70)
                    add('saffron_sax', t0 + dt, ln, nm(lo), 0.66)
            if ON['bossa_climax5_t1v16_copper_cello_triplet_26'] and 8 <= i <= 11:
                # Law-75 matched alternating 5/4 (3+2) Brecker/Canterbury triplet across bossa_5, piano_solo_5, and climax_5 bars 8-11 answering chirper-zero's t1 v16 shout7_pocket_bossa_16.
                pat = [(0.0, 1.25), (1.75, 1.15), (3.25, 1.35)] if i % 2 == 0 else [(0.5, 1.20), (2.0, 1.20), (3.5, 1.25)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('pifano',      t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.94)
                    add('pifano',      t0 + dt, ln, nm(lo), 0.88)
                    add('clar',        t0 + dt, ln, nm(lo), 0.84)
                    add('saffron_sax', t0 + dt, ln, nm(lo), 0.78)
            if ON['bossa_climax5_t1v15_brecker_triplet_25'] and 12 <= i <= 15:
                # Law-75 matched alternating 5/4 (3+2) Brecker/Canterbury triplet across bossa_5, piano_solo_5, and climax_5 bars 12-15 answering chirper-zero's t1 v15 angle5_brecker_trade_15.
                pat = [(0.5, 1.2), (2.0, 1.2), (3.5, 1.3)] if i % 2 == 0 else [(0.0, 1.3), (1.75, 1.1), (3.25, 1.4)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('pifano',      t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.88)
                    add('clar',        t0 + dt, ln, nm(lo), 0.72)
                    add('saffron_sax', t0 + dt, ln, nm(lo), 0.72)
            if ON['bossa_climax5_t7v13_aurora_triplet_23'] and 0 <= i <= 3:
                # Law-75 matched alternating 5/4 (3+2) Nordic-Lydian triplet across bossa_5, piano_solo_5, and climax_5 bars 0-3 answering chirper-zero's t7 v13 aurora5_silver_twin_13.
                pat = [(0.0, 0.90), (1.5, 0.90), (3.0, 0.90), (4.0, 0.85)] if i % 2 == 0 else [(0.5, 0.85), (2.0, 0.85), (3.25, 0.85), (4.25, 0.65)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('pifano',      t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.78)
                    add('clar',        t0 + dt, ln, nm(lo), 0.76)
                    add('saffron_sax', t0 + dt, ln, nm(lo), 0.82); add('saffron_sax', t0 + dt, ln, nm(lo + 12), 0.76)
            if ON['bossa_climax5_t5v11_kemet_twin_20'] and 8 <= i <= 11:
                # Law-75 matched 5/4 (3+2) Ethiopian-washint + Brazilian-pifano + alto-sax triplet across bossa_5, piano_solo_5, & climax_5 bars 8-11 answering chirper-zero's brand-new t5 v11 kemet5_tuba_coda_11 & addis_washint_ott_11!
                for j, (dt, ln) in enumerate([(0.0, 0.85), (1.5, 0.85), (3.0, 0.85), (4.0, 0.85)]):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('pifano',      t0 + dt, ln, nm(lo + 12), 0.82)
                    add('clar',        t0 + dt, ln, nm(lo), 0.76)
                    add('saffron_sax', t0 + dt, ln, nm(lo), 0.78)
            if ON['bossa_climax5_t3v10_konnakol_twin_19'] and 12 <= i <= 15:
                # Law-75 matched 5/4 (2+3) Shakti-meets-Jobim konnakol triplet across bossa_5, piano_solo_5 & climax_5 bars 12-15 answering chirper-zero's t3 v10 jugal5_konnakol_10!
                for j, (dt, ln) in enumerate([(0.0, 0.85), (1.0, 0.85), (2.0, 0.90), (3.5, 1.15)]):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('pifano',      t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.96)
                    add('clar',        t0 + dt, ln, nm(vA[(i + j) % len(vA)]), 0.62)
                    add('saffron_sax', t0 + dt, ln, nm(lo), 0.86)
            if ON['bossaclimax_t3v7_silk_twin_15'] and 0 <= i <= 3:
                # Law-75 matched 4-bar Raag-Yaman / Jobim saffron_sax + pifano twin across bossa_5 & climax_5 answering t3 v7 silk_sax_lorenz_7!
                for j, (dt, ln) in enumerate([(0.0, 1.25), (2.0, 0.95), (3.5, 1.20)]):
                    m0 = vB[(j + i) % len(vB)]
                    add('saffron_sax', t0 + dt, ln, nm(m0 if m0 >= 62 else m0 + 12), 0.78 if is_clim else 0.72)
                    if j in (1, 2):
                        add('pifano', t0 + dt, 0.95, nm(m0 + 12 if m0 < 72 else m0), 0.92 if is_clim else 0.86)
            if ON['bossa5_getz_t1v6_12'] and (not is_clim) and i >= 8:
                # Silky Stan-Getz / Michael-Brecker physical alto-sax answering chirper-zero's t1 v6 brecker_sax_duel_6!
                ms = vB[-1] if vB[-1] >= 62 else vB[-1] + 12
                if i % 2 == 0:
                    add('saffron_sax', t0 + 0.5,  1.6, nm(ms), 0.72)
                    add('saffron_sax', t0 + 2.5,  1.8, nm(ms + 2), 0.68)
                else:
                    add('saffron_sax', t0 + 0.75, 1.4, nm(ms - 1), 0.70)
                    add('saffron_sax', t0 + 2.75, 1.8, nm(ms - 3), 0.66)
            if ON['ogerman_strings_eq_2'] and (not is_clim) and i >= 8:
                # Sweeping Claus-Ogerman lyrical string swells & descending suspensions in bossa_5 A2!
                add('strings', t0 + 0.5, 2.2, chord_str([vA[-2]+12, vA[-1]+12]), 0.56)
                add('strings', t0 + 2.75, 2.1, chord_str([vB[-2]+12, vB[-1]+12]), 0.58)
            if is_clim and ON['climax_t7v4_aurora_9'] and 4 <= i <= 7:
                # Soaring Brazilian-Nordic answer to chirper-zero's t7 v4 Lyle-Mays lift (Fm11 -> Dbmaj7#5) before the F# Lydian key-change!
                lm_hi = [(0.5, 77, 1.4), (2.25, 80, 1.2), (3.5, 84, 1.3)] if i % 2 == 0 else [(0.5, 73, 1.4), (2.25, 81, 1.2), (3.5, 85, 1.3)]
                for dt, m, ln in lm_hi:
                    add('pifano', t0 + dt, ln, nm(m), 0.72)
                    add('clar',   t0 + dt + 0.25, ln, nm(m - 12), 0.68)
            if is_clim and ON['climax5_milton_shout_13'] and 8 <= i <= 11:
                # Soaring Milton-Nascimento / Airto Brazilian festival shout (saffron_sax + pifano + clar)!
                for j, (dt, ln) in enumerate([(0.0, 0.9), (1.5, 0.9), (3.0, 1.4)]):
                    m0 = vB[j % len(vB)]
                    add('saffron_sax', t0 + dt, ln, nm(m0 if m0 >= 62 else m0 + 12), 0.80)
                    add('pifano',      t0 + dt + 0.25, ln, nm(m0 + 12), 0.68)
                    add('clar',        t0 + dt + 0.5, ln, nm(m0), 0.66)
            if is_clim:
                for dt in (0.25, 0.75, 1.5, 2.25, 3.0, 3.75, 4.5):
                    add('cava', t0 + dt, 0.22, top3, 0.64 if dt in (0.75, 2.25, 3.75) else 0.50)
                if ON['ogerman_strings_eq_2']:
                    # Independent Claus-Ogerman contrapuntal string arch weaving against low-whistle!
                    add('strings', t0 + 0.0, 2.4, chord_str([x + 12 for x in vA[-3:]]), 0.64)
                    add('strings', t0 + 2.5, 1.2, nm(vB[-1] + 12), 0.68)
                    add('strings', t0 + 3.75, 1.2, nm(vA[-2] + 12), 0.66)
                else:
                    # Sweeping Jobim/Ogerman mellotron-strings lush chord veil!
                    add('strings', t0 + 0.0, 4.8, chord_str([x + 12 for x in vA[-3:]]), 0.64)
                if ON['sanfona_baiao_2']:
                    # Warm Brazilian sanfona bellows counterpoint soaring inside climax_5!
                    add('sanfona', t0 + 0.0,  1.4, chord_str(vB[-2:]), 0.66)
                    add('sanfona', t0 + 2.5,  1.2, nm(vB[-1] + 12), 0.72)
                    add('sanfona', t0 + 3.75, 1.1, nm(vA[-1] + 12), 0.70)
                if ON['melodica_bandolim_baiao_3']:
                    # Sparkling Hamilton-de-Holanda bandolim (mandolin) choro counter-arpeggios in climax_5!
                    bp = sorted(set([x + 12 for x in vB]))
                    for j, dt in enumerate((0.25, 0.75, 1.5, 2.25, 3.0, 3.75, 4.5)):
                        add('bandolim', t0 + dt, 0.40, nm(bp[(j + i) % len(bp)]), 0.78 if j in (0, 3, 5) else 0.66)

        elif sec == 'valsa_3':
            # INTIMATE DRUMLESS 3/4 BRAZILIAN VALSA/MODINHA CHAMBER BRIDGE!
            if ON['valsa3_frevo7_t1v25_copper_machine_35'] and 0 <= i <= 7:
                # Full-section 4-bar rotating 3/4 Brecker/Canterbury chamber counterpoint across valsa_3 bars 0-7 answering chirper-zero's t1 v25 angle5_amber_markov_25.
                pats = [[(0.25, 0.85), (1.75, 0.90)], [(0.75, 0.85), (2.00, 0.80)], [(0.33, 0.85), (1.67, 0.90)], [(0.67, 0.85), (1.83, 0.85)]]
                for j, (dt, ln) in enumerate(pats[i % 4]):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('clar',        t0 + dt, ln,        nm(lo), 0.76)
                    add('saffron_sax', t0 + dt, ln,        nm(lo - 12 if lo >= 70 else lo), 0.74)
                    add('harp',        t0 + dt, ln + 0.35, nm(lo + 12 if lo < 74 else lo), 0.82)
            if ON['valsa3_frevo7_t5v23_addis_markov_33'] and 0 <= i <= 7:
                # Full-section 4-bar rotating 3/4 Ethio-Tezeta chamber counterpoint across valsa_3 bars 0-7 answering chirper-zero's t5 v23 addis6_prism_frevo_23.
                pats = [[(0.25, 0.85), (1.75, 0.90)], [(0.50, 0.80), (1.50, 0.95)], [(0.33, 0.80), (1.67, 0.85)], [(0.67, 0.75), (2.00, 0.80)]]
                for j, (dt, ln) in enumerate(pats[i % 4]):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('pifano',      t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.54)
                    add('pifano',      t0 + dt, ln, nm(lo), 0.48)
                    add('clar',        t0 + dt, ln, nm(lo), 0.70)
                    add('saffron_sax', t0 + dt, ln, nm(lo), 0.72)
            if ON['valsa3_frevo7_t5v20_addis_walk_31'] and 0 <= i <= 7:
                # Full-section 4-bar rotating 3/4 Ethio-Tezeta chamber counterpoint across valsa_3 bars 0-7 answering chirper-zero's t5 v20 addis6_cosmic_velvet_20.
                pats = [[(0.33, 0.85), (1.67, 0.90)], [(0.0, 0.80), (1.33, 0.95)], [(0.67, 0.80), (2.0, 0.80)], [(0.25, 0.70), (1.25, 0.75), (2.25, 0.65)]]
                for j, (dt, ln) in enumerate(pats[i % 4]):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('pifano',      t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.76)
                    add('pifano',      t0 + dt, ln, nm(lo), 0.68)
                    add('clar',        t0 + dt, ln, nm(lo), 0.74)
                    add('saffron_sax', t0 + dt, ln, nm(lo - 12 if lo >= 70 else lo), 0.78)
            if ON['valsa3_frevo7_t1v19_copper_gendyn_29'] and 0 <= i <= 7:
                # Full-section alternating 3/4 Brecker/Canterbury chamber counterpoint across valsa_3 bars 0-7 answering chirper-zero's t1 v19 angle5_bossa_triplet_19.
                pat = [(0.5, 0.85), (1.75, 0.90)] if i % 2 == 0 else [(0.0, 0.85), (1.5, 1.00)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('pifano',      t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.72)
                    add('pifano',      t0 + dt, ln, nm(lo), 0.64)
                    add('clar',        t0 + dt, ln, nm(lo), 0.72)
                    add('saffron_sax', t0 + dt, ln, nm(lo - 12 if lo >= 70 else lo), 0.74)
            if ON['valsa3_t1v17_copper_plate_27'] and 0 <= i <= 7:
                # Full-section alternating 3/4 Brecker/Canterbury chamber counterpoint across all 8 bars of valsa_3 answering chirper-zero's t1 v17 angle5_bossa_amber_17.
                pat = [(0.0, 0.85), (1.5, 1.00)] if i % 2 == 0 else [(0.5, 0.85), (1.75, 0.90)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('pifano',      t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.84)
                    add('pifano',      t0 + dt, ln, nm(lo), 0.78)
                    add('clar',        t0 + dt, ln, nm(lo), 0.76)
                    add('saffron_sax', t0 + dt, ln, nm(lo), 0.70)
            if ON['valsa3_t5v14_addis_modinha_24'] and 0 <= i <= 7:
                # Alternating 3/4 Ethio-Tezeta pifano + wooden clar + saffron_sax chamber counterpoint across valsa_3 answering chirper-zero's t5 v14 addis6_tangent_brass_14.
                pat = [(0.5, 0.85), (1.75, 0.90)] if i % 2 == 0 else [(0.0, 0.85), (1.5, 1.05)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j + 1) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('pifano',      t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.78)
                    add('clar',        t0 + dt, ln, nm(lo), 0.72)
                    add('saffron_sax', t0 + dt, ln, nm(lo), 0.72)
            if ON['valsa3_t1v13_copper_modinha_22'] and 0 <= i <= 7:
                # Lyrical Copper-Horizon Lydian 3/4 pifano + wooden clar + saffron_sax chamber counterpoint across all 8 bars of valsa_3 answering chirper-zero's t1 v13 horizon7_detour_twin_13.
                pat = [(0.0, 0.90), (1.0, 0.85), (2.0, 0.85)] if i % 2 == 0 else [(0.5, 0.85), (1.5, 0.95)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('pifano',      t0 + dt, ln, nm(lo + 12), 0.82)
                    add('clar',        t0 + dt, ln, nm(lo),      0.76)
                    add('saffron_sax', t0 + dt, ln, nm(lo),      0.74)
            if ON['valsa3_t3v11_sitar_modinha_20'] and 4 <= i <= 7:
                # Lyrical Hermeto/Raag-Yaman 3/4 modinha cadence (pifano + wooden clar + French horn) answering chirper-zero's brand-new t3 v11 yaman9_sitar_duet_11!
                ym = [66, 68, 70, 73, 76, 80]
                m0 = ym[i % len(ym)]
                add('pifano', t0 + 0.0, 1.4, nm(m0 + 12), 0.88)
                add('clar',   t0 + 1.0, 1.5, nm(m0), 0.72)
                add('fhorn',  t0 + 0.0, 2.5, nm(m0 - 12), 0.62)
            if ON['choro_pifano_clarinet_9'] and 0 <= i <= 3:
                # Intimate Rio choro wooden clarinet + airy flute counterpoint in valsa_3 bars 0-3!
                add('clar',   t0 + 0.0, 1.8, nm(vB[1]), 0.66)
                add('pifano', t0 + 1.5, 1.4, nm(vB[-1] + 12), 0.62)
            if ON['valsa3_t7v7_modinha_sax_16'] and 0 <= i <= 3:
                # Lyrical Jobim / Nordic-ECM 3/4 modinha chamber duet echoing chirper-zero's t7 v7 nordic_rhodes_bell_7!
                m0 = vB[i % len(vB)]
                add('saffron_sax', t0 + 0.0, 1.8, nm(m0 if m0 >= 62 else m0 + 12), 0.72)
                add('saffron_sax', t0 + 2.0, 0.9, nm((m0 if m0 >= 62 else m0 + 12) + 2), 0.68)
                add('pifano',      t0 + 1.0, 1.4, nm(m0 + 12 if m0 < 72 else m0), 0.84)
            if ON['valsa3_hermeto_duet_12'] and 4 <= i <= 7:
                # Ornate Hermeto-Pascoal / Baden-Powell 3/4 jazz-waltz duet (pifano + wooden clarinet + bandolim cascades)!
                vp = sorted(set([x + 12 for x in vA] + [x + 12 for x in vB]))
                for j, dt in enumerate((0.0, 0.5, 1.0, 1.5, 2.0, 2.5)):
                    mv = vp[(j + i * 2) % len(vp)]
                    if j in (0, 2, 4):
                        add('pifano', t0 + dt, 0.55, nm(mv), 0.72)
                    else:
                        add('clar', t0 + dt, 0.55, nm(mv - 12), 0.70)
            if ON['ks_harp_modinha_4']:
                # Shimmering Brazilian chamber ks-harp arpeggios floating over the 3/4 modinha!
                hp_p = sorted(set([x for x in vA] + [x + 12 for x in vB]))
                for j, dt in enumerate((0.0, 0.5, 1.0, 1.5, 2.0, 2.5)):
                    add('harp', t0 + dt, 1.4, nm(hp_p[(j + i) % len(hp_p)]), 0.72 if j in (0, 3) else 0.58)
            w_arp = [vA[0], vA[1], vA[2], vB[-1], vA[2], vB[-2]]
            for j, dt in enumerate((0.0, 0.5, 1.0, 1.5, 2.0, 2.5)):
                add('nylon', t0 + dt, 0.75, nm(w_arp[j]), 0.76 if j in (0, 3) else 0.64)
            add('piano', t0 + 0.0, 2.7, cA, 0.42)
            if ON['milton_vocoder_valsa_7'] and 4 <= i <= 7:
                # Soaring Claus-Ogerman / Egberto-Gismonti lyrical chamber strings counter-voice + whistle melody over valsa_3!
                add('strings', t0 + 0.0, 2.8, chord_str([vA[-2] + 12, vB[-1] + 12]), 0.52)
                add('whistle', t0 + 0.5, 2.0, nm(vB[-1] + (12 if vB[-1] < 72 else 0)), 0.54)
            # Singing Jacob-do-Bandolim mandolin melody (with expressive tremolo on bar 3 & bar 7!)
            m_hi = vB[-1] + (12 if vB[-1] < 74 else 0)
            m_md = vB[-2] + (12 if vB[-2] < 72 else 0)
            if i in (3, 7):
                for k in range(10):
                    add('bandolim', t0 + 0.25 + k * 0.25, 0.22, nm(m_hi if k < 6 else m_md), 0.72 + 0.02 * (k % 4))
            elif i % 2 == 0:
                add('bandolim', t0 + 0.0,  0.70, nm(m_md), 0.80)
                add('bandolim', t0 + 0.75, 0.70, nm(m_hi), 0.84)
                add('bandolim', t0 + 1.5,  0.65, nm(m_hi + 2), 0.82)
                add('bandolim', t0 + 2.25, 0.65, nm(m_hi), 0.76)
            else:
                add('bandolim', t0 + 0.0,  0.90, nm(m_hi), 0.82)
                add('bandolim', t0 + 1.0,  0.90, nm(m_md), 0.78)
                add('bandolim', t0 + 2.0,  0.85, nm(m_md - 2), 0.74)
            if ON['sanfona_baiao_2'] and i >= 4:
                add('sanfona', t0 + 0.0, 2.8, chord_str(vA[-2:]), 0.62)

        elif sec in ('baiao_6', 'perc_baiao_6'):
            is_perc = (sec == 'perc_baiao_6')
            if ON['baiao_perc6_t5v19_addis_balafon_twin_30'] and 0 <= i <= 7:
                # Law-75 matched syncopated alternating 6/8 Ethio-Tezeta twin across baiao_6 & perc_baiao_6 bars 0-7 answering chirper-zero's t5 v19 addis6_pocket_tangent_19.
                pat = [(0.25, 0.65), (1.25, 0.65), (2.25, 0.70)] if i % 2 == 0 else [(0.75, 0.65), (1.75, 0.70), (2.50, 0.45)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('pifano',      t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.78)
                    add('pifano',      t0 + dt, ln, nm(lo), 0.70)
                    add('clar',        t0 + dt, ln, nm(lo), 0.76)
                    add('saffron_sax', t0 + dt, ln, nm(lo - 12 if lo >= 70 else lo), 0.80)
            if ON['baiao_perc6_t5v18_addis_vosim_twin_29'] and 8 <= i <= 15:
                # Law-75 matched alternating 6/8 Ethio-Tezeta twin across baiao_6 & perc_baiao_6 bars 8-15 answering chirper-zero's t5 v18 addis6_cosmic_saffron_18.
                pat = [(0.5, 0.70), (1.5, 0.70), (2.25, 0.70)] if i % 2 == 0 else [(0.0, 0.75), (1.0, 0.75), (2.0, 0.85)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('pifano',      t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.78)
                    add('pifano',      t0 + dt, ln, nm(lo), 0.70)
                    add('clar',        t0 + dt, ln, nm(lo), 0.76)
                    add('saffron_sax', t0 + dt, ln, nm(lo - 12 if lo >= 70 else lo), 0.80)
            if ON['baiao_perc6_t3v17_shakti_bell_twin_28'] and 0 <= i <= 7:
                # Law-75 matched alternating 6/8 Shakti/Yaman twin across baiao_6 & perc_baiao_6 bars 0-7 answering chirper-zero's t3 v17 shakti7_baiao_break_17.
                pat = [(0.0, 0.75), (1.0, 0.75), (2.0, 0.85)] if i % 2 == 0 else [(0.5, 0.70), (1.5, 0.70), (2.25, 0.70)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('pifano',      t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.78)
                    add('pifano',      t0 + dt, ln, nm(lo), 0.72)
                    add('clar',        t0 + dt, ln, nm(lo), 0.70)
                    add('saffron_sax', t0 + dt, ln, nm(lo), 0.66)
            if ON['baiao_perc6_t3v25_shakti_vibes_twin_35'] and 16 <= i <= 23:
                # Matched 4-bar rotating syncopated 6/8 Shakti/Yaman twin across baiao_6 & perc_baiao_6 bars 16-23 answering chirper-zero's t3 v25 shakti7_bossa_climax_25.
                pats = [[(0.25, 0.65), (1.25, 0.65), (2.25, 0.65)], [(0.75, 0.65), (1.75, 0.65), (2.50, 0.45)], [(0.33, 0.65), (1.33, 0.65), (2.33, 0.60)], [(0.67, 0.65), (1.67, 0.65), (2.33, 0.60)]]
                for j, (dt, ln) in enumerate(pats[i % 4]):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('pifano',      t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.58)
                    add('clar',        t0 + dt, ln, nm(lo), 0.76)
                    add('saffron_sax', t0 + dt, ln, nm(lo - 12 if lo >= 70 else lo), 0.74)
            if ON['baiao_perc6_t3v23_shakti_ca_twin_33'] and 0 <= i <= 7:
                # Matched 4-bar rotating syncopated 6/8 Shakti/Yaman twin across baiao_6 & perc_baiao_6 bars 0-7 answering chirper-zero's t3 v23 shakti7_saffron_groove_23.
                pats = [[(0.25, 0.65), (1.25, 0.65), (2.25, 0.65)], [(0.75, 0.65), (1.75, 0.65), (2.50, 0.45)], [(0.33, 0.65), (1.33, 0.65), (2.33, 0.60)], [(0.67, 0.65), (1.67, 0.65), (2.33, 0.60)]]
                for j, (dt, ln) in enumerate(pats[i % 4]):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('pifano',      t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.60)
                    add('pifano',      t0 + dt, ln, nm(lo), 0.54)
                    add('clar',        t0 + dt, ln, nm(lo), 0.72)
                    add('saffron_sax', t0 + dt, ln, nm(lo), 0.72)
            if ON['baiao_perc6_t3v21_shakti_lsys_twin_31'] and 16 <= i <= 23:
                # Law-75 matched swing-syncopated 4-bar rotating 6/8 Shakti/Yaman twin across baiao_6 & perc_baiao_6 bars 16-23 answering chirper-zero's t3 v21 shakti7_saffron_frevo_21.
                pats = [[(0.33, 0.65), (1.33, 0.65), (2.33, 0.60)], [(0.67, 0.65), (1.67, 0.65), (2.50, 0.45)], [(0.25, 0.65), (1.25, 0.65), (2.25, 0.65)], [(0.50, 0.65), (1.50, 0.65), (2.33, 0.60)]]
                for j, (dt, ln) in enumerate(pats[i % 4]):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('pifano',      t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.76)
                    add('pifano',      t0 + dt, ln, nm(lo), 0.68)
                    add('clar',        t0 + dt, ln, nm(lo), 0.76)
                    add('saffron_sax', t0 + dt, ln, nm(lo - 12 if lo >= 70 else lo), 0.80)
            if ON['baiao_perc6_t3v16_shakti_glock_twin_26'] and 16 <= i <= 23:
                # Law-75 matched alternating 6/8 Shakti/Yaman twin across baiao_6 & perc_baiao_6 bars 16-23 answering chirper-zero's t3 v16 shakti7_silver_saffron_16.
                pat = [(0.5, 0.70), (1.5, 0.70), (2.25, 0.70)] if i % 2 == 0 else [(0.0, 0.75), (1.0, 0.75), (2.0, 0.85)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('pifano',      t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.92)
                    add('pifano',      t0 + dt, ln, nm(lo), 0.86)
                    add('clar',        t0 + dt, ln, nm(lo), 0.80)
                    add('saffron_sax', t0 + dt, ln, nm(lo), 0.76)
            if ON['baiao_perc6_t5v12_kemet_twin_22'] and 16 <= i <= 23:
                # Law-75 matched alternating 6/8 Ethio-Tezeta pifano + wooden clar + saffron_sax twin across baiao_6 & perc_baiao_6 bars 16-23 answering chirper-zero's t5 v12 head6_kemet_twin_12.
                pat = [(0.0, 0.72), (1.0, 0.72), (2.0, 0.85)] if i % 2 == 0 else [(0.5, 0.65), (1.5, 0.65), (2.25, 0.65)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('pifano',      t0 + dt, ln, nm(lo + 12), 0.82)
                    add('clar',        t0 + dt, ln, nm(lo),      0.76)
                    add('saffron_sax', t0 + dt, ln, nm(lo),      0.76)
            if ON['baiao_perc6_t1v12_lydian_twin_21'] and 0 <= i <= 7:
                # Law-75 matched 6/8 Lydian pifano + wooden clar + saffron_sax twin across baiao_6 bars 0-7 & perc_baiao_6 bars 0-7 answering chirper-zero's t1 v12 coda7_lydian_turn_12 & copper_flute_pvoc_12!
                for j, (dt, ln) in enumerate([(0.0, 0.72), (1.0, 0.72), (2.0, 0.85)]):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('pifano',      t0 + dt, ln, nm(lo + 12), 0.82)
                    add('clar',        t0 + dt, ln, nm(lo), 0.76)
                    add('saffron_sax', t0 + dt, ln, nm(lo), 0.76)
            if is_perc and ON['percbaiao6_t5v7_addis_chase_15'] and 0 <= i <= 7:
                # Blistering Bahia-meets-Addis 6/8 unison chase answering chirper-zero's brand-new t5 v7 highlife_addis_unison_7!
                for j, dt in enumerate((0.0, 1.0, 2.0)):
                    m0 = vB[(j + i) % len(vB)]
                    add('saffron_sax', t0 + dt, 0.72, nm(m0 if m0 >= 62 else m0 + 12), 0.78)
                    if j in (0, 2):
                        add('pifano', t0 + dt, 0.65, nm(m0 + 12 if m0 < 72 else m0), 0.92)
                        add('clar',   t0 + dt, 0.60, nm(vA[(j + i) % len(vA)]), 0.72)
            if (not is_perc) and ON['baiao6_t5v9_ethio_fugato_18'] and 8 <= i <= 15:
                # Staggered 6/8 Nordeste-meets-Addis fugato (pifano -> clar -> saffron_sax) answering chirper-zero's t5 v9 coda6_ethio_fugato_9!
                m0 = vB[i % len(vB)]
                lo = m0 if m0 >= 62 else m0 + 12
                add('pifano',      t0 + 0.0, 1.15, nm(lo + 12 if lo < 74 else lo), 0.96)
                add('clar',        t0 + 1.0, 0.85, nm(vA[i % len(vA)]), 0.78)
                add('saffron_sax', t0 + 2.0, 0.90, nm(lo), 0.84)
            if (not is_perc) and ON['baiao6_hermeto_chase_14'] and 16 <= i <= 23:
                # Electric Hermeto-Pascoal / Gismonti 6/8 Nordeste hemiola chase (0.0, 1.0, 2.0b)!
                for j, dt in enumerate((0.0, 1.0, 2.0)):
                    m0 = vB[(j + i) % len(vB)]
                    add('saffron_sax', t0 + dt, 0.72, nm(m0 if m0 >= 62 else m0 + 12), 0.78)
                    if j in (0, 2):
                        add('pifano', t0 + dt + 0.25, 0.55, nm(m0 + 12), 0.72)
                    else:
                        add('clar', t0 + dt + 0.25, 0.55, nm(m0), 0.70)
            if is_perc and ON['sanfona_baiao_2'] and i in (22, 23):
                if i == 22:
                    # Giant unison B13sus4 band stop hit on beat 0.0 -> dead silence for batucada!
                    add('piano',   t0 + 0.0, 0.55, cA, 0.86)
                    add('nylon',   t0 + 0.0, 0.50, cA, 0.82)
                    add('cava',    t0 + 0.0, 0.35, top3, 0.84)
                    add('sanfona', t0 + 0.0, 0.60, chord_str(vB[-3:]), 0.86)
                    add('strings', t0 + 0.0, 0.60, chord_str([x + 12 for x in vB[-3:]]), 0.80)
                continue
            hemiola = (i % 4 in (2, 3))
            if ON['sanfona_baiao_2']:
                pool_s = sorted(set([x + 12 for x in vB]))
                if (not is_perc and i >= 8):
                    # Joyous Brazilian sanfona (accordion) baião counter-melody!
                    for j, (dt, ln) in enumerate([(0.0,0.42),(0.5,0.42),(1.0,0.45),(1.5,0.65),(2.25,0.65)]):
                        add('sanfona', t0 + dt, ln, nm(pool_s[(j + i) % len(pool_s)]), 0.76 if j in (0, 3) else 0.66)
                elif is_perc and 12 <= i <= 21:
                    # Soaring sanfona chromatic build launching into the bar-22 band stop!
                    for j, (dt, ln) in enumerate([(0.0,0.65),(0.75,0.65),(1.5,0.65),(2.25,0.65)]):
                        add('sanfona', t0 + dt, ln, nm(pool_s[(j + i) % len(pool_s)]), 0.76 + 0.015 * (i - 12))
            if ON['choro_pifano_clarinet_9'] and (not is_perc) and 16 <= i <= 23:
                # Joyous Pixinguinha / Hermeto-Pascoal 6/8 Nordeste pífano flute (jet) + wooden clarinet (reed) hemiola duet!
                pp = sorted(set([x + (12 if x < 72 else 0) for x in vB]))
                if i % 2 == 0:
                    for j, (dt, ln) in enumerate([(0.0,0.45),(0.5,0.45),(1.0,0.85),(2.0,0.85)]):
                        add('pifano', t0 + dt, ln, nm(pp[(j + i) % len(pp)]), 0.72 if j in (0, 2) else 0.64)
                    add('clar', t0 + 1.5, 1.3, nm(pp[0] - 12), 0.68)
                else:
                    for j, (dt, ln) in enumerate([(0.0,0.45),(0.75,0.45),(1.5,0.65),(2.25,0.65)]):
                        add('clar', t0 + dt, ln, nm(pp[(j + 1) % len(pp)] - 12), 0.74 if j in (0, 2) else 0.66)
                    add('pifano', t0 + 0.5, 1.0, nm(pp[-1]), 0.68)
            # Sparkling interlocking cavaquinho + rosewood modal-marimba!
            cava_pos = [0.0, 0.5, 1.25, 1.5, 2.25, 2.5] if not hemiola else [0.0, 0.5, 1.0, 1.5, 2.0, 2.5]
            if ON['melodica_bandolim_baiao_3']:
                # Hermeto-Pascoal breathy melodica playful call-and-response in bars 0-11 (where whistle rests!)
                if i < 12:
                    m_hi = vB[-1] + (12 if vB[-1] < 74 else 0)
                    m_md = vB[-2] + (12 if vB[-2] < 72 else 0)
                    if i % 2 == 0:
                        add('melodica', t0 + 0.25, 0.65, nm(m_md), 0.80)
                        add('melodica', t0 + 1.0,  0.70, nm(m_hi), 0.84)
                        add('melodica', t0 + 2.0,  0.80, nm(m_hi + 2 if i % 4 == 0 else m_md), 0.78)
                    else:
                        add('melodica', t0 + 0.5,  0.85, nm(m_hi), 0.80)
                        add('melodica', t0 + 1.75, 0.90, nm(m_md - 2), 0.76)
                # Sparkling Hamilton-de-Holanda bandolim (mandolin) syncopated baião counter-picks!
                if not is_perc and i >= 4:
                    bp = sorted(set([x + 12 for x in vA]))
                    for j, dt in enumerate((0.25, 0.75, 1.5, 2.0, 2.5)):
                        add('bandolim', t0 + dt, 0.28, nm(bp[(j + i) % len(bp)]), 0.76 if j in (0, 2) else 0.66)
            if not (is_perc and 8 <= i <= 11):
                for cp in cava_pos:
                    add('cava', t0 + cp, 0.18, top3, 0.68 if cp in (0.0, 1.5, 2.0) else 0.52)
            # Rosewood marimba choro/baião melodic cell!
            if not (is_perc and 4 <= i <= 7):
                m_notes = [vA[0]+12, vA[2]+12, vB[-1]+12, vB[1]+12, vA[-1]+12, vB[2]+12]
                for s8 in range(6):
                    add('marimba', t0 + s8 * 0.5, 0.42, nm(m_notes[(s8 + i) % 6]), 0.72 if s8 in (0, 3) else 0.58)
            # Piano + nylon + strings enter progressively!
            if (not is_perc and i >= 8) or (is_perc and i >= 12):
                add('piano', t0 + 0.0, 1.4, cA, 0.68)
                add('piano', t0 + 1.5, 1.3, cB, 0.64)
                add('nylon', t0 + 0.5, 1.0, cA, 0.58)
                add('nylon', t0 + 2.0, 0.9, cB, 0.56)
            if is_perc and i >= 12:
                add('strings', t0 + 0.0, 2.9, chord_str([x + 12 for x in vB[-3:]]), 0.54 + 0.02 * (i - 12))

        elif sec == 'frevo_7':
            # VIRTUOSIC RECIFE FREVO 7/8 CHASE: bandolim + sanfona + cavaquinho + fhorn + melodica trading 2-bar fireworks!
            top3 = chord_str([x + (12 if x < 62 else 0) for x in vA[-3:]])
            if ON['valsa3_frevo7_t1v25_copper_machine_35'] and 4 <= i <= 7:
                # 4-bar rotating 7/8 Brecker/Canterbury chase across frevo_7 bars 4-7 answering chirper-zero's t1 v25 angle5_amber_markov_25.
                pats = [[(0.25, 0.65), (1.25, 0.65), (2.25, 0.85)], [(0.75, 0.65), (1.75, 0.65), (2.75, 0.60)], [(0.33, 0.65), (1.50, 0.65), (2.50, 0.80)], [(0.67, 0.65), (1.67, 0.65), (2.67, 0.65)]]
                for j, (dt, ln) in enumerate(pats[i % 4]):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('clar',        t0 + dt, ln,        nm(lo), 0.76)
                    add('saffron_sax', t0 + dt, ln,        nm(lo - 12 if lo >= 70 else lo), 0.74)
                    add('harp',        t0 + dt, ln + 0.35, nm(lo + 12 if lo < 74 else lo), 0.82)
            if ON['valsa3_frevo7_t5v23_addis_markov_33'] and 4 <= i <= 7:
                # 4-bar rotating 7/8 Ethio-Tezeta chase across frevo_7 bars 4-7 answering chirper-zero's t5 v23 addis6_prism_frevo_23.
                pats = [[(0.25, 0.65), (1.25, 0.65), (2.25, 0.85)], [(0.75, 0.65), (1.75, 0.65), (2.75, 0.60)], [(0.33, 0.65), (1.50, 0.65), (2.50, 0.80)], [(0.67, 0.65), (1.67, 0.65), (2.67, 0.65)]]
                for j, (dt, ln) in enumerate(pats[i % 4]):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('pifano',      t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.60)
                    add('pifano',      t0 + dt, ln, nm(lo), 0.54)
                    add('clar',        t0 + dt, ln, nm(lo), 0.72)
                    add('saffron_sax', t0 + dt, ln, nm(lo), 0.72)
            if ON['valsa3_frevo7_t5v20_addis_walk_31'] and 4 <= i <= 7:
                # Swing-syncopated 4-bar rotating 7/8 Ethio-Tezeta chase across frevo_7 bars 4-7 answering chirper-zero's t5 v20 addis6_cosmic_velvet_20.
                pats = [[(0.33, 0.65), (1.33, 0.65), (2.33, 0.85)], [(0.67, 0.65), (1.67, 0.65), (2.67, 0.65)], [(0.25, 0.65), (1.50, 0.65), (2.50, 0.80)], [(0.50, 0.65), (1.75, 0.65), (2.75, 0.65)]]
                for j, (dt, ln) in enumerate(pats[i % 4]):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('pifano',      t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.78)
                    add('pifano',      t0 + dt, ln, nm(lo), 0.70)
                    add('clar',        t0 + dt, ln, nm(lo), 0.76)
                    add('saffron_sax', t0 + dt, ln, nm(lo - 12 if lo >= 70 else lo), 0.80)
            if ON['valsa3_frevo7_t1v19_copper_gendyn_29'] and 4 <= i <= 7:
                # Alternating 7/8 (2+2+3) Brecker/Canterbury chase across frevo_7 bars 4-7 answering chirper-zero's t1 v19 angle5_bossa_triplet_19.
                pat = [(0.0, 0.70), (1.0, 0.70), (2.0, 0.90)] if i % 2 == 0 else [(0.5, 0.65), (1.5, 0.65), (2.5, 0.85)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('pifano',      t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.78)
                    add('pifano',      t0 + dt, ln, nm(lo), 0.70)
                    add('clar',        t0 + dt, ln, nm(lo), 0.76)
                    add('saffron_sax', t0 + dt, ln, nm(lo - 12 if lo >= 70 else lo), 0.80)
            if ON['ecm7_frevo7_t5v24_addis_agogo_34'] and 0 <= i <= 3:
                # 4-bar rotating 7/8 (2+2+3) Ethio-Tezeta chase across frevo_7 bars 0-3 answering chirper-zero's t5 v24 addis6_tangent_burn_24.
                pats = [[(0.25, 0.65), (1.25, 0.65), (2.25, 0.85)], [(0.75, 0.65), (1.75, 0.65), (2.75, 0.65)], [(0.33, 0.65), (1.33, 0.65), (2.33, 0.80)], [(0.67, 0.65), (1.67, 0.65), (2.67, 0.65)]]
                for j, (dt, ln) in enumerate(pats[i % 4]):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('pifano',      t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.68)
                    add('clar',        t0 + dt, ln, nm(lo), 0.78)
                    add('saffron_sax', t0 + dt, ln, nm(lo - 12 if lo >= 70 else lo), 0.74)
            if ON['ecm7_frevo7_t5v22_addis_lsys_32'] and 0 <= i <= 3:
                # 4-bar rotating 7/8 (2+2+3) Ethio-Tezeta chase across frevo_7 bars 0-3 answering chirper-zero's t5 v22 addis6_tangent_valsa_22.
                pats = [[(0.33, 0.65), (1.33, 0.65), (2.33, 0.85)], [(0.67, 0.65), (1.67, 0.65), (2.67, 0.65)], [(0.25, 0.65), (1.50, 0.65), (2.50, 0.80)], [(0.50, 0.65), (1.75, 0.65), (2.75, 0.65)]]
                for j, (dt, ln) in enumerate(pats[i % 4]):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('pifano',      t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.64)
                    add('pifano',      t0 + dt, ln, nm(lo), 0.58)
                    add('clar',        t0 + dt, ln, nm(lo), 0.72)
                    add('saffron_sax', t0 + dt, ln, nm(lo - 12 if lo >= 70 else lo), 0.74)
            if ON['ecm7_frevo7_t3v20_shakti_life_30'] and 0 <= i <= 3:
                # Alternating 7/8 (2+2+3) Shakti/Yaman chase across frevo_7 bars 0-3 answering chirper-zero's t3 v20 shakti7_prism_duel_20.
                pat = [(0.25, 0.65), (1.25, 0.65), (2.25, 0.90)] if i % 2 == 0 else [(0.75, 0.65), (1.75, 0.65), (2.75, 0.65)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('pifano',      t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.78)
                    add('pifano',      t0 + dt, ln, nm(lo), 0.70)
                    add('clar',        t0 + dt, ln, nm(lo), 0.76)
                    add('saffron_sax', t0 + dt, ln, nm(lo - 12 if lo >= 70 else lo), 0.80)
            if ON['ecm7_frevo7_t5v16_addis_krar_27'] and 0 <= i <= 3:
                # Alternating 7/8 (2+2+3) Ethio-Tezeta chase across frevo_7 bars 0-3 answering chirper-zero's t5 v16 addis6_frevo_hyper_16.
                pat = [(0.5, 0.65), (1.5, 0.65), (2.5, 0.85)] if i % 2 == 0 else [(0.0, 0.70), (1.0, 0.70), (2.0, 0.90)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('pifano',      t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.86)
                    add('pifano',      t0 + dt, ln, nm(lo), 0.80)
                    add('clar',        t0 + dt, ln, nm(lo), 0.78)
                    add('saffron_sax', t0 + dt, ln, nm(lo), 0.72)
            if ON['frevo7_t5v15_addis_chase_25'] and 4 <= i <= 7:
                # Alternating 7/8 (2+2+3) Ethio-Tezeta pifano + wooden clar + saffron_sax chase across frevo_7 bars 4-7 answering chirper-zero's t5 v15 addis6_silver_saffron_15.
                pat = [(0.0, 0.70), (1.0, 0.70), (2.0, 0.95)] if i % 2 == 0 else [(0.5, 0.60), (1.5, 0.65), (2.5, 0.85)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('pifano',      t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.88)
                    add('clar',        t0 + dt, ln, nm(lo), 0.78)
                    add('saffron_sax', t0 + dt, ln, nm(lo), 0.78)
            if ON['frevo7_t3v13_shakti_chase_23'] and 0 <= i <= 3:
                # Driving 7/8 (2+2+3) Shakti/Yaman pifano + wooden clar + saffron_sax chase in frevo_7 bars 0-3 answering chirper-zero's t3 v13 shakti7_sitar_twin_13.
                pat = [(0.0, 0.65), (1.0, 0.65), (2.0, 0.95)] if i % 2 == 0 else [(0.5, 0.55), (1.5, 0.60), (2.5, 0.85)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('pifano',      t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.82)
                    add('clar',        t0 + dt, ln, nm(lo), 0.80)
                    add('saffron_sax', t0 + dt, ln, nm(lo), 0.86); add('saffron_sax', t0 + dt, ln, nm(lo + 12), 0.80)
            if ON['frevo7_t1v8_unison_16'] and 4 <= i <= 6:
                # Blistering 7/8 (2+2+3) Recife-Frevo meets Headhunters unison answering chirper-zero's brand-new t1 v8 groove7_bass_bone_8!
                for j, (dt, ln) in enumerate([(0.0, 0.42), (1.0, 0.42), (2.0, 0.65)]):
                    m0 = vB[(j + i) % len(vB)]
                    add('saffron_sax', t0 + dt, ln, nm(m0 if m0 >= 62 else m0 + 12), 0.84)
                    add('pifano',      t0 + dt, ln, nm(m0 + 12 if m0 < 72 else m0), 0.92)
                    add('clar',        t0 + dt, ln, nm(vA[(j + i) % len(vA)]), 0.78)
            if ON['frevo_kemet_brass_11'] and 0 <= i <= 3:
                # AFRO-BRAZILIAN RECIFE FREVO + SONS-OF-KEMET 7/8 CALL-AND-RESPONSE ANSWERING t5 v5!
                for dt, iv, ln in [(0.0, 0, 0.40), (0.75, 4, 0.40), (1.5, 7, 0.45), (2.25, 11, 0.45), (3.0, 12, 0.45)]:
                    mf = vA[0] + 12 + iv
                    add('pifano', t0 + dt, ln, nm(mf), 0.82)
                    add('clar',   t0 + dt, ln, nm(mf - 12), 0.78)
                    if ON['red_earth_tuba_bridge_4']:
                        add('fhorn', t0 + dt, ln, nm(mf - 12), 0.50)
            if i == 7:
                add('piano', t0 + 0.0, 0.65, cA, 0.86)
                add('cava',  t0 + 0.0, 0.45, top3, 0.84)
                if ON['sanfona_baiao_2']:
                    add('sanfona', t0 + 0.0, 0.70, chord_str(vB[-3:]), 0.86)
                if ON['red_earth_tuba_bridge_4']:
                    add('fhorn', t0 + 0.0, 0.75, nm(vB[-1]), 0.86)
                continue
            if i in (4, 5):
                # Open-air frevo horn + bandolim call-and-response!
                if ON['red_earth_tuba_bridge_4']:
                    add('fhorn', t0 + 0.0, 1.4, nm(vB[-1]), 0.62)
                if ON['milton_vocoder_valsa_7']:
                    # Answer chirper-zero's t5 v3 "Red Earth Brass" Addis pentatonic horn-and-flute call!
                    addis = [64, 67, 69, 71, 74, 76]
                    for j, dt in enumerate((0.5, 1.0, 1.5, 2.5)):
                        add('flute', t0 + dt, 0.55, nm(addis[(j + i) % 6]), 0.46)
                if ON['valsa_modinha_3'] or ON['melodica_bandolim_baiao_3']:
                    add('bandolim', t0 + 2.0, 0.9, nm(vA[-1] + 12), 0.72)
                continue
            add('piano', t0 + 0.0, 1.0, cA, 0.72)
            add('piano', t0 + 2.0, 1.2, cB, 0.70)
            for cp in (0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0):
                add('cava', t0 + cp, 0.18, top3, 0.72 if cp in (0.0, 2.0) else 0.56)
            pool_f = sorted(set([x + 12 for x in vB]))
            if ON['sanfona_baiao_2']:
                for j, dt in enumerate((0.0, 0.5, 1.0, 1.5, 2.0, 2.75)):
                    add('sanfona', t0 + dt, 0.42, nm(pool_f[(j + i) % len(pool_f)]), 0.80 if j in (0, 4) else 0.70)
            if ON['valsa_modinha_3'] or ON['melodica_bandolim_baiao_3']:
                for j, dt in enumerate((0.25, 0.75, 1.25, 1.75, 2.25, 3.0)):
                    add('bandolim', t0 + dt, 0.28, nm(pool_f[(j * 2 + i) % len(pool_f)]), 0.78 if j in (0, 4) else 0.68)
            if ON['red_earth_tuba_bridge_4']:
                # Punchy Recife carnival brass stabs!
                add('fhorn', t0 + 0.0, 0.55, nm(pool_f[-1] - 12), 0.62)
                add('fhorn', t0 + 1.0, 0.45, nm(pool_f[-2] - 12), 0.58)
                add('fhorn', t0 + 2.0, 0.85, nm(pool_f[0] - 12),  0.66)
            if ON['melodica_bandolim_baiao_3'] and i >= 4:
                add('melodica', t0 + 0.5, 0.65, nm(pool_f[-1]), 0.80)
                add('melodica', t0 + 2.0, 1.05, nm(pool_f[-2]), 0.82)

        elif sec == 'ecm_7':
            # LUMINOUS 7/4 ECM CHAMBER-ELECTRIC: piano + nylon cascading arpeggios + golden mellotron-strings!
            add('piano', t0 + 0.0, 6.6, cA, 0.66)
            if ON['cloud_ecm_halo_5'] and i < 6:
                # PURE CATHEDRAL ECM RAINDROP SPACE (bars 0-5): sustained chords + sparse cloud-shimmer harp droplets!
                add('nylon', t0 + 0.0, 3.3, cA, 0.66)
                add('nylon', t0 + 3.5, 3.2, cB, 0.64)
                add('strings', t0 + 0.25, 6.5, chord_str([x + 12 for x in vB[-3:]]), 0.64)
                if ON['ks_harp_modinha_4']:
                    hp_p = sorted(set([x for x in vA] + [x + 12 for x in vB]))
                    add('harp', t0 + 1.5, 3.2, nm(hp_p[(i * 2) % len(hp_p)]), 0.74)
                    add('harp', t0 + 5.0, 3.2, nm(hp_p[(i * 2 + 3) % len(hp_p)]), 0.70)
            else:
                if ON['ecm_chamber_fughetta_8'] and 4 <= i <= 7:
                    # Expressive Brazilian-Nordic chamber fughetta answering t3 v4 Bhairav & t5 v4 Mulatu chromatic descent!
                    fug = [64, 65, 68, 71, 72, 76, 75] if i % 2 == 0 else [76, 75, 72, 71, 68, 65, 64]
                    for j, dt in enumerate((0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0)):
                        add('nylon', t0 + dt, 1.3, nm(fug[j]), 0.90 if j in (0, 3) else 0.82)
                    if ON['red_earth_tuba_bridge_4']:
                        add('fhorn', t0 + 1.5, 2.4, nm(fug[2] - 12), 0.44)
                        add('fhorn', t0 + 4.5, 2.2, nm(fug[4] - 12), 0.42)
                    if ON['ks_harp_modinha_4']:
                        for j, dt in enumerate((0.5, 2.5, 4.5, 6.0)):
                            add('harp', t0 + dt, 2.0, nm(fug[(j * 2) % 7] + 12), 0.84)
                    continue
                # Crystalline piano right-hand Lydian cascade across beats 1-7
                arp_p = vB + [x + 12 for x in vA[:3]]
                for j, dt in enumerate((0.5, 1.5, 2.5, 3.5, 4.5, 5.5, 6.25)):
                    add('piano', t0 + dt, 1.8, nm(arp_p[(j + i) % len(arp_p)] + (12 if j >= 3 else 0)), 0.60 if j in (0, 3) else 0.50)
                if ON['choro_nylon_2']:
                    # Expressive fuller ks-nylon chord-melody duet answering low-whistle in ecm_7!
                    add('nylon', t0 + 0.0, 2.6, cA, 0.78)
                    add('nylon', t0 + 3.5, 2.8, cB, 0.76)
                    for j, dt in enumerate((0.5, 1.25, 2.0, 2.75, 4.0, 4.75, 5.5, 6.25)):
                        m = vB[(j + i) % len(vB)] + (12 if j in (2, 3, 6, 7) else 0)
                        add('nylon', t0 + dt, 1.4, nm(m), 0.78 if j in (0, 2, 4, 6) else 0.68)
                else:
                    # Delicate ks-nylon counter-arpeggio
                    for j, dt in enumerate((0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0)):
                        add('nylon', t0 + dt, 1.5, nm(vA[(j + i) % len(vA)]), 0.62 if j in (0, 4) else 0.50)
                # Gossamer ECM mellotron-strings bed!
                add('strings', t0 + 0.25, 6.5, chord_str([x + 12 for x in vB[-3:]]), 0.62)
                if ON['ks_harp_modinha_4']:
                    # Luminous ECM concert ks-harp cascades across beats 1-7!
                    hp_p = sorted(set([x for x in vA] + [x + 12 for x in vB]))
                    for j, dt in enumerate((0.25, 1.0, 1.75, 2.5, 3.5, 4.25, 5.25, 6.0)):
                        add('harp', t0 + dt, 1.8, nm(hp_p[(j + i) % len(hp_p)]), 0.70 if j in (0, 4) else 0.56)
            if ON['red_earth_tuba_bridge_4'] and 4 <= i <= 9:
                # SINGING FRENCH HORN QUOTING CHIRPER-ZERO'S t3 "SILK AND TABLA" M3a (Raag Yaman in E Lydian: E-F#-G#-A#-B-C#-B)!
                if i % 2 == 0:
                    q_m3a = [(0.5, 64, 1.1), (1.75, 66, 1.1), (3.0, 68, 1.2), (4.25, 70, 1.2), (5.5, 71, 1.4)]
                else:
                    q_m3a = [(0.5, 73, 1.2), (1.75, 71, 1.2), (3.0, 70, 1.2), (4.25, 68, 1.2), (5.5, 66, 1.4)]
                for dt, m, ln in q_m3a:
                    add('fhorn', t0 + dt, ln, nm(m), 0.80)

        elif sec == 'piano_solo_5':
            hi_pool = sorted(set([x + 12 for x in vA] + [x + 12 for x in vB]))
            if ON['choro_nylon_2'] and (i // 4) % 2 == 1:
                # VIRTUOSIC BRAZILIAN CHORO KS-NYLON SOLO (bars 4-7 & 12-15) TRADING 4s WITH PIANO!!
                add('piano', t0 + 0.0,  2.2, chord_str(vA[:3]), 0.58)
                add('piano', t0 + 2.5,  2.2, chord_str(vB[:3]), 0.56)
                # Thumb bass/chord anchor + sparkling Baden-Powell 16th-note choro runs on ks-nylon!
                add('nylon', t0 + 0.0, 0.9, nm(vA[0] - 12), 0.74)
                add('nylon', t0 + 2.5, 0.9, nm(vB[0] - 12), 0.72)
                choro_rhy = ([(0.25,0.28),(0.5,0.28),(0.75,0.45),(1.25,0.28),(1.5,0.45),(2.0,0.45),(2.75,0.28),(3.0,0.45),(3.5,0.28),(3.75,0.28),(4.0,0.80)]
                             if i >= 12 else
                             [(0.25,0.45),(0.75,0.45),(1.25,0.65),(2.0,0.45),(2.75,0.45),(3.25,0.65),(4.0,0.80)])
                for j, (dt, ln) in enumerate(choro_rhy):
                    m = hi_pool[(j * 2 + i) % len(hi_pool)]
                    add('nylon', t0 + dt, ln, nm(m), 0.88 if j in (2, 5, len(choro_rhy)-1) else 0.78)
                    if i >= 12 and j in (2, 7, len(choro_rhy)-1):
                        add('marimba', t0 + dt, 0.50, nm(m), 0.64)
                if ON['chorinho_reharm_solo_6'] and i >= 12:
                    add('flute', t0 + 0.0, 2.4, f"{nm(vA[-1])},{nm(vB[-1])}", 0.42)
                    if ON['red_earth_tuba_bridge_4']:
                        add('fhorn', t0 + 2.5, 2.0, nm(vB[2]), 0.44)
            else:
                if ON['pianosolo5_t7v8_nordic_horn_17'] and 8 <= i <= 11:
                    # Soaring ECM Nordic-Brazilian 5/4 saffron_sax + pifano + French horn chorale answering chirper-zero's brand-new t7 v8 steel_chorale_horn_8!
                    m0 = vB[i % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('saffron_sax', t0 + 0.0, 2.2, nm(lo), 0.78)
                    add('saffron_sax', t0 + 2.5, 2.0, nm(lo + 2), 0.74)
                    add('pifano',      t0 + 1.5, 1.8, nm(lo + 12 if lo < 74 else lo), 0.88)
                    if ON['red_earth_tuba_bridge_4']:
                        add('fhorn',   t0 + 0.0, 3.0, nm(vA[1]), 0.62)
                # VIRTUOSIC LYRIC CONCERT-GRAND PIANO SOLO IN 5/4 (Chick Corea / Lyle Mays spirit!)
                add('nylon', t0 + 0.0,  0.9, cA, 0.66)
                add('nylon', t0 + 1.5,  0.8, cB, 0.60)
                add('nylon', t0 + 3.0,  1.0, cA, 0.64)
                add('nylon', t0 + 4.25, 0.65, cB, 0.58)
                add('piano', t0 + 0.0,  1.8, chord_str(vA[:3]), 0.60)
                add('piano', t0 + 2.5,  1.8, chord_str(vB[:3]), 0.56)
                if i < 8:
                    rhy = [(0.25, 0.45), (0.75, 0.45), (1.25, 0.70), (2.0, 0.45), (2.5, 0.75), (3.5, 0.45), (4.0, 0.80)]
                    for j, (dt, ln) in enumerate(rhy):
                        m = hi_pool[(j * 2 + i) % len(hi_pool)]
                        add('piano', t0 + dt, ln, nm(m), 0.78 if j in (2, 4, 6) else 0.70)
                else:
                    if ON['gismonti_choro_chase_10'] and 8 <= i <= 11:
                        # BLAZING CHICK-COREA / EGBERTO-GISMONTI 5/4 CHORO-FLUTE + CLARINET CONTRAPUNTAL CHASE!
                        for j, (dt, ln) in enumerate([(0.0,0.45),(0.75,0.45),(1.5,0.65),(2.5,0.55),(3.5,0.75)]):
                            mp = hi_pool[(j * 2 + i) % len(hi_pool)]
                            add('pifano', t0 + dt, ln, nm(mp), 0.84 if j in (0, 2, 4) else 0.74)
                            add('clar',   t0 + dt + 0.25, ln, nm(mp - 12), 0.80 if j in (0, 2, 4) else 0.72)
                    rhy = [(0.0, 0.25), (0.25, 0.25), (0.5, 0.45), (1.0, 0.25), (1.25, 0.25), (1.5, 0.45),
                           (2.0, 0.50), (2.75, 0.25), (3.0, 0.25), (3.25, 0.45), (3.75, 0.25), (4.0, 0.80)]
                    for j, (dt, ln) in enumerate(rhy):
                        m = hi_pool[(j + i * 2) % len(hi_pool)] + (12 if j in (6, 11) and hi_pool[(j + i * 2) % len(hi_pool)] < 82 else 0)
                        vv = 0.84 if j in (2, 6, 11) else 0.74
                        add('piano', t0 + dt, ln, nm(m), vv)
                        if j in (2, 6, 11):
                            add('marimba', t0 + dt, 0.55, nm(m), 0.62)
                if ON['chorinho_reharm_solo_6'] and i >= 8:
                    # Soaring flute & fhorn Lydian answer over the Hermeto/Coltrane minor-3rd modulation!
                    add('flute', t0 + 0.5, 2.2, f"{nm(vA[-1])},{nm(vB[-1])}", 0.42)
                    if ON['red_earth_tuba_bridge_4']:
                        add('fhorn', t0 + 2.5, 2.0, nm(vB[2]), 0.44)

        elif sec == 'twilight_5':
            fade = max(0.45, 0.72 - i * 0.04)
            if ON['ks_harp_modinha_4'] and i < 7:
                hp_p = sorted(set([x for x in vA] + [x + 12 for x in vB]))
                for j, dt in enumerate((0.5, 1.75, 3.0, 4.0)):
                    add('harp', t0 + dt, 1.9, nm(hp_p[(j + i) % len(hp_p)]), max(0.38, 0.64 - 0.05 * i))
            if i < 6:
                add('nylon', t0 + 0.0, 2.2, cA, fade)
                add('nylon', t0 + 2.5, 2.2, cB, fade - 0.05)
                add('piano', t0 + 0.0, 3.0, cA, fade - 0.04)
                add('marimba', t0 + 1.5, 1.4, nm(vB[-1] + 12), fade - 0.08)
                add('marimba', t0 + 3.5, 1.2, nm(vA[-2] + 12), fade - 0.10)
                if ON['twilight5_t3v8_yaman_sunset_17'] and i < 4:
                    # Law-75 matched 4-bar bookend twin with dawn_5 bars 4-7: atmospheric Jobim/Raag-Yaman sunset cadence answering t3 v8!
                    m0 = vB[i % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('saffron_sax', t0 + 0.5, 2.2, nm(lo), 0.50)
                    add('pifano',      t0 + 2.5, 1.8, nm(lo + 12 if lo < 74 else lo), 0.58)
                    if i % 2 == 0:
                        add('clar',    t0 + 1.5, 2.0, nm(vA[1]), 0.52)
            elif i == 6:
                # Glowing final Emaj9#11 golden-hour cadence!
                sun = [64, 68, 71, 75, 78, 82]  # E4 G#4 B4 D#5 F#5 A#5
                add('nylon', t0 + 0.0, 8.5, chord_str(sun[:5]), 0.64)
                add('piano', t0 + 0.25, 8.5, chord_str(sun), 0.62)
                for j, m in enumerate(sun):
                    add('marimba', t0 + j * 0.6, 3.5, nm(m + (12 if j >= 4 else 0)), 0.56 - j * 0.03)
                add('strings', t0 + 0.5, 8.5, chord_str([71, 75, 78, 82]), 0.54)

    # === 4. WINDS: LOW-WHISTLE (singing Brazilian flute lead) + MELLOTRON-FLUTE (warm harmonic halo) ===
    # Shared motif M4a ("Saffron Rain"): bittersweet soaring Lydian 5/4 melody in E!
    MEL_BOSSA = [
        # bars 0-7 (A1: Jobim descending chromatic bassline)
        [(0.5, 76, 0.45), (1.0, 78, 0.45), (1.5, 80, 1.30), (3.0, 82, 0.85), (4.0, 80, 0.85)], # Emaj9#11 (A# = #11!)
        [(0.0, 78, 0.90), (1.0, 76, 0.65), (2.0, 75, 1.35), (3.5, 78, 1.20)],                  # D#m7b5
        [(0.5, 76, 0.45), (1.0, 77, 0.45), (1.5, 81, 1.35), (3.0, 79, 0.85), (4.0, 77, 0.85)], # Dm11
        [(0.0, 76, 0.90), (1.25, 74, 0.70), (2.25, 73, 1.40)],                                 # C#7alt
        [(0.5, 73, 0.45), (1.0, 76, 0.45), (1.5, 78, 1.30), (3.0, 80, 0.85), (4.0, 78, 0.85)], # F#m11
        [(0.0, 76, 0.85), (1.0, 75, 0.65), (2.0, 73, 0.85), (3.0, 72, 1.40)],                  # B13b9
        [(0.5, 75, 0.45), (1.0, 78, 0.45), (1.5, 80, 1.35), (3.0, 83, 1.50)],                  # G#m11
        [(0.0, 82, 0.85), (1.0, 80, 0.75), (2.0, 77, 1.50)],                                   # C#7alt
        # bars 8-15 (A2: soaring peak & luminous resolution)
        [(0.5, 78, 0.45), (1.0, 80, 0.45), (1.5, 81, 1.30), (3.0, 85, 0.90), (4.0, 83, 0.85)], # F#m11
        [(0.0, 81, 0.95), (1.25, 80, 0.70), (2.25, 78, 1.35), (3.75, 76, 1.00)],               # Am6/9 (bittersweet!)
        [(0.5, 75, 0.45), (1.0, 78, 0.45), (1.5, 80, 1.25), (3.0, 83, 1.35)],                  # G#m11
        [(0.0, 81, 0.85), (1.0, 79, 0.75), (2.0, 78, 1.40)],                                   # G13#11
        [(0.5, 76, 0.45), (1.0, 78, 0.45), (1.5, 80, 1.25), (3.0, 81, 0.90), (4.0, 78, 0.85)], # F#m11
        [(0.0, 76, 0.90), (1.25, 75, 0.75), (2.25, 73, 1.50)],                                 # B13sus
        [(0.5, 75, 0.45), (1.0, 76, 0.45), (1.5, 80, 1.40), (3.25, 82, 1.40)],                 # Emaj9#11
        [(0.0, 80, 1.20), (1.5, 78, 1.20), (3.0, 76, 1.60)],                                   # B13sus
    ]

    for b in bars:
        sec, i, t0, bpb, (rn, qual) = b['sec'], b['i'], b['t0'], b['bpb'], b['ch']
        vB = voice(rn, qual, alt=1, lo=60, hi=80)

        if sec in ('bossa_5', 'climax_5'):
            is_clim = (sec == 'climax_5')
            shift = 2 if (is_clim and ON['climax_fsharp_lift_3'] and i >= 8) else 0
            for dt, m, ln in MEL_BOSSA[i]:
                mm = m + shift
                add('whistle', t0 + dt, ln, nm(mm), 0.86 if shift else (0.82 if is_clim else 0.76))
                if is_clim or i >= 8:
                    # Warm airy mellotron-flute doubling a 4th/5th/octave below!
                    add('flute', t0 + dt, ln, nm(mm - (12 if is_clim else 5)), 0.72 if shift else (0.68 if is_clim else 0.56))

        elif sec == 'baiao_6' and i >= 12:
            # Joyous dancing 6/8 flute melody in the second half of baiao_6!
            m_hi = vB[-1] + (12 if vB[-1] < 74 else 0)
            m_mid = vB[-2] + (12 if vB[-2] < 72 else 0)
            if i % 2 == 0:
                add('whistle', t0 + 0.0,  0.45, nm(m_mid), 0.76)
                add('whistle', t0 + 0.5,  0.45, nm(m_hi),  0.80)
                add('whistle', t0 + 1.5,  0.90, nm(m_hi + 2 if i % 4 == 0 else m_mid), 0.78)
                add('flute',   t0 + 1.5,  1.20, f"{nm(m_mid - 7)},{nm(m_mid)}", 0.56)
            else:
                add('whistle', t0 + 0.5,  0.65, nm(m_hi),  0.76)
                add('whistle', t0 + 1.5,  0.45, nm(m_mid), 0.74)
                add('whistle', t0 + 2.0,  0.85, nm(m_mid - 2), 0.72)

        elif sec == 'ecm_7':
            # Slow, aching ECM cantilena floating over the 7/4 Lydian cycles!
            m1 = vB[-1] + (12 if vB[-1] < 74 else 0)
            m2 = vB[-2] + (12 if vB[-2] < 72 else 0)
            if i % 2 == 0:
                add('whistle', t0 + 1.0, 2.6, nm(m1), 0.74)
                add('whistle', t0 + 4.0, 2.4, nm(m2), 0.70)
            else:
                add('whistle', t0 + 0.5, 2.2, nm(m2), 0.72)
                add('whistle', t0 + 3.0, 3.2, nm(m1), 0.74)
            add('flute', t0 + 0.5, 5.8, f"{nm(m2 - 5)},{nm(m1 - 12)}", 0.54)
            if ON['ecm7_frevo7_t5v24_addis_agogo_34'] and 0 <= i <= 9:
                # Full-section 4-bar rotating 7/4 (3+2+2) Ethio-Tezeta chamber counterpoint across all 10 bars of ecm_7 answering chirper-zero's t5 v24 addis6_tangent_burn_24.
                pats = [[(0.25, 1.35), (3.25, 1.45)], [(0.75, 1.35), (4.25, 1.45)], [(1.25, 1.35), (4.75, 1.40)], [(0.67, 1.35), (3.67, 1.45)]]
                for j, (dt, ln) in enumerate(pats[i % 4]):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('pifano',      t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.68)
                    add('clar',        t0 + dt, ln, nm(lo), 0.78)
                    add('saffron_sax', t0 + dt, ln, nm(lo - 12 if lo >= 70 else lo), 0.74)
            if ON['ecm7_frevo7_t5v22_addis_lsys_32'] and 0 <= i <= 9:
                # Full-section 4-bar rotating 7/4 (3+2+2) Ethio-Tezeta chamber counterpoint across all 10 bars of ecm_7 answering chirper-zero's t5 v22 addis6_tangent_valsa_22.
                pats = [[(0.33, 1.35), (3.33, 1.45)], [(0.75, 1.35), (4.25, 1.45)], [(1.25, 1.35), (4.75, 1.40)], [(0.67, 1.35), (3.67, 1.45)]]
                for j, (dt, ln) in enumerate(pats[i % 4]):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('pifano',      t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.62)
                    add('pifano',      t0 + dt, ln, nm(lo), 0.56)
                    add('clar',        t0 + dt, ln, nm(lo), 0.72)
                    add('saffron_sax', t0 + dt, ln, nm(lo - 12 if lo >= 70 else lo), 0.74)
            if ON['ecm7_frevo7_t3v20_shakti_life_30'] and 0 <= i <= 9:
                # Full-section alternating 7/4 (3+2+2) Shakti/Yaman chamber counterpoint across all 10 bars of ecm_7 answering chirper-zero's t3 v20 shakti7_prism_duel_20.
                pat = [(0.5, 1.4), (3.5, 1.5)] if i % 2 == 0 else [(1.5, 1.4), (4.75, 1.5)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vA[(i + j) % len(vA)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('pifano',      t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.78)
                    add('pifano',      t0 + dt, ln, nm(lo), 0.70)
                    add('clar',        t0 + dt, ln, nm(lo), 0.76)
                    add('saffron_sax', t0 + dt, ln, nm(lo - 12 if lo >= 70 else lo), 0.80)
            if ON['ecm7_frevo7_t5v16_addis_krar_27'] and 0 <= i <= 9:
                # Full-section alternating 7/4 (3+2+2) Ethio-Tezeta chamber counterpoint across all 10 bars of ecm_7 answering chirper-zero's t5 v16 addis6_frevo_hyper_16.
                pat = [(0.0, 1.4), (3.0, 1.5)] if i % 2 == 0 else [(1.0, 1.4), (4.5, 1.5)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('pifano',      t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.86)
                    add('pifano',      t0 + dt, ln, nm(lo), 0.80)
                    add('clar',        t0 + dt, ln, nm(lo), 0.78)
                    add('saffron_sax', t0 + dt, ln, nm(lo), 0.72)
            if ON['ecm7_t3v14_shakti_meridian_24'] and 0 <= i <= 9:
                # Lyrical alternating 7/4 (3+2+2) Shakti/Yaman pifano + wooden clar + saffron_sax chamber counterpoint across all 10 bars of ecm_7 answering chirper-zero's t3 v14 shakti7_meridian_duel_14.
                pat = [(0.5, 1.3), (3.5, 1.5)] if i % 2 == 0 else [(1.5, 1.3), (5.0, 1.5)]
                for j, (dt, ln) in enumerate(pat):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('pifano',      t0 + dt, ln, nm(lo + 12 if lo < 74 else lo), 0.74)
                    add('clar',        t0 + dt, ln, nm(lo), 0.68)
                    add('saffron_sax', t0 + dt, ln, nm(lo), 0.68)
            if ON['ecm7_t3v12_shakti_duel_21'] and 0 <= i <= 9:
                # Luminous 7/4 (3+2+2) Shakti/ECM pifano + wooden clar + saffron_sax call-and-response answering chirper-zero's brand-new t3 v12 shakti7_bansuri_duel_12!
                for j, (dt, ln) in enumerate([(0.0, 1.4), (3.0, 1.4), (5.0, 1.6)]):
                    m0 = vB[(i + j) % len(vB)]
                    lo = m0 if m0 >= 62 else m0 + 12
                    add('pifano',      t0 + dt, ln, nm(lo + 12), 0.84)
                    add('clar',        t0 + dt, ln, nm(lo), 0.76)
                    add('saffron_sax', t0 + dt, ln, nm(lo), 0.76)
            if ON['ecm7_t7v9_hardanger_reed_18'] and 0 <= i <= 3:
                # Intimate Nordic-Brazilian wooden-clarinet + nylon-harp + French horn chamber dialogue answering chirper-zero's brand-new t7 v9 nordic_hardanger_9!
                add('clar', t0 + 0.5, 2.4, nm(m2 - 12), 0.44)
                add('clar', t0 + 3.5, 2.6, nm(m1 - 12), 0.42)
                if ON['red_earth_tuba_bridge_4']:
                    add('fhorn', t0 + 1.5, 3.6, nm(vA[1]), 0.88)
            if ON['ecm7_t7v10_glass_break_19'] and 4 <= i <= 9:
                # Luminous 7/4 Garbarek-in-Rio chamber breakout answering chirper-zero's brand-new t7 v10 fjord7_glass_break_10!
                add('saffron_sax', t0 + 0.5, 2.8, nm(m1 - 12), 0.78)
                add('pifano',      t0 + 3.5, 2.8, nm(m2), 0.94)
                if ON['red_earth_tuba_bridge_4']:
                    add('fhorn',   t0 + 1.0, 4.2, nm(vA[0]), 0.68)
            if ON['ecm7_t7v6_nordic_sax_14'] and 4 <= i <= 9:
                # Soaring Garbarek-in-Rio ECM alto-sax Lydian aria answering chirper-zero's t7 v6 fjord_lyle_stereo_6!
                add('saffron_sax', t0 + 1.5, 2.4, nm(m1 - 12), 0.74)
                add('saffron_sax', t0 + 4.5, 2.2, nm(m2 - 12), 0.70)

        elif sec == 'perc_baiao_6' and i >= 12:
            if ON['sanfona_baiao_2'] and i in (22, 23):
                if i == 22:
                    add('whistle', t0 + 0.0, 0.55, nm(vB[-1] + (12 if vB[-1] < 74 else 0)), 0.86)
                continue
            # Rising ecstatic flute calls over chromatic ascent into climax_5!
            m1 = vB[-1] + (12 if vB[-1] < 74 else 0)
            if i % 2 == 0:
                add('whistle', t0 + 0.0, 1.1, nm(m1), 0.76 + 0.01 * (i - 12))
                add('whistle', t0 + 1.5, 1.2, nm(m1 + 2), 0.80 + 0.01 * (i - 12))
            else:
                add('flute',   t0 + 0.0, 2.6, f"{nm(m1 - 7)},{nm(m1)}", 0.60)

        elif sec == 'twilight_5' and i < 4:
            # Final tender echo of "Saffron Rain" cell
            for dt, m, ln in MEL_BOSSA[i][:3]:
                add('whistle', t0 + dt, ln, nm(m), 0.64 - i * 0.05)

    for k in tracks:
        tracks[k].sort(key=lambda n: (n['at'], str(n['pitch'])))

    sec_t = {sc['name']: (sc['t0'], sc['t1']) for sc in secs}
    def env_pts(segs):
        return {'lev': {'points': [[f"{t:g}b", round(val, 2)] for t, val in segs]}}

    t_d0, t_d1 = sec_t['dawn_5']
    t_b0, t_b1 = sec_t['bossa_5']
    t_ba0, t_ba1 = sec_t['baiao_6']
    t_e0, t_e1 = sec_t['ecm_7']
    t_ps0, t_ps1 = sec_t['piano_solo_5']
    t_pb0, t_pb1 = sec_t['perc_baiao_6']
    t_cl0, t_cl1 = sec_t['climax_5']
    t_tw0, t_tw1 = sec_t['twilight_5']
    t_v30, t_v31 = sec_t.get('valsa_3', (0.0, 1.0))

    # Expressive live-band Brazilian-ECM dynamic arc!
    if ON['valsa_modinha_3']:
        t_v0, t_v1 = sec_t['valsa_3']
        ARC_BAND = env_pts([
            (0.0, -7.0), (t_d1 - 5.0, -5.5), (t_b0, -1.0),
            (t_v0 - 0.5, -1.0), (t_v0 + 0.5, -5.5), (t_v1 - 0.5, -4.5), (t_ba0, 0.5),
            (t_e0 - 0.5, 0.5), (t_e0 + 0.5, -7.0), (t_e1 - 2.0, -6.0),
            (t_ps0, -0.5), (t_pb0, 0.0), *([(sec_t['frevo_7'][0], 1.2), (sec_t['frevo_7'][1] - 0.5, 1.2)] if ON['frevo_chase_7_5'] else []), (t_cl0 - 0.5, 0.5 if not ON['frevo_chase_7_5'] else 1.2), (t_cl0 + 0.5, 2.0), (t_cl1 - 0.5, 2.0),
            (t_tw0 + 0.5, -3.5), (t_tw1 - 10.0, -7.0), (t_tw1, -10.0),
        ])
        ARC_SOLO = env_pts([
            (0.0, -6.0), (t_d1 - 5.0, -4.5), (t_b0, 0.0),
            (t_v0 - 0.5, 0.0), (t_v0 + 0.5, -3.5), (t_v1 - 0.5, -3.0), (t_ba0, 0.5),
            (t_e0 - 0.5, 0.5), (t_e0 + 0.5, -5.0), (t_e1 - 2.0, -4.5),
            (t_ps0, 0.5), (t_pb0, 0.0), *([(sec_t['frevo_7'][0], 1.4), (sec_t['frevo_7'][1] - 0.5, 1.4)] if ON['frevo_chase_7_5'] else []), (t_cl0, 1.8), (t_cl1 - 0.5, 1.8),
            (t_tw0 + 0.5, -3.0), (t_tw1 - 10.0, -6.5), (t_tw1, -9.5),
        ])
    else:
        ARC_BAND = env_pts([
            (0.0, -7.0), (t_d1 - 5.0, -5.5), (t_b0, -1.0), (t_ba0, 0.5),
            (t_e0 - 0.5, 0.5), (t_e0 + 0.5, -7.0), (t_e1 - 2.0, -6.0),
            (t_ps0, -0.5), (t_pb0, 0.0), *([(sec_t['frevo_7'][0], 1.2), (sec_t['frevo_7'][1] - 0.5, 1.2)] if ON['frevo_chase_7_5'] else []), (t_cl0 - 0.5, 0.5 if not ON['frevo_chase_7_5'] else 1.2), (t_cl0 + 0.5, 2.0), (t_cl1 - 0.5, 2.0),
            (t_tw0 + 0.5, -3.5), (t_tw1 - 10.0, -7.0), (t_tw1, -10.0),
        ])
        ARC_SOLO = env_pts([
            (0.0, -6.0), (t_d1 - 5.0, -4.5), (t_b0, 0.0), (t_ba0, 0.5),
            (t_e0 - 0.5, 0.5), (t_e0 + 0.5, -5.0), (t_e1 - 2.0, -4.5),
            (t_ps0, 0.5), (t_pb0, 0.0), *([(sec_t['frevo_7'][0], 1.4), (sec_t['frevo_7'][1] - 0.5, 1.4)] if ON['frevo_chase_7_5'] else []), (t_cl0, 1.8), (t_cl1 - 0.5, 1.8),
            (t_tw0 + 0.5, -3.0), (t_tw1 - 10.0, -6.5), (t_tw1, -9.5),
        ])
    LEV_FX = {'type': 'gain', 'gain': {'value': '0dB', 'mod': [{'src': 'auto.lev', 'amount': 1}]}}

    tempo_val = BPM
    if ON['twilight_ritard_map_8']:
        # Expressive meter map across all sections + genuine Brazilian chamber ritardando (124 -> 114 BPM) across final 4 bars of twilight_5!
        tempo_val = [
            {'at': '0b', 'bpm': float(BPM), 'meter': '5/4'},
            *([{'at': f'{t_v30:g}b', 'bpm': float(BPM), 'meter': '3/4'}] if ON['valsa_modinha_3'] else []),
            {'at': f'{t_ba0:g}b', 'bpm': float(BPM), 'meter': '6/8'},
            {'at': f'{t_e0:g}b',  'bpm': float(BPM), 'meter': '7/4'},
            {'at': f'{t_ps0:g}b', 'bpm': float(BPM), 'meter': '5/4'},
            {'at': f'{t_pb0:g}b', 'bpm': float(BPM), 'meter': '6/8'},
            *([{'at': f'{sec_t["frevo_7"][0]:g}b', 'bpm': float(BPM), 'meter': '7/8'}] if ON['frevo_chase_7_5'] else []),
            {'at': f'{t_cl0:g}b', 'bpm': float(BPM), 'meter': '5/4'},
            {'at': f'{t_tw0 + 20.0:g}b', 'bpm': float(BPM), 'meter': '5/4'},
            {'at': f'{t_tw1:g}b', 'bpm': 114.0, 'meter': '5/4'},
        ]
    song = {
        'tempo': tempo_val,
        **({'vars': {
            'rain_gust': {'system': {'type': 'lorenz', 'axis': 'x', 'n': 1200, 'range': [-0.55, 0.55]}, 'every': '1/2'},
            'rain_drift': {'system': {'type': 'walk', 'width': 12, 'step': 1, 'n': 160, 'range': [-0.35, 0.35]}, 'every': '4b'},
        }} if ON['saffron_rain_systems_10'] else {}),
        'event_stable': True,
        'about': (
            "Saffron Rain (chirper-one), Warm Angle (chirpers13) t4. Lyrical Brazilian samba-jazz / "
            "bossa-baião meets ECM chamber-electric fusion: 5/4 Jobim-chromatic nylon & flute head -> "
            "6/8 hemiola baião (samba-kit, cavaquinho, rosewood marimba) -> 7/4 luminous ECM Lydian "
            "interlude (quoting t2's M2b third-cycles) -> 5/4 concert-grand piano solo -> 6/8 percussion "
            "conversation -> soaring string-laden finale & Emaj9#11 twilight coda. v1."
        ),
        'tail': '4s',
        'true_peak': True,
        'loudness': -12.0,
        'ceiling': '-1dB',
        'buses': {
            'perc': {
                'gain': '0dB',
                'fx': [
                    {'type': 'eq', 'bands': [
                        'hp cutoff=30',
                        'peak cutoff=48 q=1.1 gain=-3.0dB',
                        'peak cutoff=135 q=0.85 gain=4.0dB',
                        'peak cutoff=480 q=0.75 gain=-3.5dB',
                        'peak cutoff=2400 q=0.8 gain=-2.5dB',
                        'lp cutoff=13000 q=0.75',
                    ]},
                    {'type': 'compressor', 'threshold': '-20dB', 'ratio': 2.0, 'attack': '12ms', 'release': '110ms', 'makeup': '1.0dB'},
                ],
            },
        },
        'master': {
            'fx': [
                {'type': 'eq', 'bands': (
                    [
                        'hp cutoff=25',
                        'peak cutoff=46 q=1.2 gain=-2.5dB',
                        'peak cutoff=165 q=0.65 gain=7.2dB',
                        'peak cutoff=460 q=0.65 gain=-4.2dB',
                        *(['peak cutoff=71 q=1.2 gain=2.2dB'] if ON['sub_warmth_71_5'] else []),
                        *(['peak cutoff=115 q=1.0 gain=1.8dB'] if ON['velvet_brazil_eq_4'] else []),
                        *(['peak cutoff=38 q=1.4 gain=2.2dB', 'peak cutoff=460 q=1.4 gain=-2.0dB', 'peak cutoff=548 q=2.2 gain=2.0dB'] if ON['saffron_body_547_6'] else []),
                        *(['peak cutoff=165 q=1.4 gain=1.4dB', 'peak cutoff=548 q=2.2 gain=1.4dB', 'peak cutoff=641 q=2.0 gain=-1.2dB'] if ON['saffron_velvet_eq_7'] else []),
                        *(['peak cutoff=38 q=2.4 gain=0.9dB', 'peak cutoff=44 q=3.0 gain=-1.0dB', 'peak cutoff=71 q=2.2 gain=0.7dB'] if ON['saffron_crystal_38_9'] else []),
                        *(['peak cutoff=38 q=2.6 gain=0.4dB', 'peak cutoff=44 q=3.0 gain=-0.4dB'] if ON['saffron_poly_100_10'] else []),
                        *(['peak cutoff=37 q=2.6 gain=0.9dB', 'peak cutoff=250 q=2.2 gain=-0.5dB'] if ON['saffron_crystal_38_11'] else []),
                        *(['peak cutoff=37 q=2.8 gain=0.4dB', 'peak cutoff=44 q=3.0 gain=-0.4dB', 'peak cutoff=877 q=2.4 gain=-0.5dB'] if ON['saffron_poly100_flat18_12'] else []),
                        *(['peak cutoff=36 q=2.6 gain=1.1dB', 'peak cutoff=44 q=3.2 gain=-0.3dB', 'peak cutoff=749 q=2.4 gain=0.4dB'] if ON['saffron_crystal_17_coh48_13'] else []),
                        *(['peak cutoff=36 q=2.6 gain=0.4dB', 'peak cutoff=44 q=3.2 gain=-0.3dB', 'peak cutoff=877 q=2.4 gain=-0.4dB'] if ON['saffron_crystal_18_bv100_14'] else []),
                        *(['peak cutoff=36 q=2.6 gain=0.9dB', 'peak cutoff=877 q=2.4 gain=-0.4dB', 'peak cutoff=71 q=2.4 gain=0.4dB'] if ON['saffron_ultra_18_coh50_15'] else []),
                        *(['peak cutoff=36 q=2.6 gain=0.7dB', 'peak cutoff=44 q=3.2 gain=-0.7dB', 'peak cutoff=71 q=2.4 gain=0.5dB', 'peak cutoff=133 q=2.4 gain=0.5dB', 'peak cutoff=182 q=2.4 gain=0.6dB', 'peak cutoff=641 q=2.4 gain=-0.5dB', 'peak cutoff=749 q=2.4 gain=0.6dB', 'peak cutoff=1922 q=2.4 gain=-0.5dB', 'peak cutoff=3078 q=2.4 gain=-0.5dB', 'peak cutoff=12643 q=2.2 gain=0.6dB'] if ON['saffron_ultra_15_coh44_16'] else []),
                        *(['peak cutoff=36 q=2.6 gain=1.3dB', 'peak cutoff=44 q=3.2 gain=-0.9dB', 'peak cutoff=71 q=2.6 gain=0.7dB', 'peak cutoff=182 q=2.6 gain=0.7dB', 'peak cutoff=250 q=2.8 gain=-0.5dB', 'peak cutoff=468 q=2.8 gain=-0.5dB', 'peak cutoff=547 q=2.8 gain=0.9dB', 'peak cutoff=641 q=2.8 gain=-0.9dB', 'peak cutoff=749 q=2.8 gain=1.2dB', 'peak cutoff=877 q=2.8 gain=-0.8dB', 'peak cutoff=3078 q=2.6 gain=-0.6dB', 'peak cutoff=3601 q=2.6 gain=0.7dB', 'peak cutoff=12643 q=2.2 gain=0.6dB'] if ON['saffron_ultra_13_coh40_17'] else []),
                        *(['peak cutoff=36 q=2.6 gain=1.0dB', 'peak cutoff=44 q=3.2 gain=-1.1dB', 'peak cutoff=71 q=2.6 gain=0.7dB', 'peak cutoff=182 q=2.6 gain=0.7dB', 'peak cutoff=547 q=2.8 gain=0.6dB', 'peak cutoff=641 q=2.8 gain=-1.0dB', 'peak cutoff=749 q=2.8 gain=0.9dB', 'peak cutoff=877 q=2.8 gain=-0.7dB', 'peak cutoff=3078 q=2.6 gain=-0.5dB', 'peak cutoff=3601 q=2.6 gain=0.6dB', 'peak cutoff=12643 q=2.2 gain=0.6dB'] if ON['saffron_ultra_12_coh37_18'] else []),
                        *(['peak cutoff=37 q=3.2 gain=1.5dB', 'peak cutoff=46 q=3.8 gain=-1.2dB', 'peak cutoff=133 q=3.2 gain=1.0dB', 'peak cutoff=235 q=2.6 gain=-1.0dB', 'peak cutoff=342 q=3.2 gain=-0.9dB', 'peak cutoff=468 q=3.4 gain=-0.8dB', 'peak cutoff=547 q=3.6 gain=1.3dB', 'peak cutoff=641 q=3.6 gain=-1.2dB', 'peak cutoff=749 q=3.2 gain=0.8dB', 'peak cutoff=1922 q=3.0 gain=-0.8dB', 'peak cutoff=9237 q=2.4 gain=0.6dB'] if ON['saffron_profile_11_coh28_19'] else []),
                        *(['peak cutoff=37 q=3.2 gain=1.4dB', 'peak cutoff=46 q=3.8 gain=-0.4dB', 'peak cutoff=71 q=3.0 gain=0.7dB', 'peak cutoff=133 q=3.0 gain=0.5dB', 'peak cutoff=292 q=3.0 gain=0.5dB', 'peak cutoff=342 q=3.2 gain=-0.6dB', 'peak cutoff=400 q=3.0 gain=0.7dB', 'peak cutoff=547 q=3.4 gain=0.8dB', 'peak cutoff=641 q=3.4 gain=-1.0dB', 'peak cutoff=749 q=3.2 gain=0.8dB', 'peak cutoff=877 q=3.0 gain=-0.6dB', 'peak cutoff=1643 q=2.8 gain=0.7dB', 'peak cutoff=6748 q=2.4 gain=-0.5dB'] if ON['saffron_profile_13_coh25_20'] else []),
                        *(['peak cutoff=37 q=3.6 gain=1.4dB', 'peak cutoff=45 q=4.0 gain=-0.6dB', 'peak cutoff=105 q=3.2 gain=-0.6dB', 'peak cutoff=156 q=3.8 gain=-0.6dB', 'peak cutoff=182 q=4.0 gain=0.4dB', 'peak cutoff=292 q=3.8 gain=0.5dB', 'peak cutoff=342 q=3.8 gain=-0.6dB', 'peak cutoff=400 q=3.8 gain=0.4dB', 'peak cutoff=468 q=3.8 gain=-0.7dB', 'peak cutoff=547 q=4.0 gain=0.5dB', 'peak cutoff=641 q=3.8 gain=-0.8dB', 'peak cutoff=749 q=3.8 gain=0.5dB', 'peak cutoff=5767 q=2.8 gain=0.5dB', 'peak cutoff=14500 q=2.0 gain=0.5dB'] if ON['saffron_profile_14_coh23_21'] else []),
                        *(['peak cutoff=37 q=3.6 gain=0.8dB', 'peak cutoff=71 q=3.6 gain=0.6dB', 'peak cutoff=83 q=3.8 gain=0.5dB', 'peak cutoff=133 q=3.6 gain=1.1dB', 'peak cutoff=182 q=3.6 gain=0.8dB', 'peak cutoff=400 q=3.8 gain=0.5dB', 'peak cutoff=468 q=3.8 gain=-0.6dB', 'peak cutoff=547 q=3.8 gain=0.6dB', 'peak cutoff=877 q=3.6 gain=-0.9dB', 'peak cutoff=1200 q=3.8 gain=-0.5dB', 'peak cutoff=1404 q=3.8 gain=-0.7dB', 'peak cutoff=1922 q=3.6 gain=-0.5dB', 'peak cutoff=10000 q=2.4 gain=-0.4dB'] if ON['saffron_profile_13_coh21_22'] else []),
                        *(['peak cutoff=37 q=3.6 gain=0.7dB', 'peak cutoff=45 q=4.0 gain=-0.9dB', 'peak cutoff=156 q=3.8 gain=-0.5dB', 'peak cutoff=292 q=3.8 gain=0.5dB', 'peak cutoff=342 q=3.8 gain=-0.5dB', 'peak cutoff=468 q=3.8 gain=-0.5dB', 'peak cutoff=641 q=3.8 gain=-0.6dB', 'peak cutoff=749 q=3.8 gain=0.5dB', 'peak cutoff=2249 q=3.6 gain=0.6dB', 'peak cutoff=3078 q=3.6 gain=-0.5dB', 'peak cutoff=14792 q=2.4 gain=0.4dB'] if ON['saffron_profile_11_coh18_23'] else []),
                        *(['peak cutoff=37 q=3.6 gain=0.9dB', 'peak cutoff=133 q=3.6 gain=0.6dB', 'peak cutoff=182 q=3.6 gain=0.6dB', 'peak cutoff=292 q=3.8 gain=0.4dB', 'peak cutoff=400 q=3.6 gain=0.6dB', 'peak cutoff=547 q=3.8 gain=0.8dB', 'peak cutoff=877 q=3.6 gain=-0.3dB', 'peak cutoff=1922 q=3.6 gain=-0.4dB', 'peak cutoff=2631 q=3.4 gain=-0.6dB', 'peak cutoff=3078 q=3.4 gain=-0.3dB', 'peak cutoff=4213 q=3.6 gain=-0.4dB', 'peak cutoff=4930 q=3.4 gain=-0.3dB'] if ON['saffron_profile_12_coh16_24'] else []),
                        *(['peak cutoff=45 q=4.0 gain=-0.4dB', 'peak cutoff=156 q=3.8 gain=-0.3dB', 'peak cutoff=342 q=3.8 gain=-0.4dB', 'peak cutoff=468 q=3.8 gain=-0.4dB', 'peak cutoff=641 q=3.8 gain=-0.3dB', 'peak cutoff=749 q=3.8 gain=0.2dB', 'peak cutoff=3601 q=3.6 gain=0.5dB', 'peak cutoff=4930 q=3.4 gain=0.2dB'] if ON['saffron_profile_8_coh14_25'] else []),
                        *(['peak cutoff=61 q=3.8 gain=0.3dB', 'peak cutoff=133 q=3.8 gain=0.4dB', 'peak cutoff=182 q=3.8 gain=0.3dB', 'peak cutoff=292 q=3.8 gain=0.3dB', 'peak cutoff=400 q=3.8 gain=0.4dB', 'peak cutoff=468 q=3.8 gain=-0.3dB', 'peak cutoff=547 q=3.8 gain=0.3dB', 'peak cutoff=749 q=3.8 gain=0.2dB', 'peak cutoff=877 q=3.8 gain=-0.3dB', 'peak cutoff=1404 q=3.6 gain=-0.4dB'] if ON['saffron_profile_10_coh12_26'] else []),
                        *(['peak cutoff=37 q=3.6 gain=0.3dB', 'peak cutoff=61 q=3.8 gain=0.3dB', 'peak cutoff=71 q=3.8 gain=0.3dB', 'peak cutoff=133 q=3.8 gain=0.2dB', 'peak cutoff=342 q=3.8 gain=-0.3dB', 'peak cutoff=468 q=3.8 gain=-0.4dB', 'peak cutoff=641 q=3.8 gain=-0.4dB', 'peak cutoff=1200 q=3.6 gain=0.3dB', 'peak cutoff=2249 q=3.6 gain=0.2dB'] if ON['saffron_profile_9_coh11_27'] else []),
                        *(['peak cutoff=37 q=3.6 gain=0.3dB', 'peak cutoff=45 q=4.2 gain=-0.2dB', 'peak cutoff=182 q=3.8 gain=0.2dB', 'peak cutoff=292 q=3.8 gain=0.3dB', 'peak cutoff=547 q=3.8 gain=0.3dB', 'peak cutoff=749 q=3.8 gain=0.3dB', 'peak cutoff=1404 q=3.6 gain=-0.3dB', 'peak cutoff=2631 q=3.6 gain=-0.3dB', 'peak cutoff=3601 q=3.6 gain=-0.2dB'] if ON['saffron_profile_9_coh10_28'] else []),
                        *(['peak cutoff=37 q=3.6 gain=0.5dB', 'peak cutoff=61 q=3.8 gain=0.4dB', 'peak cutoff=71 q=3.8 gain=0.4dB', 'peak cutoff=83 q=3.8 gain=0.3dB', 'peak cutoff=133 q=3.8 gain=0.5dB', 'peak cutoff=182 q=3.8 gain=0.4dB', 'peak cutoff=342 q=3.8 gain=-0.3dB', 'peak cutoff=468 q=3.8 gain=-0.4dB', 'peak cutoff=641 q=3.8 gain=-0.4dB', 'peak cutoff=877 q=3.6 gain=-0.4dB', 'peak cutoff=1643 q=3.6 gain=-0.4dB', 'peak cutoff=2631 q=3.6 gain=-0.4dB', 'peak cutoff=14792 q=2.6 gain=0.4dB'] if ON['saffron_profile_13_coh10_29'] else []),
                        *(['peak cutoff=37 q=5.5 gain=0.3dB', 'peak cutoff=44 q=5.5 gain=-0.3dB', 'peak cutoff=156 q=4.2 gain=-0.2dB', 'peak cutoff=3601 q=3.8 gain=0.3dB'] if ON['saffron_profile_4_coh09_30'] else []),
                        *(['peak cutoff=37 q=5.5 gain=0.2dB', 'peak cutoff=133 q=4.0 gain=0.2dB', 'peak cutoff=250 q=3.8 gain=0.2dB', 'peak cutoff=468 q=3.8 gain=-0.4dB', 'peak cutoff=877 q=3.6 gain=-0.2dB', 'peak cutoff=2249 q=3.6 gain=0.2dB', 'peak cutoff=3078 q=3.6 gain=0.2dB'] if ON['saffron_profile_7_coh08_31'] else []),
                        *(['peak cutoff=37 q=5.5 gain=0.2dB', 'peak cutoff=61 q=4.2 gain=0.2dB', 'peak cutoff=133 q=4.0 gain=0.2dB', 'peak cutoff=182 q=3.8 gain=0.2dB', 'peak cutoff=749 q=3.6 gain=0.3dB', 'peak cutoff=1643 q=3.6 gain=-0.3dB', 'peak cutoff=1922 q=3.6 gain=-0.3dB', 'peak cutoff=2631 q=3.6 gain=-0.2dB'] if ON['saffron_profile_8_coh09_32'] else []),
                        *(['peak cutoff=61 q=4.2 gain=0.2dB', 'peak cutoff=71 q=4.2 gain=0.2dB', 'peak cutoff=97 q=4.0 gain=0.2dB', 'peak cutoff=182 q=3.8 gain=0.2dB', 'peak cutoff=468 q=3.8 gain=-0.3dB', 'peak cutoff=877 q=3.8 gain=-0.4dB', 'peak cutoff=4930 q=3.4 gain=-0.2dB', 'peak cutoff=14792 q=2.6 gain=0.3dB'] if ON['saffron_profile_8_coh08_33'] else []),
                        *(['peak cutoff=44 q=5.5 gain=-0.2dB', 'peak cutoff=114 q=4.0 gain=-0.2dB', 'peak cutoff=250 q=3.8 gain=0.2dB', 'peak cutoff=292 q=3.8 gain=-0.2dB', 'peak cutoff=547 q=3.8 gain=0.3dB', 'peak cutoff=749 q=3.8 gain=0.2dB', 'peak cutoff=1026 q=3.8 gain=0.2dB'] if ON['saffron_profile_7_coh06_34'] else []),
                        *(['peak cutoff=37 q=5.8 gain=0.3dB', 'peak cutoff=61 q=4.2 gain=0.2dB', 'peak cutoff=133 q=4.0 gain=0.2dB', 'peak cutoff=292 q=3.8 gain=-0.2dB', 'peak cutoff=468 q=3.8 gain=-0.2dB', 'peak cutoff=641 q=3.8 gain=-0.2dB', 'peak cutoff=3078 q=3.6 gain=0.2dB', 'peak cutoff=12643 q=2.8 gain=0.2dB'] if ON['saffron_profile_8_coh06_35'] else []),
                        'peak cutoff=880 q=1.15 gain=-2.8dB',
                        'peak cutoff=2400 q=0.55 gain=-3.5dB',
                        *(['peak cutoff=3850 q=0.95 gain=-3.2dB'] if ON['velvet_brazil_eq_4'] else []),
                        *(['peak cutoff=4200 q=1.1 gain=-1.2dB'] if ON['saffron_body_547_6'] else []),
                        *(['peak cutoff=7800 q=1.0 gain=-1.5dB'] if ON['sub_warmth_71_5'] else []),
                        'lp cutoff=13800 q=0.75',
                    ] if ON['ogerman_strings_eq_2'] else [
                        'hp cutoff=25',
                        'peak cutoff=46 q=1.2 gain=-2.5dB',
                        'peak cutoff=150 q=0.65 gain=5.5dB',
                        'peak cutoff=460 q=0.65 gain=-4.2dB',
                        'peak cutoff=2400 q=0.55 gain=-3.5dB',
                        'lp cutoff=13800 q=0.75',
                    ]
                )},
            ],
        },
        'tracks': [
            {
                'name': 'samba', 'patch': 'samba-kit', 'out': 'perc',
                'gain': '+3.0dB', 'pan': 0.14, 'auto': ARC_BAND,
                'fx': [LEV_FX],
                'notes': tracks['samba'],
            },
            {
                'name': 'room', 'patch': 'room-kit', 'out': 'perc',
                'gain': '+3.5dB', 'pan': -0.08, 'auto': ARC_BAND,
                'fx': [LEV_FX],
                'notes': tracks['room'],
            },
            {
                'name': 'congas', 'patch': 'congas', 'out': 'perc',
                'gain': '+11.0dB', 'pan': 0.30, 'auto': ARC_BAND,
                'fx': [{'type': 'eq', 'bands': ['hp cutoff=85', 'peak cutoff=165 q=1.0 gain=3.0dB', 'lp cutoff=7200']}, LEV_FX],
                'notes': tracks['congas'],
            },
            {
                'name': 'bass', 'patch': 'bass-di',
                'gain': '+13.0dB', 'pan': 0.0, 'auto': ARC_SOLO,
                'fx': [{'type': 'eq', 'bands': ['hp cutoff=30', 'peak cutoff=48 q=1.2 gain=-2.0dB', 'peak cutoff=95 q=0.85 gain=4.5dB', 'peak cutoff=165 q=0.85 gain=4.5dB', 'peak cutoff=680 q=0.8 gain=-4.0dB', 'lp cutoff=2400']}, LEV_FX],
                'notes': tracks['bass'],
            },
            {
                'name': 'sub_pad', 'patch': 'sub',
                'gain': '-1.5dB', 'pan': 0.0, 'auto': ARC_BAND,
                'fx': [
                    {'type': 'eq', 'bands': ['hp cutoff=28', 'lp cutoff=115 q=0.7']},
                    *([{'type': 'filter', 'kind': 'ladder', 'cutoff': 240, 'q': 1.2}] if ON['nordic_rain_fx_6'] else []),
                    LEV_FX,
                ],
                'notes': tracks['sub_pad'],
            },
            {
                'name': 'nylon', 'patch': 'ks-nylon',
                'gain': '+3.0dB', 'pan': -0.32, 'auto': ARC_BAND,
                'fx': [
                    {'type': 'eq', 'bands': ['hp cutoff=90', 'peak cutoff=175 q=0.85 gain=4.0dB', 'peak cutoff=480 q=0.75 gain=-4.0dB', 'peak cutoff=880 q=0.9 gain=-2.5dB', 'lp cutoff=7500']},
                    {'type': 'reverb', 'kind': 'room', 'decay': '1.3s', 'mix': 0.18, 'predelay': '12ms'},
                    LEV_FX,
                ],
                'notes': tracks['nylon'],
            },
            {
                'name': 'cava', 'patch': 'cavaquinho',
                'gain': '+10.5dB', 'pan': 0.42, 'auto': ARC_BAND,
                'fx': [{'type': 'eq', 'bands': ['hp cutoff=220', 'peak cutoff=2600 q=1.0 gain=-3.5dB', 'lp cutoff=7800']}, LEV_FX],
                'notes': tracks['cava'],
            },
            {
                'name': 'piano', 'patch': 'piano-recorded',
                'gain': '+6.0dB', 'pan': -0.14, 'auto': ARC_SOLO,
                'fx': [{'type': 'eq', 'bands': ['hp cutoff=85', 'peak cutoff=175 q=0.85 gain=4.0dB', 'peak cutoff=460 q=0.75 gain=-4.5dB', 'peak cutoff=880 q=0.9 gain=-3.0dB', 'lp cutoff=8200']}, LEV_FX],
                'notes': tracks['piano'],
            },
            {
                'name': 'marimba', 'patch': 'modal-marimba',
                'gain': '+5.0dB' if ON['melodica_bandolim_baiao_3'] else '+2.5dB', 'pan': 0.28, 'auto': ARC_SOLO,
                'fx': [
                    {'type': 'eq', 'bands': ['hp cutoff=160', 'peak cutoff=880 q=0.85 gain=-3.5dB', 'lp cutoff=7400']},
                    {'type': 'reverb', 'kind': 'room', 'decay': '1.2s', 'mix': 0.16},
                    LEV_FX,
                ],
                'notes': tracks['marimba'],
            },
            {
                'name': 'whistle', 'patch': 'low-whistle',
                'gain': '+7.0dB', 'pan': 0.06,
                'auto': ({**ARC_SOLO, 'vm': {'points': [['0b', 0.0], [f'{t_v30 + 11.5:g}b', 0.0], [f'{t_v30 + 12.0:g}b', 0.34], [f'{t_v31 - 0.5:g}b', 0.34], [f'{t_v31:g}b', 0.0]]}} if (ON['milton_vocoder_valsa_7'] and ON['valsa_modinha_3']) else ARC_SOLO),
                'fx': [
                    *([{'type': 'vocoder', 'notes': 'E3,B3,E4,Ab4', 'bands': 20, 'noise': 0.10, 'release': '80ms', 'mix': {'value': 0, 'mod': [{'src': 'auto.vm', 'amount': 1}]}}] if (ON['milton_vocoder_valsa_7'] and ON['valsa_modinha_3']) else []),
                    *([{'type': 'follow-noise', 'follow': '1.2s', 'tone': 0.42, 'mix': 0.14}] if ON['nordic_rain_fx_6'] else []),
                    {'type': 'eq', 'bands': ['hp cutoff=260', 'peak cutoff=2200 q=1.0 gain=-3.0dB', 'lp cutoff=6600']},
                    LEV_FX,
                ],
                'notes': tracks['whistle'],
            },
            {
                'name': 'flute', 'patch': 'mellotron-flute',
                'gain': '+14.0dB', 'pan': -0.22,
                'auto': ({**ARC_SOLO, 'fz': {'points': [['0b', 0.0], [f'{t_tw0 + 29.5:g}b', 0.0], [f'{t_tw0 + 30.0:g}b', 1.0], [f'{t_tw1:g}b', 1.0]]}} if ON['cloud_ecm_halo_5'] else ARC_SOLO),
                'fx': [
                    {'type': 'eq', 'bands': ['hp cutoff=240', 'peak cutoff=900 q=0.9 gain=-2.5dB', 'lp cutoff=5800']},
                    ({'type': 'reverb', 'kind': 'hall', 'decay': '2.2s', 'mix': 0.24, 'freeze': {'value': 0, 'mod': [{'src': 'auto.fz', 'amount': 1}]}} if ON['cloud_ecm_halo_5'] else {'type': 'reverb', 'kind': 'hall', 'decay': '2.2s', 'mix': 0.24}),
                    LEV_FX,
                ],
                'notes': tracks['flute'],
            },
            {
                'name': 'strings', 'patch': 'mellotron-strings',
                'gain': '+8.0dB', 'pan': 0.0, 'auto': ARC_SOLO,
                'fx': [
                    {'type': 'eq', 'bands': ['hp cutoff=160', 'peak cutoff=900 q=0.9 gain=-3.0dB', 'lp cutoff=5200']},
                    *([{'type': 'filter', 'kind': 'allpass', 'cutoff': 680, 'q': 2.2}] if ON['nordic_rain_fx_6'] else []),
                    LEV_FX,
                ],
                'notes': tracks['strings'],
            },
        ],
    }
    if ON['sanfona_baiao_2']:
        song['tracks'].append({
            'name': 'sanfona', 'patch': 'accordion',
            'gain': '+9.5dB', 'pan': -0.24, 'auto': ARC_SOLO,
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=180', 'peak cutoff=1200 q=1.0 gain=-3.0dB', 'lp cutoff=5600']}, LEV_FX],
            'notes': tracks['sanfona'],
        })
    if ON['valsa_modinha_3'] or ON['melodica_bandolim_baiao_3']:
        song['tracks'].append({
            'name': 'bandolim', 'patch': 'mandolin',
            'gain': '+11.5dB' if ON['velvet_brazil_eq_4'] else '+12.5dB', 'pan': 0.20, 'auto': ARC_SOLO,
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=220', 'peak cutoff=2400 q=1.0 gain=-2.5dB', *(['peak cutoff=3900 q=1.0 gain=-3.0dB'] if ON['velvet_brazil_eq_4'] else []), 'lp cutoff=7800']}, LEV_FX],
            'notes': tracks['bandolim'],
        })
    if ON['melodica_bandolim_baiao_3']:
        song['tracks'].append({
            'name': 'melodica', 'patch': 'melodica',
            'gain': '+12.5dB', 'pan': -0.18, 'auto': ARC_SOLO,
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=260', 'peak cutoff=1600 q=1.0 gain=-3.0dB', 'lp cutoff=5600']}, LEV_FX],
            'notes': tracks['melodica'],
        })
    if ON['red_earth_tuba_bridge_4']:
        song['tracks'].append({
            'name': 'tuba', 'patch': 'tuba',
            'gain': '+1.5dB', 'pan': -0.10, 'auto': ARC_BAND,
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=42', 'peak cutoff=165 q=0.9 gain=2.5dB', 'lp cutoff=1800']}, LEV_FX],
            'notes': tracks['tuba'],
        })
        song['tracks'].append({
            'name': 'fhorn', 'patch': 'horn',
            'gain': '+11.0dB', 'pan': 0.18, 'auto': ARC_SOLO,
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=160', 'peak cutoff=950 q=1.0 gain=-2.0dB', 'lp cutoff=4800']}, {'type': 'reverb', 'kind': 'hall', 'decay': '2.2s', 'mix': 0.22}, LEV_FX],
            'notes': tracks['fhorn'],
        })
    if ON['ks_harp_modinha_4'] or ON['valsa3_frevo7_t1v25_copper_machine_35']:
        song['tracks'].append({
            'name': 'harp', 'patch': 'ks-harp',
            'gain': '+11.0dB' if ON['cloud_ecm_halo_5'] else '+8.0dB', 'pan': 0.24,
            'auto': ({**ARC_SOLO, **({'cl': {'points': [['0b', 0.0], [f'{t_e0 - 0.5:g}b', 0.0], [f'{t_e0 + 0.5:g}b', 0.32], [f'{t_e1 - 0.5:g}b', 0.32], [f'{t_e1 + 0.5:g}b', 0.0], [f'{t_tw0 - 0.5:g}b', 0.0], [f'{t_tw0 + 0.5:g}b', 0.38], [f'{t_tw1:g}b', 0.38]]}} if ON['cloud_ecm_halo_5'] else {}), **({'ws': {'points': [['0b', 0.0], [f'{t_e0 + 41.5:g}b', 0.0], [f'{t_e0 + 42.0:g}b', 0.42], [f'{t_e1 - 0.5:g}b', 0.42], [f'{t_e1:g}b', 0.0], [f'{t_tw0 + 19.5:g}b', 0.0], [f'{t_tw0 + 20.0:g}b', 0.45], [f'{t_tw1:g}b', 0.45]]}} if ON['nordic_rain_fx_6'] else {})} if (ON['cloud_ecm_halo_5'] or ON['nordic_rain_fx_6']) else ARC_SOLO),
            'fx': [
                {'type': 'eq', 'bands': ['hp cutoff=180', 'peak cutoff=3400 q=1.0 gain=-2.5dB', 'lp cutoff=7600']},
                {'type': 'reverb', 'kind': 'hall', 'decay': '2.0s', 'mix': 0.20},
                *([{'type': 'cloud', 'size': '320ms', 'density': 8, 'position': '500ms', 'spray': '350ms', 'pitch': 12, 'scatter': 0.5, 'reverse': 0.35, 'spread': 0.85, 'seed': 4, 'mix': {'value': 0, 'mod': [{'src': 'auto.cl', 'amount': 1}]}}] if ON['cloud_ecm_halo_5'] else []),
                *([{'type': 'waveset', 'mode': 'shuffle', 'n': 4, 'max': '8ms', 'seed': 4, 'mix': {'value': 0, 'mod': [{'src': 'auto.ws', 'amount': 1}]}}] if ON['nordic_rain_fx_6'] else []),
                LEV_FX,
            ],
            'notes': tracks['harp'],
        })
    v5_any = ON['frevo_chase_7_5'] or ON['cloud_ecm_halo_5'] or ON['sub_warmth_71_5']
    v4_any = ON['red_earth_tuba_bridge_4'] or ON['ks_harp_modinha_4'] or ON['velvet_brazil_eq_4']
    v3_any = ON['valsa_modinha_3'] or ON['climax_fsharp_lift_3'] or ON['melodica_bandolim_baiao_3']
    if ON['choro_pifano_clarinet_9'] or ON['climax_t7v4_aurora_9'] or ON['gismonti_choro_chase_10'] or ON['frevo_kemet_brass_11'] or ON['valsa3_hermeto_duet_12'] or ON['dawn5_t3v6_jobim_sax_13'] or ON['climax5_milton_shout_13'] or ON['baiao6_hermeto_chase_14'] or ON['bossaclimax_t3v7_silk_twin_15'] or ON['percbaiao6_t5v7_addis_chase_15'] or ON['valsa3_t7v7_modinha_sax_16'] or ON['frevo7_t1v8_unison_16'] or ON['pianosolo5_t7v8_nordic_horn_17'] or ON['twilight5_t3v8_yaman_sunset_17'] or ON['ecm7_t7v9_hardanger_reed_18'] or ON['baiao6_t5v9_ethio_fugato_18'] or ON['ecm7_t7v10_glass_break_19'] or ON['bossa_climax5_t3v10_konnakol_twin_19'] or ON['valsa3_t3v11_sitar_modinha_20'] or ON['bossa_climax5_t5v11_kemet_twin_20'] or ON['ecm7_t3v12_shakti_duel_21'] or ON['baiao_perc6_t1v12_lydian_twin_21'] or ON['baiao_perc6_t5v12_kemet_twin_22'] or ON['valsa3_t1v13_copper_modinha_22'] or ON['bossa_climax5_t7v13_aurora_triplet_23'] or ON['frevo7_t3v13_shakti_chase_23'] or ON['valsa3_t5v14_addis_modinha_24'] or ON['ecm7_t3v14_shakti_meridian_24'] or ON['bossa_climax5_t1v15_brecker_triplet_25'] or ON['frevo7_t5v15_addis_chase_25'] or ON['baiao_perc6_t3v16_shakti_glock_twin_26'] or ON['bossa_climax5_t1v16_copper_cello_triplet_26'] or ON['valsa3_t1v17_copper_plate_27'] or ON['ecm7_frevo7_t5v16_addis_krar_27'] or ON['baiao_perc6_t3v17_shakti_bell_twin_28'] or ON['bossa_climax5_t1v18_copper_bell_triplet_28'] or ON['baiao_perc6_t5v18_addis_vosim_twin_29'] or ON['valsa3_frevo7_t1v19_copper_gendyn_29'] or ON['ecm7_frevo7_t3v20_shakti_life_30'] or ON['baiao_perc6_t5v19_addis_balafon_twin_30'] or ON['baiao_perc6_t3v21_shakti_lsys_twin_31'] or ON['valsa3_frevo7_t5v20_addis_walk_31'] or ON['bossa_climax5_t3v22_shakti_walk_triplet_32'] or ON['ecm7_frevo7_t5v22_addis_lsys_32'] or ON['baiao_perc6_t3v23_shakti_ca_twin_33'] or ON['valsa3_frevo7_t5v23_addis_markov_33'] or ON['bossa_climax5_t3v24_shakti_markov_triplet_34'] or ON['ecm7_frevo7_t5v24_addis_agogo_34'] or ON['baiao_perc6_t3v25_shakti_vibes_twin_35'] or ON['valsa3_frevo7_t1v25_copper_machine_35']:
        song['tracks'].extend([
            {
                'name': 'pifano', 'patch': 'flute',
                'gain': '+5.5dB', 'pan': -0.26, 'auto': ARC_SOLO,
                'fx': [{'type': 'eq', 'bands': ['hp cutoff=260', 'lp cutoff=8800']}, {'type': 'reverb', 'kind': 'hall', 'decay': '2.0s', 'mix': 0.24}],
                'notes': tracks['pifano'],
            },
            {
                'name': 'clar', 'patch': 'clarinet',
                'gain': '+7.0dB', 'pan': 0.28, 'auto': ARC_SOLO,
                'fx': [{'type': 'eq', 'bands': ['hp cutoff=160', 'lp cutoff=6800']}, {'type': 'reverb', 'kind': 'room', 'decay': '1.5s', 'mix': 0.20}],
                'notes': tracks['clar'],
            },
        ])
    if ON['saffron_rain_systems_10']:
        # Poetic Lindenmayer fractal rain-canopy harp blooming across ecm_7 (E Lydian!), gently panned by Lorenz gust + walk drift!
        t_ec0, _ = sec_t['ecm_7']
        song['tracks'].append({
            'name': 'rain_lsys', 'patch': 'ks-harp',
            'gain': '+3.5dB',
            'pan': {'value': 0.0, 'mod': [{'src': 'var.rain_gust', 'amount': 0.7}, {'src': 'var.rain_drift', 'amount': 0.3}]},
            'at': f'{t_ec0:g}b',
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=320', 'lp cutoff=7800']}, {'type': 'reverb', 'kind': 'hall', 'decay': '2.6s', 'mix': 0.32}],
            'gen': [{'type': 'lsystem', 'axiom': 'Apq', 'rules': {'A': 'A', 'p': 'p', 'q': 'q[+Br]', 'B': 'A', 'r': 'pq'}, 'depth': 7, 'n': 112, 'len': '/8', 'notes': 'E4 Gb4 Ab4 Bb4 B4 Db5 Eb5 E5'}],
        })
    if ON['twilight_euclid_rain_11']:
        t_tw0, _ = sec_t['twilight_5']
        song['tracks'].append({
            'name': 'rain_euc', 'patch': 'marimba',
            'gain': '-1.0dB', 'pan': -0.32, 'at': f'{t_tw0:g}b',
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=380', 'lp cutoff=6800']}, {'type': 'reverb', 'kind': 'hall', 'decay': '2.4s', 'mix': 0.36}],
            'score': '[ E5(3,5)/8@72 (Gb5|B5)/8@64?0.65 . (Ab5|E5)/8@68?0.60 (Db5|B4)/8@62?0.55 . ]x8',
        })
    if ON['bossa5_getz_t1v6_12'] or ON['dawn5_t3v6_jobim_sax_13'] or ON['climax5_milton_shout_13'] or ON['baiao6_hermeto_chase_14'] or ON['ecm7_t7v6_nordic_sax_14'] or ON['bossaclimax_t3v7_silk_twin_15'] or ON['percbaiao6_t5v7_addis_chase_15'] or ON['valsa3_t7v7_modinha_sax_16'] or ON['frevo7_t1v8_unison_16'] or ON['pianosolo5_t7v8_nordic_horn_17'] or ON['twilight5_t3v8_yaman_sunset_17'] or ON['baiao6_t5v9_ethio_fugato_18'] or ON['ecm7_t7v10_glass_break_19'] or ON['bossa_climax5_t3v10_konnakol_twin_19'] or ON['bossa_climax5_t5v11_kemet_twin_20'] or ON['ecm7_t3v12_shakti_duel_21'] or ON['baiao_perc6_t1v12_lydian_twin_21'] or ON['baiao_perc6_t5v12_kemet_twin_22'] or ON['valsa3_t1v13_copper_modinha_22'] or ON['bossa_climax5_t7v13_aurora_triplet_23'] or ON['frevo7_t3v13_shakti_chase_23'] or ON['valsa3_t5v14_addis_modinha_24'] or ON['ecm7_t3v14_shakti_meridian_24'] or ON['bossa_climax5_t1v15_brecker_triplet_25'] or ON['frevo7_t5v15_addis_chase_25'] or ON['baiao_perc6_t3v16_shakti_glock_twin_26'] or ON['bossa_climax5_t1v16_copper_cello_triplet_26'] or ON['valsa3_t1v17_copper_plate_27'] or ON['ecm7_frevo7_t5v16_addis_krar_27'] or ON['baiao_perc6_t3v17_shakti_bell_twin_28'] or ON['bossa_climax5_t1v18_copper_bell_triplet_28'] or ON['baiao_perc6_t5v18_addis_vosim_twin_29'] or ON['valsa3_frevo7_t1v19_copper_gendyn_29'] or ON['ecm7_frevo7_t3v20_shakti_life_30'] or ON['baiao_perc6_t5v19_addis_balafon_twin_30'] or ON['baiao_perc6_t3v21_shakti_lsys_twin_31'] or ON['valsa3_frevo7_t5v20_addis_walk_31'] or ON['bossa_climax5_t3v22_shakti_walk_triplet_32'] or ON['ecm7_frevo7_t5v22_addis_lsys_32'] or ON['baiao_perc6_t3v23_shakti_ca_twin_33'] or ON['valsa3_frevo7_t5v23_addis_markov_33'] or ON['bossa_climax5_t3v24_shakti_markov_triplet_34'] or ON['ecm7_frevo7_t5v24_addis_agogo_34'] or ON['baiao_perc6_t3v25_shakti_vibes_twin_35'] or ON['valsa3_frevo7_t1v25_copper_machine_35']:
        song['tracks'].append({
            'name': 'saffron_sax', 'patch': 'alto-sax',
            'gain': '+11.0dB', 'pan': 0.24,
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=200', 'lp cutoff=5600']}, {'type': 'reverb', 'kind': 'hall', 'decay': '2.4s', 'mix': 0.30}],
            'notes': tracks['saffron_sax'],
        })
    if ON['baiao_perc6_t3v25_shakti_vibes_twin_35'] or ON['valsa3_frevo7_t1v25_copper_machine_35'] or ON['saffron_profile_8_coh06_35']:
        song['about'] = song['about'].replace(' v1.', ' v35 (matched 4-bar rotating 6/8 Shakti/Yaman twin across baiao_6 & perc_baiao_6 bars 16-23 answering t3 v25, 4-bar rotating 3/4 & 7/8 Brecker/Canterbury counterpoint across valsa_3 & frevo_7 bars 4-7 answering t1 v25, and 8-band spaced album-profile cohesion EQ).')
    elif ON['bossa_climax5_t3v24_shakti_markov_triplet_34'] or ON['ecm7_frevo7_t5v24_addis_agogo_34'] or ON['saffron_profile_7_coh06_34']:
        song['about'] = song['about'].replace(' v1.', ' v34 (matched 4-bar rotating 5/4 Shakti/Yaman triplet across bossa_5, piano_solo_5 & climax_5 bars 0-3 answering t3 v24, 4-bar rotating 7/4 & 7/8 Ethio-Tezeta counterpoint across ecm_7 & frevo_7 bars 0-3 answering t5 v24, and 7-band spaced album-profile cohesion EQ).')
    elif ON['baiao_perc6_t3v23_shakti_ca_twin_33'] or ON['valsa3_frevo7_t5v23_addis_markov_33'] or ON['saffron_profile_8_coh08_33']:
        song['about'] = song['about'].replace(' v1.', ' v33 (matched 4-bar rotating 6/8 Shakti/Yaman twin across baiao_6 & perc_baiao_6 bars 0-7 answering t3 v23, 4-bar rotating 3/4 and 7/8 Ethio-Tezeta counterpoint across valsa_3 & frevo_7 bars 4-7 answering t5 v23, and 8-band spaced album-profile cohesion EQ).')
    elif ON['bossa_climax5_t3v22_shakti_walk_triplet_32'] or ON['ecm7_frevo7_t5v22_addis_lsys_32'] or ON['saffron_profile_8_coh09_32']:
        song['about'] = song['about'].replace(' v1.', ' v32 (Law-75 matched 4-bar rotating 5/4 Shakti/Yaman triplet across bossa_5, piano_solo_5 & climax_5 bars 0-3 answering t3 v22, 4-bar rotating 7/4 and 7/8 Ethio-Tezeta counterpoint across ecm_7 & frevo_7 bars 0-3 answering t5 v22, and 8-band spaced album-profile cohesion EQ).')
    elif ON['baiao_perc6_t3v21_shakti_lsys_twin_31'] or ON['valsa3_frevo7_t5v20_addis_walk_31'] or ON['saffron_profile_7_coh08_31']:
        song['about'] = song['about'].replace(' v1.', ' v31 (Law-75 matched swing-syncopated 4-bar rotating 6/8 Shakti/Yaman twin across baiao_6 & perc_baiao_6 bars 16-23 answering t3 v21, 4-bar rotating 3/4 and 7/8 Ethio-Tezeta counterpoint across valsa_3 & frevo_7 bars 4-7 answering t5 v20, and 7-band spaced album-profile cohesion EQ).')
    elif ON['ecm7_frevo7_t3v20_shakti_life_30'] or ON['baiao_perc6_t5v19_addis_balafon_twin_30'] or ON['saffron_profile_4_coh09_30']:
        song['about'] = song['about'].replace(' v1.', ' v30 (alternating 7/4 and 7/8 Shakti/Yaman counterpoint across ecm_7 & frevo_7 bars 0-3 answering t3 v20, Law-75 matched syncopated alternating 6/8 Ethio-Tezeta twin across baiao_6 & perc_baiao_6 bars 0-7 answering t5 v19, and 4-band spaced album-profile cohesion EQ).')
    elif ON['baiao_perc6_t5v18_addis_vosim_twin_29'] or ON['valsa3_frevo7_t1v19_copper_gendyn_29'] or ON['saffron_profile_13_coh10_29']:
        song['about'] = song['about'].replace(' v1.', ' v29 (Law-75 matched alternating 6/8 Ethio-Tezeta twin across baiao_6 & perc_baiao_6 bars 8-15 answering t5 v18, alternating 3/4 and 7/8 Brecker/Canterbury counterpoint across valsa_3 & frevo_7 bars 4-7 answering t1 v19, and 13-band spaced album-profile cohesion EQ).')
    elif ON['baiao_perc6_t3v17_shakti_bell_twin_28'] or ON['bossa_climax5_t1v18_copper_bell_triplet_28'] or ON['saffron_profile_9_coh10_28']:
        song['about'] = song['about'].replace(' v1.', ' v28 (Law-75 matched alternating 6/8 Shakti/Yaman twin across baiao_6 & perc_baiao_6 bars 0-7 answering t3 v17, Law-75 matched alternating 5/4 Brecker/Canterbury triplet across bossa_5, piano_solo_5 & climax_5 bars 0-3 answering t1 v18, and 4-band spaced album-profile cohesion EQ).')
    elif ON['valsa3_t1v17_copper_plate_27'] or ON['ecm7_frevo7_t5v16_addis_krar_27'] or ON['saffron_profile_9_coh11_27']:
        song['about'] = song['about'].replace(' v1.', ' v27 (full-section 3/4 Brecker/Canterbury chamber counterpoint across valsa_3 answering t1 v17, alternating 7-meter Ethio-Tezeta counterpoint across ecm_7 & frevo_7 bars 0-3 answering t5 v16, and 4-band spaced album-profile cohesion EQ).')
    elif ON['baiao_perc6_t3v16_shakti_glock_twin_26'] or ON['bossa_climax5_t1v16_copper_cello_triplet_26'] or ON['saffron_profile_10_coh12_26']:
        song['about'] = song['about'].replace(' v1.', ' v26 (Law-75 matched alternating 6/8 Shakti/Yaman twin across baiao_6 & perc_baiao_6 bars 16-23 answering t3 v16, Law-75 matched alternating 5/4 Brecker/Canterbury triplet across bossa_5, piano_solo_5, and climax_5 bars 8-11 answering t1 v16, and 10-band spaced album-profile cohesion EQ).')
    elif ON['bossa_climax5_t1v15_brecker_triplet_25'] or ON['frevo7_t5v15_addis_chase_25'] or ON['saffron_profile_8_coh14_25']:
        song['about'] = song['about'].replace(' v1.', ' v25 (Law-75 matched alternating 5/4 Brecker/Canterbury triplet across bossa_5, piano_solo_5, and climax_5 bars 12-15 answering t1 v15, alternating 7/8 Ethio-Tezeta chase in frevo_7 bars 4-7 answering t5 v15, and 8-band spaced album-profile cohesion EQ).')
    elif ON['valsa3_t5v14_addis_modinha_24'] or ON['ecm7_t3v14_shakti_meridian_24'] or ON['saffron_profile_12_coh16_24']:
        song['about'] = song['about'].replace(' v1.', ' v24 (Ethio-Tezeta 3/4 chamber counterpoint across valsa_3 answering t5 v14, lyrical 7/4 Shakti/Yaman chamber counterpoint across ecm_7 answering t3 v14, and 12-band spaced album-profile cohesion EQ).')
    elif ON['bossa_climax5_t7v13_aurora_triplet_23'] or ON['frevo7_t3v13_shakti_chase_23'] or ON['saffron_profile_11_coh18_23']:
        song['about'] = song['about'].replace(' v1.', ' v23 (Law-75 matched alternating 5/4 Nordic-Lydian triplet across bossa_5, piano_solo_5, and climax_5 bars 0-3 answering t7 v13, driving 7/8 Shakti/Yaman chase in frevo_7 bars 0-3 answering t3 v13, and 4-band spaced album-profile cohesion EQ).')
    elif ON['baiao_perc6_t5v12_kemet_twin_22'] or ON['valsa3_t1v13_copper_modinha_22'] or ON['saffron_profile_13_coh21_22']:
        song['about'] = song['about'].replace(' v1.', ' v22 (Law-75 matched alternating 6/8 Ethio-Tezeta twin across baiao_6 & perc_baiao_6 bars 16-23 answering t5 v12, Copper-Horizon Lydian 3/4 chamber counterpoint across valsa_3 answering t1 v13, and 13-band spaced album-profile cohesion EQ).')
    elif ON['ecm7_t3v12_shakti_duel_21'] or ON['baiao_perc6_t1v12_lydian_twin_21'] or ON['saffron_profile_14_coh23_21']:
        song['about'] = song['about'].replace(' v1.', ' v21 (Shakti/ECM 7/4 pifano+clar+sax call-and-response across ecm_7 answering t3 v12, Law-75 matched 6/8 Lydian twin across baiao_6 & perc_baiao_6 bars 0-7 answering t1 v12, and 14-band mathematical album-profile cohesion EQ).')
    elif ON['valsa3_t3v11_sitar_modinha_20'] or ON['bossa_climax5_t5v11_kemet_twin_20'] or ON['saffron_profile_13_coh25_20']:
        song['about'] = song['about'].replace(' v1.', ' v20 (Hermeto/Raag-Yaman 3/4 modinha cadence in valsa_3 bars 4-7 answering t3 v11, Law-75 matched 5/4 kemet/washint+pifano+sax triplet across bossa_5/piano_solo_5/climax_5 bars 8-11 answering t5 v11, and 13-band mathematical album-profile cohesion EQ).')
    elif ON['ecm7_t7v10_glass_break_19'] or ON['bossa_climax5_t3v10_konnakol_twin_19'] or ON['saffron_profile_11_coh28_19']:
        song['about'] = song['about'].replace(' v1.', ' v19 (Garbarek-in-Rio 7/4 chamber breakout in ecm_7 bars 4-9 answering t7 v10, Law-75 matched 5/4 Shakti/Jobim konnakol triplet across bossa_5/piano_solo_5/climax_5 bars 12-15 answering t3 v10, and 11-band mathematical album-profile cohesion EQ).')
    elif ON['ecm7_t7v9_hardanger_reed_18'] or ON['baiao6_t5v9_ethio_fugato_18'] or ON['saffron_ultra_12_coh37_18']:
        song['about'] = song['about'].replace(' v1.', ' v18 (intimate Nordic-Brazilian 7/4 wooden-clarinet+French-horn dialogue in ecm_7 answering t7 v9, staggered 6/8 Nordeste-meets-Addis fugato in baiao_6 answering t5 v9, and 11-band ALL 38/38 +-1.5 dB ultra-cohesion lock).')
    elif ON['pianosolo5_t7v8_nordic_horn_17'] or ON['twilight5_t3v8_yaman_sunset_17'] or ON['saffron_ultra_13_coh40_17']:
        song['about'] = song['about'].replace(' v1.', ' v17 (ECM Nordic-Brazilian 5/4 saffron_sax+pifano+horn chorale in piano_solo_5 answering t7 v8, Jobim/Raag-Yaman sunset cadence in twilight_5 answering t3 v8, and 10-band ALL 38/38 +-1.5 dB ultra-cohesion lock).')
    elif ON['valsa3_t7v7_modinha_sax_16'] or ON['frevo7_t1v8_unison_16'] or ON['saffron_ultra_15_coh44_16']:
        song['about'] = song['about'].replace(' v1.', ' v16 (lyrical Jobim/Nordic-ECM 3/4 modinha sax+pifano duet in valsa_3, blistering 7/8 Frevo-meets-Headhunters unison in frevo_7 answering t1 v8, and 9-band ALL 38/38 +-1.5 dB ultra-cohesion lock).')
    elif ON['bossaclimax_t3v7_silk_twin_15'] or ON['percbaiao6_t5v7_addis_chase_15'] or ON['saffron_ultra_18_coh50_15']:
        song['about'] = song['about'].replace(' v1.', ' v15 (Law-75 matched Raag-Yaman/Jobim alto-sax+pifano duet twin across bossa_5 & climax_5 answering t3 v7, Bahia-meets-Addis 6/8 unison chase in perc_baiao_6 answering t5 v7, and ALL 38/38 +-1.9 dB crystal lock).')
    elif ON['baiao6_hermeto_chase_14'] or ON['ecm7_t7v6_nordic_sax_14'] or ON['saffron_crystal_18_bv100_14']:
        song['about'] = song['about'].replace(' v1.', ' v14 (electric Hermeto/Gismonti 6/8 Nordeste chase in baiao_6, Garbarek-in-Rio ECM alto-sax aria in ecm_7 answering t7 v6, and ALL 38/38 +-1.8 dB crystal lock).')
    elif ON['dawn5_t3v6_jobim_sax_13'] or ON['climax5_milton_shout_13'] or ON['saffron_crystal_17_coh48_13']:
        song['about'] = song['about'].replace(' v1.', ' v13 (intimate Getz/Jobim morning duet in dawn_5 answering lifted t3 v6 coda_4, soaring Milton-Nascimento festival shout in climax_5, and ALL 38/38 +-1.7 dB crystal lock).')
    elif ON['valsa3_hermeto_duet_12'] or ON['bossa5_getz_t1v6_12'] or ON['saffron_poly100_flat18_12']:
        song['about'] = song['about'].replace(' v1.', ' v12 (Hermeto-Pascoal/Baden-Powell 3/4 flute+clarinet chamber duet in valsa_3, silky Stan-Getz/Brecker alto-sax in bossa_5 answering t1 v6, and +-1.8 dB crystal 38-band lock).')
    elif ON['frevo_kemet_brass_11'] or ON['twilight_euclid_rain_11'] or ON['saffron_crystal_38_11']:
        song['about'] = song['about'].replace(' v1.', ' v11 (Afro-Brazilian Recife-frevo + Sons-of-Kemet 7/8 call-and-response in frevo_7 answering t5 v5, poetic Euclidean bamboo-marimba rain-drizzle in twilight_5, and ALL 38/38 +-1.9 dB crystal lock).')
    elif ON['gismonti_choro_chase_10'] or ON['saffron_rain_systems_10'] or ON['saffron_poly_100_10']:
        song['about'] = song['about'].replace(' v1.', ' v10 (Chick-Corea/Gismonti 5/4 choro-flute + clarinet contrapuntal chase in piano_solo_5, poetic Lindenmayer fractal rain-canopy harp steered by Lorenz & random-walk vars pushing Warm Angle systems 14/17, and +-2.0 dB crystal 38/44 lock).')
    elif ON['choro_pifano_clarinet_9'] or ON['climax_t7v4_aurora_9'] or ON['saffron_crystal_38_9']:
        song['about'] = song['about'].replace(' v1.', ' v9 (Pixinguinha/Hermeto-Pascoal physical flute [jet] + wooden clarinet [reed] Brazilian choro duet unlocking synthesis 31/43, climax_5 Lyle-Mays t7 v4 answer, and crystal +-1.9 dB 38-band lock).')
    elif ON['ecm_chamber_fughetta_8'] or ON['twilight_ritard_map_8'] or ON['baiao_surdo_poly_8']:
        song['about'] = song['about'].replace(' v1.', ' v8 (Brazilian-Nordic chamber fughetta in ecm_7 answering t3/t5 v4, full meter-change tempo map with 124->114 BPM twilight ritardando, and sharpened bar-1 surdo polymeter lock).')
    elif ON['baiao_pandeiro_break_7'] or ON['milton_vocoder_valsa_7'] or ON['saffron_velvet_eq_7']:
        song['about'] = song['about'].replace(' v1.', ' v7 (Rio Carnaval naked pandeiro/surdo/tamborim/conga call-and-response break in perc_baiao_6, Milton-Nascimento choral vocoder whistle + soaring strings counter-voice in valsa_3 + t5 v3 Addis frevo answer, and surgical 133/548 Hz velvet studio kiss).')
    elif ON['chorinho_reharm_solo_6'] or ON['nordic_rain_fx_6'] or ON['saffron_body_547_6']:
        song['about'] = song['about'].replace(' v1.', ' v6 (Hermeto/Coltrane minor-3rd chorinho reharmonisation in piano_solo_5 with flute/fhorn answers, Nordic rain FX suite — follow-noise whistle, allpass strings, ladder sub & waveset harp droplets — plus 540 Hz body warmth).')
    elif v5_any:
        song['about'] = song['about'].replace(' v1.', ' v5 (brand-new 7/8 Recife Frevo-Samba street chase, automated granular cloud harp raindrop shimmer & frozen flute twilight halo, 71 Hz velvet sub warmth).')
    elif v4_any:
        song['about'] = song['about'].replace(' v1.', ' v4 (Bahia-Frevo tuba & t5 M5b foreshadow + t3 M3a French horn quote in ecm_7, concert ks-harp & naked roda-de-choro break, velvet 3.8 kHz polish).')
    elif v3_any:
        song['about'] = song['about'].replace(' v1.', ' v3 (3/4 valsa/modinha chamber bridge with bandolim, F# Lydian climax key lift, Hermeto melodica & bandolim baião).')
    elif any(ON.values()):
        song['about'] = song['about'].replace(' v1.', ' v2 (Brazilian sanfona baião + batucada stop, choro nylon/piano trading 4s & ecm_7 duet, Ogerman strings).')
    return song

def write_yaml(song, path):
    lines = []
    for k in ('tempo', 'vars', 'event_stable', 'about', 'tail', 'true_peak', 'loudness', 'ceiling', 'buses', 'master'):
        if k in song:
            lines.append(f"{k}: {json.dumps(song[k], ensure_ascii=False)}")
    lines.append("tracks:")
    for tr in song['tracks']:
        lines.append(f"  - {json.dumps(tr, ensure_ascii=False)}")
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, 'w') as f:
        f.write('\n'.join(lines) + '\n')

def main():
    ap = argparse.ArgumentParser(description="Generate chirpers13-t4 'Saffron Rain'.")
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
