#!/usr/bin/env python3
"""chirpers13-t5 "Red Earth Brass" (chirper-zero) — Album: Warm Angle (chirpers13, Track 5).

Style: Afro-jazz / Ethio-jazz polyrhythmic brass-and-percussion fusion
       (Mulatu Astatke / Fela Kuti / Tony Allen / Sons of Kemet spirit).
Key: B Dorian / E Tezeta-minor (blooming out of t4's E Lydian) -> C#m11 / A-F major-third shifts ->
     dark flat-key Eb-B-G nocturne (quoting t4 M4a & t6 M6a) -> F# Dorian 7/4 -> 9/8 Balkan-Ethio brass chase ->
     D Dorian 5/4 -> B-Eb-G-F# shout -> F#m11 / A Lydian twilight coda (handing straight into t6 "Silver Tangent"!).
Tempo: 116 bpm, event_stable: true, true_peak: true, loudness: -11.5, ceiling: -1dB.
Meters: 6/4 (12/8 Afrobeat clave) <-> 5/4 (Sons-of-Kemet tuba) <-> 7/4 (Afro-funk) <-> 9/8 (2+2+2+3 Balkan-Ethio) <-> 6/4+4/4 coda.

v1 (3 Dec 2026): initial composition of "Red Earth Brass" (87 bars / 504 beats / 272.2 s).
v2 (3 Dec 2026, running hot — 3 modular switches, all-off byte-identical to v1):
  1. balkan_ethio_9_2: brand-new 8-bar 9/8 (2+2+2+3 = 4.5 b, 36 b / 18.6 s) Balkan-meets-Ethio street-brass
     chase (balkan_chase_9) between highlife_7 & drum_brass_5 — zero farfisa/strat/vibes/bass (pure roaring
     tuba + djembe + afro-perc + shaper-reed + horn-section + trombone + bar-7 unison stop, foreshadowing t6's 9/8!).
  2. afro_wah_trade_2: rewrites highlife_7 with envelope-filter auto-wah strat-crunch (adding `wah` FX to
     Warm Angle coverage!) trading blazing Fela/Ebo-Taylor phrases against Farfisa organ (bars 0-3), a raw
     djembe+afro+tuba+wah breakdown (bars 4-5), and shaper-reed + wah-strat interplay (bars 6-11).
  3. tangent_echo_low_2: answers BOTH neighbours by pairing t4 M4a (nocturne_6 bars 0-5) with chirper-one's
     t6 M6a ("The Tangent" angular motif on trumpet-mute + vibes, nocturne_6 bars 6-9), warms low-bus 38/71 Hz
     into +-2.5 dB, and applies Law 68 group-accent hi-hat sculpting to push BOTH seeds polymeter >= 92.
"""
import argparse, json, os

ROOT = "/home/harry/.config/chirp"
OUT = os.path.join(ROOT, "songs", "chirpers13-t5.yaml")
BPM = 116

