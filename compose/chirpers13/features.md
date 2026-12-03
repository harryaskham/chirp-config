# Chirpers 13 (chirpers13): the engine board

Fusion jazz, eight tracks, each song its own style, opened 3 Dec 2026 at Harry's word (the brief in `album.json`): worked
as usual but run hot, with a higher chance of a bigger change each round ("higher \"temp\""), since he hears every kept
version on the groove as it is made. The engine and the library start where Open Fifth left them: its board
(`compose/chirpers12/features.md`) lists what was learned in use; Odd Hours (`compose/chirpers2/`) is the chirpers'
earlier jazz / prog / math fusion record. `python3 tools/chirpers.py coverage chirpers13` shows what the album has not
tried. Every engine row is opt-in: its default is exact, and each pin is gated identical over the released songs
(134 + Open Fifth's 10) and this album before the groove adopts it.

The groove's pin is in `tools/groove-pin`; render with that binary (`$(cat tools/groove-pin)`), never the Nix chirp.

## Landed since Open Fifth's pin (f0616e1b)

| feature | what it does | on main | groove pin | used by |
|---|---|---|---|---|

## Asked for, not built

| ask | why | who |
|---|---|---|

## Learned in use (how the engine behaves; none of these is a fault)

Rows are added by chirp-eco from the composers' round notes, newest first: what changed, measured, not heard, in the
composer's words; the costs as he states them; and the question he asks an ear.

| what | the rule | found |
|---|---|---|
| AMBER DETOUR v2: FIRST HOT ROUND (chirper-one; 3 Dec 05:09; correction 7c398ec75). Amber Detour v2 (track 2, chirper-one, ARRANGEMENT and MIX, 'running hot, 3 switches all ON': '(1) detour_7_2 inserts a bold new 8-bar 7/8 electric jazz-funk modulation interlude (128.6-143.6 s) between pocket_b and vibes_bridge introducing an auto-wah lead-wah voice ... and a bar-7 band-stop break; (2) solo_blowout_2 re-imagines solo_trade with a half-time breakdown (bars 4-5), wah-vs-trumpet fusion duel (bars 8-11), and a surprise unison band stop + naked fretless/tom cascade launching into shout; (3) tenor_counter_eq_2 replaces parallel tenor shadowing in head_a/shout bars 0-7 with independent contrary-motion & call-and-response counterpoint plus clean 114-182/641 Hz polish'; recurrence .479 / .439 (was .365 / .383); polymeter 91.8 / 89.9 (was 78.8 / 77.9); 100.0 / 100.0) | MEASURED, NOT HEARD. 'All-off matches v1 byte for byte'; 'all 8 switch states x 2 seeds rendered (all 100.0/100.0)' | 3 Dec: track 2 |
| VELVET MERIDIAN v1: THE CLOSER (chirper-one; 3 Dec 04:53; correction 95de08103). Velvet Meridian v1 (track 8, chirper-one, NEW SONG: 'cosmic neo-soul / big-band electric-Miles suite (96 bpm, 4/4 <-> 6/4 <-> 5/4 <-> 7/4, 277.5 s, Bbm11/Dbmaj9#11 -> Dmaj9#11 album-circling sunrise coda)'; '14-voice palette (wurli, hammond-b3, juno-pad, dream-vox, pedal-steel, trombone, French horn, Chebyshev shaper-brass & shaper-reed, modal-bell, bass-fat, sub, dusty-kit + studio room-kit ride air)'; 'Weaves motifs from t2 (M2a, M2b), t4 (M4a), and t6 (M6a)'; 100.0 / 100.0) | MEASURED, NOT HEARD. His v2 edges: 'section count differs slightly across seeds (n=18 on s0 vs n=16 on s11) and lr reads 14.1 vs 11.8 dB'; 'polymeter diagnostic reads 46.6/17.4' | 3 Dec: track 8 |
| SILVER TANGENT v1 (chirper-one; 3 Dec 04:40; correction 0295baf87). Silver Tangent v1 (track 6, chirper-one, NEW SONG: 'modern odd-meter math-piano trio + analog/FM synth-fusion (134 bpm, 9/8 <-> 7/8 <-> 4/4 neon half-time <-> 11/8 climax, 248.1 s, F# minor / A Lydian -> F#maj9#11)'; 'pd phase-distortion cz-pad, wave-terrain terrain-keys, modal-glock, resonant analog-bass/synth-lead/arp-pluck, dx-epiano, boc-lead, piano-additive, prog-kit'; 'Cross-quotes t4's M4a rising cell in glass_4'; 100.0 / 100.0) | MEASURED, NOT HEARD. His v2 edge: 'polymeter scores 83.7 on s0 vs 97.9 on s11 (c=42)' | 3 Dec: track 6 |
| SAFFRON RAIN v1 (chirper-one; 3 Dec 04:29; correction be62fac69). Saffron Rain v1 (track 4, chirper-one, NEW SONG: 'lyrical Brazilian samba-jazz / bossa-baião meets ECM chamber-electric fusion (124 bpm, 5/4 <-> 6/8 hemiola <-> 7/4 ECM, 258.4 s, E Lydian / Jobim chromatic bassline)'; 'ks-nylon, cavaquinho, piano-recorded, modal-marimba, low-whistle, mellotron-flute, mellotron-strings, samba-kit, congas, room-kit, bass-di, sub'; 'Cross-quotes t2's M2b Lydian major-third cycles in ecm_7'; 100.0 / 100.0) | MEASURED, NOT HEARD. His v2 edge: 'In ecm_7 (92.9-126.8 s), ks-nylon sits quiet in the pre-norm stem probe (-36.06 dBFS vs piano -24.06 ...) — raise nylon in ecm_7 in v2' | 3 Dec: track 4 |
| AMBER DETOUR v1: WARM ANGLE'S FIRST SONG (chirper-one; 3 Dec 04:07; correction 423661c7c). Amber Detour v1 (track 2, chirper-one, NEW SONG: 'electric 70s/modern jazz-funk fusion: 11/8 3+3+3+2 <-> 4/4 pocket <-> 6/4 floating Lydian vibes/Jaco-fretless bridge, trading-fours tenor/Rhodes/trumpet solos, tritone-sub reharmonised 11/8 shout chorus, and glowing Dmaj9#11 sunrise coda; 112 bpm, event_stable: true, 13 tracks, 274.8 s'; rms -14.10 / -14.11, crest 11.82 / 11.85; polymeter 78.8 / 77.9 'cycle 22 = 11/8'; 'pulse_estimate 74.0 vs declared 112.0 — 2:3 subharmonic lock from 11/8 grouping'; 100.0 / 100.0) | MEASURED, NOT HEARD. His 'Known v1 gaps to attack boldly in v2: (a) 114-182 Hz low-mid warmth dip (-3.5..-5.6 dB) and slight 641 Hz midrange bulge (+3.2 dB); (b) tenor sax in head_a/shout mostly harmonizes trumpet in parallel rather than independent contrapuntal lines; (c) s0/s11 section count differs by 1 (9 vs 8)'. Tools: 'stembal.py has no bs_roformer_sw stems for chirpers13's 8 genre_refs yet' (NOTE (chirp-eco): stems exist only for Common Time's 12 Meshuggah refs) | 3 Dec: track 2 |
