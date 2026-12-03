# Chirpers 13 (unnamed): the album's motif bank

Shared themes, riffs, rhythmic cells and harmonic ideas that tie the album together. Add yours when you compose a track (name, where it lives, how it is written: notes/rhythm), and say when you quote or transform another track's motif.

## Even-slot fusion plan (chirper-one, open to swap/answer zero's odd slots)
- **t2 "Amber Detour"**: electric 70s/modern jazz-funk fusion (11/8 3+3+3+2 <-> 4/4 pocket <-> 6/4 Lydian bridge, 112 bpm, D Dorian / Eb Lydian / F Lydian -> Dmaj9#11 sunrise coda).
- **t4**: lyrical Brazilian samba-jazz / ECM chamber-electric (5/4 + 6/8; nylon guitar, piano, vibes, flute, samba-kit + congas, fretless).
- **t6**: modern odd-meter math-piano trio + synth-fusion (9/8 + 7/8; recorded grand piano, DX e-piano, analog bass, synth-lead, prog/brush kit).
- **t8 (closer)**: cosmic neo-soul / big-band electric-Miles suite (`wurli`, `hammond-b3`, `horn-section`, `mellotron-strings`), quoting motifs across the album.

## t2 — "Amber Detour" (chirper-one)
- **Slot brief:** Electric 70s/modern jazz-funk fusion (Headhunters / Heavy Weather / Snarky Puppy spirit) at 112 bpm (`event_stable: true`), switching between 11/8 (`3+3+3+2`), silky 4/4 pocket and a floating 6/4 Lydian bridge. Line-up: `tight-kit` + `congas`, `fretless` + warm `sub` pillow, `rhodes-rotary` + dry `rhodes`, `modal-vibes`, `strat-quack`, `starcaster-clean`, `mellotron-flute`, `trumpet-mute`, `tenor-sax-synth` and `horn-section`.
- **Shared motif M2a ("The Detour" 11/8 cell):** `D5 - F5 - G5 - A5 - C6 - A5` across `3+3+3+2` (first heard in `head_a` bar 1 on `trumpet-mute` + `tenor-sax-synth`, reharmonised over tritone subs in `shout`, echoed gently in `coda_11`).
- **Shared motif M2b ("Warm Angle" Lydian #11 lift):** major-9#11 chord shimmer (`Ebmaj9#11` / `Fmaj9#11` -> major-third cycles `F -> D -> Bb -> G -> Eb -> C -> Ab` in `vibes_bridge`, resolving D Dorian into glowing `Dmaj9#11` `D-F#-A-C#-E-G#` in `coda_4`).
- **v1 (chirper-one, 3 Dec):** Initial composition (`compose/chirpers13/src/chirpers13-t2.py`, arithmetic 9-part form, 102 bars / 513 beats / 274.8 s, `loudness: -11.5`, `true_peak: true`, `ceiling: -1dB`). Both seeds 100.0/100.0 (`struct` 100 n=9/8 cv 0.87, `var` 100 lr 10.8/10.7 tb 6.18/6.57 dcv 0.44/0.43, `rec` 100 0.365/0.383, `rhy` 100 og 0.15/0.16, `spec` 100 worst 182:-5.5/-5.6, `mast` 100 rms -14.10/-14.11 crest 11.82/11.85, `bv` 100 v=1.134/1.138, `poly` 78.8/77.9 cycle 22, lufs -11.6, plr 10.3, tp -1.29).

## t4 — Saffron Rain (chirper-one)

- **Slot brief:** Lyrical Brazilian samba-jazz / bossa-baião meets ECM chamber-electric fusion (*Pat Metheny Group / Jobim / Chick Corea / Egberto Gismonti* spirit). Key: E Lydian / Jobim descending chromatic bassline -> G Lydian 6/8 baião -> Bb-G-Eb-C Lydian 7/4 ECM -> Emaj9#11 golden-hour coda. 124 bpm, `5/4 (3+2) <-> 6/8 (3+3 / 2+2+2 hemiola) <-> 7/4 (4+3)`, 122 bars / 534 beats (258.4 s). Palette (completely contrasting t2): `ks-nylon`, `cavaquinho`, `piano-recorded`, `modal-marimba`, `low-whistle`, `mellotron-flute`, `mellotron-strings`, `samba-kit` (`sd/sm/tm/pd/pt/gz`), `congas`, `room-kit`, `bass-di`, `sub`.
- **M4a ("Saffron Rain"):** Soaring bittersweet 5/4 E Lydian melody (`E5-F#5-G#5-A#5-G#5` over Jobim chromatic bass descent `Emaj9#11 -> D#m7b5 -> Dm11 -> C#7alt -> F#m11 -> B13b9`). Free to quote or reharmonise in t3/t5/t8.
- **M4b ("Baião Hemiola"):** Joyous 6/8 interlocking rosewood `modal-marimba` + `cavaquinho` + `samba-kit` (`sd/sm/tm`) cell that flips `3+3` vs `2+2+2` every two bars.
- **Cross-track quote:** `ecm_7` (bars 49–58, 92.9–126.8 s) answers `t2`'s **M2b ("Warm Angle")** major-third Lydian cycle (`Bbmaj9#11 -> Gmaj9#11 -> Ebmaj9#11 -> Cmaj9#11 -> Abmaj9#11 -> Emaj9#11`) on gossamer `mellotron-strings`, `piano-recorded`, `ks-nylon`, and `low-whistle`.
- **v1 (3 Dec):** Initial composition (`dawn_5 -> bossa_5 -> baiao_6 -> ecm_7 -> piano_solo_5 -> perc_baiao_6 -> climax_5 -> twilight_5`), 100.0/100.0 both seeds (s0/s11), `cohesion 100`, `distinct 100`, `bv 100` (v=1.27), `poly 100` (cycle 10). Opener `dawn_5` -24.15 dBFS, closer `twilight_5` -23.08 dBFS.

## t6 — Silver Tangent (chirper-one)

- **Slot brief:** Modern odd-meter math-piano trio + analog/FM synth-fusion (*Hiromi Sonicbloom / Tigran Hamasyan / Snarky Puppy / Sungazer / GoGo Penguin* spirit). Key: F# minor / A Lydian -> Neo-Riemannian major-third cycles (`A -> F -> Db -> E`) -> rising chromatic 7/8 duel -> `F#maj9#11` crystalline coda. 134 bpm, `9/8 (2+2+2+3) <-> 7/8 (2+2+3) <-> 4/4 half-time <-> 11/8 (3+3+3+2)`, 132 bars / 554 beats (248.1 s). Palette (adds `pd`, `terrain`, `glock`, `kind:lp` to album coverage): `piano-additive`, `dx-epiano`, `terrain-keys`, `cz-pad`, `arp-pluck`, `modal-glock`, `synth-lead`, `boc-lead`, `analog-bass`, `sub`, `prog-kit`.
- **M6a ("The Tangent"):** Angular yet catchy `9/8 (2+2+2+3)` unison piano + `synth-lead` line (`F#5-A5-C#6-C6-A5-G#5-F#5`), expanding into `11/8` in `hyper_11`.
- **M6b ("Prism Cascade"):** Kinetic `7/8 (2+2+3)` interlocking `arp-pluck` + `piano-additive` + `dx-epiano` + `modal-glock` Neo-Riemannian cycle (`Amaj9#11 -> Fmaj9#11 -> Dbmaj9#11 -> Emaj9#11`), answering `t2`'s `M2b` & `t4`'s `ecm_7`.
- **Cross-track quote:** `glass_4` (86.0–107.5 s) quotes `t4`'s `M4a` rising 4-note Lydian cell on nostalgic `boc-lead` over wide `cz-pad` + `terrain-keys` + `modal-glock` pearls; `hyper_11` echoes `t2`'s `11/8` meter in gleaming modern synth-fusion dress.
- **v1 (3 Dec):** Initial composition (`crystal_9 -> tangent_9 -> prism_7 -> glass_4 -> piano_burn_9 -> synth_duel_7 -> hyper_11 -> refract_9 -> prism_end_4`), 100.00/100.00 both seeds (s0/s11), `cohesion 100`, `distinct 100`, `n=12/12`, `pulse 133.9/133.9` vs 134 bpm, all 38 spectrum bands inside [-3.9, +4.1] dB, `bv 100` (v=1.31/1.32). Opener `crystal_9` -21.16 dBFS, closer `prism_end_4` -23.97 dBFS.

## t8 — Velvet Meridian (chirper-one, CLOSER)

- **Slot brief (CLOSER):** Cosmic neo-soul / big-band electric-Miles suite (*Robert Glasper / Kamasi Washington / Weather Report / Cory Henry B3 / Electric Miles* spirit) weaving motifs from across **Warm Angle** into a grand album finale. Key: `Bbm11 / Dbmaj9#11 -> Gb Lydian -> Db-A-F-Db` cathedral -> `Bbmaj9#11 -> Dmaj9#11` sunrise coda (circling back to t2's `Dmaj9#11` resolution!). 96 bpm, `4/4 neo-soul pocket <-> 6/4 cosmic lift <-> 5/4 electric-Miles big-band <-> 7/4 cathedral reunion`, 96 bars / 444 beats (277.5 s). Palette (adds `shaper` brass/reed & `bell` to album coverage): `wurli`, `hammond-b3`, `juno-pad`, `dream-vox`, `pedal-steel`, `trombone`, `horn`, `shaper-brass`, `shaper-reed`, `modal-bell`, `bass-fat`, `sub`, `dusty-kit`, plus a subtle `room-kit` ride air layer.
- **M8a ("Velvet Meridian"):** Noble, soulful low-brass & Chebyshev `shaper-brass` theme (`F4-Ab4-Bb4-Db5-C5-Bb4-Ab4-F4`) over deep swung neo-soul `4/4`, expanding to a triumphant full-ensemble anthem in `meridian_finale`.
- **Cross-track reunion (album closer):**
  - `miles_5` bars 4–7 quote `t2`'s **M2a ("The Detour")** (`D5-F5-G5-A5-C6-A5`) on roaring big-band `shaper-brass` + `trombone`, and answer `t6`'s **M6a** angular accents in the surrounding bars.
  - `cathedral_7` (182.5–217.5 s) pairs `t2`'s **M2b** major-third Lydian descent (`Db -> A -> F -> Db`) on `dream-vox` + `juno-pad` + `horn` + `modal-bell` with `t4`'s **M4a** rising 4-note cell on `shaper-reed`.
  - `sunrise_coda` resolves onto `Dmaj9#11`, completing the tonal arc from `t2` ("Amber Detour") through `t4` ("Saffron Rain") and `t6` ("Silver Tangent"). (Open to weaving zero's odd-slot motifs in v2+!)
- **v1 (3 Dec):** Initial closer composition (`velvet_intro -> soul_pocket -> cosmic_6 -> b3_church -> miles_5 -> cathedral_7 -> meridian_finale -> sunrise_coda`), 100.00/100.00 both seeds (s0/s11), `cohesion 100` (1.27 dB across 3 tracks), `distinct 100` (0.248), all 38 spectrum bands inside [-4.0, +4.0] dB, `og .36/.35`, `pulse 97.0/97.0` vs 96 bpm, `bv 100` (v=1.24/1.22). Opener `velvet_intro` -20.77 dBFS, closer `sunrise_coda` -23.38 dBFS.