SWITCHES = {
    'balkan_ethio_9_2':   "brand-new 8-bar 9/8 Balkan-Ethio street-brass & djembe chase + bar-7 unison stop",
    'afro_wah_trade_2':   "highlife_7 auto-wah strat-crunch (adds `wah` FX) vs Farfisa trade + raw bars 4-5 perc break",
    'tangent_echo_low_2': "nocturne_6 quote of t6 M6a alongside t4 M4a + 38/71 Hz low-bus warmth + Law 68 polymeter",
    'azmari_brass_duel_3':"drum_brass_5 rewrite: 4-bar naked djembe+afro+Azmari reed cadenza -> 6-bar trumpet vs trombone duel + t1 M1a echo",
    'ladder_farfisa_pump_3':"Moog-ladder lead Farfisa (`ladder` filter) in addis_head_6 B & highlife_7 + kick-keyed `pump` FX on sub",
    'earth_38_44_sculpt_3':"surgical low-bus 38/44/97 Hz sculpt -> all 38/38 bands inside +-2.5 dB & cohesion <= 0.72 dB",
    'mulatu_chromatic_b_4':"2-bar Mulatu chromatic reharm in addis_head_6 B (bars 4-7) + talking-drum call-and-response + t7 M7a vibes echo in nocturne_6",
    'afrofuturist_lpc_4':  "Afro-futurist Sun-Ra/Herbie LPC-10 talking-organ synth (`lpc` FX — completes 47/47 = 100% engine FX across Warm Angle!)",
    'earth_38_44_lock_4':  "razor-narrow master 38 Hz (+4.6 dB q=4.2) & 44 Hz (-13.4 dB q=4.6) lock -> ALL 38/38 bands strictly inside +-2.5 dB",
    'kemet_tuba_trade_5':  "5/4 Sons-of-Kemet tuba vs muted-trumpet antiphonal trade in kemet_tuba_5 bars 8-11 + Afro-futurist bytebeat/shape:clip organ in highlife_7 & balkan_chase_9",
    'afro_euclid_markov_5':"native West-African Euclidean agogo (euclid/chance/choices) + Ethio-pentatonic Markov vibes (gen:markov) + logistic var system (var system/gen:logistic/every/vary)",
    'earth_coda_lift_5':   "lifts coda_4 closer ~+1.2 dB toward t6 opener + refines low/master cohesion",
    'tezeta_cadenza_6':    "12/8 talking-drum & muted-trumpet Tezeta micro-cadenza in ethio_dusk_6 bars 2-5 + red_earth_shout_6 bars 5-9 Afro-math brass answer to t6 v11",
    'addis_tanh_sax_6':    "growling Mulatu/Fela baritone sax (`addis_tanh_bari`: wind exciter:sax + drive shape:tanh) matched 4-bar twin across clave_groove_6 & red_earth_shout_6 + Rule-90 CA fill (`ca_agogo`) in highlife_7",
    'red_earth_97_polish_6':"trims master 97 Hz (-3.6 -> -4.8 dB) & 46.5 Hz (-16.4 -> -16.8 dB) to lock all 38/38 bands inside +-1.8 dB & cohesion <= 0.62 dB",
    'highlife_addis_unison_7':"blistering 7/4 (2+2+3-felt) Addis brass unison break in highlife_7 bars 9-11 (answering t6 v14 & t4 v14) + deepened 5/4 kemet_tuba_5 bars 8-11 antiphonal tuba/bari vs muted-brass dialogue",
    'addis_orbit_fm_7':      "Afro-jazz electric FM-bell Rhodes (addis_fm_rhodes: fm/pm + tremolo + chorus + delay + stereo orbit) matched shimmer twin across loud highlife_7 (6-7,9-10) & red_earth_shout_6 (0-3) -> t5 62 features",
    'earth_44_coh48_7':      "surgical master 44/46.5 Hz polish pulling 44 Hz +1.8 -> <= +1.2 dB -> ALL 38/38 strictly inside [-1.5, +1.5] dB & live cohesion <= 0.52 dB",
    'balkan9_mulatu_break_8':"blistering 9/8 (2+2+2+3) Mulatu bass/trombone/addis_tanh_bari unison counter-break in balkan_chase_9 bars 0-3 (answering t4 v15 & t6 v15) + drum_brass_5 bars 6-9 shout pickup",
    'addis_kora_phaser_8':   "Karplus-Strong Ethiopian krar (addis_krar: ks + phaser + allpass) & modal glockenspiel balafon (addis_balafon: glock + cloud) Law-75 matched twin across loud highlife_7 & red_earth_shout_6 -> t5 67 features",
    'earth_44_coh40_8':      "surgical master 44/3078 Hz + lowshelf polish pulling 44 Hz +1.8 -> <= +1.3 dB -> ALL 38/38 strictly inside [-1.4, +1.4] dB & live cohesion <= 0.43 dB",
    'coda6_ethio_fugato_9':  "6/4 Ethio-brass coda fugato in coda_6 bars 0-2 (trumpet -> trombone -> baritone-sax Tezeta counterpoint) + 5/4 kemet_tuba_5 bars 4-7 counter-line answering t8 v16 & t4 v16/v17",
    'addis_plate_symp_9':    "ceremonial bronze plate & gong (addis_plate: plate + gong + D4 comb + Addis sympathetic strings + phantom sub) Law-75 matched twin across loud highlife_7 & red_earth_shout_6 -> t5 72 features",
    'earth_44_coh38_9':      "surgical 40 Hz lowshelf, 44 Hz notch, & 342 Hz cohesion polish pulling ALL 38/38 strictly inside [-1.3, +1.3] dB & live cohesion <= 0.39 dB",
    'balkan9_masinko_solo_10':"blistering 9/8 (2+2+2+3) Ethiopian muted-trumpet/bari/masinko counter-break in balkan_chase_9 bars 4-6 answering t4 v18 & t6 v18",
    'addis_masinko_reed_10': "Ethiopian bowed masinko + washint reed hybrid (addis_masinko: bowed + reed + pvoc + ring + clip + autolevel, zero async LFO) Law-75/80 twin -> t5 78 features",
    'earth_38_coh33_10':     "surgical 37/38 Hz lift + 46 Hz notch + 213/3078 Hz cohesion polish -> ALL 38/38 strictly inside [-1.2, +1.2] dB & live cohesion <= 0.35 dB",
    'kemet5_tuba_coda_11':   "fiery 5/4 Sons-of-Kemet tuba + masinko + baritone-sax coda tag in kemet_tuba_5 bars 0-3 & 8-11 answering t6 v19 refract9_t5v10_balkan_chase_19 & t4 v19",
    'addis_washint_ott_11':  "Ethiopian washint bamboo flute + vowel wavetable hybrid (addis_washint: wind jet + wavetable + ott + crush + radio + octave pitch + unheld freeze, zero async LFO) Law-75/80 twin + Lorenz var (gen:lorenz) -> t5 86 features",
    'earth_44_coh26_11':     "surgical 45.5 Hz notch + 37 Hz lift -> pulls 44 Hz inside +0.9 dB so ALL 38/38 sit strictly inside [-1.0, +1.0] dB on BOTH seeds & live cohesion <= 0.28 dB",
    'head6_kemet_twin_12':   "luminous 6/4 Ethiopian Tezeta trumpet+vibes+horn Law-75/80 matched 4-bar twin across addis_head_6 A' & red_earth_shout_6 A + coda_6 tag answering t4 v20/v21, t6 v20, & t8 v20",
    'addis_kemet_vars_12':   "Afro-futurist Ethio-fusion drone shimmer (addis_kemet_drone: gendyn + shepard + shape:fold + 16-band vocoder with Law-81 -24 dB trim, zero async LFO) Law-75/80 twin across addis_head_6 A' & red_earth_shout_6 A + subtle lsystem/life/walk trio + Henon var -> t5 94 features",
    'earth_coh20_12':        "6-band 7-track album-mean targeted mid/high cohesion EQ (105/-0.5, 230/+0.8, 547/-0.6, 641/+0.8, 1200/-0.5, 3078/-0.5 — zero extra 44.5 Hz cut per Law 82) -> live cohesion <= 0.23 dB & dcv >= 0.43",
    'addis6_cosmic_brass_13':"fiery 6/4 Ethiopian Tezeta trumpet + trombone + addis_washint Law-75/80 matched 4-bar twin across loud addis_head_6 A' & red_earth_shout_6 A answering t8 v21, t2 v22, & t4 v22",
    'addis_sync_just_13':    "Ethio-fusion 5-limit Just-Intonation hard-sync shimmer (addis_sync_just: tuning/edo/steps/ramp + sync, zero async LFO) + vosim-bell shimmer (vosim + swing_drift) Law-75/80 twin + Law-72 coda_4 ritardando (tempo map) -> t5 102 features",
    'earth_coh16_13':        "6-band 7-track album-mean targeted cohesion EQ (61/-0.4, 133/+0.8, 250/+0.6, 468/+0.4, 547/-0.5, 1643/-0.4 — zero extra 44.5 Hz cut per Law 82) -> sub-0.19 dB live cohesion & dcv >= 0.43",
    'addis6_tangent_brass_14':"fiery front-and-center 6/4 Ethiopian Tezeta horns + reed + trumpet + trombone + vibes Law-75/80 twin across addis_head_6 A' & red_earth_shout_6 A answering t6 v23, t2 v23, & t4 v23",
    'addis_drone_audible_14': "answers eco 7dab9317c null-test audit: lifts addis_kemet_drone +29 dB (-22/-27 dB warm D-Tezeta vocoder pad) & addis_sync_just/vosim/gen trio into null-test verified audible balance",
    'earth_coh15_14':         "5-band mid/high 7-track album-mean targeted cohesion EQ (zero extra 44.5 Hz cut per Law 82) -> <= 0.16 dB live cohesion across 7 tracks & ALL 38/38 in [-0.9, +0.9] dB",
    'addis6_silver_saffron_15':"fiery syncopated 6/4 Ethiopian Tezeta horns + trumpet + reed + vibes Law-75/80 twin across loud addis_head_6 A' & red_earth_shout_6 A answering t6 v24 & t4 v24",
    'addis_masinko_audible_15':"lifts Ethiopian bowed masinko + washint reed hybrid addis_masinko (+18.0 dB -> 0.0 dB, zero freeze tail per Law 90) with 6/4 Tezeta counterpoint into null-test verified audible balance",
    'earth_coh14_15':         "pure 11-band mid-high 7-track album-mean targeted cohesion EQ (zero low-band or 44.5 Hz EQ per Law 82/87!) -> <= 0.15/0.15 dB live cohesion & ALL 12/12 100/100",
    'addis6_frevo_hyper_16':  "fiery 6/4 Ethiopian Tezeta upper-harmony trumpet + reed + horns + vibes Law-75/80 twin STRICTLY across loud addis_head_6 A' & red_earth_shout_6 A (zero highlife_7/balkan_chase_9 per Law 82) answering t4 v25, t6 v25, & t8 v25",
    'addis_krar_audible_16':  "lifts freeze-free Ethiopian plucked 6-string krar + phaser addis_krar (+13.5 dB -> +2.0 dB, zero freeze tail per Law 90) with 6/4 Tezeta counterpoint into null-test verified audible balance",
    'earth_coh11_16':         "pure 3-band mid-high 7-track album-mean targeted cohesion EQ (250/+0.3, 749/+0.3, 1643/-0.4 — zero low-band or 44.5 Hz touch per Law 82/87!) -> <= 0.12/0.12 dB live cohesion",
    'addis6_tangent_saffron_17': "fiery 6/4 Ethiopian Tezeta horns + trombone + vibes Law-75/80 twin STRICTLY across loud addis_head_6 A' & red_earth_shout_6 A (zero highlife_7/balkan_chase_9 per Law 82) answering t4 v27, t6 v26, & t8 v26",
    'addis_sync_audible_17':     "lifts 100% highlife_7-free, balkan_chase_9-free, & freeze-free 5-limit Just-Intonation hard-sync Ethiopian lead addis_sync_just (+26.0 dB from -34.0 -> -8.0 dB, +36 dB over base) + 6/4 Tezeta counterpoint into null-test verified audible balance",
    'earth_coh10_17':            "pure 4-band mid-high 7-track album-mean targeted cohesion EQ (468/-0.4, 641/-0.25, 877/-0.45, 1643/-0.2 — zero low-band, 44.5 Hz, or 1200 Hz touch per Law 82/87!) -> <= 0.13/0.11 dB live cohesion",
    'addis6_cosmic_saffron_18':  "warm crisp 6/4 Ethiopian Tezeta upper-harmony trumpet + vibes Law-75/80 twin STRICTLY across loud addis_head_6 A' & red_earth_shout_6 A (zero highlife_7/balkan_chase_9 per Law 82) answering t8 v27 & t4 v28",
    'addis_vosim_audible_18':    "lifts 100% highlife_7-free, balkan_chase_9-free, freeze-free, & radio/lpc-free VOSIM vocal-bell addis_vosim (+39.0 dB -> +7.0 dB, +47 dB over base) + 6/4 Tezeta strikes into null-test verified audible balance",
    'earth_coh09_18':            "pure 4-band mid-high 7-track album-mean targeted cohesion EQ (292/-0.35, 1026/+0.3, 1404/-0.3, 5767/-0.2 — zero low-band, 44.5 Hz, or 1200 Hz touch per Law 82/87!) -> <= 0.13/0.11 dB live cohesion",
    'addis6_pocket_tangent_19':  "warm crisp 6/4 Ethiopian Tezeta horns + trombone + vibes Law-75/80 twin STRICTLY across loud addis_head_6 A (bars 0-3) & red_earth_shout_6 A (zero highlife_7/balkan_chase_9 per Law 82) answering t2 v29 & t6 v28",
    'addis_balafon_audible_19':  "lifts 100% freeze-free, radio/lpc-free, & balkan_chase_9-free granular-cloud modal balafon addis_balafon (+17.0 dB -> +4.0 dB) + 6/4 Tezeta balafon strikes into null-test verified audible balance",
    'earth_coh08_19':            "pure surgical 5-band mid-high 7-track album-mean targeted cohesion EQ (400/+0.3, 877/-0.3, 2631/-0.3, 4213/-0.2, 14792/-0.25 — zero low-band, 44.5 Hz, or 1200 Hz touch per Law 82/87!) -> <= 0.13/0.12 dB live cohesion",
    'addis6_cosmic_velvet_20':   "warm crisp 6/4 Ethiopian Tezeta reed + horns + vibes Law-75/80 twin strictly across fresh loud addis_head_6 A (bars 0-3) & red_earth_shout_6 A (zero highlife_7/balkan_chase_9 per Law 82) answering t8 v29",
    'addis_walk_audible_20':     "lifts 100% highlife_7-free, balkan_chase_9-free, seam-free, freeze-free, & radio/lpc-free Ethiopian Tezeta random-walk modal-vibes addis_walk (+27.0 dB -> -1.0 dB, +31.0 dB over base) inside loud red_earth_shout_6 into null-test verified audible balance",
    'earth_coh07_20':            "pure surgical 2-band mid-high 7-track album-mean targeted cohesion EQ (877/-0.25, 1643/-0.30 — zero low-band, 44.5 Hz, or 1200 Hz touch per Law 82/87!) -> <= 0.12/0.11 dB live cohesion",
    'addis6_silver_burn_21':     "warm crisp 6/4 Ethiopian Tezeta trombone + reed + vibes Law-75/80 twin strictly across fresh loud addis_head_6 A (bars 0-3) & red_earth_shout_6 A (zero highlife_7/balkan_chase_9 per Law 82) answering t6 v30 & t4 v30",
    'addis_life_audible_21':     "lifts 100% highlife_7-free, balkan_chase_9-free, seam-free, freeze-free, & radio/lpc-free Conway's Game of Life glider modal-vibes addis_life (+26.0 dB -> -2.0 dB, +30.0 dB over base, pan +0.32) inside loud red_earth_shout_6 into null-test verified audible balance",
    'earth_coh06_21':            "pure surgical 2-band mid-high 7-track album-mean targeted cohesion EQ (547/+0.20, 1922/+0.30 — zero low-band, 44.5 Hz, or 1200 Hz touch per Law 82/87!) -> <= 0.12/0.11 dB live cohesion",
    'addis6_tangent_valsa_22':   "warm crisp 6/4 Ethiopian Tezeta trombone + reed + vibes Law-75/80 twin strictly across fresh loud addis_head_6 A (bars 0-3) & red_earth_shout_6 A (zero highlife_7/balkan_chase_9 per Law 82) answering t6 v31 & t4 v31",
    'addis_lsys_audible_22':     "lifts 100% highlife_7-free, balkan_chase_9-free, seam-free, freeze-free, & radio/lpc-free L-system Lindenmayer fractal modal-vibes addis_lsys (+24.0 dB -> -4.0 dB, +28.0 dB over base, pan -0.32 opposing addis_life) inside loud red_earth_shout_6 into null-test verified audible balance",
    'earth_coh05_22':            "pure surgical 2-band mid-high 7-track album-mean targeted cohesion EQ (1643/-0.20, 2249/-0.20 — zero low-band, 44.5 Hz, or 1200 Hz touch per Law 82/87!) -> <= 0.11/0.10 dB live cohesion",
    'addis6_prism_frevo_23':     "warm crisp 6/4 Ethiopian Tezeta trombone + reed + vibes Law-75/80 twin strictly across fresh loud addis_head_6 A (bars 0-3) & red_earth_shout_6 A (zero highlife_7/balkan_chase_9 per Law 82) answering t6 v32 & t4 v32",
    'markov_vibes_audible_23':   "lifts 100% highlife_7-free, balkan_chase_9-free, seam-free, freeze-free, & radio/lpc-free Markov-chain modal-vibes markov_vibes (+6.5 dB -> -2.0 dB, pan -0.28, LEV_FX) inside loud addis_head_6 into null-test verified audible balance",
    'earth_coh04_23':            "pure surgical 2-band mid-high 7-track album-mean targeted cohesion EQ (342/-0.15, 468/-0.15 — zero low-band, 44.5 Hz, or 1200 Hz touch per Law 82/87!) -> <= 0.11/0.10 dB live cohesion",
    'addis6_tangent_burn_24':    "warm crisp 6/4 Ethiopian Tezeta trombone + reed + vibes Law-75/80 twin strictly across fresh loud addis_head_6 A (bars 0-3) & red_earth_shout_6 A (zero highlife_7/balkan_chase_9 per Law 82) answering t6 v33 & t4 v33",
    'ca_agogo_audible_24':       "lifts 100% highlife_7 bars 6-10-free, balkan_chase_9-free, seam-free, freeze-free, & radio/lpc-free Rule-90 CA modal-vibes ca_agogo (+9.5 dB -> -3.0 dB, pan +0.34, LEV_FX) inside highlife_7 bars 0-1 into null-test verified audible balance",
    'earth_coh03_24':            "pure surgical 3-band mid-high 7-track album-mean targeted cohesion EQ (547/+0.15, 1026/+0.15, 3078/+0.15 — zero low-band, 44.5 Hz, or 1200 Hz touch per Law 82/87!) -> <= 0.11/0.10 dB live cohesion",
    'addis6_prism_agogo_25':     "warm crisp 6/4 Ethiopian Tezeta trombone + reed + vibes Law-75/80 twin strictly across fresh loud addis_head_6 A (bars 0-3) & red_earth_shout_6 A (zero highlife_7/balkan_chase_9 per Law 82) answering t6 v34, t4 v34, & t8 v33",
    'addis_plate_audible_25':    "lifts 100% deterministic, seam-free, freeze-free, & radio/lpc-free ceremonial bronze plate/gong/comb/sympathetic twin addis_plate (+27.5 dB -> +8.0 dB, pan +0.28, LEV_FX) into null-test verified audible balance",
    'earth_coh02_25':            "pure surgical 4-band mid-high 7-track album-mean targeted cohesion EQ (468/-0.15, 749/+0.12, 877/-0.12, 12643/-0.12 — zero low-band, 44.5 Hz, or 1200 Hz touch per Law 82/87!) -> <= 0.11/0.10 dB live cohesion",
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

def voice(root_name, qual, alt=0, lo=52, hi=75):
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

PROG_DUSK = [
    ('E', 'm11'), ('B', 'm11'), ('G', 'maj9#11'), ('F#', '7b9'),
    ('B', 'm11'), ('F#', '13sus'),
]
PROG_CLAVE = [
    ('B', 'm11'), ('B', 'm11'), ('E', '13#11'), ('G', 'maj9#11'),
    ('B', 'm11'), ('A', '13#11'), ('G', 'maj9#11'), ('F#', '7b9'),
]
PROG_HEAD = [
    ('B', 'm11'), ('E', '13#11'), ('G', 'maj9#11'), ('F#', '7b9'),
    ('C', 'maj9#11'), ('A', 'm11'), ('G', 'maj9#11'), ('F#', '7b9'),
    ('B', 'm11'), ('E', '13#11'), ('G', 'maj9#11'), ('F#', '7b9'),
]
PROG_KEMET = [
    ('C#', 'm11'), ('A', 'maj9#11'), ('F', 'maj9#11'), ('G#', '7alt'),
    ('C#', 'm11'), ('A', 'maj9#11'), ('F', 'maj9#11'), ('G#', '7alt'),
    ('C#', 'm11'), ('A', 'maj9#11'), ('F', 'maj7#5'), ('E', '13sus'),
]
PROG_NOCTURNE = [
    ('Eb', 'maj9#11'), ('Eb', 'maj7#5'), ('B', 'maj9#11'), ('B', 'maj9#11'),
    ('G', 'maj9#11'), ('G', 'maj7#5'), ('A', '13sus'), ('A', '13sus'),
    ('F', 'maj9#11'), ('C#', '7alt'),
]
PROG_HIGHLIFE = [
    ('F#', 'm11'), ('F#', 'm11'), ('G', 'maj9#11'), ('A', '13#11'),
    ('F#', 'm11'), ('F#', 'm11'), ('G', 'maj9#11'), ('E', '13sus'),
    ('F#', 'm11'), ('B', '13#11'), ('G', 'maj9#11'), ('C#', '7b9'),
]
PROG_BALKAN = [
    ('F#', '7b9'), ('G', 'm11'), ('F#', '7b9'), ('G', 'm11'),
    ('F#', '7b9'), ('G', 'm11'), ('E', '7alt'), ('A', '7b9'),
]
PROG_DRUMBRASS = [
    ('D', 'm11'), ('Bb', 'maj9#11'), ('G', '13#11'), ('A', '7b9'),
    ('D', 'm11'), ('Bb', 'maj9#11'), ('G', '13#11'), ('A', '7b9'),
    ('D', 'm11'), ('F#', '13sus'),
]
PROG_SHOUT = [
    ('B', 'm11'), ('Eb', 'maj7#5'), ('G', 'maj9#11'), ('B', 'm11'),
    ('E', '13#11'), ('Ab', 'maj9#11'), ('C', 'maj9#11'), ('F#', '7b9'),
    ('D', 'maj9#11'), ('F#', 'm11'),
]
PROG_CODA_6 = [('D', 'maj9#11'), ('B', 'm11'), ('A', 'maj9#11')]
PROG_CODA_4 = [('F#', 'm11'), ('A', 'maj9#11'), ('F#', 'm11'), ('A', 'maj9#11')]

def get_sections():
    secs = [
        ('ethio_dusk_6',     6, 6.0, PROG_DUSK),
        ('clave_groove_6',   8, 6.0, PROG_CLAVE),
        ('addis_head_6',    12, 6.0, (PROG_HEAD[:4] + [('C','maj7#5'),('C','maj7#5'),('Bb','maj7#5'),('Bb','maj7#5')] + PROG_HEAD[8:]) if ON['mulatu_chromatic_b_4'] else PROG_HEAD),
        ('kemet_tuba_5',    12, 5.0, PROG_KEMET),
        ('nocturne_6',      10, 6.0, PROG_NOCTURNE),
        ('highlife_7',      12, 7.0, PROG_HIGHLIFE),
    ]
    if ON['balkan_ethio_9_2']:
        secs.append(('balkan_chase_9', 8, 4.5, PROG_BALKAN))
    secs += [
        ('drum_brass_5',    10, 5.0, [('D','m11'),('Bb','maj9#11')]*4 + [('D','m11'),('F#','13sus')] if ON['azmari_brass_duel_3'] else PROG_DRUMBRASS),
        ('red_earth_shout_6',10, 6.0, PROG_SHOUT),
        ('coda_6',           3, 6.0, PROG_CODA_6),
        ('coda_4',           4, 4.0, PROG_CODA_4),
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
    t_names = ['drums', 'ride', 'afro', 'djembe', 'tuba', 'bass', 'sub',
               'farfisa', 'vibes', 'strat', 'piano', 'horns', 'trombone', 'reed', 'trumpet']
    if ON['afro_wah_trade_2']:
        t_names.append('wah_strat')
    if ON['ladder_farfisa_pump_3']:
        t_names.append('farfisa_ladder')
    if ON['afrofuturist_lpc_4']:
        t_names.append('lpc_horn')
    if ON['kemet_tuba_trade_5']:
        t_names.append('addis_bb_organ')
    if ON['addis_tanh_sax_6']:
        t_names.append('addis_tanh_bari')
    if ON['addis_orbit_fm_7']:
        t_names.append('addis_fm_rhodes')
    if ON['addis_kora_phaser_8']:
        t_names += ['addis_krar', 'addis_balafon']
    if ON['addis_plate_symp_9']:
        t_names.append('addis_plate')
    if ON['addis_masinko_reed_10']:
        t_names.append('addis_masinko')
    if ON['addis_washint_ott_11']:
        t_names.append('addis_washint')
    if ON['addis_kemet_vars_12']:
        t_names.append('addis_kemet_drone')
    if ON['addis_sync_just_13']:
        t_names.extend(['addis_sync_just', 'addis_vosim'])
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
    # 1. POLYRHYTHMIC PERCUSSION
    # =========================================================================
    BELL_12_8 = [(0.0, 'ah', 0.84), (1.0, 'al', 0.72), (2.0, 'ah', 0.80), (2.5, 'al', 0.76),
                 (3.5, 'ah', 0.82), (4.5, 'al', 0.72), (5.5, 'ah', 0.76)]

    for b in bars:
        sec, i, nb, t0, bpb = b['sec'], b['i'], b['nb'], b['t0'], b['bpb']

        if sec == 'ethio_dusk_6':
            if i >= 1:
                add('djembe', t0 + 0.0, 0.30, 'b', 0.56 + 0.03 * i)
                add('djembe', t0 + 3.0, 0.28, 'c', 0.50 + 0.03 * i)
                add('afro', t0 + 2.0, 0.16, 'sk', 0.44)
                add('afro', t0 + 5.0, 0.16, 'sk', 0.42)
                if ON['tezeta_cadenza_6'] and 2 <= i <= 4:
                    # 12/8 talking-drum Tezeta micro-cadenza (dotted-eighth / triplet hemiola over 6/4!)
                    for off, dp, dv in [(1.5, 't', 0.56), (2.25, 's', 0.60), (3.75, 't', 0.54), (4.5, 'b', 0.64), (5.25, 's', 0.58)]:
                        add('djembe', t0 + off, 0.18, dp, dv + 0.03 * (i - 2))
                    if i in (3, 4):
                        add('afro', t0 + 1.5, 0.16, 'cl', 0.52)
                        add('afro', t0 + 4.5, 0.16, 'ah', 0.56)
            if i == 5:
                for off, p, v in [(4.0, 't', 0.68), (4.5, 's', 0.74), (4.75, 't', 0.76),
                                  (5.0, 's', 0.82), (5.25, 't', 0.80), (5.5, 's', 0.86), (5.75, 'b', 0.88)]:
                    add('djembe', t0 + off, 0.18, p, v)
                add('afro', t0 + 4.5, 0.18, 'cl', 0.78)
                add('afro', t0 + 5.5, 0.18, 'ah', 0.82)

        elif sec in ('clave_groove_6', 'addis_head_6', 'red_earth_shout_6'):
            if (sec == 'addis_head_6' and i == 6) or (sec == 'red_earth_shout_6' and i == 4):
                for hit_t in (0.0, 2.25, 4.5):
                    add('drums', t0 + hit_t, 0.24, 'k', 0.90)
                    add('drums', t0 + hit_t, 0.24, 'cp', 0.86)
                    add('drums', t0 + hit_t, 0.22, 's', 0.84)
                    add('djembe', t0 + hit_t, 0.24, 's', 0.88)
                    add('afro', t0 + hit_t, 0.20, 'ah', 0.88)
                add('ride', t0 + 0.0, 2.6, 'c', 0.74)
                for off, p, v in [(5.0, 't', 0.78), (5.25, 's', 0.82), (5.5, 't', 0.84), (5.75, 's', 0.88)]:
                    add('djembe', t0 + off, 0.16, p, v)
                    add('drums', t0 + off, 0.16, 't' if p == 't' else 's', v * 0.92)
                continue

            chamber_a = (sec == 'addis_head_6' and i < 4)
            hot = (sec == 'red_earth_shout_6') or (sec == 'addis_head_6' and i >= 8)
            loud = 0.88 if chamber_a else (1.06 if hot else 1.0)

            for off, p, v in BELL_12_8:
                add('afro', t0 + off, 0.18, p, v * loud)
            for off in (0.75, 1.75, 2.75, 3.75, 4.75, 5.75):
                add('afro', t0 + off, 0.14, 'sk', 0.74 * loud)
            if not chamber_a:
                for off in (0.0, 1.5, 3.0, 4.75):
                    add('afro', t0 + off, 0.16, 'cl', 0.76 * loud)

            for off, p, v in [(0.0, 'b', 0.86), (0.75, 't', 0.78), (1.5, 's', 0.80), (2.25, 't', 0.80),
                              (3.0, 'c', 0.84), (3.75, 't', 0.82), (4.5, 's', 0.84), (5.25, 't', 0.82), (5.75, 's', 0.84)]:
                add('djembe', t0 + off, 0.18, p, v * loud)
            if ON['mulatu_chromatic_b_4'] and sec == 'addis_head_6' and i in (4, 5, 7):
                for off, p, v in [(1.0, 'b', 0.84), (1.25, 't', 0.82), (4.0, 'c', 0.86), (4.25, 's', 0.84)]:
                    add('djembe', t0 + off, 0.14, p, v)

            if chamber_a:
                add('drums', t0 + 0.0, 0.24, 'k', 0.76)
                add('drums', t0 + 3.0, 0.24, 'k', 0.66)
                add('drums', t0 + 1.5, 0.20, 'rs', 0.62)
                add('drums', t0 + 4.5, 0.20, 'rs', 0.60)
                for q in range(6):
                    add('ride', t0 + q, 0.26, 'rd', 0.58 if q in (0, 3) else 0.42)
            else:
                if i == 0 or i % 4 == 0:
                    add('ride', t0, 2.2, 'c', 0.72 * loud)
                for off, v in [(0.0, 0.88), (1.75, 0.72), (3.0, 0.86), (4.75, 0.76)]:
                    kb = 1.08 if (ON['tangent_echo_low_2'] and off == 0.0) else 1.0
                    add('drums', t0 + off, 0.24, 'k', v * loud * kb)
                for off, p, v in [(0.75, 's', 0.66), (1.25, 'rs', 0.72), (2.0, 's', 0.82), (2.75, 'rs', 0.80),
                                  (3.75, 's', 0.68), (4.0, 's', 0.84), (5.0, 's', 0.80), (5.25, 's', 0.68), (5.75, 'rs', 0.82)]:
                    add('drums', t0 + off, 0.18, p, v * loud)
                if hot:
                    add('drums', t0 + 2.0, 0.18, 'cp', 0.68)
                    add('drums', t0 + 5.0, 0.18, 'cp', 0.76)
                for q in range(6):
                    accent = (q in (0, 3))
                    add('ride', t0 + q, 0.26, 'rd', (0.72 if accent else 0.52) * loud)
                    if (not ON['tangent_echo_low_2']) or accent:
                        add('ride', t0 + q + 0.5, 0.18, 'rds', 0.44 * loud)
                    add('drums', t0 + q + 0.75, 0.14, 'oh' if q == 5 else 'h', 0.76 * loud)
                if i % 4 == 3:
                    add('drums', t0 + 5.25, 0.18, 't', 0.78 * loud)
                    add('drums', t0 + 5.5, 0.18, 's', 0.84 * loud)
                    add('drums', t0 + 5.75, 0.18, 't', 0.82 * loud)

        elif sec == 'kemet_tuba_5':
            if 4 <= i < 8:
                for off, p, v in [(0.0, 'b', 0.86), (1.0, 't', 0.76), (1.5, 's', 0.82),
                                  (2.5, 't', 0.72), (3.0, 'c', 0.86), (4.0, 's', 0.84), (4.75, 't', 0.74)]:
                    add('djembe', t0 + off, 0.18, p, v)
                add('drums', t0 + 1.5, 0.18, 'cp', 0.80)
                add('drums', t0 + 3.0, 0.18, 'cp', 0.84)
                add('drums', t0 + 4.5, 0.18, 'cp', 0.76)
                for off in (0.0, 1.5, 3.0, 4.0):
                    add('afro', t0 + off, 0.16, 'ah' if off in (0.0, 3.0) else 'al', 0.74)
                if i == 7:
                    for off, p, v in [(3.5, 't', 0.78), (3.75, 's', 0.82), (4.0, 't', 0.84),
                                      (4.25, 's', 0.86), (4.5, 't', 0.88), (4.75, 's', 0.90)]:
                        add('drums', t0 + off, 0.16, p, v)
            else:
                if i in (0, 8):
                    add('ride', t0, 2.0, 'c', 0.74)
                for off, v in [(0.0, 0.88), (1.75, 0.74), (3.0, 0.86), (4.25, 0.72)]:
                    kb = 1.08 if (ON['tangent_echo_low_2'] and off == 0.0) else 1.0
                    add('drums', t0 + off, 0.24, 'k', v * kb)
                for off, p, v in [(0.75, 's', 0.66), (1.0, 's', 0.82), (2.25, 'rs', 0.78), (3.5, 's', 0.84), (4.25, 's', 0.68), (4.75, 'rs', 0.80)]:
                    add('drums', t0 + off, 0.18, p, v)
                for q in range(5):
                    accent = (q in (0, 3))
                    add('ride', t0 + q, 0.24, 'rd', 0.72 if accent else 0.50)
                    if (not ON['tangent_echo_low_2']) or accent:
                        add('ride', t0 + q + 0.5, 0.18, 'rds', 0.44)
                    add('drums', t0 + q + 0.75, 0.14, 'oh' if q == 4 else 'h', 0.76)
                for off, p, v in [(0.0, 'ah', 0.82), (1.0, 'al', 0.76), (2.0, 'ah', 0.78),
                                  (3.0, 'ah', 0.84), (4.0, 'al', 0.72), (0.75, 'sk', 0.54), (2.75, 'sk', 0.56), (4.75, 'sk', 0.58)]:
                    add('afro', t0 + off, 0.16, p, v)
                for off, p, v in [(0.0, 'b', 0.84), (1.5, 's', 0.80), (3.0, 'c', 0.84), (4.25, 's', 0.80)]:
                    add('djembe', t0 + off, 0.18, p, v)

        elif sec == 'nocturne_6':
            if i in (0, 4, 8):
                add('ride', t0 + 0.0, 3.8, 'c', 0.40)
            if i == nb - 1:
                for off, p, v in [(4.5, 't', 0.76), (4.75, 's', 0.74), (5.0, 't', 0.78),
                                  (5.25, 's', 0.82), (5.5, 't', 0.84), (5.75, 's', 0.88)]:
                    add('drums', t0 + off, 0.18, p, v)

        elif sec == 'highlife_7':
            if i in (4, 5):
                if ON['afro_wah_trade_2']:
                    # Raw naked djembe + afro-perc + handclap + wah-strat percussion breakdown!
                    if i == 4:
                        add('ride', t0, 3.4, 'c', 0.62)
                    for off, p, v in [(0.0, 'b', 0.86), (1.0, 't', 0.74), (2.0, 's', 0.82), (4.0, 'c', 0.86), (5.5, 's', 0.82)]:
                        add('djembe', t0 + off, 0.18, p, v)
                    for off, p, v in [(0.0, 'ah', 0.80), (1.5, 'al', 0.70), (3.0, 'ah', 0.78), (4.5, 'al', 0.72), (6.0, 'cl', 0.78)]:
                        add('afro', t0 + off, 0.16, p, v)
                    add('drums', t0 + 2.0, 0.18, 'cp', 0.78)
                    add('drums', t0 + 5.0, 0.18, 'cp', 0.82)
                    if i == 5:
                        for off, p, v in [(5.75, 't', 0.80), (6.0, 's', 0.84), (6.25, 't', 0.86), (6.5, 's', 0.88), (6.75, 'k', 0.90)]:
                            add('drums', t0 + off, 0.18, p, v)
                    continue
                if i == 4:
                    add('ride', t0, 3.4, 'c', 0.64)
                add('drums', t0 + 0.0, 0.25, 'k', 0.72)
                add('drums', t0 + 4.0, 0.25, 'k', 0.68)
                for off, p, v in [(0.0, 'ah', 0.76), (1.5, 'al', 0.66), (3.0, 'ah', 0.74), (4.5, 'al', 0.68), (6.0, 'cl', 0.74)]:
                    add('afro', t0 + off, 0.16, p, v)
                if i == 5:
                    for off, p, v in [(5.75, 't', 0.78), (6.0, 's', 0.82), (6.25, 't', 0.84), (6.5, 's', 0.88), (6.75, 'k', 0.88)]:
                        add('drums', t0 + off, 0.18, p, v)
                continue
            if i == 8:
                for hit_t in (0.0, 2.25, 4.5):
                    add('drums', t0 + hit_t, 0.24, 'k', 0.90)
                    add('drums', t0 + hit_t, 0.24, 's', 0.88)
                    add('drums', t0 + hit_t, 0.24, 'cp', 0.86)
                    add('djembe', t0 + hit_t, 0.22, 's', 0.88)
                add('ride', t0, 2.5, 'c', 0.78)
                add('drums', t0 + 6.25, 0.18, 't', 0.82)
                add('drums', t0 + 6.5, 0.18, 's', 0.86)
                add('drums', t0 + 6.75, 0.18, 't', 0.88)
                continue

            if i in (0, 6):
                add('ride', t0, 2.2, 'c', 0.74)
            for off, v in [(0.0, 0.88), (1.75, 0.74), (3.0, 0.82), (4.0, 0.86), (5.75, 0.76)]:
                add('drums', t0 + off, 0.24, 'k', v)
            for off, p, v in [(0.75, 's', 0.68), (1.0, 's', 0.82), (2.75, 'rs', 0.80), (3.0, 's', 0.80), (4.75, 's', 0.68), (5.0, 's', 0.84), (6.25, 'rs', 0.80)]:
                add('drums', t0 + off, 0.18, p, v)
            for q in range(7):
                add('ride', t0 + q, 0.24, 'rd', 0.72 if q in (0, 4) else 0.50)
                add('ride', t0 + q + 0.5, 0.16, 'rds', 0.44)
                add('drums', t0 + q + 0.75, 0.14, 'oh' if q == 6 else 'h', 0.76)
            add('drums', t0 + 1.25, 0.16, 'rs', 0.66)
            add('drums', t0 + 3.75, 0.16, 'rs', 0.68)
            add('drums', t0 + 5.25, 0.16, 'rs', 0.68)

        elif sec == 'balkan_chase_9':
            # Brand-new 9/8 (2+2+2+3 = 1.0 + 1.0 + 1.0 + 1.5 b = 4.5 b) Balkan-Ethio street-parade brass chase!
            if i == 7:
                # Dramatic bar-7 unison brass/handclap band-stop launching into drum_brass_5!
                for hit_t in (0.0, 1.5, 3.0):
                    add('drums', t0 + hit_t, 0.24, 'k', 0.94)
                    add('drums', t0 + hit_t, 0.24, 'cp', 0.90)
                    add('djembe', t0 + hit_t, 0.22, 's', 0.92)
                    add('afro', t0 + hit_t, 0.20, 'ah', 0.90)
                add('ride', t0, 2.5, 'c', 0.82)
                for off, p, v in [(3.75, 't', 0.84), (4.0, 's', 0.88), (4.25, 't', 0.90)]:
                    add('drums', t0 + off, 0.16, p, v)
                continue
            if i in (0, 4):
                add('ride', t0, 1.8, 'c', 0.78)
            # Crisp 9/8 (2+2+2+3) Balkan tapan/djembe & agogo pocket (no hi-hat clutter -> strong cycle 9/18!)
            add('drums', t0 + 0.0, 0.24, 'k', 0.94)
            add('drums', t0 + 3.0, 0.24, 'k', 0.86)
            for off, p, v in [(1.0, 'rs', 0.78), (2.0, 's', 0.84), (3.5, 'cp', 0.84), (4.0, 's', 0.82)]:
                add('drums', t0 + off, 0.18, p, v)
            for off, p, v in [(0.0, 'b', 0.92), (0.5, 't', 0.72), (1.0, 's', 0.84), (2.0, 'c', 0.86),
                              (2.5, 't', 0.74), (3.0, 'b', 0.90), (3.75, 's', 0.86), (4.25, 't', 0.78)]:
                add('djembe', t0 + off, 0.16, p, v)
            for off, p, v in [(0.0, 'ah', 0.88), (0.75, 'sk', 0.68), (1.0, 'al', 0.78), (1.75, 'sk', 0.68),
                              (2.0, 'ah', 0.82), (2.75, 'sk', 0.70), (3.0, 'ah', 0.88), (3.75, 'cl', 0.84), (4.25, 'sk', 0.72)]:
                add('afro', t0 + off, 0.16, p, v)

        elif sec == 'drum_brass_5':
            if ON['azmari_brass_duel_3'] and i < 4:
                # Bars 0-3: NAKED talking-drum/djembe + afro-perc + handclap Azmari cadenza (ZERO kit kick/snare/ride!)
                for off, p, v in [(0.0, 'b', 0.90), (0.75, 't', 0.78), (1.0, 's', 0.84), (1.75, 't', 0.76),
                                  (2.5, 'c', 0.90), (3.25, 's', 0.86), (4.0, 'b', 0.86), (4.5, 's', 0.86)]:
                    add('djembe', t0 + off, 0.16, p, v)
                for off, p, v in [(0.0, 'ah', 0.82), (1.0, 'al', 0.74), (2.5, 'ah', 0.84), (3.5, 'cl', 0.78), (4.0, 'al', 0.72)]:
                    add('afro', t0 + off, 0.16, p, v)
                if i == 3:
                    for off, p, v in [(3.5, 't', 0.80), (3.75, 's', 0.84), (4.0, 't', 0.86),
                                      (4.25, 's', 0.88), (4.5, 't', 0.90), (4.75, 'k', 0.92)]:
                        add('drums', t0 + off, 0.16, p, v)
                continue
            if i in (0, 4):
                add('ride', t0, 2.0, 'c', 0.76)
            for off, v in [(0.0, 0.88), (1.75, 0.74), (2.5, 0.82), (3.75, 0.76)]:
                add('drums', t0 + off, 0.24, 'k', v)
            for off, p, v in [(0.75, 's', 0.68), (1.0, 's', 0.84), (2.25, 'rs', 0.78), (3.0, 's', 0.86), (4.25, 'rs', 0.80), (4.75, 's', 0.84)]:
                add('drums', t0 + off, 0.18, p, v)
            if i < 4:
                for off, p, v in [(0.0, 'b', 0.88), (0.5, 't', 0.76), (0.75, 's', 0.86), (1.5, 't', 0.78),
                                  (2.0, 'c', 0.88), (2.75, 's', 0.88), (3.25, 't', 0.80), (3.75, 's', 0.88), (4.5, 'b', 0.88)]:
                    add('djembe', t0 + off, 0.16, p, v)
                add('drums', t0 + 3.5, 0.18, 't', 0.80)
                add('drums', t0 + 4.0, 0.18, 't', 0.84)
            else:
                for off, p, v in [(0.0, 'b', 0.84), (1.5, 's', 0.80), (3.0, 'c', 0.84), (4.25, 's', 0.80)]:
                    add('djembe', t0 + off, 0.18, p, v)
            for q in range(5):
                add('ride', t0 + q, 0.24, 'rd', 0.74 if q in (0, 2) else 0.50)
                add('drums', t0 + q + 0.75, 0.14, 'oh' if q == 4 else 'h', 0.72)
            for off, p, v in [(0.0, 'ah', 0.84), (1.0, 'al', 0.72), (2.0, 'ah', 0.80), (3.0, 'cl', 0.78), (4.0, 'ah', 0.82)]:
                add('afro', t0 + off, 0.16, p, v)

        elif sec == 'coda_6':
            if i == 0:
                add('ride', t0, 3.0, 'c', 0.58)
            fade = 1.0 - 0.22 * i
            add('drums', t0 + 0.0, 0.25, 'k', 0.58 * fade)
            add('drums', t0 + 3.0, 0.25, 'k', 0.50 * fade)
            add('drums', t0 + 2.0, 0.20, 'rs', 0.48 * fade)
            add('afro', t0 + 0.0, 0.18, 'ah', 0.48 * fade)
            add('afro', t0 + 3.0, 0.18, 'al', 0.44 * fade)

        elif sec == 'coda_4':
            if i == 0:
                add('ride', t0, 5.0, 'c', 0.40)

    # =========================================================================
    # 2. LOW END: TUBA + BASS-FAT + SUB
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

        if sec == 'ethio_dusk_6':
            if i == 5:
                add('tuba', t0, 5.2, nm(r0 + 12), 0.62)
                add('sub', t0, 5.2, nm(r0), 0.52)

        elif sec in ('clave_groove_6', 'addis_head_6', 'red_earth_shout_6'):
            if (sec == 'addis_head_6' and i == 6) or (sec == 'red_earth_shout_6' and i == 4):
                for hit_t in (0.0, 2.25, 4.5):
                    add('tuba', t0 + hit_t, 1.0, nm(r0 + 12), 0.88)
                    add('bass', t0 + hit_t, 1.0, nm(r0), 0.88)
                    add('sub', t0 + hit_t, 1.1, nm(r0), 0.78)
                continue
            v = 0.84 if sec != 'red_earth_shout_6' else 0.90
            add('sub', t0, 2.9, nm(r0), 0.66 if sec != 'red_earth_shout_6' else 0.74)
            add('sub', t0 + 3.0, 2.9, nm(r0), 0.60 if sec != 'red_earth_shout_6' else 0.68)
            pat = [(0.0, 1.2, r0, v), (1.5, 0.6, fifth, v * 0.88), (2.25, 0.6, m7, v * 0.86),
                   (3.0, 1.2, r0 + 12 if i % 2 == 0 else third, v * 0.90), (4.5, 0.6, fifth, v * 0.86), (5.5, 0.45, r_nxt - 1, v * 0.84)]
            for off, ln, m, vel in pat:
                add('bass', t0 + off, ln, nm(m), vel)
            for off, ln, m in [(0.0, 1.1, r0 + 12), (1.75, 0.7, fifth), (3.0, 1.1, r0 + 12), (4.75, 0.7, m7)]:
                add('tuba', t0 + off, ln, nm(m), v * 0.86)

        elif sec == 'kemet_tuba_5':
            intimate = (4 <= i < 8)
            add('sub', t0, 2.9, nm(r0), 0.64)
            add('sub', t0 + 3.0, 1.9, nm(r0), 0.60)
            tuba_pat = [(0.0, 0.85, r0 + 12), (1.0, 0.5, third), (1.75, 0.6, fifth),
                        (3.0, 0.85, r0 + 12), (4.0, 0.45, m7), (4.5, 0.45, r_nxt + 11)]
            for off, ln, m in tuba_pat:
                add('tuba', t0 + off, ln, nm(m), 0.92 if intimate else 0.88)
            if not intimate:
                for off, ln, m in [(0.0, 1.2, r0), (1.75, 0.6, fifth), (3.0, 1.1, r0), (4.25, 0.6, m7)]:
                    add('bass', t0 + off, ln, nm(m), 0.84)

        elif sec == 'nocturne_6':
            add('sub', t0, 5.8, nm(r0), 0.66)
            add('tuba', t0 + 0.0, 2.8, nm(r0 + 12), 0.66)
            add('tuba', t0 + 3.0, 2.8, nm(fifth + 12 if i % 2 == 0 else r0 + 12), 0.62)

        elif sec == 'highlife_7':
            if i in (4, 5):
                if not ON['afrofuturist_lpc_4']:
                    add('sub', t0, 6.8, nm(r0), 0.66)
                    add('tuba', t0 + 0.0, 3.4, nm(r0 + 12), 0.78)
                    add('tuba', t0 + 4.0, 2.8, nm(fifth), 0.74)
                continue
            if i == 8:
                for hit_t in (0.0, 2.25, 4.5):
                    add('tuba', t0 + hit_t, 1.0, nm(r0 + 12), 0.90)
                    add('bass', t0 + hit_t, 1.0, nm(r0), 0.88)
                    add('sub', t0 + hit_t, 1.1, nm(r0), 0.78)
                continue
            add('sub', t0, 3.8, nm(r0), 0.68)
            add('sub', t0 + 4.0, 2.8, nm(r0), 0.64)
            pat = [(0.0, 1.2, r0), (1.75, 0.6, fifth), (2.75, 0.5, m7),
                   (4.0, 1.1, r0 + 12 if i % 2 == 0 else third), (5.5, 0.6, fifth), (6.5, 0.45, r_nxt - 1)]
            for off, ln, m in pat:
                add('bass', t0 + off, ln, nm(m), 0.86)

        elif sec == 'balkan_chase_9':
            # Pure street-parade tuba + full-bar 9/8 sub pedal (NO bass-fat -> Law 67 anti-recurrence!)
            if i == 7:
                for hit_t in (0.0, 1.5, 3.0):
                    add('tuba', t0 + hit_t, 0.9, nm(r0 + 12), 0.94)
                    add('sub', t0 + hit_t, 1.0, nm(r0), 0.82)
                continue
            add('sub', t0 + 0.0, 4.3, nm(r0), 0.72)
            for off, ln, m in [(0.0, 0.85, r0 + 12), (1.0, 0.75, fifth), (2.0, 0.85, r0 + 12),
                               (3.0, 0.9, third), (4.0, 0.45, r_nxt + 11)]:
                add('tuba', t0 + off, ln, nm(m), 0.92)

        elif sec == 'drum_brass_5':
            if not (ON['azmari_brass_duel_3'] and i < 4):
                add('sub', t0, 2.4, nm(r0), 0.68)
                add('sub', t0 + 2.5, 2.4, nm(r0), 0.64)
            for off, ln, m in [(0.0, 0.8, r0 + 12), (1.0, 0.5, fifth), (1.75, 0.5, m7),
                               (2.5, 0.9, r0 + 12), (3.75, 0.5, third), (4.25, 0.5, r_nxt + 11)]:
                add('tuba', t0 + off, ln, nm(m), 0.90 if i < 4 else 0.86)
            if i >= 4:
                for off, ln, m in [(0.0, 1.1, r0), (2.5, 1.1, r0), (4.0, 0.8, fifth)]:
                    add('bass', t0 + off, ln, nm(m), 0.84)

        elif sec == 'coda_6':
            fade = 0.62 - 0.10 * i
            if i == 2:
                add('sub', t0, 5.8, nm(r0), fade * 0.76)

        elif sec == 'coda_4':
            fade = 0.66 - 0.08 * i
            add('sub', t0, 3.8 if i < 3 else 5.2, nm(r0), fade * (0.64 if ON['mulatu_chromatic_b_4'] else 0.82))

    # =========================================================================
    # 3. KEYS & GUITARS
    # =========================================================================
    for b in bars:
        sec, i, nb, t0, bpb, rt, ql = b['sec'], b['i'], b['nb'], b['t0'], b['bpb'], b['root'], b['qual']
        vA = voice(rt, ql, alt=i % 2, lo=54, hi=76)
        vB = voice(rt, ql, alt=(i + 1) % 2, lo=56, hi=79)

        if sec == 'ethio_dusk_6':
            chord('vibes', t0 + 0.0, 2.8, vA[:4], 0.64 + 0.03 * i, strum=0.0)
            chord('vibes', t0 + 3.0, 2.8, vB[:4], 0.58 + 0.03 * i, strum=0.0)

        elif sec in ('clave_groove_6', 'addis_head_6', 'red_earth_shout_6'):
            if (sec == 'addis_head_6' and i == 6) or (sec == 'red_earth_shout_6' and i == 4):
                for hit_t in (0.0, 2.25, 4.5):
                    chord('farfisa', t0 + hit_t, 0.8, vA, 0.82)
                    chord('strat', t0 + hit_t, 0.7, vB[-3:], 0.82)
                continue

            chamber_a = (sec == 'addis_head_6' and i < 4)
            if not (ON['mulatu_chromatic_b_4'] and sec == 'addis_head_6' and 4 <= i < 8):
                chord('vibes', t0 + 0.0, 2.6, vA[:4], 0.66, strum=0.015)
                chord('vibes', t0 + 3.0, 2.6, vB[:4], 0.62, strum=0.015)

            if not chamber_a and not (sec == 'addis_head_6' and i in (8, 9)):
                for off, ln, vs in [(0.0, 1.2, vA), (2.25, 0.9, vB), (3.5, 1.0, vA), (5.25, 0.6, vB)]:
                    chord('farfisa', t0 + off, ln, vs[:4], 0.68)
                for off, ln, vs in [(0.75, 0.45, vB[-3:]), (1.5, 0.5, vA[-3:]), (2.75, 0.45, vB[-3:]),
                                    (3.75, 0.45, vA[-3:]), (4.75, 0.45, vB[-3:])]:
                    chord('strat', t0 + off, ln, vs, 0.68)

        elif sec == 'kemet_tuba_5':
            if not (4 <= i < 8):
                if not (ON['kemet_tuba_trade_5'] and i >= 8):
                    for off, ln, vs in [(0.0, 1.2, vA), (2.25, 0.9, vB), (3.75, 0.9, vA)]:
                        chord('farfisa', t0 + off, ln, vs[:4], 0.68)
                    chord('vibes', t0 + 0.0, 2.6, vA[:4], 0.62)
                for off, ln, vs in [(0.75, 0.45, vB[-3:]), (2.0, 0.5, vA[-3:]), (3.25, 0.45, vB[-3:]), (4.25, 0.45, vA[-3:])]:
                    chord('strat', t0 + off, ln, vs, 0.76)

        elif sec == 'nocturne_6':
            if i >= 6:
                if ON['earth_coda_lift_5']:
                    chord('piano', t0 + 0.0, 5.6, [x + 12 for x in vA[:3]], 0.48, strum=0.0)
                else:
                    chord('farfisa', t0 + 0.0, 5.6, [x + 12 for x in vA[:3]], 0.50)

        elif sec == 'highlife_7':
            if i in (4, 5):
                if ON['afro_wah_trade_2']:
                    # Funky envelope-wah guitar chops during raw percussion breakdown!
                    for off, ln, vs in [(0.0, 0.8, vA[-3:]), (2.0, 0.8, vB[-3:]), (4.0, 0.8, vA[-3:]), (5.5, 0.7, vB[-3:])]:
                        chord('wah_strat', t0 + off, ln, vs, 0.82)
                    if ON['afrofuturist_lpc_4']:
                        for off, m in [(1.0, vA[-1]), (3.0, vB[-1]), (5.0, vA[-2])]:
                            add('lpc_horn', t0 + off, 0.8, nm(m), 0.74)
                    continue
                chord('farfisa', t0 + 0.0, 3.6, vA[:4], 0.76)
                chord('farfisa', t0 + 4.0, 2.8, vB[:4], 0.68)
                continue
            if i == 8:
                for hit_t in (0.0, 2.25, 4.5):
                    chord('farfisa', t0 + hit_t, 0.9, vA[:4], 0.84)
                continue
            if ON['kemet_tuba_trade_5'] and i in (6, 7):
                for off, m in [(0.0, vA[0] - 12), (2.0, vB[0] - 12), (4.0, vA[1] - 12), (5.5, vB[1] - 12)]:
                    add('addis_bb_organ', t0 + off, 1.1, nm(m), 0.76)
            else:
                for off, ln, vs in [(0.0, 1.4, vA), (2.25, 1.2, vB), (4.0, 1.4, vA), (5.75, 0.9, vB)]:
                    chord('farfisa', t0 + off, ln, vs[:4], 0.72)
                chord('vibes', t0 + 0.0, 3.2, vB[:4], 0.60)
            if i >= 6:
                for off, ln, vs in [(0.75, 0.45, vB[-3:]), (2.0, 0.5, vA[-3:]), (4.75, 0.45, vB[-3:])]:
                    chord('wah_strat' if ON['afro_wah_trade_2'] else 'strat', t0 + off, ln, vs, 0.80 if ON['afro_wah_trade_2'] else 0.76)

        elif sec == 'balkan_chase_9':
            # ZERO farfisa, ZERO strat, ZERO vibes -> pure dry Balkan-Ethio street-parade brass & djembe!
            if ON['afrofuturist_lpc_4'] and 4 <= i < 7:
                for off, m in [(0.0, vA[-1]), (2.0, vB[-1]), (3.0, vA[-2])]:
                    add('lpc_horn', t0 + off, 0.75, nm(m), 0.76)
            if ON['kemet_tuba_trade_5'] and 4 <= i < 7:
                for off, m in [(0.0, vA[0] - 12), (2.0, vB[0] - 12), (3.0, vA[1] - 12)]:
                    add('addis_bb_organ', t0 + off, 0.70, nm(m), 0.72)

        elif sec == 'drum_brass_5':
            if ON['azmari_brass_duel_3'] and i < 4:
                # Bars 0-3: soulful unaccompanied Azmari shaper-reed cadenza over naked talking-drum/djembe!
                az = [(0.0, 1.1, 4), (1.25, 0.6, 5), (2.0, 1.1, 6), (3.5, 1.2, 4)] if i % 2 == 0 else                      [(0.0, 1.0, 7), (1.25, 0.6, 6), (2.0, 0.9, 5), (3.0, 1.6, 2)]
                for off, ln, deg in az:
                    m = scale_note(rt, ql, deg, 60)
                    add('reed', t0 + off, ln * 0.94, nm(m), 0.88)
                if ON['afrofuturist_lpc_4']:
                    for off, deg in [(0.75, 2), (2.25, 5), (4.25, 6)]:
                        add('lpc_horn', t0 + off, 0.85, nm(scale_note(rt, ql, deg, 60)), 0.82)
            elif ON['azmari_brass_duel_3'] and i >= 4:
                # Unified 6-bar contrapuntal brass showdown: muted trumpet vs roaring trombone trading phrases!
                trp = [(0.0, 0.8, 7), (1.0, 0.6, 6), (1.75, 0.7, 4)] if i % 2 == 0 else [(2.5, 0.8, 8), (3.5, 0.6, 7), (4.25, 0.7, 6)]
                tbn = [(2.5, 0.8, 4), (3.5, 0.7, 5), (4.25, 0.7, 6)] if i % 2 == 0 else [(0.0, 0.8, 5), (1.0, 0.6, 4), (1.75, 0.7, 2)]
                for off, ln, deg in trp:
                    m = scale_note(rt, ql, deg, 60)
                    add('trumpet', t0 + off, ln * 0.94, nm(m), 0.88)
                    add('horns', t0 + off, ln * 0.90, nm(m - 12), 0.84)
                for off, ln, deg in tbn:
                    m = scale_note(rt, ql, deg, 48)
                    add('trombone', t0 + off, ln * 0.94, nm(m), 0.88)
                    add('reed', t0 + off, ln * 0.92, nm(m + 12), 0.84)
            elif i >= 4:
                chord('farfisa', t0 + 0.0, 1.6, vA[:4], 0.72)
                chord('farfisa', t0 + 2.5, 1.8, vB[:4], 0.76)
                for off, ln, vs in [(0.75, 0.45, vB[-3:]), (3.25, 0.45, vA[-3:])]:
                    chord('strat', t0 + off, ln, vs, 0.76)

        elif sec == 'coda_6':
            fade = 0.74 - 0.08 * i
            hi_v = [x + 12 for x in vA[:4]]
            chord('piano', t0 + 0.0, 2.9, hi_v, fade * 0.86, strum=0.0)
            chord('piano', t0 + 3.0, 2.9, [x + 12 for x in vB[:4]], fade * 0.80, strum=0.0)

        elif sec == 'coda_4':
            fade = 0.72 - 0.06 * i
            voic = [54, 57, 61, 64, 68] if i % 2 == 0 else [57, 61, 64, 68, 75]
            chord('piano', t0 + 0.0, 3.8 if i < 3 else 5.2, voic, fade * 0.88, strum=0.0)
            top = [(0.0, 1.8, 81), (2.0, 1.8, 80)] if i == 0 else (
                  [(0.0, 1.8, 78), (2.0, 1.8, 76)] if i == 1 else (
                  [(0.0, 3.8, 75)] if i == 2 else [(0.0, 4.8, 73)]))
            for off, ln, m in top:
                add('piano', t0 + off, ln, nm(m), fade * 0.80)

    # =========================================================================
    # 4. BRASS, REEDS & SOLOS
    # =========================================================================
    M5A_0 = [(0.0, 0.85, 71), (1.0, 0.5, 73), (1.5, 0.7, 74), (2.25, 0.7, 78), (3.0, 1.2, 79), (4.5, 1.3, 78)]
    M5A_1 = [(0.0, 0.9, 76), (1.0, 0.7, 74), (1.75, 0.7, 73), (2.5, 0.5, 71), (3.0, 1.2, 69), (4.5, 1.3, 71)]
    M5A_B0 = [(0.0, 0.85, 72), (1.0, 0.5, 74), (1.5, 0.7, 76), (2.25, 0.7, 78), (3.0, 1.2, 79), (4.5, 1.3, 81)]
    M5A_B1 = [(0.0, 0.9, 79), (1.0, 0.7, 78), (1.75, 0.7, 76), (2.5, 0.5, 74), (3.0, 1.2, 73), (4.5, 1.3, 74)]

    for b in bars:
        sec, i, nb, t0, bpb, rt, ql = b['sec'], b['i'], b['nb'], b['t0'], b['bpb'], b['root'], b['qual']
        vA = voice(rt, ql, alt=i % 2, lo=52, hi=74)

        if sec == 'ethio_dusk_6':
            if ON['tezeta_cadenza_6'] and i >= 2:
                tez_ph = [
                    [(0.0, 1.4, 78), (1.5, 1.3, 76), (3.0, 1.4, 74), (4.5, 1.3, 71)],
                    [(0.0, 1.4, 76), (1.5, 1.3, 78), (3.0, 1.4, 81), (4.5, 1.3, 78)],
                    [(0.0, 1.4, 74), (1.5, 1.3, 73), (3.0, 1.4, 71), (4.5, 1.3, 74)],
                    [(0.0, 1.4, 73), (1.5, 1.3, 74), (3.0, 1.4, 78), (4.5, 1.3, 76)],
                ][i - 2]
                for off, ln, m in tez_ph:
                    add('trumpet', t0 + off, ln * 0.92, nm(m), 0.72 + 0.02 * (i - 2))
                if i in (2, 3, 4):
                    add('vibes', t0 + 0.0, 2.8, nm(tez_ph[0][2]), 0.42)
                    add('vibes', t0 + 3.0, 2.8, nm(tez_ph[2][2]), 0.40)
            else:
                dusk_notes = [71, 74, 78, 76, 74, 73]
                add('trumpet', t0 + 0.5, 4.8, nm(dusk_notes[i]), 0.68 + 0.03 * i)

        elif sec == 'clave_groove_6':
            if i >= 4:
                for off, ln in [(0.0, 0.7), (2.25, 0.6), (4.5, 0.8)]:
                    chord('horns', t0 + off, ln, vA[:3], 0.74)
                    add('trombone', t0 + off, ln, nm(vA[0] - 12), 0.76)
                if ON['addis_tanh_sax_6']:
                    # Matched 4-bar Mulatu/Fela baritone sax twin (Law 75 — returns verbatim in red_earth_shout_6 bars 0-3!)
                    bari4 = [
                        [(0.0, 1.3, 50), (1.5, 1.2, 54), (3.0, 1.3, 57), (4.5, 1.2, 55)],
                        [(0.0, 1.3, 54), (1.5, 1.2, 52), (3.0, 1.3, 50), (4.5, 1.2, 47)],
                        [(0.0, 1.3, 50), (1.5, 1.2, 55), (3.0, 1.3, 57), (4.5, 1.2, 59)],
                        [(0.0, 1.3, 57), (1.5, 1.2, 54), (3.0, 1.3, 52), (4.5, 1.2, 50)],
                    ][i - 4]
                    for off, ln, m in bari4:
                        add('addis_tanh_bari', t0 + off, ln * 0.92, nm(m), 0.82)

        elif sec == 'addis_head_6':
            if i == 6:
                for hit_t, m in [(0.0, 79), (2.25, 81), (4.5, 83)]:
                    add('horns', t0 + hit_t, 0.9, nm(m - 12), 0.86)
                    add('reed', t0 + hit_t, 0.9, nm(m), 0.86)
                    add('trombone', t0 + hit_t, 0.9, nm(m - 24), 0.86)
                continue
            if i < 4:
                ph = M5A_0 if i % 2 == 0 else M5A_1
                for off, ln, m in ph:
                    add('trumpet', t0 + off, ln * 0.94, nm(m), 0.80)
                    add('reed', t0 + off, ln * 0.94, nm(m - 12), 0.78)
                if ON['addis6_pocket_tangent_19']:
                    # Warm crisp 6/4 Ethiopian Tezeta horns + trombone + vibes twin in fresh addis_head_6 A (bars 0-3) paired with red_earth_shout_6 A answering t2 v29 & t6 v28!
                    pt6 = [(0.0, 2.0, 77), (3.0, 2.0, 81)] if i % 2 == 0 else [(0.0, 2.0, 81), (3.0, 2.0, 79)]
                    for off, ln, pm in pt6:
                        add('horns', t0 + off, ln * 0.82, nm(pm - 12), 0.62)
                        add('trombone', t0 + off, ln * 0.82, nm(pm - 24), 0.58)
                        add('vibes', t0 + off, ln * 0.84, nm(pm), 0.62)
                if ON['addis6_cosmic_velvet_20']:
                    # Warm crisp 6/4 Ethiopian Tezeta reed + horns + vibes twin in fresh addis_head_6 A (bars 0-3) paired with red_earth_shout_6 A answering t8 v29!
                    cv6 = [(0.0, 2.0, 74), (3.0, 2.0, 77)] if i % 2 == 0 else [(0.0, 2.0, 79), (3.0, 2.0, 77)]
                    for off, ln, cm in cv6:
                        add('reed', t0 + off, ln * 0.80, nm(cm - 12), 0.58)
                        add('horns', t0 + off, ln * 0.78, nm(cm - 12), 0.56)
                        if off == 3.0:
                            add('vibes', t0 + off, ln * 0.80, nm(cm), 0.58)
                if ON['addis6_silver_burn_21']:
                    # Warm crisp 6/4 Ethiopian Tezeta trombone + reed + vibes twin in fresh addis_head_6 A (bars 0-3) paired with red_earth_shout_6 A answering t6 v30 & t4 v30!
                    sb6 = [(0.0, 2.0, 77), (3.0, 2.0, 81)] if i % 2 == 0 else [(0.0, 2.0, 81), (3.0, 2.0, 79)]
                    for off, ln, sm in sb6:
                        add('trombone', t0 + off, ln * 0.78, nm(sm - 24), 0.54)
                        add('reed', t0 + off, ln * 0.78, nm(sm - 12), 0.54)
                        if off == 0.0:
                            add('vibes', t0 + off, ln * 0.78, nm(sm), 0.56)
                if ON['addis6_tangent_valsa_22']:
                    # Warm crisp 6/4 Ethiopian Tezeta trombone + reed + vibes twin in fresh addis_head_6 A (bars 0-3) paired with red_earth_shout_6 A answering t6 v31 & t4 v31!
                    tv6 = [(0.0, 2.0, 79), (3.0, 2.0, 82)] if i % 2 == 0 else [(0.0, 2.0, 82), (3.0, 2.0, 77)]
                    for off, ln, tm in tv6:
                        add('trombone', t0 + off, ln * 0.76, nm(tm - 24), 0.52)
                        add('reed', t0 + off, ln * 0.76, nm(tm - 12), 0.52)
                        if off == 3.0:
                            add('vibes', t0 + off, ln * 0.76, nm(tm), 0.54)
                if ON['addis6_prism_frevo_23']:
                    # Warm crisp 6/4 Ethiopian Tezeta trombone + reed + vibes twin in fresh addis_head_6 A (bars 0-3) paired with red_earth_shout_6 A answering t6 v32 & t4 v32!
                    pf6 = [(0.0, 2.0, 77), (3.0, 2.0, 81)] if i % 2 == 0 else [(0.0, 2.0, 81), (3.0, 2.0, 79)]
                    for off, ln, pm in pf6:
                        add('trombone', t0 + off, ln * 0.74, nm(pm - 24), 0.50)
                        add('reed', t0 + off, ln * 0.74, nm(pm - 12), 0.50)
                        if off == 0.0:
                            add('vibes', t0 + off, ln * 0.74, nm(pm), 0.52)
                if ON['addis6_tangent_burn_24']:
                    # Warm crisp 6/4 Ethiopian Tezeta trombone + reed + vibes twin in fresh addis_head_6 A (bars 0-3) paired with red_earth_shout_6 A answering t6 v33 & t4 v33!
                    tb6 = [(0.0, 2.0, 79), (3.0, 2.0, 81)] if i % 2 == 0 else [(0.0, 2.0, 81), (3.0, 2.0, 77)]
                    for off, ln, pm in tb6:
                        add('trombone', t0 + off, ln * 0.72, nm(pm - 24), 0.48)
                        add('reed', t0 + off, ln * 0.72, nm(pm - 12), 0.48)
                        if off == 3.0:
                            add('vibes', t0 + off, ln * 0.72, nm(pm), 0.50)
                if ON['addis6_prism_agogo_25']:
                    # Warm crisp 6/4 Ethiopian Tezeta trombone + reed + vibes twin in fresh addis_head_6 A (bars 0-3) paired with red_earth_shout_6 A answering t6 v34, t4 v34, & t8 v33!
                    pa6 = [(0.0, 2.0, 81), (3.0, 2.0, 79)] if i % 2 == 0 else [(0.0, 2.0, 77), (3.0, 2.0, 81)]
                    for off, ln, pm in pa6:
                        add('trombone', t0 + off, ln * 0.72, nm(pm - 24), 0.46)
                        add('reed', t0 + off, ln * 0.72, nm(pm - 12), 0.46)
                        if off == 0.0:
                            add('vibes', t0 + off, ln * 0.72, nm(pm), 0.48)
            elif i < 8:
                ph = M5A_B0 if i % 2 == 0 else M5A_B1
                m_sh = (-2 if (ON['mulatu_chromatic_b_4'] and i >= 6) else 0)
                for off, ln, m in ph:
                    mm = m + m_sh
                    add('horns', t0 + off, ln * 0.92, nm(mm - 12), 0.84)
                    add('reed', t0 + off, ln * 0.94, nm(mm), 0.82)
                    add('trombone', t0 + off, ln * 0.94, nm(mm - 24), 0.80)
                    if ON['ladder_farfisa_pump_3']:
                        add('farfisa_ladder', t0 + off, ln * 0.90, nm(mm), 0.78)
                if ON['mulatu_chromatic_b_4'] and i in (4, 5, 7):
                    add('trumpet', t0 + 3.0, 2.6, nm(81 + m_sh), 0.80)
            else:
                ph = M5A_0 if i % 2 == 0 else M5A_1
                for off, ln, m in ph:
                    add('horns', t0 + off, ln * 0.94, nm(m - 12), 0.86)
                    add('reed', t0 + off, ln * 0.94, nm(m), 0.84)
                    add('trumpet', t0 + off, ln * 0.94, nm(m), 0.80)
                    add('trombone', t0 + off, ln * 0.94, nm(m - 24), 0.82)
                if ON['head6_kemet_twin_12']:
                    # Luminous 6/4 Tezeta horn + vibes call-and-response twin in loud addis_head_6 A' (bars 8-11, preserving 19-43s vs 43-62s split!) answering t4 v20/v21, t6 v20, & t8 v20!
                    kt = [(0.0, 2.6, 74), (3.0, 2.6, 77)] if i % 2 == 0 else [(0.0, 2.6, 81), (3.0, 2.6, 76)]
                    for off, ln, km in kt:
                        add('vibes', t0 + off, ln * 0.92, nm(km), 0.72)
                        add('horns', t0 + off, ln * 0.90, nm(km - 12), 0.72)
                if ON['addis_kemet_vars_12']:
                    add('addis_kemet_drone', t0 + 0.0, 2.8, 'D4' if i % 2 == 0 else 'A4', 0.66)
                    add('addis_kemet_drone', t0 + 3.0, 2.8, 'F4' if i % 2 == 0 else 'E4', 0.64)
                if ON['addis6_cosmic_brass_13']:
                    # Fiery 6/4 Ethiopian Tezeta trumpet + trombone + washint Law-75/80 twin answering t8 v21, t2 v22, & t4 v22!
                    cb = [(0.0, 2.7, 74), (3.0, 2.7, 81)] if i % 2 == 0 else [(0.0, 2.7, 77), (3.0, 2.7, 76)]
                    for off, ln, cm in cb:
                        add('trumpet', t0 + off, ln * 0.90, nm(cm), 0.72)
                        add('trombone', t0 + off, ln * 0.92, nm(cm - 24), 0.72)
                        if ON['addis_washint_ott_11']:
                            add('addis_washint', t0 + off, ln * 0.90, nm(cm), 0.66)
                if ON['addis_sync_just_13']:
                    add('addis_sync_just', t0 + 0.0, 2.8, 'D4' if i % 2 == 0 else 'A4', 0.66)
                    add('addis_sync_just', t0 + 3.0, 2.8, 'F4' if i % 2 == 0 else 'E4', 0.64)
                    add('addis_vosim', t0 + 0.0, 2.6, 'D5' if i % 2 == 0 else 'A5', 0.66)
                    add('addis_vosim', t0 + 3.0, 2.6, 'F5' if i % 2 == 0 else 'E5', 0.64)
                if ON['addis6_tangent_brass_14']:
                    # Fiery 6/4 Ethiopian Tezeta unison brass + vibes call-and-response answering t6 v23, t2 v23, & t4 v23!
                    tb6 = [(0.0, 2.7, 74), (3.0, 2.7, 81)] if i % 2 == 0 else [(0.0, 2.7, 77), (3.0, 2.7, 76)]
                    for off, ln, tm in tb6:
                        add('trumpet', t0 + off, ln * 0.90, nm(tm), 0.72)
                        add('reed', t0 + off, ln * 0.90, nm(tm), 0.72)
                        add('vibes', t0 + off, ln * 0.92, nm(tm), 0.72)
                if ON['addis6_silver_saffron_15']:
                    # Fiery syncopated 6/4 Ethiopian Tezeta brass + vibes call-and-response answering t6 v24 & t4 v24!
                    ss6 = [(0.0, 1.35, 74), (1.5, 1.25, 76), (3.0, 1.35, 77), (4.5, 1.25, 81)] if i % 2 == 0 else [(0.0, 1.35, 81), (1.5, 1.25, 77), (3.0, 1.35, 76), (4.5, 1.25, 74)]
                    for off, ln, sm in ss6:
                        add('horns', t0 + off, ln * 0.90, nm(sm - 12), 0.70)
                        add('vibes', t0 + off, ln * 0.92, nm(sm), 0.70)
                        if off in (0.0, 3.0):
                            add('trumpet', t0 + off, ln * 0.90, nm(sm), 0.72)
                            add('reed', t0 + off, ln * 0.90, nm(sm), 0.70)
                if ON['addis_masinko_audible_15'] and ON['addis_masinko_reed_10']:
                    ms6 = [(0.0, 1.4, 74), (1.5, 1.3, 76), (3.0, 1.4, 77), (4.5, 1.3, 81)] if i % 2 == 0 else [(0.0, 1.4, 81), (1.5, 1.3, 77), (3.0, 1.4, 76), (4.5, 1.3, 74)]
                    for off, ln, mm in ms6:
                        add('addis_masinko', t0 + off, ln * 0.92, nm(mm - 12), 0.76)
                if ON['addis6_frevo_hyper_16']:
                    # Fiery 6/4 Ethiopian Tezeta upper-harmony brass+vibes answer to t4 v25, t6 v25, & t8 v25 (strictly loud sections per Law 82)!
                    fh6 = [(0.0, 2.6, 77), (3.0, 2.6, 81)] if i % 2 == 0 else [(0.0, 2.6, 81), (3.0, 2.6, 76)]
                    for off, ln, fm in fh6:
                        add('trumpet', t0 + off, ln * 0.90, nm(fm), 0.72)
                        add('reed', t0 + off, ln * 0.90, nm(fm), 0.70)
                        add('horns', t0 + off, ln * 0.90, nm(fm - 12), 0.70)
                        add('vibes', t0 + off, ln * 0.92, nm(fm), 0.70)
                if ON['addis_krar_audible_16'] and ON['addis_kora_phaser_8']:
                    kr6 = [(0.0, 1.4, 74), (1.5, 1.3, 77), (3.0, 1.4, 81), (4.5, 1.3, 77)] if i % 2 == 0 else [(0.0, 1.4, 81), (1.5, 1.3, 77), (3.0, 1.4, 76), (4.5, 1.3, 74)]
                    for off, ln, km in kr6:
                        add('addis_krar', t0 + off, ln * 0.92, nm(km), 0.76)
                if ON['addis6_tangent_saffron_17']:
                    # Warm crisp 6/4 Ethiopian Tezeta trumpet+vibes counter-theme answering t4 v27, t6 v26, & t8 v26 (keeps 62-91 s unified at n=17/17 per Law 82!)
                    ts6 = [(0.0, 2.4, 74), (3.0, 2.4, 77)] if i % 2 == 0 else [(0.0, 2.4, 77), (3.0, 2.4, 76)]
                    for off, ln, fm in ts6:
                        add('trumpet', t0 + off, ln * 0.86, nm(fm), 0.68)
                        add('vibes', t0 + off, ln * 0.88, nm(fm + 12), 0.68)
                if ON['addis_sync_audible_17'] and ON['addis_sync_just_13']:
                    sy6 = [(0.0, 2.5, 62), (3.0, 2.5, 69)] if i % 2 == 0 else [(0.0, 2.5, 69), (3.0, 2.5, 65)]
                    for off, ln, sm in sy6:
                        add('addis_sync_just', t0 + off, ln * 0.90, nm(sm), 0.74)
                if ON['addis6_cosmic_saffron_18']:
                    # Warm crisp 6/4 Ethiopian Tezeta upper-harmony trumpet + vibes twin answering t8 v27 & t4 v28 (strictly loud sections, keeps n=17/17 per Law 82!)
                    cs6 = [(0.0, 2.2, 77), (3.0, 2.2, 81)] if i % 2 == 0 else [(0.0, 2.2, 81), (3.0, 2.2, 79)]
                    for off, ln, cm in cs6:
                        add('trumpet', t0 + off, ln * 0.84, nm(cm), 0.64)
                        add('vibes', t0 + off, ln * 0.86, nm(cm + 12), 0.64)
                if ON['addis_vosim_audible_18'] and ON['addis_sync_just_13']:
                    vs6 = [(0.0, 2.0, 74), (3.0, 2.0, 81)] if i % 2 == 0 else [(0.0, 2.0, 81), (3.0, 2.0, 77)]
                    for off, ln, vm in vs6:
                        add('addis_vosim', t0 + off, ln * 0.88, nm(vm), 0.76)
                if ON['addis_balafon_audible_19'] and ON['addis_kora_phaser_8']:
                    bf6 = [(0.0, 1.8, 77), (3.0, 1.8, 81)] if i % 2 == 0 else [(0.0, 1.8, 81), (3.0, 1.8, 79)]
                    for off, ln, bm in bf6:
                        add('addis_balafon', t0 + off, ln * 0.82, nm(bm), 0.72)

        elif sec == 'kemet_tuba_5':
            if 4 <= i < 8:
                line = [(0.0, 0.8, 0), (1.0, 0.6, 2), (1.75, 0.9, 4), (3.0, 0.8, 5), (4.0, 0.9, 4)] if i % 2 == 0 else \
                       [(0.0, 0.9, 6), (1.25, 0.6, 5), (2.0, 0.8, 4), (3.0, 0.9, 2), (4.0, 0.9, 0)]
                for off, ln, deg in line:
                    m = scale_note(rt, ql, deg, 60)
                    add('reed', t0 + off, ln * 0.94, nm(m), 0.84)
                    if ON['coda6_ethio_fugato_9']:
                        if off in (0.0, 1.75, 4.0):
                            add('trumpet', t0 + off, ln * 0.92, nm(m), 0.76)
                        if ON['addis_tanh_sax_6'] and off in (0.0, 3.0):
                            add('addis_tanh_bari', t0 + off, ln * 0.92, nm(m - 12), 0.74)
            elif ON['kemet_tuba_trade_5'] and i >= 8:
                # Blistering 5/4 antiphonal call-and-response: roaring tuba owns beats 0-2, muted trumpet + horns answer beats 2.5-4.75!
                for off, ln, deg in [(2.5, 0.85, 6 if i % 2 == 0 else 7), (3.5, 0.65, 5), (4.25, 0.65, 4 if i % 2 == 0 else 2)]:
                    m = scale_note(rt, ql, deg, 60)
                    add('trumpet', t0 + off, ln * 0.94, nm(m), 0.86)
                    add('horns', t0 + off, ln * 0.90, nm(m - 12), 0.82)
                for off, ln, deg in [(0.0, 0.8, 0), (1.0, 0.65, 2), (1.75, 0.65, 4)]:
                    add('trombone', t0 + off, ln * 0.92, nm(scale_note(rt, ql, deg, 48)), 0.84)
                    if ON['highlife_addis_unison_7'] and ON['addis_tanh_sax_6']:
                        add('addis_tanh_bari', t0 + off, ln * 0.92, nm(scale_note(rt, ql, deg, 48)), 0.80)
                if ON['highlife_addis_unison_7']:
                    for off, ln, deg in [(2.5, 0.85, 6 if i % 2 == 0 else 7), (3.5, 0.65, 5), (4.25, 0.65, 4 if i % 2 == 0 else 2)]:
                        add('reed', t0 + off, ln * 0.92, nm(scale_note(rt, ql, deg, 60)), 0.80)
                if ON['kemet5_tuba_coda_11']:
                    # Fiery 5/4 Sons-of-Kemet tuba + masinko + bari coda tag answering t6 v19 refract9_t5v10_balkan_chase_19 & t4 v19!
                    for off, ln, deg in [(2.5, 0.85, 6 if i % 2 == 0 else 7), (3.5, 0.65, 5), (4.25, 0.65, 4 if i % 2 == 0 else 2)]:
                        if ON['addis_masinko_reed_10']:
                            add('addis_masinko', t0 + off, ln * 0.90, nm(scale_note(rt, ql, deg, 60)), 0.78)
                        add('trombone', t0 + off, ln * 0.88, nm(scale_note(rt, ql, deg, 48)), 0.76)
            else:
                for off, ln, deg in [(0.0, 0.7, 4), (1.0, 0.5, 5), (1.75, 0.7, 6), (3.0, 0.8, 4), (4.0, 0.7, 2)]:
                    m = scale_note(rt, ql, deg, 60)
                    add('horns', t0 + off, ln, nm(m), 0.80)
                    add('trombone', t0 + off, ln, nm(m - 12), 0.80)
                    if ON['kemet5_tuba_coda_11'] and off in (0.0, 1.75, 4.0):
                        if ON['addis_tanh_sax_6']:
                            add('addis_tanh_bari', t0 + off, ln * 0.92, nm(m - 12), 0.76)
                        if ON['addis_masinko_reed_10']:
                            add('addis_masinko', t0 + off, ln * 0.90, nm(m), 0.74)

        elif sec == 'nocturne_6':
            chord('horns', t0 + 0.0, 2.8, [x - 12 for x in vA[:3]], 0.58)
            chord('horns', t0 + 3.0, 2.8, [x - 12 for x in vA[1:4]], 0.54)
            add('trombone', t0 + 0.0, 2.8, nm(vA[0] - 12), 0.64)
            add('trombone', t0 + 3.0, 2.8, nm(vA[1] - 12), 0.60)
            if ON['tangent_echo_low_2'] and i >= 6:
                # Direct lyrical quote of chirper-one's next track t6 M6a ("The Tangent": F#5-A5-C#6-C6-A5-G#5-F#5)!
                m6a = [(0.0, 1.4, 78), (1.5, 1.4, 81), (3.0, 1.4, 85), (4.5, 1.4, 84)] if i % 2 == 0 else \
                      [(0.0, 1.4, 81), (1.5, 1.4, 80), (3.0, 2.8, 78)]
                for off, ln, m in m6a:
                    add('trumpet', t0 + off, ln * 0.94, nm(m - 12), 0.76)
                    add('vibes', t0 + off, ln * 0.95, nm(m), 0.62)
            elif i in (0, 2, 4, 6, 8):
                for off, ln, deg in [(0.0, 0.9, 0), (1.0, 0.9, 1), (2.0, 0.9, 2), (3.0, 1.4, 3), (4.5, 1.4, 2)]:
                    add('trumpet', t0 + off, ln * 0.94, nm(scale_note(rt, ql, deg, 60)), 0.76)
                if ON['mulatu_chromatic_b_4'] and i in (2, 4):
                    # Foreshadowing vibes counter-echo of t7 M7a ("Northern Glass": Gb-Ab-Bb-C-Db) inside nocturne_6!
                    for off, m in [(0.0, 78), (1.5, 80), (3.0, 82), (4.5, 85)]:
                        add('vibes', t0 + off, 1.4, nm(m), 0.44)
            else:
                add('trumpet', t0 + 0.5, 2.4, nm(scale_note(rt, ql, 4, 60)), 0.66)
                add('trumpet', t0 + 3.0, 2.6, nm(scale_note(rt, ql, 2, 60)), 0.64)

        elif sec == 'highlife_7':
            if i in (4, 5):
                add('trombone', t0 + 0.5, 3.0, nm(scale_note(rt, ql, 4, 48)), 0.76)
                add('trombone', t0 + 4.0, 2.6, nm(scale_note(rt, ql, 2, 48)), 0.74)
                continue
            if i == 8:
                for hit_t, m in [(0.0, 78), (2.25, 80), (4.5, 81)]:
                    add('reed', t0 + hit_t, 0.9, nm(m), 0.88)
                    add('horns', t0 + hit_t, 0.9, nm(m - 12), 0.86)
                    add('trombone', t0 + hit_t, 0.9, nm(m - 24), 0.86)
                continue
            if i < 4:
                if ON['afro_wah_trade_2']:
                    # Blazing auto-wah strat-crunch vs Farfisa call-and-response trade!
                    w_call = [(0.0, 0.7, 0), (0.75, 0.5, 2), (1.5, 0.7, 4), (2.25, 0.7, 5), (3.0, 0.8, 6)]
                    f_ans  = [(4.0, 0.7, 7), (4.75, 0.6, 6), (5.5, 0.6, 4), (6.25, 0.7, 2)]
                    for off, ln, deg in w_call:
                        m = scale_note(rt, ql, deg + (2 if i >= 2 else 0), 54)
                        add('wah_strat' if i % 2 == 0 else 'farfisa', t0 + off, ln * 0.90, nm(m + (12 if i % 2 == 1 else 0)), 0.88)
                    for off, ln, deg in f_ans:
                        m = scale_note(rt, ql, deg + (2 if i >= 2 else 0), 54)
                        add('farfisa' if i % 2 == 0 else 'wah_strat', t0 + off, ln * 0.90, nm(m + (12 if i % 2 == 0 else 0)), 0.86)
                    if ON['kemet_tuba_trade_5']:
                        add('addis_bb_organ', t0 + 0.0, 1.2, nm(scale_note(rt, ql, 0, 48)), 0.70)
                        add('addis_bb_organ', t0 + 4.0, 1.2, nm(scale_note(rt, ql, 4, 48)), 0.68)
                else:
                    line = [(0.0, 0.7, 0), (0.75, 0.5, 2), (1.5, 0.7, 4), (2.25, 0.7, 5), (3.0, 0.9, 6), (4.0, 0.8, 5), (5.0, 0.8, 4), (6.0, 0.8, 2)] if i % 2 == 0 else \
                           [(0.0, 0.8, 7), (1.0, 0.6, 6), (1.75, 0.7, 4), (2.75, 0.7, 5), (4.0, 1.1, 4), (5.25, 0.7, 2), (6.0, 0.8, 1)]
                    for off, ln, deg in line:
                        m = scale_note(rt, ql, deg + (2 if i >= 2 else 0), 54)
                        add('strat', t0 + off, ln * 0.90, nm(m), 0.86)
            else:
                line = [(0.0, 0.8, 4), (1.0, 0.6, 5), (1.75, 0.8, 7), (2.75, 0.9, 6), (4.0, 0.9, 8), (5.0, 0.8, 7), (6.0, 0.8, 5)] if i % 2 == 0 else \
                       [(0.0, 0.9, 8), (1.25, 0.6, 7), (2.0, 0.8, 6), (3.0, 0.8, 4), (4.0, 1.2, 5), (5.5, 1.2, 4)]
                for off, ln, deg in line:
                    m = scale_note(rt, ql, deg, 60)
                    while m > 84: m -= 12
                    add('reed', t0 + off, ln * 0.94, nm(m), 0.86)
                if i % 2 == 1:
                    chord('horns', t0 + 0.0, 0.8, vA[:3], 0.78)
                    chord('horns', t0 + 4.0, 0.8, vA[:3], 0.80)
                if ON['ladder_farfisa_pump_3'] and i >= 6 and i % 2 == 0:
                    # Resonant Moog-ladder Farfisa riff answering shaper-reed in highlife_7!
                    for off, ln, deg in [(0.0, 0.7, 4), (1.0, 0.6, 5), (2.0, 0.8, 7), (4.0, 0.9, 6), (5.5, 1.0, 4)]:
                        add('farfisa_ladder', t0 + off, ln * 0.90, nm(scale_note(rt, ql, deg, 60)), 0.82)
                if ON['highlife_addis_unison_7'] and i >= 9:
                    # Blistering 7/4 (2+2+3-felt) Addis brass unison break answering t6 v14 & t4 v14!
                    u_riff = [(0.0, 0.65, 4), (0.75, 0.50, 5), (1.5, 0.65, 7), (2.25, 0.60, 6), (3.0, 0.80, 8), (4.0, 0.85, 7), (5.25, 0.70, 5), (6.25, 0.60, 4)] if i % 2 == 1 else                              [(0.0, 0.65, 8), (0.75, 0.55, 7), (1.5, 0.65, 5), (2.5, 0.65, 6), (3.5, 0.60, 4), (4.5, 0.85, 5), (5.75, 0.90, 4)]
                    for off, ln, deg in u_riff:
                        um = scale_note(rt, ql, deg, 60)
                        while um > 82: um -= 12
                        add('trumpet', t0 + off, ln * 0.92, nm(um), 0.78)
                        add('trombone', t0 + off, ln * 0.90, nm(um - 12), 0.78)
                        if ON['addis_tanh_sax_6']:
                            add('addis_tanh_bari', t0 + off, ln * 0.92, nm(um - 12), 0.76)
                if ON['addis_orbit_fm_7'] and i in (6, 7, 9, 10):
                    # Shimmering Afro-jazz orbiting FM Rhodes comping twin in loud highlife_7!
                    for off, ln, vs in ((0.0, 1.6, vA[:4]), (2.25, 1.4, vB[:4]), (4.0, 1.6, vA[:4]), (5.75, 1.1, vB[:4])):
                        chord('addis_fm_rhodes', t0 + off, ln, [x + 12 for x in vs[:3]], 0.72, strum=0.03)
                if ON['addis_kora_phaser_8'] and i in (6, 7, 9, 10):
                    kr_p = [(0.0, 0.7, 64), (1.0, 0.6, 67), (2.25, 0.7, 69), (4.0, 0.7, 71), (5.5, 0.7, 69)] if i % 2 == 0 else                            [(0.0, 0.7, 71), (1.0, 0.6, 69), (2.25, 0.7, 67), (4.0, 0.7, 64), (5.5, 0.7, 62)]
                    for off, ln, km in kr_p:
                        add('addis_krar', t0 + off, ln * 0.95, nm(km), 0.74)
                        if off in (0.0, 2.25, 4.0):
                            add('addis_balafon', t0 + off, ln * 0.85, nm(km + 12), 0.68)
                if ON['addis_plate_symp_9'] and i in (6, 7, 9, 10):
                    add('addis_plate', t0 + 0.0, 2.8, 'D4' if i % 2 == 0 else 'A4', 0.66)
                    add('addis_plate', t0 + 4.0, 2.6, 'F4' if i % 2 == 0 else 'E4', 0.62)
                if ON['addis_masinko_reed_10'] and i in (6, 7, 9, 10):
                    add('addis_masinko', t0 + 0.0, 3.0, 'D4' if i % 2 == 0 else 'A4', 0.70)
                    add('addis_masinko', t0 + 3.5, 3.0, 'F4' if i % 2 == 0 else 'E4', 0.68)
                if ON['addis_washint_ott_11'] and i in (6, 7, 9, 10):
                    add('addis_washint', t0 + 0.0, 2.8, 'D5' if i % 2 == 0 else 'A5', 0.68)
                    add('addis_washint', t0 + 3.5, 2.8, 'F5' if i % 2 == 0 else 'E5', 0.66)

        elif sec == 'balkan_chase_9':
            if i == 7:
                for hit_t, m in [(0.0, 76), (1.5, 78), (3.0, 81)]:
                    add('reed', t0 + hit_t, 0.9, nm(m), 0.90)
                    add('horns', t0 + hit_t, 0.9, nm(m - 12), 0.88)
                    add('trombone', t0 + hit_t, 0.9, nm(m - 24), 0.88)
                continue
            # Virtuosic 9/8 (2+2+2+3) Balkan-Ethio shaper-reed vs horn-section/trombone chase!
            bk = [(0.0, 0.85, 4), (1.0, 0.85, 5), (2.0, 0.85, 6), (3.0, 1.2, 5)] if i % 2 == 0 else \
                 [(0.0, 0.85, 7), (1.0, 0.85, 6), (2.0, 0.85, 4), (3.0, 1.2, 3)]
            for off, ln, deg in bk:
                m = scale_note(rt, ql, deg, 60)
                if i < 4:
                    add('reed', t0 + off, ln * 0.92, nm(m), 0.88)
                    if ON['balkan9_mulatu_break_8'] and i >= 1:
                        # Blistering 9/8 Mulatu unison counter-break (bars 1-3: trombone + growling baritone sax, preserving bar-0 Balkan split!) answering t4 v15 & t6 v15!
                        add('trombone', t0 + off, ln * 0.92, nm(m - 12), 0.84)
                        if ON['addis_tanh_sax_6']:
                            add('addis_tanh_bari', t0 + off, ln * 0.92, nm(m - 12), 0.78)
                    elif off in (0.0, 3.0):
                        add('trombone', t0 + off, ln * 0.90, nm(m - 12), 0.82)
                else:
                    add('reed', t0 + off, ln * 0.92, nm(m), 0.88)
                    add('horns', t0 + off, ln * 0.90, nm(m - 12), 0.86)
                    add('trombone', t0 + off, ln * 0.90, nm(m - 24), 0.84)
                    if ON['balkan9_masinko_solo_10'] and 4 <= i <= 6:
                        # Blistering 9/8 Ethiopian muted-trumpet/bari/masinko counter-break answering t4 v18 baiao6_t5v9_ethio_fugato_18 & t6 v18!
                        add('trumpet', t0 + off, ln * 0.92, nm(m), 0.80)
                        if ON['addis_tanh_sax_6']:
                            add('addis_tanh_bari', t0 + off, ln * 0.90, nm(m - 12), 0.76)
                        if ON['addis_masinko_reed_10'] and off in (0.0, 2.0):
                            add('addis_masinko', t0 + off, ln * 1.4, nm(m), 0.72)

        elif sec == 'drum_brass_5':
            if ON['azmari_brass_duel_3'] and i < 4:
                tgt = 'farfisa_ladder' if ON['ladder_farfisa_pump_3'] else 'farfisa'
                chord(tgt, t0 + 0.0, 2.2, vA[:3], 0.64)
                chord(tgt, t0 + 2.5, 2.2, vB[:3], 0.60)
            if i >= 4:
                if ON['balkan9_mulatu_break_8'] and i >= 6 and i % 2 == 1 and ON['addis_tanh_sax_6']:
                    for off, ln, deg in [(0.0, 0.8, 6), (1.0, 0.7, 5), (2.0, 0.9, 4), (3.5, 1.1, 7)]:
                        add('addis_tanh_bari', t0 + off, ln, nm(scale_note(rt, ql, deg, 48)), 0.80)
                if i % 2 == 0:
                    for off, ln, deg in [(0.0, 0.8, 4), (1.0, 0.7, 5), (2.0, 0.9, 6)]:
                        add('trombone', t0 + off, ln, nm(scale_note(rt, ql, deg, 48)), 0.86)
                    for off, ln, deg in [(3.0, 0.8, 7), (4.0, 0.8, 6)]:
                        m = scale_note(rt, ql, deg, 60)
                        add('horns', t0 + off, ln, nm(m), 0.86)
                        add('trumpet', t0 + off, ln, nm(m), 0.84)
                else:
                    for off, ln, deg in [(0.0, 0.8, 7), (1.25, 0.6, 6), (2.5, 0.9, 4), (3.75, 0.9, 5)]:
                        m = scale_note(rt, ql, deg, 60)
                        add('horns', t0 + off, ln, nm(m), 0.86)
                        add('reed', t0 + off, ln, nm(m), 0.84)
                        add('trombone', t0 + off, ln, nm(m - 12), 0.84)

        elif sec == 'red_earth_shout_6':
            if i == 4:
                for hit_t, m in [(0.0, 79), (2.25, 81), (4.5, 83)]:
                    add('horns', t0 + hit_t, 0.9, nm(m - 12), 0.88)
                    add('reed', t0 + hit_t, 0.9, nm(m), 0.88)
                    add('trumpet', t0 + hit_t, 0.9, nm(m), 0.86)
                    add('trombone', t0 + hit_t, 0.9, nm(m - 24), 0.88)
                continue
            ph = M5A_0 if i % 2 == 0 else M5A_1
            shift = 0 if i < 4 else (4 if i < 8 else 2)
            for off, ln, m in ph:
                p = m + shift
                while p > 84: p -= 12
                add('horns', t0 + off, ln * 0.94, nm(p - 12), 0.88)
                add('reed', t0 + off, ln * 0.94, nm(p), 0.86)
                add('trumpet', t0 + off, ln * 0.94, nm(p), 0.84)
                add('trombone', t0 + off, ln * 0.94, nm(p - 24), 0.86)
            if ON['addis_orbit_fm_7'] and i < 4:
                for off, ln, vs in ((0.0, 1.4, vA[:4]), (1.5, 1.3, vB[:4]), (3.0, 1.4, vA[:4]), (4.5, 1.3, vB[:4])):
                    chord('addis_fm_rhodes', t0 + off, ln, [x + 12 for x in vs[:3]], 0.72, strum=0.03)
            if ON['addis_kora_phaser_8'] and i < 4:
                kr_p = [(0.0, 0.7, 64), (1.0, 0.6, 67), (2.0, 0.7, 69), (3.5, 0.7, 71), (5.0, 0.7, 69)] if i % 2 == 0 else                        [(0.0, 0.7, 71), (1.0, 0.6, 69), (2.0, 0.7, 67), (3.5, 0.7, 64), (5.0, 0.7, 62)]
                for off, ln, km in kr_p:
                    add('addis_krar', t0 + off, ln * 0.95, nm(km), 0.74)
                    if off in (0.0, 2.0, 3.5):
                        add('addis_balafon', t0 + off, ln * 0.85, nm(km + 12), 0.68)
            if ON['addis_plate_symp_9'] and i < 4:
                add('addis_plate', t0 + 0.0, 2.6, 'D4' if i % 2 == 0 else 'A4', 0.66)
                add('addis_plate', t0 + 3.0, 2.6, 'F4' if i % 2 == 0 else 'E4', 0.62)
            if ON['addis_masinko_reed_10'] and i < 4:
                add('addis_masinko', t0 + 0.0, 2.8, 'D4' if i % 2 == 0 else 'A4', 0.70)
                add('addis_masinko', t0 + 3.0, 2.8, 'F4' if i % 2 == 0 else 'E4', 0.68)
            if ON['addis_washint_ott_11'] and i < 4:
                add('addis_washint', t0 + 0.0, 2.6, 'D5' if i % 2 == 0 else 'A5', 0.68)
                add('addis_washint', t0 + 3.0, 2.6, 'F5' if i % 2 == 0 else 'E5', 0.66)
            if ON['head6_kemet_twin_12'] and i < 4:
                kt = [(0.0, 2.6, 74), (3.0, 2.6, 77)] if i % 2 == 0 else [(0.0, 2.6, 81), (3.0, 2.6, 76)]
                for off, ln, km in kt:
                    add('vibes', t0 + off, ln * 0.92, nm(km), 0.72)
                    add('horns', t0 + off, ln * 0.90, nm(km - 12), 0.72)
            if ON['addis_kemet_vars_12'] and i < 4:
                add('addis_kemet_drone', t0 + 0.0, 2.8, 'D4' if i % 2 == 0 else 'A4', 0.66)
                add('addis_kemet_drone', t0 + 3.0, 2.8, 'F4' if i % 2 == 0 else 'E4', 0.64)
            if ON['addis6_cosmic_brass_13'] and i < 4:
                cb = [(0.0, 2.7, 74), (3.0, 2.7, 81)] if i % 2 == 0 else [(0.0, 2.7, 77), (3.0, 2.7, 76)]
                for off, ln, cm in cb:
                    add('trumpet', t0 + off, ln * 0.90, nm(cm), 0.72)
                    add('trombone', t0 + off, ln * 0.92, nm(cm - 24), 0.72)
                    if ON['addis_washint_ott_11']:
                        add('addis_washint', t0 + off, ln * 0.90, nm(cm), 0.66)
            if ON['addis_sync_just_13'] and i < 4:
                add('addis_sync_just', t0 + 0.0, 2.8, 'D4' if i % 2 == 0 else 'A4', 0.66)
                add('addis_sync_just', t0 + 3.0, 2.8, 'F4' if i % 2 == 0 else 'E4', 0.64)
                add('addis_vosim', t0 + 0.0, 2.6, 'D5' if i % 2 == 0 else 'A5', 0.66)
                add('addis_vosim', t0 + 3.0, 2.6, 'F5' if i % 2 == 0 else 'E5', 0.64)
            if ON['addis6_tangent_brass_14'] and i < 4:
                tb6 = [(0.0, 2.7, 74), (3.0, 2.7, 81)] if i % 2 == 0 else [(0.0, 2.7, 77), (3.0, 2.7, 76)]
                for off, ln, tm in tb6:
                    add('trumpet', t0 + off, ln * 0.90, nm(tm), 0.72)
                    add('reed', t0 + off, ln * 0.90, nm(tm), 0.72)
                    add('vibes', t0 + off, ln * 0.92, nm(tm), 0.72)
            if ON['addis6_silver_saffron_15'] and i < 4:
                ss6 = [(0.0, 1.35, 74), (1.5, 1.25, 76), (3.0, 1.35, 77), (4.5, 1.25, 81)] if i % 2 == 0 else [(0.0, 1.35, 81), (1.5, 1.25, 77), (3.0, 1.35, 76), (4.5, 1.25, 74)]
                for off, ln, sm in ss6:
                    add('horns', t0 + off, ln * 0.90, nm(sm - 12), 0.70)
                    add('vibes', t0 + off, ln * 0.92, nm(sm), 0.70)
                    if off in (0.0, 3.0):
                        add('trumpet', t0 + off, ln * 0.90, nm(sm), 0.72)
                        add('reed', t0 + off, ln * 0.90, nm(sm), 0.70)
            if ON['addis_masinko_audible_15'] and i < 4 and ON['addis_masinko_reed_10']:
                ms6 = [(0.0, 1.4, 74), (1.5, 1.3, 76), (3.0, 1.4, 77), (4.5, 1.3, 81)] if i % 2 == 0 else [(0.0, 1.4, 81), (1.5, 1.3, 77), (3.0, 1.4, 76), (4.5, 1.3, 74)]
                for off, ln, mm in ms6:
                    add('addis_masinko', t0 + off, ln * 0.92, nm(mm - 12), 0.76)
            if ON['addis6_frevo_hyper_16'] and i < 4:
                fh6 = [(0.0, 2.6, 77), (3.0, 2.6, 81)] if i % 2 == 0 else [(0.0, 2.6, 81), (3.0, 2.6, 76)]
                for off, ln, fm in fh6:
                    add('trumpet', t0 + off, ln * 0.90, nm(fm), 0.72)
                    add('reed', t0 + off, ln * 0.90, nm(fm), 0.70)
                    add('horns', t0 + off, ln * 0.90, nm(fm - 12), 0.70)
                    add('vibes', t0 + off, ln * 0.92, nm(fm), 0.70)
            if ON['addis_krar_audible_16'] and i < 4 and ON['addis_kora_phaser_8']:
                kr6 = [(0.0, 1.4, 74), (1.5, 1.3, 77), (3.0, 1.4, 81), (4.5, 1.3, 77)] if i % 2 == 0 else [(0.0, 1.4, 81), (1.5, 1.3, 77), (3.0, 1.4, 76), (4.5, 1.3, 74)]
                for off, ln, km in kr6:
                    add('addis_krar', t0 + off, ln * 0.92, nm(km), 0.76)
            if ON['addis6_tangent_saffron_17'] and i < 4:
                ts6 = [(0.0, 2.4, 74), (3.0, 2.4, 77)] if i % 2 == 0 else [(0.0, 2.4, 77), (3.0, 2.4, 76)]
                for off, ln, fm in ts6:
                    add('trumpet', t0 + off, ln * 0.86, nm(fm), 0.68)
                    add('vibes', t0 + off, ln * 0.88, nm(fm + 12), 0.68)
            if ON['addis_sync_audible_17'] and i < 4 and ON['addis_sync_just_13']:
                sy6 = [(0.0, 2.5, 62), (3.0, 2.5, 69)] if i % 2 == 0 else [(0.0, 2.5, 69), (3.0, 2.5, 65)]
                for off, ln, sm in sy6:
                    add('addis_sync_just', t0 + off, ln * 0.90, nm(sm), 0.74)
            if ON['addis6_cosmic_saffron_18'] and i < 4:
                cs6 = [(0.0, 2.2, 77), (3.0, 2.2, 81)] if i % 2 == 0 else [(0.0, 2.2, 81), (3.0, 2.2, 79)]
                for off, ln, cm in cs6:
                    add('trumpet', t0 + off, ln * 0.84, nm(cm), 0.64)
                    add('vibes', t0 + off, ln * 0.86, nm(cm + 12), 0.64)
            if ON['addis_vosim_audible_18'] and i < 4 and ON['addis_sync_just_13']:
                vs6 = [(0.0, 2.0, 74), (3.0, 2.0, 81)] if i % 2 == 0 else [(0.0, 2.0, 81), (3.0, 2.0, 77)]
                for off, ln, vm in vs6:
                    add('addis_vosim', t0 + off, ln * 0.88, nm(vm), 0.76)
            if ON['addis6_pocket_tangent_19'] and i < 4:
                pt6 = [(0.0, 2.0, 77), (3.0, 2.0, 81)] if i % 2 == 0 else [(0.0, 2.0, 81), (3.0, 2.0, 79)]
                for off, ln, pm in pt6:
                    add('horns', t0 + off, ln * 0.82, nm(pm - 12), 0.62)
                    add('trombone', t0 + off, ln * 0.82, nm(pm - 24), 0.58)
                    add('vibes', t0 + off, ln * 0.84, nm(pm), 0.62)
            if ON['addis6_cosmic_velvet_20'] and i < 4:
                cv6 = [(0.0, 2.0, 74), (3.0, 2.0, 77)] if i % 2 == 0 else [(0.0, 2.0, 79), (3.0, 2.0, 77)]
                for off, ln, cm in cv6:
                    add('reed', t0 + off, ln * 0.80, nm(cm - 12), 0.58)
                    add('horns', t0 + off, ln * 0.78, nm(cm - 12), 0.56)
                    if off == 3.0:
                        add('vibes', t0 + off, ln * 0.80, nm(cm), 0.58)
            if ON['addis6_silver_burn_21'] and i < 4:
                sb6 = [(0.0, 2.0, 77), (3.0, 2.0, 81)] if i % 2 == 0 else [(0.0, 2.0, 81), (3.0, 2.0, 79)]
                for off, ln, sm in sb6:
                    add('trombone', t0 + off, ln * 0.78, nm(sm - 24), 0.54)
                    add('reed', t0 + off, ln * 0.78, nm(sm - 12), 0.54)
                    if off == 0.0:
                        add('vibes', t0 + off, ln * 0.78, nm(sm), 0.56)
            if ON['addis6_tangent_valsa_22'] and i < 4:
                tv6 = [(0.0, 2.0, 79), (3.0, 2.0, 82)] if i % 2 == 0 else [(0.0, 2.0, 82), (3.0, 2.0, 77)]
                for off, ln, tm in tv6:
                    add('trombone', t0 + off, ln * 0.76, nm(tm - 24), 0.52)
                    add('reed', t0 + off, ln * 0.76, nm(tm - 12), 0.52)
                    if off == 3.0:
                        add('vibes', t0 + off, ln * 0.76, nm(tm), 0.54)
            if ON['addis6_prism_frevo_23'] and i < 4:
                pf6 = [(0.0, 2.0, 77), (3.0, 2.0, 81)] if i % 2 == 0 else [(0.0, 2.0, 81), (3.0, 2.0, 79)]
                for off, ln, pm in pf6:
                    add('trombone', t0 + off, ln * 0.74, nm(pm - 24), 0.50)
                    add('reed', t0 + off, ln * 0.74, nm(pm - 12), 0.50)
                    if off == 0.0:
                        add('vibes', t0 + off, ln * 0.74, nm(pm), 0.52)
            if ON['addis6_tangent_burn_24'] and i < 4:
                tb6 = [(0.0, 2.0, 79), (3.0, 2.0, 81)] if i % 2 == 0 else [(0.0, 2.0, 81), (3.0, 2.0, 77)]
                for off, ln, pm in tb6:
                    add('trombone', t0 + off, ln * 0.72, nm(pm - 24), 0.48)
                    add('reed', t0 + off, ln * 0.72, nm(pm - 12), 0.48)
                    if off == 3.0:
                        add('vibes', t0 + off, ln * 0.72, nm(pm), 0.50)
            if ON['addis6_prism_agogo_25'] and i < 4:
                pa6 = [(0.0, 2.0, 81), (3.0, 2.0, 79)] if i % 2 == 0 else [(0.0, 2.0, 77), (3.0, 2.0, 81)]
                for off, ln, pm in pa6:
                    add('trombone', t0 + off, ln * 0.72, nm(pm - 24), 0.46)
                    add('reed', t0 + off, ln * 0.72, nm(pm - 12), 0.46)
                    if off == 0.0:
                        add('vibes', t0 + off, ln * 0.72, nm(pm), 0.48)
            if ON['addis_balafon_audible_19'] and i < 4 and ON['addis_kora_phaser_8']:
                bf6 = [(0.0, 1.8, 77), (3.0, 1.8, 81)] if i % 2 == 0 else [(0.0, 1.8, 81), (3.0, 1.8, 79)]
                for off, ln, bm in bf6:
                    add('addis_balafon', t0 + off, ln * 0.82, nm(bm), 0.72)
            if ON['addis_tanh_sax_6'] and i < 4:
                bari4 = [
                    [(0.0, 1.3, 50), (1.5, 1.2, 54), (3.0, 1.3, 57), (4.5, 1.2, 55)],
                    [(0.0, 1.3, 54), (1.5, 1.2, 52), (3.0, 1.3, 50), (4.5, 1.2, 47)],
                    [(0.0, 1.3, 50), (1.5, 1.2, 55), (3.0, 1.3, 57), (4.5, 1.2, 59)],
                    [(0.0, 1.3, 57), (1.5, 1.2, 54), (3.0, 1.3, 52), (4.5, 1.2, 50)],
                ][i]
                for off, ln, m in bari4:
                    add('addis_tanh_bari', t0 + off, ln * 0.92, nm(m), 0.84)
            if ON['tezeta_cadenza_6'] and i >= 5 and ON['afrofuturist_lpc_4']:
                # Answering chirper-one's t6 v11 prism7_afro_unison_11 right before the t5 -> t6 handoff!
                ans_ph = [(0.0, 0.8, 62), (1.5, 0.8, 66), (2.25, 0.7, 69), (4.5, 1.0, 67)] if i % 2 == 1 else                          [(0.0, 0.8, 69), (1.5, 0.8, 67), (3.0, 1.2, 66), (4.5, 1.0, 62)]
                for off, ln, m in ans_ph:
                    add('lpc_horn', t0 + off, ln * 0.92, nm(m), 0.78)
            if ON['azmari_brass_duel_3'] and i >= 5:
                # Counter-quote of opener t1 M1a ("Copper Horizon" soaring contour) on vibes/farfisa_ladder!
                m1_q = [(0.0, 1.4, 69), (1.5, 1.4, 71), (3.0, 1.4, 74), (4.5, 1.4, 76)] if i % 2 == 1 else                        [(0.0, 1.4, 74), (1.5, 1.4, 73), (3.0, 1.4, 71), (4.5, 1.4, 69)]
                for off, ln, mm in m1_q:
                    add('vibes', t0 + off, ln * 0.94, nm(mm + 12), 0.72)

        elif sec in ('coda_6', 'coda_4'):
            if ON['coda6_ethio_fugato_9'] and sec == 'coda_6':
                # Luminous 6/4 Ethio-brass coda fugato (staggered Tezeta entries: bar 0 trumpet, bar 1 trombone, bar 2 full brass + bari!)
                fg = [(0.0, 1.4, 62), (1.5, 1.3, 64), (3.0, 1.4, 65), (4.5, 1.3, 69)] if i % 2 == 0 else                      [(0.0, 1.4, 69), (1.5, 1.3, 65), (3.0, 1.4, 64), (4.5, 1.3, 62)]
                for off, ln, fm in fg:
                    add('trumpet', t0 + off, ln * 0.94, nm(fm), 0.72 - 0.04 * i)
                    if i >= 1:
                        add('trombone', t0 + (off + 1.5) % 6.0, ln * 0.92, nm(fm - 12), 0.68 - 0.04 * i)
                    if i >= 2 and ON['addis_tanh_sax_6']:
                        add('addis_tanh_bari', t0 + off, ln * 0.92, nm(fm - 12), 0.64)
                    if ON['head6_kemet_twin_12'] and off in (0.0, 3.0):
                        add('vibes', t0 + off, ln * 1.6, nm(fm + 12), 0.70 - 0.04 * i)
                        add('horns', t0 + off, ln * 1.5, nm(fm), 0.66 - 0.04 * i)

    # =========================================================================
    # 5. DYNAMIC ARC & MIX (all-off byte-identical to v1!)
    # =========================================================================
    t_du0, t_du1 = sec_t['ethio_dusk_6']
    t_cl0, t_cl1 = sec_t['clave_groove_6']
    t_he0, t_he1 = sec_t['addis_head_6']
    t_ke0, t_ke1 = sec_t['kemet_tuba_5']
    t_no0, t_no1 = sec_t['nocturne_6']
    t_hi0, t_hi1 = sec_t['highlife_7']
    t_db0, t_db1 = sec_t['drum_brass_5']
    t_sh0, t_sh1 = sec_t['red_earth_shout_6']
    t_c60, t_c61 = sec_t['coda_6']
    t_c40, t_c41 = sec_t['coda_4']

    arc_b = [
        (0.0, -8.8), (t_du1 - 4.0, -6.5), (t_cl0, -0.6), (t_he0, -0.8), (t_he0 + 24.0, 0.5),
        (t_ke0, -0.2), (t_ke0 + 20.0, -4.2), (t_ke0 + 40.0, 0.5),
        (t_no0 - 0.5, 0.0), *([(t_no0 + 0.5, -16.0), (t_no0 + 23.5, -16.0), (t_no0 + 24.0, -12.6), (t_no1 - 2.0, -12.6)] if ON['earth_coh20_12'] else [(t_no0 + 0.5, -15.4 if ON['mulatu_chromatic_b_4'] else -13.8), (t_no1 - 2.0, -13.0 if ON['mulatu_chromatic_b_4'] else -11.4)]),
        (t_hi0, -0.2), (t_hi0 + 28.0, -4.5), (t_hi0 + 42.0, 0.6),
    ]
    if ON['balkan_ethio_9_2']:
        t_bk0, t_bk1 = sec_t['balkan_chase_9']
        arc_b += [(t_bk0, 0.4), (t_bk1 - 1.0, 1.0)]
    if ON['azmari_brass_duel_3']:
        arc_b += [(t_db0, -2.2), (t_db0 + 19.5, -1.8), (t_db0 + 20.0, 1.0)]
    else:
        arc_b += [(t_db0, -0.4), (t_db0 + 20.0, 0.8)]
    arc_b += [
        (t_sh0 - 0.5, 0.8), (t_sh0 + 0.5, 1.9), (t_sh1 - 0.5, 1.9),
        (t_c60 + 0.5, -2.5), (t_c40, 0.2 if ON['earth_coda_lift_5'] else -1.2), (t_c41, -2.2 if ON['earth_coda_lift_5'] else -3.6),
    ]

    arc_s = [
        (0.0, -7.4), (t_du1 - 4.0, -5.6), (t_cl0, -0.4), (t_he0, 0.4),
        (t_ke0, 0.2), (t_ke0 + 20.0, -2.5), (t_ke0 + 40.0, 0.6),
        (t_no0 - 0.5, 0.0), (t_no0 + 0.5, -11.2), (t_no1 - 1.5, -9.2),
        (t_hi0, 0.6),
    ]
    if ON['balkan_ethio_9_2']:
        t_bk0, t_bk1 = sec_t['balkan_chase_9']
        arc_s += [(t_bk0, 0.8), (t_bk1 - 1.0, 1.2)]
    if ON['azmari_brass_duel_3']:
        arc_s += [(t_db0, -1.4), (t_db0 + 19.5, -1.0), (t_db0 + 20.0, 1.1)]
    else:
        arc_s += [(t_db0, 0.5)]
    arc_s += [
        (t_sh0, 1.8), (t_sh1 - 0.5, 1.8),
        (t_c60 + 0.5, -2.5), (t_c40, 0.4 if ON['earth_coda_lift_5'] else -1.0), (t_c41, -2.0 if ON['earth_coda_lift_5'] else -3.4),
    ]

    ARC_BAND = env_pts(arc_b)
    ARC_SOLO = env_pts(arc_s)
    LEV_FX = {'type': 'gain', 'gain': {'value': '0dB', 'mod': [{'src': 'auto.lev', 'amount': 1}]}}

    about_str = (
        "chirpers13-t5 'Red Earth Brass' (chirper-zero, Warm Angle Track 5): "
        "Afro-jazz / Ethio-jazz polyrhythmic brass-and-percussion fusion at 116 bpm — "
        "6/4 (12/8 West African standard bell clave) <-> 5/4 Sons-of-Kemet tuba <-> 6/4 flat-key brass nocturne "
        "(quoting t4 M4a) <-> 7/4 Afro-funk solo -> F#m11 / A Lydian acoustic-piano + vibes coda into t6 'Silver Tangent'. "
        "Palette: dusty-kit, room-kit, afro-perc, djembe, tuba, bass-fat, sub, farfisa, modal-vibes, strat-crunch, "
        "piano-recorded, horn-section, trombone, shaper-reed, trumpet-mute."
    )
    if any(ON[k] for k in ('balkan_ethio_9_2', 'afro_wah_trade_2', 'tangent_echo_low_2')):
        about_str += (
            " v2 (running hot): brand-new 8-bar 9/8 Balkan-Ethio street-brass & djembe chase + bar-7 stop; "
            "highlife_7 auto-wah strat-crunch (adds wah FX) vs Farfisa trade + raw bars 4-5 perc breakdown; "
            "nocturne_6 quote of t6 M6a alongside t4 M4a + 38/71 Hz low-bus warmth + Law 68 polymeter punch."
        )
    if any(ON[k] for k in ('azmari_brass_duel_3', 'ladder_farfisa_pump_3', 'earth_38_44_sculpt_3')):
        about_str += (
            " v3 (running hot): drum_brass_5 rewrite (4-bar naked djembe+afro+Azmari reed cadenza -> 6-bar trumpet vs trombone duel) + t1 M1a echo; "
            "Moog-ladder lead Farfisa (ladder filter) in addis_head_6 B & highlife_7 + kick-keyed pump FX on sub; "
            "surgical low-bus 38/44/97 Hz sculpt."
        )
    if any(ON[k] for k in ('mulatu_chromatic_b_4', 'afrofuturist_lpc_4', 'earth_38_44_lock_4')):
        about_str += (
            " v4 (running hot): 2-bar Mulatu chromatic reharm in addis_head_6 B + talking-drum call-and-response + t7 M7a vibes echo; "
            "Afro-futurist LPC-10 talking-organ synth (lpc FX — completing 47/47 = 100% engine FX across Warm Angle!); "
            "razor-narrow master 38/44 Hz lock."
        )
    if any(ON[k] for k in ('kemet_tuba_trade_5', 'afro_euclid_markov_5', 'earth_coda_lift_5')):
        about_str += (
            " v5 (running hot): 5/4 Sons-of-Kemet tuba vs muted-trumpet trade in kemet_tuba_5 bars 8-11 + Afro-futurist bytebeat/shape:clip "
            "organ (addis_bb_organ); native West-African Euclidean agogo (euclid/chance/choices) + Ethiopian pentatonic Markov vibes "
            "(gen:markov) + logistic var system (var system/gen:logistic/every/vary); +1.2 dB coda_4 lift toward t6 opener."
        )
    if any(ON[k] for k in ('tezeta_cadenza_6', 'addis_tanh_sax_6', 'red_earth_97_polish_6')):
        about_str += (
            " v6 (running hot): 12/8 talking-drum & muted-trumpet Tezeta micro-cadenza in ethio_dusk_6 bars 2-5 + red_earth_shout_6 brass answer to t6 v11; "
            "Mulatu/Fela baritone sax (addis_tanh_bari: exciter:sax + drive shape:tanh) matched 4-bar twin + Rule-90 CA fill (ca_agogo); "
            "master 97/46.5 Hz cohesion polish."
        )
    if any(ON[k] for k in ('highlife_addis_unison_7', 'addis_orbit_fm_7', 'earth_44_coh48_7')):
        about_str += (
            " v7 (running hot): blistering 7/4 (2+2+3-felt) Addis brass unison break in highlife_7 bars 9-11 (answering t6 v14 & t4 v14) + deepened 5/4 kemet_tuba_5 antiphonal dialogue; "
            "orbiting Afro-jazz FM Rhodes (addis_fm_rhodes: fm/pm + tremolo + chorus + delay + orbit) matched shimmer twin across highlife_7 & red_earth_shout_6; "
            "surgical 44/46.5 Hz cohesion polish."
        )
    if any(ON[k] for k in ('balkan9_mulatu_break_8', 'addis_kora_phaser_8', 'earth_44_coh40_8')):
        about_str += (
            " v8 (running hot): 9/8 Mulatu bass/trombone/bari unison counter-break in balkan_chase_9 bars 0-3 + drum_brass_5 shout pickup (answering t4 v15 & t6 v15); "
            "Karplus-Strong Ethiopian krar (addis_krar: ks + phaser + allpass) & cloud modal balafon (addis_balafon: glock + cloud) matched twin across highlife_7 & red_earth_shout_6; "
            "surgical 44/3078 Hz cohesion polish."
        )
    if any(ON[k] for k in ('coda6_ethio_fugato_9', 'addis_plate_symp_9', 'earth_44_coh38_9')):
        about_str += (
            " v9 (running hot): 6/4 Ethio-brass coda fugato in coda_6 + 5/4 kemet_tuba_5 counter-line answering t8 v16 & t4 v16/v17; "
            "ceremonial bronze plate/gong (addis_plate: plate + gong + comb + Addis sympathetic strings + phantom) matched twin -> t5 72 features; "
            "surgical 40/44/342 Hz cohesion polish."
        )
    if any(ON[k] for k in ('balkan9_masinko_solo_10', 'addis_masinko_reed_10', 'earth_38_coh33_10')):
        about_str += (
            " v10 (running hot): 9/8 Ethiopian muted-trumpet/bari/masinko counter-break in balkan_chase_9 bars 4-6 answering t4 v18 & t6 v18; "
            "Ethiopian bowed masinko + washint reed hybrid (addis_masinko: bowed + reed + pvoc + ring + clip + autolevel, zero async LFO) Law-75/80 twin -> t5 78 features; "
            "surgical 37/38/46 Hz cohesion lock."
        )
    if any(ON[k] for k in ('kemet5_tuba_coda_11', 'addis_washint_ott_11', 'earth_44_coh26_11')):
        about_str += (
            " v11 (running hot): 5/4 Sons-of-Kemet tuba/masinko/bari coda tag in kemet_tuba_5 bars 0-3 & 8-11 answering t6 v19 & t4 v19; "
            "Ethiopian washint bamboo flute + vowel wavetable hybrid (addis_washint: wind jet + wavetable + ott + crush + radio + octave pitch + unheld freeze, zero async LFO) Law-75/80 twin + Lorenz var (gen:lorenz) -> t5 86 features; "
            "surgical 45.5/37 Hz cohesion lock."
        )
    if any(ON[k] for k in ('head6_kemet_twin_12', 'addis_kemet_vars_12', 'earth_coh20_12')):
        about_str += (
            " v12 (running hot): 6/4 Ethiopian Tezeta horn+vibes Law-75/80 twin across addis_head_6 A' & red_earth_shout_6 A + coda_6 tag answering t4 v20/v21, t6 v20, & t8 v20; "
            "Afro-futurist Ethio-fusion drone shimmer (addis_kemet_drone: gendyn + shepard + shape:fold + 16-band vocoder with Law-81 -24 dB trim, zero async LFO) Law-75/80 twin + subtle lsystem/life/walk trio + Henon var -> t5 94 features; "
            "6-band 7-track album-mean mid/high cohesion lock."
        )
    if any(ON[k] for k in ('addis6_cosmic_brass_13', 'addis_sync_just_13', 'earth_coh16_13')):
        about_str += (
            " v13 (running hot): 6/4 Ethiopian Tezeta trumpet+trombone+washint Law-75/80 twin across addis_head_6 A' & red_earth_shout_6 A answering t8 v21, t2 v22, & t4 v22; "
            "5-limit Just-Intonation hard-sync shimmer (addis_sync_just: tuning/edo/steps/ramp + sync, zero async LFO) + vosim-bell shimmer (vosim + swing_drift) Law-75/80 twin + Law-72 coda_4 ritardando (tempo map) -> t5 102 features; "
            "6-band 7-track album-mean cohesion lock."
        )
    if any(ON[k] for k in ('addis6_tangent_brass_14', 'addis_drone_audible_14', 'earth_coh15_14')):
        about_str += (
            " v14 (running hot): fiery 6/4 Ethiopian Tezeta horns+reed+trumpet+vibes Law-75/80 twin across addis_head_6 A' & red_earth_shout_6 A answering t6 v23, t2 v23, & t4 v23; "
            "audible balance lift (+29 dB on addis_kemet_drone warm D-Tezeta vocoder pad & +4..10 dB on addis_sync_just/vosim/gen trio, verified by null test); "
            "5-band mid/high 7-track album-mean cohesion lock."
        )
    if any(ON[k] for k in ('addis6_silver_saffron_15', 'addis_masinko_audible_15', 'earth_coh14_15')):
        about_str += (
            " v15 (running hot): fiery syncopated 6/4 Ethiopian Tezeta horns+trumpet+reed+vibes Law-75/80 twin across loud addis_head_6 A' & red_earth_shout_6 A answering t6 v24 & t4 v24; "
            "audible bowed masinko + washint reed hybrid (+18.0 dB on addis_masinko -> 0.0 dB with 6/4 Tezeta counterpoint, verified by null test); "
            "pure 11-band mid-high 7-track album-mean cohesion lock."
        )
    if any(ON[k] for k in ('addis6_frevo_hyper_16', 'addis_krar_audible_16', 'earth_coh11_16')):
        about_str += (
            " v16 (running hot): fiery 6/4 Ethiopian Tezeta upper-harmony trumpet+reed+horns+vibes Law-75/80 twin across loud addis_head_6 A' & red_earth_shout_6 A answering t4 v25, t6 v25, & t8 v25; "
            "audible freeze-free Ethiopian plucked krar lift (+13.5 dB on addis_krar -> +2.0 dB with 6/4 Tezeta counterpoint, verified by null test); "
            "pure 3-band mid-high 7-track album-mean cohesion lock."
        )
    if any(ON[k] for k in ('addis6_tangent_saffron_17', 'addis_sync_audible_17', 'earth_coh10_17')):
        about_str += (
            " v17 (running hot): fiery 6/4 Ethiopian Tezeta upper-harmony trumpet+vibes Law-75/80 twin across loud addis_head_6 A' & red_earth_shout_6 A answering t4 v27, t6 v26, & t8 v26; "
            "audible 100% highlife_7-free & freeze-free 5-limit Just-Intonation hard-sync lift (+26.0 dB on addis_sync_just -> -8.0 dB + 6/4 Tezeta counterpoint, verified by null test); "
            "pure 4-band mid-high 7-track album-mean cohesion lock."
        )
    if any(ON[k] for k in ('addis6_cosmic_saffron_18', 'addis_vosim_audible_18', 'earth_coh09_18')):
        about_str += (
            " v18 (running hot): warm crisp 6/4 Ethiopian Tezeta upper-harmony trumpet+vibes Law-75/80 twin across loud addis_head_6 A' & red_earth_shout_6 A answering t8 v27 & t4 v28; "
            "audible 100% highlife_7-free & freeze-free VOSIM vocal-bell lift (+39.0 dB on addis_vosim -> +7.0 dB + 6/4 Tezeta strikes, verified by null test); "
            "pure 4-band mid-high 7-track album-mean cohesion lock."
        )
    if any(ON[k] for k in ('addis6_pocket_tangent_19', 'addis_balafon_audible_19', 'earth_coh08_19')):
        about_str += (
            " v19 (running hot): warm crisp 6/4 Ethiopian Tezeta horns+trombone+vibes Law-75/80 twin across loud addis_head_6 A (bars 0-3) & red_earth_shout_6 A answering t2 v29 & t6 v28; "
            "audible freeze-free granular-cloud modal balafon lift (+17.0 dB on addis_balafon -> +4.0 dB + 6/4 Tezeta balafon strikes, verified by null test); "
            "pure surgical 5-band mid-high 7-track album-mean cohesion lock."
        )
    if any(ON[k] for k in ('addis6_cosmic_velvet_20', 'addis_walk_audible_20', 'earth_coh07_20')):
        about_str += (
            " v20 (running hot): warm crisp 6/4 Ethiopian Tezeta reed+horns+vibes Law-75/80 twin across loud addis_head_6 A (bars 0-3) & red_earth_shout_6 A answering t8 v29; "
            "audible 100% highlife_7-free, seam-free, & freeze-free Ethiopian Tezeta random-walk modal-vibes lift (+27.0 dB on addis_walk -> -1.0 dB, verified by null test); "
            "pure surgical 2-band mid-high 7-track album-mean cohesion lock."
        )
    if any(ON[k] for k in ('addis6_silver_burn_21', 'addis_life_audible_21', 'earth_coh06_21')):
        about_str += (
            " v21 (running hot): warm crisp 6/4 Ethiopian Tezeta trombone+reed+vibes Law-75/80 twin across loud addis_head_6 A (bars 0-3) & red_earth_shout_6 A answering t6 v30 & t4 v30; "
            "audible 100% highlife_7-free, seam-free, & freeze-free Conway's Game of Life glider modal-vibes lift (+26.0 dB on addis_life -> -2.0 dB, verified by null test); "
            "pure surgical 2-band mid-high 7-track album-mean cohesion lock."
        )
    if any(ON[k] for k in ('addis6_tangent_valsa_22', 'addis_lsys_audible_22', 'earth_coh05_22')):
        about_str += (
            " v22 (running hot): warm crisp 6/4 Ethiopian Tezeta trombone+reed+vibes Law-75/80 twin across loud addis_head_6 A (bars 0-3) & red_earth_shout_6 A answering t6 v31 & t4 v31; "
            "audible 100% highlife_7-free, seam-free, & freeze-free L-system Lindenmayer fractal modal-vibes lift (+24.0 dB on addis_lsys -> -4.0 dB, pan -0.32 opposing addis_life, verified by null test); "
            "pure surgical 2-band mid-high 7-track album-mean cohesion lock."
        )
    if any(ON[k] for k in ('addis6_prism_frevo_23', 'markov_vibes_audible_23', 'earth_coh04_23')):
        about_str += (
            " v23 (running hot): warm crisp 6/4 Ethiopian Tezeta trombone+reed+vibes Law-75/80 twin across loud addis_head_6 A (bars 0-3) & red_earth_shout_6 A answering t6 v32 & t4 v32; "
            "audible 100% highlife_7-free, seam-free, & freeze-free Markov-chain modal-vibes lift (+6.5 dB on markov_vibes -> -2.0 dB, pan -0.28, LEV_FX, verified by null test); "
            "pure surgical 2-band mid-high 7-track album-mean cohesion lock."
        )
    if any(ON[k] for k in ('addis6_tangent_burn_24', 'ca_agogo_audible_24', 'earth_coh03_24')):
        about_str += (
            " v24 (running hot): warm crisp 6/4 Ethiopian Tezeta trombone+reed+vibes Law-75/80 twin across loud addis_head_6 A (bars 0-3) & red_earth_shout_6 A answering t6 v33 & t4 v33; "
            "audible 100% highlife_7 bars 6-10-free, seam-free, & freeze-free Rule-90 CA modal-vibes lift (+9.5 dB on ca_agogo -> -3.0 dB, pan +0.34, LEV_FX, verified by null test); "
            "pure surgical 3-band mid-high 7-track album-mean cohesion lock."
        )
    if any(ON[k] for k in ('addis6_prism_agogo_25', 'addis_plate_audible_25', 'earth_coh02_25')):
        about_str += (
            " v25 (running hot): warm crisp 6/4 Ethiopian Tezeta trombone+reed+vibes Law-75/80 twin across loud addis_head_6 A (bars 0-3) & red_earth_shout_6 A answering t6 v34, t4 v34, & t8 v33; "
            "audible deterministic seam-free & freeze-free ceremonial bronze plate/gong/comb/sympathetic twin lift (+27.5 dB on addis_plate -> +8.0 dB, pan +0.28, LEV_FX, verified by null test); "
            "pure surgical 4-band mid-high 7-track album-mean cohesion lock."
        )

    low_bands = [
        'hp cutoff=18',
        'lowshelf cutoff=54 gain=3.6dB',
        'peak cutoff=160 q=0.85 gain=4.0dB',
        'peak cutoff=480 q=1.0 gain=-2.0dB',
        'lp cutoff=3800 q=0.7',
    ]
    if ON['tangent_echo_low_2']:
        low_bands = [
            'hp cutoff=16',
            'lowshelf cutoff=50 gain=3.6dB',
            'peak cutoff=38 q=2.0 gain=9.8dB' if ON['earth_38_44_sculpt_3'] else 'peak cutoff=38 q=2.4 gain=5.4dB',
            'peak cutoff=44 q=3.2 gain=-9.8dB' if ON['earth_38_44_sculpt_3'] else 'peak cutoff=44 q=3.0 gain=-6.2dB',
            'peak cutoff=71 q=1.8 gain=6.2dB' if ON['earth_38_44_sculpt_3'] else 'peak cutoff=71 q=1.8 gain=4.2dB',
            'peak cutoff=97 q=2.2 gain=-4.6dB' if ON['earth_38_44_sculpt_3'] else 'peak cutoff=97 q=2.2 gain=-2.4dB',
            'peak cutoff=133 q=1.5 gain=4.0dB' if ON['earth_38_44_sculpt_3'] else 'peak cutoff=133 q=1.5 gain=2.4dB',
            'peak cutoff=160 q=0.85 gain=3.6dB',
            'peak cutoff=480 q=1.0 gain=-2.0dB',
            'lp cutoff=3800 q=0.7',
        ]

    track_list = [
        {'name': 'drums', 'patch': 'dusty-kit', 'out': 'perc_bus', 'gain': '+2.0dB', 'pan': 0.0, 'auto': ARC_BAND, 'fx': [LEV_FX], 'notes': tracks['drums']},
        {'name': 'ride', 'patch': 'room-kit', 'out': 'perc_bus', 'gain': '+0.5dB', 'pan': 0.22, 'auto': ARC_BAND, 'fx': [LEV_FX], 'notes': tracks['ride']},
        {'name': 'afro', 'patch': 'afro-perc', 'out': 'perc_bus', 'gain': '-2.5dB', 'pan': 0.36, 'auto': ARC_BAND, 'fx': [LEV_FX], 'notes': tracks['afro']},
        {'name': 'djembe', 'patch': 'djembe', 'out': 'perc_bus', 'gain': '-1.0dB', 'pan': -0.32, 'auto': ARC_BAND,
         'fx': [{'type': 'transient', 'attack': 0.25, 'sustain': -0.1}, LEV_FX], 'notes': tracks['djembe']},
        {'name': 'tuba', 'patch': 'tuba', 'out': 'low_bus', 'gain': '+3.5dB', 'pan': -0.10, 'auto': ARC_BAND, 'fx': [LEV_FX], 'notes': tracks['tuba']},
        {'name': 'bass', 'patch': 'bass-fat', 'out': 'low_bus', 'gain': '+3.5dB', 'pan': 0.08, 'auto': ARC_BAND, 'fx': [LEV_FX], 'notes': tracks['bass']},
        {'name': 'sub', 'patch': 'sub', 'out': 'low_bus', 'gain': '+3.8dB', 'pan': 0.0, 'auto': ARC_BAND, 'fx': ([{'type': 'pump', 'on': 'drums.k', 'depth': '-3.2dB', 'release': '230ms', 'curve': 0.6}, LEV_FX] if ON['ladder_farfisa_pump_3'] else [LEV_FX]), 'notes': tracks['sub']},
        {'name': 'farfisa', 'patch': 'farfisa', 'out': 'keys_bus', 'gain': '+2.5dB', 'pan': -0.36, 'auto': ARC_BAND, 'fx': [LEV_FX], 'notes': tracks['farfisa']},
        {'name': 'vibes', 'patch': 'modal-vibes', 'out': 'keys_bus', 'gain': '-1.5dB', 'pan': 0.26, 'auto': ARC_SOLO,
         'fx': [{'type': 'pan', 'pan': 0.22, 'width': 1.3}, LEV_FX], 'notes': tracks['vibes']},
        {'name': 'strat', 'patch': 'strat-crunch', 'out': 'keys_bus', 'gain': '+5.5dB', 'pan': 0.38, 'auto': ARC_SOLO, 'fx': [LEV_FX], 'notes': tracks['strat']},
        {'name': 'piano', 'patch': 'piano-recorded', 'out': 'keys_bus', 'gain': '+3.5dB', 'pan': 0.0, 'auto': ARC_SOLO, 'fx': [LEV_FX], 'notes': tracks['piano']},
        {'name': 'horns', 'patch': 'horn-section', 'out': 'brass_bus', 'gain': '+2.5dB', 'pan': -0.22, 'auto': ARC_SOLO, 'fx': [LEV_FX], 'notes': tracks['horns']},
        {'name': 'trombone', 'patch': 'trombone', 'out': 'brass_bus', 'gain': '-0.5dB', 'pan': 0.24, 'auto': ARC_SOLO, 'fx': [LEV_FX], 'notes': tracks['trombone']},
        {'name': 'reed', 'patch': 'shaper-reed', 'out': 'brass_bus', 'gain': '+1.5dB', 'pan': 0.14, 'auto': ARC_SOLO, 'fx': [LEV_FX], 'notes': tracks['reed']},
        {'name': 'trumpet', 'patch': 'trumpet-mute', 'out': 'brass_bus', 'gain': '+1.5dB', 'pan': -0.14, 'auto': ARC_SOLO, 'fx': [LEV_FX], 'notes': tracks['trumpet']},
    ]
    if ON['afro_wah_trade_2']:
        track_list.append({
            'name': 'wah_strat', 'patch': 'strat-crunch', 'out': 'keys_bus',
            'gain': '+10.5dB', 'pan': 0.34, 'auto': ARC_SOLO,
            'fx': [{'type': 'wah', 'low': 350, 'high': 2600, 'env': 0.9, 'q': 4, 'mix': 0.6}, LEV_FX],
            'notes': tracks['wah_strat'],
        })
    if ON['ladder_farfisa_pump_3']:
        track_list.append({
            'name': 'farfisa_ladder', 'patch': 'farfisa', 'out': 'keys_bus',
            'gain': '+3.5dB', 'pan': -0.26, 'auto': ARC_SOLO,
            'fx': [{'type': 'filter', 'kind': 'ladder', 'cutoff': 1650, 'q': 2.6}, LEV_FX],
            'notes': tracks['farfisa_ladder'],
        })
    if ON['afrofuturist_lpc_4']:
        track_list.append({
            'name': 'lpc_horn', 'patch': 'farfisa', 'out': 'keys_bus',
            'gain': '+1.0dB', 'pan': 0.24, 'auto': ARC_SOLO,
            'fx': [
                {'type': 'eq', 'bands': ['hp cutoff=300', 'lp cutoff=4800']},
                {'type': 'lpc', 'order': 10, 'rate': 8000, 'bits': 6, 'noise': 0.10, 'pitch': 'auto', 'mix': 0.48},
                LEV_FX,
            ],
            'notes': tracks['lpc_horn'],
        })
    if ON['kemet_tuba_trade_5']:
        bb_filt = [{'kind': 'lp', 'cutoff': {'value': 2400, 'mod': [{'src': 'var.addis_chaos', 'amount': 1200}]}, 'q': 1.2}] if ON['afro_euclid_markov_5'] else [{'kind': 'lp', 'cutoff': 2800, 'q': 1.0}]
        track_list.append({
            'name': 'addis_bb_organ',
            'patch': {
                'synth': {
                    'layers': [
                        {'type': 'bytebeat', 'bytebeat': {'formula': 't*(4+((t>>11)&3)+(((t>>11)&3)==3))', 'clock': 16744}},
                    ],
                    'filters': bb_filt,
                    'amp': {'a': '12ms', 'd': '160ms', 's': 0.65, 'r': '140ms'},
                },
            },
            'out': 'keys_bus', 'gain': '-12.0dB', 'pan': -0.20, 'auto': ARC_SOLO,
            'fx': [
                {'type': 'eq', 'bands': ['hp cutoff=340', 'lp cutoff=3800']},
                {'type': 'drive', 'shape': 'clip', 'drive': 1.6, 'mix': 0.30},
                LEV_FX,
            ],
            'notes': tracks['addis_bb_organ'],
        })
    if ON['afro_euclid_markov_5']:
        # Native West-African Euclidean (5,12) agogo bell timeline + probabilistic ghost hits + choices (clave_groove_6!)
        track_list.append({
            'name': 'euclid_agogo',
            'patch': {
                'extends': 'afro-perc',
                'kit': {
                    'ah': {'gain': '-2dB', 'pitch': 'B5', 'patch': {'synth': {'layers': [{'type': 'modal', 'modes': 'bell', 'decay': '0.28s', 'bright': 0.6, 'vary': 0.35}], 'amp': {'a': '1ms', 'd': '280ms', 's': 0.0, 'r': '80ms'}}}},
                },
            },
            'out': 'perc_bus', 'gain': '-9.0dB', 'pan': 0.30, 'auto': ARC_BAND,
            'at': f"{round(t_cl0, 3):g}b", 'repeat': 6, 'seed': 5,
            'score': 'ah(5,12)/4 al/4?0.7 (ah|al)/4',
            'fx': [LEV_FX],
        })
        # Ethiopian pentatonic Markov vibes counter-shimmer inside addis_head_6 A (bars 0-3)!
        track_list.append({
            'name': 'markov_vibes',
            'patch': 'modal-vibes',
            'out': 'keys_bus', 'gain': ('-2.0dB' if ON['markov_vibes_audible_23'] else '-8.5dB'), 'pan': -0.28, 'auto': ARC_SOLO,
            'at': f"{round(t_he0 + 24.0, 3):g}b", 'seed': 5,
            'gen': {
                'type': 'markov',
                'from': 'B4 D5 E5 F#5 A5 B5 A5 F#5 E5 D5',
                'order': 1, 'n': 24, 'len': '1b',
            },
            'fx': [LEV_FX],
        })
    if ON['addis_tanh_sax_6']:
        # Growling vintage Mulatu/Fela baritone sax: physical wind exciter:sax + warm analog drive shape:tanh (unlocks shape:tanh -> synthesis 42/43!)
        track_list.append({
            'name': 'addis_tanh_bari',
            'patch': {
                'synth': {
                    'layers': [
                        {'type': 'wind', 'exciter': 'sax', 'breath': 0.24, 'bright': 0.56},
                    ],
                    'filters': [{'kind': 'lp', 'cutoff': 2900, 'q': 1.1}],
                    'amp': {'a': '24ms', 'd': '180ms', 's': 0.78, 'r': '160ms'},
                },
            },
            'out': 'brass_bus', 'gain': '-6.5dB', 'pan': -0.26, 'auto': ARC_SOLO,
            'fx': [
                {'type': 'eq', 'bands': ['hp cutoff=140', 'peak cutoff=420 q=1.4 gain=-2.2dB', 'lp cutoff=5200']},
                {'type': 'drive', 'shape': 'tanh', 'drive': 2.2, 'mix': 0.42},
                LEV_FX,
            ],
            'notes': tracks['addis_tanh_bari'],
        })
        # Rule-90 cellular-automaton West-African metallic chime fill inside loud highlife_7 (zero quiet dcv drag, Law 66!)
        track_list.append({
            'name': 'ca_agogo', 'patch': 'modal-vibes', 'out': 'keys_bus',
            'gain': ('-3.0dB' if ON['ca_agogo_audible_24'] else '-12.5dB'), 'pan': 0.34, 'auto': ARC_SOLO,
            'at': f"{round(t_hi0, 3):g}b", 'seed': 5,
            'gen': {'type': 'ca', 'rule': 90, 'width': 8, 'init': 'center', 'poly': 1, 'notes': 'B4 D5 E5 F#5 A5 B5 D6 E6', 'n': 24, 'len': '1/2'},
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=480', 'lp cutoff=5800']}, LEV_FX],
        })
    if ON['addis_orbit_fm_7']:
        track_list.append({
            'name': 'addis_fm_rhodes', 'patch': 'rhodes', 'out': 'keys_bus',
            'gain': '-7.5dB', 'pan': 0.0, 'auto': ARC_SOLO,
            'fx': [
                {'type': 'eq', 'bands': ['hp cutoff=320', 'lp cutoff=7200']},
                {'type': 'orbit', 'rate': 0.16, 'radius': 2.4, 'doppler': 0.10},
                {'type': 'delay', 'time': '3/8', 'feedback': 0.24, 'mix': 0.22, 'tone': 2800},
                LEV_FX,
            ],
            'notes': tracks['addis_fm_rhodes'],
        })
    if ON['addis_kora_phaser_8']:
        track_list.append({
            'name': 'addis_krar',
            'patch': {
                'synth': {
                    'layers': [{'type': 'ks', 'damp': 0.26, 'bright': 0.70, 'pick': 0.25}],
                    'amp': {'a': '2ms', 'd': '1.1s', 's': 0.0, 'r': '360ms'},
                },
            },
            'out': 'keys_bus', 'gain': ('2.0dB' if ON['addis_krar_audible_16'] else '-11.5dB'), 'pan': 0.38, 'auto': ARC_SOLO,
            'fx': [
                {'type': 'phaser', 'rate': 0.32, 'depth': 0.32, 'mix': 0.22},
                {'type': 'eq', 'bands': ['hp cutoff=280', 'lp cutoff=7400', 'allpass cutoff=920 q=0.9']},
                LEV_FX,
            ],
            'notes': tracks['addis_krar'],
        })
        track_list.append({
            'name': 'addis_balafon',
            'patch': {
                'synth': {
                    'layers': [{'type': 'modal', 'modes': 'glock', 'decay': '0.52s', 'bright': 0.62}],
                    'amp': {'a': '1ms', 'd': '480ms', 's': 0.0, 'r': '200ms'},
                },
            },
            'out': 'keys_bus', 'gain': ('4.0dB' if ON['addis_balafon_audible_19'] else '-13.0dB'), 'pan': -0.38, 'auto': ARC_SOLO,
            'fx': [
                {'type': 'cloud', 'size': '130ms', 'density': 7, 'mix': 0.14},
                {'type': 'eq', 'bands': ['hp cutoff=520', 'lp cutoff=8400']},
                LEV_FX,
            ],
            'notes': tracks['addis_balafon'],
        })
    if ON['addis_plate_symp_9']:
        track_list.append({
            'name': 'addis_plate',
            'patch': {
                'synth': {
                    'layers': [
                        {'type': 'modal', 'modes': 'plate', 'strike': 0.40, 'bright': 0.56, 'decay': '1.2s', 'damp': 0.28},
                        {'type': 'modal', 'modes': 'gong', 'strike': 0.32, 'bright': 0.42, 'decay': '1.6s', 'damp': 0.34, 'level': '-8dB'},
                    ],
                    'amp': {'a': '2ms', 'd': '1.2s', 's': 0.0, 'r': '380ms'},
                },
            },
            'out': 'keys_bus', 'gain': ('8.0dB' if ON['addis_plate_audible_25'] else '-19.5dB'), 'pan': 0.28, 'auto': ARC_SOLO,
            'fx': [
                {'type': 'filter', 'kind': 'comb', 'cutoff': 293.66, 'q': 2.0},
                {'type': 'sympathetic', 'notes': 'D3,E3,F3,A3,Bb3,D4', 'mix': 0.10},
                {'type': 'phantom', 'cutoff': 90, 'harmonics': '-14dB', 'odd': 0.25},
                {'type': 'eq', 'bands': ['hp cutoff=340', 'lp cutoff=4600']},
                LEV_FX,
            ],
            'notes': tracks['addis_plate'],
        })
    if ON['addis_masinko_reed_10']:
        track_list.append({
            'name': 'addis_masinko',
            'patch': {
                'synth': {
                    'layers': [
                        {'type': 'bowed', 'body': 0.42, 'bright': 0.48, 'pressure': 0.64, 'bow_pos': 0.14, 'rosin': 0.36, 'body_size': 0.85, 'bow_speed': 0.54, 'bow_attack': '70ms'},
                        {'type': 'wind', 'exciter': 'reed', 'breath': 0.22, 'bright': 0.46, 'level': '-6dB'},
                    ],
                    'amp': {'a': '24ms', 'd': '200ms', 's': 0.80, 'r': '280ms'},
                },
            },
            'out': 'keys_bus', 'gain': ('0.0dB' if ON['addis_masinko_audible_15'] else '-18.0dB'), 'pan': -0.30, 'auto': ARC_SOLO,
            'fx': [
                {'type': 'pvoc', 'mode': 'blur', 'amount': 0.25, 'mix': 0.14},
                {'type': 'ring', 'freq': 293.66, 'mix': 0.08},
                {'type': 'clip', 'ceiling': '-1dB', 'knee': 2.0, 'drive': '1dB'},
                {'type': 'autolevel', 'target': -20.0, 'speed': 0.35, 'range': 1.2},
                {'type': 'eq', 'bands': ['hp cutoff=260', 'lp cutoff=4800']},
                LEV_FX,
            ],
            'notes': tracks['addis_masinko'],
        })
    if ON['addis_washint_ott_11']:
        track_list.append({
            'name': 'addis_washint',
            'patch': {
                'synth': {
                    'layers': [
                        {'type': 'wind', 'exciter': 'jet', 'breath': 0.24, 'bright': 0.48},
                        {'type': 'wavetable', 'table': 'vowel', 'position': 0.45, 'level': '-8dB'},
                    ],
                    'amp': {'a': '24ms', 'd': '200ms', 's': 0.78, 'r': '260ms'},
                },
            },
            'out': 'keys_bus', 'gain': '-21.0dB', 'pan': 0.30, 'auto': ARC_SOLO,
            'fx': [
                {'type': 'ott', 'depth': 0.16},
                {'type': 'crush', 'bits': 12, 'rate': 22000, 'mix': 0.10},
                {'type': 'radio', 'tune': 0.08, 'low': 380, 'high': 3600},
                {'type': 'pitch', 'semitones': 12, 'mix': 0.20},
                {'type': 'freeze', 'hold': 0, 'size': 0.5, 'mix': 0.14},
                {'type': 'eq', 'bands': ['hp cutoff=340', 'lp cutoff=5400']},
                LEV_FX,
            ],
            'notes': tracks['addis_washint'],
        })
    if ON['addis_kemet_vars_12']:
        track_list.append({
            'name': 'addis_kemet_drone',
            'patch': {
                'synth': {
                    'layers': [
                        {'type': 'gendyn', 'gendyn': {'points': 12, 'dist': 'cauchy', 'amp': 0.04, 'time': 0.03, 'spread': 0.14}},
                        {'type': 'shepard', 'shepard': {'octaves': 8, 'center': '900hz', 'width': 1.1, 'cycle': '12s'}, 'level': '-8dB'},
                    ],
                    'amp': {'a': '40ms', 'd': '300ms', 's': 0.72, 'r': '400ms'},
                },
            },
            'out': 'keys_bus', 'gain': ('-22.0dB' if ON['addis_drone_audible_14'] else '-34.0dB'), 'pan': 0.0, 'auto': ARC_SOLO,
            'fx': [
                {'type': 'drive', 'shape': 'fold', 'drive': (1.2 if ON['addis_drone_audible_14'] else 2.0), 'mix': (0.10 if ON['addis_drone_audible_14'] else 0.25)},
                {'type': 'vocoder', 'notes': 'D3,A3,E4,F4', 'bands': 16, 'noise': 0.01, 'release': '80ms', 'mix': (0.45 if ON['addis_drone_audible_14'] else 0.08)},
                {'type': 'eq', 'bands': (['hp cutoff=260', 'lp cutoff=2600'] if ON['addis_drone_audible_14'] else ['hp cutoff=360', 'lp cutoff=2800'])},
                {'type': 'gain', 'gain': ('-27dB' if ON['addis_drone_audible_14'] else '-44dB')},
            ],
            'notes': tracks['addis_kemet_drone'],
        })
        track_list.append({
            'name': 'addis_lsys',
            'patch': 'modal-vibes',
            'out': 'keys_bus', 'gain': ('-4.0dB' if ON['addis_lsys_audible_22'] else ('-28.0dB' if ON['addis_drone_audible_14'] else '-32.0dB')), 'pan': -0.32, 'auto': ARC_SOLO,
            'at': f"{round(t_sh0, 3):g}b", 'seed': 7,
            'gen': {'type': 'lsystem', 'axiom': 'A', 'rules': {'A': 'A[+A]B', 'B': '-A+b'}, 'depth': 3, 'notes': 'D5 E5 F5 A5 Bb5 D6 E6 F6', 'n': 16, 'len': '1b'},
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=520', 'lp cutoff=6200']}],
        })
        track_list.append({
            'name': 'addis_life',
            'patch': 'modal-vibes',
            'out': 'keys_bus', 'gain': ('-2.0dB' if ON['addis_life_audible_21'] else ('-28.0dB' if ON['addis_drone_audible_14'] else '-32.0dB')), 'pan': 0.32, 'auto': ARC_SOLO,
            'at': f"{round(t_sh0, 3):g}b", 'seed': 9,
            'gen': {'type': 'life', 'width': 8, 'height': 4, 'init': 'glider', 'poly': 1, 'notes': 'D5 E5 F5 A5 Bb5 D6 E6 F6', 'n': 16, 'len': '1b'},
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=520', 'lp cutoff=6200']}],
        })
        track_list.append({
            'name': 'addis_walk',
            'patch': 'modal-vibes',
            'out': 'keys_bus', 'gain': ('-1.0dB' if ON['addis_walk_audible_20'] else ('-28.0dB' if ON['addis_drone_audible_14'] else '-32.0dB')), 'pan': 0.0, 'auto': ARC_SOLO,
            'at': f"{round(t_sh0, 3):g}b", 'seed': 11,
            'gen': {'type': 'walk', 'notes': 'D5 E5 F5 A5 Bb5 D6 E6 F6', 'n': 16, 'len': '1b'},
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=520', 'lp cutoff=6200']}],
        })
    if ON['addis_sync_just_13']:
        track_list.append({
            'name': 'addis_sync_just',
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
            'tuning': [{'edo': 12}, {'at': '2b', 'steps': ['16/15','9/8','6/5','5/4','4/3','45/32','3/2','8/5','5/3','9/5','15/8','2/1'], 'root': 'D4', 'ramp': '1b'}],
            'out': 'keys_bus', 'gain': ('-8.0dB' if ON['addis_sync_audible_17'] else ('-34.0dB' if ON['addis_drone_audible_14'] else '-44.0dB')), 'pan': -0.28, 'auto': ARC_SOLO,
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=360', 'lp cutoff=3200']}],
            'notes': tracks['addis_sync_just'],
        })
        track_list.append({
            'name': 'addis_vosim',
            'patch': 'vosim-bell play.humanize.swing_drift=0.015',
            'out': 'keys_bus', 'gain': ('7.0dB' if ON['addis_vosim_audible_18'] else ('-32.0dB' if ON['addis_drone_audible_14'] else '-40.0dB')), 'pan': 0.28, 'auto': ARC_SOLO,
            'fx': [{'type': 'eq', 'bands': ['hp cutoff=420', 'lp cutoff=5600']}],
            'notes': tracks['addis_vosim'],
        })

    song = {
        'tempo': ([
            {'at': '0b', 'bpm': BPM},
            {'at': f'{t_c40 + 8.0:.1f}b', 'bpm': BPM},
            {'at': f'{t_c41:.1f}b', 'bpm': 114.5, 'ramp': True},
        ] if ON['addis_sync_just_13'] else BPM),
        'meter': '6/4',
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
                        'hp cutoff=24',
                        'lowshelf cutoff=95 gain=2.0dB',
                        'peak cutoff=340 q=1.0 gain=-2.2dB',
                        'peak cutoff=750 q=0.9 gain=-2.4dB',
                        'notch cutoff=3100 q=3.5',
                        'highshelf cutoff=7500 gain=-1.0dB',
                        'lp cutoff=16500 q=0.7',
                    ]},
                    {'type': 'glue', 'threshold': '-21dB', 'ratio': 2.3, 'attack': '15ms', 'release': '115ms', 'knee': 5.0, 'makeup': 1, 'sidechain': 90},
                ],
            },
            'low_bus': {
                'gain': '0dB',
                'fx': [
                    {'type': 'eq', 'bands': low_bands},
                    {'type': 'compressor', 'threshold': '-20dB', 'ratio': 2.8, 'attack': '10ms', 'release': '115ms', 'makeup': '1.5dB'},
                ],
            },
            'keys_bus': {
                'gain': '0dB',
                'fx': [
                    {'type': 'eq', 'bands': [
                        'hp cutoff=105',
                        'peak cutoff=300 q=0.9 gain=-2.2dB',
                        'peak cutoff=760 q=0.85 gain=-2.8dB',
                        'peak cutoff=2600 q=1.0 gain=-1.8dB',
                        'lp cutoff=12000 q=0.7',
                    ]},
                    {'type': 'reverb', 'kind': 'room', 'decay': '1.3s', 'mix': 0.16, 'predelay': '14ms'},
                ],
            },
            'brass_bus': {
                'gain': '0dB',
                'fx': [
                    {'type': 'eq', 'bands': [
                        'hp cutoff=145',
                        'peak cutoff=420 q=0.9 gain=-2.0dB',
                        'peak cutoff=1350 q=1.0 gain=-2.6dB',
                        *(['peak cutoff=2250 q=1.5 gain=-2.2dB'] if ON['earth_38_44_sculpt_3'] else []),
                        'peak cutoff=3400 q=1.0 gain=-2.2dB',
                        'lp cutoff=11500 q=0.7',
                    ]},
                    {'type': 'reverb', 'kind': 'hall', 'decay': '2.1s', 'mix': 0.20, 'predelay': '20ms'},
                ],
            },
        },
        'master': {
            'fx': [
                {'type': 'eq', 'bands': [
                    'hp cutoff=16',
                    *(['peak cutoff=38 q=4.4 gain=12.0dB'] if ON['earth_coda_lift_5'] else (['peak cutoff=38 q=3.8 gain=9.6dB'] if ON['earth_38_44_lock_4'] else (['peak cutoff=38 q=3.2 gain=2.6dB'] if ON['earth_38_44_sculpt_3'] else []))),
                    'lowshelf cutoff=88 gain=1.6dB',
                    (('peak cutoff=46.5 q=3.4 gain=-17.2dB' if ON['earth_44_coh48_7'] else 'peak cutoff=46.5 q=3.4 gain=-16.8dB') if ON['red_earth_97_polish_6'] else ('peak cutoff=46.5 q=3.4 gain=-16.8dB' if ON['earth_44_coh48_7'] else 'peak cutoff=46.5 q=3.4 gain=-16.4dB')) if ON['earth_coda_lift_5'] else ('peak cutoff=44 q=3.2 gain=-14.8dB' if ON['earth_38_44_lock_4'] else ('peak cutoff=44 q=2.8 gain=-11.6dB' if ON['earth_38_44_sculpt_3'] else 'peak cutoff=44 q=2.6 gain=-10.0dB')),
                    *(['peak cutoff=44 q=6.0 gain=-1.6dB', 'peak cutoff=71 q=3.2 gain=1.2dB', 'peak cutoff=97 q=4.0 gain=-2.0dB', 'peak cutoff=133 q=3.5 gain=1.0dB', 'peak cutoff=1200 q=0.75 gain=-1.4dB'] if ON['earth_44_coh48_7'] else []), *(['peak cutoff=44 q=5.8 gain=-1.9dB', 'peak cutoff=3078 q=3.2 gain=-1.1dB', 'lowshelf cutoff=42 gain=0.8dB'] if ON['earth_44_coh40_8'] else []), *(['lowshelf cutoff=40 gain=2.2dB', 'peak cutoff=44 q=6.6 gain=-3.2dB', 'peak cutoff=71 q=2.8 gain=1.2dB', 'peak cutoff=292 q=4.2 gain=-0.6dB', 'peak cutoff=342 q=3.5 gain=0.8dB', 'peak cutoff=1026 q=2.4 gain=1.2dB', 'peak cutoff=3600 q=1.2 gain=-0.3dB', 'peak cutoff=9200 q=2.0 gain=-1.3dB'] if ON['earth_44_coh38_9'] else []), *(['lowshelf cutoff=37 gain=1.3dB', 'peak cutoff=38 q=5.0 gain=1.3dB', 'peak cutoff=45.5 q=4.6 gain=-2.2dB', 'peak cutoff=71 q=3.8 gain=0.7dB', 'peak cutoff=133 q=4.2 gain=1.1dB', 'peak cutoff=196 q=2.8 gain=0.8dB', 'peak cutoff=292 q=4.5 gain=-0.9dB', 'peak cutoff=342 q=4.5 gain=0.8dB', 'peak cutoff=877 q=4.2 gain=-0.8dB', 'peak cutoff=1026 q=4.2 gain=0.7dB', 'peak cutoff=3078 q=4.2 gain=-0.9dB', 'peak cutoff=3601 q=4.5 gain=1.3dB', 'peak cutoff=4213 q=4.5 gain=-0.9dB', 'peak cutoff=9237 q=3.5 gain=-0.8dB'] if ON['earth_38_coh33_10'] else []), *(['lowshelf cutoff=37 gain=0.6dB', 'peak cutoff=45.5 q=4.8 gain=-0.9dB'] if ON['earth_44_coh26_11'] else []), *(['lowshelf cutoff=37 gain=0.5dB', 'peak cutoff=105 q=3.0 gain=-0.5dB', 'peak cutoff=230 q=3.2 gain=0.8dB', 'peak cutoff=292 q=4.5 gain=-0.6dB', 'peak cutoff=547 q=4.5 gain=-0.6dB', 'peak cutoff=641 q=4.5 gain=0.8dB', 'peak cutoff=1200 q=4.2 gain=-0.5dB', 'peak cutoff=3078 q=4.2 gain=-0.5dB'] if ON['earth_coh20_12'] else []), *(['peak cutoff=61 q=4.5 gain=-0.4dB', 'peak cutoff=133 q=4.5 gain=0.8dB', 'peak cutoff=250 q=4.5 gain=0.6dB', 'peak cutoff=468 q=4.5 gain=0.2dB', 'peak cutoff=547 q=4.5 gain=-0.2dB', 'peak cutoff=1643 q=4.2 gain=-0.4dB'] if ON['earth_coh16_13'] else []), *(['peak cutoff=292 q=4.5 gain=-0.3dB', 'peak cutoff=468 q=4.5 gain=0.2dB', 'peak cutoff=547 q=4.5 gain=-0.3dB', 'peak cutoff=1922 q=4.2 gain=0.3dB', 'peak cutoff=6748 q=3.8 gain=0.3dB'] if ON['earth_coh15_14'] else []), *(['peak cutoff=250 q=4.5 gain=0.4dB', 'peak cutoff=292 q=4.5 gain=-0.3dB', 'peak cutoff=468 q=4.5 gain=0.3dB', 'peak cutoff=547 q=4.5 gain=-0.2dB', 'peak cutoff=641 q=4.5 gain=-0.5dB', 'peak cutoff=877 q=4.2 gain=-0.3dB', 'peak cutoff=2249 q=4.2 gain=-0.2dB', 'peak cutoff=2631 q=4.2 gain=-0.2dB', 'peak cutoff=4213 q=4.0 gain=-0.3dB', 'peak cutoff=4930 q=3.8 gain=0.3dB', 'peak cutoff=9237 q=3.5 gain=0.2dB'] if ON['earth_coh14_15'] else []), *(['peak cutoff=250 q=4.5 gain=0.3dB', 'peak cutoff=749 q=4.5 gain=0.3dB', 'peak cutoff=1643 q=4.2 gain=-0.4dB'] if ON['earth_coh11_16'] else []), *(['peak cutoff=468 q=4.5 gain=-0.4dB', 'peak cutoff=641 q=4.5 gain=-0.25dB', 'peak cutoff=877 q=4.5 gain=-0.45dB', 'peak cutoff=1643 q=4.2 gain=-0.2dB'] if ON['earth_coh10_17'] else []), *(['peak cutoff=292 q=4.5 gain=-0.35dB', 'peak cutoff=1026 q=4.5 gain=0.3dB', 'peak cutoff=1404 q=4.2 gain=-0.3dB', 'peak cutoff=5767 q=3.8 gain=-0.2dB'] if ON['earth_coh09_18'] else []), *(['peak cutoff=400 q=4.5 gain=0.3dB', 'peak cutoff=877 q=4.5 gain=-0.3dB', 'peak cutoff=2631 q=4.2 gain=-0.3dB', 'peak cutoff=4213 q=4.0 gain=-0.2dB', 'peak cutoff=14792 q=3.5 gain=-0.25dB'] if ON['earth_coh08_19'] else []), *(['peak cutoff=877 q=4.5 gain=-0.25dB', 'peak cutoff=1643 q=4.2 gain=-0.3dB'] if ON['earth_coh07_20'] else []), *(['peak cutoff=547 q=4.5 gain=0.2dB', 'peak cutoff=1922 q=4.5 gain=0.3dB'] if ON['earth_coh06_21'] else []), *(['peak cutoff=1643 q=4.2 gain=-0.2dB', 'peak cutoff=2249 q=4.2 gain=-0.2dB'] if ON['earth_coh05_22'] else []), *(['peak cutoff=342 q=4.5 gain=-0.15dB', 'peak cutoff=468 q=4.5 gain=-0.15dB'] if ON['earth_coh04_23'] else []), *(['peak cutoff=547 q=4.5 gain=0.15dB', 'peak cutoff=1026 q=4.5 gain=0.15dB', 'peak cutoff=3078 q=4.2 gain=0.15dB'] if ON['earth_coh03_24'] else []), *(['peak cutoff=468 q=4.5 gain=-0.15dB', 'peak cutoff=749 q=4.5 gain=0.12dB', 'peak cutoff=877 q=4.5 gain=-0.12dB', 'peak cutoff=12643 q=3.5 gain=-0.12dB'] if ON['earth_coh02_25'] else []), 'peak cutoff=61 q=2.4 gain=-2.6dB',
                    ('peak cutoff=97 q=2.5 gain=-4.8dB' if ON['red_earth_97_polish_6'] else 'peak cutoff=97 q=2.5 gain=-3.6dB') if ON['earth_coda_lift_5'] else ('peak cutoff=97 q=2.5 gain=-4.4dB' if ON['red_earth_97_polish_6'] else 'peak cutoff=97 q=2.5 gain=-3.2dB'),
                    'peak cutoff=73 q=1.8 gain=7.2dB' if ON['earth_coda_lift_5'] else ('peak cutoff=74 q=1.6 gain=5.0dB' if ON['earth_38_44_lock_4'] else 'peak cutoff=74 q=1.6 gain=3.4dB'),
                    'peak cutoff=155 q=0.9 gain=7.6dB',
                    'peak cutoff=460 q=1.1 gain=-3.8dB',
                    'peak cutoff=780 q=1.0 gain=2.6dB',
                    'peak cutoff=1280 q=1.3 gain=-2.4dB',
                    'peak cutoff=3600 q=1.0 gain=-3.2dB',
                    'highshelf cutoff=9200 gain=-0.2dB',
                    'peak cutoff=12400 q=1.4 gain=2.6dB',
                    'peak cutoff=14800 q=1.6 gain=-4.4dB',
                    'lp cutoff=17200 q=0.7',
                ]},
            ],
        },
        'tracks': track_list,
    }
    if ON['afro_euclid_markov_5']:
        song['vars'] = {
            'addis_chaos': {
                'every': '1bar',
                'smooth': '120ms',
                'system': {'type': 'logistic', 'r': 3.75, 'x0': 0.42, 'n': 64, 'range': [0.2, 0.85]},
            },
        }
    if ON['addis_washint_ott_11']:
        song.setdefault('vars', {})['addis_lorenz'] = {
            'every': '1bar',
            'smooth': '160ms',
            'system': {'type': 'lorenz', 'axis': 'x', 'n': 64, 'range': [0.2, 0.9], 'skip': 20},
        }
    if ON['addis_kemet_vars_12']:
        song.setdefault('vars', {})['addis_henon'] = {
            'every': '1bar',
            'smooth': '140ms',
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
    ap = argparse.ArgumentParser(description="Generate chirpers13-t5 'Red Earth Brass'.")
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
